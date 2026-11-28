"""1 Feb 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-02-01-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Coordination Compounds",
  p(r"Which of the following complex will show largest splitting of d-orbitals ?"),
  opts(r"\(\mathrm{[Fe(C_2O_4)_3]^{3-}}\)", r"\(\mathrm{[Fe(CN)_6]^{3-}}\)", r"\(\mathrm{[Fe(NH_3)_6]^{3+}}\)", r"\(\mathrm{[FeF_6]^{3-}}\)"),
  ["B"],
  p(r"\(\mathrm{CN^-}\) is a strong ligand, so \(\mathrm{[Fe(CN)_6]^{3-}}\) has maximum CFSE"),
  note="Option (4) is printed as [F6F6]3-; it is read as [FeF6]3-, as the other options are all iron complexes.")

q(32, "Haloalkanes and Haloarenes",
  p("Identify the incorrect option from the following :"),
  opts(img(32, 2, (170, 375, 600, 425), "neopentyl bromide, (CH3)3C-CH2-Br, with alcoholic KOH gives neopentyl alcohol (CH3)3C-CH2-OH + KBr"),
       img(32, 2, (170, 425, 620, 510), "chlorobenzene with (i) NaOH, 623 K, 300 atm and (ii) HCl gives phenol"),
       img(32, 2, (170, 500, 680, 555), "1-bromopropane with aqueous KOH gives propan-1-ol + KBr"),
       img(32, 2, (170, 555, 770, 660), "chlorobenzene + acetyl chloride (H3C-CO-Cl) with anhydrous AlCl3 gives 2-chloroacetophenone (CH3CO ortho to Cl) + HCl")),
  ["A"],
  p(img(32, 2, (170, 722, 1085, 810), "neopentyl bromide will not undergo elimination with alcoholic KOH as it has no alpha hydrogen, nor will it undergo substitution to give neopentyl alcohol, as it has extensive alpha-branching")))

q(33, "Practical Chemistry",
  p("Match List I with List II :",
    "<strong>List-I (Test)</strong>", "(A) Molisch's Test", "(B) Biuret Test", "(C) Carbylamine Test", "(D) Schiff's Test",
    "<strong>List-II (Functional group/Class of Compound)</strong>", "(I) Peptide", "(II) Carbohydrate", "(III) Primary amine", "(IV) Aldehyde",
    "Choose the correct answer from the options given below :"),
  opts("A – III ; B – IV ; C – II ; D – I", "A – II ; B – I ; C – III ; D – IV",
       "A – III ; B – IV ; C – I ; D – II", "A – I ; B – II ; C – III ; D – IV"),
  ["B"],
  p("Based on facts."))

q(34, "Coordination Compounds",
  p(r"A solution of \(\mathrm{FeCl_3}\) when treated with \(\mathrm{K_4[Fe(CN)_6]}\) gives a prussiun blue precipitate due to the formation of :"),
  opts(r"\(\mathrm{Fe[Fe(CN)_6]}\)", r"\(\mathrm{K[Fe_2(CN)_6]}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"\(\mathrm{Fe_3[Fe(CN)_6]_2}\)"),
  ["C"],
  p(r"\(\mathrm{4Fe^{3+} + 3[Fe(CN)_6]^{4-} \longrightarrow Fe_4[Fe(CN)_6]_3 \downarrow}\) Prussian blue precipitate."))

at(3)

q(35, "Coordination Compounds",
  p("Which of the following are the example of double salt?",
    r"A. \(\mathrm{FeSO_4.(NH_4)_2SO_4.6H_2O}\)", r"B. \(\mathrm{CuSO_4.4NH_3.H_2O}\)",
    r"C. \(\mathrm{K_2SO_4.Al_2(SO_4)_3.24H_2O}\)", r"D. \(\mathrm{Fe(CN)_2.4KCN}\)",
    "Choose the correct answer"),
  opts("A and B only", "A, B and D only", "A and C only", "B and D only"),
  ["C"],
  p(r"\(\mathrm{FeSO_4.(NH_4)_2SO_4.6H_2O}\), \(\mathrm{K_2SO_4.Al_2(SO_4)_3.24H_2O}\) are example double salt."))

q(36, "Alcohols, Phenols and Ethers",
  p("Decreasing order of dehydration of the following alcohols is",
    img(36, 3, (240, 480, 560, 615), "four alcohols: (A) phenol, (B) cyclohexa-2,4-dien-1-ol, (C) cyclohex-3-en-1-ol, (D) cyclohex-2-en-1-ol")),
  opts("a > d > b > c", "d > b > c > a", "b > a > d > c", "b > d > c > a"),
  ["D"],
  p(r"Ease of dehydration \(\propto\) stability of carbocation."))

q(37, "Biomolecules",
  p("The correct representation in six membered pyranose form for the following sugar [X] is",
    img(37, 3, (385, 795, 545, 1035), "Fischer projection of sugar X: CHO at top; HO on left at C2 and C3 with H on right; H on left at C4 and C5 with OH on right; CH2OH at bottom")),
  opts(img(37, 3, (160, 1040, 410, 1190), "pyranose ring with CH2OH at the top left carbon and ring oxygen at top right"),
       img(37, 3, (590, 1040, 840, 1190), "pyranose ring with CH2OH at the top left carbon and ring oxygen at top right"),
       img(37, 3, (160, 1190, 410, 1340), "pyranose ring with H2COH at the top left carbon and ring oxygen at top right"),
       img(37, 3, (590, 1190, 840, 1340), "pyranose ring with H2COH at the top left carbon and ring oxygen at top right")),
  ["A"],
  p(img(37, 4, (100, 130, 730, 210), "pyranose form has a 6 member cycle, similar to pyran")))

at(4)

q(38, "Chemical Bonding and Molecular Structure",
  p(r"Resonance in carbonate ion (\(\mathrm{CO_3^{2-}}\)) is",
    img(38, 4, (170, 240, 620, 358), "three resonance structures of the carbonate ion connected by double-headed arrows, each with one C=O and two C-O-"),
    "Which of the following is true?"),
  opts("All these structures are in dynamic equilibrium with each other.",
       "Each structure exists for equal amount of time.",
       r"\(\mathrm{CO_3^{2-}}\) has a single structure i.e, resonance hybrid of the above three structures.",
       "It is possible to identify each structure individually by some physical or chemical method."),
  ["C"],
  p(r"\(\mathrm{CO_3^{2-}}\) exist as resonance hybrid"))

q(39, "Hydrogen",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> Hydrogen is an environment friendly fuel.",
    "<strong>Reason R:</strong> Atomic number of hydrogen is 1 and it is a very light element.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both A and R are true and R is the correct explanation of A", "A is true but R is false",
       "A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A"),
  ["D"],
  p("Dihydrogen is used in fuel cells for generating electrical energy. It has many advantages over the conventional fossil fuels and electric power. It does not produce any pollution and releases greater energy per unit mass of fuel in comparison to gasoline and other fuels."))

q(40, "The Solid State",
  p(r"Which of the following represents the lattice structure of \(\mathrm{A_{0.95}O}\) containing \(\mathrm{A^{2+}}\), \(\mathrm{A^{3+}}\) and \(\mathrm{O^{2-}}\) ions?",
    img(40, 4, (170, 1030, 560, 1322), "legend: red dot A2+, green dot A3+, black dot O2-; lattice A is a square grid of alternating A2+ and O2- ions in which one lattice site in the second row from the bottom is an O2- and two sites are A3+ (green) with an A2+ site missing between them"),
    img(40, 5, (170, 125, 470, 385), "lattice B: square grid of alternating A2+ and O2- ions with two A3+ ions (green) and no vacancy"),
    img(40, 5, (170, 385, 515, 695), "lattice C: square grid of alternating A2+ and O2- ions with one A3+ ion (green) and two extra O2- ions in interstitial positions")),
  opts("A and B only", "B and C only", "A only", "B only"),
  ["C"],
  p(r"One \(\mathrm{A^{+2}}\) is missing, then two \(\mathrm{A^{2+}}\) ions are converted into \(\mathrm{A^{3+}}\) ion, so 0.05 \(\mathrm{A^{2+}}\) ion are missing and (0.05\(\times\)2) \(\mathrm{A^{2+}}\) ion are converted into \(\mathrm{A^{3+}}\) ion, so for each \(\mathrm{O^{2-}}\) total \(\mathrm{A^{2+}}\) ion 0.85 and \(\mathrm{A^{3+}}\) ion is 0.1.",
    r"For 20 \(\mathrm{O^{2-}}\) ion total 17 \(\mathrm{A^{2+}}\) ion and 2 \(\mathrm{A^{3+}}\) ions."))

at(5)

q(41, "Environmental Chemistry",
  p("How can photochemical smog be controlled?"),
  opts("By using catalytic convertors in the automobiles/industry.", "By complete combustion of fuel.",
       "By using catalyst.", "By using tall chimneys."),
  ["A"],
  p("Fact from NCERT-XI (vol.-2) Pg. 405"))

q(42, "The s-Block Elements",
  p("Match List I with List II :",
    "<strong>List-I</strong>", "(A) Slaked lime", "(B) Dead burnt plaster", "(C) Caustic soda", "(D) Washing soda",
    "<strong>List-II</strong>", r"(I) NaOH", r"(II) \(\mathrm{Ca(OH)_2}\)", r"(III) \(\mathrm{Na_2CO_3.10H_2O}\)", r"(IV) \(\mathrm{CaSO_4}\)",
    "Choose the correct answer from the options given below:"),
  opts("(A) - III, (B) - IV, (C) - II, (D) – I", "(A) - III, (B) - II, (C) - IV, (D) – I",
       "(A) - I, (B) - IV, (C) - II, (D) – III", "(A) - II, (B) - IV, (C) - I, (D) - III"),
  ["A"],
  p(r"Slaked Lime: \(\mathrm{Ca(OH)_2}\)", r"Caustic Soda: NaOH", r"Washing Soda: \(\mathrm{Na_2CO_3.10H_2O}\)", r"Dead Burnt Plaster: \(\mathrm{CaSO_4}\)"),
  status="NEEDS_REVIEW",
  key="Resonance prints NTA (1) and Reso (1)",
  note="The keyed option (1) pairs (A) with (III) and (C) with (II), which contradicts the printed working (slaked lime = Ca(OH)2, caustic soda = NaOH, washing soda = Na2CO3.10H2O, dead burnt plaster = CaSO4). The working leads to option (4): (A)-(II), (B)-(IV), (C)-(I), (D)-(III). The key is recorded as printed.")

at(6)

q(43, "Chemistry in Everyday Life",
  p("Match List I with List II :",
    "<strong>List-I</strong>", "(A) Tranquilizers", "(B) Aspirin", "(C) Antibiotic", "(D) Antiseptic",
    "<strong>List-II</strong>", "(I) Anti blood clotting", "(II) Salvarsan", "(III) antidepressant drugs", "(IV) soframicine",
    "Choose the correct answer from the options given below:"),
  opts("(A) - II, (B) - IV, (C) - I, (D) – II", "(A) - IV, (B) - II, (C) - I, (D) – II",
       "(A) - III, (B) - I, (C) - II, (D) – IV", "(A) - II, (B) - I, (C) - III, (D) - IV"),
  ["C"],
  p("Based on fact given in NCERT."))

q(44, "The d- and f-Block Elements",
  p(r"Highest oxidation state of Mn is exhibited in \(\mathrm{Mn_2O_7}\). The correct statements about \(\mathrm{Mn_2O_7}\); are",
    "(A) Mn is tetrahedrally surrounded by oxygen atoms.", "(B) Mn is octahedrally surrounded by oxygen atoms.",
    "(C) Contains Mn-O-Mn bridge.", "(D) Contains Mn-Mn bond.",
    "Choose the correct answer from the options given below:"),
  opts("A and D only", "A and C only", "B and C only", "B and D only"),
  ["B"],
  p(r"\(\mathrm{Mn_2O_7}\)",
    img(44, 6, (310, 950, 490, 1110), "structure of Mn2O7: two Mn atoms joined through a bridging O, each Mn also carrying three terminal oxygens (O=Mn), tetrahedral"),
    r"\(sp^3\) hybridisation, tetrahedral"))

q(45, "The p-Block Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Chlorine can easily combine with oxygen to form oxides; and the product has a tendency to explode",
    "<strong>Statement II:</strong> Chemical reactivity of an element can be determined by its reaction with oxygen and halogens.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Both the Statements I and II are false", "Both the Statements I and II are true",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["B"],
  p(r"Chlorine forms explosive oxide. \(\mathrm{O_2}\) &amp; \(\mathrm{F_2}\) reacts with most of the elements."))

at(7)

q(46, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> In an Ellingham diagram, the oxidation of carbon to carbon monoxide shows a negative slope with respect to temperature.",
    "<strong>Reason R:</strong> CO tends to get decomposed at higher temperature.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is correct but R is not correct", "A is not correct but R is correct",
       "Both A and R are correct and R is the correct explanation of A",
       "Both A and R are correct but R is NOT the correct explanation of A"),
  ["A"],
  p(r"\(\mathrm{C_{(s)} + \frac{1}{2}O_{2(g)} \longrightarrow CO_{(g)}}\)",
    r"\(\Delta n_g = +\frac{1}{2}\)",
    "as number of moles of gas increases entropy increases.",
    r"\(\Delta S = +ve\)", r"\(\Delta G = \Delta H - T\Delta S\)", r"slope = \(-\Delta S = -ve\)",
    "CO is not decomposed at high temperature."))

q(47, "States of Matter",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Amongst He, Ne, Ar and Kr; 1 g of activated charcoal adsorbs more of Kr",
    r"<strong>Reason R:</strong> The critical volume \(V_c\) (\(\mathrm{cm^3\ mol^{-1}}\)) and critical pressure \(P_c\) (atm) is highest for Krypton but the compressibility factor at critical point \(Z_c\) is lowest for Krypton.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both A and R are true but R is NOT the correct explanation of A", "Both A and R are true and R is the correct explanation of A",
       "A is false but R is true", "A is true but R is false"),
  ["D"],
  p("Since Kr has maximum moles mass it has more Vander waal forces so critical temperature is high &amp; gas having more critical temperature is more adsorbed on activated charcoal.",
    "At critical points compressibility facto Z is same for all gases."))

at(8)

q(48, "Alcohols, Phenols and Ethers",
  p("In the following reaction, 'A' is :",
    img(48, 8, (180, 155, 740, 285), "an amino alcohol, (S)-2-amino-3-methylbutan-1-ol (isopropyl, NH2 and CH2OH on the stereocentre), with diethyl carbonate EtO-CO-OEt gives 'A' (major product)")),
  opts(img(48, 8, (170, 290, 360, 440), "oxazolidin-2-one ring (NH-C(=O)-O) bearing the isopropyl group at C4"),
       img(48, 8, (605, 320, 850, 440), "amino ester: the amino alcohol with CH2COOEt in place of CH2OH"),
       img(48, 8, (170, 465, 390, 595), "carbamate: NHCOOEt at the stereocentre with CH2OH retained"),
       img(48, 8, (605, 440, 820, 595), "2-ethoxy-oxazoline ring (N=C(OEt)-O) bearing the isopropyl group")),
  ["A"],
  p(r"Given reactant undergoes \(\mathrm{S_N^2}\)th reaction with diethyl carbonate."))

q(49, "The s-Block Elements",
  p("Choose the correct statement(s):",
    "A. Beryllium oxide is purely acidic in nature.",
    r"B. Beryllium carbonate is kept in the atmosphere of \(\mathrm{CO_2}\).",
    "C. Beryllium sulphate is readily soluble in water.", "D. Beryllium shows anomalous behavior.",
    "Choose the correct answer from the options given below:"),
  opts("A, B and C only", "B, C and D only", "A and B only", "A only"),
  ["B"],
  p(r"BeO is amphoteric. \(\mathrm{BeSO_4}\), and \(\mathrm{MgSO_4}\) are readily soluble in water. Beryllium, the first member of the Group 2 metals, shows anomalous behaviour as compared to magnesium and rest of the members. Beryllium carbonate is unstable."))

q(50, "Hydrocarbons",
  p("But-2-yne is reacted separately with one mole of Hydrogen as shown below:",
    img(50, 8, (170, 1095, 600, 1168), "CH3-C triple bond C-CH3 with H2, Pd/C, heat gives (A); with Na/liq. NH3 gives (B)"),
    "A. A is more soluble than B.",
    "B. The boiling point &amp; melting point of A are higher and lower than B respectively.",
    "C. A is more polar than B because dipole moment of A is zero.",
    r"D. \(\mathrm{Br_2}\) adds easily to B than A.",
    "Identify the incorrect statements from the options given below:"),
  opts("A, C &amp; D only", "A and B only", "B, C &amp; D only", "B and C only"),
  ["C"],
  p(img(50, 9, (170, 150, 1092, 590), "table comparing (B) trans-but-2-ene (mu = 0) and (A) cis-but-2-ene (mu not 0): dipole moment A > B (cis has a resultant of dipoles while in trans the dipole moments cancel out); boiling point A > B (higher dipole moment gives larger intermolecular force of attraction); solubility in water A > B (more polar molecules are more soluble in water); melting point B > A (more symmetric isomers pack better in the crystal lattice and trans isomers are more symmetric than cis)"),
    "The correct answer should be (C) and (D) only."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance marks this question Bonus, while NTA's key is option (3). Resonance's working ends 'The correct answer should be (C) and (D) only', which is not among the options, and its comparison table makes statements A, B and C true, which does not fit the question asking for the incorrect statements. The option printed as (3) is recorded as NTA's key.")

at(9)

q(51, "Solutions",
  p(r"The density of 3 M solution of NaCl is 1.0 g \(\mathrm{mL^{-1}}\). Molality of the solution is \(\times\) ______ \(10^{-2}\) m. (Nearest integer).",
    r"Given: Molar mass of Na and Cl is 23 and 35.5 g \(\mathrm{mol^{-1}}\) respectively ."),
  [], {"value": 364, "tolerance": 0},
  p(r"Molality(m) = \(\frac{M \times 1000}{1000 \times d - M \times M_{solute}}\)",
    r"= \(\frac{3 \times 1000}{1000 \times 1 - 3 \times 58.5}\)",
    r"= 3.6386 m", r"= 363.86 \(\times 10^{-2}\) m &nbsp; Ans. = 364"))

q(52, "Redox Reactions",
  p("Sum of oxidation states of bromine in bromic acid and pebromic acid is_________."),
  [], {"value": 12, "tolerance": 0},
  p(r"\(\mathrm{HBrO_4}\) \(\rightarrow\) Perbromic acid",
    r"(+1) + x + 4(\(-\)2) = 0, so x = +7",
    r"\(\mathrm{HBrO_3}\) \(\rightarrow\) Bromic acid",
    r"(+1) + x + 3(\(-\)2) = 0, so x = +5",
    "Sum of oxidation numbers of Bromine = 7 + 5 = 12"))

at(10)

q(53, "Solutions",
  p(r"25 mL of an aqueous solution of KCl was found to require 20 mL of 1 M \(\mathrm{AgNO_3}\) solution when titrated using \(\mathrm{K_2CrO_4}\) as an indicator. What is the depression in freezing point of KCl solution of the given concentration?",
    "______ (Nearest integer)",
    r"(Given : \(K_f\) = 2.0 K kg \(\mathrm{mol^{-1}}\))",
    r"Assume (1) 100% ionization and (2) density of the aqueous solution as 1 g \(\mathrm{mL^{-1}}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"25 ml KCl v/s 20 mL of 1M \(\mathrm{AgNO_3}\)",
    r"Molarity of KCl = \(\frac{20 \times 1}{25} = \frac{4}{5}\) M = \(\frac{0.8\ \mathrm{mol}}{\mathrm{L}}\)",
    "1 L solution has 0.8 mol KCl", r"1 L \(\Rightarrow\) 1000 g solution",
    r"mass of KCl = 0.8 \(\times\) 74.5 = 59.6 \(\approx\) 60",
    r"mass of solvent \(\Rightarrow\) 1000 \(-\) 60 = 940 g = 0.940 kg",
    r"\(\Delta T_f = K_f\, m\, i\) = 3.40 \(\approx\) 3"))

q(54, "Chemical Kinetics",
  p("A and B are two substances undergoing radioactive decay in a container. The half life of A is 15 min and that of B is 5 min. If the initial concentration of B is 4 times that of A they both start decaying at the same time, how much time will it take for the concentration of both of them to be same?",
    "______ min."),
  [], {"value": 15, "tolerance": 0},
  p(r"\(t_{1/2}\)\(_A\) = 15 min", r"\(t_{1/2}\)\(_B\) = 5 min", r"\([B]_{initial} = 4[A]_{initial}\)",
    r"\([B]_{final} = [B]_{initial}\left(\frac{1}{2}\right)^{t/5}\)",
    r"\([A]_{final} = [A]_{initial}\left(\frac{1}{2}\right)^{t/15}\)",
    r"\([B]_{final} = [A]_{final}\)", "t = 15"))

at(11)

q(55, "Equilibrium",
  p(r"(i) X(g) \(\rightleftharpoons\) Y(g) + Z(g) &nbsp; \(K_{p1}\) = 3",
    r"(ii) A(g) \(\rightleftharpoons\) 2B(g) &nbsp; \(K_{p2}\) = 3",
    r"If the degree of dissociation and initial concentration of both the reactants X(g) and A(g) are equal, then the ratio of the total pressure at equilibrium \(\left(\frac{P_1}{P_2}\right)\) is equal to x : 1. The value of x is ______ (Nearest integer)"),
  [], {"value": 12, "tolerance": 0},
  p(r"X(g) \(\rightleftharpoons\) Y(g) + Z(g) &nbsp; \(K_{P_1} = \frac{\alpha^2}{1-\alpha^2} \times P_1 = 3\)",
    r"A(g) \(\rightleftharpoons\) 2B(g) &nbsp; \(K_{P_2} = \frac{4\alpha^2}{1-\alpha^2} \times P_2 = 1\)",
    r"\(\frac{K_{P_1}}{K_{P_2}} = \frac{P_1}{4P_2} = \frac{3}{1}\)",
    r"so \(\left(\frac{P_1}{P_2}\right) = 12\)"),
  status="NEEDS_REVIEW",
  note="The question prints Kp2 = 3, but the working (and the key, 12) uses Kp2 = 1. With Kp2 = 3 as printed, P1/(4 P2) = Kp1/Kp2 = 1 and x would be 4. Question left as printed; the key is as printed.")

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The total number of chiral compounds from the following is ______.",
    img(56, 11, (170, 715, 880, 1095), "five compounds: (1) 4-benzylidenecyclohexane-1-carboxylic acid with COOH on a wedge; (2) a naphthalene derivative: 2-naphthyl-O-CH2-CH(OH)-CH2-O-(8-chloro-1-naphthyl); (3) tartaric acid in Fischer projection (COOH, HO-H, HO-H... COOH); (4) a cyclohexane-hexol (inositol) with six OH groups on wedges and hashes; (5) 2-methylenecyclopropane-1,2... a methylenecyclopropane with two COOH groups on wedges")),
  [], {"value": 2, "tolerance": 0},
  p(img(56, 11, (170, 1170, 640, 1335), "the benzylidenecyclohexane carboxylic acid and the 2-naphthyloxy chloronaphthyloxy propanol compounds"),
    "are chiral, as they have neither plane of symmetry nor centre of symmetry."))

at(12)

q(57, "Electrochemistry",
  p(r"At what pH, given half cell \(\mathrm{MnO_4^-}\) (0.1M) | \(\mathrm{Mn^{2+}}\) (0.001 M) will have electrode potential of 1.282 V? ______ (Nearest Integer)",
    r"Given \(E^o_{\mathrm{MnO_4^-|Mn^{2+}}}\) = 1.54 V, \(\frac{2.303RT}{F}\) = 0.059 V"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}\) &nbsp; (\(10^{-1}\) M, \(10^{-3}\) M)",
    r"\(E_{RP} = E^0_{RP} - \frac{0.059}{5}\log\frac{[\mathrm{Mn^{2+}}]}{[\mathrm{MnO_4^-}][\mathrm{H^+}]^8}\)",
    r"\(1.282 = 1.54 - \frac{0.059}{5}\log\frac{10^{-3}}{10^{-1} \times [\mathrm{H^+}]^8}\)",
    r"\(-0.258 = -\frac{0.06}{5}[\log 10^{-2} - 8\log[\mathrm{H^+}]]\)",
    r"\(-0.258 = -\frac{0.06}{5}[-2 + 8\,\mathrm{pH}]\)",
    r"\(-21.5 = 2 - 8\,\mathrm{pH}\)",
    r"\(+\frac{23.5}{8} = \mathrm{pH}\)",
    r"pH = 2.9375 \(\approx\) 3"))

q(58, "Structure of Atom",
  p(r"Electrons in a cathode ray tube have been emitted with a velocity of 1000 m \(\mathrm{s^{-1}}\). The number of following statements which is/are <u>true</u> about the emitted radiation is______________.",
    r"Given: h = 6 \(\times\) \(10^{-34}\) J s, \(m_e\) = 9 \(\times\) \(10^{-31}\) kg.",
    "(1) The deBroglie wavelength of the electron emitted is 666.67 nm.",
    "(2) The characteristic of electrons emitted depend upon the material of the electrodes of the cathode ray tube.",
    "(3) The cathode rays start from cathode and move towards anode.",
    "(4) The nature of the emitted electrons depends on the nature of the gas present in cathode ray tube."),
  [], {"value": 2, "tolerance": 0},
  p(r"Given mass of \(e^-\) = 9 \(\times\) \(10^{-31}\) kg &nbsp; h = 6 \(\times\) \(10^{-34}\) J/sec",
    r"wavelength (\(\lambda\)) = \(\frac{h}{m_e v_e} = \frac{6 \times 10^{-34}}{9 \times 10^{-31} \times 10^3}\)",
    r"= \(\frac{2}{3} \times 10^{-6}\) m = 0.66667 \(\times\) \(10^{-6}\) m = 666.67 \(\times\) \(10^{-9}\) m = 666.67 nm",
    "Cathode rays does not depends on nature of gas and metal plate."))

at(13)

q(59, "Thermodynamics",
  p("At 25ºC, the enthalpy of the following processes are given:",
    r"\(\mathrm{H_2(g) + O_2(g) \rightarrow 2OH(g)}\) &nbsp; \(\Delta H^o\) = 78 kJ \(\mathrm{mol^{-1}}\)",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \rightarrow H_2O(g)}\) &nbsp; \(\Delta H^o\) = 242 kJ \(\mathrm{mol^{-1}}\)",
    r"\(\mathrm{H_2(g) \rightarrow 2H(g)}\) &nbsp; \(\Delta H^o\) = 436 kJ \(\mathrm{mol^{-1}}\)",
    r"\(\mathrm{\frac{1}{2}O_2(g) \rightarrow O(g)}\) &nbsp; \(\Delta H^o\) = 249 kJ \(\mathrm{mol^{-1}}\)",
    "What would be the value of X for the following reaction? ______ (Nearest integer)",
    r"\(\mathrm{H_2O(g) \rightarrow H(g) + OH(g)}\) &nbsp; \(\Delta H^o\) = X kJ \(\mathrm{mol^{-1}}\)"),
  [], {"value": 499, "tolerance": 0},
  p(r"\(\mathrm{2H_2O \rightarrow 2H_2 + O_2}\) &nbsp; \(\Delta H\) = +242 \(\times\) 2 = 484",
    r"\(\mathrm{H_2 + O_2 \rightarrow 2OH}\) &nbsp; \(\Delta H\) = 78",
    r"\(\mathrm{2H_2O \rightarrow H_2 + 2OH}\) &nbsp; \(\Delta H\) = 562",
    r"\(\mathrm{H_2 \rightarrow 2H}\) &nbsp; \(\Delta H\) = 436",
    r"\(\mathrm{2H_2O \rightarrow 2H + 2OH}\) &nbsp; \(\Delta H\) = 998",
    r"\(\mathrm{H_2O \rightarrow H + OH}\) &nbsp; \(\Delta H\) = 499"),
  note="The printed reaction reads 'ΔHº = kJ mol-1' with the symbol X missing; it is written here as X, as the question asks for the value of X.")

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Number of isomeric compounds with molecular formula \(\mathrm{C_9H_{10}O}\) which",
    "(i) do not dissolve in NaOH.", "(ii) do not dissolve in HCl.", "(iii) do not give orange precipitate with 2,4-DNP.",
    r"(iv) on hydrogenation give identical compound with molecular formula \(\mathrm{C_9H_{12}O}\) is ________."),
  [], {"value": 2, "tolerance": 0},
  p(r"(A) \(\mathrm{C_9H_{10}O}\) \(\xrightarrow{H_2/Pd}\) \(\mathrm{C_9H_{12}O}\) (B); DU = 5 for (A), DU = 4 for (B)",
    "Observation: aromatic (phenyl group)",
    r"No reaction with NaOH/KOH \(\Rightarrow\) no acidic group",
    r"Not soluble in HCl \(\Rightarrow\) not aniline or ester",
    r"No reaction with NaOH/KOH \(\Rightarrow\) no aldehyde group",
    r"No reaction with 2,4-DNP \(\Rightarrow\) no carbonyl group",
    r"Therefore only unsaturated phenyl ether is expected in \(\mathrm{C_9H_{10}O}\).",
    img(60, 13, (170, 1012, 1092, 1325), "table of the unsaturated aryl ether isomers of C9H12O after hydrogenation: vinyl anisole (o, m, p: 3), styryl methyl ether, allyl phenyl ether, benzyl vinyl ether, vinyl tolyl ether (o, m, p: 3), alpha-methoxystyrene, isopropenyl phenyl ether, propenyl phenyl ether")),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 12)",
  note="NTA's key is 2 but Resonance's own answer is 12; its working lists 12 isomers (3 + 3 counted for o, m, p positions plus 6 others) without stating how the condition 'identical hydrogenation product' is applied.")

paper.save()
