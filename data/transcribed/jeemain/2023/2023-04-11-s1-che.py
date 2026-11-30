"""11 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "The s-Block Elements",
  p("Match List-I with List-II:",
    "<strong>List-I</strong>", "A. K", "B. KCl", "C. KOH", "D. Li",
    "<strong>List-II</strong>", "I. Thermonuclear reactions", "II. Fertilizer", "III. Sodium potassium pump", "IV. Absorbent of \\(\\mathrm{CO_2}\\)",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-I, C-III, D-II"),
  ["B"],
  p(r"KCl is used in fertilizer; \(\mathrm{CO_2}\) is absorbed in KOH.", "Liquid Li is used in nuclear plants."))

q(62, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(62, 2, (165, 470, 830, 610), "a 2-alkylcyclohexanone (R on the ring carbon next to the C=O) treated with KMnO4 gives A (major product); A treated with (i) NH2NH2, KOH and (ii) H3O+ gives B (major product)"),
    "'A' and 'B' in the above reactions are :"),
  opts(img(62, 2, (165, 633, 790, 712), "option 1: A is the open-chain keto acid R-CO-(CH2)4-CH2-CO2H, with the ketone carbonyl next to R; B is R-(CH2)6-CO2H", level=215),
       img(62, 2, (165, 713, 790, 806), "option 2: A is the open-chain acid R-CH(CO2H)-(CH2)3-CH2-CO2H, with a CO2H on the carbon next to R; B is the corresponding bis-hydrazide R-CH(CONHNH2)-(CH2)3-CONHNH2", level=215),
       img(62, 2, (165, 815, 790, 903), "option 3: A is the open-chain keto aldehyde R-CO-(CH2)4-CHO; B is the straight-chain alkane R-(CH2)6-CH3", level=215),
       img(62, 2, (165, 906, 790, 996), "option 4: A is the open-chain acid-aldehyde R-CH(CO2H)-(CH2)4-CHO; B is R-CH(CO2H)-(CH2)4-CH3", level=215)),
  ["A"],
  None)

q(63, "Chemical Bonding and Molecular Structure",
  p("Match List-I with List-II:",
    "<strong>List-I Species</strong>", r"A. \(\mathrm{H_3O^+}\)", "B. Acetylide anion", r"C. \(\mathrm{NH_4^+}\)", r"D. \(\mathrm{ClO_2^-}\)",
    "<strong>List-II Geometry/ Shape</strong>", "I. Tetrahedral", "II. Linear", "III. Pyramidal", "IV. Bent",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-I, D-IV", "A-III, B-I, C-II, D-IV"),
  ["C"],
  p(img(63, 3, (165, 140, 800, 545), "table of molecule, structure and shape: H3O+ is pyramidal (lone pair on O); acetylide H-C triple bond C(-) is linear; NH4+ is tetrahedral; ClO2(-) is bent (two lone pairs on Cl, one O=Cl and one Cl-O(-) bond)", level=215)))

at(3)

q(64, "Equilibrium",
  p(r"25 mL of silver nitrate solution (1M) is added dropwise to 25 mL of potassium iodide (1.05 M) solution. The ion(s) present in very small quantity in the solution is/are"),
  opts(r"\(\mathrm{Ag^+}\) and \(\mathrm{I^-}\) both", r"\(\mathrm{I^-}\) only", r"\(\mathrm{K^+}\) only", r"\(\mathrm{NO_3^-}\) only"),
  ["A"],
  p(r"\(\mathrm{AgNO_3}\) = 25 millimole", r"KI = 26.25 millimole",
    r"\(\mathrm{AgNO_3 + KI \longrightarrow AgI + KNO_3}\)",
    r"so most of the \(\mathrm{Ag^+ + KNO_3}\) precipitated as AgI (sparingly soluble salt)",
    r"so ion remaining in small quantities are \(\mathrm{Ag^+}\) and \(\mathrm{I^-}\)."))

q(65, "Practical Chemistry",
  p(r"When a solution of mixture having two inorganic salts was treated with freshly prepared ferrous sulphate in acidic medium, a dark brown ring was formed whereas on treatment with neutral \(\mathrm{FeCl_3}\), it gave deep red colour which disappeared on boiling and a brown red ppt was formed. The mixture contains"),
  opts(r"\(\mathrm{C_2O_4^{2-}}\) &amp; \(\mathrm{NO_3^-}\)", r"\(\mathrm{SO_3^{2-}}\) &amp; \(\mathrm{C_2O_4^{2-}}\)",
       r"\(\mathrm{CH_3COO^-}\) &amp; \(\mathrm{NO_3^-}\)", r"\(\mathrm{SO_3^{2-}}\) &amp; \(\mathrm{CH_3COO^-}\)"),
  ["C"],
  p(r"\(\mathrm{CH_3COO^-}\) gives deep red colour with \(\mathrm{FeCl_3}\). \(\mathrm{NO_3^-}\) ion gives brown ring test with \(\mathrm{FeSO_4}\)."))

q(66, "Coordination Compounds",
  p("The complex that dissolves in water is"),
  opts(r"\(\mathrm{[Fe_3(OH)_2(OAc)_6]Cl}\)", r"\(\mathrm{K_3[Co(NO_2)_6]}\)", r"\(\mathrm{(NH_4)_3[As(Mo_3O_{10})_4]}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)"),
  ["A"],
  p("Factual."))

q(67, "Coordination Compounds",
  p("The set which does not have ambidentate ligand(s) is"),
  opts(r"\(\mathrm{EDTA^{4-}}\), \(\mathrm{NCS^-}\), \(\mathrm{C_2O_4^{2-}}\)", r"\(\mathrm{C_2O_4^{2-}}\), \(\mathrm{NO_2^-}\), \(\mathrm{NCS^-}\)",
       r"\(\mathrm{NO_2^-}\), \(\mathrm{C_2O_4^{2-}}\), \(\mathrm{EDTA^{4-}}\)", r"\(\mathrm{C_2O_4^{2-}}\), ethylene diammine, \(\mathrm{H_2O}\)"),
  ["D"],
  p(r"\(\mathrm{NCS^-}\), \(\mathrm{NO_2^-}\) are ambidentate ligand."))

at(4)

q(68, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Thin layer chromatography of a mixture shows the following observation:",
    img(68, 4, (170, 162, 300, 290), "a TLC plate with the baseline near the bottom; spot B is just above the baseline (lowest), spot C is higher up, and spot A is the highest, at about the same height as C but further left", level=215),
    "The correct order of elution in the silica gel column chromatography is"),
  opts("B, A, C", "A, C, B", "B, C, A", "C, A, B"),
  ["B"],
  p("Less polar will be less adsorbed on silica gel and will rise more with eluent (mobile phase) so correct order of elution (rising) is A &gt; C &gt; B"))

q(69, "Coordination Compounds",
  p("Which of the following complex has a possibility to exist as meridional isomer?"),
  opts(r"\(\mathrm{[Co(en)_2Cl]}\)", r"\(\mathrm{[Co(NH_3)_3(NO_2)_3]}\)", r"\(\mathrm{[Co(en)_3]}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_2]}\)"),
  ["B"],
  p(r"\(\mathrm{[Ma_3b_3]}\) can show facial and meridional isomerism."))

q(70, "General Principles and Processes of Isolation of Elements",
  p("In the extraction process of copper, the product obtained after carrying out the reactions",
    r"(i) \(\mathrm{2Cu_2S + 3O_2 \rightarrow 2Cu_2O + 2SO_2}\)",
    r"(ii) \(\mathrm{2Cu_2O + Cu_2S \rightarrow 6Cu + SO_2}\) is called"),
  opts("Copper matte", "Blister copper", "Copper scrap", "Reduced copper"),
  ["B"],
  p(r"During this process obtained copper has blistered appearance due to the evolution of \(\mathrm{SO_2}\) so it is called as blister copper."))

q(71, "The p-Block Elements",
  p(r"For compound having the formula \(\mathrm{GaAlCl_4}\), the correct option from the following is"),
  opts(r"Cl forms bond with both Al and Ga in \(\mathrm{GaAlCl_4}\)", r"Oxidation state of Ga in the salt \(\mathrm{GaAlCl_4}\) is +3.",
       r"Ga is more electronegative than Al and is present as a cationic part of the salt \(\mathrm{GaAlCl_4}\)", r"Ga is coordinated with Cl in \(\mathrm{GaAlCl_4}\)"),
  ["C"],
  p(r"\(\mathrm{\overset{+1}{Ga}[AlCl_4]^-}\)", r"\(\mathrm{E_N}\) \(\rightarrow\) B &gt; Tl &gt; Ga &gt; Al &gt; In"))

q(72, "Hydrogen",
  p("Given below are two statements:",
    "Statement-I : Methane and steam passed over a heated Ni catalyst produces hydrogen gas.",
    r"Statement-II: Sodium nitrite reacts with \(\mathrm{NH_4Cl}\) to give \(\mathrm{H_2O}\), \(\mathrm{N_2}\) and NaCl.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both the statements I and II are incorrect",
       "Statement I is correct but Statement II is incorrect", "Both the statements I and II are correct"),
  ["D"],
  p(r"\(\mathrm{CH_4 + H_2O \xrightarrow{Ni,\ \Delta} CO(g) + 3H_2(g)}\) (Water gas)",
    r"\(\mathrm{NaNO_2(aq) + NH_4Cl(s) \longrightarrow NaCl + NH_4NO_2 \longrightarrow N_2(g) + 2H_2O}\)"))

q(73, "Polymers",
  p("The polymer X consists of linear molecules and is closely packed. It is prepared in the presence of triethylaluminium and titanium tetrachloride under low pressure. The polymer X is"),
  opts("Polytetrafluoroethane", "High density polythene", "Polyacrylonitrile", "Low density polythene"),
  ["B"],
  p(r"\(\mathrm{CH_2{=}CH_2 \xrightarrow{TiCl_4 + Al(C_2H_5)_3} [CH_2{-}CH_2]_n}\) (HDP)"))

at(5)

q(74, "Structure of Atom",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R:",
    "<strong>Assertion A:</strong> In the photoelectric effect, the electrons are ejected from the metal surface as soon as the beam of light of frequency greater than threshold frequency strikes the surface.",
    "<strong>Reason R:</strong> When the photon of any energy strikes an electron in the atom, transfer of energy from the photon to the electron takes place.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("A is correct but R is not correct", "A is not correct but R is correct",
       "Both A and R are correct and R is the correct explanation of A", "Both A and R are correct but R is NOT the correct explanation of A"),
  ["A"],
  p("Electron are ejected if light has more frequency than threshold frequency. Photon is energy itself. It is absorbed."))

q(75, "Environmental Chemistry",
  p("Given below are two statements:",
    "Statement I: If BOD is 4 ppm and dissolved oxygen is 8 ppm, then it is a good quality water.",
    "Statement II: If the concentration of zinc and nitrate salts are 5 ppm each, then it can be a good quality water.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both the statements I and II are incorrect", "Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct", "Both the statements I and II are correct"),
  ["D"],
  p("Environmental chemistry <strong>refer table</strong>"))

q(76, "Classification of Elements and Periodicity in Properties",
  p("For elements B, C, N, Li, Be, O and F, the correct order of first ionization enthalpy is"),
  opts(r"Li \(\lt\) B \(\lt\) Be \(\lt\) C \(\lt\) O \(\lt\) N \(\lt\) F", r"Li \(\lt\) Be \(\lt\) B \(\lt\) C \(\lt\) O \(\lt\) N \(\lt\) F",
       r"B \(\gt\) Li \(\gt\) Be \(\gt\) C \(\gt\) N \(\gt\) O \(\gt\) F", r"Li \(\lt\) Be \(\lt\) B \(\lt\) C \(\lt\) N \(\lt\) O \(\lt\) F"),
  ["A"],
  p("The correct increasing order of first ionization enthalpies is",
    r"Li \(\lt\) B \(\lt\) Be \(\lt\) C \(\lt\) O \(\lt\) N \(\lt\) F"))

q(77, "Amines",
  p(r"o-Phenylenediamine \(\xrightarrow{HNO_2}\) 'X' (Major Product)", "'X' is"),
  opts(img(77, 5, (170, 1070, 360, 1165), "option 1: a benzene ring fused to a three-membered ring containing NH (a benzene-fused aziridine)", level=215),
       img(77, 5, (415, 1065, 550, 1200), "option 2: a benzene ring fused to a six-membered ring containing N=N-NH, a benzotriazine with an NH carrying H", level=215),
       img(77, 5, (635, 1060, 790, 1165), "option 3: a benzene ring with two adjacent diazonium groups, N2+ (N triple bond N+) on each carbon", level=215),
       img(77, 5, (850, 1060, 990, 1170), "option 4: a benzene ring with a diazonium group N2+ and an NH2 group on adjacent carbons", level=215)),
  ["B"],
  p(img(77, 5, (170, 1210, 780, 1355), "o-phenylenediamine reacts with HNO2 to give the mono-diazonium salt (one NH2 becomes N=N+); the neighbouring NH2 then attacks the diazonium group (intramolecular, with HNO2) to close the ring, giving the benzotriazine ring with N=N-NH", level=215)))

at(6)

q(78, "Hydrocarbons",
  p("Arrange the following compounds in increasing order of rate of aromatic electrophilic substitution reaction",
    img(78, 6, (325, 175, 945, 325), "four compounds a, b, c, d. a: 1-tetralol, a benzene ring fused to a cyclohexane ring with OH on the benzylic carbon next to the aromatic ring; b: tetralin with OH on the aromatic ring, adjacent to the ring fusion; c: 1-tetralone, a benzene ring fused to a cyclohexanone with C=O on the benzylic carbon; d: chroman with OH on the aromatic ring and an oxygen atom in the saturated ring attached to the aromatic ring", level=215)),
  opts("b, c, a, d", "d, b, a, c", "d, b, c, a", "c, a, b, d"),
  ["D"],
  p(r"As electron density in the ring increases, rate of \(\mathrm{ArS_E^2}\) increases; ERG increases the electron density."))

q(79, "Biomolecules",
  p(r"L-isomer of tetrose X (\(\mathrm{C_4H_8O_4}\)) gives positive Schiff's test and has two chiral carbons. On acetylation, 'X' yields triacetate. 'X' also undergoes following reactions",
    r"'A' \(\xleftarrow{HNO_3}\) 'X' \(\xrightarrow{NaBH_4}\) 'B' (Chiral compound)",
    "'X' is:"),
  opts(img(79, 6, (170, 545, 400, 725), "option 1: Fischer projection with CHO on top, then HO on the left and H on the right, then HO on the left and H on the right, CH2OH at the bottom", level=215),
       img(79, 6, (600, 555, 830, 720), "option 2: Fischer projection with CHO on top, then H on the left and OH on the right, then HO on the left and H on the right, CH2OH at the bottom", level=215),
       img(79, 6, (170, 725, 420, 885), "option 3: a Fischer-type projection with a ring oxygen: H on the left and OH on the right, then HO on the left and H on the right, then H on the right, CH2OH at the bottom", level=215),
       img(79, 6, (600, 715, 850, 885), "option 4: a Fischer-type projection with a ring oxygen: H on the left and OH on the right, H on the left and OH on the right, then H on the right, CH2OH at the bottom", level=215)),
  ["B"],
  p(img(79, 6, (170, 930, 900, 1330), "the two candidate tetroses (option 1 and option 2 structures) each treated with NaBH4 and with HNO3. Option 1 gives an achiral alcohol (CH2OH, HO-H, HO-H, CH2OH, meso erythritol) with NaBH4 and a meso diacid with HNO3. Option 2 gives a chiral alcohol (CH2OH, H-OH, HO-H, CH2OH) with NaBH4 and a chiral diacid with HNO3, so option 2 is X", level=215)))

at(7)

q(80, "Haloalkanes and Haloarenes",
  p(img(80, 7, (170, 150, 760, 290), "two reactions with a nucleophile Nu: (I) 4-methoxybenzyl chloride (MeO on the ring, CH2Cl on the opposite carbon) gives 4-methoxybenzyl-Nu; (II) 4-nitrobenzyl chloride gives 4-nitrobenzyl-Nu", level=215),
    "Where Nu = Nucleophile",
    "Find out the correct statement from the options given below for the above 2 reactions."),
  opts(r"Reactions (I) and (II) both are of \(1^{st}\) order", r"Reactions (I) and (II) both are of \(2^{nd}\) order",
       r"Reaction (I) is of \(1^{st}\) order and reaction (II) is of \(2^{nd}\) order", r"Reaction (I) is of \(2^{nd}\) order and reaction (II) is of \(1^{st}\) order"),
  ["C"],
  p(r"Reaction I will proceed by \(\mathrm{S_N1}\), required stable carbocation that is supported by \(-\mathrm{OMe}\) while reaction II will proceed by \(\mathrm{S_N2}\) supported by \(-\mathrm{NO_2}\)"))

q(81, "Solutions",
  p(r"0.004 M \(\mathrm{K_2SO_4}\) solution is isotonic with 0.01 M glucose solution. Percentage dissociation of \(\mathrm{K_2SO_4}\) is _____________ (Nearest integer)"),
  [], {"value": 75, "tolerance": 0},
  p(r"Isotonic \(\qquad\) (Glucose) \(i_2 = 1\)", r"\(i_1C_1 = i_2C_2\)", r"\(i_1 \times 0.004 = 1 \times 0.01\)",
    r"\(i_1 = \dfrac{0.01}{0.004} \times \dfrac{1000}{100}\)", r"\(i_1 = \dfrac{10}{4} = \dfrac{5}{2} = 2.5\)",
    r"\(i = 1 + (n-1)\alpha\)", r"\(i = 1 + 2\alpha\)", r"\(2.5 = 1 + 2\alpha\)", r"\(\alpha = 0.75\)", r"\(\%\alpha = 75\ \%\)"))

q(82, "Electrochemistry",
  p(r"In an electrochemical reaction of lead, at standard temperature, if \(E^{\circ}_{(Pb^{2+}/Pb)} = m\) Volt and \(E^{\circ}_{(Pb^{4+}/Pb)} = n\) Volt, then the value of \(E^{\circ}_{(Pb^{2+}/Pb^{4+})}\) is given by \(m - xn\). The value of x is _________. (Nearest integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{Pb^{2+} + 2e^- \longrightarrow Pb}\) \(\qquad E_1^0 = M\); \(\Delta G_1^0 = -2FM\)",
    r"\(\mathrm{Pb^{4+} + 4e^- \longrightarrow Pb}\) \(\qquad E_2^0 = N\); \(\Delta G_2^0 = -4FN\)",
    "Target eq.",
    r"\(\mathrm{Pb^{4+} + 2e^- \longrightarrow Pb^{2+}}\) \(\qquad E_3^0 = ?\); \(\Delta G_3^0 = -2FE_3^0\)",
    "Target eq. = eq. 2 – eq. 1",
    r"\(-2F\,E_3^0 = -4FN - (-2FM)\)",
    r"\(E_3^0 = 2N - M = |M - 2N|\)", r"\(x = 2\)"))

at(8)

q(83, "Coordination Compounds",
  p(r"The ratio of spin-only magnetic moment values \(\mu_{eff}\,\mathrm{[Cr(CN)_6]^{3-}} / \mu_{eff}\,\mathrm{[Cr(H_2O)_6]^{3+}}\) is ___________."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{[Cr(CN)_6]^{3-}}\): \(\mathrm{Cr^{+3}} \rightarrow 3d^3 \Rightarrow t_{2g}^{1,1,1}\,e_g^{0,0}\), \(\mu = \sqrt{n(n+2)}\) BM \(= \sqrt{3(3+2)} = \sqrt{15}\) BM",
    r"\(\mathrm{[Cr(H_2O)_6]^{3+}}\): \(\mathrm{Cr^{+3}} \rightarrow 3d^3 \Rightarrow t_{2g}^{1,1,1}\,e_g^{0,0}\), \(\mu = \sqrt{n(n+2)}\) BM \(= \sqrt{3(3+2)} = \sqrt{15}\) BM",
    r"Ratio of magnetic moments \(= \dfrac{\sqrt{15}}{\sqrt{15}} = 1\)."))

q(84, "Some Basic Concepts of Chemistry",
  p("A solution of sugar is obtained by mixing 200 g of its 25% solution and 500 g of its 40% solution (both by mass). The mass percentage of the resulting sugar solution is _____________ (Nearest integer)"),
  [], {"value": 36, "tolerance": 0},
  p(r"Mass of sugar \(= \dfrac{25}{100} \times 200 + \dfrac{40}{100} \times 500 \Rightarrow 250\) g",
    r"% w/w of solution \(= \dfrac{250}{700} \times 100 = 35.71\% \approx 36\%\)"))

q(85, "The Solid State",
  p(r"An atomic substance A of molar mass 12 g \(\mathrm{mol^{-1}}\) has a cubic crystal structure with edge length of 300 pm. The no. of atoms present in one unit cell of A is _________. (Nearest integer)",
    r"Given the density of A is 3.0 g \(\mathrm{mL^{-1}}\) and \(N_A = 6.02 \times 10^{23}\ \mathrm{mol^{-1}}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(d = \left\{\dfrac{Z \times M}{N_A \times a^3}\right\}\)",
    r"\(3 = \dfrac{Z \times 12}{6 \times 10^{23} \times (3 \times 10^{-8})^3}\)", r"\(Z = 4\)"))

q(86, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(86, 8, (170, 995, 790, 1100), "4-hydroxybutanal, H-CO-CH2CH2CH2-OH (y mole), treated with x mol of MeMgBr and then H3O+ gives the diol CH3-CH(OH)-CH2CH2CH2-OH", level=215),
    "The ratio x/y on completion of the above reaction is ______."),
  [], {"value": 2, "tolerance": 0},
  p(img(86, 8, (170, 1170, 1030, 1285), "4-hydroxybutanal (Y mole) with MeMgBr: one mole of Grignard reagent deprotonates the OH group and one adds to the C=O, giving the dialkoxide CH3-CH(O-)-CH2CH2CH2-O-, which on H3O+ gives the diol CH3-CH(OH)-CH2CH2CH2-OH", level=215)))

at(9)

q(87, "Alcohols, Phenols and Ethers",
  p(img(87, 9, (170, 135, 600, 270), "a bicyclic alcohol, a cyclohexane fused to a cyclopentane, with a methyl group at the ring-fusion carbon and an OH group on the adjacent carbon of the five-membered ring, treated with HBr to give the major product A", level=215),
    "The number of hyper conjugation structures involved to stabilize carbocation formed in the above reaction is ______."),
  [], {"value": 7, "tolerance": 0},
  p(img(87, 9, (170, 345, 640, 450), "the alcohol is protonated by H+ and loses water to give a secondary carbocation; a CH3 shift then gives a tertiary carbocation with a methyl group on the carbon next to the cationic carbon in the five-membered ring", level=215),
    "Number of hyper conjugative structures are 4"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 4)",
  note="Check the structure in the official paper and the final NTA key. With the structure as printed (Me on the ring-fusion carbon, OH on the next carbon), the secondary cation undergoes a methyl shift to the tertiary ring-fusion cation, whose neighbours carry 1 + 2 + 1 = 4 alpha-hydrogens, so 4 hyperconjugative structures (Resonance). No reasonable cation here gives NTA's 7. Best answer: 4; change the answer to 4 if the printed structure is confirmed.")

q(88, "Equilibrium",
  p(r"A mixture of 1 mole of \(\mathrm{H_2O}\) and 1 mole of CO is taken in a 10 litre container and heated to 725K. At equilibrium 40% of water by mass reacts with carbon monoxide according to the equation: \(\mathrm{CO(g) + H_2O(g) \rightleftharpoons CO_2(g) + H_2(g)}\). The equilibrium constant \(K_c \times 10^2\) for the reaction is______. (Nearest integer)"),
  [], {"value": 44, "tolerance": 0},
  p(r"\(\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}\)",
    r"\(t = 0\): 1, 1, 0, 0", r"eq.: \(1-0.4\), \(1-0.4\), 0.4, 0.4",
    r"\(V = 10\) L; \(K_c = \dfrac{0.4 \times 0.4}{0.6 \times 0.6} = \dfrac{4}{9} = 0.44\)",
    r"\(K_c \times 100 = 44\)"))

q(89, "Thermodynamics",
  p(r"Solid fuel used in rocket is a mixture of \(\mathrm{Fe_2O_3}\) and Al (in ratio 1:2). The heat evolved (kJ) per gram of the mixture is ___________ (Nearest integer)",
    r"Given: \(\Delta H_f^{\theta}(\mathrm{Al_2O_3}) = -1700\ \mathrm{kJ\ mol^{-1}}\)",
    r"\(\Delta H_f^{\theta}(\mathrm{Fe_2O_3}) = -840\ \mathrm{kJ\ mol^{-1}}\)",
    r"Molar mass of Fe, Al and O are 56, 27 and 16 g \(\mathrm{mol^{-1}}\) respectively"),
  [], {"value": 4, "tolerance": 0},
  p("ratio = 1 : 2 (not given that it is by mass or by mole)",
    r"Taking the ratio by moles (the stoichiometric thermite mixture): \(\mathrm{Fe_2O_3 + 2Al \longrightarrow Al_2O_3 + 2Fe}\)",
    r"\(\Delta H = -1700 - (-840) = -860\) kJ per (160 + 2 × 27) = 214 g of mixture",
    r"Heat per gram \(= \frac{860}{214} = 4.02 \approx 4\) kJ"),
  key="Verified on review (NTA key: 4, Resonance: Bonus)",
  note="Resonance calls it Bonus because the 1:2 ratio is not said to be by mole or by mass. The natural reading is the mole ratio of the thermite reaction Fe2O3 + 2Al, which gives 860 kJ per 214 g = 4.02 kJ/g, so 4 (a working has been added). By mass it would be about 1.8.")

q(90, "Chemical Kinetics",
  p(r"\(\mathrm{KClO_3 + 6FeSO_4 + 3H_2SO_4 \longrightarrow KCl + 3Fe_2(SO_4)_3 + 3H_2O}\)",
    r"The above reaction was studied at 300 K by monitoring the concentration of \(\mathrm{FeSO_4}\) in which initial concentration was 10 M and after half an hour became 8.8 M. The rate of production of \(\mathrm{Fe_2(SO_4)_3}\) is _______ \(\times 10^{-6}\ \mathrm{mol\ L^{-1}\ s^{-1}}\). (Nearest integer)"),
  [], {"value": 333, "tolerance": 0},
  p(r"\(\mathrm{KClO_3 + 6FeSO_4 + 3H_2SO_4 \longrightarrow KCl + 3Fe_2(SO_4)_3 + 3H_2O}\)",
    r"Initial conc. of \(\mathrm{FeSO_4}\) = 10 M; after 30 min = 8.8 M",
    r"rate of consumption of \(\mathrm{FeSO_4}\): \(-\dfrac{d}{dt}[\mathrm{FeSO_4}] \Rightarrow \dfrac{1.2}{30 \times 60\ \mathrm{sec}} = 0.000667\) M/sec",
    r"\(-\dfrac{1}{6}\dfrac{d[\mathrm{FeSO_4}]}{dt} = +\dfrac{1}{3}\dfrac{d[\mathrm{Fe_2(SO_4)_3}]}{dt}\)",
    r"rate of production of \(\mathrm{Fe_2(SO_4)_3} = 0.000333\) M \(\mathrm{sec^{-1}}\)."))

paper.save()
