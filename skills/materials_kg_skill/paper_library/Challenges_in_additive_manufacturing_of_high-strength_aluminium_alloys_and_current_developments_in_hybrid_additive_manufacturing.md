## Page 1

International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Contents lists available at ScienceDirect

International Journal of Lightweight Materials and Manufacture

journal homepage: https://www.sciencedirect.com/journal/ international-journal-of-lightweight-materials-and-manufacture

Original Article

Challenges in additive manufacturing of high-strength aluminium alloys and current developments in hybrid additive manufacturing

Sadettin C. Altıparmak, Victoria A. Yardley, Zhusheng Shi*, Jianguo Lin

Department of Mechanical Engineering, Imperial College London, London SW7 2AZ, UK

a r t i c l e i n f o

a b s t r a c t

Article history: Received 22 October 2020 Received in revised form

## 17 December 2020

Accepted 19 December 2020 Available online 29 December 2020

Additive Manufacturing (AM) processes, also known as 3D printing, enable geometrically complex parts to be produced layer by layer on the basis of three-dimensional (3D) data generated either by scanning physical objects or using design software. Compared to conventional manufacturing processes, AM offers the elimination of production steps, allowing rapid and relatively easy prototyping of physical objects from 3D model designs, and reproduction of existing objects. Over the last two decades, AM processes have become widespread for the manufacturing of complex-shaped components in numerous industrial sectors, one of their main areas of application being in the aerospace industry. This sector makes extensive use of high-strength aluminium alloys because of their high strength-to-weight and stiffness- to-weight ratios and excellent machinability. However, the applicability of AM processes to high-strength aluminium alloys is still limited by the presence of several types of non-negligible issues and defects in additively manufactured (AMed) aluminium components. Over the years, signiﬁcant research efforts have been directed at minimising or eliminating these defects and thereby expanding the range of ap- plications of AM in high-strength aluminium alloys. This paper reviews the state of the art in AM of high- strength aluminium alloys for aerospace. The focus is on defects and issues in AMed 2xxx and 7xxx series alloys and recent developments in novel hybrid AM processes to minimise or eliminate the defects. © 2020 The Authors. Publishing services by Elsevier B.V. on behalf of KeAi Communications Co. Ltd. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/

Keywords: Hybrid additive manufacturing High strength aluminium alloys 3D printing Light weighting Aerospace Defects

4.0/).

## 1. Introduction

strength-to-weight ratio and lightweighting, and lower material usage as part complexity increases. For these reasons, the aero- space industry has already adopted AMed components on a large scale [2].

High-strength Al alloys are widely used for manufacturing structural components in the aerospace industry because of their excellent strength-to-weight and stiffness-to-weight ratios as well as good machinability. The geometrical complexity of many aerospace components can result in challenges in fabrication when traditional subtractive manufacturing methods are used. AM processes, however, lend themselves to application in this ﬁeld because of the low volume, high value and geometrical complexity of the components to be manufactured. In addition, AM processes enable part consolidation, i.e. a reduction in the total number of components in the aircraft, via the design and manufacture of parts with more complex topologies [1]. The beneﬁts of part consolidation include lower production cost and part failure risk, better product performance including high

The reduction in the number of aerospace parts and overall aircraft weight results in two major environmental beneﬁts. These are: (i) reduced material wastage and energy consumption during fabrication (cradle-to-gate), and (ii) an increase in the fuel efﬁ- ciency of the ﬁnished aircraft, leading to a lower environmental footprint when in operation [3]. Reduction in the number of parts in assembly using AM processes also reduces the number of tools in the inventory and the overall production costs. As an example of this, Airbus went from 126 hydraulic housing tank parts manu- factured by conventional processes to a single AMed part [4]. The GE aviation company reported that a nozzle comprising 20 parts was consolidated into one AM unit, reducing the weight by 25%. This company also achieved a reduction from a total of 855 parts produced using conventional manufacturing processes to 12 consolidated AMed parts, resulting in reduced aircraft weight and up to 20% increase in fuel efﬁciency [5].

- Corresponding author.

E-mail address: zhusheng.shi@imperial.ac.uk (Z. Shi). Peer review under responsibility of Editorial Board of International Journal of Lightweight Materials and Manufacture.

The buy-to-ﬂy ratio, which is the ratio of the weight of the raw material to the weight of the ﬁnal component, is one of the main

## Page 2

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

parameters governing the production cost of aerospace components. This ratio can be between 20:1 and 40:1 for turbine blades and thin- walled structures, corresponding to a considerable raw material wastage [6]. However, it is possible to achieve a nearly ideal buy-to- ﬂy ratio (1:1) using AM processes due to the geometrical freedom in design, considerably reducing material wastage during processing. Maintenance, including the periodic replacement of mechanical parts, is a requirement for all aircraft. AM processes offer rapid pro- duction of on-demand replacement parts for installation and ship- ment to meet short delivery deadlines. This capability reduces the maintenance lead time and associated costs for a range of aerospace components [7]. For the aforementioned reasons, AM processes are some of the most suitable manufacturing methods for use in the aerospace industry. However, the use of AM in this sector is still limited by the existence of certain types of defects that affect the quality of AMed components made from high-strength Al alloys. Another critical issue is the lack of fully established, globally accepted quality standards for AMed components, which restricts the use of AM processes in the aerospace industry [8].

52900:2015), the commercially available AM processes can be divided into seven main types: material extrusion (ME), powder bed fusion (PBF), directed energy deposition (DED), sheet lamina- tion (SL), vat photopolymerisation (VP), material jetting (MJ) and binder jetting (BJ) [13,14]. The distinctive features of the seven main AM process types are summarised in Table 1, which considers materials, advantages and drawbacks, typical ranges of building volume, which determines the maximum dimensions of AMed objects, and approximate resolution, which is the minimum dimension that can be printed.

The AM processes that are widely applied for Al alloys include powder bed fusion, directed energy deposition and sheet lamina- tion. In the PBF process, parts are formed by spreading thin layers of powdered Al alloy by roller in an atmosphere that has been evac- uated and then backﬁlled with an inert protective gas such as argon (Ar) or nitrogen (N). The powder is then melted to produce a solid layer. The computer-controlled fabrication platform is gradually lowered along the Z-axis after the production of each successive layer, enabling the spreading of the subsequent Al powder layer ([18]; see Fig. 1(a) for illustration of the platform and roller). PBF processes can be subcategorised into PBF-Laser (PBF-L), where the powder layers are sintered using an applied laser, and PBF-Electron Beam (PBF-EB) processes, in which the powder is melted by an electron beam rastered by electromagnetic coils. The former pro- cess is shown schematically in Fig. 1(a). Commonly used PBF pro- cesses include direct metal laser sintering (DMLS), selective laser melting (SLM), selective laser sintering (SLS) and electron beam melting (EBM). Among these processes, SLM is regarded as the most promising for producing engineering components, although its principal limitation is the size of the powder bed [19]. SLM processes have been applied in the literature in the high-strength Al alloys AA2022, AA2024, AA2219, AA7050 and AA7075 with the aim of extending the processability of these alloys. However, it has been found that AA7xxx series alloys, in particular, are difﬁcult to produce using SLM because of their high reﬂectivity, low laser ab- sorptivity and high cracking sensitivity during processing (refer to Ref. [29] for detailed information about these challenges). There is therefore still a need to develop these processes further in high- strength Al alloys to achieve defect-free parts with high structural integrity [30].

Signiﬁcant research has been carried out over the last two de- cades to (i) develop more efﬁcient AM processes for cost reduction and quality enhancement, and (ii) minimise the defects in AMed Al alloy components for improved structural integrity [2]. A major result of this research has been the development of novel tech- niques, such as hybrid additive manufacturing (hybrid-AM) pro- cesses, to extend the applicability of AM processes for high- strength Al alloys. Hybrid manufacturing processes, consisting of multiple operations, for example joining and subtractive processes, have been developed for speciﬁc applications and requirements. Hybrid-AM is a type of hybrid manufacturing in which an AM process is combined with one or more other processes (usually other AM operations and/or conventional subtractive manufacturing) to give improvements in the ﬁnal product over and above what could be achieved either by AM alone or by conven- tional manufacturing [9,10]. Over the past decade, processes, ma- chines and multi-materials (the use of two or more materials at the same time) have been combined with and incorporated into each other in hybrid-AM processes, to enhance part quality, mechanical properties and performance [11] and the functionality of primary AM processes [12]. However, only a small number of studies have investigated the capabilities of hybrid-AM processes and there is no review of current developments in hybrid-AM technology for high- strength Al alloys, which was the main motivation for writing this paper. Thus, the principal focus of this paper is to critically review the research on defects occurring in AM of high-strength Al alloys and on methods developed to minimise or eliminate these defects, particularly new hybrid-AM processes, and then to provide sug- gestions for eliminating these defects by addressing hybrid-AM solutions. This paper consists of six sections. In Section 2, AM processes for Al alloys are reviewed, and related studies on the subtopics of the aerospace market and suitability studies for AM of Al alloys are introduced. Section 3 covers the main limitations and defects encountered during AM of high-strength Al alloys, focus- sing on the 2xxx and 7xxx Al alloy series and methods to minimise or eliminate the defects. Section 4 presents a review of hybrid-AM processes and recent developments in the hybrid-AM of Al alloys, with particular focus on the high-strength alloys. The discussion presents an outlook for AM and hybrid-AM processes. Finally, the main conclusions drawn from this study and suggestions made by the authors are summarised.

Directed energy deposition (DED) (Fig. 1(b)) is an AM process in which a thermal energy source (focused laser, plasma or electron beam) is used to melt the feedstock material, which in Al alloys is either in the form of wire or powder, during deposition. Melting occurs along a path deﬁned by the thermal energy source. In Al alloys, a protective gas, e.g. Ar or N, is used to protect against the formation of an Al oxide scale. The DED process enables desired features to be added to existing components and near-net-shaped components to be produced on a ﬂat substrate [34]. The most widely applied DED processes are wire þ arc AM (WAAM) and lens- engineered net shaping (LENS) processes. In these processes, a moveable Ar-protected (also called Ar-shielded) wire welder is robotically directed to produce desired parts without the produc- tion size limitation that results from limited building volumes in the majority of other AM processes. In a study conducted at Cran- ﬁeld University, Al wire alloys made of AA2024, AA4043 and AA5087 enabled the production of components of excellent quality up to 10 m in length [35].

In the sheet lamination (SL) process (Fig. 1(c)), thin metallic sheets are combined by means of an adhesive (laminated object manufacturing, LOM) or by welding using ultrasound (ultrasonic AM, UAM) [16]. This process also involves cutting using an applied laser, and components produced using SL processes usually have a lower dimensional accuracy than those produced with the other AM processes mentioned above [36]. However, the SL process

## 2. Additive manufacturing processes for aluminium alloys

According to the International Organization for Standardization/ American Society for Testing and Materials Standards (ISO/ASTM

## Page 3

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Table 1 Comparison of the main AM processes.

Resolution (mm) Ref.

AM Processes Materials Advantages Drawbacks Building Volume (mm)

100e10,000 [15e19]

Material Extrusion

Polymers Composites Ceramics

Inexpensive, enables manufacture of functional parts, scalable

Vertical anisotropy, step- structured poor surface ﬁnish, low resolution

Small to medium X  900 Y  600 Z  900

(ME)

Powder Bed Fusion

Metals Polymers Composites

High resolution and building speed, inexpensive, printing multiple parts, powder bed acts as support structure

High power requirement, poor structural integrity, limited scalability, dependent on powder characteristics, poor reusability of unsintered powder

Small X ¼ 200e300 Y ¼ 200e300 Z ¼ 200e350

50e100 [15e17, 19, 20,27]

(PBF)

Directed Energy

Metals Hybrid High-quality parts, ideal for repair applications, grain structure controllability

Limited material options, delicate balance between building speed and surface quality

Adjustable X ¼ 600e3000 Y ¼ 500e3500 Z ¼ 350e5000

100e10,000 [15e17, 19, 28]

Deposition (DED)

200e300 [15e17, 19]

Sheet Lamination

Metals Ceramics Polymers Hybrid

Relatively high building speed, easy material handling, low cost

Post-processing requirement, part quality highly dependent on adhesives

Small X ¼ 150e250 Y ¼ 200 Z ¼ 100e150

(SL)

Vat Photo polymer-

Photo-polymers (epoxides & acrylates)

Production of large parts, excellent surface quality and process accuracy

Material limitation (only photopolymer), slow build speed, short shelf life, costly precursors

Medium X < 2100 Y < 700 Z < 800

0.1e100 [15e19, 21, 22]

isation (VP)

10e25 [15e19, 23, 24]

Material Jetting

Biologicals Polymers Ceramics Composites Hybrid

Multiple colours and material parts, low waste, high accuracy of droplet deposition

Support material requirement, material limitation (photopolymers and thermoset resins), restricted to low-strength applications

Small X  300 Y  200 Z  200

(MJ)

| Binder | Jetting | (BJ) | Metals | Hybrid | Low | cost | and | high | building | Post-processing | Small | to | large | ~100 | [15e19, | 25, |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | Polymers | Ceramics | speed, | large |  | build | volume, | requirement, | of X | 4000 |  |  | 26] |  |
|  |  |  | Composites |  | design | freedom |  | (no | support | parts with | Y | 2000 |  |  |  |  |

allows manufacturers to swap build materials while printing, enabling the production of composite materials. In the mechanism of LOM, sequential layers are cut with a laser source or mechanical cutter with precision. Then, the layers are bonded to each other on top of a base plate by means of a normal force applied by a sono- trode, which is a tool that generates ultrasonic vibrations to achieve bonding by pressing the layers together to facilitate adhesion (see Fig. 1(c) for illustration of base plate and sonotrode). The process enables the removal and recycling of excess materials before bonding, and is suitable for the thermal bonding of not only metallic materials but also ceramics. However, the achievable dimensional accuracy in LOM is lower than that in PBF, and LOM is therefore not recommended for the production of parts with complex shapes [13]. The UAM process is used for bonding Al foils previously printed as separate layers. In the mechanism of UAM, subtractive computer numeric control (CNC) milling (for dimen- sional accuracy) and ultrasonic seam welding processes are com- bined to laminate the Al foils to achieve the desired shape [37]. UAM has the distinction of being the only AM process which can produce metal components at low process temperatures [38]. However, strength and geometrical accuracy in the accumulative direction is considerably lower and harder to control than those in the rolling and vibration directions ([33]; see Fig.1(c) for deﬁnitions of these directions).

signiﬁcantly starting from the 2008 ﬁnancial crisis, and the worldwide market size exceeded $5 billion in 2015 [39]. This in- crease was associated with an increasing interest in AM-based ac- tivities, and AM processes have been used in the major sectors of manufacturing industry, including aerospace, dental/medical, en- ergy, consumer products and automotive industries [16]. In order to highlight the current AM market size and anticipated growth, data from the latest report published by 3D HUBS [40] in 2019, covering historic data between 2013 and 2018, and forecast data between 2018 and 2023, is shown in Fig. 2. This graph was prepared on the basis of data collected from six independent reports (Wohler's Associates, SmarTech, MarketsAndMarkets, ReportLinker, ResearchAndMarkets and IDC) released in 2018 examining the AM market size. The column for each year represents the total sales of AM systems, software, services and materials and is an average of the values given in the six reports. The values from the individual reports for the average annual revenue in 2018 are given in Fig. 2; it can be seen that these range between $9.3 and $11.5 billion with an average AM market size of $10.2 billion. From 2013 to 2017, the AM market size grew at a rate of 24.7%. From 2018 onwards, annual market growth is projected by analysts to vary between 18.2% and 27.2% in conjunction with 23.5% compound annual growth rate (CAGR) to 2023. This represents an approximate doubling of the global AM market size every three years until 2023.

The aerospace industry has been one of the leading sectors and major players in the AM market in the past decade. The market for AMed components in the aerospace industry can be categorised into (1) non-metallic (commonly polymer, wood and transparent plastic) and (2) metallic non-critical and mission-critical compo- nents (engine parts, propellers, turbine blades) [1]. As an example of the use of AMed components in aircraft, Boeing produced more

### 2.1. Aerospace market for additive manufacturing of aluminium

alloys

The overall market trend of AM processes has been charac- terised by remarkable growth rates in recent decades. The revenue generated by AM, including materials and systems, has grown

## Page 4

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 1. Main types of AM process for Al alloys: (a) Powder Bed Fusion [31], (b) Directed Energy Deposition [32], (c) Sheet Lamination [33].

Fig. 2. AM market size and forecast between 2013 and 2023 [40].

than 200 unique-shaped mission-critical and non-critical AMed components in 2015, to be used in ten different Boeing aircraft production programmes. More than 300 AMed components were also incorporated in the twin GE9X engine of the Boeing 777 including the fuel nozzle tip and inducer [41]. High-strength lightweight Al alloys have been used extensively by aerospace companies to achieve fuel efﬁciency and reduce the weight of their

aircraft [42]. As an example of this, high-strength lightweight Al alloys including AA2524-T3, AA7055-T77, AA7150-T77 and AA2024-T3 (in the fuselage construction) were predominantly used in the Boeing 777, as shown in Fig. 3 [42]. Similarly, a weight saving of 20%, thanks to the use of AMed high-strength lightweight Al alloy components in aircraft structures, resulted in 10e12% increase in fuel efﬁciency in the Boeing 787 Dreamliner aircraft. In 2017,

## Page 5

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

density and adding scandium and zirconium to promote grain reﬁnement (Fig. 4(e)) [54].

The grain structure in laser melting-based AM processes is highly dependent on the scanning strategy and parameters; using lower power and slower scanning gives a faster cooling rate thereby leading to the formation of ﬁner microstructures. In the DED pro- cess, the power that can be applied per unit area is lower than in PBF or SL. This gives a lower degree of epitaxial grain growth and less material melting. The rate of powder ﬂow is also a user- dependent process parameter in DED, making it easier to control the microstructure, thus enabling high quality AMed parts. How- ever, an increase in the thickness of the total deposited layer makes it more difﬁcult to achieve a ﬁne microstructure in DED [56].

### 2.3. Suitability of aluminium alloys for additive manufacturing

Suitability analysis is a procedure used to determine the suit- ability of systems, such as techniques, methods, process parameters and materials, for desired processes, i.e. whether the system can meet the requirements of the process. In this regard, suitability analysis for AM of Al alloys has been applied in a small number of studies to determine whether selected process parameters and methods of application could meet the requirements of the main processes. As an example of material suitability analysis for an AM process, Mauduit et al. [57] investigated the suitability of several Al alloys (AA1050, AA2017, AA2219, AA5083, AA6061, AA7020, AA7075, AlMg14 and AlSi10Mg) for the Powder Bed Fusion - Laser (PBF-L) process, by considering parameters such as the operation mode, the maximum temperature reached with respect to the evaporation temperature of the chemical elements in the alloys, hot cracking and metallurgical quality. In their study, the most suitable operating mode for powder bed laser melting of Al alloys was determined to be the conduction mode, due to the lower energy requirement in this process. Al alloys containing Mg and Zn were determined to be unsuitable for use in PBF-L processes because of the low evaporation temperatures of these elements, unlike man- ganese (Mn). Intergranular cracks were detected for AA2017, AA2219, AA5083, AA6061, AA7020 and AA7075 using scanning electron microscopy (SEM) (Fig. 5), whereas crack-free micro- structures were only observed for AA1050, AlMg14 and AlSi10Mg alloys (Fig. 6). AA2017, AA2219, AA5083, AA6061, AA7020 and AA7075 displayed hot intergranular cracking and thus were deemed unsuitable for PBF-L processes.

Fig. 3. Material usage in Boeing 777 aircraft (Data from: [44]).

Boeing aimed to use 1000 AMed components in each 787 Dream- liner aircraft in order to potentially save up to $3 million per aeroplane [43].

### 2.2. Physical metallurgy of aluminium alloys processed by additive

manufacturing

Heat-treatable aluminium alloys, such as 2xxx and 7xxx series, are strengthened by the addition of alloying elements that form ﬁne intermetallic precipitates on ageing. The conventional pro- cessing route for these alloys consists of casting, homogenisation, a combination of hot working, cold working and annealing then a ﬁnal solutionising and ageing treatment [45]. Additive manufacturing processes, however, introduce additional ther- momechanical cycles into the processing route. If the AM process involves melting, the kinetics of solidiﬁcation play an important role in the evolution of the microstructure. The strength of parts produced by AM processes involving melting is usually lower than that achieved using conventional manufacturing processes [46], as a result of the coarse columnar grain microstructure introduced during the melting and solidiﬁcation cycles [47]. This micro- structure results in anisotropy in mechanical properties and contains metallurgical defects such as solidiﬁcation cracks. The degree of columnar grain growth is signiﬁcantly dependent on the temperature distribution and on the thermal gradient between the surface and the bottom of the melt pool. As material solidiﬁes, it tends to form epitaxially on the grains of previously deposited layers, resulting in columnar grain formation. A high thermal gradient decreases the constitutional supercooling ahead of the growing grains, which increases the tendency to columnar grain growth [48].

As an example of suitability analysis of an AM process for a desired process requirement, Neto [58] analysed the suitability of the wire þ arc AM (WAAM) process for manufacturing of large aerospace components. The inﬂuences of peening, deposition strategy and side rolling on the microstructure, hardness and porosity of AA2319 and AA4043 were analysed in the study. Thin and thick Al alloy walls were produced using AA4043 and AA2319 wires. For thick Al walls, a parallel-oscillation strategy was deter- mined to be suitable for deposition because this gave a lower likelihood of defect formation and enabled better control of heat input. A six-metre-long aerospace structure containing AA2319 and AA4043 ﬁller wires was successfully produced applying this strat- egy using six-axis Kuka robots (KUKA AG, Germany). It was shown that the WAAM process was suitable for manufacturing large Al aerospace components.

To achieve a desirable ﬁne equiaxed grain microstructure in material melting-based AM processes, such as PBF, that is free form solidiﬁcation cracks [49], two methods can be applied: (i) Equiaxed solidiﬁcation (Fig. 4(a)) can be induced in the vicinity of the melt pool surface formed in PBF (Fig. 4(b)) by controlling the cooling rate, such that the grains at the bottom of the melt pool form epitaxially on the equiaxed grains, (ii) Alternatively, post- processing, consisting of a large deformation followed by heat treatment, can initiate recrystallisation leading to replacement of large, deformed grains with ﬁne equiaxed grains following equi- axial growth (Fig. 4(c)) [50]. Fig. 4(d) shows the large columnar grains, strongly oriented in the direction of the thermal gradient, that can be formed by PBF on an Al alloy. A ﬁne, equiaxed micro- structure was produced in SLM of AA7075 using a high energy

Fixter et al. [59] investigated the suitability of AA2024 for WAAM processes for producing large Al alloy components, and the suitability of high-strength AleCueMg alloys such as AA2024, AA2139 and AA2319 for WAAM processes focusing on the Mg content in AA2024 feedstock wire. In their study, the highest tensile properties were achieved for 45 kN rolled AA2024-T6, with 415 MPa yield strength (YS), 500 MPa ultimate tensile

## Page 6

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 4. Microstructural features of AM-processed Al alloys: (a) Illustration of columnar growth [51], (b) Simpliﬁed illustration of PBF-L process [52], (c) Illustration of equiaxed growth [53], (d) Columnar grain microstructure of AA6063 [54], (e) EBSD maps of Zr and Sc-alloyed AA7075 at 375 J/mm3 energy density [55].

Fig. 5. SEM micrographs of intergranular crack formation of PBF-L processed AA2017, AA2219, AA5083, AA6061, AA7020 and AA7075 [57].

Fig. 6. SEM micrographs of intergranular crack-free PBF-L processed AA1050, AlMg14 and AlSi10Mg [57].

strength (UTS), and 10% elongation after subsequent heat treat- ments and porosity control. A texture-free and relatively ﬁne grain structure was achieved in as-built AA2024 samples even though AA2024 had previously been considered an unsuitable

alloy for welding. The suitability of AA2024 wire deposition for WAAM processes for producing large Al components has thus been demonstrated, subject to adequate heat treatment and porosity control.

## Page 7

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

## 3. Limitations and defects in additively manufactured high-

strength aluminium alloys

Several factors limit the AM processability of high-strength Al alloys and adoption of this technology for high-strength Al alloy aerospace components. The main ones of these are metallurgical surface defects occurring during AM processing, insufﬁciency in qualiﬁcation and certiﬁcation (Q&C) procedures and in globally accepted standards, and difﬁculties in mechanical testing and veriﬁcation of these alloys. Moreover, currently only very few Al alloys can be properly AMed, whereas the overwhelming majority of more than 5500 available alloys cannot, due to the generation of undesirable microstructures displaying relatively large columnar grains [60]. In particular, 2xxx and 7xxx series alloys are difﬁcult to process by AM due to solidiﬁcation-related issues resulting from the thermomechanical cycles taking place during AM processes. These alloys necessitate a modiﬁcation in their chemical compo- sition to overcome this issue [61]. Various types of defects have been observed in AMed 2xxx and 7xxx high-strength Al alloy products. To eliminate or avoid the defects and overcome pro- cessing difﬁculties, there is a great interest in process development for these alloys [62]. In this section, the main factors limiting the AM processability of high-strength Al alloys and the adoption of AM processes for producing high-strength Al alloy aerospace compo- nents are ﬁrst reviewed. Then, the main types of defects in AM of high-strength aerospace Al alloys are reviewed, and ﬁnally the methods to minimise or eliminate these defects are presented.

Fig. 7. Maximum achievable dimensional accuracies in some AM processes (Data from: [16,17]).

developments in methodologies focusing on AM-speciﬁc process- ing issues.

Recently, a number of standards related to metal AM have been established; however, only a few of these, including SAE AS9100 and MSFC-STD-3716, are applicable to AM and hybrid-AM for aerospace applications [8]. Because the insufﬁciency in globally accepted standards hinders the adoption of AM and hybrid-AM, manufacturers have focussed on developing such standards to extend the adoption of these processes for Al alloys in the aero- space industry. Existing mechanical testing and veriﬁcation methods may not be applicable to high-strength Al components processed by AM and hybrid-AM. For example, non-destructive testing to investigate defects, such as void formation, gas inclu- sion and cracks, occurring during AM processing can be problem- atic because of the complexity of AM processes in which thermal, chemical and physical phenomena take place simultaneously. As the criticality of aerospace components processed by AM is antic- ipated to increase, more efforts need to be made to develop new speciﬁc testing procedures for AMed components considering the unique outcomes of AM processing, such as anisotropy in me- chanical properties [68].

### 3.1. Limitations

There are several reasons why AM processes have not been used to a greater extent to produce structural components from high- strength Al alloys for the aerospace industry. AM processes are limited by (1) component size and (2) production speed, which is about 40 mm3/h [63] and are thus not yet competitive in the pro- duction of large aerospace components. For instance, the largest aerospace part produced by AM processes weighed about 750 kg and was 4.7 m in length, 1.7 m in width and 0.5 m in height. This part was intended to serve as a demonstrator of the use of AM in producing components for next-generation Boeing 777x jets. However, a comparison between the length of this part (5.3 m) and the Boeing 747 wingspan (64.3 m) shows the production size gap that need to be closed [64]. Two of the most critical priorities for aerospace are safety assurance and risk management, which necessitate high precision and consistency in aerospace compo- nents. Only a few of the currently available AM processes for metals can produce components with dimensional tolerances of 30e40 mm, as shown in Fig. 7. However, the dimensional tolerance for components demanded by aerospace companies is generally less than 10 mm. Therefore, the desired dimensional accuracy of aerospace components cannot be achieved every time, and the machining of excessive parts to achieve the required dimensions then results in an additional manufacturing step and cost [65].

### 3.2. Defects

Several types of defects occur in AMed parts of 2xxx and 7xxx high-strength Al alloys due to the conditions of manufacture and the properties of the alloys themselves. Common defects include cracking, porosity, balling and satellite generation, oxidation and evaporation of volatile alloying elements.

#### 3.2.1. Cracking

Crack formation occurs during AM processing for several reasons, including the presence of porosity (acting as crack initiation sites; see Fig. 8(a)), and the effects of heating and so- lidiﬁcation during the manufacturing process. Cracking during AM processing of Al alloys can be categorised into liquation and solidiﬁcation cracking [69]. Liquation is the selective melting of certain components of the microstructure, as heat is applied. For example, second-phase particles with low melting points or grain boundaries with a high degree of segregation may have a signif- icantly lower melting point than the matrix and thus begin to melt locally, leading to decohesion at these sites. Propensity to liquation cracking is associated with the large concentration of

The Q&C requirement increases in parallel with the increase in the criticality level of aerospace components, i.e. is of great importance for mission-critical components such as engine parts, propellers and turbine blades. The lack of Q&C and limitations in the mechanical testing and veriﬁcation of AMed Al alloy compo- nents hinder the adoption of AM processes for these components [66]. Q&C rules for the application of AM in the aerospace industry are still being developed. The principal complication regarding certiﬁcation guidelines is a lack of knowledge regarding the failure mechanisms, particularly fatigue failure, of additively manufac- tured aerospace components [67]. The lack of Q&C can be overcome by combining the existing proven methodologies with

## Page 8

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 8. Cracking in AMed parts: (a) SEM microscopy of hot cracking in SLMed AA7075 with 500 W laser power and 1200 mm/s scanning speed [60], (b) Porosity formation and hot crack initiations due to porosity of SLMed AA7075 [60].

alloying elements and high thermal conductivity characteristic of heat-treatable Al alloys, as well as a high laser power and/or high scanning speed. Solidiﬁcation cracking, by contrast, occurs during the last stages of solidiﬁcation, when there is insufﬁcient liquid ﬂow to ﬁll in the gaps between the solidiﬁed metal, which oc- cupies a smaller volume than the liquid. This type of cracking is associated with a large solidiﬁcation range (DT ¼ TliquiduseTsolidus) [70]. Solidiﬁcation cracking is a very common phenomenon in the AM of high-strength Al alloys, particularly for AA2xxx [71]. As a result of the cracking sensitivity during rapid solidiﬁcation of high-strength Al alloys, crack formation has been investigated in several studies on the AM of alloys such as AA2024 [62,72], AA7050 [30] and AA7075 [49,60,73], with the aim of eliminating crack generation. During the solidiﬁcation of these alloys, columnar grains propagate in the direction of the thermal gradient in conjunction with shrinkage along grain boundaries, resulting in crack formation. Solidiﬁcation crack formation and propagation can be observed in the last stage of solidiﬁcation along the grain boundaries [30].

associated with the melting and sintering processes. Droplet splashing and a poor level of wettability during AM processes of high-strength Al alloys can cause the balling phenomenon as well. When a sufﬁcient level of melting in the lower melt pool is ach- ieved, balling tends to be suppressed [77]. Satellite generation is another surface defect that is slightly different from balling as regards microstructure and morphology. A satellite surface defect, unlike a ball, comprises several particles stuck to the surface layer. Therefore, satellite formation is highly dependent on the scanning strategy and parameters [78]. In the study of Aboulkhair et al. [79], satellite formation in SLMed AlSi10Mg was observed less at a scanning speed of 250 mm/s than at 500 mm/s or 750 mm/s. The considerable amount of balling and satellite generation observed after carrying out SLM with a 750 mm/s laser scanning speed in AlSi10Mg alloy is illustrated in Fig. 9(a).

#### 3.2.4. Oxidation

Another problem lowering the quality of AMed components exposed to laser melting is oxidation during layer-by-layer build- ing, laser metal deposition and sintering (Fig. 9(b)). The thermo- dynamic stability of Al sesquioxide makes the removal of oxide ﬁlm generated on the surface of Al alloy powder difﬁcult. Louvis et al. [81] investigated the mechanism of oxide scale formation at various points of the melt pool through laser melting of AA6061 and Ale12Si alloys. In their study, the oxide scale located on the upper melt pool surface evaporated after a laser beam had been applied. The Marangoni force, which stirs the melt pool, was also deter- mined to be the most likely reason for the disruption of the oxide scale. Oxide scale remained at the sides of the melt pool, resulting in regional porosity. It is not possible to completely ﬁll the cham- bers in which parts are fabricated with protective gases, and 0.1e0.2% oxygen remains because of the air gaps within Al alloy powders [79]. In AM processes, oxidation can occur in each of the scanned layers in addition to on the top surface of parts. The quality of Al alloy parts produced by means of laser melting can be adjusted by controlling the oxide ﬁlm formation. Oxidation also has an impact on the powder agglomeration of alloys in AM processes in which laser melting is applied. Because of this, Al alloy powders are nonuniformly spread by roller and the melt pool is dislocated in every roller pass, leading to a decrease in the structural integrity and accuracy of AMed parts (see Fig. 1(a) for the illustration of the roller and section 2 on powder spreading). Accordingly, the fusion and wetting of the different regions of Al alloy components is controlled by either disassociation or disruption of the oxides, instead of by the melting of the different regions. Monitoring the level of oxygen in building volumes can protect the process from explosion, particularly in safety-critical AM applications. For this

#### 3.2.2. Porosity

Porosity is one of the most common metallurgical defects in AM of high-strength Al alloys, particularly when a laser is involved. It can be classiﬁed into shrinkage pores, gas pores and fusion errors. Several factors are associated with porosity formation, such as the scanning technology, hot cracking, scanning speed and the pro- tective gases used. Even if the process parameters are optimised, a certain level of porosity can still be observed [74]. In the SLM process, the common types of pores formed are keyhole and metallurgical pores. These form after laser scanning leaves gas bubbles trapped under the part surface. Keyhole pores (>100 mm in size and irregularly shaped) are mostly formed at fast laser scan- ning speeds, whereas metallurgical pores (<100 mm in size and spherical) are observed at slow scanning speeds [75]. Other types of pores can occur because of incomplete melting of Al alloy powders or improper adhesion between printed Al layers. Kaufmann et al. [60] reported the initiation of hot cracking of AA7075 originating from pores (Fig. 8(b)).

#### 3.2.3. Balling and satellite generation

Considering the principle of minimisation of surface energy, liquid metal in AM processes may shrink into a spherical geometry due to surface tension when the contact with the substrate is poor. This sphere formation is termed balling [76]. As a result of the poor contact on the surfaces of Al alloys resulting from balling, rough surfaces can be observed on solidiﬁed layers giving rise to low part quality. Balling in AM of high-strength Al alloys is commonly

## Page 9

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 9. Surface defects of AMed parts: (a) Balling of high strength AlSi10Mg in SLM at 750 mm/s scanning speed [80], (b) SEM image of oxide ﬁlm morphology of SLMed AA6061 [81].

purpose, oxygen analysers allow manufacturers to control the ox- ygen level in building volumes [82].

are used can be linked to the generation of high residual stresses. A consideration of the most suitable scanning strategy is neces- sary to decrease the generation of residual stresses during fast solidiﬁcation of high-strength Al alloys [83,84]. It has been sug- gested that the most appropriate method of crack elimination is modiﬁcation of the composition of crack-susceptible Al alloys by in-situ alloying during processing. Additional alloying elements such as zirconium (Zr) can be added to the molten pool composition in order to narrow the temperature range of solid- iﬁcation [29].

#### 3.2.5. Evaporation of volatile alloying elements

In AM processes where a relatively high power density is applied, selective evaporation of certain elements in alloy compositions can occur if the melting points of theseelements are lower than thatof the base metal of the powdered alloy. The changes in the compositions resulting from evaporation can alter corrosion resistance, mechanical properties and solidiﬁcation structure [69]. Studies have predomi- nantly focussed on the evaporation of volatile alloying elements, e.g. Zn, Mg and lithium (Li), during SLM and PBF-L processing of high- strength Al alloys, with the aim of extending the processability of thesealloys.Mauduitet al.[57] assessed thesuitabilityof severalhigh- strength Al alloys for use in PBF-L. The changes in chemical compo- sition after the PBF-L process are shown in Table 2; note, particularly, the signiﬁcant changes in Zn and Mg content highlighted in bold.

The mode of melting is another key factor for AM of these Al alloys. The crack density is dependent on the melting mode applied, which affects the geometrical properties of the last melt pool [60]. Two types of melting mode are employed to melt Al alloys, namely keyhole and conduction modes. In keyhole melting, a high laser energy density is applied to achieve material evaporation, then the evaporated material causes evaporation pressure and forms a depression. If a lower energy density is employed, the mode of material melting is called conduction melting. However, lower laser density can result in partial melting and balling. The keyhole melting mode was thus determined to be the better mode to minimise crack density [80]. Qi et al. [30] pointed out the impor- tance and effects of the selection of keyhole mode for melting Al powders in AM processes in which laser melting is used. The dif- ferences between the keyhole and conduction melting modes in avoiding cracking have been demonstrated by keeping other scanning parameters constant. The keyhole melting mode for SLM of AA7050 resulted in a ﬁner grain structure than that observed with conduction melting (Fig. 10(aec)), and there was less crack propagation along the grain boundaries (Fig. 10(bed)) at the same scanning speed.

### 3.3. Methods for minimising or eliminating defects

It has been shown in several studies on high-strength Al alloys that the production of nearly (95%e99%) defect-free, high-strength Al alloy components is achievable, e.g. by optimisation of process parameters or modiﬁcation of alloy compositions. Additional pro- cess features, such as heat treatment, preheating and carrying out the process in vacuum, have been applied to minimise or eliminate the defects reviewed in Section 3.1, and to improve the mechanical and metallurgical properties of AMed components.

#### 3.3.1. Optimisation of additive manufacturing process parameters

The selection of process parameters and optimisation of those parameters for AM processes signiﬁcantly affect the quality and mechanical and metallurgical properties achieved in the ﬁnal components. These parameters have been optimised in several studies. For instance, cracking in AM processes in which lasers

Preheating of the base plates, also called substrates, is another method used to minimise the residual stresses by reducing the steepness of the thermal gradient; distortions resulting from re- sidual stresses can thereby be minimised [85,86]. To decrease

Table 2 Chemical composition change in high-strength Al alloy compositions after PBF-L process (wt%) (data from: [57]); signiﬁcant changes highlighted in bold type.

| Alloy | State | Zn% | Mg% | Ni% | Mn% | Cu% | Fe% | Cr% | Si% | Ti% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AA2017 | Powder | 0.21 | 0.72 | 0.009 | 0.57 | 4.0 | 0.40 | 0.016 | 0.56 | 0.051 |
|  | After PBF | 0.07 | 0.48 | 0.013 | 0.61 | 3.9 | 0.50 | 0.035 | 0.58 | 0.031 |
| AA7020 | Powder | 4.3 | 1.3 | 0.006 | 0.29 | 0.10 | 0.29 | 0.13 | 0.077 | 0.025 |
|  | After PBF | 3.0 | 1.0 | 0.009 | 0.30 | 0.17 | 0.31 | 0.14 | 0.13 | 0.024 |
| AA7075 | Powder | 5.8 | 2.6 | 0.007 | 0.054 | 1.4 | 0.25 | 0.18 | 0.081 | 0.034 |
|  | After PBF | 3.9 | 2.1 | 0.007 | 0.057 | 1.5 | 0.27 | 0.20 | 0.11 | 0.036 |
| AlSi10Mg | Powder | 0.008 | 0.75 | 0.009 | <0.005 | <0.005 | 0.19 | 0.007 | 10.1 | 0.014 |
|  | After PBF | 0.008 | 0.32 | 0.007 | <0.005 | <0.005 | 0.16 | 0.005 | 10.6 | 0.009 |

## Page 10

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 10. EBSD maps of SLMed AA7050: (a,c) Grain structures and orientations, (b,d) Crack formation [30].

residual stresses and cracking resulting from them, liquid metal can be supplied in order to backﬁll any cracks formed. Inert gases used for shielding are insoluble within liquid metals, so any pores generated can be observed because of the inert gas trapped in the solidiﬁed pools [87]. According to Wang et al. [88], when helium (He) was used as a shielding gas, poorer mechanical properties, particularly ductility, were obtained. The use of either Ar or N for shielding resulted in improved mechanical properties, i.e. 20% and 50% increase in ultimate tensile and yield strength respectively, and doubled the elongation compared to the same process performed without shielding gas.

environment [29]. Even if these approaches are used, AMed parts completely free of oxide scale cannot, so far, be achieved. New techniques are therefore needed to minimise or eliminate oxide scale formation to achieve fully oxide-free AMed Al components [81]. Methods to minimise or eliminate the evaporation of volatile elements with low vapour pressure and melting point include selecting appropriate combinations of scanning speed with a moderate laser power. Then the molten pool temperature during AM processes, in conjunction with the related energy density used, can be adjusted [29].

Koutny et al. [89] investigated the relation between the scanned area and pore generation in the SLM process. An increase in the scanned area in AA2618 resulted in a higher pore density. To pre- vent porosity from occurring, an optimised combination of process parameters including scanning speed, melting mode, powder layer thickness, and laser power can be selected [80]. A high energy density can be beneﬁcial for generating an adequate amount of liquid metal to alleviate balling. Furthermore, a higher temperature results in higher ﬂuidity of liquid metal, thereby increasing the wettability of the solidiﬁed layers [29]. Preheating of substrates can also enhance the wettability between substrate and melt by miti- gating the shrinkage effect during solidiﬁcation of alloys, offering a good level of mechanical bonding [78].

#### 3.3.2. Modiﬁcation of alloy compositions and heat treatments

Alloy compositions can be modiﬁed in combination with heat treatment to overcome some of the defects occurring in AM pro- cesses and achieve fully defect-free components with ﬁne micro- structures. Compositional modiﬁcation by introducing Zr and silicon (Si) to AA2xxx and AA7xxx alloys was assessed in several studies [89e92], with the aim of improving the mechanical prop- erties of these alloys. For instance, tensile tests for Si-modiﬁed AA7075 aged at 160 C for 6 h gave an increase of up to 10% in yield strength and 6.75% in ultimate tensile strength [62]. A similar compositional modiﬁcation approach was also applied to 2xxx high-strength Al alloys. Nie et al. [93] investigated the effects of introduction of Zr on the grain size of AleCueMg alloys while applying high scanning speeds of 83 and 167 mm/s. This resulted in a relatively small grain size and remarkably good mechanical properties; the effect of Zr additions of between 0 wt% and 2.5 wt% on the grain structure are shown in Fig. 11. The increased Zr content allowed desirable mechanical properties to be achieved with higher scanning speeds.

The formation of oxide scale induces surface passivation of the molten pool, leading to the promotion of metallurgical defects, such as porosity. Because of this, it is essential to eliminate the oxide scale formation during the AM processing of Al alloys. Methods that can be applied to prevent scale formation include printing in an evacuated process environment or a sufﬁciently low partial pres- sure of oxygen and the storage of Al alloy powder in a dry and cool

## Page 11

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Fig. 11. EBSD maps of Zr-modiﬁed SLM processed Al-4.24Cu-1.97Mg-0.56Mn alloy: (a) 0 wt% - 83 mm/s, (b) 0.6 wt% - 83 mm/s, (c) 2 wt% - 167 mm/s and (d) 2.5 wt% - 167 mm/s [93].

## 4. Hybrid additive manufacturing processes for aluminium

alloys

category of hybrid-AM comprises several different kinds of ap- proaches to the integration of manufacturing processes and ma- terials, such as: (i) additive and subtractive (AM upon CM), (ii) additive and additive (combination of different AM processes), (iii) subtractive and additive (CM as post-processing for AM), (iv) AM for the repairing of parts, and (v) hybrid machines (single process) [101]. It can be seen from this list and Section 4.2 that in some cases, hybrid-AM involves multiple AM processes and/or AM operations with multiple materials, but in other cases it in- volves a single AM operation coupled with one or more CM processes.

### 4.1. Hybrid manufacturing and hybrid additive manufacturing

The drawbacks and process limitations of additive and con- ventional manufacturing processes have resulted in an increased effort in industry and academia to overcome these challenges. A hybridisation approach to manufacturing processes has been developed, in which different materials, machines and manufacturing processes are combined. The term “hybrid manufacturing” is used somewhat loosely and inconsistently in the literature [94]. According to the International Academy for Pro- duction Engineering (CIRP), the deﬁnition of hybrid manufacturing processes is: ‘Hybrid manufacturing processes are based on the simultaneous and controlled interaction of process mechanisms and/or energy sources/tools having a signiﬁcant effect on the pro- cess performance’ [95]. In this deﬁnition, ‘simultaneous and controlled interaction’ means interaction more or less at the same time and in the same manufacturing zone [95]. During recent years, hybrid manufacturing processes have been implemented in various techniques, such as hybrid plasma deposition and milling [96], hybrid layered manufacturing [97], and 3D welding and milling [98].

Hybrid-AM processes are different from general hybrid manufacturing processes, the main difference being that hybrid manufacturing combines controlled and simultaneously integrated processes into a new set-up for processing in a single production zone. On the other hand, hybrid-AM processes involve sequentially performed discrete operations, e.g. AM of complex-shaped upper cooling channels after the production of a CMed substrate part (AM upon CM). The main goal of applying hybrid-AM processes is to improve part performance, functionality and quality [12], whereas the main focus of hybrid manufacturing processes is improvement of the process [102]. Hybrid-AM processes also enable the mass production of large components with enhanced accuracy and geometrical complexity compared to individual AM processes, improving the process performance and mechanical properties of ﬁnished components [11,95,101]. In Ref. [103], a hybrid-AM process was proposed which allowed the combination of several deposition processes, involving the use of multiple lightweight powder ma- terials, with a CNC milling centre. This enabled laser alloying of hot stamping and forging tool surfaces of easily modiﬁable geometries and decreased abrasive wear on the surfaces.

Hybrid manufacturing processes can be divided into several major types, i.e. hybrid subtractive, hybrid transformative, hybrid additive, hybrid additive þ subtractive, hybrid joining þ subtractive, hybrid additive þ transformative, and hybrid subtractive þ transformative [94], where ‘transformative’ here refers to operations such as rolling. As one of the sub- categories of hybrid manufacturing, hybrid additive manufacturing (hybrid-AM) can be deﬁned as multi-step fabri- cation whereby an AM process is used in conjunction with other production methods (usually a subtractive and/or another AM process) to achieve desired material properties, design and dimensional tolerances of the ﬁnal parts [9,10]. For example, as AM processes still have restricted geometrical accuracy and sur- face quality with respect to conventional manufacturing (CM) processes, CNC machining operations are frequently imple- mented as a post-processing step in hybrid-AM processes to eliminate surface roughness, improve dimensional accuracy, and remove the support structures used in some AM processes. Therefore, hybrid manufacturing approaches are able to produce higher-precision parts than those achievable using either AM alone or conventional manufacturing processes [99,100]. The

### 4.2. Hybrid additive manufacturing process for aluminium alloys

Several hybrid-AM processes for Al alloys have been investi- gated with the aim of eliminating the defects and other issues arising during AM processing. Examples of recently developed hybrid-AM processes for Al alloys, including the subprocesses involved, the alloy(s) used and the beneﬁts achieved, are sum- marised in Table 3. The most widely used AM processes for Al alloys (PBF, DED, SL) have been reviewed in Section 2. Among these, SLM, WAAM and extrusion are the predominant hybrid-AM processes incorporated in the traditional manufacturing production chains for high-strength Al alloys. The main aims of developing SLM,

## Page 12

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

Table 3 Recent studies on hybrid-AM of Al alloys.

Ref. Hybridisation Type

Process Combination

Al or Al-based Alloys Used

Achieved Beneﬁts

[104] Process hybridisation WAAM, cold metal transfer arc AA2319 Near elimination of porosity (only 1.52%), 22.5% grain size reﬁnement [105] Process hybridisation WAAM, laser shock peening AA2319 21.7% average grain size reﬁnement, 72% increase in yield strength [106] Process hybridisation Extrusion AM, butt welding AA1050 High deposition rate, possibility of metallic bonding and processing below material melting point [107] Process hybridisation WAAM, interlayer rolling AleMg4.5, AleCu6.3

More than 99.9% defect-free, near elimination of micropores [77] Process and material hybridisation Selective laser melting, tungsten inert gas

Near elimination of microcracking and microporosity (only 0.8%), excellent tensile properties [108] Process and material hybridisation Selective laser melting, cold spraying Pure Al, Ti6Al4V, Al þ Al2O3

AA2219, ER2319 Al wire

High-quality cohesive and adhesive bonding of functionally graded AleTi6Al4V

Fig. 12. Schematic representation of hybrid-AM processes for high-strength Al alloys: (a) Laser-TIG hybrid-AM [77], (b) hybrid metal extrusion & bonding AM [106].

WAAM and extrusion hybrid-AM processes can be generalised as: (SLM) eliminating metallurgical defects and enhancing mechanical properties, (WAAM) grain reﬁnement and eliminating metallur- gical defects, and (Extrusion) achieving a desired bonding between printed Al alloy layers and increasing the deposition rate.

arc while the metal was being deposited. As a result of simulta- neous vibration of the workpiece and introduction of bending stress, the density of porosity was decreased from 6.66% to 1.52%. Moreover, 22.5% grain size reﬁnement and enhanced tensile strength were achieved from the vibrated sample compared to that of wrought AA2319.

Recently, Wu et al. [77] released a novel hybrid-AM concept called the laser tungsten inert gas (TIG) hybrid-AM process (Fig. 12(a)) in which manufacturing processes including selective laser melting and tungsten inert gas are hybridised. AA2219 high- strength alloy specimens have been produced with this method, using ER2319 Al alloy wire of 1.2 mm diameter. Microcracks were almost eliminated, and very few micropores were detected in the cross-section of the deposited AA2219 specimen (only 0.8% porosity observed at high magniﬁcation). Near elimination of microcracking and microporosity, and improved tensile properties, were achieved using hybrid laser-TIG AM. These improved prop- erties were attributed to uniform copper distribution, ﬁner eutec- tics and semi-coherent q0 phases achieved in the laser zone of AA2219 after processing (refer to Ref. [45] for detailed explanation of the microstructural phenomena involved). Micro-pores formed during AM processes are important defects decreasing the quality of bonding in Al alloys. To control or reduce the pore generation in Al alloys, researchers focused on developing new hybrid-AM pro- cesses to control and reduce porosity occurring in AM of high- strength Al alloys. With this aim, the hybrid-WAAM process is widely applied in high-strength Al alloys. In Ref. [104], a hybrid- WAAM process was proposed in which the AA2319 workpiece was vibrated by alternating the polarity of the cold metal transfer

In a recent study [105], WAAM and laser shock peening were integrated to produce AA2319 with the aim of grain reﬁnement. The average grain size was reduced from 59.7 mm to 46.7 mm, and a notable increase in yield strength, i.e. 72%, was achieved as a result of applying this hybrid-AM process. The study indicated that laser shock peening was a beneﬁcial method to enhance the mechanical properties of WAAM-processed high-strength Al alloys. In Ref. [106], a novel concept called hybrid metal extrusion & bonding (Fig. 12(b)) was presented, which comprised butt welding and extrusion AM. This process enabled the production of nearly net- shaped structures with a relatively high deposition rate, allowing the metallic bonding of consolidated solid-state feedstock to the substrate. The extruder designed in the study enabled the disper- sion of existing and inherent oxide on or within the substrate and the feedstock. As a result of this dispersion, the desired bonding pressure was achieved for the metallic bonding in areas of the bonding surfaces. Gu et al. [107] developed a hybrid-WAAM pro- cess, consisting of WAAM, inter-layer rolling and heat treatment, to enhance the mechanical properties of Al alloys formed using WAAM. In their study, micropores formed during WAAM deposi- tion of AleMg4.5 and AleCu6.3 alloys were minimised by means of interlayer rolling. After rolling, the number and size of the

## Page 13

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

micropores decreased in both alloy types. In some studies, hybrid- AM involving material hybridisation (in this case, different Al al- loys) was conducted to achieve desired mechanical and micro- structural properties of AMed Al parts. For example, a hybrid-AM process has been proposed for the fabrication of functionally graded AleTi6Al4V comprising SLM and cold spraying [108]. In this study, although a large amount of porosity was observed, analysis performed on the fracture surfaces showed high-quality cohesive and adhesive bonding of the AleTi6Al4V parts.

Airbus have made investments in hybrid-AM solutions aiming to minimise or eliminate defects in high-speed and high-volume AM processes while allowing short delivery times.

- Hybrid-AM processes have been increasingly used over the

last decade in an attempt to overcome the limitations and defects of conventional AM. Hybrid processes have been found effective at (i) minimising or eliminating defects occurring in AM, (ii) achieving better mechanical properties and functionality of the ﬁnal parts than is possible in con- ventional AM, (iii) improving process performance and (iv) eliminating AM-related defects. However, hybrid-AM pro- cesses also have their limitations, such as large numbers of tools, higher equipment costs and longer processing times deriving from the number of processes involved. Therefore, economic analyses need to be conducted as part of the planning of proposed hybrid-AM processes.

- As a future development, hybrid-AM processes could be

## 5. Discussion

Fewer studies have investigated hybrid-AM for Al alloys than is the case for steels and composite-based materials. This deﬁciency can be associated with (i) difﬁculties in incorporation of AM tech- nology, (ii) limited applicability of Al alloys because of metallurgical defects and (iii) the lack of certiﬁcation of AM and hybrid-AM- processed Al aerospace components that restricts the adoption of AM processes for these components. Based on a review of recently developed hybrid-AM processes for Al alloys, it can be seen that these processes incorporate AM processes into conventional pro- duction chains, effectively overcoming speciﬁc drawbacks. Specif- ically, SLM hybrid-AM processes are effective in controlling and eliminating metallurgical defects to achieve fully dense (defect- free) Al parts with enhanced mechanical properties. WAAM hybrid- AM processes are one of the most predominantly applied hybrid- AM process types enabling grain size reﬁnement and elimination of metallurgical defects. This hybrid-AM process type can also be used to repair surface defects in Al alloys in future hybrid-AM ap- plications, as pointed out in Ref. [109]. Extrusion hybrid-AM pro- cesses are capable of improving the bonding conditions of Al alloys. However, extensive oxide scale formation is observed in AM pro- cessing of high-strength Al alloys because of the chemical inter- action between oxygen in the process environment and the Al surface during the rapid solidiﬁcation of these alloys. Because oxide scaling has not been completely eliminated yet, a sound bond be- tween successively printed Al layers cannot be achieved even with hybrid-AM solutions. Recently developed extrusion hybrid-AM processes are capable of achieving relatively high deposition rates [106], which had been one of the areas where conventional manufacturing processes greatly outperformed AM. As a result of these promising and future developments using hybrid-AM solu- tions to overcome challenges in high-strength Al alloys, it is ex- pected that the uptake of AM processes for high-strength Al alloys will increase, resulting in a growth in the global AM market.

employed for large-scale multi-materials and/or different raw materials locally for different sections of aerospace components, in order to better tailor the component to en- gineering requirements such as load bearing. Hybrid-AM processes could also be further integrated into Industry 4.0 as digitally automated and robot-assisted processes, which can enable the assembly of just-built hybrid-AM processed components in the same building volume.

- In the coming decade, AM of high-strength Al alloys is ex-

pected to become a more efﬁcient technique for the aero- space industry in parallel with the new developments in hybrid-AM processes. Therefore, hybrid-AM processes can probably become a more appropriate way to produce highly consolidated and metallurgical defect-free lightweight high strength Al alloy components, reducing the cradle-to-gate environmental footprints of aircraft.

Conﬂicts of interest

The authors declare that there are no conﬂicts of interest.

Acknowledgements

The authors gratefully acknowledge the ﬁnancial support of The Republic of Turkey, Ministry of National Education.

References

## 6. Conclusions

[1] J.C. Najmon, S. Raeisi, A. Tovar, Review of additive manufacturing technolo-

gies and applications in the aerospace industry, in: F.H. Froes, R. Boyer (Eds.), Additive Manufacturing for the Aerospace Industry, Elsevier, United States, 2019, pp. 7e31, https://doi.org/10.1016/C2017-0-00712-7. [2] S. Kim, S.K. Moon, A part consolidation design method for additive

This paper has reviewed the AM processes commonly used for high-strength Al alloys, AM-related defects and issues, and the methods developed to overcome these defects and issues. It has focused especially on hybrid-AM processes developed for high- strength Al alloys. From the review, the following conclusions can be drawn:

manufacturing based on product disassembly complexity, Appl. Sci. 10 (3) (2020), https://doi.org/10.3390/app10031100. [3] R. Huang, M. Riddle, D. Graziano, J. Warren, S. Das, S. Nimbalkar, J. Cresko,

E. Masanet, Energy and emissions saving potential of additive manufacturing: the case of lightweight aircraft components, J. Clean. Prod. 135 (2016) 1559e1570, https://doi.org/10.1016/j.jclepro.2015.04.109. [4] A. Bentur, From Multiple to SingulardConsolidating Parts with Additive

- The main defects and issues include cracking, porosity,

Manufacturing, LEO Lane, 2017. [5] T. Kellner, An epiphany of disruption: GE additive chief explains how 3D

balling, satellite generation, oxidation and evaporation of volatile alloying elements. Even though signiﬁcant effort has been made to overcome the defects and limitations of con- ventional AM processes, only nearly (between 95% and 99%) defect-free AMed parts can be achieved.

- In recent years, a number of methods have been developed in

printing will upend manufacturing, GE Rep. 13 (2017). [6] B. Dutta, F.H.S. Froes, The additive manufacturing (AM) of titanium alloys, in:

M. Qian, F.H. Froes (Eds.), Titanium Powder Metallurgy, Butterworth-Hei- nemann, United States, 2015, pp. 447e468, https://doi.org/10.1016/C2013- 0-13619-7. [7] S. Ford, M. Despeisse, Additive manufacturing and sustainability: an

exploratory study of the advantages and challenges, J. Clean. Prod. 137 (2016) 1573e1587, https://doi.org/10.1016/j.jclepro.2016.04.150. [8] M. O'Brien, Existing standards as the framework to qualify additive

academia and industry to suppress the defects and extend the range of applications for AM in high-strength lightweight Al alloys. Leading aerospace companies including Boeing and

manufacturing of metals, in: IEEE Aerospace Conference Proceedings, Big Sky, MT, USA, 3 e 10 Mar 2018, https://doi.org/10.1109/AERO.2018.8396660.

## Page 14

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

[9] J.W. Koo, J.S. Ho, J. An, Y. Zhang, C.K. Chua, T.H. Chong, A review on spacers

position deposition, J. Mater. Process. Technol. 240 (2017) 397e403, https:// doi.org/10.1016/j.jmatprotec.2016.10.019. [33] S. Shimizu, H.T. Fujii, Y.S. Sato, H. Kokawa, M.R. Sriraman, S.S. Babu, Mech-

and membranes: conventional or hybrid additive manufacturing? Water Res. 188 (2021) 116497, https://doi.org/10.1016/j.watres.2020.116497. [10] D. Strong, M. Kay, B. Conner, T. Wakeﬁeld, G. Manogharan, Hybrid

anism of weld formation during very-high-power ultrasonic additive manufacturing of Al alloy 6061, Acta Mater. 74 (2014) 234e243, https:// doi.org/10.1016/j.actamat.2014.04.043. [34] S. Lathabai, Additive manufacturing of aluminium-based alloys and com-

manufacturingeintegrating traditional manufacturers with additive manufacturing (AM) supply chain, Addit. Manuf. 21 (2018) 159e173, https:// doi.org/10.1016/j.addma.2018.03.010. [11] D. Strong, I. Sirichakwal, G.P. Manogharan, T. Wakeﬁeld, Current state and

posites, in: R.N. Lumney (Ed.), Fundamentals of Aluminium Metallurgy, Woodhead Publishing, 2018, pp. 47e92. [35] S. Williams, Large Scale Metal Wire þ Arc Additive Manufacturing of

potential of additive - hybrid manufacturing for metal parts, Rapid Prototyp. J. 23 (3) (2017) 577e588, https://doi.org/10.1108/RPJ-04-2016-0065. [12] F. Klocke, A. Roderburg, C. Zeppenfeld, Design methodology for hybrid pro-

Structural Engineering Parts e Slide Presentation, Cranﬁeld University, U.K., 13th July 2016. https://waammat.com/documents/s-williams-large-scale- metal-wire-arc-additive-manufacturing-of-structural-engineering-parts. (Accessed 10 October 2020). [36] J. Park, M.J. Tari, H.T. Hahn, Characterization of the laminated object

duction processes, Procedia Eng. 9 (2011) 417e430, https://doi.org/10.1016/ j.proeng.2011.03.130. [13] I. Gibson, D. Rosen, B. Stucker, Directed energy deposition processes, in:

Additive Manufacturing Technologies, second ed., Springer, New York, NY, 2015, pp. 245e268, https://doi.org/10.1007/978-1-4939-2113-3. [14] G. Li, S. Lyu, R. Zheng, Q. Li, K. Ameyama, W. Xiao, C. Ma, Strengthening

manufacturing (LOM) process, Rapid Prototyp. J. 6 (1) (2000) 36e50, https:// doi.org/10.1108/13552540010309868. [37] F. Li, S. Chen, J. Shi, H. Tian, Y. Zhao, Evaluation and optimization of a hybrid

2024Al alloy by novel core-shell structured Ti/B 4 C composite particles, Mater. Sci. Eng. 755 (2019) 231e234, https://doi.org/10.1016/j.msea.2019. 04.021. [15] W. Gao, Y. Zhang, D. Ramanujan, K. Ramani, Y. Chen, C.B. Williams,

manufacturing process combining wire arc additive manufacturing with milling for the fabrication of stiffened panels, Appl. Sci. 7 (12) (2017), https:// doi.org/10.3390/app7121233. [38] A. Hehr, M.J. Dapino, Interfacial shear strength estimates of NiTi-Al matrix

C.C.L. Wang, Y.C. Shin, S. Zhang, P.D. Zavattieri, The status, challenges, and future of additive manufacturing in engineering, Comput. Aided Des. 69 (2015) 65e89, https://doi.org/10.1016/j.cad.2015.04.001. [16] J.Y. Lee, J. An, C.K. Chua, Fundamentals and applications of 3D printing for

composites fabricated via ultrasonic additive manufacturing, Compos. B Eng. 77 (2015) 199e208, https://doi.org/10.1016/j.compositesb.2015.03.005. [39] A. Wohlers, Wohlers Report 2016, 3D Printing and Additive Manufacturing

novel materials, Appl. Mater. Today 7 (2017) 120e133, https://doi.org/ 10.1016/j.apmt.2017.02.004. [17] S.C. Ligon, R. Liska, J. Stampﬂ, M. Gurr, R. Mülhaupt, Polymers for 3D printing

State of the Industry, Annual Worldwide Progress Report, Associates Woh- lers, 2016. [40] 3D HUBS, 3D Printing Trends Q1, 2019. https://downloads.3dhubs.com/3D_

and customized additive manufacturing, Chem. Rev. 117 (15) (2017) 10212e10290, https://doi.org/10.1021/acs.chemrev.7b00074. [18] T. DebRoy, H.L. Wei, J.S. Zuback, T. Mukherjee, J.W. Elmer, J.O. Milewski, A.M. Beese, A. Wilson-Heid, A. De, W. Zhang, Additive manufacturing of metallic components e process, structure and prop- erties, Prog. Mater. Sci. 92 (2018) 112e224, https://doi.org/10.1016/ j.pmatsci.2017.10.001. [19] F. Verhaeghe, T. Craeghs, J. Heulens, L. Pandelaers, A pragmatic model for

Printing_Trends_Q1_2019.pdf. (Accessed 10 October 2020). [41] R. Liu, Z. Wang, T. Sparks, F. Liou, J. Newkirk, Aerospace applications of laser

additive manufacturing, in: M. Brandt (Ed.), Laser Additive Manufacturing - Materials, Design, Technologies, and Applications, Woodhead Publishing, Amsterdam, the Netherlands, 2017, pp. 351e371, https://doi.org/10.1016/ C2014-0-03891-9. [42] D.F. Braga, S.M.O. Tavares, L.F. Da Silva, P.M.G.P. Moreira, P.M. De Castro,

Advanced design for lightweight structures: review and prospects, Prog. Aero. Sci. 69 (2014) 29e39, https://doi.org/10.1016/j.paerosci.2014.03.003. [43] M. Marino, R. Sabatini, Advanced lightweight aircraft design conﬁgurations

selective laser melting with evaporation, Acta Mater. 57 (20) (2009) 6006e6012, https://doi.org/10.1016/j.actamat.2009.08.027. [20] P. Bertrand, F. Bayle, C. Combe, P. Goeuriot, I. Smurov, Ceramic components

for green operations, in: Practical Responses to Climate Change (PRCC), Melbourne, Australia (November 1e9, 2014), 2014, https://doi.org/10.13140/ 2.1.4231.8405. [44] F.C. Campbell Jr., Manufacturing Technology for Aerospace Structural Mate-

manufacturing by selective laser sintering, Appl. Surf. Sci. 254 (4) (2007) 989e992, https://doi.org/10.1016/j.apsusc.2007.08.085. [21] W. Bian, D. Li, Q. Lian, X. Li, W. Zhang, K. Wang, Fabrication of a

bioin-spired beta-tricalcium phosphate/collagen scaffold based on ceramic stereolithography and gel casting for osteochondral tissue en- gineering, Rapid Prototyp. J. 18 (1) (2012) 68e80, https://doi.org/10. 1108/13552541211193511. [22] K. Chopra, P.M. Mummery, B. Derby, J.E. Gough, Gel-cast glasseceramic tis-

rials, Elsevier Science, 2011, https://doi.org/10.1016/B978-1-85617-495- 4.X5000-8. [45] I. Polmear, D. StJohn, J.F. Nie, M. Qian, Light Alloys: Metallurgy of the Light

Metals, ﬁfth ed., Butterworth-Heinemann, 2017. [46] K. Adam, D. Z€ollner, D.P. Field, 3D microstructural evolution of primary

sue scaffolds of controlled architecture produced via stereolithography of moulds, Biofabrication 4 (4) (2012) 45002, https://doi.org/10.1088/1758- 5082/4/4/045002. [23] X. Zhao, J.R.G. Evans, M.J. Edirisinghe, J.H. Song, Formulation of a ceramic ink

recrystallization and grain growth in cold rolled single-phase aluminum alloys, Model. Simulat. Mater. Sci. Eng. 26 (3) (2018) 35011, https://doi.org/ 10.1088/1361-651X/aaa146. [47] M. Ma, Z. Wang, X. Zeng, A comparison on metallurgical behaviors of 316L

for a wide-array drop-on-demand ink-jet printer, Ceram. Int. 29 (8) (2003) 887e892, https://doi.org/10.1016/S0272-8842(03)00032-4. [24] S.H. Ko, J. Chung, N. Hotz, K.H. Nam, C.P. Grigoropoulos, Metal nanoparticle

stainless steel by selective laser melting and laser cladding deposition, Mater. Sci. Eng. 685 (2017) 265e273, https://doi.org/10.1016/ j.msea.2016.12.112. [48] P.C. Collins, D.A. Brice, P. Samimi, I. Ghamarian, H.L. Fraser, Microstructural

direct inkjet printing for low-temperature 3D micro metal structure fabri- cation, J. Micromech. Microeng. 20 (12) (2010) 125010, https://doi.org/ 10.1088/0960-1317/20/12/125010. [25] G. Miao, W. Du, M. Moghadasi, Z. Pei, C. Ma, Ceramic binder jetting additive

control of additively manufactured metallic materials, Annu. Rev. Mater. Res. 46 (2016) 63e91, https://doi.org/10.1146/annurev-matsci-070115-031816. [49] J.H. Martin, B.D. Yahata, J.M. Hundley, J.A. Mayer, T.A. Schaedler, T.M. Pollock,

manufacturing: Effects of granulation on properties of feedstock powder and printed and sintered parts, Addit. Manuf. 36 (2020) 101542, https://doi.org/ 10.1016/j.addma.2020.101542. [26] C.X.F. Lam, X. Mo, S.H. Teoh, D.W. Hutmacher, Scaffold development using

3D printing of high-strength aluminium alloys, Nature 549 (7672) (2017) 365e369, https://doi.org/10.1038/nature23894. [50] F. Yan, W. Xiong, E.J. Faierson, Grain structure control of additively manu-

factured metallic materials, Materials 10 (11) (2017) 1260, https://doi.org/ 10.3390/ma10111260. [51] F.G. Li, D.O.N.G. Qing, J. Zhang, Y.B. Dai, Y.N. Fu, H.L. Xie, F.C. Yin, B.D. Sun, In

3D printing with a starch-based polymer, Mater. Sci. Eng. C 20 (1) (2002) 49e56, https://doi.org/10.1016/S0928-4931(02)00012-7. [27] D. Buchbinder, H. Schleifenbaum, S. Heidrich, W. Meiners, J. Bültmann, High

situ study on columnar-equiaxed transition and anaxial columnar dendrite growth of Al-15% Cu alloy by synchrotron radiography, Trans. Nonferrous Metals Soc. China 24 (7) (2014) 2112e2116, https://doi.org/10.1016/S1003- 6326(14)63320-3. [52] V. Gunenthiram, P. Peyre, M. Schneider, M. Dal, F. Coste, I. Koutiri, R. Fabbro,

power selective laser melting (HP SLM) of aluminum parts, Phys. Procedia 12 (2011) 271e278, https://doi.org/10.1016/j.phpro.2011.03.035. [28] J.M. Wilson, C. Piya, Y.C. Shin, F. Zhao, K. Ramani, Remanufacturing of turbine

blades by laser direct deposition with its energy and environmental impact analysis, J. Clean. Prod. 80 (2014) 170e178, https://doi.org/10.1016/ j.jclepro.2014.05.084. [29] J. Zhang, B. Song, Q. Wei, D. Bourell, Y. Shi, A review of selective laser melting

Experimental analysis of spatter generation and melt-pool behavior during the powder bed laser beam melting process, J. Mater. Process 251 (2018) 376e386, https://doi.org/10.1016/j.jmatprotec.2017.08.012. [53] J.H. Martin, B. Yahata, J. Mayer, R. Mone, E. Stonkevitch, J. Miller, R.O. Mark,

of aluminum alloys: processing, microstructure, property and developing trends, J. Mater. Sci. Technol. 35 (2) (2019) 270e284, https://doi.org/ 10.1016/j.jmst.2018.09.004. [30] T. Qi, H. Zhu, H. Zhang, J. Yin, L. Ke, X. Zeng, Selective laser melting of Al7050

T. Schaedler, J. Hundley, P. Callahan, T. Pollock, Grain reﬁnement mecha- nisms in additively manufactured nanofunctionalized aluminium, Acta Mater. 200 (2020) 1022e1037, https://doi.org/10.1016/j.actamat.2020.09. 043. [54] H. Asgharzadeh, A. Simchi, H.S. Kim, Dynamic restoration and microstruc-

powder: melting mode transition and comparison of the characteristics between the keyhole and conduction mode, Mater. Des. 135 (2017) 257e266, https://doi.org/10.1016/j.matdes.2017.09.014. [31] X. Wang, M. Jiang, Z. Zhou, J. Gou, D. Hui, 3D printing of polymer matrix

tural evolution during hot deformation of a P/M Al6063 alloy, Mater. Sci. Eng. 542 (2012) 56e63, https://doi.org/10.1016/j.msea.2012.02.031. [55] Z. Lei, J. Bi, Y. Chen, X. Chen, X. Qin, Z. Tian, Effect of energy density on

composites: a review and prospective, Compos. B Eng. 110 (2017) 442e458, https://doi.org/10.1016/j.compositesb.2016.11.034. [32] J. Xiong, Y. Lei, H. Chen, G. Zhang, Fabrication of inclined thin-walled parts in

formability, microstructure and micro-hardness of selective laser melted Sc- and Zr-modiﬁed 7075 aluminum alloy, Powder Technol. 356 (2019) 594e606, https://doi.org/10.1016/j.powtec.2019.08.082.

multi-layer single-pass GMAW-based additive manufacturing with ﬂat

## Page 15

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

[56] M. G€aumann, C. Bezençon, P. Canalis, W. Kurz, Single-crystal laser deposition

microstructure and nano-mechanical properties, J. Mater. Process. Technol. 230 (2016) 88e98, https://doi.org/10.1016/j.jmatprotec.2015.11.016. [81] E. Louvis, P. Fox, C.J. Sutcliffe, Selective laser melting of aluminium compo-

of superalloys: processing-microstructure maps, Acta Mater. 49 (6) (2001) 1051e1062, https://doi.org/10.1016/S1359-6454(00)00367-0. [57] A. Mauduit, S. Pillot, H. Gransac, Study of the suitability of aluminum alloys

nents, J. Mater. Process. Technol. 211 (2) (2011) 275e284, https://doi.org/ 10.1016/j.jmatprotec.2010.09.019. [82] C.L.A. Leung, S. Marussi, M. Towrie, R.C. Atwood, P.J. Withers, P.D. Lee, The

for additive manufacturing by laser powder-bed fusion, UPB Sci. Bull., Series B: Chem. Mater. Sci. 79 (4) (2017) 219e238. [58] L.M.S.C. Neto, Studying the Application of Additive Manufacturing to Large

effect of powder oxidation on defect formation in laser additive manufacturing, Acta Mater. 166 (2019) 294e305, https://doi.org/10.1016/ j.actamat.2018.12.027. [83] L. Parry, I.A. Ashcroft, R.D. Wildman, Understanding the effect of laser scan

Parts, Universidade de Lisboa, May 2017, pp. 1e10. [59] J. Fixter, J. Gu, J. Ding, S.W. Williams, P.B. Prangnell, Preliminary investigation

into the suitability of 2xxx alloys for wire-Arc additive manufacturing, Mater. Sci. Forum 877 (2017) 611e616. [60] N. Kaufmann, M. Imran, T.M. Wischeropp, C. Emmelmann, S. Siddique,

strategy on residual stress in selective laser melting through thermo- mechanical simulation, Addit. Manuf. 12 (2016) 1e15, https://doi.org/ 10.1016/j.addma.2016.05.014. [84] D. Dai, D. Gu, H. Zhang, J. Xiong, C. Ma, C. Hong, R. Poprawe, Inﬂuence of scan

F. Walther, Inﬂuence of process parameters on the quality of aluminium alloy en AW 7075 using Selective Laser Melting (SLM), Phys. Procedia 83 (2016) 918e926, https://doi.org/10.1016/j.phpro.2016.08.096. [61] U. Tradowsky, J. White, R.M. Ward, N. Read, W. Reimers, M.M. Attallah, Se-

strategy and molten pool conﬁguration on microstructures and tensile properties of selective laser melting additive manufactured aluminum based parts, Optic Laser. Technol. 99 (2018) 91e100, https://doi.org/10.1016/ j.optlastec.2017.08.015. [85] K.G. Prashanth, H.S. Shahabi, H. Attar, V.C. Srivastava, N. Ellendt, V. Uhlenwinkel, J. Eckert, S. Scudino, Production of high strength Al85Nd8- Ni5Co2 alloy by selective laser melting, Addit. Manuf. 6 (2015) 1e5, https:// doi.org/10.1016/j.addma.2015.01.001. [86] D. Buchbinder, W. Meiners, N. Pirch, K. Wissenbach, J. Schrage, Investigation

lective laser melting of AlSi10Mg: inﬂuence of post-processing on the microstructural and tensile properties development, Mater. Des. 105 (2016) 212e222, https://doi.org/10.1016/j.matdes.2016.05.066. [62] A. Aversa, G. Marchese, A. Saboori, E. Bassini, D. Manfredi, S. Biamino,

D. Ugues, P. Fino, M. Lombardi, New aluminum alloys speciﬁcally designed for laser powder bed fusion: a review, Materials 12 (7) (2019), https:// doi.org/10.3390/ma12071007. [63] F. Sharon, Additive manufacturing technology: potential implications for U.S.

on reducing distortion by preheating during manufacture of aluminum components using selective laser melting, J. Laser Appl. 26 (1) (2014) 12004, https://doi.org/10.2351/1.4828755. [87] J.W. Elmer, J. Vaja, H.D. Carlton, R. Pong, The effect of Ar and N2 shielding gas

Manufacturing competitiveness, J. Int. Commer. Econ. (2014) 1e35. Available at: SSRN: https://ssrn.com/abstract¼2501065. [64] H.K. Nejadkhaki, J.F. Hall, M. Zheng, T. Wu, Integrative modeling platform for

design and control of an adaptive wind turbine blade, in: Dynamic Systems and Control Conference, Georgia, USA, September 30 e October 3, 2018. [65] J. Coykendall, M. Cotteleer, J. Holdowsky, M. Mahto, 3D Opportunity in

on laser weld porosity in steel, stainless steels, and nickel, Weld. J. 94 (10) (2015) 313e325. [88] X.J. Wang, L.C. Zhang, M.H. Fang, T.B. Sercombe, The effect of atmosphere on

Aerospace and Defense: Additive Manufacturing Takes Flight. A Deloitte Series on Additive Manufacturing, Deloitte University Press, Westlake, TX, 2014. [66] M. Seiﬁ, M. Gorelik, J. Waller, N. Hrabe, N. Shamsaei, S. Daniewicz,

the structure and properties of a selective laser melted Al-12Si alloy, Mater. Sci. Eng. 597 (2014) 370e375, https://doi.org/10.1016/j.msea.2014.01.012. [89] D. Koutny, D. Palousek, L. Pantelejev, C. Hoeller, R. Pichler, L. Tesicky, J. Kaiser,

Inﬂuence of scanning strategies on processing of aluminum alloy EN AW 2618 using selective laser melting, Materials 11 (2) (2018), https://doi.org/ 10.3390/ma11020298. [90] S. Sun, P. Liu, J. Hu, C. Hong, X. Qiao, S. Liu, R. Zhang, C. Wu, Effect of solid

J.J. Lewandowski, Progress towards metal additive manufacturing stan- dardization to support qualiﬁcation and certiﬁcation, J. Met. Mater. Miner. 69

- (2017) 439e455.

[67] S.C. Joshi, A.A. Sheikh, 3D printing in aerospace and its long-term sustain-

solution plus double aging on microstructural characterization of 7075 Al alloys fabricated by selective laser melting (SLM), Optic Laser. Technol. 114 (2019) 158e163, https://doi.org/10.1016/j.optlastec.2019.02.006. [91] R. Li, M. Wang, T. Yuan, B. Song, C. Chen, K. Zhou, P. Cao, Selective laser

ability, Virtual Phys. Prototyp. 10 (4) (2015), https://doi.org/10.1080/ 17452759.2015.1111519. [68] Structures CoS, Standard: Space SystemsdStructures, Structural Compo-

nents, and Structural Assemblies (AIAA S-110-2005), American Institute of Aeronautics and Astronautics, Reston, VA, USA, 2014, https://doi.org/ 10.2514/4.477713.001. [69] E.O. Olakanmi, R.F. Cochrane, K.W. Dalgarno, A review on selective laser

melting of a novel Sc and Zr modiﬁed Al-6.2 Mg alloy: processing, micro- structure, and properties, Powder Technol. 319 (2017) 117e128, https:// doi.org/10.1016/j.powtec.2017.06.050. [92] X. Nie, H. Zhang, H. Zhu, Z. Hu, Y. Qi, X. Zeng, On the role of Zr content into

sintering/melting (SLS/SLM) of aluminium alloy powders: processing, microstructure, and properties, Prog. Mater. Sci. 74 (2015) 401e477, https:// doi.org/10.1016/j.pmatsci.2015.03.002. [70] C.T. Bias, in: F.O. Olsen (Ed.), Hybrid Laser-Arc Welding, Woodhead Pub-

Portevin-Le Chatelier (PLC) effect of selective laser melted high strength Al- Cu-Mg-Mn alloy, Mater. Lett. 248 (2019) 5e7, https://doi.org/10.1016/ j.matlet.2019.03.112. [93] X. Nie, H. Zhang, H. Zhu, Z. Hu, L. Ke, X. Zeng, Effect of Zr content on form-

lishing, 2009, pp. 216e269. [71] H. Zhang, H. Zhu, T. Qi, Z. Hu, X. Zeng, Selective laser melting of high strength

ability, microstructure and mechanical properties of selective laser melted Zr modiﬁed Al-4.24Cu-1.97Mg-0.56Mn alloys, J. Alloys Compd. 764 (2018) 977e986, https://doi.org/10.1016/j.jallcom.2018.06.032. [94] Z. Zhu, V.G. Dhokia, A. Nassehi, S.T. Newman, A review of hybrid manufacturing processes e state of the art and future perspectives, Int. J. Comput. Integrated Manuf. 26 (7) (2013) 596e615, https://doi.org/10.1080/ 0951192X.2012.749530. [95] B. Lauwers, F. Klocke, A. Klink, A.E. Tekkaya, R. Neugebauer, D. Mcintosh,

Al-Cu-Mg alloys: processing, microstructure and mechanical properties, Mater. Sci. Eng. 656 (2016) 47e54, https://doi.org/10.1016/j.msea.2015.12. 101. [72] T. Soysal, S. Kou, A simple test for assessing solidiﬁcation cracking suscep-

tibility and checking validity of susceptibility prediction, Acta Mater. 143 (2018) 181e197, https://doi.org/10.1016/j.actamat.2017.09.065. [73] M.L. Montero-Sistiaga, R. Mertens, B. Vrancken, X. Wang, B.V. Hooreweder,

Hybrid processes in manufacturing, CIRP Ann. 63 (2) (2014) 561e583, https://doi.org/10.1016/j.cirp.2014.05.003. [96] X. Xiong, H. Zhang, G. Wang, G. Wang, Hybrid plasma deposition and milling

J.P. Kruth, J.V. Humbeeck, Changing the alloy composition of Al7075 for better processability by selective laser melting, J. Mater. Process. Technol. 238 (2016) 437e445, https://doi.org/10.1016/j.jmatprotec.2016.08.003. [74] D. Dai, D. Gu, Thermal behavior and densiﬁcation mechanism during selec-

for an aeroengine double helix integral impeller made of superalloy, Robot. Comput. Integrated Manuf. 26 (4) (2010) 291e295, https://doi.org/10.1016/ j.rcim.2009.10.002. [97] S. Kapil, F. Legesse, P. Kulkarni, P. Joshi, A. Desai, K.P. Karunakaran, Hybrid-

tive laser melting of copper matrix composites: simulation and experiments, Mater. Des. 55 (2014) 482e491, https://doi.org/10.1016/j.matdes.2013.10. 006. [75] R. Xiao, X. Zhang, Problems and issues in laser beam welding of aluminum-

layered manufacturing using tungsten inert gas cladding, Prog. Addit. Manufact. 1 (2016) 79e91, https://doi.org/10.1007/s40964-016-0005-8. [98] Y. Song, S. Park, D. Choi, H. Jee, 3D welding and milling: Part Iea direct

lithium alloys, J. Manuf. Process. 16 (2) (2014) 166e175, https://doi.org/ 10.1016/j.jmapro.2013.10.005. [76] D. Gu, Y. Shen, Balling phenomena during direct laser sintering of multi-

approach for freeform fabrication of metallic prototypes, Int. J. Mach. Tool Manufact. 45 (9) (2005) 1057e1062, https://doi.org/10.1016/j.ijmachtools. 2004.11.021. [99] C. Liu, D. Yan, J. Tan, Z. Mai, Z. Cai, Y. Dai, M. Jiang, P. Wang, Z. Liu, C.C. Li,

component Cu-based metal powder, J. Alloys Compd. 432 (1e2) (2007) 163e166, https://doi.org/10.1016/j.jallcom.2006.06.011. [77] D. Wu, D. Liu, F. Niu, Q. Miao, K. Zhao, B. Tang, G. Bi, G. Ma, AleCu alloy

C. Lao, Z. Chen, Development and experimental validation of a hybrid se- lective laser melting and CNC milling system, Addit. Manuf. 36 (2020) 101550, https://doi.org/10.1016/j.addma.2020.101550. [100] T. Yamazaki, Development of A Hybrid multi-tasking machine tool: inte-

fabricated by novel laser-tungsten inert gas hybrid additive manufacturing, Addit. Manuf. 32 (2020) 100954, https://doi.org/10.1016/j.addma.2019. 100954. [78] I. Yadroitsev, P. Krakhmalev, I. Yadroitsava, S. Johansson, I. Smurov, Energy

gration of additive manufacturing technology with CNC machining, Procedia CIRP 42 (2016) 81e86, https://doi.org/10.1016/j.procir.2016.02.193. [101] V.V. Popov, A. Fleisher, Hybrid additive manufacturing of steels and alloys,

input effect on morphology and microstructure of selective laser melting single track from metallic powder, J. Mater. Process. Technol. 213 (4) (2013) 606e613, https://doi.org/10.1016/j.jmatprotec.2012.11.014. [79] N.T. Aboulkhair, N.M. Everitt, I. Ashcroft, C. Tuck, Reducing porosity in

Manuf. Rev. 7 (6) (2020), https://doi.org/10.1051/mfreview/2020005. [102] M.P. Sealy, G. Madireddy, R.E. Williams, P. Rao, M. Toursangsaraki, Hybrid

AlSi10Mg parts processed by selective laser melting, Addit. Manuf. 1 (2014) 77e86, https://doi.org/10.1016/j.addma.2014.08.001. [80] N.T. Aboulkhair, I. Maskery, C. Tuck, I. Ashcroft, N.M. Everitt, On the forma-

processes in additive manufacturing, J. Manuf. Sci. Eng. Trans. ASME 140 (6) (2018), https://doi.org/10.1115/1.4038644. [103] M. Merklein, D. Junker, A. Schaub, F. Neubauer, Hybrid additive manufacturing technologies e an analysis regarding potentials and

tion of AlSi10Mg single tracks and layers in selective laser melting:

## Page 16

S.C. Altıparmak, V.A. Yardley, Z. Shi et al. International Journal of Lightweight Materials and Manufacture 4 (2021) 246e261

applications, Phys. Procedia 83 (2016), https://doi.org/10.1016/ j.phpro.2016.08.057. [104] C. Zhang, M. Gao, X. Zeng, Workpiece vibration augmented wire arc additive

manufacturing of aluminium components, Procedia Manufact. 26 (2018) 782e789, https://doi.org/10.1016/j.promfg.2018.07.092. [107] J. Gu, S. Yang, M. Gao, J. Bai, Y. Zhai, J. Ding, Micropore evolution in additively

manufacturing of high strength aluminum alloy, J. Mater. Process. Technol. 271 (2019) 85e92, https://doi.org/10.1016/j.jmatprotec.2019.03.028. [105] R. Sun, L. Li, Y. Zhu, W. Guo, P. Peng, B. Cong, J. Sun, Z. Che, B. Li, C. Guo, L. Liu,

manufactured aluminum alloys under heat treatment and inter-layer rolling, Mater. Des. 186 (2020) 108288, https://doi.org/10.1016/j.matdes.2019.108288. [108] S. Yin, X. Yan, C. Chen, R. Jenkins, M. Liu, R. Lupoi, Hybrid additive

Microstructure, residual stress and tensile properties control of wire-arc additive manufactured 2319 aluminum alloy with laser shock peening, J. Alloys Compd. 747 (2018) 255e265, https://doi.org/10.1016/ j.jallcom.2018.02.353. [106] J. Blindheim, Ø. Grong, U.R. Aakenes, T. Welo, M. Steinert, Hybrid Metal

manufacturing of Al-Ti6Al4V functionally graded materials with selective laser melting and cold spraying, J. Mater. Process. Technol. 255 (2018) 650e655, https://doi.org/10.1016/j.jmatprotec.2018.01.015. [109] Y. Li, Q. Han, I. Horvath, G. Zhang, Repairing surface defects of metal parts by

groove machining and wire þ arc based ﬁlling, J. Mater. Process. Technol. 274 (2019) 116268, https://doi.org/10.1016/j.jmatprotec.2019.116268.

Extrusion & Bonding (HYB) - a new technology for solid-state additive