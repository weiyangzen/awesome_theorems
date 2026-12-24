# CAT-COMP-05 · 微观可逆如何涌现宏观平衡？细致平衡与熵增之桥
- Story ID: `scivis_cat05_detailed_balance`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.detailed_balance_stationary`
- Intuition Hook: 分子每秒碰撞几十亿次，为什么房间里的空气不会突然缩到角落里？
- Misconception Flip: 细致平衡 pi(i)P(i->j) = pi(j)P(j->i) 把化学平衡、玻尔兹曼分布与 MCMC 采样统一在一起。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `two_chamber_flux` | `pi_i P_{ij} = pi_j P_{ji}` | 任意两个状态间的往返概率流严格相等，即细致平衡 |
| 2 | 5.0 | `boltzmann_curve` | `F = U - T * S = -kT ln Z` | 自由能极小化等价于热力学熵与香农信息熵的平衡 |
| 3 | 4.0 | `mcmc_walk` | `sum_i pi_i P_{ij} = pi_j` | 同一条守恒律驱动化学反应、种群演化与贝叶斯采样 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_CHEM_06_boltzmann_gibbs_entropy/BRG_CHEM_06_boltzmann_gibbs_entropy.py`
