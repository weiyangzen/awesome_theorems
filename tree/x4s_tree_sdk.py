"""Zero-dependency Read-Only Query SDK for X4S Tree v2 (8 L1 -> 243 L2 -> 3,399 L3)."""
from __future__ import annotations
import json, pathlib
from typing import Dict, List, Optional

TREE_DIR = pathlib.Path(__file__).resolve().parent


class X4STreeV2:
    def __init__(self, tree_dir: pathlib.Path = TREE_DIR):
        self.tree_dir = tree_dir
        self.raw = json.loads((tree_dir / "x4s_science_tree_v2.json").read_text(encoding="utf-8"))
        self.alias_map = json.loads((tree_dir / "legacy_v1_to_v2_alias_map.json").read_text(encoding="utf-8"))
        self.audit = json.loads((tree_dir / "leaf_audit_v2" / "audit_summary_v2.json").read_text(encoding="utf-8"))
        self.leaves: Dict[str, dict] = {}
        self.l2_map: Dict[str, dict] = {}
        self.l1_map: Dict[str, dict] = {}
        self._index()

    def _index(self) -> None:
        root = self.raw.get("root", {})
        for d1 in root.get("children", []):
            l1_id = d1["id"]
            self.l1_map[l1_id] = d1
            for d2 in d1.get("children", []):
                l2_id = d2["id"]
                self.l2_map[l2_id] = {**d2, "l1_id": l1_id}
                for d3 in d2.get("children", []):
                    l3_id = d3["id"]
                    self.leaves[l3_id] = {**d3, "l1_id": l1_id, "l2_id": l2_id}

    def resolve_v1_alias(self, v1_leaf_id: str) -> Optional[str]:
        aliases = self.alias_map.get("aliases") or self.alias_map.get("map") or self.alias_map
        val = aliases.get(v1_leaf_id)
        if isinstance(val, dict):
            return val.get("v2_l3_id") or val.get("target")
        return val

    def search(self, query: str, limit: int = 20) -> List[dict]:
        q = query.lower().strip()
        hits = []
        for lid, leaf in self.leaves.items():
            hay = " ".join(str(leaf.get(k, "")) for k in ("id", "name_en", "name_zh", "l2_id", "l1_id")).lower()
            if q in hay:
                hits.append(leaf)
                if len(hits) >= limit:
                    break
        return hits

    def summary(self) -> dict:
        return {
            "l1_count": len(self.l1_map),
            "l2_count": len(self.l2_map),
            "l3_count": len(self.leaves),
            "embodied_mandatory_leaves": self.audit["v2_totals"]["embodied_mandatory_leaves"],
        }


if __name__ == "__main__":
    t = X4STreeV2()
    s = t.summary()
    assert s["l1_count"] == 8 and s["l2_count"] == 243 and s["l3_count"] == 3399, f"Unexpected counts: {s}"
    assert len(t.search("entropy")) >= 1
    print("PUB-001 X4STreeV2 SDK OK:", json.dumps(s))
