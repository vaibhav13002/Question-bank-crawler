"""31 Aug 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF.

The paper prints Section A as 1-20 and Section B as 1-10; Section B is numbered 21-30 here so no two questions share a number.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-31-s2-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(2)

q(1, "Hydrocarbons",
  p(r"The structures of A and B formed in the following reaction are: [Ph=\(-\mathrm{C_6H_5}\)]",
    img(1, 2, (240, 262, 640, 405), "benzene plus cyclohexane-1,4-dione-like ring drawn with two C=O groups at the top and bottom of a six-membered ring, treated with AlCl3 (2 eq) to give A, then Zn/Hg and HCl to give B", level=L)),
  opts(img(1, 2, (203, 404, 520, 475), "option 1: A = Ph-CO-CH2-CH3 (propiophenone type ketone), B = Ph-CH2-CH2-CH3", level=L),
       img(1, 2, (203, 475, 640, 561), "option 2: A = Ph-CO-CH2-CH2-COOH, B = Ph-CH2-CH2-CH2-OH", level=L),
       img(1, 2, (203, 562, 650, 642), "option 3: A = Ph-CO-CH2-CH2-COOH, B = Ph-CH2-CH2-CH2-COOH", level=L),
       img(1, 2, (203, 645, 520, 712), "option 4: A = Ph-CO-CH2-CH3, B = Ph-CH(OH)-CH2-CH3", level=L)),
  ["C"],
  p(img(1, 2, (170, 735, 930, 865), "benzene with succinic anhydride and AlCl3 (2 eq) gives Ph-CO-CH2-CH2-COOH, which on Zn/Hg and HCl (Clemmensen reduction) gives Ph-CH2-CH2-CH2-COOH", level=L)))

q(2, "Amines",
  p("The major products A and B formed in the following reaction sequence are:",
    img(2, 2, (315, 950, 740, 1051), "aniline treated with acetic anhydride gives A, then Br2 in CH3COOH at room temperature gives B", level=L)),
  opts(img(2, 2, (203, 1060, 590, 1197), "option 1: A = 4-aminoacetophenone (NH2 and COCH3 para), B = 4-amino-3-bromoacetophenone", level=L),
       img(2, 2, (625, 1060, 1010, 1197), "option 2: A = 4-aminoacetophenone, B = 4-amino-3,5-dibromoacetophenone", level=L),
       img(2, 2, (203, 1203, 590, 1390), "option 3: A = acetanilide (NH-CO-CH3 on benzene), B = 4-bromoacetanilide", level=L),
       img(2, 2, (625, 1203, 1010, 1390), "option 4: A = acetanilide, B = 3-bromoacetanilide", level=L)),
  ["C"],
  p(img(2, 3, (170, 150, 930, 345), "aniline with acetic anhydride gives acetanilide (A); Br2 in CH3COOH at room temperature gives 4-bromoacetanilide (B)", level=L)))

at(3)

q(3, "The d- and f-Block Elements",
  p(r"The \(\mathrm{Eu^{2+}}\) ion is a strong reducing agent in spite of its ground state electronic configuration (outermost): [Atomic number of Eu = 63]"),
  opts(r"\(\mathrm{4f^6 6s^2}\)", r"\(\mathrm{4f^7}\)", r"\(\mathrm{4f^7 6s^2}\)", r"\(\mathrm{4f^6}\)"),
  ["B"],
  p(r"Eu (Z = 63) = \(\mathrm{[_{54}Xe]\,4f^7\,6s^2}\)", r"\(\mathrm{Eu^{+2}}\) (Z = 63) = \(\mathrm{[_{54}Xe]\,4f^7}\)"))

q(4, "Hydrocarbons",
  p("Identify correct A, B and C in reaction sequence given below:",
    img(4, 3, (245, 640, 850, 755), "benzene treated with conc. HNO3 and conc. H2SO4 with heating gives A, then Cl2 with anhydrous AlCl3 gives B, then Fe/HCl gives C", level=L)),
  opts(img(4, 3, (203, 760, 950, 858), "option 1: A = nitrobenzene, B = 3-chloronitrobenzene, C = 3-nitrophenol", level=L),
       img(4, 3, (203, 862, 950, 936), "option 2: A = nitrobenzene, B = 4-chloronitrobenzene, C = 4-chloroaniline", level=L),
       img(4, 3, (203, 938, 950, 1037), "option 3: A = nitrobenzene, B = 3-chloronitrobenzene, C = 3-chlorophenol", level=L),
       img(4, 3, (203, 1040, 950, 1110), "option 4: A = nitrobenzene, B = 3-chloronitrobenzene, C = 3-chloroaniline", level=L)),
  ["D"],
  p(img(4, 3, (170, 1148, 950, 1264), "benzene with conc. HNO3 and conc. H2SO4 (heat) gives nitrobenzene; Cl2 with anhydrous AlCl3 gives 3-chloronitrobenzene; Fe/HCl gives 3-chloroaniline", level=L)))

at(4)

q(5, "Hydrocarbons",
  p("Arrange the following conformational isomers of n-butane order of their increasing potential energy:",
    img(5, 4, (160, 178, 1000, 320), "four Newman projections of n-butane, I to IV in printed order: I has the two CH3 groups anti (one at the top and one at the bottom); II has the CH3 groups eclipsed; III has the CH3 groups gauche; IV is a partially eclipsed conformation", level=L)),
  opts(r"II \(\lt\) III \(\lt\) IV \(\lt\) I", r"I \(\lt\) III \(\lt\) IV \(\lt\) II", r"I \(\lt\) IV \(\lt\) III \(\lt\) II", r"II \(\lt\) IV \(\lt\) III \(\lt\) I"),
  ["B"],
  p(img(5, 4, (170, 385, 1000, 600), "Newman projections: fully eclipsed, anti, gauche and partially eclipsed conformations of n-butane", level=L),
    "The order of potential energy of the above conformations is: fully eclipsed > partially eclipsed > gauche > anti."),
  note="The Newman projections in the question are not numbered in the printed figure; I to IV are taken in the order drawn, left to right.")

q(6, "Thermodynamics",
  p("The incorrect expression among the following is:"),
  opts(r"\(\dfrac{\Delta G_{\text{system}}}{\Delta S_{\text{Total}}} = -T\) (at constant P)",
       r"For isothermal process \(w_{\text{reversible}} = -nRT \ln \dfrac{V_f}{V_i}\)",
       r"\(\ln K = \dfrac{\Delta H^\circ - T\Delta S^\circ}{RT}\)",
       r"\(K = e^{-\Delta G^\circ / RT}\)"),
  ["C"],
  p(r"\(\Delta G = \Delta G^\circ + RT \ln Q\); at equilibrium \(Q = K_{eq}\) and \(\Delta G = 0\).",
    r"\(\Delta G^\circ = -RT \ln K_{eq}\) and \(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"\(\Delta H^\circ - T\Delta S^\circ = -RT \ln K_{eq}\)",
    r"So, \(\ln K_{eq} = -\left(\dfrac{\Delta H^\circ - T\Delta S^\circ}{RT}\right) = \left(\dfrac{-\Delta H^\circ + T\Delta S^\circ}{RT}\right)\)"))

at(5)

q(7, "Biomolecules",
  p("Which of the following is NOT an example of fibrous protein?"),
  opts("Collagen", "Myosin", "Albumin", "Keratin"),
  ["C"],
  p("Albumin are fibrous proteins."),
  note="The source's solution says \"Albumin are fibrous proteins\" while its answer (Albumin is NOT fibrous) is the standard one (albumin is a globular protein); the answer key is kept.")

q(8, "Hydrogen",
  p("Which one of the following statements is incorrect?"),
  opts(r"Bond dissociation enthalpy of \(\mathrm{H_2}\) is highest among diatomic gaseous molecules which contain a single bond",
       r"Dihydrogen is produced on reacting zinc with HCl as well as \(\mathrm{NaOH_{(aq)}}\).",
       "At around 2000 K, the dissociation of dihydrogen into its atoms is nearly 8.1%.",
       r"Atomic hydrogen is produced when \(\mathrm{H_2}\) molecules at a high temperature are irradiated with UV radiation."),
  ["C"],
  p("The dissociation of dihydrogen into its atoms is only ~0.081% around 2000 K."))

q(9, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is:",
    img(9, 5, (240, 695, 625, 810), "1-chloro-2-methylcyclopentane treated with NaOH in C2H5OH gives the major product", level=L)),
  opts(img(9, 5, (205, 962, 335, 1105), "option 1: cyclopentane ring with CH3 on one carbon and OH on the carbon two positions away (3-methylcyclopentanol)", level=L),
       img(9, 5, (425, 962, 570, 1112), "option 2: cyclopentane ring with CH3 on one carbon and a carbon bearing both CH3 and OH next to it (1,2-dimethylcyclopentanol)", level=L),
       img(9, 5, (632, 985, 750, 1068), "option 3: 1-methylcyclopentene, a cyclopentene ring with CH3 on a double-bond carbon", level=L),
       img(9, 5, (845, 985, 965, 1085), "option 4: cyclopentadiene-type ring with CH3 on one carbon and OH on the adjacent double-bond carbon", level=L)),
  ["D"],
  p(img(9, 5, (170, 1140, 500, 1252), "1-chloro-2-methylcyclopentane with NaOH in C2H5OH gives the ring product with CH3 and OH drawn as in option 4", level=L)),
  status="NEEDS_REVIEW",
  key="Printed key: option 4",
  note="Please check options 3 and 4 against the original NTA paper. With alcoholic NaOH, 1-chloro-2-methylcyclopentane undergoes dehydrohalogenation, whose Saytzeff product is 1-methylcyclopentene (option 3); the source's option 4 and its solution show an enol (OH on a ring double-bond carbon), which cannot be the product. If the original option 4 is 3-methylcyclopentene, the key 4 would need stereochemistry not shown here; otherwise the answer should be option 3.")

at(6)

q(10, "Electrochemistry",
  p("Match List - I with List - II:",
    "<strong>List - I (Parameter)</strong>", "(a) Cell constant", "(b) Molar conductivity", "(c) Conductivity", "(d) Degree of dissociation of electrolyte",
    "<strong>List - II (Unit)</strong>", r"(i) \(\mathrm{S\ cm^2\ mol^{-1}}\)", "(ii) Dimensionless", r"(iii) \(\mathrm{m^{-1}}\)", r"(iv) \(\mathrm{\Omega^{-1}\ m^{-1}}\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)",
       "(a)-(i), (b)-(iv), (c)-(iii), (d)-(ii)", "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)"),
  ["A"],
  p(r"Cell constant \(= \dfrac{\ell}{A} = \mathrm{m^{-1}}\)",
    r"Conductivity \(\kappa = \dfrac{1}{\rho} = \dfrac{\ell}{RA} = \mathrm{\Omega^{-1}\ m^{-1}}\)",
    r"Molar conductivity \(\lambda_m = \dfrac{\kappa \times 1000}{\text{Molarity}} = \mathrm{cm^2\ mole^{-1}}\) (in S units, \(\mathrm{S\ cm^2\ mol^{-1}}\))",
    "Degree of dissociation = number of moles dissociated out of one mole (dimensionless)."),
  note="The Hindi version of the question prints (iv) as Omega^-1 mol^-1; the English version, Omega^-1 m^-1, is used.")

q(11, "Practical Chemistry",
  p("Match List - I with List - II:",
    "<strong>List - I (Metal Ion)</strong>", r"(a) \(\mathrm{Mn^{2+}}\)", r"(b) \(\mathrm{As^{3+}}\)", r"(c) \(\mathrm{Cu^{2+}}\)", r"(d) \(\mathrm{Al^{3+}}\)",
    "<strong>List - II (Group in Qualitative analysis)</strong>", "(i) Group - III", "(ii) Group - IIA", "(iii) Group - IV", "(iv) Group - IIB",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a)-(i), (b)-(iv), (c)-(ii), (d)-(iii)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)",
       "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)"),
  ["D"],
  p(r"IIA group cations: \(\mathrm{Hg^{2+}, Pb^{2+}, Bi^{3+}, Cu^{2+}, Cd^{2+}}\)",
    r"IIB group cations: \(\mathrm{As^{3+}, Sb^{3+}, Sn^{2+}, Sn^{4+}}\)",
    r"III<sup>rd</sup> group cations: \(\mathrm{Al^{3+}, Cr^{3+}, Fe^{3+}}\)",
    r"IV<sup>th</sup> group cations: \(\mathrm{Zn^{2+}, Mn^{2+}, Ni^{2+}, Co^{2+}}\)"))

q(12, "Haloalkanes and Haloarenes",
  p("For the following sequence of reactions, the correct products are:",
    img(12, 6, (240, 1250, 640, 1335), "benzene treated with 1. Br2/Fe/heat, 2. Mg/dry ether, 3. CH3OH to give the product", level=L)),
  opts(img(12, 7, (203, 125, 450, 215), "option 1: benzene plus Mg(OCH3)Br", level=L),
       img(12, 7, (633, 125, 885, 215), "option 2: bromobenzene plus Mg(Br)(OCH3)", level=L),
       img(12, 7, (203, 212, 450, 295), "option 3: toluene plus Mg(OH)Br", level=L),
       img(12, 7, (634, 210, 885, 292), "option 4: anisole (methoxybenzene) plus HMgBr", level=L)),
  ["A"],
  p(img(12, 7, (170, 319, 965, 405), "benzene with Br2/Fe gives bromobenzene; Mg in dry ether gives phenylmagnesium bromide; reaction with an alcohol gives benzene plus Mg(OR)Br (as drawn in the source, with OCH3)", level=L)),
  note="The source's solution step shows C2H5OH although the question uses CH3OH; the products as drawn, benzene and Mg(OCH3)Br, are consistent with option 1.")

at(7)

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p("For the reaction given below:",
    img(13, 7, (540, 470, 665, 619), "4-hydroxymethylbenzaldehyde: a benzene ring with CHO at the top and CH2OH at the bottom", level=L),
    "The compound which is not formed as a product in the reaction is a:"),
  opts("diol", "dicarboxylic acid", "compound with both alcohol and acid functional groups", "monocarboxylic acid"),
  ["B"],
  p(img(13, 7, (170, 898, 600, 1025), "the aldehyde with NaOH in CH3OH (Cannizzaro reaction) gives the diol 1,4-bis(hydroxymethyl)benzene and 4-hydroxymethylbenzoic acid", level=L)),
  note="The source figure for the question shows only the reactant; the reagent (NaOH) appears in the solution.")

q(14, "Redox Reactions",
  p("In which one of the following sets all species show disproportionation reaction?"),
  opts(r"\(\mathrm{ClO_2^-}\), \(\mathrm{MnO_4^-}\) and \(\mathrm{Cr_2O_7^{2-}}\)",
       r"\(\mathrm{MnO_4^-}\), \(\mathrm{ClO_2^-}\) and \(\mathrm{Mn^{3+}}\)",
       r"\(\mathrm{ClO_4^-}\), \(\mathrm{MnO_4^-}\) and \(\mathrm{ClO_2^-}\)",
       r"\(\mathrm{Cr_2O_7^{2-}}\), \(\mathrm{MnO_4^-}\), \(\mathrm{ClO_2^-}\) and \(\mathrm{Cl_2}\)"),
  ["A", "B", "C", "D"],
  p("Disproportionation reactions are a special type of redox reactions. One of the reactants in a disproportionation reaction always contains <strong>an element that can exist in at least three oxidation states.</strong> The element of reacting species is in intermediate oxidation state and simultaneously gets oxidised and reduced.",
    r"Note: NTA answer is (2), but Reso ans. is (Bonus).",
    r"\(\mathrm{MnO_4^-}\) do not shows disproportionation reaction."),
  status="BONUS",
  key="NTA key: option 2; Resonance: Bonus",
  note="MnO4- has Mn in its highest oxidation state (+7) and cannot disproportionate, yet it is in every option (as are Cr2O7^2- and ClO4- in some), so no option has all species disproportionating; the question is a bonus.")

at(8)

q(15, "The s-Block Elements",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A): Lithium salts are hydrated.",
    "Reason (R): Lithium has higher polarising power than other alkali metal group members.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(r"<strong>(A)</strong> is not correct but (R) is correct.", r"<strong>(A)</strong> is correct but (R) is not correct.",
       r"Both <strong>(A)</strong> and (R) are correct but (R) is NOT the correct explanation of <strong>(A)</strong>.",
       r"Both <strong>(A)</strong> and (R) are correct and (R) is the correct explanation of <strong>(A)</strong>."),
  ["C"],
  p(r"Li salts are hydrated. Ex: \(\mathrm{LiCl \cdot 6H_2O}\)",
    r"Polarization power \(\mathrm{Li^+ > Na^+ > K^+ > Rb^+ > Cs^+}\)"))

q(16, "Environmental Chemistry",
  p("The deposition of X and Y on ground surfaces is referred as wet and dry depositions, respectively. X and Y are:"),
  opts(r"X = \(\mathrm{SO_2}\); Y = Ammonium salts", r"X = Ammonium salts; Y = \(\mathrm{SO_2}\)",
       r"X = Ammonium salts; Y = \(\mathrm{CO_2}\)", r"X = \(\mathrm{CO_2}\); Y = \(\mathrm{SO_2}\)"),
  ["B"],
  p("Ammonium salt in rain drop result in wet deposition. Oxides of nitrogen and sulphur settle down on ground as dry deposition."))

q(17, "The p-Block Elements",
  p(r"Which one of the following correctly represents the order of stability of oxides \(\mathrm{X_2O}\); (X = halogen)?"),
  opts(r"Br \(\gt\) I \(\gt\) Cl", r"I \(\gt\) Cl \(\gt\) Br", r"Br \(\gt\) Cl \(\gt\) I", r"Cl \(\gt\) I \(\gt\) Br"),
  ["B"],
  p("Iodine oxygen bond is stable due to the greater polarity of bond and stability of chlorine oxygen bond is due to multiple bond formation with orbital of chlorine atom, Br lacks both characteristics so, the stability order of oxide is given as I > Cl > Br."))

q(18, "The p-Block Elements",
  p("The number of S=O bonds present in sulphurous acid, peroxodisulphuric acid and pyrosulphuric acid, respectively are"),
  opts("2, 3 and 4", "2, 4 and 3", "1, 4 and 3", "1, 4 and 4"),
  ["D"],
  p(img(18, 9, (180, 148, 757, 865), "table of S=O bonds: pyrosulphuric acid H2S2O7 has 4, peroxodisulphuric acid H2S2O8 has 4, sulphurous acid H2SO3 has 1", level=L)))

at(9)

q(19, "Polymers",
  p("Which among the following is not a polyester?"),
  opts("Novolac", "Dacron", "PHBV", "Glyptal"),
  ["A"],
  p("Dacron, PHBV and Glyptal are polyesters."))

q(20, "Coordination Compounds",
  p(r"Spin only magnetic moment in BM of \(\mathrm{[Fe(CO)_4(C_2O_4)]^+}\) is:"),
  opts("1.73", "0", "1", "5.92"),
  ["A"],
  p(r"In \(\mathrm{[Fe(CO)_4(C_2O_4)]^+}\) the oxidation number of Fe is +3.",
    r"\(\mathrm{_{26}Fe^{+3} = [Ar_{18}]\,3d^5\,4s^0}\)",
    r"CO is a strong field ligand, so pairing is present: \(\mathrm{Fe^{+3} = t_{2g}^{2,2,1}\,e_g^{0,0}}\)",
    "Number of unpaired electrons = 1",
    r"So magnetic moment \(\mu = \sqrt{n(n+2)}\) B.M. \(= \sqrt{1(1+2)} = \sqrt{3} = 1.73\) B.M."))

at(10)

q(21, "Some Basic Concepts of Chemistry",
  p(r"Sodium oxide reacts with water to produce sodium hydroxide. 200 g of sodium oxide is dissolved in 500 mL of water. Neglecting the change in volume, the concentration of the resulting NaOH solution is _______ \(\times 10^{-1}\) M. (Nearest integer)",
    "[Atomic mass: Na = 23.0, O = 16.0, H = 1.0]"),
  [],
  {"value": 129, "tolerance": 0},
  p(r"\(\mathrm{Na_2O + H_2O \rightarrow 2NaOH}\)",
    r"According to reaction \(\dfrac{200}{62}\) mole of \(\mathrm{Na_2O}\) gives \(\dfrac{400}{62}\) mole of NaOH",
    r"So molarity of NaOH solution is \(= \dfrac{n_{\text{NaOH}}}{V_{ml}} \times 1000 = \dfrac{400}{62} \times \dfrac{1000}{500} = \dfrac{800}{62} = 12.9\ \mathrm{M} = 129 \times 10^{-1}\ \mathrm{M}\)"),
  key="Verified on review (printed key: 13, the value in M)",
  note="The question asks for the answer in units of 10^-1 M. 200/62 mol Na2O gives 400/62 mol NaOH in 0.5 L, 12.9 M = 129 x 10^-1 M, so the answer is 129; the printed 13 is the value in M. The last line of the solution has been corrected.")

q(22, "The Solid State",
  p(r"The empirical formula for a compound with a cubic close packed arrangement of anions and with cations occupying all the octahedral sites is \(\mathrm{A_xB}\). The value of x is _______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"In \(\mathrm{A_xB}\):", "Effective number of B atoms = 4 (in CCP)", "Effective number of A atoms = 4 (all O.V.)",
    r"So formula of the compound = \(\mathrm{A_4B_4} = \mathrm{AB}\)", "So x = 1"))

q(23, "Structure of Atom",
  p(r"The value of magnetic quantum number of the outermost electron of \(\mathrm{Zn^+}\) ion is _______. (Nearest integer)"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{Zn^+ = [Ar]_{18}\,3d^{10}\,4s^1}\)", r"For the last electron: \(n = 4,\ \ell = 0,\ m = 0,\ s = \pm\tfrac{1}{2}\)", "Ans. 0"))

q(24, "General Principles and Processes of Isolation of Elements",
  p("In the electrolytic refining of blister copper, the total number of main impurities, from the following, removed as anode mud is",
    r"Pb, Sb, Se, Te, Ru, Ag, Au and Pt"),
  [],
  {"value": 6, "tolerance": 0},
  p("Impurities from the blister copper deposit as anode mud which contains <strong>antimony, selenium, tellurium, silver, gold and platinum</strong>."))

at(11)

q(25, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The transformation occurring in Duma's method is given below.",
    r"\(\mathrm{C_2H_7N + \left(2x + \dfrac{y}{2}\right)CuO \rightarrow xCO_2 + \dfrac{y}{2}H_2O + \dfrac{z}{2}N_2 + \left(2x + \dfrac{y}{2}\right)Cu}\)",
    "The value of y is _______. (Integer answer)"),
  [],
  {"value": 7, "tolerance": 0},
  None)

q(26, "Chemical Kinetics",
  p(r"For the reaction A \(\rightarrow\) B, the rate constant k (in \(\mathrm{s^{-1}}\)) is given by \(\log_{10} k = 20.35 - \dfrac{2.47 \times 10^3}{T}\).",
    r"The energy of activation in kJ \(\mathrm{mol^{-1}}\) is _______. (Nearest integer)",
    r"(Given: R = 8.314 J \(\mathrm{K^{-1}\ mol^{-1}}\))"),
  [],
  {"value": 47, "tolerance": 0},
  p(r"\(\log_{10} k = \log A - \dfrac{E_a}{2.303RT}\)",
    r"\(\log_{10} k = 20.35 - \dfrac{2.47 \times 10^3}{T}\)",
    r"\(\dfrac{E_a}{2.303R} = 2.47 \times 10^3\)",
    r"\(E_a = \dfrac{2.47 \times 10^3 \times 2.303 \times 8.314}{1000} = 47.29\) kJ/mole"))

q(27, "Chemical Bonding and Molecular Structure",
  p(r"According to molecular orbital theory, the number of unpaired electron(s) in \(\mathrm{O_2^{2-}}\) is"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{O_2^{-2}} = 18\,e^-\), there is no unpaired electron.",
    r"\((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\sigma 2p_z)^2 (\pi 2p_x^2 = \pi 2p_y^2) (\pi^* 2p_x^2 = \pi^* 2p_y^2)\ \sigma^* 2p_z^0\)"))

q(28, "Surface Chemistry",
  p(r"\(\mathrm{CH_4}\) is adsorbed on 1 g charcoal at 0\(^\circ\)C following the Freundlich adsorption isotherm. 10.0 mL of \(\mathrm{CH_4}\) is adsorbed at 100 mm of Hg, whereas 15.0 mL is adsorbed at 200 mm of Hg. The volume of \(\mathrm{CH_4}\) adsorbed at 300 mm of Hg is \(10^x\) mL. The value of x is _______ (Nearest integer) \(\times 10^{-2}\)",
    r"[Use \(\log_{10} 2 = 0.3010\), \(\log_{10} 3 = 0.4771\)]"),
  [],
  {"value": 128, "tolerance": 0},
  p(r"\(\dfrac{x}{m} = K p^{1/n}\)",
    r"\(\dfrac{10}{1} = K(100)^{1/n}\) ...(1)",
    r"\(\dfrac{15}{1} = K(200)^{1/n}\) ...(2)",
    r"\(\dfrac{V}{1} = K(300)^{1/n}\) ...(3)",
    r"Divide (2) by (1): \(\dfrac{15}{10} = 2^{1/n}\), so \(\log\left(\dfrac{3}{2}\right) = \dfrac{1}{n}\log 2\)",
    r"\(\dfrac{1}{n} = \dfrac{0.4771 - 0.3010}{0.3010} = 0.585\)",
    r"Divide (3) by (1): \(\dfrac{V}{10} = 3^{1/n}\), so \(\log\left(\dfrac{V}{10}\right) = \dfrac{1}{n}\log 3\)",
    r"\(\log\left(\dfrac{V}{10}\right) = 0.585 \times 0.4771 = 0.2791\)",
    r"\(\dfrac{V}{10} = 10^{0.2791}\), \(V = 10 \times 10^{0.2791} = 10^{1.2791} = 10^x\)",
    r"\(x = 1.2791 = 127.91 \times 10^{-2} \approx 128 \times 10^{-2}\)"))

at(12)

q(29, "Solutions",
  p(r"1.22 g of an organic acid is separately dissolved in 100 g of benzene (\(K_b = 2.6\ \mathrm{K\ kg\ mol^{-1}}\)) and 100 g of acetone (\(K_b = 1.7\ \mathrm{K\ kg\ mol^{-1}}\)). The acid is known to dimerize in benzene but remain as a monomer in acetone. The boiling point of the solution in acetone increases by 0.17\(^\circ\)C. The increase in boiling point of solution in benzene in \(^\circ\)C is \(x \times 10^{-2}\). The value of x is _______. (Nearest integer)",
    "[Atomic mass: C = 12.0, H = 1.0, O = 16.0]"),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(\Delta T_b = i \times k_b \times \text{molality}\); \(m = \dfrac{w_1}{GMM_1} \times \dfrac{1000}{w_2}\)",
    "For acetone solution:",
    r"\(0.17 = 1 \times 1.7 \times \dfrac{1.22}{GMM} \times \dfrac{1000}{100}\)",
    "GMM of substance = 122 gm/mol",
    "For benzene solution:",
    r"\(\Delta T_b = i \times k_b \times m = \dfrac{1}{2} \times 2.6 \times \dfrac{1.22}{122} \times \dfrac{1000}{100} = 0.13 = 13 \times 10^{-2}\)",
    "Ans. = 13"))

q(30, "Equilibrium",
  p(r"The pH of solution obtained by mixing 50 mL of 1 M HCl and 30 mL of 1 M NaOH is \(x \times 10^{-4}\). The value of x is _______. (Nearest integer)",
    "[log 2.5 = 0.3979]"),
  [],
  {"value": 6021, "tolerance": 0},
  p(r"Milli equivalents of HCl \((N_aV_a) = 50 \times 1 = 50\)",
    r"Milli equivalents of NaOH \((N_bV_b) = 30 \times 1 = 30\)",
    r"Since \(N_aV_a > N_bV_b\)",
    r"\([\mathrm{H^+}] = \dfrac{N_aV_a - N_bV_b}{V_a + V_b} = \dfrac{50 - 30}{80} = \dfrac{20}{80} = 0.25 = 2.5 \times 10^{-1}\)",
    r"\(\mathrm{pH} = -\log[\mathrm{H^+}] = -\log(2.5 \times 10^{-1}) = 1 - 0.3979 = 0.6021\)",
    r"\(\mathrm{pH} \times 10^4 = 0.6021 \times 10^4 = 6021\)"))

paper.save()
