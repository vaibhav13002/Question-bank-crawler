"""12 Jan 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s1-che")
q, img, at = paper.q, paper.img, paper.at

ALD = "Aldehydes, Ketones and Carboxylic Acids"
COORD = "Coordination Compounds"
ENV = "Environmental Chemistry"
EQ = "Equilibrium"

at(20)

q(1, ALD,
  p(r"In the following reaction : Aldehyde + Alcohol \(\xrightarrow{\mathrm{HCl}}\) Acetal",
    r"Aldehyde : HCHO, \(\mathrm{CH_3CHO}\); Alcohol : tBuOH, MeOH",
    "The best combination is"),
  opts(r"\(\mathrm{CH_3CHO}\) and MeOH", "HCHO and MeOH", r"\(\mathrm{CH_3CHO}\) and tBuOH", "HCHO and tBuOH"),
  ["B"],
  p(r"Aldehyde + Alcohol \(\xrightarrow{\mathrm{HCl}}\) Acetal",
    "This is nucleophilic addition reaction in which less steric hindrance should be present.",
    r"So best combination is \(\mathrm{H{-}CHO + CH_3{-}OH}\)"))

q(2, "Chemical Bonding and Molecular Structure",
  p("Among the following four aromatic compounds, which one will have the lowest melting point ?"),
  opts(img(2, 20, (220, 905, 385, 975), "2-Naphthol: two fused benzene rings with an OH group on the second ring"),
       img(2, 20, (728, 905, 830, 975), "Naphthalene: two fused benzene rings"),
       img(2, 20, (215, 975, 350, 1105), "Phthalic acid: a benzene ring with two adjacent COOH groups"),
       img(2, 20, (733, 975, 890, 1105), "A tricyclic compound: benzene ring fused to a second benzene ring fused to a ring with two C=O groups (a quinone), with CH3 on each of the two carbonyl-bearing carbons")),
  ["B"],
  p("Non polar compound have weak vanderwaal attraction force, so their melting point is lowest",
    img(2, 20, (560, 1170, 665, 1230), "Naphthalene: two fused benzene rings")))

q(3, "Classification of Elements and Periodicity in Properties",
  p(r"The element with \(Z = 120\) (not yet discovered) will be an/a -"),
  opts("Alkaline earth metal", "Alkali metal", "Transition metal", "Inner transition metal"),
  ["A"],
  p(r"\(Z = 120\)", r"Its general electronic configuration can be represented as \(\mathrm{[Noble]\,ns^2}\)"))

at(21)

q(4, "Structure of Atom",
  p(r"What is the work function of the metal if the light of wavelength \(4000\,\text{Å}\) generates photoelectrons of velocity \(6 \times 10^{5}\ \mathrm{ms^{-1}}\) from it ?",
    r"(Mass of electron \(= 9 \times 10^{-31}\) kg; Velocity of light \(= 3 \times 10^{8}\ \mathrm{ms^{-1}}\); Plank's constant \(= 6.626 \times 10^{-34}\) Js; Charge of electron \(= 1.6 \times 10^{-19}\ \mathrm{JeV^{-1}}\))"),
  opts("4.0 eV", "0.9 eV", "2.1 eV", "3.1 eV"),
  ["C"],
  p(r"\(\phi = h\nu - \frac{1}{2}mv^2\)",
    r"\(\phi = \frac{6.626 \times 10^{-34} \times 3 \times 10^{8}}{4000 \times 10^{-10}} - \frac{1}{2} \times 9 \times 10^{-31}\,(6 \times 10^{5})^2\)",
    r"\(\phi = 3.35 \times 10^{-19}\ \mathrm{J}\)",
    r"\(\phi \approx 2.1\) eV"))

q(5, COORD,
  p(r"The pair of metal ions that can give a spin only magnetic moment of 3.9 BM for the complex \(\mathrm{[M(H_2O)_6]Cl_2}\), is -"),
  opts(r"\(\mathrm{V^{2+}}\) and \(\mathrm{Fe^{2+}}\)", r"\(\mathrm{V^{2+}}\) and \(\mathrm{Co^{2+}}\)",
       r"\(\mathrm{Co^{2+}}\) and \(\mathrm{Fe^{2+}}\)", r"\(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{2+}}\)"),
  ["B"],
  p(r"\(\mathrm{V^{2+}}\) and \(\mathrm{Co^{2+}}\)",
    r"\(\mathrm{V^{2+}} = \mathrm{[Ar]}\,3d^3\) (three singly occupied d orbitals)",
    r"3 unpaired electron, spin only magnetic moment \(= 3.89\) B.M.",
    r"\(\mathrm{Co^{2+}} = \mathrm{[Ar]}\,3d^7\) (two orbitals doubly occupied, three singly occupied)",
    r"3 unpaired e \(\Rightarrow \mu = 3.89\) B.M."))

q(6, ALD,
  p("In the following reaction, products A and B are -",
    img(6, 21, (170, 825, 720, 945),
        "Reaction scheme: the keto-aldehyde CH3-CO-C(CH3)2-CH2-CH2-CHO (a methyl ketone whose alpha carbon carries two methyl groups, joined by two CH2 groups to a terminal CHO) with dil. NaOH gives A, and A with H3O+ and heat gives B")),
  opts(img(6, 21, (214, 940, 640, 1065),
           "A: a cyclobutane ring with OH and CH3 on one carbon, CH3 and CH3 on the carbon below it, and a CHO group on the adjacent carbon. B: a cyclobutane ring with an exocyclic =CH2, two CH3 groups on the carbon below it and a CHO group"),
       img(6, 21, (214, 1060, 640, 1173),
           "A: a cyclohexanone with 2,2-dimethyl substitution and an OH on the carbon opposite the carbonyl-side. B: the 2,2-dimethylcyclohex-3-enone with a double bond in the ring on the side away from the gem-dimethyl carbon, next to the carbonyl"),
       img(6, 21, (214, 1173, 640, 1310),
           "A: a cyclobutane ring with OH and CH3 on one carbon, CH3 and CH3 on the carbon below it, and a CHO group. B: a cyclobutene ring with CH3 and CHO on the double-bonded carbons and a CH3, CH3 carbon below"),
       img(6, 21, (214, 1310, 640, 1420),
           "A: a 2,2-dimethylcyclohexanone with an OH on the ring carbon opposite the carbonyl. B: a 6,6-dimethylcyclohex-2-enone-type ring with the double bond lower in the ring, away from the carbonyl")),
  ["B"],
  p(img(6, 22, (180, 150, 570, 650),
        "Mechanism: the keto-aldehyde with dil. NaOH forms an enolate (CH2 anion) which attacks the aldehyde intramolecularly to give the six-membered alkoxide ring (2,2-dimethylcyclohexanone with O- on the ring); H+ gives alcohol A (3-hydroxy-2,2-dimethyl-type cyclohexanone with OH); heating (delta) removes water to give the cyclohexenone B")))

at(22)

q(7, "The p-Block Elements",
  p(r"Iodine reacts with concentrated \(\mathrm{HNO_3}\) to yield Y along with other products. The oxidation state of iodine in Y, is -"),
  opts("3", "1", "7", "5"),
  ["D"],
  p(r"\(\mathrm{I_2 + 10\,HNO_3 \longrightarrow 2\,HIO_3 + 10\,NO_2 + 4\,H_2O}\)"))

q(8, "Hydrocarbons",
  p(r"The correct order for acid strength of compounds : \(\mathrm{CH \equiv CH}\), \(\mathrm{CH_3{-}C \equiv CH}\) and \(\mathrm{CH_2 = CH_2}\) is as follows"),
  opts(r"\(\mathrm{CH \equiv CH > CH_2 = CH_2 > CH_3{-}C \equiv CH}\)",
       r"\(\mathrm{CH_3{-}C \equiv CH > CH_2 = CH_2 > HC \equiv CH}\)",
       r"\(\mathrm{HC \equiv CH > CH_3{-}C \equiv CH > CH_2 = CH_2}\)",
       r"\(\mathrm{CH_3{-}CH = CH > CH \equiv CH > CH_2 = CH_2}\)"),
  ["C"],
  p("Acidic strength order",
    r"\(\mathrm{CH \equiv CH > CH_3{-}C \equiv C{-}H > CH_2 = CH_2}\)",
    r"The carbons of \(\mathrm{CH \equiv CH}\) and \(\mathrm{CH_3{-}C \equiv CH}\) are sp hybridised, with the \(\mathrm{CH_3}\) group of propyne showing +I effect; the carbons of \(\mathrm{CH_2 = CH_2}\) are \(sp^2\) hybridised."))

q(9, "Alcohols, Phenols and Ethers",
  p(r"\(\mathrm{CH_3{-}CH_2{-}C(OH)(Ph){-}CH_3}\) (a tertiary alcohol carrying OH, Ph, \(\mathrm{CH_3}\) and \(\mathrm{CH_2CH_3}\) on one carbon) can not be prepared by -"),
  opts(r"\(\mathrm{CH_3CH_2COCH_3 + PhMgX}\)", r"\(\mathrm{PhCOCH_3 + CH_3CH_2MgX}\)",
       r"\(\mathrm{PhCOCH_2CH_3 + CH_3MgX}\)", r"\(\mathrm{HCHO + PhCH(CH_3)CH_2MgX}\)"),
  ["D"],
  p(r"\(\mathrm{HCHO + Ph{-}CH(CH_3){-}CH_2{-}MgX \longrightarrow Ph{-}CH(CH_3){-}CH_2{-}CH_2{-}OH}\)",
    "This gives a primary alcohol, not the given tertiary alcohol."))

at(23)

q(10, "Some Basic Concepts of Chemistry",
  p("50 mL of 0.5 M oxalic acid is needed to neutralize 25 mL of sodium hydroxide solution. The amount of NaOH in 50 mL of the given sodium hydroxide solution is -"),
  opts("20 g", "40 g", "80 g", "10 g"),
  [],
  p("number of equivalent of oxalic acid = number of equivalent of NaOH",
    r"\([n_f \times M \times V]_{\text{(Oxalic acid)}} = [n_f \times M \times V]_{\text{(NaOH)}}\)",
    r"\(2 \times 0.5 \times 50 \times 10^{-3} = 1 \times M \times 25 \times 10^{-3}\)",
    r"\(M_{\mathrm{NaOH}} = 2\ \mathrm{M}\)",
    r"\(n_{\mathrm{NaOH}}\) in 50 ml \(= 50 \times 10^{-3} \times 2 = 0.1\) moles",
    r"\(\therefore\) mass of NaOH \(= 0.1 \times 40 = 4\) gm",
    "Ans. is not given in options So, bonus"),
  status="DROPPED", key="Career Point: question dropped",
  note="The source marks this question as dropped ([DROP], no answer key). Its solution works to 4 g, which is not among the options, so no answer is stored.")

q(11, "Thermodynamics",
  p("For diatomic ideal gas in a closed system, which of the following plots does not correctly describe the relation between various thermodynamic quantities ?"),
  opts(img(11, 23, (218, 975, 420, 1120), "Graph of C_v (vertical axis) against V (horizontal axis): a horizontal straight line, constant C_v"),
       img(11, 23, (728, 975, 930, 1120), "Graph of C_v against T: flat at a low value, then rising steeply in an S-shaped step to a higher flat value"),
       img(11, 23, (218, 1120, 420, 1265), "Graph of U against T: a rising line with a gentle slope, then a steeper segment, then a gentle slope again"),
       img(11, 23, (728, 1120, 930, 1265), "Graph of C_P against P: a straight line rising from the origin region with positive slope")),
  ["D"],
  p(r"\(C_P = \frac{7}{2}R\) which is independent of P at high temp.",
    r"\(\therefore\) graph number 4 is incorrect"))

at(24)

q(12, "Surface Chemistry",
  p("Given",
    r"Gas : \(\mathrm{H_2}\), \(\mathrm{CH_4}\), \(\mathrm{CO_2}\), \(\mathrm{SO_2}\); Critical Temperature / K : 33, 190, 304, 630 respectively.",
    "On the basis of data given above, predict which of the following gases shows least adsorption on a definite amount of charcoal ?"),
  opts(r"\(\mathrm{SO_2}\)", r"\(\mathrm{CH_4}\)", r"\(\mathrm{H_2}\)", r"\(\mathrm{CO_2}\)"),
  ["C"],
  p(r"Smaller is the value of critical temperature of gas, lesser is the extent of a adsorption. So least adsorbed gas is \(\mathrm{H_2}\)."))

q(13, "Solutions",
  p("Freezing point of a 4% aqueous solution of X is equal to freezing point of 12% aqueous solution of Y. If molecular weight of X is A, then molecular weight of Y is -"),
  opts("4A", "2A", "3A", "A"),
  ["C"],
  p(r"\(K_f \dfrac{4/M_x}{W_{\text{solvent}}} = K_f \dfrac{12/M_y}{W_{\text{solvent}}}\)",
    r"\(\dfrac{4}{A} = \dfrac{12}{M_y}\)",
    r"\(M_Y = 3A\)"))

q(14, "The s-Block Elements",
  p(r"A metal on combustion in excess air forms X. X upon hydrolysis with water yields \(\mathrm{H_2O_2}\) and \(\mathrm{O_2}\) along with another product. The metal is -"),
  opts("Rb", "Mg", "Na", "Li"),
  ["A"],
  p(r"\(\mathrm{Rb + O_2\,(excess) \longrightarrow RbO_2}\)",
    r"\(\mathrm{2\,RbO_2 + 2\,H_2O \longrightarrow 2\,RbOH + H_2O_2 + O_2}\)"))

q(15, "Hydrogen",
  p(r"The hardness of a water sample (in terms of equivalents of \(\mathrm{CaCO_3}\)) containing \(10^{-3}\) M \(\mathrm{CaSO_4}\) is (Molar mass of \(\mathrm{CaSO_4} = 136\ \mathrm{g\,mol^{-1}}\))"),
  opts("90 ppm", "100 ppm", "50 ppm", "10 ppm"),
  ["B"],
  p(r"ppm of \(\mathrm{CaCO_3} = (10^{-3} \times 10^{3}) \times 100 = 100\) ppm"))

q(16, COORD,
  p(r"The metal d-orbitals that are directly facing the ligands in \(\mathrm{K_3[Co(CN)_6]}\) are -"),
  opts(r"\(d_{x^2-y^2}\) and \(d_{z^2}\)", r"\(d_{xy}\), \(d_{xz}\) and \(d_{yz}\)",
       r"\(d_{xz}\), \(d_{yz}\) and \(d_{z^2}\)", r"\(d_{xy}\) and \(d_{x^2-y^2}\)"),
  ["A"],
  p(r"\(\mathrm{K_3[Co(CN)_6]}\)",
    r"\(\mathrm{Co^{+3} \longrightarrow [Ar]\,3d^6}\): the three \(t_{2g}\) orbitals are each filled with a pair of electrons and the two \(e_g\) orbitals are empty.",
    r"\(d^2sp^3\) uses \(d_{x^2-y^2}\) and \(d_{z^2}\) orbital"))

at(25)

q(17, "Polymers",
  p(r"Poly \(\beta\)-hydroxybutyrate-co-\(\beta\)-hydroxyvalerate (PHBV) is a copolymer of"),
  opts("2-hydroxybutanoic acid and 3-hydroxypentanoic acid", "3-hydroxybutanoic acid and 2-hydroxypentanoic acid",
       "3-hydroxybutanoic acid and 3-hydroxypentanoic acid", "3-hydroxybutanoic acid and 4-hydroxypentanoic acid"),
  ["C"],
  p("PHBV is copolymer of 3 hydroxybutanoic acid + 3 hydroxypentanoic acid"))

q(18, "Chemical Kinetics",
  p(r"Decomposition of X exhibits a rate constant of \(0.05\ \mu\text{g/year}\). How many year are required for the decomposition of \(5\,\mu\text{g}\) of X into \(2.5\,\mu\text{g}\)?"),
  opts("50", "20", "25", "40"),
  ["A"],
  p(r"Rate constant (K) \(= 0.05\ \mu\text{g/year}\) means zero order reaction",
    r"\(t_{1/2} = \dfrac{a_0}{2k} = \dfrac{5\,\mu\text{g}}{2 \times 0.05\,\mu\text{g/year}} = 50\) years"))

q(19, "Biomolecules",
  p("Among the following compounds most basic amino acid is -"),
  opts("Lysine", "Asparagine", "Histidine", "Serine"),
  ["A"],
  p("Lysine",
    img(19, 25, (180, 960, 445, 1100),
        "Structure of lysine: H2N-(CH2)4 chain attached to the alpha carbon, which carries NH2 and a COOH group")))

q(20, "Electrochemistry",
  p(r"The standard electrode potential \(E^{\Theta}\) and its temperature coefficient \(\left(\dfrac{dE^{\Theta}}{dT}\right)\) for a cell are 2V and \(-5 \times 10^{-4}\ \mathrm{VK^{-1}}\) at 300 K respectively. The cell reaction is \(\mathrm{Zn(s) + Cu^{2+}(aq) \longrightarrow Zn^{2+}(aq) + Cu(s)}\)",
    r"The standard reaction enthalpy \((\Delta_rH^{\Theta})\) at 300 K in \(\mathrm{kJ\,mol^{-1}}\) is, [Use \(R = 8\ \mathrm{JK^{-1}mol^{-1}}\) and \(F = 96{,}000\ \mathrm{Cmol^{-1}}\)]"),
  opts("-412.8", "-384.0", "192.0", "206.4"),
  ["A"],
  p(r"\(\Delta H = nFT\left(\dfrac{\Delta E}{\Delta T}\right)_P - nFE\)",
    r"\(= 2 \times 96000 \times 300\,(-5 \times 10^{-4}) - 2 \times 96000 \times 2\)",
    r"\(= -412.8\ \mathrm{kJ/mol}\)"))

at(26)

q(21, ENV,
  p("The molecule that has minimum /no role in the formation of photochemical smog, is -"),
  opts(r"\(\mathrm{CH_2 = O}\)", r"\(\mathrm{O_3}\)", r"\(\mathrm{N_2}\)", "NO"),
  ["C"],
  p(r"No role of \(\mathrm{N_2}\) (Nitrogen) in the formation of photochemical fog"))

q(22, ENV,
  p("Water samples with BOD values of 4 ppm and 18 ppm, respectively are -"),
  opts("Clean and Highly polluted", "Highly polluted and Clean", "Highly polluted and Highly polluted", "Clean and Clean"),
  ["A"],
  p("Clean water would have BOD value less than 5 ppm where as highly polluted water could have a BOD value of 17 ppm or more"))

q(23, "Amines",
  p("The increasing order of reactivity of the following compounds towards reaction with alkyl halides directly is-",
    img(23, 26, (185, 465, 1090, 595),
        "Four compounds: (A) benzamide, a benzene ring with CONH2; (B) phthalimide, a benzene ring fused to a five-membered ring with two C=O groups and NH; (C) 2-aminobenzonitrile, a benzene ring with NH2 and an adjacent CN; (D) aniline, a benzene ring with NH2")),
  opts(r"\(B \lt A \lt C \lt D\)", r"\(A \lt C \lt D \lt B\)", r"\(A \lt B \lt C \lt D\)", r"\(B \lt A \lt D \lt C\)"),
  ["A"],
  p(r"Nucleophillicity order \(\mathrm{B \lt A \lt C \lt D}\)"))

q(24, "Hydrocarbons",
  p("The major product of the following reaction is",
    img(24, 26, (185, 713, 520, 775),
        "A benzene ring with OCH3 and, at the meta position, a CH2CH2CH=CH2 chain; reagents (1) Cl2/CCl4, (2) AlCl3 (anhyd.)")),
  opts(img(24, 26, (215, 810, 430, 908), "Indane with OCH3 on the benzene ring and a CH2Cl group on the five-membered ring carbon adjacent to the ring fusion"),
       img(24, 26, (467, 775, 640, 908), "Tetralin (tetrahydronaphthalene) with OCH3 on the aromatic ring next to the fusion and Cl on the saturated ring"),
       img(24, 26, (688, 775, 860, 908), "Indane with OCH3 on the aromatic ring next to the fusion and a CH2Cl group on the adjacent carbon of the five-membered ring"),
       img(24, 26, (897, 820, 1100, 908), "Tetralin with OCH3 on the aromatic ring and Cl on the far carbon of the saturated ring")),
  ["A"],
  p(img(24, 26, (180, 950, 440, 1310),
        "Mechanism: the alkene adds Cl2 to give the vicinal dichloride; AlCl3 removes the secondary chloride to give a carbocation, which attacks the ring (intramolecular Friedel-Crafts) to give the methoxy indane with a CH2-Cl group on the five-membered ring")))

at(27)

q(25, EQ,
  p(r"In a chemical reaction, \(\mathrm{A + 2B \overset{K}{\rightleftharpoons} 2C + D}\), the initial concentration of B was 1.5 times of the concentration of A, but the equilibrium concentrations of A and B were found to be equal. The equilibrium constant (K) for the aforesaid chemical reaction is -"),
  opts("16", "1", "1/4", "4"),
  ["D"],
  p(r"\(\mathrm{A + 2B \rightleftharpoons 2C + D}\)",
    r"\(t=0\): \(a,\ 1.5a,\ 0,\ 0\)",
    r"\(t=t\): \(a-x,\ 1.5a-2x,\ 2x,\ x\)",
    r"\(a - x = 1.5a - 2x\), so \(x = 0.5a\)",
    r"\(\therefore K = \dfrac{(2 \times 0.5a)^2 \times 0.5a}{0.5a \times (0.5a)^2}\)",
    r"\(K = 4\)"))

q(26, COORD,
  p(r"\(\mathrm{Mn_2(CO)_{10}}\) is an organometallic compound due to the presence of -"),
  opts("C-O bond", "Mn - Mn bond", "Mn - O bond", "Mn - C bond"),
  ["D"],
  p("Compounds having at least one bond between carbon and metal are known as organometallic compound."))

q(27, "States of Matter",
  p("The volume of gas A is twice than that of gas B. The compressibility factor of gas A is thrice than that of gas B at same temperature. The pressures of the gases for equal number of moles are -"),
  opts(r"\(2P_A = 3P_B\)", r"\(3P_A = 2P_B\)", r"\(P_A = 3P_B\)", r"\(P_A = 2P_B\)"),
  ["A"],
  p(r"\(V_A = 2V_B\)", r"\(Z_A = 3Z_B\)",
    r"\(Z_A = \dfrac{P_AV_A}{nRT}\) ..... (i)",
    r"\(Z_B = \dfrac{P_BV_B}{nRT}\) ..... (ii)",
    r"\(\dfrac{Z_A}{Z_B} = \dfrac{P_A \times V_B \times 2}{P_B \times V_B}\)",
    r"\(\dfrac{P_A}{P_B} = \dfrac{3}{2}\)",
    r"\(2P_A = 3P_B\)"))

q(28, EQ,
  p("Two solids dissociate as follows -",
    r"\(\mathrm{A(s) \rightleftharpoons B(g) + C(g)}\) ; \(k_{p_1} = x\ \mathrm{atm^2}\)",
    r"\(\mathrm{D(s) \rightleftharpoons C(g) + E(g)}\) ; \(k_{p_2} = y\ \mathrm{atm^2}\)",
    "The total pressure when both the solids dissociated simultaneously is -"),
  opts(r"\((x + y)\) atm", r"\((\sqrt{x + y})\) atm", r"\(2(\sqrt{x + y})\) atm", r"\(x^2 + y^2\) atm"),
  ["C"],
  p(r"\(\mathrm{A(s) \rightleftharpoons B(g) + C(g)}\) ; \(k_{p_1} = x\ \mathrm{atm^2}\) (partial pressures \(P_1\) and \(P_1 + P_2\))",
    r"\(\mathrm{D(s) \rightleftharpoons C(g) + E(g)}\) ; \(k_{p_2} = y\ \mathrm{atm^2}\) (partial pressures \(P_1 + P_2\) and \(P_2\))",
    r"\(P_1(P_1 + P_2) = x\)", r"\(P_2(P_1 + P_2) = y\)",
    r"\((P_1 + P_2)^2 = x + y\)",
    r"\(\therefore P_1 + P_2 = \sqrt{x + y}\)",
    r"\(\therefore\) Total pressure \(= 2(P_1 + P_2) = 2\sqrt{x + y}\) atm"))

at(28)

q(29, ALD,
  p("The major product of the following reaction is -",
    img(29, 28, (480, 500, 735, 625),
        "A benzofuran-2-one (a benzene ring fused to a five-membered lactone ring, ring O next to the benzene, C=O in the ring) with a CN group on the benzene carbon next to the ring oxygen; reagents (i) DIBAL-H, (ii) H3O+")),
  opts(img(29, 28, (214, 635, 365, 755), "A benzene ring with CHO, an OH on the adjacent carbon, and a CH2CHO group on the next carbon"),
       img(29, 28, (467, 640, 625, 755), "A benzene ring with CH=NH, an adjacent OH and a CH2CH2OH group"),
       img(29, 28, (727, 625, 865, 755), "The benzofuran-2-one ring with the CN replaced by CHO"),
       img(29, 28, (960, 655, 1095, 760), "A 2,3-dihydrobenzofuran with a CHO group on the benzene ring next to the oxygen")),
  ["A"],
  p("Diisobutyl aluminium hydride (DIBAL-H) Reduces cyanide & ester into aldehyde group",
    img(29, 28, (180, 815, 570, 945),
        "Reaction: the cyano lactone with (i) DIBAL-H, (ii) H3O+ gives the benzene ring bearing CHO, OH and CH2CHO on adjacent carbons")))

q(30, "General Principles and Processes of Isolation of Elements",
  p("In the Hall-Heroult process, aluminum is formed at the cathode. The cathode is made out of -"),
  opts("Copper", "Platinum", "Carbon", "Pure aluminium"),
  ["C"],
  p("In Hall-Heroult process, the cathode is made up of carbon"))

paper.save()
