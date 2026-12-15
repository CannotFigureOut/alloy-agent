## Page 1

The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837 https://doi.org/10.1007/s00170-025-15428-8

ORIGINAL ARTICLE

Mechanisms of externally solidified crystal formation in aluminum high-pressure die casting

Nicole Trometer1 · Jianyue Zhang1 · Qigui Wang2 · Liang Wang2 · Alan A. Luo1,3

Received: 14 February 2025 / Accepted: 16 March 2025 / Published online: 28 March 2025 © The Author(s) 2025

Abstract Aluminum high-pressure die castings (HPDC) are widely used in the automotive and other industries to achieve lightweight components with high productivity. However, the formation of externally solidified crystals (ESCs) during HPDC process can significantly reduce the mechanical performance, particularly the elongation and fatigue, of these cast parts. ESCs can be classified into two main types: Type I, consisting of large α-Al dendrites, and Type II, characterized by large crystals with fine dendrites that exhibit a clear boundary with the matrix. This study investigates the formation mechanisms of these two types of ESCs during the HPDC process. The effects of various process parameters on the formation and movement of ESCs were analyzed through high-pressure die casting trials, computer simulations, and water analog experiments. The investigation suggests that both types of ESCs start within the shot sleeve. Type I ESCs form and float within the melt, while Type II ESCs develop along the shot sleeve wall and plunger tip post-pouring. Increasing the melt temperature was found to reduce the formation of Type II ESCs. Both types of ESCs are carried into the die cavity during the filling process. Their distribution is closely related to the fast shot speed and the turbulence of the molten aluminum. Notably, a reduced fast shot speed was found to significantly decrease the number of ESCs transported into the die cavity, especially Type II ESCs. This reduction led to a considerable improvement in the mechanical performance of the cast components, particularly in terms of elongation. These findings on ESC formation as related to process parameters provide important guidance to achieve high- performance castings in industrial applications.

Keywords  Externally solidified crystals (ESCs) · High-pressure die casting · Aluminum alloys · Casting simulation · Solidification processes

## 1  Introduction

[5]. One type of such heterogeneities is externally solidified crystals (ESCs) formed during HPDC process. ESCs have a microstructure that is different than the rest of the matrix. There are two types of ESCs present in die casting parts. As shown in Fig. 1, Type I ESCs are α-Al dendrites that are larger than the surrounding dendrites, and generally greater than 15 µm in spacing [6, 7]. The other type of ESCs, called Type II, are significantly larger than Type I in overall size and have a clear boundary with the α-Al matrix.

High pressure die casting (HPDC) of aluminum is used in the automotive industry for lightweighting and part consoli- dation. HPDC can produce near-net-shape parts that have good mechanical properties and high productivity [1–4]. However, microstructural heterogeneities including cast- ing defects can cause a decrease in mechanical properties

Type I ESCs have been studied in various alloys, includ- ing magnesium alloy AM60B [8], hypereutectic Al-Si alloys [9] and an AlMgSi alloy [10]. In hypereutectic Al-Si alloys, ESCs are also formed in shot sleeves and are called “primary silicon particles” [9]. Type I ESCs are reported to form in shot sleeves prior to injection [10–12]. Cooling rates away from the shot sleeve walls are generally low and promote the formation of large grains, i.e., Type I ESCs [10, 11, 13]. Simulations, such as ProCast and MAGMASOFT, were used

N. Trometer and J. Zhang contributed equally to this paper.

- Alan A. Luo

luo.445@osu.edu

1 Deparment of Materials Science & Engineering, The Ohio State University, Columbus, OH, USA

2 General Motors, Warren, MI, USA

3 Department of Integrated Systems Engineering, The Ohio State University, Columbus, OH, USA

Vol.:(0123456789)

## Page 2

4826 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 1   Optical micrographs showing Type I and Type II ESCs (A). The fine microstruc- ture in type II ESC (B), and the yellow dash line shows the boundary of the Type II with the matrix in a zoomed region (C)

to study the formation of Type I ESCs by the prediction of fraction of solid, fraction of liquid and temperature distri- bution. Dou et al. used the fraction solid ProCAST result to study the amount of solidification that occurs in the shot sleeve [14].

a casting software to observe the cooling and solidification that occurs in the shot sleeve [17]. They found that the melt temperature had the greatest impact on Type II ESC forma- tion; however, they did not compare their results with die cast- ing trials. Our previous study found that Type II ESCs have more detrimental effect on the mechanical properties of cast- ings than Type I ESCs [21]. When Type II ESCs are present in die cast samples, the elongation is reduced to around 1%. It is necessary to investigate the formation mechanisms of these two types of ESCs during HPDC process and build the relationship between the formation of ESCs and the related process parameters.

Type II ESCs have been less thoroughly studied than Type I. They are also called “cold flakes” and are thought to form on shot sleeve walls [15–17]. Typically, a shot sleeve is not heated and thus relatively cold during HPDC process. The molten metal near the shot sleeve wall can be chilled quickly and start solidification after it is poured into the sleeve. The skin layer is then broken up and pushed into the casting dur- ing the plunger movement [18, 19]. When the metal is solidi- fied on the shot sleeve wall, an oxide layer is formed [12]. This oxide layer does not bond with the α-Al matrix after injection into the die casting cavity and creates a weak spot where cracks can initiate from [15]. Due to faster cooling rates along the shot sleeve wall, Type II ESCs have a finer microstructure than the matrix [20]. Kopper and Monroe used

In this study, the formation of ESCs during aluminum HPDC process was investigated by both experimental die cast- ing trials and simulations. The formed ESCs were categorized based on the microstructural difference. The mechanisms and the process conditions of both Type I and Type II ESC forma- tion were proposed, and their effects on mechanical perfor- mance were also discussed.

## Page 3

4827 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

## 2  Experimental and simulation methods

The round tensile bars were tested using an MTS Crite- rion™ Model 43 tensile tester. The bars were tested using a crosshead speed of 0.005 mm/s at room temperature. The logs, biscuits, gates, plates, and round bars were sectioned and pre- pared using the standard metallographic procedure and exam- ined on an OLYMPUS BX3M-LEDR optical microscope. Selected samples were also observed using a Thermo Scientific Apreo SEM and energy dispersive spectroscopy (EDS).

### 2.1  Experimental methods

High-pressure die casting experiments were conducted on a LK 280-ton Die Casting Machine at The Ohio State Univer- sity (OSU). Two alloys were cast, a recycled Al-8Si-0.44Fe- 0.2Mn-0.3 Mg-0.3Cu and a non-structural alloy Al-8Si-1.3Fe- 0.5Mn-0.1 Mg-3Cu. Additionally, the melt temperature, shot sleeve temperature, slow shot speed, fast shot speed, die tem- perature, and intensification pressure were varied. The plunger speed was measured using shot tracing. The shot sleeve length was 330 mm, and its diameter was 49 mm. The fast shot dis- tance was 150 mm, and the molten metal fill in the shot sleeve was around 30–40% as total volume of the test sample die cav- ity is small. The melt was degassed using a rotary degasser, and a commercial flux was used. All samples were cast with a vacuum level below 100 mbar.

### 2.2  Simulation methods

Casting simulations were run using MAGMASOFT® version 5.5.1. a finite volume-based casting model. The simulations were run using AlSi9MgCuMn  with simi- lar compositions to the alloys tested in this paper. Melt temperatures were chosen based off the temperatures used during the die casting trials, 703 °C, 708 °C, and 729 °C, respectively. A slow shot speed of 0.3 m/s was used for all the simulations. Two fast shot speeds, 1.3 m/s and

### 1.78 m/s, were used in the simulations. The dosing and

dwell time was 5 s and a die temperature of 200 °C was used. Three different shot sleeve temperatures were used: 200 °C, 270 °C, and 300 °C. A vacuum of 100 mbar was simulated as well. There were 1,314,302 cells in the cav- ity mesh, with at least 3 elements in the thinnest regions.

The samples were cast using a test specimen die shown in Fig. 2. Figure 2a is an example casting, and Fig. 2b shows its major dimensions. This die consists of three plates with different thicknesses (2, 3, and 5 mm) and one ASTM round tensile bar of 6 mm diameter. Additionally, at the end of the die casting trial, the metal was allowed to solidify in the shot sleeve, and this type of sample is referred to as a “log” for microstructure evaluation.

Fig. 2   Experimental die casting. a A die casting sample, and (b) a sample sketch showing major dimensions

## Page 4

4828 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

## 3  Results and discussion

mentioned that the found ESCs in the biscuit are much larger than those found in the solidified parts. It is obvious that these type II ESCs can be fragmented during the filling process.

### 3.1  Microstructure evaluation

Figure 5 shows optical images of typical type II ESC from the biscuit of a sample cast at a fast shot speed of 1.75 m/s. It is seen that the Type II ESC in the biscuit is with a similar morphology with that in the parts in Figs. 1 and 3. A clear boundary is also found, and the microstructure in Type II ESCs is much finer. In order to further confirm the forma- tion of Type II ESCs, a log was cast without the movement of plunger during die casting trial and the microstructure of the log was observed. Figure 6 shows optical images from a log cast at the end of a casting trial. Figure 6a is the microstructure along the bottom edge of the log, and Fig. 6b is a zoomed-in view of the same area. There is finer microstructure along the bottom edge of the log, along the shot sleeve wall. The cooler shot sleeve promoted this finer microstructure. The optical micrographs clearly confirm that ESCs started in the shot sleeve.

Figure 3 is microstructure images from a 5-mm plate. Figure 3a is a SEM image showing a Type II ESC. Figures 3b–d are the EDS maps of aluminum, silicon, and copper, respectively. The Type II ESC is on the right side of the image, with a clear boundary separating it from the regular microstructure (Fig. 3a and b). The aluminum and silicon are significantly finer in the ESC, indicating a fast-cooling rate during its formation.

Biscuit and runner microstructure was characterized to investigate possible formation locations of ESCs. Figure 4 depicts a sample biscuit which was cast with a fast shot speed of 1.7 m/s. Figure 4 is the etched biscuit, showing multiple Type II ESCs. Figures 4a–d are optical images of Type II ESCs in the biscuit. The presence of Type II ESCs in the biscuit indicates that they must have started in the shot sleeve and are then pushed into the die cavity during filling. It should be

Fig. 3   The top of a 5-mm plate from a die casting trial.a The SEM image of a Type II ESC,b the aluminum EDS map, c the silicon EDS map, and d the copper EDS map

## Page 5

4829 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 4   The etched biscuit from a sample cast with a fast shot speed of 1.7 m/s. a–d The optical microscope images of the corresponding location on the biscuit

Fig. 5   Optical images from the biscuit of a sample. a and b A Type II ESC present in the biscuit

## Page 6

4830 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 6   The bottom of a log, from the plunger end of the shot sleeve. a Microstructure along the bottom edge of the log, (b) a zoom-in view of the bottom of the log

Fig. 7   A SEM image and EDS maps from the bottom of a log. a The SEM image,b the aluminum EDS map of the area in the rectangle in a, and c the silicon EDS map of the same area

Figure 7 presents SEM image and EDS maps of the same log as shown in Fig. 6. Figure 7a is a SEM image at the bot- tom of the log. Figures 7b and c are the EDS maps of alu- minum and silicon of the area in the rectangle in (a). Both the aluminum and silicon phases are finer closer to the bottom of the wall, which is similar to the distributions of Al and Si in Fig. 3. The SEM results further confirm that Type II ESCs are originally formed near cold wall of the shot sleeve.

Table 1   The mechanical properties from two samples cast with a slow shot speed of 0.3 m/s and a fast shot speed of 1.7 m/s

| minum | and | silicon | of | the | area | in | the | rectangle | in | (a). | Both | the | ture | (°C) | (MPa) | strength | (MPa) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| aluminum |  | and silicon |  | phases |  | are | finer | closer | to | the | bottom | of |  |  |  |  |  |

729 154 3.5 285 703 151 1.9 241

## Page 7

4831 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

### 3.2  Mechanical properties

at the fracture surface. The zoomed in image shows that the surface of Type II ESC is smooth and the fine microstruc- ture can be found as well. The smooth surface indicates the interface between the Type II ESC and the matrix is very weak, which leads  the low elongation during tensile test.

Table 1 summarizes the tensile properties of two samples cast with the same shot profile but at different melt-pouring temperatures. The sample cast with a lower melt tempera- ture had a Type II ESC present on the fracture surface. As both samples are cast with a non-structural alloy that has a liquidus temperature of 602 °C, the sample cast at a melt temperature of 703 °C had a superheat of 101 °C, while the other sample had 127 °C of superheat. The sample with a lower melt temperature has a lower elongation and ulti- mate tensile strength (UTS). Something to note is that the yield strength of the two samples is very similar, indicating that Type II ESCs do not have a large impact on the yield strength, but the elongation and UTS, of castings.

### 3.3  Casting simulation

Casting simulations were used to investigate the cooling that occurs along the shot sleeve wall after the metal is poured into the shot sleeve. Figure 9 shows temperature distribution results from the simulation run with a shot sleeve tempera- ture of 200 °C. These images are taken at the plunger end. The simulation was run with an initial melt temperature of 708 °C and AlSi9MgMn alloy. Figure 9a is from the start of plunger movement, Fig. 9b is from 1.29 s after the start of filling, and Fig. 9c is at the end of filling. The area with dark blue color, which represents the metal below the liqui- dus temperature, increases as the filling progresses. These images clearly indicate that cooling first begins along the bottom of the shot sleeve. By the end of slow filling, most of the metal in the shot sleeve has cooled to below liquidus forming Type II ESCs. This is in agreement with the images

The related fracture surfaces of these two samples are present in Fig. 8. For the one with a higher melt temperature and higher elongation, the fracture surface shows a ductile feature, with dimples distributed among the fracture surface. The zoomed image shows some porosities at the center of the round tensile test bar, and the dendrite tip indicates they are shrinkage porosities. For the sample with lower melt temperature and lower elongation, Type II ESCs are found

Fig. 8   SEM images of the fracture surfaces of two die cast samples. a Fracture surfaces of the sample withoutType II ESCs, b fracture surface with Type II ESCs. c and d The magnified images

## Page 8

4832 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 9   Melt temperature results for the simulation with a shot sleeve temperature of 200 °C. a The start of filling,b from 1.29 s after the start of filling, and c the end of slow shot during filling

Fig. 10   The simulation run with a shot sleeve temperature of 300 °C. a The temperature result from the beginning of the simulation, b from

### 1.29 s after the start of filling, and c from the end of slow shot during filling

in Fig. 6, showing finer microstructure along the portion of the log in contact with the shot sleeve wall.

temperature is another possible option. Figure 11a–c depicts the temperature results for the simulation run with a melt temperature of 703 °C, and Fig. 11d–f are the temperature results from the simulation run with a melt temperature of 729 °C. Both simulations used a shot sleeve temperature of 270 °C and the alloy A380. The temperature range shown in the simulated temperature contour images was selected from 730 °C (the pouring temperature) to 520 °C (the temperature below the liquidus) to observe the filling process and the possible solidification in the shot sleeve. Figure 11a and d are from the start of filling, Fig. 11b and e show the result from 1.29 s after filling began, and Fig. 11c and f are from the end of slow filling.

A higher shot sleeve temperature can lead to less cooling on the shot sleeve walls. Figure 10 depicts the temperature results from the simulation with a shot sleeve temperature of 300 °C. This simulation used the alloy AlSi9MgMn and a melt temperature of 708 °C. Figure 10a is from the start of plunger movement, Fig. 10b is from 1.29 s after the start of filling, and Fig. 10c is from the end of filling. The simula- tion results show less metal with the dark blue color than that shown in Fig. 10, indicating that a higher shot sleeve temperature can reduce the amount of cooling that occurs in the shot sleeve. Additionally, at the end of slow filling, there is less metal below the liquidus temperature. There- fore, according to the simulations increasing the shot sleeve temperature is effective in reducing the amount of cooling in the shot sleeve and therefore the number of Type II ESCs that are formed.

The results from the simulation show that the lower the melt temperature, the more cooling along the shot sleeve wall and the more of the metal below the liquidus tem- perature. Close to the end of slow filling, the temperature of the metal in the shot sleeve reaches 520 °C, which is well below the liquidus temperature of A380 and clearly indicates that solidification is occurring in the shot sleeve,

On the other hand, in order to reduce the amount of cool- ing that occurs in the shot sleeve,  increase the melt pouring

## Page 9

4833 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 11   The temperature result for simulations run with two different melt temperatures. a, b,, andc Melt temperature of703 °C. d, e, and f Simu- lation with a melt temperature of729 °C

specifically along the shot sleeve wall. When the melt tem- perature is increased to 729 °C, the metal temperature in the shot sleeve is higher and the metal remains at a higher temperature even near the end of slow filling. Some metal is still below the liquidus temperature, indicating that solidification can still occur in the shot sleeve at a higher pouring temperature. However, increasing the melt pour- ing temperature to 729 °C would still reduce the solidifica- tion tendency in the shot sleeve and therefore the number of Type II ESCs.

temperature, indicating that Type II ESCs are less likely to form near the plunger.

Figure 13 depicts a side view of the shot sleeve for the simulation run with a melt temperature of 729 °C and a shot sleeve temperature of 270 °C. Figure 13a is from the start of plunger movement, Fig. 13b is from 900 ms after the start of filling, and Fig. 13c is from 1100 ms after the start of plunger movement. Figure 13b shows some cooling starting near the biscuit end of the shot sleeve, though less than seen in Fig. 13b. By Fig. 13c, the metal near both the biscuit and the plunger ends of the shot sleeve has decreased in temperature compared to the metal in the rest of the shot sleeve. The higher pouring temperature leads to less metal below the liquidus temperature in the shot sleeve and there- fore less Type II ESCs in the final casting, which is in good agreement with the experimental results.

Side views of the shot sleeve can provide information as to where along the shot sleeve solidification is more likely to occur. Figure 12 shows a side view of the shot sleeve from a simulation run with a melt-pouring temperature of 703 °C; the plunger is on the right side of the image and is moving towards the left. This simulation used a shot sleeve temperature of 270 °C. Figure 12a is from the beginning of filling, Fig. 12b is from 900 ms after the start of fill- ing, and Fig. 12c is from 1100 ms after the start of filling. Figure 12b shows cooling starting to occur near the biscuit end of the shot sleeve. By Fig. 12c, the metal has cooled significantly throughout the shot sleeve. The metal closer to the biscuit has cooled to below the liquidus temperature, indicating that some metal has likely solidified near that end of the shot sleeve. This solidified metal will form Type II ESCs when it is pushed into the die cavity, while the metal closer to the plunger end is hotter and still above the liquidus

The formation mechanism of Types I and II ESCs in a shot sleeve is illustrated in Fig. 14. At the beginning of a die casting shot, t0, a gradient temperature distribution is formed due to heat loss from the cold wall of shot sleeve. According to the temperature distribution, the melt can be divided into three zones: (a) Zone A at the center where the temperature higher than liquidus temperature, (b) Zone B in the middle with temperature lower than liquidus temperature, and (c) Zone C near the shot sleeve wall with temperature close to the solidus temperature of the alloy. For Zone A, as the temperature is higher than liquidus temperature, it will be

## Page 10

4834 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 12   A side view of the temperature result from the simulation that used a melt temperature of 703 °C. a The start of filling,b 900 ms after the start of filling, and c 1100 ms after the start of filling

liquid. For Zone B, as the temperature is lower than liq- uidus temperature, some nucleation of α-Al happens. For Zone C, the chill interface leads to more nucleation along the sleeve. During the filling process, at t1, as the temperature is decreasing, Zone A is shrinking, and Zone B and Zone C are expanding. For nuclei/dendrites formed in Zone B, they keep growing freely in the liquid, forming Type I ESC. For those formed in Zone C at higher cooling rates, they are growing along the heat flow and form columnar grains with fine microstructure. Some of these ESCs (both Types I and II) could be remelted due to temperature fluctuation of the turbulent melt flow during injection. However, most of them will be carried by the melt flow into the die cavity and become part of the final solidification microstructure in the castings.

- Type II ESCs have finer dendritic microstructure and are

less likely to be remelted since they started in a colder Zone C at faster cooling rates. When they are trans- ported into the die cavity at lower temperatures, they tend to have a distinguishable and incoherent interface, often mixed with oxide formation. Therefore, they are more detrimental than Type I ESCs to the mechanical properties, especially tensile elongation and ultimate tensile strength.

## 4  Conclusions

Experimental investigation and casting simulations were utilized to understand the formation mechanisms of ESCs in aluminum HPDC. The impact of both the melt-pouring temperature and the shot sleeve temperature on the forma- tion of two types of ESCs was studied.

Based on these proposed mechanisms, the following should be pointed out.

- Type I ESCs generally have larger dendrite arm spac-

ing and are more likely to be remelted since they form in a hotter Zone B at slower cooling rates. Even when they are carried into the die cavity and survive in the final casting microstructure, they are more likely to form indistinguishable and coherent interfaces with the sur- rounding microstructure.

- Coarser dendrites form away from the shot sleeve wall

at relatively low cooling rates will become Type I ESCs if they are carried to the die cavity. They generally have coherent interfaces with the aluminum matrix in the casting microstructure.

## Page 11

4835 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

Fig. 13   The temperature result for the simulation that was run with a melt temperature of 729 °C. a The beginning of filling,b 900 ms after the start of filling, and c 1100 ms after the start of filling

Fig. 14   A cartoon showing formation of Type I ESCs forming in the melt and Type II ESCs forming along the shot sleeve wall

- Finer dendrites formed along the shot sleeve walls at

faster cooling rates will become Type II ESCs when they are broken up and transported by the turbulent flow to the die cavity. They are characterized by distinguishable and incoherent interface, often mixed with aluminum oxide.

Therefore, they are more detrimental than Type I ESCs to the mechanical properties of the castings.

- Increasing melt pouring temperature (more superheat)

and shot sleeve temperature lead to less cooling in the shot sleeve and therefore less Type II ESCs formed in the sleeve.

## Page 12

4836 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

- Casting simulations are in good agreement with the

experimental results that showed solidification occurring in the shot sleeve, particularly when the melt pouring temperature is low. Increasing shot sleeve temperature, melt pouring temperature, or a combination of both leads to less cooling in the shot sleeve.

simulations and machine learning. J Manuf Process 51:130–141. https://​doi.​org/​10.​1016/j.​jmapro.​2020.​01.​016

## 5.	 Cinkilic E, Moodispaw M, Zhang J, Miao J, Luo AA (2022)

A new recycled Al–Si–Mg alloy for sustainable structural die casting applications. Metall Mater Trans A Phys Metall Mater Sci 53:2861–2873. https://​doi.​org/​10.​1007/​s11661-​022-​06711-4

## 6.	 Yuan Z, Guo Z, Xiong SM (2018) Effect of as-cast microstruc-

ture heterogeneity on aging behavior of a high-pressure die- cast A380 alloy. Mater Charact 135:278–286. https://​doi.​org/​ 10.​1016/j.​match​ar.​2017.​11.​040

## 7.	 Han Q, Zhang J (2020) Fluidity of alloys under high-pressure

Acknowledgements  The authors acknowledge the financial support from the North American Die Casting Association (NADCA) and General Motors, many helpful discussions with Paul Brancaleon of NADCA, Adam Kopper of Mercury Marine, and Alex Monroe of SpaceX. Matt Jacobs and Joe Campbell of Magma Foundry Technol- ogy reviewed the Magma simulation results in this paper.

die casting conditions: flow-choking mechanisms. Metall Mater Trans B Process Metall Mater Process Sci 51:1795–1804. https://​doi.​org/​10.​1007/​s11663-​020-​01858-0

## 8.	 Laukli HI, Lohne O, Sannes S, Gjestland H, Arnberg L (2003)

Grain size distribution in a complex AM60 magnesium alloy die casting. Int J Cast Met Res 16:515–521. https://​doi.​org/​10.​ 1080/​13640​461.​2003.​11819​629

## 9.	 Gourlay CM, Laukli HI, Dahle AK (2004) Segregation band forma-

Author contribution  Nicole Trometer: investigation, methodology, writing—original draft preparation.

Jianyue Zhang: investigation, methodology, writing—original draft preparation.

tion in Al-Si die castings. Metall Mater Trans A Phys Metall Mater Sci A 35:2881–91. https://​doi.​org/​10.​1007/​s11661-​004-​0236-z

## 10.	 Ji S, Wang Y, Watson D, Fan Z (2013) Microstructural evo-

Qigui Wang: validation, reviewing and editing. Liang Wang: validation, reviewing and editing. Alan A Luo: conceptualization, supervision, validation, and writ- ing—reviewing and editing.

lution and solidification behavior of Al-Mg-Si alloy in high- pressure die casting. Metall Mater Trans A Phys Metall Mater Sci 44:3185–3197. https://​doi.​org/​10.​1007/​s11661-​013-​1663-5

## 11.	 Jiang Y, Zheng H, Liu F, Zhao H (2023) Effect of Zn addition

Declarations

on the microstructural heterogeneity and mechanical properties of vacuum-assisted high-pressure die casting Al–Si–Mg–Cu alloys. Adv Eng Mater 25:1–10. https://​doi.​org/​10.​1002/​adem.​20220​1457

## 12.	 Wang BS, Xiong SM (2011) Effects of shot speed and biscuit thick-

Competing interests  The authors declare no competing interests.

ness on externally solidified crystals of high-pressure diet cast AM60B magnesium alloy. Trans Nonferrous Met Soc China (English Ed) 21:767–72.  https://​doi.​org/​10.​1016/​S1003-​6326(11)​60778-4

## 13.	 Otarawanna S, Gourlay CM, Laukli HI, Dahle AK (2009) Micro-

Open Access  This article is licensed under a Creative Commons Attri- bution 4.0 International License, which permits use, sharing, adapta- tion, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

structure formation in AlSi4MgMn and AlMg5Si2Mn high- pressure die castings. Metall Mater Trans A Phys Metall Mater Sci 40:1645–1659. https://​doi.​org/​10.​1007/​s11661-​009-​9841-1

## 14.	 Dou K, Zhang Y, Lordan E, Jacot A, Fan Z (2022) Understand-

ing the initial solidification behavior for Al–Si alloy in cold chamber high-pressure die casting (CC-HPDC) process combin- ing experimental and modeling approach. Metall Mater Trans A Phys Metall Mater Sci 53:3110–3124. https://​doi.​org/​10.​1007/​ s11661-​022-​06731-0

## 15.	 Aziz Ahamed AKM, Kato H, Kageyama K, Komazaki T (2006)

Acoustic visualization of cold flakes and crack propagation in aluminum alloy die-cast plate. Mater Sci Eng A 423:313–323. https://​doi.​org/​10.​1016/j.​msea.​2006.​02.​042

## 16.	 Dybowski B, Kiełbus A, Poloczek Ł (2023) Effects of die-cast-

References

ing defects on the blister formation in high-pressure die-cast- ing aluminum structural components. Eng Fail Anal 150:150. https://​doi.​org/​10.​1016/j.​engfa​ilanal.​2023.​107223

## 17.	 Kopper A, Monroe AK (2015) Reducing externally solidified

## 1.	 Kim RC, Hong KR, Yang JY et al (2024) High-pressure die

casting process optimization for improving shrinkage porosity and air entrainment in carburetor housing with aluminum alloy using Taguchi-based ProCAST simulation and MADM-based overall quality index. Int J Adv Manuf Technol 132:893–906. https://​doi.​org/​10.​1007/​s00170-​024-​13428-8

## 2.	 Rudack M, Rom M, Bruckmeier L et al (2024) Recurrent neural

products – essential for structural die castings. Transactions of North American Die Casting Association, T15-032

## 18.	 Liu R, Zheng J, Godlewski L, Zindel J, Li M, Li W et al (2020)

Influence of pore characteristics and eutectic particles on the tensile properties of Al–Si–Mn–Mg high pressure die casting alloy. Mater Sci Eng A 783:139280. https://​doi.​org/​10.​1016/j.​ msea.​2020.​139280

## 19.	 Timelli G, Fabrizi A (2014) The effects of microstructure heteroge-

networks as virtual cavity pressure and temperature sensors in high-pressure die casting. Int J Adv Manuf Technol 134:3267– 3280. https://​doi.​org/​10.​1007/​s00170-​024-​14270-8

## 3.	 Burggräf P, Bergweiler G, Kehrer S, Krawczyk T, Fiedler F (2024)

Mega-casting in the automotive production system: expert inter- view-based impact analysis of large-format aluminium high-pres- sure die-casting (HPDC) on the vehicle production. J Manuf Process 124:918–935. https://​doi.​org/​10.​1016/j.​jmapro.​2024.​06.​028

## 4.	 Shahane S, Aluru N, Ferreira P, Kapoor SG, Vanka SP (2020)

neities and casting defects on the mechanical properties of high-pres- sure die-cast AlSi9Cu3(Fe) Alloys. Metall Mater Trans A Phys Metall Mater Sci 45:5486–5498. https://​doi.​org/​10.​1007/​s11661-​014-​2515-7

## 20.	 Kato H, Suzuki T, Annou Y, Kageyama K (2004) Nondestruc-

tive detection of cold flakes in aluminum alloy die-cast plate

Optimization of solidification in die casting using numerical

## Page 13

4837 The International Journal of Advanced Manufacturing Technology (2025) 137:4825–4837

with ultrasonic measurement. Mater Trans 45:2403–2409. https://​doi.​org/​10.​2320/​mater​trans.​45.​2403

## 21.	 Zhang JY, Trometer N, Luo AA (2022) An investigation of

Publisher's Note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

externally solidified crystal formation in aluminum high pres- sure die casting. Transactions of North American Die Casting Association, T22-082