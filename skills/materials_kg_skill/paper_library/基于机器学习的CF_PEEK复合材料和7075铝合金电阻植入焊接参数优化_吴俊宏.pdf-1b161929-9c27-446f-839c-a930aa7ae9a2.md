引文格式： 吴俊宏, 刘维, 余敬升, 等. 基于机器学习的 CF/PEEK复合材料和 7075铝合金电阻植入焊接参数优化[J]. 焊接学 报, 2026, 47(2): 37 − 44. WU Junhong, LIU Wei, YU Jingsheng, et al. Parameter optimization of CF/PEEK composites and 707 aluminum alloy by resistance implant welding based on machine learning[J]. Transactions of the China Welding Institution, 2026 47(2): 37 − 44.

# 基于机器学习的CF/PEEK复合材料和7075铝合金电阻植入焊接参数优化

吴俊宏，刘维，余敬升，徐任信，金伟(武汉理工大学, 材料科学与工程学院, 武汉, 430070)

摘要： 文中以碳纤维/聚醚醚酮 (CF/PEEK) 复合材料和 7075铝合金为研究对象，进行电阻植入焊接工艺参数研究. 首先采用正交试验设计进行了电阻植入焊接，确定了影响焊接接头单搭接拉伸剪切强度的 4个主要工艺参数：焊接电流、焊接时间、焊接压力和夹持距离；然后采用 BP 神经网络和遗传算法相结合，优化焊接工艺参数组合.结果表明，BP 神经网络模型能够描述焊接接头单搭接拉伸剪切强度与焊接工艺参数之间复杂映射关系，预测平均相对误差为 3.62%. 焊接电流 15.05 A、焊接时间 155 s、焊接压力 0.99 MPa、夹持距离 2.34 mm为最优电阻植入焊接工艺参数，最大焊接接头单搭接拉伸剪切强度为19.26 MPa，较优化前提高了 31.2%.

创新点：(1)提出采用 BP 神经网络模型预测电阻植入焊接接头单搭接拉伸剪切强度，预测平均相对误差为3.62%.

(2)采用遗传算法确定了 CF/PEEK复合材料和 7075铝合金电阻植入焊接的最优工艺参数，最大焊接接头单搭接拉伸剪切强度较优化前提高了31.2%.

关键词：电阻植入焊接；热塑性复合材料；铝合金；神经网络；遗传算法

中图分类号：TG 453<sub>.</sub>9; TG 457<sub>.</sub>14

文献标识码：A

doi：10<sub>.</sub>12073/j<sub>.</sub>hjxb<sub>.</sub>20241206001

# Parameter optimization of CF/PEEK composites and 7075 aluminum alloy by resistance implant welding based on machine learning

WU Junhong, LIU Wei, YU Jingsheng, XU Renxin, JIN Wei

(School of Materials and Engineering, Wuhan University of Technology, Wuhan, 430070, China)

Abstract: In this paper, the carbon fiber/polyetheretherketone (CF/PEEK) composites and 7075 aluminum alloy were taken as research objects, and the resistance implant welding process parameters were investigated. Firstly, the resistance implant welding was carried out by using an orthogonal design of experiments. The welding current, welding time, welding pressure, and clamping distance were identified as four main process parameters affecting the single lap shear strength of welded joints. Then, a BP neural network and genetic algorithm were employed to optimize the welding process parameter combinations. The results indicate that the BP neural network can describe the complex mapping relationship between the single lap shear strength of welded joints and welding process parameters, and the predicted mean relative error is 3.62%. The welding current of 15.05 A, welding time of 155 s, welding pressure of 0.99 MPa, and clamping distance of 2.34 mm are the optimal resistance implant welding parameters, and the maximum single lap shear strength of the welded joint is 19.26 MPa, which is 31.2% higher than that before optimization.

Highlights: (1) The BP neural network model was proposed to predict the single lap shear strength of joints by resistance implant

welding, with the predicted mean relative error at 3 62%

(2) The optimal process parameters of resistance implant welding of CF/PEEK composites and 7075 aluminum alloy were determined by a genetic algorithm, and the maximum single lap shear strength of the welded joint was 31 2% higher than that before optimization<sub>.</sub>

Key words: resistance implant welding; thermoplastic composite; aluminum alloy; neural network; genetic algorithm

## 0    序言

碳纤维增强热塑性树脂基复合材料 (CFRTP)具有密度低、韧性好、耐冲击等优点，是先进飞机轻量化制造的重要材料<sup>[1–4]</sup>. CFRTP 与铝合金的连接质量对飞机的疲劳寿命、安全性和可靠性具有重要影响，但 CFRTP 和铝合金的物理和化学性能存在着较大差异，导致焊接接头出现许多焊接缺陷，严重影响焊接接头性能. 电阻植入焊接是在薄板上实现 CFRTP 与铝合金的高质量连接的高效率方法，通过调节工艺参数，可以控制热输入，减少焊接缺陷的产生，提高电阻植入焊接接头单搭接拉伸剪切强度，获得具有更高焊接质量的焊接接头<sup>[5–7]</sup>.

目前应用于电阻植入焊接工艺参数优化方法主要有数值模拟法、田口试验法和响应面分析法等. TALBOT 等人<sup>[8]</sup> 开发了二维和三维模型模拟热塑性复合材料的电阻焊接，研究了夹持距离和输入功率水平对焊接界面热均匀性的影响；AGEORGES等人<sup>[9]</sup> 以碳纤维/聚酰亚胺和玻璃纤维/聚酰亚胺复合材料层合板的电阻焊接为对象，研究了焊接时间和焊接压力对焊接接头拉伸剪切强度的影响；路鹏程等人<sup>[10]</sup> 优化了碳纤维/聚苯硫醚热塑性复合材料电阻焊接工艺，通过试验研究了焊接电流、焊接压力和焊接时间对焊接接头拉伸剪切强度的贡献；YANG等人<sup>[11]</sup> 对 6063 铝合金和碳纤维/环氧树脂层合板的电阻焊接进行研究，发现焊接时间与焊接接头界面和拉伸剪切强度相关性较强，焊接接头拉伸剪切强度随焊接时间增大而先增大后减小；ZHAO 等人<sup>[12]</sup>通过试验研究证实随着焊接时间的增加，碳纤维/聚酰胺复合材料层合板电阻焊接接头出裂纹逐渐减少，接头力学性能不断增加；RIAHI 等人<sup>[13]</sup> 对焊接压力和焊接时间进行了试验研究，揭示了焊接压力的优化值；DU 等人<sup>[14]</sup> 研究了连续玻璃纤维/聚丙烯复合材料层合板的电阻焊接，采用响应面分析法建立了焊接接头力学性能和焊接时间、焊接电流、焊接压力之间的定量关系. 这些方法难以描述焊接工艺参数和焊接接头拉伸剪切强度之间的复杂映射关系，对接头力学性能的预测精度也较低，而 BP 神经网络和遗传算法相结合的优化方法具有解决这一问题的能力. BP 神经网络具有较强的解决复杂映射关系的能力，遗传算法可以用于寻找模型的最优解，两者相结合可以优化焊接参数组合，获得具有较高力学性能的接头<sup>[15-16]</sup>.

文中以碳纤维/聚醚醚酮 (CF/PEEK) 复合材料层压板和7075 铝合金板为研究对象，采用 CF/PEEK电阻元件进行电阻植入焊接，采用正交试验方法获取了样本数据，利用方差分析法探究了焊接工艺参数，即焊接电流、焊接时间、焊接压力和夹持距离对电阻植入焊接头强度的影响，通过构建 BP 神经网络模型映射了焊接工艺参数和焊接强度的复杂关系，并采用神经网络和遗传算法相结合，确定 4 个焊接工艺参数的最优组合，获得了最佳的焊接接头强度.

## 1    试验方法

碳纤维/聚醚醚酮 (CF/PEEK) 复合材料层压板和 7075 铝合金板厚度为 2 mm，用丙酮擦拭除去7075 铝合金板表面油污，并用去离子水清洗铝合金表面残留物，烘箱烘干 2 h 后，对其进行 10 s 喷砂处理；将 PEI 溶液浇筑在铝合金喷砂处理区域，放入烘箱干燥，得到表面具有厚度约 0.3 mm 的PEI 热塑层的铝合金板. 电阻植入元件 CF-PEEK是使用 PEEK 粉体和 T300 碳纤维织物在热压机上 热 压 成 形 (380 ℃， 10 MPa 和 15 min)， 厚 度 为0.3 mm.

电阻植入焊接结构及装置示意图如图 1 所示，由直流电源、电极、CF/PEEK 电阻元件、7075 铝合金板、碳纤维/聚醚醚酮 (CF/PEEK) 复合材料层压板、压头和压力控制模块组成.电流由直流电源提供，由黄铜电极传递给 CF/PEEK 电阻元件；通过压力控制模块对压头施加压力，在外加电流的作用下，电阻元件和待焊板中的聚合物发生熔化和流动，使焊接表面紧密接触；停止通电后，混合聚合物逐渐固结，形成稳定的焊接接头.

![](images/e61b0e053acb9907cd2d1756802b06db95ee5cb6d064bafe58bb8c54c19b21c9.jpg)  
(a) 结构示意图

![](images/df52d6099a40233010a6b8b4839668a0ba97758538b5c6f4efa3fdcc444e9a91.jpg)  
(b) 装置图  
图 1 电阻植入焊接结构及装置示意图  
Fig. 1 Resistance implant welding structure diagram and device picture. (a) structure diagram; (b) device picture

焊接构件在基于 ASTM D1002 标准的单搭接剪切配置下进行测试，焊接构件单侧长度100.0 mm，宽度 20.0 mm，搭接长度为 20.0 mm；使用 Instron 5967 电子万能材料试验机对焊接试样进行单搭接拉伸剪切强度 (LSS) 测试，十字头位移速度为 1.0 mm/min，如图 2 所示.单搭接拉伸剪切强σ度 (MPa) 计算式为

$$
\sigma = \frac {F _ {\mathrm{max}}}{L \times a}\tag{1}
$$

式中： $F _ { \mathrm { m a x } }$ 为最大拉伸力 (N)；L 为搭接长度 (mm)；a 为宽度 (mm).

![](images/98fa179128a8e99914affe54fd840a3552e2db3a36dffde3a52873ba468b447a.jpg)  
图 2 单搭接拉伸剪切强度测试装置图  
Fig. 2 Lap shear strength test

## 2    试验设计

选取对焊接接头强度影响最大的 4 个主要焊接工艺参数，即焊接电流I、焊接时间 t、焊接压力p和夹持距离D 作为输入参数，单搭接拉伸剪切强度作为输出参数. 由于试验涉及的工艺参数较多，且参数间存在一定的交互作用，因此采用正交试验合理设计和安排试验，通过尽可能少的试验次数，全面反映试验结果.正交试验因素水平见表 1. 信噪比是 Taguchi 提出的评价参数组合的指标，其代表着因素的主效应与误差效应的比值，应用信噪比进行分析可以减少误差对试验结果的影响，合理地进行数据分析. 由于焊接试样的拉伸剪切强度越大越好，因此期望信噪比取得尽可能大的值. 信噪比 η (dB)的计算式为

$$
\eta = - 1 0 \mathrm{lg} \left(\frac {1}{m} \sum_ {i = 1} ^ {m} \frac {1}{\sigma^ {2}}\right)\tag{2}
$$

式中： $\sigma$ 为试验得到焊接试样搭接拉伸剪切强度

表 1 因素及水平  
Table 1 Factors and levels

<table><tr><td>因素</td><td>水平1</td><td>水平2</td><td>水平3</td><td>水平4</td><td>水平5</td></tr><tr><td>焊接电流 $I/A$ </td><td>14.0</td><td>14.5</td><td>15.0</td><td>15.5</td><td>16.0</td></tr><tr><td>焊接时间 $t/s$ </td><td>60</td><td>90</td><td>120</td><td>150</td><td>180</td></tr><tr><td>焊接压力 $P/MPa$ </td><td>0.3</td><td>0.6</td><td>0.9</td><td>1.2</td><td>1.5</td></tr><tr><td>夹持距离 $D/mm$ </td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr></table>

(MPa)；m 是每组试验的重复次数.

根据表 1 设计的 4 因素 5 水平，选用 $\mathrm { L } _ { 2 5 } ( 5 ^ { 4 } )$ 正交试验设计方案，进行 25 组试验，每组重复 3 次，如图 3 所示. 对焊接后的试样进行单搭接拉伸剪切强度 (LSS) 测试，然后利用式 (2) 计算出各次试验的信噪比，结果见表 2.

用方差分析处理由正交表安排的多因素试验结果，得出各因素对试验结果是否有显著影响. 表3显示了信噪比方差分析得到的结果，SS 表示每个方差来源的平方和，可以反映由该来源引起的数据波动，自由度表示对预测误差有贡献的项数，均方和 (MS) 由平方和除以自由度计算得到，在一定程度上反映了因素水平引起的数据波动，F统计量用于检验假设，其定义为均方和与误差的比值，检验的p 值越小，表明检验结果越显著. 由表 3 可知方差分析中焊接电流对应的 $p$ 值最小，是焊接强度的显著影响因素. 同时所有参数检验的 p 值均小于

![](images/4bafbb432012e5618779bbc7619711c3c9151583ce41e15b93e73428d0ff6be0.jpg)  
图 3 CF/PEEK 和 7075 铝合金电阻植入焊接试样  
Fig. 3 Resistance implant welding specimens of CF/PEEK and 7075 aluminum alloy

表 2 正交试验参数及结果  
Table 2 Parameters and results of orthogonal design of experiments

<table><tr><td rowspan="2">序号</td><td colspan="4">因素</td><td colspan="2">结果</td></tr><tr><td>焊接电流I/A</td><td>焊接时间t/s</td><td>焊接压力p/MPa</td><td>夹持距离D/mm</td><td>拉伸剪切强度σ/MPa</td><td>信噪比η</td></tr><tr><td>1</td><td>14.0</td><td>60</td><td>0.3</td><td>2</td><td>4.95</td><td>13.90</td></tr><tr><td>2</td><td>14.0</td><td>90</td><td>0.6</td><td>3</td><td>7.61</td><td>17.63</td></tr><tr><td>3</td><td>14.0</td><td>120</td><td>0.9</td><td>4</td><td>9.55</td><td>19.60</td></tr><tr><td>4</td><td>14.0</td><td>150</td><td>1.2</td><td>5</td><td>7.33</td><td>17.30</td></tr><tr><td>5</td><td>14.0</td><td>180</td><td>1.5</td><td>6</td><td>5.06</td><td>14.09</td></tr><tr><td>6</td><td>14.5</td><td>120</td><td>1.2</td><td>3</td><td>10.53</td><td>20.45</td></tr><tr><td>7</td><td>14.5</td><td>150</td><td>1.5</td><td>4</td><td>9.06</td><td>19.14</td></tr><tr><td>8</td><td>14.5</td><td>180</td><td>0.3</td><td>5</td><td>8.06</td><td>18.13</td></tr><tr><td>9</td><td>14.5</td><td>60</td><td>0.6</td><td>6</td><td>8.12</td><td>18.19</td></tr><tr><td>10</td><td>14.5</td><td>90</td><td>0.9</td><td>2</td><td>10.27</td><td>20.23</td></tr><tr><td>11</td><td>15.0</td><td>180</td><td>0.6</td><td>4</td><td>14.68</td><td>23.33</td></tr><tr><td>12</td><td>15.0</td><td>60</td><td>0.9</td><td>5</td><td>13.80</td><td>22.80</td></tr><tr><td>13</td><td>15.0</td><td>90</td><td>1.2</td><td>6</td><td>12.56</td><td>21.98</td></tr><tr><td>14</td><td>15.0</td><td>120</td><td>1.5</td><td>2</td><td>10.64</td><td>20.54</td></tr><tr><td>15</td><td>15.0</td><td>150</td><td>0.3</td><td>3</td><td>13.30</td><td>22.48</td></tr><tr><td>16</td><td>15.5</td><td>90</td><td>1.5</td><td>5</td><td>9.64</td><td>19.68</td></tr><tr><td>17</td><td>15.5</td><td>120</td><td>0.3</td><td>6</td><td>10.18</td><td>20.16</td></tr><tr><td>18</td><td>15.5</td><td>150</td><td>0.6</td><td>2</td><td>8.22</td><td>18.30</td></tr><tr><td>19</td><td>15.5</td><td>180</td><td>0.9</td><td>3</td><td>7.76</td><td>17.80</td></tr><tr><td>20</td><td>15.5</td><td>60</td><td>1.2</td><td>4</td><td>10.77</td><td>20.64</td></tr><tr><td>21</td><td>16.0</td><td>150</td><td>0.9</td><td>6</td><td>7.58</td><td>17.59</td></tr><tr><td>22</td><td>16.0</td><td>180</td><td>1.2</td><td>2</td><td>4.71</td><td>13.47</td></tr><tr><td>23</td><td>16.0</td><td>60</td><td>1.5</td><td>3</td><td>6.08</td><td>15.68</td></tr><tr><td>24</td><td>16.0</td><td>90</td><td>0.3</td><td>4</td><td>6.97</td><td>16.86</td></tr><tr><td>25</td><td>16.0</td><td>120</td><td>0.6</td><td>5</td><td>8.51</td><td>18.60</td></tr></table>

0.1，这表明焊接时间、焊接压力和夹持距离均对焊接强度都有显著影响.

表 3 信噪比方差分析  
Table 3 Analysis of variance of signal-to-noise ratio

<table><tr><td>方差来源</td><td>平方和</td><td>自由度</td><td>均方和</td><td>F统计量</td><td>显著性(p值)</td></tr><tr><td>焊接电流</td><td>117.964</td><td>4</td><td>29.4910</td><td>34.40</td><td>0.000</td></tr><tr><td>焊接时间</td><td>20.517</td><td>4</td><td>5.1294</td><td>5.98</td><td>0.016</td></tr><tr><td>焊接压力</td><td>10.009</td><td>4</td><td>2.5021</td><td>2.92</td><td>0.092</td></tr><tr><td>夹持距离</td><td>21.451</td><td>4</td><td>5.3629</td><td>6.26</td><td>0.014</td></tr><tr><td>误差</td><td>6.858</td><td>8</td><td>0.8573</td><td>—</td><td>—</td></tr><tr><td>总和</td><td>176.799</td><td>24</td><td>—</td><td>—</td><td>—</td></tr></table>

## 3    参数建模和优化

## 3.1 BP 神经网络模型构建

由于各焊接工艺参数与焊接接头强度之间存在着较为复杂的映射关系，而反向传播 (BP) 神经网络是应用较为广泛的神经网络模型，具有较强的解决复杂映射关系的能力. 为了更加清楚各焊接工艺参数对焊接接头强度的相互关系，确定电阻植入焊接工艺参数的最佳组合，根据工艺参数预测焊接接头强度，以焊接电流、焊接时间、焊接压力和夹持距离为输入，焊接接头强度为输出，构建 BP 神经网络模型. 由于各焊接工艺参数量级具有较大差异，因此需预先对数据进行归一化处理. 对模型进行评价时，需设置一个评价指标计算神经网络的预测响应和实际输出之间的误差. 误差函数，即损失函数，定义为预测响应和实际输出之间的平方距离，损失函数越小，模型的性能越好. 损失函数设置为 MSE函数，数学表达式为

$$
L _ {\mathrm{MSE}} = \frac {1}{n} \sum_ {i = 1} ^ {n} \left[ y _ {i} - f (x _ {i}, w) \right] ^ {2}\tag{3}
$$

式中： $y _ { i }$ 为给定输入向量 $x _ { i }$ 时神经网络的期望输出； $f ( x _ { i } , w )$ 为神经网络产生的实际输出.

神经网络通过训练数据自动学习完成权重 W和偏差 b 的调节，达成最小化损失函数的目的，参数的学习就是模型训练的过程. 而超参数是机器无法自我学习调节的参数，需要手动设置，包括神经网络的隐藏层神经元数量、激活函数和学习率等，这些超参数的选择会影响模型的训练速度和性能，因此，在训练模型前，需要找到最优超参数. 为了验证模型的预测准确性，将数据划分为训练集 (80%)和测试集 (20%)，采用 10 折交叉验证法进行模型超参数的训练，即将训练集数据等分成 10 份，依次选取 9 份进行对模型进行训练，剩下一份用于验证，防止模型被过度训练，将训练结果的均值作为模型的评价指标，寻找使模型评价指标达到最优的超参数；找到最优的超参数后，再使用全部的训练集训练神经网络模型.

文中建立的 BP 神经网络具有3 层结构，如图4所示. 输入层神经元数目是 4，与输入数据的特征参数数目相同. 隐藏层神经元数目对神经网络学习能力具有较大的影响，过少的隐藏层神经元数目会使神经网络难以处理复杂的映射关系，过多的隐藏层神经元数目会增加学习时间，并可能导致学习过度，出现过拟合现象. 采用网格搜索法进行调节，将数目设置为 4 \~ 25，逐个增加隐藏层神经元的数量，直至得到最低的损失函数，输出层神经元数目是 1，与输出目标特征参数数目一致. 在训练神经网络模型时采用的算法为反向传播梯度下降算法，隐层神经元的传递函数是 tansig 函数，输出层采用线性激活函数 purelin 函数，学习率设置为 0.001，最大迭

![](images/abb3e59c29e50a5927260c4f0ceac46d2780c7ea3ffdea51afbda9eae5822ad2.jpg)  
图 4 神经网络结构图  
Fig. 4 Architecture of neural network

代次数为 1 000.

根据训练结果，记录了具有最佳学习结果的 BP神经网络模型，为防止过拟合，还利用训练好的 BP神经网络模型进行预测分析，并绘制了实际数据和预测数据对比图. 具有最佳学习结果的网络见表 4和图 5 所示.

平均相对误差 (MRE) 是一种评估模型与实际数据之间差异的指标.MRE 值越小，说明 BP 神经网络模型与实际数据的拟合程度越好，预测结果越准确.MRE 计算式为

$$
\delta_ {\mathrm{MRE}} = \frac {1}{n} \sum_ {i = 1} ^ {n} \left| \frac {y _ {i} - f (x _ {i} , w)}{y _ {i}} \right|\tag{4}
$$

式中： $n$ 为测试样本编号； $y _ { i }$ 为给定输入向量 $x _ { i }$ 时测试样本实际值 $; f ( x _ { i } , w )$ 为 BP 神经网络产生的预测输出.

根据 BP 神经网络模型的预测结果，计算得到神经网络 1 具有最小的平均相对误差为 3.62%，说明隐藏层神经元数目为 9 的 BP 神经网络模型训练和预测误差较小，具有最佳的学习和预测能力，成功实现了 BP 神经网络参数优化，可以达到准确描述电阻植入焊接工艺参数和焊接强度的复杂映射关系的目的.

表 4 神经网络参数和学习结果  
Table 4 Neural network parameters and learning outcomes

<table><tr><td>神经网络模型序号</td><td>隐藏层神经元数目</td><td>平均相对误差 $\delta_{\text{MRE}}(10^{-2})$ </td></tr><tr><td>1</td><td>9</td><td>4.5</td></tr><tr><td>2</td><td>10</td><td>5.6</td></tr><tr><td>3</td><td>11</td><td>3.4</td></tr><tr><td>4</td><td>12</td><td>3.7</td></tr><tr><td>5</td><td>13</td><td>1.5</td></tr><tr><td>6</td><td>15</td><td>1.9</td></tr><tr><td>7</td><td>16</td><td>1.2</td></tr><tr><td>8</td><td>18</td><td>0.87</td></tr><tr><td>9</td><td>19</td><td>1.4</td></tr></table>

![](images/43966b4695c4c52f9f15bf29bf91f9dd9e0a33e5d7ee3003b9c4b8f2f0099686.jpg)  
(a) 神经网络 1

![](images/7fe19d74082be180909e860bd2dcc18150c42eb12a5a31f7d0091e4eee22cbe1.jpg)  
(b) 神经网络 2

![](images/ba61bfed83df1b5dfc051c3c16b8e8074821ad7d90d0f8f3b631cc6a1718ce98.jpg)  
(c) 神经网络 5  
图 5 测试样本实际值与 BP 神经网络预测值对比  
Fig. 5 Comparison between the test value of the test specimens and the predicted value by BP neural network. (a) neural network 1; (b) neural work 2; (c) neural network 5

## 3.2 遗传算法优化

遗传算法是 Holland 提出的一种搜索进化方法，将要解决的问题模拟成生物进化的过程，通过复制、交叉、突变产生下一代的解，并逐步淘汰掉适应度函数值低的解，增加适应度函数值高的解，不断进化后就可以获得适应度函数值最优解，达到目标的最优化结果.

以最大化焊接接头强度为目的，使用遗传算法进行优化. 采用已经训练好的 BP 神经网络模型作为适应度函数，设置种群规模为 60，交叉概率为0.8，变异概率为 0.05，采用精英策略，每次迭代保留适应度前 5 的个体，并根据表 2 设置约束 14 ≤$I \leqslant 1 6 , 6 0 \leqslant t \leqslant 1 8 0 , 0 . 3 \leqslant P \leqslant 1 . 5$ 和 $2 \leqslant D \leqslant 6$

经过 51 次迭代后，得到了遗传算法优化的最优解为 19.84 MPa，对应的最优输入参数为焊接电流 15.052 A、焊接时间 155.156 s、焊接压力$0 . 9 9 3 \mathrm { M P a }$ 和夹持距离 2.338 mm. 根据试验的实际精度，最优的参数组合为焊接电流 15.05 A、焊接时间 155 s、焊接压力 0.99 MPa 和夹持距离2.34 mm.

## 4    验证分析

表 5 将遗传算法优化的结果和试验测量数据与选定的最优输入焊接工艺参数进行比较.遗传算法优化结果和试验测量值的误差为 2.92%，存

在误差的主要原因是试验测量存在误差，同时 BP神经网络模型也具有一定的误差. 拉伸剪切强度优化值 19.26 MPa，较优化前试验最大值 14.68 MPa提高了 31.20%，这表明遗传算法优化具有较高的准确性、可行性，参数优化成功提高了焊接接头强度.

表 5 试验和优化结果对比  
Table 5 Comparison of experimental and optimization results

<table><tr><td>类别</td><td>焊接电流I/A</td><td>焊接时间t/s</td><td>焊接压力p/MPa</td><td>夹持距离D/mm</td><td>拉伸剪切强度σ/MPa</td></tr><tr><td>GA优化结果</td><td>15.052</td><td>155.156</td><td>0.993</td><td>2.338</td><td>19.84</td></tr><tr><td>试验测量值</td><td>15.050</td><td>155.000</td><td>0.990</td><td>2.340</td><td>19.26</td></tr><tr><td>误差</td><td>-0.002</td><td>-0.156</td><td>-0.003</td><td>0.002</td><td>-0.58</td></tr></table>

对 CF/PEEK 复合材料和 7075 铝合金电阻植入焊接工艺参数优化前后焊接试样的拉伸断面形貌进行对比分析，如图 6 所示. 优化前的焊接工艺参数得到的焊接试样断面失效主要形式为电阻植入元件的撕裂，并出现树脂脱粘的情况，失效形式为界面脱粘失效，表明 CF/PEEK 复合材料层压板中的 PEEK 树脂和电阻植入元件熔化后固结在一起，但 7075 铝合金表面的 PEI 树脂和电阻植入元件中的 PEEK 树脂并未充分结合，电阻植入元件中碳纤维和 PEEK 树脂的融合较差，使得焊接试样难以承受较大的剪切力；而优化后的电阻植入焊接工艺参数得到的焊接试样断面形貌呈现为 CF/PEEK复合材料层压板的撕裂与电阻植入元件的撕裂，失效形式为层间剪切失效. 电阻植入元件和 CF/PEEK复合材料层压板结合紧密，电阻植入元件中的 PEEK和层压板中的 PEEK 基体在熔化后很好地结合在一起，且 7075 铝合金表面的 PEI 树脂也与电阻植入元件中的 PEEK 树脂融合在一起，焊缝区域没有出现气孔及树脂脱粘现象，焊接界面树脂充分流动、交错缠结，使得焊接试样能够承受更大的塑性变形和剪切力，提高了焊接试样的拉伸剪切强度.

![](images/25622ef7316c14bd276cfb7e257ba377ca1423945aa4c7cde7d0ddd5323d35f4.jpg)  
(a) 优化前

![](images/dd327201e146cdcd62510db15b3f4184d4324a113416e3d5900fd11e7cea1342.jpg)  
(b) 优化后  
图 6 优化前和优化后焊接试样单搭接剪切断面形貌  
Fig. 6 Lap shear fracture structure of samples before and after optimization. (a) before optimization; (b) after optimization

## 5    结论

(1) 焊接电流是 CF/PEEK 层压板和 7075 铝合金电阻植入焊接强度最显著的影响因素, 焊接时间、焊接压力和夹持距离是有效影响因素.

(2) 根据试验结果构建 BP 神经网络模型，并进行了参数优化，能比较准确预测 CF/PEEK 复合材料和 7075 铝合金电阻植入焊接强度，试验值与预测值的平均相对误差为 3.62%.

(3) 采用 BP 神经网络模型和遗传算法相结合确定焊接工艺参数的最优组合为焊接电流 15.05 A、焊接时间 155 s、焊接压力 0.99 MPa、夹持距离 2.34mm，采用该工艺参数组合进行试验验证，得到的焊接接头单搭接拉伸剪切强度为 19.26 MPa，与预测值的误差为 2.92%，较优化前提高了 31.20%. 断面形貌表明，参数优化成功改善了焊接接头的界面失效形式，界面结合紧密，提高了焊接接头的拉伸剪切强度.

## 参考文献

[1] ROBLES  J  B,  DUBÉ  M,  HUBERT  P,  et al.  Repair of  thermo-

plastic  composites:  an  overview[J].  Advanced  Manufacturing  : Polymer & Composites Science, 2022, 8(2): 68 − 96.

ZHENG  H,  ZHANG  W,  LI  B,  et al.  Recent advances  of   in-[2] terphases  in  carbon  fiber-reinforced polymer  composites:  A   review[J]. Composites Part B: Engineering, 2022, 233: 109639.

DONG H, TANG Z, LI P, et al. Friction stir spot welding of 5052[3] aluminum alloy to carbon fiber reinforced polyether ether ketone composites[J]. Materials & Design, 2021, 201: 109495.

LI X, SUN M, SONG J, et al. Enhanced adhesion between PEEK[4] and stainless-steel mesh in resistance welding of CF/PEEK composites by various surface treatments[J]. High Performance Polymers, 2021, 33(8): 892 − 904.

熊需海, 焦梦媛, 田琳, 等. 先进聚合物基复合材料电阻植入焊[5] 技术研究进展 [J]. 材料工程, 2023, 51(7): 1 − 11. XIONG Xuhai, JIAO Mengyuan, TIAN Lin, et al. Research progress in  resistance  implant  welding  of advanced  polymeric   composites[J]. Journal of Materials Engineering, 2023, 51(7): 1 − 11.

纪朝辉, 王宏洋, 孙凌丰, 等. PPS/CF复合材料电阻焊接工艺及[6] 性能评价 [J]. 焊接学报, 2020, 41(3): 80 − 85. JI  Zhaohui,  WANG  Hongyang,  SUN  Lingfeng,  et al.  Study  on resistance welding process of PPS/CF composite[J]. Transactions of the China Welding Institution, 2020, 41(3): 80 − 85.

HOWIE I, GILLESPIE J W, SMILEY A J. Resistance welding of[7] graphite-polyarylsulfone/polysulfone dual-polymer composites[J]. Journal of Thermoplastic Composite Materials, 1993, 6(3): 205 − 225.

TALBOT É, HUBERT P, DUBÉ M, et al. Optimization of ther-[8] moplastic  composites  resistance  welding  parameters  based  on transient heat transfer finite element modeling[J]. Journal of Thermoplastic Composite Materials, 2013, 26(5): 699 − 717.

AGEORGES C, YE L, HOU M. Experimental investigation of the[9] resistance  welding  of  thermoplastic-matrix  composites.  Part  II: optimum  processing  window  and  mechanical  performance[J]. Composites Science and Technology, 2000, 60(8): 1191 − 1202.

路鹏程, 陈栋, 王志平. 碳纤维/聚苯硫醚热塑性复合材料电阻[10] 焊接工艺 [J]. 复合材料学报, 2020, 37(5): 1041 − 1048. LU Pengcheng, CHEN Dong, WANG Zhiping. Resistance weld-

ing technology  of  carbon  fiber/polyphenylene  sulfide   thermoplastic  composites[J].  Acta  Materiae  Compositae  Sinica,  2020, 37(5): 1041 − 1048.

YANG  J,  HE  J,  WANG  Z,  et al.  The  resistance  welding  of[11] CF/epoxy  laminate  and  6063Al  alloy:  morphology,  mechanical property  and  interface  evolution[J].  Journal  of Adhesion  Science and Technology, 2022, 36(13): 1403 − 1417.

ZHAO P, ZHANG Z, LI Y, et al. Resistance welding of thermo-[12] plastic composites via a novel carbon nanofilm implant[J]. Materials Letters, 2022, 328: 133216.

RIAHI M, ARAB H, GHANATI M F. Analysis of pressure exer-[13] tion’s effect on electrofusion welding process of polymer pipes[J]. The International  Journal  of  Advanced  Manufacturing   Technology, 2011, 57(1): 183 − 188.

DU B, CHEN L, LIU H, et al. Resistance welding of glass fiber[14] reinforced  thermoplastic  composite:  Experimental  investigation and  process  parameter  optimization[J].  Chinese Journal  of  Aeronautics, 2020, 33(12): 3469 − 3478.

李成文, 吉海标, 闫朝辉, 等. 基于 GA-BP 神经网络的 316L 多[15] 层多道焊残余应力和变形预测 [J]. 焊接学报, 2024, 45(5): 20 − 28. LI Chengwen, JI Haibiao, YAN Zhaohui, et al. Prediction of  residual  stress  and  deformation  of  316L  multi-layer  multi-pass welding  based  on  GA-BP  neural  network[J].  Transactions  of the China Welding Institution, 2024, 45(5): 20 − 28.

杨雪霞, 孙勤润, 张伟伟. 基于响应曲面法的 BGA焊点结构参[16]数优化设计 [J]. 焊接学报, 2023, 44(11): 36 − 41.YANG Xuexia, SUN Qinrun, ZHANG Weiwei. Structure optim-ization  design  of  BGA  solder  joints  based  on  surface  responsemethod[J].  Transactions  of the  China  Welding  Institution,  2023,44(11): 36 − 41.

作者简介：吴俊宏，硕士；主要从事电阻植入焊接技术研究；Email：wujh@whut.edu.cn.刘维 (通信作者)，博士，副教授；Email：weiliu@whut.edu.cn.

（编辑：    郑红）