"""18 Mar 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s1-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(2)

q(1, "Hydrocarbons",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I (Chemicals)</strong>", "(a) Alcoholic potassium hydroxide", r"(b) Pd/BaSO<sub>4</sub>", "(c) BHC", "(d) Polyacetylene",
    "<strong>List-II (Use/Preparation/Consituitent)</strong>", "(i) electrodes in batteries", "(ii) Obtained by addition reaction",
    r"(iii) used for \(\beta\)-elimination reaction", "(iv) Lindlar's Catalyst",
    "Choose the most appropriate match:"),
  opts("(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)",
       "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)"),
  ["D"],
  p("Theory Based"))

q(2, "Structure of Atom",
  p("A certain orbital has no angular nodes and two radial nodes. the orbital is:"),
  opts("2s", "3p", "3s", "2p"),
  ["C"],
  p(r"Angular nodes \(= \ell = 0\)", r"Radial nodes \(= (n - \ell - 1) = 2\)", r"\(n - 0 - 1 = 2\)", r"\(n = 3\)", "So orbital is 3s."))

q(3, "Hydrogen",
  p(r"Given below are two Statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>:",
    r"<strong>Assertion A :</strong> During the boiling of water having temporary hardness, \(\mathrm{Mg(HCO_3)_2}\) is converted to \(\mathrm{MgCO_3}\).",
    r"<strong>Reason R:</strong> The solubility product of \(\mathrm{Mg(OH)_2}\) is greater than that of \(\mathrm{MgCO_3}\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(r"Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>",
       r"<strong>A</strong> is false but <strong>R</strong> is true",
       r"Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       r"<strong>A</strong> is true but <strong>R</strong> is false"),
  ["A", "B", "C", "D"],
  p(r"S-I : For temporary hardness, \(\mathrm{Mg(HCO_3)_2 \xrightarrow{heating} Mg(OH)_2 + 2CO_2}\). Assertion is false. \(\mathrm{MgCO_3}\) has high solubility product than \(\mathrm{Mg(OH)_2}\).",
    r"S-II : \(\mathrm{MgCO_3}\) is more water soluble than \(\mathrm{Mg(OH)_2}\).",
    "From NCERT table 7.9 (Equilibrium chapter)",
    r"\(K_{sp(\mathrm{Mg(OH)_2})} = 1.8 \times 10^{-11}\)", r"\(K_{sp(\mathrm{MgCO_3})} = 3.5 \times 10^{-8}\)"),
  status="BONUS",
  key="Bonus on review (NTA key: option 2, Resonance: Bonus)",
  note="Both statements are false: on boiling, Mg(HCO3)2 gives Mg(OH)2, not MgCO3, and the Ksp of Mg(OH)2 (1.8 x 10^-11) is smaller, not greater, than that of MgCO3 (3.5 x 10^-8), as the printed solution itself shows. No option says both are false, so NTA's option 2 cannot be right; all options are accepted.")

at(3)

q(4, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(4, 3, (170, 135, 470, 285), "4-methylanisole (a benzene ring with CH3 at the top and OCH3 at the bottom) treated with alkaline KMnO4 and H+ to give X", level=L),
    'Considering the above chemical reaction, identify the product "X":'),
  opts(img(4, 3, (235, 320, 345, 470), "option 1: benzene ring with CH2OH at the top and OCH3 at the bottom", level=L),
       img(4, 3, (445, 320, 560, 470), "option 2: benzene ring with CH3 at the top and OH at the bottom", level=L),
       img(4, 3, (665, 320, 780, 470), "option 3: benzene ring with CHO at the top and OCH3 at the bottom", level=L),
       img(4, 3, (880, 320, 990, 470), "option 4: benzene ring with COOH at the top and OCH3 at the bottom", level=L)),
  ["D"],
  p(img(4, 3, (170, 510, 490, 665), "4-methylanisole with alkaline KMnO4 and H+ gives 4-methoxybenzoic acid (CH3 oxidised to COOH, OCH3 unchanged)", level=L)))

q(5, "Practical Chemistry",
  p("Reagent, 1-naphthylamine and sulphanilic acid in acetic acid is used for the detection of:"),
  opts(r"\(\mathrm{NO_3^-}\)", r"\(\mathrm{N_2O}\)", "NO", r"\(\mathrm{NO_2^-}\)"),
  ["D"],
  p(r"Primary aliphatic amine &amp; primary aromatic amine can be distinguished by using \(\mathrm{HNO_2}\). Primary aliphatic amine will form alcohol while primary aromatic amine will form diazonium salt."))

q(6, "Amines",
  p(img(6, 3, (170, 890, 740, 1060), "aniline treated with NaNO2, HCl at 273-278 K gives major product X; X then reacts with N,N-dimethylaniline to give major product Y", level=L),
    "Products A &amp; B are respectively?"),
  opts(img(6, 3, (200, 1105, 580, 1275), "option 1: benzenediazonium chloride, and an azo compound in which a phenyl ring is joined through N=N to the ortho position of N,N-dimethylaniline", level=L),
       img(6, 3, (215, 1285, 665, 1395), "option 2: chlorobenzene, and 4-(phenylazo)-N,N-dimethylaniline (phenyl-N=N-C6H4-N(CH3)2, para)", level=L),
       img(6, 4, (200, 135, 665, 240), "option 3: benzenediazonium chloride, and 4-(phenylazo)-N,N-dimethylaniline (phenyl-N=N-C6H4-N(CH3)2, para)", level=L),
       img(6, 4, (200, 250, 585, 425), "option 4: chlorobenzene, and an azo compound in which a phenyl ring is joined through N=N to the ortho position of N,N-dimethylaniline", level=L)),
  ["C"],
  p(img(6, 4, (165, 470, 800, 700), "aniline with NaNO2, HCl at 273-278 K gives benzenediazonium chloride; coupling with N,N-dimethylaniline gives the azo dye, drawn in the source with the azo group on the ortho position of the dimethylaniline ring", level=L)),
  note="The question says \"Products A & B\" although the reaction labels them X and Y. In the source's solution the coupling product is drawn at the ortho position of N,N-dimethylaniline, which does not match the para-coupled structure of its answer, option (3).")

q(7, "Classification of Elements and Periodicity in Properties",
  p(r"The ionic radius of \(\mathrm{Na^+}\) ion is 1.02 Å. The ionic radii (in Å) of \(\mathrm{Mg^{2+}}\) and \(\mathrm{Al^{3+}}\), respectively, are:"),
  opts("0.68 and 0.72", "1.05 and 0.99", "0.72 and 0.54", "0.85 and 0.99"),
  ["C"],
  p(r"Order of size is \(\mathrm{Na^+ > Mg^{2+} > Al^{3+}}\)"))

q(8, "General Principles and Processes of Isolation of Elements",
  p("The chemical that is added to reduce the melting point of the reaction mixture during the extraction of aluminium is :"),
  opts("Bauxite", "Kaolinite", "Cryolite", "Calamine"),
  ["C"],
  p(r"Alumina is mixed with \(\mathrm{Na_3AlF_6}\) (Cryolite) and \(\mathrm{CaF_2}\) to lower the melting point of mixture."))

q(9, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(9, 4, (170, 1065, 745, 1175), "cyclohexanecarbonitrile (cyclohexane ring bearing a C triple bond N group) treated with H2O/H+ to give A (major product), which on H2O, H+, heat gives cyclohexanecarboxylic acid", level=L),
    'Consider the above chemical reaction and identify product "A":'),
  opts(img(9, 4, (200, 1255, 350, 1335), "option 1: cyclohexane ring bearing CH2NH2", level=L),
       img(9, 4, (415, 1255, 565, 1335), "option 2: cyclohexane ring bearing CONH2", level=L),
       img(9, 4, (635, 1255, 790, 1335), "option 3: cyclohexane ring bearing CH2NO2", level=L),
       img(9, 4, (850, 1215, 1010, 1335), "option 4: cyclohexane ring bearing CH=N-OH (an oxime)", level=L)),
  ["B"],
  p("Partial hydrolysis of cyanides form amide."))

at(5)

q(10, "Coordination Compounds",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong> :",
    "<strong>List-I</strong>", "(a) Chlorophyll", r"(b) Vitamin B<sub>12</sub>", "(c) Anticancer drug", "(d) Grubbs catalyst",
    "<strong>List-II</strong>", "(i) Ruthenium", "(ii) Platinum", "(iii) Cobalt", "(iv) Magnesium"),
  opts("(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)",
       "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)"),
  ["B"],
  p(r"Vitamin B<sub>12</sub> - Cobalt", "Chlorophyll - Magnesium", "Anticancer drug - Platinum", "Grubbs catalyst - Ruthenium"))

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Compound with molecular formula \(\mathrm{C_3H_6O}\) can show:"),
  opts("Metamerism", "Functional group isomerism", "Positional isomerism", "Both positional isomerism and metamerism"),
  ["B"],
  p(r"Isomers of \(\mathrm{C_3H_6O}\) shows functional isomerism.",
    r"\(\mathrm{H{-}CO{-}CH_2{-}CH_3}\) (propanal) , \(\mathrm{CH_3{-}CO{-}CH_3}\) (propanone)"))

q(12, "The s-Block Elements",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong> :",
    "<strong>List-I</strong>", r"(a) \(\mathrm{Ca(OCl)_2}\)", r"(b) \(\mathrm{CaSO_4 \cdot \frac{1}{2}H_2O}\)", r"(c) CaO", r"(d) \(\mathrm{CaCO_3}\)",
    "<strong>List-II</strong>", "(i) Antacid", "(ii) Cement", "(iii) Bleach", "(iv) Plaster of Paris",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(i), (b)-(iv), (c)-(iii), (d)-(ii)",
       "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)"),
  ["D"],
  p("From NCERT."))

at(6)

q(13, "Coordination Compounds",
  p(r"The correct structure of trans \(-\) \(\mathrm{[NiBr_2(PPh_3)_2]}\) and meridional-\(\mathrm{[Co(NH_3)_3(NO_2)_3]}\), respectively, are:"),
  opts(img(13, 6, (202, 163, 550, 305), "option 1: Ni complex with the two PPh3 on the left and the two Br on the right (cis), and Co complex with NH2/NH3 on top and bottom, two O2N on the left and two NH3 on the right", level=L),
       img(13, 6, (632, 163, 985, 305), "option 2: Ni complex with Ph3P top left, Br top right, Br bottom left, PPh3 bottom right (trans), and Co complex with NO2 on top, H3N and NH3 on the left, NO2 on the right, NH3 on the bottom", level=L),
       img(13, 6, (202, 318, 550, 460), "option 3: Ni complex with the two PPh3 on the left and the two Br on the right (cis), and Co complex with NH3 on top and bottom, O2N on the left, O2N on the lower left and NO2 on the lower right", level=L),
       img(13, 6, (632, 318, 985, 460), "option 4: Ni complex with Ph3P top left, Br top right, Br bottom left, PPh3 bottom right (trans), and Co complex with NO2/NH3 meridional arrangement", level=L)),
  ["D"],
  p("From NCERT."))

q(14, "The p-Block Elements",
  p("The number of ionisable hydrogen present in the product obtained from a reaction of phosphorus trichloride and phosphonic acid is"),
  opts("2", "3", "0", "1"),
  ["B"],
  p("NCERT Based."))

q(15, "The Solid State",
  p("In a binary compound, atoms of element A form a hcp structure and those of element M occupy 2/3 of the tetrahedral voids of the hcp structure. The formula of the binary compound is :"),
  opts(r"\(\mathrm{M_4A_3}\)", r"\(\mathrm{MA_3}\)", r"\(\mathrm{M_4A}\)", r"\(\mathrm{M_2A_3}\)"),
  ["A"],
  p(r"In binary compound atoms of element A form an hcp structure and those of element M occupy 2/3 of the tetrahedral voids of the hcp structure. The formula of binary compound is \(\mathrm{M_4A_3}\).",
    r"If A = N per hcp lattice, tetrahedral voids = 2N, so M = \(\frac{2}{3} \times 2N = \frac{4N}{3}\); M : A = 4 : 3, i.e. \(\mathrm{M_4A_3}\)."),
  key="Verified on review (printed key: option 1)",
  note="The source repeated the stem of Q14 (ionisable hydrogens) as Q15; the stem was restored from the printed solution, which states the hcp/tetrahedral-void question its options belong to. M : A = (2/3 x 2) : 1 = 4 : 3, so M4A3, option 1; a line of working was added.")

q(16, "Environmental Chemistry",
  p("The statements that are TRUE:",
    "(A) methane leads to both global warming and photochemical smog",
    "(B) methane is generated from paddy fields",
    r"(C) methane is a stronger global warming gas than \(\mathrm{CO_2}\)",
    "(D) methane is a part of reducing smog.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(A) and (B) only", "(A), (B), (D) only", "(B), (C), (D) only", "(A), (B), (C) only"),
  ["D"],
  p(r"\(\mathrm{CH_4}\) is the part of oxidising smog."))

at(7)

q(17, "Chemistry in Everyday Life",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I (Class of Drug)</strong>", "(a) Antacid", "(b) Artifical Sweetener", "(c) Antifiertility", "(d) Tranquilizers",
    "<strong>List-II (Example)</strong>", "(i) Novestrol", "(ii) Cimetidine", "(iii) Valium", "(iv) Alitame",
    "Choose the most appropriate match:"),
  opts("(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)",
       "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)"),
  ["C"],
  p("From NCERT."))

q(18, "Alcohols, Phenols and Ethers",
  p(r"Reaction of Grignard reagent, \(\mathrm{C_2H_5MgBr}\) with \(\mathrm{C_8H_8O}\) followed by hydrolysis gives compound &quot;A&quot; which reacts instantly with Lucas reagent to given compound B, \(\mathrm{C_{10}H_{13}Cl}\).",
    'The compound B is"'),
  opts(img(18, 7, (200, 630, 380, 745), "option 1: benzene ring attached to CH(Cl)-CH(CH3)-CH3, i.e. 2-chloro-3-phenylbutane", level=L),
       img(18, 7, (418, 595, 570, 745), "option 2: benzene ring attached to CH(CH3)-CH2-CH2-Cl, i.e. 1-chloro-3-phenylbutane", level=L),
       img(18, 7, (635, 630, 790, 745), "option 3: benzene ring attached to a carbon bearing Cl, CH3 and an ethyl group, i.e. 2-chloro-2-phenylbutane", level=L),
       img(18, 7, (848, 630, 1010, 745), "option 4: benzene ring attached to CH(CH2CH3)-CH2-Cl, i.e. 1-chloro-2-phenylbutane", level=L)),
  ["C"],
  p(img(18, 7, (170, 775, 800, 945), "acetophenone (C8H8O) reacts with EtMgBr then H2O to give the tertiary alcohol 2-phenylbutan-2-ol, which readily gives the Lucas test (ZnCl2, HCl) to give 2-chloro-2-phenylbutane", level=L)))

q(19, "Surface Chemistry",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I (Process)</strong>", "(a) Deacon's process", "(b) Contact process", "(c) Cracking of hydrocarbon", "(d) Hydrogenation of vegetable oils",
    "<strong>List-II (Catalyst)</strong>", "(i) ZSM-5", r"(ii) \(\mathrm{CuCl_2}\)", "(iii) Particles 'Ni'", r"(iv) \(\mathrm{V_2O_5}\)"),
  opts("(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)", "(a)-(iv), (b)-(ii), (c)-(i), (d)-(iii)",
       "(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)"),
  ["C"],
  p(r"ZSM-5 - Cracking of hydrocarbon", "Ni - Hydrogenation of oil", r"Lindlar's catylist - Pd/BaSO<sub>4</sub>", r"\(\mathrm{V_2O_5}\) - Contact process"))

at(8)

q(20, "Biomolecules",
  p('A non-reducing sugar "A" hydrolyses to give two reducing mono sacharides. Sugar A is:'),
  opts("Galactose", "Glucose", "Fructose", "Sucrose"),
  ["D"],
  p("Sucrose is a non-reducing sugar and its gives glucose &amp; fructose (both are reducing sugar) on hydrolysis."))

q(21, "Chemical Kinetics",
  p(r"\(\mathrm{2NO(g) + Cl_2(g) \rightleftharpoons 2NOCl(s)}\)",
    r"This reaction was studied at \(-10^\circ\)C and the following data was obtained",
    r"run &nbsp; \([\mathrm{NO}]_0\) &nbsp; \([\mathrm{Cl_2}]_0\) &nbsp; \(r_0\)",
    "1 &nbsp; 0.10 &nbsp; 0.10 &nbsp; 0.18", "2 &nbsp; 0.10 &nbsp; 0.20 &nbsp; 0.35", "3 &nbsp; 0.20 &nbsp; 0.20 &nbsp; 1.40",
    r"\([\mathrm{NO}]_0\) and \([\mathrm{Cl_2}]_0\) are the initial concentrations and \(r_0\) is the initial reaction rate.",
    "The overall order of the reaction is ____________. (Round off to the Nearest Integer)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Rate \(= K[A]^a[B]^b\)", r"\(\frac{r_2}{r_1} = (2)^a = 2\) So \(a = 1\)", r"\(\frac{r_3}{r_2} = (2)^b = (2)^2\) So \(b = 2\)",
    r"\((a + b) = 3\)", "So overall order = 3"))

q(22, "Some Basic Concepts of Chemistry",
  p(r"............. gram of 3-Hydroxy propanal (MW = 74) must be dehydrated to produce 7.8 g of acrolein (MW= 56) (\(\mathrm{C_3H_4O}\)). If the percentage yield is 64. (Round off to the Nearest Integer).",
    "[Given: Atomic masses: C : 12.0 u, H : 1.0 u, O : 16.0 u]"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\mathrm{H_2C(OH){-}CH_2{-}CHO \xrightarrow[\eta = 64\%]{\text{Conc. } H_2SO_4} H_2C{=}CH{-}CHO + H_2O}\)",
    r"\(\left(\frac{x}{74}\right)\) mole &nbsp; gives &nbsp; \(\left(\frac{x}{74}\right) \times 0.64\) mole",
    r"Mass of acrolein \(= \left[\frac{x}{74} \times 0.64\right] \times 56 = 7.8\)", r"\(X = 16.1\) gram", "Ans. = 16"),
  note="The source prints \"O : 160 u\", a typo for 16.0 u.")

at(9)

q(23, "Coordination Compounds",
  p(r"The total number of unpaired electrons present in the complex \(\mathrm{K_3[Cr(oxalate)_3]}\) is ................"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"In \(\mathrm{K_3[Cr(Ox)_3]}\) Oxidation number of Cr :", r"\(3(+1) + x + 3(-2) = 0\)", r"so \(x = +3\)",
    r"\(\mathrm{Cr^{+3}_{24}} = [\mathrm{Ar}]\,3d^3\)", "so total number of unpaired electrons = 3"))

q(24, "Amines",
  p(r"A reaction of 0.1 mole of Benzylamine with bromomethane gave 23 g of Benzyl trimethyl ammonium bromide. The number of moles of bromomethane consumed in this reaction are \(n \times 10^{-1}\), when \(n =\) ................ (Round off to the Nearest Integer.)",
    "[Given: Atomic masses: C : 12.0 u, H : 1.0 u, N : 14.0 u, Br : 80.0 u]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{C_6H_5CH_2NH_2 + 3CH_3Br \longrightarrow C_6H_5CH_2N^{\oplus}(CH_3)_3\, Br^-}\)",
    "0.1 mole &nbsp; 0.3 mole &nbsp; 23/230 = 0.1 mole",
    r"\(n_{\mathrm{CH_3Br}} = 30 \times 10^{-2}\)", r"\(X = 3\)"))

q(25, "Thermodynamics",
  p(r"For the reaction", r"\(\mathrm{C_2H_6 \rightarrow C_2H_4 + H_2}\)",
    r"the reaction enthalpy \(\Delta_r H =\) ___________ kJ mol\(^{-1}\). (Round off to the Nearest Integer).",
    r"[Given: Bond enthalpies in kJ mol\(^{-1}\) : C-C : 347, C=C : 611, C-H : 414, H-H : 436]"),
  [],
  {"value": 128, "tolerance": 0},
  p(r"\(\mathrm{H_3C{-}CH_3 \longrightarrow H_2C{=}CH_2 + H{-}H}\)",
    r"\(\Delta H_{rxn} = 6\epsilon_{C-H} + \epsilon_{C-C} - 4\epsilon_{C-H} - \epsilon_{C=C} - \epsilon_{H-H}\)",
    r"\(= 2\epsilon_{C-H} + \epsilon_{C-C} - \epsilon_{C=C} - \epsilon_{H-H}\)", r"\(= 2 \times 414 + 347 - 611 - 436\)",
    "= 128 kJ/mol", "Ans. = 128"))

at(10)

q(26, "Some Basic Concepts of Chemistry",
  p(r"Complete combustion of 3 g of ethane gives \(x \times 10^{22}\) molecules of water. The value of x is ________ . (Round off to the Nearest Integer).",
    r"[Use : \(N_A = 6.023 \times 10^{23}\); Atomic masses in u : C : 12.0; O : 16.0; H : 1.0]"),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{C_2H_6(g) + O_2(g) \longrightarrow 2CO_2(g) + 3H_2O(\ell)}\)", r"\(\left(\frac{3}{30}\right) = 0.1\) mole &nbsp; gives &nbsp; 0.3 mole",
    r"Mole of \(\mathrm{H_2O} = 0.3\)", r"No. of \(\mathrm{H_2O}\) molecules \(= 0.3 \times 6 \times 10^{23}\)",
    r"\(= 1.8 \times 10^{23}\)", r"\(= 18 \times 10^{22}\)", "Ans = 18"))

q(27, "Equilibrium",
  p(r"In order to prepare a buffer solution of pH =5.74, sodium acetate is added to acetic acid. If the concentration of acetic acid in the buffer is 1.0 M, the concentration of sodium acetate in the buffer is ________ M. (Round off to the Nearest Integer).",
    r"[Given : \(\mathrm{p}K_a\) (acetic acid) = 4.74]"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{CH_3COOH + CH_3COONa}\) [Acidic Buffer]",
    r"\(\mathrm{pH = pK_a + \log \frac{[CH_3COONa]}{[CH_3COOH]}}\)",
    r"\(5.74 = 4.74 + \log \frac{[\mathrm{CH_3COONa}]}{[\mathrm{CH_3COOH}]}\)",
    r"\(1 = \log \frac{[\mathrm{CH_3COONa}]}{[\mathrm{CH_3COOH}]}\)",
    r"\(\frac{[\mathrm{CH_3COONa}]}{[\mathrm{CH_3COOH}]} = 10\)", r"So \([\mathrm{CH_3COONa}] = 10\) M", "Ans = 10"))

q(28, "Electrochemistry",
  p("For reaction", r"\(\mathrm{2Fe^{3+}(aq) + 2I^-(aq) \longrightarrow 2Fe^{2+}(aq) + I_2(s)}\)",
    r"the magnitude of the standard molar free energy change, \(\Delta_r G^\circ_M = -\) ______________ kJ (Round off to the Nearest Integer).",
    r"\(E^\circ_{\mathrm{Fe^{2+}/Fe(s)}} = -0.440\) V; \(E^\circ_{\mathrm{Fe^{3+}/Fe(s)}} = -0.036\) V",
    r"\(E^\circ_{\mathrm{I_2/2I^-}} = 0.539\) V; \(F = 96500\) C"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"(i) \(\mathrm{Fe^{3+} + 3e^- \longrightarrow Fe}\) &nbsp; \(E^\circ_1 = -0.036\) V",
    r"(ii) \(\mathrm{Fe^{2+} + 2e^- \longrightarrow Fe}\) &nbsp; \(E^\circ_2 = -0.440\) V",
    r"(iii) \(\mathrm{Fe^{3+} + e^- \longrightarrow Fe^{2+}}\) &nbsp; \(E^\circ_3 = ?\)",
    "equation 3 = equation 1 - equation 2",
    r"\(E^\circ_3 = \frac{n_1E^\circ_1 - n_2E^\circ_2}{n_1 - n_2} = \frac{[-0.036 \times 3] - [-0.44 \times 2]}{1} = 0.772\) V",
    r"For reaction \(\mathrm{2Fe^{3+}(aq) + 2I^-(aq) \xrightarrow{n=2} 2Fe^{2+}(aq) + I_2(s)}\)",
    r"\(E^\circ_{cell} = E^\circ_{\mathrm{Fe^{3+}/Fe^{2+}}} - E^\circ_{\mathrm{I_2/I^-}}\)", r"\(= 0.772 - 0.539\)", r"\(= 0.233\) V",
    r"\(\Delta G^\circ = -nFE^\circ_{cell} = -2 \times 96500 \times 0.233\)", r"\(= -44969\) J",
    r"\(= -44.969 \times 10^3\) J \(= -44.969\) kJ"))

q(29, "Chemical Bonding and Molecular Structure",
  p(r"AX is a covalent diatomic molecule where A and X are second row elements of periodic table. Based on Molecular orbital theory, the bond order of AX is 2.5. The total number of elements in AX is ________ (Round off to the Nearest Integer)."),
  [],
  {"value": 15, "tolerance": 0},
  p("For bond order 2.5 total electrons must be 15", 'Compound is "NO".'),
  note="The question asks for the total number of \"elements\" in AX; the intended quantity, as the solution shows, is the total number of electrons (15).")

q(30, "Solutions",
  p(r"2 Molal solution of a weak acid HA has a freezing point of \(3.885^\circ\)C. The degree of dissociation of this acid is ________________ \(\times 10^{-3}\) (Round off to the Nearest Integer).",
    r"[Given : Molal depression constant of water \(= 1.85\) K kg mol\(^{-1}\) Freezing point of pure water \(= 0^\circ\)C]"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(\Delta T_f = iK_f \times m\)", r"\(3.885 = i \times 1.85 \times 2\)", r"\(i = 1.05\)",
    r"\(i = 1 + (n - 1)\alpha = 1.05\)", r"\(1 + \alpha = 1.05\)", r"\(\alpha = 0.05 = 50 \times 10^{-3}\)"))

paper.save()
