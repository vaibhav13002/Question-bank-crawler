"""8 Apr 2023 Shift 2, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-08-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Practical Chemistry",
  p("Given below are two statements:",
    "<strong>Statement – I :</strong> In redox titration, the indicators used are sensitive to change in pH of the solution.",
    "<strong>Statement – II :</strong> In acid-base titration, the indicators used are sensitive to change in oxidation potential.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Both Statement I and Statement II are incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect"),
  ["A"],
  p("(I) In redox titration indicators are sensitive to change in oxidation potential.",
    "(II) In acid-base titration, indicators are used which are sensitive to pH."))

q(62, "General Principles and Processes of Isolation of Elements",
  p(r"In Hall – Heroult process, the following is used for reducing \(\mathrm{Al_2O_3}\) :"),
  opts(r"\(\mathrm{CaF_2}\)", r"\(\mathrm{Na_3AlF_6}\)", "Graphite", "Magnesium"),
  ["C"],
  p("<strong>Electrolytic reduction (Hall-Heroult process) :</strong>",
    r"The purified \(\mathrm{Al_2O_3}\) is mixed with \(\mathrm{Na_3AlF_6}\) (cryolite) or \(\mathrm{CaF_2}\) (fluorspar) which lowers the melting point of the mixture and brings conductivity. The fused matrix is electrolysed. Steel cathode and graphite anode are used. <strong>The graphite anode is useful here for reduction to the metal. The overall reaction may be taken as :</strong> \(\mathrm{2Al_2O_3 + 3C \longrightarrow 4Al + 3CO_2}\)",
    "<strong>The electrolysis of the molten mass is carried out in an electrolytic cell using carbon electrodes. In Hall-Heroult process graphite acts as reducing agent</strong>"))

q(63, "Hydrogen",
  p(r"Which of the following can reduce decomposition of \(\mathrm{H_2O_2}\) on exposure to light"),
  opts("Alkali", "Dust", "Urea", "Glass containers"),
  ["C"],
  p(r"\(\mathrm{H_2O_2}\) decomposes slowly on exposure to light.",
    r"\(\mathrm{2H_2O_2(l) \rightarrow 2H_2O(l) + O_2(g)}\)",
    "In the presence of metal surfaces or traces of alkali (present in glass containers), the above reaction is catalysed. It is, therefore, stored in wax-lined glass or plastic vessels in dark. <strong>Urea can be added as a stabiliser.</strong> It is kept away from dust because dust can induce explosive decomposition of the compound"))

at(3)

q(64, "Chemical Kinetics",
  p("The correct reaction profile diagram for a positive catalyst reaction."),
  opts(img(64, 3, (195, 150, 470, 345), "energy against reaction coordinate from reactant to product: the dashed curve labelled 'With catalyst' has a higher peak than the solid curve labelled 'Without catalyst'"),
       img(64, 3, (635, 150, 895, 345), "energy against reaction coordinate from reactant to product: the solid curve 'Without catalyst' has a higher peak than the dashed curve 'With catalyst'"),
       img(64, 3, (200, 360, 470, 535), "energy against reaction coordinate: the curve 'Without catalyst' has a higher peak, but the 'With catalyst' curve ends at a different product level, shown with two product labels"),
       img(64, 3, (635, 350, 900, 535), "energy against reaction coordinate: the 'With catalyst' curve has a higher peak than the 'Without catalyst' curve and ends at a separate, higher product level")),
  ["B"],
  p(r"A catalyst drives the reaction through a low energy path and hence \(E_a\) is less. That is, the function of the catalyst is to lower down the activation energy.",
    r"\(E_a\) = Energy of activation in absence of catalyst.",
    r"\(E'_a\) = Energy of activation in presence of catalyst.",
    r"\(E_a - E'_a\) = lowering of activation energy by catalyst."))

q(65, "Amines",
  p("The product (P) formed from the following multistep reaction is:",
    img(65, 3, (170, 770, 670, 880), "4-nitrotoluene (para-methylnitrobenzene) treated with (i) Br2, (ii) H2/Pd, (iii) NaNO2, HCl, 0 degrees C, (iv) H3PO2, to give product P")),
  opts(img(65, 3, (195, 900, 375, 1010), "3-bromotoluene: a benzene ring with CH3 and Br in meta positions"),
       img(65, 3, (560, 880, 735, 1025), "2-bromotoluene: a benzene ring with CH3 and Br on adjacent carbons"),
       img(65, 3, (195, 1025, 375, 1135), "a benzene ring with CH3, OH and Br: OH ortho to Br and para to CH3"),
       img(65, 3, (560, 1025, 735, 1135), "a benzene ring with CH3, Br and OH: Br ortho to CH3, OH meta to CH3")),
  ["B"],
  p(img(65, 3, (165, 1195, 1060, 1395), "4-nitrotoluene with Br2 gives 2-bromo-4-nitrotoluene (Br ortho to CH3); H2/Pd reduces NO2 to NH2; NaNO2/HCl gives the diazonium chloride; C2H5OH (H3PO2) removes the diazonium group to give 2-bromotoluene")))

at(4)

q(66, "The s-Block Elements",
  p("For a good quality cement, the ratio of lime to the total of the oxides of Si, Al and Fe should be as close as to"),
  opts("1", "2", "4", "3"),
  ["B"],
  p(r"For a good quality cement, the ratio of silica (\(\mathrm{SiO_2}\)) to alumina (\(\mathrm{Al_2O_3}\)) should be between 2.5 and 4 and <strong>the ratio of lime (CaO) to the total of the oxides of silicon (\(\mathrm{SiO_2}\)) aluminium (\(\mathrm{Al_2O_3}\)) and iron (\(\mathrm{Fe_2O_3}\)) should be as close as possible to 2</strong>."))

q(67, "Structure of Atom",
  p("Henry Moseley studied characteristic X-ray spectra of elements. The graph which represents his observation correctly is",
    r"Given \(\nu\) = frequency of X-ray emitted",
    "Z = atomic number"),
  opts(img(67, 4, (201, 470, 385, 635), "graph of nu (vertical axis) against Z (horizontal axis): a straight line rising from the origin"),
       img(67, 4, (201, 640, 385, 805), "graph of the square root of Z (vertical axis) against nu (horizontal axis): a straight line rising from the origin"),
       img(67, 4, (201, 820, 385, 975), "graph of nu squared (vertical axis) against Z (horizontal axis): a straight line rising from the origin"),
       img(67, 4, (201, 980, 390, 1140), "graph of the square root of nu (vertical axis) against Z (horizontal axis): a straight line rising from the origin")),
  ["D"],
  p("During bombardment of electron on metal surface", r"\(Z \propto \sqrt{\nu}\)"))

at(5)

q(68, "Alcohols, Phenols and Ethers",
  p(r"A compound 'X' when treated with phthalic anhydride in presence of concentrated \(\mathrm{H_2SO_4}\) yields 'Y'. 'Y' is used as an acid / base indicator. 'X' and 'Y' are respectively"),
  opts("Anisole, methyl orange", "Toludine, Phenolphthalein", "Carbolic acid, Phenolphthalein", "Salicylaldehyde, Phenolphthalein"),
  ["C"],
  p("Carbolic acid = phenol",
    img(68, 5, (170, 365, 660, 600), "phthalic anhydride reacts with phenol and NaOH to give phenolphthalein (the quinoid anion form with a carboxylate group, one hydroxyphenyl ring and one quinone-like ring)")))

q(69, "Environmental Chemistry",
  p("Which of these reactions is not a part of breakdown of ozone in stratosphere ?"),
  opts(r"\(\mathrm{Cl\dot{O} \longrightarrow ClO_2(g) + \dot{C}l(g)}\)",
       r"\(\mathrm{CF_2Cl_2(g) \xrightarrow{uv} \dot{C}l(g) + \dot{C}F_2Cl(g)}\)",
       r"\(\mathrm{Cl\dot{O}(g) + O(g) \longrightarrow \dot{C}l(g) + O_2(g)}\)",
       r"\(\mathrm{\dot{C}l(g) + O_3(g) \longrightarrow Cl\dot{O}(g) + O_2(g)}\)"),
  ["A"],
  p(r"Formation of Ozone hole proceed with the decomposition of chlorofluorocarbons and formation of \(\mathrm{\dot{C}l}\) radical."),
  key="Verified on review (NTA key: option 1, Resonance: option 4)",
  note="Options 2, 3 and 4 are the steps of ozone breakdown given in NCERT (CF2Cl2 photolysis, Cl + O3 → ClO + O2, ClO + O → Cl + O2). Option 1 (ClO → ClO2 + Cl, not even balanced) is not part of it, so the answer is option 1; Resonance's option 4 is a real step.")

q(70, "Hydrocarbons",
  p("Major product 'P' formed in the following reaction is:",
    img(70, 5, (170, 1012, 670, 1100), "pent-4-enoic acid (CH2=CH-CH2-CH2-COOH) treated with Br2 and NaHCO3 to give P, the major product")),
  opts(img(70, 5, (203, 1105, 400, 1205), "4-bromopentanoic acid: Br on the fourth carbon of a pentanoic acid chain (CH3-CHBr-CH2-CH2-COOH)"),
       img(70, 5, (558, 1115, 760, 1215), "a five-membered lactone (gamma-butyrolactone) with a CH2Br group on the ring carbon next to the ring oxygen"),
       img(70, 5, (203, 1205, 400, 1300), "4,5-dibromopentanoic acid: BrCH2-CHBr-CH2-CH2-COOH"),
       img(70, 5, (565, 1210, 790, 1300), "5-bromopentanoic acid: BrCH2-CH2-CH2-CH2-COOH")),
  ["B"],
  p(img(70, 6, (170, 125, 900, 250), "pent-4-enoic acid with Br2/NaHCO3 forms a bromonium ion; the carboxylate oxygen attacks the ring from behind to open it, giving the five-membered bromomethyl lactone")))

at(6)

q(71, "Biomolecules",
  p("Match List I with List II",
    "<strong>List I (Natural amino acid)</strong>", "A. Glutamic acid", "B. Glutamine", "C. Tyrosine", "D. Tryptophan",
    "<strong>List II (One letter code)</strong>", "I. Q", "II. W", "III. E", "IV. Y",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-III, B-I, C-IV, D-II"),
  ["D"],
  p("Based on fact."))

q(72, "The s-Block Elements",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> Sodium is about 30 times as abundant as potassium in the oceans.",
    "<strong>Reason R:</strong> Potassium is bigger in size than sodium.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A"),
  ["D"],
  p("Statements-I sodium is about 30 times abundant as potassium in oceans.",
    "Statements-II size of sodium is smaller than potassium."),
  note="The printed key marks option 4 (R is the correct explanation of A); the solution only restates the two statements without giving an explanation.")

at(7)

q(73, "Haloalkanes and Haloarenes",
  p("The correct order of reactivity of following haloarenes towards nucleophilic substitution with aqueous NaOH is",
    img(73, 7, (170, 195, 395, 315), "A: chlorobenzene"),
    img(73, 7, (530, 190, 770, 310), "B: 1-chloro-2-nitrobenzene (nitro group ortho to chlorine)"),
    img(73, 7, (170, 320, 400, 445), "C: 1-chloro-2-methoxybenzene (OMe group ortho to chlorine)"),
    img(73, 7, (530, 315, 770, 445), "D: 2-chloro-1,3,5-trinitrobenzene (picryl chloride; nitro groups at both ortho positions and para to chlorine)"),
    "Choose the correct answer from the options given below:"),
  opts(r"A \(\gt\) B \(\gt\) D \(\gt\) C", r"C \(\gt\) A \(\gt\) D \(\gt\) B", r"D \(\gt\) C \(\gt\) B \(\gt\) A", r"D \(\gt\) B \(\gt\) A \(\gt\) C"),
  ["D"],
  p(r"Chlorobenzene undergoes aromatic nucleophilic substitution via carbanion intermediate in such a reaction greater the \(-M\) group (\(\mathrm{-NO_2}\), \(\mathrm{-CN}\) etc) at O &amp; P position greater the stability of carbanion intermediate and faster the rate of reaction."))

q(74, "Chemistry in Everyday Life",
  p("The statements which are true about antagonists from the following is/are:",
    "A. They bind to the receptor site.",
    "B. Get transferred inside the cell for their action.",
    "C. Inhibit the natural communication of the body.",
    "D. Mimic the natural messenger.",
    "Choose the correct answer from the options given below:"),
  opts("A and C", "B only", "A and B", "A, C and D"),
  ["A"],
  p("NCERT Fact based."))

q(75, "States of Matter",
  p(r"Arrange the following gases in increasing order of van der Waals constant 'a'",
    "A. Ar", r"B. \(\mathrm{CH_4}\)", r"C. \(\mathrm{H_2O}\)", r"D. \(\mathrm{C_6H_6}\)",
    "Choose the correct option from the following."),
  opts("B, C, D and A", "D, C, B and A", "A, B, C and D", "C, D, B and A"),
  ["C"],
  p(r"Van der Waals constant \(a\) depends on intermolecular force of attraction so correct order of \(a\) is",
    r"\(\mathrm{C_6H_6 \gt H_2O \gt CH_4 \gt Ar}\)",
    r"Gas : Van der Waals constant 'a' (atm. \(\mathrm{L^2.mol^{-2}}\))",
    "Ar : 1.355",
    r"\(\mathrm{C_6H_6}\) : 18.57",
    r"\(\mathrm{CH_4}\) : 2.253",
    r"\(\mathrm{H_2O}\) : 5.536"))

at(8)

q(76, "Some Basic Concepts of Chemistry",
  p("Which of the following have same number of significant figures ?",
    "A. 0.00253", "B. 1.0003", "C. 15.0", "D. 163",
    "Choose the correct answer from the options given below"),
  opts("A, C and D only", "B and C only", "C and D only", "A, B and C only"),
  ["A"],
  p("Number : significant figures",
    "(i) 0.00253 : 3",
    "(ii) 1.0003 : 5",
    "(iii) 15.0 : 3",
    "(iv) 163 : 3"),
  note="The printed working writes (i) as 0.00252; the question has 0.00253 (same number of significant figures), so the working is written with 0.00253.")

q(77, "Coordination Compounds",
  p("Match List I with List II",
    "<strong>List I (Coordination Complex)</strong>",
    r"A. \(\mathrm{[Cr(CN)_6]^{3-}}\)", r"B. \(\mathrm{[Fe(H_2O)_6]^{2+}}\)", r"C. \(\mathrm{[Co(NH_3)_6]^{3+}}\)", r"D. \(\mathrm{[Ni(NH_3)_6]^{2+}}\)",
    "<strong>List II (Number of unpaired electrons)</strong>",
    "I. 0", "II. 3", "III. 2", "IV. 4",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"),
  ["B"],
  p("complex ion : Configuration : number of unpaired electron",
    r"(i) \(\mathrm{Cr(CN)_6^{3-}}\) : \(\mathrm{{}_{24}Cr^{3+}}\) = 3d³ \(\Rightarrow\) \(t_{2g}^{1,1,1}\), \(e_g^{0,0}\) : 3",
    r"(ii) \(\mathrm{[Fe(H_2O)_6]^{2+}}\) : \(\mathrm{{}_{26}Fe^{2+}}\) = 3d⁶ \(\Rightarrow\) \(t_{2g}^{2,1,1}\), \(e_g^{1,1}\) : 4",
    r"(iii) \(\mathrm{[Ni(NH_3)_6]^{2+}}\) : \(\mathrm{{}_{28}Ni^{2+}}\) = 3d⁸ \(\Rightarrow\) \(t_{2g}^{2,2,2}\), \(e_g^{1,1}\) : 2",
    r"(iv) \(\mathrm{[Co(NH_3)_6]^{3+}}\) : \(\mathrm{{}_{27}Co^{3+}}\) = 3d⁶ \(\Rightarrow\) \(t_{2g}^{2,2,2}\), \(e_g^{0,0}\) : 0"))

at(9)

q(78, "Aldehydes, Ketones and Carboxylic Acids",
  p("The descending order of acidity for the following carboxylic acid is –",
    r"A. \(\mathrm{CH_3COOH}\)", r"B. \(\mathrm{F_3C{-}COOH}\)", r"C. \(\mathrm{ClCH_2{-}COOH}\)", r"D. \(\mathrm{FCH_2{-}COOH}\)", r"E. \(\mathrm{BrCH_2{-}COOH}\)",
    "Choose the correct answer from the options given below:"),
  opts(r"B \(\gt\) D \(\gt\) C \(\gt\) E \(\gt\) A", r"B \(\gt\) C \(\gt\) D \(\gt\) E \(\gt\) A", r"E \(\gt\) D \(\gt\) B \(\gt\) A \(\gt\) C", r"D \(\gt\) B \(\gt\) A \(\gt\) E \(\gt\) C"),
  ["A"],
  p(r"\(-I\) effect of F \(\gt\) Cl \(\gt\) Br and greater the extent of \(-I\) effect, greater the acidity."))

q(79, "Practical Chemistry",
  p("Given below are two statements:",
    "<strong>Statement – I :</strong> Methyl orange is a weak acid.",
    "<strong>Statement – II :</strong> The benzenoid form of methyl orange is more intense/deeply coloured than the quinonoid form.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are incorrect",
       "Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect"),
  ["B"],
  p(img(79, 9, (170, 825, 985, 960), "the benzenoid form of the methyl orange anion (yellow in colour) gains H+ to give the quinonoid form of the anion (pinkish red in colour)"),
    "Methyl orange is basic in nature",
    r"\(\mathrm{MeOH \longrightarrow Me^+ + OH^-}\)",
    "Yellow, Red"))

q(80, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct IUPAC nomenclature for the following compound is:",
    img(80, 9, (170, 1110, 530, 1260), "the compound CH3-CO-CH2-CH2-CH(CH3)-COOH drawn in zigzag form: a ketone C=O at the left end, two CH2 groups, then a CH carrying a CH3 branch and a COOH group")),
  opts("5-Methyl-2-oxohexan-6-oic acid", "2-Methyl-5-oxohexanoic acid", "5-Formyl-2-methylhexanoic acid", "2-Formyl-5-methylhexan-6-oic acid"),
  ["B"],
  p(img(80, 10, (170, 180, 530, 322), "the same compound numbered from the COOH carbon as C1: CH(CH3) is C2, the two CH2 groups are C3 and C4, the C=O carbon is C5 (oxo) and the terminal CH3 is C6"),
    "2-Methyl-5-oxohexanoic acid"))

at(10)

q(81, "Solutions",
  p("If the boiling points of two solvents X and Y (having same molecular weights) are in the ratio 2:1 and their enthalpy of vaporizations are in the ratio 1:2, then the boiling point elevation constant of X is M times the boiling point elevation constant of Y. The value of m is ______________ (nearest integer)."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\Delta T_b = K_b\, m\)  \(K_b = \frac{R T_b^2 \times M_{solvent}}{1000 \times \Delta H_{vap}}\)",
    r"\(\frac{(\Delta T_b)_X}{(\Delta T_b)_Y} = \left[\frac{(T_b)_X}{(T_b)_Y}\right]^2 \times \frac{M_X}{M_Y} \times \frac{\Delta H_Y}{\Delta H_X} = \left(\frac{2}{1}\right)^2 \left(\frac{1}{1}\right) \times \frac{2}{1} = 8\)"))

q(82, "Chemical Bonding and Molecular Structure",
  p(r"The ratio of sigma and \(\pi\) bonds present in pyrophosphoric acid is ______________."),
  [], {"value": 6, "tolerance": 0},
  p(r"Pyrophosphoric acid \(\Rightarrow\) \(\mathrm{H_4P_2O_7}\)",
    img(82, 10, (180, 800, 440, 992), "structure of pyrophosphoric acid H4P2O7: two P atoms joined through a bridging O; each P carries one P=O and two P-OH groups"),
    r"Number of \(\sigma\) bond = 12",
    r"Number of \(\pi\) bond = 2"))

q(83, "Structure of Atom",
  p("The number of atomic orbitals from the following having 5 radial nodes is ______________",
    "7s, 7p, 6s, 8p, 8d"),
  [], {"value": 3, "tolerance": 0},
  p(r"Number of radial node = \((n-\ell-1)\)",
    "orbital : number of radial node = (n−ℓ−1)",
    "(i) 7s : (7−0−1) = 6",
    "(ii) 7p : (7−1−1) = 5",
    "(iii) 8p : (8−1−1) = 6",
    "(iv) 8d : (8−2−1) = 5",
    "(v) 6s : (6−0−1) = 5"),
  note="The printed working lists '8s' with 7 radial nodes; the question has 8p, so the working is written for 8p (6 radial nodes). The answer 3 is unchanged.")

at(11)

q(84, "Thermodynamics",
  p(r"For complete combustion of ethene,",
    r"\(\mathrm{C_2H_4(g) + 3O_2(g) \longrightarrow 2CO_2(g) + 2H_2O(l)}\)",
    r"the amount of heat produced as measured in bomb calorimeter is 1406 kJ \(\mathrm{mol^{-1}}\) at 300 K. The minimum value of \(T\Delta S\) needed to reach equilibrium is (–) __________ kJ. (Nearest integer)",
    r"Given : \(R = 8.3\ \mathrm{J\,K^{-1}\,mol^{-1}}\)"),
  [], {"value": 1411, "tolerance": 0},
  p(r"For equilibrium \(\Delta G = 0\)",
    r"\(\Delta H - T\Delta S = 0\)",
    r"\(T\Delta S = \Delta H = \Delta E + \Delta n_g RT\)",
    r"\(\Delta E = -1406\) kJ/mol (heat is given out), \(\Delta n_g = 2 - 4 = -2\)",
    r"\(\Delta H = -1406 + [-2] \times 8.3 \times 10^{-3} \times 300 = -1406 - 4.98\)",
    r"= −1411 kJ/mol, so \(T\Delta S = -1411\) kJ"),
  key="Verified on review (NTA key: 1411, Resonance: 1401)",
  note="Resonance took ΔE as +1406 and got 1401; ΔE is -1406 kJ/mol, so ΔH = -1406 - 2(8.3 x 10^-3)(300) = -1411 kJ and the answer is 1411 (working corrected). The question said 'ethane' but its equation is for ethene (C2H4); 'ethane' has been changed to 'ethene'.")

q(85, "Equilibrium",
  p(r"The solubility product of \(\mathrm{BaSO_4}\) is \(1\times10^{-10}\) at 298 K. The solubility of \(\mathrm{BaSO_4}\) in 0.1 M \(\mathrm{K_2SO_4}\)(aq) solution is ____________ \(\times 10^{-9}\ \mathrm{g\,L^{-1}}\) (nearest integer).",
    r"Given : Molar mass of \(\mathrm{BaSO_4}\) is 233 g \(\mathrm{mol^{-1}}\)"),
  [], {"value": 233, "tolerance": 0},
  p(r"\(\mathrm{BaSO_4(s) \rightleftharpoons Ba^{2+} + SO_4^{2-}}\)",
    "s, s + 0.1",
    r"\(K_{sp} = s \times 0.1\)",
    r"\(s = 10^{-9}\) mole/litre = \(233 \times 10^{-9}\) g/litre"))

q(86, "Surface Chemistry",
  p(r"Coagulating value of the electrolytes \(\mathrm{AlCl_3}\) and NaCl for \(\mathrm{As_2S_3}\) are 0.09 and 50.04 respectively. The coagulating power of \(\mathrm{AlCl_3}\) is x times the coagulating power of NaCl. The value of x is ____________."),
  [], {"value": 556, "tolerance": 0},
  p(r"Coagulating power \(\propto \frac{1}{\text{Coagulating value}}\)",
    r"\(\frac{\text{Coagulating power of AlCl}_3}{\text{Coagulating power of NaCl}} = \frac{\text{Coagulating value of NaCl}}{\text{Coagulating value of AlCl}_3} = \frac{50.04}{0.09} = 556\)"))

q(87, "Electrochemistry",
  p("The number of incorrect statements from the following is ____________",
    "A. The electrical work that a reaction can perform at constant pressure and temperature is equal to the reaction Gibbs energy.",
    r"B. \(E^\ominus_{cell}\) is dependent on the pressure.",
    r"C. \(\frac{dE^\ominus_{cell}}{dT} = \frac{\Delta_r S^\ominus}{nF}\)",
    "D. A cell is operating reversibly if the cell potential is exactly balanced by an opposing source of potential difference."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(E^\ominus_{cell}\) is defined at constant temperature and 1 bar pressure."))

at(12)

q(88, "Coordination Compounds",
  p(r"The observed magnetic moment of the complex \(\mathrm{[Mn(NCS)_6]^{x-}}\) is 6.06 BM. The numerical value of x is ____________."),
  [], {"value": 4, "tolerance": 0},
  p(r"On the basis of the magnetic moment, the number of unpaired electrons = 5 (\(\sqrt{5(5 + 2)} = 5.92 \approx 6.06\) BM)",
    r"\(\mathrm{{}_{25}Mn}\) = 3d⁵ 4s²",
    r"So \(\mathrm{Mn^{2+}}\) = 3d⁵ (NCS⁻ is a weak-field ligand, so all five d electrons stay unpaired)",
    r"\(\mathrm{[Mn(NCS)_6]^{x-}}\) \(\Rightarrow\) [(+2) + (−1)6] = −x",
    r"So x = 4 ; complex is \(\mathrm{[Mn(NCS)_6]^{4-}}\)"),
  key="Verified on review (NTA key: 4, Resonance: 4)",
  note="The printed working took 6 unpaired electrons and Mn(+1) and reached x = 5, against its own key. 6.06 BM means 5 unpaired electrons, i.e. high-spin Mn(II) d5, so x = 4; the working has been corrected.")

q(89, "Chemical Bonding and Molecular Structure",
  p(r"The number of species from the following carrying a single lone pair on central atom Xenon is ______ .",
    r"\(\mathrm{XeF_5^+}\), \(\mathrm{XeO_3}\), \(\mathrm{XeO_2F_2}\), \(\mathrm{XeF_5^-}\), \(\mathrm{XeO_3F_2}\), \(\mathrm{XeOF_4}\), \(\mathrm{XeF_4}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{XeF_5^+}\), \(\mathrm{XeO_3}\), \(\mathrm{XeO_2F_2}\), \(\mathrm{XeOF_4}\)",
    "Number of lone pair of electron on central atom :",
    r"\(\mathrm{XeO_3}\) (Pyramidal) : 1",
    r"\(\mathrm{XeO_3F_2}\) (TBP) : 0",
    r"\(\mathrm{XeO_2F_2}\) (See-saw) : 1",
    r"\(\mathrm{XeOF_4}\) (Square pyramidal) : 1",
    r"\(\mathrm{[XeF_5]^-}\) (Pentagonal planar) : 2",
    r"\(\mathrm{[XeF_4]}\) (Square planar) : 2"),
  note="The printed working opens with the list 'XeO3, XeOF2, XeO2F2, XeOF4, XeF5-', which does not match the question's species; it is written here as the four species with a single lone pair (XeF5+, XeO3, XeO2F2, XeOF4). The structure drawings are given as text.")

at(13)

q(90, "Redox Reactions",
  p(r"The sum of oxidation state of the metals in \(\mathrm{Fe(CO)_5}\), \(\mathrm{VO^{2+}}\) and \(\mathrm{WO_3}\) is ____________ ."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{[Fe(CO)_5]}\) oxidation number of Fe = 0",
    r"\(\mathrm{VO^{2+}}\) oxidation number of V = +4",
    r"\(\mathrm{WO_3}\) oxidation number of W = +6"))

paper.save()
