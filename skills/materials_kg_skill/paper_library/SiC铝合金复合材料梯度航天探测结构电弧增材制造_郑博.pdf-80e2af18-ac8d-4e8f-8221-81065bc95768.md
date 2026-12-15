DOI：10.3901/JME.260136

# SiC铝合金复合材料梯度航天探测结构电弧增材制造

郑 博 <sup>1,</sup> <sup>2</sup> 余圣甫 <sup>1,</sup> <sup>2</sup> 余振宇 <sup>1,</sup> <sup>2</sup> 孟筱灏 <sup>1,</sup> <sup>2</sup>

(1. 华中科技大学材料科学与工程学院 武汉 430074；2. 华中科技大学材料成形与模具技术全国重点实验室 武汉 430074)

摘要：含SiC 2 wt.%以上铝合金材料梯度航天探测结构具有良好的抗变形能力，常用于制备高超声速飞行器导引头。研制具有良好工艺性能的含SiC铝合金粉芯丝材，分析铝合金材料梯度航天探测结构特点并进行了双丝电弧增材制造工艺研究。结果表明，开发的 Al-Si-SiC 合金体系粉芯丝材在双丝电弧增材制造过程中，对主丝电弧稳定性影响小，沉积金属具有较高的强度和高的弹性模量。分析了铝合金材料梯度航天探测结构特点，采用分区成形策略，旁轴送丝电弧增材制造构件成型精度控制方法，制备出了SiC质量分数从2%～4%材料梯度变化的铝合金梯度航天探测结构，结构件平均尺寸偏差为±1.16 mm，在5g加速度、10 min振动测试条件下未发生明显变形、开裂现象，抗振动变形能力强。研究结果可为制备高性能陶瓷相改性航天复杂铝合金构件提供理论依据和基本数据。

关键词：碳化硅；材料梯度结构；双丝电弧增材制造；铝合金中图分类号：TG47

# Study on Wire Arc Additive Manufacturing of SiC Aluminum Alloy Composite Gradient Space Exploration Structure

ZHENG Bo<sup>1,</sup> <sup>2</sup> YU Shengfu<sup>1,</sup> <sup>2</sup> YU Zhenyu<sup>1,</sup> <sup>2</sup> MENG Xiaohao<sup>1,</sup> <sup>2</sup>

(1. School of Materials Science and Engineering, Huazhong University of Science and Technology, Wuhan 430074; 2. State Key Laboratory of Materials Processing and Die and Molud Technology, Huazhong University of Science and Technology, Wuhan 430074)

Abstract：The gradient space exploration structure containing SiC 2 wt.% or more has good deformation resistance and is often used to prepare hypersonic vehicle seeker. The fine core wire of aluminum alloy containing SiC with good technological properties was developed, the structure characteristics of aluminum alloy material gradient space probe were analyzed, and the double wire arc additive manufacturing technology was studied. The results show that the developed Al-Si-SiC alloy system has little influence on the stability of main wire arc in the process of double wire arc additive manufacturing, and the deposited meta has high strength and high elastic modulus. The aluminum alloy gradient space detection structure was analyzed, and the aluminum alloy gradient space detection structure with SiC gradient varying from 2 wt.%-4 wt.% was prepared by adopting the zonal forming strategy and the forming precision control method of the axial wire feeding arc additive manufacturing components The average size deviation of the structural components was ±1.16 mm. Under a 5g acceleration and a 10 min vibration test, there was no significant deformation or cracking observed, demonstrating strong resistance to vibration-induced deformation. The research results provide theoretical basis and basic data for the preparation of high performance ceramic phase modified aerospace complex aluminum alloy components

Key words：SiC；material gradient structure；double wire arc additive manufacturing；aluminium alloy

## 0 前言

铝合金轻质、比强度高，是制备航天大型复杂金属构件的重要材料<sup>[1]</sup>，因其弹性模量低，造成结构抗变形能力差，无法满足对高尺寸稳定性金属构件的需求，如高超声速飞行器导引头上的梯度航天探测结构。高超声速飞行器在高机动飞行时，会由于发射过载、变向受力、传动受力产生强振动冲击，由于铝合金具有低的抗变形能力，使得梯度航天探测结构尺寸容易发生变形，降低制导精度<sup>[2-3]</sup>。在铝合金中加入大量 SiC 陶瓷，形成陶瓷铝基复合材料，使得铝合金具有高抗变形能力，能满足航天探测结构对高尺寸稳定性能的要求<sup>[4]</sup>。电弧增材制造技术能制造出大型、复杂、材料梯度的铝合金结构件，是制备铝合金梯度航天探测结构的重要方法 ，适用于 SiC 质量分数 2%以上铝合金梯度航天探测结构的制造。

电弧增材制造构件的性能取决于沉积金属的性能，而沉积金属性能与丝材的化学成分相关，学者已开展了大量关于电弧增材制造专用粉芯丝材的研究。齐膑等<sup>[7]</sup>开发了一种富含 V 的合金钢药芯焊丝，电弧增材制造过程中电弧燃烧稳定，利用开发的粉芯丝材制备出高层建筑多向钢节点，抗拉强度大于 500 MPa。代轶励等<sup>[8]</sup>开发了一种富含 Si、Mn 联合脱氧的 460 MPa 级粉芯丝材，并应用于十向钢节点制造，构件具有高抗拉性能和冲击性能。TREUTLER 等<sup>[9]</sup>开发了一种 WC 质量分数在 0.2%～0.8%的粉芯丝材，沉积金属耐磨性大幅提高。可见，调控粉芯丝材的化学成分可有效调控沉积金属的性能。目前，关于 SiC 陶瓷铝合金粉芯丝材的研究鲜有报道。

当沉积金属中SiC质量分数达到2%及以上时，增材制造出的含 SiC 铝合金构件具有高抗变形能力，此时，粉芯丝材中包覆的 SiC 颗粒质量分数将达到 15%～20%。由于 SiC 属于电绝缘体，不导电，采用单丝电弧增材制造，电弧稳定性差，影响成形精度甚至无法成形。采用双丝电弧增材制造技术，以电弧稳定性好的无 SiC 铝合金丝材作为主丝，含SiC 铝合金粉芯丝材作为辅丝，且通过改变旁轴送丝速度可以制造 SiC 含量不同的构件，是制备高含量陶瓷铝合金构件的有效方法。闫欢<sup>[10]</sup>以 ER5356为主丝，ER2319和 Zn 丝为辅丝，进行三丝电弧增材制造，通过改变旁轴送丝速度调控沉积金属的化学成分，获得了不同成分的 Al-Zn-Mg-Cu 系合金。

罗晓宇等<sup>[11]</sup>以 ER5356 为主丝，AZ31 为辅丝，改变主丝与辅丝送丝速度比，电弧增材制造沉积金属中Mg 的质量分数可从 7.6%提升到 12.4%。SHEN 等<sup>[12]</sup>报道了 Fe 丝与 1080Al 丝的双丝电弧增材制造，通过调控 Al 丝的送丝速度，制备出了 Al 的原子分数为 15%～55%的 FeAl 梯度直壁墙。可见，双丝电弧增材制造能够实现在沉积金属引入不同含量第二相。

电弧增材制造构件的精度取决于分区成形策略和路径规划两方面，学者已开展了大量关于电弧增材制造精度控制的研究。DING 等<sup>[13]</sup>首次采用分区成形策略，将构件划分为 3 个部分，按照顺序依次沉积，先沉积部分可作为后沉积部分的支撑结构，实现了无支撑管板复合体零件的制造。HE 等<sup>[14-15]</sup>在成形舰船艉轴架时，将完整的构件模型按照法向量不同单独划分为若干个子模型，再对各个子模型进行电弧增材制造，制备的舰船艉轴架平均尺寸精度在±0.6 mm 以内。FAROUKI 等<sup>[16]</sup>提出了轮廓偏置填充路径方法，将外轮廓依次沿轮廓中心点偏置一定距离，各个曲线单道之间保持平行关系，并保持固定的搭接量，可实现曲面形状结构的制造。可见，电弧增材制造高精度、复杂金属构件的关键在于成型策略和路径规划方法。然而，梯度航天探测结构属于具有悬空结构的材料梯度构件，涉及双丝工艺，相关成形策略及路径规划方法技术均鲜有报道。

本文开发一种含 SiC 的铝合金粉芯丝材，研究了粉芯丝材的工艺性、沉积金属微观组织和力学性能；利用开发的含 SiC 铝合金粉芯丝材双丝电弧增材制造梯度航天探测结构，研究双丝协同电弧增材制造分区成形策略、精度控制方法，并对制备的构件进行三维测量分析，为具有高抗变形能力的梯度航天探测结构制备提供了工艺与理论基础。

## 1 试验设备、材料与方法

## 1.1 双丝电弧增材制造平台

双丝电弧增材制造实验平台由福尼斯 CMT 弧焊机、KUKA机器人、变位机和旁轴送丝装置组成，如图 1 所示。旁轴送丝装置主要由一台步进电机、送丝轮和压丝装置组成，可实现直径 1～1.6 mm的旁轴丝材送入，速度最高可达 4 m/min。旋转平台由涡轮蜗杆、步进电机和电机驱动器组成，可实现以主丝中轴线为中心的360°范围内旋转运动，通过外置 I/0 信号端口，利用信号总线可与机器人控制柜进行通信，如图1 所示。

![](images/12fd9cc41049e98191748c6f5f35963e9bac106941cbf9d2f4b63e259eb462b6.jpg)  
图1 双丝电弧增材制造平台

双丝电弧增材制造过程中主丝为无 SiC 的铝合金丝材，提供热源；辅丝为含 SiC 陶瓷的铝合金粉芯丝材，用于向沉积金属中引入 SiC 陶瓷。双丝电弧增材制造时，采用CMT-P模式，辅丝与主丝的夹角为 45°，辅丝置于主丝前。所用气体为高纯氩气，气体流量为 20 L/min。

## 1.2 SiC陶瓷粉芯丝材的制备

SiC陶瓷铝基粉芯丝材由1060铝带包覆粉芯制备而成，具体流程如下：成型辊将铝带卷制成 U型，传送带带动含 SiC 的混合粉末运动，使粉末注入 U型铝带槽中，封口辊将U型铝带闭合搭接成 O型，成型后获得直径较大的粉芯丝材，随后通过拉拔减径阶段减小丝材直径到目标直径1.6 mm。

SiC 陶瓷铝合金粉芯丝材可用于制备高尺寸稳定性铝合金构件，粉芯丝材沉积金属需要具备较高强度和高弹性模量。为此，确定外加 SiC 陶瓷粉芯丝材合金元素为 Si、Mg、Cu、Zn、Mn、Ti 及陶瓷颗粒 SiC。SiC 陶瓷的选择依据如下：铝合金基体的弹性模量约为 70 GPa，而 SiC陶瓷的弹性模量约为480 GPa，在铝合金中加入陶瓷能够提高沉积金属的弹性模量，进而提高构件的尺寸稳定性。主要元素设计依据如下：Si 可提高合金的热稳定性，改善合金的流动性，降低合金的热膨胀系数，此外，Al与 SiC 极易发生有害界面反应 $\mathrm { A l } { + } 3 \mathrm { S i C } {  } \mathrm { A l } _ { 4 } \mathrm { C } _ { 3 } { + }$ 3Si，生成 $\mathrm { A l } _ { 4 } \mathrm { C } _ { 3 }$ 脆性相恶化强度性能<sup>[17]</sup>，采用 Si作为粉芯丝材中的主要合金元素，可降低有害界面反应的正向进行速率，抑制 $\mathrm { A l } _ { 4 } \mathrm { C } _ { 3 }$ 生成；Mg 提高合金的强度和硬度，增加材料的塑性，同时还可调节合金晶粒的长大速度，改善合金的晶界结构。表 1 为本文开发的两种不同 SiC 成分的铝合金粉芯丝材。

表1 制备的铝合金粉芯丝材(质量分数)

<table><tr><td></td><td>Mg</td><td>Si</td><td>Cu</td><td>Zn</td><td>Mn</td><td>Ti</td><td>SiC</td><td>Al</td></tr><tr><td>1#</td><td>0.57</td><td>17.62</td><td>0.86</td><td>0.25</td><td>0.23</td><td>1.72</td><td>34.48</td><td>余量</td></tr><tr><td>2#</td><td>0.57</td><td>17.62</td><td>0.86</td><td>0.25</td><td>0.23</td><td>1.72</td><td>68.97</td><td>余量</td></tr></table>

## 1.3 含 SiC铝合金梯度航天探测结构三维图及几何尺寸

航天光学梯度探测结构是高超声速飞行器的红外导引头中用于装载红外探测器，获取目标图像，起精确制导作用的重要装置，其三维模型及二维几何尺寸如图 2 所示，各梯度区间的 SiC 含量如表 2所示。梯度航天探测结构的第一部分为承力部位，由 SiC质量分数为 2%的高强度陶瓷铝合金组成，可确保承力部分具有高强度，与飞行器舱体结合牢固；第二、三、四部分 SiC 质量分数分别为 2.5%、3%和 3.5%，构成材料梯度区间，以实现对承力部分和探测部分的有效连接；第五部分为探测部位，由 SiC质量分数为4%的高弹性模量陶瓷铝合金组成，可确保探测部分具有高弹性模量、高尺寸稳定性，使得飞行器制导精度高。

![](images/dffaba773aa8ec2ea1dbe1cc81b5d2f0ba0c2b57dbe3016e7af96efc29092150.jpg)  
(a) 三维图

![](images/1d8c550b5e0133a14cc468afe6afb16aa0611b7a12505afeace070c9268df51d.jpg)

![](images/d53cad91b9b36b87d0071225305606504f0c386c373d1f7dc4bf55f6f6717115.jpg)

(b) 几何尺寸  
![](images/fbd6c47fa1decd56a5a0bf1c359198522d158d7aeacbcce9af379f488edf5eb0.jpg)  
图2 梯度航天探测结构三维图及几何尺寸(mm)

表2 各梯度区间的SiC质量分数

<table><tr><td>高度区间/mm</td><td>对应的几何特征部分</td><td>对应的结构特征</td><td>材料</td></tr><tr><td>0~90</td><td>第一部分</td><td>承力部分</td><td>2% SiC</td></tr><tr><td>90~110</td><td>第二部分</td><td>过渡区间</td><td>2.5% SiC</td></tr><tr><td>110~130</td><td>第三部分</td><td>过渡区间</td><td>3% SiC</td></tr><tr><td>130~160</td><td>第四部分</td><td>过渡区间</td><td>3.5% SiC</td></tr><tr><td>160~352</td><td>第五部分</td><td>探测部分</td><td>4% SiC</td></tr></table>

## 1.4 双丝电弧增材制造沉积工艺

通过改变辅丝的送丝速度可以调控沉积金属中SiC 的含量。双丝电弧增材制造沉积金属中各元素的含量可由式(1)近似计算<sup>[18]</sup>

$$
M = \frac {m _ {1} d _ {1} ^ {2} \rho_ {1} v _ {1} + m _ {2} d _ {2} ^ {2} \rho_ {2} v _ {2}}{d _ {1} ^ {2} \rho_ {1} v _ {1} + d _ {2} ^ {2} \rho_ {2} v _ {2}}\tag{1}
$$

式中，M 为沉积金属中的各元素含量； $m _ { 1 }$ 和 $m _ { 2 }$ 分别为主丝、旁轴辅丝中该元素的含量； $d _ { 1 }$ 和 $d _ { 2 }$ 分别为主丝、旁轴辅丝直径， $d _ { 1 }$ 为 1.2 mm， $d _ { 2 }$ 为 1.6 mm；$\rho _ { 1 }$ 和 $\rho _ { 2 }$ 分别为主丝、旁轴辅丝的密度， $\rho _ { 1 }$ 约为 2.68$\mathrm { g } / \mathrm { c m } ^ { 3 }$ ， $\rho _ { 2 }$ 实测约为 $2 . 9 3 ~ \mathrm { g } / \mathrm { c m } ^ { 3 }$ ； $\nu _ { 1 }$ 和 $\nu _ { 2 }$ 分别为主丝、旁轴辅丝的送丝速度。确定沉积电流为 160 A，主丝送丝速度为 7 m/min，沉积速度为 0.5 m/min。采用表 1 中的 1#丝材，辅丝送丝速度分别为 0 和0.5 m/min 时，沉积金属中 SiC 名义质量分数为 0%和 1.2%。采用表1 中的2#丝材，辅丝送丝速度分别为 0.41 m/min、0.52 m/min、0.66 m/min、0.77 m/min和 0.9 m/min 时，沉积金属中 SiC 名义含量分别为2%、2.5%、3%、3.5%和 4%。图 3 为采用不同工艺参数，双丝电弧增材制造的直壁墙试件。

![](images/ffc367f896e93d44579a013d2e7bd9347f27e5ad5979cc6d123222192840d06a.jpg)  
图3 双丝电弧增材制造的直壁墙实物

采用ARL 4460直读光谱仪测试图3中不同直壁墙的化学成分，测得沉积金属化学成分如表 3所示。表 3 中测量得到的 Si 含量既包括沉积金属中的单质 Si，也同样包含 SiC 中的 Si 含量。利用C 的含量，可间接推算 SiC 的含量。分析可知，C的摩尔质量为 12，Si 的摩尔质量为 28，C 占 SiC的质量分数为 0.3。实测 C 的含量见表 4，据此反推 SiC 的质量分数分别为 1.191%、1.995%、2.494%和 3.986%，可见，SiC 的生成与名义含量十分接近。

表3 双丝沉积金属的实测元素质量分数

<table><tr><td></td><td>Mg</td><td>Si</td><td>Cu</td><td>Zn</td><td>Mn</td><td>Ti</td><td>C</td><td>Fe</td></tr><tr><td>I</td><td>0.044</td><td>4.654</td><td>0.220</td><td>0.047</td><td>0.045</td><td>0.160</td><td>0.002</td><td>0.627</td></tr><tr><td>II</td><td>0.042</td><td>5.485</td><td>0.216</td><td>0.046</td><td>0.041</td><td>0.152</td><td>0.357</td><td>0.551</td></tr><tr><td>III</td><td>0.042</td><td>6.049</td><td>0.215</td><td>0.046</td><td>0.046</td><td>0.155</td><td>0.598</td><td>0.562</td></tr><tr><td>IV</td><td>0.041</td><td>6.400</td><td>0.218</td><td>0.041</td><td>0.042</td><td>0.158</td><td>0.748</td><td>0.546</td></tr><tr><td>V</td><td>0.042</td><td>7.438</td><td>0.215</td><td>0.044</td><td>0.045</td><td>0.151</td><td>1.196</td><td>0.502</td></tr></table>

表4 不同SiC 质量分数粉芯丝材沉积金属弯曲弹性模量

<table><tr><td>编号</td><td>0%</td><td>1.2%</td><td>2%</td><td>2.5%</td><td>4%</td></tr><tr><td>1</td><td>67.3</td><td>71.7</td><td>73.5</td><td>75.3</td><td>82.2</td></tr><tr><td>2</td><td>67.8</td><td>70.6</td><td>72.6</td><td>74.2</td><td>83.4</td></tr><tr><td>3</td><td>67.1</td><td>71.9</td><td>72.1</td><td>75.3</td><td>82.9</td></tr><tr><td>平均</td><td>67.4</td><td>71.4</td><td>72.7</td><td>74.9</td><td>82.8</td></tr></table>

## 1.5 微观组织表征与性能测试

用电火花线切割机从杆件中部区域切割若干5 mm×5 mm×5 mm 的方块，进行镶嵌，用砂纸进行水下流动研磨，在研磨完毕后，采用自动抛光机对试样进行机械抛光。随后利用凯勒试剂进行腐蚀，在光学显微镜(AE2000MET)上观察横截面组织形貌。

依据标准 GB/T 228.1—2021《金属材料 拉伸试验 第 1 部分室温拉伸试验方法》在直壁墙上利用电火花线切割机切取标准拉伸试样，拉伸速度为1 mm/min。弹性模量是材料抵抗变形的能力，依据标准 GB/T 232—2010《金属材料 弯曲试验方法》切取标准弯曲试样，弯曲测试速度为 3mm/min。使用万能电子试验机(Zwick Z020)对力学性能进行测试。

## 2 丝材的工艺性及沉积金属组织性能

## 2.1 含 SiC陶瓷粉芯丝材的工艺性

图 4 为双丝电弧增材制造的不同 SiC 陶瓷铝合金粉芯丝材沉积直壁墙的表面形貌。可知，当沉积金属引入 SiC 后，沉积直壁墙的表面波纹度没有发生明显变化，在 SiC 质量分数为 0%和 1.2%时沉积直壁墙表面波纹度最大差值分别为 104.5 μm 和99.55 μm。在加入 SiC 后，沉积金属表面形貌较为光滑和平坦，这意味着多层熔池的流动行为较为稳定。KOLSGAARD 等<sup>[19]</sup>报道发现在 SiC 体积分数低于 20%时，Al-Si-Mg 合金的铸造流动性能不发生改变。综上所述，电弧增材制造过程中引入适量 SiC，不会恶化沉积金属表面成形，直壁墙表面成形质量较好。

![](images/b7afa7aaf6c61b60b2b03ef2c2d3e4f8d23c447ca6d84cc2a56ad0503f6cb159.jpg)

![](images/0a2c6cd7a04f42a268e9d9c0c66041408afcf38323c9a5012b3538186ead9756.jpg)  
(b) 超景深三维轮廓

(a) 表面形貌  
![](images/77c3c1bd0fc47158fc07e0e50c088e0eb64bc8dc76c3b429db3390cf91f71c18.jpg)  
(c) 表面形貌

![](images/c0ad65eedd267a36b11b6efb909c4d66a0538d6c2d5a57aa4f33af7c3ff194ee.jpg)  
(d) 超景深三维轮廓  
图4 不同SiC含量沉积金属形貌及超景深三维轮廓

图 5 为旁轴送丝速度为 0.5 m/min 沉积直壁墙SiC 质量分数为 1.2%时的高速摄像照片。可见，主丝为明显短路过渡模式，其过程总结为：接触起弧-熔滴长大-熔滴过渡-短路电弧熄灭-丝材回抽起弧循环进行，熔滴为短路过渡形式，过渡平稳，电弧燃烧稳定。旁轴丝材在电弧热作用下熔化，丝材末端形成一定尺寸的金属熔滴，金属熔滴在自身重力、电弧力和气体吹力的共同作用下与沉积金属熔池接触形成液桥(t+0.6 s 时刻)，随着机器人带动旁轴丝材向右运动，在自身重力的作用下旁轴辅丝上熔滴过渡进入熔池中，旁轴丝材末端的熔滴消失，说明通过旁轴送丝的方式可以在沉积金属中有效引入SiC 颗粒。

![](images/a624f5e94d679716b83efa4b85ebe5eb0d9c7b48a7cb1c700e5c9114868cfc87.jpg)  
图5 粉芯丝材熔滴过渡和主丝电弧照片

## 2.2 沉积金属微观组织与力学性能

图 6a～6c 为 SiC 质量分数为 0%、1.2%和 2%时电弧定向能量沉积的直壁墙，沿沉积方向铝合金的金相组织照片。沉积金属微观组织为典型的柱状晶-等轴晶-柱状晶交替分布形貌，层间区域观察到等轴晶粒，层内区域为柱状晶。ORTEGA等<sup>[20]</sup>在电弧定向能量沉积 4043 铝合金的沉积金属中也观察到柱状晶和等轴晶交替的特点，指出这归结于反复热循环及凝固速率的差异。在 SiC 质量分数 0%的沉积金属试样中，由于 Si 在 Al 中的溶解度只有 0.05at.%，在电弧定向能量沉积过程中，熔池金属冷却凝固时，Si 将以共晶硅的形式析出，沉积金属中存在 α-Al 和 Al-Si 共晶相。此外，可以从图中观察到SiC 主要分布在层内柱状晶区域，层内区域微观组

![](images/7e7f8049cd0e42c8919946f2699312e581abb24fe6ad03f59ab39f50ee732a42.jpg)  
(a) 0% SiC

![](images/fd6ca7358099085e4c48cace29fa512baaf12283ae58635e3ebf2c44e89e2433.jpg)  
(b) 1.2% SiC

![](images/2e101f08abb6f2234ebfc09c022ab1fdc91f5b902054135ee1fa3c2b4e3a62ca.jpg)  
(c) 2% SiC

![](images/c2b34c831686f1bd0147153e0613f653f81082444321b55ca9e2ef281ec51ee5.jpg)  
(d) 2.5% SiC

![](images/fce7afd3d206a95f1ba127338167ca7f3e1c2d973b95824738479d48f0a23721.jpg)  
(e) 4% SiC

![](images/5afcf7d6b8ecf9610f7bd57e82a479a2c0cc68fc08880ba74080c248d68c62da.jpg)  
(f) 图e中方框区域放大图  
图6 不同SiC质量分数沉积金属金相照片

织未发生明显变化，SiC均匀分布于沉积金属中。

图6d～6f为采用双丝电弧增材制造的SiC质量分数分别为 2.5%和 4%铝合金堆积金属微观组织照片。在 SiC 含量达到较高比例时，沉积金属微观组织发生显著变化，沉积金属中出现大量针状物质，分布在SiC陶瓷第二相的周围。经EDS点扫描检测，该针状物质中含有较多的 Al、Si元素，并含少量的

C 元素，结合 Al-C-Si 三元合金相图，推测该处物质可能为三元碳化物针状 $\mathrm { { A l } _ { 4 } \mathrm { { S i C } _ { 4 } } }$ ，由 SiC 与液态 Al发生反应 $4 \mathrm { A l } + 4 \mathrm { S i C } {  } \mathrm { A l } _ { 4 } \mathrm { S i C } _ { 4 } { + } 3 \mathrm { S i }$ 生成，具有明显的择优生长取向。该针状 $\mathrm { A l } _ { 4 } \mathrm { S i C } _ { 4 } \vec { \jmath } ^ { \mathrm { E } }$ 重割裂基体，且尖端易造成应力集中，极有可能对强度性能产生不利 影 响 。 XUE 等 <sup>[21]</sup> 在 激 光 选 区 熔 化 沉 积SiCp/AlSi10Mg合金过程中同样观察到针状 $\mathrm { { A l } _ { 4 } \mathrm { { C S i } _ { 4 } } }$ 的出现，将其归结于过高的 SiC含量，液态铝与 SiC直接接触，凝固过程偏离平衡凝固，硅原子向界面前沿富集。分析认为，在旁轴辅丝含过多的高熔点SiC 陶瓷颗粒时，增大了 $\mathrm { { A l } _ { 4 } \mathrm { { S i C } _ { 4 } } }$ 相在 SiC 周围形核的趋势，加剧了 Al与 SiC 正向反应生成 $\mathrm { { A l } _ { 4 } \mathrm { { S i C } _ { 4 } } }$

图 7 为 SiC 质量分数分别为 0%、1.2%、2%、2.5%和 4%铝合金沉积金属横向(H：垂直于沉积方向)和纵向(V：平行于沉积方向)的抗拉强度 $\sigma _ { \mathrm { b } }$ 和伸长率 δ。SiC 质量分数 0%沉积金属水平方向和垂直方向的 $\sigma _ { \mathrm { b } }$ 和 δ 分别为 129 MPa、123 MPa、16.6%和14.2%。加入少量 SiC 后，沉积金属的力学性能有所提高，在 SiC质量分数为2%时，沉积水平方向和垂直方向的 $\sigma _ { \mathrm { { b } } }$ 和 δ 分别为 156 MPa、149 MPa、18.4%和 15.8%，横向和纵向 $\sigma _ { \mathrm { b } }$ 分别提高 20.1%和 21.1%，而伸长率分别提高 10.8%和 11.3%。可以看出，强度性能提升幅度较大，而伸长率提升幅度较小。沉积金属性能的提高可归结于 SiC 的载荷传递强化<sup>[22]</sup>。此外，均匀分布的 SiC与铝基体相比具有高的弹性模量(SiC：480 GPa, Al：70 GPa)，相比铝合金，可以承受较大的应变，所以导致沉积金属强度的提高。进一步分析发现，沉积金属横向方向的抗拉强度明显高于垂直方向的抗拉强度，这是由于纵向方向的柱状晶导致。

![](images/b493a87f90e72b10da10c02f559c8c8ef165df8a6a98f932128b1ee3b254d357.jpg)  
(a) 典型工程拉伸应力-应变曲线

![](images/50290748963e48819cf9c238a8ccfcbccc6b711525ad14684b1e72e30718db11.jpg)  
(b) 平均抗拉强度和伸长率  
图7 粉芯丝材沉积金属力学性能

在 SiC 质量分数进一步提高到 2.5%、4%，沉积金属的抗拉强度开始降低，在 SiC质量分数为4%时，横向和纵向抗拉强度最低。分析认为，在 SiC含量过高时，沉积金属的抗拉强度明显下降，主要归结于微观组织中出现的大量三元碳化物针状$\mathrm { { A l } _ { 4 } S i C _ { 4 } }$ ，严重的割裂了铝基体，同时在尖端的应力集中均会恶化沉积金属的力学性能，如图7 所示。

表 4 为不同 SiC 含量粉芯丝材沉积金属弯曲弹性模量结果。由表4可见，SiC质量分数为0%、1.2%、2%、2.5%和 4%时的弹性模量分别为 67.4 GPa、71.4GPa、72.7 GPa、74.9 GPa 和 82.8 GPa。可知，随着SiC 含量增加，沉积金属的弹性模量随之提高，相比于 SiC 质量分数为0%沉积金属，SiC 质量分数为4%时，弹性模量提高了22.8%。根据金属基复合材料的混合原理，复合材料的弹性模量取决于各组元的弹性性质，可由式(2)、(3)计算<sup>[23-24]</sup>

$$
E = \frac {E _ {m} (1 + 2 s q V _ {P})}{1 - q V _ {P}}\tag{2}
$$

$$
q = \frac {E _ {P} - E _ {m}}{E _ {P} + 2 s E _ {m}}\tag{3}
$$

式中， $E .$ 、 $E _ { \mathrm { p } }$ 、 $E _ { \mathrm { m } }$ 分别为金属基复合材料、陶瓷颗粒和基体的弹性模量； $s$ 和 $V _ { \mathfrak { p } }$ 分别为陶瓷颗粒的长径比和体积分数。由式(2)、(3)可知，金属基复合材料的弹性模量与陶瓷颗粒含量正相关。SiC 与 Al 相比，弹性模量极大，约为 480 GPa。SiC 的加入使得沉积金属中Al 的相对含量降低，从而使得沉积金属的整体弹性模量升高。

## 3 铝合金梯度航天探测结构制造

## 3.1 分区成形策略

基于梯度航天探测结构的结构特征分析，将梯度航天探测结构分为 4 个部分(PA1、PA2、PA3、PA4)，各部分的成形顺序如下：先成形基座 PA1，PA1 作为后续其他部分的基础；PA2 中圆环结构相对 PA1 为悬空结构，为避免直接沉积时熔池流淌，可通过变位机翻转操作，保证沉积面为平面，确保熔池不流淌。具体如下：通过执行翻转变位机操作，将变位机翻转 $9 0 ^ { \circ }$ °，在 PA1 上成形 PA2 的环形基座(PA2 的环形基座与 PA1呈内切关系)，如图8c中放大区域黄色部分，打印完成后再次翻转变位机到水平状态，以 PA2 的基座为基础，完成 PA2 主体的成形，如图8d所示；之后，再次将变位机翻转 $9 0 ^ { \circ }$ 在 PA2 上成形 PA3 的环形基座(PA3 的环形基座与PA2 呈内切关系)，如图 8e 中放大区域黄色部分，打印完成后翻转变位机到水平状态，以 PA3的环形基座为基础，完成 PA3主体的成形；之后，将变位机翻转 $9 0 ^ { \circ }$ 到垂直状态，打印带支撑肋和圆环的探测部分；最后，翻转变位机到水平状态，完成 PA4的成形，如图 8h～8i 所示。

![](images/e8243dd278dad24a6955329543bc907002a7ac69bc0ae0e0b591e46688cf60a7.jpg)

![](images/503fac5465fa928e794cc2484fa571d21f8527abb3e0e5aac2f212c81f6735d2.jpg)  
(a) 三维图

![](images/ba55b44ed6e56934ab04b560de0465351bf20b6552d2b73d69eafa30ccb21e8d.jpg)  
(b) PA1成形  
(c) 成形PA2基座

![](images/089507259b6481d3a1efeae9effaed951ed2f0ad48db306e540cd944f045c846.jpg)

![](images/2abc20965c4e2a850926aafb5606025522e3a953009d3d95994c5a55ae43f263.jpg)

![](images/507875fbaf8badb5461f30ff3295a234832ae20479b40d66004024359e365fa5.jpg)  
(e) 成形PA3基座  
(f) 成形PA3主体

(d) 成形PA2主体  
![](images/67a79e33e1554d9f08faf0b3ad8dc176cf371321fd5a3ed71bc3160622828b86.jpg)  
(g) PA3成形

![](images/0432c732f84d7b626891e5891c7e1ca6e15cdec95c796a6397c965a223dba76f.jpg)  
(h) PA4成形

![](images/95952f3489dec9c83438cd4e42433ef3f01178bcc1b9ca54f10ef08862670bd0.jpg)  
(i) PA4成形  
图8 梯度航天探测结构分区成形示意图

探测部分的支撑肋和圆环分区打印策略如下：在图 $8 \mathrm { g }$ 变位机处于翻转 $9 0 ^ { \circ }$ 状态时，基于平面沉积熔池不易流淌的特点，以 PA3 的 $Y _ { \mathrm { m i n } }$ 处切平面为打印平面，完成第1 条支撑肋的打印，如图 9a 所示；打印完成后，变位机顺时针旋转 $1 2 0 ^ { \circ }$ °，使得待打印的第 2 条支撑肋的打印平面为水平面，即： $Y _ { \mathrm { m i n } }$ 处切平面；打印完成后，变位机再次旋转 $1 2 0 ^ { \circ }$ °，完成第 3条支撑肋的打印，如图 9c 所示，至此，完成三条支撑肋的制造。探测部分的圆环可划分为 18 个梯形小块，各梯形小块所对应的圆心角为 $2 0 ^ { \circ }$ 。以第三条支撑板的顶部水平面为沉积平面，完成一个梯形小块的打印，如图9d～9e所示；打印完成后，变位机顺时针旋转 $8 0 ^ { \circ }$ °，使得第一个梯形小块的侧表面处于水平面，以此为沉积平面，完成第二个梯形小块的打印，如图 9f～9g 所示；打印完成后，变位机逆时针旋转 $1 0 ^ { \circ }$ ，使得第二个梯形小块的侧表面处于水平面，以此为沉积平面，完成第三个梯形小块的打印，如图 9h 所示。按照这种分区打印、变位机旋转交替进行的方法，直至完成整个圆环的制造，如图 9i 所示。变位机需旋转 17 次，首次旋转角度为 $8 0 ^ { \circ }$ °，从第 2次至第16 次均为 10°。

## 3.2 旁轴送丝电弧增材制造构件成型精度控制

梯度航天探测结构中存在大量圆环结构，双丝电弧增材制造圆环结构时，旁轴辅丝可能位于熔池前侧、熔池左侧面、熔池后侧与熔池右侧面。由于熔池不同区域温度的不同，势必对辅丝的熔融产生影响，影响成形精度<sup>[25]</sup>。因此，提出主丝-辅丝协同控制方法，图 10 为双丝协同电弧增材制造示意图。机器人带动弧焊枪沿顺时针方向运动，旁轴辅丝送丝点始终位于熔池前端，保证熔融丝材热源稳定性。

![](images/c3a271b18947d6f291b85b856e8eb66ad553fc9791476400c6c89a6874209b34.jpg)

![](images/ac1a3cdf2c7899129edbccbc60d32c5d888236468c155ed063963553a0100f3a.jpg)  
(a) 第一条支撑肋

![](images/8c0da8942c841f23a367f49fb51c66df3215c883ecdb16340fa2253c09eb3a75.jpg)  
(b) 第二条支撑肋  
(c) 第三条支撑肋

![](images/97f34ceb43ee6dd3d420e8027e4f116d2c90b43444b156a19b848c6b6b02008c.jpg)

![](images/34d6585e755b0a0753827f1b557b7159a5abfc1b0176056eeb3faf25e10760d9.jpg)  
(d) 沉积平面

![](images/0ee3fe19009a3a9b185f3c566e9c52909cec6ef8d9ccd299491a6441fb8ef35d.jpg)

![](images/c92b10cad0ac53174956fe4cac0393ca116041babc12bf864455620703b3f6f9.jpg)  
(g)第二梯形小块

(e) 第一梯形小块  
(f) 沉积平面  
![](images/d2d79691e14519a97826b0b8e7048dc16e39024e04aad18bcbeb14c905b9c9e4.jpg)  
(h) 沉积平面

![](images/8f2c687179934021c769c0b5dc034fb51a52931132a58f75d138aed94a4cba05.jpg)  
(i) 最终成形

图9 带支撑肋和圆环的探测部分分区成形示意图  
![](images/86571ecb7a5779ab1b55ce6906096d3797b490f42803c89c3c7602cfde340e30.jpg)  
图10 辅丝实时旋转示意图

双丝电弧增材制造的关键是旁轴辅丝的旋转速度。成形半径为 $r _ { 1 }$ 的环形结构时，焊枪运动速度为v<sub>1</sub>，沿顺时针方向运动。旁轴辅丝末端旋转运动形成圆的直径为 $r _ { 2 } .$ 。由于焊枪运动路径与旁轴辅丝末端路径为同心圆，根据同心圆角速度相等法则，辅丝的旋转角速度可由式(4)计算。双丝电弧增材制造环形结构时，具体实现步骤如下：① 将圆环结构

STL 模型导入切片软件中，获得机器人运动路径点$P _ { \mathrm { n l } }$ $P _ { \mathrm { n } 2 }$ 、<sup>…</sup> 、 $P _ { \mathrm { n n } } ;$ ② 遵循 KUKA 机器人语言编写法则，依据式(5)编写机器人可识别的代码；③ 将机器人代码导入机器人控制柜，执行增材指令。式(5)中的 OUT190 为旁轴辅丝的旋转指令信号，其通过 I/0 信号实现机器人与旋转装置的协同。

$$
w = \frac {v _ {1}}{r _ {1}}\tag{4}
$$

$$
\left\{ \begin{array}{c} P T P P _ {n 1}; v _ {1} \\ A R C O N () \\ J O B 1 \\ O U T 1 9 0 ^ {\prime} X U A N Z H U A N ^ {\prime} S t a t e = T R U E C O N T; w \\ \dots \dots \\ O U T 1 9 0 ^ {\prime} X U A N Z H U A N ^ {\prime} S t a t e = F A L S E C O N T; w \\ A R C O F F () \end{array} \right\}\tag{5}
$$

## 3.3 梯度航天探测结构电弧增材制造

采用前述分区成形策略及精度控制方法，首先沉积 PA1 基座，辅丝送丝速度 0.41 m/min。采用外轮廓切片方法获得轮廓路径点，成形内外轮廓；再采用Z字形偏置填充与扫描填充混合方法进行内部填充。图11a 为电弧定向能量沉积的基座 PA1 内外轮廓照片。图 11b 为电弧定向能量沉积的填充区域照片。沉积完成后获得 PA1 部分沉积金属如图 11c所示。此时，沉积高度为 28 mm。

![](images/f859721baae2fced49f0857257676251de1be7380c0c39e9fb736bb11f089f9e.jpg)  
(a) 内外轮廓

![](images/88670e6f10a480f09e70b823da7287f2f591e2babb8c4821018fcdb54434bb36.jpg)  
(b) 内部填充  
图 11 PA1 成形过程

![](images/61500a9d93ea5519b804b790c883df81b8a10c375e858cba1d550ba672ad7e7b.jpg)  
(c)底部支撑肋成型

在基座 PA1 成形后，翻转变位机 $9 0 ^ { \circ }$ 到垂直状态，成形 PA2 的基座。随后，变位机翻转 $9 0 ^ { \circ }$ °到水平状态， $\nu _ { 1 }$ 为 0.41 m/min，沉积至总高度为 90 mm。$\nu _ { 2 }$ 为 0.52 m/min，沉积至总高度为 110 mm； $\nu _ { 2 }$ 为0.66 m/min ， 沉 积 至 总 高 度 为 130 mm ； $\nu _ { 2 }$ 为0.77 m/min，沉积至总高度为 160 mm，至此完成过渡区间成形； $\nu _ { 2 }$ 为 0.9 m/min，沉积至高度 173 mm，完成 PA2 成形，如图12a 所示。此时，沉积高度为173 mm。

变位机翻转 $9 0 ^ { \circ }$ °至垂直状态， $\nu _ { 2 }$ 为 0.9 m/min，在 PA2 上沉积得到 PA3的基座，如图 12b 所示，沉积完成后翻转变位机到水平状态，以 PA3 的基座为基础， $\nu _ { 2 }$ 为 0.9 m/min，完成 PA3 主体成形，如图 12c 所示；之后，将变位机翻转 90°至垂直状态，依次沉积内部三条支撑肋，如图 12d、12e 所示；最后，沉积得到 PA3 支撑肋与圆环，如图 12f所示。

![](images/a9ce79db7d105e92a263f91d150895ac7e33d18151f34379381b6e275ce34934.jpg)

![](images/af47f9850017b3a6f2fdfd1e95b94eadccf7a46ec4edaf6aa3d0b0c0bdafa923.jpg)  
(a) PA2

![](images/0558f00ee961eaa064c6846923e55bdaf395dcfa8497703ea10d4ff95c4e1fff.jpg)  
(c) PA3环形主体

(b) PA3基座  
![](images/6325a0df253b2da2393cfe6fde50c1c9a08c91437770ca5d4a85a086075b492f.jpg)

![](images/f30890221a35e9689d150d4565c520bce847d6534772201591009fe781f07e12.jpg)  
(d) 第一条支撑肋  
(e) 三条支撑肋

![](images/f17f994e4c6a7217a0b1b662fa3dbc6393cfd7bc446c052a552ab72f7de128b2.jpg)  
(f) PA3环形结构  
图 12 PA2-PA3 成形过程

最后，翻转变位机到水平状态，成形 PA4。最终制备得到梯度航天探测结构件，如图 13 所示。

![](images/a2fa3845f9e515973433e9650777e6e28eaab9db6204acad2cc8735cbc901cd3.jpg)

![](images/b2d736e0278bf744d6b9e36ae8fc53df26426fae7f08783847df8d890a138bb0.jpg)  
图13 电弧增材制造的梯度航天探测结构实物

使用 PowerScan 三维扫描仪对结构实物进行面扫描，将得到的点云文件导入 Geomagic qualify 软件，依次进行降噪、封装和平滑化；采用软件自带的最小二乘法功能拟合得到实物 wrp 模型文件。将设计的目标航天探测结构 Step 模型导入到Geomagic qualify 软件中与实际成形构件进行 3D 比较。用 3D 比较分析梯度航天探测结构尺寸误差，比较结果如图 14a 所示，图 14b 为尺寸偏差分布频率图。可以看出实物与模型的尺寸偏差 84.35%分布在±2.15 mm 范围内，5.39%分布在-3～-2.15 mm 范围内，5.2%分布在 2.15～3 mm 范围内，2.49%分布在 3～-5 mm 范围内，2.31%分布在-5～-3 mm 范围内，超过±5 mm范围的尺寸分布频率为 0.26%，结构件的平均尺寸偏差为±1.16 mm，双丝电弧增材制造梯度航天探测结构具有较高的成形精度。

![](images/9e4ea545f94966c9563ae345d7a102e7daddcb3245d43dc78903786c097bf280.jpg)  
(a)实物尺寸偏差分布

![](images/87fc5e2a8b834a5da35f71bc29ac1ef1646ff8e8755b073da4ebac309ad0d52e.jpg)  
(b)尺寸偏差分布频率  
图14 三维测量

## 4 构件性能评价

对双丝电弧增材制造出的航天光学梯度探测结构进行 5g加速度台架试验。利用夹具将探测结构固定在振动测试台上，将加速度传感器预先贴在相应位置，根据标准 GJB150.5A—2009《军用装备实验室环境试验方法 第16部分：振动试验》，采用程序IV-随机振动试验方法。图 15a～15c分别为沿着X、Y以及 Z方向振动测试现场图，图 15d 为沿着 Z方向振动时，传感器采集到的加速度扫频信号曲线。实验结果表明，X、Y与 Z方向随机振动 10 min 后未在构件表面发现开裂与明显变形，表明制备的航天光学梯度探测结构具有较高的抗变形能力，可确保尺寸稳定性。

![](images/6dacb4f9b06c8831d5248acfc16caa0a99c8164c065bcbed28a65554dc9a6b7a.jpg)  
(a)X方向振动

![](images/c61852f9abdd58ce472b3369e6f9f8412ab9dec5e7de9a7b3b82bf5ee3be03d6.jpg)  
(b) Y方向振动

![](images/205f3ed01516a7653082bd79b6c60133ce23dbcabb11d793ba16cd1127b399cc.jpg)  
(c) Z方向

![](images/b07e583798e2ac94ae6a7314464d3251676fa5cdc1e288ab7979582a7159f187.jpg)  
(d) 扫频信号曲线  
图15 振动测试过程

## 5 结论

(1) 本文开发了一种用于电弧增材制造的 Al-Si-SiC铝合金粉芯丝材，通过控制辅丝的送丝速度，可获得不同 SiC 含量的沉积金属。含 SiC 铝合金粉芯丝材作为双丝电弧增材制造过程中的辅丝，熔滴过渡平稳，无明显飞溅，沉积金属中存在 α-Al 和Al-Si 共晶相，SiC 主要分布在层内柱状晶区域。

(2) 在 SiC 质量分数为 2%时，Al-Si-SiC 粉芯丝材沉积金属横向和纵向方向的抗拉强度和伸长率分别为 156 MPa、149 MPa、18.4%和 15.8%。随着 SiC质量分数超过 2%，沉积金属的抗拉强度逐渐降低，归结于针状 $\mathrm { { A l } _ { 4 } \mathrm { { S i C } _ { 4 } } }$ 的出现，严重割裂基体，而弹性模量与 SiC 的含量正相关，在 SiC 质量分数为 4%时，沉积金属弹性模量最大，为82.8 GPa，归结于高弹性模量的 SiC取代了低弹性模量 Al 的含量。

(3) 基于分区成形策略与旁轴辅丝送丝点唯一的双丝电弧增材制造策略，制备出了 SiC 陶瓷从2%～4%材料梯度变化的铝合金梯度航天探测结构，结构件的平均尺寸偏差为±1.16 mm，具有较高的成形精度。

## 参 考 文 献

[1] LI Shuangshuang ， YUE Xin ， LI Qingyuan ， et al.Development and applications of aluminum alloys foraerospace industry[J]. Journal of Materials Research andTechnology，2023，27：944-983.

[2] 丁延卫，尤政，卢锷，等. 航天光学遥感器光机结构尺寸稳定性变化对成像质量的影响[J]. 光学与光电技术，2004，2(3)：1-4.DING Yanwei，YOU Zheng，LU E，et al. Influence ofdimensional stability change of opto-mechanical structureof aerospace optical remote sensor on imaging quality[J].Optics & Optoelectronic Technology，2004，2(3)：1-4.

[3] 马晓平，赵良玉. 红外导引头关键技术国内外研究现状综述[J]. 航空兵器，2018，25(3)：3-10.MA Xiaoping，ZHAO Liangyu. An overview of infraredseeker key technologies at home and abroad[J]. AeroWeaponry，2018，25(3)：3-10.

[4] 马宗义，肖伯律，张峻凡，等. 航天装备牵引下的铝基复合材料研究进展与展望[J]. 金属学报，2023，59(4)：457-466.MA Zongyi，XIAO Bolü，ZHANG Junfan，et al. Overviewof research and development for aluminum matrixcomposites driven by aerospace equipment demand[J].Acta Metallurgica Sinica，2023，59(4)：457-466.

[5] JAFARI D，VANEKER T H J，GIBSON I. Wire and arc additive manufacturing：Opportunities and challenges to control the quality and accuracy of manufactured parts[J]. Materials & Design，2021，202：109471.

[6] HAMRANI A，BOUARAB F Z，AGARWAL A，et al. Advancements and applications of multiple wire processes in additive manufacturing：A comprehensive systematic review[J]. Virtual and Physical Prototyping，2023，18(1)： e2273303.

[7] 齐膑，余圣甫，王杰，等. 多向钢节点电弧增材制造药 芯丝材开发及应用[J]. 现代制造工程，2021(8)：26-32， 39. QI Bin，YU Shengfu，WANG Jie，et al. Development and application of multi-directional steel node arc and wire additive manufacturing flux cored wire[J]. Modern Manufacturing Engineering，2021(8)：26-32，39.

[8] 代轶励，余圣甫，史玉升，等. 电弧熔丝增材制造 460 MPa 级建筑钢十向节点用药芯丝材的开发及应用[J]. 机械工程材料，2019，43(10)：24-29，52. DAI Yili，YU Shengfu，SHI Yusheng，et al. Development and application of flux cored wire for wire-arc additive manufacturing of 460 MPa grade building ten-directional steel point[J]. Materials for Mechanical Engineering， 2019，43(10)：24-29，52.

[9] TREUTLER K，LORENZ S，HAMJE J，et al. Wire and arc additive manufacturing of a CoCrFeMoNiV complex concentrated alloy using metal-cored wire：Process， properties，and wear resistance[J]. Applied Sciences， 2022，12(13)：6308.

[10] 闫欢. 多丝熔化极电弧增材制造高强铝合金工艺及性 能研究[D]. 石家庄：河北科技大学，2023. YAN Huan. Research on the process and properties of high-strength aluminum alloy fabricated by multi-wire melting electrode arc additive manufacturing [D]. Shijiazhuang ： Hebei University of Science and Technology，2023.

[11] 罗晓宇，冯曰海，鄂炫宇，等. 双丝钨极氩弧增材制造高镁组分 Al-Mg 合金的组织与性能[J]. 中国有色金属学报，2022，32(4)：951-961.

LUO Xiaoyu ， FENG Yuehai ， E Xuanyu ， et al.Microstructure and mechanical properties of high Mgcontent Al-Mg alloys by double wires gas tungsten arcadditive manufacturing process[J]. The Chinese Journal ofNonferrous Metals，2022，32(4)：951-961.

[12] SHEN Chen，PAN Zengxi，CUIURI D，et al. Fabrication of Fe-FeAl functionally graded material using the wire-arc additive manufacturing process[J]. Metallurgical and Materials Transactions B，2016，47(1)：763-772.

[13] DING Donghong，PAN Zengxi，CUIURI D，et al. Automatic multi-direction slicing algorithms for wire based additive manufacturing[J]. Robotics and Computer-Integrated Manufacturing，2016，37：139-150.

[14] HE Tianying，YU Shengfu，HUANG Anguo，et al. Path planning and forming of wire multi-arc additive collaborative manufacture for marine propeller bracket[J]. Journal of Manufacturing Processes，2021，68：1191-1201.

[15] 何天英. 高性能金属构件多电弧协同增材制造关键技术研究[D]. 武汉：华中科技大学，2022.HE Tianying. Research on key technologies of multi-arccollaborative additive manufacturing for high-performance metal components[D]. Wuhan：HuazhongUniversity of Science and Technology，2022.

[16] FAROUKI R T，KOENIG T，TARABANIS K A，et al. Path planning with offset curves for layered fabrication processes[J]. Journal of Manufacturing Systems，1995， 14(5)：355-368.

[17] 邱丰，佟昊天，沈平，等. 综述：SiC/Al 界面反应与界面结构演变规律及机制[J]. 金属学报，2019，55(1)：87-100.QIU Feng，TONG Haotian，SHEN Ping，et al. Overview：SiC/Al interface reaction and interface structure evolutionmechanism[J]. Acta Metallurgica Sinica，2019，55(1)：87-100.

[18] QI Zewu ， CONG Baoqiang ， QI Bojin ， et al.Microstructure and mechanical properties of double-wire + arc additively manufactured Al-Cu-Mg alloys[J].Journal of Materials Processing Technology，2018，255：347-353.

[19] KOLSGAARD A ， BRUSETHAUG S. Fluidity ofaluminium alloy AlSi<sub>7</sub>Mg-SiC particulate compositemelts[J]. Materials Science and Technology，1994，10(6)：545-551.

[20] ORTEGA A G，GALVAN L C，SALEM M，et al. Characterisation of 4043 aluminium alloy deposits obtained by wire and arc additive manufacturing using a

cold metal transfer process[J]. Science and Technology of Welding and Joining，2019，24(6)：538-547.

[21] XUE Gang，KE Linda，ZHU Haihong，et al. Influence of processing parameters on selective laser melted SiCp/AlSi10Mg composites：Densification，microstructure and mechanical properties[J]. Materials Science and Engineering：A，2019，764：138155.

[22] JIANG Wenming，ZHU Junwen，LI Guangyu，et al. Enhanced mechanical properties of 6082 aluminum alloy via SiC addition combined with squeeze casting[J]. Journal of Materials Science & Technology，2021，88： 119-131.

[23] GANESH V V，CHAWLA N. Effect of particle orientation anisotropy on the tensile behavior of metal matrix composites ： Experiments and microstructure-based simulation[J]. Materials Science and Engineering：A，

2005，391(1-2)：342-353.

[24] LIMA W M，VELASCO F J，ABENOJAR J，et al. Numerical approach for estimating the elastic modulus in MMCs as a function of sintering temperature[J]. Journal of Materials Processing Technology，2003，143-144： 698-702.

[25] WANG Xiaolong，WANG Aimin，LI Yuebo. Study on the deposition accuracy of omni-directional GTAW-based additive manufacturing[J]. Journal of Materials Processing Technology，2020，282：116649.