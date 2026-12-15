## Page 1

Materials & Design 219 (2022) 110779

Contents lists available at ScienceDirect

Materials & Design

journal homepage: www.elsevier.com/locate/matdes

Review of high-strength aluminium alloys for additive manufacturing by laser powder bed fusion

Paul A. Rometsch a, Yuman Zhu b,c,⇑, Xinhua Wu b,c, Aijun Huang b,c,⇑

a Arvida Research and Development Centre, Rio Tinto Aluminium, 1955 Boulevard Mellon, Saguenay, Québec G7S 4K8, Canada b Monash Centre for Additive Manufacturing, Notting Hill, VIC 3168, Australia c Department of Materials Science and Engineering, Monash University, VIC 3800, Australia

h i g h l i g h t s

g r a p h i c a l a b s t r a c t

 There is a demand for more highly-

printable high-strength aluminium alloys for industrial laser powder bed fusion.

 Research efforts are making progress

in ﬁnding ways to combine high strength with good processability.

 A growing number of industrially

available alloys can now achieve a yield strength of >400 MPa.

a r t i c l e i n f o

a b s t r a c t

Article history: Received 2 December 2021 Revised 20 May 2022 Accepted 22 May 2022 Available online 25 May 2022

Laser powder bed fusion (LPBF) is one of the major additive manufacturing techniques that industries have adopted to produce complex metal components. The scientiﬁc and industrial literature from the past few years reveals that there is a growing demand for the development of high-strength aluminium alloys for LPBF. However, some major challenges remain for high-strength aluminium alloys, especially in relation to printability and the control of defects. Possible strategies that have been identiﬁed to achieve high strength with printability include the adaptation of existing high-strength cast and wrought alloys to LPBF, the design of new alloys speciﬁcally for LPBF, and the development of aluminium-based compos- ites to achieve unique combinations of properties and processability. Whilst review papers exist for alu- minium alloys in general for the related work up to 2019, the purpose of this paper is to review the latest developments related to high-strength aluminium alloys for LPBF up to early 2022, including alloy and process design strategies to achieve high strength without cracking. It aims to provide fresh insights into the current state-of-the-art based on a review of extensive yield strength data for a wide spectrum of alu- minium alloys and tempers that have been studied and/or commercialised for LPBF.  2022 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license

Keywords: Aluminium alloys Selective laser melting Yield strength Printability Heat treatment

(http://creativecommons.org/licenses/by-nc-nd/4.0/).

Contents

1. Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2 2. Challenges, opportunities and alloy design approaches. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3

2.1. Possible pathways towards higher-strength printable alloys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3 2.2. Grain refinement to counteract cracking and anisotropy via fine equiaxed grains. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4 2.3. Post heat treatments for stress relieving and strengthening . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4

⇑Corresponding authors at: Monash Centre for Additive Manufacturing, Notting Hill, VIC 3168, Australia.

E-mail addresses: yuman.zhu@monash.edu (Y. Zhu), aijun.huang@monash.edu (A. Huang).

https://doi.org/10.1016/j.matdes.2022.110779 0264-1275/ 2022 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/).

## Page 2

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

2.4. Other alloy design approaches . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5 3. Examples of high strength aluminium alloys for LPBF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6

3.1. Examples of alloys from the scientific literature. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 3.1.1. Al-Si alloys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 3.1.2. Al-Cu alloys. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 3.1.3. Al-Zn alloys. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9 3.1.4. Al-Mg alloys . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 3.1.5. Other alloys. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 3.2. Examples of commercial high-strength alloys for LPBF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11 4. Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13

Declaration of Competing Interest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 Acknowledgement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14

## 1. Introduction

tion of fresh powder [9]. It should be noted that the negative effects of recycled powders on mechanical properties might be more serious for those alloys containing more volatile elements, such as Mg and Zn. In theory, powders or parts containing valuable elements can be re-melted/recycled if care is taken to segregate materials accordingly, though the recycling of ﬁne powders is more challenging. The situation is different from element to element and there are extra challenges to consider when it comes to the recy- cling of composite materials.

Additive manufacturing, or 3D-printing, refers to the layer-by- layer deposition of material to build three-dimensional structures directly from computer-aided design (CAD) ﬁles. It enables the fab- rication of custom-designed geometrically complex components on a ‘printer’ anywhere in the world without the need for large fac- tories, tooling and extensive machining. Compared to traditional ‘subtractive’ manufacturing, this can lead to signiﬁcant reductions in lead-times, cost and waste for the fabrication of complex bespoke parts, especially for small production runs of highly com- plex geometries. As a result, additive manufacturing has generated not only a lot of interest and hype, but it has also been transition- ing from the realm of rapid prototyping into mainstream manufac- turing, with the additive manufacturing industry now experiencing dramatic growth in the sales of ‘printers’ and materials [1].

In recent years, sustainability in the additive manufacturing industry has been becoming increasingly important [10–13]. To promote the environmental beneﬁts of additive manufacturing over traditional manufacturing, the Additive Manufacturer Green Trade Association (AMGTA) was established in 2019 [14]. In terms of the sustainability of aluminium alloy powders, aluminium as the main ingredient is inﬁnitely recyclable, though the recycling of ﬁne powders and composites requires further investigation. Further- more, even with the primary production of aluminium, many smel- ters are moving towards more sustainable and responsible aluminium. For example, Rio Tinto has addressed these challenges in several ways by offering solutions such as RenewAlTM branded aluminium with  4 tonnes of CO2 emissions per tonne of primary aluminium to achieve a 3 times lower CO2 footprint than the industry average, and the ELYSISTM partnership offering unprece- dented carbon-free aluminium smelting technology to eliminate all direct greenhouse gas emissions and produce oxygen as a by- product.

Over the last decade, there has also been a dramatic increase in the number of scientiﬁc publications related to additive manufac- turing. In the area of metal additive manufacturing, the most stud- ied systems after steels and titanium alloys are aluminium alloys [2,3]. For aluminium alloys, the main type of additive manufactur- ing is laser powder bed fusion (LPBF), also known as selective laser melting (SLM) or powder bed fusion – laser beam (PBF-LB). This is the focus of the current paper, and the terms LPBF, SLM and PBF-LB are used synonymously herein.

Considering the signiﬁcant growth in the amount of aluminium powders being used for additive manufacturing, the Aluminum Association has developed an alloy registration system speciﬁcally for aluminium alloy powders known as the Purple Sheets [4]. The ﬁrst aluminium powders registered within the Purple Sheets in 2019 were several high-strength 7xxx alloys developed for LPBF by HRL Laboratories and registered as 7A75.50, 7A75.51, 7A77.50 and 7A77.51 [4,5]. The growing number of alloys now being regis- tered in the Purple Sheets, all of which need to be in commercial production, is testament to the fact that there is a demand for a wide range of aluminium alloys for additive manufacturing. This is in line with a growing number of publications and commercial alloy development efforts focused on aluminium alloys for LPBF.

Currently, the most widely used and studied aluminium alloys for LPBF are still based on the Al-Si foundry alloys (mostly with 7–12 wt% Si and up to 0.6 wt% Mg) as the Si-based eutectic pro- vides excellent castability and printability. However, these alloys typically achieve yield strengths in the range of 150–300 MPa and therefore do not meet the increasing demand for higher strengths. Higher-strength alloys not only increase the potential for applications where high strengths are essential, but can also be beneﬁcial for more ordinary applications by allowing for extra downgauging, light-weighting and associated cost savings in terms of the required powder quantities and printing times.

To date, the prices of commercially-available aluminium alloy powders are variable, ranging from around US$40–80/kg for AlSiMg alloys up to US$200/kg or more for some specialised alloys with exotic ingredients. The quality and sphericity of the powder also affect the price, with plasma atomised powders generally being more spherical and expensive than gas atomised powders [6,7]. On the other hand, aluminium alloy powders can be re- used for multiple builds [6,7]. This can save material and reduce the cost. Although recycled powders deteriorate over time with an accumulation of spatter, soot, satellites and oxidation, which can deteriorate some mechanical properties [6,8], some of these defects can be sieved out or diluted to some extent with the addi-

However, it has become increasingly evident that signiﬁcant challenges are associated with the development of high-strength aluminium alloys for LPBF. In addition to all the usual issues, one of the major challenges for high strength alloys is in relation to printability and associated defects such as hot tearing [3,15–19]. Possible strategies that have been identiﬁed to overcome these challenges include the adaptation of existing high-strength wrought and cast alloys to LPBF, the design of new alloys speciﬁ- cally for LPBF, and the development of aluminium-based compos- ites to achieve unique combinations of properties and processability [20]. The application of these strategies for achieving high-strength has been a rapidly evolving ﬁeld in recent years.

## Page 3

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Although review papers exist in this aspect, such as Refs. [15,20], they mainly reveal the progress achieved up to 2019. Further advances since then are therefore included in this review, such as the later developments of high-strength AlMnSc-based alloys and the next generation of Scalmalloy-based alloys designed speciﬁcally for LPBF.

ceptibility. The Al-Si foundry alloys mostly achieve low-to-medium yield strengths of < 300 MPa with excellent printability, while some Al-Cu foundry alloys can achieve closer to 400 MPa. By con- trast, some of the precipitation hardening wrought alloys (e.g. 2xxx, 7xxx) can offer higher strengthening potential but tend to have large liquidus-to-solidus temperature ranges and high crack- ing susceptibilities. The non-heat-treatable wrought alloys (e.g. 1xxx, 3xxx, 5xxx) mainly achieve lower strengths by solid solution hardening and cold working. However, since cold working is not normally possible in LPBF and these alloys may also be susceptible to cracking during laser melting, they are poor candidates for high strength alloys unless they are speciﬁcally designed to achieve higher strengths with a reduced risk of cracking. Furthermore, some of the alloying elements in the wrought aluminium alloys have high vapor pressures and can evaporate rapidly during laser melting (e.g. Mg, Zn, Li). This can result in possible issues related to solute losses, vapour plumes, spatter, reduced printability, porosity and exacerbated cracking, although some of these can be adjusted for and controlled to some extent [32].

Therefore, the purpose of this paper is to review the latest developments related to high-strength aluminium alloys for LPBF, particularly in past three years, with a focus on how both scientiﬁc and industrial efforts are addressing these challenges. Based on a comprehensive review of the relevant literature, yield strengths are plotted for a wide range of alloys in different tempers, thereby giving fresh insights into the current state-of-the-art with respect to the development of high strength aluminium alloys for LPBF.

## 2. Challenges, opportunities and alloy design approaches

Typical challenges related to the development of aluminium alloys for LPBF may be represented as three key questions:

Fig. 1 shows the typical appearance of cracks in wrought alloys fabricated by LPBF. These cracks tend to extend through multiple melt pools in the build direction and are on the millimetre scale, thereby severely compromising the integrity of the component. They are typically formed in the ﬁnal stages of solidiﬁcation by the combined action of shrinkage, residual stresses and a lack of liquid feeding along the grain boundaries between large columnar grains growing epitaxially in the build direction. Some of the most effective countermeasures to such cracking tendencies, therefore, include grain reﬁnement and compositional adjustments, with the latter typically including measures such as increasing the melt ﬂuidity, improving the temperature vs. fraction solid behaviour in the ﬁnal stages of solidiﬁcation and/or targeting near-eutectic compositions with reduced liquidus-to-solidus temperature ranges [20].

## 1. Can the alloys be produced easily as high-quality spherical

powders with good printing characteristics?

## 2. Can the alloys be printed at high speeds without harmful

defects and with consistently good properties?

## 3. Can the alloys be easily post-processed to achieve both stress-

relieving and the desired properties?

These topics have already been covered extensively in the liter- ature [3,7,15,16,20–31] and will therefore not be re-examined in detail here. However, a scan through this literature reveals that while most of the aluminium-related work has been performed on alloys based on the Al-Si system, there are also several issues that have been highlighted repeatedly to be particularly relevant to the development of higher strength aluminium alloys. These will now be examined under the following headings.

If the alloy composition cannot be modiﬁed, then cracking as shown in Fig. 1 can be reduced or eliminated by adjusting build parameters to reduce residual stresses, such as by increasing the build platform temperature, decreasing the laser scanning speed or using pre-scanning strategies [7,20,34]. Although the latter two of these are generally undesirable as they tend to increase the build time and hence the cost, the use of higher build platform temperatures has been used with some success, such as to counter-

### 2.1. Possible pathways towards higher-strength printable alloys

Most foundry alloys tend to be very printable with minimal risk of cracking, especially when they are designed for casting with near-eutectic compositions, good ﬂuidity and low hot tearing sus-

Fig. 1. Cracking observed through melt pools of a 5xxx alloy at Monash University [33], with Z, the build direction (a) up, and (b) out of the page.

## Page 4

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 2. EBSD grain structures obtained for different alloys after LPBF on an EOS M280 at Monash University [20,33]: (a) AlSi7Mg-357, (b) 5xxx, (c) 5xxx + Sc, and (d) A205.

act cracking in AA6061 [35]. The effectiveness of this approach has also been demonstrated theoretically, but it was concluded that there are limits to what can be done with processing parameters and that the metallurgical strategies are therefore likely to hold more promise [36].

successive laser scan tracks [52–59]. The addition of nucleant par- ticles has been found to be particularly effective for promoting grain reﬁnement and combating cracking in LPBF. This has been achieved through the use of pre-alloyed powders, the blending of different types of powders, the ‘nanofunctionalisation’ of powders or the use of metal matrix composites (e.g. via pre-alloying, pre- blending or the in-situ formation of ceramic particles).

Since foundry alloys rarely exceed about 400 MPa in yield strength, an alternative and increasingly effective pathway towards higher strength has been to modify existing medium to high strength alloys or to design new alloys speciﬁcally for LPBF. This includes seeking to combine some of the best aspects from the different traditional categories of alloys, and where possible, to take advantage of the beneﬁts of the rapid solidiﬁcation in the LPBF process [20]. Some pioneering examples of these approaches include the following:

For example, the addition of about 0.7 wt% Sc to a 5xxx alloy causes such powerful grain reﬁnement that the size of the colum- nar grains in Fig. 2(b) is reduced by an order of magnitude and much of the microstructure is transformed into micron-scale equiaxed grains, as shown in Fig. 2(c). Such ultraﬁne bimodal grain structures are now often seen for alloys with signiﬁcant grain reﬁ- ner additions. With even more powerful grain reﬁnement strate- gies, it is possible to push this columnar-to-equiaxed transition to its limit, thereby resulting in a more rarely seen completely equiaxed structure with micron-scale grains, as is shown for the TiB2-containing foundry alloy A205 in Fig. 2(d). Of course, it goes without saying that the grain structures shown in Fig. 2(c) and 2 (d) will provide a range of beneﬁts in terms of reducing the crack- ing susceptibility, reducing the amount of mechanical anisotropy and providing some grain size strengthening via the Hall-Petch mechanism.

 Making non-heat-treatable 5xxx and 3xxx-based alloys both

crack-free and precipitation or dispersion hardening with the addition of Sc and/or Zr [37–40],  Using Zr and/or Sc additions to make heat-treatable 2xxx, 6xxx

and 7xxx alloys printable [41–44],  Adding a Si eutectic into high strength 7xxx alloys to make

them printable [45], and  Increasing the strength of an AlSi10Mg foundry alloy with alloy-

ing elements such as Cu, Ni and Zr [46] or reinforcement nano- particles, such as TiB2, LaB6 and TiCN [47–51].

It is also possible to use the LPBF processing conditions to pro- mote this columnar-to-equiaxed transition such as by increasing the platform temperature and the volumetric energy density [53]. However, there are certain practical limits to this approach and hence grain reﬁnement strategies or combined strategies are more promising than relying only on LPBF processing strategies. It is important to note that grain reﬁnement strategies can also include a range of powder blending, ‘nanofunctionalisation’ and ceramic particulate solutions as alluded to above. However, some of these approaches can add extra complexities to the process as opposed to the more straightforward use of pre-alloyed powders that already contain grain reﬁners within them.

### 2.2. Grain reﬁnement to counteract cracking and anisotropy via ﬁne

equiaxed grains

Since the LPBF process causes a highly directional solidiﬁcation with very high thermal gradients, it is common to see large colum- nar grains growing epitaxially in the build direction. Such grains can often exceed 100 lm in length and can contribute to some mechanical anisotropy whereby the strength is often higher in the horizontal X-Y plane than in the vertical build direction (Z). However, there are also other factors that can contribute to mechanical anisotropy in LPBF, and some of these can be alleviated with post heat treatment [23]. Nevertheless, such coarse columnar grain structures are typical for LPBF of most foundry and wrought alloys without signiﬁcant grain reﬁner additions, as shown in Fig. 2 (a) and 2(b) for AlSi7Mg-357 and a 5xxx alloy, respectively.

### 2.3. Post heat treatments for stress relieving and strengthening

It has been widely reported that the solidiﬁcation cooling rates in the LPBF process are typically within the range of 103-106 K/s [47,60]. This results in much ﬁner non-equilibrium microstruc- tures than in conventional casting. It also enables much more solute to be placed into solution, and even elements with limited solubility in aluminium can be placed into solid solution in much higher amounts than is possible by solution treatment and quench- ing. For AlSiMg foundry alloys made by LPBF, it is therefore com- mon to see a highly supersaturated matrix and a very ﬁne eutectic with a dendrite arm spacing (or cell spacing) of the order of 1 lm, which is 1–2 orders of magnitude lower than in most cast- ings. Such a rapidly solidiﬁed LPBF microstructure has led to a very high strain hardening capability in the as-fabricated AlSi10Mg

For crack-prone alloys such as the 5xxx alloy discussed in the previous section in relation to Fig. 1, it is normal to see intergran- ular cracking in the build direction between these coarse columnar grains, as highlighted by the arrow in Fig. 2(b). However, a transi- tion to a ﬁne equiaxed grain structure can be promoted by adding solute with a high growth restriction factor (e.g. Ti), inoculating the melt with potent crystallographically matched nucleant particles (e.g. TiB2, TiC, TiN, Al3Sc, Al3Zr, Al3Ta, LaB6) and/or controlling the solidiﬁcation conditions for the thermal gradient, the solid-liquid interface velocity and the amount of re-melting/overlap between

## Page 5

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 3. (a) Horizontal X-Y yield strengths of AlSi7Mg-357 after LPBF with 750W on a Concept Laser X-Line 1000 in the F, T5, O and T6 conditions [29], with corresponding secondary electron micrographs shown at the same magniﬁcation for those tempers: (b) F and T5, (c) O, and (d) T6.

[60,61]. Moreover, Li et al. [47] have demonstrated that the addi- tion of nano-TiB2 in AlSi10Mg can further reﬁne the rapidly solid- iﬁed microstructure, resulting in even better tensile properties in the as-fabricated condition (F), including a UTS of 530 MPa, a YS of 415 MPa and an elongation to fracture of 15.5%.

structure. As a result, it is difﬁcult to take typical heat treatable aluminium alloys and demonstrate peak-aged property beneﬁts for LPBF compared to conventional cast or wrought products.

One alternative to this dilemma is to look for alloys that can age harden or at least resist softening at higher temperatures, such as near the stress-relieving temperature of 300 C. This can maintain some of the beneﬁts of the rapidly solidiﬁed structure with just a simple post-heat treatment that achieves both the stress- relieving and strengthening objectives with a single high- temperature ageing treatment. For the purposes of this paper we call this a T5 temper if it hardens the material and an O temper if it softens the material. This situation could potentially also min- imise the loss of solute to coarse non-hardening precipitates (and hence the loss of T5 strengthening potential) that can result from the intrinsic heat treatment (IHT) effects that occur in the count- less miniature heat affected zones as successive laser scan tracks cause cyclic temperature spikes and partial re-melting of previ- ously solidiﬁed melt pools [66,67].

Rao et al. [62,63] reported that for an AlSi7Mg-357 alloy made by LPBF on an EOS M280, there was 5.4 wt% Si in solid solution in the as-fabricated condition (F), and that this, along with the ultraﬁne eutectic and dislocations from high internal stresses, con- tributed to a yield strength (YS) of 280 MPa and an ultimate tensile strength (UTS) of 426 MPa. After stress relieving for 2 h at 300 C (O temper) and/or solution heat treating for 1 h at 535 C, the amount of Si in solution decreased to < 1 wt%. As a result, the alloy achieved a higher hardness after direct ageing (T5 temper) than after solu- tion treatment and ageing to the T6 condition. On the other hand, increasing the platform temperature from 35 C to 200 C decreased the as-fabricated strengths by about 20–30% due to varying degrees of over-ageing during the fabrication process [64].

Upon LPBF of a similar AlSi7Mg-357 alloy with more than dou- ble the laser power (750 W) and double the powder layer thickness (60 lm), it is evident from Fig. 3 that the as-fabricated eutectic was slightly coarser (though still at least an order of magnitude ﬁner than in castings) and the as-fabricated yield and tensile strengths were somewhat lower at about 230 MPa and 370 MPa, respectively [29]. Direct ageing to the T5 condition increased the yield strength to 290 MPa with little change in the ﬁne eutectic (Fig. 3a and 3b). Stress-relieving for 2 h at 300 C (O temper) decreased the yield strength to just 130 MPa while the Si eutectic broke up and coars- ened slightly and the ductility increased (Fig. 3a and 3c). Upon solution treating for one hour at 543 C and then quenching and ageing to the T6 condition, the yield strength reached 270 MPa while signiﬁcantly coarsened Si particles (2 lm) and AlFeSi nee- dles (2 lm) decreased the ductility (Fig. 3a and 3d).

For example, the addition of slowly diffusing Sc and/or Zr to some otherwise non-heat treatable alloys based on the Al-Mg and Al-Mn systems has been demonstrated to give very good results with a simple post heat treatment at 300–400 C since these elements induce age hardening at much higher temperatures than in normal precipitation hardening aluminium alloys [37–39]. They are therefore also less likely to form IHT-stimulated large non-hardening particles during the LPBF process. As shown in Fig. 4, a high number density of extremely-ﬁne Al3Sc-type strengthening precipitates forms in an Al-2.32Mn-1.42Mg- 0.56Sc-0.13Zr (at.%) alloy [68] subjected to a 300 C/6h heat treat- ment. Such a T5 temper can achieve both stress-relieving and peak-hardening conditions [39], and therefore signiﬁcantly increases the alloy strength. In addition to post heat treatment cost and time savings, such a T5 temper also avoids further problems that can result from solution treatments, such as quench cracking, distortion, discoloration, blistering and the sintering of remaining powder in hollow sections within some complex parts.

The above two examples illustrate clearly that a solution treat- ment destroys the beneﬁts of the ultraﬁne microstructure and high solute supersaturation resulting from the LPBF process. As a result, T6 properties tend to be similar to those of castings in the T6 tem- per, whereas direct ageing to the T5 condition after LPBF can main- tain some beneﬁts from the rapid solidiﬁcation process in terms of both microstructure and strength [65].

### 2.4. Other alloy design approaches

A growing trend in alloy design for additive manufacturing has been the use of increasingly powerful integrated computational materials engineering (ICME) approaches. Usually, at the heart of this approach is the CALPHAD methodology to calculate phase dia- grams and even non-equilibrium phase transformations using thermodynamic and kinetic databases that are constantly being upgraded. This is then combined with other models, experimental data, artiﬁcial intelligence and/or information from other sources to predict compositions and processing conditions that will give desirable combinations of properties. Although it may appear as

There is a general problem here in that precipitation hardening aluminium alloys typically have ageing temperatures in the range of 150–200 C, which is insufﬁcient to achieve adequate stress relieving after LPBF. However, a typical stress relieving treatment of 2 h at 300 C will soften the alloys and require a solution heat treatment to regain strength. This is also the case when high plat- form temperatures are used. Such a solution heat treatment, with or without prior stress relief, will coarsen the microstructure and eliminate many of the beneﬁcial effects of the rapidly solidiﬁed

## Page 6

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 4. High-angular dark-ﬁeld scanning transmission electron microscopy (HAADF-STEM) images showing the secondary strengthening precipitates in an Al-2.32Mn- 1.42Mg-0.56Sc-0.13Zr (at.%) alloy with a simple heat-treatment of 6 h at 300 C: (a) low magniﬁcation, and (b) atomic scale [33].

if the alloy design can be completed on a computer from beginning to end, a signiﬁcant amount of experimentation may still be needed to calibrate and test the models.

more holistic approach covering the whole spectrum across mate- rials, structure, processing and performance [71].

Companies such as Alloyed and QuesTek are now active in developing alloys using such ICME-based approaches. As an exam- ple, QuesTek claims to have developed at least two aluminium alloys for additive manufacturing using an ICME approach [69]:

## 3. Examples of high strength aluminium alloys for LPBF

This section provides examples of high-strength aluminium alloys that have been evaluated or developed for LPBF. The ﬁrst part comes from a survey of the scientiﬁc literature, while the sec- ond part covers high-strength alloys that have already been com- mercialised to some extent.

## 1. A high temperature aluminium alloy that can be used in the as-

fabricated condition and maintain its performance at operating temperatures of > 200 C, and

## 2. A high strength aluminium alloy with greater strength and

elongation than AA7050-T74 along with superior corrosion resistance and good printability, but without the use of ceramic particles or high cost elements. Since this alloy achieves most of its strength by traditional precipitation hardening, one would assume that it probably also requires a solution heat treatment with quenching and subsequent ageing (i.e. T6 temper).

### 3.1. Examples of alloys from the scientiﬁc literature

There are many ways in which data from the literature can be plotted. In this case, the yield strength was chosen as the main property to facilitate ease of comparison in terms of strength. The yield strength data were plotted against the concentrations of the main alloying elements of Si, Cu, Zn, Mg and X in Figs. 5-9, respectively, where X represents other main alloying additions such as Mn, Cr and Ce. In each case, different symbol types were used to differentiate between tempers as explained in the captions, and nominal powder compositions (before LPBF) are shown in the legends.

Another example is an ICME-anchored closed-loop approach involving CALPHAD and analytical methods that was used to design a printable high strength aluminium alloy, followed by gas atomisation, printing parameter optimisation and material characterisation [42]. In this case, Scheil-Gulliver calculations were performed using Thermo-Calc software to determine compositions that are less susceptible to cracking, the TC-PRISMA package was used to maximise the volume fraction of precipitates, and then the loop was closed using readily available strengthening models together with experimental observations. This resulted in an Al– 1.5Cu–0.8Sc–0.4Zr (wt%) alloy where the Sc and Zr provide precip- itation hardening and grain reﬁnement, while the amount of Cu was controlled to give solid solution hardening without excessive corrosion. After LPBF, the yield strength increased from 129 MPa in the as-fabricated condition (F) to 349 MPa in the directly aged condition (T5).

#### 3.1.1. Al-Si alloys

For the highly printable Al-Si alloys in Fig. 5, it is evident that the commonly used Al-7Si-Mg, Al-10Si-Mg and Al-12Si systems typically have yield strengths in the range of about 150–300 MPa [60,72–74,79]. Only a few of the Al-7Si-Mg and Al-10Si-Mg alloys can achieve 300–330 MPa in the as-fabricated (F) [29,61,62,65,75] or directly aged (T5) tempers [75–77]. These tem- pers can achieve higher strengths due to the high degree of solute supersaturation and the ﬁne rapid solidiﬁcation microstructure, but such beneﬁts tend to be eliminated by the high temperature treatments that are normally required to relieve residual stresses in complex industrial components [29,61,62,65,75]. In the solution treated and aged temper (T6) it is more common to see properties that are closer to those of castings, with yield strengths in the range of about 170–270 MPa. In some stress-relieving annealed conditions (O), the strength can be even lower, depending on the degree of ‘over-ageing’.

Similar or related approaches have also been used by others on certain aspects, such as to eliminate cracking [55]. By contrast, some are promoting the application of metallurgical knowledge to mechanistic models and machine learning to improve metal additive manufacturing capabilities [70], or the application of 21st century digital technologies to additive manufacturing in a

## Page 7

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 5. Plot of yield strength against silicon content for Al-Si casting alloys made by LPBF, with nominal powder compositions and tempers shown in the legend. Different tempers are represented by different symbols: triangles for the as-fabricated condition (F), circles for solution treated and aged conditions (T6), squares for solution treated and naturally aged conditions (T4), diamonds for directly aged conditions (T5), and crosses for annealed conditions (O). The vertical dotted lines show typical yield strength ranges for the common F357, AlSi10Mg and AlSi12 alloys in different tempers based on data reported in several review papers [7,23,25,26,28].

Fig. 6. Plot of yield strength against copper content for Al-Cu wrought and casting alloys made by LPBF, with nominal powder compositions and tempers shown in the legend. Different tempers are represented by different symbols: triangles for the as-fabricated condition (F), circles for solution treated and aged conditions (T6), diamonds for directly aged conditions (T5), and squares for naturally aged conditions (T4).

The alloys with about 4.1 wt% Si demonstrate a signiﬁcant increase in as-fabricated strength with increasing Mg content [78]. On the other hand, the Al-12Si alloys [79] contain more eutec- tic and are more printable but contain little or no Mg and are there- fore not the solution when high strengths are required.

Nevertheless, when a higher Fe content combined with Mn are added to Al-12Si, the as-fabricated yield strength can be improved to 305 MPa [80]. Interestingly, the T6 yield strength of the Al-8.9Si- 2.4Cu alloy was only 206 MPa [81], suggesting that such Cu addi- tions provide no obvious beneﬁts over the typical Mg addition in

## Page 8

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 7. Plot of yield strength against zinc content for Al-Zn wrought alloys made by LPBF, with nominal powder compositions and tempers shown in the legend. Different tempers are represented by different symbols: triangles for the as-fabricated condition (F), circles for solution treated and aged conditions (T6), and diamonds for directly aged conditions (T5).

Fig. 8. Plot of yield strength against magnesium content for alloys based on the Al-Mg system made by LPBF, with nominal powder compositions and tempers shown in the legend. Different tempers are represented by different symbols: triangles for the as-fabricated condition (F) and diamonds for directly aged conditions (T5).

the AlSiMg alloys. However, an extra addition of Mn to the Al-11Si- Cu alloy increased the T6 and F temper yield strengths to 288 MPa and 350 MPa, respectively [82].

based alloy components that require some form of a post-LPBF stress-relieving treatment (i.e. O or T6 tempers) [84,85]. Further- more, whilst such particulates can be very effective in increasing the ultimate tensile strength by increasing the strain hardening capacity via Orowan looping (as is also the case for ﬁne-scale Si particles in the F and T5 conditions [60,61,86], increasing the yield strength via dispersion hardening typically requires an optimised high volume fraction of smaller nano-scale particulates.

The only Al-Si based alloys with even higher F temper yield strengths of 415 and 440 MPa in Fig. 5(b) contain signiﬁcant addi- tions of 100 nm TiB2 particles and 30–50 nm TiC particles, respec- tively [47,83]. However, such nano-composite alloys tend to require special powder preparation treatments (e.g. blending and ball milling), and it is also not clear how they respond to stress- relieving and/or solution treatments. Other results in Fig. 5 show that TiB2, LaB6 and WC additions to Al-10Si-Mg did not increase the yield strength signiﬁcantly as the reported F or O temper strengths were all below 325 MPa. Nevertheless, such particles can act as powerful grain reﬁners and have been demonstrated to give both fully equiaxed ultraﬁne grain structures and high ulti- mate tensile strengths (up to 562 MPa UTS for the Al-9.5Si-0.5Mg- 2.0Ti-0.2C alloy with 30–50 nm TiC particles) [83]. However, these are still mostly experimental alloys, and in practice, it is difﬁcult to achieve much more than about 300 MPa in yield strength for Al-Si

#### 3.1.2. Al-Cu alloys

The Al-Cu alloys in Fig. 6 are based on both high-strength wrought 2xxx alloys and high-strength foundry 2xx alloys. It is evi- dent that T6 yield strengths in the range of 280–380 MPa can be achieved with the addition of transition metal elements (e.g. Mn, V, Zr) [87,88] and/or Mg. On the other hand, an Al-4.0Cu-0.7Mg- 1.1Li-0.4Ag was shown to achieve a T6 yield strength of 521 MPa and a UTS of 587 MPa [89]. However, this alloy had to be printed at a very slow speed to avoid cracking and only 0.82 wt% Li remained after LPBF. The loss of 24% of the Li due to evaporation

## Page 9

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 9. Plot of yield strength against content of main alloying addition (X) for some other alloys made by LPBF, with nominal powder compositions and tempers shown in the legend. Different tempers are represented by different symbols: triangles for the as-fabricated condition (F), diamonds for directly aged conditions (T5), circles for solution treated and aged conditions (T6) and crosses for annealed conditions (O).

during LPBF presents challenges not just in terms of composition control and cost, but also in terms of potential defects such as porosity and cracking.

Ag achieved yield strengths of 269–322 MPa already in the as- fabricated F temper, so even higher strengths could be expected with appropriate T6 heat treatment [96–98]. This alloy has very isotropic properties as the TiB2 particles are such powerful grain reﬁners that they give a fully equiaxed micron-scale grain struc- ture (Fig. 2d), which is rarely seen in LPBF.

By contrast, the Al-4.2Cu-2.0Mg-0.6Mn alloys show that the as- fabricated yield strength can be increased from 256 to 464 MPa with the addition of up to 2 wt% Zr [41,90,91]. Here the Zr also acts as a grain reﬁner and therefore helps to eliminate cracks and make these alloys more printable. However, such high Zr contents can pose processing challenges as Zr dramatically increases the liq- uidus temperature and can easily precipitate as coarse and brittle intermetallic particles. As a result, much of this type of work has been performed by blending Zr particles or nano-particles directly into the powder.

Interestingly, for some alloys, it is possible for a higher yield strength to be achieved in the F temper than in the T6 temper, as is the case for the Al-4.4Cu-1.3Mg-0.8Mn-1.3Zr alloy [99] and the Al-3.8Cu-1.1Mg-0.4Mn-0.7Ti alloy that was inoculated with Ti nanoparticles for the purpose of achieving grain reﬁnement and avoiding hot tearing [56]. Also, the alloys with 6.3 wt% Cu achieved a much lower T6 yield strength of 150 MPa than the variants with

### 5.3 wt% Cu (352–383 MPa) [100]. This suggests that small changes

in LPBF processing conditions, chemical composition and/or heat treatment parameters can have a big impact on the build integrity and the ﬁnal properties of such Al-Cu alloys [101,102].

Since many of the Al-Cu alloys tend to be susceptible to crack- ing in the LPBF process, a range of measures have been explored to make the alloys more printable. Some of these have already been mentioned above, such as using low printing speeds or additions of Zr particles. For the Al-8.6Cu-0.45Mn-0.9Zr alloy with an as- fabricated (F) and T5 yield strength of 275 MPa [92] and 341 MPa [93] respectively, cracking was avoided by utilising a high Cu content, a high Zr content, a high LPBF platform temperature of 200 C and a somewhat lower laser power and print speed. For the Al-2.3Cu-1.8Mg alloy, a 1.5 wt% Ti addition changed the grain structure from coarse columnar to ﬁne and mostly equiaxed due to the high growth restriction factor of Ti and possible Al3Ti nucle- ant particles. This eliminated the risk of cracking and also increased the as-fabricated (F) yield strength from 150 to 293 MPa [94]. While this strength is still relatively low, it is inter- esting to note that a pre-alloyed powder was used in this work, thereby eliminating the extra challenges associated with the blending of different powders or the management of nanoparticles (though such high Ti contents can also be challenging to deal with in the production of pre-alloyed powders).

In general, it is evident that T6 heat treatment is normally required and that this results in no obvious microstructure or strength beneﬁts over the high strength wrought or cast alloy counterparts. One exception is the ICME-designed Al-1.5Cu- 0.8Sc-0.4Zr alloy, which is the only Al-Cu alloy in Fig. 6 with a T5 temper [42,103]. It achieves a big increase in yield strength from 129 to 150 MPa in the F temper to 280–370 MPa after a very simple ageing treatment of 20 h at 290 C. This treatment provides a level of stress relieving while also avoiding a solution treatment, thereby maintaining beneﬁts from the rapid solidiﬁcation while also avoid- ing the challenges and extra processing associated with solution heat treatments. Moreover, the combined addition of Sc and Zr causes grain reﬁnement, eliminates cracking and provides a signif- icant amount of hardening from the nano-Al3(Sc,Zr) particles that precipitate out at 290 C. Such alloys exhibit enhanced thermal sta- bility, but care must be taken to avoid the precipitation of coarse W-phase particles (Al5–8ScCu4–7), which can form above about 260 C and thereby decrease the beneﬁcial effects of the Sc addi- tion [104].

Another approach to avoid cracking and achieve a very ﬁne and fully equiaxed grain structure is to include micron-scale TiB2 par- ticles or nano-scale CaB6 in the pre-alloyed powder, as in the case of Al-4.2Cu-1.4Mg-0.6Mn-0.6Ca-1.1B that exhibited a yield strength of 457 MPa [95] in the as-fabricated condition and in the case of the Al-4.6Cu-0.3Mg-3.3Ti-1.5B-0.2Ag alloy that achieved a yield strength of 343 MPa in the T6 condition [33], though the Ag content and the strength here were lower than what is expected for A205. Other variants of this alloy with 0.6–0.7 wt%

#### 3.1.3. Al-Zn alloys

The Al-Zn alloys in Fig. 7 are based on the high strength 7xxx wrought alloys. However, as these alloys are also prone to cracking during LPBF, numerous measures had to be taken to make them printable.

## Page 10

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

When Martin et al. [44] ﬁrst tried to print conventional AA7075, this resulted in large columnar grains and serious cracking. Upon ‘nanofunctionalisation’ by the addition of 1 vol% of hydrogen- stabilised zirconium (ZrH2) nanoparticles, they achieved a mostly equiaxed ﬁne grain structure without cracking. After solution treating and ageing, a T6 yield strength of 325–373 MPa was achieved for this Al-5.4Zn-2.3Mg-1.5Cu-0.2Cr-2Zr alloy [44]. The lower-than-expected strength was partially attributed to the loss of 25% of the Zn and 32% of the Mg during LPBF. Subsequent work with a reduced laser energy density decreased these evaporative losses and thereby increased the T6 yield strength to 418 MPa with an elongation of 3–5% [105]. This work also demonstrated that the combination of hot isostatic pressing (HIP) with a T6 heat treat- ment could be used to eliminate porosity and thereby increase the elongation to 15–17%. Another similar work using Nb nanopar- ticles in an Al-4.4Zn-1.9Mg-1.3Cu alloy also achieved similar T6 yield strength of 412 MPa but with a better elongation of 12% [106].

of some hours at 300–400 C. This can increase the yield strength by 50–200 MPa from F to T5, while also eliminating the need for a separate stress-relieving treatment. Furthermore, the rapid solid- iﬁcation in the LPBF process allows signiﬁcantly more solute to be placed into solution than is possible in traditional ingot metallurgy, thereby enabling higher than normal additions of elements with low solubility limits (e.g. Sc, Zr).

It is evident from Fig. 8 that all the alloys with a yield strength of > 375 MPa contain Sc, and that none of the AlMgSc alloys have a T5 yield strength below this [40,117–124]. These alloys with T5 yield strengths typically in the range of 450–520 MPa are mostly based on the Scalmalloy concept that was pioneered by Frank Palm at Airbus [37]. On the other hand, there are some AlMgZr alloys with 0.9–2.1 wt% Zr that have T5 yield strengths of 318– 365 MPa [125,126]. Whilst Zr is cheaper and can provide even more thermal stability than Sc, such high Zr contents can also pose processing challenges (e.g. high liquidus temperatures and poten- tially brittle Al-Zr intermetallics) and cannot match Sc in terms of strengthening potential. On the other hand, considering that raw material costs are only a fraction of the overall cost of a LPBF component and that higher strengths enable further savings in terms of downgauging and reduced printing time, the overall cost of a ﬁnal optimised component is not necessarily lower with cheaper alloys [127].

Zhou et al. [107] investigated a wide range of LPBF processing parameters for an Al-6Zn-2Mg alloy and found that all the tested combinations of laser power and speed resulted in cracking and porosity, with Zn and Mg losses increasing signiﬁcantly with decreasing laser speed. By adding 0.7 wt% Sc and 0.3 wt% Zr, they were able to avoid this cracking while also demonstrating that Sc and Zr have low vapour pressures and do not evaporate during LPBF. A variant of this alloy (Al-6.0Zn-1.9Mg-0.8Sc-0.2Zr in Fig. 7) achieved a ﬁne bimodal grain structure with yield strengths of 284 MPa (F) and 418 MPa (T6) [108]. The challenge here is that the MgZn2 hardening precipitates form at 120 C, whereas the Al3(Sc,Zr) hardening precipitates form at 300 C.

In general, all these alloys achieve solid solution strengthening mainly from Mg, and precipitation/dispersion strengthening from the Sc/Zr additions with a simple T5 post-heat treatment. However, care must be taken to avoid excessive Mg evaporation and oxida- tion, which is known to affect printability and cause defect forma- tion at the higher Mg contents. The next generation of Scalmalloy-inspired alloys from Airbus/APWorks, known as Cal- ciscal and Scancromal, use additions of Ca and Cr to apparently address these challenges and bring about further improvements in printability and surface ﬁnish with approximately similar levels of strength [40,128].

A totally different approach to make Al-Zn-Mg alloys more printable is to add Si to form a eutectic, as pioneered by Sistiaga et al. [45]. The Al-6.8Zn-6.5Si-2.0Mg-1.3Cu-0.2Zr alloy in Fig. 7 uses this concept to avoid cracking and achieve yield strengths of 313– 332 MPa (F) and 370–402 MPa after direct ageing for 2 h at 165 C (T5) [109]. The Al-7.0Zn-3.0Mg-2.9Si-1.0Cu-1.0Zr alloy was also printable due to the combined effects of Si and Zr, with a yield strength of 350 MPa in the F temper [110]. Similarly, for the Al-5 .1Zn-2.9Si-1.9Mg-1.5Cu-1.0Zr-0.3Cr alloy, cracking was avoided by adding both Si and Zr, and a yield strength of up to 397 MPa was achieved in the F temper [111]. It is not entirely clear what the best post heat treatment strategy would be for these alloys if a stress relief is required.

#### 3.1.5. Other alloys

Fig. 9 shows recent work on other alloy systems that have been developed or adapted for additive manufacturing, with the x-axis showing the concentration of the main alloying element. The lean- est alloys on this plot are AA6061 variants with about 1 wt% Mg. This heat-treatable wrought 6xxx alloy is notoriously prone to cracking during LPBF. One solution to eliminate cracking was to use a build platform temperature of 500 C to reduce the residual stresses and effectively anneal the material during the LPBF pro- cess [35]. This resulted in as-fabricated (F) and T6 heat-treated yield strengths of 66–75 MPa and 282–290 MPa, respectively, which are close to the annealed (O) and peak-aged (T6) strengths for wrought AA6061. However, care needs to be taken with this approach since the thermal conditions can change along the build height, thereby causing microstructure and property changes from bottom to top. Another solution that was effective in eliminating cracking was to add 0.15 wt% Sc to the AA6061 [43]. This gave an as-fabricated (F) yield strength of 300 MPa and a more reﬁned grain structure.

The highest strength in Fig. 7 is a T6 yield strength of 460– 499 MPa, with an associated F temper yield strength of 220– 355 MPa [112–114]. In this case, the compositions were obtained by ball milling micron-scale TiB2 and Si particles or nano-scale TiC and TiH2 or B particles together with 7xxx powder (QC10) to achieve powerful grain reﬁnement and improved printability. In general, most of the alloys in this section are a signiﬁcant deviation from the wrought 7xxx compositions and have not yet been able to demonstrate signiﬁcantly higher strengths than the wrought alloys on which they are based.

#### 3.1.4. Al-Mg alloys

Unlike the previously considered heat-treatable alloys, the Al- Mg alloys are known to achieve much of their strength by solid solution hardening (and work hardening for the 5xxx wrought alloys). They are not particularly castable and can suffer from Mg evaporation and oxidation issues. However, with the addition of Sc and/or Zr, these alloys become both printable (due to grain reﬁnement) and heat treatable (due to Al3Sc and/or Al3Zr precipi- tation) [115,116,118–124], though Si was also added for similar reasons in the alloys with 6–14 wt% Mg. Additions of Sc and Zr allow for great combinations of properties to be achieved when appropriate alloying is combined with a simple T5 heat treatment

The highest strength alloys in Fig. 9 are clearly the AlMnSc alloys that were speciﬁcally developed for LPBF [39,68,129–131]. Out of all the alloys presented so far in Figs. 5-8, these are the only alloys that have been demonstrated to achieve  550 MPa in yield strength. With a nominal Mn addition of 4.5 wt% for both solid solution strengthening and the formation of Al6Mn dispersoids, a Mg addition of around 1–2 wt% for extra solid solution strengthen- ing without degrading printability or corrosion resistance, and an optimised combination of Sc and Zr for both grain reﬁnement and precipitation hardening, this alloy achieves exceptional prop- erties after a very simple T5 ageing treatment of several hours at

## Page 11

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

300 C. Typical yield strengths are about 400–440 MPa in the as- fabricated (F) condition and 550–570 MPa in the direct-aged T5 condition, though a more concentrated variant of this alloy recently achieved yield strengths of up to 508 MPa (F) and 621 MPa (T5) [132]. These alloys also perform very well at elevated temperatures due to the combined effects of Mn, Sc and Zr.

some extent. Most of the data here are taken from company web- sites, material data sheets or related publications. As a result, they may or may not be peer-reviewed and should be treated accord- ingly. The intention here is not to promote or endorse one com- pany or product over another or even to provide veriﬁed property data, but rather, to provide examples of high-strength aluminium alloys in the marketplace. Since there is still only a lim- ited number of aluminium alloys available on the market that can achieve signiﬁcantly higher yield strengths after LPBF than those of the commonly used AlSiMg alloys, it is the view of the authors that the alloys presented herein provide a representative snapshot of the main types of high-strength aluminium alloys that are cur- rently available for commercial LPBF (though there could of course also be some other high-strength alloys and producers that the authors are not aware of). The commonly used AlSiMg alloys are not included here as they rarely exceed 300 MPa in yield strength and have already received widespread attention elsewhere. It is also important to note that just because an alloy is shown to have higher or lower properties herein does not make it better or worse because there are many other important aspects that need to be considered when choosing an alloy for LPBF (and users should ver- ify performance claims for themselves). Furthermore, the alloys and properties presented in this section should be considered within the context of the scientiﬁc literature and the discussion in the previous sections for the purpose of elucidating general trends and behaviour rather than speciﬁc property data.

The second highest strength alloy in Fig. 9 is the Al-4Cr-1.5Zr alloy, exhibiting a yield strength of 410 MPa after the T5 heat treat- ment [133]. Similar to AlMnSc alloys, the bimodal grain structure consisted of coarse columnar and ﬁne equiaxed grains present in the microstructure owing to heterogeneous nucleation by the Al3- Zr phase. In addition, a ﬁnely dispersed Al3Zr in the size of nanometres was precipitated by T5 heat treatment, providing pre- cipitation strengthening. The Cr contributed to the strength via solid solution hardening and Cr-containing dispersoids.

The Al-2.6Cr-0.7Sc-0.3Zr alloys exhibit the next highest yield strength of 388–395 MPa in the T5 temper, which represents a sig- niﬁcant age hardening increment from 206 MPa in the F temper [134]. However, it is interesting to note that by replacing Mg with Cr for improved printability, these Scancromal alloys achieved a lower strength and a less desirable coarse columnar grain structure compared to Scalmalloy [134,135]. It seems that the non- hardening primary Cr-intermetallics do not act as potent grain reﬁning nuclei and that they also consume some of the Sc and Zr [135]. On the other hand, an Al-1Ti-1Sc-0.4Zr alloy by the name of Scantital achieved a much more desirable ultra-ﬁne equiaxed grain structure, though the hardness was still signiﬁcantly lower than that of Scalmalloy [135]. It should be noted here that the Scantital powder production route was more complex than for the other alloys as it included melt spinning, extrusion and elec- trode induction melting inert gas atomization (EIGA) to produce the Al-Sc-Zr base alloy, which was then mechanically alloyed together with nano-Ti powder.

In Fig. 10, the main commercially available high strength alu- minium alloys are ranked in terms of the maximum reported yield strength from 262 MPa up to 585 MPa. Although the ﬁrst two alloys do not exceed 300 MPa in any temper, they do demonstrate how Elementum 3D has been able to improve the strength and printability of wrought 1xxx and 6xxx alloys with their proprietary Reactive Additive Manufacturing (RAM) technology in which alloys are effectively transformed into aluminium matrix composites by the in-situ formation of ceramic particles [149]. Other examples where high strength wrought alloys were made printable with 2 or 10 wt% ceramic additions are A2024-RAM10 (F), A2024-RAM2 (T6), A7050-RAM2 (T74) and A2024-RAM10 (T6), with maximum reported yield strengths of 379, 400, 483 and 535 MPa, respectively [149]. The sub-micron or micron-scale ceramic particles appear to provide grain reﬁnement to counter hot tearing, while also offering improvements in other properties such as wear resistance, Young’s modulus and elevated temperature strength.

The alloys with 8–12 wt% Ce in Fig. 9 show some recent efforts to increase the range of aluminium alloys for LPBF [136–139]. The Al-10Ce-8Mn and Al-10.5Ce-3.1Ni-1.2Mn alloys were developed speciﬁcally for elevated temperature applications, while the Al- 12Ce alloy offers good printability due to its ﬁne eutectic and could potentially be developed further to give higher yield strengths than its currently reported 222 MPa in the as-fabricated condition (F).

A wide range of other alloys have also been explored with the aim of utilising the rapid solidiﬁcation beneﬁts of the LPBF process, but often the samples were so small that tensile properties are not available. Examples include AlCe and AlCo alloys [140], AlErZr alloys [141], AlFe alloys [142,143], AlFeVSi alloys [144,145], AlCa- NiMn alloys [146], as well as AlTi and AlTiSi alloys [147]. Interest- ingly, the Al-2.5Ti and Al-2.5Ti-0.7Si made by LPBF of powder mixtures gave ﬁne bimodal grain structures without cracking while also exhibiting some modest age hardening in the Si- containing alloy [147]. Some of these alloys could potentially be developed further by adding strengthening elements and appropri- ate heat treatments.

The AlMgZr alloys have already been discussed in relation to Fig. 8. The Addalloy 5T range of alloys from NanoAl LLC [125,150,151] shown in Fig. 10 offers maximum yield strengths of 290 and 410 MPa in the F and T5 tempers, respectively. On the other hand, the Al-5Mg-Zr-TM alloy RS-507 from Rusal achieves a T5 yield strength of 325 MPa with a UTS of 420 MPa and an elongation of 12% [152]. Rusal also developed the Al- 4.5Mg-0.3Sc-TM alloy RS-553 with an upper yield strength of 450 MPa and they claim that whilst Sc can be replaced by Zr and other transition metal (TM) elements, signiﬁcantly higher concen- trations of Zr and TMs are needed to achieve similar strengthening and grain reﬁnement effects as 0.3 wt% Sc [152]. The fact that Sc is a more effective strengthening element is well known and is also supported by the data in Figs. 8-9, where all the alloys above 375 MPa in yield strength contain Sc (mostly together with Mg, Mn and Zr). Other commercially available Sc-containing alloys in Fig. 10 include AlMgScZr Scalmalloy [153,154] from APWorks GmbH with an upper yield strength of 500 MPa (T5), and AlMnSc HOT Al [155] from Amaero International Ltd with upper yield strengths of 438 and 575 MPa in the F and T5 tempers, respec- tively. These alloys typically contain about 0.6–0.8 wt% Sc. All the alloys with Sc and/or Zr mentioned in this paragraph have been designed speciﬁcally for LPBF and exhibit a ﬁne bimodal grain

Research efforts are also underway to develop aluminum matrix composites and nanocomposites (AMCs and AMNCs) for LPBF. For example, it has been demonstrated that an AMNC with up to

## 35 vol% nano-TiC particles can give dramatic improvements in

terms of reﬂectivity, modulus, strength and high-temperature sta- bility over standard aluminium alloys [148]. However, many of these materials are still in their early stages of development, and there are many processing and industrialisation challenges to be overcome.

### 3.2. Examples of commercial high-strength alloys for LPBF

The ﬁnal section of this paper deals with high-strength alu- minium alloys that have already been commercialised for LPBF to

## Page 12

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 10. Plot showing maximum reported yield strengths for commercially available aluminium alloys made by LPBF for as fabricated (F), directly aged (T5), solution treated and aged (T6), solution treated and over-aged (T7), and annealed (O) conditions, which are shown by different colors.

Fig. 11. Plot showing yield strength against elongation to fracture for commercially available aluminium alloys made by LPBF, with alloy names, tempers and suppliers shown in the legend. Dashed lines represent alloys with deliberately added particulates. Different symbols represent different tempers. Diamonds show T5 tempers (direct ageing at 300–400 C) on alloys designed speciﬁcally for LPBF with Sc and/or Zr additions. Note that elongations can vary with specimen geometry, which was not always provided, and that properties towards the lower left of each box (shaded triangles) are more realistically achievable than those towards the upper right.

structure, very high strengths and great thermal stability. Further- more, they are the only alloys in Fig. 10 that can achieve such exceptional properties with just a simple T5 heat treatment of some hours at 300–400 C (i.e. without a solution treatment).

The best combination of properties is achieved after solution treatment and ageing to T7, after which these alloys also offer good fatigue and elevated temperature properties.

The ﬁnal alloy in Fig. 10 is the 7xxx + Zr / 7A77.60L alloy from HRL Laboratories [5,157], which is effectively a high strength wrought 7xxx alloy that has been made printable by the addition of 1 vol% of hydrogen-stabilised zirconium (ZrH2) nanoparticles. It is claimed that this alloy can achieve a yield strength of up to 585 MPa after solution treating and ageing to T6, but it is not clear how such a high strength is achieved as the associated scientiﬁc lit- erature and discussion related to Fig. 7 reveal a much lower max- imum yield strength of 418 MPa.

Another category in Fig. 10 is the TiB2 and Ag containing Al-Cu A205 foundry-based alloys, which have already been discussed in relation to Fig. 2d and 6. Originally developed by Aeromet Interna- tional Ltd. as the high-strength A20XTM aerospace casting alloy, the powder variants are now offered by Aluminium Materials Tech- nologies Ltd [156]. These alloys are highly printable and achieve a micron-scale fully equiaxed microstructure, with maximum yield strengths for different alloy and temper variants as follows:

The plot of yield strength against elongation in Fig. 11 shows typical property ranges for some of the higher strength alloys and tempers from Fig. 10. When taking the centre of each box as

 A205 / 2A05.60L: 385 MPa (F); 440 MPa (T7); 310 MPa (O)  A205-F1 / 2B05.60L: 325 MPa (F); 405 MPa (T7)

## Page 13

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Fig. 12. Plot showing yield strengths at different testing temperatures (from room temperature up to 300 C) for commercially available aluminium alloys made by LPBF, with alloy names, tempers and suppliers shown in the legend. Note that these data were taken from supplier data sheets and it was not always indicated how long these alloys had been exposed at the test temperatures prior to testing.

a point of comparison, it is evident that among the wrought-based 7xxx alloys, 7xxx + Zr (T6) provides a better combination of strength and ductility than A7050-RAM2 (T74). However, the rea- sons for this are not entirely clear based on the limited information that is available. On the other hand, a comparison between the Al- Cu alloys with deliberately added particulates reveals that the wrought-based A2024-RAM (T6) achieves a higher strength but lower elongation to fracture than the foundry-based A205 (T7) variants. Furthermore, among the alloys that do not require a solu- tion treatment, AlMnSc HOT Al (T5) achieves the highest strength, followed by AlMgScZr Scalmalloy (T5), AlMgZrSc RS-553 (T5) and then AlMgZr Addalloy 5T (T5).

 There is a demand for highly printable high-strength aluminium

alloys for LPBF, and more such alloys are gradually becoming available for industrial use.  The biggest challenges are to ﬁnd ways to combine high

strength with good processability in terms of powder feedstock preparation, printability and post-heat treatment since high strength alloys are typically less processable than the widely used low-medium strength AlSiMg foundry-based alloys.  One speciﬁc challenge with high-strength alloys is their ten-

dency to crack during LPBF. A promising solution to this prob- lem is to add grain reﬁning elements or particulates such as Ti, Sc, Zr, TiB2, TiC or other ceramic particles. If such additions can also cause signiﬁcant extra hardening effects (e.g. Sc or some well-dispersed nano/sub-micron particles), then there are further synergistic beneﬁts that can be exploited, including elevated temperature strength and other properties.  High concentrations of Zn, Mg and Li can be problematic as they

Finally, the plot of yield strength against temperature in Fig. 12 reveals that the alloys with deliberately added micron or sub- micron scale particulates achieve exceptional yield strengths at elevated temperatures. Among the alloys without particulate addi- tions, the best performer from 25 to 250 C is AlMnSc HOT Al (T5), which Amaero has aptly called a ‘‘High Operating Temperature” alloy [155]. In addition to the strengthening effects and thermal stability of an AlMgScZr alloy like Scalmalloy (T5), the high Mn content in AlMnSc HOT Al gives it signiﬁcant further strengthening beneﬁts from both a high concentration of ﬁne Al6Mn dispersoids and Mn in solution. By contrast, AlMgZr Addalloy 5T (T5) exhibits a lower yield strength at 25 to 250 C as it lacks those extra strengthening beneﬁts from Mn and Sc – even though Al3Zr disper- soids are known to be more thermally stable than Al3Sc or even Al3(Sc,Zr).

evaporate easily during the LPBF process, thereby reducing their strengthening effects and triggering a range of possible defects.  When common heat treatable foundry or wrought aluminium

alloys are adapted to LPBF, then the stress-relieving treatments that are normally applied to industrially printed components will tend to cause signiﬁcant over-ageing and loss of strength. As a result, most of these alloys will then require subsequent solution treatment, quenching and ageing to T6 or T7 tempers. Apart from the extra challenges of solution treating and quenching complex 3D printed components, this also removes most of the beneﬁts of the ﬁne rapidly solidiﬁed LPBF microstructure and thereby results in similar strengths as for the wrought or cast counterparts.  Perhaps the simplest and most effective way to capitalise on the

## 4. Conclusion

Based on an extensive review of the scientiﬁc and industrial lit- erature on high-strength aluminium alloys for additive manufac- turing by laser powder bed fusion (LPBF), the following conclusions are drawn:

beneﬁts of the ﬁne rapidly solidiﬁed LPBF microstructure is to use a pre-alloyed powder of a high strength printable alloy that either maintains its strength or age hardens during industrial

## Page 14

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

stress-relieving treatments at about 250–400 C. This concept is best exhibited by the growing range of AlMgScZr, AlMgZr and AlMnSc alloys that achieve yield strengths in the range of 325 to 575 MPa after a very simple post-LPBF T5 heat treatment of some hours at 300–400 C.

[19] J. Elambasseril, M.J. Benoit, S. Zhu, M.A. Easton, E. Lui, C.A. Brice, M. Qian, M.

Brandt, Effect of process parameters and grain reﬁnement on hot tearing susceptibility of high strength aluminum alloy 2139 in laser powder bed fusion, Prog. Addit. Manuf. (2022), https://doi.org/10.1007/s40964-021- 00259-2. [20] P. Rometsch, Q. Jia, K.V. Yang, X. Wu, Aluminum alloys for selective laser

melting – towards improved performance, in: F. Froes, R. Boyer (Eds.), Additive Manufacturing for the Aerospace Industry, Elsevier, 2019, pp. 301- 325. https://doi.org/10.1016/B978-0-12-814062-8.00016-9. [21] Y. Ding, J.A. Muñiz-Lerma, M. Trask, S. Chou, A. Walker, M. Brochu,

Declaration of Competing Interest

Microstructure and mechanical property considerations in additive manufacturing of aluminum alloys, MRS Bull. 41 (10) (2016) 745–751. [22] J.L. Leirmo, I. Baturynska, Challenges and proposed solutions for aluminium in

The authors declare that they have no known competing ﬁnan- cial interests or personal relationships that could have appeared to inﬂuence the work reported in this paper.

laser powder bed fusion, Proc. CIRP 93 (2020) 114–119, https://doi.org/ 10.1016/j.procir.2020.03.090. [23] E. Sert, L. Hitzler, M. Merkel, E. Werner, A. Öchsner, Additive Manufacturing:

A Review of the Inﬂuence of Building Orientation and Post Heat Treatment on the Mechanical Properties of Aluminium Alloys, in: H. Altenbach, A. Öchsner (Eds.), State of the Art and Future Trends in Material Modeling, Advanced Structured Materials, Springer, 2019, pp. 349-366. https://doi.org/10.1007/ 978-3-030-30355-6_14. [24] B. Poorganji, E. Ott, R. Kelkar, A. Wessman, M. Jamshidinia, Review: Materials

Acknowledgement

The authors wish to acknowledge Arvida Research and Develop- ment Centre of Rio Tinto Aluminium and Monash Centre for Addi- tive Manufacturing for the technical and funding supports.

Ecosystem for Additive Manufacturing Powder Bed Fusion Processes, JOM 72 (2020) 561–576, https://doi.org/10.1007/s11837-019-03892-z. [25] P. Ponnusamy, R.A.R. Rashid, S.H. Masood, D. Ruan, S. Palanisamy, Mechanical

Properties of SLM-Printed Aluminium Alloys: A Review, Materials (MDPI) 13 (2020) 4301, https://doi.org/10.3390/ma13194301. [26] Z. Wang, R. Ummethala, N. Singh, S. Tang, C. Suryanarayana, J. Eckert, K.G.

References

Prashanth, Selective Laser Melting of Aluminum and Its Alloys, Materials (MDPI) 13 (2020) 4564, https://doi.org/10.3390/ma13204564. [27] P. Wang, J. Eckert, K. Prashanth, M. Wu, I. Kaban, L. Xi, S. Scudino, A review of

[1] Wohlers report 2020. Wohlers Associates. [2] I.M. Kusoglu, B. Gökce, S. Barcikowski, Research trends in laser powder bed

fusion of Al alloys within the last decade, Addit. Manuf. 36 (2020) 101489, https://doi.org/10.1016/j.addma.2020.101489. [3] D. Zhang, S. Sun, D. Qiu, M.A. Gibson, M.S. Dargusch, M. Brandt, M. Qian, M.

particulate-reinforced aluminum matrix composites fabricated by selective laser melting, Trans. Nonferrous Met. Soc. China 30 (2020) 2001–2034, https://doi.org/10.1016/S1003-6326(20)65357-2. [28] J. Zhang, B. Songa, Q. Wei, D. Bourell, Y. Shi, A review of selective laser melting

Easton, Review: Metal Alloys for Fusion-Based Additive Manufacturing, Adv. Eng. Mater. 20 (2018) 1700952, https://doi.org/10.1002/adem.201700952. [4] P. Smith, J. Cowie, J. Weritz, Registration System for Aluminum Alloys Used in

of aluminum alloys: Processing, microstructure, property and developing trends, J. Mater. Sci. Tech. 35 (2019) 270–284, https://doi.org/10.1016/j. jmst.2018.09.004. [29] K.V. Yang, P. Rometsch, C.H.J. Davies, A. Huang, X. Wu, Effect of heat

Additive Manufacturing, Light Met. Age 77 (2019) 72–75. [5] A. Svendsen, A True Reinvention of Metallurgy – HRL Develops High Strength

Aluminum Alloy Powders for Additive Manufacturing, Light Met. Age 77 (2019) 30–33. [6] P. Moghimian, T. Poirié, M. Habibnejad-Korayem, J.A. Zavala, J. Kroeger, F.

treatment on the microstructure and anisotropy in mechanical properties of A357 alloy produced by selective laser melting, Mater. Des. 154 (2018) 275– 290, https://doi.org/10.1016/j.matdes.2018.05.026. [30] K.V. Yang, P. Rometsch, T. Jarvis, J. Rao, S. Cao, C. Davies, X. Wu, Porosity

Marion, F. Larouche, Metal powders in additive manufacturing: A review on reusability and recyclability of common titanium, nickel and aluminum alloys, Addit. Manuf. 43 (2021) 102017, https://doi.org/10.1016/j. addma.2021.102017. [7] N.T. Aboulkhair, M. Simonelli, L. Parry, I. Ashcroft, C. Tuck, R. Hague, 3D

formation mechanisms and fatigue response in Al-Si-Mg alloys made by selective laser melting, Mater. Sci. Eng., A 712 (2018) 166–174, https://doi. org/10.1016/j.msea.2017.11.078. [31] H.R. Kotadia, G. Gibbons, A. Das, P.D. Howes, A review of Laser Powder Bed

Printing of Aluminium Alloys: Additive Manufacturing of Aluminium Alloys Using Selective Laser Melting, Prog. Mater Sci. 106 (2019) 100578, https://doi. org/10.1016/j.pmatsci.2019.100578. [8] H. Shen, P. Rometsch, X. Wu, A. Huang, Inﬂuence of gas ﬂow speed on laser

Fusion Additive Manufacturing of aluminium alloys: Microstructure and properties, Addit. Manuf. 46 (2021) 102155. [32] W. Stopyra, K. Gruber, I. Smolina, T. Kurzynowski, B. Kuz´nicka, Laser powder

bed fusion of AA7075 alloy: Inﬂuence of process parameters on porosity and hot cracking, Addit. Manuf. 35 (2020) 101270, https://doi.org/10.1016/j. addma.2020.101270. [33] Unpublished work at Monash University. [34] F. Bosio, H. Shen, Y. Liu, M. Lombardi, P. Rometsch, X. Wu, Y. Zhu, A. Huang,

plume attenuation and powder bed particle pickup in laser powder bed fusion, JOM 72 (2020) 1039–1051, https://doi.org/10.1007/s11837-020- 04020-y. [9] A.H. Maamoun, M. Elbestawi, G.K. Dosbaeva, S.C. Veldhuis, Thermal post-

processing of AlSi10Mg parts produced by Selective Laser Melting using recycled powder, Addit. Manuf. 21 (2018) 234–247. [10] K. Kellens, M. Baumers, T.G. Gutowski, W. Flanagan, R. Lifset, J.R. Duﬂou,

Production strategy for manufacturing large-scale AlSi10Mg components by laser powder bed fusion, JOM 73 (2021) 770–780, https://doi.org/10.1007/ s11837-020-04523-8. [35] S.Z. Uddin, L.E. Murr, C.A. Terrazas, P. Morton, D.A. Roberson, R.B. Wicker,

Environmental Dimensions of Additive Manufacturing: Mapping Application Domains and Their Environmental Implications, J. Ind. Ecol. 21 (S1) (2017) S49–S68. [11] M. Möller, B. Vykhtar, C. Emmelmann, Z. Li, J. Huang, Sustainable production

Processing and characterization of crack-free aluminum 6061 using high- temperature heating in laser powder bed fusion additive manufacturing, Addit. Manuf. 22 (2018) 405–415, https://doi.org/10.1016/j. addma.2018.05.047. [36] A. Sonawane, G. Roux, J.J. Blandin, A. Despres, G. Martin, Cracking mechanism

of aircraft systems: carbon footprint and cost potential of additive manufacturing in aircraft systems, International Workshop on Aircraft System Technologies, February 19–20, Hamburg, Germany, 2019. [12] A. Anderson, S. Gallegos, B. Rezaie, F. Azarmi, Present and Future Sustainability Development of 3D Metal Printing, Eur. J. Sustain. Dev. Res. 5 (2021) em0168. [13] S. Solaimani, A. Parandian, N. Nabiollahi, A Holistic View on Sustainability in

and its sensitivity to processing conditions during laser powder bed fusion of a structural aluminum alloy, Materialia 15 (2021) 100976, https://doi.org/ 10.1016/j.mtla.2020.100976. [37] K. Schmidtke, F. Palm, A. Hawkins, C. Emmelmann, Process and Mechanical

Properties: Applicability of a Scandium modiﬁed Al-alloy for Laser Additive Manufacturing, Phys. Proc. 12 (2011) 369–374, https://doi.org/10.1016/j. phpro.2011.03.047. [38] J.R. Croteau, S. Grifﬁths, M.D. Rossell, C. Leinenbach, C. Kenel, V. Jansen, D.N.

Additive and Subtractive Manufacturing: A Comparative Empirical Study of Eyewear Production Systems, Sustainability 13 (2021) 10775, https://doi.org/ 10.3390/su131910775. [14] https://amgta.org (accessed on 7 March 2022). [15] A. Aversa, G. Marchese, A. Saboori, E. Bassini, D. Manfredi, S. Biamino, D.

Seidman, D.C. Dunand, N.Q. Vo, Microstructure and mechanical properties of Al-Mg-Zr alloys processed by selective laser melting, Acta Mater. 153 (2018) 35–44, https://doi.org/10.1016/j.actamat.2018.04.053. [39] Q. Jia, P. Rometsch, P. Kürnsteiner, Q. Chao, A. Huang, M. Weyland, L.

Ugues, P. Fino, M. Lombardi, New Aluminum Alloys Speciﬁcally Designed for Laser Powder Bed Fusion: A Review, Materials 12 (2019) 1007, https://doi. org/10.3390/ma12071007. [16] S.L. Sing, W.Y. Yeong, Review: Laser powder bed fusion for metal additive

Bourgeois, X. Wu, Selective laser melting of a high strength Al-Mn-Sc alloy: Alloy design and strengthening mechanisms, Acta Mater. 171 (2019) 108– 118, https://doi.org/10.1016/j.actamat.2019.04.014. [40] L. Deillon, F. Jensch, F. Palm, M. Bambach, A new high strength Al–Mg–Sc

manufacturing: perspectives on recent developments, Virtual. Phys. Prototyp. 15 (2020) 359–370, https://doi.org/10.1080/17452759.2020.1779999. [17] H. Hyer, L. Zhou, S. Park, T. Huynh, A. Mehta, S. Thapliyal, R.S. Mishra, Y. Sohn,

alloy for laser powder bed fusion with calcium addition to effectively prevent magnesium evaporation, J. Mater. Process. Technol. 300 (2022) 117416, https://doi.org/10.1016/j.jmatprotec.2021.117416. [41] H. Zhang, H. Zhu, X. Nie, J. Yin, Z. Hu, X. Zeng, Effect of Zirconium addition on

Elimination of extraordinarily high cracking susceptibility of aluminum alloy fabricated by laser powder bed fusion, J. Mater. Sci. Tech. 103 (2022) 50–58, https://doi.org/10.1016/j.jmst.2021.06.023. [18] J. Fu, H. Li, X. Song, M.W. Fu, Multi-scale defects in powder-based additively

crack, microstructure and mechanical behavior of selective laser melted Al-

manufactured metals and alloys, J. Mater. Sci. Tech. 122 (2022) 165–199, https://doi.org/10.1016/j.jmst.2022.02.015.

## Page 15

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

Cu-Mg alloy, Scr. Mater. 134 (2017) 6–10, https://doi.org/10.1016/j. scriptamat.2017.02.036. [42] S. Thapliyal, M. Komarasamy, S. Shukla, L. Zhou, H. Hyer, S. Park, Y. Sohn, R.S.

[64] H. Rao, S. Giet, K. Yang, X. Wu, C.H.J. Davies, The inﬂuence of processing

parameters on aluminium alloy A357 manufactured by Selective Laser Melting, Mater. Des. 109 (2016) 334–346, https://doi.org/10.1016/ j.matdes.2016.07.009. [65] J.C. Pereira, E. Gil, L. Solaberrieta, M. San Sebastián, Y. Bilbao, P.P. Rodríguez,

Mishra, An integrated computational materials engineering-anchored closed- loop method for design of aluminum alloys for additive manufacturing, Materialia 9 (2020) 100574, https://doi.org/10.1016/j.mtla.2019.100574. [43] N. Qbau, N.D. Nam, N.X. Ca, N.T. Hien, The crack healing effect of scandium in

Comparison of AlSi7Mg0.6 alloy obtained by selective laser melting and investment casting processes: Microstructure and mechanical properties in as-built/as-cast and heat-treated conditions, Mater. Sci. Eng. A 778 (2020) 139124, https://doi.org/10.1016/j.msea.2020.139124. [66] P. Kürnsteiner, M.B. Wilms, A. Weisheit, P. Barriobero-Vilac, E.A. Jägle, D.

aluminum alloys during laser additive manufacturing, J. Manuf. Process. 50 (2020) 241–246, https://doi.org/10.1016/j.jmapro.2019.12.050. [44] J.H. Martin, B.D. Yahata, J.M. Hundley, J.A. Mayer, T.A. Schaedler, T.M. Pollock,

3D printing of high-strength aluminium alloys, Nature 549 (2017) 365–369, https://doi.org/10.1038/nature23894. [45] M.L.M. Sistiaga, R. Mertens, B. Vrancken, X. Wang, B.V. Hooreweder, J.P. Kruth,

Raabe, Massive nanoprecipitation in an Fe-19Ni-xAl maraging steel triggered by the intrinsic heat treatment during laser metal deposition, Acta Mater. 129 (2017) 52–60, https://doi.org/10.1016/j.actamat.2017.02.069. [67] P. Kürnsteiner, P. Bajaj, A. Gupta, M.B. Wilms, A. Weisheit, X. Li, C. Leinenbach,

J.V. Humbeeck, Changing the alloy composition of Al7075 for better processability by selective laser melting, J. Mater. Process. Tech. 238 (2016) 437–445, https://doi.org/10.1016/j.jmatprotec.2016.08.003. [46] X. Garmendia, S. Chalker, M. Bilton, C.J. Sutcliffe, P.R. Chalker, Microstructure

B. Gault, E.A. Jägle, D. Raabe, Control of thermally stable core-shell nano- precipitates in additively manufactured Al-Sc-Zr alloys, Addit. Manuf. 32 (2020) 100910, https://doi.org/10.1016/j.addma.2019.100910. [68] D. Bayoumy, K. Kwak, T. Boll, S. Dietrich, D. Schliephake, J. Huang, J. Yi, K.

and mechanical properties of Cu-modiﬁed AlSi10Mg fabricated by Laser- Powder Bed Fusion, Materialia 9 (2020) 100590, https://doi.org/10.1016/j. mtla.2020.100590. [47] X.P. Li, G. Ji, Z. Chen, A. Addad, Y. Wu, H.W. Wang, J. Vleugels, J. Van

Takashima, X. Wu, Y. Zhu, A. Huang, Origin of non-uniform plasticity in a high-strength Al-Mn-Sc based alloy produced by laser powder bed fusion, J. Mater. Sci. Technol. 103 (2021) 121–133, https://doi.org/10.1016/j. jmst.2021.06.042. [69] QuesTek website: https://www.questek.com/materials/alloys-for-am/ (accessed on 22nd May, 2021). [70] T. DebRoy, T. Mukherjee, H.L. Wei, J.W. Elmer, J.O. Milewski, Metallurgy,

Humbeeck, J.P. Kruth, Selective laser melting of nano-TiB2 decorated AlSi10Mg alloy with high fracture strength and ductility, Acta Mater. 129 (2017) 183–193, https://doi.org/10.1016/j.actamat.2017.02.062. [48] Y.K. Xiao, H. Chen, Z.Y. Bian, T.T. Sun, H. Ding, Q. Yang, Y. Wu, Q. Lian, Z. Chen,

H.W. Wang, Enhancing strength and ductility of AlSi10Mg fabricated by selective laser melting by TiB2 nanoparticles, J. Mater. Sci. Tech. 109 (2022) 254–266, https://doi.org/10.1016/j.jmst.2021.08.030. [49] Q. Tan, J. Zhang, N. Mo, Z. Fan, Y.u. Yin, M. Bermingham, Y. Liu, H. Huang, M.-

mechanistic models and machine learning in metal printing, Nat. Rev. Mater. 6 (2021) 48–68, https://doi.org/10.1038/s41578-020-00236-1. [71] D. Gu, X. Shi, R. Poprawe, D.L. Bourell, R. Setchi, J. Zhu, Material-structure-

performance integrated laser-metal additive manufacturing, Science 372 (2021) eabg1487. https://science.sciencemag.org/content/372/6545/ eabg1487. [72] A. Salandari-Rabori, P. Wang, Q. Dong, V. Fallah, Enhancing as-built microstructural integrity and tensile properties in laser powder bed fusion of AlSi10Mg alloy using a comprehensive parameter optimization procedure, Mater. Sci. Eng., A 805 (2021) 140620, https://doi.org/10.1016/j. msea.2020.140620. [73] M. Liu, N. Takata, A. Suzuki, M. Kobashi, M. Kato, Enhancement in strength

X. Zhang, A novel method to 3D-print ﬁne-grained AlSi10Mg alloy with isotropic properties via inoculation with LaB6 nanoparticles, Addit. Manuf. 32 (2020) 101034, https://doi.org/10.1016/j.addma.2019.101034. [50] P. He, H. Kong, Q. Liu, M. Ferry, J.J. Kruzic, X. Li, Elevated temperature

mechanical properties of TiCN reinforced AlSi10Mg fabricated by laser powder bed fusion additive manufacturing, Mater. Sci. Eng., A 811 (2021) 141025, https://doi.org/10.1016/j.msea.2021.141025. [51] T. Minasyan, I. Hussainova, Laser Powder-Bed Fusion of Ceramic Particulate

Reinforced Aluminum Alloys: A Review, Materials 15 (2022) 2467, https:// doi.org/10.3390/ma15072467. [52] D. Zhang, A. Prasad, M.J. Bermingham, C.J. Todaro, M.J. Benoit, M.N. Patel, D.

and ductility of laser powder bed fused Al–12Si alloy by introducing nanoscale precipitates, Addit. Manuf. Lett. 1 (2021) 100008, https://doi.org/ 10.1016/j.addlet.2021.100008. [74] T. Kimura, T. Nakamoto, Microstructures and mechanical properties of A356

Qiu, D.H. StJohn, M. Qian, M.A. Easton, Grain reﬁnement of alloys in fusion- based additive manufacturing processes, Metall. Mater. Trans. A 51 (2020) 4341–4359, https://doi.org/10.1007/s11661-020-05880-4. [53] K.V. Yang, Y. Shi, F. Palm, X. Wu, P. Rometsch, Columnar to equiaxed

(AlSi7Mg0.3) aluminum alloy fabricated by selective laser melting, Mater. Des. 89 (2016) 1294–1301, https://doi.org/10.1016/j.matdes.2015.10.065. [75] B. Zhang, W. Wei, W. Shi, Y. Guo, S. Wen, X. Wu, K. Gao, L. Rong, H. Huang, Z.

transition in Al-Mg(-Sc)-Zr alloys produced by selective laser melting, Scr. Mater. 145 (2018) 113–117, https://doi.org/10.1016/j. scriptamat.2017.10.021. [54] J.H. Martin, B. Yahata, J. Mayer, R. Mone, E. Stonkevitch, J. Miller, M.R.

Nie, Effect of heat treatment on the microstructure and mechanical properties of Er-containing Al-7Si-0.6 Mg alloy by laser powder bed fusion, J. Mater. Res. Technol. 18 (2022) 3073–3084, https://doi.org/10.1016/j.jmrt.2022.04.023. [76] J.H. Rao, P. Rometsch, X. Wu, C.H.J. Davies, The processing and heat treatment

O’Masta, T. Schaedler, J. Hundley, P. Callahan, T. Pollock, Grain reﬁnement mechanisms in additively manufactured nano-functionalized aluminum, Acta Mater. 200 (2020) 1022–1037, https://doi.org/10.1016/j. actamat.2020.09.043. [55] T.M. Pollock, A.J. Clarke, S.S. Babu, Design and tailoring of alloys for additive

of selective laser melted Al-7Si-0.6Mg alloy, in: F. Froes, R. Boyer (Eds.), Additive Manufacturing for the Aerospace Industry, Elsevier, 2019, pp. 143– 161, https://doi.org/10.1016/B978-0-12-814062-8.00008-X. [77] H. Zhang, Y. Wang, J.J. Wang, D.R. Ni, D. Wang, B.L. Xiao, Z.Y. Ma, Achieving

superior mechanical properties of selective laser melted AlSi10Mg via direct aging treatment, J. Mater. Sci. Tech. 108 (2022) 226–235, https://doi.org/ 10.1016/j.jmst.2021.07.059. [78] T. Kimura, T. Nakamoto, T. Ozaki, K. Sugita, M. Mizuno, H. Araki, Microstructural formation and characterization mechanisms of selective laser melted Al–Si–Mg alloys with increasing magnesium content, Mater. Sci. Eng., A 754 (2019) 786–798, https://doi.org/10.1016/j.msea.2019.02.015. [79] K.G. Prashanth, S. Scudino, H.J. Klauss, K.B. Surreddi, L. Löber, Z. Wang, A.K.

manufacturing, Metall. Mater. Trans. A 51 (2020) 6000–6019, https://doi.org/ 10.1007/s11661-020-06009-3. [56] Q. Tan, J. Zhang, Q. Sun, Z. Fan, G. Li, Y. Yin, Y. Liu, M.X. Zhang, Inoculation

treatment of an additively manufactured 2024 aluminium alloy with titanium nanoparticles, Acta Mater. 196 (2020) 1–16, https://doi.org/ 10.1016/j.actamat.2020.06.026. [57] Q. Tan, Y. Yin, Z. Fan, J. Zhang, Y. Liu, M.X. Zhang, Uncovering the roles of

LaB6-nanoparticle inoculant in the AlSi10Mg alloy fabricated via selective laser melting, Mater. Sci. Eng., A 800 (2021) 140365, https://doi.org/10.1016/ j.msea.2020.140365. [58] X. Li, G. Li, M.-X. Zhang, Q. Zhu, Novel approach to additively manufacture

Chaubey, U. Kühn, J. Eckert, Microstructure and mechanical properties of Al– 12Si produced by selective laser melting: effect of heat treatment, Mater. Sci. Eng., A 590 (2014) 153–160, https://doi.org/10.1016/j.msea.2013.10.023. [80] X. Ai, J. Wang, T. Wen, F. Yang, X. Dong, H. Yang, S. Ji, A high Fe-containing

high-strength Al alloys by laser powder bed fusion through addition of hybrid grain reﬁners, Addit. Manuf. 48 (2021) 102400, https://doi.org/10.1016/j. addma.2021.102400. [59] P. Mair, J. Braun, L. Kaserer, L. March, D. Schimback, I. Letofsky-Papst, G.

AlSi12 alloy fabricated by laser powder bed fusion, J. Mater. Res. Technol. 18 (2022) 4513–4521, https://doi.org/10.1016/j.jmrt.2022.04.008. [81] J. Fiocchi, C.A. Bifﬁ, A. Tuissi, Selective laser melting of high-strength primary

AlSi9Cu3 alloy: Processability, microstructure, and mechanical properties, Mater. Des. 191 (2020) 108581, https://doi.org/10.1016/ j.matdes.2020.108581. [82] A.V. Pozdniakov, A.Y. Churyumov, I.S. Loginova, D.K. Daubarayte, D.K. Ryabov,

Leichtfried, Unique microstructure evolution of a novel Ti-modiﬁed Al-Cu alloy processed using laser powder bed fusion, Mater. Today Commun. 31 (2022) 103353, https://doi.org/10.1016/j.mtcomm.2022.103353. [60] B. Chen, S.K. Moon, X. Yao, G. Bi, J. Shen, J. Umeda, K. Kondoh, Strength and

V.A. Korolev, Microstructure and properties of novel AlSi11CuMn alloy manufactured by selective laser melting, Mater. Lett. 225 (2018) 33–36, https://doi.org/10.1016/j.matlet.2018.04.077. [83] X. Li, S. Shi, S. Han, X. Hu, Q. Zhu, H. Lu, W. Li, Y. Shi, H. Ding, Microstructure,

strain hardening of a selective laser melted AlSi10Mg alloy, Scr. Mater. 141 (2017) 45–49, https://doi.org/10.1016/j.scriptamat.2017.07.025. [61] N. Takata, M. Liu, H. Kodaira, A. Suzuki, M. Kobashi, Anomalous strengthening

by supersaturated solid solutions of selectively laser melted Al–Si-based alloys, Addit. Manuf. 33 (2020) 101152, https://doi.org/10.1016/j. addma.2020.101152. [62] J.H. Rao, Y. Zhang, X. Fang, Y. Chen, X. Wu, C.H.J. Davies, The origins for tensile

solidiﬁcation behavior and mechanical properties of Al-Si-Mg-Ti/TiC fabricated by selective laser melting, Addit. Manuf. 34 (2020) 101326, https://doi.org/10.1016/j.addma.2020.101326. [84] J.H. Martin, B.D. Yahata, E.C. Clough, J.A. Mayer, J.M. Hundley, T.A. Schaedler,

properties of selective laser melted aluminium alloy A357, Addit. Manuf. 17 (2017) 113–122, https://doi.org/10.1016/j.addma.2017.08.007. [63] J.H. Rao, Y. Zhang, K. Zhang, A. Huang, C.H.J. Davies, X. Wu, Multiple

Additive manufacturing of metal matrix composites via nanofunctionalization, MRS Commun. 8 (2018) 297–302, https://doi.org/ 10.1557/mrc.2018.95. [85] U. Tradowsky, J. White, R.M. Ward, N. Read, W. Reimers, M.M. Attallah,

precipitation pathways in an Al-7Si-0.6Mg alloy fabricated by selective laser melting, Scr. Mater. 160 (2019) 66–69, https://doi.org/10.1016/j. scriptamat.2018.09.045.

Selective laser melting of AlSi10Mg: Inﬂuence of post-processing on the microstructural and tensile properties development, Mater. Des. 105 (2016) 212–222, https://doi.org/10.1016/j.matdes.2016.05.066.

## Page 16

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

[86] Y.K. Xiao, Z.Y. Bian, Y. Wu, G. Ji, Y.Q. Li, M.J. Li, Q. Lian, Z. Chen, A. Addad, H.W.

[107] L. Zhou, H. Hyer, S. Thapliyal, R.S. Mishra, B. McWilliams, K. Cho, Y. Sohn,

Wang, Effect of nano-TiB2 particles on the anisotropy in an AlSi10Mg alloy processed by selective laser melting, J. Alloy. Compd. 798 (2019) 644–655, https://doi.org/10.1016/j.jallcom.2019.05.279. [87] Z. Hu, H. Zhang, H. Zhu, Z. Xiao, X. Nie, X. Zeng, Microstructure, mechanical

Process-Dependent Composition, Microstructure, and Printability of Al-Zn- Mg and Al-Zn-Mg-Sc-Zr Alloys Manufactured by Laser Powder Bed Fusion, Metall. Mater. Trans. A 51 (2020) 3215–3227, https://doi.org/10.1007/ s11661-020-05768-3. [108] L. Zhou, H. Pan, H. Hyer, S. Park, Y. Bai, B. McWilliams, K. Cho, Y. Sohn,

properties and strengthening mechanisms of AlCu5MnCdVA aluminum alloy fabricated by selective laser melting, Mater. Sci. Eng., A 759 (2019) 154–166, https://doi.org/10.1016/j.msea.2019.04.114. [88] Z. Hu, Y. Qi, S. Gao, X. Nie, H. Zhang, H. Zhu, X. Zeng, Aging responses of an Al-

Microstructure and tensile property of a novel AlZnMgScZr alloy additively manufactured by gas atomization and laser powder bed fusion, Scr. Mater. 158 (2019) 24–28, https://doi.org/10.1016/j.scriptamat.2018.08.025. [109] R. Casati, M. Coduri, M. Riccio, A. Rizzi, M. Vedani, Development of a high

Cu alloy fabricated by selective laser melting, Addit. Manuf. 37 (2021) 101635, https://doi.org/10.1016/j.addma.2020.101635. [89] Y. Qi, H. Zhang, X. Nie, Z. Hu, H. Zhu, X. Zeng, A high strength Al–Li alloy

strength Al-Zn-Si-Mg-Cu alloy for selective laser melting, J. Alloy. Compd. 801 (2019) 243–253, https://doi.org/10.1016/j.jallcom.2019.06.123. [110] L. Li, R. Li, T. Yuan, C. Chen, M. Wang, J. Yuan, Q. Weng, Microstructures and

produced by laser powder bed fusion: Densiﬁcation, microstructure, and mechanical properties, Addit. Manuf. 35 (2020) 101346, https://doi.org/ 10.1016/j.addma.2020.101346. [90] X. Nie, H. Zhang, H. Zhu, Z. Hu, L. Ke, X. Zeng, Effect of Zr content on

mechanical properties of Si and Zr modiﬁed Al-Zn-Mg-Cu alloy-A comparison between selective laser melting and spark plasma sintering, J. Alloy. Compd. 821 (2020) 153520, https://doi.org/10.1016/j.jallcom.2019.153520. [111] L. Li, R. Li, T. Yuan, C. Chen, Z. Zhang, X. Li, Microstructures and tensile

formability, microstructure and mechanical properties of selective laser melted Zr modiﬁed Al-4.24Cu-1.97Mg-0.56Mn alloys, J. Alloy. Compd. 764 (2018) 977–986, https://doi.org/10.1016/j.jallcom.2018.06.032. [91] X. Nie, H. Zhang, H. Zhu, Z. Hu, Y. Qi, X. Zeng, On the role of Zr content into

properties of a selective laser melted Al–Zn–Mg–Cu (Al7075) alloy by Si and Zr microalloying, Mater. Sci. Eng., A 787 (2020) 139492, https://doi.org/ 10.1016/j.msea.2020.139492. [112] S.Y. Zhou, Y. Su, H. Wang, J. Enz, T. Ebel, M. Yan, Selective laser melting

Portevin-Le Chatelier (PLC) effect of selective laser melted high strength Al- Cu-Mg-Mn alloy, Mater. Lett. 248 (2019) 5–7, https://doi.org/10.1016/ j.matlet.2019.03.112. [92] A. Shyam, A. Plotkowski, S. Bahl, K. Sisco, L.F. Allard, Y. Yang, J.A. Haynes, R.R.

additive manufacturing of 7xxx series Al-Zn-Mg-Cu alloy: Cracking elimination by co-incorporation of Si and TiB2, Addit. Manuf. 36 (2020) 101458, https://doi.org/10.1016/j.addma.2020.101458. [113] X. Liu, Y. Liu, Z. Zhou, Q. Zhan, Enhanced strength and ductility in Al-Zn-Mg-

Dehoff, An additively manufactured AlCuMnZr alloy microstructure and tensile mechanical properties, Materialia 12 (2020) 100758, https://doi.org/ 10.1016/j.mtla.2020.100758. [93] R.A. Michi, K. Sisco, S. Bahl, L.F. Allard, K.B. Wagner, J.D. Poplawsky, D.N.

Cu alloys fabricated by laser powder bed fusion using a synergistic grain- reﬁning strategy, J. Mater. Sci. Tech. 124 (2022) 41–52, https://doi.org/ 10.1016/j.jmst.2021.12.078. [114] B. Huang, Y. Liu, Z. Zhou, W. Cheng, X. Liu, Selective laser melting of 7075

Leonard, R.R. Dehoff, A. Plotkowski, A. Shyam, Microstructural evolution and strengthening mechanisms in a heat-treated additively manufactured Al–Cu– Mn–Zr alloy, Mater. Sci. Eng., A 840 (2022) 142928, https://doi.org/10.1016/j. msea.2022.142928. [94] J. Zhang, J. Gao, B. Song, L. Zhang, C. Han, C. Cai, K. Zhou, Y. Shi, A novel crack-

aluminum alloy inoculated by Al–Ti–B: Grain reﬁnement and superior mechanical properties, Vacuum 200 (2022) 111030, https://doi.org/ 10.1016/j.vacuum.2022.111030. [115] Z. Wang, X. Lin, N. Kang, Y. Hu, J. Chen, W. Huang, Strength-ductility synergy

free Ti-modiﬁed Al-Cu-Mg alloy designed for selective laser melting, Addit. Manuf. 38 (2021) 101829, https://doi.org/10.1016/j.addma.2020.101829. [95] P. Mair, L. Kaserer, J. Braun, J. Stajkovic, C. Klein, D. Schimback, L. Perﬂer, E.

of selective laser melted Al-Mg-Sc-Zr alloy with a heterogeneous grain structure, Addit. Manuf. 34 (2020) 101260, https://doi.org/10.1016/j. addma.2020.101260. [116] J. Bi, Z. Lei, Y. Chen, X.i. Chen, Z.e. Tian, J. Liang, X. Qin, X. Zhang, Densiﬁcation,

Zhuravlev, O. Kessler, G. Leichtfried, Dependence of mechanical properties and microstructure on solidiﬁcation onset temperature for Al2024–CaB6 alloys processed using laser powder bed fusion, Mater. Sci. Eng., A 833 (2022) 142552, https://doi.org/10.1016/j.msea.2021.142552. [96] P. Mair, L. Kaserer, J. Braun, N. Weinberger, I. Letofsky-Papst, G. Leichtfried,

microstructure and mechanical properties of an Al-14.1Mg-0.47Si-0.31Sc- 0.17Zr alloy printed by selective laser melting, Mater. Sci. Eng. A 774 (2020) 138931, https://doi.org/10.1016/j.msea.2020.138931. [117] Y. Shi, K. Yang, S.K. Kairy, F. Palm, X. Wu, P.A. Rometsch, Effect of platform

Microstructure and mechanical properties of a TiB2-modiﬁed Al–Cu alloy processed by laser powder-bed fusion, Mater. Sci. Eng., A 799 (2021) 140209, https://doi.org/10.1016/j.msea.2020.140209. [97] R. Xu, R. Li, T. Yuan, P. Niu, M. Wang, Z. Lin, Microstructure, metallurgical

temperature on the porosity, microstructure and mechanical properties of an Al–Mg–Sc–Zr alloy fabricated by selective laser melting, Mater. Sci. Eng., A 732 (2018) 41–52, https://doi.org/10.1016/j.msea.2018.06.049. [118] R. Ma, C. Peng, Z. Cai, R. Wang, Z. Zhou, X. Li, X. Cao, Manipulating the

defects and hardness of AlCuMgLiZr alloy additively manufactured by selective laser melting, J. Alloy. Compd. 835 (2020) 155372, https://doi.org/ 10.1016/j.jallcom.2020.155372. [98] M.H. Ghoncheh, M. Sanjari, A. Shojaei Zoeram, E. Cyr, B. Shalchi Amirkhiz, A.

microstructure and tensile properties of selective laser melted Al-Mg-Sc-Zr alloy through heat treatment, J. Alloy. Compd. 831 (2020) 154773, https:// doi.org/10.1016/j.jallcom.2020.154773. [119] L. Cordova, T. Bor, M. Smit, S. Carmignato, M. Campos, T. Tinga, Effects of

Lloyd, M. Haghshenas, M. Mohammadi, On the microstructure and solidiﬁcation behavior of new generation additively manufactured Al-Cu- Mg-Ag-Ti-B alloys, Addit. Manuf. 37 (2021) 101724, https://doi.org/10.1016/j. addma.2020.101724. [99] Y. Wang, X. Lin, N. Kang, Z. Wang, Y. Liu, W. Huang, Inﬂuence of post-heat

powder reuse on the microstructure and mechanical behaviour of Al–Mg–Sc– Zr alloy processed by laser powder bed fusion (LPBF), Addit. Manuf. 36 (2020) 101625, https://doi.org/10.1016/j.addma.2020.101625. [120] A.B. Spierings, K. Dawson, K. Kern, F. Palm, K. Wegener, SLM-processed Sc-

and Zr modiﬁed Al-Mg alloy: mechanical properties and microstructural effects of heat treatment, Mater. Sci. Eng., A 701 (2017) 264–273, https://doi. org/10.1016/j.msea.2017.06.089. [121] R. Li, M. Wang, Z. Li, P. Cao, T. Yuan, H. Zhu, Developing a high-strength Al-

treatment on the microstructure and mechanical properties of Al-Cu-Mg-Zr alloy manufactured by selective laser melting, J. Mater. Sci. Tech. 111 (2022) 35–48, https://doi.org/10.1016/j.jmst.2021.09.036. [100] M.C.H. Karg, B. Ahuja, S. Wiesenmayer, S.V. Kuryntsev, M. Schmidt, Effects of

Mg-Si-Sc-Zr alloy for selective laser melting: Crack-inhibiting and multiple strengthening mechanisms, Acta Mater. 193 (2020) 83–98, https://doi.org/ 10.1016/j.actamat.2020.03.060. [122] J. Bi, Z. Lei, Y. Chen, X. Chen, N. Lu, Z. Tian, X. Qin, An additively manufactured

Process Conditions on the Mechanical Behavior of Aluminium Wrought Alloy EN AW-2219 (AlCu6Mn) Additively Manufactured by Laser Beam Melting in Powder Bed, Micromachines 8 (2017) 23, https://doi.org/10.3390/ mi8010023. [101] D. Koutny, D. Palousek, L. Pantelejev, C. Hoeller, R. Pichler, L. Tesicky, J. Kaiser,

Al-14.1Mg-0.47Si-0.31Sc-0.17Zr alloy with high speciﬁc strength, good thermal stability and excellent corrosion resistance, J Mater. Sci. Tech. 67 (2021) 23–35, https://doi.org/10.1016/j.jmst.2020.06.036. [123] J. Bi, Z. Lei, Y. Chen, X.i. Chen, Z.e. Tian, X. Qin, J. Liang, X. Zhang, Effect of Al3

Inﬂuence of Scanning Strategies on Processing of Aluminum Alloy EN AW 2618 Using Selective Laser Melting, Materials (MDPI) 11 (2018) 298, https:// doi.org/10.3390/ma11020298. [102] P. Wang, C. Gammer, F. Brenne, T. Niendorf, J. Eckert, S. Scudino, A heat

(Sc, Zr) and Mg2Si precipitates on microstructure and tensile properties of selective laser melted Al-14.1Mg-0.47Si-0.31Sc-0.17Zr alloy, Intermetallics 123 123 (2020) 106822, https://doi.org/10.1016/j.intermet.2020.106822. [124] J. Bi, Z. Lei, Y. Chen, X. Chen, Z. Tian, N. Lu, X. Qin, J. Liang, Microstructure,

treatable TiB2/Al-3.5Cu-1.5Mg-1Si composite fabricated by selective laser melting: Microstructure, heat treatment and mechanical properties, Compos. B Eng. 147 (2018) 162–168, https://doi.org/10.1016/ j.compositesb.2018.04.026. [103] P. Agrawal, S. Gupta, S. Thapliyal, S. Shukla, R.S. Haridas, R.S. Mishra,

tensile properties and thermal stability of AlMgSiScZr alloy printed by laser powder bed fusion, J Mater. Sci. Tech. 69 (2021) 200–211, https://doi.org/ 10.1016/j.jmst.2020.08.033. [125] S. Grifﬁths, J.R. Croteau, M.D. Rossell, R. Erni, A. De Luca, N.Q. Vo, D.C. Dunand,

Additively manufactured novel Al-Cu-Sc-Zr alloy: Microstructure and mechanical properties, Addit. Manuf. 37 (2021) 101623, https://doi.org/ 10.1016/j.addma.2020.101623. [104] T. Dorin, M. Ramajayam, A. Vahid, T. Langan, in: Fundamentals of Aluminium

C. Leinenbach, Coarsening- and creep resistance of precipitation- strengthened Al-Mg-Zr alloys processed by selective laser melting, Acta Mater. 188 (2020) 192–202, https://doi.org/10.1016/j.actamat.2020.02.008. [126] L. Zhou, H. Hyer, S. Park, H. Pan, Y. Bai, K.P. Rice, Y. Sohn, Microstructure and

Metallurgy, Elsevier, 2018, pp. 439–494. [105] J.H. Martin, B.D. Yahata, E.C. Clough, R.D. Mone, J.A. Mayer, E. Stonkevitch, R.C.

mechanical properties of Zr-modiﬁed aluminum alloy 5083 manufactured by laser powder bed fusion, Addit. Manuf. 28 (2019) 485–496, https://doi.org/ 10.1016/j.addma.2019.05.027. [127] J. Meyer, J.E. Barnes, Scalmalloy is too expensive and design optimisation

Schubert, J.A. Miller, J.M. Hundley, T.A. Schaedler, T.M. Pollock, Recent advances in additive manufacturing of high strength 7000 series aluminium, Adv. Mater. Process. (2018) 18–22. [106] F. Xiao, S. Wang, Y. Wang, D. Shu, G. Zhu, B. Sun, D. StJohn, Niobium

only makes sense in aerospace. True or false?, Metal Addit Manuf. 5 (2019) 127–135. [128] F. Palm, Al-Sc in AM – Beyond Scalmalloy – Towards higher performance in

nanoparticle-enabled grain reﬁnement of a crack-free high strength Al-Zn- Mg-Cu alloy manufactured by selective laser melting, J. Alloy. Compd. 900 (2022) 163427, https://doi.org/10.1016/j.jallcom.2021.163427.

additive manufacturing, TMS Webinar Series on Scandium: Properties, Alloys, and Current Activities, Session 4 (July 2021) 22.

## Page 17

P.A. Rometsch, Y. Zhu, X. Wu et al. Materials & Design 219 (2022) 110779

[129] Q. Jia, P. Rometsch, S. Cao, K. Zhang, X. Wu, Towards a high strength

[141] Q. Jia, P. Rometsch, S. Cao, K. Zhang, A. Huang, X. Wu, Characterisation of

aluminium alloy development methodology for selective laser melting, Mater. Des. 174 (2019) 107775, https://doi.org/10.1016/ j.matdes.2019.107775. [130] Q. Jia, F. Zhang, P. Rometsch, J. Li, J. Mata, M. Weyland, L. Bourgeois, M. Sui, X.

AlScZr and AlErZr alloys processed by rapid laser melting, Scr. Mater. 151 (2018) 42–46, https://doi.org/10.1016/j.scriptamat.2018.03.035. [142] X. Qi, N. Takata, A. Suzuki, M. Kobashi, M. Kato, Laser powder bed fusion of a

near-eutectic Al–Fe binary alloy: Processing and microstructure, Addit. Manuf. 35 (2020) 101308, https://doi.org/10.1016/j.addma.2020.101308. [143] Y. Wu, T. Zhang, C. Chen, S. Reza, E. Hosseini, X. Zhang, K. Zhou,

Wu, Precipitation kinetics, microstructure evolution and mechanical behavior of a developed Al-Mn-Sc alloy fabricated by selective laser melting, Acta Mater. 193 (2020) 239–251, https://doi.org/10.1016/j. actamat.2020.04.015. [131] D. Bayoumy, D. Schliephake, S. Dietrich, X.H. Wu, Y.M. Zhu, A.J. Huang,

Microstructure and mechanical property evolution of additive manufactured eutectic Al-2Fe alloy during solidiﬁcation and aging, J. Alloy. Compd. 897 (2022) 163243. [144] S. Sun, L. Zheng, Y. Liu, J. Liu, H. Zhang, Characterization of Al-Fe-V-Si heat-

Intensive processing optimization for achieving strong and ductile Al-Mn- Mg-Sc-Zr alloy produced by selective laser melting, Mater. Des. 198 (2021) 109317, https://doi.org/10.1016/j.matdes.2020.109317. [132] H. Tang, Y. Geng, S. Bian, J. Xu, Z. Zhang, An Ultra High Strength Over 700 MPa

resistant aluminum alloy components fabricated by selective laser melting, J. Mater. Res. 30 (2015) 1661–1669, https://doi.org/10.1557/jmr.2015.110. [145] S.B. Sun, L.J. Zheng, J.H. Liu, H. Zhang, Selective laser melting of an Al-Fe-V-Si

in Al Mn Mg Sc Zr Alloy Fabricated by Selective Laser Melting, Acta Metall. Sin-Engl. Jul (2021) 1-9. https://doi.org/10.1007/s40195-021-01286-2. [133] T. Kimura, T. Nakamoto, T. Ozaki, T. Miki, I. Murakami, Y. Hashizume, A.

alloy: microstructure evolution and thermal stability, J. Mater. Sci. Tech. 33 (2017) 389–396, https://doi.org/10.1016/j.jmst.2016.09.015. [146] P.K. Shurkin, N.V. Letyagin, A.I. Yakushkova, M.E. Samoshina, D.Y. Ozherelkov,

Tanaka, Microstructural development and aging behavior of Al-Cr-Zr heat- resistant alloy fabricated using laser powder bed fusion, J. Mater. Res. Tech. 15 (2021) 4193–4207, https://doi.org/10.1016/j.jmrt.2021.10.027. [134] F. Palm, M. Bärtl, D. Schimbäck, A. Maier, New tailored high strength & ductile

T.K. Akopyan, Remarkable thermal stability of the Al-Ca-Ni-Mn alloy manufactured by laser-powder bed fusion, Mater. Lett. 285 (2021) 129074, https://doi.org/10.1016/j.matlet.2020.129074. [147] M. Roscher, S. Balachandran, D. Mayweg, E. Jägle, Development of Al-Ti-based

Al-alloys for laser powderbed fusion (LPB-F), Proceedings of 11th CIRP Conference on Photonic Technologies [LANE 2020], 2020, 1-5. [135] D. Schimbäck, P. Mair, M. Bärtl, F. Palm, G. Leichtfried, S. Mayer, P.J.

alloys for laser powder bed fusion, Addit. Manuf. 47 (2021) 102315, https:// doi.org/10.1016/j.addma.2021.102315. [148] T.C. Lin, C. Cao, M. Sokoluk, L. Jiang, X. Wang, J.M. Schoenung, E.J. Lavernia, X.

Uggowitzer, S. Pogatscher, Alloy design strategy for microstructural-tailored scandium-modiﬁed aluminium alloys for additive manufacturing, Scr. Mater. 207 (2022) 114277, https://doi.org/10.1016/j.scriptamat.2021.114277. [136] A. Plotkowski, K. Sisco, S. Bahl, A. Shyam, Y. Yang, L. Allard, P. Nandwana, A.

Li, Aluminum with dispersed nanoparticles by laser additive manufacturing, Nat. Commun. 10 (2019) 4124, https://doi.org/10.1038/s41467-019-12047- 2. [149] https://www.elementum3d.com/aluminum (accessed on 7 March 2022). [150] https://www.nanoal.com/addalloy-5t-powder (accessed on 7 March 2022). [151] J. Burgos, Addalloy 5T: 3D Printing Aluminum with High Strength and

Marquez Rossy, R.R. Dehoff, Microstructure and properties of a high temperature Al–Ce–Mn alloy produced by additive manufacturing, Acta Mater. 196 (2020) 595–608. https://doi.org/10.1016/j.actamat.2020.07.014. [137] L. Zhou, T. Huynh, S. Park, H. Hyer, A. Mehta, S. Song, Y. Bai, B. McWilliams, K.

Ductility - Review of Published Research, NanoAl White Paper, 2020. [152] D. Ryabov, V. Mann, R. Vakhromov, V. Korolev, D. Daubarayte, M. Grol, A.

Cho, Y. Sohn, Laser powder bed fusion of Al–10 wt% Ce alloys: microstructure and tensile property, J. Mater. Sci. 55 (2020) 14611–14625, https://doi.org/ 10.1007/s10853-020-05037-z. [138] H. Hyer, A. Mehta, K. Graydon, N. Kljestan, M. Knezevic, D. Weiss, B.

Seferyan, K. Nyaza, Possibilities for replacing scandium in high strength Al- Mg alloys for 3D printing by transition metal alloying, TMS2021 virtual presentation within the symposium for ‘‘Additive Manufacturing: Solid-State Phase Transformations and Microstructural Evolution”, March 15-18, 2021. [153] https://www.apworks.de/scalmalloy (accessed on 7 March 2022). [154] https://www.carpenteradditive.com/resources (accessed on 7 March 2022). [155] B. Finnin, Developing a High Operating Temperature Al Alloy for AM: Amaero

McWilliams, K. Cho, Y. Sohn, High strength aluminum-cerium alloy processed by laser powder bed fusion, Addit. Manuf. 52 (2022) 102657, https://doi.org/10.1016/j.addma.2022.102657. [139] R.A. Michi, K. Sisco, S. Bahl, Y. Yang, J.D. Poplawsky, L.F. Allard, R.R. Dehoff, A.

H.O.T. Al, TMS Webinar Series on Scandium: Properties, Alloys, and Current Activities, Session 4, 22 July 2021. [156] https://a20x.com/new-aa-powder-designations-for-a20x/ [157] https://www.hrl.com/products-services/materials (accessed on 7 March 2022).

Plotkowski, A. Shyam, A creep-resistant additively manufactured Al-Ce-Ni- Mn alloy, Acta Mater. 227 (2022) 117699, https://doi.org/10.1016/j. actamat.2022.117699. [140] C.J. Hung, S.K. Nayak, Y. Sun, C. Fennessy, V.K. Vedula, S. Tulyani, S.W. Lee, S.P.

Alpay, R.J. Hebert, Novel Al-X alloys with improved hardness, Mater. Des. 192 (2020) 108699, https://doi.org/10.1016/j.matdes.2020.108699.