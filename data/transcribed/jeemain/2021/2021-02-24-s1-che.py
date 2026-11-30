"""24 Feb 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Surface Chemistry",
  p("In Freundlich absorption isotherm, slope of AB line is :",
    img(1, 2, (425, 330, 760, 585), "graph of log(x/m) on the vertical axis against log P on the horizontal axis: a straight line that is dashed at low pressure up to point A and solid from A to B", level=215),
    "Slope is :"),
  opts(r"\(\log\dfrac{1}{n}\) with (\(n \lt 1\))",
       r"\(\dfrac{1}{n}\) with \(\left(\dfrac{1}{n} = 0 \text{ to } 1\right)\)",
       r"\(n\) with (\(n\), 0.1 to 0.5)",
       r"\(\log n\) with (\(n \gt 1\))"),
  ["B"],
  p(r"\(\dfrac{x}{m} = kP^{1/n}\)",
    r"\(\ln\dfrac{x}{m} = \ln K + \dfrac{1}{n}\ln P\)",
    r"Slope \(= \dfrac{1}{n}\)",
    r"At low pressure: graph is a straight line, relation \(\dfrac{x}{m} = kP\).",
    r"At intermediate pressure: graph depends on a power of pressure, relation \(\dfrac{x}{m} = kP^{1/n}\) (\(0 \lt \dfrac{1}{n} \lt 1\)).",
    r"At high pressure: graph is independent of pressure, relation \(\dfrac{x}{m} = k\)."))

at(3)

q(2, "Hydrocarbons",
  p(r"What is the major product formed by HI on reaction with",
    img(2, 3, (668, 130, 875, 222), "3,3-dimethylbut-1-ene: a carbon bearing three CH3 groups attached to CH=CH2", level=215),
    "?"),
  opts(img(2, 3, (200, 240, 400, 345), "option 1: (CH3)3C-CH(H)-CH2I, a carbon bearing three methyl groups joined to CH2-CH2I", level=215),
       img(2, 3, (634, 232, 800, 345), "option 2: CH3-C(CH3)(I)-CH(CH3)-CH3, 2-iodo-2,3-dimethylbutane, iodine on the quaternary carbon", level=215),
       img(2, 3, (200, 358, 370, 462), "option 3: (CH3)3C-CH(I)-CH3, 2-iodo-3,3-dimethylbutane", level=215),
       img(2, 3, (634, 385, 870, 462), "option 4: CH3-CH(CH3)-CH(I)-CH2-CH3, a branched iodopentane", level=215)),
  ["B"],
  p(img(2, 3, (170, 500, 990, 615), "3,3-dimethylbut-1-ene with H+ gives the secondary carbocation (CH3)3C-CH(+)-CH3, a 1,2-methyl shift gives the tertiary carbocation (CH3)2C(+)-CH(CH3)-CH3, and I- gives 2-iodo-2,3-dimethylbutane", level=215)))

q(3, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following reagent is used for the following reaction ?",
    r"\(\mathrm{CH_3CH_2CH_3 \xrightarrow{?} CH_3CH_2CHO}\)"),
  opts("Potassium permanganate", "Molybdenum oxide", "Copper at high temperature and pressure", "Manganese acetate"),
  ["B"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH_3 \xrightarrow{Mo_2O_3} CH_3CH_2CHO}\)", "Controlled oxidation"))

q(4, "Alcohols, Phenols and Ethers",
  p(r"Which of the following compound gives pink colour on reaction with phthalic anhydride in conc. \(\mathrm{H_2SO_4}\) followed by treatment with NaOH ?"),
  opts(img(4, 3, (200, 1050, 385, 1155), "option 1: 2-propylphenol, a benzene ring with OH and a propyl chain on adjacent carbons", level=215),
       img(4, 3, (634, 1050, 890, 1155), "option 2: 4-propylphenol, a benzene ring with OH and a propyl chain on opposite carbons", level=215),
       img(4, 3, (201, 1165, 450, 1270), "option 3: a benzene ring with two OH groups at the left (positions 1 and 2 of one side), a propyl chain at the upper right and CH3 at the lower right", level=215),
       img(4, 3, (634, 1165, 890, 1270), "option 4: a benzene ring with CH3 at the upper left, OH at the lower left, OH at the lower right and a propyl chain at the upper right", level=215)),
  ["A"],
  p(img(4, 4, (170, 185, 860, 460), "phthalic anhydride reacts with 2-propylphenol in H2SO4 then NaOH to give a phenolphthalein derivative (pink colour): the central carbon of a lactone ring carries two aryl rings, each bearing an OH and a propyl group", level=215)))

at(4)

q(5, "Amines",
  p("In the following reaction the reason why meta-nitro product also formed is :",
    img(5, 4, (170, 530, 850, 725), "aniline treated with conc. HNO3 and conc. H2SO4 at 288 K gives [A] 4-nitroaniline 51%, [B] 3-nitroaniline 47% and [C] 2-nitroaniline 2%", level=215)),
  opts(r"\(\mathrm{-NH_2}\) group is highly meta-directive",
       "low temperature",
       r"\(\mathrm{-NO_2}\) substitution always takes place at meta-position",
       "Formation of anilinium ion"),
  ["D"],
  p(r"Due to strongly acidic medium, aniline convents into anilinium ion (\(\mathrm{C_6H_5NH_3^+}\)) which is meta directing."))

q(6, "Environmental Chemistry",
  p("The gas released during anaerobic degradation of vegetation may lead to :"),
  opts("Global warming and cancer", "Corrosion of metals", "Acid rain", "Ozone hole"),
  ["A"],
  p(r"During anaerobic degradation of vegetation \(\mathrm{CH_4}\) gas is released which causes global warming & cancer."))

q(7, "Polymers",
  p("Match List I with List II",
    "<strong>List I (Monomer Unit)</strong>", "(A) Caprolactum", "(B) 2-Chloro-1,3-butadiene", "(C) Isoprene", "(D) Acrylonitrile",
    "<strong>List II (Polymer)</strong>", "(i) Natural rubber", "(ii) Buna-N", "(iii) Nylon-6", "(iv) Neoprene",
    "Choose the correct answer from the options given below :"),
  opts("A – iii, B – iv, C – i, D – ii", "A – i, B – ii, C – iii, D – iv",
       "A – ii, B – i, C – iv, D – iii", "A – iv, B – iii, C – ii, D – i"),
  ["A"],
  p("(a) Polymer of monomer caprolactum is Nylon-6",
    "(b) Polymer of monomer 2-Chloro-1,3-butadiene (chloroprene) is Neoprene",
    "(c) Polymer of monomer isoprene is natural rubber",
    "(d) Polymer of monomer butadiene-acrylonitrile is Buna-N."))

at(5)

q(8, "Hydrocarbons",
  p("Identify products A and B,",
    img(8, 5, (240, 282, 625, 358), "1-methylcyclopentene treated with dil. KMnO4 at 273 K gives A, which with CrO3 gives B", level=215)),
  opts(img(8, 5, (200, 360, 680, 450), "option 1: A is 2-methylcyclopentanol (OH on the ring carbon next to the CH3-bearing carbon); B is 3-methylcyclopentanone with C=O", level=215),
       img(8, 5, (200, 450, 680, 545), "option 2: A is 1-methylcyclopentane-1,2-diol; B is 2-hydroxy-2-methylcyclopentanone", level=215),
       img(8, 5, (200, 540, 830, 618), "option 3: A is OHC-CH2CH2CH2-C(=O)-CH3; B is HOOC-CH2CH2CH2-C(=O)-CH3", level=215),
       img(8, 5, (200, 620, 680, 712), "option 4: A is 1-methylcyclopentane-1,2-diol; B is 2-methylcyclopent-2-en-1-one", level=215)),
  ["B"],
  p(img(8, 5, (170, 735, 730, 845), "1-methylcyclopentene with KMnO4/OH-, H2O (syn hydroxylation) gives 1-methylcyclopentane-1,2-diol, which with CrO3/H+ gives 2-hydroxy-2-methylcyclopentanone", level=215)))

q(9, "Haloalkanes and Haloarenes",
  p(r"The product formed in the first step of the reaction of",
    img(9, 5, (695, 875, 975, 985), "3,5-dibromo-hexane type chain CH3-CH2-CH(Br)-CH2-CH(Br)-CH3, a 1,3-dibromide", level=215),
    r"with excess \(\mathrm{Mg/Et_2O}\) (Et = \(\mathrm{C_2H_5}\)) is :"),
  opts(img(9, 5, (200, 1050, 485, 1125), "option 1: two CH3-CH2-CH-CH2-CH-CH3 chains joined through bonds between their CH carbons, a dimer", level=215),
       img(9, 5, (634, 1020, 900, 1130), "option 2: the di-Grignard reagent CH3CH2-CH(MgBr)-CH2-CH(MgBr)-CH3", level=215),
       img(9, 5, (200, 1140, 520, 1210), "option 3: two CH3-CH2-CH-CH2-CH-CH3 chains joined through their CH carbons, a larger dimeric product", level=215),
       img(9, 5, (634, 1140, 830, 1210), "option 4: a cyclopropane ring bearing a CH3 group on each of two ring carbons (CH3-CH, CH2, CH-CH3: 1,2-dimethylcyclopropane)", level=215)),
  ["B"],
  p("It is 1,3-dihalide, in this case internal Wurtz reaction takes place & form cyclopropane ring."),
  status="NEEDS_REVIEW",
  note="Decide between option 2 and option 4 against NTA's final key for 24 Feb 2021 Shift 1. The printed key is (2), the di-Grignard reagent (the literal 'first step' with excess Mg), but the printed solution argues an internal Wurtz reaction to a cyclopropane, option (4). Option 4 as drawn is 1,2-dimethylcyclopropane (5 carbons), while ring closure of this 6-carbon dibromide would give 1-ethyl-2-methylcyclopropane, so option 4 also has a carbon missing. Best answer: option 2 as printed (kept).")

at(6)

q(10, "General Principles and Processes of Isolation of Elements",
  p(r"\(\mathrm{Al_2O_3}\) was leached with alkali to get X. The solution of X on passing of gas Y, forms Z. X, Y and Z respectively are :"),
  opts(r"X = \(\mathrm{Al(OH)_3}\), Y = \(\mathrm{SO_2}\), Z = \(\mathrm{Al_2O_3 \cdot xH_2O}\)",
       r"X = \(\mathrm{Na[Al(OH)_4]}\), Y = \(\mathrm{CO_2}\), Z = \(\mathrm{Al_2O_3 \cdot xH_2O}\)",
       r"X = \(\mathrm{Al(OH)_3}\), Y = \(\mathrm{CO_2}\), Z = \(\mathrm{Al_2O_3}\)",
       r"X = \(\mathrm{Na[Al(OH)_4]}\), Y = \(\mathrm{SO_2}\), Z = \(\mathrm{Al_2O_3}\)"),
  ["B"],
  p(r"\(\mathrm{Al_2O_3 \xrightarrow{NaOH} Na[Al(OH)_4] \xrightarrow[\text{Acidic oxide}]{CO_2\,(gas)} Al(OH)_3 \xrightarrow{heat} Al_2O_3 \cdot xH_2O}\)",
    r"\(\mathrm{Al_2O_3}\) is amphoteric in nature [soluble in NaOH]; \(\mathrm{Na[Al(OH)_4]}\) is a soluble complex; \(\mathrm{Al(OH)_3}\) is reprecipitated."))

q(11, "Alcohols, Phenols and Ethers",
  p("What is the final product (major) 'A' in the given reaction ?",
    img(11, 6, (240, 445, 650, 578), "1-(2-methylcyclohexyl)propan-1-ol treated with HCl gives 'A' (major product)", level=215)),
  opts(img(11, 6, (200, 582, 420, 722), "option 1: 2-methylcyclohexane carrying a CHCl-CH3 group, the chloride at the carbon that held the OH", level=215),
       img(11, 6, (705, 582, 900, 722), "option 2: 1-chloro-1-ethyl-2-methylcyclohexane, chlorine and ethyl on the same ring carbon next to the CH3-bearing carbon", level=215),
       img(11, 6, (200, 725, 400, 860), "option 3: 2-methylcyclohexane carrying a CH=CH2 vinyl group", level=215),
       img(11, 6, (634, 725, 860, 860), "option 4: 2-methyl-1-propylidene-cyclohexane type alkene, a ring carbon double bonded to CH-CH3 with a CH3 on the neighbouring ring carbon", level=215)),
  ["B"],
  p(img(11, 6, (170, 890, 930, 1150), "the alcohol is protonated by H+ and loses water to give a secondary carbocation on the side chain; a 1,2-hydride shift moves the cation to the ring carbon carrying the ethyl group (tertiary); Cl- then adds to give 1-chloro-1-ethyl-2-methylcyclohexane", level=215)))

q(12, "Classification of Elements and Periodicity in Properties",
  p("Consider the elements Mg, Al, S, P and Si, the correct increasing order of their first ionization enthalpy is:"),
  opts(r"Al \(\lt\) Mg \(\lt\) Si \(\lt\) S \(\lt\) P", r"Mg \(\lt\) Al \(\lt\) Si \(\lt\) S \(\lt\) P",
       r"Al \(\lt\) Mg \(\lt\) S \(\lt\) Si \(\lt\) P", r"Mg \(\lt\) Al \(\lt\) Si \(\lt\) P \(\lt\) S"),
  ["A"],
  p(r"\(\mathrm{Mg_{12} = 1s^22s^22p^63s^2}\)",
    r"\(\mathrm{Al_{13} = 1s^22s^22p^63s^23p^1}\)",
    r"\(\mathrm{Si_{14} = 1s^22s^22p^63s^23p^2}\)",
    r"\(\mathrm{P_{15} = 1s^22s^22p^63s^23p^3}\)",
    r"\(\mathrm{S_{16} = 1s^22s^22p^63s^23p^4}\)"))

at(7)

q(13, "Chemical Bonding and Molecular Structure",
  p("Which of the following are isostructural pairs ?",
    r"(A) \(\mathrm{SO_4^{2-}}\) and \(\mathrm{CrO_4^{2-}}\)", r"(B) \(\mathrm{SiCl_4}\) and \(\mathrm{TiCl_4}\)",
    r"(C) \(\mathrm{NH_3}\) and \(\mathrm{NO_3^-}\)", r"(D) \(\mathrm{BCl_3}\) and \(\mathrm{BrCl_3}\)"),
  opts("B and C only", "C and D only", "A and B only", "A and C only"),
  ["C"],
  p(r"\(\mathrm{SiCl_4}\): \(sp^3\) hybridisation, tetrahedral",
    r"\(\mathrm{TiCl_4}\): \(sp^3\) hybridisation, tetrahedral",
    r"\(\mathrm{\ddot{N}H_3}\): \(sp^3\) hybridisation (\(\ell p = 1\)), pyramidal",
    r"\(\mathrm{NO_3^-}\): \(sp^2\) hybridisation (\(\ell p = 0\)), trigonal planar",
    r"\(\mathrm{SO_4^{2-}}\): \(sp^3\) hybridisation, tetrahedral",
    r"\(\mathrm{CrO_4^{2-}}\): \(d^3s\) hybridisation, tetrahedral"))

q(14, "Hydrogen",
  p(r"(A) \(\mathrm{HOCl + H_2O_2 \rightarrow H_3O^+ + Cl^- + O_2}\)",
    r"(B) \(\mathrm{I_2 + H_2O_2 + 2OH^- \rightarrow 2I^- + 2H_2O + O_2}\)",
    "Choose the correct option."),
  opts(r"\(\mathrm{H_2O_2}\) act as oxidizing and reducing agent respectively in equations (A) and (B)",
       r"\(\mathrm{H_2O_2}\) acts are reducing agent in equations (A) and (B)",
       r"\(\mathrm{H_2O_2}\) acts are oxidising agent in equations (A) and (B)",
       r"\(\mathrm{H_2O_2}\) acts reducing and oxidising agent respectively in equations (A) and (B)"),
  ["B"],
  p(r"In both Case \(\mathrm{H_2O_2}\) act as reducing agent."))

q(15, "Amines",
  p("'A' and 'B' in the following reactions are :",
    img(15, 7, (240, 940, 700, 1075), "aniline treated with NaNO2/HCl then KCN gives (A), which with SnCl2/HCl/H3O+ gives (B)", level=215)),
  opts(img(15, 7, (200, 1078, 580, 1215), "option 1: (A) benzonitrile, C6H5-CN; (B) chlorobenzene, C6H5-Cl", level=215),
       img(15, 7, (634, 1078, 1010, 1215), "option 2: (A) benzenediazonium chloride, C6H5-N2+ Cl-; (B) chlorobenzene, C6H5-Cl", level=215),
       img(15, 7, (200, 1228, 580, 1365), "option 3: (A) benzenediazonium chloride, C6H5-N2+ Cl-; (B) benzaldehyde, C6H5-CHO", level=215),
       img(15, 7, (634, 1228, 1010, 1365), "option 4: (A) benzonitrile, C6H5-CN; (B) benzaldehyde, C6H5-CHO", level=215)),
  ["D"],
  p(img(15, 8, (170, 130, 780, 275), "aniline with NaNO2/HCl then KCN gives benzonitrile [A]; benzonitrile with SnCl2/HCl/H3O+ (Stephen reduction) gives benzaldehyde [B]", level=215)))

at(8)

q(16, "Biomolecules",
  p(r"Out of the following, which type of interaction is responsible for the stabilisation of \(\alpha\)-helix structure of proteins ?"),
  opts("Ionic bonding", "Hydrogen bonding", "Vander Waals forces", "Covalent bonding"),
  ["B"],
  p(r"\(\alpha\)-Helix structure arise due to H-bonding between the \(\mathrm{C{=}O}\) and \(\mathrm{-NH-}\) group of peptide bond."))

q(17, "The d- and f-Block Elements",
  p("The major components in “Gun Metal” are :"),
  opts("Cu, Zn and Ni", "Cu, Ni and Fe", "Cu, Sn and Zn", "Al, Cu, Mg and Mn"),
  ["C"],
  p("(Cu + Zn + Sn) (87 : 3 : 10) Gun metal"))

q(18, "Practical Chemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Colourless cupric metaborate is reduced to cuprous metaborate in a luminous flame.",
    "<strong>Statement II :</strong> Cuprous metaborate is obtained by heating boric anhydride and copper sulphate in a non-luminous flame.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["B"],
  p(r"\(\mathrm{Na_2B_4O_7 \cdot 10H_2O \longrightarrow Na_2B_4O_7 \longrightarrow 2NaBO_2 + B_2O_3}\)",
    "<strong>Oxidising flame [Non-luminous flame]</strong>",
    r"\(\mathrm{CuSO_4 \longrightarrow CuO + SO_3}\)",
    r"\(\mathrm{CuO + B_2O_3 \longrightarrow \overset{+2}{Cu}(BO_2)_2}\) (Blue bead)",
    "<strong>Reducing flame [luminous flame]</strong>",
    r"\(\mathrm{Cu(BO_2)_2 + C \longrightarrow 2\,\overset{+1}{Cu}BO_2 + CO + B_2O_3}\)",
    r"\(\mathrm{2CuBO_2 + C \longrightarrow 2\,\overset{0}{Cu}(s) + B_2O_3 + CO(g)}\)"))

at(9)

q(19, "The d- and f-Block Elements",
  p(r"The electrode potential of \(\mathrm{M^{2+}/M}\) of 3d-series elements shows positive value for :"),
  opts("Zn", "Cu", "Co", "Fe"),
  ["B"],
  p("Copper is placed below the Hydrogen in electrochemical series."))

q(20, "General Principles and Processes of Isolation of Elements",
  p("Which of the following ore is concentrated using group I cyanide salt ?"),
  opts("Sphalerite", "Siderite", "Malachite", "Calamine"),
  ["A"],
  p(r"NaCN reacts with ZnS and forms a layer of \(\mathrm{Na_2[Zn(CN)_4]}\) complex on the surface of ZnS and thus prevents it from the formation of froth.",
    r"\(\mathrm{ZnS + CN^- \longrightarrow [Zn(CN)_4]^{2-}}\)"))

q(21, "Redox Reactions",
  p("The reaction of sulphur in alkaline medium is given below :",
    r"\(\mathrm{S_{8(s)} + aOH^-_{(aq)} \longrightarrow bS^{2-}_{(aq)} + cS_2O_3^{2-}{}_{(aq)} + dH_2O_{(\ell)}}\)",
    "the values of 'a' is ............. (Integer answer)"),
  [], {"value": 12, "tolerance": 0},
  p(r"\(\mathrm{S_8 + aOH^- \longrightarrow bS^{2-} + cS_2O_3^{2-} + dH_2O}\)",
    r"(1) <strong>Reduction Half reaction :</strong> \(\mathrm{16e^- + S_8 \longrightarrow 8S^{2-}}\)",
    r"(2) <strong>Oxidation Half reaction :</strong> \(\mathrm{24OH^- + S_8 \longrightarrow 4S_2O_3^{2-} + 12H_2O + 16e^-}\)",
    "On adding (1) & (2), net redox reaction is",
    r"\(\mathrm{2S_8 + 24OH^- \longrightarrow 8S^{2-} + 4S_2O_3^{2-} + 12H_2O}\)",
    r"\(\mathrm{S_8 + 12OH^- \longrightarrow 4S^{2-} + 2S_2O_3^{2-} + 6H_2O}\)",
    r"\(a = 12\)"))

q(22, "Equilibrium",
  p(r"At 1990 K and 1 atm pressure, there are equal number of \(\mathrm{Cl_2}\) molecules and Cl atoms in the reaction mixture. The value of \(K_p\) for the reaction \(\mathrm{Cl_{2(g)} \rightleftharpoons 2Cl_{(g)}}\) under the above conditions is \(x \times 10^{-1}\). The value of x is .......... (Rounded off to the nearest integer)"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{Cl_2(g) \rightleftharpoons 2Cl(g)}\), partial pressures \(\tfrac{1}{2}\) atm each",
    r"\(K_p = \dfrac{(1/2)^2}{(1/2)}\)",
    r"\(K_p = \dfrac{1}{2} = 0.5 \Rightarrow K_p = 5 \times 10^{-1}\)"))

at(10)

q(23, "Thermodynamics",
  p(r"For the reaction \(\mathrm{A_{(g)} \rightarrow B_{(g)}}\), the value of the equilibrium constant at 300 K and 1 atm is equal to 100.0. The value of \(\Delta_r G\) for the reaction at 300 K and 1 atm in J \(\mathrm{mol^{-1}}\) is \(-xR\). Where x is",
    r"[R = 8.31 J \(\mathrm{mol^{-1}\,K^{-1}}\) and \(\ln 10 = 2.3\)]"),
  [], {"value": 1380, "tolerance": 0},
  p("For chemical reaction at equilibrium",
    r"\(\Delta G^\circ = -RT \ln K_{eq}\)",
    r"\(\Delta G^\circ = -R \times 300 \times \ln 100\)",
    r"\(\Delta G^\circ = -R \times 300 \times \ln (10)^2\)",
    r"\(\Delta G^\circ = -R \times 300 \times 2 \times 2.3\)",
    r"\(\Delta G^\circ = -1380\,R\), so \(x = 1380\)"))

q(24, "Chemical Kinetics",
  p(r"Gaseous cyclobutene isomerizes to butadiene in a first order process which has a 'k' value of \(3.3 \times 10^{-4}\,\mathrm{s^{-1}}\) at 153\(^\circ\)C. The time in minutes it takes for the isomerization to proceed 40% to completion at this temperature is ............. (Rounded off to the nearest integer)"),
  [], {"value": 26, "tolerance": 0},
  p(r"\(t_{x\%} = \dfrac{2.303}{K}\log\dfrac{100}{100-x}\)",
    r"\(= \dfrac{2.303}{3.33 \times 10^{-4}}\log\dfrac{100}{100-40}\)",
    r"\(= \dfrac{3 \times 2.303 \times 10^4}{10}\log\dfrac{100}{60}\)",
    r"\(= \dfrac{3 \times 2.303 \times 10^4}{10}\log\dfrac{5}{3}\)",
    r"\(= 1532\) sec \(= 25.5\) minute \(\approx 26\) min."),
  note="The question gives k as 3.3 × 10⁻⁴ s⁻¹ but the working uses 3.33 × 10⁻⁴; the answer 26 is the same.")

q(25, "Solutions",
  p(r"When 9.45 g of \(\mathrm{ClCH_2COOH}\) is added to 500 mL of water, its freezing point drops by 0.5\(^\circ\)C. The dissociation constant of \(\mathrm{ClCH_2COOH}\) is \(x \times 10^{-3}\). The value of x is.........",
    "(Rounded off to the nearest integer)",
    r"[\(K_{f(H_2O)} = 1.86\) K kg \(\mathrm{mol^{-1}}\)]"),
  [], {"value": 36, "tolerance": 1},
  p(r"\(\mathrm{ClCH_2COOH \longrightarrow ClCH_2COO^- + H^+}\) [\(n = 2\)]",
    r"\(i = 1 + (n-1)\alpha = (1-\alpha)\)",
    r"\(\Delta T_F = i\,[K_F \times m]\)",
    r"\(0.5 = i\left[1.86 \times \dfrac{9.45 \times 1000}{94.5 \times 500}\right]\)",
    r"\(i = \dfrac{0.5 \times 5}{1.86} = 1.344\)",
    r"\(i = 1 + (n-1)\alpha\), \(n = 2\), \(i = 1 + \alpha\)",
    r"\(\alpha = i - 1 = 1.344 - 1\), \(\alpha = 0.344\)",
    r"\(K_a = \dfrac{c\alpha^2}{1-\alpha}\)",
    r"\(= \dfrac{0.2 \times 0.344 \times 0.344}{1 - 0.344} = 0.036 = 36 \times 10^{-3}\)",
    "so Ans. is 36"),
  key="Verified on review (printed answer: 34; printed working: 35)",
  note="The question printed 9.15 g, a misprint for 9.45 g (0.1 mol, molality 0.2, as the working uses); restored to 9.45 g. With α = 0.344 exactly, Ka = 0.2 × 0.344^2 / 0.656 = 0.0361, so x = 36; the working's last line rounded α to 0.34 and got 35, and is corrected. Tolerance 1 also accepts 35 from that rounding.")

at(11)

q(26, "Coordination Compounds",
  p(r"the stepwise formation of \(\mathrm{[Cu(NH_3)_4]^{2+}}\) is given below :",
    r"\(\mathrm{Cu^{2+} + NH_3 \overset{K_1}{\rightleftharpoons} [Cu(NH_3)]^{2+}}\)",
    r"\(\mathrm{[Cu(NH_3)]^{2+} + NH_3 \overset{K_2}{\rightleftharpoons} [Cu(NH_3)_2]^{2+}}\)",
    r"\(\mathrm{[Cu(NH_3)_2]^{2+} + NH_3 \overset{K_3}{\rightleftharpoons} [Cu(NH_3)_3]^{2+}}\)",
    r"\(\mathrm{[Cu(NH_3)_3]^{2+} + NH_3 \overset{K_4}{\rightleftharpoons} [Cu(NH_3)_4]^{2+}}\)",
    r"The value of stability constants \(K_1\), \(K_2\), \(K_3\) and \(K_4\) are \(10^4\), \(1.58 \times 10^3\), \(5 \times 10^2\) and \(10^2\) respectively. The overall equilibrium constants for dissociation of \(\mathrm{[Cu(NH_3)_4]^{2+}}\) is \(x \times 10^{-12}\). The value of x is.........",
    "(Rounded off to the nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{Cu^{2+} + 4NH_3 \rightleftharpoons [Cu(NH_3)_4]^{2+}}\)",
    r"\(k_f = k_1 \times k_2 \times k_3 \times k_4\)",
    r"\(k_f = 10^4 \times 1.58 \times 10^3 \times 5 \times 10^2 \times 10^2 = 7.9 \times 10^{12}\)",
    r"so, dissociation constant for \(\mathrm{[Cu(NH_3)_4]^{2+}}\) is \(k_d = \dfrac{1}{k_f} = 1.26 \times 10^{-12}\)",
    r"So, \(x = 1\)"),
  note="The working gives the product as 7.9 × 10¹²; the product of the four constants is 7.9 × 10¹¹, which is what gives 1.26 × 10⁻¹². The answer 1 is unaffected.")

q(27, "The s-Block Elements",
  p("Number of amphoteric compounds among, the following is..........",
    r"(A) BeO", r"(B) BaO", r"(C) \(\mathrm{Be(OH)_2}\)", r"(D) \(\mathrm{Sr(OH)_2}\)"),
  [], {"value": 2, "tolerance": 0},
  p(r"BeO, \(\mathrm{Be(OH)_2}\) are amphoteric."))

q(28, "The Solid State",
  p(r"The coordination number of an atom in a body-centered cubic structure is.......",
    "[Assume that the lattice is made up of atoms]"),
  [], {"value": 8, "tolerance": 0},
  p("A body-centred cubic (bcc) unit cell has an atom at each of its corners and also one atom at its body centre. Fig. depicts (a) open structure (b) space filling model and (c) the unit cell with portions of atoms actually belonging to it. It can be seen that the atom at the filling structure (c) actual portions of atoms belonging to one unit cell.",
    img(28, 11, (295, 1135, 1000, 1345), "three views of a body-centred cubic unit cell: (a) open structure, a cube with an atom at each corner and one at the centre joined by lines; (b) space filling model, touching spheres; (c) the unit cell showing the portions of corner atoms and the whole centre atom inside it", level=215)))

at(12)

q(29, "Structure of Atom",
  p(r"A proton and a \(\mathrm{Li^{3+}}\) nucleus are accelerated by the same potential. If \(\lambda_{Li}\) and \(\lambda_p\) denote the de Broglie wavelengths of \(\mathrm{Li^{3+}}\) and proton respectively, then the value of \(\dfrac{\lambda_{Li}}{\lambda_P}\) is \(x \times 10^{-1}\).",
    "The value of x is............. (Rounded off to the nearest integer)",
    r"[Mass of \(\mathrm{Li^{3+}}\) = 8.3 mass of proton]"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\lambda = \dfrac{h}{\sqrt{2m(qV)}}\)",
    r"\(\dfrac{\lambda_{Li^{3+}}}{\lambda_P} = \sqrt{\dfrac{m_P q_P}{m_{Li^{3+}} q_{Li^{3+}}}} = \sqrt{\dfrac{1}{8.3} \times \dfrac{1}{3}} = \dfrac{1}{\sqrt{24.9}} = \dfrac{1}{5} = 0.2 = 2 \times 10^{-1}\)",
    r"so \(x = 2\)"))

q(30, "Some Basic Concepts of Chemistry",
  p(r"4.5 g of compound A (MW = 90) was used to make 250 mL of its aqueous solution. The molarity of the solution in M is \(x \times 10^{-1}\). The value of x is.............",
    "(Rounded off to the nearest integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"molarity \(= \dfrac{W}{M \times V_{ml}} \times 1000\)",
    r"\(= \dfrac{4.5}{90 \times 250} \times 1000\)",
    r"\(= \dfrac{1}{5} = 0.2\)",
    r"\(= 2 \times 10^{-1}\). Ans. \(x = 2\)"),
  note="The question as printed reads \"x × 5 10⁻¹\" (a stray 5); it is typed here as x × 10⁻¹, which the solution (2 × 10⁻¹) confirms.")

paper.save()
