"""17 Mar 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Surface Chemistry",
  p(r"For the coagulation of a negative sol, the species below, that has the highest flocculating power is:"),
  opts(r"\(\mathrm{PO_4^{3-}}\)", r"\(\mathrm{Na^+}\)", r"\(\mathrm{Ba^{2+}}\)", r"\(\mathrm{SO_4^{2-}}\)"),
  ["C"],
  p("For anion coagulation cation is used. Higher the charge on cation greater is its flocculation power."))

q(2, "Hydrogen",
  p("The functional groups that are responsible for the ion-exchange property of cation and anion exchange resins, respectively, are:"),
  opts(r"\(\mathrm{-NH_2}\) and \(\mathrm{-SO_3H}\)", r"\(\mathrm{-SO_3H}\) and \(\mathrm{-NH_2}\)",
       r"\(\mathrm{-SO_3H}\) and \(\mathrm{-COOH}\)", r"\(\mathrm{-NH_2}\) and \(\mathrm{-COOH}\)"),
  ["B"],
  p(r"Cation exchange resin contain \(\mathrm{RSO_3H}\).", r"Anion exchange resin contain \(\mathrm{RNH_2}\)."))

q(3, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Nitrogen can be estimated by Kjeldahl's method for which of the following compound?"),
  opts(img(3, 2, (198, 735, 275, 830), "pyridine: a six-membered aromatic ring containing one nitrogen atom", level=215),
       img(3, 2, (415, 725, 495, 840), "nitrobenzene: a benzene ring with an NO2 group", level=215),
       img(3, 2, (630, 735, 760, 850), "benzylamine: a benzene ring with a CH2-NH2 group", level=215),
       img(3, 2, (846, 735, 965, 850), "benzenediazonium chloride: a benzene ring with an N triple bond N+ Cl- group", level=215)),
  ["C"],
  p("Kjeldahl method is not applicable to compound containing nitrogen in nitro &amp; azo group and nitrogen present in ring (eg. Pyridine)."))

q(4, "Coordination Compounds",
  p("Match List-I with List-II:",
    r"List-I: (a) \(\mathrm{[Co(NH_3)_6][Cr(CN)_6]}\), (b) \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\), (c) \(\mathrm{[Cr(H_2O)_6]Cl_3}\), (d) cis-\(\mathrm{[CrCl_2(ox)_2]^{3-}}\)",
    "List-II: (i) Linkage isomerism, (ii) Solvate isomerism, (iii) Co-ordination isomerism, (iv) Optical isomerism",
    "Choose the correct answer from the options given below :"),
  opts("(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)", "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)",
       "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)"),
  ["D"],
  p("Theory based"))

at(3)

q(5, "The s-Block Elements",
  p(r"One of the by-products formed during the recovery of \(\mathrm{NH_3}\) form Solvay process is:"),
  opts(r"\(\mathrm{Ca(OH)_2}\)", r"\(\mathrm{NaHCO_3}\)", r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{NH_4Cl}\)"),
  ["C"],
  p(r"In Solvay process \(\mathrm{CaCl_2}\) is obtained along with \(\mathrm{NH_3}\) as by product."))

q(6, "Amines",
  p(img(6, 3, (170, 285, 700, 395), "compound A, C7H2N2OCl, plus C2H5OH gives anisole (a benzene ring with OCH3) plus N2 plus X plus Y", level=215),
    "In the above reaction, the structural formula of (A), \"X\" and \"Y\" respectively are:"),
  opts(img(6, 3, (200, 435, 520, 585), "option 1: 4-methoxybenzenediazonium chloride (N2+ Cl- at the top of the ring, OCH3 at the bottom), CH3-CHO (acetaldehyde), HCl", level=215),
       img(6, 3, (633, 435, 985, 590), "option 2: 4-chlorobenzenediazonium methoxide (N2+ and OCH3- at the top of the ring, Cl at the bottom), ethylene oxide (a three-membered ring with one O), HCl", level=215),
       img(6, 3, (200, 610, 545, 765), "option 3: 4-methoxybenzenediazonium chloride (N2+ Cl- at the top of the ring, OCH3 at the bottom), ethylene oxide (a three-membered ring with one O), H2O", level=215),
       img(6, 3, (633, 600, 955, 765), "option 4: 4-chlorobenzenediazonium methoxide (N2+ and OCH3- at the top of the ring, Cl at the bottom), CH3-CHO (acetaldehyde), H2O", level=215)),
  ["A"],
  p(img(6, 3, (170, 815, 700, 1025), "4-methoxybenzenediazonium chloride (P, C7H7N2ClO) with C2H5OH gives anisole (A) plus CH3-CHO (B) plus HCl plus N2", level=215)))

q(7, "Classification of Elements and Periodicity in Properties",
  p("The set of elements that differ in mutual relationship from those of the other sets is:"),
  opts("Li – Mg", "B – Si", "Li – Na", "Be – Al"),
  ["C"],
  p("Arrangement of the elements: Li, Be, B, C in the second period and Na, Mg, Al, Si below them in the third period, with arrows joining Li to Mg, Be to Al and B to Si.",
    "Li &amp; Na are alkali metal but Li, Mg &amp; Be, Al &amp; B, Si have diagonal relationship."))

at(4)

q(8, "The d- and f-Block Elements",
  p("The common positive oxidation states for an elements with atomic number 24, are:"),
  opts(r"+1 and +3", r"+1 to +6", r"+1 and +3 to +6", r"+2 to +6"),
  ["D"],
  p(r"\(\mathrm{_{24}Cr = [Ar]3d^54s^1}\)"))

q(9, "Chemical Bonding and Molecular Structure",
  p("Amongst the following, the linear species is:"),
  opts(r"\(\mathrm{O_3}\)", r"\(\mathrm{Cl_2O}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{N_3^-}\)"),
  ["D"],
  p(r"\(\mathrm{N_3^{\ominus}}\) (azide ion is linear in shape)",
    r"\(\mathrm{\overset{\ominus}{N} = \overset{\oplus}{N} = \overset{\ominus}{N}}\), the central N is sp hybridised."))

q(10, "Biomolecules",
  p("Fructose is an example of:"),
  opts("Aldohexose", "Heptose", "Pyranose", "Ketohexose"),
  ["D"],
  p("Fructose contains ketone group so it is ketose."))

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Choose the correct statement regarding the formation of carbocations A and B given.",
    img(11, 4, (170, 700, 800, 870), "CH3-CH2-CH2-CH2-Br (printed as CH3-CH2-CH≡HBr) gives two carbocations plus Br: A is CH3-CH2-CH2-CH2+ (primary) and B is CH3-CH2-CH+-CH3 (secondary)", level=215)),
  opts("Carbocation B is more stable and formed relatively at slow rate", "Carbocation A is more stable and formed relatively at slow rate",
       "Carbocation A is more stable and formed relatively at faster rate", "Carbocation B is more stable and formed relatively at faster rate"),
  ["D"],
  p(r"\(\mathrm{CH_3-CH_2-CH_2-\overset{+}{C}H_2}\), \"A\": 1\(^\circ\) carbocation (2-\(\alpha\)H), less stable.",
    r"\(\mathrm{CH_3-CH_2-\overset{+}{C}H-CH_3}\), \"B\": 2\(^\circ\) carbocation (5-\(\alpha\)H), more stable.",
    "So, carbocation (B) is more stable and formed relatively at faster rate."),
  note="The source prints the starting compound as CH3-CH2-CH≡HBr, which is a typo for CH3-CH2-CH2-CH2-Br; the figure keeps the printed text.")

at(5)

q(12, "Amines",
  p("Primary, secondary and tertiary amines can be separated using:"),
  opts("para-Toluene sulphonyl chloride", "Acetyl amide", "Benzene sulphonic acid", "Chloroform and KOH"),
  ["A"],
  p(r"Hinsberg reagent (\(\mathrm{PhSO_2Cl}\)) is used to distinguish 1\(^\circ\), 2\(^\circ\) and 3\(^\circ\) amines."))

q(13, "The p-Block Elements",
  p("The set that represents the pair of neutral oxides of nitrogen is:"),
  opts(r"NO and \(\mathrm{N_2O}\)", r"NO and \(\mathrm{NO_2}\)", r"\(\mathrm{N_2O}\) and \(\mathrm{NO_2}\)", r"\(\mathrm{N_2O}\) and \(\mathrm{N_2O_3}\)"),
  ["A"],
  p(r"Neutral oxide \(\Rightarrow\) NO &amp; \(\mathrm{N_2O}\)", r"Acidic oxide \(\Rightarrow\) \(\mathrm{N_2O_3}\), \(\mathrm{NO_2}\), \(\mathrm{N_2O_4}\)"))

q(14, "Thermodynamics",
  p("During which of the following processes, does entropy decrease?",
    r"(A) Freezing of water to ice at \(0^\circ\mathrm{C}\)", r"(B) Freezing of water to ice at \(-10^\circ\mathrm{C}\)",
    r"(C) \(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)", r"(D) Adsorption of CO(g) on lead surface.",
    "(E) Dissolution of NaCl in water", "Choose the correct answer from the options given below:"),
  opts("(A), (B), (C) and (D) only", "(B) and (C) only", "(A), (C) and (E) only", "(A) and (E) only"),
  ["A"],
  p("In process I, II, III &amp; IV entropy is decreases while is in process V entropy is increases."))

q(15, "General Principles and Processes of Isolation of Elements",
  p("Match List-I with List-II:",
    r"List-I: (a) Haematite, (b) Bauxite, (c) Magnetite, (d) Malachite",
    r"List-II: (i) \(\mathrm{Al_2O_3 \cdot xH_2O}\), (ii) \(\mathrm{Fe_2O_3}\), (iii) \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\), (iv) \(\mathrm{Fe_3O_4}\)",
    "Choose the correct answer from the options given below:"),
  opts("(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(ii), (b)-(iii), (c)-(i), (d)-(iv)",
       "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)", "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)"),
  ["A"],
  p(r"(a) Haematite: \(\mathrm{Fe_2O_3}\); (b) Magnetite: \(\mathrm{Fe_3O_4}\); (c) Bauxite: \(\mathrm{Al_2O_3 \cdot xH_2O}\); (d) Malachite: \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)"))

at(6)

q(16, "Haloalkanes and Haloarenes",
  p("The correct pair(s) of the ambident nucleophiles is (are):",
    r"(A) AgCN/KCN", r"(B) RCOOAg/RCOOK", r"(C) \(\mathrm{AgNO_2/KNO_2}\)", r"(D) AgI/KI"),
  opts("(A) and (C) only", "(A) only", "(B) only", "(B) and (C) only"),
  ["A"],
  p(r"Ambident ligands are those which have two donor sites but at once it has ability to donate either site. Hence in AgCN/KCN, \(\mathrm{AgNO_2/KNO_2}\), \(\mathrm{CN^{\ominus}}\), \(\mathrm{NO_2^{\ominus}}\) have two donor sites act as ambident Nu\(^{\ominus}\)."))

q(17, "Biomolecules",
  p(r"\(\mathrm{C_{12}H_{22}O_{11} + H_2O \xrightarrow{Enzyme\ A} C_6H_{12}O_6 + C_6H_{12}O_6}\) (Sucrose gives Glucose and Fructose)",
    r"\(\mathrm{C_6H_{12}O_6 \xrightarrow{Enzyme\ B} 2C_2H_5OH + 2CO_2}\) (Glucose)",
    "In the above reactions, the enzyme A and enzyme B respectively are:"),
  opts("Amylase and Invertase", "Zymase and Invertase", "Invertase and Amylase", "Invertase and Zymase"),
  ["D"],
  p(r"(a) Sugar \(\xrightarrow{\text{Invertase}}\) Glucose + Fructose", r"(b) \(\mathrm{C_6H_{12}O_6 \xrightarrow{Zymase} 2C_2H_5OH + 2CO_2}\)"))

q(18, "Hydrocarbons",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> 2-methylbutane on oxidation with \(\mathrm{KMnO_4}\) gives 2-methylbutan-2-ol.",
    r"<strong>Statement II:</strong> n-alkanes can be easily oxidised to corresponding alcohols with \(\mathrm{KMnO_4}\)"),
  opts("Statement I is incorrect but statement II is correct", "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect", "Statement I is correct but Statement II is incorrect"),
  ["D"],
  p(r"Only tertiary hydrogen containing alkanes are oxidised by \(\mathrm{KMnO_4}\) to 3\(^\circ\) alcohols."))

q(19, "Chemistry in Everyday Life",
  p("Match List-I with List-II",
    "List-I (Chemical Compound): (a) Sucralose, (b) Glyceryl ester of stearic acid, (c) Sodium benzoate, (d) Bithionol",
    "List-II (Used as): (i) Synthetic detergent, (ii) Artificial sweetener, (iii) Antiseptic, (iv) Food preservative",
    "Choose the correct match:"),
  opts("(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(i), (b)-(i), (c)-(iv), (d)-(iii)",
       "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"),
  ["A"],
  p("(a) Sucralose - Artificial sweetener; (b) Glyceryl ester of stearic acid - Synthetic detergent; (c) Sodium benzoate - Food preservative; (d) Bithionol - Antiseptic"))

at(7)

q(20, "Environmental Chemistry",
  p("Which of the following statement(s) is (are) incorrect reason for eutrophication?",
    "(A) excess usage of fertilisers", "(B) excess usage of detergents", "(C) dense plant population in water bodies",
    "(D) lack of nutrients in water bodies that prevent plant growth",
    "Choose the most appropriate answer from the options given below:"),
  opts("(C) only", "(D) only", "(A) only", "(B) and (D) only"),
  ["B"],
  p("Theory based"))

q(21, "Coordination Compounds",
  p(r"On complete reaction of \(\mathrm{FeCl_3}\) with oxalic acid in aqueous solution containing KOH, resulted in the formation of product A. The secondary valency of Fe in the product A is ________. (Round off to the Nearest Integer)."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{FeCl_3}\) + oxalate \(\xrightarrow{KOH}\) \(\mathrm{[Fe(C_2O_4)_3]^{3-}}\)", "Secondary valency = 6"))

q(22, "Amines",
  p(img(22, 7, (170, 1010, 720, 1155), "benzoyl chloride (0.140 g) plus diphenylamine, C6H5NHC6H5 (0.388 g), gives the amide C6H5-CO-N-(C6H5)2 (0.210 g)", level=215),
    "Consider the above reaction. The percentage yield of amide product is ________ (Round off to the Nearest Integer). (Given: Atomic mass : C : 12.0 u, H : 1.0 u, N : 14.0 u, O : 16.0 u, Cl : 25.5 u)"),
  [],
  {"value": 77, "tolerance": 0},
  p(r"Moles of benzoyl chloride = \(\dfrac{0.140}{140.5} = 0.001\); moles of diphenylamine = \(\dfrac{0.388}{169} = 0.002\); amide obtained = 0.210 g.",
    r"Yield = \(\dfrac{1}{0.001} \times \dfrac{0.210}{273} = 0.769\)",
    r"% yield = 76.9 % \(\approx\) 77%"))

at(8)

q(23, "Chemical Bonding and Molecular Structure",
  p(r"The total number of C\(-\)C sigma bond/s in mesityl oxide (\(\mathrm{C_6H_{10}O}\)) is (Round off to the Nearest Integer)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Mesityl oxide is \(\mathrm{(CH_3)_2C=CH-CO-CH_3}\).",
    r"Number of C\(-\)C \(\sigma\) bond in mesityl oxide is 5."))

q(24, "Equilibrium",
  p(r"Consider the reaction \(\mathrm{N_2O_4(g) \rightleftharpoons 2NO_2(g)}\). The temperature at which \(K_C = 20.4\) and \(K_P = 600.1\), is ______ K (Round off to the Nearest Integer)",
    r"[Assume all gases are ideal and \(R = 0.0831\) L bar \(\mathrm{K^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 354, "tolerance": 0},
  p(r"\(K_p = K_C\,(RT)^{\Delta n}\)",
    r"\(600.1 = 20.4\,[0.0831 \times T]^1\)",
    r"\(\dfrac{29.41}{0.0831} = T\)",
    r"\(T = 353.99\ \mathrm{K} \approx 354\ \mathrm{K}\)"))

q(25, "The Solid State",
  p(r"KBr is doped with \(10^{-5}\) mole percent of \(\mathrm{SrBr_2}\). The number of cationic vacancies in 1 g of KBr crystal is ______ \(10^{14}\). (Round off to the Nearest Integer).",
    r"[Atomic Mass : K : 39.1 u, Br : 79.9 u \(N_A = 6.023 \times 10^{23}\)]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"For every \(\mathrm{Sr^{2+}}\) ion, 1 cationic vacancy is created. Hence number of \(\mathrm{Sr^{2+}}\) ion = number of cationic vacancies. Since mole percentage of \(\mathrm{SrBr_2}\) doped is \(10^{-5}\) to that of total moles of KBr. Hence number of cationic vacancies = \(\dfrac{10^{-5}}{100} \times \dfrac{1}{119} \times N_A\)",
    r"\(\dfrac{1}{119} \times 10^{-7} \times 6.023 \times 10^{23} = 5.06 \times 10^{14}\)"))

at(9)

q(26, "The d- and f-Block Elements",
  p(r"In the ground state of atomic Fe(Z = 26), the spin-only magnetic moment is ________ \(\times 10^{-1}\) BM. (Round off to the Nearest Integer).",
    r"[Given : \(\sqrt{3} = 1.73\), \(\sqrt{2} = 1.41\)]"),
  [],
  {"value": 49, "tolerance": 0},
  p(r"\(\mathrm{_{26}Fe = [Ar]3d^64s^2}\)", "No. of unpaired electrons = 4",
    r"\(\mu = \sqrt{n(n+2)}\) BM \(= \sqrt{4(4+2)} = \sqrt{24}\)",
    r"\(= 2\sqrt{3 \times 2} = 2[1.73 \times 1.41]\)", r"\(= 4.8786\) BM", r"\(= 48.78 \times 10^{-1}\) BM"))

q(27, "Some Basic Concepts of Chemistry",
  p(r"The number of chlorine atoms in 20 mL of chlorine gas at STP is _____ \(10^{21}\). (Round off to the Nearest Integer). [Assume chlorine is an ideal gas at STP \(R = 0.083\) L bar \(\mathrm{mol^{-1}\,K^{-1}}\), \(N_A = 6.023 \times 10^{23}\)]"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"No. of moles of \(\mathrm{Cl_2(g)} = \dfrac{20}{22400}\)",
    r"No. of \(\mathrm{Cl_2(g)}\) molecules \(= \dfrac{20}{22400}\,N_A\)",
    r"No. of Cl atoms are \(= 2\left(\dfrac{20}{22400}\right) \times 6.023 \times 10^{23}\)",
    r"\(= 1.0755 \times 10^{21}\)", "Ans. 1"))

q(28, "Chemical Kinetics",
  p(r"The reaction \(\mathrm{2A + B_2 \rightarrow 2AB}\) is an elementary reaction. For a certain quantity of reactants, if the volume of the reaction vessel is reduced by a factor of 3, the rate of the reaction by a factor of ______ (Round off to the Nearest Integer)."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"Let initial concentration of A &amp; B is \(a\) &amp; \(b\)",
    r"Rate \(= K[A]^2[B_2]^1\)",
    r"\(r_1 = K\left(\dfrac{a}{V}\right)^2\left(\dfrac{b}{V}\right)^1\)",
    r"\(r_2 = K\left(\dfrac{3a}{V}\right)^2\left(\dfrac{3b}{V}\right)^1\)",
    r"\(\dfrac{r_2}{r_1} = 27\)"))

at(10)

q(29, "Solutions",
  p(r"A 1 molal \(\mathrm{K_4Fe(CN)_6}\) solution has a degree of dissociation of 0.4. Its boiling point is equal to that of another solution which contains 18.1 weight percent of a non-electrolytic solute A. The molar mass of A is ______ u. (Round off to the Nearest Integer). [Density of water = 1.0 g \(\mathrm{cm^{-3}}\)]"),
  [],
  {"value": 85, "tolerance": 0},
  p(r"\(i = 1 + [5-1]\,0.4 = 2.6\)",
    r"Molality of unknown compound solution \(= \dfrac{18.1 \times 1000}{M_{solute} \times 81.9}\)",
    r"\((\Delta T_b)_{K_4[Fe(CN)_6]} = (\Delta T_b)_{compound}\)",
    r"\(iK_b \times m_1 = K_b \times m_2\)",
    r"\(\Rightarrow 2.6 \times 1 = \dfrac{18.1 \times 1000}{M_{solute} \times 81.9}\)",
    r"\(M_{solute} = 85\)"))

q(30, "Electrochemistry",
  p(r"A KCl solution of conductivity 0.14 S \(\mathrm{m^{-1}}\) shows a resistance of 4.19 \(\Omega\) in a conductivity cell. If the same cell is filled with an HCl solution, the resistance drops to 1.03 \(\Omega\). The conductivity of the HCl solution is ______ \(\times 10^{-2}\) S \(\mathrm{m^{-1}}\). (Round off to the Nearest Integer)."),
  [],
  {"value": 57, "tolerance": 0},
  p("For KCl solution",
    r"\(K_{KCl} = \left(\dfrac{\ell}{a}\right)\dfrac{1}{R_{KCl}} = 0.14\)",
    r"\(\left(\dfrac{\ell}{a}\right) = 0.14 \times 4.19\)",
    "For HCl solution",
    r"\(K_{HCl} = \left(\dfrac{\ell}{a}\right)\dfrac{1}{R_{HCl}} = [0.14 \times 4.19]\dfrac{1}{1.03}\)",
    r"\(= 0.5866 \times \dfrac{1}{1.03} = 0.569\)",
    r"\(= 56.9 \times 10^{-2}\ \mathrm{S\,m^{-1}} \approx 57 \times 10^{-2}\ \mathrm{S\,m^{-1}}\)"))

paper.save()
