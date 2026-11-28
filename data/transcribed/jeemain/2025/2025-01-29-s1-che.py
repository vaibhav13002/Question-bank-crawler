"""29 Jan 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The steam volatile compounds among the following are:",
    img(51, 3, (170, 200, 1040, 290), "(A) 2-nitrophenol, (B) 2-nitroaniline, (C) 4-aminophenol, (D) 4-aminophenol drawn with HO on the left"),
    "Choose the correct answer from the options given below:"),
  opts("(A) and (B) only", "(A) and (C) only", "(B) and (D) only", "(A), (B) and (C) only"),
  ["A"],
  p("Due to intra molecular H-bonding in A &amp; B."))

q(52, "Electrochemistry",
  p("The standard reduction potential values of some of the p-block ions are given below. Predict the one with the strongest oxidising capacity."),
  opts(r"\(E^\circ_{\mathrm{Sn^{4+}/Sn^{2+}}} = +1.15\) V",
       r"\(E^\circ_{\mathrm{Pb^{4+}/Pb^{2+}}} = +1.67\) V",
       r"\(E^\circ_{\mathrm{Al^{3+}/Al}} = -1.66\) V",
       r"\(E^\circ_{\mathrm{Tl^{3+}/Tl}} = +1.26\) V"),
  ["B"],
  p(r"Oxidising agent is itself reduced and as S.R.P↑; Tendency to get reduced↑; Tendency of oxidising behaviour↑. Hence \(\mathrm{Pb^{4+}}\) is best Oxidising agent."))

q(53, "Biomolecules",
  p("Match List - I with List - II.",
    r"<table><tr><th colspan='2'>List - I<br>(Carbohydrate)</th><th colspan='2'>List - II<br>(Linkage Source)</th></tr>"
    r"<tr><td>(A)</td><td>Amylose</td><td>(I)</td><td>\(\beta\)-\(\mathrm{C_1}\)–\(\mathrm{C_4}\), plant</td></tr>"
    r"<tr><td>(B)</td><td>Cellulose</td><td>(II)</td><td>\(\alpha\)-\(\mathrm{C_1}\)–\(\mathrm{C_4}\), animal</td></tr>"
    r"<tr><td>(C)</td><td>Glycogen</td><td>(III)</td><td>\(\alpha\)-\(\mathrm{C_1}\)–\(\mathrm{C_4}\), \(\alpha\)-\(\mathrm{C_1}\)–\(\mathrm{C_6}\), plant</td></tr>"
    r"<tr><td>(D)</td><td>Amylopectin</td><td>(IV)</td><td>\(\alpha\)-\(\mathrm{C_1}\)–\(\mathrm{C_4}\), plant</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A) – (IV), (B) – (I), (C) – (II) ; (D) – (III)", "(A) – (II), (B) – (III), (C) – (I) ; (D) – (IV)",
       "(A) – (IV), (B) – (I), (C) – (III) ; (D) – (II)", "(A) – (III), (B) – (II), (C) – (I) ; (D) – (IV)"),
  ["A"],
  p("Conceptual."))

q(54, "The d- and f-Block Elements",
  p("The correct options with order of melting points of the pairs (Mn, Fe), (Tc, Ru) and (Re, Os) is :"),
  opts(r"Mn \(\lt\) Fe, Tc \(\lt\) Ru and Os \(\lt\) Re", r"Fe \(\lt\) Mn, Ru \(\lt\) Tc and Os \(\lt\) Re",
       r"Mn \(\lt\) Fe, Tc \(\lt\) Ru and Re \(\lt\) Os", r"Fe \(\lt\) Mn, Ru \(\lt\) Tc and Re \(\lt\) Os"),
  ["A"],
  None)

q(55, "Coordination Compounds",
  p(r"The correct increasing order of stability of the complexes based on \(\Delta_0\) value is :",
    r"I. \(\mathrm{[Mn(CN)_6]^{3-}}\) &nbsp; II. \(\mathrm{[Co(CN)_6]^{4-}}\) &nbsp; III. \(\mathrm{[Fe(CN)_6]^{4-}}\) &nbsp; IV. \(\mathrm{[Fe(CN)_6]^{3-}}\)"),
  opts(r"I \(\lt\) II \(\lt\) IV \(\lt\) III", r"III \(\lt\) II \(\lt\) IV \(\lt\) I",
       r"IV \(\lt\) III \(\lt\) II \(\lt\) I", r"II \(\lt\) III \(\lt\) I \(\lt\) IV"),
  ["A"],
  p("As C.F.S.E becomes more '–Ve' stability increases.",
    r"\(\mathrm{[Mn(CN)_6]^{3-}}\): O.N. = +3, Mn = \(\mathrm{3d^5 4s^2}\), Mn(+3) = \(\mathrm{3d^4}\), \(t_{2g}^{2,1,1}\,e_g^{0,0}\), C.F.S.E = \(-1.6\Delta_0\)",
    r"\(\mathrm{[Co(CN)_6]^{4-}}\): O.N. = +2, Co = \(\mathrm{3d^7 4s^2}\), Co(+2) = \(\mathrm{3d^7}\), \(t_{2g}^{2,2,2}\,e_g^{1,0}\), C.F.S.E = \(-1.8\Delta_0\)",
    r"\(\mathrm{[Fe(CN)_6]^{4-}}\): Fe = +2, Fe(+2) = \(\mathrm{3d^6}\), \(t_{2g}^{2,2,2}\,e_g^{0,0}\), C.F.S.E = \(-2.4\Delta_0\)",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\): O.N = +3, Fe(+3) = \(\mathrm{3d^5}\), \(t_{2g}^{2,2,1}\,e_g^{0,0}\), C.F.S.E = \(-2.0\Delta_0\)",
    "Hence (1) is correct."),
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Checked: low-spin CFSE I −1.6, II −1.8, IV −2.0, III −2.4 Δ0 gives I < II < IV < III")

at(4)

q(56, "Chemical Kinetics",
  p(r"The reaction \(\mathrm{A_2 + B_2 \rightarrow 2AB}\) follows the mechanism",
    r"\(\mathrm{A_2} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{A + A}\) (fast)",
    r"\(\mathrm{A + B_2} \xrightarrow{k_2} \mathrm{AB + B}\) (slow)",
    r"\(\mathrm{A + B} \longrightarrow \mathrm{AB}\) (fast)",
    "The overall order of the reaction is :"),
  opts("3", "2", "2.5", "1.5"),
  ["D"],
  p("A &amp; B are intermediates from r.d.s.",
    r"\(r = k[\mathrm{A}][\mathrm{B_2}]\) ...(1)",
    r"\(K_{eq} = \frac{k_1}{k_{-1}} = \frac{[\mathrm{A}]^2}{[\mathrm{A_2}]}\)",
    r"or \([\mathrm{A}] = \sqrt{K_{eq}}\,[\mathrm{A_2}]^{1/2}\) ...(2)",
    "Substituting value of [A] from (2) to (1)",
    r"\(r = k\sqrt{K_{eq}}\,[\mathrm{A_2}]^{1/2}[\mathrm{B_2}]\)",
    r"\(r = k'[\mathrm{A_2}]^{1/2}[\mathrm{B_2}]\)",
    "order = 1.5"))

q(57, "Electrochemistry",
  p("The molar conductivity of a weak electrolyte when plotted against the square root of its concentration, which of the following is expected to be observed?"),
  opts("A small increase in molar conductivity is observed at infinite dilution.",
       "Molar conductivity increases sharply with increase in concentration.",
       "Molar conductivity decreases sharply with increase in concentration.",
       "A small decrease in molar conductivity is observed at infinite dilution."),
  ["C"],
  p("For weak electrolyte",
    img(57, 5, (170, 180, 385, 345), "molar conductivity against square root of C: falls steeply at low concentration and then levels off")))

at(5)

q(58, "Electrochemistry",
  p(r"For a \(\mathrm{Mg\,|\,Mg^{2+}(aq)\,||\,Ag^{+}(aq)\,|\,Ag}\) the correct Nernst Equation is :"),
  opts(r"\(E_{cell} = E^\circ_{cell} - \frac{RT}{2F}\ln\frac{[\mathrm{Mg^{2+}}]}{[\mathrm{Ag^{+}}]}\)",
       r"\(E_{cell} = E^\circ_{cell} + \frac{RT}{2F}\ln\frac{[\mathrm{Ag^{+}}]^2}{[\mathrm{Mg^{2+}}]}\)",
       r"\(E_{cell} = E^\circ_{cell} - \frac{RT}{2F}\ln\frac{[\mathrm{Ag^{+}}]}{[\mathrm{Mg^{2+}}]}\)",
       r"\(E_{cell} = E^\circ_{cell} - \frac{RT}{2F}\ln\frac{[\mathrm{Ag^{+}}]^2}{[\mathrm{Mg^{2+}}]}\)"),
  ["B"],
  p(r"\(\mathrm{Mg\,|\,Mg^{2+}_{aq}\,||\,Ag^{+}(aq)\,|\,Ag}\)",
    r"Anode: \(\mathrm{Mg(s) \rightleftharpoons Mg^{2+}_{aq} + 2e^-}\)",
    r"Cathode: \(\mathrm{2Ag^{+}(aq) + 2e^- \rightleftharpoons 2Ag}\)",
    "Overall cell reaction",
    r"\(\mathrm{Mg(s) + 2Ag^{+}(aq) \rightleftharpoons Mg^{2+}_{aq} + 2Ag}\)",
    "Applying Nernst equation.",
    r"\(E_{cell} = E^\circ_{cell} - \frac{RT}{2F}\ln\frac{[\mathrm{Mg^{2+}}]}{[\mathrm{Ag^{+}}]^2}\)",
    r"\(= E^\circ_{cell} + \frac{RT}{2F}\ln\frac{[\mathrm{Ag^{+}}]^2}{[\mathrm{Mg^{2+}}]}\)"))

q(59, "Structure of Atom",
  p(r"If \(a_0\) is denoted as the Bohr radius of hydrogen atom, then what is the de-Broglie wavelength (\(\lambda\)) of the electron present in the second orbit of hydrogen atom? [n : any integer]"),
  opts(r"\(\frac{4\pi a_0}{n}\)", r"\(\frac{2a_0}{n\pi}\)", r"\(\frac{8\pi a_0}{n}\)", r"\(\frac{4n}{\pi a_0}\)"),
  ["C"],
  p(r"For H atom z = 1; \(a_0\) = 0.529 Å; n = 2",
    r"\(2\pi r_2 = 2\lambda\)",
    r"\(\Rightarrow 2\pi \times \frac{0.529 \times 4}{1} = 2\lambda\)",
    r"\(2\pi \times 4a_0 = 2\lambda\)",
    r"\(\lambda = \frac{8\pi a_0}{2}\)",
    "Ans. (1) for n = 1",
    "Ans. (3) for n = 2"),
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Checked: in the 2nd orbit nλ = 2πr2 = 8πa0, so λ = 8πa0/n with n = 2 (= 4πa0)")

at(6)

q(60, "Haloalkanes and Haloarenes",
  p("In the following substitution reaction :",
    img(60, 6, (165, 150, 440, 295), "1,2-dibromo-4-nitrobenzene (one Br para, one Br meta to NO2) with C2H5ONa in C2H5OH gives product P"),
    "Product 'P' formed is:"),
  opts(img(60, 6, (203, 318, 300, 460), "OC2H5 para to NO2, Br meta to NO2"),
       img(60, 6, (412, 318, 520, 460), "1,2-dibromo-4-ethoxybenzene"),
       img(60, 6, (630, 318, 790, 460), "1,2-diethoxy-4-nitrobenzene"),
       img(60, 6, (848, 318, 990, 460), "Br para to NO2, OC2H5 meta to NO2")),
  ["A"],
  p(r"\(\mathrm{S_N2}\)-Ar mechanism."))

q(61, "Coordination Compounds",
  p("Match List-I with List-II.",
    r"<table><tr><th colspan='2'>List - I<br>(Complex)</th><th colspan='2'>List - II<br>(Hybridisation &amp; Magnetic characters)</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{[MnBr_4]^{2-}}\)</td><td>(I)</td><td>\(\mathrm{d^2sp^3}\) &amp; diamagnetic</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{[FeF_6]^{3-}}\)</td><td>(II)</td><td>\(\mathrm{sp^3d^2}\) &amp; paramagnetic</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{[Co(C_2O_4)_3]^{3-}}\)</td><td>(III)</td><td>\(\mathrm{sp^3}\) &amp; diamagnetic</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{[Ni(CO)_4]}\)</td><td>(IV)</td><td>\(\mathrm{sp^3}\) &amp; paramagnetic</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A) – (III), (B) – (I), (C) – (II) ; (D) – (IV)", "(A) – (IV), (B) – (II), (C) – (I) ; (D) – (III)",
       "(A) – (III), (B) – (II), (C) – (I) ; (D) – (IV)", "(A) – (IV), (B) – (I), (C) – (II) ; (D) – (III)"),
  ["B"],
  None)

q(62, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product (P) formed in the following reaction is :",
    img(62, 6, (170, 870, 640, 1012), "ethyl 3-acetyl-5-formylbenzoate with Zn-Hg, HCl gives product P")),
  opts(img(62, 6, (200, 1010, 460, 1150), "ethyl 3-(2-hydroxyethyl)-5-(hydroxymethyl)benzoate"),
       img(62, 6, (705, 1020, 910, 1142), "ethyl 3-ethyl-5-methylbenzoate"),
       img(62, 6, (200, 1155, 420, 1295), "ethyl 3-acetyl-5-(hydroxymethyl)benzoate"),
       img(62, 6, (632, 1180, 870, 1300), "benzene with CH2CH2OH and two CH2OH groups at 1,3,5")),
  ["B"],
  p(img(62, 7, (170, 130, 690, 290), "ethyl 3-acetyl-5-formylbenzoate with Zn-Hg, HCl gives ethyl 3-ethyl-5-methylbenzoate"),
    r"(Clemmenson reduction) It is reduced carbonyl compounds (\(\mathrm{\gt C{=}O}\)) into (\(\mathrm{\gt CH_2}\))."))

at(7)

q(63, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List - I with List - II.",
    "<table><tr><th colspan='2'>List – I<br>(Structure)</th><th colspan='2'>List – II<br>(IUPAC Name)</th></tr>"
    "<tr><td>(A)</td><td>" + img(63, 7, (240, 447, 525, 505), "H3C-CH2-CH(C2H5)-CH2-CH(CH3)-C2H5") + "</td><td>(I)</td><td>4-Methylpent-1-ene</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{(CH_3)_2C(C_3H_7)_2}\)</td><td>(II)</td><td>3-Ethyl-5-methylheptane</td></tr>"
    "<tr><td>(C)</td><td>" + img(63, 7, (232, 543, 332, 584), "skeletal CH2=C(CH3)-CH=CH-CH3") + "</td><td>(III)</td><td>4, 4-Dimethylheptane</td></tr>"
    "<tr><td>(D)</td><td>" + img(63, 7, (232, 587, 332, 632), "skeletal CH2=CH-CH2-CH(CH3)2") + "</td><td>(IV)</td><td>2-Methyl-1,3-pentadiene</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A) – (III), (B) – (II), (C) – (I) ; (D) – (IV)", "(A) – (III), (B) – (II), (C) – (IV) ; (D) – (I)",
       "(A) – (II), (B) – (III), (C) – (I) ; (D) – (IV)", "(A) – (II), (B) – (III), (C) – (IV) ; (D) – (I)"),
  ["D"],
  p("Conceptual."))

q(64, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    r"<strong>Statement (I) :</strong> The radii of isoelectronic species increases in the order. \(\mathrm{Mg^{2+} \lt Na^{+} \lt F^{-} \lt O^{2-}}\).",
    r"<strong>Statement (II) :</strong> The magnitude of electron gain enthalpy of halogen decreases in the order. \(\mathrm{Cl \gt F \gt Br \gt I}\).",
    "In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below:"),
  opts("Both statement I and Statement II are incorrect.", "Both statement I and Statement II are correct.",
       "Statement I is incorrect but Statement II is correct.", "Statement I is correct but Statement II is incorrect"),
  ["B"],
  p(r"<table><tr><th></th><th>\(\mathrm{Mg^{2+}}\)</th><th>\(\mathrm{Na^{+}}\)</th><th>\(\mathrm{F^{-}}\)</th><th>\(\mathrm{O^{2-}}\)</th></tr>"
    "<tr><td>e</td><td>10</td><td>10</td><td>10</td><td>10</td></tr>"
    "<tr><td>p</td><td>12</td><td>11</td><td>9</td><td>8</td></tr></table>",
    "For isoelectronic species as Nuclear charge decreases, size increases.",
    "<table><tr><th>Element</th><th>Cl</th><th>F</th><th>Br</th><th>I</th></tr>"
    r"<tr><td>\(|\Delta H_{eg}|\) kJ/mol</td><td>349</td><td>328</td><td>325</td><td>295</td></tr></table>"))

at(8)

q(65, "Solutions",
  p(r"1.24 g of \(\mathrm{AX_2}\) (molar mass 124 g mol<sup>–1</sup>) is dissolved in 1 kg of water to form a solution with boiling point of 100.0156°C, while 25.4 g of \(\mathrm{AY_2}\) (molar mass 250 g mol<sup>–1</sup>) in 2 kg of water constitutes a solution with a boiling point of 100.0260°C.",
    r"\(K_b(\mathrm{H_2O})\) = 0.52 K kg mol<sup>–1</sup>",
    "Which of the following is correct?"),
  opts(r"\(\mathrm{AX_2}\) is completely unionised while \(\mathrm{AY_2}\) is fully ionised.",
       r"\(\mathrm{AX_2}\) and \(\mathrm{AY_2}\) (both) are completely unionised.",
       r"\(\mathrm{AX_2}\) is fully ionised while \(\mathrm{AY_2}\) is completely unionised.",
       r"\(\mathrm{AX_2}\) and \(\mathrm{AY_2}\) (both) are fully ionised."),
  ["C"],
  p(r"For solution of \(\mathrm{AX_2}\) in water",
    r"Molarity = \(10^{-2}\)",
    r"\((\Delta T_b)_{obs} = 0.0156\)",
    r"\((\Delta T_b)_{obs} = i \times K_b \times\) molarity",
    r"\(0.0156 = i \times 0.52 \times 10^{-2}\)",
    r"\(i = 3\)",
    r"Hence \(\mathrm{AX_2}\) is 100% ionised.",
    r"For solution of \(\mathrm{AY_2}\) in water",
    r"Molarity = \(\frac{25.4/250}{2} = 0.0508\)",
    r"\((\Delta T_b)_{obs} = 0.0260 = i \times K_b \times\) molarity",
    r"\(\frac{0.0260}{0.52 \times 0.0508} = i = 1\)",
    "completely unionised"))

q(66, "Classification of Elements and Periodicity in Properties",
  p(r"An element 'E' has the ionisation enthalpy value of 374 kJ mol<sup>–1</sup>. 'E' reacts with elements A, B, C and D with electron gain enthalpy values of –328, –349, –325 and –295 kJ mol<sup>–1</sup>, respectively. The correct order of the products EA, EB, EC and ED in terms of ionic character is:"),
  opts(r"EA \(\gt\) EB \(\gt\) EC \(\gt\) ED", r"ED \(\gt\) EC \(\gt\) EB \(\gt\) EA",
       r"EB \(\gt\) EA \(\gt\) EC \(\gt\) ED", r"ED \(\gt\) EC \(\gt\) EA \(\gt\) EB"),
  ["C"],
  p("E is metal and A, B, C &amp; D are non-metal.",
    r"For non metals as \(\Delta H_{eg}\) becomes more negative more metallic character also increases."),
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Checked: ionic character of E–X rises with more negative ΔHeg: B (−349) > A (−328) > C (−325) > D (−295)")

q(67, "Thermodynamics",
  p("500 J of energy is transferred as heat to 0.5 mol of argon gas at 298 K and 1.00 atm. The final temperature and the change in internal energy respectively are:"),
  opts("368 K and 500 J", "348 K and 300 J", "378 K and 300 J", "378 K and 500 J"),
  ["D"],
  p(r"For Ar \(n = \frac{1}{2}\)",
    r"\(C_{V,m} = \frac{3}{2}R\)",
    r"\(\Delta E = q_v = 500 = nC_{V,m}\Delta T\)",
    r"so \(\Delta E\) = 500 J",
    r"\(500 = \frac{1}{2} \times \frac{3}{2} \times 8.3 \times \Delta T\)",
    r"\(\frac{2000}{24.9} = \Delta T \approx 80\)",
    r"\(T_2 - 298 = 80\)",
    r"\(T_2 = 378\) K",
    "Ans. (4)"),
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 2)",
  note="Checked: heating at constant volume gives ΔT = 500/(0.5×1.5×8.314) ≈ 80 K, T = 378 K, ΔU = 500 J; the constant-pressure reading gives 346 K, matching no option exactly")

q(68, "Equilibrium",
  p(r"At temperature T, compound \(\mathrm{AB_{2(g)}}\) dissociates as \(\mathrm{AB_{2(g)} \rightleftharpoons AB_{(g)} + \frac{1}{2}B_{2(g)}}\) having degree of dissociation x (small compared to unity). The correct expression for x in terms of \(K_p\) and p is:"),
  opts(r"\(\sqrt[3]{\frac{2K_p}{p}}\)", r"\(\sqrt{K_p}\)", r"\(\sqrt[4]{\frac{2K_p}{p}}\)", r"\(\sqrt[3]{\frac{2K_p^2}{p}}\)"),
  ["D"],
  p(r"<table><tr><th></th><th>\(\mathrm{AB_2(g)}\)</th><th>\(\mathrm{AB(g)}\)</th><th>\(\mathrm{\frac{1}{2}B_2(g)}\)</th></tr>"
    r"<tr><td>Initial moles</td><td>1</td><td>0</td><td>0</td></tr>"
    r"<tr><td>Moles at equ.</td><td>\(1-x\)</td><td>\(x\)</td><td>\(\frac{x}{2}\)</td></tr>"
    r"<tr><td>M.F.</td><td>\(\frac{1-x}{1+\frac{x}{2}}\)</td><td>\(\frac{x}{1+\frac{x}{2}}\)</td><td>\(\frac{x}{2\left(1+\frac{x}{2}\right)}\)</td></tr>"
    r"<tr><td>M.F. (x ≪ 1)</td><td>1</td><td>\(x\)</td><td>\(\frac{x}{2}\)</td></tr>"
    r"<tr><td>P.P</td><td>\(p\)</td><td>\(px\)</td><td>\(\frac{px}{2}\)</td></tr></table>",
    r"\(\Sigma n = 1 + \frac{x}{2}\)",
    r"\(K_p = \frac{px \times \sqrt{\frac{px}{2}}}{p} = \frac{\sqrt{p}\,x^{3/2}}{\sqrt{2}}\)",
    r"\(x^{3/2} = \frac{\sqrt{2}K_p}{\sqrt{p}}\)",
    r"\(x^3 = \frac{2K_p^2}{p}\)",
    r"\(x = \sqrt[3]{\frac{2K_p^2}{p}}\)"),
  note="Solution corrected: source's partial-pressure row and Kp expression were garbled (pB2 = px/2, Kp = px·√(px/2)/p)")

at(9)

q(69, "Some Basic Concepts of Chemistry",
  p("Choose the correct statements.",
    "(A) Weight of a substance is the amount of matter present in it.",
    "(B) Mass is the force exerted by gravity on an object.",
    "(C) Volume is the amount of space occupied by a substance.",
    "(D) Temperatures below 0°C are possible in Celsius scale, but in Kelvin scale negative temperature is not possible.",
    "(E) Precision refers to the closeness of various measurements for the same quantity.",
    "Choose the correct answer from the options given below:"),
  opts("(C), (D) and (E) Only", "(A), (B) and (C) Only", "(A), (D) and (E) Only", "(B), (C) and (D) Only"),
  ["A"],
  p("Mass is the amount of matter present in a substance and weight is the force exerted by gravity on an object, so (A) and (B) are incorrect.",
    "(C), (D) and (E) are correct."),
  note="Solution corrected: source printed Q67's argon working under this question; wrote a short solution")

at(10)

q(70, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Total number of nucleophiles from the following is :",
    r"\(\mathrm{NH_3}\), PhSH, \(\mathrm{(H_3C)_2S}\), \(\mathrm{H_2C{=}CH_2}\), \(\mathrm{^{\ominus}OH}\), \(\mathrm{H_3O^{\oplus}}\), \(\mathrm{(CH_3)_2CO}\), \(\mathrm{(CH_3)_2C{=}NCH_3}\)"),
  opts("4", "5", "7", "6"),
  ["B"],
  p("–ve charge ions &amp; alkene are nucleophiles."))

q(71, "Chemical Bonding and Molecular Structure",
  p(r"The sum of sigma (\(\sigma\)) and pi (\(\pi\)) bonds in Hex-1,3-dien-5-yne is ______."),
  [],
  {"value": 15, "tolerance": 0},
  None)

q(72, "Solutions",
  p(r"If \(\mathrm{A_2B}\) is 30% ionised in an aqueous solution, then the value of van't Hoff factor (i) is ______ \(\times 10^{-1}\)."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\mathrm{A_2B}\) is ternary type of electrolyte",
    r"Hence \(i = 1 + 2\alpha = 1.6\)",
    "Ans. 16.00"))

q(73, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(73, 10, (165, 520, 625, 692), "2-(hydroxymethyl)cyclopentanol with excess CrO3 gives P; P with one mole ethylene glycol, H+ gives Q; Q with (1) CH3MgI in ether (2) H3O+ gives R; R with (1) NaBH4 reduction (2) H2O gives S"),
    "0.1 mole of compound 'S' will weight ______ g.",
    "(Given molar mass in g mol<sup>–1</sup> C : 12, H : 1, O : 16)"),
  [],
  {"value": 13, "tolerance": 0},
  p(img(73, 10, (165, 770, 1070, 958), "CrO3 gives 2-oxocyclopentanecarbaldehyde; ethylene glycol, H+ protects the aldehyde as a dioxolane; CH3MgBr then H3O+ gives 2-hydroxy-2-methylcyclopentanecarbaldehyde; NaBH4 then H2O gives S, 1-methyl-2-(hydroxymethyl)cyclopentanol"),
    "Mw = 130",
    "the weight of 1 mol compound (S) = 130 g",
    "so, the weight of 0.1 mol compound (S) = 13 g"))

q(74, "Amines",
  p("Given below are some nitrogen containing compounds",
    img(74, 10, (165, 1075, 800, 1210), "4-nitroaniline, benzylamine, acetanilide, aniline"),
    "Each of them is treated with HCl separately. 1.0 g of the most basic compound will consume ______ mg of HCl.",
    "(Given molar mass in g mol<sup>–1</sup> C : 12, H : 1, O : 16, Cl : 35.5)"),
  [],
  {"value": 341, "tolerance": 0},
  p(img(74, 11, (165, 128, 560, 240), "benzylamine with HCl gives benzylammonium chloride"),
    r"1 mole of \(\mathrm{Ph{-}CH_2{-}NH_2}\) ≡ 1 mole of HCl",
    r"Molar mass of \(\mathrm{Ph{-}CH_2{-}NH_2}\) = 107 g mol<sup>–1</sup>",
    "Molar mass of HCl = 36.5 g mol<sup>–1</sup>",
    "107 g will react with = 36.5 g HCl",
    r"1 g will react with = \(\frac{36.5}{107}\) g HCl = \(\frac{36.5}{107} \times 10^3\) mg of HCl = 341 mg"))

at(11)

q(75, "The d- and f-Block Elements",
  p(r"The molar mass of the water insoluble product formed from the fusion of chromite ore (\(\mathrm{FeCr_2O_4}\)) with \(\mathrm{Na_2CO_3}\) in presence of \(\mathrm{O_2}\) is ______ g mol<sup>–1</sup>."),
  [],
  {"value": 160, "tolerance": 0},
  p(r"\(\mathrm{4FeO \cdot Cr_2O_3 + 8Na_2CO_3 + 7O_2 \longrightarrow 8Na_2CrO_4 + 2Fe_2O_3 + 8CO_2\uparrow}\)",
    r"\(\mathrm{Na_2CrO_4}\) is water soluble; \(\mathrm{Fe_2O_3}\) is water insoluble, molar mass = 160"))

paper.save()
