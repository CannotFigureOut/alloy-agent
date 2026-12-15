## Page 1

Journal Pre-proof

Selective laser melting additive manufacturing of 7xxx series Al-Zn-Mg-Cu alloy: Cracking elimination by co-incorporation of Si and TiB2

S.Y. Zhou, Y. Su, H. Wang, J. Enz, T. Ebel, M. Yan

PII: S2214-8604(20)30830-7

DOI: https://doi.org/10.1016/j.addma.2020.101458

Reference: ADDMA 101458

To appear in: Additive Manufacturing

Received Date:

## 19 September 2019

Revised Date:

## 27 May 2020

Accepted Date:

## 12 July 2020

Please cite this article as: Zhou SY, Su Y, Wang H, Enz J, Ebel T, Yan M, Selective laser melting additive manufacturing of 7xxx series Al-Zn-Mg-Cu alloy: Cracking elimination by co-incorporation of Si and TiB2, Additive Manufacturing (2020), doi: https://doi.org/10.1016/j.addma.2020.101458

This is a PDF ﬁle of an article that has undergone enhancements after acceptance, such as the addition of a cover page and metadata, and formatting for readability, but it is not yet the deﬁnitive version of record. This version will undergo additional copyediting, typesetting and review before it is published in its ﬁnal form, but we are providing this version to give early visibility of the article. Please note that, during the production process, errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

© 2020 Published by Elsevier.

## Page 2

Selective laser melting additive manufacturing of 7xxx series Al-Zn-

Mg-Cu alloy:

Cracking elimination by co-incorporation of Si and TiB2

Journal Pre-proof

S.Y. Zhoua,b#, Y. Sua,b,# , H.Wang a, *, J. Enz,c T. Ebel,d M. Yanb,*

aGuangdong Provincial Key Laboratory of Micro/Nano Optomechatronics

Engineering, College of Mechatronics and Control Engineering, Shenzhen University,

Shenzhen518060, China.

bDepartment of Materials Science and Engineering Shenzhen Key Laboratory for

Additive Manufacturing of High-performance Materials, South University of Science

and Technology of China, 518055 Shenzhen, China

cDepartment of Laser Processing and Structural Assessment, Materials Mechanics,

Institute of Materials Research, Helmholtz-Zentrum Geesthacht, Max-Planck-Straße

1, 21052 Geesthacht, Germany

dDepartment of Materials Design and Characterization, Metallic Biomaterials,

Institute of Material Research, Helmholtz-Zentrum Geesthacht, 21502 Geesthacht,

Germany

*Corresponding authors‘ E-mail address: whao@szu.edu.cn; yanm@sustech.edu.cn

## Page 3

Graphical abstract

Journal Pre-proof

Highlights

 7xxx series of Al alloys can hot-crack when processed by selective laser

melting

 Submicron Si and TiB2 are added to Al-Zn-Mg-Cu alloy to overcome hot-cracking

 Modified alloy has high tensile (556 ±12 MPa) and yield strengths (455 ± 4.3

MPa)

 The alloy microstructure is refined after the incorporation of the two additives

 Fracture toughness is enhanced and solidification cracks are suppressed

## Page 4

Abstract: 7xxx Al alloys such as Al-Zn-Mg-Cu are typical lightweight materials of

excellent mechanical performance. Their near-net-shape manufacturing by selective

laser melting (SLM) additive manufacturing, however, remains challenging due to

hot-cracking prone nature of these alloys, when subjected to rapid solidification

Journal Pre-proof

during the SLM process. In this study, we propose that co-incorporation of submicron

Si and TiB2 to an Al-Zn-Mg-Cu alloy is capable to solve the long-standing problem

by reducing solidification shrinkage and, simultaneously, enhancing its fracture

toughness. Results show that solidification cracks indeed have been eliminated by the

co-incorporation, along with much-refined microstructure. The resultant mechanical

properties are high in ultimate tensile (556 ±12 MPa) and yield strengths (455 ± 4.3

MPa). For disclosing the underlying mechanism, analytical means including high-

resolution computer tomography, transmission electron microscopy and electron

backscatter diffraction, as well as finite element simulation have been employed. It is

aspired that the current approach can enable SLM to process critical engineering

materials such as the hard-to-weld Al-Zn-Mg-Cu alloys.

Keywords: Additive manufacturing (AM); Selective laser melting (SLM); 7xxx

aluminum alloys; Al-Zn-Mg-Cu.

#equal contribution to the study

## Page 5

## 1. Introduction

Al-Zn-Mg-Cu alloys belong to the 7xxx series Al alloys [1-3]. In their composition,

Mg and Zn contribute precipitation strengthening, while Cu promotes solid solution

hardening [1-3]. An T6 heat treatment further strengthens the alloys by manipulating

the GP zones [4,5]. Both together enable the Al-Zn-Mg-Cu alloys to become ones of

Journal Pre-proof

the advanced engineering materials with promising strength-to-weight ratios, whose

fracture strengths are mostly higher than 500 MPa but with rather low densities of ~

### 2.8 g/cm3, which are only ~1/3 of steels [1-5]. They have found important applications

in aerospace, automotive and, in some cases, the mould making industry such as with

the QC10 Al-Zn-Mg-Cu mould alloy developed for its better thermal conductivity and

associated higher production efficiency than tool steels such as P20 [6].

In terms of processing the Al-Zn-Mg-Cu alloys, forging and machining are the most

widely employed approaches [1-5]. Additive manufacturing (AM) by selective laser

melting (SLM) is an emerging technique capable to make complex geometry parts

into near-net-shapes, offering a rapid, highly flexible and a mouldless alternative to

the conventional methods for manufacturing metallic materials including the Al-Zn-

Mg-Cu alloys [7-14]. It is known, however, that SLM of the Al-Zn-Mg-Cu alloys has

encountered quite some challenges due to the following reasons, and it largely

remains to be an unsolved problem, requiring research focus:

a. Al-Zn-Mg-Cu alloys tend to experience severe solidification cracking/hot

cracking, which develops during cooling from liquid state, where hot cracks

## Page 6

nucleate at the bottom of the molten pool [15]. It is also known that, when the

concentration of (Zn + Mg + Cu) increases, the tendency becomes more

prominent, making them hard to weld or even unweldable particularly by laser

[16,17];

b. Al-Zn-Mg-Cu alloys are mostly wrought Al alloys. Their relatively low

Journal Pre-proof

castability [1-3] can be problematic for its SLM processing. This is in contrast to

castable Al alloys such as AlSi10Mg and Al-Si, whose good liquidus fluidity

ensures low solidification shrinkage and good metallurgical bonding, facilitating

their SLM processing and contributing to better densification [18-21]; and

c. High level of thermal stress resulted from rapid cooling rate during the SLM

processing can be problematic as well. Research shows that residual stress of

~1000 MPa has been detected in some SLM-prepared steels [22]. Residual stress

in Al alloys can be close to the yield strength (~244 MPa) of an Al-6.3Cu alloy as

reported by Gu et al. [23]. Such level thermal stress can break metallic materials

of low fracture toughness including the Al-Zn-Mg-Cu alloys and result in thermal

cracking.

Extensive research efforts have been made to improve the printability of Al-Zn-Mg-

Cu alloys. For instances, Montero Sistiaga et al. [24] have added 4 wt.%Si to 7075 Al

alloy and an increased printability is realized; the corresponding density is 98.9%, but

yield strength remains less ideal (~279 MPa for the as-printed state and ~338 MPa for

the heat-treated) due to still existing microcracks and pores in the microstructure.

## Page 7

Martin et al. [25] have proposed an electrostatic self-assembled approach to

incorporate nanometer ZrH2 particle to the 7075 alloy powder. The resultant tensile

strength (T6) is 383-417 MPa with 3.8-5.4% in elongation. Release of H2 gas due to

decomposition of the ZrH2 phase might be one of the reasons for the lowered

mechanical properties.

Journal Pre-proof

Despite the efforts, there is still a gap in terms of mechanical performance between

the as-printed Al-Zn-Mg-Cu alloys and their counterparts produced by the

conventional methods, e.g. forging. Considering the importance of the Al-Zn-Mg-Cu

alloys, a better approach to further address the problem is urgently required, which

should be able to:

a. Mitigate or even fully solve the hot cracking problem that the Al-Zn-Mg-Cu

alloys are experiencing during their SLM processing;

b. Realize better mechanical property such as >500 MPa in fracture strength; and

c. Be as simple as possible.

In this investigation, we will first propose our approach for addressing the

aforementioned problem and then lay out the underlying design rationale.

Subsequently, we will employ analytical and computational means to study the as-

printed material and discuss the results. Through the study, we will show that by co-

incorporation of submicron Si and TiB2 particles to the Al-Zn-Mg-Cu alloy, we have

eventually eliminated the hot cracking problem and realized good mechanical

## Page 8

properties in the as-printed Al-Zn-Mg-Cu alloy. It is aspired that the results may have

wide implications for dealing with the hard-to-weld materials by SLM.

## 2. Materials and methods

### 2.1 Raw materials

Journal Pre-proof

Gas atomized, pre-alloyed powder of an Al-Zn-Mg-Cu alloy was commercially

purchased (MTI, Guangzhou) for this study. The chemical composition of the as-

supplied powder was Al-5.43Zn-2.65Mg-1.40Cu (QC10) with other minor alloying

elements, including 0.21%Cr, 0.22%Fe, 0.19%Si, 0.05%Mn and 0.02%Ti (in wt.%;

same below unless stated otherwise). Its particle size ranged in 15-53 μm with an

average size at ~40 μm. In order to assure the co-incorporation, commercial powders

of TiB2 (99.6% purity; 0.1-11 μm) and Si (99.0% purity; 0.5-2 μm) were firstly ball

milled for 2 h using a ball milling machine (Fritsch, ldar-Oberstein, Germany) in a

high-purity argon atmosphere. The rotation speed was 150 r/min, and the ball-to-

powder weight ratio was 10:1. They were then mixed with the Al-Zn-Mg-Cu powder

by a TURBULA T2F planetary shaker-mixer for 45 min. Homogeneous distribution

of the introduced secondary particles can be achieved in this way, as already proved

in a few similar in-situ alloying studies [e.g. 26]. Flowability of the powders with and

without the co-incorporation was evaluated by a particle analyzer, which gave

evaluation marks based on repose angle, etc. of the powders [27].

### 2.2 SLM processing

## Page 9

SLM processing was conducted on an EOS M290 (the maximum build size: 250 ×

250 × 325 mm). The substrate was AlSi10Mg plate, which was kept at 150 °C during

printing. The build chamber was filled with nominal pure argon during printing to

keep the oxygen concentration below 15 ppm. The maximum power of the Yb fibre

laser (wavelength ~ 1064 nm) was 400 W and the spot size was ~70 μm. Layer

Journal Pre-proof

thickness (30 μm) and hatch spacing (105 μm) were kept as constants in the study,

while scanning speed and laser power were varied for process optimization. During

printing, the laser was stripe-scanned. Stripe width was 5 mm and direction of

scanning was rotated by 67°between adjacent layers. The volumetric laser energy

density (ε) is defined as follows:

P

ɛ =

νhd                             (1)

where v is the scanning rate (1000-1800 mm/s for this study), P is the laser power

(200-350 W), h is the layer thickness, and d is the hatch spacing. The as-sintered

density was measured by the Archimedes method.

### 2.3 Heat treatment

The T6 heat treatment was conducted at 490 °C for 1 h for solutioning [4]. A vertical

tube furnace under pure argon gas flow was used with a heating rate of 5 °C/min,

followed by quenching in water. Annealing was then conducted in argon atmosphere

at 120 °C for 18 h [4]; the heating and cooling rate was 4 °C/min. The relative density

of the as-printed Al-Zn-Mg-Cu alloy with and without the co-addition was measured

by the Archimedes method, while the former was calculated as a percentage of the

## Page 10

theoretical density. The theoretical density of ~2.82/cm3 was estimated using the

following method [28]:

M



      ,                  (2)

) % % a% (

c M b M M

a   

c b

where M is the total mass of the alloy, and a, b, c are the weight percentages of the

Journal Pre-proof

Al-Zn-Mg-Cu, Si and TiB2, respectively; ρa, ρb, and ρc are the densities of the Al-Zn-

Mg-Cu (~2.86 g/cm3, as measured using cast samples), Si(~2.33 g/cm3) and TiB2

(~4.52 g/cm3), respectively.

### 2.4 Mechanical property testing

Plate samples for tensile testing were directly printed into the dimensions of 73 mm

long, 10 mm wide and 2 mm thick according to the standard GB/T228.1-2010.

Tensile testing was conducted following the GB/T 228.1-2010 standard on polished

samples and at the build direction (Z), perpendicular to the XOY plane, where the

samples were built. A crosshead speed of 0.5 mm/min was used in the tensile testing

with an Instron 25 mm dynamic extensometer. Microhardness test was conducted

with five repetitions per sample using a Vickers HXD-1000TM/LCD microhardness

tester and a load of 1 N for 15 s; the test was performed following the GB/T4340.1—

1999 standard.

### 2.5 Microstructural analysis

Samples for microstructural analysis were printed into same shapes using the same

SLM parameters as for the tensile testing. After standard metallurgical polishing,

## Page 11

microstructure of the as-printed specimens was analyzed with a Zeiss Axioscop 40

Pol polarizing optical microscope (OM) and a scanning electron microscope (SEM)

(Quanta 200, FEI, the Netherlands). Chemical composition was investigated by an

energy dispersive X-ray (EDX) spectroscope (EDAX Inc., USA). Crystallographic

orientation and grain size of samples were investigated via electron backscatter

Journal Pre-proof

diffraction (EBSD) (ZEISS Merlin). The surface for the EBSD observation, which

was perpendicular to the build direction, was prepared using a JEOL IB-09010CP

cross-section polisher. Transmission electron microscopy (TEM) (Talos F200X) was

performed to investigate the microstructure at nanoscale. Precision ion polishing

system (PIPS; Gatan) was used to prepare TEM samples, which were randomly taken

from the XOY plane of the as-printed samples. Phase constitution was studied by an

X-ray diffractometer (XRD) with Cu Kα radiation (λ = 0.15418 nm) (D8 Advanced,

Bruker AXSGmbH, Germany) at 20 kV and 20 mA. Micro-computer tomography

(CT) analysis was performed using a high-resolution comprehensive micro-focus CT

detection system (diondo d2) at 100 kV with the best resolution at ~2 μm. Laser

absorptivity of the powder mixtures was investigated in the 600 nm ~ 1500 nm

wavelength range by a diffuse reflectance spectroscopy (DRS) (UV-Visible-NIR

Lambda 950 Perkin Elmer spectrometer), while the wavelength of the Yb fiber laser

used was at ~1075 nm for the SLM process. Pre-alloyed powder of the undoped Al-

Zn-Mg-Cu alloy was also measured for comparison. During the DRS measurement,

the powders were sealed and placed in a quartz cuvette, and then mounted on a Teflon

sample holder. Based on the K-M equation, the laser reflectivity (R) and Kubelka–

## Page 12

Munk (K-M) were subsequently been determined as ƒ(R) = ((1-R)2/2R) [29-30],

where R was the measured laser reflectivity of the powders. The CrystalMaker®X

software was used to generate crystal structures. To simulate the non-equilibrium

solidification, Thermo-Calc analysis was performed on the platform of Thermo-Calc-

2019a using the database of TCAL5:Al-Alloys v5.1.

Journal Pre-proof

### 2.6 Finite element simulation

Computer simulation via Finite Element Method (FEM) was conducted to analyze

SLM of the Al-Zn-Mg-Cu alloy. An AM model was applied using COMSOL

Multiphysics 5.3a commercial software, which was based on governing behavior of

conductive heat transfer in a track-by-track and layer-wise deposition manner, see the

Supplementary materials and the related Table S1 and Table S2.

## 3. Results

### 3.1 Rationale for the cracking elimination strategy and research flowchart

Firstly, as stated in the Introduction part, one of the major problems for printing the

Al-Zn-Mg-Cu alloy lies in its high hot cracking tendency, which is further related to

the solidification shrinkage. Inspired by the Si-rich Al alloys such as AlSi10Mg and

Al-Si alloys, which have good printability [18-21], Si is selected to be added in the

first place to offer extra liquid phase for lowering solidification shrinkage and

reducing the tendency of solidification cracking. To better illustrate this, Fig. 1(a)

shows the solidification curves generated by the Thermo-Calc software, suggesting

## Page 13

that adding Si (e.g. 4%) to the alloy will lower the dfs/dt value (=slope of the

solidification curve), where fs is fraction of solid phase and t is time. Meanwhile, the

value of dfs/dt is suggested to be closely related to the solidification cracking as the

relationship (1/v(dv/dt) ∞ dfs/dt) indicates, where v is bulk volume [15].

Journal Pre-proof

Based on the calculated solidification curves, it seems that the addition of Si decreases

the temperature difference considerably, by a factor of approximately 2.4. Regarding

this, Kou et al. [31] also previously pointed out that a larger temperature difference

between the liquidus temperature and solidification temperature tends to lead higher

cracking tendency, and vice versa. The alloy that they investigated was Al-Zn-Mg-

Cu-4%Si, which showed that the doped Si reduced the crack susceptibility by

changing the solidification behavior of the base Al-Zn-Mg-Cu alloy.

On the other hand, in order to incorporate Si to the Al-Zn-Mg-Cu alloy, the maximum

temperature during the SLM processing should be at least higher than the melting

point of the pure Si (~1414 °C), see the demonstrative phase diagram of Al-Si in Fig.

1(b), where Al is the main phase of the Al-Zn-Mg-Cu alloy [1-3]. To check upon this,

the FEM simulation has been conducted. The results are shown in Fig. 1(c) for the

transient temperature profile as a function of time, and Fig. 1(d) for the temperature

distribution covering the molten pool, heat affected zone and rest of the interested

area. The simulation results reveal that the theoretical maximum temperature may

reach ~1977 °C (2250 K) during printing and the lifetime for the molten pool is about

## Page 14

### 0.07 ms. This suggests that it is possible to melt the Si particles during SLM, while to

distribute Si homogenously is another issue. According to a previous study of the

authors on the in-situ laser alloyed (IN718+Al), the diffusion of the added elements

(e.g. Al) alone cannot realize a desirable distribution, but it becomes possible after

combining the Marangoni effect [32]. Furthermore, as the simulation forecasts (Fig.

Journal Pre-proof

1d), the highest temperature region is theoretically ~150 μm in diameter. It should

cover a few (Al-Zn-Mg-Cu + incorporated Si) particles if the size of the latter is in the

micrometer range, ensuring their melting in the laser beam. Furthermore, according to

studies investigating powder size effect on the as-printed microstructure [32], sub-

micrometer is a suitable particle size for secondary phases, which has also been

adopted in this study.

## Page 15

Journal Pre-proof

Fig. 1 (a) Thermo-Calc generated solidification curve for the Al-Zn-Mg-Cu alloy

without and with 4%Si, (b) Thermo-Calc generated binary phase diagram of Al-Si, (c)

temperature-time profile predicted by the FEM simulation for the area beneath laser

beam, (d) temperature profile predicted by the FEM simulation for the interested are

covering molten pool, HAZ, etc., (e) schematic graph of Al and TiB2 created by the

Crystal software, and (f) Thermo-Calc generated schematic graph of the Al-TiB2

binary phase diagram.

## Page 16

Secondly, literature has demonstrated that the grain boundary liquation cracking

occurs under two conditions, i.e. a continuous or semi-continuous liquid film at grain

boundary and a tensile stress sufficiently high to separate the liquid film [33-35]. In

this regard, a modified microstructure with refined grain size may have the following

Journal Pre-proof

two beneficial consequences: (a) It helps with reducing the thickness of the liquid

films and therefore lowers the hot cracking tendency as shown in Fig. 2 [36-37]. This

was confirmed by the study of Sigworth and Kuhn [38] on an investigation of the Al

alloys doped with grain refiner, Ti and/or B; and (b) generally speaking, a refined

microstructure improves fracture roughness of a material, leading to an enhanced

cracking resistance [39], also suggesting that crack initiation resistance can be

improved by way of grain refinement using grain refiner(s) [40-41].

Here, we consider to incorporate TiB2 as the possible nucleation agent to realize grain

refinement in the Al-Zn-Mg-Cu alloy and, in turn, enhance its fracture toughness and

resistance to cracking. The TiB2 is suitable for the following two reasons: (a)

According to the edge-to-edge theory proposed by Zhang et al. [42,43], the lower the

mismatch between matrix material and nucleation agent, the more suitable a

nucleation agent will be and the better the grain refinement effect that one can expect.

It is noted that TiB2 is a hexagonal close packed (hcp) crystal with a = 0.3031 nm and

c = 0.3229 nm. Meanwhile, the face-centered-cubic (fcc) Al has a lattice parameter of

a = 0.2863 nm. In this regard, if we project the (111) plane of the Al along the [110]

## Page 17

direction and project the (0001) plane of the TiB2 along the [0,0,- 1,0] direction, we

will find that the two crystal planes match with each other quite well, suggesting a

potent capability of TiB2 for Al to nucleate on, see Fig. 1(e). This hypothesis is

consistent with the findings in literature [44,45]; and (b) TiB2 is a typical high-

temperature material, whose melting point is 3215◦C (Fig. 1f). It may remain stable

Journal Pre-proof

during the SLM processing, see the simulation results in Fig. 1(c).

By such co-incorporation of Si and TiB2 into the Al-Zn-Mg-Cu alloy, one can expect

decreased solidification cracking tendency and enhanced fracture toughness,

eventually realizing containment of the hot cracking. A well-known T6 heat treatment

will be subsequently carried out to further increase strength of the as-printed Al-Zn-

Mg-Cu, along with SLM process optimization to secure high relative density. Fig.

2(a) shows the corresponding research flowchart. The schematic graphs for

illustrating the research rationale are shown in Fig. 2(b). Regarding the amount of the

co-incorporated Si and TiB2, we have selected 4 wt.%Si and 2 wt.%TiB2 as a proof of

concept after referring to literature [24,25] as well as previous results of the authors

[46].

## Page 18

Journal Pre-proof

Fig. 2 (a) Research flowchart for the proposed co-incorporation of Si and TiB2 to the

Al-Zn-Mg-Cu alloy, and (b) expected microstructural changes due to the co-

incorporation of Si and TiB2, and T6 heat treatment to the as-printed Al-Zn-Mg-Cu

alloy.

### 3.2 SLM processing, microstructure and mechanical properties of the Al-Zn-Mg-

Cu alloy with and without the co-incorporation

Fig. 3(a) shows the SEM image of the unmodified Al-Zn-Mg-Cu powder. Fig. 3(b) is

a higher magnification image, showing the spherical pre-alloyed powder. Fig. 3(c) is

for the powder after the co-incorporation, and Fig. 3(d) further presents the higher

magnification image for the powder mixture. Figure inset in Fig. 3(d) provides the

particles sizes of the TiB2, Si and Al-Zn-Mg-Cu powders. Regarding powder

## Page 19

flowability, the powders before and after modification are not changed significantly.

It has been experimentally proven that the flowability of the powder mixture is

sufficiently good and it can be well spread on the substrate for printing.

Journal Pre-proof

Fig. 3 SEM images of the Al-Zn-Mg-Cu alloy powders: (a) low magnification image

for the unmodified powder, (b) high magnification image for the unmodified powder,

(c) low magnification image for the modified powder with the co-incorporation of Si

and TiB2, and (d) high magnification image for the modified spherical powder with

the with the co-incorporation of Si and TiB2. Figure inset in (d) provides the size

distribution of the Al-Zn-Mg-Cu alloy powder, Si powder and TiB2 powder.

SLM experiments are subsequently conducted using the co-incorporated powder to

verify the effectiveness of the approach. The results are shown in Fig. 4(a) for the

## Page 20

unmodified Al-Zn-Mg-Cu alloy, 4(b) for the incorporated by Si alone, and 4(c) for the

(Si+TiB2) co-incorporated, respectively. The corresponding as-printed microstructures

are revealed by OM and EBSD. Grain size distributions are further summarized into

bar figures based on the EBSD analysis, as shown in Fig. 4(a)-4(c). Fig. 4(a)

demonstrates that without modification, the original Al-Zn-Mg-Cu alloy has

Journal Pre-proof

experienced severe cracking (observed in the XOY plane). Addition of the Si alone to

the Al-Zn-Mg-Cu alloy has largely reduced the macroscopic cracks to a neglectable

level, but pores are still extensive as revealed by both the OM and EBSD imaging and

measured by the Archimedes method (best at 97.65%), Fig. 4(b). Internal microcracks

should also persist, which can be judged from the poor mechanical properties in terms

of tensile strength and elongation (see Fig. 9).

Fig. 4 OM images, EBSD images and grain size distributions of: (a) the as-printed Al-

## Page 21

Zn-Mg-Cu alloy, (b) the Al-Zn-Mg-Cu+Si alloy, and (c) the Al-Zn-Mg-Cu+Si+TiB2

alloy. Laser parameters of (350 W, 1400 mm/s), (300 W, 1200 mm/s), and (300 W,

1100 mm/s) have been employed, respectively.

Although macrocracks have been reduced by the solely added Si, the grain size has

Journal Pre-proof

not changed significantly (average of ~18 μm vs. average of ~16 μm), suggesting that

Si addition alone is not effective enough to substantially improve the printability of

the Al-Zn-Mg-Cu alloy from microcrack mitigation perspective. With further co-

addition with the TiB2 phase, the microstructure has been greatly improved in terms

of grain size refinement (down to ~5 μm) as well as cracking elimination compared

with the unmodified Al-Zn-Mg-Cu alloy, Fig. 4(c). The results have verified the

effectiveness of the co-incorporation approach, and are consistent with what we have

expected as interpreted in Fig. 1 and Fig. 2. The potent effect of TiB2 as a nucleation

agent for the Al-Zn-Mg-Cu alloy is confirmed as well.

After verifying the feasibility of the co-incorporation in eliminating the hot cracking,

optimization of the SLM parameters has been further carried out. Fig. 5(a) shows the

porosity/density variation with different laser energy densities (ε) in the range of 50-

100 J/mm3 for the modified Al-Zn-Mg-Cu. It needs to be noted that the relative

density here is directly measured using the Archimedes method while the porosity

presented in the figure is determined using CT. Although CT may report a lower

porosity value due to its limited resolution, the results obtained from both techniques

## Page 22

show a same tendency. Fig. 5(b)-5(d) presents the typical OM images and CT results.

The general trend revealed is that increasing the volumetric laser energy density can

lead to high relative densities, while too low or too high energy input will result in

insufficient melting (the former case) or higher degree of gaseous evaporation (the

latter case), reducing the relative density as a result [47]. The highest relative density

Journal Pre-proof

(~98.8%) has been achieved at the scanning speed of 1100 mm/s, laser power of 300

W and laser energy density of ~84 J/mm3. A low level of porosity (~1.2%) still exists

in the as-printed microstructure (Fig. 5c), but there are no observable cracks,

consistent with the OM observation.

## Page 23

Journal Pre-proof

Fig. 5 (a) Relative density/porosity as a function of the laser energy density, (b) the

OM image and CT image for the Al-Zn-Mg-Cu alloy processed by using 1000 mm/s

scanning speed and 300 W output power, (c) the OM image and CT image for the Al-

Zn-Mg-Cu alloy processed by using 1100 mm/s scanning speed and 300 W output

## Page 24

power, and (d) the OM image and CT image for the Al-Zn-Mg-Cu alloy processed by

using 1800 mm/s scanning speed and 300 W output power.

It should be noted that after the co-incorporation, the reflectivity of the powder

decreases compared with the unmodified powder, see Fig. 6. The corresponding

Journal Pre-proof

Kubelka–Munk (K-M) absorption factor [48] increases. Both imply that laser

absorption increases as a result of the co-incorporation, although it is known that the

values are with large error bars and can only be taken as semi-quantitative ones. This

tendency is further related to the fact that Si and TiB2 are better light absorbents than

the highly reflective Al alloys [49]. This indicates that for processing the unmodified

Al-Zn-Mg-Cu, the best laser energy density might be slightly higher than the ~84

J/mm3 that has been determined for the co-incorporated Al-Zn-Mg-Cu.

Fig. 6 Laser reflectivity and the K-M absorption for the unmodified Al-Zn-Mg-Cu

powder, and the modified powders with Si, and Si+TiB2 co-incorporation.

## Page 25

Figs. 7(a)-(c) show the {101}, {100} and {111} EBSD pole figures for the as-printed

Al-Zn-Mg-Cu, Al-Zn-Mg-Cu+Si, and the Al-Zn-Mg-Cu+Si+TiB2, respectively. It is

revealed that both the Al-Zn-Mg-Cu and the Al-Zn-Mg-Cu+Si have a certain level of

texture particularly regarding the growth preference of the {100} grains, whose values

are higher than 2 mrd. In contrast, the Al-Zn-Mg-Cu+Si+TiB2 alloy shows much less

Journal Pre-proof

texture whose maximum intensity is below 1.3 mrd, indicating a grain growth

tendency towards random orientation, which can be further related to the refined

microstructure.

Fig. 7 The EBSD pole figures of (a) the original Al-Zn-Mg-Cu alloy, (b) the Al-Zn-

Mg-Cu+Si, and (c) the Al-Zn-Mg-Cu+Si+TiB2.

Fig. 8 shows XRD results for the powders of the unmodified and modified Al-Zn-Mg-

Cu alloy, the as-printed (using 1100 mm/s and 300 W) and the T6 heat treated. It is

noted that phase constitution for the Al-Zn-Mg-Cu alloy powder without modification

## Page 26

consists of two major phases, i.e. the Al phase and the MgZn2 phase, which is typical

to the Al-Zn-Mg-Cu alloys [1-3]. In the as-printed, co-incorporated samples, the peak

of TiB2 is reduced in intensity but still observable after printing, suggesting that it

may remain unreacted during SLM. Meanwhile, the Si peaks in the as-printed

microstructure are weak, suggesting that most of them have been melted during the

Journal Pre-proof

printing. Phase constitution in the T6 heat treated state is similar to that of the as-

printed, since size of precipitates due to the T6 heat treatment is in the nanometer

scale and hard to be detected by lab XRD [4,5].

Fig. 8 XRD patterns of the 7xxx Al alloy powder, the Al-Zn-Mg-Cu powder with the

co-incorporation of Si and TiB2, and the as-printed microstructures for the Al-Zn-Mg-

Cu with the co-incorporation and then T6 heat treated.

Regarding mechanical properties, Fig. 9a shows the representative tensile curves of

the Al-Zn-Mg-Cu samples with or without the addition of Si and/or TiB2. The bar

## Page 27

graph (Fig. 9b) presents and compares the tensile properties of the as-printed Al-Zn-

Mg-Cu alloy with and without modification, as well as the results for the T6 heat-

treated Al-Zn-Mg-Cu alloy. These samples are tested in their build direction and

using the same parameters as 1100 mm/s scanning speed and 300 W laser power.

From the figure, it can be seen that without the co-incorporation, the Al-Zn-Mg-Cu

Journal Pre-proof

alloy shows very poor mechanical performance due to the massive macrocracks in the

microstructure (see Fig. 4a). Incorporation by Si alone will increase the tensile

strength to level still below the desired level of ~500 MPa. Only after the co-

incorporation, the fracture strength of the as-printed Al-Zn-Mg-Cu reaches ~450 MPa,

being significantly improved compared with the unmodified Al-Zn-Mg-Cu alloy. The

T6 heat treatment has led to a further improvement of the fracture strength [4,5].

Finally, the fracture strength of the T6 heat-treated Al-Zn-Mg-Cu alloy maximizes to

~556 MPa with an elongation of ~4.0%. Meanwhile, Vickers hardness of the as-

printed Al-Zn-Mg-Cu with the co-incorporation is (195 ± 4) HV0.3, being increased

evidently from the initial (163 ± 5) HV0.3 for the sample without the co-

incorporation.

## Page 28

Fig. 9 Engineering tensile test curves (a) and data (b) for the as-printed Al-Zn-Mg-Cu

alloy, the Al-Zn-Mg-Cu alloy with Si addition (Al-Zn-Mg-Cu+Si), the Al-Zn-Mg-Cu

alloy with the co-incorporation of Si and TiB2 (Al-Zn-Mg-Cu+Si+TiB2), and the T6

heat treated Al-Zn-Mg-Cu alloy with the co-incorporation of Si and TiB2

(SLMed+T6).

Journal Pre-proof

Fig. 10 shows the fractography of the as-printed materials with and without the co-

incorporation. Macrocracks and non-melting particles are observable in the

unmodified material, see Fig. 10(a) and Fig. 10(b); the former is consistent with what

is presented in Fig. 4a. After the co-incorporation, the cross section of the fractured

surface appears to contain small dimples, a general indication of ductile fracture

behavior, see Fig. 10(c), 10(d) and figure inset in 10(d).

## Page 29

Fig. 10 SEM images showing the fractured surfaces of the as-printed materials: (a)

and (b) for the unmodified Al-Zn-Mg-Cu alloy, (c) and (d) for the Al-Zn-Mg-Cu alloy

with the co-incorporation of Si and TiB2.

## 4. Discussion

Journal Pre-proof

Above experimental and computational results have demonstrated that co-

incorporation of Si and TiB2 into the Al-Zn-Mg-Cu alloy is capable to significantly

eliminate the cracking tendency of the alloy and result in crack-free, much refined

microstructure and significantly improved mechanical properties. The research

findings are further clarified through the following two brief discussions.

### 4.1. Brief discussion on the existence form of TiB2 in the as-printed

microstructure

SLM utilities highly focused, powerful laser beam to melt metal powders [7-14].

Among the two additives, TiB2 has a high melting point material (Tm = 3215 °C). It is

necessary to clarify, whether or not the TiB2 phase remains stable during the SLM

processing. Fig. 11 shows typical TEM results of the as-printed Al-Zn-Mg-Cu alloy

with the co-incorporation. The corresponding TEM high-angle angular dark field

(HAADF) image is shown in Fig. 11(a), whose chemical composition is presented in

Fig. 11(b). Fig. 11(c) presents the distribution of the major elements namely Al, Zn,

Mg, Cu, Si and Ti; the latter two elements originate from the co-addition of Si and

TiB2. It is known that B is a light element and very hard to be captured by TEM-EDX

## Page 30

so the signal for Ti is used to show the distribution of the TiB2 phase. Fig. 11(c)

suggests at least three types of compositional contrasts are observable in the

observation area: (a) an Al-Mg-Zn-Cu phase, which should be the Al matrix

containing Mg, Zn and Cu as alloying elements; (b) an Si-rich phase, which should be

the Si phase and consistent with the XRD results in Fig. 8; and (c) a Ti-rich phase,

Journal Pre-proof

which should be corresponding to the TiB2 phase. The results suggest that the TiB2

particles do exist in the as-printed microstructure, implying that they remain stable or

at least partially unreacted during printing as initially proposed and consistent with the

simulation results as presented in Fig. 1(c).

Fig. 11 Results for the as-printed Al-Zn-Mg-Cu alloy co-incorporated with Si and

TiB2: (a) high-resolution HAADF image, (b) the EDX result, and (c) the TEM EDX

mapping to show distributions of the Al, Zn, Cu, Mg, Si and Ti elements.

## Page 31

### 4.2. Brief discussion on the enhanced mechanical property

As demonstrated above, co-incorporation of Si and TiB2 has greatly reduced defects

and led to much refined grain size. Mechanical performance of the as-printed Al-Zn-

Mg-Cu has been benefited from the microstructural changes, showing enhanced

fracture strength, elongation and microhardness.

Journal Pre-proof

As shown in Fig. 9, without the co-incorporation, the original as-printed Al-Zn-Mg-

Cu alloy fails prematurely with very low strength and poor ductility, which is mostly

resulted from the predominant cracking in the microstructure. Co-incorporation of Si

and TiB2 has contributed to the significantly enhanced printability as well as

mechanical properties, whose design rationale has been previously stated in the

section 3.1. Herein the mechanism relating to the cracking elimination can be further

discussed as follows (Fig. 12): The scenarios for the ‘cracking likely’ to occur and the

‘cracking unlikely’ to occur are depicted in Fig. 12a, and the corresponding simplified

temperature and displacement conditions in Fig. 12b. From literature, it is suggested

that when liquid films are present at the last stage of solidification, the associated

strain can concentrate at the regions where liquid and solid phases coexist and the

solidification cracking tends to occur at the grain boundaries nearby, particularly in

those microstructures with course columnar grains, Fig. 12a [50-53]. The region is

referred to as the ‘mushy zone’ whose length (L) is illustrated in Fig. 12b and

thickness of the liquid film is denoted as d [50-53]. A refined microstructure,

however, can improve fracture roughness of the material and, more importantly,

## Page 32

reduce the value of L by forming small grains, leading to an enhanced cracking

resistance and changing the situation from ‘cracking likely’ to ‘cracking unlikely’.

Journal Pre-proof

Fig. 12 (a) The schematic diagram of the susceptibility to cracking of solidification

and liquation during the SLM process, (b) size and boundary condition of the

solidification cracking model on columnar grain (according to [50-53]).

On the other hand, heat treatment is a key process to improve mechanical properties

of the as-produced 7xxx series Al-Zn-Mg-Cu alloys. Among the recommended heat

treatments, the T6 heat treatment is a well-established one for achieving peak aging,

which consists of a solution treatment and an artificial aging. In most cases, the

solution temperature ranges in 465–490 °C and the aging temperature is around

120 °C [54-58], which is similar to the one adopted in the present study. Furthermore,

combining the XRD results presented in Fig. 8 and the TEM results in Fig. 11, it is

suggested that at least the micronmeter- or even nanometer-sized precipitates namely

the MgZn2, TiB2 and Si phases have contributed to the strengthening of the T6 treated

## Page 33

alloy, enhancing the fracture strength from the original ~ 450 MPa to ~ 550 MPa.

Fig. 13 further presents and compares the mechanical properties of different Al alloys,

including the as-printed AlSi10Mg from literature, the Al-Zn-Mg-Cu alloy developed

in this study, and the wrought 7075 alloy [59-62]. It is noted that the best tensile

Journal Pre-proof

properties (~556 ± 12 MPa) achieved by the co-incorporated, as-printed-then-T6-heat-

treated Al-Zn-Mg-Cu are much better than the as-printed AlSi10Mg, which is known

as the most widely used Al alloy for SLM due to the lack of high-strength

alternatives. It is even comparable to the wrought 7075 alloy in terms of fracture

strength. The elongation is not as good as the wrought ones though. The reason should

be related to the ~1.2% porosity remaining in the as-printed microstructure [63]. But

since SLM is a near-net-shape manufacturing technology, post processing is less

needed compared with the conventional means. Lower ductility can be less

problematic from this perspective. For critical applications that require high

elongation, hot isostatic pressing (HIP) is a reliable approach to be applied for further

improving the ductility [64,65], along with possible further optimization in terms of

SLM parameters.

## Page 34

Journal Pre-proof

Fig. 13 Mechanical properties comparison among the various types of Al materials

including the as-printed Al-Zn-Mg-Cu, the as-printed Al-Zn-Mg-Cu co-incorporated

with Si and TiB2, AlSi10Mg and the wrought Al-Zn-Mg-Cu (according to [59-62]).

## 5. Conclusions

In this study, we have addressed one of the critical challenges SLM faces, which is to

process the hard-to-weld materials such as the Al-Zn-Mg-Cu alloy. The approach is to

co-incorporate submicron Si and TiB2 in order to provide extra liquid phase and to

increase fracture toughness for resisting hot cracking. The approach is demonstrated

to be effective in eliminating the cracking problem and improving mechanical

properties. The main conclusions are made as follows:

- Without the proposed co-incorporation, the as-printed Al-Zn-Mg-Cu alloy shows

macrocracks in its microstructure and very poor fracture strength and elongation.

## Page 35

Co-incorporation of the submicron Si and TiB2 particles to the Al-Zn-Mg-Cu

alloy by simple mechanical blending has eliminated the hot cracking issue. Other

beneficial microstructural changes include greatly refined microstructure, from

~18 μm for the unmodified to ~5 μm for the co-incorporated.

- Microstructural analysis and FEM simulation show that the TiB2 phase remains

Journal Pre-proof

stable during the SLM processing and it should have functioned as the nucleation

agent for the Al-Zn-Mg-Cu alloy. Meanwhile, Si has added extra fluid to the alloy

to reduce solidification shrinkage. Altogether, they are responsible for the

significantly modified behavior of the co-incorporated Al-Zn-Mg-Cu alloy under

the SLM processing.

- Appropriate SLM processing parameters for the co-incorporated Al-Zn-Mg-Cu

alloy are 1100 mm/s as the scanning speed and 300 W as the laser power. The

corresponding laser energy density is ~84 J/mm3. The best fracture strength

achieved due to the co-incorporation and subsequent T6 heat treatment is up to

~556 ± 12 MPa in fracture strength and 4.5 ± 1.1% in elongation.

Conflict of Interest

We declare that we have no financial and personal relationships with other people

or organizations that can inappropriately influence our work, there is no

professional or other personal interest of any nature or kind in any product, service

and/or company that could be construed as influencing the position presented in, or

the review of, the manuscript entitled.

## Page 36

Acknowledgment

This work was supported by National Natural Science Foundation of China (Grant

No.51771123) and the Shenzhen Peacock Innovation Project (Grant No.

KQJSCX20170327151307811). Dr. M. Yan acknowledge the support of the

Shenzhen Science and Technology Innovation Commission

Journal Pre-proof

(ZDSYS201703031748354), and the Humboldt Research Fellowship for Experienced

Researchers.

References

## 1. J.D. Robson, P.B. Prangnell, Dispersoid precipitation and process modelling in

zirconium containing commercial aluminium alloys, Acta Mater. 49 (2001)

599–613.

## 2. M. Dixit, R.S. Mishra, K.K. Sankaran, Structure–property correlations in Al

7050 and Al 7055 high-strength aluminum alloys, Mater. Sci. Eng. A 478

(2008) 163–172.

## 3. G.B. Schaffer, S.H. Hou, On development of sintered 7xxx series aluminium

alloys, Powder Metall. 42 (1999) 219–226.

## 4. J. Buha, R.N. Lumley, A.G. Crosky, Secondary ageing in an aluminium alloy

7050, Mater. Sci. Eng. A 492 (2008) 1–10.

- G. Sha, A. Cerezo, Early-stage precipitation in Al-Zn-Mg-Cu alloy (7050) ,

Acta Mater. 52 (2004) 4503-4516.

## Page 37

## 6. https://zh.scribd.com/document/355763882/QC-10-Brochure

## 7. I. Gibson, D. Rosen, Additive Manufacturing Technologies: 3D Printing, Rapid

Prototyping, and Direct Digital Manufacturing, Springer, N. Y., 2014.

- L.E. Murr, S.M. Gaytan, D.A. Ramirez, E. Martinez, J. Hernandez, K.N.

Amato, P.W. Shindo, F.R. Medina, R.B. Wicker, Metal Fabrication by Additive

Journal Pre-proof

Manufacturing Using Laser and Electron Beam Melting Technologies, J. Mater.

Sci. Technol. 28 (2012) 1–14.

## 9. D. Herzog, V. Seyda, E. Wycisk, C. Emmelmann, Additive manufacturing of

metals, Acta Mater. 117 (2016) 371–392.

- Y.H. Zhou, W.P. Li, D.W. Wang, L. Zhang, K. Ohara, J. Shen, T. Ebel, M. Yan,

Selective laser melting enabled additive manufacturing of Ti–22Al–25Nb

intermetallic: Excellent combination of strength and ductility, and unique

microstructural features associated, Acta Mater. 173 (2019) 117–129.

## 11. G.H. Zeng, T. Song, Y.H. Dai, H.P. Tang, M. Yan, 3D printed breathable mould

steel: Small micrometer-sized, interconnected pores by creatively introducing

foaming agent to additive manufacturing, Mater. Des. 169 (2019) 107693.

- Y.H. Zhou, Z.H. Zhang, Y.P. Wang, G. Liu, S.Y. Zhou, Y.L. Li, J. Shen, M.

Yan, Selective laser melting of typical metallic materials: An effective process

prediction model developed by energy absorption and consumption analysis,

Addit. Manuf. 25 (2019) 204–217.

## Page 38

## 13. K. Bartkowiak, S. Ullrich, T. Frick, M. Schmidt, New Developments of Laser

Processing Aluminium Alloys via Additive Manufacturing Technique, Phys.

Procedia. 12 (2011) 393–401.

- N. Kaufmann, M. Imran, T.M. Wischeropp, C. Emmelmann, S. Siddique, F.

Walther, Influence of Process Parameters on the Quality of Aluminium Alloy

Journal Pre-proof

EN AW 7075 Using Selective Laser Melting (SLM), Phys. Procedia. 83 (2016)

918–926.

## 15. L. Katgerman, A Mathematical Model for Hot Cracking of Aluminum Alloys

During D.C. Casting, J. Metals. 34 (1982) 46-49.

## 16. J. Enz, S. Riekehr, V. Ventzke, N. Huber, N. Kashaev, Laser weldability of

high-strength Al-Zn alloys and its improvement by the use of an appropriate

filler material, Metall. Mater. Trans. A 47 (2016) 2830-2841.

## 17. J. Enz, S. Riekehr, V. Ventzke, N. Huber, N. Kashaev, Fibre laser welding of

high-alloyed Al-Zn-Mg-Cu alloys. J. Mater. Process. Tech. 237 (2016) 155-162.

- J. Suryawanshi, K.G. Prashanth, S. Scudino, J. Eckert, O. Prakash, U.

Ramamurty, Simultaneous enhancements of strength and toughness in an Al-

12Si alloy synthesized using selective laser melting, Acta Mater. 115 (2016)

285–294.

## 19. S.Y. Zhou, Y.Su, R. Gu, Z.Y. Wang, Y.H. Zhou, Q. Ma, M. Yan, Impacts of

Defocusing Amount and Molten Pool Boundaries on Mechanical Properties and

Microstructure of Selective Laser Melted AlSi10Mg, Materials 12 (2019) 73.

## Page 39

## 20. X.P. Li, G. Ji, Z. Chen, A. Addad, Y. Wu, H.W. Wang, J. Vleugels, J. Van

Humbeeck, J.P. Kruth, Selective laser melting of nano-TiB2 decorated

AlSi10Mg alloy with high fracture strength and ductility, Acta Mater. 129

(2017) 183–193.

## 21. N. Read, W. Wang, K. Essa, M.M. Attallah, Selective laser melting of

Journal Pre-proof

AlSi10Mg alloy: Process optimisation and mechanical properties development,

Mater. Des. 65 (2015) 417–424.

- J.J. Yan, D.L. Zheng, H.X. Li, X. Jia, J.F. Sun, Y.L. Li, M. Qian, M.Yan,

Selective laser melting of H13: microstructure and residual stress, J. Mater. Sci.

52 (2019) 12476–12485.

## 23. J.L. Gu, J.L. Ding, S. W. Williams, H.M. Gu, J. Bai, Y.C Zhai, P.H. Ma, The

strengthening effect of inter-layer cold working and post-deposition heat

treatment on the additively manufactured Al–6.3Cu alloy, Mater. Sci. Eng. A

651 (2016) 18–26.

## 24. M.L. Montero Sistiaga, R. Mertens, B. Vrancken, X. Wang, B. Van

Hooreweder, J. P. Kruth, J. Van Humbeeck, Changing the alloy composition of

Al7075 for better processability by selective laser melting, J. Mater. Process.

Technol. 238 (2016) 437–445.

- J.H. Martin, B.D. Yahata, J.M. Hundley, J.A. Mayer, T.A. Schaedler, T.M.

Pollock, 3D printing of high-strength aluminium alloys, Nature 549 (2017) 365–

369.

## Page 40

## 26. Z.H. Zhang, Y.H. Zhou, S.Y. Zhou, L. Zhang, M. Yan, Mechanically-doped Al:

A simple but effective approach to improve mechanical property and thermal

stability of selective laser melted Inconel 718, Metall. Mater. Trans. A 50

(2019) 3922–3936.

- Y.H. Hou, B. Liu, Y. Liu, Y.H. Zhou, T.T. Song, Q. Zhou, G. Sha, M.Yan,

Journal Pre-proof

Ultra-low cost Ti powder for selective laser melting additive manufacturing and

superior mechanical properties associated, Opto-Electronic Adv. 2 (2019)

180028.

- Y.H. Zhou, PhD thesis, Southern University of Science and Technology, 2019.

## 29. B. Zhang, G. Bi, S. Nai, C.-n. Sun, J. Wei, Microhardness and microstructure

evolution of TiB2 reinforced Inconel 625/TiB2 composite produced by selective

laser melting, Opt. Laser Technol. 80 (2016) 186-195.

## 30. X.P. Li,G. Ji b, Z. Chen, J.P. Kruth, Selective laser melting of nano-TiB2

decorated AlSi10Mg alloy with high fracture strength and ductility. Acta

Materialia 129 (2017) 183-193.

## 31. Sindo Kou, A criterion for cracking during solidification, Acta Materialia 88

(2015) 366–374.

- R. Baitimerov, P. Lykov, D. Zherebtsov, L. Radionova, A.Shultc, K.G.

Prashanth, Influence of Powder Characteristics on Processability of AlSi12

Alloy Fabricated by Selective Laser Melting, Materials 11 (2018) 742.

## Page 41

## 33. Sheikhi, M, Malek Ghaini, F, Assadi, H, Solidification crack initiation and

propagation in pulsed laser welding of wrought heat treatable aluminium alloy.

Sci. Technol. Weld. Join. 19, (2014).250–255.

## 34. Fabregue, D, Deschamps, A, Suery, M, Proudhon, H, Hot Tearing During Laser

Butt Welding of 6xxx Aluminium Alloys: Process Optimisation and 2D/3D

Journal Pre-proof

Characterisation of Hot Tears Hot Cracking Phenomena in Welds II. Springer,

(2008a).241–255.

## 35. M.A. Easton, M.A. Gibson, S. Zhu, T.B. Abbott, An a priori hot-tearing

indicator applied to die-cast magnesium-rare earth alloys. Metall. Mater. Trans.

A, 45 (2014), 3586-3595.

## 36. Jianjun Xu, Xin Lin, Pengfei Guo, Hongbiao Dong, Xiaoli Wen, Qiuge Li, Lei

Xue, Weidong Huang, The initiation and propagation mechanism of the

overlapping zone cracking during laser solid forming of IN-738LC superalloy.

Journal of Alloys and Compounds 749 (2018) 859-870.

## 37. X.J. Wang, FG Lua, H.P. Wang, Z.X. Qu, L.Q. Xia, Micro-scale model based

study of solidification cracking formation mechanism in Al fiber laser welds,

Journal of Materials Processing Technology 231 (2016) 18–26.

## 38. Sigworth, G.K. Kuhn, T.A. Grain refinement of aluminum of Aluminum casting

alloys. Inter Metalcast (2007),1: 31.

- J.A. Spittle, Grain Refinement in Shape Casting of Aluminum Alloys,

International. J. Cast Metals Research, 19 (2006),210-222.

## Page 42

## 40. K.Nogita, S.D. McDonald, A.K. Dahle, Effects of Boron-Strontium Interactions

on Eutectic Modification in Al-10 mass % Si Alloys, Materials Transactions,

44, (2003), 692-695.

## 41. G.K. Sigworth, M.A. Easton, J. Barresi, T.A. Kuhn, Grain Refining of Al-Si

Casting Alloys, Light Metals (2007), 691-697.

Journal Pre-proof

## 42. J.R. Zuo, L.G. Hou, J.T. Shi, H. Cui, L.Z. Zhuang, J.H. Zhang, The mechanism

of grain refinement and plasticity enhancement by an improved

thermomechanical treatment of 7055 Al alloy, Mater. Sci. Eng. A 702 (2017)

42–52.

## 43. F. Wang, D. Qiu, Z.L. Liu, J.A. Taylor, M.A. Easton, M.X. Zhang, The grain

refinement mechanism of cast aluminium by zirconium, Acta Mater. 61 (2013)

5636–5645.

- F. Wang, D. Qiu, Z.L. Liu, J.A. Taylor, M.A. Easton, M.X. Zhang,

Crystallographic study of Al3Zr and Al3Nb as grain refiners for Al alloys,

Trans. Nonferrous Met. Soc. China 24 (2014) 2034–2040.

- H. Li, X.M. Wang, L.H. Chai, H.J. Wang, Z.R.Chen, Z.L. Xiang, T.N. Jin,

Microstructure and mechanical properties of an in-situ TiB2/Al-Zn-Mg-Cu-Zr

composite fabricated by Melt-SHS process, Mater. Sci. Eng. A 720 (2018) 60–

68.

- X.F. Ju, F.G. Zhang, Z. Chen, G. Ji, M.L. Wang, Y. Wu, S.Y. Zhong, H.W.

Wang, Microstructure of Multi-Pass Friction-Stir-Processed Al-Zn-Mg-Cu

## Page 43

Alloys Reinforced by Nano-Sized TiB2 Particles and the Effect of T6 Heat

Treatment, Metals 7 (2017) 530.

## 47. Y. Su, Fabrication of 7xxx Al alloy QC10 by selective laser melting (Master

degree thesis ), Shenzhen University, 2019.

- D.W. Wang, Y.H. Zhou, J. Shen, Y. Liu, D.F. Li, Q. Zhou, G. Sha, P. Xu, T.

Journal Pre-proof

Ebel, M. Yan, Selective laser melting under the reactive atmosphere: A

convenient and efficient approach to fabricate ultrahigh strength commercially

pure titanium without sacrificing ductility, Mater. Sci. Eng. A 762 (2019)

138078.

## 49. P.S. Mohanty, J. Mazumder, Solidification behavior and microstructural

evolution during laser beam-material interaction, Metall. Mater. Trans. B

29(1998) 1269–1279.

## 50. Cicala, E., Duffet, G., Andrzejewski, H., Grevey, D., Ignat, S., Hot cracking in

Al–Mg–Si alloy laser welding – operating parameters and their effects，

Mater.Sci. Eng. A 395, (2005).1–9.

## 51. Drezet, J., Lima, M., Wagniere, J., Rappaz, M., Kurz, W., Proceedings of

International Conference on Safety and Reliability of Welded Components in

Energy and Processing Industry, (2008).87–94.

## 52. El-Batahgy, A., Kutsuna, M., Laser Beam Welding of AA5052, AA5083, and

AA6061 Aluminum Alloys, Adv. Mater. Sci. Eng. 2009, 1–9.

## 53. Emani, S.V., Benedyk, J., Nash, P., Double aging and thermomechanical heat

treatment of AA7075 aluminum alloy extrusions. J Mater Sci 44, 6384–6391

(2009).

## Page 44

## 54. Spencer, D.B., Mehrabian, R. & Flemings, M.C. Rheological behavior of Sn-15

pct Pb in the crystallization range. MT 3, 1925–1932 (1972).

## 55. H.V. Atkinson, Modelling the semisolid processing of metallic

alloys. Prog. Mater Sci. 50, 341–412 (2005).

- ASM Metals Handbook: Heat Treating, vol. 4, ASM International, USA, 1991.

## 57. Mukhopadhyay, A.K. Microstructure and properties of high strength aluminium

Journal Pre-proof

alloys for structural applications. Trans Indian Inst Met 62, 113–122 (2009).

- N. Mahathaninwong, S. Wisutmethangoon, T. Plookphol, J. Wannasin,

Influence of Solution Heat Treatment on Microstructures of Semisolid Cast

7075 Aluminium Alloy. Adv.Mater. Res. 339 (2011) 371–374.

## 59. M. von Allmen, A. Blatter, Laser-Beam Interactions with Materials Physical

Principles and Applications, Springer, 1995.

- Y. Ding, J. A. Muniz-Lerma, M. Trask, S. Chou, A.Walker, M. Brochu,

Microstructure and mechanical property considerations in additive

manufacturing of aluminum alloys, MRS Bull. 41 (2016) 745–751.

## 61. K. Schmidtke, F. Palm, A. Hawkins, C. Emmelmann, Process and Mechanical

Properties: Applicability of a Scandium modified Al-alloy for Laser Additive

Manufacturing, Phys. Procedia. 12 (2011) 369–374.

- W.S. Miller, L. Zhuang, J. Bottema, A.J. Wittebrood, P. De Smet, A. Haszler,

A. Vieregge, Recent development in aluminium alloys for the automotive

industry, Mater. Sci. Eng. A. 280 (2000) 37–49.

## Page 45

## 63. ASTM International, Society of Automotive Engineers & American Society for

Testing and Materials. Metals and Alloys in the Unified Numbering System,

2012.

- N. O. Larrosa, W. Wang, N. Read, M. H. Loretto, C. Evans, J. Carr, U.

Tradowsky, M. M. Attallah, P. J. Withers, Linking microstructure and

Journal Pre-proof

processing defects to mechanical properties of selectively laser melted

AlSi10Mg alloy, Theoretical and applied fracture mechanics, 98 (2018) 123-

133.

- H. Wang, X. Zhang, G. B. Wang, J. Shen, G. Q. Zhang, Y.P. Li, and M. Yan,

Selective laser melting of the hard-to-weld IN738LC superalloy: Efforts to

mitigate defects and the resultant microstructural and mechanical properties,

2019, doi: https://doi.org/10.1016/j.jallcom.2019.151662.