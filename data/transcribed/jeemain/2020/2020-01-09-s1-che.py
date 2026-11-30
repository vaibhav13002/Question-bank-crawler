"""9 Jan 2020 Shift 1, Chemistry (Q26-Q50), from Vedantu's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"

at(8)

q(26, "General Principles and Processes of Isolation of Elements",
  p(r"According to the following diagram, A reduces \(\mathrm{BO_2}\) when the temperature is :",
    img(26, 8, (140, 1140, 545, 1375),
        "Ellingham-type diagram: vertical axis marked -600, -800, -1000, -1200; horizontal axis temperature from 200 to 1600. The line for A + O2 -> AO2 is nearly flat and slowly rising; the line for B + O2 -> BO2 is flat at about -1200 up to about 1200, then rises steeply and crosses the A line at about 1400.")),
  opts(r"\(\lt 1200^\circ\mathrm{C}\)", r"\(\gt 1200^\circ\mathrm{C}\) but \(\lt 1400^\circ\mathrm{C}\)",
       r"\(\lt 1400^\circ\mathrm{C}\)", r"\(\gt 1400^\circ\mathrm{C}\)"),
  ["D"],
  p(r"\(\mathrm{A + BO_2 \longrightarrow B + AO_2}\)", r"\(\Delta G = -ve\)", r"Only above \(1400^\circ\mathrm{C}\)"))

at(9)

q(27, "Classification of Elements and Periodicity in Properties",
  p("The acidic, basic and amphoteric oxides, respectively, are :"),
  opts(r"\(\mathrm{Na_2O,\ SO_3,\ Al_2O_3}\)", r"\(\mathrm{N_2O_3,\ Li_2O,\ Al_2O_3}\)",
       r"\(\mathrm{Cl_2O,\ CaO,\ P_4O_{10}}\)", r"\(\mathrm{MgO,\ Cl_2O,\ Al_2O_3}\)"),
  ["B"],
  p("Alkali metal oxides are basic in nature. Non-metal oxides are acidic in nature",
    r"\(\mathrm{Al_2O_3}\) is amphoteric. Amphoteric oxides are those which can behave both as acid as well as base."))

q(28, "Chemical Bonding and Molecular Structure",
  p("If the magnetic moment of a dioxygen species is 1.73 B.M., it may be :"),
  opts(r"\(\mathrm{O_2^-}\) or \(\mathrm{O_2^+}\)", r"\(\mathrm{O_2}\) or \(\mathrm{O_2^+}\)",
       r"\(\mathrm{O_2}\) or \(\mathrm{O_2^-}\)", r"\(\mathrm{O_2,\ O_2^-}\) or \(\mathrm{O_2^+}\)"),
  ["A"],
  p("When a molecule has unpaired electron then it will show magnetic moment.",
    r"\(\mathrm{O_2 = \sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \sigma 2p_z^2\, \pi 2p_x^2 = \pi 2p_y^2\, \pi^* 2p_x^1 = \pi^* 2p_y^1}\)",
    r"\(\mathrm{O_2^- = \sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \sigma 2p_z^2\, \pi 2p_x^2 = \pi 2p_y^2\, \pi^* 2p_x^2 = \pi^* 2p_y^1}\)",
    r"\(\mathrm{O_2^+ = \sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \sigma 2p_z^2\, \pi 2p_x^2 = \pi 2p_y^2\, \pi^* 2p_x^1 = \pi^* 2p_y^0}\)"))

q(29, "Equilibrium",
  p(r"The \(\mathrm{K_{sp}}\) for the following dissociation is \(1.6 \times 10^{-5}\)",
    r"\(\mathrm{PbCl_2(s) \rightleftharpoons Pb^{2+}_{(aq)} + 2Cl^-_{(aq)}}\) Which of the following choices is correct for a mixture of 300 mL 0.134 M \(\mathrm{Pb(NO_3)_2}\) and 100 mL 0.4 M NaCl ?"),
  opts(r"\(\mathrm{Q = K_{sp}}\)", r"\(\mathrm{Q \gt K_{sp}}\)", "Not enough data provided", r"\(\mathrm{Q \lt K_{sp}}\)"),
  ["B"],
  p(r"\(Q = [\mathrm{Pb^{2+}}][\mathrm{Cl^-}]^2\)",
    r"\(= \dfrac{300 \times 0.134}{400} \times \left[\dfrac{100 \times 0.4}{400}\right]^2\)",
    r"\(= \dfrac{3 \times 0.134}{4} \times (0.1)^2\)",
    r"\(= 0.105 \times 10^{-2}\)", r"\(= 1.005 \times 10^{-3}\)",
    r"\(Q \gt K_{sp}\)"),
  note="The printed working shows the second factor as (-0.1)^2; the minus sign is a typing slip (the concentration is 0.1 M) and is not carried into the working here. The printed working gives 0.105 x 10^-2 and then 1.005 x 10^-3, which are not quite equal; the conclusion Q > Ksp is unaffected.")

q(30, "Thermodynamics",
  p(r"If enthalpy of atomisation for \(\mathrm{Br_2(l)}\) is x kJ/mol and bond enthalpy for \(\mathrm{Br_2}\) is y kJ/mol the relation between them :"),
  opts(r"is \(x = y\)", r"is \(x \lt y\)", "does not exist", r"is \(x \gt y\)"),
  ["D"],
  p(r"\(\mathrm{Br_2(l) \xrightarrow{\Delta H_{atomisation} = x\ kJ/mol} 2Br(g)}\)",
    r"\(\mathrm{Br_2(l) \xrightarrow{\Delta H_{vap}} Br_2(g) \xrightarrow{\text{Bond energy} = y\ kJ/mol} 2Br(g)}\)",
    r"\(\Delta H_{atomisation} = \Delta H_{vap} + \text{Bond energy}\)", r"Hence \(x \gt y\)"))

q(31, "Coordination Compounds",
  p(r"\(\mathrm{[Pd(F)(Cl)(Br)(I)]^{2-}}\) has n number of geometrical isomers. Then, the spin-only magnetic moment and crystal field stabilisation energy [CFSE] of \(\mathrm{[Fe(CN)_6]^{n-6}}\), respectively, are : [Note : Ignore the pairing energy]"),
  opts("5.92 BM and 0", r"0 BM and \(-2.4\ \Delta_0\)", r"1.73 BM and \(-2.0\ \Delta_0\)", r"2.84 BM and \(-1.6\ \Delta_0\)"),
  ["C"],
  p(r"Number of geometrical isomers in square planar \(\mathrm{[PdFClBr I]^{2-}}\) are = 3. Hence, n = 3",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\)",
    r"As cyanide ligand is strong ligand, it will result in pairing of electrons. \(\mathrm{Fe^{3+}} = 3d^5\), according to CFT configuration is \(t_{2g}^{2,2,1}\, e_g^{0,0}\)",
    r"\(\mu = \sqrt{n(n+2)} = 1.73\) B.M.",
    r"\(\mathrm{CFSE} = -0.4\Delta_0 \times n_{t_{2g}} + 0.6\Delta_0 \times n_{e_g}\)",
    r"\(= -0.4\,\Delta_0 \times 5 = -2.0\,\Delta_0\)"))

q(32, "Structure of Atom",
  p("The de Broglie wavelength of an electron in the 4th Bohr orbit is"),
  opts(r"\(4\pi a_0\)", r"\(2\pi a_0\)", r"\(6\pi a_0\)", r"\(8\pi a_0\)"),
  ["D"],
  p(r"\(2\pi r = n\lambda\)", r"\(2\pi \times \dfrac{n^2}{Z}a_0 = n\lambda\)", r"\(2\pi \times \dfrac{4^2}{1}a_0 = 4\lambda\)",
    r"\(\lambda = 8\pi a_0\)"))

at(10)

q(33, "Redox Reactions",
  p("The compound that cannot act both as oxidising and reducing agent is :"),
  opts(r"\(\mathrm{HNO_2}\)", r"\(\mathrm{H_3PO_4}\)", r"\(\mathrm{H_2SO_3}\)", r"\(\mathrm{H_2O_2}\)"),
  ["B"],
  p(r"In \(\mathrm{H_3PO_4}\) phosphorous is present in its maximum oxidation number, that is +5 state, hence it cannot act as reducing agent as it can't get oxidized further."))

q(34, "Classification of Elements and Periodicity in Properties",
  p("B has a smaller first ionization enthalpy than Be. Consider the following statements :",
    "(I) It is easier to remove 2p electron than 2s electron",
    "(II) 2p electron of B is more shielded from the nucleus by the inner core of electrons than the 2s electrons of Be",
    "(III) 2s electron has more penetration power than 2p electron",
    "(IV) atomic radius of B is more than Be (atomic number B = 5, Be = 4)",
    "The correct statement are :"),
  opts("(I), (III) and (IV)", "(II), (III) and (IV)", "(I), (II) and (IV)", "(I), (II) and (III)"),
  ["D"],
  p("Conceptual."))

q(35, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify (A) in the following reaction sequence:",
    img(35, 10, (130, 879, 830, 1056),
        "Compound A, which gives a positive iodoform test, reacts with (i) CH3MgBr, (ii) H+, H2O, (iii) conc. H2SO4 / heat to give B; B with O3/Zn, H2O gives a benzene ring bearing an ortho CHO group and a quaternary carbon carrying two CH3 groups and a C(=O)CH3 group")),
  opts(img(35, 10, (150, 1110, 320, 1220),
           "Phenyl ring attached to a carbon bearing a CH3 and double bonded to a carbon bearing a CH3 and a C(=O)CH3 group"),
       img(35, 10, (150, 1285, 310, 1390),
           "Phenyl ring attached to a carbon bearing a CH3 and double bonded to a CH that carries a C(=O)CH3 group"),
       img(35, 11, (150, 170, 330, 255),
           "Phenyl-CH=CH-C(=O)CH3 (benzalacetone)"),
       img(35, 11, (150, 320, 300, 400),
           "Phenyl ring attached to CH=, double bonded to a carbon bearing a CH3 and a C(=O)CH3 group")),
  ["D"],
  p(img(35, 31, (140, 600, 620, 860),
        "Option (d) with (1) CH3MgBr, (2) H3O+ gives a tertiary alcohol; H+, heat gives the indene-type ring-closed alkene; O3, Zn/H2O gives the ortho CHO compound bearing C(CH3)2-C(=O)CH3")))

at(11)

q(36, "Hydrocarbons",
  p("Which of these will produce the highest yield in Friedel Craft reaction ?"),
  opts(img(36, 11, (150, 540, 300, 650), "Benzamide: benzene ring with CONH2"),
       img(36, 11, (150, 690, 260, 815), "Aniline: benzene ring with NH2"),
       img(36, 11, (150, 885, 280, 965), "Phenol: benzene ring with OH"),
       img(36, 11, (150, 1020, 270, 1135), "Chlorobenzene: benzene ring with Cl")),
  ["D"],
  p("Aniline and phenol form complex with Lewis acid so most reactive among the given compounds for Friedel Craft reaction is chlorobenzene."))

q(37, "Hydrocarbons",
  p("The correct order of heat of combustion for following alkadienes is :",
    img(37, 11, (150, 1215, 750, 1295),
        "Three hexa-2,4-diene type skeletal structures: (A) both double bonds trans; (B) one trans and one cis double bond; (C) both double bonds cis")),
  opts(r"(B) \(\lt\) (C) \(\lt\) (A)", r"(C) \(\lt\) (B) \(\lt\) (A)", r"(A) \(\lt\) (B) \(\lt\) (C)", r"(A) \(\lt\) (C) \(\lt\) (B)"),
  ["C"],
  p("In isomers of hydrocarbon heat of combustion depends upon their stabilities. As the stability increases heat of combustion decreases.",
    "Stability order",
    img(37, 31, (140, 1085, 850, 1160),
        "Stability order: the all-trans diene is more stable than the cis-trans diene, which is more stable than the cis-cis diene")))

q(38, "The Solid State",
  p("'X' melts at low temperature and is a bad conductor of electricity in both liquid and solid state. X is :"),
  opts("Carbon tetrachloride", "Zinc sulphide", "Silicon carbide", "Mercury"),
  ["A"],
  p(r"\(\mathrm{CCl_4}\) \(\rightarrow\) Non-conductor in solid and liquid phase."))

at(12)

q(39, "Chemistry in Everyday Life",
  p("A chemist has 4 samples of artificial sweetener A, B, C and D. To identify these samples, he performed certain experiments and noted the following observations :",
    "(i) A and D both form blue-violet colour with ninhydrin.",
    r"(ii) Lassaigne extract of C gives positive \(\mathrm{AgNO_3}\) test and negative \(\mathrm{Fe_4[Fe(CN)_6]_3}\) test.",
    "(iii) Lassaigne extract of B and D gives positive sodium nitroprusside test.",
    "Based on these observations which option is correct ?"),
  opts("A : Alitame ; B : Saccharin ; C : Aspartame; D : Sucralose", "A : Aspartame; B : Alitame ; C : Saccharin ; D : Sucralose",
       "A : Aspartame; B : Saccharin ; C : Sucralose ; D : Alitame", "A : Saccharin ; B : Alitame ; C : Sucralose ; D : Aspartame"),
  ["C"],
  p(img(39, 32, (150, 150, 680, 790),
        "Structures: A, Aspartame (aspartic acid part joined to phenylalanine methyl ester part); B, Saccharine (benzene ring fused to a ring with CO, NH and SO2); C, Sucralose (a chlorinated disaccharide with Cl, CH2Cl groups); D, Alitame (aspartic acid joined to alanine and a tetramethylthietane ring)"),
    "(i) A &amp; D give positive test with ninhydrin because both have free carboxylic and amine groups.",
    r"(ii) C form precipitate with \(\mathrm{AgNO_3}\) in the lassaigne extract of the sugar because it has chlorine atoms.",
    "(iii) B &amp; D give positive test with sodium nitroprusside because both have sulphur atoms."))

q(40, "The d- and f-Block Elements",
  p("The electronic configurations of bivalent europium and trivalent cerium are : (atomic number : Xe = 54, Ce = 58, Eu = 63)"),
  opts(r"\(\mathrm{[Xe]\,4f^4}\) and \(\mathrm{[Xe]\,4f^9}\)", r"\(\mathrm{[Xe]\,4f^7}\) and \(\mathrm{[Xe]\,4f^1}\)",
       r"\(\mathrm{[Xe]\,4f^7\,6s^2}\) and \(\mathrm{[Xe]\,4f^2\,6s^2}\)", r"\(\mathrm{[Xe]\,4f^2}\) and \(\mathrm{[Xe]\,4f^7}\)"),
  ["B"],
  p(r"\(\mathrm{Eu^{2+} : [Xe]\,4f^7}\)", r"\(\mathrm{Ce^{3+} : [Xe]\,4f^1}\)"))

q(41, "Coordination Compounds",
  p(r"Complex X of composition of \(\mathrm{Cr(H_2O)_6Cl_n}\) has a spin only magnetic moment of 3.83 BM. It reacts with \(\mathrm{AgNO_3}\) and shows geometrical isomerism. The IUPAC nomenclature of X is :"),
  opts("Dichloridotetraaqua chromium(IV) chloride dehydrate", "Hexaaqua chromium(III)chloride",
       "Tetraaquadichlorido chromium(III) chloride dehydrate", "Tetraaquadichlorido chromium(IV) chloride dihydrate"),
  ["C"],
  p(r"\(\mathrm{Cr(H_2O)_6Cl_n}\), \((\mu_{complex})_{spin} = 3.83\) B.M.",
    r"From data of magnetic moment oxidation number of Cr should be +3. Hence complex is \(\mathrm{Cr(H_2O)_6Cl_3}\).",
    r"Complex shows geometrical isomerism therefore formula of complex is \(\mathrm{[Cr(H_2O)_4Cl_2]Cl.2H_2O}\).",
    "Its IUPAC name : Tetraaquadichloridochromium (III) chloride dihydrate"),
  note="Option (c) prints \"dehydrate\" where \"dihydrate\" is meant; kept as printed because option (d) also differs in the oxidation state.")

q(42, "Amines",
  p("The major product Z obtained in the following reaction scheme is",
    img(42, 12, (150, 1275, 690, 1395),
        "3-Bromoaniline (benzene ring with NH2 and Br meta to each other) reacts with NaNO2 + HCl at 273-278 K to give X, then Cu2Br2 gives Y, then HNO3 / H2SO4 gives Z")),
  opts(img(42, 13, (150, 165, 330, 290), "Benzene ring with NO2 at the top and Br at each of the two meta positions (1,3-dibromo-5-nitrobenzene)"),
       img(42, 13, (150, 370, 320, 505), "Benzene ring with Br, NO2 and Br on three adjacent carbons (1,3-dibromo-2-nitrobenzene)"),
       img(42, 13, (168, 560, 330, 668), "Benzene ring with NO2 at the top right, Br at the right below it, NO2 at the bottom and Br at the left (a dibromo-dinitrobenzene)"),
       img(42, 13, (150, 720, 280, 865), "Benzene ring with two adjacent Br atoms and an NO2 para to one of them (1,2-dibromo-4-nitrobenzene)")),
  ["D"],
  p(img(42, 32, (140, 1375, 920, 1500),
        "3-Bromoaniline, (1) NaNO2 + HCl gives 3-bromobenzenediazonium chloride, (2) Cu2Br2 gives 1,3-dibromobenzene, then (3) HNO3 / conc. H2SO4 gives 1,2-dibromo-4-nitrobenzene")))

at(13)

q(43, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product (Y) in the following reactions is :",
    img(43, 13, (140, 965, 900, 1065),
        "The alkyne H3C-CH(CH3)-C triple bond CH3 as printed (3-methylbut-1-yne, the terminal carbon is printed CH3 in error) reacts with HgSO4, H2SO4, H3O+ to give X; then (i) C2H5MgBr, H2O, (ii) conc. H2SO4 / heat gives Y")),
  opts(img(43, 13, (140, 1140, 430, 1275), "CH3-CH(CH3)-C(=CH2)-CH2-CH3"),
       img(43, 13, (140, 1370, 430, 1510), "CH3-C(CH3)=C(CH3)-CH2-CH3 (tetrasubstituted alkene)"),
       img(43, 14, (160, 240, 410, 380), "CH3-C(=CH2)-CH(CH3)-CH2-CH3"),
       img(43, 14, (150, 520, 460, 655), "CH3-CH(CH3)-C(CH3)=CH-CH3")),
  ["B"],
  p(img(43, 33, (140, 190, 1040, 310),
        "3-Methylbutan-2-one with (1) EtMgBr, (2) H3O+ gives the tertiary alcohol 2,3-dimethylpentan-3-ol; H+ / heat then gives the tetrasubstituted alkene CH3-C(CH3)=C(CH3)-CH2-CH3")))

at(14)

q(44, GOC,
  p("The increasing order of basicity for the following intermediates is (from weak to strong)",
    img(44, 14, (140, 820, 1000, 1015),
        "Five carbanions: (i) (CH3)3C minus, tertiary butyl carbanion; (ii) H2C=CH-CH2 minus, allyl carbanion; (iii) HC triple bond C minus, acetylide; (iv) CH3 minus, methyl carbanion; (v) CN minus, cyanide")),
  opts(r"(iii) \(\lt\) (iv) \(\lt\) (ii) \(\lt\) (i) \(\lt\) (v)", r"(iii) \(\lt\) (i) \(\lt\) (ii) \(\lt\) (iv) \(\lt\) (v)",
       r"(v) \(\lt\) (iii) \(\lt\) (ii) \(\lt\) (iv) \(\lt\) (i)", r"(v) \(\lt\) (i) \(\lt\) (iv) \(\lt\) (ii) \(\lt\) (iii)"),
  ["C"],
  p("Basicity is inversely proportional to electronegativity."))

q(45, "Chemical Kinetics",
  p(r"For following reactions",
    r"\(\mathrm{A \xrightarrow{700\,K} product}\)",
    r"\(\mathrm{A \xrightarrow[catalyst]{500\,K} product}\)",
    r"it was found that the \(\mathrm{E_a}\) is decreased by 30 kJ/mol in the presence of catalyst. If the rate remains unchanged, the activation energy for catalysed reaction is (Assume pre exponential factor is same):"),
  opts("105 kJ/mol", "195 kJ/mol", "135 kJ/mol", "75 kJ/mol"),
  ["D"],
  p(r"\(K_{cat} = K\)",
    r"\(Ae^{-\frac{Ea_1}{RT_1}} = Ae^{-\frac{Ea_2}{RT_2}}\)",
    r"\(\dfrac{Ea_1}{T_1} = \dfrac{Ea_2}{T_2}\), \(Ea_1 = Ea_2 - 30\)",
    r"\(\dfrac{Ea_2 - 30}{500} = \dfrac{Ea_2}{700}\)",
    r"\(5Ea_2 = 7Ea_2 - 210\)",
    r"\(Ea_2 = \dfrac{210}{2} = 105\) kJ/mole",
    "Activation energy of the catalysed reaction = 105 – 30 = 75 kJ/mole"))

at(15)

q(46, "Electrochemistry",
  p(r"108 g of silver (molar mass 108 g \(\mathrm{mol^{-1}}\)) is deposited at cathode from \(\mathrm{AgNO_3(aq)}\) solution by a certain quantity of electricity. The volume (in L) of oxygen gas produced at 273 K and 1 bar pressure from water by the same quantity of electricity is"),
  [], {"value": 5.66, "tolerance": 0.02},
  p(r"\((n_{Ag})_{deposit} = \dfrac{108}{108} = 1\) mole",
    r"\(\mathrm{Ag^+ + e^- \longrightarrow Ag}\)",
    "1F charge is required to deposit 1 mole of Ag",
    r"\(\mathrm{H_2O \longrightarrow \tfrac{1}{2}O_2 + 2H^+ + 2e^-}\)",
    r"2F charge deposit \(\longrightarrow \dfrac{1}{2}\) mole",
    r"1F charge will deposit \(\longrightarrow \dfrac{1}{4}\) mole",
    r"\(V_{O_2} = \dfrac{nRT}{P} = \dfrac{1}{4} \times \dfrac{0.08314 \times 273}{1}\)",
    r"\(V_{O_2} = 5.674\) L"),
  note="Vedantu's answer key gives 5.66 and its working gives 5.674 L; the accepted range here (5.64 to 5.68) covers both.")

q(47, "Solutions",
  p(r"How much amount of NaCl should be added to 600 g for water (\(\rho\) = 1.00 g/mL) to decrease the freezing point of water to \(-0.2^\circ\mathrm{C}\)? ____________. (The freezing point depression constant of water = 2 K kg \(\mathrm{mol^{-1}}\))"),
  [], {"value": 1.74, "tolerance": 0.02},
  p(r"\(\Delta T_f = 0.2^\circ\mathrm{C}\)", r"\(\Delta T_f = i k_f m\)",
    r"\(0.2 = 2 \times 2 \times \dfrac{w}{58.5} \times \dfrac{1000}{600}\)",
    r"\(w = \dfrac{0.2 \times 58.5 \times 600}{1000 \times 4}\)",
    r"\(= \dfrac{1.2 \times 58.5}{40}\)", "= 1.76 g"),
  note="Vedantu's answer key gives 1.74 while its working gives 1.76 g; the accepted range here (1.72 to 1.76) covers both.")

q(48, "Hydrogen",
  p(r"The hardness of a water sample containing \(10^{-3}\) M \(\mathrm{MgSO_4}\) expressed as \(\mathrm{CaCO_3}\) equivalents (in ppm) is ______________."),
  [], {"value": 100, "tolerance": 0},
  p(r"\(10^{-3}\) molar \(\mathrm{MgSO_4}\) = \(10^{-3}\) moles of \(\mathrm{MgSO_4}\) present in 1 L solution",
    r"\(n_{CaCO_3} = n_{MgSO_4}\)",
    r"\(\mathrm{ppm}_{(\text{in term of } CaCO_3)} = \dfrac{10^{-3} \times 100}{1000} \times 10^6\)",
    r"\(\mathrm{ppm}_{(\text{in term of } CaCO_3)} = 100\) ppm"))

q(49, "Some Basic Concepts of Chemistry",
  p("The mass percentage of nitrogen in histamine is ______________"),
  [], {"value": 37.8, "tolerance": 0.05},
  p("Structure of Histamine is",
    img(49, 34, (140, 670, 370, 755),
        "Histamine: an imidazole ring (five-membered ring with N and NH) bearing a CH2CH2NH2 side chain"),
    r"Molecular formula of Histamine is \(\mathrm{C_5H_9N_3}\)", "Molecular mass of Histamine is 111",
    r"Percentage nitrogen by mass in Histamine \(= \dfrac{42}{111} \times 100 = 37.84\%\)"),
  note="Vedantu's answer key gives 37.80 while its working gives 37.84%; the accepted range here (37.75 to 37.85) covers both.")

q(50, "Some Basic Concepts of Chemistry",
  p(r"The molarity of \(\mathrm{HNO_3}\) in a sample which has density 1.4 g/mL and mass percentage of 63% is ____________. (Molecular Weight of \(\mathrm{HNO_3}\) = 63)"),
  [], {"value": 14, "tolerance": 0},
  p(r"63% w/w \(\rightarrow \mathrm{HNO_3}\)", r"\(M = \dfrac{63 \times 1.4}{63 \times 100} \times 1000\) mole/L \(= 14\) mole/L"))

paper.save()
