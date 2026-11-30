"""16 Apr 2018 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-16-s1-che")
q, img, at = paper.q, paper.img, paper.at

PRAC = "Practical Chemistry"
BOND = "Chemical Bonding and Molecular Structure"
COORD = "Coordination Compounds"
PB = "The p-Block Elements"
ALC = "Alcohols, Phenols and Ethers"

at(5)

q(31, PRAC,
  p(r"For standardizing NaOH solution, which of the following is used as a primary standard?"),
  opts("Sodium tetraborate", "Ferrous ammonium sulfate", "Oxalic acid", "dil. HCl"),
  ["C"],
  p("Oxalic acid is used as a primary standard for NaOH standardizing."))

q(32, "Amines",
  p("Products A and B formed in the following reactions are respectively :",
    img(32, 5, (180, 1040, 560, 1185),
        "Reaction scheme: 4-sulfobenzene with a CH2COO- group and NH3+ attached to a ring carbon (NH3+CH2COO- on the ring, SO3H at the opposite position) reacts with HNO2 to give A; A with C6H5NH2 gives B")),
  opts(img(32, 5, (183, 1180, 590, 1360),
           "Para-sulfonated benzene bearing N=N-O-C(=O)-CH3, and para-sulfonated benzene bearing N=N linked to a para-aminophenyl ring (NH2 at the end)"),
       img(32, 5, (703, 163, 1110, 340),
           "Para-sulfonated benzene bearing N=N-O-C(=O)-CH3, and para-sulfonated benzene bearing N=N-NH-phenyl"),
       img(32, 5, (703, 350, 1110, 500),
           "Para-sulfonated benzene bearing N=N-COCH3, and para-sulfonated benzene bearing N=N-phenyl"),
       img(32, 5, (715, 510, 1110, 680),
           "Para-sulfonated benzene bearing N=N-COCH3, and HO3S-C6H4-NH-C6H4-NH2 (two benzene rings joined through an NH, sulfonic acid on one end and NH2 on the other)")),
  ["A"],
  p(img(32, 16, (630, 630, 1110, 990),
        "Reaction scheme: the sulfonated benzene with NH3+CH2COO- reacts with HNO2 to give the diazonium acetate N2+ -O-C(=O)-CH3, in equilibrium with the covalent form N=N-O-C(=O)-CH3 (A); the diazonium compound with aniline gives the azo dye with N=N linked to a para-aminophenyl ring (B)")))

q(33, "The d- and f-Block Elements",
  p(r"When \(\mathrm{XO_2}\) is fused with an alkali metal hydroxide in presence of an oxidizing agent such as \(\mathrm{KNO_3}\), a dark green product is formed which disproportionates in acidic solution to afford a dark purple solution, X is -"),
  opts("Mn", "Cr", "V", "Ti"),
  ["A"],
  p(r"\(\mathrm{MnO_2 + KOH + KNO_3 \rightarrow \underset{(dark\ green)}{K_2MnO_4} + KNO_2 + H_2O}\)",
    r"\(\mathrm{3MnO_4^{2-} + 4H^+ \xrightarrow{disproportionation} \underset{(dark\ purple)}{2MnO_4^-} + MnO_2 + 2H_2O}\)"))

q(34, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product B formed in the following reaction sequence is -",
    img(34, 5, (720, 1040, 1110, 1125),
        "Reaction scheme: 4-methoxybenzaldehyde (MeO on the ring, CHO at the para position) with (i) C2H5MgBr, (ii) H2O gives A; A with HCl gives B")),
  opts(img(34, 5, (725, 1130, 890, 1200),
           "Benzene ring with Cl at the para position and a CH2-CH(Cl)-CH3 side chain"),
       img(34, 5, (935, 1130, 1110, 1200),
           "4-Methoxyphenyl ring with a prop-1-enyl side chain, CH=CH-CH3"),
       img(34, 5, (724, 1200, 900, 1295),
           "4-Methoxyphenyl ring with an allyl side chain CH2-CH=CH2"),
       img(34, 5, (935, 1200, 1110, 1310),
           "4-Methoxyphenyl ring with a CH(Cl)-CH2-CH3 side chain")),
  ["D"],
  p(img(34, 17, (110, 170, 600, 455),
        "Reaction scheme: 4-methoxybenzaldehyde with (i) C2H5MgBr, (ii) H2O gives A, the secondary alcohol 1-(4-methoxyphenyl)propan-1-ol (OH on the carbon next to the ring); A with HCl (SN1) gives B, the corresponding chloride 1-chloro-1-(4-methoxyphenyl)propane")))

q(35, PRAC,
  p(r"In a complexometric tritration of metal ion with ligand M(Metal ion) + L(Ligand) \(\rightarrow\) C(complex) end point is estimated spectrophotometrically (through light absorption). If 'M' and 'C' do not absorb light and only 'L' absorbs, then the titration plot between absorbed light (A) versus volume of ligand 'L' (V) would look like :"),
  opts(img(35, 6, (218, 295, 375, 420),
           "Graph of A against V(Ligand): a horizontal line at a constant low value, then rising linearly after a point"),
       img(35, 6, (418, 295, 590, 420),
           "Graph of A against V(Ligand): a straight line falling from a high value to a minimum, then rising linearly"),
       img(35, 6, (218, 420, 375, 545),
           "Graph of A against V(Ligand): a straight line rising from a low value to a maximum, then falling linearly"),
       img(35, 6, (418, 420, 590, 545),
           "Graph of A against V(Ligand): a straight line falling from a high value to a low value, then a horizontal line")),
  ["A"],
  p("Initially ligand is consumed by metal due to formation of complex. So absorbed light (A) remain constant, after complex formation is completed, extra volume of ligand solution increases ligand concentration and also increases absorbed light."))

at(6)

q(36, "Hydrocarbons",
  p("The major product of the following reaction is :",
    img(36, 6, (280, 655, 430, 750),
        "Phenyl ring bearing a CH=CH-CH3 side chain, with HBr written over the reaction arrow")),
  opts(img(36, 6, (215, 770, 375, 860), "Phenyl ring with a CH2CH2CH2Br side chain"),
       img(36, 6, (418, 770, 590, 860), "Phenyl ring with a CH(Br)-CH2-CH3 side chain"),
       img(36, 6, (215, 880, 375, 975), "Phenyl ring with a CH2-CH(Br)-CH3 side chain"),
       img(36, 6, (418, 880, 590, 1015), "Benzene ring with a CH=CH-CH3 side chain and Br at the para position")),
  ["B"],
  p(img(36, 17, (170, 700, 600, 950),
        "Reaction scheme: phenyl-CH=CH-CH3 with HBr gives the benzyl carbocation phenyl-CH(+)-CH2-CH3 (benzal carbocation); Br- then attacks to give phenyl-CH(Br)-CH2-CH3")))

q(37, "Biomolecules",
  p("Among the following the incorrect statement is -"),
  opts("Cellulose and amylase have 1,4-glycosidic linkage",
       r"Lactose contains \(\beta\)-D-galactose and B-D-glucose",
       "Maltose and lactose have 1,4-glycosidic linkage",
       "Sucrose and amylase have 1,2-glycosidic linkage"),
  ["D"],
  p(r"In amylase 1,4-\(\alpha\)-glycosidic linkage is present."))

q(38, "General Principles and Processes of Isolation of Elements",
  p("In the extraction of copper from its sulphide ore, metal is finally obtained by the oxidation of cuprous sulphide with -"),
  opts(r"\(\mathrm{SO_2}\)", r"\(\mathrm{Fe_2O_3}\)", r"\(\mathrm{Cu_2O}\)", "CO"),
  ["C"],
  p(r"\(\mathrm{Cu_2S + 2Cu_2O \longrightarrow 6Cu + SO_2}\)",
    r"It is an example of auto-reduction, \(\mathrm{Cu_2O}\) is reduced to copper metal."))

q(39, PB,
  p(r"Among the oxides of nitrogen : \(\mathrm{N_2O_3}\), \(\mathrm{N_2O_4}\) and \(\mathrm{N_2O_5}\); the molecule (s) having nitrogen-nitrogen bond is/are -"),
  opts(r"\(\mathrm{N_2O_3}\) and \(\mathrm{N_2O_4}\)", r"\(\mathrm{N_2O_4}\) and \(\mathrm{N_2O_5}\)",
       r"\(\mathrm{N_2O_3}\) and \(\mathrm{N_2O_5}\)", r"Only \(\mathrm{N_2O_5}\)"),
  ["A"],
  p(img(39, 17, (180, 1180, 470, 1305),
        "Structures of N2O3 (O=N-N(=O) with a coordinate bond arrow to O and a lone pair on N) and N2O4 (O2N-NO2 with two coordinate bond arrows), both showing a nitrogen-nitrogen bond")))

q(40, BOND,
  p("Which of the following conversions involves change in both shape and hybridization ?"),
  opts(r"\(\mathrm{H_2O \rightarrow H_3O^+}\)", r"\(\mathrm{BF_3 \rightarrow BF_4^-}\)",
       r"\(\mathrm{CH_4 \rightarrow C_2H_6}\)", r"\(\mathrm{NH_3 \rightarrow NH_4^+}\)"),
  ["B"],
  p(r"\(\mathrm{BF_3 \longrightarrow BF_4^-}\)",
    img(40, 17, (700, 165, 1010, 365),
        "BF3 is sp2 hybridised and trigonal planar; BF4- is sp3 hybridised and tetrahedral")))

q(41, BOND,
  p("The most polar compound among the following is -"),
  opts(img(41, 6, (735, 645, 890, 745),
           "Cyclohexene ring with a methyl group on the ring double-bond carbon and an exocyclic isopropylidene group (=C(CH3)2) on the carbon two positions away; no fluorine"),
       img(41, 6, (935, 635, 1030, 765),
           "The same ring with F on the ring double-bond carbon (top) and F on the ring carbon at the bottom, on the opposite side of the ring, with the isopropylidene group"),
       img(41, 6, (735, 780, 900, 895),
           "The same ring with F on the ring double-bond carbon (top) and an exocyclic =C(CH3)F group whose F points to the right, the same side as the ring F"),
       img(41, 6, (935, 760, 1030, 895),
           "The same ring with F on the ring double-bond carbon (top) and an exocyclic =C(CH3)F group whose F points down")),
  ["C"],
  p("Among the substituents attached to the given compounds, fluorine has maximum electronegativity. So it will push electron pair towards itself. In option (2), the two F groups are attached opposite to each other thus net dipole moment will cancel each other and reduce its polarity. In option (4), the F groups are attached in slightly opposite direction thus this also decreases its polarity. But in option (3), the compound has the two F groups along same direction. Thus net dipole moment will increase in this direction thus it will have maximum polarity. Thus the compound in option (3) has maximum polarity."),
)

q(42, COORD,
  p(r"In Wilkinson's catalyst, the hybridization of central metal ion and its shape are respectively -"),
  opts(r"\(\mathrm{sp^3d}\), trigonal bipyramidal", r"\(\mathrm{d^2sp^3}\), octahedral",
       r"\(\mathrm{dsp^2}\), square planar", r"\(\mathrm{sp^3}\), tetrahedral"),
  ["C"],
  p(r"Wilkinson catalyst is \(\mathrm{[RhCl(PPh_3)_3]}\)"))

q(43, "Equilibrium",
  p(r"At 320 K, a gas \(\mathrm{A_2}\) is 20 % dissociated to A(g). The standard free energy change at 320 K and 1 atm in \(\mathrm{J\ mol^{-1}}\) is approximately :",
    r"(\(\mathrm{R = 8.314\ JK^{-1}\ mol^{-1}}\); ln 2 = 0.693; ln 3 = 1.098)"),
  opts("1844", "2068", "4281", "4763"),
  ["C"],
  p(r"In the reaction \(\mathrm{A_2 \rightleftharpoons 2A}\)",
    r"Initially, Let \(\mathrm{[A_2] = 1\ M}\) and \(\mathrm{[A] = 0\ M}\)",
    r"After 20 % dissociation, 80 % of \(\mathrm{A_2}\) remains.",
    r"\(\mathrm{[A_2]} = 1 \times \frac{80}{100} = 0.8\ \mathrm{M}\)",
    r"20 % of 1M is \(1 \times \frac{20}{100} = 0.2\). \(\mathrm{[A]} = 2 \times 0.2 = 0.4\ \mathrm{M}\)",
    "The equilibrium constant",
    r"\(K = \frac{[\mathrm{A}]^2}{[\mathrm{A_2}]}\ ;\ K = \frac{[0.4]^2}{[0.8]} = 0.2\)",
    r"\(\Delta G^\circ = -RT \ln K = -8.314\ \mathrm{JK^{-1}\ mol^{-1}} \times 320\ \mathrm{K} \times \ln 0.2 = 4281\ \mathrm{J/mol}\)"))

q(44, COORD,
  p("Which of the following complexes will show geometrical isomerism ?"),
  opts("Potassium tris(oxalate)-chromate (III)", "Pentaaquachlorochromium (III) chloride",
       "Aquachlorobis (ethylenediamine) cobalt (II) chloride", "Potassium amminetrichloroplatinate (II)"),
  ["C"],
  p(r"\(\mathrm{[Co(H_2O)Cl(en)_2]Cl}\)",
    img(44, 18, (160, 165, 590, 390),
        "Two geometrical isomers of [Co(H2O)Cl(en)2]+: in one, H2O and Cl are on adjacent (cis) positions with the two en ligands; in the other, H2O and Cl are on opposite (trans) positions with the two en ligands in the plane")))

at(7)

q(45, "Structure of Atom",
  p("Which of the following is false ?"),
  opts("Splitting of spectral lines in electrical field is called Stark effect.",
       "Frequency of emitted radiation from a black body goes from a lower wavelength to higher wavelength as the temperature increases",
       "Photon has momentum as well as wavelength",
       "Rydberg constant has unit of energy"),
  ["B", "D"],
  p(r"When temperature is increased, black body emit high energy radiation, from higher wavelength to lower wavelength. Rydberg constant has unit of length i.e. \(\mathrm{cm^{-1}}\)"),
  key="Career Point answer key (options 2 and 4 both given)")

q(46, "Electrochemistry",
  p("When 9.65 ampere current was passed for 1.0 hour into nitrobenzene in acidic medium, the amount of p-amino-phenol produced is .... ."),
  opts("109.0 g", "98.1 g", "9.81 g", "10.9 g"),
  ["C"],
  p("9.65 ampere current was passed for 1.0 hour (3600 seconds)",
    r"Number of moles of electrons passed \(= \frac{I(A) \times t(s)}{96500} = \frac{9.65\mathrm{A} \times 3600\mathrm{s}}{96500} = 0.36\) moles",
    img(46, 18, (180, 685, 600, 905),
        "Reaction scheme: nitrobenzene with conc. H2SO4 and 4[H] gives phenylhydroxylamine (C6H5NHOH); by rearrangement this gives p-aminophenol (NH2 and OH at para positions)"),
    r"\(\mathrm{C_6H_5NO_2 + 4e^- + 4H^+ \longrightarrow}\) p-Aminophenol \(\mathrm{+ H_2O}\)",
    "4 moles of electrons will reduce 1 mole of nitrobenzene to p-aminophenol.",
    r"0.36 moles of electrons will reduce \(\frac{0.36}{4} = 0.09\) moles of nitrobenzene to p-aminophenol.",
    "p-aminophenol molar mass = 109.14 g/mol",
    "Mass of p-aminophenol obtained = 109.14 g/mol × 0.09 mol = 9.81 g"))

q(47, "Thermodynamics",
  p(r"For which of the following processes, \(\Delta S\) is negative ?"),
  opts(r"C(diamond) \(\rightarrow\) C(graphite)", r"\(\mathrm{N_2}\)(g, 1atm) \(\rightarrow\) \(\mathrm{N_2}\)(g, 5atm)",
       r"\(\mathrm{N_2}\)(g, 273K) \(\rightarrow\) \(\mathrm{N_2}\)(g, 300K)", r"\(\mathrm{H_2}\)(g) \(\rightarrow\) 2H(g)"),
  ["B"],
  p(r"(1) When diamond is converted into graphite when it is heated to \(1500^\circ\mathrm{C}\) and entropy is increased so \(\Delta S \gt 0\).",
    r"(2) When pressure increases then molecules of gas will come closer and intermolecular distance decreases so entropy will also decrease and \(\Delta S \lt 0\).",
    r"(3) When we increase the temperature of a gas then randomness is increased due to kinetic energy gained by molecules. So, \(\Delta S \gt 0\).",
    r"(4) \(\mathrm{H_2}\) molecule is converted into atoms, the no. of particles increases. Thus entropy will increase. So \(\Delta S \gt 0\)."))

q(48, "Some Basic Concepts of Chemistry",
  p(r"An unknown chlorohydrocarbon has 3.55 % of chlorine. If each molecule of the hydrocarbon has one chlorine atom only, chlorine atoms present in 1 g of chlorohydrocarbon are :",
    r"(Atomic wt. of Cl = 35.5u ; Avogadro constant = \(6.023 \times 10^{23}\ \mathrm{mol^{-1}}\))"),
  opts(r"\(6.023 \times 10^{9}\)", r"\(6.023 \times 10^{23}\)", r"\(6.023 \times 10^{21}\)", r"\(6.023 \times 10^{20}\)"),
  ["D"],
  p("Given percentage of chlorine in an hydrocarbon = 3.55 % i.e.,",
    "100 g of chlorohydrocarbon has 3.55 g of chlorine.",
    r"1 g of chlorohydrocarbon will have \(\frac{3.55}{100} = 0.0355\) g of chlorine.",
    "Atomic wt. of Cl = 35.5 g/mol",
    r"Number of moles of Cl \(= \frac{0.0355\ \mathrm{g}}{35.5\ \mathrm{g/mol}} = 0.001\) mole",
    r"Number of atoms of Cl \(= 0.001\ \mathrm{mole} = 6.023 \times 10^{23}\ \mathrm{mol^{-1}} = 6.023 \times 10^{20}\)"))

q(49, PRAC,
  p("The incorrect statement out of the following is -"),
  opts(r"\(\mathrm{Cu^{2+}}\) ion gives chocolate coloured precipitate with potassium ferrocyanide solution",
       r"\(\mathrm{Cu^{2+}}\) and \(\mathrm{Ni^{2+}}\) ions give black precipitate with \(\mathrm{H_2S}\) in presence of HCl solution",
       "Ferric ion gives blood red colour with potassium thiocyanate",
       r"\(\mathrm{Cu^{2+}}\) salts give red coloured borax bead test in reducing flame."),
  ["B"],
  p(r"Due to common ion effect insufficient concentration of sulphide ion (\(\mathrm{S^{2-}}\)) is produced. Thus the ionic product of \(\mathrm{Ni^{2+}}\) and \(\mathrm{S^{2-}}\) ions is less than the \(K_{sp}\) of NiS, so NiS will not precipitate out."))

q(50, "Solutions",
  p(r"The mass of non-volatile, non-electrolyte solute (molar mass = 50 g \(\mathrm{mol^{-1}}\)) needed to be dissolved in 114 g octane to reduce its vapour pressure to 75 %, is .............. ."),
  opts("37.5 g", "75 g", "150 g", "50 g"),
  ["C"],
  p("Molar mass of octane = 114 g/mol",
    "From the lowering of vapour pressure we have",
    r"\[\frac{\Delta P}{P} = \frac{\frac{W_2}{M_2}}{\frac{W_2}{M_2} + \frac{W_1}{M_1}}\]",
    r"\[\frac{75}{100} = \frac{\frac{W_2}{50\ \mathrm{g/mol}}}{\frac{W_2}{50\ \mathrm{g/mol}} + \frac{114\ \mathrm{g}}{114\ \mathrm{g/mol}}}\]",
    r"\[0.75 = \frac{\frac{W_2}{50}}{\frac{W_2}{50} + 1}\]",
    r"\[\frac{W_2}{50} + 1 = \frac{W_2}{50 \times 0.75}\]",
    r"\[W_2 = 150\ \mathrm{g}\]",
    "Note : W2 and M2 are mass and molar mass of solute and W1 and M1 are mass and molar mass of octane."))

q(51, BOND,
  p("The incorrect geometry is represented by ............... ."),
  opts(r"\(\mathrm{NF_3}\)-trigonal planar", r"\(\mathrm{BF_3}\)-trigonal planar",
       r"\(\mathrm{AsF_5}\)-trigonal bipyramidal", r"\(\mathrm{H_2O}\)-bent"),
  ["A"],
  p(img(51, 19, (290, 160, 430, 240),
        "NF3 structure: nitrogen with a lone pair on top and three fluorine atoms attached"),
    r"\(\mathrm{NF_3}\) has trigonal pyramidal geometry. N atom has one lone pair and three bond pairs of electrons. The electron pair geometry is tetrahedral and molecular geometry is trigonal pyramidal. The bond angles are lower than tetrahedral bond angles due to lone pair - lone pair and lone pair - bond pair repulsions. N atom is \(\mathrm{sp^3}\) hybridised."))

q(52, "States of Matter",
  p(r"Assuming ideal gas behaviour, the ratio of density of ammonia to that of hydrogen chloride at same temperature and pressure is : (Atomic wt. of Cl = 35.5 u)"),
  opts("1.46", "1.64", "0.46", "0.64"),
  ["C"],
  p("From ideal gas equation -",
    r"\(PV = nRT\), where \(n = m/M\)",
    r"So, \(PV = mRT/M\), \(P = mRT/MV\), \(P = dRT/M\)",
    r"At constant temperature and pressure \(d \propto M\), \(d_1/d_2 = M_1/M_2\)",
    "(Here d1 and M1 are density and molecular mass of ammonia and d2 and M2 are density and molecular mass of hydrogen chloride)",
    r"\(d_1/d_2 = 17/36.5 = 0.46\)"))

q(53, "Chemistry in Everyday Life",
  p("The correct match between items of List-I and List-II is -",
    "List-I: (A) Phenelzine (B) Chloroxylenol (C) Uracil (D) Ranitidine",
    "List-II: (p) Pyrimidine (q) Furan (r) Hydrazine (s) Phenol"),
  opts("(A)-(s); (B)-(r); (C)-(q); (D)-(p)", "(A)-(r); (B)-(s); (C)-(p); (D)-(q)",
       "(A)-(r); (B)-(s); (C)-(q); (D)-(p)", "(A)-(s); (B)-(r); (C)-(p); (D)-(q)"),
  ["B"],
  p("Phenelzine contains hydrazine", "Chloroxylenol contains phenol", "Uracil is the pyrimidine base",
    "Ranitidine contains furan ring"))

q(54, "Equilibrium",
  p(r"The gas phase reaction \(\mathrm{2NO_2(g) \rightarrow N_2O_4(g)}\) is an exothermic reaction. The decomposition of \(\mathrm{N_2O_4}\), in equilibrium mixture of \(\mathrm{NO_2(g)}\) and \(\mathrm{N_2O_4(g)}\), can be increased by :"),
  opts("addition of an inert gas at constant pressure", "lowering the temperature",
       "increasing the pressure", "addition of an inert gas at constant volume"),
  ["A"],
  p(r"Reaction at equilibrium \(\mathrm{N_2O_4 \rightleftharpoons 2NO_2}\)",
    "According to Le chateller's principle.",
    "(1) addition of an inert gas at constant pressure will increase volume and equilibrium shifts towards more number of molecules.",
    "(2) Decomposition of N2O4 will be forward reaction when temperature is increased. So, It is incorrect. It will not effect reaction (volume is constant)",
    r"(3) Increasing the pressure on a gas reaction shifts the position of equilibrium towards the side with fewer molecules. So, It will move in backward direction which leads to formation of \(\mathrm{N_2O_4}\) from \(\mathrm{NO_2}\)."))

at(8)

q(55, "Surface Chemistry",
  p(r"Which one of the following is not a property of physical adsorption ?"),
  opts("Higher the pressure, more the adsorption", "Greater the surface area, more the adsorption",
       "Lower the temperature, more the adsorption", "Unilayer adsorption occurs"),
  ["D"],
  p("The physical adsorption is temperature and pressure dependent. It increases with increase in pressure and decreases with increase in temperature. Also, when there is more surface area then physical adsorption will be more. Physical adsorption forms multiple layer of adsorption. Thus, statement given in option (4) is incorrect."))

q(56, PB,
  p(r"A group 13 element 'X' reacts with chlorine gas to produce a compound \(\mathrm{XCl_3}\). \(\mathrm{XCl_3}\) is electron deficient and easily reacts with \(\mathrm{NH_3}\) to form \(\mathrm{Cl_3X \leftarrow NH_3}\) adduct, however, \(\mathrm{XCl_3}\) does not dimerize, X is -"),
  opts("B", "Al", "In", "Ga"),
  ["A"],
  p(r"\(\mathrm{BCl_3}\)",
    img(56, 19, (700, 440, 1115, 625),
        "Scheme: B + Cl2 gives BCl3 (written BCl2 in the source; does not dimerise due to p pi-p pi back bonding); BCl3 with NH3 gives the adduct Cl3B <- NH3 (boron with three Cl, arrow from the nitrogen of NH3 to boron)"),
    r"\(\mathrm{BCl_3}\) is electron deficient but it does not form dimer like Al, Ga or In because its electron deficiency is complemented by the formation of co-ordinate bond between lone pair of electron of chlorine and empty unhybridized p-orbital of boron forming p\(\pi\)-p\(\pi\) bonding."))

q(57, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is :",
    img(57, 8, (240, 925, 460, 1050),
        "Reactant: a chain with Br on a wedge bond at one end carbon, a carbon-carbon double bond in the chain, and NH2 on a hashed bond at the other stereocentre; KOH, SN2 written over the arrow")),
  opts(img(57, 8, (218, 1045, 380, 1165),
           "Product with OH on a hashed bond at the left carbon, the double bond, and NH2 on a wedge bond at the right carbon"),
       img(57, 8, (418, 1045, 580, 1165),
           "Product with OH on a wedge bond at the left carbon, the double bond, and NH2 on a hashed bond at the right carbon"),
       img(57, 8, (218, 1170, 380, 1285),
           "Product with H2N on a wedge bond at the left carbon, the double bond, and OH on a hashed bond at the right carbon"),
       img(57, 8, (418, 1170, 590, 1285),
           "Product with H2N on a wedge bond at the left carbon, the double bond, and OH on a wedge bond at the right carbon")),
  ["C"],
  p(img(57, 19, (690, 865, 1110, 1120),
        "Reactant with KOH, SN2 giving the product with OH replacing Br with inversion of configuration at that carbon (two drawings of the same product, one with NH2 on the left and one with H2N on the right)"),
    "Inversion takes place at the carbon containing bromine atom."))

q(58, "Chemical Kinetics",
  p("If 50 % of a reaction occurs in 100 seconds and 75 % of the reaction occurs in 200 seconds, the order of this reaction is -"),
  opts("2", "3", "zero", "1"),
  ["D"],
  p(img(58, 20, (190, 165, 450, 430),
        "Diagram: A0 falls to A0/2 after the arrow labelled 100 second, then to A0/4 after the arrow labelled 200 second; a bracket on the left marks 75 % complete"),
    "First order reaction as half life is constant."))

q(59, ALC,
  p("The major product of the given reaction is :",
    img(59, 8, (700, 190, 1010, 260),
        "3-Methoxyphenol (MeO and OH meta on a benzene ring) with (i) OHC-CH2-COCl and (ii) H2SO4, heat written over the arrow")),
  opts(img(59, 8, (735, 285, 880, 398),
           "Chromone-type ring: benzene fused to a pyranone with C=O, OMe on the benzene carbon next to the ring fusion (peri position)"),
       img(59, 8, (735, 399, 930, 472),
           "Coumarin (benzopyran-2-one) with OMe on the benzene ring"),
       img(59, 8, (735, 475, 900, 585),
           "Chromone (benzopyran-4-one) with OMe on the benzene ring"),
       img(59, 8, (735, 585, 880, 690),
           "Coumarin (benzopyran-2-one) with OMe on the benzene carbon next to the ring fusion")),
  ["B"],
  p(img(59, 20, (200, 600, 560, 885),
        "Scheme: 3-methoxyphenol with (i) OHC-CH2-COCl gives the ester (phenolic oxygen attached to C(=O)-CH2-CHO); (ii) H2SO4, heat gives cyclisation to the coumarin with OMe on the benzene ring"),
    "Acid chloride is more reactive than aldehyde. Hence, phenolic - OH will react with -COCl group first to form ester. This is followed by cyclisation in presence of conc. Sulfuric acid."))

q(60, ALC,
  p("Which of the following compounds will most readily be dehydrated to give alkene under acidic condition ?"),
  opts("4-Hydroxypentan-2-one", "3-Hydroxypentan-2-one", "1-Pentanol", "2-Hydroxycyclopentanone"),
  ["A"],
  p(img(60, 20, (184, 942, 328, 1022),
        "4-Hydroxypentan-2-one: a chain with OH on carbon 4 and C=O on carbon 2"),
    "will most readily be dehydrated to give unsaturated ketone",
    img(60, 20, (185, 1050, 400, 1130),
        "The alpha,beta-unsaturated ketone pent-3-en-2-one, CH3-CH=CH-C(=O)-CH3"),
    r"\(\alpha,\beta\)-Unsaturated ketone"))

paper.save()
