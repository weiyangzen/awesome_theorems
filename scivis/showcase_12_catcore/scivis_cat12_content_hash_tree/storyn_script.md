# CAT-COMP-12 · 用指纹给全人类科学知识编号：内容寻址与 3-Click 科学星图
- Story ID: `scivis_cat12_content_hash_tree`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.content_addressed_envelope_unicity`
- Intuition Hook: 怎样把 3,399 个科学叶子、2.5 万条定理和 1,420 个算法拧成永不重复的唯一坐标？
- Misconception Flip: 内容寻址指纹 + 3 层正交划分让每条知识只存一份本体，按范畴函子零拷贝投射到全学科。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `hash_envelope` | `SHA256(a) = SHA256(b) => a = b` | 内容即地址：任何微小篡改都会立刻改变指纹 |
| 2 | 5.0 | `three_click_tree` | `1 -> 8 L1 -> 243 L2 -> 3,399 L3` | 3 次点击直达全人类科学任一细分叶子，单目录不超 35 项 |
| 3 | 4.0 | `fiber_projection` | `pi: E -> B  (99.62% coverage)` | 用格罗滕迪克纤维化实现零拷贝跨学科映射与科普漫游 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `tree/x4s_tree_sdk.py`
