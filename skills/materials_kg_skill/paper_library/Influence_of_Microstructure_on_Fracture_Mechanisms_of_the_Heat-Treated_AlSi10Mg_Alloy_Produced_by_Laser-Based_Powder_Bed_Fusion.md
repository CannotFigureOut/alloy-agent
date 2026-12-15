## Page 1

materials

Article Inﬂuence of Microstructure on Fracture Mechanisms of the Heat-Treated AlSi10Mg Alloy Produced by Laser-Based Powder Bed Fusion

Gianluca Di Egidio 1,* , Carla Martini 1 , Johan Börjesson 2, Ehsan Ghassemali 2 , Lorella Ceschini 1

and Alessandro Morri 1

1 Department of Industrial Engineering (DIN), Alma Mater Studiorum, University of Bologna, Viale del Risorgimento 4, 40136 Bologna, Italy 2 Department of Materials and Manufacturing, School of Engineering, Jönköping University, SE-551 11 Jönköping, Sweden * Correspondence: gianluca.diegidio2@unibo.it

Abstract: Few systematic studies on the correlation between alloy microstructure and mechanical failure of the AlSi10Mg alloy produced by laser-based powder bed fusion (L-PBF) are available in the literature. This work investigates the fracture mechanisms of the L-PBF AlSi10Mg alloy in as-built (AB) condition and after three different heat treatments (T5 (4 h at 160 ◦C), standard T6 (T6B) (1 h at 540 ◦C followed by 4 h at 160 ◦C), and rapid T6 (T6R) (10 min at 510 ◦C followed by 6 h at 160 ◦C)). In-situ tensile tests were conducted with scanning electron microscopy combined with electron backscattering diffraction. In all samples the crack nucleation was at defects. In AB and T5, the interconnected Si network fostered damage at low strain due to the formation of voids and the fragmentation of the Si phase. T6 heat treatment (T6B and T6R) formed a discrete globular Si morphology with less stress concentration, which delayed the void nucleation and growth in the Al matrix. The analysis empirically conﬁrmed the higher ductility of the T6 microstructure than that of the AB and T5, highlighting the positive effects on the mechanical performance of the more homogeneous distribution of ﬁner Si particles in T6R.

Citation: Di Egidio, G.; Martini, C.;

Börjesson, J.; Ghassemali, E.;

Keywords: laser-based powder bed fusion (L-PBF); AlSi10Mg; in-situ tensile test; heat treatment; fracture mechanisms

Ceschini, L.; Morri, A. Inﬂuence of

Microstructure on Fracture

Mechanisms of the Heat-Treated

AlSi10Mg Alloy Produced by

Laser-Based Powder Bed Fusion.

## 1. Introduction

Materials 2023, 16, 2006. https://

doi.org/10.3390/ma16052006

Laser-based powder bed fusion (L-PBF) technology is one of the most commonly used Additive Manufacturing (AM) techniques to produce high-value-added parts in the biomedical, energy, aerospace, and automotive industries. It is receiving signiﬁcant atten- tion in metal manufacturing as it produces customizable and complex high-performance components with signiﬁcant weight savings [1–3]. AlSi alloys, especially the AlSi10Mg alloy, are perfect candidates to make structural components by the L-PBF process due to their excellent castability, high thermal conductivity, and excellent strength-to-weight ratio achieved by precipitation hardening of the metastable Mg2Si phase during and after printing [4–6].

Academic Editors: Jaroslav Kováˇcik

and Anchalee Manonukul

Received: 6 February 2023

Revised: 25 February 2023

Accepted: 27 February 2023

Published: 28 February 2023

The localized thermal radiation of the AlSi10Mg powders leads to rapid heating and cooling rates (103–108 K/s) and non-equilibrium solidiﬁcation conditions within a semicir- cular Melt Pool (MP) [7,8], forming a grain-oriented structure and a metastable substructure consisting of supersaturated submicrometer α-Al cells surrounded by a eutectic-Si ﬁbrous network [9,10]. The different strengthening mechanisms deriving from the as-built (AB) microstructure enhance hardness and strength properties but limit ductility and toughness compared with the AlSi10Mg cast alloy [11,12].

Copyright: © 2023 by the authors.

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed under the terms and

conditions of the Creative Commons

Attribution (CC BY) license (https://

The morphology of the eutectic-Si network depends on the thermal history expe- rienced by each region of MP during printing [13–16]: (i) ultra-ﬁne primary α-Al cells

creativecommons.org/licenses/by/

4.0/).

Materials 2023, 16, 2006. https://doi.org/10.3390/ma16052006 https://www.mdpi.com/journal/materials

## Page 2

Materials 2023, 16, 2006

## 2 of 28

surrounded by a eutectic-Si network in the Melt Pool Core (MPC), (ii) coarser Al cellular structure and thinner eutectic-Si network along the Melt Pool Boundaries (MPBs), and (iii) disrupted intercellular Si network due to the temperatures reached by the underlying layer (3–4 s at 280 ◦C–560 ◦C) in the outskirts of the MP (Heat Affected Zone (HAZ)) [4,8]. As Delahaye et al. [13] suggested, the coarser and inhomogeneous Si phase in MPBs and HAZs allows for more straightforward dislocation slip and plastic strain localization, thus limiting the mechanical properties of the AB alloy. Other authors [17–19] agreed with these results, underlining the leading role of the inhomogeneous microstructure in the AB alloy’s low ductility and anisotropic mechanical response. As reported in the literature [4,8,17,19], optimized scanning strategies can reduce but not remove the limitations in the mechanical performance of the AB alloy. Therefore, different heat treatments have been investigated in recent years [20–22].

Direct artiﬁcial aging (AA), also named T5 heat treatment, is adopted on the L-PBF AlSi10Mg alloy to slightly improve the mechanical properties by promoting ﬁne precipita- tion of the β-Mg2Si precursor phases and nano-sized Si precipitates and relieving residual stresses [21,23]. However, the low thermal exposure of the T5 heat treatment (150–240 ◦C) leaves the MP structure and cellular substructure unaltered, thus leaving problems compa- rable to the AB alloy [24,25].

Solution and aging heat treatment (T6) can improve the strength-ductility trade-off and promote a more isotropic mechanical behavior [4,20,26]. At the solution (SHT) temperature (TSHT) and soaking time (tSHT), the interconnected eutectic-Si network evolves into a composite-like microstructure consisting of Si particles embedded into an Al matrix, whose size is purely a function of the TSHT and tSHT [22,27]. However, the coarser microstructure compared with the AB alloy limits the mechanical strength [28–30].

Even though several studies on the L-PBF AlSi10Mg alloy microstructure and mechan- ical behavior have been performed, in the literature, there is a limited systematic analysis of the mechanical damage mechanisms characterizing the different microstructures [4,31]. In particular, the correlation between the eutectic-Si network in the AB and T5 alloys or the spheroidal Si particles in the T6 alloy and the crack propagation in the softer α-Al matrix is still not wholly analyzed [17,19]. In this view, in-situ tensile analysis is the most effective technique for correlating the microstructure with mechanical damage mechanisms during loading [32–35]. In fact, unlike the analysis on the fracture surface or the metallographic section of samples subjected to mechanical tests, the in-situ technique identiﬁes, in an incontrovertible way, the inﬂuence of the microstructural features on the crack nucleation and propagation.

To the best of the authors’ knowledge, only Zhao et al. [32] used in-situ tensile tests to study the fracture mechanisms of the L-PBF AlSi10Mg alloy. In particular, they analyzed three different conditions ((i) AB, (ii) annealed 2 h at 250 ◦C, and (iii) annealed 2 h at 300 ◦C), however, they omitted the T6 heat-treated alloy, which is currently the most widely used condition to improve toughness and fatigue performance in high-performance components [4,20,26,36,37]. Therefore, studying the inﬂuence of the T6 composite-like microstructure on the fracture mechanisms is crucial. Furthermore, Zhao et al. did not analyze etched specimens in [32], thus precluding a real-time analysis of the inﬂuence of the microstructure on fracture nucleation and propagation.

In light of the above, this work aims at studying the relevant mechanical failure mech- anisms of the L-PBF AlSi10Mg alloy in the AB and heat-treated conditions, in particular: (i) direct aging (T5), (ii) innovative T6 heat treatment (T6R), and (iii) conventional T6 heat treatment (T6B). The correlation between microstructure, local mechanical properties, and failure mechanisms of the L-PBF AlSi10Mg alloy was investigated by nanoindentation and in-situ tensile tests. The ﬁrst correlated the local effect of microstructure on mechanical properties; the latter, performed on etched samples, highlighted the role played by the cellular substructure and spheroidal Si particles in the failure mechanisms of the L-PBF AlSi10Mg alloy.

## Page 3

Materials 2023, 16, 2006

## 3 of 28

## 2. Materials and Methods

### 2.1. Sample Production and Heat Treatment Designation

An industrial SLM500 printing system (SLM Solutions, Lübeck, Germany) produced AlSi10Mg alloy disks (Figure 1a) (diameter Φ = 46 mm and thickness h = 5 mm) adopting the following optimized parameters: 350 W laser power, 1150 mm/s scan speed, 50 µm layer thickness, and 170 µm hatch distance. A heated platform (150 ◦C) controlled the tem- perature gradient and reduced the thermal and residual stress during printing. High-purity Ar gas ﬁlled the building chamber to reduce the O2 content below 0.2 vol.%. A scan strategy consisting of bidirectional stripes of 67◦counter-clockwise rotation between subsequent layers and the remelted contour zone was employed to increase the samples’ density and microstructural isotropy (Figure 1b) [38]. As reported in [30], the bulk material’s rela- tive density equals 99.1%. A Glow Discharge Optical Emission Spectroscope (GD-OES, Spectruma Analitik GDA 650, Hof, Germany) veriﬁed the samples’ chemical composition, comparing it with the nominal composition of the EN AC-43000 alloy (Table 1). Our previ- ous work [30] reports more information about the powders’ physical and chemical features.

(a) (b)

Figure 1. Specimens used in the experimental campaign: printing direction (a); scan strategy (b).

Table 1. Chemical compositions (wt.%) of the AlSi10Mg alloy according to EN AC-43000 and nominal chemical compositions (wt.%) evaluated by GD-OES.

Element (wt%) Al Si Mg Fe Cu Mn Ni Pb Sn Ti Zn

EN AC-43000 Bal. 9–11 0.20–0.45 <0.55 <0.05 <0.45 <0.05 <0.05 <0.05 <0.15 <0.10

Samples Bal.

### 9.74 ± 0.09

### 0.30 ± 0.03

### 0.13 ± 0.01

-

### 0.01 ± 0.00

-

### 0.01 ± 0.00

### 0.02 ± 0.01

### 0.02 ± 0.00

### 0.04 ± 0.01

| SHT | and | AA | treatments | were | conducted | in | air | using | an | electric | furnace | with | a | temperature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| control |  | of ± | 5 ◦C. Since | the | sample | positioning |  | reduces |  | the | temperature | inside |  | the furnace |
| chamber, |  | the | soaking | time | was evaluated |  | by | achieving |  | the | temperature |  | target | value |
| SHT | and | AA. | Two | K-type thermocouples |  |  | were | placed |  | next | to the specimens |  |  | to check |

### 2.2. Microstructure Characterization and Mechanical Testing

Microstructural and fractographic analyses of the failed samples were performed by optical microscopy (OLYMPUS DSX0010 (Olympus Corporation, Tokyo, Japan) and ZEISS AXIO (Carl Zeiss AG, Oberkochen, Germany)) and Field Emission-gun Scanning Electron Microscopy (FEG-SEM) (LYRA3, TESCAN, Brno, Czech Republic). Cross and longitudinal sections for microstructural analysis were embedded in conductive resin, ground, and ﬁnally polished with diamond suspensions up to 1 µm, according to ASTM E3-11(2017) [39]. Then, the samples were etched with Weck’s reagent (3g NH4HF2, 4 mL HCl, 100 mL H2O) [40] according to ASTM E407-07(2015) [41].

## Page 4

Materials 2023, 16, 2006

## 4 of 28

Table 2. L-PBF AlSi10Mg alloy heat treatment conditions investigated by in-situ tensile test and tensile properties (Ultimate Tensile Strength (UTS), Yield Strength (YS), and elongation to failure (ef)). More details can be found in the Authors’ previous work [30].

Condition Heat Treatment YS (MPa) UTS (MPa) ef (%)

As-built (AB) - 250 ± 8 447 ± 10

### 4.1 ± 0.5

T5 direct artiﬁcial aging (T5) AA at 160 ◦C for 4 h, air cooling 256 ± 3 452 ± 3

### 4.3 ± 0.6

SHT at 510 ◦C for 10 min, water quenching

T6 rapid heat treatment (T6R)

at room temperature, AA at 160 ◦C for 6 h, air cooling

251 ± 4 319 ± 6

### 12.6 ± 0.7

SHT at 540 ◦C for 1 h, water quenching

221 ± 6 308 ± 7

### 11.8 ± 0.2

T6 benchmark heat treatment (T6B)

at room temperature, AA at 160 ◦C for 4 h, air cooling

Nanoindentation tests analyzed the local effect of microstructure on the mechanical properties. The tests were carried out according to ISO 14577-1:2015 [42] using NanoTest Vantage from Micromaterials equipped with a diamond Berkovich probe (half angle of 65.27◦, Young’s Module, Eo = 1141 GPa and Poisson’s ratio, νo = 0.07) and a load speed of 1 mN/s up to a maximum load of 10 mN and a holding time of 5 s at peak load. Sample preparation and data acquisition followed this procedure: (i) sample cutting, (ii) embedding in conductive resin, (iii) metallographic preparation (as previously de- scribed), (iv) nanoindentation test, (v) chemical etching of samples using Weck’s reagent, and (vi) image acquisition using OM and FEG-SEM microscopes. Maps of 200 × 200 µm characterized a signiﬁcant area through equidistant indentations (40 µm). In total, each map elaborated 36 points. Hardness (H) distribution was evaluated using Oliver–Pharr method equations [43]. In particular, H is the ratio between the maximum applied load (Pmax) and the projected contact area at that load (A(hc) (Equation (1)):

H = Pmax

A(hc) (1)

In-situ tensile tests investigated the correlation between microstructure and damage mechanisms. Miniature Tensile (MT) samples were cut using electric discharge machining with a 0.25 mm wire from disks (Figure 1a) in two different directions (Figure 2a) parallel to the Z-building direction (Sample V) and perpendicular to the Z-building direction (Sample H) (Figure 2b).

Figure 2. MT sample geometry (dimensions in mm) (a). Samples were machined from disks (b) in two different directions: parallel (V) and perpendicular (H) to the Z-building direction.

The tests were performed on H and V samples for each testing condition described previously, as reported in Table 3.

## Page 5

Materials 2023, 16, 2006

## 5 of 28

Table 3. Heat treatment and building orientation conditions investigated by in-situ tensile test.

Orientation

Condition

Horizontal Vertical

As-built AB-H AB-V

T5 direct artiﬁcial aging T5-H T5-V

T6 benchmark heat treatment T6B-H T6B-V

T6 rapid heat treatment T6R-H T6R-V

|  | After machining, |  | MT specimens |  |  | were |  | embedded | in | resin | and polished |  | with abrasive |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| disks, | diamond | suspensions | up | to | 1 | µm, | and, | ﬁnally, | with | OP-S | colloidal | silica, | according | to |
| ASTM | E3-11(2017) | [39]. | This process |  |  | was | performed |  | to preserve |  | the plane | parallelism |  | of the |
| samples. | EBSD | analysis | (Hikari | Plus, |  |  | EDAX, | Pleasanton, |  | CA, | USA) | coupled | with LYRA3 |  |
| characterized |  | the crystallographic |  |  |  | structure. |  | After | extraction |  | from | the resin, | MT samples |  |
| were | etched | with Weck’s | reagent |  | according |  |  | to ASTM | E407-07(2015) |  | [41], | thus | guaranteeing |  |
| the | observation | of crack | nucleation |  |  | and | propagation |  |  | within | the microstructure |  | during |  |

In-situ tensile tests were performed according to the ASTM E8-04 [44] on a ten- sile/compression module (Kammrath & Weiss GmbH, Schwerte, Germany (Figure 3)) placed inside the LYRA3 instrument. The test was characterized by a constant crosshead speed of 0.5 mm/min, which was interrupted at different load steps to evaluate the de- formed microstructure and crack evolution.

Figure 3. Tensile/compression module for in-situ tensile tests.

## 3. Results and Discussions

### 3.1. Microstructural Characterization

#### 3.1.1. OM, SEM, and Nanoindentation Analysis

The scanning strategy adopted in this work promotes a more isotropic microstructure (Figure 4a), enhancing the bulk material’s densiﬁcation, as described in [7,19,38]. The MPs are distributed randomly across the side and front views (XZ and YZ views), penetrating the previous layers with a variable depth. The microstructure of the top view shows the interception of scan tracks from multiple layers angled at ~67◦in a single sample cross-section.

Due to the high cooling rate, the α-Al phase solidiﬁes into a Si supersatured cellular structure within the MP. At the same time, the residual free Si content concentrates along the α-Al cell boundaries and forms a eutectic-Si network (Figure 5) [45]. The eutectic-Si network morphology changes according to the section view. Observing the section perpendicular to the sample’s building direction, the α-Al cells are distributed in a honey-comb arrangement (Figure 5a). Conversely, in the section parallel to the building direction, the eutectic-Si network appears to be branched and oriented towards the growth direction, with highly elongated α-Al cells parallel to the building direction (Figure 5b). The microstructure of the MPB is comparable in morphology to the MPC, but it is coarser due to different thermal

## Page 6

Materials 2023, 16, 2006

## 6 of 28

histories, while the Si-rich network within the HAZ appears fragmented, caused by the heat transfer through adjacent layers [13].

(a) (b)

Figure 4. The 3D microstructure of the L-PBF AlSi10Mg alloy in AB condition (a) and T6R condi- tion (b). Images show the macro-effect of the TSHT and tSHT on the MP structure, as the Authors described in [30].

(a) (b)

Figure 5. AB cellular substructure in transversal (a) and longitudinal section (b). Different microstruc- tural zones (MPC, MPB, and HAZ) are distinguishable within the MP.

The nano-hardness map (Figure 6a) clearly shows the effects of a non-uniform mi- crostructure on the mechanical response. In HAZ (Figure 6b), H values are approximately 1.4–1.5 GPa, lower than the maximum measured value in the MPC (H = 1.7 GPa). This result conﬁrms that the fragmented eutectic-Si network of the HAZ is less effective in inhibiting dislocation slip than the ﬁne (MPC) and coarse (MPB) cellular zones, as described more fully in [46].

The T5 microstructure does not undergo macroscopic alterations due to the relatively low thermal exposure, keeping the cellular substructure of the AB alloy (Figure 7a,b) unaltered and relieving residual stress [47] (Figure 7). However, the high supersaturation of Si and Mg atoms in the Al lattice leads to the formation and coarsening of β-Mg2Si precursor phases and nano-sized Si precipitates inside the α-Al cells [48,49]. Then, nanometric Si precipitates in T5 show larger dimensions than AB (Figure 7c,d).

## Page 7

Materials 2023, 16, 2006

## 7 of 28

Instead, the T6R and T6B heat treatments completely erase the MP structure by thermally-activated diffusion processes (Figure 4b). High TSHT leads to the fragmenta- tion and dissolution of the eutectic-Si network and the growth of the initial nano-sized Si particles by the Ostwald ripening mechanism [50]. As a result, the Si network begins to shrink while the nano-sized Si precipitates grow by coalescence, thus forming a homoge- nous distribution of spheroidal Si particles within the α-Al matrix (Figure 8), whose size increases with increasing the TSHT or extending the tSHT [30]. Consequently, moving from T6R (SHT at 510 ◦C for 10 min) to T6B (SHT at 540 ◦C for 1 h), the Si particle average area increases from 0.14 µm2 to 0.55 µm2, while their density decreases from 1.48 particles/µm2

to 0.28 particles/µm2 (Figure 8).

(a) (b)

Figure 6. Superimposed OM acquisition of the microstructure and nanoindentation matrix for the AB alloy processed by Matlab® software (version R2022b) (a). High-magniﬁcation image of the HAZ (b), highlighted in (a) by the dashed blue box.

AB T5

(a) (b)

Figure 7. Cont.

## Page 8

Materials 2023, 16, 2006

## 8 of 28

## 84 µm

## 95 µm

217 µm

118 µm

## 89 µm

## 63 µm

(c) (d)

Figure 7. High-magniﬁcation FEG-SEM images of the cellular structure in transversal cross-section: AB (a,c), and T5 (b,d). Microstructures are comparable, but a higher density of coarser Si nanoparticles is observable in the T5 alloy.

(a) (b)

Figure 8. Differences in Si particle size and distribution between T6R (10 min at 510 ◦C (SHT), and 6 h at 160 ◦C (AA)) (a) and T6B (1 h at 540 ◦C (SHT) and 4 h at 160 ◦C (AA)) (b).

The smaller size and more homogeneous distribution of Si particles in T6R lead to a more uniform local mechanical behavior. The indentation map representative of the T6R samples (Figure 9a) shows hardness values between 1.3 GPa and 1.4 GPa with negligible data scatter. In contrast, the T6B shows high differences in hardness between Si particle-free zones (H = 1.1–1.2 GPa) and the zones characterized by large Si particles or Si particle clusters (H = 1.5–1.8 GPa) (Figure 9b).

#### 3.1.2. EBSD Analysis

Inverse Pole Figure (IPF), Pole Figures (PF), and IPF maps (Figure 10) provide detailed information on the grain size and texture of the L-PBF AlSi10Mg alloy.

## Page 9

Materials 2023, 16, 2006

## 9 of 28

(a) (b)

Figure 9. Superimposed OM acquisition of the microstructure and nanoindentation matrix for T6R (a) and T6B (b) processed by Matlab© software.

(a) (b)

(c) (d)

Figure 10. Cont.

## Page 10

Materials 2023, 16, 2006

## 10 of 28

(e) (f)

(g) (h)

Figure 10. IPF maps, PF, and IPF of the L-PBF AlSi10Mg alloy in AB (a,b). T5 (c,d), T6R (e,f), and T6B (g,h). In GB maps, the misorientation values higher than 15◦are marked by black lines, while lower misorientation was characterized only by a variation in color intensity.

Directional solidiﬁcation into the MP causes a preferential crystallographic texture oriented along the building Z-direction [51]. As described by Liu et al. [7], the 67◦rotation in each layer during printing does not promote signiﬁcant microstructural differences between the plane parallels to the building direction (XZ and YZ planes) (Figure 4a). Therefore, the EBSD analysis in this work focuses on only one plane, more precisely, the XZ plane.

The IPF map of the AB samples (Figure 10a) shows columnar grains aligned with the centerline of the MP, following the heat ﬂux orientation during the printing process, and smaller equiaxial grains located along the MPBs as a consequence of the partial remelting of the previously solidiﬁed layer. In particular, the layer-by-layer deposition strategy inﬂuences the epitaxial grain growth and promotes a preferentially oriented crystallographic texture aligned with the heat ﬂow direction [52].

PF and IPF (Figure 10b) reveal the predominant 〈001〉orientation of the columnar grains along the building direction, as evidenced by the red zones at the extremes of the Z-axis of the PF and the high intensities of the orientation 〈001〉in the IPF. The cell solidiﬁcation mode of cubic materials occurs along the 〈001〉direction, characterized by a higher accommodation coefﬁcient than other crystallographic directions of the FCC structure [7], and promotes the 〈001〉columnar grain texture. Nevertheless, the columnar grains are not perfectly parallel to the building direction, tilting some degrees from the Z-axis due to the inﬂuence of the heat ﬂow direction, as described in [52]. In addition, the randomization introduced by the rotating scanning strategy to increase the bulk material’s

## Page 11

Materials 2023, 16, 2006

## 11 of 28

density induces a texture component along the Y-axis due to the presence of equiaxed grains along the MPBs and a more isotropic microstructure, as also reported by Qin et al. [38] and Paul et al. [8].

The effects of the heat treatment on the grain structure of the L-PBF AlSi10Mg alloy are described in Figure 10c–h. The distribution of the 〈001〉-oriented grains in T5 shows comparable characteristics to the AB (Figure 10c,d). In contrast, slight variations character- ize T6R and T6B (Figure 10e–h). In particular, T6R and T6B heat treatments did not alter elongated grains’ morphology and texture; the preferential 〈001〉texture orientation along the building direction remains, and the elongated grains’ morphology does not change, even if a higher density of small equiaxed grains enhances the ﬁber texture component perpendicular to the Z-axis. During SHT, the high content of Si along cell boundaries of the L-PBF AlSi10Mg alloy may induce thermal stresses caused by the thermal expansion coefﬁ- cient mismatch between Al and Si. The stresses encourage dislocation formation, which can act as nucleation sites for grain recovery [53]. Therefore, the Si particle spheroidization leads to a gradual increase in the number of the sub-grain structures within the columnar grain and a higher number of high-angle boundaries (HAGBs, with a misorientation angle higher than 15◦), especially along the MPBs, as described in a previous study [54]. T6B shows the more visible effects: the high temperatures (540 ◦C) and long soaking times (1 h) promote a signiﬁcant recovery process [5] observable in a more homogeneous and randomized distribution of the 〈001〉texture orientation along the Z-axis and Y-axis in PF, and weak 〈011〉and 〈101〉texture components in IPF (Figure 10h), as described in [38]. As the TSHT increases, sub-grains can develop from a higher dislocation density due to the differential expansion between Al and Si particles increasing, further emphasized as the Si particle size increases. Therefore, more severe SHT conditions promote larger Si particles, which increase the number of the sub-grain structures measured by the grain-size analysis, as reported by Alghamdi et al. in [5] and the Authors in [54].

### 3.2. In-Situ Tensile Test

#### 3.2.1. Fracture Mechanism Analysis

In light of the microstructural and EBSD analyses, the hierarchical microstructure of the AB and T5 alloys can be schematized as in Figure 11. The branched cellular structure grows within the columnar grains parallel to the preferred crystallographic directions, aligning with the grain texture orientation (Figure 11b). The overlapping of low resis- tance areas of the hierarchical microstructure (grain boundaries (GBs), MPBs, and HAZs)) to the eutectic-Si network (Figure 11b,c) promotes crack propagation along predeﬁned preferential directions.

AB and T5 show negligible necking (Figure 12a–d). However, they are characterized by different crack propagation paths based on the building direction. In AB-H and T5-H samples (Figure 12a,c), the cracks propagate along the plane perpendicular to the building layers, leading to mixed inter- and intra-MP fracture modes. In contrast, AB-V and T5- V samples (Figure 12b,d) are characterized mainly by fracture propagation along the MPBs. In this case, the inter-layer and inter-MP fracture modes conﬁrm the inﬂuence of the load and building orientations on failure mechanisms and mechanical properties, as described in [8,17].

In AB-V and T5-V samples, cracks nucleate from a lack-of-fusion (LoF); as the load increases, failure propagation occurs in the coarser and inhomogeneous microstructure of the MPBs and HAZs, characterized by lower strength properties (Figure 13a,b). This mechanism highly reduces the inﬂuence of grain texture orientation. The main crack devel- ops by connecting the micro-cracks and voids due to the eutectic-Si network’s breakage and smaller gas pores (Figure 13c,d). The intertwined morphology of the microstructure, generated by the scan strategy and the random distribution of the pores, induces a fracture path not perfectly perpendicular to the load direction (Figure 13b).

## Page 12

Materials 2023, 16, 2006

## 12 of 28

(a)

(b) (c)

Figure 11. Light optical microscopy (LOM) image of the XZ plane (a). Scheme of the preferential orientation of the single microstructural components inside the MP (b): misorientation of the cellular substructure between adjacent columnar grains and preferential crack propagation paths (c).

H-samples V-samples

AB

(a)

(b)

T5

(c)

(d)

Figure 12. OM images of the fracture area of the in-situ tensile samples: AB (a,b); T5: TAA = 160 ◦C tAA = 4 h (c,d).

## Page 13

Materials 2023, 16, 2006

## 13 of 28

Figure 13. Crack propagation in the T5-V sample. Fracture propagates through the coarser structure (a) and along the MPBs (b). Details of the severe plastic deformation at the crack tip (c,d). Red arrows indicate the eutectic-Si network’s breakage and crack formation through the softer Al phase.

Under high local stresses localized at the crack tip, the elastoplastic behavior of the Si and Al phases leads to the rupture of the eutectic-Si network and detachment along the α-Al cell edges (Figure 14). In particular, the void initiation at the Si network/α-Al cell interface is an energetic process where a threshold value of work “W” is necessary to create the crack between the aggregated second phase and the Al matrix (Equation (2)). W depends on three factors, i.e., the surface energy of the matrix γAl, the surface energy of the aggregate second phase γSi, and the interface energy γAl-Si [13].

W ∝γAl + γSi + γ(Al−Si) (2)

The coarser α-Al cell and the thinner eutectic-Si network along the MPBs increase the strain ﬁeld in the proximity of the second phase due to the difference in the lattice parameters between Si and Al, promoting the loss of coherency between the hard-Si phase and the soft-Al matrix [17]. This condition increases the contribution of the γAl-Si value, thus reducing the work necessary to nucleate a void at the α-Al/Si interface (Figure 14b). Due to the fragmented Si-eutectic network, the unfavorable stress state condition in the HAZ further emphasizes this phenomenon [4].

## Page 14

Materials 2023, 16, 2006

## 14 of 28

Figure 14. Fracture propagation in the AB-V sample. The crack tip is located in the coarser microstruc- ture of the MPBs (a); detail of the fracture propagation (b). White circles indicate the void formation at the Si network/α-Al cell interface along the MPBs and HAZs.

An example of the crack paths occurring in AB-H and T5-H samples is shown in Figure 15a–c. The crack nucleates from an LoF (Figure 15a) and, during the ﬁrst stages of growth, propagates perpendicular to the load direction along MPBs and HAZs (Figures 15b and 16a). Then, the crack deﬂects in the MPC and grows along the columnar grain boundaries (Figures 15c and 16).

Figure 15. Fracture propagation within the T5-H samples. Large LoF defect is identiﬁed at the MP’s intersection zone (a). As the load increases, the crack propagates perpendicular to the load direction (b), and continues along favorable-oriented planes (c).

A detail of the crack tip (Figure 16c) is reported in Figure 17. It shows: (i) the de- formation of the material along the GBs, probably in correspondence with low-angle boundaries [19], (ii) the eutectic-Si network’s breakage and the formation of voids at the interface between the Si and Al phase, and (iii) the growth of the microcracks through the softer Al phase to form small secondary cracks.

## Page 15

Materials 2023, 16, 2006

## 15 of 28

Figure 16. Detail of the fracture propagation (T5-H) reported in Figure 15: crack tip propagates as the load increases (a); fracture deviates toward the MPC of the overlying layer (b), crosses the MPB, characterized by a coarse microstructure (c), and continues toward the MPC of the overlying layer (d).

Figure 17. Detail of the intensiﬁed stress at the crack tip (white circle in Figure 16c). Red arrows show the formation of voids at the Al/Si interface and the crack through the softer Al phase. Yellow arrows indicate the intense plastic deformation at the crack tip.

In Figure 18a, cracks close to the fracture surface of the AB-H sample can be observed. Focusing on the secondary crack highlighted in Figure 18b, crack propagation initially occurs perpendicular to the load direction along the HAZ and the MPB, then deviates towards the MPC along the GBs and ﬁnally further changes its growth direction following the MPB, with a crack growth mechanism comparable to the T5-H. Furthermore, due to the stress intensiﬁcation at the crack tip, the fractured eutectic-Si network and voids at the interface between the Si and Al phase are observable.

## Page 16

Materials 2023, 16, 2006

## 16 of 28

Figure 18. AB-H sample. Crack formation along the GBs close to the fracture surface (a). Crack propagation along favorable grain direction within the MPC (b). White dotted lines highlight the MPBs. Yellow arrows indicate the solidiﬁcation direction of the cellular substructure. Red arrows show the formation of voids at the Al/Si interface and cracks through the softer Al phase.

In view of these observations for AB and T5, the HAZs, MPBs, and GBs represent the preferential crack propagation paths aligned to the maximum shear stress direction. The grain orientation at about 45◦to the load direction promotes high local deformation and, consequently, the nucleation of voids and cracks in the softer Al phase in the eutectic-Si network. These ﬁndings agree with [14,17]: grain texturing and shear stress direction deeply affect the crack propagation direction.

Unlike AB and T5, T6R and T6B (Figure 19a–d) show signiﬁcant necking in both building directions. While the interconnected eutectic-Si network (AB and T5) fosters damage, the spheroidal morphology of the Si particles delays the void nucleation, which requires higher local plastic deformation at the Al matrix/Si particles interface. This process increases the alloy’s ductility [32]. In particular, T6R (Figure 19a,b) shows higher necking compared to T6B (Figure 19c,d) due to the more homogeneous distribution of ﬁner Si particles [30].

Higher plastic strain in T6B and T6R allows a more accurate observation of grain orientation inﬂuence on material deformation. In particular, the T6R-H, T6B-H, T6R-V, and T6B-V samples (Figure 19a–d) exhibit different strain levels based on the inﬂuence of building orientation and microstructure on mechanical behavior.

As schematized in Figure 20, the V-oriented specimens have a more signiﬁcant strain than the H-oriented ones due to the favorable orientation of the grain within the MP. In particular, a load direction perpendicular to the building direction (Figure 20b) promotes mutual sliding along the GBs in an unfavorable direction to the load. This condition promotes a lower plastic deformation and generates depressions and protrusions in bulk material (Figure 21a,c). For a building direction parallel to the load direction condition (Figure 20c), the applied load encourages the grain to slide along favorably oriented GBs, creating ripples in the bulk material (Figure 21b,d).

## Page 17

Materials 2023, 16, 2006

## 17 of 28

H-samples V-samples

T6R

(a)

(b)

T6B

(c)

(d)

Figure 19. OM images of the fracture area of the in-situ tensile samples. T6R: TSHT = 510 ◦C, tSHT = 10 min, TAA = 160 ◦C, tAA = 6 h (a,b); T6B: TSHT = 540 ◦C, tSHT = 1 h, TAA = 160 ◦C, tAA = 4 h (c,d).

Figure 20. Initial grain structure conﬁguration (a). Evolution of the grain structure under tensile load: grain sliding (b) and mutual grain spacing (c).

## Page 18

Materials 2023, 16, 2006

## 18 of 28

H-samples V-samples

T6R

(a)

(b)

T6B

(c)

(d)

Figure 21. Details of the fracture surface in the T6R (a,b) and T6B (c,d) samples. Higher ductil- ity in T6R further emphasizes the effects of plastic deformation. Red arrows indicate columnar grains moving away from each other or sliding along the GBs, while red dotted lines (a,c) highlight the MP outline.

T6R has different crack propagation mechanisms compared to AB and T5. In particular, the microstructural homogenization introduced by the T6R heat treatment minimizes differences in the crack propagation path between different building orientations (T6R-H and T6R-V). The composite-like microstructure delays the nucleation of cracks from LoF or gas pores, which undergo signiﬁcant deformation before crack nucleation and propagation induced by stress intensiﬁcation. The evolution in size and morphology of a defect during the load application is reported in Figure 22. Even though the applied load exceeds the UTS value (Figure 22b), only small cracks develop perpendicularly to the loading direction from the crack tip. Therefore, the crack propagation only affects low-strength areas characterized by a high density of tiny pores, free-Si particle zone, and large Si particle clusters. In these regions, the highly localized plastic deformation induces the formation of voids at the Si particles/α-Al matrix interface and micro-cracks (Figure 22c,d). However, no crack of Si particles is observed.

The differences in elastoplastic behavior between harder Si particles and the softer Al matrix induce decohesion at the Si particles/α-Al matrix interface and consequent void formation. Furthermore, the high local plastic ﬂow with increasing loading ampliﬁes the inhomogeneous stress state developed around the larger Si particles.

In AB and T5, the leading crack connects the numerous micro-cracks and voids by the eutectic-Si network’s breakage, mainly in the MPBs, HAZs, and GBs. In contrast, the T6R microstructure forces the crack propagation following clusters of larger Si particles or free-Si particle zone. This process leads to a more tortuous and difﬁcult crack path which, together with the increased ductility of the Al matrix, improves the crack propagation resistance of the alloy [25–29].

## Page 19

Materials 2023, 16, 2006

## 19 of 28

Figure 22. Failure mechanism in the T6R microstructure (T6R-H sample). Defect evolution during in-situ testing (a,b). White arrows highlight strongly localized deformation in the region between the defects as the tensile load increases. High-magniﬁcation images at the crack tip (c,d). Yellow arrows indicate regions with large Si particle clusters (limited hindering dislocation motion). Red arrows indicate secondary cracks.

T6B shows the exact mechanism described for T6R (Figure 23). During loading, pores and LoFs deform and grow while cracks develop at the crack tip, where the highest stresses are present, connecting neighboring voids (Figure 23b). Finally, the coalescence phenomena among adjacent pores lead to forming of a more extensive defect (Figure 23c).

T6B shows a lower plastic deformation and ductility than T6R (Figure 19) due to the presence of coarser Si particles. Under load, they detach easily from the Al matrix, fracturing due to intensiﬁed stresses at the crack tip and dislocation pile-up at the Al/Si interface (Figure 24), as reported in [24].

However, in-situ images of T6 samples do not provide appreciable information on the effects of the GB orientation and Si particle distribution on the crack path, as suggested by the fracture surface analysis (Section 3.2.2).

## Page 20

Materials 2023, 16, 2006

## 20 of 28

Figure 23. Void coalescence within the T6B-V sample. Separated voids (1, 2, and 3) (a); deformation and coalescence of the voids 1 and 2 (b); formation of a single large void (c). Dashed red circle highlights the zone of intensiﬁed stress at the crack tip and junction between the pores.

Figure 24. Void coalescence within the T6B-H sample (a). Detail of the void coalescence and Si particle cracking at the crack tip caused by intensiﬁed stresses (b); detail of Si particle cracking (c). White circle indicates a highly deformed zone. Red arrows indicate fractured Si particles.

## Page 21

Materials 2023, 16, 2006

## 21 of 28

Figure 25 schematizes the failure mechanisms of the analyzed microstructures. The high strength of AB and T5 is due to the load-bearing capacity of the eutectic-Si network. However, extensive damage nucleates at a low strain on the eutectic-Si network since the Si phase is interconnected and cannot accommodate high strain before failure. Upon loading, the dislocation pile-up in the Al matrix close to the Si-rich interface leads to stacking faults resulting in twinning in the Si-rich cell boundaries and the formation of voids [31]. Once crack propagation starts from defects, the high stresses at the crack tip ﬁrst lead to the eutectic-Si network fragmentation (Figures 13 and 17), then stress transfers to the enclosed Al cells and undamaged network (Figure 25a). The crack grows by void coalescence mainly occurs in MPBs and HAZs (Figure 14) or along GBs (Figure 16), leading to sample failure.

In contrast, the composite-like microstructure induced by the T6 heat treatment can accommodate high strain before crack nucleation because the Si morphology reduces the stress concentration at the Si/Al matrix interface, leading to plastic ﬂow through the Al matrix and GB sliding (Figure 21). Cracks nucleate from defects and grow by connecting voids at the Si particle/Al matrix interface or failed particles (Figure 25b,c). Therefore, this damage mechanism highly depends on Si particle size and distribution. Small and well-distributed Si particles induce a lower stress concentration than large ones and contain a statistically lower density of internal defects reducing the probability of void formation and Si particle failure. For this reason, fractured Si particles are observed only in T6B (Figure 25c). In contrast, in T6R (Figure 25b), crack growth occurs mainly in correspondence with Si particle clusters or large Si particles.

Unload Low stress High stress

Fractured eutectic-Si network

α-Al cells

AB

& T5

network Nano-sized Si particles

Eutectic-Si

(a)

Crack propagation Grain Boundaries

Void formation at

Si/Al interface

T6R

(b)

Small spheroidal Si particles Crack propagation Void formation at

Si/Al interface

Figure 25. Cont.

## Page 22

Materials 2023, 16, 2006

## 22 of 28

T6B

Void formation at

Si/Al interface

Large spheroidal Si particles

Crack propagation Fractured Si particle

(c)

Increasing Load

Figure 25. Failure evolution scheme characterizing different microstructures: eutectic-Si network fracturing and void formation and coalescence at Al cell/Si network interface (AB and T5) (a); void nucleation at Al matrix/Si particles interface (T6R and T6B) (b,c) and fractured Si particles (T6B) (c), and propagation through shear bands (T6R and T6B) (b,c).

#### 3.2.2. Fracture Surface Analysis

Fracture surfaces of the AB-V and T5-V samples (Figure 26) show step-like features (Figure 26b,f) due to inter-layer crack propagation. During failure, cracks extend mainly along the MPBs and HAZs, showing evidence of the scan strategy on the fracture surface, as observed in Figure 14. Instead, the AB-H and T5-H samples do not show marks of the scan strategy on the fracture surface, thus indicating a more tortuous trans-track fracture propagation mechanism (Figure 26a,e). As reported in Figure 15, the crack propagates both along the MPBs and HAZs and through the MPs.

At higher magniﬁcation (Figure 26c,d,g,h), fracture surfaces show shallow dimples induced by plastic deformation and are associated with the detachment of Al cells from the edges of the eutectic-Si network. The Si-rich boundaries impede dislocation motion, thereby increasing the strength of the material. With increasing load, plastic deformation occurs in the Al-matrix, debonding at the Si-rich cell interface. This phenomenon leads to the formation of dimples comparable to the cell sizes. The AB-H and T5-H samples show elongated dimples inclined to the tensile direction (Figure 26c,g), which follow crack deﬂection in the MPC and propagation along GBs with an orientation of approximately 45◦

to the load direction (Figures 15c and 16). Cup-and-cone-type dimples, instead, characterize the fracture surfaces of the AB-V and T5-V samples (Figure 26d,h).

Even though the T6 heat treatment promotes a microstructural rearrangement and deletes the MPBs and HAZs [36,48], some scan track marks are still observed (Figure 27a,b,e,f), in agreement with Girelli et al. [29]. The different Si content in the AB microstructure between the inhomogeneous and fragmented eutectic-Si network in the MPB and HAZ structures and the high density of small equiaxed grains in MPC (Figure 5) lead to slight differences in the distribution, size, and amount of Si particles [5,55], and play a leading role in crack growth in T6 alloys.

## Page 23

Materials 2023, 16, 2006

## 23 of 28

H-samples V-samples

Scan tracks

MPBs

(a)

(b)

AB

Sheared dimples

Cup-and-cone-type dimples

Submicrometric dimples

Submicrometric dimples

(c)

(d)

MPBs

T5

Scan tracks

(e)

(f)

Figure 26. Cont.

## Page 24

Materials 2023, 16, 2006

## 24 of 28

Sub-micrometric dimples Sub-micrometric dimples

Figure 26. Fracture surfaces at different magniﬁcations of AB-H (a,c), AB-V (b,d), T5-H (e,g), and T5-V (f,h).

|  | Fine Si particles Micrometric dimples |  |
| --- | --- | --- |
| (c) |  |  |

|  | Fine Si particles Micrometric dimples |  |
| --- | --- | --- |
| (d) Scan tracks |  |  |
|  | Scan tracks |  |

T6B

(e)

(f)

## Page 25

Materials 2023, 16, 2006

## 25 of 28

( ) ( )

Cracked Si particles

Cracked Si particles

Micrometric dimples

Micrometric dimples

(g)

(h)

Figure 27. Fracture surfaces at different magniﬁcations of T6R-H (a,c), T6R-V (b,d), T6B-H (e,g), and T6B-V (f,h).

At higher magniﬁcation, T6B and T6R show a completely ductile failure mode, charac- terized by deep dimples (Figure 27c,d,g,h). However, the dimples in T6B (Figure 27g,h) are more extensive and profound than those observed in T6R (Figure 27c,d). Large and failed Si particles and clusters of Si particles induce a concentration of the plastic ﬂow in correspondence with the particles’ borders, resulting in large dimples (Figure 27g,h). In T6R, the homogeneous distribution of small and intact Si particles induces a more uniform plastic deformation, thus leading to ﬁner dimples (Figure 27c,d).

## 4. Conclusions

This study investigated the inﬂuence of microstructure on the fracture mechanisms of the L-PBF AlSi10Mg alloy. In-situ tensile tests were performed on AB and heat-treated conditions: T5 (AA at 160 ◦C for 4 h), T6R (rapid SHT at 510 ◦C for 10 min followed by AA at 160 ◦C for 6 h), and T6B (SHT at 540 ◦C for 1 h followed by AA at 160 ◦C for

## 4 h). Failure mechanisms were analyzed to highlight the different microstructures’ role

in damage mechanisms, crack initiation, and propagation on samples characterized by different reciprocal load/building orientations. The following conclusions can be drawn: • AB and T5 alloys show a marked local microstructural anisotropy: lower hardness characterizes HAZs and MPBs, which are less effective in inhibiting dislocation slip than the MPC. The T6 heat treatment homogenizes the microstructure and local mechanical behavior. • AB and T5 alloys present similar fracture paths, which develop preferentially along the coarser and inhomogeneous zones (MPBs and HAZs). Cracks nucleate from the defects and propagate propagates through the eutectic-Si network, accelerating sample failure. The hard Si-rich phase of the eutectic network limits the plastic behavior, promoting strain localization at the Al/Si interface. • The T6 alloy can be considered an Al matrix incorporating a hard secondary Si-phase in globular form. The crack propagates from the defects by a void-sheet scenario dominated by the Si particle features, such as shape, size, and distribution, involving the coalescence of the inner pores and voids at the Si particles/α-Al matrix interface. • The fracture stress of the Si particles and the detachment modes from the α-Al ma- trix highly depend on Si particle characteristics. Coarser Si particles reduce the T6 alloy’s ductility, as in the T6B alloy, due to the high-stress state at the Si particle/α-Al matrix interface. • AB and T5 vertical samples exhibit step-like features due to the crack propagation along the MPBs and HAZs. Conversely, AB and T5 horizontal samples do not show

## Page 26

Materials 2023, 16, 2006

## 26 of 28

signiﬁcant marks of scan strategy on the fracture surface due to a more tortuous, trans- track fracture propagation mechanism. Shallow dimples formed by the detachment of the Al cells from the eutectic-Si network characterize both conditions. • Deep dimples characterize the T6 failure mode. In the T6B alloy, coarse and inhomo- geneously distributed Si particles form large and very deep dimples, while in the T6R one, the ﬁner Si particles are less prone to fracture, forming smaller dimples. Moreover, the features of some scan track marks are still observed, suggesting that even after the T6 heat treatment, the inhomogeneous Si phase distribution in MPBs and HAZs may play a role in crack growth.

Author Contributions: Conceptualization, G.D.E., A.M. and E.G.; methodology, G.D.E., E.G. and J.B.; validation, A.M. and E.G.; investigation, J.B. and G.D.E.; data curation, G.D.E. and A.M.; writing—original draft preparation, G.D.E. and A.M.; writing—review and editing, G.D.E., A.M., J.B., L.C. and E.G.; supervision, L.C.; project administration, A.M. and C.M.; funding acquisition, A.M. and C.M. All authors have read and agreed to the published version of the manuscript.

Funding: Funded by the European Union—NextGenerationEU (National Sustainable Mobility Center CN00000023, Italian Ministry of University and Research Decree n. 1033-17/06/2022, Spoke 11—Innovative Materials & Lightweighting, as well as within Ecosystem for Sustainable Transition in Emilia-Romagna, ECS_00000033, CUP: B33D21019790006). The opinions expressed are only those of the authors and should not be considered representative of the European Union or the European Commission’s ofﬁcial position. Neither the European Union nor the European Commission can be held responsible for them.

Conﬂicts of Interest: The authors declare no conﬂict of interest.

References

1. Vafadar, A.; Guzzomi, F.; Rassau, A.; Hayward, K. Advances in Metal Additive Manufacturing: A Review of Common Processes, Industrial Applications, and Current Challenges. Appl. Sci. 2021, 11, 1213. [CrossRef] 2. Ravindra, E.G.; Vishnu, D.W. A review on process parameters, microstructure and mechanical properties of additively manufac- tured AlSi10Mg alloy. Mater. Today: Proc. 2023, 72, 966–986. 3. Godina, R.; Ribeiro, I.; Matos, F.; Ferreira, B.T.; Carvalho, H.; Peças, P. Impact Assessment of Additive Manufacturing on Sustainable Business Models in Industry 4.0 Context. Sustainability 2020, 12, 7066. [CrossRef] 4. Zhao, L.; Song, L.; Santos Macías, J.G.; Zhu, Y.; Huang, M.; Simar, A.; Li, Z. Review on the correlation between microstructure and mechanical performance for laser powder bed fusion AlSi10Mg. Addit. Manuf. 2022, 56, 102914. [CrossRef] 5. Alghamdi, F.; Song, X.; Hadadzadeh, A.; Shalchi-Amirkhiz, B.; Mohammadi, M.; Haghshenas, M. Post heat treatment of additive manufactured AlSi10Mg: On silicon morphology, texture and small-scale properties. Mater. Sci. Eng. A 2020, 783, 139296. [CrossRef] 6. Takata, N.; Kodaira, H.; Sekizawa, K.; Suzuki, A.; Kobashi, M. Change in microstructure of selectively laser melted AlSi10Mg alloy with heat treatments. Mater. Sci. Eng. A 2017, 704, 218–228. [CrossRef] 7. Liu, X.; Zhao, C.; Zhou, X.; Shen, Z.; Liu, W. Microstructure of selective laser melted AlSi10Mg alloy. Mater. Des. 2019, 168, 107677. [CrossRef] 8. Paul, M.J.; Liu, Q.; Best, J.P.; Li, X.; Kruzic, J.J.; Ramamurty, U.; Gludovatz, B. Fracture resistance of AlSi10Mg fabricated by laser powder bed fusion. Acta Mater. 2021, 211, 116869. [CrossRef] 9. Wu, J.; Wang, X.Q.; Wang, W.; Attallah, M.M.; Loretto, M.H. Microstructure and strength of selectively laser melted AlSi10Mg. Acta Mater. 2016, 117, 311–320. [CrossRef] 10. Prashanth, K.G.; Eckert, J. Formation of metastable cellular microstructures in selective laser melted alloys. J. Alloy. Compd. 2017, 707, 27–34. [CrossRef] 11. Kotadia, H.R.; Gibbons, G.; Das, A.; Howes, P.D. A review of Laser Powder Bed Fusion Additive Manufacturing of aluminium alloys: Microstructure and properties. Addit. Manuf. 2021, 46, 102155. [CrossRef] 12. Ponnusamy, P.; Rahman Rashid, R.A.; Masood, S.H.; Ruan, D.; Palanisamy, S. Mechanical Properties of SLM-Printed Aluminium Alloys: A Review. Materials 2020, 13, 4301. [CrossRef] [PubMed] 13. Delahaye, J.; Tchuindjang, T.; Lecomte-Beckers, J.; Rigo, O.; Habraken, A.M.; Mertens, M. Inﬂuence of Si precipitates on fracture mechanisms of AlSi10Mg parts processed by Selective Laser Melting. Acta Mater. 2019, 175, 160–170. [CrossRef] 14. Shifeng, W.; Shuai, L.; Qingsong, W.; Yan, C.; Sheng, Z.; Yusheng, S. Effect of molten pool boundaries on the mechanical properties of selective laser melting parts. J. Mater. Process. Technol. 2014, 214, 2660–2667. [CrossRef] 15. Kok, Y.; Tan, X.P.; Wang, P.; Nai, M.L.S.; Loh, N.H.; Liu, E.; Tor, S.B. Anisotropy and heterogeneity of microstructure and mechanical properties in metal additive manufacturing: A critical review. Mater. Des. 2018, 139, 565–586. [CrossRef]

## Page 27

Materials 2023, 16, 2006

## 27 of 28

16. Kimura, T.; Nakamoto, T.; Mizuno, M.; Araki, H. Effect of silicon content on densiﬁcation, mechanical and thermal properties of Al-xSi binary alloys fabricated using selectively laser melted. Mater. Sci. Eng. A 2017, 682, 593–602. [CrossRef] 17. Xiong, Z.H.; Liu, S.L.; Li, S.F.; Shi, Y.; Yang, Y.F.; Misra, R.D.K. Role of Melt pool boundary condition in dertermining the mechanical properties of selective laser melting AlSi10Mg alloy. Mater. Sci. Eng. A 2019, 740–741, 148–156. [CrossRef] 18. Domfang Ngnekou, J.N.; Nadot, Y.; Henaff, G.; Nicolai, J.; Kan, W.H.; Cairney, J.M.; Ridosz, L. Fatigue properties of AlSi10Mg produced by Additive Layer Manufacturing. Int. J. Fatigue 2019, 119, 160–172. [CrossRef] 19. Patakham, U.; Palasay, A.; Wila, P.; Tongsri, R. MPB characteristics and Si morphologies on mechanical properties and fracture behavior of SLM AlSi10Mg. Mater. Sci. Eng. A 2021, 821, 141602. [CrossRef] 20. Li, W.; Li, S.; Liu, J.; Zhang, A.; Zhou, Y.; Wei, Q.; Yan, C.; Shi, Y. Effect of heat treatment on AlSi10Mg alloy fabricated by selective laser melting: Microstructure evolution, mechanical properties and fracture mechanism. Mater. Sci. Eng. A 2016, 663, 116–125. [CrossRef] 21. Fiocchi, J.; Bifﬁ, C.A.; Colombo, C.; Vergani, L.M.; Tuissi, A. Ad Hoc Heat Treatments for Selective Laser Melted Alsi10mg Alloy Aimed at Stress-Relieving and Enhancing Mechanical Performances. JOM 2020, 72, 1118–1127. [CrossRef] 22. Fite, J.; Prameela, S.E.; Slotwinski, J.A.; Weihs, T.P. Evolution of the microstructure and mechanical properties of additively manufactured AlSi10Mg during room temperature holds and low temperature aging. Addit. Manuf. 2020, 36, 101429. 23. Zhang, H.; Wang, Y.; Wang, J.J.; Ni, D.R.; Wang, D.; Xiao, B.L.; Ma, Z.Y. Achieving superior mechanical properties of selective laser melted AlSi10Mg via direct aging treatment. J. Mater. Sci. Technol. 2022, 108, 226–235. [CrossRef] 24. Park, T.H.; Baek, M.S.; Hyer, H.; Sohn, Y.; Lee, K.A. Effect of direct aging on the microstructure and tensile properties of AlSi10Mg alloy manufactured by selective laser melting process. Mater. Charact. 2021, 176, 111113. [CrossRef] 25. Lattanzi, L.; Merlin, M.; Fortini, A.; Morri, A.; Garagnani, G.L. Effect of Thermal Exposure Simulating Vapor Deposition on the Impact Behavior of Additively Manufactured AlSi10Mg Alloy. J. Mater. Eng. Perform. 2022, 31, 2859–2869. [CrossRef] 26. Padovano, E.; Badini, C.; Pantarelli, A.; Gili, F.; D’Aiuto, F. A comparative study of the effects of thermal treatments on AlSi10Mg produced by laser powder bed fusion. J. Alloy. Compd. 2020, 831, 154822. [CrossRef] 27. Iturrioz, A.; Gil, E.; Petite, M.M.; Garciandia, F.; Mancisidor, A.M.; San Sebastian, M. Selective laser melting of AlSi10Mg alloy: Inﬂuence of heat treatment condition on mechanical properties and microstructure. Weld World 2018, 62, 885–892. [CrossRef] 28. Casati, R.; Hamidi, M.N.; Coduri, M.; Tirelli, V.; Vedani, M. Effects of Platform Pre-Heating and Thermal-Treatment Strategies on Properties of AlSi10Mg Alloy Processed by Selective Laser Melting. Metals 2018, 8, 954. [CrossRef] 29. Girelli, L.; Tocci, M.; Gelﬁ, M.; Pola, A. Study of heat treatment parameters for additively manufactured AlSi10Mg in comparison with corresponding cast alloy. Mater. Sci. Eng. A 2019, 739, 317–328. [CrossRef] 30. Di Egidio, G.; Ceschini, L.; Morri, A.; Martini, C.; Merlin, M. A Novel T6 Rapid Heat Treatment for AlSi10Mg Alloy Produced by Laser-Based Powder Bed Fusion: Comparison with T5 and Conventional T6 Heat Treatments. Met. Mater Trans B 2022, 53, 284–303. [CrossRef] 31. Kim, D.K.; Hwang, J.H.; Kim, E.Y.; Heo, Y.U.; Woo, W.; Choi, S.H. Evaluation of the stress-strain relationship of constituent phases in AlSi10Mg alloy produced by selective laser melting using crystal plasticity FEM. J. Alloy. Compd. 2017, 714, 687–697. [CrossRef] 32. Zhao, L.; Santos Macías, J.G.; Ding, L.; Idrissi, H.; Simar, A. Damage mechanisms in selective laser melted AlSi10Mg under as built and different post-treatment conditions. Mater. Sci. Eng. A 2019, 764, 138210. [CrossRef] 33. Bogdanoff, T.; Lattanzi, L.; Merlin, M.; Ghassemali, E.; Seifeddine, S. The inﬂuence of copper addition on crack initiation and propagation in an Al–Si–Mg alloy during cyclic testing. Materialia 2020, 12, 100787. [CrossRef] 34. Bogdanoff, T.; Lattanzi, L.; Merlin, M.; Ghassemali, E.; Jarfors, A.E.W.; Seifeddine, S. The complex interaction between microstruc- tural features and crack evolution during cyclic testing in heat-treated Al–Si–Mg–Cu cast alloys. Mater. Sci. Eng. A 2021, 825, 141930. [CrossRef] 35. Wang, Z.; Wu, W.; Qian, G.; Sun, L.; Li, X.; Correia, J.A.F.O. In-situ SEM investigation on fatigue behaviors of additive manufactured Al-Si10-Mg alloy at elevated temperature. Eng. Fract. Mech. 2019, 214, 149–163. [CrossRef] 36. Fousová, M.; Dvorský, D.; Michalcová, A.; Vojtˇech, D. Changes in the microstructure and mechanical properties of additively manufactured AlSi10Mg alloy after exposure to elevated temperatures. Mater. Charact. 2018, 137, 119–126. [CrossRef] 37. Mertens, A.; Dedry, O.; Reuter, D.; Rigo, O.; Lecomte-Beckers, J. Thermal Treatments of AlSi10Mg Processed By Laser Beam Melting. In Proceedings of the 26th International Solid Freeform Fabrication Symposium, Dayton, OH, USA, 23–26 June 2015. 38. Qin, H.; Fallah, V.; Dong, Q.; Brochu, M.; Daymond, M.R.; Gallerneault, M. Solidiﬁcation pattern, microstructure and texture development in Laser Powder Bed Fusion (L-PBF) of Al10SiMg alloy. Mater. Charact. 2018, 145, 29–38. [CrossRef] 39. ASTM E3-11(2017); Standard Guide for Preparation of Metallographic Specimens. ASTM International: West Conshohocken, PA, USA, 2017. 40. Voort, G.V. (Ed.) Metallography and Microstructures in ASM Handbook; ASM International: Geauga, OH, USA, 2004; Volume 9, pp. 294–312. 41. ASTM E407-07(2015)e1; Standard Practice for Microetching Metals and Alloys. ASTM International: West Conshohocken, PA, USA, 2015. 42. ISO 14577-1:2015; Metallic Materials—Instrumented Indentation Test for Hardness and Materials Parameters—Part 1: Test Method. International Organization for Standardization: Geneva, Switzerland, 2015. 43. Oliver, W.C.; Pharr, G.M. An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments. J. Mater. Res. 1992, 7, 1564–1583. [CrossRef]

## Page 28

Materials 2023, 16, 2006

## 28 of 28

44. ASTM E8-04; Standard Test Methods for Tension Testing of Metallic Materials. ASTM International: West Conshohocken, PA, USA, 2010. 45. Takata, N.; Liu, M.; Kodaira, H.; Suzuki, A.; Kobashi, M. Anomalous strengthening by supersaturated solid solutions of selectively laser melted Al–Si-based alloys. Addit. Manuf. 2020, 33, 101152. [CrossRef] 46. Di Egidio, G. Evaluation by nanoindentation of the inﬂuence of heat treatments and the consequent induced microstructure on the mechanical response of the heat-treated L-PBF AlSi10Mg alloy. Metall. Ital. 2022, 114, 8–16. 47. Di Egidio, G.; Ceschini, L.; Morri, A.; Zanni, M. Room- and High-Temperature Fatigue Strength of the T5 and Rapid T6 Heat-Treated AlSi10Mg Alloy Produced by Laser-Based Powder Bed Fusion. Metals 2023, 13, 263. [CrossRef] 48. Chen, S.; Tan, Q.; Gao, W.; Wu, G.; Fan, J.; Feng, Z.; Huang, T.; Godfrey, A.W.; Zhang, M.; Huang, X. Effect of heat treatment on the anisotropy in mechanical properties of selective laser melted AlSi10Mg. Mater. Sci. Eng. A 2022, 858, 144130. [CrossRef] 49. Sathishkumar, A.; Soundararajan, R.; Sivasankaran, S. Effect of Direct Aging on the Microstructure and Mechanical Behavior of AlSi10Mg Alloy: Casting Versus Selective Laser Melting. J. Mater. Eng. Perform. 2022. [CrossRef] 50. Di Egidio, G.; Morri, A.; Ceschini, L.; Tonelli, L. High-Temperature Behavior of the Heat-Treated and Overaged AlSi10Mg Alloy Produced by Laser-Based Powder Bed Fusion and Comparison with Conventional Al–Si–Mg-Casting Alloys. Adv. Eng. Mater. 2023, 2201238. [CrossRef] 51. Araújo, L.C.; Gabriel, A.H.G.; da Fonseca, E.B.; Avila, J.A.; Jardini, A.L.; Seno Júnior, R.; Lopes, E.S.N. Effects of build orientation and heat treatments on the tensile and fracture toughness properties of additively manufactured AlSi10Mg. Int. J. Mech. Sci. 2022, 213, 106868. [CrossRef] 52. Guan, J.; Jiang, Y.; Zhang, X.; Chong, X. Microstructural evolution and EBSD analysis of AlSi10Mg alloy fabricated by selective laser remelting. Mater. Charact. 2020, 161, 100179. [CrossRef] 53. Wei, P.; Chen, Z.; Zhang, S.; Fang, X.; Lu, B.; Zhang, L.; Wei, Z. Effect of T6 heat treatment on the surface tribological and corrosion properties of AlSi10Mg samples produced by selective laser melting. Mater. Charact. 2021, 171, 110769. [CrossRef] 54. Di Egidio, G.; Martini, C.; Börjesson, J.; Ghassemali, E.; Ceschini, L.; Morri, A. Dry sliding behavior of AlSi10Mg alloy produced by laser-based powder Bed Fusion: Inﬂuence of heat treatment and microstructure. Wear 2022, 516–517, 204602. [CrossRef] 55. Wang, L.F.; Sun, J.; Yu, X.L.; Shi, Y.; Zhu, X.G.; Cheng, L.Y.; Liang, H.H.; Yan, B.; Guo, L.J. Enhancement in mechanical properties of selectively laser-melted AlSi10Mg aluminum alloys by T6-like heat treatment. Mater. Sci. Eng. A 2018, 734, 299–310. [CrossRef]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.