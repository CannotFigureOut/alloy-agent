## Page 1

Accepted Manuscript

Towards a high strength aluminium alloy development methodology for selective laser melting

Qingbo Jia, Paul Rometsch, Sheng Cao, Kai Zhang, Xinhua Wu

PII: S0264-1275(19)30212-6 DOI: https://doi.org/10.1016/j.matdes.2019.107775 Article Number: 107775 Reference: JMADE 107775

To appear in: Materials & Design

Received date:

## 5 February 2019

Revised date:

## 19 March 2019

Accepted date:

## 30 March 2019

Please cite this article as: Q. Jia, P. Rometsch, S. Cao, et al., Towards a high strength aluminium alloy development methodology for selective laser melting, Materials & Design, https://doi.org/10.1016/j.matdes.2019.107775

This is a PDF file of an unedited manuscript that has been accepted for publication. As a service to our customers we are providing this early version of the manuscript. The manuscript will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final form. Please note that during the production process errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

## Page 2

ACCEPTED MANUSCRIPT

Towards a high strength aluminium alloy development methodology for selective laser melting

Qingbo Jia1,2*, Paul Rometsch1,2,3*, Sheng Cao1,2, Kai Zhang1,2, Xinhua Wu1,2

1Monash Centre for Additive Manufacturing, Notting Hill, VIC 3168, Australia

2Department of Materials Science and Engineering, Monash Univeristy, Clayton, VIC 3800, Australia

3Arvida Research and Development Centre, Rio Tinto, Jonquière, G7S 4K8, Québec, Canada

ACCEPTED MANUSCRIPT

- Corresponding authors.

E-mail address: qingbo.jia@monash.edu (Q. Jia)

paul.rometsch@riotinto.com (P. Rometsch)

## Page 3

ACCEPTED MANUSCRIPT

Abstract

Selective Laser Melting (SLM) has received tremendous attentions due to its high degree of

flexibility for the design and fabrication of geometrically complex parts. However, the

majority of the currently applied metals for this advanced technology are still based on the

traditional weldable and/or castable alloys, and the resulting mechanical properties of SLM

ACCEPTED MANUSCRIPT

fabricated samples are often mediocre. This is because the conventional alloys are not

designed to accommodate the dynamic metallurgical characteristics of the SLM process and

the benefits offered by SLM are not fully captured. In this study, an experimentally-based

novel alloy development methodology utilising wedge mould casting and laser remelting is

proposed, and the processability and properties of the developed alloys can be predicted for

SLM. By mimicking the high solidification rate of the SLM process, unconventionally large

amounts of solute were successfully placed into solution in the aluminium (Al) matrix. A

high strength Al-Mn-Sc based alloy has been successfully developed and verified by SLM

processing. The developed alloy possessed an average yield strength of about 430 MPa and a

ductility of 21% in the as fabricated state, compared to approximately 570 MPa and 18%

after direct ageing for 5 h at 300 °C, respectively.

Keywords: Alloy development; Additive manufacturing; Selective laser melting; Aluminium

alloy; Scandium

## Page 4

ACCEPTED MANUSCRIPT

## 1. Introduction

Selective laser melting (SLM), as one of the most important members of the metal additive

manufacturing (AM) family, has attracted growing attention in recent years for its ability to

fabricate complex metallic components [1,2]. Due to its consecutive track-by-track and layer-

by-layer building nature, SLM offers the capability of manufacturing parts with a high degree

ACCEPTED MANUSCRIPT

of geometrical freedom, which can break down the barriers of traditional manufacturing

processes without adding additional cost [3]. Moreover, the unmelted powders can be

recycled and reused in the future, which effectively lowers the usage and waste of raw

materials. By virtue of the above advantages of design freedom and manufacturing flexibility,

there is now a growing demand from many industrial sectors, such as aerospace, automotive,

marine and medical fields, for critical engineering parts to be built by SLM [4].

To further exploit the advantages of this innovative process and optimise the functionality

of the customised parts, lighter and stronger materials like Al alloys that are adaptable to the

SLM process are in heavy demand. However, the number of applied Al alloys for this

advanced technology is still very limited and the resultant properties are often mediocre [5,6].

This is because most of the currently used Al alloys for SLM (such as AlSi7Mg, AlSi12 and

AlSi10Mg) were originally designed for normal casting techniques, wherein the solidification

characteristics differ significantly from the more dynamic environment in the SLM process

[7,8]. Other attempts have been made to adapt the 2xxx and 7xxx series wrought alloys to

SLM process and avoid the hot tearing cracks by adding extra inoculants [9,10]. However,

the resultant properties are only comparable to their wrought counterparts as the potential

benefits arising from the ultrafast solidification rate in the SLM process are still underutilised

with those alloy systems. As such, to increase the number of Al alloys that can be

successfully processed by SLM and concomitantly improve the mechanical properties, there

## Page 5

ACCEPTED MANUSCRIPT

is now growing realisation that high performance Al alloys have to be designed specifically

for the SLM process.

Among all the alloying elements, the transition (or rare earth) metal element Sc is regarded

as one of the most effective strengthening elements in Al alloys, and it has been reported that

small addition can markedly improve the alloy mechanical properties after heat treatment

ACCEPTED MANUSCRIPT

[11]. Furthermore, previous studies have indicated that the strengthening potential can be

improved by increasing the cooling rate [12-14]. During the SLM process, the solidification

rate within molten pools measuring several hundred microns in size can go up to 104-106 K/s,

which provides the possibility of trapping significantly more Sc into solid solution [15]. After

a subsequent ageing treatment, the decomposition of the supersaturated Sc in the Al matrix

into a correspondingly large volume fraction of nano-sized Al3Sc precipitates provides great

potential for precipitation hardening [12-15]. It should be noted that the above heat treatment

(normally conducted at 250-350 °C) is essentially compatible with the general stress relieving

treatment of SLM fabricated Al alloys, which is an indispensable step before removing the

building parts from the platform to avoid deformation or even cracking [11,16]. On the other

hand, adding Sc into Al alloys can also result in exceptional grain refinement effects. This

arises from the formation of primary Al3Sc precipitates, which act as heterogeneous

nucleation sites for grain crystallisation due to the minimal lattice misfit and resultant lower

interfacial energy between the Al3Sc particles and Al matrix [11,17]. The refined grain size is

very desirable for the SLM process since it can improve intergranular liquid feeding and

accommodate strains generated during the rapid solidification process, which can effectively

avoid the hot tearing cracks that a majority of the existing high strength Al alloys are

suffering from [9]. On the basis of above analysis, there is now great scope for developing

Sc-containing high strength Al alloys for SLM that require only a very simple post heat

treatment.

## Page 6

ACCEPTED MANUSCRIPT

To design a Sc containing high strength Al alloy specifically for the SLM process, the

consideration of a combination of factors including the dynamic metallurgical characteristics

of the SLM process, the coupling of multiple strengthening mechanisms coupling in the alloy

system, and the diffusion kinetics of alloying elements have to be established. However, to

verify the suitability of the designed alloys, trial and error based methods through repeated

ACCEPTED MANUSCRIPT

powder sourcing are unavoidably time consuming and cost ineffective. Thereby, it is very

necessary to develop a convenient experimentally based method to simulate the characteristic

of the SLM process and predict the properties of the developed alloys. In this study, a novel

wedge mould casting and laser remelting methodology is proposed to mimic the non-

equilibrium solidification features of the SLM process. Besides, the processability of the

developed alloy can be assessed and the resultant alloy properties can be predicated. Through

the current alloy development methodology, we have successfully designed a high strength

Al-Mn-Sc alloy and verified it by SLM processing. We envisage that the design concept and

methodology in the present study can also be applied to alloy development in other metallic

systems for additive manufacturing.

## 2. Experimental

Materials that were used for alloy development through wedge mould casting and laser

remelting were firstly prepared by adding Al-2Sc, Al-10Zr, Al-10Mn, Al-50Mg, and/or Al-

50Si master alloys (all wt%) to high purity aluminium (99.9%) in a resistively heated furnace

at 50 °C higher than the corresponding melting point. The designed alloy melting points for

each specific composition were determined by Thermal-Calc coupled with the TCAl 4.0

database. The wedge mould casting and laser remelting experimental details can be found in

[18]. In essence, the designed alloys were firstly melted and poured into a wedge-shaped

copper mould, wherein the bottom part can reach a solidification rate of approximately 1000

K/s. After casting, samples from near the bottom tip of the wedge were cut into 5 mm thick

## Page 7

ACCEPTED MANUSCRIPT

slices, and then placed on the substrate of the SLM machine and scanned with the laser so as

to melt and re-solidify a thin scan track under conditions that are similar to SLM processing.

In this study, a reciprocating scan strategy was applied with an optimised laser power and

scan speed to achieve a reasonable molten pool size for further studies. The prepared alloy

chemical compositions were all measured by inductively coupled plasma atomic emission

ACCEPTED MANUSCRIPT

spectroscopy (ICP-AES) with the corresponding results summarised in Table 1. To study the

ageing response and thermal stability behaviours, the alloys were isothermally aged in a salt

bath at 300 ̊C for different time intervals after laser remelting. The samples were then cut

perpendicular to the laser scan direction to reveal the cross sections for microstructure

observations and microhardness measurements.

The optimised alloy composition was then converted into powder using the vacuum inert

gas atomisation (VIGA) technique. After sieving, near spherically shaped powders in the size

range of 20-53 μm were used for SLM in a commercially available EOSINT M290 SLM

machine with a laser beam diameter of around 100 μm. Cubic and cylindrical samples were

fabricated on an Al substrate with a controlled platform temperature of 35 ̊C, using an EOS

default bi-directional scan strategy with a laser beam rotation of 67° between consecutive

layers. Based on a series of process parameter studies, the parameters of choice were: laser

power of 370 W, scanning speed of 1000 mm/s, hatch distance of 100 μm and layer thickness

of 30 μm. Samples fabricated with these process parameters achieved a densification level

above 99.5 % as confirmed through Image J analysis.

Samples prepared from both wedge mould casting and laser remelting and the SLM process

were analysed through the following procedures. Optical microscope (OM) images were

taken using a Nikon Eclipse Ni light microscope. A JEOL 7001F FEG scanning electron

microscope (SEM), equipped with an advanced Oxford electron backscattered diffraction

(EBSD) detector and Oxford Instruments AZtec X-ray analysis system, were used to analyse

## Page 8

ACCEPTED MANUSCRIPT

the microstructures and chemical compositions, respectively. Bright field (BF) and dark field

(DF) images were taken on a FEI Tecnai G2 T20 transmission electron microscope (TEM) at

an accelerating voltage of 200 kV. Samples for TEM studies were prepared using a Tenupol

twin jet polishing system in a solution containing of 33 vol.% nitric acid and 67 vol.%

methanol at 12.7 V and -30 °C. The Vickers hardness measurements were conducted on a

ACCEPTED MANUSCRIPT

Duramin A300 hardness tester with a 500 g load, and in total 10 measurements were

conducted for each condition. Tensile samples with a gauge length of 16 mm and a diameter

of 4 mm were tested on an Intron 4505 screw driven machine with a constant strain rate of

8×10-4 s-1.

## 3. Alloy development process

### 3.1 Microstructures after casting and laser remelting

To achieve enhanced precipitation hardening through the decomposition of the

supersaturated solid solution of Sc in Al alloys, higher cooling rates must be insured. A

model Al-7Si (wt%) alloy was therefore first used to check the solidification cooling rates

corresponding to the wedge mould casting and laser remelting methodology in this study. Fig.

1a shows the cross-sectional morphology of the laser remelted Al-7Si sample, where

distinctly different microstructures can be observed in the laser remelted areas and the casting

areas. The casting area features typical primary α-Al dendrites with eutectic Si segregated in

between. Detailed secondary dendrite arm spacing analysis revealed that the fastest cooling

rate in the wedge mould casting can reach ~103 K/s [19]. It should be noted that the wedge

mould casting is an essential step for Sc-containing Al alloy casting in this work as the higher

cooling rate can effectively avoid the formation of large primary Al3Sc particles, which may

be difficult to melt during the subsequent laser scanning. After laser remelting, very fine

cellular dendritic structures are obtained, which are similar to those observed in SLM

fabricated Al-Si casting alloys. This demonstrates that a significantly higher solidification

## Page 9

ACCEPTED MANUSCRIPT

rate has been achieved and this methodology can simulate the SLM process to some extent

(Fig. 1b).

After confirming that the cooling rate is sufficiently high, the alloy development process

was then started with an Al-Sc-Zr ternary alloy. Fig.2a shows the cross-sectional

microstructures of the laser remelted Al-Sc-Zr alloy under backscattered electron (BSE)

ACCEPTED MANUSCRIPT

imaging. As shown by the schematic curves outlining the molten pools, the upper part

represents the laser-remelted areas and the bottom part represents the original casting. Good

laser processability can be demonstrated by the absence of the solidification cracks,

distinguishing from the traditional high strength Al alloys after laser processing [20,21].

Besides, fine particles that are resolved as bright white phases due to atomic number

differences under the BSE mode are frequently observed in the casting areas. On the contrary,

such primary particles are dissolved into the Al matrix with the further increased cooling rate

through laser remelting. A higher magnification image in the laser remelted area, marked as

zone A in Fig. 2a, shows that the columnar grains preferred to grow along the direction

perpendicular to the molten pool boundary (Fig. 2b). During the laser remelting, most of the

absorbed heat of the molten pool will be dissipated through the surrounding consolidated

and/or the unmelted materials [22]. By remelting of the adjacent molten pools, the partially

remelted grains can act as pre-nuclei for subsequent grain crystallisation, leading to the

continuous columnar epitaxial growth along the opposite direction of heat dissipation. By

zooming into zone B in Fig. 2a, it is found that the microstructures in the casting part are

mainly comprised of equiaxed grains with polygonal-shaped particles (typically 3-7 μm in

size) distributed across the Al matrix (Fig. 2c). An EDX line scan proved that the bright white

phases are rich in Sc and Zr, which corresponds to the Al3(Sc,Zr) primary particles (Fig. 2d).

It is believed some of the formed Al3(Sc,Zr) primary particles would have promoted the

heterogeneous nucleation of the fine equiaxed grains in the casting [13,17]. Moreover, the

## Page 10

ACCEPTED MANUSCRIPT

relatively high cooling rate in the copper wedge mould casting may have further contributed

to the fineness of the equiaxed grains.

### 3.2 Ageing behaviours of laser remelted alloys

After laser remelting, the Al-7Si and Al-Sc-Zr alloys were then subjected to an ageing

ACCEPTED MANUSCRIPT

treatment at 300 ̊C to compare their strengthening potential and thermal stability behaviours.

Since the main focus of this study is to develop high strength alloys for SLM, Vickers

hardness values were only recorded within the laser remelted areas. As can be seen from Fig.

3, significant hardness increment was achieved for the laser remelted Al-Sc-Zr alloy, with the

hardness increasing from 39.7 HV0.5 in the laser remelted condition to 113.5 HV0.5 after

ageing for 5 h at 300 ̊C. Moreover, no obvious over-ageing was observed after ageing for up

to 168 h, suggesting that the studied AlScZr alloy possesses excellent thermal stability. On

the contrary, the Vickers hardness of the Al-7Si alloy dropped continuously upon ageing,

decreasing from 93.6 HV0.5 in as-laser remelted state to only 45.7 HV0.5 after ageing for 168

h at 300 ̊C. It is worth noting that the Al-7Si alloy exhibited about 20 HV0.5 higher hardness

after laser remelting than after wedge mould casting, which is attributed partly to a much

higher supersaturation of Si in solution in the as-remelted condition [23].

In order to evaluate the thermal stability of the studied alloys, the microstructures of the

laser remelted Al-Sc-Zr and Al-7Si alloys were investigated after ageing treatment at 300 ̊C

(Fig. 4). The BF TEM image in Fig. 4a reveals the formation of a large amount of nano-sized

Al3(Sc,Zr) precipitates upon ageing. As expected, the precipitates size maintained below 10

nm after the prolonged exposure for up to 168 h at 300 ̊C. Apart from the sluggish diffusivity

of Sc within the Al alloy system, previous studies have also found that the Zr can replace Sc

atoms within the precipitates to form a more protective core-shell structure after prolonged

ageing to contribute to the high thermal stability of the Al-Sc-Zr alloy [24,25]. However, this

## Page 11

ACCEPTED MANUSCRIPT

still needs further verification for the current alloy. On the other hand, the same ageing

treatment applied to the Al-7Si alloy promoted the rapid precipitation and coarsening of Si

particles, aided by the high diffusivity of Si in Al (Fig. 4b) [26]. The very significant drop in

hardness by 48 HV0.5 upon ageing at 300°C (Fig. 3) can be explained in terms of the

combined effects of reduced solute in solution, reduced Si clustering, the break-up of the

ACCEPTED MANUSCRIPT

eutectic Si network, excessive particle coarsening and increased stress relieving/annealing

after ageing for 168 h at 300°C [27-29].

The above ageing study demonstrates that the laser processed Al-Sc-Zr alloy possesses

excellent strengthening potential and significantly better thermal stability than the Al-7Si

alloy. Thus, the commonly applied Al-Si based casting alloys (such as Al-7Si-Mg, Al-12-Si,

Al-10Si-Mg) are not ideally suitable for the SLM process as the subsequent stress relieving

treatment will unavoidably deteriorate the resulting mechanical properties. On the other hand,

the high thermal stability of the Al-Sc-Zr alloy at 300 ̊C also provides the possibility to

integrate the aforementioned stress relieving and direct ageing treatments into one simple

heat treatment for SLM fabricated Al parts [16]. Such a one-step post heat treatment is highly

desirable for industrial applications as it can resolve issues associated with normal post heat

treatments of Al alloys. To this end, exploring new compositional space for developing high

strength Sc and Zr containing Al alloys specifically targeting SLM with simple post heat

treatments has been found to hold much promise for the alloy development thrust in this

study.

### 3.3 Further alloying elements design

To keep the post heat treatment process simple and further improve the strength of the

above Al-Sc-Zr ternary alloy, solid solution strengthening is proposed as an additional design

consideration in the development of Al alloys specifically for SLM. This arise from that the

## Page 12

ACCEPTED MANUSCRIPT

common alloying elements in traditional precipitation hardening Al alloys, which are

normally aged below 200 ̊C, are not compatible with the higher ageing temperature regime

used for the Sc and Zr containing Al alloys [30]. Nevertheless, care must be taken for further

alloying element(s) design in order to maintain the maximum strengthening capability from

the large volume fraction of nano-sized Al3(Sc,Zr) precipitates. As such, the alloyed

ACCEPTED MANUSCRIPT

element(s) should not significantly decrease the solubility of Sc or combine with Sc to form

any non-hardening phases, as this will deteriorate the strengthening potential from the

decomposed Al3(Sc,Zr) precipitates. Besides, the alloyed element(s) must be highly soluble

after SLM processing to provide high strengthening potential. Furthermore, with lessons

learned from the above ageing studies, diffusion kinetics as one of the critical factors must be

considered to retain the elements in solid solution after the required stress relieve and/or

ageing treatment.

Table 2 summarises the diffusion parameters for the typical alloying elements in Al

| [26,31,32]. |  |  | The | common |  | alloying |  | elements | in traditional | precipitation |  |  | hardening |  |  | Al alloys, |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| such | as | Cu, | Mg, | Si | and | Zn, | possess | diffusion | coefficients | that | are | typically | 3 | to | 4 | orders | of |
| magnitude |  |  | higher |  | than | Sc. | Furthermore, | previous | studies | have | found | that | Cu | and |  | Si are | prone |
| to combine |  |  | with | Sc | to | form | coarse | W-AlCuSc | and V-AlSiSc |  | phases, | respectively, |  |  |  | thereby |  |
| decreasing |  |  | the | amount |  | of | Sc that | is available | for precipitation |  | hardening |  | [33,34]. |  |  | Among | all |
| the | available |  | alloying |  |  | elements, |  | it is evident | that elements | like | Cr, | V, Ti | and | Mn |  | preserve | a |
| considerably |  |  | lower |  | diffusion |  | rate | compared | with Sc, | which can | potentially |  | avoid |  |  | precipitation |  |
| during |  | the | post | ageing |  | treatment |  | proposed | above. In | this study, | Mn | was | chosen |  | to |  |  |
| demonstrate |  |  | the | proposed |  |  | alloy | development | methodology. | It | has | been | established |  |  | that | the |
| solubility |  |  | of Mn | in | Al | can | be enhanced | significantly |  | by increasing |  | the solidification |  |  |  | rate, |  |
| resulting |  | in | the | markedly |  | improved |  | properties | through | solid | solution | strengthening |  |  |  | without |  |
| noticeably |  |  | decrease |  | the | solid | solubility | of | Sc [11,35]. | For example, |  | up | to 4.5 | wt% |  | of | Mn can |

## Page 13

ACCEPTED MANUSCRIPT

be placed into solid solution at a cooling rate of 103 to 104 K/s in the Al-Mn system, and a

30.3 MPa yield strength improvement can be obtained for each 1wt% of Mn in solution [36].

On the other hand, it should be noted herein that Mg can also contribute to the alloy strength

without sacrificing the thermal stability of the Al-Sc-Zr system according to previous study

[37]. Nevertheless, due to the high potential of Mg evaporation and oxidation during laser

ACCEPTED MANUSCRIPT

processing, as well as the increased corrosion susceptivity of high Mg alloys, the Mg content

should be carefully controlled in alloy development for SLM [38,39].

### 3.4 Al-Mn-Sc alloy evaluation

To verify the suitability of Mn, three batches of alloys with various compositions were cast

and remelted by laser scanning. These were denoted as Alloy-1, Alloy-2 and Alloy-3, with

the corresponding compositions shown in Table 1. It should be noted herein that the

compositions of other alloying elements were slightly changed to explore the maximum

strengthening potential and that no negative interactions were observed between the various

alloying additions. Fig. 5 shows cross-sectional microstructures of Alloy-1 after wedge

mould casting and laser remelting. Again, no solidification cracks were observed in any of

these alloys after laser remelting. As confirmed from the BSE image in Fig. 5a, tremendous

amount of needle-shaped particles are found within the underlying casting areas but absent

within the laser remelted areas, indicating the significantly improved solubility after laser

remelting. The higher magnification image (Fig. 5b) reveals the microstructure is mainly

composed of fine equiaxed grains in the molten pool boundary, compared to columnar grains

within the molten pool centre (Fig. 5b). Fine white phases are found to be distributed along

the columnar and equiaxed grain boundaries, which are believed to have resulted from the

rejection of solutes from matrix during solidification [38].  Fig. 6 shows EDX mapping across

both the laser remelted areas and the casting areas of Alloy-1, wherein a uniform distribution

of the Mn and Mg solutes can be confirmed within the laser remelted areas, in comparison to

## Page 14

ACCEPTED MANUSCRIPT

the Mn rich needle shaped particles (possibly Al6Mn phase based on previous study [40]) in

the casting areas.

The designed alloys were then subjected to an ageing treatment at 300 ̊C, with hardness

values recorded within the laser remelted areas shown in Fig. 7. In general, compared with

the AlScZr ternary alloy, the addition of Mn and Mg significantly improved the hardness

ACCEPTED MANUSCRIPT

values without sacrificing the thermal stability. By further increasing the amount of Mn and

Mg, the as-laser-remelted hardness value of Alloy-3 increased up to 146 HV0.5 compared with

### 39.7 HV0.5 for the AlScZr ternary alloy. This hardness improvement is mainly attributed to

the solid solution strengthening effect from Mn and Mg, as similar levels of Sc and Zr are

contained in both alloys (Table 1). Additionally, the hardness of Alloy-3 increased rapidly to

approximately 186.3 HV0.5 after ageing at 300 ̊C for 5h and maintained a similar level for at

least 168h. In summary, by means of the proposed alloy development methodology, the

developed Al-Mn-Sc alloys demonstrated good laser processability, outstanding

strengthening potential and excellent thermal stability.

## 4. SLM fabrication and verification

### 4.1 Processability of Al-Mn-Sc alloy by SLM

Based on the above alloy development study, an Al-Mn-Sc based alloy composition was

proposed for gas atomisation. The chemical composition of the gas atomised powders was

measured to be Al-4.52Mn-1.32Mg-0.79Sc-0.74Zr-0.07Fe-0.05Si (wt%). After SLM

fabrication, no cracks and/or micro-cracks were detected in the SLM fabricated samples as

confirmed from the OM images captured along the horizontal and vertical orientations (Fig.

8). Regular line-by-line scan tracks are revealed in Fig.8a, and good metallurgical bonding is

evident between the neighbouring scan tracks. The elliptical shaped features are observed

between the individual scan tracks, which is due to the local convection and the resultant

## Page 15

ACCEPTED MANUSCRIPT

uneven liquid spreading within the molten pool [41]. Layer-wise molten pool morphology

features are found in the vertical cross section as an intrinsic characteristic of SLM fabricated

parts (Fig.8b). The irregularity of the molten pool arrangement is caused by the machine

default scan strategy, which causes scan directions to alternate between neighbouring layers.

The contrasting bright and dark coloured regions correlate with different etching responses

ACCEPTED MANUSCRIPT

for different microstructures across the melt pools, which will be discussed in the next section.

### 4.2 Microstructures of SLM fabricated Al-Mn-Sc alloy

Fig. 9 shows the EBSD grain orientation on the cross section of the as-fabricated Al-Mn-Sc

alloy. A columnar-equiaxed bimodal grain structure was captured, wherein the equiaxed

grains are mainly located at the molten pool boundaries while the columnar grains are within

the molten pool centres. Similar microstructures have been observed in the Sc and/or Zr

modified Al-Mg alloys after SLM fabrication [42,43]. TEM study was conducted in both

regions to further analyses the grain structures of the SLM fabricated Al-Mn-Sc alloy (Fig.

10). Short rod-type particles (indicated by the blue arrows) are found to be aligned along the

growth direction of the columnar grains at both grain boundaries and within the grain

interiors (Fig. 10a). By tilting the columnar grains into the <011> zone axis, it is found that

these particles are mainly segregated along the dislocation walls (or the so-called sub-grain

structures). A TEM EDS study confirmed that these particles are mainly rich in Al and Mn.

On the other hand, by carefully analysing the SAD diffraction pattern taken along the <001>

axis of the Al matrix, it can be confirmed that the Al-Mn phase reflections match those of the

Al6Mn crystal structure according to JCPDS (PDF #44-1195) (Fig. 10c). This is not

surprising since it is expected both Al6Mn and Al3(Sc,Zr) can be at equilibrium with α-Al

[11,44]. Previous studies have found that Al6Mn particles are preferentially located along

grain boundaries and/or dislocations where the nucleation energy can be greatly reduced [45].

In this study, we suggest that these particles are formed due to solute rejection from the liquid

## Page 16

ACCEPTED MANUSCRIPT

front and subsequently nucleated at the grain and sub-grain boundaries (or dislocation walls).

As highlighted by the inset picture in Fig. 10b, the cuboidal shaped primary Al3(Sc,Zr)

particles are observed within almost each of the equiaxed grains. It should be noted those

particles can hardly be seen from the columnar grain regions. We suggest the reduced cooling

rate due to remnant heat from previously solidified layers and the lower temperature

ACCEPTED MANUSCRIPT

distribution stimulated the primary Al3(Sc,Zr) particles formation at the molten pool

boundary areas [42,43]. Those particles that form and grow at the molten pool boundaries can

then act as nucleation sites to promote the fine equiaxed grain crystallisation. As the

temperature increases along a steep thermal gradient from the molten pool boundary to the

centre of the melt pool, more Sc and Zr atoms are swept into solution and some epitaxial

growth of columnar grains occurs along the direction opposite to the heat dissipation. The

layer-by-layer building nature of the SLM process thus favours the alternative growth of the

bimodal grain structures. Although the formed Al6Mn and Al3(Sc,Zr) particles will deplete

some useful elements in solution, a series of EDS point analysis confirmed that the majority

of the alloyed elements are still maintained within the matrix in both types of grains.

To achieve further precipitation hardening, the SLM fabricated samples were then directly

aged at 300 ̊C for 5 h to reach peak hardness and at the same time, relieve the residual stress

generated during the SLM process. Fig. 11a shows a BF TEM picture of an equiaxed grain

after the above ageing treatment. The inset picture shows the SAD pattern taken along the

<112> zone axis, where the superlattice reflections of the precipitates are clearly observed as

marked by blue circles. By using the reflection at the 1/2{220} position, the corresponding

DF image revealed the existence of large amounts of nano-sized Al3Sc precipitates, which are

found to be uniformly distributed throughout the Al matrix (Fig. 11b). The high resolution

TEM (HRTEM) image taken along the [001] zone axis is shown in Fig. 11c. The observed

Al3Sc precipitates exhibited highly coherency with the matrix and careful measurement

## Page 17

ACCEPTED MANUSCRIPT

revealed an average precipitate size of about 2-5 nm. The fast Fourier transformation (FFT)

pattern in Fig. 11d further confirmed the expected L12 supperlattice reflection from Al3Sc

precipitates within the selected area in Fig. 11c.

### 4.3 Mechanical properties of SLM fabricated Al-Mn-Sc alloy

ACCEPTED MANUSCRIPT

Fig. 12 displays the mechanical properties of the SLM fabricated Al-Mn-Sc alloy in both

as-fabricated and heat treated conditions. As shown in Fig. 12, three tensile tests were

conducted for each sample condition and repeatable results were obtained. The tensile test

results of the horizontally built samples show that the SLM fabricated Al-Mn-Sc alloy

achieved a yield strength of 431.0 ± 12.7 MPa in the as fabricated condition, and reached

570.9 ± 4.3 MPa after ageing at 300 ̊C for 5 h. It can be concluded that the developed Al-Mn-

Sc alloy showed about 100 MPa to 250 MPa higher yield strengths than the existing Al alloys

that can be successfully processed by SLM [6,8,13,37,46]. Moreover, the SLM fabricated Al-

Mn-Sc alloy also demonstrated high elongation in both as fabricated (21.5 ± 2.0 %) and heat

treated (18.1 ± 3.1 %) conditions, which concurs with the obvious necking phenomenon

observed on the fractured tensile samples (Fig. 12).

The developed alloy demonstrated discontinuous yielding and a low degree of work

hardening during tensile tests in the as fabricated and direct aged conditions. Further

investigations revealed that the formation of Lüders bands caused the flow stress drop during

the straining process. The low work hardening behaviour, on the other hand, arises from the

nature of the ultrafine grains (the equiaxed grains in this study). In essence, dislocations

generated within the ultrafine grains during the straining process cannot be effectively stored

due to the significantly increased chance of interactions and annihilations between (1) the

dislocations themselves and (2) between dislocations and grain boundaries in the ultrafine

grained microstructures [47]. After the direct ageing treatment, the disappearance of

## Page 18

ACCEPTED MANUSCRIPT

fluctuations during the straining process may be due to the more homogeneous distribution of

precipitates along the dislocation slip planes. In summary, this study demonstrated that the

subversively enhanced solubility of solutes (mainly Mn in this case), the precipitation of a

large volume fraction of nano-sized Al3Sc precipitates as well as the extremely fine grain

structures contributed to the finally achieved outstanding properties.

ACCEPTED MANUSCRIPT

## 5. Conclusions

In the present study, a useful wedge mould casting and laser remelting alloy development

methodology has been proposed specifically for alloy development for selective laser melting

(SLM). This methodology was then used to develop a novel Al-Mn-Sc alloy, which was

evaluated and verified by SLM. The following conclusions are drawn from the findings:

- After wedge mould casting and laser remelting, the ternary Al-Sc-Zr alloy exhibited an

obvious age hardening response and outstanding thermal stability compared with the widely

applied Al-Si-based casting alloys, making it a promising base alloy for high strength Al

alloy development for the SLM process.

- Based on an understanding of Al alloy strengthening mechanisms, alloying element

diffusion kinetics, and the rapid solidification nature of the SLM process, Mn was chosen as a

major alloying element to further improve the properties of the Al-Sc-Zr alloy through solid

solution strengthening. The laser-remelted alloys containing Mn exhibited a significant

hardness improvement compared with the Al-Sc-Zr base alloy, reaching a hardness value of

186.3 HV0.5 after direct ageing treatment at 300 ̊C for 5h, and maintained excellent thermal

stability after exposure for at least 168 h.

- The developed alloy was subjected to gas atomisation and verification by SLM

fabrication. The SLM-fabricated Al-Mn-Sc alloy demonstrated good laser processability with

an absence of solidification cracks and obvious metallurgical defects. Due to the formation of

## Page 19

ACCEPTED MANUSCRIPT

primary Al3(Sc,Zr) particles at the molten pool boundaries, the SLM fabricated Al-Mn-Sc

alloy possessed a fine columnar-equiaxed bimodal grain structure. A TEM study confirmed

the precipitation of a large volume fraction of nanosized Al3Sc precipitates after a simple and

industrially desirable direct post-ageing treatment of 5 h at 300 ̊C. The direct aged Al-Mn-Sc

alloy achieved very high yield strength of 570 MPa together with an elongation to fracture of

ACCEPTED MANUSCRIPT

18 %.

Acknowledgement

The authors acknowledge use of the facilities at the Monash Centre for Additive

Manufacturing (MCAM) and the Monash Centre for Electron Microscopy (MCEM).

Competing interests

The authors declare no competing interests.

References

[1] T. DebRoy, H. Wei, J.S. Zuback, T. Mukherjee, J.W. Elmer, J.O. Milewski, A.M. Beese,

A. Wilson-Heid, A. De, W. Zhang, Additive manufacturing of metallic components-Process,

structure and properties, Prog. Mater. Sci. 92 (2018) 112-224.

[2] D. Herzog, V. Seyda, E. Wycisk, C. Emmelmann, Additive manufacturing of metals, Acta

Mater. 117 (2016) 371-392.

[3] Z. Xiao, Y. Yang, R. Xiao, Y. Bai, C. Song, D. Wang, Evaluation of topology-optimized

lattice structures manufactured via selective laser melting, Mater. Des. 143 (2018) 27-37.

[4] S.S. Babu , L. Love , R. Dehoff , W. Peter , T.R. Watkins , S. Pannala, Additive

manufacturing of materials: Opportunities and challenges, MRS Bull. 40 (2015) 1154-1161.

[5] S. Das, D.L. Bourell, S.S. Babu, Metallic materials for 3D printing, MRS Bull. 41 (2016)

729-740.

## Page 20

ACCEPTED MANUSCRIPT

[6] N.T. Aboulkhair, N.M. Everitt, I. Maskery, I. Ashcroft, C. Tuck, Selective laser melting

of aluminium alloys, MRS Bull. 42 (2017) 311-319.

[7] Y. Yang, Y. Chen, J. Zhang, X. Gu, P. Qin, N. Dai, X. Li, J.P. Kruth, L.C. Zhang,

Improved corrosion behaviour of ultrafine-grained eutectic Al-12Si alloy produced by

selective laser melting, Mater. Des. 146 (2018) 239-248

ACCEPTED MANUSCRIPT

[8] Y. Ding, J.A. Muñiz-Lerma, M. Trask, S. Chou, A. Walker, M. Brochu, Microstructure

and mechanical property considerations in additive manufacturing of aluminum alloys. MRS

Bull. 41(2016) 745-751.

[9] J.H. Martin, B.D. Yahata, J.M. Hundley, J.A. Mayer, T.A. Schaedler, T.M. Pollock, 3D

printing of high-strength aluminium alloys, Nature 549 (2017) 365-369.

[10] H. Zhang, H. Zhu, X. Nie, J. Yin, Z. Hu, X. Zeng, Effect of zirconium addition on crack,

microstructure and mechanical behavior of selective laser melted Al-Cu-Mg alloy, Scripta

Mater. 134 (2017) 6-10.

[11] J. Røyset, N. Ryum, Scandium in aluminium alloys, Int. Mater. Rev. 50 (2015) 19-44.

[12] T. Herding, O. Kebler, H.W. Zoch, Spray formed and rolled aluminium-magnesium-

scandium alloys with high scandium content, Materialwiss. Werkstofftech. 38 (2007) 855-

861.

[13] A.B. Spierings, K. Dawson, P.J. Uggowitzer, K. Wegener, Influence of SLM scan-speed

on microstructure, precipitation of Al3Sc particles and mechanical properties in Sc- and Zr-

modified Al-Mg alloys, Mater. Des. 140 (2018) 134-143.

[14] A.B. Spierings, K. Dawson, P. Dumitraschkewitz, S. Pogatscher, K. Wegener,

Microstructure characterization of SLM-processed Al-Mg-Sc-Zr alloy in the heat treated and

HIPed condition, Addit. Manuf. 20 (2018) 173-181.

## Page 21

ACCEPTED MANUSCRIPT

[15] E.A. Jägle, Z. Sheng, L. Wu, L. Lu, J. Risse, A. Weisheit, D. Raabe, Precipitation

reactions in age-hardenable alloys during laser additive manufacturing, J. Miner. Met. Mater.

Soc. 68 (2016) 1-7.

[16] EOS GmbH—Electro Optical Systems Material Data Sheet: EOS Aluminium AlSi10Mg.

[17] B. Forbord, W. Lefebvre, F. Danoix , H. Hallem , K. Marthinsen, Three dimensional

ACCEPTED MANUSCRIPT

atom probe investigation on the formation of Al3(Sc,Zr)-dispersoids in aluminium alloys,

Scripta Mater. 51 (2004) 333-337.

[18] Q. Jia, P. Rometsch, S. Cao, K. Zhang, A. Huang, X. Wu, Characterisation of AlScZr

and AlErZr alloys processed by rapid laser melting, Scripta Mater. 151 (2018) 42-46.

[19] R.N. Grugel, Secondary and tertiary dendrite arm spacing relationships in directionally

solidified Al-Si alloys. J. Mater. Sci. 28 (1993) 677-683.

[20] T. Qi, H. Zhu, H. Zhang, J. Yin, L. Ke, X. Zeng, Selective laser melting of Al7050

powder: Melting mode transition and comparison of the characteristics between the keyhole

and conduction mode, Mater. Des. 135 (2017) 257-266.

[21] H. Zhang, H. Zhu, T. Qi, Z. Hu, X. Zeng, Selective laser melting of high strength Al-Cu-

Mg alloys: Processing, microstructure and mechanical properties, Mater. Sci. Eng. A 656

(2016) 47-54.

[22] A. Hussein, L. Hao, C. Yan, R. Everson, Finite element simulation of the temperature

and stress fields in single layers built without-support in selective laser melting, Mater. Des.

52 (2013) 638-647.

[23] J.H. Rao, Y. Zhang, X. Fang, Y. Chen, X. Wu, C.H.J. Davies, The origins for tensile

properties of selective laser melted aluminium alloy A357, Addit. Manuf. 17 (2017) 113-122.

[24] A. Tolley, V. Radmilovic, U. Dahmen, Segregation in Al3(Sc,Zr) precipitates in Al–Sc–

Zr alloys, Scripta Mater. 52 (2005) 621-625.

## Page 22

ACCEPTED MANUSCRIPT

[25] C. Booth-Morrison, D.C. Dunand, D.N. Seidman, Coarsening resistance at 400 ̊C of

precipitation-strengthened Al–Zr–Sc–Er alloys. Acta Materialia, 59 (2011) 7029-7042.

[26] Y. Du, Y. Chang, B. Huang, W. Gong, Z. Jin, H. Xu, Z. Yuan, Y. Liu, Y. He, F.Y. Xie,

Diffusion coefficients of some solutes in fcc and liquid Al: critical evaluation and correlation,

Mater. Sci. Eng. A 363 (2003) 140-151.

ACCEPTED MANUSCRIPT

[27] K.V. Yang, P. Rometsch, C.H.J. Davies, A. Huang, X. Wu, Effect of heat treatment on

the microstructure and anisotropy in mechanical properties of A357 alloy produced by

selective laser melting, Mater. Des. 154 (2018) 275-290.

[28] P. Ma, K. Prashanth, S. Scudino, Y. Jia, H. Wang, C. Zou, Z. Wei, J. Eckert, Influence

of annealing on mechanical properties of Al-20Si processed by selective laser melting,

Metals 4 (2014) 28-36.

[29] J. Fiocchi, A. Tuissi, P. Bassani, C.A. Biffi, Low temperature annealing dedicated to

AlSi10Mg selective laser melting, J Alloys Compd. 695 (2017) 3402-3409.

[30] R.N. Lumley, Fundamentals of Aluminium Metallurgy, Woodhead Publishing, 2011.

[31] H. Wu, S. Wen, X. Wu, K. Gao, H. Huang, W. Wang, Z. Nie, A study of precipitation

strengthening and recrystallization behaviour in dilute Al-Er-Hf-Zr alloys, Mater. Sci. Eng. A

639 (2015) 307-313.

[32] S.I. Fujikaw, Impurity diffusion of scandium in aluminium, Defect Diff. Forum 143-147

(1997) 115-120.

[33] Z. Lu, L. Zhang, Thermodynamic description of the quaternary Al-Si-Mg-Sc system and

its application to the design of novel Sc-additional A356 alloys, Mater. Des. 116 (2017) 427-

437.

[34] P. Riani, L. Arrighi, R. Marazza, D. Mazzone, G. Zanicchi,  R. Ferro, Ternary Rare-

Earth Aluminium Systems With Copper: A Review and a Contribution to Their Assessment,

J. Phase Equil. Diff. 25 (2004) 22-52.

## Page 23

ACCEPTED MANUSCRIPT

[35] J.R. Davis, Alloying: Understanding the Basics, ASM International, 2001.

[36] J.R. Davis, Aluminium and aluminium alloys, ASM International, 1994.

[37] A.B. Spierings, K. Dawson, K. Kern, F. Palm, K. Wegener, SLM-processed Sc- and Zr-

modified Al-Mg alloy: Mechanical properties and microstructural effects of heat treatment,

Mater. Sci. Eng. A 701 (2017) 264-273.

ACCEPTED MANUSCRIPT

[38] Y.J. Shi, K. Yang, S.K. Kairy, F. Palm, X. Wu, P. A. Rometsch, Effect of platform

temperature on the porosity, microstructure and mechanical properties of an Al−Mg−Sc−Zr

alloy fabricated by selective laser melting. Mater. Sci. Eng. A 732 (2018) 41-52.

[39] J.A. Lyndon, R. K. Gupta, M.A. Gibson, N. Birbilis, Electrochemical behavior of the β-

phase intermetallic (Mg2Al3) as a function of pH as relevant to corrosion of aluminium-

magnesium alloys. Corros. Sci. 70 (2013) 290-293.

[40] L. Li, Z. Zhao, Y. Zuo, Q. Zhu, J. Cui, Effect of a high magnetic field on the

morphological and crystallographic features of primary Al6Mn phase formed during

solidification process. J. Mater. Res. 28 (2013) 1567-1573.

[41] D. Gu, Y.C. Hagedorn, W. Meiners, G. Meng, R.J.S. Batista, K. Wissenbach, R.

Poprawe, Densification behavior, microstructure evolution, and wear performance of

selective laser melting processed commercially pure titanium, Acta Mater. 60 (2012) 3849-

3860.

[42] A.B. Spierings, K. Dawson, T. Heeling, P.J. Uggowitzer, R. Schäublin, F. Palm, K.

Wegener, Microstructural features of Sc- and Zr-modified Al-Mg alloys processed by

selective laser melting, Mater. Des. 115 (2017) 52-63.

[43] J.R. Croteau, S. Griffiths, M.D. Rossell, C. Leinenbach, C. Kenel, V. Jansen, D.N.

Seidman, D.C. Dunand, N.Q. Vo, Microstructure and mechanical properties of Al-Mg-Zr

alloys processed by selective laser melting, Acta Mater. 153 (2018) 35-44.

## Page 24

ACCEPTED MANUSCRIPT

[44] J.L. Murray, A.J. McAlister, R.J. Schaefer, L.A. Bendersky, F.S. Biancaniello, D.L.

Moffat, Stable and metastable phase equilibria in the Al-Mn system, Metall. Trans. A 18

(1987) 385-392.

[45] D. Shechtman, R.J. Schaefer, F.S. Biancaniello, Precipitation in rapidly solidified Al-Mn

alloys, Metall. Trans. A 15 (1984) 1987-1997.

ACCEPTED MANUSCRIPT

[46] Y. Kok, X.P. Tan, P. Wang, M.L.S. Nai , N.H. Loh, E. Liu, S.B. Tor, Anisotropy and

heterogeneity of microstructure and mechanical properties in metal additive manufacturing:

A critical review. Mater. Design 139 (2018) 565-586.

[47] C.Y. Yu, P.W. Kao, C.P. Chang, Transition of tensile deformation behaviors in ultrafine-

grained aluminium, Acta Mater. 53 (2005) 4019-4028.

## Page 25

ACCEPTED MANUSCRIPT

Table 1 ICP-AES verified chemical compositions of the studied alloys (wt%).

| Alloy | Mn | Mg | Sc | Zr | Fe | Si | Al |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Al-7Si | - | - | - | - | 0.15 | 7.32 | Bal. |
| Al-Sc-Zr | - | - | 0.85 | 0.18 | 0.05 | 0.06 | Bal. |
| Alloy-1 | 2.94 | 1.06 | 0.83 | 0.16 | 0.08 | 0.05 | Bal. |
| Alloy-2 | 4.11 | 1.22 | 0.54 | 0.42 | 0.09 | 0.06 | Bal. |
| Alloy-3 | 4.35 | 1.42 | 0.79 | 0.14 | 0.07 | 0.05 | Bal. |

Table 2 Summary of diffusion parameters for various elements in Al at 300 °C.

Elements Diffusion coefficient

Activation energy

|  |  | at 300 | ̊C | (m2s-1) | (kJ/mole) |  |
| --- | --- | --- | --- | --- | --- | --- |
| Si |  | 2.62 | × | 10-16 | 117.6 | [26] |
| Mg |  | 1.54 | × | 10-16 | 120.5 | [26] |
| Zn |  | 3.10× |  | 10-16 | 116.1 | [26] |
| Er |  | 4 | × 10-19 |  | 77.2 | [29] |
| Zr | ACCEPTED | 1.74 | × | 10-23 | 242 | [29] |
| Ni |  | 2.66 | × | 10-17 | 144.6 | [30] |
| Sc |  | 9.10 | × | 10-20 | 173 | [30] |
| Cr |  | 1.96 | × | 10-25 | 282 | [30] |
| V |  | 4.71 | × | 10-28 | 302 | [30] |
| Co |  | 9.34 | × | 10-18 | 168 | [30] |
| Cu |  | 2.61 | × | 10-17 | 133.9 | [30] |
| Mn |  | 5.20 | × | 10-22 | 211.5 | [30] |
| Ti |  | 2.74 | × | 10-25 | 259 | [30] |

## Page 26

ACCEPTED MANUSCRIPT

Author Contributions

Q. Jia and P. Rometsch designed the methodology and the alloy. Q. Jia drafted the

manuscript and conducted the majority of experiments. S. Cao helped with the TEM

ACCEPTED MANUSCRIPT

experiments. K. Zhang helped with the EBSD experiments. P. Rometsch and X. Wu

supervised the project.

## Page 27

ACCEPTED MANUSCRIPT

Highlights

- An experimental-based high strength aluminium alloy development methodology has

been proposed.

- High strength Al-Mn-Sc based alloys have been successfully developed specifically for

SLM.

ACCEPTED MANUSCRIPT

- The SLM fabricated Al-Mn-Sc possessed a high yield strength of 570 MPa after a simple

and industrially desirable direct post-ageing treatment (300 °C for 5h).

## Page 28

Figure 1

## Page 29

Figure 2

## Page 30

Figure 3

## Page 31

Figure 4

## Page 32

Figure 5

## Page 33

Figure 6

## Page 34

Figure 7

## Page 35

Figure 8

## Page 36

Figure 9

## Page 37

Figure 10

## Page 38

Figure 11

## Page 39

Figure 12