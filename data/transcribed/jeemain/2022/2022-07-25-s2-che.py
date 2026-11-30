"""25 Jul 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>:",
    "<strong>List I (molecule)</strong>",
    r"A. \(\mathrm{XeO_3}\)", r"B. \(\mathrm{XeF_2}\)", r"C. \(\mathrm{XeOF_4}\)", r"D. \(\mathrm{XeF_6}\)",
    "<strong>List II (hybridization; shape)</strong>",
    r"I. \(\mathrm{sp^3d}\); linear", r"II. \(\mathrm{sp^3}\); pyramidal", r"III. \(\mathrm{sp^3d^3}\); distorted octahedral", r"IV. \(\mathrm{sp^3d^2}\); square pyramidal",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-I, C-IV, D-III", "A-II, B-IV, C-III, D-I", "A-IV, B-II, C-III, D-I", "A-IV, B-II, C-I, D-III"),
  ["A"],
  p(r"\(\mathrm{XeO_3}\): \(\mathrm{sp^3}\), pyramidal.",
    img(1, 2, (350, 1020, 498, 1182), "XeO3: xenon at the centre bonded to three oxygen atoms, with one lone pair on top (pyramidal)", level=250),
    r"\(\mathrm{XeF_2}\): \(\mathrm{sp^3d}\), linear.",
    img(1, 2, (342, 1183, 498, 1380), "XeF2: two fluorine atoms above and below xenon, with three lone pairs in the equatorial plane (linear)", level=250),
    r"\(\mathrm{XeOF_4}\): \(\mathrm{sp^3d^2}\), square pyramidal.",
    img(1, 3, (348, 122, 490, 260), "XeOF4: xenon bonded to one oxygen on top and four fluorine atoms in a plane, with one lone pair at the bottom (square pyramidal)", level=250),
    r"\(\mathrm{XeF_6}\): \(\mathrm{sp^3d^3}\), distorted octahedral.",
    img(1, 3, (342, 294, 492, 430), "XeF6: xenon bonded to six fluorine atoms with one lone pair (distorted octahedral)", level=250)))

at(3)

q(2, "Solutions",
  p(r"Two solutions A and B are prepared by dissolving 1 g of non-volatile solutes X and Y, respectively in 1 kg of water. The ratio of depression in freezing points for A and B is found to be 1:4. The ratio of molar masses of X and Y is"),
  opts("1:4", "1:0.25", "1:0.20", "1:5"),
  ["B"],
  p(r"\(\Delta T_f = iK_f m\)",
    r"\((\Delta T_f)_x = iK_f m_x\)",
    r"\((\Delta T_f)_y = iK_f m_y\)",
    r"\(\dfrac{(\Delta T_f)_x}{(\Delta T_f)_y} = \dfrac{m_x}{m_y}\)",
    r"\(\dfrac{1}{4} = \dfrac{1}{M_x} \times \dfrac{M_y}{1}\)",
    r"\(\dfrac{M_x}{M_y} = \dfrac{4}{1} = \dfrac{1}{\frac{1}{4}} = \dfrac{1}{0.25}\)"))

at(4)

q(3, "Equilibrium",
  p(r"\(K_{a_1}\), \(K_{a_2}\) and \(K_{a_3}\) are the respective ionization constants for the following reactions (a), (b), and (c).",
    r"(a) \(\mathrm{H_2C_2O_4 \rightleftharpoons H^+ + HC_2O_4^-}\)",
    r"(b) \(\mathrm{HC_2O_4^- \rightleftharpoons H^+ + C_2O_4^{2-}}\)",
    r"(c) \(\mathrm{H_2C_2O_4 \rightleftharpoons 2H^+ + C_2O_4^{2-}}\)",
    r"The relationship between \(K_{a_1}\), \(K_{a_2}\) and \(K_{a_3}\) is given as"),
  opts(r"\(K_{a_3} = K_{a_1} + K_{a_2}\)", r"\(K_{a_3} = K_{a_1} - K_{a_2}\)", r"\(K_{a_3} = K_{a_1} / K_{a_2}\)", r"\(K_{a_3} = K_{a_1} \times K_{a_2}\)"),
  ["D"],
  p(r"\(K_{a_3} = K_{a_1} \times K_{a_2}\)"),
  note="The question prints the product of reaction (b) as HC2O4(2-); it is C2O4(2-), as in reaction (c). Reactions are printed with = signs, written here as equilibrium arrows.")

q(4, "Electrochemistry",
  p(r"The molar conductivity of a conductivity cell filled with 10 moles of 20 mL NaCl solution is \(\Lambda_{m1}\) and that of 20 moles another identical cell having 80 mL NaCl solution is \(\Lambda_{m2}\). The conductivities exhibited by these two cells are same.",
    r"The relationship between \(\Lambda_{m2}\) and \(\Lambda_{m1}\) is"),
  opts(r"\(\Lambda_{m2} = 2\Lambda_{m1}\)", r"\(\Lambda_{m2} = \Lambda_{m1}/2\)", r"\(\Lambda_{m2} = \Lambda_{m1}\)", r"\(\Lambda_{m2} = 4\Lambda_{m1}\)"),
  ["A"],
  p(r"\(\Lambda_m = \dfrac{K \times 1000}{M}\)",
    r"\(\dfrac{\Lambda_{m_1}}{\Lambda_{m_2}} = \dfrac{M_2}{M_1}\)",
    r"\(\dfrac{\Lambda_{m_1}}{\Lambda_{m_2}} = \left(\dfrac{20 \times 1000}{80}\right)\left(\dfrac{20}{10 \times 1000}\right) = \dfrac{1}{2}\)",
    r"\(\Lambda_{m_2} = 2\Lambda_{m_1}\)"))

at(5)

q(5, "Surface Chemistry",
  p("For micelle formation, which of the following statements are correct?",
    "A. Micelle formation is an exothermic process.",
    "B. Micelle formation is an endothermic process.",
    "C. The entropy change is positive.",
    "D. The entropy change is negative."),
  opts("A and D only", "A and C only", "B and C only", "B and D only"),
  ["C"],
  p(r"Micelle formation is spontaneous therefore \(\Delta S > 0\).",
    r"Micelle formation decrease stability of colloidal solution so enthalpy should be positive \(\Delta H > 0\)."),
  status="NEEDS_REVIEW",
  note="Answer changed from the printed A to C pending a check. The printed key A (A and D: exothermic, entropy negative) contradicts its own working, which says ΔS > 0 and ΔH > 0 (B and C, option C). ΔS > 0 is certain (micelle formation is entropy-driven), which rules out options A and D; the choice between B ('A and C') and C ('B and C') turns on the sign of ΔH, which is small and is usually taught as positive. To finish: check the NTA final key for 25 Jul 2022 Shift 2 Chemistry Q5; if it is option 3 (B and C), mark this OK, and if it is option 2 (A and C), set the answer to B.")

q(6, "Classification of Elements and Periodicity in Properties",
  p("The first ionization enthalpies of Be, B, N and O follow the order"),
  opts(r"O \(\lt\) N \(\lt\) B \(\lt\) Be", r"Be \(\lt\) B \(\lt\) N \(\lt\) O", r"B \(\lt\) Be \(\lt\) N \(\lt\) O", r"B \(\lt\) Be \(\lt\) O \(\lt\) N"),
  ["D"],
  p(r"Be = \(1s^2, 2s^2\)", r"B = \(1s^2, 2s^2, 2p^1\)", r"N = \(1s^2, 2s^2, 2p^3\)", r"O = \(1s^2, 2s^2, 2p^4\)",
    "As IE of N > O [due to half-filled configuration]",
    "IE of Be > B [due to penetration effect]",
    r"So, correct order \(\Rightarrow\) B \(\lt\) Be \(\lt\) O \(\lt\) N."))

q(7, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements.",
    "Statement I: Pig iron is obtained by heating cast iron with scrap iron.",
    "Statement II: Pig iron has a relatively lower carbon content than that of cast iron.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are <strong>not</strong> correct.",
       "Statement I is correct but Statement II is <strong>not</strong> correct.", "Statement I is <strong>not</strong> correct but Statement II is correct."),
  ["B"],
  p("Cast iron are formed by pig iron and scrap iron.",
    r"Pig iron \(\Rightarrow\) Carbon 4%",
    r"Cast iron \(\Rightarrow\) Carbon 3%"))

at(6)

q(8, "Hydrogen",
  p("High purity (>99.95%) dihydrogen is obtained by"),
  opts("reaction of zinc with aqueous alkali.", "electrolysis of acidified water using platinum electrodes.",
       "electrolysis of warm aqueous barium hydroxide solution between nickel electrodes.", "reaction of zinc with dilute acid."),
  ["C"],
  p("High purity (>99.95%) dihydrogen is obtained by electrolysis of warm aqueous barium hydroxide solution between nickel electrodes."))

q(9, "The s-Block Elements",
  p("The correct order of density is"),
  opts(r"Be > Mg > Ca > Sr", r"Sr > Ca > Mg > Be", r"Sr > Be > Mg > Ca", r"Be > Sr > Mg > Ca"),
  ["C"],
  p("Element: Be, Mg, Ca, Sr", r"Density (gram/\(\mathrm{cm^3}\)): 1.84, 1.74, 1.55, 2.63"))

q(10, "The p-Block Elements",
  p(r"The total number of acidic oxides from the following list is",
    r"\(\mathrm{NO,\ N_2O,\ B_2O_3,\ N_2O_5,\ CO,\ SO_3,\ P_4O_{10}}\)"),
  opts("3", "4", "5", "6"),
  ["B"],
  p(r"Acidic oxide \(\Rightarrow\) \(\mathrm{B_2O_3,\ P_4O_{10},\ SO_3,\ N_2O_5}\)",
    r"Neutral oxide \(\Rightarrow\) \(\mathrm{NO,\ N_2O,\ CO}\)"))

at(7)

q(11, "Coordination Compounds",
  p(r"The correct order of energy of absorption for the following metal complexes is",
    r"A: \(\mathrm{[Ni(en)_3]^{2+}}\), B: \(\mathrm{[Ni(NH_3)_6]^{2+}}\), C: \(\mathrm{[Ni(H_2O)_6]^{2+}}\)"),
  opts(r"C \(\lt\) B \(\lt\) A", r"B \(\lt\) C \(\lt\) A", r"C \(\lt\) A \(\lt\) B", r"A \(\lt\) C \(\lt\) B"),
  ["A"],
  p(r"All are \(\mathrm{Ni^{2+}}\) complex so stronger the ligand, greater is splitting of d orbital and greater is amount of energy absorbed.",
    r"Order of strength of ligands: en > \(\mathrm{NH_3}\) > \(\mathrm{H_2O}\)",
    r"\(E = \dfrac{hc}{\lambda}\)"),
  note="The solution prints Ni2- for the metal ion; it is Ni(2+).")

q(12, "Environmental Chemistry",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I</strong>", "A. Sulphate", "B. Fluoride", "C. Nicotine", "D. Sodium arsinite",
    "<strong>List II</strong>", "I. Pesticide", "II. Bending of bones", "III. Laxative effect", "IV. Herbicide",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-IV, D-I", "A-IV, B-III, C-II, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-II, C-IV, D-I"),
  ["C"],
  p("It is fact."))

at(8)

q(13, "Hydrocarbons",
  p("Major product of the following reaction is",
    img(13, 8, (195, 155, 635, 240), "an ester of acrylic acid with allyl alcohol, CH2=CH-C(=O)-O-CH2-CH=CH2, reacting with 2 HBr", level=215)),
  opts(img(13, 8, (205, 262, 600, 392), "ester with Br on the carbon next to the carbonyl (CH3-CHBr-C(=O)-O-) and a bromine at the end of an n-propyl chain, -O-CH2CH2CH2Br", level=215),
       img(13, 8, (645, 262, 880, 392), "ester with Br on the carbon next to the carbonyl (CH3-CHBr-C(=O)-O-) and Br on the middle carbon of the propyl group, -O-CH2-CHBr-CH3", level=215),
       img(13, 8, (205, 405, 600, 510), "ester with a bromine at the end of the acyl chain (BrCH2CH2-C(=O)-O-) and a bromine at the end of an n-propyl chain, -O-CH2CH2CH2Br", level=215),
       img(13, 8, (640, 390, 935, 510), "ester with a bromine at the end of the acyl chain (BrCH2CH2-C(=O)-O-) and Br on the middle carbon of the propyl group, -O-CH2-CHBr-CH3", level=215)),
  ["D"],
  p(img(13, 8, (170, 540, 940, 890), "mechanism: protonation of the carbonyl oxygen of the unsaturated ester, conjugate addition of Br- at the terminal carbon, then H+ adds to the allyl double bond to give a secondary carbocation and Br- gives the 2-bromopropyl ester of 3-bromopropanoic acid", level=215)))

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("What is the major product of the following reaction?",
    img(14, 8, (215, 950, 480, 1075), "2-methylpropanal, (CH3)2CH-CHO, treated with OH- in H2O", level=215)),
  opts(img(14, 8, (215, 1085, 425, 1190), "an unsaturated aldehyde: OHC-C(CH3)2-CH=C(CH3)2 type structure with a C=C double bond", level=215),
       img(14, 8, (645, 1085, 870, 1190), "the aldol product, an aldehyde with a CH(OH) group: OHC-C(CH3)2-CH(OH)-CH(CH3)2", level=215),
       img(14, 8, (210, 1205, 425, 1300), "a keto-aldehyde: OHC-C(CH3)2-C(=O)-CH(CH3)2", level=215),
       img(14, 8, (645, 1195, 830, 1300), "an unsaturated aldehyde: OHC-C(CH3)=C(CH3)2 type structure", level=215)),
  ["B"],
  p(img(14, 9, (170, 120, 690, 262), "aldol reaction: two molecules of 2-methylpropanal with OH- in H2O give the aldol product (CH3)2CH-CH(OH)-C(CH3)2-CHO", level=215)))

at(9)

q(15, "Alcohols, Phenols and Ethers",
  p("Arrange the following in decreasing acidic strength.",
    img(15, 9, (200, 315, 800, 535), "four substituted phenols: (A) 4-nitrophenol, (B) 3-nitrophenol, (C) 3-methoxyphenol, (D) 4-methoxyphenol", level=215)),
  opts(r"A > B > C > D", r"B > A > C > D", r"D > C > A > B", r"D > C > B > A"),
  ["A"],
  p(r"\(\mathrm{-NO_2}\) group is a strong \(-m\) and \(-I\) group whereas \(\mathrm{-OCH_3}\) is a \(+m\) and \(-I\) group.",
    img(15, 9, (300, 710, 850, 890), "the four phenols with their effects: 4-nitrophenol -I, -m; 3-nitrophenol -I; 3-methoxyphenol -I; 4-methoxyphenol +m greater than -I", level=215)))

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{CH_3-CH_2-CN \xrightarrow[Ether]{CH_3MgBr} A \xrightarrow{H_3O^+} B \xrightarrow[HCl]{Zn-Hg} C}\)",
    "The product C is"),
  opts(r"\(\mathrm{CH_3-CH_2-CH_2-CH_3}\)", r"\(\mathrm{CH_3-CH_2-C(=O)-CH_3}\)", r"\(\mathrm{CH_3-CH_2-CH(OH)-CH_3}\)", r"\(\mathrm{CH_3-CH_2-CH=CH_2}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3-CH_2-C{\equiv}N \xrightarrow{CH_3MgBr} CH_3-CH_2-C(=NMgBr)-CH_3 \xrightarrow{H_3O^+} CH_3-CH_2-C(=O)-CH_3 \xrightarrow{Zn-Hg/HCl} CH_3-CH_2-CH_2-CH_3}\)"))

at(10)

q(17, "Polymers",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>:",
    "<strong>List I (Polymer)</strong>", "A. Nylon 6,6", "B. Low density polythene", "C. High density polythene", "D. Teflon",
    "<strong>List II (used for items)</strong>", "I. Buckets", "II. Non-stick utensils", "III. Bristles of brushes", "IV. Toys",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"),
  ["B"],
  p("Applications of polymers from NCERT."))

q(18, "Biomolecules",
  p(r"Glycosidic linkage between C1 of \(\alpha\)-glucose and C2 of \(\beta\)-fructose is found in"),
  opts("maltose", "sucrose", "lactose", "amylose"),
  ["B"],
  p(img(18, 11, (165, 125, 700, 370), "structure of sucrose: alpha-D-glucose and beta-D-fructose joined by a glycosidic linkage between C1 of glucose and C2 of fructose", level=215)))

at(11)

q(19, "Chemistry in Everyday Life",
  p("Some drugs bind to a site other than the active site of an enzyme. This site is known as"),
  opts("non-active site", "allosteric site", "competitive site", "therapeutic site"),
  ["B"],
  p("Some drugs do not bind to the enzyme's active site. These bind to a different site of enzyme which is called <strong>allosteric site</strong>.",
    img(19, 11, (455, 755, 735, 950), "an enzyme with its active site (a notch on top) and, at a different place on the enzyme, a separate allosteric site", level=215)))

q(20, "Practical Chemistry",
  p("In base vs. acid titration, at the end point methyl orange is present as"),
  opts("quinonoid form", "heterocyclic form", "phenolic form", "benzenoid form"),
  ["A"],
  p("For an acid base titration, methyl orange exist at end point as quinonoid form.",
    img(20, 11, (125, 1255, 1090, 1390), "methyl orange: the benzenoid form of the anion (yellow in colour) changes with H+ to the quinonoid form of the anion (pinkish red in colour)", level=215)))

at(12)

q(21, "Some Basic Concepts of Chemistry",
  p(r"56.0 L of nitrogen gas is mixed with excess of hydrogen gas and it is found that 20 L of ammonia gas is produced. The volume of unused nitrogen gas is found to be ____ L."),
  [],
  {"value": 46, "tolerance": 0},
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)",
    r"At \(t = 0\): \(\mathrm{N_2}\) 56 litre, \(\mathrm{H_2}\) excess, \(\mathrm{NH_3}\) 0; finally \(\mathrm{N_2}\) \(56 - 10 = 46\) litre, \(\mathrm{NH_3}\) 20 litre.",
    r"Volume of \(\mathrm{N_2(g)}\) remain unreacted = 46 litre"))

q(22, "States of Matter",
  p(r"A sealed flask with a capacity of 2 \(\mathrm{dm^3}\) contains 11 g of propane gas. The flask is so weak that it will burst if the pressure becomes 2 MPa. The minimum temperature at which the flask will burst is ____ \(^\circ\)C. [Nearest integer]",
    r"(Given: \(R = 8.3\ \mathrm{J\,K^{-1}\,mol^{-1}}\). Atomic masses of C and H are 12u and 1u, respectively.) (Assume that propane behaves as an ideal gas.)"),
  [],
  {"value": 1655, "tolerance": 0},
  p(r"\(V = 2\) L", r"\(n = \dfrac{11}{44} = \dfrac{1}{4}\) mole", r"\(P = 2 \times 10^6\ \mathrm{N/m^2}\)", r"\(PV = nRT\)",
    r"\(2 \times 10^6\ \dfrac{\mathrm{N}}{\mathrm{m^2}} \times 2 \times 10^{-3}\ \mathrm{m^3} = \dfrac{1}{4}\ \mathrm{mole} \times 8.3\ \dfrac{\mathrm{J}}{\mathrm{mol\,K}} \times T\)",
    r"\(T = \dfrac{4000}{2.075} = 1927.7\) K",
    r"\(t = 1927.7 - 273 = 1654.7\,^\circ\mathrm{C} \approx 1655\,^\circ\mathrm{C}\)"),
  key="Verified on review (printed key: 1655)",
  note="The printed working skipped a step: PV/(nR) gives T = 1927.7 K, and 1927.7 - 273 = 1654.7 °C ≈ 1655 °C, so the key 1655 is in degrees Celsius as asked. The missing step has been added.")

q(23, "Structure of Atom",
  p("When the excited electron of a H atom from n = 5 drops to the ground state, the maximum number of emission lines observed are ____."),
  [],
  {"value": 10, "tolerance": 0},
  p("In single H atom if electron jumps from n = 5 to ground state, it can fall step by step n = 5 to 4 to 3 to 2 to 1.",
    "So, maximum no. of spectral line = 4."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 4)",
  note="Still open (NTA's 10 is kept for now). The question speaks of 'the excited electron of a H atom', i.e. one atom, which can give at most 4 lines (5 → 4 → 3 → 2 → 1); 10 = n(n - 1)/2 is the count for a sample of many atoms. To finish: check the NTA final key for 25 Jul 2022 Shift 2 Chemistry Q23; if it is 10, mark this OK with 10, otherwise set the value to 4 (the best answer for the wording as printed).")

at(13)

q(24, "Thermodynamics",
  p(r"While performing a thermodynamics experiment, a student made the following observations.",
    r"\(\mathrm{HCl + NaOH \rightarrow NaCl + H_2O}\)  \(\Delta H = -57.3\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}\)  \(\Delta H = -55.3\ \mathrm{kJ\,mol^{-1}}\)",
    r"The enthalpy of ionization of \(\mathrm{CH_3COOH}\) as calculated by the student is ____ \(\mathrm{kJ\,mol^{-1}}\). (nearest integer)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{HCl + NaOH \rightarrow NaCl + H_2O}\)  \(\Delta H_1 = -57.3\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}\)  \(\Delta H_2 = -55.3\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}\)  \(\Delta H_3 = ?\)",
    r"\(\Delta H_3 = \Delta H_2 - \Delta H_1 = +2.0\ \mathrm{kJ\,mol^{-1}}\)"),
  note="The printed working reads \"ΔH3 = ΔH2 – ΔH2\"; it is ΔH2 – ΔH1, which gives +2.0 as printed.")

q(25, "Chemical Kinetics",
  p(r"For the decomposition of azomethane, \(\mathrm{CH_3N_2CH_3(g) \rightarrow CH_3CH_3(g) + N_2(g)}\), a first order reaction, the variation in partial pressure with time at 600 K is given as",
    img(25, 13, (200, 625, 700, 945), "graph of ln(p/p0) against t/s: a straight line sloping downward from the vertical axis, labelled slope = -3.465 x 10^4", level=215),
    r"The half life of the reaction is ____ \(\times 10^{-5}\) s. [Nearest integer]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(k = \dfrac{1}{t}\ln\left(\dfrac{P_0}{P}\right)\)",
    r"\(-kt = \ln\left(\dfrac{P}{P_0}\right)\)",
    r"\(\ln\left(\dfrac{P}{P_0}\right) = (-k)t\)",
    r"slope \(= -k = -3.465 \times 10^4\)",
    r"\(k = 3.465 \times 10^4\ \mathrm{sec^{-1}}\)",
    r"\(t_{1/2} = \dfrac{0.693}{3.465 \times 10^4} = \dfrac{1}{5} \times 10^{-4}\ \mathrm{sec} = 2 \times 10^{-5}\ \mathrm{sec}\)"))

at(14)

q(26, "Chemical Bonding and Molecular Structure",
  p(r"The sum of number of lone pairs of electrons present on the central atoms of \(\mathrm{XeO_3}\), \(\mathrm{XeOF_4}\) and \(\mathrm{XeF_6}\), is ____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{XeO_3}\): no. of lone pair = 1, \(\mathrm{sp^3}\), pyramidal.",
    img(26, 14, (280, 230, 425, 388), "XeO3: xenon bonded to three oxygen atoms with one lone pair on top (pyramidal)", level=250),
    r"\(\mathrm{XeOF_4}\): no. of lone pair = 1, \(\mathrm{sp^3d^2}\), square pyramidal.",
    img(26, 14, (275, 432, 418, 570), "XeOF4: xenon bonded to one oxygen on top and four fluorine atoms in a plane, with one lone pair at the bottom", level=250),
    r"\(\mathrm{XeF_6}\): no. of lone pair = 1, \(\mathrm{sp^3d^3}\), distorted octahedral.",
    img(26, 14, (270, 612, 420, 752), "XeF6: xenon bonded to six fluorine atoms with one lone pair (distorted octahedral)", level=250)))

q(27, "The d- and f-Block Elements",
  p(r"The spin-only magnetic moment value of \(\mathrm{M^{3+}}\) ion (in gaseous state) from the pairs \(\mathrm{Cr^{3+}/Cr^{2+}}\), \(\mathrm{Mn^{3+}/Mn^{2+}}\), \(\mathrm{Fe^{3+}/Fe^{2+}}\) and \(\mathrm{Co^{3+}/Co^{2+}}\) that has negative standard electrode potential, is ____ B.M. [Nearest integer]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{M^{3+}|M^{2+}}\): \(\mathrm{Cr^{3+}|Cr^{2+}}\) \(E^\circ = -0.41\) V; \(\mathrm{Mn^{3+}|Mn^{2+}}\) 1.57 V; \(\mathrm{Fe^{3+}|Fe^{2+}}\) 0.77 V; \(\mathrm{Co^{3+}|Co^{2+}}\) 1.97 V.",
    r"So, negative value of electrode potential for \(\mathrm{M^{3+}|M^{2+}}\) is for \(\mathrm{Cr^{3+}|Cr^{2+}}\).",
    r"So, \(\mathrm{Cr^{3+}} = [\mathrm{Ar}]_{18}\ 3d^3\)",
    r"\(\mu = \sqrt{n(n+2)} = \sqrt{3(3+2)} = \sqrt{15}\) BM \(= 3.87 \approx 4\)"),
  note="The printed working gives √15 = 3.97; the value is 3.87, which still rounds to the printed answer 4.")

at(15)

q(28, "Alcohols, Phenols and Ethers",
  p(r"A sample of 4.5 mg of an unknown monohydric alcohol, R-OH was added to methylmagnesium iodide. A gas is evolved and is collected and its volume measured to be 3.1 mL. The molecular weight of the unknown alcohol is ____ g/mol. [Nearest integer]"),
  [],
  {"value": 33, "tolerance": 0},
  p(r"\(\mathrm{R{-}OH + CH_3^-Mg^{2+}I^- \longrightarrow CH_4 + (RO)MgI}\)  (\(\mathrm{CH_4}\): 3.1 mL)",
    r"\(\dfrac{4.5 \times 10^{-3}}{M} = \dfrac{3.1}{22400}\)",
    r"\(M = 32.52 \approx 33\) g/mole",
    r"<strong>Note:</strong> In question S.T.P. should be mentioned."),
  note="The source notes that the question should state S.T.P.; the answer assumes it.")

q(29, "Practical Chemistry",
  p("The separation of two coloured substances was done by paper chromatography. The distances travelled by solvent front, substance A and substance B from the base line are 3.25 cm, 2.08 cm and 1.05 cm, respectively. The ratio of \\(R_f\\) values of A to B is ____."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(R_f = \dfrac{\text{distance travelled by the solute}}{\text{distance travelled by the solvent}}\)",
    r"\(R_{f_A} = \dfrac{2.08}{3.25} = 0.64\)",
    r"\(R_{f_B} = \dfrac{1.05}{3.25} = 0.32\)",
    r"Ratio \(= \dfrac{R_{f_A}}{R_{f_B}} = \dfrac{0.64}{0.32} = 2\)"))

q(30, "Hydrocarbons",
  p(r"The total number of monobromo derivatives formed by the alkanes with molecular formula \(\mathrm{C_5H_{12}}\) is (excluding stereo isomers) ____."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{CH_3-CH_2-CH_2-CH_2-CH_3}\) = 3 mono-bromination products.",
    r"\(\mathrm{(CH_3)_2CH-CH_2-CH_3}\) (2-methylbutane) = 4 mono-bromination products.",
    r"\(\mathrm{C(CH_3)_4}\) (2,2-dimethylpropane) = 1 mono-bromination product.",
    "Total = 3 + 4 + 1 = 8."))

paper.save()
