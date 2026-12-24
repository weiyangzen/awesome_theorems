# CAT-COMP-08 · 边界的边界是零：一条拓扑等式锁死电路、热扩散与麦克斯韦方程
- Story ID: `scivis_cat08_coboundary_laplacian`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.coboundary_laplacian_conservation`
- Intuition Hook: 基尔霍夫电流定律、扩散守恒、流体散度凭什么都长得一模一样？
- Misconception Flip: 离散外微分 L = d^T d 与 d^2 = 0 在任何图和网格上自动保证通量守恒与无旋/无源分解。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `graph_incidence` | `L = B^T B,  1^T L x = 0` | 每条边流出多少就流入多少，总守恒是矩阵转置的直接推论 |
| 2 | 5.0 | `fick_diffusion` | `du/dt = D * Laplacian(u)` | 热传导、地下水达西流与化学扩散全由同一算子驱动 |
| 3 | 4.0 | `dec_mesh_curl` | `d (d omega) = 0` | 边界的边界为空——物理学守恒律背后的纯几何真相 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_CHEM_12_fick_1d_crank_nicolson/BRG_CHEM_12_fick_1d_crank_nicolson.py`
