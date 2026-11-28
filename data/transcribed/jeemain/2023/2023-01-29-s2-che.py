"""29 Jan 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-29-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Chemistry in Everyday Life",
  p("A doctor prescribed the drug Equanil to a patient. The patient was likely to have symptoms of which disease?"),
  opts("Anxiety and stress", "Hyperacidity", "Depression and hypertension", "Stomach ulcers"),
  ["C"],
  p("Equanil is a tranquilizer and it is used to treat depression and hypertension."))

q(32, "Amines",
  p(r"Reaction of propanamide with \(\mathrm{Br_2/KOH(aq)}\) produces:"),
  opts("Propanenitrile", "Ethylamine", "Propylamine", "Ethylnitrile"),
  ["B"],
  p(img(32, 2, (170, 455, 530, 575), "propanamide CH3CH2CONH2 with Br2/KOH gives ethanamine CH3CH2NH2"),
    "Ethanamine. Hoffmann degradation reaction."))

q(33, "Thermodynamics",
  p("Which of the following relations are correct?",
    r"(A) \(\Delta U = q + p\Delta V\)", r"(B) \(\Delta G = \Delta H - T\Delta S\)",
    r"(C) \(\Delta S = \frac{q_{rev}}{T}\)", r"(D) \(\Delta H = \Delta U - \Delta nRT\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("B and D only", "B and C only", "A and B only", "C and D only"),
  ["B"],
  p(r"(A) \(\Delta U = q + w\), so \(\Delta U = q - P\Delta V\)",
    r"(B) \(\Delta G = \Delta H - T\Delta S\)",
    r"(C) \(\Delta S = \frac{q_{rev}}{T}\)",
    r"(D) \(\Delta H = \Delta U + \Delta n_g RT\)",
    "So the correct options are B and C only."))

q(34, "Solutions",
  p("Match List I and List II",
    "<strong>List-I</strong>", r"(A) Van't Hoff factor (i)", r"(B) \(K_f\)", "(C) Solutions with same osmotic pressure", "(D) Azeotropes",
    "<strong>List-II</strong>", "(I) Cryoscopic constant", "(II) Isotonic solutions",
    r"(III) \(\frac{\text{Normal molar mass}}{\text{Abnormal molar mass}}\)", "(IV) Solutions with same composition of vapour above it",
    "Choose the correct answer from the options given below:"),
  opts("(A)–III, (B)–II, (C)–I, (D)–IV", "(A)–I, (B)–III, (C)–II, (D)–IV",
       "(A)–III, (B)–I, (C)–II, (D)–IV", "(A)–III, (B)–I, (C)–IV, (D)–II"),
  ["C"],
  p(r"(A) Van't Hoff factor (i) \(\Rightarrow \frac{\text{Normal molar mass}}{\text{Abnormal molar mass}}\)",
    r"(B) \(K_f \Rightarrow\) Cryoscopic constant.",
    r"(C) Solutions with same osmotic pressure \(\Rightarrow\) Isotonic solution.",
    r"(D) Azeotropes \(\Rightarrow\) Solutions with same composition of vapour above it."))

at(3)

q(35, "Hydrogen",
  p("Given below are two statements:",
    "<strong>Statement-I :</strong> Nickel is being used as the catalyst for producing syn gas and edible fats.",
    "<strong>Statement-II :</strong> Silicon forms both electron rich and electron deficient hydrides.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement-I is correct but statement-II is incorrect", "Statement-I is incorrect but statement-II is correct",
       "Both the statements-I and II are correct", "Both the statements-I and II are incorrect"),
  ["A"],
  p(r"\(\mathrm{CH_4(g) + H_2O(g) \xrightarrow[Ni]{1270\ K} CO(g) + 3H_2(g)}\)",
    "Hydrogenation of vegetable oils using Ni catalyst gives edible fats.",
    r"\(\mathrm{C(s) + H_2O(g) \xrightarrow{1270\ K} CO(g) + H_2(g)}\) (coal gasification)"))

q(36, "Aldehydes, Ketones and Carboxylic Acids",
  p("Find out the major products from the following reaction sequence.",
    img(36, 3, (165, 685, 720, 800), "4-chloroacetophenone with 1. NaCN, 2. EtOH, H3O+ gives A; A with MeMgBr (excess), H3O+ gives B")),
  opts(img(36, 3, (198, 805, 760, 925), "A = 4-ClC6H4-C(OH)(CH3)-CN; B = 4-ClC6H4-C(OH)(CH3)-C(CH3)2-NH2"),
       img(36, 3, (198, 925, 1010, 1095), "A = 4-ClC6H4-C(OH)(CH3)-NC; B = a ring-substituted CH(OH)CH3 diol compound, Me-CH(OH)-C6H4-C(CH3)(OH)-CH(OH)-CH3"),
       img(36, 3, (198, 1100, 1010, 1225), "A = 4-ClC6H4-C(OH)(CH3)-CO2H; B = 4-ClC6H4-C(OH)(CH3)-C(OH)(CH3)2"),
       img(36, 3, (198, 1225, 1010, 1345), "A = 4-ClC6H4-C(OH)(CH3)-CO2Et; B = 4-ClC6H4-C(OH)(CH3)-C(OH)(CH3)2")),
  ["D"],
  p(img(36, 4, (165, 135, 780, 465), "4-chloroacetophenone with NaCN gives the cyanohydrin; H3O+ gives the hydroxy acid; esterification gives the ethyl ester; MeMgBr gives the diol 4-ClC6H4-C(OH)(CH3)-C(OH)(CH3)2")),
  note="The question prints the reagent as 'ErOH'; read as EtOH (the ester formed is the ethyl ester).")

at(4)

q(37, "The d- and f-Block Elements",
  p("The set of correct statements is:",
    "(i) Manganese exhibits +7 oxidation state in its oxide.",
    "(ii) Ruthenium and Osmium exhibit +8 oxidation in their oxides.",
    "(iii) Sc shows +4 oxidation state which is oxidizing in nature.",
    "(iv) Cr shows oxidising nature in +6 oxidation state."),
  opts("(ii), (iii) and (iv)", "(ii) and (iii)", "(i) and (iii)", "(i), (ii) and (iv)"),
  ["D"],
  p(r"\(_{21}\mathrm{Sc} = 3d^1 4s^2\) can show maximum +3 oxidation state; it does not show +4 oxidation state."))

q(38, "Some Basic Concepts of Chemistry",
  p("When a hydrocarbon A undergoes combustion in the presence of air, it requires 9.5 equivalents of oxygen and produces 3 equivalents of water. What is the molecular formula of A?"),
  opts(r"\(\mathrm{C_9H_6}\)", r"\(\mathrm{C_6H_6}\)", r"\(\mathrm{C_8H_6}\)", r"\(\mathrm{C_9H_9}\)"),
  ["C"],
  p(r"\(\mathrm{C_xH_y + \left(x + \frac{y}{4}\right)O_2 \longrightarrow xCO_2 + \frac{y}{2}H_2O}\)",
    r"No. of equivalents of \(\mathrm{O_2}\) = No. of equivalents of \(\mathrm{H_2O}\)",
    r"No. of equivalents of \(\mathrm{H_2O} = \frac{y}{2} = 3\), so \(y = 6\)",
    r"No. of equivalents of \(\mathrm{O_2} = x + \frac{y}{4} = 9.5\)",
    r"\(x + \frac{6}{4} = 9.5\)", r"\(x = 9.5 - 1.5 = 8\)",
    r"\(\mathrm{C_xH_y = C_8H_6}\)"))

at(5)

q(39, "Biomolecules",
  p("Following tetrapeptide can be represented as",
    img(39, 5, (170, 165, 680, 428), "tetrapeptide H2N-CH(CH2Ph)-CO-NH-CH(CH2CH(CH3)2)-CO-NH-CH(CH2COOH)-CO-NH-CH(CH2-C6H4-OH)-COOH, with the stereocentres drawn with wedges and hashes"),
    "(F, L, D, Y, I, Q, P are one letter codes for amino acids)"),
  opts("YQLF", "FLDY", "FIQY", "PLDY"),
  ["B"],
  p("Amino acid chain or peptide chain is often named starting from N terminal ending towards C-Terminal. So FLDY is best combination."),
  note="The question prints 'D. Y, I, Q. P' in the list of codes; the separators are taken as commas.")

q(40, "Coordination Compounds",
  p(r"Correct order of spin only magnetic moment of the following complex ions is: (Given At.no. Fe: 26, Co: 27)"),
  opts(r"\(\mathrm{[FeF_6]^{3-} \gt [Co(C_2O_4)_3]^{3-} \gt [CoF_6]^{3-}}\)", r"\(\mathrm{[Co(C_2O_4)_3]^{3-} \gt [CoF_6]^{3-} \gt [FeF_6]^{3-}}\)",
       r"\(\mathrm{[FeF_6]^{3-} \gt [CoF_6]^{3-} \gt [Co(C_2O_4)_3]^{3-}}\)", r"\(\mathrm{[CoF_6]^{3-} \gt [FeF_6]^{3-} \gt [Co(C_2O_4)_3]^{3-}}\)"),
  ["C"],
  p(r"\(\mathrm{[FeF_6]^{3-}}\): \(\mathrm{Fe^{3+}}\), \(3d^5\), \(t_{2g}^{1,1,1}e_g^{1,1}\), unpaired electrons = 5, \(\mu = \sqrt{n(n+2)} = \sqrt{35}\) BM",
    r"\(\mathrm{[CoF_6]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,1,1}e_g^{1,1}\), unpaired electrons = 4, \(\mu = \sqrt{24}\) BM",
    r"\(\mathrm{[Co(C_2O_4)_3]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,2,2}e_g^{0,0}\), unpaired electrons = 0, \(\mu = 0\) BM"))

q(41, "Polymers",
  p("Match List I with List II",
    "<strong>List I</strong>", "A. Elastomeric polymer", "B. Fibre Polymer", "C. Thermosetting Polymer", "D. Thermoplastic Polymer",
    "<strong>List II</strong>", "I. Urea formaldehyde resin", "II. Polystyrene", "III. Polyester", "IV. Neoprene",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III"),
  ["A"],
  p("Fact based question."))

at(6)

q(42, "The p-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> The decrease in first ionization enthalpy from B to Al is much larger than that from Al to Ga.",
    "<strong>Statement II :</strong> The d orbitals in Ga are completely filled.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both the statements I and II are incorrect", "Statement I is correct but statement II is incorrect",
       "Statement I is incorrect but statement II is correct", "Both the statements I and II are correct"),
  ["D"],
  p("<table><tr><th>Element</th><th>B</th><th>Al</th><th>Ga</th><th>In</th><th>Tl</th></tr>"
    "<tr><td>IE<sub>1</sub> (kJ/mol)</td><td>801</td><td>577</td><td>579</td><td>558</td><td>589</td></tr></table>",
    r"\(\Delta IE_1\) of B and Al is greater than \(\Delta IE_1\) of Al and Ga.",
    "This is due to completely filled d-orbitals in Ga and d-electron have low screening effect to compensate the increase in nuclear charge."))

q(43, "General Principles and Processes of Isolation of Elements",
  p("The major component of which of the following ore is sulphide based mineral?"),
  opts("Calamine", "Malachite", "Sphalerite", "Siderite"),
  ["C"],
  p(r"Calamine – \(\mathrm{ZnCO_3}\)", r"Siderite – \(\mathrm{FeCO_3}\)", r"Sphalerite – ZnS", r"Malachite – \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)"))

q(44, "Surface Chemistry",
  p("Match <strong>List - I</strong> and <strong>List - II</strong>",
    "<strong>List - I</strong>", "A. Osmosis", "B. Reverse osmosis", "C. Electro osmosis", "D. Electrophoresis",
    "<strong>List - II</strong>",
    "I. Solvent molecules pass through semi permeable membrane towards solvent side.",
    "II. Movement of charged colloidal particles under the influence of applied electric potential towards oppositely charged electrodes.",
    "III. Solvent molecules pass through semi permeable membrane towards solution side.",
    "IV. Dispersion medium moves in an electric field.",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-II, D-IV", "A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II"),
  ["D"],
  p("(i) <strong>Electro osmosis:</strong> When movement of colloidal particles is prevented by some suitable means (porous diaphragm or semi permeable membranes), it is observed that the D.M. begins to move in an electric field. This phenomenon is termed electrosmosis.",
    "(ii) Solvent molecules pass through semi-permeable membrane towards solvent side is termed as reverse osmosis.",
    "(iii) When an electric potential is applied across two platinum electrodes dipping in a colloidal solution, the colloidal particles move towards one or the other electrode. The movement of colloidal particles under an applied electric potential is called electrophoresis.",
    "(iv) Solvent molecules pass through semipermeable membrane towards the solution side is termed as osmosis."))

at(7)

q(45, "Haloalkanes and Haloarenes",
  p("The one giving maximum number of isomeric alkenes on dehydrohalogenation reaction is (excluding rearrangement)"),
  opts("2-Bromopentane", "1-Bromo-2-methylbutane", "2-Bromopropane", "2-Bromo-3,3-dimethylpentane"),
  ["A"],
  p("Dehydrohalogenation is molecular emanation reaction.",
    img(45, 7, (165, 335, 640, 650), "2-bromopentane with alc. KOH gives pent-2-ene (cis and trans) and pent-1-ene, 3 products in total; 1-bromo-2-methylbutane gives one alkene, 2-methylbut-1-ene; 2-bromo-3,3-dimethylpentane gives one alkene, 3,3-dimethylpent-1-ene")))

q(46, "The d- and f-Block Elements",
  p(r"A solution of \(\mathrm{CrO_5}\) in amyl alcohol has a ____________ colour."),
  opts("Yellow", "Blue", "Green", "Orange-Red"),
  ["B"],
  p(r"\(\mathrm{CrO_5}\) is more soluble in organic solvent like amyl alcohol and blue coloured organic layer is obtained."),
  note=r"Source prints the formula as C_rO_5 (subscript r); read as CrO5.")

q(47, "Environmental Chemistry",
  p("The concentration of dissolved Oxygen in water for growth of fish should be more than X ppm and Biochemical Oxygen Demand in clean water should be less than Y ppm. X and Y in ppm are, respectively."),
  opts("X = 6, Y = 5", "X = 6, Y = 12", "X = 4, Y = 8", "X = 4, Y = 15"),
  ["A"],
  p("Fact based"))

q(48, "Practical Chemistry",
  p(r"An indicator 'X' is used for studying the effect of variation in concentration of iodide on the rate of reaction of iodide ion with \(\mathrm{H_2O_2}\) at room temp. The indicator 'X' forms blue colored complex with compound 'A' present in the solution. The indicator 'X' and compound 'A' respectively are"),
  opts("Methyl orange and iodine", "Starch and iodine", r"Methyl orange and \(\mathrm{H_2O_2}\)", r"Starch and \(\mathrm{H_2O_2}\)"),
  ["B"],
  p(r"\(\mathrm{2Na_2S_2O_3 + I_2 \xrightarrow{Starch} 2NaI + Na_2S_4O_6}\)."))

at(8)

q(49, "Chemical Bonding and Molecular Structure",
  p(r"According to MO theory the bond orders for \(\mathrm{O_2^{2-}}\), CO and \(\mathrm{NO^+}\) respectively, are"),
  opts("1, 3 and 3", "2, 3 and 3", "1, 2 and 3", "1, 3 and 2"),
  ["A"],
  p(img(49, 8, (170, 285, 1048, 520), "table of molecular orbital configurations and bond orders: CO gives (10-4)/2 = 3, NO+ gives (10-4)/2 = 3, O2 2- gives (10-8)/2 = 1")))

q(50, "Alcohols, Phenols and Ethers",
  p("Find out the major product for the following reaction.",
    img(50, 8, (170, 575, 500, 670), "1-(1-methylcyclopentyl)ethanol with H3O+ gives the major product")),
  opts(img(50, 8, (198, 675, 318, 745), "1-methyl-1-vinylcyclopentane"),
       img(50, 8, (418, 675, 492, 745), "1,2-dimethylcyclohex-1-ene drawn with the double bond to one methyl-bearing carbon, one methyl on the double bond carbon and one on the next carbon"),
       img(50, 8, (632, 675, 702, 745), "1,2-dimethylcyclohexene with the double bond between the two methyl-bearing carbons"),
       img(50, 8, (848, 675, 920, 745), "2-methyl-1-methylenecyclohexane")),
  ["C"],
  p(img(50, 8, (165, 805, 520, 1085), "the carbocation formed by loss of water rearranges by ring expansion to a six-membered ring carbocation, which loses a proton to give the Saytzev alkene, 1,2-dimethylcyclohexene (major product)")))

q(51, "Coordination Compounds",
  p(r"The denticity of the ligand present in the Fehling's reagent is ________."),
  [], {"value": 4, "tolerance": 0},
  None)

q(52, "Some Basic Concepts of Chemistry",
  p(r"The volume of HCl, containing 73 g \(\mathrm{L^{-1}}\), required to completely neutralise NaOH obtained by reacting 0.69 g of metallic sodium with water, is ________ mL. (Nearest Integer) (Given: molar Masses of Na, Cl, O, H, are 23, 35.5, 16 and 1 g \(\mathrm{mol^{-1}}\) respectively)"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\mathrm{2Na + 2H_2O \longrightarrow 2NaOH + H_2}\)",
    "Number of moles of Na = No. of moles of NaOH",
    r"\(n_{\mathrm{NaOH}} = \frac{0.69}{23} = 0.03\)",
    r"\(\mathrm{NaOH + HCl \longrightarrow NaCl + H_2O}\)",
    "Moles of HCl = moles of NaOH",
    r"(Molarity \(\times\) V)<sub>HCl</sub> = Number of moles of NaOH",
    r"\(\left(\frac{73}{36.5 \times 1}\right) \times V = 0.03\)",
    r"\(V = 15 \times 10^{-3}\) L = 15 mL."))

at(9)

q(53, "Some Basic Concepts of Chemistry",
  p(r"Total number of acidic oxides among \(\mathrm{N_2O_3}\), \(\mathrm{NO_2}\), \(\mathrm{N_2O}\), \(\mathrm{Cl_2O_7}\), \(\mathrm{SO_2}\), CO, CaO, \(\mathrm{Na_2O}\) and NO is ________."),
  [], {"value": 4, "tolerance": 0},
  p("<table><tr><th>Acidic oxides</th><th>Basic oxides</th><th>Neutral oxides</th></tr>"
    "<tr><td>N<sub>2</sub>O<sub>3</sub></td><td>Na<sub>2</sub>O</td><td>N<sub>2</sub>O</td></tr>"
    "<tr><td>NO<sub>2</sub></td><td>CaO</td><td>NO</td></tr>"
    "<tr><td>Cl<sub>2</sub>O<sub>7</sub></td><td></td><td></td></tr>"
    "<tr><td>SO<sub>2</sub></td><td></td><td></td></tr></table>"),
  note=r"Source prints Cl2O7 as 'C1207' (digit 1 for l, digit 0 for O); read as Cl2O7. CO is also a neutral oxide, though the source's table omits it.")

q(54, "Electrochemistry",
  p(r"The equilibrium constant for the reaction \(\mathrm{Zn(s) + Sn^{2+}(aq) \rightleftharpoons Zn^{2+}(aq) + Sn(s)}\) is \(1 \times 10^{20}\) at 298 K. The magnitude of standard electrode potential of \(\mathrm{Sn/Sn^{2+}}\) if \(E^\theta_{\mathrm{Zn^{2+}/Zn}} = -0.76\) V is ____________ \(\times 10^{-2}\) V. (Nearest integer).",
    r"Given: \(\frac{2.303RT}{F} = 0.059\) V"),
  [], {"value": 17, "tolerance": 0},
  p(r"\(E^o = \frac{0.059}{2}\log K_{eq}\)",
    r"\(= \frac{0.059}{2}\log 10^{20} = \frac{0.059}{2} \times 20 = 0.59\) V",
    r"\(E^o_{cell} = E^o_{\mathrm{Sn^{2+}/Sn}} - E^o_{\mathrm{Zn^{2+}/Zn}}\)",
    r"\(0.59 = E^o_{\mathrm{Sn^{2+}/Sn}} - (-0.76)\)",
    r"\(E^o_{\mathrm{Sn^{2+}/Sn}} = -0.76 + 0.59 = -0.17\)",
    r"\(E^o_{\mathrm{Sn/Sn^{2+}}} = 0.17 = 17 \times 10^{-2}\)",
    "Ans. = 17"),
  note=r"Source prints Sn2- in the reaction; Sn2+ is meant (the working uses Sn2+/Sn).")

at(10)

q(55, "The s-Block Elements",
  p(r"On heating, \(\mathrm{LiNO_3}\) gives how many compounds among the following? ________",
    r"\(\mathrm{Li_2O}\), \(\mathrm{N_2}\), \(\mathrm{O_2}\), \(\mathrm{LiNO_2}\), \(\mathrm{NO_2}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{4LiNO_3 \longrightarrow 2Li_2O + 4NO_2 + O_2}\)"))

q(56, "The Solid State",
  p(r"A metal M forms hexagonal close-packed structure. The total number of voids in 0.02 mol of it is ______________ \(\times 10^{21}\) (Nearest integer).",
    r"Given \(N_A = 6.02 \times 10^{23}\)"),
  [], {"value": 36, "tolerance": 0},
  p("Given mole of compound = 0.02 mol",
    r"Number of atoms in 0.02 mol = \(0.02 \times 6 \times 10^{23} = 12 \times 10^{21}\)",
    r"Number of octahedral voids = No. of atoms = \(12 \times 10^{21}\)",
    r"Number of tetrahedral voids = 2 \(\times\) No. of atoms = \(2 \times 12 \times 10^{21} = 24 \times 10^{21}\)",
    "Total number of voids = no. of octahedral voids + no. of tetrahedral voids",
    r"Total no. voids in 0.02 mole compound = \(12 \times 10^{21} + 24 \times 10^{21} = 36 \times 10^{21}\)"),
  note=r"Source prints N_A as 6.02 x 1023 (superscript lost); read as 6.02 x 10^23.")

q(57, "Equilibrium",
  p("At 298K",
    r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)  \(K_1 = 4 \times 10^5\)",
    r"\(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}\)  \(K_2 = 1.6 \times 10^{12}\)",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \rightleftharpoons H_2O(g)}\)  \(K_3 = 1.0 \times 10^{-13}\)",
    r"Based on above equilibria, the equilibrium constant of the reaction \(\mathrm{2NH_3(g) + \frac{5}{2}O_2(g) \rightleftharpoons 2NO(g) + 3H_2O(g)}\) is ____________ \(\times 10^{-33}\) (Nearest integer)."),
  [], {"value": 4, "tolerance": 0},
  p("Target equation = eq(2) − eq(1) + 3eq(3)",
    r"\(K = \frac{K_2 \times (K_3)^3}{K_1} = \frac{1.6 \times 10^{12} \times (1 \times 10^{-13})^3}{(4 \times 10^5)}\)",
    r"\(= \frac{16 \times 10^{11} \times 10^{-39}}{(4 \times 10^5)} = 4 \times 10^{-33}\)",
    "Ans. = 4"),
  note="The source prints NTA's answer 4 and leaves its own (RESO.) key blank.")

q(58, "Structure of Atom",
  p(r"Assume that the radius of the first Bohr orbit of hydrogen atom is 0.6 Å. The radius of the third Bohr orbit of \(\mathrm{He^+}\) is ____________ picometer. (Nearest Integer)"),
  [], {"value": 270, "tolerance": 0},
  p(r"\(r_n = r_0\frac{n^2}{z}\)",
    r"\((r_1)_H = r_0\frac{(1)^2}{1} = 0.6\) Å",
    r"\((r_3)_{\mathrm{He^+}} = r_0\frac{(n)^2}{z} = 0.6\left(\frac{3^2}{2}\right) = 0.6 \times \frac{9}{2} = 2.7\) Å = 270 picometer."))

at(11)

q(59, "Some Basic Concepts of Chemistry",
  p(r"When 0.01 mol of an organic compound containing 60% carbon was burnt completely, 4.4 g of \(\mathrm{CO_2}\) was produced. The molar mass of compound is ____________ g \(\mathrm{mol^{-1}}\) (Nearest integer)."),
  [], {"value": 200, "tolerance": 0},
  p("Liebig method",
    r"\(\mathrm{O_2 + C \longrightarrow CO_2}\) (12 g of C gives 44 g of \(\mathrm{CO_2}\))",
    r"4.4 g \(\mathrm{CO_2} \longrightarrow\) 1.2 g C",
    "as 60% by weight",
    r"0.01 mol \(\longrightarrow 1.2 \times \frac{100}{60}\)",
    r"1 mol \(\longrightarrow 1.2 \times \frac{100}{60} \times 100 = 200\)"))

q(60, "Chemical Kinetics",
  p(r"For conversion of compound A\(\rightarrow\)B, the rate constant of the reaction was found to be \(4.6 \times 10^{-5}\) L \(\mathrm{mol^{-1}}\) \(\mathrm{s^{-1}}\). The order of the reaction is ______________."),
  [], {"value": 2, "tolerance": 0},
  p("For nth order reaction",
    r"Units of k = \(\frac{\text{Rate}}{(\text{conc})^n} = \mathrm{mol^{1-n}\ L^{n-1}\ s^{-1}}\)",
    r"For a given reaction the unit of k is \(\mathrm{mol^{-1}\ L\ s^{-1}}\)",
    r"\(\therefore\) Order of the reaction (n) = 2"))

paper.save()
