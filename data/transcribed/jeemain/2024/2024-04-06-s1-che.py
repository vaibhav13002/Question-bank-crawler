"""6 Apr 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-06-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
PHENOL = "Alcohols, Phenols and Ethers"
DF = "The d- and f-Block Elements"

at(11)

q(31, GOC,
  p("Functional group present in sulphonic acid is :"),
  opts(r"\(\mathrm{SO_4H}\)", r"\(\mathrm{SO_3H}\)", r"\(\mathrm{-S(=O)-OH}\)", r"\(\mathrm{-SO_2}\)"),
  ["B"],
  p(img(31, 11, (185, 342, 300, 445),
        "Structure of the sulphonic acid group: sulfur doubly bonded to two oxygen atoms and singly bonded to OH, with a free bond on the left"),
    "Group present in sulphonic acids"))

q(32, BOND,
  p("Match List I with List II.",
    img(32, 11, (175, 527, 660, 715),
        "Table. LIST I (Molecule/Species): A. SO2Cl2, B. NO, C. NO2 negative ion, D. I3 negative ion. LIST II (Property/Shape): I. Paramagnetic, II. Diamagnetic, III. Tetrahedral, IV. Linear"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-IV, B-I, C-III, D-II", "A-III, B-I, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I"),
  ["B"],
  p(img(32, 11, (175, 898, 642, 1178),
        "Table of working. (A) SO2Cl2, sp3, tetrahedral, drawn with S double bonded to two O atoms and single bonded to two Cl atoms. (B) NO, paramagnetic. (C) NO2 negative ion, diamagnetic. (D) I3 negative ion, sp3d, linear, drawn with three iodine atoms in a line and three lone pairs on the central iodine")))

q(33, PHENOL,
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : Picric acid is 2, 4, 6-trinitrotoluene.",
    r"<strong>Statement II</strong> : Phenol-2, 4-disulphuric acid is treated with conc. \(\mathrm{HNO_3}\) to get picric acid.",
    "In the light of the above statement, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Statement I is incorrect but Statement II is correct.",
       "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.",
       "Both Statement I and Statement II are correct."),
  ["A"],
  p(img(33, 12, (185, 135, 400, 350),
        "Picric acid (2, 4, 6 - trinitrophenol): benzene ring with OH at the top and NO2 groups at the two meta positions and at the bottom (para) position"),
    img(33, 12, (185, 390, 520, 800),
        "Reaction scheme: phenol with conc. H2SO4 gives phenol-2,4-disulphonic acid (OH, with SO3H ortho and para to OH); this with conc. HNO3 gives picric acid, 2,4,6-trinitrophenol")))

at(12)

q(34, GOC,
  p(r"Which of the following is metamer of the given compound (X) ?",
    img(34, 12, (520, 865, 745, 960),
        "Compound (X): phenyl ring attached to NH, then C=O, then a cyclohexane ring (N-phenylcyclohexanecarboxamide)")),
  opts(img(34, 12, (220, 965, 470, 1050), "Phenyl-NH-C(=O)-phenyl (benzanilide)"),
       img(34, 12, (216, 1050, 485, 1118), "OHC attached to a benzene ring para to NH, with NH attached to a cyclohexane ring"),
       img(34, 12, (216, 1120, 455, 1195), "Cyclohexyl-NH-C(=O)-cyclohexyl"),
       img(34, 12, (218, 1205, 455, 1278), "Cyclohexyl-NH-C(=O)-phenyl")),
  ["D"],
  p(r"Metamer \(\Rightarrow\) Isomer having same molecular formula, same functional group but different alkyl/aryl groups on either side of functional group."))

at(13)

q(35, "Biomolecules",
  p("DNA molecule contains 4 bases whose structure are shown below. One of the structure is not correct, identify the incorrect base structure."),
  opts(img(35, 13, (220, 160, 420, 295), "Adenine, a fused two-ring purine with NH2 on the six-membered ring"),
       img(35, 13, (649, 175, 840, 320), "Thymine, a pyrimidine ring with CH3, two C=O groups and NH"),
       img(35, 13, (215, 325, 510, 465), "A fused two-ring purine-type structure with CH3, C=O and NH2 substituents"),
       img(35, 13, (645, 315, 800, 465), "Cytosine, a pyrimidine ring with NH2 and C=O")),
  ["C"],
  p(img(35, 13, (185, 495, 520, 900),
        "Structures of the DNA bases: adenine (fused purine with NH2), thymine (pyrimidine with CH3 and two C=O), cytosine (pyrimidine with NH2 and C=O)"),
    "Are bases of DNA molecule. As DNA contain four bases, which are adenine, guanine, cytosine and thymine."))

q(36, BOND,
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong> :",
    img(36, 13, (175, 985, 620, 1155),
        "Table. LIST-I (Hybridization): A. sp3, B. dsp2, C. sp3d, D. sp3d2. LIST-II (Orientation in Space): I. Trigonal bipyramidal, II. Octahedral, III. Tetrahedral, IV. Square planar"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-III, B-I, C-IV, D-II", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II"),
  ["D"],
  p(r"\(\mathrm{sp^3}\) \(\rightarrow\) Tetrahedral",
    r"\(\mathrm{dsp^2}\) \(\rightarrow\) Square planar",
    r"\(\mathrm{sp^3d}\) \(\rightarrow\) Trigonal Bipyramidal",
    r"\(\mathrm{sp^3d^2}\) \(\rightarrow\) Octahedral"))

at(14)

q(37, "The p-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Gallium is used in the manufacturing of thermometers.",
    "<strong>Statement II :</strong> A thermometer containing gallium is useful for measuring the freezing point (256 K) of brine solution.",
    "In the light of the above statement, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false.",
       "Statement I is false but Statement II is true.",
       "Both Statement I and Statement II are true.",
       "Statement I is true but Statement II is false."),
  ["D"],
  p("<strong>Statement - I</strong> \\(\\Rightarrow\\) Correct",
    "<strong>Statement - II</strong> \\(\\Rightarrow\\) False",
    "Ga is used to measure high temperature"))

q(38, GOC,
  p("Which of the following statements are correct ?",
    "A. Glycerol is purified by vacuum distillation because it decomposes at its normal boiling point.",
    "B. Aniline can be purified by steam distillation as aniline is miscible in water.",
    "C. Ethanol can be separated from ethanol water mixture by azeotropic distillation because it forms azeotrope.",
    "D. An organic compound is pure, if mixed M.P. is remained same.",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("A, B, C only", "A, C, D only", "B, C, D only", "A, B, D only"),
  ["B"],
  p("Option (B) is incorrect because aniline is immisible in water."))

q(39, BOND,
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>:",
    img(39, 14, (175, 700, 595, 872),
        "Table. LIST-I (Compound/Species): A. SF4, B. BrF3, C. BrO3 negative ion, D. NH4 positive ion. LIST-II (Shape/Geometry): I. Tetrahedral, II. Pyramidal, III. See saw, IV. Bent T-shape"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-II, B-IV, C-III, D-I", "A-III, B-II, C-IV, D-I"),
  ["B"],
  p(img(39, 14, (175, 1000, 772, 1413),
        "Table of working. (A) SF4, sp3d hybridisation, S with four bonds to F and one lone pair, see saw. (B) BrF3, sp3d hybridisation, Br bonded to three F with two lone pairs, Bent T-Shape. (C) BrO3 negative ion, sp3 hybridisation, Br with one lone pair and three oxygens, Pyramidal. (D) NH4 positive ion, sp3 hybridisation, N with four H, Tetrahedral")))

at(15)

q(40, PHENOL,
  p("In Reimer-Tiemann reaction, phenol is converted into salicyladehyde through an intermediate. The structure of intermediate is _____."),
  opts(img(40, 15, (215, 157, 345, 275), "Benzene ring with O negative Na positive and CH3 on adjacent carbons", level=225),
       img(40, 15, (436, 165, 565, 275), "Benzene ring with OH and CHCl2 on adjacent carbons"),
       img(40, 15, (652, 150, 775, 275), "Benzene ring with O negative Na positive and CHO on adjacent carbons"),
       img(40, 15, (860, 150, 995, 275), "Benzene ring with O negative Na positive and CHCl2 on adjacent carbons")),
  ["D"],
  p(img(40, 15, (185, 293, 530, 590),
        "Reaction scheme: phenol with CHCl3 + aq NaOH gives the intermediate, sodium phenoxide with CHCl2 ortho to O negative Na positive; with NaOH this gives sodium salicylaldehyde (O negative Na positive and CHO ortho); with H positive this gives salicylaldehyde (OH and CHO ortho)")))

q(41, "The Solid State",
  p("Which of the following material is not a semiconductor."),
  opts("Germanium", "Graphite", "Silicon", "Copper oxide"),
  ["B"],
  p("Graphite is conductor"))

q(42, "Coordination Compounds",
  p("Consider the following complexes.",
    r"\(\mathrm{[CoCl(NH_3)_5]^{2+}}\) (A), \(\mathrm{[Co(CN)_6]^{3-}}\) (B), \(\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}\) (C), \(\mathrm{[Cu(H_2O)_4]^{2+}}\) (D)",
    "The correct order of A, B, C and D in terms of wavenumber of light absorbed is :"),
  opts(r"\(\mathrm{C \lt D \lt A \lt B}\)", r"\(\mathrm{D \lt A \lt C \lt B}\)",
       r"\(\mathrm{A \lt C \lt B \lt D}\)", r"\(\mathrm{B \lt C \lt A \lt D}\)"),
  ["B"],
  p(r"As ligand field increases, light of more energy is absorbed",
    r"Energy \(\propto\) wave number \((\bar{\nu})\)"))

q(43, "Practical Chemistry",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>:",
    img(43, 15, (175, 1043, 738, 1212),
        "Table. LIST-I (Precipitating reagent and conditions): A. NH4Cl + NH4OH, B. NH4OH + Na2CO3, C. NH4OH + NH4Cl + H2S gas, D. dilute HCl. LIST-II (Cation): I. Mn2+, II. Pb2+, III. Al3+, IV. Sr2+"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-IV, B-III, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I"),
  ["C"],
  p("Theory based question"))

at(16)

q(44, "Classification of Elements and Periodicity in Properties",
  p("The electron affinity value are negative for :",
    r"A. \(\mathrm{Be \rightarrow Be^-}\)",
    r"B. \(\mathrm{N \rightarrow N^-}\)",
    r"C. \(\mathrm{O \rightarrow O^{2-}}\)",
    r"D. \(\mathrm{Na \rightarrow Na^-}\)",
    r"E. \(\mathrm{Al \rightarrow Al^-}\)",
    "Choose the most appropriate answer from the options given below :"),
  opts("D and E only", "A, B, D and E only", "A and D only", "A, B and C only"),
  ["D"],
  p(r"(A) \(\mathrm{Be + e^- \rightarrow Be^-}\), E.A = \(-\)ive",
    r"(B) \(\mathrm{N + e^- \rightarrow N^-}\), E.A = \(-\)ive",
    r"(C) \(\mathrm{O + e^- \rightarrow O^-}\); \(\mathrm{O^- + e^- \rightarrow O^{2-}}\), E.A = \(-\)ive",
    r"(D) \(\mathrm{Na + e^- \rightarrow Na^-}\), E.A = \(+\)ive",
    r"(E) \(\mathrm{Al + e^- \rightarrow Al^-}\), E.A = \(+\)ive",
    "Answer is A, B and C only"))

q(45, DF,
  p("The number of element from the following that do not belong to lanthanoids is :",
    "Eu, Cm, Er, Tb, Yb and Lu"),
  opts("3", "4", "1", "5"),
  ["C"],
  p("Cm is Actinide"))

q(46, "Solutions",
  p(r"The density of 'x' M solution ('x' molar) of NaOH is 1.12 g \(\mathrm{mL^{-1}}\), while in molality, the concentration of the solution is 3 m (3 molal). Then x is",
    "(Given : Molar mass of NaOH is 40 g/mol)"),
  opts("3.5", "3.0", "3.8", "2.8"),
  ["B"],
  p(r"\[\text{Molality} = \frac{1000 \times M}{1000 \times d - M \times (M_w)_{\text{solute}}}\]",
    r"\[3 = \frac{1000 \times x}{1000 \times 1.12 - (x \times 40)}\]",
    r"\[x = 3\]"))

q(47, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which among the following aldehydes is most reactive towards nucleophilic addition reaction?"),
  opts(img(47, 16, (215, 975, 335, 1045), "Formaldehyde, H-C(=O)-H"),
       img(47, 16, (434, 975, 560, 1045), "Propanal, C2H5-C(=O)-H"),
       img(47, 16, (651, 975, 765, 1045), "Acetaldehyde, CH3-C(=O)-H"),
       img(47, 16, (860, 975, 1000, 1045), "Butanal, C3H7-C(=O)-H")),
  ["A"],
  p(img(47, 16, (185, 1065, 290, 1130), "Formaldehyde, H-C(=O)-H"),
    "has low steric hindrance at carbonyl carbon and high partial postitive charge at carbonyl carbon."))

q(48, "Equilibrium",
  p(r"If equal number of \(\mathrm{H_2}\), \(\mathrm{I_2}\) and HI molecules are present at equilibrium for the reaction",
    r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\), the \(K_P\) for the process is \(x \times 10^{-1}\), x = ______.",
    r"[Given : R = 0.082 L atm \(\mathrm{K^{-1}\ mol^{-1}}\)]"),
  opts("2", "1", "10", "0.01"),
  ["C"],
  p(r"\(\Delta n_g = 0\)",
    r"\[K_P = \frac{(n_{HI})^2}{n_{H_2} n_{I_2}}\left(\frac{P_T}{n_T}\right)^{\Delta n_g}\]",
    r"\(n_{HI} = n_{H_2} = n_{I_2}\)",
    r"So \(K_P = 1\)",
    r"\(1 = x \times 10^{-1}\)",
    r"\(x = 10\)"))

at(17)

q(49, "Chemistry in Everyday Life",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong> :",
    img(49, 17, (190, 135, 690, 265),
        "Table. List-I (Compound): A. Iodoform, B. Carbon tetrachloride, C. CFC, D. DDT. List-II (Uses): I. Fire extinguisher, II. Insecticide, III. Antiseptic, IV. Refrigerants"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-I, B-II, C-III, D-IV", "A-III, B-II, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III"),
  ["C"],
  p("Iodoform \\(-\\) Antiseptic",
    r"\(\mathrm{CCl_4}\) \(-\) Fire extinguisher",
    "CFC \\(-\\) Refrigerants",
    "DDT \\(=\\) Insecticide"))

q(50, "Electrochemistry",
  p("A conductivity cell with two electrodes (dark side) are half filled with infinitely dilute aqueous solution of a weak electrolyte. If volume is doubled by adding more water at constant temperature, the molar conductivity of the cell will \\(-\\)",
    img(50, 17, (520, 540, 715, 715),
        "Conductivity cell drawn as a cube of side 1 cm, with the left face shaded as the positive (+) electrode and the right face shaded as the negative (-) electrode, each wired with a coil at the top; all edges labelled 1 cm")),
  opts("increase sharply", "remain same or can not be measured accurately", "decrease sharply", "depend upon type of electrolyte"),
  ["B"],
  p("Solution is already infinitely dilute, hence no change in molar conductivity upon addition of water"))

q(51, "Solutions",
  p(r"Consider the dissociation of the weak acid HX as given below",
    r"\(\mathrm{HX(aq) \rightleftharpoons H^+(aq) + X^-(aq)}\), \(K_a = 1.2 \times 10^{-5}\)",
    r"[\(K_a\) : dissociation constant]",
    r"The osmotic pressure of 0.03 M aqueous solution of HX at 300 K is _____ \(\times 10^{-2}\) bar (nearest integer).",
    r"[Given : R = 0.083 L bar \(\mathrm{Mol^{-1}\ K^{-1}}\)]"),
  [],
  {"value": 76, "tolerance": 0},
  p(r"\(\mathrm{HX \rightleftharpoons H^+ + X^-}\)",
    r"t = 0: 0.03 M, 0, 0",
    r"t = eq: \(0.03 - c\alpha\), \(\alpha\), \(\alpha\)",
    r"\[\alpha = \sqrt{\frac{K_a}{C}} = \sqrt{\frac{1.2 \times 10^{-5}}{0.03}} = 2 \times 10^{-2} = 0.02\]",
    r"\(i = 1 + (n-1)\alpha = 1 + (2-1)\alpha = 1 + 0.02 = 1.02\)",
    r"\(\pi = iCRT\)",
    r"\(\pi = 1.02 \times 0.03 \times 0.083 \times 300\)",
    r"\(\pi = 0.76194\)",
    r"\(\pi = 76.194 \times 10^{-2}\)",
    r"\(\pi = 76 \times 10^{-2}\) [nearest integer]"))

at(18)

q(52, DF,
  p(r"The difference in the 'spin-only' magnetic moment values of \(\mathrm{KMnO_4}\) and the manganese product formed during titration of \(\mathrm{KMnO_4}\) against oxalic acid in acidic medium is _____ BM. (nearest integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Spin only magnetic moment of Mn in \(\mathrm{KMnO_4}\) = 0",
    r"Spin only value of manganese product formed during titration of \(\mathrm{KMnO_4}\) against oxalic acid in acidic medium is = 6"))

q(53, "Chemical Kinetics",
  p("Time required for 99.9% completion of a first order reaction is ____ time the required for completion of 90% reaction. (nearest interger)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\[K = \frac{1}{t_{99.9\%}}\ln\left(\frac{100}{0.1}\right) = \frac{1}{t_{90\%}}\ln\left(\frac{100}{10}\right)\]",
    r"\[t_{99.9\%} = t_{90\%}\,\frac{\ln(10^3)}{\ln 10}\]",
    r"\[t_{99.9\%} = t_{90\%} \times 3\]"))

q(54, BOND,
  p(r"Number of molecules from the following which can exhibit hydrogen bonding is _____.(nearest interger)",
    r"\(\mathrm{CH_3OH}\), \(\mathrm{H_2O}\), \(\mathrm{C_2H_6}\), \(\mathrm{C_6H_6}\), "
    + img(54, 18, (413, 565, 512, 640),
          "Benzene ring with an NO2 group and an OH group on adjacent carbons (2-nitrophenol)")
    + r", HF, \(\mathrm{NH_3}\)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{CH_3OH}\), \(\mathrm{H_2O}\), "
    + img(54, 18, (312, 660, 425, 745),
          "Benzene ring with an NO2 group and an OH group on adjacent carbons (2-nitrophenol)")
    + r", HF, \(\mathrm{NH_3}\)",
    "Can show H-bonding."))

q(55, "Amines",
  p("9.3 g of pure aniline upon diazotization followed by coupling with phenol gives an orange dye. The mass of orange dye produced (assume 100% yield/conversion) is _____ g. (nearest interger)"),
  [],
  {"value": 20, "tolerance": 0},
  p(img(55, 18, (185, 890, 490, 1240),
        "Reaction scheme: aniline with NaNO2 + HCl at T below 5 degrees C gives benzenediazonium chloride; coupling with phenol gives the orange dye, 4-hydroxyazobenzene (a phenol ring with OH para to N=N joined to a phenyl ring)"),
    "Reaction suggests that 1 mole of aniline give 1 mole of orange dye.",
    r"So \((\mathrm{mol})_{\text{aniline}} = (\mathrm{mole})_{\text{orange dye}}\)",
    r"\[\frac{9.3\ \mathrm{g}}{93\ \mathrm{g\ mol^{-1}}} = \frac{\text{mass of orange dye}}{199\ \mathrm{g\ mol^{-1}}}\]",
    r"mass of orange dye = 19.9 g \(\approx\) 20 g"),
  note="The solution uses 199 g/mol for the orange dye (C12H10N2O is 198 g/mol); the answer 20 is unchanged."
  )

at(19)

q(56, "Hydrocarbons",
  p(r"The major product of the following reaction is P.",
    r"\(\mathrm{CH_3C{\equiv}C{-}CH_3}\) \(\xrightarrow[\text{(ii) dil.KMnO}_4,\ 273\,\text{K}]{\text{(i) Na/liq. NH}_3}\) 'P'",
    "Number of oxygen atoms present in product 'P' is _____(nearest interger)."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(56, 19, (185, 275, 675, 545),
        "Reaction scheme: but-2-yne with Na/liq. NH3 gives trans-but-2-ene (CH3 and H on opposite sides of C=C); with dil. KMnO4 this gives CH3-CH(OH)-CH(OH)-CH3, product P")))

q(57, "Structure of Atom",
  p(r"Frequency of the de-Broglie wave of election in Bohr's first orbit of hydrogen atom is _____ \(\times 10^{13}\) Hz. (nearest interger)",
    r"[Given : \(R_H\) (Rydberg constant) = \(2.18 \times 10^{-18}\) J. \(h\) (plank constant) = \(6.6 \times 10^{-34}\) J.s.]"),
  [],
  {"value": 661, "tolerance": 0},
  p(r"\[\lambda = \frac{h}{mv}\]",
    r"\[\lambda = \frac{hv}{mv^2}\]",
    r"\[\frac{mv^2}{h} = \frac{v}{\lambda} = \nu\ \text{(frequency)}\]",
    r"Given \(\frac{1}{2}mv^2 = 2.18 \times 10^{-18}\) J",
    r"\(h = 6.6 \times 10^{-34}\)",
    r"\[\nu = \frac{4.36 \times 10^{-18}}{6.6 \times 10^{-34}} = 660.60 \times 10^{13}\ \text{Hz} \approx 661 \times 10^{13}\ \text{Hz}\]"))

q(58, "Hydrocarbons",
  p("The major products from the following reaction sequence are product A and product B.",
    img(58, 19, (185, 983, 700, 1050),
        "Reaction sequence starting from cyclohexene. Right arrow: (i) Br2, (ii) propargyl alkoxide (HC triple bond C-CH2-O negative Na positive, 1.0 eq.) gives A. Left arrow: (i) Br2, (ii) alc. KOH (3 eq.) gives B"),
    r"The total sum of \(\pi\) electrons in product A and product B are ______(nearest interger)"),
  [],
  {"value": 8, "tolerance": 0},
  p(img(58, 19, (185, 1125, 460, 1410),
        "Working. Cyclohexene with Br2 gives 1,2-dibromocyclohexane; with HC triple bond C-CH2-O negative Na positive this gives (A), 2-bromocyclohexyl propargyl ether (ring carrying Br and O-CH2-C triple bond CH). Separately 1,2-dibromocyclohexane with alc KOH (3 eq) gives (B), drawn as benzene"),
    "A (2-bromocyclohexyl propargyl ether) has one C≡C: 4 π electrons.",
    "B is cyclohexa-1,3-diene (double dehydrobromination of 1,2-dibromocyclohexane), with two C=C: 4 π electrons.",
    "Total = 4 + 4 = 8"),
  key="Verified on review (printed key: 8)",
  note="The answer 8 is right: A has one C≡C (4 π electrons) and B, from double dehydrobromination with alc. KOH, is cyclohexa-1,3-diene (4 π electrons), not benzene as the solution sketch suggests. Text lines added after the sketch to say so.")

at(20)

q(59, DF,
  p(r"Among CrO, \(\mathrm{Cr_2O_3}\) and \(\mathrm{CrO_3}\), the sum of spin-only magnetic moment values of basic and amphoteric oxides is ______ \(\times 10^{-2}\) BM (nearest integer).",
    "(Given atomic number of Cr is 24)"),
  [],
  {"value": 877, "tolerance": 0},
  p("CrO Basic oxide",
    r"\(\mathrm{Cr_2O_3}\) Amphoteric oxide",
    r"In CrO, Cr exist as \(\mathrm{Cr^{+2}}\) and have \(\mu\) only = 4.90",
    r"In \(\mathrm{Cr_2O_3}\), Cr exist as \(\mathrm{Cr^{+3}}\) and have \(\mu\) only = 3.87",
    "Sum of spin only magnetic moment",
    r"= 4.90 + 3.87 = 8.77",
    r"\(\mu_{\text{only}} = 8.77 \times 10^{-2} = 877\)"))

q(60, "Thermodynamics",
  p(r"An ideal gas, \(\bar{C}_v = \frac{5}{2}R\), is expanded adiabatically against a constant pressure of 1 atm until it doubles in volume. If the initial temperature and pressure is 298K and 5 atm, respectively then the final temperature is _____K (nearest integer).",
    r"[\(\bar{C}_v\) is the molar heat capacity at constant volume]"),
  [],
  {"value": 274, "tolerance": 0},
  p(r"\(\Delta U = q + w\) (q = 0)",
    r"\(nC_V\Delta T = -P_{ext}(V_2 - V_1)\)",
    r"\(V_2 = 2V_1\)",
    r"\[\frac{nRT_2}{P_2} = \frac{2nRT_1}{P_1}\]",
    r"\(P_1 = 5,\ T_1 = 298\)",
    r"\[P_2 = \frac{5T_2}{2 \times 298}\]",
    r"\[n\frac{5}{2}R(T_2 - T_1) = -1\left(\frac{nRT_2}{P_2} - \frac{nRT_1}{P_1}\right)\]",
    r"Put \(T_1 = 298\)",
    r"and \(P_2 = \frac{5T_2}{2 \times 298}\)",
    r"Solve and we get \(T_2 = 274.16\) K",
    r"\(T_2 \approx 274\) K"))

paper.save()
