"""4 Apr 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(31, "Equilibrium",
  p(r"The equilibrium constant for the reaction",
    r"\(\mathrm{SO_3(g) \rightleftharpoons SO_2(g) + \frac{1}{2}O_2(g)}\) is \(K_C = 4.9 \times 10^{-2}\).",
    r"The value of \(K_C\) for the reaction given below is",
    r"\(\mathrm{2SO_2(g) + O_2(g) \rightleftharpoons 2SO_3(g)}\) is"),
  opts("4.9", "41.6", "49", "416"),
  ["D"],
  p(r"\(K'_C = \left(\frac{1}{K_C}\right)^2 = \left(\frac{1}{4.9 \times 10^{-2}}\right)^2\)",
    r"\(K'_C = 416.49\)"))

q(32, "Haloalkanes and Haloarenes",
  p(r"Find out the major product formed from the following reaction. [Me: \(\mathrm{-CH_3}\)]",
    img(32, 12, (185, 738, 540, 825), "A cyclopentene ring with a Br on each of the two carbons next to the C=C (cis-3,5-dibromocyclopentene, with the C=C drawn at the bottom), treated with Me2NH (2 equiv)")),
  opts(img(32, 12, (215, 835, 405, 925), "Cyclopentene with the C=C at the right-hand bottom bond and an NMe2 group on each of the two carbons flanking it on the outer side"),
       img(32, 12, (465, 830, 600, 942), "Cyclopentene with the C=C at the left bond and two NMe2 groups on adjacent carbons, one on each of the two carbons at the right of the ring"),
       img(32, 12, (730, 838, 925, 935), "Cyclopentene with the C=C at the bottom bond and an NMe2 group on each of the two carbons flanking it from above, on the outer side"),
       img(32, 12, (963, 825, 1095, 935), "Cyclopentene with the C=C at the left-hand bond and two NMe2 groups on adjacent carbons on the right of the ring")),
  ["B"],
  p(img(32, 12, (255, 985, 640, 1355), "Mechanism: the dibromo compound reacts with Me2NH by SN2 to lose HBr and give an aziridinium (three-membered ring) intermediate with N+Me2; a second Me2NH opens it by SN2 and loss of H+ to give the vicinal bis(dimethylamino)cyclopentene"),
    "The above mechanism valid for both cis and trans isomers. So the products are same for both cis and trans isomers."))

at(13)

q(33, "The p-Block Elements",
  p(r"When \(\mathrm{MnO_2}\) and \(\mathrm{H_2SO_4}\) is added to a salt (A), the greenish yellow gas liberated as salt (A) is :"),
  opts(r"\(\mathrm{NaBr}\)", r"\(\mathrm{CaI_2}\)", r"\(\mathrm{KNO_3}\)", r"\(\mathrm{NH_4Cl}\)"),
  ["D"],
  p(r"\(\mathrm{2NH_4Cl + MnO_2 + 2H_2SO_4 \xrightarrow{\Delta} MnSO_4 + (NH_4)_2SO_4 + 2H_2O + Cl_2\uparrow}\) (greenish yellow gas)"))

q(34, "Chemical Bonding and Molecular Structure",
  p("The correct statement/s about Hydrogen bonding is/are :",
    "A. Hydrogen bonding exists when H is covalently bonded to the highly electronegative atom.",
    "B. Intermolecular H bonding is present in o-nitro phenol",
    "C. Intramolecular H bonding is present in HF.",
    "D. The magnitude of H bonding depends on the physical state of the compound.",
    "E. H-bonding has powerful effect on the structure and properties of compounds.",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A only", "A, D, E only", "A, B, D only", "A, B, C only"),
  ["B"],
  p("(A) Generally hydrogen bonding exists when H is covalently bonded to the highly electronegative atom like F, O, N.",
    "(B) Intramolecular H bonding is present in",
    img(34, 13, (255, 575, 420, 745), "o-Nitrophenol: a benzene ring with an OH group and an adjacent NO2 group; the OH hydrogen is joined by a dotted hydrogen bond to an oxygen of the nitro group, closing a chelate ring"),
    "(C) Intermolecular Hydrogen bonding is present in HF",
    "(D) The magnitude has Hydrogen bonding in solid state is greater than liquid state.",
    "(E) Hydrogen bonding has powerful effect on the structure &amp; properties of compound like melting point, boiling point, density etc."))

q(35, "Hydrocarbons",
  p(img(35, 13, (185, 895, 685, 1025), "Cyclohexene (methylcyclohexene: a methyl group on the double-bond carbon) with reagent A gives the keto-aldehyde OHC-CH2CH2CH2CH2-CO-CH3; with reagent B this gives the sodium salt of the aldehyde-acid OHC-CH2CH2CH2CH2-COO- Na+"),
    r"In the above chemical reaction sequence \"A\" and \"B\" respectively are :"),
  opts(r"\(\mathrm{O_3,\ Zn/H_2O}\) and \(\mathrm{NaOH(alc.)/I_2}\)",
       r"\(\mathrm{H_2O,\ H^+}\) and \(\mathrm{NaOH(alc.)/I_2}\)",
       r"\(\mathrm{H_2O,\ H^+}\) and \(\mathrm{KMnO_4}\)",
       r"\(\mathrm{O_3,\ Zn/H_2O}\) and \(\mathrm{KMnO_4}\)"),
  ["A"],
  p(img(35, 13, (185, 1215, 630, 1355), "1-Methylcyclohexene with O3, Zn/H2O (A) gives the keto-aldehyde; with NaOH/I2 (B) this gives the sodium carboxylate of the aldehyde-acid plus CHI3")))

at(14)

q(36, "Alcohols, Phenols and Ethers",
  p("Common name of Benzene-1, 2-diol is"),
  opts("quinol", "resorcinol", "catechol", "o-cresol"),
  ["C"],
  p(img(36, 14, (190, 210, 325, 310), "Benzene ring with two OH groups on adjacent carbons"),
    "IUPAC name : Benzene-1,2-diol",
    "Common name : catechol"))

q(37, "Hydrocarbons",
  p(img(37, 14, (185, 388, 670, 565), r"CH3-CH2-CH2-Br + NaOH in C2H5OH gives Product A; Product A with H2O/H+ gives Product B; Product A with diborane then H2O/H2O2/OH- gives Product C"),
    "Consider the above reactions, identify product B and product C."),
  opts("B = C = 2-Propanol", "B = 2-Propanol C = 1-Propanol", "B = 1-Propanol C = 2-Propanol", "B = C = 1-Propanol"),
  ["B"],
  p(img(37, 14, (185, 745, 690, 1045), "1-Bromopropane with NaOH/C2H5OH gives propene (product); propene with H2O/H+ gives 2-propanol [B]; propene with B2H6 then H2O/H2O2/OH- gives 1-propanol [C]")))

q(38, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The adsorbent used in adsorption chromatography is/are",
    "A. silica gel",
    "B. alumina",
    "C. quick lime",
    "D. magnesia",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("B only", "C and D only", "A and B only", "A only"),
  ["C"],
  p("The most common polar and acidic support used is adsorption chromatography is silica. The surface silanol groups on their supported to adsorb polar compounds and work particularly well for basic substances. Alumina is the example of polar and basic adsorbent that is used in adsorption chromatography."))

at(15)

q(39, "Haloalkanes and Haloarenes",
  p(img(39, 15, (185, 100, 660, 212), "A benzene ring joined through CH2 to CH(Br) which is joined to CH(CH3)2 (1-bromo-3-methyl-1-phenylbutane skeleton: Ph-CH2-CHBr-CH(CH3)2), treated with KOH (alc.), heat, to give major product P"),
    "Product P is"),
  opts(img(39, 15, (215, 232, 305, 368), "Phenyl group on a carbon that has a C=CH2 double bond and an isopropyl group"),
       img(39, 15, (725, 255, 920, 352), "Phenyl-CH=CH-CH(CH3)2: a styrene-type alkene with the double bond conjugated to the benzene ring, followed by an isopropyl group"),
       img(39, 15, (213, 368, 390, 458), "Phenyl-CH2-CH=C(CH3)2: the double bond at the far end bearing two methyl groups"),
       img(39, 15, (725, 362, 915, 462), "Phenyl-CH2-CH2-C(CH3)=CH2: a terminal alkene with a methyl group, two carbons from the benzene ring")),
  ["B"],
  p(img(39, 15, (185, 515, 650, 635), "The bromo compound with alc. KOH, heat gives phenyl-CH=CH-CH(CH3)2 (major product)")))

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Correct order of stability of carbanion is",
    img(40, 15, (185, 692, 610, 820), "Four carbanions: (a) cyclopropenyl anion (three-membered ring with a C=C and a negative charge), (b) cyclobutyl anion (four-membered ring with a negative charge), (c) cyclopentyl anion (five-membered ring with a negative charge), (d) cyclopentadienyl anion (five-membered ring with two C=C and a lone pair on the carbon)")),
  opts("c &gt; b &gt; d &gt; a", "a &gt; b &gt; c &gt; d", "d &gt; a &gt; c &gt; b", "d &gt; c &gt; b &gt; a"),
  ["D"],
  p("As we know compound (d) is aromatic and the compound (a) is anti-aromatic. Hence compound (d) is most stable and compound (a) is least stable among these in compound (b) and (c) carbon atom of that positive charge is sp<sup>3</sup> hybridised they on the basis of angle strain theory compound (c) is more stable than compound (b).",
    img(40, 15, (195, 980, 595, 1095, ), "Stability order: cyclopentadienyl anion greater than cyclopentyl anion greater than cyclobutyl anion greater than cyclopropenyl anion")),
  note=r"The source's solution says 'carbon atom of that positive charge is sp3 hybridised' for the carbanions (b) and (c); this is printed as is.")

q(41, "Classification of Elements and Periodicity in Properties",
  p("The correct order of the first ionization enthalpy is"),
  opts(r"\(\mathrm{Al > Ga > Tl}\)", r"\(\mathrm{Ga > Al > B}\)", r"\(\mathrm{B > Al > Ga}\)", r"\(\mathrm{Tl > Ga > Al}\)"),
  ["D"],
  p(r"(i) due to lanthanide contraction Tl has more I.E. as compared to Ga and Al",
    r"(ii) due to scandide contraction Ga has more I.E. as compared to Al"))

q(42, "Coordination Compounds",
  p(r"If an iron (III) complex with the formula \(\mathrm{[Fe(NH_3)_x(CN)_y]^-}\) has no electron in its \(e_g\) orbital, then the value of x + y is"),
  opts("5", "6", "3", "4"),
  ["B"],
  p(r"Complex is \(\mathrm{[Fe^{III}(NH_3)_2(CN)_4]^{\ominus}}\)",
    r"x = 2",
    r"y = 4",
    r"so x + y = 6"))

at(16)

q(43, "Electrochemistry",
  p("Fuel cell, using hydrogen and oxygen as fuels,",
    "A. has been used in spaceship",
    "B. has an efficiency of 40% to produce electricity",
    "C. uses aluminium as catalysts",
    "D. is eco-friendly",
    "E. is actually a type of Galvanic cell only"),
  opts("A,B,C only", "A,B,D only", "A,B,D,E only", "A,D,E only"),
  ["D"],
  p("Fuel cell is used in spaceship and it is type of galvanic cell."))

q(44, "Some Basic Concepts of Chemistry",
  p("Choose the <strong>Incorrect</strong> Statement about Dalton's Atomic Theory"),
  opts("Compounds are formed when atoms of different elements combine in any ratio",
       "All the atoms of a given element have identical properties including identical mass",
       "Matter consists of indivisible atoms",
       "Chemical reactions involve reorganization of atoms"),
  ["A"],
  p("In compound atoms of different elements combine in fixed ratio by mass."))

q(45, "Biomolecules",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>",
    '<table><tr><th colspan="2">LIST I</th><th colspan="2">LIST II</th></tr>'
    r'<tr><td>A.</td><td>\(\alpha\)-Glucose and \(\alpha\)-Galactose</td><td>I.</td><td>Functional isomers</td></tr>'
    r'<tr><td>B.</td><td>\(\alpha\)-Glucose and \(\beta\)-Glucose</td><td>II.</td><td>Homologous</td></tr>'
    r'<tr><td>C.</td><td>\(\alpha\)-Glucose and \(\alpha\)-Fructose</td><td>III.</td><td>Anomers</td></tr>'
    r'<tr><td>D.</td><td>\(\alpha\)-Glucose and \(\alpha\)-Ribose</td><td>IV.</td><td>Epimers</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"),
  ["C"],
  p("Based on biomolecules theory and structure of these named compounds &ndash;",
    r"(A) \(\alpha\)-Glucose and \(\alpha\)-Galactose (IV) Epimers.",
    r"(B) \(\alpha\)-Glucose and \(\beta\)-Glucose (III) Anomers",
    r"(C) \(\alpha\)-Glucose and \(\alpha\)-Fructose (I) Functional isomers",
    r"(D) \(\alpha\)-Glucose and \(\alpha\)-Ribose (II) Homologous"))

q(46, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    r"<strong>Statement I</strong> : The correct order of first ionization enthalpy values of Li, Na, F and Cl is Na &lt; Li &lt; Cl &lt; F.",
    r"<strong>Statement II</strong> : The correct order of negative electron gain enthalpy values of Li, Na, F and Cl is Na &lt; Li &lt; F &lt; Cl",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false"),
  ["A"],
  p(r"(i) I.E. in kJ/mol: Na 496 &lt; Li 520 &lt; Cl 1256 &lt; F 1681",
    r"(ii) \(\Delta_{eg}H\) in kJ/mol: Na \(-53\), Li \(-60\), F \(-328\), Cl \(-349\), so the order of negative electron gain enthalpy is Na &lt; Li &lt; F &lt; Cl"))

at(17)

q(47, "Electrochemistry",
  p(r"For a strong electrolyte, a plot of molar conductivity against (concentration)<sup>1/2</sup> is a straight line, with a negative slope. The correct unit for the slope is"),
  opts(r"\(\mathrm{S\ cm^2\ mol^{-3/2}\ L^{1/2}}\)", r"\(\mathrm{S\ cm^2\ mol^{-1}\ L^{1/2}}\)",
       r"\(\mathrm{S\ cm^2\ mol^{-3/2}\ L}\)", r"\(\mathrm{S\ cm^2\ mol^{-3/2}\ L^{-1/2}}\)"),
  ["A"],
  p(r"\(\Lambda_m = \Lambda_m^o - A\sqrt{C}\)",
    r"Units of \(A\sqrt{C}\) = \(\mathrm{S\ cm^2\ mole^{-1}}\)",
    r"Units of A = \(\mathrm{S\ cm^2\ mole^{-3/2}\ L^{1/2}}\)"))

q(48, "The d- and f-Block Elements",
  p(r"A first row transition metal in its +2 oxidation state has a spin-only magnetic moment value of 3.86 BM. The atomic number of the metal is"),
  opts("25", "26", "22", "23"),
  ["D"],
  p(r"\(\mathrm{_{22}Ti^{+2} \Rightarrow [Ar]3d^2}\)",
    r"\(\mathrm{_{23}V^{+2} \Rightarrow [Ar]3d^3}\)",
    r"\(\mathrm{_{25}Mn^{+2} \Rightarrow [Ar]3d^5}\)",
    r"\(\mathrm{_{26}Fe^{+2} \Rightarrow [Ar]3d^6}\)"))

q(49, "Coordination Compounds",
  p(r"The number of unpaired d-electrons in \(\mathrm{[Co(H_2O)_6]^{3+}}\) is ______"),
  opts("4", "2", "0", "1"),
  ["C"],
  p(r"\(\Rightarrow \mathrm{[Co(H_2O)_6]^{+3}}\)",
    img(49, 17, (185, 760, 590, 975), "Crystal-field splitting diagram of Co3+ (d6): the three t2g orbitals are each filled with a pair of electrons and the two eg orbitals are empty"),
    "No unpaired electrons"))

q(50, "Chemical Bonding and Molecular Structure",
  p(r"The number of species from the following that have pyramidal geometry around the central atom is ________",
    r"\(\mathrm{S_2O_3^{2-},\ SO_4^{2-},\ SO_3^{2-},\ S_2O_7^{2-}}\)"),
  opts("4", "3", "1", "2"),
  ["C"],
  p(img(50, 17, (185, 1140, 715, 1318), "Structures: SO3 2- has a lone pair on S and is pyramidal; S2O3 2-, SO4 2- and S2O7 2- are tetrahedral with respect to the central atom")))

at(18)

q(51, "Structure of Atom",
  p(r"The maximum number of orbitals which can be identified with n = 4 and \(m_\ell = 0\) is______"),
  [], {"value": 4, "tolerance": 0},
  p(img(51, 18, (185, 190, 700, 290), "For n = 4: 4s has 1 orbital, 4p has 3, 4d has 5 and 4f has 7 orbitals, each subshell having one orbital with m = 0, so the count is 1 + 1 + 1 + 1"),
    "So answer is 4."))

q(52, "Chemical Bonding and Molecular Structure",
  p("Number of compounds/species from the following with non-zero dipole moment is_____",
    r"\(\mathrm{BeCl_2,\ BCl_3,\ NF_3,\ XeF_4,\ CCl_4,\ H_2O,\ H_2S,\ HBr,\ CO_2,\ H_2,\ HCl}\)"),
  [], {"value": 5, "tolerance": 0},
  p(r"Polar molecule : \(\mathrm{NF_3,\ H_2O,\ H_2S,\ HBr,\ HCl}\) (\(\mu \neq 0\))",
    r"Non Polar molecule : \(\mathrm{BeCl_2,\ BCl_3,\ XeF_4,\ CCl_4,\ CO_2,\ H_2}\) (\(\mu = 0\))",
    "So answer is 5."))

q(53, "Thermodynamics",
  p("Three moles of an ideal gas are compressed isothermally from 60 L to 20 L using constant pressure of 5 atm. Heat exchange Q for the compression is &minus; ____ Lit. atm."),
  [], {"value": 200, "tolerance": 0},
  p(r"As isothermal \(\Delta U = 0\)",
    "and process is irreversible",
    r"\(Q = -W = -[-P_{ext}(V_2 - V_1)]\)",
    r"\(Q = 5(20 - 60) = -200\) atm-L"))

q(54, "Amines",
  p(r"From 6.55 g of aniline, the maximum amount of acetanilide that can be prepared will be ___ \(\times\ 10^{-1}\) g."),
  [], {"value": 95, "tolerance": 0},
  p(img(54, 18, (185, 895, 725, 1090), "Aniline reacts with acetyl chloride CH3COCl to give acetanilide (C6H5-NH-CO-CH3)"),
    "93 g aniline form 135 gm acetanilide",
    r"so 6.55 g aniline form \(\frac{135}{93} \times 6.55 = 9.5\ \mathrm{g} = 95 \times 10^{-1}\ \mathrm{g}\)"))

q(55, "Chemical Kinetics",
  p(r"Consider the following reaction, the rate expression of which is given below \(\mathrm{A + B \rightarrow C}\)",
    r"rate = \(k[\mathrm{A}]^{1/2}[\mathrm{B}]^{1/2}\)",
    r"The reaction is initiated by taking 1 M concentration A and B each. If the rate constant (k) is \(4.6 \times 10^{-2}\ \mathrm{s^{-1}}\), then the time taken for A to become 0.1 M is_____ sec. (nearest integer)"),
  [], {"value": 50, "tolerance": 0},
  p(r"\(K = \frac{2.303}{t}\log\frac{1}{0.1}\)",
    r"\(4.6 \times 10^{-2} = \frac{2.303}{t}\)",
    r"\(t = 50\) sec."))

at(19)

q(56, "Amines",
  p(r"Phthalimide is made to undergo following sequence of reactions.",
    r"Phthalimide \(\xrightarrow[\text{(ii) Benzylchloride}]{\text{(i) KOH}}\) 'P'",
    r"Total number of \(\pi\) bonds present in product 'P' is/are"),
  [], {"value": 8, "tolerance": 0},
  p(img(56, 19, (195, 375, 740, 845), "Phthalimide with KOH gives potassium phthalimide; SN2 attack on benzyl chloride (loss of KCl) gives N-benzylphthalimide (P): phthalimide ring with N-CH2-C6H5"),
    r"Total number of \(\pi\)-bonds present in product P is 8"))

q(57, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The total number of 'sigma' and 'Pi' bonds in 2-oxohex-4-ynoic acid is____."),
  [], {"value": 18, "tolerance": 0},
  p(img(57, 19, (190, 985, 525, 1110), "Structure of 2-oxohex-4-ynoic acid, HO-C(=O)-C(=O)-CH2-C≡C-CH3, with carbons numbered 1 to 6 and the pi bonds marked"),
    "2-Oxohex-4-ynoic acid",
    r"Number of \(\sigma\)-bonds = 14",
    r"Number of \(\pi\)-bonds = 4",
    "= 18"))

q(58, "The d- and f-Block Elements",
  p(r"A first row transition metal with highest enthalpy of atomisation, upon reaction with oxygen at high temperature forms oxides of formula \(\mathrm{M_2O_n}\) (where n = 3,4,5). The 'spin-only' magnetic moment value of the amphoteric oxide from the above oxides is___ BM (near integer) (Given atomic number : Sc : 21, Ti : 22, V : 23, Cr : 24, Mn : 25, Fe : 26, Co : 27, Ni : 28, Cu : 29, Zn : 30)"),
  [], {"value": 0, "tolerance": 0},
  p(r"'V' has highest enthalpy of atomisation (515 kJ/mol) among first row transition elements.",
    r"\(\mathrm{V_2O_5}\)",
    "Here 'V' is in +5 oxidation state",
    r"\(\mathrm{V^{+5} \Rightarrow 1s^2\,2s^2\,2p^6\,3s^2\,3p^6}\) (no unpaired electrons)"))

at(20)

q(59, "Solutions",
  p(r"2.7 Kg of each of water and acetic acid are mixed, The freezing point of the solution will be \(-x\ ^\circ\mathrm{C}\). Consider the acetic acid does not dimerise in water, nor dissociates in water x = ______ (nearest integer)",
    r"[Given : Molar mass of water = 18 g mol<sup>&minus;1</sup>, acetic acid = 60 g mol<sup>&minus;1</sup>",
    r"\(K_f\) \(\mathrm{H_2O}\): 1.86 K kg mol<sup>&minus;1</sup>",
    r"\(K_f\) acetic acid : 3.90 K kg mol<sup>&minus;1</sup>",
    "freezing point : H<sub>2</sub>O = 273 K, acetic acid = 290 K]"),
  [], {"value": 31, "tolerance": 0},
  p(r"As moles of water &gt; moles of \(\mathrm{CH_3COOH}\)",
    "water is solvent.",
    r"\(T^\circ_F - (T_F)_S = K_F \times M\)",
    r"\(0 - (T_F)_S = 1.86 \times \frac{2700/60}{2700/1000}\)",
    r"\((T_F)_s = -31^\circ\mathrm{C}\)."))

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Vanillin compound obtained from vanilla beans, has total sum of oxygen atoms and \(\pi\) electrons is____"),
  [], {"value": 11, "tolerance": 0},
  p(r"Vanillin compound is an organic compound molecular formula \(\mathrm{C_8H_8O_3}\). It is a phenolic aldehyde.",
    "Its functional compounds include aldehyde, hydroxyl and ether. It is the primary component of the extract of the vanilla beans.",
    img(60, 20, (255, 800, 440, 975), "Vanillin: a benzene ring with a CHO group, an OCH3 group on the adjacent carbon and an OH group para to the CHO"),
    r"Total sum of oxygen atoms and \(\pi\)-electrons is 3 + 8 = 11",
    "Total number of oxygen atoms = 3",
    r"Total number of \(\pi\)-bonds = 4",
    r"\(\therefore\) Total number of \(\pi\)-electrons = 8"))

paper.save()
