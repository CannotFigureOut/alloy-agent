## Page 1

Accepted Manuscript

A review on forming techniques for manufacturing lightweight complex—shaped aluminium panel components

Kailun Zheng, Denis J. Politis, Liliang Wang, Jianguo Lin

PII: S2588-8404(18)30012-X

DOI: 10.1016/j.ijlmm.2018.03.006

Reference: IJLMM 8

To appear in: International Journal of Lightweight Materials and Manufacture

Received Date: 6 February 2018

Revised Date:

## 26 March 2018

Accepted Date: 27 March 2018

Please cite this article as: K. Zheng, D.J. Politis, L. Wang, J. Lin, A review on forming techniques for manufacturing lightweight complex—shaped aluminium panel components, International Journal of Lightweight Materials and Manufacture (2018), doi: 10.1016/j.ijlmm.2018.03.006.

This is a PDF file of an unedited manuscript that has been accepted for publication. As a service to our customers we are providing this early version of the manuscript. The manuscript will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final form. Please note that during the production process errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

## Page 2

ACCEPTED MANUSCRIPT

A review on forming techniques for manufacturing lightweight complex—shaped

aluminium panel components

Kailun Zhenga, Denis J. Politisa,*, Liliang Wanga, Jianguo Lina

a) Department of Mechanical Engineering, Imperial College London, Exhibition Road, London SW7 2AZ, UK

MANUSCRIPT ACCEPTED

Abstract

Aluminium alloys are being increasingly utilised in the automotive and aerospace industries to reduce the

weight of vehicles. Extensive research has been conducted to overcome the poor ductility of aluminium alloys at

room temperature and improve formability of the materials, to enable complex-shaped panel components to be

manufactured. To this end, this paper contains a comprehensive review of widely used forming processes for

aluminium alloys, under cold, warm and hot forming conditions, and the material characteristics and equipment

used for each process. Based on a detailed analysis from the view of industrial requirements, recent progress in

experimentation techniques are reviewed addressing the limitations and improvements of specific forming

processes. Furthermore, material modelling methods at both cold and elevated temperature forming conditions

have been presented. In addition, finite element (FE) simulations with the implementation of material models

are discussed. This review article intends to provide a systematic guide for process designers to choose the most

appropriate sheet forming technique for specific industrial applications.

Keywords: Aluminium alloys, forming, complex-shaped, panel components, modelling

Corresponding author: Denis J. Politis, denis.politis06@imperial.ac.uk

## Page 3

ACCEPTED MANUSCRIPT

A review on forming techniques for manufacturing lightweight complex—shaped

aluminium panel components

Abstract

MANUSCRIPT ACCEPTED

Aluminium alloys are being increasingly utilised in the automotive and aerospace industries to reduce the

weight of vehicles. Extensive research has been conducted to overcome the poor ductility of aluminium alloys at

room temperature and improve formability of the materials, to enable complex-shaped panel components to be

manufactured. To this end, this paper contains a comprehensive review of widely used forming processes for

aluminium alloys, under cold, warm and hot forming conditions, and the material characteristics and equipment

used for each process. Based on a detailed analysis from the view of industrial requirements, recent progress in

experimentation techniques are reviewed addressing the limitations and improvements of specific forming

processes. Furthermore, material modelling methods at both cold and elevated temperature forming conditions

have been presented. In addition, finite element (FE) simulations with the implementation of material models

are discussed. This review article intends to provide a systematic guide for process designers to choose the most

appropriate sheet forming technique for specific industrial applications.

Keywords: Aluminium alloys, forming, complex-shaped, panel components, modelling

## Page 4

ACCEPTED MANUSCRIPT

Contents

Abstract................................................................................................................................................................... 1

- Introduction ........................................................................................................................................................ 4

- Lightweight aluminium alloys and forming techniques ..................................................................................... 5

MANUSCRIPT ACCEPTED

2.1 Lightweight aluminium alloys ...................................................................................................................... 5

2.1.1 Applications in automotive and aerospace industries ................................................................................ 5

2.1.2 Characteristics and comparisons ................................................................................................................ 6

2.2 Review of sheet metal forming techniques ................................................................................................... 7

2.2.1 Cold forming .......................................................................................................................................... 8

2.2.1.1 Cold stamping ................................................................................................................................. 8

2.2.1.2 Cryogenic forming .......................................................................................................................... 9

2.2.1.3 Sheet hydroforming ...................................................................................................................... 10

2.2.1.4 Incremental sheet forming ............................................................................................................ 12

2.2.2 Elevated forming techniques ............................................................................................................... 13

• 2.2.2.1 Warm stamping ................................................................................................................... 14

- Recent progress of experimentation ................................................................................................................. 20

3.1 Warm stamping ........................................................................................................................................... 20

3.1.1 Raw material candidates ...................................................................................................................... 20

3.1.2 Process variables .................................................................................................................................. 22

3.1.2.1 Heating .......................................................................................................................................... 22

3.1.2.2 Forming ........................................................................................................................................ 23

3.2 Warm sheet hydroforming .......................................................................................................................... 24

3.3 Hot gas forming .......................................................................................................................................... 24

3.3.1 Quick plastic forming .......................................................................................................................... 24

3.3.2 Superplastic forming ............................................................................................................................ 25

3.4 Hot stamping ............................................................................................................................................... 26

- Material modelling and numerical simulations ................................................................................................. 34

## Page 5

ACCEPTED MANUSCRIPT

4.1 Cold forming condition ............................................................................................................................... 34

4.1.1 Fundamentals of material model .......................................................................................................... 34

4.1.2 Improvements on material model under cold forming condition ......................................................... 35

4.1.3 Modelling of anisotropic and kinematic hardening ............................................................................. 36

MANUSCRIPT ACCEPTED

4.1.3.1 Anisotropy for earing prediction ................................................................................................... 36

4.1.3.2 Kinematic hardening ..................................................................................................................... 36

4.2 Elevated temperature forming conditions ................................................................................................... 37

4.2.1 Phenomenological models ................................................................................................................... 37

4.2.2 Physical based material model ............................................................................................................. 37

4.3 Unified material model ............................................................................................................................... 38

4.3.1 Hot stamping (HFQ®) .......................................................................................................................... 38

4.3.2 Superplastic forming ............................................................................................................................ 39

4.4 Model application ....................................................................................................................................... 40

4.4.1 Hot stamping ........................................................................................................................................ 40

4.4.2 Superplastic forming ............................................................................................................................ 41

- Conclusions and future research trends ............................................................................................................ 42

References ............................................................................................................................................................ 44

## Page 6

ACCEPTED MANUSCRIPT

## 1. Introduction

The concerns of environmental protection and stringent requirements of greenhouse gas emissions have driven

transportation industries to reduce the weights of their products [1]. Applying lightweight materials, such as

aluminium and magnesium alloys or composites [2], to replace traditional steel raw material candidates [3], has

become an efficient and popular approach to achieve weight targets. In addition, the development of battery

MANUSCRIPT ACCEPTED

electrical vehicles (BEVs) has also required the usage of lightweight materials to compensate for the insufficient

energy density of current batteries and extend the range of BEVs [4]. Among the family of lightweight materials,

aluminium alloys have been extensively used in the automotive and aircraft body structures [5], due to the

advantages of low density, high strength to weight ratio, good corrosion resistance and relatively low cost

compared with composites [6].

For automobile applications, the manufacture of panel components has been the subject of significant research

as they occupy a large proportion of the mass of body structures, as shown in Fig. 1(a) [7]. Previous usage of

high strength aluminium alloys has been restricted by the poor ductility at room temperature. Recently, the rapid

development of forming techniques has also contributed to the manufacture of complex-shaped high strength

aluminium alloy panel components, resulting in their applications being significantly extended [8]. Body in

white structures have been manufactured from aluminium alloys in some luxury vehicles, such as Jaguar Land

Rover and Audi [9]. An overall summary and evaluation of recent progress of forming techniques driven by

industrial demands is currently lacking.

This paper provides a systematic and comprehensive review of the forming techniques used to form complex-

shaped aluminium alloy panel components. Material characteristics, processing variables, specific equipment

used, and advantages and disadvantages of each forming technique are also presented. Moreover, recent

research progress to address the identified disadvantages, such as new experimentation and theoretical

modelling techniques are also reviewed. Finally, conclusions on the latest state of the art forming processes are

drawn summarising the recommended applications of each forming technique. Finally, through a review of the

literature, the paper aims to provide process designers and researchers a guide to selecting appropriate forming

techniques and processing parameters and also identify the trends of future scientific research.

Figure 1. Applications of aluminium alloy panel structures in an automobile and aircraft: (a) Audi TT coupé [7]

and (b) Airbus 380 [10]

## Page 7

ACCEPTED MANUSCRIPT

## 2. Lightweight aluminium alloys and forming techniques

### 2.1 Lightweight aluminium alloys

Wrought aluminium alloys are the most widely used raw material candidates for panel structures. Nowadays,

non-heat treatable AA5xxx, and heat treatable AA6xxx, AA7xxx and AA2xxx, are popular candidates for

MANUSCRIPT ACCEPTED

automotive and aircraft industries. This section briefly reviews the current applications of these alloys and their

characteristics and properties, enhancing the analysis and evaluations of forming these alloys using different

techniques.

#### 2.1.1 Applications in automotive and aerospace industries

Typical applications of different alloys in an automobile are summarised in Table 1. Non-heat treatable

aluminium alloys, such as AA5754 (Al-Mg), are widely used for internal body structures to compensate for the

insufficient strength. The strengthening mechanism of this alloy is strain hardening, normally by cold working

during fabrication, in association with solution hardening. Therefore, AA5xxx sheet components are normally

cold stamped, in the annealed(O), as fabricated (F) or strain hardened (H) conditions with greater ductility. In

comparison, medium or high strength aluminium alloys, AA6xxx and AA7xxx, are potential material candidates

for outer panel structures. These alloys are precipitation hardened, and their strength arises from the typical T6

heat treatment for the automotive industry. However, the current use of high strength alloys, like AA7xxx, is

still limited for automotive vehicles.

In terms of the aircraft industry, AA7xxx and AA2xxx are the main material candidates due to their high

strength and good corrosion resistance. The corrosion resistance property of AA7xxx is poor at T6 condition

with peak strength, which results in such alloys being applied in an over-aged condition, such as T73. Al-Li

alloys were first developed in the 1920s. To date, the third generation Al-Li is believed to be at a mature stage

and capable of being used extensively. Compared with other aircraft alloys, Al-Li alloys exhibit the advantages

of low density, high stiffness and good fatigue resistance, which are widely used in the wing structures of an

aircraft [10].

The applications of a specific alloy are predominantly determined by their mechanical properties. However, it

should be noted that, the work-ability of an alloy can also determine its application. For example, the extensive

usage of AA5xxx aluminium alloys results from such alloys being soft and easily formable. For high strength

aluminium alloys, which have similar strength levels to conventional mild steel, the ductility is poor at room

temperature which results in these alloys being unable to sustain higher deformations and be manufactured to

complex-shaped components. The corresponding applications are restricted, and advanced forming techniques

are required.

## Page 8

ACCEPTED MANUSCRIPT

Table 1. Lightweight properties and applications of typical aluminium alloys in automotive and aircraft

industries

Industry Alloy grade Main chemical composition

Density (kg/m3)

Strength/Density

Applications

(Pa/(kg.m-3))

MANUSCRIPT ACCEPTED

Automotive AA5052 Al-Mg 2680 72000 Interior panels and components, truck bumpers and body

panels [11] AA5754 2670 86000 Inner body panels, splash guards, heat shields, air cleaner trays

and covers, structural and weldable parts, load

floor [11] AA6016-T4 Al-Mg-Si 2700 81500 Outer panels and

structural sheets

(Europe) [12] AA6111-T4 2710 103000 [13] Outer and inner panels

|  | AA7020-T6 | Al-Zn-Mg | 2780 | 127000 [14] | Potential |  | applications |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | for A | pillar | and | B pillar |
| Aircraft | AA7055- | Al-Zn-Mg | 2860 | 222000 | Case | of | fuselage | [17] |
|  | AA7075-T73 |  | 2810 | 180000 | Upper |  | wing | skins, |

stringers and horizontal/vertical

stabilizers AA2024-T3 Al-Cu-Mg 2780 1740000 Upper wing structure

[17] AA2199-T8 Al-Cu-Li 2640 152000 Fuselage and lower wing structure [18]

#### 2.1.2 Characteristics and comparisons

Essentially, the differences of mechanical properties of different alloys arises from the addition of alloying

elements. As each element has a different solute ability within the aluminium matrix, the type, quantity and

combination of alloying elements results in variations in microstructure and mechanical properties. For instance,

AA2xxx alloys have lower fracture toughness than those of AA7xxx with similar yield strength level, as larger

sizes of inter-metallic compounds exist in the AA2xxx alloys. To improve the fracture toughness, the levels of

iron, silicon or copper can be reduced to avoid the formation of large and brittle compounds. Table 2

summarises the main compositions of typical wrought aluminium alloys in literature considering the slight

difference in element percentage of different commercial aluminium alloy supplier. Although various alloys

have been commercialised, this paper only focuses on commonly and widely used materials for automotive and

aircraft industries. Progress made to develop novel aluminium alloy grades with new additional elements, and

corresponding metallurgy are not taken into account.

## Page 9

ACCEPTED MANUSCRIPT

Table 2. Main chemical compositions of some aluminium alloys (wt%)

AA5754

Mg Mn Fe Si Cu Ni Ti Zn Al 3.0 0.24 0.26 0.03 0.02 <0.01 <0.01 <0.01 Bal AA2024

[19]

Cu Mg Mn Si Fe Zn Ti Cr Al 4.5 1.5 0.5 0.41 0.40 0.20 0.12 0.07 Bal AA6082

[20]

Si Mg Mn Fe Cu Zn Cr Ti Al 1.05 0.8 0.68 0.26 0.04 0.02 0.01 0.01 Bal AA7075

MANUSCRIPT ACCEPTED

[21]

Zn Mg Cu Fe Cr Si Mn Ti Al 5.4 2.2 1.4 0.22 0.19 0.07 0.04 0.02 Bal

[22]

Fig. 2 summarises the mechanical properties of a series of commonly used aluminium alloys. Compared with

| low | strength | AA5754, |  | AA6082 |  | exhibits |  | significantly | improved |  | strength, | which | makes | this | alloy |  | the preferred |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| grade | in | the automotive |  |  | industry. | In | comparison, |  | AA2024 | and | AA7075 | exhibit | even | greater |  | strength, |  | which |
| enables | them | to be | used |  | in aircraft |  | applications. | In | addition, | for | heat treatable |  | aluminium |  | alloys, | heat | treatment |  |
| temper | is | also a significant |  |  | factor | determining |  | the | application | of | an alloy. | Although |  | the strength |  | of | AA7075 | in |
| T73 | condition | (overaged) |  |  | is | less than | that | in T6 | condition | (peak | age), | the | corrosion | resistance |  |  | property | is |
| improved |  | due to | the | growth |  | of precipitates |  | when | the alloy | is | overaged. | The | large | precipitates |  |  | contribute | to |
| corrosion |  | resistance |  | in the | severe | service |  | environment | of an | aircraft. | For | automobiles, |  | the | service |  | environment |  |
| of | components | is | not | as | severe, | and | hence | aluminium | alloys | are | normally | heat | treated | to | the | peak | strength | to |

meet vehicle safety requirements.

Figure 2. Comparisons of mechanical properties of commonly used alloy and different heat treatment temper

[23][19].

### 2.2 Review of sheet metal forming techniques

To evaluate and enhance the analysis of a specific forming technique, raw material selection, which depends on

alloy grade and heat treatment temper needs to be considered, as the microstructure and mechanical properties

of a material play an intrinsic role on the capability of individual forming techniques. This section briefly

## Page 10

ACCEPTED MANUSCRIPT

reviews the forming techniques and corresponding material characteristics for commonly used commercial

aluminium alloys.

#### 2.2.1 Cold forming

2.2.1.1 Cold stamping

Cold stamping using rigid dies is believed to be the most commonly used forming technique for the manufacture

MANUSCRIPT ACCEPTED

of aluminium alloy components, especially for non-heat treatable AA5xxx. For heat treatable alloys, such as

AA6111 shown in Fig. 3, the ductility in T6 condition is very poor which is not beneficial for producing

complex-shaped structures. To address this disadvantage, W-temper forming [24] or stamping at T4 temper

condition can be used. W-temper refers to the super saturated solid solution state after solution heat treatment

[25]. Alloys in such a state exhibit lower strength but improved ductility, as shown by the dash line in Fig. 3.

However, the strength of W-temper or T4 formed components needs to be increased by additional heat treatment,

to restore the microstructure and mechanical properties of T6 temper. However, springback [26] and quenching-

induced distortions [27] may be experienced during the additional heat treatment, especially for high strength

alloys [28]. The loss of dimensional accuracy from cold stamped aluminium alloys presents difficulties in

component assembly in a mass production setting.

Besides the proper selection of initial blank heat treatment temper to improve draw-ability, multi-stage deep

drawing can also be used to manufacture high aspect ratio components [29]. However, multi-stage deep drawing

is deemed not suitable for automotive components, due to the lower production efficiency and irregular shapes

of automobile parts. Lubrication is another feasible approach to reduce interface friction and enhance the ability

to produce a good quality part [30]. In addition, lubricant enables tool life to be extended by reducing wear [31].

Rao and Wei [32] investigated the lubrication performance of an environmentally-friendly and low cost boric

acid film by comparing conventional commercial solid and liquid lubricants. Higher sheet metal draw-ability

and lower forming forces were found to be the direct benefits that can be achieved. Recently, to remove the

post-cleaning of lubricant operation, surface coating techniques, especially low frictional carbon-based coatings

have been extensively investigated on a laboratory scale [33] [34]. However, for large cold stamped aluminium

alloy parts, lubricants are not indispensable considering the much lower strength of aluminium alloys compared

to steel.

## Page 11

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 3. Characteristics of cold stamping using rigid dies: (a) Stress-strain curves of different alloys and

different tempers [35][36], (b) Springback defect [26] and (c) Shape distortion due to additional heat treatment

[27].

2.2.1.2 Cryogenic forming

Cryogenic forming [37] is motivated by reducing the discontinuous deformation of stamping AA5xxx at room

temperature. The discontinuous deformation is marked by the formation of deformation bands that not only

leave undesirable traces on the surface of panels, but also reduce the ductility of the alloy [38]. The phenomenon

is known as the Portevin-Le Chatelier (PLC) effect [39]. To reduce the negative impact of the PLC effect,

aluminium alloys can be formed at cryogenic temperatures (below room temperature) selectively. Schneider et

al. [40] performed tensile tests at temperatures ranging from 25 °C to -196 °C and strain rates from 1.7 × 10-3 to

6.6 × 10-2 for aircraft alloys. Fig. 4 shows the variations of yield strength, ultimate tensile strength and fraction

elongations at different temperatures. Strength increases with decreasing temperature for all alloy candidates,

while ductility of EN AW-7021 exhibited a drop at -196 °C. Glazer et al. [41] also observed the improved

strength toughness, strain hardening rate and tensile elongation with decreasing temperatures for AA2090-T81.

Welpmann et al. [42] tested the low temperature deformation of Al-Li alloy, AA8090, from room temperature to

-196 °C. Yield strength, uniform strain and elongation to failure were gradually improved as the test

temperatures decreased. Such enhanced properties conclude the potential of forming complex-shaped

components at cryogenic temperatures of aluminium alloys, although the process is more technologically

challenging than elevated temperature forming for automotive industry [11]. Feasibility of cryogenic forming

aerospace alloys still exists considering the smaller volumes and price insensitivity of aerospace components.

Formed sheet metal blanks normally experience at least a tensile deformation in one direction. The mechanism

of cryogenic forming is believed to be associated with the PLC effect caused by Cottrell-atmospheres and

dislocation movements. When the alloy in a W temper is exposed to a cryogenic temperature, the diffusivity of

## Page 12

ACCEPTED MANUSCRIPT

pre-dissolved additional atoms is generally decelerated, which results in the formation of Cottrell-atmospheres

of the same intensity during the same period of time being unlikely. Then, the PLC effect is reduced

correspondingly and the elongation is increased. In terms of the strength, at cryogenic temperatures, the

activation energy is decreased. Consequently, the force required to move a dislocation through the crystal lattice

can be increased. Based on the above discussion, aged conditions with precipitates capable of promoting the

formation of Cottrell-atomospheres, such as T4 or T6, are not ideal states for cryogenic forming processes [40].

MANUSCRIPT ACCEPTED

Figure 4. Characteristics of cryogenic forming, (a) Improved mechanical properties of different alloys and (b)

Substitutional solute atoms at stationary forest dislocations generate Cottrell-atmospheres [40].

2.2.1.3 Sheet hydroforming

Sheet hydroforming is a relatively new sheet metal forming technology originating from the well-established

hydroforming technology, that was first developed in the 1890s [43]. A typical forming method among sheet

hydroforming techniques is hydrodynamic deep drawing, as schematically shown in Fig. 5. Instead of the

conventional deep drawing with a die cavity, oil or other pressurising liquid medium are utilised to press the

sheet metal tightly onto the punch when it is drawn into the die by the rigid punch. In this stage, the friction

between the sheet metal and die is reduced as a result of the liquid medium in the die cavity, which flows out

## Page 13

ACCEPTED MANUSCRIPT

between the upper surface of the die and the sheet metal. This fluid flow results in a lubrication effect that

reduces frictional forces. By this process, the sheet metal can be drawn to a greater depth and drawing ratio (DR)

value of sheet metal can be increased, as shown in Fig. 5(b), and the quality of the part can be improved [62].

Several novel process modifications have been made based on the hydrodynamic deep drawing to increase the

ability of manufacturing complex-shaped components. Nakamura and Nakagawa proposed radial pressure

assisted hydraulic counter pressure deep drawing [44] and reverse redrawing under hydraulic counter pressure

MANUSCRIPT ACCEPTED

with its radial pushing [45] in 1985, which enables the significant increase of draw-ratio. Kolleck and Cherek

[46] proposed an active hydrodynamic deep drawing to form large extensive deep drawn parts. In this process, a

preforming stage is involved prior to hydrodynamic deep drawing. Springback can be reduced and resistance of

denting can be strengthened using such a process.

Blankholding force and liquid pressure are critical process parameters in sheet hydroforming, which determine

the flange wrinkling and tearing [47]. Yossifon and Tirosh [48] developed a fluid assisted blankholder to be

used in conventional deep drawing, which is effective for preventing flange wrinkling. Damborg and Jensen [49]

achieved adjustable blankholding force in the hydrodynamic deep drawing using a closed-loop control system.

However, it was found that the variable blankholding force has little effect on the forming. Double-sided

hydroforming [50] enhances the formability of sheet due to the fluid pressure increasing the hydrostatic pressure

imposed on the sheet. The hydrostatic stress state is able to suppress the void expansion and growth, and thereby

delays the fracture initiation [51]. Chen et al. [52] proved that appropriate liquid pressure can be used for

manufacturing wrinkling-free parts from AA2219 both experimentally and analytically. Besides the above

investigations of process variables for sheet hydroforming, novel contributions have also been made in areas

such as tooling [53] and viscous pressure medium [54], which were not discussed in detail in this section. In

addition, sheet hydroforming can also be integrated with other forming processes, such as stamping [55] and

stretch forming [56].

The advantages of sheet hydroforming can be summarised as follows:

• Friction at the flange can be reduced due to fluid lubrication [57] and Friction retention effect on the

punch is affected [58].

• Draw-ability can be significantly increased [43].

• Reduced surface defects of the formed part due to the liquid pressure medium [59].

• Fewer dies are used thus reducing the tool cost [59].

Despite all the advantages, there are several drawbacks with sheet hydroforming. Compared with conventional

stamping processes, the manufacturing efficiency is low especially for the automotive industry [60] and the

manufacturing cost per part is high. Although sheet hydroforming is mainly used for closed-form revolutionary

components, with shape distortion and springback being eliminated, there is an additional heat treatment process

required to restore the component strength resulting in additional cost. Extensive research has been performed

on sheet hydroforming, resulting in a very mature process that is widely used in industry [61].

## Page 14

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 5. Sheet hydroforming: (a) Comparisons between conventional deep drawing and sheet hydroforming

[43], and (b) Improved draw ratio using sheet hydroforming [62].

2.2.1.4 Incremental sheet forming

Incremental forming was first introduced by Matsubara in Japan in 1993 [63], with an extensive review of

incremental sheet forming developments being reported by Emmens et al. [64]. The process can be sub-divided

into different types according to the tool configurations [65], as shown in Fig. 6. Among them, single point

incremental forming (SPIF) is the most commonly used. During the SPIF process, the blankholder is utilised for

clamping and holding the sheet blank in position. The backing plate supports the sheet and its opening defines

the working area of the single point forming tool. The rotating single point forming tool is utilised to

progressively shape the sheet into a component and its path is generated by a CNC machining centre. During the

forming process, there is no backup die used to support the bottom surface of the deformed sheet [66]. Echrif

and Hrairi [67] reviewed the recent research and progress of incremental sheet forming, mainly on methods and

potential applications. The advantages were summarised as below:

• The SPIF can be executed in a conventional CNC machine, hydraulic press is not required.

• Design changes can be performed efficiently and easily by the programming of CNC machine.

• Parts are produced directly from a CAD file, and no male and female dies are required.

• The forming load is small and formability can be increased.

Given these advantages, the main concerns with this technique are: (1) the production efficiency, which severely

restricts its application for the automotive industry; (2) thinning of the formed sheet and (3) limited geometry

accuracy such as accumulated step change errors and springback. In addition, the surface quality can be another

issue as a result of the tooling component sliding and scratching the sheet surface, although this depends on the

surface quality of tool and forming speed. To address these drawbacks, Araghi et al. [68] proposed a hybrid

process, by combination of the SPIF and stretch forming, which enables a reduced processing time and

improved uniformity of thickness after forming. Lubrication is also an effective approach to address the issue of

surface quality. Jawale et al. studied the effect of lubrication on SPIF from the microstructure point of view [69].

The SEM images from different lubrication states were compared and it was found that there was some

## Page 15

ACCEPTED MANUSCRIPT

influence of lubrication on the surface quality. It was observed that the marks left by the forming tool and the

development of valley like structures along the grain boundaries were the cause for increased surface roughness.

Azevedo et al. [70] tested a series of lubricants of SPIF aluminium 1050 and DP780, and proved that using

lubricant guarantees a better surface finish of SPIF aluminium rather than steel.

MANUSCRIPT ACCEPTED

Figure 6. Schematics of incremental sheet forming with various tooling configuration [65]

#### 2.2.2 Elevated forming techniques

To address the poor ductility of aluminium alloys and increase the ability of manufacturing complex-shaped

components, forming at elevated temperatures becomes a feasible solution. Alloy ductility is increased and

material strength is reduced with increasing forming temperatures. Different elevated temperature forming

techniques, such as warm forming, quick plastic forming, superplastic forming and hot stamping, exist and have

been extensively investigated and used for industrial applications.

Fig. 7 shows the classification map of different elevated forming techniques according to the approximate

temperature and strain rate for reference [75]. For aluminium alloys, elevated temperature forming techniques

can be further divided into warm or hot forming conditions with traditional forming processes classified into

these categories, for example warm hydroforming [57] and incremental forming [71]. Normally, warm forming

refers to forming material at temperatures below the recrystallization temperature [72] and above 0.3 times the

melting temperature (0.3 ) [73]. For hot forming, temperatures are selected to be above the recrystallization

temperature and normally below the solvus temperature. Semi-solid forming [74] is not considered in this

review. This section reviews commonly used elevated forming techniques for aluminium alloys based on the

warm or hot classification criterion.

## Page 16

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Recrystallization

temperature

Figure 7. Classifications of elevated forming techniques [75]

• 2.2.2.1 Warm stamping

Stamping sheet alloys at warm forming condition using conventional rigid dies is the most commonly used

warm forming technique. The process can be either isothermal or non-isothermal depending on the die

temperatures. Fig. 8(a) shows a typical non-isothermal warm forming process with a non-uniform temperature

distribution. In this process, the sheet blank can be heated to elevated temperatures using an external furnace or

hot dies [76]. The punch is cooled using pre-machined water cooling channels. The advantages of this non-

isothermal process are summarised as follows:

- Material ductility and forming limit can be increased at warm forming temperatures, as shown in Figs.

8(c) and 8(d) [77] [78] .

- Springback defect can be reduced compared with cold stamping, resulting in a good dimensional

accuracy of formed part [79].

- Non-uniform temperature distribution contributes to increase draw-ability [80].

- Manufacturing efficiency is high compared with warm hydroforming and warm incremental forming

processes.

However, there also exist some limitations of the warm forming technique, which are briefly listed as follows:

- Warm forming is extensively being researched in a laboratory setting, with no well-known press shops

implementing the process [11].

- Warm forming is believed to be unsuitable for high-strength heat treatable aluminium alloys, since

heating might affect the alloy microstructure and deteriorate post-form strength [81].

- The interfacial friction is increased resulting in high temperature lubricants being required [82].

It should be noted that, lubrication exhibits two opposite effects [83], the positive effect of lubrication is the

reduced tool wear and improved product surface quality, while the negative effect is that the process is

## Page 17

ACCEPTED MANUSCRIPT

unsuitable for mass production. The pre-brushing on the tools and post-cleaning of formed components of

lubricant affect the productivity and makes the process uneconomical.

MANUSCRIPT ACCEPTED

Figure 8. Characteristics of warm stamping using rigid dies: (a) Schematic of non-isothermal warm stamping

[84], (b) Comparisons of cold and warm formed components [85], (c) Improved uniaxial ductility of warm

forming [77] and (d) Improved forming limits of warm forming condition [78]

• Warm sheet hydroforming

The relatively complex die set-up of hydroforming results in a sheet blank that is unable to be heated using an

external furnace and subsequently transferred to cold dies. In order to hydro-form aluminium alloys at elevated

temperatures, the sheet blank is simultaneously heated with forming dies using an external furnace [86] or

heating bands [87]. The punch can be kept cool if blankholders are self-heated [88]. Compared to cold

hydroforming, warm hydroforming utilises the improved formability of aluminium alloys at elevated

temperatures, which is effective for high strength aluminium alloys [89], such as AA6xxx and AA7xxx with

poor ductility at room temperature. There are several key challenges to be addressed for warm hydroforming:

## 1. Forming temperature is dependent on the pressurizing medium sustainable temperature. The

conventional oil medium temperature is below 300 °C.

- An optimal non-isothermal temperature distribution needs to be determined within the tooling [90],

similar to warm forming using rigid dies.

- Warm hydroforming is currently being developed to achieve reduced number of manufacturing steps

and part consolidation [88].

## Page 18

ACCEPTED MANUSCRIPT

• 2.2.2.3 Warm/hot sheet incremental forming

Warm/hot incremental sheet forming is an improvement from conventional incremental sheet forming by

utilisation of a heating device to improve the formability of aluminium alloys. Compared with stamping using

rigid dies, a relative simple set-up of incremental forming enables various kinds of flexible heating methods to

MANUSCRIPT ACCEPTED

be used. Ji and Park [71] selected a heating method of hot air blowers to heat the AZ31 sheet blank. Duflou et al.

[91] used the laser-assisted local heating method for single point incremental forming a TiAl6V4 sheet. The

method is believed to be highly efficient and costly. Fan et al. [92] proposed an electrical heating method to heat

the blank using material resistance and external electrical power. Considering the sheet blank experiences

thickness variations due to plastic deformation during forming, temperature control by adjusting current density

can be challenging. Surface finish and geometrical accuracy are two main problems due to the extreme high

temperature at local areas [93] when using a localised electrical heating method. Ambrogio et al. [94] used a

conduction heating approach for forming the AZ31 sheets. A heater band was mounted at the external surface of

the tools and the blank was indirectly heated using the hot tools. Compared to the local heating approach, this

method lacks energy efficiency. It should be noted that the above heating methods can also be combined to

increase the heating efficiency.

• Hot gas forming

Hot gas forming refers to blanks utilising a pressurised gas medium. From this point of view, hot gas forming

can be further divided into superplastic forming (SPF) which has already been extensively investigated, and

quick plastic forming (QPF) which was developed by General Motors [95], as shown in Fig. 9(a). The major

difference between SPF and QPF is the strain rate and raw material candidate. SPF deforms aluminium alloys at

a strain rate exhibiting maximum ductility, while QPF process aims to deform aluminium alloys at strain rates

significantly greater than those in SPF to reduce the processing time. In addition, SPF requires raw material that

is intrinsically superplastic with fine grains. Generally, SPF is designed to form low volume highly complex-

shaped components, while QPF is designed for producing parts of less complexity but of high productivity.

Table 3 summarises the main differences between QPF and SPF.

Table 3 Comparisons of SPF and QPF processes [96]

Super plastic forming Quick plastic forming

Strain rate/Temperature chosen for

Strain rate/Temperature chosen to maximize productivity consistent with

Process variables

exploiting maximum material

ductility

final quality

Automotive • High volume (tens of 1000s

Aerospace • Low volume (100 panels per

panels per year) • Low price point product

year) • High price points product • Hand rework common for

Market features

(Consumer goods) • Emphasize first time dimensional and surface

dimensional and surface

quality

quality

Low level automation, manual

High level automation, automatic

Manufacturing system

handling Higher investment, lower piece cost Typical panels Moderate shapes (More complex than

handling Low capital, high piece cost

## Page 19

ACCEPTED MANUSCRIPT

Extreme shapes High forming strains-back pressure to

automotive metal stamping) Moderate forming strains-back

limit cavitation Maximum mechanical properties

pressure not required Moderate post-form strength

In terms of SPF, as shown in Fig. 9(b), the blank is heated to a pliable state, 0.5 −0.6 , then pressurised by

gas to deform the sheet blank into the die cavity. The high temperatures allow the alloy to be elongated or

stretched, to a much greater degree without rupture than would be observed in cold or warm forming processes.

MANUSCRIPT ACCEPTED

Furthermore, finer details of the part can be successfully formed, which requires less overall forming force

compared to conventional forming methods. Typical features of SPF can be summarised as follows:

- SPF is an isothermal forming process. Therefore, the whole tooling set-up is normally located within a

furnace to guarantee the blank and die have the same temperature, resulting in difficulties in

automation.

- Extremely large plastic deformation could be observed, which is ideal for forming very complex panel

components, as shown in Fig. 10(a).

- Sheet blank should have fine grains and grain growth rate must be slow during forming, as shown in

Fig. 10(b).

- The productivity of SPF is low.

A number of aluminium alloys have been proved to exhibit superplasticity. Table 4 summarises the process

variables and superplastic features of commercial alloys with superplasticity.

Table 4 Compositions of superplastic aluminium alloys and corresponding superplastic forming conditions [97]

Alloy Composition, wt% SPF temperature

Strain rate

Elongation

(%) 2004 Al-6Cu-0.4Zr 460 ~10-3 800-1200 5083 Al-4.5Mg-0.7Mn-0.1Zr 500-520 ~10-3 ~300 7475 Al-5.7Zn-2.3Mg-1.5Cu-0.2Cr 515 2×10-4 800 8090 Al-2.4Li-1.2Cu-0.7Mg-0.1Zr 530 5×10-4 1000 2090 Al-2.5Cu-2.3Li-0.12Zr 530 ~10-3 500

(°C)

(/s)

Figure 9. Schematics of hot gas forming, (a) Quick plastic forming [95] and (b) Superplastic forming [98].

## Page 20

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 10. Typical features of superplastic forming: (a) Schematic superplastic forming mechanism [99], and (b)

EBSD maps of superplastic forming an Al-Zn alloy [100].

Compared with superplastic forming aluminium alloys, the requirements of alloys used in QPF are not strict.

QPF incorporates much more automation compared to conventional SPF processes for producing dimensionally

accurate components directly from a forming cell. The QPF process is highly optimized around each specific

component to minimize the cycle time and maximize productivity. Although the shape complexity is less than

SPFed components, forming at elevated temperatures still enables poor formability of aluminium sheet materials

to be overcome compared to cold stamping conditions.

• Hot stamping with rigid dies

Recently, to extend the applications of aluminium alloys in the transportation industry, especially the

automotive industry, hot stamping of high-strength heat treatable aluminium alloys at even higher forming

temperatures than conventional warm forming has become feasible and efficient. One of these processes, named

Hot Form and Quench (HFQ®), was proposed by Lin et al. [101], and is believed to be a leading-edge technique

in this area [75]. Fig. 11 illustrates the temperature profile of a blank in the HFQ® process [102]. Initially a

blank is heated to its Solution Heat Treatment (SHT) temperature and soaked for a specific time period to

dissolve the original coarse precipitates and soluble inclusions within the 	-Al matrix and obtain an optimum

microstructure. Then the blank is quickly transferred to the press, stamped and held for a brief period between

## Page 21

ACCEPTED MANUSCRIPT

the cold dies which quench the blank to lower temperatures (normally lower than the artificial ageing

temperature for heat-treatable aluminium alloys). The blank is more ductile at elevated temperatures, and using

cold die quenching can achieve a cooling rate rapid enough to prevent the formation of coarse secondary phase

at grain boundaries and obtain a super saturated solid solution state in the formed part. For heat treatable

aluminium alloys, the hot stamped part can be artificially aged to achieve higher strength to meet the design

requirements of vehicle manufacturers. Beneficial characteristics of HFQ® can be summarised as follows:

MANUSCRIPT ACCEPTED

- HFQ® is a hot stamping process integrated with heat treatment, which is independent of alloy grade and

initial heat treatment temper. Optimal microstructures can be controlled during hot forming and post-

formed strength can be guaranteed.

- Ductility can be maximized, which enables the successful forming of complex-shaped components and

extends the application of aluminium parts in car body structures.

- The combination of solution heat treatment, hot forming and quenching can reduce manufacturing

operations and improve productivity.

- Holding the formed part between cold dies while it cools eliminates springback and ensures part shape

accuracy.

Figure 11. Hot Form and Quench (HFQ®) process [102][103].

Another typical hot stamping process for the manufacture of high strength heat-treatable aluminium alloy

components was proposed by Maeno et al. [104]. Two major characteristics of this process are: initial T4 heat

treatment temper and quick heating. The quick heating can be achieved by resistance heating of initial blanks

## Page 22

ACCEPTED MANUSCRIPT

with the same cross-section area, or by furnace heating with a pre-designed thermal gradient. Such a process

enables the removal of solution treatment found in HFQ® and the sizing processes to determine part accuracy in

cold stamping. Aluminium alloy aircraft parts with a high strength and dimensional accuracy were successfully

produced by this process. However, arising from the requirements of this process, there also exists several

challenges that need to be addressed:

• The selection of raw material is not flexible. An initial T4 temper of alloys is required, which restricts

MANUSCRIPT ACCEPTED

its application using commercial aluminium alloys such as those in T6 or O tempers.

• An extremely high heating rate is required for high quench-sensitive alloys to avoid the coarsening of

precipitates during heating according to the Temperature-Time-Property curve, such as AA7075 and

AA7050, which means a powerful heating facility is required.

• The uniformity of temperature for a large initial blank using quick heating approach might be a

potential concern.

Figure 12. Hot stamping process of high-strength aluminium alloy aircraft parts using quick heating [104].

## 3. Recent progress of experimentation

Sheet metal forming processes have been investigated for many years. Each forming technique has its own

advantages and applications. In addition, the disadvantages of each results in there being no single forming

technique suitable for all industry scenarios. Comprehensive reviews on specific manufacturing techniques have

been performed in the literature [105][43][106][107]. Therefore, the following section focuses on recent

experimental progress that has been made with elevated forming temperature techniques from the view of the

analysis of advantages and limitations in previous sections.

### 3.1 Warm stamping

#### 3.1.1 Raw material candidates

Warm forming has been proved to be suitable for non-heat treatable aluminium alloys, while its application for

heat-treatable aluminium alloys is controversial. Recently, research has been performed on warm forming of

high strength heat-treatable aluminium alloys. Kumar and Ross [108] investigated formability and post-form

strength of high strength AW7921-T4 using uniaxial tensile tests at different warm forming conditions. Fig.

13(a) shows the temperature effect on the post-formed strength and strain to failure. By increasing the warm

## Page 23

ACCEPTED MANUSCRIPT

forming temperature, severe loss of strength was observed, while the ductility was significantly improved. The

reasons for such trends was identified and explained by Huo et al. [109] through TEM observations, as shown in

Fig. 13(b). For warm formed AA7075, the dominant phases at 200 °C were fine η′ and GP zones, while well-

developed η′ and coarser η phases were found at 250 °C. These phases determined the post-formed and post-

paint-bake mechanical properties. Specifically, 200 °C warm forming caused limited coarsening of matrix

precipitates and generated a certain number of dislocations. The combined effect of the decreased precipitation

MANUSCRIPT ACCEPTED

strengthening and increased dislocation strengthening enables to preserve the inherent high strength of 7075-T6.

However, 250 °C forming led to severely decreased hardness due to the rapidly coarsened matrix precipitates,

resulting in the loss of strength. Therefore, it can be found that temperature plays a dominant role in determining

precipitation and corresponding mechanical properties. In general, the increase of warm forming temperature is

detrimental for guaranteeing post-formed strength, and the temperature effect varies with different alloy grade

and initial temper. Hui et al. [110] found that the draw-ability and stretch-ability of AA7075 can be significantly

improved within a temperature range of 140 °C and 220 °C.

AA7xxx belongs to the highly quench-sensitivity alloy category, which exhibit sensitive response of precipitates

during heating and cooling. In comparison, AA6xxx is not as sensitive, which might experience different

responses on formability and post-formed strength under warm forming conditions. Mahabunphachai and Koç

[111] utilised hot bulging tests to evaluate the formability of AA6061. The formability was increased at 300 °C

and a low strain rate. However, the post-formed strength was not evaluated. Fan et al. [112] tested the draw-

ability and post-formed strength of an Al-Mg-Si alloy within a temperature range of 25 °C and 500 °C. The limit

drawing ratio increased as temperature rose to 200 °C and decreased afterwards. In addition, hardness peaked at

200 °C and 500 °C. Formation of coarse ´ precipitates were believed to cause the decrease in hardness at

temperatures ranging from 250 to 450 °C. Rapid heating may avoid the coarsening of precipitates when warm

forming aluminium alloys with an initial T4 temper [104]. To this end, systematic studies with an overall

analysis on warm forming heat-treatable aluminium alloys considering effects of temperature, strain rate,

heating rate, alloy grade and initial heat treatment temper are minimal.

Testing temperature (°C)

Testing temperature (°C)

(a)

## Page 24

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 13. Warm forming of high strength heat treatable aluminium alloys: (a) Effects of warm forming

temperatures on mechanical properties of AA7921 [108], and (b) Microstructure evolutions at different warm

forming temperatures of AA7075 [109].

#### 3.1.2 Process variables

3.1.2.1 Heating

Heating history prior to warm forming may determine the subsequent deformation and post-formed strength of

heat-treatable alloys. To obtain a carefully controllable heating stage, novel and robust heating devices are

required. For sheet metal blanks, these include (a) commonly used furnace heating [113] and (b) resistance

heating [114] as shown in Fig. 14.  The applications of (c) contact heating [115] and (d) induction heating [75]

methods are still limited to laboratory scale shapes. Furnace heating is the most mature heating method, and

extensively used in hot stamping press shops. The significant advantages of furnace heating are: (1) uniform

temperature distribution, (2) the system layout is easy to be arranged and the furnace easily integrated into a

production line, (3) several blanks could be heated simultaneously and (4) suitable for mass production

applications. However, several disadvantages exist including: (1) a relatively slow heating rate due to the low

emissivity of aluminium alloys, and (2) sophisticated handling systems are required for integration with the

forming process.

To increase the heating rate, resistance and induction heating have been developed. Potential problems of

resistance heating are: (1) non-uniform temperature distribution, (2) resistance heating is not suitable for

complex-shaped initial blanks and (3) the electrical resistance of aluminium alloys is relatively low, according

to Joule’s law, a greater power input has to be used. With regard to induction heating, induction coil design is

critical in determining the heating rate. The heating efficiency of heating aluminium alloys depends on the

frequency of power supply, induction coil design and layout. Induction heating is less efficient at heating non-

magnetic materials such as aluminium alloys, compared with steels.

Moreover, there are still improvements needed to develop laboratory scale heating methods to a mass

production setting. Rasera et al. [115] developed a contact heating method for hot stamping process which

enabled a reasonably high heating rate, uniform temperature distribution and high efficiency to be obtained. In

terms of heating aluminium alloys, target heating temperature is relatively lower, between 400 °C and 500 °C.

Commonly used material for heating platens is steel material that is low cost. However, the temperature of the

heating platens needs to be constantly monitored for mass production. For hot stamping aluminium alloys, a

## Page 25

ACCEPTED MANUSCRIPT

solution heat treatment is normally used, which requires the heating platens to clamp the sheet blank which may

lower productivity.

MANUSCRIPT ACCEPTED

Figure 14. Heating methods used for warm forming processes: (a) Furnace heating [113], (b) Resistance heating

[114], (c) Contact heating [115] and (d) Induction heating [75].

3.1.2.2 Forming

Aluminium alloys heated and formed above 0.3 , result in the material deformation mechanism changing

from elastic-plastic to elastic-visocoplastic. The mechanisms involved in this region become complicated,

involving several time-dependent parameters, such as diffusion, recovery/annihilation, recrystallisation and

grain growth. The dominant deformation mechanisms in warm forming conditions are related to temperature

[111], deformation rate [115] and grain size [116].

Temperature and strain rate effects on warm forming AA5xxx has been critically reviewed by Toros et al. [11].

In general, formability, reflected by forming limit curves, is increased with increasing temperature and

decreasing strain rate. Kumar et al. [117] systematically investigated the formability of AW-7020-T6 using

uniaxial tensile, swift-cupping and cross-die deep drawing tests at a temperature range between 150 °C and

250 °C. AW-7020-T6 has been proved to be temperature and strain rate dependent through tensile tests, as the

yield and ultimate tensile strength decreased with increasing temperature. True fracture strain (uniaxial tensile),

limit draw ratio (swift-cupping) and limit drawing depth (cross-die deep drawing) increase with increasing

temperature above 150 °C due to dynamic recovery and dissolution of . It should be noted that, the draw-

ability at elevated temperatures is a very complex definition, which is related to not only alloy intrinsic

properties, such as alloy grade, grain size, heat treatment temper and responses to temperature and strain rate,

but also external factors, including blankholding force and tooling condition (friction and heat transfer for non-

isothermal scenario). Details of above factors are discussed along with hot stamping condition in Section 3.5.

## Page 26

ACCEPTED MANUSCRIPT

### 3.2 Warm sheet hydroforming

The temperature limit of pressurizing medium used in hydroforming determines the success of warm sheet

hydroforming [118]. Oil and gas are two commonly used pressurising medium for warm sheet hydroforming.

Oil, in comparison with gas, offers the advantages of lower compressibility, higher thermal capacity and

pressurization, whereas its application is restricted due to its flammability. Hence, non-flammable gases are used

for higher temperature applications. The temperature ranges of oil and gas, along with the required pressure of

MANUSCRIPT ACCEPTED

hydroforming an aluminium alloy, is given by Hartl [118] and presented in Fig. 15. Palumbo et al. [87]

performed the warm hydroforming of age hardenable AA6xxx and found that the optimum working temperature

was 200 °C and the exposure time of the material to the warm-forming temperature had to be minimized. In

addition, an increased strain rate was beneficial due to strain rate hardening, in terms of die cavity filling and

sheet thinning, to obtain sound products. Lang et al. [86] found that the pressure rate is a factor that can

influence the deformation of material in warm hydroforming. To determine the optimal loading path of warm

hydroforming, Choi et al. [119] proposed a methodology to determine profiles of the hydraulic pressure and the

blank holder force under warm hydroforming conditions at different punch speeds. An adaptive FE analysis

with fuzzy control algorithm was developed. Thinning, wrinkling, punch wall contact, die corner floating and

conduction were used as criteria in the fuzzy control algorithm.

|  |  |  | E P T E D M A |
| --- | --- | --- | --- |
|  | 1400 1200 1000 800 600 400 200 0 |  |  |
| Internal pressure P (Bar) |  |  |  |

## 0                100               200               300               400               500

Temperature T (°C)

Figure 15. Example of required internal pressure depending on temperature and strain rate for the forming of an

aluminium alloy [118].

### 3.3 Hot gas forming

#### 3.3.1 Quick plastic forming

The QPF developed by General Motors has been successfully applied to the automotive industry and enables the

manufacture of complex-shaped aluminium components at a rate of 100,000 per year. The technology has been

successfully used on four production closures [95] and a review of this technology has been conducted by

## Page 27

ACCEPTED MANUSCRIPT

Krajewski and Schroth [95]. Currently, the material candidates mainly concentrate on AA5083, AA6xxx alloys

and magnesium alloys [120] depending on the specific applications in automobiles. Recently, the QPF

technology has been used in the aerospace industry, mainly for forming titanium alloys [95] and Al-Li alloys

[121]. Fan et al. [121] investigated the strengthening behaviour and microstructure evolutions of AA2195 using

a hot gas forming process integrated with heat treatment, as shown in Fig. 16(a). The objective of this process

was to avoid subsequent heat treatment and resultant thermal distortion. The sheet is formed into the required

MANUSCRIPT ACCEPTED

shape by high gas-pressure within several seconds after being solution heat treated, then cooled quickly within

water-cooled dies or by some other cooling methods. Obvious recrystallization, as shown in Fig. 16(b), was

observed during hot gas forming, which was believed to be initiated by the initial dislocation density and high

forming temperature.  However, the current progress has concentrated on simulating the microstructure

evolutions in the process, and practical operation methods have not been developed. Wang et al. [122]

performed hot gas bulging tests of friction stir welded (FSW) AA2024-T4 at a temperature of 400 °C. The

deformation of FSW sheet was also concentrated in the weld zone during free bulging tests and the global

formability of FSW sheet was poorer than that of the base metal. To date, quick plastic forming for aerospace

alloys is still limited.

Figure 16 Quick plastic forming of Al-Cu-Li with integrated heat treatment: (a) Experimentation details and (b)

EBSD maps of different locations on a hot bulged part [121].

#### 3.3.2 Superplastic forming

The major concern of SPF is the over-thinning that occurs in a complex-shaped component, as shown in Fig.

17b. The reason is that during SPF, the sheet blank is firmly clamped without being drawn-in and the material

experiences pure bulging deformation using the superplasticity of the alloy. To address this drawback, some

modifications have been made to SPF. Luo et al. [123] developed an advanced hybrid forming process by

## Page 28

ACCEPTED MANUSCRIPT

combing SPF with a hot draw mechanical pre-forming process. The advantage of this process is, using a hot

draw pre-forming, a certain amount of material can be drawn into the die, and a more uniform thickness

distribution is obtained in the subsequent SPF. As can be seen in Fig. 17(b), using such a process, the tight

radius of the rectangular box can be successfully formed without rupture. Luckey Jr. et al. [124] proposed a two-

stage SPF process, which was demonstrated by practical forming trials of AA5083 to prove the ability of

overcoming excessive thinning and necking. The operation of this process is to use gas pressure to form the

MANUSCRIPT ACCEPTED

blank into a preform die cavity of a single die, prior to the pressure being reversed to form the sheet into the

final component cavity. The preforming of the blank contributes to form longitudinal geometry without severe

thinning, while guaranteeing metal thickness in certain regions to improve the thickness profile of the final part.

Figure 17. Hot draw mechanical pre-forming superplastic forming (HDMP-SPF) [123]: (a) Schematic of

HDMP-SPF  and (b) Rectangular boxes formed  by HDMP-SPF and SPF for AA5083.

### 3.4 Hot stamping

HFQ®, a hot stamping process for aluminium alloys, was patented in 2008. The complex temperature profile of

this process results in a material that exhibits different microstructural evolutions and corresponding mechanical

properties. Therefore, the conventional characterisation methods of aluminium alloys, like isothermal warm

forming, are not suitable for the HFQ® process.

#### 3.4.1 Material characterisation

Ductility and formability of an alloy is normally characterised by uniaxial tensile and forming limit tests.

Material in HFQ® experiences solution heat treatment first to obtain an optimal microstructure. Then, to

characterise the ductility under a uniaxial stress state or forming limits under a biaxial stress state at different

## Page 29

ACCEPTED MANUSCRIPT

temperatures, a fast cooling is required to quickly quench specimen to target temperatures. This results in

conventional isothermal dome tests being unsuitable. Novel test facilities with capabilities of precisely

controlled heating, cooling and deformation, as well as new test schemes, are required.

Fig. 18 summarises two commonly used heating methods for uniaxial tensile tests, which enables to quickly

heat a specimen at a fixed heating rate. Resistance heating in a Gleeble machine is believed to be the most

commonly used method. However, the clamping grips are water cooled resulting in the temperature distribution

MANUSCRIPT ACCEPTED

on the specimen being non-uniform. The determination of gauge zone becomes an important issue. Induction

heating is another popular heating method, which enables the heating device to be independent of the

mechanical testing facility. However, the non-magnetic characteristic of aluminium alloys restricts the

efficiency of induction heating. In addition, to achieve the complex heating path of HFQ®, air or water cooling

devices are normally integrated into the test equipment.

Both resistance and induction heating belong to the localised heating method category. There exists a

temperature gradient within the longitudinal direction of the specimen due to the grip cooling effect [125],

compared with environmental heating such as conventional furnace heating. To generate a uniform temperature

distribution within the specimen using such local heating methods, and to avoid determining gauge zone, an

advanced grip design was proposed by Ganapathy et al. [126], as shown in Fig. 19(a). The innovative design of

the new grips developed enables uniaxial tensile tests under hot stamping conditions to be performed in a

simpler way resulting in more accurate results. As can be seen in Fig. 19(b), the concept of self-resistance

heating grips, which ensures better uniformity of temperature fields in test-pieces, can be potentially applied for

tests of different alloys under complex plane-stress conditions, such as biaxial tensile, with modifications on the

grip material and circulation designs.

Figure 18. Novel uniaxial testing facilities for hot stamping: (a) Resistance heating (Gleeble) [127] and (b)

Induction heating [128].

## Page 30

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 19. Advanced Gleeble grip design [126]: (a) Schematic of grip design and (b) Stress-strain curve using

new grip.

In terms of hot stamping complex-shaped components, a sheet metal blank experiences variations of

temperature, strain rate and strain path. Using uniaxial ductility only is insufficient to evaluate formability. The

forming limit diagram (FLD) is conventionally used to evaluate the formability of sheet metals [129], which

comprises a set of forming limit curves enabling the boundary between uniform deformation and the start of

plastic instability leading to material failure to be identified. Similar with hot tensile tests under HFQ®, robust

test devices are required to achieve heating and cooling functions.

The FLD is commonly determined using either MK tests [130] or cruciform tests [131]. Bariani et al. [132]

presented an innovative experimental set-up based on conventional Nakajima tests, enabling the forming limits

of hot stamping high strength steel to be evaluated. An induction heating method, as shown in Fig. 20(a), was

utilised. With the combination of air cooling, the actual phase transformation kinetics for materials under

deformation conditions can be simulated with controls of temperature and strain path variations to be achieved.

Such a device also has potential to be used in determining the FLD of aluminium alloys at hot stamping

conditions. Shao et al. [133] established a novel biaxial test system and scheme for optimising cruciform

specimens specifically used for the resistance heating. Using such a novel system, for the first time, the forming

limit data of an alloy can be generated at various temperatures, strain rates and strain paths and forming limits

predicted under hot stamping conditions.

## Page 31

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 20. Novel experimental set-ups of determining forming limit diagrams at hot stamping conditions: (a)

Elevated Nakajima tests using induction heating [132] and (b) Cruciform tests using resistance heating [133].

#### 3.4.2 Process variables

From the view of transferring laboratory research to industrial production, temperature and strain rate (forming

speed) are two key variables in hot stamping aluminium alloys. Fig. 21(a) summarises the temperature effect on

alloy ductility of various commercial wrought aluminium alloys. For aerospace alloys, such as AA2024,

AA7075 and Al-Li alloy AA2060, strain to failure increases with increasing temperature initially, and then

decreases afterwards. The maximum ductility emerges at temperatures lower than the solution heat treatment

temperature. The sharp decrease of ductility is believed to be caused by the low melting phases within the

matrix. Wang et al. [134] performed SEM observations of AA2024 and found that when the temperature

exceeds 450 °C, softening of grain boundary occurs due to the solute enrichment (at higher heating rates

liquation may be involved) and softening of the matrix around inclusion particles. For alloys preferred for

automotive applications, such as AA5754 and AA6082, ductility continuously increases with increasing

## Page 32

ACCEPTED MANUSCRIPT

temperature until the solution heat treatment temperature, which demonstrates that hot stamping such alloys

directly after solution heat treatment (SHT) results in a maximum ductility.

Forming speed is another critical influencing factor for two main reasons. Firstly, strain rate hardening is the

dominant mechanism of deforming aluminium alloys at elevated temperatures. Different forming speeds

correspond to different flow stress levels that determine the uniformity of deformation and success of forming.

Secondly, the heat transfer between hot blank and cold dies results in the forming process being non-isothermal.

MANUSCRIPT ACCEPTED

The heat exchange time is determined by the forming speed and punch stroke, which plays an interesting role on

the failure location and deformation uniformity. Mohamed et al. [102] established a process window of hot

stamping AA6082 as a function of forming rate, as shown in Fig. 21(b). El Fakir et al. [135] and Zheng et al.

[136] also concluded that a higher forming speed is beneficial for obtaining a uniform deformation.

Figure 21. Process variable effects on the hot deformation of aluminium alloys, (a) Temperature effect on the

ductility of different alloys [102][137][134], and (b) Forming speed effect on the failure mode of AA6082 [102]

#### 3.4.3 Novel tooling techniques

The high temperature of material using hot stamping results in lower material stress level and less hardening

feature due to recovery, which affects material flow in the flange and induces localized thinning. To address

these potential problems, improvements on the tribological and thermal properties of die surfaces determining

flange material flow and temperature field within a blank during hot stamping, are feasible approaches.

Compared with extensive research on the tooling of hot stamping high strength steel, considering the lower

strength, greater heat transfer phenomenon and greater aluminium alloy adhesion tendency, novel tooling

techniques are required for hot stamping aluminium alloys. Zheng et al. [136] proposed a macro-textured tool

surface concept and these textured tool surfaces were investigated in bending [136] and drawing [138] types of

forming process at both cold and hot stamping conditions [139], as shown in Fig. 22. The advantages of using

texture design on the tool surfaces are: (1) less contact on the flange between hot blank and cold dies is

beneficial for preserving the flange temperature. The more uniform temperature contributes to obtain a more

uniform material deformation within the blank. (2) The material that is absent of contact with die surfaces

experiences no friction, and this material is easier to be drawn into the die to assist the remaining material to

## Page 33

ACCEPTED MANUSCRIPT

flow. (3) The required blankholding force of suppressing flange wrinkling is low. For the type of bending

deformation, as shown in Fig. 22(a), material undergoes one-dimension however the textured design may induce

buckling on the material that does not experience blankholding force. To control buckling and provide

guidelines to tool designers, a series of buckling models, based on beam [138] [139], plate [138] and shell [140]

assumptions, under cold [138], warm [141] and hot stamping [139] conditions were established.

MANUSCRIPT ACCEPTED

Figure 22. Textured tool surfaces for hot stamping dies [136] [138].

To improve the tribological performance of tooling and achieve the objective of minimising or eliminating

lubricant, Dong et al. [142] proposed a methodology of duplex-treated tooling surfaces for hot stamping dies. In

this treatment, low-cost tool material candidates, such as cast iron, can be utilised as substrate tool material, as

the forming load of hot stamping aluminium alloys is not as high as that of high strength steel. Then, plasma

treatments, such as plasma-nitriding or plasma-carburising, are performed on the tool surfaces to further

increase the tool surface strength. Finally, to improve the tribological properties, different coatings, such as WC:

C coating, are applied on the top layer. Fig. 23(a) illustrates the microstructure of a duplex-treated tool. A series

of tribological tests were performed for different tool surface conditions using conventional pin on disc tests.

The friction coefficient can be reduced significantly compared with untreated tool surfaces, as shown in fig.

23(b). It is interesting to note that, PNC treated tool surface has no significant effect on reducing friction

coefficient. The function of PNC treatment is mainly for increasing tool surface strength, which contributes to

using cheap tool material, like cast iron, to replace conventional expensive hot working steels. Zheng et al. [143]

further tested the lubrication performance of duplex treated tool surfaces in a practical deep drawing process.

The results have shown that the advanced WC: C Diamond-like Carbon (DLC) coating could significantly

reduce the use of lubricant for hot stamping.

## Page 34

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 23. Duplex surface treated hot stamping die surface, (a) SEM photo of WC: C coated & PNC treated

G3500 die [144], and (b) Friction coefficient evolution of treated tool surface at hot stamping condition [142].

#### 3.4.4 Characterisation methods of interface properties under hot stamping condition

Interfacial heat transfer coefficient (IHTC) and friction coefficient (CoF), representing the thermal and tribology

properties of die surfaces are crucial for the accuracy of finite element simulations [145]. Therefore,

characterisation methods of these two properties become important. In terms of the interfacial heat transfer

coefficient, two commonly used methodologies, named as one-dimensional (1D) closed-form calculation [146]

and inverse FE method [147] are shown in Fig. 24. Xiao et al. [148] utilised the 1D closed-form calculation to

calculate the interfacial heat transfer coefficients of hot stamping AA7075 at different contact pressures and

lubrication conditions. The results have shown that IHTC values increased with increasing contact pressure and

use of lubricant. Ying et al. [146] performed a systematic investigation on the IHTC of HFQ® forming AA7075-

T6. Effects of contact pressure, surface roughness and lubrication conditions were evaluated. In addition, the

obtained IHTC was used in the simulation process to be validated against a typical U-type experimental model.

The finite element assist method is used to compare IHTC values implemented in FE with experimentally

recorded values to compare temperature histories. To precisely measure the temperature evolutions of a

specimen and tools during hot stamping, Liu et al. [149] developed a novel experimental facility based on the

Gleeble testing machine, as shown in Fig. 24b. The IHTC values between AA7075 and three different tool

materials were characterized. In addition, utilising this methodology, Liu et al. [149] further used this method to

investigate the effects of lubricant on the IHTC during hot stamping AA6082 with different thicknesses. The

IHTC was increased using a graphite lubricant to fill the vacancies of asperities at the contact interface. The

increase in IHTC when applying lubricant compared to air is approximately 26% and 20% for the 2 and 3 mm

thick specimens respectively. In addition, it was also found that the IHTC decreases dramatically from a stable

value when the lubricant layer thickness is lower than 20 µm at different contact pressures.

## Page 35

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 24. Methods of determining interfacial heat transfer coefficients, (a) One-dimensional closed-form

method [146] and (b) Inverse FE method [147].

A precise determination of friction coefficient (CoF) is very challenging as the hot stamping process introduces

non-isothermal contact. In addition, CoFs are also related to material pair, temperature, sliding speed, sliding

distance, lubrication and surface roughness. A robust test method and new test scheme are required to include

these influencing factors. Fig. 25 summarises typical methods used to determine interfacial friction coefficients,

which can be potentially used for hot stamping processes. The Pin on disc method [142] is believed to be the

most commonly used method to determine the CoF and wear during sliding. However, the contact condition at

the interface is different with actual conditions experienced in hot stamping. In addition, the range of test

variables, such as sliding speed, is dependent on the capability of test equipment. Shi et al. [150] developed

simple test equipment used to determine friction coefficient under warm forming condition, as shown in Fig.

25b. The whole test rig was mounted within a furnace to heat both tools and blank to elevated temperatures. A

sufficiently high sliding speed and distance can be obtained with the combination of hydraulic press. However,

the contact condition still a point to surface contact. Hot strip drawing [151] is believed to be the most similar

test method to simulate the actual contact during hot stamping. However, previous research mainly concentrated

on investigating the tribology of steel with limited research being performed on hot stamping aluminium alloy

sheets.

## Page 36

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 25. Methods of determining interfacial friction coefficient of hot stamping aluminium alloys, (a) Pin on

disk [142], (b) Strip drawing on pin tool [150], and (c) Hot strip drawing [151]

## 4. Material modelling and numerical simulations

For sheet stamping processes, the development of material modelling has mainly concentrated on the modelling

of stress-strain response, hardening and failure of materials under different forming conditions. The developed

material models can be implemented into different finite element software to give comprehensive and precise

simulations to predict sheet metal deformation.

### 4.1 Cold forming condition

#### 4.1.1 Fundamentals of material model

Materials experience elastic-plastic deformation, with the uniaxial stress-strain relationship at room temperature

deformation conditions given in Eq. (1), where E represents the Young’s modulus, e ε ,

p ε and T ε represent the

elastic, plastic and total strain respectively. σ represents the effective stress. A plane stress assumption is

normally used for sheet forming process, enabling the uniaxial case to be written as Eq. (2).

( ) p e T E E σ ε ε ε = = − (1)

( ) p e T ij ijkl ij ijkl ij ij D D σ ε ε ε = = − (2)

In FE analysis, the total strain is obtained from nodal displacements, which are achieved by solving global

system equations. Therefore, to calculate stress, the calculation of plastic strains becomes vitally important.

Plastic strain can be calculated from constitutive relationships, as given in Eq. (3).

## Page 37

ACCEPTED MANUSCRIPT

f d H df σ ε σ

∂ = ∂ (3)

( ) ij p ij

ij

f represents plastic potential, H is a scalar coefficient related to hardening. For associated flow theory, plastic

potential is assumed to be yield locus, while for non-associated flow theory, the assumption is invalid.

For cold forming, hardening is due to an increase in the dislocation density due to plastic straining, resulting in

MANUSCRIPT ACCEPTED

the flow stress s σ increasing with plastic strain. Lin [152] proposed a complete material model of an initially

isotropic elastic-plastic solid subject to monotonic uniaxial loading:

   −  =   =       

n

σ σ ε σ σ σ

Y p

with K

sgn( ),

(4)

s

= − 

σ ε ε

E

( )

p T

The above expression is derived based on dislocation density, following the form of Ramberg-Osgood equation

[153]. Other commonly used phenomenological hardening laws can be also used, which are summarized in

Table 5.

Table 5 Commonly used empirical constitutive models of cold forming

Model Expression Descriptions Ludwik [154] σ ε = n C C is a constant stress, nis a strain hardening exponent Swift [129] σ ε = + ( ) n C m C , mand nare empirical constants

Voce [155] ε σ − = − (1 ) n C me e is the exponential constant, others are constants Ramberg-Osgood [153] σ σ ε α σ

| Ramberg-Osgood | σ |  |  | σ |  | m | − | 1 |  | σ | is | a | nominal | yield | stress, | α | is | a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [153] | ε = |   1 + | α  |  |  |  |  |  |   |  | 0 |  |  |  |  |  |  |  |

0 1

#### 4.1.2 Improvements on material model under cold forming condition

In terms of cold stamping complex-shaped aluminium alloy components, two particular issues need to be

carefully considered and modelled to improve the accuracy of model predictions.

• Aluminium alloy sheet blanks are normally produced by rolling with strong anisotropy feature due to

the texture of orientation of materials. The anisotropy feature has an important effect on the material

flow and earing of sheet stamping components [156].

• For stamping a complex-shaped panel component, the material is subjected to bending and unbending

conditions. In additional, drawing and redrawing processes might be utilised to obtain a greater

drawing depth. In such scenarios, kinematic hardening become important for the prediction of residual

stress and springback after stamping.

## Page 38

ACCEPTED MANUSCRIPT

#### 4.1.3 Modelling of anisotropic and kinematic hardening

4.1.3.1 Anisotropy for earing prediction

Extensive research has been conducted to model the anisotropy of sheet stamping. Hill proposed a quadratic

yield function as a generalization of the von Mises yield function for anisotropic materials in 1948 [157].

However, the well-known yield function is concluded to be unsuitable for highly anisotropic aluminium alloys

MANUSCRIPT ACCEPTED

[158]. Various types of anisotropic models have been developed and proposed to consider different aspects of

anisotropy by Hill [159][160][161], Hosford [162] and Barlat et al. [163][164][165]. A comprehensive review of

these models was given by Habraken [166]. The above classical anisotropic yield functions are widely used in

engineering applications. Recently, Stoughton and Yoon [167] proposed a new anisotropic model based on the

non-associated flow theory, which is a significant improvement on the isotropic hardening non-associated flow

theory proposed in 2002 [168]. Based on Stoughton’s non-associated hardening model, Lee et al. [169]

proposed a non-associated flow rule which simply couples quadratic and non-quadratic yield functions to

describe the evolution of yield surface. The contribution of the non-quadratic part is to control the curvature of

the whole model, while the quadratic part is to describe anisotropic hardening throughout a deformation history.

The model comparison shows that the present model can follow the anisotropic hardening of AA5182-O and

AA6022-T43.

To validate the anisotropic models, Yoon et al. [156] implemented the Yld2004 yield function into finite

element simulations to predict earing in a deep drawn cup. The predicted and experimental cup height profiles

(earing profiles) with six ears are shown to be in excellent agreement. Earing for strongly textured aluminium

alloys, AA6111-T4, were also predicted by Yoon et al. [170] using the Yld 2000 anisotropic yield function. An

improvement in prediction was observed using Yld 2000 compared with conventional Hill 48 yield criterion. It

should be noted that, this review focused only on macroscopic yield functions, microscopic yield functions

based on crystal plasticity are not taken into account.

4.1.3.2 Kinematic hardening

In many sheet forming processes, especially those that include draw-bead and bending/unbending, the sheet

metal undergoes cyclic deformation. Cyclic effects caused by this type of deformation cannot be predicted with

the common isotropic hardening law, resulting in a suitable kinematic hardening law being required.

A series of constitutive models have been proposed considering kinematic hardening together with anisotropic

properties and cyclic deformations. Teng et al. [171] combined Mroz’s anisotropic hardening rule to calculate

the springback of sheet stamping. Wu [172] extended the Hill 48 anisotropic criterion to include mixed

hardening for sheet metals. Chung et al. [173]  and Lee et al. [174][175] formulated the Yld 2000 plane stress

yield function with modified Chaboche-type combined isotropic–kinematic hardening law to consider the

Bauschinger effect and transient behaviour. In these studies, the prediction capability of springback was

improved. Taherizadeh et al. [176] proposed an anisotropic material model based on non-associated flow rule

and mixed isotropic–kinematic hardening (Armstrong–Frederick formulation), and implemented it into a user-

defined material (UMAT) subroutine for ABAQUS with Hill’ 48 yield function being selected. This model was

further compared with other advanced models using different yield functions [177] .

## Page 39

ACCEPTED MANUSCRIPT

### 4.2 Elevated temperature forming conditions

Aluminium alloys exhibit viscoplastic behaviours when they are deformed at a temperature / 1/ 3 m T T > , where

m T is the melting temperature of alloy. Therefore, viscoplastic theories should be used for elevated temperature

forming conditions of aluminium alloys. When the material is deformed at high temperatures, material

properties, such as flow stress, are dependent on forming temperature, strain rate, strain and strain rate history

MANUSCRIPT ACCEPTED

and hence constitutive models of forming aluminium alloys at elevated temperatures become vitally important.

In this section, phenomenological (empirical) and physical-based material models are reviewed.

#### 4.2.1 Phenomenological models

Phenomenological plastic constitutive models are widely used in modelling the forming processes of alloys at

high-strain-rates and temperatures. Table 6 summarises a series of commonly used phenomenological models.

Table 6 Commonly used phenomenological models

Model Expression Descriptions Fields and Bachofen (FB) [178]

 =  K is the strength coefficient, nis the strain hardening coefficient, and m is the strain rate hardening coefficient. Modified FB  =  +  k is the threshold stress Johnson-Cook (JC) [179] 

 + 1 + ∗1 −∗

A is the yield stress at the reference temperature rT and strain rate !

∗= /! ∗=  −"/ −"

B is strain rate hardening coefficient, nis the strain rate hardening exponent

C and mare material constants. Khan and Huang (KH) [180]

#$ = %&'%$'

p ε and ' are

2J is the flow stress,

equivalent plastic strain and strain rates. 1f

and f are functions of equivalent plastic strain and plastic strain rate respectively. Khan–Huang– Liang (KHL) [181]

 ( +  )1 − 

&

!- ./0 1

+,

A , B , 0n , 1n , C and m are material

*!

−∗

constants, 0 P D equals to 106 /s.

 = 1sinh6789:−;/< = = 89:;</

Zener-Hollomon (Arrehnius) [182]

Q is the activation energy, R is the ideal gas constant. A , α and n are material constants.

&/$

 = 1

>?=

&/

+ A?=

$/

@

@

+ 1B

C

#### 4.2.2 Physical based material model

Phenomenological models can be used to model strain hardening at elevated temperature forming conditions,

which do not take into account microstructure evolutions. In terms of some particular forming processes, such as

SPF, where recrystallisation takes place, dislocation-free grains are generated, which results in the reduction of

the dislocation density and material softening. Therefore, in order to precisely model various microstructure

evolutions for a specific forming process, physical mechanisms-based material models are required.

## Page 40

ACCEPTED MANUSCRIPT

Physically-based models containing mechanisms of deformation such as dislocation dynamics and thermal

activation have been developed in the literature. These include: Zerilli-Armstrong (ZA) [183], Hybrid model

based on neuro-fuzzy and physically based component [184][185], Dynamic recrystallization (DRX) [186],

Preston-Tonks-Wallace (PTW) [187], Voyiadjis-Almasri (VA)  [188], Bonder-Partom (BP) [189], and Cellular

Automaton (CA) [190]. It should be noted that, most of above physically-based models were focused on

extreme loading conditions or materials other than aluminium. The applications of modelling aluminium alloy

MANUSCRIPT ACCEPTED

deformed at different elevated temperature forming techniques were not performed.

### 4.3 Unified material model

In terms of forming aluminium alloys at elevated temperatures, various microstructure evolutions, such as

dislocation accumulation, recovery, recrystallisation, grain growth, grain refinement, precipitate dissolution,

formation and growth, interact with each other and affect the macroscopic mechanical properties. In addition,

microscopic damage during large deformation processes is also important for predicting rupture in sheet metal

forming, especially for hot stamping and superplastic forming. Internal state variables have been used for a long

time to represent damage or hardening of alloys. Lin and Liu [191] developed a set of unified mechanism-based

constitutive equations for modelling different microstructure evolutions during warm/hot forming with the

concept of internal state variables. In this section, unified constitutive equations of hot stamping and superplastic

forming processes were reviewed. These two sets of equations can be further implemented into finite element

software, which is discussed in the next section.

#### 4.3.1 Hot stamping (HFQ®)

The set of unified viscoplastic constitutive equations of HFQ® is based on the fundamental framework proposed

by Lin and Dean [192] and Lin et al. [193]. The equations are given below [194]:

E

' = )

D EFGHIHJ

K ,

(5)

< = 0.5L̅!.NL̅ (6) L̅ = 1 −L̅|'| − L̅P (7)

Q = & 1 −QRS |'|RP (8)

(1 )( ) p T E σ ω ε ε = − − (9)

Where Eq. (5) is the traditional power-law viscoplastic flow formulation, which considers the effects of damage

ω on viscoplastic flow. Eq. (6) represents the evolution of material hardening, R , which is a function of the

normalised dislocation density ρ defined by ( ) / i m ρ ρ ρ ρ = − , where iρ is the dislocation density of the

material at the initial state and m ρ is the maximum (saturated) dislocation density of the material. Hence, the

range of normalised dislocation density, ρ , is from 0 to 1. Eq. (7) represents the rate of accumulation of

dislocations. Eq. (8) represents damage evolution for the uniaxial formulation, which is a function of plastic

strain rate '. Eq. (9) is Hooke’s law for a simple uniaxial state. In this equation set, 2 n and 3 η are temperature-

independent parameters, while the material parameters K , k , 1n , B , A , C , E , 1 η , and 2 η are temperature

dependent, given in Eq. (10)

## Page 41

ACCEPTED MANUSCRIPT

=

K K Q RT

exp( )

K

=

k k Q RT

exp( )

k

n n Q RT

=

exp( )

1 10

n

= −

A A Q RT

exp( )

A

(10)

=

B B Q RT

exp( )

B

= −

C C Q RT

exp( )

C

MANUSCRIPT ACCEPTED

=

E E Q RT

exp( )

E

η η

=

exp( )

Q RT

η

1 01

η η

= −

exp( )

Q RT

2 01

η

#### 4.3.2 Superplastic forming

A set of SPF damage constitutive equations for AA7475 based on the power-law have been introduced by Lin et

al. [195]. Damage variable, ductile void growth damage and effective damage are included in this equation set

as shown below.

' = TT

' U1 +

X.Y

0[[ \

$/VW

Z ?

0]] \ −1@^ (11)

' = 〈/1 −%Z −< −

 cHd (12)

__

 〉b

' = 〈 −< −

 cHd (13)

TT

 〉b

< = e; −<|'| (14) c = 	cHfX + |'|cHg (15)

%h = %h

c c + )%Z −2 %h

j/$%Z c , __ (16)

%Z = *&%Z

Z&'HZP + *$'ZS cosh*j'

for %h = 0  =

&

$ ..

' (17)

' −%ho  = pq −' (18)

for %h > 0  =

$VW n%Z..

&

Eqs. (13)-(15) represent the steady-state flow of a viscoplastic material. In the early stage of deformation, the

overall material hardening is due to grain growth rate and increase of dislocation density. Eq. (14) represents the

isotropic hardening variable R , which is related to the accumulation of dislocations and expansion of the yield

surface during plastic deformation. band Q are material constants. Eq. (15) represents the evolution of average

grain size, d. In this equation, 0 γ and φ represent the effects of isothermal and plastic strain-induced grain

growth respectively. α and β are material constants.

At the late stage of deformation, softening due to micro-damage dominates resulting in the decrease of flow

stress. Grain-boundary sliding and grain rotation are two important mechanisms in SPF. The relative movements

result in void nucleation and growth at grain boundaries. A cavitated cylindrical material assumption is utilised,

which is similar to the intergranular void growth under high stress creep. Details of the formulation of this set of

equations is given in the work by Lin et al. [195]. Eq. (13) represents the steady-state creep rate of power-law

zone. kis the initial yield stress and µ is the material constant. Eqs. (16) and (17) represent the evolutions of

## Page 42

ACCEPTED MANUSCRIPT

void volume fraction and effective damage respectively, where df is the effective void volume fraction,

ranging from 0 to 1, and hf is the value of void volume fraction. 0 df = means no effective damage is incurred

while 1 df = signifies failure. Eq. (12) represents the plastic strain rate with voids. The plastic strain rate is

given in Eq. (11), and represents the cavity spacing .

MANUSCRIPT ACCEPTED

### 4.4 Model application

#### 4.4.1 Hot stamping

The set of constitutive equations for hot stamping aluminium from Eq. (5) to Eq. (10) in section 4.3, can be

calibrated using a series of uniaxial tensile tests at different temperatures and strain rates to determine material

constants. Fig. 26(a) shows the comparison between model fitting (solid lines) and experimental data (symbols).

The calibrated material constants are given in Table 7. The developed material model can then be implemented

into FE software via subroutine, such as Abaqus, Pamstamp and Mark. El Fakir et al. [135] performed numerical

simulations of HFQ forming AA5754 with the implementation of material model. Fig. 26c shows the plastic

strain contours of a computed component with a comparison to the successfully part. As can be seen in Fig. 26b,

good correlation with a deviation of less than 5% was achieved between the thickness distribution of the

simulated and experimentally formed parts, verifying the capability of the model.

Table 7 Material constants determined from calibration [135]

0 E (MPa) 0 C (s-1) 01 B (MPa) 0 k (MPa) 0 K (MPa) 01 η 02 η

13211 217.8 6.75E+18 3.3932 0.0846 0.03203 1.7211

| Q | (J/mol) | Q | (J/mol) | Q | (J/mol) | Q | (J/mol) | Qη | (J/mol) | Qη | (J/mol) | Q | (J/mol) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | E |  | C |  | k |  | K |  | 1 |  | 2 | n | 1 |

6669.49 60999.8 11181.5 34630.3 26837.6 17594.1 12993

03 η 3 Qη (J/mol) 0 A A Q (J/mol) 2 n 01 n 02 B

4.381 9469.6 1.9996 2898.3 0.3 3.56E-01 6.005

## Page 43

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 26 Finite element simulations of hot stamping AA5754 [135].

#### 4.4.2 Superplastic forming

To determine the material constants from Eq. (11) to Eq. (18) under SPF conditions, experimental stress-strain

and grain size data, shown in Figs. 27(a) are necessary. To obtain the best fitting between the equations and

experimental data, optimisation methods are recommended. Table 8 presents an example set of material

constants for SPF Al-Zn-Mg alloy at a temperature of 515 °C. From these constants, it was found that good

correlations between experimental and computational results are obtained for both the flow stress and grain size

evolutions [195]. The developed constitutive equations can be subsequently implemented into FE simulations to

simulate practical SPF forming. Fig. 27b shows the field plots of state variables for Al-Zn-Mg, at strain rates 2 ×

10-4 and 2 × 10-3 s-1 respectively [196].

Table 8 Material constants for Al-Zn-Mg at 515 °C [195]

| k | K | n | µ | b | Q | α | 0γ | β |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.2912 | 85.1712 | 1 | 1.6236 | 0.1537 | 7.6744 | 6.9E-2 | 2.4 | 2.6 |
| φ | D | D | D | 1d | 2d | 3d | E | 0l |

5.5E-5 8.145E-9 69.5748 1 30.0013 3.3 1.7658 1.0E3 3.6347

## Page 44

ACCEPTED MANUSCRIPT

MANUSCRIPT ACCEPTED

Figure 27 Finite element simulations of superplastic forming Al-Zn-Mg, (a) comparisons between experimental

results and model fitting [195], and (b) Field plots of and for Al-Zn-Mg with target strain rate,8rsr = 2 ×

hf ef

10Hu and , respectively [196].

3 -1

## 2 10 s

− ×

## 5. Conclusions and future research trends

A detailed review of forming techniques for manufacturing complex-shaped high strength aluminium panel

components was conducted in this paper. The paper has identified and discussed research studies for improving

and addressing the current limitations, both experimentally and theoretically, for a range of forming techniques.

The current state of the art forming technologies have shown that:

## Page 45

ACCEPTED MANUSCRIPT

- Non-heat treatable aluminium alloys, AA5xxx, are widely used for automotive body structures, while the use

of high strength heat treatable alloys, such as AA7xxx, is increasing. However, the current applications of high

strength alloys are restricted due to the poor ductility at room temperature, requiring novel forming techniques

to be utilised.

- Cold stamping in alloys in T conditions is believed to be unsuitable for high strength aluminium alloys. W-

temper forming is an alternative way of manufacturing some components with lower complexity of geometries,

MANUSCRIPT ACCEPTED

which is preferred by industries considering the mature cold stamping production line. The springback is

relatively low due to the less yield strength of material in W condition. Sheet hydroforming and incremental

forming techniques enable the manufacture of more complex structures, while the production efficiency is not as

high as conventional cold stamping and their applications are restricted.

- Forming at elevated temperatures increases alloy ductility. Warm forming techniques, including warm

stamping, warm hydroforming and warm sheet incremental forming, have been extensively investigated.

However, warm forming temperatures may deteriorate favourable microstructures, and additional heat

treatments are required to restore component strength for heat-treatable aluminium alloys.

- For hot forming techniques, from the view of productivity, SPF is mainly used for manufacturing complex-

shaped components in the aerospace industry, while QPF is concentrated on the automotive industry and has

already been widely applied. HFQ® is a novel process integrating hot forming with heat treatment, which is

believed to be a leading technique in this area.

- Extensive research has been carried out on formability and post-formed strength of alloys at different

elevated temperatures which are affected by alloy grade, heat treatment temper, process variables, and tooling.

- The novelty and robust capabilities of HFQ® promotes new characterisation methods and test schemes to be

developed to evaluate formability of aluminium alloys under hot stamping conditions. In addition, tooling of

HFQ®, focusing on heat transfer, coating and surface texturing techniques, was well developed to assist the

manufacture of complex-shaped panel components.

- Material models under different forming techniques need to consider specific process characteristics, such as

non-isothermal, variations of strain, strain rate and strain path and microstructure evolutions during forming.

The constitutive models can enhance the prediction accuracy of FE simulations.

Based on the above drawn conclusions, the future research of manufacturing complex-shaped high strength

aluminium components should focus on four objectives: (1) maximize the process ability to achieve the

manufacture of complex-shaped requirements with the industrial developments of component designs and new

material candidates; (2) guarantee the post-formed strength of aluminium components to meet increasing and

stringent requirements with the increasing occupation of aluminium alloy usage among body structures of

vehicles; (3) increase the dimensional accuracy of component geometries considering the assembling

requirements of volume production of aluminium components; (4) reduce the overall cost of manufacturing

aluminium components to enhance the competitiveness of aluminium alloys with traditional steels.

## Page 46

ACCEPTED MANUSCRIPT

References

[1] P.K. Mallick, Materials, Design and Manufacturing for Lightweight Vehicles, 2010.

doi:10.1533/9781845697822.2.309.

[2] F.H. Froes, Advanced metals for aerospace and automotive use, Mater. Sci. Eng. A. 184 (1994) 119–

133. doi:10.1016/0921-5093(94)91026-X.

MANUSCRIPT ACCEPTED

[3] F. Henriksson, K. Johansen, On Material Substitution in Automotive BIWs – From Steel to Aluminum

Body Sides, Procedia CIRP. 50 (2016) 683–688. doi:10.1016/J.PROCIR.2016.05.028.

[4] M.M. Thackeray, C. Wolverton, E.D. Isaacs, Electrical energy storage for transportation—approaching

the limits of, and going beyond, lithium-ion batteries, Energy Environ. Sci. 5 (2012) 7854.

doi:10.1039/c2ee21892e.

[5] J. Hirsch, Automotive trends in aluminium - The European perspective, in: Mater. Forum, 2004: pp. 15–

- doi:CCFBAADAA8178B7B1961FB26067826E1.

[6] A. Heinz, A. Haszler, C. Keidel, S. Moldenhauer, R. Benedictus, W.. Miller, Recent development in

aluminium alloys for aerospace applications, Mater. Sci. Eng. A. 280 (2000) 102–107.

doi:10.1016/S0921-5093(99)00674-7.

[7] Weblet Importer, (n.d.). https://european-aluminium.eu/resource-hub/aluminium-automotive-manual/

(accessed January 7, 2018).

[8] N.R. Harrison, S.G. Luckey, Hot Stamping of a B-Pillar Outer from High Strength Aluminum Sheet

AA7075, SAE Int. J. Mater. Manuf. 7 (2014) 2014-01–0981. doi:10.4271/2014-01-0981.

[9] J. HIRSCH, Recent development in aluminium for automotive applications, Trans. Nonferrous Met. Soc.

China. 24 (2014) 1995–2002. doi:10.1016/S1003-6326(14)63305-7.

[10] R.J.H. Wanhill, Aerospace Applications of Aluminum–Lithium Alloys, in: Aluminum-Lithium Alloy.,

Elsevier, 2014: pp. 503–535. doi:10.1016/B978-0-12-401698-9.00015-X.

[11] S. Toros, F. Ozturk, I. Kacar, Review of warm forming of aluminum-magnesium alloys, J. Mater.

Process. Technol. 207 (2008) 1–12. doi:10.1016/j.jmatprotec.2008.03.057.

[12] W.S. Miller, L. Zhuang, J. Bottema, A.J. Wittebrood, P. De Smet, A. Haszler, A. Vieregge, Recent

development in aluminium alloys for the automotive industry, Mater. Sci. Eng. A280. (2000) 37–49.

www.elsevier.com/locate/msea (accessed January 5, 2018).

[13] D.M. Rodrigues, A. Loureiro, C. Leitao, R.M. Leal, B.M. Chaparro, P. Vilaça, Influence of friction stir

welding parameters on the microstructural and mechanical properties of AA 6016-T4 thin welds, Mater.

Des. 30 (2009) 1913–1921. doi:10.1016/J.MATDES.2008.09.016.

[14] G. Srinivasa Rao, V. V. Subba Rao, S.R.K. Rao, Microstructure and Mechanical Properties of Welded

Joints of Aluminum Alloy AA7020-T6 Obtained by Friction Stir Welding, Met. Sci. Heat Treat. 59

(2017) 139–144. doi:10.1007/s11041-017-0117-x.

## Page 47

ACCEPTED MANUSCRIPT

[15] B. Schepers, R. Kelsch, Material and process innovations for aluminium hang-on part series applications,

in: Doors Closures Car Body Eng., ACI Bad Nauheim, 2010.

[16] N. Sotirov, P. Simon, D. Uffelmann, C. Melzer, P. Dörner, Feasibility of high-strength 7xxx aluminium

sheet components through warm forming, in: Int. Deep Draw. Res. Gr. Conf. IDDRG2011, 2011: pp. 5–

8.

MANUSCRIPT ACCEPTED

[17] T. Dursun, C. Soutis, Recent developments in advanced aircraft aluminium alloys, J. Mater. 56 (2014)

862–871. doi:10.1016/j.matdes.2013.12.002.

[18] A. Abd El-Aty, Y. Xu, X. Guo, S. Zhang, Y. Ma, D. Chen, Strengthening mechanisms, deformation

behavior, and anisotropic mechanical properties of Al-Li alloys: A review, J. Adv. Res. (2017).

doi:10.1016/j.jare.2017.12.004.

[19] N. Abedrabbo, F. Pourboghrat, J. Carsley, Forming of AA5182-O and AA5754-O at elevated

temperatures using coupled thermo-mechanical finite element models, Int. J. Plast. 23 (2007) 841–875.

doi:10.1016/j.ijplas.2006.10.005.

[20] H. Aydın, A. Bayram, A. Ug ˘uz, K.S. Akay, Tensile properties of friction stir welded joints of 2024

aluminum alloys in different heat-treated-state, Mater. Des. 30 (2008) 2211–2221.

doi:10.1016/j.matdes.2008.08.034.

[21] J.D. Costa, J.A.M. Ferreira, L.P. Borrego, L.P. Abreu, Fatigue behaviour of AA6082 friction stir welds

under variable loadings, Int. J. Fatigue. 37 (2012) 8–16. doi:10.1016/j.ijfatigue.2011.10.001.

[22] W. Xiao, B. Wang, Y. Wu, X. Yang, Constitutive modeling of flow behavior and microstructure

evolution of AA7075 in hot tensile deformation, Mater. Sci. Eng. A. 712 (2018) 704–713.

doi:10.1016/j.msea.2017.12.028.

[23] Aerospace Aluminum Distributor Supplier, (n.d.). http://www.aerospacemetals.com/aluminum-

distributor.html (accessed January 7, 2018).

[24] E.S. de Argandoña, L. Galdos, R. Ortubay, J. Mendiguren, X. Agirretxe, Room Temperature Forming of

AA7075 Aluminum Alloys: W-Temper Process, Key Eng. Mater. 651–653 (2015) 199–204.

doi:10.4028/www.scientific.net/KEM.651-653.199.

[25] I.J. Polmear, Light Alloys, 2005. doi:10.1016/B978-0-7506-6371-7.X5000-2.

[26] A. Wang, K. Zhong, O. El Fakir, J. Liu, C. Sun, L.-L. Wang, J. Lin, T.A. Dean, Springback analysis of

AA5754 after hot stamping: experiments and FE modelling, (n.d.). doi:10.1007/s00170-016-9166-3.

[27] X. Fan, Z. He, K. Zheng, S. Yuan, Strengthening behavior of Al-Cu-Mg alloy sheet in hot forming-

quenching integrated process with coldâ€“hot dies, (2015). doi:10.1016/j.matdes.2015.06.058.

[28] R.G. Davies, Springback in high-strength steels, J. Appl. Metalwork. 1 (1981) 45–52.

doi:10.1007/BF02834345.

[29] T.W. Ku, B.K. Ha, W.J. Song, B.S. Kang, S.M. Hwang, Finite element analysis of multi-stage deep

drawing process for high-precision rectangular case with extreme aspect ratio, in: J. Mater. Process.

## Page 48

ACCEPTED MANUSCRIPT

Technol., 2002: pp. 128–134. doi:10.1016/S0924-0136(02)00737-9.

[30] H. Kim, J.H. Sung, R. Sivakumar, T. Altan, Evaluation of stamping lubricants using the deep drawing

test, Int. J. Mach. Tools Manuf. 47 (2007) 2120–2132. doi:10.1016/j.ijmachtools.2007.04.014.

[31] K.P. Rao, Y.V.R.K. Prasad, C.L. Xie, Further evaluation of boric acid vis-??-vis other lubricants for

cold forming applications, Tribol. Int. 44 (2011) 1118–1126. doi:10.1016/j.triboint.2011.04.016.

MANUSCRIPT ACCEPTED

[32] K.. Rao, J.. Wei, Performance of a new dry lubricant in the forming of aluminum alloy sheets, Wear.

249 (2001) 85–92. doi:10.1016/S0043-1648(01)00526-9.

[33] R. Zhao, J. Steiner, K. Andreas, M. Merklein, S. Tremmel, Investigation of tribological behaviour of a-

C:H coatings for dry deep drawing of aluminium alloys, Tribol. Int. (2016).

doi:10.1016/j.triboint.2017.05.031.

[34] D.B. Salvaro, R.O. Giacomelli, R. Binder, C. Binder, A.N. Klein, J.D.B. de Mello, Assessment of a

multifuncional tribological coating (nitride+DLC) deposited on grey cast iron in a mixed lubrication

regime, Wear. 376–377 (2017) 803–812. doi:10.1016/j.wear.2017.01.079.

[35] M.A. Iadicola, T. Foecke, S.W. Banovic, Experimental observations of evolving yield loci in biaxially

strained AA5754-O, Int. J. Plast. 24 (2008) 2084–2101. doi:10.1016/J.IJPLAS.2008.03.003.

[36] R. Ramesh, R. Bhattacharya, G. Williams, Effect of ageing on the mechanical behaviour of a novel

automotive grade Al–Mg–Si alloy, Mater. Sci. Eng. A. 541 (2012) 128–134.

doi:10.1016/j.msea.2012.02.013.

[37] J. Glazer, S.L. Verzasconi, R.R. Sawtell, J.W. Morris, Mechanical behavior of aluminum-lithium alloys

at cryogenic temperatures, Metall. Trans. A. 18 (1987) 1695–1701. doi:10.1007/BF02646201.

[38] H. Halim, D.S. Wilkinson, M. Niewczas, The Portevin–Le Chatelier (PLC) effect and shear band

formation in an AA5754 alloy, Acta Mater. 55 (2007) 4151–4160.

[39] A. Portevin, F. Le Chatelier, Sur un phénomène observé lors de l’essai de traction d’alliages en cours de

transformation, Comptes Rendus l’Académie Des Sci. Paris. 176 (1923) 507–510.

[40] R. Schneider, B. Heine, R. Grant, Z. Zouaoui, Mechanical behaviour of aircraft relevant aluminium

wrought alloys at low temperatures, (n.d.). doi:10.1177/1464420713501734.

[41] J. Glazer, S.L. Verzasconi, R.R. Sawtell, J.W. Morris, Mechanical behavior of aluminum-lithium alloys

at cryogenic temperatures, Metall. Trans. A. 18 (1987) 1695–1701. doi:10.1007/BF02646201.

[42] K. Welpmann, Y.T. Lee, M. Peters, Low temperature deformation phenomena of the Al-Li alloy 8090,

Mater. Sci. Eng. A. 129 (1990) 21–34. doi:https://doi.org/10.1016/0921-5093(90)90341-Y.

[43] S.H. Zhang, J. Danckert, Development of hydro-mechanical deep drawing, J. Mater. Process. Technol.

## 83 (1998) 14–25. doi: https://doi.org/10.1016/S0924-0136(98)00039-9

[44] K. Nakamura, T. Nakagawa, Radial pressure assisted hydraulic counter pressure deep drawing–studies

on hydraulic counter pressure forming II–, J. Jap. Soc. Technol. Plast. 26 (1985) 73–80.

[45] K. Nakamura, T. Nakagawa, Reverse redrawing under hydraulic counter pressure with its radial pushing,

## Page 49

ACCEPTED MANUSCRIPT

J. Japan Soc. Technol. Plast. 26 (1985) 290.

[46] R. Kolleck, H. Cherek, Active hydromechanical deep drawing a new process for lightweight design

manufacturing, in: Proc. SheMet Int. Conf. Leuven, Belgium, 2001: pp. 177–182.

[47] N. Abedrabbo, M.A. Zampaloni, F. Pourboghrat, Wrinkling control in aluminum sheet hydroforming,

Int. J. Mech. Sci. 47 (2005) 333–358.

MANUSCRIPT ACCEPTED

[48] S. Yossifon, J. Tirosh, Deep drawing with a fluid pressure assisted blankholder, Proc. Inst. Mech. Eng.

Part B J. Eng. Manuf. 206 (1992) 247–252.

[49] F.F. Damborg, M.R. Jensen, Hydromechanical Deep Drawing, Part I: Control of the Blank Holder Force,

in: BAMFAC’98, Balt. Sea Met. Form. Cut. Semin. 2-3 June 1998, 1998.

[50] T. Khandeparkar, M. Liewald, Hydromechanical deep drawing of cups with stepped geometries, J.

Mater. Process. Technol. 202 (2008) 246–254. doi:10.1016/J.JMATPROTEC.2007.08.072.

[51] F. Zhang, X. Li, Y. Xu, J. Chen, J. Chen, G. Liu, S. Yuan, Simulating sheet metal double-sided

hydroforming by using thick shell element, J. Mater. Process. Technol. 221 (2015) 13–20.

doi:10.1016/J.JMATPROTEC.2015.02.001.

[52] Y.-Z. Chen, W. Liu, Y.-C. Xu, S.-J. Yuan, Analysis and experiment on wrinkling suppression for

hydroforming of curved surface shell, Int. J. Mech. Sci. 104 (2015) 112–125.

doi:10.1016/J.IJMECSCI.2015.10.002.

[53] F. Djavanroodi, D.S. Abbasnejad, E.H. Nezami, Deep Drawing of Aluminum Alloys Using a Novel

Hydroforming Tooling, Mater. Manuf. Process. 26 (2011) 796–801. doi:10.1080/10426911003720722.

[54] M. Ahmetoglu, J. Hua, S. Kulukuru, T. Altan, Hydroforming of sheet metal using a viscous pressure

medium, J. Mater. Process. Technol. 146 (2004) 97–107. doi:10.1016/S0924-0136(03)00849-5.

[55] M. Zampaloni, N. Abedrabbo, F. Pourboghrat, Experimental and numerical study of stamp

hydroforming of sheet metals, Int. J. Mech. Sci. 45 (2003) 1815–1848.

doi:10.1016/J.IJMECSCI.2003.11.006.

[56] L.H. Lang, J. Danckert, K.B. Nielsen, Analysis of key parameters in sheet hydroforming combined with

stretching forming and deep drawing, Proc. Inst. Mech. Eng. Part B J. Eng. Manuf. 218 (2004) 845–856.

doi:10.1243/0954405041486145.

[57] S. Yuan, Z. He, G. Liu, New Developments of Hydroforming in China, Mater. Trans. 53 (2012) 787–

795. doi:10.2320/matertrans.MF201122.

[58] L.H. Lang, Z.R. Wang, D.C. Kang, S.J. Yuan, S.H. Zhang, J. Danckert, K.B. Nielsen, Hydroforming

highlights: sheet hydroforming and tube hydroforming, J. Mater. Process. Technol. 151 (2004) 165–177.

doi:10.1016/J.JMATPROTEC.2004.04.032.

[59] B.-S. Kang, B.-M. Son, J. Kim, A comparative study of stamping and hydroforming processes for an

automobile fuel tank using FEM, Int. J. Mach. Tools Manuf. 44 (2004) 87–94.

doi:10.1016/J.IJMACHTOOLS.2003.08.009.

## Page 50

ACCEPTED MANUSCRIPT

[60] M. Tolazzi, Hydroforming applications in automotive: a review, Int. J. Mater. Form. 3 (2010) 307–310.

doi:10.1007/s12289-010-0768-2.

[61] A. KOCAŃDA, H. SADŁOWSKA, Automotive component development by means of hydroforming,

Arch. Civ. Mech. Eng. 8 (2008) 55–72. doi:10.1016/S1644-9665(12)60163-0.

[62] L. Lang, J. Danckert, K.B. Nielsen, Investigation into the effect of pre-bulging during hydromechanical

MANUSCRIPT ACCEPTED

deep drawing with uniform pressure onto the blank, Int. J. Mach. Tools Manuf. 44 (2004) 649–657.

doi:10.1016/J.IJMACHTOOLS.2003.11.004.

[63] S. Matsubara, Incremental backward bulge forming of a sheet metal with a hemispherical head tool-a

study of a numerical control forming system II, Journal-Japan Soc. Technol. Plast. 35 (1994) 1311.

[64] W.C. Emmens, G. Sebastiani, A.H. van den Boogaard, The technology of Incremental Sheet Forming-A

brief review of the history, J. Mater. Process. Technol. 210 (2010) 981–997.

doi:10.1016/j.jmatprotec.2010.02.014.

[65] K. Jackson, J. Allwood, The mechanics of incremental sheet forming, J. Mater. Process. Technol. 209

(2009) 1158–1174. doi:10.1016/J.JMATPROTEC.2008.03.025.

[66] P.A.F. Martins, N. Bay, M. Skjoedt, M.B. Silva, Theory of single point incremental forming, CIRP Ann.

57 (2008) 247–252. doi:10.1016/J.CIRP.2008.03.047.

[67] S.B.M. Echrif, M. Hrairi, Materials and Manufacturing Processes Research and Progress in Incremental

Sheet Forming Processes, (2018). doi:10.1080/10426914.2010.544817.

[68] B.T. Araghi, G.L. Manco, M. Bambach, G. Hirt, Investigation into a new hybrid forming process:

Incremental sheet forming combined with stretch forming, CIRP Ann. 58 (2009) 225–228.

doi:10.1016/J.CIRP.2009.03.101.

[69] K. Jawale, J.F. Duarte, A. Reis, B. Silva, ARTICLE IN PRESS Microstructural investigation and

lubrication study for single point incremental forming of copper, Int. J. Solids Struct. 21 (2017) 25–0.

doi:10.1016/j.ijsolstr.2017.09.018.

[70] N.G. Azevedo, J.S. Farias, R. Pereira Bastos, P. Teixeira, J.P. Davim, R.J. Alves De Sousa, Lubrication

Aspects during Single Point Incremental Forming for Steel and Aluminum Materials, Int. J. Precis. Eng.

Manuf. 16 (n.d.) 1–7. doi:10.1007/s12541-015-0079-0.

[71] Y.H. Ji, J.J. Park, Formability of magnesium AZ31 sheet in the incremental forming at warm

temperature, J. Mater. Process. Technol. 201 (2008) 354–358.

doi:10.1016/J.JMATPROTEC.2007.11.206.

[72] S. Mahabunphachai, M. Koç, Investigations on forming of aluminum 5052 and 6061 sheet alloys at

warm temperatures, Mater. Des. 31 (2010) 2422–2434. doi:10.1016/J.MATDES.2009.11.053.

[73] J. Lin, Y. Liu, T.A. Dean, A Review on Damage Mechanisms, Models and Calibration Methods under

Various Deformation Conditions, Int. J. Damage Mech. 14 (2005) 299–319.

doi:10.1177/1056789505050357.

## Page 51

ACCEPTED MANUSCRIPT

[74] G. Chen, F. Lin, S. Yao, F. Han, B. Wei, Y. Zhang, Constitutive behavior of aluminum alloy in a wide

temperature range from warm to semi-solid regions, (2016). doi:10.1016/j.jallcom.2016.02.254.

[75] P.F. Bariani, S. Bruschi, A. Ghiotti, F. Michieletto, Hot stamping of AA5083 aluminium alloy sheets,

CIRP Ann. 62 (2013) 251–254. doi:10.1016/J.CIRP.2013.03.050.

[76] N.R. Harrison, P.A. Friedman, J. Pan, Warm forming die design, Part III: Design and validation of a

MANUSCRIPT ACCEPTED

warm forming die, J. Manuf. Process. 20 (2015) 356–366. doi:10.1016/J.JMAPRO.2015.01.006.

[77] N. Abedrabbo, F. Pourboghrat, J. Carsley, Forming of aluminum alloys at elevated temperatures – Part 1:

Material characterization, Int. J. Plast. 22 (2006) 314–341. doi:10.1016/J.IJPLAS.2005.03.005.

[78] Z. Shi, Y. Wang, J. Lin, T. Dean, D. Balint, M. Stanton, D. Watson, An investigation, using standard

experimental techniques, to determine FLCs at elevated temperature for aluminium alloys, (2012).

[79] H.S. Kim, M. Koç, Numerical investigations on springback characteristics of aluminum sheet metal

alloys in warm forming conditions, J. Mater. Process. Technol. 204 (2008) 370–383.

doi:10.1016/J.JMATPROTEC.2007.11.059.

[80] H. Takuda, K. Mori, I. Masuda, Y. Abe, M. Matsuo, Finite element simulation of warm deep drawing of

aluminium alloy sheet when accounting for heat conduction, J. Mater. Process. Technol. 120 (2002)

412–418. doi:10.1016/S0924-0136(01)01180-3.

[81] M. Kumar, C. Poletti, H.P. Degischer, Precipitation kinetics in warm forming of AW-7020 alloy, Mater.

Sci. Eng. A. 561 (2013) 362–370. doi:10.1016/J.MSEA.2012.10.031.

[82] J. MA, H. YANG, H. LI, D. WANG, G. LI, Tribological behaviors between commercial pure titanium

sheet and tools in warm forming, Trans. Nonferrous Met. Soc. China. 25 (2015) 2924–2931.

doi:10.1016/S1003-6326(15)63918-8.

[83] O.A. Gali, A.R. Riahi, A.T. Alpas, The tribological behaviour of AA5083 alloy plastically deformed at

warm forming temperatures, Wear. 302 (2013) 1257–1267. doi:10.1016/J.WEAR.2012.12.048.

[84] G. Palumbo, L. Tricarico, Numerical and experimental investigations on the Warm Deep Drawing

process of circular aluminum alloy specimens, J. Mater. Process. Technol. 184 (2007) 115–123.

doi:10.1016/j.jmatprotec.2006.11.024.

[85] P.J. Bolt, N.A.P.M. Lamboo, P.J.C.M. Rozier, Feasibility of warm drawing of aluminium products, J.

Mater. Process. Technol. 115 (2001) 118–121. doi: https://doi.org/10.1016/S0924-0136(01)00743-9

[86] L. Lang, P. Du, B. Liu, G. Cai, K. Liu, Pressure rate controlled unified constitutive equations based on

microstructure evolution for warm hydroforming, J. Alloys Compd. 574 (2013) 41–48.

doi:10.1016/j.jallcom.2013.03.134.

[87] G. Palumbo, A. Piccininni, P. Guglielmi, G. Di Michele, Warm HydroForming of the heat treatable

aluminium alloy AC170PX, J. Manuf. Process. 20 (2015) 24–32. doi:10.1016/J.JMAPRO.2015.09.012.

[88] P. Groche, R. Huber, J. Dörr, D. Schmoeckel, Hydromechanical Deep-Drawing of Aluminium-Alloys at

Elevated Temperatures, CIRP Ann. 51 (2002) 215–218. doi:10.1016/S0007-8506(07)61502-9.

## Page 52

ACCEPTED MANUSCRIPT

[89] G. Palumbo, V. Piglionico, A. Piccininni, P. Guglielmi, L. Tricarico, Evaluation of the optimal working

conditions for the warm sheet HydroForming taking into account the yielding condition, Mater. Des. 91

(2016) 411–423. doi:10.1016/J.MATDES.2015.11.113.

[90] H.S. Kim, M. Koç, J. Ni, Determination of appropriate temperature distribution for warm forming of

aluminum alloys, Trans. NAMRC/SME. 32 (2004) 573–580.

MANUSCRIPT ACCEPTED

[91] J.R. Duflou, B. Callebaut, J. Verbert, H. De Baerdemaeker, Laser Assisted Incremental Forming:

Formability and Accuracy Improvement, CIRP Ann. 56 (2007) 273–276.

doi:10.1016/J.CIRP.2007.05.063.

[92] G. Fan, L. Gao, G. Hussain, Z. Wu, Electric hot incremental forming: A novel technique, Int. J. Mach.

Tools Manuf. 48 (2008) 1688–1692. doi:10.1016/J.IJMACHTOOLS.2008.07.010.

[93] D.K. Xu, B. Lu, T.T. Cao, H. Zhang, J. Chen, H. Long, J. Cao, Enhancement of process capabilities in

electrically-assisted double sided incremental forming, Mater. Des. 92 (2016) 268–280.

doi:10.1016/j.matdes.2015.12.009.

[94] G. Ambrogio, L. Filice, G.L. Manco, Warm incremental forming of magnesium alloy AZ31, CIRP Ann.

57 (2008) 257–260. doi:10.1016/J.CIRP.2008.03.066.

[95] P.E. Krajewski, J.G. Schroth, Overview of Quick Plastic Forming Technology, Mater. Sci. Forum. 551–

552 (2007) 3–12. doi:10.4028/www.scientific.net/MSF.551-552.3.

[96] P.E. Krajewski, J.G. Schroth, Quick Plastic Forming of aluminium alloys, in: Superplast. Form. Adv.

Met. Mater., Elsevier, 2011: pp. 272–303. doi:10.1533/9780857092779.3.272.

[97] G. Giuliano, Superplastic Forming of Advanced Metallic Materials, 2011.

doi:10.1533/9780857092779.3.327.

[98] Y.M. Hwang, H.S. Lay, Study on superplastic blow-forming in a rectangular closed-die, J. Mater.

Process. Technol. 140 (2003) 426–431. doi:10.1016/S0924-0136(03)00729-5.

[99] S.B. Prabu, K.A. Padmanabhan, Aluminum-Lithium Alloys: Chapter 8. Superplasticity in and

Superplastic Forming of Aluminum–Lithium Alloys, Elsevier Inc. Chapters, 2013.

[100] A.V. Mikhaylovskaya, A.D. Kotov, A.V. Pozdniakov, V.K. Portnoy, A high-strength aluminium-based

alloy with advanced superplasticity, J. Alloys Compd. 599 (2014) 139–144.

doi:10.1016/J.JALLCOM.2014.02.061.

[101] J. Lin, T.A. Dean, R.P. Garrett, A.D. Foster, Process for forming metal alloy sheet components, (2008).

https://www.google.ch/patents/WO2008059242A2?cl=en.

[102] M.S. Mohamed, A.D. Foster, J. Lin, D.S. Balint, T.A. Dean, Investigation of deformation and failure

features in hot stamping of AA6082: Experimentation and modelling, Int. J. Mach. Tools Manuf. 53

(2012) 27–38. doi:10.1016/J.IJMACHTOOLS.2011.07.005.

[103] R.P. Garrett, J. Lin, T.A. Dean, An investigation of the effects of solution heat treatment on mechanical

properties for AA 6xxx alloys: experimentation and modelling, Int. J. Plast. 21 (2005) 1640–1657.

## Page 53

ACCEPTED MANUSCRIPT

doi:10.1016/J.IJPLAS.2004.11.002.

[104] T. Maeno, K.-I. Mori, R. Yachi, Hot stamping of high-strength aluminium alloy aircraft parts using

quick heating, CIRP Ann , 66 (2017) 269-272. doi:10.1016/j.cirp.2017.04.117.

[105] S. Toros, F. Ozturk, I. Kacar, Review of warm forming of aluminum–magnesium alloys, J. Mater.

Process. Technol. 207 (2008) 1–12. doi:10.1016/J.JMATPROTEC.2008.03.057.

MANUSCRIPT ACCEPTED

[106] W.C. Emmens, G. Sebastiani, A.H. Van Den Boogaard, The technology of Incremental Sheet

Formingâ€”A brief review of the history, J. Mater. Process. Tech. 210 (2010) 981–997.

doi:10.1016/j.jmatprotec.2010.02.014.

[107] K.F. Zhang, S.S. Jiang, Superplastic Forming, in: Compr. Mater. Process., Elsevier, 2014: pp. 371–392.

doi:10.1016/B978-0-08-096532-1.00527-6.

[108] M. Kumar, N.G. Ross, Influence of temper on the performance of a high-strength Al-Zn-Mg alloy sheet

in the warm forming processing chain, J. Mater. Process. Technol. 231 (2016) 189–198.

doi:10.1016/j.jmatprotec.2015.12.026.

[109] W. Huo, L. Hou, Y. Zhang, J. Zhang, Warm formability and post-forming microstructure/property of

high-strength AA 7075-T6 Al alloy, Mater. Sci. Eng. A. 675 (2016) 44–54.

doi:10.1016/J.MSEA.2016.08.054.

[110] W. Hui, L. Ying-Bing, P. Friedman, C. Ming-He, G. Lin, Warm forming behavior of high strength

aluminum alloy AA7075, Trans. Nonferrous Met. Soc. China. 22 (2012) 1–7. doi:10.1016/S1003-

6326(11)61131-X.

[111] S. Mahabunphachai, M. Koç, Investigations on forming of aluminum 5052 and 6061 sheet alloys at

warm temperatures, Mater. Des. 31 (2009) 2422–2434. doi:10.1016/j.matdes.2009.11.053.

[112] X. Fan, Z. He, W. Zhou, S. Yuan, Formability and strengthening mechanism of solution treated Al–Mg–

Si alloy sheet under hot stamping conditions, J. Mater. Process. Technol. 228 (2016) 179–185.

doi:10.1016/J.JMATPROTEC.2015.10.016.

[113] H. Karbasian, A.E. Tekkaya, A review on hot stamping, J. Mater. Process. Technol. 210 (2010) 2103–

2118. doi:10.1016/J.JMATPROTEC.2010.07.019.

[114] K. Mori, T. Maeno, H. Yamada, H. Matsumoto, 1-Shot hot stamping of ultra-high strength steel parts

consisting of resistance heating, forming, shearing and die quenching, Int. J. Mach. Tools Manuf. 89

(2015) 124–131. doi:10.1016/J.IJMACHTOOLS.2014.10.008.

[115] J.N. Rasera, K.J. Daun, C.J. Shi, M. D’Souza, Direct contact heating for hot forming die quenching,

Appl. Therm. Eng. 98 (2016) 1165–1173. doi:10.1016/J.APPLTHERMALENG.2015.12.142.

[116] E. Afshin, M. Kadkhodayan, An experimental investigation into the warm deep-drawing process on

laminated sheets under various grain sizes, Mater. Des. 87 (2015) 25–35.

doi:10.1016/J.MATDES.2015.07.061.

[117] M. Kumar, N. Sotirov, C.M. Chimani, Investigations on warm forming of AW-7020-T6 alloy sheet, J.

## Page 54

ACCEPTED MANUSCRIPT

Mater. Process. Tech. 214 (2014) 1769–1776. doi:10.1016/j.jmatprotec.2014.03.024.

[118] C. Hartl, Research and advances in fundamentals and industrial applications of hydroforming, J. Mater.

Process. Technol. 167 (2005) 383–392. doi:10.1016/J.JMATPROTEC.2005.06.035.

[119] H. Choi, M. Koç, J. Ni, Determination of optimal loading profiles in warm hydroforming of lightweight

materials, J. Mater. Process. Technol. 190 (2007) 230–242. doi:10.1016/J.JMATPROTEC.2007.02.040.

MANUSCRIPT ACCEPTED

[120] R. Verma, J.T. Carter, Quick Plastic Forming of a Decklid Inner Panel with Commercial AZ31

Magnesium Sheet, in: 2006. doi:10.4271/2006-01-0525.

[121] X. Fan, Z. He, P. Lin, S. Yuan, Microstructure, texture and hardness of Al–Cu–Li alloy sheet during hot

gas forming with integrated heat treatment, JMADE. 94 (2016) 449–456.

doi:10.1016/j.matdes.2016.01.001.

[122] Z.B. Wang, Z.B. He, X.B. Fan, L. Zhou, Y.L. Lin, S.J. Yuan, High temperature deformation behavior of

friction stir welded 2024-T4 aluminum alloy sheets, J. Mater. Process. Technol. 247 (2017) 184–191.

doi:10.1016/J.JMATPROTEC.2017.04.015.

[123] Y. Luo, S.G. Luckey, P.A. Friedman, Y. Peng, Development of an advanced superplastic forming

process utilizing a mechanical pre-forming operation, Int. J. Mach. Tools Manuf. 48 (2008) 1509–1518.

doi:10.1016/J.IJMACHTOOLS.2007.12.010.

[124] G. Luckey Jr., P. Friedman, K. Weinmann, Design and experimental validation of a two-stage

superplastic forming die, J. Mater. Process. Technol. 209 (2009) 2152–2160.

doi:10.1016/J.JMATPROTEC.2008.05.019.

[125] N. Li, Z.T. Shao, J.G. Lin, T.A. Dean, Investigation of uniaxial tensile properties of AA6082 under

HFQ® conditions, in: Key Eng. Mater., Trans Tech Publ, 2016: pp. 337–344.

[126] M. Ganapathy, N. Li, J. Lin, M. Abspoel, D. Bhattacharjee, A Novel Grip Design for High-Accuracy

Thermo-Mechanical Tensile Testing of Boron Steel under Hot Stamping Conditions, Exp. Mech. (2017)

1–16. doi:10.1007/s11340-017-0333-8.

[127] S. Bruschi, T. Altan, D. Banabic, P.F. Bariani, A. Brosius, J. Cao, A. Ghiotti, M. Khraisheh, M.

Merklein, A.E. Tekkaya, Testing and modelling of material behaviour and formability in sheet metal

forming, (2014). doi:10.1016/j.cirp.2014.05.005.

[128] M. Merklein, J. Lecher, V. Gödel, S. Bruschi, A. Ghiotti, A. Turetta, Mechanical Properties and Plastic

Anisotropy of the Quenchenable High Strength Steel 22MnB5 at Elevated Temperatures, Key Eng.

Mater. 344 (2007) 79–86. doi:10.4028/www.scientific.net/KEM.344.79.

[129] H. Swift, Plastic instability under plane stress, J. Mech. Phys. Solids. 1 (1952) 1–18.

[130] Z. Marciniak, K. Kuczyński, Limit strains in the processes of stretch-forming sheet metal, Int. J. Mech.

Sci. 9 (1967) 609IN1613-612IN2620.

[131] A. Hannon, P. Tiernan, A review of planar biaxial tensile test systems for sheet metal, J. Mater. Process.

Technol. 198 (2008) 1–13.

## Page 55

ACCEPTED MANUSCRIPT

[132] P.F. Bariani, S. Bruschi, A. Ghiotti, A. Turetta, Testing formability in the hot stamping of HSS, (n.d.).

doi:10.1016/j.cirp.2008.03.049.

[133] Z. Shao, N. Li, J. Lin, T. Dean, Formability evaluation for sheet metals under hot stamping conditions

by a novel biaxial testing system and a new materials model, Int. J. Mech. Sci. 120 (2017) 149–158.

doi:10.1016/J.IJMECSCI.2016.11.022.

MANUSCRIPT ACCEPTED

[134] L. Wang, M. Strangwood, D. Balint, J. Lin, T.A. Dean, Formability and failure mechanisms of AA2024

under hot forming conditions, Mater. Sci. Eng. A. 528 (2011) 2648–2656.

doi:10.1016/J.MSEA.2010.11.084.

[135] O. El Fakir, L. Wang, D. Balint, J.P. Dear, J. Lin, T.A. Dean, Numerical study of the solution heat

treatment, forming, and in-die quenching (HFQ) process on AA5754, Int. J. Mach. Tools Manuf. 87

(2014) 39–48. doi:10.1016/j.ijmachtools.2014.07.008.

[136] K. Zheng, D.J. Politis, J. Lin, T.A. Dean, An experimental and numerical investigation of the effect of

macro-textured tool surfaces in hot stamping, Int. J. Mater. Form. 10 (2017) 241–254.

doi:10.1007/s12289-015-1273-4.

[137] H. Gao, T. Weng, J. Liu, C. Li, Z. Li, L. Wang, Hot stamping of an Al-Li alloy: a feasibility study,

Manuf. Rev. 3 (2016) 9. doi:10.1051/mfreview/2016006.

[138] K. Zheng, D.J. Politis, J. Lin, T.A. Dean, A study on the buckling behaviour of aluminium alloy sheet in

deep drawing with macro-textured blankholder, Int. J. Mech. Sci. 110 (2016) 138–150.

doi:10.1016/j.ijmecsci.2016.03.011.

[139] K. Zheng, J. Lee, J. Lin, T.A. Dean, A buckling model for flange wrinkling in hot deep drawing

aluminium alloys with macro-textured tool surfaces, Int. J. Mach. Tools Manuf. 114 (2017) 21–34.

doi:10.1016/j.ijmachtools.2016.12.008.

[140] K. Zheng, J. Lee, D.J. Politis, N. Li, J. Lin, T.A. Dean, An analytical investigation on the wrinkling of

aluminium alloys during stamping using macro-scale structural tooling surfaces, Int. J. Adv. Manuf.

Technol. 92 (2017) 481–495. doi:10.1007/s00170-017-0121-8.

[141] K.L. Zheng, L. Zhu, D.J. Politis, J.G. Lin, T.A. Dean, An Analytical and Numerical Investigation on

Flange Wrinkling Behavior in Warm Forming Process of AA5754 Using Macro-Textured Tool Design,

Key Eng. Mater. 716 (2016) 586–594. doi:10.4028/www.scientific.net/KEM.716.586.

[142] Y. Dong, K. Zheng, J. Fernandez, X. Li, H. Dong, J. Lin, Experimental investigations on hot forming of

AA6082 using advanced plasma nitrocarburised and CAPVD WC: C coated tools, J. Mater. Process.

Technol. 240 (2017) 190–199. doi:10.1016/J.JMATPROTEC.2016.09.023.

[143] K. Zheng, Y. Dong, H. Dong, J. Fernandez, T.A. Dean, Investigation of the lubrication performance

using WC: C coated tool surfaces for hot stamping AA6082, Procedia Eng. 207 (2017) 711–716.

[144] Y. Dong, K. Zheng, J. Fernandez, G. Fuentes, X. Li, H. Dong, Tribology and hot forming performance

of self-lubricious NC/NiBN and NC/WC:C hybrid composite coatings for hot forming die, J. Mater.

Process. Technol. 252 (2018) 183–190. doi:10.1016/J.JMATPROTEC.2017.09.025.

## Page 56

ACCEPTED MANUSCRIPT

[145] K. Ji, O. El Fakir, H. Gao, L. Wang, Determination of Heat Transfer Coefficient for Hot Stamping

Process, Mater. Today Proc. 2 (2015) S434–S439. doi:10.1016/J.MATPR.2015.05.059.

[146] L. Ying, T. Gao, M. Dai, P. Hu, Investigation of interfacial heat transfer mechanism for 7075-T6

aluminum alloy in HFQ hot forming process, Appl. Therm. Eng. 118 (2017) 266–282.

doi:10.1016/J.APPLTHERMALENG.2017.02.107.

MANUSCRIPT ACCEPTED

[147] X. Liu, K. Ji, O. El Fakir, H. Fang, M.M. Gharbi, L. Wang, Determination of the interfacial heat transfer

coefficient for a hot aluminium stamping process, J. Mater. Process. Technol. 247 (2017) 158–170.

doi:10.1016/J.JMATPROTEC.2017.04.005.

[148] W. Xiao, B. Wang, K. Zheng, J. Zhou, J. Lin, A study of interfacial heat transfer and its effect on

quenching when hot stamping AA7075, Arch. Civ. Mech. Eng. 18 (2018) 723–730.

doi:10.1016/J.ACME.2017.12.001.

[149] X. Liu, O. El Fakir, L. Meng, X. Sun, X. Li, L. Wang, Effects of lubricant on the IHTC during the hot

stamping of AA6082 aluminium alloy: Experimental and modelling studies, J. Mater. Process. Technol.

255 (2018) 175–183. doi:10.1016/J.JMATPROTEC.2017.12.013.

[150] Z. Shi, L. Wang, M. Mohamed, D.S. Balint, J. Lin, M. Stanton, D. Watson, T.A. Dean, A new design of

friction test rig and determination of friction coefficient when warm forming an aluminium alloy,

Procedia Eng. 207 (2017) 2274–2279. doi:10.1016/J.PROENG.2017.10.994.

[151] A. Yanagida, A. Azushima, Evaluation of coefficients of friction in hot stamping by hot flat drawing

test, CIRP Ann. 58 (2009) 247–250. doi:10.1016/J.CIRP.2009.03.091.

[152] J. Lin, Fundamentals of materials modelling for metals processing technologies: theories and

applications, World Scientific Publishing Co Inc, 2015.

[153] W. Ramberg, W.R. Osgood, Description of stress-strain curves by three parameters, (1943).

[154] J. Chakrabarty, Theory of plasticity, Butterworth-Heinemann, 2012.

[155] E. Voce, The relationship between stress and strain for homogeneous deformation, J Inst Met. 74 (1948)

537–562.

[156] J.W. Yoon, F. Barlat, R.E. Dick, M.E. Karabin, Prediction of six or eight ears in a drawn cup based on a

new anisotropic yield function, Int. J. Plast. 22 (2006) 174–193. doi:10.1016/J.IJPLAS.2005.03.013.

[157] R. Hill, A Theory of the Yielding and Plastic Flow of Anisotropic Metals, Proc. R. Soc. A Math. Phys.

Eng. Sci. 193 (1948) 281–297. doi:10.1098/rspa.1948.0045.

[158] A.N. Bramley, P.B. Mellor, Plastic flow in stabilized sheet steel, Int. J. Mech. Sci. 8 (1966) 101–114.

doi:10.1016/0020-7403(66)90069-5.

[159] R.J. Hill, Crystal structure refinement and electron density distribution in diaspore, Phys. Chem. Miner.

5 (1979) 179–200. doi:10.1007/BF00307552.

[160] R. Hill, Constitutive modelling of orthotropic plasticity in sheet metals, J. Mech. Phys. Solids. 38 (1990)

405–417. doi:10.1016/0022-5096(90)90006-P.

## Page 57

ACCEPTED MANUSCRIPT

[161] R. Hill, A user-friendly theory of orthotropic plasticity in sheet metals, Int. J. Mech. Sci. 35 (1993) 19–

- doi:10.1016/0020-7403(93)90061-X.

[162] W.F. Hosford, A generalized isotropic yield criterion, J. Appl. Mech. 39 (1972) 607–609.

[163] F. Barlat, D.J. Lege, J.C. Brem, A six-component yield function for anisotropic materials, Int. J. Plast. 7

(1991) 693–712. doi:10.1016/0749-6419(91)90052-Z.

MANUSCRIPT ACCEPTED

[164] F. Barlat, R.C. Becker, Y. Hayashida, Y. Maeda, M. Yanagawa, K. Chung, J.C. Brem, D.J. Lege, K.

Matsui, S.J. Murtha, S. Hattori, Yielding description for solution strengthened aluminum alloys, Int. J.

Plast. 13 (1997) 385–401. doi:10.1016/S0749-6419(97)80005-8.

[165] F. Barlat, J.C. Brem, J.W. Yoon, K. Chung, R.E. Dick, D.J. Lege, F. Pourboghrat, S.-H. Choi, E. Chu,

Plane stress yield function for aluminum alloy sheets—part 1: theory, Int. J. Plast. 19 (2003) 1297–1319.

doi:10.1016/S0749-6419(02)00019-0.

[166] A.M. Habraken, Modelling the plastic anisotropy of metals, Arch. Comput. Methods Eng. 11 (2004) 3–

- doi:10.1007/BF02736210.

[167] T.B. Stoughton, J.W. Yoon, Anisotropic hardening and non-associated flow in proportional loading of

sheet metals, Int. J. Plast. 25 (2009) 1777–1817. doi:10.1016/J.IJPLAS.2009.02.003.

[168] T.B. Stoughton, A non-associated flow rule for sheet metal forming, Int. J. Plast. 18 (2002) 687–714.

doi:10.1016/S0749-6419(01)00053-5.

[169] E.-H. Lee, T.B. Stoughton, J.W. Yoon, A yield criterion through coupling of quadratic and non-

quadratic functions for anisotropic hardening with non-associated flow rule, Int. J. Plast. 99 (2017) 120–

143. doi:10.1016/J.IJPLAS.2017.08.007.

[170] J.-H. Yoon, O. Cazacu, J. Whan Yoon, R.E. Dick, Earing predictions for strongly textured aluminum

sheets, Int. J. Mech. Sci. 52 (2010) 1563–1578. doi:10.1016/J.IJMECSCI.2010.07.005.

[171] S.C. Tang, Z.C. Xia, F. Ren, Application of the Radial Return Method to Compute Stress Increments

From Mroz’s Hardening Rule, J. Eng. Mater. Technol. 123 (2001) 398. doi:10.1115/1.1395022.

[172] H.-C. Wu, Anisotropic plasticity for sheet metals using the concept of combined isotropic-kinematic

hardening, Int. J. Plast. 18 (2002) 1661–1682. doi:10.1016/S0749-6419(01)00060-2.

[173] K. Chung, M.-G. Lee, D. Kim, C. Kim, M.L. Wenner, F. Barlat, Spring-back evaluation of automotive

sheets based on isotropic-kinematic hardening laws and non-quadratic anisotropic yield functions: Part I:

theory and formulation, Int. J. Plast. 21 (2005) 861–882. doi:10.1016/J.IJPLAS.2004.05.016.

[174] M.-G. Lee, D. Kim, C. Kim, M.L. Wenner, R.H. Wagoner, K. Chung, Spring-back evaluation of

automotive sheets based on isotropic-kinematic hardening laws and non-quadratic anisotropic yield

functions: Part II: characterization of material properties, Int. J. Plast. 21 (2005) 883–914.

doi:10.1016/J.IJPLAS.2004.05.015.

[175] M.-G. Lee, D. Kim, C. Kim, M.L. Wenner, K. Chung, Spring-back evaluation of automotive sheets

based on isotropic–kinematic hardening laws and non-quadratic anisotropic yield functions, part III:

## Page 58

ACCEPTED MANUSCRIPT

applications, Int. J. Plast. 21 (2005) 915–953. doi:10.1016/J.IJPLAS.2004.05.014.

[176] A. Taherizadeh, D.E. Green, A. Ghaei, J.-W. Yoon, A non-associated constitutive model with mixed

iso-kinematic hardening for finite element simulation of sheet metal forming, Int. J. Plast. 26 (2010)

288–309. doi:10.1016/J.IJPLAS.2009.07.003.

[177] A. Taherizadeh, D.E. Green, J.W. Yoon, Evaluation of advanced anisotropic models with mixed

MANUSCRIPT ACCEPTED

hardening for general associated and non-associated flow metal plasticity, Int. J. Plast. 27 (2011) 1781–

1802. doi:10.1016/J.IJPLAS.2011.05.001.

[178] H.L. Xing, C.W. Wang, K.F. Zhang, Z.R. Wang, Recent development in the mechanics of

superplasticity and its applications, J. Mater. Process. Technol. 151 (2004) 196–202.

doi:10.1016/j.matprotec.2004.04.039.

[179] G.R. Johnson, W.H. Cook, A constitutive model and data for metals subjected to large strains, high

strain rates and high temperatures, in: Proc. 7th Int. Symp. Ballist., The Netherlands, 1983: pp. 541–547.

[180] A.S. Khan, S. Huang, Experimental and theoretical study of mechanical behavior of 1100 aluminum in

the strain rate range 10−5−104s−1, Int. J. Plast. 8 (1992) 397–424. doi:10.1016/0749-6419(92)90057-J.

[181] A.S. Khan, H. Zhang, L. Takacs, Mechanical response and modeling of fully compacted nanocrystalline

iron and copper, Int. J. Plast. 16 (2000) 1459–1476. doi:10.1016/S0749-6419(00)00023-1.

[182] H. Shi, A.J. McLaren, C.M. Sellars, R. Shahani, R. Bolingbroke, Constitutive equations for high

temperature flow stress of aluminium alloys, Mater. Sci. Technol. 13 (1997) 210–216.

doi:10.1179/mst.1997.13.3.210.

[183] F.J. Zerilli, R.W. Armstrong, Dislocation‐mechanics‐based constitutive relations for material

dynamics calculations, J. Appl. Phys. 61 (1987) 1816–1825. doi:10.1063/1.338024.

[184] J. Talamantes-Silva, M.F. Abbod, E.S.P. Cabrera, I.C. Howard, J.H. Beynon, C.M. Sellars, D.A.

Linkens, Microstructure modelling of hot deformation of Al–1%Mg alloy, Mater. Sci. Eng. A. 525

(2009) 147–158. doi:10.1016/J.MSEA.2009.06.046.

[185] C.. Sellars, Q. Zhu, Microstructural modelling of aluminium alloys during thermomechanical processing,

Mater. Sci. Eng. A. 280 (2000) 1–7. doi:10.1016/S0921-5093(99)00648-6.

[186] Y.C. Lin, M.-S. Chen, J. Zhong, Prediction of 42CrMo steel flow stress at high temperature and strain

rate, Mech. Res. Commun. 35 (2008) 142–150. doi:10.1016/J.MECHRESCOM.2007.10.002.

[187] D.L. Preston, D.L. Tonks, D.C. Wallace, Model of plastic deformation for extreme loading conditions, J.

Appl. Phys. 93 (2003) 211–220. doi:10.1063/1.1524706.

[188] G.Z. Voyiadjis, A.H. Almasri, A physically based constitutive model for fcc metals with applications to

dynamic hardness, Mech. Mater. 40 (2008) 549–563. doi:10.1016/J.MECHMAT.2007.11.008.

[189] S.R. Bodner, Y. Partom, Constitutive Equations for Elastic-Viscoplastic Strain-Hardening Materials, J.

Appl. Mech. 42 (1975) 385. doi:10.1115/1.3423586.

[190] R.L. Goetz, V. Seetharaman, Modeling dynamic recrystallization using cellular automata, Scr. Mater. 38

## Page 59

ACCEPTED MANUSCRIPT

(1998) 405–413.

[191] J. Lin, Y. Liu, A set of unified constitutive equations for modelling microstructure evolution in hot

deformation, J. Mater. Process. Technol. 143 (2003) 281–285.

[192] J. Lin, T.A. Dean, Modelling of microstructure evolution in hot forming using unified constitutive

equations, J. Mater. Process. Technol. 167 (2005) 354–362. doi:10.1016/j.jmatprotec.2005.06.026.

MANUSCRIPT ACCEPTED

[193] J. Lin*, Y. Liu, D.C.J. Farrugia, M. Zhou, Development of dislocation-based unified material model for

simulating microstructure evolution in multipass hot rolling, Philos. Mag. 85 (2005) 1967–1987.

[194] J. Lin, M. Mohamed, D. Balint, T.A. Dean, The development of continuum damage mechanics-based

theories for predicting forming limit diagrams for hot stamping applications, Int. J. Damage Mech. 23

(2014) 684–701.

[195] J. Lin, B.H. Cheong, X. Yao, Universal multi-objective function for optimising superplastic-damage

constitutive equations, in: J. Mater. Process. Technol., 2002: pp. 199–205. doi:10.1016/S0924-

0136(02)00311-4.

[196] B.H. Cheong, Modelling of microstructural and damage evolution in superplastic forming, (2002). PhD

thesis, University of Birmingham, UK.