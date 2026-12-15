## Page 1

Article Multi-Response Process-Thickness-Property Optimization of Thin-Walled AlSi10Mg Alloy Fabricated by Laser Powder

Bed Fusion

Arfan Majeed 1 , Muhammad Muzamil 2 , * , Asad A. Zaidi 3 , Maaz Akhtar 4 , Mohsin Sattar 5 , Jingxiang Lv 6 and Sohaib Z. Khan 3

1  School of Mechanical Engineering, Northwestern Polytechnical University, Xi’an 710072, China; amajeed@mail.nwpu.edu.cn 2  Department of Mechanical Engineering, NED University of Engineering & Technology, Karachi 75270, Pakistan 3  Department of Mechanical Engineering, Faculty of Engineering, Islamic University of Madinah, Madinah 42351, Saudi Arabia; sali@iu.edu.sa (A.A.Z.); szkhan@iu.edu.sa (S.Z.K.)

## 4  Industrial Engineering Department, College of Engineering, Imam Mohammad Ibn Saud Islamic

University (IMSIU), Riyadh 11432, Saudi Arabia; maakhtar@imamu.edu.sa 5  Department of Robotics, Faculty of Mechanical Engineering, VSB-Technical University of Ostrava, 70800 Ostrava, Czech Republic; mohsin.sattar@vsb.cz 6  Key Laboratory of Road Construction Technology and Equipment of MOE, Chang’an University, Xi’an 710064, China; lvjx@chd.edu.cn * Correspondence: muzamil@neduet.edu.pk

Abstract

Laser powder bed fusion (LPBF) of AlSi10Mg alloy is highly sensitive to processing con- ditions, particularly when thin-walled components are fabricated. This study investigates the combined effects of wall thickness, laser power, scan speed, and hatch distance on the mechanical performance of LPBF-fabricated AlSi10Mg. A Box–Behnken design (BBD) based on response surface methodology was employed using 27 experimental runs. Wall thickness was varied from 1 to 3 mm, laser power from 320 to 380 W, scan speed from 730 to 1070 mm/s, and hatch distance from 80 to 130 μm. Relative density (RD), ultimate tensile strength (UTS), yield strength (YS), elongation at fracture, and hardness were evaluated as response variables. The statistical analysis showed that wall thickness and scan speed were the most influential factors for tensile properties, whereas the effects on RD, elongation, and hardness involved additional interaction and nonlinear terms. Among the developed models, the predictive performance is quite adequate along with comparatively higher fitted R2 values; however, only the RDrelative density model performance is limited by giving a negative predicted R2 . Optimization of the four mechanical responses, excluding relative density, identified an exploratory candidate at 3.0 mm wall thickness, 320 W laser power, 1070 mm/s scan speed, and approximately 100.46 μm hatch distance. The corre- sponding predicted UTS, YS, elongation, and hardness were 354.7 MPa, 193.8 MPa, 13.54%, and 112.6 HV, respectively, with a composite desirability of 0.892. The results demonstrate the importance of considering component wall thickness together with LPBF process pa- rameters when optimizing the overall mechanical performance of thin-walled AlSi10Mg components.

Academic Editor: Shuting Lei

Received: 9 September 2026

Revised: 15 October 2026

Accepted: 28 October 2026

Published: 6 November 2026

Copyright: © 2026 by the authors.

Keywords: laser powder bed fusion; AlSi10Mg; thin-walled components; response surface methodology; process optimization; mechanical properties; Box–Behnken design

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed under the terms and

conditions of the Creative Commons

Attribution (CC BY) license.

J. Manuf. Mater. Process. 2026, 10, 490 https://doi.org/10.3390/jmmp10110490

## Page 2

J. Manuf. Mater. Process. 2026, 10, 490

## 2 of 22

## 1. Introduction

Metal additive manufacturing (AM) has developed from a rapid prototyping technique into an established manufacturing route for producing geometrically complex and function- ally integrated metallic components. Among metal AM processes, laser powder bed fusion (LPBF), also widely referred to as selective laser melting (SLM), has become one of the most important techniques for producing near-net-shape metallic components with high dimensional accuracy and design flexibility [1]. In LPBF, a focused laser beam selectively melts successive layers of metallic powder, producing components through repeated melt- ing and rapid solidification. The final quality of LPBF-fabricated parts therefore depends strongly on the relationship between processing conditions, densification, defect formation, and resulting mechanical properties such as tensile and creep performances [2–4].

Despite its advantages, LPBF is highly sensitive to process parameters because the melt pool is small, rapidly moving, and strongly influenced by local thermal and fluid-flow phenomena. Laser–material interaction may involve recoil pressure, Marangoni convection, vaporization, spatter formation, and powder bed denudation, all of which can influence melt pool stability and defect generation [4,5]. Insufficient energy input can result in incomplete melting and lack-of-fusion defects, whereas excessive energy input may promote keyhole instability, vaporization, and porosity. Such defects can significantly reduce tensile strength, ductility, fatigue resistance, and overall structural reliability [6]. Consequently, the identification of an appropriate processing window is essential for obtaining highly consolidated parts with reliable mechanical performance.

Laser power, scan speed, and hatch distance are among the most important LPBF processing parameters because they directly influence energy delivery, melt track geometry, and the overlap between adjacent scan tracks [7,8]. Laser power determines the amount of energy supplied to the powder bed and strongly affects melt pool penetration and stability. Increasing laser power generally promotes more complete melting; however, excessive power may cause vaporization, keyhole formation, and unstable melt pool behavior [9]. Scan speed controls the interaction time between the laser and the material. Excessively high scan speed can reduce local energy input and increase the likelihood of incomplete fusion, whereas excessively low scan speed can cause heat accumulation and melt pool instability [10]. Hatch distance controls the overlap between neighboring laser tracks and therefore contributes directly to consolidation. Large hatch distances may leave insufficient overlap between tracks, while very small hatch distances can increase heat accumulation and thermal stresses [11].

These parameters are frequently combined into a volumetric energy density or related specific energy metric. Although such metrics are useful for general comparison, they can- not completely describe LPBF behavior because different combinations of laser power, scan speed, and hatch distance can produce the same nominal energy density while generating different melt pool conditions and defect populations. Experimental and in situ investiga- tions have demonstrated the importance of considering individual parameters and their interactions. Yin et al. [12] investigate the laser–matter interactions during high-power of LPBF, focusing on molten pool behavior and spatter formation across a wide range of laser power from 350 W to 1550 W. During laser irradiation, the powder melts to form a molten pool accompanied by a vapor depression at the front and a droplet protrusion or column at the rear. The melt pool morphology and spatter behavior are strongly governed by the laser input energy. At low laser power, the vapor depression and droplet ejection remain limited, producing relatively small spatters. As the laser power increases, the vapor depression deepens and melt pool oscillation and droplet ejection become more pronounced, resulting in larger and more frequent spatters. In addition, Bidare et al. [13] further highlighted the

https://doi.org/10.3390/jmmp10110490

## Page 3

J. Manuf. Mater. Process. 2026, 10, 490

## 3 of 22

role by changing power and scan speed to elucidate the relationship between powder bed denudation and spatter formation through high-speed imaging and the Schlieren imaging.

For AlSi10Mg, several studies have examined the effects of LPBF parameters on den- sification and mechanical behavior. Sandua et al. [14] investigated the combined effect of laser power—at four levels between 200 and 230 W, and hatch spacing at three levels between 0.11 and 0.15 mm—influencing the densification, mechanical behavior, and mi- crostructural characteristics of AlSi10Mg produced by SLM. Laser power was identified as the dominant factor governing densification, with a relative density exceeding 99.7% at 200–210 W. However, further increasing the laser power to 220 W induced melt pool instability, resulting in a slight reduction in density, while hatch spacing between 0.11 and

### 0.15 mm showed a negligible effect on densification. In contrast, hardness increased with

laser power, reaching approximately 140 HV at 230 W. The highest impact energy was obtained at 210 W, indicating an optimum intermediate energy input. Tensile strength reached its maximum at 220 W with a hatch spacing of 0.15 mm, despite the slightly lower relative density. Scanning strategy is another relevant variable. Foteinopoulos et al. [15] showed that scan path strategies change thermal field uniformity and the tendency for thermal stress and deformation. Other investigations have also shown that process variables such as hatch distance, scanning strategy, and part orientation can also influence porosity, hardness, and overall mechanical performance [16,17]. These findings demonstrate that a parameter combination that maximizes density does not necessarily provide the best mechanical response, making simultaneous consideration of multiple output properties important.

Component geometry can introduce an additional level of complexity. Instabilities in parameters, coupled with the inherent layer-by-layer nature of LPBF, can deteriorate surface quality and promote residual stress accumulation, ultimately compromising the structural integrity of thin-walled fabricated parts. However, relatively limited research has focused on effectively controlling these effects to improve overall part quality [18]. Kong et al. [19] investigated thickness-dependent microstructure and mechanical properties in AlSi10Mg thin wall specimens via LPBF. Zhao et al. [20] studied melt pool behavior and residual stress in 7075 aluminum alloy, and reported that the molten pool increases with an increase in the laser power or with the decrease in scanning speed. Ben Slama et al. [21] combined experimental design and numerical modeling to investigate porosity formation in 316L stainless steel in SLM. However, most process optimization studies focus primarily on conventional process parameters, while component wall thickness is less frequently treated as an independent variable during simultaneous optimization of densification and multiple mechanical properties.

Because LPBF involves coupled and nonlinear relationships between processing vari- ables and material responses, statistical design and optimization approaches are useful for establishing an efficient processing window. Response surface methodology (RSM) can quantify linear, interaction, and quadratic effects. Swetha et al. [22] combined regression models with multi-objective optimization of energy efficiency, surface roughness, and mi- crohardness. Korkmaz et al. [23] applied Box–Behnken-based RSM to Ti6Al4V, while Chen et al. [24] used this approach for AlSi10Mg process optimization linking with mechanical properties. The Box–Behnken design (BBD), as an RSM-based experimental design, is attractive for LPBF because it allows several factors to be studied simultaneously while avoiding experiments at all extreme combinations of the design space. This is particularly useful for AM, where experimental trials are comparatively expensive in terms of powder consumption, machine time, specimen preparation, and mechanical testing.

The previous studies have examined thin wall effects under fixed LPBF conditions and process optimization using certain experimental designs. The gap addressed here is the

https://doi.org/10.3390/jmmp10110490

## Page 4

J. Manuf. Mater. Process. 2026, 10, 490

## 4 of 22

combined influence of wall thickness and processing parameters on the comprehensive mechanical behavior of LPBF parts. This study uses a 27-run BBD to evaluate wall thickness, laser power, scan speed, and hatch distance against RD, UTS, YS, elongation at fracture, and hardness. The distinction is the assessment of geometry–process interactions, and com- peting property responses within one experimental framework. This framework supports comparison across the investigated thicknesses, and identification of a prediction among the four mechanical responses to recognize significant process effects, their interactions, and finally balanced processing conditions.

## 2. Materials and Methods

### 2.1. AlSi10Mg Powder and LPBF System

Gas-atomized AlSi10Mg powder was used as the feedstock material in this study. The powder was supplied by Powder Alloy Corporation (PAC), USA, and had a particle size range of approximately 10–63 μm. The powder particles were predominantly spherical or near-spherical, with some elliptical particles, and consisted of a large number of small particles. The particle size distribution and scanning electron microscopy (SEM) images of the powder have been reported in our previous work [25]. Before fabrication, the powder was sieved under an inert atmosphere and subsequently dried in an oven at 70 °C for 4 h.

The specimens were fabricated using an SLM 280HL system (SLM Solutions GmbH, Germany), as shown in Figure 1. The machine is equipped with a dual-fiber laser system with a maximum laser power of 400 W, a maximum scan speed of 10,000 mm/s, and a nominal laser beam diameter of 80 μm. During processing, the build chamber was continuously supplied with argon gas to minimize oxidation of the AlSi10Mg powder. The chamber pressure was maintained at approximately 11.5–12.5 mbar, and the oxygen concentration was kept below 0.1%.

Figure 1. LPBF experimental system used for specimen fabrication and schematic representation of the investigated process parameters.

https://doi.org/10.3390/jmmp10110490

## Page 5

J. Manuf. Mater. Process. 2026, 10, 490

## 5 of 22

### 2.2. Specimen Fabrication and Mechanical Characterization

All specimens were fabricated on an aluminum substrate plate using the SLM 280HL system. The substrate plate was preheated to 150 °C to reduce thermal gradients and the associated thermal stresses and deformation during fabrication. The principal fixed processing conditions included a laser spot diameter of 80 μm, a scanning strategy of 67° between successive layers, and a vertical build orientation. Scanning strategy was held constant to examine thickness and processing effects under a common scan pattern. The results therefore apply to the selected 67° rotation scanned strategy, while other strategies were not compared or optimized. The nominal dimensions of the build platform were 280 mm × 280 mm × 70 mm. The investigated ranges were wall thickness of 1–3 mm, laser power of 320–380 W, scan speed of 730–1070 mm/s, and hatch distance of 80–130 μm. The previously reported settings of 320 W, 900 mm/s, and 80 μm [25] correspond to the lower laser power and hatch distance limits and the central scan speed. The present selected window therefore examines higher laser powers at wider ranges of hatch distances relative to that reference, while varying scan speed on both sides of 900 mm/s on the thin-walled thicknesses. However, the BBD centers are the midpoints of these ranges. This study evaluates this defined window for establishing a process setting that remains optimal across all wall thicknesses, i.e., geometry–process interactions.

For this, rectangular specimens were printed via LPBF/SLM for mechanical behavior evolution. Following fabrication, the specimens were removed from the substrate plate and transformed into tensile test specimens using a wire cutting machine, as shown in Figure 1. The tensile specimen geometry was prepared in accordance with the applicable subsize standardized requirements to determine the UTS, YS, and elongation at fracture. The tests were conducted at a crosshead speed of 0.50 mm/min. Microhardness was measured using a LECO AMH43 (St. Joseph, MN, USA) automatic hardness tester under a load of 50 g and a dwell time of 10 s. For each specimen, the reported hardness value represents the average of ten measurements.

RD was determined to evaluate the consolidation quality of the LPBF-fabricated speci- mens and to account for internal voids and porosity. The density of each fabricated specimen, 𝜌f , was determined using Archimedes’ principle from its mass in air, mair , and apparent mass in distilled water, mwat , according to Equation (1). The relative density, RD, was subsequently calculated as the ratio of the measured specimen density to the theoretical density of bulk AlSi10Mg, taken as 2.68 g/cm3 , according to Equation (2).

𝜌𝑓= 𝑚air

(1)

𝑚wat

𝜌𝑓 𝜌𝑏

RD(%) =

(2)

### 2.3. Experimental Design and Response Surface Methodology

RSM was employed to investigate the relationships between the selected LPBF process- ing variables and the measured responses and to determine a processing condition that simultaneously improves densification and mechanical performance. Four independent factors were considered: wall thickness (A), laser power (B), scan speed (C), and hatch distance (D). Each factor was investigated at three levels, as summarized in Table 1.

The BBD was selected for the experimental investigation. BBD is an RSM-based design in which experimental points are positioned at combinations of intermediate and extreme factor levels without requiring experiments at all vertices of the multidimensional design space. This characteristic is advantageous for LPBF because it reduces the number of

https://doi.org/10.3390/jmmp10110490

## Page 6

J. Manuf. Mater. Process. 2026, 10, 490

## 6 of 22

experimental runs while avoiding combinations of extreme processing conditions that may lead to unstable fabrication or unacceptable specimens.

Table 1. Experimental factors and levels used in the Box–Behnken design.

Factor Symbol −1 0 +1

| Wall thickness |  |  | (mm) | A |  |  | 1 |  | 2 |  |  | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Laser | power |  | (W) | B |  |  | 320 |  | 350 |  |  | 380 |
| Scan | speed | (mm/s) |  | C |  |  | 730 |  | 900 |  |  | 1070 |
| Hatch | distance |  | (μm) | D |  |  | 80 |  | 105 |  |  | 130 |
| For | the | four | investigated | factors, | the | BBD | design | consisted | of | 27 | experimental | runs. |

For the four investigated factors, the BBD design consisted of 27 experimental runs. The experimental sequence was randomized to minimize the influence of uncontrolled systematic variations during fabrication and testing. The complete experimental matrix and measured responses are presented in Table 2.

Table 2. Box–Behnken experimental matrix and measured responses for LPBF-fabricated AlSi10Mg specimens.

|  | WT |  | SS | HD | 𝛒 |  | UTS | YS |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Run |  | LP (W) |  |  |  | RD (%) |  |  | BE (%) | H (HV) |
|  | (mm) |  | (mm/s) | (𝛍m) | (g/cm3 ) |  | (MPa) | (MPa) |  |  |
| 1 | 1 | 380 | 900 | 105 | 2.626 | 98.00 | 290.3 | 176.7 | 4.22 | 103.0 |
| 2 | 1 | 350 | 900 | 80 | 2.650 | 98.87 | 307.5 | 180.6 | 6.40 | 102.6 |
| 3 | 1 | 350 | 900 | 130 | 2.638 | 98.42 | 278.9 | 157.4 | 4.35 | 102.0 |
| 4 | 1 | 320 | 900 | 105 | 2.659 | 99.22 | 307.1 | 173.7 | 7.09 | 101.7 |
| 5 | 1 | 350 | 1070 | 105 | 2.665 | 99.44 | 325.0 | 184.4 | 7.60 | 102.7 |
| 6 | 1 | 350 | 730 | 105 | 2.649 | 98.86 | 292.9 | 164.6 | 6.67 | 100.7 |
| 7 | 2 | 350 | 1070 | 130 | 2.652 | 98.95 | 334.1 | 180.2 | 10.01 | 99.4 |
| 8 | 2 | 350 | 900 | 105 | 2.631 | 98.17 | 319.0 | 163.0 | 12.24 | 100.5 |
| 9 | 2 | 380 | 1070 | 105 | 2.648 | 98.81 | 316.1 | 161.9 | 11.55 | 100.8 |
| 10 | 2 | 320 | 1070 | 105 | 2.635 | 98.33 | 325.1 | 169.1 | 12.14 | 103.3 |
| 11 | 2 | 320 | 900 | 130 | 2.613 | 97.49 | 309.7 | 159.9 | 10.50 | 103.8 |
| 12 | 2 | 320 | 900 | 80 | 2.661 | 99.27 | 303.5 | 151.3 | 12.00 | 109.6 |
| 13 | 2 | 380 | 900 | 80 | 2.600 | 97.01 | 299.0 | 148.1 | 11.62 | 100.9 |
| 14 | 2 | 320 | 730 | 105 | 2.620 | 97.74 | 301.6 | 150.2 | 10.80 | 102.3 |
| 15 | 2 | 380 | 730 | 105 | 2.626 | 97.99 | 302.1 | 150.5 | 10.56 | 102.5 |
| 16 | 2 | 350 | 900 | 105 | 2.642 | 98.57 | 322.3 | 167.6 | 12.60 | 101.4 |
| 17 | 2 | 350 | 730 | 130 | 2.634 | 98.27 | 336.3 | 162.8 | 8.49 | 99.3 |
| 18 | 2 | 350 | 900 | 105 | 2.623 | 97.87 | 325.4 | 180.1 | 10.72 | 104.4 |
| 19 | 2 | 350 | 730 | 80 | 2.631 | 98.16 | 317.7 | 164.7 | 10.19 | 105.0 |
| 20 | 2 | 350 | 1070 | 80 | 2.658 | 99.17 | 323.0 | 171.1 | 10.72 | 105.8 |
| 21 | 2 | 380 | 900 | 130 | 2.639 | 98.46 | 324.0 | 175.4 | 9.35 | 105.2 |
| 22 | 3 | 350 | 1070 | 105 | 2.647 | 98.75 | 358.1 | 188.5 | 14.67 | 106.2 |
| 23 | 3 | 350 | 900 | 80 | 2.643 | 98.62 | 337.5 | 181.4 | 9.55 | 109.3 |
| 24 | 3 | 380 | 900 | 105 | 2.654 | 99.04 | 342.0 | 191.9 | 8.44 | 106.0 |
| 25 | 3 | 320 | 900 | 105 | 2.657 | 99.16 | 360.2 | 201.0 | 11.19 | 114.4 |
| 26 | 3 | 350 | 900 | 130 | 2.643 | 98.62 | 354.8 | 198.4 | 9.23 | 102.7 |

Five responses were considered: RD, UTS, YS, elongation at fracture, and hardness. The experimental data were analyzed using Design-Expert version 13.0.5.0 (Stat-Ease, Inc., Minneapolis, MN, USA). Quadratic regression models were developed to relate the four independent variables to each response. The general second-order polynomial model can be expressed as:

𝑘 ∑

𝑘 ∑

𝛽ii𝑋2

𝑌= 𝛽0 +

𝛽𝑖𝑋𝑖+

𝑖+ ∑

𝛽ij𝑋𝑖𝑋𝑗 (3)

𝑖=1

𝑖=1

𝑖>𝑗

https://doi.org/10.3390/jmmp10110490

## Page 7

J. Manuf. Mater. Process. 2026, 10, 490

## 7 of 22

where Y is the predicted response, 𝛽0 is the intercept, 𝛽i represents the linear coefficients, 𝛽ii represents the quadratic coefficients, 𝛽ij represents the interaction coefficients, and Xi and Xj are the coded independent variables.

Analysis of variance (ANOVA) was used to evaluate the statistical significance and adequacy of the developed models. Model significance, individual model terms, lack of fit, coefficient of determination (R2 ), adjusted R2 , predicted R2 , and adequate precision were considered during model assessment. Response surface and contour plots were subsequently used to interpret the effects and interactions of the investigated variables.

Desirability-based optimization considered UTS, YS, elongation at fracture, and hard- ness, with all four factors constrained to their investigated ranges. Each response was maximized using a linear desirability function bounded by its measured minimum and maximum in Table 2. Equal importance was assigned to the four responses, and their geometric mean defined the composite desirability. RD was excluded because its negative predicted R2 indicated poor predictive performance.

## 3. Results and Discussion

### 3.1. Statistical Adequacy of the Developed RSM Models

Quadratic response surface models were developed to describe the relationships be- tween wall thickness, laser power, scan speed, and hatch distance and the five measured responses: RD, UTS, YS, elongation at fracture, and hardness. The statistical adequacy of the developed models is summarized in Table 3. The models for UTS, YS, elongation at fracture, and hardness were statistically significant, whereas the RD model was not statisti- cally significant at the 5% level (p = 0.0516). The lack-of-fit values were non-significant for all responses, indicating that no statistically significant systematic lack of fit was detected within the investigated experimental domain.

Table 3. Statistical adequacy and ANOVA summary of the developed quadratic models.

Model Sig-

Lack-of-Fit

p-Value R2 Adjusted

Predicted

Adeq. Precision Comment

nificance

R2

R2

Qualified trend

density 0.0516 Not significant

interpretation only; excluded

0.4461 0.7530 0.4648 −0.3261 6.3778

at 5%

from optimization

0.0054 Significant 0.0594 0.8453 0.6649 0.1157 8.0057 Significant model; good

statistical fit

Significant

model; acceptable model

Yield strength 0.0388 Significant 0.4861 0.7682 0.4977 0.2339 6.8166

for response

navigation

at fracture 0.0009 Highly significant 0.4320 0.8898 0.7613 0.4068 9.5781 Highest fitted R2 ;

reliable model

Significant

model; statistically robust model

Hardness 0.0041 Significant 0.6017 0.8536 0.6827 0.2430 8.6837

| Elongation | at | fracture | had | the | highest | fitted | R2 | (0.8898), | but | its | predicted | R2 | was | only |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.4068. The | predicted | R2 | values | for | UTS, | YS, and | hardness |  | were | 0.1157, | 0.2339, | and |  | 0.2430, |

https://doi.org/10.3390/jmmp10110490

## Page 8

J. Manuf. Mater. Process. 2026, 10, 490

## 8 of 22

respectively, indicating limited predictive performance. All models showed appreciable dif- ferences between adjusted and predicted R2 . RD had a negative predicted R2 of −0.3261 and was therefore excluded from numerical optimization. These results distinguish agreement with the fitted dataset from the ability to predict additional observations.

Adequate precision ranged from 6.3778 to 9.5781, exceeding the usual threshold of

## 4. However, this indicator and the non-significant lack-of-fit tests do not overcome the

limited predicted R2 values or establish predictive reliability. The models are therefore used for a qualified interpretation of fitted trends and exploratory optimization. The complete ANOVA results and diagnostic plots are provided in the Supplementary Materials (Tables S1–S5 and Figures S1–S5).

### 3.2. Regression Equations in Coded Factors

The fitted quadratic models were expressed in terms of coded factors to quantify the individual, interaction, and nonlinear contributions of the investigated variables. Wall thickness, laser power, scan speed, and hatch distance were represented by the coded factors A, B, C, and D, respectively. The resulting regression equations are presented in Table 4.

Table 4. Quadratic regression equations in coded factors for the developed RSM models.

Response Regression Equation in Coded Factors

### 98.20 − 0.0350A − 0.1583B + 0.3525C − 0.0742D + 0.2750AB −

0.0075AC + 0.1125AD + 0.0575BC + 0.8075BD − 0.0825CD + 0.5129A2 − 0.0721B2 + 0.1967C2 + 0.0267D2

Relative density

|  |  |  | 322.23 | + 23.48A |  | − 2.81B | + | 8.33C | + | 4.13D | − 0.3500AB |  | − | 1.22AC |  | + |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ultimate | tensile | strength | 11.47AD | − | 2.37BC | + | 4.70BD | − | 1.88CD | + | 4.64A2 | − | 8.42B2 | + | 1.85C2 | − |
|  |  |  | 170.23 | + 7.41A |  | − 0.0583B |  | + 8.11C | + | 3.08D | − | 3.02AB | + | 0.9000AC |  | + |
| Yield | strength |  | 10.05AD | − | 1.88BC | + | 4.68BD | + | 2.75CD | + | 14.14A2 | − | 5.11B2 | − | 4.68C2 | − |
|  |  |  | 11.85 | + 1.93A | − | 0.6650B | + | 1.13C | − | 0.7125D | + | 0.0300AB |  | + 1.83AC |  | + |
| Elongation | at | fracture | 0.4325AD |  | − 0.0875BC |  | − 0.1925BD |  | + | 0.2475CD |  | − 3.27A2 |  | − | 0.3175B2 | − |

102.10 + 3.03A − 1.39B − 0.1750C − 1.73D − 2.43AB − 1.57AC − 1.50AD − 0.6750BC + 2.52BD − 0.1750CD + 2.52A2 + 1.48B2 − 0.3917C2 + 0.4958D2

Hardness

In the coded equations, the magnitude of each coefficient provides an indication of the relative contribution of the corresponding term within the investigated factor ranges, while its sign indicates the direction of the modeled effect. Positive coefficients indicate an increase in the predicted response with increasing coded factor value, whereas negative coefficients indicate the opposite tendency. Interaction terms describe the combined effects of two factors, while squared terms represent curvature in the response surface. These equations were used to interpret the response surfaces; only the four mechanical response equations were included in the numerical optimization.

### 3.3. Effect of Process Parameters on Relative Density

RD is an important indicator of consolidation quality in LPBF-fabricated components because it reflects the extent of internal porosity and incomplete fusion. Within the inves- tigated experimental domain, the RD of the fabricated AlSi10Mg specimens ranged from approximately 97.01% to 99.44% (Table 2). The highest experimentally measured RD of 99.44% was obtained for the 1 mm specimen fabricated at a laser power of 350 W, scan

https://doi.org/10.3390/jmmp10110490

## Page 9

J. Manuf. Mater. Process. 2026, 10, 490

## 9 of 22

speed of 1070 mm/s, and hatch distance of 105 μm. In contrast, the RD of 97.01% was observed at 2 mm wall thickness, 380 W laser power, 900 mm/s scan speed, and 80 μm hatch distance. These results demonstrate that high consolidation cannot be attributed to a single processing parameter alone.

The statistical analysis identified scan speed (C) as the most important significant linear term affecting RD, while the interaction between laser power and hatch distance (BD) and the quadratic contribution of wall thickness (A2 ) were also significant. The response surfaces shown in Figure 2 illustrate these effects. The influence of scan speed can be related to changes in laser–material interaction time and local energy delivery. Changes in scan speed modify melt track continuity and the extent of fusion between successive regions of the powder bed. Excessively unfavorable combinations of energy input and scanning conditions may therefore promote incomplete fusion or unstable melt pool behavior [7].

Figure 2. (a) Contour and (b) three-dimensional response surface plots showing the combined effect of laser power and hatch distance on relative density. The complete relative density response surface and contour plots are provided in Figure S6.

The significant BD interaction indicates that the effect of laser power cannot be inter- preted independently of hatch distance. Hatch distance determines the overlap between adjacent melt tracks, whereas laser power influences the amount of energy delivered to each track. Consequently, an increase or decrease in laser power may produce different den- sification responses depending on the spacing between neighboring scan tracks. Previous LPBF studies have similarly shown that hatch spacing and track overlap strongly influence heat transfer, consolidation, and pore formation [11].

Wall thickness showed a significant quadratic rather than a simple linear contribu- tion, indicating that its influence on RD was nonlinear within the investigated range of 1–3 mm. This behavior suggests that changes in component geometry alter the local thermal conditions during layer-by-layer fabrication. Thin sections can experience different heat dis- sipation and thermal accumulation conditions compared with thicker sections, which may modify melt pool stability and consolidation. Such geometry-dependent thermal effects are consistent with previous observations that processing parameters influence temperature evolution and melt pool behavior in LPBF-fabricated AlSi10Mg components [19].

Overall, the results confirm that RD is governed by the combined influence of pro- cessing conditions and component geometry rather than by a single nominal energy input parameter. However, because the RD model exhibited marginal statistical significance and a negative predicted R2 , the response surfaces should primarily be interpreted as indicators

https://doi.org/10.3390/jmmp10110490

## Page 10

J. Manuf. Mater. Process. 2026, 10, 490

## 10 of 22

of trends within the investigated experimental domain rather than as highly accurate pre- dictions outside the tested conditions. The complete response surface and contour plot set for RD is provided in Figure S6.

### 3.4. Effect of Process Parameters on Tensile Properties

Ultimate Tensile Strength and Yield Strength

Table 2 lists the measured UTS, YS, and elongation at fracture for all 27 experimental runs, together with their wall thicknesses and LPBF processing parameters. The experi- mentally measured UTS ranged from 278.9 to 360.2 MPa, while the YS ranged from 148.1 to 201.0 MPa (Table 2). The highest UTS of 360.2 MPa and the highest YS of 201.0 MPa were both obtained for a 3 mm wall thickness specimen fabricated at 320 W laser power, 900 mm/s scan speed, and 105 μm hatch distance. These results indicate a strong influence of wall thickness on the load-bearing capability of the fabricated specimens.

The statistical analysis identified wall thickness (A) and scan speed (C) as significant linear factors for both UTS and YS. In addition, the YS model showed a significant quadratic dependence on wall thickness (A2 ), indicating a nonlinear variation in yield behavior across the investigated thickness range. By contrast, none of the two-factor interaction terms were statistically significant for either UTS or YS within the investigated design space. This suggests that the strength responses were governed primarily by the principal effects of wall thickness and scan speed rather than by strong pairwise interactions among the selected variables.

The thickness effect requires physical interpretation beyond statistical significance. Kong et al. [19] combined microscopy with thermal simulations and reported that thicker AlSi10Mg walls dissipated heat less efficiently, producing wider dendrite spacing and grain coarsening. Nevertheless, UTS increased from 287.45 to 397.91 MPa over 0.5–2 mm thickness, which they attributed primarily to reduced porosity and defects. This illustrates competing thermal and defect effects rather than strengthening through grain refinement alone. In the present dataset, the highest RD occurred at 1 mm, whereas the highest UTS occurred at 3 mm (Table 2). Therefore, the observed density alone does not explain the strength trend, and the individual contributions of microstructure and defect morphology cannot be established without direct characterization.

Scan speed was also an important factor controlling both strength responses. Scan speed determines the interaction time between the laser and the powder bed, and therefore affects the effective local energy input and continuity of the melt tracks. An unsuitable scan speed may lead to insufficient melting, lack-of-fusion defects, or unstable melt pool conditions, whereas an appropriate scan speed range can promote improved bonding between adjacent tracks and successive layers. The statistical significance of scan speed in both the UTS and YS models therefore confirms its important role in controlling tensile performance.

Although laser power and hatch distance influence energy delivery and track overlap, their individual linear effects were not statistically significant for UTS or YS within the investigated ranges. This does not imply that these parameters have no physical influence on tensile behavior; rather, their effects were comparatively smaller than those of wall thickness and scan speed under the specific experimental conditions considered in this study. The response surfaces presented in Figure 3 illustrate the combined trends of the selected variables for UTS and YS.

https://doi.org/10.3390/jmmp10110490

## Page 11

J. Manuf. Mater. Process. 2026, 10, 490

## 11 of 22

Figure 3. Response surfaces for (a,b) ultimate tensile strength and (c,d) yield strength as functions of wall thickness and scan speed. The complete UTS and YS response surface and contour plots are provided in Figures S7 and S8, respectively.

Overall, the similarity between the UTS and YS responses indicates that both proper- ties were governed by a common process–geometry relationship involving specimen wall thickness, energy delivery through scan speed, and the resulting quality of inter-track and interlayer bonding. The additional nonlinear contribution of wall thickness to YS further demonstrates that geometry should be considered explicitly when defining the processing window for thin-walled AlSi10Mg components. Complete response surface and contour plot sets for UTS and YS are provided in Figures S7 and S8, respectively.

### 3.5. Effect of Process Parameters on Elongation at Fracture and Hardness

#### 3.5.1. Elongation at Fracture

The elongation-at-fracture model had the highest fitted R2 among the five mechanical response models, along with adequate adjusted R2 value. The experimentally measured elongation ranged from 4.22% to 14.67% (Table 2). The maximum elongation of 14.67% was obtained for a 3 mm wall thickness specimen fabricated at 350 W laser power, 1070 mm/s scan speed, and 105 μm hatch distance. In contrast, the minimum elongation of 4.22% was measured for a 1 mm specimen fabricated at 380 W, 900 mm/s, and 105 μm. These results indicate that wall thickness had a pronounced influence on the deformation capacity of the LPBF-fabricated AlSi10Mg specimens.

The ANOVA results showed that wall thickness (A) and scan speed (C) were significant linear factors affecting elongation at fracture. In addition, the interaction between wall

https://doi.org/10.3390/jmmp10110490

## Page 12

J. Manuf. Mater. Process. 2026, 10, 490

## 12 of 22

thickness and scan speed (AC) was significant, together with the quadratic terms of wall thickness (A2 ) and hatch distance (D2 ). This combination of significant linear, interaction, and quadratic terms indicates that ductility was governed by a more complex process response than UTS and YS.

The strong effect of wall thickness is consistent with the experimental trend, in which the thicker specimens generally exhibited greater deformation before fracture. Changes in wall thickness modify the local thermal conditions during layer-by-layer fabrication and may influence cooling behavior, melt track continuity, and the distribution of process-induced defects. Thin sections are more sensitive to local discontinuities and geometric variations, which can act as stress concentrators and promote earlier fracture. Previous investigations of thin-walled LPBF-fabricated AlSi10Mg have also demonstrated that wall thickness can significantly affect tensile behavior [25].

The significant interaction between wall thickness and scan speed indicates that the influence of scan speed on ductility depends on the specimen geometry. Scan speed affects the interaction time between the laser and powder bed and therefore influences local melting and interlayer bonding. Depending on wall thickness, changes in scan speed may alter heat dissipation and melt track stability differently, resulting in variations in defect sensitivity and fracture behavior. The significant quadratic effect of hatch distance further suggests that an intermediate track overlap condition may be favorable for ductility. Excessively large hatch distances can increase the risk of incomplete overlap and lack-of-fusion defects, whereas very small distances may increase local heat accumulation.

Overall, the elongation results demonstrate that ductility is particularly sensitive to the combined effects of specimen geometry and LPBF processing conditions. This response therefore provides important information for multi-response optimization, since a process- ing condition that produces high strength or density does not necessarily provide maximum deformation capacity. The complete response surface and contour plot set for elongation at fracture is provided in Figure S9.

#### 3.5.2. Hardness

The experimentally measured hardness ranged from 99.3 to 114.4 HV across the 27 experimental conditions. The maximum hardness of 114.4 HV was obtained for a 3 mm specimen fabricated at 320 W laser power, 900 mm/s scan speed, and 105 μm hatch distance. The minimum value of 99.3 HV was measured for a 2 mm specimen fabricated at 350 W, 730 mm/s, and 130 μm. Hardness was significantly affected by wall thickness (A), laser power (B), and hatch distance (D). In addition, the interactions between wall thickness and laser power (AB) and between laser power and hatch distance (BD) were statistically significant, together with the quadratic contribution of wall thickness (A2 ). These results show that hardness was controlled by both individual process variables and their coupled effects.

The significant contribution of laser power is particularly important because laser power directly influences the amount of energy delivered to the powder bed and consequently affects melt pool dimensions and local thermal history. In AlSi10Mg, variations in LPBF thermal conditions can influence the resulting solidification conditions and mechanical response. However, the significant BD interaction indicates that the effect of laser power on hardness cannot be considered independently of hatch distance. The amount of energy delivered to an individual track and the degree of overlap between neighboring tracks act together to determine the local processing condition. The corresponding interaction and response surface trends for elongation at fracture and hardness are illustrated in Figure 4.

https://doi.org/10.3390/jmmp10110490

## Page 13

J. Manuf. Mater. Process. 2026, 10, 490

## 13 of 22

Figure 4. Response surfaces for (a,b) elongation at fracture as functions of wall thickness and scan speed; (c,d) hardness as functions of wall thickness and laser power; and (e,f) hardness as functions of laser power and hatch distance. The complete elongation at fracture and hardness response surface and contour plots are provided in Figures S9 and S10, respectively.

Wall thickness again showed a strong contribution, including both linear and quadratic effects. The highest measured hardness occurred for a 3 mm specimen, which is consistent with the broader observation that component thickness influences the thermal response and resulting properties of the fabricated material. Nevertheless, hardness did not increase

https://doi.org/10.3390/jmmp10110490

## Page 14

J. Manuf. Mater. Process. 2026, 10, 490

## 14 of 22

monotonically with thickness under every parameter combination, emphasizing the impor- tance of considering interactions between geometry and processing parameters rather than interpreting wall thickness independently. The complete response surface and contour plot set for hardness is provided in Figure S10.

Taken together, the hardness and elongation results demonstrate that the mechanical response of thin-walled AlSi10Mg is governed by more than simple changes in nominal energy input. The statistically significant interaction and nonlinear terms confirm the need to consider wall thickness together with laser power, scan speed, and hatch distance when defining an overall LPBF processing window.

### 3.6. Comparative Parameter Sensitivity Across All Responses

A comparative assessment of the statistically significant model terms reveals that the five investigated responses were not controlled by the LPBF parameters in the same manner. As summarized in Table 5, wall thickness was the most consistently influential factor across the mechanical responses, appearing as a significant linear term for UTS, YS, elongation at fracture, and hardness. In addition, its quadratic contribution (A2 ) was significant for relative density, YS, elongation at fracture, and hardness. These results demonstrate that component geometry is not merely a dimensional constraint but an important variable governing the process property response of thin-walled LPBF-fabricated AlSi10Mg.

Table 5. Statistically significant model terms and principal parameter effects for the investigated responses.

Response Significant Linear

Significant Interaction Terms

Significant Quadratic Terms

Principal Observation

Terms

Predominantly influenced by scan

speed and the coupled effect of

Relative density C (scan speed) BD A2

laser power and hatch distance; wall

thickness shows nonlinear behavior

Primarily governed

Ultimate tensile

A (wall thickness), C

(scan speed) None None

by wall thickness

strength

and scan speed

Similar to UTS, with additional nonlinear

Yield strength A (wall thickness), C

(scan speed) None A2

dependence on wall

thickness

Strong geometry–process

Elongation at

A (wall thickness), C

(scan speed) AC A2 , D2

coupling and

fracture

nonlinear dependence

Influenced by geometry, laser

A (wall thickness), B

Hardness

(laser power), D (hatch distance)

AB, BD A2

power, hatch distance, and their

coupled effects

https://doi.org/10.3390/jmmp10110490

## Page 15

J. Manuf. Mater. Process. 2026, 10, 490

## 15 of 22

Scan speed was the second most recurrent factor. Its linear contribution was signif- icant for RD, UTS, YS, and elongation at fracture. This consistent influence reflects the central role of scan speed in controlling laser–material interaction time and local energy delivery. Consequently, scan speed affects both consolidation and the mechanical response of the fabricated specimens. The simultaneous significance of wall thickness and scan speed for several responses also highlights the importance of considering geometry and processing conditions together rather than optimizing the conventional LPBF parameters independently.

Laser power showed a comparatively limited direct influence on the tensile strength responses within the investigated range, but it became important for hardness and through its interaction with hatch distance in the RD and hardness models. Hatch distance similarly exhibited a response-specific influence, contributing directly to hardness, quadratically to elongation at fracture, and through interaction terms to RD and hardness. These findings indicate that laser power and hatch distance exert important effects primarily through the way in which energy input and neighboring melt track overlap are coupled.

The comparison also reveals a clear difference between the strength responses and the more defect and thermal history sensitive responses. UTS and YS were governed predomi- nantly by the main effects of wall thickness and scan speed, with no statistically significant two-factor interactions identified within the investigated domain. In contrast, elongation at fracture and hardness showed significant interaction and quadratic terms, indicating a more complex dependence on geometry, energy input, and melt track conditions.

Overall, the results demonstrate that no single LPBF parameter can simultaneously control all aspects of part quality. A parameter combination that favors high RD or ten- sile strength may not necessarily maximize ductility or hardness. This response-specific behavior provides the principal justification for employing multi-response optimization rather than selecting processing conditions on the basis of an individual performance met- ric. Moreover, the defect-related explanations discussed above are possibly interpreted in previous studies [25–27] rather than mechanisms directly derived in these specimens.

### 3.7. Stress–Strain Response of Specimens with Different Wall Thicknesses

The tensile deformation behavior of the LPBF-fabricated AlSi10Mg specimens is further illustrated by the engineering stress–strain curves presented in Figure 5. The curves are grouped according to wall thickness to provide a direct comparison of the strength, defor- mation behavior, and fracture strain of the 1, 2, and 3 mm specimens. These experimental curves complement the RSM analysis and provide additional evidence of the influence of wall thickness on tensile performance.

The 1 mm specimens exhibited the lowest overall tensile performance and compar- atively limited deformation before fracture. Their experimentally measured UTS values ranged from 278.9 to 325.0 MPa, while elongation at fracture ranged from 4.22% to 7.60%. The corresponding stress–strain curves in Figure 5a show relatively early fracture and no- ticeable variation among individual specimens. This behavior indicates that the thinnest geometry was more sensitive to the investigated LPBF processing conditions. Such sensi- tivity may arise from geometry-dependent thermal behavior and the greater influence of local discontinuities or process-induced defects on the effective load-bearing section of thin specimens.

The 2 mm specimens exhibited improved deformation capacity compared with the

## 1 mm group. Their UTS values ranged from 299.0 to 336.3 MPa, while elongation at fracture

ranged from 8.49% to 12.60%. As shown in Figure 5b, the stress–strain curves were generally more closely grouped in terms of deformation behavior, with most specimens sustaining substantially greater strain before fracture than the 1 mm specimens. The improved consis-

https://doi.org/10.3390/jmmp10110490

## Page 16

J. Manuf. Mater. Process. 2026, 10, 490

## 16 of 22

tency in elongation suggests that the intermediate wall thickness provided a more stable tensile response within the investigated processing window.

Figure 5. Engineering stress–strain curves of LPBF-fabricated AlSi10Mg specimens with wall thick- nesses of (a) 1 mm, (b) 2 mm, and (c) 3 mm.

https://doi.org/10.3390/jmmp10110490

## Page 17

J. Manuf. Mater. Process. 2026, 10, 490

## 17 of 22

The 3 mm specimens exhibited the highest overall strength levels. UTS ranged from 330.9 to 360.2 MPa, and five of the six 3 mm specimens exceeded 337 MPa. The highest experimentally measured UTS of 360.2 MPa was obtained within this group. The 3 mm specimens also showed considerable deformation capacity, with elongation at fracture ranging from 6.42% to 14.67%. Notably, the maximum elongation measured in the entire experimental matrix, 14.67%, also occurred for a 3 mm specimen. However, the broader elongation range indicates that increasing wall thickness did not produce a uniformly higher ductility response under every processing condition.

These observations agree with the statistical models in showing that wall thickness strongly influences the mechanical behavior of thin-walled LPBF AlSi10Mg. The improve- ment in strength with increasing wall thickness was particularly evident, whereas elongation exhibited a more complex dependence on wall thickness and its interaction with scan speed. This is consistent with the ANOVA results, in which wall thickness was significant for UTS, YS, and elongation at fracture, while the wall thickness and scan speed interaction was additionally significant for elongation.

The stress–strain curves therefore reinforce an important outcome of the RSM analysis: wall thickness should be considered together with the principal LPBF process parameters when evaluating the mechanical performance of thin-walled components. The results also demonstrate why simultaneous optimization is necessary, since conditions associated with high tensile strength do not necessarily produce the highest ductility.

### 3.8. Multi-Response Optimization

Desirability-based numerical optimization was performed to maximize UTS, YS, elon- gation at fracture, and hardness, with all four factors constrained to their investigated ranges. RD was excluded from the objective because its negative predicted R2 indicated poor pre- dictive performance. The optimization criteria and predicted solution are summarized in Table 6 and Figures 6 and 7.

Table 6. Numerical optimization criteria and predicted optimum process conditions and responses.

Parameter/Response Goal Optimized Value

Wall thickness (mm) In range 3.000 Laser power (W) In range 320.000 Scan speed (mm/s) In range 1070.000 Hatch distance (μm) In range 100.460 Ultimate tensile strength (MPa) Maximize 354.700 Yield strength (MPa) Maximize 193.800 Elongation at fracture (%) Maximize 13.540 Hardness (HV) Maximize 112.600 Composite desirability Maximize 0.892

| laser | power | of | 320 | W, | scan | speed | of | 1070 | mm/s, | and | hatch | distance | of | approximately |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 100.46 | μm, | with | a | composite |  | desirability |  |  | of 0.892. | The | predicted | UTS, | YS, | elongation |
| fracture, | and | hardness |  |  | were | 354.7 | MPa, | 193.8 | MPa, | 13.54%, | and | 112.6 | HV, respectively. |  |
| solution | represents |  |  | a modeled |  | utilization |  |  | for the | selected | 3 | mm thickness |  | and should |

The adequate value of desirability indicates that the above-indicated parameter com- bination provides a favorable compromise among consolidation of mechanical behavior. Importantly, the optimized condition does not represent the individual maximum of every response. Instead, it represents the parameter combination that provides the best simultane- ous balance when all four responses are considered together. The values of optimized wall

https://doi.org/10.3390/jmmp10110490

## Page 18

J. Manuf. Mater. Process. 2026, 10, 490

## 18 of 22

thickness, laser power, and scan speed lie closely at the investigated factor limits. Given the limited predicted R2 values of the mechanical response models, the solution should be treated as an exploratory prediction within the investigated factor ranges. However, the reported composite desirability measures the satisfaction of the selected objectives, it does not establish predictive accuracy.

Figure 6. Desirability profile for the four-response optimization of UTS, YS, elongation at fracture, and hardness. Blue bars indicate satisfaction of the factor range constraints.

Figure 7. Numerical optimization candidate showing the selected factor values and predicted me- chanical responses. The composite desirability is 0.892 for this system.

https://doi.org/10.3390/jmmp10110490

## Page 19

J. Manuf. Mater. Process. 2026, 10, 490

## 19 of 22

### 3.9. Comparison with Previous Studies

The present investigation builds upon earlier experimental studies by the authors on thin-walled LPBF-fabricated AlSi10Mg components. These previous studies examined the effects of wall thickness, heat treatment, porosity, mechanical behavior, and post-processing conditions under selected LPBF/SLM processing parameters [25,27,28]. However, most of these investigations were performed using fixed combinations of laser power, scan speed, and hatch distance and were intended to characterize porosity, RD, microscopic observations, and specific mechanical responses rather than to establish a simultaneous multi-response processing window. Related work by the authors also examined the influence of T4 and T6 heat treatment on the RD and porosity of LPBF/SLM-fabricated AlSi10Mg components [26].

Table 7 summarizes the comparison with the earlier thin wall studies. Beyond these studies, Read et al. [29] model identified laser power, scan speed, and the scan speed and scan spacing interaction as major influences on AlSi10Mg porosity, and experimentally validated their selected processing conditions. Chen et al. [24] used Box–Behnken RSM to optimize density, obtaining 99.6% at 338 W, 1394 mm/s, and 95 μm hatch spacing. The present study includes wall thickness alongside processing parameters and examines five measured responses, with four mechanical responses used in optimization. The differences in equipment, specimen geometry, and processing conditions also limit direct comparison of property values.

Table 7. Comparison of the present study with previous investigations by the authors on thin-walled LPBF-fabricated AlSi10Mg.

Study Geometry/Wall

LPBF Conditions Main Focus Multi-Response

Thickness

Optimization

Porosity and

Thin-walled

mechanical properties in the

specimens, approximately

320 W, 900 mm/s, 80 μm

Zhang et al. [25]

No

as-built condition

0.5–5 mm

Thin-walled

Mechanical behavior after

Majeed et al.

specimens, approximately

320 W, 900 mm/s, 80 μm

No

[27]

solution and aging treatments

0.5–5 mm

Thin-walled

Densification

Majeed et al.

specimens, approximately

320 W, 900 mm/s, 80 μm

and porosity

No

[28]

after heat treatment

0.5–5 mm

RD, UTS, YS,

320–380 W; 730–1070 mm/s; 80–130 μm

elongation, hardness, and process property

Yes; BBD–RSM

Present study Thin walls, 1–3

desirability optimization

mm

interactions

Wall thickness inclusion is an important distinction to assess how geometry influences the response to LPBF/SLM processing conditions. The above reported statistical results also demonstrated that wall thickness significantly influenced several mechanical responses and also exhibited nonlinear and interaction effects. The authors’ previous work [25] examined a broader thickness range and reported a mechanical behavior response against the fixed set of parameters. Consequently, the present study provides a broader process property assessment of thin-walled AlSi10Mg than the earlier investigations conducted under fixed processing conditions.

https://doi.org/10.3390/jmmp10110490

## Page 20

J. Manuf. Mater. Process. 2026, 10, 490

## 20 of 22

Nevertheless, the optimized condition identified in the present study should be inter- preted within the investigated experimental ranges. In particular, several optimized factors were located near the boundaries of the design space, and the response models showed adequate predictive capability. These considerations indicate that the present optimization represents a useful processing window for the investigated thin wall configurations rather than a universal optimum for LPBF/SLM-fabricated AlSi10Mg.

## 4. Conclusions

This study investigated the combined effects of wall thickness, laser power, scan speed, and hatch distance on the densification and mechanical performance of thin-walled AlSi10Mg components fabricated by LPBF. A Box–Behnken response surface design with 27 experimental runs was used to model RD, UTS, YS, elongation at fracture, and hardness. The results showed that wall thickness was the most consistently influential variable across the mechanical responses, while scan speed also played an important role in RD, UTS, YS, and elongation. Laser power and hatch distance showed more response-specific effects and became particularly important through interaction and nonlinear terms. Although elongation at fracture had the highest fitted R2 , all response models showed adequate predictive performance except RD.

The experimentally measured RD ranged from 97.01% to 99.44%, UTS from 278.9 to 360.2 MPa, YS from 148.1 to 201.0 MPa, elongation at fracture from 4.22% to 14.67%, and hardness from 99.3 to 114.4 HV. The stress–strain results further confirmed the influence of wall thickness, with the 3 mm specimens generally exhibiting the highest strength levels and the 2–3 mm specimens showing greater deformation capacity than the 1 mm specimens.

Optimizing the four mechanical responses identified a predicted compromise favoring the upper investigated wall thickness and scan speed, the lower laser power, and an inter- mediate hatch distance. The desirability-based multi-response optimization identified a predicted optimum at a wall thickness of 3.000 mm, laser power of 320 W, scan speed of 1070 mm/s, and hatch distance of 100.46 μm. Overall, the study demonstrates that wall thickness should be considered together with the conventional LPBF processing parameters when defining a processing window for thin- walled AlSi10Mg components. The proposed RSM framework provides a useful approach for balancing densification, strength, ductility, and hardness simultaneously. However, because several optimized factors were located near the boundaries of the investigated design space and the response models showed restricted predictive capability, the identified condition should be regarded as the best predicted solution within the present experimental domain rather than as a universal LPBF optimum. The findings may support initial LPBF parameter selection for thin-walled AlSi10Mg housings and lightweight structural features requiring a balance between consolidation, strength, ductility, and hardness. For practical use, wall thickness should follow the component design requirements, and the selected processing conditions require application-specific validation.

Supplementary Materials: The following supporting information can be downloaded at https: //www.mdpi.com/article/10.3390/jmmp10110490/s1, Tables S1–S5: Full ANOVA tables for relative density, ultimate tensile strength, yield strength, breakage elongation, and hardness, respectively; Figures S1–S5: diagnostic plots for the corresponding RSM models; Figures S6–S10: complete response surface and contour plot sets for relative density, ultimate tensile strength, yield strength, breakage elongation, and hardness, respectively.

Author Contributions: Conceptualization, A.M. and M.M.; Methodology, A.M., M.M. and J.L.; Software, A.M., M.M. and A.A.Z.; Validation, A.M., M.M., M.A. and M.S.; Formal Analysis, M.M., A.A.Z. and M.S.; Investigation, A.M., M.M. and M.A.; Resources, A.M., J.L. and S.Z.K.; Data Curation, A.M. and M.M.; Writing—Original Draft Preparation, A.M., M.M., A.A.Z. and S.Z.K.; Writing—Review

https://doi.org/10.3390/jmmp10110490

## Page 21

J. Manuf. Mater. Process. 2026, 10, 490

## 21 of 22

and Editing, A.M., M.M., A.A.Z., M.A., M.S., J.L. and S.Z.K.; Visualization, A.M., M.M., A.A.Z. and S.Z.K.; Project Administration, A.M. and M.M. All authors have read and agreed to the published version of the manuscript.

Funding: This research received no external funding.

Data Availability Statement: The data supporting the findings of this study are included in the article and its Supplementary Materials. Additional raw experimental data and analysis files are available from the corresponding author upon reasonable request.

Conflicts of Interest: The authors declare no conflicts of interest.

Abbreviations

The following abbreviations are used in this manuscript:

AM Additive Manufacturing LPBF Laser Powder Bed Fusion SLM Selective Laser Melting RD Relative Density UTS Ultimate Tensile Strength YS Yield Strength RSM Response Surface Methodology BBD Box–Behnken Design ANOVA Analysis of Variance

References

1. Liang, J.; Tian, G.; Su, S.; Du, W.; Lin, Y.; He, Z. Integrated forming process of selective laser melting near-net-shaped preforms and hot gas bulging for complex-shaped AlSi10Mg alloy parts. J. Mater. Process. Technol. 2025, 344, 119030. [CrossRef] 2. DebRoy, T.; Wei, H.L.; Zuback, J.S.; Mukherjee, T.; Elmer, J.W.; Milewski, J.O.; Beese, A.M.; Wilson-Heid, A.; De, A.; Zhang, W. Additive manufacturing of metallic components—Process, structure and properties. Prog. Mater. Sci. 2018, 92, 112–224. [CrossRef] 3. Herzog, D.; Seyda, V.; Wycisk, E.; Emmelmann, C. Additive manufacturing of metals. Acta Mater. 2016, 117, 371–392. [CrossRef] 4. Ji, C.; Li, K.; Liao, R.; Li, Z.; Yin, B.; Wen, P.; Jiang, B.; Murr, L.E.; Pan, F. Tensile creep mechanisms of laser powder bed fused WE43 alloy with heterogeneous microstructure: Evolution in dislocations and precipitates. J. Mater. Sci. Technol. 2025, 238, 209–229. [CrossRef] 5. Ramon, J.; Kumar, G.; Cole, I.; Ang, H.Q. Mechanisms behind the formation of microstructural defects in powder bed fusion processes: A review. Adv. Manuf. 2026, 14, 565–597. [CrossRef] 6. Ponnusamy, P.; Rahman Rashid, R.A.; Masood, S.H.; Ruan, D.; Palanisamy, S. Mechanical properties of SLM-printed aluminium alloys: A review. Materials 2020, 13, 4301. [CrossRef] [PubMed] 7. Luo, Z.; Tang, W.; Li, D.; Shi, Y.; Lai, W.J.; Engler-Pinto, C.; Li, Z.; Peng, Y.; Su, X. Influence of laser process on the porosity-related defects, microstructure and mechanical properties for selective laser melted AlSi10Mg alloy. Int. J. Adv. Manuf. Technol. 2023, 124, 281–296. [CrossRef] 8. Zhan, J.; Li, K.; Ma, R.; Zhu, L.; Fang, J.; Cao, H.; Zhang, D.Z.; Murr, L.E. Achieving fine tailoring of elastocaloric properties of laser powder bed-fused NiTi alloy via laser beam manipulation. Int. J. Mach. Tools Manuf. 2024, 202, 104210. [CrossRef] 9. Ye, J.; Khairallah, S.A.; Rubenchik, A.M.; Crumb, M.F.; Guss, G.; Belak, J.; Matthews, M.J. Energy coupling mechanisms and scaling behavior associated with laser powder bed fusion additive manufacturing. Adv. Eng. Mater. 2019, 21, 1900185. [CrossRef] 10. Popescu, A.C.; Mihai, S.; Toma, P.V.; Bunea, A.I.; Rusu, A.C.; Anghel, S.A.; Mihailescu, I.N. Melt Pool Imaging in Metal Additive Manufacturing Processing. Metals 2026, 16, 409. [CrossRef] 11. Nazami, G.R.; Sahoo, S. Influence of hatch spacing and laser spot overlapping on heat transfer during laser powder bed fusion of aluminum alloy. J. Laser Appl. 2020, 32, 042007. [CrossRef] 12. Yin, J.; Yang, L.; Yang, X.; Zhu, H.; Wang, D.; Ke, L.; Wang, Z.; Wang, G.; Zeng, X. High-power laser-matter interaction during laser powder bed fusion. Addit. Manuf. 2019, 29, 100778. [CrossRef] 13. Bidare, P.; Bitharas, I.; Ward, R.M.; Attallah, M.M.; Moore, A.J. Fluid and particle dynamics in laser powder bed fusion. Acta Mater. 2018, 142, 107–120. [CrossRef] 14. Sandua, X.; Arbizu, E.; Rodríguez, Á.; Veiga, F.; Martín, M.Á.; Rivero, P.J. Influence of laser power and hatch spacing on the mechanical properties of AlSi10Mg processed by selective laser melting. Mater. Sci. Add. Manuf. 2026, 5, 026040008. [CrossRef]

https://doi.org/10.3390/jmmp10110490

## Page 22

J. Manuf. Mater. Process. 2026, 10, 490

## 22 of 22

15. Foteinopoulos, P.; Papacharalampopoulos, A.; Angelopoulos, K.; Stavropoulos, P. Development of a simulation approach for laser powder bed fusion based on scanning strategy selection. Int. J. Adv. Manuf. Technol. 2020, 108, 3085–3100. [CrossRef] 16. Dejene, N.D.; Tucho, W.M.; Lemu, H.G. Effects of scanning strategies, part orientation, and hatching distance on the porosity and hardness of AlSi10Mg parts produced by laser powder bed fusion. J. Manuf. Mater. Process. 2025, 9, 78. [CrossRef] 17. Yadav, P.; Rigo, O.; Arvieu, C.; Lacoste, E. Microstructural and mechanical aspects of AlSi7Mg0.6 alloy related to scanning strategies in L-PBF. Int. J. Adv. Manuf. Technol. 2022, 120, 6205–6223. [CrossRef] 18. Lu, X.; Li, M.V.; Yang, H. Geometric characteristics of AlSi10Mg ultrathin walls fabricated by selective laser melting with energy density and related process parameters. Int. J. Adv. Manuf. Technol. 2021, 115, 3773–3790. [CrossRef] 19. Kong, S.; Zhang, Y.; Du, D.; Dong, A.; Sun, B.; Peng, W.; Zhao, K.; Lu, Q.; Zhou, J.; Li, H. Microstructure evolution and mechanical property of laser powder bed fused thin-walled AlSi10Mg alloys. Mater. Sci. Eng. A 2025, 925, 147935. [CrossRef] 20. Zhao, Z.; Wang, J.; Du, W.; Bai, P.; Wu, X. Numerical simulation and experimental study of the 7075 aluminum alloy during selective laser melting. Opt. Laser Technol. 2023, 167, 109814. [CrossRef] 21. Ben Slama, M.; Chatti, S.; Kolsi, L. Effect of processing parameters on porosity defects during SLM: A DOE-FEM approach. Weld. World 2023, 67, 2201–2213. [CrossRef] 22. Swetha, R.; Siva Rama Krishna, L.; Manmadhachary, A. Multi-objective optimization of selective laser melting parameters for enhanced energy efficiency, surface quality and microhardness. MRS Commun. 2026, 16, 603–610. [CrossRef] 23. Korkmaz, Y.; Çelik, İ.; Şensoy, A.T.; Varol, T.; Yilmaz, E.C. Optimizing selective laser melting (SLM) of Ti6Al4V via Box–Behnken design: Linking process parameters to mechanical properties. Opt. Laser Technol. 2026, 202, 115333. [CrossRef] 24. Chen, K.; Lu, Q.; Yong, X.; Zhang, P.; Yan, H.; Shi, H. Process parameter optimization of SLM AlSi10Mg based on Box–Behnken design and experimental study on microstructure and mechanical properties. Mater. Today Commun. 2025, 46, 112740. [CrossRef] 25. Zhang, Y.; Majeed, A.; Muzamil, M.; Lv, J.; Peng, T.; Patel, V. Investigation for macro mechanical behavior explicitly for thin-walled parts of AlSi10Mg alloy using selective laser melting technique. J. Manuf. Process. 2021, 66, 269–280. [CrossRef] 26. Majeed, A.; Zhang, Y.; Lv, J.; Peng, T.; Atta, Z.; Ahmed, A. Investigation of T4 and T6 heat treatment influences on relative density and porosity of AlSi10Mg alloy components manufactured by SLM. Comput. Ind. Eng. 2020, 139, 106194. [CrossRef] 27. Majeed, A.; Muzamil, M.; Khan, M.A.; Malik, E.H.; Huzaifa, M.; Lv, J.; Dar, N.U. Comprehensive mechanical behavior of thin- walled additively-manufactured parts of AlSi10Mg by SLM in as-built, post-solution, and aging treatment conditions. JOM 2023, 75, 3067–3082. [CrossRef] 28. Majeed, A.; Muzamil, M.; Lv, J.; Liu, B.; Ahmad, F. Heat treatment influences densification and porosity of AlSi10Mg alloy thin-walled parts manufactured by selective laser melting technique. J. Braz. Soc. Mech. Sci. Eng. 2019, 41, 267. [CrossRef] 29. Read, N.; Wang, W.; Essa, K.; Attallah, M.M. Selective laser melting of AlSi10Mg alloy: Process optimisation and mechanical properties development. Mater. Des. 2015, 65, 417–424. [CrossRef]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

https://doi.org/10.3390/jmmp10110490