"""24 Jan 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Equilibrium",
  p(r"For the reaction,",
    r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\)",
    "Attainment of equilibrium is predicted correctly by:"),
  opts(img(51, 3, (205, 255, 565, 412), "molar conc. against time: H2 rising, I2 falling, HI falling to constant values"),
       img(51, 3, (635, 245, 950, 412), "molar conc. against time: H2 and I2 falling from high values, HI rising from zero, all levelling off"),
       img(51, 3, (205, 425, 530, 602), "molar conc. against time: H2, I2 and HI all rising from zero"),
       img(51, 3, (635, 428, 945, 602), "molar conc. against time: I2 rising, H2 falling, HI rising, levelling off with I2 above H2")),
  ["B"],
  p(r"Expecting eq. to be establishing starting from reactants, \(\mathrm{[H_2]}\) & \(\mathrm{[I_2]}\downarrow\) while \(\mathrm{[HI]}\uparrow\)."))

q(52, "Practical Chemistry",
  p("Find the compound 'A' from the following reaction sequences.",
    r"\[\mathrm{A \xrightarrow{\text{aqua-regia}} B \xrightarrow[\text{(ii) AcOH}]{\text{(i) } KNO_2/NH_4OH} \text{yellow ppt.}}\]"),
  opts(r"\(\mathrm{ZnS}\)", r"\(\mathrm{MnS}\)", r"\(\mathrm{NiS}\)", r"\(\mathrm{CoS}\)"),
  ["D"],
  p(r"\[\mathrm{CoS \xrightarrow{\text{aqua-regia}} CoCl_2 \xrightarrow[\text{(ii) AcOH}]{\text{(i) } KNO_2/NH_4OH} K_3[Co(NO_2)_6]\downarrow \text{ (yellow)}}\]"))

q(53, "Biomolecules",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    "<tr><td>(A)</td><td>Adenine</td><td>(i)</td><td>" + img(53, 3, (508, 912, 640, 1028), "uracil: pyrimidine-2,4-dione ring") + "</td></tr>"
    "<tr><td>(B)</td><td>Cytosine</td><td>(ii)</td><td>" + img(53, 3, (508, 1032, 670, 1150), "thymine: 5-methylpyrimidine-2,4-dione ring") + "</td></tr>"
    "<tr><td>(C)</td><td>Thymine</td><td>(iii)</td><td>" + img(53, 3, (508, 1154, 630, 1262), "adenine: 6-aminopurine") + "</td></tr>"
    "<tr><td>(D)</td><td>Uracil</td><td>(iv)</td><td>" + img(53, 3, (508, 1265, 615, 1382), "cytosine: 4-aminopyrimidin-2-one ring") + "</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A) - (IV), (B) - (III), (C) - (II), (D) - (I)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
       "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)", "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)"),
  ["D"],
  p(img(53, 4, (170, 240, 560, 595), "structures of adenine, thymine, cytosine and uracil")))

at(4)

q(54, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<strong>Statement (I) :</strong> Experimentally determined oxygen-oxygen bond lengths in the \(\mathrm{O_3}\) are found to be same and the bond length is greater than that of a O=O (double bond) but less than that of a single (O–O) bond.",
    "<strong>Statement (II) :</strong> The strong lone pair-lone pair repulsion between oxygen atoms is solely responsible for the fact that the bond length in ozone is smaller than that of a double bond (O=O) but more than that of a single bond (O–O).",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but statement II is false", "Both Statement I and statement II are true",
       "Statement I is false but statement II is true", "Both statement I and statement II are false"),
  ["A"],
  p("Resonance is responsible for the fact that bond length in ozone lies in between O–O and O=O."))

q(55, "Thermodynamics",
  p(r"\(\mathrm{S(g) + \frac{3}{2}O_2(g) \longrightarrow SO_3(g)} + 2x\) kcal",
    r"\(\mathrm{SO_2(g) + \frac{1}{2}O_2(g) \longrightarrow SO_3(g)} + y\) kcal",
    r"The heat of formation of \(\mathrm{SO_2(g)}\) is given by:"),
  opts(r"\(x + y\) kcal", r"\(2x + y\) kcal", r"\(\frac{2x}{y}\) kcal", r"\(y - 2x\) kcal"),
  ["D"],
  p(r"\(\Delta H_1 = -2x\)",
    r"\(\Delta H_2 = -y\)",
    r"\(\mathrm{S_{(s)} + \frac{3}{2}O_{2(g)} \rightarrow SO_{3(g)}}\), \(\Delta H_1 = -2x\)",
    r"\(\mathrm{SO_{3(g)} \rightarrow SO_{2(g)} + \frac{1}{2}O_{2(g)}}\), \(\Delta H_2 = y\)",
    r"\(\mathrm{S_{(s)} + O_{2(g)} \rightarrow SO_{2(g)}}\)",
    r"\(\Delta H_r = \Delta H_1 + \Delta H_2 = -2x + y = y - 2x\) kcal"),
  note="The question writes S(g) in the first equation while the solution (and a heat of formation) uses S(s).")

at(5)

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In the given structure, number of sp and sp\(^2\) hybridized carbon atoms present respectively are:",
    img(56, 5, (170, 150, 540, 252), "CH3–CO–CH=CH–CH2–C≡C–CH=CH–C≡N")),
  opts("4 and 6", "3 and 6", "4 and 5", "3 and 5"),
  ["D"],
  p(img(56, 5, (170, 325, 540, 442), "the same structure with the carbonyl and four alkene carbons marked sp2 and the two alkyne carbons and the nitrile carbon marked sp")))

q(57, "Structure of Atom",
  p("For hydrogen atom, the orbital/s with lowest energy is/are :",
    r"(A) 4s<br>(B) \(3p_x\)<br>(C) \(3d_{x^2-y^2}\)<br>(D) \(3d_{z^2}\)<br>(E) \(4p_z\)",
    "Choose the correct answer from the options given below:"),
  opts("(A) only", "(B), (C) and (D) only", "(A) and (E) only", "(B) only"),
  ["B"],
  p(r"\(n_{\min} \Rightarrow\) Energy of orbital for H-atom is lowest."))

q(58, "The d- and f-Block Elements",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    r"<table><tr><th colspan='2'>List-I (Transition metal ion)</th><th colspan='2'>List-II (Spin only magnetic moment (B.M))</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{Ti^{3+}}\)</td><td>(i)</td><td>3.87</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{V^{2+}}\)</td><td>(ii)</td><td>0.00</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{Ni^{2+}}\)</td><td>(iii)</td><td>1.73</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{Sc^{3+}}\)</td><td>(iv)</td><td>2.84</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A) - (IV), (B) - (II), (C) - (III), (D) - (I)", "(A) - (III), (B) - (I), (C) - (II), (D) - (IV)",
       "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)", "(A) - (II), (B) - (IV), (C) - (I), (D) - (III)"),
  ["C"],
  p(r"\(\mu = \sqrt{n(n+2)}\) BM",
    r"\(\mathrm{Ti^{3+}}\) (n = 1), \(\mathrm{V^{2+}}\) (n = 3), \(\mathrm{Ni^{2+}}\) (n = 2), \(\mathrm{Sc^{3+}}\) (n = 0)"))

q(59, "Hydrocarbons",
  p("Identify correct statement/s:",
    r"(A) \(\mathrm{-OCH_3}\) and \(\mathrm{-NHCOCH_3}\) are activating group.<br>(B) –CN and –OH are meta directing group.<br>(C) –CN and \(\mathrm{-SO_3H}\) are meta directing group.<br>(D) Activating groups act as ortho - and para directing groups.<br>(E) Halides are activating groups.",
    "Choose the correct answer from the options given below:"),
  opts("(A) and (C) only", "(A) only", "(A), (B) and (E) only", "(A), (C) and (D) only"),
  ["D"],
  p(r"(A) \(\mathrm{-OCH_3}\) and \(\mathrm{-NHCOCH_3}\) are activating group.",
    r"(C) –CN and \(\mathrm{-SO_3H}\) are meta directing group.",
    "(D) Activating groups act as ortho/para directing groups."))

at(6)

q(60, "Thermodynamics",
  p("Which of the following mixing of 1M base and 1M acid leads to the largest increase in temperature?"),
  opts("50 mL HCl and 20 mL NaOH", "30 mL HCl and 30 mL NaOH",
       r"45 mL \(\mathrm{CH_3COOH}\) and 25 mL NaOH", r"30 mL \(\mathrm{CH_3COOH}\) and 30 mL NaOH"),
  ["B"],
  p("Complete neutralisation leads to largest increase in temperature."))

q(61, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    "<strong>Statement (I) :</strong> The first ionization energy of Pb is greater than that of Sn.",
    "<strong>Statement (II) :</strong> The first ionization energy of Ge is greater than that of Si.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Both Statement I and statement II are true",
       "Statement I is true but statement II is false", "Statement I is false but statement II is true"),
  ["C"],
  p("Ionization energy decreases down the group. So Si > Ge & Pb > Sn (exceptional)."))

q(62, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{RCN \xrightarrow[\text{(ii) } H_3O^+]{\text{(i) } SnCl_2,\ HCl} RCHO}\)</td><td>(i)</td><td>Etard reaction</td></tr>"
    "<tr><td>(B)</td><td>" + img(62, 6, (232, 672, 688, 790), "benzoyl chloride with H2, Pd-BaSO4 gives benzaldehyde") + "</td><td>(ii)</td><td>Gatterman-Koch reaction</td></tr>"
    "<tr><td>(C)</td><td>" + img(62, 6, (232, 793, 688, 866), "toluene with (i) CrO2Cl2, CS2 (ii) H3O+ gives benzaldehyde") + "</td><td>(iii)</td><td>Rosenmund reduction</td></tr>"
    "<tr><td>(D)</td><td>" + img(62, 6, (232, 868, 688, 942), "benzene with (i) CO, HCl (ii) anhydrous AlCl3/CuCl gives benzaldehyde") + "</td><td>(iv)</td><td>Stephen reduction</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A) - (IV), (B) - (III), (C) - (I), (D) - (II)", "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)",
       "(A) - (I), (B) - (III), (C) - (II), (D) - (IV)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"),
  ["A"],
  p(img(62, 6, (170, 1035, 800, 1372), "Stephen reaction: R–C≡N with SnCl2, HCl gives R–CH=NH, then H3O+ gives R–CH=O; Etard reaction: toluene with (i) CrO2Cl2, CS2 (ii) H2O gives benzaldehyde; Rosenmund reaction: Ph–CO–Cl with H2, Pd-BaSO4 gives Ph–CH=O; Gatterman-Koch reaction: benzene with CO, HCl, AlCl3 gives benzaldehyde")))

at(7)

q(63, "Coordination Compounds",
  p(r"The conditions and consequence that favours the \(t_{2g}^3\,e_g^1\) configuration in a metal complex are:"),
  opts("strong field ligand, high spin complex", "weak field ligand, high spin complex",
       "weak field ligand, low spin complex", "strong field ligand, low spin complex"),
  ["B"],
  p(r"WFL will not cause pairing & above is high spin arrangement (greater no. of unpaired \(e^-\))."))

q(64, "Electrochemistry",
  p("Based on the data given below:",
    r"\(E^\circ_{\mathrm{Cr_2O_7^{2-}/Cr^{3+}}} = 1.33\) V &nbsp;&nbsp; \(E^\circ_{\mathrm{Cl_2/Cl^-}} = 1.36\) V",
    r"\(E^\circ_{\mathrm{MnO_4^-/Mn^{2+}}} = 1.51\) V &nbsp;&nbsp; \(E^\circ_{\mathrm{Cr^{3+}/Cr}} = -0.74\) V",
    "the strongest reducing agent is:"),
  opts(r"\(\mathrm{MnO_4^-}\)", r"\(\mathrm{Cr}\)", r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Cl^-}\)"),
  ["B"],
  p("Species written on RHS of least SRP electrode is best RA (here, Cr)."))

q(65, "Coordination Compounds",
  p("When Ethane-1,2-diamine is added progressively to an aqueous solution of Nickel (II) chloride, the sequence of colour change observed will be:"),
  opts(r"Pale Blue \(\rightarrow\) Blue \(\rightarrow\) Violet \(\rightarrow\) Green", r"Violet \(\rightarrow\) Blue \(\rightarrow\) Pale Blue \(\rightarrow\) Green",
       r"Pale Blue \(\rightarrow\) Blue \(\rightarrow\) Green \(\rightarrow\) Violet", r"Green \(\rightarrow\) Pale Blue \(\rightarrow\) Blue \(\rightarrow\) Violet"),
  ["D"],
  p(r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\) (Green) \(\xrightarrow{\mathrm{en(aq)}}\) \(\mathrm{[Ni(H_2O)_4en]^{2+}}\) (Pale blue) \(\xrightarrow{\mathrm{en(aq)}}\) \(\mathrm{[Ni(H_2O)_2(en)_2]^{2+}}\) (Blue) \(\xrightarrow{\mathrm{en(aq)}}\) \(\mathrm{[Ni(en)_3]^{2+}}\) (Violet)"))

q(66, "Classification of Elements and Periodicity in Properties",
  p("The successive 5 ionisation energies of an element are 800, 2427, 3658, 25024 and 32824 kJ/mol, respectively. By using the above values predict the group in which the above element is present:"),
  opts("Group 4", "Group 2", "Group 14", "Group 13"),
  ["D"],
  p(r"Big jump at \(\mathrm{IE_4}\).",
    r"\(\therefore 3e^-\) in valence shell \(\rightarrow\) group 13."))

at(8)

q(67, "Amines",
  p("For the reaction,",
    img(67, 8, (170, 160, 440, 292), "aniline converted to 2-bromoaniline (major)"),
    "The correct order of set of reagents for the above conversion is :"),
  opts(r"\(\mathrm{Ac_2O,\ Br_2/H_2O(\Delta),\ NaOH}\)", r"\(\mathrm{Ac_2O,\ H_2SO_4,\ Br_2,\ NaOH}\)",
       r"\(\mathrm{Br_2/FeBr_3,\ H_2O(\Delta),\ NaOH}\)", r"\(\mathrm{H_2SO_4,\ Ac_2O,\ Br_2,\ H_2O(\Delta),\ NaOH}\)"),
  ["D"],
  p(img(67, 8, (170, 450, 850, 815), "aniline with H2SO4/Δ gives sulphanilic acid; Ac2O acetylates the NH2; Br2 brominates ortho to NHCOCH3; H2O/Δ removes the SO3H group; NaOH hydrolyses the amide to 2-bromoaniline")))

q(68, "Chemical Kinetics",
  p("Given below are two statements:",
    "<strong>Statement (I) :</strong> " + img(68, 8, (312, 900, 503, 1080), "t1/2 against [R]0: horizontal line") + " is valid for first order reaction.",
    "<strong>Statement (II) :</strong> " + img(68, 8, (315, 1095, 605, 1272), "log([R]/[R]0) against time: straight line through the origin with positive slope = k/2.303") + " is valid for first order reaction.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and statement II are true", "Statement I is false but statement II is true",
       "Statement I is true but statement II is false", "Both statement I and statement II are false"),
  ["C"],
  p(r"\(t_{1/2} \propto (C_0)^{1-n}\) (independent of \(C_0\) for n = 1)",
    r"\(\log\frac{[R]}{[R]_0} = -\frac{k}{2.303}t \Rightarrow\) St. line graph with –ve slope."))

at(9)

q(69, "Haloalkanes and Haloarenes",
  p("The structure of the major product formed in the following reaction is :",
    img(69, 9, (170, 335, 590, 455), "1-bromo-3-(chloromethyl)-5-iodobenzene treated with AgCN gives major product?")),
  opts(img(69, 9, (200, 465, 390, 592), "CN on the ring, CH2Cl and I retained"),
       img(69, 9, (415, 465, 600, 592), "CH2–CN with I and Br on the ring"),
       img(69, 9, (630, 465, 820, 592), "CN replacing I on the ring, CH2Cl and Br retained"),
       img(69, 9, (850, 465, 1030, 592), "CH2–NC with I and Br on the ring")),
  ["D"],
  p(img(69, 9, (170, 635, 620, 757), "the benzylic chloride with AgCN gives the benzylic isocyanide, I and Br unchanged")))

q(70, "Some Basic Concepts of Chemistry",
  p("The elemental composition of a compound is 54.2% C, 9.2% H and 36.6% O.",
    r"If the molar mass of the compound is 132 g mol\(^{-1}\), the molecular formula of the compound is:",
    "[Given : The relative atomic mass of C : H : O = 12 : 1 : 16]"),
  opts(r"\(\mathrm{C_4H_9O_3}\)", r"\(\mathrm{C_6H_{12}O_6}\)", r"\(\mathrm{C_4H_8O_2}\)", r"\(\mathrm{C_6H_{12}O_3}\)"),
  ["D"], None)

q(71, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The possible number of stereoisomers for 5-phenylpent-4-en-2-ol is ______ ."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{C_6H_5{-}CH{=}CH{-}CH_2{-}CH(OH){-}CH_3}\)",
    "R cis, S cis, S trans, R trans"))

q(72, "Solutions",
  p(r"The observed and normal molar masses of compound \(\mathrm{MX_2}\) are 65.6 and 164 respectively. The percent degree of ionisation of \(\mathrm{MX_2}\) is ______ %. (Nearest integer)"),
  [], {"value": 75, "tolerance": 0},
  p(r"\(i = \frac{\text{normal molar mass}}{\text{abnormal molar mass}} = \frac{164}{65.6} = 2.5\)",
    r"\(2.5 = 1 + 2\alpha\)",
    r"\(1.5 = 2\alpha\)",
    r"\(\alpha = 0.75\)",
    r"\(\%\alpha = 75\)"))

at(10)

q(73, "Hydrocarbons",
  p(r"The hydrocarbon (X) with molar mass 80 g mol\(^{-1}\) and 90% carbon has ______ degree of unsaturation."),
  [], {"value": 3, "tolerance": 0},
  p(r"Mass of C in (X) \(= 80 \times 0.9 = 72\)",
    r"M.F. \(= \mathrm{C_9H_8}\)",
    "DU = 3"),
  note="The source's working gives the molecular formula as C9H8; 72 g of carbon in 80 g is C6H8, whose degree of unsaturation is 3, so the answer is right.")

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius method of estimation of halogen, 0.25 g of an organic compound gave 0.15 g of silver bromide (AgBr). The percentage of Bromine in the organic compound is ______ \(\times 10^{-1}\)%. (Nearest integer)",
    r"(Given: Molar mass of Ag is 108 and Br is 80 g mol\(^{-1}\))"),
  [], {"value": 255, "tolerance": 0}, None)

q(75, "Chemical Kinetics",
  p(r"Consider a complex reaction taking place in three steps with rate constants \(k_1\), \(k_2\) and \(k_3\) respectively. The overall rate constant k is given by the expression \(k = \sqrt{\frac{k_1 k_3}{k_2}}\). If the activation energies of the three steps are 60, 30 and 10 kJ mol\(^{-1}\) respectively, then the overall energy of activation in kJ mol\(^{-1}\) is ______. (Nearest integer)"),
  [], {"value": 20, "tolerance": 0},
  p(r"\(e^{-E_a/RT} = \sqrt{\frac{e^{-E_{a_1}/RT} \cdot e^{-E_{a_3}/RT}}{e^{-E_{a_2}/RT}}}\)",
    r"\(e^{-E_a/RT} = \sqrt{e^{\frac{(E_{a_2} - E_{a_1} - E_{a_3})}{RT}}}\)",
    r"\(-E_a = (E_{a_2} - E_{a_1} - E_{a_3}) \times \frac{1}{2}\)",
    r"\(E_a = (E_{a_1} + E_{a_3} - E_{a_2}) \times \frac{1}{2}\)",
    r"\(E_a = \frac{1}{2}(60 + 10 - 30) = 20\) kJ"))

paper.save()
