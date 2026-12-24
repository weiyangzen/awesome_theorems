# CAT-COMP-11 · “这句话是真的”为何毫无信息量？亨金句反模型揭秘
- Story ID: `scivis_cat11_henkin_self_praise`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.henkin_self_praise_unsound_countermodel`
- Intuition Hook: 为什么模型说“我 100% 确定我答对了”在逻辑上完全不能当证据？
- Misconception Flip: 亨金自夸句在非标准反模型中可被赋真而不蕴含客观正确，必须靠外部可执行测试锚定真值。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `henkin_card` | `H <-> Prov(H)` | 亨金句只宣称“我自己可证”，形成零外部约束的自洽闭环 |
| 2 | 5.0 | `countermodel_split` | `M |= H  AND  M |/= GroundTruth` | 反模型直观证明：内部自洽不等于外部正确 |
| 3 | 4.0 | `external_oracle` | `Oracle_ext(x) -> Verified` | 破除幻觉的唯一路径：把真值检验交给外部独立预言机 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `catcore/geb_self_reference/README.md`
