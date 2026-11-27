"""23 Jan 2026 Shift 1, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 26-37)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(51, "Structure of Atom",
  p("Which of the following statements regarding the energy of the stationary state is true in the following one-electron system ?"),
  opts(r"\(-1.09 \times 10^{-18}\) J for second orbit of H atom.", r"\(+2.18 \times 10^{-18}\) J for second orbit of \(\mathrm{He^+}\) ion",
       r"\(+8.72 \times 10^{-18}\) J for first orbit of \(\mathrm{He^+}\) ion", r"\(-2.18 \times 10^{-18}\) J for third orbit of \(\mathrm{Li^{2+}}\) ion"),
  ["D"],
  p(r"\(E_n = -2.18 \times 10^{-18}\frac{Z^2}{n^2}\) J/ atom.",
    r"For 3<sup>rd</sup> orbit of \(\mathrm{Li^{+2}}\) ion \(= -2.18 \times 10^{-18} \times \frac{3^2}{3^2} = -2.18 \times 10^{-18}\) J."))

q(52, "Solutions",
  p(r"Which one of the following graphs accurately represents the plot of partial pressure of \(\mathrm{CS_2}\) vs its mole fraction in a mixture of acetone and \(\mathrm{CS_2}\) at constant temperature ?"),
  [{"label": "A", "body": img(52, 26, (218, 825, 482, 1095), "partial pressure of CS2 against its mole fraction: concave curve above the Raoult's law line, below the Henry's law line, ending at p°CS2")},
   {"label": "B", "body": img(52, 26, (655, 808, 912, 1095), "vapour pressure diagram: both partial pressure curves and the total pressure curve sag below the Raoult's law lines")},
   {"label": "C", "body": img(52, 26, (218, 1128, 482, 1398), "vapour pressure diagram with straight lines only: ideal Raoult's law behaviour")},
   {"label": "D", "body": img(52, 26, (655, 1118, 912, 1398), "vapour pressure diagram: partial pressure curves and the total pressure curve bulge above the Raoult's law lines")}],
  ["A"],
  p(r"Mixture of \(\mathrm{CS_2}\) and \(\mathrm{CH_3{-}CO{-}CH_3}\) show positive deviation",
    r"\(P_{\mathrm{CS_2}} \gt P^\circ_{\mathrm{CS_2}} \cdot X_{\mathrm{CS_2}}\)"))

at(27)

q(53, "Classification of Elements and Periodicity in Properties",
  p(r"The correct trend in the first ionization enthalpies of the elements in the 3<sup>rd</sup> period of periodic table is:"),
  opts(r"Al &lt; Si &lt; S &lt; P &lt; Cl", r"Al &lt; S &lt; P &lt; Si &lt; Cl", r"Si &lt; S &lt; Al &lt; P &lt; Cl", r"S &lt; Si &lt; Al &lt; P &lt; Cl"),
  ["A"],
  p("In general on moving from left to right in a period ionization energy increases as <b>Zeff</b> increases.",
    "Al &lt; Si &lt; S &lt; P &lt; Cl",
    "(Ionisation energy of phosphorus is more because of half filled stable configuration)"))

q(54, "Haloalkanes and Haloarenes",
  p(img(54, 27, (185, 530, 575, 655), "X: PhCH(Br)CH3 converted (?) to Y: PhCH2COOH"),
    "The correct sequence of reagents for the above conversion of X to Y is :"),
  opts(r"(i) NaOH (aq) (ii) Jones reagent (iii) \(\mathrm{H_3O^+}\)", r"(i) \(\mathrm{B_2H_6/H_2O_2}\) (ii) NaOEt (iii) Jones reagent",
       r"(i) Jones reagent (ii) NaOEt (iii) Hot \(\mathrm{KMnO_4/KOH}\)", r"(i) NaOEt (ii) \(\mathrm{B_2H_6/H_2O_2}\) (iii) Jones reagent"),
  ["D"],
  p(img(54, 27, (185, 900, 640, 1115), "PhCH(Br)CH3 with NaOEt gives styrene; B2H6/H2O2 gives PhCH2CH2OH; CrO3/H+ gives PhCH2COOH")))

q(55, "Electrochemistry",
  p(r"In the given electrochemical cell, \(\mathrm{Ag(s)|AgCl(s)|FeCl_2(aq), FeCl_3(aq)|Pt(s)}\) at 298 K, the cell potential ( \(E_{cell}\) ) will increase when :",
    r"(A) Concentration of \(\mathrm{Fe^{2+}}\) is increased.",
    r"(B) Concentration of \(\mathrm{Fe^{3+}}\) is decreased",
    r"(C) Concentration of \(\mathrm{Fe^{2+}}\) is decreased",
    r"(D) Concentration of \(\mathrm{Fe^{3+}}\) is increased",
    r"(D) Concentration of \(\mathrm{Cl^-}\) is increased",
    "Choose the correct answer from the options given below:"),
  opts("A and B only", "A and E only", "B only", "C, D and E only"),
  ["D"],
  p(r"\(\mathrm{Cl^-_{aq} + Ag_{(S)} + Fe^{+3}_{aq} \rightarrow Fe^{+2}_{aq} + AgCl_{(S)}}\)",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.059}{1}\log\frac{\left[\mathrm{Fe^{2+}}\right]}{\left[\mathrm{Cl^-}\right]\left[\mathrm{Fe^{3+}}\right]}\)"),
  note="The fifth statement is printed as (D) again; it is statement (E), the one the options refer to.")

at(28)

q(56, "Aldehydes, Ketones and Carboxylic Acids",
  p("' x ' is the product which is obtained from propanenitrile and stannous chloride in the presence of hydrochloric acid followed by hydrolysis. ' y ' is the product which is obtained from the but-2-ene by the ozonolysis followed by hydrolysis. From the following, which product is not obtained when one mole of ' x ' and one mole of ' y ' react with each other in the presence of alkali followed by heating?"),
  opts("2-Methylbut-2-enal", "Pent-2-enal", "2-Methylpent-2-enal", "3-Methylbut-2-enal"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}C{\equiv}N \xrightarrow[H_3O^{\oplus}]{SnCl_2/HCl} CH_3{-}CH_2{-}CHO}\) Propanal (X)",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_3 \xrightarrow{Ozonolysis} CH_3{-}CHO}\) Ethanal (Y) (from But-2-ene)",
    r"\(\mathrm{(X) + (Y) \xrightarrow[\Delta]{NaOH}}\) 3-Methylbut-2-enal (Not formed)",
    r"\(\mathrm{CH_3{-}CH_2{-}CHO + CH_3{-}CHO \xrightarrow[\Delta]{NaOH}}\)",
    r"\(\mathrm{CH_3{-}CH_2{-}CH{=}C(CH_3){-}CHO}\) 2-Methylpent-2-enal + \(\mathrm{CH_3{-}CH{=}CH{-}CHO}\) But-2-enal",
    r"+ \(\mathrm{CH_3{-}CH{=}C(CH_3){-}CHO}\) 2-Methylbut-2-enal",
    r"\(\mathrm{CH_3{-}CH_2{-}CH{=}CH{-}CHO}\) Pent-2-enal"))

at(29)

q(57, "Amines",
  p("Consider the following sequence of reactions.",
    img(57, 29, (185, 140, 620, 300), "4-nitrotoluene with (i) Sn, HCl/Δ (ii) pH neutralisation gives (A); (i) (CH3CO)2O (ii) Br2/AcOH gives (B)"),
    "Assuming that the reaction proceeds to completion, then 137 mg of 4-nitrotoluene will produce ____ mg of B .",
    r"(Given molar mass in g mol<sup>-1</sup> H : 1, C : 12, N : 14, O : 16, Br : 80 )"),
  opts("301", "146", "228", "208"),
  ["C"],
  p(img(57, 29, (185, 495, 575, 1075), "4-nitrotoluene (137 mg) reduced to p-toluidine (A), acetylated to 4-methylacetanilide, brominated to 2-bromo-4-methylacetanilide (B), mass of B 228 g/mol"),
    r"Mole \(= \frac{137 \times 10^{-3}}{137} = 0.001\) mole",
    "Mole of product = 0.001 mole",
    r"Mass of product \(= 0.001 \times 228\) gm",
    "= 0.228 gm = 228 mg"))

q(58, "Thermodynamics",
  p(r"A cup of water at \(5^\circ\)C (system) is placed in a microwave oven and the oven is turned on for one minute during which, the water begins to boil. Which of the following option is true?"),
  opts(r"q = +ve, w = 0, \(\Delta U\) = &minus;ve", r"q = +ve, w = &minus;ve, \(\Delta U\) = +ve",
       r"q = &minus;ve, w = &minus;ve, \(\Delta U\) = &minus;ve", r"q = +ve, w = &minus;ve, \(\Delta U\) = &minus;ve"),
  ["B"],
  p(r"\(\mathrm{\underset{5^\circ C}{H_2O(\ell)} \rightarrow \underset{100^\circ C}{H_2O(\ell)} \rightleftharpoons \underset{100^\circ C}{H_2O(g)}}\)",
    "due to expansion",
    "w = &minus;ve",
    r"as heat is given to system so q = +ve and internal energy of gas will be more than internal energy of liquid so \(\Delta U\) = +ve"))

at(30)

q(59, "Coordination Compounds",
  p("Given below are two statements :",
    r"Statement I : \(\mathrm{[CoBr_4]^{2-}}\) ion will absorb light of lower energy than \(\mathrm{[CoCl_4]^{2-}}\) ion.",
    r"Statement II : In \(\mathrm{[CoI_4]^{2-}}\) ion, the energy separation between the two set of d-orbitals is more than \(\mathrm{[CoCl_4]^{2-}}\) ion.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["B"],
  p("Statement 1 (True)",
    r"Strength of ligand : \(\mathrm{Cl^- \gt Br^-}\)",
    r"\(\Delta_t : \mathrm{[CoCl_4]^{2-} \gt [CoBr_4]^{2-}}\)",
    r"\(E_{absorbed} : \mathrm{[CoCl_4]^{2-} \gt [CoBr_4]^{2-}}\)",
    "Statement 2 (False)",
    r"Strength of ligand : \(\mathrm{I^- \lt Cl^-}\)",
    r"\(\Delta_t : \mathrm{[CoI_4]^{2-} \lt [CoCl_4]^{2-}}\)"))

q(60, "Hydrocarbons",
  p(r"But-2-yne and hydrogen (one mole each) are separately treated with (i) Pd/C and (ii) Na/ liq. \(\mathrm{NH_3}\) to give the products X and Y respectively.",
    img(60, 30, (185, 1035, 465, 1180), "But-2-yne + H2 gives X with Pd/C and Y with Na/liq. NH3"),
    "Identify the incorrect statements.",
    "A. X and Y are stereoisomers.",
    "B. Dipole moment of X is zero",
    "C. Boiling point of X is higher than Y .",
    r"D. X and Y react with \(\mathrm{O_3/Zn + H_2O}\) to give different products.",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "B and D only", "A and B only", "A and C only"),
  ["B"],
  p(img(60, 31, (185, 160, 575, 490), "but-2-yne gives cis-but-2-ene (X) with Pd/C and trans-but-2-ene (Y) with Na/NH3(l)"),
    r"Dipole moment \(x \ne 0\)",
    r"\(\mathrm{\underset{(Cis/Trans)}{But{-}2{-}ene} \xrightarrow[(ii)Zn/H_2O]{(i)O_3} \underset{(Acetaldehyde)}{2CH_3{-}CHO}}\)"))

at(31)

q(61, "Structure of Atom",
  p("Given,",
    r"(A) n = 5, \(m_l = -1\)",
    r"(B) n = 3, l = 2, \(m_l = -1\), \(m_s = +\frac{1}{2}\)",
    "The maximum number of electron(s) in an atom that can have the quantum numbers as given in (A) and (B) respectively are :"),
  opts("26 and 1", "4 and 1", "2 and 4", "8 and 1"),
  ["D"],
  p("(A) n = 5",
    r"l = 0 \(m_l = 0\)",
    r"l = 1 \(m_l = -1, 0, 1 \Rightarrow\) 2 electrons",
    r"l = 2 \(m_l = -2, -1, 0, 1, 2 \Rightarrow\) 2 electrons",
    r"l = 3 \(m_l = -3, -2, -1, 0, 1, 2, 3 \Rightarrow\) 2 electrons",
    r"l = 4 \(m_l = -4, -3, -2, -1, 0, 1, 2, 3, 4 \Rightarrow\) 2 electrons",
    "Total number of electrons = 8",
    r"(B) n = 3, l = 2, \(m_l = -1\), \(m_s = +1/2 \Rightarrow\) only 1 electron is possible"))

q(62, "Hydrocarbons",
  p("Consider the following compounds",
    img(62, 31, (185, 1065, 410, 1180), "a: chlorobenzene, b: nitrobenzene, c: anisole"),
    "Arrange these compounds in the increasing order of reactivity with nitrating mixture."),
  opts("c &lt; a &lt; b", "b &lt; c &lt; a", "c &lt; b &lt; a", "b &lt; a &lt; c"),
  ["D"],
  p(r"In Ph&minus;OMe, &minus;OMe is a electron donor group (+M).",
    r"Ph&minus;\(\mathrm{NO_2}\), &minus;\(\mathrm{NO_2}\) is a strong withdrawing group (&minus;M).",
    r"Ph&minus;Cl, &minus;Cl is a electron withdrawing group."))

at(32)

q(63, "Coordination Compounds",
  p("The statements that are incorrect about the nickel (II) complex of dimethylglyoxime are :",
    "A. It is red in colour",
    "B. It has a high solubility in water at pH = 9",
    "C. The Ni ion has two unpaired d-electrons",
    r"D. The N &minus; Ni &minus; N bond angle is almost close to \(90^\circ\)",
    "E. The complex contains four five-membered metallacycles (metal containing rings)",
    "Choose the correct answer from the options given below:"),
  opts("C and E only", "A, D and B only", "B, C and E only", "C and D only"),
  ["C"],
  p(img(63, 32, (190, 415, 925, 680), "NiCl2 + 2NH4OH + 2 dimethylglyoxime gives the square planar red Ni(dmg)2 complex with two O-H...O hydrogen bonds, + 2NH4Cl + 2H2O"),
    "In the above complex, Ni is present in +2 oxidation number.",
    "A) It is rosy red ppt",
    "B) It is precipitated in basic medium",
    r"C) \(\mathrm{Ni^{+2}}\) : 3d<sup>8</sup>",
    r"Hybridisation : \(dsp^2\)",
    r"Unpaired \(e^-\) = 0",
    "Geometry : Square planar",
    r"D) N &minus; Ni &minus; N Bond angle is close to \(90^\circ\)",
    "E) 2 five membered metal containing rings are formed."))

q(64, "Biomolecules",
  p("From the given following (A to D) cyclic structures, those which will not react with Tollen's reagent are :",
    img(64, 32, (195, 1020, 565, 1370), "four cyclic sugars: (A) pyranose with anomeric OH, (B) pyranose with anomeric OCH3, (C) furanose with anomeric OCH3, (D) pyranose with anomeric OH")),
  opts("B and D", "A and D", "A and B", "B and C"),
  ["D"],
  p("Compound in option (B) and (C) are acetals (i.e. not having anomeric -OH ). Hence they do not give Tollen's test."))

at(33)

q(65, "Chemical Bonding and Molecular Structure",
  p(r"Identify the molecule (X) with maximum number of lone pairs of electrons (obtained using Lewis dot structure) among \(\mathrm{HNO_3, H_2SO_4, NF_3}\) and \(\mathrm{O_3}\). Choose the correct bond angle made by the central atom of the molecule (X)."),
  opts(r"\(120^\circ\)", r"\(107^\circ\)", r"\(102^\circ\)", r"\(116^\circ\)"),
  ["C"],
  p(img(65, 33, (185, 455, 545, 560), "Lewis structure of NF3, hybridization sp3"),
    r"Number of lone pair in \(\mathrm{NF_3}\) = 10",
    r"Bond angle in \(\mathrm{NF_3} \approx 102^\circ\)"))

q(66, "Practical Chemistry",
  p("Match List-I with List-II.",
    "<table><tr><th colspan=\"2\">List-I<br>Functional group (detection)</th><th colspan=\"2\">List-II<br>Change observed during detection</th></tr>"
    "<tr><td>A.</td><td>Unsaturation (Baeyer's test)</td><td>I.</td><td>Red colour Appears</td></tr>"
    "<tr><td>B.</td><td>Alcoholic group (Ceric ammonium nitrate test)</td><td>II.</td><td>Silver mirror appears</td></tr>"
    "<tr><td>C.</td><td>Aldehyde group (Tollen's reagent)</td><td>III.</td><td>Violet colour appears</td></tr>"
    r"<tr><td>D.</td><td>Phenolic group ( \(\mathrm{FeCl_3}\) test)</td><td>IV.</td><td>Discharge of pink colour</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III", "A-IV, B-III, C-II, D-I"),
  ["C"],
  p("(A) - IV, (B)-I, (C)-II, (D)-III"))

q(67, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements :",
    "Statement-I : Sublimation is used for the separation and purification of compounds with low melting point.",
    "Statement-II : The boiling point of a liquid increases as the external pressure is reduced.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement-I is false but Statement-II is true.", "Statement-I is true but Statement-II is false.",
       "Both Statement-I and Statement-II are true.", "Both Statement-I and Statement-II are false."),
  ["D"],
  p("Theory based"))

at(34)

q(68, "Amines",
  p("Compound ' P ' undergoes the following sequence of reactions :",
    img(68, 34, (185, 140, 560, 240), "P with (i) NH3 (ii) Δ gives Q; Q with (i) KOH, Br2 (ii) CHCl3, KOH (alc), Δ gives cyclohexyl isocyanide"),
    "'P ' is :"),
  [{"label": "A", "body": img(68, 34, (218, 300, 392, 392), "cyclohexylacetaldehyde, C6H11CH2CHO")},
   {"label": "B", "body": img(68, 34, (430, 285, 590, 392), "cyclohexanecarboxylic acid, C6H11COOH")},
   {"label": "C", "body": img(68, 34, (650, 282, 800, 392), "1-cyclohexylpropan-1-one, C6H11COCH2CH3")},
   {"label": "D", "body": img(68, 34, (866, 285, 1035, 392), "cyclohexanecarboxamide, C6H11CONH2")}],
  ["B"],
  p(img(68, 34, (185, 475, 800, 615), "cyclohexanecarboxylic acid with (i) NH3 (ii) Δ gives cyclohexanecarboxamide; (i) KOH, Br2 (ii) CHCl3, KOH (alc.), Δ gives cyclohexyl isocyanide")))

q(69, "The p-Block Elements",
  p("The correct statements from the following are :",
    "(A) Ionic radii of trivalent cations of group 13 elements decreases down the group.",
    "(B) Electronegativity of group 13 elements decreases down the group.",
    "(C) Among the group 13 elements, Boron has highest first ionisation enthalpy.",
    "(D) The trichloride and triiodide of group 13 elements are covalent in nature.",
    "Choose the correct answer from the options given below :"),
  opts("A and C only", "A and D only", "C and D only", "B and D only"),
  ["C"],
  p(r"(A) \(\mathrm{B^{+3} \lt Al^{+3} \lt Ga^{+3} \lt In^{+3} \lt Tl^{+3}}\) : ionic size",
    "(B) B &gt; Tl &gt; In &gt; Ga &gt; Al : EN",
    "(C) B &gt; Tl &gt; Ga &gt; Al &gt; In : IE",
    r"(D) Trichlorides and triiodides of group 13<sup>th</sup> elements are covalent in nature"))

q(70, "Equilibrium",
  p(r"Consider the general reaction given below at 400 K",
    r"\(\mathrm{xA(g) \rightleftharpoons yB(g)}\)",
    r"The values of \(K_p\) and \(K_c\) are studied under the same condition of temperature but variation in x and y .",
    r"(i) \(K_p = 85.87\) and \(K_c = 2.586\) appropriate units",
    r"(ii) \(K_p = 0.862\) and \(K_c = 28.62\) appropriate units",
    "The value of x and y in (i) and (ii) respectively are:"),
  opts("(i) 3,1 ; (ii) 3,1", "(i) 4, 1 ; (ii) 4, 1", "(i) 1,3 ; (ii) 2,1", "(i) 1, 2 ; (ii) 2, 1"),
  ["D"],
  p(r"For reaction (i) : \(K_p \gt K_C\)",
    r"\(\Delta n_g \gt 0\)",
    r"\(y - x \gt 0\).",
    r"\(85.87 = 2.586(0.0821 \times 400)^{y-x}\)",
    r"Solving \(y - x \simeq 1\)",
    r"For reaction (ii) : \(K_p \lt K_C\)",
    r"\(y - x \lt 0\)."))

at(35)

q(71, "Chemical Kinetics",
  p(r"For the thermal decomposition of reaction AB(g) , the following is constructed.",
    img(71, 35, (480, 530, 745, 685), "[AB]/M against time/s: straight line falling from 0.6 at t = 0 through 0.55 at 100 s and 0.5 at 200 s"),
    "The half life of the reaction is ' x ' min.",
    "x = ____ min. (Nearest integer)"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\([AB]_0 - [AB]_t = kt\)",
    r"\(0.60 - 0.55 = k(100)\)",
    r"\(k = 5 \times 10^{-4}\)",
    r"Half life \((t_{1/2}) = \frac{[AB]_0}{2k}\)",
    r"\(= \frac{0.60}{2 \times 5 \times 10^{-4}}\)",
    "= 600sec",
    "= 10 min"))

q(72, "Equilibrium",
  p("For the following gas phase equilibrium reaction at constant temperature,",
    r"\(\mathrm{NH_3(g) \rightleftharpoons \frac{1}{2}N_2(g) + \frac{3}{2}H_2(g)}\)",
    r"If the total pressure is \(\sqrt{3}\) atm and the pressure equilibrium constant \((K_p)\) is 9 atm , then the degree of dissociation is given as \(\left(x \times 10^{-2}\right)^{-1/2}\).",
    "The value of x is ____ (Nearest integer)"),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(\mathrm{NH_{3(g)} \rightleftharpoons \frac{1}{2}N_{2(g)} + \frac{3}{2}H_{2(g)}}\)",
    r"t = 0: 1mole, &ndash;, &ndash;",
    r"\(t = t_{eq}\): \(1 - \alpha\), \(\alpha/2\), \(3\alpha/2\)",
    r"\(k_p = \frac{\left(\frac{\alpha}{2}\right)^{1/2}\left(\frac{3\alpha}{2}\right)^{3/2}}{(1 - \alpha)}\left[\frac{P_T}{1 + \alpha}\right]^1\) \(\left[\because P_T = \sqrt{3} \text{ atm}\right]\)",
    r"\(9 = \frac{\left(\frac{\alpha}{2}\right)^{1/2}\left(\frac{3\alpha}{2}\right)^{3/2}}{(1 - \alpha)} \times \frac{(3)^{1/2}}{1 + \alpha}\)",
    r"\(9 = \frac{9\left(\frac{\alpha}{2}\right)^2}{1 - \alpha^2}\)",
    r"\(1 - \alpha^2 = \frac{\alpha^2}{4}\)",
    r"\(\frac{5\alpha^2}{4} = 1\)",
    r"\(\alpha^2 = 0.8\)",
    r"\(\alpha = (0.8)^{1/2}\)",
    r"\(\alpha = \left[\frac{1}{0.8}\right]^{-1/2}\)",
    r"\(\alpha = \left[125 \times 10^{-2}\right]^{-1/2}\)",
    "x = 125."))

at(36)

q(73, "Some Basic Concepts of Chemistry",
  p(r"x mg of pure HCl was used to make an aqueous solution. 25.0 mL of 0.1M \(\mathrm{Ba(OH)_2}\) solution is used when the HCl solution was titrated against it. The numerical value of x is ____ \(\times 10^{-1}\). (Nearest integer)",
    r"Given : Molar mass of HCl and \(\mathrm{Ba(OH)_2}\) are 36.5 and 171.0 g mol<sup>-1</sup> respectively."),
  [],
  {"value": 1825, "tolerance": 0},
  p(r"\(\mathrm{Ba(OH)_{2(aq)} + 2HCl_{(aq)} \rightarrow BaCl_{2(aq)} + 2H_2O_{(\ell)}}\)",
    "2.5 m mole &nbsp; 5 m mole",
    r"wt of HCl \(= 5 \times 36.5\) (milligram)",
    "= 182.5 (milligram)",
    "Hence x = 1825."))

at(37)

q(74, "Haloalkanes and Haloarenes",
  p(r"Consider all the structural isomers with molecular formula \(\mathrm{C_5H_{11}Br}\) are separately treated with KOH (aq) to give respective substitution products, without any rearrangement. The number of products which can exhibit optical isomerism from these is ____ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(74, 37, (185, 240, 575, 950), "the eight structural isomers of C5H11Br and their alcohols with aq. KOH; pentan-2-ol, 2-methylbutan-1-ol and 3-methylbutan-2-ol marked as showing optical isomers"),
    "As per the language given and considering the condition we are going with answer 3 and considering both active isomers we will be giving 6 too."),
  status="NEEDS_REVIEW",
  key="Career Point answer key (printed as [3, 6])",
  note="Career Point gives 3, and also 6 if both enantiomers of each chiral alcohol are counted. Three of the eight alcohols are chiral; check NTA's final key for whether 6 was also accepted.")

q(75, "Coordination Compounds",
  p(r"The crystal field splitting energy of \(\mathrm{[Co(oxalate)_3]^{3-}}\) complex is ' n ' times that of the \(\mathrm{[Cr(oxalate))_3]^{3-}}\) complex. Here ' n ' is ____ . [Assume \(\Delta_0 \gg P\) ]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Pairing energy neglected w.r.t. \(\Delta_0\)",
    r"\(\mathrm{[Co(ox)_3]^{3-}}\) : \(\mathrm{Co^{+3}}\) : \(d^6\); \(t_{2g}^{2,2,2}e_g^{0,0}\)",
    r"CFSE \(= 6 \times (-0.4\Delta_0) = -2.4\Delta_0\)",
    r"\(\mathrm{[Cr(ox)_3]^{3-}}\) : \(\mathrm{Cr^{+3}}\) : \(d^3\); \(t_{2g}^{1,1,1}e_g^{0,0}\)",
    r"CFSE \(= 3 \times (-0.4\Delta_0) = -1.2\Delta_0\)",
    r"\(\frac{(\text{CFSE})_{\mathrm{Co^{+3}}}}{(\text{CFSE})_{\mathrm{Cr^{+3}}}} = 2\)"),
  note="The question prints [Cr (oxalate))3]3− with a stray bracket. The answer compares CFSE values, treating Δ0 of the two complexes as equal.")

paper.save()
