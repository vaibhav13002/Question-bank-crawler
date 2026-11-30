"""4 Apr 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(31, "Electrochemistry",
  p(r"What pressure (bar) of \(\mathrm{H_2}\) would be required to make emf of hydrogen electrode zero in pure water at \(25^\circ\mathrm{C}\) ?"),
  opts(r"\(10^{-14}\)", r"\(10^{-7}\)", "1", "0.5"),
  ["A"],
  p(r"\(\mathrm{2e^- + 2H^+(aq) \rightarrow H_2(aq)}\)",
    r"\[E = E^\circ - \frac{0.059}{n}\log\frac{P_{H_2}}{[H^+]^2}\]",
    r"\[0 = 0 - \frac{0.059}{2}\log\frac{P_{H_2}}{(10^{-7})^2}\]",
    r"\[\log\frac{P_{H_2}}{(10^{-7})^2} = 0\]",
    r"\[\frac{P_{H_2}}{10^{-14}} = 1\]"))

q(32, "Coordination Compounds",
  p("The correct sequence of ligands in the order of decreasing field strength is :"),
  opts(r"\(\mathrm{CO > H_2O > F^- > S^{2-}}\)",
       r"\(\mathrm{{}^-OH > F^- > NH_3 > CN^-}\)",
       r"\(\mathrm{NCS^- > EDTA^{4-} > CN^- > CO}\)",
       r"\(\mathrm{S^{2-} > {}^-OH > EDTA^{4-} > CO}\)"),
  ["A"],
  p(r"According to spectrochemical series ligand field strength is \(\mathrm{CO > H_2O > F^- > S^{2-}}\)"))

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List -I with List II:",
    img(33, 14, (190, 810, 742, 1352),
        "Table with List - I (Mechanism steps) and List - II (Effect). (A) aniline: the lone pair on NH2 is donated into the ring, giving a resonance structure with positively charged NH2 double bonded to the ring and a negative charge in the ring; (I) - E effect. (B) cyclohexene reacts with H+ to give a cyclohexyl carbocation with H on the adjacent carbon; (II) - R effect. (C) cyclohexene reacts with cyanide ion to give a cyclohexyl carbanion bearing CN; (III) + E effect. (D) nitrobenzene: ring electrons are withdrawn into the nitro group, giving a ring cation and N=O with O- ; (IV) + R effect"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) – (IV), (B) – (III), (C) – (I), (D) – (II)",
       "(A) – (III), (B) – (I), (C) – (II), (D) – (IV)",
       "(A) – (II), (B) – (IV), (C) – (III), (D) – (I)",
       "(A) – (I), (B) – (II), (C) – (IV), (D) – (III)"),
  ["A"],
  p(img(33, 15, (185, 260, 680, 745),
        "Four mechanism drawings with labels: aniline with lone pair donation to the ring, + R effect (NH2 electron donating); nitrobenzene with electron withdrawal into NO2, - R effect (NO2 electron withdrawing); cyclohexene plus H+ giving a carbocation, + E effect (H+ electron deficient species); cyclohexene plus cyanide giving a carbanion, - E effect (CN- electron deficient species)")))

at(15)

q(34, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"What will be the decreasing order of basic strength of the following conjugate bases ?",
    r"\(\mathrm{{}^-OH,\ RO^-,\ CH_3COO^-,\ Cl^-}\)"),
  opts(r"\(\mathrm{Cl^- > {}^-OH > RO^- > CH_3COO^-}\)",
       r"\(\mathrm{RO^- > {}^-OH > CH_3COO^- > Cl^-}\)",
       r"\(\mathrm{{}^-OH > RO^- > CH_3COO^- > Cl^-}\)",
       r"\(\mathrm{Cl^- > RO^- > {}^-OH > CH_3COO^-}\)"),
  ["B"],
  p("Strong acid have weak conjugate base",
    "Acidic strength :",
    r"\(\mathrm{H{-}Cl > CH_3COOH > H_2O > R{-}OH}\)",
    "Conjugate base strength :",
    r"\(\mathrm{Cl^- \lt CH_3COO^- \lt {}^-OH \lt RO^-}\)"))

q(35, "Equilibrium",
  p(r"In the precipitation of the iron group (III) in qualitative analysis, ammonium chloride is added before adding ammonium hydroxide to :"),
  opts("prevent interference by phosphate ions",
       r"decrease concentration of \(\mathrm{{}^-OH}\) ions",
       r"increase concentration of \(\mathrm{Cl^-}\) ions",
       r"increase concentration of \(\mathrm{NH_4^+}\) ions"),
  ["B"],
  p(r"\(\mathrm{NH_4OH \rightleftharpoons NH_4^+ + OH^-}\)",
    r"\(\mathrm{NH_4Cl \rightarrow NH_4^+ + Cl^-}\)",
    r"Due to common ion effect of \(\mathrm{NH_4^+}\), \(\mathrm{[OH^-]}\) decreases in such extent that only group-III cation can be precipitated, due to their very low \(K_{sp}\) in the range of \(10^{-38}\)."))

at(16)

q(36, "Hydrocarbons",
  p(img(36, 16, (185, 220, 640, 325),
        "Compound A: benzene ring with Br at the para position to a CH2-CH2Br side chain (compound A, 4-bromophenyl-CH2CH2Br), treated with NaOH (alc) to give B, then HBr in ether to give C"),
    r"Identify (B) and (C) and how are (A) and (C) related ?"),
  opts(img(36, 16, (222, 385, 722, 478),
           "(B) 4-hydroxyphenyl-CH2CH2Br; (C) 4-hydroxyphenyl-CH2CH2OH; related as functional group isomers"),
       img(36, 16, (222, 478, 722, 575),
           "(B) 4-hydroxyphenyl-CH2CH2Br; (C) 4-hydroxyphenyl-CH(Br)CH3; related as Derivative"),
       img(36, 16, (222, 575, 722, 672),
           "(B) 4-bromostyrene (4-bromophenyl-CH=CH2); (C) 4-bromophenyl-CH(Br)CH3; related as position isomers"),
       img(36, 16, (222, 672, 722, 765),
           "(B) 4-bromostyrene (4-bromophenyl-CH=CH2); (C) 4-bromophenyl-CH2CH2Br; related as chain isomers")),
  ["C"],
  p(img(36, 16, (180, 815, 720, 1275),
        "Reaction scheme: compound A (4-bromophenyl-CH2-CH2Br) with alcoholic NaOH, E2 elimination, gives B, 4-bromostyrene; B with HBr in ether (electrophilic addition) gives C, 4-bromophenyl-CH(Br)CH3"),
    "A and C are position isomer."))

at(17)

q(37, "Electrochemistry",
  p("One of the commonly used electrode is calomel electrode. Under which of the following categories calomel electrode comes ?"),
  opts("Metal – Insoluble Salt – Anion electrodes",
       "Oxidation – Reduction electrodes",
       "Gas – Ion electrodes",
       "Metal ion – Metal electrodes"),
  ["A"],
  p("Theory base"))

q(38, "Coordination Compounds",
  p(r"Number of complexes from the following with even number of unpaired \"d\" electrons is ____.",
    r"\(\mathrm{[V(H_2O)_6]^{3+}}\), \(\mathrm{[Cr(H_2O)_6]^{2+}}\), \(\mathrm{[Fe(H_2O)_6]^{3+}}\), \(\mathrm{[Ni(H_2O)_6]^{3+}}\), \(\mathrm{[Cu(H_2O)_6]^{2+}}\)",
    "[Given atomic numbers : V = 23, Cr = 24, Fe = 26, Ni = 28, Cu = 29]"),
  opts("2", "4", "5", "1"),
  ["A"],
  p(r"\(\mathrm{[V(H_2O)_6]^{3+} \rightarrow d^2sp^3}\)",
    r"\({}_{23}\mathrm{V} :-\ \mathrm{[Ar]3d^34s^2}\)",
    r"\(\mathrm{V^{+3} :-\ [Ar]3d^2}\), n = 2 (even number of unpaired \(\mathrm{e^-}\))",
    r"\(\mathrm{[Cr(H_2O)_6]^{2+} \rightarrow sp^3d^2}\)",
    r"\({}_{24}\mathrm{Cr} :-\ \mathrm{[Ar]3d^54s^1}\)",
    r"\(\mathrm{Cr^{+2} :-\ [Ar]3d^4}\), n = 4 (even number of unpaired \(\mathrm{e^-}\))",
    img(38, 17, (190, 640, 395, 745),
        "Orbital boxes of Cr2+ d4: upper e_g set of two boxes with one electron in the first box and the second empty; lower t2g set of three boxes each with one electron"),
    r"\(\mathrm{[Fe(H_2O)_6]^{3+} \rightarrow sp^3d^2}\)",
    r"\(\mathrm{Fe^{3+} :-\ [Ar]3d^54s^0}\)",
    r"n = 5 (odd number of unpaired \(\mathrm{e^-}\))",
    r"\(\mathrm{[Ni(H_2O)_6]^{3+} \rightarrow sp^3d^2}\)",
    r"\(\mathrm{Ni :-\ [Ar]3d^84s^2}\)",
    r"\(\mathrm{Ni^{+3} :-\ [Ar]3d^7}\), n = 3 (odd number of unpaired \(\mathrm{e^-}\))",
    r"\(\mathrm{[Cu(H_2O)_6]^{2+} \rightarrow sp^3d^2}\)",
    r"\(\mathrm{Cu :-\ [Ar]3d^94s^0}\)",
    r"n = 1 (odd number of unpaired \(\mathrm{e^-}\))"))

q(39, "Chemical Bonding and Molecular Structure",
  p("Which one of the following molecules has maximum dipole moment ?"),
  opts(r"\(\mathrm{NF_3}\)", r"\(\mathrm{CH_4}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{PF_5}\)"),
  ["C"],
  p(r"\(\mathrm{CH_4}\) and \(\mathrm{PF_5}\), \(\mu_{net} = 0\) (non polar)",
    r"\(\mu_{NH_3} \gt \mu_{NF_3}\)",
    r"In \(\mathrm{NH_3}\) the dipole moment is the vector addition of bond moment and lone pair moment; in \(\mathrm{NF_3}\) it is the vector subtraction of bond moment and lone pair moment."))

q(40, "Chemical Bonding and Molecular Structure",
  p(r"Number of molecules/ions from the following in which the central atom is involved in \(\mathrm{sp^3}\) hybridization is ________.",
    r"\(\mathrm{NO_3^-}\), \(\mathrm{BCl_3}\), \(\mathrm{ClO_2^-}\), \(\mathrm{ClO_3}\)"),
  opts("2", "4", "3", "1"),
  ["A"],
  p(img(40, 18, (190, 130, 660, 445),
        "Structures with hybridisation: NO3- is sp2, BCl3 is sp2, ClO2- (Cl with two lone pairs) is sp3, ClO3 (Cl with one unpaired electron and three Cl=O bonds) is sp3")))

at(18)

q(41, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which among the following is incorrect statement?"),
  opts("Electromeric effect dominates over inductive effect",
       "The electromeric effect is, temporary effect",
       "The organic compound shows electromeric effect in the presence of the reagent only",
       r"Hydrogen ion (\(\mathrm{H^+}\)) shows negative electromeric effect"),
  ["D"],
  p(r"Hydrogen ion (\(\mathrm{H^+}\)) shows positive electromeric effect."))

q(42, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> Acidity of \(\alpha\)-hydrogens of aldehydes and ketones is responsible for Aldol reaction.",
    r"<strong>Statement II :</strong> Reaction between benzaldehyde and ethanal will NOT give Cross – Aldol product.",
    r"In the light of above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.",
       "Both Statement I and Statement II are incorrect.",
       "Statement I is incorrect but Statement II is correct.",
       "Statement I is correct but Statement II is incorrect."),
  ["D"],
  p(r"Aldehyde and ketones having acidic \(\alpha\)-hydrogen show aldol reaction",
    img(42, 18, (190, 992, 720, 1195),
        "Benzaldehyde (PhCHO) plus ethanal (CH3CHO, with its acidic alpha H marked) with base and heat gives the cross aldol product PhCH=CH-CHO")))

q(43, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following nitrogen containing compound does not give Lassaigne’s test ?"),
  opts("Phenyl hydrazine", "Glycene", "Urea", "Hydrazine"),
  ["D"],
  p(r"Hydrazine (\(\mathrm{NH_2{-}NH_2}\)) have no carbon so does not show Lassaigne’s test."))

at(19)

q(44, "Biomolecules",
  p("Which of the following is the correct structure of L-Glucose ?"),
  opts(img(44, 19, (215, 136, 390, 350),
           "Fischer projection, CHO at top and CH2OH at bottom: HO on the left at C2, OH on the right at C3, HO on the left at C4, HO on the left at C5"),
       img(44, 19, (735, 136, 895, 350),
           "Fischer projection, CHO at top and CH2OH at bottom: OH on the right at C2, HO on the left at C3, OH on the right at C4, HO on the left at C5"),
       img(44, 19, (225, 370, 390, 595),
           "Fischer projection, CHO at top and CH2OH at bottom: HO on the left at C2, HO on the left at C3, OH on the right at C4, OH on the right at C5"),
       img(44, 19, (740, 375, 895, 595),
           "Fischer projection, CHO at top and CH2OH at bottom: HO on the left at all four carbons C2 to C5")),
  ["A"],
  p("Structure of L-Glucose is",
    img(44, 19, (195, 645, 350, 865),
        "Fischer projection of L-glucose: HO on the left at C2, OH on the right at C3, HO on the left at C4, HO on the left at C5")))

q(45, "The d- and f-Block Elements",
  p("The element which shows only one oxidation state other than its elemental form is :"),
  opts("Cobalt", "Scandium", "Titanium", "Nickel"),
  ["B"],
  p(r"Co, Ti, Ni can show +2, +3 and +4 oxidation state, But 'Sc' only shows +3 stable oxidation state."))

q(46, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the product in the following reaction :",
    img(46, 19, (195, 1049, 510, 1195),
        "3-acetylbenzaldehyde (benzene ring with a CHO group and, meta to it, a COCH3 group) treated with Zn-Hg / HCl to give the Product")),
  opts(img(46, 19, (225, 1190, 385, 1320),
           "Benzene ring with CH2OH and, meta to it, CH(OH)CH3"),
       img(46, 19, (470, 1190, 570, 1320),
           "Benzene ring with CH3 and, meta to it, COCH3"),
       img(46, 19, (735, 1190, 905, 1320),
           "Benzene ring with CH2OH and, meta to it, COCH3"),
       img(46, 19, (970, 1190, 1092, 1320),
           "Benzene ring with CH3 and, meta to it, CH2CH3")),
  ["D"],
  p(img(46, 20, (195, 125, 700, 330),
        "3-acetylbenzaldehyde with Zn-Hg / HCl (Clemmensen reduction) gives 3-ethyltoluene (benzene ring with CH3 and, meta to it, CH2CH3)")))

at(20)

q(47, "Classification of Elements and Periodicity in Properties",
  p(r"Number of elements from the following that CANNOT form compounds with valencies which match with their respective group valencies is ______.",
    "B, C, N, S, O, F, P, Al, Si"),
  opts("7", "5", "6", "3"),
  ["D"],
  p("N, O, F can’t extend their valencies upto their group number due to the non-availability of vacant 2d like orbital."))

q(48, "Some Basic Concepts of Chemistry",
  p(r"The Molarity (M) of an aqueous solution containing 5.85 g of NaCl in 500 mL water is :",
    r"(Given : Molar Mass Na : 23 and Cl : 35.5 \(\mathrm{g\,mol^{-1}}\))"),
  opts("20", "0.2", "2", "4"),
  ["B"],
  p(r"\[M = \frac{n_{NaCl}}{V_{sol}\ (\text{in L})}\]",
    r"\[M = \frac{\frac{5.85}{58.5}}{0.5} = 0.2\ \text{M}\]"))

q(49, "Haloalkanes and Haloarenes",
  p(r"Identify the correct set of reagents or reaction conditions ‘X’ and ‘Y’ in the following set of transformation.",
    r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}Br \xrightarrow{'X'} Product \xrightarrow{'Y'} CH_3{-}CH(Br){-}CH_3}\)"),
  opts(r"X = conc.alc. NaOH, \(80^\circ\mathrm{C}\), Y = \(\mathrm{Br_2/CHCl_3}\)",
       r"X = dil.aq. NaOH, \(20^\circ\mathrm{C}\), Y = HBr/acetic acid",
       r"X = conc.alc. NaOH, \(80^\circ\mathrm{C}\), Y = HBr/acetic acid",
       r"X = dil.aq. NaOH, \(20^\circ\mathrm{C}\), Y = \(\mathrm{Br_2/CHCl_3}\)"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}Br \xrightarrow[80^\circ C]{X = conc.\ alc.\ NaOH} CH_3{-}CH{=}CH_2}\)",
    r"\(\mathrm{CH_3{-}CH{=}CH_2 \xrightarrow{Y = HBr/Acetic\ acid} CH_3{-}CHBr{-}CH_3}\)"))

q(50, "Classification of Elements and Periodicity in Properties",
  p("The correct order of first ionization enthalpy values of the following elements is :",
    r"(A) O &nbsp;&nbsp; (B) N &nbsp;&nbsp; (C) Be &nbsp;&nbsp; (D) F &nbsp;&nbsp; (E) B",
    "Choose the correct answer from the options given below :"),
  opts(r"\(\mathrm{B \lt D \lt C \lt E \lt A}\)",
       r"\(\mathrm{E \lt C \lt A \lt B \lt D}\)",
       r"\(\mathrm{C \lt E \lt A \lt B \lt D}\)",
       r"\(\mathrm{A \lt B \lt D \lt C \lt E}\)"),
  ["B"],
  p(r"Correct order of \(\mathrm{I^{st}}\) IE",
    r"\(\mathrm{Li \lt B \lt Be \lt C \lt O \lt N \lt F \lt Ne}\)",
    r"i.e., \(\mathrm{E \lt C \lt A \lt B \lt D}\)"))

at(21)

q(51, "Thermodynamics",
  p(r"The enthalpy of formation of ethane (\(\mathrm{C_2H_6}\)) from ethylene by addition of hydrogen where the bond energies of C – H, C – C, C=C, H – H are 414 kJ, 347 kJ, 615 kJ and 435 kJ respectively is - __________ kJ."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(\mathrm{C_2H_4(g) + H_2(g) \rightarrow C_2H_6(g)}\)",
    r"\(\Delta H = BE(C{=}C) + 4BE(C{-}H) + BE(H{-}H) - BE(C{-}C) - 6BE(C{-}H)\)",
    r"\(\Delta H = BE(C{=}C) + BE(H{-}H) - BE(C{-}C) - 2BE(C{-}H)\)",
    r"\(= 615 + 435 - 347 - 2 \times 414\)",
    r"\(= -125\ \text{kJ}\)"),
  key="Verified on review (printed key: 125)",
  note="The working ends with ΔH = -125 kJ, and the blank in the question already carries the minus sign, so the value to enter is 125. The source's list of bonds omits C=C although it gives four energies; C=C is restored.")

q(52, "Aldehydes, Ketones and Carboxylic Acids",
  p("The number of correct reaction(s) among the following is ________.",
    img(52, 21, (172, 502, 740, 890),
        "Four reactions: (A) benzene plus benzoyl chloride with anhydrous AlCl3 gives diphenylmethane (PhCH2Ph); (B) benzoyl chloride with H2 over Pd-BaSO4 gives benzoic acid (PhCOOH); (C) benzene with CO, HCl and anhydrous AlCl3/CuCl gives benzaldehyde (PhCHO); (D) benzamide (PhCONH2) with H3O+ and heat gives aniline (PhNH2)")),
  [],
  {"value": 1, "tolerance": 0},
  p(img(52, 21, (172, 940, 830, 1340),
        "The same four reactions marked: (A) incorrect; (B) incorrect; (C) correct; (D) incorrect")))

at(22)

q(53, "Amines",
  p(r"X g of ethylamine is subjected to reaction with \(\mathrm{NaNO_2/HCl}\) followed by water; evolved dinitrogen gas which occupied 2.24 L volume at STP. X is ______ \(\times 10^{-1}\) g."),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\(\mathrm{CH_3CH_2NH_2 \xrightarrow{NaNO_2 + HCl} \xrightarrow{H_2O} CH_3CH_2{-}OH + N_2}\)",
    r"Mol. wt. of ethylamine = 45 g; \(\mathrm{N_2}\) = 14 g (as printed)",
    r"given : \(\mathrm{N_2}\) evolved is 2.24 L i.e. 0.1 mole.",
    r"i.e. \(\mathrm{CH_3CH_2NH_2}\) (ethyl amine) will be 4.5 g (= 0.1 mole)",
    r"Hence the answer = \(45 \times 10^{-1}\) g"))

q(54, "Structure of Atom",
  p(r"The de-Broglie’s wavelength of an electron in the \(4^{th}\) orbit is _______ \(\pi a_0\). (\(a_0\) = Bohr’s radius)"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(2\pi r_n = n\lambda_d\)",
    r"\(2\pi a_0 \frac{n^2}{Z} = n\lambda_d\)",
    r"\(2\pi a_0 \frac{4^2}{1} = 4\lambda_d\)",
    r"\(\lambda_d = 8\pi a_0\)"))

q(55, "Redox Reactions",
  p(r"Only 2 mL of \(\mathrm{KMnO_4}\) solution of unknown molarity is required to reach the end point of a titration of 20 mL of oxalic acid (2 M) in acidic medium. The molarity of \(\mathrm{KMnO_4}\) solution should be ________ M."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"eq.(\(\mathrm{KMnO_4}\)) = eq.(\(\mathrm{H_2C_2O_4}\))",
    r"\(M \times 2 \times 5 = 2 \times 20 \times 2\)",
    r"\(M = 8\ \text{M}\)"))

q(56, "The d- and f-Block Elements",
  p(r"Consider the following reaction",
    r"\(\mathrm{MnO_2 + KOH + O_2 \rightarrow A + H_2O}\).",
    r"Product ‘A’ in neutral or acidic medium disproportionate to give products ‘B’ and ‘C’ along with water. The sum of spin-only magnetic moment values of B and C is __________ BM. (nearest integer)",
    "(Given atomic number of Mn is 25)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{MnO_2 + KOH + O_2 \rightarrow K_2MnO_4 + H_2O}\) (A)",
    r"\(\mathrm{K_2MnO_4 \xrightarrow{Neural/acidic\ solution} KMnO_4 + MnO_2}\)",
    r"\(\mathrm{Mn^{+4} :-\ [Ar]3d^3}\)",
    r"n = 3, \(\mu = \sqrt{3(3+2)} = 3.87\) BM",
    "nearest integer is (4)"))

q(57, "Chemical Kinetics",
  p(r"Consider the following transformation involving first order elementary reaction in each step at constant temperature as shown below.",
    r"\(\mathrm{A + B \underset{Step3}{\overset{Step\ I}{\rightleftharpoons}} C \xrightarrow{Step\ 2} P}\)",
    "Some details of the above reaction are listed below.",
    "<table><tr><th>Step</th><th>Rate constant (sec<sup>–1</sup>)</th><th>Activation energy (kJ mol<sup>–1</sup>)</th></tr>"
    r"<tr><td>1</td><td>\(k_1\)</td><td>300</td></tr>"
    r"<tr><td>2</td><td>\(k_2\)</td><td>200</td></tr>"
    r"<tr><td>3</td><td>\(k_3\)</td><td>\(E_{a_3}\)</td></tr></table>",
    r"If the overall rate constant of the above transformation (k) is given as \(k = \frac{k_1 k_2}{k_3}\) and the overall activation energy (\(E_a\)) is 400 kJ \(\mathrm{mol^{-1}}\), then the value of \(E_{a_3}\) is ______ kJ \(\mathrm{mol^{-1}}\) (nearest integer)"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\[K = \frac{k_1 k_2}{k_3}\]",
    r"\[Ae^{\frac{-E_a}{RT}} = \frac{A_1 e^{\frac{-E_{a_1}}{RT}}\, A_2 e^{\frac{-E_{a_2}}{RT}}}{A_3 e^{\frac{-E_{a_3}}{RT}}}\]",
    r"\[Ae^{\frac{-E_a}{RT}} = \frac{A_1 A_2}{A_3} e^{\frac{-(E_{a_1} + E_{a_2} - E_{a_3})}{RT}}\]",
    r"\[E_a = E_{a_1} + E_{a_2} - E_{a_3}\]",
    r"\[400 = 300 + 200 - E_{a_3}\]",
    r"\[E_{a_3} = 100\ \text{kJ/mole}\]"))

at(23)

q(58, "Solutions",
  p(r"2.5 g of a non-volatile, non-electrolyte is dissolved in 100 g of water at \(25^\circ\mathrm{C}\). The solution showed a boiling point elevation by \(2^\circ\mathrm{C}\). Assuming the solute concentration in negligible with respect to the solvent concentration, the vapour pressure of the resulting aqueous solution is _______ mm of Hg (nearest integer)",
    r"[Given : Molal boiling point elevation constant of water (\(K_b\)) = 0.52 K. kg \(\mathrm{mol^{-1}}\), 1 atm pressure = 760 mm of Hg, molar mass of water = 18 g \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 707, "tolerance": 0},
  p(r"\(2 = 0.52 \times m\)",
    r"\(m = \frac{2}{0.52}\)",
    "According to question, solution is much diluted",
    r"so \(\frac{\Delta P}{P^\circ} = \frac{n_{solute}}{n_{solvent}}\)",
    r"\(\frac{\Delta P}{P^\circ} = \frac{m}{1000} \times M_{solvent}\)",
    r"\(\Delta P = P^\circ \times \frac{m}{1000} \times M_{solvent}\)",
    r"\(= 760 \times \frac{\frac{2}{0.52}}{1000} \times 18 = 52.615\)",
    r"\(P_S = 760 - 52.615 = 707.385\) mm of Hg"))

at(24)

q(59, "Hydrocarbons",
  p(r"The number of different chain isomers for \(\mathrm{C_7H_{16}}\) is __________."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(59, 24, (185, 170, 610, 540),
        "Nine skeletal structures of the chain isomers of C7H16: (i) heptane, (ii) 2-methylhexane, (iii) 3-methylhexane, (iv) 2,2-dimethylpentane, (v) 2,3-dimethylpentane, (vi) 3,3-dimethylpentane, (vii) 2,4-dimethylpentane, (viii) 3-ethylpentane, (ix) 2,2,3-trimethylbutane")))

q(60, "Chemical Bonding and Molecular Structure",
  p(r"Number of molecules/species from the following having one unpaired electron is ________.",
    r"\(\mathrm{O_2}\), \(\mathrm{O_2^{-1}}\), NO, \(\mathrm{CN^{-1}}\), \(\mathrm{O_2^{2-}}\)"),
  [],
  {"value": 2, "tolerance": 0},
  p("According to M.O.T.",
    r"\(\mathrm{O_2 \rightarrow}\) no. of unpaired electrons = 2",
    r"\(\mathrm{O_2^{-1} \rightarrow}\) no. of unpaired electron = 1",
    r"NO \(\rightarrow\) no. of unpaired electron = 1",
    r"\(\mathrm{CN^{-1} \rightarrow}\) no. of unpaired electron = 0",
    r"\(\mathrm{O_2^{2-} \rightarrow}\) no. of unpaired electron = 0"))

paper.save()
