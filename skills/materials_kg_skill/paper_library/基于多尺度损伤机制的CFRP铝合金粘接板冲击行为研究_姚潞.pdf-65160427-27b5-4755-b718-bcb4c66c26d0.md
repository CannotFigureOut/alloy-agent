DOI：10.13801/j.cnki.fhclxb.20230904.001

# 基于多尺度损伤机制的 CFRP 铝合金粘接板冲击行为研究

![](images/8ab43c66b68ebffe9123232adfa3ab964d02c9d4a721d3558abe8ab1ec99f95a.jpg)  
分享本文

姚潞<sup>1</sup>, 何文涛<sup>2</sup>, 马岩<sup>3</sup>, 于航<sup>1</sup>, 王艳超<sup>1</sup>, 许家婧<sup>\*</sup> <sup>1</sup>

( 1. 南通大学　交通与土木工程学院，南通 226019；2. 中国海洋大学　工程学院，青岛 266100；3. 南通大学纺织服装学院，南通 226019 )

摘    要 ：碳纤维增强聚合物 (CFRP)铝合金粘接板作为一种轻质高强的材料，被广泛用在飞机、汽车、高速列车等轻量化结构上。研究首先基于纤维/基体微观尺度建立代表性体积单元 (RVE)单胞模型，预测单向CFRP的基本弹性力学参数，并通过 RVE模型施加宏观单位载荷计算宏-微观应力放大系数。其次考虑纤维基体微观失效准则与演化规律，开发复合材料宏 微观渐进损伤演化程序，再结合金属与复合材料粘接面的损伤模型，建立多尺度损伤机制的 铝合金粘接板冲击仿真模型，并通过实验验证了数值模型的准确性与可靠性。最后通过数值模拟对 CFRP铝合金粘接板在不同纤维铺层角度与不同纤维体积分数下的抗冲击行为进行参数化研究，结果表明纤维铺层方向对粘接板的抗冲击力学性能影响不大，而纤维体积分数对结构的冲击行为影响较大。

关键词：CFRP铝合金粘接板；复合材料；低速冲击；微观失效；多尺度模拟

中图分类号: TU311.3；TB333

文献标志码: A

文章编号: 1000-3851(2024)04-2167-13

# Research on impact behavior of CFRP aluminum alloy adhesive plate based on multiscale damage mechanism

YAO Lu<sup>1</sup> , HE Wentao<sup>2</sup> , MA Yan<sup>3</sup> , YU Hang<sup>1</sup> , WANG Yanchao<sup>1</sup> , XU Jiajing<sup>\*1</sup>

(1. School of Transportation and Civil Engineering, Nantong University, Nantong 226019, China; 2. College o Engineering, Ocean University of China, Qingdao 266100, China; 3. School of Textile and Clothing, Nantong University, Nantong 226019, China)

Abstract：Carbon fiber reinforced polymer (CFRP) aluminum alloy adhesive plate is a lightweight and highstrength material, which has been widely applied in lightweight structures, such as airplanes, cars, and high-speed trains. This research first established an representative volume element (RVE) single cell model based on the micro scale from fiber/matrix, predicted the elastic mechanical parameters of unidirectional CFRP, and calculated the macro-micro stress amplification coefficient by applying a macroscopic unit load to the RVE model. Secondly, con sidering the micro-failure criteria and evolution rules of fiber and matrix, the macro-micro progressive damage evolution program of CFRP unidirectional plates was developed. Then combining with the damage model of meta and adhesive interface, a multiscale damage mechanism impacted model of CFRP aluminum alloy adhesive plate was established, then the accuracy and reliability of the numerical model were verified through the experimental tests. Finally, based on the numerical simulation, the influences of fiber angle and fiber volume fraction on the im pact behavior of CFRP aluminum alloy adhesive plate were studied in detail. The results show that the fiber layup direction has little effect on the impact mechanical performance of the adhesive plate, while the fiber volume fraction has a greater effect on the impact behavior of the structure.

Keywords：  CFRP aluminum alloy adhesive plate；composite material；low-velocity impact；microscopic failure；

multiscale simulation

随着国家“碳达峰、碳中和”目标的提出，如何减少环境污染并提高能源利用率已经成为我国乃至全世界工业领域亟待解决的问题。尤其在交通运输领域，日益增长的汽车排放尾气时刻考验着自然环境，而汽车的质量与油耗、碳排放成正比关系。同时对于电动汽车而言，电池续航里程的大小与车身结构质量是密切相关的，减轻结构质量能显著提高电车的续航里程。因此，汽车轻量化研究对节能减排具有重要意义，是交通结构领域的重要研究方向。碳纤维增强聚合物(CFRP)铝合金粘接板近年来凭借其质量轻、高强度/模量及较优的抗冲击性能等诸多优点，在汽车、航天航空、轨道交通及船舶海工等交通运输领域开始逐渐推广<sup>[1-3]</sup>。

众所周知，CFRP与金属板有多种连接方式。对于机械连接 (螺栓、铆接等)给结构带来的开孔应力集中与局部缺陷问题，CFRP与铝合金粘接能够保证结构的完整性，有利于载荷作用内部应力的传递，近年来受到国内外广大学者的关注与研究。针对 CFRP铝合金粘接板，已有学者对其开展了拉伸、弯曲、疲劳等力学特性的研究<sup>[4-6]</sup>，总结了力学响应的变化规律，揭示了结构的失效模式与损伤演化行为。对于交通结构，不管是汽车碰撞，还是航空器起飞着陆，大部分时候处于较低的速度。另外低速冲击会导致金属塑性变形与结构复杂损伤，为了更好地了解材料的损伤机制，科研人员采用实验方法对 CFRP铝合金粘接板的抗低速冲击行为进行了深入研究。基于复杂的结构组成与不同载荷工况，研究了不同因素对CFRP铝合金粘接板冲击响应、损伤模式与失效机制的影响<sup>[7]</sup>。通过不同的加载方式，CFRP铝合金粘接板内部的损伤特征可以描述为纤维/基体损伤、复合材料层间与金属/复合材料界面之间的分层损伤、金属塑性变形和裂纹，甚至是粘接板内部的穿透和穿孔<sup>[8]</sup>。实验结果真实可靠，但是花费成本较高，研究周期较长，并且难以深入揭示内部复合材料在载荷作用下的渐进损伤演化过程与失效机制。为了克服实验的缺点，采用数值模拟的方法研究结构在加载过程中的损伤变形与失效模式逐渐受到研究人员的青睐。

近年来随着仿真模拟的推广，根据已有的复合材料数值研究成果，目前常用的有限元模型包括微观力学模型、宏观力学模型及多尺度力学模型。微观力学模型是基于纤维、基体尺度，分析复合材料结构各项组分材料之间的微观断裂损伤行为<sup>[9]</sup>，但是作为结构而言，微观尺度建模工程巨大，同时耗费大量计算资源，在实际复合材料结构计算过程中难以实现。目前采用最广泛的模型是宏观力学模型，将复合材料简化为各向异性的均质化材料，从而基于宏观力学角度对复合材料结构进行有限元分析。然而宏观模型仅仅分析了结构的宏观力学性能，忽略了纤维/基体内部微观应力对结构宏观应力的影响。其次复合材料的渐进损伤都是基于微观失效开始的，而其宏观模型并不能从微观角度考虑损伤初始。根据实验观察，载荷作用下复合材料都是从微观尺度的损伤失效逐渐开始累积，到一定程度变成宏观可见的损伤模式，这也说明复合材料的宏-微观尺度之间存在必定的某种耦合关系。针对上述问题，一些学者采用多尺度方法建立有限元模型，通过耦合不同尺度模型之间的应力/应变信息来揭示复合材料相关结构的微观损伤失效与宏观力学性能之间的关系。Qi等<sup>[10]</sup> 通过建立代表性体积单元 (RVE)模型施加不同方向的载荷预测了单向 CFRP层合板的宏观力学性能。随后建立简化的细观 模型模拟不同方向铺层的 CFRP层合板结构，并对比实验数据验证了细观模型的准确性。Ge等<sup>[11]</sup>采用多尺度分析方法研究了孔隙缺陷对三维五向编织复合材料弹性常数的影响，并通过实验验证了数值模型预测结果的可靠性。 等<sup>[12]</sup> 创建了一种多尺度平行有限元算法，研究了湿热老化 (湿度、温度、时间)对复合材料力学强度的影响。然而上述研究都是通过复合材料的宏-微观信息传递，从而预测其基本宏观力学参数，并没有涉及复合材料结构的损伤失效分析。然而实际的复合材料结构在承受载荷的过程中，往往是从微观尺寸发生损伤失效，逐渐传递到宏观尺寸。因此在宏-微观信息传递过程中，除了常用的模量、强度参数，还需要将材料的宏-微观损伤失效关联起来。王猛等<sup>[13-14]</sup> 通过聚类分析方法，获得用于细观单胞模型向微观单胞模型再向宏观模型传递信息的应力-应变放大因子，完成宏观模型到微观单胞模型的损伤信息传递，并对微观尺度下的模型进行损伤评估与分析，最后通过实验测试对提出模型的准确性进行了验证。蒋宏勇<sup>[15]</sup> 通过桥联模型建立了 CFRP宏细微观损伤模型，结合多尺度损伤耦合分析方法研究了 CFRP薄壁结构的微观损伤模式与宏观力学响应。Ha等<sup>[16]</sup> 提出了一种微观失效准则 (MMF)，并引入应力放大系数(SAFs)将复合材料宏-微观信息进行传递，从而准确预测结构的损伤失效。可以看出，针对纯复合材料的损伤失效，已经有不少科研人员进行了相关的研究并取得了不错的研究成果<sup>[17-18]</sup>，但是目前关于复合材料金属粘接结构，还都是宏观力学性能分析，很少基于纤维/基体的微观尺度结构分析。

本文针对 金属粘接板结构，基于应力放大系数考虑宏-微观的应力-应变信息传递，结合 MMF失效准则从纤维/基体尺度计及材料的失效与渐进损伤演化，建立复合材料金属粘接板的有限元数值模型，对其抗低速冲击性能开展研究。首先依据纤维分布，建立微观 RVE模型计算单向CFRP板的宏观力学弹性参数，并获取应力放大系数矩阵以便后续宏-微观信息传递。随后，借助 Fortran语言开发复合材料宏-微观信息传递的渐进损伤子程序，用于有限元仿真模拟，并基于实验结果对模型的准确性进行验证。最后从纤维/基体微观尺度、粘接面细观尺度及结构宏观尺度出发，考虑纤维体积分布、纤维铺层角度等设计变量对结构的抗冲击性能进行综合评估。

## 1    CFRP 铝合金粘接板的制备与低速冲击测试

采用热压成型技术制备 CFRP铝合金粘接板(铝板/粘接面/CFRP板/粘接面/铝板)，铝板采用厚度为 0.5 mm 的凯撒 2024-T3 板，CFRP 板 ([0°/90°/0°/90°])为 T300单向碳纤维预浸料 (预浸料厚度0.125 mm)按一定方向铺设粘接而成，CFRP与铝板之间采用环氧树脂加热粘接 (厚度忽略)，最终一体化成型 CFRP铝合金粘接板。为了实验方便，将成品用数控机床切割成实验件大小，长150 mm、宽 40 mm、厚度 1.5 mm。

低速冲击试验采用的设备为 Instron 9400落锤冲击试验机<sup>[19]</sup>，如图 1所示，整个设备包括冲头、夹具、传感器、反弹射装置等。在落锤冲击实验中，冲头的冲击速度是通过调节冲头高度来实现的。本文用到的冲头质量为 5.23 kg，在冲头接触到试件发生反弹时，冲击试验机中安装的气动卡具将会卡住弹起的冲头，以免冲头的二次冲击对实验装置造成不必要破坏。

![](images/1f3207a8b1a1761669a24e5e4ea74f57eaf08939eba88d9744153356332ed486.jpg)  
图 1    碳纤维增强聚合物 (CFRP)铝合金粘接板的低速冲击实验  
Fig. 1    Low-velocity impact test for carbon fiber reinforced polymers (CFRP) aluminum alloy adhesive plate

## 2    RVE 模型的构建与验证

本文首先考虑纤维体积分数，建立微观纤维基体的 RVE模型，对 RVE模型施加周期性边界条件与单位载荷，最后根据均质化理论计算单向CFRP预浸料的力学弹性参数，并通过实验数据验证RVE模型的准确性。

## 2. 1    RVE 模型的周期性边界条件

为了解决 RVE模型的边界位移与边界应力不连续问题及相邻RVE单元的相互作用，有必要采用周期性边界条件准确模拟微观结构的力学行为<sup>[20]</sup>。对于周期性边界条件，理论上要求在 RVE模型中相对面必须具有一样的节点坐标，并且建立相应的约束方程来绑定每对节点，构成互相影响的关系，如图 2所示。本部分将相对面节点的位移插值设为常数，公式如下所示：

$$
\mu_ {i} ^ {+ j} (1, 2, 3) - \mu_ {i} ^ {- j} (1, 2, 3) = c _ {i} ^ {j} (i, j = 1, 2, 3)\tag{1}
$$

其中： $\mu _ { i } ^ { + j }$ 、 $\mu _ { i } ^ { - }$ <sup>j</sup>分别表示对应单元节点在 1、2、3方向的位移； $c _ { i } ^ { j }$ 为常数位移差值。

![](images/38b3d2a741c208b9cb95d1a07146e2f500ebc334fe28f81002afa8af8f25213f.jpg)  
图 2    代表性体积单元 (RVE) 模型的单元节点分布规律  
Fig. 2    Distribution rule of nodes in representative volume element (RVE) model

## 2. 2    不同 RVE 模型的构建与对比

关于 RVE 模型的选择也有很多种，包括正方体、六面体模型，还有纤维随机分布的RVE模型。本文建立了 5种不同的 RVE模型 (图 3)，所有的模型中纤维的体积占比都是 60vol%，正方形、均匀分布 (25根纤维)、随机分布 1 (纤维直径 0.2)、随机分布2 (纤维直径0.1)，4种情况的边长都是1；长方形的短边为 1，长边为 $\sqrt { 3 }$ ，纤维与基体的材料属性如表 1所示<sup>[16]</sup>。分别对这 5种 RVE模型施加周期性边界条件，最终计算出对应的单向CFRP力学性能参数，如表 2所示。为了更清楚地观察不同 RVE 模型预测结果的准确性，将预测结果与实验结果 (单向 CFRP预浸料产家提供)对比分析，如图 4所示。从图中看出，因为均匀分布的 RVE模型可以看成正方形的排列组合，所以这两种情况预测结果十分相近。随机分布 因为纤维直径较大，纤维之间的基体分布多，对其力学弹性参数的影响较大，所以误差最大。长方形与随机分布 2的 RVE模型预测结果相对较好，但是随机分布 的模型内部纤维数量较多，在划分网格计算分析时会占用较多的计算能耗，因此本文最终选择长方形的 RVE模型对复合材料的力学性能进行预测，同时也为计算宏-微观模型之间应力

![](images/e732d755e1d356727ca5f5e0f7e556f079c8db330005fdbbde2461b374f375eb.jpg)  
图 3    不同的 CFRP 的 RVE 模型  
Fig. 3    Different RVE models of CFRP

表 1    T300 碳纤维与基体的力学性能参数  
Table 1    Material properties of T300 carbon fiber and matrix

<table><tr><td>Material</td><td>Name</td><td>Value</td></tr><tr><td rowspan="9">Carbon fiber</td><td> $E_{f11}/GPa$ </td><td>185</td></tr><tr><td> $E_{f22}/GPa$ </td><td>13</td></tr><tr><td> $E_{f33}/GPa$ </td><td>15</td></tr><tr><td> $G_{f12}/GPa$ </td><td>15</td></tr><tr><td> $G_{f13}/GPa$ </td><td>15</td></tr><tr><td> $G_{f23}/GPa$ </td><td>9</td></tr><tr><td> $μ_{f12}$ </td><td>0.28</td></tr><tr><td> $μ_{f13}$ </td><td>0.35</td></tr><tr><td> $μ_{f23}$ </td><td>0.35</td></tr><tr><td rowspan="2">Matrix</td><td> $E_m/GPa$ </td><td>2.6</td></tr><tr><td> $μ_m$ </td><td>0.33</td></tr></table>

Notes: $E _ { \mathrm { f l l } } ,$ E , E , G , G , G −Elastic moduli of T300 carbon fiber in the 1, 2, 3, 12, 23, 13 directions, respectively; $\mu _ { \mathrm { f l } 2 } ,$ µ<sub>f13</sub>, $\mu _ { \ell 2 3 } -$ −Poisson's ratios in the 12, 13, 23 directions, respectively; $E _ { \mathrm { m } }$ and $\mu _ { \mathrm { m } }$ −Micro elastic modulus and Poisson's ratio of the matrix, respectively.

放大系数奠定基础。

## 2. 3    宏-微观应力放大系数

为了在后期宏观结构分析过程中考虑纤维/基体的微观损伤失效及演化过程，需要确定结构在计算过程中宏-微观应力转化放大系数，进而从宏观应力计算得出微观应力<sup>[21-22]</sup>。这里先建立单向CFRP的长方形六面体 RVE模型，施加周期性边界条件，并对 RVE模型施加宏观单位荷载工况。为了计算纤维与基体的微观应力，在 RVE模型中的纤维基体部分选择一些有代表性的参考点，且尽可能的扩大选点范围，如图 5(a)所示。图中 F代表纤维，选取了 8个点，M代表基体，选取了10个点，下标分别表示取点顺序。随后对 RVE模型施加宏观单位载荷并开始计算，如图5(b)所示，最后通过提取参考点的应力计算每个参考点的应力放大系数 $M _ { i } .$ ，公式如下：

表 2    CFRP RVE 模型力学性能参数与实验对比  
Table 2    Comparison of RVE models of CFRP and experimental tests

<table><tr><td></td><td> $E_{11}/GPa$ </td><td> $E_{22}/GPa$ </td><td> $E_{33}/GPa$ </td><td> $\mu_{12}$ </td><td> $\mu_{13}$ </td><td> $\mu_{23}$ </td><td> $G_{12}/MPa$ </td><td> $G_{13}/MPa$ </td><td> $G_{23}/MPa$ </td></tr><tr><td>Experiments</td><td>108</td><td>8</td><td>8</td><td>0.320</td><td>0.320</td><td>0.300</td><td>3 500</td><td>3 500</td><td>3 000</td></tr><tr><td>Square</td><td>111.9</td><td>6.8</td><td>6.8</td><td>0.297</td><td>0.297</td><td>0.364</td><td>3 297</td><td>3 297</td><td>2 257</td></tr><tr><td>Rectangle</td><td>111.9</td><td>6.2</td><td>6.2</td><td>0.298</td><td>0.298</td><td>0.361</td><td>3 157</td><td>3 156</td><td>2 672</td></tr><tr><td>Uniform distribution</td><td>111.1</td><td>6.7</td><td>6.7</td><td>0.298</td><td>0.298</td><td>0.363</td><td>3 252</td><td>3 251</td><td>2 228</td></tr><tr><td>Random distribution 1</td><td>937.0</td><td>5.5</td><td>5.4</td><td>0.292</td><td>0.294</td><td>0.409</td><td>2 739</td><td>2 604</td><td>2 174</td></tr><tr><td>Random distribution 2</td><td>108.9</td><td>6.4</td><td>6.4</td><td>0.302</td><td>0.303</td><td>0.423</td><td>3 570</td><td>3 596</td><td>2 849</td></tr></table>

Notes: $E _ { \mathrm { 1 1 } } ,$ $E _ { 2 2 } ,$ $E _ { 3 3 } ,$ $G _ { 1 2 } ,$ G , G −Elastic moduli of carbon fiber prepreg in the 1, 2, 3, 12, 23, 13 directions, respectively; $\mu _ { 1 2 } ,$ $\mu _ { 1 3 } ,$ µ −Poisson's ratios in the 12, 13, 23 directions, respectively.

![](images/f90626973e8358d2154b00ed69f4de2aa774f9d1e4305c3e53a2e42f1102a32b.jpg)  
图 4    不同CFRP RVE模型弹性常数的数值与实验误差  
Fig. 4    Numerical and experimental error of elastic constants for different CFRP RVE models

$$
M _ {i} = \psi_ {i} \bar {\psi} ^ {- 1}\tag{2}
$$

其中： $\hat { \psi }$ 表示给 RVE模型施加的 6组宏观单位应力载荷； $\psi _ { i }$ 代表了对应参考点 (i)的 6组微观应力矢量，具体如下所示：

$$
\begin{array}{l} \psi_ {i} = [ \omega_ {1}, \omega_ {2}, \omega_ {3}, \omega_ {4}, \omega_ {5}, \omega_ {6} ] _ {6 \times 6} \\ \bar {\psi} _ {i} = [ \bar {\omega} _ {1}, \bar {\omega} _ {2}, \bar {\omega} _ {3}, \bar {\omega} _ {4}, \bar {\omega} _ {5}, \bar {\omega} _ {6} ] _ {6 \times 6} \end{array}\tag{3}
$$

$$
\begin{array}{l} \omega_ {(1, 2, 3, 4, 5, 6)} = [ \sigma_ {1}, \sigma_ {2}, \sigma_ {3}, \sigma_ {4}, \sigma_ {5}, \sigma_ {6} ] ^ {\mathrm{T}} \\ \bar {\omega} _ {(1, 2, 3, 4, 5, 6)} = [ \bar {\sigma} _ {1}, \bar {\sigma} _ {2}, \bar {\sigma} _ {3}, \bar {\sigma} _ {4}, \bar {\sigma} _ {5}, \bar {\sigma} _ {6} ] ^ {\mathrm{T}} \end{array}\tag{4}
$$

ω¯式中： 表示RVE模型中的宏观单位载荷，1\~6分别表示 6个不同的加载方向，如 $\bar { \omega } _ { 1 }$ 表示在 RVE模型的1方向施加单位拉伸载荷， $\bar { \boldsymbol { \omega } } _ { 1 } = \mathrm { \Omega } [ 1 , 0 , 0 , 0 , 0 , 0 ] ^ { \mathrm { T } }$ 。ω微观应力矩阵 可以从不同载荷工况下的 模型中提取，这样 RVE模型中每个参考点的应力放大系数矩阵 $M _ { i }$ 就可以通过 RVE的宏-微观应力求出来，为后面的结构分析做好铺垫。值得注意的是，在计算应力放大系数时，针对 8个纤维参考点，10个基体参考点都需要计算对应的系数矩阵，因此在后期进行宏-微观应力转换，判断材料不同失效模式时，需要综合考虑选取最危险的系数矩阵进行计算分析。

![](images/096c8e6b94fd7b44783c43d60233b1f410a16cc75936ce0a4d7470ab312c60bd.jpg)  
σ¯ , , σ¯ σ¯ −Normal stress; , , τ¯ τ¯ τ¯ −Shear stress  
图 5    CFRP RVE 模型的选点分布 (a) 及宏观单位载荷加载工况 (b)  
Fig. 5    Distribution of key points (a) and macro unit loadings (b) in RVE model of CFRP

## 3    CFRP铝合金粘接板数值模型的建立

在对 CFRP铝合金粘接板进行数值模拟的时候必然会考虑不同材料的本构模型本意节分别介绍 CFRP基于微观应力的失效准则、损伤演化模型，铝合金的延性损伤模型及粘接面的内聚力损伤失效模型。

## 3. 1    CFRP微观失效准则与渐进损伤演化模型

## 3.1.1    复合材料微观失效准则

在对结构进行宏观加载分析时，采用上述应力放大矩阵将宏观应力转换成微观应力，基于MMF微观失效准则<sup>[23-24]</sup> 对复合材料的微观损伤模式进行判断。

(1) 纤维失效准则(最大纵向应力准则)：

$$
\frac {\sigma_ {1}}{X _ {\mathrm{f}} ^ {\mathrm{T}}} = 1; \quad \frac {\sigma_ {1}}{X _ {\mathrm{f}} ^ {\mathrm{C}}} - = 1\tag{5}
$$

其中： $\sigma _ { 1 }$ 为微观尺度下纤维参考点在 1方向的微观应力；T与 C 分别代表拉伸与压缩状态； $X _ { \mathrm { f } } ^ { \mathrm { T } }$ $X _ { \mathrm { f } } ^ { \mathrm { C } }$ 分别表示纤维在拉伸与压缩状态下的失效强度。

(2) 基体失效准则 (改进的 Von Mises 准则)：

$$
\begin{array}{l} \left(\frac {\sigma_ {\mathrm{vm}}}{\sigma_ {\mathrm{vm}} ^ {\mathrm{cr}}}\right) ^ {2} + \frac {l _ {1}}{l _ {1} ^ {\mathrm{cr}}} = 1, l _ {1} = \sigma_ {1} + \sigma_ {2} + \sigma_ {3} \\ \sigma_ {\mathrm{vm}} ^ {\mathrm{cr}} = \sqrt {Y _ {\mathrm{m}} ^ {0 , \mathrm{T}} Y _ {\mathrm{m}} ^ {0 , \mathrm{C}}}, l _ {1} ^ {\mathrm{cr}} = \frac {Y _ {\mathrm{m}} ^ {0 , \mathrm{T}} Y _ {\mathrm{m}} ^ {0 , \mathrm{C}}}{Y _ {\mathrm{m}} ^ {0 , \mathrm{C}} - Y _ {\mathrm{m}} ^ {0 , \mathrm{T}}} \\ \sigma_ {\mathrm{vm}} = \\ \sqrt {\frac {1}{2} [ (\sigma_ {1} - \sigma_ {2}) ^ {2} + (\sigma_ {2} - \sigma_ {3}) ^ {2} + (\sigma_ {1} - \sigma_ {3}) ^ {2} ] + 3 (\sigma_ {1 2} ^ {2} + \sigma_ {2 3} ^ {2} + \sigma_ {1 3} ^ {2})} \end{array}\tag{6}
$$

其中： $\sigma _ { 1 } \setminus \sigma _ { 2 } \setminus \sigma _ { 3 } \setminus \sigma _ { 1 2 } \setminus \sigma _ { 2 3 } \setminus \sigma _ { 1 3 }$ 为 RVE模型中对应的基体参考点的应力分量； $Y _ { \mathrm { m } } ^ { 0 , \mathrm { T } } , \ Y _ { \mathrm { m } } ^ { 0 , \mathrm { C } }$ 分别代表了基体的拉伸强度和压缩强度； $l _ { 1 }$ 表示基体的第一应力不变量； $\sigma _ { \mathrm { v m } } ^ { \mathrm { c r } }$ 是参考点的临界 Von Mises应力； $l _ { 1 } ^ { \mathrm { c r } }$ 是临界第一应力不变量。

## 3.1.2    微观损伤演化模型

## (1) 纤维损伤演化模型：

当纤维积分点应力满足失效条件时，其损伤演化规律如下所示：

$$
\begin{array}{l} D _ {\mathrm{f}} ^ {\mathrm{T}} = 0. 9, \sigma_ {\mathrm{f}} \geqslant X _ {\mathrm{f}} ^ {0, \mathrm{T}} \\ D _ {\mathrm{f}} ^ {\mathrm{T(C)}} = 0, X _ {\mathrm{f}} ^ {0, \mathrm{T}} \geqslant \sigma_ {\mathrm{f}} \geqslant - X _ {\mathrm{f}} ^ {0, \mathrm{C}} \\ D _ {\mathrm{f}} ^ {\mathrm{C}} = 0. 9, \sigma_ {\mathrm{f}} \leqslant - X _ {\mathrm{f}} ^ {0, \mathrm{C}} \end{array}\tag{7}
$$

式中： $\sigma _ { \mathrm { f } } .$ 表示纤维微观尺度应力； $D _ { \mathrm { f } } ^ { \mathrm { T ( C ) } }$ 为纤维拉伸、缩的损伤变量，在计算过程中取所有参考点的最大值。

当纤维发生损伤后，其弹性参数可以按照下式进行折减：

$$
\begin{array}{r} E _ {\mathrm{f1}} ^ {\mathrm{d,T(C)}} = (1 - D _ {\mathrm{f}} ^ {\mathrm{T(C)}}) E _ {\mathrm{f1}} \\ E _ {\mathrm{f2}} ^ {\mathrm{d,T(C)}} = (1 - D _ {\mathrm{f}} ^ {\mathrm{T(C)}}) E _ {\mathrm{f2}} \end{array}\tag{8}
$$

式中： $E _ { \mathrm { f l } }$ 、 $E _ { \mathrm { f } 2 }$ 分别是纤维未发生损伤时沿纤维方向和垂直于纤维方向的弹性模量； $E _ { \mathrm { f 1 } } ^ { \mathrm { d , T ( C ) } }$ $E _ { \mathrm { f } 2 } ^ { \mathrm { d , T ( C ) } }$ 是损伤发生后沿纤维方向和垂直于纤维方向的弹性模量。

## (2) 基体损伤演化模型：

基体采用等效应力描述损伤演化过程，具体如下式所示：

$$
\begin{array}{l} \sigma_ {\mathrm{eq}} = \frac {(\beta - 1) l _ {1} + \sqrt {(\beta - 1) ^ {2} l _ {1} ^ {2} + 4 \beta \sigma_ {\mathrm{vm}} ^ {2}}}{2 \beta}, \beta = \frac {Y _ {\mathrm{m}} ^ {0 , \mathrm{C}}}{Y _ {\mathrm{m}} ^ {0 , \mathrm{T}}} \\ k _ {\mathrm{m}} = \max (\sigma_ {\mathrm{eq}}) \\ D _ {\mathrm{m}} ^ {\mathrm{T(C)}} = 1 - \exp \left[ \gamma \left(1 - \frac {k _ {\mathrm{m}}}{Y _ {\mathrm{m}} ^ {0 , \mathrm{T}}}\right) \right] \end{array}\tag{9}
$$

其中： $k _ { \mathrm { m } }$ 是基体损伤后的最大等效应力； $\gamma \mathcal { H } \mathrm { \Sigma }$ 表基体的损伤形状参数； $D _ { \mathrm { m } } ^ { \mathrm { T ( C ) } }$ 为基体的损伤因子，由基体的应力状态计算可得。

材料发生损伤后，与纤维一样，基体的力学性能也会出现下降，按照下式进行衰减：

$$
\begin{array}{r} \sigma_ {\mathrm{m}} = (1 - D _ {\mathrm{m}} ^ {\mathrm{T(C)}}) C _ {\mathrm{m}} \varepsilon_ {\mathrm{m}} \\ E _ {\mathrm{m}} ^ {\mathrm{d,T(C)}} = (1 - D _ {\mathrm{m}} ^ {\mathrm{T(C)}}) E _ {\mathrm{m}} \end{array}\tag{10}
$$

式中： $\sigma _ { \mathrm { m } }$ 代表基体的微观应力； $C _ { \mathrm { m } }$ 代表基体的初始刚度矩阵； $E _ { \mathrm { m } } \setminus \mathrm { \Omega } { E _ { \mathrm { m } } ^ { \mathrm { d , T ( C ) } } }$ 分别表示基体材料在损伤前后的弹性模量； $\varepsilon _ { \mathrm { { m } } }$ 代表基体的微观应变；$D _ { \mathrm { m } } ^ { \mathrm { T ( C ) } }$ 表示基体的损伤变量，取所有参考点的最大值。

## 3.1.3    宏观损伤演化模型

上述材料损伤演化是基于纤维/基体微观尺度，然而在结构计算时都是宏观应力应变，因此在计算得到微观损伤演化规律后，需要将微观损伤变量转换成宏观损伤变量，从而继续到宏观结构里面进行迭代计算：

$$
\begin{array}{l} d _ {1} ^ {\mathrm{T(C)}} = 1 - \frac {(E _ {\mathrm{f1}} ^ {\mathrm{d,T(C)}} V _ {\mathrm{f}} + E _ {\mathrm{m}} ^ {\mathrm{d,T(C)}} V _ {\mathrm{m}})}{E _ {1}} \\ d _ {2} ^ {\mathrm{T(C)}} = 1 - \frac {E _ {\mathrm{m}} ^ {\mathrm{d,T(C)}} / (1 - V _ {\mathrm{f}} (1 - E _ {\mathrm{m}} ^ {\mathrm{d,T(C)}} / E _ {\mathrm{f2}} ^ {\mathrm{d,T(C)}}))}{E _ {2}} \\ \left\{ \begin{array}{l} d _ {1} = 1 - (1 - d _ {1} ^ {\mathrm{T}}) (1 - d _ {1} ^ {\mathrm{C}}) \\ d _ {2} = 1 - (1 - d _ {2} ^ {\mathrm{T}}) (1 - d _ {2} ^ {\mathrm{C}}) \end{array} \right. \end{array}\tag{11}
$$

■<sub>式中：</sub> $E _ { 1 }$ 、 $E _ { 2 }$ 代表宏观单向碳纤维预浸料在 1和2方向的弹性模量； $V _ { \mathrm { f } } .$ 、 $V _ { \mathrm { m } }$ 分别表示预浸料内碳纤维与基体的体积分数； $d _ { 1 }$ 、 $d _ { 2 }$ 表示单向预浸料在 1、2两个方向的宏观损伤变量，最终损伤后的宏观结构刚度矩阵更新状态如下：

$$
\begin{array}{l} C _ {1 1} = (1 - d _ {1}) C _ {1 1} ^ {0}; C _ {1 2} = (1 - d _ {1}) (1 - d _ {2}) C _ {1 2} ^ {0} \\ C _ {1 3} = (1 - d _ {1}) C _ {1 3} ^ {0}; C _ {2 2} = (1 - d _ {2}) C _ {2 2} ^ {0} \\ C _ {2 3} = (1 - d _ {2}) C _ {2 3} ^ {0}; C _ {3 3} = C _ {3 3} ^ {0} \\ C _ {4 4} = (1 - d _ {2}) C _ {4 4} ^ {0}; C _ {5 5} = (1 - d _ {1}) C _ {5 5} ^ {0} \\ C _ {6 6} = (1 - d _ {1}) (1 - d _ {2}) C _ {6 6} ^ {0} \end{array}\tag{12}
$$

式中： $C _ { i j }$ 代表损伤后的宏观刚度矩阵； $C _ { i j } ^ { 0 }$ 代表初始刚度矩阵。

## 3.1.4    复合材料多尺度模型框架及有限元计算流程

复合材料结构考虑纤维/基体微观尺度损伤，计算宏观力学性能的步骤可以分为如下几步，如图6所示流程：

(1) 依据纤维基体体积分布，建立合适的 RVE模型并选择合适的参考点；

(2) 对 RVE模型施加单位宏观荷载，提取参考点的微观应力，组成应力放大系数矩阵；

(3) 基于应力放大系数矩阵，根据宏观结构有限元计算结果，计算对应积分点的纤维/基体微观应力，再依据微观失效准则，微观损伤演化规则，宏观损伤演化规则，更新材料的宏观刚度矩阵，继而进行有限元中的迭代更新计算，多尺度损伤模型的所有输入参数如表3所示。

## 3. 2    铝合金延性损伤演化模型

铝合金是一种各向同性材料，本文采用2024-T3型号铝合金，选用 ABAQUS提供的各向同性弹塑性本构模型进行模拟，相关材料参数可以通过实验测得，如表 4所示<sup>[25]</sup>。该模型采用延性损伤演化理论(Ductile model) 来描述材料的损伤起始和损伤演化。对于延性损伤准则，损伤起始条件如下：$\omega _ { \mathrm { D } } = \int \frac { \mathrm { d } \bar { \varepsilon } ^ { \mathrm { p l } } } { \bar { \varepsilon } _ { \mathrm { D } } ^ { \mathrm { p l } } ( \eta , \dot { \bar { \varepsilon } } ^ { \mathrm { p l } } ) } = 1$ (13)

FEM−Finite element method; f−Fiber; m−Matrix; SAFs−Stress amplification factors; D−Stiffness matrix; d−Damage parameter图 6    考虑纤维/基体微观损伤的复合材料渐进损伤演化程序  
![](images/d508d801a055489ed1fe01f6d173496ba48f6b218181f133ef4f1918d42b6eac.jpg)  
Fig. 6    Progressive damage progress of composite laminates based on the fiber/matrix micro-damage

表 3    CFRP 多尺度模型的需求参数  
Table 3    Parameters of CFRP multiscale model

<table><tr><td> $E_{11}/GPa$ </td><td> $E_{33}/GPa$ </td><td> $μ_{13}$ </td><td> $G_{12}/GPa$ </td><td> $G_{23}/GPa$ </td><td> $X_{f}^{0,T}/MPa$ </td><td> $X_{f}^{0,C}/MPa$ </td><td> $γ$ </td><td> $E_{22}/GPa$ </td><td> $μ_{12}$ </td><td> $μ_{23}$ </td><td> $G_{13}/GPa$ </td><td> $Y_{m}^{0,T}/MPa$ </td><td> $Y_{m}^{0,C}/MPa$ </td></tr><tr><td>108</td><td>8</td><td>0.32</td><td>3.5</td><td>3</td><td>2 100</td><td>800</td><td>1.5</td><td>8</td><td>0.32</td><td>0.3</td><td>3.5</td><td>25</td><td>120</td></tr></table>

Notes: $X _ { \mathrm { f } } ^ { 0 , \mathrm { T } }$ $X _ { \mathrm { f } } ^ { 0 , \mathrm { C } }$ −Longitudinal tensile strength and compres-sive strength, respectively; $Y _ { \mathrm { m } } ^ { 0 , \mathrm { T } }$ , $Y _ { \mathrm { m } } ^ { \mathrm { 0 , C } }$ −Transverse tensile strength and γcompressive strength, respectively; −Damage shape parameter of matrix.

表 4    2024-T3 铝合金板的材料属性  
Table 4    Material properties of 2024-T3 aluminum

<table><tr><td>Density/(kg·m-3)</td><td>2700</td></tr><tr><td>Young&#x27;s modulus/GPa</td><td>70</td></tr><tr><td>Poisson&#x27;s ratio</td><td>0.3</td></tr><tr><td>Yield strength/MPa</td><td>292</td></tr><tr><td>Fracture strain</td><td>0.15</td></tr><tr><td>Fracture energy/(J·m-2)</td><td>10200</td></tr></table>

式中： $\omega _ { \mathrm { D } }$ 为一个随着应变单调递增来表征损伤的状态变量； $\bar { \varepsilon } ^ { \mathrm { p l } }$ 为等效塑性应变，用来表征材料的η损伤程度，定义域为 [0, 1]； 为应力三轴度； $\dot { \bar { \varepsilon } } ^ { \mathrm { p l } }$ 为等效塑性应变的应变率； $\bar { \varepsilon } _ { \mathrm { D } } ^ { \mathrm { p l } }$ 为损伤起始的等效塑性应变。一旦损伤在某个积分点发生，该积分点所在单元被视为失效，随后将被从模型中删除。

## 3. 3    粘接面内聚力损伤模型

金属层/复合材料层之间的分层损伤起始及传播是结构在载荷作用下的重要失效模式。本文采用了 ABAQUS 内置的内聚力模型来模拟结构中金属/复合材料之间粘结层的损伤初始与演化。粘结层的初始线弹性行为基于牵引 分离准则，伴随着分层损伤的初始及演化。线弹性行为可以表示为

$$
\left\{ \begin{array}{l} t _ {\mathrm{n}} \\ t _ {\mathrm{s}} \\ t _ {\mathrm{t}} \end{array} \right\} = \left[ \begin{array}{c c c} E _ {\mathrm{nn}} & 0 & 0 \\ 0 & E _ {\mathrm{ss}} & 0 \\ 0 & 0 & E _ {\mathrm{tt}} \end{array} \right] \left\{ \begin{array}{l} \varepsilon_ {\mathrm{n}} \\ \varepsilon_ {\mathrm{s}} \\ \varepsilon_ {\mathrm{t}} \end{array} \right\}\tag{14}
$$

其中： $t _ { \mathrm { n } } \cdot$ 、 $t _ { \mathrm { s } }$ 、 $t _ { \mathrm { t } }$ 代表不同方向的界面牵引力； $\varepsilon _ { \mathrm { { n } } } .$ $\varepsilon _ { \mathrm { s } }$ 、 $\varepsilon _ { \mathrm { t } }$ 代表不同方向的应变； $E _ { \mathrm { n n } } \setminus \ E _ { \mathrm { s s } } \setminus E _ { \mathrm { t t } }$ 代表不同方向的刚度系数 (两个面内剪切方向，一个厚度方向)。在计算过程中，需要判断内聚力单元是否达到损伤失效，本文采用了二次名义应力准则：

$$
\left\{\frac {t _ {\mathrm{n}}}{t _ {\mathrm{n}} ^ {0}} \right\} ^ {2} + \left\{\frac {t _ {\mathrm{s}}}{t _ {\mathrm{s}} ^ {0}} \right\} ^ {2} + \left\{\frac {t _ {\mathrm{t}}}{t _ {\mathrm{t}} ^ {0}} \right\} ^ {2} = 1\tag{15}
$$

式中： $t _ { \mathrm { n } } ^ { 0 }$ 、 $t _ { \mathrm { s } } ^ { 0 }$ 、 $t _ { \mathrm { t } } ^ { 0 }$ ■ <sub>表示法向及两个切向方向的名义</sub>应力最大值； $\varepsilon _ { \mathrm { { n } } } ^ { 0 }$ $\varepsilon _ { \mathrm { s } } ^ { 0 }$ 、 $\varepsilon _ { \mathrm { t } } ^ { 0 }$ 表示法向及两个切向方向的名义应变最大值。当上面的式子等于 1时，表示损伤开始。本文在数值模拟时采用了二次名义应力准则来判断内聚力单元的初始失效损伤。

当内聚力单元达到损伤起始后，开始进入刚度衰减过程，本文采用了 B-K损伤演化准则计算断裂能：

$$
G _ {\mathrm{n}} ^ {\mathrm{c}} + \left(G _ {\mathrm{s}} ^ {\mathrm{c}} - G _ {\mathrm{n}} ^ {\mathrm{c}}\right) \left\{\frac {G _ {\mathrm{S}}}{G _ {\mathrm{T}}} \right\} ^ {\eta} = G ^ {\mathrm{c}}; G _ {\mathrm{S}} = G _ {\mathrm{s}} ^ {\mathrm{c}} + G _ {\mathrm{t}} ^ {\mathrm{c}}; G _ {\mathrm{T}} = G _ {\mathrm{n}} ^ {\mathrm{c}} + G _ {\mathrm{S}}\tag{16}
$$

式中： $G _ { \mathfrak { n } } ^ { \mathrm { c } }$ $G _ { \mathrm { s } } ^ { \mathrm { c } }$ $G _ { \mathrm { t } } ^ { \mathrm { c } }$ 表示内聚力单元在剪切方向及厚度方向的临界断裂能，这些值可以从双悬臂梁实验中测得，此处不再叙述。表 5详细列出了内聚力单元材料的力学性能参数<sup>[26]</sup>。

表 5    内聚力单元参数  
Table 5    Material properties of cohesive elements

<table><tr><td colspan="3"> $E/\text{GPa}$ </td><td colspan="3"> $t^{0}/\text{MPa}$ </td><td colspan="3"> $G^{\text{c}}/(\text{N}\cdot\text{mm}^{-1})$ </td><td>Density/ $(\text{kg}\cdot\text{m}^{-3})$ </td></tr><tr><td> $E_{\text{nn}}$ </td><td> $E_{\text{ss}}$ </td><td> $E_{\text{tt}}$ </td><td> $t_{\text{n}}^{0}$ </td><td> $t_{\text{s}}^{0}$ </td><td> $t_{\text{t}}^{0}$ </td><td> $G_{\text{n}}^{\text{c}}$ </td><td> $G_{\text{s}}^{\text{c}}$ </td><td> $G_{\text{t}}^{\text{c}}$ </td><td> $\rho$ </td></tr><tr><td>20 500</td><td>7 200</td><td>7 200</td><td>140</td><td>300</td><td>300</td><td>2 000</td><td>3 000</td><td>3 000</td><td>0.092</td></tr></table>

Notes: $E _ { \mathrm { n n } }$ $E _ { \mathrm { s s } } .$ $E _ { \mathrm { t t } }$ −Stiffness coefficient in the normal and shear directions; $t _ { \mathrm { n } } ^ { 0 } ,$ t<sup>0</sup>, t<sup>0</sup> −Nominal stress in the normal and shear directions; $G _ { \mathrm { n } } ^ { \mathrm { c } } ,$ G<sup>c</sup>, $G _ { \mathrm { t } } ^ { \mathrm { c } }$ −Critical fracture energies in the normal and shear directions.

## 3. 4    CFRP铝合金粘接板有限元模型及验证

本文采用 ABAQUS软件对 CFRP铝合金粘接板有限元模型进行建模，如图 7所示。CFRP层合板与上下表面铝板采用实体单元C3D8R进行建模，CFRP与 铝 板 之 间 的 粘 接 面 采 用 内 聚 力 单 元(Cohesive element) 模拟。在 CFRP 铝合金粘接板上、下都采用钢板进行固定，钢板与冲头在模型里面都被设置成刚性体。粘结板结构与固定板及冲头之间的接触设置成通用接触，摩擦系数设为。在对结构进行网格划分时，冲击区域的网格局部细化(1 mm)，其余区域的网格划分为2.5 mm。冲击能量通过给冲头一定的初始速度来实现，本文冲头质量为 5.277 kg，因此基于能量等效，40 J的冲击能量相当于冲头3.894 m/s的初速度。

![](images/bfba2d2c7040b0ec2b43f5a26f3da361a07cfdd685a754c889d3f564da4617ad.jpg)  
图 7    CFRP铝合金粘接板的有限元模型  
Fig. 7    Finite element model of CFRP aluminum alloy adhesive plate

图 8对比了 CFRP铝合金粘接板在冲击载荷作用下的实验与数值仿真结果。通过载荷-位移曲线对比可知，仿真模型的冲击载荷峰值在 5.12 kN，实验测得的冲击载荷峰值为 5.40 kN，两者误差为5.18%。除此之外，数值模拟的冲击载荷曲线在上升阶段与初始下降阶段都较准确地预测了载荷的趋势，尤其是在点 A、B处，仿真模型都较准确地预测到了载荷的变化。只有在下降阶段后期，难以保证曲线走势的高度统一。这主要是由于复合材料的失效模式复杂多样，使结构冲击损伤后的力学性能难以准确预测，最终导致冲击载荷下降的后面阶段预测值与实验值出现部分误差。图 9展示了结构在冲击载荷作用后的损伤失效形貌，实验与数值模拟结果都刻画出结构的圆形损伤区域。在 的冲击能量下，粘接板反面也能看到明显的穿孔，表明冲头几乎全部贯穿了 CFRP铝合金粘接板。由此可见，本文基于复合材料多尺度损伤机制建立的 CFRP铝合金粘接板数值模型，能够较准确地预测结构的低速冲击载荷 位移响应，捕捉响应的突变时刻及结构的失效形貌。

![](images/b7b0cf0d3bacfd31b5e6328c4d649c375be0253c4bb0bc1610827890a69a7133.jpg)  
图 铝合金粘接板的数值与实验冲击载荷 位移响应对比

Fig. 8    Comparison of impact load-displacement curves of experimental and numerical results of CFRP aluminum alloy adhesive plate  
![](images/6d08d8937f5b630cac266c5fab56dffaaf1db4954003c69705b7f89fdbbbec3f.jpg)  
图 9    冲击载荷后 CFRP铝合金粘接板的失效形貌对比  
Fig. 9    Comparison of damage morphologies of CFRP aluminum alloy adhesive plate after impact

## 4    结果与讨论

对于上文开发的考虑复合材料多尺度损伤的CFRP铝合金粘接板冲击加载有限元模型，结合实验结果验证了模型的准确性。本部分基于该模型，数值模拟研究了复合材料中纤维不同铺层方向与不同体积分布对结构抗冲击性能的影响，并对比了它们的冲击载荷响应与失效模式。

## 4. 1    纤维铺层方向对 CFRP铝合金粘接板冲击行为的影响

碳纤维板是由众多单向 CFRP预浸料以一定的角度叠加铺设而成，因此其整体的力学性能与纤维铺设角度密不可分。本部分将纤维层合板内四 层 单 向 纤 维 层 分 别 设 置 成 [0°/90°/0°/90°]、 [0°/0°/0°/0°]、 [45°/−45°/45°/−45°]、 [90°/90°/90°/90°]，基于数值模拟研究分别预测不同结构的冲击响应与失效形貌。

图 10列出了不同纤维铺设角度下 CFRP铝合金粘接板的冲击载荷-位移曲线与冲头冲击过程中的结构吸能曲线。可以明显看出，4种铺层方式下结构的冲击载荷位移曲线几乎类似，尤其在曲线上升阶段。在载荷曲线达到峰值之后，伴随着不同铺层角度导致的损伤失效不同，后期的冲击载荷逐渐呈现波动式下降。从不断增加的冲头位移可以看出，冲头在冲击过程中一直向下，没有出现回弹，表明最后冲头的冲击动能一部分转换成了 铝合金粘接板的变形能，另一部分被结构的复杂损伤失效所耗散。由吸能曲线可以看出，4种不同铺层角度下，结构整体的吸能情况也非常相近，能量先是快速上升，在冲击后面阶段逐渐趋于平缓，最终达到 40 J的能量值。综上所述，不同纤维铺层方向对 CFRP铝合金粘接板的抗冲击力学响应几乎没有影响。

![](images/b6aeac2bfb74be2185a5c55086146041c89212a65762b85aa7103aab423ae2db.jpg)

![](images/2ffbaac91c2a07fd74c5b0a64790e8c1c8e674ac43b5226d62293f7228af66ba.jpg)  
图10. 不同铺层方向下 CFRP铝合金粘接板的冲击响应  
Fig. 10    Impact response of CFRP aluminum alloy adhesive plate under different layer angles

图 11列出了不同铺层方向下 CFRP铝合金粘接板冲击后的变形损伤。由于铺层方向只是改变了复合材料层在面内方向的力学性能，对于厚度方向的力学性能影响较小，因此图中不同工况的应力云图并没有显示出较大的区别。

为了更清楚地观察内部复合材料层的失效模式，图 12列出了内部 4层复合材料层的损伤应力云图，图中仅截取了粘接板中间的受冲击部分。

![](images/fc50f9d7fd30e01888cc0cec5657247c688c7680625e08fc6101e67ff5b2a03e.jpg)  
(a) Layer direction [0°/90°/0°/90°]

![](images/e6e55ee54f82034a6dd3c03b36cfd4a3a1fbe120c0e7c0bec61cbb4e0d20c185.jpg)  
图 11    不同铺层角度下 CFRP 铝合金粘接板的冲击损伤形貌

Fig. 11    Damage morphologies of CFRP aluminum alloy adhesive plate under different layer angles  
![](images/e515b7a8fbd109a26fc842cf0992987cbf31b91fa28e176d1dfb9bff0b64d758.jpg)  
(b) Layer direction [0°/0°/0°/0°]

![](images/93ad6b023a6be5684aedaecedf3da22250cbd256f5a39da8d54358415a7d200e.jpg)  
(c) Layer direction [90°/90°/90°/90°]

![](images/9f0b7dff8a5cdd65bbe49b735bad559628831c7a130e50c7817a90970204f519.jpg)  
S−Stress (Pa)  
(d) Layer direction [45°/−45°/45°/−45°]  
图 12    不同铺层角度复合材料层失效模式  
Fig. 12    Failure models of CFRP under different layer angles

在第一种工况 ([0°/90°/0°/90°]) 中，第一层为 0°铺层纤维，第二层为 90°铺层纤维，因此在冲头冲击过后，第一层的纤维出现沿着 $9 0 ^ { \circ }$ 方向的断裂，第二层纤维出现沿着 $0 ^ { \circ ^ { - } }$ 方向的断裂。第二种工况([0°/0°/0°/0°]) 与 第 三 种 工 况 ([90°/90°/90°/90°]) 中的复合材料层都为单向铺层，因此整体 CFRP板出现了明显的纤维裂纹，第二种工况中纤维铺层都沿 0°方向，因此表示纤维断裂的单元删除沿着90°方向。而第三种工况完全相反，纤维铺层都沿90°方向，表示纤维断裂的单元删除出现在0°方向。在第四种工况 ([45°/−45°/45°/−45°]) 中，因为铺层方向沿着 $\pm 4 5 ^ { \circ } \vec { \jmath }$ 方向，所以明显的单元删除也出现在斜向方向。除此之外，图中的应力云图也明显受到纤维铺设方向的影响，应力集中的方向与纤维铺设方向一致。

## 4. 2    纤维体积分数对 CFRP铝合金粘接板冲击行为 的影响

单向 CFRP 预浸料的力学性能与其内部的纤维体积分数密不可分。本部分基于纤维/基体的复合材料多尺度模型，对碳纤维体积分数与结构的抗冲击性能的关系进行数值模拟研究。表 6给出了不同纤维体积分数的 RVE模型力学弹性参数，显然单向 CFPR预浸料的拉伸模量与剪切模量都随着纤维体积分数的增加而变大。基于表中的弹性参数，结合第四章节建立的 CFRP铝合金数值模型，研究不同纤维体积分数粘接板的抗冲击性能。图 13展示了不同纤维体积分数 $V _ { \mathrm { f } }$ 情况下冲击载荷-位移曲线与粘接板的吸能曲线。不同于纤维铺层方向的改变， $V _ { \mathrm { f } }$ 的变化对结构的抗冲击响应有较大影响。从载荷-位移曲线图中，可以看出当 $V _ { \mathrm { f } } { = } 0 . 4$ 时，冲击载荷的峰值比其他几种工况都要大；而 $V _ { \mathrm { f } } { = } 0 . 8$ 时，冲击载荷峰值相对最小。这可能是由于低 $V _ { \mathrm { f } }$ 时，结构弹性模量较小，从而表现出较低的刚度。由于低 $V _ { \mathrm { f } }$ 的 CFRP铝合金粘接板抵抗变形的能力较差，在冲头接触的一瞬间，冲头表面与粘接板接触面积较大，从而引起较大的冲击载荷峰值。根据冲头的最终位移情况可以看出当 $V _ { \mathrm { f } }$ 较低时，冲头的位移达到一定位置后不再增加；反之 $V _ { \mathrm { f } }$ 较大时，冲头位移一直增加，即使当冲击载荷为 0时，位移还是继续变大。结合图 14的变形形貌可知，在低 $V _ { \mathrm { f } }$ 时，结构变形多为弹性变形，冲头冲破粘接板后多为结构与冲头的摩擦力在阻止冲头继续向下移动；而高 $V _ { \mathrm { f } }$ 时，冲头冲击瞬间结构发生失效损伤，粘接板模型单元在冲击处都被删除，此时冲头在冲破粘接板后继续向下移动。从吸能曲线图也可以看出，由于摩擦力的产生，低 $V _ { \mathrm { f } }$ 的粘接板吸收冲击能较多；而在高 $V _ { \mathrm { f } }$ 的粘接板冲击过程中，结构在被冲破的瞬间出现较多单元删除，后期不在有摩擦力的产生，因此最终整体结构吸收冲击能较小。

表 6    CFRP 铝合金粘接板 RVE 模型力学性能参数与实验对比  
Table 6    Comparison of mechanical parameters of RVE model of CFRP aluminum alloy adhesive plate and experimental tests

<table><tr><td>Fiber volume fraction ( $V_f$ )</td><td> $E_{11}$ /GPa</td><td> $E_{22}$ /GPa</td><td> $E_{33}$ /GPa</td><td> $μ_{12}$ </td><td> $μ_{13}$ </td><td> $μ_{23}$ </td><td> $G_{12}$ /MPa</td><td> $G_{13}$ /MPa</td><td> $G_{23}$ /MPa</td></tr><tr><td>0.4</td><td>75.4</td><td>4.6</td><td>4.6</td><td>0.308</td><td>0.308</td><td>0.440</td><td>2 031</td><td>2 031</td><td>1 780</td></tr><tr><td>0.5</td><td>93.6</td><td>5.3</td><td>5.3</td><td>0.302</td><td>0.302</td><td>0.427</td><td>2 503</td><td>2 503</td><td>2 154</td></tr><tr><td>0.6</td><td>111.9</td><td>6.2</td><td>6.2</td><td>0.298</td><td>0.298</td><td>0.361</td><td>3 157</td><td>3 156</td><td>2 672</td></tr><tr><td>0.7</td><td>130.1</td><td>7.3</td><td>7.3</td><td>0.293</td><td>0.293</td><td>0.394</td><td>4 136</td><td>4 133</td><td>3 404</td></tr><tr><td>0.8</td><td>148.3</td><td>8.7</td><td>8.7</td><td>0.288</td><td>0.288</td><td>0.380</td><td>5 824</td><td>5 824</td><td>4 470</td></tr></table>

从结构的失效形貌图 14可以看出，当纤维体积含量较低时，应力波传播范围较大，整体结构的弹性变形范围比较广，但是整体结构的穿孔比较小。这是由于当 铝合金粘接板被冲破后，随着冲头的拔出，粘接板会出现回弹现象，最终影响了结构的穿孔大小。而当纤维体积分数变大后，粘接板的穿孔面积逐渐在变大，表明在被冲头冲破时，粘接板出现了较多的单元损伤删除，从而当冲头拔出后不再会影响穿孔面积。同样的现象从图 15的纤维层损伤图中也可以看出，随着纤维体积分数的增加，纤维层的穿孔面积也逐渐变大。这些结构的损伤失效现象也都验证了之前冲击响应规律的发生。

## 5    结 论

从纤维/基体微观尺度出发，借助应力放大系数考虑复合材料宏-微观的结构信息传递，结合微观失效准则 (MMF)从纤维/基体尺度考虑复合材料的初始失效与渐进损伤演化，再考虑碳纤维增强聚合物 (CFRP)/铝合金粘接面的损伤本构模型，建立 CFRP铝合金粘接板的多尺度有限元模型，对其抗低速冲击性能开展数值模拟，并参数化研究内部纤维铺层方向与纤维体积分数对结构冲击行为的影响。

V<sub>f</sub>=0.6  
![](images/421575bb27a21182046d8df0034097d9d0110bcc6ee2404bd778df2118dff3b4.jpg)

![](images/c93a0f653630d832469f29df20a0d0298425f395f72f9fd164f4c9c9f6ef16db.jpg)  
图 13    不同纤维体积分数 V 的 CFRP铝合金粘接板的冲击响应

Fig. 13    Impact response of CFRP aluminum alloy adhesive plate under different fiber volume fractions V  
![](images/e0e38af69f05b7717d6a768e7bc47734d0b05982e0c227ac486eb29470102297.jpg)

![](images/a46f03f8e6993d2ef55e45f67d371f7ca88f0d189300f6b9f17210cdbdc4484b.jpg)

![](images/444de0ae3cba0329575be5ad8cb478d509614b7df732872e072033a8137a80bc.jpg)

V<sub>f</sub>=0.5  
![](images/df68742fa4420ed32db3587e08adcdd0185c5cb0ffc6d4b58740352dbe68b8e6.jpg)

![](images/872aa805ad447b4bccb120ad50ac9a645f5adc08adce7541718ea49efe22e7bb.jpg)  
图 14    不同纤维体积分数的 CFRP铝合金粘接板的失效形貌  
Fig. 14    Damage morphologies of CFRP aluminum alloy adhesive plate under different fiber volume fractions

基于本文的研究，最终可以总结出一些结论如下：

![](images/b128e926453058909c36415dd93c6fd7966018689824283e1c7b576a74e6f3c5.jpg)  
图 15    不同纤维体积分数下复合材料层失效模式  
Fig. 15    Failure models of CFRP under different fiber volume fractions

(1) 基于纤维/基体尺度建立不同的微观代表性体积单元 (RVE)模型，在综合考虑计算效率与精度后，选择长方形 RVE模型预测单向 CFRP预浸料的力学弹性参数；

(2) 借助微观 RVE模型计算应力放大系数实现复合材料宏-微观信息传递，结合 MMF失效准则考虑复合材料初始失效与渐进损伤演化的宏-微观转换，并考虑 CFRP/铝合金粘接面建立 CFRP铝合金粘接板的数值模型，最终准确预测结构的抗冲击响应与失效模式；

(3) 通过对结构的参数化模拟分析，结果表明CFRP铺层角度的变化对 CFRP铝合金粘接板的抗冲击性能影响有限，最终的载荷响应与吸能效果都相近，只是由于纤维铺层方向的不同，内部复合材料的失效模式有所变化；

(4) 纤维体积分数对 CFRP铝合金粘接板的抗冲击性能影响较大，体积分数较低时，冲击载荷较大，结构损伤范围较广，以结构弹性变形为主；纤维体积分数较大时，冲击载荷较小，结构损伤范围局限于冲头接触区域，结构单元失效删除较多。

## 参考文献:

陶杰, 李华冠, 潘蕾, 等. 纤维金属层板的研究与发展趋势[J].[1]南京航空航天大学学报, 2015, 47(5)：626-636.TAO Jie, LI Huaguan, PAN Lei, et al. Review on researchand development of fiber metal laminates[J]. Journal ofNanjing University of Aeronautics and Astronautics，2015，47(5)：626-636(in Chinese).

HA N S, LU G X. A review of recent research on bio-[ 2 ] inspired structures and materials for energy absorption applications[J]. Composites Part B: Engineering， 2020， 181：107496.

SUN G Y, CHEN D D, ZHU G H, et al. Lightweight hybrid[ 3 ] materials and structures for energy absorption: A state-ofthe-art review and outlook[J]. Thin-Walled Structures， 2022，172：108760.

HE W T, WANG C Z, WANG S Q, et al. Characterizing and[ 4 ] predicting the tensile mechanical behavior and failure mechanisms of notched FMLs-combined with DIC and numerical techniques[J]. Composite Structures， 2020， 254：112893.

YAO L, MAO L Z, WANG Y C, et al. In-situ damage monitor-[ 5 ] ing and numerical characterization of three-point bending and incremental cycle flexural behavior of FMLs[J]. Mechanics of Advanced Materials and Structures， 2023： 1-19.

ZOPP C, DITTES A, NESTLER D, et al. Quasi-static and fa-[ 6 ] tigue bending behavior of a continuous fiber-reinforced thermoplastic/metal laminate[J]. Composites Part B: Engineering，2019，174：107043.

HE W T, WANG L F, LIU H C, et al. On impact behavior of[ 7 ] fiber metal laminate (FML) structures: A state-of-the-art review[J]. Thin-Walled Structures，2021，167：108026.

YU G C, WU L Z, MA L, et al. Low velocity impact of carbon[ 8 ]fiber aluminum laminates[J]. Composite Structures，2015，119：757-766.

YANG L, WU Z J, GAO D Y, et al. Microscopic damage[ 9 ]mechanisms of fibre reinforced composite laminates sub-jected to low velocity impact[J]. Computational MaterialsScience，2016，111：148-156.

QI Z C, LIU Y, CHEN W L. An approach to predict the[10] mechanical properties of CFRP based on cross-scale simulation[J]. Composite Structures，2019，210：339-347.

GE L, LI H M, LIU B S, et al. Multi-scale elastic property[11] prediction of 3D five-directional braided composites considering pore defects[J]. Composite Structures， 2020， 244：112287.

GHOLAMI M, AFRASIAB H, BAGHESTANI A M, et al. A[12] novel multiscale parallel finite element method for the study of the hygrothermal aging effect on the composite materials[J]. Composites Science and Technology，2022， 217：109120.

王猛. 碳纤维增强复合材料宏-细-微观损伤失效研究[D]. 南京:[13] 东南大学, 2020. WANG Meng. Damage and failure analysis of carbon fiber reinforced composites across macro-meso-micro scales[D]. Nanjing: Southeast University, 2020(in Chinese).

WANG M, HANG X C. Modified micro-mechanics based[14]multiscale model for damage analysis of open-hole com-posite laminates under compression[J]. Materials，2022，15(15)：5105.

蒋宏勇. CFRP薄壁结构耐撞性与失效机理研究[D]. 长沙:[15] 湖南大学 JIANG Hongyong. Research on crashworthiness and failure mechanisms of carbon-fiber reinforced polymer

composite thin-walled structures[D]. Changsha: Hunan University, 2021(in Chinese).

HA S K, JIN K K, HUANG Y C. Micro-mechanics of failure[16] (MMF) for continuous fiber reinforced composites[J]. Journal of Composite Materials， 2008， 42(18)： 1873- 1895.

LIAO B B, TAN H C, ZHOU J W, et al. Multi-scale modelling[17] of dynamic progressive failure in composite laminates subjected to low velocity impact[J]. Thin-Walled Structures，2018，131：695-707.

LOU X F, CAI H N, YU P F, et al. Failure analysis of com-[18] posite laminate under low-velocity impact based on micromechanics of failure[J]. Composite Structures， 2017，163：238-247.

ASTM. Standard test method for measuring the damage[19] resistance of a fiber-reinforced polymer matrix composite to a drop-weight impact event: ASTM D7136/D7136M− 12[S]. West Conshohocken: ASTM International, 2012.

XIA Z H, ZHANG Y F, ELLYIN F. A unified periodical[20] boundary conditions for representative volume elements of composites and applications[J]. International Journal of Solids and Structures，2003，40(8)：1907-1921.

李星, 关志东, 刘璐, 等. 复合材料跨尺度失效准则及其损伤演[21]化[J]. 复合材料学报, 2013, 30(2)：152-158.LI Xing, GUAN Zhidong, LIU Lu, et al. Compositemultiscale failure criteria and damage evolution[J]. ActaMateriae Compositae Sinica， 2013， 30(2)： 152-158(inChinese).

刘勇. 面向CFRP钻削的跨尺度数值模拟技术研究[D]. 南京:[22] 南京航空航天大学, 2020. LIU Yong. Research on scale-span numerical simulation techniques for CFRP drilling[D]. Nanjing: Nanjing University of Aeronautics and Astronautics, 2020(in Chinese).

JIN K K, HUANG Y C, LEE Y H, et al. Distribution of micro[23] stresses and interfacial tractions in unidirectional composites[J]. Journal of Composite Materials， 2008， 42(18)：1825-1849.

朱国华, 竺森森, 胡珀, 等. CFRP薄壁结构多尺度建模及耐撞性[24]分析[J]. 复合材料学报, 2023, 40(6)：3626-3639.ZHU Guohua, ZHU Sensen, HU Po, et al. Multi-scalemodeling and crashworthiness analysis of CFRP thin-walled structures[J]. Acta Materiae Compositae Sinica，2023，40(6)：3626-3639(in Chinese).

YAO L, YU H, WANG C Z, et al. Numerical and experi-[25] mental investigation on the oblique successive impact behavior and accumulated damage characteristics of fiber metal laminates[J]. Thin-Walled Structures，2021，166： 108033.

YAO L, WANG C Z, HE W T, et al. Influence of impactor[26] shape on low-velocity impact behavior of fiber metal laminates combined numerical and experimental approaches[J]. Thin-Walled Structures， 2019， 145： 106399.