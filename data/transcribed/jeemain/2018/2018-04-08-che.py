"""8 Apr 2018 (offline), Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-08-che")
q, img, at = paper.q, paper.img, paper.at

BOND = "Chemical Bonding and Molecular Structure"
EQ = "Equilibrium"
PB = "The p-Block Elements"
COORD = "Coordination Compounds"
AMINE = "Amines"
PHENOL = "Alcohols, Phenols and Ethers"
BIO = "Biomolecules"

at(24)

q(31, "Some Basic Concepts of Chemistry",
  p(r"The ratio of mass percent of C and H of an organic compound \(\mathrm{(C_XH_YO_Z)}\) is 6 : 1. If one molecule of the above compound \(\mathrm{(C_XH_YO_Z)}\) contains half as much oxygen as required to burn one molecule of compound \(\mathrm{C_XH_Y}\) completely to \(\mathrm{CO_2}\) and \(\mathrm{H_2O}\). The empirical formula of compound \(\mathrm{C_XH_YO_Z}\) is -"),
  opts(r"\(\mathrm{C_3H_6O_3}\)", r"\(\mathrm{C_2H_4O}\)", r"\(\mathrm{C_3H_4O_2}\)", r"\(\mathrm{C_2H_4O_3}\)"),
  ["D"],
  p(r"\(\mathrm{C_xH_y + \left(x + \frac{y}{4}\right)O_2 \longrightarrow xCO_2 + \frac{y}{2}H_2O}\)",
    r"1 mol requires \(\left(x + \frac{y}{4}\right)\) mol of \(\mathrm{O_2}\)",
    r"Amount of oxygen in the compound \(= 2 \times \dfrac{\left(x + \frac{y}{4}\right)}{z} = z\) or \(\dfrac{x + y}{4} = z\)",
    r"\(x + \dfrac{y}{4} = z\)",
    r"As C : H mass ratio is 6 : 1, mole ratio \(\dfrac{x}{y} = \dfrac{6/12}{1/1} = \dfrac{1}{2}\), so \(y = 2x\)",
    r"Putting the value of y in the above equation: \(x + \dfrac{2x}{4} = z\), so \(\dfrac{3x}{2} = z\)",
    r"\(x : y : z = x : 2x : \dfrac{3x}{2} = 1 : 2 : \dfrac{3}{2} = 2 : 4 : 3\)"))

at(25)

q(32, "The Solid State",
  p("Which type of 'defect' has the presence of cations in the interstitials sites ?"),
  opts("Schottky defect", "Vacancy defect", "Frenkel defect", "Metal deficiency defect"),
  ["C"],
  p("Frenkel defect result in arrangement of cation at interstitial site"))

q(33, BOND,
  p(r"According to molecular orbital theory, which of the following will <strong>not</strong> be a viable molecule ?"),
  opts(r"\(\mathrm{He_2^{2+}}\)", r"\(\mathrm{He_2^{+}}\)", r"\(\mathrm{H_2^{-}}\)", r"\(\mathrm{H_2^{2-}}\)"),
  ["D"],
  p(r"\(\mathrm{H_2^{2-}}\): 4 electrons \(= \sigma 1s^2, \sigma^* 1s^2\)",
    r"B.O. \(= \dfrac{2-2}{2} = 0\)",
    r"\(\therefore\) It does not exist as B.O. is zero"))

q(34, EQ,
  p(r"Which of following lines correctly show the temperature dependence of equilibrium constant K, for an exothermic reaction ?",
    img(34, 25, (465, 1030, 755, 1280),
        "Graph of ln K (vertical axis) against 1/T(K) (horizontal axis) with the origin marked (0,0). Line A is solid and rises to the right with a positive slope, above the axis on the left. Line B is dashed and also rises to the right with a positive slope, crossing the horizontal axis. Line C is dotted and falls to the right with a negative slope. Line D is dashed and falls to the right with a negative slope, below the axis")),
  opts("A and B", "B and C", "C and D", "A and D"),
  ["A"],
  p(r"\(\ln K = -\dfrac{\Delta H}{RT} + \text{const.}\)",
    r"Since \(\Delta H = -\text{ve}\) for an exothermic reaction, the slope is +ve, i.e. (A) and (B)"))

at(26)

q(35, "Thermodynamics",
  p(r"The combustion of benzene (\(\ell\)) gives \(\mathrm{CO_2(g)}\) and \(\mathrm{H_2O(\ell)}\). Given that heat of combustion of benzene at constant volume is \(-3263.9\ \mathrm{kJ\ mol^{-1}}\) at 25&deg;C; heat of combustion (in \(\mathrm{kJ\ mol^{-1}}\)) of benzene at constant pressure will be - (R = 8.314 \(\mathrm{JK^{-1}\ mol^{-1}}\))"),
  opts("4152.6", r"\(-452.46\)", "3260", r"\(-3267.6\)"),
  ["D"],
  p(r"\(\mathrm{C_6H_6(\ell) + \frac{15}{2}O_2(g) \longrightarrow 6CO_2(g) + 3H_2O(\ell)}\)",
    r"\(\Delta n_g = \dfrac{6 - 15}{2} = -\dfrac{3}{2}\)",
    r"\(\Delta H = \Delta E + \Delta n_g RT = -3263.9 - \dfrac{3}{2} \times \dfrac{8.314 \times 298}{1000}\)",
    r"\(= -3263.9 - 3.716358 = -3267.616\ \mathrm{kJ/mol}\)"))

q(36, "Solutions",
  p("For 1 molal aqueous solution of the following compounds, which one will show the highest freezing point ?"),
  opts(r"\(\mathrm{[Co(H_2O)_6]Cl_3}\)", r"\(\mathrm{[Co(H_2O)_5Cl]Cl_2.H_2O}\)",
       r"\(\mathrm{[Co(H_2O)_4Cl_2]Cl.2H_2O}\)", r"\(\mathrm{[Co(H_2O)_3Cl_3].3H_2O}\)"),
  ["D"],
  p(r"\(\Delta T_f\) (Freezing point depression) \(\propto\) n (no. of particles)",
    r"\(\therefore\) If no. of particles \(\downarrow\), freezing point is more",
    r"\(\mathrm{[Co(H_2O)_3Cl_3].3H_2O}\) is a non-electrolyte (1 particle), the fewest, so it has the highest freezing point."),
  key="Verified on review (Career Point key: option 1)",
  note="The printed key is option 1, but its own reasoning (fewer particles, higher freezing point) points to option 4: [Co(H2O)3Cl3].3H2O gives 1 particle while option 1 gives 4 ions (the lowest freezing point). Answer set to option 4 and a concluding line added to the solution.")

at(27)

q(37, EQ,
  p(r"An aqueous solution contains 0.10 M \(\mathrm{H_2S}\) and 0.20 M HCl. If the equilibrium constants for the formation of \(\mathrm{HS^-}\) from \(\mathrm{H_2S}\) is \(1.0 \times 10^{-7}\) and that of \(\mathrm{S^{2-}}\) from \(\mathrm{HS^-}\) ions is \(1.2 \times 10^{-13}\) then the concentration of \(\mathrm{S^{2-}}\) ions in aqueous solution is -"),
  opts(r"\(5 \times 10^{-8}\)", r"\(3 \times 10^{-20}\)", r"\(6 \times 10^{-21}\)", r"\(5 \times 10^{-19}\)"),
  ["B"],
  p(r"\(\mathrm{H_2S \rightleftharpoons 2H^+ + S^{-2}}\)",
    r"\(K_{eq.} = 1 \times 10^{-7} \times 1.2 \times 10^{-13} = \dfrac{[H^+]^2[S^{-2}]}{[H_2S]}\)",
    r"\(1.2 \times 10^{-20} = \dfrac{(0.2)^2 \times S^{-2}}{0.1}\)",
    r"\([S^{-2}] = \dfrac{0.1 \times 1.2 \times 10^{-20}}{0.04} = 3 \times 10^{-20}\ \mathrm{M}\)"))

q(38, EQ,
  p(r"An aqueous solution contains an unknown concentration of \(\mathrm{Ba^{2+}}\). When 50 mL of a 1 M solution of \(\mathrm{Na_2SO_4}\) is added, \(\mathrm{BaSO_4}\) just begins to precipitate. The final volume is 500 mL. The solubility product of \(\mathrm{BaSO_4}\) is \(1 \times 10^{-10}\). What is the original concentration of \(\mathrm{Ba^{2+}}\) ?"),
  opts(r"\(5 \times 10^{-9}\ \mathrm{M}\)", r"\(2 \times 10^{-9}\ \mathrm{M}\)", r"\(1.1 \times 10^{-9}\ \mathrm{M}\)", r"\(1.0 \times 10^{-10}\ \mathrm{M}\)"),
  ["C"],
  p(r"\(K_{sp} = [Ba^{+2}][SO_4^{-2}]\). In 500 mL volume \(\mathrm{SO_4^{-2}}\) conc. is",
    r"\(M_1V_1 = M_2V_2\): \(1 \times 50 = M_2 \times 500\), \(M_2 = 0.1\ \mathrm{M}\)",
    r"\(1 \times 10^{-10} = [Ba^{+2}][0.1]\), \([Ba^{+2}] = 1 \times 10^{-9}\ \mathrm{M}\)",
    "Initial conc. will be,",
    r"\(M_1V_1 = M_2V_2\): \(M_1 \times 450 = 1 \times 10^{-9} \times 500\)",
    r"\(M_1 = 1.11 \times 10^{-9}\ \mathrm{M}\)"))

at(28)

q(39, "Chemical Kinetics",
  p("At 518&deg;C, the rate of decomposition of sample of gaseous acetaldehyde, initially at a pressure of 363 Torr, was 1.00 Torr s<sup>-1</sup> when 5% had reacted and 0.5 Torr s<sup>-1</sup> when 33% had reacted. The order of the reaction is -"),
  opts("2", "3", "1", "0"),
  ["A"],
  p(r"\(\mathrm{CH_3CHO \longrightarrow CH_4 + CO}\)",
    r"Initially 363; after reaction: \(363 - x\), \(x\), \(x\)",
    r"If \(x = \dfrac{5}{100} \times 363 = 5 \times 3.63 = 18.15\)",
    r"Rate of decomposition \(r = -\dfrac{d(CH_3CHO)}{dt} = K[A]^X\)",
    r"\(1.00 = K \cdot (363 - 18.15)^X\)",
    r"Similarly \(0.5 = K(363 - 119.29)^X\)",
    r"\(2 = \left(\dfrac{344.85}{243.21}\right)^X\)",
    r"\(2 = (1.41)^X\) or \(X = 2\)"))

at(29)

q(40, "Electrochemistry",
  p("How long (approximate) should water be electrolysed by passing through 100 amperes current so that the oxygen released can completely burn 27.66 g of diborane ? (Atomic weight of B = 10.8 u)"),
  opts("6.4 hours", "0.8 hours", "3.2 hours", "1.6 hours"),
  ["C"],
  p(r"\(\mathrm{B_2H_6 + 3O_2 \longrightarrow B_2O_3 + 3H_2O}\)",
    r"\(\dfrac{27.66}{27.6} = 1\) mol of \(\mathrm{B_2H_6}\) needs 3 mol \(\mathrm{O_2}\) \(= 3 \times 22.4\) L (at N.T.P. volume in litre)",
    r"\(\dfrac{V}{V_e} = \dfrac{i \times t}{96500}\)",
    r"\(\dfrac{3 \times 22.4}{5.6} = \dfrac{100 \times t}{96500}\)",
    r"\(t = 11580\ \mathrm{sec} = 3.21\) hours"))

q(41, PB,
  p(r"The recommended concentration of fluoride ion in drinking water is up to 1 ppm as fluoride ion is required to make teeth enamel harder by converting \(\mathrm{[3Ca_3(PO_4)_2.Ca(OH)_2]}\) to :"),
  opts(r"\(\mathrm{[CaF_2]}\)", r"\(\mathrm{[3(CaF_2).Ca(OH)_2]}\)", r"\(\mathrm{[3Ca_3(PO_4)_2.CaF_2]}\)", r"\(\mathrm{[3\{Ca(OH)_2\}.CaF_2]}\)"),
  ["C"],
  p(r"\(\mathrm{[3Ca_3(PO_4)_2.Ca(OH)_2]}\) (hydroxyapatite) \(\xrightarrow[\text{1 ppm or 1 mg dm}^{-3}]{F^{\ominus}}\) \(\mathrm{[3Ca_3(PO_4)_2.CaF_2]}\) (fluorapatite, hard enamel)"))

q(42, BOND,
  p("Which of the following compounds contains(s) no covalent bond(s) ?",
    r"\(\mathrm{KCl,\ PH_3,\ O_2,\ B_2H_6,\ H_2SO_4}\)"),
  opts(r"\(\mathrm{KCl,\ B_2H_6,\ PH_3}\)", r"\(\mathrm{KCl,\ H_2SO_4}\)", r"\(\mathrm{KCl}\)", r"\(\mathrm{KCl,\ B_2H_6}\)"),
  ["C"],
  p("KCl is an ionic compound it does not content covalent bond."))

at(30)

q(43, PB,
  p("Which of the following are Lewis acids ?"),
  opts(r"\(\mathrm{PH_3}\) and \(\mathrm{BCl_3}\)", r"\(\mathrm{AlCl_3}\) and \(\mathrm{SiCl_4}\)",
       r"\(\mathrm{PH_3}\) and \(\mathrm{SiCl_4}\)", r"\(\mathrm{BCl_3}\) and \(\mathrm{AlCl_3}\)"),
  ["B", "D"],
  p(r"\(\mathrm{BCl_3}\), \(\mathrm{AlCl_3}\) and \(\mathrm{SiCl_4}\) acts as Lewis acid."),
  note="The source accepts both options (2) and (4) as correct.")

q(44, BOND,
  p(r"Total number of lone pair of electrons in \(\mathrm{I_3^-}\) ion is"),
  opts("3", "6", "9", "12"),
  ["C"],
  p(img(44, 30, (180, 800, 380, 945),
        "Lewis structure of the I3- ion: three iodine atoms in a straight vertical line joined by single bonds inside square brackets with a negative charge. Each end iodine has three lone pairs and the central iodine has three lone pairs"),
    "(9 pair of e<sup>-</sup>)"))

q(45, EQ,
  p("Which of the following salts is the most basic in aqueous solution ?"),
  opts(r"\(\mathrm{Al(CN)_3}\)", r"\(\mathrm{CH_3COOK}\)", r"\(\mathrm{FeCl_3}\)", r"\(\mathrm{Pb(CH_3COO)_2}\)"),
  ["B"],
  p(r"\(\mathrm{CH_3COOK}\) is a WASB salt (salt of a weak acid and a strong base).",
    "Upon hydrolysis KOH gives strongest basic solution"))

at(31)

q(46, "Hydrogen",
  p(r"Hydrogen peroxide oxidises \(\mathrm{[Fe(CN)_6]^{4-}}\) to \(\mathrm{[Fe(CN)_6]^{3-}}\) in acidic medium but reduces \(\mathrm{[Fe(CN)_6]^{3-}}\) to \(\mathrm{[Fe(CN)_6]^{4-}}\) in alkaline medium. The other products formed are, respectively."),
  opts(r"\(\mathrm{(H_2O + O_2)}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{(H_2O + O_2)}\) and \(\mathrm{(H_2O + OH^-)}\)",
       r"\(\mathrm{H_2O}\) and \(\mathrm{(H_2O + O_2)}\)", r"\(\mathrm{H_2O}\) and \(\mathrm{(H_2O + OH^-)}\)"),
  ["C"],
  p(r"(a) \(\mathrm{\overset{-1}{H_2O_2} + [\overset{+2}{Fe}(CN)_6]^{-4} \xrightarrow{H^+} H_2\overset{-2}{O} + [\overset{+3}{Fe}(CN)_6]^{-3}}\) (\(\mathrm{H_2O_2}\) is reduced; \(\mathrm{Fe^{2+}}\) is oxidised)",
    r"(b) \(\mathrm{\overset{-1}{H_2O_2} + [\overset{+3}{Fe}(CN)_6]^{-3} \xrightarrow{Alkaline} \overset{0}{O_2} + [\overset{+2}{Fe}(CN)_6]^{-4}}\) (\(\mathrm{H_2O_2}\) is oxidised; \(\mathrm{Fe^{3+}}\) is reduced)"))

q(47, COORD,
  p(r"The oxidation states of Cr in \(\mathrm{[Cr(H_2O)_6]Cl_3}\), \(\mathrm{[Cr(C_6H_6)_2]}\), and \(\mathrm{K_2[Cr(CN)_2(O)_2(O_2)(NH_3)]}\) respectively are :"),
  opts(r"+3, +4, and +6", r"+3, +2, and +4", r"+3, 0, and +6", r"+3, 0, and +4"),
  ["C"],
  p(r"\(\mathrm{[Cr(H_2O)_6]Cl_3}\): \(x + 6(0) + 3(-1) = 0\), \(x = +3\)",
    r"\(\mathrm{[Cr(C_6H_6)_2]}\): \(x + 2(0) = 0\), \(x = 0\)",
    r"\(\mathrm{K_2[Cr(CN)_2(O)_2(O_2)(NH_3)]}\): \(2 + x + 2(-1) + 2(-2) + (-2) + (0) = 0\), \(x = +6\)"))

at(32)

q(48, PB,
  p("The compound that <strong>does not</strong> produce nitrogen gas by the thermal decomposition is :"),
  opts(r"\(\mathrm{Ba(N_3)_2}\)", r"\(\mathrm{(NH_4)_2Cr_2O_7}\)", r"\(\mathrm{NH_4NO_2}\)", r"\(\mathrm{(NH_4)_2SO_4}\)"),
  ["D"],
  p(r"(1) \(\mathrm{BaN_3 \longrightarrow Ba + 3N_2}\)",
    r"(2) \(\mathrm{(NH_4)_2Cr_2O_7 \longrightarrow N_2 + Cr_2O_3 + N_2O}\)",
    r"(3) \(\mathrm{NH_4NO_2 \longrightarrow N_2 + 2H_2O}\)",
    "All these give N<sub>2</sub>"))

q(49, PB,
  p("When metal 'M' is treated with NaOH, a white gelatinous precipitate 'X' is obtained, which is soluble in excess of NaOH. Compound 'X' when heated strongly gives an oxide which is used in chromatography as an adsorbent. The metal 'M' is :"),
  opts("Zn", "Ca", "Al", "Fe"),
  ["C"],
  p(r"\(\mathrm{M + NaOH \longrightarrow \underset{(X)}{Al(OH)_3}\downarrow \xrightarrow{NaOH} NaAlO_2}\)",
    r"\(\mathrm{Al(OH)_3 \xrightarrow{\Delta} Al_2O_3}\)",
    r"\(\therefore\) Element M = Al"))

at(33)

q(50, COORD,
  p("Consider the following reaction and statements :",
    r"\(\mathrm{[Co(NH_3)_4Br_2]^+ + Br^- \rightarrow [Co(NH_3)_3Br_3] + NH_3}\)",
    "(I) Two isomers are produced if the reactant complex ion is a <em>cis</em>-isomer.",
    "(II) Two isomers are produced if the reactant complex ion is a <em>trans</em>-isomer.",
    "(III) Only one isomer is produced if the reactant complex ion is a <em>trans</em>-isomer.",
    "(IV) Only one isomers is produced if the reactant complex ion is a <em>cis</em>-isomer."),
  opts("(I) and (II)", "(I) and (III)", "(III) and (IV)", "(II) and (IV)"),
  ["B"],
  p("When <em>cis</em>-isomer reacts -",
    img(50, 33, (180, 665, 665, 1080),
        "The cis-isomer of [Co(NH3)4Br2]+ (two Br next to each other) reacts with Br- to give two products: the facial isomer (three Br on one face of the octahedron) and the meridional isomer (three Br in a plane through the metal)"),
    "When <em>trans</em>-isomer reacts -",
    img(50, 33, (180, 1125, 665, 1310),
        "The trans-isomer of [Co(NH3)4Br2]+ (Br on opposite positions, top and bottom) reacts with Br- to give only one product, the isomer with Br at top, bottom and one side position"),
    r"\(\therefore\) <em>cis</em> isomer gives two isomer where as <em>trans</em> isomer gives one isomer"),
  key="Verified on review (Career Point key: option 4)",
  note="The printed key is option 4, but its own solution shows that the cis isomer gives two products (fac and mer) and the trans isomer only one (mer), which is statements (I) and (III), option 2.")

at(34)

q(51, BIO,
  p("Glucose on prolonged heating with HI gives :"),
  opts(r"<em>n</em>-Hexane", "1-Hexene", "Hexanoic acid", "6-iodohexanal"),
  ["A"],
  p(r"\(\mathrm{CHO(CHOH)_4CH_2OH \xrightarrow[\text{Prolonged}]{HI/\Delta} CH_3CH_2CH_2CH_2CH_2CH_3}\) (<em>n</em>-Hexane)",
    "This reaction gives the proof about straight chain structure of Glucose."))

q(52, "Hydrocarbons",
  p("The <em>trans</em>-alkenes are formed by the reduction of alkynes with :"),
  opts(r"\(\mathrm{H_2 - Pd/C,\ BaSO_4}\)", r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{Na/liq.\ NH_3}\)", "Sn &ndash; HCl"),
  ["C"],
  p(r"\(\mathrm{R-C \equiv C-R \xrightarrow{Na/Liquid\ NH_3}}\) <em>trans</em>-alkene (R and R on opposite sides of the double bond)",
    r"Mechanism: \(\mathrm{Na \rightarrow Na^+ + e^-}\); the alkyne accepts an electron to give a radical anion, which takes \(\mathrm{H}\) from \(\mathrm{NH_3}\) (\(\mathrm{H-NH_2}\)) to form a vinyl radical; this accepts another electron from \(\mathrm{Na}\) and a second \(\mathrm{H}\) from \(\mathrm{NH_3}\), giving the <em>trans</em>-alkene."))

at(35)

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following compounds will be suitable for Kjeldahl's method for nitrogen estimation?"),
  opts(img(53, 35, (185, 135, 290, 215), "Pyridine: a six-membered aromatic ring containing one nitrogen atom"),
       img(53, 35, (185, 215, 340, 290), "Aniline: a benzene ring with an NH2 group"),
       img(53, 35, (185, 290, 340, 365), "Nitrobenzene: a benzene ring with an NO2 group"),
       img(53, 35, (185, 365, 350, 435), "Benzenediazonium chloride: a benzene ring with an N2+ Cl- group")),
  ["B"],
  p("In Kjeldahl's method nitrogen is estimated in the form of <span>NH<sub>3</sub></span>. We can not use pyridine, nitro and diazo compound for this.",
    r"Aniline \(\xrightarrow[\Delta]{\text{Excess NaOH}}\) \(\mathrm{NH_3}\)"))

q(54, PHENOL,
  p(r"Phenol on treatment with \(\mathrm{CO_2}\) in the presence of NaOH followed by acidification produces compound X as the major product. X on treatment with \(\mathrm{(CH_3CO)_2O}\) in the presence of catalytic amount of \(\mathrm{H_2SO_4}\) produces :"),
  opts(img(54, 35, (185, 800, 385, 920), "Benzene ring with an acetoxy group (O-C(=O)CH3) and a CO2H group on adjacent carbons (ortho)"),
       img(54, 35, (185, 920, 335, 1090), "Benzene ring with an acetoxy group (O-C(=O)CH3) and a CO2H group on opposite carbons (para)"),
       img(54, 35, (185, 1090, 390, 1215), "Benzene ring with an OH group and, on the adjacent carbon, a C(=O)-O-C(=O)CH3 mixed anhydride group"),
       img(54, 35, (185, 1225, 355, 1405), "Benzene ring with two CO2H groups (meta to each other) and an acetoxy group O-C(=O)CH3 on the carbon between positions para to one of them")),
  ["A"],
  p(img(54, 36, (180, 215, 735, 555),
        "Phenol with NaOH and CO2 (Kolbe-Schmidt reaction) gives sodium salicylate (ONa and COONa on adjacent carbons); H+ gives salicylic acid; acetylation with (CH3CO)2O gives aspirin, the ortho acetoxy benzoic acid"),
    "Mechanism :",
    img(54, 36, (180, 595, 700, 1075),
        "Mechanism: phenoxide ion, as its keto resonance form, attacks CO2 through the ortho carbon, giving an intermediate that tautomerises to the salicylate ion; H+ gives salicylic acid, which is acetylated with (CH3CO)2O to give 2-acetoxybenzoic acid")))

at(36)

q(55, "Practical Chemistry",
  p("An alkali is titrated against an acid with methyl orange as indicator, which of the following is a correct combination ?"),
  opts("Base: Weak; Acid: Strong; End point: Colourless to pink",
       "Base: Strong; Acid: Strong; End point: Pinkish red to yellow",
       "Base: Weak; Acid: Strong; End point: Yellow to pinkish red",
       "Base: Strong; Acid: Strong; End point: Pink to colourless"),
  ["C"],
  p(img(55, 37, (185, 105, 545, 300),
        "A beaker containing the acid with methyl orange indicator; alkali is added from above. The colour change is labelled yellow to red")))

at(37)

q(56, AMINE,
  p(r"The predominant form of histamine present in human blood is (\(\mathrm{pK_a}\), Histidine = 6.0)"),
  opts(img(56, 37, (185, 395, 420, 500), "Histamine neutral: an imidazole ring (with NH and N) joined to a CH2CH2NH2 side chain"),
       img(56, 37, (185, 515, 420, 640), "Histamine with both the imidazole ring nitrogen protonated (N+H, positive charge) and the side-chain amine protonated as NH3+"),
       img(56, 37, (185, 650, 420, 775), "Histamine with the imidazole ring nitrogen protonated (N+H) and the side chain as neutral NH2"),
       img(56, 37, (185, 785, 420, 885), "Histamine with a neutral imidazole ring and the side-chain amine protonated as NH3+")),
  ["D"],
  p(img(56, 37, (180, 945, 670, 1050),
        "Histamine (imidazole ring with CH2CH2NH2 side chain) with H+ gives the form with the side chain protonated, CH2CH2NH3+, and the ring unchanged"),
    "Blood pH = 7.3",
    r"1<sup>st</sup> \(\mathrm{pK_a}\) of N = 9.9",
    r"2<sup>nd</sup> \(\mathrm{pK_a}\) of N = 5.88",
    "Histamine : It has three nitrogen",
    "In normal physiological condition it exist as monoprotonated and aliphatic nitrogen is most basic so it will be protonated."))

at(38)

q(57, PHENOL,
  p(r"Phenol reacts with methyl chloroformate in the presence of NaOH to form product A, A reacts with \(\mathrm{Br_2}\) to form product B. A and B are respectively :"),
  opts(img(57, 38, (185, 170, 645, 285), "A: methyl salicylate (benzene ring with OH and CO2CH3 on adjacent carbons). B: the same compound with Br on the ring para to the OH group"),
       img(57, 38, (185, 285, 600, 405), "A: phenyl methyl carbonate (benzene ring with O-C(=O)-OCH3). B: the same with Br at the meta position"),
       img(57, 38, (185, 405, 650, 495), "A: phenyl methyl carbonate (benzene ring with O-C(=O)-OCH3). B: the same with Br at the para position"),
       img(57, 38, (185, 495, 600, 610), "A: methyl salicylate (benzene ring with OH and CO2CH3 on adjacent carbons). B: the same with Br on the ring next to the OH group")),
  ["C"],
  p(img(57, 38, (180, 650, 895, 820),
        "Phenol with NaOH gives phenoxide; with methyl chloroformate Cl-C(=O)-OMe it gives phenyl methyl carbonate (A); with Br2 this gives the para bromo derivative (B)")))

q(58, AMINE,
  p("The increasing order of basicity of the following compounds is :",
    img(58, 38, (185, 895, 365, 1125),
        "Four compounds: (a) allylamine, CH2=CH-CH2-NH2; (b) an imine, CH3-CH2-CH=NH; (c) acetamidine, CH3-C(=NH)-NH2; (d) N-methylethylamine, CH3CH2-NH-CH3")),
  opts("(a) &lt; (b) &lt; (c) &lt; (d)", "(b) &lt; (a) &lt; (c) &lt; (d)", "(b) &lt; (a) &lt; (d) &lt; (c)", "(d) &lt; (b) &lt; (a) &lt; (c)"),
  ["C"],
  p(img(58, 39, (190, 110, 740, 572),
        "Protonation of each compound: (a) primary amine, sp3 nitrogen, gives the ammonium ion; (b) the sp2 imine nitrogen has more s character so is less basic; (c) the amidine gives the most stabilised cation by resonance between the two nitrogens; (d) secondary amine, sp3 nitrogen, gives the substituted ammonium ion"),
    "Basic strength: c &gt; d &gt; a &gt; b"))

at(39)

q(59, PHENOL,
  p("The major product formed in the following reaction is :",
    img(59, 39, (480, 665, 735, 745),
        "A benzene ring with two ortho substituents: a CH(CH3)-O-CH3 group (1-methoxyethyl) and an ethoxy group O-CH2CH3; arrow labelled HI, heat")),
  opts(img(59, 39, (185, 750, 375, 842), "Benzene ring with ortho CH(CH3)OH and OH groups"),
       img(59, 39, (185, 843, 375, 937), "Benzene ring with ortho CH(CH3)I and I groups"),
       img(59, 39, (185, 940, 375, 1032), "Benzene ring with ortho CH(CH3)OH and I groups"),
       img(59, 39, (185, 1042, 375, 1124), "Benzene ring with ortho CH(CH3)I and OH groups")),
  ["D"],
  p(img(59, 39, (180, 1215, 705, 1410),
        "Reaction with HI: SN1 reaction takes place at the benzylic carbon bearing the methoxy group, and SN2 takes place at the ethyl carbon of the ethoxy group. Products: 2-(1-iodoethyl)phenol, plus CH3OH and CH3-I")))

at(40)

q(60, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is :",
    img(60, 40, (495, 140, 725, 230),
        "A cyclohexane ring with two methyl groups on one carbon (gem-dimethyl) and a Br on the adjacent carbon drawn with a bold wedge; arrow labelled NaOMe / MeOH")),
  opts(img(60, 40, (185, 235, 350, 320), "Cyclohexane with gem-dimethyl carbon next to a carbon bearing OMe on a bold wedge"),
       img(60, 40, (185, 325, 290, 410), "3,3-Dimethylcyclohexene: gem-dimethyl carbon with a double bond between the two carbons on the side next to it"),
       img(60, 40, (185, 415, 305, 500), "1,2-Dimethylcyclohexene: ring double bond with a methyl group on each double-bond carbon"),
       img(60, 40, (185, 505, 350, 595), "Cyclohexane with gem-dimethyl carbon next to a carbon bearing OMe on a hashed wedge")),
  ["B"],
  p(img(60, 40, (180, 705, 550, 800),
        "Br on the carbon next to the gem-dimethyl carbon (alpha carbon, with the beta carbons marked) with NaOMe/MeOH gives 3,3-dimethylcyclohexene"),
    "Strong base sodium methoxide is used so E<sub>2</sub> elimination will occur and removal of Br and &beta;-H occur simultaneously (anti elimination).",
    img(60, 40, (180, 870, 550, 965),
        "Anti elimination: the quaternary carbon has no beta hydrogen; the Br (bold wedge) and the beta hydrogen on the other side carbon (hashed wedge) are removed together, giving 3,3-dimethylcyclohexene")))

paper.save()
