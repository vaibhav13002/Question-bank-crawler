"""8 Jan 2020 Shift 1, Chemistry (Q26-Q50), from Vedantu's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
MISNUM = "Vedantu's printed solutions for Q36, Q37, Q45, Q46 and Q49 are out of order; the working that matches this question was used."

at(8)

q(26, "Equilibrium",
  p("The stoichiometry and solubility product of a salt with the solubility curve given below is, respectively",
    img(26, 8, (135, 1195, 365, 1390),
        "Graph of [Y] in mM (vertical axis, marks 1, 2, 3) against [X] in mM (horizontal axis, marks 1, 2, 3): a decreasing curve that falls steeply from the top left and flattens towards the horizontal axis")),
  opts(r"\(\mathrm{X_2Y}\), \(2 \times 10^{-9}\ \mathrm{M^3}\)", r"\(\mathrm{XY}\), \(2 \times 10^{-6}\ \mathrm{M^3}\)",
       r"\(\mathrm{XY_2}\), \(4 \times 10^{-9}\ \mathrm{M^3}\)", r"\(\mathrm{XY_2}\), \(1 \times 10^{-9}\ \mathrm{M^3}\)"),
  ["C"],
  p(img(26, 26, (135, 1230, 390, 1470),
        "The same graph with dashed lines marking the points ([X], [Y]) = (1, 2) mM and (2, 1) mM on the curve"),
    r"\([X] = 1 \times 10^{-3}\)", r"\([Y] = 2 \times 10^{-3}\)",
    r"\(\mathrm{XY_2(s)} \rightarrow \mathrm{X^{2+}(aq.)} + 2\mathrm{Y^-(aq.)}\)",
    r"\(K_{sp} = [\mathrm{X^{2+}}]\cdot[\mathrm{Y^-}]^2 = (2 \times 10^{-3})^2 \times 10^{-3} = 4 \times 10^{-9}\)",
    r"Corresponding stoichiometry = \(\mathrm{XY_2}\)", r"\(K_{sp} = 4 \times 10^{-9}\ M^3\)"),
  status="NEEDS_REVIEW",
  note="Check against NTA's final answer key for 8 Jan 2020 Shift 1 (this question) and set the answer to it. The printed key is (d), the printed working gives (c) (XY2, Ksp = [X][Y]² = 1e-3 × (2e-3)² = 4e-9 M³, from the point where [Y] = 2[X]), and (c) is entered as the best answer. It is left flagged because the drawn curve is ambiguous: it passes near both (1, 2) and (2, 1) mM, which fits [X][Y] = constant (an XY salt, option (b) apart from its M³ unit) better than XY2, and option (a), X2Y with [X]²[Y] = 2e-9 M³, also fits the point (1, 2).")

at(9)

q(27, "States of Matter",
  p("A graph of vapour pressure and temperature for three different liquids X, Y and Z is shown below",
    img(27, 9, (135, 425, 410, 600),
        "Graph of vapour pressure in mm Hg (marks 200, 400, 500, 800) against temperature (marks 293, 313, 333, 353): three rising curves X, Y and Z, with X leftmost and steepest and Z rightmost"),
    "The following inferences are made",
    "(1) X has higher intermolecular interactions compared to Y.",
    "(2) X has lower intermolecular interactions compared to Y.",
    "(3) Z has lower intermolecular interactions compared to Y.",
    "The correct inference(s) is/are"),
  opts("(C)", "(B)", "(A) and (C)", "(A)"),
  ["B"],
  p("'X' has lower intermolecular interactions as compared to 'Y', because at a particular temperature, as the intermolecular force of attraction increases, vapour pressure decreases."))

q(28, "Aldehydes, Ketones and Carboxylic Acids",
  p("The most suitable reagent for the given conversion is",
    img(28, 9, (135, 785, 690, 910),
        "A decalin-type bicyclic compound with substituents CONH2, CH3-C=O, HO2C and CN is converted by the unknown reagent to the same compound in which HO2C is replaced by HOH2C and the CH3-C=O group is replaced by a COCH3 group, the other groups unchanged")),
  opts(r"\(\mathrm{H_2/Pd}\)", r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{LiAlH_4}\)", r"\(\mathrm{B_2H_6}\)"),
  ["D"],
  p(r"\(\mathrm{B_2H_6}\) is a very selective reducing agent; it is usually used to reduce an acid to an alcohol."))

q(29, "Coordination Compounds",
  p("The complex that can show fac– and mer– isomers is"),
  opts(r"\(\mathrm{[CoCl_2(en)_2]}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{[Co(NH_3)_3(NO_2)_3]}\)"),
  ["D"],
  p(r"\(\mathrm{[Ma_3b_3]}\) type complex shows facial and meridional isomerism",
    img(29, 27, (135, 750, 530, 915),
        "Two octahedral complexes of M with three A and three B ligands: the fac isomer has the three A ligands on one face, the mer isomer has them in a meridian")))

q(30, "Chemical Kinetics",
  p(r"The rate of a certain biochemical reaction at physiological temperature (T) occurs \(10^6\) times faster with enzyme than without. The change in the activation energy upon adding enzyme is"),
  opts(r"\(+ 6(2.303)RT\)", r"\(+ 6RT\)", r"\(- 6RT\)", r"\(- 6(2.303)RT\)"),
  ["D"],
  p(r"Rate of reaction \((K) = Ae^{-E/RT}\) \(\ldots\) (i)",
    r"and \(10^6 K = Ae^{-E_c/RT}\) \(\ldots\) (ii)",
    "by dividing equation (ii) by (i):",
    r"\(\dfrac{10^6 K}{K} = \dfrac{Ae^{-E_c/RT}}{Ae^{-E/RT}}\)",
    r"\(10^6 = e^{(E - E_c)/RT}\)",
    r"\(\Rightarrow 6 \ln 10 = (E - E_c)/RT\)",
    r"\(\Rightarrow \dfrac{E - E_c}{RT} = 2.303 \times 6\)",
    r"\(\Rightarrow E - E_c = 6 \times 2.303\,RT\)",
    r"or \(\Delta E_a = E_c - E = -6 \times 2.303\,RT\)"))

at(10)

q(31, "Classification of Elements and Periodicity in Properties",
  p("The first ionization energy (in kJ/mol) of Na, Mg, Al and Si respectively, are"),
  opts("496, 577, 737, 786", "786, 737, 577, 496", "496, 577, 786, 737", "496, 737, 577, 786"),
  ["C"],
  p(r"Sodium has one electron in its valence shell. Magnesium has \(ns^2\), so it has a stable configuration.",
    r"Correct order of ionisation energy will be Na \(\lt\) Al \(\lt\) Mg \(\lt\) Si"))

q(32, "Classification of Elements and Periodicity in Properties",
  p("The third ionization enthalpy is minimum for"),
  opts("Ni", "Co", "Mn", "Fe"),
  ["D"],
  p(r"After losing three electrons iron will gain a stable half-filled configuration. So, it will have the least \(3^{rd}\) ionization energy.",
    r"\(_{26}\mathrm{Fe} = \mathrm{[Ar]}3d^64s^2\)"))

q(33, "Environmental Chemistry",
  p("Among the gases (a) – (e), the gases that cause greenhouse effect are",
    r"(a) \(\mathrm{CO_2}\)   (b) \(\mathrm{H_2O}\)   (c) CFCs   (d) \(\mathrm{O_2}\)   (e) \(\mathrm{O_3}\)"),
  opts("(a), (c), (d) and (e)", "(a), (b), (c) and (e)", "(a), (b), (c) and (d)", "(a) and (d)"),
  ["B"],
  p("Carbon dioxide, water vapour, chlorofluorocarbons and ozone gas are greenhouse gases."))

q(34, "Hydrocarbons",
  p("The major products A and B in the following reactions are",
    img(34, 10, (140, 1000, 520, 1110),
        "Reaction scheme: a compound with two isopropyl-type carbons joined by a central bond, one bearing CN, is heated with peroxide to give [A]; then [A] plus a terminal alkene (a zigzag chain ending in a double bond) gives [B]")),
  [{"label": "A", "body": img(34, 10, (140, 1181, 490, 1245),
        "A = a radical on the carbon bearing CN and two methyl groups, and B = a branched chain product carrying CN, with a further branch on one carbon")},
   {"label": "B", "body": img(34, 10, (140, 1280, 470, 1345),
        "A = a radical on the carbon bearing CN and two methyl groups, and B = a long zigzag chain whose branched carbon carries CN and two methyl groups")},
   {"label": "C", "body": img(34, 10, (140, 1374, 530, 1431),
        "A = a radical on the carbon bearing CN and two methyl groups, and B = a long zigzag chain ending in a carbon that carries CN")},
   {"label": "D", "body": img(34, 10, (140, 1456, 530, 1524),
        "A = a radical on the carbon bearing CN and two methyl groups, and B = a branched chain with CN on a quaternary carbon with two branches")}],
  ["B"],
  p(img(34, 28, (140, 400, 640, 575),
        "Peroxide and heat convert the starting compound to the radical [A] (radical on the carbon bearing CN and two methyl groups); [A] adds to the terminal alkene to give [B], a long chain with a quaternary carbon carrying CN and two methyl groups"),
    "[A] would be the more stable radical and undergoes radical addition to form [B]."))

at(11)

q(35, "States of Matter",
  p("The predominant intermolecular forces present in ethyl acetate, a liquid, are"),
  opts("Dipole-dipole and hydrogen bonding", "London dispersion, dipole-dipole and hydrogen bonding",
       "London dispersion and dipole-dipole", "Hydrogen bonding and London dispersion"),
  ["C"],
  p("The predominant intermolecular forces present in ethyl acetate liquid are London dispersion and dipole-dipole interaction. Ethyl acetate is a polar molecule. Therefore, dipole-dipole interaction will be present there."))

q(36, "Alcohols, Phenols and Ethers",
  p("Arrange the following compounds in increasing order of C–OH bond length", "Methanol, phenol, p-ethoxyphenol"),
  opts(r"methanol \(\lt\) phenol \(\lt\) p-ethoxyphenol", r"phenol \(\lt\) methanol \(\lt\) p-ethoxyphenol",
       r"phenol \(\lt\) p-ethoxyphenol \(\lt\) methanol", r"methanol \(\lt\) p-ethoxyphenol \(\lt\) phenol"),
  ["C"],
  p(r"In \(\mathrm{CH_3}\)–OH, there is no resonance. In p-ethoxyphenol there is lesser resonance than in phenol. Due to resonance, the single bond will have partial double bond character. So, the C–OH bond length order is:",
    r"\(\mathrm{CH_3}\)–OH \(\gt\) p-ethoxyphenol (p–EtO–\(\mathrm{C_6H_4}\)–OH) \(\gt\) Ph–OH"),
  note=MISNUM)

q(37, GOC,
  p(r"A flask contains a mixture of isohexane and 3-methylpentane. One of the liquids boils at \(63^\circ\mathrm{C}\) while the other boils at \(60^\circ\mathrm{C}\). What is the best way to separate the two liquids and which one will be distilled out first?"),
  opts("simple distillation, isohexane", "simple distillation, 3-methylpentane", "fractional distillation, 3-methylpentane", "fractional distillation, isohexane"),
  ["D"],
  p(r"Fractional distillation is generally used if the boiling point difference is small. (Boiling point of 3-methylpentane = \(63^\circ\mathrm{C}\), isohexane = \(60^\circ\mathrm{C}\).) The liquid having the lower boiling point comes out first in fractional distillation."),
  note=MISNUM)

q(38, "Structure of Atom",
  p(r"For the Balmer series in the spectrum of H atom, \(\bar{\nu} = R_H\left[\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right]\), the correct statements among (I) to (IV) are",
    "(I) As wavelength decreases, the lines in the series converge",
    r"(II) The integer \(n_1\) is equal to 2",
    r"(III) The lines of longest wavelength correspond to \(n_2 = 3\)",
    "(IV) The ionization energy of hydrogen can be calculated from wave number of these lines"),
  opts("(I), (III), (IV)", "(I), (II), (IV)", "(II), (III), (IV)", "(I), (II), (III)"),
  ["D"],
  p(r"\(\bar{\nu} = R_H\left[\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right]\)",
    "(I) As the wavelength decreases the energy increases, therefore the spectrum lines become closer and form a converging series.",
    r"(II) For the Balmer series, the transitions always end at \(n_1 = 2\).",
    r"(III) At the longest wavelength, the energy difference will be minimum, therefore the excited state will be \(n_2 = 3\), next to the ground state always.",
    r"(IV) \(E = -13.6\dfrac{z^2}{n^2}\) for H atom \(z = 1\)",
    r"So, we cannot find the ionization energy directly from the wave number alone; we also require the transition state (\(n\)) value.",
    "According to the above observation, only (I), (II) and (III) are correct."))

q(39, "The p-Block Elements",
  p(r"The number of bonds between sulphur and oxygen atoms in \(\mathrm{S_2O_8^{2-}}\) and the number of bonds between sulphur and sulphur atoms in rhombic sulphur, respectively, are"),
  opts("8 and 8", "8 and 6", "4 and 6", "4 and 8"),
  ["A"],
  p(r"In \(\mathrm{S_2O_8^{2-}}\), the structure is \(\mathrm{O^-{-}S(=O)_2{-}O{-}O{-}S(=O)_2{-}O^-}\): each sulphur is bonded to two oxygens by S=O bonds and to one terminal \(\mathrm{O^-}\), and the two sulphurs are joined through the O–O peroxo bridge.",
    "No. of S – O bonds = 8",
    r"Rhombic sulphur (\(\mathrm{S_8}\))",
    "No. of S – S bonds = 8"))

at(12)

q(40, "Practical Chemistry",
  p("The strength of an aqueous NaOH solution is most accurately determined by titrating (Note: consider that an appropriate indicator is used)"),
  opts(r"Aq. NaOH in a volumetric flask and concentrated \(\mathrm{H_2SO_4}\) in a conical flask",
       "Aq. NaOH in a burette and aqueous oxalic acid in a conical flask",
       "Aq. NaOH in a pipette and aqueous oxalic acid in a burette",
       r"Aq. NaOH in a burette and concentrated \(\mathrm{H_2SO_4}\) oxalic in a conical flask"),
  ["B"],
  p(r"Oxalic acid being a primary standard solution and \(\mathrm{H_2SO_4}\) being a secondary standard solution, oxalic acid will be used for calculation of the strength of NaOH."))

q(41, "Surface Chemistry",
  p("As per Hardy–Schulze formulation, the flocculation values of the following for ferric hydroxide sol are in the order"),
  opts(r"\(\mathrm{K_3[Fe(CN)_6]} \lt \mathrm{K_2CrO_4} \lt \mathrm{KBr} = \mathrm{KNO_3} = \mathrm{AlCl_3}\)",
       r"\(\mathrm{K_3[Fe(CN)_6]} \lt \mathrm{K_2CrO_4} \lt \mathrm{AlCl_3} \lt \mathrm{KBr} \lt \mathrm{KNO_3}\)",
       r"\(\mathrm{K_3[Fe(CN)_6]} \gt \mathrm{AlCl_3} \gt \mathrm{K_2CrO_4} \gt \mathrm{KBr} \gt \mathrm{KNO_3}\)",
       r"\(\mathrm{AlCl_3} \gt \mathrm{K_3[Fe(CN)_6]} \gt \mathrm{K_2CrO_4} \gt \mathrm{KBr} = \mathrm{KNO_3}\)"),
  ["A"],
  p("According to the Hardy–Schulze rule, the greater the valency of the oppositely charged ion of the electrolyte being added, the faster is the coagulation.",
    r"Coagulation value or flocculation value \(\propto \dfrac{1}{\text{Coagulation power}}\)"))

q(42, "Alcohols, Phenols and Ethers",
  p("The major product of the following reaction is",
    img(42, 12, (140, 680, 480, 770),
        "A diene alcohol: a chain with two trisubstituted double bonds, one end an isopropylidene group (two H3C on one carbon), the other end a CH2OH group next to a double bond carrying a methyl group, with reagent dil. H2SO4 over the arrow")),
  [{"label": "A", "body": img(42, 12, (140, 830, 350, 915),
        "An open-chain diol: a tertiary carbon bearing two H3C and OH on the left, a chain, and on the right a carbon bearing OH and CH3 next to a CH2OH-type group")},
   {"label": "B", "body": img(42, 12, (140, 945, 310, 1100),
        "A cyclopentane ring carrying a methyl group and a vinyl group, and a side-chain carbon bearing OH, CH3 and H3C")},
   {"label": "C", "body": img(42, 12, (140, 1125, 310, 1320),
        "A cyclohexene ring with a methyl group on the double bond, and a side-chain carbon bearing OH, CH3 and H3C")},
   {"label": "D", "body": img(42, 12, (140, 1350, 390, 1445),
        "An open-chain triol: a carbon bearing two H3C and OH, a chain, and a carbon bearing OH and CH3 next to a CH2OH group")}],
  ["C"],
  p(img(42, 29, (140, 815, 985, 945),
        "Mechanism: protonation of the allylic alcohol and loss of water gives a CH2 cation; the other double bond attacks it to form a six-membered ring carrying a cation (with an isopropyl group); water adds to give the cyclohexene with a methyl group and a C(CH3)2OH group")))

q(43, "Haloalkanes and Haloarenes",
  p("The decreasing order of reactivity towards dehydrohalogenation (E1) reaction of the following compounds is",
    img(43, 13, (140, 140, 600, 285),
        "Four alkyl chlorides: (A) 1-chlorobutane; (B) 4-chlorobut-1-ene (chlorine on the end carbon of a chain with a terminal double bond); (C) 2-chlorobutane; (D) 3-chlorobut-1-ene (chlorine on the carbon next to a terminal double bond)")),
  opts(r"B \(\gt\) D \(\gt\) C \(\gt\) A", r"D \(\gt\) B \(\gt\) C \(\gt\) A", r"B \(\gt\) A \(\gt\) D \(\gt\) C", r"B \(\gt\) D \(\gt\) A \(\gt\) C"),
  ["B"],
  p("In an elimination reaction of first order, the reaction proceeds via carbocation formation, therefore the stability of the carbocation decides the speed of the E1 reaction. The greater the stability of the carbocation, the faster the reaction will be."))

at(13)

q(44, "The s-Block Elements",
  p("When gypsum is heated to 393 K, it forms"),
  opts(r"Anhydrous \(\mathrm{CaSO_4}\)", r"\(\mathrm{CaSO_4 \cdot 0.5\,H_2O}\)", r"\(\mathrm{CaSO_4 \cdot 5\,H_2O}\)", "Dead burnt plaster"),
  ["B"],
  p("When gypsum is heated at 373 K, it loses its water of crystallization (all but half a molecule of water) and becomes calcium sulphate hemihydrate.",
    r"\(\mathrm{CaSO_4 \cdot 2H_2O} \xrightarrow{393\,K} \mathrm{CaSO_4 \cdot \dfrac{1}{2}H_2O}\)"))

q(45, "Biomolecules",
  p("Which of the following statement is not true for glucose"),
  opts(r"Glucose exists in two crystalline forms \(\alpha\) and \(\beta\)", "Glucose reacts with hydroxylamine to form oxime",
       "Glucose gives Schiff's test for aldehyde", "The pentaacetate of glucose does not react with hydroxylamine to give oxime"),
  ["C"],
  p(r"Glucose does not react with Schiff's reagent although it has an aldehydic group. After internal cyclisation, it forms the \(\alpha\)-anomer. In these forms the free aldehydic group is not present. So, it does not give a reaction of the aldehydic group."),
  note=MISNUM)

q(46, "Thermodynamics",
  p("The magnitude of work done by a gas that undergoes a reversible expansion along the path ABC shown in the figure is ___________",
    img(46, 13, (140, 1020, 360, 1175),
        "Pressure (Pa) against volume (m^3) graph: horizontal line from A (pressure 8 Pa) to B at volume 8 m^3, then a straight line down to the volume axis at 12 m^3; the axes meet at (2, 2); pressure marks 4, 6, 8, 10 and volume marks 4, 6, 8, 10, 12")),
  [],
  {"value": 48, "tolerance": 0},
  p("Work done = area covered by the diagram",
    r"\(= \dfrac{1}{2} \times \text{(sum of parallel sides)} \times \text{height}\)",
    r"\(= \dfrac{1}{2} \times (10 + 6) \times 6\)", r"\(= \dfrac{1}{2} \times 16 \times 6\)", r"\(= 48\ \mathrm{J}\)"),
  status="NEEDS_REVIEW",
  note="Check the figure and NTA's final key. The printed working (48 J) takes the area of the trapezium above the horizontal axis, but that axis is drawn at P = 2 Pa (the axes meet at (2, 2)). Measured down to P = 0, the work along ABC is 8 × (8 − 2) + (8 + 2)/2 × (12 − 8) = 48 + 20 = 68 J. Keep 48 if NTA's key gives 48 (the intended reading treats the axes as P = 0); otherwise set 68 or mark BONUS. The printed key's 1.52 for this number belongs to neither question.")

q(47, "Some Basic Concepts of Chemistry",
  p(r"The volume (in mL) of 0.125 M \(\mathrm{AgNO_3}\) required to quantitatively precipitate chloride ions in 0.3 g of \(\mathrm{[Co(NH_3)_6]Cl_3}\) is _________.",
    r"\(M_{\mathrm{[Co(NH_3)_6]Cl_3}} = 267.46\) g/mol", r"\(M_{\mathrm{AgNO_3}} = 169.87\) g/mol"),
  [],
  {"value": 26.86, "tolerance": 0.06},
  p(r"\(\mathrm{[ML_6]Cl_3} + 3\mathrm{AgNO_3} \rightarrow 3\mathrm{AgCl}\)  (0.3 g of the complex; \(v\) mL of 0.125 M \(\mathrm{AgNO_3}\))",
    r"\(\dfrac{0.3}{267.46} \times 3 = 0.125 \times V \times 10^{-3}\)",
    r"or \(V = \dfrac{0.3 \times 3 \times 1000}{267.46 \times 0.125} = 26.92\) mL"),
  note="The printed key gives 26.80 and the printed working gives 26.92. The accepted answer is set to cover both (26.86, tolerance 0.06).")

q(48, "Some Basic Concepts of Chemistry",
  p("Ferrous sulphate heptahydrate is used to fortify foods with iron. The amount (in grams) of the salt required to achieve 10 ppm of iron in 100 kg of wheat is ___________.",
    "Atomic weight Fe = 55.85, S = 32.00, O = 16.00"),
  [],
  {"value": 4.96, "tolerance": 0.02},
  p(r"\(10 = \dfrac{\text{Mass of Fe(ing)}}{100 \times 1000} \times 10^6\)",
    "Mass of Fe = 1 gm",
    r"Molar mass of \(\mathrm{FeSO_4 \cdot 7H_2O} = 277.85\)",
    "Mass of Fe is 56 gm in 1 mole",
    r"So, 1 gm in \(\dfrac{1}{56}\) mole",
    r"Therefore, \(\dfrac{1}{56} \times 277.85 = 4.97\)"),
  note="The printed key gives 4.95 and the printed working gives 4.97. The accepted answer is set to cover both (4.96, tolerance 0.02).")

at(14)

q(49, "Electrochemistry",
  p("What would be the electrode potential for the given half-cell reaction at pH = 5",
    r"\(2\mathrm{H_2O} \rightarrow \mathrm{O_2} + 4\mathrm{H^+} + 4e^-\), \(E^{\mathrm{red}}_0 = 1.23\) V (\(R = 8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}\), Temp = 298 K, oxygen under std. pressure of 1 bar)"),
  [],
  {"value": -0.93, "tolerance": 0.01},
  p("From the given data",
    r"\(E_{OP} = E^\circ_{OP} - \dfrac{0.059}{4}\log[\mathrm{H^+}]^4\)",
    r"\(E_{OP} = -1.23 - \dfrac{0.0591}{4}\log[\mathrm{H^+}]^4\)",
    r"\(= -1.23 + 0.0591 \times \mathrm{pH} = -1.23 + 0.0591 \times 5\)",
    r"\(= -1.23 + 0.2955 = -0.9345\ \mathrm{V} = -0.93\ \mathrm{V}\)"),
  key='Verified on review (printed key: 48.00, which belongs to Q46)',
  note="The printed key's 48.00 is Q46's value. For the oxidation 2H2O → O2 + 4H+ + 4e⁻, E = −1.23 − (0.0591/4) log[H+]⁴ = −1.23 + 0.0591 × 5 = −0.93 V, as in the printed working (Vedantu's solution 46).")

q(50, "Biomolecules",
  p("The number of chiral centres in penicillin is"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(50, 30, (140, 1340, 450, 1465),
        "Structure of penicillin: an acylamino group R-CO-NH on a four-membered beta-lactam ring (with C=O and N) fused to a five-membered ring containing S, two CH3 groups on one carbon and a COOH group; stars mark the chiral carbons"),
    "Star marked atoms are chiral centres. Penicillin has three chiral centres."))

paper.save()
