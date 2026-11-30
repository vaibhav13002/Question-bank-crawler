"""8 Apr 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
DF = "The d- and f-Block Elements"
PB = "The p-Block Elements"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PHENOL = "Alcohols, Phenols and Ethers"
COORD = "Coordination Compounds"
ENV = "Environmental Chemistry"
THERMO = "Thermodynamics"

at(11)

q(1, DF,
  p(r"The lanthanide ion that would show colour is -"),
  opts(r"\(\mathrm{La^{3+}}\)", r"\(\mathrm{Gd^{3+}}\)", r"\(\mathrm{Sm^{3+}}\)", r"\(\mathrm{Lu^{3+}}\)"),
  ["C"],
  p(r"\(\mathrm{Sm^{+3}} = [\mathrm{Xe}]\,4f^5\)", r"Due to presence of unpaired \(e^-\) it is yellow in colour."))

q(2, "Electrochemistry",
  p(r"Given that \(E^\Theta_{\mathrm{O_2/H_2O}} = +1.23\ \mathrm{V};\ E^\Theta_{\mathrm{S_2O_8^{2-}/SO_4^{2-}}} = 2.05\ \mathrm{V}\)",
    r"\(E^\Theta_{\mathrm{Br_2/Br^-}} = +1.09\ \mathrm{V};\ E^\Theta_{\mathrm{Au^{3+}/Au}} = +1.4\ \mathrm{V}\)",
    "The strongest oxidizing agent is -"),
  opts(r"\(\mathrm{S_2O_8^{2-}}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{Au^{3+}}\)", r"\(\mathrm{Br_2}\)"),
  ["A"],
  p(r"Strongest oxidising agent \(\propto\) lowest position in electrochemical series (ECS)",
    r"So Ans. = \(\mathrm{S_2O_8^{2-}}\)"))

q(3, "Classification of Elements and Periodicity in Properties",
  p(r"The size of the iso-electronic species \(\mathrm{Cl^-}\), Ar and \(\mathrm{Ca^{2+}}\) is affected by -"),
  opts("nuclear charge", "azimuthal quantum number of valence shell",
       "electron-electron interaction in the outer orbitals", "principal quantum number of valence shell"),
  ["A"],
  p(r"Due to \(Z_{\mathrm{eff}}\) or different nuclear charge."))

q(4, "The Solid State",
  p(r"Element 'B' forms ccp structure and 'A' occupies half of the octahedral voids, while oxygen atoms occupy all the tetrahedral voids. The structure of bimetallic oxide is -"),
  opts(r"\(\mathrm{A_2BO_4}\)", r"\(\mathrm{A_4B_2O}\)", r"\(\mathrm{AB_2O_4}\)", r"\(\mathrm{A_2B_2O}\)"),
  ["C"],
  p("A : B : O",
    r"\(\frac{1}{2}\) (O.V.) : CCP : all T.V.",
    r"\(\frac{4}{2}\) : 4 : 8",
    "2 : 4 : 8",
    "1 : 2 : 4",
    r"\(\mathrm{AB_2O_4}\)"))

at(12)

q(5, "The s-Block Elements",
  p("The correct order of hydration enthalpies of alkali metal ions is -"),
  opts(r"\(\mathrm{Li^+ &gt; Na^+ &gt; K^+ &gt; Rb^+ &gt; Cs^+}\)", r"\(\mathrm{Na^+ &gt; Li^+ &gt; K^+ &gt; Rb^+ &gt; Cs^+}\)",
       r"\(\mathrm{Li^+ &gt; Na^+ &gt; K^+ &gt; Cs^+ &gt; Rb^+}\)", r"\(\mathrm{Na^+ &gt; Li^+ &gt; K^+ &gt; Cs^+ &gt; Rb^+}\)"),
  ["A"],
  p(r"\(\mathrm{Li^{\oplus}}\) having minimum radius so maximum hydration and maximum hydration radii."))

q(6, PB,
  p(r"Diborane (\(\mathrm{B_2H_6}\)) reacts independently with \(\mathrm{O_2}\) and \(\mathrm{H_2O}\) to produce, respectively -"),
  opts(r"\(\mathrm{H_3BO_3}\) and \(\mathrm{B_2O_3}\)", r"\(\mathrm{B_2O_3}\) and \(\mathrm{H_3BO_3}\)",
       r"\(\mathrm{B_2O_3}\) and \(\mathrm{[BH_4]^-}\)", r"\(\mathrm{HBO_2}\) and \(\mathrm{H_3BO_3}\)"),
  ["B"],
  p(r"\(\mathrm{B_2H_6 + O_2 \rightarrow B_2O_3 + H_2O}\) (Boric anhydride)",
    r"\(\mathrm{B_2H_6 + H_2O \rightarrow H_3BO_3 + H_2}\) (Boric acid)"))

q(7, "Surface Chemistry",
  p(r"Adsorption of a gas follows Freundlich adsorption isotherm. x is the mass of the gas adsorbed on mass m of the adsorbent. The plot of \(\log \frac{x}{m}\) versus \(\log p\) is shown in the given graph. \(\frac{x}{m}\) is proportional to -",
    img(7, 12, (480, 815, 735, 975),
        "Graph of log(x/m) on the vertical axis against log p on the horizontal axis: a straight line rising to the right, with a dashed right triangle under it whose horizontal side is marked 3 and vertical side is marked 2")),
  opts(r"\(p^{3/2}\)", r"\(p^{2/3}\)", r"\(p^{3}\)", r"\(p^{2}\)"),
  ["B"],
  p(r"\(\frac{x}{m} = K p^{1/n}\)",
    r"\(\log\frac{x}{m} = \frac{1}{n}\log p + \log K\)",
    r"Slope \(= \tan\theta = \frac{2}{3} = \frac{1}{n}\)",
    r"\(\frac{x}{m} \propto p^{2/3}\)"))

at(13)

q(8, "Structure of Atom",
  p("The quantum number of four electrons are given below :",
    r"I. \(n = 4,\ l = 2,\ m_l = -2,\ m_s = -\frac{1}{2}\)",
    r"II. \(n = 3,\ l = 2,\ m_l = 1,\ m_s = +\frac{1}{2}\)",
    r"III. \(n = 4,\ l = 1,\ m_l = 0,\ m_s = +\frac{1}{2}\)",
    r"IV. \(n = 3,\ l = 1,\ m_l = 1,\ m_s = -\frac{1}{2}\)",
    "The correct order of their increasing energies will be -"),
  opts("I &lt; III &lt; II &lt; IV", "IV &lt; II &lt; III &lt; I", "I &lt; II &lt; III &lt; IV", "IV &lt; III &lt; II &lt; I"),
  ["B"],
  p(r"Higher the value of \((n + l)\)",
    r"Higher will be energy of orbital. If \((n + l)\) are equal, then higher the value n higher will be energy",
    r"I. \(n + l = 6\) &nbsp; &nbsp; \(n = 4\)",
    r"II. \(n + l = 5\) &nbsp; &nbsp; \(n = 3\)",
    r"III. \(n + l = 5\) &nbsp; &nbsp; \(n = 4\)",
    r"IV. \(n + l = 4\) &nbsp; &nbsp; \(n = 3\)",
    "IV &lt; II &lt; III &lt; I"))

q(9, "Redox Reactions",
  p(r"In order to oxidise a mixture of one mole of each of \(\mathrm{FeC_2O_4}\), \(\mathrm{Fe_2(C_2O_4)_3}\), \(\mathrm{FeSO_4}\) and \(\mathrm{Fe_2(SO_4)_3}\) in acidic medium, the number of moles of \(\mathrm{KMnO_4}\) required is -"),
  opts("2", "1", "1.5", "3"),
  ["A"],
  p(r"\(\mathrm{FeC_2O_4 \longrightarrow Fe^{+3} + CO_2}\)",
    r"\(\mathrm{Fe_2(C_2O_4)_3 \longrightarrow CO_2}\)",
    r"\(\mathrm{Fe_2(SO_4)_3 \longrightarrow}\) No oxidation",
    r"\(\mathrm{FeSO_4 \longrightarrow Fe^{+3}}\)",
    r"\(\mathrm{g_m\,E\,(KMnO_4) = g_m\,E\,(FeC_2O_4) + g_m\,E\,[Fe_2(C_2O_4)_3] + g_m\,E\,(FeSO_4)}\)",
    r"moles \(\times\) V.F. = moles \(\times\) V.F. + moles \(\times\) V.F. + mole \(\times\) V.F.",
    r"\(x \times 5 = (1 \times 3) + (1 \times 6) + (1 \times 1)\)",
    r"\(5x = 10\) &nbsp; &nbsp; (\(\mathrm{MnO_4^- \longrightarrow Mn^{+2}}\))",
    r"\(x = 2\)"))

q(10, "Amines",
  p("Coupling of benzene diazonium chloride with 1-naphthol in alkaline medium will give -"),
  opts(img(10, 13, (212, 1140, 340, 1372),
           "Azo dye: a benzene ring joined through N=N to carbon 4 of a naphthalene ring system, with OH on carbon 1 at the opposite end of the same ring"),
       img(10, 13, (728, 1140, 865, 1362),
           "Azo dye: a benzene ring joined through N=N to carbon 2 of a naphthalene ring system, next to carbon 1 which carries OH"),
       img(10, 14, (212, 105, 335, 340),
           "Azo dye: a naphthalene ring system with OH at one peri position (carbon 5) and an N=N link to a benzene ring at carbon 8, the other peri position"),
       img(10, 14, (728, 178, 975, 330),
           "Azo dye: a naphthalene ring system with OH on carbon 1 and the N=N link to a benzene ring on carbon 3 of the same ring")),
  ["A"],
  p(img(10, 14, (180, 365, 478, 590),
        "Reaction: benzene diazonium chloride (benzene ring with N2+ Cl-) plus 1-naphthol, losing HCl, gives the azo dye with benzene ring joined by N=N to carbon 4 of 1-naphthol, with OH on carbon 1")))

at(14)

q(11, "Hydrocarbons",
  p("The major product of the following reaction is -",
    img(11, 14, (180, 640, 540, 766),
        "Reaction: phthalic anhydride (benzene ring fused to a five-membered cyclic anhydride, two C=O groups and a ring oxygen) plus chlorobenzene, with (i) AlCl3, heat; (ii) H2O")),
  opts(img(11, 14, (212, 762, 425, 878),
           "2-(4-Chlorobenzoyl)benzoic acid: a benzene ring carrying CO2H and, next to it, a C=O linked to a para-chlorophenyl ring"),
       img(11, 14, (728, 762, 935, 892),
           "2-Chloroanthraquinone: anthraquinone with two C=O groups on the middle ring and one Cl on the outer ring, in a position away from the carbonyl"),
       img(11, 14, (212, 905, 430, 1020),
           "A benzene ring carrying CO2H and, next to it, a C=O linked to a meta-chlorophenyl ring"),
       img(11, 14, (728, 893, 935, 1022),
           "1-Chloroanthraquinone: anthraquinone with two C=O groups on the middle ring and one Cl on the outer ring next to a carbonyl")),
  ["A"],
  p(img(11, 14, (180, 1070, 670, 1405),
        "Reaction scheme: phthalic anhydride plus chlorobenzene with AlCl3 gives an acylium-type intermediate (ring with C=O bearing O and AlCl3 and a C=O linked to the para-chlorophenyl ring); with H2O this gives 2-(4-chlorobenzoyl)benzoic acid, with COOH on one ring and C=O linked to the p-chlorophenyl ring")))

at(15)

q(12, THERMO,
  p("Which one of the following equations does not correctly represent the first law of thermodynamics for the given processes involving an ideal gas ? (Assume non-expansion work is zero)"),
  opts(r"Adiabatic process : \(\Delta U = -w\)", r"Cyclic process : \(q = -w\)",
       r"Isothermal process : \(q = -w\)", r"Isochoric process : \(\Delta U = q\)"),
  ["A"],
  p(r"Ist law of thermodynamics",
    r"\(\Delta E = q + w\)",
    r"1. Adiabatic process: \(q = 0,\ (\Delta E = w)\) or \((\Delta U = w)\)",
    r"2. Cyclic process: \(\Delta E = 0,\ (q = -w)\)",
    r"3. Isothermal process: \(\Delta E = nC_V\Delta T,\ (\Delta T = 0)\), \(\Delta E = 0,\ (q = -w)\)",
    r"4. Isochoric process \(\Delta V = 0\): \(w = P\Delta V = 0\), \(\Delta E = q\)"))

q(13, "Solutions",
  p(r"The vapour pressures of pure liquids A and B are 400 and 600 mmHg, respectively at 298 K. On mixing the two liquids, the sum of their initial volumes is equal to the volume of the final mixture. The mole fraction of liquid B is 0.5 in the mixture. The vapour pressure of the final solution, the mole fractions of components A and B in vapour phase, respectively are -"),
  opts("500 mmHg, 0.5, 0.5", "450 mmHg, 0.5, 0.5", "500 mmHg, 0.4, 0.6", "450 mmHg, 0.4, 0.6"),
  ["C"],
  p(r"\(P_A^o = 400\) mmHg",
    r"\(P_B^o = 600\) mmHg",
    r"\(x_B = 0.5,\ P_S = ?,\ y_A = ?,\ y_B = ?\)",
    r"\(P_S = P_A^o x_A + P_B^o x_B = 400\,(0.5) + 600\,(0.5) = 200 + 300 = 500\)",
    r"\(y_A = \frac{P_A}{P_S} = \frac{200}{500} = \frac{2}{5} = 0.4\)",
    r"\(y_B = 0.6\)"))

q(14, GOC,
  p("The IUPAC name of the following compound is -",
    img(14, 15, (178, 1135, 430, 1202),
        "Condensed structure H3C-CH(CH3)-CH(OH)-CH2-COOH: a chain with a CH3 branch on the second carbon from the left and an OH on the next carbon")),
  opts("4,4-Dimethyl-3-hydroxybutanoic acid", "2-Methyl-3-hydroxypentan-5-oic acid",
       "4-Methyl-3-hydroxypentanoic acid", "3-Hydroxy-4-methylpentanoic acid"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}CH(CH_3){-}CH(OH){-}CH_2{-}COOH}\), numbered from the COOH carbon: C1 = COOH, C2 = \(\mathrm{CH_2}\), C3 = CH(OH), C4 = CH(\(\mathrm{CH_3}\)), C5 = \(\mathrm{CH_3}\)."))

at(16)

q(15, "General Principles and Processes of Isolation of Elements",
  p("With respect to an ore, Ellingham diagram helps to predict the feasibility of its -"),
  opts("Electrolysis", "Thermal reduction", "Zone refining", "Vapour phase refining"),
  ["B"],
  p("Thermal reduction", "Reduction by (C) and (CO)"))

q(16, COORD,
  p(r"The correct order of the spin-only magnetic moment of metal ions in the following low spin complexes, \(\mathrm{[V(CN)_6]^{4-}}\), \(\mathrm{[Fe(CN)_6]^{4-}}\), \(\mathrm{[Ru(NH_3)_6]^{3+}}\), and \(\mathrm{[Cr(NH_3)_6]^{2+}}\) is -"),
  opts(r"\(\mathrm{V^{2+} &gt; Cr^{2+} &gt; Ru^{3+} &gt; Fe^{2+}}\)", r"\(\mathrm{V^{2+} &gt; Ru^{3+} &gt; Cr^{2+} &gt; Fe^{2+}}\)",
       r"\(\mathrm{Cr^{2+} &gt; Ru^{3+} &gt; Fe^{2+} &gt; V^{2+}}\)", r"\(\mathrm{Cr^{2+} &gt; V^{2+} &gt; Ru^{3+} &gt; Fe^{2+}}\)"),
  ["A"],
  p(r"All are low spin complex and no. of unpaired \(e^-\) will decide the magnetic moment."))

q(17, "Amines",
  p("In the following compounds, the decreasing order of basic strength will be -"),
  opts(r"\(\mathrm{C_2H_5NH_2 &gt; NH_3 &gt; (C_2H_5)_2NH}\)", r"\(\mathrm{NH_3 &gt; C_2H_5NH_2 &gt; (C_2H_5)_2NH}\)",
       r"\(\mathrm{(C_2H_5)_2NH &gt; NH_3 &gt; C_2H_5NH_2}\)", r"\(\mathrm{(C_2H_5)_2NH &gt; C_2H_5NH_2 &gt; NH_3}\)"),
  ["D"],
  p(r"Due to +I effect"))

q(18, ENV,
  p(r"<b>Assertion :</b> Ozone is destroyed by CFCs in the upper stratosphere.",
    r"<b>Reason :</b> Ozone holes increase the amount of UV radiation reaching the earth."),
  opts("Assertion is false, but the reason is correct", "Assertion and reason are incorrect",
       "Assertion and reason are both correct, and the reason is the correct explanation for the assertion",
       "Assertion and reason are correct, but the reason is not the explanation for the assertion"),
  ["D"],
  p("Ozone layer is depleted due to CFCs"))

q(19, ALD,
  p("An organic compound neither reacts with neutral ferric chloride solution nor with Fehling solution. It however, reacts with Grignard reagent and gives positive iodoform test. The compound is -"),
  opts(img(19, 16, (212, 1115, 385, 1252),
           "Benzene ring with a CH(OH)CH3 group and, on the adjacent carbon, a C=O linked to C2H5 (an ethyl ketone)"),
       img(19, 16, (465, 1135, 615, 1252),
           "Benzene ring with an OCH3 group and, on the adjacent carbon, a CHO group"),
       img(19, 16, (727, 1115, 885, 1225),
           "Benzene ring with a C=O linked to C2H5 (an ethyl ketone) and, on the adjacent carbon, an OCH3 group"),
       img(19, 16, (958, 1120, 1112, 1232),
           "Benzene ring with an acetyl group (C=O linked to CH3) and, on the adjacent carbon, an OH group")),
  ["A"],
  p("No phenolic group", "No Aldehyde group"))

at(17)

q(20, "Chemical Kinetics",
  p(r"For the reaction \(2A + B \rightarrow C\), the values of initial rate at different reactant concentrations are given in the table below. The rate law for the reaction is :",
    r"""<table border="1" cellpadding="4" style="border-collapse:collapse"><tr><th>\([\mathrm{A}]\) (mol \(\mathrm{L^{-1}}\))</th><th>\([\mathrm{B}]\) (mol \(\mathrm{L^{-1}}\))</th><th>Initial Rate (mol \(\mathrm{L^{-1}s^{-1}}\))</th></tr><tr><td>0.05</td><td>0.05</td><td>0.045</td></tr><tr><td>0.10</td><td>0.05</td><td>0.090</td></tr><tr><td>0.20</td><td>0.10</td><td>0.72</td></tr></table>"""),
  opts(r"Rate = k[A][B]", r"Rate = k [A] \([\mathrm{B}]^2\)", r"Rate = k \([\mathrm{A}]^2\) \([\mathrm{B}]^2\)", r"Rate = k \([\mathrm{A}]^2\) [B]"),
  ["B"],
  p(r"\(r = k[A]^p[B]^q\)",
    r"\(\frac{r_2}{r_1} = \left[\frac{A_2}{A_1}\right]^p\left[\frac{B_2}{B_1}\right]^q\)",
    r"\(2^1 = 2^p\) &nbsp; (p = 1)",
    r"\(\frac{r_3}{r_2} = \left[\frac{A_3}{A_2}\right]^1\left[\frac{B_3}{B_2}\right]^q\)",
    r"\(\frac{0.720}{0.090} = 2(2)^q\)",
    r"\(\frac{720}{90 \times 2} = 2^q = 4 = 2^2\)",
    r"\(q = 2\)",
    r"\(r = k[A]^1[B]^2\)"))

q(21, "Equilibrium",
  p(r"If solubility product of \(\mathrm{Zr_3(PO_4)_4}\) is denoted by \(K_{sp}\) and its molar solubility is denoted by S, then which of the following relation between S and \(K_{sp}\) is correct ?"),
  opts(r"\(S = \left(\frac{K_{sp}}{216}\right)^{1/7}\)", r"\(S = \left(\frac{K_{sp}}{6912}\right)^{1/7}\)",
       r"\(S = \left(\frac{K_{sp}}{144}\right)^{1/6}\)", r"\(S = \left(\frac{K_{sp}}{929}\right)^{1/9}\)"),
  ["B"],
  p(r"\(\mathrm{Zr_3(PO_4)_4}\)",
    r"\(K_{sp} = (3S)^3(4S)^4\)",
    r"\(K_{sp} = 6912S^7\)",
    r"\(S = \left(\frac{K_{sp}}{6912}\right)^{1/7}\)"))

at(18)

q(22, "Practical Chemistry",
  p("An organic compound 'X' showing the following solubility profile is -",
    img(22, 18, (170, 138, 572, 355),
        "Solubility profile of compound X: in water, insoluble; in 5% HCl, insoluble; in 10% NaOH, soluble; in 10% NaHCO3, insoluble")),
  opts("Benzamide", "Oleic acid", "m-Cresol", "o-Toluidine"),
  ["C"],
  p(r"m-Cresol (3-methylphenol, a benzene ring with OH and, meta to it, a \(\mathrm{CH_3}\) group). Phenolic group is responsible."))

q(23, THERMO,
  p(r"For silver, \(C_p\,(\mathrm{JK^{-1}\,mol^{-1}}) = 23 + 0.01\,T\). If the temperature (T) of 3 moles of silver is raised from 300 K to 1000 K at 1 atm pressure, the value of \(\Delta H\) will be close to -"),
  opts("13 kJ", "16 kJ", "62 kJ", "21 kJ"),
  ["C"],
  p(r"\(C_p = 23 + 0.01\,T\)",
    r"n = 3 moles",
    r"\(T_1 = 300\) K",
    r"\(T_2 = 1000\) K",
    r"\(\Delta H = nC_p\Delta T\)",
    r"\(\Delta H = n\int_{T_1}^{T_2} C_p\,dT\)",
    r"\(= 3\int_{300}^{1000}(23 + 0.01T)\,dT\)",
    r"\(= 3\left[23T + \frac{0.01T^2}{2}\right]_{300}^{1000}\)",
    r"= 61.95 kJ",
    r"= 62 kJ"))

q(24, ENV,
  p("Which is wrong with respect to our responsibility as a human being to protect our environment ?"),
  opts("Restricting the use of vehicles", "Avoiding the use of floodlighted facilities",
       "Setting up compost tin in gardens", "Using plastic bags"),
  ["D"],
  p("Plastic bags"))

at(19)

q(25, "Hydrogen",
  p(r"100 mL of a water sample contains 0.81 g of calcium bicarbonate and 0.73 g of magnesium bicarbonate. The hardness of this water sample expressed in terms of equivalents of \(\mathrm{CaCO_3}\) is -",
    r"(molar mass of calcium bicarbonate is 162 g \(\mathrm{mol^{-1}}\) and magnesium bicarbonate is 146 g \(\mathrm{mol^{-1}}\))"),
  opts("100 ppm", "1,000 ppm", "5,000 ppm", "10,000 ppm"),
  ["D"],
  p(r"ppm of \(\mathrm{CaCO_3}\) = ?",
    r"degree of hardness \(= \frac{\text{weight of hardness causing salt}}{Mw} \times 100\)",
    r"1 ppm = 1 part \(\mathrm{CaCO_3}\) eq in \(10^6\) parts water",
    r"ppm of \(\mathrm{CaCO_3} = \frac{\left(\frac{0.73}{146} + \frac{0.81}{162}\right) \times 100}{100} \times 10^6\)",
    r"\(= 10^4\) ppm",
    r"= 10,000 ppm"))

q(26, COORD,
  p("The following ligand is -",
    img(26, 19, (180, 518, 545, 695),
        "Ligand structure: a central nitrogen carrying a CH2CH2NEt2 arm and two CH2 arms, each CH2 attached to a benzene ring that bears an O- (phenoxide) group next to the CH2 and two tert-butyl groups")),
  opts("bidentate", "tridentate", "tetradentate", "hexadentate"),
  ["C"],
  None)

q(27, ALD,
  p("The major product of the following reaction is -",
    img(27, 19, (185, 794, 485, 888),
        "Reaction: phenacyl bromide (a benzene ring attached to C=O, then CH2, then Br) treated with NaBH4 in MeOH at 25 degrees C")),
  opts(img(27, 19, (212, 888, 352, 980),
           "Styrene oxide: a benzene ring attached to an epoxide (three-membered ring containing oxygen)"),
       img(27, 19, (725, 885, 885, 982),
           "2-Bromo-1-phenylethanol: a benzene ring attached to CH(OH) which is attached to CH2Br"),
       img(27, 19, (212, 985, 395, 1082),
           "2-Methoxy-1-phenylethanol: a benzene ring attached to CH(OH) which is attached to CH2OMe"),
       img(27, 19, (725, 1012, 908, 1086),
           "A benzene ring attached to a CH=CH double bond bearing OMe (a methoxystyrene)")),
  ["A"],
  p(img(27, 19, (180, 1135, 685, 1408),
        "Reaction scheme: phenacyl bromide with NaBH4 in MeOH gives the alkoxide ion (ring-CH(O-)-CH2-Br), which closes the ring to give the epoxide, a benzene ring attached to a three-membered ring CH-CH2 with oxygen")))

at(20)

q(28, "Biomolecules",
  p("Maltose on treatment with dilute HCl gives -"),
  opts("D-Glucose", "D-Fructose", "D-Glucose and D-Fructose", "D-Galactose"),
  ["A"],
  p(r"Dimer of \(\alpha\)-D glucose", "Acidic hydrolysis", r"\(\alpha\)-D glucose"))

q(29, "Amines",
  p("Which of the following amines can be prepared by Gabriel phthalimide reaction ?"),
  opts("triethylamine", "t-butylamine", "neo-pentylamine", "n-butylamine"),
  ["D"],
  p("n - Butyl amine", r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_2{-}NH_2}\)",
    r"only unhindered 1\(^\circ\) Amines are products of this reaction"))

q(30, PHENOL,
  p("The major product of the following reaction is -",
    img(30, 20, (185, 625, 482, 742),
        "Reaction: a benzene ring with OCH3 and, meta to it, a CH=CH2 group, treated with conc. HBr (excess) and heat")),
  opts(img(30, 20, (212, 745, 335, 858),
           "A benzene ring with Br and, meta to it, a CH(Br)CH3 group"),
       img(30, 20, (463, 745, 592, 858),
           "A benzene ring with OH and, meta to it, a CH(Br)CH3 group"),
       img(30, 20, (728, 745, 855, 858),
           "A benzene ring with Br and, meta to it, a CH2CH2Br group"),
       img(30, 20, (958, 745, 1090, 858),
           "A benzene ring with OH and, meta to it, a CH2CH2Br group")),
  ["B"],
  p(img(30, 20, (180, 925, 505, 1268),
        "Reaction scheme: the methyl aryl ether is cleaved by HBr to give the phenol (OH on the ring, CH=CH2 retained); HBr then adds to the vinyl group to give the benzene ring with OH and a CH(Br)CH3 group")))

paper.save()
