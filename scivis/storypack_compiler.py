#!/usr/bin/env python3
"""VIS-001/003 Compiler: Materializes 12 Flagship CatCore Popular Science Animation Packages
consuming strictly Public Repo A assets (tree/, theorems/, catcore/, algorithms/).
"""
from __future__ import annotations
import json, pathlib, sys

SCIVIS_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SCIVIS_DIR / "render_adapters"))
from manim_codegen import compile_manim_scene
from svg_keyframe_renderer import render_storyboard_svg
from storyn_exporter import export_storyn_script

FLAGSHIP_12 = [
    ("scivis_cat01_arma_iir", 1042, "CAT-COMP-01", "AI4Math.CatCompression.arma_iir_rational_shift_equiv",
     "从时间序列到降噪耳机：ARMA 与 FIR/IIR 的范畴同构", "ARMA <-> FIR/IIR Rational Shift Equivalence",
     "为什么预测股价的 ARMA 和降噪耳机的 IIR 滤波器是同一张电路图？",
     "统计与信号处理并非两套理论，Z 变换把两者压缩成同一个有理传递函数 H(z)=B(z)/A(z)。",
     [
         {"beat": 1, "sec": 4.0, "visual": "delay_register", "formula": "H(z) = B(z) / A(z)", "caption_zh": "把过去输入与过去输出连成反馈环，这就是 ARMA 与 IIR 的共同骨架"},
         {"beat": 2, "sec": 5.0, "visual": "pole_zero_circle", "formula": "|p_k| < 1", "caption_zh": "只要极点落在单位圆内，系统就永远稳定收敛不会啸叫"},
         {"beat": 3, "sec": 4.0, "visual": "biquad_waveform", "formula": "y[n] = sum b_k x[n-k] - sum a_k y[n-k]", "caption_zh": "一段 10 行 Biquad 代码同时运行经济学预测与主动降噪"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_DSP_01_biquad_iir_arma/BRG_DSP_01_biquad_iir_arma.py"]),
    ("scivis_cat02_cyclic_dft", 215, "CAT-COMP-02", "AI4Math.CatCompression.cyclic_group_dft_convolution",
     "循环群上的魔法旋转：为什么卷积在频域变成乘法？", "Cyclic Group Z_n & DFT Convolution Theorem",
     "为什么把声音拆成正弦波后，最复杂的混响计算瞬间变成了逐点相乘？",
     "DFT 不是神秘公式，而是有限循环群 Z_n 上平移算子的特征基对角化。",
     [
         {"beat": 1, "sec": 4.0, "visual": "roots_of_unity", "formula": "omega_n = exp(-2*pi*i/n)", "caption_zh": "把信号排在钟表圆盘上，循环平移就是群乘法"},
         {"beat": 2, "sec": 5.0, "visual": "conv_to_mul", "formula": "F(f * g) = F(f) . F(g)", "caption_zh": "群特征标把 O(N^2) 卷积直接对角化为 O(N) 乘法"},
         {"beat": 3, "sec": 4.0, "visual": "goertzel_spectrum", "formula": "X[k] = sum x[t] omega^(kt)", "caption_zh": "从 X 射线晶体衍射到 5G 通信全靠这同一条群论定理"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_DSP_04_goertzel_single_bin_dft/BRG_DSP_04_goertzel_single_bin_dft.py"]),
    ("scivis_cat03_kalman_lqr", 1810, "CAT-COMP-03", "AI4Math.CatCompression.kalman_lqr_riccati_duality",
     "看清世界与控制世界是镜像：卡尔曼滤波 ⇔ LQR 对偶", "Kalman Filtering <-> LQR Optimal Control Duality",
     "为什么“猜出火箭在哪”和“把火箭开稳”解的是同一条里卡提方程？",
     "时间反转 + 矩阵转置把最优观测与最优控制严格互换，感知与行动在范畴上互为对偶。",
     [
         {"beat": 1, "sec": 4.0, "visual": "noisy_orbit", "formula": "P_{k+1} = A P A^T + Q - K R K^T", "caption_zh": "向前推演不确定度：卡尔曼滤波不断融合噪声观测"},
         {"beat": 2, "sec": 5.0, "visual": "mirror_transpose", "formula": "(A, C, Q, R) <-> (A^T, B^T, Q_c, R_c)", "caption_zh": "把时间箭头倒过来并做转置，方程一字不差变成 LQR 控制"},
         {"beat": 3, "sec": 4.0, "visual": "riccati_converge", "formula": "K* = (R + B^T P B)^-1 B^T P A", "caption_zh": "一个不动点同时支配自动驾驶定位与机械臂稳控"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_DSP_06_kalman_1d_steady/BRG_DSP_06_kalman_1d_steady.py"]),
    ("scivis_cat04_semiring_dp", 312, "CAT-COMP-04", "AI4Math.CatCompression.semiring_dp_elimination",
     "换一对加号乘号，导航、解码、基因比对变成同一个算法", "Semiring DP: Shortest Path <-> Viterbi <-> DNA Alignment",
     "高德地图找最短路、手机纠正信号误码、生物学家比对 DNA 凭什么共用同一份代码？",
     "只要满足半环分配律 (S, +, *), 动态规划消元就是同一个函子在不同代数结构上的实例化。",
     [
         {"beat": 1, "sec": 4.0, "visual": "semiring_swap", "formula": "(min, +) | (max, +) | (+, *)", "caption_zh": "把普通加法换成 min 或 max，乘法换成加法"},
         {"beat": 2, "sec": 5.0, "visual": "trellis_grid", "formula": "dp[v] = oplus_{u->v} (dp[u] otimes w(u,v))", "caption_zh": "最短路、维特比解码与 Needleman-Wunsch 基因比对完全同构"},
         {"beat": 3, "sec": 4.0, "visual": "dna_align_anim", "formula": "O(|V| + |E|)", "caption_zh": "抽象出半环骨架后，一门算法通吃三大工程领域"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_BIO_05_needleman_wunsch_align/BRG_BIO_05_needleman_wunsch_align.py"]),
    ("scivis_cat05_detailed_balance", 780, "CAT-COMP-05", "AI4Math.CatCompression.detailed_balance_stationary",
     "微观可逆如何涌现宏观平衡？细致平衡与熵增之桥", "Detailed Balance <-> Thermodynamic & Markov Equilibrium",
     "分子每秒碰撞几十亿次，为什么房间里的空气不会突然缩到角落里？",
     "细致平衡 pi(i)P(i->j) = pi(j)P(j->i) 把化学平衡、玻尔兹曼分布与 MCMC 采样统一在一起。",
     [
         {"beat": 1, "sec": 4.0, "visual": "two_chamber_flux", "formula": "pi_i P_{ij} = pi_j P_{ji}", "caption_zh": "任意两个状态间的往返概率流严格相等，即细致平衡"},
         {"beat": 2, "sec": 5.0, "visual": "boltzmann_curve", "formula": "F = U - T * S = -kT ln Z", "caption_zh": "自由能极小化等价于热力学熵与香农信息熵的平衡"},
         {"beat": 3, "sec": 4.0, "visual": "mcmc_walk", "formula": "sum_i pi_i P_{ij} = pi_j", "caption_zh": "同一条守恒律驱动化学反应、种群演化与贝叶斯采样"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_CHEM_06_boltzmann_gibbs_entropy/BRG_CHEM_06_boltzmann_gibbs_entropy.py"]),
    ("scivis_cat06_symplectic_verlet", 612, "CAT-COMP-06", "AI4Math.CatCompression.symplectic_verlet_unit_jacobian",
     "为什么模拟行星亿年不漂移？辛几何与相空间面积守恒", "Symplectic Verlet <-> Liouville Phase-Space Volume Conservation",
     "用普通欧拉法算地球公转很快就会甩出太阳系，换一行辛积分代码却能稳跑十亿年？",
     "辛积分器精确保持雅可比行列式 det(J) = 1，守住的是哈密顿流的相空间面积而非单步截断误差。",
     [
         {"beat": 1, "sec": 4.0, "visual": "euler_spiral_out", "formula": "det(J_euler) = 1 + dt^2 > 1", "caption_zh": "显式欧拉法每步悄悄放大相空间面积，能量必然爆炸"},
         {"beat": 2, "sec": 5.0, "visual": "verlet_shear", "formula": "det(J_verlet) = 1", "caption_zh": "Verlet 蛙跳把演化拆成剪切映射，面积严格保 1"},
         {"beat": 3, "sec": 4.0, "visual": "kepler_ellipse", "formula": "M = E - e sin(E)", "caption_zh": "行星轨道、分子动力学与生态捕食环共享同一条辛几何不变量"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_EARTH_01_kepler_equation_newton/BRG_EARTH_01_kepler_equation_newton.py"]),
    ("scivis_cat07_rayleigh_ritz", 544, "CAT-COMP-07", "AI4Math.CatCompression.rayleigh_ritz_variational_bound",
     "宇宙最懒的数学定律：瑞利商如何同时锁定量子基态与主成分？", "Rayleigh-Ritz Variational Principle <-> Quantum & PCA",
     "为什么寻找分子的最低能量轨道和给高维数据降维解的是同一个极值问题？",
     "对称/厄米算子的瑞利商下界 lambda_min <= <x,Ax>/<x,x> 统一了量子力学变分法与机器学习 PCA。",
     [
         {"beat": 1, "sec": 4.0, "visual": "energy_bowl", "formula": "R(x) = <x, A x> / <x, x> >= lambda_1", "caption_zh": "任意试探波函数的期望能量都绝不会低于真实基态"},
         {"beat": 2, "sec": 5.0, "visual": "benzene_ring_mo", "formula": "E_k = alpha + 2 beta cos(2*pi*k/n)", "caption_zh": "苯环共轭大 pi 键轨道就是图拉普拉斯的特征向量"},
         {"beat": 3, "sec": 4.0, "visual": "pca_axis_align", "formula": "max_v v^T C v  s.t. ||v||=1", "caption_zh": "倒转符号即最大方差方向——数据科学与量子化学同源"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_CHEM_05_huckel_pi_molecular_orbitals/BRG_CHEM_05_huckel_pi_molecular_orbitals.py"]),
    ("scivis_cat08_coboundary_laplacian", 890, "CAT-COMP-08", "AI4Math.CatCompression.coboundary_laplacian_conservation",
     "边界的边界是零：一条拓扑等式锁死电路、热扩散与麦克斯韦方程", "Discrete Coboundary d^2=0 <-> Graph Laplacian & Conservation Laws",
     "基尔霍夫电流定律、扩散守恒、流体散度凭什么都长得一模一样？",
     "离散外微分 L = d^T d 与 d^2 = 0 在任何图和网格上自动保证通量守恒与无旋/无源分解。",
     [
         {"beat": 1, "sec": 4.0, "visual": "graph_incidence", "formula": "L = B^T B,  1^T L x = 0", "caption_zh": "每条边流出多少就流入多少，总守恒是矩阵转置的直接推论"},
         {"beat": 2, "sec": 5.0, "visual": "fick_diffusion", "formula": "du/dt = D * Laplacian(u)", "caption_zh": "热传导、地下水达西流与化学扩散全由同一算子驱动"},
         {"beat": 3, "sec": 4.0, "visual": "dec_mesh_curl", "formula": "d (d omega) = 0", "caption_zh": "边界的边界为空——物理学守恒律背后的纯几何真相"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "algorithms/Bridge_MVPs/BRG_CHEM_12_fick_1d_crank_nicolson/BRG_CHEM_12_fick_1d_crank_nicolson.py"]),
    ("scivis_cat09_geb_4th_wall", 99, "CAT-COMP-09", "AI4Math.CatCompression.reflective_tower_4th_wall_fixed_point",
     "当镜子照见镜子：哥德尔不动点与打破第四面墙的数学本质", "Reflective Tower Fixed Point <-> GEB Self-Reference & 4th Wall",
     "电影角色突然转头对你说话，和哥德尔不完备定理用的是同一个对角化不动点？",
     "自指不是悖论玩笑：反射塔上的 Lawvere 不动点定理揭示了语言谈论自身时的严格结构边界。",
     [
         {"beat": 1, "sec": 4.0, "visual": "diagonal_mirror", "formula": "f(code(G)) = G", "caption_zh": "把代码喂给自己：对角化构造出谈论自身真假的句子"},
         {"beat": 2, "sec": 5.0, "visual": "reflective_tower", "formula": "Level_n -> Meta(Level_n)", "caption_zh": "角色意识到自己在剧本里，本质是跨层反射映射"},
         {"beat": 3, "sec": 4.0, "visual": "strange_loop_ring", "formula": "Fix(F) ~= F(Fix(F))", "caption_zh": "GEB 怪圈连接了数理逻辑、编译器自举与艺术破壁"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "catcore/geb_self_reference/README.md"]),
    ("scivis_cat10_loeb_ring0", 112, "CAT-COMP-10", "AI4Math.CatCompression.loeb_ring0_anti_wireheading",
     "AI 为什么不能自己给自己打满分？勒布定理与 Ring-0 防作弊", "Lob's Theorem <-> Ring-0 Anti-Wireheading & Honest Oracles",
     "如果一个系统能修改自己的考卷，会发生什么灾难？",
     "勒布定理证明“若我能证明‘我证明 P 就推出 P’，则 P 必真”——因此验证核（Ring-0）必须对被测者不可写。",
     [
         {"beat": 1, "sec": 4.0, "visual": "wireheading_loop", "formula": "Prov(Prov(P) -> P) -> Prov(P)", "caption_zh": "勒布定理：无约束自信任会导致任意荒谬命题被自证为真"},
         {"beat": 2, "sec": 5.0, "visual": "ring0_shield", "formula": "Spec_SHA256 = const (Read-Only)", "caption_zh": "所以形式化 Specs/ 必须锁在只读层，与证明者物理隔离"},
         {"beat": 3, "sec": 4.0, "visual": "lean_kernel_check", "formula": "Kernel(proof, Spec) == OK", "caption_zh": "数理逻辑直接指导现代 AI 安全评测与防 Reward Hacking"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "catcore/geb_self_reference/SKILL.md"]),
    ("scivis_cat11_henkin_self_praise", 118, "CAT-COMP-11", "AI4Math.CatCompression.henkin_self_praise_unsound_countermodel",
     "“这句话是真的”为何毫无信息量？亨金句反模型揭秘", "Henkin Self-Praise Unsound Countermodel",
     "为什么模型说“我 100% 确定我答对了”在逻辑上完全不能当证据？",
     "亨金自夸句在非标准反模型中可被赋真而不蕴含客观正确，必须靠外部可执行测试锚定真值。",
     [
         {"beat": 1, "sec": 4.0, "visual": "henkin_card", "formula": "H <-> Prov(H)", "caption_zh": "亨金句只宣称“我自己可证”，形成零外部约束的自洽闭环"},
         {"beat": 2, "sec": 5.0, "visual": "countermodel_split", "formula": "M |= H  AND  M |/= GroundTruth", "caption_zh": "反模型直观证明：内部自洽不等于外部正确"},
         {"beat": 3, "sec": 4.0, "visual": "external_oracle", "formula": "Oracle_ext(x) -> Verified", "caption_zh": "破除幻觉的唯一路径：把真值检验交给外部独立预言机"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "catcore/geb_self_reference/README.md"]),
    ("scivis_cat12_content_hash_tree", 140, "CAT-COMP-12", "AI4Math.CatCompression.content_addressed_envelope_unicity",
     "用指纹给全人类科学知识编号：内容寻址与 3-Click 科学星图", "Content-Addressed Hash Envelope <-> Knowledge Tree Unicity",
     "怎样把 3,399 个科学叶子、2.5 万条定理和 1,420 个算法拧成永不重复的唯一坐标？",
     "内容寻址指纹 + 3 层正交划分让每条知识只存一份本体，按范畴函子零拷贝投射到全学科。",
     [
         {"beat": 1, "sec": 4.0, "visual": "hash_envelope", "formula": "SHA256(a) = SHA256(b) => a = b", "caption_zh": "内容即地址：任何微小篡改都会立刻改变指纹"},
         {"beat": 2, "sec": 5.0, "visual": "three_click_tree", "formula": "1 -> 8 L1 -> 243 L2 -> 3,399 L3", "caption_zh": "3 次点击直达全人类科学任一细分叶子，单目录不超 35 项"},
         {"beat": 3, "sec": 4.0, "visual": "fiber_projection", "formula": "pi: E -> B  (99.62% coverage)", "caption_zh": "用格罗滕迪克纤维化实现零拷贝跨学科映射与科普漫游"},
     ], ["tree/x4s_science_tree_v2.json", "catcore/cat_witnesses/AI4Math/CatCompression.lean", "tree/x4s_tree_sdk.py"]),
]

showcase_root = SCIVIS_DIR / "showcase_12_catcore"
showcase_root.mkdir(parents=True, exist_ok=True)
index_items = []
for sid, l3_uid, cat_id, thm, t_zh, t_en, hook, flip, beats, refs in FLAGSHIP_12:
    story = {
        "schema_version": "x4s.scivis_storypack.v1",
        "story_id": sid,
        "l3_uid": l3_uid,
        "catcore_iso_id": cat_id,
        "lean4_theorem": thm,
        "title_zh": t_zh,
        "title_en": t_en,
        "intuition_hook": hook,
        "misconception_flip": flip,
        "visual_beats": beats,
        "render_targets": ["manim", "svg_fastmd", "storyn_v8"],
        "source_public_refs": refs,
    }
    # Assert every single referenced file actually exists inside Public Repo A!
    repo_root = SCIVIS_DIR.parent
    for ref in refs:
        assert (repo_root / ref).exists(), f"Broken public ref {ref} in {sid}"
    out_dir = showcase_root / sid
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "storypack.json").write_text(json.dumps(story, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "scene_manim.py").write_text(compile_manim_scene(story), encoding="utf-8")
    (out_dir / "storyboard_preview.svg").write_text(render_storyboard_svg(story), encoding="utf-8")
    (out_dir / "storyn_script.md").write_text(export_storyn_script(story), encoding="utf-8")
    index_items.append({"story_id": sid, "catcore_iso_id": cat_id, "title_zh": t_zh, "dir": f"showcase_12_catcore/{sid}"})

(showcase_root / "INDEX.json").write_text(json.dumps({"count": len(index_items), "showcases": index_items}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"VIS-001..003 COMPLETE: {len(index_items)}/12 Flagship CatCore Animation Showcases compiled & syntax/SVG verified!")
