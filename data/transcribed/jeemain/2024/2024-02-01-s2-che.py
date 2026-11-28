"""1 Feb 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-02-01-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(31, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Lassaigne's test is used for detection of :"),
  opts("Nitrogen, Sulphur and Phosphorous only",
       "Nitrogen, Sulphur, Phosphorous and halogens",
       "Phosphorous and halogens only",
       "Nitrogen and Sulphur only"),
  ["B"],
  p("Nitrogen, sulphur, halogens and phosphorus present in an organic compound are detected by Lassaigne's test."))

q(32, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement (I):</strong> \(\mathrm{SiO_2}\) and \(\mathrm{GeO_2}\) are acidic while SnO and PbO are amphoteric in nature.",
    r"<strong>Statement (II):</strong> Allotropic forms of carbon are due to property of catenation and p\(\pi\)-d\(\pi\) bond formation.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>statement I</strong> and <strong>statement II</strong> are false",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are true",
       "<strong>Statement I</strong> is false but <strong>statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>statement II</strong> is false"),
  ["D"],
  p(r"\(\mathrm{SnO,\ PbO,\ SnO_2,\ PbO_2}\) : Amphoteric",
    r"\(\mathrm{CO_2,\ SiO_2,\ GeO_2,\ GeO}\) : Acidic",
    "CO : Neutral",
    r"p\(\pi\)-d\(\pi\) bonding is not possible between two carbon atoms hence <strong>Statement I</strong> is true but <strong>Statement II</strong> is false."))

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The set of meta directing functional groups from the following sets is:"),
  opts(r"\(\mathrm{-NO_2,\ -NH_2,\ -COOH,\ -COOR}\)",
       r"\(\mathrm{-NO_2,\ -CHO,\ -SO_3H,\ -COR}\)",
       r"\(\mathrm{-CN,\ -NH_2,\ -NHR,\ -OCH_3}\)",
       r"\(\mathrm{-CN,\ -CHO,\ -NHCOCH_3,\ -COOR}\)"),
  ["B"],
  p(r"\(\mathrm{-NO_2,\ -CHO,\ -SO_3H,\ -COR,\ -CN,\ -COOR}\) are having \(-R\) effect hence meta directing for incoming electrophile. \(\mathrm{-NH_2,\ -NHCOCH_3}\) are having \(+R\) effect."))

q(34, "The d- and f-Block Elements",
  p("Given below are two statements: one is labeled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A):</strong> In aqueous solutions \(\mathrm{Cr^{2+}}\) is reducing while \(\mathrm{Mn^{3+}}\) is oxidising in nature.",
    "<strong>Reason (R):</strong> Extra stability to half filled electronic configuration is observed than incompletely filled electronic configuration.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>.",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false.",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>.",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true."),
  ["A"],
  p(r"\(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{3+}}\) both has 3d<sup>4</sup>4s<sup>0</sup> configuration.",
    r"\(\mathrm{Cr^{2+}}\) is reducing as its configuration changes from d<sup>4</sup> to d<sup>3</sup> having a half filled t<sub>2g</sub> level and change from \(\mathrm{Mn^{3+}}\) to \(\mathrm{Mn^{2+}}\) results in the half filled d<sup>5</sup> configuration which has extra stability.",
    "Hence <strong>A</strong> and <strong>R</strong> both are true and <strong>R</strong> is correct explanation of <strong>A</strong>."))

at(10)

q(35, "The p-Block Elements",
  p("The strongest reducing agent among the following is:"),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{BiH_3}\)", r"\(\mathrm{PH_3}\)", r"\(\mathrm{SbH_3}\)"),
  ["B"],
  p(r"Reducing character of the hydrides increases on moving down in the 15<sup>th</sup> group hence Ammonia is only a mild reducing agent while \(\mathrm{BiH_3}\) is strongest reducing agent."))

q(36, "Haloalkanes and Haloarenes",
  p(img(36, 10, (180, 270, 680, 320), r"C2H5Br with alc. KOH gives A, A with Br2/CCl4 gives B, B with excess KCN gives C, C with excess H3O+ gives D"),
    "Acid D formed in above reaction is:"),
  opts("Malonic acid", "Oxalic acid", "Gluconic acid", "Succinic acid"),
  ["D"],
  p(img(36, 10, (180, 425, 640, 650), "ethyl bromide with alc. KOH gives ethene, with Br2/CCl4 gives BrH2C-CH2Br, with excess KCN gives NCH2C-CH2CN, with H3O+ gives succinic acid HOOC-CH2CH2-COOH")))

q(37, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements :",
    r"<strong>Statement (I):</strong> A \(\pi\) bonding MO has lower electron density above and below the inter-nuclear axis.",
    r"<strong>Statement (II):</strong> The \(\pi^*\) antibonding MO has a node between the nuclei.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("<strong>Statement I</strong> is true but <strong>statement II</strong> is false",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are true",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are false",
       "<strong>Statement I</strong> is false but <strong>statement II</strong> is true"),
  ["D"],
  p(img(37, 10, (180, 930, 630, 1105), r"Two p orbitals combining side by side in phase give the pi 2p bonding MO; combining out of phase give the pi* antibonding MO, which has a node between the nuclei"),
    "Hence <strong>statement I</strong> is false and <strong>statement II</strong> is true"))

q(38, "Hydrocarbons",
  p("In the given reactions identify A and B",
    img(38, 10, (215, 1180, 600, 1250), "H2 + A with Pd/C gives cis-2-pentene (CH3 and C2H5 on the same side of C=C)"),
    r"\(\mathrm{CH_3-C\equiv C-CH_3 + H_2}\) \(\xrightarrow{\text{Na/Liquid NH}_3}\) &ldquo;B&rdquo;"),
  opts("A : n-Pentane, B : trans-2-butene",
       "A : n-Pentane, B : Cis-2-butene",
       "A : 2-Pentyne, B : trans-2-butene",
       "A : 2-Pentyne, B : Cis-2-butene"),
  ["C"],
  p(img(38, 11, (180, 125, 660, 385), "A = 2-pentyne (H3C-C triple bond C-CH2-CH3) with H2 over Pd/C gives cis-2-pentene; B = 2-butyne with Na/NH3(l) gives trans-2-butene")))

at(11)

q(39, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> Both metals and non-metals exist in p and d-block elements",
    "<strong>Statement (II):</strong> Non-metals have higher ionization enthalpy and higher electronegativity than the metals.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("<strong>Statement I</strong> is false but <strong>statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>statement II</strong> is false",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are false",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are true"),
  ["A"],
  p("d block does not contain any non-metal.",
    "Non-metallic character, ionisation enthalpy, electronegativity increases on moving left to right in a period and decreases on moving down the group."))

q(40, "Coordination Compounds",
  p("Given below are two statements :",
    r"<strong>Statement I:</strong> Dimethyl glyoxime forms a six membered covalent chelate when treated with \(\mathrm{NiCl_2}\) solution in presence of \(\mathrm{NH_4OH}\).",
    "<strong>Statement II:</strong> Prussian blue precipitate contains iron both in (+2) and (+3) oxidation states.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true"),
  ["A"],
  p(r"Dimethyl glyoxime forms a six-membered chelate via hydrogen bonding/noncovalent force when treated with \(\mathrm{NiCl_2}\) solution in presence of \(\mathrm{NH_4OH}\).",
    r"Prussian blue precipitate is \(\mathrm{Fe_4[Fe(CN)_6]_3}\) has Fe at +3 as well as +2 oxidation state. Where ionisation sphere is \(\mathrm{Fe^{3+}}\) and coordination sphere has \(\mathrm{Fe^{2+}}\)."))

q(41, "The d- and f-Block Elements",
  p("Which of the following compounds show colour due to d-d transition?"),
  opts(r"\(\mathrm{CuSO_4.5H_2O}\)", r"\(\mathrm{K_2CrO_4}\)", r"\(\mathrm{KMnO_4}\)", r"\(\mathrm{K_2Cr_2O_7}\)"),
  ["A"],
  p(r"\(\mathrm{Cu^{2+}}\) : 3d<sup>9</sup>4s<sup>0</sup>",
    r"\(\mathrm{CuSO_4.5H_2O}\) shows blue colour due to d&ndash;d transition.",
    "Compounds given in option (2), (3) and (4) show colour due to LMCT (ligand to metal charge transfer)."))

q(42, "Coordination Compounds",
  p(r"\(\mathrm{[Co(NH_3)_6]^{3+}}\) and \(\mathrm{[CoF_6]^{3-}}\) are respectively known as :"),
  opts("Spin free Complex, Spin paired Complex",
       "Inner orbital Complex, Spin paired Complex",
       "Spin paired Complex, Spin free Complex",
       "Outer orbital Complex, inner orbital Complex"),
  ["C"],
  p(r"\(\mathrm{Co^{3+}}\) : 3d<sup>6</sup>4s<sup>0</sup>",
    r"With \(\mathrm{NH_3}\), pairing will take place \(\Rightarrow\) Spin paired complex",
    r"With \(\mathrm{F^-}\), no pairing will take place \(\Rightarrow\) Spin free complex."))

at(12)

q(43, "Alcohols, Phenols and Ethers",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>.",
    '<table><tr><th colspan="2">List-I<br>Reactants</th><th colspan="2">List-II<br>Product</th></tr>'
    r'<tr><td>(A)</td><td>Phenol, Zn/\(\Delta\)</td><td>(i)</td><td>Salicylaldehyde</td></tr>'
    r'<tr><td>(B)</td><td>Phenol, \(\mathrm{CHCl_3}\), NaOH, HCl</td><td>(ii)</td><td>Salicylic acid</td></tr>'
    r'<tr><td>(C)</td><td>Phenol, \(\mathrm{CO_2}\), NaOH, HCl</td><td>(iii)</td><td>Benzene</td></tr>'
    r'<tr><td>(D)</td><td>Phenol, Conc. \(\mathrm{HNO_3}\)</td><td>(iv)</td><td>Picric acid</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the option given below :"),
  opts("(A)-(III), (B)-(IV), (C)-(I), (D)-(II)",
       "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)",
       "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"),
  ["B"],
  p(img(43, 12, (180, 521, 620, 1070), "Phenol with Zn/heat gives benzene (A); phenol with (i) CHCl3, NaOH (ii) HCl gives salicylaldehyde (B); phenol with (i) CO2, NaOH (ii) HCl gives salicylic acid (C); phenol with conc. HNO3 gives picric acid, 2,4,6-trinitrophenol (D)")))

q(44, "Alcohols, Phenols and Ethers",
  p("Which among the following has highest boiling point?"),
  opts(r"\(\mathrm{CH_3CH_2CH_2CHO}\)", r"\(\mathrm{CH_3CH_2CH_2CH_2-OH}\)", r"\(\mathrm{H_5C_2-O-C_2H_5}\)", r"\(\mathrm{CH_3CH_2CH_2CH_3}\)"),
  ["B"],
  p(r"\(\mathrm{CH_3-CH_2-CH_2-CH_2-OH}\) will have highest boiling point due to intermolecular H-bonding."))

q(45, "The d- and f-Block Elements",
  p(r"The transition metal having highest 3<sup>rd</sup> ionization enthalpy is :"),
  opts("Fe", "Mn", "Cr", "V"),
  ["B"],
  p(r"Mn: 3d<sup>5</sup>4s<sup>2</sup>",
    r"\(\mathrm{Mn^{2+}}\): 3d<sup>5</sup>4s<sup>0</sup>",
    r"Electron removal will be most difficult from \(\mathrm{Mn^{2+}}\) due to half-filled configuration of \(\mathrm{Mn^{2+}}\) ions."))

at(13)

q(46, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The functional group that shows negative resonance effect is :"),
  opts(r"\(\mathrm{-COOH}\)", r"\(\mathrm{-NH_2}\)", r"\(\mathrm{-OR}\)", r"\(\mathrm{-OH}\)"),
  ["A"],
  p(r"\(\mathrm{-C(=O)-OH}\) group shows \(-M\) effect."))

q(47, "Chemical Bonding and Molecular Structure",
  p("Select the compound from the following that will show intramolecular hydrogen bonding."),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{C_2H_5OH}\)",
       img(47, 13, (962, 302, 1090, 385), "2-nitrophenol: benzene ring with adjacent NO2 and OH groups")),
  ["D"],
  p(img(47, 13, (180, 406, 480, 530), "2-nitrophenol with the OH hydrogen bonded to an oxygen of the neighbouring NO2 group, labelled intramolecular H-bonding")))

q(48, "Haloalkanes and Haloarenes",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>.",
    '<table><tr><th colspan="2">List-I<br>Compound</th><th colspan="2">List-II<br>Use</th></tr>'
    '<tr><td>(A)</td><td>Carbon tetrachloride</td><td>(i)</td><td>Paint remover</td></tr>'
    '<tr><td>(B)</td><td>Methylene chloride</td><td>(ii)</td><td>Refrigerators and air conditioners</td></tr>'
    '<tr><td>(C)</td><td>DDT</td><td>(iii)</td><td>Fire extinguisher</td></tr>'
    '<tr><td>(D)</td><td>Freons</td><td>(iv)</td><td>Non Biodegradable insecticide</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)",
       "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)"),
  ["D"],
  p("A : Carbon tetrachloride is used in fire extinguisher.",
    "B : Methylene chloride is used in paint remover.",
    "C : DDT is example of Non-biodegradable insecticide.",
    "D : Freons are used in refrigerators and air conditioners."))

q(49, "Equilibrium",
  p("Solubility of calcium phosphate (molecular mass, M) in water is W g per 100 mL at 25&deg;C. Its solubility product at 25&deg;C will approximately."),
  opts(r"\(10^7 \left(\frac{W}{M}\right)^3\)", r"\(10^3 \left(\frac{W}{M}\right)^5\)",
       r"\(10^7 \left(\frac{W}{M}\right)^5\)", r"\(10^5 \left(\frac{W}{M}\right)^5\)"),
  ["C"],
  p(r"Solubility \(= \left(\frac{10W}{M}\right)\ \frac{\text{mol}}{\text{lit}}\)",
    r"\(K_{sp} = 108\,(s)^5\)",
    r"\(K_{sp} = 108\,(10)^5 \times \left(\frac{W}{M}\right)^5 \approx 10^7 \left(\frac{W}{M}\right)^5\)"))

at(14)

q(50, "Structure of Atom",
  p("The number of radial node/s for 3p orbital is :"),
  opts("4", "3", "1", "2"),
  ["C"],
  p(r"No. of radial nodes \(= n - l - 1 = 3 - 1 - 1 = 1\)"))

q(51, "Electrochemistry",
  p("Consider the following redox reaction :",
    r"\(\mathrm{MnO_4^- + H^+ + H_2C_2O_4 \rightleftharpoons Mn^{2+} + H_2O + CO_2}\)",
    r"The standard reduction potentials are given below (\(E^\circ_{red}\)) :",
    r"\(E^\circ_{\mathrm{MnO_4^-/Mn^{2+}}} = +1.51\ \mathrm{V}\)",
    r"\(E^\circ_{\mathrm{CO_2/H_2C_2O_4}} = -0.49\ \mathrm{V}\)",
    r"If the equilibrium constant of the above reaction is given as \(K_{eq} = 10^x\), then the value of x = ______. (nearest integer)"),
  [], {"value": 338, "tolerance": 0},
  p(r"\(E^\circ_{cell} = (1.51) + 0.49 = 2.0\ \mathrm{V}\)",
    r"\(0 = 2 - \frac{0.0591}{10}\log K\)",
    r"\(\log K = 338.409\)",
    r"\(K = 10^{338.409}\)",
    "Nearest integer = 338"))

q(52, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Following Kjeldahl's method, 1g of organic compound released ammonia, that neutralised 10 mL of 2M \(\mathrm{H_2SO_4}\). The percentage of nitrogen in the compound is ______ %."),
  [], {"value": 56, "tolerance": 0},
  p(r"Moles of \(\mathrm{H_2SO_4} = \frac{10 \times 2}{1000} = 0.02\)",
    r"Moles of \(\mathrm{NH_3} = 0.04\)",
    "Moles of N = 0.04",
    "Mass of N = 0.56 gm",
    "% by mass of N = 56%"))

q(53, "Some Basic Concepts of Chemistry",
  p(r"10 mL of gaseous hydrocarbon of combustion gives 40 mL of \(\mathrm{CO_2(g)}\) and 50 mL of water vapour. Total number of carbon and hydrogen atoms in the hydrocarbon is ______."),
  [], {"value": 14, "tolerance": 0},
  p(r"Number of carbon atoms \(= \frac{40}{10} = 4\)",
    r"Number of H-atoms \(= \frac{50 \times 2}{10} = 10\)",
    "Total atoms = (4 + 10) = 14"))

q(54, "Thermodynamics",
  p(r"For a certain reaction at 300 K, K = 10, then \(\Delta G^\circ\) for the same reaction is &ndash;_____ \(\times 10^{-1}\) kJ mol<sup>&ndash;1</sup>. (Given R = 8.314 JK<sup>&ndash;1</sup> mol<sup>&ndash;1</sup>)"),
  [], {"value": 57, "tolerance": 0},
  p(r"\(\Delta G^\circ = -(2.303)(8.314)(300)\log K\)",
    r"\(= -(2.303)(8.314)(300)\)",
    r"\(= -5744\ \mathrm{J}\)",
    r"\(= -5.744\ \mathrm{kJ}\)",
    r"\(= -57.44 \times 10^{-1}\ \mathrm{kJ}\)"))

at(15)

q(55, "Amines",
  p("Number of compounds which give reaction with Hinsberg's reagent is _______.",
    img(55, 15, (180, 138, 780, 495), "Ten compounds: benzenediazonium chloride; dibenzamide (PhCO-NH-COPh); aniline; N-phenylpiperidine; N-methylbenzylamine; trimethylamine; ethane-1,2-diamine; piperidine (N-H); pyridine; propylamine; urea")),
  [], {"value": 5, "tolerance": 0},
  p(r"1&deg; and 2&deg; amines will give reaction with Hinsberg reagent. Compounds which give reaction with Hinsberg reagent are",
    img(55, 15, (180, 572, 440, 795), "Reactive compounds: (1) Ph-NH2, (2) Ph-CH2-NH-CH3, (3) NH2-CH2-CH2-NH2, (4) piperidine, (5) CH3-CH2-CH2-NH2")))

q(56, "Electrochemistry",
  p(r"The amount of electricity in Coulomb required for the oxidation of 1 mol of \(\mathrm{H_2O}\) to \(\mathrm{O_2}\) is _____ \(\times 10^5\) C."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{2H_2O \rightarrow O_2 + 4H^+ + 4e^-}\)",
    "Mole of electron = 2",
    r"Charge \(= 2 \times 96500\ \mathrm{C}\)",
    r"\(= 1.93 \times 10^5\ \mathrm{C}\)",
    "Nearest integer = 2"))

q(57, "Hydrocarbons",
  p("Total number of isomeric compounds (including stereoisomers) formed by monochlorination of 2-methylbutane is _____."),
  [], {"value": 6, "tolerance": 0},
  p("4 structural isomers are obtained out of which 2 are optically active.",
    r"\(\Rightarrow\) Total 6 isomers are obtained."))

q(58, "Biomolecules",
  p("The number of tripeptides formed by three different amino acids using each amino acid once is _____."),
  [], {"value": 6, "tolerance": 0},
  p(img(58, 15, (185, 1255, 360, 1350), "Three boxes in a row for the three positions of the tripeptide; the first can be filled in 3 ways, the second in 2 ways, the last in 1 way"),
    r"Answer \(= 3 \times 2 \times 1 = 6\)"))

at(16)

q(59, "Solutions",
  p(r"Mass of ethylene glycol (antifreeze) to be added to 18.6 kg of water to protect the freezing point at &ndash;24&deg;C is ______ kg (Molar mass in g mol<sup>&ndash;1</sup> for ethylene glycol 62, \(K_f\) of water = 1.86 K kg mol<sup>&ndash;1</sup>)"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\Delta T_f = K_f(m)\)",
    r"\(24 = 1.86 \times \frac{\text{moles}}{18.6}\)",
    "Moles = 240",
    r"Mass = 240 \(\times\) 62 = 14880 gm = 14.88 kg",
    "Nearest integer = 15"))

q(60, "Chemical Kinetics",
  p("The following data were obtained during the first order thermal decomposition of a gas A at constant volume :",
    r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\)",
    '<table><tr><th>S.No.</th><th>Time/s</th><th>Total pressure/(atm)</th></tr>'
    '<tr><td>1.</td><td>0</td><td>0.1</td></tr><tr><td>2.</td><td>115</td><td>0.28</td></tr></table>',
    r"The rate constant of the reaction is ____ \(\times 10^{-2}\ \mathrm{s^{-1}}\) (nearest integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(K = \frac{2.303}{115}\log\left(\frac{0.3 - 0.1}{0.3 - 0.28}\right)\)",
    r"\(K = \frac{2.303}{115}\log\left(\frac{0.2}{0.02}\right) = \frac{2.303}{115}\log 10\)",
    r"\(= \frac{2.303}{115} = 0.02002\)",
    r"\(= 2 \times 10^{-2}\ \mathrm{sec^{-1}}\)",
    "Answer = 2"))

paper.save()
