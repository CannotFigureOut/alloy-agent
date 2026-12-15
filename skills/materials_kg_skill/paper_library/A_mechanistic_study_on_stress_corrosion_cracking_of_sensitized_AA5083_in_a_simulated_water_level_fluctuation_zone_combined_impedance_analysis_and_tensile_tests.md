## Page 1

A mechanistic study on stress corrosion cracking of sensitized

AA5083 in a simulated water level fluctuation zone:

combined impedance analysis and tensile tests

Zhe Liu, Jiarui Wang, Zhenbo Qin, Da-Hai Xia, Yashar Behnamian, Wenbin Hu,

Bernard Tribollet

To cite this version:

Zhe Liu, Jiarui Wang, Zhenbo Qin, Da-Hai Xia, Yashar Behnamian, et al.. A mechanistic study on stress corro- sion cracking of sensitized AA5083 in a simulated water level fluctuation zone: combined impedance analysis and tensile tests. Corrosion Science, 2025, 245, pp.112701. ⟨10.1016/j.corsci.2025.112701⟩. ⟨hal-04882176⟩

HAL Id: hal-04882176

https://hal.sorbonne-universite.fr/hal-04882176v1

Submitted on 13 Jan 2025

HAL is a multi-disciplinary open access archive for the deposit and dissemination of scientific re- search documents, whether they are published or not. The documents may come from teaching and research institutions in France or abroad, or from public or pri- vate research centers.

L’archive ouverte pluridisciplinaire HAL, est des- tinée au dépôt et à la diffusion de documents scien- tifiques de niveau recherche, publiés ou non, émanant des établissements d’enseignement et de recherche français ou étrangers, des laboratoires publics ou privés.

HAL Authorization

## Page 2

Journal Pre-proof

A mechanistic study on stress corrosion cracking of sensitized AA5083 in a simulated water level fluctuation zone: combined impedance analysis and tensile tests

Zhe Liu, Jiarui Wang, Zhenbo Qin, Da-Hai Xia, Yashar Behnamian, Wenbin Hu, Bernard Tribollet

PII: S0010-938X(25)00028-9

DOI: https://doi.org/10.1016/j.corsci.2025.112701

Reference: CS112701

To appear in: Corrosion Science

Received date: 19 October 2024 Revised date:

## 15 December 2024

Accepted date: 10 January 2025

Please cite this article as: Zhe Liu, Jiarui Wang, Zhenbo Qin, Da-Hai Xia, Yashar Behnamian, Wenbin Hu and Bernard Tribollet, A mechanistic study on stress corrosion cracking of sensitized AA5083 in a simulated water level fluctuation zone: combined impedance analysis and tensile tests, Corrosion Science, (2025) doi:https://doi.org/10.1016/j.corsci.2025.112701

This is a PDF file of an article that has undergone enhancements after acceptance, such as the addition of a cover page and metadata, and formatting for readability, but it is not yet the definitive version of record. This version will undergo additional copyediting, typesetting and review before it is published in its final form, but we are providing this version to give early visibility of the article. Please note that, during the production process, errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 3

A mechanistic study on stress corrosion cracking of sensitized AA5083 in a simulated water level

fluctuation zone: combined impedance analysis and tensile tests

Zhe Liua, Jiarui Wanga, Zhenbo Qina,*, Da-Hai Xiaa,*, Yashar Behnamianb, Wenbin Hua, Bernard

Tribolletc

a School of Materials Science and Engineering, Tianjin University, Tianjin 300350, China

Journal Pre-proof

b Department of Chemical and Materials Engineering, University of Alberta, Edmonton, Alberta

T6G 1H9, Canada

c Laboratoire Interfaces et Systèmes Electrochimiques (LISE), UMR 8235, CNRS-Sorbonne

Université, Paris, France

*Corresponding authors.

E-mail addresses: qinzhb@tju.edu.cn (Z. Qin); dahaixia@tju.edu.cn (D. Xia);

Abstract

The stress corrosion cracking (SCC) susceptibility of sensitized 5083 aluminum alloy (AA) in the

water level fluctuation zone is greatly affected by the immersed-exposed alternating time. Here, a

novel device was established to simulate the SCC in the water level fluctuation zone with varying

immersed-exposed alternating time. The SCC mechanism of sensitized AA5083 was investigated

using slow strain rate tensile (SSRT) tests and electrochemical impedance spectroscopy (EIS)

analysis combined with constant load tests. With the prolongation of the immersed-exposed

alternating time from 1-1 to 120-120 min, the corrosion extent gradually increased and became

stable due to the water evaporation, salt concentration, and abundant oxygen supplement in the thin

electrolyte layer (TEL) on the alloy surface during the exposed process, which promoted the anodic

dissolution of Mg-rich phase at the grain boundaries (GBs). Thus, the tendency of intergranular

fracture increased under the stress, resulting in high SCC susceptibility. Combined effect of

corrosion and stress led to the formation of more defective surface oxide film with double-layer

structure in the water level fluctuation zone than that in the full immersion environment.

Keywords: Aluminum alloys; Sensitization; Stress corrosion cracking; Water level fluctuation zone;

Immersed-exposed alternating time; EIS.

## Page 4

## 1. Introduction

Aluminum-magnesium (5xxx series) alloys are widely used as structural materials in amphibious

aircraft, ships, and other marine engineering equipment due to their high specific strength, good

weldability, and excellent corrosion resistance [1-3]. However, a challenging problem for Al-Mg

alloys containing supersaturated Mg (>3.5 wt.%) is that prolonged exposure at elevated

Journal Pre-proof

temperatures (40~200 ℃) leads to precipitation of the anodic Al3Mg2 phase (β phase) on grain

boundaries (a phenomenon known as sensitization) [4-6], which increases the stress corrosion

cracking (SCC) susceptibility of alloys and adversely affects their service life.

SCC susceptibility can be significantly different in different marine environments [7-9]. In addition

to the full immersion zone and the atmospheric zone, the actual service environment of marine

equipment also involves the water level fluctuation zone, which is featured by immersed-exposed

alternation, an adequate oxygen supply, and a high salt concentration [10-12]. A water level

fluctuation zone consists of waterline, tidal, and splash subzones [13]. Although all three subzones

have similar environmental conditions, there is a significant difference in the immersed-exposed

alternating time. For floating marine structures (e.g., ships), the fluctuation zone mostly refers to the

waterline zone which has short immersed-exposed alternating time, keeping the surface of alloys

wet, and the effects of salt concentration and sufficient oxygen supplement can be ignored. For fixed

marine structures such as steel piles for sea-crossing bridges, the fluctuation zone is the tidal zone

of which the immersed-exposed alternating time is long, resulting in a great influence of Cl-

concentration and dissolved oxygen content on SCC. Researchers have carried out cyclic immersed-

exposed corrosion tests on marine structural materials (such as stainless steel and aluminum alloy),

finding that with prolonged immersed time, the density and depth of corrosion pits increased [14,

15], anodic dissolution caused by deposited Cl- was promoted [16-18], and the rupture of corrosion

product film was accelerated [19, 20], all of which resulted in an increase in SCC susceptibility. In

our previous work, under immersed-exposed cyclic conditions, a longer immersed time led to an

uneven and incomplete corrosion product film on AA5083-H111 [11]. Through the above discussion,

it can be found that previous studies of the SCC of metals in immersed-exposed cyclic environments

mainly focused on the immersed stage, ignoring the corrosion under the thin electrolyte layer (TEL)

of the alloy surface during the exposed process. Previous studies have demonstrated that the TEL

## Page 5

environment can strongly influence the SCC of alloys. Cheng et al. [21] reported that corrosion of

2024-T3 under the TEL was related to the layer thickness which controlled the oxygen reduction

and solute diffusion process. Wu et al. [22] found that SCC of bainite steel was more susceptible in

TEL than that in immersed environment due to the faster oxygen transportation. Therefore, it is

necessary to clarify the role of exposed process on the SCC of Al alloys under immersed-exposed

cycles. However, due to a lack of device to simulate SCC in a water level fluctuation zone, there is

Journal Pre-proof

limited research on the effects of the exposed process on the SCC of AA5083 under immersed-

exposed alternating conditions.

In this work, a novel SCC simulation device for a water level fluctuation zone is established, to

systematically reveal the effect of immersed-exposed alternating time on the SCC of sensitized

AA5083-O. The synergistic effect of corrosion and stress in an alternating immersed-exposed

environment was quantitatively evaluated with slow strain rate tensile (SSRT) tests and

electrochemical impedance spectroscopy (EIS) measurement combined with constant load tests.

The mechanism of SCC was analyzed using scanning electron microscope (SEM), energy dispersive

spectrometry (EDS), electron backscatter diffraction (EBSD), and transmission electron microscope

(TEM). The ultimate aim of this study is to provide a valuable reference for the safe service and the

anti-corrosion design of marine aluminum alloys in complex environments.

## 2. Experimental

### 2.1 Materials

The test materials were AA5083-O with a chemical composition (wt.%) of Mg 4.34, Mn 0.59, Fe

0.31, Si 0.12, Cr 0.08, Cu 0.05, Ti 0.03, Zn 0.01, and Al balance, which supplied by Southwest

Aluminum (Group) Co. Ltd., China. Prior to conducting experiments, alloy plates were sensitized

by aging at 150 °C in an environmental chamber (KSL-1200X) for up to 144 h, then air-cooled to

room temperature. Sensitized samples showed obvious SCC compared to as-received alloys (Fig.

S1 and Table S1).

### 2.2 Nitric acid mass loss test

The nitric acid mass loss test (NAMLT), an accelerated corrosion test, was conducted to evaluate

the degree of sensitization (DoS) according to ASTM G67 [23]. Intergranular corrosion (IGC)-

resistant materials showed DoS values of 1 to 15 mg/cm2, whereas alloys susceptible to intergranular

## Page 6

attack showed DoS values in excess of 25 mg/cm2 [23, 24].

Samples with a size of 50 × 6 × 3 mm were ground with silicon carbide (SiC) sandpaper to 5000

grit. Before testing, samples were immersed in 5 wt.% NaOH solution at 80 °C for 60 s, followed

by a water rinse and a 30 s immersion in 70 wt.% HNO3 solution at room temperature. After pre-

treatment, the samples were weighed, then immersed in concentrated nitric acid (HNO3) at 30 °C

for 24 h. Subsequently, the samples were removed from the HNO3, washed, dried, and weighed to

Journal Pre-proof

record the mass loss per unit area (mg/cm2). The NAMLT was performed at least three times for

each sample, and mass loss measurements were no more than 0.1 mg.

### 2.3 Experimental setup

To simulate the water level fluctuation experiments under various immersed-exposed alternating

time, a motorized device was employed, as shown in Fig. 1. The device consisted of an

electrochemical testing system, communicating vessels, an electric actuator, and a time-control

system. A tensile specimen of AA5083-O was installed in a plastic tank connected to a plastic pipe

at the bottom. During the tests, 3.5 wt.% NaCl solution was stored in a reservoir and continually

circulated through the testing system with an electric actuator. The water height in the plastic tank

was determined by the working distance of the electric actuator. The same liquid was always at the

same level in the containers that were connected at the bottom. When the electric actuator moved

up and down (70 mm), the water level fluctuation zone with a height of 35 mm was generated on

the sample surface. Time intervals for the periodical movement of the electric actuator were set via

a time delay relay, allowing control of various immersed-exposed alternating time.

## Page 7

Journal Pre-proof

Fig. 1. Schematic diagram of the device for SCC simulation under immersed-exposed cycles: (a) an

electrochemical testing system, (b) communicating vessels, (c) an electric actuator, (d) a time-

control system.

To determine the effects of immersed-exposed alternating time on the SCC of AA5083-O, two

groups of experiments were conducted. In group one, there were four conditions: one full immersion

environment and three water level fluctuation environments with different exposed/immersed time

ratios (EIRs) (Fig. 2). For EIR5, a specimen was immersed in 3.5 wt.% NaCl solution for 10 min,

followed by exposed in air for 50 min, and then keep this cycle. The other two conditions were EIR2

and EIR1. In group two, the EIR1 was chosen, and the effect of exposed process on the SCC of

AA5083 was verified by designing different immersed-exposed cycles. In this set of experiments,

five parameters were investigated: 1-1, 30-30, 60-60, 90-90, 120-120 min (immersed-exposed). All

experiments were operated at ambient temperature (25±2 ℃).

## Page 8

Journal Pre-proof

Fig. 2. Different exposed/immersed time ratios (EIRs) in a water level fluctuation zone: (a) EIR1,

immersed for 30 min and exposed for 30 min; (b) EIR2, immersed for 20 min and exposed for 40

min; (c) EIR5, immersed for 10 min and exposed for 50 min.

### 2.4 Slow strain rate tensile tests

The slow strain rate tensile (SSRT) tests were performed by placing the device (Fig. 1) on a LETRY

WDML-50 tensile testing machine. Tensile specimens were cut parallel to the rolling direction from

the alloy plate. The size of the specimen, shown in Fig. 3a, is based on GB/T 15970 [25], which

shows a bone shape with a gauge length of 20 mm. Prior to the test, all specimens were ground

sequentially with SiC sandpaper to 5000 grit and cleaned with alcohol. Except for the gauge section,

test specimens were masked with silica gel on the surface. A preload of ~10 N was applied to the

specimen before the experiment to eliminate gaps in the system. The experiments were carried out

in air and in 3.5 wt.% NaCl solution, both at room temperature, with a strain rate of 2×10-6/s. Each

test was repeated three times to ensure the reproducibility of the measurements.

After the fracture of specimens, the fracture time, the ultimate tensile strength, and the elongation

were calculated based on stress-strain curves. The SCC susceptibility index (ISCC) was calculated

from the elongation loss using the following equation [26]:

## Page 9

𝐼SCC = (1 −𝛿c

) × 100% (1)

𝛿0

where δc and δ0 are the elongation of the alloy in a corrosive environment and in air, respectively.

Journal Pre-proof

Fig. 3. (a) Geometry and dimension of the tensile specimen (unit: mm), (b) Sample preparation for

EIS tests.

### 2.5 In-situ electrochemical impedance spectroscopy tests under a constant load

Electrochemical impedance spectroscopy (EIS) tests under a constant load were performed using

the device shown in Fig. 1. The surface of the tensile specimen was covered with silica gel, only a

test zone of 1 cm2 was exposed (Fig. 3b). All the electrochemical tests were conducted when the test

zone was completely submerged in 3.5 wt.% NaCl solution.

The combined influence of corrosion and stress on the SCC of AA5083 was analyzed using the

following three tests. The experimental conditions are shown in Table 1.

Test 1: Specimen S1 was immersed in 3.5 wt.% NaCl solution without a load for 12 h.

Test 2: Specimen S2 was immersed in 3.5 wt.% NaCl solution with a load of 120% yield strength

(σs) for 12 h.

Test 3: Specimens S3, S4, and S5 were immersed in 3.5 wt.% NaCl solution under EIR1(1-1, 30-

30, 120-120 min, respectively) with a load of 120% σs for 24 h.

## Page 10

Table 1 Conditions of electrochemical tests.

Specimen Condition Loading stress Test time (h)

S1 Full immersion None 12

S2 Full immersion 120% σs 12

S3 EIR1 (1-1) 120% σs 24

S4 EIR1 (30-30) 120% σs 24

Journal Pre-proof

S5 EIR1 (120-120) 120% σs 24

| The | experiments |  |  | were conducted |  | at room |  | temperature |  | using | a | IviumStat | electrochemical |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| workstation |  |  | (Ivium | Technologies | BV | Company, |  |  | the Netherlands) |  |  | with | a conventional |  |  | three- |
| electrode |  | cell | system: | a specimen | as the | working |  | electrode |  | (WE), | a saturated |  | calomel | electrode |  | as |
| the | reference |  | electrode | (RE), | and a platinum |  | plate |  | as the counter | electrode |  |  | (CE). The | open | circuit |  |
| potential |  | (OCP) | of | sensitized | AA5083-O | was | initially |  | monitored | for | approximately |  | 30 | min | to ensure |  |
| stability. |  | Then | electrochemical |  | impedance | spectroscopy |  |  | (EIS) | measurements |  |  | were performed |  |  | at the |
| OCP | with | a | sinusoidal | potential | excitation | of | 10 | mV | amplitude | over | a | frequency | range | of | 100 | kHz |

to 10 mHz. Each experiment was conducted three times under the same conditions to ensure the

reproducibility and the reliability of the results. Experimental data were fitted by the measurement

model (a sequential regression of line shapes) using corresponding software. Then, impedance data

were simulated according to an analytical model using the non-commercial regression program

(Simad software) [27].

### 2.6 Microstructural characterization

The unsensitized and sensitized samples were etched in 9 vol% H3PO4 solution at 60 ℃ for 1 min

[28], and their surface morphologies were examined by a scanning electron microscope (SEM,

Hitachi SU1510, Japan). A SEM (Hitachi SU8600, Japan) equipped with energy dispersive X-ray

spectroscopy (EDS, Oxford X-MAX20) was used to observe the elemental composition of the

intermetallic particles (IMPs), the corrosion morphologies after the NAMLT, and the fracture and

side surface morphologies after the SSRT test. The surface morphologies of samples after the

constant load tensile test were obtained by an optical microscope (OM, Leica DM2700M, Germany).

A scanning transmission electron microscope (STEM, Talos F200X, America) equipped with a SDD

## Page 11

Super-X EDS system was used to characterize the precipitates of sensitized AA5083-O. For TEM,

the sample was ground to about 90 µm and polished by ion milling (Gatan, PIPS695).

A thermal field emission scanning electron microscope (FE-SEM, JSM-7200 F, JEOL ltd., Japan)

equipped with a Velocity™ Super electron backscatter diffraction (EBSD) system was employed to

analyze the microstructure of sensitized AA5083-O. The specimen was initially polished using 400#

- 5000# sandpapers, then ion polished using a Hitachi IM4000II instrument. The sample was tested

Journal Pre-proof

at 20 kV with a 15 mm working distance, a tilt angle of 70°, and a scanning step of 2 µm. EBSD

data were analyzed using OIM Analysis 7 software.

## 3. Results

### 3.1 Microstructural observation

Fig. 4 shows the etched surface morphologies of unsensitized and sensitized AA5083 in 9 vol%

H3PO4 solution. The grain boundaries (GBs) were not etched in unsensitized sample (Fig. 4a). In

contrast, almost all of the GBs in sensitized sample were etched and formed a nearly continuous

network (Fig. 4b) due to the corrosion of the Mg-rich phase along the GBs [28]. Two major types

of intermetallic particles (IMPs) were determined by SEM and EDS analysis (Fig. S2). The bright

particles are identified as Al6(Mn-Fe-Cr-Si) phase and the dark particles are Mg2Si, which have been

reported in previous studies [3, 29, 30].

Fig. 4. Surface morphologies of unsensitized (a) and sensitized (b) AA5083-O samples after being

etched in 9 vol% H3PO4 at 60 ℃ for 1 min.

The DoS value of unsensitized AA5083-O is 1.3 ± 0.2 mg/cm2, which meets the specifications for

IGC resistance according to the ASTM-G67 standard (DoS value ≤ 15 mg/cm2) [23]. After

## Page 12

undergoing sensitization at 150 °C for 144 h, the DoS value increased drastically to 57.2 ± 1.6

mg/cm2, indicating high IGC susceptibility of sensitized AA5083-O. IGC regions act as crack

initiation sites, resulting in an increase in SCC susceptibility [31-33]. Fig. 5 shows the corrosion

morphologies of the AA5083-O surface after the NAMLT. Only localized pitting corrosion are

observed in unsensitized AA5083-O (Fig. 5a1-a3), while the grain detachment of sensitized AA5083-

O is evident due to serious IGC (Fig. 5b1-b3). The difference in corrosion morphologies between

Journal Pre-proof

unsensitized and sensitized AA5083-O is related mainly to the distribution of Mg-rich precipitates

along the GBs. These corrosion images are consistent with the NAMLT results.

Fig. 5. Corrosion morphologies of unsensitized (a1) and sensitized (b1) AA5083-O samples after

NAMLT, (a2, b2) enlarged view of yellow dashed area in (a1, b1), (a3, b3) enlarged view of yellow

dashed area in (a2, b2).

Fig. 6 shows high-angle annular dark-field (HAADF-) STEM images and EDS results of sensitized

AA5083-O samples. Many spherical and rod-shaped Al6(Mn-Fe-Cr-Si) particles are detected, which

is consistent with the SEM observations of AA5083-O (Fig. S2). For the sensitized sample, it can

be observed that a massive Mg-rich phase is precipitated along the GBs, as shown in Fig. 6a, b. The

results of an EDS line scan are exhibited in Fig. 6c. The precipitate is about 100 nm thick, and the

peak Mg concentration is 34.6 wt.%, close to the Mg content of the β-Al3Mg2 phase (37.5 wt.%)

[31], suggesting that the observed Mg-rich precipitate is the β phase.

## Page 13

Journal Pre-proof

Fig. 6. (a) HAADF-STEM images of sensitized AA5083-O, (b) EDS mapping of the yellow dashed

area in (a), (c) EDS line scan analysis along the red arrow in (a).

EBSD results for sensitized AA5083-O are illustrated in Fig. 7. According to the band contrast (BC)

map (Fig. 7a) and the phase map (Fig. 7b), equiaxed grains are evident and a large number of Mg-

rich phases are precipitated along the GBs. Furthermore, Fig. 7c shows the kernel averaged

misorientation (KAM) results, which enables evaluations of the dislocation density and the degree

of inhomogeneous plastic deformation. A larger KAM value represents a higher degree of energy

storage and stress concentration [34]. In the KAM map, the green areas—which are considered to

be areas of stress concentration caused by lattice distortions and thermal strain—are mainly

distributed around the GBs (Fig. 7c). Crack nucleation points for SCC preferentially develop at

stress concentration in the alloy [35, 36], thus the formation of the β-Al3Mg2 phase is strongly

associated with the SCC resistance of the alloy.

## Page 14

Journal Pre-proof

Fig. 7. EBSD characterization of sensitized AA5083-O: (a) band contrast map, (b) phase map, (c)

kernel average misorientation map.

### 3.2 Slow strain rate tensile tests

#### 3.2.1 Under different exposed / immersed time ratios (EIRs)

Fig. 8a shows the engineering stress–strain curves of SSRT tests in air and in 3.5 wt.% NaCl solution

under different EIRs. The mechanical properties (tensile strength σ, elongation δ) and the calculated

SCC susceptibility index (ISCC) are exhibited in Fig. 8b and Fig. 8c respectively. SSRT tests data

under various EIRs are summarized in Table 2. Sensitized AA5083-O has an excellent elongation

of approximately 41% when tested in air; however, the elongation of the alloy rapidly decreases to

approximately 11% when the SSRT test was performed in 3.5 wt.% NaCl solution. The results above

demonstrate that sensitized AA5083-O is susceptible to SCC. Moreover, it is observed that the σ

and δ of sensitized AA5083-O increased gradually with an increase in EIRs (Fig. 8b). According to

Fig. 8c, the specimen’s ISCC order in different conditions is: solution > EIR1 > EIR2 > EIR5. A high

ISCC value represents high SCC susceptibility. Our experiments suggest that a longer immersed time

can improve the SCC susceptibility of sensitized AA5083-O.

## Page 15

350 (a)

Engineering stress (MPa)

Air Solution EIR1 EIR2 EIR5

Journal Pre-proof

0 10 20 30 40 0

Engineering strain (%)

(b)

Elongation

Tensile strength

Tensile strength (MPa)

Elongation (%)

Solution EIR1 EIR2 EIR5 Air

Various EIRs

(c)

63.6 67.5 72.1 74.0

ISCC (%)

Solution EIR1 EIR2 EIR5

Various EIRs

Fig. 8. SSRT test results of sensitized AA5083-O under various EIRs: (a) engineering stress–strain

curves, (b) statistics of tensile strength and elongation, (c) calculated results of ISCC.

## Page 16

Table 2 Summary of SSRT test data under various EIRs.

SSRT (2×10-6/s)

ISCC

Specimen Condition

(%) Fracture time

Ultimate tensile strength

Elongation

t (h)

σ (MPa)

δ (%)

Air

### 57.26 ± 0.58

337 ± 5

### 41.2 ± 0.4

—

Journal Pre-proof

Solution

### 14.94 ± 0.19

236 ± 8

### 10.7 ± 0.2

74.0

sensitized

EIR1 30-30

### 16.03 ± 0.97

248 ± 8

### 11.5 ± 0.7

72.1

AA5083-O

EIR2 20-40

### 18.63 ± 0.50

261 ± 3

### 13.4 ± 0.4

67.5

EIR5 10-50

### 20.83 ± 1.75

265 ± 18

### 15.0 ± 1.2

63.6

The fracture morphologies and side surfaces of AA5083-O alloy specimens after the SSRT tests in

air and in 3.5 wt.% NaCl solution are shown in Fig. 9. As can be seen in Fig. 9a1-a3, the fracture

morphology of AA5083-O in air is primarily a combination of a large number of dimples and small

quasi-cleavage planes (green dashed area), exhibiting ductile fracture characteristics, and only a few

short cracks are found on the surface (Fig. 9a4). However, the features of the AA5083-O fractures

in 3.5 wt.% NaCl solution under EIR5 are different compared to that in air. Fractures in the corrosive

medium are characterized by distinctive intergranular stress corrosion cracking (IGSCC) (red

dashed area), fewer and shallower dimples, and more extensive quasi-cleavage planes (Fig. 9b1-b3),

showing apparent brittle characteristics. In addition, the surface of the EIR5 specimen is severely

corroded, and many cracks perpendicular to the loading direction can be observed (Fig. 9b4). The

above results indicate that SCC occurs in the AA5083-O specimen in immersed-exposed alternating

conditions; these observations are consistent with the reduced elongation and the increased SCC

susceptibility in the SSRT test results.

## Page 17

Journal Pre-proof

Fig. 9. Fracture morphologies (a1-a3, b1-b3) and side surfaces (a4, b4) of sensitized AA5083-O after

SSRT tests in air (a1-a4) and EIR5 (b1-b4), (a2, a3) enlarged view of the yellow dashed area in (a1),

(b2, b3) enlarged view of the yellow dashed area in (b1).

#### 3.2.2 Under EIR1 with different immersed-exposed alternating time

Some trends can be obtained from the results of the first part of the experiment. However, since both

immersed time and exposed time are variables, it is difficult to clarify their respective effects on

SCC. Therefore, a second group of experiments under EIR1 was designed to make the single

exposed time the sole variable by controlling that the immersed time was always half of the total

experimental time.

Stress–strain curves under different immersed-exposed alternating time are illustrated in Fig. 10a.

The SCC characteristic parameters of each specimen are listed in Table 3. According to the SSRT

## Page 18

test results (Fig. 10b, c), with the prolongation of immersed-exposed alternating time from 1-1 to

120-120 min, the ultimate tensile strength of the specimen decreases from 271 MPa to 219 MPa,

the elongation decreases from 13.8% to 9.1%, and the calculated ISCC increases from 66.5% to 77.9%.

Hence, a long immersed-exposed alternating time decreases the SCC resistance of sensitized

AA5083-O. Notably, the mechanical properties first decrease, then gradually become stable as the

immersed-exposed alternating time is extended. It can be found that the exposed process has a

Journal Pre-proof

critical time point which roughly between 30 and 60 min.

(a)

Engineering stress (MPa)

1-1 30-30 60-60 90-90 120-120

0 2 4 6 8 10 12 14 16 0

Engineering strain (%)

(b)

Elongation

Tensile strength

Tensile strength (MPa)

Elongation (%)

1-1 30-30 60-60 90-90 120-120 Immersed-exposed alternating time under EIR1 (min)

## Page 19

80 (c)

77.9 78.6 76.9 72.1

66.5

ISCC (%)

Journal Pre-proof

1-1

120-120 90-90 60-60 30-30

Immersed-exposed alternating time under EIR1 (min)

Fig. 10. SSRT test results of sensitized AA5083-O under EIR1 with different immersed-exposed

alternating time: (a) engineering stress–strain curves, (b) statistics of tensile strength and elongation,

(c) calculated results of ISCC.

Table 3 Summary of SSRT test data under EIR1 with different immersed-exposed alternating time.

SSRT (2×10-6/s)

Ultimate tensile

ISCC

Specimen Condition

(%) Fracture time

Elongation

strength

t (h)

δ (%)

σ (MPa)

Air

### 57.26 ± 0.58

337 ± 5

### 41.2 ± 0.4

—

EIR1 1-1

### 19.44 ± 1.20

271 ± 11

### 13.8 ± 0.6

66.5

sensitized

EIR1 30-30

### 16.03 ± 0.97

248 ± 8

### 11.5 ± 0.7

72.1

AA5083-O

EIR1 60-60

### 13.24 ± 0.73

226 ± 9

### 9.5 ± 0.5

76.9

EIR1 90-90

### 12.22 ± 0.94

215 ± 6

### 8.8 ± 0.7

78.6

EIR1 120-120

### 12.65 ± 0.75

219 ± 2

### 9.1 ± 0.5

77.9

Fig. 11 shows the typical fracture morphologies and side surfaces after SSRT test under EIR1 with

| different | immersed-exposed |  | alternating | time. | The | fracture | can | be divided | into | three distinct |  | regions: |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dimple | region, | smooth | quasi-cleavage | plane, | and | IGSCC | region, | as | distinguished | by | green | and | red |

dashed lines (Fig. 11a1, b1 and c1). Therefore, the fracture model of the alloy under different

## Page 20

immersed-exposed alternating time is a mixture of ductile and brittle features. Remarkably, the

extent of IGSCC region differs among the three specimens. With an increase in immersed-exposed

alternating time, the IGSCC region becomes larger. Furthermore, secondary cracks (highlighted by

yellow arrows) are observed in IGSCC region. SCC susceptibility can be assessed based on the

number of secondary cracks in the fracture [37]. The specimen under immersed-exposed alternating

time of 120-120 min has the maximum number of secondary cracks (Fig. 10c2), and the highest SCC

Journal Pre-proof

susceptibility. From Fig. 11 a3, b3 and c3, the size and number of cracks (indicated by orange arrows)

increase and the corrosion of the sample surface is aggravated with a prolongation of immersed-

exposed alternating time. The morphology results obtained from SEM coincide well with the SSRT

test results.

Fig. 11. Fracture morphologies (a1, a2, b1, b2, c1, c2) and side surfaces (a3, b3, c3) of sensitized

AA5083-O after SSRT tests under different immersed-exposed alternating time of 1-1 (a1-a3), 30-

30 (b1-b3), and 120-120 (c1-c3) min, (a2, b2, c2) enlarged view of the blue dashed area in (a1, b1, c1).

Fig. 12 shows the morphologies of AA5083-O corrosion products after SSRT tests under different

immersed-exposed alternating time (1-1, 30-30, 120-120 min). On the surface of the sample under

## Page 21

1-1 min, almost no corrosion products are generated (Fig. 12a1, a2). With an increase in immersed-

exposed alternating time, some small flocculent corrosion products can be observed on the sample

under 30-30 min (Fig. 12b1, b2). When the immersed-exposed alternating time was 120-120 min

(Fig. 12c1, c2), corrosion products were further deposited, and fragmented corrosion products can

be detected on the sample. Meanwhile, some “white circular patches” formed on the surface of the

sample under 120-120 min; similar phenomenon was reported in our previous work [10]. It can be

Journal Pre-proof

seen that the corrosion products coverage in the long immersed-exposed alternating time is higher

than that in the short immersed-exposed alternating time, suggesting the diffusion of ions is more

difficult in the former condition. All of the corrosion products are mainly composed of Al and O,

which might correspond to the presence of Al2O3 or Al(OH)3. In addition, the crack sizes on the

surface of these three samples are different. The sample under 120-120 min has the widest crack

(about 30 μm), followed by the sample under 30-30 min and then the sample under 1-1 min. Notably,

the sample with a immersed-exposed alternating time of 1-1 min exhibits a more tortuous crack

propagation path with more deflections (Fig. 12a2). In contrast, a relatively smooth and straight

crack propagation path with no obvious deflections is observed in the sample with a immersed-

exposed alternating time of 120-120 min, as shown in Fig. 12c2. Ma et al. [38] investigated the

fatigue crack propagation characteristics of AA5083-O, and found that more tortuous fatigue crack

propagation paths exhibited better fatigue properties. Similar results were obtained in the present

study. Therefore, it is believed that cracks will preferentially expand under a long immersed-exposed

alternating time compared to a short immersed-exposed alternating time.

## Page 22

Fig. 12. Morphologies of corrosion products of sensitized AA5083-O after SSRT tests under

different immersed-exposed alternating time: (a1) 1-1 min, (b1) 30-30 min, (c1) 120-120 min, (a2, b2,

c2) enlarged view of the yellow dashed area in (a1, b1, c1).

### 3.3 EIS measurements

To further investigate the SCC of sensitized AA5083-O samples under different immersed-exposed

alternating time, EIS tests were performed using the device shown in Fig. 1. The AA5083-O sample

Journal Pre-proof

numbers and the test conditions are shown in Table 1. Fig. 13a shows the Nyquist plots and Fig. 13b

shows the Bode plots. The Nyquist plots of all samples exhibit two capacitive loops. Generally

speaking, a larger capacitive arc radius represents a higher corrosion resistance. The capacitive loop

radiuses decrease significantly with an increase in stress and immersed-exposed alternating time.

Meanwhile, from specimen S1 to S5, the values of the impedance modulus |Z|0.01Hz decrease from ~

105 Ω·cm2 to ~ 104 Ω·cm2 (Fig. 13b), and this trend is similar to changes in the radius of the

capacitance arc. Thus, it is obvious that the increase in stress and immersed-exposed alternating

time reduces the SCC resistance of AA5083-O samples.

(a)

(b) Sample 1 Sample 2 Sample 3 Sample 4 Sample 5 —— Fitting line

1.5

-Zim/(×104Ω·cm2)

1.0

### 1.78 Hz

-Zim/(×104Ω·cm2)

|Z|/(Ω·cm2)

0.5

### 3.16 Hz

### 0.75 Hz

-θ/⁰

0.0 0.5 1.0 1.5 0.0

Sample 1 Sample 2 Sample 3 Sample 4 Sample 5 —— Fitting line

Zre/(×104Ω·cm2)

### 0.01 Hz

### 1.33 Hz

### 3.16 Hz

### 0.01 Hz

### 0.1 Hz

0 1 2 3 4 5 6 7 8 9 0

10-2 10-1 100 101 102 103 104 105 100

Zre/(×104Ω·cm2)

f/(Hz)

Fig. 13. EIS plots of sensitized AA5083-O samples under different conditions: (a) Nyquist plot, (b)

Bode plot.

After a preliminary graphical analysis, the impedance data were regressed by the measurement

model [39-42] to identify the frequency-dependent error structure and eliminate inconsistent data.

A model composed of a solution resistance (Re) in series with a number of Voigt elements

(resistance-capacitance circuits) has been generally acknowledged to be a useful measurement

model (Fig. S3). Following the procedure described by Agarwal et al. [39, 40], several Voigt

## Page 23

elements were added to the model until a statistically good fit was obtained with the smallest number

(k) of elements. One or more model parameters included zero within their 95.4% confidence

intervals.

The fitting results obtained by the measurement model are listed in Table 4. Re is the solution

resistance, Rp is the polarization resistance related to the SCC resistance of samples (Rp = R1+ R2+…

+ Rk) and Ceff is the effective capacitance of the oxide film. Even though the value of Re is small, its

Journal Pre-proof

effect on impedance modulus and phase angle in high-frequency range cannot be neglected. Fig. 14

shows ohmic resistance-corrected Bode plot. Constant phase element (CPE) behavior is evident

above 100 Hz. CPE behavior is generally attributed to a distribution of time constants along the axis

normal to the electrode surface (normal distribution) [43].

It is worth noting that the values of Ceff are obtained by fitting the impedance data at high frequency.

The thickness of the oxide film (δ) is related to the Ceff, and can be calculated with Eq. (2) [44]:

𝛿= 𝜀0𝜀𝑆

(2)

𝐶eff

where ε0 is the vacuum dielectric constant (8.8542 × 10-14 F·cm-1), ε is the dielectric constant, and S

is the test area of the sample (1cm2). According to Tran et al. [45], the value of ε is 11.5. Here, the

value of ε is also assumed to be 11.5.

|Z| (Ω·cm2)

-θ (⁰)

Sample 1 Sample 2 Sample 3 Sample 4 Sample 5

10-2 10-1 100 101 102 103 104 105 10-1

f (Hz)

Fig. 14 Ohm resistance-corrected Bode plot of samples under different conditions.

## Page 24

The results of Rp, Ceff, and δ are summarized in Fig. 15. The values of Rp exhibit significant

differences in the five samples. Specifically, the Rp value of S1 is the largest (172.14

kΩ·cm2), whereas the Rp value of S5 is the smallest (10.87 kΩ·cm2), reflecting an increase in the

corrosion rate. Meanwhile, the Rp of the sample under a short immersed-exposed alternating time

(1-1 min) is almost three times as large as that of the sample under a long immersed-exposed

Journal Pre-proof

alternating time (120-120 min). This tendency demonstrates that an increase in immersed-exposed

alternating time degrades the SCC resistance. Furthermore, the thinner the oxide film formed on the

surface of the sample, the weaker the SCC resistance of the sample. Fig. 15 shows that the applied

stress causes a slight decrease in the oxide film thickness, from 15.86 nm to 14.03 nm. It is attributed

to the deformation-induced increase in electrochemical activity, dislocation density and surface

roughness [46, 47], accelerating the corrosion. The film thickness decreases significantly to 4.08 nm

under immersed-exposed cycles. With the extension of the immersed-exposed alternating time, the

film thickness decreases first, then increases.

Table 4 EIS fitting results of sensitized AA5083-O under different conditions.

Re

Rp

Ceff

δ

Sample

(Ω·cm2)

(Ω·cm2)

(F·cm-2)

(nm)

1 11.87±0.19 1.72×105±2.6×104 6.42×10-7±3.5×10-8 15.86

2 17.09±0.39 1.01×105±5.5×103 7.26×10-7±4.6×10-8 14.03

3 6.54±0.11 3.53×104±1.9×103 2.25×10-6±2.9×10-7 4.52

4 5.94±0.03 2.21×104±6.6×102 8.58×10-6±4.7×10-7 1.19

5 7.50±0.07 1.09×104±3.2×102 2.49×10-6±2.4×10-7 4.08

Ceff (a)

(b)

Rp

15.86

16 δ

172.14

8.580

14.03

Ceff (μF·cm-2)

Rp (kΩ·cm2)

100.50

4.52

2.494

| 40 |  |  | 2 |  |  | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | 22.11 | 10.87 | 0.642 | 0.726 | 1.19 | 2 |

S1 S2 S3 S4 S5 0

S1 0

S5 S4 S3 S2

Sample

Sample

## Page 25

Fig. 15. Calculated results of (a) Rp, (b) Ceff and δ of samples under different conditions.

The EIS fitting results of sensitized AA5083-O suggest that further modelling of the impedance data

should consider the electrochemical and chemical processes occurring at the Mg-rich phase.

Previous studies revealed that the corrosion behavior of AA5083 was mainly controlled by Mg

dissolution in the β phase that caused defects in the oxide film [5, 48, 49]. Considering the

Journal Pre-proof

electrochemical activity of the Mg-rich particles in Al-Mg alloys, it is important to take into account

the gradients in electrical properties of the oxide film. In this work, the oxide layer is considered as

a dielectric layer, with a gradient in resistivity in the direction normal to the surface.

Since Mg dissolution had a negative influence on the corrosion behavior of AA5083, especially for

sensitized samples, a model of pure magnesium proposed by Baril et al. [50] was used. An

electrochemical equivalent circuit (EEC) model shown in Fig. 16 was employed to further analyze

the electrochemical behavior of sensitized AA5083-O in 3.5 wt.% NaCl solution under different

immersed-exposed alternating time. This circuit contains four electrical components: Re, Zox, ZF and

Cdl, where Re is the electrolyte resistance and Zox is the impedance describing the oxide film as a

dielectric layer. According to previous literature, the oxide film formed on the matrix is mainly

composed of Al oxi-hydroxides and included Mg-rich species [51]. In the ohmic resistance-

corrected Bode plot (Fig. 14), a clear plateau is evident above 100 Hz, which corresponds to a CPE

behavior. Thus, the power-law model was used to analyze Zox, as given in Eq. (3) [52]:

𝑍ox = 𝑔𝛿𝜌𝛿

1−𝛼

−1 + 𝑗𝜔ε0𝜀)𝛼 (3)

(𝜌0

where ρ0 and ρδ are the boundary values of resistivity at the metal/oxide interface and at the

oxide/electrolyte interface, respectively. α is the CPE exponent and 𝑔 is a function of α:

𝑔= 1 + 2.88(1 −𝛼)2.375 (4)

The Mg corrosion process is proposed below:

𝑘1→ Mgads

＋+ e− (5)

Mg

𝑘2

＋

⇌ 𝑘22

Mg2＋+ e− (6)

Mgads

𝑘3→Mg2＋+ OH−+ 1

＋+ H2O

## 2 H2

(7)

Mgads

where ki is the rate constant of each reaction (index i). ZF is the faradaic impedance that describes

## Page 26

the Mg dissolution in the β phase. ZF is given by the following equation:

(𝛽𝑗𝜔+ 𝐾1)(𝐾−2𝑁(𝜔) + 𝐷

𝛿D) + (𝐾2 + 𝑘3)𝛽𝐷

𝑍F = 1

𝛿D

(8)

𝑟1[𝛽𝑗𝜔(𝐾−2𝑁(𝜔) + 𝐷

𝛿D) + (2𝐾2 + 𝑘3)𝛽𝐷

𝛿D −𝑘3𝛽𝐾−2𝑁(𝜔)] + 𝑟2 𝐷

𝐹𝐴

𝛿D (𝛽𝑗𝜔+ 2𝐾1 + 𝑘3𝛽)

where F is the Faraday’s constant (96485 C/mol), A is the free electrode surface area, j is the

imaginary unit, and ω is the angular frequency. β is the maximum number of sites per surface unit

which can be occupied by the adsorbate Mg2+, Ki is the normalized rate constant of each reaction,

Journal Pre-proof

and N(ω) is the usual Warburg impedance. D is the diffusion coefficient of Mg2+, δD is the thickness

of diffusion layer, and r1, r2 are the notations used to simplify the calculation.

𝑟1 = 𝐾1𝑏1(1 −𝜃) (9)

(0) (10)

𝑟2 = 𝐾2𝑏2𝛽𝜃+ 𝐾−2𝑏−2𝐶Mg2+

where bi is the activation coefficient with the potential, θ is the surface coverage fraction of the

- is the concentration of Mg2+ ion at the electrode interface. The

adsorbed species, and 𝐶Mg2+

detailed derivation process of the Eq. (8) is given in the supporting information.

Cdl represents the electric double layer capacitance, which can be negligible compared to Zox because

the active area corresponding to Cdl is very small with respect to the area coated by oxide film. With

this assumption, the impedance of this system can be expressed by Eq. (11):

𝑍F = 𝑅e + 1 1 𝑍ox + 1

(11)

𝑍F

In the present study, the data analysis includes two steps. First, we propose to analyze the high

frequency loop. This high frequency loop is corresponding to the impedance of the oxide film (Zox)

in parallel to the faradaic impedance (ZF), and the faradaic impedance in high frequency is

corresponding to the charge transfer resistance of Mg dissolution (ZF = Rct). Thus, in the first step,

the high frequency loop was fitted by Zox // Rct, to determine four parameters shown in Eq. (3, 11)

(Re, Rct, α and ρδ). In the fitting at high frequency, ρ0 was fixed to 1013 Ω·cm and the values of δ

extracted from the measurement model (Fig. 15b) were also fixed. In the second step, the obtained

parameters in the first fitting were fixed. The model, referred to as Zox∥ZF (described in Eq. (3, 8

and 11)), was regressed to experimental data in the whole frequency range. EIS fitting results in the

whole frequency range is shown in Fig. S4. The non-commercial regression program, Simad

software developed at the LISE UMR 8235 CNRS, Sorbonne University, Paris [27], was used to

## Page 27

determine the parameters corresponding to the impedance data. These results are summarized

in Table 5, with the sensitivity coefficient indicated.

The Zox∥ZF model could be considered as a meaningful model to describe the reaction mechanism

of the corrosion of sensitized AA5083-O. Because of the interest in the properties of the oxide film

on the sample surface, only two parameters (Rct, α) were analyzed. Rct represents the corrosion

kinetics of Mg dissolution, and α represents the homogeneity of the oxide films formed on the matrix.

Journal Pre-proof

With an increase in stress and immersed-exposed alternating time, the values of Rct decrease, which

corresponds to the gradually decreasing capacitance arc radius at high frequency. The results also

show that α values are similar for specimens S1-S4 (0.90-0.92), suggesting that the homogeneity of

the oxide films was similar. However, the α value for specimen S5 is significantly lower (about

0.83), which might be caused by the long immersed-exposed alternating time (120-120 min).

Fig. 16. Electrochemical equivalent circuit for sensitized AA5083-O samples under different

conditions.

## Page 28

Table 5 Parameters extracted (using Simad software) from the Zox//ZF model for EIS data of sensitized AA5083-O under different conditions.

Re

Rct

ρδ

δD

D

K1

K2

K22

k3

β

b1

b2

b22

(Ω·

α

| (Ω·cm2) | (Ω·cm) | (nm) | (cm−2 | s−1) | (cm−2 | s−1) | (cm−2 | s−1) | (cm−2 | s−1) | (cm−2 | s−1) | (mol | cm−2) | (V−1) | (V−1) | (V−1) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 12.90 5.88×104 | 0.90 2.89×105 | 370.69 | 3.93×10-7 |  | 5.25×10-2 |  | 1.49×10-9 |  | 0.86 |  | 2.99×10-9 |  | 0.45 |  | 5.62 | 1.47 | 1.23 |
| 4.33 4.98 | 0.20 15.81 | 2.42 | 2.42 |  | 12.19 |  | 6.11 |  | 2.42 |  | 3.89 |  | 2.13 |  | 3.24 | 23.63 | 9.47 |
| 18.04 3.68×104 | 0.93 4.48×105 | 351.63 | 4.89×10-7 |  | 4.02×10-2 |  | 1.51×10-9 |  | 0.34 |  | 1.68×10-9 |  | 0.29 |  | 6.09 | 1.76 | 1.06 |
| 2.18 2.44 | 0.11 10.73 | 1.77 | 1.77 |  | 8.96 |  | 3.07 |  | 1.77 |  | 3.66 |  | 1.51 |  | 2.29 | 10.25 | 8.37 |
| 6.79 1.35×104 | 0.93 5.75×105 | 397.64 | 5.55×10-7 |  | 5.54×10-2 |  | 4.36×10-9 |  | 0.92 |  | 7.08×10-9 |  | 0.26 |  | 12.61 | 4.50 | 2.12 |
| 4.24 5.52 | 0.26 26.18 | 3.19 | 3.19 |  | 15.73 |  | 6.51 |  | 3.19 |  | 4.61 |  | 2.76 |  | 4.42 | 16.19 | 13.34 |
| 5.61 1.08×104 | 0.90 4.50×107 | 484.21 | 1.12×10-7 |  | 1.34×10-2 |  | 1.21×10-9 |  | 0.01 |  | 1.18×10-9 |  | 0.17 |  | 12.03 | 3.00 | 2.06 |
| 5.61 3.69 | 0.26 11.03 | 2.19 | 2.19 |  | 9.26 |  | 3.17 |  | 2.19 |  | 4.08 |  | 1.62 |  | 2.31 | 13.42 | 11.88 |
| 7.26 5.87×103 | 0.83 4.40×106 | 498.65 | 3.81×10-7 |  | 5.40×10-2 |  | 2.12×10-9 |  | 0.07 |  | 1.45×10-9 |  | 0.48 |  | 8.10 | 2.40 | 1.44 |
| 2.84 3.37 | 0.30 8.73 | 2.06 | 2.06 |  | 10.70 |  | 2.77 |  | 2.06 |  | 5.31 |  | 1.67 |  | 2.52 | 9.81 | 10.81 |

## Page 29

### 3.4. Surface corrosion morphology

The surface corrosion morphologies of samples under different immersed-exposed alternating time

with a load of 120% σs for 24 h are shown in Fig. 17. Randomly selected surfaces were used to

evaluate the degree of corrosion. A few shallow corrosion pits are observed on the sample subjected

to immersed-exposed alternating time of 1-1 min (Fig. 17a1-a3). With the prolongation of immersed-

exposed alternating time, more severe localized corrosions occur on the sample surface. Extensive

Journal Pre-proof

pits with a relatively large size can be observed on the sample surface under 30-30 min. Also, some

corrosion cavities develop and practically cover a tenth of the surface under 120-120 min. It may be

ascribed to the localized corrosion of the second phases and the propagation of the microcracks

especially along the GBs with the combined effect of stress and corrosion.

The geometrical data of corrosion attacks are calculated and shown in Table 6. Pixel value analysis

was utilized to calculate the corrosion coverage fraction of the sample surface. The corrosion

coverage fraction, which is a quantitative parameter for the pits nucleation and growth rate [53],

exhibits different features on the three samples. By analyzing the results in Table 6, the prolonged

immersed-exposed alternating time results in a remarkable increase in the corrosion coverage

fraction from 1.06% to 9.87%, indicating the continuous initiation and propagation of corrosion

attacks.

## Page 30

Journal Pre-proof

Fig. 17. Surface corrosion morphologies of sensitized AA5083-O under different immersed-

exposed alternating time with a load of 120% σs for 24 h: (a1-a3) 1-1 min, (b1-b3) 30-30 min, (c1-c3)

120-120 min.

Table 6 Corrosion coverage fraction of sensitized AA5083-O under different immersed-exposed

alternating time.

| Specimen | Condition | Corrosion | coverage | fraction | (%) | Average | coverage | fraction | (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | LHR1 1-1 | 1.08 |  |  |  | 1.06 | ± 0.04 |  |  |

1.09

4.95

sensitized

LHR1 30-30

### 5.04 ± 0.18

5.25

AA5083-

O

4.93

10.20

LHR1 120-120

### 9.87 ± 0.32

9.86

9.56

## Page 31

## 4. Discussion

### 4.1 Resistivity curves of the oxide films

To identify the distribution of resistivity, the resistivity curves ρ(x) = f(x) of oxide films are given

by Eq. (12) [52]:

𝜌(𝑥) = 𝜌δ[𝜌δ

+ (1 −𝜌δ

)(𝑥

𝛿)𝛾]−1 (12)

𝜌0

𝜌0

where x is the position through the depth of the film, and γ is a constant indicating how sharply the

Journal Pre-proof

resistivity varies. It is shown that [52]:

𝛾 = 1

## 1 −𝛼

(13)

Based on α and ρδ values extracted from Simad software, and δ values calculated from the

measurement model, the resistivity curves of the oxide films formed on all samples are calculated

(Fig. 18).

Inner dense layer

ρ (Ω·cm)

Outer defective layer

ρ (Ω·cm)

0.0 0.2 0.4 1011

x (nm)

Sample 1 Sample 2 Sample 3 Sample 4 Sample 5

0 2 4 6 8 10 12 14 16 18 20 104

x (nm)

Fig. 18. Resistivity curves for oxide films formed on sensitized AA5083-O under different

conditions.

Fig. 18 shows that the resistivity curves of all samples have similar shapes. A plateau at a value of

resistivity of ρ0 is first observed, followed by a decrease in the resistivity. This feature of the

resistivity is in good agreement with previous studies [45, 51, 54]. Previous analysis revealed a

double-layer structure in oxide films: an outer layer composed of Al oxi-hydroxides, including Mg-

rich species, with a gradient in chemical composition in the direction normal to the surface, and a

## Page 32

more homogeneous inner layer, mostly composed of Al2O3.

By comparing the resistivity curves of S1 and S2, it can be found that applied stress makes the oxide

film more prone to rupture, and the decrease rate of film resistivity increases. Under immersed-

exposed alternating conditions, the resistivity of S3, S4, and S5 decrease faster compared to S1 and

S2 in full immersion environment. This is related to the loose and uneven oxide films caused by

immersed-exposed cycles. Meanwhile, with the extension of immersed-exposed alternating time,

Journal Pre-proof

the inner dense layers become thinner. It is worth noting that the thickness of the oxide film and the

slope of the resistivity curves decrease first, then increase with the extension of immersed-exposed

alternating time. According to previous studies, oxide films formed on the sample surface can be

disrupted at the Mg-rich phase under short immersed-exposed alternating time [51, 55], leading to

a decrease in film thickness. The formation of corrosion products above the Mg-rich phase might

block some of the active surface area, which could explain the increase in the thickness of the oxide

film under a long immersed-exposed alternating time.

### 4.2 The effects of stress and corrosion on the SCC of sensitized AA5083-O

#### 4.2.1 The corrosion behavior in SCC

Due to the defects on the surface of sensitized AA5083-O, the applied stress during tests caused the

oxide film to rupture, allowing the Al matrix to be exposed. The β (Al3Mg2) phase at the GBs

considerably influences the SCC susceptibility of Al-Mg alloys. The potential of the β phase which

is -1.29 V vs. the saturated calomel electrode (SCE) in 3.5 wt.% NaCl, is lower than the potential of

the Al matrix (-0.65 VSCE) [56]. As the anode in corrosive environments, the β phase dissolves,

leading to IGC in Al-Mg alloys. As shown in Fig. 4b, the grain morphology of sensitized AA5083-

O is distinctly visible due to the dissolution of the β phase. IGC usually causes a loss of grain binding,

and can be a precursor to SCC [32, 57]. At the same time, the micro-galvanic effect between the

exposed Al matrix and the surrounding IMPs also induces corrosion. The above processes provide

initiation sites and propagation pathways for cracks, and produce an acidified environment at the

occlusive crack tip due to the hydrolysis reaction (Eq. (14)). The low pH of the acidified crack tip

can lead to the dissolution of Al matrix, and further promotes crack propagation.

Al3+ + 3H2O →3H+ + Al(OH)3 (14)

Moreover, stress (120% σs) has a great influence on the corrosion of AA5083-O. Li et al. [58]

revealed that stress affected the micro-galvanic corrosion behavior of Al alloys. The effect of

## Page 33

deformation on the electrochemical potential is described in Eq. (15) [59]:

∆φ = −∆G

𝑛𝐹 (15)

where Δφ is the change in standard electrode potential, ΔG is the change in Gibbs free energy caused

by deformation, n is the number of electrons released when Al atoms dissolve in solution, and F is

the Faraday constant (96485 C/mol). It can be seen that deformation reduces the electrode potential,

and regions with significant strain tend to dissolve.

Journal Pre-proof

It is reported that hydrogen embrittlement can influence the SCC of Al alloys [60-62]. The

mechanism of hydrogen embrittlement suggests that the active [H] generated by the corrosion

process diffuses along the GBs under tensile stress, which further embrittles the GBs and promotes

crack propagation. However, all the tests in this work are performed at open circuit potential without

imposed polarization, so the hydrogen content in the samples is low and can be neglected. Thus, it

is the anodic dissolution mechanism that increases SCC susceptibility, causing the failure of

sensitized AA5083-O.

#### 4.2.2 Crack initiation and propagation

According to the preferential dissolution described above, the β phase at the GBs is preferentially

dissolved and pits are generated. The stress distribution of pits at the GBs is affected by the following

three conditions: First, as the precipitates at the GBs disrupt the original perfect coherent interface,

the lattice distortion leads to the generation of internal stresses [63, 64]. Second, the force lines of

the external stress are distorted at pits and the stress field is unstable, resulting in an increase in

localized stress [64, 65]. Third, in the process of plastic deformation, the intragranular dislocations

slip to the GBs and pile up, causing high stress [66]. However, due to corrosion attacks, damaged

GBs are unable to stimulate new dislocation sources in adjacent grains to cause stress relaxation.

Because of the three conditions described above, cracks initiate at the bottom of pits. As corrosion

continues, crack tips stay sharp, which further intensifies stress concentration. Slips occur at crack

tips (i.e., plastic deformation) and secondary cracks (crack bifurcation) can be initiated due to the

corrosion of the newly exposed anodic Mg-rich phase and the Al matrix.

#### 4.2.3 Fracture mechanism analysis

The macroscopic morphologies of the fractures of AA5083-O under different immersed-exposed

alternating time (Fig. 11a1, b1, c1) show different characteristics from the periphery to the core. For

## Page 34

the periphery of the fracture, microcracks first appear on the GBs, weakening the deformation

capacity of the GBs. Therefore, the fracture of the alloy in this area mainly manifests the

intergranular feature. The fracture morphologies in other parts of the periphery show cleavage

features, which is due to the decline of deformation ability caused by the surface corrosion. In short,

because of the corrosion, an AA5083-O sample with face-centered cubic (FCC) structure shows a

smooth quasi-cleavage plane and an IGSCC region, which are rare in conventional tensile testing.

Journal Pre-proof

Therefore, the periphery of the fracture is considered to be brittle. For the core region of the fracture,

it carries the maximum axial stress during tensile deformation. This stress, causes a large number of

microvoids to be initiated at the interface between the IMPs and the surrounding Al matrix. The

further growth and coalescence of microvoids lead to crack initiation [67]. The stress concentration

induces plastic deformation in the slip band in front of the crack tip, resulting in crack propagation

until fracture failure. The large number of dimples observed in the core region of Fig. 11 are the

result of the growth of microvoids. In addition, compared with brittle areas, this area exhibits the

ridge-like features, which is a typical characteristic of ductile fractures. Hence, the core region of

the fracture is considered as ductile area, which plays a major role in maintaining the plastic

deformation ability of the alloy.

In summary, the crack behavior and fracture mechanism of brittle areas on alloy are mainly

dominated by corrosion, while those of ductile areas are primarily affected by tensile stress. The

area ratio of the two at fracture directly affects the elongation of the alloy. According to Fig. 11a1,

b1 and c1, with the prolongation of immersed-exposed alternating time, the proportion of brittle areas

gradually increases, and the deformation ability of AA5083-O decreases, which is completely

consistent with the change in elongation shown in Fig. 10b. This indicates that the exposed process

in immersed-exposed cycle has a significant influence on SCC.

### 4.3 The effect of immersed-exposed alternating conditions on the SCC of sensitized AA5083-O

In the immersed-exposed alternating environment, the SCC of an alloy is mainly controlled by two

processes: the immersed process (full immersion in solution) and the exposed process (exposure to

the atmosphere). The latter needs more attention based on the current research. From a second group

of EIR1 experiments, it can be seen that the difference among all samples is the single exposed time

in immersed-exposed cycle. This facilitates a targeted study of the effects on SCC of the exposed

process. When exposed to the atmosphere, the surface of the specimen was covered with a thin

## Page 35

electrolyte layer (TEL). According to previous studies, the TEL environment influences (1)

electrochemical reactions during the exposed process [21, 68], (2) the initiation/propagation of

corrosion pits [68, 69], and (3) hydrogen production/adsorption [9], all of which affect SCC.

The environmental features of the exposed process can be summarized as follows: (1) As the

exposed process is prolonged, the TEL on the specimen surface gradually becomes thinner due to

water evaporation, resulting in an increase in chloride concentration, and Cl- can accelerate the

Journal Pre-proof

corrosion of alloys [10]. (2) During the exposed process, the supplement of oxygen is adequate,

promoting an oxygen reduction reaction (Eq. (16)). Diffusion of produced OH- is limited in the TEL,

leading to the enrichment of OH- and the alkalization of the electrolyte. It should be noted that this

phenomenon does not conflict with the localized acidification of the crack tip. Wang et al. [70]

showed that the residual electrolyte on the alloy surface after a TEL exposure is alkaline (pH ~ 9),

which might facilitate corrosion on the aluminum alloy surface. Huang et al. [71] found that, with

an increase in pH, the degree of corrosion was intensified for AA2024-T3 immersed in 1 M NaCl

solution at low temperatures. Thus, the presence of abundant oxygen and OH- accelerates the

corrosion rate of AA5083-O. This conclusion agrees with the results of Rp shown in Fig. 15a. (3)

Due to the finite volume of solution in the exposed process, a limited diffusion of ions gives rise to

a localized increase in the concentration of aggressive corrosion ions, which facilitates the initiation

and the propagation of corrosion pits and restricts the repassivation of pits. R. P. Vera Cruz et al. [72]

certified that the immersed-exposed cycle enhanced pit growth and probably promoted the

generation of new pits which commonly existed in clusters or colonies. Zhang et al. [68] found that

the pit growth rate of pure magnesium increased under the TEL. The surface corrosion morphologies

(Fig. 17) and the geometrical results (Table 6) confirm that the corrosion coverage increases with

the continuous corrosion attacks under the long immersed-exposed alternating time.

O2 + 2H2O + 4e−→4OH− (16)

The exposed period has a critical time point, as certified by the SSRT tests results shown in Fig. 10.

The SCC susceptibility first increases, then stablizes with the extension of immersed-exposed

alternating time. It can be concluded that the negative effects of a high salt concentration and a

sufficient oxygen supply intensify at first, owing to the water evaporation in the TEL. With a single

exposed time of 1 to 120 min in immersed-exposed cycle, the specimen surface dries completely in

about 30 to 60 min, leading to the cessation of corrosion; therefore, there is no obvious change in

## Page 36

the mechanical properties or in the calculated ISCC under a long immersed-exposed alternating time.

### 4.4 Quantitative estimation of the roles of immersed and exposed processes

The SCC of aluminum alloys in a water level fluctuation zone consists of a immersed process and

a exposed process. Corrosion and stress synergistically participate in the SCC of sensitized AA5083-

O in a chloride environment. According to the electrochemical tests, as the immersed time of all

tensile samples are kept the same (Table 1), the contributions to the degree of SCC of the

Journal Pre-proof

abovementioned factors can be quantitatively estimated. Since electrochemical tests cannot be

performed in the TEL, the effects of corrosion and stress during the exposed process are not

discussed separately. The calculation is based on the polarization resistance Rp (Fig. 15a), which is

inversely proportional to the degree of SCC. The calculation procedures (Fig. 19) are concisely

described as follows: (Ⅰ) the Rp1 for S1 acts as a reference; (Ⅱ) by comparing the EIS results of the

samples immersed in 3.5 wt.% NaCl solution for 12 h with (S2) and without (S1) 120% σs, the loss

of the value between Rp2 and Rp1 (ΔRps) can be obtained, which is attributed to the synergistic effect

of applied stress during the immersed process; (Ⅲ) the loss of polarization resistance between S3/

S4/ S5 (under different immersed-exposed alternating time for 24 h with 120% σs) and S2 (ΔRpd) is

attributed to the influence of stress and corrosion during the 12 h exposed process.

Fig. 19. Calculation procedures of the contribution of corrosion, stress, and their synergistic effect

on SCC during immersed and exposed processes.

## Page 37

Fig. 20 shows the calculated results, including the true value (a) and the relative contribution

percentage (b) of the immersed and exposed processes in the SCC of sensitized AA583-O. Under

immersed-exposed alternating conditions, the negative influence caused by the synergistic effect of

applied stress (ΔRps) is rather slight (a relative contribution of 41.6%). By comparing S3, S4, and

S5, it is seen that with an extension of the immersed-exposed alternating time, the negative influence

of the exposed process (ΔRpd) gradually increases, the effect ratio of which increases from 37.9%

Journal Pre-proof

to 52.1% (Fig. 20b). Hence, during the entire SCC process, the exposed process significantly

damages the polarization resistance of the samples and dominates the SCC of sensitized AA5083-

O.

(a)

200 (b)

Rpn Rp1 ΔRps ΔRpd

Rpn ΔRps ΔRpd

172.14 172.14 172.14

S1

100%

Rp (kΩ·cm2)

S2

58.4% 41.6%

Sample

35.30

10.87 22.11

S3

20.5%

41.6%

37.9%

S4

12.8% 45.6%

41.6%

-50

-65.20 52.1%

-89.63 -78.39 -71.64 -71.64 -71.64

S5

6.3%

41.6%

-100

S3

S5 S4

0 20 40 60 80 100

Sample

Rp percent (%)

Fig. 20. The results of the effect of immersed and exposed processes on Rp loss in the SCC of

sensitized AA5083-O under different immersed-exposed alternating time: (a) true values obtained

from Fig. 15a, (b) calculated percentages from (a).

In summary, the synergistic effects of corrosion and stress lead to the SCC of sensitized AA5083-O

in immersed-exposed alternating chloride environments. A schematic diagram of the SCC

mechanism of sensitized AA5083-O (Fig. 21) was obtained via the above discussion. The uneven

oxide film on the surface ruptures at weak regions of sensitized AA5083-O, resulting in the

penetration of Cl-. When the anodic β phase along the GBs dissolves, an acidified crack tip appears

(Fig. 21d), providing crack propagation paths and leading to the brittle intergranular cracking in the

periphery of the fracture. Due to microvoids aggregation, a ductile fracture occurs in the core region

of the AA5083-O. In addition, the synergistic effect in the exposed process is enhanced compared

with that in the immersed process (Fig. 21a) because of the salt concentration, abundant oxygen

supplement, and electrolyte alkalization (Fig. 21c), causing more severe SCC (Fig. 21b).

## Page 38

Journal Pre-proof

Fig. 21. Schematic diagram of the SCC of sensitized AA5083-O in immersed-exposed alternating

chloride environments: (a) immersed process, (b) exposed process, (c) enlarged view of a thin

electrolyte layer, (d) enlarged view of a crack tip.

## 5. Conclusions

The SCC on sensitized AA5083-O in a water level fluctuation zone was investigated. The main

conclusions are drawn as follows:

- The resistivity curves demonstrated that a double-layer structure of oxide film was formed on

sensitized AA5083-O. The inner layer was homogeneous, and the outer layer had a gradient in

chemical composition. Compared with the full immersion environment, the thickness of the inner

layer decreased and the oxide film became less protective under the immersed-exposed cyclic

conditions.

- With a prolongation of the single exposed time from 1 to 120 min in immersed-exposed cycle,

the SCC susceptibility first increased to about 78%, then gradually became stable. Thus, the exposed

period had a critical time point of roughly 30-60 min due to the complete evaporation of the thin

electrolyte layer on the sample surface.

- The time of immersed and exposed processes can jointly influence the SCC of sensitized

AA5083-O. While with an increase of the single exposed time in immersed-exposed cycle, the

## Page 39

exposed process gradually dominated the SCC of AA5083-O. When the single exposed time

exceeded the critical time, the effect of the exposed process on SCC ultimately accounted for 52.1%

due to the salt concentration, abundant oxygen supplement, and electrolyte alkalization.

- Under the applied stress of 120% σs, the periphery of an AA5083-O fracture dissolved anodically,

showing the brittle features of an intergranular fracture and a quasi-cleavage fracture, whereas the

core region showed a ductile fracture due to the aggregation of microvoids. The area ratio of the

Journal Pre-proof

two at the fracture of sensitized AA5083-O could directly affect the elongation of the alloy.

- Our findings deepen the mechanistic understanding of SCC of Al-Mg alloys in a water level

fluctuation zone and provide a reliable testing method for SCC of metals in the water level

fluctuation zone.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships

that could have influenced the work reported in this paper.

Acknowledgments

This work was financially supported by the National Natural Science Foundation of China (Nos.

52171077 and 52031007). The authors also thank Professor François Huet in Sorbonne University

for the help in EIS fitting with the Simad software (https://lise-www.sorbonne-

universite.fr/en/simad).

Data Availability

Data are made available on request.

References

[1] C.-R. Song, B.-X. Dong, S.-Y. Zhang, H.-Y. Yang, L. Liu, J. Kang, J. Meng, C.-J. Luo, C.-G. Wang,

K. Cao, J. Qiao, S.-L. Shu, M. Zhu, F. Qiu, Q.-C. Jiang, Recent progress of Al–Mg alloys: Forming and

preparation process, microstructure manipulation and application, Journal of Materials Research and

Technology, 31 (2024) 3255-3286.

[2] C. Meng, D. Zhang, H. Cui, L. Zhuang, J. Zhang, Mechanical properties, intergranular corrosion

behavior and microstructure of Zn modified Al–Mg alloys, J Alloy Compd, 617 (2014) 925-932.

[3] Y. Li, B. Yang, M. Zhang, H. Wang, W. Gong, R. Lai, Y. Li, J. Teng, The corrosion behavior and

mechanical properties of 5083 Al-Mg alloy manufactured by additive friction stir deposition, Corrosion

Science, 213 (2023) 110972.

[4] D.L. Foley, A.C. Leff, A.C. Lang, M.L. Taheri, Evolution of β-phase precipitates in an aluminum-

## Page 40

magnesium alloy at the nanoscale, Acta Materialia, 185 (2020) 279-286.

[5] J.A. Lyndon, R.K. Gupta, M.A. Gibson, N. Birbilis, Electrochemical behaviour of the β-phase

intermetallic (Mg2Al3) as a function of pH as relevant to corrosion of aluminium–magnesium alloys,

Corrosion Science, 70 (2013) 290-293.

[6] R. Zhang, S.P. Knight, R.L. Holtz, R. Goswami, C.H.J. Davies, N. Birbilis, A Survey of Sensitization

in 5xxx Series Aluminum Alloys, Corrosion, 72 (2015) 144-159.

[7] B. Sun, X. Huang, Y. Pan, T. Yan, Y. Zhang, M. Sun, Z. Liu, L. Fan, X. Li, A comparative study on

the passive film and SCC behavior of Ti-6Al-3Nb-2Zr-1Mo alloy at various test temperatures in

simulated seawater, Corrosion Science, 233 (2024) 112066.

Journal Pre-proof

[8] H. Tian, Z. Cui, H. Ma, P. Zhao, M. Yan, X. Wang, H. Cui, Corrosion evolution and stress corrosion

cracking behavior of a low carbon bainite steel in the marine environments: Effect of the marine zones,

Corrosion Science, 206 (2022) 110490.

[9] Z.Y. Liu, W.K. Hao, W. Wu, H. Luo, X.G. Li, Fundamental investigation of stress corrosion cracking

of E690 steel in simulated marine thin electrolyte layer, Corrosion Science, 148 (2019) 388-396.

[10] D.-H. Xia, Y. Ji, R. Zhang, Y. Mao, Y. Behnamian, W. Hu, N. Birbilis, On the localized corrosion of

AA5083 in a simulated dynamic seawater/air interface—Part 1: Corrosion initiation mechanism,

Corrosion Science, 213 (2023) 110985.

[11] C.-M. Deng, D.-H. Xia, R. Zhang, Y. Behnamian, W. Hu, N. Birbilis, On the localized corrosion of

AA5083 in a simulated dynamic seawater/air interface—Part 2: effects of wetting time, Corrosion

Science, 221 (2023) 111367.

[12] Y. Ji, Y. Mao, L. Dang, D.-H. Xia, W. Hu, A high-resolution characterisation of localised corrosion

of AA5083-H111 in simulated seawater by TEM, Corrosion Engineering, Science and Technology, 58

(2023) 223-229.

[13] D.-H. Xia, Y.Y. Ji, Y.C. Mao, C.-M. Deng, Y. Zhu, W.B. Hu, Localized Corrosion Mechanism of

2024 Aluminum Alloy in a Simulated Dynamic Seawater/Air Interface, Acta Metallurgica Sinica, 59

(2023) 297-308.

[14] L. Guo, S.R. Street, H.B. Mohammed-Ali, M. Ghahari, N. Mi, S. Glanvill, A. Du Plessis, C.

Reinhard, T. Rayment, A.J. Davenport, The effect of relative humidity change on atmospheric pitting

corrosion of stainless steel 304L, Corrosion Science, 150 (2019) 110-120.

[15] C. Peng, G. Cao, T. Gu, C. Wang, Z. Wang, C. Sun, The effect of dry/wet ratios on the corrosion

process of the 6061 Al alloy in simulated Nansha marine atmosphere, Corrosion Science, 210 (2023)

110840.

[16] M. Yu, H. Zu, K. Zhao, J. Liu, S. Li, Effects of dry/wet ratio and pre-immersion on stress corrosion

cracking of 7050-T7451 aluminum alloy under wet-dry cyclic conditions, Chinese Journal of Aeronautics,

31 (2018) 2176-2184.

[17] G. Li, M. Du, J. Wang, G. Huang, L. Ma, Effect of hydrogen on pitting corrosion of 2205 duplex

stainless steel under alternating dry/wet marine environment, International Journal of Hydrogen Energy,

48 (2023) 17983-17994.

[18] W. Hao, Z. Liu, W. Wu, X. Li, C. Du, D. Zhang, Electrochemical characterization and stress

corrosion cracking of E690 high strength steel in wet-dry cyclic marine environments, Materials Science

and Engineering: A, 710 (2018) 318-328.

[19] J. Yu, H. Wang, Y. Yu, Z. Luo, W. Liu, C. Wang, Corrosion behavior of X65 pipeline steel:

Comparison of wet–Dry cycle and full immersion, Corrosion Science, 133 (2018) 276-287.

[20] K. Gong, M. Wu, G. Liu, Comparative study on corrosion behaviour of rusted X100 steel in dry/wet

## Page 41

cycle and immersion environments, Construction and Building Materials, 235 (2020) 117440.

[21] Y.L. Cheng, Z. Zhang, F.H. Cao, J.F. Li, J.Q. Zhang, J.M. Wang, C.N. Cao, A study of the corrosion

of aluminum alloy 2024-T3 under thin electrolyte layers, Corrosion Science, 46 (2004) 1649-1667.

[22] W. Wu, W. Hao, Z. Liu, X. Li, C. Du, Comparative study of the stress corrosion behavior of a

multiuse bainite steel in the simulated tropical marine atmosphere and seawater environments,

Construction and Building Materials, 239 (2020) 117903.

[23] ASTM G67-13, Standard Test Method for Determining the Susceptibility to Intergranular Corrosion

of 5xxx Series Aluminum Alloys by Mass Loss After Exposure to Nitric Acid (NAMLT Test), ASTM

International, 2014.

Journal Pre-proof

[24] N. Kumar, G.P. Chaudhari, Sensitization and stress corrosion cracking characteristics of 5059 alloy

vis-à-vis 5083 alloy after reversion treatments, Engineering Failure Analysis, 156 (2024) 107782.

[25] GB/T 15970.4-2000 Corrosion of metals and alloys—Stress corrosion testing—Part 4 : Preparation

and use of uniaxially loaded tension specimens, GB/T 15970, 2010.

[26] Z.Y. Liu, X.G. Li, C.W. Du, G.L. Zhai, Y.F. Cheng, Stress corrosion cracking behavior of X70 pipe

steel in an acidic soil environment, Corrosion Science, 50 (2008) 2251-2257.

[27] F. Huet, P. Rousseau, H. Takenouti, Simad software for simulating and fitting electrochemical

impedances, (2012) https://lise-www.sorbonne-universite.fr/en/simad.

[28] J. Kaufman, J. Racek, M. Cieslar, P. Minárik, M.A. Steiner, S.R. Mannava, V.K. Vasudevan, A.

Sharma, M. Böhm, J. Brajer, J. Pilař, L. Pína, T. Mocek, The effect of laser shock peening with and

without protective coating on intergranular corrosion of sensitized AA5083, Corrosion Science, 194

(2022) 109925.

[29] G. Yi, B. Sun, J.D. Poplawsky, Y. Zhu, M.L. Free, Investigation of pre-existing particles in Al 5083

alloys, J Alloy Compd, 740 (2018) 461-469.

[30] A. Aballe, M. Bethencourt, F.J. Botana, M.J. Cano, M. Marcos, Localized alkaline corrosion of alloy

AA5083 in neutral 3.5% NaCl solution, Corrosion Science, 43 (2001) 1657-1674.

[31] W. Gao, Y. Gu, L. Chen, H. Liang, D. Wang, M. Seifi, J.J. Lewandowski, Effects of sensitization on

environmentally assisted cracking of AA5083-H128 Al–Mg alloy, Journal of Materials Research and

Technology, 25 (2023) 681-697.

[32] N.J.H. Holroyd, T.L. Burnett, M. Seifi, J.J. Lewandowski, Improved understanding of environment-

induced cracking (EIC) of sensitized 5XXX series aluminium alloys, Materials Science and Engineering:

A, 682 (2017) 613-621.

[33] J. Qin, W. Zhao, Z. Yan, R. Wang, Z. Yu, Z. Shi, C. Liu, B. Wang, Intergranular corrosion and stress

corrosion cracking properties evaluation and mechanism study of multi-microalloyed 2519 Al alloy,

Corrosion Science, 236 (2024) 112288.

[34] S.-S. Rui, Y.-B. Shang, Y. Su, W. Qiu, L.-S. Niu, H.-J. Shi, S. Matsumoto, Y. Chuman, EBSD

analysis of cyclic load effect on final misorientation distribution of post-mortem low alloy steel: A new

method for fatigue crack tip driving force prediction, International Journal of Fatigue, 113 (2018) 264-

276.

[35] T. Fujii, T. Sawada, Y. Shimamura, Nucleation of stress corrosion cracking in aluminum alloy 6061

in sodium chloride solution: Mechanical and microstructural aspects, J Alloy Compd, 938 (2023) 168583.

[36] S. Vantadori, A. Zanichelli, C. Ronchei, D. Scorza, A. Carpinteri, Investigation on crack nucleation

location in fretting-affected Al 7050-T7451 alloy, International Journal of Fatigue, 163 (2022) 107016.

[37] Z. Zhang, Z. Hao, H. Wang, D. Zhang, J. Zhang, Modifying the microstructure and stress distribution

of crossover Al-Mg-Zn alloy for regulating stress corrosion cracking via retrogression and re-aging

## Page 42

treatment, Materials Science and Engineering: A, 884 (2023) 145564.

[38] M. Ma, J. Zhang, D. Yi, B. Wang, Investigation of high-cycle fatigue and fatigue crack propagation

characteristic in 5083-O aluminum alloy, International Journal of Fatigue, 126 (2019) 357-368.

[39] P. Agarwal, M.E. Orazem, L.H. Garcia ‐ Rubio, Measurement Models for Electrochemical

Impedance Spectroscopy: I . Demonstration of Applicability, J Electrochem Soc, 139 (1992) 1917.

[40] P. Agarwal, O.D. Crisalle, M.E. Orazem, L.H. Garcia‐Rubio, Application of Measurement Models

to Impedance Spectroscopy: II . Determination of the Stochastic Contribution to the Error Structure, J

Electrochem Soc, 142 (1995) 4149.

[41] P. Agarwal, M.E. Orazem, L.H. Garcia‐Rubio, Application of Measurement Models to Impedance

Journal Pre-proof

Spectroscopy: III . Evaluation of Consistency with the Kramers‐Kronig Relations, J Electrochem Soc,

142 (1995) 4159.

[42] P. Agarwal, O.C. Moghissi, M.E. Orazem, L.H. Garcia-Rubio, Application of Measurement Models

for Analysis of Impedance Spectra, Corrosion, 49 (1993) 278-289.

[43] J.-B. Jorcin, M.E. Orazem, N. Pébère, B. Tribollet, CPE analysis by local electrochemical impedance

spectroscopy, Electrochim Acta, 51 (2006) 1473-1479.

[44] B. Hirschorn, M.E. Orazem, B. Tribollet, V. Vivier, I. Frateur, M. Musiani, Determination of

effective capacitance and film thickness from constant-phase-element parameters, Electrochim Acta, 55

(2010) 6218-6227.

[45] T.T.M. Tran, B. Tribollet, E.M.M. Sutter, New insights into the cathodic dissolution of aluminium

using electrochemical methods, Electrochim Acta, 216 (2016) 58-67.

[46] Z. Cui, Z. Liu, L. Wang, X. Li, C. Du, X. Wang, Effect of plastic deformation on the electrochemical

and stress corrosion cracking behavior of X70 steel in near-neutral pH environment, Materials Science

and Engineering: A, 677 (2016) 259-273.

[47] P. Qin, H. Ma, Y. Cui, R. Liu, P. Ju, F. Wang, L. Liu, The corrosion behavior of 316 stainless steel

under the cooperative effect of plastic stress and UV illumination in 3.5 wt % NaCl solution, Corrosion

Science, 223 (2023) 111466.

[48] L. Cabrera-Correa, L. González-Rovira, A. Ojeda-López, J. de Dios López-Castro, F.J. Botana,

Localized and stress corrosion cracking of sensitized Al-Mg-Sc-Zr alloy manufactured by laser powder

bed fusion, Corrosion Science, 218 (2023) 111166.

[49] G.R. Argade, N. Kumar, R.S. Mishra, Stress corrosion cracking susceptibility of ultrafine grained

Al–Mg–Sc alloy, Materials Science and Engineering: A, 565 (2013) 80-89.

[50] G. Baril, G. Galicia, C. Deslouis, N. Pébère, B. Tribollet, V. Vivier, An Impedance Investigation of

the Mechanism of pure Magnesium Corrosion in Sodium sulfate solutions, J Electrochem Soc, 154 (2007)

108-113.

[51] C. Nkoua, J. Esvan, B. Tribollet, R. Basseguy, C. Blanc, Combined electrochemical impedance

spectroscopy and X-ray photoelectron spectroscopy analysis of the passive films formed on 5083

aluminium alloy, Corrosion Science, 221 (2023) 111337.

[52] B. Tribollet, V. Vivier, M.E. Orazem, EIS technique in passivity studies: determination of the

dielectric properties of passive films, Encyclopedia of Interfacial Chemistry, (2018) 93-107.

[53] W. Song, H.J. Martin, A. Hicks, D. Seely, C.A. Walton, W.B. Lawrimore Ii, P.T. Wang, M.F.

Horstemeyer, Corrosion behaviour of extruded AM30 magnesium alloy under salt-spray and immersion

environments, Corrosion Science, 78 (2014) 353-368.

[54] B. Ter-Ovanessian, J. Galipaud, S. Marcelin, B. Tribollet, B. Normand, Dielectric bi-layer model for

electrochemical impedance spectroscopy characterisation of oxide film, Electrochim Acta, 492 (2024)

## Page 43

144307.

[55] L. Esteves, C.S. Witharamage, J. Christudasjustus, G. Walunj, S.P. O'Brien, S. Ryu, T. Borkar, R.E.

Akans, R.K. Gupta, Corrosion behavior of AA5083 produced by high-energy ball milling, J Alloy Compd,

857 (2021) 158268.

[56] Y. Zhang, Y. Zhu, R.K.W. Marceau, L. Jiang, L. Wang, X. Gao, Q. Zhang, L. Hu, R. Zhang, C.

Hutchinson, W. Sun, Enhancing the strength and sensitization resistance of 5xxx alloys via nanoscale

clustering induced by room-temperature cyclic plasticity, Corrosion Science, 227 (2024) 111729.

[57] X. Meng, Z. Yang, Y. Li, Z. Dong, D. Leimin, X. Zhang, Intergranular corrosion in AA5083 alloy:

The influence of grain boundary segregation and its detection via TEM, Journal of Materials Research

Journal Pre-proof

and Technology, 30 (2024) 8529-8538.

[58] N. Li, C. Dong, C. Man, X. Li, D. Kong, Y. Ji, M. Ao, J. Cao, L. Yue, X. Liu, M. Du, Insight into

the localized strain effect on micro-galvanic corrosion behavior in AA7075-T6 aluminum alloy,

Corrosion Science, 180 (2021) 109174.

[59] Q.Y. Wang, X.F. Luo, X.S. Zhang, T.Y. Liu, H.B. Zheng, L.J. Dong, Y.C. Xi, S.L. Bai, Stress

corrosion cracking behavior and mechanism of aging treated Monel K500 alloy in flowing seawater,

Journal of Materials Science, 58 (2023) 6784-6802.

[60] M. Safyari, M. Moshtaghi, S. Kuramoto, On the role of traps in the microstructural control of

environmental hydrogen embrittlement of a 7xxx series aluminum alloy, J Alloy Compd, 855 (2021)

157300.

[61] N.D. Alexopoulos, C. Charalampidou, P. Skarvelis, S.K. Kourkoulis, Synergy of corrosion-induced

micro-cracking and hydrogen embrittlement on the structural integrity of aluminium alloy (Al-Cu-Mg)

2024, Corrosion Science, 121 (2017) 32-42.

[62] H. Kamoutsi, G.N. Haidemenopoulos, V. Bontozoglou, S. Pantelakis, Corrosion-induced hydrogen

embrittlement in aluminum alloy 2024, Corrosion Science, 48 (2006) 1209-1224.

[63] S.H. Kayani, S. Park, K. Euh, J.B. Seol, J.G. Kim, H. Sung, Dislocation-aided electrochemical

behavior of precipitates in stress corrosion cracking of Al–Zn–Mg–Cu alloys, Materials Characterization,

190 (2022) 112019.

[64] X. He, W. Zhang, X. Li, Modeling of Mode I crack-tip dislocation nucleation in three FCC materials:

Ni, Cu and Al, Mechanics of Materials, 196 (2024) 105068.

[65] Y. Sun, Q. Pan, S. Lin, X. Zhao, Z. Liu, W. Li, G. Wang, Effects of critical defects on stress corrosion

cracking of Al–Zn–Mg–Cu–Zr alloy, Journal of Materials Research and Technology, 12 (2021) 1303-

1318.

[66] H. Dai, S. Shi, C. Guo, Z. Ning, Y. Kuang, X. Chen, The synergistic effect between fluoridation

degradation and dislocation sliding on stress corrosion failure of Monel 400 alloy in HF vapor, Corrosion

Science, 224 (2023) 111489.

[67] R.H. Dauskardt, R.D. Pendse, R.O. Ritchie, Effects of pre-existing grain boundary microvoid

distributions on fracture toughness and fatigue crack growth in low alloy steel, Acta Metallurgica, 35

(1987) 2227-2242.

[68] T. Zhang, C. Chen, Y. Shao, G. Meng, F. Wang, X. Li, C. Dong, Corrosion of pure magnesium under

thin electrolyte layers, Electrochim Acta, 53 (2008) 7921-7931.

[69] Z. Dan, I. Muto, N. Hara, Effects of environmental factors on atmospheric corrosion of aluminium

and its alloys under constant dew point conditions, Corrosion Science, 57 (2012) 22-29.

[70] L. Wang, J. Liang, H. Li, L. Cheng, Z. Cui, Quantitative study of the corrosion evolution and stress

corrosion cracking of high strength aluminum alloys in solution and thin electrolyte layer containing Cl,

## Page 44

Corrosion Science, 178 (2021) 109076.

[71] I.W. Huang, R. Buchheit, Uniform Corrosion Dependence on Temperature and pH of Aluminum

Alloys 2024-T3, ECS Transactions, 66 (2015) 97.

[72] R.P.V. Cruz, A. Nishikata, T. Tsuru, Pitting corrosion mechanism of stainless steels under wet-dry

exposure in chloride-containing environments, Corrosion Science, 40 (1998) 125-139.

Journal Pre-proof

CRediT authorship contribution statement

Zhe Liu: Conceptualization, Methodology, Investigation, Writing – original draft. Jiarui Wang:

Writing – review & editing. Zhenbo Qin: Methodology, Writing – review & editing. Da-Hai Xia:

Writing – review & editing, Funding acquisition. Yashar Behnamian: Writing – review & editing.

## Page 45

Wenbin Hu: Writing – review & editing, Funding acquisition. Bernard Tribollet: Methodology,

Writing – review & editing.

Declaration of Competing Interest

Journal Pre-proof

The authors declare that they have no known competing financial interests or personal relationships

that could have appeared to influence the work reported in this paper

Highlights

• A device to simulate SCC in the water level fluctuation zone was designed.

• The role of exposed and immersed processes in SCC was quantitatively estimated.

• The double-layer structure of surface oxide film was demonstrated by EIS fitting.