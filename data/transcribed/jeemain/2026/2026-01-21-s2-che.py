"""21 Jan 2026 Shift 2, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 26-36)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(51, "Structure of Atom",
  p("Consider the following spectral lines for atomic hydrogen:",
    "A. First line of Paschen series", "B. Second line of Balmer series",
    "C. Third line of Paschen series", "D. Fourth line of Brackett series",
    "The correct arrangement of the above lines in ascending order of energy is:"),
  opts("D &lt; C &lt; A &lt; B", "A &lt; B &lt; C &lt; D", "C &lt; D &lt; B &lt; A", "D &lt; A &lt; C &lt; B"),
  ["D"],
  p(r"\(\Delta E = 13.6Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    "<table><tr><th>Series</th><th>n<sub>1</sub></th><th>n<sub>2</sub></th></tr>"
    "<tr><td>(A) Paschen (1<sup>st</sup> line)</td><td>3</td><td>4</td></tr>"
    "<tr><td>(B) Balmer (2<sup>nd</sup> line)</td><td>2</td><td>4</td></tr>"
    "<tr><td>(C) Paschen (3<sup>rd</sup> line)</td><td>3</td><td>6</td></tr>"
    "<tr><td>(D) Brackett (4<sup>th</sup> line)</td><td>4</td><td>8</td></tr></table>",
    "So correct ascending order of energy of above lines is : D &lt; A &lt; C &lt; B"),
  note="Corrected source spelling: 'Bracket series' is the Brackett series.")

q(52, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I<br>Pair of Compounds</th><th></th><th>List-II<br>Type of Isomers</th></tr>"
    "<tr><td>A.</td><td>2-Methylpropene and but-1-ene</td><td>I.</td><td>Stereoisomers</td></tr>"
    "<tr><td>B.</td><td>Cis-but-2-ene and trans-but-2-ene</td><td>II.</td><td>Position isomers</td></tr>"
    "<tr><td>C.</td><td>2-Butanol and diethyl ether</td><td>III.</td><td>Chain isomers</td></tr>"
    "<tr><td>D.</td><td>But-1-ene and but-2-ene</td><td>IV.</td><td>Functional group isomers</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-I, B-IV, C-III, D-II", "A-II, B-I, C-IV, D-III"),
  ["A"],
  p("(A) 2-Methylpropene &amp; but-1-ene: (III) Chain isomers",
    "(B) cis-but-2-ene &amp; trans-but-2-ene: (I) Stereoisomers",
    r"(C) butan-2-ol &amp; \(\mathrm{CH_3-CH_2-O-CH_2-CH_3}\): (IV) Functional isomers",
    "(D) but-1-ene &amp; but-2-ene: (II) Positional isomers"),
  status="NEEDS_REVIEW",
  note="Career Point prints Ans. [2] (A-III, B-I, C-II, D-IV), but its own solution matches C-IV and D (positional), which is option (1); option (1) is recorded. The solution's structure drawings are written as text, and its label '(IV) Positional isomers' for D is corrected to (II). Check the NTA key.")

at(27)

q(53, "Amines",
  p(img(53, 27, (185, 653, 602, 834), "nitrobenzene treated with (1) Br2/FeBr3, heat (2) Sn/HCl, heat (3) pH neutralisation (4) Br2/H2O (5) NaNO2/HBr, 0-5 C (6) CuBr/NaBr to give major product P"),
    "Consider the above sequence of reactions. The number of bromine atom(s) in the final product (P) will be:"),
  opts("1", "6", "5", "3"),
  ["C"],
  p(img(53, 27, (185, 948, 582, 1332), "m-bromonitrobenzene, m-bromoaniline, 2,3,4,6-tetrabromoaniline, its diazonium salt, and pentabromobenzene"),
    "Number of Br atom in major product (P) = 5"))

at(28)

q(54, "Some Basic Concepts of Chemistry",
  p(r"Aqueous HCl reacts with \(\mathrm{MnO_2(s)}\) to form \(\mathrm{MnCl_2(aq)}\), \(\mathrm{Cl_2(g)}\) and \(\mathrm{H_2O}(l)\). What is the weight (in g) of \(\mathrm{Cl_2}\) liberated when 8.7 g of \(\mathrm{MnO_2(s)}\) is reacted with excess aqueous HCl solution ? (Given Molar mass in \(\text{g mol}^{-1}\) Mn = 55, Cl = 35.5, O = 16, H = 1)"),
  opts("7.1", "71", "21.3", "14.2"),
  ["A"],
  p(r"\(\mathrm{MnO_2 + 4HCl \rightarrow MnCl_2 + Cl_2 + 2H_2O}\)",
    r"\(\frac{8.7}{87} = 0.1\) mole \(\mathrm{MnO_2}\) (HCl in excess) gives 0.1 mole \(\mathrm{Cl_2}\)",
    r"Wt. of \(\mathrm{Cl_2}\) obtained \(= 0.1 \times 71 = 7.1\) g"))

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"By usual analysis, 1.00 g of compound (X) gave 1.79 g of magnesium pyrophosphate. The percentage of phosphorus in compound (X) is: (nearest integer) (Given, molar mass in \(\text{g mol}^{-1}\) : O = 16, Mg = 24, P = 31 )"),
  opts("50", "30", "20", "40"),
  ["A"],
  p(r"% of P \(= \frac{n_{\mathrm{Mg_2P_2O_7}} \times 2 \times 31}{W_{(\text{unknown compound})}} \times 100 = \frac{\left(\frac{1.79}{222} \times 2 \times 31\right)}{1} \times 100 = 49.99\% \approx 50\%\)"))

q(56, "Thermodynamics",
  p("Consider the following data:",
    r"\(\Delta_f H^\ominus(\text{methane, g}) = -X\ \text{kJ mol}^{-1}\)",
    r"Enthalpy of sublimation of graphite \(= Y\ \text{kJ mol}^{-1}\)",
    r"Dissociation enthalpy of \(\mathrm{H_2} = Z\ \text{kJ mol}^{-1}\)",
    "The bond enthalpy of C &ndash; H bond is given by:"),
  opts(r"\(\frac{X + Y + 2Z}{4}\)", r"\(\frac{X + Y + 4Z}{2}\)", r"\(X + Y + Z\)", r"\(\frac{-X + Y + Z}{4}\)"),
  ["A"],
  p(r"\(\mathrm{C(s) + 2H_2(g) \rightarrow CH_4(g)}\)",
    r"\(-x = (\Delta H_{sub}\ \text{of carbon}) + 2 \times (\text{B.E. of H-H}) - 4 \times (\text{B.E. of C-H})\)",
    r"\(-x = y + 2z - 4(\text{B.E. of C-H})\)",
    r"B.E. of C&ndash;H \(= \frac{y + 2z + x}{4}\)."))

at(29)

q(57, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List-I with List-II.",
    r"<table><tr><th></th><th>List-I<br>Reagents</th><th></th><th>List-II<br>Reaction Name (Involving aldehydes)</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{H_2, Pd-BaSO_4}\)</td><td>I.</td><td>Etard Reaction</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{SnCl_2, HCl}\)</td><td>II.</td><td>Rosenmund Reduction</td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{CrO_2Cl_2, CS_2}\)</td><td>III.</td><td>Gatterman-Koch Reaction</td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{CO, HCl}\)<br>Anhyd. \(\mathrm{AlCl_3}\)</td><td>IV.</td><td>Stephen Reaction</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-IV, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-I, C-II, D-III", "A-II, B-IV, C-I, D-III"),
  ["D"],
  p("NCERT Name reaction theory based"))

q(58, "Chemical Kinetics",
  p(r"Decomposition of A is a first order reaction at T(K) and is given by \(\mathrm{A(g) \rightarrow B(g) + C(g)}\). In a closed 1 L vessel, 1 bar A(g) is allowed to decompose at T(K). After 100 minutes, the total pressure was 1.5 bar. What is the rate constant (in \(\text{min}^{-1}\)) of the reaction ? ( \(\log 2 = 0.3\))"),
  opts(r"\(6.9 \times 10^{-1}\)", r"\(6.9 \times 10^{-3}\)", r"\(6.9 \times 10^{-2}\)", r"\(6.9 \times 10^{-4}\)"),
  ["B"],
  p(r"\(\mathrm{A_g \rightarrow B_g + C_g}\)",
    r"\(t = 0\): 1, &ndash;, &ndash;; \(t = 100\) min: \(1 - P\), P, P",
    r"\(P_{total} = 1 + P\)",
    r"\(1.5 = 1 + P \Rightarrow P = 0.5\)",
    r"\(K = \frac{1}{100}\ln\frac{1}{0.5} = \frac{0.693}{100} = 6.9 \times 10^{-3}\ \text{min}^{-1}\)"))

at(30)

q(59, "Haloalkanes and Haloarenes",
  p("The correct order of reactivity of the following benzyl halides towards reaction with KCN is:",
    img(59, 30, (425, 140, 800, 322), "benzyl bromides: (a) p-OH, (b) p-NH2, (c) p-NO2, (d) m-NO2")),
  opts("a &gt; b &gt; c &gt; d", "b &gt; a &gt; d &gt; c", "b &gt; a &gt; c &gt; d", "a &gt; b &gt; d &gt; c"),
  ["B"],
  p(r"This is \(\mathrm{S_N1}\) reaction.",
    r"Rate of \(\mathrm{S_N1}\) reaction \(\propto\) stability of carbocation"))

q(60, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    r"<strong>Statement-I:</strong> The correct order in terms of atomic/ionic radii is \(\mathrm{Al > Mg > Mg^{2+} > Al^{3+}}\).",
    "<strong>Statement-II:</strong> The correct order in terms of the magnitude of electron gain enthalpy is Cl &gt; Br &gt; S &gt; O.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["B"],
  p(r"Correct order of size is \(\mathrm{Mg > Al > Mg^{2+} > Al^{3+}}\)",
    r"Atomic size depends mainly upon \(Z_{effective}\) and shell number.",
    "Generally on moving down the group electron affinity decreases and on moving across the period electron affinity increase.",
    "In the periodic table Cl has maximum electron affinity. Halogen has higher electron affinity than Chalcogen.",
    "Cl &gt; Br &gt; S &gt; O"))

q(61, "Biomolecules",
  p("The <strong>correct</strong> statements are:",
    "A. Activation energy for enzyme catalysed hydrolysis of sucrose is lower than that of acid catalysed hydrolysis.",
    "B. During denaturation, secondary and tertiary structures of a protein are destroyed but primary structure remains intact.",
    r"C. Nucleotides are joined together by glycosidic linkage between \(\mathrm{C_1}\) and \(\mathrm{C_4}\) carbons of the pentose sugar",
    "D. Quaternary structure of proteins represents overall folding of the polypeptide chain.",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A, C and D Only", "A, B and D Only", "A and B Only", "B and C Only"),
  ["C"],
  p("Activation energy for enzyme catalysed hydrolysis of sucrose is lower than that of acid catalysed hydrolysis.",
    "During denaturation secondary and tertiary structures of a protein are destroyed but primary structure remains intact."))

at(31)

q(62, "Haloalkanes and Haloarenes",
  p("The correct order of the rate of the reaction for the following reaction with respect to nucleophiles is:",
    r"\(\mathrm{CH_3Br + Nu^\ominus \rightarrow CH_3Nu + Br^\ominus}\)"),
  opts(r"\(\mathrm{PhO^- > {}^-OH > CH_3COO^- > ClO_4^-}\)", r"\(\mathrm{ClO_4^- > CH_3COO^- > {}^-OH > PhO^-}\)",
       r"\(\mathrm{CH_3COO^- > PhO^- > {}^-OH > ClO_4^-}\)", r"\(\mathrm{{}^-OH > PhO^- > CH_3COO^- > ClO_4^-}\)"),
  ["D"],
  p("Stability order of anion",
    r"\(\mathrm{ClO_4^- > CH_3COO^- > Ph-O^- > OH^-}\)",
    "and nucleophilicity order reverse of stability of anion",
    r"\(\mathrm{OH^- > Ph-O^- > CH_3COO^- > ClO_4^-}\)"))

q(63, "Coordination Compounds",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> Crystal Field Stabilization Energy (CFSE) of \(\mathrm{[Cr(H_2O)_6]^{2+}}\) is greater than that of \(\mathrm{[Mn(H_2O)_6]^{2+}}\).",
    "<strong>Statement II:</strong> Potassium ferricyanide has a greater spin-only magnetic moment than sodium Ferrocyanide.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["A"],
  p(r"\(\mathrm{[Mn(H_2O)_6]^{2+}} \Rightarrow\) CFSE value is zero because of \(d^5\) configuration with WFL in coordination number 6.",
    r"\(\mathrm{[Cr(H_2O)_6]^{2+}} \Rightarrow\) CFSE value is \(-0.6\Delta_0\) because of \(d^4\) configuration with WFL in coordination number 6.",
    r"For : \(\mathrm{K_3[Fe(CN)_6]}\), \(\mu = \sqrt{1(1 + 2)} = \sqrt{3}\) B.M.",
    r"For : \(\mathrm{Na_4[Fe(CN)_6]}\), \(\mu = \sqrt{0}\) B.M."))

q(64, "Chemical Bonding and Molecular Structure",
  p("The correct increasing order of C &ndash; H(A), C &ndash; O(B), C = O(C) and C &equiv; N(D) bonds in terms of covalent bond length is:"),
  opts("A &lt; B &lt; C &lt; D", "A &lt; D &lt; C &lt; B", "D &lt; C &lt; B &lt; A", "D &lt; C &lt; A &lt; B"),
  ["B"],
  p("<table><tr><td>C&ndash;H (A)</td><td>107 pm</td></tr><tr><td>C&equiv;N (D)</td><td>116 pm</td></tr>"
    "<tr><td>C&ndash;O (B)</td><td>143 pm</td></tr><tr><td>C=O (C)</td><td>121 pm</td></tr></table>"))

at(32)

q(65, "Haloalkanes and Haloarenes",
  p("Given below are four compounds:",
    "(a) n-propyl chloride (b) iso-propyl chloride (c) sec-butyl chloride (d) neo-pentyl chloride",
    "Percentage of carbon in the one which exhibits optical isomerism is:"),
  opts("52", "56", "46", "40"),
  ["A"],
  p(r"\(\mathrm{CH_3-\overset{*}{C}HCl-CH_2-CH_3}\): 2-Chlorobutane is optically active and chiral molecule",
    r"Molecular formula \(\Rightarrow \mathrm{C_4H_9Cl}\)",
    r"Molar mass \(= 48 + 9 + 35.5 = 92.5\)",
    r"% C \(= \frac{48}{92.5} \times 100 = 51.89\%\)"),
  note="Corrected source spelling 'n-propyl choride'; the solution's skeletal drawing of 2-chlorobutane is written as a formula.")

q(66, "The d- and f-Block Elements",
  p(r"Given below are some of the statements about Mn and \(\mathrm{Mn_2O_7}\). Identify the correct statements",
    r"A. Mn forms the oxide \(\mathrm{Mn_2O_7}\) in which Mn is in its highest oxidation state.",
    "B. Oxygen stabilizes the Mn in higher oxidation states by forming multiple bonds with Mn",
    r"C. \(\mathrm{Mn_2O_7}\) is an ionic oxide.",
    r"D. The structure of \(\mathrm{Mn_2O_7}\) consists of one bridged oxygen.",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A, B, C and D", "A, B and D Only", "A, C and D Only", "A, B and C Only"),
  ["B"],
  p(r"\(\mathrm{Mn_2O_7}\) : Mn in +7 oxidation state",
    img(66, 32, (190, 813, 382, 907), "structure of Mn2O7: two MnO3 units joined by one bridging oxygen")))

q(67, "Electrochemistry",
  p("For a closed circuit Daniell cell, which of the following plots is the accurate one at a given temperature ?"),
  [{"label": "A", "body": img(67, 32, (215, 973, 402, 1134), "E cell against time: a vertical line")},
   {"label": "B", "body": img(67, 32, (648, 960, 852, 1134), "E cell against time: a horizontal line")},
   {"label": "C", "body": img(67, 32, (213, 1135, 432, 1324), "E cell against time: a falling straight line")},
   {"label": "D", "body": img(67, 32, (648, 1153, 847, 1327), "E cell against time: a rising straight line")}],
  ["B"],
  p(r"\(E^0_{cell}\) remain constant with time."))

at(33)

q(68, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements :",
    r"<strong>Statement &ndash; I :</strong> Compound (X), shown below, dissolves in \(\mathrm{NaHCO_3}\) solution and has two chiral carbon atoms",
    img(68, 33, (236, 158, 447, 274), "compound X: 4-bromophenyl ketone of 2-carboxycyclopentyl"),
    r"<strong>Statement &ndash; II :</strong> Compound (Y), shown below, has two carbons with \(sp^3\) hybridization, one carbon with \(sp^2\) and one carbon with sp hybridization",
    img(68, 33, (503, 298, 622, 352), "compound Y: CH3-CH2-CH=C=O"),
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["C"],
  p(img(68, 33, (185, 578, 427, 702), "compound X with its two chiral carbons starred"),
    r"Two chiral centre and due to presence of &ndash;COOH compound dissolves in \(\mathrm{NaHCO_3}\).",
    img(68, 33, (185, 733, 382, 877), "compound Y with hybridisation sp3, sp3, sp2, sp marked")))

q(69, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> The correct order in terms of bond dissociation enthalpy is \(\mathrm{Cl_2 > Br_2 > F_2 > I_2}\)",
    r"<strong>Statement II :</strong> The correct trend in the covalent character of the metal halides is \(\mathrm{[SnCl_4 > SnCl_2]}\), \(\mathrm{[PbCl_4 > PbCl_2]}\) and \(\mathrm{[UF_4 > UF_6]}\)",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are false"),
  ["A"],
  p(r"Statement-I : Bond energy order is \(\mathrm{Cl_2 > Br_2 > F_2 > I_2}\)",
    "Bond energy increases with increase in bond order.",
    "Statement-II Correct order of covalent character",
    "According to the Fajan's rule, higher the charge on cation, greater is the covalent character.",
    r"\(\mathrm{PbCl_2 \lt PbCl_4}\), \(\mathrm{UF_6 > UF_4}\), \(\mathrm{SnCl_4 > SnCl_2}\)"))

at(34)

q(70, "The d- and f-Block Elements",
  p(r"On heating a mixture of common salt and \(\mathrm{K_2Cr_2O_7}\) in equal amount along with concentrated \(\mathrm{H_2SO_4}\) in a test tube, a gas is evolved. Formula of the gas evolved and oxidation state of the central metal atom in the gas respectively are :"),
  opts(r"\(\mathrm{CrO_2Cl_2}\) and +5", r"\(\mathrm{CrO_2Cl_2}\) and +6", r"\(\mathrm{Cr_2O_2Cl_2}\) and +6", r"\(\mathrm{Cr_2O_2Cl_2}\) and +3"),
  ["B"],
  p(r"\(\mathrm{4NaCl + K_2Cr_2O_7 + 6H_2SO_4 \rightarrow 2KHSO_4 + 2CrO_2Cl_2 + 4NaHSO_4 + 3H_2O}\)",
    r"\(\mathrm{CrO_2Cl_2}\) (Chromyl chloride)",
    "In Chromyl chloride Cr is in +6 oxidation state."))

q(71, "Equilibrium",
  p(r"The first and second ionization constants of \(\mathrm{H_2X}\) are \(2.5 \times 10^{-8}\) and \(1.0 \times 10^{-13}\) respectively. The concentration of \(\mathrm{X^{2-}}\) in 0.1M \(\mathrm{H_2X}\) solution is ______ \(\times 10^{-15}\) M. (Nearest Integer)"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\mathrm{H_2X \rightleftharpoons H^+ + HX^-}\); \(0.1 - x\), \(x + y\), \(x - y\)",
    r"\(2.5 \times 10^{-8} = \frac{(x + y)(x - y)}{0.1 - x}\)",
    r"\(\mathrm{HX^- \rightleftharpoons H^+ + X^{2-}}\); \(x - y\), \(x + y\), \(y\)",
    r"\(1 \times 10^{-13} = \frac{(x + y)(y)}{x - y}\)",
    r"Approximate : \(K_{a_1} \gg K_{a_2} \Rightarrow\) So \(x \gg y\).",
    r"\(x + y \approx x\), \(x - y \approx x\)",
    r"\(10^{-13} = \frac{x \cdot y}{x}\)",
    r"\(y = 10^{-13}\)",
    r"\([\mathrm{X^{2-}}] = 10^{-13} = 100 \times 10^{-15}\)"))

q(72, "Solutions",
  p(r"The osmotic pressure of a living cell in 12 atm at 300 K. The strength of sodium chloride solution that is isotonic with the living cell at this temperature is ______ \(\text{g L}^{-1}\). (Nearest integer)",
    r"Given : \(R = 0.08\ \text{L atm K}^{-1}\text{mol}^{-1}\)",
    "Assume complete dissociation of NaCl",
    r"(Given : Molar mass of Na and Cl are 23 and 35.5 \(\text{g mol}^{-1}\) respectively.)"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\pi = iCRT\)",
    r"\(12 = 2 \times C \times 0.08 \times 300 = 2 \times C \times 24\)",
    r"\(C = \frac{1}{4}\) mole/L",
    r"then strength of NaCl solution \(= \frac{1}{4} \times 58.5\) g/L \(= 14.625\) g/L \(= 15\) g/L"))

at(35)

q(73, "Solutions",
  p(r"A substance 'X' (1.5 g) dissolved in 150 g of a solvent 'Y' (molar mass \(= 300\ \text{g mol}^{-1}\)) led to an elevation of the boiling point by 0.5 K. The relative lowering in the vapour pressure of the solvent 'Y' is ______ \(\times 10^{-2}\). (Nearest integer)",
    r"[Given : \(K_b\) of the solvent \(= 5.0\ \text{K kg mol}^{-1}\) ]",
    "Assume the solution to be dilute and no association or dissociation of X takes place in solution."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\Delta T_b = i \times K_b \times m\)",
    r"\(0.5 = i \times m \times 5\)",
    r"\(i \times m = \frac{0.5}{5} = 0.1\)",
    r"\(i \times a = \frac{15}{1000}\) (where a = moles of solute)",
    r"Now, \(\frac{P_o - P_S}{P^o} = iX_{solute} = i \times \frac{a}{a + \frac{150}{300}}\)",
    r"\(= i \times \frac{a}{1/2} = \frac{15/1000}{1/2} = \frac{30}{1000} = 3 \times 10^{-2} = 3\)"))

q(74, "Coordination Compounds",
  p(r"Identify the metal ions among \(\mathrm{Co^{2+}, Ni^{2+}, Fe^{2+}, V^{3+}}\) and \(\mathrm{Ti^{2+}}\) having a spin-only magnetic moment value more than 3.0 BM. The sum of unpaired electrons present in the high spin octahedral complexes formed by those metal ions is ______."),
  [], {"value": 7, "tolerance": 0},
  p(r"\(\mathrm{V^{3+}} = (\mathrm{Ar})_{18}3d^2\)",
    r"\(\mathrm{Ti^{2+}} = (\mathrm{Ar})_{18}3d^2\)",
    r"\(\mathrm{Ni^{2+}} = (\mathrm{Ar})_{18}3d^8\)",
    r"\(\mathrm{Fe^{2+}} = (\mathrm{Ar})_{18}3d^6\)",
    r"\(\mathrm{Co^{2+}} = (\mathrm{Ar})_{18}3d^7\)",
    r"Only for \(\mathrm{Fe^{2+}}\) and \(\mathrm{Co^{2+}}\) \(\mu\) is more than 3.0 B.M.",
    img(74, 36, (185, 383, 482, 547), "high-spin d-orbital filling: Fe2+ 3d6 with n = 4, Co2+ 3d7 with n = 3"),
    r"\(\therefore\) Number of unpaired electrons \(= 4 + 3 = 7\)"))

at(36)

q(75, "Electrochemistry",
  p(r"MX is a sparingly soluble salt that follows the given solubility equilibrium at 298 K \(\mathrm{MX(s) \rightleftharpoons M^+(aq) + X^-(aq)}\); \(K_{sp} = 10^{-10}\)",
    r"If the standard reduction potential for \(\mathrm{M^+_{(aq)} + 1e^- \rightarrow M_{(s)}}\) is \(\left(E^\ominus_{M^+/M}\right) = 0.79\) V, then the value of the standard reduction potential for the metal/metal insoluble salt electrode \(E^\ominus_{X^-/MX(s)/M}\) is ______ mV. (nearest integer) [Given: \(\frac{2.303RT}{F} = 0.059\) V ]"),
  [], {"value": 200, "tolerance": 0},
  p(r"\(E^\circ_{X^-/MX(s)/M} = E^\circ_{M^+/M} + \frac{0.059}{n}\log K_{sp}\)",
    r"\(= 0.79 + \frac{0.059}{1}\log 10^{-10} = 0.79 - 0.59 = 0.20\ \text{V} = 200\ \text{mV}\)"),
  note="Corrected source typo: the first line of the working prints 0.0591 for 0.059.")


paper.save()
