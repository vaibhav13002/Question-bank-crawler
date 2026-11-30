"""24 Feb 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Environmental Chemistry",
  p("Given below are two statements :",
    "Statement I : The value of the parameter “Biochemical Oxygen Demand (BOD)” is important for survival of aquatic life.",
    "Statement-II : The optimum value of BOD is 6.5 ppm.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["B"],
  p("Factual"))

q(2, "Aldehydes, Ketones and Carboxylic Acids",
  p("What is the correct sequence of reagents used for converting nitrobenzene into m-dibromobenzene ?",
    img(2, 2, (170, 715, 680, 830), "nitrobenzene (benzene ring with NO2) converted in four steps to m-dibromobenzene (benzene ring with Br on carbons 1 and 3)", level=215)),
  opts(r"\(\xrightarrow{\mathrm{Br_2/Fe}}\) / \(\xrightarrow{\mathrm{Sn/HCl}}\) / \(\xrightarrow{\mathrm{NaNO_2/HCl}}\) / \(\xrightarrow{\mathrm{CuBr/HBr}}\)",
       r"\(\xrightarrow{\mathrm{Sn/HCl}}\) / \(\xrightarrow{\mathrm{KBr}}\) / \(\xrightarrow{\mathrm{Br_2}}\) / \(\xrightarrow{\mathrm{H^+}}\)",
       r"\(\xrightarrow{\mathrm{Sn/HCl}}\) / \(\xrightarrow{\mathrm{Br_2}}\) / \(\xrightarrow{\mathrm{NaNO_2}}\) / \(\xrightarrow{\mathrm{NaBr}}\)",
       r"\(\xrightarrow{\mathrm{NaNO_2}}\) / \(\xrightarrow{\mathrm{HCl}}\) / \(\xrightarrow{\mathrm{KBr}}\) / \(\xrightarrow{\mathrm{H^+}}\)"),
  ["A"],
  p(img(2, 2, (170, 1060, 980, 1390), "nitrobenzene with Br2/Fe gives m-bromonitrobenzene; Sn/HCl gives m-bromoaniline; NaNO2/HCl gives the diazonium chloride; CuBr/HBr gives m-dibromobenzene", level=215)))

at(3)

q(3, "Chemical Bonding and Molecular Structure",
  p(r"The correct shape and I\(-\)I\(-\)I bond angles respectively in \(\mathrm{I_3^-}\) ion are :"),
  opts(r"T-shaped; \(180^\circ\) and \(90^\circ\)", r"Trigonal planar; \(120^\circ\)",
       r"Distorted trigonal planar; \(135^\circ\) and \(90^\circ\)", r"Linear; \(180^\circ\)"),
  ["D"],
  p(img(3, 3, (170, 285, 420, 500), "structure of the I3- ion: the central iodine is bonded to one iodine above and one below, and carries three lone pairs in the equatorial plane", level=215)))

q(4, "Chemical Bonding and Molecular Structure",
  p("The correct set from the following in which both pairs are in correct order of melting point is :"),
  opts(r"LiCl > LiF ; MgO > NaCl", r"LiCl > LiF ; NaCl > MgO", r"LiF > LiCl ; MgO > NaCl", r"LiF > LiCl ; NaCl > MgO"),
  ["C"],
  p(r"Lattice energy \(\propto |Z^+||Z^-|\)",
    r"\(\propto \dfrac{1}{r_+ + r_-}\)",
    r"Lattice energy \(\propto\) melting point",
    "Lattice energy: LiF > LiCl",
    "Lattice energy: MgO > NaCl",
    r"M.Pt. of LiF = \(845^\circ\)C",
    r"M.Pt. of LiCl = \(605^\circ\)C",
    r"M.Pt. of NaCl = \(801^\circ\)C",
    r"M.Pt. of MgO = \(2852^\circ\)C"))

q(5, "Polymers",
  p("In polymer Buna-S : ‘S’ stands for :"),
  opts("Sulphonation", "Sulphur", "Styrene", "Strength"),
  ["C"],
  p(r"Buna-S is an addition polymer of 1,3-Butadiene and styrene. So ‘S’ stands for styrene (Ph\(-\)CH=\(\mathrm{CH_2}\))."))

at(4)

q(6, "Haloalkanes and Haloarenes",
  p("The correct order of the following compounds showing increasing tendency towards nucleophilic substitution reaction is :",
    img(6, 4, (170, 200, 1030, 385), "four chlorobenzene derivatives: I chlorobenzene; II 4-nitrochlorobenzene; III 2,4-dinitrochlorobenzene (Cl with NO2 ortho and para); IV 2,4,6-trinitrochlorobenzene (Cl with NO2 at both ortho positions and para)", level=215)),
  opts(r"\(I \lt II \lt III \lt IV\)", r"\(IV \lt III \lt II \lt I\)", r"\(IV \lt I \lt II \lt III\)", r"\(IV \lt I \lt III \lt II\)"),
  ["A"],
  p("Electron withdrawing group increases rate of aromatic nucleophilic substitution reaction."))

q(7, "The d- and f-Block Elements",
  p("What is the correct order of the following elements with respect to their density ?"),
  opts(r"\(\mathrm{Zn \lt Cu \lt Co \lt Fe \lt Cr}\)", r"\(\mathrm{Zn \lt Cr \lt Fe \lt Co \lt Cu}\)", r"\(\mathrm{Cr \lt Zn \lt Co \lt Cu \lt Fe}\)", r"\(\mathrm{Cr \lt Fe \lt Co \lt Cu \lt Zn}\)"),
  ["B"],
  p(r"Fe = 7.8 gram/\(\mathrm{cm^3}\)", r"Co = 8.7 gram/\(\mathrm{cm^3}\)", r"Cu = 8.9 gram/\(\mathrm{cm^3}\)", r"Zn = 7.1 gram/\(\mathrm{cm^3}\)"))

q(8, "General Principles and Processes of Isolation of Elements",
  p("Match List-I with List-II.",
    "<strong>List-I (Metal)</strong>", "(a) Aluminium", "(b) Iron", "(c) Copper", "(d) Zinc",
    "<strong>List-II (Ores)</strong>", "(i) Siderite", "(ii) Calamine", "(iii) Kaolinite", "(iv) Malachite",
    "Choose the correct answer from the options given below :"),
  opts("(a) – (ii) ; (b) – (iv) ; (c) – (i) ; (d) – (iii)", "(a) – (iii) ; (b) – (i) ; (c) – (iv) ; (d) – (ii)",
       "(a) – (i) ; (b) – (ii) ; (c) – (iii) ; (d) – (iv)", "(a) – (iv) ; (b) – (iii) ; (c) – (ii) ; (d) – (i)"),
  ["B"],
  p(r"Siderite = \(\mathrm{FeCO_3}\) (printed in the source as \(\mathrm{Fe_2O_3}\)).",
    r"Malachite = \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)",
    r"Calamine = \(\mathrm{ZnCO_3}\)",
    r"Kaolinite = \(\mathrm{Al_2(OH)_4Si_2O_5}\) (printed in the source as \(\mathrm{Al_2O_3}\))."),
  note="The source's working lists siderite as Fe2O3 and kaolinite as Al2O3 (the ores are FeCO3 and Al2(OH)4Si2O5), corrected in the solution here; this does not change the matching or the answer.")

at(5)

q(9, "The d- and f-Block Elements",
  p("The incorrect statement among the following is :"),
  opts(r"\(\mathrm{Cr_2O_3}\) is an amphoteric oxide", r"\(\mathrm{VOSO_4}\) is a reducing agent",
       r"Red colour of ruby is due to the presence of \(\mathrm{Co^{3+}}\)", r"\(\mathrm{RuO_4}\) is an oxidizing agent"),
  ["C"],
  p(r"Red Colour of Ruby is due to \(\mathrm{Cr^{3+}}\) not due to \(\mathrm{Co^{3+}}\)"))

q(10, "Structure of Atom",
  p("According to Bohr’s atomic theory :",
    r"(A) Kinetic energy of electron is \(\propto \dfrac{Z^2}{n^2}\)",
    r"(B) The product of velocity (v) of electron and principal quantum number (n), ‘vn’ \(\propto Z^2\).",
    r"(C) Frequency of revolution of electron in an orbit is \(\propto \dfrac{Z^3}{n^3}\)",
    r"(D) Coulombic force of attraction on the electron is \(\propto \dfrac{Z^3}{n^4}\)",
    "Choose the most appropriate answer from the options given below :"),
  opts("(A), (C) and (D) only", "(A) and (D) only", "(A) only", "(C) only"),
  ["A"],
  p(r"(i) KE = \(-\)TE = \(13.6 \times \dfrac{Z^2}{n^2}\) eV",
    r"So, KE \(\propto \dfrac{Z^2}{n^2}\)",
    r"(ii) \(v = 2.188 \times 10^6 \times \dfrac{Z}{n}\) m/sec",
    r"So, \(vn \propto Z\)",
    r"(iii) Frequency = \(\dfrac{v}{2\pi r}\)",
    r"So, \(f \propto \dfrac{Z^2}{n^3}\)",
    r"(iv) Force (F) = \(\dfrac{kq_1 q_2}{r^2}\)",
    r"So, \(F \propto \left(\dfrac{Z^3}{n^4}\right)\)",
    "Note : Reso Ans. is (2) but NTA Ans. is (1)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 2)",
  note="The source gives NTA's answer as option (1) and its own as option (2). Its working finds that (C) is proportional to Z^2/n^3, which does not match statement (C) as printed (Z^3/n^3), so the working supports option (2), but NTA's key (option 1) is used here.")

at(6)

q(11, "Chemistry in Everyday Life",
  p("Match List – I and List – II",
    "<strong>List – I</strong>", "(a) Valium", "(b) Morphine", "(c) Norethindrone", r"(d) Vitamin \(\mathrm{B_{12}}\)",
    "<strong>List – II</strong>", "(i) Antifertility drug", "(ii) Pernicious anaemia", "(iii) Analgesic", "(iv) Transquilizer"),
  opts("(a) – (i) ; (b) – (iii) ; (c) – (iv) ; (d) – (ii)", "(a) – (iv) ; (b) – (iii) ; (c) – (ii) ; (d) – (i)",
       "(a) – (ii) ; (b) – (iv) ; (c) – (iii) ; (d) – (i)", "(a) – (iv) ; (b) – (iii) ; (c) – (i) ; (d) – (ii)"),
  ["D"],
  p("From NCERT"))

q(12, "Hydrogen",
  p("Given below are two statements : One is labelled as Assertion A and the other is labelled as Reason R.",
    "<strong>Assertion A :</strong> Hydrogen is the most abundant element in the Universe, but it is not the most abundant gas in the troposphere.",
    "<strong>Reason R :</strong> Hydrogen is the lightest element.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("A is true but R is false", "Both A and R are true but R is NOT the correct explanation of A",
       "A is false but R is true", "Both A and R are true and R is the correct explanation of A"),
  ["D"],
  p("From NCERT"))

q(13, "Coordination Compounds",
  p(r"The calculated magnetic moments (spin only value) for species \(\mathrm{[FeCl_4]^{2-}}\), \(\mathrm{[Co(C_2O_4)_3]^{3-}}\) and \(\mathrm{MnO_4^{2-}}\) respectively are :"),
  opts("4.90, 0 and 2.83 BM", "4.90, 0 and 1.73 BM", "5.82, 0 and 0 BM", "5.92, 4.90 and 0 BM"),
  ["B"],
  p("Complex",
    r"(i) \(\mathrm{[FeCl_4]^{2-}}\) = \(\mathrm{Fe^{2+}}\) = \(3d^6\), \(e_g^{2,1}\) \(t_{2g}^{1,1,1}\), \(\mu\) = 4.9 BM",
    r"(ii) \(\mathrm{[Co(C_2O_4)_3]^{3-}}\) = \(\mathrm{Co^{3+}}\) = \(3d^6\), \(t_{2g}^{2,2,2}\), \(e_g^{0,0}\), \(\mu\) = 0 BM",
    r"(iii) \(\mathrm{MnO_4^{2-}}\) = \(\mathrm{Mn^{+6}}\) = \(3d^1\), \(e_g^{1,0}\), \(t_{2g}^{0,0,0}\), \(\mu\) = 1.73 BM"))

at(7)

q(14, "Amines",
  p(r"The diazonium salt of which of the following compounds will form a coloured dye on reaction with \(\beta\)-Naphthol in NaOH ?"),
  opts(img(14, 7, (200, 205, 335, 330), "option 1: benzene ring with NH2", level=215),
       img(14, 7, (420, 205, 580, 330), "option 2: benzene ring with CH2NH2", level=215),
       img(14, 7, (635, 205, 785, 330), "option 3: benzene ring with N(CH3)2", level=215),
       img(14, 7, (850, 205, 1010, 330), "option 4: benzene ring with NH-CH3", level=215)),
  ["A"],
  p("Only aromatic primary amines will give Azo dye test."))

q(15, "Hydrocarbons",
  p(r"Which one of the following, carbonyl compounds cannot be prepared by addition of water on an alkyne in the presence of \(\mathrm{HgSO_4}\) and \(\mathrm{H_2SO_4}\) ?"),
  opts(img(15, 7, (200, 510, 355, 585), "option 1: butan-2-one, CH3-CO-CH2CH3", level=215),
       img(15, 7, (420, 510, 560, 585), "option 2: propanal, CH3-CH2-CHO", level=215),
       img(15, 7, (635, 510, 735, 585), "option 3: ethanal, CH3-CHO", level=215),
       img(15, 7, (775, 510, 935, 600), "option 4: cyclohexyl methyl ketone, a cyclohexane ring bearing a CO-CH3 group", level=215)),
  ["B"],
  p(r"\(\mathrm{HgSO_4/H_2SO_4/H_2O}\) gives Markovnikov’s addition product with any alkyne which will gives ketone as a product. Hence \(\mathrm{CH_3\text{-}CH_2\text{-}CHO}\) will not be produced."))

q(16, "The s-Block Elements",
  p("Match List – I with List – II.",
    "<strong>List – I (Salt)</strong>", "(a) LiCl", "(b) NaCl", "(c) RbCl", "(d) CsCl",
    "<strong>List – II (Flame colour wavelength)</strong>", "(i) 455.5 nm", "(ii) 670.8 nm", "(iii) 780.0 nm", "(iv) 589.2 nm",
    "Choose the correct answer from the options given below :"),
  opts("(a) – (ii) ; (b) – (iv) ; (c) – (iii) ; (d) – (i)", "(a) – (i) ; (b) – (iv) ; (c) – (ii) ; (d) – (iii)",
       "(a) – (iv) ; (b) – (ii) ; (c) – (iii) ; (d) – (i)", "(a) – (ii) ; (b) – (i) ; (c) – (iv) ; (d) – (iii)"),
  ["A"],
  p("The alkali metals and their salts impart characteristic colour to an oxidizing flame. This is because the heat from the flame excites the outermost orbital electron to a higher energy level. When the excited electron comes back to the ground state, there is emission of radiation in the visible region as given below",
    "Li: crimson red, 670.8 nm; Na: yellow, 589.2 nm; K: violet, 766.5 nm; Rb: red violet, 780.0 nm; Cs: blue, 455.5 nm."))

at(8)

q(17, "Surface Chemistry",
  p("Most suitable salt which can be used for efficient clotting of blood will be :"),
  opts(r"\(\mathrm{NaHCO_3}\)", r"\(\mathrm{Mg(HCO_3)_2}\)", r"\(\mathrm{FeCl_3}\)", r"\(\mathrm{FeSO_4}\)"),
  ["C"],
  p(r"Blood is a negative sol. According to Hardy-Schulz’s rule the cation with high charge has high coagulation power. Hence \(\mathrm{FeCl_3}\) can be used for clotting blood."))

q(18, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(18, 8, (160, 335, 400, 470), "a substituted cyclohexene ketone (ring with an isopropenyl group, a methyl group, a ring C=C and a C=O) converted by an unknown reagent to the same compound in which the C=O is replaced by CH2", level=215),
    "Which of the following reagent is suitable for the preparation of the product in the above reaction ?"),
  opts(r"\(\mathrm{NH_2\text{-}NH_2/\ C_2H_5\overset{-}{O}\overset{+}{Na}}\)", r"\(\mathrm{NaBH_4}\)", r"Red P + \(\mathrm{Cl_2}\)", r"\(\mathrm{Ni/H_2}\)"),
  ["A"],
  p(r"Wolff Kishner reagent \(\mathrm{NH_2\text{-}NH_2/C_2H_5O^-K^{\oplus}}\) is suitable reagent for the conversion since it is a basic reagent and does not affect alkene. It will reduce \(\mathrm{{>}C{=}O}\) to \(\mathrm{{-}CH_2{-}}\)."))

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List – I and List – II",
    "<strong>List – I</strong>",
    r"(a) \(\mathrm{R{-}CO{-}Cl \rightarrow R{-}CHO}\)",
    r"(b) \(\mathrm{R{-}CH_2{-}COOH \rightarrow R{-}CHCl{-}COOH}\)",
    r"(c) \(\mathrm{R{-}CO{-}NH_2 \rightarrow R{-}NH_2}\)",
    r"(d) \(\mathrm{R{-}CO{-}CH_3 \rightarrow R{-}CH_2{-}CH_3}\)",
    "<strong>List – II</strong>",
    r"(i) \(\mathrm{Br_2/NaOH}\)", r"(ii) \(\mathrm{H_2/Pd\text{-}BaSO_4}\)", r"(iii) Zn(Hg)/Conc. HCl", r"(iv) \(\mathrm{Cl_2}\)/Red P, \(\mathrm{H_2O}\)",
    "Choose the correct answer from the options given below :"),
  opts("(a) – (iii) ; (b) – (i) ; (c) – (iv) ; (d) – (ii)", "(a) – (iii) ; (b) – (iv) ; (c) – (i) ; (d) – (ii)",
       "(a) – (ii) ; (b) – (iv) ; (c) – (i) ; (d) – (iii)", "(a) – (ii) ; (b) – (i) ; (c) – (iv) ; (d) – (iii)"),
  ["C"],
  p(r"(A) \(\mathrm{R{-}CO{-}Cl \xrightarrow[BaSO_4]{H_2/Pd} R{-}CHO}\) Rosenmund reaction",
    r"(B) \(\mathrm{R{-}CO{-}R \xrightarrow{Zn{-}Hg/HCl} R{-}CH_2{-}R}\) Clemmensen reduction",
    r"(C) \(\mathrm{RCH_2COOH \xrightarrow{Red\ P + Cl_2} R{-}CHCl{-}COOH}\) HVZ reaction",
    r"(D) \(\mathrm{R{-}CO{-}NH_2 \xrightarrow{Br_2 + KOH} R{-}NH_2}\) Hoffmann bromamide reaction"),
  note="The source's working labels its four reactions (A) to (D) in a different order from the question's list (a) to (d); the matches it shows are the same as the answer, option 3.")

at(9)

q(20, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following compounds is non-aromatic ?"),
  opts(img(20, 9, (198, 555, 300, 645), "option 1: cyclobutadiene dication, a four-membered ring with two double bonds drawn on one side and a + charge on two corners", level=215),
       img(20, 9, (635, 555, 825, 645), "option 2: anthracene, three fused benzene rings in a line", level=215),
       img(20, 9, (200, 655, 280, 735), "option 3: cycloheptatriene, a seven-membered ring with three double bonds and one CH2", level=215),
       img(20, 9, (635, 650, 715, 740), "option 4: furan, a five-membered ring with two double bonds and an oxygen", level=215)),
  ["C"],
  p(img(20, 9, (195, 785, 275, 890), "cycloheptatriene with the CH2 carbon marked sp3", level=215),
    r"contains \(sp^3\)-C atom. So it is non planar and hence non aromatic.",
    r"All other options follow Huckel’s rule i.e. \((4n + 2)\pi\) electrons. So all are aromatic compounds."))

q(21, "Electrochemistry",
  p(r"The magnitude of the change in oxidising power of \(\mathrm{MnO_4^-/Mn^{2+}}\) couple is x \(\times 10^{-4}\) V, if the \(\mathrm{H^+}\) concentration is decreased from 1 M to \(10^{-4}\) M at \(25^\circ\)C. (Assume concentration of \(\mathrm{MnO_4^-}\) and \(\mathrm{Mn^{2+}}\) to be same on change in \(\mathrm{H^+}\) concentration). The value of x is…………….. (Rounded off to the nearest integer)",
    r"[Given : \(\dfrac{2.303\,RT}{F} = 0.059\)]"),
  [],
  {"value": 3776, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}\)",
    r"\(E = E^\circ - \dfrac{0.059}{5}\log \dfrac{[\mathrm{Mn^{2+}}]}{[\mathrm{MnO_4^-}][\mathrm{H^+}]^8}\)",
    r"\(E_1 = E^\circ - \dfrac{0.059}{5}\log 1 = E^\circ\)",
    r"\(E_2 = E^\circ - \dfrac{0.059}{5}\log \dfrac{1}{(10^{-4})^8} = E^\circ - \dfrac{0.059}{5}\log 10^{32} = E^\circ - \dfrac{0.059}{5} \times 32\)",
    "So, magnitude of change in electrode potential",
    r"\(|E_2 - E_1| = \left|-\dfrac{0.059 \times 32}{5}\right| = 0.3776 = 3776 \times 10^{-4}\)"))

at(10)

q(22, "Equilibrium",
  p(r"The solubility product of \(\mathrm{PbI_2}\) is \(8.0 \times 10^{-9}\). The solubility of lead iodine in 0.1 molar solution of lead nitrate is x \(\times 10^{-6}\) mol/L. The value of x is……… (Rounded off to the nearest integer).",
    r"[Given : \(\sqrt{2}\) = 1.41]"),
  [],
  {"value": 141, "tolerance": 0},
  p(r"\(\mathrm{Pb(NO_3)_2 \longrightarrow Pb^{2+} + 2NO_3^-}\) (0.1 M, 0.1 M, 0.2 M)",
    r"\(\mathrm{PbI_2(s) \rightleftharpoons Pb^{2+}(aq) + 2I^-}\), with concentrations \((S + 0.1) \simeq 0.1\) and \(2S\)",
    r"\(K_{sp}(\mathrm{PbI_2}) = [\mathrm{Pb^{2+}}][\mathrm{I^-}]^2 = 8 \times 10^{-9}\)",
    r"\(= 0.1\,(2S)^2 = 8 \times 10^{-9}\)",
    r"\(= 4S^2 = 8 \times 10^{-8}\)",
    r"\(S^2 = 2 \times 10^{-8}\)",
    r"\(S = \sqrt{2} \times 10^{-4}\)",
    r"\(S = 1.414 \times 10^{-4} \approx 141.4 \times 10^{-6}\)",
    "Ans. 141"))

q(23, "Amines",
  p(r"1.86 g of aniline completely reacts to form acetanilide. 10% of the product is lost during purification. Amount of acetanilide obtained after purification (in g) is…………… \(\times 10^{-2}\)."),
  [],
  {"value": 243, "tolerance": 0},
  p(img(23, 11, (170, 135, 660, 300), "aniline (C6H7N) treated with Ac2O or CH3COCl in pyridine gives acetanilide (C8H9NO), a benzene ring bearing NH-CO-CH3", level=215),
    "Molar mass of aniline = 93; molar mass of acetanilide = 135",
    "93 g aniline produce 135 g acetanilide",
    r"1.86 g aniline produces \(\dfrac{135 \times 1.86}{93}\) = 2.70 g",
    r"At 90% yield of reaction it produces = \(\dfrac{2.70 \times 90}{100}\) = 2.43 g \(\approx 243 \times 10^{-2}\) g"))

at(11)

q(24, "Solutions",
  p(r"\(\mathrm{C_6H_6}\) freezes at \(5.5^\circ\)C. The temperature at which a solution of 10 g of \(\mathrm{C_4H_{10}}\) in 200 g of \(\mathrm{C_6H_6}\) freeze is………… \(^\circ\)C. (The molal freezing point depression constant of \(\mathrm{C_6H_6}\) is \(5.12^\circ\)C/m.)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\Delta T_f = k_f \times m\)",
    r"\(= 5.12 \times \left(\dfrac{10 \times 1000}{58 \times 200}\right)\)",
    r"\(T_f - (T_f)_{soln} = 4.41\)",
    r"\(5.5 - (T_f)_{soln} = 4.41\)",
    r"\((T_f)_{soln} = 1.09^\circ\)C"),
  note="The answer is printed as (1), the working gives 1.09 degrees C; the question does not say to round, but the source's key is 1.")

q(25, "Some Basic Concepts of Chemistry",
  p(r"The formula of a gaseous hydrocarbon which requires 6 times of its own volume of \(\mathrm{O_2}\) for complete oxidation and produces 4 times its own volume of \(\mathrm{CO_2}\) is \(\mathrm{C_xH_y}\). The value of y is……………."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{C_4H_8 + 6O_2 \longrightarrow 4CO_2 + 4H_2O}\)"))

q(26, "States of Matter",
  p(r"The volume occupied by 4.75 g of acetylene gas at \(50^\circ\)C and 740 mmHg pressure is ……………L. (Rounded off to the nearest integer) [Given R = 0.0826 L atm \(\mathrm{K^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 5, "tolerance": 0},
  p("PV = nRT",
    r"\(\dfrac{740}{760} \times V = \dfrac{4.75}{26} \times 0.082 \times 323\)",
    "V = 4.98 lit",
    "so Ans. = 5"))

at(12)

q(27, "Chemical Kinetics",
  p(r"Sucrose hydrolyses in acid solution into glucose and fructose following first order rate law with a half-life of 3.33 h at \(25^\circ\)C. After 9 h, the fraction of sucrose remaining is f. The value of \(\log_{10}\left(\dfrac{1}{f}\right)\) is………×\(10^{-2}\).",
    "(Rounded off to the nearest integer)",
    "[Assume : ln 10 = 2.303, ln 2 = 0.693]"),
  [],
  {"value": 81, "tolerance": 0},
  p(r"\(n = \dfrac{\text{time given}}{T_{1/2}} = \dfrac{9}{3.33} = 2.7\)",
    r"\(C_n = \dfrac{C_0}{2^n}\) and \(F = \dfrac{C_n}{C_0} = \dfrac{1}{2^n} = \dfrac{1}{2^{2.7}}\)",
    r"\(\log\left(\dfrac{1}{F}\right) = \log(2)^{2.7} = 2.7 \times \log 2 = 0.81 \approx 81 \times 10^{-2}\)",
    "Ans. 81"))

q(28, "Amines",
  p("The total number of amines among the following which can be synthesized by Gabriel synthesis is……..",
    img(28, 12, (170, 740, 1000, 900), "four amines: (A) (CH3)2CH-CH2-NH2; (B) CH3CH2NH2; (C) benzylamine, a benzene ring bearing CH2-NH2; (D) aniline, a benzene ring bearing NH2", level=215)),
  [],
  {"value": 3, "tolerance": 0},
  p("Only primary aliphatic amines can be formed by Gabriel-phthalimide reaction."))

q(29, "The p-Block Elements",
  p("Among the following allotropic forms of sulphur, the number of allotropic forms, which will show paramagnetism is………….",
    r"(1) \(\alpha\)-sulphur", r"(2) \(\beta\)-sulphur", r"(3) \(\mathrm{S_2}\)-form"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"In \(\mathrm{S_2}\) molecule have 2 unpaired electrons similar to \(\mathrm{O_2}\). According to MOT."),
  note="The source prints \"Ans. (1)\" for this numeric question: the number of paramagnetic forms is 1 (only the S2 form), not option (1).")

q(30, "Thermodynamics",
  p(r"Assuming ideal behaviour, the magnitude of log K for the following reaction at \(25^\circ\)C is x \(\times 10^{-1}\). The value of x is……… (integer answer)",
    r"\(\mathrm{3HC{\equiv}CH(g) \rightleftharpoons C_6H_6(\ell)}\)",
    r"[Given : \(\Delta_f G^\circ(\mathrm{HC{\equiv}CH}) = -2.04 \times 10^5\) J \(\mathrm{mol^{-1}}\); \(\Delta_f G^\circ(\mathrm{C_6H_6}) = -1.24 \times 10^5\) J \(\mathrm{mol^{-1}}\); R = 8.314 J \(\mathrm{K^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 855, "tolerance": 0},
  p(r"\(\Delta G^\circ_{rxn.} = \Delta G^\circ_f(\mathrm{C_6H_6}) - 3\,\Delta G^\circ_f(\mathrm{C_2H_2})\)",
    r"\(\Delta G^\circ_{rxn.} = -1.24 \times 10^5 - 3 \times (-2.4 \times 10^5)\)",
    r"\(\Delta G^\circ_{rxn.} = 4.88 \times 10^5\) J/mol",
    r"\(-2.303\,RT \log K = 4.88 \times 10^5\) J",
    r"\(|\log K| = |-85.5| = |-855 \times 10^{-1}| = 855 \times 10^{-1}\)",
    "so Ans. 855"),
  note="The working uses ΔfG° of acetylene as 2.4 x 10^5 (the question says 2.04 x 10^5); the printed answer 855 follows the working's number.")

paper.save()
