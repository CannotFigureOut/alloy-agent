## Page 1

Materials & Design 221 (2022) 110974

Contents lists available at ScienceDirect

Materials & Design

journal homepage: www.elsevier.com/locate/matdes

Inﬂuence of deposition strategy and heat treatment on mechanical properties and microstructure of 2319 aluminium WAAM components

Maider Arana a,b,⇑, Eneko Ukar b, Iker Rodriguez a, David Aguilar a, Pedro Álvarez a

a LORTEK Technological Centre, Basque Research and Technology Alliance (BRTA), Ordizia, Spain b Mechanical Engineering Department, University of the Basque Country UPV/EHU, 48013 Bilbao, Spain

h i g h l i g h t s

g r a p h i c a l a b s t r a c t

 WAAM of 2319 aluminium alloy is

investigated.

 Deposition strategy, geometry and

heat treatment affects mechanical properties.

 Without interlayer dwell time, ﬁne

equiaxed microstructure is obtained.

 Low anisotropy is achieved if proper

artiﬁcial aging is applied.

a r t i c l e i n f o

a b s t r a c t

Article history: Received 22 March 2022 Revised 11 July 2022 Accepted 20 July 2022 Available online 25 July 2022

There is an increasing interest in additive manufacturing of high strength aluminium alloys built with wire and arc additive manufacturing (WAAM) technologies. Al-Cu alloys are susceptible to hot cracking, however, pulse advanced cold metal transfer (CMT-PADV) welding process ensures a low heat input that avoids this defect while reducing the part porosity. This study has demonstrated that porosity below 1 % does not affect mechanical properties of 2319 WAAM walls, whereas the as-built microstructure and applied heat treatment highly inﬂuence the properties obtained. Without interlayer dwell time, a ﬁne uniformly distributed equiaxed microstructure is obtained, however, if an interlayer arc stop period is applied, columnar dendritic grains in the interlayer zone is obtained. Heat treatment with low aging tem- perature and time demonstrated not to be suitable to ensure high mechanical properties and low aniso- tropy. Instead, if 190 C and 26-hour aging heat treatment is used, properties up to 324 MPa for yield stress, 452 MPa tensile strength and 8 % elongation can be achieved perpendicularly to the building direc- tion with anisotropy of 1 %, 2 % and 46 %, respectively, for the manufacturing conditions that avoided columnar grains. This fact was critical to ensure highest strength and ductility values and low anisotropy.  2022 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license

Keywords: WAAM Aluminium Mechanical properties Heat treatment Microstructure Anisotropy

(http://creativecommons.org/licenses/by-nc-nd/4.0/).

## 1. Introduction

Wire and Arc Additive Manufacturing (WAAM) is deﬁned as a process by which metallic parts can be manufactured superposi- tioning welding beads, layer by layer. It is classiﬁed into the cate- gory of directed energy deposition (DED) processes and as the

⇑Corresponding author at: LORTEK Technological Centre, Basque Research and Technology Alliance (BRTA), Ordizia, Spain.

E-mail address: marana@lortek.es (M. Arana).

https://doi.org/10.1016/j.matdes.2022.110974 0264-1275/ 2022 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/).

## Page 2

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

name describes, and electric arc powered from a welding source is employed to melt and deposit wire shaped feedstock [1–3].

The inﬂuence of the quality of aluminium feedstock wire has also been deeply investigated [22,15]. Consistent wire surface quality and properties are required to keep stable process stability and to obtain ﬁnest quality in WAAM samples.

WAAM is well suited for the manufacturing of medium to large size components due to the high deposition rates (usually from 2 to 4 Kg/h), superior material usage (>90 %), outstanding energy efﬁciencies (between 85 and 90 %) and scalable working environ- ment. Studies have shown that WAAM process can reduce manu- facturing cost from 7 % to 69 % compared to conventional subtractive processes such as machining [4]. In fact, WAAM is cur- rently considered as the metal additive manufacturing process with the lowest cost and environmental impact per kg of deposited material [5]. Therefore, this technology is being seriously consid- ered for the repairing and manufacturing of metals components in many sectors such as aerospace, naval, tooling, oil and gas and automotive [2].

As-built mechanical properties of 2319 WAAM samples can be greatly enhanced by applying conventional T6 thermal treatment after the complete manufacturing of the part or by applying rolling or peening after deposition of each layer [7,23,24]. Particularly post-deposition heat treatment enhances mechanical properties to values above 300 MPa for yield stress and 450 MPa for tensile strength. These properties overcome the standard speciﬁcations requested for equivalent wrought 2219-T6 plates.

Interpass rolling is based on applying compressive pressure on the top surface of each layer using a rolling rig with a hydraulic cylinder. Gu et al. [7] studied the effect of different rolling loads (from 15 kN to 45 kN) and T6 heat treatment [25] in the resultant mechanical properties of 2319 WAAM parts. In the as-build condi- tion, as the load increased, the yield stress (YS) and tensile strength (UTS) increased, but elongation was reduced. If combined with the T6 treatment, the elongation was highly improved. Therefore, to obtain the best mechanical properties relation, with YS above 300 MPa, UTS above 450 MPa and elongation greater than 14 %, T6 heat treatment was essential. By this aging thermal treatment, resulting anisotropy was minimum.

In order to attain tight dimensional tolerances and smooth sur- face, WAAM has to be combined with subtractive technologies, but even with this subtractive post-processing step, the buy-to-ﬂy (BTF) ratio can be greatly reduced in aerospace components like rings, gears, ribs, spars or bulkheads which usually show BTF ratios above 10 for conventional machining processes [2,6]. Many of these components are currently made of high strength aluminium alloys due to their good mechanical properties, low density and high corrosion resistance. Therefore, in the last years there has been a growing interest towards the development of WAAM for different aluminium alloys, aiming to reach mechanical perfor- mances comparable to wrought and rolled 2000 series aluminium alloys that are widely used in the aerospace industry [7–9]. A recent summary of some of the most relevant works in this ﬁeld can be found elsewhere [10]. Most of the studies, have been carried out with Al-Cu alloys, 2319 speciﬁcally, as this is the only one from the 2000 series which is considered readily weldable, because it does not suffer hot cracking [11].

Guo et al. [26] studied another post welding deformation tech- nique, laser shock peening. It consists on applying a pulse laser with high power density and ultra-short duration to induce large depth and high value compressive residual stress. With this tech- nique, the as-built yield stress was improved, almost doubled up to 178.3 MPa, but the elongation worsened.

Al-Cu alloys are heat treatable, but the inﬂuence of the heat treatment after WAAM on mechanical properties and anisotropy has not been deeply investigated so far. In fact, different authors and even researchers from the same group, have applied different thermal treatments to these alloys at different aging temperatures and during different soaking times without any detailed justiﬁca- tion [7 27]. The ASM Handbook [25] establishes suitable heat treat- ments for the different aluminium alloys including 2219 wrought or rolled alloy.

Metal inert gas (MIG) based WAAM has several advantages in comparison with tungsten inert gas (TIG) or plasma arc welding (PAW) such as the use of consumable electrode and coaxial feeding which simpliﬁes the tool path planning and system complexity [12]. However, conventional MIG process usually gives rise to excessive heating which leads to distortion and porosity in alu- minium welds. These limitations can be minimized by cold metal transfer (CMT) technology from Fronius Company [13], i.e., an improvement of short-circuit MIG process with reduced heat input. In fact, many previous works have concluded that CMT is a competent manufacturing process for WAAM of aluminium components.

In addition to the heat treatment, K. F. Ayarkwa et al. [27] stud- ies the effect of deposition strategies on mechanical properties of WAAM samples made of 2319 alloy. They used oscillated and par- allel deposition strategies along with single bead deposition. Man- ufactured samples had different wall thickness ranging from 7 to

## 11 mm. It was concluded that the best mechanical properties are

obtained when using single bead deposition, having YS over 300 MPa, UTS over 450 MPa and elongation over 12 % after dedi- cated heat treatment. Cong et al. also investigated the effect of wall thickness in thin and block structures of 2319 [28]. In general, one can conclude that deposition strategy, i.e., geometry and torch movement, plays an important role in the manufacture of WAAM parts and resulting microstructure and mechanical properties.

Several research groups have investigated the effect of CMT arc modes or variants on the porosity and mechanical properties of 2xxx (Al-Cu) [8,14–17] and 5xxx (Al-Mg) [18,19] series WAAM alu- minium parts. The studied CMT variants include conventional CMT, CMT pulse (CMT-P), CMT advanced (CMT-ADV) and CMT pulse advanced (CMT-PADV), the latter a combination of mechanically continuously pushed and pulled wire feeding movement coupled with alternatively polarity shifts which modify melting rate [20].

In this study, additional rectangular deposition geometry is analysed, with no inter layer dwell time, as well as straight wall depositions with inter layer dwell time to investigate the effect of the heat accumulation in the ﬁnal properties. The inﬂuence of torch movement is also investigated. Additionally, the impact of heat treatment on the mechanical properties is investigated by analysing the inﬂuence of aging temperature and time for different deposition strategies.

According to Fang et al. [21], CMT-PADV based WAAM of 2219 alloy effectively reduces porosity below 1 % reducing pore size below 100 lm, whereas an equiaxed grain structure is obtained. As a result, outstanding mechanical properties are obtained with CMT-PADV arc mode, reaching after T6 thermal treatment a tensile strength up to 283 MPa and almost isotropic behaviour, with only a difference of 5 MPa between the vertical and horizontal tensile testing direction.

All previous works concluded that CMT-PADV is the most suit- able welding process reducing drastically the porosity of 2319 WAAM samples. Cong et al. were pioneers in drawing this conclu- sion and it was explained by the lower heat input of CMT-PADV and effective oxide cleaning of the wire [8].

## 2. Materials and methods

To manufacture the parts to be analysed in this study, a pulse advanced cold metal transfer (CMT-PADV)-based WAAM process

## Page 3

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Table 1 Chemical composition of base and ﬁller metals.

Alloy Chemical composition (wt%)

|  | Al | Cr | Cu | Fe | Mg |  |  | Mn | Si |  |  | Ti | V | Zn | Zr | Be |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ER2319 | Bal. | – | 6.39 | 0.115 | 0.0073 |  |  | 0.274 | 0.0366 |  |  | 0.136 | 0.112 | 0.0095 | 0.163 | 0.0001 |
| Al6082-T6 | Bal. | 0.25 | 0.1 | 0.5 | 0.6 | – | 1.2 | 0.4–1 | 0.7 | – | 1.3 | 0.1 | – | – | – | – |
| with ER2319 | ﬁller metal | of 1.2 | mm diameter | was | employed. |  | The |  |  |  |  |  |  |  |  |  |

with ER2319 ﬁller metal of 1.2 mm diameter was employed. The special quality wire so-called ‘‘certiﬁed premium Aluminium 2319 wire” was provided by WAAM3D. The chemical composition of the materials used are shown in Table 1. This ﬁller metal was deposited over 10 mm thickness AA6082-T6 substrate using CMT 1369 + P Adv synergic curve. A Fronius CMT Advanced 4000 R welding power source and RA 5000 22G welding torch (Fronius International GmbH, Pettenbach, Austria) assembled in a Fanuc ARC Mate 120iC robot (Fanuc Corpo- ration, Oshino-mura, Yamanashi Prefecture, Japan) were employed. The equipment (Fig. 1) was mounted in the intelligent welding cell of LORTEK. Pure argon (99.999 %) was used as shield- ing gas with constant ﬂow of 30 L/min. Nozzle to part work dis- tance was ﬁxed at 12 mm (see Fig. 2).

The process parameters used to manufacture the parts were kept constant throughout all the study: the intensity was 96 A, tra- vel speed (TS) was 0.6 m/min, and wire feed speed (WFS) was 6 m/ min. CMT-PADV technology has an additional parameter called EP/ EN balance, with a range from 5 to + 5, that changes the balance between positive and negative cycles. This parameter was kept at 0, except for the ﬁrst layer, where in order to avoid necking defect due to heat sinking through the substrate, it was ﬁxed at + 4 and WFS was increased to 10 m/min. As a result, the heat input increased in the ﬁrst layer and shrinkage was avoided.

Fig. 2. WAAM process main components.

Two deposition strategies in terms of torch movement were selected (Fig. 3). Hatching strategy, represents a straight weld bead without any weaving, whereas in circling strategy, the torch oscil- lates to generate an overlap of round circles with 1 mm amplitude and 2 Hz frequency. For both strategies, travel direction was chan- ged from odd to even layers to provide a stable growth.

Two different geometries were manufactured (Fig. 4). First one, called rectangular, is a continuous rectangular spiral, that does not have arc stops, therefore there is no dwell time between layer. The other one is a straight wall geometry with 90 s dwell time between layers. The straight wall geometry was studied for both hatching and circling deposition strategies, whereas the rectangular was only manufactured with hatching strategy.

To analyse the microstructure of the parts, samples extracted perpendicularly to the base metal were etched during 20 s with Keller (95 ml H2O + 2.5 ml HNO3 + 1.5 ml HCl + 1 ml HF) reagent and analysed in an Olympus Gx51 microscope. Several micro- graphs were also taken in the same microscope to determine area percentage porosity by ImageJ program. The applied methodology enabled to quantify pores greater than 10 lm in diameter.

Four heat treatments after WAAM process were analysed in this study. Two of them have longer aging time and higher tempera- ture, whilst the other two have lower ones (Fig. 5). Hardness tests were carried out throughout the treatment at different aging times (Fig. 5). To do so, an EMCO-TEST Durascan 20 micro-durometer (EMCO-TEST Prüfmaschinen GmbH, Kuchl, Austria) was used. Five measurements were taken from three zones of each sample (bot- tom zone 5 mm away from the base metal, middle zone and top zone).

The dimensions of the straight walls were different to obtain vertical (90 mm  130 mm) and horizontal (130 mm  70 mm) tensile test specimens, whilst for the rectangular geometry, tensile test parts for both loading directions were obtained from the same part (200 mm  130 mm). Three specimens were extracted from each straight wall and six from the rectangular parts (3 vertical tensile test samples and 3 horizontal ones). They were extracted according to the ASTM E8M standard from the core of the walls, avoiding the arc start and end regions (Fig. 6).

Fig. 1. Manufacturing equipment.

## Page 4

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Fig. 3. Torch movement based deposition strategies in the study.

Fig. 4. Deposition geometries of the study.

Fig. 5. Soak times of aging treatment at which specimens were extracted for microhardness.

A ZwickRoell Z100 tensile test machine (ZwickRoell GmbH & Co. KG, UlM, Germany) was used to carry out mechanical testing. By testing three samples along two loading directions (vertical and horizontal) anisotropy was studied.

movement also inﬂuenced the straight wall WAAM part’s thick- ness. As circling uses an oscillation, the resultant thickness was a couple mm wider than the one obtained with the hatching strat- egy. Thus walls of around 7 mm were obtained in straight wall geometry for hatching deposition strategy, whereas ﬁnal average thickness was increased to 9 mm for the same geometry but with circling.

## 3. Results

By modifying welding parameters in the ﬁrst layer as explained previously, i.e., +4 EP/EN balance, WFS 10 m/min and intensity 130 A, the shrinkage of the welding bead was effective avoided as shown in Fig. 7. This strategy of adapting process parameters in the ﬁrst layer to compensate enhanced heat sinking effect due to

With the applied welding parameters, walls between 7 and

## 11 mm thickness were obtained, depending on the geometry and

torch movement. The thickest wall was obtained for the rectangu- lar geometry without interpass dwell time. In addition, the torch

## Page 5

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Fig. 6. (a) Dimensions of tensile specimens in mm. Schematic representation of the specimens in (b) straight wall - vertical, (c) straight wall - horizontal and (d) rectangular parts.

the proximity of the initially cold substrate has also been employed previously [19] and it is something critical in WAAM of aluminium alloys with high thermal conductivity. Other authors recommend to use MIG-P transference mode in the ﬁrst layer for 2319 alloy to avoid cracking in the interface and avoid reduction of the load-bearing area [17].

microstructure (Fig. 8). Straight walls had dendritic structure and columnar grains elongated along the vertical direction whereas equiaxed grains were obtained for the rectangular geometry.

As the rectangular one is a continuous spiral without welding process interruptions, the arc never extinguishes, and as a result the part cannot cool down as much as in the straight wall geome- try, with 90 s dwell time between consecutive layers. Along this time the arc is switched off and the cumulated heat is evacuated by conduction and convection.

### 3.1. Microstructure for different deposition strategies

Each deposition geometry (rectangular or straight wall) has a different effect on heat input and therefore in the resultant

Therefore, the lack of dwell time in rectangular geometry can be associated with a decrease of the vertical component of the tem- perature gradient due to thermal conductivity through the previ- ously formed layers to the substrate, which results in equiaxed grain microstructure.

In addition, the deposition strategy (hatching or circling) also changes the heat input of the process. As during circling the torch goes backwards in each oscillation, this causes the reheating of the previously deposited metal increasing the heat input and introduc- ing more heat. On the contrary, there is a constant forward move- ment of the torch with hatching, leading to a reduction of heat input.

In this sense, dimensions of horizontal and vertical wall conﬁg- urations (Fig. 6b and c), signiﬁcantly inﬂuenced resulting microstructure. During WAAM of the horizontal straight wall, less but longer layers were employed compared to the vertical straight wall. Therefore, the arc was continuously ignited during a longer period of time for the horizontal straight wall and the part accumu- lated more heat resulting in a distinctive grain morphology and microstructure. This effect can be seen in Fig. 8. Vertical samples having more effective heat dissipation and therefore, less heat accumulation, shown larger elongated columnar grains than the ones in the horizontal direction.

Based on the analysis of the microstructure, the heat accumula- tion of each deposition strategy from the lowest to the highest is as follows: straight wall – hatching – vertical, straight wall – circling – vertical, straight wall – hatching – horizontal, straight wall – cir- cling – horizontal and lastly rectangular – hatching. As it has been explained above, because of the lack of dwell time in the rectangu- lar geometry, the vertical temperature gradient through the previ- ously deposited layers will be reduced, favouring the generation of ﬁne equiaxed grains.

Fig. 7. Shrinkage of the ﬁrst welding bead avoided in by parameter adjustment in 2319 specimen manufactured by WAAM.

## Page 6

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Fig. 8. Microstructure micrographs of each deposition strategy in as-built condition. (1) Straight geometry with Hatching deposition geometry to obtain vertical tensile specimens, (2) Straight geometry with Circling deposition strategy to obtain vertical tensile specimens, (3) Straight geometry with Hatching deposition strategy to obtain horizontal tensile specimens, (4) Straight geometry with Circling deposition strategy to obtain horizontal tensile specimens and (5) Rectangular geometry. (a) Microstructural changes throughout the layers, (b) between layer zone and (c) within layer zone.

### 3.2. Porosity

Table 2 Deposition strategy effect in the porosity area percentage results in this study.

The use of different deposition strategies has an impact on the resultant porosity of the parts. It can be seen in the results included in Table 2 that there is a direct relationship between the heat accu- mulation with the porosity. The reported porosity percentages were determined by measuring the area percentage of pores in several micrographs.

Sample Porosity (area %) Ø Max pore (lm)

Straight wall - Hatching - Vertical 0.83 70.12 Straight wall - Circling - Vertical 0.67 60.38 Straight wall - Hatching - Horizontal 0.47 59.19 Straight wall - Circling - Horizontal 0.40 76.48 Rectangular 0.84 92.30

## Page 7

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

It is worth mentioning that the deposition strategies with most reduced heat accumulation had higher porosity values, and this gradually reduces as the heat accumulation is increased, except for the rectangular process, which has the highest porosity once again (Table 2). However, all the results are below 1 % and the greatest pore is smaller than 100 lm in diameter (Fig. 9).

175 C (left hand side in Fig. 10) are clearly higher than those of treated at 190 C (right hand side in Fig. 10). On the contrary, the deposition strategy and geometry did not clearly affect the hardness.

### 3.4. Tensile test

### 3.3. Hardness

Mechanical properties obtained from tensile test samples machined from WAAM walls treated at different aging conditions are included in Table 3. From these data, one can conclude that the deposition geometry directly affected the mechanical proper- ties. Straight wall samples shown null ductility in vertical direction after short (3–6 h) and low temperature (175 C) aging treatments. Therefore, one can conclude that this short heat treatment is not able to dissolve the phases precipitated in the grain boundaries (Fig. 11), which in fact are bigger in size than in as-built state. The combination of this phase along grain boundaries with the

Different heat treatments have been applied to 2319 WAAM walls built with different deposition strategies and geometries to analyse the evolution of the hardness (Fig. 10).

As it can be seen, there is an evident effect of aging temperature in the hardness of the samples. Samples aged at 175 C had a hard- ness between 138 and 152 HV (Fig. 10 left), whereas samples trea- ted at 190 C shown lower hardness values from 130 to 143 HV (Fig. 10 right). Anyway, average values of the samples treated at

Fig. 9. Porosity micrographs of the different deposition strategies: (a) Hatching - Vertical, (b) Circling - Vertical, (c) Hatching - Horizontal, (d) Circling - Horizontal and (e) Rectangular.

Fig. 10. Microhardness evolution along aging time at 175 C (left) and 190 C (right).

## Page 8

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Table 3 Mechanical properties obtained in this study.

Sample PWHT Extraction Yield Stress Tensile Strength Elongation

Rp0.2 (MPa) Rm (MPa) e %

| Rectangular | Hatching | 175 | C | – | 3 | h | Vertical | 272 | ± | 1 | 386 | ± | 6 | 5.60 | ± | 0.1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  | Horizontal | 283 | ± | 1 | 452 | ± | 3 | 15.25 |  | ± 2.7 |
|  |  | 175 | C | – | 6 | h | Vertical | 306 | ± | 4 | 396 | ± | 15 | 3.59 | ± | 1.1 |
|  |  |  |  |  |  |  | Horizontal | 303 | ± | 3 | 434 | ± | 3 | 10.16 |  | ± 1.1 |
|  |  | 190 | C | – | 18 | h | Vertical | 319 | ± | 2 | 414 | ± | 2 | 4.15 | ± | 0.4 |
|  |  |  |  |  |  |  | Horizontal | 322 | ± | 5 | 439 | ± | 4 | 9.41 | ± | 0.2 |
|  |  | 190 | C | – | 26 | h | Vertical | 321 | ± | 2 | 443 | ± | 10 | 6.12 | ± | 2.3 |
|  |  |  |  |  |  |  | Horizontal | 324 | ± | 3 | 452 | ± | 1 | 8.93 | ± | 0.8 |
| Straight | wall Hatching | 175 | C | – | 3 | h | Vertical | 0 |  |  | 163 | ± | 13 | 0.00 |  |  |
|  |  |  |  |  |  |  | Horizontal | 287 | ± | 4 | 459 | ± | 14 | 18.36 |  | ± 0.8 |
|  |  | 175 | C | – | 6 | h | Vertical | 0 |  |  | 251 | ± | 65 | 0.08 | ± | 0.1 |
|  |  |  |  |  |  |  | Horizontal | 332 | ± | 8 | 470 | ± | 18 | 9.10 | ± | 2.1 |
|  |  | 190 | C | – | 26 | h | Vertical | 304 | ± | 2 | 405 | ± | 18 | 3.09 | ± | 1.1 |
|  |  |  |  |  |  |  | Horizontal | 321 | ± | 8 | 445 | ± | 5 | 8.44 | ± | 0.8 |
| Straight | wall Circling | 175 | C | – | 3 | h | Vertical | 0 |  |  | 131 | ± | 14 | 0.00 |  |  |
|  |  |  |  |  |  |  | Horizontal | 317 | ± | 10 | 463 | ± | 11 | 14.55 |  | ± 1.3 |
|  |  | 175 | C | – | 6 | h | Vertical | 0 |  |  | 150 | ± | 16 | 0.00 |  |  |
|  |  |  |  |  |  |  | Horizontal | 300 | ± | 8 | 436 | ± | 30 | 7.83 | ± | 2.9 |
|  |  | 190 | C | – | 26 | h | Vertical | 298 | ± | 1 | 415 | ± | 10 | 5.45 | ± | 1.5 |
|  |  |  |  |  |  |  | Horizontal | 322 | ± | 8 | 446 | ± | 5 | 8.38 | ± | 0.8 |

Fig. 11. Microstructure and phase analysis of specimens through heat treatments for straight wall geometry.

columnar grain structure in vertical direction leads to a premature fracture without reaching plastic deformation.

ing conditions led to ﬁne and equiaxed grains in as-built state (Fig. 8). Samples with these microstructures gave rise to acceptable mechanical properties even when short and low temperature aging treatments were applied. However, a better balance and isotropy was reached for the long and high thermal treatment.

On the contrary, for 26 h at 190 C, the original phases in the grain boundaries are almost dissolved and the ones remaining are smaller in size and spherical in shape, not limiting elongation results. The strength and elongation of the rectangular geometry – hatching, are signiﬁcantly higher in comparison with straight walls (up to 4 % higher for yield stress and 5 % for ultimate tensile strength). Moreover, for this particular condition, it is remarkable the fact that there are no differences in yield stress and tensile strength between vertical and horizontal orientations, meaning that strength is very isotropic. Note that this WAAM manufactur-

## 4. Discussion

In this study the inﬂuence of both deposition strategy (geome- try, interpass dwell time and torch movement) and thermal treat- ment for different 2319 WAAM geometries has been investigated.

## Page 9

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Fig. 12. Microstructure before and after heat treatment.

The mechanical properties obtained in this work, are higher than the ones reported in the bibliography for 2319 alloy [7 9 14

## 26 29 24]. These previous works have associated limited mechan-

ical properties and high anisotropy to the following factors: poros- ity, microstructure and heat treatment or precipitation state.

highlighted that segregations resulting from dendritic solidiﬁca- tion structures were homogenized after thermal treatment and the grains looked cleaner in comparison with the as-built state (Fig. 12).

As Ayarkwa et al. [27] reported, columnar grains results from a unidirectional oriented heat ﬂux during heat transfer from a melt into a cooler solid. Since straight walls shown columnar grains pro- nounced vertical thermal gradients in the part will explain the preferential growth of grains along this direction. Conversely, the coarse equiaxed grain structure in rectangular geometry would be the result of low temperature gradient and slower cooling rate due to a higher heat accumulation. It is more than clear looking at Table 3 that samples with these equiaxed grains shown more bal- anced mechanical properties and reduced anisotropy after proper aging thermal treatment.

Regarding porosity, different porosity levels have been reported for this alloy by several authors. Zhang et al. [14] reported porosity up to 0.98 % even for the best welding condition (CMT-PADV), whilst Cong et al. [8] stated that no pores greater than 10 lm in diameter were found in a 15 mm representative section of part, 100 mm in length, manufactured with CMT-PADV arc mode, how- ever, no area percentage porosity was given. As for Fang et al. [24], porosity was measured by tomography and a porosity volume of 0.46 mm3 was obtained. The inﬂuence of CMT variant or arc mode in reducing porosity has been deeply investigated [8] for this alloy. Moreover, the effect of shielding gas ﬂow rate [25] and wire surface quality [15] has been studied for Al-Mg alloys. In this study, recommended CMT- PADV mode and high ﬂow rates of 30 L/min have been employed and resulting porosity was efﬁciently reduced to less than 1 %. Moreover, the part with higher porosity (0.84 area %) is the one with greatest mechanical properties and the lowest anisotropy. Many authors have considered that if pores are aligned and con- centrated in interlayer regions, this can reduce and limit the plastic strain capability. Therefore, the reduced ductility determined in samples machined along vertical orientation has been usually linked with this aligned porosity issue in aluminium WAAM parts [18]. Aligned pores reduce the effective area and ease stress con- centration and crack growing in this region. In this regard, porosity observed in current work was randomly distributed (Fig. 9) and therefore, this ductility limiting factor can be discarded.

In terms of thermal treatment, the effect of aging temperature and time is evident from the data shown in Table 3. From this study, it is concluded that longer aging times result in an increase in the mechanical properties as compared to work performed on single bead width walls by Gu et al. [7].

These authors [29 7], used a short artiﬁcial aging treatment keeping the samples at 175 C for 3 h after solution treatment at 535 C during 90 min. As for Ayarkwa et al. [29] used for the same 2319 alloy, an alternative thermal treatment consisting of 12 h aging time at 171 C with stepped heating. In this case the solution temperature and time were similar. In the current work, compara- ble short and long heat treatments at 175 C and 190 C, being the latest the recommended aging temperature by ASM Handbook [30], were used. The comparison, has enabled to conclude on the effect of the thermal treatment on 2319 WAAM samples manufac- tured with the same welding parameters. From these results, it has been observed, that long aging times and 190 C temperature have a beneﬁcial effect on anisotropy reduction, increasing both strength and ductility.

On the other hand, the microstructural characterisation has demonstrated that resulting microstructure greatly depends on the deposition strategy and geometry. The rectangular geometry deposited by hatching, had equiaxed grains that did not change their size between layers, therefore it was concluded that this sam- ple had a uniform microstructure along its height. The straight wall geometry however, had a dendritic microstructure, with columnar grains in the interlayer zone, irrespectively of the length and the torch movement (hatching or circling). As explained before, the columnar nature of the microstructure was enhanced in shorter straight WAAM wall (vertical). Results have shown that the solu- tion and aging heat treatment did not change the microstructure, in terms of neither grain size nor morphology. In this sense, colum- nar and vertically elongated grains obtained in straight wall sam- ples kept their shape after full aging treatment. It must be

Microhardness and tensile test results demonstrated a direct relationship between hardness and elongation capability in the vertical direction against aging time and temperature. Short pre- cipitation times lead to high hardness and low or null elongation.

For straight wall geometry, heat treatment further affected the mechanical properties in comparison with rectangular geometry. Short precipitation times during the aging phase led to premature fracture during the tensile test, without reaching plastic deforma- tion or yield stress, while rectangular geometry shown better mechanical properties. In this case, the anisotropy after 175 C aging temperature was greater than the one obtained with 190 C (Table 4). On the other hand, for straight wall geometry

## Page 10

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

Table 4 Anisotropy percentage in the tensile test results.

Sample Artiﬁcial aging Anisotropy (%)

Yield stress Tensile strength Elongation

Rectangular

175 C – 3 h 4 % 17 % 173 % 175 C – 6 h 1 % 10 % 183 % 190 C – 18 h 1 % 6 % 127 % 190 C – 26 h 1 % 2 % 46 % Straight wall

Hatching

190 C – 26 h 6 % 10 % 173 %

Hatching

Straight wall

190 C – 26 h 8 % 7 % 54 %

Circling

and even with high aging temperature (190 C) and long times (26 h), a higher anisotropy was obtained compared to rectangular geometry.

 Aging heat treatment with 190 C temperature and 26 h is rec-

ommended to guarantee low anisotropy and therefore, this aging thermal treatment in combination with deposition strate- gies causing equiaxed grains must be employed in order to ensure the best balance of mechanical properties and isotropy

Overall, the best mechanical properties were obtained with 190 C during 26 h aging treatment in the microstructures that had equiaxed grains, that is, in rectangular shape walls without interpass dwell time.

CRediT authorship contribution statement

Ayarkwa et al. [29], have previously investigated the effect of deposition strategy on mechanical properties with these 2319 alloy. In this case, they compared oscillation and parallel material deposition strategies for thick WAAM walls. They reported a columnar and equiaxed grain structure in the wall deposited by parallel movement while the grains where fully equiaxed with the oscillation strategy. This was associated with an enhanced iso- tropy of the properties. In the same work, mechanical property data are compared with single bead thin walls produced by Gu et al. [7], and apparently mechanical properties of this thinner walls were much higher. However, as explained before, these authors used a different thermal treatment, and therefore, data are not directly comparable.

Maider Arana: Investigation, Data curation, Writing – original draft. Eneko Ukar: Validation, Supervision. Iker Rodriguez: Inves- tigation, Methodology. David Aguilar: Investigation, Methodology. Pedro Álvarez: Supervision, Writing – review & editing.

Declaration of Competing Interest

The authors declare the following ﬁnancial interests/personal relationships which may be considered as potential competing interests: Pedro Alvarez reports ﬁnancial support was provided by Spain Ministry of Science and Innovation. Pedro Alvarez reports ﬁnancial support was provided by European Commission.

The inﬂuence of arc mode and building geometry (block struc- ture and thin wall) in porosity and hardness has also been studied by Cong et al. [28], where the following conclusions were obtained. Porosity was highly affected by the geometry used, since block structures obtained a lower porosity percentage for both CMT-P and CMT-ADV studied arc modes. Additionally, advanced arc mode further reduced the percentage compared to the pulsed arc mode. Hardness, on the other hand, not a signiﬁcant difference was observed between both arc modes but block samples achieved overall higher HV values. They did not report tensile test mechan- ical properties.

Acknowledgment

This research was supported by the Ministry of Science and inno- vation of the Spain Government through the programm ‘‘Ayudas Destinadas a Centros Technológicos de Excelencia CERVERA Año 2019” from CDTI (Centro para el Desarrollo Tecnológico Industrial) in the frame of the CEFAM project, grant CER-20191005 and has received funding from the European Union’s Horizon 2020 research and innovation programme under grant agreement No 862617.

## 5. Conclusions

Data availability statement

In this study, high mechanical properties were obtained, greater than the bibliography, with low anisotropy for particular WAAM manufacturing conditions of 2319 aluminium alloy. The inﬂuence of deposition geometry, deposition strategy and heat treatment has been investigated. The following conclusions are drawn from the obtained results:

Data available on request due to restrictions. The data pre- sented in this study are available from the corresponding author.

References

[1] D. Ding, Z. Pan, D. Cuiuri, H. Li, Wire-feed additive manufacturing of metal

components: technologies, developments and future interests, Int. J. Adv. Manuf. Technol. 81 (1) (2015) 465–481, https://doi.org/10.1007/s00170-015- 7077-3. [2] S.W. Williams, F. Martina, A.C. Addison, J. Ding, G. Pardal, P. Colegrove, Wire arc

 Porosity below 1 % with dimensions below 100 lm in diameter

that were achieved with premium quality 2319 wire and CMT- PADV gave rise to good mechanical properties (yield stress 324 MPa, tensile strength 452 MPa and elongation 8 %) after proper thermal treatment in samples with equiaxed grains. These properties overcome the standard speciﬁcations requested for equivalent wrought 2219-T6 plates.  Rectangular geometry without interlayer dwell time led to opti-

additive manufacturing, Mater. Sci. Technol. 32 (7) (2016) 641–647, https:// doi.org/10.1179/1743284715Y.0000000073. [3] D. Jafari, T.H.J. Vaneker, I. Gibson, Wire and arc additive manufacturing:

Opportunities and challenges to control the quality and accuracy of manufactured parts, Mater. Des. 202 (2021) 109471, https://doi.org/10.1016/ j.matdes.2021.109471. [4] M. Filomeno, S. Williams, Wire + arc additive manufacturing vs. traditional

mum temperature gradient and ensured a uniformly distributed equiaxied microstructure along the height of the WAAM part.

machining from solid: a cost comparison, 2015. [Online]. Available: http:// waammat.com/documents/waam-vs-machining-from-solid-a-cost- comparison.

## Page 11

M. Arana, E. Ukar, I. Rodriguez et al. Materials & Design 221 (2022) 110974

[5] A.C.M. Bekker, J.C. Verlinden, G. Galimberti, Challenges in assessing the

manufactured Al alloy, Addit. Manuf. 34 (2020) 101370, https://doi.org/ 10.1016/j.addma.2020.101370. [18] C. Zhang, Y. Li, M. Gao, X. Zeng, Wire arc additive manufacturing of Al-6Mg

sustainability of wire+ arc additive manufacturing for large structures, 2016 International Solid Freeform Fabrication Symposium, 2016. [6] J. Allen, An Investigation into the Comparative Costs of Additive Manufacture

alloy using variable polarity cold metal transfer arc as power source, Mater. Sci. Eng. 711 (2018) 415–423, https://doi.org/10.1016/j.msea.2017.11.084. [19] M. Gierth, P. Henckell, Y. Ali, J. Scholl, J.P. Bergmann, Wire Arc Additive

vs. Machine from Solid for Aero Engine Parts, Cost Eff. Manuf. via Net-Shape Process., pp. 17-1-17–10, 2006, [Online]. Available: http://oai.dtic.mil/oai/oai? verb=getRecord&metadataPreﬁx=html&identiﬁer=ADA521730. [7] J. Gu, J. Ding, S.W. Williams, H. Gu, J. Bai, Y. Zhai, P. Ma, The strengthening

Manufacturing (WAAM) of Aluminum Alloy AlMg5Mn with Energy-Reduced Gas Metal Arc Welding (GMAW), vol. li, 2020. [20] M. Arana, E. Ukar, I. Rodriguez, A. Iturrioz, P. Alvarez, Strategies to Reduce

effect of inter-layer cold working and post-deposition heat treatment on the additively manufactured Al-6.3Cu alloy, Mater. Sci. Eng. A 651 (2016) 18–26, https://doi.org/10.1016/j.msea.2015.10.101. [8] B. Cong, J. Ding, S. Williams, Effect of arc mode in cold metal transfer process

Porosity in Al-Mg WAAM Parts and Their Impact on Mechanical Properties, Metals (Basel) 11 (3) (Mar. 2021) 524, https://doi.org/10.3390/met11030524. [21] X. Fang, L. Zhang, H. Li, C. Li, K. Huang, B. Lu, Microstructure evolution and

on porosity of additively manufactured Al-6.3%Cu alloy, Int. J. Adv. Manuf. Technol., vol. 76, no. 9–12, pp. 1593–1606, 2014, doi: DOI 10.1007/s00170- 014-6346-x. [9] J.Y. Bai, C.L. Yang, S.B. Lin, B.L. Dong, C.L. Fan, Mechanical properties of 2219-Al

mechanical behavior of 2219 aluminum alloys additively fabricated by the cold metal transfer process, Materials (Basel)., 11(5), 2018, doi: 10.3390/ma11050812. [22] J. Gu, et al., The Inﬂuence of Wire Properties on the Quality and Performance of

components produced by additive manufacturing with TIG, Int. J. Adv. Manuf. Technol. 86 (1–4) (Sep. 2016) 479–485, https://doi.org/10.1007/s00170-015- 8168-x. [10] M.M. Tawﬁk, M.M. Nemat-Alla, M.M. Dewidar, Enhancing the properties of

Wire + Arc Additive Manufactured Aluminium Parts, 1081, pp. 210–214, 2015, doi: 10.4028/www.scientiﬁc.net/AMR.1081.210. [23] J. Gu, J. Ding, S.W. Williams, H. Gu, P. Ma, Y. Zhai, The effect of inter-layer cold

working and post-deposition heat treatment on porosity in additively manufactured aluminum alloys, J. Mater. Process. Technol. 230 (2016) 26– 34, https://doi.org/10.1016/j.jmatprotec.2015.11.006. [24] X. Fang, L. Zhang, G. Chen, K.e. Huang, F. Xue, L. Wang, J. Zhao, B. Lu,

aluminum alloys fabricated using wire + arc additive manufacturing technique

- A review, J. Mater. Res. Technol. 13 (2021) 754–768, https://doi.org/10.1016/

j.jmrt.2021.04.076. [11] G. Mathers, The welding of aluminium and its alloys, vol. 177, no. 4508. 2002. [12] N. Rodriguez, L. Vázquez, I. Huarte, E. Arruti, I. Tabernero, P. Alvarez, Wire and

Microstructure evolution of wire-arc additively manufactured 2319 aluminum alloy with interlayer hammering, Mater. Sci. Eng. A 800 (2021) 140168, https://doi.org/10.1016/j.msea.2020.140168. [25] A.H. Committee, Heat Treating of aluminium alloys, ASM Handb. 4 (17) (2016)

arc additive manufacturing: a comparison between CMT and TopTIG processes applied to stainless steel, Weld. World 62 (5) (2018) 1083–1096, https://doi. org/10.1007/s40194-018-0606-6. [13] ‘‘Fronius International GmbH.” https://www.fronius.com/en (accessed May 08,

841–879, https://doi.org/10.1361/asmhba0001205. [26] R. Sun et al., Microstructure, residual stress and tensile properties of Wire Arc

2018). [14] X. Fang, L. Zhang, H. Li, C. Li, K. Huang, B. Lu, Microstructure evolution and

Additive Manufactured 2319 aluminum alloy with Laser Shock Peening, J. Alloys Compd. (2018), https://doi.org/10.1016/j.jallcom.2018.02.353. [27] K. Frimpong Ayarkwa, Z. Pinter, E. Eimer, S. Williams, J. Ding, Effect of the

mechanical behavior of 2219 aluminum alloys additively fabricated by the cold metal transfer process, Materials (Basel)., 11(5), pp. 812–824, 2018, doi: 10.3390/ma11050812. [15] E.M. Ryan, T.J. Sabin, J.F. Watts, M.J. Whiting, The inﬂuence of build parameters

deposition strategy on Al - Cu alloy wire + arc additive manufacture, 1(1), pp. 28–34, 2021. [28] B. Cong, Z. Qi, B. Qi, H. Sun, G. Zhao, J. Ding, A Comparative Study of Additively

Manufactured Thin Wall and Block Structure with Al-6.3%Cu Alloy Using Cold Metal Transfer Process, Appl. Sci. 7 (3) (2017) 275, https://doi.org/10.3390/ app7030275. [29] K. Frimpong Ayarkwa, Z. Pinter, E. Eimer, S. Williams, J. Ding, W. Suder, Effect

and wire batch on porosity of wire and arc additive manufactured aluminium alloy 2319, J. Mater. Process. Technol. 262 (2018) 577–584, https://doi.org/ 10.1016/j.jmatprotec.2018.07.030. [16] J.R. Hönnige, P.A. Colegrove, S. Ganguly, E. Eimer, S. Kabra, S. Williams, Control

of residual stress and distortion in aluminium wire + arc additive manufacture with rolling, Addit. Manuf. 22 (2018) 775–783, https://doi.org/10.1016/j. addma.2018.06.015. [17] J. Gu, S. Yang, M. Gao, J. Bai, K. Liu, Inﬂuence of deposition strategy of structural

of the deposition strategy on Al - Cu alloy wire + arc additive manufacture, SVR-Mater. Sci. Eng. Technol. 1 (1) (2021) 28–34. [30] A.H. Committee, Heat Treating of aluminium alloys, ASM Handbook 4 (17)

(1991) 841–879.

interface on microstructures and mechanical properties of additively