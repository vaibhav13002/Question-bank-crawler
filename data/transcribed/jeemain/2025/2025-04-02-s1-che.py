"""2 Apr 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Hydrocarbons",
  p("Designate whether each of the following compounds is aromatic or not aromatic.",
    img(51, 2, (170, 210, 660, 485), "(a) cyclopentadienyl anion, (b) cyclopentadienyl cation, (c) cyclobutadiene dication, (d) cyclobutadiene dianion, (e) cycloheptatrienyl cation, (f) cyclooctatetraene, (g) cyclobutadiene, (h) cyclopropenyl cation")),
  opts("a, b, c, d aromatic and e, f, g, h not aromatic", "a, c, d, e, h aromatic and b, f, g not aromatic",
       "e, g aromatic and a, b, c, d, f, h not aromatic", "b, e, f, g aromatic and a, c, d, h not aromatic"),
  ["B"],
  p("a, c, d, e, h all follow",
    r"Huckel rule with 2π, 6π electron"))

q(52, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following molecules :",
    img(52, 2, (170, 648, 718, 882), "(p) propanoyl chloride, (q) propanoic ethanoic anhydride, (r) ethyl propanoate, (s) propanamide"),
    "The correct order of rate of hydrolysis is :"),
  opts(r"\(p \gt q \gt r \gt s\)", r"\(q \gt p \gt r \gt s\)", r"\(p \gt r \gt q \gt s\)", r"\(r \gt q \gt p \gt s\)"),
  ["A"],
  None)

q(53, "Hydrocarbons",
  p(r"An optically active alkyl halide \(\mathrm{C_4H_9Br}\) [A] reacts with hot KOH dissolved in ethanol and forms alkene [B] as major product which reacts with bromine to give dibromide [C]. The compound [C] is converted into a gas [D] upon reacting with alcoholic \(\mathrm{NaNH_2}\). During hydration 18 gram of water is added to 1 mole of gas [D] on warming with mercuric sulphate and dilute acid at 333 K to form compound [E]. The IUPAC name of compound [E] is :"),
  opts("Butan-2-one", "But-2-yne", "Butane-1-al", "Butan-2-ol"),
  ["A"],
  p("Optically active",
    img(53, 2, (170, 1160, 790, 1378), "2-bromobutane (A) with alc. KOH gives but-2-ene (B); Br2 gives 2,3-dibromobutane (C); NaNH2 gives but-2-yne CH3-C≡C-CH3 (D); HgSO4/H2SO4 gives CH3-CO-CH2-CH3 (E)")))

at(3)

q(54, "Practical Chemistry",
  p(r"Choose the correct tests with respective observations.",
    r"(A) \(\mathrm{CuSO_4}\) (acidified with acetic acid) + \(\mathrm{K_4[Fe(CN)_6]} \rightarrow\) Chocolate brown precipitate.",
    r"(B) \(\mathrm{FeCl_3 + K_4[Fe(CN)_6]} \rightarrow\) Prussian blue precipitate.",
    r"(C) \(\mathrm{ZnCl_2 + K_4[Fe(CN)_6]}\), neutralised with \(\mathrm{NH_4OH} \rightarrow\) White or bluish white precipitate.",
    r"(D) \(\mathrm{MgCl_2 + K_4[Fe(CN)_6]} \rightarrow\) Blue precipitate.",
    r"(E) \(\mathrm{BaCl_2 + K_4[Fe(CN)_6]}\), neutralised with NaOH \(\rightarrow\) White precipitate.",
    "Choose the correct answer from the options given below :"),
  opts("C, D and E only", "B, D and E only", "A, D and E only", "A, B and C only"),
  ["D"],
  p(r"(A) \(\mathrm{CuSO_4}\) (acidified with acetic acid) + \(\mathrm{K_4[Fe(CN)_6]} \rightarrow \mathrm{Cu_2[Fe(CN)_6]}\) (Chocolate brown precipitate).",
    r"(B) \(\mathrm{FeCl_3 + K_4[Fe(CN)_6]} \rightarrow \mathrm{Fe_4[Fe(CN)_6]_3}\) (Prussian blue precipitate).",
    r"(C) \(\mathrm{ZnCl_2 + K_4[Fe(CN)_6]}\), neutralised with \(\mathrm{NH_4OH} \rightarrow \mathrm{K_2Zn_3[Fe(CN)_6]_2}\) (White or bluish white precipitate)"))

q(55, "Chemical Bonding and Molecular Structure",
  p(r"Among \(\mathrm{SO_2}\), \(\mathrm{NF_3}\), \(\mathrm{NH_3}\), \(\mathrm{XeF_2}\), \(\mathrm{ClF_3}\) and \(\mathrm{SF_4}\), the hybridization of the molecule with non-zero dipole moment and highest number of lone-pairs of electrons on the central atom is :"),
  opts("sp<sup>3</sup>", "sp<sup>3</sup>d", "dsp<sup>2</sup>", "sp<sup>3</sup>d<sup>2</sup>"),
  ["B"],
  p(r"\(\mathrm{ClF_3}\) (2lp + 3bp) \(\Rightarrow\) sp<sup>3</sup>d"))

q(56, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    r"<strong>Statement - I :</strong> Vanillin (structure below) will react with NaOH and also with Tollen's reagent.",
    img(56, 3, (380, 578, 518, 680), "vanillin: 4-hydroxy-3-methoxybenzaldehyde"),
    r"<strong>Statement - II :</strong> Vanillin (structure below) will undergo self aldol condensation very easily.",
    img(56, 3, (380, 677, 528, 776), "vanillin: 4-hydroxy-3-methoxybenzaldehyde"),
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are incorrect"),
  ["B"],
  p(r"Compounds with α-H give Aldol condensation.",
    r"For cannizaro reaction α-H = 0"))

q(57, "Equilibrium",
  p(r"If equal volumes of \(\mathrm{AB_2}\) and XY (both are salts) aqueous solutions are mixed, which of the following combination will give a precipitate of \(\mathrm{AY_2}\) at 300 K ?",
    r"(Given \(K_{sp}\) (at 300 K) for \(\mathrm{AY_2} = 5.2 \times 10^{-7}\))"),
  opts(r"\(3.6 \times 10^{-3}\) M \(\mathrm{AB_2}\), \(5.0 \times 10^{-4}\) M XY",
       r"\(2.0 \times 10^{-4}\) M \(\mathrm{AB_2}\), \(0.8 \times 10^{-3}\) M XY",
       r"\(1.5 \times 10^{-4}\) M \(\mathrm{AB_2}\), \(1.5 \times 10^{-3}\) M XY",
       r"\(2.0 \times 10^{-2}\) M \(\mathrm{AB_2}\), \(2.0 \times 10^{-2}\) M XY"),
  ["D"],
  p(r"\(2.0 \times 10^{-2}\) M \(\mathrm{AB_2}\), \(2.0 \times 10^{-2}\) M XY",
    r"\([\mathrm{A^{2+}}] = 10^{-2}\) M, \([\mathrm{Y^-}] = 10^{-2}\) M",
    r"\(Q = [\mathrm{A^{2+}}][\mathrm{Y^-}]^2 = 10^{-6}\) M (\(\gt K_{sp}\))",
    "So, precipitate will be obtained."))

q(58, "Solutions",
  p("A solution is made by mixing one mole of volatile liquid A with 3 moles of volatile liquid B. The vapour pressure of pure A is 200 mm Hg and that of the solution is 500 mm Hg. The vapour pressure of pure B and the least volatile component of the solution, respectively, are:"),
  opts("1400 mm Hg, A", "600 mm Hg, B", "1400 mm Hg, B", "600 mm Hg, A"),
  ["D"],
  p(r"\(P_T = P_A^0 X_A + P_B^0 X_B\) (from Raoult's law for 2 volatile miscible liquids)",
    r"\(500 = 200 \times \frac{1}{4} + P_B^0 \times \frac{3}{4}\)",
    r"\(2000 = 200 + 3P_B^0\)",
    r"\(P_B^0 = 600\) mm Hg.",
    r"So, A will be less volatile (since \(P_B^0 \gt P_A^0\))."))

at(4)

q(59, "Structure of Atom",
  p("According to Bohr's model of hydrogen atom, which of the following statement is incorrect ?"),
  opts("Radius of 3<sup>rd</sup> orbit is nine times larger than that of 1<sup>st</sup> orbit",
       "Radius of 6<sup>th</sup> orbit is three times larger than that of 4<sup>th</sup> orbit",
       "Radius of 4<sup>th</sup> orbit is four times larger than that of 2<sup>nd</sup> orbit",
       "Radius of 8<sup>th</sup> orbit is four times larger than that of 4<sup>th</sup> orbit"),
  ["B"],
  p(r"Radius of 6<sup>th</sup> orbit is 9/4 times larger than that of 4<sup>th</sup> orbit (since \(r \propto n^2\))"))

q(60, "Biomolecules",
  p("Identify the correct statement among the following :"),
  opts("Glutamic acid is the only amino acid that contains a –COOH group at the side chain.",
       "All naturally occurring amino acids except glycine contain one chiral centre.",
       "Amino acid, cysteine can easily undergo dimerisation due to the presence of free SH group.",
       "All naturally occurring amino acids are optically active."),
  ["C"],
  p("Fact based"))

q(61, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{CaCO_3(s) + 2HCl(aq) \rightarrow CaCl_2(aq) + CO_2(g) + H_2O(l)}\)",
    r"Consider the above reaction, what mass of \(\mathrm{CaCl_2}\) will be formed if 250 mL of 0.76 M HCl react with 1000 g of \(\mathrm{CaCO_3}\) ?",
    r"(Given : Molar mass of Ca, C, O, H and Cl are 40, 12, 16, 1 and 35.5 g mol<sup>–1</sup>, respectively)"),
  opts("10.545 g", "3.908 g", "2.636 g", "5.272 g"),
  ["A"],
  p(r"\(\mathrm{CaCO_3 + 2HCl \longrightarrow CaCl_2 + CO_2 + H_2O}\)",
    r"\(n_i\): \(\mathrm{CaCO_3}\) = 1, HCl = 0.19 (LR)",
    r"\(n_f\): \(\mathrm{CaCl_2}\) = 0.095",
    r"\(\therefore m_{\mathrm{CaCl_2}}\) produced \(= 0.095 \times 111 = 10.545\) g"))

q(62, "Some Basic Concepts of Chemistry",
  p(r"On complete combustion 1.0 g of an organic compound (X) gave 1.46 g of \(\mathrm{CO_2}\) and 0.567 g of \(\mathrm{H_2O}\). The empirical formula mass of compound (X) is________g.",
    r"(Given molar mass in g mol<sup>–1</sup> C : 12, H : 1, O : 16)"),
  opts("30", "45", "15", "60"),
  ["A"],
  p(r"\(n(\mathrm{CO_2}) = \frac{1.46}{44} = 0.0332\)",
    r"So, \(n(\mathrm{C}) = 0.0332\)",
    r"\(n(\mathrm{H_2O}) = \frac{0.567}{18} = 0.0315\)",
    r"So, \(n(\mathrm{H}) = 0.063\)",
    r"\(n(\mathrm{O}) = \frac{1 - 0.0332 \times 12 - 0.063 \times 1}{16} = 0.0336\)",
    r"C : H : O = 0.0332 : 0.063 : 0.0336 \(\approx\) 1 : 2 : 1",
    r"Empirical Formula = \(\mathrm{CH_2O}\)",
    r"\(\Rightarrow\) Empirical formula mass = 12 + 2 + 16 = 30."))

at(5)

q(63, "Classification of Elements and Periodicity in Properties",
  p("The property/properties that show irregularity in first four elements of group-17 is/are :",
    "(A) Covalent radius", "(B) Electron affinity", "(C) Ionic radius", "(D) First ionization energy"),
  opts("A and C only", "B and D only", "A, B, C and D", "B only"),
  ["D"],
  p(r"Electron affinity (\(\mathrm{Cl \gt F \gt Br \gt I}\))"))

q(64, "Solutions",
  p(r"Which of the following graph correctly represents the plots of \(K_H\) at 1 bar for gases in water versus temperature ?"),
  opts(img(64, 5, (205, 355, 400, 532), "KH/GPa vs t/°C: curves rising to a maximum then falling, O2 highest, then N2, He lowest"),
       img(64, 5, (632, 372, 822, 530), "KH/GPa vs t/°C: U-shaped curves for He, N2, O2 rising steeply at high temperature"),
       img(64, 5, (205, 548, 400, 706), "KH/GPa vs t/°C: straight lines through origin, O2 steepest, then N2, He"),
       img(64, 5, (632, 530, 830, 706), "KH/GPa vs t/°C: curves rising to a maximum then falling, He highest, then N2, CH4 lowest")),
  ["D"],
  p("Fact based."))

q(65, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I:</strong> The metallic radius of Al is less than that of Ga.",
    r"<strong>Statement II:</strong> The ionic radius of \(\mathrm{Al^{3+}}\) is less than that of \(\mathrm{Ga^{3+}}\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect",
       "Both Statement I and Statement II are correct", "Statement I is incorrect but Statement II is correct"),
  ["D"],
  p(r"\(r_{\mathrm{Al}} \gt r_{\mathrm{Ga}}\) (due to poor shielding of nuclear charge by 3d e<sup>–</sup>)",
    r"\(r_{\mathrm{Al^{3+}}} \lt r_{\mathrm{Ga^{3+}}}\) follows regular trend (shell \(\uparrow \Rightarrow r\uparrow\))"))

q(66, "Coordination Compounds",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> In octahedral complexes, when \(\Delta_0 \lt P\) high spin complexes are formed. When \(\Delta_0 \gt P\) low spin complexes are formed.",
    r"<strong>Statement (II) :</strong> In tetrahedral complexes because of \(\Delta_t \lt P\), low spin complexes are rarely formed.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are incorrect", "Statement I is incorrect but Statement II is correct"),
  ["A"],
  p(r"\(\Delta_0 \lt P \Rightarrow\) no pairing \(\Rightarrow\) high spin complexes",
    r"\(\Delta_0 \gt P \Rightarrow\) pairing \(\Rightarrow\) low spin complexes",
    r"\(\Delta_t \approx \frac{4}{9}\Delta_0\). So mostly \(\Delta_t \lt P \Rightarrow\) no pairing, so low spin complexes are rarely formed."))

at(6)

q(67, "Thermodynamics",
  p(img(67, 6, (175, 150, 440, 318), "vessels A and B joined by a stopcock, immersed in a water bath with a thermometer and a stirrer"),
    "Two vessels A and B are connected via stopcock. The vessel A is filled with a gas at a certain pressure. The entire assembly is immersed in water and is allowed to come to thermal equilibrium with water. After opening the stopcock the gas from vessel A expands into vessel B and no change in temperature is observed in the thermometer. Which of the following statement is true ?"),
  opts(r"\(dw \neq 0\)", r"\(dU \neq 0\)", "The pressure in the vessel B before opening the stopcock is zero", r"\(dq \neq 0\)"),
  ["C"],
  p(r"No gas in vessel B initially \(\Rightarrow\) pressure in the vessel B before opening the stopcock is zero.",
    r"Expansion into vacuum (\(p_{ext} = 0\)) \(\Rightarrow dw = 0\); no change in temperature \(\Rightarrow dU = 0\)",
    r"So \(dq = dU - dw = 0\) (from 1<sup>st</sup> law)."),
  note="Solution corrected: source said dw < 0 and dq > 0; free expansion into vacuum gives dw = 0, dq = 0.")

q(68, "Chemical Bonding and Molecular Structure",
  p(r"A molecule with the formula \(\mathrm{AX_4Y}\) has all it's elements from p-block. Element A is rarest, monoatomic, non-radioactive from its group and has the lowest ionization enthalpy value among A, X and Y. Elements X and Y have first and second highest electronegativity values respectively among all the known elements. The shape of the molecule is:"),
  opts("Pentagonal planar", "Square pyramidal", "Trigonal bipyramidal", "Octahedral"),
  ["B"],
  p(r"A \(\rightarrow\) Xe; X \(\rightarrow\) F; Y \(\rightarrow\) O",
    img(68, 6, (170, 808, 292, 926), "XeOF4: Xe with four F, a double-bonded O and one lone pair"),
    "Shape – Square pyramidal."))

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Consider the following compound (X)",
    img(69, 6, (172, 993, 440, 1098), "H-C≡C-CH2-CH(CH3)-CH3 with the terminal alkyne H labelled I, CH2 labelled II, CH labelled III, CH3 labelled IV"),
    "The most stable and least stable carbon radicals, respectively, produced by homolytic cleavage of corresponding C–H bond are :"),
  opts("I, IV", "II, I", "II, IV", "III, II"),
  ["B"],
  p(r"\(\mathrm{HC{\equiv}C{-}\dot{C}H{-}}\) is most stable due to resonance but radical at I position is highly unstable."))

q(70, "Amines",
  p(r"The correct order of basic nature in aqueous solution for the bases \(\mathrm{NH_3}\), \(\mathrm{H_2N{-}NH_2}\), \(\mathrm{CH_3CH_2NH_2}\), \(\mathrm{(CH_3CH_2)_2NH}\) and \(\mathrm{(CH_3CH_2)_3N}\) is :"),
  opts(r"\(\mathrm{H_2N{-}NH_2 \lt NH_3 \lt (CH_3CH_2)_3N \lt CH_3CH_2NH_2 \lt (CH_3CH_2)_2NH}\)",
       r"\(\mathrm{NH_3 \lt H_2N{-}NH_2 \lt CH_3CH_2NH_2 \lt (CH_3CH_2)_2NH \lt (CH_3CH_2)_3N}\)",
       r"\(\mathrm{NH_3 \lt H_2N{-}NH_2 \lt (CH_3CH_2)_3N \lt CH_3CH_2NH_2 \lt (CH_3CH_2)_2NH}\)",
       r"\(\mathrm{NH_2{-}NH_2 \lt NH_3 \lt CH_3CH_2NH_2 \lt (CH_3CH_2)_3N \lt (CH_3CH_2)_2NH}\)"),
  ["D"],
  p(r"\(\mathrm{NH_2{-}NH_2 \lt}\) Amines \(\mathrm{R{-}NH_2}\)",
    r"And ethyl amines in aqueous phase follow \(2^\circ \gt 3^\circ \gt 1^\circ \gt \mathrm{NH_3}\) (\(K_b\) order)"),
  note="Solution corrected: source gave 2° > 1° > 3° (the methylamine order); for ethylamines it is 2° > 3° > 1°, matching option (4).")

at(7)

q(71, "Some Basic Concepts of Chemistry",
  p(r"0.1 mol of the following given antiviral compound (P) will weigh________\(\times 10^{-1}\) g (nearest integer).",
    img(71, 7, (170, 265, 352, 460), "(P): 5-iodouracil N-linked to a 2-fluoro-2-deoxy furanose with 3-OH and 5-CH2OH"),
    r"(Given : molar mass in g mol<sup>–1</sup> H : 1, C : 12, N : 14, O : 16, F : 19, I : 127)"),
  [],
  {"value": 372, "tolerance": 0},
  None)

q(72, "Electrochemistry",
  p(r"Consider the following electrochemical cell at standard condition.",
    r"\(\mathrm{Au(s)|QH_2, Q|NH_4X(0.01\ M)\ ||\ Ag^+(1\ M)\ |\ Ag(s)}\) \(E_{cell} = +0.4\) V",
    r"The couple \(\mathrm{QH_2/Q}\) represents quinhydrone electrode, the half cell reaction is given below :",
    img(72, 7, (170, 600, 680, 770), "p-benzoquinone (Q) + 2e- + 2H+ gives hydroquinone (QH2), E°(Q/QH2) = +0.7 V"),
    r"[Given : \(E^0_{\mathrm{Ag^+/Ag}} = +0.8\) V and \(\frac{2.303RT}{F} = 0.06\) V]",
    r"The \(\mathrm{p}K_b\) value of the ammonium halide salt (\(\mathrm{NH_4X}\)) used here is________. (nearest integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p("From Nernst equation",
    r"\(0.4 = (0.8 - 0.7) - \frac{0.06}{2}\log\frac{[\mathrm{H^+}]^2}{[\mathrm{Ag^+}]^2}\)",
    r"\([\mathrm{H^+}] = 10^{-5}\) M \(= \sqrt{\frac{0.01 \times 10^{-14}}{K_b}}\)",
    r"so \(K_b = 10^{-6}\). So \(\mathrm{p}K_b = 6\)"))

q(73, "Chemical Kinetics",
  p(r"For the reaction A \(\rightarrow\) products.",
    img(73, 7, (170, 1098, 432, 1282), "straight line of t1/2 (min) against [A]0 (mol L-1) through the origin, slope = 76.92 (appropriate units)"),
    r"The concentration of A at 10 minutes is________\(\times 10^{-3}\) mol L<sup>–1</sup> (nearest integer). The reaction was started with 2.5 mol L<sup>–1</sup> of A."),
  [],
  {"value": 2435, "tolerance": 0},
  p(r"For Zero order reaction, \(\frac{1}{2k} = 76.92 \quad \therefore k = 0.0065\)",
    r"\(C_t = C_0 - kt\)",
    r"\(x \times 10^{-3} = 2.5 - 0.0065 \times 10\)",
    r"\(\therefore x = 2435\)"))

at(8)

q(74, "Equilibrium",
  p(r"Consider the following equilibrium, \(\mathrm{CO(g) + 2H_2(g) \rightleftharpoons CH_3OH(g)}\)",
    r"0.1 mol of CO along with a catalyst is present in a 2 dm<sup>3</sup> flask maintained at 500 K.",
    r"Hydrogen is introduced into the flask until the pressure is 5 bar and 0.04 mol of \(\mathrm{CH_3OH}\) is formed. The \(K_p^\theta\) is________\(\times 10^{-3}\) (nearest integer).",
    r"Given : R = 0.08 dm<sup>3</sup> bar K<sup>–1</sup> mol<sup>–1</sup>",
    "Assume only methanol is formed as the product and the system follows ideal gas behaviour."),
  [],
  {"value": 74, "tolerance": 0},
  p(r"\(\mathrm{CO(g) + 2H_2(g) \rightleftharpoons CH_3OH(g)}\)",
    r"Initial: 0.1, a, 0; at equilibrium: \(0.1 - x\), \(a - 2x\), \(x \Rightarrow x = 0.04\)",
    r"\(PV = nRT\)",
    r"\(n = \frac{5 \times 2}{0.08 \times 500} = 0.25\)",
    r"\(0.1 - x + a - 2x + x = 0.25\)",
    r"\(a - 2x = 0.15\)",
    r"\(K_C = \frac{\frac{0.04}{2}}{\frac{0.06}{2} \times \left(\frac{0.15}{2}\right)^2} = 118.52\)",
    r"\(K_P = 118.52 \times (RT)^{-2} = \frac{118.52}{(0.08 \times 500)^2} = 0.074 = 74 \times 10^{-3}\)"),
  note="Checked: Kp = 118.52/1600 = 0.074 = 74 × 10^-3; source printed × 10^3 in the question and solution.")

q(75, "Coordination Compounds",
  p(r"A transition metal (M) among Mn, Cr, Co and Fe has the highest standard electrode potential \(\mathrm{(M^{3+}/M^{2+})}\). It forms a metal complex of the type \(\mathrm{[M(CN)_6]^{4-}}\). The number of electrons present in the \(e_g\) orbital of the complex is________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(E^0_{\mathrm{M^{3+}/M^{2+}}}\) is max. for Co",
    r"\(\mathrm{[Co(CN)_6]^{4-}} \Rightarrow \mathrm{Co^{2+}}\) + SFL \(\Rightarrow t_{2g}^6\, e_g^1\)",
    r"Number of e<sup>–</sup> in \(e_g\) orbital = 1"))

paper.save()
