# CAT-COMP-04 · 换一对加号乘号，导航、解码、基因比对变成同一个算法
- Story ID: `scivis_cat04_semiring_dp`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.semiring_dp_elimination`
- Intuition Hook: 高德地图找最短路、手机纠正信号误码、生物学家比对 DNA 凭什么共用同一份代码？
- Misconception Flip: 只要满足半环分配律 (S, +, *), 动态规划消元就是同一个函子在不同代数结构上的实例化。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `semiring_swap` | `(min, +) | (max, +) | (+, *)` | 把普通加法换成 min 或 max，乘法换成加法 |
| 2 | 5.0 | `trellis_grid` | `dp[v] = oplus_{u->v} (dp[u] otimes w(u,v))` | 最短路、维特比解码与 Needleman-Wunsch 基因比对完全同构 |
| 3 | 4.0 | `dna_align_anim` | `O(|V| + |E|)` | 抽象出半环骨架后，一门算法通吃三大工程领域 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_BIO_05_needleman_wunsch_align/BRG_BIO_05_needleman_wunsch_align.py`
