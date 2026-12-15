## Page 1

Materials Science & Engineering A 820 (2021) 141565

Contents lists available at ScienceDirect

Materials Science & Engineering A

journal homepage: www.elsevier.com/locate/msea

Modified Johnson-Cook model of aluminum alloy 6016-T6 sheets at low dynamic strain rates

Zhe Jia a,b,c,*, Ben Guan a,b,c,**, Yong Zang a,b,c, Yuan Wang d, Lei Mu e

a School of Mechanical Engineering, University of Science and Technology Beijing, Beijing, 100083, China b Beijing Key Laboratory of Lightweight Metal Forming, Beijing, 100083, China c Shunde Graduate School, University of Science and Technology Beijing, Guangdong, 583000, China d Beijing Institute of Space Launch Technology, Beijing, 100076, China e Department of Mechanical and Aerospace Engineering, New Mexico State University, Las Cruces, NM, 88003, USA

A R T I C L E I N F O

A B S T R A C T

Keywords: Aluminum alloy Strain rate Johnson-cook model Simulation

The use of a dynamical constitutive model is essential for the numerical analysis of dynamic impact. In this study, uniaxial tension tests were conducted on aluminum alloy (AA) 6016-T6 sheets under different strain rates (0.001–100/s). The results show that the flow properties of AA 6016-T6 is slightly sensitive to strain rate. A modified Johnson-Cook (J-C) model based on the archetype of the J-C equation was developed by integrating the strain rate hardening coefficient with the strain rate. Compared to the original J-C model, the modified J-C model could describe the flow behavior of AA 6016-T6 under different strain rates with an acceptable prediction error of 0.0415%. Moreover, finite element simulations were performed by implementing the modified J-C model into Abaqus/Explicit through the VUMAT subroutine, resulting in a modified J-C equation could accurately predict the plastic deformation of AA 6016-T6.

## 1. Introduction

microstructure evolution on the flow stress. However, these models require many material parameters to be calibrated as well as properly designed experiments. As a result, this type of model is limited to extensive application by researchers. Phenomenological models (e.g., the Johnson-Cook (J-C) [6], Khan-Huang-Liang [7,8], and Arrhenius models [9]), which contain a limited number of parameters, can effec­ tively represent the deformation behavior under different loading con­ ditions, and calibration can be performed by conducting several experiments. Among phenomenological models, the classical J-C model has a simple form that represents the effects of strain, strain rate, and temperature on the material flow stress. The J-C model has been widely used in predicting the dynamic behavior of materials [10,11]. However, three multiplied terms in the archetype of the J-C equation are assumed to be decoupled from one another, leading to prediction results with a high deviation for certain materials. Furthermore, the J-C model is not suitable for presenting the stress-strain response of some materials in which the hardening rate decreases with an increasing strain rate. Thus, various modified J-C models have been developed to improve its pre­ diction accuracy. For example, Tan et al. [12] and Xiao et al. [13] established improved J-C models by considering the combined effect of

In recent years, substantial attention has been paid to crashworthi­ ness research in vehicle industry [1,2]. Finite element (FE) simulation is an effective approach for collision analysis and structure optimization, which offers advantages such as efficiency improvement and cost saving when compared to vehicle impact tests. The accuracy of FE results de­ pends significantly on the material constitutive model. During the impact process, automotive structural materials that are subjected to maximum strain rates can reach 500/s. Therefore, the material dynamic constitutive model plays an important role in the numerical simulation.

To date, many constitutive equations have been developed to char­ acterize the relationship between the flow stress and strain, strain rate, and temperature. All existing material constitutive models can be roughly categorized into three types: physics-based models, phenome­ nological models, and artificial neural network (ANN) models. Physics- based models, which mainly include the mechanical threshold stress [3], Zerilli-Armstrong [4], and Kocks-Mecking models [5], can provide an accurate description of the mechanical behavior of the materials by considering the effects of the thermo-activated dislocation motion and

- Corresponding author. School of Mechanical Engineering, University of Science and Technology Beijing, Beijing, 100083, China.

** Corresponding author. School of Mechanical Engineering, University of Science and Technology Beijing, Beijing, 100083, China. E-mail addresses: jiazhe125@163.com (Z. Jia), niuben57@163.com (B. Guan).

https://doi.org/10.1016/j.msea.2021.141565 Received 12 December 2020; Received in revised form 2 June 2021; Accepted 3 June 2021

Available online 8 June 2021 0921-5093/© 2021 Elsevier B.V. All rights reserved.

## Page 2

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Table 1 Chemical composition of AA 6016-T6.

Element Si Fe Cu Mn Mg Cr Zn Ti Al

Weight % 1.21 0.165 0.006 0.009 0.326 0.004 0.007 0.012 Balanced

Fig. 1. Specimens for testing under (a) quasi-static loading (0.001/s) and (b) dynamic loading (0.1–100/s) conditions.

the strain and strain rate on the strain rate hardening coefficient, which could better represent the flow stress behavior. ANN models, which are an alternative to traditional models, are suitable for cases in which a highly nonlinear problem exists between the experimental data [14]. ANN models have been used to depict the flow stress of steels [15,16], aluminum alloys [17] and titanium alloys [18]. The advantage of the ANN approach is that it can learn from experimental data without any assumptions related to physical mechanisms or mathematical knowl­ edge, but it cannot be easily combined with FE methods.

composition of AA 6016-T6.

### 2.2. Uniaxial tension tests under different loading conditions

#### 2.2.1. Quasi-static loading

Quasi-static tension tests were performed to obtain the basic me­ chanical properties of AA 6016-T6. According to the GB/T 228.1–2010 standard, a dog-bone specimen (No.1) with a parallel length of 25 mm was designed and cut along the rolling direction, as illustrated in Fig. 1 (a). Uniaxial tension tests were conducted on specimen No.1 using a 100 kN electronic universal tensile testing machine (CMT 5105) with a crossing-head speed of 1.5 mm/min (strain rate: 0.001/s). During the quasi-static tension tests, the force was acquired using a load cell, whereas the evolution of the strain was recorded by a 25-mm extensometer.

Accordingly, it is preferable to select a phenomenological constitu­ tive model for collision simulation analysis, rather than a physics-based or ANN model. AA 6016-T6 is mainly applied to vehicle outer panels that are vulnerable to impact [19]. However, few works have focused on the dynamic empirical constitutive model of AA 6016-T6 at strain rates of 0.001–100/s. Thus, it is essential to study the dynamic deformation behavior over this range of strain rates. In this study, uniaxial tension tests were conducted on AA 6016-T6 sheets under different strain rates from 0.001 to 100/s. The influence of strain rate on the dynamic me­ chanical properties was examined. Moreover, the fracture morphology of specimens at each strain rate was observed using scanning electron microscopy (SEM). A modified J-C model was developed to characterize the stress-strain behavior under different strain rates. Finally, corre­ sponding uniaxial tension simulations were conducted to validate the accuracy of the modified J-C model.

#### 2.2.2. Dynamic loading

At present, the servo-hydraulic high-speed tensile testing machine (HSTM) and split Hopkinson tensile bar (SHTB) are specialized testing equipment for dynamic tensile testing. The former can be used to perform tests in the range of 0.1–1000/s and the latter can be used to conduct tests beyond 1000/s [20]. In this study, the HSTM was selected to conduct the dynamic tension tests as the key concern was the prop­ erties of AA 6016-T6 under low dynamic strain rates (0.1–100/s).

A dynamic tension specimen (No.2) with a parallel length of 20 mm that was cut along the rolling direction was used to determine the stress- strain relationship under different strain rates (0.1, 1, 10, and 100/s), as depicted in Fig. 1 (b). All dynamic tension tests were conducted using the HSTM (Instron VHS-160/100-20). The velocity of the crossing-head was set to 0.002, 0.02, 0.2, and 2 m/s. The stretch force was directly measured by the piezoelectric sensor during the dynamic tension tests. Load cell signal ringing does not obviously appear when the strain rate is less than 100/s, resulting in the load-time curves not exhibiting

## 2. Experimental process

### 2.1. Material

An extruded sheet metal of AA 6016-T6 with a thickness of 1.5 mm was selected as the experimental material. All experimental specimens were extracted from the same sheet metal using the CNC wire-cut electric discharge technique. Table 1 displays the chemical

Fig. 2. Experimental devices for uniaxial tension tests: (a) universal testing machine (CMT 5105); (b) HSTM (Instron VHS-160/100-20).

## Page 3

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

327.95 MPa), were obtained from the quasi-static tension tests. Fig. 3 presents the engineering stress-strain curves obtained with two different devices at the same strain rate of 0.1/s. The stress-strain curves exhibit an acceptable deviation at the later stage of deformation.

Fig. 4 presents the stress-strain curves for AA 6016-T6 at strain rates of 0.1, 1, 10, and 100/s. Table 2 shows that the yield and tensile strengths of AA 6016-T6 increased by 8.89% and 2.46% from 0.1 to 100/s, respectively. The flow stresses at different true strains (0.02, 0.04, 0.06, and 0.08) were extracted at four different strain rates, as illustrated in Fig. 5. It can be observed that flow stress increased as the strain rate increased, the increase rate was approximately 3.01%. This result illustrates that the flow behavior of AA 6016-T6 was slightly sensitive to the strain rate at room temperature. It is evident from Table 2 that the maximum increase in fracture strain was approximately 32.35%. Thus, fracture strain was influenced strain rate. According to

Table 2 Yield strength, tensile strength, and fracture strain of AA 6016-T6 under different strain rates.

Fig. 3. Engineering stress-strain curves at a strain rate of 0.1/s using different testing machines.

Strain rate (/s) 0.1 1 10 100

Yield strength (MPa) 304.23 314.87 322.28 331.29 Tensile strength (MPa) 342.52 346.77 346.15 350.96 Fracture strain 0.1357 0.1751 0.1773 0.1796

significant oscillation [21,22]. GOM-Correlate, a software package for digital image correlation (DIC), was employed to record strain field evolution. A virtual extensometer with a 20-mm gauge length in the ARAMIS system was utilized to measure the displacement over the considered range of strain rates. A thin layer of white paint followed by black speckles was sprayed onto the cleaned surface of the gauge length section of the specimens prior to each dynamic tension test. Images were captured using a high-speed camera (Photron SA1.1) at a frame rate of 125, 2000, 12500, and 100000 fps, corresponding to strain rates of 0.1, 1, 10, and 100/s, respectively. Each image had 384 × 112 pixels and was saved in TIFF format. The HSTM had a pulse-triggering device that enabled the high-speed camera to record the deformation of the speci­ mens synchronously. All experiments were repeated three times to guarantee the reliability of the results. The experiments were performed at room temperature. The experimental devices are depicted in Fig. 2.

Furthermore, considering the differences between these two exper­ imental devices (CMT 5105 and Instron VHS-160/100-20), uniaxial tension tests at a strain rate of 0.1/s (a crossing-head speed of 150 mm/ min) were also conducted using the universal testing machine (CMT 5105), and the results were compared with those obtained at a strain rate of 0.1/s using the HSTM (Instron VHS-160/100-20).

## 3. Results and discussion

Fig. 5. Relationship between flow stress and strain rate under different strain levels.

The mechanical properties of AA 6016-T6, namely, Young’s modulus (E = 69 GPa), yield stress (σs = 300.51 MPa), and tensile strength (σb =

Fig. 4. Stress-strain curves of AA 6016-T6 under different strain rates: (a) engineering stress-stain curves; (b) true stress-strain curves before necking.

## Page 4

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Fig. 6. SEM images (at 2000 × magnification) of fracture morphology under different strain rates: (a) 0.1/s; (b) 1/s; (c) 10/s; (d) 100/s.

Fig. 7. Void diameter distribution under different strain rates: (a) 0.1/s; (b) 1/s; (c) 10/s; (d) 100/s.

Ma et al. [23], this is probably because the occurrence of fracture was delayed due to the inertia effect.

shown in Fig. 6. All images were observed at a magnification of 2000 × . Numerous voids existed on the fracture surfaces. The fracture mecha­ nism of AA 6016-T6 was similar at each strain rate and it was mainly dominated by ductile fracture owing to the evolution of the void

Furthermore, SEM observations of the fracture morphology were carried out on various fracture specimens under different strain rates, as

## Page 5

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Furthermore, the surface temperature of the specimens at fracture over the considered range of strain rates (i.e., 0.1–100/s) was measured using a thermal infrared imager (HY-G90). The average room temper­ ature was 24 ◦C, as shown in Fig. 8 (a). In Fig. 8 (b)–(e), the surface temperature of the specimens increased from 24 to 37.8 ◦C as the strain rates increased from 0.1 to 100/s. It can be seen from the theoretical calculations and experimental results that the thermal softening effect could be neglected because the range of temperature change is not evident.

Table 3 Temperature increase at different strain rates for test specimens.

Strain rate (/s) 0.1 1 10 100

Temperature increase (◦C) 11.76 11.93 12.19 13.14

nucleation, growth, and coalescence. The void diameter distribution at each strain rate was extracted from the SEM images, as illustrated in Fig. 7. It can be observed that the diameter of most voids was within 0 and 3 μm. The average void diameters at the strain rates of 0.1, 1, 10, and 100/s were 3.09, 3.36, 3.08, and 3.24 μm, respectively. The sizes of the dimples in Fig. 6 (b) and (d) were larger than those in Fig. 6 (a) and (c). The larger and deeper dimples enhanced the ductility of the AA 6016-T6.

Table 4 Calibrated parameters of the original J-C model.

Parameters A (MPa) B (MPa) n (−) C (−) MSE (%)

Original J-C model 293.856 299.207 0.607 0.00711 0.0764

## 4. Constitutive model of AA 6016-T6

### 4.1. Original J-C model

The original J-C model is used extensively in the dynamic impact field because of its simple structural form, in which strain hardening, strain rate hardening, and thermal softening are represented indepen­ dently. The original J-C model is expressed as follows:

⎛

⎛

⎞

⎞

(

)m

⎝˙ε

p

1 − T −Tr Tm −Tr

(1)

σ = (A + B(εp)n)

⎝1 + C ln

⎠

⎠

˙ε

p 0

p is

where σ is the equivalent stress, εp is the equivalent plastic strain, ˙ε

p

## 0 is the reference strain rate, T is the

current experimental temperature, Tm denotes the material melting temperature, and Tr represents room temperature. The parameters A, B, n, C, and m refer to material constants, which can be determined by fitting the test data obtained for various strain rates and temperatures.

the equivalent plastic strain rate, ˙ε

The temperature increase resulting from plastic deformation under dynamic tension testing was calculated using Eq. (2) [24]. In Eq. (2), χ is the plastic work to heat coefficient (χ = 0.9), ρ is the material density (ρ = 2700kg/m3), cp is the specific heat capacity (cp = 879J ×

(kg × K)−1), and Δεp is the plastic strain increment. Table 3 presents temperature increase at strain rates of 0.1, 1, 10, and 100/s.

Fig. 9. Comparison between the experimental data and fitting curves of the J- C model.

ΔT = χ

σΔεp (2)

ρcp

Fig. 8. Surface temperature of the specimens under different strain rates: (a) original state; (b) 0.1/s; (c) 1/s; (d) 10/s; (e) 100/s.

## Page 6

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Fig. 11. Relationship between C and.ln˙ε*

Fig. 10. Experimental and simulated force-displacement curves of uniaxial tension test with different hardening models under quasi-static loading conditions.

Consequently, the original J-C model could be reduced to a function of strain and strain rate, as follows:

⎛

⎛

⎞

⎞

p

⎝˙ε

⎝1 + C ln

⎠

⎠ (3)

σ = (A + B(εp)n)

p 0

˙ε

In this paper, the least-squares method was employed to calibrate the model parameters (A, B, n, and C), as shown in Eq. (4). MSE denotes the mean squared error; N is the number of experimental data points; σ exp represents the true stress obtained by the dynamic tension tests, and σpre represents the true stress predicted by the constitutive model.

(σ exp

)2

∑ N

MSE = 1

(4)

−1

σpre

N

i=1

The model parameters A, B, and n could be identified by adopting the stress-strain data from the quasi-static tensile tests. The parameter C represents the strain rate sensitivity coefficient, which could be cali­ brated using the stress-strain data corresponding to the four different strain rates investigated in this study. The calibrated parameters (A, B, n, and C) are listed in Table 4. Subsequently, the curves plotted with the calibrated J-C model were compared with the experimental results, as illustrated in Fig. 9, which demonstrates a significant deviation between the two sets of results, particularly for a strain rate of 0.1/s. It was necessary to modify the original J-C model to characterize the stress- strain relationship accurately, as well as to conduct precise FE simulations.

Fig. 12. Comparison between the experimental data and fitting results of the modified J-C model.

Y(εp) = Yswift(εp) + (1 −λ)YVoce(εp) = λ(A(ε0 + εp)n)

(

)⎞

⎛

−V0

Qsεp

⎜ ⎝Qs −(Qs −Q0)e

⎟ ⎠ (5)

+ (1 −λ)

### 4.2. Modified J-C model

where ε0, Qs, Q0, and V0 are material constants that require calibration. The coefficient λ is a weighting factor, which was determined to have values between 0 and 1 in increments of 0.1 until the simulated force- displacement curve of the quasi-static uniaxial tension test was suffi­ ciently in accordance with the experimental curve, as plotted in Fig. 10. The values of these material constants are listed in Table 5.

In this study, a linear combination of the Swift [25] and Voce hardening models [26] was employed to describe the strain hardening behavior, and to fit the true stress and plastic strain data at a strain rate of 0.001/s, as indicated in Eq. (5).

Fig. 11 depicts the relationship between the strain rate sensitivity

Table 5 Parameters of the modified J-C model.

Modified J-C model Parameters A (MPa) n (−) ε0 (−) Qs (MPa) Q0 (MPa) V0 (MPa) 475.5 0.025 0.126 380.93 299.31 5819.32 Parameters λ (−) C0 (−) C1 (−) C2 (−) MSE (%) – 0.1 0.0189 −0.00235 0.000112 0.0415 –

## Page 7

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

p /εp

coefficient C and logarithm strain rate term ln˙ε* (˙ε* = (˙ε

0)). As the value of C changes under different strain rates, the flow stress should not be described in a linear form of the logarithmic strain rate. Thus, we employed a quadratic polynomial function to improve the strain rate sensitivity coefficient, as indicated in Eq. (6). The ultimate modified J-C model is phenomenologically expressed by Eq. (7). All parameters in Eq.

- for AA 6016-T6 were determined using least-squares method and

listed in Table 5. Subsequently, the stress-strain curves were plotted using the modified J-C model and compared with the experimental re­ sults at various strain rates, as shown in Fig. 12. Unlike the original J-C model, the modified J-C model could predict the flow behavior of AA 6016-T6 under different strain rates with a minimum error of 0.0415%.

⎛

⎞

⎛

⎞

⎝˙ε

p

⎝˙ε

p

⎠+ C2ln 2

⎠ (6)

C = C0 + C1 ln

˙ε

p 0

˙ε

p 0

where, C0, C1, and C2 are material constants that need to be identified.

⎛

⎛

⎜ ⎝λ(A(ε0+εp)n)+(1−λ)

⎜ ⎝Qs

σ=

(

)⎞

⎞

⎛

⎛

⎛

⎞

⎛

⎞

⎞

⎛

⎞

⎞

−V0

p

p

p

Qsεp

⎝˙ε

⎝˙ε

⎝˙ε

⎟ ⎠

⎟ ⎠

⎝1+

⎝C0+C1ln

⎠+C2ln2

⎠

⎠ln

⎠

⎠

−(Qs−Q0)e

p 0

p 0

p 0

˙ε

˙ε

˙ε

Fig. 13. Cell model for uniaxial tension.

(7)

Fig. 14. History of stress-strain and strain rate of the cell model under four different strain rates under uniaxial tension testing.

## Page 8

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Fig. 15. FE model with meshing method and constraint conditions for specimen No. 2.

Fig. 16. Three different mesh sizes used in the gauge area of the specimen.

### 4.3. Modified J-C model verification

#### 4.3.1. VUMAT subroutine for the modified J-C model validation

The modified J-C model was implemented into the Abaqus/Explicit software through the VUMAT subroutine to facilitate the dynamic sim­ ulations. As the VUMAT subroutine was called for FE analysis, we adopted the stress integration update algorithm based on the radial re­ turn method, as described in the Appendix. The strain rate of each element during plastic deformation can be obtained through the VUMAT subroutine, which cannot be directly extracted from the Abaqus/Explicit software. A cell model containing eight unique nodes was employed to validate the subroutine. Each node was subjected to various displace­ ment constraints, and four nodes on the upper surface were subjected to an upward unit displacement load, which could achieve the uniaxial tension stress state, as illustrated in Fig. 13.

Fig. 14 depicts the history of the stress-strain, strain rate, and stress state of the cell model under four different strain rates. It is noticeable that both the stress-strain curves plotted by the modified J-C model and those obtained by the VUMAT subroutine were consistent with the test data. The equivalent plastic strain rates that were extracted from the element with the maximum equivalent plastic strain through the VUMAT subroutine were approximately 0.1, 1, 10, and 100/s, respec­ tively, which also met the expected requirements. It is known that the stress state can be described by the combination of stress triaxiality and Lode parameter [27,28]. As can be observed in Fig. 14, the stress state of this cell model was completely approximated to uniaxial tension, in which the values of stress triaxiality and Lode parameter were expected to be theoretically equal to 1/3 and −1, respectively. Consequently, FE model for the cell model and VUMAT subroutine with the modified J-C model were confirmed to be accurate and effective, and these could be applied to high-speed stretch simulations.

Fig. 17. Effect of mesh size on force-displacement curves and equivalent plastic strain at a strain rate of 1/s.

#### 4.3.2. Uniaxial tension simulation under different strain rates

To further investigate the reliability of the modified J-C model, parallel simulations corresponding to the uniaxial tension tests were performed at strain rates of 0.1–100/s. To reduce the simulation cost, a half model was constructed in the thickness direction. In the simulation, two reference points were established at the midpoint of the right and left edges, which were coupled with all nodes in the clamp area of the lower and upper grips. A fixed constraint was applied to the left side and a displacement load was applied to the right side, as indicated in Fig. 15. Symmetry constraints were imposed on the neutral surface along the

## Page 9

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Fig. 18. Experimental and simulated force-displacement curves, surface strain distribution, and equivalent plastic strain rate history under different strain rates: (a) 0.1/s; (b) 1/s; (c) 10/s; (d) 100/s.

thickness direction. The FE model was meshed using C3D8R elements. Three different types of grids were meshed in the gauge area of the specimen to study the effect of element size, as illustrated in Fig. 16. Fig. 17 shows the simulated force-displacement curves under a strain rate of 1/s, as well as the history of the element with the maximum equivalent plastic strain. It was revealed that mesh size had little in­ fluence on the force-displacement curves and the equivalent plastic strain. To save computational time, a 0.2-mm fine mesh was selected in the large deformation gradient region, whereas a coarse mesh was used in the other regions.

yield criterion assumed in simulation. As illustrated by the solid blue lines with open markers in Fig. 18 (a)–(d), the equivalent plastic strain rate, which was extracted from an integration element with the maximum equivalent plastic strain, was initially equal to zero, then it increased and was maintained at approximately 0.1, 1, 10, and 100/s, respectively; finally, it increased rapidly. In the VUMAT subroutine, the equivalent plastic strain rate is the derivative of the equivalent plastic strain with respect to time. First, the material element that was subjected to stretching went through an elastic period, then began to deform uniformly after yielding, corresponding to the smooth phase of the strain rate curves. Thereafter, the occurrence of local instability led to a large plastic strain increment when the simulations approached the end, which contributed to the rapid increase in strain rate. In summary, the modified J-C model exhibited good accuracy; thus, it could be applied in the simulation of dynamic impact.

The experimental and simulated force-displacement curves at various strain rates are depicted in Fig. 18, demonstrating good con­ sistency. However, the fracture damage criterion was not considered in the VUMAT subroutine, resulting in the simulated force being higher than the experimental results before the occurrence of fracture. It is also worth noting that the experimental and simulated forces in Fig. 18 (d) exhibited a slight oscillation due to wave propagation and inertia effects. To minimize this oscillation, a low-pass filtering method via fast Fourier transform (FFT) was employed. Furthermore, the surface strain field (corresponding to a selected displacement) acquired via DIC and FE simulation under different strain rates are shown in Fig. 18. SDV1 in the VUMAT subroutine represents the equivalent plastic strain. A small deviation in the simulated surface strain field was noted with respect to the results extracted by DIC devices. This is attributed to the isotropic

## 5. Conclusions

In this study, uniaxial tension tests were performed under quasi- static (˙ε = 0.001/s) and dynamic (˙ε = 0.1 −100/s) loading condi­ tions. Based on this research and the results presented herein, the following conclusions can be drawn:

## Page 10

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

- The yield and tensile strengths of AA 6016-T6 had a weak positive

Writing – original draft. Ben Guan: Supervision, Resources, Funding acquisition, Writing – review & editing. Yong Zang: Visualization, Re­ sources, Supervision. Yuan Wang: Methodology, Formal analysis. Lei Mu: Investigation, Visualization, Writing – review & editing.

correlation with the strain rate. The flow behavior of AA 6016-T6 was slightly sensitive to strain rate at room temperature.

- The original J-C model could not accurately describe the stress-

strain relationship for AA 6016-T6 under different strain rates. Thus, a modified J-C model was developed by integrating the strain rate hardening coefficient with the strain rate. The pre­ diction accuracy of the modified J-C model was improved by 45.68% compared to the original J-C model.

- The modified J-C model was suitable for describing the defor­

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

mation behavior of the AA 6016-T6 under strain rates of 0.1–100/s.

Acknowledgements

These findings could contribute to research on the rate-dependent behavior of aluminum alloys, such as the numerical analysis of auto­ motive crashworthiness.

This work was supported by the National Natural Science Foundation of China (No. 51805024) and Scientific and Technological Innovation Foundation of Foshan, University of Science and Technology Beijing (USTB), China (No. BK20BE007).

CRediT authorship contribution statement

Zhe Jia: Conceptualization, Methodology, Software, Data curation,

Appendix. Stress integration algorithm

The deformation process of a material subjected to loading can be divided into two phases: the elastic and plastic phases. First, the material element is assumed to be in the elastic range and the current strain increment (Δε) is the elastic strain (Δεe) that is required at the beginning of the time increment (Δt). According to Hooke’s law, the elastic trial stress tensor (σtrial

t+Δt) can be expressed as follows:

σtrial

t+Δt = σt + C : Δε (A.1)

Subsequently, the yield function is presented to determine whether to yield:

(

)

εt, ˙εt

(A.2)

f trial

t+Δt = σtrial

t+Δt −σY

where, the equivalent trial stress (σtrial

t+Δt) can be represented by the stress deviator tensor of the trial stress (Strial).

t+Δt = 3 2Strial : Strial √

(A.3)

σtrial

If f trial

t+Δt < 0, elastic deformation occurs in the material. If f trial

t+Δt > 0, the material enters the plastic phase, and the equivalent plastic strain increment

p) can be explicitly obtained as follows:

(Δεp)and equivalent plastic strain rate (˙ε

Δεp = σtrial

t+Δt −σY 3G + H (A.4)

p = Δεp

Δt (A.5)

˙ε

where, G is the Lam´e constant and H denotes the plastic hardening at the beginning of the increment.

According to Eq. (7), H can be expressed as follows:

H = ∂σY

⎛

⎛

∂εp

⎞

⎛

⎞

⎞

⎛

⎞

⎞

p

p

⎛

(

)⎞

⎝˙ε

⎝˙ε

⎛

⎛

⎛

⎠+ C2ln 2

⎠

⎠ln

⎠

⎠+

⎜ ⎝λ(A(ε0 + εp)n) + (1 −λ)

⎜ ⎝Qs

(V0

)

p 0

p 0

−V0

Qsεp

⎝˙ε

p

˙ε

˙ε

⎜ ⎝λnA(ε0 + εp)n−1 + (1 −λ)(Qs −Q0)

⎟ ⎠

​ =

⎝1 +

⎝C0 + C1 ln

e

Qs

˙ε

p 0

(

)⎞

⎞

⎛

⎛

⎞

⎛

⎞

⎞

−V0

p

p

p

Qsεp

⎝˙ε

⎝˙ε

⎠1

d˙ε

⎟ ⎠

⎟ ⎠

⎝C0 + 2C1 ln

⎠+ 3C2ln 2

⎠

dεp (A.6)

−(Qs −Q0)e

p 0

p 0

p

˙ε

˙ε

˙ε

The stress and strain in the plastic phase are updated as follows:

t + Δεp (A.7)

εp

t+Δt = εp

t+Δt −3GΔεp Strial

σt+Δt = σtrial

(A.8)

σtrial

t+Δt

## Page 11

Z. Jia et al.

Materials Science & Engineering A 820 (2021) 141565

Data availability

The raw/processed data required to reproduce these findings cannot be shared at this time as the data also forms part of an ongoing study.

References

alloy, Mater. Des. 49 (2013) 386–391, https://doi.org/10.1016/j. matdes.2012.12.082. [15] S.A. Razavi, F. Ashrafizadeh, S. Fooladi, Prediction of age hardening parameters for

[1] G. Eichmueller, M. Meywerk, On computer simulation of components for

17-4PH stainless steel by artificial neural network and genetic algorithm, Mater. Sci. Eng., A 675 (2016) 147–152, https://doi.org/10.1016/j.msea.2016.08.049. [16] A. Powar, P. Date, Modeling of microstructure and mechanical properties of heat

automotive crashworthiness: validation and uncertainty quantification for simple load cases, Int. J. Crashworthiness 25 (2019) 263–275, https://doi.org/10.1080/ 13588265.2019.1582577. [2] L. Yang, H. Yang, H. Tan, P. Hu, X. Cheng, J. Lu, Impact test simulation and

treated components by using Artificial Neural Network, Mater. Sci. Eng., A 628 (2015) 89–97, https://doi.org/10.1016/j.msea.2015.01.044. [17] A. Sagai Francis Britto, R.E. Raj, M.C. Mabel, Prediction of shear and tensile

structural optimization of aluminum alloy A356.2 wheel hub, J. Phys. Conf. 1074 (2018), 012068, https://doi.org/10.1088/1742-6596/1074/1/012068. [3] P.S. Follansbee, U.F. Kocks, A constitutive description of the deformation of copper

strength of the diffusion bonded AA5083 and AA7075 aluminium alloy using ANN, Mater. Sci. Eng., A 692 (2017) 1–8, https://doi.org/10.1016/j.msea.2017.03.056. [18] R. Bobbili, V. Madhu, Constitutive modeling and fracture behavior of a biomedical

based on the use of the mechanical threshold stress as an internal state variable, Acta Metall. 36 (1988) 81–93, https://doi.org/10.1016/0001-6160(88)90030-2. [4] F.J. Zerilli, R.W. Armstrong, Dislocation-mechanics-based constitutive relations for

Ti–13Nb-13Zr alloy, Mater. Sci. Eng., A 700 (2017) 82–91, https://doi.org/ 10.1016/j.msea.2017.05.113. [19] J.C. Benedyk, Aluminum alloys for lightweight automotive structures, Mater., Des.

material dynamics calculations, J. Appl. Phys. 61 (1987) 1816–1825, https://doi. org/10.1063/1.338024. [5] H. Mecking, U.F. Kocks, Kinetics of flow and strain-hardening, Acta Metall. 29

Manuf. Lightweight Veh. 3 (2010) 79–113, https://doi.org/10.1533/ 9781845697822.1.79. [20] U.S. Lindholm, Some experiments with the split hopkinson pressure bar, J. Mech.

(1981) 1865–1875, https://doi.org/10.1016/0001-6160(81)90112-7. [6] G.R. Johnson, W.H. Cook, A constitutive model and data for metals subjected to

Phys. Solid. 12 (1964) 317–335, https://doi.org/10.1016/0022-5096(64)90028-6. [21] X. Yang, L.G. Hector, J. Wang, A combined theoretical/experimental approach for

large strains, high strain rates and high temperatures, 1983, pp. 541–547. Proceedings of the 7th International Symposium on Ballistics, The Netherlands. [7] A.S. Khan, S.J. Huang, Experimental and theoretical study of mechanical behavior

reducing ringing artifacts in low dynamic testing with servo-hydraulic load frames, Exp. Mech. 54 (2014) 775–789, https://doi.org/10.1007/s11340-014-9850-x. [22] R. Alturk, L.G. Hector, C. Matthew Enloe, F. Abu-Farha, T.W. Brown, Strain rate

of 1100 aluminum in the strain rate range 10-5-104s-1, Int. J. Plast. 8 (1992) 397–424, https://doi.org/10.1016/0749-6419(92)90057-J. [8] A.S. Khan, R.Q. Liang, Behaviors of three BCC metal over a wide range of strain

effect on tensile flow behavior and anisotropy of a medium-manganese TRIP steel, JOM (J. Occup. Med.) 70 (2018) 894–905, https://doi.org/10.1007/s11837-018- 2830-3. [23] H.J. Ma, L. Huang, Y. Tian, J.J. Li, Effects of strain rate on dynamic mechanical

rates and temperatures: experiments and modeling, Int. J. Plast. 15 (1999) 1089–1109, https://doi.org/10.1016/S0749-6419(99)00030-3. [9] C. Zener, J.H. Hollomon, Effect of strain rate upon plastic flow of steel, J. Appl.

behavior and microstructure evolution of 5A02-O aluminum alloy, Mater. Sci. Eng., A 606 (2014) 233–239, https://doi.org/10.1016/j.msea.2014.03.081. [24] B. Erice, C.C. Roth, D. Mohr, Stress-state and strain-rate dependent ductile fracture

Phys. 15 (1944) 22–32, https://doi.org/10.1063/1.1707363. [10] Y.H. Zhao, J. Sun, J.F. Li, Y.Q. Yan, P. Wang, A comparative study on Johnson-

Cook and modified Johnson-Cook constitutive material model to predict the dynamic behavior laser additive manufacturing FeCr alloy, J. Alloys Compd. 723 (2017) 179–187, https://doi.org/10.1016/j.jallcom.2017.06.251. [11] Z.T. Fu, W.Y. Yang, S.Q. Zeng, B.P. Guo, S.B. Hu, Identification of constitutive

of dual and complex phase steel, Mech. Mater. 116 (2018) 11–32, https://doi.org/ 10.1016/j.mechmat.2017.07.020. [25] H.W. Swift, Plastic instability under plane stress, J. Mech. Phys. Solid. 1 (1952)

1–18, https://doi.org/10.1016/0022-5096(52)90002-1. [26] E. Voce, The relationship between stress and strain for homogeneous deformation,

model parameters for nickel aluminum bronze in machining, Trans. Nonferrous Metals Soc. China 26 (2016) 1105–1111, https://doi.org/10.1016/s1003-6326 (16)64207-3. [12] J.Q. Tan, M. Zhan, S. Liu, T. Huang, J. Guo, H. Yang, A modified Johnson–Cook

J. Inst. Met. 74 (1948) 537–562. [27] H. Quach, J.J. Kim, D.T. Nguyen, Y.S. Kim, Uncoupled ductile fracture criterion

considering secondary void band behaviors for failure prediction in sheet metal forming, Int. J. Mech. Sci. 169 (2020) 105297, https://doi.org/10.1016/j. ijmecsci.2019.105297. [28] L. Mu, Y. Zang, Y. Wang, X.L. Li, P.M. Araujo Stemler, Phenomenological

model for tensile flow behaviors of 7050-T7451 aluminum alloy at high strain rates, Mater. Sci. Eng., A 631 (2015) 214–219, https://doi.org/10.1016/j. msea.2015.02.010. [13] Y. Xiao, Q. Tang, Y.M. Hu, J. Peng, W.J. Luo, Flow and fracture study for ZK60

uncoupled ductile fracture model considering different void deformation modes for sheet metal forming, Int. J. Mech. Sci. 141 (2018) 408–423, https://doi.org/ 10.1016/j.ijmecsci.2018.04.025.

alloy at dynamic strain rates and different loading states, Mater. Sci. Eng., A 724 (2018) 208–219, https://doi.org/10.1016/j.msea.2018.03.050. [14] N. Haghdadi, A. Zarei-Hanzaki, A.R. Khalesian, H.R. Abedi, Artificial neural

network modeling to predict the hot deformation behavior of an A356 aluminum