## Page 1

Atomistic study of grain-boundary segregation and grain-boundary diffusion in Al-Mg alloys

Journal Pre-proof

Atomistic study of grain-boundary segregation and grain-boundary diffusion in Al-Mg alloys

R.K. Koju, Y. Mishin

PII: S1359-6454(20)30826-0 DOI: https://doi.org/10.1016/j.actamat.2020.10.029 Reference: AM 16410

To appear in: Acta Materialia

Received date:

## 13 August 2020

Revised date:

## 28 September 2020

Accepted date:

## 12 October 2020

Please cite this article as: R.K. Koju, Y. Mishin, Atomistic study of grain-boundary seg- regation and grain-boundary diffusion in Al-Mg alloys, Acta Materialia (2020), doi: https://doi.org/10.1016/j.actamat.2020.10.029

This is a PDF ﬁle of an article that has undergone enhancements after acceptance, such as the addition of a cover page and metadata, and formatting for readability, but it is not yet the deﬁnitive version of record. This version will undergo additional copyediting, typesetting and review before it is published in its ﬁnal form, but we are providing this version to give early visibility of the article. Please note that, during the production process, errors may be discovered which could affect the content, and all legal disclaimers that apply to the journal pertain.

© 2020 Published by Elsevier Ltd on behalf of Acta Materialia Inc.

## Page 2



## Page 3

Atomistic study of grain-boundary segregation and

grain-boundary diﬀusion in Al-Mg alloys

R. K. Koju1 and Y. Mishin1

1Department of Physics and Astronomy, MSN 3F3,

George Mason University, Fairfax, Virginia 22030, USA

(Dated: October 19, 2020)

Mg grain boundary (GB) segregation and GB diﬀusion can impact the processing

and properties of Al-Mg alloys. Yet, Mg GB diﬀusion in Al has not been measured

experimentally or predicted by simulations. We apply atomistic computer simula-

tions to predict the amount and the free energy of Mg GB segregation, and the

impact of segregation on GB diﬀusion of both alloy components. At low tempera-

tures, Mg atoms segregated to a tilt GB form clusters with highly anisotropic shapes.

Mg diﬀuses in Al GBs slower than Al itself, and both components diﬀuse slowly in

comparison with Al GB self-diﬀusion. Thus, Mg segregation signiﬁcantly reduces

the rate of mass transport along GBs in Al-Mg alloys. The reduced atomic mobil-

ity can be responsible for the improved stability of the microstructure at elevated

temperatures.

Keywords: Atomistic modeling; Al-Mg alloys; grain boundary segregation; grain boundary

diﬀusion.

I. INTRODUCTION

Al-Mg alloys constitute an important class of lightweight structural materials that ﬁnd numerous automotive, marine and military applications [1]. Mg improves many mechanical properties of Al, such as tensile and fatigue strength, ductility, and weldability [1–4], while maintaining a high strength to weight ratio and a relatively low production cost. Progress in designing more advanced Al-Mg alloys requires further improvements in the fundamental knowledge of the Mg eﬀect on the microstructure and properties.

Previous experimental and modeling studies have shown that Mg segregates to Al grain boundaries (GBs), modifying their thermodynamic and kinetic properties [3–10]. Mg seg- regation was found to increase both the strength and ductility of Al, as well as thermal stability of the grains [3, 4, 8, 10]. The stability improvement is attributed to a combi- nation of the thermodynamic reduction in the GB free energy and the pinning of GBs by solute atoms due to the solute drag eﬀect. It should be emphasized that the solute drag process is controlled by diﬀusion of the solute atoms in the GB region [11–15]. Diﬀusion must be fast enough to move the segregation atmosphere along with the moving boundary. If diﬀusion is too slow and/or the GB motion too fast, the boundary breaks away from the

## Page 4

segregation atmosphere and the drag force abruptly drops [11, 14]. On the other hand, fast GB diﬀusion promotes coarsening of the microstructure by accelerating the mass transport of the alloy components. A detailed understanding of the GB diﬀusion process and its relationship with solute segregation is a prerequisite for rational design of Al-Mg alloys.

When the Al matrix is supersaturated with Mg, the excess Mg atoms diﬀuse toward and then along GBs and precipitate in the form of the Al3Mg2 phase and/or possibly other, metastable compounds [4, 16, 17]. Such precipitates usually have a detrimental eﬀect by causing, for example, corrosion cracking and other undesirable consequences [18]. The GB precipitation process depends on the level of GB segregation and the rate of Mg GB diﬀusion.

Surprisingly, while Al GB diﬀusion in Mg has been measured [19, 20], to the best of our knowledge, Mg GB diﬀusion coeﬃcients in Al or Al-Mg alloys have not been measured experimentally or predicted by simulations. The only paper known to us [21] contains highly indirect estimates of the triple product sδD (s being a segregation parameter, δ the GB width, and D the GB diﬀusion coeﬃcient)∗based on electromigration experiments in thin ﬁlms at one temperature. These measurements do not provide a complete or reliable quantitative information on Mg GB diﬀusion coeﬃcients.

In this paper, we report on detailed atomistic computer simulations of GB segregation and GB diﬀusion in the Al-Mg system, focusing on a particular Al-5.5at.%Mg composition relevant to industrial alloys. Two representative GBs were selected, a high-angle tilt GB composed of closely spaced structural units, and a low-angle twist GB composed of discrete dislocations. The latter case essentially probes the dislocation segregation eﬀect and the dislocation pipe diﬀusion. In addition to computing some of the key characteristics of Mg GB segregation over a range of temperatures, the simulations reveal some interesting features of the segregation, such as the formation of Mg clusters in the high-angle GB and the tendency of the clusters to have highly elongated shapes reminiscent of linear atomic chains. The diﬀusion coeﬃcients and Arrhenius parameters have been computed for GB diﬀusion of both Al and Mg, and are compared with Al GB self-diﬀusion as well as diﬀusion of both components in liquid alloys.

II. METHODOLOGY

Atomic interactions in the Al-Mg system were modeled using the Finnis-Sinclair potential developed by Mendelev et al. [23]. The potential provides an accurate description of the Al- rich part of the phase diagram and predicts the melting temperatures of Al and Mg to be 926 K [24] and 914 K [25], respectively, in good agreement with experimental data (934 and 922

∗The units of sδD were not given in [21], but it was later suggested [22], based on previous papers of these

authors, that they could be cm3 s−1.

## Page 5

K, respectively). The software package LAMMPS (Large-scale Atomic/Molecular Massively Parallel Simulator) [26] was utilized to conduct molecular statics, molecular dynamics (MD), and Monte Carlo (MC) simulations. Visualization and structural analysis were performed using the OVITO software [27].

The high-angle GB studied here was the symmetrical tilt Σ17(530)[001] GB with the misorientation angle of 61.93◦. The parameter Σ is the reciprocal density of coincident sites, [001] is the tilt axis, and (530) is the GB plane. This boundary was created by aligning the crystallographic plane (530) parallel to the x-y plane of the Cartesian coordinate system and rotating the upper half of the simulation block (z > 0) by 180◦about the z-axis. The low- angle GB was the Σ3601(001) twist boundary with the misorientation angle of 1.91◦. In this case, the GB plane is (001) and the two lattices are rotated relative to each other about the common [001] axis. The simulation blocks had approximately square cross-sections parallel to the GB plane. The block dimensions in the x, y and z directions were, respectively, 11.79×11.73×23.67 nm (1.97×105 atoms) for the high-angle GB and 24.27×24.27×48.56 nm (1.72 × 106 atoms) for the low-angle GB. Periodic boundary conditions were imposed in all three directions.

The initial GB structures were optimized by the γ-surface method [28–30]. In this method, one grain is translated relative to the other by small increments parallel to the GB plane. After each increment, the total energy is minimized with respect to local atomic displacements and rigid translations of the grains normal to the GB plane (but not parallel to it). The minimized GB energy is plotted as a function of the translation vector, producing a so-called γ-surface. The translation vector corresponding to the deepest energy minimum on the γ-surface is identiﬁed, and the total energy is further minimized by allowing arbitrary atomic displacements in all three directions staring from this translational state. The GB structure obtained is considered the closest approximation of the ground state of the boundary.

To create a thermodynamically equilibrium distribution of Mg atoms in the Al- 5.5at.%Mg alloy, the hybrid MC/MD algorithm [31] was implemented in the semi-grand canonical NPT ensemble (ﬁxed total number of atoms N, ﬁxed temperature T, and zero pressure P). Every MC step was followed by 250 MD steps with the integration time step of 2 fs. The imposed chemical potential diﬀerence between Al and Mg was adjusted to produce the desired chemical composition inside the grains. The simulation temperature varied between 350 K and 926 K.

GB diﬀusion was studied by NPT MD simulations in the temperature range from 400 K to 926 K using the GBs pre-equilibrated by the MC/MD procedure. During the MD runs, the GB position could slightly vary due to thermal ﬂuctuations. To account for such variations, the instantaneous GB position was tracked by ﬁnding the peak of the potential energy (averaged over thin layers parallel to the GB plane) as a function the z coordinate normal to the boundary. The GB position was identiﬁed with the center of the peak, while

## Page 6

the GB width δ was estimated from the peak width. Based on these estimates, the GB core region was deﬁned as the layer centered at the peak and having the width of δ = 1 nm for the high-angle GB and δ = 1.5 nm for the low-angle GB. The mean-square displacements, ⟨x2⟩ and ⟨y2⟩, of both Al and Mg atoms parallel to the GB plane were computed as functions of time. The calculations extended over a time period ∆t ranging from 0.03 ns to 120 ns, depending on the temperature. The GB diﬀusion coeﬃcients of both species were extracted from the Einstein relations Dx = ⟨x2⟩/2∆t and Dy = ⟨y2⟩/2∆t, respectively. For comparison, similar calculations here performed for Al self-diﬀusion in both GBs. In this case, the pure Al boundary was equilibrated by a 2 ns MD run before computing the mean-square displacements. For the low-angle GB, the symmetry dictates that Dx and Dy must be equal. Accordingly, the diﬀusion coeﬃcients reported for this boundary were averaged over both directions.

For further comparison, the same methodology was applied to compute the diﬀusion coeﬃcients of Al and Mg in the liquid Al-5.5at.%Mg alloy at temperatures close to the solid-liquid coexistence (solidus) line. The simulation block had the dimensions of 11.73 ×

### 11.73 × 11.73 nm (∼105 atoms) and was equilibrated by an MD run for a few ns prior to

diﬀusion calculations.

III. RESULTS AND ANALYSIS

A. Grain boundary structures and energies

The excess energy of the equilibrated high-angle Σ17 GB was found to be 488 mJ m−2. The 0 K structure of this boundary consists of identical kite-shape structural units arranged in a zigzag array as shown in Fig. 1a. The rows of these structural units running parallel to the tilt axis (normal to the page) can be interpreted as an array of closely spaced edge dislocations forming the GB core. An identical zigzag arrangement of the kite-shape units in this GB was earlier found in Cu [15, 32–34] and Ni [35], suggesting that this atomic structure is common to FCC metals.

The low-angle Σ3601 GB has a smaller energy of 127 mJ m−2 and consists of a square network of discrete dislocations (Fig. 1b). As expected from the dislocation theory of GBs [36], the dislocation lines are parallel to the ⟨110⟩directions and have the Burgers vectors of b = 1

## 2 ⟨110⟩. Furthermore, the Frank formula [36] predicts that the distance between

parallel GB dislocations in the network must be approximately |b|/θ, where θ is the twist angle. Examination of the GB structure reveals that this prediction is indeed followed very closely.

## Page 7

B. Grain boundary segregation

Mg was found to segregate to both GBs at all temperatures studied. The images in Fig. 2 illustrate the equilibrium distributions of the Mg atoms along with the atomic disorder of the GB structures at the temperature of 700 K.

Equilibrium segregation proﬁles were computed by averaging the atomic fraction of Mg over thin layers parallel to the GB on either side of its current position. The composition proﬁles displayed in Fig. 3 were averaged over multiple snapshots during the MD/MC simulations after thermodynamic equilibration. The following features of the segregation proﬁles are noted:

- Mg segregates to the high-angle GB much stronger than to the low-angle GB.

- The height of the segregation peak increases with decreasing temperature, reaching

about 21 at.%Mg in the high-angle GB and about 7 at.%Mg in the low-angle GB at the lowest temperature tested.

- At high temperatures approaching the melting point of the alloy (> 850 K), the

segregation proﬁle of the high-angle GB signiﬁcantly broadens, suggesting that the boundary undergoes a premelting transformation.

At temperatures between 860 and 870 K, the premelted high-angle GB was observed to extend across the entire simulation block, transforming it into the bulk liquid phase. Based on this observation, the solidus temperature of the alloy was estimated to be 865 ± 5 K. This estimate compares well with the equilibrium phase diagram obtained by independent calculations in [23]. The low-angle GB did not premelt and could be readily overheated above the solidus temperature, keeping the dislocation network intact albeit with highly disordered dislocation cores.

The amount of segregation was quantiﬁed by computing the excess number of Mg atoms per unit GB area at a ﬁxed total number of atoms:

[NMg] = NMg −N N ′

Mg N ′ . (1)

Mg are the numbers of Mg atoms in two regions with and without the GB, respectively, and N and N ′ are the total numbers of Al and Mg atoms in the respective regions. These regions were chosen to have the same cross-sectional area parallel to the GB, and the excess [NMg] was normalized by this area. Accordingly, the units of [NMg] reported here are the number of excess Mg atoms per nanometer squared. The average value and standard deviation of [NMg] were obtained by averaging over multiple snapshots generated during the MC/MD simulations. Fig. 4 shows the amount of Mg segregation as a function of temperature. As expected from the segregation proﬁles (cf. Fig. 3), [NMg] decreases with

Here, NMg and N ′

## Page 8

increasing temperature and is much higher for the high-angle GB than for the low-angle GB.

An alternative measure of the Mg segregation is the atomic fraction cGB of Mg atoms in the GB computed by averaging over a layer of the Gaussian width centered at the concentration peak (cf. Fig. 3). The GB concentrations obtained are expected to follow the modiﬁed Langmuir-McLean segregation isotherm [37]

= c

## 1 −c exp





cGB α −cGB

−Fs

. (2)

kT

Here, c is the alloy composition (atomic fraction of Mg), k is Boltzmann’s constant, Fs is the segregation free energy per atom, and α is the fraction of GB sites ﬁlled by Mg atoms when the segregation is fully saturated. Fs represents the diﬀerence between the free energies of Mg atoms inside the GB and in the grain interiors. For both GBs, the temperature dependence of cGB could be ﬁtted by equation (2) reasonably well, see Fig. 5, with the values of Fs and α listed in Table I. For the low-angle GB, the quality of ﬁt is somewhat lower because cGB is signiﬁcantly closer to c. The negative values of Fs indicate that the interaction between the Mg atoms and the GBs is attractive. The absolute values of Fs are also meaningful and consistent with previous reports. For example, Mg segregation energies in Al Σ5 [001] tilt and twist GBs were found to be −0.50 eV and −0.20 eV, respectively [6]. A more recent ﬁrst-principles study of the Al Σ5 [001] tilt boundary reports the Mg segregation energy of −0.3 eV [38]. For the Al Σ11 [311] tilt GB, ﬁrst- principles calculations predict the Mg segregation energies of −0.02 eV, −0.070 eV and −0.185 eV for three diﬀerent GB sites [7]. It should be noted that the calculations in [6] utilized a diﬀerent interatomic potential, and that the values reported in the literature represent the segregation energy, not free energy. The free energy obtained here additionally includes the eﬀects of the vibrational and conﬁgurational entropies. Furthermore, GB structures typically exhibit a diverse set of atomic environments, and thus a wide spectrum of segregation energies. The values of Fs reported in Table I should be interpreted as representative (eﬀective) values. The saturation parameter α is understood as the fraction of the GB sites with the largest magnitude of Fs. Given these uncertainties, we consider our results to be in reasonable agreement with the literature and consistent with the physical meaning of segregation parameters.

A peculiar segregation feature was found in the high-angle GB. While most of the Mg atoms were distributed in the GB in a random manner, a tendency to form Mg clusters was observed, especially at low temperatures. Cluster analysis was performed on statically relaxed snapshots using the OVITO software [27]. An example of clusters is shown in Fig. 6. To reveal the clustering eﬀect more clearly, only clusters containing 10 or more atoms are visualized. Figure 7a shows the cluster size distribution at diﬀerent temperatures (size being deﬁned as the number of atoms in the cluster). Only clusters containing 6 or more atoms are included in the distribution. Since such clusters constitute a tiny fraction of the

## Page 9

entire cluster population in the GB, their contribution would be nearly invisible if smaller clusters were included in the distribution. At most temperatures, it was not unusual to see clusters containing 10 or more atoms. In fact, even clusters containing 30 to 40 atoms were occasionally seen at low temperatures. It should be emphasized that the clusters discussed here are not a static feature of the GB structure. Instead, they behave as dynamic objects that randomly form and dissolve during MD simulations, constantly changing their size, shape and location by exchanging Mg atoms with each other and with the bulk solution. The clustering of segregated atoms is a clear sign of attractive solute-solute interactions inside the GB core.

It should also be noted that the clusters shapes are signiﬁcantly elongated along the tilt axis. This elongation was quantiﬁed by the eccentricity parameter

s

ly

2

lz

2

## 1 −1

−1

e =

, (3)

lx

lx

where lx represents the cluster dimension along the tilt direction, and ly and lz are the respective dimensions in the two perpendicular directions. The eccentricity was calculated only when the dimension along the tilt axis was longer than in the perpendicular directions, and was assigned a zero value otherwise. As evident from Fig. 7b, the cluster elongation tends to increase (larger e) with the cluster size and decrease with temperature. Large clusters containing 20 or more atoms looked almost like linear chains.

C. Grain boundary diﬀusion

Figure 8 shows representative ⟨x2⟩versus time plots whose slopes were used for comput- ing the GB diﬀusion coeﬃcients. The plots are fairly linear as expected from the Einstein relation. The slopes of the plots indicate that Al GB self-diﬀusion is faster than Al GB diﬀusion in the alloy, which in turn is faster than Mg GB diﬀusion in the alloy. For the high-angle GB, this trend holds at all temperatures studied here. In the low-angle GB, Al and Mg diﬀuse at approximately the same rate, and both are slower in comparison with Al self-diﬀusion.

The results of the diﬀusion calculations are summarized in the Arrhenius diagram, log D versus 1/T, shown in Fig. 9. For the high-angle GB, the diﬀusion coeﬃcients are reported separately for both directions, parallel and perpendicular to the tilt axis. Diﬀusion in the high-angle GB is several orders of magnitude faster than diﬀusion in the low-angle GB at all temperatures. This behavior is typical for metallic systems as reviewed in [39–41]. The diﬀusion coeﬃcients closely follow the Arrhenius relation





−E

D = D0 exp

(4)

kT

## Page 10

at all temperatures below the solidus temperature. Note that Mg segregation reduces or even eliminates the diﬀusion anisotropy in the high-angle GB. In pure Al, diﬀusion along the tilt axis is faster than in the direction normal to the tilt axis. This trend is general and was observed in both experiments and previous simulations, for example in Cu and Cu-Ag alloys [29, 32, 42, 43]. In the Al-Mg alloy, the anisotropy of Al GB diﬀusion is signiﬁcantly smaller in comparison with that of self-diﬀusion in pure Al. Furthermore, GB diﬀusion of Mg is practically independent of the direction.

Table II summarizes the activation energies E and pre-exponential factors D0 obtained by ﬁtting Eq.(4) to the simulation data. For the low-angle GB, the diﬀusivity follows the Arrhenius relation even above the solidus temperature, which allowed us to include one extra point (900 K) into the ﬁt. Note that the activation energies follow the trend EAl-Al < EAl-Alloy < EMg-Alloy, suggesting that the observed retardation of GB diﬀusion by Mg segregation is primarily caused by increase in the activation energy. This is also evident from the converging behavior of the Arrhenius lines in Fig. 8, leading to very similar diﬀusion coeﬃcients of Al and Mg close to the melting point.

In pure Al, the self-diﬀusivity in the high-angle GB was also computed at two additional temperatures (900 and 914 K) lying above the alloy solidus temperature but below the Al melting point (926 K). At these temperatures, the boundary develops a highly disordered atomic structure similar to a liquid layer. Accordingly, the GB diﬀusion coeﬃcient shows a signiﬁcant upward deviation from the Arrhenius behavior and approaches the self-diﬀusion coeﬃcient in liquid Al (see inset in Fig. 8). A similar behavior was previously observed in the same Σ17 GB in Cu [32]. It is interesting to note that Al diﬀuses in the liquid alloy somewhat slower than in pure Al, and Mg diﬀused even slower. This trend mimics the similar behavior of GB diﬀusion, suggesting that the underlying cause is the nature of atomic interactions in the Al-Mg system rather than details of the GB structures.

IV. DISCUSSION

Atomistic simulations of GB structure, solute segregation and GB diﬀusion are computa- tionally expensive and have only been preformed for a small number of GBs in a few binary systems. Systematic investigations covering a wide range of temperatures all the way to the melting point are especially demanding. For this reason, only two GBs have been studied in the present work. As such, we selected two boundaries belonging to very diﬀerent classes: a low-angle GB, which essentially represents a dislocation network, and a high-angle GB with a structurally homogeneous core. Although each boundary is characterized by speciﬁc set of crystallographic parameters, many of the conclusions of this work are generic and should be valid for all low-angle and all high-angle GBs, respectively. In particular, the fact that diﬀusion in the low-angle GB is slower and is characterized by a larger activation energy in comparison with the high-angle GB, is consistent with the existing body of experimental

## Page 11

data for many other alloy systems [39]. The retardation of Al diﬀusion by the presence of Mg atoms was found in both low-angle and high-angle GBs, as well as in the bulk liquid phase, which strongly suggests that this is a generic eﬀect. It should also be noted that at most temperatures studied in this work, the high-angle GB was found to be structurally disordered. In fact, at high enough temperatures it becomes a liquid-like layer. Under such conditions, the speciﬁc bicrystallography of this boundary is unimportant and it can be considered a “generic” high-angle GB.

There are several ﬁndings in this paper whose explanation requires furthers research. One of them is the observation of the strongly elongated Mg clusters (atomic chains) in the high-angle GB. We hypothesize that such clusters, as well as other possible chemical heterogeneities in segregated Al GBs, can serve as precursors of Al-Mg intermetallic com- pounds during their nucleation in oversaturated alloys. The clustering trend also suggests that the GB solution has a miscibility gap. While this line of inquiry was not pursued in this work, it seems quite possible that Al-Mg GBs can exhibit 2D phases and phase trans- formations among them [14, 44]. Furthermore, it is likely that the Mg clusters act as traps for diﬀusion of Mg atoms, vacancies and interstitials. This would explain the relatively show GB diﬀusion rate of Mg. However, further work is required to better understand the underlying atomic mechanisms.

Although the GB diﬀusivities reported here cannot be compared with experiments, the Mg GB segregation in Al has been studied by several experimental techniques, including atom probe tomography (APT). The experiments show that Mg strongly segregates to Al GBs in most cases [3–10]. However, deviation from this trend were also reported in the literature. For example, recent APT studies of Mg distribution after severe plastic deformation [45, 46] revealed Mg-depleted zones near GBs. These zones are explained [45] by inhomogeneous nature of the deformation process, namely, by the interaction of Mg atoms with moving dislocations in micro-deformation bands in the deformed microstructure. This highly non-equilibrium eﬀect does not contradict the observation of equilibrium Mg segregation in this work as well as in previous reports.

On the simulation side, Mg GB segregation in nanocrystalline Al-Mg was recently studied by the lattice Monte Carlo (LMC) method [3]. This method is diﬀerent from the potential- based oﬀ-lattice Monte Carlo simulations reported in this paper. In LMC simulations, the lattice remains rigid and the interaction parameters are ﬁtted to experimental information within the regular solution approximation. GBs are deﬁned as regions with modiﬁed values of the interaction parameters. Despite these diﬀerences, the LMC results are consistent with our work. For example, the segregation isotherm at 200°C and the alloy composition of about 5 at.%Mg (Figure 7a in [3]) predicts GB concentration of about 30 at.%Mg. Our simulations give the concentration of about 22 at.%Mg at 350 K (Fig. 3a). Furthermore, the interaction of Mg atoms with GBs was recently studied by ﬁrst-principles calculations [38] using the Σ5 (201)[001] symmetrical tilt boundary as a model. The calculations conﬁrm

## Page 12

a negative segregation energy of Mg driving GB segregation. At the temperature of 550 K, the peak Mg concentration in this boundary was found to be about 32 at.%Mg. Thus, calculations by diﬀerent methods for diﬀerent high-angle GBs in Al predict the segregation levels of Mg consistent with the present work. This agreement is reassuring and suggests that the results reported here reﬂect the generic nature of the Mg interaction with Al GBs.

V. CONCLUSIONS

We have studied GB segregation and GB diﬀusion in the Al-Mg system by atomistic computer simulations combining MD and MC methods. A typical Al-5.5at.%Mg alloy and two representative (high-angle and low-angle) GBs were chosen as models. The conclusions can be summarized as follows:

- In agreement with previous reports, Mg strongly segregates to high-angle GBs and,

to a lesser extent, to low-angle GBs composed of dislocations. At low temperatures, such as 350 K, the local chemical composition in GBs can exceed 20 at.%Mg.

- The amount of GB segregation increases with decreasing temperature. The eﬀective

free energy of GB segregation is estimated to be about −0.28 eV/atom for the high- angle GB studied here and much smaller (∼−0.01 eV/atom) for the low-angle GB.

- Distribution of the segregated Mg atoms over a GB is highly non-uniform. In the

high-angle tilt GB, the Mg atoms tend to form clusters containing 10 to 30 atoms, especially at low temperatures. Such clusters are elongated parallel to the tilt axis and are similar to linear atomic chains.

- At high temperatures approaching the solidus line, the high-angle GB studied here

exhibits a premelting behavior by developing a highly disordered, liquid-like structure. By contrast, the low-angle GB does not premelt and can be overheated past the solidus line. While the individual dislocations do become disordered, the dislocation network itself remains intact, demonstrating an extraordinary thermal stability.

- Mg segregation strongly aﬀects the rate of GB diﬀusion in Al-Mg alloys. Mg GB

diﬀusion is slower than Al GB self-diﬀusion in pure Al. Furthermore, Mg segrega- tion slows down the GB diﬀusion of Al itself. This diﬀusion retardation could be responsible for the microstructure stability in Al-Mg alloys.

- The diﬀusion retardation eﬀect caused by the Mg segregation is primarily due to the

signiﬁcant (about a factor of two) increase in the activation energy of GB diﬀusion (Table II).

- Mg segregation reduces the anisotropy of GB diﬀusion.

## Page 13

- Mg diﬀusion in high-angle GBs is several orders of magnitude faster than diﬀusion in

low-angle GBs at the same temperature.

In the absence of experimental data, the GB diﬀusion coeﬃcients obtained in this work can provide useful reference information for further investigations of Al-Mg alloys. GB diﬀusion coeﬃcients appear as input material parameters in many models describing processes such precipitation aging, solute drag, and micro-creep to name a few.

Acknowledgement: R. K. K. and Y. M. were supported by the National Science Foundation, Division of Materials Research, under Award No.1708314.

[1] I. Polmear, D. StJohn, J. F. Nie and M. Qian, Light alloys - Metallurgy of the Light Metals

(Butterworth-Heinemann, Oxford, UK, 2017), 5th edition.

[2] S. Lathabai and P. G. Lloyd, The eﬀect of scandium on the microstructure, mechanical

properties and weldability of a cast Al–Mg alloy, Acta Mater. 50, 4275 – 4292 (2002).

[3] S. P. Pun, W. Wang, A. Khalajhedayati, J. D. Schuler, J. R. Trelewicz and T. J. Rupert,

Nanocrystalline Al-Mg with extreme strength due to grain boundary doping, Mater. Sci. Eng.

A 696, 400–406 (2017).

[4] A. Devaraj, W. Wang, R. Verumi, L. Kovarik, X. Jiang, M. Bowden, J. R. Trelewicz, S. Math-

audhu and A. Rohatgi, Grain boundary segregation and intermetallic precipitation in coars-

ening resistant nanocrystalline aluminum alloys, Acta Mater. 165, 698–708 (2019).

[5] J. Guillot, N. Valle, E. Maitre, S. Verdier and H. N. Migeon, Investigation on the magnesium

segregation in low-magnesium aluminium alloys, Surface and Interface Analysis 42, 735–738

(2010).

[6] X. Y. Liu and J. B. Adams, Grain-boundary segregation in Al-10%Mg alloys at hot working

temperatures, Acta Mater. 46, 3467–3476 (1998).

[7] X. Liu, X. Wang, J. Wang and H. Zhang, First-principles investigation of Mg segregation at

Σ = 11(113) grain boundaries in Al, J. Phys.: Condens. Matter 17, 4301–4308 (2005).

[8] B. H. Lee, S. H. Kim, J. H. park, H. W. Kim and J. C. Lee, Role of Mg in simultaneously

improving the strength and ductility of Al–Mg alloys, Mater. Sci. Eng. A 657, 115–122 (2016).

[9] M. J. Rahman, H. S. Zurob and J. J. Hoyt, Molecular dynamics study of solute pinning eﬀects

on grain boundary migration in the aluminum magnesium alloy system, Metall. Mater. Trans.

A 47, 1889–1897 (2016).

[10] A. Kazemi and S. Yang, Atomistic study of the eﬀect of mangesium dopants on the strength

of nanocrystalline aluminum, JOM 71, 1209–1214 (2019).

[11] J. W. Cahn, The impurity-drag eﬀect in grain boundary motion, Acta Metall. 10, 789–798

(1962).

## Page 14

[12] K. L¨ucke and H. P. St¨uwe, On the theory of grain boundary motion, in Recovery and Re-

crystallization of Metals, edited by L. Himmel, pages 171–210 (Interscience Publishers, New

York, 1963).

[13] K. L¨ucke and H. P. St¨uwe, On the theory of impurity controlled grain boundary motion, Acta

Metall. 19, 1087–1099 (1971).

[14] Y. Mishin, Solute drag and dynamic phase transformations in moving grain boundaries, Acta

Mater. 179, 383–395 (2019).

[15] R. Koju and Y. Mishin, Direct atomistic modeling of solute drag by moving grain boundaries,

Acta Mater. 198, 111–120 (2020).

[16] N. Birbilis and R. G. Buchheit, Electrochemical characteristics of intermetallic phases in

aluminum alloys: An experimental survey and discussion, Journal of The Electrochemical

Society 152, B140–B151 (2005).

[17] J. Yan, N. Heckman, L. Velasco and A. M. Hodge, Improve sensitization and corrosion

resistance of an Al-Mg alloy by optimization of grain boundaries, Scientiﬁc Reports 6, 26870

EP (2016).

[18] J. L. Searles, P. I. Gouma and R. G. Buchheit, Stress corrosion cracking of sensitized AA5083

(Al-4.5Mg-1.0Mn), Metall. Mater. Trans. A 32, 2859–2867 (2001).

[19] S. K. Das, N. Brodusch, R. Gauvin and I. H. Jung, Grain boundary diﬀusion of Al in Mg,

Scripta Mater. 80, 41–44 (2014).

[20] W. Zhong, M. S. Hooshamand, M. Ghazisaeidi, W. Windl and J. C. Zhao, An integrated

experimental and computational study of diﬀusion and atomic mobility of the aluminum-

magnesium system, Acta Mater. 189, 214–231 (2020).

[21] A. Gangulee and F. M. d´Heurle, Mass transport during electromigration in aluminum-

magnesium thin ﬁlms, Thin Solid Films 25, 317–325 (1975).

[22] I. Kaur, W. Gust and L. Kozma, Handbook of Grain and Interphase Boundary Diﬀusion Data

(Ziegler, Stuttgart, 1989).

[23] M. I. Mendelev, M. Asta, M. J. Rahman and J. J. Hoyt, Development of interatomic potentials

appropriate for simulation of solid–liquid interface properties in Al–Mg alloys, Philos. Mag.

89, 3269–3285 (2009).

[24] M. I. Mendelev, M. J. Kramer, C. A. Becker and M. Asta, Analysis of semi-empirical in-

teratomic potentials appropriate for simulations of crystalline and liquid Al and Cu, Philos.

Mag. 68, 1723–1750 (2008).

[25] D. Y. Sun, M. I. Mendelev, C. A. Becker, K. Kudin, T. Haxhimali, M. Asta, J. J. Hoyt,

A. Karma and D. J. Srolovitz, Crystal-melt interfacial free energies in hcp metals: A molecular

dynamics study of Mg, Phys. Rev. B 73, 024116 (2006).

[26] S. Plimpton, Fast parallel algorithms for short-range molecular-dynamics, J. Comput. Phys.

117, 1–19 (1995).

[27] A. Stukowski, Visualization and analysis of atomistic simulation data with OVITO – the

## Page 15

open visualization tool, Model. Simul. Mater. Sci. Eng 18, 015012 (2010).

[28] Y. Mishin and D. Farkas, Atomistic simulation of [001] symmetrical tilt grain boundaries in

NiAl, Philos. Mag. A 78, 29–56 (1998).

[29] A. Suzuki and Y. Mishin, Atomistic modeling of point defects and diﬀusion in copper grain

boundaries, Interface Science 11, 131–148 (2003).

[30] A. Suzuki and Y. Mishin, Interaction of point defects with grain boundaries in fcc metals,

Interface Science 11, 425–437 (2003).

[31] B. Sadigh, P. Erhart, A. Stukowski, A. Caro, E. Martinez and L. Zepeda-Ruiz, Scalable

parallel Monte Carlo algorithm for atomistic simulations of precipitation in alloys, Phys.

Rev. B 85, 184203 (2012).

[32] A. Suzuki and Y. Mishin, Atomic mechanisms of grain boundary diﬀusion: Low versus high

temperatures, J. Mater. Sci. 40, 3155–3161 (2005).

[33] J. W. Cahn, Y. Mishin and A. Suzuki, Coupling grain boundary motion to shear deformation,

Acta Mater. 54, 4953–4975 (2006).

[34] R. K. Koju and Y. Mishin, Relationship between grain boundary segregation and grain

boundary diﬀusion in Cu-Ag alloys, Phys. Rev. Materials 4, 073403 (2020).

[35] H. Sun and C. V. Singh, Temperature dependence of grain boundary excess free volume,

Scripta Mater. 178, 71–76 (2020).

[36] J. P. Hirth and J. Lothe, Theory of Dislocations (Wiley, New York, 1982), 2nd edition.

[37] D. McLean, Grain Boundaries in Metals (Clarendon Press, Oxford, 1957).

[38] M. V. Petrik, A. R. Kuznetsov, N. A. Enikeev, Y. N. Gornostyrev and R. Z. Valiev, Pe-

culiarities of interactions of alloying elements with grain boundaries and the formation of

segregations in Al–Mg and Al–Zn alloys, Physics of Metals and Metallography 119, 607–612

(2018).

[39] I. Kaur, Y. Mishin and W. Gust, Fundamentals of Grain and Interphase Boundary Diﬀusion

(Wiley, Chichester, West Sussex, 1995).

[40] Y. Mishin, C. Herzig, J. Bernardini and W. Gust, Grain boundary diﬀusion: fundamentals

to recent developments, Int. Mater. Reviews 42, 155 (1997).

[41] Y. Mishin and C. Herzig, Grain boundary diﬀusion: recent progress and future research,

Mater. Sci. Eng. A 260, 55–71 (1999).

[42] T. Frolov, S. V. Divinski, M. Asta and Y. Mishin, Eﬀect of interface phase transformations

on diﬀusion and segregation in high-angle grain boundaries, Phys. Rev. Lett. 110, 255502

(2013).

[43] S. V. Divinski, H. Edelhoﬀand S. Prokofjev, Diﬀusion and segregation of silver in copper Σ5

(310) grain boundary, Phys. Rev. B 85, 144104 (2012).

[44] T. Frolov and Y. Mishin, Phases, phase equilibria, and phase rules in low-dimensional systems,

J. Chem. Phys. 143, 044706 (2015).

[45] J. Xue, S. Jin, X. An, X. Liao, J. Li and G. Sha, Understanding formation of Mg-depletion

## Page 16

zones in Al-Mg alloys under high pressure torsion, Journal of Materials Science & Technology

35, 858–864 (2019).

[46] X. Sauvage, A. Duchaussoy and G. Zaher, Strain induced segregations in severely deformed

materials, Materials Transactions 60, 1151–1158 (2019).

## Page 17

| Grain boundary | F (eV) s | α | R2 |
| --- | --- | --- | --- |
| Σ17(530)[001] tilt | 0.281 0.004 − ± | 0.166 0.001 ± | 98.39% |
| Σ3601(001) twist | 0.014 0.001 − ± | 0.891 0.021 ± | 93.88% |

Table I: Segregation free energy and the fraction of available segregation sites extracted from the

simulation results. The last column reports the R2 coeﬃcient of determination characterizing the

qualify of ﬁt by the Langmuir-McLean model in Eq.(2).

Direction Al in pure Al Al in alloy Mg in alloy

Σ17(530)[001] GB

E (eV) ∥tilt axis

### 0.73 ± 0.02

### 1.22 ± 0.05

### 1.52 ± 0.08

⊥tilt axis

### 0.83 ± 0.01

### 1.27 ± 0.03

### 1.54 ± 0.06

 



× 10−6  



× 10−3  

D0 (m2/s) ∥tilt axis

3.33+1.23 −0.90

2.60+3.45 −1.48

8.48+21.26 −6.06

 



× 10−5  



× 10−3  

1.57+0.34 −0.28

5.38+3.60 −2.16

1.12+1.99 −0.72

⊥tilt axis

Σ3601(001) GB

E (eV) ⊥twist axis

### 0.66 ± 0.04

### 1.16 ± 0.09

### 1.18 ± 0.06

 



× 10−8  



× 10−5  

D0 (m2/s) ⊥twist axis

1.33+0.93 −0.55

1.27+3.56 −0.94

1.47+2.08 −0.86

Table II: The activation energy E and pre-exponential factor D0 for GB diﬀusion in pure Al and

## Page 18

(a)

(b)

Figure 1: Structures of the GBs studied in this work. (a) Symmetrical tilt Σ17(530)[001] GB

composed of kite-shape structural units. The structure is projected along the [001] tilt axis normal

to the page. The GB plane is horizontal. The open and ﬁlled circles represent atoms located in

alternating (002) planes parallel to the page. The structural units are outlined by dotted lines.

(b) Top view of the Σ3601(001) twist GB composed of 1

## 2 ⟨110⟩edge dislocations. The {001} GB

plane is parallel to the page. The dislocations are visualized by the bond-order analysis using

OVITO [27]. The perfect-lattice atoms are removed for clarity.

## Page 19

(a)

(b)

Figure 2: GB structure at the temperature of 700 K. (a) Symmetrical tilt Σ17(530)[001] GB.

(b) Σ3601(001) twist GB. The grain orientations are the same as in Figure 1. The green color

represents the most distorted Al atoms with the centrosymmetry parameter above a threshold

value. The red color represents Mg atoms. The images have been generated using OVITO [27].

## Page 20

22.5

20.0

17.5

Mg (at.%)

15.0

12.5

10.0

7.5

5.0

2.5

−40 −20 0 20 40 Distance normal to the grain bo ndary (Å)

(a)

|  | 8 |  |
| --- | --- | --- |
| at.%) | 7 6 |  |
|  | 5 4 |  |

400 K 700 K 800 K

−60 −40 −20 0 20 40 60 Distance normal to the grain boundar  (Å)

(b)

Figure 3: Mg segregation proﬁles in (a) Σ17(530)[001] tilt GB and (b) Σ3601(001) twist GB at

several temperatures. The alloy composition is Al-5.5at.%Mg.

## Page 21

7.5

7.0

Segregation [NMg] (nm−2)

6.5

6.0

5.5

5.0

4.5

4.0

3.5

3.0

2.5

300 400 500 600 700 800 900

Temperature (K)

(a)

1.8

Segregation [NMg] (nm−2)

1.6

1.4

1.2

1.0

0.8

0.6

0.4

0.2

0.0

400 500 600 700 800 900

Temperature (K)

(b)

Figure 4: Mg segregation in the Al-5.5at.%Mg alloy as a function of temperature for the (a)

Σ17(530)[001] tilt GB and (b) Σ3601(001) GB. The error bars represent one standard deviation

from averaging over multiple snapshots.

## Page 22

GB concentration (at.%Mg)

400 500 600 700 800 T (K)

(a)

7.2

GB concentration (at.%Mg)

7.0

6.8

6.6

6.4

6.2

6.0

5.8

5.6

400 500 600 700 800 900 T (K)

(b)

Figure 5: Mg atomic fraction in the (a) Σ17(530)[001] tilt GB and (b) Σ3601(001) GB as a function

of temperature. The points represent simulation results while the curves were obtained by ﬁtting

the Langmuir-McLean model in Eq.(2).

## Page 23

Figure 6: Mg clusters in the Σ17(530)[001] tilt GB at 400 K. The GB plane is parallel to the page.

Only clusters containing 10 or more atoms are shown for clarity.

## Page 24

350 K 450 K 600 K 650 K 750 K 850 K

Frequency

6 8 10 12 14 16 18 20 22 24

Cluster size (Number of atoms)

(a)

0.95

0.90

0.85

Eccentricity

0.80

0.75

350 K 400 K 450 K 500 K

0.70

0.65

0.60

6 8 10 12 14 16 18 20 22 24

Cluster size (Number of atoms)

(b)

Figure 7: Size and shape of Mg clusters in the Σ17(530)[001] tilt GB at selected temperatures. (a)

Size distribution. The vertical axis gives the number of clusters of a given size in the simulation

block averaged over multiple snapshots. (b) Eccentricity of the clusters, given by Eq.(3), plotted

as a function of the cluster size.

## Page 25

20.0

Al Al-alloy Mg-alloy

17.5

T = 750 K

15.0

12.5

< x2 > (Å2)

10.0

7.5

5.0

2.5

0.0

0 1 2 3 4 5 Time (ns)

Figure 8: Mean-square atomic displacement normal to the tilt axis versus time in the Σ17(530)[001]

GB at the temperature of 750 K. The lines represent GB self-diﬀusion in pure Al and GB diﬀusion

of Al and Mg in the Al-5.5at.%Mg alloy.

## Page 26

Figure 9: Arrhenius diagram of GB diﬀusion coeﬃcients (points) and their liner ﬁts (dashed lines).

The square and circle symbols represent diﬀusion parallel and normal to the tilt axis, respectively,

in the high-angle GB. The triangular symbols represent diﬀusion in the low-angle GB. The inset

is a zoom into the high-temperature region showing diﬀusion in liquid Al and the liquid alloy (star

symbols).

## Page 27

Declaration of interests

The authors declare that they have no known competing ﬁnancial interests or personal relationships that could have appeared to inﬂuence the work reported in this paper.