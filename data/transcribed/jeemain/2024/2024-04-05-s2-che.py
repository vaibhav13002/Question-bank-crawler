"""5 Apr 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-05-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(31, "Chemical Bonding and Molecular Structure",
  p("Match <strong>List -I</strong> with <strong>List -II</strong>.",
    '<table><tr><th>List - I</th><th>List - II</th></tr>'
    r'<tr><td>(A) \(\mathrm{ICl}\)</td><td>(I) T -Shape</td></tr>'
    r'<tr><td>(B) \(\mathrm{ICl_3}\)</td><td>(II) Square pyramidal</td></tr>'
    r'<tr><td>(C) \(\mathrm{ClF_5}\)</td><td>(III) Pentagonal bipyramidal</td></tr>'
    r'<tr><td>(D) \(\mathrm{IF_7}\)</td><td>(IV) Linear</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A)–(I), (B)–(IV), (C)–(III), (D)–(II)", "(A)–(I), (B)–(III), (C)–(II), (D)–(IV)",
       "(A)–(IV), (B)–(I), (C)–(II), (D)–(III)", "(A)–(IV), (B)–(III), (C)–(II), (D)–(I)"),
  ["C"],
  p(r"A. \(\mathrm{I-Cl}\) : (IV) linear",
    img(31, 11, (185, 535, 600, 875), "Structures: B, ICl3 with two lone pairs on iodine, T-shaped (I); C, ClF5 with one lone pair on chlorine, square pyramidal (II); D, IF7 with seven fluorines, pentagonal bipyramidal (III)")))

q(32, "Practical Chemistry",
  p(r"While preparing crystals of Mohr's salt, dil. \(\mathrm{H_2SO_4}\) is added to a mixture of ferrous sulphate and ammonium sulphate, before dissolving this mixture in water, dil. \(\mathrm{H_2SO_4}\) is added here to:"),
  opts("prevent the hydrolysis of ferrous sulphate", "prevent the hydrolysis of ammonium sulphate",
       "make the medium strongly acidic", "increase the rate of formation of crystals"),
  ["A"],
  p(r"\(\mathrm{Fe^{+2}}\) ions undergoes hydrolysis, therefore while preparing aqueous solution of ferrous sulphate and ammonium sulphate in water dilute sulphuric acid is added to prevent hydrolysis of ferrous sulphate."))

q(33, "Haloalkanes and Haloarenes",
  p("Identify the major product in the following reaction.",
    img(33, 11, (185, 1232, 530, 1315), r"1-Bromo-1-methylcyclopentane treated with hydroxide ion in C2H5OH (alcoholic base), giving the major product")),
  opts(img(33, 11, (215, 1338, 350, 1408), "Cyclopentane ring with an exocyclic =CH2 double bond"),
       img(33, 11, (468, 1330, 600, 1408), "Cyclopentene ring with a Br on the carbon next to the double bond"),
       img(33, 11, (732, 1343, 850, 1408), "1-Methylcyclopentene: a cyclopentene ring with the double bond to the carbon carrying the CH3 group"),
       img(33, 11, (965, 1340, 1090, 1408), "Methylcyclopentane: a saturated cyclopentane ring with a CH3 group")),
  ["C"],
  p(img(33, 12, (185, 136, 560, 245), r"Mechanism: hydroxide removes a hydrogen from the ring carbon next to C(CH3)(Br) with loss of Br-, giving 1-methylcyclopentene (E2 elimination, Saytzeff product)")))

at(12)

q(34, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct nomenclature for the following compound is:",
    img(34, 12, (185, 305, 470, 410), "Skeletal structure: CH2=CH-CH2-CH(OH)-CH2-CH(CHO)-COOH, i.e. a chain with a terminal C=C, an OH on the fourth carbon from the acid end, and a formyl (CHO) group on the carbon next to the COOH")),
  opts("2–carboxy–4–hydroxyhept–6–enal", "2–carboxy–4–hydroxyhept–7–enal",
       "2–formyl–4–hydroxyhept–6–enoic acid", "2–formyl–4–hydroxyhept–7–enoic acid"),
  ["C"],
  p(img(34, 12, (185, 520, 560, 680), "The same compound numbered 1 to 7 from the COOH carbon (C1): CHO on C2, OH on C4, double bond between C6 and C7 (CH2)"),
    "2-formyl-4-hydroxyhept-6-enoic acid"))

q(35, "Chemical Bonding and Molecular Structure",
  p(r"Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> \(\mathrm{NH_3}\) and \(\mathrm{NF_3}\) molecule have pyramidal shape with a lone pair of electrons on nitrogen atom. The resultant dipole moment of \(\mathrm{NH_3}\) is greater than that of \(\mathrm{NF_3}\).",
    r"<strong>Reason (R) :</strong> In \(\mathrm{NH_3}\), the orbital dipole due to lone pair is in the same direction as the resultant dipole moment of the N–H bonds. F is the most electronegative element.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is false but (R) is true",
       "(A) is true but (R) is false",
       "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)"),
  ["A"],
  p(img(35, 12, (185, 1065, 310, 1180), "NF3: pyramidal, lone-pair dipole pointing up, the three N-F bond dipoles pointing towards F (away from the lone pair side), so they oppose the lone pair dipole"),
    r"Resultant dipole moment = \(0.80 \times 10^{-30}\) Cm",
    img(35, 12, (185, 1230, 300, 1340), "NH3: pyramidal, lone-pair dipole pointing up, the three N-H bond dipoles pointing towards N, so they add to the lone pair dipole"),
    r"Resultant dipole moment = \(4.90 \times 10^{-30}\) cm"))

at(13)

q(36, "Equilibrium",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> On passing \(\mathrm{HCl_{(g)}}\) through a saturated solution of \(\mathrm{BaCl_2}\), at room temperature white turbidity appears.",
    r"<strong>Statement II :</strong> When HCl gas is passed through a saturated solution of NaCl, sodium chloride is precipitated due to common ion effect.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect",
       "Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are correct"),
  ["A"],
  p(r"\(\mathrm{BaCl_2}\), NaCl are soluble but on adding HCl(g) to \(\mathrm{BaCl_2}\), NaCl solutions, Sodium or Barium chlorides may precipitate out, as a consequence of the law of mass action."))

q(37, "Coordination Compounds",
  p(r"The metal atom present in the complex MABXL (where A, B, X and L are unidentate ligands and M is metal) involves \(sp^3\) hybridization. The number of geometrical isomers exhibited by the complex is:"),
  opts("4", "0", "2", "3"),
  ["B"],
  p("Tetrahedral complex does not show geometrical isomerism."))

q(38, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Match <strong>List –I</strong> with <strong>List –II</strong>.",
    '<table><tr><th></th><th>List-I (Pair of Compounds)</th><th></th><th>List-II (Isomerism)</th></tr>'
    '<tr><td>(A)</td><td>n-propanol and Isopropanol</td><td>(I)</td><td>Metamerism</td></tr>'
    '<tr><td>(B)</td><td>Methoxypropane and ethoxyethane</td><td>(II)</td><td>Chain Isomerism</td></tr>'
    '<tr><td>(C)</td><td>Propanone and propanal</td><td>(III)</td><td>Position Isomerism</td></tr>'
    '<tr><td>(D)</td><td>Neopentane and Isopentane</td><td>(IV)</td><td>Functional Isomerism</td></tr></table>'),
  opts("(A)–(II), (B)–(I), (C)–(IV), (D)–(III)", "(A)–(III), (B)–(I), (C)–(II), (D)–(IV)",
       "(A)–(I), (B)–(III), (C)–(IV), (D)–(II)", "(A)–(III), (B)–(I), (C)–(IV), (D)–(II)"),
  ["D"],
  p(img(38, 13, (185, 834, 665, 1150), "Pairs of structures: 1-propanol and 2-propanol are position isomers; methoxypropane and ethoxyethane are metamers; propanone and propanal are functional isomers; neopentane and isopentane are chain isomers")))

q(39, "Electrochemistry",
  p(r"The quantity of silver deposited when one coulomb charge is passed through \(\mathrm{AgNO_3}\) solution:"),
  opts(r"0.1 g atom of silver", "1 chemical equivalent of silver", "1 g of silver", "1 electrochemical equivalent of silver"),
  ["D"],
  p(r"\(W = ZIt\)", r"\(W = ZQ\)", r"\(Q = \dfrac{W}{Z}\)", r"\(W = ZQ\) = (electrochemical equivalent)"))

at(14)

q(40, "Alcohols, Phenols and Ethers",
  p("Which one of the following reactions is NOT possible?"),
  opts(img(40, 14, (185, 135, 450, 235), "Anisole (methoxybenzene) treated with HBr gives phenol"),
       img(40, 14, (185, 238, 480, 308), "Phenol treated with HCl gives chlorobenzene"),
       img(40, 14, (185, 312, 460, 405), "Chlorobenzene treated with NaOH at high temperature, then H+, gives phenol"),
       img(40, 14, (185, 405, 455, 535), "Anisole treated with Cl2/AlCl3 gives 4-chloroanisole (para-chloromethoxybenzene)")),
  ["B"],
  p(img(40, 14, (185, 585, 560, 690), r"Phenol with HCl to give chlorobenzene: marked Not Possible, because the C-OH carbon is sp2 hybridised")))

q(41, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> The metallic radius of Na is 1.86 A° and the ionic radius of \(\mathrm{Na^+}\) is lesser than 1.86 A°.",
    "<strong>Statement II :</strong> Ions are always smaller in size than the corresponding elements.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is correct but Statement II is false", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is incorrect but Statement II is true"),
  ["A"],
  p(r"\(r_{Na} > r_{Na^+}\)", "So, Statement (I) is correct but size of anions are greater than size of neutral atoms. So statement (II) is incorrect."))

q(42, "Alcohols, Phenols and Ethers",
  p(img(42, 14, (185, 1025, 520, 1100), "CH3CH2-OH treated successively with (i) Jone's Reagent, (ii) KMnO4, (iii) NaOH, CaO, heat, to give P"),
    "Consider the above reaction sequence and identify the major product P."),
  opts("Methane", "Methanal", "Methoxymethane", "Methanoic acid"),
  ["A"],
  p(img(42, 14, (185, 1195, 790, 1395), "Ethanol with Jones reagent (CrO3 + H+) and KMnO4 gives acetic acid, CH3COOH; soda lime process (NaOH, CaO, heat) then gives CH4 + Na2CO3")))

at(15)

q(43, "Hydrocarbons",
  p("Consider the given chemical reaction :",
    img(43, 15, (190, 132, 520, 226), "Cyclohexene treated with KMnO4-H2SO4 and heat gives Product A"),
    'Product "A" is :'),
  opts("picric acid", "oxalic acid", "acetic acid", "adipic acid"),
  ["D"],
  p(img(43, 15, (185, 305, 585, 452), "Cyclohexene with KMnO4, H2SO4 undergoes oxidative cleavage of the ring double bond to give the open chain dicarboxylic acid HOOC-(CH2)4-COOH")))

q(44, "Electrochemistry",
  p("For the electro chemical cell",
    r"\(\mathrm{M|M^{2+}\,||\,X|X^{2-}}\)",
    r"If \(\mathrm{E^\circ_{(M^{2+}/M)}} = 0.46\) V and \(\mathrm{E^\circ_{(X/X^{2-})}} = 0.34\) V.",
    "Which of the following is correct ?"),
  opts(r"\(\mathrm{E_{cell}} = -0.80\) V", r"\(\mathrm{M + X \rightarrow M^{2+} + X^{2-}}\) is a spontaneous reaction",
       r"\(\mathrm{M^{2+} + X^{2-} \rightarrow M + X}\) is a spontaneous reaction", r"\(\mathrm{E_{cell}} = 0.80\) V"),
  ["C"],
  p(r"\(\mathrm{M|M^{+2}||X/X^{2-}}\)",
    r"\(\mathrm{E^\circ_{cell} = E^\circ_{(M^{2+}/M)} + E^\circ_{(X/X^{2-})}}\)",
    r"\(= -0.46 + 0.34 = -0.12\) V",
    r"As \(\mathrm{E^\circ_{cell}}\) is negative so anode becomes cathode and cathode become anode. Spontaneous reaction will be \(\mathrm{M^{+2} + X^{2-} \longrightarrow M + X}\)"))

q(45, "Some Basic Concepts of Chemistry",
  p(r"The number of moles of methane required to produce 11 g \(\mathrm{CO_2(g)}\) after complete combustion is:",
    r"(Given molar mass of methane in g \(\mathrm{mol^{-1}}\) : 16"),
  opts("0.75", "0.25", "0.35", "0.5"),
  ["B"],
  p(r"\(\mathrm{C_nH_{2n+2} + \dfrac{3n+1}{2}\,O_2 \longrightarrow nCO_2 + (n+1)H_2O}\)",
    r"\(\mathrm{CH_4 + 2O_2 \longrightarrow CO_2 + 2H_2O}\)",
    r"4 g &emsp; 11 g &emsp; (0.25 mole &emsp; 0.25 mole)",
    r"0.25 mole \(\mathrm{CH_4}\) gives 0.25 mole (or 11 g) \(\mathrm{CO_2}\)"))

q(46, "Coordination Compounds",
  p(r"The number of complexes from the following with no electrons in the \(\mathrm{t_2}\) orbital is ________.",
    r"\(\mathrm{TiCl_4,\ [MnO_4]^-,\ [FeO_4]^{2-},\ [FeCl_4]^-,\ [CoCl_4]^{2-}}\)"),
  opts("3", "1", "4", "2"),
  ["A"],
  p(r"\(\mathrm{TiCl_4 \Rightarrow Ti^{+4}}\) : \(e^0 t_2^0\)",
    r"\(\mathrm{MnO_4^- \Rightarrow Mn^{+7}}\) : \(e^0 t_2^0\)",
    r"\(\mathrm{FeO_4^{2-} \Rightarrow Fe^{+6}}\) : \(e^2 t_2^0\)",
    r"\(\mathrm{FeCl_4^{2-} \Rightarrow Fe^{+2}}\) : \(e^3 t_2^3\)",
    r"\(\mathrm{CoCl_4^{2-} \Rightarrow Co^{+2}}\) : \(e^4 t_2^3\)"),
  note=r"The solution writes the complex as \(\mathrm{FeCl_4^{2-}}\) (Fe+2), while the question has \([FeCl_4]^-\); the count of 3 is unchanged. Printed as is.")

at(16)

q(47, "The d- and f-Block Elements",
  p(r"The number of ions from the following that have the ability to liberate hydrogen from a dilute acid is ________. \(\mathrm{Ti^{2+},\ Cr^{2+}}\) and \(\mathrm{V^{2+}}\)"),
  opts("0", "2", "3", "1"),
  ["C"],
  p(r"The ions \(\mathrm{Ti^{+2}}\), \(\mathrm{V^{+2}}\), \(\mathrm{Cr^{+2}}\) are strong reducing agents and will liberate hydrogen from a dilute acid, eg.",
    r"\(\mathrm{2Cr^{+2}_{(aq.)} + 2H^+_{(aq.)} \rightarrow 2Cr^{+3}_{(aq.)} + H_2(g)}\)"))

q(48, "Hydrocarbons",
  p("Identify A and B in the given chemical reaction sequence : -",
    img(48, 16, (190, 313, 605, 455), "Benzene treated with succinic anhydride and AlCl3 gives A; A with Zn-Hg/HCl gives B; B with H+ gives 1-tetralone (a benzene ring fused to a cyclohexanone ring)")),
  opts(img(48, 16, (185, 460, 520, 536), "A: benzene ring-CH2CH2CH2-COOH (4-phenylbutanoic acid); B: benzene ring-CH2CH2CH2CH2-OH (4-phenylbutan-1-ol)"),
       img(48, 16, (185, 536, 525, 630), "A: 4-oxo-4-phenylbutanoic acid (benzene ring-CO-CH2CH2-COOH); B: 4-phenylbutanoic acid (benzene ring-CH2CH2CH2-COOH)"),
       img(48, 16, (185, 632, 530, 747), "A: 1,4-naphthoquinone-type compound (a benzene ring fused to a ring with two ketone groups, 1,4-positions, saturated); B: naphthalene"),
       img(48, 16, (185, 748, 525, 865), "A: tetralin-1,4-dione (a benzene ring fused to a six-membered ring with two C=O groups); B: tetralin-1,4-diol (a benzene ring fused to a ring with two OH groups)")),
  ["B"],
  p(img(48, 16, (185, 915, 925, 1140), "Benzene with succinic anhydride and AlCl3 (electrophilic substitution) gives 4-oxo-4-phenylbutanoic acid (A); Zn-Hg/HCl (Clemmensen reduction) gives 4-phenylbutanoic acid (B); H+ (electrophilic substitution) gives 1-tetralone")))

q(49, "The p-Block Elements",
  p("The correct statements from the following are :",
    r"(A) The decreasing order of atomic radii of group 13 elements is Tl &gt; In &gt; Ga &gt; Al &gt; B.",
    "(B) Down the group 13 electronegativity decreases from top to bottom.",
    "(C) Al dissolves in dil. HCl and liberate H<sub>2</sub> but conc. HNO<sub>3</sub> renders Al passive by forming a protective oxide layer on the surface.",
    r"(D) All elements of group 13 exhibits highly stable +1 oxidation state.",
    r"(E) Hybridisation of Al in \(\mathrm{[Al(H_2O)_6]^{3+}}\) ion is \(sp^3d^2\).",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(C) and (E) only", "(A), (C) and (E) only", "(A), (B), (C) and (E) only", "(A) and (C) only"),
  ["A"],
  p(r"A. size order Tl &gt; In &gt; Al &gt; Ga &gt; B",
    r"B. Electronegativity order B &gt; Al &lt; Ga &lt; In &lt; Tl",
    r"D. B, Al are more stable in +3 oxidation state",
    "So, only C, E statements are correct."))

at(17)

q(50, "Biomolecules",
  p("Coagulation of egg, on heating is because of :"),
  opts("Denaturation of protein occurs", "The secondary structure of protein remains unchanged",
       "Breaking of the peptide linkage in the primary structure of protein occurs",
       "Biological property of protein remains unchanged"),
  ["A"],
  p("Coagulation of egg give primary structure of protein, which is known as denaturation of protein"))

q(51, "Thermodynamics",
  p(r"Combustion of 1 mole of benzene is expressed at \(\mathrm{C_6H_6(l) + \dfrac{15}{2}\,O_2(g) \rightarrow 6CO_2(g) + 3H_2O(l)}\).",
    r"The standard enthalpy of combustion of 2 mol of benzene is \(-\)'x' kJ. x = ______.",
    r"(1) standard Enthalpy of formation of 1 mol of \(\mathrm{C_6H_6(l)}\), for the reaction \(\mathrm{6C(graphite) + 3H_2(g) \rightarrow C_6H_6(l)}\) is 48.5 kJ \(\mathrm{mol^{-1}}\).",
    r"(2) Standard Enthalpy of formation of 1 mol of \(\mathrm{CO_2(g)}\), for the reaction \(\mathrm{C(graphite) + O_{2(g)} \rightarrow CO_2(g)}\) is \(-393.5\) kJ \(\mathrm{mol^{-1}}\).",
    r"(3) Standard Enthalpy of formation of 1 mol of \(\mathrm{H_2O(l)}\), for the reaction \(\mathrm{H_2(g) + \dfrac{1}{2}O_2(g) \rightarrow H_2O(l)}\) is \(-286\) kJ \(\mathrm{mol^{-1}}\)."),
  [], {"value": 6535, "tolerance": 0},
  p(r"\(\mathrm{6C(graphite) + 3H_2(g) \rightarrow C_6H_6(l)}\); \(\Delta H = 48.5\) kJ/mol",
    r"\(\mathrm{C(graphite) + O_{2(g)} \rightarrow CO_2(g)}\); \(\Delta H = -393.5\) kJ/mol",
    r"\(\mathrm{H_2(g) + \dfrac{1}{2}O_2(g) \rightarrow H_2O(l)}\); \(\Delta H = -286\) kJ/mol",
    r"equation \(-\)(1) \(\times\) 1 + (2) \(\times\) 6 + (3) \(\times\) 3",
    r"\(-48.5 - 6 \times 393.5 - 3 \times 286 = -3267.5\) kJ for 1 mol",
    r"\(= -6535\) kJ for 2 mol",
    "6535 kJ"))

q(52, "The d- and f-Block Elements",
  p(r"The fusion of chromite ore with sodium carbonate in the presence of air leads to the formation of products A and B along with the evolution of \(\mathrm{CO_2}\).",
    r"The sum of spin-only magnetic moment values of A and B is ___ B.M. (Nearest integer)",
    "(Given atomic number : C : 6, Na : 11, O : 8, Fe : 26, Cr : 24]"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{4FeCr_2O_4 + 8Na_2CO_3 + 7O_2 \rightarrow 8Na_2CrO_4 + 2Fe_2O_3 + 8CO_2}\) (A = \(\mathrm{Na_2CrO_4}\), B = \(\mathrm{Fe_2O_3}\))",
    "Spin only magnetic moment",
    r"For \(\mathrm{Na_2CrO_4}\) : \(\mu_B = 0\)",
    r"For \(\mathrm{Fe_2O_3}\) : \(\mu_B = 5.9\)",
    "sum = 5.9"))

at(18)

q(53, "Amines",
  p(r"X of ethanamine was subjected to reaction with \(\mathrm{NaNO_2}\)/HCl followed by hydrolysis to liberate \(\mathrm{N_2}\) and HCl. The HCl generated was completely neutralised by 0.2 moles of NaOH. X is ____ g."),
  [], {"value": 9, "tolerance": 0},
  p(img(53, 18, (185, 205, 745, 385), "Ethylamine (0.2 mole, molecular weight 45) with NaNO2 + HCl gives the ethyldiazonium chloride; hydrolysis (HOH) gives CH3CH2OH + N2 + HCl (0.2 mole)"),
    r"\(45 \times 0.2 = 9\) gm"))

q(54, "Structure of Atom",
  p(r"In an atom, total number of electrons having quantum numbers \(n = 4\), \(|m_l| = 1\) and \(m_s = -\dfrac{1}{2}\) is"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(n = 4\)",
    r"\(\ell = 0\) : \(m_\ell = 0\)",
    r"\(\ell = 1\) : \(m_\ell = -1, 0, +1\)",
    r"\(\ell = 2\) : \(m_\ell = -2, -1, 0, +1, +2, +3\)",
    r"So number of orbital associated with \(n = 4,\ |m_\ell| = 1\) are 6",
    r"Now each orbital contain one \(e^-\) with \(m_s = -\dfrac{1}{2}\)"),
  note=r"The solution's table of \(m_\ell\) values is garbled (the row for \(\ell = 2\) lists \(m_\ell\) up to +3, and \(\ell = 3\) is missing); the orbital count of 6 and the answer are right (\(\ell = 1, 2, 3\) give two orbitals each). Printed as is.")

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Using the given figure, the ratio of \(R_f\) values of sample A and sample C is \(x \times 10^{-2}\). Value of x is ________.",
    img(55, 18, (200, 785, 565, 1090), "Paper chromatography of samples A, B, C: baseline at 0.0 cm, sample A spot at 5.0 cm, sample B at 6.5 cm, sample C at 10.0 cm and the solvent front at 12.5 cm; the samples (A, B, C) are applied on the base line")),
  [], {"value": 50, "tolerance": 0},
  p(r"\(R_f\) of A = \(\dfrac{5}{12.5}\)",
    r"\(R_f\) of C = \(\dfrac{10}{12.5}\)",
    r"Ratio = \(\dfrac{R_{f(A)}}{R_{f(C)}} = \dfrac{1}{2} = 0.5\) or \(50 \times 10^{-2}\)"))

q(56, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the Claisen-Schmidt reaction to prepare 351 g of dibenzalacetone using 87 g of acetone, the amount of benzaldehyde required is __________g. (Nearest integer)"),
  [], {"value": 318, "tolerance": 0},
  p("Claisen Schmidt reaction",
    img(56, 19, (185, 145, 870, 320), "Benzaldehyde (2 mole) + acetone (1 mole) with NaOH gives dibenzalacetone, PhCH=CH-CO-CH=CHPh (1 mole); for 3 mole benzaldehyde and 1.5 mole acetone, 351 g = 1.5 mole of dibenzalacetone is obtained"),
    "mw of benzaldehyde = 106",
    r"\(106 \times 3 = 318\) gm. Benzaldehyde is required to give 1.5 mole (or 351 gm) product"))

at(19)

q(57, "Chemical Kinetics",
  p(r"Consider the following single step reaction in gas phase at constant temperature.",
    r"\(\mathrm{2A_{(g)} + B_{(g)} \rightarrow C_{(g)}}\)",
    r"The initial rate of the reaction is recorded as \(r_1\) when the reaction starts with 1.5 atm pressure of A and 0.7 atm pressure of B. After some time, the rate \(r_2\) is recorded when the pressure of C becomes 0.5 atm. The ratio \(r_1 : r_2\) is ________ \(\times 10^{-1}\). (Nearest integer)"),
  [], {"value": 315, "tolerance": 0},
  p(r"\(\mathrm{2A(g) + B(g) \longrightarrow C(g)}\)",
    r"\(r_1\) : 1.5 atm, 0.7 atm",
    r"\(r_2\) : 0.5 atm, 0.2 atm, 0.5 atm",
    r"\(\because\ r = K[P_A]^2[P_B]\)",
    r"\(r_1 = K[1.5]^2[0.7]\)",
    r"\(r_2 = K[0.5]^2[0.2]\)",
    r"\(\dfrac{r_1}{r_2} = 9 \times \dfrac{7}{2} = 31.5 = 315 \times 10^{-1} = 315\)"))

q(58, "Hydrocarbons",
  p(r"The product (C) in the following sequence of reactions has ________ \(\pi\) bonds.",
    img(58, 19, (205, 805, 705, 885), "Propylbenzene (a benzene ring with an n-propyl chain) treated with KMnO4-KOH and heat gives A; A with H3O+ gives B; B with Br2/FeBr3 gives C")),
  [], {"value": 4, "tolerance": 0},
  p(img(58, 19, (185, 920, 435, 1400), "A is potassium benzoate (benzene ring-COO- K+); B is benzoic acid; C is 3-bromobenzoic acid (benzene ring with COOH and Br in the meta position)"),
    r"\(\pi\) bonds = 4"))

at(20)

q(59, "Solutions",
  p(r"Considering acetic acid dissociates in water, its dissociation constant is \(6.25 \times 10^{-5}\). If 5 mL of acetic acid is dissolved in 1 litre water, the solution will freeze at \(-x \times 10^{-2}\) °C, provided pure water freezes at 0 °C. x = __________. (Nearest integer)",
    r"Given : \((K_f)_{water} = 1.86\) K kg \(\mathrm{mol^{-1}}\).",
    r"density of acetic acid is 1.2 g \(\mathrm{mL^{-1}}\)",
    r"molar mass of water = 18 g \(\mathrm{mol^{-1}}\).",
    r"molar mass of acetic acid = 60 g \(\mathrm{mol^{-1}}\)",
    r"density of water = 1 g \(\mathrm{cm^{-3}}\)",
    r"Acetic acid dissociates as \(\mathrm{CH_3COOH \rightleftharpoons CH_3COO^{\ominus} + H^{\oplus}}\)"),
  [], {"value": 19, "tolerance": 0},
  p(r"Mass of \(\mathrm{CH_3COOH}\) = V \(\times\) d = 5 ml \(\times\) 1.2 g/ml = 6 gm",
    r"\(n_{CH_3COOH} = \dfrac{6}{60} = 0.1\) mol",
    r"\(m_{CH_3COOH} \approx M_{CH_3COOH} = \dfrac{0.1}{1} = 0.1\) M",
    r"\(\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}\)",
    r"C &emsp; &emsp; 0 &emsp; &emsp; 0",
    r"\(C - C\alpha\) &emsp; \(C\alpha\) &emsp; \(C\alpha\)",
    r"\(K_a = \dfrac{C\alpha^2}{1-\alpha}\)",
    r"\(1 - \alpha \approx 1\)",
    r"\(\Rightarrow K_a = C\alpha^2\)",
    r"\(\alpha = \sqrt{\dfrac{K_a}{C}} = \sqrt{\dfrac{6.25 \times 10^{-5}}{0.1}} = 25 \times 10^{-3}\)",
    r"V. f. (i) = \(1 + \alpha(n-1) = 1 + \alpha(2-1) = 1 + \alpha = 1 + 25 \times 10^{-3} = 1.025\)",
    r"\(\Delta T_f = iK_f m = (1.025)(1.86)(0.1) = 0.19 = 19 \times 10^{-2}\)"))

q(60, "Chemical Bonding and Molecular Structure",
  p(r"Number of compounds from the following with zero dipole moment is ___________.",
    r"\(\mathrm{HF,\ H_2,\ H_2S,\ CO_2,\ NH_3,\ BF_3,\ CH_4,\ CHCl_3,\ SiF_4,\ H_2O_2,\ BeF_2}\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{H_2,\ CO_2,\ BF_3,\ CH_4,\ SiF_4,\ BeF_2}\)",
    "are symm. molecule so dipole moment is zero"))

paper.save()
