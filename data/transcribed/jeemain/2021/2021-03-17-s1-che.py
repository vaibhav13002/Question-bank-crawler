"""17 Mar 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(1, 2, (170, 280, 640, 352), "ethyl acetoacetate, CH3-CO-CH2-CO-OC2H5, treated with ethylene glycol and H+ gives A (major product)", level=215),
    'The product "A" in the above reaction is :'),
  opts(img(1, 2, (200, 395, 375, 525), "option 1: cyclobutanone ring with C=O at the top left carbon and, on the bottom right carbon, both OC2H5 and OH", level=215),
       img(1, 2, (630, 410, 800, 525), "option 2: five-membered cyclic ketal (1,3-dioxolane) on a carbon bearing CH3 and CH2-COOH", level=215),
       img(1, 2, (200, 550, 385, 660), "option 3: five-membered cyclic ketal (1,3-dioxolane) on a carbon bearing CH3 and CH2-CO-OC2H5", level=215),
       img(1, 2, (640, 530, 825, 655), "option 4: open-chain compound with the carbon bearing CH3, OH and O-CH2CH2-OH, attached to CH2-CO-OC2H5", level=215)),
  ["C"],
  p(img(1, 2, (170, 685, 660, 790), "ethyl acetoacetate with ethylene glycol and H+ gives the cyclic ketal (1,3-dioxolane) at the ketone carbon, leaving the ester CH2-CO-OC2H5 unchanged", level=215)))

q(2, "Environmental Chemistry",
  p("Reducing smog is a mixture of :"),
  opts(r"Smog, fog and \(\mathrm{N_2O_3}\)", r"Smog, fog and \(\mathrm{SO_2}\)", r"Smog, fog and \(\mathrm{CH_2{=}CH{-}CHO}\)", r"Smog, fog and \(\mathrm{O_3}\)"),
  ["B"],
  p(r"Classical smog occurs in cool humid climate, it is a mixture of smoke, fog and \(\mathrm{SO_2}\). It is known as reducing smog."))

q(3, "The d- and f-Block Elements",
  p("What is the spin-only magnetic moment value (BM) of divalent metal ion with atomic number 25, in it's aqueous solution ?"),
  opts("5.92", "5.26", "zero", "5.0"),
  ["A"],
  p(r"\(\mathrm{_{25}Mn = [Ar]3d^5 4s^2}\); \(\mathrm{Mn^{2+} = [Ar]3d^5 4s^0}\)", r"No. of unpaired electrons (n) = 5",
    r"\(\mu = \sqrt{n(n+2)}\) BM \(= \sqrt{5 \times 7} = \sqrt{35} = 5.92\) BM"))

at(3)

q(4, "Amines",
  p("Which of the following reaction is an example of ammonolysis ?"),
  opts(r"\(\mathrm{C_6H_5CH_2CN \xrightarrow{[H]} C_6H_5CH_2NH_2}\)",
       r"\(\mathrm{C_6H_5CH_2Cl + NH_3 \longrightarrow C_6H_5CH_2NH_2}\)",
       r"\(\mathrm{C_6H_5COCl + C_6H_5NH_2 \longrightarrow C_6H_5CONHC_6H_5}\)",
       r"\(\mathrm{C_6H_5NH_2 \xrightarrow{HCl} C_6H_5\overset{+}{N}H_3Cl^-}\)"),
  ["B"],
  p("Reaction of alkyl halide with ammonia is called ammonolysis reaction.", r"\(\mathrm{C_6H_5CH_2Cl \xrightarrow{NH_3} C_6H_5CH_2NH_2}\)"))

q(5, "Classification of Elements and Periodicity in Properties",
  p("The absolute value of the electron gain enthalpy of halogens satisfies :"),
  opts("Cl > F > Br > I", "Cl > Br > F > I", "F > Cl > Br > I", "I > Br > Cl > F"),
  ["A"],
  p(r"Electron gain enthalpy \(\Delta H_{eg}\) (kJ/mole): F \(-328\), Cl \(-349\), Br \(-325\), I \(-295\)."))

q(6, "Electrochemistry",
  p("The correct order of conductivity of ions in water is :"),
  opts(r"\(\mathrm{K^+ > Na^+ > Cs^+ > Rb^+}\)", r"\(\mathrm{Cs^+ > Rb^+ > K^+ > Na^+}\)",
       r"\(\mathrm{Rb^+ > Na^+ > K^+ > Li^+}\)", r"\(\mathrm{Na^+ > K^+ > Rb^+ > Cs^+}\)"),
  ["B"],
  p("Smaller the size of ion greater the hydration of ion. So, ionic mobility is lesser then conductivity of ion decreases.",
    r"Order of conductivity of \(\mathrm{Li^+}\), \(\mathrm{Na^+}\), \(\mathrm{K^+}\), \(\mathrm{Rb^+}\) and \(\mathrm{Cs^+}\) in water is: \(\mathrm{Li^+ \lt Na^+ \lt K^+ \lt Rb^+ \lt Cs^+}\)"))

q(7, "Hydrogen",
  p("The incorrect statement(s) about heavy water is (are)", "(A) used as a moderator in nuclear reactor",
    "(B) obtained as a by-product in fertilizer industry", "(C) used for the study of reaction mechanism",
    "(D) has a higher dielectric constant than water", "Choose the correct answer from the options given below :"),
  opts("(D) only", "(B) only", "(C) only", "(B) and (D) only"),
  ["A"],
  p("(1) It is widely used as moderator in nuclear reactors.", "(2) It can be prepared as a by-product in some fertilizer industries.",
    "(3) It is used in exchange reactions for the study of the reaction mechanism.",
    r"(4) Dielectric constant (\(\mathrm{C^2/N.m^2}\)): (a) \(\mathrm{D_2O}\) 78.06; (b) \(\mathrm{H_2O}\) 78.39 (From NCERT Page No. 282)"))

at(4)

q(8, "Biomolecules",
  p("Which of the following is correct structure of tyrosine ?"),
  opts(img(8, 4, (200, 195, 400, 325), "option 1: H2N-CH(COOH)-CH2 attached to a benzene ring with OH at the para position", level=215),
       img(8, 4, (630, 170, 840, 317), "option 2: H2N-CH(COOH)-CH2-CH2 attached to a benzene ring with OH at the meta position", level=215),
       img(8, 4, (200, 330, 400, 462), "option 3: H2N-CH(COOH)-CH2 attached to a benzene ring with OH at the meta position", level=215),
       img(8, 4, (630, 310, 870, 468), "option 4: H2N-CH(COOH)-CH2-CH2 attached to a benzene ring with OH at the para position", level=215)),
  ["A"],
  p("From NCERT pg. 413 (Biomolecules)"))

q(9, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is an aromatic compound ?"),
  opts(img(9, 4, (200, 580, 280, 662), "option 1: cyclopentadienyl anion, a five-membered ring with two C=C and a negative charge on the remaining carbon", level=215),
       img(9, 4, (414, 565, 485, 652), "option 2: cyclopentadienyl cation, a five-membered ring with two C=C and a positive charge on the remaining carbon", level=215),
       img(9, 4, (635, 578, 715, 668), "option 3: five-membered ring with one C=C and two negative charges on carbons", level=215),
       img(9, 4, (852, 580, 915, 662), "option 4: cyclopentadiene, a five-membered ring with two C=C and one CH2", level=215)),
  ["A"],
  p(img(9, 4, (175, 692, 255, 768), "cyclopentadienyl anion", level=215), "According to Huckel's rule it is aromatic."))

q(10, "General Principles and Processes of Isolation of Elements",
  p(img(10, 4, (185, 845, 775, 1375), "Ellingham diagram: standard Gibbs energy change per mol of O2 (from 0 to -1200 kJ/mol) against temperature (273 K to 2273 K) for the oxidations of Cu, Fe, CO, Zn, C (to CO2 and to CO), Al and Mg, marked with a point A where the Al and Mg lines cross and a sudden increase in slope", level=215),
    "The point of intersection and sudden increase in the slope, in the diagram given below, respectively, indicates :"),
  opts(r"\(\Delta G \lt 0\) and decomposition of the metal oxide", r"\(\Delta G = 0\) and reduction of the metal oxide",
       r"\(\Delta G = 0\) and melting or boiling point of the metal oxide", r"\(\Delta G \gt 0\) and decomposition of the metal oxide"),
  ["C"],
  p(r"At the point of intersection \(\Delta G = 0\) and when slope of graph suddenly increase represent the melting point of metal due to increase in entropy change."))

at(5)

q(11, "Hydrocarbons",
  p(img(11, 5, (180, 335, 480, 405), "1-methyl-1-vinylcyclohexane (a cyclohexane ring with CH3 and CH=CH2 on the same carbon) treated with HBr in CCl4 gives A (major product)", level=215),
    'Product "A" in the above chemical reaction is :'),
  opts(img(11, 5, (200, 430, 350, 545), "option 1: cyclohexane ring with CH(Br)CH3 on one carbon and CH3 on the next-but-one carbon", level=215),
       img(11, 5, (490, 450, 640, 550), "option 2: 1-methylcyclohexane with a CH2CH2Br chain on the same carbon", level=215),
       img(11, 5, (705, 435, 830, 545), "option 3: cyclohexane ring with Br and CH3 on one carbon and CH3 on a ring carbon two positions away", level=215),
       img(11, 5, (920, 440, 1060, 550), "option 4: cyclohexane ring with Br and a CH(CH3)2 (isopropyl) group on the same carbon", level=215)),
  ["D"],
  p(img(11, 5, (172, 578, 990, 700), "the vinylcyclohexane with HBr in CCl4 gives a secondary carbocation next to the ring; rearrangement (ring expansion shift of a methyl, giving a tertiary ring carbocation bearing an isopropyl group); then Br- adds to give 1-bromo-1-isopropylcyclohexane", level=215)))

q(12, "Practical Chemistry",
  p("Given below are two statements :", r"Statements I : Retardation factor (\(\mathrm{R_f}\)) can be measured in meter/centimetre.",
    r"Statements II : \(\mathrm{R_f}\) value of a compound remains constant in all solvents.",
    "Choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and statement II are false", "Both Statement I and statement II are true",
       "Statement I is false but statement II is true", "Statement I is true but statement II is false"),
  ["A"],
  p("NCERT based."))

q(13, "Chemistry in Everyday Life",
  p("With respect to drug-enzyme interaction, identify the wrong statement."),
  opts("Allosteric inhibitor competes with the enzyme's active site", "Non-Competitive inhibitor binds to the allosteric site",
       "Competitive inhibitor binds to the enzyme's active site", "Allosteric inhibitor changes the enzyme's active site"),
  ["A"],
  p("Drugs compete with the natural substrate for their attachment on the active sites of enzymes. Such drugs are called competitive inhibitors."))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Mesityl oxide is a common name of :"),
  opts("3-Methyl cyclohexane carbaldehyde", "4-Methyl pent-3-en-2-one", "2,4-Dimethyl pentan-3-one", "4-Methyl cyclohexanone"),
  ["B"],
  p(img(14, 6, (175, 125, 272, 192), "structure of 4-methyl pent-3-en-2-one: (CH3)2C=CH-CO-CH3", level=215)))

at(6)

q(15, "Chemical Bonding and Molecular Structure",
  p("Which of the following compound CANNOT act as a Lewis base ?"),
  opts(r"\(\mathrm{ClF_3}\)", r"\(\mathrm{PCl_5}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{NF_3}\)"),
  ["B"],
  p(r"\(\mathrm{PCl_5}\) has empty d-orbital in valence shell so that it can accept a pair of electrons (from a Lewis base). So \(\mathrm{PCl_5}\) act as a Lewis acid."))

q(16, "Amines",
  p(r"Hoffmann bromomide degradation of benzamide gives product A, which upon heating with \(\mathrm{CHCl_3}\) and NaOH gives product B,", "The structures of A and B are :"),
  opts(img(16, 6, (225, 540, 495, 655), "option 1: A is aniline (benzene ring with NH2); B is phenyl isocyanide (benzene ring with NC)", level=215),
       img(16, 6, (225, 675, 550, 790), "option 2: A is aniline (benzene ring with NH2); B is 2-aminobenzaldehyde (benzene ring with NH2 and CHO on adjacent carbons)", level=215),
       img(16, 6, (225, 800, 550, 945), "option 3: A is 4-bromobenzamide (CONH2 and Br para on a benzene ring); B is the same ring with CONH2, CHO ortho to it and Br para", level=215),
       img(16, 6, (225, 960, 545, 1105), "option 4: A is 4-bromoaniline (NH2 and Br para on a benzene ring); B is 2-amino-5-bromobenzaldehyde (NH2, CHO and Br on the ring)", level=215)),
  ["A"],
  p(img(16, 6, (170, 1150, 780, 1335), "benzamide with Br2/NaOH (Hofmann bromamide reaction) gives aniline; aniline with CHCl3/NaOH (carbylamine reaction) gives phenyl isocyanide", level=215)))

at(7)

q(17, "Surface Chemistry",
  p("A colloidal system consisting of a gas dispersed in a solid is called a/an :"),
  opts("solid sol", "gel", "aerosol", "foam"),
  ["A"],
  p("Dispersed phase (DP), dispersion medium (DM) and type of colloid: (1) Gas in Solid: solid sol; (2) Liquid in Solid: gel; (3) Solid in Gas: aerosol; (4) Gas in Liquid: foam."))

q(18, "Haloalkanes and Haloarenes",
  p(img(18, 7, (170, 420, 465, 540), "chlorobenzene with NaOH gives sodium phenoxide (benzene ring with O-Na+)", level=215),
    "The above reaction requires which of the following reaction conditions ?"),
  opts("573 K, 300 atm", "623 K, 300 atm", "573 K, Cu, 300 atm", "623 K, Cu, 300 atm"),
  ["B"],
  p("This is a Dow's reaction (from NCERT)"))

q(19, "The d- and f-Block Elements",
  p("Given below are two statements :", "Statements I : Potassium permanganate on heating at 573 K forms potassium manganite.",
    "Statements II : Both potassium permanganate and potassium manganate are tetrahedral and paramagnetic in nature.",
    "in the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and statement II are false", "Statement I is false but statement II are true",
       "Statement I is true but statement II is false", "Both Statement I and statement II are true"),
  ["C"],
  p(r"S-1 : \(\mathrm{KMnO_4 \xrightarrow{573\ K} K_2MnO_4 + MnO_2 + O_2}\)",
    r"S-2 : \(\mathrm{KMnO_4 \Rightarrow Mn^{7+} \Rightarrow}\) Diamagnetic. \(\mathrm{K_2MnO_4 \Rightarrow Mn^{6+} \Rightarrow}\) Paramagnetic."))

q(20, "Chemical Bonding and Molecular Structure",
  p("A central atom in a molecule has two lone pairs of electrons and forms single bonds.", "The shape of this molecule is :"),
  opts("see-saw", "trigonal pyramidal", "planar triangular", "T-shaped"),
  ["D"],
  p(r"2lp + 3bp \(\Rightarrow\) St. No = 5", r"Hybridisation = \(\mathrm{sp^3d}\).",
    img(20, 7, (170, 1255, 360, 1385), "T-shaped molecule AB3: central atom A with two B atoms above and below and one B to the right, and two lone pairs on the left", level=215)))

at(8)

q(21, "Equilibrium",
  p(r"0.01 moles of a weak acid HA (\(\mathrm{K_a = 2.0 \times 10^{-6}}\)) is dissolved in 1.0 L of 0.1 M HCl solution. The degree of dissociation of HA is________ \(\times 10^{-5}\) (Round off to the Nearest Integer).",
    "[Neglect volume change on adding HA. Assume degree of dissociation << 1]"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{HCl \longrightarrow H^+ + Cl^-}\): 0.1, 0.1, 0.1",
    r"\(\mathrm{HA(aq) \rightleftharpoons H^+(aq) + A^-(aq)}\), \(K_a = 2 \times 10^{-6}\)",
    r"Initially \(10^{-2}\), 0.1, 0; at equilibrium \(10^{-2}(1-\alpha) \approx 10^{-2}\), \(0.1 + 10^{-2}\alpha \approx 0.1\), \(10^{-2}\alpha\).",
    r"\(K_a = \dfrac{(0.1)(10^{-2}\alpha)}{10^{-2}} = 2 \times 10^{-6}\)", r"\(\alpha = 2 \times 10^{-5}\), so X = 2"))

q(22, "States of Matter",
  p(r"The pressure exerted by a non-reactive gaseous mixture of 6.4 g of methane and 8.8 g of carbon dioxide in a 10 L vessel at \(27^\circ\)C is ______ kPa. (Round off to the Nearest Integer).",
    "[Atomic mass : C : 12.0 u, H : 1.0 u, O : 16.0 u]"),
  [], {"value": 150, "tolerance": 0},
  p(r"\(n_{CH_4} = \dfrac{6.4}{16} = 0.4\)", r"\(n_{CO_2} = \dfrac{8.8}{44} = 0.2\)", r"\(n_{Total} = 0.6\)",
    r"\(P = \dfrac{n_{Total}RT}{V} = \dfrac{0.6 \times 8.314 \times 300}{10} = 149.65 \approx 150\)"))

q(23, "Solutions",
  p(r"The mole fraction of a solute in a 100 molal aqueous solution is _____ \(\times 10^{-2}\). (Round off to the Nearest Integer).",
    "[Given : Atomic mass : H : 1.0 u, O : 16.0 u]"),
  [], {"value": 64, "tolerance": 0},
  p(r"Molality \(= \dfrac{n_{solute}}{W_{solvent}} \times 1000\)",
    r"\(100 = \dfrac{X_{solute} \times 1000}{X_{solvent} \times M_{solvent}}\)",
    r"\(100 = \left[\dfrac{X_{solute}}{1 - X_{solute}}\right] \times \dfrac{1000}{18}\)",
    r"\([1 - X_{solute}]\,18 = 10X_{solute}\)", r"\(18 = 28X_{solute}\)",
    r"\(X_{solute} = \dfrac{18}{28} = \dfrac{9}{14} = 0.6428 = 0.643 = 64.3 \times 10^{-2}\)"))

at(9)

q(24, "Solutions",
  p(r"The oxygen dissolved in water exerts a partial pressure of 20 kPa in the vapour above water. The molar solubility of oxygen in water is _____ \(\times 10^{-5}\) mol \(\mathrm{dm^{-3}}\). (Round off to the Nearest Integer).",
    r"[Given : Henry's law constant = \(K_H\) : \(8.0 \times 10^4\) kPa for \(\mathrm{O_2}\). Density of water with dissolved oxygen = 1.0 kg \(\mathrm{dm^{-3}}\)]"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(P_{(g)} = [K_H]X\)", r"\(20 \times 10^3 = [8 \times 10^4 \times 10^3]\) Solubility",
    r"Solubility \(= \dfrac{20}{8 \times 10^4} = 2.5 \times 10^{-4} = 25 \times 10^{-5}\)"))

q(25, "Chemical Kinetics",
  p(r"For a certain first order reaction 32% of the reactant is left after 570 s. The rate constant of this reaction is ______ \(\times 10^{-3}\ \mathrm{s^{-1}}\). (Round off to the Nearest Integer).",
    r"[Given : \(\log_{10}2 = 0.301\), \(\ln 10 = 2.303\)]"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(k = \dfrac{1}{t}\ln\left[\dfrac{a}{a-x}\right]\)", r"\(k = \dfrac{2.303}{570}\log\left[\dfrac{100}{32}\right]\)",
    r"\(= \dfrac{2.303}{570}\left[\log 10^2 - \log 2^5\right]\)", r"\(= \dfrac{2.303}{570}[2 - 5 \times 0.3]\)",
    r"\(= \dfrac{2.303}{570} \times 0.5 = 2 \times 10^{-3}\ \mathrm{sec^{-1}}\)"))

q(26, "Thermodynamics",
  p(r"The standard enthalpies of formation of \(\mathrm{Al_2O_3}\) and CaO are \(-1675\) kJ \(\mathrm{mol^{-1}}\) and \(-635\) kJ \(\mathrm{mol^{-1}}\) respectively. For the reaction",
    r"\(\mathrm{3CaO + 2Al \longrightarrow 3Ca + Al_2O_3}\) the standard reaction enthalpy \(\Delta_r H^\circ\) = ______ kJ. (Round off to the Nearest Integer)."),
  [], {"value": 230, "tolerance": 0},
  p(r"\(\mathrm{3CaO + 2Al \longrightarrow 3Ca + Al_2O_3}\)",
    r"\(\Delta H^\circ_{reaction} = 3\Delta H^\circ_f(\mathrm{Ca,s}) + \Delta H^\circ_f(\mathrm{Al_2O_3,s}) - 3\Delta H^\circ_f(\mathrm{CaO,s}) - 2\Delta H^\circ_f(\mathrm{Al,s})\)",
    r"\(= 0 + (-1675) - 3(-635) - 0 = -1675 + 1905 = 230\) kJ"),
  key="Verified on review (printed key: 230)",
  note="The source prints the enthalpy of formation of CaO as -625 kJ/mol, but its key (230) and working use -635 kJ/mol, the standard value; the question was restored to -635. Then 0 + (-1675) - 3(-635) - 0 = 230 kJ.")

at(10)

q(27, "Structure of Atom",
  p(r"A certain orbital has n = 4 and \(\mathrm{m_L = -3}\). The number of radial nodes in this orbital is ________ . (Round off to the Nearest Integer)."),
  [], {"value": 0, "tolerance": 0},
  p(r"n = 4, possible value of \(\ell\) = 0, 1, 2, 3", r"As m = \(-3\) so only possible value of \(\ell\) is 3",
    r"For \(\ell = 3\), m = \(-3, -2, -1, 0, +1, +2, +3\)", r"Radial node \(= n - \ell - 1 = 4 - 3 - 1 = 0\)"))

q(28, "Redox Reactions",
  p(r"15 mL of aqueous solution of \(\mathrm{Fe^{2+}}\) in acidic medium completely reacted with 20 mL of 0.03 M aqueous \(\mathrm{Cr_2O_7^{2-}}\). The molarity of the \(\mathrm{Fe^{2+}}\) solution is ________ \(\times 10^{-2}\) M. (Round off to the Nearest Integer)."),
  [], {"value": 24, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + Fe^{2+} \longrightarrow Cr^{3+} + Fe^{3+}}\)", "VF = 6, VF = 1",
    r"milli eq. of \(\mathrm{Cr_2O_7^{2-}}\) = milli eq. of \(\mathrm{Fe^{2+}}\)", r"\(6(0.03 \times 20) = 1(M \times 15)\)",
    r"\(M = 6(0.03)4/3 = 0.24\) M", r"\(M = 24 \times 10^{-2}\) M"))

q(29, "The p-Block Elements",
  p(r"The reaction of white phosphorus on boiling with alkali in inert atmosphere resulted in the formation of product 'A'. The reaction of 1 mol of 'A' with excess of \(\mathrm{AgNO_3}\) in aqueous medium gives ______ mol(s) of Ag. (Round off to the Nearest Integer)."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{P_4 + 3OH^- + 3H_2O \to PH_3 + 3H_2PO_2^-}\) (A is \(\mathrm{H_2PO_2^-}\))",
    r"\(\mathrm{H_2PO_2^- + 4Ag^+ + 2H_2O \to 4Ag + H_3PO_4 + 3H^+}\)", "1 mole of A with excess Ag+ gives 4 mole of Ag"))

q(30, "Some Basic Concepts of Chemistry",
  p(img(30, 10, (170, 878, 410, 990), "benzene treated with HNO3 and H2SO4 gives nitrobenzene (benzene ring with NO2)", level=215),
    r"In the above reaction, 3.9 g of benzene on nitration gives 4.92 g of nitrobenzene. The percentage yield of nitrobenzene in the above reaction is ________ %. (Round off to the Nearest Integer).",
    "(Given : Atomic mass : C : 12.0 u, H : 1.0 u, O : 16.0 u, N : 14.0 u)"),
  [], {"value": 80, "tolerance": 0},
  p(r"\(\mathrm{C_6H_6 \xrightarrow[H_2SO_4]{HNO_3} C_6H_5NO_2}\)", r"\(\left(\dfrac{3.9}{78}\right)\) mole gives \(\left(\dfrac{3.9}{78}\right)\) mole",
    r"Weight of \(\mathrm{(C_6H_5NO_2)_{theoretical}} = \dfrac{3.9}{78} \times 123 = 6.15\) g",
    r"% yield of reaction \(= \dfrac{W_{actual}}{W_{theoretical}} \times 100 = \dfrac{4.92}{6.15} \times 100 = 80\)%"))

paper.save()
