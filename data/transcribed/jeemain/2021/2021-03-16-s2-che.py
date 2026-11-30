"""16 Mar 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Environmental Chemistry",
  p("The green house gas/es is (are) :",
    "(A) Carbon dioxide", "(B) Oxygen", "(C) Water vapour", "(D) Methane",
    "Choose the most appropriate answer from the options given below :"),
  opts("(A), (C) and (D) only", "(A) and (C) only", "(A) only", "(A) and (B) only"),
  ["A"],
  p(r"Greenhouse gases are \(\mathrm{CO_2}\), \(\mathrm{CH_4}\), water vapour, nitrous oxide, CFCs and ozone."))

q(2, "Some Basic Concepts of Chemistry",
  p(r"The exact volumes of 1 M NaOH solution required to neutralise 50 mL of 1 M \(\mathrm{H_3PO_3}\) solution and 100 mL of 2 M \(\mathrm{H_3PO_2}\) solution, respectively, are :"),
  opts("100 mL and 50 mL", "100 mL and 100 mL", "100 mL and 200 mL", "50 mL and 50 mL"),
  ["C"],
  p(r"(i) \(\mathrm{H_3PO_3 + 2NaOH \longrightarrow Na_2HPO_3}\)",
    r"Millimoles: \(\mathrm{H_3PO_3}\) 50, NaOH \(2 \times 50\)",
    r"\(n_{\mathrm{NaOH}} = 1 \times V_{\mathrm{mL}} = 100 \Rightarrow V_1 = 100\) mL",
    r"(ii) \(\mathrm{H_3PO_2 + NaOH \longrightarrow NaH_2PO_2}\)",
    r"Millimoles: \(\mathrm{H_3PO_2}\) \(2 \times 100\), NaOH 200",
    r"\(n_{\mathrm{NaOH}} = 1 \times V_{\mathrm{mL}} = 200 \Rightarrow V_2 = 200\) mL"))

q(3, "Classification of Elements and Periodicity in Properties",
  p("Identify the elements X and Y using the ionisation energy values given below :",
    "Ionization energy (kJ/mol)",
    "1st: X 495, Y 731",
    "2nd: X 4563, Y 1450"),
  opts(r"X = Mg ; Y = Na", r"X = F ; Y = Mg", r"X = Na ; Y = Mg", r"X = Mg ; Y = F"),
  ["C"],
  p("X is an alkali metal.", "Y is an alkaline earth metal."))

q(4, "Hydrocarbons",
  p(img(4, 2, (170, 1135, 520, 1255), "3-methylanisole (a benzene ring with CH3 at the top and OCH3 at the bottom, meta to each other) converted by reagent A into 3-methoxybenzoic acid (COOH in place of CH3)", level=215),
    "In the above reaction, the reagent “A” is"),
  opts(r"\(\mathrm{LiAlH_4}\)", r"HCl, Zn\(-\)Hg", r"Alkaline \(\mathrm{KMnO_4}\), \(\mathrm{H^+}\)", r"\(\mathrm{NaBH_4}\), \(\mathrm{H_3O^+}\)"),
  ["C"],
  p(img(4, 3, (170, 125, 590, 260), "3-methylanisole with H+/KMnO4 gives 3-methoxybenzoic acid: the CH3 group is oxidised to COOH and OCH3 is unchanged", level=215)))

at(3)

q(5, "The d- and f-Block Elements",
  p(r"Arrange the following metal complex/compounds in the increasing order of spin only magnetic moment. Presume all the three, high spin system.",
    "[Atomic numbers Ce = 58, Gd = 64 and Eu = 63]",
    r"(a) \(\mathrm{(NH_4)_2[Ce(NO_3)_6]}\)   (b) \(\mathrm{Gd(NO_3)_3}\) and   (c) \(\mathrm{Eu(NO_3)_3}\)"),
  opts(r"(a) \(\lt\) (b) \(\lt\) (c)", r"(c) \(\lt\) (a) \(\lt\) (b)", r"(b) \(\lt\) (a) \(\lt\) (c)", r"(a) \(\lt\) (c) \(\lt\) (b)"),
  ["D"],
  p(r"\(\mathrm{Gd^{3+}} = 4f^7\), \(n = 7\)",
    r"\(\mathrm{Eu^{3+}} = 4f^6\), \(n = 6\)",
    r"\(\mathrm{Ce^{4+}} = 4f^0\), \(n = 0\)",
    "Greater the unpaired electrons, greater is the magnetic moment (spin only)."))

q(6, "Polymers",
  p("Which of the following polymer is used in the manufacture of wool laminates ?"),
  opts("Urea formaldehyde resin", "cis-poly isoprene", "Phenol and formaldehyde resin", "Melamine formaldehyde resin"),
  ["A"],
  p("Urea formaldehyde is used to manufacture unbreakable cups and laminated sheets."))

q(7, "Hydrocarbons",
  p(img(7, 3, (170, 755, 400, 905), "cyclohexene converted by reagent A into 3,6-dichlorocyclohexene (a cyclohexene ring with Cl at the top and Cl at the bottom, on the carbons next to the double bond)", level=215),
    "Identify the reagent(s) ‘A’ and condition(s) for the reaction"),
  opts(r"A = HCl ; Anhydrous \(\mathrm{AlCl_3}\)", r"A = \(\mathrm{Cl_2}\) ; dark, Anhydrous \(\mathrm{AlCl_3}\)",
       r"A = HCl, \(\mathrm{ZnCl_2}\)", r"A = \(\mathrm{Cl_2}\) ; UV light"),
  ["D"],
  p(img(7, 3, (170, 1028, 430, 1175), "cyclohexene with Cl2/hν gives the dichloro product with Cl at the top and bottom carbons next to the double bond", level=215),
    "It is free radical substitution reaction."))

q(8, "Hydrogen",
  p("<strong>Statement I :</strong> Sodium hydride can be used as an oxidising agent.",
    "<strong>Statement II :</strong> The lone pair of electrons on nitrogen in pyridine makes it basic.",
    "Choose the CORRECT answer from the options gives below :"),
  opts("Statement I is false but statement II is true", "Statement I is true but statement II is false",
       "Both statement I and statement II are true", "Both statement I and statement II are false"),
  ["A"],
  p("NaH acts as a reducing agent."))

at(4)

q(9, "Amines",
  p("Which of the following is least basic ?"),
  opts(r"\(\mathrm{(CH_3CO)\ddot{N}HC_2H_5}\)", r"\(\mathrm{(C_2H_5)_3\ddot{N}}\)", r"\(\mathrm{(CH_3CO)_2\ddot{N}H}\)", r"\(\mathrm{(C_2H_5)_2\ddot{N}H}\)"),
  ["C"],
  p(r"In aqueous medium order of basicity is : \(\mathrm{R_2NH > R_3N > RNH_2 > NH_3}\)",
    "and in (2) & (3) lone pair is delocalised. So, they are less basic."))

q(10, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(10, 4, (170, 430, 760, 575), "2-(1-methoxyethyl)benzonitrile: a benzene ring with CN on the top and a CH(CH3)OCH3 group on the neighbouring carbon, treated with (1) C6H5MgBr (1.0 eq.), dry ether, then (2) H3O+, giving X (major product)", level=215),
    "The structure of X is :"),
  opts(img(10, 4, (170, 608, 400, 760), "option 1: benzene ring with a C(=O)C6H5 group at the top and a CH(CH3)OCH3 group on the neighbouring carbon", level=215),
       img(10, 4, (600, 600, 830, 735), "option 2: benzene ring with a C(=O)C6H5 group at the top and a CH(CH3)C6H5 group on the neighbouring carbon", level=215),
       img(10, 4, (170, 755, 400, 880), "option 3: benzene ring with a CH2NH2 group at the top and a CH(CH3)C6H5 group on the neighbouring carbon", level=215),
       img(10, 4, (600, 745, 830, 880), "option 4: benzene ring with a CH2NH2 group at the top and a CH(CH3)OCH3 group on the neighbouring carbon", level=215)),
  ["A"],
  p(img(10, 4, (170, 900, 1010, 1080), "the nitrile with C6H5MgBr (1 eq.) in dry ether gives the imine magnesium salt Ar-C(Ph)=NMgBr, and H3O+ hydrolysis gives the aryl phenyl ketone, with the CH(CH3)OCH3 group unchanged", level=215)))

q(11, "Classification of Elements and Periodicity in Properties",
  p("The characteristics of elements X, Y and Z with atomic numbers, respectively, 33, 53 and 83 are :"),
  opts("X and Z are non-metals and Y is a metalloid.", "X is a metalloid, Y is a non-metal and Z is a metal.",
       "X and Y are metalloids and Z is metal.", "X, Y and Z are metals."),
  ["B"],
  p(r"\(\mathrm{_{33}As}\) = metalloid, \(\mathrm{_{53}I}\) = non metal", r"\(\mathrm{_{83}Bi}\) = metal"))

at(5)

q(12, "Hydrocarbons",
  p("An unsaturated hydrocarbon X on ozonolysis gives A. Compound A when warmed with ammonical silver nitrate forms a bright silver mirror along the sides of the test tube. The unsaturated hydrocarbon X is :"),
  opts(r"\(\mathrm{CH_3{-}C{\equiv}C{-}CH_3}\)",
       img(12, 5, (595, 180, 770, 255), "option 2: CH3 and a carbon atom joined by a double bond to a cyclopropane ring; that carbon also carries a CH3 group above it (isopropylidenecyclopropane)", level=215),
       r"\(\mathrm{(CH_3)_2C{=}C(CH_3)_2}\) (a carbon with two CH3 groups double bonded to a carbon with two CH3 groups)",
       r"\(\mathrm{HC{\equiv}C{-}CH_2{-}CH_3}\)"),
  ["D"],
  p(r"\(\mathrm{CH{\equiv}C{-}CH_2{-}CH_3 \xrightarrow[Zn,\,H_2O]{O_3} HC{-}C{-}CH_2{-}CH_3}\) (both carbons of the first two carry C=O), then Tollen's reagent gives a silver mirror.",
    "The product is an aldehyde group containing compound."))

q(13, "Surface Chemistry",
  p("The INCORRECT statements below regarding colloidal solutions is :"),
  opts(r"The flocculating power of \(\mathrm{Al^{3+}}\) is more than that of \(\mathrm{Na^+}\).",
       "An ordinary filter paper can stop the flow of colloidal particles",
       "A colloidal solution shows Brownian motion of colloidal particles.",
       "A colloidal solution shows colligative properties."),
  ["B"],
  p("Colloidal particles pass through an ordinary filter paper, however the particle do not pass through other fine membranes."))

q(14, "Practical Chemistry",
  p("Match List – I with List – II :",
    "<strong>List-I (Test/Reagent/Observation(s))</strong>",
    "(a) Lassaigne’s test", "(b) Cu(II) oxide", "(c) Silver nitrate",
    "(d) The sodium fusion extract gives black precipitate with acetic acid and lead acetate",
    "<strong>List-II (Species detected)</strong>",
    "(i) Carbon", "(ii) Sulphur", "(iii) N, S, P, halogen", "(iv) Halogen Specifically",
    "The correct match is :"),
  opts("(a) – (iii); (b) – (i); (c) – (iv); (d) – (ii)", "(a) – (iii); (b) – (i); (c) – (ii); (d) – (iv)",
       "(a) – (i); (b) – (ii); (c) – (iv); (d) – (iii)", "(a) – (i); (b) – (iv); (c) – (iii); (d) – (ii)"),
  ["A"],
  p("(i) Lassaigne test is used to detect N, S, P, X element",
    "(ii) Carbon and hydrogen are detected by heating the compound with copper (ii) oxide.",
    "(iii) Halides are detected by silver nitrate",
    "(iv) Sodium fusion extract gives black ppt. with acetic acid and lead acetate to confirm the presence of sulphur."))

q(15, "Amines",
  p(r"Ammonolysis of Alkyl halides followed by the treatment with NaOH solution can be used to prepare primary, secondary and tertiary amines. The purpose of NaOH in the reaction is :"),
  opts("to remove acidic impurities", "to remove basic impurities", "to increase the reactivity of alkyl halide", r"to activate \(\mathrm{NH_3}\) in the reaction"),
  ["A"],
  None)

at(6)

q(16, "Hydrogen",
  p(r"The correct statements about \(\mathrm{H_2O_2}\) are :",
    "(a) used in the treatment of effluents.",
    "(b) used as both oxidising and reducing agents.",
    "(c) the two hydroxyl groups lie in the same plane.",
    "(d) miscible with water.",
    "Choose the correct answer from the options given below :"),
  opts("(A), (B), (C) and (D)", "(A), (B) and (D) only", "(A), (C) and (D) only", "(B), (C) and (D) only"),
  ["B"],
  p(r"\(\Rightarrow\) \(\mathrm{H_2O_2}\) act as both oxidising and reducing agent.",
    r"\(\Rightarrow\) \(\mathrm{H_2O_2}\) is miscible with water",
    r"\(\Rightarrow\) due to open book like structure both OH group are not in same plane",
    r"\(\Rightarrow\) \(\mathrm{H_2O_2}\) used in treatment of effluents."))

q(17, "The d- and f-Block Elements",
  p(r"\(\mathrm{FeX_2}\) and \(\mathrm{FeY_3}\) are known when x and y are :"),
  opts("x = Cl, Br, I and y = F, Cl, Br, I", "x = F, Cl, Br, I and y = F, Cl, Br",
       "x = F, Cl, Br and y = F, Cl, Br, I", "x = F, Cl, Br, I and y = F, Cl, Br, I"),
  ["B"],
  p(r"\(\mathrm{FeI_3}\) do not exist as \(\mathrm{I^-}\) reduce \(\mathrm{Fe^{3+}}\) to \(\mathrm{Fe^{2+}}\)",
    r"\(\mathrm{2Fe^{3+} + 2I^- \longrightarrow 2Fe^{2+} + I_2}\)."))

q(18, "General Principles and Processes of Isolation of Elements",
  p("Which of the following reduction reaction CANNOT be carried out with coke ?"),
  opts(r"\(\mathrm{ZnO \to Zn}\)", r"\(\mathrm{Fe_2O_3 \to Fe}\)", r"\(\mathrm{Al_2O_3 \to Al}\)", r"\(\mathrm{Cu_2O \to Cu}\)"),
  ["C"],
  p(r"\(\mathrm{Al_2O_3}\) is reduced by electrolytic reduction method."))

q(19, "The p-Block Elements",
  p(r"The INCORRECT statement regarding the structure of \(\mathrm{C_{60}}\) is :"),
  opts("It contains 12 six-membered rings and 24 five-membered rings.", "Each carbon atom forms three sigma bonds.",
       "The five-membered rings are fused only to six-membered rings.", "The six-membered rings are fused to both six and five membered rings."),
  ["A"],
  p(r"\(\Rightarrow\) C\(-\)60 molecule contain 24 five membered rings and twelve six membered rings",
    r"\(\Rightarrow\) All carbon atoms are equal & they undergo \(sp^2\) hybridisation. Each carbon atom form 3 sigma bond with other 3 carbon atoms."))

q(20, "Biomolecules",
  p("The secondary structure of protein is stabilised by :"),
  opts("Hydrogen bonding", "Peptide bond", "glycosidic bond", "van der Waals forces"),
  ["A"],
  p(r"In secondary structure of protein, hydrogen bond is form between \(\mathrm{-C(=O)-}\) (the C=O group) and \(\mathrm{-NH-}\) groups of the peptide bond."))

at(7)

q(21, "Electrochemistry",
  p(r"A 5.0 m mol dm<sup>\(-3\)</sup> aqueous solution of KCl has a conductance of 0.55 mS when measured in a cell of cell constant 1.3 cm<sup>\(-1\)</sup>. The molar conductivity of this solution is ........... \(\mathrm{mSm^2\,mol^{-1}}\).",
    "(Round off to the nearest integer)."),
  [],
  {"value": 14, "tolerance": 0},
  p(r"Concentration of KCl = 5.0 m mol/litre",
    r"Conductance (G) = 0.55 mS",
    r"Cell constant \(\left(\frac{\ell}{A}\right) = 1.3\) cm<sup>\(-1\)</sup>",
    r"\(\lambda_m = \frac{1}{1000} \times \frac{k}{m}\)",
    r"Molarity = \(5 \times 10^{-3}\) mol/litre",
    r"Conductivity = \(G \times \left(\frac{\ell}{A}\right) = 0.55\ \mathrm{mS} \times \frac{1.3}{\frac{1}{100}}\ \mathrm{m^{-1}} = 55 \times 1.3\ \mathrm{mSm^{-1}}\)",
    r"\(\lambda_m = \frac{1}{1000} \times \frac{55 \times 1.3}{\frac{5}{1000}}\ \frac{\mathrm{mSm^2}}{\mathrm{mol}}\)",
    r"\(\lambda_m = 14.3\ \mathrm{mSm^2\,mol^{-1}}\)",
    r"\(\lambda_m \approx 14\)"))

q(22, "Structure of Atom",
  p(r"The number of orbitals with \(n = 5\), \(m_l = +2\) is..........", "(Round off to the Nearest Integer)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(n = 5\) &amp; \(m_\ell = +2\)",
    r"\(\ell = 0, 1, 2, 3, 4\)",
    r"\(\ell = 2 \to m = -2, -1, 0, +1, +2\)",
    r"\(\ell = 3 \to m = -3, -2, -1, 0, +1, +2, +3\)",
    r"\(\ell = 4 \to m = -4, -3, -2, 0, +1, +2, +3, +4\)"),
  note="The source's list for \\(\\ell = 4\\) omits \\(m = -1\\) (a typing slip in the working); the answer 3 (one orbital each for \\(\\ell = 2, 3, 4\\)) is unaffected.")

q(23, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Duma’s method of estimation of nitrogen, 0.1840 g of an organic compound gave 30 mL of nitrogen collected at 287 K and 758 mm of Hg pressure. The percentage composition of nitrogen in the compound is...........",
    "(Round off to the Nearest Integer).",
    "[Given : Aqueous tension at 287 K = 14 mm of Hg]"),
  [],
  {"value": 19, "tolerance": 0},
  p(r"Pressure of dry \(\mathrm{N_2}\) gas at 287 K = 758 \(-\) 14 = 744 mmHg",
    r"\(V = 30\) mL ; \(T = 287\) K ; \(P = 744\) mmHg",
    r"\(n = \frac{PV}{RT} = \frac{\frac{744}{760}\,\mathrm{atm} \times \frac{30}{1000}\,\mathrm{L}}{0.821\,\frac{\mathrm{L\,atm}}{\mathrm{K\,mol}} \times 287\,\mathrm{K}}\)",
    r"\(n = 1.25 \times 10^{-3}\) mol of \(\mathrm{N_2}\)",
    r"weight of \(\mathrm{N_2} = 1.25 \times 10^{-3} \times 28 = 35 \times 10^{-3}\) g",
    r"% composition of \(\mathrm{N_2} = \frac{35 \times 10^{-3}}{0.1840} \times 100 = 19.02\,\% \approx 19\,\%\)"))

at(8)

q(24, "The Solid State",
  p(r"Ga (atomic mass 70 u) crystallizes in a hexagonal close packed structure. The total number of voids in 0.581 g of Ga is..........\(\times 10^{21}\). (Round off to the Nearest Integer).",
    r"[Given : \(N_A = 6.023 \times 10^{23}\)]"),
  [],
  {"value": 15, "tolerance": 0},
  p(r"For HCP structure \(Z = 6\)",
    r"Tetrahedral Void = \(Z \times 2 = 12\)",
    r"Octahedral Void = \(Z \times 1 = 6\)",
    r"No. of void per unit cell = 18",
    r"No. of unit cell = \(\frac{0.581 \times N_A}{70 \times 6}\)",
    r"No. of void = \(\frac{0.581 \times 6.023 \times 10^{23}}{70 \times 6} \times 18 = 14.99 \times 10^{21}\)"))

q(25, "Solutions",
  p(r"At 363 K, the vapour pressure of A is 21 kPa and that of B is 18 kPa. One mole of A and 2 moles of B are mixed. Assuming that this solution is ideal, the vapour pressure of the mixture is..............kPa.",
    "(Round off to the Nearest Integer)."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(P_{\mathrm{total}} = P_A^{\circ} X_A + P_B^{\circ} X_B\)",
    r"\(= (21)\frac{1}{3} + (18)\frac{2}{3}\)",
    r"\(= 7 + 12 = 19\)"))

q(26, "Chemical Kinetics",
  p(r"A and B decompose via first order kinetics with half-lives 54.0 min and 18.0 min respectively. Starting from an equimolar non reactive mixture of A and B, the time taken for the concentration of A to become 16 times that of B is........... min. (Round off to the Nearest Integer)."),
  [],
  {"value": 108, "tolerance": 0},
  p(r"\(C_t = C_o e^{-kt}\)",
    r"\((c_t)_A = C_A\, e^{-k_A t}\)",
    r"\((c_t)_B = C_B\, e^{-k_B t}\)",
    r"\(\frac{(C_t)_A}{(C_t)_B} = e^{(k_B - k_A)t} = 16\)",
    r"\((k_B - k_A)\,t = \ln 16\)",
    r"\(\left[\frac{\ln 2}{18} - \frac{\ln 2}{54}\right] t = 4\ln 2\)",
    r"\(\left[\frac{3-1}{54}\right] t = 4\)",
    r"\(t = \frac{4 \times 54}{2} = 108\) min."))

at(9)

q(27, "Thermodynamics",
  p(r"At 25ºC, 50 g of iron reacts with HCl to form \(\mathrm{FeCl_2}\). The evolved hydrogen gas expands against a constant pressure of 1 bar. The work done by the gas during this expansion is .......J.",
    "(Round off to the Nearest Integer).",
    r"[Given : \(R = 8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}\). Assume, hydrogen is an ideal gas]",
    "[Atomic mass of Fe is 55.85 u]"),
  [],
  {"value": 2218, "tolerance": 0},
  p(r"\(\mathrm{Fe(s) + 2HCl(aq) \longrightarrow FeCl_2(aq) + H_2(g)}\)",
    r"Moles of Fe = \(\frac{50}{55.85} = 0.8952\); moles of HCl = 1.7904; moles of \(\mathrm{FeCl_2}\) = 0.8952; moles of \(\mathrm{H_2}\) = 0.8952",
    r"\(W = -\Delta n_g RT\)",
    r"\(= -0.8952 \times 8.314 \times 298\)",
    r"\(= -2217.92\) J"),
  note="The question asks for the work done by the gas, but the source's working gives \\(-2217.92\\) J (work done on the system, the sign of the IUPAC convention) and its answer key prints 2218 (the magnitude).")

q(28, "Coordination Compounds",
  p(r"\(\mathrm{[Ti(H_2O)_6]^{3+}}\) absorbs light of wavelength 498 nm during a d–d transition. The octahedral splitting energy for the above complex is............ \(\times 10^{-19}\) J.",
    r"(Round off to the Nearest Integer). \(h = 6.626 \times 10^{-34}\) Js; \(c = 3 \times 10^8\ \mathrm{ms^{-1}}\)."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{[Ti(H_2O)_6]^{3+}}\)",
    r"\(\mathrm{_{22}Ti^{3+}} = 3d^1\,4s^0\)",
    img(28, 9, (190, 825, 720, 1040), "crystal field splitting diagram: five d orbitals splitting into a lower set of three boxes (t2g, with one electron in the first box) and an upper set of two boxes (eg), separated by the gap Δo; a curved arrow shows the electron being excited to the upper set", level=215),
    r"\(\Delta_0 = \frac{hc}{\lambda}\)",
    r"\(\Delta_0 = \frac{6.62 \times 10^{-34} \times 3 \times 10^8}{498 \times 10^{-9}} = \frac{1986}{498} \times 10^{-19}\)",
    r"\(= 3.98 \times 10^{-19}\)",
    r"\(\approx 4 \times 10^{-19}\) J"))

q(29, "Equilibrium",
  p(r"Sulphurous acid (\(\mathrm{H_2SO_3}\)) has \(K_{a_1} = 1.7 \times 10^{-2}\) and \(K_{a_2} = 6.4 \times 10^{-8}\). The pH of 0.588 M \(\mathrm{H_2SO_3}\) is..........",
    "(Round off to the Nearest Integer)."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"For \(\mathrm{H_2SO_3}\), \(K_{a_1} \gg K_{a_2}\)",
    "So we consider mainly 1st ionisation",
    r"\(\mathrm{H_2SO_3 \rightleftharpoons H^+ + HSO_3^-}\)",
    r"At \(t = 0\): 0.588, 0, 0. At equilibrium: \(0.588(1-\alpha)\), \(0.588\alpha\), \(0.588\alpha\)",
    r"\(K_{a_1} = \frac{0.588\,\alpha^2}{1-\alpha} = 1.7 \times 10^{-2}\)",
    r"\(\Rightarrow \alpha^2 = \frac{1.7 \times 10^{-2}}{0.588}\)",
    r"\(\alpha^2 = 2.89 \times 10^{-2}\)",
    r"\(\alpha = \sqrt{2.89 \times 10^{-2}}\)",
    r"\(\alpha = 1.7 \times 10^{-1}\)",
    r"\(\alpha = 0.17\)",
    r"\([\mathrm{H^+}] = 0.588 \times 0.17 = 9.9 \times 10^{-2}\)",
    r"pH = 2 \(-\) log 9.9 = 1",
    "pH = 1"))

q(30, "Some Basic Concepts of Chemistry",
  p(r"When 35 mL of 0.15 M lead nitrate solution is mixed with 20 mL of 0.12 M chromic sulphate solution,...........\(\times 10^{-5}\) moles of lead sulphate precipitate out.",
    "(Round off to the Nearest Integer)."),
  [],
  {"value": 525, "tolerance": 0},
  p(r"\(\mathrm{3Pb(NO_3)_2 + Cr_2(SO_4)_3 \longrightarrow 3PbSO_4 + 2Cr(NO_3)_3}\)",
    r"Millimoles: 5.25, 2.4",
    r"After reaction: 0, \(2.4 - \frac{5.25}{3}\), 5.25",
    r"limiting reagent is \(\mathrm{Pb(NO_3)_2}\)",
    r"millimole of \(\mathrm{PbSO_4}\) = 5.25",
    r"mole of \(\mathrm{PbSO_4} = 525 \times 10^{-5}\)",
    "So x = 525"))

paper.save()
