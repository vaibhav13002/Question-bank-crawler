"""29 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"Using the rules for significant figures, the correct answer for the expression \(\frac{0.02858 \times 0.112}{0.5702}\) will be"),
  opts("0.005613", "0.00561", "0.0056", "0.006"),
  ["B"],
  p(r"\(\frac{0.00285 \times 0.112}{0.5702} = \frac{0.0003200}{0.5702} = 0.000561\)"),
  note="The printed working has misplaced decimal points (0.00285 for 0.02858, and a final value of 0.000561); the correct value is 0.00561, which is option B.")

q(2, "Structure of Atom",
  p(r"Which of the following is the correct plot for the probability density \(\Psi^2(r)\) as a function of distance \('r'\) of the electron from the nucleus for 2s orbital?"),
  opts(img(2, 2, (205, 705, 530, 995), "graph of the probability density against r: it falls steeply from a high value at r = 0 and decays smoothly towards zero with no minimum and no peak", level=215),
       img(2, 2, (205, 1005, 530, 1280), "graph of the probability density against r: it falls steeply from a high value at r = 0 to zero at one point, rises to a small second peak, then decays towards zero", level=215),
       img(2, 2, (650, 705, 950, 995), "graph of the probability density against r that falls below the axis to a negative minimum and then rises back to zero", level=215),
       img(2, 2, (645, 1010, 950, 1285), "graph of the probability density against r: it falls steeply from a high value at r = 0 to zero, rises to a peak, falls to zero again, rises to a smaller peak and then decays towards zero", level=215)),
  ["B"],
  p(r"2s orbital has one radial node \((n - l - 1 = 2 - 0 - 1 = 1)\). \((\psi^2_{(r)} = 0)\) at one point."))

at(3)

q(3, "Chemical Bonding and Molecular Structure",
  p(r"Consider the species \(\mathrm{CH_4}\), \(\mathrm{NH_4^+}\) and \(\mathrm{BH_4^-}\). Choose the correct option with respect to the there species."),
  opts("They are isoelectronic and only two have tetrahedral structures.",
       "They are isoelectronic and all have tetrahedral structures.",
       "Only two are isoelectronic and all have tetrahedral structures.",
       "Only two are isoelectronic and only two have tetrahedral structures."),
  ["B"],
  p(r"\(\mathrm{CH_4}\), \(\mathrm{NH_4^+}\) and \(\mathrm{BH_4^-}\) each have 10 electrons, and each is tetrahedral, with the central atom (C, N or B) joined to four H atoms."))

q(4, "Equilibrium",
  p(r"4.0 moles of argon and 5.0 moles of \(\mathrm{PCl_5}\) are introduced into an evacuated flask of 100 litre capacity at 610 K. The system is allowed to equilibrate. At equilibrium, the total pressure of mixture was found to be 6.0 atm. The \(K_p\) for the reaction is",
    r"[Given: \(R = 0.082\ \mathrm{L\ atm\ K^{-1}\ mol^{-1}}\)]"),
  opts("2.25", "6.24", "12.13", "15.24"),
  ["A"],
  p(r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)",
    r"Initially 5 mole of \(\mathrm{PCl_5}\) and 0, 0; at equilibrium \((5 - x)\), \(x\), \(x\).",
    r"Total moles at equilibrium \(= (5 + x) + n_{Ar} = (5 + x) + 4 = (9 + x)\)",
    r"\(n_{total} = \frac{PV}{RT} = \frac{6 \times 100}{0.082 \times 610} = 11.995 \approx 12\) moles",
    r"\(9 + x = 12\) moles, so \(x = 3\) moles",
    r"Pressure of \((\mathrm{PCl_5} + \mathrm{PCl_3} + \mathrm{Cl_2}) = \frac{8}{12} \times 6 = 4\) atm",
    r"\(K_P = \frac{P_{PCl_3} \times P_{Cl_2}}{P_{PCl_5}} = \frac{\left(\frac{3}{8} \times 4\right)\left(\frac{3}{8} \times 4\right)}{\left(\frac{2}{8} \times 4\right)} = \left(\frac{3}{2}\right)\left(\frac{3}{2}\right) = \frac{9}{4} = 2.25\)"))

at(4)

q(5, "Surface Chemistry",
  p(r"A 42.12% (w/v) solution of NaCl causes precipitation of a certain sol in 10 hours. The coagulating value of NaCl for the sol is",
    r"[Given: Molar mass: \(\mathrm{Na} = 23.0\ \mathrm{g\ mol^{-1}}\); \(\mathrm{Cl} = 35.5\ \mathrm{g\ mol^{-1}}\)]"),
  opts(r"36 mmol \(\mathrm{L^{-1}}\)", r"36 mol \(\mathrm{L^{-1}}\)", r"1440 mol \(\mathrm{L^{-1}}\)", r"1440 mmol \(\mathrm{L^{-1}}\)"),
  ["D"],
  p(r"Coagulation value \(= \frac{\text{millimoles of electrolyte}}{\text{Volume of solution in L}}\)",
    r"Molarity of NaCl \(= \frac{\%(w/v) \times 10}{GMM} = \left[\frac{42.14 \times 10}{58.5}\right] = 7.2\) M",
    "Millimole of NaCl electrolyte = 7.2 mole = 72000 millimole",
    r"Coagulation value for 10 hours \(= \frac{\text{millimoles of electrolyte}}{\text{Volume of solution in L}} = 72000\)",
    r"For 2 hours coagulation value \(= \left(\frac{72000 \times 2}{10}\right) = 1440\) millimole"),
  note="The solution uses 42.14 where the question says 42.12 (both give 7.2 M), and it converts to a 2-hour value that the question does not mention; the key is option D.")

q(6, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements. One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A</strong>: The first ionization enthalpy for oxygen is lower than that of nitrogen.",
    "<strong>Reason R</strong>: The four electrons in 2p orbitals of oxygen experience more electron-electron repulsion.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts(r"Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       r"Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       r"<strong>A</strong> is correct but <strong>R</strong> is not correct.",
       r"<strong>A</strong> is not correct but <strong>R</strong> is correct."),
  ["A"],
  p(r"N (\(2p^3\)) has a stable half-filled 2p subshell. In O (\(2p^4\)) two of the four 2p electrons must share one orbital, and the increased electron-electron repulsion makes one of them easier to remove.",
    "So the first ionization enthalpy of O is lower than that of N, and R correctly explains A."),
  key="Verified on review (NTA key as quoted by Resonance: option 1; Resonance: option 2)",
  note="Resonance printed its own answer as B (R not the explanation) and NTA's as A, with no working. Oxygen's lower first ionization enthalpy is explained by exactly this extra electron-electron repulsion between the paired 2p electrons (NCERT's reason), so R explains A and the answer is A. A short working has been written in place of the key remark.")

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I Ore</strong>", "A. Siderite", "B. Malachite", "C. Sphalerite", "D. Calamine",
    "<strong>List II Composition</strong>", r"I. \(\mathrm{FeCO_3}\)", r"II. \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)", r"III. \(\mathrm{ZnS}\)", r"IV. \(\mathrm{ZnCO_3}\)",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-I, B-II, C-IV, D-III"),
  ["A"],
  p(r"Siderite \(\Rightarrow \mathrm{FeCO_3}\)", r"Malachite \(\Rightarrow \mathrm{CuCO_3 \cdot Cu(OH)_2}\)",
    r"Carnalite \(\Rightarrow \mathrm{KCl \cdot MgCl_2 \cdot 6H_2O}\)", r"Calamine \(\Rightarrow \mathrm{ZnCO_3}\)"),
  note="The solution lists Carnalite where the question has Sphalerite (ZnS); the match A-I, B-II, C-III, D-IV is unaffected.")

at(6)

q(8, "Coordination Compounds",
  p("Given below are two statements.",
    r"Statement I: In \(\mathrm{CuSO_4 \cdot 5H_2O}\), Cu-O bonds are present.",
    r"Statement II: In \(\mathrm{CuSO_4 \cdot 5H_2O}\), ligands coordinating with Cu(II) ion are O- and S-based ligands.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["C"],
  p(r"\(\mathrm{CuSO_4 \cdot 5H_2O \Rightarrow [Cu(H_2O)_4]SO_4 \cdot H_2O}\)",
    img(8, 6, (440, 640, 890, 860), "structure of the complex ion [Cu(H2O)4]2+ with four water molecules bonded to Cu through oxygen, and a fifth water molecule hydrogen-bonded to the sulphate ion SO4 2-, labelled hydrogen bonding", level=215)))

q(9, "The s-Block Elements",
  p("Amongst baking soda, caustic soda and washing soda, carbonate anion is present in"),
  opts("washing soda only.", "washing soda and caustic soda only.", "washing soda and baking soda only.", "baking soda, caustic soda and washing soda."),
  ["A"],
  p("<strong>Compound</strong> and <strong>Formula</strong>:",
    r"(1) Baking soda: \(\mathrm{NaHCO_3}\)", r"(2) Washing soda: \(\mathrm{Na_2CO_3 \cdot 10H_2O}\)", r"(3) Caustic soda: \(\mathrm{NaOH}\)"))

at(7)

q(10, "Chemical Bonding and Molecular Structure",
  p(r"Number of lone pair(s) of electrons on central atom and the shape of \(\mathrm{BrF_3}\) molecule respectively, are"),
  opts("0, triangular planar.", "1, pyramidal.", "2, bent T-shape.", "1, bent T-shape."),
  ["C"],
  p(img(10, 7, (165, 434, 265, 558), "BrF3 with Br at the centre bonded to three F atoms (one above, one below and one to the right) and two lone pairs of electrons on the left", level=215),
    "Bent T-shape with Two unpaired electron."))

q(11, "The p-Block Elements",
  p("Aqueous solution of which of the following boron compounds will be strongly basic in nature?"),
  opts(r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{LiBH_4}\)", r"\(\mathrm{B_2H_6}\)", r"\(\mathrm{Na_2B_4O_7}\)"),
  ["D"],
  p(r"\(\mathrm{Na_2B_4O_7}\) on reaction with water gives NaOH and \(\mathrm{H_3BO_3}\)"))

q(12, "Environmental Chemistry",
  p(r"Sulphur dioxide is one of the components of polluted air. \(\mathrm{SO_2}\) is also a major contributor to acid rain. The correct and complete reaction to represent acid rain caused by \(\mathrm{SO_2}\) is"),
  opts(r"\(\mathrm{2SO_2 + O_2 \rightarrow 2SO_3}\)", r"\(\mathrm{SO_2 + O_3 \rightarrow SO_3 + O_2}\)",
       r"\(\mathrm{SO_2 + H_2O_2 \rightarrow H_2SO_4}\)", r"\(\mathrm{2SO_2 + O_2 + 2H_2O \rightarrow 2H_2SO_4}\)"),
  ["D"],
  p("It is fact"))

at(8)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following carbocations is most stable?"),
  opts(img(13, 8, (200, 190, 340, 275), "skeletal carbocation: a carbon bearing OCH3 double-bonded to a terminal carbon, with the positively charged carbon attached to it", level=215),
       img(13, 8, (200, 285, 385, 375), "skeletal carbocation: a short chain with OCH3 on the second carbon, a terminal double bond at the left and a second double bond next to the positively charged end carbon", level=215),
       img(13, 8, (205, 385, 410, 455), "skeletal carbocation: H3CO attached to a short chain with one double bond, the positive charge on the last carbon", level=215),
       img(13, 8, (205, 470, 450, 530), "skeletal carbocation: H3CO attached to a longer chain with two double bonds (conjugated diene), the positive charge on the last carbon", level=215)),
  ["D"],
  p("Due to extend conjugation most stable carbocation is",
    img(13, 8, (645, 580, 845, 635), "the most stable carbocation: CH3O attached to a conjugated chain with two double bonds, the positive charge on the last carbon", level=215)))

q(14, "Hydrocarbons",
  p(img(14, 8, (170, 680, 780, 780), "benzene plus CH3CH2CH2Cl with anhydrous AlCl3 gives 'A', the major product", level=215),
    "The stable carbocation formed in the above reaction is"),
  opts(r"\(\mathrm{CH_3CH_2\overset{\oplus}{C}H_2}\)", r"\(\mathrm{CH_3\overset{\oplus}{C}H_2}\)",
       r"\(\mathrm{CH_3 - \overset{\oplus}{C}H - CH_3}\)",
       img(14, 8, (225, 1065, 430, 1250), "carbocation: a benzene ring attached to a carbon bearing the positive charge, which carries the ethyl group CH2CH3", level=215)),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}Cl \xrightarrow{AlCl_3} CH_3{-}CH_2{-}CH_2^+ \xrightarrow{\text{Rearrangement}}}\) the isopropyl carbocation, \(\mathrm{CH_3{-}\overset{\oplus}{C}H{-}CH_3}\)"))

at(9)

q(15, "Haloalkanes and Haloarenes",
  p(r"Two isomers (A) and (B) with Molar mass 184 g/mol and elemental composition C, 52.2%; H, 4.9% and Br 42.9% gave benzoic acid and p-bromobenzoic acid, respectively on oxidation with \(\mathrm{KMnO_4}\). Isomer 'A' is optically active and gives a pale yellow precipitate when warmed with alcoholic \(\mathrm{AgNO_3}\). Isomer 'A' and 'B' are, respectively"),
  opts(img(15, 9, (230, 310, 650, 450), "A is H3C-CHBr-C6H5 (1-bromoethylbenzene) and B is 2-methylbenzyl bromide, a benzene ring with CH2Br and CH3 on adjacent carbons", level=215),
       img(15, 9, (230, 460, 590, 660), "A is 2-methylbenzyl bromide, a benzene ring with CH2Br and CH3 on adjacent carbons, and B is 1-bromo-4-ethylbenzene, a benzene ring with CH2CH3 and Br para to each other", level=215),
       img(15, 9, (230, 670, 625, 860), "A is H3C-CHBr-C6H5 (1-bromoethylbenzene) and B is 1-bromo-4-ethylbenzene, a benzene ring with CH2CH3 and Br para to each other", level=215),
       img(15, 9, (215, 885, 600, 1090), "A is 1-bromo-4-ethylbenzene, a benzene ring with CH2CH3 and Br para to each other, and B is H3C-CHBr-C6H5 (1-bromoethylbenzene)", level=215)),
  ["C"],
  p(img(15, 9, (190, 1130, 600, 1280), "(A) C6H5-CHBr-CH3 on oxidation with KMnO4 gives benzoic acid; (A) is optically active", level=215),
    img(15, 10, (235, 120, 540, 310), "(B) 1-bromo-4-ethylbenzene on oxidation with KMnO4 gives 4-bromobenzoic acid (Br and COOH para on the ring)", level=215)))

at(10)

q(16, "Amines",
  p("In Friedel-Crafts alkylation of aniline, one gets"),
  opts("alkylated product with ortho and para substitution.", "secondary amine after acidic treatment.",
       "an amide product.", "positively charged nitrogen at benzene ring."),
  ["D"],
  p(img(16, 10, (165, 670, 530, 825), "aniline plus R-X with AlX3 gives a benzene ring bearing NH2+-AlX3-, with a positive charge on nitrogen, labelled 2 degree amine", level=215)))

q(17, "Polymers",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A</strong>: Dacron is an example of polyester polymer.",
    "<strong>Reason R</strong>: Dacron is made up of ethylene glycol and terephthalic acid monomers.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts(r"Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       r"Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       r"<strong>A</strong> is correct but <strong>R</strong> is not correct.",
       r"<strong>A</strong> is not correct but <strong>R</strong> is correct."),
  ["A"],
  p("It is fact."))

at(11)

q(18, "Biomolecules",
  p("The structure of protein that is unaffected by heating is"),
  opts("secondary structure", "tertiary structure", "primary structure", "quaternary structure"),
  ["C"],
  p(r"During denaturation of protein 2 and 3 structure are destroyed but \(1^\circ\) structure remain intact."))

q(19, "Chemistry in Everyday Life",
  p("The mixture of chloroxylenol and terpineol is an example of"),
  opts("antiseptic", "pesticide", "disinfectant", "narcotic analgesic"),
  ["A"],
  p("Commonly used antiseptic Dettol is a mixture of chloroxylenol and terpineol."))

q(20, "Practical Chemistry",
  p(r"A white precipitate was formed when \(\mathrm{BaCl_2}\) was added to water extract of an inorganic salt. Further, a gas 'X' with characteristic odour was released when the formed white precipitate was dissolved in dilute HCl. The anion present in the inorganic salt is"),
  opts(r"\(\mathrm{I^-}\)", r"\(\mathrm{SO_3^{2-}}\)", r"\(\mathrm{S^{2-}}\)", r"\(\mathrm{NO_2^-}\)"),
  ["B"],
  p(r"\(\mathrm{SO_3^{2-} + Ba^{2+} \longrightarrow BaSO_3\downarrow}\) (White ppt) \(\xrightarrow{\text{dil HCl}} \mathrm{SO_2(g)\uparrow}\) (Burning sulphur like smell)",
    r"\(\mathrm{S^{2-} + Ba^{2+} \longrightarrow}\) No ppt"))

at(12)

q(21, "States of Matter",
  p(r"A box contains 0.90 g of liquid water in equilibrium with water vapour at \(27^\circ\mathrm{C}\). The equilibrium vapour pressure of water at \(27^\circ\mathrm{C}\) is 32.0 Torr. When the volume of the box is increased, some of the liquid water evaporates to maintain the equilibrium pressure. If all the liquid water evaporates, then the volume of the box must be ____ litre. [nearest integer]",
    r"(Given: \(R = 0.082\ \mathrm{L\ atm\ K^{-1}\ mol^{-1}}\))",
    "(Ignore the volume of the liquid water and assume water vapours behave as an ideal gas.)"),
  [], {"value": 29, "tolerance": 0},
  p(r"\(PV = nRT\)", r"\(\frac{32}{760} \times V = \frac{0.9}{18} \times 0.082 \times 300\)", r"\(V = 29.12\) Liter \(\approx 29\)"))

q(22, "Thermodynamics",
  p(r"2.2 g of nitrous oxide (\(\mathrm{N_2O}\)) gas is cooled at a constant pressure of 1 atm from 310 K to 270 K causing the compression of the gas from 217.1 mL to 167.75 mL. The change in internal energy of the process, \(\Delta U\) is '\(-x\)' J. The value of 'x' is ____. [nearest integer]",
    r"(Given: atomic mass of N = 14 g \(\mathrm{mol^{-1}}\) and of O = 16 g \(\mathrm{mol^{-1}}\).",
    r"Molar heat capacity of \(\mathrm{N_2O}\) is 100 \(\mathrm{J\ K^{-1}\ mol^{-1}}\))"),
  [], {"value": 195, "tolerance": 0},
  p(r"Mass of nitrous oxide \((\mathrm{N_2O}) = 2.2\) gram", r"Pressure constant \(= 1\) atm",
    r"\(T_1 = 310\) K, \(V_1 = 217.1\) ml", r"\(T_2 = 270\) K, \(V_2 = 167.75\) ml",
    r"Molar heat capacity of \(\mathrm{N_2O} = 100\ \frac{\mathrm{J}}{\mathrm{K \times mole}}\)",
    r"\(q = nC_m\Delta T\)", r"No. of mole \(= \frac{2.2}{44} = 0.05\)",
    r"\(q = -0.05 \times 100 \times 40 = -200\) J",
    r"\(W = -P\Delta V = 1 \times [167.75 - 217.1] \times 10^{-3} = 49.35 \times 10^{-3}\) atm \(\times\) litre",
    r"\(= 49.35 \times 10^{-3} \times 101.325\) J \(= 5\) J",
    r"\(\Delta U = q + w = -200 + 5 = -195\) J"))

at(13)

q(23, "Solutions",
  p(r"Elevation in boiling point for 1.5 molal solution of glucose in water is 4 K. The depression in freezing point for 4.5 molal solution of glucose in water is 4 K. The ratio of molal elevation constant to molal depression constant (\(K_b/K_f\)) is ____."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\Delta T_b = K_b \times m_1\)", r"\(\Delta T_f = K_f \times m_2\)",
    r"\(\Rightarrow \frac{\Delta T_b}{\Delta T_f} = \frac{K_b \times 1.5}{K_f \times 4.5} = \frac{4\ K}{4\ K}\)",
    r"\(\frac{K_b}{K_f} = 3\)"))

q(24, "Electrochemistry",
  p("The cell potential for the given cell at 298 K",
    r"\(\mathrm{Pt\,|\,H_2\,(g,\,1\ bar)\,|\,H^+(aq)\,||\,Cu^{2+}(aq)\,|\,Cu(s)}\)",
    r"is 0.31 V. The pH of the acidic solution is found to be 3, whereas the concentration of \(\mathrm{Cu^{2+}}\) is \(10^{-x}\) M. The value of \(x\) is ____.",
    r"(Given: \(E^\ominus_{\mathrm{Cu^{2+}/Cu}} = 0.34\) V and \(\frac{2.303RT}{F} = 0.06\) V)"),
  [], {"value": 7, "tolerance": 0},
  p(r"Anode: \(\mathrm{H_2(g) \longrightarrow 2H^+ + 2e^-}\)", r"Cathode: \(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu(s)}\)",
    r"Overall: \(\mathrm{H_2(g) + Cu^{2+}(aq) \longrightarrow 2H^+(aq) + Cu(s)}\)",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.059}{2}\log\frac{[H^+]^2}{[Cu^{2+}]}\)",
    r"\(0.31 = 0.34 - \frac{0.06}{2}\log\left(\frac{[H^+]^2}{[Cu^{2+}]}\right)\)",
    r"\(0.31 = 0.34 + 0.03\,[-\log\,[H^+]^2 + \log\,[Cu^{2+}]]\)",
    r"\(0.31 = 0.34 + 0.03\,[2\mathrm{pH} + \log\,[Cu^{2+}]]\)",
    r"\(-0.03 = 0.03\,[2\mathrm{pH} + \log\,[Cu^{2+}]]\)",
    r"\(-1 = 6 + \log\,[Cu^{2+}]\)", r"\(-7 = \log\,[Cu^{2+}]\)",
    r"\(\log\,[Cu^{2+}] = \log 10^{-7}\)", r"\([Cu^{2+}] = 10^{-7}\)", r"\(x = 7\)"))

at(14)

q(25, "Chemical Kinetics",
  p(r"The equation",
    r"\(k = (6.5 \times 10^{12}\ \mathrm{s^{-1}})\,e^{-26000\,K/T}\)",
    r"is followed for the decomposition of compound A. The activation energy for the reaction is ____ \(\mathrm{kJ\ mol^{-1}}\). [nearest integer]",
    r"(Given: \(R = 8.314\ \mathrm{J\ K^{-1}\ mol^{-1}}\))"),
  [], {"value": 216, "tolerance": 0},
  p(r"\(K = Ae^{-(E_a/R)/T}\)", r"\(K = 6.5 \times 10^{-12}\,e^{-26000K/T}\)",
    r"\(\frac{E_a}{R} = 26000 = 26 \times 10^3\)",
    r"\(E_a = 26 \times 10^3 \times 8.314 = 216.164 \times 10^3\) J \(= 216.164\) kJ"),
  note="The solution writes the pre-exponential factor as 6.5 x 10^-12; the question gives 6.5 x 10^12. This does not affect the activation energy.")

q(26, "Coordination Compounds",
  p(r"Spin only magnetic moment of \(\mathrm{[MnBr_6]^{4-}}\) is ____ B.M. (round off to the closest integer)"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{[MnBr_6]^{4-}}\)",
    r"\(_{25}\mathrm{Mn^{2+}} = 3d^5 4s^0 \Rightarrow t_{2g}^{1,1,1},\ e_g^{1,1}\)",
    "number of unpaired electrons = 5",
    r"\(\mu\) (spin only) \(= \sqrt{n(n+2)}\) BM \(= \sqrt{5(5+2)}\) BM \(= \sqrt{35}\) BM \(= 5.916\) BM \(\approx 6\) BM"))

q(27, "Coordination Compounds",
  p(r"For the reaction given below:",
    r"\(\mathrm{CoCl_3 \cdot xNH_3 + AgNO_3\,(aq) \rightarrow}\)",
    r"If two equivalents of AgCl precipitate out, then the value of \(x\) will be ____."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{CoCl_3 \cdot xNH_3 + AgNO_3}\) (excess) \(\longrightarrow\) AgCl",
    "1 mole gives 2 moles",
    "It means 2 Cl are outside the co-ordinations sphere &amp; co-ordination number of Co is 6",
    r"So possible complex is \(\mathrm{[Co(NH_3)_5Cl]Cl_2}\)", r"so \(x = 5\)"))

at(15)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of chiral alcohol(s) with molecular formula \(\mathrm{C_4H_{10}O}\) is ____."),
  [], {"value": 2, "tolerance": 0},
  p(img(28, 15, (170, 220, 900, 375), "the alcohols of formula C4H10O: butan-1-ol, butan-2-ol (circled, labelled optically active R + S), 2-methylpropan-1-ol and 2-methylpropan-2-ol", level=215),
    "Only 2-Butanol is chiral with R or S configuration."),
  note="The solution names only one chiral alcohol, 2-butanol, but counts its two enantiomers (R and S), giving the printed answer 2.")

q(29, "Alcohols, Phenols and Ethers",
  p(img(29, 15, (170, 480, 770, 608), "cyclohexanol treated successively with (i) K2Cr2O7, (ii) C6H5MgBr, (iii) H2O, (iv) H+ and heat gives 'X', the major product", level=215),
    r"the number of \(sp^2\) hybridised carbon(s) in compound 'X' is ____."),
  [], {"value": 8, "tolerance": 0},
  p(r"(i) \(\mathrm{K_2Cr_2O_7}\) oxidises cyclohexanol to cyclohexanone.",
    r"(ii), (iii) \(\mathrm{C_6H_5MgBr}\) adds to the C=O; hydrolysis gives the tertiary alcohol 1-phenylcyclohexan-1-ol.",
    r"(iv) \(\mathrm{H^+}\), heat dehydrates it to X = 1-phenylcyclohex-1-ene (the new C=C is conjugated with the ring).",
    r"\(sp^2\) carbons in X: 6 (benzene ring) + 2 (C=C) = 8"),
  key="Verified on review (printed key: 8)",
  note="The printed working (a reaction scheme) used a CH3 group instead of the question's C6H5MgBr, giving 1-methylcyclohexene and 2 sp2 carbons, which contradicts the key. It has been rewritten in words with C6H5: X is 1-phenylcyclohexene with 8 sp2 carbons, matching the key.")

q(30, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the given reaction,",
    img(30, 15, (165, 890, 680, 1075), "cyclohexanone treated with (i) hydroxide ion and (ii) heat gives 'P', the major product", level=215),
    r"The number of \(\pi\) electrons present in the product 'P' is ____."),
  [], {"value": 4, "tolerance": 0},
  p(img(30, 15, (165, 1170, 495, 1280), "two cyclohexanone molecules with dilute NaOH and heat give 2-cyclohexylidenecyclohexanone, a cyclohexanone whose alpha carbon is double-bonded to a second cyclohexane ring", level=215)))

paper.save()
