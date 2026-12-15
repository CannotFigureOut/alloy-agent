## Page 1

Materials & Design 269 (2026) 116687

Contents lists available at ScienceDirect

Materials & Design

journal homepage: www.elsevier.com/locate/matdes

A defect-induced property degradation map for high-pressure die-cast aluminum structure based on 3D porosity and mechanical property heterogeneity

Yunxiang Tan a, Dong Yang b,c, Zhe Wang a, Junhao Zhao a, Zixuan Zhang d, Pingwei Liao c, Daxiu Jiang c, Xinxing Wu c, Xuefeng Wang c, Juhuai Ma a, Junying Min b, Haidong Zhao e

, Qingyan Xu a,*

a School of Materials Science and Engineering, Tsinghua University, Beijing 100084, China b School of Mechanical Engineering, Tongji University, Shanghai 201804, China c iaomi Automobile Technology Co., Ltd., Beijing 100176, China d PBCSF, Tsinghua University, Beijing 100084, China e National Engineering Research Center of Near-Net-Shape for Metallic Materials, South China University of Technology, Guangzhou 510640, China

A R T I C L E I N F O

A B S T R A C T

Keywords: High-pressure die casting Local process attenuation 3800mm-long-flow casting Porosity heterogeneity Mechanical degradation

Large aluminum structures can be manufactured by HPDC with a large-tonnage clamping force. However, reliability cannot be ensured by geometric filling alone, because defects and properties vary along the flow path. In this study, a 3800 mm S-shaped thin-wall aluminum casting was used to reveal the link between process attenuation, porosity, and mechanical property degradation. Samples were taken at flow lengths of 1000, 2000, and 3000 mm. Computational fluid dynamics simulation, OM/SEM, micro-CT, pore classification, finite-element analysis, and tensile testing were combined. Progressive pressure loss and flow instability were predicted from the near-gate region to the flow end. A clear transition in pore population was identified. Sparse regular pores were replaced by gas-dominated irregular pores and mixed gas-shrinkage defects. Strength was only moderately reduced. Elongation was much more sensitive to pore volume fraction and volume-weighted sphericity. A defect- induced property degradation map was then constructed by using porosity fraction and volume-weighted sphericity as defect coordinates. Safe, transitional, and critical regimes were defined by property retention. The map was further validated using an integrated rear-floor casting. It provides a practical basis for property zoning and local quality assessment of long-flow HPDC aluminum structures. This framework supports local quality assessment in industrial castings.

## 1. Introduction

HPDC provides a distinctive combination of high filling velocity, rapid solidification, near-net-shape capability, and high dimensional reproducibility.

The increasing demand for lightweight and highly integrated body structures has accelerated the adoption of large structural aluminum castings in the automotive industry [1–3]. Compared with conventional multi-part assemblies involving casting, stamping, welding, and joining, integrated die casting offers clear advantages in structural simplifica­ tion, dimensional consistency, production efficiency, and weight reduction [4]. As a result, high-pressure die casting (HPDC) has become an important manufacturing route for next-generation large aluminum components [5]. Compared with gravity casting, low-pressure casting, sand casting, and conventional multi-part stamping–welding routes,

In 2019, Tesla proposed the concept of integrated die casting, or 'Giga Casting' [6]. However, as the characteristic dimensions of castings continue to increase, the filling process becomes considerably more complex [7,8]. In particular, ultra-long flow paths and thin-walled ge­ ometries intensify thermal loss, flow instability, and pressure attenua­ tion during cavity filling, thereby making large die castings much more susceptible to spatially heterogeneous microstructures and casting de­ fects [9].For example, the rear floor produced using integrated die casting technology typically has geometric dimensions of approximately

- Corresponding author.

E-mail address: scjxqy@tsinghua.edu.cn (Q. Xu).

https://doi.org/10.1016/j.matdes.2026.116687 Received 20 April 2026; Received in revised form 3 July 2026; Accepted 26 July 2026

## Page 2

Y. Tan et al. Materials & Design 269 (2026) 116687

1800 × 1500 × 700 mm, and the casting weight can exceed 50 kg [10]. For structural die castings, this heterogeneity is not a minor metal­ lurgical detail, but a critical issue directly related to service reliability [11]. It is well established that pores, inclusions, and local microstruc­ tural variations strongly affect the tensile and fatigue performance of Al- Si-based die-cast alloys [12]. Previous studies have shown that pore size, pore volume, and defect distribution are among the most important factors governing the scatter and degradation of tensile properties [13]. In parallel, eutectic morphology and intermetallic phases may further modify local deformation compatibility and fracture behavior [14,15]. These findings indicate that the mechanical response of die castings is controlled by the coupled influence of defects and microstructure, rather than by a single structural parameter.

conventional laboratory-scale or component-scale samples with flow lengths typically below 1300 mm and die-casting machines of only a few hundred tons [21–23], mainly because large-scale mold design and matching equipment for integrated structural castings are costly, time- consuming, and experimentally demanding. However, such short-flow samples cannot adequately reproduce the severe process attenuation encountered in ultra-long-flow castings. Consequently, although the defect sensitivity of mechanical properties has been widely recognized, the spatial evolution of porosity under ultra-long flow conditions has not yet been systematically quantified, and the respective roles of pore content and pore morphology in strength and ductility degradation, particularly in the severe elongation loss observed in far-end regions, remain insufficiently clarified.

Considerable efforts have therefore been devoted to suppressing porosity and improving casting integrity. On the process side, optimi­ zation of plunger motion, filling conditions, and local solidification behavior has been shown to reduce porosity and improve mechanical properties.Zhang et al. [16] utilized quantitative characterization to reveal that pore size and total volume are the dominant factors driving property scatter in AlSi7MgMn alloys. Complementing this, Liu et al. [17] expanded the microstructural analysis to investigate the synergistic effects of pore distribution, eutectic phase morphology, and Fe-rich in­ termetallics on the tensile properties of Al-Si-Mn-Mg alloys. On the technology side, vacuum-assisted die casting and simulation-guided process design have been widely adopted to improve filling stability, reduce gas entrapment, and identify defect-prone regions in complex castings. Zhang et al. [18] demonstrated that optimizing the high-speed plunger transition position during the HPDC process significantly re­ duces porosity and refines the microstructure, thereby enhancing me­ chanical performance. Jiang et al. [19] employed ProCAST simulation to predict filling behavior and defect locations in complex aluminum components, successfully validating optimal process parameters through experimental trials. Zhang et al. [20] developed a high-shear melt conditioning technology for pre-pouring applications, which suc­ cessfully reduced the scatter in elongation and in yield strength. Despite these advances, most existing studies have been conducted on conven­ tional die-cast samples with relatively short flow lengths, and the associated conclusions cannot be directly extended to ultra-large inte­ grated castings, where the process history varies much more dramati­ cally along the flow path.

Here, a 3800 mm S-shaped thin-wall HPDC aluminum casting was used as a model system to quantify defect-induced property degradation under ultra-long-flow conditions. By linking local process attenuation, three-dimensional porosity, and tensile response, porosity volume fraction and volume-weighted sphericity were identified as critical de­ scriptors for ductility loss. A defect-induced property degradation map was then established and validated using an integrated die-cast rear- floor component. This framework provides a basis for property zoning, local quality control, and defect-tolerant design of large HPDC aluminum structures.

## 2. Materials and experimental methods

### 2.1. Casting design and engineering validation

This study designed a testing methodology for samples and die-cast parts with an ultra-long flow length (max flow length = 3800 mm), as shown in Fig. 2. Predefined sampling points are evenly spaced at 1000 mm, 2000 mm, and 3000 mm along the straight sections from the starting point. A critical design parameter in this study is the uniform wall thickness of 3 mm. This dimension was rigorously selected to represent the typical minimum wall thickness found in large integrated automotive structural components. An actual integrated die-cast aluminum rear floor was also used for engineering validation. The casting was produced using a HAITIAN large-scale high-pressure die- casting machine with a maximum clamping force of 9100 tons. The pouring temperature was controlled at 680–700 ◦C. The mold temper­ ature was maintained at about 200 ◦C, and the casting pressure was set to 35 MPa.

As summarized in Fig. 1, a clear gap remains between the flow length and clamping force conditions commonly reported in aluminum alloy die-casting research and those required for automotive integrated die- casting applications. Most existing HPDC studies still rely on

### 2.2. Alloy composition and casting processes

Traditional high-strength, non-heat-treated aluminum alloys typi­ cally rely on elevated levels of Cu and Mg to enhance mechanical properties [31,32]. However, in the context of large-scale die casting, excessive Cu and Mg contents often result in compromised ductility, increased hot tearing susceptibility, and reduced corrosion resistance [33,34]. Zn promotes the spheroidization of the eutectic Si phase, further enhancing alloy toughness [35]. To address these challenges, the specific alloy composition employed in this study was selected based on our prior investigation [36]. In that comparative study, we evaluated three alloy variants and identified that the optimized Al-Si-Cu-Mg-Zn-RE system exhibited the superior comprehensive performance required for 3800 mm-long flow length applications. The actual alloy composition used in this study is shown in Table 1.

The global processing parameters were intentionally fixed so that the spatially accumulated local process attenuation along the 3800 mm-long flow path could be isolated from global parameter variation. A casting pressure of 70 MPa, a filling time of 80 ms, and a die temperature of 160 ℃ were applied. These parameters were kept constant to maintain similar solidification and thermal conditions. The specimens were taken from three positions along the S-shaped flow channel: the Near gate (flow length = 1000 mm), Mid (flow length = 2000 mm), and End (flow

Fig. 1. Flow length vs. clamping force in aluminum alloy die-casting research and automotive integrated die-casting applications[11,21,24–30].

## Page 3

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 2. Configuration of the S-shaped, 3800 mm-long flow-length casting design: (a) top view of the cast component; (b) side view; (c) as-cast specimen showing sampling locations;(d) casting specimen; (e)Dimensions of the extracted test specimens (Unit in mm).

Table 1 Actual chemical composition of alloys.

Si Mn Cu Mg Fe Ti Ce Zr Sr Ni V Al

8.43 1.17 0.72 0.38 0.26 0.19 0.11 0.10 0.07 0.05 0.04 Bal.

length = 3000 mm). Each section had a constant wall thickness of 3 mm. This setup was used to compare the microstructure, porosity, and

mechanical properties at different flow lengths. The actual chemical composition of the alloy was determined using inductively coupled

Fig. 3. Physics-aware GMM pipeline for pore-type classification with BIC model selection, confidence tagging, and t-SNE embedding for non-linear visualization.

## Page 4

Y. Tan et al. Materials & Design 269 (2026) 116687

plasma atomic emission spectrometry (ICP-AES, also commonly referred to as ICP-OES).

ductility. This conventional metric treats all pores with the same sta­ tistical weight and therefore fails to account for the disproportionate influence of large pores on local stress concentration and early void coalescence. To address this limitation, a morphology descriptor termed volume-weighted sphericity, (Sw), is proposed to characterize the effective pore morphology of the sample [39]. Assuming a total of n pores are detected in a given specimen, and the volume of the i-th pore is denoted as Vi, the volume-weighted sphericity (Sw) of the sample is defined by:

### 2.3. Microstructure characterization

Specimens for metallographic analysis (10 × 10 × 10 mm) were prepared using standard grinding and polishing procedures, followed by etching with Keller’s reagent. The microstructure was characterized using an optical microscope (OM, Zeiss Axio Scope.A1) and a field emission scanning electron microscope (FE-SEM, Zeiss GEMINI 500) operating at an accelerating voltage of 15 kV.

∑n

i=1Si × Vi ∑n

Sw =

i=1Vi

For 3D porosity reconstruction, smaller samples (5 × 5 × 3 mm) were scanned using a high-resolution μ-CT system (XPloreVista 3000 4D). The scanning was performed at a source voltage of 160 kV and a power of 15 W, capturing 1200 projection images. Subsequent image segmentation and quantitative porosity analysis were conducted using Avizo 2022.2 software [29,37]. The voxel resolution of the μ-CT reconstruction was 2 μm. To ensure reliable pore segmentation and reduce uncertainty caused by voxel-level noise, only pores with an equivalent diameter not smaller than 10 μm were included in the quantitative analysis.

### 2.5. Numerical simulation of filling and solidification

Direct real-time measurement of transient temperature, pressure, and velocity fields inside the thin-wall HPDC cavity is difficult under high-speed and high-pressure filling conditions. Therefore, numerical simulation was used as a complementary method to evaluate local process attenuation along the 3800 mm-long flow path. In this study, finite element numerical simulation software was used to simulate the filling and solidification processes of the S-shaped casting. First-order tetrahedral elements were employed in the simulation, with the main parameters listed in Table 2.

### 2.4. Statistical and machine learning analysis

A physics-aware GMM pipeline for pore-type classification with BIC model selection is illustrated in Fig. 3. In this workflow, raw pore-level descriptors are assembled into a feature matrix Xscale, heavy-tailed var­ iables are log-transformed, and z-score standardization yields to remove scale effects and stabilize optimization.

### 2.6. Pore-level finite-element analysis

Representative gas, mixed, and shrinkage pores were used as model defects. The gas pore was simplified as a circular pore. The mixed and shrinkage pores were reconstructed from representative pore images. Their contours were extracted by image segmentation and were then converted into polygonal boundaries. The computational domain was discretized using Delaunay triangulation. Three-node triangular ele­ ments were used. Boundary nodes were also added along the outer edges of the domain to maintain a stable external boundary. The left boundary was constrained in the loading direction. A tensile load was applied to the right boundary. The same material parameters and boundary con­ ditions were used for all pore morphologies. The global linear equilib­ rium equation was assembled from the element stiffness matrices. The displacement field was solved using a sparse linear solver. After the displacement field was obtained, the local stress components were calculated for each element. The von Mises equivalent stress and stress triaxiality were then evaluated and averaged to the nodes for visuali­ zation. The stress triaxiality was calculated as the ratio of hydrostatic stress to von Mises equivalent stress.

A Gaussian Mixture Model with full covariance is then fitted to Xscale via the Expectation–Maximization algorithm (k-means initialization, fixed random seed), while the number of components is selected by minimizing the Bayesian Information Criterion over K = 2 ~ 5. The fitted model returns per-sample posterior responsibilities γik = p(z = k| xi) , mixing weights πk, means μk , and covariances ∑

k; hard labels are assigned by arg max γik, and a confidence flag is defined by a threshold θ on γmax, as shown in Equation (1). Domain semantics are imposed by median-based ranking of cluster feature distributions. Specifically, the cluster with the highest mean sphericity was assigned as gas porosity, reflecting its near-spherical morphology and isolated distribution. Conversely, the cluster with the lowest mean sphericity was designated as shrinkage porosity, consistent with the irregular, interconnected morphology typically observed in feeding-deficient regions. The inter­ mediate cluster was accordingly defined as mixed porosity, representing pores with transitional features between the two extremes.

(

xn|μk, ∑

)

γik = p(z = k|xi) = πkN

### 2.7. Mechanical testing

(

k

) (1)

∑K

xi|μj, ∑

j=1πjN

j

The tensile tests were conducted by an independent third-party testing institution. A universal material testing machine (CMT5605) with a maximum rated load of 100 kN and an accuracy class of 0.5 was used. During the experiments, the crosshead displacement rate was set

where γik denotes the posterior probability, which represents the con­ ditional probability that the sample belongs to the k-th pore category given the observed feature vector xi.

For non-linear visualization, t-SNE is applied to Xscale, constructing high-dimensional affinities pij with a Gaussian kernel calibrated to an adaptive perplexity (≈20 ~ 50), and learning a two-dimensional embedding yi by minimizing the Kullback–Leibler divergence between qij and low-dimensional Student-t affinities qij using gradient descent with early exaggeration and a suitable learning rate; a fixed random state ensures reproducibility. Points are rendered with a three-color scheme by class [38].

Table 2 Main parameters used in the casting process simulation.

Symbol Value Units

| with | early | exaggeration | and | a | suitable | learning | rate; | a | fixed | random | Total | number | of | elements | 4,397,361 | −- |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| state | ensures | reproducibility. |  | Points |  | are rendered | with |  | a three-color |  | Mesh | size |  |  | 1 | mm |

Latent heat of fusion 390 kJ/kg Thermal conductivity 135–170 W/(m⋅K) Specific heat capacity 920–960 J/(kg⋅K) Casting pressure 70 MPa Filling time 80 ms Pouring temperature 700 ℃ Initial mold temperature 160 ℃

Because ductile failure in pore-containing aluminum alloys is usually governed by the largest and most irregular pores rather than by the number-average pore population, a volume-weighted morphology descriptor is physically more suitable for linking pore morphology with elongation degradation. Relying solely on the arithmetic mean of sphericity is insufficient for correlating pore morphology with material

## Page 5

Y. Tan et al. Materials & Design 269 (2026) 116687

to 0.45 mm/min before the yield point was reached, and increased to 12 mm/min after yielding. The test rate was selected according to GB/T 228.1–2021. Eight repeated tests were conducted at each sampling location. The geometry and dimensions of the extracted tensile speci­ mens are illustrated in Fig. 2e, where all dimensions are given in millimeters.

observed. The Near gate region contains a relatively high fraction of externally solidified crystals (ESCs), which are elongated along the flow direction. By comparison, the Mid and End regions show fewer ESCs and a more homogeneous matrix distribution. The eutectic Si morphology also changes slightly along the flow path, with more localized segrega­ tion in the Mid region and a relatively more uniform coral-like distri­ bution in the End region. Overall, these observations indicate that the microstructure evolves with flow distance, but the differences remain moderate at the metallographic scale. The defect band also changes with increasing flow length. In the Near-gate sample, clear defect bands are formed near the subsurface regions on both sides of the wall thickness. This distribution is related to strong near-wall shear and rapid surface solidification during the early filling stage. In the Mid sample, the defect bands become less sharp and show a slight inward shift. In the End sample, the defect bands become broader and less well-defined, and they tend to extend further toward the inner region of the wall.

## 3. Results

### 3.1. Quantification of local process attenuation along the 3800 mm-long

flow path

To define the thermodynamic and kinetic boundary conditions for porosity formation along the 3800 mm-long flow path, numerical sim­ ulations were conducted. The spatiotemporal evolution of temperature, velocity, and pressure fields is shown in Fig. 4. These fields were regarded as the main physical driving factors for subsequent defect formation.

The SEM observations in Fig. 6 further confirm that the most pro­ nounced spatial change is not the matrix morphology itself, but the defect state associated with porosity. The Near gate region exhibits a relatively dense and compact microstructure, with no obvious pores observed in the selected field. In the Mid region, isolated shrinkage- related defects begin to appear, mainly in interdendritic or eutectic re­ gions. In contrast, the End region contains a much higher porosity level, where small spherical gas pores coexist with irregular shrinkage cav­ ities. This transition from sparse and relatively regular defects near the gate to more abundant and geometrically complex pores at the flow end provides direct microstructural evidence that porosity evolution, rather than background phase constitution alone, is the dominant spatially varying feature along the 3800 mm-long flow path.

Fig. 4(a1–a6) shows the transient temperature field during mold filling. In the initial filling stage (a1–a2), the runner and the first bend were rapidly filled by the high-temperature melt. The temperature of the flow front was quickly reduced to approximately 640 ◦C because of the chilling effect of the cold mold. As a result, a clear longitudinal tem­ perature gradient was established. As filling proceeded to the middle section (a3–a4), the melt passed through the continuous S-shaped bends. The flow-front temperature was further reduced because the flow length increased and contact heat transfer became stronger. Meanwhile, higher temperatures were maintained at the outer bend. This was caused by the higher local flow velocity induced by centrifugal effects. In contrast, localized low-temperature zones were observed at the inner corners. This was attributed to enhanced heat dissipation under stagnant-flow conditions. In the final stage (a5–a6), a global temperature distribu­ tion was formed. A higher temperature was retained near the gate, whereas a lower temperature was observed at the far end. The lowest temperatures were found in the end and overflow regions.

Additional SEM-EDS analysis of the End sample in Fig. 7 identifies the presence of Cu- and Mg-containing intermetallic phases in inter­ dendritic regions[40], including the Q-AlSiCuMg phase[41]. However, within the scope of the present study, these secondary phases mainly serve as part of the background solidification microstructure, whereas the subsequent property analysis is more strongly focused on the spatial evolution of porosity and its geometrical characteristics.

Fig. 4(b1–b6) shows the complex flow behavior under high-speed filling conditions. The initial filling stage (b1–b2) was characterized by typical high-speed jetting. The melt impacted the mold wall at a velocity of approximately 40 m/s, and splashing was generated. Recir­ culation vortices were induced by boundary-layer separation at the sharp inner corners of the S-shaped channel. Therefore, the risk of air entrapment was increased. In the intermediate stage (b3–b4), the flow field was dominated by strong turbulent mixing. The velocity distribu­ tion across the section became highly non-uniform because of the geo­ metric constraint of the S-shaped channel. Strong flow oscillations were observed in the middle region. In the final stage (b5–b6), the cavity was completely filled. The velocity field rapidly changed from a dynamic high-speed state to a nearly static state. Kinetic energy was converted into pressure energy. The flow velocity at the far end was significantly reduced because of the back-pressure effect.

### 3.3. 3D reconstruction and quantitative evolution of porosity

#### 3.3.1. 3D morphology and spatial distribution under local process

attenuation

Fig. 8 systematically presents the 3D morphology, spatial distribu­ tion, and statistical characteristics of porosity defects under 3800 mm- long flow path conditions. A comprehensive analysis reveals a clear degradation in casting integrity from the near-gate to the end region, characterized by significant spatial inhomogeneity in pore count, vol­ ume, and morphological complexity.

- Near-Gate Region

As illustrated in Fig. 8a, the Near-gate region exhibits the highest structural integrity. A scarcity of pores with a dispersed, isolated dis­ tribution is observed, and pore volumes are restricted to a low range of 22,680 to 144,072 μm3. Statistical analysis of equivalent diameter in Fig. 9b and sphericity in Fig. 9a confirms that this region is dominated by small, high-sphericity defects. Typical gas pores a1 and a3 exhibit high sphericities exceeding 0.9 and small diameters of approximately

## 60 μm. Although minor shrinkage porosity is detectable, such as pore a4

with a sphericity of 0.49, no significant clustering or interconnectivity is found.

The pressure curves in Fig. 4c show that the highest filling pressure and flow resistance were maintained in the Near-gate region. In contrast, a clear delay and a lower pressure amplitude were observed in the End region. This result indicates that pressure loss occurred along the long flow path and bent channel. The velocity curves in Fig. 4d further sup­ port the velocity-field analysis. A stable velocity of approximately 38 m/ s was maintained in the Near-gate region. However, strong velocity fluctuations and intermittent velocity drops were observed in the Mid region.

- Mid-Flow Region

A distinct transition in defect characteristics occurs in the Mid re­ gion, as shown in Fig. 8b. The pore count increases markedly, accom­ panied by a non-uniform spatial distribution. As evidenced by the XY- plane projection in Fig. 9d, defects in this region tend to form local­ ized clusters. Morphologically, a shift from regular to irregular shapes is evident; while gas pores b2 and b3 persist, large-volume mixed pores and shrinkage defects begin to emerge. Consequently, the equivalent

### 3.2. Microstructural characterization

Fig. 5 shows the optical microstructures of the Near gate, Mid, and End samples. All regions exhibit a typical as-cast microstructure con­ sisting of an α-Al matrix and Sr-modified eutectic Si. Along the flow path, some spatial variations in the background microstructure are

## Page 6

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 4. Numerical simulation of the mold filling process in the S-shaped die-cast specimen: (a1–a6) Temperature field contours at filling fractions of 34%, 48%, 70%, 82%, 94%, and 100%; (b1–b6) Velocity vector distributions at filling fractions of 24%, 36%, 52%, 70%, 84%, and 100%; (c) Temporal pressure variations; and (d) Velocity profiles monitored at Near gate, Mid, and End samples.

## Page 7

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 5. Optical microstructures and defect-band distributions of the three sampling regions: (a1, a2) Near-gate sample; (b1, b2) Mid sample; and (c1, c2) End sample.

diameter distribution in Fig. 9b expands to include larger pores, and the overall sphericity in Fig. 9a decreases compared to the Near-gate region. The correlation map in Fig. 9c highlights a high density of defects in the medium-sphericity and medium-to-large diameter range, reflecting the complex interplay of entrapped gas and solidification shrinkage.

volume-weighted sphericity (Sw) in Fig. 10a, this region possesses the highest morphological regularity with an Sw value of approximately

### 0.78. Component analysis in Fig. 10e reveals that mixed porosity is the

dominant type, accounting for 62% of the population, followed by gas porosity at 23% and shrinkage porosity at 15%. This distribution sug­ gests that defects in this high-pressure region are primarily small, iso­ lated entities.

- End Region

The End region shown in Fig. 8c presents the most severe defect accumulation, with a dense distribution filling the reconstructed vol­ ume. Unlike the localized clustering observed in the Mid region, the projection in Fig. 9d reveals a denser and relatively more uniform dis­ tribution across the entire cross-section. The defect population is char­ acterized by high complexity, where most pores exhibit irregular shapes or interconnectivity. This results in the widest sphericity distribution (Fig. 9a), spanning from near-spherical gas pores c3 and c4 to highly tortuous shrinkage networks like pore c2. Regarding size distribution, although numerous small pores dominate numerically, the presence of massive mixed pores such as c1 significantly skews the volume distri­ bution. This accumulation is attributed to the final solidification posi­ tion where pressure transmission is weakest, leading to the simultaneous entrapment of gas and uncompensated solidification shrinkage.

- Mid-Flow Region

A clear transition is observed in the Mid-flow region. The total porosity fraction is markedly increased. This accumulation is accom­ panied by significant morphological degradation. The volume-weighted sphericity is reduced to approximately 0.45, as shown in Fig. 10a. At the same time, the dominant defect type is strongly changed. As shown in Fig. 10e, gas porosity becomes the dominant constituent and accounts for 88% of the total pore population. In contrast, the fractions of mixed porosity and shrinkage porosity are reduced to 11% and 1%, respec­ tively. These results indicate that the Mid region is the main zone for gas entrapment. Numerous irregular gas-related pores are formed, and the overall sphericity is reduced.

- End-Flow Region

The End-flow region shows the most complex defect state among the three sampling positions. As shown in Fig. 10e, the total porosity frac­ tion reaches the highest level at the flow-path terminus. This indicates the most severe loss of casting integrity. However, the volume-weighted sphericity in Fig. 10a partially recovers to 0.69. This value is higher than that of the Mid region but still lower than that of the Near-gate region.

#### 3.3.2. Transition of dominant defect mode

To further quantify the spatial evolution of porosity under 3800 mm- long-flow conditions, the variations in total porosity fraction, volume- weighted sphericity, and pore-type distribution from the Near-gate re­ gion to the End region are summarized in Fig. 10. Two features are particularly notable. First, the total porosity fraction is progressively increased along the flow path. This indicates a continuous deterioration in casting integrity. Second, the defect morphology is also substantially changed.

This partial recovery should not be interpreted as an improvement in casting quality. Instead, it is caused by a change in the pore population. The End sample is not dominated by uniformly irregular pores. It con­ tains both numerous relatively spherical gas pores and a considerable fraction of geometrically complex shrinkage-related pores. According to the pore-type distribution in Fig. 10e, gas porosity still remains domi­ nant, accounting for 79% of the total pore volume. Meanwhile,

- Near-Gate Region

The Near-gate sample exhibits the highest structural integrity, characterized by the lowest total porosity fraction. As indicated by the

## Page 8

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 6. SEM microstructures of the three sampling regions along the flow path: (a1, a2) Near-gate sample; (b1, b2) Mid sample; and (c1, c2) End sample.

shrinkage porosity increases markedly to 21%.

revealing a significant spatial gradient effect.

The additional visualization results further clarify the morphological complexity of this region. The hexbin density map in Fig. 10b shows that most pores are concentrated in the small-diameter and high-sphericity range, whereas larger pores tend to exhibit lower sphericity, indi­ cating that the most critical defects are not only larger in size but also more geometrically irregular. This interpretation is consistent with the unsupervised clustering result in Fig. 10d, where gas pores, mixed pores, and shrinkage pores are visually separated into distinct regions in the reduced feature space. In particular, shrinkage pores are associated with lower sphericity and larger characteristic size, whereas gas pores mainly occupy the high-sphericity region. In addition, the equivalent-diameter distribution of the End sample can be reasonably described by a three- parameter lognormal function (Fig. 10c), further indicating a highly skewed pore population consisting of numerous small pores together with a limited number of large critical defects[42]. Detailed statistical fitting and hypothesis-testing results are provided in the Supplemen­ tary Information.

Specifically, EL shows the most pronounced decay, dropping from 10.2% in the Near gate region to 6.7% in the Mid region, and further to 2.8% in the End region. The declines in the Near gate–Mid and Mid–End intervals are 34.14% and 57.97%, respectively, for a total decay of 72.54%. In contrast, UTS and YS exhibit more moderate decreases: UTS decreases from 265 MPa in the Near gate to 236 MPa in the End region, with a total decrease of 10.83%; YS decreases from 123 MPa to 113 MPa, with a total decrease of 8.38%. The decay rate bar charts (Fig. 11d-f) show that the YS degradation is more significant in the Near gate-Mid interval, while the UTS and the EL degradation are more severe in the Mid–End interval.

### 3.5. Empirical linkage between pore descriptors and tensile-property

heterogeneity

The proposed models were used to establish a quantitative rela­ tionship between porosity characteristics and macroscopic mechanical properties in the present casting. In these models, the mechanical response was treated as the coupled outcome of the intrinsic properties of the dense matrix and porosity-induced damage. Therefore, the models are applicable to the present as-cast HPDC aluminum alloy under quasi- static tensile loading, where porosity is the dominant defect factor controlling local mechanical degradation[43].

### 3.4. Mechanical properties

Fig. 11 illustrates the mechanical property evolution trends for the Near gate, Mid, and End regions, including the distribution features of YS(Fig. 11a), UTS(Fig. 11b), and EL (Fig. 11c). The bar graphs in the lower figures (Fig. 11d–f) quantify the decay rates of each property in­ dicator as a function of flow length. The violin plots intuitively show that the Near gate region exhibits higher overall distributions for YS, UTS, and EL, with more concentrated data points. As the flow length in­ creases, the Mid and End regions show an overall downward shift and a broadening of the distribution intervals for mechanical properties,

For YS and UTS, the degradation mechanism is primarily governed by the combined effects of reduction in effective load-bearing area and local stress concentration[44]. Following the classical Balshin empirical relationship and introducing a morphology-dependent correction[45], the strength degradation can be expressed as Equation (3).

## Page 9

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 7. SEM-EDS analysis of the End sample. (a) SEM image showing the selected region for EDS analysis; (b) EDS spectrum obtained from the marked position; (c) semi-quantitative elemental composition of the selected phase; and (d) EDS elemental maps showing the spatial distributions of Al, Si, Mg, Mn, Cu, and Fe.

(

)

−β • Vvol

Rice–Tracey void coalescence theory, plastic failure is driven by rapid growth and coalescence of microvoids under high stress triaxiality[48]. The curvature radius at the tips of shrinkage pores plays a decisive role in this process. Accordingly, the ductility model was modified as Equation (4):

σ = σmatrix • exp

(3)

Sw

where σmatrix denotes the intrinsic matrix strength before porosity- induced damage is considered. This value is determined by grain size (Hall–Petch effect), solid-solution strengthening, and precipitation strengthening. In the present study, σYS ≈122.31 MPa and σUTS ≈265.44 MPa. Vvol is the porosity volume fraction, defined as the ratio of pore volume to total material volume, as shown in Fig. 12a. It directly quantifies the loss of effective load-bearing cross-section. Sw is the volume-weighted sphericity, which appears in the denominator of the model. This formulation implies that more irregular pores produce a stronger reduction in strength. β is the strength damage sensitivity fac­ tor, describing the sensitivity of mechanical strength to porosity[46].

(

)

−C • Vvol

εf = εmatrix • exp

(4)

Sw

where εf(%) is the fracture elongation, representing the maximum macroscopic plastic deformation sustained prior to failure. εmatrix is the intrinsic matrix ductility, with εEL ≈10.2% in this study. C is the void coalescence factor, which characterizes the sensitivity of ductility to pore coalescence.

A key finding is that the value of C reaches 333.98, accompanied by a robust coefficient of determination R2 of 0.910, as shown in Fig. 12b. This value is more than one order of magnitude higher than the strength damage factors β. This result reveals the extremely high sensitivity of ductility to porosity[49]. Unlike the strength model, which contains a linear inverse dependence on sphericity (1/Sw), the ductility model in­ troduces a squared inverse term (1/Sw

The quantitative fitting results showed that the yield damage sensi­ tivity factors of βYS is 42.08 and βUTS is 55.94. The high coefficients of determination R2 of 0.923 and 0.999, respectively, captures the observed trend within the present dataset. In contrast, the higher value for ultimate tensile strength suggests that UTS is governed by crack initiation and is therefore more sensitive to stress concentration effects [47].

2). This modification reflects the nonlinear relationship between the stress concentration factor and the curvature radius of pores [50].

For elongation, simple cross-sectional area reduction is insufficient to explain the severe degradation observed experimentally. Based on the

## Page 10

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 8. Three-dimensional morphology, spatial distribution, and statistical characteristics of porosity along the flow path. (a–c) Three-dimensional reconstructions of porosity in the Near-gate, Mid, and End samples, respectively. (a1–a4), (b1–b4), and (c1–c4) Representative pore morphologies extracted from the Near-gate, Mid, and End samples.

This formulation successfully captures the geometric effect of irreg­ ular shrinkage porosity. As the volume-weighted sphericity Sw de­ creases, corresponding to a transition from near-spherical pores to sharp, interdendritic shrinkage pores, the curvature radius at pore tips decreases sharply. As a result, local stress triaxiality increases expo­ nentially [51]. This high-stress state accelerates localized plastic exhaustion and void coalescence, leading to premature necking insta­ bility and brittle fracture well before the intrinsic ductility limit of the matrix is reached.

## 4. Discussion

### 4.1. Mechanism of porosity formation in aluminum alloy under high

pressure die casting

Porosity formation in 3800 mm-long-flow HPDC castings is governed primarily by mechanical gas entrapment during filling, while pressure- dependent hydrogen precipitation further promotes the stabilization and growth of entrapped bubbles. In such systems, the high-speed melt front interacts with the cavity gas and complex internal geometry, leading to flow separation, local recirculation, and vortex formation. These flow structures can trap gas within the melt and significantly prolong its residence time in unfavorable local regions. As a result,

## Page 11

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 9. Distributions of pore sphericity(a) and equivalent diameter(b) for the three sampling locations. (c)Distributions of pore sphericity versus equivalent diameter and (d) spatial distributions of pores projected onto the XY plane for the Mid and End samples.

entrapped gas is prevented from escaping before solidification and be­ comes the dominant source of pore formation in the Mid and End regions.

result, melt fluidity can be reduced, and interdendritic feeding channels can be partially blocked. This effect becomes more significant under weakened pressure-transmission conditions. Therefore, ESCs may further aggravate shrinkage-related porosity in the Mid and End regions. In this study, ESCs are regarded as an auxiliary factor. They act together with pressure attenuation, flow instability, and insufficient feeding during the final stage of solidification. Such a combination is especially detrimental to defect control. Mechanical gas entrapment is promoted by the unstable flow front and jet-induced vortices. Gas solubility is reduced by the pressure drop. Hydrogen precipitation from the melt is therefore facilitated. Moreover, the effective residence time of entrap­ ped bubbles is increased in the low-velocity regions near the flow end. These bubbles can then be stabilized. They can also interact with shrinkage-related voids during the final stage of solidification.

In addition to this kinetic entrapment mechanism, dissolved hydrogen in the melt may also contribute to porosity evolution when the local pressure decreases along the flow path. For clarity, only the physical interpretation directly relevant to the present discussion is retained in the main text. Detailed analyses are provided in the Sup­ plementary Information. From a thermodynamic perspective, the equi­ librium solubility of dissolved gas in the melt decreases with local pressure according to Henry’s law[52].

Therefore, progressive pressure attenuation from the Near-gate re­ gion to the flow end reduces the hydrogen solubility and increases the tendency for dissolved gas to precipitate. Once the local pressure be­ comes sufficiently low, previously dissolved hydrogen can evolve into bubble nuclei and contribute to pore growth [53]. Second, the local residence time must be long enough to allow the entrapped or precipi­ tated bubbles to grow rather than collapse.

### 4.2. Fracture mechanics analysis of porosity-induced mechanical

degradation

Based on this interpretation, the Near-gate region shows the lowest porosity susceptibility because the local pressure remains high and the melt velocity is sufficiently large that gas has little time to accumulate or stabilize. By contrast, in the Mid region, the increasing flow instability and gas entrainment make vortex-trapped pores much more likely to form. In the End region, pressure transmission becomes weakest and the final-stage filling and solidification are most unfavorable. Under these conditions, entrapped gas is more readily retained, while the reduced local pressure simultaneously promotes hydrogen precipitation from the melt. Consequently, pore formation at the flow end reflects the com­ bined effect of gas entrapment and dissolved-gas evolution, rather than either mechanism alone.

In Section 3.5, a mechanical property prediction model based on porosity volume fraction (Vvol) and volume-weighted sphericity (Sw) was established. It was indicated by the results that the degradation of YS and UTS follows an exp( −Vvol/Sw) law. In contrast, fracture elongation (εf) exhibits a more severe decay characteristic of exp

2) . To clarify the physical meaning of these relations, the present section in­ terprets the effect of pore morphology from the perspectives of damage mechanics and local fracture behavior [55]. For clarity, only the prin­ cipal relations directly relevant to the present discussion are retained in the main text, whereas the detailed derivations are provided in the Supplementary Information.

(

−Vvol/Sw

The role of solidification shrinkage must also be considered, espe­ cially in the End region [54]. During the final stage of solidification, interdendritic feeding is increasingly restricted as the permeability of the mushy zone decreases. This feeding limitation causes an additional local pressure drop. Shrinkage cavities are then formed. These cavities can interact with entrapped-gas pores and hydrogen-related pores. Such coupling promotes pore coalescence. The possible contribution of externally solidified crystals (ESCs) should also be considered. ESCs formed in the shot sleeve can be transported into the cavity during filling. The local solid fraction of the melt may then be increased. As a

#### 4.2.1. Strength damage mechanism based on effective load-bearing area

and stress concentration

For strength indicators under quasi-static tensile conditions, degra­ dation originates essentially from the reduction of the effective load- bearing cross-section (Aeff) and micro-yielding induced by local stress concentration. According to the Lemaitre equivalence principle, the macroscopic stress state of damaged materials is described by the effective stress ̃σ of the undamaged matrix[56]:

## Page 12

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 10. Comprehensive quantitative analysis of porosity characteristics. (a) Variation of volume-weighted sphericity (Sw) across the Near-gate, Mid, and End samples. (b) Hexbin density map correlating pore equivalent diameter with sphericity in the End sample. (c) Probability density function of pore equivalent diameter in the End sample, fitted by a three-parameter lognormal distribution. (d) Unsupervised clustering of pores in the End sample utilizing a GMM combined with t-SNE visualization. (e) Evolution of the total porosity fraction and the proportional distribution of gas, mixed, and shrinkage porosity with increasing flow length.

## Page 13

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 11. Mechanical properties and degradation behavior across different casting regions. (a–c) Tensile properties of the Near-gate, Mid, and End samples, respectively. (d–f) Degradation ratios of YS, UTS, and EL across the casting regions, respectively.

Fig. 12. Quantitative constitutive models correlating porosity volume fraction and volume-weighted sphericity with (a) tensile strengths and (b) elongation.

̃σ = σ

## 1 −D

(8)

concentration around pores, which leads to the following morphology- corrected strength expression[58]:

Here, D is the damage variable. Porosity is the primary initial dam­ age source in the 3800 mm-long flow length die-cast aluminum alloy in this study. It is assumed that within a representative volume element (RVE), geometric discontinuity caused by porosity reduces the physical cross-section[57]. Additionally, local stress is amplified by stress

(

)

−β • Vvol

σ = σmatrix(1 −D) ≈σmatrix • exp( −D) = σmatrix • exp

(9)

Sw

This relation suggests that strength degradation is governed by the combined effect of effective section loss and approximately linear

## Page 14

Y. Tan et al. Materials & Design 269 (2026) 116687

amplification of local stress concentration with decreasing pore regu­ larity. Therefore, the influence of pore morphology is linear (1/Sw). Although high-stress zones exist at shrinkage pore tips, their influence is partially suppressed by the work hardening of the matrix before full- section plastic instability is reached.

It is indicated by this equation that in the flow end region, a low Sw of shrinkage pores leads to an exponential jump in local stress triaxiality. Consequently, the void coalescence criterion is satisfied by the material at very small macroscopic strains. This leads to an “avalanche-like” decay in elongation, which is more severe than strength degradation.

To further visualize the morphology-induced amplification of local mechanical fields, finite element simulations were performed on representative gas, mixed, and shrinkage pores. The gas pore was idealized as a circular defect with high sphericity, whereas the mixed and shrinkage pores were reconstructed directly from experimentally obtained three-dimensional pore geometries, thereby preserving their characteristic irregularity.

#### 4.2.2. Plastic fracture mechanism based on stress triaxiality and void

coalescence

Differing from strength, a high sensitivity to pore morphology is exhibited by fracture elongation (εf). This is because ductile fracture of aluminum alloys is controlled by micro-void nucleation, growth, and coalescence[59]. This process is exponentially sensitive to local stress triaxiality (η)[60].

As shown in Fig. 13(a, c, e), the von Mises stress contours exhibit a clear morphology dependence under a uniaxial tensile load of 100 MPa. The circular gas pore (Fig. 13a) generates the classical symmetric butterfly-shaped stress field, with stress concentration localized at the poles normal to the loading direction and a smooth decay into the sur­ rounding matrix. This distribution indicates that the local plastic deformation remains relatively uniform and spatially predictable.

According to the Rice-Tracey void growth theory[61], under the action of far-field plastic strain εp, the radius growth rate ˙R/R of a single spherical void is described as:

(3

2 η )

˙R R = α • exp

- ˙εp

(10)

For the mixed pore (Fig. 13c), the geometric irregularity disrupts this symmetry and produces a more heterogeneous stress field. Multiple local stress maxima develop around protrusions, necked regions, and re- entrant features, and the peak von Mises stress reaches approximately 141.7 MPa. Compared with the gas pore, the mixed pore therefore creates a broader distribution of potential damage-initiation sites rather than a single dominant concentration zone.

Here, α is a constant. For irregular shrinkage pores, the local stress field near the crack tip is significantly altered by sharp geometric fea­ tures. The exponential term in the empirical formula (4) can be inter­ preted as a modified “damage potential”:

2∝ ∫

C • Vvol

ProbabilityofCoalescence(Vvol, Sw) (11)

Sw

The shrinkage pore (Fig. 13e) shows the most severe stress

Fig. 13. Von Mises equivalent stress and stress triaxiality distributions around distinct casting defect morphologies under a 100 MPa uniaxial tensile load: (a, b) circular gas porosity; (c, d) mixed porosity; and (e, f) shrinkage porosity.

## Page 15

Y. Tan et al. Materials & Design 269 (2026) 116687

localization. Its highly tortuous geometry and sharp cavity roots concentrate the stress into a few dominant tip regions, where the peak von Mises stress increases further to about 164.1 MPa. In contrast to the more diffuse localization in the mixed pore, the shrinkage pore produces a strongly tip-dominated stress field with very steep stress gradients. This result indicates that irregular shrinkage defects are much more effective in triggering highly localized damage than nearly spherical gas pores of comparable scale.

while pore morphology affects both the local equivalent stress and the local constraint state, its effect on stress triaxiality is particularly sig­ nificant for shrinkage-related defects.

### 4.3. Construction and interpretation of the defect-induced property

degradation map

Fig. 14 summarizes the overall process–structure–property re­ lationships established in this study. Under 3800 mm-long-flow HPDC conditions, the spatial attenuation of process parameters, particularly pressure and flow state, drives the gradual evolution of microstructure and porosity along the filling direction. As a result, the mechanical response becomes increasingly heterogeneous from the Near-gate region to the flow end. By combining the numerical simulation results, multi­ scale microstructural and defect characterization, and the defect- sensitive property analysis, the regional evolution behavior can be interpreted as follows.

The stress-triaxiality distributions in Fig. 13(b, d, f) provide addi­ tional insight into the ductility loss associated with pore morphology. The circular gas pore (Fig. 13b) exhibits a continuous and symmetric dipolar triaxiality field, in which elevated triaxial tension is concen­ trated near the pore poles, while the equatorial region gradually tran­ sitions toward localized compressive triaxiality (η < 0). Such a field is consistent with relatively stable and continuous matrix deformation around a regular defect.

For the mixed pore (Fig. 13d), the triaxiality field becomes asym­ metric and fragmented. Regions of elevated triaxiality are distributed over several local geometric discontinuities, reflecting the combined influence of local tension, shear, and geometric constraint. This frag­ mented distribution suggests that mixed pores can activate multiple local void-growth sites simultaneously, thereby increasing the proba­ bility of distributed damage accumulation.

- Near-gate region

The Near-gate region is formed under the most favorable process conditions, where the melt retains the highest pressure and filling ve­ locity. Under these conditions, gas entrapment is strongly suppressed, hydrogen remains more readily dissolved in the melt, and feeding is sufficiently effective to limit shrinkage-related defects. Although exter­ nally solidified crystals (ESCs) are retained in the matrix because of the thermal history in the shot sleeve (Fig. 14a) [62], the subsequent property variation is more closely associated with defect evolution than with these background microstructural features. Accordingly, the Near- gate region is characterized by a very low porosity fraction and

The shrinkage pore (Fig. 13f) produces the most unfavorable triaxi­ ality state. The high-triaxiality region is no longer broadly distributed, but is tightly concentrated at the roots of deep cavities and sharp re- entrant corners. These sites are the most likely locations for acceler­ ated void growth and early coalescence under tensile loading. Therefore,

Fig. 14. Spatial evolution of microstructure, porosity characteristics, and physically-based mechanical degradation models along the flow length in integrated HPDC Al-Si alloys. (a–c) Representative microstructures and pore morphology distributions at the Near-gate, Mid, and End regions, respectively. Corresponding SEM fractography of the Near-gate(d), Mid(e), and End(f) samples.

## Page 16

Y. Tan et al. Materials & Design 269 (2026) 116687

relatively high volume-weighted sphericity, corresponding mainly to isolated and regular pores.

expressed as:

[

]

− Sw βYS

YS, − Sw βUTS

UTS, −S2

As a result, the tensile properties in this region remain close to the intrinsic capability of the matrix. The fracture morphology in Fig. 14d is dominated by ductile dimples, indicating that fracture is mainly controlled by matrix plastic deformation rather than by severe defect- triggered damage.

Vallow(Sw) = min

lnR*

lnR*

w C lnR*

(12)

EL

where R*

YS, R*

UTS, R*

EL are the target retention ratios. Based on this cri­ terion, the safe regime is defined by RYS ≥0.95,RUTS ≥0.9,REL ≥0.80; the transitional regime is defined by RYS ≥0.90, RUTS ≥0.85, REL ≥0.50, but not satisfying the safe-regime criteria; and the critical regime is assigned when any of these lower-bound transitional criteria is not fulfilled.

- Mid region

As the melt flows through the S-shaped cavity, progressive pressure attenuation and increasing flow instability lead to a clear transition in defect evolution. Compared with the Near-gate region, the Mid region experiences more pronounced gas entrapment and less stable local flow conditions, which promote pore formation and reduce defect regularity. At the microstructural level (Fig. 14b), only moderate background changes are observed, such as slight grain coarsening and localized eutectic-Si segregation. More importantly, the defect state begins to shift from sparse regular pores to mixed porosity with more complex morphology. This transition is reflected in the fracture behavior shown in Fig. 14e, where ductile dimples coexist with tear ridges and locally uneven fracture features. These observations suggest that crack initia­ tion is no longer governed solely by matrix plasticity, but increasingly influenced by mixed pores and local microstructural heterogeneity. Consequently, the Mid region represents an intermediate stage in which the degradation of ductility becomes noticeable, while the overall loss of strength remains moderate[63].

As shown in the defect-induced property degradation map in Fig. 15, the defect-tolerance boundary is mainly governed by the elongation- retention contour rather than by the strength-retention contours, because the ductility model contains the stronger morphology-sensitive term Vvol/S2

w . This indicates that, for 3800 mm-long-flow die-cast aluminum structures, the limiting design factor is not the moderate reduction in YS or UTS, but the sharp ductility loss caused by irregular and shrinkage-related pores. Accordingly, regions located in the safe regime can be assigned to ductility-critical or load-bearing functions, such as crash-energy absorption paths, connection zones or reinforced structural ribs. Regions in the transitional regime may still be used for moderate-load functions, but require local quality monitoring, struc­ tural redundancy or process correction. By contrast, regions falling into the critical regime should be avoided for key load-bearing, fatigue- sensitive or joining-related functions unless the local porosity volume fraction is reduced or the pore morphology is improved. Therefore, the map converts spatially resolved 3D porosity information into a practical defect-tolerant design criterion, enabling property zoning of 3800 mm- long-flow integrated die-cast aluminum structures beyond simple geometrical filling assessment.

- End region

The End region represents the most defect-sensitive and mechani­ cally vulnerable part of the casting. Owing to the long flow length of 3000 mm, this region experiences the weakest pressure transmission, the least favorable feeding condition, and the highest susceptibility to gas entrapment during the final stage of filling and solidification. Although relatively fine grains are still maintained because of local undercooling, eutectic Si becomes more unevenly distributed, and the dominant microstructural feature is no longer the matrix morphology itself, but the strong accumulation of irregular porosity (Fig. 14c). In particular, shrinkage-related defects become much more pronounced and frequently coexist with gas pores, resulting in large and geometri­ cally complex pore structures.

#### 4.4.2. Engineering validation using an integrated die-cast aluminum rear

floor

To further validate the applicability of the established pore-defect- induced mechanical property degradation relationship to actual inte­ grated die-cast aluminum structures, four representative regions were selected from an automotive rear floor casting as engineering validation samples, as shown in Fig. 16a. Samples 1 to 4 covered local regions with different geometric features and solidification conditions in the rear floor casting.

This interpretation is further supported by the fracture morphology in Fig. 14f. Compared with the Near-gate and Mid regions, the End re­ gion exhibits much flatter fracture features and more rapid crack propagation paths associated with irregular pores. These observations are consistent with an earlier transition from ductile deformation to defect-assisted fracture, and they help explain why elongation de­ teriorates much more severely than YS or UTS at the flow end.

The spatial distributions of internal pores in these samples were obtained by micro-CT three-dimensional reconstruction, as shown in Fig. 16b. Clear differences in pore number, spatial distribution, and pore morphology can be observed among the four sampling regions. Only a

Therefore, the mechanical heterogeneity of the present 3800 mm- long-flow casting is governed not merely by the increase in porosity content, but by the coupled evolution of pore fraction and pore irregu­ larity along the flow path. Among these factors, pore morphology is particularly critical in controlling the severe loss of ductility at the flow end.

### 4.4. Defect-induced property degradation mapping and engineering

validation

#### 4.4.1. Construction of the defect-induced property degradation map

The proposed defect-induced property degradation map provides a direct route to translate 3D porosity descriptors into property zoning rules for long-flow die-cast aluminum structures. In this map, the hori­ zontal axis is the volume-weighted sphericity Sw, which characterizes pore morphology, and the vertical axis is the porosity volume fraction Vvol, which represents defect content. The retention ratios of YS, UTS and EL are defined as RYS = exp( −βYSVvol/Sw) ,RUTS = exp( −βUTSVvol/Sw), and REL = exp

(

)

, respectively. For a required property retention level, the allowable porosity volume fraction can therefore be

−CVvol/S2

Fig. 15. Defect-induced property degradation map in the Sw −Vvol space based on YS, UTS, and elongation retention criteria.

w

## Page 17

Y. Tan et al. Materials & Design 269 (2026) 116687

Fig. 16. Engineering validation of the defect-induced mechanical property degradation relationship in an integrated die-cast aluminum rear floor. (a) Sampling positions of Sample 1 to Sample 4 on the rear floor casting. (b) Three-dimensional reconstructed pore distributions of the four samples obtained by micro-CT. (c) Comparison between model-fitted and experimentally measured mechanical properties, showing the applicability of the proposed defect-induced property degra­ dation map to actual integrated die-cast aluminum structures.

small number of pores are observed in Sample 1. A locally clustered pore distribution is observed in Sample 2. Denser pore distributions are found in Samples 3 and 4. These results indicate that defect formation in a large thin-wall die-cast structure is spatially heterogeneous.

volume fraction and volume-weighted sphericity is not limited to idealized specimens or local-region analysis. It can also be extended to complex engineering die-cast structures for mechanical property pre­ diction and quality evaluation.

Fig. 16c compares the model-fitted values with the experimentally measured values. The fitted damage sensitivity coefficients for YS and UTS are 55.47 and 38.22, respectively, with coefficients of determina­ tion of 0.917 and 0.886. For elongation, the fitted coefficient C is 105.48, with a coefficient of determination of 0.966. Although the fitting accuracy for ultimate tensile strength is slightly lower than those for yield strength and elongation, a strong overall correlation is still obtained. This result indicates that the defect-induced property degra­ dation model can describe the weakening effect of pore defects on local mechanical properties in an actual integrated die-cast aluminum rear floor.

## 5. Conclusions

A defect-induced property degradation framework was established for a 3800 mm long-flow HPDC aluminum structure. The main conclu­ sions are as follows.

- Local reliability was mainly controlled by process attenuation

along the flow path. Pressure transmission and flow stability decreased from the near-gate region to the flow end. As a result, the dominant defect mode changed from isolated regular pores near the gate to gas-related irregular pores in the middle region and mixed gas–shrinkage defects near the flow end. This pore-

These engineering validation results further demonstrate that the defect-induced property degradation map constructed using porosity

## Page 18

Y. Tan et al. Materials & Design 269 (2026) 116687

type transition was more influential than the moderate variation in the matrix microstructure.

- Mechanical degradation was governed by the combined effects of

[4] W. Liu, T. Peng, Y. Kishita, et al., Critical life cycle inventory for aluminum die

casting: a lightweight-vehicle manufacturing enabling technology[J], Appl. Energy 304 (2021) 117814. [5] M.S. Bhatia, S. Kumar, Critical success factors of industry 4.0 in automotive

pore amount and pore morphology. YS and UTS were only moderately reduced because they were mainly affected by the loss of effective load-bearing area. In contrast, elongation was more sensitive to large and irregular pores because of enhanced stress concentration, stress triaxiality, and void coalescence. Therefore, porosity volume fraction and volume-weighted sphe­ ricity were identified as effective descriptors for defect-sensitive property evaluation. Their combination provides a more reli­ able basis than total porosity alone for assessing ductility degradation.

- A defect-induced property degradation map was constructed

manufacturing industry[J], IEEE Trans. Eng. Manag. 69 (5) (2022) 2439–2453. [6] Kallas M K. Multi-directional unibody casting machine for a vehicle frame and

associated methods: US20190217380A1[P]. 2019-07-18. [7] A.A. Luo, A.K. Sachdev, D. Apelian, Alloy development and process innovations for

light metals casting[J], J. Mater. Process. Technol. 306 (2022) 117606. [8] Y. Miao, Z. Li, Y.e. Tian, et al., Progress in integrated die-casting technology for

aluminum alloys[J], Int. J. Met. (2025). [9] T.A.N. Yunxiang, M.A. Juhuai, Z.H.A.O. Haidong, et al., Progress in integrated die

casting of aluminum alloys[J], Aeronaut. Manuf. Technol. 67 (14) (2024) 66–75. Chinese version. [10] J. Yang, B.o. Liu, D. Shu, et al., Vehicle giga-casting Al alloys technologies,

applications, and beyond[J], J. Alloy. Compd. 1013 (2025) 178552. [11] S.S. Dash, D.J. Li, X.Q. Zeng, et al., Heterogeneous microstructure and deformation

behavior of an automotive grade aluminum alloy[J], J. Alloy. Compd. 870 (2021) 159413. [12] C. Dan, Y. Cui, Wu. Yi, et al., Achieving ultrahigh fatigue resistance in AlSi10Mg

using porosity volume fraction and volume-weighted sphericity as defect coordinates. Safe, transitional, and critical regimes were defined by property-retention criteria. The map was validated using an integrated rear-floor casting. It provides a practical basis for property zoning, local quality assessment of ultra-long-flow HPDC aluminum structures.

alloy by additive manufacturing[J], Nat. Mater. (2023) 1–7. [13] M.S. Dargusch, The influence of in-cavity pressure on heat transfer and porosity

formation during high-pressure die casting of A380 Alloy[J], JOM 72 (2020) 3798–3805. [14] Y. Tan, Q. Yang, J. Ma, et al., Influence of Cu content on the microstructure and

mechanical properties of AlSiMnMg alloys during the HVDC process[J], Mater Charact 232 (2026) 116010. [15] Z. Niu, G. Liu, T. Li, et al., Effect of high pressure die casting on the castability,

CRediT authorship contribution statement

defects and mechanical properties of aluminium alloys in extra-large thin-wall castings[J], J. Mater. Process. Technol. 303 (2022) 117525. [16] Y. Zhang, E. Lordan, K. Dou, et al., Influence of porosity characteristics on the

Yunxiang Tan: Writing – review & editing, Writing – original draft, Visualization, Methodology, Investigation, Conceptualization. Dong Yang: Methodology, Investigation, Conceptualization. Zhe Wang: Investigation. Junhao Zhao: Investigation. Zixuan Zhang: Investiga­ tion. Pingwei Liao: Investigation. Daxiu Jiang: Investigation. Xinxing Wu: Investigation. Xuefeng Wang: Investigation. Juhuai Ma: Investi­ gation. Junying Min: Supervision, Conceptualization. Haidong Zhao: Supervision, Funding acquisition, Conceptualization. Qingyan Xu: Writing – review & editing, Supervision, Funding acquisition, Conceptualization.

variability in mechanical properties of high pressure die casting (HPDC) AlSi7MgMn alloys[J], J. Manuf. Process. 56 (2020) 500–509. [17] R. Liu, J. Zheng, L. Godlewski, et al., Influence of pore characteristics and eutectic

particles on the tensile properties of Al–Si–Mn–Mg high pressure die casting alloy [J], Mater. Sci. Eng. A 783 (2020) 139280. [18] S. Zhang, P. Ren, K. Wang, et al., Influence of high-speed ram transition position on

porosity and mechanical properties of large one-piece die-casting Al-Si-Mn-Mg aluminium alloy[J], Materials 17 (24) (2024) 6169. [19] J.-f. Jiang, N. Ge, M.-J. Huang, et al., Numerical simulation of squeeze casting of

aluminum alloy flywheel housing with large wall thickness difference and complex shape[J], Trans. Nonferrous Met. Soc. Chin. 33 (5) (2023) 1345–1360. [20] Y. Zhang, J.B. Patel, J. Lazaro-Nebreda, et al., Improved defect control and

mechanical property variation in high-pressure die casting of a380 alloy by high shear melt conditioning[J], JOM 70 (11) (2018) 2726–2730. [21] X.Y. Jiao, Y.F. Zhang, J. Wang, et al., Characterization of externally solidified

Declaration of competing interest

crystals in a high-pressure die-cast AlSi10MnMg alloy and their effect on porosities and mechanical properties[J], J. Mater. Process. Technol. 298 (2021) 117299. [22] X.Y. Jiao, C.F. Liu, Z.P. Guo, et al., The characterization of Fe-rich phases in a high-

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

pressure die cast hypoeutectic aluminum-silicon alloy[J], J. Mater. Sci. Technol. 51 (2020) 54–62. [23] P. Zhang, Z. Li, B. Liu, et al., Tensile Properties and Deformation Behaviors of a

New Aluminum Alloy for High pressure die Casting[J], J. Mater. Sci. Technol. 33

- (2017) 367–378.

[24] Q. Cai, C.L. Mendis, I.T.H. Chang, et al., Microstructure evolution and mechanical

Acknowledgements

properties of new die-cast Al-Si-Mg-Mn alloys[J], Mater. Des. 187 (2020) 108394. [25] Z. Li, Y. Jing, H. Guo, et al., Study of 3D pores and its relationship with crack

The authors acknowledge the support of the Beijing Natural Science Foundation (No. L223001), the Natural Science Foundation of Guang- dong Province (No. 2023A1515012730), and the Key Area Research and Development Program of Guangdong Province, China (No. 2020B010186002).

initiation factors of aluminum alloy die castings[J], Metall. Mater. Trans. B 50 (3) (2019) 1204–1212. [26] L. Yuan, L. Peng, J. Han, et al., Effect of Cu addition on microstructures and tensile

properties of high-pressure die-casting Al-5.5Mg-0.7Mn alloy[J], Journal of Materials Science & Technology 35 (6) (2019) 1017–1026. [27] J. Wang, Z. Guo, X.Y. Jiao, et al., On the formation mechanism of the ring-like

microstructure of high-pressure die-cast A390 alloy[J], Mater Charact 140 (2018) 179–188. [28] N. Trometer, L.A. Godlewski, E. Prabhu, et al., Effect of vacuum on die filling in

Appendix A. Supplementary data

high pressure die casting: water analog, process simulation and casting validation [J], Int. J. Met. 18 (1) (2024) 69–85. [29] X.-L. Wang, H.-D. Zhao, Xu. Qing-yan, et al., Clustering characteristics of Fe-rich

Supplementary data to this article can be found online at https://doi. org/10.1016/j.matdes.2026.116687.

intermetallics in high vacuum die cast AlSiMgMn alloys with high resolution μ-CT inspection[J], Mater Charact 207 (2024) 113607. [30] H.-J. Kang, P.-H. Yoon, G.-H. Lee, et al., Effects of porosity on mechanical

Data availability

properties of castings in high-pressure die-casting process[J], Int. J. Met. (2025). [31] Y. Jiang, H. Zheng, F. Liu, et al., Effect of Zn Addition on the Microstructural

Data will be made available on request.

Heterogeneity and Mechanical Properties of Vacuum-Assisted High-Pressure die Casting Al–Si–Mg–Cu alloys[J], Adv. Eng. Mater. 25 (9) (2023) 2201457. [32] N. Fang, C. Zou, Z. Wei, et al., Microstructural evolution and mechanical properties

References

of Al–Si–Cu–(Ge)–(Mg) alloy solidified under high pressure[J], Mater. Sci. Eng. A 827 (2021) 142065. [33] S.-H. Lee, T.-Y. Ahn, S.-I. Baik, et al., Unravelling precipitation behavior and

[1] Y. Türe, C. Türe, An assessment of using aluminum and magnesium on CO2

emission in European passenger cars[J], J. Clean. Prod. 247 (2020) 119120. [2] J. Hirsch, T. Al-Samman, Superior light metals by texture engineering: Optimized

mechanical properties of Al–Zn–Mg–Cu alloy[J], J. Mater. Sci. Technol. 204 (2025) 177–189. [34] Z.-H. Jia, G.-W. Zhou, H.-y. Zhou, et al., Effects of Cu content and heat treatment

aluminum and magnesium alloys for automotive applications[J], Acta Mater. 61

- (2013) 818–843.

[3] Z. Hao, Ju. Yao, L. Chen, The use of aluminium and magnesium alloys in

process on microstructures and mechanical properties of Al−Si−Mg−Mn−xCu cast aluminum alloys[J], Trans. Nonferrous Met. Soc. Chin. 34 (3) (2024) 737–754.

automotive lightweight technologies[J], J. Mech. Sci. Technol. 37 (9) (2023) 4615–4622.

## Page 19

Y. Tan et al. Materials & Design 269 (2026) 116687

[35] Rensong Huang, Hongfu Yang, Shanju Zheng, 等. The evolution mechanism of the

[49] R. Reiff-Musgrove, W. Gu, J.E. Campbell, et al., Effect of relatively low levels of

second phase during homogenization of Al-Zn-Mg-Cu aluminum alloy[J]. Materials & Design, 2023, 235: 112395. [36] D. Yang, Y. Tan, P. Liao, et al., Investigation of the synergistic evolution of

porosity on the plasticity of metals and implications for profilometry-based indentation plastometry[J], Adv. Eng. Mater. 24 (12) (2022) 2200642. [50] N.E. Uzan, R. Shneck, O. Yeheskel, et al., Fatigue of AlSi10Mg specimens fabricated

mechanical properties governed by composition–process–microstructure coupling in ultra-long flow die-cast aluminum alloys[J], J. Manuf. Process. 145 (2025) 508–521. [37] H.-D. Zhao, X.-L. Wang, Q. Wan, et al., Characteristics and distribution of

by additive manufacturing selective laser melting (AM-SLM)[J], Mater. Sci. Eng. A 704 (2017) 229–237. [51] M.W. Vaughan, H. Lim, B. Pham, et al., The mechanistic origins of heterogeneous

void growth during ductile failure[J], Acta Mater. 274 (2024) 119977. [52] H. Cao, C. Wang, Q. Shan, et al., Kinetic analysis of pore formation in die-cast

microstructures in high pressure die cast alloys with X-ray microtomography: a review[J], China Foundry 21 (5) (2024). [38] A.C. Belkina, C.O. Ciccolella, R. Anno, et al., Automated optimized parameters for

metals and influence of absolute pressure on porosity[J], Vacuum 168 (2019) 108828. [53] Z. Wu, S. Luo, D. Wang, et al., Effect of thermophysical properties on porosity and

T-distributed stochastic neighbor embedding improve visualization and analysis of large datasets[J], Nat. Commun. 10 (1) (2019) 5415. [39] V. Subraveti, B. Richter, J.D. Pribe, et al., Process uncertainty analysis of stochastic

microstructure of laser welded cast and wrought aluminum alloy dissimilar lap joints[J], J. Mater. Res. Technol. 26 (2023) 1833–1849. [54] T. Nishihara, Y. Nakamura, Y. Maeda, Shrinkage cavities in conical mold castings

lack-of-fusion defects in laser powder bed fused inconel 718[J], Integrating Mater. Manuf. Innov. 14 (4) (2025) 657–678. [40] X. Zhu, X. Dong, P. Blake, et al., Improvement in as-cast strength of high pressure

of aluminum alloy[J], Int. J. Met. 17 (4) (2023) 2431–2438. [55] P. Zhang, Z. Li, B. Liu, et al., Effect of chemical compositions on tensile behaviors of

die-cast Al–Si–Cu–Mg alloys by synergistic effect of Q-Al5Cu2Mg8Si6 and θ-Al2Cu phases[J], Mater. Sci. Eng. A 802 (2021) 140612. [41] X.Y. Jiao, C.F. Liu, Z.P. Guo, 等. on the characterization of primary iron-rich phase

high pressure die-casting alloys Al-10Si-yCu-xMn-zFe[J], Mater. Sci. Eng. A 661 (2016) 198–210. [56] T. Liu, B. Lin, W. Yang, Mechanical behavior and failure mechanism of pre-cracked

in a high-pressure die-cast hypoeutectic Al-Si alloy[J], J. Alloy. Compd. 862 (2021) 158580. [42] ¨O. Keleṣ, N.P. Barcenas, D.H. Sprys, et al., Effect of porosity on strength

specimen under uniaxial compression[J], Tectonophysics 712–713 (2017) 330–343. [57] J.T. Kim, S.H. Hong, Y.S. Kim, et al., Cooperative deformation behavior between

distribution of microcrystalline cellulose[J], AAPS PharmSciTech 16 (6) (2015) 1455–1464. [43] Yu. Guo, C. Chen, Q.-B. Wang, et al., Effect of porosity on mechanical properties of

the shear band and boundary sliding of an Al-based nanostructure-dendrite composite[J], Mater. Sci. Eng. A 735 (2018) 81–88. [58] H. Cao, Z. Luo, C. Wang, et al., The stress concentration mechanism of pores

porous tantalum scaffolds produced by electron beam powder bed fusion[J], Trans. Nonferrous Met. Soc. Chin. 32 (9) (2022) 2922–2934. [44] S. Ridha, S. Irawan, B. Ariwahjoedi, Strength prediction of Class G oilwell cement

affecting the tensile properties in vacuum die casting metals[J], Materials 13 (13) (2020) 3019. [59] T. Luo, X. Gao, On the prediction of ductile fracture by void coalescence and strain

during early ages by electrical conductivity[J], J. Pet. Explor. Prod. Technol. 3 (4) (2013) 303–311. [45] T.T. Nguyen, H.H. Bui, T.D. Ngo, et al., A micromechanical investigation for the

localization[J], J. Mech. Phys. Solids 113 (2018) 82–104. [60] S. Gampert, A.B. Siddique, T.A. Khraishi, Void growth and interaction in a

structural aluminum alloy: experiments and theory[J], J. Miner. Mater. Charact. Eng. 09 (01) (2021) 14–37. [61] Dong Zhi Sun, Ying Song Ma, Florence Andrieux. Modeling of the Influence of Pore

effects of pore size and its distribution on geopolymer foam concrete under uniaxial compression[J], Eng. Fract. Mech. 209 (2019) 228–244. [46] L. Afroz, S.B. Inverarity, M. Qian, et al., Analysing the effect of defects on stress

Morphology on Damage Behavior of an Aluminum Die Casting Alloy[J]. Materials Science Forum, 2014, 794-796: 319-324. [62] R. Doglione, In Situ Investigations on the Ductility of an Al-Si-Mg Casting Alloy[J],

concentration and fatigue life of L-PBF AlSi10Mg alloy using finite element modelling[J], Prog. Addit. Manuf. 9 (2) (2024) 341–359. [47] S. Senthil Kumaran, J. Kaliappan, K. Srinivasan, et al., Realizing a novel friction stir

JOM 64 (1) (2012) 51–57. [63] E. Lordan, J. Lazaro-Nebreda, Y. Zhang, et al., On the relationship between internal

processing-enabled FWTPET process for strength enhancement using firefly and PSO methods[J], Materials 13 (3) (2020) 728. [48] J.R. Rice, D.M. Tracey, On the ductile enlargement of voids in triaxial stress fields*

porosity and the tensile ductility of aluminium alloy die-castings[J], Mater. Sci. Eng. A 778 (2020) 139107.

[J], J. Mech. Phys. Solids 17 (3) (1969) 201–217.