"""9 Apr 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-09-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
PHENOL = "Alcohols, Phenols and Ethers"
DF = "The d- and f-Block Elements"
PB = "The p-Block Elements"
HAL = "Haloalkanes and Haloarenes"
HC = "Hydrocarbons"
ALD = "Aldehydes, Ketones and Carboxylic Acids"

at(12)

q(31, "Electrochemistry",
  p(r"The molar conductivity for electrolytes A and B are plotted against \(\mathrm{C^{1/2}}\) as shown below. Electrolytes A and B respectively are :",
    img(31, 12, (480, 625, 745, 835),
        "Graph of molar conductivity (S cm^2 mol^-1, from 0 to 400) against C^(1/2) (mol L^-1)^(1/2), with marks at 0.2 and 0.4. Curve A starts very high and falls steeply, curving towards the axis. Line B is nearly flat, falling slightly from about 200")),
  opts(r"A \(\rightarrow\) Weak electrolyte; B \(\rightarrow\) weak electrolyte",
       r"A \(\rightarrow\) Strong electrolyte; B \(\rightarrow\) strong electrolyte",
       r"A \(\rightarrow\) Weak electrolyte; B \(\rightarrow\) strong electrolyte",
       r"A \(\rightarrow\) strong electrolyte; B \(\rightarrow\) weak electrolyte"),
  ["C"],
  p(r"A \(\rightarrow\) Weak electrolyte; B \(\rightarrow\) strong electrolyte"))

q(32, GOC,
  p("Methods used for purification of organic compounds are based on :"),
  opts("neither on nature of compound nor on the impurity present.",
       "nature of compound only.",
       "nature of compound and presence of impurity.",
       "presence of impurity only."),
  ["C"],
  p("Organic compounds are purified based on their nature and impurity present in it."))

q(33, HAL,
  p("In the following sequence of reaction, the major products B and C respectively are :",
    img(33, 12, (190, 1265, 630, 1385),
        "Reaction scheme: a cyclobutane ring with Cl on one carbon and Br on the opposite carbon; with Na/Et2O it gives A; A with (i) Mg/Et2O, (ii) D2O gives B; A with CoF2 gives C")),
  opts(img(33, 13, (185, 112, 660, 162), "Two cyclobutane rings joined by a single bond with D on the outer carbon of each end, and the same two linked rings with F at each end"),
       img(33, 13, (185, 185, 680, 258), "A cyclobutane ring with a bond drawn across it (bicyclobutane type) with D at each side, and two linked cyclobutane rings with F at each end"),
       img(33, 13, (185, 275, 600, 345), "A single cyclobutane ring with D on opposite carbons, and a single cyclobutane ring with F on opposite carbons"),
       img(33, 13, (185, 360, 540, 432), "A cyclobutane ring with a bond drawn across it (bicyclobutane type), and a single cyclobutane ring with F on opposite carbons")),
  ["A"],
  p(img(33, 13, (180, 500, 700, 780),
        "Reaction scheme: chlorocyclobutyl bromide with Na/Et2O (Wurtz reaction) gives A, two cyclobutane rings joined with Cl at each outer end; A with CoF2 (Swarts reaction) gives C, with F at each end; A with (i) Mg/Et2O, (ii) D2O gives B, with D at each end")),
  )

at(13)

q(34, "Amines",
  p("Correct order of basic strength of Pyrrole, Pyridine, and Piperidine is",
    img(34, 13, (535, 815, 1015, 913),
        "Structures: pyrrole (five-membered ring with NH), pyridine (six-membered aromatic ring with N, lone pair), and piperidine (saturated six-membered ring with NH)")),
  opts("Piperidine &gt; Pyridine &gt; Pyrrole", "Pyrrole &gt; Pyridine &gt; Piperidine",
       "Pyridine &gt; Piperidine &gt; Pyrrole", "Pyrrole &gt; Piperidine &gt;Pyridine"),
  ["A"],
  p(r"Order of basic strength is N(\(\mathrm{sp^3}\), localized lone pair) &gt; N(\(\mathrm{sp^2}\), localized lone pair) &gt; N(\(\mathrm{sp^2}\), delocalized lone pair, aromatic)",
    r"\(\therefore\) Piperidine &gt; Pyridine &gt; Pyrrole"))

q(35, BOND,
  p(r"In which one of the following pairs the central atoms exhibit \(\mathrm{sp^2}\) hybridization ?"),
  opts(r"\(\mathrm{BF_3}\) and \(\mathrm{NO_2^-}\)", r"\(\mathrm{NH_2^-}\) and \(\mathrm{H_2O}\)",
       r"\(\mathrm{H_2O}\) and \(\mathrm{NO_2}\)", r"\(\mathrm{NH_2^-}\) and \(\mathrm{BF_3}\)"),
  ["A"],
  p(r"\(\mathrm{BF_3 \rightarrow sp^2}\)", r"\(\mathrm{NO_2^- \rightarrow sp^2}\)", r"\(\mathrm{H_2O \rightarrow sp^3}\)",
    r"\(\mathrm{NO_2 \rightarrow sp^2}\)", r"\(\mathrm{NH_2^- \rightarrow sp^3}\)"))

at(14)

q(36, PB,
  p(r"The \(\mathrm{F^-}\) ions make the enamel on teeth much harder by converting hydroxyapatite (the enamel on the surface of teeth) into much harder fluoroapatite having the formula."),
  opts(r"\(\mathrm{[3(Ca_3(PO_4)_2).CaF_2]}\)", r"\(\mathrm{[3(Ca_2(PO_4)_2).Ca(OH)_2]}\)",
       r"\(\mathrm{[3(Ca_3(PO_4)_3).CaF_2]}\)", r"\(\mathrm{[3(Ca_2(PO_4)_2).Ca(OH)_2]}\)"),
  ["A"],
  p(r"Fluoroapatite \(\Rightarrow\) \(\mathrm{[3Ca_3(PO_4)_2.CaF_2]}\)"))

q(37, GOC,
  p("Relative stability of the contributing structures is :",
    img(37, 14, (190, 311, 730, 415),
        "Three resonance structures of acrolein: (I) CH2=CH-C(=O)-H with neutral C=O; (II) CH2(+)-CH=C(H)-O(-), with positive charge on carbon and negative on oxygen; (III) (-)CH2-CH=C(H)-O(+), with negative charge on carbon and positive on oxygen")),
  opts("(I) &gt; (III) &gt; (II)", "(I) &gt; (II) &gt; (III)", "(II) &gt; (I) &gt; (III)", "(III) &gt; (II) &gt; (I)"),
  ["B"],
  p("(1) Neutral structures are more stable than charged ones. Therefore I is more stable than II and III.",
    r"(2) +ve charge on less electronegative atom is more stable i.e., \(\mathrm{C^{\oplus}}\) is more stable than \(\mathrm{O^{\oplus}}\)",
    r"\(\therefore\) Order is I &gt; II &gt; III"))

q(38, "Redox Reactions",
  p("Given below are two statements :",
    "<strong>Statement (I)</strong> : The oxidation state of an element in a particular compound is the charge acquired by its atom on the basis of electron gain enthalpy consideration from other atoms in the molecule.",
    r"<strong>Statement (II)</strong> : \(\mathrm{p\pi}\)-\(\mathrm{p\pi}\) bond formation is more prevalent in second period elements over other periods.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect",
       "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are correct",
       "Statement I is incorrect but Statement II is correct"),
  ["D"],
  p("Oxidation state of an element in a particular compound is defined by the charge acquired by its atom on the basis of electronegativity consideration from atoms in molecule."))

q(39, HAL,
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong> :",
    r"<strong>Assertion (A)</strong> : \(\mathrm{S_N2}\) reaction of \(\mathrm{C_6H_5CH_2Br}\) occurs more readily than the \(\mathrm{S_N2}\) reaction of \(\mathrm{CH_3CH_2Br}\).",
    "<strong>Reason (R)</strong> : The partially bonded unhybridized p-orbital that develops in the trigonal bipyramidal transition state is stabilized by conjugation with the phenyl ring.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A) is not correct but (R) is correct", "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)", "(A) is correct but (R) is not correct"),
  ["C"],
  p(r"The benzyl group acts in much the same way using the \(\pi\)-system of the benzene ring for conjugation with the p-orbital in the transition state.",
    img(39, 14, (470, 1220, 760, 1360),
        "Reaction: RO(-) attacks the CH2 carbon of benzyl bromide (benzene ring with CH2-Br), displacing Br, to give benzyl ether, benzene ring with CH2-OR; labelled benzyl bromide")))

at(15)

q(40, PHENOL,
  p(r"For the given compounds, the correct order of increasing \(\mathrm{pK_a}\) value :",
    img(40, 15, (185, 134, 915, 340),
        "Five substituted phenols. (A) phenol, OH on a benzene ring. (B) 4-nitrophenol, O2N and OH para to each other. (C) 3-methoxyphenol, HO and OCH3 meta to each other. (D) 3-nitrophenol, NO2 and OH meta to each other. (E) 4-methoxyphenol, HO and OCH3 para to each other")),
  opts(r"\(\mathrm{(E) \lt (D) \lt (C) \lt (B) \lt (A)}\)", r"\(\mathrm{(D) \lt (E) \lt (C) \lt (B) \lt (A)}\)",
       r"\(\mathrm{(E) \lt (D) \lt (B) \lt (A) \lt (C)}\)", r"\(\mathrm{(B) \lt (D) \lt (C) \lt (A) \lt (E)}\)"),
  ["D"],
  p("Acidic strength order :-",
    r"\(\mathrm{B \gt D \gt C \gt A \gt E}\)",
    r"Correct \(\mathrm{pK_a}\) Order :",
    r"\(\mathrm{B \lt D \lt C \lt A \lt E}\)"))

q(41, PB,
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A)</strong> : Both rhombic and monoclinic sulphur exist as \(\mathrm{S_8}\) while oxygen exists as \(\mathrm{O_2}\).",
    r"<strong>Reason (R)</strong> : Oxygen forms \(\mathrm{p\pi}\)-\(\mathrm{p\pi}\) multiple bonds with itself and other elements having small size and high electronegativity like C, N, which is not possible for sulphur.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A).",
       "(A) is correct but (R) is not correct.",
       "(A) is not correct but (R) is correct."),
  ["C"],
  p(r"Oxygen can form \(\mathrm{2p\pi}\)-\(\mathrm{2p\pi}\) multiple bond with itself due to its small size while sulphur cannot form multiple bond with itself as \(\mathrm{3p\pi}\)-\(\mathrm{3p\pi}\) bond will be unstable due to large size of sulphur, but sulphur can form multiple bond with small size atom like C and N.",
    r"eg. \(\mathrm{S=C=S}\)",
    r"\(\mathrm{S=C=N^- \leftrightarrow S^{\oplus}C \equiv N}\)"))

q(42, "Coordination Compounds",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A)</strong>: The total number of geometrical isomers shown by \(\mathrm{[Co(en)_2Cl_2]^+}\) complex ion is three",
    r"<strong>Reason (R)</strong> : \(\mathrm{[Co(en)_2Cl_2]^+}\) complex ion has an octahedral geometry.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "(A) is correct but (R) is not correct.",
       "(A) is not correct but (R) is correct.",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)."),
  ["C"],
  p(r"\(\mathrm{[Co(en)_2Cl_2]^+}\) has octahedral geometry with two geometrical isomers.",
    img(42, 15, (475, 1221, 750, 1375),
        "Cis and trans isomers of [Co(en)2Cl2]+ drawn as octahedral complexes with Co at the centre and two en ligands shown by N atoms joined by arcs. In the cis isomer the two Cl atoms are adjacent; in the trans isomer the two Cl atoms are at the top and bottom")))

at(16)

q(43, DF,
  p(r"The electronic configuration of Cu(II) is \(\mathrm{3d^9}\) whereas that of Cu(I) is \(\mathrm{3d^{10}}\). Which of the following is correct ?"),
  opts("Cu(II) is less stable", "Stability of Cu(I) and Cu(II) depends on nature of copper salts",
       "Cu(II) is more stable", "Cu(I) and Cu(II) are equally stable"),
  ["C"],
  p(r"Cu(II) is more stable than Cu(I) because hydration energy of \(\mathrm{Cu^{+2}}\) ion compensate \(\mathrm{IE_2}\) of Cu."))

q(44, HC,
  p(img(44, 16, (185, 310, 540, 480),
        "Reaction scheme: benzene plus succinic anhydride (five-membered ring with O and two C=O groups) with AlCl3 gives A; A with Zn-Hg/HCl gives B; B with conc. H2SO4 gives C"),
    "What is the structure of C ?"),
  opts(img(44, 16, (216, 515, 370, 628), "Tetralone: benzene ring fused to a six-membered ring with C=O adjacent to the ring junction (1-tetralone)"),
       img(44, 16, (728, 505, 1015, 635), "Benzene ring attached to C(=O)-CH2-CH2-C(=O)-OH (4-oxo-4-phenylbutanoic acid)"),
       img(44, 16, (215, 635, 530, 730), "Benzene ring attached to CH2-CH2-CH2-C(=O)-OH (4-phenylbutanoic acid)"),
       img(44, 16, (730, 640, 885, 722), "Benzene ring fused to a six-membered ring with C=O at the far position from the ring junction (2-tetralone)")),
  ["A"],
  p(img(44, 16, (180, 775, 595, 1030),
        "Reaction scheme: benzene plus succinic anhydride with AlCl3 gives (A), 4-oxo-4-phenylbutanoic acid; with Zn-Hg/HCl gives (B), 4-phenylbutanoic acid; with conc. H2SO4 gives (C), 1-tetralone (a benzene ring fused to a cyclohexanone)")))

q(45, "Structure of Atom",
  p("Compare the energies of following sets of quantum numbers for multielectron system.",
    r"(A) \(n = 4,\ \ell = 1\)  (B) \(n = 4,\ \ell = 2\)  (C) \(n = 3,\ \ell = 1\)  (D) \(n = 3,\ \ell = 2\)",
    r"(E) \(n = 4,\ \ell = 0\)",
    "Choose the correct answer from the options given below :"),
  opts(r"\(\mathrm{(B) \gt (A) \gt (C) \gt (E) \gt (D)}\)", r"\(\mathrm{(E) \gt (C) \lt (D) \lt (A) \lt (B)}\)",
       r"\(\mathrm{(E) \gt (C) \gt (A) \gt (D) \gt (B)}\)", r"\(\mathrm{(C) \lt (E) \lt (D) \lt (A) \lt (B)}\)"),
  ["D"],
  p(r"Energy level can be determined by comparing \((n + \ell)\) values",
    r"(A) \(n = 4,\ \ell = 1 \Rightarrow (n + \ell) = 5\)",
    r"(B) \(n = 4,\ \ell = 2 \Rightarrow (n + \ell) = 6\)",
    r"(C) \(n = 3,\ \ell = 1 \Rightarrow (n + \ell) = 4\)",
    r"(D) \(n = 3,\ \ell = 2 \Rightarrow (n + \ell) = 5\)",
    r"(E) \(n = 4,\ \ell = 0 \Rightarrow (n + \ell) = 4\)",
    r"For same value of \((n + \ell)\), orbital having higher value of n, will have more energy.",
    r"\(\mathrm{(B) \gt (A) \gt (D) \gt (E) \gt (C)}\)"))

at(17)

q(46, ALD,
  p("Identify major product \"X\" formed in the following reaction :",
    img(46, 17, (185, 250, 510, 325),
        "Reaction: benzene with CO, HCl, anhydrous AlCl3/CuCl gives X (major product)")),
  opts(img(46, 17, (216, 325, 370, 432), "Benzoyl chloride: benzene ring attached to C(=O)Cl"),
       img(46, 17, (465, 330, 650, 432), "Benzophenone: two benzene rings joined by C=O"),
       img(46, 17, (732, 360, 860, 435), "Benzaldehyde: benzene ring with CHO"),
       img(46, 17, (958, 362, 1092, 435), "Benzyl chloride: benzene ring with CH2Cl")),
  ["C"],
  p(r"This is Gattermann-Koch reaction",
    img(46, 17, (185, 485, 465, 560),
        "Reaction: benzene + CO + HCl with AlCl3/CuCl gives benzaldehyde (benzene ring with CHO)")))

q(47, HC,
  p("Identify the product A and product B in the following set of reactions.",
    img(47, 17, (185, 626, 545, 765),
        "Scheme: CH3-CH=CH2 reacts with H2O, H+ to give major product A; and with (BH3)2 followed by H2O, H2O2, OH(-) to give major product B")),
  opts(r"A-\(\mathrm{CH_3CH_2CH_2}\)-OH, B-\(\mathrm{CH_3CH_2CH_2}\)-OH",
       r"A-\(\mathrm{CH_3CH_2CH_2}\)-OH, B-\(\mathrm{CH_3CH(OH)CH_3}\)",
       r"A-\(\mathrm{CH_3CH(OH)CH_3}\), B-\(\mathrm{CH_3CH_2CH_2}\)-OH",
       r"A-\(\mathrm{CH_3CH_2CH_3}\), B-\(\mathrm{CH_3CH_2CH_3}\)"),
  ["C"],
  p(r"(1) Hydration Reaction :",
    r"\(\mathrm{CH_3-CH=CH_2 + H^+ \longrightarrow CH_3-\overset{+}{C}H-CH_3}\) (More stable)",
    r"\(\mathrm{CH_3-\overset{+}{C}H-CH_3 + H_2O \longrightarrow CH_3-CH(OH)-CH_3 + H^+}\) (A)",
    r"(2) Hydroboration Oxidation Reaction :",
    r"\(\mathrm{3CH_3-CH=CH_2 + B_2H_6 \xrightarrow{THF} 2(CH_3CH_2CH_2)_3B}\)",
    r"\(\mathrm{(CH_3CH_2CH_2)_3B + 3H_2O_2 \xrightarrow{OH^-} 3CH_3CH_2CH_2OH + H_3BO_3}\) (B)"))

q(48, PB,
  p("On reaction of Lead Sulphide with dilute nitric acid which of the following is not formed ?"),
  opts("Lead nitrate", "Sulphur", "Nitric oxide", "Nitrous oxide"),
  ["D"],
  p(r"\(\mathrm{PbS + HNO_3 \rightarrow Pb(NO_3)_2 + NO + S + H_2O}\)",
    r"Nitrous oxide (\(\mathrm{N_2O}\)) is not formed during the reaction."))

at(18)

q(49, "Practical Chemistry",
  p("Identify the <strong>incorrect</strong> statements regarding primary standard of titrimetric analysis",
    "(A) It should be purely available in dry form.",
    "(B) It should not undergo chemical change in air.",
    "(C) It should be hygroscopic and should react with another chemical instantaneously and stoichiometrically.",
    "(D) It should be readily soluble in water.",
    r"(E) \(\mathrm{KMnO_4}\) &amp; NaOH can be used as primary standard.",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(C) and (D) only", "(B) and (E) only", "(A) and (B) only", "(C) and (E) only"),
  ["D"],
  p(r"\(\mathrm{KMnO_4}\) &amp; NaOH \(\rightarrow\) Secondary standard.",
    "Primary standard should not be Hygroscopic."))

q(50, "Solutions",
  p(r"0.05M \(\mathrm{CuSO_4}\) when treated with 0.01M \(\mathrm{K_2Cr_2O_7}\) gives green colour solution of \(\mathrm{Cu_2Cr_2O_7}\). The [SPM : Semi Permeable Membrane]",
    img(50, 18, (188, 603, 395, 672),
        "Container divided by a semi-permeable membrane (SPM): Side X holds K2Cr2O7 on the left and Side Y holds CuSO4 on the right"),
    "Due to osmosis :"),
  opts("Green colour formation observed on side Y.", "Green colour formation observed on side X.",
       r"Molarity of \(\mathrm{K_2Cr_2O_7}\) solution is lowered.", r"Molarity of \(\mathrm{CuSO_4}\) solution is lowered."),
  ["D"],
  p("Only solvent Molecules are allowed to pass through the SPM.",
    img(50, 18, (190, 815, 390, 945),
        "Membrane drawn as a vertical line between K2Cr2O (left) and CuSO4 (right). An arrow points from left to right across the membrane. Left side marked V down, M up; right side marked V up, M down")))

q(51, "Thermodynamics",
  p(r"The heat of solution of anhydrous \(\mathrm{CuSO_4}\) and \(\mathrm{CuSO_4{\cdot}5H_2O}\) are \(-70\) kJ \(\mathrm{mol^{-1}}\) and \(+12\) kJ \(\mathrm{mol^{-1}}\) respectively. The heat of hydration of \(\mathrm{CuSO_4}\) to \(\mathrm{CuSO_4{\cdot}5H_2O}\) is \(-x\) kJ. The value of x is_____."),
  [],
  {"value": 82, "tolerance": 0},
  p(r"(1) \(\mathrm{CuSO_4(s) + 5H_2O \xrightarrow{x} CuSO_4{\cdot}5H_2O}\)",
    r"(2) \(\mathrm{CuSO_4{\cdot}5H_2O + H_2O \xrightarrow{12} CuSO_4(aq)}\)",
    r"\(\mathrm{CuSO_4 + H_2O \xrightarrow{-70} CuSO_4(aq)}\)",
    r"from (1) &amp; (2)",
    r"\(-70 = x + 12 \Rightarrow x = -82\)"),
  note="The working calls the heat of hydration x and obtains x = -82; in the question's convention (heat of hydration = -x kJ) the value of x is 82, which is the printed answer.")

q(52, "Chemical Kinetics",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : The rate law for the reaction A + B \(\rightarrow\) C is rate (r) = \(\mathrm{k[A]^2[B]}\). When the concentration of both A and B is doubled, the reaction rate is increased \"x\" times.",
    "<strong>Statement II</strong> :",
    img(52, 19, (185, 135, 420, 295),
        "Graph of concentration of R (vertical axis) against time (horizontal axis): a straight line falling from [R0] on the vertical axis, with the slope labelled -K"),
    r"The figure is showing \"the variation in concentration against time plot\" for a \"y\" order reaction.",
    "The value of x + y is _____________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(r = K[A]^2[B]\)",
    "if conc. are doubled",
    r"\(r' = K[2A]^2[2B]^1\)",
    r"\(r' = 8r \Rightarrow x = 8\)",
    img(52, 19, (185, 475, 325, 600),
        "Graph of concentration C against time t: a straight line falling from the vertical axis, with the slope labelled -K"),
    r"\(\Rightarrow\) Zero order, \(y = 0\)",
    r"\(x + y = 8\)"))

at(19)

q(53, GOC,
  p("How many compounds among the following compounds show inductive, mesomeric as well as hyperconjugation effects?",
    img(53, 19, (185, 735, 560, 1050),
        "Eight structures: methoxybenzene; (CH3)2CH-CH=CH-C(=O)-CH3 (an enone); benzene; chlorocyclohexane; nitrobenzene with an isopropyl group on the adjacent ring carbon; nitrobenzene with a CH(CH3)-CH=CH2 group on the adjacent ring carbon; 1,3-dimethylbenzene; and a cyclohexene with COCH3 and CH3 on the two double-bond carbons")),
  [],
  {"value": 4, "tolerance": 0},
  p(img(53, 19, (185, 1095, 490, 1280),
        "The four structures that show all three effects: the enone (CH3)2CH-CH=CH-C(=O)-CH3; nitrobenzene with an isopropyl group on the adjacent ring carbon; nitrobenzene with a CH(CH3)-CH=CH2 group on the adjacent ring carbon; and the cyclohexene with COCH3 and CH3 on the double bond")),
  )

q(54, "Electrochemistry",
  p(r"The standard reduction potentials at 298 K for the following half cells are given below :",
    r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O}\), \(E^\circ = 1.33\) V",
    r"\(\mathrm{Fe^{3+}(aq) + 3e^- \rightarrow Fe}\), \(E^\circ = -0.04\) V",
    r"\(\mathrm{Ni^{2+}(aq) + 2e^- \rightarrow Ni}\), \(E^\circ = -0.25\) V",
    r"\(\mathrm{Ag^+(aq) + e^- \rightarrow Ag}\), \(E^\circ = 0.80\) V",
    r"\(\mathrm{Au^{3+}(aq) + 3e^- \rightarrow Au}\), \(E^\circ = 1.40\) V",
    r"Consider the given electrochemical reactions,",
    r"The number of metal(s) which will be oxidized be \(\mathrm{Cr_2O_7^{2-}}\), in aqueous solution is __________."),
  [],
  {"value": 3, "tolerance": 0},
  p("Fe, Ni, Ag will be oxidized due to lower S.R.P."))

at(20)

q(55, "Thermodynamics",
  p(r"When equal volume of 1M HCl and 1M \(\mathrm{H_2SO_4}\) are separately neutralised by excess volume of 1M NaOH solution. x and y kJ of heat is liberated respectively. The value of y/x is __________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{H^+ + OH^- \rightarrow H_2O \Rightarrow x}\)",
    r"\(\mathrm{2H^+ + 2OH^- \rightarrow 2H_2O \Rightarrow 2x = y \Rightarrow y/x = 2}\)"))

q(56, "Solutions",
  p(r"Molarity (M) of an aqueous solution containing x g of anhyd. \(\mathrm{CuSO_4}\) in 500 mL solution at 32 \(^\circ\)C is \(2 \times 10^{-1}\) M. Its molality will be _______ \(\times 10^{-3}\) m. (nearest integer).",
    "[Given density of the solution = 1.25 g/mL.]"),
  [],
  {"value": 164, "tolerance": 0},
  p(r"\(M_{solution} = v_{solution} \times d_{solution}\)",
    r"\(= 500 \times 1.25 = 625\) g",
    r"Mass of solute (x) = \(0.2 \times 0.5 \times 159.5 = 15.95\)",
    r"\(n_{solute} = 0.1\),",
    r"Mass of solvent = Mass of solution \(-\) Mass of solute",
    r"\(= 625 - 15.95 = 609.05\)",
    r"\[m = \frac{0.1}{\frac{609.05}{1000}} \Rightarrow m = 0.164 = 164 \times 10^{-3}\]"))

q(57, BOND,
  p("The total number of species from the following in which one unpaired electron is present, is _______.",
    r"\(\mathrm{N_2,\ O_2,\ C_2^-,\ O_2^-,\ O_2^{2-},\ H_2^+,\ CN^-,\ He_2^+}\)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"One unpaired \(e^-\) is present in :",
    r"\(\mathrm{C_2^-;\ O_2^-;\ H_2^+;\ He_2^+}\)"))

q(58, "Coordination Compounds",
  p("Number of ambidentate ligands among the following is ________.",
    r"\(\mathrm{NO_2^-,\ SCN^-,\ C_2O_4^{2-},\ NH_3,\ CN^-,\ SO_4^{2-},\ H_2O}\)"),
  [],
  {"value": 3, "tolerance": 0},
  p("Ligands which have two different donor sites but at a time connects with only one donor site to central metal are ambidentate ligands.",
    r"Ambidentate ligands are \(\mathrm{NO_2^-}\), \(\mathrm{SCN^-}\), \(\mathrm{CN^-}\)"))

q(59, "Biomolecules",
  p("Total number of essential amino acid among the given list of amino acids is _______.",
    "Arginine, Phenylalanine, Aspartic acid, Cysteine, Histidine, Valine, Proline"),
  [],
  {"value": 4, "tolerance": 0},
  p("Essential Amino acids are :-",
    "Arginine, Phenylalanine, Histidine, Valine"))

q(60, DF,
  p("Number of colourless lanthanoid ions among the following is _________.",
    r"\(\mathrm{Eu^{3+},\ Lu^{3+},\ Nd^{3+},\ La^{3+},\ Sm^{3+}}\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{La^{+3} - [Xe]4f^0}\)",
    r"\(\mathrm{Nd^{+3} - [Xe]4f^3}\)",
    r"\(\mathrm{Sm^{+3} - [Xe]4f^5}\)",
    r"\(\mathrm{Eu^{+3} - [Xe]4f^6}\)",
    r"\(\mathrm{Lu^{+3} - [Xe]4f^{14}}\)",
    r"\(\mathrm{La^{+3}}\) and \(\mathrm{Lu^{+3}}\) do not show any colour because no unpaired electron is present."))

paper.save()
