"""6 Apr 2023 Shift 2, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-06-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Some Basic Concepts of Chemistry",
  p(r"The volume of 0.02 M aqueous HBr required to neutralize 10.0 mL of 0.01 M aqueous \(\mathrm{Ba(OH)_2}\) is",
    "(Assume complete neutralization)"),
  opts("2.5 mL", "5.0 mL", "10.0 mL", "7.5 mL"),
  ["C"],
  p(r"\(\mathrm{Ba(OH)_2 + 2HBr \rightarrow BaBr_2 + 2H_2O}\)",
    r"mmol of \(\mathrm{Ba(OH)_2}\) = 0.1",
    r"required mmol of HBr = 0.2 = 0.02 × \(V_{ml}\)",
    r"\(V_{ml} = 10\)"))

q(62, "Electrochemistry",
  p("The product, which is not obtained during the electrolysis of brine solution is :"),
  opts("HCl", r"\(\mathrm{H_2}\)", "NaOH", r"\(\mathrm{Cl_2}\)"),
  ["A"],
  p(r"\(\mathrm{NaCl \rightarrow Na^+ + Cl^-}\)",
    r"\(\mathrm{H_2O \rightleftharpoons H^+ + OH^-}\)",
    r"At Cathode: \(\mathrm{2H^+ + 2e^- \rightarrow H_2}\)",
    r"At Anode: \(\mathrm{2Cl^- \rightarrow Cl_2 + 2e^-}\)",
    "NaOH will be formed in solution",
    "HCl is not obtained."))

q(63, "Environmental Chemistry",
  p("The group of chemicals used as pesticide is :"),
  opts("Sodium chlorate, DDT, PAN", "Aldrin, Sodium chlorate, Sodium arsinite", "DDT, Aldrin",
       "Dieldrin, Sodium arsinite, Tetrachloroethene"),
  ["C"],
  p("As insect resistance of DDT increased, other organic toxins such as Aldrin and Dieldrin were introduced in the market by pesticide industry."))

q(64, "Alcohols, Phenols and Ethers",
  p("In the following reaction, 'B' is",
    img(64, 2, (180, 1005, 525, 1105), "a dimethyl-substituted cyclohexene ring bearing a side chain CH2CH2CH(OH)C(CH3)3, treated with H3O+ to give B (major)")),
  opts(img(64, 2, (200, 1105, 375, 1242), "a spiro compound: a dimethylcyclohexane ring spiro-fused to a tetrahydrofuran ring that carries a tert-butyl group"),
       img(64, 2, (412, 1125, 550, 1235), "a decalin-type bicyclic ring with a C=C at the ring fusion, a gem-dimethyl group and another methyl group"),
       img(64, 2, (600, 1140, 750, 1225), "a bicyclic ether: a cyclohexene ring fused to a tetrahydropyran ring, with a tert-butyl group next to the oxygen"),
       img(64, 2, (783, 1125, 945, 1230), "a bicyclic compound: a cyclohexene ring fused to a cyclopentane ring that carries a tert-butyl group")),
  ["B"],
  p(img(64, 3, (165, 115, 960, 415), "the alcohol with H+ loses water to give a tertiary-butyl-type carbocation; the ring C=C attacks the cation (ring closure) to give a carbocation, which loses H+ to give a bicyclic alkene with a gem-dimethyl group (product B)")))

at(3)

q(65, "Redox Reactions",
  p("During the reaction of permanganate with thiosulphate, the change in oxidation of manganese occurs by value of 3. Identify which of the below medium will favour the reaction."),
  opts("Both aqueous acidic and neutral", "Both aqueous acidic and faintly alkaline", "aqueous acidic", "aqueous neutral"),
  ["D"],
  p("In neutral or faintly alkaline solution",
    r"\(\mathrm{\overset{+7}{Mn}O_4^- \longrightarrow \overset{+4}{Mn}O_2 + 2H_2O}\)"))

q(66, "The p-Block Elements",
  p("Element not present in Nessler's reagent is"),
  opts("I", "N", "Hg", "K"),
  ["B"],
  p(r"Nessler's reagent \(\Rightarrow\) alkaline solution of \(\mathrm{K_2[HgI_4]}\)"))

q(67, "The d- and f-Block Elements",
  p("Which one of the following elements will remain as liquid inside pure boiling water ?"),
  opts("Br", "Li", "Ga", "Cs"),
  ["C"],
  p(r"Boiling point of Br is 60°C, so it vaporises in boiling water while Ga does not react with boiling water up to 100°C."))

q(68, "Biomolecules",
  p("Match List I with List II",
    "<strong>List I (Natural Amino acid)</strong>", "A. Arginine", "B. Aspartic acid", "C. Asparagine", "D. Alanine",
    "<strong>List II (One Letter Code)</strong>", "I. D", "II. N", "III. A", "IV. R",
    "Choose the correct answer from the options below :"),
  opts("A – I, B – III, C – IV, D – II", "A – III, B – I, C – II, D – IV", "A – IV, B – I, C – III, D – II", "A – IV, B – I, C – II, D – III"),
  ["D"],
  p("Based on facts",
    img(68, 4, (170, 135, 860, 615), "zwitterionic structures of the amino acids with their three-letter and one-letter codes: Alanine Ala A, Aspartic acid Asp D, Arginine Arg R, Asparagine Asn N")))

at(4)

q(69, "Coordination Compounds",
  p("Given below are two statements : one is labelled as \"Assertion A\" and the other is labelled as \"Reason R\"",
    r"<strong>Assertion A :</strong> In the complex \(\mathrm{Ni(CO)_4}\) and \(\mathrm{Fe(CO)_5}\), the metals have zero oxidation state.",
    r"<strong>Reason R :</strong> Low oxidation states are found when a complex has ligands capable of \(\pi\)-donor character in addition to the \(\sigma\)-bonding.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both A and R are correct and R is the correct explanation of A",
       "Both A and R are correct but R is NOT the correct explanation of A",
       "A is not correct but R is correct", "A is correct but R is not correct"),
  ["D"],
  p(r"CO is not a \(\pi\) donor ligand rather it is \(\sigma\) donor and \(\pi\) acceptor ligand."))

q(70, "Aldehydes, Ketones and Carboxylic Acids",
  p("Find out the major product from the following reaction.",
    img(70, 4, (180, 965, 500, 1080), "3-methylcyclohex-2-en-1-one treated with 1) MeMgBr/CuI, 2) nPrI")),
  opts(img(70, 4, (200, 1095, 420, 1225), "cyclohexane with a propyl group and a methyl group on the same carbon, and a gem-dimethyl carbon next to it, no carbonyl"),
       img(70, 4, (715, 1080, 950, 1225), "cyclohexanone with a propyl group on the carbon alpha to C=O and a gem-dimethyl group on the far side of the ring"),
       img(70, 4, (200, 1228, 385, 1375), "cyclohexanone with a propyl group on the alpha carbon next to C=O and a gem-dimethyl group on the adjacent carbon"),
       img(70, 4, (705, 1230, 935, 1385), "3-methylcyclohex-2-en-1-ol with a methyl group and OH on the same carbon")),
  ["C"],
  p(img(70, 5, (170, 176, 900, 300), "3-methylcyclohexenone with MeMgBr, CuI gives the 3,3-dimethyl enolate (resonance forms); the enolate with nPrI gives 2-propyl-3,3-dimethylcyclohexanone")))

at(5)

q(71, "The s-Block Elements",
  p(r"Structures of \(\mathrm{BeCl_2}\) in solid state, vapour phase and at very high temperature respectively are :"),
  opts("Polymeric, Dimeric, Monomeric", "Dimeric, Polymeric, Monomeric", "Polymeric, Monomeric, Dimeric", "Monomeric, Dimeric, Polymeric"),
  ["A"],
  p(r"\(\mathrm{BeCl_2}\) in solid state exists as polymeric structure while in vapour state it exists as dimeric molecule and at high temperature it exists as linear monomer molecule."))

q(72, "Organic Chemistry: Some Basic Principles and Techniques",
  p("From the figure of column chromatography given below, identify incorrect statements.",
    "(A) Compound 'c' is more polar than 'a' and 'b'",
    "(B) Compound 'a' is least polar",
    "(C) Compound 'b' comes out of the column below 'c' and after 'a'",
    "(D) Compound 'a' spends more time in the column",
    "Choose the correct answer from the options given below :",
    img(72, 5, (180, 815, 330, 1110), "a chromatography column with three bands, a at the top, b in the middle and c at the bottom near the outlet")),
  opts("B and D only", "B, C and D only", "A, B and C only", "A, B and D only"),
  ["C"],
  p("More polar compound has more rate of adsorption so polarity is c > b > a."))

at(6)

q(73, "Chemical Kinetics",
  p("Consider the following reaction that goes from A to B in three steps as shown below :",
    "Choose the correct option",
    img(73, 6, (170, 172, 650, 395), "energy against reaction coordinate: from A the curve rises over a small barrier (step I) into a trough, over a much higher barrier (step II) into a second trough, over a third small barrier (step III) and falls to B at lower energy than A")),
  opts("Number of intermediates: 2; Number of activated complexes: 3; Rate determining step: II",
       "Number of intermediates: 3; Number of activated complexes: 2; Rate determining step: II",
       "Number of intermediates: 2; Number of activated complexes: 3; Rate determining step: III",
       "Number of intermediates: 2; Number of activated complexes: 3; Rate determining step: I"),
  ["A"],
  p("No. of intermediate = 2", "No. of Activated Complex = 3", "Rate determining Step = II"))

q(74, "Structure of Atom",
  p(r"If the radius of the first orbit of hydrogen atom is \(a_0\), then de Broglie's wavelength of electron in 3rd orbit is"),
  opts(r"\(3\pi a_0\)", r"\(\frac{\pi a_0}{6}\)", r"\(\frac{\pi a_0}{3}\)", r"\(6\pi a_0\)"),
  ["D"],
  p(r"\(r_3 = 9a_0\)", r"\(2\pi r_3 = 3\lambda_3\)", r"\(2\pi \times 9a_0 = 3\lambda_3\)", r"\(\lambda_3 = 6\pi a_0\)"))

q(75, "Practical Chemistry",
  p(r"Formation of which complex, among the following, is not a confirmatory test of \(\mathrm{Pb^{2+}}\) ions"),
  opts("lead iodide", "lead nitrate", "lead sulphate", "lead chromate"),
  ["B"],
  p("Lead nitrate is soluble salt and colourless."))

q(76, "Coordination Compounds",
  p(r"The IUPAC name of \(\mathrm{K_3[Co(C_2O_4)_3]}\) is :"),
  opts("Potassium tris(oxalato)cobalt(III)", "Potassium tris(oxalato)cobaltate(III)",
       "Potassium trioxalatocobalt(III)", "Potassium trioxalatocobaltate(III)"),
  ["D"],
  p("Theory Based"),
  key="Verified on review (NTA key: option 4)",
  note="The complex anion takes the -ate ending (cobaltate), which rules out options 1 and 3. Option 4 is the name in the NCERT style used for JEE (as in potassium trioxalatoaluminate(III)); the bis/tris form of option 2 is only an alternative style, so the NTA key is kept.")

at(7)

q(77, "Chemistry in Everyday Life",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Morphine is a narcotic analgesic. It helps in relieving pain without producing sleep.",
    "<strong>Statement II :</strong> Morphine and its derivatives are obtained from opium poppy.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Statement I is true and Statement II is false"),
  ["B"],
  p("Morphine is analgesic and narcotic inducing sleep. It is obtained from opium poppy."))

q(78, "Alcohols, Phenols and Ethers",
  p("The strongest acid from the following is :"),
  opts(img(78, 7, (198, 445, 340, 560), "m-methylphenol (3-methylphenol)"),
       img(78, 7, (415, 445, 555, 560), "m-nitrophenol (3-nitrophenol)"),
       img(78, 7, (630, 445, 770, 560), "m-chlorophenol (3-chlorophenol)"),
       img(78, 7, (855, 445, 940, 555), "phenol")),
  ["B"],
  p(r"Strong \(-I\) effect of \(\mathrm{-NO_2}\) group present at meta position increases the stability of phenoxide ion more than \(\mathrm{-Cl}\) and \(\mathrm{-CH_3}\)"))

q(79, "The p-Block Elements",
  p(r"Group-13 elements react with \(\mathrm{O_2}\) in amorphous form to form oxides of type \(\mathrm{M_2O_3}\) (M = element). Which among the following is the most basic oxide ?"),
  opts(r"\(\mathrm{B_2O_3}\)", r"\(\mathrm{Al_2O_3}\)", r"\(\mathrm{Tl_2O_3}\)", r"\(\mathrm{Ga_2O_3}\)"),
  ["C"],
  p(r"Basic character increases in the order \(\mathrm{B_2O_3 \lt Al_2O_3 \lt Ga_2O_3 \lt Tl_2O_3}\) (down the group)."))

q(80, "The s-Block Elements",
  p("Ion having highest hydration enthalpy among the given alkaline earth metal ions is :"),
  opts(r"\(\mathrm{Ba^{2+}}\)", r"\(\mathrm{Sr^{2+}}\)", r"\(\mathrm{Be^{2+}}\)", r"\(\mathrm{Ca^{2+}}\)"),
  ["C"],
  p(r"Hydration enthalpy \(\propto \frac{1}{\text{Size of ion}}\)"))

q(81, "Electrochemistry",
  p("The standard reduction potentials at 298 K for the following half cells are given below :",
    r"\(\mathrm{NO_3^- + 4H^+ + 3e^- \rightarrow NO(g) + 2H_2O}\)  \(E^\ominus = 0.97\) V",
    r"\(\mathrm{V^{2+}(aq) + 2e^- \rightarrow V}\)  \(E^\ominus = -1.19\) V",
    r"\(\mathrm{Fe^{3+}(aq) + 3e^- \rightarrow Fe}\)  \(E^\ominus = -0.04\) V",
    r"\(\mathrm{Ag^+(aq) + e^- \rightarrow Ag(s)}\)  \(E^\ominus = 0.80\) V",
    r"\(\mathrm{Au^{3+}(aq) + 3e^- \rightarrow Au(s)}\)  \(E^\ominus = 1.40\) V",
    r"The number of metal(s) which will be oxidized by \(\mathrm{NO_3^-}\) in aqueous solution is ____________."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{NO_3^-}\) can oxidise V, Fe and Ag."))

at(8)

q(82, "Aldehydes, Ketones and Carboxylic Acids",
  p("Among the following, the number of compounds which will give positive iodoform reaction is ____________",
    "(a) 1-Phenylbutan-2-one", "(b) 2-Methylbutan-2-ol", "(c) 3-Methylbutan-2-ol", "(d) 1-Phenylethanol",
    "(e) 3,3-dimethylbutan-2-one", "(f) 1-Phenylpropan-2-ol"),
  [], {"value": 4, "tolerance": 0},
  p("(c), (d), (e), (f) will give positive iodoform reaction."))

q(83, "Equilibrium",
  p(r"The equilibrium composition for the reaction \(\mathrm{PCl_3 + Cl_2 \rightleftharpoons PCl_5}\) at 298 K is given below :",
    r"\(\mathrm{[PCl_3]_{eq}}\) = 0.2 mol \(\mathrm{L^{-1}}\), \(\mathrm{[Cl_2]_{eq}}\) = 0.1 mol \(\mathrm{L^{-1}}\), \(\mathrm{[PCl_5]_{eq}}\) = 0.40 mol \(\mathrm{L^{-1}}\)",
    r"If 0.2 mol of \(\mathrm{Cl_2}\) is added at the same temperature, the equilibrium concentrations of \(\mathrm{PCl_5}\) is ____________ \(\times 10^{-2}\) mol \(\mathrm{L^{-1}}\)",
    r"Given: \(K_c\) for the reaction at 298 K is 20"),
  [], {"value": 48.6, "tolerance": 0.6},
  p(r"\(\mathrm{PCl_3(g) + Cl_2(g) \rightleftharpoons PCl_5(g)}\)",
    "At equilibrium: 0.2 mol/L, 0.1 mol/L, 0.4 mol/L",
    "New equilibrium: (0.2 − x), (0.3 − x), (0.4 + x)",
    r"\(K_c = \frac{0.4}{0.2 \times 0.1} = \frac{0.4 + x}{(0.2 - x)(0.3 - x)}\)",
    r"\(20 = \frac{0.4 + x}{(0.2 - x)(0.3 - x)}\)",
    r"\(20(0.06 - 0.5x + x^2) = 0.4 + x\)",
    r"\(20x^2 - 11x + 0.8 = 0\)",
    r"\(x = \frac{11 - \sqrt{57}}{40} = 0.086\) (the other root, 0.46, is more than 0.2)",
    r"\(\mathrm{[PCl_5]} = 0.4 + 0.086 = 0.486\ \mathrm{mol\ L^{-1}} \approx 48.6 \times 10^{-2}\ \mathrm{mol\ L^{-1}}\)"),
  key="Verified on review (NTA key: 48)",
  note="The printed working took [PCl3] as 0.1 instead of 0.2 and ended at x = 0.48; this has been corrected. Taking the volume as 1 L, [PCl5] = 0.486 mol/L = 48.6 x 10^-2, so 48 (NTA, truncated) and 49 (rounded) are both accepted.")

q(84, "Solutions",
  p("Consider the following pairs of solution which will be isotonic at the same temperature. The number of pairs of solutions is/are ____________",
    r"(A) 1 M aq. NaCl and 2 M aq. urea",
    r"(B) 1 M aq. \(\mathrm{CaCl_2}\) and 1.5 M aq. KCl",
    r"(C) 1.5 M aq. \(\mathrm{AlCl_3}\) and 2 M aq. \(\mathrm{Na_2SO_4}\)",
    r"(D) 2.5 M aq. KCl and 1 M aq. \(\mathrm{Al_2(SO_4)_3}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"For isotonic solution \(i_1c_1 = i_2c_2\)",
    r"Pair (A): \(i_1c_1 = 2\), \(i_2c_2 = 2\)",
    r"Pair (B): \(i_1c_1 = 3\), \(i_2c_2 = 3\)",
    r"Pair (C): \(i_1c_1 = 6\), \(i_2c_2 = 6\)",
    r"Pair (D): \(i_1c_1 = 5\), \(i_2c_2 = 5\)"),
  note="The printed working shows a table of values (0.2/0.2, 0.2/0.1, 0.5/0.5, 0.8/0.8) that does not match the stated concentrations; the working here is computed from the question data and gives the same answer, 4.")

q(85, "Surface Chemistry",
  p("The number of colloidal systems from the following, which will have 'liquid' as the dispersion medium, is ____________",
    "Gem stones, paints, smoke, cheese, milk, hair cream, insecticide sprays, froth, soap lather"),
  [], {"value": 5, "tolerance": 0},
  p("Paints, milk, hair cream, froth, soap lather have liquid dispersion medium."))

at(9)

q(86, "Chemical Bonding and Molecular Structure",
  p(r"The number of species having a square planar shape from the following is ____________",
    r"\(\mathrm{XeF_4}\), \(\mathrm{SF_4}\), \(\mathrm{SiF_4}\), \(\mathrm{BF_4^-}\), \(\mathrm{BrF_4^-}\), \(\mathrm{[Cu(NH_3)_4]^{2+}}\), \(\mathrm{[FeCl_4]^{2-}}\), \(\mathrm{[PtCl_4]^{2-}}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{XeF_4}\): square planar",
    r"\(\mathrm{[BrF_4]^-}\): square planar",
    r"\(\mathrm{[BF_4]^-}\): tetrahedral",
    r"\(\mathrm{[Cu(NH_3)_4]^{2+}}\): square planar",
    r"\(\mathrm{SiF_4}\): tetrahedral",
    r"\(\mathrm{SF_4}\): see-saw",
    r"\(\mathrm{[FeCl_4]^{2-}}\): tetrahedral",
    r"\(\mathrm{[PtCl_4]^{2-}}\): square planar (\(dsp^2\))"))

q(87, "Thermodynamics",
  p("Consider the following data",
    r"Heat of combustion of \(\mathrm{H_2(g)}\) = \(-241.8\) kJ \(\mathrm{mol^{-1}}\)",
    r"Heat of combustion of C(s) = \(-393.5\) kJ \(\mathrm{mol^{-1}}\)",
    r"Heat of combustion of \(\mathrm{C_2H_5OH(l)}\) = \(-1234.7\) kJ \(\mathrm{mol^{-1}}\)",
    r"The heat of formation of \(\mathrm{C_2H_5OH(l)}\) is (–)____________ kJ \(\mathrm{mol^{-1}}\) (Nearest integer)"),
  [], {"value": 278, "tolerance": 0},
  p(r"\(\mathrm{2C(s) + 3H_2(g) + \frac{1}{2}O_2(g) \longrightarrow C_2H_5OH}\)  \(\Delta H = ?\)",
    r"(i) \(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g)}\)  \(\Delta H_1 = -393.5\) kJ/mol",
    r"(ii) \(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(l)}\)  \(\Delta H_2 = -241.8\) kJ/mol",
    r"(iii) \(\mathrm{C_2H_5OH + 3O_2(g) \longrightarrow 2CO_2(g) + 3H_2O}\)  \(\Delta H = -1234.7\) kJ/mol",
    "Target eq. = 2 × eq. (i) + 3 × eq. (ii) − eq. (iii)",
    r"= 2(−393.5) + 3(−241.8) − (−1234.7)",
    "= −277.9 ≈ −278 kJ/mol"),
  note="The printed working ends with '= 278 kJ/Mole'; the sign is negative (the question asks for (–)____), so the working is written as -277.9 ≈ -278.")

at(10)

q(88, "Amines",
  p(r"Number of isomeric aromatic amines with molecular formula \(\mathrm{C_8H_{11}N}\), which can be synthesized by Gabriel Phthalimide synthesis is ____________"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{C_8H_{11}N}\), DU = 4, aromatic.",
    "Formed by Gabriel phthalimide = only primary aliphatic amines.",
    img(88, 10, (170, 500, 960, 680), "five primary amines: the ortho, meta and para methylbenzylamines (CH2NH2 and CH3 on the ring), 2-phenylethylamine C6H5CH2CH2NH2, and 1-phenylethylamine C6H5CH(NH2)CH3 (R+S)")),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 6)",
  note="Check how the official answer counts enantiomers. Gabriel synthesis needs NH2 on an sp3 carbon: o-, m-, p-methylbenzylamine, 2-phenylethylamine and 1-phenylethylamine give 5 structures (NTA's 5); counting the R and S forms of 1-phenylethylamine separately gives 6 (Resonance). Best answer: 5, the NTA key; switch to 6 only if the final NTA key says 6.")

q(89, "The Solid State",
  p("Number of crystal systems from the following where body centred unit cell can be found, is ____________",
    "Cubic, tetragonal, orthorhombic, hexagonal, Rhombohedral, monoclinic, triclinic"),
  [], {"value": 3, "tolerance": 0},
  p("Cubic, Tetragonal and Orthorhombic crystal systems have body centred unit cell."))

q(90, "The Solid State",
  p("In an ice crystal, each water molecule is hydrogen bonded to ____________ neighbouring molecules."),
  [], {"value": 4, "tolerance": 0},
  p("Theory based"))

paper.save()
