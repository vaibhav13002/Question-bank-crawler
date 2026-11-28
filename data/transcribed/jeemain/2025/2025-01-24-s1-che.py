"""24 Jan 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the carbocations from the following is most stable?"),
  opts(img(51, 3, (198, 196, 440, 262), "CH2+ attached to CH=CH-CH2-O-CH3"),
       img(51, 3, (632, 196, 780, 262), "CH2+ attached to CH=CH-F"),
       img(51, 3, (198, 268, 445, 340), "CH2+ attached to CH=CH-O-C(=O)-CH3"),
       img(51, 3, (632, 268, 840, 335), "CH2+ attached to CH=CH-O-CH3")),
  ["D"],
  p(r"is +M stabilized cation by \(-\ddot{\mathrm{O}}-\mathrm{CH_3}\)"))

q(52, "Solutions",
  p(r"Consider the given plots of vapour pressure (VP) vs temperature (T/K). Which amongst the following options is correct graphical representation showing \(\Delta T_f\), depression in the freezing point of a solvent in a solution?"),
  opts(img(52, 3, (198, 562, 492, 802), "VP vs T/K: solution curve above liquid solvent curve, both cut by a horizontal dashed line; Tf and Tf0 marked where they meet it"),
       img(52, 3, (630, 552, 950, 802), "VP vs T/K: frozen solution curve meeting the solution curve at Tf and the liquid solvent curve above it at Tf0"),
       img(52, 3, (198, 808, 492, 1047), "VP vs T/K: solution curve above frozen solvent curve, both cut by a horizontal dashed line at Tf and Tf0"),
       img(52, 3, (633, 808, 965, 1047), "VP vs T/K: frozen solution curve meeting the liquid solvent curve at Tf and the solution curve above it at Tf0")),
  ["B"],
  p(r"T at which \(VP_{solid} = VP_{liquid}\) is freezing point. Freezing point of solution is less than that of solvent."))

q(53, "Hydrocarbons",
  p(r"Following are the four molecules 'P', 'Q', 'R', 'S'.",
    r"Which one among the four molecules will react with \(\mathrm{H{-}Br_{(aq)}}\) at the fastest rate?",
    img(53, 3, (165, 1165, 770, 1275), "P: 3,4-dihydro-2H-pyran with the double bond away from O; Q: 3,4-dihydro-2H-pyran with the double bond next to O; R: 1-methylcyclohexene; S: 1,2-dimethylcyclohexene")),
  opts("P", "Q", "R", "S"),
  ["B"],
  p(r"rate \(\propto \mathrm{C^{\oplus}}\) stability",
    "Electrophilic addition reaction",
    img(53, 4, (165, 182, 515, 258), "Q takes H+ to give the oxocarbenium ion next to O, most stable")))

at(4)

q(54, "Chemical Kinetics",
  p(r"For a reaction, \(\mathrm{N_2O_5(g) \longrightarrow 2NO_2(g) + \frac{1}{2}O_2(g)}\) in a constant volume container, no products were present initially. The final pressure of the system when 50% of reaction gets completed is"),
  opts("7/4 times of initial pressure", "5 times of initial pressure", "5/2 times of initial pressure", "7/2 times of initial pressure"),
  ["A"],
  p(r"\(\mathrm{N_2O_5(g) \longrightarrow 2NO_2(g) + \frac{1}{2}O_2(g)}\)",
    r"<table><tr><td></td><td>\(\mathrm{N_2O_5}\)</td><td>\(\mathrm{NO_2}\)</td><td>\(\mathrm{O_2}\)</td></tr>"
    r"<tr><td>\(P_i\)</td><td>\(P_0\)</td><td>0</td><td>0</td></tr>"
    r"<tr><td>\(P_f\)</td><td>\(P_0/2\)</td><td>\(P_0\)</td><td>\(P_0/4\)</td></tr></table>",
    r"\((P_{tot})_f = 7P_0/4\)"))

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following arrangements with respect to their reactivity in nucleophilic addition reaction is correct?"),
  opts(r"p-nitrobenzaldehyde \(\lt\) benzaldehyde \(\lt\) p-tolualdehyde \(\lt\) acetophenone",
       r"benzaldehyde \(\lt\) acetophenone \(\lt\) p-nitrobenzaldehyde \(\lt\) p-tolualdehyde",
       r"acetophenone \(\lt\) benzaldehyde \(\lt\) p-tolualdehyde \(\lt\) p-nitrobenzaldehyde",
       r"acetophenone \(\lt\) p-tolualdehyde \(\lt\) benzaldehyde \(\lt\) p-nitrobenzaldehyde"),
  ["D"],
  p(img(55, 4, (165, 948, 625, 1252), "rate depends on the positive charge on the carbonyl carbon of benzaldehyde: more positive charge gives more rate; in p-nitrobenzaldehyde the −M group NO2 increases rate")))

at(5)

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements I and II.",
    r"<strong>Statement I :</strong> Dumas method is used for estimation of 'Nitrogen' in an organic compound.",
    r"<strong>Statement II :</strong> Dumas method involves the formation of ammonium sulphate by heating the organic compound with conc. \(\mathrm{H_2SO_4}\).",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is false but statement II is true", "Statement I is true but statement II is false",
       "Both Statement I and statement II are true", "Both statement I and statement II are false"),
  ["B"],
  p("Fact based"))

q(57, "Haloalkanes and Haloarenes",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> The conversion proceeds well in the less polar medium.",
    r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}Cl \xrightarrow{HO^-} CH_3{-}CH_2{-}CH_2{-}CH_2{-}OH + Cl^{\ominus}}\)",
    "<strong>Statement II :</strong> The conversion proceeds well in the more polar medium.",
    r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}Cl \xrightarrow{R_3\ddot{N}} CH_3{-}CH_2{-}CH_2{-}CH_2{-}\overset{\oplus}{N}R_3 + Cl^{\ominus}}\)",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and statement II are true", "Statement I is false but statement II is true",
       "Both statement I and statement II are false", "Statement I is true but statement II is false"),
  ["A"],
  p(img(57, 5, (170, 645, 700, 714), "R3N: + R-Br goes through the transition state [R3N(δ+)···R···Br(δ−)] to R3N+-R + Br−"),
    "Note that high polarity in transition state is favoured by polar solvent hence rate of reaction increases."))

q(58, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product (A) formed in the following reaction sequence is",
    img(58, 5, (170, 783, 530, 872), r"CH3-C≡CH treated with i) Hg2+, H2SO4; ii) HCN; iii) H2/Ni gives product (A)")),
  opts(r"\(\mathrm{CH_3{-}CH_2{-}CH(NH_2){-}CH_2{-}OH}\)", r"\(\mathrm{CH_3{-}CH_2{-}CH(OH){-}CH_2{-}NH_2}\)",
       r"\(\mathrm{CH_3{-}C(OH)(CH_3){-}CH_2{-}NH_2}\)", r"\(\mathrm{CH_3{-}C(NH_2)(CH_3){-}CH_2{-}OH}\)"),
  ["C"],
  p(img(58, 5, (170, 1083, 545, 1317), "propyne with Hg2+/H2SO4 gives acetone; HCN gives the cyanohydrin CH3-C(CH3)(OH)-C≡N; H2/Ni gives CH3-C(CH3)(OH)-CH2-NH2")))

at(6)

q(59, "Classification of Elements and Periodicity in Properties",
  p("Which of the following statements are NOT true about the periodic table?",
    "A. The properties of elements are function of atomic weights.",
    "B. The properties of elements are function of atomic numbers.",
    "C. Elements having similar outer electronic configurations are arranged in same period.",
    "D. An element's location reflects the quantum number of the last filled orbital.",
    "E. The number of elements in a period is same as the number of atomic orbitals available in energy level that is being filled."),
  opts("B, C and E only", "D and E only", "A and E only", "A, C and E only"),
  ["D"],
  p("The properties of elements are function of atomic number, not atomic weight. Number of elements in a period is double the number of orbitals filled between ns and (n + 1)s (previous inclusive)."))

q(60, "The p-Block Elements",
  p("The large difference between the melting and boiling points of oxygen and sulphur may be explained on the basis of"),
  opts("Electron gain enthalpy", "Atomicity", "Electronegativity", "Atomic size"),
  ["B"],
  p(r"The large difference between the melting and boiling points of oxygen and sulphur may be explained on the basis of their atomicity. \(\mathrm{O_2}\) exist as diatomic molecule where as sulphur exist as polyatomic molecule \(\mathrm{S_8}\)."))

q(61, "Chemical Bonding and Molecular Structure",
  p("Which of the following linear combination of atomic orbitals will lead to formation of molecular orbitals in homonuclear diatomic molecules [internuclear axis in z-direction]?",
    r"A. \(2p_z\) and \(2p_x\)",
    r"B. 2s and \(2p_x\)",
    r"C. \(3d_{xy}\) and \(3d_{x^2-y^2}\)",
    r"D. 2s and \(2p_z\)",
    r"E. \(2p_z\) and \(3d_{x^2-y^2}\)",
    "Choose the correct answer from the options given below:"),
  opts("E only", "D only", "C and D only", "A and B only"),
  ["B"],
  p(r"For LCAO, orbitals combining should have proper symmetry. Eg. \(p_x\) with \(p_x\), not with \(p_y\) or \(p_z\). Permitted symmetry is except those undergoing zero overlapping in VBT."))

q(62, "Coordination Compounds",
  p(r"One mole of the octahedral compound \(\mathrm{Co(NH_3)_5Cl_3}\) gives 3 moles of ions on dissolution in water. One mole of the same complex reacts with excess of \(\mathrm{AgNO_3}\) solution to yield two moles of \(\mathrm{AgCl_{(s)}}\). The structure of the complex is:"),
  opts(r"\(\mathrm{[Co(NH_3)_4Cl].Cl_2.NH_3}\)", r"\(\mathrm{[Co(NH_3)_3Cl_3].2NH_3}\)",
       r"\(\mathrm{[Co(NH_3)_5Cl]Cl_2}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2].Cl.NH_3}\)"),
  ["C"],
  p(r"\(\mathrm{2Cl^-}\) should be outside square bracket. Also, \(\mathrm{Co^{3+}}\) shows CN = 6",
    r"\(\therefore\) Complex : \(\mathrm{[Co(NH_3)_5Cl]Cl_2}\)"))

at(7)

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Aman has been asked to synthesise the molecule",
    img(63, 7, (645, 124, 790, 202), "1-acetylcyclopentene: cyclopentene with C(=O)-CH3 on the double-bond carbon"),
    r"(x). He thought of preparing the molecule using an aldol condensation reaction. He found a few cyclic alkenes in his laboratory. He thought of performing ozonolysis reaction on alkene to produce a dicarbonyl compound followed by aldol reaction to prepare 'x'. Predict the suitable alkene that can lead to the formation of 'x'"),
  opts(img(63, 7, (200, 298, 270, 402), "1-methylcyclohexene"),
       img(63, 7, (418, 298, 486, 402), "4-methylcyclohexene"),
       img(63, 7, (634, 298, 702, 402), "3-methylcyclohexene"),
       img(63, 7, (850, 298, 918, 402), "methylenecyclohexane")),
  ["A"],
  p(img(63, 7, (170, 430, 775, 535), "1-methylcyclohexene with O3, Zn/H2O gives 6-oxoheptanal, which with NaOH/heat (aldol) gives 1-acetylcyclopentene")))

q(64, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following statement is true with respect to \(\mathrm{H_2O}\), \(\mathrm{NH_3}\) and \(\mathrm{CH_4}\)?",
    r"A. The central atoms of all the molecules are \(\mathrm{sp^3}\) hybridized.",
    r"B. The H–O–H, H–N–H and H–C–H angles in the above molecules are \(104.5^\circ\), \(107.5^\circ\) and \(109.5^\circ\), respectively.",
    r"C. The increasing order of dipole moment is \(\mathrm{CH_4 \lt NH_3 \lt H_2O}\).",
    r"D. Both \(\mathrm{H_2O}\) and \(\mathrm{NH_3}\) are Lewis acids and \(\mathrm{CH_4}\) is a Lewis base.",
    r"E. A solution of \(\mathrm{NH_3}\) in \(\mathrm{H_2O}\) is basic. In the solution \(\mathrm{NH_3}\) and \(\mathrm{H_2O}\) act as Lowry-Bronsted acid and base respectively.",
    "Choose the correct answer from the options given below:"),
  opts("A, B and C only", "C, D and E only", "A, B, C and E only", "A, D and E only"),
  ["A"],
  p(r"Both \(\mathrm{NH_3}\) and \(\mathrm{H_2O}\) behave as lewis base. In solution of \(\mathrm{NH_3}\) in \(\mathrm{H_2O}\), \(\mathrm{NH_3}\) and \(\mathrm{H_2O}\) behave as lowry-Bronsted base and acid respectively."))

q(65, "The d- and f-Block Elements",
  p("Which of the following ions is the strongest oxidizing agent?",
    "(Atomic Number of Ce = 58, Eu = 63, Tb = 65, Lu = 71)"),
  opts(r"\(\mathrm{Eu^{2+}}\)", r"\(\mathrm{Ce^{3+}}\)", r"\(\mathrm{Tb^{4+}}\)", r"\(\mathrm{Lu^{3+}}\)"),
  ["C"],
  p(r"\(\mathrm{M^{4+}}\) will reduce itself to stable (+3) so, it will be strongest Oxidizing agent."))

q(66, "Biomolecules",
  p("The carbohydrate 'Ribose' present in DNA, is",
    "A. A pentose sugar",
    "B. present in pyranose form",
    "C. in 'D' configuration",
    "D. a reducing sugar, when free",
    r"E. in \(\alpha\)-anomeric form",
    "Choose the correct answer from the options given below:"),
  opts("A, D and E only", "A, C and D only", "A, B and E only", "B, D and E only"),
  ["B"],
  p(img(66, 8, (165, 130, 520, 482), "nucleotide: phosphate group on C5' of the sugar (deoxyribose, five-membered ring with OH at C3') and the nitrogenous base (adenine) on C1'")),
  note="As printed, the question says ribose is present in DNA; ribose occurs in RNA (DNA has 2-deoxyribose). The answer is not affected.")

at(8)

q(67, "Equilibrium",
  p(r"\(K_{sp}\) for \(\mathrm{Cr(OH)_3}\) is \(1.6 \times 10^{-30}\). What is the molar solubility of this salt in water?"),
  opts(r"\(\sqrt[5]{1.8 \times 10^{-30}}\)", r"\(\sqrt[4]{\frac{1.6 \times 10^{-30}}{27}}\)", r"\(\frac{1.8 \times 10^{-30}}{27}\)", r"\(\sqrt[2]{1.6 \times 10^{-30}}\)"),
  ["B"],
  p(r"\(\mathrm{Cr(OH)_3(s) \rightleftharpoons Cr^{3+} + 3OH^-}\)",
    r"\(\qquad\qquad\qquad\ \ s \qquad\ 3s\)",
    r"\(K_{sp} = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3 = s(3s)^3 = 27s^4\)",
    r"\(s = \left(\frac{1.6 \times 10^{-30}}{27}\right)^{1/4}\)"))

q(68, "Electrochemistry",
  p("For the given cell",
    r"\(\mathrm{Fe^{2+}_{(aq)} + Ag^+_{(aq)} \longrightarrow Fe^{3+}_{(aq)} + Ag_{(s)}}\)",
    "The standard cell potential of the above reaction is",
    r"Given: \(\mathrm{Ag^+ + e^- \longrightarrow Ag}\) \(\quad E^\ominus = x\) V",
    r"\(\mathrm{Fe^{2+} + 2e^- \longrightarrow Fe}\) \(\quad E^\ominus = y\) V",
    r"\(\mathrm{Fe^{3+} + 3e^- \longrightarrow Fe}\) \(\quad E^\ominus = z\) V"),
  opts("x + y − z", "x + 2y", "y − 2x", "x + 2y − 3z"),
  ["D"],
  p(r"\(\mathrm{Fe^{3+} + e^- \rightarrow Fe^{2+}}\)",
    "(iv) = (iii) − (ii)",
    r"\(\Delta G_4^0 = \Delta G_3^0 - \Delta G_2^0\)",
    r"\(-1.F.E_4^0 = -3.F.E_3^0 + 2.F.E_2^0\)",
    r"\(E_4^0 = 3E_3^0 - 2E_2^0 = 3z - 2y\)",
    r"\(E^0 = E^0_{\mathrm{Ag^+/Ag}} - E^0_{\mathrm{Fe^{3+}/Fe^{2+}}} = x - E^0_{\mathrm{Fe^{3+}/Fe^{2+}}} = x + 2y - 3z\)"))

q(69, "The d- and f-Block Elements",
  p(r"Preparation of potassium permanganate from \(\mathrm{MnO_2}\) involves two step process in which the 1st step is a reaction with KOH and \(\mathrm{KNO_3}\) to produce"),
  opts(r"\(\mathrm{KMnO_4}\)", r"\(\mathrm{K_3MnO_4}\)", r"\(\mathrm{K_4[Mn(OH)_6]}\)", r"\(\mathrm{K_2MnO_4}\)"),
  ["D"],
  p(r"\(\mathrm{MnO_2 + KOH + KNO_3 \longrightarrow K_2MnO_4}\)"))

at(9)

q(70, "Thermodynamics",
  p("Let us consider an endothermic reaction which is non-spontaneous at the freezing point of water. However, the reaction is spontaneous at boiling point of water. Choose the correct option."),
  opts(r"Both \(\Delta H\) and \(\Delta S\) are (–ve)", r"Both \(\Delta H\) and \(\Delta S\) are (+ve)",
       r"\(\Delta H\) is (–ve) but \(\Delta S\) is (+ve)", r"\(\Delta H\) is (+ve) but \(\Delta S\) is (–ve)"),
  ["B"],
  p("<table><tr><th>Case I</th><th>Case II</th></tr>"
    "<tr><td>At freezing point</td><td>At boiling point</td></tr>"
    r"<tr><td>\(\Delta G > 0\)</td><td>\(\Delta G \lt 0\)</td></tr>"
    r"<tr><td>\(\Delta H - T_f\Delta S > 0\)</td><td>\(\Delta H - T_b\Delta S \lt 0\)</td></tr></table>",
    r"\(\therefore \Delta H > 0\) & \(\Delta S \lt 0\)"),
  note="The source's last line says ΔS < 0, which contradicts its answer; with ΔH > 0 the reaction becomes spontaneous only at the higher temperature if ΔS > 0, so option 2 is right.")

q(71, "Thermodynamics",
  p(r"Standard entropies of \(\mathrm{X_2}\), \(\mathrm{Y_2}\) and \(\mathrm{XY_5}\) are 70, 50 and 110 J K\(^{-1}\) mol\(^{-1}\) respectively. The temperature in Kelvin at which the reaction.",
    r"\(\mathrm{\frac{1}{2}X_2 + \frac{5}{2}Y_2 \rightleftharpoons XY_5}\) \(\qquad \Delta H^\ominus = -35\) kJ mol\(^{-1}\)",
    "will be at equilibrium is ______ (Nearest integer)"),
  [], {"value": 700, "tolerance": 0},
  p(r"\(\Delta S = 110 - \left(\frac{1}{2} \times 70 + \frac{5}{2} \times 50\right) = -50\) J",
    r"At eq., \(\Delta G = 0\)",
    r"\(\therefore \Delta H = T\Delta S \therefore T = \frac{-35000}{-50} = 700\) K"))

q(72, "Some Basic Concepts of Chemistry",
  p(r"Xg of benzoic acid on reaction with aq. \(\mathrm{NaHCO_3}\) released \(\mathrm{CO_2}\) that occupied 11.2 L volume at STP. X is ______ g."),
  [], {"value": 61, "tolerance": 0},
  None)

q(73, "Practical Chemistry",
  p(r"Among the following cations, the number of cations which will give characteristic precipitate in their identification tests with \(\mathrm{K_4[Fe(CN)_6]}\) is ______ .",
    r"\(\mathrm{Cu^{2+}, Fe^{3+}, Ba^{2+}, Ca^{2+}, NH_4^+, Mg^{2+}, Zn^{2+}}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{Cu_2[Fe(CN)_6]}\) (brown), \(\mathrm{Fe_4[Fe(CN)_6]_3}\) (blue), \(\mathrm{K_2Ca[Fe(CN)_6]}\) (white), \(\mathrm{K_2Zn_3[Fe(CN)_6]_2}\) (white)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 4)",
  note="Resonance counts Ca²⁺ as well (four precipitates); NTA's key is 3 (Cu²⁺, Fe³⁺, Zn²⁺).")

q(74, "Equilibrium",
  p(r"37.8 g \(\mathrm{N_2O_5}\) was taken in a 1L reaction vessel and allowed to undergo the following reaction at 500 K",
    r"\(\mathrm{2N_2O_5(g) \rightleftharpoons 2N_2O_4(g) + O_2(g)}\)",
    "The total pressure at equilibrium was found to be 18.65 bar.",
    r"Then, \(K_p =\) ______ \(\times 10^{-2}\) [nearest integer]",
    r"Assume \(\mathrm{N_2O_5}\) to behave ideally under these conditions.",
    r"Given R = 0.082 bar L mol\(^{-1}\) K\(^{-1}\)"),
  [], {"value": 962, "tolerance": 0},
  p(r"\(n_i = \frac{37.8}{108} = 0.35\)",
    r"<table><tr><td></td><td>\(\mathrm{2N_2O_5(g)}\)</td><td>\(\mathrm{2N_2O_4(g)}\)</td><td>\(\mathrm{O_2(g)}\)</td></tr>"
    r"<tr><td>\(n_i\)</td><td>0.35</td><td>0</td><td>0</td></tr>"
    r"<tr><td>\(n_{eq}\)</td><td>0.35 – x</td><td>x</td><td>x/2</td></tr></table>",
    r"\(P_{eq}V = n_{eq}RT\)",
    r"\(\therefore x = 0.21\)",
    r"\(K_p = \frac{(P_{N_2O_4})^2(P_{O_2})}{(P_{N_2O_5})^2} = \frac{\left(\frac{0.21}{0.455} \times 18.65\right)^2\left(\frac{0.105}{0.455} \times 18.65\right)}{\left(\frac{0.14}{0.455} \times 18.65\right)^2} = 9.62 = 962 \times 10^{-2}\)"))

at(10)

q(75, "General Principles and Processes of Isolation of Elements",
  p("Consider the following reaction occurring in the blast furnace:",
    r"\(\mathrm{Fe_3O_4(s) + 4CO(g) \longrightarrow 3Fe_{(l)} + 4CO_2(g)}\)",
    r"'x' kg of iron is produced when \(2.32 \times 10^3\) kg \(\mathrm{Fe_3O_4}\) and \(2.8 \times 10^2\) kg CO are brought together in the furnace. The value of 'x' is ______. (nearest integer)",
    r"[Given: molar mass of \(\mathrm{Fe_3O_4}\) = 232 g mol\(^{-1}\), molar mass of CO = 28 g mol\(^{-1}\), molar mass of Fe = 56 g mol\(^{-1}\)]"),
  [], {"value": 420, "tolerance": 0},
  p(r"<table><tr><td></td><td>\(\mathrm{Fe_3O_4}\)</td><td>+ 4CO</td><td>\(\rightarrow\) \(\mathrm{3Fe + 4CO_2}\)</td></tr>"
    r"<tr><td>\(n_i\)</td><td>10000</td><td>10000 (LR)</td><td></td></tr>"
    r"<tr><td>\(n_f\)</td><td></td><td></td><td>\(10000 \times \frac{3}{4} = 7500\)</td></tr></table>",
    r"\(\therefore W_{Fe} = 7500 \times 56\) g = 420 kg"))


paper.save()
