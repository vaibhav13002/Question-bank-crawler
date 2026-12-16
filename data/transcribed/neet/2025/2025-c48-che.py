"""NEET (UG) 2025, code 48, Chemistry (Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-c48-che")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(46, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the suitable regent for the following conversion.",
    img(46, 23, (170, 195, 540, 300), "methyl benzoate is converted to benzaldehyde")),
  opts(r"(i) \(\mathrm{NaBH_4}\) (ii) \(\mathrm{H^+/H_2O}\)", r"\(\mathrm{H_2/Pd\text{-}BaSO_4}\)", r"(i) \(\mathrm{LiAlH_4}\) (ii) \(\mathrm{H^+/H_2O}\)", r"(i) \(\mathrm{AlH(iBu)_2}\) (ii) \(\mathrm{H_2O}\)"),
  ["D"],
  p(img(46, 23, (170, 390, 440, 600), "methyl benzoate with AlH(iBu)2 / H2O gives benzaldehyde")))

q(47, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct order of decreasing acidity of the following aliphatic acids is :"),
  opts(r"\(\mathrm{HCOOH > CH_3COOH > (CH_3)_2CHCOOH > (CH_3)_3CCOOH}\)",
       r"\(\mathrm{HCOOH > (CH_3)_3CCOOH > (CH_3)_2CCOOH > CH_3COOH}\)",
       r"\(\mathrm{(CH_3)_3CHCOOH > (CH_3)_2CHCOOH > CH_3COOH > HCOOH}\)",
       r"\(\mathrm{CH_3COOH > (CH_3)_2CHCOOH > (CH_3)_3CCOOH > HCOOH}\)"),
  ["A"],
  p(r"\(K_a \propto \dfrac{-I}{+I}\)",
    img(47, 23, (170, 860, 745, 960), "inductive effect of methyl groups: HCOOH greater than CH3COOH greater than (CH3)2CHCOOH greater than (CH3)3CCOOH in acidity")))

q(48, "Practical Chemistry",
  p(r"Which one of the following reactions does <b>NOT</b> belong to &quot;Lassaigne's test&quot;?"),
  opts(r"\(\mathrm{Na + X \xrightarrow{\Delta} NaX}\)", r"\(\mathrm{2CuO + C \xrightarrow{\Delta} 2Cu + CO_2}\)", r"\(\mathrm{Na + C + N \xrightarrow{\Delta} NaCN}\)", r"\(\mathrm{2Na + S \xrightarrow{\Delta} Na_2S}\)"),
  ["B"],
  p(r"Lassaigne's test \(\rightarrow\) used for the detection of extra elements like N, S, X, P; not used for the detection of carbon and hydrogen.",
    "(1), (3), (4) are used for Lassaigne's test",
    "(2) is not used for Lassaigne's test"))

q(49, "Chemical Kinetics",
  p(r"If the rate constant of reaction is \(0.03\ \mathrm{s^{-1}}\) how much time does it take for \(7.2\ \mathrm{mol\ L^{-1}}\) concentration of the reactant to get reduced to \(0.9\ \mathrm{mol\ L^{-1}}\) ? (<b>Given:</b> \(\log 2 = 0.301\))"),
  opts("210 s", "21.0 s", "69.3 s", "23.1 s"),
  ["C"],
  p(r"Rate constant \(k = 0.03\ \mathrm{sec^{-1}}\), so the reaction is \(1^{st}\) order",
    r"\(C_t = C_o e^{-kt}\)",
    r"\(0.9 = 7.2\, e^{-kt}\)",
    r"\(e^{kt} = (2)^3\); \(kt = \ell n\,(2)^3\)",
    r"\(t = \dfrac{3 \times 0.693}{0.03}\); \(t = 69.3\) sec."))

at(24)

q(50, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<b>Statement I :</b> A hypothetical di-atomic molecule with bond order zero is quite stable.",
    r"<b>Statement II :</b> As bond order increases, the bond length increases.",
    r"In the light of the above statements, choose the <b>most appropriate</b> answer from the options given below:"),
  opts(r"<b>Statement I</b> is true but <b>Statement II</b> is false", r"<b>Statement I</b> is false but <b>Statement II</b> is true", r"<b>Both Statement I and Statement II</b> are true", r"<b>Both Statement I and Statement II</b> are false"),
  ["D"],
  p(r"<b>Statement I</b> \(\Rightarrow\) Zero bond order molecules are unstable",
    r"<b>Statement II</b> \(\Rightarrow\) As bond order increases, bond length decreases.",
    "So both statements I and II are false."))

q(51, "Coordination Compounds",
  p("Out of the following complex compound which of the compound will be having the minimum conductance in solution?"),
  opts(r"\(\mathrm{[Co(NH_3)_6]Cl_3}\)", r"\(\mathrm{[Co(NH_3)_5Cl]Cl}\)", r"\(\mathrm{[Co(NH_3)_3Cl_3]}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2]}\)"),
  ["C", "D"],
  p(r"The fewer the number of ions, the lower the conductance. In the complexes \(\mathrm{[Co(NH_3)_3Cl_3]}\) and \(\mathrm{[Co(NH_3)_4Cl_2]}\) there are no ions, so these are non-conductors."),
  status="NEEDS_REVIEW",
  note="Resonance prints the answer as '3 or 4' (in the paper and in its answer key); both options accepted here. As written, [Co(NH3)4Cl2] is a cationic complex of formula [Co(NH3)4Cl2]+ requiring a counter-ion, so only option 3 (a neutral complex) is strictly a non-conductor; the source solution calls both non-conductors.")

q(52, "Solutions",
  p("Which of the following aqueous solution will exhibit highest boiling point?"),
  opts(r"0.01 M \(\mathrm{Na_2SO_4}\)", r"0.015 M \(\mathrm{C_6H_{12}O_6}\)", "0.01 M Urea", r"0.01 M \(\mathrm{KNO_3}\)"),
  ["A"],
  p(r"The greater the value of \((i \times c)\), the greater the number of particles and the greater the boiling point.",
    r"(1) 0.01 M \(\mathrm{Na_2SO_4}\): \(i \times c = 3 \times 0.01 = 0.03\)",
    r"(2) 0.015 M \(\mathrm{C_6H_{12}O_6}\): \(i \times c = 1 \times 0.015 = 0.015\)",
    r"(3) 0.01 M urea: \(i \times c = 1 \times 0.01 = 0.01\)",
    r"(4) 0.01 M \(\mathrm{KNO_3}\): \(i \times c = 2 \times 0.01 = 0.02\)",
    r"So \(\mathrm{Na_2SO_4}\) exhibits the highest boiling point."))

q(53, "Haloalkanes and Haloarenes",
  p(r"Given below are two statements: one is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    img(53, 24, (170, 1074, 900, 1124), "Assertion (A): 1-iodo-3-methylbutane (skeletal structure) undergoes SN2 reaction faster than 1-chlorobutane (skeletal structure)"),
    r"<b>Reason (R) :</b> Iodine is a better leaving group because of its large size.",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below:"),
  opts(r"<b>A</b> is true but <b>R</b> is false", r"<b>A</b> is false but <b>R</b> is true", r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is the correct explanation of <b>A</b>.", r"Both <b>A</b> and <b>R</b> are true but <b>R</b> is not the correct explanation of <b>A</b>."),
  ["C"],
  p(r"Leaving group tendency order in P.A.S.: \(\mathrm{I > Br > Cl > F}\)",
    r"Large size, weak base"))

at(25)

q(54, "Redox Reactions",
  p(r"Consider the following compounds:",
    r"\(\mathrm{\underline{K}O_2}\), \(\mathrm{H_2\underline{O}_2}\) and \(\mathrm{H_2\underline{S}O_4}\)",
    "The oxidation states of the underlined elements in them are, respectively,"),
  opts(r"+1, &minus;2 and +4", r"+4, &minus;4 and +6", r"+1, &minus;1 and +6", r"+2, &minus;2 and +6"),
  ["C"],
  p(r"\(\mathrm{\underline{K}O_2}\): +1",
    r"\(\mathrm{H_2\underline{O}_2}\): &minus;1",
    r"\(\mathrm{H_2\underline{S}O_4}\): +6"))

q(55, "The d- and f-Block Elements",
  p("Match <b>List-I</b> and <b>List-II</b>",
    r"List-I: A. Haber process; B. Wacker oxidation; C. Wilkinson catalyst; D. Ziegler catalyst",
    r"List-II: I. Fe catalyst; II. \(\mathrm{PdCl_2}\); III. \(\mathrm{[(PPh_3)_3RhCl]}\); IV. \(\mathrm{TiCl_4}\) with \(\mathrm{Al(CH_3)_3}\)",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-I, B-IV, C-III, D-II", "A-I, B-II, C-IV, D-III", "A-II, B-III, C-I, D-IV"),
  ["A"],
  p(r"(A) Haber process \(\rightarrow\) Fe catalyst",
    r"(B) Wacker oxidation \(\rightarrow\) \(\mathrm{PdCl_2}\)",
    r"(C) Wilkinson catalyst \(\rightarrow\) \(\mathrm{[Rh(PPh_3)_3Cl]}\)",
    r"(D) Ziegler catalyst \(\rightarrow\) \(\mathrm{TiCl_4}\) and \(\mathrm{Al(CH_3)_3}\)."))

q(56, "The p-Block Elements",
  p("Given below are two statements:",
    r"<b>Statement-I :</b> Like nitrogen that can form ammonia, arsenic can form arsine.",
    r"<b>Statement-II :</b> Antimony cannot form antimony pentoxide.",
    r"In the light of the above statements, choose the <b>most appropriate</b> answer from the options given below:"),
  opts(r"<b>Statement I</b> is correct but <b>Statement II</b> is incorrect", r"<b>Statement I</b> is incorrect but <b>Statement II</b> is correct", r"<b>Both Statement I and Statement II</b> are correct", r"<b>Both Statement I and Statement II</b> are incorrect"),
  ["A"],
  p(r"<b>Statement-I :</b> Nitrogen forms ammonia and arsenic forms arsine.",
    r"<b>Statement-II :</b> Antimony forms antimony pentaoxide. \(\mathrm{Sb_2O_5} \Rightarrow \mathrm{Sb_4O_{10}}\)",
    "So statement I is correct and statement II is incorrect."))

q(57, "The d- and f-Block Elements",
  p("Given below are two statements:",
    r"<b>Statement-I :</b> Ferromagnetism is considered as an extreme form of paramagnetism",
    r"<b>Statement-II :</b> The number of unpaired electrons in a \(\mathrm{Cr^{2+}}\) ion (Z = 24) is the same as that of a \(\mathrm{Nd^{3+}}\) ion (Z = 60).",
    r"In the light of the above statements, choose the <b>most appropriate</b> answer from the options given below:"),
  opts(r"<b>Statement I</b> is true but <b>Statement II</b> is false", r"<b>Statement I</b> is false but <b>Statement II</b> is true", r"<b>Both Statement I and Statement II</b> are true", r"<b>Both Statement I and Statement II</b> are false"),
  ["A"],
  p("Statement-I is true.",
    r"Statement-II: \(\mathrm{Cr^{2+}} = 3d^4 4s^0\) \(\Rightarrow\) unpaired \(e^-\) = 4",
    r"\(\mathrm{Nd^{3+}} = 4f^3 6s^0\) \(\Rightarrow\) unpaired \(e^-\) = 3"))

at(26)

q(58, "Hydrocarbons",
  p(r"Which one of the following reactions does <b>NOT</b> give benzene as the product?"),
  opts(img(58, 26, (170, 150, 520, 205), "option 1: acetylene H-C triple bond C-H heated in a red hot iron tube at 873 K"),
       img(58, 26, (170, 205, 500, 300), "option 2: benzenediazonium chloride with H2O, warm"),
       img(58, 26, (170, 300, 550, 385), "option 3: sodium benzoate with soda lime, heat"),
       img(58, 26, (170, 385, 460, 450), "option 4: n-hexane with Mo2O3 at 773 K, 10-20 atm")),
  ["B"],
  p(img(58, 26, (170, 490, 570, 800), "reactions: acetylene gives benzene; benzenediazonium chloride with warm water gives phenol; sodium benzoate with soda lime gives benzene; n-hexane with Mo2O3 gives benzene")))

q(59, "Chemical Bonding and Molecular Structure",
  p("Match <b>List-I</b> with <b>List-II</b>",
    r"List-I: A. \(\mathrm{XeO_3}\); B. \(\mathrm{XeF_2}\); C. \(\mathrm{XeOF_4}\); D. \(\mathrm{XeF_4}\)",
    r"List-II: I. \(sp^3d\); linear; II. \(sp^3\); pyramidal; III. \(sp^3d^3\); distorted octahedral; IV. \(sp^3d^2\); square pyramidal",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-II, B-I, C-III, D-IV"),
  ["C"],
  p(r"(A) \(\mathrm{XeO_3}\): \(sp^3\), pyramidal",
    r"(B) \(\mathrm{XeF_2}\): \(sp^3d\), linear",
    r"(C) \(\mathrm{XeOF_4}\): \(sp^3d^2\), square pyramidal",
    r"(D) \(\mathrm{XeF_6}\): \(sp^3d^3\), distorted octahedral"),
  status="NEEDS_REVIEW",
  note="The question lists D as XeF4, but the working (and the matched answer, option 3) uses XeF6 (sp3d3, distorted octahedral). XeF4 is sp3d2 square planar. Source wording kept; answer (3) agrees with the key.")

q(60, "Hydrocarbons",
  p("How many products (including stereoisomers) are expected from monochorination of the following compound?",
    img(60, 26, (170, 1245, 450, 1345), "2-methylbutane, (CH3)2CH-CH2-CH3")),
  opts("5", "6", "2", "3"),
  ["B"],
  p(img(60, 27, (170, 125, 660, 530), "monochlorination of 2-methylbutane with Cl2/hv gives four constitutional products: two primary chlorides and two secondary/tertiary chlorides, two of which are chiral and exist as d and l forms, giving six products in total")))

at(27)

q(61, "Classification of Elements and Periodicity in Properties",
  p("Which of the following statements are true?",
    r"A. Unlike Ga that has a very high melting point. Cs has a very low melting point.",
    r"B. On Pauling scale, the electronegativity values of N and Cl are not the same.",
    r"C. Ar, \(\mathrm{K^{+}}\), \(\mathrm{Cl^{-}}\), \(\mathrm{Ca^{2+}}\) and \(\mathrm{S^{2-}}\) are all isoelectronic species.",
    r"D. The correct order of the first ionization enthalpies of Na, Mg, Al and Si, is Si > Al > Mg > Na.",
    r"E. The atomic radius of Cs is greater than that of Li and Rb.",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("C and D only", "A, C and E only", "A, B and E only", "C and E only"),
  ["D"],
  p("(A) Both Ga and Cs have low melting points.",
    "(B) On the Pauling scale both N and Cl have the same electronegativity.",
    r"(C) Ar, \(\mathrm{K^{+}}\), \(\mathrm{Ca^{2+}}\), \(\mathrm{Cl^{-}}\), \(\mathrm{S^{2-}}\) are all isoelectronic.",
    r"(D) Order of \(1^{st}\) IE = Si > Mg > Al > Na.",
    "(E) Atomic radius of Cs is greater than Li and Rb.",
    "So only (C) and (E) are correct."))

q(62, "Thermodynamics",
  p(r"The standard heat of formation, in kcal/mol of \(\mathrm{Ba^{2+}}\) is :",
    r"[Given : standard heat of formation of \(\mathrm{SO_4^{2-}}\) ion (aq) = &minus;216 kcal/mol, standard heat of crystallisation of \(\mathrm{BaSO_4}\)(s) = &minus;4.5 kcal/mol, standard heat of formation of \(\mathrm{BaSO_4}\)(s) = &minus;349 kcal/mol"),
  opts("+133.0", "+220.5", "&minus;128.5", "&minus;133.0"),
  ["C"],
  p(r"\(\mathrm{Ba^{2+}(aq) + SO_4^{2-}(aq) \longrightarrow BaSO_4(s)}\)  \(\Delta H = \Delta H_{crystallize}\)",
    r"\(\Delta H_{crystallize}\,(\mathrm{BaSO_4, s}) = \Delta H^\circ_f(\mathrm{BaSO_4(s)}) - \Delta H^\circ_f(\mathrm{Ba^{2+}}) - \Delta H^\circ_f(\mathrm{SO_4^{2-}})\)",
    r"\(-4.5 = -349 - \Delta H^\circ_f(\mathrm{Ba^{2+}}) - [-216]\)",
    r"\(\Delta H^\circ_f(\mathrm{Ba^{2+}, aq}) = -349 + 216 + 4.5 = -128.5\) kCal/mol"))

q(63, "Solutions",
  p("Match <b>List-I</b> with <b>List-II</b>",
    "List-I (Example): A. Humidity; B. Alloys; C. Amalgams; D. Smoke",
    "List-II (Type of Solution): I. Solid in solid; II. Liquid in gas; III. Solid in gas; IV. Liquid in solid",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("A-III, B-I, C-IV, D-II", "A-III, B-II, C-I, D-IV", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"),
  ["D"],
  p("(A) Humidity: Liquid in gas",
    "(B) Alloys: Solid in solid",
    "(C) Amalgams: Liquid in solid",
    "(D) Smoke: Solid in gas"))

at(28)

q(64, "Thermodynamics",
  p(r"\(\mathrm{C(s) + 2H_2(g) \rightarrow CH_4(g)}\) ; \(\Delta H = -74.8\ \mathrm{kJ\ mol^{-1}}\)",
    "Which of the following diagrams gives an accurate representation of the above reaction?",
    r"[R \(\rightarrow\) reactants; P \(\rightarrow\) products]"),
  opts(img(64, 28, (198, 370, 470, 525), "option 1: energy profile in which P lies below R and the 74.8 kJ/mol arrow measures the barrier height from R to the top of the peak"),
       img(64, 28, (630, 370, 920, 525), "option 2: energy profile in which P lies above R, with 74.8 marked between R level and P level"),
       img(64, 28, (190, 565, 490, 715), "option 3: energy profile in which P lies below R, with 74.8 marked as the drop between the R level and the P level"),
       img(64, 28, (630, 565, 920, 715), "option 4: energy profile in which P lies below R, with the 74.8 arrow measuring the barrier height from R to the top of the peak")),
  ["C"],
  p(r"\(\mathrm{C(s) + 2H_2(g) \longrightarrow CH_4(g)}\)  \(\Delta H = -74.8\) kJ/mol",
    "This reaction is exothermic",
    img(64, 28, (180, 840, 490, 1015), "energy profile of an exothermic reaction: products P lie 74.8 kJ/mol below reactants R")))

q(65, "Biomolecules",
  p("Sugar 'X'",
    "A. is found in honey",
    "B. is a keto sugar",
    r"C. exists in \(\alpha\) and \(\beta\) - anomeric forms.",
    "D. is leavorotatory",
    "'X' is :"),
  opts("Maltose", "Sucrose", "D-Glucose", "D-Fructose"),
  ["D"],
  p("(1) is found in honey",
    "(2) is a keto sugar",
    r"(3) exists in \(\alpha\) and \(\beta\) - anomeric forms.",
    "(4) is leavorotatory"),
  note="The printed working restates properties A to D against the options rather than naming the sugar; the answer is D-Fructose (found in honey, keto sugar, anomeric forms, laevorotatory).")

at(29)

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Total number of possible isomers (both structural as well as stereoisomers) of cyclic ethers of molecular formula \(\mathrm{C_4H_8O}\) is :"),
  opts("10", "11", "6", "8"),
  ["A"],
  p(img(66, 29, (170, 215, 560, 500), "the cyclic ethers of C4H8O: tetrahydrofuran (1), 2-methyloxetane (2 stereoisomers), 3-methyloxetane (1), 2-ethyloxirane (2 stereoisomers), 2,2-dimethyloxirane (1) and 2,3-dimethyloxirane (3 stereoisomers)"),
    "Total = 10"))

q(67, "Equilibrium",
  p(r"For the reaction \(\mathrm{A(g) \rightleftharpoons 2B(g)}\), the backward reaction rate constant is higher than the forward reaction rate constant by a factor of 2500, at 1000 K.",
    r"[Given : \(R = 0.0831\ \mathrm{L\ atm\ mol^{-1}\ K^{-1}}\)] \(K_p\) for the reaction at 1000 K is"),
  opts("0.033", "0.021", "83.1", r"\(2.077 \times 10^5\)"),
  ["A"],
  p(r"\(\mathrm{A(g)} \underset{K_b}{\overset{K_f}{\rightleftharpoons}} \mathrm{2B(g)}\)   \(K_C = \dfrac{K_f}{K_b} = \dfrac{1}{2500}\)",
    r"\(K_p = K_C (RT)^{\Delta n}\)",
    r"\(= \dfrac{1}{2500}\,[0.083 \times 1000]^1\)",
    r"\(= \dfrac{83}{2500} = 0.033\) atm"))

q(68, "Structure of Atom",
  p(r"The ratio of the wavelength of the light absorbed by a Hydrogen atom when it undergoes \(n = 2 \rightarrow n = 3\) and \(n = 4 \rightarrow n = 6\) transitions, respectively, is."),
  opts(r"\(\dfrac{1}{9}\)", r"\(\dfrac{1}{4}\)", r"\(\dfrac{1}{36}\)", r"\(\dfrac{1}{16}\)"),
  ["B"],
  p(r"\((\Delta E)_{2 \rightarrow 3} = 13.6\left[\dfrac{1}{4} - \dfrac{1}{9}\right] = 13.6 \times \dfrac{5}{36}\)",
    r"\((\Delta E)_{4 \rightarrow 6} = 13.6\left[\dfrac{1}{16} - \dfrac{1}{36}\right] = 13.6 \times \left[\dfrac{20}{36 \times 16}\right]\)",
    r"\(\dfrac{(\Delta E)_{2 \rightarrow 3}}{(\Delta E)_{4 \rightarrow 6}} = \dfrac{5}{36} \times \dfrac{36 \times 16}{20} = \dfrac{4}{1}\)",
    r"As energy absorbed \(\propto \dfrac{1}{\lambda}\)",
    r"So ratio of wavelength absorbed \(= \dfrac{1}{4}\)"))

at(30)

q(69, "Electrochemistry",
  p(r"If the molar conductivity (\(\Lambda_m\)) of a 0.050 mol \(\mathrm{L^{-1}}\) solution of a monobasic weak acid is 90 \(\mathrm{S\ cm^2\ mol^{-1}}\), its extent (degree) of dissociation will be [Assume \(\Lambda^\circ_+ = 349.6\ \mathrm{S\ cm^2\ mol^{-1}}\) and \(\Lambda^\circ_- = 50.4\ \mathrm{S\ cm^2\ mol^{-1}}\)]"),
  opts("0.225", "0.215", "0.115", "0.125"),
  ["A"],
  p(r"\(\lambda^C_M = 90\ \mathrm{S\,cm^2\,mol^{-1}}\)",
    r"\(\lambda^\infty_M = \lambda^\infty_M(+) + \lambda^\infty_M(-) = 349.6 + 50.4 = 400\)",
    r"\(\alpha = \dfrac{\lambda^C_M}{\lambda^\infty_M} = \dfrac{90}{400} = \dfrac{9}{40} = 0.225\)"))

q(70, "Solutions",
  p("5 moles of liquid X and 10 moles of liquid Y make a solution having a vapour pressure of 70 torr. The vapour pressures of pure X and Y are 63 torr and 78 torr respectively: Which of the following is true regarding the described solution ?"),
  opts("The solution is ideal.", "The solution has volume greater than the sum of individual volumes:", "The solution shows positive deviation.", "The solution shows negative deviation."),
  ["D"],
  p(r"\(n_x = 5\) mole and \(n_y = 10\)",
    r"\(P_{Total} = 70\) torr",
    r"\(P^0_x = 63\) torr",
    r"\(P^0_y = 78\) torr",
    r"\(P^1_{Total} = P^0_A X_x + P^0_B X_y\)",
    r"\(= 63 \times \dfrac{5}{15} + 78 \times \dfrac{10}{15}\)",
    r"\(= 21 + 52 = 73\)",
    r"As \(P_{Total} \lt (P^0_A X_x + P^0_B X_y)\)",
    "So it shows negative deviation"))

q(71, "Some Basic Concepts of Chemistry",
  p("Among the following, choose the ones with equal number of atoms.",
    r"A. 212 g of \(\mathrm{Na_2CO_3}\) (s) [molar mass = 106 g]",
    r"B. 248 g \(\mathrm{Na_2O}\) (s) [molar mass = 62 g]",
    r"C. 240 g of NaOH (s) [molar mass = 40 g]",
    r"D. 12 g \(\mathrm{H_2}\) (g) [molar mass = 2 g]",
    r"E. 220 g of \(\mathrm{CO_2}\) (g) [molar mass = 44 g]",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("B, C, and D only", "B, D, and E only", "A, B, and C only", "A, B, and D only"),
  ["D"],
  p(r"(A) 212 g \(\mathrm{Na_2CO_3}\): \(6 \times \left[\dfrac{212}{106}\right] N_A = 12 N_A\)",
    r"(B) 248 g \(\mathrm{Na_2O}\): \(3 \times \left[\dfrac{248}{62}\right] N_A = 12 N_A\)",
    r"(C) 240 g NaOH: \(3 \times \left[\dfrac{240}{40}\right] N_A = 18 N_A\)",
    r"(D) 12 g \(\mathrm{H_2}\)(g): \(2 \times \left[\dfrac{12}{2}\right] N_A = 12 N_A\)",
    r"(E) 220 g \(\mathrm{CO_2}\)(g): \(3 \times \left[\dfrac{220}{44}\right] N_A = 15 N_A\)",
    "So A, B, D have the same number of atoms"))

at(31)

q(72, "Coordination Compounds",
  p("Which of the following are paramagnetic?",
    r"A. \(\mathrm{[NiCl_4]^{2-}}\)",
    r"B. \(\mathrm{Ni(CO)_4}\)",
    r"C. \(\mathrm{[Ni(CN)_4]^{2-}}\)",
    r"D. \(\mathrm{[Ni(H_2O)_6]^{2+}}\)",
    r"E. \(\mathrm{Ni(PPh_3)_4}\)",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("A and D only", "A, D and E only", "A and C only", "B and E only"),
  ["A"],
  p(r"\(\mathrm{[NiCl_4]^{2-}}\), \(\mathrm{[Ni(H_2O)_6]^{2+}}\) \(\rightarrow\) W.F.L. (weak field ligands)",
    r"\(\mathrm{Ni^{2+}}\) \(\rightarrow\) [Ar]\(3d^8\) with two unpaired electrons: Paramagnetic",
    r"\(\mathrm{[Ni(CO)_4]}\), \(\mathrm{[Ni(PPh_3)_4]}\)",
    r"\(\mathrm{Ni^0}\) \(\rightarrow\) [Ar]\(4s^2 3d^8\) or \(3d^{10}\): Diamagnetic",
    r"\(\mathrm{[Ni(CN)_4]^{2-}}\) \(\rightarrow\) S.F.L. (strong field ligand)",
    r"\(\mathrm{Ni^{2+}}\) \(\rightarrow\) [Ar]\(3d^8\) with all electrons paired: Diamagnetic"))

q(73, "Chemical Kinetics",
  p(r"If the half-life (\(t_{1/2}\)) for a first order reaction is 1 minute, time required for 99.9% completion of the reaction is closest to:"),
  opts("5 minutes", "10 minutes", "2 minutes", "4 minutes"),
  ["B"],
  p(r"\(t_{x\%} = \dfrac{2.303}{k}\log_{10}\left(\dfrac{100}{100 - x}\right)\)",
    r"\(\Rightarrow \dfrac{t_{99.9\%}}{t_{50\%}} = \dfrac{\log_{10}\left(\frac{100}{100 - 99.9}\right)}{\log_{10}\left(\frac{100}{100 - 50}\right)} = \dfrac{\log_{10}(10)}{\log_{10}(2)}\)",
    r"\(\Rightarrow \dfrac{t_{99.9\%}}{t_{50\%}} = \dfrac{1}{0.3010} \Rightarrow t_{99.9\%} \approx 10 \times t_{50\%}\)",
    r"\(\Rightarrow t_{99.9\%} = 10 \times 1 = 10\) min."),
  note="The question text is printed as 'closest 10:' in the source; read as 'closest to:' (the options are in minutes).")

q(74, "Structure of Atom",
  p(r"Energy and radius of first Bohr orbit of \(\mathrm{He^+}\) and \(\mathrm{Li^{2+}}\) are",
    r"[Given \(R_H = 2.18 \times 10^{-18}\) J, \(a_0 = 52.9\) pm]"),
  opts(r"\(E_n(\mathrm{Li^{2+}}) = 19.62 \times 10^{-16}\) J; \(r_n(\mathrm{Li^{2+}}) = 17.6\) pm; \(E_n(\mathrm{He^+}) = 8.72 \times 10^{-16}\) J; \(r_n(\mathrm{He^+}) = 26.4\) pm;",
       r"\(E_n(\mathrm{Li^{2+}}) = -8.72 \times 10^{-16}\) J; \(r_n(\mathrm{Li^{2+}}) = 17.6\) pm; \(E_n(\mathrm{He^+}) = -19.62 \times 10^{-16}\) J; \(r_n(\mathrm{He^+}) = 17.6\) pm",
       r"\(E_n(\mathrm{Li^{2+}}) = -19.62 \times 10^{-18}\) J; \(r_n(\mathrm{Li^{2+}}) = 17.6\) pm; \(E_n(\mathrm{He^+}) = -8.72 \times 10^{-18}\) J; \(r_n(\mathrm{He^+}) = 26.4\) pm",
       r"\(E_n(\mathrm{Li^{2+}}) = -8.72 \times 10^{-18}\) J; \(r_n(\mathrm{Li^{2+}}) = 26.4\) pm; \(E_n(\mathrm{He^+}) = -19.62 \times 10^{-18}\) J; \(r_n(\mathrm{He^+}) = 17.6\) pm"),
  ["C"],
  p(r"\(E_n = -2.18 \times 10^{-18}\left(\dfrac{Z^2}{n^2}\right)\) J",
    r"so, \(\dfrac{E_{Li^{2+}}}{E_H} = \left(\dfrac{Z_1}{Z_2}\right)^2 \times \left(\dfrac{n_2}{n_1}\right)^2 = \left(\dfrac{3}{1}\right)^2 \times \left(\dfrac{1}{1}\right)^2\)",
    r"\(E_{Li^{2+}} = 9 \times E_H = 9 \times (-2.18 \times 10^{-18}\ \mathrm{J}) = -19.62 \times 10^{-18}\) J",
    r"\(r_n = 0.529\,\dfrac{n^2}{Z}\)",
    r"\(\dfrac{r_{Li^{2+}}}{r_n} = \left(\dfrac{n_1}{n_2}\right)^2 \times \left(\dfrac{Z_2}{Z_1}\right)\) \(\Rightarrow \dfrac{r_{Li^{2+}}}{52.9} = \dfrac{1}{3} \Rightarrow r_{Li^{2+}} = \dfrac{52.9}{3} = 17.63\) pm",
    r"\(\dfrac{E_{He^+}}{E_H} = \left(\dfrac{Z_1}{Z_2}\right)^2 \times \left(\dfrac{n_2}{n_1}\right)^2 = \left[\left(\dfrac{2}{1}\right)^2 \times \left(\dfrac{1}{1}\right)^2\right] \Rightarrow E_{He^+} = 4 \times E_H = 4 \times (-2.18 \times 10^{-18}\ \mathrm{J}) = -8.72 \times 10^{-18}\) J.",
    r"\(\dfrac{r_{He^+}}{r_H} = \left(\dfrac{n_1}{n_2}\right)^2 \times \left(\dfrac{Z_2}{Z_1}\right) = \left(\dfrac{1}{1}\right)^2 \times \left(\dfrac{1}{2}\right)\)",
    r"\(r_{He^+} = \dfrac{r_H}{2} = \dfrac{52.9}{2} = 26.45\)"))

at(32)

q(75, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Among the given compounds I-III, the correct order of bond dissociation energy of C-H bond marked with * is :",
    img(75, 32, (170, 905, 500, 1046), "I: benzene with a marked C-H; II: phenylacetylene with the marked terminal alkyne C-H; III: cyclopropene with the marked CH2 hydrogen")),
  opts("III > II > I", "II > III > I", "II > I > III", "I > II > III"),
  ["C"],
  p(img(75, 32, (170, 1160, 720, 1325), "marked C-H bond hybridisation: benzene sp2 (33.33% s), phenylacetylene sp (50% s), cyclopropene CH2 sp3 (25% s)"),
    r"bond strength \(\propto\) S%"))

at(33)

q(76, "Some Basic Concepts of Chemistry",
  p("Dalton's Atomic theory could not explain which of the following?"),
  opts("Law of multiple proportion", "Law of gaseous volume", "Law of conservation of mass", "Law of constant proportion"),
  ["B"],
  p("Dalton's Atomic theory explained laws of chemical combinations. It could not explain law of gaseous volume."))

q(77, "Chemical Bonding and Molecular Structure",
  p("Identify the correct orders against the property mentioned",
    r"A. \(\mathrm{H_2O > NH_3 > CHCl_3}\) &ndash;dipole moment",
    r"B. \(\mathrm{XeF_4 > XeO_3 > XeF_2}\) &ndash; number of lone pairs on central atom",
    r"C. O&ndash;H > C&ndash;H > N&ndash;O &ndash; bond length",
    r"D. \(\mathrm{N_2 > O_2 > H_2}\) &ndash; bond enthalpy",
    "Choose answer from the options given below:"),
  opts("A, C only", "B, C only", "A, D only", "B, D only"),
  ["C"],
  p(r"(A) Order of dipole moment = \(\mathrm{H_2O > NH_3 > CHCl_3}\)",
    r"(B) No. of lone pairs on central atom \(\Rightarrow\) \(\mathrm{XeF_2}\) (3), \(\mathrm{XeF_4}\) (2), \(\mathrm{XeO_3}\) (1)",
    r"(C) Bond length order = N&ndash;O (136 pm) > C&ndash;H (107 pm) > O&ndash;H (96 pm)",
    r"(D) Bond enthalpy \(\Rightarrow\) \(\mathrm{N_2 > O_2 > H_2}\)",
    "A and D are correct"))

q(78, "Biomolecules",
  p("Match List I with List II.",
    "List I (Name of Vitamin): A. Vitamin B<sub>12</sub>; B. Vitamin D; C. Vitamin B<sub>2</sub>; D. Vitamin B<sub>6</sub>",
    "List II (Deficiency disease): I. Cheilosis; II. Convulsions; III. Rickets; IV. Pernicious anaemia",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("A-II, B-III, C-I, D-IV", "A-IV, B-III, C-II, D-I", "A-I, B-III, C-II, D-IV", "A-IV, B-III, C-I, D-II"),
  ["D"],
  p("Based on NCERT Theory."))

q(79, "Amines",
  p("The correct order of decreasing basic strength of the given amines is"),
  opts("N-ethylethanamine > ethanamine > N-methylaniline > benzenamine",
       "benzenamine > ethanamine > N-methylaniline > N-ethylethanamine",
       "N-methylaniline > benzenamine > ethanamine > N-ethylethanamine",
       "N-ethylethanamine > ethanamine > benzenamine > N-methylaniline"),
  ["A"],
  p(r"Basic strength increases by localised lone pair and +I effect.",
    img(79, 33, (170, 1210, 620, 1335), "aniline and N-methylaniline: the lone pair is delocalised in both compounds; the methyl group of N-methylaniline has a +I effect"),
    "lone pair delocalized in both compounds.",
    r"\(\mathrm{C_2H_5{-}NH{-}C_2H_5}\) (2&deg;) and \(\mathrm{C_2H_5{-}NH_2}\) (1&deg;): lone pair localised",
    r"2&deg; is more basic than 1&deg; amine"))

at(34)

q(80, "Coordination Compounds",
  p("The correct order of the wavelength of light absorbed by the following complexes is,",
    r"A. \(\mathrm{[Co(NH_3)_6]^{3+}}\)  B. \(\mathrm{[Co(CN)_6]^{3-}}\)  C. \(\mathrm{[Cu(H_2O)_4]^{2+}}\)  D. \(\mathrm{[Ti(H_2O)_6]^{3+}}\)",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("C &lt; D &lt; A &lt; B", "C &lt; A &lt; D &lt; B", "B &lt; D &lt; A &lt; C", "B &lt; A &lt; D &lt; C"),
  ["D"],
  p(r"Wavelength of light absorbed (nm): (A) \(\mathrm{[Co(NH_3)_6]^{3+}}\): 475; (B) \(\mathrm{[Co(CN)_6]^{3-}}\): 310; (C) \(\mathrm{[Cu(H_2O)_4]^{2+}}\): 600; (D) \(\mathrm{[Ti(H_2O)_6]^{3+}}\): 498",
    r"So the order of wavelength of light absorbed \(\Rightarrow\) B &lt; A &lt; D &lt; C"))

q(81, "Hydrocarbons",
  p(r"Which of the following compounds <u><b>does not</b></u> decolourize bromine water ?"),
  opts(img(81, 34, (170, 595, 360, 660), "styrene, benzene ring with a CH=CH2 group"),
       img(81, 34, (415, 595, 545, 660), "aniline, benzene ring with an NH2 group"),
       img(81, 34, (600, 595, 695, 660), "cyclohexane ring"),
       img(81, 34, (850, 595, 965, 660), "phenol, benzene ring with an OH group")),
  ["C"],
  p(img(81, 34, (170, 690, 580, 1215), "phenol and aniline with Br2/H2O give the white precipitates of 2,4,6-tribromophenol and 2,4,6-tribromoaniline; styrene with bromine water gives the colourless bromohydrin; cyclohexane shows no reaction")))

q(82, "Amines",
  p("Predict the major product 'P' in the following sequence of reactions-",
    img(82, 34, (170, 1265, 600, 1345), "1-methylcyclopentene treated with (i) HBr, benzoyl peroxide, (ii) KCN, (iii) Na(Hg)/C2H5OH gives P (major)")),
  opts(img(82, 35, (200, 130, 340, 225), "option 1: cyclopentane with a CH3 group and an NC group on adjacent carbons"),
       img(82, 35, (385, 140, 550, 225), "option 2: cyclopentane with CH3 and NC both on the same carbon"),
       img(82, 35, (630, 140, 790, 225), "option 3: (2-methylcyclopentyl)methanamine"),
       img(82, 35, (850, 140, 1010, 225), "option 4: (1-methylcyclopentyl)methanamine")),
  ["C"],
  p(img(82, 35, (170, 255, 580, 480), "1-methylcyclopentene with HBr and benzoyl peroxide gives 2-bromo-1-methylcyclopentane (anti-Markovnikov); KCN gives the nitrile; Na(Hg)/C2H5OH reduction gives (2-methylcyclopentyl)methanamine")))

at(35)

q(83, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List I with List II",
    r"List I (Mixture): A. \(\mathrm{CHCl_3 + C_6H_5NH_2}\); B. Crude oil in petroleum industry; C. Glycerol from spent-lye; D. Aniline &ndash; water",
    "List II (Method of Separation): I. Distillation under reduced pressure; II. Steam distillation; III. Fractional distillation; IV. Simple distillation",
    "Choose the <b>correct</b> answer from the options given below:"),
  opts("A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"),
  ["C"],
  p("Based on NCERT Theory."))

q(84, "Classification of Elements and Periodicity in Properties",
  p("Which among the following electronic configurations belong to main group elements?",
    r"A. \(\mathrm{[Ne]3s^1}\)",
    r"B. \(\mathrm{[Ar]3d^3 4s^2}\)",
    r"C. \(\mathrm{[Kr]4d^{10} 5s^2 5p^5}\)",
    r"D. \(\mathrm{[Ar]3d^{10} 4s^1}\)",
    r"E. \(\mathrm{[Rn]5f^0 6d^2 7s^2}\)",
    "Choose answer from the option given below :"),
  opts("D and E only", "A, C and D only", "B and E only", "A and C only"),
  ["D"],
  p("s and p block elements are called representative or main group elements.",
    r"(A) \(\mathrm{[Ne]3s^1}\): s block element",
    r"(B) \(\mathrm{[Ar]3d^3 4s^2}\): d block element",
    r"(C) \(\mathrm{[Kr]4d^{10}5s^2 5p^5}\): p block element",
    r"(D) \(\mathrm{[Ar]3d^{10}4s^1}\): d block element",
    r"(E) \(\mathrm{[Rn]5f^0 6d^2 7s^2}\): f block element",
    "So A and C are main group elements."))

at(36)

q(85, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following compounds can exist as cis-trans isomers?"),
  opts("1, 1-Dimethylcyclopropane", "1, 2-Dimethylcyclohexane", "Pent-1-ene", "2-Methylhex-2-ene"),
  ["B"],
  p("(1) Geometrical isomerism arises due to the presence of a double bond or a ring structure.",
    "(2) Different groups should be attached at each doubly bonded atom or ring carbon atom.",
    img(85, 36, (170, 268, 900, 435), "(i) 1,1-dimethylcyclopropane (not GI); (ii) 1,2-dimethylcyclohexane (GI); (iii) pent-1-ene, CH3-CH2-CH2-CH=CH2 (not GI); (iv) 2-methylhex-2-ene (not GI)")))

q(86, "Equilibrium",
  p(r"Phosphoric acid ionizes in three steps with their ionization constant values \(K_{a_1}, K_{a_2}\) and \(K_{a_3}\), respectively, while K is the overall ionization constant. Which of the following statements are true?",
    r"A. \(\log K = \log K_{a_1} + \log K_{a_2} + \log K_{a_3}\)",
    r"B. \(\mathrm{H_3PO_4}\) is a stronger acid than \(\mathrm{H_2PO_4^-}\) and \(\mathrm{HPO_4^{2-}}\)",
    r"C. \(K_{a_1} > K_{a_2} > K_{a_3}\)",
    r"D. \(K_{a_1} = \dfrac{K_{a_3} + K_{a_2}}{2}\)",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("B, C and D only", "A, B and C only", "A and B only", "A and C only"),
  ["B"],
  p(r"\(\mathrm{H_3PO_4 \rightleftharpoons H^+ + H_2PO_4^-}\)  (\(K_{a_1}\))",
    r"\(\mathrm{H_2PO_4^- \rightleftharpoons H^+ + HPO_4^{2-}}\)  (\(K_{a_2}\))",
    r"\(\mathrm{HPO_4^{2-} \rightleftharpoons H^+ + PO_4^{3-}}\)  (\(K_{a_3}\))",
    r"\(\mathrm{H_3PO_4 \rightleftharpoons 3H^+ + PO_4^{3-}}\)  (\(K_a\))",
    r"\(K_a = K_{a_1} \cdot K_{a_2} \cdot K_{a_3}\)",
    r"\(\log_{10}(K_a) = \log_{10}(K_{a_1}) + \log_{10}(K_{a_2}) + \log_{10}(K_{a_3})\)",
    r"For a polyprotic acid: \(K_{a_1} > K_{a_2} > K_{a_3}\)"))

q(87, "Practical Chemistry",
  p("Match List I with List II",
    r"List (Ion): A. \(\mathrm{Co^{2+}}\); B. \(\mathrm{Mg^{2+}}\); C. \(\mathrm{Pb^{2+}}\); D. \(\mathrm{Al^{3+}}\)",
    "List II (Group Number in Cation Analysis): I. Group-I; II. Group-III; III. Group-IV; IV. Group-VI",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("A-III, B-II, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"),
  ["D"],
  p(r"(A) \(\mathrm{Co^{2+}}\): IV<sup>th</sup> group",
    r"(B) \(\mathrm{Mg^{2+}}\): VI<sup>th</sup> group",
    r"(C) \(\mathrm{Pb^{2+}}\): I<sup>st</sup> group",
    r"(D) \(\mathrm{Al^{3+}}\): III group"))

at(37)

q(88, "Equilibrium",
  p(r"Higher yield of NO in \(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}\) can be obtained at",
    r"[\(\Delta H\) of the reaction = + 180.7 kJ \(\mathrm{mol^{-1}}\)]",
    "A. higher temperature",
    "B. lower temperature",
    r"C. higher concentration of \(\mathrm{N_2}\)",
    r"D. higher concentration of \(\mathrm{O_2}\)"),
  opts("B, C, D only", "A, C, D only", "A, D only", "B, C only"),
  ["B"],
  p(r"\(\mathrm{N_2 + O_2 \rightleftharpoons 2NO(g)}\), \(\Delta H > 0\).",
    "On increasing temperature, reaction will go in forward direction.",
    "On increasing concentration of reactant, reaction will go in forward direction."))

q(89, "Amines",
  p("Given below are two statements:",
    r"<b>Statement I:</b> Benzenediazonium salt is prepared by the reaction of aniline with nitrous acid at 273-278 K. It decomposes easily in the dry state.",
    r"<b>Statement II:</b> Insertion of iodine into the benzene ring is difficult and hence iodobenzene is prepared through the reaction of benzenediazonium salt with KI.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II correct", "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["C"],
  p(img(89, 37, (170, 735, 600, 940), "aniline with HNO2 at 273-278 K gives benzenediazonium chloride; the diazonium salt with KI gives iodobenzene")))

q(90, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product of the following reaction is",
    img(90, 37, (170, 985, 610, 1090), "4-oxo-4-phenylbutanenitrile (PhCO-CH2-CH2-CN) treated with (i) CH3MgBr (excess), (ii) H3O+")),
  opts(img(90, 37, (200, 1085, 450, 1205), "option 1: the diol in which both the ketone and the nitrile carbon have become tertiary alcohols carrying two methyl groups"),
       img(90, 37, (635, 1085, 900, 1200), "option 2: the diketone PhCO-CH2-CH2-CO-CH3"),
       img(90, 37, (205, 1205, 450, 1310), "option 3: tertiary alcohol from the ketone (Ph, CH3, OH) with the nitrile group left unchanged"),
       img(90, 37, (640, 1205, 900, 1315), "option 4: tertiary alcohol (Ph, CH3, OH) on the former ketone carbon and a methyl ketone at the end of the chain")),
  ["D"],
  p(img(90, 38, (170, 125, 600, 600), "excess CH3MgBr adds to the ketone to give the magnesium alkoxide and to the nitrile to give the imine salt C(CH3)=NMgBr; H3O+ then gives the tertiary alcohol with a methyl ketone, plus Mg(OH)Br and NH3")))

paper.save()
