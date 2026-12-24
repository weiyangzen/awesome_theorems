# CAT-COMP-01 · 从时间序列到降噪耳机：ARMA 与 FIR/IIR 的范畴同构
- Story ID: `scivis_cat01_arma_iir`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.arma_iir_rational_shift_equiv`
- Intuition Hook: 为什么预测股价的 ARMA 和降噪耳机的 IIR 滤波器是同一张电路图？
- Misconception Flip: 统计与信号处理并非两套理论，Z 变换把两者压缩成同一个有理传递函数 H(z)=B(z)/A(z)。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `delay_register` | `H(z) = B(z) / A(z)` | 把过去输入与过去输出连成反馈环，这就是 ARMA 与 IIR 的共同骨架 |
| 2 | 5.0 | `pole_zero_circle` | `|p_k| < 1` | 只要极点落在单位圆内，系统就永远稳定收敛不会啸叫 |
| 3 | 4.0 | `biquad_waveform` | `y[n] = sum b_k x[n-k] - sum a_k y[n-k]` | 一段 10 行 Biquad 代码同时运行经济学预测与主动降噪 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_DSP_01_biquad_iir_arma/BRG_DSP_01_biquad_iir_arma.py`
