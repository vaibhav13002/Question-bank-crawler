"""AIPMT (CBSE PMT) 2006 Preliminary, Chemistry (Q51 - Q100 as printed), from the easybiologyclass solved paper (answers only, no worked solutions)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2006-cpre-che")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(51, "Thermodynamics",
  p(r"Identify the correct statement for change of Gibbs energy for a system (\(\Delta G_{system}\)) at constant temperature and pressure :"),
  opts(r"If \(\Delta G_{system} > 0\), the process is spontaneous",
       r"If \(\Delta G_{system} = 0\), the system has attained equilibrium",
       r"If \(\Delta G_{system} = 0\), the system is still moving in a particular direction",
       r"If \(\Delta G_{system} < 0\), the process is not spontaneous"),
  ["B"], None)

at(11)

q(52, "Solutions",
  p(r"A solution containing 10 g per dm\(^3\) of urea (molecular mass = 60 g mol\(^{-1}\)) is isotonic with a 5% solution of a non-volatile solute. The molecular mass of this non-volatile solute is :"),
  opts(r"200 g mol\(^{-1}\)", r"300 g mol\(^{-1}\)", r"400 g mol\(^{-1}\)", r"500 g mol\(^{-1}\)"),
  ["B"], None)

q(53, "Chemical Kinetics",
  p(r"A plot of \(\log x/m\) versus \(\log p\) for the adsorption of a gas on a solid gives a straight line with slope equal to :",),
  opts(r"\(-\log k\)", r"\(n\)", r"\(1/n\)", r"\(\log k\)"),
  ["C"], None,
  note="Syllabus: Surface Chemistry (not in the NEET 2026 syllabus)")

q(54, "Thermodynamics",
  p(r"Assume each reaction is carried out in an open container. For which reaction will \(\Delta H = \Delta E\) ?"),
  opts(r"\(\mathrm{H_2(g) + Br_2(g) \rightarrow 2HBr(g)}\)",
       r"\(\mathrm{C(s) + 2H_2O(g) \rightarrow 2H_2(g) + CO_2(g)}\)",
       r"\(\mathrm{PCl_5(g) \rightarrow PCl_3(g) + Cl_2(g)}\)",
       r"\(\mathrm{2CO(g) + O_2(g) \rightarrow 2CO_2(g)}\)"),
  ["A"], None)

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In a set of reactions propionic acid yielded a compound D.",
    r"\(\mathrm{CH_3CH_2COOH \xrightarrow{SOCl_2} B \xrightarrow{NH_3} C \xrightarrow[Br_2]{KOH} D}\)",
    "The structure of D would be :"),
  opts(r"\(\mathrm{CH_3CH_2CH_2NH_2}\)", r"\(\mathrm{CH_3CH_2CONH_2}\)",
       r"\(\mathrm{CH_3CH_2NHCH_3}\)", r"\(\mathrm{CH_3CH_2NH_2}\)"),
  ["D"], None)

q(56, "Biomolecules",
  p(r"During the process of digestion, the proteins present in food materials are hydrolysed to amino acids. The two enzymes involved in the process",
    r"Process \(\xrightarrow{\text{Enzyme (A)}}\) Polypeptides \(\xrightarrow{\text{Enzyme (B)}}\) Amino acids, are respectively :"),
  opts("amylase and maltase", "diastase and lipase", "pepsin and trypsin", "invertase and zymase"),
  ["C"], None)

at(12)

q(57, "Biomolecules",
  p("The human body does not produce :"),
  opts("DNA", "vitamins", "hormones", "enzymes"),
  ["B"], None)

q(58, "Chemical Bonding and Molecular Structure",
  p(r"CsBr crystallises in a body centred cubic lattice. The unit cell length is 436.6 pm. Given that the atomic mass of Cs = 133 and that of Br = 80 amu and Avogadro number being \(6.02 \times 10^{23}\) mol\(^{-1}\), the density of CsBr is :"),
  opts(r"42.5 g/cm\(^3\)", r"2.25 g/cm\(^3\)", r"0.225 g/cm\(^3\)", r"4.25 g/cm\(^3\)"),
  ["D"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus). The printed key (4.25 g/cm3) treats the cell as one CsBr formula unit (CsCl-type cell, Z = 1): d = 213 / (6.02e23 x (436.6e-10)^3) = 4.25.")

q(59, "The d- and f-Block Elements",
  p("More number of oxidation states are exhibited by the actinoids than by the lanthanoids. The main reason for this is :"),
  opts(r"more energy difference between 5f and 6d orbitals than that between 4f and 5d orbitals",
       r"lesser energy difference between 5f and 6d orbitals than that between 4f and 5d orbitals",
       "greater metallic character of the lanthanoids than that of the corresponding actinoids",
       "more active nature of the actinoids"),
  ["B"], None)

q(60, "Structure of Atom",
  p(r"Given : The mass of electron is \(9.11 \times 10^{-31}\) kg, Planck constant is \(6.626 \times 10^{-34}\) Js, the uncertainty involved in the measurement of velocity within a distance of 0.1 Å is :"),
  opts(r"\(5.79 \times 10^{6}\) ms\(^{-1}\)", r"\(5.79 \times 10^{7}\) ms\(^{-1}\)",
       r"\(5.79 \times 10^{8}\) ms\(^{-1}\)", r"\(5.79 \times 10^{9}\) ms\(^{-1}\)"),
  ["A"], None)

q(61, "Coordination Compounds",
  p("Copper sulphate dissolves in excess of KCN to give :"),
  opts(r"\(\mathrm{CuCN}\)", r"\(\mathrm{[Cu(CN)_4]^{3-}}\)", r"\(\mathrm{[Cu(CN)_4]^{2-}}\)", r"\(\mathrm{Cu(CN)_2}\)"),
  ["B"], None)

q(62, "The d- and f-Block Elements",
  p(r"In which of the following pairs are both the ions coloured in aqueous solution ? (At. no. : Sc = 21, Ti = 22, Ni = 28, Cu = 29, Co = 27)"),
  opts(r"\(\mathrm{Ni^{2+}, Ti^{3+}}\)", r"\(\mathrm{Sc^{3+}, Ti^{3+}}\)", r"\(\mathrm{Sc^{3+}, Co^{2+}}\)", r"\(\mathrm{Ni^{2+}, Cu^{+}}\)"),
  ["A"], None)

at(13)

q(63, "The d- and f-Block Elements",
  p(r"\(\mathrm{Al_2O_3}\) can be converted to anhydrous \(\mathrm{AlCl_3}\) by heating :"),
  opts(r"\(\mathrm{Al_2O_3}\) with HCl gas",
       r"\(\mathrm{Al_2O_3}\) with NaCl in solid state",
       r"a mixture of \(\mathrm{Al_2O_3}\) and carbon in dry \(\mathrm{Cl_2}\) gas",
       r"\(\mathrm{Al_2O_3}\) with \(\mathrm{Cl_2}\) gas"),
  ["C"], None,
  note="Syllabus: General Principles of Metallurgy / p-block (Group 13)")

q(64, "Thermodynamics",
  p(r"The enthalpy and entropy change for the reaction : \(\mathrm{Br_2(l) + Cl_2(g) \rightarrow 2BrCl(g)}\) are 30 kJ mol\(^{-1}\) and 105 JK\(^{-1}\) mol\(^{-1}\) respectively. The temperature at which the reaction will be in equilibrium is :"),
  opts("285.7 K", "373 K", "250 K", "400 K"),
  ["A"], None)

q(65, "Chemical Bonding and Molecular Structure",
  p("The appearance of colour in solid alkali metal halides is generally due to :"),
  opts("F-centres", "Schottky defect", "Frenkel defect", "Interstitial positions"),
  ["A"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(66, "Alcohols, Phenols and Ethers",
  p("The general molecular formula, which represents the homologous series of alkanols is :"),
  opts(r"\(\mathrm{C_nH_{2n}O_2}\)", r"\(\mathrm{C_nH_{2n}O}\)", r"\(\mathrm{C_nH_{2n+1}O}\)", r"\(\mathrm{C_nH_{2n+2}O}\)"),
  ["D"], None)

q(67, "Electrochemistry",
  p(r"If \(E^\circ_{Fe^{2+}/Fe} = -0.441\) V and \(E^\circ_{Fe^{3+}/Fe^{2+}} = 0.771\) V, the standard emf of the reaction : \(\mathrm{Fe + 2Fe^{3+} \rightarrow 3Fe^{2+}}\) will be :"),
  opts("0.441 V", "1.753 V", "1.212 V", "0.211 V"),
  ["C"], None)

at(14)

q(68, "Chemical Kinetics",
  p(r"For the reaction \(\mathrm{2A + B \rightarrow 3C + D}\) which of the following does not express the reaction rate ?"),
  opts(r"\(-\frac{d[C]}{3dt}\)", r"\(-\frac{d[B]}{dt}\)", r"\(\frac{d[D]}{dt}\)", r"\(-\frac{d[A]}{2dt}\)"),
  ["A"], None)

q(69, "Equilibrium",
  p(r"For the reaction, \(\mathrm{CH_4(g) + 2O_2(g) \rightleftharpoons CO_2(g) + 2H_2O(l)}\), \(\Delta_rH = -170.8\) kJ mol\(^{-1}\). Which of the following statements is not true ?"),
  opts(r"At equilibrium, the concentrations of \(\mathrm{CO_2(g)}\) and \(\mathrm{H_2O(l)}\) are not equal",
       r"The equilibrium constant for the reaction is given by \(K_p = \frac{[CO_2]}{[CH_4][O_2]}\)",
       r"Addition of \(\mathrm{CH_4(g)}\) or \(\mathrm{O_2(g)}\) at equilibrium will cause a shift to the right",
       "The reaction is exothermic"),
  ["B"], None)

q(70, "Biomolecules",
  p(r"\(\mathrm{[NH(CH_2)_6NHCO(CH_2)_4CO]_n}\) is a :"),
  opts("co-polymer", "addition polymer", "thermo-setting polymer", "homopolymer"),
  ["A"], None,
  note="Syllabus: Polymers (not in the NEET 2026 syllabus). The source drops the subscript 6 of the first (CH2); restored (nylon-6,6).")

q(71, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"A carbonyl compound reacts with hydrogen cyanide to form cyanohydrin which on hydrolysis forms a racemic mixture of \(\alpha\)-hydroxy acid. The carbonyl compound is :"),
  opts("acetaldehyde", "acetone", "diethyl ketone", "formaldehyde"),
  ["A"], None)

q(72, "Biomolecules",
  p("Which one of the following is a peptide hormone ?"),
  opts("Glucagon", "Testosterone", "Thyroxin", "Adrenaline"),
  ["A"], None)

q(73, "Alcohols, Phenols and Ethers",
  p(r"The major organic product in the reaction, \(\mathrm{CH_3-O-CH(CH_3)_2 + HI \rightarrow}\) Product is :"),
  opts(r"\(\mathrm{CH_3OH + (CH_3)_2CHI}\)", r"\(\mathrm{ICH_2OCH(CH_3)_2}\)",
       r"\(\mathrm{CH_3O-C(CH_3)_2I}\)", r"\(\mathrm{CH_3I + (CH_3)_2CHOH}\)"),
  ["D"], None)

at(15)

q(74, "Aldehydes, Ketones and Carboxylic Acids",
  p("Nucleophilic addition reaction will be most favoured in :"),
  opts(r"\(\mathrm{CH_3CH_2CH_2COCH_3}\)", r"\(\mathrm{(CH_3)_2C=O}\)", r"\(\mathrm{CH_3CH_2CHO}\)", r"\(\mathrm{CH_3CHO}\)"),
  ["D"], None)

q(75, "Thermodynamics",
  p(r"The enthalpy of combustion of \(\mathrm{H_2}\), cyclohexene (\(\mathrm{C_6H_{10}}\)) and cyclohexane (\(\mathrm{C_6H_{12}}\)) are -241, -3800 and -3920 kJ per mol respectively. Heat of hydrogenation of cyclohexene is :"),
  opts("- 121 kJ per mol", "+ 121 kJ per mol", "+ 484 kJ per mol", "- 484 kJ per mol"),
  ["A"], None,
  note="Source prints cyclohexene twice; the C6H12 compound is cyclohexane (typo fixed).")

q(76, "Aldehydes, Ketones and Carboxylic Acids",
  p("Self condensation of two moles of ethyl acetate in presence of sodium ethoxide yields :"),
  opts("ethyl butyrate", "acetoacetic ester", "methyl acetoacetate", "ethyl propionate"),
  ["B"], None)

q(77, "Chemical Kinetics",
  p(r"Consider the reaction \(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\). The equality relationship between \(\frac{d[NH_3]}{dt}\) and \(-\frac{d[H_2]}{dt}\) is :"),
  opts(r"\(\frac{d[NH_3]}{dt} = -\frac{1}{3}\frac{d[H_2]}{dt}\)",
       r"\(+\frac{d[NH_3]}{dt} = -\frac{2}{3}\frac{d[H_2]}{dt}\)",
       r"\(+\frac{d[NH_3]}{dt} = -\frac{3}{2}\frac{d[H_2]}{dt}\)",
       r"\(\frac{d[NH_3]}{dt} = -\frac{d[H_2]}{dt}\)"),
  ["B"], None)

q(78, "Haloalkanes and Haloarenes",
  p("Which of the following is not chiral ?"),
  opts("2-butanol", "2, 3-dibromopentane", "3-bromopentane", "2-hydroxypropanoic acid"),
  ["C"], None)

q(79, "Coordination Compounds",
  p(r"\(\mathrm{[Co(NH_3)_4(NO_2)_2]Cl}\) exhibits :"),
  opts("linkage isomerism, ionization isomerism and optical isomerism",
       "linkage isomerism, ionization isomerism and geometrical isomerism",
       "ionization isomerism, geometrical isomerism and optical isomerism",
       "linkage isomerism, geometrical isomerism and optical isomerism"),
  ["B"], None)

at(16)

q(80, "Coordination Compounds",
  p(r"\(\mathrm{[Cr(H_2O)_6]Cl_3}\) (at. no. of Cr = 24) has a magnetic moment of 3.83 BM, the correct distribution of 3d electrons in the chromium of the complex is :"),
  opts(r"\(3d^1_{x^2-y^2},\ 3d^1_{z^2},\ 3d^1_{xz}\)",
       r"\(3d^1_{xy},\ 3d^1_{x^2-y^2},\ 3d^1_{yz}\)",
       r"\(3d^1_{xy},\ 3d^1_{yz},\ 3d^1_{xz}\)",
       r"\(3d^1_{xy},\ 3d^1_{yz},\ 3d^1_{z^2}\)"),
  ["C"], None,
  note="Option 3 is printed 3d(xy), 3d(zy), 3d(xz); zy read as yz.")

q(81, "Solutions",
  p(r"1.00 g of a non-electrolyte solute (molar mass 250 g mol\(^{-1}\)) was dissolved in 51.2 g of benzene. If the freezing point depression constant, \(K_f\) of benzene is 5.12 K kg mol\(^{-1}\), the freezing point of benzene will be lowered by :"),
  opts("0.4 K", "0.8 K", "0.12 K", "0.24 K"),
  ["A"], None)

q(82, "Equilibrium",
  p("Which of the following pairs constitutes a buffer ?"),
  opts(r"\(\mathrm{HNO_2}\) and \(\mathrm{NaNO_2}\)", "NaOH and NaCl", r"\(\mathrm{HNO_3}\) and \(\mathrm{NH_4NO_3}\)", "HCl and KCl"),
  ["A"], None)

q(83, "Equilibrium",
  p(r"The hydrogen ion concentration of a \(10^{-8}\) M HCl aqueous solution at 298 K (\(K_w = 10^{-14}\)) is :"),
  opts(r"\(1.0525 \times 10^{-6}\) M", r"\(1.0525 \times 10^{-7}\) M", r"\(8.525 \times 10^{-8}\) M", r"\(1.0525 \times 10^{-8}\) M"),
  ["B"], None)

q(84, "Solutions",
  p("A solution of acetone in ethanol :"),
  opts("shows a negative deviation from Raoult's law", "shows a positive deviation from Raoult's law",
       "behaves like a near ideal solution", "obeys Raoult's law"),
  ["B"], None)

q(85, "Electrochemistry",
  p(r"A hypothetical electrochemical cell is shown below",
    r"\(\mathrm{A|A^+(xM)||B^+(yM)|B}\)",
    "The emf measured is +0.20 V. The cell reaction is :"),
  opts(r"\(\mathrm{A^+ + B \rightarrow A + B^+}\)",
       r"\(\mathrm{A^+ + e^- \rightarrow A;\ B^+ + e^- \rightarrow B}\)",
       "the cell reaction cannot be predicted",
       r"\(\mathrm{A + B^+ \rightarrow A^+ + B}\)"),
  ["D"], None)

at(17)

q(86, "Alcohols, Phenols and Ethers",
  p("Ethylene oxide when treated with Grignard reagent yields :"),
  opts("secondary alcohol", "tertiary alcohol", "cyclopropyl alcohol", "primary alcohol"),
  ["D"], None)

q(87, "Solutions",
  p("During osmosis, flow of water through a semi-permeable membrane is :"),
  opts("from solution having higher concentration only",
       "from both sides of semi-permeable membrane with equal flow rates",
       "from both sides of semi-permeable membrane with unequal flow rates",
       "from solution having lower concentration only"),
  ["D"], None,
  note="Printed key gives (4), kept: net flow is from the solution of lower concentration. Option (3) is arguably defensible (flow occurs both ways at unequal rates), but the key is followed.")

q(88, "Amines",
  p("Which of the following is more basic than aniline ?"),
  opts("Diphenylamine", "Triphenylamine", "p-nitroaniline", "Benzylamine"),
  ["D"], None)

q(89, "Chemical Bonding and Molecular Structure",
  p("In which of the following molecules are all the bonds not equal ?"),
  opts(r"\(\mathrm{ClF_3}\)", r"\(\mathrm{BF_3}\)", r"\(\mathrm{AlF_3}\)", r"\(\mathrm{NF_3}\)"),
  ["A"], None)

q(90, "Chemical Bonding and Molecular Structure",
  p(r"The electronegativity difference between N and F is greater than that between N and H yet the dipole moment of \(\mathrm{NH_3}\) (1.5 D) is larger than that of \(\mathrm{NF_3}\) (0.2 D). This is because :"),
  opts(r"in \(\mathrm{NH_3}\) as well as in \(\mathrm{NF_3}\) the atomic dipole and bond dipole are in the same direction",
       r"in \(\mathrm{NH_3}\) the atomic dipole and bond dipole are in the same direction whereas in \(\mathrm{NF_3}\) these are in opposite directions",
       r"in \(\mathrm{NH_3}\) as well as \(\mathrm{NF_3}\) the atomic dipole and bond dipole are in opposite directions",
       r"in \(\mathrm{NH_3}\) the atomic dipole and bond dipole are in the opposite directions whereas in \(\mathrm{NF_3}\) these are in the same directions"),
  ["B"], None)

q(91, "Classification of Elements and Periodicity in Properties",
  p("The correct order of the mobility of the alkali metal ions in aqueous solution is :"),
  opts(r"\(\mathrm{Li^+ > Na^+ > K^+ > Rb^+}\)", r"\(\mathrm{Na^+ > K^+ > Rb^+ > Li^+}\)",
       r"\(\mathrm{K^+ > Rb^+ > Na^+ > Li^+}\)", r"\(\mathrm{Rb^+ > K^+ > Na^+ > Li^+}\)"),
  ["D"], None,
  note="Syllabus: s-Block Elements (not in the NEET 2026 syllabus as a separate chapter)")

at(18)

q(92, "Chemical Bonding and Molecular Structure",
  p("The correct order regarding the electronegativity of hybrid orbitals of carbon is :"),
  opts(r"\(sp \gt sp^2 \lt sp^3\)", r"\(sp \gt sp^2 \gt sp^3\)", r"\(sp \lt sp^2 \gt sp^3\)", r"\(sp \lt sp^2 \lt sp^3\)"),
  ["B"], None)

q(93, "Chemical Bonding and Molecular Structure",
  p("Which of the following species has a linear shape ?"),
  opts(r"\(\mathrm{NO_2^-}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{NO_2^+}\)", r"\(\mathrm{O_3}\)"),
  ["C"], None)

q(94, "The p-Block Elements",
  p("Which of the following is the most basic oxide ?"),
  opts(r"\(\mathrm{Al_2O_3}\)", r"\(\mathrm{Sb_2O_3}\)", r"\(\mathrm{Bi_2O_3}\)", r"\(\mathrm{SeO_2}\)"),
  ["C"], None)

q(95, "Structure of Atom",
  p("The orientation of an atomic orbital is governed by :"),
  opts("azimuthal quantum number", "spin quantum number", "magnetic quantum number", "principal quantum number"),
  ["C"], None)

q(96, "Chemical Bonding and Molecular Structure",
  p("Which of the following is not a correct statement ?"),
  opts("The electron-deficient molecules can act as Lewis acids",
       "The canonical structures have no real existence",
       r"Every \(\mathrm{AB_5}\) molecule does in fact have square pyramid structure",
       "Multiple bonds are always shorter than corresponding single bonds"),
  ["C"], None)

q(97, "Chemical Bonding and Molecular Structure",
  p("The number of unpaired electrons in a paramagnetic diatomic molecule of an element with atomic number 16 is :"),
  opts("2", "3", "4", "1"),
  ["A"], None)

q(98, "Classification of Elements and Periodicity in Properties",
  p("Which one of the following orders is not in accordance with the property stated against it?"),
  opts(r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) : Oxidising power",
       r"\(\mathrm{HI > HBr > HCl > HF}\) : Acidic property in water",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) : Electronegativity",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) : Bond dissociation energy"),
  ["D"], None)

at(19)

q(99, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following is not isostructural with \(\mathrm{SiCl_4}\) ?"),
  opts(r"\(\mathrm{SCl_4}\)", r"\(\mathrm{SO_4^{2-}}\)", r"\(\mathrm{PO_4^{3-}}\)", r"\(\mathrm{NH_4^+}\)"),
  ["A"], None)

q(100, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of",
    img(100, 19, (375, 485, 545, 605), "skeletal structure of an acid chloride: a five-carbon chain with a methyl group on carbon 2 and carbon 3 and COCl at one end"),
    "is :"),
  opts("3, 4-dimethylpentanoyl chloride", "1-chloro-1-oxo-2, 3-dimethylpentane",
       "2-ethyl-3-methylbutanoyl chloride", "2, 3-dimethylpentanoyl chloride"),
  ["D"], None)

paper.save()
