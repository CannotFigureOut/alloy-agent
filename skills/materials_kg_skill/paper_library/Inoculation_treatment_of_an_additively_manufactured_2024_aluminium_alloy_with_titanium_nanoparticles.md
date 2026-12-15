## Page 1

Acta Materialia 196 (2020) 1–16

Contents lists available at ScienceDirect

Acta Materialia

journal homepage: www.elsevier.com/locate/actamat

Full length article

Inoculation treatment of an additively manufactured 2024 aluminium alloy with titanium nanoparticles

Qiyang Tan a , Jingqi Zhang a , Qiang Sun a , Zhiqi Fan a , Gan Li a , b , Yu Yin a , Yingang Liu a , Ming-Xing Zhang a , ∗

a School of Mechanical and Mining Engineering, The University of Queensland, St. Lucia, Queensland 4072, Australia b Department of Mechanical and Energy Engineering, Southern University of Science and Technology, Shenzhen 518055, China

a r t i c l e i n f o

a b s t r a c t

Article history: Received 10 April 2020 Revised 12 June 2020 Accepted 14 June 2020 Available online 19 June 2020

Considerable studies on metal selective laser melting (SLM) have proved the necessity to reﬁne mi- crostructure parts fabricated by SLM in order to eliminate property anisotropy, hot-tearing and to in- crease the SLM-processability. In the present work, Ti nanoparticles, at the ﬁrst time, were discovered to be an extremely effective inoculant for an SLMed 2024 aluminium alloy. 0.7 wt% addition of Ti nanoparti- cles was capable of substantially eliminating the hot-tearing cracks and columnar structure, and reﬁning the grains in the SLMed 2024 alloy in a broad processing window. The substantial grain reﬁnement in the Ti-inoculated 2024 alloy was attributed to the in-situ formation of Al 3 Ti nanoparticles with a L1 2 or- dered structure, which formed a coherent interface with Al matrix and therefore signiﬁcantly promoted the heterogeneous nucleation of the α-Al during solidiﬁcation of melt pools in the SLM process. After a conventional T6 heat treatment, this SLMed alloy exhibited a superior balance of strength and duc- tility (tensile strength was up to 432 ± 20 MPa and elongation of 10 ± 0.8%), which was comparable to its wrought counterpart. This work can be considered as a breakthrough in research of fabricating high-strength aluminium alloys using SLM.

Keywords: Selective laser melting 2024 aluminium alloys Grain reﬁnement EBSD TEM

© 2020 Acta Materialia Inc. Published by Elsevier Ltd. All rights reserved.

## 1. Introduction

near eutectic Al-Si based alloys (e.g. Al-7Si, AlSi10Mg and Al-12Si) due to their short freezing range [ 1 , 6 , 7 ]. The SLMed Al-Si alloys ex- hibit an ultimate tensile strength (UTS) of ~400 MPa, higher than the cast Al-Si alloys, but a low ductility of ~5% with a severe prop- erty anisotropy [ 1 , 2 , 6 ]. Another category of “printable” Al alloy is the Sc-modiﬁed Al alloys, such as the Scalmalloy® (Al-Mg-Sc based alloys) [ 8 , 9 ] and the most recent Al-Mn-Sc alloy [ 10 , 11 ], which was designed speciﬁcally for SLM processing. Particularly the latter showed yield strength of 560 MPa with 18% elongation. However, the wider applications of this type of Al alloys may be restricted owing to the high price of scandium. Moreover, most of the Sc- containing alloys have not been commercialized and their pow- ders are not commercially available. In comparison, typical com- mercialized Al alloys used in automobile and aerospace industries are those low-cost “age-hardenable” wrought Al alloys, such as 2xxx and 7xxx series alloys, which possess tensile strength up to 500 MPa with ductility over 10% after proper heat-treatment [7] . But, these alloys are characterized with poor SLM-processability due to their high hot-tearing susceptibility [ 12 –15 ]. Hence, devel- opment of techniques to enhance the SLM-processability of this type of alloys has technological, scientiﬁc and economic signiﬁ- cance.

As a typical additive manufacturing (AM), or 3D-printing, tech- nology, selective laser melting (SLM) has been regarded as a pow- erful tool to rapidly fabricate geometrically complex components for various sectors, such as aerospace, automotive, biomedical and defence industries [ 1 , 2 ]. However, not all materials, alloys in par- ticular, can be additively processed. Currently only limited number of alloys (~20) are described as “easily printed and quality deposit” during SLM. Whereas most alloys, particularly those high-strength, unweldable alloys, are commonly conceived with low SLM process- ability because of their high hot-tearing suspensibility during SLM [ 1 , 3 ]. Moreover, even most of the currently “printable” alloys are also associated with issues of severe property anisotropy and low ductility after SLM [ 1 , 4 , 5 ].

As the most common lightweight alloy, Al alloy has attracted increasing interests from researchers and engineers in the ﬁeld of AM. But, most Al alloys are associated with low SLM processabil- ity. Majority of the currently “printable” Al alloys are still those

∗Corresponding author.

E-mail addresses: q.tan@uq.edu.au (Q. Tan), mingxing.zhang@uq.edu.au (M.-X. Zhang).

https://doi.org/10.1016/j.actamat.2020.06.026 1359-6454/© 2020 Acta Materialia Inc. Published by Elsevier Ltd. All rights reserved.

## Page 2

2 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

The high hot-tearing susceptibility of the high strength Al al- loys is closely related to the formation of large, textured columnar grains that are commonly observed in most SLMed alloys [ 3 , 6 , 16 ]. During solidiﬁcation of melt pools in SLM, these columnar grains tend to grow epitaxially along the thermal gradient directions, pro- viding long intergranular liquid channels as weak regions, which coupled with thermal stress and solidiﬁcation shrinkage, leading to intergranular hot-tearing [ 6 , 17 ]. The formation of such columnar structures is also associated with undesirable anisotropy of me- chanical properties [1] . In comparison, the microstructure with ho- mogeneous, ﬁne equiaxed grains is conceived to not only provide isotropic and improved mechanical properties but also to more readily accommodate strain, reducing the hot-tearing [ 18 , 19 ]. In re- cent AM researches, the conventional “inoculation” approach has been adopted into metal AM with focuses on Ti alloys and Al alloys to produce equiaxed microstructures, eliminating the hot-tearing [20–26] . The principle is to either introduce nucleants (externally added or in-situ formed) to promote heterogeneous nucleation or add solutes with high growth restriction factor ( Q -value) to rapidly generate suﬃcient constitutional supercooling for nucleation at the front of the solid-liquid interface [27] . For AM of Ti alloys, La 2 O 3 was used to convert columnar grains into equiaxed grains in a Ti3Al6Cr4Mo4Zr alloy produced through a wire arc additive manu- facture process [5] . Other successful examples include the addition of Si, B, La, Fe and Cu to reﬁne the AMed Ti or Ti6Al4V alloy [28– 30] . Particularly, in a recent study by Zhang et al. [28] , the addition of 8 wt% Cu into pure Ti was proved to produce ultraﬁne grains and optimal strength in the sample fabricated by direct metal de- position process. However, further study is required to verify the grain reﬁning eﬃciency of Cu in the SLMed Ti alloys. For Al al- loys, nano-TiB 2 [ 20 , 31 ] and nano-LaB 6 [26] were demonstrated to be effective to convert columnar grains into ﬁne equiaxed grains in SLMed Al-Si alloys, thereby improving their mechanical prop- erties. Zr and its compound were also used to improve the SLM- processability of some high-strength 2xxx and 7xxx series alloys [ 21 , 22 ]. Unfortunately, although high density and crack-free sam- ples were produced, the resulted mechanical properties, ductility in particular, were still relatively low. Martin et al. [21] assem- bled the 7075 alloy powder with ZrH 2 nanoparticles using an elec- trostatically coating method. During SLM, ZrH 2 chemically reacted with Al, resulting in formation of Al 3 Zr that acted as heteroge- nous nucleation substrates for α-Al. Crack-free 7075 alloy samples containing ﬁne equiaxed grains were successfully produced using SLM. Although a UTS of ~400 MPa was achieved in this alloy in T6 condition, its ductility was still below 6%. Zhang and co-workers [22] added 2 wt% Zr microparticles into an Al4Cu2MgMn alloy powder (composition close to the 2024) and produced crack-free, ﬁne-grained SLM samples at a broad processing window. The Zr- modiﬁed Al4Cu2MnMn alloy exhibited high UTS of ~450 MPa, but signiﬁcant embrittlement was found with an elongation of only 2.7%. The inferior ductility could be attributed to excessive Al 3 Zr inclusions introduced by the inoculation process. Previous studies [32–34] veriﬁed that excessive Zr in Al alloys led to formation of excessive Al 3 Zr intermetallics that acted as brittle inclusions to ad- versely affect the mechanical properties. Hence, in the later study by Nie et al. [24] , reducing the Zr content from 2 wt% to 0.6 wt% improved the ductility of an SLMed Zr-modiﬁed Al4Cu2MgMn al- loy up to ~11%. But, this concentration (0.6 wt%) was insuﬃcient to substantially reﬁne the α-Al grains, which may not be able to adequately reduce the hot-tearing susceptibility during SLM [24] . Therefore, it is necessary to ﬁnd more effective inoculates to in- crease the SLM-processability of high-strength Al alloys at small inoculation concentrations, so as to avoid excessive brittle inclu- sions.

loy, is the widely used commercial method to reﬁne the Al grains and suppress the columnar structure during solidiﬁcation. Incor- poration with Ti not only leads to the formation of Al 3 Ti (or Al 3 Ti- coated TiB 2 when using Al-5Ti-B), which is one of the most effec- tive nucleants for α-Al [27] , but also introduce Ti solute into the melt. Previous studies [ 35 , 36 ] veriﬁed the extremely high eﬃciency of Al 3 Ti in reﬁning Al grains due to the good atomic matching across the Al 3 Ti/Al interface. Ti solute is also associated with the highest growth restriction factor, Q -value, in Al, effectively lead- ing to grain reﬁnement [ 27 , 37 ]. The solubility of Ti in liquid Al is

### 0.15 wt%, equivalent to a high Q -value of 37. This is even much

higher than the Q -values of some commercial Al alloy systems such as the 2024 alloy ( Q 2024 = ~15) [27] . Despite the high ef- ﬁciency of Ti in reﬁning cast Al alloys, Ti inoculation has rarely been applied to AM of Al alloys. Recently, Patel et al. [38] inocu- lated Al-Cu alloys with 3 wt% Al-3Ti-B master alloy (equivalent to

### 0.1 wt% Ti) and reported signiﬁcant reﬁnement of Al grains during

laser surface remelting. Although it was considered that heteroge- neous nucleation on less potent smaller nucleant particles played an important role in the grain reﬁnement, no actual nucleant was identiﬁed in this work. Furthermore, laser surface remelting is sim- ilar to the laser additive manufacturing, but they are not the same. Hence, it is necessary to clarify whether Ti inoculation can sub- stantially reﬁne the high-strength Al alloys, and therefore to elimi- nate the hot-cracking during SLM. As ﬁrstly reported by Martin and co-workers [21] , followed by other studies [ 26 , 31 ], it is more ap- propriate to use nanoparticles as the inoculants to ensure compo- sitional and microstructural homogeneity in the small melt pools associated with the SLM. The diﬃculty of homogeneous mixing of the Ti nanoparticles with Al alloy powder is presumably the ma- jor constraint to this knowledge gap. The present work uses our previously developed vibrative agitation method [26] to homoge- neously mix a 2024 alloy powder with Ti nanoparticles. The role of Ti-nanoparticles in the SLMed 2024 alloy Al alloy was investi- gated in terms of the SLM-processability, the microstructure and mechanical properties. This may signify a new approach to addi- tively manufacturing of alloys with low SLM processability.

## 2. Inoculation strategy and crystallographic prediction

In conventional casting, grain reﬁnement is commonly achieved through introducing effective nucleants in metal melt to promote heterogeneous nucleation [27] . The eﬃciency of the nucleant is a function of a number of factors, including interfacial energies be- tween the nucleant and the matrix metal, their chemical composi- tions, the wetting behaviour of the melt on the nucleant, etc. Due to the diﬃculty to measure the chemical and physical properties, the atomic matching between the nucleant and the matrix metal, which governs the interfacial energy between the two solids, is used to designate the grain reﬁning eﬃciency of the nucleant. A small atomic mismatch, also known as lattice disregistry, δ, is as- sociated with a lower interfacial energy between the nucleant and the matrix metal, and therefore with a higher grain reﬁning ef- ﬁciency [ 39 , 40 ]. In addition, low atomic mismatch between two crystals generally corresponds to a coherent or semi-coherent in- terface, which deﬁnes a particular and reproducible orientation re- lationship (OR) between these two crystals [ 36 , 40 ]. Hence, an ef- fective nucleant is generally related to the solid formed on it by one or more speciﬁc crystallographic ORs.

As mentioned above, previous studies on Al castings have proved that Al 3 Ti is an effective nucleant for α-Al even though it is thermally unstable at high temperature [ 35 , 37 , 41 ]. The grain re- ﬁnement duplex model considers that formation of an Al 3 Ti shell on the TiB 2 particles dramatically facilitates the heterogeneous nu- cleation and enhances the grain reﬁning eﬃciency [ 35 , 42 ]. Al 3 Ti is commonly accepted as a tetragonal D0 22 structure with lattice pa-

In conventional casting of Al alloys, a small inoculation with Ti (below 0.01 wt%), commonly in the form of Al-5Ti-B master al-

## Page 3

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 3

Fig. 1. Crystallographic data of the D022-Al 3 Ti, the L1 2 -Al 3 TiAl and the Al. (a-c) Schematic illustration of unit cells of (a) D0 22 -Al 3 Ti, (b) L1 2 -Al 3 Ti, and (c) Al, with the shadow planes in (a) and (c) representing the ORs(3, 4), and the greyish shadow plans in (b) and (c) representing OR(5). (d) The interatomic spacing misﬁt, f r , along the valid CP row pairs and the interplanar spacing mismatch, f d , between the valid CP plane pairs between the L1 2 -Al 3 Ti and Al, with the double-sided arrows connecting a CP row pair and a corresponding CP plane pair containing this row pair.

rameter of a = 0.385 nm and c = 0.860 nm, and each unit cell contains 2 Ti atoms and 6 Al atoms as schematically shown in Fig.

## 1 a [36] . This is termed as D0 22 -Al 3 Ti. Four ORs between Al and

D0 22 -Al 3 Ti have been previously reported in terms of experimental observation and prediction by the edge-to-edge matching model, shown by the following [ 35 , 36 , 43 , 44 ]:

ing misﬁts ( f r ) along particular matching rows and (ii) small inter- planar spacing mismatch ( f d ) between the matching planes con- taining the matching rows [48] . In addition, the matching rows and matching planes are normally close-packed (CP) or nearly CP to maximize the matching [49] . For any two crystals, energetically favourable ORs can be predicted if f r and f d are suﬃciently small (threshold = 10%) [36] .

The A–B–K OR1 [43] :

[100] D 0 22 −A l 3 Ti , (011) Al

(012) D 0 22 −A l 3 Ti OR(1)

Both Al and L1 2 -Al 3 Ti possess three sets of the most CP rows: < 101 > S , < 100 > S and < ¯2 11 > Z , and three sets of the most CP planes: {111}, {020} and { 20 ¯2 }. The superscripts, S and Z, refers to rows with atoms arranged in straight and zigzag manners, respec- tively. The E2EM matching requires that (i) straight row matches with straight row and zigzag with zigzag, and (ii) the matching row must lie on the respective matching planes. Based on such criteria, these CP rows and CP planes were further coupled, as il- lustrated in Fig. 1 d. The E2EM calculation indicated that these CP rows and CP planes are pairwise well-matched, both with very small f r and f d values of 0.24%. This value is even far lower than those in the Al/D0 22 -Al 3 Ti system, where the f r and f d values cor- responding to the ORs(3–4) were calculated to be 0.72% and 1.63%, respectively. This implies that the L1 2 -Al 3 Ti is an even better nu- cleant for heterogeneous nucleation of Al from the crystallographic point of view. Combining the matching row pairs with the corre- sponding matching plane pairs signiﬁes a typical cube-on-cube re- lationship between these two FCC phases, whose crystal axes are parallel to each other [50] . Thus, the possible OR (greyish shadow planes in Figs. 1 b and c) between the Al and L1 2 -Al 3 Ti can be pre- dicted as follow:

[100] Al |

The A–B–K OR2 [43] :

[100] D 0 22 −A l 3 Ti , (010) Al

(010) D 0 22 −A l 3 Ti OR(2)

[100] Al

The K–H–S OR [44] : 





## 01 ¯1 

¯1 10 

D 0 22 −A l 3 Ti , 

## 1 ¯1 ¯1 



## 11 ¯2 

D 0 22 −A l 3 Ti OR(3)

Al

Al

The Fan OR [35] : 



( 112 ) D 0 22 −A l 3 Ti OR(4)

## 0 ¯1 1 

¯2 01 

D 0 22 −A l 3 Ti , ( 111 ) Al

Al

This signiﬁes that the D0 22 -Al 3 Ti is an effective nucleant for Al in conventional Al alloy casting.

In addition to the D0 22 crystal structure, there is an allotrope of Al 3 Ti, a face-centre-cubic (FCC) L1 2 ordered structure with the lattice parameter a = 0.405 nm, termed as L1 2 -Al 3 Ti [45] . Figs.

## 1 a-c schematically illustrate the unit cells of the D0 22 -Al 3 Ti, the

L1 2 -Al 3 Ti and Al, respectively. The greenish shadow planes shown in unit cells of Al and D0 22 -Al 3 Ti represent the atomic-matched planes in terms of the abovementioned ORs(3, 4). Because both Al and the L1 2 -Al 3 Ti have the FCC crystal structure and similar lat- tice parameter, a , ( a Al = 4 . 05 ˚A, a L 1 2 −A l 3 Ti = 4 . 04 ˚A) [ 46 , 47 ], good atomic matching across the L1 2 -Al 3 Ti/Al interface can be expected. In other words, L1 2 -Al 3 Ti has strong potential to be an effective nucleant for Al. To further quantify the atomic matching and pre- dict the possible OR between these two phases, crystallographic calculation based on the edge-to-edge model (E2EM) was per- formed [48] . The E2EM model considers that a good atomic match- ing between two crystals requires both (i) small interatomic spac-

[100] L 1 2 −A l 3 Ti , (020) Al

(020) L 1 2 −A l 3 Ti OR(5)

[100] Al

It is noteworthy that in conventional casting of Al alloys with addition of Ti, only D0 22 -Al 3 Ti has been experimentally identi- ﬁed. This is because the D0 22 -Al 3 Ti is an equilibrium phase that is favoured to form during conventional castings with relatively slow cooling rates [46] . Whereas, the L1 2 -Al 3 Ti is a metastable phase that forms only during rapid solidiﬁcation of Ti-containing Al al- loys (e.g. chill-casting or splat quenching) [ 46 , 51 ]. Considering that

## Page 4

4 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

Fig. 2. SEM-backscattered electron image of a typical TI-2024 powder particle af- ter being inoculated by Ti-nanoparticles. The inset presents the magniﬁed view of the marked area, showing the uniform distribution of the Ti nanoparticles on the surface of a feedstock powder particle.

Fig. 3. Schematic illustration of sampling from the SLMed parts, with the coordi- nate system showing the orientations.

the high density of samples: laser power ( P ) = 375 W, scanning speed ( V ) = 1200 mm/s, hatching spacing ( H ) = 130 μm, layer thickness ( L ) = 30 μm, and a standard alternating x/y-raster scan pattern with 67 ° rotation between adjacent layers. Prior to SLM, the powder was dried at 70 °C in a vacuum desiccator for 16 h and then sieved to remove agglomerations with the size over 75 μm. Samples were built onto an Al substrate preheated to 200 °C and the SLM was carried out under an argon atmosphere with the oxy- gen concentration below 0.05 vol.%. Chemical compositions of the SLMed alloys were analysed in Spectrometer Services PTY. Ltd. us- ing inductively coupled plasma atomic emission spectroscopy (ICP- AES). The relative densities and crack fractions of the SLMed al- loys were measured through image analysis method using the Im- ageJ software as per the procedure outlined in our previous work [15] . Table 1 lists the composition, relative densities and crack frac- tions of both SLMed alloys. Comparing the actual Ti concentration in the SLMed 2024 samples listed in Table 1 with the actually added amount of the Ti nanoparticle in the initial powder mixture (1 wt%), around 30% Ti loss can be found. The loss in Ti concentra- tion was resulted from the evaporation of Ti during SLM due to the high surface areas of the nanoparticles. But, the contents of other solutes showing in Table 1 indicate much lower evaporation rates during SLM compared with the actual composition of the 2024 Al alloy powder. It is considered that the similar evaporation rates, Al, Cu and Mn in particular, retained the composition. For anisotropy examination, samples were sectioned along both longitudinal (on YZ or XZ plane) and transverse (on XY plane) directions from the SLMed parts as schematically depicted in Fig. 3 .

the cooling rate in SLM is extremely fast, typically 10 3 –10 6 K/s [1] , L1 2 -Al 3 Ti is highly likely to form during SLM of Ti-containing Al alloys. Moreover, compared with D0 22 -Al 3 Ti, which has long been considered as a brittle phase, the L1 2 -Al 3 Ti features improved duc- tility because of the increased number of independent slip systems in the FCC structure [45] . Thus, a small addition of Ti in SLM of Al alloys is highly expected to lead substantial grain reﬁnement with improved the mechanical performance. In addition, according to our previous work [26] , the size of the inoculant particles should be in nanoscale so as to ensure composition and microstructure homogeneity of the SLMed parts. Thus, Ti nanoparticle is consid- ered as the appropriate inoculant in the present study.

## 3. Experimental methods

### 3.1. Feedstock powder preparation

A gas atomised 2024 alloy powder, with chemical composition of 3.70 wt% Cu, 1.21 wt% Mg, 0.40 wt% Mn, 0.09 wt% Si, 0.15 wt% Fe and Al (balance), was supplied by LPW Technology. High purity (99.9%) Ti nanoparticle with a size ranging from 40 to 60 nm, sup- plied by SS Nano Inc, was used as inoculant. The Ti-nanoparticle containing 2024 feedstock, which is termed as Ti-inoculated 2024 (TI-2024), was prepared by vibrative agitation mixing method, of which details were addressed previously [26] . The initial added content of Ti nanoparticles in the TI-2024 powder was 1 wt%. This addition level was optimized through a preliminary optimization experiment (see Supplementary Section 1) with consideration of the eﬃciency in cracking elimination, alloy composition variation, densiﬁcation of the alloy and the powder ﬂuidity during SLM. Fig.

## 2 presents the morphology of a typical TI-2024 alloy powder ex-

amined using scanning electron microscopy (SEM). The vibrative agitation approach enables the uniform distribution of Ti nanopar- ticles (less than 100 nm) on the 2024 alloy powder particle surface with no signiﬁcant agglomeration being observed.

In addition to use the optimized processing parameters as abovementioned, extra samples were built using altering the laser power (20 0, 30 0, 325 and 350 W) and the scanning speed (150 mm/s and 1200 mm/s) to evaluate the densiﬁcation of the TI-2024 alloy under a broad SLM processing window.

### 3.3. Heat treatment

To further improve the properties, some as-built (AB) TI-2024 samples were heat treated to T6 condition in accordance with the conventional wrought 2024 alloy [7] . First, the AB samples were solution treated (ST) at 495 °C for 1 h in a muﬄe furnace, followed by water-quench to room temperature. The ST samples were arti- ﬁcially aged at 190 °C for 12 h and subsequently cooled in air to room temperature. The appropriate ageing time were determined by Vicker’s hardness test to evaluate the age hardening responses of the sample at 190 °C for eight hold times (0, 2, 4, 6, 8, 10, 12

### 3.2. Selective laser melting and sampling

Both 2024 and TI-2024 alloys were produced in a SLM125HL selective laser melting system (SLM Solutions Group AG). The ma- chine is equipped with an ytterbium ﬁbre laser with a wavelength of 1.06 μm, a laser beam size of 80 μm and a maximum power of 400 W. Following previous work [15] , the SLM parameters were optimized as follows to ensure both the fabrication eﬃciency and

## Page 5

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 5

Table 1 Chemical compositions (wt%), relative densities and crack fractions of the SLMed alloys.

Alloy Al Cu Mg Mn Fe Si Ti Rel. den. Crack f.

2024 bal. 3.77 1.09 0.4 0.14 0.10 0.01

### 97.7 ± 0.5%

### 1.5 ± 0.3%

TI-2024 bal. 3.77 1.08 0.4 0.13 0.11 0.70

### 99.5 ± 0.1%

0%

and 16 h). The result indicates that the maximum age hardening response, i.e. peak-age, at 190 °C was obtained at 12 h (Supple- mentary Fig. S2).

machining (EDM). The testing was performed in an Instron 5584 machine ﬁtted with a video extensometer at a constant crosshead velocity of 1 mm/min at room temperature. Three samples were tested to ensure the reproducibility.

### 3.3. Microstructural characterization

## 4. Results

Microstructural features of the SLMed alloys were examined in a Reichert-Jung POLYVAR MET optical microscope and a JEOL 7800 ﬁeld emission scanning electron microscope (FESEM). Sam- ples were sectioned on both transverse (XY plane) and longitudi- nal (YZ plane) planes from the SLMed alloys, followed by mechan- ically grinding and polishing using standard metallographic meth- ods down to 0.04 μm colloidal silica suspension, and then chem- ically etched with the Keller’s reagent (2 ml HF, 5 ml HNO 3 , 3 ml HCL and 190 ml H 2 O) to reveal the microstructures.

### 4.1. Macrostructure and phase constituent

Figs. 4 a and b present the optical macrographs of the AB 2024 and AB. Both alloys exhibited similar melt pool morphology with a width of ~170 μm and a depth of ~100 μm. In addition, small fractions of spherical pores with a size of several microns were dispersed within both alloys. These pores were considered as gas pores that were commonly observed in SLMed metals [1] . But, these two alloys exhibited signiﬁcant difference in terms of crack- ing behaviour. It can be clearly observed that the SLMed 2024 alloy is characterized with a high fraction of cracks ( Fig. 4 a). The cracks were nearly straight and parallel to the building direction (Z-axis), spanning across multiple layers with the length even in millime- tre scale as viewed along the longitudinal direction on the YZ or XZ plane. These cracks also propagated along the transverse direc- tion on the XY plane, forming a crack network as shown in Fig. 4 a. This resulted in an overall low density of 97.7% of the 2024 alloy as listed in Table 1 . In contrast, the TI-2024 alloy was crack-free with overall high density of 99.5% ( Table 1 ). Moreover, in addition to the optimized SLM parameter presently used, crack-free TI-2024 alloy was also fabricated using other processing parameters (Sup- plementary Fig. S3). This indicates that a small inoculation with Ti nanoparticles (0.7 wt%) was capable to effectively avoid cracking of the 2024 alloy during SLM at a broad processing window.

The phase analysis of the SLMed alloys were performed using X-ray diffraction (XRD) in a Bruker D8 Advanced powder X-ray diffractometer, operated at 40 kV and 40 mA. The scan rate of 1 ° /min and a step size of 0.02 ° were used at diffraction angle 2 θ ranging from 20 ° to 90 ° All XRD scans were performed on the lon- gitudinal planes of the SLMed alloys.

Electron backscattered diffraction (EBSD), coupled in a JEOL 6610 SEM, was used to investigate the grain morphology and tex- ture of each SLMed alloy. EBSD analysis were conducted along the longitudinal direction (on YZ or XZ plane) of each SLMed alloy. A step size of 0.2 μm was used to document the EBSD mapping and a critical misorientation angle of 2 ° was applied to identify grain boundaries.

A Hitachi HF50 0 0 transmission electron microscope (TEM), equipped with a probe aberration corrector and symmetrically op- posed dual energy dispersive X-ray spectroscopy (EDS) detectors, and operated at an acceleration voltage of 200 kV, was used to fur- ther characterise the microstructure of the TI-2024 alloy in both TEM and scanning-TEM (STEM) modes. The selected area elec- tron diffraction (SAED) was used to determine the OR between adjacent phases. At least ten diffraction patterns from different regions were taken to ensure the reproducibility of the deter- mined OR. The elemental distribution in the TI-2024 alloy was examined using EDS under the STEM mode. Both high-resolution TEM (HRTEM) and atomic resolution high angle annular dark ﬁeld STEM (HAADF-STEM) techniques were further applied for atomic and nano-scale characterization of the interfaces between adjacent phases. The HAADF-STEM images were taken under the Z-contrast mode, whose contrast depends on the composition of the speci- men. The probe size under this mode was set to 0.078 nm with the collection angle ranging from 60 to 320 MRAD. The HRTEM and atomic resolution HAADF-STEM images presented herein were post-processed by inverse fast Fourier transforming (IFFT) using the Gatan DigitalMicrograph TM to reduce noise. TEM samples cut from the SLMed TI-2024 alloy were mechanically ground and pol- ished from ~ 0.8 mm to 0.08 mm, followed by ﬁnally ion milling into thin foils in a Gatan Precision Ion Polishing System (PIPS).

Fig. 5 shows XRD spectra of the AB 2024 alloy and the TI- 2024 alloys in both AB and T6 conditions. It can be observed that both the SLMed alloys had similar constituents in AB con- dition, where α-Al presented to be the main phase and some weak peaks corresponding to Al 2 Cu, Al 2 CuMg and Al 3 Mg 2 inter- metallics were identiﬁed, as shown in Figs. 5 b and c. The T6 heat- treatment led to the dissolution of most intermetallic compounds formed during SLM and the formation of Al 7 Cu 2 Fe phase in the TI-2024 alloy. This phase has been frequently reported in conven- tional wrought Al-Cu-Mg, i.e. 2xxx series, Al alloys [ 52 , 53 ]. More- over, no Ti-containing compound was detected in the TI-2024 al- loy in both AB and T6 conditions within the detection limitation of XRD (~0.5 wt%).

### 4.2. Microstructural characterization

#### 4.2.1. AB alloys

Fig. 6 shows EBSD orientation maps and the corresponding pole ﬁgures of the AB 2024 and AB TI-2024 alloys on their YZ planes. A substantial difference in the grain morphology can be ob- served between these two SLMed alloys. As shown in Fig. 6 a, the SLMed 2024 possessed large columnar grains as the dominant mi- crostructural morphology. These grains had a width of ~10–80 μm and a length up to hundreds of microns. This indicates that the columnar grains grew epitaxially from previous layers along the building direction (Z-axis), spanning over multiple layers. The in- verse pole ﬁgure (IPF) colour demonstrates that most columnar

### 3.5. Mechanical testing

Tensile tests were performed along both transverse and longi- tudinal directions of each SLMed alloy. Samples with the gauge di- mensions of 12.5 mm (length) × 3 mm (width) × 2 mm (thick- ness) were machined from SLMed parts using electro-discharge

## Page 6

6 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

Fig. 4. Optical isometric macrographs of the (a) AB 2024 and (b) the AB TI-2024 Al alloys. The coordinate system indicates the plane orientations. Small inoculation of Ti nanoparticles (0.7 wt%) effectively eliminated hot tearing cracking of the TI-2024 Al alloy during SLM. Note that the isometric image was constructed by three optical images taken from the XY, YZ and XZ planes of each specimen.

SEM micrographs on the YZ plane at a higher magniﬁcation ( Fig. 7 ) presents microstructures resulted from a cellular-dendritic growth mode in both alloys, due to the rapid and directional cooling during SLM [ 14 , 54 , 55 ]. In both alloys, the Al dendrites (dark phase) grew within the grains. Fine intermetallic particles (light phase, indicated by yellow arrows) with an average size of ~200 nm in diameter can be observed in-between the dendrites. In the SLMed 2024 alloy, the dendrites exhibit an elongated mor- phology in the direction close to the Z-axis (indicated by orange arrow). This corresponds to the epitaxial growth of the columnar grains in this alloy as demonstrated in Fig. 6 a. Accordingly, the as- sociated interdendritic granules are also aligned with this direction as depicted in Fig. 7 a. However, the dendrites in the TI-2024 al- loy are equiaxed ( Fig. 7 b), in accordance with the equiaxed grain growth within the alloy due to the inoculation of Ti nanoparticles. This led to the randomly distributed interdendritic granules. Fur- thermore, elongated intermetallic thin ﬁlm can also be seen along the grain boundaries in the SLMed 2024 alloy ( Fig. 7 a). Accord- ing to the XRD spectra illustrated in Fig. 5 , it is believed that the particle-type interdendritic intermetallics and the elongated inter- granular intermetallics in both alloys are Cu/Mg-rich compounds.

To understand the grain reﬁning mechanism in the SLMed TI- 2024 alloy and experimentally verify the E2EM prediction, fur- ther microstructural characterization and crystallographic investi- gation were conducted in TEM. Fig. 8 a shows a HAADF-STEM im- age and corresponding EDS maps of the AB TI-2024 alloy. Cuboidal particles can be clearly observed within grains in the TI-2024 al- loy. These particles have sizes ranging from 50 nm to 300 nm and are Ti-enriched, as conﬁrmed by the EDS maps. EDS mapping also demonstrated that grain boundaries were enriched with Cu and Mg, which is consistent with the phase constituents (Al 2 Cu, Al 2 CuMg and Al 3 Mg) identiﬁed by the XRD ( Fig. 5 ). Fig. 8 b shows the overlapped selected area electron diffraction (SAED) patterns taken at the interfaces between Al and the Ti-enriched parti- cles within the grain along the [001] Al , [011] Al and [111] Al zone axes. In these SAED patterns, in addition to the Al diffraction spots with high intensities, the weaker spots showing (100) and (110) type superlattice reﬂections were generated from the or- dered L1 2 structure. Based on the indexed diffraction patterns and the EDS analysis, these Ti-enriched cuboidal particles can be con- ﬁrmed as L1 2 -Al 3 Ti. Fig. 8 b also demonstrates the typical cube- on-cube relationship [50] between the L1 2 -Al 3 Ti and the Al ma- trix, where the crystal axes of these two FCC phases are par- allel to each other: [001] Al || [001] L 1 2 −A l 3 Ti , [011] Al || [011] L 1 2 −A l 3 Ti , and [111] Al || [111] L 1 2 −A l 3 Ti . Such crystallographic relationship was

Fig. 5. XRD spectra taken from the AB 2024, the AB TI-2024 alloys and the T6- treated TI-2024 alloy. (a) The full XRD spectra of samples, and (b, c) the magniﬁed spectra for the regions marked in (a), showing the details of some weak peaks. Within the XRD detection limitation, no Ti-containing compound was detected.

grains had their [001] direction parallel to the Z-axis, which re- sulted in a strong [001] texture of the 2024 alloy along its build- ing direction as presented in Fig. 6 c. It can be clearly observed that the hot-tearing cracks propagated through the intergranular regions and spanned over multiple columnar grains. Unlike the 2024 alloy, the TI-2024 alloy was composed of signiﬁcantly re- ﬁned equiaxed grains, with an average grain size of ~2 μm, as shown in Fig. 6 b. The IPF colour conﬁrms that these equiaxed grains were randomly oriented, corresponding to the texture-free feature of the TI-2024 alloy as presented in Fig. 6 d. This result demonstrates the high eﬃciency of the inoculation of Ti nanopar- ticles in promoting substantial grain reﬁnement of the SLMed 2024 alloy.

## Page 7

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 7

Fig. 6. Longitudinal EBSD-inverse pole ﬁgure (EBSD-IPF) maps and the corresponding pole ﬁgures of the as-built (a, c) 2024 alloy and (b, d) TI-2024 alloy. The crystal orientations were viewed along the building direction (Z-axis). The IPF colour code included in the EBSD-IPF maps (a, b) represents the grain orientations. The colour scale in the pole ﬁgures (c, d) indicates the relative intensity of the diffraction peaks.

Fig. 7. Longitudinal SEM-secondary electron images of the (a) AB 2024 alloy and (b) AB TI-2024 alloy on the YZ plane. The microstructure was composed of Al dendrites (dark phase) and intermetallic compounds (light phase). Note that the interspaces at the vicinity of the grain boundaries was caused by etching.

repeatedly identiﬁed at the Al/ L1 2 -Al 3 Ti interfaces in the TI- 2024 alloy, which gives the well-deﬁned OR between these two crystals: [100] Al ∥ [100] L 1 2 −A l 3 Ti , (020) Al ∥ (020) L 1 2 −A l 3 Ti , which com- pletely agrees with the E2EM prediction (OR(5)).

extremely small atomic misﬁt and interplanar mismatch between these two phases ( f r and f d values of 0.24%) as predicted by E2EM. The veriﬁcation of the E2EM prediction in the present Al/L1 2 -Al 3 Ti system provides direct evidence, for the ﬁrst time, conﬁrming the heterogeneous nucleation of α-Al on the L1 2 -Al 3 Ti particles during SLM, which was responsible for the substantial grain reﬁnement in the TI-2024 alloy. It is also noteworthy that in the present TI- 2024 alloy, except for the L1 2 -Al 3 Ti, D0 22 -Al 3 Ti was not observed in TEM. This indicates that the formation of Al 3 Ti with the L1 2 crystal structure was favoured during melt pool solidiﬁcation in SLM of Ti-containing Al alloys due to the fast cooling. It also re- ﬂects the high thermal stability of the L1 2 -Al 3 Ti nanoparticles dur-

Fig. 9 shows the HRTEM images taken at an Al/ L1 2 -Al 3 Ti inter- face, where the incident electron beam was parallel to the [001] zone axis of L1 2 -Al 3 Ti (upper part) and the adjacent Al grain (bot- tom part). The corresponding FFT pattern as shown by the insert in Fig. 9 a also presents the expected superlattice reﬂections of the L1 2 -Al 3 Ti phase. The interfacial atomic coincidence can be clearly seen in Fig. 9 b, which demonstrates a fully coherent interface be- tween these two crystals. Such full coherency was attributed to the

## Page 8

8 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

Fig. 8. TEM microstructural characterization. (a) HAADF-STEM image showing the microstructure of the AB TI-2024 alloy and the corresponding EDS maps of the main constituent elements (Al, Cu, Mg, Mn and Ti), and (b) SAED patterns taken at the Al/L1 2 -Al 3 Ti interface along [001] Al , [011] Al and [112] Al zone axes.

Fig. 9. (a) HRTEM image taken at the Al/L1 2 -Al 3 Ti interface along the [0 01] Al ( [10 0] L 1

## 2 −A l

## 3 Ti ) zone axis, with the inset showing the corresponding FFT pattern. (b) Magniﬁed

view of the marked area shown in (a), showing atomic coincidence across the interface between these two crystals.

ing SLM. In addition to SLM, other AM techniques, such as laser en- gineered net-shaping (LENS) and electron beam melting (EBM), are also featured with high cooling rate, which may also provide pre- vailing condition favouring the formation of such metastable L1 2 - Al 3 Ti during processing Ti-containing Al alloys. Thus, it is believed that the present results can provide a solid basis to further extend the Ti-inoculation approach to other AM processes.

#### 4.2.2. T6-treated TI-2024 alloy

Fig. 10 presents the microstructure of the T6-treated TI-2024 al- loy. The EBSD orientation map shown in Fig. 10 a demonstrates that the TI-2024 alloy underwent signiﬁcant grain coarsening during T6 heat treatment, with the Al grain growing from ~2 μm ( Fig. 6 b) to ~60 μm. The coarsened Al grains exhibit an equiaxed morphology and were randomly orientated, producing a textureless microstruc-

## Page 9

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 9

Fig. 10. Microstructural characterization of the SLMed TI-2024 alloy after T6 heat treatment, including (a) EBSD-IPF map, with the crystal orientations viewed along the Z-axis, (b) the corresponding pole ﬁgures of the IPF map, (c) higher magniﬁcation SEM-secondary electron image of the marked area in (a), and (d) EDS spectra of the marked areas in (c).

ture as presented in Fig. 10 b. Detailed examination exploited that the majority of intermetallic compounds formed in the AB sample ( Fig. 7 b) were dissolved during the solid solution treatment, which led to relatively clean grain boundaries as shown in Fig. 10 c. How- ever, ~300 nm spherical particles can be observed within the Al grains. EDS analysis ( Fig. 10 d) shows that these particles are en- riched with Cu (11 at.%) and Fe (5 at.%). This signiﬁes the parti- cles could be the Al 7 Cu 2 Fe phase that was identiﬁed by XRD ( Fig.

## 5 ). It should be noted that this phase was also detected in the as

solution treated (T4 condition) TI-2024 alloy (Supplementary Fig. S4). Thus, the Al 7 Cu 2 Fe particles are considered as dispersoids that formed through solid-solid reaction during the high temperature solution treatment.

the orientation relationship with Al matrix as follows:

[ 100 ] S ∥ [ 100 ] Al , [ 010 ] S ∥ 

## 02 ¯1 

Al , [ 100 ] S ∥ [ 012 ] Al OR(6)

This gives twelve equivalent variants of the S-precipitate. Thus, it is considered that the short-plates (i.e. labelled with B in Fig.

## 11 b) were the cross-sections of the S-laths laying along the [001] Al

direction, i.e. parallel to the incident electron beam.

A TEM micrograph at higher magniﬁcation ( Fig. 12 a) shows that the S-lath was composed of multiple overlapped rod-like precip- itates with a width of ~50 nm, corresponding to the small par- ticles in the S-plate as viewed on their cross-sections. Figs. 12 b and c show the SAED patterns of a single rod and a single par- ticle, respectively. Indexing the SAED patterns as per [52] signi- ﬁes that each rod (or particle) corresponds to a single S-precipitate variant. This indicates that the S-lath in the present TI-2024 alloy was composed of multiple S-precipitate variants, which is consis- tent with the work by Feng et al. [61] . It should be noted that, the OR between the S-particle and Al matrix identiﬁed in Fig. 12 c was found to be ~4 ° away from the aforementioned OR(6). Wang et al. [62] deﬁned the deviated S-precipitate as S (Type II) and the S- precipitate having the perfect OR(6) with Al matrix as S (Type I) or S’. In addition to the slight orientation deviation, these two types of S phase also possess a slight difference in lattice parameters, with S (Type I) being semi-coherent with Al matrix and S (Type II) being non-coherent with Al matrix [58] . Recent work by Styles et al. [63] experimentally veriﬁed that the S (Type I) is a metastable precursor to the equilibrium S (Type II). Here, both S (Type I) and S (Type II) were identiﬁed in the T6 treated TI-2024 alloy (Sup- plementary Fig. S5). For simpliﬁcation, both types of S phase were termed as S-precipitate herein. In addition to the S-precipitates, needle-shaped phase with a width of ~10 nm was found embed- ded inside the S-lath. This needle-shaped phase was considered to be GPB2 or S ′′ -phase, a precursor of the S-precipitate [64] . Fig. 12 d shows the atomic-resolution HAADF-STEM image taken at the in- terface between Al and a S ′′ -phase with the incident electron beam parallel to the [111] Al zone axis. This demonstrates a highly co-

Fig. 11 a shows a HAADF-STEM image and the corresponding EDS maps of the T6 TI-2024 alloy, with the incident electron beam close to [001] Al . It can be seen that, in addition to the Al 7 Cu 2 Fe dispersoid and the undissolved Al 3 Ti particle (melting tempera- ture of ~1400 [56] ), a high density of Cu- and Mg-rich precipitates can also be observed. Fig. 11 b is a TEM-bright ﬁeld (TEM-BF) mi- crograph viewed along the [001] Al zone axis. The precipitates can be classiﬁed into two types in terms of their morphologies. The precipitates labelled A are lath-shaped and elongated along either [001] Al or [010] Al directions. Whereas the precipitates labelled B exhibit a short-plate morphology that is consisted of small parti- cles. Fig. 11 c presents the SAED pattern taken from this area, which matches well with the diffraction pattern from equivalent variants of S-Al 2 CuMg phase (schematic diagram in Fig. 11 c) as per [52] . This conﬁrms that the precipitates corresponded to the S-Al 2 CuMg phase. The S-precipitate has been frequently reported in conven- tional wrought 2xxx series alloys after ageing and has been con- sidered as the predominate strengthening phase in this type of al- loys [57] . It has a orthorhombic crystal structure with lattice pa- rameters a S = 0 . 405 nm , b S = 0 . 921 nm , c S = 0 . 719 nm [58] . Con- siderable studies [ 59 , 60 ] have reported that this precipitate forms as laths on {210} Al habit planes, elongated along < 100 > Al and has

## Page 10

10 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

Fig. 11. TEM characterization of the TI-2024 alloy after T6 heat-treatment. (a) HAADF-STEM micrograph and corresponding EDS maps of constituent elements Al, Cu, Fe, Mg and Ti, with the incident electron beam close to [001] Al , (b) TEM-BF micrograph viewed along the [001] Al zone axis, showing two morphology (type I: elongated lath and type II: short plate) of the precipitates, (c) the SAED pattern of the area in (b), with the schematic diagram showing the diffraction spots of the marked area. The prominent diffraction spots are from Al matrix whilst the diffraction spots with relatively low intensities belong to the S-phase variants as per [52] .

Fig. 12. TEM characterization of the S-precipitates and S’’-phase in the T6-treated TI-2024 alloy. (a) TEM-BF micrograph viewed along the [001] Al zone axis. (b, c) the SAED patterns at the interface of (b) Al/S-rod and (c) Al/S-particle as marked in (a). The diffraction patterns were indexed as per [52] . The extinctive spots corresponding to {120} Al were marked by crosses. (d) Atomic resolution HAADF-STEM image showing the atomic conﬁguration of the interface between Al and S’’, with the inset schematically showing the Al atom column (red dot) and Cu/Mg atom column (yellow dot). (e) Crystal model of S’’-Al 10 Cu 3 Mg 3 as per [65] . (f) FFT pattern of (d), with the schematic diagram showing the diffraction pattern of across this interface based on the model in (e) as per [65] . Note that four highest intensity spots of the S’’-Al 10 Cu 3 Mg 3 coincide with the diffraction spots from Al. Some small diffraction spots of the S’’-Al 10 Cu 3 Mg 3 are not observed in the FFT pattern due to their low diffraction intensities.

## Page 11

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 11

Fig. 13. Mechanical properties and fractography of the SLMed 2024 and TI-2024 alloys. (a) Typical engineering tensile stress-strain curves of the AB 2024 alloy, AB TI-2024 alloys and T6 TI-2024 alloy, with the inset showing the enlarged curve of the AB 2024 alloy along transverse direction. The circles on these curves represent the average values of YS, UTS and elongation, ε, of three tests, with the error bars representing the corresponding standard deviations. (b) A comparison of the mechanical properties of the present TI-2024 alloy with other commercial Al-Si and 2xxx series alloys fabricated by SLM and wrought 2024 alloys previously reported [ 1 , 7 , 22 , 24 , 70–77 ]. (c, d, e, f) Fractography of (c) the AB 2024 alloy after transverse loading, (d) the AB 2024 alloy after longitudinal loading, (e) the AB TI-2024 alloy after transverse loading, and (f) the T6-treated TI-2024 alloy after transverse loading.

Table 2 Mechanical properties of the SLMed alloys.

most no strength (17 MPa) and ductility (0.13%) along the trans- verse direction due to the high density of cracks. The correspond- ing fractography ( Fig. 13 c) shows a brittle delamination failure, which is consistent with the fractography of other SLMed high- strength Al alloys [ 13 , 66 ]. The alloy exhibited a relatively better property along the longitudinal direction, with a YS of 180 MPa, a UTS of 231 MPa and an elongation of 2.7%. The corresponding fractography ( Fig. 13 d) shows large facets at the fracture surface, signifying the brittle fracture behaviour of the AB 2024 alloy along this direction. Grain reﬁnement through incorporation of 0.7 wt% Ti nanoparticles substantially improved the mechanical properties and eliminated the anisotropy of the TI-2024 alloy. The AB TI- 2024 alloy achieved a YS of ~315 MPa, a UTS of ~360 MPa and an elongation of ~12% along both directions. The Portevin-Le Chatelier (PLC) effect was observed in the AB TI-2024 alloy, as manifested by the serrated stress-strain curves in Fig. 13 a. This was attributed to the interaction between diffusing solute atoms and mobile dis- locations during tensile testing [67] . More interestingly, inoculation with 0.7 wt% Ti nanoparticles also changed the shape of the stress- strain curve of the AB TI-2024 alloy to the mild steel like [68] , on which a clear yield point and subsequently a yield plateau are shown. This type of stress-strain curve differs from the highly non- linear stress-strain relationship in common wrought Al alloys, in which the 0.2% proof stress is used as yield strength [7] . Although such change in the stress-strain curve has also been reported in other SLMed high-strength Al alloys with reﬁned equiaxed grains [ 11 , 21 , 22 ], the underlying mechanism causing such change is un- known and out of the scope of the present work. The T6 heat treatment eliminated the yield point and the yield plateau on the stress-strain curve as shown in Fig. 13 a. The T6-treated TI-2024 al- loy exhibited an increased UTS of ~432 MPa, but slightly decreased YS of ~287 MPa and elongation of ~10%. The PLC effect was also ab-

Material Direction YTS (MPa) UTS (MPa) Elongation (%)

2024 (AB)

Transverse N/A

## 17 ± 3

### 0.13 ± 0.07

Longitudinal 180 ± 13 231 ± 5

### 2.7 ± 0.7

TI- 2024 (AB)

Transverse 321 ± 12 365 ± 15

## 12 ± 0.5

Longitudinal 310 ± 7 356 ± 6

## 12 ± 1.5

TI- 2024 (T6)

Transverse 286 ± 16 432 ± 20

## 10 ± 0.8

Longitudinal 287 ± 10 431 ± 4

## 10 ± 0.3

herent interface between these two phases. Moreover, the atomic conﬁguration of the S ′′ -phase possess a high consistency with the structure of S ′′ -Al 10 Cu 3 Mg 3 ( Fig. 12 e) along its [001] axis proposed by Wang et al. [65] . The bright dots in the HAADF-STEM image represent a column rich in Cu/Mg solute atoms as schematically indicated in Fig. 12 d. Indexing the corresponding FFT pattern ( Fig.

## 12 f) according to the S ′′ -Al 10 Cu 3 Mg 3 crystal model suggests the OR

between these two phases as follows:

[ 100 ] S ′′ ∥ [ 100 ] Al , [ 100 ] S ′′ ∥ [ 010 ] Al [ 001 ] S ′′ ∥ [ 001 ] Al OR(7)

The coexistence of S ′′ , S (Type I) and S (Type II) signiﬁes that the present TI-2024 alloy possesses a precipitation behaviour iden- tical to the conventional wrought 2xxx series Al alloy.

### 4.3. Mechanical properties

Fig. 13 a shows the typical tensile engineering stress-strain curves of the SLMed 2024 and TI-2024 alloys along both the trans- verse and longitudinal directions. (All curves are shown in Supple- mentary Fig. S6). The associated YS, UTS and elongation to failure ( ε) are summarized in Table 2 . The SLMed 2024 alloy possessed signiﬁcant anisotropy in mechanical properties. This alloy had al-

## Page 12

12 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

sent in the T6 treated samples owing to the consumption of major- ity of solute atoms by forming precipitates during ageing [69] . Figs.

## 13 e and f presents the transverse fractographies of the TI-2024 al-

loy in AB and T6 conditions, respectively. Highly dense equiaxed dimples with a size ranging from submicron to 20 μm were ob- served at these fracture surfaces, indicating a ductile fracture be- haviour of the TI-2024 alloy in both AB and T6 conditions. Note that the longitudinal fractographies of the TI-2024 alloy were iden- tical to the transverse counterparts shown in Figs. 13 e and f, and were not presented herein for the purpose of brevity.

tice disregistry δ, expressed by the following equation:

T n = c E

S V δ2 (1)

where S V denotes the entropy of phase transition per volume and c E represents the coeﬃcients of elasticity. Here, the small lat- tice disregistry ( δ) across the L1 2 -Al 3 Ti/Al interface was manifested by the extremely small interatomic mismatch, f r , and interplanar mismatch, f d values of 0.24%. Thus, the in-situ formed L1 2 -Al 3 Ti particles effectively acted as potent nucleants that reduced the T n and promoted the heterogeneous nucleation of Al. According to the Winegard and Chalmers nucleation theory [78] , the Inter- dependent Theory [79] and the recent proposed numerical nucle- ation model by Xu et al. [80] , the heterogeneous nucleation events within the constitutional supercooling (CS) zone inhibited the epi- taxial grain growth, leading to the textureless microstructure with ultra-ﬁne equiaxed Al grains. As aforementioned, compared with the equilibrium D0 22 -Al 3 Ti, the L1 2 -Al 3 Ti is a metastable phase that is hard to be attained during conventional casting of Al al- loys. But, the rapid cooling in SLM enabled the survive of such metastable L1 2 -Al 3 Ti nanoparticles. The retaining of metastable L1 2 structure was reported previously in SLMed Al-Zr and Al-Sc alloys [ 11 , 81 ]. This indicates that the L1 2 -Al 3 Ti is an effectively grain re- ﬁner speciﬁcally suitable for SLM of Al alloys.

Fig. 13 b compares the mechanical properties of the present TI- 2024 alloy with other commercial Al-Si and 2xxx series alloys fab- ricated by SLM and conventional wrought 2024 alloys, of which the data were obtained from previous studies [ 1 , 7 , 22 , 24 , 70–77 ]. Signif- icant anisotropy in mechanical properties is a prevalent feature in almost all previously SLMed Al alloys. Whereas, the present SLMed TI-2024 alloy showed a noticeable superiority in the anisotropy elimination well surpassing other SLMed Al alloys reported previ- ously. After T6 heat-treatment, the TI-2024 alloy exhibited a good balance of strength and ductility, which is superior to most SLMed Al-Si alloys and some SLMed 2xxx series alloys, and is compa- rable to the conventionally fabricated wrought 2xxx series Al al- loys. From Fig. 13 b, it is also noteworthy that higher strength was reported previously by Nie and co-workers [24] in a SLMed Zr-modiﬁed Al4Cu2MgMn alloy (composition close to 2024 alloy) with the Zr content ranging from 0.6 wt% to 2 wt%. However, it is unclear whether the property anisotropy was eliminated in this type of alloys. Moreover, in previous work at least 2 wt% Zr was needed to achieve substantial grain reﬁnement and cracking elim- ination in this alloy at a broad processing window [ 22 , 24 ]. But, the alloy with such a high Zr content (2 wt%) was associated with much lower elongation of ~3% to ~5%. Although reducing the Zr content to 0.6 wt% led to an improved ductility, the columnar grains cannot be effectively eliminated. Thus, hot-tearing was eas- ily to be evoked when slightly changing the processing parame- ters [24] . This produces challenges in adopting Zr inoculant in pro- ducing high-strength Al alloys by SLM. In comparison, the present work provides a more robust approach to achieve substantial grain reﬁnement and hot-tearing cracking elimination in 2024 alloy in a broad SLM processing window. This led to the isotropic mechanical property with superior balanced strength and ductility.

In addition to potent nucleants, solutes also contributed to grain reﬁnement through generation of the CS zone at front of the solid-liquid interface to restrict grain growth if heterogeneous nu- cleation event occurred within the CS zone [79] . The eﬃciency of a solute to generate T CS is evaluated by the growth restriction factor, known as Q value, which can be expressed by the following equation [27] :

Q = m ( k −1 ) C 0 (2)

where m is the slope of the liquidus, k is the partition coeﬃcient and C 0 denotes the solute concentration. Solute with a large Q value is conceived to rapidly generate the CS at front of the solid- liquid interface, leading to substantial grain reﬁnement. Ti is the most effective growth restricting solute in cast Al alloys with the solubility in liquid Al of 0.15 wt% [27] . In the present TI-2024 al- loy, the Ti solute is expected to be less than 0.15 wt% due to the solute trapping with reduced partitioning during rapid solidiﬁca- tion in SLM [82] , which led to signiﬁcant challenges in accurately determining the Ti solute concentration. Nevertheless, compared with the 2024 ( Q 2024 = ~15), a much higher Q -value is expected in the TI-2024 alloy due the high values of m ( m Ti = 30 . 7 ) and k ( k Ti = 9 ) of Ti [27] . This contributed to the generation of CS zone and thus the overall undercooling, T , during SLM, facilitating the heterogeneous nucleation to occur. However, given the signiﬁcant difference in the solidiﬁcation conditions between SLM and cast- ing, it is worthy to further discuss the effectiveness of solute in the present TI-2024 alloy. As aforementioned, solidiﬁcation during SLM is featured with the extremely steep thermal gradient and the rapid cooling rate in the melt pools. This may reduce the CS zone ahead of the solid/liquid interface, and thereby weaken the solute eﬃciency [ 5 , 38 ]. On the other hand, thermal undercooling, T therm , which is commonly negligible in conventional casting, be- come signiﬁcant due to the high cooling rate intrinsic to SLM, as recently proposed by Prasad et al. [83] . Although it is diﬃcult to determine which one, the T CS or the T therm , dominated the T in the present TI-2024 alloy, the overall high undercooling could be achieved during solidiﬁcation of the melt pools. Unlike the 2024 al- loy, there are effective nucleant, L1 2 -Al 3 Ti particles, in the TI-2024 alloy. Thus, heterogeneous nucleation could occur, leading to grain reﬁnement.

## 5. Discussion

### 5.1. Grain reﬁnement during SLM

The formation of the coarse columnar grains in the SLMed 2024 alloy ( Fig. 6 a) was attributed to the large temperature gradient in- trinsic to SLM, typically ~10 6 K/s [1] . As previously detailed [26] , with such a large temperature gradient in melt pools, the consti- tutional supercooling ( T CS ) generated at the front of solid/liquid interface would be signiﬁcantly restricted. Although the high cool- ing rate during SLM leads to large thermal undercooling ( T therm ) [38] , a lack of nucleation events at the front of growing solid-liquid interface in the 2024 alloy provided prevailing solidiﬁcation condi- tion that favoured the formation of columnar grains. This suggests that the overall undercooling ( T ), consisting of both T CS and T therm , ahead of the solid/liquid interface was insuﬃcient to sur- pass the critical undercooling ( T n ) for heterogeneous nucleating Al due to the absence of effective nucleant within the undercooling zone in this alloy.

However, as demonstrated in Figs. 8 and 9 , inoculation with Ti- nanoparticles led to the in-situ formation of Al 3 Ti nanoparticles with a L1 2 crystal structure, which has extremely small lattice dis- registry with Al matrix. As initiated by Turnbull and Vonnegut [40] , the critical nucleation undercooling T n is proportional to the lat-

From previous studies [ 21 , 26 , 31 ] and the current results, nanoparticles have been veriﬁed as more eﬃcient inoculants in AM

## Page 13

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 13

of Al alloys. But, it is not the case in conventional casting, in which nanoparticles tend to aggregate after being added in the melt. This signiﬁcantly reduced their grain reﬁning eﬃciency. However, in AM, homogeneous distribution of nanoparticles can be achieved through proper preparation of the powder feedstock. Typical ex- amples are the pre-alloying method used in the work by Li et al. [31] , the electrostatic assembling method proposed by Martin et al. [21] and the vibration agitation mixing method [26] . Moreover, the large thermal gradient intrinsic to SLM can generates signif- icant Marangoni ﬂow in the melt pools. The radial cyclic motion of ﬂuid can circulate the nanoparticles repeatedly before the melt pools completely solidify, which enables self-stirring in the liquid [84] .

the TI-2024 alloy was capable of accommodating the stress arising within a broad window of the SLM processing parameters, suggest- ing the universality of cracking elimination of high-strength Al al- loys through inoculation with Ti nanoparticles.

### 5.3. Mechanical properties

The columnar structure and the formation of high fraction of intergranular hot-tearing cracks along the longitudinal direction re- sult in poor and anisotropic mechanical properties of the SLMed 2024 alloy, as listed in Table 2 . As presented in Fig. 13 c, when the hot-tearing cracks were perpendicular to the direction of applied load, i.e. transverse loading condition, the columnar grains were easily delaminated along these cracks with almost no fracture re- sistance (UTS of 17 MPa). Although the detrimental effect of hot- tearing cracks was less signiﬁcant along the longitudinal direction, the resulting mechanical properties (UTS of 231 MPa, elongation of 2.7%) was still far below suﬃciency for engineering applications. The existence of the hot-tearing cracks provided easy paths for the propagation of the crack initiated during tensile testing, resulting in embrittlement and insuﬃcient strength of the alloy as presented in Fig. 13 d.

In addition, the applicability of nanoparticles in metal AM can also be understood in terms of the free growth theory proposed by Greer et al. [85] :

T n = 4 σSL

(3)

S v d p

where T n is the critical undercooling for nucleation, σ SL is the solid- liquid interface energy, S v is the entropy of phase transi- tion per unit volume and d p is the diameter of the particle (as- suming it is spherical). Greer and co-workers [85] also pointed out that the critical condition for a particle in the liquid metal to promote heterogeneous nucleation is d p ≥ 2r ∗, where r ∗is the critical radius of a nucleus. In conventional casting, although the higher T CS can be created, the relatively low T therm limits the overall undercooling, T . Hence, only larger particles (commonly in the range of 2 to 5 μm) can satisfy the requirement of the criti- cal undercooling (i.e. T ≥T n ) to promote heterogeneous nucle- ation. However, in AM, the T therm resulted from the high cooling rate, becomes signiﬁcant [ 38 , 83 ] and generates suﬃcient T even though the T CS is low due to the high thermal gradient. This enables the small nanoparticles to meet the requirement of criti- cal undercooling to activate heterogeneous nucleation in the melt pools. Therefore, nanoparticles are applicable in AM.

In comparison, the TI-2024 alloy exhibited an isotropic mechan- ical performance with signiﬁcantly improved strength and duc- tility, as listed in Table 2 . In the AB sample, the improved me- chanical properties were primarily attributed to the elimination of cracks. Moreover, (i) grain boundary strengthening due to the grain reﬁnement, and (ii) precipitation hardening due to the L1 2 - Al 3 T i nanoparticles also contributed to the strength improvement. As presented in Fig. 6 b, the substantially reﬁned Al grains were accompanied with more grain boundaries that not only acted as barriers to impede dislocation movement but also accommodated the strain arising during tensile testing [90] . This led to simul- taneous increase in strength and ductility in the AB TI-2024 al- loy. In addition, majority of the L1 2 -Al 3 Ti phase was found within the Al grains in the form of nanoparticles, as presented in Fig.

## 8 a. These L1 2 -Al 3 Ti nanoparticles effectively contributed to the

strength through precipitation hardening to the TI-2024 alloy [91] .

### 5.2. Hot-tearing formation and elimination

Figs. 4 a and 6 a show that in the SLMed 2024 alloy, the hot- tearing cracks initiated and propagated along the columnar grain boundaries, parallel to the building direction. During solidiﬁcation, the epitaxial growth of columnar grains was accompanied with in- tergranular solute segregation, creating intergranular liquid chan- nels as fragile regions in-between the columnar grains. Such fragile regions were easily deformed and torn by the large thermal stress during SLM processing, resulting in the formation of high fraction of cracks spanning the entire length of columnar grains [ 86 , 87 ].

After a conventional T6 heat-treatment, the UTS of the TI-2024 alloy was further improved to ~432 MPa ( Table 2 ). This was mainly attributed to formations of the highly dense S-type precipitates, in- cluding the S ′′ , S (Type I) and S (Type II) phases, after ageing pro- cess, as shown in Figs. 11 and 12 . These precipitation not only en- hanced precipitation hardening response by suppressing the dislo- cation movements, but also incorporated with the work hardening process to further strengthen the alloy after yielding [92] . During plastic deformation, the dislocations bow around and bypass these precipitates, leaving dislocation loops behind. The highly dense precipitates in the T6-treated TI-2024 alloy could generate a high fraction of dislocation loops and therefore signiﬁcantly increased the work hardening rate, as manifested by the rapid stress growing after yielding ( Fig. 13 a). Moreover, the formation of homogeneously distributed Al 7 Cu 2 Fe dispersoids ( Fig. 10 c) may also contribute to the strength improvement. In conventional casting 2xxx series al- loys, Al 7 Cu 2 Fe phase commonly exists in the form of coarse con- stituent particles along the dendritic boundaries, deteriorating the alloy properties [52] . However, the Al 7 Cu 2 Fe phase was absent in the present AB 2024/TI-2024 alloys, presumably ascribed to the rapid cooling during SLM that “frozen” the Fe impurity into α-Al during solidiﬁcation. Because of the extremely small solid solubil- ity of Fe in Al (~0.03 wt% [93] ), Fe precipitated from α-Al via form- ing Al 7 Cu 2 Fe dispersoid nanoparticles during solid solution treat- ment at 495 °C (Supplementary Fig. S4). The homogeneously inter- spersed Al 7 Cu 2 Fe nanoparticles could produce additional precipita- tion hardening effect to the TI-2024 alloy.

The crack elimination in the TI-2024 alloy was closely related to the substantial reﬁnement of Al grains ( Fig. 6 b). Compared with the coarse columnar grain structure, a fully equiaxed grain struc- ture provides more grain boundaries per volume to disrupt the thermal stress arising during solidiﬁcation [88] . In addition, the crack path in such microstructure is more tortuous, so that the crack propagation can be effectively suppressed [89] . Furthermore, compared with the rigid columnar dendrites, the equiaxed den- drites were more readily to rotate to accommodate the thermal stress arising, preventing hot-tearing initiation in-between adja- cent grains [21] . Hence, hot-tearing cracks can be effectively elimi- nated in the TI-2024 alloy. It should also be noted that, in addition to the optimal SLM processing parameter studied herein, crack-free TI-2024 alloy was also obtained using different processing param- eters (Supplementary Fig. S3). Altering the SLM processing param- eters changed the solidiﬁcation conditions and therefore the ther- mal stress within the melt pools [1] . The present result demon- strates that the formation of the fully equiaxed grain structure in

## Page 14

14 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

It should be noted that the T6 heat-treatment led to slight decreases in yield strength and in elongation of the TI-2024 al- loy. This was primarily attributed to the signiﬁcant coarsening of the Al grains, as shown in Fig. 10 a. According to the Hall-Petch relationship, the yield strength contributed by the grain bound- ary strengthening, σHall −Petch , can be expressed by the following equation [94] :

Declarations of Competing Interest

None.

Acknowledgements

The authors thank Australian Microscopy & Microanalysis Re- search Facility at the Centre for Microscopy and Microanalysis (CMM), The University of Queensland for the facilities and tech- nical assistance. The authors are very grateful to ARC Discovery Project for funding support (No. DP180102454 )

σHall −Petch = k Hall −Petch d −0 . 5 (4)

where k Hall −Petch is the material constant (0.04 MPa m 1/2 for Al [94] ) and d is the grain size in metre. Substituting the grain sizes of

## 2 μm for the AB sample and 60 μm for the T6-treated sample into

Eq. (4) obtained the grain boundary strengthening difference of ~24 MPa between these two alloys, which is close to the difference of ~28 MPa in yield strength between these two samples as shown in Table 2 . The drastic grain growth during solid solution treat- ment of the TI-2024 alloy was presumably attributed to energy minimisation by the elimination of the high energy grain bound- aries, which is commonly observed during heat-treatment of met- als with ﬁne-grained microstructures [ 95 , 96 ]. This result demon- strates that the standard T6 heat-treatment, which is designed for conventional wrought 2024 alloy [7] , may not be optimal for the SLMed TI-2024 alloy. To unravel the optimal heat-treatment route to achieve the peak precipitation hardening in the TI-2024 alloy without causing grain coarsening, more detailed investigation will be carried out in the future.

Supplementary materials

Supplementary material associated with this article can be found, in the online version, at doi: 10.1016/j.actamat.2020.06.026 .

References

[1] T. DebRoy , H.L. Wei , J.S. Zuback , T. Mukherjee , J.W. Elmer , J.O. Milewski ,

A .M. Beese , A . Wilson-Heid , A . De W. Zhang , Additive manufacturing of metal- lic components – Process, structure and properties, Prog. Mater. Sci. 92 (2018) 112–224 . [2] D. Zhang , S. Sun , D. Qiu , M.A. Gibson , M.S. Dargusch , M. Brandt , M. Qian ,

M. Easton , Metal alloys for fusion-based additive manufacturing, Adv. Eng. Mater. 20 (2018) 1700952 . [3] I. Todd , No more tears for metal 3D printing, Nature 549 (2017) 342–343 . [4] J. Suryawanshi , K.G. Prashanth , S. Scudino , J. Eckert , O. Prakash , U. Ramamurty ,

Simultaneous enhancements of strength and toughness in an Al-12Si alloy syn- thesized using selective laser melting, Acta Mater. 115 (2016) 285–294 . [5] M.J. Bermingham , D.H. StJohn , J. Krynen , S. Tedman-Jones , M.S. Dargusch , Pro-

moting the columnar to equiaxed transition and grain reﬁnement of titanium alloys during additive manufacturing, Acta Mater. 168 (2019) 261–274 . [6] N.T. Aboulkhair , M. Simonelli , L. Parry , I. Ashcroft , C. Tuck , R. Hague , 3D print-

## 6. Conclusion

ing of Aluminium alloys: additive Manufacturing of Aluminium alloys using selective laser melting, Prog. Mater. Sci. 106 (2019) 100578 . [7] J.R. Davis , ASM Speciality Handbook – Aluminium and Aluminium Alloys, ASM

The present work veriﬁes that inoculation treatment of the 2024 Al alloy with Ti nanoparticles dramatically increased the SLM-processability of this alloy, completely eliminated the hot- tearing cracks, and improved the mechanical properties through ef- fectively converting the coarse columnar grains into ﬁne equiaxed grains. Based on the results, following conclusions can be made:

International, Material Park, OH, 1993 . [8] A.B. Spierings , K. Dawson , T. Heeling , P.J. Uggowitzer , R. Schäublin , F. Palm ,

K. Wegener , Microstructural features of Sc- and Zr-modiﬁed Al-Mg alloys pro- cessed by selective laser melting, Mater. Des. 115 (2017) 52–63 . [9] K. Schmidtke , F. Palm , A. Hawkins , C. Emmelmann , Process and mechanical

properties: applicability of a scandium modiﬁed Al-alloy for laser additive manufacturing, Phys. Procedia 12 (2011) 369–374 . [10] Q. Jia , P. Rometsch , S. Cao , K. Zhang , X.H. Wu , Towards a high strength alu-

minium alloy development methodology for selective laser melting, Mater. Des. 174 (2019) 107775 . [11] Q. Jia , P. Rometsch , P. Kürnsteiner , Q. Chao , A. Huang , M. Weyland , L. Bourgeois ,

(i) Metastable L1 2 -Al 3 Ti is an effective grain reﬁner for Al alloys

due to its small lattice disregistry with α-Al. The L1 2 -Al 3 Ti nu- cleant and Al solid obey the typical cube-cube orientation rela- tionship with a fully coherent interface. (ii) Addition of Ti nanoparticles into 2024 Al alloy feedstock

X.H. Wu , Selective laser melting of a high strength AlMnSc alloy: alloy design and strengthening mechanisms, Acta Mater. 171 (2019) 108–118 . [12] N. Kaufmann , M. Imran , T.M. Wischeropp , C. Emmelmann , S. Siddique ,

F. Walther , Inﬂuence of Process Parameters on the Quality of Aluminium Al- loy EN AW 7075 Using Selective Laser Melting (SLM), Phys. Procedia 83 (2016) 918–926 . [13] Watt, B.A.F.a.D.K.L.a.T., Comparison of Alsi10mg and Al 6061 Processed through

powder led to in-situ formation of the metastable L1 2 -Al 3 Ti nanoparticles due to the fast cooling during SLM, which effec- tively promoted the heterogeneous nucleation of α-Al, leading to substantial grain reﬁnement. (iii) Compared with the coarse columnar microstructure in the

Dmls},. 2014. [14] H. Zhang , H.H. Zhu , T. Qi , Z.H. Hu , X.Y. Zeng , Selective laser melting of high

strength Al–Cu–Mg alloys: processing, microstructure and mechanical proper- ties, Mat. Sci. Eng. A 656 (2016) 47–54 . [15] Q.Y. Tan , Y.G. Liu , Z.Q. Fan , Y. Yin , M.X. Zhang , Effect of processing parameters

SLMed 2024 alloy, the equiaxed, ﬁne-grained microstructure in the Ti-inoculated TI-2024 alloy exhibited a much higher hot- tearing resistance during solidiﬁcation. Thus, inoculation treat- ment with 0.7wt% Ti nanoparticles enabled to fabricate crack- free 2024 alloy in a broad SLM processing window. The for- mation of the equiaxed ﬁne-grained microstructure also effec- tively eliminated the property anisotropy and simultaneously increased both strength and ductility of the SLMed TI-2024 al- loy. (iv) A conventional T6 heat-treatment of the SLMed TI-2024 alloy

on the densiﬁcation behaviour of selective laser melted 2024 alloy, J. Mater. Sci. Technol. (2020) in press . [16] N.J. Harrison , I. Todd , K. Mumtaz , Reduction of micro-cracking in nickel super-

alloys processed by Selective Laser Melting: a fundamental alloy design ap- proach, Acta Mater. 94 (2015) 59–68 . [17] N. Coniglio , C.E. Cross , Initiation and growth mechanisms for weld solidiﬁca-

tion cracking, Int. Mater. Rev. 58 (2013) 375–397 . [18] S. Naﬁsi , R. Ghomashchi , Semi-Solid Processing of Aluminum Alloys (2016) . [19] C.M. Gourlay , A.K. Dahle , Dilatant shear bands in solidifying metals, Nature 445

(2007) 70–73 . [20] L.X. Xi , H. Zhang , P. Wang , H.C. Li , K.G. Prashanth , K.J. Lin , I. Kaban ,

D.D. Gu , Comparative investigation of microstructure, mechanical properties and strengthening mechanisms of Al-12Si/TiB2 fabricated by selective laser melting and hot pressing, Ceram. Int. 44 (2018) 17635–17642 . [21] J.H. Martin , B.D. Yahata , J.M. Hundley , J.A. Mayer , T.A. Schaedler , T.M. Pollock ,

further improved its balance of the strength and ductility due to the formation of homogeneously distributed Al 7 Cu 2 Fe disper- soids and a large fraction of S-type precipitates, which gener- ated signiﬁcant precipitation hardening effect. The T6-treated TI-2024 alloy exhibited a yield strength of ~286 MPa, a ten- sile strength of ~432 MPa and elongation around 10%, which is comparable to the conventionally fabricated wrought 2xxx se- ries Al alloys.

3D printing of high-strength aluminium alloys, Nature 549 (2017) 365–369 . [22] H. Zhang , H.H. Zhu , X.J. Nie , J. Yin , Z.H. Hu , X.Y. Zeng , Effect of Zirconium

addition on crack, microstructure and mechanical behavior of selective laser melted Al-Cu-Mg alloy, Scripta Mater. 134 (2017) 6–10 . [23] X. Nie , H. Zhang , H.H. Zhu , Z.H. Hu , Y. Qi , X.Y. Zeng , On the role of Zr content

into Portevin-Le Chatelier (PLC) effect of selective laser melted high strength Al-Cu-Mg-Mn alloy, Mater. Lett. 248 (2019) 5–7 .

## Page 15

Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16 15

[24] X. Nie , H. Zhang , H. Zhu , Z. Hu , L. Ke , X. Zeng , Effect of Zr content on

[55] Z.Y. Zhao , P.K. Bai , R.D.K. Misra , M.Y. Dong , R.G. Guan , Y.J. Li , J.X. Zhang , L. Tan ,

formability, microstructure and mechanical properties of selective laser melted Zr modiﬁed Al-4.24Cu-1.97Mg-0.56Mn alloys, J. Alloys Compd. 764 (2018) 977–986 . [25] C.Gammer Wang , F. Brenne , T. Niendorf , J. Eckert , S. Scudino , A heat treatable

J.F. Guo , T. Ding , W.B. Du , Z.H. Guo , AlSi10Mg alloy nanocomposites rein- forced with aluminum-coated graphene: selective laser melting, interfacial mi- crostructure and property analysis, J. Alloys Compd. 792 (2019) 203–214 . [56] Y.V. Milman , D.B. Miracle , S.I. Chugunova , I.V. Voskoboinik , N.P. Korzhova ,

TiB 2 /Al-3.5Cu-1.5Mg-1Si composite fabricated by selective laser melting: mi- crostructure, heat treatment and mechanical properties, Compos. Part B-Eng. 147 (2018) 162–168 . [26] Q.Y. Tan , J.Q. Zhang , N. Mo , Z.Q. Fan , Y. Yin , M. Bermingham , Y.G. Liu , H. Huang ,

T.N. Legkaya , Y.N. Podrezov , Mechanical behaviour of Al3Ti intermetallic and L12 phases on its basis, Intermetallics 9 (2001) 839–845 . [57] Y.L. Zhao , Z.Q. Yang , Z. Zhang , G.Y. Su , X.L. Ma , Double-peak age strengthening

of cold-worked 2024 aluminum alloy, Acta Mater. 61 (2013) 1624–1638 . [58] R.K.W. Marceau , G. Sha , R. Ferragut , A. Dupasquier , S.P. Ringer , Solute cluster-

M.X. Zhang , A novel method to 3D-print ﬁne-grained AlSi10Mg alloy with isotropic properties via inoculation with LaB6 nanoparticles, Addit. Manuf. 32 (2020) 101034 . [27] M. Easton , D. StJohn , Grain reﬁnement of aluminum alloys: part I. the nucleant

ing in Al–Cu–Mg alloys during the early stages of elevated temperature ageing, Acta Mater. 58 (2010) 4 923–4 939 . [59] A.K. Gupta , P. Gaunt , M.C. Chaturvedi , The crystallography and morphology

and solute paradigms—A review of the literature, Metall. Mater. Trans. A 30 (1999) 1613–1623 . [28] D. Zhang , D. Qiu , M.A. Gibson , Y.F. Zheng , H.L. Fraser , D.H. StJohn , M. Easton ,

of the S’-phase precipitate in an Al(CuMg) alloy, Philos. Mag. A 55 (1987) 375–387 . [60] A. Charai , T. Walther , C. Alfonso , A.M. Zahra , C.Y. Zahra , Coexistence of clusters,

GPB zones, S ′′ -, S ′ - and S-phases in an Al–0.9% Cu–1.4% Mg alloy, Acta Mater.. 48 (20 0 0) 2751–2764 . [61] Z.Q. Feng , Y.Q. Yang , B. Huang , X. Luo , M.H. Li , Y.X. Chen , M. Han , M.S. Fu ,

Additive manufacturing of ultraﬁne-grained high-strength titanium alloys, Na- ture 576 (2019) 91–95 . [29] P. Barriobero-Vila , J. Gussone , A. Stark , N. Schell , J. Haubrich , G. Requena , Peri-

tectic titanium alloys for 3D printing, Nat. Commun. 9 (2018) 3426 . [30] D.H. StJohn , S.D. McDonald , M.J. Bermingham , S. Mereddy , A. Prasad , M. Dar-

J.G. Ru , HRTEM and HAADF-STEM tomography investigation of the heteroge- neously formed S (Al2CuMg) precipitates in Al–Cu–Mg alloy, Philos. Mag. 93 (2013) 1843–1858 . [62] S.C. Wang , M.J. Starink , Two types of S phase precipitates in Al–Cu–Mg alloys,

gusch , The challenges associated with the formation of equiaxed grains during additive manufacturing of titanium alloys, Key Eng. Mater. 770 (2018) 155–164 . [31] X.P. Li , G. Ji , Z. Chen , A. Addad , Y. Wu , H.W. Wang , J. Vleugels , J. Van Humbeeck ,

Acta Mater. 55 (2007) 933–941 . [63] M.J. Styles , C.R. Hutchinson , Y. Chen , A. Deschamps , T.J. Bastow , The coexis-

J.P. Kruth , Selective laser melting of nano-TiB2 decorated AlSi10Mg alloy with high fracture strength and ductility, Acta Mater. 129 (2017) 183–193 . [32] H. Hu , M.Q. Zhao , X.Z. Wu , Z.H. Jia , R. Wang , W.G. Li , Q. Liu , The structural sta-

tence of two S (Al2CuMg) phases in Al–Cu–Mg alloys, Acta Mater. 60 (2012) 6940–6951 . [64] Y.A. Bagaryatsky , Structural changes on aging Al–Cu–Mg alloys, Dokl Akad SSSR

bility, mechanical properties and stacking fault energy of Al3Zr precipitates in Al-Cu-Zr alloys: HRTEM observations and ﬁrst-principles calculations, J. Alloys Compd 681 (2016) 96–108 . [33] B. Kaveendran , G.S. Wang , L.J. Huang , L. Geng , H.X. Peng , In situ

87 (1952) 397–559 . [65] S.C. Wang , M.J. Starink , The assessment of GPB2/S ′ ′ structures in Al–Cu–Mg

alloys, Mater. Sci. Eng. A 386 (2004) 156–163 . [66] W. Reschetnik , J.P. Brüggemann , M.E. Aydinöz , O. Grydin , K.P. Hoyer ,

(Al 3 Zr + Al 2 O 3np )/2024Al metal matrix composite with novel reinforcement dis- tributions fabricated by reaction hot pressing, J. Alloys Compd. 581 (2013) 16–22 . [34] A . Morozova , A . Mogucheva , D. Bukin , O. Lukianova , N. Korotkova , N. Belov ,

G. Kullmer , H.A. Richard , Fatigue crack growth behavior and mechanical prop- erties of additively processed EN AW-7075 aluminium alloy, Procedia Struct. Integrity 2 (2016) 3040–3048 . [67] H. Jiang , Q.C. Zhang , X.D. Chen , Z.J. Chen , Z.Y. Jiang , X.P. Wu , J.H. Fan , Three

R. Kaibyshev , Effect of Si and Zr on the Microstructure and Properties of Al-Fe-Si-Zr Alloys, Metals (Basel) 7 (2017) 495 . [35] Z. Fan , Y. Wang , Y. Zhang , T. Qin , X.R. Zhou , G.E. Thompson , T. Pennycook ,

types of Portevin–Le Chatelier effects: experiment and modelling, Acta Mater. 55 (2007) 2219–2228 . [68] H. Huh , J. Lim , S.H. Park , High speed tensile test of steel sheets for the stress-s-

T. Hashimoto , Grain reﬁning mechanism in the Al/Al–Ti–B system, Acta Mater. 84 (2015) 292–304 . [36] M.X. Zhang , P.M. Kelly , M.A. Easton , J.A. Taylor , Crystallographic study of grain

train curve at the intermediate strain rate, Int. J. Automot. Technol. 10 (2009) 195–204 . [69] C.Q. Li , D.K. Xu , B.J. Wang , L.Y. Sheng , E.H. Han , Suppressing Effect of Heat

reﬁnement in aluminum alloys using the edge-to-edge matching model, Acta Mater. 53 (2005) 1427–1438 . [37] F. Wang , Z.L. Liu , D. Qiu , J.A. Taylor , M. Easton , M.X. Zhang , Revisiting the role

Treatment on the Portevin–Le Chatelier Phenomenon of Mg–4%Li–6%Zn–1.2%Y Alloy, J. Mater. Sci. Technol. 32 (2016) 1232–1238 . [70] L. Girelli , M. Tocci , M. Gelﬁ, A. Pola , Study of heat treatment parameters for ad-

of peritectics in grain reﬁnement of Al alloys, Acta Mater. 61 (2013) 360–370 . [38] M.N. Patel , D. Qiu , G. Wang , M.A. Gibson , A. Prasad , D.H. StJohn , M.A. Easton ,

ditively manufactured AlSi10Mg in comparison with corresponding cast alloy, Mater. Sci. Eng. A 739 (2019) 317–328 . [71] L.F. Wang , J. Sun , X.L. Yu , Y. Shi , X.G. Zhu , L.Y. Cheng , H.H. Liang , B. Yan ,

Understanding the reﬁnement of grains in laser surface remelted Al–Cu alloys, Scripta Mater. 178 (2020) 447–451 . [39] C. Giacovazzo , H.L. Monaco , G. Artioli , D. Viterbo , G. Ferraris , C. Giacovazzo ,

L.J. Guo , Enhancement in mechanical properties of selectively laser-melted AlSi10Mg aluminum alloys by T6-like heat treatment, Mater. Sci. Eng. A 734 (2018) 299–310 . [72] M. Tang , P.C. Pistorius , Anisotropic Mechanical Behavior of AlSi10Mg Parts Pro-

Fundamentals of Crystallography, Oxford University Press, 2002 . [40] D. Turnbull , B. Vonnegut , Nucleation Catalysis, Ind. Eng. Chem. 44 (1952)

1292–1298 . [41] Y. Wang , C.M. Fang , L. Zhou , T. Hashimoto , X. Zhou , Q.M. Ramasse , Z. Fan ,

duced by Selective Laser Melting, JOM 69 (2017) 516–522 . [73] , Material Data sheet: EOS Aluminium AlSi10Mg for EOSINT M 270, EOS, 2014 . [74] R. Casati , M. Hamidi Nasab , M. Coduri , V. Tirelli , M. Vedani , Effects of Platform

Mechanism for Zr poisoning of Al-Ti-B based grain reﬁners, Acta Mater. 164 (2019) 428–439 . [42] P.S. Mohanty , J.E. Gruzleski , Mechanism of grain reﬁnement in aluminium, Acta

Pre-Heating and Thermal-Treatment Strategies on Properties of AlSi10Mg Alloy Processed by Selective Laser Melting, Metals (Basel) 8 (2018) 954 . [75] K. Kempen , L. Thijs , J. Van Humbeeck , J.P. Kruth , Mechanical Properties of

Metall. Mater. 43 (1995) 2001–2012 . [43] L. Arnberg , L. Bäckerud , H. Klang , Intermetallic particles in Al–Ti–B–type mas-

ter alloys for grain reﬁnement of aluminium, Met. Technol. 9 (1982) 7–13 . [44] K.F. Kobayashi , P.H. Shingu , S. Hashimoto , Nucleation of aluminium by Al3Ti in

AlSi10Mg Produced by Selective Laser Melting, Phys. Procedia 39 (2012) 439–446 . [76] N. Read , W. Wang , K. Essa , M.M. Attallah , Selective laser melting of AlSi10Mg

the Al-Ti system, Z. Metallkde 74 (1983) 751–754 . [45] J.Y. Park , I.H. Kim , A.T. Motta , C.J. Ulmer , M.A. Kirk Jr. , E.A. Rayn , P.M. Baldo , Ir-

alloy: process optimisation and mechanical properties development, Mater. Des. 65 (2015) 417–424 . [77] M.C.H. Karg , B. Ahuja , S. Wiesenmayer , S.V. Kuryntsev , M. Schmidt , Effects of

radiation-induced disordering and amorphization of Al3Ti-based intermetallic compounds, J. Nucl. Mater. 467 (2015) 601–606 . [46] A. Majumdar , B.C. Muddle , Microstructure in rapidly solidiﬁed Al-Ti alloys,

process conditions on the mechanical behavior of aluminium wrought alloy EN AW-2219 (AlCu6Mn) additively manufactured by laser beam melting in pow- der bed, Micromachines (Basel) 8 (2017) 23–34 . [78] W. Winegard , B. Chalmers , Supercooling and dendritic freezing in alloys, Trans.

Mater. Sci. Eng. A 169 (1993) 135–147 . [47] P. Villars , L. Calvert , W. Pearson , Pearson’s Handbook of Crystallographic Data

For Intermetallic Phases, American Society for Metals, 1985 . [48] M.X. Zhang , P.M. Kelly , Crystallographic features of phase transformations in

ASM 46 (1954) 1214–1224 . [79] D.H. StJohn , Q. Ma , M. Easton , P. Cao , The Interdependence Theory: the re-

solids, Prog. Mater. Sci. 54 (2009) 1101–1170 . [49] M.X. Zhang , P.M. Kelly , Edge-to-edge matching model for predicting orien-

lationship between grain formation and nucleant selection, Acta Mater. 59 (2011) 4 907–4 921 . [80] Y.J. Xu , D. Casari , R. Mathiesen , Y.J. Li , Revealing the heterogeneous nucleation

tation relationships and habit planes—The improvements, Scripta Mater 52 (2005) 963–968 . [50] S. Serrano-Zabaleta , Á. Larrea , Calculation of the Orientation Relationships of

behavior of equiaxed grains of inoculated Al alloys during directional solidiﬁ- cation, Acta Mater. 149 (2018) 312–315 . [81] S. Griﬃths , M.D. Rossel , J. Croteau , N.Q. Vo , D.C. Dunand , C. Leinenbach , Ef-

Directionally Solidiﬁed Eutectic Ceramics by a Modiﬁed Coincidence of Recip- rocal Lattice Points Model (CRLP), J. Am. Ceram. Soc. 99 (2016) 1015–1022 . [51] J. Braun , M. Ellner , B. Predel , Splmat-Cooling-Untersuchungen im Binären Sys-

fect of laser rescanning on the grain microstructure of a selective laser melted Al-Mg-Zr alloy, Mater. Charact. 143 (2018) 34–42 . [82] W.E. Frazier , Metal Additive Manufacturing: a Review, J. Mater. Eng. Perform.

tem Ti-Al, Z. Metallkde 85 (1994) 855–862 . [52] S.C. Wang , M.J. Starink , Precipitates and intermetallic phases in precipitation

hardening Al–Cu–Mg–(Li) based alloys, Int. Mater. Rev. 50 (2005) 193–215 . [53] S. Pannaray , S. Wisutmethangoon , T. Plookphol , J. Wannasin , Microstructure

23 (2014) 1917–1928 . [83] A. Prasad , L. Yuan , P. Lee , M. Patel , D. Qiu , M. Easton , D.H. StJohn , Towards un-

Evolution during Solution Heat Treatment of Semisolid Cast 2024 Aluminum Alloy, Adv. Mater. Res. 339 (2011) 714–717 . [54] L. Thijs , K. Kempen , J.P. Kruth , J. Van Humbeeck , Fine-structured aluminium

derstanding grain nucleation under Additive Manufacturing solidiﬁcation con- ditions, Acta Mater.. (2020) in press . [84] X. Zhao , D. Gu , C. Ma , L. Xi , H. Zhang , Microstructure characteristics and its

products with controllable texture by selective laser melting of pre-alloyed AlSi10Mg powder, Acta Mater. 61 (2013) 1809–1819 .

formation mechanism of selective laser melting SiC reinforced Al-based com- posites, Vacuum 160 (2019) 189–196 .

## Page 16

16 Q. Tan, J. Zhang and Q. Sun et al. / Acta Materialia 196 (2020) 1–16

[85] A .L. Greer , A .M. Bunn , A . Tronche , P.V. Evans , D.J. Bristow , Modelling of in-

[91] J.Y. He , H. Wang , H.L. Huang , X.D. Xu , M.W. Chen , Y. Wu , X.J. Liu , T.G. Nieh ,

oculation of metallic melts: application to grain reﬁnement of aluminium by Al–Ti–B, Acta Mater. 48 (20 0 0) 2823–2835 . [86] T. Soysal , S. Kou , A simple test for assessing solidiﬁcation cracking suscepti-

K. An , Z.P. Lu , A precipitation-hardened high-entropy alloy with outstanding tensile properties, Acta Mater. 102 (2016) 187–196 . [92] W.J. Poole , J.D. Embury , D.J. Lloyd , Work hardening in aluminium alloys, in:

bility and checking validity of susceptibility prediction, Acta Mater. 143 (2018) 181–197 . [87] M. Easton , H. Wang , J. Grandﬁeld , D.H. StJohn , E. Sweet , An analysis of the

R. Lumley (Ed.), Fundamentals of Aluminium Metallurgy, Woodhead Publish- ing, 2011, pp. 307–344 . [93] J. Taylor , Iron-containing intermetallic phases in Al-Si based casting alloys, Pro-

effect of grain reﬁnement on the hot tearing of aluminium alloys, in: Proceed- ings of the 9th International Conference on Aluminium Alloys, 2004 . [88] J.A . Spittle , A .A . Cushway , Inﬂuences of superheat and grain structure on

cedia Mater. Sci. 1 (2012) 19–33 . [94] N. Hansen , Hall–Petch relation and boundary strengthening, Scripta Mater 51

(2004) 801–806 . [95] Z.P. Tong , X.D. Ren , J.F. Jiao , W.F. Zhou , Y.P. Ren , Y.X. Ye , E.A. Larson , J.Y. Gu ,

hot-tearing susceptibilities of AI-Cu alloy castings, Met. Technol. 10 (1983) 6–13 . [89] Z. Tang , F. Vollertsen , Inﬂuence of grain reﬁnement on hot cracking in laser

Laser additive manufacturing of FeCrCoMnNi high-entropy alloy: effect of heat treatment on microstructure, residual stress and mechanical property, J. Alloys Compd 785 (2019) 1144–1159 . [96] A. Dhal , S.K. Panigrahi , M.S. Shunmugam , Precipitation phenomena, thermal

welding of aluminum, Weld. World 58 (2014) 355–366 . [90] Y. Ali , D. Qiu , B. Jiang , F.S. Pan , M.X. Zhang , Current research progress in grain

reﬁnement of cast magnesium alloys: a review article, J. Alloys Compd 619 (2015) 639–651 .

stability and grain growth kinetics in an ultra-ﬁne grained Al 2014 alloy after annealing treatment, J. Alloys Compd. 649 (2015) 229–238 .