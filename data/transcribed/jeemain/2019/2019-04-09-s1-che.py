"""9 Apr 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s1-che")
q, img, at = paper.q, paper.img, paper.at

HAL = "Haloalkanes and Haloarenes"
HC = "Hydrocarbons"
COORD = "Coordination Compounds"
PHENOL = "Alcohols, Phenols and Ethers"
SURF = "Surface Chemistry"
ALD = "Aldehydes, Ketones and Carboxylic Acids"

at(12)

q(1, "Solutions",
  p(r"Liquid 'M' and liquid 'N' form an ideal solution. The vapour pressures of pure liquids 'M' and 'N' are 450 and 700 mmHg, respectively, at the same temperature. Then correct statements is :",
    r"(\(x_M\) = Mole fraction of 'M' in solution ;",
    r"\(x_N\) = Mole fraction of 'N' in solution;",
    r"\(y_M\) = Mole fraction of 'M' in vapour phase;",
    r"\(y_N\) = Mole fraction of 'N' in vapour phase)"),
  opts(r"\(\frac{x_M}{x_N} \lt \frac{y_M}{y_N}\)",
       r"\(\frac{x_M}{x_N} = \frac{y_M}{y_N}\)",
       r"\(\frac{x_M}{x_N} \gt \frac{y_M}{y_N}\)",
       r"\((x_M - y_M) \lt (x_N - y_N)\)"),
  ["C"],
  p(r"\(P^\circ_M = 450\)",
    r"\(P^\circ_N = 700\)",
    r"\(y_M = \frac{P^\circ_M x_M}{P_S}\)",
    r"\(y_N = \frac{P^\circ_N x_N}{P_S}\)",
    r"\(\frac{y_M}{y_N} = \frac{P^\circ_M}{P^\circ_N}\,\frac{x_M}{x_N}\)",
    r"\(\frac{y_M}{y_N} = \frac{450}{700}\,\frac{x_M}{x_N}\)",
    r"\(\frac{x_M}{x_N} \gt \frac{y_M}{y_N}\)"))

q(2, "Chemical Kinetics",
  p(r"The given plots represent the variation of the concentration of a reactant R with time for two different reactions (i) and (ii). The respective orders of the reactions are :",
    img(2, 12, (415, 1130, 810, 1255),
        "Two plots against time. Plot (i): ln[R] on the vertical axis falls along a straight line. Plot (ii): [R] on the vertical axis falls along a straight line")),
  opts("1, 1", "0, 1", "1, 0", "0, 2"),
  ["C"],
  p(r"\(\mathrm{R} \longrightarrow \mathrm{P}\)",
    "For zero order reaction",
    r"\((a - x) = -K_0 t + a\)",
    r"\([A]_t = -K_0 t + [A]_0\)",
    "so [R] against time is a straight line with negative slope.",
    "For I order reaction",
    r"\(K_1 = \frac{2.3}{t}\log\frac{a}{a - x}\)",
    r"\(K_1 = \frac{1}{t}\ln\frac{a}{a - x}\)",
    r"\(K_1 t = \log a - \log (a - x)\)",
    r"\(\log [A]_t = -K_1 t + \log [A]_0\)",
    r"so \(\ln [R]\) against time is a straight line with negative slope."))

at(13)

q(3, COORD,
  p("The one that will show optical activity is :", "(en = eithane-1,2-diamine)"),
  opts(img(3, 13, (215, 595, 400, 740),
           "Octahedral complex of M drawn as a rectangle with diagonals: A on top, B at the bottom, A at left-top and B at left-bottom, B at right-top and A at right-bottom"),
       img(3, 13, (655, 595, 850, 740),
           "Octahedral complex of M: A on top and A at the bottom, with B at all four corners of the rectangle"),
       img(3, 13, (213, 740, 460, 890),
           "Octahedral complex of M with two en ligands (one at left, one at right) and A at the top and A at the bottom"),
       img(3, 13, (652, 740, 870, 890),
           "Octahedral complex of M with one en ligand at the right, A at the top and left-top corner, and B at the left-bottom corner and bottom")),
  ["D"],
  p(img(3, 13, (180, 920, 400, 1064),
        "Octahedral complex of M with one en ligand at the right, A on top and at the left-top corner, B at the left-bottom corner and at the bottom"),
    r"No plane of symmetry \(\therefore\) optically active"))

q(4, HAL,
  p("The major product of the following reaction is :",
    img(4, 13, (485, 1110, 730, 1190),
        "3-Hydroxycyclohexanone (a six-membered ring with a C=O at the bottom and OH on the carbon two places away on the right) treated with 1. PBr3 and then 2. KOH (alc.)")),
  opts(img(4, 13, (211, 1188, 385, 1275),
           "Cyclohexenone with a double bond next to the C=O, the C=C carbon at the upper left, and OH on the opposite ring carbon at the right"),
       img(4, 13, (424, 1190, 545, 1275),
           "A phenol-type ring: six-membered ring with two double bonds and an OH at the bottom"),
       img(4, 13, (655, 1188, 780, 1275),
           "Cyclohex-3-enone: six-membered ring with C=O at the lower left and a C=C double bond at the upper right"),
       img(4, 13, (860, 1188, 985, 1275),
           "Cyclohex-2-enone: six-membered ring with C=O at the lower left and a C=C double bond next to the carbonyl carbon at the upper left")),
  ["D"],
  p(r"3-Hydroxycyclohexanone \(\xrightarrow{\mathrm{PBr_3}}\) 3-bromocyclohexanone \(\xrightarrow{\text{alc. KOH}}\) cyclohex-2-enone (the C=C conjugated with the C=O)."))

at(14)

q(5, "Redox Reactions",
  p(r"The correct order of the oxidation states of nitrogen in NO, \(\mathrm{N_2O}\), \(\mathrm{NO_2}\) and \(\mathrm{N_2O_3}\) is :"),
  opts(r"\(\mathrm{NO_2 \lt NO \lt N_2O_3 \lt N_2O}\)",
       r"\(\mathrm{N_2O \lt NO \lt N_2O_3 \lt NO_2}\)",
       r"\(\mathrm{NO_2 \lt N_2O_3 \lt NO \lt N_2O}\)",
       r"\(\mathrm{N_2O \lt N_2O_3 \lt NO \lt NO_2}\)"),
  ["B"],
  p("order of oxidation state –",
    r"\(\overset{+1}{\mathrm{N_2}}\mathrm{O} \lt \overset{+2}{\mathrm{N}}\mathrm{O} \lt \overset{+3}{\mathrm{N_2}}\mathrm{O_3} \lt \overset{+4}{\mathrm{N}}\mathrm{O_2}\)"))

q(6, "The s-Block Elements",
  p("Magnesium powder burns in air to give :"),
  opts("MgO only", r"MgO and \(\mathrm{Mg(NO_3)_2}\)", r"MgO and \(\mathrm{Mg_3N_2}\)", r"\(\mathrm{Mg(NO_3)_2}\) and \(\mathrm{Mg_3N_2}\)"),
  ["C"],
  p(r"Air contain both \(\mathrm{N_2}\) and \(\mathrm{O_2}\)",
    r"\(\mathrm{Mg + O_2 \xrightarrow{\Delta} MgO}\)",
    r"\(\mathrm{Mg + N_2 \xrightarrow{\Delta} Mg_3N_2}\)",
    r"\(\therefore\) Both MgO and \(\mathrm{Mg_3N_2}\) are formed."))

q(7, PHENOL,
  p("The organic compound that gives following qualitative analysis is :",
    r"""<table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>Test</th><th>Inference</th></tr><tr><td>(a) Dil. HCl</td><td>Insoluble</td></tr><tr><td>(b) NaOH solution</td><td>soluble</td></tr><tr><td>(c) \(\mathrm{Br_2}\)/water</td><td>Decolourization</td></tr></table>"""),
  opts(img(7, 14, (213, 725, 320, 790), "Cyclohexanol: a saturated six-membered ring with OH"),
       img(7, 14, (423, 725, 530, 790), "Phenol: a benzene ring with OH"),
       img(7, 14, (650, 725, 765, 790), "Cyclohexylamine: a saturated six-membered ring with NH2"),
       img(7, 14, (863, 725, 975, 790), "Aniline: a benzene ring with NH2")),
  ["B"],
  p("Phenol: with dil. HCl no reaction (insoluble); with NaOH it forms sodium phenoxide (soluble); with \\(\\mathrm{Br_2}\\)/water it gives 2,4,6-tribromophenol (the bromine water is decolourised)."))

q(8, COORD,
  p(r"The number of water molecule(s) not coordinated to copper ion directly in \(\mathrm{CuSO_4 \cdot 5H_2O}\), is :"),
  opts("2", "1", "3", "4"),
  ["B"],
  p(img(8, 14, (180, 1225, 575, 1335),
        "Structure of copper sulphate pentahydrate: four H2O molecules coordinated to Cu2+ (arrows to Cu), and the fifth water molecule hydrogen-bonded to two oxygens of the sulphate ion"),
    r"\(\therefore\) 4, \(\mathrm{H_2O}\) molecules are coordinated directly."))

at(15)

q(9, SURF,
  p("Match the catalysts (Column I) with products (Column II).",
    r"""<table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>Column I<br>Catalyst</th><th>Column II<br>Product</th></tr><tr><td>(A) \(\mathrm{V_2O_5}\)</td><td>(i) Polyethylene</td></tr><tr><td>(B) \(\mathrm{TiCl_4}\)/Al(Me)\(_3\)</td><td>(ii) ethanal</td></tr><tr><td>(C) \(\mathrm{PdCl_2}\)</td><td>(iii) \(\mathrm{H_2SO_4}\)</td></tr><tr><td>(D) Iron Oxide</td><td>(iv) \(\mathrm{NH_3}\)</td></tr></table>"""),
  opts("(A)-(iii); (B)-(iv); (C)-(i); (D)-(ii)",
       "(A)-(ii); (B)-(iii); (C)-(i); (D)-(iv)",
       "(A)-(iv); (B)-(iii); (C)-(ii); (D)-(i)",
       "(A)-(iii); (B)-(i); (C)-(ii); (D)-(iv)"),
  ["D"],
  p("(A)-(iii); (B)-(i); (C)-(ii); (D)-(iv)"))

q(10, "Environmental Chemistry",
  p(r"Excessive release of \(\mathrm{CO_2}\) into the atmosphere results in :"),
  opts("depletion of ozone", "polar vortex", "global warming", "formation of smog"),
  ["C"],
  p(r"\(\mathrm{CO_2}\) trap solar radiation \(\therefore\) results in global warming."))

q(11, "The p-Block Elements",
  p(r"\(\mathrm{C_{60}}\), an allotrope of carbon contains :"),
  opts("16 hexagons and 16 pentagons.", "12 hexagons and 20 pentagons.", "18 hexagons and 14 pentagons.", "20 hexagons and 12 pentagons."),
  ["D"],
  p(r"\(\mathrm{C_{60}}\) contains", "20 hexagons and 12 pentagons"))

q(12, "Chemical Bonding and Molecular Structure",
  p("Among the following, the molecule expected to be stabilized by anion formation is :",
    r"\(\mathrm{C_2, O_2}\), NO, \(\mathrm{F_2}\)"),
  opts("NO", r"\(\mathrm{O_2}\)", r"\(\mathrm{C_2}\)", r"\(\mathrm{F_2}\)"),
  ["C"],
  p(r"The molecule in which B.O. \(\uparrow\) with formation of anion, will get stabilize.",
    r"\(\mathrm{F_2 \to F_2^-}\): BO 1 \(\to\) 0.5",
    r"\(\mathrm{C_2 \to C_2^{-}}\): BO 2 \(\to\) 2.5",
    r"\(\mathrm{NO \to NO^-}\): BO 2.5 \(\to\) 2.0",
    r"\(\mathrm{O_2 \to O_2^{-}}\): BO 2 \(\to\) 1.5",
    r"Increase in BO results in increase in stability",
    r"\(\therefore\) Ans. \(\mathrm{C_2}\) (3)"))

q(13, "Solutions",
  p(r"The osmotic pressure of a dilute solution of an ionic compound XY in water is four times that of a solution of 0.01 M \(\mathrm{BaCl_2}\) in water. Assuming complete dissociation of the given ionic compounds in water, the concentration of XY (in mol \(\mathrm{L^{-1}}\)) in solution is :"),
  opts(r"\(4 \times 10^{-4}\)", r"\(4 \times 10^{-2}\)", r"\(16 \times 10^{-4}\)", r"\(6 \times 10^{-2}\)"),
  ["D"],
  p(r"\(\pi_{XY} = 4\pi_{\mathrm{BaCl_2}}\)",
    r"\(iCRT = 4(iCRT)\)",
    r"\(2C = 4 \times 3(0.01)\)",
    r"\(C = 0.06 = 6 \times 10^{-2}\) M"))

at(16)

q(14, "Electrochemistry",
  p(r"The standard Gibbs energy for the given cell reaction in kJ \(\mathrm{mol^{-1}}\) at 298 K is :",
    r"\(\mathrm{Zn(s) + Cu^{2+}(aq) \to Zn^{2+}(aq) + Cu(s)}\),",
    r"\(E^\circ = 2\) V at 298 K",
    r"(Faraday's constant, F = 96000 C \(\mathrm{mol^{-1}}\))"),
  opts(r"\(-192\)", "192", r"\(-384\)", "384"),
  ["C"],
  p(r"\(\Delta G = -nFE_{cell}\)",
    r"\(= -2(96000) \times 2\)",
    r"\(= -384000\) J/mole",
    r"\(= -384\) kJ/mole"))

q(15, "Classification of Elements and Periodicity in Properties",
  p("The element having greatest difference between its first and second ionization energies, is :"),
  opts("Ca", "Sc", "K", "Ba"),
  ["C"],
  p(r"K has \(4s^1\) configuration \(\therefore\) after removal of outermost \(e^-\) it acquire inert gas conf.",
    r"\(\therefore\) Greatest jump in I.E is observed"))

q(16, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct IUPAC name of the following compound is :",
    img(16, 16, (555, 602, 670, 725),
        "Benzene ring with NO2 at the top, Cl at the lower right and CH3 at the bottom (NO2 and CH3 are opposite each other; Cl is next to CH3)")),
  opts("5-chloro-4-methyl-1-nitrobenzene", "2-chloro-1-methyl-4-nitrobenzene",
       "2-methyl-5-nitro-1-chlorobenzene", "3-chloro-4-methyl-1- nitrobenzene"),
  ["B"],
  p("2-Chloro-1-methyl-4-nitrobenzene (CH3 at position 1, Cl at position 2, NO2 at position 4)"))

q(17, HC,
  p("The major product of the following reaction is :",
    img(17, 16, (440, 1014, 760, 1115),
        "Ethylbenzene treated with (i) alkaline KMnO4 and (ii) H3O+")),
  opts(img(17, 16, (215, 1120, 350, 1230), "Benzene ring with CH2COOH"),
       img(17, 16, (419, 1120, 545, 1230), "Benzene ring with COCH3"),
       img(17, 16, (650, 1120, 765, 1230), "Benzene ring with COOH"),
       img(17, 16, (862, 1120, 985, 1230), "Benzene ring with CH2CHO")),
  ["C"],
  p(r"Ethylbenzene \(\xrightarrow{\mathrm{KMnO_4/OH^-}}\) potassium benzoate (\(\mathrm{C_6H_5COO^-K^+}\)) \(\xrightarrow{\mathrm{H_3O^+}}\) benzoic acid (\(\mathrm{C_6H_5COOH}\))"))

at(17)

q(18, SURF,
  p("The aerosol is a kind of colloid in which :"),
  opts("gas is dispersed in liquid", "solid is dispersed in gas", "liquid is dispersed in water", "gas is dispersed in solid"),
  ["B"],
  p("Aerosol = solid is dispersed in gas"))

q(19, "General Principles and Processes of Isolation of Elements",
  p("The ore that contains the metal in the form of fluoride is :"),
  opts("cryolite", "magnetite", "malachite", "sphalerite"),
  ["A"],
  p(r"Cryolite = \(\mathrm{Na_3AlF_6}\) &nbsp; Contain fluoride",
    r"Magnetite = \(\mathrm{Fe_3O_4}\)",
    r"Malachite = \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)",
    r"Sphalerite = ZnS"))

q(20, COORD,
  p(r"The degenerate orbitals of \(\mathrm{[Cr(H_2O)_6]^{3+}}\) are :"),
  opts(r"\(d_{z^2}\) and \(d_{xz}\)", r"\(d_{yz}\) and \(d_{z^2}\)", r"\(d_{xz}\) and \(d_{yz}\)", r"\(d_{x^2-y^2}\) and \(d_{xy}\)"),
  ["C"],
  p(r"\(\mathrm{[Cr(H_2O)_6]^{+3}}\) has \(sp^3d^2\) hybridization orbitals involved are s, \(p_x\), \(p_y\), \(p_z\), \(d_{x^2-y^2}\) and \(d_{z^2}\).",
    r"In the octahedral field the d orbitals split into \(t_{2g}\) (\(d_{xy}, d_{yz}, d_{xz}\)) and \(e_g\) (\(d_{x^2-y^2}, d_{z^2}\)); \(d_{xz}\) and \(d_{yz}\) are both \(t_{2g}\), so they are degenerate."),
  key="Verified on review (printed key: option 3)",
  note="In octahedral [Cr(H2O)6]3+ the t2g set (dxy, dyz, dxz) and the eg set (dx2-y2, dz2) are each degenerate; only option 3 pairs two orbitals of the same set. The printed working's 'none of the options are correct' is replaced by this reasoning.")

q(21, "States of Matter",
  p(r"Consider the van der Waals constants, a and b, for the following gases.",
    r"""<table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>Gas</th><th>Ar</th><th>Ne</th><th>Kr</th><th>Xe</th></tr><tr><td>\(a/(\mathrm{atm\ dm^6\ mol^{-2}})\)</td><td>1.3</td><td>0.2</td><td>5.1</td><td>4.1</td></tr><tr><td>\(b/(10^{-2}\ \mathrm{dm^3\ mol^{-1}})\)</td><td>3.2</td><td>1.7</td><td>1.0</td><td>5.0</td></tr></table>""",
    "Which gas is expected to have the highest critical temperature?"),
  opts("Xe", "Ne", "Kr", "Ar"),
  ["C"],
  p(r"\(T_C = \frac{8a}{27Rb}\)",
    r"\(T_C \propto \frac{a}{b}\)",
    r"Kr has highest ratio of \(\frac{a}{b}\)"))

q(22, "Some Basic Concepts of Chemistry",
  p(r"For a reaction,",
    r"\(\mathrm{N_2(g) + 3H_2(g) \to 2NH_3(g)}\); identify dihydrogen (\(\mathrm{H_2}\)) as a limiting reagent in the following reaction mixtures."),
  opts(r"14 g of \(\mathrm{N_2}\) + 4 g of \(\mathrm{H_2}\)", r"28 g of \(\mathrm{N_2}\) + 6 g of \(\mathrm{H_2}\)",
       r"56 g of \(\mathrm{N_2}\) + 10 g of \(\mathrm{H_2}\)", r"35 g of \(\mathrm{N_2}\) + 8 g of \(\mathrm{H_2}\)"),
  ["C"],
  p(r"\(\mathrm{N_2 + 3H_2 \longrightarrow 2NH_3}\)",
    r"1. 14 g of \(\mathrm{N_2}\) = \(\frac{1}{2}\) mole, 4 g of \(\mathrm{H_2}\) = 2 mole. Mole/coefficient: \(\frac{1/2}{1} = 0.5\) for \(\mathrm{N_2}\), \(\frac{2}{3}\) for \(\mathrm{H_2}\): \(\mathrm{N_2}\) is limiting.",
    r"2. 28 g of \(\mathrm{N_2}\) = 1 mole, 6 g of \(\mathrm{H_2}\) = 3 mole. \(\frac{1}{1}\) and \(\frac{3}{3}\): both are used up completely.",
    r"3. 56 g of \(\mathrm{N_2}\) = 2 mole, 10 g of \(\mathrm{H_2}\) = 5 mole. \(\frac{2}{1} = 2\) for \(\mathrm{N_2}\), \(\frac{5}{3} = 1.66\) for \(\mathrm{H_2}\): \(\mathrm{H_2}\) is limiting.",
    r"4. 35 g of \(\mathrm{N_2}\) = \(\frac{35}{28}\) mole, 8 g of \(\mathrm{H_2}\) = 4 mole. \(\frac{35}{28} = 1.25\) for \(\mathrm{N_2}\), \(\frac{4}{3} = 1.33\) for \(\mathrm{H_2}\): \(\mathrm{N_2}\) is limiting."))

q(23, "Structure of Atom",
  p(r"For any given series of spectral lines of atomic hydrogen, let \(\Delta\bar{\nu} = \bar{\nu}_{max} - \bar{\nu}_{min}\) be the difference in maximum and minimum frequencies in \(\mathrm{cm^{-1}}\). The ratio \(\Delta\bar{\nu}_{Lyman} / \Delta\bar{\nu}_{Balmer}\) is :"),
  opts("4 : 1", "9 : 4", "27 : 5", "5 : 4"),
  ["B"],
  p(r"\(\bar{\nu} = RZ^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\frac{\Delta\bar{\nu}_{Lyman}}{\Delta\bar{\nu}_{Balmar}} = \frac{\bar{\nu}_{max} - \bar{\nu}_{min}}{\bar{\nu}_{max} - \bar{\nu}_{min}} = \frac{\left[\frac{1}{1} - \frac{1}{\infty}\right] - \left[\frac{1}{1} - \frac{1}{4}\right]}{\left[\frac{1}{4} - \frac{1}{\infty}\right] - \left[\frac{1}{4} - \frac{1}{9}\right]}\)",
    r"\(= \frac{1/4}{1/9} = \frac{9}{4}\)",
    r"\(= 9 : 4\)"))

at(18)

q(24, HC,
  p("The increasing order of reactivity of the following compounds towards aromatic electrophilic substitution reaction is :",
    img(24, 18, (470, 1150, 770, 1265),
        "Four monosubstituted benzene rings: A has Cl, B has OMe, C has Me, D has CN")),
  opts(r"D \(\lt\) A \(\lt\) C \(\lt\) B", r"B \(\lt\) C \(\lt\) A \(\lt\) D", r"A \(\lt\) B \(\lt\) C \(\lt\) D", r"D \(\lt\) B \(\lt\) A \(\lt\) C"),
  ["A"],
  p(r"Order of rate of ESR (order of rate of activation): \(\mathrm{C_6H_5OCH_3}\) (+M) \(\gt\) \(\mathrm{C_6H_5CH_3}\) (+H) \(\gt\) \(\mathrm{C_6H_5Cl}\) (+I \(\gt\) +M) \(\gt\) \(\mathrm{C_6H_5CN}\) (–M)",
    r"that is, \(\mathrm{B \gt C \gt A \gt D}\), so the increasing order is \(\mathrm{D \lt A \lt C \lt B}\)."))

at(19)

q(25, "Thermodynamics",
  p("Among the following, the set of parameters that represents path functions, is :",
    r"(A) \(q + w\) &nbsp; (B) \(q\) &nbsp; (C) \(w\) &nbsp; (D) \(H - TS\)"),
  opts("(A), (B) and (C)", "(A) and (B)", "(A) and (D)", "(B), (C) and (D)"),
  ["A", "B", "C", "D"],
  p(r"(A) \(q + w = \Delta E\) &nbsp; state function",
    r"(B) \(q\) = Path function",
    r"(C) \(w\) = Path function",
    r"(D) \(H - TS = G\) = State function"),
  status="BONUS",
  key="Bonus on review (printed key: option 2)",
  note="q and w are path functions, while q + w = ΔU and H - TS = G are state functions, so the answer is (B) and (C), which none of the printed options gives (the printed key, '(A) and (B)', includes the state function q + w); all options accepted. If the original paper shows an option '(B) and (C)', restore it and use that.")

q(26, HAL,
  p("The major product of the following reaction is :",
    img(26, 19, (470, 572, 765, 650),
        "1-(4-Chlorophenyl)-2-chloropropane (a chlorobenzene ring para-substituted with CH2-CHCl-CH3) treated with (1) KOH (alc.) and (2) free radical polymerisation")),
  opts(img(26, 19, (215, 640, 310, 785),
           "Polymer repeating unit [CH(C6H4Cl-p)-CH(CH3)] with n: a chain whose carbon bears a CH3 and a 4-chlorophenyl group"),
       img(26, 19, (425, 650, 525, 790),
           "Polymer repeating unit with n: a chain whose carbon bears a 4-hydroxyphenyl group, and no methyl group"),
       img(26, 19, (655, 650, 790, 790),
           "Polymer repeating unit with n: a chain with a CH2 bonded to a 3-chlorophenyl group"),
       img(26, 19, (865, 634, 960, 785),
           "Polymer repeating unit [CH(C6H4OH-p)-CH(CH3)] with n: a chain whose carbon bears a CH3 and a 4-hydroxyphenyl group")),
  ["A"],
  p(img(26, 19, (180, 810, 620, 1075),
        "1-(4-Chlorophenyl)-2-chloropropane with alc. KOH gives 1-(4-chlorophenyl)propene; free radical polymerization of this gives the polymer with repeating unit CH(4-chlorophenyl)-CH(CH3), n times")))

q(27, HC,
  p("The major product of the following reaction is :",
    r"\(\mathrm{CH_3C \equiv CH \xrightarrow[\text{(ii) DI}]{\text{(i) DCl (1 equiv.)}}}\)"),
  opts(r"\(\mathrm{CH_3CD(Cl)CHD(I)}\)", r"\(\mathrm{CH_3CD_2CH(Cl)(I)}\)", r"\(\mathrm{CH_3CD(I)CHD(Cl)}\)", r"\(\mathrm{CH_3C(I)(Cl)CHD_2}\)"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}C \equiv C{-}H \xrightarrow{DCl} CH_3{-}C(Cl){=}CH{-}D}\)",
    r"\(\mathrm{CH_3{-}C(Cl){=}CH{-}D \xrightarrow{DI} CH_3{-}C(I)(Cl){-}CHD_2}\)"))

at(20)

q(28, ALD,
  p("The major product of the following reaction is :",
    r"\(\mathrm{CH_3CH{=}CHCO_2CH_3 \xrightarrow{LiAlH_4}}\)"),
  opts(r"\(\mathrm{CH_3CH_2CH_2CO_2CH_3}\)", r"\(\mathrm{CH_3CH_2CH_2CH_2OH}\)", r"\(\mathrm{CH_3CH{=}CHCH_2OH}\)", r"\(\mathrm{CH_3CH_2CH_2CHO}\)"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH{=}CH{-}C(=O){-}O{-}CH_3 \xrightarrow{LiAlH_4} CH_3{-}CH{=}CH{-}CH_2{-}OH}\) (reduction; 1°-alcohol)"))

q(29, "Biomolecules",
  p("Which of the following statements is not true about sucrose?"),
  opts("On hydrolysis, it produces glucose and fructose",
       "It is also named as invert sugar.",
       r"The glycosidic linkage is present between \(\mathrm{C_1}\) of \(\alpha\)-glucose and \(\mathrm{C_1}\) of \(\beta\)-fructose",
       "It is a non reducing sugar"),
  ["C"],
  p(r"Sucrose \(\xrightarrow{+H_2O}\) \(\alpha\)-D-Glucose + \(\beta\)-D-Fructose",
    r"In \(\beta\)-D-Fructose \(\to\) C-2 in involved",
    r"In \(\beta\)-D-Glucose \(\to\) C-1 in involved"),
  note="In the PDF the sentence 'The glycosidic linkage is present' is printed at the end of option (2) and continues on the next line as option (3) 'between C1 of alpha-glucose and C1 of beta-fructose'; it is joined here into option (3), as the answer and solution show.")

q(30, "Amines",
  p("Aniline dissolved in dilute HCl is reacted with sodium nitrite at 0°C. This solution was added dropwise to a solution containing equimolar mixture of aniline and phenol in dil. HCl. The structure of the major product is"),
  opts(img(30, 20, (217, 889, 450, 936), "Azo compound: phenyl-N=N-(4-hydroxyphenyl), that is, benzene ring, N=N, benzene ring with OH"),
       img(30, 20, (655, 889, 905, 936), "Azo compound: phenyl-N=N-(4-aminophenyl), that is, benzene ring, N=N, benzene ring with NH2"),
       img(30, 20, (217, 940, 450, 995), "Phenyl-N=N-O-phenyl: two benzene rings joined through N=N-O"),
       img(30, 20, (655, 940, 905, 995), "Phenyl-N=N-NH-phenyl: two benzene rings joined through N=N-NH")),
  ["B"],
  p(r"Aniline \(\xrightarrow{\text{Diazotization}}\) benzenediazonium chloride (\(\mathrm{C_6H_5N_2^+Cl^-}\)); with aniline + phenol (in acidic medium) it couples at the para position of aniline to give 4-aminoazobenzene (\(\mathrm{C_6H_5{-}N{=}N{-}C_6H_4{-}NH_2}\))."))

paper.save()
