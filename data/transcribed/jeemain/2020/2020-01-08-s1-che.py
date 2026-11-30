"""8 Jan 2020 Shift 1, Chemistry (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
CLASS = "Classification of Elements and Periodicity in Properties"
BOND = "Chemical Bonding and Molecular Structure"
MOLE = "Some Basic Concepts of Chemistry"

at(12)

q(1, "Coordination Compounds",
  p(r"The complex that can show \(\mathit{fac}\)- and \(\mathit{mer}\)-isomers is :"),
  opts(r"\(\mathrm{[CoCl_2(en)_2]}\)", r"\(\mathrm{[Co(NH_3)_3(NO_2)_3]}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2]^+}\)"),
  ["B"],
  p(r"\(\mathrm{[Ma_3b_3]}\) - type complex compound show \(\mathit{fac}\)- and \(\mathit{mer}\)-isomer", r"\(\therefore\ \mathrm{[Co(NH_3)_3(NO_2)_3]}\)"))

q(2, GOC,
  p(r"Arrange the following compounds in increasing order of C - OH bond length : methanol, phenol, p-ethoxyphenol"),
  opts(r"phenol \(\lt\) methanol \(\lt\) p-ethoxyphenol", r"methanol \(\lt\) p-ethoxyphenol \(\lt\) phenol",
       r"methanol \(\lt\) phenol \(\lt\) p-ethoxyphenol", r"phenol \(\lt\) p-ethoxyphenol \(\lt\) methanol"),
  ["D"],
  p(img(2, 12, (180, 810, 730, 1165),
        "Structures: phenol (benzene ring with OH; resonance possible), p-ethoxyphenol (benzene ring with OH at the top and O-CH2-CH3 at the bottom; resonance possible but poor), and methanol CH3-OH (resonance absence)"),
    r"C - OH bond length : \(\mathrm{CH_3-OH}\) &gt; p-ethoxyphenol &gt; phenol"))

q(3, "Environmental Chemistry",
  p(r"Among the gases (a) - (e), the gases that cause greenhouse effect are :",
    r"(a) \(\mathrm{CO_2}\)", r"(b) \(\mathrm{H_2O}\)", "(c) CFCs", r"(d) \(\mathrm{O_2}\)", r"(e) \(\mathrm{O_3}\)"),
  opts("(a), (b), (c) and (d)", "(a), (b), (c) and (e)", "(a) and (d)", "(a), (c), (d) and (e)"),
  ["B"],
  p(r"Except \(\mathrm{O_2}\), \(\mathrm{CO_2}\), \(\mathrm{O_3}\), \(\mathrm{H_2O}\), CFCs are green house gases"))

at(13)

q(4, CLASS,
  p("The third ionization enthalpy is minimum for :"),
  opts("Ni", "Co", "Mn", "Fe"),
  ["D"],
  p(r"\(\mathrm{_{26}Fe = [Ar]\,3d^6\,4s^2}\)", "among Ni, Co, Mn, Fe", "Fe having minimum third ionization energy"))

q(5, "States of Matter",
  p("A graph of vapour pressure and temperature for three different liquids X, Y, and Z is shown below :",
    img(5, 13, (390, 365, 800, 570),
        "Graph of vapour pressure (mm Hg, marks at 200, 400, 500, 800) against temperature (marks at 293, 313, 333, 353). Three rising curves X, Y and Z, starting from 293, 313 and 333 respectively on the temperature axis, with X leftmost and Z rightmost"),
    "The following inferences are made :",
    "(A) X has higher intermolecular interactions compared to Y.",
    "(B) X has lower intermolecular interactions compared to Y.",
    "(C) Z has lower intermolecular interactions compared to Y.",
    "The correct inference (s) is / are :"),
  opts("(C)", "(A) and (C)", "(B)", "(A)"),
  ["C"],
  p("At a fixed temperature, X having more vapour pressure as compared to Y So intermolecular interaction is lower as compared to Y"))

q(6, "The s-Block Elements",
  p("When gypsum is heated to 393 K, it forms :"),
  opts(r"\(\mathrm{CaSO_4 \cdot 0.5H_2O}\)", "Dead burnt plaster", r"Anhydrous \(\mathrm{CaSO_4}\)", r"\(\mathrm{CaSO_4 \cdot 5H_2O}\)"),
  ["A"],
  p(r"Gypsum \(\xrightarrow{393\ \mathrm{K}}\ \mathrm{CaSO_4\cdot \tfrac{1}{2}H_2O}\)"))

q(7, "Hydrocarbons",
  p("The major products A and B in the following reactions are :",
    img(7, 13, (175, 984, 445, 1092),
        "Reaction scheme: a branched nitrile (a carbon bearing CN and a methyl group, attached to an isopropyl group) with peroxide and heat gives [A]; then [A] plus a straight-chain terminal alkene (a zig-zag chain ending in a double bond) gives B")),
  opts(img(7, 13, (175, 1095, 660, 1170),
           "A is the radical with the dot on the isopropyl carbon (two methyl branches), the other carbon bearing CN and a methyl; B is a long unbranched zig-zag chain joined to a carbon with two methyls, then CH(CH3)CN"),
       img(7, 13, (175, 1175, 640, 1250),
           "A is the same radical with the dot on the isopropyl carbon; B is a zig-zag chain bearing methyl branches, ending in CH(CH3)CN"),
       img(7, 13, (175, 1255, 640, 1330),
           "A is the radical with the dot on the carbon that bears CN (and a methyl, and an isopropyl group); B is a long zig-zag chain joined to a quaternary carbon bearing CN, with methyl branches"),
       img(7, 13, (175, 1335, 600, 1410),
           "A is the radical with the dot on the carbon that bears CN; B has a quaternary carbon bearing CN and an isopropyl group, joined to a branched chain going down")),
  ["C"],
  p(img(7, 14, (180, 215, 640, 420),
        "Working: the nitrile with peroxide and heat gives the tertiary radical bearing CN; this radical adds to the terminal carbon of the alkene to give the product with CN on a quaternary carbon")),
  status="NEEDS_REVIEW",
  note="The structures in options 1 to 4 are drawn small and are hard to tell apart; check the figures against the PDF.")

at(14)

q(8, "Surface Chemistry",
  p(r"As per Hardy-Schulze formulation, the flocculation values of the following for ferric hydroxide sol are in the order :"),
  opts(r"\(\mathrm{AlCl_3 \gt K_3[Fe(CN)_6] \gt K_2CrO_4 \gt KBr = KNO_3}\)",
       r"\(\mathrm{K_3[Fe(CN)_6] \lt K_2CrO_4 \lt KBr = KNO_3 = AlCl_3}\)",
       r"\(\mathrm{K_3[Fe(CN)_6] \lt K_2CrO_4 \lt AlCl_3 \lt KBr \lt KNO_3}\)",
       r"\(\mathrm{K_3[Fe(CN)_6] \gt AlCl_3 \gt K_2CrO_4 \gt KBr \gt KNO_3}\)"),
  ["B"],
  p(r"According to Hardy-Schulze rule coagulation value \(\propto \dfrac{1}{\text{Coagulation Power}}\)"))

q(9, "Aldehydes, Ketones and Carboxylic Acids",
  p("The most suitable reagent for the given conversion is :",
    img(9, 14, (180, 709, 470, 875),
        "Starting material: a decalin (two fused six-membered rings) bearing CONH2 at the ring junction top, a C(=O)CH3 acetyl group on the upper right, HO2C on the lower left and CN at the bottom"),
    "?",
    img(9, 14, (170, 895, 450, 1055),
        "Product: the same ring skeleton with CONH2, COCH3 and CN unchanged but the HO2C group converted to HOH2C (CH2OH)")),
  opts(r"\(\mathrm{LiAlH_4}\)", r"\(\mathrm{B_2H_6}\)", r"\(\mathrm{H_2/Pd}\)", r"\(\mathrm{NaBH_4}\)"),
  ["B"],
  p(r"Diborane (\(\mathrm{B_2H_6}\)) is used to reduced carboxylic acid to alcohol."))

q(10, BOND,
  p("The predominant intermolecular forces present in ethyl acetate, a liquid, are:"),
  opts("hydrogen bonding and London dispersion", "Dipole-dipole and hydrogen bonding",
       "London dispersion, dipole-dipole and hydrogen bonding", "London dispersion and dipole-dipole"),
  ["D"],
  p(r"Ethyl acetate \(\mathrm{\left(CH_3-\overset{O}{\overset{\|}{C}}-OC_2H_5\right)}\) is polar molecule So dipole - dipole and London Forces will be present between them"))

at(15)

q(11, GOC,
  p(r"A flask contains a mixture of isohexane and 3-methylpentane. One of the liquids boils at 63 \(^\circ\)C while the other boils at 60 \(^\circ\)C What is the best way to separate the two liquids and which one will be distilled out first ?"),
  opts("fractional distillation, 3-methylpentane", "simple distillation, isohexane",
       "simple distillation, 3-methylpentane", "fractional distillation, isohexane"),
  ["D"],
  p("Isohexane and 3 Methylpentane Having same molecular formula",
    r"Isohexane boil at 60 \(^\circ\)C and 3-Methyl pentane boil at 63 \(^\circ\)C. Both Having low Boiling point difference So Fractional distillation is useful for separation and Isohexane Having low Boiling point So comes out first."))

q(12, "Alcohols, Phenols and Ethers",
  p("The major product of the following reaction is :",
    img(12, 15, (185, 495, 570, 600),
        "Reactant: an open-chain diene alcohol (CH3)2C=CH-CH2-CH2-C(CH3)=CH-CH2-OH (geraniol type), with dil. H2SO4 as reagent", level=215)),
  opts(img(12, 15, (207, 603, 365, 770),
           "A cyclopentane ring bearing a methyl group, a vinyl group, and a C(CH3)2OH group", level=215),
       img(12, 15, (705, 630, 940, 745),
           "An open chain diol: (CH3)2C(OH)-CH2-CH2-C(OH)(CH3)-CH2-CH2-OH", level=215),
       img(12, 15, (205, 805, 470, 920),
           "An open chain diol: (CH3)2CH-CH(OH)-CH2-CH2-C(OH)(CH3)-CH2-CH2-OH type chain, with OH on the carbon next to the isopropyl group and a tertiary OH carbon bearing CH3 and a terminal CH2OH", level=215),
       img(12, 15, (710, 780, 855, 940),
           "A cyclohexene ring with a methyl group on the double bond carbon and a C(CH3)2OH group on the opposite carbon", level=215)),
  ["D"],
  p(img(12, 15, (170, 985, 1010, 1410),
        "Mechanism: the diene alcohol is protonated by dil. H2SO4 at OH, loses H2O to give an allylic carbocation; the other double bond attacks it to form a six-membered ring with a tertiary carbocation; water adds to give the cyclohexene with a C(CH3)2OH group")))

at(16)

q(13, "Equilibrium",
  p(r"The stoichiometry and solubility product of a salt with the solubility curve given below is, respectively :",
    img(13, 16, (190, 205, 420, 410),
        "Graph of [Y]/mM (marks 1, 2, 3) against [X]/mM (marks 1, 2, 3): a decreasing curve starting high on the Y axis and flattening towards the X axis")),
  opts(r"XY, \(2\times10^{-6}\ \mathrm{M^3}\)", r"\(\mathrm{XY_2}\), \(1\times10^{-9}\ \mathrm{M^3}\)",
       r"\(\mathrm{XY_2}\), \(4\times10^{-9}\ \mathrm{M^3}\)", r"\(\mathrm{X_2Y}\), \(2\times10^{-9}\ \mathrm{M^3}\)"),
  ["C"],
  p(r"\(\mathrm{XY_2 \rightarrow X^{+2} + 2Y^-}\)", r"\(K_{sp} = [X^{+2}][Y^-]^2\)",
    r"\(= (10^{-3})(2\times10^{-3})^2\)", r"\(= 4\times10^{-9}\)"))

q(14, "Chemical Kinetics",
  p(r"The rate of a certain biochemical reaction at physiological temperature (T) occurs \(10^6\) times faster with enzyme than without. The change in the activation energy upon adding enzyme is :"),
  opts(r"\(-6\,(2.303)RT\)", r"\(+6RT\)", r"\(-6RT\)", r"\(+6\,(2.303)RT\)"),
  ["A"],
  p(r"Without catalyst :- \(K = A\,e^{-E_a/RT}\) \(\ldots\) 1", r"Presence catalyst :- \(10^6 K = A\,e^{-E_c/RT}\) \(\ldots\) 2",
    r"eq 2 - eq 1 \(\quad 10^6 = e^{-(E_c - E)/RT}\)", r"\(\dfrac{E - E_c}{RT} = 2.303 \times 6\)",
    r"\(\Delta E = E_c - E = (-2.303) \times 6RT\)"))

q(15, "Practical Chemistry",
  p(r"The strength of an aqueous NaOH solution is most accurately determined by titrating : (Note : consider that an appropriate indicator is used)"),
  opts("Aq. NaOH in a burette and aqueous oxalic acid in a conical flask",
       "Aq. NaOH in a pipette and aqueous oxalic acid in a burette",
       r"Aq. NaOH in a volumetric flask and concentrated \(\mathrm{H_2SO_4}\) in a conical flask",
       r"Aq. NaOH in a burette and concentrated \(\mathrm{H_2SO_4}\) in a conical flask"),
  ["A"],
  p("Aq. NaOH in a burette and aqueous oxalic acid in a conical flask"))

at(17)

q(16, "Structure of Atom",
  p(r"For the Balmer series in the spectrum of H atom, \(\bar{\nu} = R_H\left\{\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right\}\), the correct statements among (I) to (IV) are :",
    "(I) As wavelength decreases, the lines in the series converge",
    r"(II) The integer \(n_1\) is equal to 2",
    r"(III) The lines of longest wavelength corresponds to \(n_2 = 3\)",
    "(IV) The ionization energy of hydrogen can be calculated from wave number of these lines"),
  opts("(II), (III), (IV)", "(I), (III), (IV)", "(I), (II), (III)", "(I), (II), (IV)"),
  ["C"],
  p(r"\(\bar{\nu} = \dfrac{1}{\lambda} = Rz^2\left(\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right)\)", r"For H atom \(z = 1\)",
    r"\(\bar{\nu} = R\left(\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right)\)", r"for Balmer series :- \(n_1 = 2\)",
    r"if \(n_2 = 3\ \therefore\ \dfrac{1}{\lambda} = R\left(\dfrac{1}{4} - \dfrac{1}{9}\right)\)",
    r"\(\dfrac{1}{\lambda} = R\,\dfrac{5}{36}\)", r"\(\lambda_{max} = \dfrac{36}{5R}\)"))

q(17, BOND,
  p(r"The number of bonds between sulphur and oxygen atoms in \(\mathrm{S_2O_8^{2-}}\) and the number of bonds between sulphur and sulphur atoms in rhombic sulphur, respectively, are :"),
  opts("4 and 8", "4 and 6", "8 and 6", "8 and 8"),
  ["D"],
  p(r"\(\mathrm{{}^-O-\underset{\underset{O}{\|}}{\overset{\overset{O}{\|}}{S}}-O-O-\underset{\underset{O}{\|}}{\overset{\overset{O}{\|}}{S}}-O^-}\)",
    "number of bond between sulphur and oxygen = 8",
    "Rhombic sulphur is a puckered ring of eight sulphur atoms (S-S-S-S-S-S-S-S)",
    "number of bond between sulphur and sulphur = 8"))

q(18, "Biomolecules",
  p("Which of the following statement is not true for glucose ?"),
  opts(r"Glucose exists in two crystalline forms \(\alpha\) and \(\beta\)", "Glucose gives Schiff's test for aldehyde",
       "Glucosse reacts with hydroxylamine to form oxime", "The pentaacetate of glucose does not react with hydroxylamine to give oxime"),
  ["B"],
  p("Open chain form of glucose not give schiff's test."))

at(18)

q(19, CLASS,
  p(r"The first ionization energy (in kJ/mol) of Na, Mg, Al and Si respectively, are :"),
  opts("496, 577, 786, 737", "786, 737, 577, 496", "496, 577, 737, 786", "496, 737, 577, 786"),
  ["D"],
  p(r"Order of I.E. : Na \(\lt\) Al \(\lt\) Mg \(\lt\) Si", "496, 577, 737, 786"))

q(20, "Haloalkanes and Haloarenes",
  p(r"The decreasing order of reactivity towards dehydrohalogenation (\(\mathrm{E_1}\)) reaction of the following compounds is :",
    img(20, 18, (175, 417, 400, 690),
        "Four chlorides: (A) a saturated zig-zag chain with Cl on a terminal carbon; (B) the same type of chain with a terminal C=C at the far end; (C) a saturated chain with Cl on a secondary carbon (Cl pointing down); (D) the same secondary chloride with a vinyl group next to the C-Cl carbon", level=215)),
  opts("D > B > C > A", "B > A > D > C", "B > D > C > A", "B > D > A > C"),
  ["A"],
  p(img(20, 18, (175, 755, 600, 1100),
        "Working: each chloride (A) to (D) loses Cl- (E1) to give its carbocation, drawn with a + sign: (A) from the saturated terminal chloride, (B) from the chloride with a terminal C=C, (C) from the secondary chloride, (D) from the secondary chloride with a vinyl group"),
    "Order of stability : D &gt; B &gt; C &gt; A"),
  status="NEEDS_REVIEW",
  note="The structures are small and faint in the PDF, so the figure descriptions are approximate; the printed key (D > B > C > A) should be checked against the PDF.")

q(21, MOLE,
  p(r"The volume (in mL) of 0.125 M \(\mathrm{AgNO_3}\) required to quantitatively precipitate chloride ions in 0.3 g of \(\mathrm{[Co(NH_3)_6]Cl_3}\) is ______",
    r"\(\mathrm{M_{[Co(NH_3)_6]Cl_3} = 267.46\ g/mol}\)", r"\(\mathrm{M_{AgNO_3} = 169.87\ g/mol}\)"),
  [],
  {"value": 26.92, "tolerance": 0},
  p(r"\(\mathrm{[Co(NH_3)_6]Cl_3 + 3AgNO_3 \rightarrow 3AgCl}\)",
    r"\(\dfrac{\text{Mole of }\mathrm{[Co(NH_3)_6]Cl_3}}{1} = \dfrac{\text{Mole of }\mathrm{AgNO_3}}{3}\)",
    r"\(\dfrac{0.3}{267.46} = \dfrac{0.125 \times v \times 10^{-3}}{3}\)", r"\(V = 26.92\ \mathrm{ml}\)"))

at(19)

q(22, GOC,
  p("The number of chiral centres in penicillin is ______"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(22, 19, (180, 227, 600, 340),
        "Structure of penicillin: R-C(=O)-NH attached to a beta-lactam fused to a thiazolidine ring bearing two methyl groups and a COOH group, with three chiral carbons marked by asterisks")))

q(23, "Electrochemistry",
  p(r"What would be the electrode potential for the given half cell reaction at pH = 5 ? ______",
    r"\(\mathrm{2H_2O \rightarrow O_2 + 4H^{\oplus} + 4e^-}\); \(E^0_{red} = 1.23\ \mathrm{V}\)",
    r"(R = 8.314 J mol\(^{-1}\) K\(^{-1}\); Temp = 298 K; oxygen under std. atm. pressure of 1 bar)"),
  [],
  {"value": 1.52, "tolerance": 0},
  p(r"\(E = E_0 - \dfrac{0.0591}{4}\log[H^+]^4\)", r"\(E = 1.23 + 0.0591 \times \mathrm{pH}\)",
    r"\(E = 1.23 + 0.0591 \times (5)\)", r"\(E = 1.52\)"))

q(24, "Thermodynamics",
  p(r"The magnitude of work done by a gas that undergoes a reversible expansion along the path ABC shown in the figure is ______",
    img(24, 19, (185, 668, 580, 890),
        "Pressure (Pa) against volume (m^3) graph: pressure axis marked 4, 6, 8, 10 and volume axis marked 4, 6, 8, 10, 12 with the origin labelled (2, 2). A horizontal line from A at pressure 8 to B, then a straight line sloping down from B to C on the volume axis near 12")),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(|w| = \dfrac{1}{2}(6 + 10) = 48\ \mathrm{J}\)"))

q(25, MOLE,
  p(r"Ferrous sulphate heptahydrate is used to fortify foods with iron. The amount (in grams) of the salt required to achieve 10 ppm of iron in 100 kg of wheat is ______",
    "Atomic weight : Fe = 55.85; S = 32.00; O = 16.00"),
  [],
  {"value": 496, "tolerance": 0},
  p(r"\(\mathrm{PPM} = \dfrac{\text{Mass of Iron}}{\text{Mass of wheat}} \times 10^6\)",
    r"\(10 = \dfrac{\text{Mass of Iron}}{100 \times 10^3} \times 10^6\)", r"Mass of Fe = 1 gm", r"Mole of Fe \(= \dfrac{1}{56}\)",
    r"\(\mathrm{FeSO_4\cdot 7H_2O}\) contain = 1 mole of Fe atom", r"\(\therefore\) 56 gm in 1 mole", r"1 gm in \(\dfrac{1}{56}\) mole",
    r"\(\therefore\) Mass \(= \dfrac{1}{56} \times 277.85 = 496\) gm"))

paper.save()
