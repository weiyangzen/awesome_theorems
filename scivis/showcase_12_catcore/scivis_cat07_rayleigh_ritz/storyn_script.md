# CAT-COMP-07 · 宇宙最懒的数学定律：瑞利商如何同时锁定量子基态与主成分？
- Story ID: `scivis_cat07_rayleigh_ritz`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.rayleigh_ritz_variational_bound`
- Intuition Hook: 为什么寻找分子的最低能量轨道和给高维数据降维解的是同一个极值问题？
- Misconception Flip: 对称/厄米算子的瑞利商下界 lambda_min <= <x,Ax>/<x,x> 统一了量子力学变分法与机器学习 PCA。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `energy_bowl` | `R(x) = <x, A x> / <x, x> >= lambda_1` | 任意试探波函数的期望能量都绝不会低于真实基态 |
| 2 | 5.0 | `benzene_ring_mo` | `E_k = alpha + 2 beta cos(2*pi*k/n)` | 苯环共轭大 pi 键轨道就是图拉普拉斯的特征向量 |
| 3 | 4.0 | `pca_axis_align` | `max_v v^T C v  s.t. ||v||=1` | 倒转符号即最大方差方向——数据科学与量子化学同源 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_CHEM_05_huckel_pi_molecular_orbitals/BRG_CHEM_05_huckel_pi_molecular_orbitals.py`
