# CAT-COMP-06 · 为什么模拟行星亿年不漂移？辛几何与相空间面积守恒
- Story ID: `scivis_cat06_symplectic_verlet`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.symplectic_verlet_unit_jacobian`
- Intuition Hook: 用普通欧拉法算地球公转很快就会甩出太阳系，换一行辛积分代码却能稳跑十亿年？
- Misconception Flip: 辛积分器精确保持雅可比行列式 det(J) = 1，守住的是哈密顿流的相空间面积而非单步截断误差。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `euler_spiral_out` | `det(J_euler) = 1 + dt^2 > 1` | 显式欧拉法每步悄悄放大相空间面积，能量必然爆炸 |
| 2 | 5.0 | `verlet_shear` | `det(J_verlet) = 1` | Verlet 蛙跳把演化拆成剪切映射，面积严格保 1 |
| 3 | 4.0 | `kepler_ellipse` | `M = E - e sin(E)` | 行星轨道、分子动力学与生态捕食环共享同一条辛几何不变量 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_EARTH_01_kepler_equation_newton/BRG_EARTH_01_kepler_equation_newton.py`
