"""2017 (offline) Code A, 2 Apr 2017, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-offline-che")
q, img, at = paper.q, paper.img, paper.at

at(18)

q(31, "Thermodynamics",
  p(r"Given",
    r"\(\mathrm{C_{(graphite)} + O_2(g) \longrightarrow CO_2(g)}\); \(\Delta_rH^\circ = -393.5\ \text{kJ mol}^{-1}\)",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(l)}\); \(\Delta_rH^\circ = -285.8\ \text{kJ mol}^{-1}\)",
    r"\(\mathrm{CO_2(g) + 2H_2O(l) \longrightarrow CH_4(g) + 2O_2(g)}\); \(\Delta_rH^\circ = +890.3\ \text{kJ mol}^{-1}\)",
    r"Based on the above thermochemical equations, the value of \(\Delta_rH^\circ\) at 298 K for the reaction \(\mathrm{C_{(graphite)} + 2H_2(g) \longrightarrow CH_4(g)}\) will be :"),
  opts(r"\(-74.8\ \text{kJ mol}^{-1}\)", r"\(-144.0\ \text{kJ mol}^{-1}\)", r"\(+74.8\ \text{kJ mol}^{-1}\)", r"\(+144.0\ \text{kJ mol}^{-1}\)"),
  ["A"],
  p(r"\(\mathrm{C_{(graphite)} + O_2(g) \longrightarrow CO_2(g)}\); \(\Delta_rH^\circ = -393.5\ \text{kJ}\) .... (i)",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(l)}\); \(\Delta_rH^\circ = -285.8\ \text{kJ}\) .... (ii)",
    r"\(\mathrm{CO_2(g) + 2H_2O(l) \longrightarrow CH_4(g) + 2O_2(g)}\); \(\Delta_rH^\circ = +890.3\) ..... (iii)",
    r"\(\mathrm{C_{(graphite)} + 2H_2(g) \longrightarrow CH_4(g)}\); \(\Delta_rH^\circ = ?\) .... (iv)",
    r"eq. (iv) = eq. (i) + 2 × eq. (ii) + eq. (iii)",
    r"\(= -393.5 + 2(-285.8) + 890.3\)",
    r"\(= -74.8\ \text{kJ/mol}\)"))

q(32, "Some Basic Concepts of Chemistry",
  p(r"1 gram of a carbonate (\(\mathrm{M_2CO_3}\)) on treatment with excess HCl produces 0.01186 mole of \(\mathrm{CO_2}\). The molar mass of \(\mathrm{M_2CO_3}\) in \(\text{g mol}^{-1}\) is -"),
  opts("118.6", "11.86", "1186", "84.3"),
  ["D"],
  p(r"\(\mathrm{M_2CO_3 + HCl \longrightarrow CO_2}\) (1 gm of \(\mathrm{M_2CO_3}\); 0.01186 mol of \(\mathrm{CO_2}\))",
    "POAC on carbon",
    r"\(\frac{1}{x} = \frac{0.01186}{1} \Rightarrow x = 84.3\)"))

q(33, "Thermodynamics",
  p(r"\(\Delta U\) is equal to -"),
  opts("Adiabatic work", "Isothermal work", "Isochoric work", "Isobaric work"),
  ["A"],
  p("FLOT (According to first law of thermodynamics)",
    r"\(\Delta E = q + w\)",
    r"If \(q = 0\), \(\Delta E = w\) \(\therefore\) adiabatic process"))

at(19)

q(34, "Surface Chemistry",
  p("The Tyndall effect is observed only when following conditions are satisfied -",
    "(a) The diameter of the dispersed particles is much smaller than the wavelength of the light used",
    "(b) The diameter of the dispersed particle is not much smaller than the wavelength of the light used",
    "(c) The refractive indices of the dispersed phase and dispersion medium are almost similar in magnitude",
    "(d) The refractive indices of the dispersed phase and dispersion medium differ greatly in magnitude."),
  opts("(a) and (c)", "(b) and (c)", "(a) and (d)", "(b) and (d)"),
  ["D"],
  p("Facts"))

q(35, "The Solid State",
  p(r"A metal crystallises in the face centred cubic structure. if the edge length of its unit cell is 'a', the closest approach between two atoms in metallic crystal will be :"),
  opts(r"\(\sqrt{2}a\)", r"\(\frac{a}{\sqrt{2}}\)", r"\(2a\)", r"\(2\sqrt{2}a\)"),
  ["B"],
  p(r"\(\therefore\) nearest distance \(= \frac{a}{\sqrt{2}}\)",
    img(35, 19, (500, 1150, 720, 1380),
        "Face centred cubic unit cell with atoms at the corners and face centres; the distance a over root 2 between a corner atom and the adjacent face-centre atom is marked")))

at(20)

q(36, "Electrochemistry",
  p("Given",
    r"\(E^\circ_{\mathrm{Cl_2/Cl^-}} = 1.36\ \text{V}\), \(E^\circ_{\mathrm{Cr^{3+}/Cr}} = -0.74\ \text{V}\)",
    r"\(E^\circ_{\mathrm{Cr_2O_7^{2-}/Cr^{3+}}} = 1.33\ \text{V}\), \(E^\circ_{\mathrm{MnO_4^-/Mn^{2+}}} = 1.51\ \text{V}\),",
    "Among the following, the strongest reducing agent is -"),
  opts(r"\(\mathrm{Cr^{3+}}\)", r"\(\mathrm{Cl^-}\)", r"\(\mathrm{Cr}\)", r"\(\mathrm{Mn^{2+}}\)"),
  ["C"],
  p("Less is the SRP, more is the reducing power &amp; strongest is the reducing agent."))

q(37, "Solutions",
  p(r"The freezing point of benzene decreases by \(0.45^\circ\text{C}\) when 0.2 g of acetic acid is added to 20 g of benzene. If acetic acid associates to form a dimer in benzene, percentage association of acetic acid in benzene will be",
    r"(\(K_f\) for benzene \(= 5.12\ \text{K kg mol}^{-1}\))"),
  opts("74.6%", "94.6%", "64.6%", "80.4%"),
  ["B"],
  p(r"\(\Delta T_f = i \times K_f \times m\)",
    r"\(0.45 = \frac{i \times 5.12 \times 0.2 \times 1000}{60 \times 20}\)",
    r"\(i = 0.527\)",
    r"\(\beta = \frac{1 - i}{1 - 1/n} = \frac{1 - 0.527}{1 - 1/2} = 0.946\) or 94.6 %"))

q(38, "Structure of Atom",
  p(r"The radius of the second Bohr orbit for hydrogen atom is -",
    r"(Planck's Const. \(h = 6.6262 \times 10^{-34}\ \text{Js}\); mass of electron \(= 9.1091 \times 10^{-31}\ \text{kg}\); charge of electron \(e = 1.60210 \times 10^{-19}\ \text{C}\); permittivity of vaccum \(\epsilon_0 = 8.854185 \times 10^{-12}\ \text{kg}^{-1}\text{m}^{-3}\text{A}^2\))"),
  opts(r"0.529 Å", r"2.12 Å", r"1.65 Å", r"7.76 Å"),
  ["B"],
  p(r"\(r = 0.529 \times \frac{n^2}{z}\ \text{Å}\)",
    r"\(= 0.529 \times \frac{(2)^2}{1} = 2.116\ \text{Å} \cong 2.12\ \text{Å}\)"))

at(21)

q(39, "Chemical Kinetics",
  p(r"Two reactions, \(R_1\) and \(R_2\) have identical pre-exponential factors. Activation energy of \(R_1\) exceeds that of \(R_2\) by \(10\ \text{kJ mol}^{-1}\). If \(k_1\) and \(k_2\) are rate constants for reactions \(R_1\) and \(R_2\) respectively at 300 K, then \(\ln(k_2/k_1)\) is equal to. (\(R = 8.314\ \text{J mol}^{-1}\text{K}^{-1}\))."),
  opts("6", "4", "8", "12"),
  ["B"],
  p(r"For \(R_1\): \(A\), \(E_a + 10\), \(k_1\); for \(R_2\): \(A\), \(E_a\), \(k_2\)",
    r"\(k_1 = A\,e^{-(E_a + 10)/RT}\)",
    r"\(k_2 = A\,e^{-E_a/RT}\)",
    r"\(\frac{k_2}{k_1} = e^{(-E_a + E_a + 10)/RT}\)",
    r"\(\frac{k_2}{k_1} = e^{10/RT} = e^{10 \times 10^3/8.314 \times 300}\)",
    r"\(= e^{10000/2494.2} = e^4\)",
    r"\(\ln\frac{k_2}{k_1} = 4\)"))

q(40, "Equilibrium",
  p(r"\(\mathrm{pK_a}\) of a weak acid (HA) and \(\mathrm{pK_b}\) of a weak base (BOH) are 3.2 and 3.4, respectively. The pH of their salt (AB) solution is-"),
  opts("7.0", "1.0", "7.2", "6.9"),
  ["D"],
  p(r"\(\mathrm{pH} = \frac{1}{2}\mathrm{pK_w} + \frac{1}{2}\mathrm{pK_a} - \frac{1}{2}\mathrm{pK_b}\)",
    r"\(= \frac{1}{2} \times 14 + \frac{1}{2} \times 3.2 - \frac{1}{2} \times 3.4\)",
    r"\(= 7 + 1.6 - 1.7\)",
    r"\(= 6.9\)"))

q(41, "The s-Block Elements",
  p("Both lithium and magnesium display several similar properties due to the diagonal relationship; however, the one which is incorrect, is :"),
  opts("Both form nitrides",
       r"Nitrates of both Li and Mg yield \(\mathrm{NO_2}\) and \(\mathrm{O_2}\) on heating",
       "Both form basic carbonates",
       "Both form soluble bicarbonates"),
  ["C"],
  p(r"It is the best possible option but, it should be bonus because \(\mathrm{Li_2CO_3}\) is less basic and \(\mathrm{MgCO_3}\) is basic",
    r"Magnesium forms a basic carbonate, \(\mathrm{MgCO_3 \cdot Mg(OH)_2}\), while lithium forms only the simple carbonate \(\mathrm{Li_2CO_3}\); the other three statements hold for both, so (3) is the incorrect one."),
  key="Verified on review (Career Point key: option 3)",
  note="Career Point gives option 3 but calls it only the best possible option. Statement (3) is genuinely the incorrect one: Mg forms a basic carbonate (MgCO3.Mg(OH)2) while Li forms only Li2CO3; both form nitrides, both nitrates give NO2 and O2, and both bicarbonates exist in solution. A line saying so was added to the solution.")

at(22)

q(42, "Chemical Bonding and Molecular Structure",
  p("Which of the following species is not paramagnetic ?"),
  opts(r"\(\mathrm{O_2}\)", r"\(\mathrm{B_2}\)", "NO", "CO"),
  ["D"],
  p("CO is diamagnetic because all electrons are paired in it."))

q(43, "Redox Reactions",
  p("Which of the following reactions is an example of a redox reaction ?"),
  opts(r"\(\mathrm{XeF_6 + H_2O \rightarrow XeOF_4 + 2HF}\)",
       r"\(\mathrm{XeF_6 + 2H_2O \rightarrow XeO_2F_2 + 4HF}\)",
       r"\(\mathrm{XeF_4 + O_2F_2 \rightarrow XeF_6 + O_2}\)",
       r"\(\mathrm{XeF_2 + PF_5 \rightarrow [XeF]^+ PF_6^-}\)"),
  ["C"],
  p(r"\(\overset{+4}{\mathrm{XeF_4}} + \overset{+1}{\mathrm{O_2F_2}} \rightarrow \overset{+6}{\mathrm{XeF_6}} + \overset{0}{\mathrm{O_2}}\)",
    "This reaction is a redox reaction"))

q(44, "Environmental Chemistry",
  p("A water sample has ppm level concentration of following anions",
    r"\(\mathrm{F^-} = 10\) ; \(\mathrm{SO_4^{2-}} = 100\) ; \(\mathrm{NO_3^-} = 50\)",
    "The anion / anions that make / makes the water sample unsuitable for drinking is / are"),
  opts(r"Only \(\mathrm{F^-}\)", r"Only \(\mathrm{SO_4^{2-}}\)", r"Only \(\mathrm{NO_3^-}\)", r"Both \(\mathrm{SO_4^{2-}}\) and \(\mathrm{NO_3^-}\)"),
  ["A"],
  p(r"\(\mathrm{F^-}\) ion concentration above 2 ppm causes brown mottling of teeth"))

q(45, "Classification of Elements and Periodicity in Properties",
  p("The group having isoelectronic species is"),
  opts(r"\(\mathrm{O^{2-}, F^-, Na, Mg^{2+}}\)", r"\(\mathrm{O^-, F^-, Na^+, Mg^{2+}}\)",
       r"\(\mathrm{O^{2-}, F^-, Na^+, Mg^{2+}}\)", r"\(\mathrm{O^-, F^-, Na, Mg^+}\)"),
  ["C"],
  p(r"\(\mathrm{O^{2-}, F^-, Na^+, Mg^{2+}}\) are isoelectronic species. They all have \(10e^-\)"))

q(46, "The p-Block Elements",
  p("The products obtained when chlorine gas reacts with cold and dilute aqueous NaOH are"),
  opts(r"\(\mathrm{Cl^-}\) and \(\mathrm{ClO^-}\)", r"\(\mathrm{Cl^-}\) and \(\mathrm{ClO_2^-}\)",
       r"\(\mathrm{ClO^-}\) and \(\mathrm{ClO_3^-}\)", r"\(\mathrm{ClO_3^-}\) and \(\mathrm{ClO_4^-}\)"),
  ["A"],
  p(r"\(\mathrm{Cl_2 + NaOH_{(cold/dilute)} \rightarrow NaCl + NaOCl + H_2O}\)"))

at(23)

q(47, "The d- and f-Block Elements",
  p("In the following reactions, ZnO is respectively acting as a / an",
    r"(a) \(\mathrm{ZnO + Na_2O \rightarrow Na_2ZnO_2}\)",
    r"(b) \(\mathrm{ZnO + CO_2 \rightarrow ZnCO_3}\)"),
  opts("acid and acid", "acid and base", "base and acid", "base and base"),
  ["B"],
  p(r"\(\mathrm{ZnO + Na_2O \rightarrow Na_2ZnO_2}\)", "acid",
    r"\(\mathrm{ZnO + CO_2 \rightarrow ZnCO_3}\)", "Base",
    "ZnO is an amphoteric oxide"))

q(48, "The p-Block Elements",
  p(r"Sodium salt of an organic acid 'X' produces effervescence with conc. \(\mathrm{H_2SO_4}\). 'X' reacts with the acidified aqueous \(\mathrm{CaCl_2}\) solution to give a white precipitate which decolourises acidic solution of \(\mathrm{KMnO_4}\). 'X' is -"),
  opts(r"\(\mathrm{CH_3COONa}\)", r"\(\mathrm{Na_2C_2O_4}\)", r"\(\mathrm{C_6H_5COONa}\)", r"\(\mathrm{HCOONa}\)"),
  ["B"],
  p(r"[X] \(\mathrm{Na_2C_2O_4}\) (Oxalate-ion) \(\xrightarrow{\text{Conc. } \mathrm{H_2SO_4}}\) \(\mathrm{Na_2CO_3 + H_2C_2O_4}\) \(\rightarrow\) \(\mathrm{CO_2}\uparrow\) (Effervesce)",
    r"[X] \(\xrightarrow{\mathrm{CaCl_2}}\) \(\mathrm{CaC_2O_4}\downarrow + 2\mathrm{NaCl}\) (White ppt)",
    r"\(\underset{\text{Pink Colour}}{\mathrm{KMnO_4}} + \underset{\text{Oxalate ion}}{\mathrm{C_2O_4^{2-}}} \xrightarrow{H^+} \mathrm{CO_2}\uparrow + \underset{\text{Colourless}}{\mathrm{Mn^{2+}}}\)"))

q(49, "Hydrogen",
  p(r"The most abundant elements by mass in the body of a healthy human adult are : Oxygen (61.4%), Carbon (22.9 %), Hydrogen (10.0%) and Nitrogen (2.6%). The weight which a 75kg person would gain if all \(^1\mathrm{H}\) atoms are replaced by \(^2\mathrm{H}\) atoms is"),
  opts("7.5 kg", "10 kg", "15 kg", "37.5 kg"),
  ["A"],
  p(r"Weight of \(^1_1\mathrm{H}\) in person \(= 75 \times \frac{10}{100} = 7.5\ \text{kg}\)",
    r"Now if \(_1\mathrm{H}^1\) is replaced by \(_1\mathrm{H}^2\)",
    "Than person will gain weight by = 7.5 kg"))

at(24)

q(50, "Coordination Compounds",
  p(r"On treatment of 100 mL of 0.1 M solution of \(\mathrm{CoCl_3.6H_2O}\) with excess \(\mathrm{AgNO_3}\); \(1.2 \times 10^{22}\) ions are precipitated. The complex is :"),
  opts(r"\(\mathrm{[Co(H_2O)_6]Cl_3}\)", r"\(\mathrm{[Co(H_2O)_5Cl]Cl_2.H_2O}\)",
       r"\(\mathrm{[Co(H_2O)_4Cl_2]Cl.2H_2O}\)", r"\(\mathrm{[Co(H_2O)_3Cl_3].3H_2O}\)"),
  ["B"],
  p(r"\(\mathrm{CoCl_3.6H_2O + AgNO_3\ (excess) \longrightarrow AgCl}\)",
    r"100 ml, 0.1 M: no. of moles = 0.01 mol; \(1.2 \times 10^{22}\) ion",
    r"\(\frac{1.2 \times 10^{22}}{6 \times 10^{23}} = 0.02\) mol",
    r"\(\because\) 0.01 mol of \(\mathrm{CoCl_3.6H_2O}\) produce 0.02 mol of AgCl",
    r"\(\therefore\) 1 mol of \(\mathrm{CoCl_3.6H_2O}\) produce 2 mol of AgCl",
    r"\(\therefore\) Correct complex is \(\mathrm{[Co(H_2O)_5Cl]Cl_2.H_2O}\)"))

q(51, "Amines",
  p("Which of the following compounds will form significant amount of meta product during mono-nitration reaction?"),
  opts(img(51, 24, (214, 580, 305, 715), "Benzene ring with an NH2 group"),
       img(51, 24, (468, 580, 605, 715), "Benzene ring with an NHCOCH3 group"),
       img(51, 24, (728, 580, 820, 715), "Benzene ring with an OH group"),
       img(51, 24, (962, 580, 1085, 715), "Benzene ring with an OCOCH3 group")),
  ["A"],
  p(img(51, 24, (180, 825, 880, 1035),
        "Aniline with HNO3 gives three products: meta-nitroaniline (47%), ortho-nitroaniline (2%) and para-nitroaniline (51%)"),
    "In aniline protonation of NH<sub>2</sub> Group make it deactivating and meta directing. So meta product is significant."))

q(52, "Haloalkanes and Haloarenes",
  p("Which of the following, upon treatment with tert-BuONa followed by addition of bromine water, fails to decolourize the colour of bromine?"),
  opts(img(52, 24, (215, 1185, 430, 1295), "Phenyl ether: a benzene ring bonded through O to CH(Br)CH3"),
       img(52, 24, (725, 1160, 930, 1295), "A cyclohexyl ketone: cyclohexane ring bonded to C(=O)CH(Br)CH3"),
       img(52, 24, (215, 1300, 385, 1405), "A cyclohexyl ether: cyclohexane ring bonded through O to CH2Br"),
       img(52, 24, (725, 1300, 965, 1405), "A benzene ring bonded to CH2CH(Br)C6H5")),
  ["C"],
  p(img(52, 25, (180, 205, 1010, 440),
        "Cyclohexyl bromomethyl ether with tert-butoxide (a non nucleophilic base): elimination is not possible, and substitution gives cyclohexyl O CH2 O C(CH3)3, which does not give the unsaturation test"),
    "Elimination reaction not possible. It do not give unsaturation test"))

at(25)

q(53, "Polymers",
  p("The formation of which of the following polymers involves hydrolysis reaction?"),
  opts("Nylon 6, 6", "Terylene", "Nylon 6", "Bakelite"),
  ["C"],
  p("Nylon-6 is formed by monomer which is obtain by hydrolysis of CAPROLACTAM",
    img(53, 25, (190, 715, 950, 885),
        "Caprolactam (ring with NH and C=O) with H2O and heat gives amino caproic acid, NH2-(CH2)5-COOH, which on polymerisation gives Nylon-6, the repeating unit -[NH-(CH2)5-CO]n-")))

q(54, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following molecules is least resonance stabilized?"),
  opts(img(54, 25, (215, 970, 315, 1055), "Pyridine"),
       img(54, 25, (463, 955, 605, 1085), "4,4-Dimethylcyclohexa-2,5-dienone (ring with C=O and a gem-dimethyl carbon opposite it)"),
       img(54, 25, (725, 970, 815, 1060), "Benzene"),
       img(54, 25, (962, 985, 1035, 1080), "Furan")),
  ["B"],
  p(img(54, 25, (180, 1235, 870, 1370),
        "Pyridine: aromatic. The dienone: non aromatic. Benzene: aromatic. Furan: aromatic"),
    "2 is least stable as other are aromatic and 2 is non aromatic"))

at(26)

q(55, "Haloalkanes and Haloarenes",
  p(r"The increasing order of the reactivity of the following halides for the \(\mathrm{S_N1}\) reaction is :",
    r"(I) \(\mathrm{CH_3CH(Cl)CH_2CH_3}\) &nbsp; (II) \(\mathrm{CH_3CH_2CH_2Cl}\) &nbsp; (III) \(p\)-\(\mathrm{H_3CO{-}C_6H_4{-}CH_2Cl}\)"),
  opts(r"(I) \(\lt\) (III) \(\lt\) (II)", r"(II) \(\lt\) (III) \(\lt\) (I)", r"(III) \(\lt\) (II) \(\lt\) (I)", r"(II) \(\lt\) (I) \(\lt\) (III)"),
  ["D"],
  p(r"Rate of \(\mathrm{S_N1}\) reaction \(\propto\) stability of carbocation",
    r"(I) \(\mathrm{CH_3CH(Cl)CH_2CH_3} \longrightarrow \mathrm{CH_3{-}\overset{\oplus}{C}H{-}CH_2{-}CH_3 + Cl^\ominus}\) (2° carbocation)",
    r"(II) \(\mathrm{CH_3{-}CH_2{-}CH_2{-}Cl} \longrightarrow \mathrm{CH_3{-}CH_2{-}\overset{\oplus}{C}H_2}\) (1° carbocation)",
    r"(III) \(\mathrm{CH_3O{-}C_6H_4{-}CH_2{-}Cl} \longrightarrow \mathrm{CH_3O{-}C_6H_4{-}\overset{\oplus}{C}H_2}\) (resonance stabilized)",
    r"Order of \(\mathrm{S_N1}\) = II \(\lt\) I \(\lt\) III"))

q(56, "Haloalkanes and Haloarenes",
  p("The major product obtained in the following reaction is :",
    img(56, 26, (420, 828, 800, 990),
        "The (+) enantiomer of 1-bromo-1,2-diphenylethane: a carbon bearing Br on a wedge, H on a hashed bond, a C6H5 group and a CH2C6H5 chain, treated with tBuOK and heat")),
  opts(r"(+)\(\mathrm{C_6H_5CH(O^tBu)CH_2C_6H_5}\)", r"(\(-\))\(\mathrm{C_6H_5CH(O^tBu)CH_2C_6H_5}\)",
       r"(\(\pm\))\(\mathrm{C_6H_5CH(O^tBu)CH_2C_6H_5}\)", r"\(\mathrm{C_6H_5CH{=}CHC_6H_5}\)"),
  ["D"],
  p(img(56, 26, (180, 1225, 860, 1365),
        "1-Bromo-1,2-diphenylethane with tBuOK and heat gives C6H5-CH=CH-C6H5"),
    r"It is example of \(\mathrm{E_2}\) elimination as t butoxide is stronger base and heating is also used."))

at(27)

q(57, "Biomolecules",
  p("Which of the following compounds will behave as a reducing sugar in an aqueous KOH solution?"),
  opts(img(57, 27, (215, 150, 445, 295), "Furanose ring with HOH2C and CH2OH substituents, an OCH3 and an HO group on the anomeric carbon and an OH on the ring"),
       img(57, 27, (730, 145, 960, 295), "Pyranose ring with HOH2C, a CH2OCH3 group and OH groups on the ring"),
       img(57, 27, (214, 305, 445, 445), "Furanose ring with HOH2C and CH2OH substituents, an OCOCH3 and an HO group on the anomeric carbon and an OH on the ring"),
       img(57, 27, (725, 305, 945, 445), "Furanose ring with HOH2C and CH2OH substituents, two HO groups on the anomeric carbon and an OH on the ring")),
  ["C"],
  p(img(57, 27, (180, 615, 800, 760),
        "The acetate ester of the furanose (OCOCH3 on the anomeric carbon) with aqueous KOH undergoes hydrolysis to the free hemiacetal with OH on the anomeric carbon"),
    "It is hemiacetal that is why it can behave as reducing sugar."))

q(58, "Hydrocarbons",
  p("3-Methyl-pent-2-ene on reaction with HBr in presence of peroxide forms an addition product. The number of possible stereoisomers for the product is :"),
  opts("Two", "Four", "Six", "Zero"),
  ["B"],
  p(r"\(\mathrm{H_3C{-}CH_2{-}\overset{CH_3}{\overset{|}{C}}{=}CH{-}CH_3} \xrightarrow[\text{Peroxide}]{\mathrm{HBr}} \mathrm{CH_3{-}CH_2{-}\overset{CH_3}{\overset{|}{C^*H}}{-}\overset{Br}{\overset{|}{C^*H}}{-}CH_3}\) (Major Product)",
    "Two new chiral center are formed so total 4 stereoisomer",
    "This HBr/Peroxide gives antimarkownikov product as major product"))

at(28)

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct sequence of reagents for the following conversion will be :",
    img(59, 28, (470, 135, 760, 320),
        "4-Formylcyclohexanone, a ring with C=O and CHO at opposite positions, is converted to a cyclohexane ring with OH and CH3 on one carbon and a C(OH)(CH3)2 group at the opposite carbon")),
  opts(r"\(\mathrm{CH_3MgBr,\ [Ag(NH_3)_2]^+OH^-,\ H^+/CH_3OH}\)",
       r"\(\mathrm{[Ag(NH_3)_2]^+OH^-,\ CH_3MgBr,\ H^+/CH_3OH}\)",
       r"\(\mathrm{[Ag(NH_3)_2]^+OH^-,\ H^+/CH_3OH,\ CH_3MgBr}\)",
       r"\(\mathrm{CH_3MgBr,\ H^+/CH_3OH,\ [Ag(NH_3)_2]^+OH^-}\)"),
  ["C"],
  p(img(59, 28, (180, 405, 990, 615),
        "4-Formylcyclohexanone with Tollens reagent (oxidises the aldehyde to a carboxylate), then H+/CH3OH (gives the methyl ester), then CH3MgBr, giving the diol with C(OH)CH3 on the ring and C(OH)(CH3)2 at the 4-position")))

q(60, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product obtained in the following reaction is :",
    img(60, 28, (480, 675, 740, 865),
        "A bicyclic lactone: a five-membered lactone (O and C=O) fused to a cyclopentene ring that carries a COOH group, treated with DIBAL-H")),
  opts(img(60, 28, (215, 860, 445, 975), "Cyclopentene ring with a CH2CHO chain and a COOH group on the double bond carbons"),
       img(60, 28, (725, 860, 945, 975), "Cyclopentene ring with a CH2CHO chain and a CHO group on the double bond carbons"),
       img(60, 28, (215, 975, 445, 1120), "Cyclopentene ring with an OH, a CH2CHO chain and a COOH group"),
       img(60, 28, (725, 975, 945, 1120), "Cyclopentene ring with an OH, a CH2CHO chain and a CHO group")),
  ["D"],
  p(img(60, 28, (180, 1150, 730, 1355),
        "The bicyclic lactone acid with DIBAL-H gives the cyclopentene with OH, a CH2CHO chain and a CHO group"),
    "DiBAL-H is selective reducing agent which reduce carboxylic acid and it's derivative up to aldehyde only [further reduction not possible]"))

paper.save()
