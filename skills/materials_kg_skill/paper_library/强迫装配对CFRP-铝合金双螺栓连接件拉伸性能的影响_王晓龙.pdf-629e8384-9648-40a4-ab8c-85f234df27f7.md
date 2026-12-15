DOI：10.13801/j.cnki.fhclxb.20250407.003

# 强迫装配对 CFRP-铝合金双螺栓连接件拉伸性能的影响

![](images/55c7958d47076f275c11c5ac105e98dd70f5bbcd00df5b938d8e8392680a9265.jpg)  
分享本文

王晓龙<sup>1</sup>,谭景文<sup>1</sup>,袁旖<sup>1</sup>,李蕊<sup>2</sup>,杨旭东<sup>\*</sup> <sup>1</sup>

(1.中国民航大学　中欧航空工程师学院，天津 300300；2.中国民航大学　工程技术训练中心，天津 300300)

摘    要 ：碳纤维增强树脂基复合材料 (CFRP)易产生制造尺寸偏差，常常在连接界面中出现装配间隙，其中强迫装配是控制间隙的重要手段。本文以 CFRP-铝合金双螺栓单搭接连接件为研究对象，在强迫装配后进行准静态拉伸试验，利用数字图像相关 (DIC)技术和声发射 (AE)监测手段，同时开发能够准确预测复合材料损伤的 UMAT子程序进行数值模拟分析，研究了不同强迫装配条件对 CFRP-铝合金双螺栓连接件的承载性能、表面应变场变形及损伤演化的影响规律。结果表明，间隙高度和长度的增加会加剧强迫装配造成的初始损伤和应变集中，并在拉伸过程中加剧连接件二次弯曲及钉载分配不均现象，促使损伤快速扩展，最终导致极限载荷的下降；相比于理想装配的 CFRP-铝合金双螺栓连接件，间隙长度为 15 mm时，随着间隙高度从0.2 mm增加至 1.0 mm，强迫装配后极限载荷的下降由 1.79%增至 11.84%；间隙长度为 20 mm时，对应极限载荷的下降则由 3.09%增至 15.60%；而当间隙高度达到 0.6 mm及以上时，孔周损伤加速演化，呈现由单一损伤条带向多条损伤条带扩展的特征；最终失效模式均表现为主承力螺栓的净截面拉断和次承力螺栓的挤压损伤。

关键词：CFRP-铝合金螺栓连接；强迫装配；力学性能；渐进损伤；有限元方法

中图分类号 ：TB332

文献标志码： A

文章编号 ： 1000-3851(2026)03-1837-13

# Effect of forced assembly on the tensile performance of CFRP-aluminum alloy double-bolt joints

WANG Xiaolong<sup>1</sup> , TAN Jingwen<sup>1</sup> , YUAN Yi<sup>1</sup> , LI Rui<sup>2</sup> , YANG Xudong<sup>\*1</sup> (1. Sino-European Institute of Aviation Engineering, Civil Aviation University of China, Tianjin 300300, China; 2. Engineering Technology Training Center, Civil Aviation University of China, Tianjin 300300, China)

Abstract：When carbon fiber reinforced polymer (CFRP) composites are manufactured, they often exhibit dimensional variations. In the subsequent assembly process, assembly gaps frequently occur at the connection interface. The CFRP-aluminum alloy double-bolt single lap joint was used as the research object. Quasi-static tensile test after forced assembly, combined with digital image correlation (DIC) technology and acoustic emission (AE) monitoring At the same time, a UMAT subroutine was developed to accurately predict composite material damage for numerical simulation analysis. The effects of different forced assembly conditions on the bearing capacity, surface strain field deformation and damage evolution of CFRP-aluminum alloy double bolt connections were studied. The results show that the increase in gap height and length exacerbates the initial damage and strain concentration induced by forced assembly. It also intensifies secondary bending in the joint and increases the uneven bolt load ratio during tensile loading, accelerating damage propagation and ultimately reducing the ultimate load. Compared with ideally assembled CFRP-aluminum alloy double-bolt joints, when the gap length is 15 mm, the limit load reduction after forced assembly increases from 1.79% to 11.84% as the gap height rises from 0.2 mm to 1.0 mm. For a gap length of 20 mm, the corresponding reduction increases from 3.09% to 15.60%. When the gap height reaches 0.6 mm or above, the damage around the hole accelerates and the damage shows the characteristics of extending from a single damage stripe to multiple damage stripes. The final failure mode is manifested as the net section breakage of the main load-bearing bolts and the extrusion damage of the secondary load-bearing bolts.

Keywords： CFRP-aluminum bolted joints； forced assembly； mechanical performance； progressive damage；finite element method

碳纤维增强树脂基复合材料 (CFRP)因其出色的力学性能被广泛应用于航空航天领域，特别是在当前轻质高强的需求背景下逐步替代了部分金属材料<sup>[1-2]</sup>，因此 CFRP与金属的连接不可避免。其中，螺栓连接因其便于装配、结构稳定且能满足复杂载荷条件下的高强度要求等优点，已成为CFRP结构的主要连接方式之一<sup>[3-4]</sup>。

然而，受限于CFRP树脂基体固化收缩效应<sup>[5]</sup>、纤维-基体热膨胀系数各向异性<sup>[6]</sup> 及模具型面约束<sup>[7]</sup>等原因，致使 CFRP构件在装配过程中易在连接界面产生装配间隙。在一定间隙范围内，相较于存在成本高、工艺复杂等缺陷的填隙补偿法<sup>[8-9]</sup>，工程界倾向采用直接施加螺栓扭矩实现连接界面贴合的强迫装配工艺。然而强迫装配可能使 CFRP产生纤维、基体等多种损伤，对后续承载过程中的力学性能产生影响。因此，开展强迫装配对复合材料-金属螺栓连接结构力学性能的影响评估具有重要意义。

目前，国内外学者针对无间隙理想装配条件下 CFRP-金属螺栓连接结构拉伸性能的影响因素已开展较多研究工作。在试验条件下较难观测复合材料内部的损伤演化，学者们往往采用试验结合有限元模拟的方式开展复合材料损伤研究。贾云超等<sup>[10]</sup> 采用超声波损伤检测结合有限元Hashin损伤模型对比了不同螺栓头形式对 CFRP-金属拉伸性能的影响，研究表明凸头螺栓连接具有更好的拉伸承载能力。Wemming等<sup>[11]</sup> 使用数字图像相关技术 (DIC)结合 Iwan模型建立了准确反映 CFRP-铝合金螺栓连接件位移响应的模型，结果表明该模型能准确表征螺栓的力学行为。Cao等<sup>[12]</sup> 使用改进后的三维 Hashin准则开发了复合材料渐进损伤模型，并与试验结合研究了制孔精度对 CFRP-钛合金螺栓连接件静态拉伸损伤和失效的影响。Shan等<sup>[13]</sup>、张娇蕊等<sup>[14]</sup> 通过修正后的 准则和细观力学退化模型建立了考虑湿热影响的复合材料损伤模型，研究了湿热环境、搭接形式和几何参数对 CFRP-铝合金螺栓接头拉伸失效的影响。Kapidžić等<sup>[15]</sup> 基于 Olmedo 和Santiuste失效准则建立复合材料渐进损伤模型并同时建立金属弹塑性模型，研究了温度、载荷对CFRP-铝合金螺栓连接件拉伸性能的影响，进而评估机翼翼盒段螺栓连接处的力学行为。

此外，部分学者关注到了强迫装配对有间隙的 CFRP-金属螺栓连接结构力学性能的影响。Zhai 等<sup>[16-17]</sup> 通过 3D-DIC 测量不同强迫装配条件下 CFRP螺栓连接结构的面外变形和表面应变场，并利用光学显微镜观察轴承损伤情况，认为强迫装配引起了预应力以及加载偏心，从而显著削弱了 CFRP 螺栓连接件的有效承载强度。Qu等<sup>[18]</sup> 开发了三维 Hashin准则和指数退化准则相结合的渐进损伤模型，结果表明装配间隙的存在会改变螺栓与孔壁之间的接触条件，从而降低结构的整体拉伸性能。Yang等<sup>[19]</sup> 提出改进的弹簧-质量刚度模型，准确预测了含装配间隙和填隙补偿的 CFRP螺栓连接件刚度。

上述研究多将连接结构简化为单螺栓模型，与工程实际相差较大，如单螺栓模型的二次弯曲效应<sup>[20]</sup> 等问题难以反映工程实践中复杂受力特性。宋鑫等<sup>[21]</sup> 通过试验结合有限元模拟研究 CFRP多螺栓连接结构钉载分配规律，结果表明多螺栓连接结构的力学行为更为复杂。谢鸣九<sup>[22]</sup> 在研究中也提到，对于不对称连接形式，双螺栓连接相较单螺栓连接能更有效地减小偏心载荷引起的弯曲应力。然而，对于在强迫装配条件下的双螺栓连接结构方面的研究目前还鲜有报道。

针对上述问题，本工作旨在通过建立含有装配间隙的 CFRP-铝合金双螺栓连接结构模型，采用试验和仿真相结合的方法，对比分析强迫装配过程中不同装配间隙的应变分布及损伤情况，进而分析拉伸过程中的静强度、应变分布及渐进损伤情况，研究不同强迫装配条件对 铝合金双钉单剪螺栓连接结构拉伸失效和损伤演化的影响。

## 1    试验方案及模型构建

## 1. 1    试验方案

## 1.1.1    原材料及装配间隙构建方法

试件采用 CFRP-铝合金双钉单剪螺栓连接形式，拧紧力矩为 10 N·m，其中 CFRP 使用 T300 碳纤 维 /环 氧 树 脂 (USN15000/7901/RC33) 单 向 预 浸料通过热压罐制备，铺层方式为 [0/45/−45/90] ，单层厚度为 0.15 mm，材料性能参数如表 1所示。铝合金选用 7075-T651，螺栓材料为 TC4钛合金，其弹性模量为 110 GPa，泊松比为 0.3。其中 CFRP和铝合金板由芜湖钻石生产，钛合金螺栓由宝鸡中扬金属生产。为了确保试验过程中的夹持稳定，在试件的两侧各设置了 108 mm长的附板。试件的具体尺寸参数参照 ASTM D7248<sup>[23]</sup>，见图 1。

Table 1    Mechanical properties of composite material  
表 1    复合材料力学性能参数

<table><tr><td>Elastic constant</td><td>Value</td><td>Strength</td><td>Value</td></tr><tr><td> $E_{11}$ /GPa</td><td>126</td><td> $X_{T}$ /MPa</td><td>1 659</td></tr><tr><td> $E_{22}$ /GPa</td><td>9.92</td><td> $X_{C}$ /MPa</td><td>1 308</td></tr><tr><td> $E_{33}$ /GPa</td><td>9.92</td><td> $Y_{T}$ /MPa</td><td>85.6</td></tr><tr><td> $G_{12}$ /GPa</td><td>4.16</td><td> $Y_{C}$ /MPa</td><td>235</td></tr><tr><td> $G_{13}$ /GPa</td><td>4.16</td><td> $Z_{T}$ /MPa</td><td>51</td></tr><tr><td> $G_{23}$ /GPa</td><td>2.48</td><td> $Z_{C}$ /MPa</td><td>167</td></tr><tr><td> $v_{12}$ </td><td>0.246</td><td> $S_{12}$ /MPa</td><td>79</td></tr><tr><td> $v_{13}$ </td><td>0.246</td><td> $S_{13}$ /MPa</td><td>79</td></tr><tr><td> $v_{23}$ </td><td>0.48</td><td> $S_{23}$ /MPa</td><td>70</td></tr></table>

Notes: $E _ { i i }$ −The elastic modulus in each direction; $G _ { i j } \mathrm { - T h e }$ shear modulus in each direction; $\nu _ { i j }$ −The Poisson's ratio in each X ,Y ,Z i = Tdirection; −The strength in each direction, where i = Cindicates tensile strength, and indicates compressive strength; $S _ { i j }$ −The shear strength.

![](images/80f91ac46c52027f0b9cf5731a2cac02e6dd791aece84e3e9c52b44c6520eeb8.jpg)  
CFRP−Carbon fiber reinforced polymer; H −Height of the assembly gap; L −Length of the assembly gap; Φ−Bolt diameter  
图 1    T300碳纤维复合材料-铝合金双钉单剪连接示意图  
Fig. 1    Schematic diagram of T300 carbon fiber composite-aluminum alloy double-bolt single-shear connection

通过在 CFRP和铝合金连接界面之间加入开槽式刚性垫片，实现装配间隙的高度 $\left( H _ { 1 } \right)$ 和长度$\left( L _ { 1 } \right)$ 的控制，如图 1所示。刚性垫片的厚度可以精确调节间隙的高度 $\left( H _ { 1 } \right)$ ，垫片开槽的宽度则能够灵活调节间隙的长度 $\left( L _ { 1 } \right)$ 。连接件研究变量涉及两个间隙长度 15 mm和 20 mm，5个间隙高度0.2、0.4、0.6、0.8 和 1.0 mm，并固定其他试验变量。试样编号命名规则为 $^ { \ast } L _ { 1 } – H _ { 1 } ^ { \prime \prime }$ 无间隙试样命名“No gap”。

## 1.1.2    试验方法

采用 Instron-8803 电液伺服试验机对 CFRP-铝合金螺栓连接件进行准静态拉伸试验，设置拉伸速率 1 mm/min，上方夹持 CFRP，下方移动铝合金进行准静态拉伸试验，参照标准 ASTM D5961<sup>[24]</sup>及 Zhao 等 <sup>[25]</sup>、 Tang 等 <sup>[26]</sup> 和 Chang 等 <sup>[27]</sup>。 每 组 参数测试 个试样，确保试验结果的重复性和可靠性；试验过程中室温、湿度和压力等外界环境因

素保持一致。

本工作所使用的 监测系统是由Solutions 公 司 提 供 的 VIC-3D 系 统 ， 通 过 DIC 系统得到试样表面实时应变场。强迫装配过程中，由于在螺栓预紧力施加方向铝合金模量远大于复合材料模量，复合材料产生明显形变，故而本工作重点讨论复合材料强迫装配变形和损伤情况。

采用声发射技术监测材料内部裂纹或缺陷活动产生的声波信号，进而量化损伤演变。声发射设备采用 Mistras 公司 PCI-2检测系统。声发射监测系统使用探头为R-15，信号采集门槛值为40 dB。

## 1. 2    数值模型建立

## 1.2.1    有限元模型

在 ABAQUS有 限 元 分 析 软 件 隐 式 求 解 器(Standard) 模块中，建立与试验相对应的 CFRP-铝合金螺栓连接件有限元模型，如图 2所示。对CFRP、铝合金板和螺栓进行网格划分，单元类型均为八结点六面体减缩积分单元 (C3D8R)，并对CFRP、铝合金板孔周进行网格细化。

![](images/6c8e1f57878d32edec65048f4a0b718edf7987f0cd15c71b4e16ff7099c11beb.jpg)  
$u _ { x } , u _ { y }$ and u −Displacement in the x, y and z direction, respectively  
图 2    碳纤维增强树脂基复合材料 (CFRP)-铝合金双钉单剪螺栓连接有限元模型  
Fig. 2    Finite element model of carbon fiber reinforced polymer (CFRP) composites-aluminum alloy double-bolt single-shear bolted connection

CFRP、铝合金板、螺栓与刚性垫片之间建立面面接触对，接触方式为有限滑移，切向行为为“罚函数”，摩擦系数设置为 0.15；法向行为设置为“硬接触”。拉伸端约束y、z方向的平动自由度，施加x方向 5 mm 的拉伸位移。在 Standard模块中创建“Bolt Load”完成螺栓预紧力的施加。

## 1.2.2    复合材料渐进损伤模型

基于复合材料渐进损伤模型，编写 UMAT子程序以预测 CFRP的损伤演化及失效行为。采用改进的 Hashin失效准则判别受力状态下单元的损伤状态，结合突降型性能退化准则模拟失效单元性能衰减<sup>[28]</sup>。UMAT子程序中考虑 7种损伤形式，具体损伤和性能突降准则如表2、表3所示。

## 2    结果与讨论

## 2. 1    强迫装配过程对 CFRP-铝合金双螺栓连接件应变分布及损伤的影响

本小节针对 CFRP-铝合金螺栓连接件在强迫装配过程中引发的 CFRP局部损伤和应变分布问题展开讨论。通过 AE技术实现损伤的动态监测，AE 振铃计数定义为超过预设阈值的声发射信号振荡次数，其累计值为从加载起始至指定时间节点的损伤累积总量。振铃计数的显著峰值或累计值的突变代表材料内部损伤的急剧扩展<sup>[29]</sup>。

表 2    Hashin 失效准则  
Table 2    Hashin failure criteria

<table><tr><td>Failure mode</td><td>Failure criterion</td></tr><tr><td>Fiber tensile failure ( $\sigma_{11} > 0$ )</td><td> $\left( \frac{\sigma_{11}}{X_T} \right)^2 + \left( \frac{\sigma_{12}}{S_{12}} \right)^2 + \left( \frac{\sigma_{13}}{S_{13}} \right)^2 \geqslant 1$ </td></tr><tr><td>Fiber compressive failure ( $\sigma_{11} < 0$ )</td><td> $\left( \frac{\sigma_{11}}{X_C} \right)^2 \geqslant 1$ </td></tr><tr><td>Matrix tensile failure ( $\sigma_{22} > 0$ )</td><td> $\left( \frac{\sigma_{22}}{Y_T} \right)^2 + \left( \frac{\sigma_{12}}{S_{12}} \right)^2 + \left( \frac{\sigma_{23}}{S_{23}} \right)^2 \geqslant 1$ </td></tr><tr><td>Matrix compressive failure ( $\sigma_{22} < 0$ )</td><td> $\left( \frac{\sigma_{22}}{Y_C} \right)^2 + \left( \frac{\sigma_{12}}{S_{12}} \right)^2 + \left( \frac{\sigma_{23}}{S_{23}} \right)^2 \geqslant 1$ </td></tr><tr><td>Delamination failure (tensile) ( $\sigma_{33} > 0$ )</td><td> $\left( \frac{\sigma_{33}}{X_C} \right)^2 + \left( \frac{\sigma_{13}}{S_{13}} \right)^2 + \left( \frac{\sigma_{23}}{S_{23}} \right)^2 \geqslant 1$ </td></tr><tr><td>Delamination failure (compressive) ( $\sigma_{33} < 0$ )</td><td> $\left( \frac{\sigma_{33}}{Z_C} \right)^2 + \left( \frac{\sigma_{13}}{S_{13}} \right)^2 + \left( \frac{\sigma_{23}}{S_{23}} \right)^2 \geqslant 1$ </td></tr><tr><td>Fiber-matrix shear failure ( $\sigma_{11} < 0$ )</td><td> $\left( \frac{\sigma_{11}}{X_C} \right)^2 + \left( \frac{\sigma_{12}}{S_{12}} \right)^2 + \left( \frac{\sigma_{13}}{S_{13}} \right)^2 \geqslant 1$ </td></tr></table>

Note: $\sigma _ { i i }$ represents normal stress in each direction, and $\sigma _ { i j }$ represents shear stress in each direction.

表 3    材料性能突降退化准则  
Table 3    Material property sudden degradation criteria

<table><tr><td>Failure mode</td><td>Fiber failure</td><td>Matrix failure</td><td>Fiber-matrix shear failure</td></tr><tr><td> $E_{11}$ </td><td>0.1</td><td></td><td>—</td></tr><tr><td> $E_{22}$ </td><td>0.4</td><td>—</td><td>—</td></tr><tr><td> $E_{33}$ </td><td>0.4</td><td>0.4</td><td>—</td></tr><tr><td> $G_{12}$ </td><td>0.2</td><td>0.4</td><td>0.12</td></tr><tr><td> $G_{13}$ </td><td>0.2</td><td>—</td><td>—</td></tr><tr><td> $G_{23}$ </td><td>0.2</td><td>0.2</td><td>0.2</td></tr><tr><td> $v_{12}$ </td><td>0.001</td><td>0.001</td><td>0.001</td></tr><tr><td> $v_{13}$ </td><td>0.001</td><td>0.001</td><td>—</td></tr><tr><td> $v_{23}$ </td><td>0.001</td><td>—</td><td>0.001</td></tr></table>

对强迫装配过程中所有试样进行 AE监测，图 3(a)\~3(e) 呈现关键装配间隙参数下 AE 振铃计数与累计振铃计数随加载进程的演化规律。图3(f)统计了关键试样的总累计振铃计数，当间隙长度与高度同步增加时，强迫装配引发的内部损伤在加载进程中呈现指数型增长趋势，但累计振铃计数未达到峰值，说明 CFRP尚未失效。间隙高度达到 0.4 mm时，累计振铃计数增幅开始增大，此时 CFRP 已产生宏观可检损伤；当间隙高度增至0.8 mm时，累计振铃计数较前参数提升 4倍，并伴随 CFRP发出清脆的声响，证实此时 CFRP内部已形成严重的装配损伤。这是由于在强迫装配过程中，随着间隙高度的增加，孔壁受到更大的挤压力并产生变形，易诱发 CFRP 基体开裂、纤维断裂及界面脱粘等损伤。

![](images/cbe525a1e56e4d7ea5eb263097e39470a01814dbea952d91dc418175c63decec.jpg)

![](images/f50392eb77e0c8aca820cb3bed607cf1ae8dd7d46f0ae9958f78f7a111f0cd8f.jpg)

![](images/cc77cd989fad250fee2e0d50a6155d52a049fec0a5304813789cb83aee4e795e.jpg)

![](images/fc0e3d32b2a249377a4e462b59bb6d7dd8652890ac60ced36b3891cce8a3e4a4.jpg)

![](images/cd31755cb0a77a28beef5e00027c68ca7b9d382e2337387364be25d41980a030.jpg)

![](images/fe9bf0d6aeb590aa775f9e3b2b2fd15a951d0d4351ce556fa9016f76f79f9ded.jpg)  
图 3    不同间隙尺寸试样振铃计数和累计振铃计数随加载进程变化曲线：(a) 无间隙；(b) 15-0.6；(c) 20-0.6；(d) 15-1.0；(e) 20-1.0；(f) 累计振铃计数随装配间隙尺寸变化曲线(试样编号命名规则为 $" L _ { 1 } \ – H _ { 1 } ^ { \ \prime \ }$ ，L 、H 分别为间隙长度和高度)  
Fig. 3    Variation of ring count and cumulative ring count with loading progress for samples with different gap sizes: (a) No gap; (b) 15-0.6; (c) 20-0.6; (d) 15-1.0; (e) 20-1.0; (f) Cumulative ring count variation with assembly gap size (The specimen naming convention is $" L _ { 1 } \ – H _ { 1 } "$ where L and H represent the gap length and height, respectively)

图 4为通过 DIC 观测和有限元模拟对 CFRP-铝合金螺栓连接件在强迫装配后的应变分布结果。可以看出，不同装配条件下的试验和仿真表面应变场基本趋势相同，其中含较大间隙的连接件由于有限元模型简化摩擦系数，与真实试验的动态接触状态有所差别，导致表面应变集中范围试验值相较模拟偏大。应变从螺栓孔边缘向外逐渐降低，应变集中区域主要分布在螺栓孔上下两端，且最大应变出现在两个螺栓之间的位置。随着间隙高度的增加，螺栓孔周围的应变集中范围逐渐扩大，同时最大应变明显升高；随着间隙长度的增大，高应变区域进一步沿孔周扩展。这是由于两个螺栓共同承受预紧力，并通过螺栓和孔壁的接触传递力。在装配间隙较大的情况下，强迫装配时螺栓与孔壁的接触发生非均匀滑移，两个螺栓之间的应力传递区域内形成更高的局部应变，进而导致最大应变出现在两个螺栓之间的位置。

结合 AE结果可知，应变集中区域的扩大对应复合材料内部的损伤累积。

基于双螺栓孔应变分布的对称特性，本研究重点考察靠近约束端的螺栓孔周围 4个特征点(距孔心 1D距离，分别记为 1、2、3、4号测点)的应变变化规律 (图 5)。结果表明，随着间隙尺寸增大，各测点应变呈非线性增长，其中 1号、3号测点的应变大于 2号、4号测点，且由于螺栓间的耦合作用，3号测点的应变量最大。当间隙高度达到 0.4 mm时，各测点应变较无间隙试样激增 3\~10倍，此间隙高度与 AE累计振铃计数的突增点相吻合，表明此时复合材料结构已发生不可逆损伤，后续承载将面临过早失效风险。

## 2. 2    强迫装配对 CFRP-铝合金双螺栓连接件极限载 荷的影响

图 6为理想装配条件下 CFRP-铝合金螺栓连接件位移-载荷曲线，将该曲线分为 5个阶段进行

(b)

(c)  
(a)  
![](images/4df192dff86261a7105b2c226e6f2d1c3afa655fcb89c1c9f8abcc270fcdfeb5.jpg)

![](images/6129591b667670c084f0cc7529303f2c9586b135a97aef028f290377354c9f94.jpg)

![](images/e957e7eff5cf061a2c62e75c4ff05593259bd32a40415370a732b207361cba31.jpg)

ε−Strain  
![](images/fff5d8c51d87bd257543746a092fd197642a2adf1c7773936c7b46ce0cd886db.jpg)  
图 4    不同间隙尺寸下强迫装配后复合材料表面应变场：((a), (b)) DIC 观测间隙长度 15 mm、20 mm；((c), (d)) 仿真模型间隙长度 15 mm、20 mm Fig. 4    Surface strain field of composites after forced assembly under different gap sizes: ((a), (b)) DIC observation, gap length 15 mm, 20 mm; ((c), (d)) Simulation model, gap length 15 mm, 20 mm

分析，这与之前研究得出的结论相同<sup>[30]</sup>。第一阶段，由于预紧力导致复合材料接触面产生静摩擦力，承受轻微拉伸载荷；第二个阶段，随着载荷的增大，接触界面的静摩擦力被抵消，复合材料板之间开始发生相对滑动，滑移量与螺栓与孔之间的间隙相关；在第三阶段，螺栓与孔壁完全接触，载荷传递效率显著提高，接头刚度稳定，表现出线性弹性响应；在第四阶段，拉伸载荷进一步增加，孔周的复合材料在局部高应力下发生损伤，包括纤维断裂、基体开裂和剪切损伤的扩展；在第五阶段，复合材料孔周损伤累积至极限，接头承载能力开始下降。

表4总结了本工作中对不同间隙尺寸下CFRP-铝合金螺栓连接件极限载荷的试验和模拟结果。其中试验与模拟误差控制在 10%以内，验证了有限元模型在研究强迫装配方面的有效性。其中模型与试验的误差可能来源于实际装配间隙与设定值存在微小偏差。另一方面，随着间隙高度和长度的增大，CFRP-铝合金螺栓连接件的极限载荷呈现显著下降的趋势。相比无间隙理想装配连接件，间隙长度为 15 mm时，随着间隙高度从0.2 mm增加至 1.0 mm，强迫装配后极限载荷下降由 1.79% 增至 11.84%；间隙长度为 20 mm 时，对应极限载荷下降则由 3.09% 增至 15.60%。结合DIC和AE分析，间隙位置的应变集中和强迫装配损伤是导致极限载荷下降的主要因素。随着间隙尺寸的增大，更容易产生强迫装配损伤，导致在螺栓孔周应变的集中现象更加显著，应变集中的区域进一步扩展。

为有效预测不同的间隙尺寸参数螺栓连接件在强迫装配条件下的极限载荷，表 5采用 Logistic模型对不同装配间隙尺寸对应的极限载荷进行非线性拟合，间隙长度 15 mm和间隙长度 20 mm拟合曲线函数及相关系数如表所示，曲线处于 95%置信区间，且相关系数分别为 0.998、0.999，验证了 Logistic 模型的准确性。

图 7为该模型不同间隙长度条件下的拟合曲线，间隙长度15 mm拟合曲线函数为 $y = 1 8 . 7 7 0 0 7 +$ $( 2 2 . 3 7 2 6 9 - 1 8 . 7 7 0 0 7 ) / ( 1 + ( x / 0 . 6 0 8 7 9 ) ^ { 2 . 2 2 5 2 5 } )$ ，间隙长度 20 mm拟合曲线函数为 $y = 1 8 . 1 4 1 5 6 + ( 2 2 . 3 8 -$ $1 8 . 1 4 1 5 6 ) / ( 1 + ( x / 0 . 4 6 0 8 9 ) ^ { 2 . 0 3 8 7 7 } $ )。可以发现，在不同间隙长度下，间隙高度 0.2 mm以内对极限载荷的影响较小，极限载荷下降幅度在 3.09% 以内，此时虽然间隙存在，但螺栓与孔壁之间仍保持较好的接触，且并未造成显著的应力集中和明显的强迫装配损伤；间隙高度 0.2 mm到 0.8 mm时，

(a)  
![](images/f5e709260be22643cc401f5967bdd7352147390a1a4d6f960c104a84d4ded0e0.jpg)

![](images/06f14784a46f98d45b5b47573fbcb0a57057da089605295be3b860da8e5b7b46.jpg)

图 6    理想装配条件下 CFRP-铝合金螺栓连接件位移载荷曲线  
![](images/200465d4e60e88d1923f246e756d27d07a62c9a997d6a094b20238b6235952d4.jpg)

![](images/a122565648f77cf013bc923ebc4887f5adbd5fde890bf445f3e91f59776e2d64.jpg)  
图 5    应变提取位置及不同间隙长度强迫装配应变曲线：(a) 应变提取位置示意图；(b) 间隙长度 15 mm；(c) 间隙长度 20 mm

极限载荷的下降速度加快，表明结构开始受到明显影响，加剧了螺栓孔周的应变集中，这可能是由于较大装配间隙加剧了连接件的二次弯曲效应，导致结构的承载能力下降；而间隙高度 0.8 mm到 1.0 mm时，极限载荷的下降幅度逐渐稳定，这可能是由于局部损伤已趋于饱和，说明结构的破坏模式趋于稳定。

Fig. 5    Strain extraction positions and strain curves under forced assembly for different gap lengths: (a) Schematic of strain extraction positions; (b) Gap length 15 mm; (c) Gap length 20 mm  
Fig. 6    Displacement-load curve of CFRP-aluminum alloy bolted join under ideal assembly conditions  
表 4    不同装配间隙尺寸 CFRP-铝合金螺栓连接件拉伸极限载荷比较  
Table 4    Comparison of tensile ultimate load for CFRPaluminum hybrid joints with different assembly gap sizes

<table><tr><td>Specimen ID</td><td>Maximum load average/kN</td><td>Performance degradation/%</td><td>Simulate maximum load/kN</td><td>Error/%</td></tr><tr><td>No-gap</td><td>22.38</td><td>—</td><td>23.83</td><td>6.48</td></tr><tr><td>15-0.2</td><td>21.98</td><td>1.79</td><td>23.60</td><td>7.37</td></tr><tr><td>15-0.4</td><td>21.49</td><td>3.98</td><td>22.70</td><td>5.63</td></tr><tr><td>15-0.6</td><td>20.54</td><td>8.23</td><td>21.59</td><td>5.11</td></tr><tr><td>15-0.8</td><td>20.03</td><td>10.51</td><td>19.82</td><td>1.04</td></tr><tr><td>15-1.0</td><td>19.73</td><td>11.84</td><td>19.44</td><td>1.47</td></tr><tr><td>20-0.2</td><td>21.69</td><td>3.09</td><td>22.71</td><td>4.70</td></tr><tr><td>20-0.4</td><td>20.49</td><td>8.45</td><td>22.65</td><td>9.65</td></tr><tr><td>20-0.6</td><td>19.84</td><td>11.35</td><td>20.78</td><td>4.20</td></tr><tr><td>20-0.8</td><td>19.11</td><td>14.62</td><td>20.41</td><td>6.80</td></tr><tr><td>20-1.0</td><td>18.89</td><td>15.60</td><td>19.88</td><td>5.24</td></tr></table>

## 强迫装配对 铝合金双螺栓连接件拉伸表面应变的影响

为比较不同强迫装配条件对 CFRP-铝合金螺栓连接件拉伸表面应变的影响，统一选取加载载荷为 20 kN 的状态进行分析。当某些间隙条件下的极限载荷低于 20 kN时，则采用该间隙对应的极限载荷。图 8展示了在不同强迫装配条件下DIC与有限元模拟得到的复合材料表面应变场的变化情况，可以看出，有限元模拟结果与 DIC 具有类似的应变集中区域和分布规律，说明仿真模型可以准确预测结构的表面应变。

表 5    各间隙长度拟合曲线函数及相关系数  
Table 5    Fitted curve functions and correlation coefficients for each clearance length

<table><tr><td>Item</td><td>Clearance length 15 mm</td><td>Clearance length 20 mm</td></tr><tr><td>Fitted curve function</td><td> $y = {18.77007} + \frac{{22.37269} - {18.77007}}{{1} + {\left( x/{0.60879}\right) }^{2.22525}}$ </td><td> $y = {18.14156} + \frac{{22.38} - {18.14156}}{{1} + {\left( x/{0.46089}\right) }^{2.03877}}$ </td></tr><tr><td>Correlation coefficient  ${R}^{2}$ </td><td>0.998</td><td>0.999</td></tr></table>

Note: y represents the fitted ultimate load, and x represents the clearance height.

(a)  
图 8    不同间隙尺寸下拉伸过程复合材料表面应变场：((a), (b)) DIC 观测间隙长度 15 mm、20 mm；((c), (d)) 仿真模型间隙长度 15 mm、20 mm Fig. 8    Surface strain field of composites during tensile process under different gap sizes: ((a), (b)) DIC observation, gap length 15 mm, 20 mm; ((c), (d)) Simulation model, gap length 15 mm, 20 mm  
![](images/3305affc8350b460351a5bb24702a62a91a2a2f61c26718127deda919c23c112.jpg)

![](images/0c1c81b302614d1f11732f8bf33fd9ae4324ba48e26f0f5302a68df2550cd91d.jpg)  
图 7    不同间隙尺寸极限载荷拟合曲线及 95%置信区间：(a) 间隙长度 15 mm；(b)间隙长度 20 mm  
Fig. 7    Fitting curves of ultimate load for different gap sizes and 95% confidence interval: (a) Gap length 15 mm; (b) Gap length 20 mm

仿真和 DIC结果均表明，两种间隙长度的CFRP-铝合金螺栓连接件应变集中区域主要出现在靠近 CFRP约束端的螺栓周围，呈水平对称分布，因此定义靠近 CFRP约束端的螺栓为主承力螺栓，则另一螺栓为次承力螺栓。主承力螺栓孔周应变分布呈现由孔周向拉伸方向与板宽方向扩展的“八”字形；次承力螺栓孔周上端受拉，下端受压。这是由于主承力螺栓更靠近约束端，载荷首先传递到主承力螺栓，相较次承力螺栓孔周产生较大的应力集中。

![](images/9c81beff2f2ac4b0e8d9c0af78ec57179883d9af16d66b338c05422c1a0d446b.jpg)

随着间隙高度和长度逐渐增加，应变也随之沿板宽方向扩展。这是由于装配时造成的孔周损伤随着拉伸载荷的加载发生扩展，较大的装配间隙导致更显著的孔周损伤，进而在拉伸加载阶段损伤区域进一步扩大。在间隙高度达到 0.4 mm以上时，主承力螺栓孔周下方出现明显宏观损伤，并伴随产生较为明显的二次弯曲现象，说明此强迫装配条件下的连接件由于装配时造成的孔周损伤导致螺栓与孔壁接触状态的改变和局部应力集中更加严重，从而影响连接件的整体拉伸性能。

![](images/0a0247b70ad29e312f800e3b2a5bcac0afdbfd17c56d84c9143454ef505a1002.jpg)

![](images/83b51310c74bd706bf06ee28a9b02b0428e85e9a379211853bc9f0afd1473f26.jpg)

![](images/0a542dc9b34c36ffe9ef71f427ec35a727ff49740008c8302718e8f674a2bf2e.jpg)

在拉伸过程中，由于装配间隙的存在和单搭接接头载荷的偏心作用，CFRP-铝合金螺栓连接件会产生二次弯曲现象，从而导致 CFRP产生面外位移<sup>[31]</sup>。图 9(a)为有限元模型中提取面外位移的路径，通过 CFRP面上一条特定路径，分析其面外位移分布特性及随装配间隙变化的规律，图9(b)和图9(c)为不同间隙尺寸面外位移的比较。可以发现，无间隙理想装配和强迫装配条件下，连接件都出现了较为明显的二次弯曲。与无间隙试样相比，强迫装配试样随着装配间隙高度的增加，面外位移逐渐增大，且在更长的间隙长度下，面外位移幅值的增加更加突出。该结论验证了相关文献<sup>[17]</sup>。其中，面外位移的极值点位于最远离主承力螺栓孔的位置，这是由于远离主承力螺栓的区域约束条件较弱。对于间隙高度 0.2 mm的螺栓连接结构，面外位移较小，且沿路径分布较为均匀，表明此装配间隙下结构之间的接触较好。间隙高度 0.6 mm以上的连接结构载荷传递效率下降，板材之间的对齐程度降低，增加了螺栓倾斜和孔边应力分布的不均匀性，证实了上文提到极限载荷的下降原因。

## 2. 4    强迫装配对 CFRP-铝合金双螺栓连接件钉载分 配的影响

在极限载荷时刻下，从有限元模型中提取CFRP与螺栓之间的接触面压力分布，计算各螺栓所承受的载荷大小，将不同装配间隙下主承力螺栓与次承力螺栓的载荷比例作为双螺栓连接结构的钉载分配指标，进一步分析强迫装配对连接结构螺栓受载分配规律的影响。图 10为不同强迫装配条件下钉载分配的变化趋势，由图 10(a)可以看出，在间隙长度为 的情况下，随着间隙高度的增加，主承力螺栓的受载分配比例逐渐增大，表明间隙高度的增加会进一步加剧主次螺栓间的钉载不均匀性。这是由于主承力螺栓与孔边接触的挤压力先于次承力螺栓，导致主承力螺栓在载荷传递过程中承担更多的载荷，而次承力螺栓因装配间隙的存在导致接触迟滞，从而分担的载荷较少。根据图 ，间隙长度为时，规律与间隙长度为 15 mm相似，但相较间隙长度为 15 mm的钉载比例相差更大。由于钉载分配不均性，结构拉伸失效时主承力螺栓破坏表现大于次承力螺栓，且主承力螺栓此钉载分配变化规律同时验证了图 8各间隙尺寸应变情况的合理性。

![](images/283fc26593f6df08b765ba1edd153dd6a7ce84ce8bd781e6ebbfc761598686d9.jpg)

![](images/21d57b4fecd0cde607e41aa0e1c7b41ad880e786f1602b3d3cb1b496898bc3d7.jpg)

![](images/aa9febfd3ecad572542f600f569502471ec0d4b8a5d79a93c4ea622465d0811e.jpg)  
图 9    不同间隙尺寸的面外位移：(a)面外位移路径选择示意图；(b)间隙长度15 mm的面外位移；(c)间隙长度 20 mm 的面外位移  
Fig. 9    Out-of-plane displacement under different gaps: (a) Schematic of out-of-plane displacement path selection; (b) Out-of-plane displacement for gap length 15 mm; (c) Out-of-plane displacement for gap length 20 mm

![](images/76364ae90642ab80f98321f1db90ec4c7bf92d7021c9beea7b21f27ec99ef871.jpg)

![](images/bcaaef6d911cba6feabcfe8e6faad28d207da1b2da070b0a06a017c53824eebe.jpg)  
图 10    不同间隙下极限载荷处钉载分配比例变化规律  
Fig. 10    Variation of bolt load distribution ratios at ultimate load for different gap sizes

## 2. 5    强迫装配对 CFRP-铝合金双螺栓连接件孔周渐 进损伤的影响

表 6为无间隙理想装配条件下 CFRP螺栓孔周三类损伤演化过程，即纤维损伤、基体损伤和纤维-基体剪切损伤演化过程。其中 CFRP外表面三类损伤中，纤维损伤占据主导。主承力螺栓因承受较大的轴向载荷，导致其周围的纤维损伤、基体损伤、纤维 基体剪切损伤都更显著。在加载初期可以观察到损伤首先出现在靠近主承力螺栓受力侧的孔边区域，且由于强迫装配，CFRP两个孔周已经出现基体损伤；损伤演化阶段，主承力螺栓孔周首先出现挤压损伤，并且损伤开始沿板宽方向扩展，此时位移-载荷曲线开始出现波动；加载至极限载荷时，此时观察到 CFRP 纤维损伤已沿板宽方向扩展至板的边缘，整块板几近完全失效。其失效模式从主承力螺栓孔周向宽度方向扩展，与试验观察一致。

表 7展示了不同强迫装配条件对复合材料孔周渐进损伤的影响，为更直观地展示多个间隙参数下的渐进损伤过程，将纤维损伤、基体损伤和纤维-基体剪切损伤合并为一个损伤变量进行展示，并且从每组间隙高度中直接选择 0.2 mm(小间隙)、0.6 mm(中间隙)、1.0 mm(大间隙) 3 个间隔均匀的值。

不同强迫装配条件下的连接件最终的失效模式都为主承力螺栓的净截面拉断和次承力螺栓的挤压损伤，并伴随不同程度的装配损伤。在损伤起始阶段，CFRP孔周产生较为对称的强迫装配损伤，且集中在 CFRP与螺帽接触位置，即应力集中区。损伤程度随间隙尺寸增大而增大，再次验证了图 3损伤监测情况。在损伤演化与失效阶段，装配间隙高度 0.2 mm时，损伤扩展路径与无间隙理想装配连接件基本一致，损伤路径相对单一，沿主损伤条带扩展。在间隙高度达到 0.6 mm以上时，损伤扩展速率显著加快，损伤扩展速率的增加与结构承载性能的下降相对应。主承力螺栓孔周损伤面积进一步增大，次承力螺栓孔周损伤面积增幅略小。原因是较大间隙造成的二次弯曲现象和钉载分配不均性加剧的耦合作用，导致损伤更趋向在主承力螺栓孔周扩展。此外，其损伤扩展路径表现出由单一损伤条带向多条损伤条带分散扩展的特征，且沿着板宽方向分散扩展。原因是由于间隙高度达到 0.6 mm以上的连接件孔周的装配损伤较为明显，在后续加载过程中该损伤成为损伤扩展的起始点，使得损伤沿多个路径扩展。

## 3    结 论

针对碳纤维增强树脂复合材料 (CFRP)-铝合金螺栓连接件开展了不同间隙尺寸下的强迫装配过程研究和静力学测试，并结合渐进损伤模型进行数值模拟分析，主要有以下结论：

(1)强迫装配过程中，强迫装配引发的 CFRP内部损伤在加载进程中呈现指数型增长趋势，应变集中区域主要分布在螺栓孔上下两端，且最大应变出现在两个螺栓之间的位置。间隙高度达到0.4 mm时，损伤信号与应变增幅变大，此时CFRP已产生宏观可检损伤。

表 6    无间隙理想装配条件下 CFRP 螺栓孔周三类损伤演化过程  
Table 6    Evolution process of three types of damage around CFRP bolt holes under ideal gap-free assembly conditions

<table><tr><td rowspan="2">Damage mode</td><td colspan="3">Process</td></tr><tr><td>Damage initiation</td><td>Damage evolution</td><td>Final failure</td></tr><tr><td>Fiber damage</td><td></td><td></td><td></td></tr><tr><td>Matrix damage</td><td></td><td></td><td></td></tr><tr><td>Fiber-matrix shear damage</td><td></td><td></td><td></td></tr></table>

表 不同强迫装配条件下 螺栓孔周的渐进损伤过程  
Table 7    Progressive damage process around CFRP bolt holes under different forced assembly conditions

<table><tr><td rowspan="2">Specimen ID</td><td colspan="3">Process</td></tr><tr><td>Damage initiation</td><td>Damage evolution</td><td>Final failure</td></tr><tr><td>15-0.2</td><td></td><td></td><td></td></tr><tr><td>15-0.6</td><td></td><td></td><td></td></tr><tr><td>15-1.0</td><td></td><td></td><td></td></tr><tr><td>20-0.2</td><td></td><td></td><td></td></tr><tr><td>20-0.6</td><td></td><td></td><td></td></tr><tr><td>20-1.0</td><td></td><td></td><td></td></tr></table>

(2)相比无间隙理想装配连接件，间隙长度为15 mm 时，随着间隙高度从0.2 mm 增加至1.0 mm，强迫装配后极限载荷下降由 1.79%增至 11.84%；间隙长度为 20 mm时，对应极限载荷下降则由3.09%增至 15.60%；建立了连接件极限载荷拟合曲线，能够准确预测不同间隙尺寸参数的极限载荷。

(3)在拉伸加载过程中，强迫装配加剧了连接件二次弯曲和钉载分配不均现象，导致孔周应变和面外位移进一步增大，主承力螺栓孔应变集中更为明显；而间隙高度 0.2 mm的螺栓连接结构接近无间隙理想装配，结构之间接触较好。

( )建立的考虑强迫装配 铝合金连接件模型可准确预测拉伸失效载荷及损伤演化过程。强迫装配均在拉伸加载过程中损伤起始、演化及最终失效过程中起到了关键作用，其装配间隙高度和长度加速了孔周渐进损伤过程，最终失效模式为主承力螺栓的净截面拉断和次承力螺栓的挤压损伤。

## 参考文献:

杜善义, 关志东. 我国大型客机先进复合材料技术应对策略思[1] 考 [J]. 复合材料学报, 2008, 25(1): 1-10. DU Shanyi, GUAN Zhidong. Strategic considerations for development of advanced composite technology for large commercial aircraft in China[J]. Acta Materiae Compositae Sinica, 2008, 25(1): 1-10(in Chinese).

2]秦铭泽 张伟涛姬晓晨 等复合材料在我国航空航天与轨道交通领域中的应用研究 [J]. 热加工工艺, 2024, 53(6): 6-9.QIN Mingze, ZHANG Weitao, JI Xiaochen, et al. Applica-tion research of composite materials in aerospace and railtransit in China[J]. Hot Working Technology, 2024, 53(6):6-9(in Chinese).

DHÔTE J X, COMER A J, STANLEY W F, et al. Study of the[ 3 ] effect of liquid shim on single-lap joint using 3D digital image correlation[J]. Composite Structures, 2013, 96: 216-

225.

山美娟, 赵丽滨. 复合材料螺栓连接的增强设计与分析研究进[4] 展 [J]. 复合材料学报, 2023, 40(7): 3771-3784. SHAN Meijuan, ZHAO Libin. Research progress in reinforcement design and analysis of composite bolted joints[J]. Acta Materiae Compositae Sinica, 2023, 40(7): 3771-3784(in Chinese).

甘建业, 胡伟叶, 张艺澄, 等. 变厚度树脂基复合材料构件固化[5] 变形数值模拟与影响因素分析 [J]. 复合材料学报, 2023, 40(7): 4195-4209. GAN Jianye, HU Weiye, ZHANG Yicheng, et al. Numerical simulation and influence factors analysis of cure-induced distortions in resin matrix composites with variable thickness[J]. Acta Materiae Compositae Sinica, 2023, 40(7): 4195-4209(in Chinese).

胡义龙, 高进城, 殷洪, 等. 不完全固化碳纤维/乙烯基酯复合材[ 6 ]料 水 热 老 化 后 热 学 /力 学 性 能 [J]. 复 合 材 料 学 报 , 2025,42(11): 6274-6288HU Yilong, GAO Jincheng, YIN Hong, et al. Thermal/mecha-nical properties of incompletely cured carbon fiber/vinylester composites after hydrothermal aging[J]. Acta Materi-ae Compositae Sinica, 2025, 42(11): 6274-6288(inChinese).

陈恒, 马秀菊, 孙龙港, 等. 复合材料固化变形预测及模具型面[7] 优化 [J]. 复合材料科学与工程, 2025(8): 104-110. CHEN Heng, MA Xiuju, SUN Longgang, et al. Prediction of composite material cure deformation and mold surface optimization[J]. Composites Science and Engineering, 2025(8): 104-110(in Chinese).

叶鑫, 安鲁陵, 岳烜德, 等. 填隙补偿对碳纤维/环氧树脂复合材[8] 料-铝合金装配结构力学性能的影响 [J]. 复合材料学报, 2020, 37(9): 2183-2199. YE Xin, AN Luling, YUE Xuande, et al. Effect of gap-filling compensation on mechanical properties of carbon fiber/epoxy composite-aluminum assembly structure[J]. Acta Materiae Compositae Sinica, 2020, 37(9): 2183- 2199(in Chinese).

岳烜德, 安鲁陵, 云一珅, 等. 液体垫片对复合材料装配结构应[9] 力和应变的影响 [J]. 复合材料学报, 2018, 35(10): 2665-2677. YUE Xuande, AN Ruling, YUN Yishen, et al. Effect of liquid shim on stress and strain of composite assembly structure[J]. Acta Materiae Compositae Sinica, 2018, 35(10): 2665-2677(in Chinese).

贾云超, 关志东, 宋晓君. 复合材料-金属机械连接性能研[10] 究 [J]. 玻璃钢/复合材料, 2015(4): 66-70, 10. JIA Yunchao, GUAN Zhidong, SONG Xiaojun. Study on performance of composite-metal mechanical joints[J]. Fiberglass/Composite Materials, 2015(4): 66-70, 10(in Chinese).

[11] WEMMING H, LINDSTRÖM S B, JOHANSSON L, et al.

Modelling and experimental parameter identification for fasteners in composite-aluminium bolted structures[J]. Composite Structures, 2023, 323: 117464.

CAO Y, CAO Z, ZUO Y, et al. Numerical and experimental[12] investigation of fitting tolerance effects on damage and failure of CFRP/Ti double-lap single-bolt joints[J]. Aerospace Science and Technology, 2018, 78: 461-470.

SHAN M, ZHAO L, HUANG W, et al. Effect mechanisms of[13] hygrothermal environments on failure of single-lap and double-lap CFR Effect mechanisms of hygrothermal environments P-aluminum bolted joints[J]. Computer Modeling in Engineering & Sciences, 2020, 123(1): 101-127.

张娇蕊, 山美娟, 黄伟, 等. 湿热环境对 CFRP 复合材料-铝合金[14] 螺栓连接结构静力失效的影响 [J]. 复合材料学报, 2021, 38(7): 2224-2233. ZHANG Jiaorui, SHAN Meijuan, HUANG Wei, et al. Effects of hygrothermal environment on quasi-static failure of CFRP composite aluminum alloy bolted joints[J]. Acta Materiae Compositae Sinica, 2021, 38(7): 2224-2233(in Chinese).

KAPIDŽIĆ Z, NILSSON L, ANSELL H. Finite element mode-[15] ling of mechanically fastened composite-aluminum joints in aircraft structures[J]. Composite Structures, 2014, 109: 198-210.

ZHAI Y, QU H, LI R, et al. Effect of forced assembly on bear-[16] ing performance of single-lap, countersunk composite bolted joints−Part Ⅰ: Experimental investigation[J]. Composite Structures, 2023, 319: 117201.

ZHAI Y, LI D, LI X, et al. An experimental study on the[17] effect of joining interface condition on bearing response of single-lap, countersunk composite-aluminum bolted joints[J]. Composite Structures, 2015, 134: 190-198.

QU H, LI D, LI R, et al. Effect of forced assembly on bearing[18] performance of single-lap, countersunk composite bolted joints−Part Ⅱ: Numerical investigation[J]. Composite Structures, 2023, 319: 117169.

YANG Y, LIU X, WANG Y, et al. An enhanced spring-mass[19] model for stiffness prediction in single-lap composite joints with considering assembly gap and gap shimming[J]. Composite Structures, 2018, 187: 18-26.

OLMEDO A, SANTIUSTE C, BARBERO E. An analytical[20] model for the secondary bending prediction in single-lap composite bolted-joints[J]. Composite Structures, 2014, 111: 354-361.

宋鑫, 李伟, 李桐, 等. 复合材料多排钉连接结构钉载分配规[21]律 [J]. 复合材料学报, 2024, 41(4): 2148-2156.SONG Xin, LI Wei, LI Tong, et al. Load distribution law inmulti-bolts connected composite structure[J]. Acta Mater-iae Compositae Sinica, 2024, 41(4): 2148-2156(in Chinese).

谢鸣九. 复合材料连接 [M]. 上海: 上海交通大学出版社,[22]2011: 133.XIE Mingjiu. Joints for composites materials[M]. Shang-hai: Shanghai Jiao Tong University Press, 2011: 133(inChinese).

American Society of Testing Materials. Standard test[23] method for high bearing-low bypass interaction response of polymer matrix composite laminates using 2-fastener specimens: ASTM D7248/D7248M-21[S]. West Conshohocken, PA: ASTM International, 2021.

American Society of Testing Materials. Standard test[24] method for bearing response of polymer matrix composite laminates: ASTM D5961/D5961M-17[S]. West Consho hocken, PA: ASTM International, 2017.

ZHAO L, XIN A, LIU F, et al. Secondary bending effects in[25] progressively damaged single-lap, single-bolt composite joints[J]. Results in Physics, 2016, 6: 704-711.

TANG Y, ZHOU Z, PAN S. Mechanical and failure behavior[26] of three-dimensional six directional braided composite bolted joint[J]. Journal of Reinforced Plastics and Composites, 2017, 36(10): 739-753.

CHANG J, LIU X, YANG Y, et al. The influence of the[27] assembly gaps and tightening operations on the stress dis-

tribution during the assembly process[C]//IOP conference series: Materials science and engineering. Bristol: IOP Publishing, 2018, 408(1): 012008.

TSERPES K I, PAPANIKOS P, KERMANIDIS T H. A three-[28] dimensional progressive damage model for bolted joints in composite laminates subjected to tensile loading[J]. Fatigue & Fracture of Engineering Materials & Structures, 2001, 24(10): 663-675.

WANG M, HE M, LIANG Z, et al. Fatigue damage monitor-[29] ing of composite laminates based on acoustic emission and digital image correlation techniques[J]. Composite Structures, 2023, 321: 117239.

STOCCHI C, ROBINSON P, PINHO S T. A detailed finite[30] element investigation of composite bolted joints with countersunk fasteners[J]. Composites Part A: Applied Science and Manufacturing, 2013, 52(6): 143-150.

李玲, 江志文, 妙东浩, 等. 二次弯曲作用下复合层合板螺栓连[31] 接的刚度特性 [J]. 吉林大学学报 (工学版), 2025, 55(8): 2520- 2529. LI Ling, JIANG Zhiwen, MIAO Donghao, et al. Stiffness characteristics of bolt connection of composite laminates under secondary bending[J]. Journal of Jilin University (Engineering Edition), 2025, 55(8): 2520-2529(in Chinese).