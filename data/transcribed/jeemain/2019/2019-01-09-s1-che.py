"""9 Jan 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
PB = "The p-Block Elements"
HAL = "Haloalkanes and Haloarenes"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
HC = "Hydrocarbons"
COORD = "Coordination Compounds"

at(18)

q(1, "Classification of Elements and Periodicity in Properties",
  p("In general, the properties that decrease and increase down a group in the periodic table, respectively, are -"),
  opts("electronegativity and atomic radius.",
       "electronegativity and electron gain enthalpy.",
       "atomic radius and electronegativity.",
       "electron gain enthalpy and electronegativity."),
  ["A"],
  p("Down the group electronegativity of atoms decreases and atomic radius increases."))

q(2, ALD,
  p(r"The major product of following reaction is :",
    r"\(\mathrm{R{-}C{\equiv}N} \xrightarrow[\text{(2) H_2O}]{\text{(1) AlH(i-Bu)_2}} ?\)"),
  opts(r"\(\mathrm{RCHO}\)", r"\(\mathrm{RCOOH}\)", r"\(\mathrm{RCONH_2}\)", r"\(\mathrm{RCH_2NH_2}\)"),
  ["A"],
  p(r"\(\mathrm{R{-}C{\equiv}N} \xrightarrow{\text{(1) AlH(i-Bu)_2 (DiBAl-H)}} \mathrm{R{-}CHO}\)",
    "DiBAL reduces cyanide, ester and acid halide up to aldehyde only."))

q(3, GOC,
  p("Which amongst the following is the strongest acid ?"),
  opts(r"\(\mathrm{CHBr_3}\)", r"\(\mathrm{CHCl_3}\)", r"\(\mathrm{CH(CN)_3}\)", r"\(\mathrm{CHI_3}\)"),
  ["C"],
  p(r"Acidic strength \(\propto\) stability of the anion after losing a proton \(\propto\) EWG (\(-I\), \(-M\), \(-H\))."
    r"<br>\(\mathrm{CHBr_3 \rightarrow \overset{\ominus}{C}Br_3}\); \(\mathrm{CHCl_3 \rightarrow \overset{\ominus}{C}Cl_3}\); "
    r"\(\mathrm{CHI_3 \rightarrow \overset{\ominus}{C}I_3}\)",
    r"\(\mathrm{CH(CN)_3}\) gives \(\mathrm{(N{\equiv}C)_3C^{\ominus}}\): the negative charge is stabilised by the \(-M\) effect of three \(\mathrm{C{\equiv}N}\) groups.",
    "3 is most acidic."))

at(19)

q(4, "Amines",
  p("Arrange the following amines in the decreasing order of basicity :",
    img(4, 19, (185, 140, 390, 270),
        "Three structures labelled I, II and III: I is pyridine (six-membered aromatic ring with N), II is pyrrole (five-membered ring with NH), III is piperidine (saturated six-membered ring with NH)")),
  opts("I > III > II", "III > I > II", "I > II > III", "III > II > I"),
  ["B"],
  p("Basic strength order",
    img(4, 19, (185, 365, 620, 640),
        "Basic strength order III > I > II. III piperidine: N is sp3 and its lone pair does not participate in resonance. I pyridine: lone pair of N does not participate in resonance but N is sp2 (more % s character, less basic). II pyrrole: lone pair of N participates in resonance")))

q(5, "General Principles and Processes of Isolation of Elements",
  p("The ore that contains both iron and copper is -"),
  opts("dolomite", "malachite", "copper pyrites", "azurite"),
  ["C"],
  p(r"Copper pyrites \(\mathrm{CuFeS_2}\)<br>Malachite \(\mathrm{Cu(OH)_2 \cdot CuCO_3}\)<br>"
    r"Azurite \(\mathrm{Cu(OH)_2 \cdot 2CuCO_3}\)<br>Dolomite \(\mathrm{CaCO_3 \cdot MgCO_3}\)"))

q(6, "Electrochemistry",
  p(r"The anodic half cell of lead-acid battery is recharged using electricity of 0.05 Faraday. The amount of \(\mathrm{PbSO_4}\) electrolyzed in g during the process is : (Molar mass of \(\mathrm{PbSO_4}\) = 303 g mol\(^{-1}\))"),
  opts("15.2", "7.6", "11.4", "22.8"),
  ["B"],
  p(r"Anodic half cell : \(\mathrm{Pb^{2+} + 2H_2O \rightarrow PbO_2 + 4H^+ + 2e^-}\)",
    r"\(\dfrac{n_{\mathrm{Pb^{2+}}}}{1} = \dfrac{n_{e^-}}{2}\)",
    r"\(\dfrac{n_{\mathrm{PbSO_4}}}{1} = \dfrac{0.05}{2}\)",
    r"\(W_{\mathrm{PbSO_4}} = \dfrac{0.05}{2} \times 303 = 7.6\ \text{g}\)"))

q(7, PB,
  p("Correct statements among a to d regarding silicones are -",
    "(a) They are polymers with hydrophobic character.",
    "(b) They are biocompatible.",
    "(c) In general, they have high thermal stability and low dielectric strength.",
    "(d) Usually, they are resistant to oxidation and used as greases."),
  opts("(a), (b) and (d) only", "(a), (b) and (c) only", "(a), (b), (c) and (d)", "(a) and (b) only"),
  ["A"],
  p("These are the properties and uses of silicones."))

at(20)

q(8, "Chemical Kinetics",
  p(r"The following results were obtained during kinetic studies of the reaction :",
    r"\(\mathrm{2A + B \rightarrow Products}\)",
    '<table><tr><th>Experiment</th><th>[A] (in mol L<sup>-1</sup>)</th><th>[B] (in mol L<sup>-1</sup>)</th><th>Initial Rate of reaction (in mol L<sup>-1</sup> min<sup>-1</sup>)</th></tr>'
    r'<tr><td>I</td><td>0.10</td><td>0.20</td><td>\(6.93 \times 10^{-3}\)</td></tr>'
    r'<tr><td>II</td><td>0.10</td><td>0.25</td><td>\(6.93 \times 10^{-3}\)</td></tr>'
    r'<tr><td>III</td><td>0.20</td><td>0.30</td><td>\(1.386 \times 10^{-2}\)</td></tr></table>',
    "The time (in minutes) required to consume half of A is -"),
  opts("5", "1", "100", "10"),
  ["A"],
  p(r"\(6.93 \times 10^{-3} = k \times (0.1)^x (0.2)^y\)",
    r"\(6.93 \times 10^{-3} = k \times (0.1)^x (0.25)^y\)",
    r"So \(y = 0\)",
    r"and \(1.386 \times 10^{-2} = k (0.2)^x (0.30)^y\)",
    r"\(\dfrac{1}{2} = \left(\dfrac{1}{2}\right)^x\), \(x = 1\)",
    r"So \(r = k \times (0.1) \times (0.2)^0\)",
    r"\(6.93 \times 10^{-3} = k \times 0.1 \times (0.2)^0\)",
    r"\(k = 6.93 \times 10^{-2}\)",
    r"\(t_{1/2} = \dfrac{0.693}{2k} = \dfrac{0.693}{0.693 \times 10^{-1} \times 2} = \dfrac{10}{2} = 5\)"))

q(9, HC,
  p("The major product of the following reaction is :",
    img(9, 20, (185, 880, 400, 945),
        "1,2-Dihydronaphthalene (benzene ring fused to a ring with one C=C double bond) reacting with (i) Br2, (ii) EtOH")),
  opts(img(9, 20, (215, 950, 330, 1045), "Bicyclic ring system with two double bonds drawn in the rings, OEt on a carbon of one ring"),
       img(9, 20, (465, 950, 605, 1045), "Tetralin (benzene ring fused to a saturated six-membered ring) with OEt on the carbon next to the benzene ring and Br on the adjacent carbon"),
       img(9, 20, (725, 950, 880, 1045), "Tetralin with OEt on the carbon next to the benzene ring and OEt on the adjacent carbon"),
       img(9, 20, (965, 950, 1110, 1045), "Tetralin with Br on the carbon next to the benzene ring and OEt on the adjacent carbon")),
  ["B"],
  p(img(9, 20, (185, 1110, 650, 1380),
        "Reaction scheme: the alkene with Br2 (electrophilic addition) gives the dibromide with Br2 shown on two adjacent carbons; with EtOH (SN1) this gives tetralin with OEt on the carbon next to the benzene ring and Br on the adjacent carbon")))

at(21)

q(10, "The Solid State",
  p("The one that is extensively used as a piezoelectric material is -"),
  opts("mica", "quartz", "amorphous silica", "tridymite"),
  ["B"],
  p("Quartz is used as a piezoelectric material (fact)."))

q(11, "States of Matter",
  p(r"0.5 moles of gas A and x moles of gas B exert a pressure of 200 Pa in a container of volume 10 m\(^3\) at 1000 K. Given R is the gas constant in \(\mathrm{JK^{-1}mol^{-1}}\), x is -"),
  opts(r"\(\dfrac{2R}{4-R}\)", r"\(\dfrac{4+R}{2R}\)", r"\(\dfrac{4-R}{2R}\)", r"\(\dfrac{2R}{4+R}\)"),
  ["B"],
  p(r"\(PV = nRT\)",
    r"\(200 \times 10 = (0.5 + x) R \times 1000\)",
    r"\(0.5 + x = \dfrac{2}{R}\)",
    r"\(x = \dfrac{4-R}{2R}\)",
    "Answer should be 3 but NTA has given answer 2. Which is not correct."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 3)",
  note="Career Point says the correct answer is option (3), x = (4 - R)/(2R), and that NTA's answer, option (2), is wrong. NTA's answer is recorded here.")

q(12, "Structure of Atom",
  p(r"For emission line of atomic hydrogen from \(n_i = 8\) to \(n_f = n\), the plot of wave number (\(\bar{\nu}\)) against \(\left(\dfrac{1}{n^2}\right)\) will be (The Rydberg constant, \(R_H\) is wave number unit)"),
  opts(r"Linear with slope \(-R_H\)", r"Linear with slope \(R_H\)", "Non linear", r"Linear with intercept \(-R_H\)"),
  ["A"],
  p(r"\(\dfrac{1}{\lambda} = R_H \left(\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right)\)",
    r"\(\bar{\nu} = R_H \left(\dfrac{1}{n^2} - \dfrac{1}{8^2}\right)\)",
    r"\(\therefore\) Slope of the curve (\(\bar{\nu}\) vs \(\dfrac{1}{n^2}\)) is \(+R_H\)",
    "Answer should be 2 but NTA has given answer 1. Which is not correct."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 2)",
  note="Career Point says the correct answer is option (2), linear with slope R_H, and that NTA's answer, option (1), is wrong. NTA's answer is recorded here.")

q(13, "Polymers",
  p("Major product of the following reaction is :",
    img(13, 21, (185, 1017, 685, 1142),
        "Reaction: 2-chloroacryloyl chloride (CH2=C(Cl)-C(=O)Cl) plus glycinamide (H2N-CH2-C(=O)-NH2), with (1) Et3N, (1) free radical polymerisation")),
  opts(img(13, 21, (215, 1145, 430, 1270), "Polymer repeating unit in brackets with n: chain carbon bearing Cl and a C(=O)-NH-CH2-C(=O)-NH2 side group"),
       img(13, 21, (735, 1145, 940, 1270), "Polymer repeating unit in brackets with n: chain carbon bearing Cl and a C(=O)-NH-C(=O)-CH2-NH2 side group"),
       img(13, 21, (210, 1290, 430, 1415), "Polymer repeating unit in brackets with n: chain with Cl and C=O in the backbone and an HN-C(=O)-CH2-NH2 side group"),
       img(13, 21, (695, 1262, 940, 1418), "Polymer repeating unit in brackets with n: chain with C=O and Cl in the backbone and an HN-C(=O)-CH2-NH2 side group")),
  ["A"],
  p(img(13, 22, (185, 160, 520, 720),
        "Scheme: 2-chloroacryloyl chloride plus glycinamide undergoes nucleophilic substitution (better nucleophilic atom) to give the amide CH2=C(Cl)-C(=O)-NH-CH2-C(=O)-NH2; free radical addition polymerisation then gives the polymer with repeating unit having Cl and C(=O)NH-CH2-C(=O)-NH2 on the chain carbon")))

at(22)

q(14, GOC,
  p("The correct decreasing order for acid strength is :"),
  opts(r"\(\mathrm{NO_2CH_2COOH > FCH_2COOH > CNCH_2COOH > ClCH_2COOH}\)",
       r"\(\mathrm{CNCH_2COOH > O_2NCH_2COOH > FCH_2COOH > ClCH_2COOH}\)",
       r"\(\mathrm{FCH_2COOH > NCCH_2COOH > NO_2CH_2COOH > ClCH_2COOH}\)",
       r"\(\mathrm{NO_2CH_2COOH > NCCH_2COOH > FCH_2COOH > ClCH_2COOH}\)"),
  ["D"],
  p(r"Acidic strength order \(\propto\) EWG \(-M\), \(-H\), \(-I\).",
    r"In the given example only the \(-I\) effect of the substituent is applicable.",
    r"\(-I\) order: \(\mathrm{-NO_2 > -C{\equiv}N > -F > -Cl}\)",
    r"Acidic strength order = \(\mathrm{NO_2{-}CH_2{-}COOH > NC{-}CH_2{-}COOH > F{-}CH_2{-}COOH > Cl{-}CH_2{-}COOH}\)"))

q(15, "Equilibrium",
  p(r"20 mL of 0.1 M \(\mathrm{H_2SO_4}\) solution is added to 30 mL of 0.2 M \(\mathrm{NH_4OH}\) solution. The pH of the resultant mixture is : [\(\mathrm{p}K_b\) of \(\mathrm{NH_4OH}\) = 4.7]."),
  opts("5.2", "9.4", "9.0", "5.0"),
  ["C"],
  p(r"\(\mathrm{H_2SO_4 + 2NH_4OH \rightarrow (NH_4)_2SO_4 + 2H_2O}\)",
    "t = 0 : 2 millimole, 6 millimole",
    "t = t : 0, 2 millimole, 2 millimole",
    r"\(\therefore\ \mathrm{pOH = p}K_b + \log \dfrac{[\text{Salt}]}{[\text{Base}]}\)",
    r"\(\mathrm{pOH} = 4.7 + \log \dfrac{4/50}{2/50}\)",
    r"\(\therefore\ \mathrm{pOH} = 4.7 + 0.3 = 5\)",
    r"\(\therefore\ \mathrm{pH} = 9\)."))

at(23)

q(16, "The s-Block Elements",
  p("The alkaline earth metal nitrate that does not crystallize with water molecules, is -"),
  opts(r"\(\mathrm{Ba(NO_3)_2}\)", r"\(\mathrm{Mg(NO_3)_2}\)", r"\(\mathrm{Ca(NO_3)_2}\)", r"\(\mathrm{Sr(NO_3)_2}\)"),
  ["A"],
  p("Compounds of barium do not contain water of crystallization due to the large size of the barium ion."))

q(17, "Thermodynamics",
  p(r"Consider the reversible isothermal expansion of an ideal gas in a closed system at two different temperatures \(T_1\) and \(T_2\) (\(T_1 \lt T_2\)). The correct graphical depiction of the dependence of work done (W) on the final volume (V) is -"),
  opts(img(17, 23, (185, 320, 420, 465), "Graph of |W| against ln V: two straight lines. T1 starts at the origin with a gentle slope; T2 is steeper, starts on the ln V axis just right of the origin (negative intercept) and crosses the T1 line close to the axis"),
       img(17, 23, (695, 320, 900, 465), "Graph of |W| against ln V: two straight lines T1 and T2 that cross each other well above the axis; T2 is steeper and starts on the ln V axis (more negative intercept), T1 starts higher up on the |W| axis side with a gentler slope"),
       img(17, 23, (185, 470, 420, 610), "Graph of |W| against ln V: two straight lines starting from almost the same point just above the origin, T2 steeper than T1, no crossing"),
       img(17, 23, (695, 470, 900, 610), "Graph of |W| against ln V: two straight lines starting from points above the origin on the |W| axis (T2 starting higher), T2 steeper than T1, no crossing")),
  ["A"],
  p(r"\(|W| = nRT \ln \dfrac{V_2}{V_1}\)",
    r"\(|W| = nRT \ln V_2 - nRT \ln V_1\)",
    r"\(\therefore\) Intercept is negative and the intercept of curve 2 is more negative."))

q(18, "Surface Chemistry",
  p(r"Adsorption of a gas follows Freundlich adsorption isotherm. In the given plot, x is the mass of the gas adsorbed on mass m of the adsorbent at pressure P. \(\dfrac{x}{m}\) is proportional to :",
    img(18, 23, (180, 880, 470, 1040),
        "Plot of log(x/m) on the vertical axis against log P on the horizontal axis: a straight line with positive intercept rising to the right, with a slope triangle marked 4 unit horizontally and 2 unit vertically")),
  opts(r"\(P\)", r"\(P^{1/2}\)", r"\(P^2\)", r"\(P^{1/4}\)"),
  ["B"],
  p(r"\(\dfrac{x}{m} = k(P)^{1/n}\)",
    r"\(\log \dfrac{x}{m} = \log k + \dfrac{1}{n} \log P\)",
    r"Slope \(= \dfrac{1}{n}\)",
    r"From graph, slope \(= \dfrac{1}{2}\)",
    r"\(\Rightarrow n = 2 \Rightarrow \dfrac{x}{m} \propto (P)^{1/2}\)"))

at(24)

q(19, "Biomolecules",
  p("The increasing order of pKa of the following amino acids in aqueous solution is :",
    "Gly Asp Lys Arg"),
  opts(r"Asp \(\lt\) Gly \(\lt\) Lys \(\lt\) Arg", r"Arg \(\lt\) Lys \(\lt\) Gly \(\lt\) Asp", r"Gly \(\lt\) Asp \(\lt\) Arg \(\lt\) Lys", r"Asp \(\lt\) Gly \(\lt\) Arg \(\lt\) Lys"),
  ["A"],
  p(r"Acidic strength \(\propto K_a \propto \dfrac{1}{\mathrm{p}K_a} \propto\) EWG",
    r"\(\mathrm{p}K_a = -\log K_a\)",
    r"Glycine (Gly): \(\mathrm{NH_2{-}CH_2{-}COOH}\)",
    r"Aspartic acid (Asp): \(\mathrm{HOOC{-}CH_2{-}CH(NH_2){-}COOH}\)",
    r"Lysine (Lys): \(\mathrm{NH_2{-}(CH_2)_4{-}CH(NH_2){-}COOH}\)",
    r"Arginine (Arg): \(\mathrm{NH{=}C(NH_2){-}NH{-}(CH_2)_3{-}CH(NH_2){-}COOH}\)",
    "Acidic strength in solution: Asp > Gly > Lys > Arg",
    r"pKa order should be: Asp \(\lt\) Gly \(\lt\) Lys \(\lt\) Arg",
    "[Though data suggest this is the order of isoelectric pH value]"))

q(20, "Chemical Bonding and Molecular Structure",
  p(r"According to molecular orbital theory, which of the following is true with respect to \(\mathrm{Li_2^+}\) and \(\mathrm{Li_2^-}\) ?"),
  opts("Both are unstable",
       "Both are stable",
       r"\(\mathrm{Li_2^+}\) is stable and \(\mathrm{Li_2^-}\) is unstable",
       r"\(\mathrm{Li_2^+}\) is unstable and \(\mathrm{Li_2^-}\) is stable"),
  ["B"],
  p(r"\(\mathrm{Li_2^+}\) (5e\(^-\)) = \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^1\)",
    r"\(\mathrm{Li_2^-}\) (7e\(^-\)) = \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^1\)",
    r"Bond order of \(\mathrm{Li_2^+}\) = 0.5",
    r"Bond order of \(\mathrm{Li_2^-}\) = 0.5",
    r"Both \(\mathrm{Li_2^+}\) and \(\mathrm{Li_2^-}\) have non-zero bond order and hence both are stable."))

q(21, "Environmental Chemistry",
  p("A water sample has ppm level Fe = 0.2; Mn = 5.0 ; Cu = 3.0 ; Zn = 5.0. The metal that makes the water sample unsuitable for drinking is :"),
  opts("Zn", "Fe", "Cu", "Mn"),
  ["D"],
  p("Permissible values",
    "Zn = 5 ppm", "Fe = 0.2 ppm", "Mn = 0.05 ppm", "Cu = 3.0 ppm"))

at(25)

q(22, COORD,
  p(r"Two complexes \(\mathrm{[Cr(H_2O)_6]Cl_3}\) (A) and \(\mathrm{[Cr(NH_3)_6]Cl_3}\) (B) are violet and yellow coloured, respectively. The incorrect statement regarding them is -"),
  opts(r"\(\Delta_0\) value for (A) is less than that of (B).",
       "both absorb energies corresponding to their complementary colors.",
       r"\(\Delta_0\) values of (A) and (B) are calculated. From the energies of violet and yellow light, respectively.",
       "both are paramagnetic with three unpaired electrons."),
  ["C"],
  p(r"\(\Delta_0\) order will be compared by the spectrochemical series, not by energies of violet and yellow light, so \(\Delta_0\) order is \(\mathrm{[Cr(H_2O)_6]Cl_3 \lt [Cr(NH_3)_6]Cl_3}\)"))

q(23, HAL,
  p("The major product of the following reaction is :",
    img(23, 25, (180, 384, 500, 511),
        "3-(3-bromophenyl)-1-bromopropane: a benzene ring with Br at the meta position and a three-carbon chain ending in Br, reacting with (1) KOH (aqueous), (2) CrO3/H+, (3) H2SO4/heat")),
  opts(img(23, 25, (180, 513, 380, 625), "1-Indanone type bicyclic ketone (benzene ring fused to a five-membered ring with C=O at the far carbon), with Br on the benzene ring at the position away from the ring fusion carbon next to CH2"),
       img(23, 25, (435, 513, 640, 625), "The same 1-indanone type bicyclic ketone with an OH group on the benzene ring in place of Br"),
       img(23, 25, (695, 513, 840, 625), "Indanone with the C=O on the carbon adjacent to the benzene ring and Br on the benzene ring next to the fusion carbon bearing C=O"),
       img(23, 25, (930, 513, 1070, 625), "Indanone with the C=O on the carbon adjacent to the benzene ring and OH on the benzene ring next to the fusion carbon bearing C=O")),
  ["A"],
  p(img(23, 25, (180, 665, 660, 1160),
        "Scheme: the bromo compound with aqueous KOH (SN2) gives the alcohol (OH in place of the side-chain Br); CrO3/H+ oxidises it to the carboxylic acid, drawn as the side-chain C(=O)OH with Br on the ring; H2SO4/heat causes intramolecular Friedel-Crafts reaction giving the bromo-indanone")))

q(24, "Solutions",
  p("Which one of the following statements regarding Henry's law is not correct ?"),
  opts(r"Different gases have different \(K_H\) (Henry's law constant) values at the same temperature.",
       "The partial pressure of the gas in vapour phase is proportional to the mole fraction of the gas in the solution.",
       r"The value of \(K_H\) increases with increase of temperature and \(K_H\) is function of the nature of the gas.",
       r"Higher the value of \(K_H\) at a given pressure, higher is the solubility of the gas in the liquids."),
  ["D"],
  p(r"Solubility of a gas increases with an increase in Henry's constant is the wrong statement."))

at(26)

q(25, HAL,
  p("The compound A and B in the following reaction are, respectively :",
    r"\(\mathrm{C_6H_6} \xrightarrow{\text{HCHO + HCl}} \mathrm{A} \xrightarrow{\text{AgCN}} \mathrm{B}\)"),
  opts("A = Benzyl alcohol, B = Benzyl cyanide",
       "A = Benzyl chloride, B = Benzyl cyanide",
       "A = Benzyl alcohol, B = Benzyl isocyanide",
       "A = Benzyl chloride, B = Benzyl isocyanide"),
  ["D"],
  p(r"Benzene with HCHO/H\(^\oplus\) (electrophile \(\mathrm{\overset{\oplus}{C}H_2{-}OH}\); electrophilic substitution reaction) gives benzyl alcohol \(\mathrm{C_6H_5CH_2OH}\); with HCl (SN1) this gives benzyl chloride \(\mathrm{C_6H_5CH_2Cl}\) (A); with AgCN it gives benzyl isocyanide \(\mathrm{C_6H_5CH_2NC}\) (B)."))

q(26, COORD,
  p("The highest value of the calculated spin only magnetic moment (in BM) among all the transition metal complexes is -"),
  opts("6.93", "5.92", "4.90", "3.87"),
  ["B"],
  p("A metal complex can contain a maximum of 5 unpaired electrons in the d-subshell of the metal.",
    r"\(\mu = \sqrt{n(n+2)}\) BM, n = number of unpaired \(e^-\)",
    r"n = 5",
    r"\(\mu = \sqrt{5(5+2)}\) BM = \(\sqrt{35}\) = 5.92 BM",
    r"Ex. \(\mathrm{Mn^{2+}}\) complex"))

q(27, "Solutions",
  p(r"A solution of sodium sulfate contains 92 g of \(\mathrm{Na^+}\) ions per kilogram of water. The molality of \(\mathrm{Na^+}\) ions in that solution in mol kg\(^{-1}\) is :"),
  opts("8", "4", "12", "16"),
  ["B"],
  p(r"\(m = \dfrac{\text{moles of Na}^+}{\text{mass of H}_2\text{O in kg}} = \dfrac{92/23}{1} = 4\ m\)"))

q(28, "Chemistry in Everyday Life",
  p("The correct match between Item-I and Item-II is :",
    '<table><tr><th></th><th>Item-I (drug)</th><th></th><th>Item-II (test)</th></tr>'
    '<tr><td>(A)</td><td>Chloroxylenol</td><td>(P)</td><td>Carbylamine test</td></tr>'
    '<tr><td>(B)</td><td>Norethindrone</td><td>(Q)</td><td>Sodium hydrogen carbonate test</td></tr>'
    '<tr><td>(C)</td><td>Sulphapyridine</td><td>(R)</td><td>Ferric chloride test</td></tr>'
    '<tr><td>(D)</td><td>Penicillin</td><td>(S)</td><td>Bayer\'s test</td></tr></table>'),
  opts(r"A \(\rightarrow\) R ; B \(\rightarrow\) S ; C \(\rightarrow\) P ; D \(\rightarrow\) Q",
       r"A \(\rightarrow\) Q ; B \(\rightarrow\) P ; C \(\rightarrow\) S ; D \(\rightarrow\) R",
       r"A \(\rightarrow\) Q ; B \(\rightarrow\) S ; C \(\rightarrow\) P ; D \(\rightarrow\) R",
       r"A \(\rightarrow\) R ; B \(\rightarrow\) P ; C \(\rightarrow\) S ; D \(\rightarrow\) Q"),
  ["A"],
  p(img(28, 27, (190, 105, 1000, 740),
        "Table matching drug structures with tests. (A) Chloroxylenol, a phenol ring with OH, two CH3 groups and Cl, matches (R) Ferric chloride test. (B) Norethindrone, a steroid with a ketone, OH and a C triple bond CH group, matches (S) Bayer's test (unsaturation test). (C) Sulphapyridine, H2N-C6H4-SO2-NH-pyridyl, matches (P) Carbylamine test. (D) Penicillin, a beta-lactam fused to a thiazolidine ring with COOH, matches (Q) NaHCO3")))

at(27)

q(29, "Hydrogen",
  p("The isotopes of hydrogen are :"),
  opts("Protium and deuterium only", "Protium, deuterium and tritium", "Deuterium and tritium only", "Tritium and protium only"),
  ["B"],
  p("Protium, deuterium and tritium are isotopes of hydrogen."))

q(30, PB,
  p("Aluminium is usually found in +3 oxidation state. In contrast, thallium exists in +1 and +3 oxidation states. This is due to -"),
  opts("diagonal relationship", "lanthanoid contraction", "inert pair effect", "lattice effect"),
  ["C"],
  p("Due to inert pair effect."))

paper.save()
