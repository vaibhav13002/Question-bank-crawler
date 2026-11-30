"""12 Jan 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PB = "The p-Block Elements"
ENV = "Environmental Chemistry"
HC = "Hydrocarbons"
SOL = "Solutions"

at(19)

q(1, "Amines",
  p("The major product of the following reaction is &ndash;",
    img(1, 19, (180, 470, 650, 555),
        "Reaction scheme: a benzene ring with an acetate ester (CH3-C(=O)-O-) group and, meta to it, a three-carbon chain ending in NH2; reagents (i) NaNO2/H+, (ii) CrO3/H+, (iii) concentrated H2SO4, heat")),
  opts(img(1, 19, (180, 565, 420, 655), "Indan-1-one (benzene ring fused to a five-membered ring carrying C=O) with an OH group on the benzene ring"),
       img(1, 19, (695, 560, 985, 655), "Indan-1-one with an acetate ester (CH3-C(=O)-O-) group on the benzene ring"),
       img(1, 19, (180, 655, 420, 770), "Indan-1-one drawn with the C=O at the top, with an OH group on the benzene ring next to the ketone side"),
       img(1, 19, (695, 655, 935, 770), "Indan-1-one drawn with the C=O at the top, with an acetate ester group on the benzene ring next to the ketone side")),
  ["A"],
  p(img(1, 19, (180, 810, 860, 1142),
        "Reaction sequence: the amine with NaNO2/H+ gives the primary alcohol (CH2CH2CH2OH side chain, acetate ester kept); CrO3/H+ oxidises it to the carboxylic acid (CH2CH2COOH); H2SO4/heat closes the ring (intramolecular Friedel-Crafts acylation) to give hydroxy-indan-1-one, with OH on the benzene ring")))

q(2, "Alcohols, Phenols and Ethers",
  p("The major product in the following conversion is &ndash;",
    img(2, 19, (180, 1184, 620, 1235),
        "4-Methoxyphenyl-CH=CH-CH3 (anethole type, CH3O-C6H4-CH=CH-CH3) with HBr (excess) and heat gives ?")),
  opts(img(2, 19, (180, 1235, 480, 1316), "HO-C6H4-CH2-CH(Br)-CH3 (para-hydroxyphenyl, bromine on the middle carbon of the propyl chain)"),
       img(2, 19, (695, 1235, 1020, 1316), "CH3O-C6H4-CH2-CH(Br)-CH3"),
       img(2, 19, (180, 1320, 500, 1410), "CH3O-C6H4-CH(Br)-CH2-CH3 (bromine on the carbon attached to the ring)"),
       img(2, 19, (695, 1320, 1000, 1410), "HO-C6H4-CH(Br)-CH2-CH3")),
  ["D"],
  p(img(2, 20, (180, 135, 830, 390),
        "CH3O-C6H4-CH=CH-CH3 with HBr gives the stable benzylic carbocation CH3O-C6H4-CH(+)-CH2-CH3; Br(-) adds to give CH3O-C6H4-CH(Br)-CH2-CH3; then HBr (Zeisel's method, SN2) cleaves the methyl ether to give HO-C6H4-CH(Br)-CH2-CH3")))

at(20)

q(3, "Electrochemistry",
  p(r"\(\Lambda^\circ_m\) for NaCl, HCl and NaA are 126.4, 425.9 and 100.5 S cm\(^2\) mol\(^{-1}\), respectively. If the conductivity of 0.001 M HA is 5 \(\times\) 10\(^{-5}\) S cm\(^{-1}\), degree of dissociation of HA is -"),
  opts("0.50", "0.125", "0.25", "0.75"),
  ["B"],
  p(r"\(\Lambda^\circ_m(\mathrm{HA}) = \Lambda^\circ_m(\mathrm{HCl}) + \Lambda^\circ_m(\mathrm{NaA}) - \Lambda^\circ_m(\mathrm{NaCl})\)",
    r"\(= 425.9 + 100.5 - 126.4 = 400\ \mathrm{S\,cm^2\,mol^{-1}}\)",
    r"\(\Lambda_m = \dfrac{1000\,\kappa}{M} = \dfrac{1000 \times 5 \times 10^{-5}}{10^{-3}} = 50\ \mathrm{S\,cm^2\,mol^{-1}}\)",
    r"\(\alpha = \dfrac{\Lambda_m}{\Lambda^\circ_m} = \dfrac{50}{400} = 0.125\)"))

q(4, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is &ndash;",
    img(4, 20, (460, 955, 760, 1100),
        "A chiral carbon with CH3 on the left (wedge bond), CH2-CH3 up (dashed bond), Cl on the right (wedge bond) and COOCH2CH3 down (dashed bond), reacting with NaOEt and heat")),
  opts(img(4, 20, (180, 1105, 520, 1250), "The same chiral carbon with Cl replaced by OCH2CH3 (wedge bond), CH3 on the left (wedge), CH2CH3 up and COOCH2CH3 down (dashed)"),
       img(4, 20, (700, 1150, 890, 1230), "Alkene: CH3-C(CO2CH2CH3)=CH-CH3"),
       img(4, 20, (185, 1275, 545, 1415), "A chiral carbon with OCH2CH3 up (dashed), H3CH2C on the left (wedge), CO2CH2CH3 on the right (wedge) and CH3 down (dashed)"),
       img(4, 20, (700, 1295, 920, 1370), "Alkene: CH3CH2-C(CO2CH2CH3)=CH2")),
  ["B"],
  p("Elimination occurs due to the presence of a strong base and heating.",
    img(4, 21, (180, 170, 600, 365),
        "E2 elimination: the alkyl chloride with CH3, H-CH (a methyl group), Cl and C(=O)-O-C2H5 on one carbon, with EtO(-)/heat, gives the alkene CH3-C(CO2C2H5)=CH-CH3")))

at(21)

q(5, ENV,
  p("The compound that is NOT a common component of photochemical smog is"),
  opts(r"\(\mathrm{O_3}\)", r"\(\mathrm{H_3C-C(=O)-OONO_2}\)", r"\(\mathrm{CH_2=CHCHO}\)", r"\(\mathrm{CF_2Cl_2}\)"),
  ["D"],
  p(r"Photochemical smog contains \(\mathrm{O_3}\), peroxyacetyl nitrate and acrolein, but \(\mathrm{CF_2Cl_2}\) is not present."))

q(6, "Thermodynamics",
  p("The combination of plots which does not represent isothermal expansion of an ideal gas is &ndash;",
    img(6, 21, (280, 620, 940, 790),
        "Four plots: (A) P against 1/Vm, a straight line rising from the origin; (B) P against Vm, a straight line falling; (C) PVm against P, a horizontal line; (D) U against Vm, a straight line rising from a point on the U axis")),
  opts("A and D", "B and D", "B and C", "A and C"),
  ["B"],
  p(r"Isothermal expansion: \(PV_m = \text{constant } (K)\)", r"\(P = \dfrac{K}{V_m}\)",
    img(6, 21, (180, 940, 500, 1090),
        "Two plots: P against V, a falling curve (hyperbola); and U against Vm, a horizontal line")))

q(7, SOL,
  p(r"Molecules of benzoic acid (\(\mathrm{C_6H_5COOH}\)) dimerise in benzene. 'w' g of the acid dissolved in 30 g of benzene shows a depression in freezing point equal to 2 K. If the percentage association of the acid to form dimer in the solution is 80, then w is &ndash; (Its given that \(K_f = 5\ \mathrm{K\,kg\,mol^{-1}}\), Molar mass of benzoic acid = 122 g mol\(^{-1}\))"),
  opts("1.5 g", "1.8 g", "1.0 g", "2.4 g"),
  ["D"],
  p(r"\(i = 1 - 0.8 + 0.4 = 0.6\)", r"\(\Delta T_f = i K_f m\)",
    r"\(2 = 0.6 \times 5 \times \dfrac{W \times 1000}{122 \times 30}\)", r"\(W = 2.44\ \mathrm{g}\)"))

at(22)

q(8, PB,
  p("The element that does NOT show catenation is -"),
  opts("Ge", "Si", "Sn", "Pb"),
  ["D"],
  p("Catenation is not shown by Pb."))

q(9, ALD,
  p("The aldehydes which will not form Grignard product with one equivalent Grignard reagents are -",
    img(9, 22, (180, 314, 950, 500),
        "Four para-substituted benzaldehydes: (A) benzaldehyde, C6H5-CHO; (B) 4-HOOC-C6H4-CHO; (C) 4-H3CO-C6H4-CHO; (D) 4-HOH2C-C6H4-CHO")),
  opts("B and D", "C and D", "B, C and D", "B and C"),
  ["A"],
  p(img(9, 22, (180, 565, 640, 1040),
        "Only A (benzaldehyde) and C (4-methoxybenzaldehyde) require just one equivalent of Grignard reagent. B (4-formylbenzoic acid) and D (4-hydroxymethylbenzaldehyde) contain an acidic OH or COOH group, which consumes more equivalents of Grignard reagent before the Grignard product forms")))

q(10, "Structure of Atom",
  p(r"If the de Broglie wavelength of the electron in \(n^{th}\) Bohr orbit in a hydrogenic atom is equal to \(1.5\,\pi a_0\) (\(a_0\) is Bohr radius), then the value of \(n/z\) is -"),
  opts("0.75", "0.40", "1.50", "1.0"),
  ["A"],
  p(r"According to de Broglie's hypothesis, \(2\pi r = n\lambda\)",
    r"\(\Rightarrow 2\pi r = n \times 1.5\,\pi a_0\)",
    r"\(\Rightarrow 2\pi a_0 \dfrac{n^2}{z} = n \times 1.5\,\pi a_0\)",
    r"\(\Rightarrow \dfrac{n}{z} = 0.75\)"))

at(23)

q(11, "Thermodynamics",
  p("Given",
    r"(i) C(graphite) + \(\mathrm{O_2(g) \rightarrow CO_2(g)}\); \(\Delta_r H^\ominus = x\ \mathrm{kJ\,mol^{-1}}\)",
    r"(ii) C(graphite) + \(\frac{1}{2}\mathrm{O_2(g) \rightarrow CO_2(g)}\); \(\Delta_r H^\ominus = y\ \mathrm{kJ\,mol^{-1}}\)",
    r"(iii) CO(g) + \(\frac{1}{2}\mathrm{O_2(g) \rightarrow CO_2(g)}\); \(\Delta_r H^\ominus = z\ \mathrm{kJ\,mol^{-1}}\)",
    "Based on the above thermochemical equations, find out which one of the following algebraic relationships is correct ?"),
  opts(r"\(z = x + y\)", r"\(x = y + z\)", r"\(x = y - z\)", r"\(y = 2z - x\)"),
  ["B"],
  p(r"C(graphite) + \(\mathrm{O_2(g) \rightarrow CO_2(g)}\); \(\Delta H_f^\circ = x\) kJ/mole &hellip;. (i)",
    r"C(graphite) + \(\frac{1}{2}\mathrm{O_2(g) \rightarrow CO(g)}\); \(\Delta H_f^\circ = y\) kJ/mole &hellip;. (ii)",
    r"CO(g) + \(\frac{1}{2}\mathrm{O_2(g) \rightarrow CO_2(g)}\); \(\Delta H_f^\circ = z\) kJ/mole &hellip;. (iii)",
    "(i) = (ii) + (iii)", r"\(x = y + z\)",
    "But in the question, equation (ii) is wrong. Therefore, this question should be"),
  status="NEEDS_REVIEW",
  note="Equation (ii) is misprinted in the question: it shows the product as CO2, but it should be CO (the solution says so). With the printed data no option is correct. The answer key (option 2, x = y + z) is for the corrected equation. The printed solution ends with the incomplete sentence 'Therefore, this question should be' (probably 'bonus' or 'dropped').")

q(12, ENV,
  p("The upper stratosphere consisting of the ozone layer protects us from sun's radiation that falls in the wavelength region of -"),
  opts("200-315 nm", "400-550 nm", "0.8-1.5 nm", "600-750 nm"),
  ["A"],
  p("Upper stratosphere consists of the ozone layer which protects us from sun radiation (ultraviolet) which has the range 10 nm to 400 nm."))

q(13, "Chemical Kinetics",
  p(r"For a reaction consider the plot of \(\ell n\,k\) versus \(1/T\) given in the figure. If the rate constant of this reaction at 400 K is \(10^{-5}\ \mathrm{s^{-1}}\), then the rate constant at 500 K is &ndash;",
    img(13, 23, (440, 870, 740, 1013),
        "Graph of ln k (vertical axis) against 1/T (horizontal axis): a straight line falling to the right, labelled Slope = -4606 K")),
  opts(r"\(10^{-4}\ \mathrm{s^{-1}}\)", r"\(4 \times 10^{-4}\ \mathrm{s^{-1}}\)", r"\(10^{-6}\ \mathrm{s^{-1}}\)", r"\(2 \times 10^{-4}\ \mathrm{s^{-1}}\)"),
  ["A"],
  p(r"\(\ell n\,k = \ell n\,A - \dfrac{E_a}{RT}\)", r"\(\dfrac{E_a}{R} = 4606\)",
    r"\(\ell n\left(\dfrac{k_2}{k_1}\right) = \dfrac{E_a}{R}\left(\dfrac{1}{T_1} - \dfrac{1}{T_2}\right) \Rightarrow \ell n\dfrac{K_2}{10^{-5}} = 4606\left(\dfrac{1}{400} - \dfrac{1}{500}\right)\)",
    r"\(\ell n\dfrac{K_2}{10^{-5}} = 2.303\)", r"\(\dfrac{K_2}{10^{-5}} = 10\)", r"\(K_2 = 10^{-4}\ \mathrm{s^{-1}}\)"))

at(24)

q(14, SOL,
  p(r"8 g of NaOH is dissolved in 18 g of \(\mathrm{H_2O}\). Mole fraction of NaOH in solution and molality (in mol kg\(^{-1}\)) of the solution respectively are -"),
  opts("0.2, 11.11", "0.167, 22.20", "0.167, 11.11", "0.2, 22.20"),
  ["C"],
  p(r"\(X_{NaOH} = \dfrac{8/40}{\dfrac{8}{40} + \dfrac{18}{18}} = \dfrac{1/5}{\dfrac{1}{5} + 1} = \dfrac{1}{6} = 0.167\)",
    r"\(m = \dfrac{8/40}{18} \times 1000 = 11.11\)"))

q(15, ALD,
  p(r"The increasing order of the reactivity of the following with \(\mathrm{LiAlH_4}\) is",
    img(15, 24, (180, 570, 1000, 735),
        "Four acid derivatives: (A) propanamide, C2H5-C(=O)-NH2; (B) methyl propanoate, C2H5-C(=O)-OCH3; (C) propanoyl chloride, C2H5-C(=O)-Cl; (D) propanoic anhydride, C2H5-C(=O)-O-C(=O)-C2H5")),
  opts(r"A \(\lt\) B \(\lt\) C \(\lt\) D", r"B \(\lt\) A \(\lt\) C \(\lt\) D", r"B \(\lt\) A \(\lt\) D \(\lt\) C", r"A \(\lt\) B \(\lt\) D \(\lt\) C"),
  ["D"],
  p(r"Reactivity of acid derivatives towards \(\mathrm{LiAlH_4}\) is based upon nucleophilic substitution via the addition-elimination process [\(\mathrm{S_NAE}\)]. So it depends upon the leaving group ability (LGA), which is in the following order",
    r"\(\mathrm{Cl^\ominus} > \mathrm{CH_3COO^\ominus} > \mathrm{CH_3O^\ominus} > \mathrm{NH_2^\ominus}\)  (Cl&#8315; is the good leaving group, NH2&#8315; the poor one)",
    r"Order towards LAH: \(\mathrm{C_2H_5COCl} > (\mathrm{C_2H_5CO)_2O} > \mathrm{C_2H_5COOCH_3} > \mathrm{C_2H_5CONH_2}\)"))

q(16, "Equilibrium",
  p(r"If \(K_{sp}\) of \(\mathrm{Ag_2CO_3}\) is \(8 \times 10^{-12}\), the molar solubility of \(\mathrm{Ag_2CO_3}\) in 0.1 M \(\mathrm{AgNO_3}\) is -"),
  opts(r"\(8 \times 10^{-12}\) M", r"\(8 \times 10^{-10}\) M", r"\(8 \times 10^{-13}\) M", r"\(8 \times 10^{-11}\) M"),
  ["B"],
  p(r"\(\mathrm{Ag_2CO_3(s) \rightleftharpoons 2Ag^+(aq) + CO_3^{2-}}\), with concentrations \(2s_1 + 0.1\) and \(s_1\)",
    r"\(\mathrm{AgNO_3 \longrightarrow Ag^+(aq) + NO_3^-(aq)}\), giving \(\mathrm{Ag^+}\) = \(2s_1 + 0.1\) M and \(\mathrm{NO_3^-}\) = 0.1 M",
    r"\(s_1(2s_1 + 0.1)^2 = 8 \times 10^{-12}\)", r"\(2s_1 \ll 0.1\)",
    r"\(\therefore s_1(0.1)^2 = 8 \times 10^{-12}\)", r"\(\therefore s_1 = 8 \times 10^{-10}\)"))

at(25)

q(17, "States of Matter",
  p(r"An open vessel at \(27^\circ\)C is heated until two fifth of the air (assumed as an ideal gas) in it has escaped from the vessel. Assuming that the volume of the vessel remains constant, the temperature at which the vessel has been heated is -"),
  opts("750 K", r"500 \(^\circ\)C", r"750 \(^\circ\)C", "500 K"),
  ["D"],
  p(r"\(\dfrac{n_1}{n_2} = \dfrac{T_2}{T_1}\)", r"\(\dfrac{n_1}{\frac{3}{5}n_1} = \dfrac{T_2}{300}\)",
    r"\(T_2 = 300 \times \dfrac{5}{3} = 500\ \mathrm{K}\)"))

q(18, "Polymers",
  p("The two monomers for the synthesis of Nylon 6, 6 are"),
  opts(r"\(\mathrm{HOOC(CH_2)_6COOH,\ H_2N(CH_2)_4NH_2}\)", r"\(\mathrm{HOOC(CH_2)_4COOH,\ H_2N(CH_2)_6NH_2}\)",
       r"\(\mathrm{HOOC(CH_2)_4COOH,\ H_2N(CH_2)_4NH_2}\)", r"\(\mathrm{HOOC(CH_2)_6COOH,\ H_2N(CH_2)_6NH_2}\)"),
  ["B"],
  p("Nylon 6, 6 is a polyamide polymer which is obtained by condensation reaction between hexamethylenediamine and adipic acid.",
    img(18, 25, (180, 615, 620, 800),
        "n H2N-(CH2)6-NH2 + n HOOC-(CH2)4-COOH, losing n H2O, gives the polymer [-NH-(CH2)6-NH-C(=O)-(CH2)4-C(=O)-]n, Nylon-6,6")))

q(19, "Hydrogen",
  p(r"The volume strength of 1M \(\mathrm{H_2O_2}\) is (Molar mass of \(\mathrm{H_2O_2}\) = 34 g mol\(^{-1}\))"),
  opts("5.6", "22.4", "11.35", "16.8"),
  ["C"],
  p(r"Volume strength of \(\mathrm{H_2O_2}\) = molarity \(\times\) 11.2", r"\(= 1 \times 11.2\)", r"\(= 11.2\)", r"\(\approx 11.35\)"),
  note="The solution computes 11.2 and rounds it to the nearest option, 11.35 (option 3), which is the answer key.")

q(20, "Biomolecules",
  p("The correct structure of histidine in a strongly acidic solution (pH = 2) is -"),
  opts(img(20, 25, (180, 1061, 380, 1236), "Histidine with H3N(+)-CH-COO(-) and the imidazole ring carrying NH and N(+)-H"),
       img(20, 25, (700, 1061, 900, 1236), "Histidine with H3N(+)-CH-COOH and the imidazole ring carrying NH and N(+)-H"),
       img(20, 25, (180, 1238, 380, 1400), "Histidine with H3N(+)-CH-COO(-) and an imidazole ring carrying NH2(+) and N(+)"),
       img(20, 25, (700, 1238, 900, 1400), "Histidine with H3N(+)-CH-COOH and an imidazole ring carrying NH2(+) and N")),
  ["B"],
  p("In strongly acidic medium protonation occurs at two nitrogens.",
    img(20, 26, (180, 170, 660, 350),
        "H2N-CH(CH2-imidazole)-C(=O)-OH, with lone pairs shown on the amino nitrogen and the ring nitrogens, at pH = 2 gives H3N(+)-CH-C(=O)-OH with the imidazole ring protonated (both ring nitrogens bearing H, a positive charge in the ring)")))

at(26)

q(21, PB,
  p(r"The element that shows greater ability to form \(p\pi\)-\(p\pi\) multiple bonds, is -"),
  opts("Si", "Ge", "C", "Sn"),
  ["C"],
  p(r"Due to its small size, carbon shows a powerful \(p\pi\)-\(p\pi\) multiple bond."))

q(22, "General Principles and Processes of Isolation of Elements",
  p("The pair that does NOT require calcination is -"),
  opts(r"\(\mathrm{Fe_2O_3}\) and \(\mathrm{CaCO_3 \cdot MgCO_3}\)", r"\(\mathrm{ZnCO_3}\) and CaO",
       r"ZnO and \(\mathrm{Fe_2O_3 \cdot xH_2O}\)", "ZnO and MgO"),
  ["D"],
  p("Calcination means heating in the absence of (or in limited) air. It is not required if the ore is already an anhydrous oxide ore."))

q(23, PB,
  p("Chlorine on reaction with hot and concentrated sodium hydroxide give -"),
  opts(r"\(\mathrm{ClO_3^-}\) and \(\mathrm{ClO_2^-}\)", r"\(\mathrm{Cl^-}\) and \(\mathrm{ClO^-}\)",
       r"\(\mathrm{Cl^-}\) and \(\mathrm{ClO_2^-}\)", r"\(\mathrm{Cl^-}\) and \(\mathrm{ClO_3^-}\)"),
  ["D"],
  p(r"\(\mathrm{Cl_2 + NaOH \xrightarrow{\text{hot, conc.}} \overset{-1}{Na Cl} + Na\overset{+5}{Cl}O_3}\)"))

q(24, "Coordination Compounds",
  p("The magnetic moment of an octahedral homoleptic Mn(II) complex is 5.9 BM. The suitable ligand for this complex is -"),
  opts(r"\(\mathrm{CN^-}\)", "ethylenediamine", r"\(\mathrm{NCS^-}\)", "CO"),
  ["C"],
  p(img(24, 26, (180, 1270, 690, 1365),
        "Orbital diagram of Mn2+ = 3d5: five boxes of 3d each with one electron (all unpaired), then empty 4s, three empty 4p boxes and five empty 4d boxes, with the 4s, 4p and 4d orbitals marked as sp3d2 hybridised"),
    r"To have 5.92 BM magnetic moment, the ligand should be a weak ligand like \(\mathrm{SCN^\ominus}\)."))

at(27)

q(25, "Classification of Elements and Periodicity in Properties",
  p("The correct order of atomic radii is -"),
  opts("Ho &gt; N &gt; Eu &gt; Ce", "Ce &gt; Eu &gt; Ho &gt; N", "N &gt; Ce &gt; Eu &gt; Ho", "Eu &gt; Ce &gt; Ho &gt; N"),
  ["D"],
  p("The correct order of atomic radii: Europium (199 pm) &gt; Cerium (183 pm) &gt; Holmium (176 pm) &gt; Nitrogen (65 pm)"))

q(26, HC,
  p("The major product of the following reaction is &ndash;",
    img(26, 27, (440, 395, 760, 480),
        "CH3CH2CH(Br)-CH2(Br) (1,2-dibromobutane) with (i) KOH alc, (ii) NaNH2 in liq. NH3")),
  opts(r"\(\mathrm{CH_3CH_2C{\equiv}CH}\)", r"\(\mathrm{CH_3CH{=}C{=}CH_2}\)",
       r"\(\mathrm{CH_3CH_2CH(NH_2)CH_2NH_2}\)", r"\(\mathrm{CH_3CH{=}CHCH_2NH_2}\)"),
  ["A"],
  p("Reaction based upon cross elimination (double dehydrohalogenation).",
    img(26, 27, (180, 635, 660, 730),
        "CH3-CH2-CH(Br)-CH2(Br) (alpha-butylene dibromide) with (i) KOH alc, (ii) NaNH2 in liq. NH3 gives CH3-CH2-C(triple bond)CH (1-butyne)")))

q(27, "Surface Chemistry",
  p("Among the following the false statement is -"),
  opts("Lyophilic sol can be coagulated by adding an electrolyte",
       "Tyndall effect can be used to distinguish between a colloidal solution and a true solution",
       "It is possible to cause artificial rain by throwing electrified sand carrying charge opposite to the one on clouds from an aeroplane",
       "Latex is a colloidal solution of rubber particles which are positively charged"),
  ["D"],
  p("1, 2, 3 are true facts."))

q(28, "The s-Block Elements",
  p("The correct statement(s) among I to III with respect to potassium ions that are abundant within the cell fluid is /are",
    "I. They activate many enzymes", "II. They participate in the oxidation of glucose to produce ATP",
    "III. Along with sodium ions they are responsible for the transmission of nerve signals"),
  opts("III only", "I and II only", "I and III only", "I, II and III"),
  ["D"],
  p("Facts"))

at(28)

q(29, HC,
  p("The major product of the following reaction is &ndash;",
    img(29, 28, (480, 140, 730, 245),
        "A bicyclic ring system (cyclohexane fused to cyclopentane) with a isopropenyl group (C(CH3)=CH2) and H on the five-membered ring carbon, reacting with HCl")),
  opts(img(29, 28, (180, 250, 400, 385), "A decalin-type fused ring system with C(CH3)2 in the ring (gem-dimethyl) next to a CH(Cl) carbon"),
       img(29, 28, (695, 265, 910, 390), "A decalin-type fused ring system with a quaternary carbon carrying CH2Cl and CH3, and an H on the neighbouring carbon"),
       img(29, 28, (180, 390, 430, 495), "The hydrindane (fused cyclohexane-cyclopentane) ring system with a C(CH3)2Cl group on the five-membered ring carbon, and H"),
       img(29, 28, (695, 390, 950, 495), "The hydrindane ring system with a CH(CH3)-CH2Cl group on the five-membered ring carbon, and H")),
  ["C"],
  p(img(29, 28, (180, 535, 670, 760),
        "The alkene C(CH3)=CH2 on the bicyclic ring with H+/HCl gives the tertiary carbocation C(+)(CH3)2 on the ring (3 degree, stable carbocation); Cl(-) adds fast to give the tertiary chloride C(CH3)2Cl"),
    "Reaction according to Markovnikoff's rule."))

q(30, ALD,
  p("The major product of the following reaction is &ndash;",
    img(30, 28, (545, 845, 670, 940), "Cyclopent-2-en-1-one (a five-membered ring with C=O and a C=C double bond) with NaBH4 in EtOH")),
  opts(img(30, 28, (180, 955, 290, 1050), "Cyclopent-2-en-1-ol (five-membered ring with OH and a C=C double bond)"),
       img(30, 28, (470, 945, 580, 1060), "Cyclopentane ring with OH on one carbon and OEt on the carbon across the ring"),
       img(30, 28, (700, 955, 790, 1050), "Cyclopentanone"),
       img(30, 28, (930, 955, 1030, 1050), "Cyclopentanol")),
  ["A"],
  p(r"\(\mathrm{NaBH_4}\) does not reduce the C=C bond.",
    img(30, 28, (180, 1125, 400, 1220),
        "Cyclopent-2-en-1-one with NaBH4/EtOH gives cyclopent-2-en-1-ol")))

paper.save()
