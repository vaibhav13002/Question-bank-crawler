"""1 Feb 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-02-01-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(8)

q(31, "Chemical Bonding and Molecular Structure",
  p(r"Given below are two statements : one is labeled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> \(\mathrm{PH_3}\) has lower boiling point than \(\mathrm{NH_3}\).",
    r"<strong>Reason (R) :</strong> In liquid state \(\mathrm{NH_3}\) molecules are associated through van der Waal’s forces, but \(\mathrm{PH_3}\) molecules are associated through hydrogen bonding.",
    r"In the light of above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts(r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>.",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>.",
       r"<strong>(A)</strong> is correct but <strong>(R)</strong> is not correct.",
       r"<strong>(A)</strong> is not correct but <strong>(R)</strong> is correct."),
  ["C"],
  p(r"\(\mathrm{PH_3}\) has lower boiling point than \(\mathrm{NH_3}\) due to lower electronegativity of larger \(\mathrm{PH_3}\) molecules. They are unable to form hydrogen bonds among themselves."))

q(32, "Coordination Compounds",
  p("Which of the following complex is homoleptic?"),
  opts(r"\(\mathrm{[Co(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{[Ni(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Fe(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{[Ni(CN)_4]^{2-}}\)"),
  ["D"],
  p(r"Homoleptic complexes are compounds in which all the ligands attached to metal centre are the same.",
    r"e.g., \(\mathrm{[Ni(CN)_4]^{2-}}\)"))

at(9)

q(33, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List - I with List - II.",
    "<table><tr><th colspan='2'>List - I (Reactions)</th><th colspan='2'>List - II (Reagents)</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{CH_3(CH_2)_5-C(=O)-OC_2H_5 \rightarrow CH_3(CH_2)_5CHO}\)</td><td>(i)</td><td>\(\mathrm{CH_3MgBr}\), \(\mathrm{H_2O}\)</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{C_6H_5COC_6H_5 \rightarrow C_6H_5CH_2C_6H_5}\)</td><td>(ii)</td><td>Zn(Hg) and conc. HCl</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{C_6H_5CHO \rightarrow C_6H_5CH(OH)CH_3}\)</td><td>(iii)</td><td>\(\mathrm{NaBH_4}\), \(\mathrm{H^+}\)</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{CH_3COCH_2COOC_2H_5 \rightarrow CH_3CH(OH)CH_2COOC_2H_5}\)</td><td>(iv)</td><td>DIBAL-H, \(\mathrm{H_2O}\)</td></tr></table>",
    "Choose the correct answer from the options given below."),
  opts("(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)",
       "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"),
  ["C"],
  p(r"\(\mathrm{CH_3(CH_2)_5-C(=O)-OC_2H_5 \xrightarrow{DIBAL-H} CH_3(CH_2)_5CHO + C_2H_5OH}\)",
    r"\(\mathrm{C_6H_5COC_6H_5 \xrightarrow[Conc.\ HCl]{Zn(Hg)\ and} C_6H_5CH_2C_6H_5}\)",
    r"\(\mathrm{C_6H_5CHO \xrightarrow{CH_3MgBr,\ H_2O} C_6H_5CH(OH)CH_3}\)",
    r"\(\mathrm{CH_3COCH_2COOC_2H_5 \xrightarrow{NaBH_4/H^+} CH_3CH(OH)CH_2COOC_2H_5}\)"))

q(34, "Solutions",
  p(r"We have three aqueous solutions of NaCl labeled as ‘A’, ‘B’ and ‘C’ with concentration 0.1 M, 0.01 M and 0.001 M, respectively. The value of van’t Hoff factor (i) for these solutions will be in the order :"),
  opts(r"\(i_A \gt i_B \gt i_C\)", r"\(i_A \lt i_B \lt i_C\)", r"\(i_A = i_B = i_C\)", r"\(i_A \lt i_C \lt i_B\)"),
  ["C"],
  p("For strong electrolyte i does not depends on concentration."))

q(35, "Redox Reactions",
  p("Which of the following reactions are disproportionation reactions?",
    r"(A) \(\mathrm{Cu^+ \rightarrow Cu^{2+} + Cu}\)",
    r"(B) \(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)",
    r"(C) \(\mathrm{3KMnO_4 \rightarrow K_2MnO_4 + MnO_2 + O_2}\)",
    r"(D) \(\mathrm{2MnO_4^- + 3Mn^{2+} + 2H_2O \rightarrow 5MnO_2 + 4H^+}\)",
    "Choose the correct answer from the options given below."),
  opts("(B), (C), (D)", "(A), (D)", "(A), (B)", "(A), (B), (C)"),
  ["C"],
  p("Disproportionation reaction is a reaction in which, the same element is simultaneously oxidised and reduced.",
    img(35, 10, (180, 140, 640, 590), "Oxidation and reduction brackets drawn over each reaction: (A) Cu+ is both oxidised to Cu2+ and reduced to Cu0; (B) Mn(+6) in MnO4 2- is oxidised to +7 and reduced to +4; (C) KMnO4 (+7) goes to K2MnO4 (+6) and MnO2 (+4), reduced only; (D) MnO4- (+7) and Mn2+ both give MnO2 (+4)")))

at(10)

q(36, "Hydrocarbons",
  p("Which of the following compound will most easily be attacked by an electrophile?"),
  opts(img(36, 10, (213, 633, 340, 705), "chlorobenzene"),
       img(36, 10, (470, 640, 540, 705), "benzene"),
       img(36, 10, (727, 633, 860, 705), "toluene (methylbenzene)"),
       img(36, 10, (960, 633, 1090, 705), "phenol")),
  ["D"],
  p(img(36, 10, (180, 745, 260, 850), "phenol"),
    r"Phenol is most easily attacked by an electrophile because of presence of –OH group which increases electron density at ortho and para position mainly.",
    img(36, 10, (180, 895, 260, 995), "chlorobenzene"),
    r"Here, chlorine atom shows +R effect o-, p-directive.",
    r"But deactivate benzene ring.",
    r"–OH and \(\mathrm{–CH_3}\) are activating and ortho para directing groups.",
    r"–OH activates more than \(\mathrm{–CH_3}\)."))

q(37, "Amines",
  p(r"Given below are two statements :",
    r"<strong>Statement (I) :</strong> The \(\mathrm{NH_2}\) group in Aniline is ortho and para directing and a powerful activating group.",
    r"<strong>Statement (II) :</strong> Aniline does not undergo Friedel-Craft’s reaction (alkylation and acylation). In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts(r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect"),
  ["A"],
  p(r"• \(\mathrm{NH_2}\) group in aniline is ortho and para directing and a powerful activating group due to its strong electron donating nature.",
    r"• Aniline does not undergo Friedel-Craft’s reaction (alkylation and acylation) due to salt formation with aluminium chloride which is used as a Lewis acid catalyst."))

at(11)

q(38, "Coordination Compounds",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> A solution of \(\mathrm{[Ni(H_2O)_6]^{2+}}\) is green in colour.",
    r"<strong>Statement (II) :</strong> A solution of \(\mathrm{[Ni(CN)_4]^{2-}}\) is colourless.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from options given below."),
  opts(r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct"),
  ["D"],
  p(r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\) is green in colour.",
    r"\(\mathrm{Ni^{2+}}\) has \(3d^8\) configuration.",
    img(38, 11, (185, 428, 372, 495), "3d orbital boxes of Ni2+: three boxes with paired electrons and two boxes with one unpaired electron each, the two unpaired electrons marked with a brace"),
    r"\(\mathrm{H_2O}\) is weak ligand; no-pairing of unpaired electrons, d-d transition absorbs light and emits green light.",
    r"\(\mathrm{[Ni(CN)_4]^{2-}}\) is colourless.",
    r"As \(\mathrm{CN^-}\) is strong ligand, causes pairing of electrons.",
    "Therefore, d-d transition is not possible."))

q(39, "Classification of Elements and Periodicity in Properties",
  p(r"In case of isoelectronic species the size of \(\mathrm{F^-}\), Ne and \(\mathrm{Na^+}\) is affected by :"),
  opts("Electron-electron interaction in the outer orbitals", "Principal quantum number (n)", "Nuclear charge (z)",
       "None of the factors because their size is the same"),
  ["C"],
  p("For isoelectronic species, size depends on nuclear charge. More nuclear charge, lesser will be the size of species, this is because the valence electron will experience greater attractive force due to increase in nuclear charge."))

q(40, "Structure of Atom",
  p(r"According to the wave-particle duality of matter by de-Broglie, which of the following graph plot presents most appropriate relationship between wavelength of electron (\(\lambda\)) and momentum of electron (p)?"),
  opts(img(40, 11, (215, 1000, 415, 1175), "graph of p (vertical axis) against lambda (horizontal axis): a straight line through the origin"),
       img(40, 11, (730, 1000, 925, 1175), "graph of lambda (vertical axis) against 1/p (horizontal axis): a decreasing hyperbola-shaped curve"),
       img(40, 11, (215, 1180, 415, 1350), "graph of lambda (vertical axis) against p (horizontal axis): a straight line through the origin"),
       img(40, 11, (730, 1180, 925, 1350), "graph of lambda (vertical axis) against p (horizontal axis): a decreasing hyperbola-shaped curve")),
  ["D"],
  p(img(40, 12, (180, 130, 380, 305), "graph of lambda against p: a decreasing hyperbola-shaped curve"),
    r"\(\lambda = \frac{h}{p}\)",
    r"\(\lambda \propto \frac{1}{p}\)",
    r"So, graph between \(\lambda\) and p is rectangular hyperbola."))

at(12)

q(41, "Chemical Bonding and Molecular Structure",
  p(r"Arrange the bonds in order of increasing ionic character in the molecules. LiF, \(\mathrm{K_2O}\), \(\mathrm{N_2}\), \(\mathrm{SO_2}\) and \(\mathrm{ClF_3}\)."),
  opts(r"LiF \(\lt\) \(\mathrm{K_2O}\) \(\lt\) \(\mathrm{ClF_3}\) \(\lt\) \(\mathrm{SO_2}\) \(\lt\) \(\mathrm{N_2}\)",
       r"\(\mathrm{N_2}\) \(\lt\) \(\mathrm{SO_2}\) \(\lt\) \(\mathrm{ClF_3}\) \(\lt\) \(\mathrm{K_2O}\) \(\lt\) LiF",
       r"\(\mathrm{ClF_3}\) \(\lt\) \(\mathrm{N_2}\) \(\lt\) \(\mathrm{SO_2}\) \(\lt\) \(\mathrm{K_2O}\) \(\lt\) LiF",
       r"\(\mathrm{N_2}\) \(\lt\) \(\mathrm{ClF_3}\) \(\lt\) \(\mathrm{SO_2}\) \(\lt\) \(\mathrm{K_2O}\) \(\lt\) LiF"),
  ["B"],
  p("The ionic character of molecule depends on electronegativity difference between atoms of molecule. Greater the difference, greater will be ionic character.",
    "On this basis, the order of increasing ionic character in the given molecule is –",
    r"\(\mathrm{N_2}\) \(\lt\) \(\mathrm{SO_2}\) \(\lt\) \(\mathrm{ClF_3}\) \(\lt\) \(\mathrm{K_2O}\) \(\lt\) LiF"))

q(42, "Haloalkanes and Haloarenes",
  p(r"Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> Haloalkanes react with KCN to form alkyl cyanides as a main product while with AgCN form isocyanide as the main product.",
    r"<strong>Reason (R) :</strong> KCN and AgCN both are highly ionic compounds.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts(r"<strong>(A)</strong> is not correct but <strong>(R)</strong> is correct.",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>.",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>.",
       r"<strong>(A)</strong> is correct but <strong>(R)</strong> is not correct."),
  ["D"],
  p(r"\(\mathrm{R-X + KCN \rightarrow R-CN + KX}\)",
    r"\(\mathrm{R-X + AgCN \rightarrow R-NC + AgX}\)",
    "KCN is ionic so it provides cyanide ions in solution and attacks from carbon side on alkyl halide.",
    "But AgCN is covalent it cannot form cyanide ion so it attacks from nitrogen side and isocyanide is formed predominantly.",
    "A is correct R is not correct."))

q(43, "Redox Reactions",
  p(r"In acidic medium, \(\mathrm{K_2Cr_2O_7}\) shows oxidising action as represented in the half reaction :",
    r"\(\mathrm{Cr_2O_7^{2-} + XH^+ + Ye^{\ominus} \rightarrow 2A + ZH_2O}\)",
    "X, Y, Z and A are respectively:"),
  opts(r"8, 4, 6 and \(\mathrm{Cr_2O_3}\)", r"14, 6, 7 and \(\mathrm{Cr^{3+}}\)", r"14, 7, 6 and \(\mathrm{Cr^{3+}}\)", r"8, 6, 4 and \(\mathrm{Cr_2O_3}\)"),
  ["B"],
  p("In acidic medium",
    r"\(\mathrm{K_2Cr_2O_7 + 14H^+ + 6e^- \rightarrow 2Cr^{+3} + 7H_2O}\)",
    "X = 14", "Y = 6", "Z = 7", r"A = \(\mathrm{Cr^{+3}}\)"))

at(13)

q(44, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements :",
    r"<strong>Statement (I):</strong> Aminobenzene and aniline are same organic compounds.",
    r"<strong>Statement (II):</strong> Aminobenzene and aniline are different organic compounds.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts(r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct.",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct."),
  ["A"],
  p("Aminobenzene and aniline are same organic compound.",
    "Aniline is also known as aminobenzene or phenylamine.",
    img(44, 13, (180, 415, 260, 515), "aniline: benzene ring bearing an NH2 group"),
    "because aniline has amino group in its structure."))

q(45, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Kjeldahl’s method for estimation of nitrogen,", r"\(\mathrm{CuSO_4}\) acts as :"),
  opts("Oxidising agent", "Catalytic agent", "Reducing agent", "Hydrolysis agent"),
  ["B"],
  p(r"In Kjeldahl’s Method \(\mathrm{CuSO_4}\) acts as a catalytic agent.",
    r"Organic compound + \(\mathrm{H_2SO_4}\) \(\xrightarrow{CuSO_4}\) \(\mathrm{(NH_4)_2SO_4}\)"))

q(46, "Practical Chemistry",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> Potassium hydrogen phthalate is a primary standard for standardisation of sodium hydroxide solution.",
    r"<strong>Statement (II) :</strong> In this titration phenolphthalein can be used as indicator.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts(r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct.",
       r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect."),
  ["B"],
  p("Potassium hydrogen phthalate is a primary standard, generally used to standardize a solution of NaOH.",
    "Indicator used for titration of weak acids is phenolphthalein as it goes from colourless at acidic pH to pink at basic pH."))

q(47, "Thermodynamics",
  p("Choose the correct option for free expansion of an ideal gas under adiabatic condition from the following."),
  opts(r"\(q = 0,\ \Delta T \lt 0,\ w \neq 0\)", r"\(q \neq 0,\ \Delta T = 0,\ w = 0\)",
       r"\(q = 0,\ \Delta T \neq 0,\ w = 0\)", r"\(q = 0,\ \Delta T = 0,\ w = 0\)"),
  ["D"],
  p("In adiabatic free expansion, there is no external pressure for gas to expand.",
    "So, work done is zero.",
    r"\(w = 0,\ \Delta T = 0\).",
    "For adiabatic process, no heat is exchanged.",
    r"\(q = 0\)"))

at(14)

q(48, "Haloalkanes and Haloarenes",
  p("Identify A and B in the following sequence of reaction.",
    img(48, 14, (470, 130, 800, 205), "toluene treated with Cl2/hv gives A; A treated with H2O at 373 K gives B")),
  opts(img(48, 14, (215, 200, 640, 271), "A = benzal chloride (C6H5CHCl2); B = benzoic acid (C6H5COOH)"),
       img(48, 14, (215, 272, 640, 341), "A = benzal chloride (C6H5CHCl2); B = benzaldehyde (C6H5CHO)"),
       img(48, 14, (215, 342, 640, 411), "A = benzoyl chloride (C6H5COCl); B = benzaldehyde (C6H5CHO)"),
       img(48, 14, (215, 412, 640, 482), "A = benzyl chloride (C6H5CH2Cl); B = benzaldehyde (C6H5CHO)")),
  ["B"],
  p(img(48, 14, (180, 530, 570, 860), "toluene with Cl2/hv gives benzal chloride C6H5CHCl2; with H2O at 373 K this gives the unstable gem-diol C6H5CH(OH)2, which loses H2O to give benzaldehyde C6H5CHO")))

q(49, "Biomolecules",
  p("If one strand of a DNA has the sequence ATGCTTCA, sequence of the bases in complementary strand is"),
  opts("TACGAAGT", "CATTAGCT", "GTACTTAC", "ATGCGACT"),
  ["A"],
  p("Adenine forms hydrogen bonds with thymine whereas cytosine forms hydrogen bonds with guanine.",
    r"Given sequence \(\rightarrow\) [A T G C T T C A]",
    r"Complementary strand \(\rightarrow\) [T A C G A A G T]"))

q(50, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Ionic reactions with organic compounds proceed through",
    "(A) Homolytic bond cleavage",
    "(B) Heterolytic bond cleavage",
    "(C) Free radical formation",
    "(D) Primary free radical",
    "(E) Secondary free radical",
    "Choose the correct answer from the options given below."),
  opts("(C) only", "(D) and (E) only", "(A) only", "(B) only"),
  ["D"],
  p("Ionic reactions occur when covalent bond between two atoms undergoes heterolytic cleavage by transferring electrons and in process forms positively and negatively charged ions.",
    "Heterolytic cleavage",
    r"\(\mathrm{CH_3-Br \rightarrow H_3C^+ + Br^-}\) (Ionic compound; carbocation, carbonium ion)"))

at(15)

q(51, "Equilibrium",
  p(r"Ka for \(\mathrm{CH_3COOH}\) is \(1.8 \times 10^{-5}\) and \(\mathrm{K_b}\) for \(\mathrm{NH_4OH}\) is \(1.8 \times 10^{-5}\). The pH of ammonium acetate solution will be ______."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\mathrm{K_a}\) for \(\mathrm{CH_3COOH} = 1.8 \times 10^{-5}\)",
    r"\(\mathrm{K_b}\) for \(\mathrm{NH_4OH} = 1.8 \times 10^{-5}\)",
    r"\(\mathrm{pK_a} = 4.74;\ \mathrm{pK_b} = 4.74\)",
    r"pH of \(\mathrm{CH_3COONH_4} = \frac{1}{2}(\mathrm{pK_w} + \mathrm{pK_a} - \mathrm{pK_b})\)",
    r"pH \(= \frac{1}{2}(14 + 4.74 - 4.74) = 7\)"))

q(52, "The p-Block Elements",
  p(r"Among the following oxides of p-block elements, number of oxides having amphoteric nature is ________.",
    r"\(\mathrm{Cl_2O_7}\), CO, \(\mathrm{PbO_2}\), \(\mathrm{N_2O}\), NO, \(\mathrm{Al_2O_3}\), \(\mathrm{SiO_2}\), \(\mathrm{N_2O_5}\), \(\mathrm{SnO_2}\)"),
  [],
  {"value": 3, "tolerance": 0},
  p("Amphoteric oxides are those which can react with both acids and bases.",
    r"Amphoteric oxides are: \(\mathrm{PbO_2}\), \(\mathrm{Al_2O_3}\), \(\mathrm{SnO_2}\)",
    r"CO, NO and \(\mathrm{N_2O}\) are neutral.",
    r"\(\mathrm{Cl_2O_7}\), \(\mathrm{SiO_2}\) and \(\mathrm{N_2O_5}\) are acidic"))

q(53, "Classification of Elements and Periodicity in Properties",
  p(r"The lowest oxidation number of an atom in a compound \(\mathrm{A_2B}\) is –2. The number of electrons in its valence shell is _______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"In compound \(\mathrm{A_2B}\)",
    "Lowest oxidation state of B is –2",
    r"It means it has \(6e^-\) in its valence shell."))

q(54, "Chemical Kinetics",
  p(r"The ratio of \(\frac{^{14}\mathrm{C}}{^{12}\mathrm{C}}\) in a piece of wood is \(\frac{1}{8}\) part that of atmosphere. If half life of \(^{14}\mathrm{C}\) is 5730 years, the age of wood sample is ________ years."),
  [],
  {"value": 17190, "tolerance": 0},
  p(r"\(N = N_0 e^{-\lambda t}\)",
    r"\(\frac{1}{8} = 1\,e^{-\lambda t}\)",
    r"\(e^{\lambda t} = 8\)",
    r"\(\lambda t = \ln 8\)",
    r"\(\frac{0.693}{t_{1/2}}\,t = \ln 8\)",
    r"\(t = \frac{\ln 8}{\ln 2} \times t_{1/2}\)",
    r"\(t = 3 \times 5730\) years",
    "= 17190 years"))

at(16)

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Number of optical isomers possible for 2- chlorobutane _______."),
  [],
  {"value": 2, "tolerance": 0},
  p("2-chlorobutane",
    img(55, 16, (185, 185, 285, 265), "skeletal structure of 2-chlorobutane with the chiral carbon marked by an asterisk and Cl attached below it"),
    "2-chlorobutane contains only one chiral centre. So, it can show two optical isomers"))

q(56, "Some Basic Concepts of Chemistry",
  p("Consider the following reaction:",
    r"\(\mathrm{3PbCl_2 + 2(NH_4)_3PO_4 \rightarrow Pb_3(PO_4)_2 + 6NH_4Cl}\)",
    r"If 72 mmol of \(\mathrm{PbCl_2}\) is mixed with 50 mmol of \(\mathrm{(NH_4)_3PO_4}\), then the amount of \(\mathrm{Pb_3(PO_4)_2}\) formed is _______ mmol (nearest integer)."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(\mathrm{3PbCl_2}\) (72 mmol) + \(\mathrm{2(NH_4)_3PO_4}\) (50 mmol) \(\rightarrow\) \(\mathrm{Pb_3(PO_4)_2 + 6NH_4Cl}\)",
    r"\(\mathrm{PbCl_2}\) is limiting reagent",
    r"3 mol \(\mathrm{PbCl_2}\) produces 1 mol of \(\mathrm{Pb_3(PO_4)_2}\)",
    r"72 mmol of \(\mathrm{PbCl_2}\) will produce",
    r"\(\frac{1}{3} \times 72\) mmol of \(\mathrm{Pb_3(PO_4)_2}\)",
    "= 24 mmol"))

q(57, "Practical Chemistry",
  p("The number of white coloured salts, among the following is _______.",
    "<table><tr><td>(a)</td><td>\\(\\mathrm{SrSO_4}\\)</td><td>(b)</td><td>\\(\\mathrm{Mg(NH_4)PO_4}\\)</td></tr>"
    "<tr><td>(c)</td><td>\\(\\mathrm{BaCrO_4}\\)</td><td>(d)</td><td>\\(\\mathrm{Mn(OH)_2}\\)</td></tr>"
    "<tr><td>(e)</td><td>\\(\\mathrm{PbSO_4}\\)</td><td>(f)</td><td>\\(\\mathrm{PbCrO_4}\\)</td></tr>"
    "<tr><td>(g)</td><td>AgBr</td><td>(h)</td><td>\\(\\mathrm{PbI_2}\\)</td></tr>"
    "<tr><td>(i)</td><td>\\(\\mathrm{CaC_2O_4}\\)</td><td>(j)</td><td>\\(\\mathrm{[Fe(OH)_2(CH_3COO)]}\\)</td></tr></table>"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{SrSO_4}\), \(\mathrm{PbSO_4}\), \(\mathrm{Mg(NH_4)PO_4}\), \(\mathrm{Mn(OH)_2}\) and \(\mathrm{CaC_2O_4}\) are white coloured salts."))

q(58, "Hydrocarbons",
  p("Total number of deactivating groups in aromatic electrophilic substitution reaction among the following is _______.",
    img(58, 16, (355, 995, 905, 1175), "five substituent groups drawn as open bonds: an ester group C(=O)OCH3; an amide group NH-C(=O)CH3; an N-methylamino group NH-CH3; a cyano group C≡N; and a methoxy group OCH3")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{-C(=O)-OCH_3}\), \(\mathrm{-C{\equiv}N}\) are deactivating groups in aromatic electrophilic substitution reaction, because they are –R group which pulls electron density towards themselves."))

q(59, "Chemical Bonding and Molecular Structure",
  p("The number of molecules/ions having trigonal bipyramidal shape is _______.",
    r"\(\mathrm{PF_5}\), \(\mathrm{BrF_5}\), \(\mathrm{PCl_5}\), \(\mathrm{[PtCl_4]^{2-}}\), \(\mathrm{BF_3}\), \(\mathrm{Fe(CO)_5}\)"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(59, 17, (190, 170, 830, 790), "structures with hybridisation and shape: PF5 sp3d trigonal bipyramidal; PCl5 sp3d trigonal bipyramidal; BrF5 sp3d2 square pyramidal with one lone pair; [PtCl4]2- dsp2 square planar; BF3 sp2 triangular planar; Fe(CO)5 sp3d trigonal bipyramidal", 215)))

at(17)

q(60, "Electrochemistry",
  p(r"The potential for the given half cell at 298 K is (–) ________ \(\times 10^{-2}\) V.",
    r"\(\mathrm{2H^+_{(aq)} + 2e^- \rightarrow H_2(g)}\)",
    r"\(\mathrm{[H^+] = 1M,\ P_{H_2} = 2atm}\)",
    r"(Given : \(2.303RT/F = 0.06\) V, \(\log 2 = 0.3\))"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(E^\circ_{H^+/H_2} = 0\) V",
    r"\(\mathrm{2H^+_{(aq)} + 2e^- \rightarrow H_2(g)}\)",
    r"\(E_{\text{Half Cell}} = E^\circ_{\text{Half Cell}} - \frac{0.06}{n}\log\frac{p_{H_2}}{[H^+]^2}\)",
    r"\(E_{\text{half Cell}} = 0 - \frac{0.06}{2}\log\frac{2}{[1]^2}\)",
    r"\(E_{\text{Half Cell}} = -0.03 \times 0.30\)",
    r"\(= -0.009\)",
    r"\(= 0.9 \times 10^{-2}\)",
    r"\(0.9 \approx 1\)"))

paper.save()
