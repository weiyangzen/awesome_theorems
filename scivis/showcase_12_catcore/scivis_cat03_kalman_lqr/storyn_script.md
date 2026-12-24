# CAT-COMP-03 · 看清世界与控制世界是镜像：卡尔曼滤波 ⇔ LQR 对偶
- Story ID: `scivis_cat03_kalman_lqr`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.kalman_lqr_riccati_duality`
- Intuition Hook: 为什么“猜出火箭在哪”和“把火箭开稳”解的是同一条里卡提方程？
- Misconception Flip: 时间反转 + 矩阵转置把最优观测与最优控制严格互换，感知与行动在范畴上互为对偶。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `noisy_orbit` | `P_{k+1} = A P A^T + Q - K R K^T` | 向前推演不确定度：卡尔曼滤波不断融合噪声观测 |
| 2 | 5.0 | `mirror_transpose` | `(A, C, Q, R) <-> (A^T, B^T, Q_c, R_c)` | 把时间箭头倒过来并做转置，方程一字不差变成 LQR 控制 |
| 3 | 4.0 | `riccati_converge` | `K* = (R + B^T P B)^-1 B^T P A` | 一个不动点同时支配自动驾驶定位与机械臂稳控 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_DSP_06_kalman_1d_steady/BRG_DSP_06_kalman_1d_steady.py`
