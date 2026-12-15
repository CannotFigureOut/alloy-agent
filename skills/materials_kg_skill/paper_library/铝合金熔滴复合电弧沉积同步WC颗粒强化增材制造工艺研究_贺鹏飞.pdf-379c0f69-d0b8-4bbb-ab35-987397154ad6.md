DOI：10.3901/JME.2022.05.258

# 铝合金熔滴复合电弧沉积同步 WC 颗粒强化增材制造工艺研究

贺鹏飞 魏正英 杜 军 蒋敏博 马 琛(西安交通大学机械制造系统工程国家重点实验室 西安 710049)

摘要：针对铝基复合材料高效率、低成本增材制造，提出了铝合金熔滴复合电弧沉积同步颗粒强化增材制造新方法。实验研究中，以倾斜变极性电弧为热源，2024铝合金为基体材料，球形WC 颗粒为增强相。成形过程中，由熔滴发生系统产生的铝合金熔滴，竖直落入倾斜电弧产生的熔池，与此同时WC颗粒以气载粉的方式送入熔池后沿，并随着电弧和基板的相对运动分散在铝合金基体中。单道多层沉积实验结果表明，送粉位姿、载气流量和 WC 颗粒直径均对 $\mathrm { W C _ { P } / A l }$ 沉积过程影响显著。保持送粉方向平行于钨针轴线，且粉末流汇聚于熔池后沿时，有利于在沉积过程中保持电弧形态的稳定并获得较高的颗粒植入比例。金相分析显示， $\mathrm { W C _ { P } / A l }$ 沉积层内 WC 颗粒分布总体均匀，且颗粒与基体结合可靠；WC 颗粒的存在会抑制柱状晶的生长，并且当WC颗粒直径小于 $4 0 \mu \mathrm { m }$ 时，具有显著的晶粒细化效果。

关键词：增材制造；熔滴复合电弧沉积；铝合金；WC<sub>P</sub>/Al复合材料；微观组织中图分类号：TG444；TG146

# Investigation of Droplet + Arc Deposition Additive Manufacturing with WC<sub>P</sub> Simultaneous Reinforcement for Aluminum Alloy

HE Pengfei WEI Zhengying DU Jun JIANG Minbo MA Chen (The State Key Laboratory for Manufacturing Systems Engineering, Xi’an Jiaotong University, Xi’an 710049)

Abstract：A novel droplet + arc deposition additive manufacturing with ceramic particle simultaneous reinforcement has been proposed for the high-efficiency and low-cost fabrication of aluminum matrix composites. In the experimental study, the tilted variable polarity arc was used as heat source, Al2024 was used as the matrix and spherical WC particles were used as reinforcement phases. During the AM process, the droplets which generated from an independent generator fall vertically into the molten pool and the WC particles are feeding into the back edge of the molten pool simultaneously. The WC particles will disperse into the aluminum matrix with the relative motion of the arc and the substrate. The results show that the WC feeding direction, the flow rate of the carrie gas and the size of WC particle all have significant effects on the AM process. When the powder feeding direction is parallel to the axis of the tungsten needle, and the powder streams converge at the back edge of the molten pool, it is beneficial to maintain the stability of arc and obtain a high proportion of WC implantation. The metallographic analysis shows that the distribution of WC particles is generally uniform and the combination between WC particle and Al2024 matrix is reliable. The existence of WC will inhibit the growth of columnar crystals, and the grain size of matrix can be refined significantly when the WC size is less than 40 μm. Key words：additive manufacturing；droplet + arc deposition；aluminum alloy；WC<sub>P</sub>/Al composites；microstructure

## 0 前言

颗粒增强铝基复合材料因其出色的比强度、比刚度、高的传热系数和优异的耐磨性，受到航空航天和轨道交通等领域越来越多的关注<sup>[1-2]</sup>。传统颗粒增强铝基复合材料的制备技术主要有搅拌铸造法<sup>[3]</sup>和粉末冶金法<sup>[4]</sup>。但因工序复杂，工艺灵活度较低等问题，难以满足相关零部件短周期制造的需求。增强相的存在，会使得复合材料切削加工困难，因此零部件的成形往往依赖复杂模具和长时间的后处理工序。利用增材制造的方法，可以实现复合材料零件近净成形，其较高的工艺灵活度和短周期优势吸引了多种增材制造方法的参与。其中最有代表性的铝基复合材料增材制造方法有激光熔覆和激光选区熔化(Selective laser melting, SLM)。因增强相粉末和基体粉末的选择以及二者按比例调配的便利性，激光熔覆工艺在陶瓷颗粒以及其他耐磨颗粒增强铝基复合材料增材成形方面取得了较大突破<sup>[5-6]</sup>。但仍存在激光能量利用率低，沉积层孔隙率大以及沉积层宏观开裂等问题。SLM 工艺则主要应用于纳米颗粒增强铝基复合材料增材制造<sup>[7-8]</sup>。MARTIN 等利用SLM 工艺成功制备了纳米 $Z \mathbf { r }$ 颗粒增强7075 铝合金构件，纳米 Zr 颗粒作为异质形核点，实现了AM 沉积层柱状晶向等轴晶的转变，消除了内部热裂纹。然而，通常 SLM 工艺制备的复合材料强化相植入比例较低，对于沉积层的耐磨性提升并不明显，且沉积效率较低，设备成本和制造成本较高。

近年来，国内外相关学者开展了新型铝基复合材料增材制造方法研究。李福全等人研究了丝粉同步激光沉积工艺制备 $\mathrm { W C p / A l }$ 复合材料构件方法。研究了 $\mathrm { W C p / A l }$ 界面反应，发现一定比例的Ti颗粒能够抑制WC-Al中脆性 $\mathrm { A l } _ { 4 } \mathrm { C } _ { 3 }$ 相的形成，有利于提高沉积层力学性能<sup>[9]</sup>；制备了形貌良好的单道多层$\mathrm { W C p / A l }$ 沉积试样，发现 WC 颗粒的存在会抑制柱状晶的生长，并起到细化晶粒的作用<sup>[10]</sup>。由于铝合金对激光能量的吸收率较低，且铝合金熔池极易氧化，这在一定程度上限制了该工艺在铝基复合材料成形方面的进一步应用。

HERBST博士研究了丝粉同步电弧沉积工艺制备复合材料耐磨层工艺<sup>[11]</sup>，以高强钢为基体材料，以 SiC和 WC 颗粒为增强相，研究了送粉位姿和送粉量对颗粒增强相植入性能的影响，发现 WC颗粒植入性能明显优于 SiC颗粒。并以WC 为增强相制备了火车制动盘表面耐磨层，进行了相应的摩擦磨损性能测试。结果显示，增强相分布较为均匀且与基体材料结合良好，熔覆层耐磨性得到了明显提高。该工作表明，以电弧为热源的增材制造工艺在制备颗粒增强金属基复合材料方面是具有可行的。

变极性电弧被认为是铝合金高效率、低成本增材制造的理想热源之一。其较高的能量利用率和特殊的阴极清理功能使得沉积试样致密性高，层间结合可靠<sup>[12]</sup>。但传统的电弧熔丝增材制造方法，弧/丝之间往往具有较强的耦合关系，较小的匹配误差可能直接导致成形失败，这不利于直接探索增强相植入参数对成形过程和沉积层组织性能的影响。再加上铝合金高导热特性，电弧熔池的后沿往往很快凝固，难以为颗粒增强相的送进提供充足的空间。

基于上述原因，本文提出了熔滴复合电弧沉积同步颗粒强化增材制造新方法。以独立的熔滴发生系统替代传统电弧熔丝增材制造系统中的送丝机构，使得材料添加过程几乎不受电弧状态的影响，大大提高了工艺的适应性。电弧采用倾斜布置，将有效增加电弧熔池的长度，为铝合金熔滴和颗粒增强相的送进提供了较大的空间。本文以 2024 铝合金为基体材料，以 WC 颗粒为增强相，重点研究了送粉参数和粉末粒径对 $\mathrm { W C _ { P } / A l }$ 沉积过程的影响，制备了单道多层 $\mathrm { W C p / A l }$ 复合材料沉积试样，探究了WC 增强相对沉积层微观组织的影响。

## 1 工艺原理

熔滴复合电弧沉积同步颗粒强化增材制造系统主要由熔滴发生系统、增强颗粒送粉单元、气体保护钨极电弧(GTA)热源、惰性气氛手套箱、三维运动单元以及相应的工艺控制单元等 6 个模块构成。工艺原理如图 1 所示，基体金属材料置于坩埚内，通过感应加热熔化；在连续气压的驱动下，坩埚内的熔体会通过喷嘴内部的流道，最终在喷嘴末端形成金属射流，并离散为均匀的熔滴竖直落入倾斜电弧形成的熔池中。与此同时，颗粒增强相以气载粉的方式形成粉末流，送入熔池后沿。随着电弧和基板的相对运动，熔池快速凝固，颗粒增强相将分散在金属基体内形成颗粒增强金属基复合材料，并以逐道/逐层沉积的方式形成目标构件。

![](images/0d2b8e5c1d73771a08a62986fb0eed5afedf240d26a7c5d7f597806191999cc4.jpg)  
图1 熔滴复合电弧沉积同步颗粒强化增材制造工艺

颗粒增强相的存在首要目标是增加沉积层的耐磨性，同时也对基体材料微观组织有一定的晶粒细化作用。该工艺的提出旨在为高性能金属基复合材料构件高效率、低成本快速制造提供新的思路。

## 2 材料与试验方法

工艺研究中，基体材料和基板材料均为 2024铝合金，材料成分组成如表 1 所示。基体材料为直径 80 mm棒料，使用前先用车床车去表皮，再用无水乙醇清洗干净，最后放入过渡仓中抽真空备用。基板尺寸为 260 mm×220 mm×10 mm，使用前先用角磨机去除表面氧化层，再分别用5%的氢氧化钠溶液和10%的丙酮溶液清洗表面，去除表面残留油污，待空气中自然干燥后，使用无水乙醇清洗干净，最后放入过渡仓中抽真空备用。增强相为球形 WC颗粒，分别为直径 $7 5 \sim 1 5 0 ~ \mu \mathrm { m }$ 和 $2 5 \sim 3 8 ~ \mu \mathrm { m }$ 两种规格。图2为 WC 颗粒增强相 SEM图像。

表 1 2024 铝合金成分组成

<table><tr><td rowspan="2">材料</td><td colspan="8">化学成分质量分数(%)</td></tr><tr><td>Cu</td><td>Mg</td><td>Mn</td><td>Cr</td><td>Zn</td><td>Si</td><td>Fe</td><td>Al</td></tr><tr><td>Al-2024</td><td>3.8~4.9</td><td>1.2~1.8</td><td>0.3~1.0</td><td>0.1</td><td>0.25</td><td>&lt;0.5</td><td>&lt;0.5</td><td>其余</td></tr></table>

![](images/04a2104a62be892a07c61ad0a3d605e5dad1e1ce7e022c871e82f6d213c8caed.jpg)

(a)直径75\~150微米WC颗粒  
![](images/c16412c6e96fe21dcd464c581a5faa41ea5ac17a71cf79facbfc665f01051c93.jpg)  
(b)直径25\~38微米WC颗粒  
图 2 WC 颗粒 SEM 图像

热源采用奥地利福尼斯 MagicWave3000 型焊接电源，德国TBI公司生产的水冷型GTA自动焊枪。电弧采用脉冲变极性模式(图3为电弧波形示意图)，最大焊接电流 300 A。整个试验过程中，只改变电流大小，其他电弧参数保持不变。脉冲频率设定为10 Hz，基值电流 $I _ { b }$ 为峰值电流 $I _ { p }$ 的50%，一个脉冲周期 T 内基值电流时间 $T _ { b }$ 和峰值电流时间 $T _ { p }$ 各占50%。交流频率为 50 Hz，综合考虑电弧的熔化能力、阴极清理效果和钨极烧损情况，一个交流周期内 DCEN时间和 DCEP 时间之比设定为 7:3。

![](images/b8c36bab12e0479cf10e091c224285b3f0991da38e4252a0f54cdccd042239b2.jpg)  
图3 脉冲变极性电弧波形示意图

增强颗粒送粉系统采用南京中科煜宸生产的RC-PGF-S型单筒送粉器，送粉量为 $5 \sim 1 0 0 ~ \mathrm { m m } ^ { 3 } / \mathrm { s }$ 送粉重复精度1%。分粉器为自主设计，采用1 进2出的形式，粉末分配误差小于5% 。为了准确描述送粉嘴、喷嘴和电弧熔池之间的几何关系，首先定义两个平面：钨针轴线和喷嘴轴线形成的平面为 $\alpha$ ；两个送粉嘴轴线形成的平面为 $\beta$ 。成形过程中，送粉嘴和 GTA焊炬固定在一起，两个送粉嘴相对于平面 $\alpha$ 呈对称分布，送粉嘴之间的夹角为 $3 0 ^ { \circ }$ ，两个送粉嘴轴线与基板上表面交点之间的距离记为 $\delta _ { \mathrm { { p } } }$ <sub>P−</sub> ；为确保成形过程中电弧的稳定性，设计平面 $\beta$ 与钨针轴线平行，平面 $\beta$ 和钨针轴线之间的距离记为$\delta _ { \beta - \mathrm { T } }$ 。本文中，送粉嘴位姿仅通过 $\delta _ { \mathrm { { p } } }$ 和 $\delta _ { \beta - 1 }$ <sub>Τ</sub>两个参数进行调节，并与送粉量 $\varrho _ { \mathrm { w c } }$ 和载气流量 $\varrho _ { \mathrm { c G } }$ 共 4个参数称为送粉参数。试验中 $\delta _ { \mathrm { { \scriptsize { P - P } } } }$ 和 $\delta _ { \beta - \mathrm { T } }$ 各取三个水平，图4为不同水平下的送粉位姿示意图。

![](images/f961504edd42773cd3e305e04c23940e16d91e7f584b5307c89ee20dc531c9e9.jpg)  
(a) δp-p=0

![](images/a4448c3069adb72c991fbc30b6410a7e058a6c7fc0dfa9d77f76604faeab9d70.jpg)  
(b) $\delta _ { \mathrm { P - P } } { = } 4$

![](images/dc6904ecfe1490ba4722352a9075350076043f56df4768dc5a21f57231c6edd8.jpg)

![](images/8cf899f25454afdaf0f36bb44a339ef69c4195b2bc8bbe3d83c888918a037260.jpg)

(c) δp-P=8  
![](images/374ac5c29d6b076aebd438e87b0b00054c82e2e9b6993c8032eba6a85430a0e5.jpg)  
图4 送粉位姿示意图

![](images/5f26b4bdbdd93fcf30683e1fa38e62c28cc6645380ef0d96ac23bced091ad3bf.jpg)

## 3 工艺参数对增强相植入性能的影响

## 3.1 送粉参数对熔池形态的影响

对于电弧沉积工艺，熔池形态对于沉积层形貌具有决定性作用，因此探究送粉参数对熔池形态的影响十分必要。为保证送粉过程流畅，且颗粒增强相在离开送粉嘴时具有足够的动能打入熔池，通常载气流量不宜过低，但过高的载气流量对熔池的稳定性有不利的影响。因此，本文首先探究了载气流量和送粉位姿对熔池形态的影响。试验过程中施加电弧热源，但不添加铝合金熔滴，保持弧长为 8 mm，峰值电流为280 A，移动速度为 6 mm/s，基板温度为 $2 6 0 \mathrm { ~ \textdegree C }$ ，WC 颗粒采用直径为 $7 5 \sim 1 5 0 \mu \mathrm { m }$ 规格，送粉参数如表 2所示。

表 2 试验参数

<table><tr><td rowspan="2">试验编号</td><td colspan="4">工艺参数</td></tr><tr><td>载气流量 $Q_{\text{CG}}/(L/min)$ </td><td>距离 $\delta_{p-p}/mm$ </td><td>距离 $\delta_{\beta-T}/mm$ </td><td>送粉量 $Q_{\text{WC}}/(mm^3/s)$ </td></tr><tr><td>1#</td><td>0</td><td>4</td><td>5</td><td>0</td></tr><tr><td>2#</td><td>2.5</td><td>4</td><td>5</td><td>0</td></tr><tr><td>3#</td><td>5</td><td>4</td><td>5</td><td>0</td></tr><tr><td>4#</td><td>7.5</td><td>4</td><td>5</td><td>0</td></tr><tr><td>5#</td><td>10</td><td>4</td><td>5</td><td>0</td></tr><tr><td>6#</td><td>5</td><td>0</td><td>5</td><td>0</td></tr><tr><td>7#</td><td>5</td><td>0</td><td>8</td><td>0</td></tr><tr><td>8#</td><td>5</td><td>4</td><td>8</td><td>0</td></tr><tr><td>9#</td><td>5</td><td>8</td><td>2</td><td>0</td></tr><tr><td>10#</td><td>5</td><td>8</td><td>5</td><td>0</td></tr><tr><td>11#</td><td>5</td><td>8</td><td>8</td><td>0</td></tr><tr><td>12#</td><td>5</td><td>4</td><td>5</td><td>15</td></tr><tr><td>13#</td><td>5</td><td>4</td><td>5</td><td>30</td></tr><tr><td>14#</td><td>5</td><td>4</td><td>5</td><td>45</td></tr><tr><td>15#</td><td>5</td><td>4</td><td>5</td><td>60</td></tr></table>

试验1# 5#～ 探究了载气流量和熔池形态之间的关系，结果显示，当送粉位姿确定时，载气流量$\varrho _ { \mathrm { c G } }$ 对熔池形态影响显著。不同载气流量下的电弧照片如图5所示，载气的施加使得电弧向其前沿移动，且载气流量越大，电弧移动越明显。这使得熔池在长度方向上的尺寸被显著“压缩”，而宽度方向上的尺寸有所增加，熔池形态也由椭圆状向圆状过渡。

![](images/6c3a459f21381537859e1dc149301f17239ddc855ad5113661343d84ab8b4bb2.jpg)  
(a) $Q _ { \mathrm { C G } } { = } 0 \mathrm { L } / \mathrm { m i n }$

![](images/e79ba4b29d8f6045429d9045222369497c40e0fab8cb0a437a87291f2e517fc1.jpg)  
(b) QcG=5 L/min

![](images/6fd816a28f0e2451932254ee83be8ab2ad2d876c7d9aafaf7add9bc4825906fc.jpg)  
(c) $\scriptstyle Q _ { \mathrm { C G } } = 1 0 \mathrm { L } / \mathrm { m i n }$  
图5 不同载气流量下的电弧形态

图 6 为载气流量对熔池形态的影响规律，随着载气流量从 0 增加到 10 L/min，熔池宽度从 8.30 mm增加到 9.05 mm，与此同时，熔池向前沿移动的距离也从 0 增加到了 2.75 mm。一方面熔池的长度在缩小，另外一方面熔池在向着前沿移动，两方面的因素将使得熔池后沿的空间随着载气流量的增加而显著减小。因此过大的载气流量会使得熔滴、颗粒增强相和熔池之间的匹配难度加大，不利于成形过程的稳定。综合分析，认为载气流量 5 L/min 为最合适的工艺参数。

![](images/187a9b17213a90ca2ffb01a18096f3893b4d47a4f8c7b6c0599180ef581b2451.jpg)  
图6 载气流量对熔池形态的影响

送粉位姿对熔池形态的影响同样显著。当载气流量确定时，载气作用位置 $\delta _ { \beta - \mathrm { T } }$ 越靠近电弧中心，对电弧稳定性影响越大。当 $\delta _ { \beta - \mathrm { T } } = 8 \sharp$ (试验 7# 、8# 和11#)，载气作用位置几乎处于熔池外沿，此时载气对电弧的影响较小，因此熔池宽度的变化不明显，分别为8.70 mm、8.65 mm 和8.60 mm。当 $\delta _ { \beta - \mathrm { { T } } } = 5 \mathrm { { H } } \frac { \cdot } { \mathrm { { J } } }$ 试验6#、3#和10#形成了一组对比，熔池宽度分别为 8.90 mm、8.75 mm 和 8.30 mm。可见 $\delta _ { \mathrm { { P - P } } }$ 对熔池宽度的影响同样不可忽略，粉末束越汇聚，对电弧长度方向的“压缩”就越明显，熔池的宽度也越大。而当 $\delta _ { \beta - \mathrm { T } } = 2$ 时(试验9#)，熔池的宽度为7.30 mm，明显小于无载气作用时的 8.30 mm。此时载气的作用位于电弧两侧中央，气流的作用会使得电弧在宽度方向上受到压缩从而导致电弧稳定性较差。考虑到载气对电弧和熔池稳定性的不利影响，实际成形过程中应避免载气作用位置过分靠近电弧中心。

试验 3#、12# 15#～ 研究了送粉量对熔池形态的影响，试验过程中保持 $Q _ { \mathrm { C G } } \setminus \delta _ { \mathrm { p - p } }$ 和 $\delta _ { \beta - \mathrm { T } }$ 不变， $\varrho _ { \mathrm { w c } }$ 从 0增加到 $6 0 ~ \mathrm { m m } ^ { 3 } / \mathrm { s } .$ 。实测熔池宽度如图7 所示，可以发现，随着 $\varrho _ { \mathrm { w c } }$ 的增加，熔池宽度呈先减小后增大的趋势，而熔池向前沿移动的距离变化较小。

分析认为，一方面粉末吸收了小部分电弧能量，使得熔池能够接收的电弧能量有所减小；另一方面，粉末的送进迫使熔池向两测流动，使得熔池的宽度有所增加。总体上来看，当送粉量维持在 30 mm<sup>3</sup>/s以内时，对熔池宽度影响较小。

![](images/1f1a5d3c77a75cd6f436a92ce32e6fc63275c5cfb49b5ed6b804befe6c41d9bc.jpg)  
图7 送粉量对熔池形态的影响

## 3.2 送粉参数对 WC植入性能的影响

颗粒增强相的植入性能，主要通两方面来评价：复合材料沉积层形貌和颗粒增强相的植入比例。前者直接反应了沉积过程的稳定性和连续沉积的可行性，而后者则是反应复合材料性能的重要依据。保持沉积层形貌的稳定需要多个工艺参数协同，尤其需要合理的热输入控制，本文只针对送粉位姿对WC 植入性能的影响进行讨论，相关热输入条件直接给出。本文开展了 $\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 复合材料单道多层成形试验，沉积层长度为 160 mm, 层数为 10 层。保持移动速度为 6 mm/s，成形流量为 $1 0 0 ~ \mathrm { m m } ^ { 3 } / \mathrm { s }$ ，基板温度为 260℃，保护气流量为 15 L/min。每组试验仅改变送粉位姿，同时调节每层电流大小以保持沉积层宽度为 9～10 mm。单道多层沉积试验参数如表 3所示。

表3 多层沉积试验参数

<table><tr><td rowspan="2">试验编号</td><td colspan="4">试验参数</td></tr><tr><td>载气流量 $Q_{\text{CG}}/(L/min)$ </td><td>距离 $\delta_{\text{P-P}}/\text{mm}$ </td><td>距离 $\delta_{\beta-T}/\text{mm}$ </td><td>送粉量 $Q_{\text{WC}}/(mm^3/s)$ </td></tr><tr><td>16#</td><td>5</td><td>0</td><td>5</td><td>20</td></tr><tr><td>17#</td><td>5</td><td>4</td><td>5</td><td>20</td></tr><tr><td>18#</td><td>5</td><td>8</td><td>5</td><td>20</td></tr><tr><td>19#</td><td>5</td><td>4</td><td>8</td><td>20</td></tr></table>

考虑到增强相分布的差异性，单一截面图像分析很难得到准确的增强相植入比例，本文通过测试$\mathrm { W C p / A l }$ 多层沉积试样的密度来获得增强相的植入比例。试验16#\~19#得到的每个沉积试样在靠近中部的位置截取三个厚度为 10 mm的横截面试样，并用线切割去除基板部分以及试样两侧和顶部粘着的

WC 颗粒。通过排水法测出 $\mathrm { W C p / A l }$ 复合材料试样的密度并取平均值，则可通过式(1)推导出增强相的植入比例η 为

$$
\eta = \frac {\rho_ {\mathrm{WC/Al}} - \rho_ {\mathrm{Al}}}{\rho_ {\mathrm{WC}} - \rho_ {\mathrm{Al}}} \times 100 \%\tag{1}
$$

式中， $\eta$ 为复合材料 WC 颗粒体积分数； $\rho _ { \mathrm { W C / A l } }$ 为复合材料密度； $\rho _ { \mathrm { { A l } } }$ 为基体铝合金密度； $\rho _ { \mathrm { w c } }$ 为 WC颗粒密度。

表 4 为不同送粉位姿下获得的 $\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 沉积试样增强相植入比例(体积分数，下同)。可以发现，送粉位姿对WC 颗粒的植入性能影响非常显著。其中17#试验采用的送粉位姿获得了最高的植入比例5.1%，所获得的多层沉积试样和横截面 WC 颗粒分布如图 8 所示。而试验19#所得的沉积层，WC 植入比例仅为0.6 %。

表4 不同送粉位姿下的WC增强颗粒植入比例

<table><tr><td>试验编号</td><td>16#</td><td>17#</td><td>18#</td><td>19#</td></tr><tr><td>体积分数η(%)</td><td>3.7</td><td>5.1</td><td>2.2</td><td>0.6</td></tr></table>

![](images/bac5ff36fe2378255c6b97f2c86535185d38709db98a2167973acd6ed76ecf4b.jpg)  
(a) 多层沉积试样

![](images/dd8c55fbb482a123e897bafdddba881a30cf3c738bb03277cdf6d58a452aca0b.jpg)  
(b) 横截面与WC颗粒分布  
图 8 多层 $\mathrm { W C _ { P } / A l }$ 复合材料沉积试样

对比试验17#和19#可以发现，参数 $\delta _ { \beta - \mathrm { T } }$ 对植入比例 η 的影响最显著。参考图 4e 和 4f所示的送粉位姿能够发现，当 $\delta _ { \beta - \mathrm { T } } = 8$ 时，粉末作用位置几乎处于熔池外部，当飞行的 WC 颗粒冲击到正在凝固或已经凝固的沉积层表面时，绝大多数的颗粒会发生反弹，无法有效植入到沉积层内部。而当 $\delta _ { \beta - \mathrm { T } } = 5$ 时，粉末流能够覆盖熔池后半部分，从而在冲击熔池的过程中，部分颗粒能够直接打入熔池内部，还有部分颗粒会粘着于熔池表面，在铝合金熔滴添加过程中通过裹挟的方式进入熔池内部。

试验16# 18#～ 保持 $\delta _ { \beta - \mathrm { T } } = 5$ ，以 $\delta _ { \mathrm { { P - P } } }$ 为变量考察了送粉位姿对 WC 颗粒植入比例的影响。参考图4a～4c可知，当 $\delta _ { \mathrm { { P - P } } } = 0$ 时(试验16#)，两束粉末流汇聚于熔池中心线上，载气的压力和粉末流的冲击力使得熔池向沉积侧攀升受阻，而更倾向于向两侧铺展。为了保证沉积层宽度维持在合理范围，需要适当降低电弧热输入，这将导致熔池尺寸减小，因此植入比例低于试验17# 所得试样。当 $\delta _ { \mathrm { { P - P } } } = 8$ 时(试验18#)，两束粉末流作用位置偏向沉积层两侧，仅有部分 WC 颗粒能够作用到熔池范围内，因此总体植入比例偏低。图 4b 和 4e 所示的送粉位姿即为试验17#所采用的试验参数。两束粉末流的作用范围覆盖熔池后半部分，且在熔池中心线附近重叠较小。这在一定程度上减小了载气压力和粉末冲击力对熔池向沉积侧流动的阻力，使得沉积过程较为稳定，颗粒植入比例达到了 5.1%。

总的来看，相比于传统复合材料制备方式，采用电弧沉积同步颗粒强化的方法能够植入到铝合金基体中的 WC 颗粒较少。对比 HERBST 博士 的研究，也可以得到类似的结论，事实上相比于钢基体，铝基体的电弧熔池长度更小，也更加难以植入高比例的 WC 颗粒。分析认为，提高颗粒的飞行速度，有利于颗粒直接打入熔池，从而提高增强相的植入性能。然而维持电弧的稳定和熔池形态的稳定是电弧沉积的基础，增强相植入过程的载气对电弧形态有不利影响，难以通过提高载气流量的方式提高颗粒植入过程的飞行速度。再者，电弧沉积过程往往需要沉积材料有足够好的流动性，增强相的引入，对熔池的流动产生了不利的影响，使得沉积过程的稳定性变差。因此，在沉积过程稳定性和增强相植入比例之间存在一定矛盾，实际应用中需要根据目标构件的服役环境，对二者做出协调。在基本满足沉积过程稳定的前提下，提高增强相的植入比例，有利于获得更佳的耐磨性能。

## 4 增强相对微观组织的影响

## 4.1 WC颗粒在铝合金基体中的分布

由熔滴复合电弧沉积同步颗粒强化增材制造工艺获得的 $\mathrm { W C p / A l }$ 复合材料沉积层内 WC 颗粒分布总体上较为均匀，但仍存在分布差异。图 8b 和图 9分别为沉积层横截面和纵截面上的颗粒分布 SEM图像，颗粒分布图均通过多张低倍 SEM 图像拼接而成。图中白色小点为 WC 颗粒增强相，其余的黑色部分为 2024铝合金基体。可以看到横截面上的 WC颗粒占比和纵截面上的WC 颗粒占比基本相当，这表明WC 颗粒在2024铝合金基体中的总体分布较为均匀。同时也可以发现，WC颗粒在试样下半部分的植入比例要高于上半部分，这应当和电弧熔池的尺寸变化有关。随着沉积高度的增加，熔池散热条件变差，为保证沉积层宽度均匀，电弧的热输入会逐渐减小。低电流条件下的电弧相比高电流条件下的电弧，其抗送粉载气干扰的能力较差，因此随着沉积高度的增加，电弧熔池的长度会有一定程度的减小，从而导致 WC 颗粒植入量减小。WC 颗粒在局部区域的分布存在较大差异，可以看到截面中存在多处颗粒聚集的现象，也存在尺寸约为 1 mm×1 mm的无颗粒区域。

![](images/9a8916a02e3bac05d3a3a40d7474498b8b965a33fcaeb1b637e05e5ea4cc8b58.jpg)  
图 9 WC 颗粒在 $\mathrm { W C _ { P } / A l }$ 沉积试样纵截面中的分布

图 10 为 $\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 复合材料沉积层典型微观缺陷，可以看到伴随颗粒存在的气孔为最主要的缺陷形式。在颗粒增强相对团聚的位置，这种气孔缺陷最为明显，最大尺寸达到了约 $1 5 0 \mu \mathrm { m } .$ 。复合材料沉积层上表面图像如图 11 所示，图 11 中亮黑色的小点为沉积层表面粘附的WC 颗粒，将会在下一层沉积过程中通过熔池的裹挟作用转移至基体内部。而更多的WC颗粒会利用载气作用产生的动能突破熔池表面，直接打入熔池内部。在颗粒打入熔池的过程中，将会在熔池中形成气相深孔，其中部分气体会随着周围熔体的填充而快速排出。受到 WC颗粒和铝液浸润性限制，颗粒表面的气体难以被铝液完全取代，从而随着熔池的快速凝固留在了沉积层内部，形成了伴随颗粒存在的气孔缺陷。

![](images/787629a8b008b924562f23cf2e0fba8fb100cbc012029c37d216b02ab2693cc7.jpg)

图 10 $\mathrm { W C _ { P } / A l }$ 沉积层微观缺陷  
![](images/b606d4c3b91675e6b1f95ecf6f3970578f27f15c8ba8f9db1c5e66519f02a6ca.jpg)  
图 11 $\mathrm { W C _ { P } / A l }$ 沉积试样上表面图像

## 4.2 增强相对沉积层显微组织的影响

$\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 沉积试样 XRD 图谱如图 12 所示，可以看出沉积层内含有的相主要为 Al、 ${ \mathrm { W } } _ { 2 } { \mathrm { C } } , \ { \mathrm { W } } { \mathrm { C } } ,$ ${ \mathrm { A l } } _ { 2 } { \mathrm { C u } } ( \theta$ 相)和 $\mathbf { A l } _ { 2 } \mathbf { C u M g } ( S$ 相)。其中 Al、θ 和 S 为Al-2024 组成相， $\mathrm { W } _ { 2 } \mathrm { C }$ 和 WC 为 WC 颗粒组成相，此外未识别出明显的界面反应生成相。

![](images/af86978d07eaa177d6f219937ff2e68972e16d99e7453fdd358498f333f737b5.jpg)  
图 12 $\mathrm { W C _ { P } / A l }$ 沉积试样 XRD 图谱

如图 13a 所示，在 1000倍电镜下，可以观察到WC 增强相呈亮白色、α铝基体呈黑色、θ (亮白色)和 S (灰白色)二次相弥散在晶粒内部或呈网状分布在晶界处<sup>[13]</sup>。可以看到，WC 增强相和铝合金基体之间具有清晰的边界，但二者之间不是简单的机械嵌合，而是发生了元素之间的相互扩散<sup>[9]</sup>。EDS线扫描结果(图13b)显示，二者之间的界面厚度为1～2 μm。

![](images/b3416969148373b5c1567acfafdfded702aa6e2a82fdba1b73c0d930b546be8a.jpg)

(a) $\mathrm { W C _ { P } / A l }$ 界面SEM图像  
![](images/170216e1a5f6fd1de8c1b66d3382794568ef4689547ea1d76cd1d60f423a574c.jpg)

![](images/8822e7d28a2ab477302599a924c525fbcb2c494901affce965d5fbf790186b20.jpg)  
(b) $\mathrm { W C _ { P } / A l }$ 界面EDS线扫描结果  
图 13 $\mathrm { W C _ { P } / A l }$ 界面SEM图像与EDS线扫描结果

图 14 为颗粒增强相周围组织 SEM 图像，可以看到 WC 增强相周围存在少量的细小晶粒，而远离WC 增强相的区域多为粒径超过 $1 0 0 ~ { \mu \mathrm { m } }$ 的粗大晶粒。从图15所示 EBSD图像中可以更加直观的看到晶粒的形态和尺寸变化。测试中试样水平放置，测试区域为纵截面，扫描步长为 5 μm。图中较大白色圆点为 WC增强相，其余着色部分为Al-2024 基体。可以清晰地看到有颗粒聚集的区域，晶粒呈现较细小的等轴晶，无颗粒的区域晶粒呈现粗大的等轴晶、枝晶或者柱状晶。从晶粒的分布位置可以看出，柱状晶的生长难以穿越颗粒增强相，因此 WC 颗粒的存在能够在一定程度上抑制柱状晶的生长。

![](images/0763f0724d1be8858a5dc9c366de59723b94ec14c8926bea9ea8160881100fe3.jpg)

图 14 $\mathrm { W C _ { P } / A l }$ 复合材料微观组织(WC 粒径 75～150 μm)  
![](images/5a6238dda118d52d962b722b935f1d987239b3408a055367d40f5ddfa934685a.jpg)  
图 15 $\mathrm { W C _ { P } / A l }$ 复合材料纵截面EBSD图像

为了进一步探究WC颗粒直径对组织晶粒细化效果的影响。以粒径为 $2 5 \sim 3 8 ~ \mu \mathrm { m }$ 的球形 WC 颗粒为增强相进行了多层沉积试验。试验过程中发现，当增强相粒径由 $7 5 \sim 1 5 0 \mu \mathrm { m }$ 减小到 $2 5 \sim 3 8 ~ \mu \mathrm { m }$ 时，粉末对电弧有一定程度的遮蔽现象，与此同时细小的粉末覆盖在熔池表面会进一步降低熔池的流动性，使得成形形貌变差(图 16)。金相分析发现，WC颗粒增强相在横截面内的分布呈现明显的分层现象，分布均匀性较差，整体植入比例约为 0.5%，远低于大粒径 WC 增强相在沉积试样中的植入比例；沉积层内部的主要微观缺陷依然是伴随 WC颗粒存在的气孔缺陷，同样未发现明显的微观裂纹。

![](images/3d7c08f08f457645a78e1570f594f2deda68a9f6767baea2a3a190f5ba76b764.jpg)  
(a) 沉积试样  
(b) 横截面  
图 16 多层 $\mathrm { W C _ { P } / A l }$ 沉积试样(WC 粒径 $2 5 \sim 3 8 ~ \mu \mathrm { m } )$

图 17 为沉积层横截面中部区域的微观组织，可以看到颗粒增强相周围较大的范围内，晶粒呈细小的等轴晶状，而远离增强相的区域，晶粒尺寸明显增加。对比图 14 可以发现，小粒径 WC 增强相对基体组织的晶粒细化效果更加明显，细晶区的组织也更加均匀。EBSD 测试结果更加直观地体现了小粒径 WC 增强相对基体组织晶粒形态的影响(图 18)。

![](images/0aa1f1b749d6d41a3a8d9c244c657f4dc89ffb8d9085070e2519f5fe7c89b46c.jpg)  
图 17 $\mathrm { W C _ { P } / A l }$ 复合材料微观组织(WC粒径 $2 5 { \sim } 3 8 ~ \mu \mathrm { m } )$

测试中， $\mathrm { W C _ { P } / A l }$ 试样水平放置，扫描步长为$1 . 5 \mu \mathrm { m } .$ 。从图 18a 所示的 50 倍EBSD 图像中可以看到，WC 颗粒在基体中的分布呈现一定的分层现象，且颗粒聚集区域的晶粒尺寸和无颗粒区域的晶粒尺寸差异十分显著。统计晶粒尺寸可以发现，铝基体中无颗粒增强区域的晶粒尺寸为 $4 0 \sim 1 6 0 \ \mu \mathrm { m }$ ，平均粒径为 $7 8 \ \mu \mathrm { m } ;$ 而颗粒增强区域的晶粒尺寸主要分布在 $5 ~ { \mu \mathrm { m } }$ 到 $4 0 ~ { \mu \mathrm { m } }$ 之间，平均尺寸为 $2 1 \ \mu \mathrm { m } .$ 。由统计结果可知，颗粒增强区域的晶粒尺寸约为无颗粒增强区域晶粒尺寸的 1/4。图 18b 所示为细晶区200 倍 EBSD 图像，可以看到组织细小且均匀，多为理想的等轴晶。金相分析表明，WC 颗粒的存在对铝合金基体晶粒形态影响显著，且增强相粒径越小，其对基体组织的晶粒细化效果越显著。

![](images/c5292a1c27df2af92871ce8010706cf35f05efa3cadc27308b812c70783c047e.jpg)

(a) 横截面微观组织50倍EBSD图像  
![](images/9cd692a0d5665898a7b1a20ac2232c46a56d9ec8bfa1c11709965d4b739a0b07.jpg)  
(b)细晶区200倍EBSD图像  
图 18 $\mathrm { W C _ { P } / A l }$ 微观组织 EBSD(WC 粒径 $2 5 \sim 3 8 ~ \mu \mathrm { m } )$

## 5 结论

(1) 提出了铝合金熔滴复合电弧同步颗粒强化增材制造新工艺。以 2024 铝合金为基体材料，球形WC 颗粒为增强相，脉冲变极性 GTA为热源，实现了形貌良好、增强相植入比例较高的 $\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 复合材料单道多层试样成形，验证了新工艺对于铝基复合材料构件快速制造的可行性。

(2) 探究了送粉参数对增强相植入性能的影响。发现送粉载气的存在会干扰电弧形态，迫使电弧向熔池前沿移动，从而显著压缩熔池长度，降低沉积过程的稳定性。当载气流量为5 L/min，且粉末流作用范围覆盖熔池后半部分时，能够在维持电弧稳定的同时，实现较高的WC 增强相植入比例(最高值为 5.1%)。

(3) 金相分析表明，颗粒在基体中的分布总体上较为均匀，但存在局部差异。WC增强相和2024铝合金基体结合良好， $\mathrm { W C } _ { \mathrm { P } } / \mathrm { A l }$ 沉积层内部主要缺陷为伴随在颗粒周围的微观气孔。WC 增强相的存在能够抑制柱状晶的生长，并且具有细化晶粒的作用。当 WC 颗粒尺寸为 $7 5 \sim 1 5 0 ~ \mu \mathrm { m }$ 时，增强相周围小范围区域组织晶粒尺寸减小；当 WC 颗粒尺寸为

$2 5 \sim 3 8 ~ \mu \mathrm { m }$ 时，WC 颗粒周围较大范围晶粒细密，细晶区晶粒尺寸为 $5 \sim 4 0 \mu \mathrm { m }$ ，平均尺寸为 $2 1 \mu \mathrm { m } .$

## 参 考 文 献

[1] MORTENSEN A ， LLORCA J. Metal matrixcomposites[J]. Annual Review of Materials Research，2010，40：243-270.

[2] YU W H，SING S L，CHUA C K，et al. Particle-reinforced metal matrix nanocomposites fabricated by selective laser melting：A state of the art review[J]. Progress in Materials Science，2019，104：330-379.

[3] SAHIN Y. Preparation and some properties of SiC particle reinforced aluminium alloy composites[J]. Materials & Design，2003，24(8)：671-679.

[4] MAO Changhui，SUN Xudong，LIANG Qiushi，et al. Interfacial reaction process of the hot-pressed WC/2024Al composite[J]. Rare Metals，2013，32(4)：397-401.

[5] SUN Ronglu，LEI Yiwen. Microstructure and hardness of laser clad $\mathrm { S i C _ { p } { - } A l }$ composite coatings on Al alloys[J]. Materials Letters，2008，62(17)：3272-3275.

[6] LI Yuxin ， ZHANG Pengfei ， BAI Peikang ， et al.Microstructure and properties of Ti/TiBCN coating on7075 aluminum alloy by laser cladding[J]. Surface &Coatings Technology，2018，334：142-149.

[7] MARTIN J H，YAHATA B D，HUNDLEY J M，et al. 3Dprinting of high-strength aluminium alloys[J]. Nature：International Weekly Journal of Science ， 2017 ，549(7672)：365-369.

[8] 叶寒，黄俊强，张坚强，等. 纳米WC增强选区激光熔化 AlSi10Mg 显微组织与力学性能[J]. 材料工程，2020，48(3)：75-83.YE Han，HUANG Junqiang，ZHANG Jianqiang，et al.Microstructure and mechanical properties of nano-WCreinforced AlSi10Mg fabricated by selective lasermelting[J]. Journal of Materials Engineering，2020，48(3)：75-83.

[9] LI Fuquan，GAO Zhenzeng，ZHANG Yang，et al. Alloying effect of titanium on WC<sub>p</sub>/Al composite fabricated by coincident wire-powder laser deposition[J]. Materials & Design，2016，93：370-378.

[10] 李福泉，李明伟，冯鑫友，等. 丝粉同步激光沉积制备WC<sub>p</sub>/Al 复合材料构件工艺[J]. 中国有色金属学报，2019，29(2)：270-278.LI Fuquan，LI Mingwei，FENG Xinyou，et al. Process ofWC<sub>p</sub>/Al matrix compound fabricated by coincidentwire-powder laser deposition[J]. The Chinese Journal ofNonferrous Metals，2019，29(2)：270-278.

[11] HERBST S. Investigation of a ceramic metal matrix

composite functional surface layer manufactured usinggas tungsten arc welding[D]. Bedfordshire ： CranfieldUniversity，2014.

[12] AYARKWA K F，WILLIAMS S W，DING J. Assessing the effect of TIG alternating current time cycle on aluminium wire+arc additive manufacture[J]. Additive Manufacturing，2017，18：186-193.

[13] QI Zewu，CONG Baoqiang，QI Bojin，et al. Properties of wire + arc additively manufactured 2024 aluminum alloy

with different solution treatment temperature[J]. MaterialsLetters，2018，230：275-278.

作者简介：贺鹏飞，男，1991 年出生，博士研究生。主要研究方向为铝合金电弧增材制造。

E-mail：pengfeihe@stu.xjtu.edu.cn

魏正英(通信作者)，女，1967 年出生，博士，教授，博士研究生导师。主要研究方向为智能节水灌溉、微流体器件设计与制造、金属增材制造。Email：zywei@mail.xjtu.edu.cn