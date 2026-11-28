"""31 Jan 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Alcohols, Phenols and Ethers",
  p(r"An organic compound 'A' with emperical formula \(\mathrm{C_6H_6O}\) gives sooty flame on burning. Its reaction with bromine solution in low polarity solvent results in high yield of B. B is"),
  opts(img(31, 2, (165, 240, 335, 345), "2-bromophenol"),
       img(31, 2, (385, 240, 600, 370), "2-bromo-4-ethyltetrahydrofuran-like ring: a five-membered ring with O, Br on the carbon next to O and an ethyl group on the adjacent carbon, with Br on the next carbon"),
       img(31, 2, (600, 235, 800, 380), "4-bromophenol"),
       img(31, 2, (815, 240, 1020, 360), "a dihydrofuran ring with a CH2CH2Br side chain")),
  ["C"],
  p("Compound A is phenol, which gives sooty flame on burning.",
    img(31, 2, (100, 540, 620, 755), "phenol with Br2 in CS2 at 273 K gives 2-bromophenol (minor) and 4-bromophenol (major, B)")))

q(32, "Structure of Atom",
  p(r"Which transition in the hydrogen spectrum would have the same wavelength as the Balmer type transition from n = 4 to n = 2 of \(\mathrm{He^+}\) spectrum"),
  opts("n = 1 to n = 3", "n = 1 to n = 2", "n = 2 to n = 1", "n = 3 to n = 4"),
  ["C"],
  p(r"\(\lambda_H = \lambda_{He^+}\)",
    r"\(R_H \times (1)^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right) = R_H \times (2)^2\left(\frac{1}{(2)^2} - \frac{1}{(4)^2}\right)\)",
    r"\(\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right) = \left(\frac{4}{4}\right) - \left(\frac{4}{16}\right)\)",
    r"\(\frac{1}{n_1^2} - \frac{1}{n_2^2} = \frac{1}{1} - \frac{1}{4}\)",
    r"\(n_1 = 1\); \(n_2 = 2\) for H-atom"))

q(33, "Hydrocarbons",
  p("Choose the correct set of reagents for the following conversion.",
    r"trans (Ph–CH=CH–\(\mathrm{CH_3}\)) \(\rightarrow\) cis (Ph–CH=CH–\(\mathrm{CH_3}\))"),
  opts(r"\(\mathrm{Br_2}\), alc. KOH, \(\mathrm{NaNH_2}\), Na (Liq \(\mathrm{NH_3}\))",
       r"\(\mathrm{Br_2}\), alc. KOH, \(\mathrm{NaNH_2}\), \(\mathrm{H_2}\) Lindlar Catalyst",
       r"\(\mathrm{Br_2}\), alc. KOH, \(\mathrm{NaNH_2}\), \(\mathrm{H_2}\) Lindlar Catayst",
       r"\(\mathrm{Br_2}\), aq. KOH, \(\mathrm{NaNH_2}\), Na (Liq \(\mathrm{NH_3}\))"),
  ["B"],
  p(img(33, 3, (100, 120, 1060, 290), "trans-Ph-CH=CH-CH3 with Br2 gives the dibromide; alc. KOH, NaNH2 (dehydrohalogenation) gives Ph-C≡C-CH3; Lindlar catalyst gives cis-Ph-CH=CH-CH3")))

at(3)

q(34, "Electrochemistry",
  p("Which one of the following statements is correct for electrolysis of brine solutions?"),
  opts(r"\(\mathrm{OH^-}\) is formed at cathode", r"\(\mathrm{Cl_2}\) is formed at cathode",
       r"\(\mathrm{O_2}\) is formed at cathode", r"\(\mathrm{H_2}\) is formed at cathode"),
  ["A"],
  p(r"Brine solution – NaCl(aq)",
    r"at Cathode : \(\mathrm{H_2O(\ell) + e^- \longrightarrow \frac{1}{2}H_2(g) + OH^-(aq)}\)",
    r"at Anode : \(\mathrm{Cl^-(aq) \longrightarrow \frac{1}{2}Cl_2(g) + e^-}\)"))

q(35, "The d- and f-Block Elements",
  p(r"\(\mathrm{Nd^{2+}}\) = ____________"),
  opts(r"\(4f^3\)", r"\(4f^46s^2\)", r"\(4f^26s^2\)", r"\(4f^4\)"),
  ["D"],
  p(r"Nd(Z = 60) = \(4f^46s^2\)", r"\(\mathrm{Nd^{2+}} = 4f^4\)"))

q(36, "The d- and f-Block Elements",
  p(r"When \(\mathrm{Cu^{2+}}\) ion is treated with KI, a white precipitate, X appears in solution. The solution is titrated with sodium thiosuphate, the compound Y is formed. X and Y respectively are"),
  opts(r"X = \(\mathrm{CuI_2}\)  Y = \(\mathrm{Na_2S_2O_3}\)", r"X = \(\mathrm{CuI_2}\)  Y = \(\mathrm{Na_2S_4O_6}\)",
       r"X = \(\mathrm{Cu_2I_2}\)  Y = \(\mathrm{Na_2S_4O_6}\)", r"X = \(\mathrm{Cu_2I_2}\)  Y = \(\mathrm{Na_2S_4O_5}\)"),
  ["C"],
  p(r"\(\mathrm{Cu^{2+} + 4I^- \longrightarrow Cu_2I_2 + I_2}\) (\(\mathrm{Cu_2I_2}\), white, 'X')",
    r"\(\mathrm{I_2 + 2Na_2S_2O_3 \longrightarrow 2Na_2S_4O_6 + 2NaI}\) (\(\mathrm{Na_2S_4O_6}\) is 'Y')",
    r"X = \(\mathrm{Cu_2I_2}\) and Y = \(\mathrm{Na_2S_4O_6}\)"))

q(37, "Environmental Chemistry",
  p(r"Identify X, Y and Z in the following reaction. (Equation not balanced)",
    r"\(\mathrm{ClO^{\bullet} + NO_2 \rightarrow X \xrightarrow{H_2O} Y + Z}\)"),
  opts(r"X = \(\mathrm{ClNO_3}\), Y = \(\mathrm{Cl_2}\), Z = \(\mathrm{NO_2}\)", r"X = \(\mathrm{ClONO_2}\), Y = HOCl, Z = \(\mathrm{HNO_3}\)",
       r"X = \(\mathrm{ClONO_2}\), Y = HOCl, Z = \(\mathrm{NO_2}\)", r"X = \(\mathrm{ClNO_3}\), Y = HCl, Z = \(\mathrm{HNO_3}\)"),
  ["B"],
  p(r"\(\mathrm{ClO^{\bullet}(g) + NO_2(g) \longrightarrow ClONO_2(g)}\)",
    r"\(\mathrm{ClONO_2(g) + H_2O(g) \longrightarrow HOCl + HNO_3(g)}\)",
    "from NCERT"))

at(4)

q(38, "Amines",
  p(img(38, 4, (170, 265, 660, 350), "nitrobenzene with H2/Pd in C2H5OH gives [A]; [A] with (CH3CO)2O, pyridine gives [B]"),
    "Consider the above reactions and identify the product B."),
  opts(img(38, 4, (185, 395, 395, 525), "acetanilide, C6H5-NH-CO-CH3"),
       img(38, 4, (625, 390, 855, 525), "C6H5-NH-CH2-COOH"),
       img(38, 4, (190, 520, 405, 655), "C6H5-CH2-CONH2"),
       img(38, 4, (625, 535, 830, 660), "C6H5-CO-CH2-NH2")),
  ["A"],
  p(img(38, 4, (170, 715, 660, 830), "nitrobenzene with H2/Pd in C2H5OH gives aniline; aniline with (CH3CO)2O, pyridine gives acetanilide NHCOCH3")))

q(39, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following reaction",
    r"Propanal + Methanal \(\xrightarrow{\text{(i) dil. NaOH, (ii) }\Delta\text{, (iii) NaCN, (iv) }\mathrm{H_3O^+}}\) Product B (\(\mathrm{C_5H_8O_3}\))",
    "The correct statement for product B is. It is"),
  opts("optically active and adds one mole of bromine", "optically active alcohol and is neutral",
       r"racemic mixture and gives a gas with saturated \(\mathrm{NaHCO_3}\) solution", "racemic mixture and is neutral"),
  ["C"],
  p(img(39, 5, (100, 130, 800, 425), "HCHO + CH3CH2CHO with dil. NaOH, heat (aldol condensation) gives CH2=C(CH3)-CHO; NaCN gives the cyanohydrin CH2=C(CH3)-CH(OH)-CN; H3O+ gives CH2=C(CH3)-CH(OH)-COOH (B), with a chiral centre (R/S)")))

at(5)

q(40, "Hydrogen",
  p(r"\(\mathrm{H_2O_2}\) acts as a reducing agent in"),
  opts(r"\(\mathrm{Na_2S + 4H_2O_2 \rightarrow Na_2SO_4 + 4H_2O}\)", r"\(\mathrm{Mn^{2+} + 2H_2O_2 \rightarrow MnO_2 + 2H_2O}\)",
       r"\(\mathrm{2Fe^{2+} + 2H^+ + H_2O_2 \rightarrow 2Fe^{3+} + 2H_2O}\)", r"\(\mathrm{2NaOCl + H_2O_2 \rightarrow 2\,NaCl + H_2O + O_2}\)"),
  ["D"],
  p(r"\(\mathrm{H_2O_2}\) acts an reducing agent in the following reaction.",
    r"\(\mathrm{NaOCl + H_2O_2 \longrightarrow 2NaCl + H_2O + O_2}\)"))

q(41, "Surface Chemistry",
  p("Adding surfactants in non polar solvent, the micelles structure will look like",
    img(41, 5, (170, 685, 1030, 985), "a surfactant drawn as a wavy non-polar tail with a polar head; four micelle pictures in a non polar solvent: (a) tails pointing outward from a central cluster of polar heads, (b) polar heads outward with tails inside, (c) two layered rows of molecules, (d) one layer of molecules with heads aligned")),
  opts("d", "c", "b", "a"),
  ["D"],
  p("When surfactant added in non polar solvent following micelles structure is obtained.",
    img(41, 5, (170, 1100, 345, 1270), "micelle in a non polar solvent: polar heads gathered at the centre and non-polar tails pointing outward")))

at(6)

q(42, "General Principles and Processes of Isolation of Elements",
  p("The methods NOT involved in concentration of ore are",
    "A. Liquation", "B. Leaching", "C. Electrolysis", "D. Hydraulic washing", "E. Froth floatation",
    "Choose the correct answer from the options given below:"),
  opts("B, D and E only", "C, D and E only", "A and C only", "B, D and C only"),
  ["C"],
  p("Concentration processes", "(B) Leaching", "(D) Hydraulic washing", "(E) Froth floatation method"))

q(43, "Chemistry in Everyday Life",
  p("Which of the following artificial sweeteners has the highest sweetness value in comparison to cane sugar?"),
  opts("Alitame", "Saccharin", "Aspartame", "Sucralose"),
  ["A"],
  p("Alitame has highest sweetness value in comparison to cane sugar.",
    img(43, 6, (170, 705, 925, 1360), "table of artificial sweeteners with structures and sweetness value relative to cane sugar: Aspartame 100, Saccharin 550, Sucralose 600, Alitame 2000")))

at(7)

q(44, "Chemical Bonding and Molecular Structure",
  p("Match List I with List II",
    "<strong>List I</strong>", r"A. \(\mathrm{XeF_4}\)", r"B. \(\mathrm{SF_4}\)", r"C. \(\mathrm{NH_4^+}\)", r"D. \(\mathrm{BrF_3}\)",
    "<strong>List II</strong>", "I. See-saw", "II. Square planar", "III. Bent T-shaped", "IV. Tetrahedral",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-I, C-II, D-III", "A-II, B-I, C-III, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-II, D-I"),
  ["C"],
  p(r"(A) \(\mathrm{XeF_4}\) – Square Planar", r"(B) \(\mathrm{SF_4}\) – See saw", r"(C) \(\mathrm{NH_4^+}\) – Tetrahedral", r"(D) \(\mathrm{BrF_3}\) – Bent-T-shaped",
    img(44, 7, (170, 395, 740, 870), "structures: XeF4 square planar with two lone pairs, SF4 see-saw with one lone pair, NH4+ tetrahedral, BrF3 T-shaped with two lone pairs")))

q(45, "Biomolecules",
  p("A protein 'X' with molecular weight of 710,000 u, on hydrolysis gives amino acids. One of these amino acid is"),
  opts(img(45, 7, (190, 960, 465, 1075), "CH3-C(CH3)(NH2)-CH2-CH2-COOH"),
       img(45, 7, (630, 945, 895, 1080), "CH3-CH(CH3)-CH2-CH(NH2)-COOH (leucine)"),
       img(45, 7, (190, 1105, 500, 1190), "NH2-CH2-CH(CH3)-CH2-CH2-COOH"),
       img(45, 7, (630, 1075, 880, 1185), "CH3-CH(CH3)-CH(NH2)-CH2-COOH")),
  ["B"],
  p(r"All proteins are polymers of \(\alpha\)-amino acids"))

at(8)

q(46, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match items of column I and II", "Match List I with List II",
    img(46, 8, (175, 185, 815, 490), "table: List I (A) H2O/CH2Cl2, (B) 1-tetralone / 4-nitrophenol, (C) Kerosene/Naphthalene, (D) C6H12O6/NaCl; List II (I) Crystallization, (II) Differential solvent extraction, (III) Column chromatography, (IV) Fractional Distillation")),
  opts("A-(iii), B-(iv), C-(ii), D-(i)", "A-(i), B-(iii), C-(ii), D-(iv)", "A-(ii), B-(iv), C-(i), D-(iii)", "A-(ii), B-(iii), C-(iv), D-(i)"),
  ["D"],
  p(r"(A) \(\mathrm{CH_2Cl_2}\) and \(\mathrm{H_2O}\) do not mix & form two separate layer so they can be separated by Differential solvent extraction.",
    "(B) Column chromatography.",
    "(C) Fractional Distillation, kerosene and naphthalene are different types of hydrocarbons that have different boiling points.",
    r"(D) Crystallization, \(\mathrm{C_6H_{12}O_6}\) and NaCl are different compounds with different chemical and physical properties. As a result they can be separated from each other by crystallization."))

q(47, "Coordination Compounds",
  p(r"Cobalt chloride when dissolved in water forms pink colored complex X which has octahedral geometry. This solution on treating with conc. HCl forms deep blue complex, Y which has a Z geometry. X, Y and Z, respectively, are"),
  opts(r"X = \(\mathrm{[Co(H_2O)_4Cl_2]^+}\), Y = \(\mathrm{[CoCl_4]^{2-}}\), Z = Tetrahedral",
       r"X = \(\mathrm{[Co(H_2O)_6]^{2+}}\), Y = \(\mathrm{[CoCl_6]^{3-}}\), Z = Octahedral",
       r"X = \(\mathrm{[Co(H_2O)_6]^{2+}}\), Y = \(\mathrm{[CoCl_4]^{2-}}\), Z = Tetrahedral",
       r"X = \(\mathrm{[Co(H_2O)_6]^{3+}}\), Y = \(\mathrm{[CoCl_6]^{3-}}\), Z = Octahedral"),
  ["C"],
  p(r"\(\mathrm{CoCl_2 + H_2O \longrightarrow [Co(H_2O)_6]^{2+} \xrightarrow{conc.\ HCl} [CoCl_4]^{2-}}\)",
    r"\(\mathrm{[Co(H_2O)_6]^{2+}}\): pink colour, octahedral, 'X'",
    r"\(\mathrm{[CoCl_4]^{2-}}\): deep blue, tetrahedral (Z), 'Y'",
    r"Hence X = \(\mathrm{[Co(H_2O)_6]^{2+}}\), Y = \(\mathrm{[CoCl_4]^{2-}}\), Z = Tetrahedral"))

at(9)

q(48, "Haloalkanes and Haloarenes",
  p("The correct order of melting points of dichlorobenzene is"),
  opts(img(48, 9, (165, 150, 490, 290), "meta-dichlorobenzene > para-dichlorobenzene > ortho-dichlorobenzene"),
       img(48, 9, (625, 150, 910, 290), "ortho-dichlorobenzene > meta-dichlorobenzene > para-dichlorobenzene"),
       img(48, 9, (165, 290, 490, 415), "para-dichlorobenzene > meta-dichlorobenzene > ortho-dichlorobenzene"),
       img(48, 9, (625, 290, 910, 415), "para-dichlorobenzene > ortho-dichlorobenzene > meta-dichlorobenzene")),
  ["D"],
  p("Boiling points of isomeric dihalobenzenes are very nearly the same.",
    "However, the para-isomers are high melting as compared to their ortho and meta-isomers. It is due to symmetry of para-isomers that fits in crystal lattice better as compared to ortho- and meta-isomers.",
    img(48, 9, (385, 555, 805, 745), "table of ortho, meta and para dichlorobenzene: b.p./K 453, 446, 448; m.p./K 256, 249, 323"),
    "Bromo, iodo and polychloro derivatives of hydrocarbons are heavier than water. The density increases with increase in number of carbon atoms, halogen atoms and atomic mass of the halogen atoms."))

q(49, "Classification of Elements and Periodicity in Properties",
  p("The correct increasing order of the ionic radii is"),
  opts(r"\(\mathrm{Ca^{2+} \lt K^+ \lt Cl^- \lt S^{2-}}\)", r"\(\mathrm{S^{2-} \lt Cl^- \lt Ca^{2+} \lt K^+}\)",
       r"\(\mathrm{K^+ \lt S^{2-} \lt Ca^{2+} \lt Cl^-}\)", r"\(\mathrm{Cl^- \lt Ca^{2+} \lt K^+ \lt S^{2-}}\)"),
  ["A"],
  p("The correct increasing order of size is", r"\(\mathrm{Ca^{2+} \lt K^+ \lt Cl^- \lt S^{2-}}\)"))

q(50, "The d- and f-Block Elements",
  p("The correct order of basicity of oxides of vanadium is"),
  opts(r"\(\mathrm{V_2O_3 \gt V_2O_5 \gt V_2O_4}\)", r"\(\mathrm{V_2O_4 \gt V_2O_3 \gt V_2O_5}\)",
       r"\(\mathrm{V_2O_3 \gt V_2O_4 \gt V_2O_5}\)", r"\(\mathrm{V_2O_5 \gt V_2O_4 \gt V_2O_3}\)"),
  ["C"],
  p(r"Basic strength of oxides \(\propto \frac{1}{\text{O.N.}}\) of element",
    r"oxide: \(\mathrm{V_2O_3}\), \(\mathrm{V_2O_4}\), \(\mathrm{V_2O_5}\)",
    "O.N.: +3, +4, +5",
    r"Basic strength: \(\mathrm{V_2O_5}\) (Acidic) &lt; \(\mathrm{V_2O_4}\) (Amphoteric) &lt; \(\mathrm{V_2O_3}\) (less basic)"))

at(10)

q(51, "Equilibrium",
  p(r"For reaction : \(\mathrm{SO_2(g) + \frac{1}{2}O_2(g) \rightleftharpoons SO_3(g)}\)",
    r"\(K_p = 2 \times 10^{12}\) at 27°C and 1 atm pressure. The \(K_c\) for the same reaction is ____________ \(\times 10^{13}\). (Nearest integer)",
    r"(Given R = 0.082 L atm \(\mathrm{K^{-1}\ mol^{-1}}\))"),
  [], {"value": 1, "tolerance": 0},
  None)

q(52, "Chemical Kinetics",
  p(r"For reaction : \(\mathrm{SO_2(g) + \frac{1}{2}O_2(g) \rightleftharpoons SO_3(g)}\)",
    r"The rate constants of the above reaction at 200 K and 300 K are 0.03 \(\mathrm{min^{-1}}\) and 0.05 \(\mathrm{min^{-1}}\) respectively. The activation energy for the reaction is ____________ J (Nearest integer)",
    r"(Given : ln 10 = 2.3", r"R = 8.3 J \(\mathrm{K^{-1}\ mol^{-1}}\)", "log 5 = 0.70", "log 3 = 0.48", "log 2 = 0.30)"),
  [], {"value": 2520, "tolerance": 0},
  p(r"\(\log\left(\frac{K_2}{K_1}\right) = \frac{E_a}{2.303R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\)",
    r"\(\log\left(\frac{0.05}{0.03}\right) = \frac{E_a}{2.303 \times 8.3}\left[\frac{1}{200} - \frac{1}{300}\right]\)",
    r"\(0.22 = \frac{E_a}{2.303 \times 8.3}\left[\frac{100}{300 \times 200}\right]\)",
    r"\(E_a = 0.22 \times 2.303 \times 8.3 \times 300 \times 2\) J",
    r"\(E_a = 2519.88\) J", r"\(E_a = 2520\) J"),
  note="The question refers to 'the above reaction', i.e. the reaction of the previous question (Q51); that reaction is copied in at the start of this question.")

q(53, "The p-Block Elements",
  p("The oxidation state of phosphorus in hypophosphoric acid is + ____________."),
  [], {"value": 4, "tolerance": 0},
  p(r"Hypophosphoric acid — \(\mathrm{H_4P_2O_6}\)",
    img(53, 10, (235, 1050, 390, 1130), "structure of hypophosphoric acid: (HO)2P(=O)-P(=O)(OH)2"),
    r"\(4 \times 1 + 2 \times x + 6 \times (-2) = 0\)",
    r"\(\therefore x = +4\)"))

q(54, "States of Matter",
  p(r"The total pressure of a mixture of non-reacting X (0.6 g) and Y (0.45 g) in a vessel is 740 mm of Hg. The partial pressure of the gas X is ____________ mm of Hg.",
    "(Nearest Integer)", r"(Given : mole mass X = 20 and Y = 45 g \(\mathrm{mol^{-1}}\))"),
  [], {"value": 555, "tolerance": 0},
  p(r"Number of moles of gas X = \(\frac{0.6}{20} = 0.03\)",
    r"Number of moles of gas Y = \(\frac{0.45}{45} = 0.01\)",
    "Total number of moles = 0.03 + 0.01 = 0.04 mole",
    "Partial pressure of gas X = Mole fraction × Total pressure",
    r"\(= \frac{0.03}{0.04} \times 740 = 555\)"))

at(11)

q(55, "Solutions",
  p(r"At 27°C, a solution containing 2.5 g of solute in 250.0 mL of solution exerts and osmotic pressure of 400 Pa. The molar mass of the solute is ____________ g \(\mathrm{mol^{-1}}\)",
    "(Nearest Integer)", r"(Given : R = 0.083 L bar \(\mathrm{K^{-1}\ mol^{-1}}\))"),
  [], {"value": 62250, "tolerance": 0},
  p(r"\(\pi = CRT\)",
    r"\(\frac{400 \times 10^{-5}}{(1.01325)} = \left[\frac{2.5 \times 1000}{M_{solute} \times 250}\right] 0.083 \times 300\)",
    r"\(400 \times 10^{-5} = \frac{10}{M_{solute}} \times 0.083 \times 300\)",
    r"\(M_{solute} = \frac{10 \times 0.083 \times 300}{400} \times 10^5\)",
    r"\(= \left[\frac{10 \times 0.083 \times 3}{4}\right] \times 10^5\)",
    "= 62250 gram/mole"))

q(56, "Some Basic Concepts of Chemistry",
  p(r"On complete combustion. 0.492 g of an organic compound gave 0.792 g of \(\mathrm{CO_2}\). The % of carbon in the organic compound is ____________ g \(\mathrm{mol^{-1}}\)",
    "(Nearest integer)"),
  [], {"value": 44, "tolerance": 0},
  p(r"44 gm of \(\mathrm{CO_2}\) contains 12 g carbon",
    r"0.792 gm of \(\mathrm{CO_2}\) contains \(\frac{0.792 \times 12}{44}\) g of carbon",
    r"% of carbon = \(\frac{0.216}{0.492} \times 100\)",
    r"= 43.9% \(\simeq\) 44%"))

q(57, "Some Basic Concepts of Chemistry",
  p(r"Zinc reacts with hydrochloric acid to give hydrogen and zinc chloride. The volume of hydrogen gas produced at STP from the reaction of 11.5 g of zinc with excess HCl is ____________ L",
    "(Nearest integer)", r"(Given: Molar mass of Zn is 65.4 g \(\mathrm{mol^{-1}}\) and Molar volume of \(\mathrm{H_2}\) at STP = 22.7 L)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{Zn + 2HCl \longrightarrow ZnCl_2 + H_2}\).",
    r"No. of moles of Zn = \(\frac{11.5}{65.4}\) = No. of moles of \(\mathrm{H_2}\)",
    r"No. of \(\mathrm{H_2}\) liberated = 0.176 × 22.7 L",
    r"= 3.99 L \(\approx\) 4 L"))

at(12)

q(58, "Electrochemistry",
  p(r"The logarithm of equilibrium constant for the reaction \(\mathrm{Pd^{2+} + 4Cl^- \rightleftharpoons PdCl_4^{2-}}\) is ____________ (Nearest integer)",
    r"Given : \(\frac{2.303RT}{F} = 0.06\) V",
    r"\(\mathrm{Pd^{2+}_{(aq)} + 2e^- \rightleftharpoons Pd(s)}\)  \(E^\circ = 0.83\) V",
    r"\(\mathrm{PdCl_4^{2-}(aq) + 2e^- \rightleftharpoons Pd(s) + 4Cl^-(aq)}\)  \(E^\circ = 0.65\) V"),
  [], {"value": 6, "tolerance": 0},
  p(r"Given reaction \(\mathrm{Pd^{2+} + 4Cl^- \rightleftharpoons [PdCl_4]^{2-}}\)",
    r"\(E^\circ_{cell} = E^\circ_{Pd^{2+}|Pd} - E^\circ_{(PdCl_4)^{2-}|Pd}\)",
    r"= 0.83 – 0.65", "= 0.18",
    r"\(E^\circ_{cell} = \frac{0.06}{2}\log K_{eq}\)",
    r"\(0.18 = \frac{0.06}{2}\log K_{eq}\)",
    r"\(\log K_{eq} = 6\)"))

q(59, "Amines",
  p("How many of the transformations given below would result in aromatic amines?",
    img(59, 12, (165, 925, 515, 1320), "(1) benzamide C6H5-CO-NH2 with Br2 + NaOH; (2) potassium phthalimide with chlorobenzene; (3) nitrobenzene with H2, Pd/C; (4) acetanilide C6H5-NHCOCH3 with dil. H2SO4, heat")),
  [], {"value": 3, "tolerance": 0},
  p(img(59, 13, (160, 120, 1000, 540), "(1) benzamide with Br2 + NaOH gives aniline (Hoffmann bromamide reaction); (2) potassium phthalimide with chlorobenzene: no reaction (aryl halides do not give Gabriel phthalimide reaction); (3) nitrobenzene with H2, Pd/C gives aniline (reduction); (4) acetanilide with dil. H2SO4, heat gives aniline (hydrolysis)")))

at(13)

q(60, "Thermodynamics",
  p(r"The enthalpy change for the conversion of \(\frac{1}{2}\mathrm{Cl_2(g)}\) to \(\mathrm{Cl^-(aq)}\) is (–)____________ \(\mathrm{kJ\ mol^{-1}}\) (Nearest Integer)",
    r"Given : \(\Delta_{dis}H^\ominus_{Cl_2(g)} = 240\) kJ \(\mathrm{mol^{-1}}\), \(\Delta_{eg}H^\ominus_{Cl(g)} = -350\) kJ \(\mathrm{mol^{-1}}\),",
    r"\(\Delta_{hyd}H^\ominus_{Cl^-(g)} = -380\) kJ \(\mathrm{mol^{-1}}\)"),
  [], {"value": 610, "tolerance": 0},
  p(img(60, 13, (170, 800, 560, 935), "cycle: 1/2 Cl2(g) goes to Cl-(aq) directly; also 1/2 Cl2(g) goes to Cl(g) by 1/2 B.E., Cl(g) goes to Cl-(g) by the electron gain enthalpy, and Cl-(g) goes to Cl-(aq) by the hydration enthalpy"),
    r"\(\Delta H^0_r = \frac{1}{2} \times \text{B.E.} + \Delta H_{eg} + \Delta H_{hyd.}\)",
    r"\(\Delta H^0_r = \frac{1}{2} \times 240 + (-350) + (-380) = -610\) kJ/mole"))

paper.save()
