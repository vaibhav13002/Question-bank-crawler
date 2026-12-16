"""NEET (UG) 2024, code R3 (answers checked against NTA's revised final key), Chemistry (Q51 - Q100 as printed;
Section A Q51-85, Section B Q86-100), from Vedantu's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-c1-che")
q, img, at = paper.q, paper.img, paper.at

OB = "Organic Chemistry: Some Basic Principles and Techniques"
DF = "The d- and f-Block Elements"

at(23)

q(51, OB,
  p("The most stable carbocation among the following"),
  opts(img(51, 23, (145, 418, 410, 545), "carbocation CH3-C+H-CH2-CH(CH3)2, a secondary carbocation"),
       img(51, 23, (145, 568, 300, 640), "cyclopentylmethyl carbocation, a primary carbocation (cyclopentane ring bearing CH2+)"),
       img(51, 23, (145, 672, 215, 790), "1-methylcyclohexyl carbocation, a tertiary carbocation in a six-membered ring"),
       img(51, 23, (145, 815, 412, 928), "carbocation H3C-CH2-C+H-C(CH3)3, a secondary carbocation next to a tert-butyl group")),
  ["C"],
  p(r"Stability of \(\mathrm{C^+} \propto\) hyperconjugation",
    r"As the number of \(\alpha\)-H increases, hyperconjugation increases and the stability of the carbocation increases.",
    img(51, 23, (275, 1037, 422, 1189), "1-methylcyclohexyl carbocation with its hydrogens on the alpha carbons marked"),
    r"In option (c) the maximum number of \(\alpha\)-H is present."))

q(52, "Equilibrium",
  p(r"For the reaction \(\mathrm{2A \rightleftharpoons B + C}\), \(K_c = 4 \times 10^{-3}\). At a given time, the composition of reaction mixture is : \([\mathrm{A}] = [\mathrm{B}] = [\mathrm{C}] = 2 \times 10^{-3}\) M.",
    "Then, which of the following is correct?"),
  opts("Reaction has a tendency to go in forward direction.",
       "Reaction has a tendency to go in backward direction.",
       "Reaction has gone to completion in forward direction.",
       "Reaction is at equilibrium."),
  ["B"],
  p(r"\(K_c = \frac{[\mathrm{B}][\mathrm{C}]}{[\mathrm{A}]^2}\)",
    r"\(Q_c = \frac{[2 \times 10^{-3}][2 \times 10^{-3}]}{[2 \times 10^{-3}]^2} = 1\)",
    r"\(Q_c > K_c\)"),
  note="The printed question says [A] = [B] = [C] = 4 x 10^-3 but its solution uses 2 x 10^-3 (giving Qc = 1 > Kc, backward). The question text is reproduced with 2 x 10^-3, as in the original NEET paper; with 4 x 10^-3 Qc would still be 1 > Kc, so option (b) is the answer either way.")

q(53, DF,
  p(r"‘Spin only’ magnetic moment is same for which of the following ions?".replace(r"‘", "'").replace(r"’", "'"),
    r"A. \(\mathrm{Ti^{3+}}\), B. \(\mathrm{Cr^{2+}}\)",
    r"C. \(\mathrm{Mn^{2+}}\), D. \(\mathrm{Fe^{2+}}\)",
    r"E. \(\mathrm{Sc^{3+}}\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("A and E only", "B and C only", "A and D only", "B and D only"),
  ["D"],
  p(r"Ti = \(3d^2 4s^2\); \(\mathrm{Ti^{3+}} = 3d^1\)",
    r"\(\mathrm{Cr^{2+}} = 3d^4\)",
    r"\(\mathrm{Mn^{2+}} = 3d^5\)",
    r"\(\mathrm{Fe^{2+}} = 3d^6\)",
    r"\(\mathrm{Sc^{3+}} = 3d^0\)",
    r"\(\mathrm{Cr^{2+}}\) and \(\mathrm{Fe^{2+}}\) both have 4 unpaired electrons, so their spin only magnetic moments are the same."))

q(54, "Structure of Atom",
  p(r"The energy of an electron in the ground state (n = 1) for \(\mathrm{He^+}\) ion is \(-x\) J, then that for an electron in n = 2 state for \(\mathrm{Be^{3+}}\) ion in J is"),
  opts(r"\(-\frac{x}{9}\)", r"\(-4x\)", r"\(-\frac{4}{9}x\)", r"\(-x\)"),
  ["D"],
  p(r"\(E_n \propto \frac{Z^2}{n^2}\)",
    r"In case of \(\mathrm{He^+}\): Z = 2, n = 1, \(E = -x\) J",
    r"In case of \(\mathrm{Be^{3+}}\): Z = 4, n = 2, \(E = -x\) J"))

at(24)

q(55, "Redox Reactions",
  p("Which reaction is NOT a redox reaction ?"),
  opts(r"\(\mathrm{2KClO_3 + I_2 \rightarrow 2KIO_3 + Cl_2}\)",
       r"\(\mathrm{H_2 + Cl_2 \rightarrow 2HCl}\)",
       r"\(\mathrm{BaCl_2 + Na_2SO_4 \rightarrow BaSO_4 + 2NaCl}\)",
       r"\(\mathrm{Zn + CuSO_4 \rightarrow ZnSO_4 + Cu}\)"),
  ["C"],
  p(r"\(\mathrm{BaCl_2 + Na_2SO_4 \rightarrow BaSO_4 + 2NaCl}\)", "No change in oxidation state"))

at(25)

q(56, "Chemical Bonding and Molecular Structure",
  p("Match List-I with List-II",
    "<table><tr><th>List-I (Molecule)</th><th>List-II (Number and types of bond/s between two carbon atoms)</th></tr>"
    "<tr><td>A. ethane</td><td>I. one \\(\\sigma\\)-bond and two \\(\\pi\\)-bonds</td></tr>"
    "<tr><td>B. ethene</td><td>II. two \\(\\pi\\)-bonds</td></tr>"
    "<tr><td>C. carbon molecule, \\(\\mathrm{C_2}\\)</td><td>III. one \\(\\sigma\\)-bond</td></tr>"
    "<tr><td>D. ethyne</td><td>IV. one \\(\\sigma\\)-bond and one \\(\\pi\\)-bond</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-I, B-IV, C-II, D-III"),
  ["B"],
  p("Ethane",
    img(56, 25, (145, 787, 262, 855), "ethane with the single C-C sigma bond marked"),
    "1 sigma bond",
    "Ethene",
    img(56, 25, (145, 909, 262, 957), "ethene with the C=C sigma and pi bonds marked"),
    "1 sigma bond and 1 pi bond",
    r"\(\mathrm{C_2}\): as per MOT, bond order is 2 and both are pi bonds",
    "Ethyne",
    img(56, 25, (145, 1037, 285, 1083), "ethyne with the C-C triple bond, one sigma and two pi bonds, marked"),
    "Thus one sigma and 2 pi bonds"))

q(57, "Coordination Compounds",
  p("Match List I with List II",
    "<table><tr><th>List I (Complex)</th><th>List II (types of isomerism)</th></tr>"
    r"<tr><td>A. \([\mathrm{Co(NH_3)_5(NO_2)}]\mathrm{Cl_2}\)</td><td>I. Solvate isomerism</td></tr>"
    r"<tr><td>B. \([\mathrm{Co(NH_3)_5(SO_4)}]\mathrm{Br}\)</td><td>II. Linkage isomerism</td></tr>"
    r"<tr><td>C. \([\mathrm{Co(NH_3)_6}][\mathrm{Cr(CN)_6}]\)</td><td>III. Ionization isomerism</td></tr>"
    r"<tr><td>D. \([\mathrm{Co(H_2O)_6}]\mathrm{Cl_3}\)</td><td>IV. Coordination isomerism</td></tr></table>",
    "Choose the correct answer from the options given below"),
  opts("A-I, B-III, C-IV, D-II", "A-I, B-IV, C-III, D-II", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I"),
  ["D"],
  p(r"\([\mathrm{Co(NH_3)_5(NO_2)}]\mathrm{Cl_2} \Rightarrow\) Linkage isomerism",
    r"\([\mathrm{Co(NH_3)_5(SO_4)}]\mathrm{Br} \Rightarrow\) Ionization isomerism",
    r"\([\mathrm{Co(NH_3)_6}][\mathrm{Cr(CN)_6}] \Rightarrow\) Coordination isomerism",
    r"\([\mathrm{Co(H_2O)_6}]\mathrm{Cl_3} \Rightarrow\) Solvate isomerism"))

at(26)

q(58, DF,
  p(r"The \(E^\circ\) value for the \(\mathrm{Mn^{3+}/Mn^{2+}}\) couple is more positive than that of \(\mathrm{Cr^{3+}/Cr^{2+}}\) or \(\mathrm{Fe^{3+}/Fe^{2+}}\) due to change of"),
  opts(r"\(d^5\) to \(d^2\) configuration", r"\(d^4\) to \(d^5\) configuration",
       r"\(d^3\) to \(d^5\) configuration", r"\(d^5\) to \(d^4\) configuration"),
  ["B"],
  p(r"The valence electronic configuration of \(\mathrm{Mn^{3+}}\) and \(\mathrm{Mn^{2+}}\) are \(3d^4\) and \(3d^5\) respectively and thus \(E^\circ_{\mathrm{Mn^{3+}/Mn^{2+}}}\) is positive as the \(3d^5\) system will be most stable due to symmetricity and higher exchange energy compared to \(3d^4\)."))

q(59, "Some Basic Concepts of Chemistry",
  p("The highest number of helium atoms is in"),
  opts("4 u of helium", "4 g of helium", "2.271098 L of helium at STP", "4 mol of helium"),
  ["D"],
  p(r"Total helium atoms = moles \(\times N_A \times\) atomicity",
    r"Number of atoms = \(4 \times N_A \times 1 = 4N_A\) atoms"))

q(60, "Chemical Kinetics",
  p(r"Which plot of ln k vs 1/T is consistent with Arrhenius equation?"),
  opts(img(60, 26, (145, 1042, 352, 1220), "graph of ln k against 1/T: a straight line with positive slope and a positive intercept on the ln k axis", level=135),
       img(60, 26, (145, 1247, 337, 1414), "graph of ln k against 1/T: a straight line with positive slope passing through the origin", level=135),
       img(60, 27, (145, 144, 337, 303), "graph of ln k against 1/T: a straight line with negative slope falling from the ln k axis", level=135),
       img(60, 27, (145, 330, 337, 493), "graph of ln k against 1/T: a straight line with positive slope and a small negative intercept", level=135)),
  ["C"],
  None)

at(27)

q(61, "Haloalkanes and Haloarenes",
  p(r"The compound that will undergo \(\mathrm{S_N1}\) reaction with the fastest rate is"),
  opts(img(61, 27, (145, 817, 308, 921), "bromocyclohexane", level=165),
       img(61, 27, (145, 949, 303, 1064), "bromobenzene", level=165),
       img(61, 27, (145, 1091, 322, 1247), "1-bromo-1-phenylethane, a benzene ring attached to CH(CH3)Br", level=165),
       img(61, 27, (145, 1275, 354, 1394), "bromomethylcyclohexane, a cyclohexane ring attached to CH2Br", level=165)),
  ["C"],
  p(img(61, 28, (145, 145, 681, 263), "1-bromo-1-phenylethane losing bromide to give the most stable benzylic carbocation", level=165)))

at(28)

q(62, "Structure of Atom",
  p("Match List-I with List-II",
    "<table><tr><th>List-I (Quantum Number)</th><th>List-II (Information provided)</th></tr>"
    r"<tr><td>A. \(m_l\)</td><td>I. shape of orbital</td></tr>"
    r"<tr><td>B. \(m_s\)</td><td>II. size of orbital</td></tr>"
    r"<tr><td>C. \(l\)</td><td>III. orientation of orbital</td></tr>"
    r"<tr><td>D. \(n\)</td><td>IV. orientation of spin of electrons</td></tr></table>",
    "Choose the correct answer from the options given below"),
  opts("A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-III, C-II, D-IV"),
  ["A"],
  p(r"\(m_l\) = magnetic quantum number (orientation of orbital)",
    r"\(m_s\) = orientation of spin of electrons",
    r"\(l\) = shape of orbital",
    r"\(n\) = size of orbital (principal quantum number)"))

q(63, "Solutions",
  p(r"The Henry's law constant (\(K_H\)) values of three gases (A, B, C) in water are 145, \(2 \times 10^{-5}\) and 35 kbar, respectively. The solubility of these gases in water follow the order:"),
  opts("B > C > A", "A > C > B", "A > B > C", "B > A > C"),
  ["A"],
  p("<table><tr><th></th><th>\\(K_H\\) (kbar)</th></tr>"
    "<tr><td>A</td><td>145</td></tr>"
    "<tr><td>B</td><td>\\(2 \\times 10^{-5}\\)</td></tr>"
    "<tr><td>C</td><td>35</td></tr></table>",
    r"\(K_H\): A > C > B",
    r"\(p = K_H \chi\)",
    r"\(K_H \propto \frac{1}{\text{solubility}}\)",
    r"\(\therefore\) solubility: B > C > A"))

q(64, "Thermodynamics",
  p("In which of the following processes entropy increases?",
    "A. A liquid evaporates to vapour.",
    "B. Temperature of a crystalline solid lowered from 130 K to 0 K",
    r"C. \(\mathrm{2NaHCO_3(s) \rightarrow Na_2CO_3(s) + CO_2(g) + H_2O(g)}\)",
    r"D. \(\mathrm{Cl_2(g) \rightarrow 2Cl(g)}\)",
    "Choose the correct answer from the options given below:"),
  opts("A, B and D", "A, C and D", "C and D", "A and C"),
  ["B"],
  p("A. liquid \\(\\rightarrow\\) vapour: entropy increases",
    "B. temperature decreases, entropy decreases",
    r"C. \(\mathrm{2NaHCO_3(s) \rightarrow Na_2CO_3(s) + CO_2(g) + H_2O(g)}\)",
    "More number of moles of gas on the product side, so entropy increases",
    r"D. \(\mathrm{Cl_2(g) \rightarrow 2Cl(g)}\)",
    "Entropy increases",
    "Option (b) is correct"))

at(29)

q(65, "Amines",
  p("Given below are two statements:",
    "Statement I: Aniline does not undergo Friedel-Crafts alkylation reaction.",
    "Statement II: Aniline cannot be prepared through Gabriel synthesis",
    "In the light of the above statement, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Statement I is correct but statement II is false",
       "Statement I is incorrect but statement II is true", "Both statement I and statement II are true"),
  ["D"],
  p("Statement I is right: aniline will undergo acid base reaction with the Lewis acid catalyst of Friedel-Crafts alkylation.",
    r"Statement II is right: aromatic halides cannot undergo \(\mathrm{S_N2}\) reactions."))

q(66, "Aldehydes, Ketones and Carboxylic Acids",
  p("Fehling's solution 'A' is"),
  opts("alkaline copper sulphate", "alkaline solution of sodium potassium tartrate (Rochell's salt)",
       "aqueous sodium citrate", "aqueous copper sulphate"),
  ["D"],
  None)

q(67, "Chemical Kinetics",
  p("Activation energy of any chemical reaction can be calculated if one knows the value of"),
  opts("Probability of collision.", "Orientation of reactant molecules during collision.",
       "rate constant at two different temperatures.", "rate constant at standard temperature."),
  ["C"],
  p("According to Arrhenius equation \\(k = Ae^{-E_a/RT}\\)",
    "At different temperatures",
    r"\(\log\left(\frac{k_2}{k_1}\right) = \frac{E_a}{2.303R}\left[\frac{T_2 - T_1}{T_1 T_2}\right]\)"))

at(30)

q(68, "Classification of Elements and Periodicity in Properties",
  p("Arrange the following elements in increasing order of first ionization enthalpy:",
    "Li, Be, B, C, N",
    "Choose the answer from the options given below:"),
  opts("Li &lt; B &lt; Be &lt; C &lt; N", "Li &lt; Be &lt; C &lt; B &lt; N", "Li &lt; Be &lt; N &lt; B &lt; C", "Li &lt; Be &lt; B &lt; C &lt; N"),
  ["A"],
  p("Li &lt; B &lt; Be &lt; C &lt; N",
    r"I.E. \(\propto Z_{eff}\)",
    "From left to right I.E. increases"))

q(69, "Some Basic Concepts of Chemistry",
  p("1 gram of sodium hydroxide was treated with 25 ml of 0.75 M HCl solution, the mass of sodium hydroxide left unreacted is equal to"),
  opts("250 mg", "Zero mg", "200 mg", "750 mg"),
  ["A"],
  p(r"\(\mathrm{NaOH + HCl \rightarrow}\)",
    "HCl is the limiting reagent: 25 \\(\\times\\) 0.75 millimoles",
    r"Weight of NaOH reacted = \(\frac{25 \times 0.75 \times 40}{1000} = 0.75\) g",
    "Weight of NaOH left = 1 - 0.75 = 0.250 g or 250 mg"))

q(70, OB,
  p(r"A compound with a molecular formula of \(\mathrm{C_6H_{14}}\) has two tertiary carbons. Its IUPAC name is:"),
  opts("2-methylpentane", "2,3-dimethylbutane", "2,2-dimethylbutane", "n-hexane"),
  ["B"],
  p(img(70, 31, (145, 144, 395, 295), "2,3-dimethylbutane drawn as H3C-CH(CH3)-CH(CH3)-CH3 with the carbons numbered 1 to 4"),
    "2,3-dimethylbutane"))

at(31)

q(71, "Hydrocarbons",
  p("Given below are two statements:",
    "Statement I: The boiling point of three isomeric pentanes follows the order n-pentane > isopentane > neopentane",
    "Statement II: When branching increases, the molecule attains a shape of sphere. This results in smaller surface area for contact, due to which the intermolecular forces between the spherical molecules are weak, thereby lowering the boiling point.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both statement I and statement II are incorrect", "Statement I is correct but statement II is incorrect",
       "Statement I is incorrect but statement II is correct", "Both statement I and statement II are correct"),
  ["D"],
  p(r"Boiling point \(\propto \frac{1}{\text{branching}}\)",
    "Branching increases, boiling point decreases",
    "Pentane, 309.1 K",
    "Isopentane, 300.9 K",
    "Neopentane, 282.9 K",
    "Option (d) is correct"))

q(72, "Equilibrium",
  p(r"In which of the following equilibria, \(K_p\) and \(K_c\) are NOT equal?"),
  opts(r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\)",
       r"\(\mathrm{CO_2(g) + H_2(g) \rightleftharpoons CO(g) + H_2O(g)}\)",
       r"\(\mathrm{2BrCl(g) \rightleftharpoons Br_2(g) + Cl_2(g)}\)",
       r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)"),
  ["D"],
  p(r"\(K_p = K_c (RT)^{\Delta n_g}\)",
    r"In option 4, \(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\): \(\Delta n_g = 1\), \(K_p = K_c RT\)",
    r"In the rest options 1, 2, 3: \(\Delta n_g = 0\), so in those \(K_p = K_c\)"),
  note="Option (b) is printed in the source as 'CO2(g) + H2O(g) <-> CO2(g) + H2(g)'; typed as the intended CO2(g) + H2(g) <-> CO(g) + H2O(g). Either way Delta n_g = 0 and the answer is (d).")

q(73, "Biomolecules",
  p("The reagents with which glucose does not react to give the corresponding test/products are",
    "A. Tollen's reagent",
    "B. Schiff's reagent",
    "C. HCN",
    r"D. \(\mathrm{NH_2OH}\)",
    r"E. \(\mathrm{NaHSO_3}\)",
    "Choose the correct options from the given below:"),
  opts("A and D", "B and E", "E and D", "B and C"),
  ["B"],
  p(r"\(\mathrm{NaHSO_3}\) and Schiff's reagent have no effect on glucose. This is due to the fact that the aldehyde group in glucose participates in the formation of hemiacetals and is not free."))

at(32)

q(74, "Chemical Bonding and Molecular Structure",
  p("Match List-I with List-II",
    "<table><tr><th>List-I (Compound)</th><th>List-II (Shape/geometry)</th></tr>"
    r"<tr><td>A. \(\mathrm{NH_3}\)</td><td>I. Trigonal Pyramidal</td></tr>"
    r"<tr><td>B. \(\mathrm{BrF_5}\)</td><td>II. Square Planar</td></tr>"
    r"<tr><td>C. \(\mathrm{XeF_4}\)</td><td>III. Octahedral</td></tr>"
    r"<tr><td>D. \(\mathrm{SF_6}\)</td><td>IV. Square Pyramidal</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-III, B-IV, C-I, D-II", "A-II, B-III, C-IV, D-I", "A-I, B-IV, C-II, D-III"),
  ["D"],
  p(img(74, 32, (145, 867, 887, 1421), "hand-drawn structures: NH3 (sp3, trigonal pyramidal), BrF5 (sp3d2, square pyramidal), XeF4 (sp3d2, square planar) and SF6 (octahedral), giving option 4", level=165)))

q(75, "The p-Block Elements",
  p("Among Group 16 elements, which one does NOT show -2 oxidation state?"),
  opts("Se", "Te", "Po", "O"),
  ["C"],
  p("Electropositive character increases as we move down the group.",
    "So due to high electropositive character, Po does not show -2 oxidation state."))

at(33)

q(76, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List I with List II",
    "<table><tr><th>List-I (Reaction)</th><th>List-II (Reagents/Condition)</th></tr>"
    "<tr><td>A. " + img(76, 33, (183, 422, 348, 462), "reaction: dicyclohexyl-type compound (two linked six-membered rings) converted to a compound with a ketone group on a ring") + "</td>"
    "<td>I. " + img(76, 33, (635, 425, 709, 486), "benzoyl chloride, C6H5-CO-Cl") + " Anhyd. \\(\\mathrm{AlCl_3}\\)</td></tr>"
    "<tr><td>B. " + img(76, 33, (183, 494, 325, 562), "reaction: benzene converted to benzophenone") + "</td>"
    "<td>II. \\(\\mathrm{CrO_3}\\)</td></tr>"
    "<tr><td>C. " + img(76, 33, (187, 570, 340, 620), "reaction: cyclohexanol converted to cyclohexanone") + "</td>"
    "<td>III. \\(\\mathrm{KMnO_4/KOH, \\Delta}\\)</td></tr>"
    "<tr><td>D. " + img(76, 33, (190, 628, 318, 730), "reaction: ethylbenzene, C6H5-CH2CH3, converted to potassium benzoate, C6H5-COOK") + "</td>"
    "<td>IV. (i) \\(\\mathrm{O_3}\\), (ii) \\(\\mathrm{Zn\\text{-}H_2O}\\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-II, D-IV", "A-IV, B-I, C-II, D-III", "A-I, B-IV, C-II, D-III", "A-IV, B-I, C-III, D-II"),
  ["B"],
  None)

q(77, "Classification of Elements and Periodicity in Properties",
  p("Arrange the following elements in increasing order of electronegativity:",
    "N, O, F, C, Si",
    "Choose the correct answer from the options given below:"),
  opts("Si &lt; C &lt; O &lt; N &lt; F", "O &lt; F &lt; N &lt; C &lt; Si", "F &lt; O &lt; N &lt; C &lt; Si", "Si &lt; C &lt; N &lt; O &lt; F"),
  ["D"],
  p(r"EN \(\propto Z_{eff}\)",
    r"EN \(\propto \frac{1}{\text{size}}\)",
    "Si &lt; C &lt; N &lt; O &lt; F"))

at(34)

q(78, "Chemical Bonding and Molecular Structure",
  p("Intramolecular hydrogen bonding is present in"),
  opts(img(78, 34, (155, 178, 303, 247), "4-nitrophenol, OH and NO2 on opposite (para) positions of a benzene ring"),
       img(78, 34, (153, 282, 300, 375), "3-nitrophenol, OH and NO2 at meta positions of a benzene ring"),
       "HF",
       img(78, 34, (151, 439, 249, 507), "2-nitrophenol, OH and NO2 on adjacent (ortho) positions of a benzene ring")),
  ["D"],
  p(img(78, 34, (145, 572, 403, 668), "2-nitrophenol with the intramolecular hydrogen bond between the OH hydrogen and the nitro group oxygen marked")))

q(79, "Hydrocarbons",
  p("Identify the correct reagents that would bring about the following transformation",
    img(79, 34, (151, 765, 461, 829), "cyclohexyl-CH2-CH=CH2 converted to cyclohexyl-CH2-CH2-CHO")),
  opts(r"(i) \(\mathrm{BH_3}\), (ii) \(\mathrm{H_2O_2/OH^-}\), (iii) PCC",
       r"(i) \(\mathrm{BH_3}\), (ii) \(\mathrm{H_2O_2/OH^-}\), (iii) alk. \(\mathrm{KMnO_4}\), (iv) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{H_2O/H^+}\), (ii) PCC",
       r"\(\mathrm{H_2O/H^+}\)"),
  ["A"],
  p(img(79, 34, (145, 1023, 532, 1282), "hydroboration with BH3 then oxidation with H2O2/OH- gives the primary alcohol cyclohexyl-CH2-CH2-CH2-OH, and PCC (mild oxidising agent) converts it to the aldehyde cyclohexyl-CH2-CH2-CHO", level=165)))

q(80, "Electrochemistry",
  p("Match List-I with List-II",
    "<table><tr><th>List-I (Conversion)</th><th>List-II (No. of Faraday required)</th></tr>"
    r"<tr><td>A. 1 mol of \(\mathrm{H_2O}\) to \(\mathrm{O_2}\)</td><td>I. 3F</td></tr>"
    r"<tr><td>B. 1 mol of \(\mathrm{MnO_4^-}\) to \(\mathrm{Mn^{2+}}\)</td><td>II. 2F</td></tr>"
    r"<tr><td>C. 1.5 mol of Ca from molten \(\mathrm{CaCl_2}\)</td><td>III. 1F</td></tr>"
    r"<tr><td>D. 1 mol of FeO to \(\mathrm{Fe_2O_3}\)</td><td>IV. 5F</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-II, B-IV, C-I, D-III"),
  ["D"],
  None)

at(35)

q(81, "The p-Block Elements",
  p("Given below are two statements:",
    r"Statement I: The boiling point of hydrides of Group 16 elements follow the order \(\mathrm{H_2O > H_2Te > H_2Se > H_2S}\)",
    r"Statement II: On the basis of molecular mass, \(\mathrm{H_2O}\) is expected to have lower boiling point than the other members of the group but due to the presence of extensive H-bonding in \(\mathrm{H_2O}\), it has higher boiling point.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Statement I is true but statement II is false",
       "Statement I is false but statement II is true", "Both statement I and statement II are true."),
  ["D"],
  None)

q(82, "Coordination Compounds",
  p("Given below are two statements:",
    r"Statement 1: Both \([\mathrm{Co(NH_3)_6}]^{3+}\) and \([\mathrm{CoF_6}]^{3-}\) complexes are octahedral but differ in their magnetic behaviour",
    r"Statement 2: \([\mathrm{Co(NH_3)_6}]^{3+}\) is diamagnetic whereas \([\mathrm{CoF_6}]^{3-}\) is paramagnetic",
    "In the light of above statements, choose the correct answer from the options given below:"),
  opts("Both Statements 1 and Statement II are false.", "Statements 1 is true but Statement II is false.",
       "Statements 1 is false but Statement II is true.", "Both Statements 1 and Statement II are true."),
  ["D"],
  None)

q(83, "Alcohols, Phenols and Ethers",
  p("Which one of the following alcohols reacts instantaneously with Lucas reagent ?"),
  opts(img(83, 35, (147, 1255, 313, 1315), "butan-2-ol, CH3-CH2-CH(OH)-CH3", level=165),
       img(83, 35, (147, 1352, 300, 1416), "2-methylpropan-1-ol, (CH3)2CH-CH2OH", level=165),
       img(83, 36, (149, 147, 257, 238), "2-methylpropan-2-ol, (CH3)3C-OH", level=165),
       r"\(\mathrm{CH_3 - CH_2 - CH_2 - CH_2OH}\)"),
  ["C"],
  p("1. " + img(83, 36, (168, 326, 398, 396), "butan-2-ol", level=165) + " 2° alcohol",
    "2. " + img(83, 36, (168, 428, 362, 488), "2-methylpropan-1-ol", level=165) + " primary alcohol",
    "3. " + img(83, 36, (168, 493, 284, 588), "2-methylpropan-2-ol", level=165) + " tertiary alcohol",
    r"4. \(\mathrm{CH_3 - CH_2 - CH_2 - CH_2OH}\) primary alcohol",
    "3° alcohols give instant white turbidity with Lucas reagent"))

at(36)

q(84, "Thermodynamics",
  p("Match List-I with List-II",
    "<table><tr><th>List-I (Process)</th><th>List-II (Conditions)</th></tr>"
    "<tr><td>A. Isothermal process</td><td>I. No heat exchange</td></tr>"
    "<tr><td>B. Isochoric process</td><td>II. Carried out at constant temp.</td></tr>"
    "<tr><td>C. Isobaric process</td><td>III. Carried out at constant volume</td></tr>"
    "<tr><td>D. Adiabatic process</td><td>IV. Carried out at constant pressure</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-II, C-III, D-I", "A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-II, D-I"),
  ["C"],
  p("<table><tr><td>A. Isothermal process</td><td>Carried out at constant temp.</td></tr>"
    "<tr><td>B. Isochoric process</td><td>Carried out at constant volume</td></tr>"
    "<tr><td>C. Isobaric process</td><td>Carried out at constant pressure</td></tr>"
    "<tr><td>D. Adiabatic process</td><td>No heat exchange</td></tr></table>"))

q(85, OB,
  p("On heating, some solid substances change from solid to vapour state without passing through liquid state. The technique used for the purification of such substances based on the above principle is known as"),
  opts("Sublimation", "Distillation", "Chromatography", "Crystallization"),
  ["A"],
  p("Sublimation is a purification technique used for solid substances that are converted into vapour state directly without going through liquid state."))

at(37)

q(86, "Alcohols, Phenols and Ethers",
  p("The products A and B obtained in the following reactions, respectively are",
    r"\(\mathrm{3ROH + PCl_3 \rightarrow 3RCl + A}\)",
    r"\(\mathrm{ROH + PCl_5 \rightarrow RCl + HCl + B}\)"),
  opts(r"\(\mathrm{POCl_3}\) and \(\mathrm{H_3PO_4}\)", r"\(\mathrm{H_3PO_4}\) and \(\mathrm{POCl_3}\)",
       r"\(\mathrm{H_3PO_3}\) and \(\mathrm{POCl_3}\)", r"\(\mathrm{POCl_3}\) and \(\mathrm{H_3PO_3}\)"),
  ["C"],
  p("The reactions are as follows",
    r"\(\mathrm{3ROH + PCl_3 \rightarrow 3RCl + H_3PO_3}\)",
    r"\(\mathrm{ROH + PCl_5 \rightarrow RCl + POCl_3 + HCl}\)",
    "Hence, correct answer is option (c)"))

q(87, "Electrochemistry",
  p(r"Mass in grams of copper deposited by passing 9.6487 A current through a voltmeter containing copper sulphate solution for 100 seconds is: (Given: Molar mass of Cu : 63 g mol<sup>-1</sup>, 1F = 96487 C)"),
  opts("0.315 g", "31.5 g", "0.0315 g", "3.15 g"),
  ["A"],
  p("The reaction is",
    r"\(\mathrm{Cu^{2+} + 2e^- \rightarrow Cu}\)",
    "Using Faraday's law",
    r"Moles \(\times\ n_f = \frac{it}{F}\)",
    r"\(\frac{W}{63} \times 2 = \frac{9.6487 \times 100}{96487}\)",
    r"\(W = \frac{0.63}{2} = 0.315\) g",
    "Hence, correct answer is (a)"))

q(88, "Equilibrium",
  p(r"Consider the following reactions in a sealed vessel at equilibrium with concentrations of \(\mathrm{N_2} = 3.0 \times 10^{-3}\) M, \(\mathrm{O_2} = 4.2 \times 10^{-3}\) M and NO = \(2.8 \times 10^{-3}\) M",
    r"\(\mathrm{2NO(g) \rightleftharpoons N_2(g) + O_2(g)}\)",
    r"If 0.1 mol L<sup>-1</sup> of NO(g) is taken in a closed vessel, what will be degree of dissociation (\(\alpha\)) of NO(g) at equilibrium?"),
  opts("0.0889", "0.8889", "0.717", "0.00889"),
  ["C"],
  None)

at(38)

q(89, "Coordination Compounds",
  p("Given below are two statements:",
    r"Statement I : \([\mathrm{Co(NH_3)_6}]^{3+}\) is a homoleptic complex whereas \([\mathrm{Co(NH_3)_4Cl_2}]^+\) is a heteroleptic complex.",
    r"Statement II : Complex \([\mathrm{Co(NH_3)_6}]^{3+}\) has one kind of ligands but \([\mathrm{Co(NH_3)_4Cl_2}]^+\) has more than one kind of ligands.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Statement I is true but statement II is false",
       "Statement I is false but statement II is true", "Both statement I and statement II are true."),
  ["D"],
  p(r"\([\mathrm{Co(NH_3)_6}]^{3+}\) has only one type of ligands, thus it is a homoleptic complex, however \([\mathrm{Co(NH_3)_4Cl_2}]^+\) has 2 types of ligands, \(\mathrm{NH_3}\) and \(\mathrm{Cl^-}\), therefore it is a heteroleptic complex."))

q(90, "Amines",
  p("Identify the major product C formed in the following reaction sequence:",
    r"\(\mathrm{CH_3 - CH_2 - CH_2 - I} \xrightarrow{\mathrm{NaCN}} A \xrightarrow[\text{Partial hydrolysis}]{\mathrm{OH^-}} B \xrightarrow[\mathrm{Br_2}]{\mathrm{NaOH}} C\) (major)"),
  opts("butylamine", "butanamide", r"\(\alpha\)-bromobutanoic acid", "propylamine"),
  ["D"],
  p(img(90, 38, (145, 862, 586, 1385), "1-iodopropane with NaCN gives butanenitrile (A), partial hydrolysis gives butanamide (B), and NaOH + Br2 (Hofmann bromamide degradation) gives propylamine (C)")))

q(91, DF,
  p("The pair of lanthanoid ions which are diamagnetic is"),
  opts(r"\(\mathrm{Ce^{3+}}\) and \(\mathrm{Eu^{2+}}\)", r"\(\mathrm{Gd^{3+}}\) and \(\mathrm{Eu^{3+}}\)",
       r"\(\mathrm{Pm^{3+}}\) and \(\mathrm{Sm^{3+}}\)", r"\(\mathrm{Ce^{4+}}\) and \(\mathrm{Yb^{2+}}\)"),
  ["D"],
  p(r"Ce: \(4f^1 5d^1 6s^2\); \(\mathrm{Ce^{4+}}\): \(4f^0\), zero unpaired electrons",
    r"Yb: \(4f^{14} 6s^2\); \(\mathrm{Yb^{2+}}\): \(4f^{14}\), zero unpaired electrons"))

at(39)

q(92, "Hydrocarbons",
  p("For the given reaction:",
    img(92, 39, (148, 451, 582, 558), "stilbene, two phenyl rings joined by CH=CH, treated with KMnO4/H+ to give the major product P"),
    "'P' is"),
  opts(img(92, 39, (155, 626, 346, 692), "benzoic acid, C6H5-COOH"),
       img(92, 39, (152, 726, 425, 822), "1,2-diphenylethane-1,2-diol, C6H5-CH(OH)-CH(OH)-C6H5"),
       img(92, 39, (151, 862, 357, 946), "benzil, C6H5-CO-CO-C6H5"),
       img(92, 39, (160, 981, 326, 1040), "benzaldehyde, C6H5-CHO")),
  ["A"],
  None)

q(93, "Some Basic Concepts of Chemistry",
  p("A compound X contains 32% of A, 20% of B and remaining percentage of C. Then, the empirical formula of X is (Given atomic masses of A = 64; B = 40; C = 32)"),
  opts(r"\(\mathrm{ABC_3}\)", r"\(\mathrm{AB_2C_2}\)", r"\(\mathrm{ABC_4}\)", r"\(\mathrm{A_2BC_2}\)"),
  ["A"],
  p("<table><tr><th>Elements</th><th>Mass%</th><th>Atomic mass</th><th>moles</th><th>Simplest ratio</th></tr>"
    "<tr><td>A</td><td>32</td><td>64</td><td>32/64 = 0.5</td><td>\\((0.5) \\times 2 = 1\\)</td></tr>"
    "<tr><td>B</td><td>20</td><td>40</td><td>20/40 = 0.5</td><td>\\((0.5) \\times 2 = 1\\)</td></tr>"
    "<tr><td>C</td><td>48</td><td>32</td><td>48/32 = 1.5</td><td>\\((1.5) \\times 2 = 3\\)</td></tr></table>",
    r"Empirical formula = \(\mathrm{ABC_3}\)"),
  note="The source table's Mass% and Atomic mass columns are garbled (it shows 32, 40, 32 for mass% and 40/32 for C's moles); retyped with the values given in the question (32%, 20%, remaining 48%) which give the same moles and ratio.")

at(40)

q(94, "Practical Chemistry",
  p("Given below are certain cations. Using inorganic qualitative analysis arrange them in increasing group number from 0 to VI",
    r"A. \(\mathrm{Al^{3+}}\)",
    r"B. \(\mathrm{Cu^{2+}}\)",
    r"C. \(\mathrm{Ba^{2+}}\)",
    r"D. \(\mathrm{Co^{2+}}\)",
    r"E. \(\mathrm{Mg^{2+}}\)",
    "Choose the correct answer from the options given below:"),
  opts("B, C, A, D, E", "E, C, D, B, A", "E, A, B, C, D", "B, A, D, C, E"),
  ["D"],
  p(r"Group II = \(\mathrm{Cu^{2+}}\)",
    r"Group III = \(\mathrm{Al^{3+}}\)",
    r"Group IV = \(\mathrm{Co^{2+}}\)",
    r"Group V = \(\mathrm{Ba^{2+}}\)",
    r"Group VI = \(\mathrm{Mg^{2+}}\)"),
  note="The printed solution lists the groups as II, II, III, IV, V for Cu, Al, Co, Ba, Mg; corrected to II, III, IV, V, VI (the order B, A, D, C, E is unchanged).")

q(95, "Thermodynamics",
  p(r"The work done during reversible isothermal expansion of one mole of hydrogen gas at 25°C from pressure of 20 atmosphere to 10 atmosphere is: (Given R = 2.0 cal K<sup>-1</sup> mol<sup>-1</sup>)".replace(r"°", "°")),
  opts("–413.14 calories", "413.14 calories", "100 calories", "0 calorie"),
  ["A"],
  p(r"\(W_{rev} = -2.303\, nRT \log\frac{P_1}{P_2}\)",
    r"\(= -2.303 \times 1 \times 2 \times 298 \log\frac{20}{10}\)",
    r"\(= -2.303 \times 2 \times 298 \log 2\)",
    r"\(= -413.19\) calories"))

q(96, "Haloalkanes and Haloarenes",
  p("Major products A and B formed in the following reaction sequence, are",
    img(96, 40, (150, 1318, 540, 1425), "2-methylcyclohexanol-type alcohol (H3C and OH on adjacent ring carbons) treated with PBr3 to give A (major), then with alc. KOH, heat, to give B (major)")),
  opts(img(96, 41, (145, 144, 533, 272), "option 1: A is the methylcyclohexyl bromide with Br at the carbon bearing the OH position, B is 4-methylcyclohexene"),
       img(96, 41, (145, 299, 538, 431), "option 2: A is a bromo-alcohol, B is a cyclohexenol (OH retained)"),
       img(96, 41, (145, 458, 530, 600), "option 3: A is a bromo-alcohol, B is 2-methylcyclohexanone"),
       img(96, 41, (145, 627, 530, 783), "option 4: A is 2-methylcyclohexyl bromide, B is 1-methylcyclohexene (the more substituted alkene)")),
  ["D"],
  p(img(96, 41, (145, 838, 545, 971), "the alcohol with PBr3 (SN2) gives the bromide A, and alc. KOH elimination (Saytzeff) gives the more substituted alkene B")),
  note="Options are structure images; the alt text of options 1-3 is approximate. Answer (d) matches the NTA key for code R3.")

at(41)

q(97, "Chemical Kinetics",
  p(r"The rate of a reaction quadruples when temperature changes from 27°C to 57°C. Calculate the energy of activation.".replace(r"°", "°"),
    r"Given R = 8.314 J K<sup>-1</sup> mol<sup>-1</sup>, log 4 = 0.6021"),
  opts("380.4 kJ/mol", "3.80 kJ/mol", "3804 kJ/mol", "38.04 kJ/mol"),
  ["D"],
  p(r"\(\log\frac{k_2}{k_1} = \frac{E_a}{2.303R}\left[\frac{T_2 - T_1}{T_1 T_2}\right]\)",
    r"\(\log 4 = \frac{E_a}{2.303 \times 8.314}\left[\frac{30}{300 \times 330}\right]\)",
    r"\(E_a = \frac{0.602 \times 2.303 \times 8.31 \times 10 \times 330}{1000} = 38.04\) kJ/mol"))

at(42)

q(98, "Practical Chemistry",
  p(r"During the preparation of Mohr's salt solution (Ferrous ammonium sulphate), which of the following acid is added to prevent hydrolysis of \(\mathrm{Fe^{2+}}\) ion?"),
  opts("Concentrated sulphuric acid", "Dilute nitric acid", "dilute sulphuric acid", "dilute hydrochloric acid"),
  ["C"],
  p("Cationic hydrolysis takes place during crystallization of Mohr's salt, which needs to be avoided. Cationic hydrolysis leads to acidic solution, so dilute acid is added to suppress hydrolysis.",
    "In order to avoid contamination, the same anion acid is used."))

q(99, "Solutions",
  p(r"The plot of osmotic pressure (\(\Pi\)) vs concentration (mol L<sup>-1</sup>) for a solution gives a straight line with slope 25.73 L bar mol<sup>-1</sup>. The temperature at which the osmotic pressure measurement is done is: (Use R = 0.083 L bar mol<sup>-1</sup> K<sup>-1</sup>)"),
  opts("310°C", "25.73°C", "12.05°C", "37°C"),
  ["D"],
  p(r"\(\Pi = CRT\)",
    img(99, 42, (145, 751, 332, 821), "graph of osmotic pressure against concentration c, a straight line with slope m = RT"),
    r"\(\because m = RT = 25.73\) L bar mol<sup>-1</sup>",
    r"\(\Rightarrow 0.083 \times T = 25.73\)",
    r"\(T = 310\) K or \(37^\circ\)C"))

q(100, "Chemical Bonding and Molecular Structure",
  p("Identify the correct answer."),
  opts(r"\(\mathrm{BF_3}\) has non-zero dipole moment",
       r"Dipole moment of \(\mathrm{NF_3}\) is greater than that of \(\mathrm{NH_3}\)",
       r"Three canonical forms can be drawn for \(\mathrm{CO_3^{2-}}\) ion.",
       "Three resonance structures can be drawn for ozone."),
  ["C"],
  p("1) " + img(100, 42, (145, 1210, 315, 1360), "BF3, planar with F-B-F angles of 120 degrees"),
    r"\(\mu_{net} = 0\) due to symmetric structure, so it has zero dipole moment",
    "2) " + img(100, 43, (145, 160, 495, 300), "NH3 and NF3 with the lone-pair dipole and the N-H or N-F bond dipoles: in NH3 they point the same way, in NF3 the bond dipoles oppose the lone pair"),
    r"So, \(\mu_{\mathrm{NH_3}} > \mu_{\mathrm{NF_3}}\)",
    "3) " + img(100, 43, (145, 375, 632, 520), "three equivalent resonance (canonical) structures of the carbonate ion, with the C=O double bond at each of the three oxygens"),
    "4) " + img(100, 43, (145, 525, 378, 655), "two resonance structures of ozone")))

paper.save()
