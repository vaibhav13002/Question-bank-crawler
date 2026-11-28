"""28 Jan 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Chemical Kinetics",
  p("For bacterial growth in a cell culture, growth law is very similar to the law of radioactive decay. Which of the following graphs is most suitable to represent bacterial colony growth?",
    r"Where N – Number of Bacteria at any time, \(N_0\) – Initial number of Bacteria."),
  opts(img(51, 3, (200, 252, 360, 392), "N/N0 against time rising ever more steeply (exponential growth)"),
       img(51, 3, (405, 252, 565, 392), "N/N0 against time falling and levelling off (exponential decay)"),
       img(51, 3, (601, 252, 762, 392), "N/N0 against time falling in a straight line"),
       img(51, 3, (799, 252, 962, 392), "N/N0 against time rising and levelling off")),
  ["A"],
  p(r"\(\because \lambda > 0\)",
    r"\(\frac{dN}{dt} = \lambda N \rightarrow\) growth like radio active decay",
    r"\(\int_{N_0}^{N}\frac{dN}{N} = \int_0^t \lambda\,dt \Rightarrow \ln\left(\frac{N}{N_0}\right) = \lambda t\)",
    r"\(N = N_0e^{\lambda t}\)",
    r"\(\frac{N}{N_0} = e^{\lambda t}\)",
    img(51, 3, (170, 672, 330, 818), "N/N0 against time rising exponentially"),
    "Ans. (1)"))

q(52, "Thermodynamics",
  p(img(52, 3, (170, 862, 1010, 1140), "three V-P cycles A→B→C→D→A: Case-I curved, Case-II rectangle, Case-III diamond"),
    r"An ideal gas undergoes a cyclic transformation starting from the point A and coming back to the same point by tracing the path A→B→C→D→A as shown in the three cases above.",
    r"Choose the correct option regarding \(\Delta U\):"),
  opts(r"\(\Delta U\)(Case-I) > \(\Delta U\)(Case-II) > \(\Delta U\)(Case-III)", r"\(\Delta U\)(Case-III) > \(\Delta U\)(Case-II) > \(\Delta U\)(Case-I)",
       r"\(\Delta U\)(Case-I) > \(\Delta U\)(Case-III) > \(\Delta U\)(Case-II)", r"\(\Delta U\)(Case-I) = \(\Delta U\)(Case-II) = \(\Delta U\)(Case-III)"),
  ["D"],
  p("In cyclic path change in state parameter is zero as internal energy is state parameter so",
    r"\(\Delta U\)(Case-I) = \(\Delta U\)(Case-II) = \(\Delta U\)(Case-III) = 0"))

at(4)

q(53, "The d- and f-Block Elements",
  p(r"The amphoteric oxide among \(\mathrm{V_2O_3}\), \(\mathrm{V_2O_4}\) and \(\mathrm{V_2O_5}\), upon reaction with alkali leads to formation of an oxide anion. The oxidation state of V in the oxide anion is:"),
  opts("+7", "+5", "+4", "+3"),
  ["B"],
  p(r"\(\overset{+5}{\mathrm{V_2O_5}} \xrightarrow{\text{Base}} \overset{+5}{\mathrm{VO_4^{3-}}}\)"))

q(54, "Structure of Atom",
  p("Which of the following is/are not correct with respect to energy of atomic orbitals of hydrogen atom?",
    r"(A) \(1s \lt 2p \lt 3d \lt 4s\)",
    r"(B) \(1s \lt 2s = 2p \lt 3s = 3p\)",
    r"(C) \(1s \lt 2s \lt 2p \lt 3s \lt 3p\)",
    r"(D) \(1s \lt 2s \lt 4s \lt 3d\)",
    "Choose the correct answer from the options given below:"),
  opts("(A) and (C) only", "(C) and (D) only", "(B) and (D) only", "(A) and (B) only"),
  ["B"],
  p("In hydrogen atom",
    r"\(E = -13.6 \times \frac{z^2}{n^2}\)",
    "So energy only depends on orbit number (n) so",
    r"\(1s \lt 2s = 2p \lt 3s = 3p = 3d\)"))

q(55, "Some Basic Concepts of Chemistry",
  p("Concentrated nitric acid is labelled as 75% by mass. The volume in mL of the solution which contains 30 g of nitric acid is ______.",
    "Given: Density of nitric acid solution is 1.25 g/mL."),
  opts("45", "32", "55", "40"),
  ["B"],
  p(r"\(M = \frac{\%(w/w) \times 10d}{\text{GMM}} = \frac{75 \times 10 \times 1.25}{63}\)",
    r"\(M = \frac{30 \times 1000}{63 \times V_{ml}} = \frac{75 \times 10 \times 1.25}{63}\)",
    r"\(V_{ml} = \frac{30 \times 1000}{75 \times 12.5} = 32\) ml."))

q(56, "Practical Chemistry",
  p("Identify the inorganic sulphides that are yellow in colour:",
    r"(A) \(\mathrm{(NH_4)_2S}\)", r"(B) \(\mathrm{PbS}\)", r"(C) \(\mathrm{CuS}\)", r"(D) \(\mathrm{As_2S_3}\)", r"(E) \(\mathrm{As_2S_5}\)",
    "Choose the correct answer from the options given below:"),
  opts("(A), (D) and (E) only", "(D) and (E) only", "(A) and (C) only", "(A) and (B) only"),
  ["A"],
  p(r"Yellow = \(\mathrm{As_2S_3}\), \(\mathrm{As_2S_5}\), Black – \(\mathrm{PbS}\), \(\mathrm{CuS}\)",
    r"White = \(\mathrm{(NH_4)_2S}\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 2)",
  note="Resonance takes (NH4)2S as white and keys option 2; NTA's key is option 1 (ammonium sulphide solution is yellow).")

q(57, "Haloalkanes and Haloarenes",
  p("The product B formed in the following reaction sequence is:",
    img(57, 4, (165, 1175, 615, 1255), "1-(4-methylphenyl)prop-1-ene treated with HCl gives A (major), then AgCN gives B (major)")),
  opts(img(57, 4, (200, 1280, 365, 1368), "1-(4-methylphenyl)propan-2-yl isocyanide"),
       img(57, 4, (400, 1252, 548, 1368), "1-(4-methylphenyl)ethyl cyanide"),
       img(57, 4, (575, 1280, 742, 1368), "1-(4-methylphenyl)propan-2-yl isocyanide"),
       img(57, 4, (778, 1252, 940, 1368), "1-(4-methylphenyl)propyl isocyanide")),
  ["D"],
  p(img(57, 5, (165, 125, 800, 258), "HCl adds to give the benzylic chloride A, which AgCN converts to the benzylic isocyanide B")))

at(5)

q(58, "Hydrocarbons",
  p("Identify product [A], [B] and [C] in the following reaction sequence.",
    r"\[\mathrm{CH_3{-}C{\equiv}CH \xrightarrow[H_2]{Pd/C} [A] \xrightarrow[(ii)\ Zn,\ H_2O]{(i)\ O_3} [B] + [C]}\]"),
  opts(r"[A]: \(\mathrm{CH_3CH_2CH_3}\), [B]: \(\mathrm{CH_3CHO}\), [C]: \(\mathrm{HCHO}\)",
       r"[A]: \(\mathrm{CH_3{-}CH{=}CH_2}\), [B]: \(\mathrm{CH_3CHO}\), [C]: \(\mathrm{CH_3CH_2OH}\)",
       r"[A]: \(\mathrm{CH_2{=}CH_2}\), [B]: \(\mathrm{H_3C{-}CO{-}CH_3}\), [C]: \(\mathrm{HCHO}\)",
       r"[A]: \(\mathrm{CH_3{-}CH{=}CH_2}\), [B]: \(\mathrm{CH_3CHO}\), [C]: \(\mathrm{HCHO}\)"),
  ["D"],
  p(r"\[\mathrm{CH_3{-}C{\equiv}CH \xrightarrow[H_2]{Pd/C} \underset{[A]}{CH_3{-}CH{=}CH_2} \xrightarrow[(ii)\ Zn,\ H_2O]{(i)\ O_3} \underset{[B]}{CH_3{-}CH{=}O} + \underset{[C]}{CH_2{=}O}}\]"))

q(59, "Equilibrium",
  p(r"Arrange the following in increasing order of solubility product: \(\mathrm{Ca(OH)_2}\), \(\mathrm{AgBr}\), \(\mathrm{PbS}\), \(\mathrm{HgS}\)"),
  opts(r"\(\mathrm{HgS \lt PbS \lt AgBr \lt Ca(OH)_2}\)", r"\(\mathrm{HgS \lt AgBr \lt PbS \lt Ca(OH)_2}\)",
       r"\(\mathrm{PbS \lt HgS \lt Ca(OH)_2 \lt AgBr}\)", r"\(\mathrm{Ca(OH)_2 \lt AgBr \lt HgS \lt PbS}\)"),
  ["A"],
  p(r"<table><tr><th></th><th>Salt</th><th>\(K_{sp}\)</th></tr>"
    r"<tr><td>1.</td><td>\(\mathrm{AgBr}\)</td><td>\(5 \times 10^{-13}\)</td></tr>"
    r"<tr><td>2.</td><td>\(\mathrm{HgS}\)</td><td>\(4 \times 10^{-53}\)</td></tr>"
    r"<tr><td>3.</td><td>\(\mathrm{PbS}\)</td><td>\(8 \times 10^{-28}\)</td></tr>"
    r"<tr><td>4.</td><td>\(\mathrm{Ca(OH)_2}\)</td><td>\(5.5 \times 10^{-6}\)</td></tr></table>"))

q(60, "Biomolecules",
  p("Match List I with List - II.",
    r"<table><tr><th colspan='2'>List - I (Saccharides)</th><th colspan='2'>List - II (Glycosidic-linkages found)</th></tr>"
    r"<tr><td>(A)</td><td>Sucrose</td><td>(I)</td><td>\(\alpha\ 1-4\)</td></tr>"
    r"<tr><td>(B)</td><td>Maltose</td><td>(II)</td><td>\(\alpha\ 1-4\) and \(\alpha\ 1-6\)</td></tr>"
    r"<tr><td>(C)</td><td>Lactose</td><td>(III)</td><td>\(\alpha\ 1-\beta\ 2\)</td></tr>"
    r"<tr><td>(D)</td><td>Amylopectin</td><td>(IV)</td><td>\(\beta\ 1-4\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)",
       "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"),
  ["C"],
  p(r"(A) Sucrose \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose + \(\beta\)-fructose",
    r"(B) Maltose (1,4-glycosidic) \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose",
    r"(C) Lactose (1,4-glycosidic) \(\xrightarrow{\mathrm{H_3O^+}}\) \(\beta\)-glucose + \(\beta\)-galactose",
    r"(D) Amylopectin (1,4 and 1,6-glycosidic linkage) \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose"))

at(6)

q(61, "Hydrocarbons",
  p(r"The total number of compounds from below when treated with hot \(\mathrm{KMnO_4}\) giving benzoic acid is",
    img(61, 6, (165, 145, 705, 432), "toluene, ethylbenzene, cumene, tert-butylbenzene, isobutylbenzene, 2-phenylpropan-2-ol, propylbenzene and 4,4'-dimethylbiphenyl")),
  opts("4", "5", "6", "3"),
  ["B"],
  p(img(61, 6, (170, 478, 800, 562), "toluene, ethylbenzene, cumene, isobutylbenzene and propylbenzene"),
    r"gives Benzoic acid with hot \(\mathrm{KMnO_4}\)."))

q(62, "Amines",
  p("Identify correct statements:",
    r"(A) Primary amines do not give diazonium salts when treated with \(\mathrm{NaNO_2}\) in acidic condition.",
    r"(B) Aliphatic and aromatic primary amines on heating with \(\mathrm{CHCl_3}\) and ethanolic KOH form carbylamines.",
    "(C) Secondary and tertiary amines also give carbylamine test.",
    "(D) Benzenesulfonyl chloride is known as Hinsberg's reagent.",
    "(E) Tertiary amines reacts with benzenesulfonyl chloride very easily.",
    "Choose the correct answer from the options given below:"),
  opts("(D) and (E) only", "(B) and (D) only", "(B) and (C) only", "(A) and (B) only"),
  ["B"],
  p(r"\(\mathrm{R{-}NH_2 \xrightarrow{NaNO_2/HCl} R{-}\overset{+}{N}{\equiv}N}\) (diazonium salt)",
    r"\(\mathrm{Ph{-}NH_2 \xrightarrow{CHCl_3/OH^-} Ph{-}NC}\)",
    img(62, 6, (170, 912, 545, 1018), "benzenesulfonyl chloride is known as Hinsberg reagent"),
    r"3° amine does not react with \(\mathrm{Ph{-}SO_2Cl}\)."))

q(63, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> According to the Law of Octaves, the elements were arranged in the increasing order of their atomic number.",
    "<strong>Statement (II):</strong> Meyer observed a periodically repeated pattern upon plotting physical properties of certain elements against their respective atomic numbers.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["D"],
  p("<strong>Statement (I):</strong> According to the Law of Octaves, the elements were arranged in the increasing order of their atomic mass.",
    "<strong>Statement (II):</strong> Meyer observed a periodically repeated pattern upon plotting physical properties of certain elements against their respective atomic weight."))

at(7)

q(64, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is",
    img(64, 7, (165, 148, 705, 275), "2-phenyl-3,5-dibromoheptane heated with excess KOH/EtOH")),
  opts("6-Phenylhepta-3,5-diene", "6-Phenylhepta-2,4-diene", "2-Phenylhepta-2,4-diene", "2-Phenylhepta-2,5-diene"),
  ["C"],
  p(img(64, 7, (165, 345, 780, 475), "double dehydrobromination gives the conjugated 2-phenylhepta-2,4-diene")))

q(65, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The purification method based on the following physical transformation is:",
    r"\[\underset{(x)}{\text{Solid}} \xrightarrow{\text{Heat}} \underset{(x)}{\text{Vapour}} \xrightarrow{\text{Cool}} \underset{(x)}{\text{Solid}}\]"),
  opts("Crystallization", "Distillation", "Sublimation", "Extraction"),
  ["C"],
  None)

q(66, "Solutions",
  p(r"Assume a living cell with 0.9% (w/w) of glucose solution (aqueous). This cell is immersed in another solution having equal mole fraction of glucose and water.",
    "(Consider the data upto first decimal place only)",
    "The cell will:"),
  opts("show no change in volume since solution is 0.9% (w/w)", "swell up since solution is 1% (w/w)",
       "shrink since solution is 0.5% (w/w)",
       "shrink since solution is 0.45% (w/w) as a result of association of glucose molecules (due to hydrogen bonding)"),
  ["A"],
  p("As % (w/w) of another solution is higher than cell solution so cell shrink.",
    "% (w/w) of another solution is higher than 0.5 so no perfect option matching."),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="With equal mole fractions the outer solution is about 91% glucose by mass, so the cell shrinks and no option is right; Resonance says Bonus, NTA's key is option 1.")

q(67, "Biomolecules",
  p("Identify correct conversion during acidic hydrolysis from the following:",
    "(A) starch gives galactose.",
    "(B) cane sugar gives equal amount of glucose and fructose.",
    "(C) milk sugar gives glucose and galactose.",
    "(D) amylopectin gives glucose and fructose.",
    "(E) amylose gives only glucose.",
    "Choose the correct answer from the options given below:"),
  opts("(A), (B) and (C) only", "(B), (C) and (D) only", "(B), (C) and (E) only", "(C), (D) and (E) only"),
  ["C"],
  p(r"Starch \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose",
    r"Cane sugar (Sucrose) \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose + \(\beta\)-fructose (1 : 1)",
    r"Milk sugar (Lactose) \(\xrightarrow{\mathrm{H_3O^+}}\) \(\beta\)-glucose + \(\beta\)-galactose",
    r"Amylopectin \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose",
    r"Amylose \(\xrightarrow{\mathrm{H_3O^+}}\) \(\alpha\)-glucose"))

at(8)

q(68, "Chemical Kinetics",
  p("Consider an elementary reaction",
    r"\(\mathrm{A(g) + B(g) \rightarrow C(g) + D(g)}\)",
    r"If the volume of reaction mixture is suddenly reduced to \(\frac{1}{3}\) of its initial volume, the reaction rate will become 'x' times of the original reaction rate. The value of x is:"),
  opts(r"\(\frac{1}{9}\)", "3", r"\(\frac{1}{3}\)", "9"),
  ["D"],
  p(r"\(r_1 = k\left(\frac{n_A}{V}\right)\left(\frac{n_B}{V}\right)\)",
    r"\(r_2 = k\left(\frac{3n_A}{V}\right)\left(\frac{3n_B}{V}\right)\)",
    r"\(\frac{r_2}{r_1} = 9\)",
    "So rate of reaction becomes 9 times of initial rate."))

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong>",
    img(69, 8, (303, 568, 370, 640), "methylcyclobutane"),
    "and",
    img(69, 8, (426, 578, 634, 618), "pent-2-ene"),
    "are isomeric compounds.",
    "<strong>Statement (II):</strong>",
    img(69, 8, (310, 632, 562, 683), "pentan-1-amine"),
    "and",
    img(69, 8, (608, 642, 832, 682), "N-ethylpropan-1-amine"),
    "are functional group isomers.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["C"],
  p(img(69, 8, (160, 766, 970, 882), "methylcyclobutane and pent-2-ene are isomers; pentan-1-amine and N-ethylpropan-1-amine are functional group isomers")))

q(70, "Coordination Compounds",
  p("Match List I with List - II.",
    r"<table><tr><th colspan='2'>List - I (Complex)</th><th colspan='2'>List - II (Hybridisation of central metal ion)</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{[CoF_6]^{3-}}\)</td><td>(I)</td><td>\(d^2sp^3\)</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{[NiCl_4]^{2-}}\)</td><td>(II)</td><td>\(sp^3\)</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{[Co(NH_3)_6]^{3+}}\)</td><td>(III)</td><td>\(sp^3d^2\)</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{[Ni(CN)_4]^{2-}}\)</td><td>(IV)</td><td>\(dsp^2\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(I), (B)-(IV), (C)-(III), (D)-(II)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"),
  ["C"],
  p(r"<table><tr><th colspan='2'>List - I (Complex)</th><th colspan='2'>List - II (Hybridisation of central metal ion)</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{[CoF_6]^{3-}}\)</td><td>(I)</td><td>\(sp^3d^2\)</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{[NiCl_4]^{2-}}\)</td><td>(II)</td><td>\(sp^3\)</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{[Co(NH_3)_6]^{3+}}\)</td><td>(III)</td><td>\(d^2sp^3\)</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{[Ni(CN)_4]^{2-}}\)</td><td>(IV)</td><td>\(dsp^2\)</td></tr></table>"))

at(9)

q(71, "The p-Block Elements",
  p(r"A group 15 element forms \(d\pi - d\pi\) bond with transition metals. It also forms hydride, which is a strongest base among the hydrides of other group members that form \(d\pi - d\pi\) bond. The atomic number of the element is ______."),
  [], {"value": 15, "tolerance": 0},
  p(r"\(15^{th}\) group – N P As Sb Bi",
    r"Only P, As, Sb, Bi can form \(d\pi - d\pi\) bond.",
    r"Hydride \(\Rightarrow\) \(\mathrm{PH_3}\), \(\mathrm{AsH_3}\), \(\mathrm{SbH_3}\), \(\mathrm{BiH_3}\)",
    r"\(\mathrm{PH_3}\) is most basic",
    "So, atomic number of P = 15",
    "Ans. = 15"))

q(72, "Electrochemistry",
  p("Electrolysis of 600 mL aqueous solution of NaCl for 5 min changes the pH of the solution to 12. The current in Amperes used for the given electrolysis is ______. (Nearest integer)."),
  [], {"value": 2, "tolerance": 0},
  p(r"Initial pH of solution = 7 & \(\mathrm{[H^+]} = 10^{-7}\)",
    r"Final pH of solution = 12 \(\Rightarrow\) pOH = 2 so \(\mathrm{[OH^-]} = 10^{-2}\)",
    "At cathode",
    r"\(\mathrm{2H_2O(l) + 2e^- \longrightarrow H_2(g) + 2OH^-}\)",
    r"\(6 \times 10^{-3}\) mole of \(\mathrm{e^-}\) for \(10^{-2} \times 0.6\) mole of \(\mathrm{OH^-}\)",
    r"charge (q) = it = \(i \times 5 \times 60 = [6 \times 10^{-3}] \times 96500\)",
    r"I = 1.93 A",
    "Ans. = 2"))

q(73, "Chemical Bonding and Molecular Structure",
  p("Total number of molecules/species from following which will be paramagnetic is",
    r"\(\mathrm{O_2}\), \(\mathrm{O_2^+}\), \(\mathrm{O_2^-}\), \(\mathrm{NO}\), \(\mathrm{NO_2}\), \(\mathrm{CO}\), \(\mathrm{K_2[NiCl_4]}\), \(\mathrm{[Co(NH_3)_6]Cl_3}\), \(\mathrm{K_2[Ni(CN)_4]}\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"Paramagnetic species = \(\mathrm{O_2}\), \(\mathrm{O_2^+}\), \(\mathrm{O_2^-}\), \(\mathrm{NO}\), \(\mathrm{NO_2}\), \(\mathrm{K_2[NiCl_4]}\)",
    r"Diamagnetic species = \(\mathrm{CO}\), \(\mathrm{[Co(NH_3)_6]Cl_3}\), \(\mathrm{K_2[Ni(CN)_4]}\)",
    "Ans = 6"))

q(74, "The d- and f-Block Elements",
  p(r"The spin only magnetic moment \((\mu)\) value (B.M.) of the compound with strongest oxidising power among \(\mathrm{Mn_2O_3}\), \(\mathrm{TiO}\) and \(\mathrm{VO}\) is ______ B.M. (Nearest integer)."),
  [], {"value": 5, "tolerance": 0},
  p(r"Strong oxidising agent = \(\mathrm{Mn_2O_3}\)",
    r"\(\mathrm{Mn^{2+}} = 3d^5\,4s^0\)",
    "No. of unpaired electron = 5",
    r"\(\mu = \sqrt{30} = 5.47\) BM",
    "Ans = 5"),
  note="The source's working is wrong: Mn in Mn2O3 is Mn³⁺ (3d⁴, 4 unpaired electrons), so μ = √24 ≈ 4.90 BM, which still rounds to 5. (Five unpaired electrons would give √35 ≈ 5.92, not √30.)")

q(75, "Thermodynamics",
  p(r"Consider the following data:",
    r"Heat of formation of \(\mathrm{CO_2(g)} = -393.5\) kJ mol\(^{-1}\)",
    r"Heat of formation of \(\mathrm{H_2O(l)} = -286.0\) kJ mol\(^{-1}\)",
    r"Heat of combustion of benzene \(= -3267.0\) kJ mol\(^{-1}\)",
    r"The heat of formation of benzene is ______ kJ mol\(^{-1}\) (Nearest integer)"),
  [], {"value": 48, "tolerance": 0},
  p(r"\(\mathrm{C_6H_6 + O_2(g) \longrightarrow 6CO_2(g) + 3H_2O(l)}\) \(\Delta H^\circ_C = -3267\) kJ/mol",
    r"\(\Delta H_C = 6\Delta H_F(\mathrm{CO_2,g}) + 3\Delta H_F(\mathrm{H_2O,l}) - \Delta H_F(\mathrm{C_6H_6}) - \Delta H_F(\mathrm{O_2,g})\)",
    r"\(-3267 = 6(-393.5) + 3(-286) - \Delta H_F(\mathrm{C_6H_6})\)",
    r"\(\Delta H_F(\mathrm{C_6H_6}) = -3219 + 3267 = 48\) kJ/mol."))

paper.save()
