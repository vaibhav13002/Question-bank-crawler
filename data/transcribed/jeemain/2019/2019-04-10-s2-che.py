"""10 Apr 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
HC = "Hydrocarbons"
AMINE = "Amines"
PB = "The p-Block Elements"
METAL = "General Principles and Processes of Isolation of Elements"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
SURF = "Surface Chemistry"
BIO = "Biomolecules"
DF = "The d- and f-Block Elements"
STATES = "States of Matter"
COORD = "Coordination Compounds"
KIN = "Chemical Kinetics"
SBLOCK = "The s-Block Elements"
HAL = "Haloalkanes and Haloarenes"
POLY = "Polymers"
ATOM = "Structure of Atom"
PERIOD = "Classification of Elements and Periodicity in Properties"
EQ = "Equilibrium"
SOLN = "Solutions"
THERMO = "Thermodynamics"
BASIC = "Some Basic Concepts of Chemistry"
HYD = "Hydrogen"
ELEC = "Electrochemistry"
ENV = "Environmental Chemistry"

at(13)

q(1, HC,
  p("The major product obtained in the given reaction is :",
    img(1, 13, (180, 445, 680, 530),
        r"Reaction: 3-methylphenyl ether of 3-chlorobutanol, that is CH3 on the ring meta to O-CH2-CH2-CH(Cl)-CH3, heated with AlCl3 gives Product")),
  opts(img(1, 13, (212, 525, 580, 600),
           "Methyl-substituted benzene ring (CH3 meta to the ether) bearing O-CH2-CH=CH-CH3"),
       img(1, 13, (212, 600, 365, 730),
           "Chromane (benzene ring fused to a six-membered ring containing O) with a CH3 on the carbon next to the ring junction on the carbon side and another CH3 on the benzene ring"),
       img(1, 13, (212, 725, 580, 805),
           "Methyl-substituted benzene ring (CH3 meta to the ether) bearing O-CH2-CH2-CH=CH2"),
       img(1, 13, (212, 800, 400, 925),
           "Chromane (benzene ring fused to a six-membered ring containing O) with CH3 on the benzene ring para to the ring oxygen and CH3 on the ring carbon 4 (the carbon attached to the benzene ring)")),
  ["D"],
  p("It is equivalent to a Friedel-Craft alkylation reaction (intramolecular).",
    img(1, 13, (180, 975, 970, 1250),
        "Reaction scheme: the chloro ether with AlCl3/AlCl4- loses Cl- to give a secondary carbocation on the side chain; the benzene ring attacks the carbocation (curved arrows) to give the chromane with CH3 on the benzene ring and CH3 at carbon 4")))

q(2, AMINE,
  p(r"Which of the following is not a correct method of the preparation of benzylamine from cyanobenzene ?"),
  opts(r"(i) \(\mathrm{SnCl_2 + HCl(gas)}\) (ii) \(\mathrm{NaBH_4}\)",
       r"\(\mathrm{H_2/Ni}\)",
       r"(i) \(\mathrm{LiAlH_4}\) (ii) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{HCl/H_2O}\) (ii) \(\mathrm{NaBH_4}\)"),
  ["D"],
  p(img(2, 14, (180, 165, 620, 290),
        "Scheme: cyanobenzene with Sn/HCl gives benzaldehyde, which with NaBH4 gives benzyl alcohol (C6H5CH2OH)")))

at(14)

q(3, PB,
  p("The noble gas that does not occur in the atmosphere is :"),
  opts("Ne", "He", "Kr", "Rn"),
  ["D"],
  p("Radon is not naturally occurring in the atmosphere, because radon is produced by the radioactive decay of radium-226."))

q(4, METAL,
  p("The correct statement is :"),
  opts("zincite is a carbonate ore.",
       "Sodium cyanide cannot be used in the metallurgy of silver.",
       "aniline is a froth stabilizer.",
       "zone refining process is used for the refining of titanium."),
  ["C"],
  p("Aniline is a froth stabiliser."))

q(5, ALD,
  p(r"Compound \(\mathrm{A(C_9H_{10}O)}\) shows positive iodoform test. Oxidation of A with \(\mathrm{KMnO_4/KOH}\) gives acid \(\mathrm{B(C_8H_6O_4)}\). Anhydride of B is used for the preparation of phenolphthalein. Compound A is:"),
  opts(img(5, 14, (215, 785, 420, 905),
           "Acetophenone with a CH3 group para to the acetyl group on the benzene ring (4-methylacetophenone)"),
       img(5, 14, (643, 770, 790, 905),
           "Acetophenone with a CH3 group meta to the acetyl group on the benzene ring (3-methylacetophenone)"),
       img(5, 14, (215, 895, 420, 1025),
           "Benzene ring with CH2-CHO and CH3 on adjacent (ortho) carbons (2-methylphenylacetaldehyde)"),
       img(5, 14, (647, 895, 810, 1025),
           "Benzene ring with an acetyl group (C(=O)CH3) and a CH3 group (printed as CH2) on adjacent (ortho) carbons (2-methylacetophenone)")),
  ["D"],
  p(img(5, 14, (180, 1085, 660, 1375),
        "Scheme: 2-methylacetophenone with KMnO4/KOH gives phthalic acid (two COOH groups on adjacent carbons); on heating with loss of H2O it gives phthalic anhydride")))

at(15)

q(6, SURF,
  p("The correct option among the following is :"),
  opts("Addition of alum to water makes it unfit for drinking.",
       "Colloidal medicines are more effective because they have small surface area.",
       "Colloidal particles in lyophobic sols can be precipitated by electrophoresis.",
       "Brownian motion in colloidal solution is faster if the viscosity of the solution is very high."),
  ["C"],
  p("fact."))

q(7, BIO,
  p("Number of stereo centers present in linear and cyclic structures of glucose are respectively :"),
  opts(r"4 &amp; 4", r"4 &amp; 5", r"5 &amp; 4", r"5 &amp; 5"),
  ["B"],
  p(img(7, 15, (180, 385, 780, 650),
        "Open-chain glucose in Fischer projection (CHO at top, then four carbons with H/OH on alternate sides, CH2OH at bottom) with the four stereocentres marked by asterisks, and the cyclic (pyranose) form with five carbons marked by asterisks")))

q(8, DF,
  p("The highest possible oxidation states of uranium and plutonium, respectively are :"),
  opts("4 and 6", "6 and 4", "7 and 6", "6 and 7"),
  ["D"],
  p("The highest oxidation state of uranium is +6 whereas that of plutonium is +7."))

q(9, GOC,
  p(r"In chromatography, which of the following statements is incorrect for \(\mathrm{R_f}\)?"),
  opts(r"\(\mathrm{R_f}\) value depends on the type of chromatography.",
       r"Higher \(\mathrm{R_f}\) value means higher adsorption.",
       r"\(\mathrm{R_f}\) value is dependent on the mobile phase.",
       r"The value of \(\mathrm{R_f}\) can not be more than one."),
  ["B"],
  p(r"Low polarity compounds are weakly adsorbed and have greater \(\mathrm{R_f}\) value."))

q(10, STATES,
  p(r"Points I, II and III in the following plot respectively correspond to (\(\mathrm{V_{mp}}\) : most probable velocity)",
    img(10, 15, (440, 992, 800, 1310),
        "Plot of distribution function f(v) against speed v with three bell-shaped curves peaking at I, II and III from left to right (dashed lines drop from the peaks to the axis); the curve peaking at I is tall and narrow, the one at III is lowest and broadest")),
  opts(r"\(\mathrm{V_{mp}}\) of \(\mathrm{O_2}\) (400 K); \(\mathrm{V_{mp}}\) of \(\mathrm{N_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{H_2}\) (300 K)",
       r"\(\mathrm{V_{mp}}\) of \(\mathrm{N_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{H_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{O_2}\) (400 K)",
       r"\(\mathrm{V_{mp}}\) of \(\mathrm{H_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{N_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{O_2}\) (400 K)",
       r"\(\mathrm{V_{mp}}\) of \(\mathrm{N_2}\) (300 K); \(\mathrm{V_{mp}}\) of \(\mathrm{O_2}\) (400 K); \(\mathrm{V_{mp}}\) of \(\mathrm{H_2}\) (300 K)"),
  ["D"],
  p(r"\(\mathrm{V_{mp} = \sqrt{\dfrac{2RT}{m}}}\)",
    r"\(\mathrm{V_{mp}} \propto \dfrac{1}{\sqrt{m}}\)",
    r"\(\mathrm{O_2,\ N_2,\ H_2}\) : m decreases, so \(\mathrm{V_{mp}}\) increases",
    r"\(\mathrm{V_{mp}}\) of \(\mathrm{O_2} = \sqrt{\dfrac{2 \times R \times 400}{32}}\)",
    r"\(\mathrm{V_{mp}}\) of \(\mathrm{N_2} = \sqrt{\dfrac{2 \times R \times 300}{28}}\)",
    r"\(\mathrm{V_{mp}}\) of \(\mathrm{H_2} = \sqrt{\dfrac{2 \times R \times 300}{2}}\)",
    r"\(\mathrm{V_{mp}}\) of \(\mathrm{O_2} \lt \mathrm{V_{mp}}\) of \(\mathrm{N_2} \lt \mathrm{V_{mp}}\) of \(\mathrm{H_2}\)  (labelled I, II, III)"),
  note="The solution's closing line lists O2 < N2 < H2 as I, II, III, but its own values (400/32 = 12.5 is larger than 300/28 = 10.7) give N2 < O2 < H2, which is the printed answer, option 4.")

at(16)

q(11, COORD,
  p("The incorrect statement is :"),
  opts(r"the color of \(\mathrm{[CoCl(NH_3)_5]^{2+}}\) is violet as it absorbs the yellow light.",
       r"the gemstone, ruby, has \(\mathrm{Cr^{3+}}\) ions occupying the octahedral sites of beryl.",
       r"the spin-only magnetic moment of \(\mathrm{[Ni(NH_3)_4(H_2O)_2]^{2+}}\) is 2.83 BM.",
       r"the spin-only magnetic moments of \(\mathrm{[Fe(H_2O)_6]^{2+}}\) and \(\mathrm{[Cr(H_2O)_6]^{2+}}\) are nearly similar."),
  ["B"],
  p(r"Ruby is aluminium oxide (corundum, \(\mathrm{Al_2O_3}\)) in which some \(\mathrm{Al^{3+}}\) ions in octahedral sites are replaced by \(\mathrm{Cr^{3+}}\) ions; \(\mathrm{Cr^{3+}}\) in beryl is emerald. So statement (2) is incorrect.",
    r"Statement (4) is correct: \(\mathrm{Fe^{2+}}\) (\(d^6\)) and \(\mathrm{Cr^{2+}}\) (\(d^4\)) are both high spin with water, each with 4 unpaired electrons (about 4.90 BM)."),
  key="Verified on review (Career Point key: option 2)",
  note="The printed solution claimed option 4 is incorrect, contradicting its own key. Ruby is Cr3+ in corundum (Al2O3), not beryl, so (2) is the incorrect statement, while both aqua ions in (4) have 4 unpaired electrons; the solution was replaced with this reasoning.")

q(12, PB,
  p(r"The number of pentagons in \(\mathrm{C_{60}}\) and trigons (triangles) in white phosphorus, respectively, are :"),
  opts("12 and 3", "20 and 3", "20 and 4", "12 and 4"),
  ["D"],
  p(r"Because there are 12 pentagons in \(\mathrm{C_{60}}\) and 4 triangles in white phosphorus.",
    img(12, 16, (180, 1050, 330, 1210),
        "Structure of the P4 molecule drawn as a square-like diamond of four P atoms with one diagonal bond")))

q(13, KIN,
  p(r"For the reaction of \(\mathrm{H_2}\) with \(\mathrm{I_2}\), the rate constant is \(2.5 \times 10^{-4}\ \mathrm{dm^3\ mol^{-1}\ s^{-1}}\) at 327°C and \(1.0\ \mathrm{dm^3\ mol^{-1}\ s^{-1}}\) at 527°C. The activation energy for the reaction, in \(\mathrm{kJ\ mole^{-1}}\) is : (R = 8.314 \(\mathrm{JK^{-1}\ mol^{-1}}\))"),
  opts("59", "166", "72", "150"),
  ["B"],
  p(r"\(\log\dfrac{k_2}{k_1} = \dfrac{E_a}{2.303R}\left(\dfrac{1}{T_1} - \dfrac{1}{T_2}\right)\)",
    r"\(\log\dfrac{1}{2.5 \times 10^{-4}} = \dfrac{E_a}{2.3 \times 8.314}\left(\dfrac{1}{600} - \dfrac{1}{800}\right)\)",
    r"\(\log_{10} 4 \times 10^{3} = \dfrac{E_a}{2.3 \times 8.3}\left(\dfrac{1}{2400}\right)\)",
    r"\(\dfrac{3.6 \times 2.3 \times 8.3 \times 2400}{1000}\ \mathrm{kJ/mol} = E_a\)",
    r"164.93"))

at(17)

q(14, SBLOCK,
  p("A hydrated solid X on heating initially gives a monohydrated compound Y. Y upon heating above 373 leads to an anhydrous white powder Z. X and Z, respectively, are:"),
  opts("Baking soda and dead burnt plaster.", "Washing soda and soda ash",
       "Washing soda and dead burnt plaster.", "Baking soda and soda ash."),
  ["B"],
  p(r"\(\mathrm{Na_2CO_3.10H_2O \xrightarrow[T \lt 373K]{\Delta} Na_2CO_3.H_2O \xrightarrow[T \gt 373K]{\Delta} Na_2CO_3}\)",
    r"(X) \(\mathrm{Na_2CO_3.10H_2O}\) (Y) \(\mathrm{Na_2CO_3.H_2O}\) (Z) \(\mathrm{Na_2CO_3}\)",
    "X = washing soda", "Z = soda ash"))

q(15, HAL,
  p("The major product 'Y' in the following reactions is :",
    img(15, 17, (180, 790, 545, 915),
        "Skeletal structure of 2-chloro-3,4-dimethylpentane-type secondary alkyl chloride (a chain with Cl on one carbon and two methyl branches) with EtONa/heat giving X, then HBr giving Y")),
  opts(img(15, 17, (215, 905, 425, 1060),
           "Skeletal structure of an alcohol: HO on a secondary carbon of a branched chain (2,3-dimethylbutan-type chain with OH)"),
       img(15, 17, (647, 905, 785, 1052),
           "Skeletal structure of a tertiary bromide: Br on a carbon bearing two methyl groups and an ethyl group"),
       img(15, 17, (215, 1045, 415, 1255),
           "Skeletal structure of a secondary bromide: Br on a carbon of a branched chain, the same carbon skeleton as the starting chloride"),
       img(15, 17, (647, 1052, 840, 1255),
           "Skeletal structure of a primary bromide: Br at the end of a chain with a terminal isopropyl group")),
  ["B"],
  p(img(15, 17, (180, 1300, 765, 1415),
        "Scheme: the secondary alkyl chloride with EtONa/heat gives the alkene (trisubstituted, with a CH=C(CH3)2 unit); the alkene with HBr gives the tertiary bromide, Br on the carbon bearing two methyls and an ethyl group")))

at(18)

q(16, POLY,
  p("The correct match between Item-I and Item-II is :",
    r"Item-I : (a) High density polythene; (b) Polyacrylonitrile; (c) Novolac; (d) Nylon 6",
    r"Item-II : (I) Peroxide catalyst; (II) Condensation at high temperature &amp; pressure; (III) Ziegler-Natta Catalyst; (IV) Acid or base catalyst"),
  opts(r"(a) \(\rightarrow\) (IV), (b) \(\rightarrow\) (II), (c) \(\rightarrow\) (I), (d) \(\rightarrow\) (III)",
       r"(a) \(\rightarrow\) (III), (b) \(\rightarrow\) (I), (c) \(\rightarrow\) (IV), (d) \(\rightarrow\) (II)",
       r"(a) \(\rightarrow\) (II), (b) \(\rightarrow\) (IV), (c) \(\rightarrow\) (I), (d) \(\rightarrow\) (III)",
       r"(a) \(\rightarrow\) (III), (b) \(\rightarrow\) (I), (c) \(\rightarrow\) (II), (d) \(\rightarrow\) (IV)"),
  ["B"],
  p("Nylon-6 is a condensation polymer of caprolactam at higher temperature and pressure. Novolac is obtained by acid or base catalysed polymerization of phenol and formaldehyde. High-density polythene is obtained by using Ziegler-Natta catalyst. Polyacrylonitrile is obtained from acrylonitrile using a peroxide catalyst."))

q(17, ATOM,
  p("The ratio of the shortest wavelength of two spectral series of hydrogen spectrum is found to be about 9. The spectral series are :"),
  opts("Paschen and Pfund", "Balmer and Brackett", "Lyman and Paschen", "Brackett and Pfund"),
  ["C"],
  p("Ratio of shortest wavelength of two spectral series: shortest wavelength means maximum energy.",
    r"\(\dfrac{(\Delta E_{\mathrm{Lyman}})_{\max}}{(\Delta E_{\mathrm{Paschen}})_{\max}} = \dfrac{13.6 \times 2^2\left(\dfrac{1}{1} - \dfrac{1}{\infty}\right)}{13.6 \times 2^2\left(\dfrac{1}{9} - \dfrac{1}{\infty}\right)}\)",
    r"\(\dfrac{(\Delta E_{\mathrm{Lyman}})_{\max}}{(\Delta E_{\mathrm{Paschen}})_{\max}} = \dfrac{9}{1}\)"),
  note="In the printed working the Lyman term is written as 1/2 - 1/infinity; it should be 1/1 - 1/infinity (n = 1) to give the ratio 9/1, so it is typed as 1/1.")

q(18, PERIOD,
  p("The correct order of the first ionization enthalpies is :"),
  opts(r"\(\mathrm{Ti \lt Mn \lt Zn \lt Ni}\)", r"\(\mathrm{Zn \lt Ni \lt Mn \lt Ti}\)",
       r"\(\mathrm{Mn \lt Ti \lt Zn \lt Ni}\)", r"\(\mathrm{Ti \lt Mn \lt Ni \lt Zn}\)"),
  ["D"],
  p(r"From theory we know that \(\mathrm{Zn \gt Ni \gt Mn \gt Ti}\)"))

q(19, EQ,
  p(r"For the reaction, \(\mathrm{2SO_2(g) + O_2(g) = 2SO_3(g)}\), \(\Delta H = -57.2\ \mathrm{kJ\ mol^{-1}}\) and \(K_C = 1.7 \times 10^{16}\)",
    "Which of the following statement is incorrect ?"),
  opts("The equilibrium will shift in forward direction as the pressure increase.",
       "The addition of inert gas at constant volume will be not affect the equilibrium constant.",
       "The equilibrium constant is large suggestive of reaction going to completion and so no catalyst is required.",
       "The equilibrium constant decreases as the temperature increase."),
  ["C"],
  p(r"\(\mathrm{2SO_2 + O_2 \overset{V_2O_5}{\rightleftharpoons} 2SO_{3(g)}}\) (\(\mathrm{V_2O_5}\) is the catalyst used)"))

at(19)

q(20, SOLN,
  p(r"1 g of a non-volatile non-electrolyte solute is dissolved in 100 g of two different solvents A and B whose ebullioscopic constants are in the ratio of 1 : 5. The ratio of the elevation in their boiling points, \(\dfrac{\Delta T_b(A)}{\Delta T_b(B)}\), is :"),
  opts("5 : 1", "1 : 0.2", "10 : 1", "1 : 5"),
  ["D"],
  p(r"\(\dfrac{\Delta T_{b(A)}}{\Delta T_{b(B)}} = \dfrac{(k_b \times m)_A}{(k_b \times m)_B}\)",
    "Molality is same for both the solutions",
    r"\(= \dfrac{1}{5} \times 1\)", r"\(= 1 : 5\)"))

q(21, THERMO,
  p(r"The difference between \(\Delta H\) and \(\Delta U\) (\(\Delta H - \Delta U\)), when the combustion of one mole of heptane (\(\ell\)) is carried out at a temperature T, is equal to :"),
  opts("3 RT", "4 RT", r"\(-\) 3 RT", r"\(-\) 4 RT"),
  ["D"],
  p(r"\(\mathrm{C_7H_{16}(\ell) + 11O_2(g) \longrightarrow 7CO_2(g) + 8H_2O(\ell)}\)",
    r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(\Delta H - \Delta U = (7 - 11)RT = -4RT\)"))

q(22, BASIC,
  p(r"The minimum amount of \(\mathrm{O_2(g)}\) consumed per gram of reactant is for the reaction : (Given atomic mass : Fe = 56, O = 16, Mg = 24, P = 31, C = 12, H = 1)"),
  opts(r"\(\mathrm{4\ Fe(s) + 3\ O_2(g) \rightarrow 2\ Fe_2O_3(s)}\)",
       r"\(\mathrm{P_4(s) + 5\ O_2(g) \rightarrow P_4O_{10}(s)}\)",
       r"\(\mathrm{C_3H_8(g) + 5O_2(g) \rightarrow 3CO_2(g) + 4H_2O(l)}\)",
       r"\(\mathrm{2Mg(s) + O_2(g) \rightarrow MgO(s)}\)"),
  ["A"],
  p(r"\(\mathrm{4Fe(s) + 3O_2(g) \longrightarrow 2Fe_2O_3(s)}\)",
    r"4 \(\times\) 56 gm = 3 \(\times\) 32 gm",
    r"1 gm = \(\dfrac{3 \times 32}{4 \times 56}\) = 0.42 gm",
    "Which is least amount"))

q(23, EQ,
  p(r"The pH of a 0.02 M \(\mathrm{NH_4Cl}\) solution will be [given \(K_b\) (\(\mathrm{NH_4OH}\)) = \(10^{-5}\) and log 2 = 0.301]"),
  opts("2.56", "5.35", "4.35", "4.65"),
  ["B"],
  p(r"pH of 0.02 M \(\mathrm{NH_4Cl}\)",
    r"\(\mathrm{pH} = 7 - \dfrac{pK_b}{2} - \dfrac{\log C}{2}\)",
    r"\(= 7 - \dfrac{5}{2} - \dfrac{\log 2 \times 10^{-2}}{2}\)",
    r"\(= 7 - 2.5 + \dfrac{1.7}{2}\)",
    r"\(= 4.50 + 0.85\)", "5.35"))

at(20)

q(24, GOC,
  p("Which of these factors does not govern the stability of a conformation in acyclic compounds ?"),
  opts("Angle strain", "Torsional strain", "Electrostatic forces of interaction", "Steric interactions"),
  ["A"],
  None)

q(25, HYD,
  p("The correct statements among (a) to (d) are :",
    r"(a) saline hydrides produce \(\mathrm{H_2}\) gas when reacted with \(\mathrm{H_2O}\).",
    r"(b) reaction of \(\mathrm{LiAlH_4}\) with \(\mathrm{BF_3}\) leads to \(\mathrm{B_2H_6}\).",
    r"(c) \(\mathrm{PH_3}\) and \(\mathrm{CH_4}\) are electron - rich and electron - precise hydrides, respectively.",
    r"(d) HF and \(\mathrm{CH_4}\) are called as molecular"),
  opts("(a), (b), (c) and (d)", "(a), (c) and (d) only", "(c) and (d) only", "(a), (b) and (c) only"),
  ["A"],
  p("Statements a, b, c and d are the correct statements as per the facts."))

q(26, COORD,
  p(r"The crystal field stabilization energy (CFSE) of \(\mathrm{[Fe(H_2O)_6]Cl_2}\) and \(\mathrm{K_2[NiCl_4]}\) respectively, are :"),
  opts(r"\(-0.4\Delta_o\) and \(-0.8\Delta_t\)", r"\(-0.6\Delta_o\) and \(-0.8\Delta_t\)",
       r"\(-2.4\Delta_o\) and \(-1.2\Delta_t\)", r"\(-0.4\Delta_o\) and \(-1.2\Delta_t\)"),
  ["A"],
  p(r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\)",
    r"\(\mathrm{Fe^{2+}} = \mathrm{[Ar]}\,3d^6\)",
    r"\(\mathrm{H_2O}\) is a weak field ligand so pairing does not take place",
    r"\(t_{2g}\) : 2, 1, 1 ; \(e_g\) : 1, 1",
    r"\(\therefore\) CFSE = \(-0.4 \times 4\Delta_o + 0.6 \times 2\Delta_o = -0.4\Delta_o\)",
    r"In \(\mathrm{[NiCl_4]^{2-}}\)",
    r"\(\mathrm{Ni^{2+}} \rightarrow \mathrm{[Ar]}\,3d^8\)",
    r"\(\mathrm{Cl^-}\) is a weak field ligand, so pairing does not take place, and the geometry is tetrahedral",
    r"\(e_g\) : 2, 2 ; \(t_{2g}\) : 2, 1, 1",
    r"CFSE = \(-0.6 \times 4\Delta_t + 0.4 \times 4\Delta_t\)",
    r"\(= -2.4\Delta_t + 1.6\Delta_t = -0.8\Delta_t\)"),
  note="The printed working for the t2g/eg filling of the two complexes is garbled; the electron counts are written to match the CFSE values and the key.")

at(21)

q(27, ELEC,
  p(r"Which one of the following graphs between molar conductivity (\(\Lambda_m\)) versus \(\sqrt{C}\) is correct"),
  opts(img(27, 21, (213, 150, 500, 355),
           r"Graph of molar conductivity against square root of C: two falling straight lines that cross; NaCl starts higher on the axis than KCl but falls more steeply, so KCl has the larger intercept on the sqrt(C) axis"),
       img(27, 21, (647, 150, 900, 355),
           r"Graph of molar conductivity against square root of C: two falling straight lines that cross; KCl starts higher on the axis than NaCl but falls more steeply"),
       img(27, 21, (213, 355, 470, 560),
           r"Graph of molar conductivity against square root of C: two parallel falling lines, KCl above-left, NaCl to the right and below, starting from the same height"),
       img(27, 21, (647, 355, 900, 560),
           r"Graph of molar conductivity against square root of C: two parallel falling lines, with NaCl as the upper-left line and KCl to its right")),
  ["D"],
  p(r"At infinite dilution molar conductivity of KCl is greater than the molar conductivity of NaCl"))

q(28, GOC,
  p("The increasing order of nucleophilicity of the following nucleophiles is :",
    r"(a) \(\mathrm{CH_3CO_2^{\ominus}}\)", r"(b) \(\mathrm{H_2O}\)",
    r"(c) \(\mathrm{CH_3SO_3^{\ominus}}\)", r"(d) \(\mathrm{\overset{\ominus}{O}H}\)"),
  opts(r"(b) \(\lt\) (c) \(\lt\) (a) \(\lt\) (d)", r"(b) \(\lt\) (c) \(\lt\) (d) \(\lt\) (a)",
       r"(a) \(\lt\) (d) \(\lt\) (c) \(\lt\) (b)", r"(d) \(\lt\) (a) \(\lt\) (c) \(\lt\) (b)"),
  ["A"],
  p("Nucleophilicity order",
    r"\(\mathrm{H_2O \lt CH_3SO_3^{\ominus} \lt CH_3COO^{\ominus} \lt \overset{\ominus}{O}H}\)"))

q(29, ENV,
  p("Air pollution that occurs in sunlight is :"),
  opts("oxidising smog", "reducing smog", "fog", "acid rain"),
  ["A"],
  p("According to the fact, oxidizing smog forms when the primary pollutants are transformed through photochemical reaction into secondary pollutants, the most important of which are oxidant gases, ozone and peroxyacetyl nitrate."))

q(30, ALD,
  p(r"The major product 'Y' in the following reaction is :",
    img(30, 21, (610, 1145, 975, 1235),
        "Reaction: acetophenone (Ph-C(=O)-CH3) with NaOCl gives X; X with (i) SOCl2, (ii) aniline gives Y")),
  opts(img(30, 21, (210, 1240, 390, 1395),
           "Phenyl ring attached through N to a CH= group of an imine: Ph-N=CH-C(=O)-Ph"),
       img(30, 21, (428, 1240, 545, 1395),
           "Benzene ring with NH2 and a benzoyl group (C(=O)Ph) para to each other (4-aminobenzophenone)"),
       img(30, 21, (647, 1240, 790, 1395),
           "N-phenylbenzamide: phenyl ring attached to NH, which is attached to C(=O)Ph"),
       img(30, 21, (860, 1240, 1005, 1395),
           "Benzene ring with NH2 and a benzoyl group (C(=O)Ph) on adjacent carbons (2-aminobenzophenone)")),
  ["C"],
  p(img(30, 22, (180, 165, 930, 490),
        "Scheme: acetophenone with (1) NaOCl, (2) H+ gives benzoic acid; with SOCl2 gives benzoyl chloride; with aniline gives N-phenylbenzamide (y), a benzene ring-C(=O)-NH-benzene ring")))

paper.save()
