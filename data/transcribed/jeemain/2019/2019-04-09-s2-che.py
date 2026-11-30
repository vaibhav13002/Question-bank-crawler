"""9 Apr 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
DF = "The d- and f-Block Elements"
PB = "The p-Block Elements"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PHENOL = "Alcohols, Phenols and Ethers"
COORD = "Coordination Compounds"
HAL = "Haloalkanes and Haloarenes"
BOND = "Chemical Bonding and Molecular Structure"
SOLN = "Solutions"

at(12)

q(1, DF,
  p("The maximum number of possible oxidation states of actinoides are shown by :"),
  opts(r"nobelium (No) and lawrencium (Lr)", r"neptunium (Np) and plutonium (Pu)",
       r"actinium (Ac) and thorium (Th)", r"berkelium (Bk) and californium (Cf)"),
  ["B"],
  p(r"Oxidation states shown by the actinoides (from Ac to Lr): Ac +3; Th +3, +4; Pa +3 to +5; U +3 to +6; Np +3 to +7; Pu +3 to +7; Am +3 to +6; Cm +3, +4; Bk +3, +4; Cf to Lr +3.",
    r"\(\therefore\) Np and Pu have the maximum number of possible oxidation states."))

q(2, ALD,
  p(r"In the following reaction carbonyl compound + MeOH \(\overset{\mathrm{HCl}}{\rightleftharpoons}\) acetal. Rate of the reaction is the highest for :"),
  opts("Propanal as substrate and methanol in stoichiometric amount",
       "Propanal as substrate and methanol in excess",
       "Acetone as substrate and methanol in stoichiometric amount",
       "Acetone as substrate and methanol in excess"),
  ["B"],
  p(r"Rate of nucleophilic addition: ketones &lt; aldehydes.", "Only aldehydes are responsible for the formation of acetals."))

q(3, BOND,
  p("Among the following species, the diamagnetic molecule is :"),
  opts(r"\(\mathrm{NO}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{CO}\)", r"\(\mathrm{B_2}\)"),
  ["C"],
  p(r"CO is diamagnetic in nature as all orbitals are fully filled.",
    r"CO MOT configuration \(= \sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \pi 2p_x^2 = \pi 2p_y^2\, \sigma 2p_z^2\)",
    r"\(\therefore\) Ans. = 3"))

at(13)

q(4, PB,
  p("The correct statements among I to III regarding group 13 element oxides are,",
    "(I) Boron trioxide is acidic.",
    "(II) Oxides of aluminium and gallium are amphoteric.",
    "(III) Oxides of indium and thallium are basic."),
  opts("(I) and (II) only", "(I) and (III) only", "(II) and (III) only", "(I), (II) and (III)"),
  ["D"],
  p(r"\(\mathrm{B_2O_3}\) is acidic in nature, \(\mathrm{Al_2O_3}\) and \(\mathrm{Ga_2O_3}\) are amphoteric, oxides of In and Tl are basic in nature.",
    r"\(\therefore\) Ans. 4"))

q(5, "Electrochemistry",
  p(r"A solution of \(\mathrm{Ni(NO_3)_2}\) is electrolysed between platinum electrodes using 0.1 Faraday electricity. How many mole of Ni will be deposited at the cathode?"),
  opts("0.10", "0.05", "0.20", "0.15"),
  ["B"],
  p(r"gm E (Ni) = F", r"Moles \(\times\) V.F. = 0.1", r"\(x \times 2 = 0.1\)", r"\(x = 0.05\)",
    r"\(\mathrm{Ni^{2+} + 2e^- \rightarrow Ni}\)"))

q(6, SOLN,
  p(r"Molal depression constant for a solvent is 4.0 K kg \(\mathrm{mol^{-1}}\). The depression in the freezing point of the solvent for 0.03 mol \(\mathrm{kg^{-1}}\) solution of \(\mathrm{K_2SO_4}\) is :",
    "(Assume complete dissociation of the electrolyte)"),
  opts("0.36 K", "0.18 K", "0.12 K", "0.24 K"),
  ["A"],
  p(r"\(\Delta T_f = i k_f m\)", r"\(= 3\,(4)\,(0.03)\)", r"\(\Delta T_f = 0.36\ \mathrm{K}\)"))

q(7, "Equilibrium",
  p("In an acid-base titration, 0.1 M HCl solution was added to the NaOH solution of unknown strength. Which of the following correctly shows the change of pH of the titration mixture in this experiment?",
    img(7, 13, (180, 960, 1040, 1092),
        "Four graphs of pH (vertical axis) against V (mL) (horizontal axis), labelled (A) to (D). (A) pH starts high and falls steeply to a low flat level. (B) pH starts low and rises steeply to a high flat level. (C) pH falls steeply, with a small bump near the bottom before levelling off. (D) pH falls gradually in a smooth decaying curve")),
  opts("(C)", "(B)", "(A)", "(D)"),
  ["C"],
  p(img(7, 13, (180, 1170, 380, 1278),
        "Graph of pH against NaOH added (to HCl): pH stays low (about 3) and then rises steeply to about 10"),
    img(7, 13, (180, 1300, 380, 1402),
        "Graph of pH against HCl added (to NaOH): pH starts at about 10 and falls steeply to about 3")))

at(14)

q(8, COORD,
  p("The correct statements among I to III are :",
    "(I) Valence bond theory cannot explain the color exhibited by transition metal complexes.",
    "(II) Valence bond theory can predict quantitatively the magnetic properties of transition metal complexes.",
    "(III) Valence bond theory cannot distinguish ligands as weak and strong field ones."),
  opts("(I), (II) and (III)", "(II) and (III) only", "(I) and (II) only", "(I) and (III) only"),
  ["D"],
  p("(1) VBT does not explain colour exhibited by complex of transition metal.",
    "(2) VBT does not distinguish between strong and weak complex.",
    "(3) VBT does not give quantitative interpretation of magnetic properties.",
    r"\(\therefore\) According to question statement I and III are correct \(\therefore\) Ans. 4"))

q(9, HAL,
  p(r"Increasing order of reactivity of the following compounds for \(\mathrm{S_N1}\) substitution is :",
    img(9, 14, (180, 515, 930, 745),
        "Four alkyl chlorides: (A) (CH3)2CH-CH2-Cl (isobutyl chloride); (B) H3C-CH2-Cl (ethyl chloride); (C) p-methoxybenzyl chloride (a benzene ring with CH2Cl and, opposite it, OCH3); (D) benzyl chloride")),
  opts(r"(A) \(\lt\) (B) \(\lt\) (D) \(\lt\) (C)", r"(B) \(\lt\) (C) \(\lt\) (D) \(\lt\) (A)",
       r"(B) \(\lt\) (C) \(\lt\) (A) \(\lt\) (D)", r"(B) \(\lt\) (A) \(\lt\) (D) \(\lt\) (C)"),
  ["D"],
  p(img(9, 14, (180, 870, 700, 1045),
        "Order of SN1 reactivity: (C) p-methoxybenzyl chloride greater than (D) benzyl chloride greater than (B) ethyl chloride greater than (A) isobutyl chloride, summarised in a box as C > D > B > A"),
    r"Official answer is \(\rightarrow\) 4 (for NTA)",
    r"Fact \(\rightarrow\) stability of carbocation \(\propto\) Rate of \(\mathrm{S_N1}\)",
    r"Between the two primary chlorides, (A) ionises faster than (B): its carbocation is better stabilised by the branched alkyl group and ionisation is assisted by a 1,2-hydride shift to the tertiary cation. So C > D > A > B, i.e. (B) \(\lt\) (A) \(\lt\) (D) \(\lt\) (C)."),
  key="Verified on review (NTA answer as quoted by Career Point: option 4)",
  note="The benzylic chlorides react fastest, p-methoxybenzyl (C) ahead of benzyl (D). Of the primary chlorides, isobutyl (A) ionises faster than ethyl (B), since its cation is better stabilised and can shift to a tertiary cation, so the order is (B) < (A) < (D) < (C), option 4 (NTA's key). The printed working's boxed C > D > B > A has A and B swapped (corrected in a text line), and its 'SN2' is corrected to SN1.")

q(10, BOND,
  p("HF has highest boiling point among hydrogen halides, because it has :"),
  opts("lowest ionic character", "lowest dissociation enthalpy",
       "strongest van der Waals interactions", "strongest hydrogen bonding"),
  ["D"],
  p(r"HF has strong hydrogen bond \(\therefore\) it has highest B.P. among hydrogen halides.", r"\(\therefore\) Ans. 4"))

at(15)

q(11, PHENOL,
  p("The major product of the following reaction is :",
    img(11, 15, (280, 135, 640, 265),
        "Reaction: a benzene ring bearing OH, a CH2CH2OH side chain (adjacent) and CO2Et (on the other side of the side chain), treated with H2SO4 (cat.) in CHCl3")),
  opts(img(11, 15, (185, 275, 400, 412),
           "A benzene ring fused to a five-membered ring containing O (2,3-dihydrobenzofuran) with a COOH group on the benzene ring next to the fusion"),
       img(11, 15, (700, 270, 910, 412),
           "A benzene ring fused to a five-membered ring containing O (2,3-dihydrobenzofuran) with a CO2Et group on the benzene ring next to the fusion"),
       img(11, 15, (185, 415, 400, 565),
           "A benzene ring with OH, a vinyl group (CH=CH2) and a CO-OEt (ethyl ester) group"),
       img(11, 15, (700, 415, 910, 565),
           "A benzene ring with OH fused to a six-membered lactone ring (3,4-dihydroisocoumarin, ring O next to C=O)")),
  ["D"],
  p(img(11, 15, (180, 625, 760, 950),
        "The starting ester undergoes acid hydrolysis (H2SO4) to the carboxylic acid, which on H+ and loss of H2O (intramolecular esterification with the side chain OH) gives the six-membered lactone fused to the benzene ring bearing OH")))

q(12, COORD,
  p("The maximum possible denticities of a ligand given below towards a common transition and inner-transition metal ion, respectively, are :",
    img(12, 15, (180, 1040, 640, 1152),
        "A ligand with three nitrogen atoms joined by CH2CH2 bridges; each terminal nitrogen carries two CH2COO- groups and the middle nitrogen carries one CH2COO- group (eight donor atoms in all)")),
  opts("6 and 6", "8 and 8", "8 and 6", "6 and 8"),
  ["D"],
  p(r"General C.No. in transition elements is 6 and in inner transition elements is 8 – 12.", r"\(\therefore\) ans. 4"))

q(13, "Chemistry in Everyday Life",
  p("Noradrenaline is a / an :"),
  opts("Antacid", "Antihistamine", "Antidepressant", "Neurotransmitter"),
  ["D"],
  p("Noradrenaline is a neurotransmitter."))

at(16)

q(14, SOLN,
  p(r"What would be the molality of 20 % (mass/mass) aqueous solution of KI ?",
    r"(molar mass of KI = 166 g \(\mathrm{mol^{-1}}\))"),
  opts("1.51", "1.35", "1.08", "1.48"),
  ["A"],
  p("20% w/w KI.", "20 gm KI is in 100 gm solution",
    r"Molality \(= \dfrac{\text{gm (solute)}}{\text{mw} \times \text{kg (solvent)}}\)",
    r"\(= \dfrac{20 \times 1000}{166 \times 80}\)", r"\(= 1.506\)", r"\(= 1.51\)"))

q(15, "Biomolecules",
  p("The peptide that gives positive ceric ammonium nitrate and carbylamine tests is :"),
  opts("Gln - Asp", "Asp - Gln", "Ser - Lys", "Lys - Asp"),
  ["C"],
  p("Ser-Lys",
    r"Due to –OH group of serine it gives +ve ceric ammonium nitrate test whereas due to \(\mathrm{-NH_2}\) group lysine gives +ve carbylamine test."))

q(16, "Surface Chemistry",
  p(r"10 mL of 1 mM surfactant solution forms a monolayer covering 0.24 \(\mathrm{cm^2}\) on a polar substrate. If the polar head is approximated as a cube, what is its edge length?"),
  opts("2.0 nm", "0.1 nm", "2.0 pm", "1.0 pm"),
  ["C"],
  p(r"Moles \(= \dfrac{m v_{\mathrm{ml}}}{1000} = \dfrac{10^{-3} \times 10}{1000} = 10^{-5}\) mole",
    r"\(10^{-5}\, N_A\) molecules covering area \(= 0.24\ \mathrm{cm^2}\)",
    r"1 \(N_A\) molecules covering area \(= \dfrac{0.24}{10^{-5} N_A}\ \mathrm{cm^2}\)",
    r"\(\dfrac{0.24}{10^{-5} \times 6 \times 10^{23}} = a^2\)",
    r"\(a^2 = 4 \times 10^{-20}\ \mathrm{cm^2}\)", r"\(a = 2 \times 10^{-10}\ \mathrm{cm}\)",
    r"\(a = 2 \times 10^{-12}\ \mathrm{m}\)", r"\(a = 2\) pm"))

q(17, "Polymers",
  p("Which of the following compounds is a constituent of the polymer",
    img(17, 16, (751, 1055, 955, 1134),
        "Repeating unit of a polymer in square brackets with subscript n: HN-C(=O)-NH-CH2, with the carbonyl oxygen above the carbon"),
    "?"),
  opts("N-Methyl urea", "Ammonia", "Formaldehyde", "Methylamine"),
  ["C"],
  p(img(17, 16, (185, 1210, 500, 1405),
        "Urea H2N-C(=O)-NH2 plus formaldehyde H-C(=O)-H gives the polymer unit -[NH-C(=O)-NH-CH2]n-, urea formaldehyde resin")))

at(17)

q(18, PHENOL,
  p("p-Hydroxybenzophenone upon reaction with bromine in carbon tetrachloride gives :"),
  opts(img(18, 17, (185, 140, 450, 262),
           "Benzophenone with OH on the para position of one ring and a Br on the ring carbon next to the carbonyl-bearing carbon (ortho to the C=O, meta to OH); the other ring unsubstituted"),
       img(18, 17, (700, 140, 1040, 262),
           "Benzophenone with OH on one ring and Br ortho to the carbonyl on the same ring, and a Br at the para position of the other ring"),
       img(18, 17, (185, 258, 450, 377),
           "Benzophenone with OH on one ring (para to the carbonyl) and Br ortho to the OH; the other ring unsubstituted"),
       img(18, 17, (700, 258, 1010, 382),
           "Benzophenone with OH para on one ring (no other substituent) and a Br at the meta position of the other ring")),
  ["C"],
  p(img(18, 17, (180, 425, 650, 560),
        "p-Hydroxybenzophenone with Br2 in CCl4 gives the product with Br ortho to the OH group; the lone pair on the OH oxygen shows its +M effect"),
    r"+M effect having group is responsible for activation towards ESR (electrophilic substitution)."))

q(19, "Amines",
  p("Hinsberg's reagent is :"),
  opts(r"\(\mathrm{SOCl_2}\)", r"\(\mathrm{(COCl)_2}\)", r"\(\mathrm{C_6H_5COCl}\)", r"\(\mathrm{C_6H_5SO_2Cl}\)"),
  ["D"],
  p("Benzene sulphonyl chloride", r"\(\mathrm{C_6H_5SO_2Cl}\)",
    img(19, 17, (180, 780, 330, 880), "Structure of benzenesulphonyl chloride: a benzene ring bonded to S, which has two double-bonded O atoms and a Cl")))

q(20, HAL,
  p(r"Which of the following potential energy (PE) diagrams represents the \(\mathrm{S_N1}\) reaction ?"),
  opts(img(20, 17, (185, 935, 435, 1072),
           "PE against progress of reaction: two peaks with an intermediate valley between them, the second peak higher than the first and above a dashed line marking the first peak's level, then the energy falls to the products"),
       img(20, 17, (700, 932, 950, 1072),
           "PE against progress of reaction: two peaks with an intermediate valley between them, the first peak higher than the second, both near dashed lines, then the energy falls to the products"),
       img(20, 17, (185, 1078, 435, 1215),
           "PE against progress of reaction: two peaks of nearly equal height with a valley between them, then the energy falls to the products, with one dashed line at the peak level"),
       img(20, 17, (700, 1078, 950, 1215),
           "PE against progress of reaction: a single peak, then the energy falls to the products")),
  ["B"],
  p(r"For \(\mathrm{S_N1}\) carbocation is formed.",
    img(20, 17, (180, 1265, 420, 1405),
        "Potential energy against reaction progress with two peaks labelled F.S. and T.S. and an intermediate between them")))

at(18)

q(21, "The s-Block Elements",
  p("The structures of beryllium chloride in the solid state and vapour phase, respectively, are :"),
  opts("chain and chain", "dimeric and dimeric", "dimeric and chain", "chain and dimeric"),
  ["D"],
  p("Solid state - chain",
    img(21, 18, (180, 225, 440, 308),
        "Polymeric chain of BeCl2: Be atoms joined in a row, each pair of Be atoms bridged by two Cl atoms"),
    "In vapour state dimeric",
    img(21, 18, (180, 331, 360, 408),
        "Dimer of BeCl2: two Be atoms bridged by two Cl atoms, each Be also bonded to a terminal Cl")))

q(22, "General Principles and Processes of Isolation of Elements",
  p("Assertion : For the extraction of iron, haematite ore is used.",
    "Reason : Haematite is a carbonate ore of iron."),
  opts("Both the assertion and reason are correct, but the reason is not the correct explanation for the assertion.",
       "Both the assertion and reason are correct and the reason is the correct explanation for the assertion.",
       "Only the reason is correct.",
       "Only the assertion is correct."),
  ["D"],
  p(r"Extraction of Fe is done from Haematite ore, this is true but reason is wrong as Haematite is \(\mathrm{Fe_2O_3}\).",
    r"\(\therefore\) Ans. 4"))

q(23, "Thermodynamics",
  p(r"During compression of a spring the work done is 10 kJ and 2 kJ escaped to the surroundings as heat. The change in internal energy, \(\Delta U\) (in kJ) is :"),
  opts("12", r"\(-8\)", "8", r"\(-12\)"),
  ["C"],
  p("Work done on system = +10 kJ", "Heat escaped = –2 kJ", r"\(\Delta U = q + w\)", r"\(= 10 - 2 = 8\) kJ."))

q(24, "States of Matter",
  p(r"At a given temperature T, gases Ne, Ar, Xe and Kr are found to deviate from ideal gas behaviour. Their equation of state is given as \(P = \dfrac{RT}{V - b}\) at T. Here, b is the van der Waals constant. Which gas will exhibit steepest increase in the plot of Z (compression factor) vs P ?"),
  opts("Kr", "Ar", "Xe", "Ne"),
  ["C"],
  p(r"\(P = \dfrac{RT}{(V - b)}\)", r"\(P(V - b) = RT\)",
    r"\(\left(P + \dfrac{a}{V^2}\right)(V - b) = RT\)", "At high pressure.",
    r"\(P(V - b) = RT\)", r"\(PV - Pb = RT\)", r"\(\dfrac{PV}{RT} - \dfrac{Pb}{RT} = 1\)",
    r"\(Z = 1 + \dfrac{Pb}{RT}\)", r"\(Z \gt 1,\ Z \propto b\)",
    "The slope of Z against P is b/RT, largest for Xe, which has the largest b."),
  key="Verified on review (printed key: option 3)",
  note="The source omits the question sentence after 'at T.'; restored from the paper as 'Here, b is the van der Waals constant. Which gas will exhibit steepest increase in the plot of Z (compression factor) vs P ?', which the working answers. Z = 1 + Pb/RT, so the slope is b/RT, greatest for Xe (largest atoms, largest b): option 3.")

at(19)

q(25, "General Principles and Processes of Isolation of Elements",
  p("The one that is not a carbonate ore is :"),
  opts("malachite", "bauxite", "calamine", "siderite"),
  ["B"],
  p(r"Malachite \(= \mathrm{CuCO_3 \cdot Cu(OH)_2}\)",
    r"Bauxite \(= \mathrm{Al_2O_3 \cdot 2H_2O}\) or \(\mathrm{AlO_x (OH)_{3-2x}}\) (where \(0 \lt x \lt 1\))",
    r"Calamine \(= \mathrm{ZnCO_3}\)", r"Siderite \(= \mathrm{FeCO_3}\)",
    r"\(\therefore\) Ans is Bauxite option-2."))

q(26, PB,
  p("The amorphous form of silica is :"),
  opts("kieselguhr", "tridymite", "cristobalite", "quartz"),
  ["A"],
  p("Kieselguhr is amorphous form of silica.", r"\(\therefore\) Ans. 1"))

q(27, "Structure of Atom",
  p(r"Which one of the following about an electron occupying the 1s orbital in a hydrogen atom is incorrect ? (The Bohr radius is represented by \(a_0\)).",
    ),
  opts("The magnitude of the potential energy is double that of its kinetic energy on an average.",
       "The probability density of finding the electron is maximum at the nucleus.",
       r"The total energy of the electron is maximum when it is at a distance \(a_0\) from the nucleus.",
       r"The electron can be found at a distance \(2a_0\) from the nucleus."),
  ["C"],
  p(r"(1) T.E. \(= -\)K.E. \(= \dfrac{PE}{2}\)",
    r"(4) The 1s orbital has no boundary, the electron can be found at any distance.",
    img(27, 19, (210, 727, 280, 784), "Dot-density picture of the 1s orbital: a dotted sphere with the nucleus at the centre")))

q(28, "Environmental Chemistry",
  p("The layer of atmosphere between 10 km to 50 km above the sea level is called as :"),
  opts("troposphere", "thermosphere", "stratosphere", "mesosphere"),
  ["C"],
  p("Memory based."))

q(29, "Chemical Kinetics",
  p(r"Consider the given plot of enthalpy of the following reaction between A and B. \(\mathrm{A + B \rightarrow C + D}\).",
    "Identify the incorrect statement.",
    img(29, 19, (470, 1008, 752, 1165),
        "Enthalpy (kJ per mol, axis marks 5, 10, 15, 20) against reaction coordinate. Horizontal lines mark the levels; a curve starts at 20, falls to a minimum for D at 10, rises to a peak at 15, falls to a minimum for A+B at 5, rises to a peak at 20, then falls to the lowest minimum for C at about 0 and rises again")),
  opts(r"C is the thermodynamically stable product.",
       r"Formation of A and B from C has highest enthalpy of activation.",
       r"Activation enthalpy to form C is 5 kJ \(\mathrm{mol^{-1}}\) less than that to form D.",
       r"D is kinetically stable product."),
  ["C"],
  p(r"\(E_a (\mathrm{D} \rightarrow \mathrm{C}) = 15 - 0 = 15\)",
    r"\(E_a (\mathrm{A + B}) \rightarrow \mathrm{C} = 15\)",
    r"\(E_a (\mathrm{A + B} \rightarrow \mathrm{D}) = 10\)",
    r"\(E_a \mathrm{C} \rightarrow (\mathrm{A + B}) = 20\)"))

at(20)

q(30, HAL,
  p("The major products A and B for the following reactions are, respectively :",
    img(30, 20, (180, 140, 620, 252),
        "Reaction: 2-(2-iodoethyl)cyclohexanone treated with KCN in DMSO gives [A]; [A] with H2/Pd gives [B]")),
  opts(img(30, 20, (185, 255, 610, 368),
           "A: a cyclohexane ring with OH and CN on the same carbon and a 2-iodoethyl chain on the next carbon; B: a ring with OH and CH2NH2 on the same carbon and an ethyl chain on the next carbon"),
       img(30, 20, (185, 368, 670, 482),
           "A: cyclohexanone with a CH2CH2CN chain on the adjacent carbon; B: cyclohexanone with a CH2CH2CH2NH2 chain on the adjacent carbon"),
       img(30, 20, (185, 482, 670, 592),
           "A: cyclohexanone with a CH2CH2CN chain on the adjacent carbon; B: cyclohexanol with a CH2CH2CH2NH2 chain on the adjacent carbon"),
       img(30, 20, (185, 600, 610, 712),
           "A: a cyclohexane ring with OH and CN on the same carbon and a 2-iodoethyl chain on the next carbon; B: a ring with OH and CH2NH2 on the same carbon and a 2-iodoethyl chain on the next carbon")),
  ["C"],
  p(img(30, 20, (180, 765, 650, 1005),
        "The iodoketone with KCN/DMSO (SN2) gives the ketone-nitrile with CH2CH2CN chain; H2/Pd then reduces both the ketone to OH and the nitrile to CH2NH2, giving the hydroxy amine")))

paper.save()
