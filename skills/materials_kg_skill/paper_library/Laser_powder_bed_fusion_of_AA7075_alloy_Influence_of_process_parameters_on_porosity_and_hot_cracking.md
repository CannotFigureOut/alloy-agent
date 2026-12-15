## Page 1

Additive Manufacturing 35 (2020) 101270

Contents lists available at ScienceDirect

Additive Manufacturing

journal homepage: www.elsevier.com/locate/addma

Research Paper

Laser powder bed fusion of AA7075 alloy: Inﬂuence of process parameters on porosity and hot cracking

T

Wojciech Stopyra*, Konrad Gruber, Irina Smolina, Tomasz Kurzynowski, Bogumiła Kuźnicka

Wrocław University of Science and Technology, Faculty of Mechanical Engineering, Centre for Advanced Manufacturing Technologies (CAMT/FPC), 5 Łukasiewicza st. 50- 371 Wrocław, Poland

A R T I C L E I N F O

A B S T R A C T

Laser powder bed fusion (LPBF) is an attractive technology of manufacturing high-strength aluminium alloy parts for the aircraft and automobile industries, limited by poor processability of these alloys. This work was aimed at ﬁnding the process window for the LPBF manufacturing of defect-free components of AA7075 alloy. Optimization of the parameters was performed at each stage of the multi-stage research, i.e. for single tracks, thin walls and volumetric specimens. At each stage, the relation between LPBF parameters and defect formation with a focus on hot cracking was investigated and discussed. Due to the optimization of process parameters, the density of volumetric specimens above 99 % was reached and vaporization losses of the alloying elements were signiﬁcantly reduced, but solidiﬁcation cracks could not be eliminated. It was found that solidiﬁcation cracks were formed by the liquid ﬁlm rupture mode, mainly along columnar grain boundaries. The EDS microanalysis showed intergranular microsegregation, not only of the main alloying elements (Zn, Mg, Cu) but also of minor elements such as Si. Silicon may play a signiﬁcant role in increasing susceptibility to cracking by increasing the stability of the liquid ﬁlm. Reduction in the silicon impurity content in the AA7075 powder gives a chance to reduce susceptibility to cracking with no change of the alloy speciﬁcation.

Keywords: Hot cracking Additive manufacturing Aluminium alloys LPBF Microsegregation

## 1. Introduction

the advantages of using high strength aluminium alloys for the manu- facturing of complex parts by introducing topology optimization, thin walls and internal structures [3]. However, there is a problem that the printability of aluminium alloys is low [4] in comparison to alloys such as stainless steel 316 L, Inconel 718 or Ti6Al4V [5]. Only the near- eutectic casting alloys like AlSi12 and AlSi10Mg are relatively easy to process [6] due to the small diﬀerence between their liquidus and so- lidus temperatures in comparison to that of the 2xxx, 6xxx, and 7xxx series of wrought alloys [7]. Therefore, one of the solutions of this problem is developing new Al alloys, speciﬁcally designed for the LPBF process, mainly by an addition of silicon [8].

### 1.1. Laser powder bed fusion

Laser powder bed fusion (LPBF), often also named selective laser melting (SLM), belongs to one of the seven categories of additive manufacturing processes speciﬁed in ASTM F2792−12a. In the LPBF technology, semi-ﬁnished parts with complex geometry are fabricated by the selective melting and consolidating of metallic powder in a layer- by-layer manner using a laser beam controlled directly from a 3D CAD ﬁle.

An advantage of LPBF technology is the possibility of manufacturing customized parts without the need for part-speciﬁc tooling, dies or casting moulds. On account of these advantages, LPBF is currently a widely accepted new way of designing and producing high performance components for applications in the automotive and aerospace industry [1].

### 1.2. Processability of AA7075 alloy

Precipitation hardened wrought aluminium alloys have higher me- chanical properties than eutectic alloys, and therefore alloys such as AA6061 and AA7075, which are important in the aircraft industry, are the objects of research works focused on poor LPBF processability of these, considered as diﬃcult to weld and cast, alloys [9]. Due to properly selected ratios between the three main alloying elements (Zn, Mg and Cu), the AA7075 alloy achieves a high level of strength after

Aluminium alloys, as construction materials, are very attractive for manufacturing parts that are characterized by an excellent strength-to- weight ratio, a relatively low cost-to-speciﬁc strength ratio and corro- sion resistance [2]. The application of LPBF technology would add to

⁎ Corresponding author.

E-mail address: wojciech.stopyra@pwr.edu.pl (W. Stopyra).

https://doi.org/10.1016/j.addma.2020.101270 Received 27 November 2019; Received in revised form 17 April 2020; Accepted 19 April 2020

## Page 2

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Table 1 Physical properties of the AA7075 alloy [MatWeb-Material Property Data].

equilibrium solidus temperature of the alloy [17]. This phenomenon occurs during rapid heating of a multi-phase alloy to the solution temperature, when the time before reaching the eutectic temperature is too short for dissolving the intermetallic-phase particles [18]. The li- quid ﬁlm produced by constitutional liquation at grain boundaries in- itiates cracks under tensile stresses. Therefore, it cannot be excluded that, during the LPBF of AA7075, liquation cracking interferes with solidiﬁcation cracking. As was found by Ghaini et al. [19], liquation cracks can strongly aﬀect the initiation of solidiﬁcation cracks in the AA2024 alloy.

Density

### 2.81 g/cm3

CTE (average for 20–300 °C)

### 25.2 μm/m·°C

Speciﬁc heat capacity

### 0.96 J/g·°C

Thermal conductivity 130 W/m·K Melting range 477 – 635 °C Viscosity (in the liquid range)

### 0.4 – 0.5 mm2/s

Volumetric shrinkage

## 6 – 8 %

solutioning and peak-aging (T6). However, from the viewpoint of the processability by LPBF, the AA7075 composition and its physical properties (Table 1) are the reason for the strong tendency of the alloy to form defects during processing. These defects are due to the wide range of solidiﬁcation temperatures, which are extended by the ten- dency of microsegregation occurring [10].

### 1.4. Current status of research on high-strength aluminium alloys processed

by LPBF

Diﬃculties in processing aluminium alloys are the reason for the interest of scientists in investigating the feasibility of introducing high strength wrought aluminium alloys to the LPBF process [20]. This particularly concerns the alloy series 6xxx and 7xxx, which have a very high crack susceptibility index [16].

Galy et al. [11] classiﬁed the defects observed in the LPBF-ed parts of aluminium alloys, distinguishing four main types: porosity, hot cracking, low surface quality and anisotropy. If surface quality and anisotropy are defects dependent on process parameters, the tendency to form pores and hot cracks is strongly aﬀected by both the process parameters and the chemical composition of the alloy. The porosity of aluminium alloys can be minimized by the quality of the powder, as well as by the proper selection of the laser power and scanning speed. According to Louvis et al. [12], the phenomenon of the rapid creation of thin oxide ﬁlms on both solid and liquid surfaces must also be taken into consideration. This requires a suitably high laser power and scanning speed to be selected due to the high thermal conductivity of aluminium alloys and the necessity to break the oxide ﬁlms. In the case of AA7075, the selection of process parameters must additionally con- sider the high susceptibility of the alloy to hot cracking, i.e. solidiﬁ- cation cracking and, to a lesser degree, liquation cracking.

A way to prevent the formation of cracks in these alloys during LPBF is by controlling the nucleation and growth of crystals, so that small equiaxed grains are obtained instead of columnar grains [21]. One approach to manufacturing grain-reﬁned alloys is to control the thermal gradient and solidiﬁcation velocity in order to induce the large un- dercooling required for the nucleation and growth of equiaxed grains, which is in accordance with the Hunt criterion for the columnar-to- equiaxed transition [22]. This demands appropriate manipulation of the LPBF process parameters. In the case of aluminium alloys, it is ex- tremely diﬃcult to obtain critical undercooling because of the high thermal conductivity of aluminium and the large liquid diﬀusivities of alloying elements. Nevertheless, it is possible that the equiaxed grains can be originated by the breakdown and fragmentation of the columnar dendrites, induced by melt movement [23] or by acoustic cavitation [24].

### 1.3. Solidiﬁcation and liquation cracking

Even though Reschetnik et al. [25] used the best experimentally determined set of process parameters (350 W / 930 mm/s) for manu- facturing the AA7075 specimens, they did not achieve a success. The specimens contained a dense network of long cracks, initiated mostly in the track fusion zone parallel to the building direction.

Cracking during solidiﬁcation is generally believed to result from the uniaxial tensile fracture of the semisolid ﬁlm at the grain bound- aries [10]. Tension in the semisolid ﬁlm is induced by volumetric shrinkage and by the thermal contraction of the semisolid and its neighbouring solids at a temperature in which the solid fraction exceeds 0.9 [13]. The AA7075 alloy has poor processability by LPBF due to its high solidiﬁcation shrinkage and high susceptibility to solidiﬁcation cracking. Eskin et al. [13] reported that solidiﬁcation shrinkage of aluminium alloys amounts from 6 to 8 vol% as opposed to ca. 3 vol% for titanium alloys and steels [14]. According to the Kou′s criterion [15], the cracking susceptibility of AA7075, measured by the maximum value of the index |dT/(dfs)1/2| at nearly fs

Martin et al. [9] succeeded in producing the AA7075 alloy by LPBF with no cracks by reducing the undercooling threshold for equiaxed grain growth with the introduction of low-energy-barrier hetero- geneous nucleants ahead of the solidiﬁcation front. They developed a method of “nano-functionalization” of powder with hydrogen-stabilized zirconium nanoparticles that, after decomposition at the melt, created the Al3Zr nucleant phase. However, use of hydrogen as a stabilizer is questionable due to aluminium alloys being susceptible to hydrogen embrittlement. Moreover, the much lower solubility of hydrogen in solid than in liquid aluminium causes the additional problem of por- osity for the fabricated parts.

1/2 ≈1 (where fs is the solid fraction and T is the temperature of the mushy zone), is higher than for the other high strength Al alloys, e.g. AA2024 and AA2219, but lower than for AA6061 [16]. During the LPBF process, rapid solidiﬁcation of the thin layers of the molten powder consists of cellular-dendritic and epitaxial growth of columnar grains [4]. This directional growth of columnar grains, proceeding across multiple build layers, creates the conditions that are conducive to solidiﬁcation cracking. Because of the slow lateral growth and the much slower bridging than the forward growth of cell-dendrites, long grain boundary channels are created that are hard for liquid feeding and which act as very sharp notches. In addition, susceptibility to cracking is increased by interdendritic mi- crosegregation of alloying elements, which results in constitutional undercooling [10].

Qi et al. [26] focused on investigating the eﬀect of scanning speed and defocusing distance on the melting mode transition and cracking in LPBF of the AA7050 powder using a 200 W laser power. They stated that using the optimal scanning speed can only reduce, but not elim- inate the cracks, induced by the process. By manipulating the scanning speed and defocusing distance, it is possible to change the keyhole- mode to the conduction mode of melting and to therefore inﬂuence the hot crack sensitivity of the alloy.

Another approach to preventing the forming of solidiﬁcation cracks is to preheat the base plate in order to decrease thermal gradients during LPBF and thus reduce thermal stresses and decrease under- cooling. Using high-power platform preheating at 200 °C and a set of process parameters of 500 W / 1200 mm/s, Kaufmann et al. [27] ob- tained a 99.8 % density of the AA7075 alloy, but were not able to re- duce cracking.

Liquation cracking is a consequence of constitutional liquation, i.e. non-equilibrium eutectic melting of the intermetallic-phase particles present at grain boundaries at temperatures above the eutectic tem- perature of the matrix-intermetallic phase system and below the

During the manufacturing of AA7075 alloy parts, Mertens et al. [28]

## Page 3

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

used platform preheating at 400 °C with process parameters of 270 W / 1200 mm/s, obtaining a reduction in crack formation and a change in crack morphology. However, they were not able to completely prevent cracking.

of fabricated parts when an appropriate energy density was used.

Chemical composition of the powder (Table 2) was determined using the optical emission spectrometer ARL 4460. Particle size dis- tribution (PSD) was determined using sieve analysis according to EN 24497. The 10th, 50th and 90th weight percentiles of the diﬀerent size particles were D10 ≤39.0 μm, D50 ≤57.0 μm, and D90 ≤85.0 μm, with the low span value of 0.8 deﬁned as (D90 – D10)/D50.

Uddin et al. [29] used 500 °C preheating in combination with parameters: 400 W / 1400 mm/s, obtaining a result in the form of crack-free cubic specimens of the Al6061 alloy. Judging by the presence of divorced eutectic particles in the as-built microstructure, a dis- advantage of this method, which is a result of non-equilibrium melting, can be the inability to achieve elongations of over 5 % in the aging condition.

The Hall Flowmeter Funnel - Copley (Type Upright & Stand) and Mitutoyo Absolute Digimatic Heightgage were used to measure angles of repose (ASTM B213) and apparent density of the powder (ASTM B212). Before the process, the virgin powder was dried at 350 °C for 120 h inside the process chamber. After drying, the powder was char- acterised by low angles of repose of 30 to 40°, meeting the criterion of freely ﬂowing powders [34]. The determined apparent density of 1.23 g/cm3 constituted 44 % of the solid material density, which is con- tained within the range of 40–60 % that is typical for the gas-atomised powders, as is reported in review paper [35]. Considering the ﬁndings for the IN738LC alloy presented in paper [36], the determined powder characteristics were acknowledged as acceptable from the viewpoint of their ﬂowability and the fact that there was no inﬂuence on cracking susceptibility.

The above-presented results demonstrate that ﬁnding the optimal LPBF process parameters for the manufacturing of pore-free and crack- free parts of AA6061 and AA7075 alloys is a very diﬃcult task. As is stressed in the subject literature, the reason for this is the insuﬃcient understanding of the behaviour of these alloys during LPBF fabrication and also the insuﬃcient identiﬁcation of the processing parameters that are responsible for hot crack formation.

The presented work aimed to ﬁnd the process window for the pro- duction of defect-free components of the high-strength AA7075 alloy. Selection of the parameters was made at each stage of the multi-stage experiment, i.e. for single tracks, thin walls, and for volumetric speci- mens. In addition, the relation between the process parameters and defect formation was investigated, with a focus on hot cracking. It was assumed that the obtained results would broaden the knowledge about defects, and in particular the hot cracks created during the LPBF fab- rication of AA7075, and also explain whether hot isostatic pressing (HIP) can be used to reduce defects and to heal cracks.

### 2.2. Fabrication of specimens

Specimens with various geometries were produced using the LPBF Realizer II 250 (MPC-HEK) system equipped with a 400 W pulsed Ytterbium ﬁbre laser with a focused beam diameter of 200 μm. High- purity argon was used as the protective atmosphere.

Taking into account poor processability of the AA7075 powder and strong dependence of quality (including dimensional accuracy) of the ﬁnal product on quality of each single track and each single layer [37], optimum process parameters were selected for individual steps, i.e. for single tracks, thin walls and volumetric specimens. At each stage, the process stability was evaluated, as well as the strength of inﬂuence of individual process parameters on the alloy behaviour in the course of the process. Course of the gradual selection of various LPBF process variables aimed at determining the optimum set of process parameters is shown in Table 3.

## 2. Materials and methods

### 2.1. Aluminium 7075 powder

The quality of parts manufactured by LPBF is signiﬁcantly inﬂu- enced by the characteristics of alloy powder as a feedstock material. These characteristics include chemical composition, shape, size dis- tribution, surface morphology, and the fraction of internal pores [30]. The quality of the powder determines its ﬂowability and apparent density [31].

The multi-stage investigations included:

In the presented research, the commercially available gas-atomised AA7075 powder, supplied by KAMB Import-Export, was used, with the particle shape qualiﬁed, according to ASTM B243-11, as nodular (Fig. 1a) with an aspect ratio from 1 to 4, surface satellite defects and internal porosity (Fig. 1b). This morphology negatively aﬀects ﬂow- ability and packing density [7]. Nevertheless, Reschetnik et al. [25], Kaufmann et al. [27], Montero Sistiaga et al. [32], Aboulkhair et al. [33], while employing in their research the AA7075 and AlSi10Mg gas- atomised powders with non-spherical particles, achieved a high density

- Trial melting of substrate in the form of single tracks on the surface of

the hot-rolled plate of the alloy AA7075-T6 (165 HV0.5). The plate was 8 mm thick, a laser power of 200 W and 400 W was used, and various scanning speeds set by a combination of the point distances and varying exposure time of one point, were adopted. The cross sections of the tracks were examined and correlated with the process parameters.

- Trial

manufacturing of thin walls at various sets of process

Fig. 1. Backscattered Electron Detector (BSD) images of AA7075 powder: (a) globular particles with large amounts of satellites on their surfaces; (b) internal gas pores on the cross-sections of some particles. The aspect ratios of selected particles are given in brackets.

## Page 4

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Table 2 Chemical composition of AA7075 (AlZn5.5MgCu) powder in wt.%.

Element Al Zn Mg Cu Cr Mn Si Fe

Powder Bal. 5.54 2.40 1.56 0.25 0.26 0.4 0.11 ISO 209−1 Bal. 5.1−6.1 2.1−2.9 1.2−2.0 0.18−0.28 max 0.30 max 0.40 max 0.50

parameters, where laser power and scanning speed set by a com- bination of point distances 20, 40, 60 and 80 μm and varying ex- posure time of one point (20–420 μs) were accepted as variables. The walls were built on the plate of the AA7075 alloy with a single track that outlined a square of 7 mm × 7 mm to the height of 5 mm. The layer of melted powder was 50 μm thick. The quality of the walls was evaluated by: determining their thickness measured by width of the last (top) track, and visual, microscopic evaluation of their side surface quality. The variants showing an irregular width of tracks or their discontinuities and side surfaces with “balling eﬀect”, overlaps and stuck-on agglomerates of powder particle were re- jected.

specimens additionally densiﬁed by HIP. The HIP process was con- ducted under conditions: 450 °C / 2 h / 100 MPa, and cooling to 400 °C / 2 h / 50 MPa.

### 2.3. Examination methods

Microstructure examinations were carried-out on the longitudinal and transverse sections of all the variants of the specimens except thin walls, i.e. single tracks, cuboid-shaped and tensile specimens. The sec- tions were ground with carborundum papers (down to 2000 grit), then polished with suspension of alumina particles (0.025 μm). The polished surfaces were cleaned in a supersonic washer in order to remove re- siduals in pores and cracks and then etched with the Kroll’s reagent. The optical microscope Olympus LEXT OLS4000 and the scanning electron microscope Zeiss EVO MA25, equipped with an EDS analysis system, were used for microstructure and crack surface examination, as well as for chemical microanalysis.

Because of unsatisfactory results, i.e. obtaining too thick walls in relation to the focused beam diameter, the series of tests was repeated - delaying the scanning of each subsequent thin-walled specimen by 1.5 s. The distance between neighbouring specimens was 10 mm.

- Multivariant trial manufacturing of volumetric specimens of 10 mm × 8

mm × 5 mm at variable parameters: hatch spacing, scanning speed, negative defocus distance, scanning strategy and the parameter values selected in the previous tests, i.e. a laser power of 200 W and a scan delay (SD) of 1.5 s. The focal oﬀset distance was set by a change of lens position, resulting in a shift of the laser focus in re- lation to the calibrated zero-plane of the system. A negative shift describes the displacement of focus below the build plane.

Wall thickness was determined by width measurements of the last track in top view of the specimens left on the base plate, with the digital microscope Keyence VHX-600. The wall thickness representative for a single specimen (composed of four walls) was calculated as the average of thickness measurements of each wall. After removing the specimens from the platform, quality of their side surfaces was evaluated with use of the same digital microscope.

The relative density of the rectangular specimens was assessed by computer analysis of binarized images obtained for the metallographic xy sections. The percentage of pixels falling on the pores and cracks was determined. Thus, relative density in this paper was calculated as the diﬀerence between 100 % and the percentage of pores and cracks, which made it possible for it be referred to the results quoted in the references, where density was determined by the Archimedes method [38].

In order to determine the inﬂuence of the scanning strategy on the porosity and hot cracking, four variants of scanning strategy were used: alternating (S1), double scanning (DS), 2.5 mm wide stripes alongside (SS2), and chessboard (SS3) with the ﬁeld size of 2.5 mm × 2.5 mm. The specimens were prepared on support structures without preheating the base plate and with preheating it to 300 °C at the same conﬁgura- tion. Porosity was the main quality criterion of all the specimens.

The three-dimensional distribution of pores and cracks within the gauge length of the tensile specimens was detected and visualized using computed tomography. The system ZEISS METROTOM 1500 was used for the image reconstruction. Resolution of data for the AA7075 spe- cimens was 8 μm at an X-ray tube voltage of 200 kV and a current of 40 μA.

- Tensile tests with the use of cylindrical specimens with a diameter of

## 4 mm on the gauge length of 20 mm, manufactured using the

parameter sets selected at the previous stages. The tensile specimens were built with the tension axis parallel to the build direction. The tensile tests were carried-out on as-built specimens and on the

The static tensile tests were performed on an Instron 3384 testing machine. A Zwick Roell tester was used for the hardness measurements.

Table 3 Comparison of ﬁxed and variable LPBF process parameters for manufacture of the specimens used at individual stages of the research.

Parameter Single track Thin walls Volumetric specimens Tensile specimens

Set value Laser power (P) [W] 200; 400 200; 400 200 200 Point distance (s) [μm] 20; 80; 160

## 20 – 80

## 20 – 40

20 Point exposure time (t) [μs] 10; 20; 80

## 10 – 420

## 20 – 420

100 Scan delay [s]

## 0 – 2

1.5 1.5 Layer thickness (l) [μm] 50 50 50 Hatch distance (h) [μm] 100 – 160 140 Defocusing distance (ΔF) [mm] −4 – 0 −3.5 Base plate preheat [°C] none; 300 none Scanning strategy; single scanning SS, double single scanning DS SS1, DS, SS2, SS3 SS3

| Scanning | speed | (v | = s/t) | [mm/s] |  |  | 250; | 8000 |  | 47.6 | – 8000 |  | 47.6 |  | – 2000 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Linear | energy | density | (EL | = | P/v) | [J/mm] | 0.025; | 0.8; | 1.6 | 0.025 | – | 8.4 | 0.1 | – | 4.2 | 1.0 |
| Vol. | en. density | (EV | = P/(v∙l∙h)) |  |  | [J/mm3] |  |  |  |  |  |  | 12.5 |  | – 840 | 143 |

## Page 5

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Table 4 Results of the scan single track melting test.

No. Laser power Point exposure time t Point distance s

Scanning speed v = s/t

Energy density EL Cross-section of a track

Depth d

Width w

Ratio d/w

[W] [μs] [μm] [mm/s] [J/mm] [μm] [μm]

1 400 80 20 250 1.6 612 ± 22 451 ± 20 1.36 2 200 80 20 250 0.8

## 76 ± 56

161 ± 43 0.47 3 200 20 160 8000 0.025

## 20 ± 4

## 64 ± 7

0.31 4 200 10 80 8000 0.025

## 22 ± 1

## 66 ± 2

0.32

## 3. Results and discussion

and also by the formation of solidiﬁcation cracks when d/w = 0.69, as can be seen in Fig. 2b. Qi et al. [26] observed a similar phenomenon of unstable keyhole-mode melting in the case of AA7050, for a laser power of 200 W and a scanning speed within 250–350 mm/s, recognizing it as the transition mode between the keyhole-mode and the conduction mode of melting.

### 3.1. Single track melting of substrate

The ﬁrst step towards process optimization was single track melting of the AA7075 alloy substrate surface with various combinations of parameters. Trials of single track melting made it possible to assess both the process stability by the prevention of balling and the determination of the threshold for the keyhole-mode melting, as well as the suscept- ibility of the alloy to solidiﬁcation and liquation cracking. As was stated by King et al. [39], the melting mode can be changed from keyhole to conduction mode by a combination of laser power and scanning speed, and therefore the depth and width of melting can be controlled and the creation of defects in the form of vapour voids or insuﬃcient melting can be prevented. It results from the above that, to achieve continuous single tracks with shallow semi-circular melt pools suitable for LPBF, an optimum set of process parameters should provide melting that is mainly determined by the thermal conductivity of the material.

The presence of hot cracks in the melted zones of tracks, shown in Fig. 2a, b, conﬁrms the high sensitivity to solidiﬁcation cracking of the AA7075 alloy and its lower susceptibility to liquation cracking in par- tially melted zones. The properties of the alloy, given in Table 1, are conducive to this sensitivity. Moreover, a high cooling rate decreases the solidus temperature, favours non-equilibrium solidiﬁcation with the participation of an eutectic mixture as a result of interdendritic mi- crosegregation, and causes high thermal shrinkage strains, a high stress gradient and a lack of backﬁlling of the developing cracks [19]. As can be seen in Fig. 2, the crack path is determined by the front of the rapid growth of the columnar grains. When energy density EL is high and d/w is much higher than 0.5, the crack proceeds centrically along the line of straight contact of the rapidly growing columnar grains (Fig. 2a). At lower EL and d/w close to 0.5 (Fig. 2b), cracking occurs in the zone of the columnar to equiaxed grain transition [21].

The results of single track melting trials, obtained within the pre- sented research in the form of the cross-sectional dimensions of the tracks (Table 4), are consistent with the conclusions given by [40], i.e. both the depth and width of the melt pools, as well as their corre- sponding depth to width ratio, decrease with a diminishing energy density.

Therefore, the test results (Table 4 and Fig. 2) suggest that, in order to minimize susceptibility of the AA7075 alloy to hot cracking, con- duction in the melting mode should be increased by reducing the laser energy density, accepting 0.4 < d/w < 0.5 as a threshold.

It was found that, for a high enough energy density, the depth to width ratio of the melt pool is bigger than 0.5, which is due to the transition mode melting that is conducive to the creation of gas pores (Fig. 2a) and to hot cracking (Fig. 2a, b). A reduction of laser power from 400 W to 200 W, but at the same scanning speed of 250 mm/s, undoubtedly reduces metal vaporization. The depth to width ratio of the melt pool decreases due to the increased share of conduction in the melting mode, but this is insuﬃcient to make the melt pool stable. This is demonstrated by the diversiﬁcation of the dimensions of the melt pool for the tracks fabricated at the same process parameters (Fig. 2b, c)

### 3.2. Fabrication of thin wall specimens

Trials of thin wall fabrication are the subsequent step of the opti- misation of process parameters. In comparison to the single track melting trials, these tests bring additional information, for the assumed layer thickness, about the inﬂuence of laser power and scanning speed on the thickness and surface quality of LPBF-fabricated thin walls. The measurement results of wall thickness are shown in Fig. 3a. The

Fig. 2. Cross-sections of single tracks on the AA7075-T6 substrate fabricated with a scanning speed of 250 mm/s and laser power of: (a) 400 W, (b) and (c) 200 W. Solidiﬁcation cracks are marked with white arrows, a keyhole pore with a yellow arrow and liquation cracks with red arrows.

## Page 6

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 3. Wall thickness (average values of 4 measurements) versus laser beam velocity for various combinations of irradiation time (20–420 μs) and distance between irradiation points (20–80 μm): (a) without scan delay, (b) with scan delay of 1–2 s.

Fig. 4. Top view of two exemplary thin wall specimens qualiﬁed on the grounds of width and continuity of tracks as: (a) good quality, and (b) bad quality. Thickness of each wall was measured by the distance between two white lines drawn along the whole track length. The arrow indicate cracks perpendicular to the tracks.

methods of measurement and continuity evaluation of the tracks are shown in Fig. 4. As can be seen in Fig. 3a, wall thickness decreases along with the laser power - drastically when scanning speed increases over 200 mm/s, especially in the case of using short (< 100 μs) laser irradiation times and a short (20 μm) distance between irradiation points. Nevertheless, the smallest thickness of the selected walls was twice as large as the laser spot size and as the hot cracks parallel to the

build direction (perpendicular to the scanning direction) that occurred in the walls (arrows in Fig. 4). This was caused by a drop of heat transfer eﬀectiveness from the molten pool into the substrate as the subsequent layers were built, which was demonstrated by increasing size of the melt pool [5]. Thus, to increase the conductive heat loss by the substrate, a time delay was used between scanning the successive specimens. Usage of a 1–2 s delay gave the additional eﬀect of a

## Page 7

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

signiﬁcant reduction of the wall thickness, especially for 200 W laser power (see Fig. 3b), but did not eliminate hot cracks completely. This means that the used scan delay did not aﬀect the hot cracking directly, i.e. no simple correlation existed between them and the two factors determining crack initiation: residual stresses and solidiﬁcation beha- viour of this alloy.

(Fig. 6a), which results in their signiﬁcant vaporization during laser melting. This can aﬀect both the porosity and chemical composition of the alloy. A control chemical analysis of the volumetric specimens, fabricated at 200 W and 400 W, but with the same linear energy den- sity, showed a signiﬁcant loss of Zn and Mg, especially of Zn at the higher laser power (Fig. 6b). Comparison of these results with those reported by Kaufmann et al. [27], Martin et al. [9], and Wang et al. [42] suggests that vaporization of these elements is decidedly aﬀected by laser power and, to a lesser degree, by scanning speed. This conclusion is consistent with the results of the numerical parametric study for the AA6061 alloy [43]. A spectral analysis of the AA7075 specimens manufactured with a laser power of 200 W showed about a 23 % loss of Zn and about a 14 % loss of Mg. Increasing the laser power to 400–500 W resulted in about a 30 % loss of Zn and about a 23 % loss of Mg. Therefore, at the third stage of fabrication of the volumetric specimens, P = 200 W was accepted as the ﬁxed parameter, with SD being maintained at 1.5 s.

The side surface quality of all the variants of the thin wall specimens was assessed visually using a digital microscope. To link the PBF surface topography with its process parameters, eﬀects of diﬀerent features, i.e. roughness, waviness, shape distortion, globules (unmelted/partial melted particles, spatter particles) and surface pores, should be taken into consideration. The existing methods of surface parameterization use ﬁltration techniques that do not permit extraction of the above- mentioned topographical features [41]. Therefore, with regard to large number of the specimens at this stage of the optimisation process, it was reasonable to accept a quick method of surface quality evaluation in- stead of strict measurements of traditional proﬁles or areal surface texture parameters.

The main problem for AA7075 processing is, apart from porosity, its susceptibility to hot cracking. Therefore, the parameters inﬂuencing energy density and the stresses arising during solidiﬁcation of the alloy were accepted as the variable parameters to be optimised. LPBF is a process that is sensitive to (apart from laser power) scanning strategy, hatch spacing, scanning speed and the negative shift of focal height (-ΔF). The selection of these parameters necessitates a compromise, since a decreased hatch spacing and scanning speed (at a constant laser power and layer thickness) result in a higher energy density, lower porosity and lower stress level, but at the same time in a lower surface quality [5]. In turn, the laser focus shift (ΔF) changes the melting mode [26], enlarges the spot size and reduces the energy density at the melt pool [45].

For energy density EL, used in the range from 0.1 to 5.0 J/mm, a tendency of a decreasing surface quality with an increasing scanning speed was visible, especially for the specimens manufactured at a higher laser power of 400 W. Fig. 5 shows representative examples of the surface morphology of the specimens manufactured at a similar energy density within 0.8 to 0.9 J/mm, but which resulted from various combinations of laser power and scanning speed. With energy densities below 0.5 J/mm, low quality surfaces were formed due to incomplete melting of powder particles or to the balling phenomenon.

On this basis, for the next stage of the research involving laser power between 200 and 400 W, the scanning speed threshold was ac- cepted as 200 and 400 mm/s, respectively.

The eﬀective methods of reducing build-up of residual stresses are double scanning and the dividing of the laser-scanned area of each layer into smaller stripes or into square sections referred to as ‘islands’. Taking this into account, in this work the rectangular specimens were manufactured using 4 scanning variants (Fig. 7): alternating single scanning (SS1), double scanning (DS; remelting), stripes alongside

### 3.3. Fabrication of volumetric rectangular specimens

When striving for the minimization of porosity, it was taken into account that alloying elements like Zn and Mg have lower boiling points and much higher equilibrium vapour pressure than aluminium

Fig. 5. Surface topography of thin wall specimens fabricated with parameters: (a) P = 400 W, v = 429 mm/s, EL = 0.93 J/mm, s = 60 μm; (b) P = 200 W, v = 250 mm/s, EL = 0.8 J/mm, s = 60 μm.

## Page 8

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 6. Vaporization of zinc and magnesium in AA7075 during laser melting: (a) comparison of equilibrium vapour pressure of Zn, Mg, Cu and Al at various temperatures (based on [44]); (b) concentration of Zn and Mg in raw powder and after LPBF with various laser power and constant linear energy EL = 1 J/mm: P = 200 W, s = 20 μm, t = 100 μs; P = 400 W, s = 40 μm, t = 100 μs.

(SS2) and chessboard (SS3).

along the island borders. The islands were scanned in the sequence every second island area (see Fig. 7d), which inclines to the supposition that the overlapping contour is the preferred location for initiation of liquation cracking in the previously solidiﬁed outmost track of the neighbouring island. On cross-sections yz, cracks are parallel to the building direction of the specimens. They are also initiated on the ir- regularities on the free and side surfaces of the specimens, on the areas between the supports, and on the internal pores. In the case of small cracks initiated inside the specimens, their sources cannot be identiﬁed.

The eﬀect of scanning strategy on the quantity and arrangement of pores and cracks in the cross-sections xy and yz of the specimens are shown in Fig. 8. It can be seen that scanning with short scan vectors (Fig. 8d) results in lower porosity in comparison to scanning with longer scan vectors (Fig. 8a, b, c). Similar results were obtained for the AA2618 alloy by Koutny et al. [46]. The strategies SS1, DS and SS2 are conducive to the formation of channel-like pores and gaseous pores with spherical shapes (Fig. 8a, b, c). Application of strategy SS3 not only leads to the reduction of the quantity of pores, but also to the reduction of their sizes (Fig. 8d). This is related to the fact that scanning of small ﬁelds with short, parallel vectors results in local overheating and reduction of the thermal gradient, resulting subsequently in better wetting conditions and lower porosity. In the case of the other strate- gies (SS1, DC and SS2), longer and successively scanned tracks have more time to cool down, which results in worse wetting conditions and higher porosity. However, cracks occurred irrespective of the strategy.

Attention is attracted to the reverse correlation between porosity and the observed crack density. The reason for this can be the fact that shrinkage of the material is partially compensated by its higher por- osity. In consequence, shrinkage-related residual stresses are reduced, in turn causing the cracks to become thinner and be visible at larger magniﬁcations only (compare Fig. 8c, d).

Even if no success was achieved in the form of the complete elim- ination of cracks, one scanning pattern, considered as the best, was accepted at the subsequent stage of tests for all the volumetric speci- mens, i.e. the chessboard scanning strategy with one island size of 2.5 mm × 2.5 mm.

In all the specimens, as can be seen in Fig. 8, the solidiﬁcation cracks have a diﬀerent width, length and distribution density de- pending on the scanning variant. The cracks are caused by the action of

## 2 factors: thermally induced re-strain (volume shrinkage and thermal

contraction) and the crack-susceptible microstructure. Their propaga- tion is determined by the distribution of tensile stresses and the per- sistence of liquid ﬁlms along the solidiﬁcation boundaries in the man- ufactured specimen. It can be seen in Fig. 8d that long cracks propagate

The results obtained for the selected parameter sets in the form of diagrams of relative density versus scanning speed and defocusing distance are shown in Fig. 9a and b, respectively. The distance and the defocusing sign aﬀ;ect the size and geometry of the melt pool [47]. In order to increase the width of the melt pool and to reduce its depth

Fig. 7. Scanning variants: (a) alternating single scanning – SS1; (b) double scanning – DS; (c) stripes alongside (2.5 mm wide) – SS2; (d) chessboard – SS3. Red dots mean start points of the scan path.

## Page 9

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 10), it was still at the expense of relative density (Fig. 9). It is possible that application of preheating with no change of the process parameters (reduction of energy density) creates conducive conditions to transition from the conduction controlled melting to the keyhole- mode melting that results in increased porosity. Hot cracks were ob- served for all the variants of the parameter sets, especially between the individual ﬁelds of the scanning pattern.

Mertens et al. [28] were also unable to eliminate cracks in the AA7075 alloy, even if they applied a higher preheating temperature of 400 °C. However, they applied high scanning speeds (500–1500 mm/s) and a thinner layer in comparison to the parameters used in this work, thus creating favourable conditions for higher residual stresses. Therefore, this does not justify ceasing the trials with the use of pre- heating as the tool supporting the elimination of hot cracking.

### 3.4. Fabrication of tensile specimens

Before tensile testing, the as-built specimens were subjected to CT and microscopic examinations in order to determine their relative density and the presence of cracks. Since it was found that high relative density (see Table 5) and the complete elimination of hot cracks in LPBF-ed AA7075 (Fig. 11a) cannot be assured by adjusting the process parameter window only, HIP treatment was introduced to heal hot cracks, pores and other accidental defects. As the results in Table 5 indicate, HIP resulted in a higher relative density of the specimens and better plastic properties of the alloy. However, in comparison to the properties of the wrought alloy in an annealed condition, the elongation at failure and strength values are lower due to the fact that HIP failed to close the cracks. It can be seen in Fig. 11b that even if the higher density of the specimens indicated the healing of a signiﬁcant part of the de- fects during HIP treatment, the large cracks that developed along the boundaries of the columnar grains still remained open.

The HIP-ing conditions, temperature and pressure (Table 5), were so selected that pores and cracks were closed by plastic ﬂow and creep. From microstructure point of view, they neither changed the shape and size of the columnar grains nor clearly reduced the segregation patterns of scan layers (Fig. 11).

The results of hardness measurements in Table 5 indicate hardening of the alloy in the as-built condition, similar to the hardening in the T6 condition. After HIP, however, its hardness is close to that of in the state of equilibrium. This demonstrates overaged condition of the alloy.

### 3.5. Examination of the formation and healing of hot cracks

Fig. 8. Inﬂuence of scanning strategy on the quantity and distribution of pores and solidiﬁcation cracks. Parameters used for all samples: P = 200 W; h = 140 μm; v = 200 mm/s; s = 20 μm, ΔF = −1; EV = 143 J/mm3.

The multistage trials to determine a set of LPBF parameters, op- timum from the viewpoint of the minimisation of porosity and hot cracking during the manufacture of AA7075 objects, did not bring the expected results with regard to cracks. This is why microscopic ex- aminations of the cracks were taken-up in order to explain, in relation to the models accepted for this type of cracking at traditional casting and welding, the mechanism and the origin of hot cracking in the AA7075 alloy fabricated by LPBF.

resulting from lowered power density, negative defocusing was ad- justed while taking into account the results obtained by McLouth et al. [45].

As can be seen in Fig. 9a, none of the specimens fabricated at a constant laser power and focus distance, but which did have a variable hatch spacing and scanning speed, did not achieve a relative density of over 98.5 %. On the other hand, a very strong inﬂuence of defocusing distance on the density of the specimens is visible in Fig. 9b. An in- crease of the defocus distance was accompanied by an increase in density. The highest level of relative density, amounting to about 99.5 %, was reached for the variant of parameter set: P = 200 W, v = 200 mm/s, s = 20 μm, hatch spacing = 140 μm and ΔF = -3.5 mm. However, it was not possible to eliminate hot cracks completely.

According to Kou [15] and Liu et al. [48], hot cracking is actuated by insuﬃcient compensation of solidiﬁcation shrinkage by the melt ﬂow in the presence of thermal stresses. Nevertheless, other factors like pores, surface irregularities or constitutional liquation can be conducive to the initiation and propagation of hot cracks, as the authors of the current study highlighted in their comments concerning Fig. 8. Eskin et al. [49] deﬁned several mechanisms of hot cracking during direct- chill casting, as well as the conditions that may lead to it. In their opinion, the mechanisms of nucleation, crack propagation and fracture mode are inﬂuenced by the range of solidiﬁcation temperatures and the strength of the semisolid zone, as well as by structure of the alloy. Defects in the form of a liquid ﬁlm, pores, intermetallic particles and a ﬁlm of oxides, as well as the structure of defects like vacancy clusters and grain boundary, can have a strong inﬂuence on crack initiation

An additional decrease of the level of residual stresses, and thus susceptibility of the alloy to hot cracking, was also expected as a result of preheating the base plate to 300 °C - the maximum temperature possible to be reached in the applied LPBF machine. Even if crack density was reduced this way (compare the images in Fig. 8d and

## Page 10

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 9. Relative density of volumetric specimens fabricated with P = 200 W, chessboard strategy and various variants of the remaining process parameters, versus (a) scanning speed; ΔF = −1 (b) defocusing distance ΔF.

under speciﬁc temperature-stress conditions. Thus, depending on the solid fraction, crack development can be caused by disruption of the liquid ﬁlm, the brittle fracture of bridges and by an intergranular brittle or ductile fracture.

The reason that the liquid ﬁlm between the columnar grains persists to lower temperatures in comparison to the liquid ﬁlm on the sub- boundaries can be, according to the model of Rappaz et al. [50], due to the higher stability of the liquid ﬁlm at the high-angle grain boundary during the last stage of solidiﬁcation. Additionally, the relatively higher concentration of the segregating alloying elements, according to the Scheil-Gulliver model, lowers the solidus temperature. Microsegrega- tion also results in an increase of the alloy susceptibility to liquation cracking, which is due to the rapid heating of the already solidiﬁed alloy layer during the subsequent pass of the laser beam [19]. It seems, due to the complex thermal history of the material, i.e. melting, re- melting, partial melting and cyclic heat treatment at high speeds of heating and cooling, that liquation cracking interferes with solidiﬁca- tion cracking and that their distinction departs from the goal of this work.

Microscopic examinations of the surfaces of long cracks, shown in Figs. 10 and 11a, indicate solidiﬁcation cracking by the liquid ﬁlm rupture mode. As can be seen in Fig. 12a and b, this is evidenced by the dendritic nature of the fracture surfaces covered by the solidiﬁed liquid ﬁlm. Preheating of the base plate to 300 °C, in spite of a reduction of the ratio of thermal gradient (G) to growth rate (R), did not change the fracture mode of cracking.

Attention is drawn to the fact that the wide, long cracks shown in Fig. 11a occur mostly between high-angle misoriented columnar grains, but not between low-angle misoriented cell-dendrites, inside the co- lumnar grains. The columnar grains are unfavourably (perpendicularly) oriented in relation to the direction of tensile stresses induced by soli- diﬁcation shrinkage and thermal contraction, both of which are ob- structed by the solidiﬁed bottom layer. The cracks propagate through successive layers, since the healing of the crack by feeding with liquid metal is impeded by a high strain rate.

The inﬂuence of microsegregation on lowering the AA7075 solidus temperature is related to the low values of partitioning coeﬃcients of both the main and minor alloying elements (Table 6), which results in a higher concentration of these elements in liquid at the ﬁnal phases of non-equilibrium solidiﬁcation. In comparison to the AA7075 solidus

Fig. 10. Eﬀect of base plate preheating to 300 °C on the quantity and distribution of pores and solidiﬁcation cracks in planes xy and yz. Parameter set: P = 200 W, h = 140 um, v = 200 mm/s, s = 20 μm, ΔF = −1 mm.

## Page 11

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Table 5 Comparison of the mechanical properties of the AA7075 alloy in various fabrication conditions.

Tensile specimen Rp0.2 [MPa] Rm [MPa] εf [%] HV0.3 Density [%]

As-builta − 160 ± 12

### 0.3 ± 0.05

137 ± 6

### 96.7 ± 2.5

HIPb

## 97 ± 9

159 ± 11

### 3.5 ± 0.6

## 83 ± 4

### 99.1 ± 0.5

Wrought, T6c 372–503 462–572 3–11 175 100 Wrought, annealedc 95 220 17 60 100

a Parameter set: P = 200 W, h = 140 μm, s = 20 μm, v = 200 mm/s, and ΔF = −3.5 m, without preheating. b HIP parameters: 450 °C / 2 h / 100 MPa, and cooling to 400 °C / 2 h / 50 MPa. c MatWeb-Material Property Data.

temperature of 477 °C that is quoted in materials databases (see Table 1), the lowest melting point within the Al-Cu-Mg-Zn system, calculated by Gómez-Acebo et al. [51] as 338 °C, belongs to the ternary system Al-Mg-Zn, while the eutectic point for Al-Cu-Mg is 425 °C. This means that in the case of a high cooling rate (104 – 106 K/s), the shapes of the solidiﬁcation curves can be changed due to the non-equilibrium partition coeﬃcients and reduced back diﬀusion of solute. Since the susceptibility index of the alloy, i.e. its maximum steepness |dT/(dfs)1/

secondary particles typical in AA7075 (constituent and dispersoid particles of E-phase Al18Mg3Cr2) do not aﬀect susceptibility to hot cracking, since they are not created as a result of the eutectic reaction.

HIP treatment of the LPBF-ed tensile specimens signiﬁcantly in- creased their relative density to 99.1 % (Table 5), although this is not a satisfactory result. Wide, long cracks (see Fig. 11b) remained open, which was evidenced by the cellular-dendritic structure of their fracture surfaces, similar to those shown in Fig. 12a and b for the specimens in their as-built condition. Nevertheless, it was found that, apart from healing of lack-of-fusion or other pores, the narrow, short microcracks became also closed (Fig. 15a). What is interesting, some discrete sec- ondary phase precipitated along the healed cracks. The EDS analysis showed a concentration of Mg inside the healed crack (EDS map in Fig. 15a). This raises the suspicion that a localized liquid ﬁlm is created during HIP on crack surfaces. Thus, it can be concluded that some cracks and shrinkage pores became closed due to simultaneous presence of a liquid ﬁlm and a compressive stress ﬁeld. Because of micro- segregation, the temperature 450 °C during HIP-ing can be locally higher than the melting temperature of the zones along grain bound- aries rich in the segregating Zn, Mg, Cu and Si. In consequence, the liquid ﬁlm is created by constitutional liquation mechanism, i.e. by dissolution of the primary η-phase at grain boundaries and on the crack surface by the eutectic reaction. This is conﬁrmed by the BSD image (Fig. 15b) of the resolidiﬁed grain boundary zones with white traces of retained segregation and small shrinkage pores. The similar crack healing mechanism was observed by Kalentics et al. [54], repeatedly applying the laser shock peening during processing the CM247LC alloy by LPBF, as well as by Zhao et al. using HIP after laser solid forming of Rene88DT alloy.

2|at nearly fs 1/2 ≈1 is highest without back diﬀusion [48], it is clear that microsegregation at rapid cooling is an important factor for cracking. An increased concentration of segregating alloying elements in interdendritic liquid intensiﬁes remelting and partial melting in in- dividual material layers.

EDS analysis (Fig. 13) of the as-built microstructure showed mi- crosegregation of Zn, Mg, Cu and Si (despite its low content) at the grain boundaries. The microstructure of AA7075, shown in Fig. 14, consists of primary solid solution α, dispersed secondary phases and a divorced eutectic phase arranged at low- and high-angle grain bound- aries. This eutectic phase, most likely η-Mg(Zn,Cu,Al)2, is the main strengthening phase in the AA7075 alloy [52]. In Fig. 14a and b, mi- cropores distributed close to the eutectic η-phase can be seen in addi- tion to a solidiﬁcation crack. Such a series of micropores, which ori- ginated from solidiﬁcation shrinkage, gas precipitation or vacancy supersaturation, are the potential nuclei of hot cracks. Thus, the main reason for solidiﬁcation cracking is the persistence of liquid ﬁlms (rich in Zn, Mg, Cu, and Si) between high-angle misorientation grains in the critical temperature range, where strain rate and stress are high. It is highly probable that the presence of minor elements such as silicon in the liquid ﬁlm signiﬁcantly contributes to its stability by reducing li- quid-solid interface energy γsl in relation to grain boundary energy γgb to the level (acc. to the concept of Rappaz et al. [50]) for that the condition γgb > 2γsl is fulﬁlled. The high inﬂuence of Si on the cracking susceptibility of the Al-xSi binary alloys (0 < x < 1), as well as of the IN738LC alloy during LPBF, reported respectively by Kimura et al. [53] and Engeli et al. [36], supports this hypothesis.

The results of EDS analysis of fragment of the high-angle boundary with traces of residual microsegregation, decorated by precipitates of the second phases (see Fig. 15b) are shown in Fig. 16. High con- centration of Mg and Si in some precipitates is visible. In the authors’ opinion, precipitating of the Mg and Si rich phase conﬁrms creation of the liquid ﬁlm at high-angle grain boundaries, which was followed by solidiﬁcation and precipitation of the η-phase and Mg-Si phase or the η-

Apart from η-Mg(Zn,Cu,Al)2, ﬁne strengthening precipitates and

Fig. 11. Hot cracks in the gauge length of the tensile specimens in: (a) as-built and (b) HIP-ed condition.

## Page 12

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 12. SE-SEM images of the solidiﬁcation crack surfaces: (a) tensile specimen with cracks, shown in Fig. 11a and fabricated without preheating; (b) cuboidal specimen with cracks, shown in Fig. 10 and fabricated with preheating to 300 °C.

## 4. Conclusions

Table 6 Equilibrium partition coeﬃcients for alloying elements in aluminium [10].

Multi-stage trials to adjust the optimum process parameters for the fabrication of crack-free AA7075 parts using LPBF technology were ﬁnished with no success. However, the obtained results make it possible to better understand the causes of the problems related to processing AA7075, as well as to formulate conclusions that will be useful for fu- ture research.

Element Fe Si Cu Mg Zn Mn Cr Ti

k 0.03 0.13 0.17 0.43 0.45 0.82 2.0 9.0

phase only, depending on local concentration of Si.

Conﬁrmation of these conclusions requires the examinations to be methodically continued with the use of the Atom Probe Tomography (APT), Electron Backscatter Diﬀraction (EBSD), and Transmission Electron Microscopy (TEM) methods in order to identify small-scale segregation, misorientation angles and phase composition.

## 1 With regard to optimisation of the process window, the following

was concluded:

- To avoid keyhole-mode melting and thus to reduce gas pores and

the formation of hot cracks, the depth to width ratio of the melt pool should be kept between 0.4 and 0.5, a laser power of 200 W should be used and a scanning speed of 200–250 mm/s should be adopted. The laser power is of crucial importance in comparison to the scanning speed, and its relatively low value is proﬁtable with respect to the reduction of Zn and Mg losses by vaporization and for the reduction of surface roughness.

- Because of the inverse correlation between porosity and crack

density (porosity compensates shrinkage), the selection of the optimum process parameters that are based on the maximization

It is highly probable that long cracks, being connected to the sur- face, made the HIP process ineﬀective. It is also possible that there exists a threshold opening of the crack that can be closed as a result of both the liquation mechanism and the HIP densiﬁcation mechanisms presented by Atkinson et al. [55], i.e. plastic yielding, power-law creep and densiﬁcation by diﬀusion creep. This is aﬀected by temperature and pressure, which are selected on the assumption that part of the geometry remains unchanged.

Fig. 13. EDS maps showing the concentration of Zn, Cu, Mg and Si-impurity at the grain boundaries. Cross section (xy plane).

## Page 13

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 14. Microstructure of the as-built tensile specimens, fabricated with the process parameters shown in Table 3: (a) longitudinal section, (b) cross section. Arrows indicate the eutectic η-phase particles at grain (orange arrows) and cells (white arrows) boundaries. BSD-SEM images.

- Concentration of silicon detected at grain boundaries indicates

that this minor element, with a strong tendency to undergo seg- regation in Al, plays a signiﬁcant role in increasing susceptibility to cracking. This can be explained by the fact that silicon increases the stability of the liquid ﬁlm by decreasing the liquid-solid in- terface energy in relation to the energy of the high-angle grain boundary. Lowering the silicon content would decrease the hot cracking tendency of the AA7075 alloy, while at the same time maintaining its speciﬁed composition.

## 3 HIP is eﬀective in healing only the short cracks, not connected with

the surface, by the liquation mechanism, i.e. crack surface melting combined with action of compressive stresses.

of the parts’ density is a reasonable optimisation criterion. Accomplishing relative density of the order of 99.5 % is possible for the following parameters: defocusing distance ΔF = -3.5 mm, chessboard scanning strategy and hatch spacing = 140 μm, whereby pores are almost eliminated, but cracks are only partially reduced. Preventing hot cracking requires a metallurgical ap- proach towards optimization of the chemical composition of the AA7075 powder for LPBF.

- The optimum process parameters determined for small specimens

do not guarantee that the the same qualilty will be obtained in the case of tensile specimens. Apart from reducing density to 96.7 %, vertical orientation of building tensile specimens is conducive to the development of long cracks along columnar grain boundaries. HIP is an eﬀective method to improve density to 99.1 % by healing defects and short cracks. However, the method does leave long cracks open.

## 2 With regard to the relation between the process and the formation of

defects, the following was concluded:

- The manufacturing of defect-free parts of AA7075 by LPBF re-

presents a major challenge, since the detrimental defects like pores and solidiﬁcation cracks are consequences of high volu- metric shrinkage and non-equilibrium directional solidiﬁcation connected with a high cooling rate.

- Solidiﬁcation cracks are formed by the liquid ﬁlm rupture mode.

The reason why the liquid ﬁlm persists to low temperatures at the last solidiﬁcation stage is due to the microsegregation of Zn, Cu, and Mg, which results in the presence of the non-equilibrium eutectic form of the main strengthening phase (η) at the grain boundaries.

To sum up, the obtained results are an incentive to continue the research aimed at manufacturing crack-free parts with no change of the AA7075 speciﬁed composition. Even if the optimum selection of LPBF parameters, determined by the characteristics of the AA7075 powder and susceptibility of Zn and Mg to vaporization, makes it possible to obtain relative density above 99 %, its eﬀect on solidiﬁcation cracking is too weak.

Therefore, a new approach to increasing the hot cracking resistance of this alloy uses powders with a concentration of Si that is reduced below 0.1 wt.% (considering vaporization losses of Zn and Mg) and, at the same time, applies powder bed preheating that should activate back diﬀusion of alloying elements from a liquid to solid solution. Concurrent action of both factors should drastically increase the re- sistance to cracking by increasing the solidiﬁcation temperature and reducing shrinkage stresses.

Fig. 15. Tensile specimen after HIP treatment with parameters: T = 450 °C / 100 MPa, cooling to 400 °C/50 MPa: (a) SE-SEM micrographs of the microstructure with the healed short cracks (white arrows), pores (orange arrow), and EDS map of Mg concentration; (b) BSD-SEM image of the microstructure showing resolidiﬁed grain boundary with residual segregation traces, dispersive precipitates and shrinkage pores.

## Page 14

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

Fig. 16. Microstructure of the tensile specimen, HIP-ed with parameters: T = 450 °C / 100 MPa, cooling to 400 °C; p = 50 MPa: (a) BSD-SEM image on the cross section; (b) EDS maps of the alloying elements of the selected area.

Declaration of competing interest

P. Fino, M. Lombardi, New aluminum alloys speciﬁcally designed for laser powder bed fusion: a review, Materials (Basel). 12 (2019), https://doi.org/10.3390/ ma12071007. [9] J.H. Martin, B.D. Yahata, J.M. Hundley, J.A. Mayer, T.A. Schaedler, T.M. Pollock,

None.

3D printing of high-strength aluminium alloys, Nature. 549 (2017) 365–369, https://doi.org/10.1038/nature23894. [10] D.G. Eskin, Physical Metallurgy of Direct Chill Casting of Aluminum Alloys, Vol. 6.

CRediT authorship contribution statement

Physical Metallurgy of Direct Chill Casting of Aluminum Alloys, CRC Press, Boca Raton, 2008, p. 23 28, 183, 216. [11] C. Galy, E. Le Guen, E. Lacoste, C. Arvieu, Main defects observed in aluminum alloy

Wojciech Stopyra: Conceptualization, Formal analysis, Writing - original draft. Konrad Gruber: Data curation, Methodology. Irina Smolina: Resources, Investigation. Tomasz Kurzynowski: Funding acquisition, Project administration. Bogumiła Kuźnicka: Writing - re- view & editing, Supervision.

parts produced by SLM: from causes to consequences, Addit. Manuf. 22 (2018) 165–175, https://doi.org/10.1016/j.addma.2018.05.005. [12] E. Louvis, P. Fox, C.J. Sutcliﬀe, Selective laser melting of aluminium components, J.

Mater. Process. Technol. 211 (2011) 275–284, https://doi.org/10.1016/j. jmatprotec.2010.09.019. [13] D.G. Eskin, Suyitno, J.F. Mooney, L. Katgerman, Contraction of aluminum alloys

Acknowledgement

during and after solidiﬁcation, Metall. Mater. Trans. A: Phys. Metall. Mater. Sci. 35 A (2004) 1325–1335, https://doi.org/10.1007/s11661-004-0307-1. [14] V.N. Moiseyev, Titanium Alloys: Russian Aircraft and Aerospace Applications, CRC

This work was ﬁnancially supported byThe National Centre for Research and Development, Polandwithin the project INNOLOT/I/6/ NCBR/2013, AMpHOra.

Press, 2005, p. 162. [15] S. Kou, A criterion for cracking during solidiﬁcation, Acta Mater. 88 (2015)

366–374, https://doi.org/10.1016/j.actamat.2015.01.034. [16] T. Soysal, S. Kou, A simple test for assessing solidiﬁcation cracking susceptibility

and checking validity of susceptibility prediction, Acta Mater. 143 (2018) 181–197, https://doi.org/10.1016/j.actamat.2017.09.065. [17] K.-H. Grote, E.K. Antonsson (Eds.), Springer Handbook of Mechanical Engineering,

References

Springer, 2008, pp. 721–723 Part B/7.4. [18] B. Kuźnicka, R. Dziedzic, P. Szymczyk, E. Chlebus, Consequences of rapid heating of

[1] N. Guo, M.C. Leu, Additive manufacturing: technology, applications and research

needs, Front. Mech. Eng. China 8 (2013) 215–243, https://doi.org/10.1007/ s11465-013-0248-8. [2] T. Dursun, C. Soutis, Recent developments in advanced aircraft aluminium alloys,

Al-Cu alloy and martensitic stainless steel, Eng. Fail. Anal. 26 (2012) 192–202, https://doi.org/10.1016/j.engfailanal.2012.07.024. [19] F.M. Ghaini, M. Sheikhi, M.J. Torkamany, J. Sabbaghzadeh, The relation between

Mater. Des. 56 (2014) 862–871, https://doi.org/10.1016/j.matdes.2013.12.002. [3] A. Panesar, I. Ashcroft, D. Brackett, R. Wildman, R. Hague, Design framework for

liquation and solidiﬁcation cracks in pulsed laser welding of 2024 aluminium alloy, Mater. Sci. Eng.: A. 519 (2009) 167–171, https://doi.org/10.1016/j.msea.2009.04. 056. [20] K. Bartkowiak, S. Ullrich, T. Frick, M. Schmidt, New developments of laser pro-

multifunctional additive manufacturing: coupled optimization strategy for struc- tures with embedded functional systems, Addit. Manuf. 16 (2017) 98–106, https:// doi.org/10.1016/j.addma.2017.05.009. [4] J. Zhang, B. Song, Q. Wei, D. Bourell, Y. Shi, A review of selective laser melting of

cessing aluminium alloys via additive manufacturing technique, Phys. Procedia 12 (2011) 393–401, https://doi.org/10.1016/j.phpro.2011.03.050. [21] P.C. Collins, D.A. Brice, P. Samimi, I. Ghamarian, H.L. Fraser, Microstructural

aluminum alloys: processing, microstructure, property and developing trends, J. Mater. Sci. Technol. 35 (2019) 270–284, https://doi.org/10.1016/j.jmst.2018.09. 004. [5] T. DebRoy, H.L. Wei, J.S. Zuback, T. Mukherjee, J.W. Elmer, J.O. Milewski,

control of additively manufactured metallic materials, Annu. Rev. Mater. Res. 46 (2016) 63–91, https://doi.org/10.1146/annurev-matsci-070115-031816. [22] W. Kurz, C. Bezençon, M. Gäumann, Columnar to equiaxed transition in solidiﬁ-

A.M. Beese, A. Wilson-Heid, A. De, W. Zhang, Additive manufacturing of metallic components – Process, structure and properties, Prog. Mater. Sci. 92 (2018) 112–224, https://doi.org/10.1016/j.pmatsci.2017.10.001. [6] D. Zhang, S. Sun, D. Qiu, M.A. Gibson, M.S. Dargusch, M. Brandt, M. Qian,

cation processing, Sci. Technol. Adv. Mater. 2 (2001) 185–191, https://doi.org/10. 1016/S1468-6996(01)00047-X. [23] D. Ruvalcaba, In situ observations of dendritic fragmentation due to local solute-

enrichment during directional solidiﬁcation of an aluminum alloy, Acta Mater. 55 (2007) 4287–4292, https://doi.org/10.1016/j.actamat.2007.03.030. [24] C.J. Todaro, M.A. Easton, D. Qiu, D. Zhang, M.J. Bermingham, E.W. Lui, M. Brandt,

M. Easton, Metal alloys for fusion-based additive manufacturing, Adv. Eng. Mater. 20 (2018) 1–20, https://doi.org/10.1002/adem.201700952. [7] N.T. Aboulkhair, M. Simonelli, L. Parry, I. Ashcroft, C. Tuck, R. Hague, 3D printing

D.H. Stjohn, M. Qian, Grain structure control during metal 3D printing by high- intensity ultrasound, Nat. Commun. (2020) 1–9, https://doi.org/10.1038/s41467- 019-13874-z. [25] W. Reschetnik, J.P. Brüggemann, M.E. Aydinöz, O. Grydin, K.-P. Hoyer, G. Kullmer,

of Aluminium alloys: additive manufacturing of Aluminium alloys using selective laser melting, Prog. Mater. Sci. 106 (2019) 100578, , https://doi.org/10.1016/j. pmatsci.2019.100578. [8] A. Aversa, G. Marchese, A. Saboori, E. Bassini, D. Manfredi, S. Biamino, D. Ugues,

## Page 15

W. Stopyra, et al. Additive Manufacturing 35 (2020) 101270

H.A. Richard, Fatigue crack growth behavior and mechanical properties of addi- tively processed EN AW-7075 aluminium alloy, Struct. Integr. Procedia. 2 (2016) 3040–3048, https://doi.org/10.1016/j.prostr.2016.06.380. [26] T. Qi, H. Zhu, H. Zhang, J. Yin, L. Ke, X. Zeng, Selective laser melting of Al7050

single tracks, Rapid Prototyp. J. 18 (2012) 201–208, https://doi.org/10.1108/ 13552541211218117. [41] S. Lou, X. Jiang, W. Sun, W. Zeng, L. Pagani, P.J. Scott, Characterisation methods

for powder bed fusion processed surface topography, Precis. Eng. 57 (2019) 1–15, https://doi.org/10.1016/j.precisioneng.2018.09.007. [42] P. Wang, H.C. Li, K.G. Prashanth, J. Eckert, S. Scudino, Selective laser melting of Al-

powder: melting mode transition and comparison of the characteristics between the keyhole and conduction mode, Mater. Des. 135 (2017) 257–266, https://doi.org/ 10.1016/j.matdes.2017.09.014. [27] N. Kaufmann, M. Imran, T.M. Wischeropp, C. Emmelmann, S. Siddique, F. Walther,

Zn-Mg-Cu: heat treatment, microstructure and mechanical properties, J. Alloys. Compd. 707 (2017) 287–290, https://doi.org/10.1016/j.jallcom.2016.11.210. [43] L.E. Loh, C.K. Chua, W.Y. Yeong, J. Song, M. Mapar, S.L. Sing, Z.H. Liu, D.Q. Zhang,

Inﬂuence of process parameters on the quality of aluminium alloy en AW 7075 using Selective Laser Melting (SLM), Phys. Procedia 83 (2016) 918–926, https:// doi.org/10.1016/j.phpro.2016.08.096. [28] R. Mertens, S. Dadbakhsh, J. Van Humbeeck, J.P. Kruth, Application of base plate

Numerical investigation and an eﬀective modelling on the Selective Laser Melting (SLM) process with aluminium alloy 6061, Int. J. Heat Mass Transf. 80 (2015) 288–300, https://doi.org/10.1016/j.ijheatmasstransfer.2014.09.014. [44] T. Ilda, R. Guthrie, The Physical Properties of Liquid Metals, Oxford University

preheating during selective laser melting, Procedia CIRP 74 (2018) 5–11, https:// doi.org/10.1016/j.procir.2018.08.002. [29] S.Z. Uddin, L.E. Murr, C.A. Terrazas, P. Morton, D.A. Roberson, R.B. Wicker,

Press, New York, 1988, p. 85. [45] T.D. McLouth, G.E. Bean, D.B. Witkin, S.D. Sitzman, P.M. Adams, D.N. Patel,

Processing and characterization of crack-free aluminum 6061 using high-tempera- ture heating in laser powder bed fusion additive manufacturing, Addit. Manuf. 22 (2018) 405–415, https://doi.org/10.1016/j.addma.2018.05.047. [30] W.J. Sames, F.A. List, S. Pannala, R.R. Dehoﬀ, S.S. Babu, The metallurgy and pro-

W. Park, J.M. Yang, R.J. Zaldivar, The eﬀect of laser focus shift on microstructural variation of Inconel 718 produced by selective laser melting, Mater. Des. 149 (2018) 205–213, https://doi.org/10.1016/j.matdes.2018.04.019. [46] D. Koutny, D. Palousek, L. Pantelejev, C. Hoeller, R. Pichler, L. Tesicky, J. Kaiser,

Inﬂuence of scanning strategies on processing of aluminum alloy EN AW 2618 using selective laser melting, Materials (Basel). 11 (2018), https://doi.org/10.3390/ ma11020298. [47] J. Metelkova, Y. Kinds, K. Kempen, C. de Formanoir, A. Witvrouw, B. Van

cessing science of metal additive manufacturing, Int. Mater. Rev. 61 (2016) 315–360, https://doi.org/10.1080/09506608.2015.1116649. [31] A. Santomaso, P. Lazzaro, P. Canu, Powder ﬂowability and density ratios: the im-

pact of granules packing, Chem. Eng. Sci. 58 (2003) 2857–2874, https://doi.org/ 10.1016/S0009-2509(03)00137-4. [32] M.L. Montero Sistiaga, R. Mertens, B. Vrancken, X. Wang, B. Van Hooreweder,

Hooreweder, On the inﬂuence of laser defocusing in Selective Laser Melting of 316L, Addit. Manuf. 23 (2018) 161–169, https://doi.org/10.1016/j.addma.2018. 08.006. [48] J. Liu, S. Kou, Susceptibility of ternary aluminum alloys to cracking during solidi-

J.P. Kruth, J. Van Humbeeck, Changing the alloy composition of Al7075 for better processability by selective laser melting, J. Mater. Process. Technol. 238 (2016) 437–445, https://doi.org/10.1016/j.jmatprotec.2016.08.003. [33] N.T. Aboulkhair, N.M. Everitt, I. Ashcroft, C. Tuck, Reducing porosity in AlSi10Mg

ﬁcation, Acta Mater. 125 (2017) 513–523, https://doi.org/10.1016/j.actamat. 2016.12.028. [49] D.G. Eskin, L. Katgerman, A quest for a new hot tearing criterion, Metall. Mater.

parts processed by selective laser melting, Addit. Manuf. 1 (2014) 77–86, https:// doi.org/10.1016/j.addma.2014.08.001. [34] M. Cloots, P.J. Uggowitzer, K. Wegener, Investigations on the microstructure and

Trans. A: Phys. Metall. Mater. Sci. 38 A (2007) 1511–1519, https://doi.org/10. 1007/s11661-007-9169-7. [50] M. Rappaz, J.M. Drezet, M. Gremaud, A new hot-tearing criterion, Metall. Mater.

crack formation of IN738LC samples processed by selective laser melting using Gaussian and doughnut proﬁles, Mater. Des. 89 (2016) 770–784, https://doi.org/ 10.1016/j.matdes.2015.10.027. [35] J.H. Tan, W.L.E. Wong, K.W. Dalgarno, An overview of powder granulometry on

Trans. A: Phys. Metall. Mater. Sci. 30 (1999) 449–455, https://doi.org/10.1007/ s11661-999-0334-z. [51] T. Gomez-Acebo, J.M. Martin, F. Castro, Systematic search of low melting point

feedstock and part performance in the selective laser melting process, Addit. Manuf. 18 (2017) 228–255, https://doi.org/10.1016/j.addma.2017.10.011. [36] R. Engeli, T. Etter, S. Hövel, K. Wegener, Processability of diﬀerent IN738LC

alloys in the Al-Cu-Mg-Zn system, Proc. Euro PM2003. (2003) 75–80. [52] R. Goswami, S. Lynch, N.J.H. Holroyd, S.P. Knight, R.L. Holtz, Evolution of grain

boundary precipitates in Al 7075 upon aging and correlation with stress corrosion cracking behavior, Metall. Mater. Trans. A: Phys. Metall. Mater. Sci. 44 (2013) 1268–1278, https://doi.org/10.1007/s11661-012-1413-0. [53] T. Kimura, T. Nakamoto, M. Mizuno, H. Araki, Eﬀect of silicon content on densi-

powder batches by selective laser melting, J. Mater. Process. Technol. 229 (2016) 484–491, https://doi.org/10.1016/j.jmatprotec.2015.09.046. [37] I. Yadroitsev, P. Bertrand, I. Smurov, Parametric analysis of the selective laser

melting process, Appl. Surf. Sci. 253 (2007) 8064–8069, https://doi.org/10.1016/j. apsusc.2007.02.088. [38] A.B. Spierings, M. Schneider, I. Ag, U.I. Ag, S. Gallen, Comparison of density

ﬁcation, mechanical and thermal properties of Al-xSi binary alloys fabricated using selective laser melting, Mater. Sci. Eng.: A. 682 (2017) 593–602, https://doi.org/ 10.1016/j.msea.2016.11.059. [54] N. Kalentics, N. Sohrabi, H.G. Tabasi, S. Griﬃths, J. Jhabvala, C. Leinenbach,

measurement techniques for additive manufactured metallic parts, Rapid Prototyp. J. 5 (2011) 380–386, https://doi.org/10.1108/13552541111156504. [39] W.E. King, H.D. Barth, V.M. Castillo, G.F. Gallegos, J.W. Gibbs, D.E. Hahn,

A. Burn, R.E. Logé, Healing cracks in selective laser melting by 3D laser shock peening, Addit. Manuf. 30 (2019) 100881, , https://doi.org/10.1016/j.addma. 2019.100881. [55] H.V. Atkinson, S. Davies, Fundamental aspects of hot isostatic pressing: an over-

C. Kamath, A.M. Rubenchik, Observation of keyhole-mode laser melting in laser powder-bed fusion additive manufacturing, J. Mater. Process. Technol. 214 (2014) 2915–2925, https://doi.org/10.1016/j.jmatprotec.2014.06.005. [40] I. Yadroitsev, I. Yadroitsava, P. Bertrand, I. Smurov, Factor analysis of selective

view, Metall. Mater. Trans. A: Phys. Metall. Mater. Sci. 31 (2000) 2981–3000, https://doi.org/10.1007/s11661-000-0078-2.

laser melting process parameters and geometrical characteristics of synthesized