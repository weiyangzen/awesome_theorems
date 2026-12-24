# CAT-COMP-02 · 循环群上的魔法旋转：为什么卷积在频域变成乘法？
- Story ID: `scivis_cat02_cyclic_dft`
- Lean 4 Theorem Witness: `AI4Math.CatCompression.cyclic_group_dft_convolution`
- Intuition Hook: 为什么把声音拆成正弦波后，最复杂的混响计算瞬间变成了逐点相乘？
- Misconception Flip: DFT 不是神秘公式，而是有限循环群 Z_n 上平移算子的特征基对角化。

## Beat Sheet
| Beat | Duration (s) | Visual Anchor | Formula | Narration (ZH) |
|---:|---:|---|---|---|
| 1 | 4.0 | `roots_of_unity` | `omega_n = exp(-2*pi*i/n)` | 把信号排在钟表圆盘上，循环平移就是群乘法 |
| 2 | 5.0 | `conv_to_mul` | `F(f * g) = F(f) . F(g)` | 群特征标把 O(N^2) 卷积直接对角化为 O(N) 乘法 |
| 3 | 4.0 | `goertzel_spectrum` | `X[k] = sum x[t] omega^(kt)` | 从 X 射线晶体衍射到 5G 通信全靠这同一条群论定理 |

## Public Source Refs
- `tree/x4s_science_tree_v2.json`
- `catcore/cat_witnesses/AI4Math/CatCompression.lean`
- `algorithms/Bridge_MVPs/BRG_DSP_04_goertzel_single_bin_dft/BRG_DSP_04_goertzel_single_bin_dft.py`
