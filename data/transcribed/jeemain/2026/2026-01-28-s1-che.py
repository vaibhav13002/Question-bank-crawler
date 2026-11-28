"""28 Jan 2026 Shift 1, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 26-37)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s1-che")
q, img, at = paper.q, paper.img, paper.at


def xy(x, y):
    return (r'<table><tr><th>x</th><th>y</th></tr>'
            f'<tr><td>{x}</td><td>{y}</td></tr></table>')


def ys(y, seq):
    return (r'<table><tr><th>(Y)</th><th>(Sequence)</th></tr>'
            f'<tr><td>{y}</td><td>{seq}</td></tr></table>')


at(26)

q(51, "Thermodynamics",
  p(r"20.0 dm\(^3\) of an ideal gas ' X ' at 600 K and 0.5 MPa undergoes isothermal reversible expansion until pressure of the gas is 0.2 MPa. Which of the following option is correct?",
    r"(Given: log 2 = 0.3010 and log 5 = 0.6989 )"),
  opts(r"w = −9.1 kJ, \(\Delta U = 0\), \(\Delta H = 0\), q = 9.1 kJ",
       r"w = 9.1 J, \(\Delta U = 9.1\) J, \(\Delta H = 0\); q = 0",
       r"w = +4.1 kJ, \(\Delta U = 0\), \(\Delta H = 0\); q = −4.1 kJ",
       r"w = −3.9 kJ, \(\Delta U = 0\), \(\Delta H = 0\); q = 3.9 kJ"),
  ["A"],
  p(r"For isothermal reversible process \(\Delta U = \Delta H = 0\)",
    r"\(W_{iso} = -p_1 v_1 \ln\frac{P_1}{P_2}\)",
    r"\(W_{iso} = -0.5 \times 10^{6} \times 20 \times 10^{-3} \ln\frac{0.5}{0.2}\)",
    r"\(W_{iso} = -0.5 \times 10^{6} \times 20 \times 10^{-3} \times 2.303 \times (.6989 - .3010)\)",
    r"\(W \simeq -9.1\) kJ",
    r"\(q = -W = 9.1\) kJ"))

q(52, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"CORRECT order of stability for the following is \(\mathrm{CH_2{=}CH^-}\), \(\mathrm{CH_3{-}CH_2^-}\), \(\mathrm{CH{\equiv}C^-}\)"),
  opts(r"\(\mathrm{CH_3{-}CH_2^- > CH_2{=}CH^- > CH{\equiv}C^-}\)",
       r"\(\mathrm{CH_2{=}CH^- > CH{\equiv}C^- > CH_3{-}CH_2^-}\)",
       r"\(\mathrm{CH{\equiv}C^- > CH_2{=}CH^- > CH_3{-}CH_2^-}\)",
       r"\(\mathrm{CH{\equiv}C^- > CH_3{-}CH_2^- > CH_2{=}CH^-}\)"),
  ["C"],
  p(r"\(\mathrm{CH_2{=}\overline{C}H}\), \(\mathrm{CH_3{-}\overline{C}H_2}\), \(\mathrm{CH{\equiv}\overline{C}}\)",
    r"Stability \(\propto\) % S",
    "Order of stability",
    r"\(\mathrm{CH{\equiv}\overline{C} > CH_2{=}\overline{C}H > CH_3{-}\overline{C}H_2}\)"))

q(53, "Solutions",
  p(r"At T(K), 2 moles of liquid A and 3 moles of liquid B are mixed. The vapour pressure of ideal solution formed is 320 mm Hg. At this stage, one mole of A and one mole of B are added to the solution. The vapour pressure is now measured as 328.6 mm Hg. The vapour pressure (in mm Hg) of A and B are respectively:"),
  opts("300, 200", "600, 400", "400, 300", "500, 200"),
  ["D"],
  p(r"2 moles of A + 3 moles of B \(\Rightarrow X_A = 2/5,\ X_B = 3/5\)",
    r"\(P_S = X_A P_A^\circ + X_B P_B^\circ\)",
    r"\(320 = P_A^\circ\left(\frac{2}{5}\right) + P_B^\circ\left(\frac{3}{5}\right)\)",
    r"\(2P_A^\circ + 3P_B^\circ = 1600\) ...(I)",
    "Now 1 mole of A &amp; 1 mole of B is added",
    r"\(X_A' = \frac{3}{7},\ X_B' = \frac{4}{7}\)",
    r"\(P_S' = 328.6 = P_A^\circ\left(\frac{3}{7}\right) + P_B^\circ\left(\frac{4}{7}\right)\)",
    r"\(3P_A^\circ + 4P_B^\circ = 2300.2\) ...(II)",
    r"Now eq (I) ×3 − eq (II) ×2",
    r"\(6P_A^\circ + 9P_B^\circ = 4800\)",
    r"\(6P_A^\circ + 8P_B^\circ = 4600.4\)",
    r"\(P_B^\circ \simeq 200\) mm of Hg",
    r"\(P_A^\circ \simeq 500\) mm of Hg"))

at(27)

q(54, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction sequence",
    img(54, 27, (185, 868, 735, 1000), "Compound (x) [76.6% C, 6.38% H, vapour density 47] treated with (i) CO2, NaOH, 120 °C, high pressure, (ii) H3O+ gives compound (y) (major product)"),
    r"Compound (y) develops characteristic colour with neutral \(\mathrm{FeCl_3}\) solution.",
    "Identify the INCORRECT statement from the following for the above sequence."),
  opts("Both compounds x and y will dissolve in NaOH .",
       r"Compound y will dissolve in \(\mathrm{NaHCO_3}\) and evolve a gas.",
       "Compound x is more acidic than compound y .",
       "Both compounds x and y will burn with sooty flame."),
  ["C"],
  p(r"(X) \(\xrightarrow[(2)\,\mathrm{H_3O^+}]{(1)\,\mathrm{CO_2/NaOH}}\) Y<sub>Major</sub>",
    "76.6%C",
    "6.38% H",
    "Vapour Density 47",
    img(54, 28, (185, 135, 668, 410), "Y = salicylic acid (o-hydroxybenzoic acid): gives colour with FeCl3, soluble in NaHCO3, soluble in NaOH; compound (X) is phenol, which with (1) CO2, NaOH, (2) H3O+ gives salicylic acid"),
    "Kolbe Schmitt reaction"))

at(28)

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Method used for separation of mixture of products (A and B ) obtained in the following reaction is:",
    img(55, 28, (185, 500, 592, 622), "benzene treated with Br2/FeBr3, then (i) NaOH, 623 K, 300 atm, (ii) dil HCl, then NO2+, gives A + B")),
  opts("Simple distillation", "sublimation", "steam distillation", "fractional distillation"),
  ["C"],
  None)

q(56, "Equilibrium",
  p(r"Consider a weak base 'B' of \(pK_b = 5.699\). 'x' mL of 0.02 M HCl and 'y' mL of 0.02 M weak base 'B' are mixed to make 100 mL of a buffer of pH 9 at \(25^\circ\)C. The values of ' x ' and ' y ' respectively are:",
    r"[Given: log2 = 0.3010, log3 = 0.4771, log5 = 0.699 ]"),
  opts(xy("11.1", "88.9"), xy("42.7", "57.3"), xy("14.3", "85.7"), xy("85.7", "14.3")),
  ["C"],
  p(r"<table><tr><td></td><td>HCl</td><td>+</td><td>B</td><td>\(\rightarrow\)</td><td>BH<sup>+</sup></td><td>+</td><td>Cl<sup>−</sup></td></tr>"
    r"<tr><td></td><td>0.02 M</td><td></td><td>0.02 M</td><td></td><td></td><td></td><td></td></tr>"
    r"<tr><td></td><td>x ml</td><td></td><td>y ml</td><td></td><td></td><td></td><td></td></tr>"
    r"<tr><td>t<sub>f</sub></td><td>0</td><td></td><td>\(0.02y - 0.02x\)</td><td></td><td>\(0.02x\)</td><td></td><td></td></tr></table>",
    r"\(pOH = pK_b + \log\left[\frac{\text{Salt}}{\text{Base}}\right]\)",
    r"\(5 = 5.699 + \log\left[\frac{\text{Salt}}{\text{Base}}\right]\)",
    r"\(\frac{x}{y - x} = \frac{1}{5}\)",
    r"\(6x = y\)",
    r"\(7x = 100\)",
    r"\(x = \frac{100}{7}\) ml",
    r"&amp; \(y = \frac{600}{7}\) ml"),
  note="In the working, Career Point's table puts 0.02y − 0.02x under BH⁺ and 0.02x under Cl⁻; the base left over is 0.02(y − x) and the salt 0.02x, which is what the next lines use. The table is written with the values in those places.")

at(29)

q(57, "Chemical Kinetics",
  p(r"An organic compound undergoes first order decomposition. The time taken for decomposition to \(\left(\frac{1}{8}\right)^{th}\) and \(\left(\frac{1}{10}\right)^{th}\) of its initial concentration are \(t_{1/8}\) and \(t_{1/10}\) respectively.",
    r"What is the value of \(\frac{t_{1/8}}{t_{1/10}} \times 10\) ?",
    r"\((\log 2 = 0.3)\)"),
  opts("9", "0.9", "3", "30"),
  ["A"],
  p(r"\(t = \frac{1}{k}\ln\frac{A_0}{A_t}\)",
    r"\(t_{1/8} = \frac{1}{k}\ln\frac{A_0}{A_0/8} = \frac{1}{k}\ln 8\)",
    r"\(t_{1/10} = \frac{1}{k}\ln\frac{A_0}{A_0/10} = \frac{1}{k}\ln 10\)",
    r"\(\frac{t_{1/8}}{t_{1/10}} = \frac{\ln 8}{\ln 10} = \frac{\log 8}{\log 10}\)",
    r"\(\frac{t_{1/8}}{t_{1/10}} = \log 8 = 3\log 2 = 0.9\)",
    r"\(\frac{t_{1/8}}{t_{1/10}} \times 10 = 9\)"))

q(58, "Hydrocarbons",
  p("Given below are two statements for the following reaction sequence.",
    img(58, 29, (185, 1040, 838, 1184), "compound X (C3H6Cl2) with excess NaNH2 gives compound Y; Y with dil. H2SO4, Hg2+ gives compound Z; Y passed through a red hot iron tube (Δ) gives compound Q (C9H12)"),
    r"<b>Statement I:</b> Compound ' Z ' will give yellow precipitate with NaOI.",
    r"<b>Statement II:</b> Compound 'Q' has two different types of ' H ' atoms (aromatic : aliphatic) in the ratio 1 : 3 .",
    "In the light of the above statements, choose the correct answer from the option given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are false"),
  ["B"],
  p(img(58, 30, (185, 135, 722, 550), "X = 2,2-dichloropropane (or 1,2-dichloropropane) with NaNH2 gives propyne Y; Y with Hg2+/H+ gives acetone Z, which gives a yellow colour with NaOI; Y trimerised in a red hot Fe tube gives mesitylene (1,3,5-trimethylbenzene, C9H12)")))

at(30)

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are the four isomeric compounds (P, Q, R, S)",
    img(59, 30, (195, 618, 682, 727), "P: PhCH(OH)C(CH3)3-type tertiary-butyl carbinol; Q: PhCH2CH2CHO; R: PhCH2COCH3; S: PhCOCH2CH3"),
    "Identify correct statements from below.",
    "A . Q, R and S will give precipitate with 2, 4 - DNP.",
    "B. P and Q will give positive Bayer's test.",
    "C. Q and R will give sooty flame.",
    r"D. R and S will give yellow precipitate with \(\mathrm{I_2}\) / NaOH .",
    "E. Q alone will deposit silver with Tollen's reagent",
    "Choose the correct option."),
  opts("A, C and E only", "A and E only", "C and E only", "A, B, D and E only"),
  ["A"],
  p(img(59, 30, (220, 1020, 548, 1287), "the structures of P, Q, R and S"),
    "(A) Q, R, S all three give 2, 4 DNP test as they have Aldehyde/ketone group",
    "(C) Q &amp; R gives sooty flame",
    "(E) Q gives Tollens reagent test"))

at(31)

q(60, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<b>Statement I:</b> The number of species among \(\mathrm{BF_4^-}\), \(\mathrm{SiF_4}\), \(\mathrm{XeF_4}\) and \(\mathrm{SF_4}\), that have unequal E − F bond lengths is two. Here, E is the central atom.",
    r"<b>Statement II:</b> Among \(\mathrm{O_2^-}\), \(\mathrm{O_2^{2-}}\), \(\mathrm{F_2}\) and \(\mathrm{O_2^+}\), \(\mathrm{O_2^-}\) has the highest bond order.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["A"],
  p(r"In \(\mathrm{BF_4^-}\), \(\mathrm{SiF_4}\) and \(\mathrm{XeF_4}\) all bond lengths are identical",
    r"<table><tr><th>Molecules</th><th></th><th>B.O.</th></tr>"
    r"<tr><td>\(\mathrm{O_2^+}\)</td><td>\(\rightarrow\)</td><td>2.5</td></tr>"
    r"<tr><td>\(\mathrm{O_2^-}\)</td><td>\(\rightarrow\)</td><td>1.5</td></tr>"
    r"<tr><td>\(\mathrm{O_2^{2-}}\)</td><td>\(\rightarrow\)</td><td>1</td></tr>"
    r"<tr><td>\(\mathrm{F_2}\)</td><td>\(\rightarrow\)</td><td>1</td></tr></table>"))

q(61, "The p-Block Elements",
  p(r"Regarding the hydrides of group 15 elements \(\mathrm{EH_3}\) ( E = N, P, As, Sb ), select the correct statement from the following:",
    "A. The stability of hydrides decreases down the group.",
    "B. The basicity of hydrides decreases down the group.",
    "C. The reducing character increases down the group.",
    "D. The boiling point increases down the group.",
    "Choose the correct answer from the options given below:"),
  opts("A, B &amp; C only", "A &amp; D only", "A, B, C &amp; D", "B &amp; C only"),
  ["A"],
  p(r"Stability: \(\mathrm{NH_3 > PH_3 > AsH_3 > SbH_3 > BiH_3}\)",
    r"Basicity : \(\mathrm{NH_3 > PH_3 > AsH_3 > SbH_3 > BiH_3}\)",
    r"Reducing character : \(\mathrm{NH_3 \lt PH_3 \lt AsH_3 \lt SbH_3 \lt BiH_3}\)",
    r"Boiling point: \(\mathrm{PH_3 \lt AsH_3 \lt NH_3 \lt SbH_3 \lt BiH_3}\)"))

q(62, "Practical Chemistry",
  p("Given below are two statements:",
    r"<b>Statement I</b>: Griss-Ilosvay test is used for the detection of nitrite ion, which involves the use of sulphanilic acid and \(\alpha\) -naphthylamine reagent.",
    r"<b>Statement II</b>: In the above test, sulphanilic acid is diazotized by the acidified nitrite ion, which on further coupling with \(\alpha\) -naphthylamine forms an azo-dye.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["B"],
  p(img(62, 32, (185, 168, 722, 552), "NO2− + CH3COOH gives HNO2 + CH3COO−; sulphanilic acid (as its acetate) with HNO2 gives the diazonium acetate + 2H2O; the diazotised acid couples with 1-naphthylamine to give the red azo dye HO3S–C6H4–N=N–C10H6–NH2 + CH3COOH")))

at(32)

q(63, "Amines",
  p("Consider the following reactions giving major product. Identify the correct reaction."),
  opts(img(63, 32, (215, 625, 758, 712), "benzanilide (PhNH–CO–Ph) with HNO3 : H2SO4 (1 : 2) gives PhNHCO–C6H4–NO2 with the nitro group on the benzoyl ring"),
       img(63, 32, (215, 718, 632, 852), "potassium phthalimide + an aryl halide Ph–X, (i) heat, (ii) hydrolysis, gives aniline"),
       img(63, 32, (215, 858, 762, 925), "benzylamine with CHCl3/KOH, Δ gives benzyl isocyanide PhCH2N≡C, which with (i) Sn/HCl/Δ, (ii) pH adjusted gives benzylamine PhCH2NH2"),
       r"\(\mathrm{H_3CCH_2{-}\overset{O}{\overset{\|}{C}}{-}NH_2 + Br_2 + 4KOH(alc) \rightarrow CH_3{-}CH_2{-}NH_2}\)"),
  ["D"],
  p(img(63, 32, (185, 1090, 712, 1388), "(1) nitration of benzanilide marked incorrect product; (2) potassium phthalimide + aryl halide: no reaction. Aromatic halide does not give gabriel phthalimide reaction"),
    img(63, 33, (185, 105, 700, 270), "(3) benzylamine with CHCl3/KOH gives benzyl isocyanide, which with (I) Sn/HCl, (II) pH adjusted gives PhCH2–NH–CH3"),
    "(4) Hoffmann bromamide degradation",
    r"\(\mathrm{CH_3{-}CH_2{-}\overset{O}{\overset{\|}{C}}{-}NH_2 \xrightarrow[4KOH]{Br_2} CH_3{-}CH_2{-}NH_2 + 2KBr + K_2CO_3 + 2H_2O}\)"))

at(33)

q(64, "Biomolecules",
  p("In the given pentapeptide, find out an essential amino acid (Y) and the sequence present in the pentapeptide:",
    img(64, 33, (185, 505, 712, 620), "pentapeptide H2N–CH(CH(OH)CH3)–CO–NH–CH(CH2OH)–CO–NH–CH(CH2COOH)–CO–NH–CH2–CO–NH–CH(CH3)–COOH"),
    "Choose the correct answer from the options given below:"),
  opts(ys("Threonine", "Ser – Thr – Asp – Gly – Ala"), ys("Serine", "Thr – Ser – Asp – Ala – Gly"),
       ys("Threonine", "Thr – Ser – Asp – Gly – Ala"), ys("Serine", "Ser – Asp – Thr – Ala – Gly")),
  ["C"],
  p(img(64, 33, (185, 845, 642, 1392), "hydrolysis of the pentapeptide with H3O+ gives threonine, serine, aspartic acid, glycine and alanine")))

at(34)

q(65, "Hydrocarbons",
  p(r"\(\mathrm{Ph{-}CH{=}CH_2 \xrightarrow[HBr]{(PhCOO)_2}}\) Product",
    "Consider the above reaction",
    "A. The reaction proceeds through a more stable radical intermediate.",
    r"B. The role of peroxide is to generate \(\dot{\mathrm{H}}\) (Hydrogen radical).",
    "C. During this reaction, benzene is formed as a biproduct.",
    "D. 1-Bromo-2-phenylethane is formed as the minor product.",
    "E. The same reaction in absence of peroxide proceeds via carbocation intermediate.",
    "Identify the correct statements. Choose the correct answer from the options given below:"),
  opts("A &amp; E Only", "A, B &amp; D Only", "C, D &amp; E Only", "A, C &amp; E Only"),
  ["D"],
  p(r"\(\mathrm{Ph{-}CH{=}CH_2 \xrightarrow[HBr]{(PhCOO)_2} Ph{-}CH_2{-}CH_2{-}Br}\)",
    "Anti Markovnikov addition",
    "<ul><li>Reaction follow radical addition in presence of peroxide</li><li>In absence of peroxide follow carbocation mechanism</li><li>Benzene also formed</li></ul>",
    img(65, 34, (185, 605, 558, 935), "benzoyl peroxide splits into two PhCOO• radicals; PhCOO• gives Ph• + CO2; Ph• + HBr gives Ph–H + Br•; Br• adds to styrene giving the benzylic radical Ph–•CH–CH2Br, which with HBr gives Ph–CH2–CH2–Br")))

q(66, "Structure of Atom",
  p("The wave numbers of three spectral lines of H atom are considered. Identify the set of spectral lines belonging to Balmer series.",
    "( R = Rydberg constant)"),
  opts(r"\(\frac{5R}{36}, \frac{3R}{16}, \frac{21R}{100}\)", r"\(\frac{5R}{36}, \frac{8R}{9}, \frac{15R}{16}\)",
       r"\(\frac{7R}{144}, \frac{3R}{16}, \frac{16R}{255}\)", r"\(\frac{3R}{4}, \frac{3R}{16}, \frac{7R}{144}\)"),
  ["A"],
  p(r"Balmer series line \(\Rightarrow \bar{v} = R_H z^2\left[\frac{1}{2^2} - \frac{1}{n^2}\right]\)",
    r"if \(n = 3 \Rightarrow \bar{v} = R(1)^2\left[\frac{1}{2^2} - \frac{1}{3^2}\right] = \frac{5R}{36}\)",
    r"if \(n = 4 \Rightarrow \bar{v} = \frac{3R}{16}\)",
    r"if \(n = 5 \Rightarrow \bar{v} = \frac{21R}{100}\)"))

at(35)

q(67, "Structure of Atom",
  p(img(67, 35, (255, 128, 558, 325), "cross-section of the 2s electron cloud in the x–y plane with a dashed circle marking the spherical nodal surface"),
    "Figure 1. electron probability density for 2s orbital",
    img(67, 35, (300, 355, 562, 550), "ψ2s(x) against x: positive at A on the axis, falls through zero at B, reaches a minimum at C below the axis and rises towards D, still negative"),
    "Figure 2. wave function for 2s orbital",
    "Which of the following point in Figure 2 most accurately represents the nodal surface as shown in Figure 1 ?"),
  opts("B", "D", "C", "A"),
  ["A"],
  p("At spherical node",
    r"\(\psi_r = 0\)"))

q(68, "The d- and f-Block Elements",
  p("Given below are two statements :",
    r"<b>Statement I</b> : The number of pairs, from the following, in which both the ions are coloured in aqueous solution is 3 .",
    r"\(\left[\mathrm{Sc^{3+}, Ti^{3+}}\right]\), \(\left[\mathrm{Mn^{2+}, Cr^{2+}}\right]\), \(\left[\mathrm{Cu^{2+}, Zn^{2+}}\right]\) and \(\left[\mathrm{Ni^{2+}, Ti^{4+}}\right]\)",
    r"<b>Statement II</b> : \(\mathrm{Th^{4+}}\) is the strongest reducing agent among \(\mathrm{Th^{4+}, Ce^{4+}, Gd^{3+}}\) and \(\mathrm{Eu^{2+}}\).",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["C"],
  p(r"\(\mathrm{Sc^{3+}, Ti^{4+}}\) and \(\mathrm{Zn^{2+}}\) are colourless",
    r"\(\mathrm{Th^{4+}}\) cannot act as a reducing agent."))

q(69, "Classification of Elements and Periodicity in Properties",
  p("In period 4 of the periodic table, the elements with highest and lowest atomic radii are respectively."),
  opts("Na &amp; Cl", "K &amp; Se", "K &amp; Br", "Rb &amp; Br"),
  ["C"],
  p("In a period moving from left to right atomic size decreases."))

q(70, "Coordination Compounds",
  p("The correct statement among the following is :"),
  opts(r"\(\mathrm{[Ni(CN)_4]^{2-}}\) and \(\mathrm{[NiCl_4]^{2-}}\) are diamagnetic and \(\mathrm{Ni(CO)_4}\) is paramagnetic.",
       r"\(\mathrm{Ni(CO)_4}\) and \(\mathrm{[NiCl_4]^{2-}}\) are diamagnetic and \(\mathrm{[Ni(CN)_4]^{2-}}\) is paramagnetic.",
       r"\(\mathrm{Ni(CO)_4}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\) are diamagnetic and \(\mathrm{[NiCl_4]^{2-}}\) is paramagnetic.",
       r"\(\mathrm{Ni(CO)_4}\) is diamagnetic and \(\mathrm{[NiCl_4]^{2-}}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\) are paramagnetic."),
  ["C"],
  p(r"\(\mathrm{[Ni(CN)_4]^{2-}} \rightarrow 3d^8 \rightarrow\) diamagnetic \(\rightarrow dsp^2\)",
    r"\(\mathrm{[Ni(CO)_4]} \rightarrow 3d^{10} \rightarrow\) diamagnetic \(\rightarrow sp^3\)",
    r"\(\mathrm{[NiCl_4]^{2-}} \rightarrow 3d^8 \rightarrow e^{2,2}\, t_2^{2,1,1} \rightarrow sp^3 \rightarrow\) paramagnetic."))

at(36)

q(71, "Redox Reactions",
  p(r"500 mL of 1.2 M KI solution is mixed with 500 mL of 0.2M \(\mathrm{KMnO_4}\) solution in basic medium. The liberated iodine was titrated with standard 0.1M \(\mathrm{Na_2S_2O_3}\) solution in the presence of starch indicator till the blue color disappeared. The volume (in L ) of \(\mathrm{Na_2S_2O_3}\) consumed is ____ . (Nearest integer)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + I^- \rightarrow MnO_2 + I_2}\)",
    r"\(\mathrm{I_2 + S_2O_3^{2-} \rightarrow S_4O_6^{2-} + I^-}\)",
    r"gram eq of \(\mathrm{KMnO_4}\) = gram eq of \(\mathrm{Na_2S_2O_3}\)",
    r"\(0.2 \times \frac{500}{1000} \times 3 = 0.1 \times V \times 1\)",
    r"V = 3 L"))

q(72, "Electrochemistry",
  p("Consider the following redox reaction taking place in acidic medium",
    r"\(\mathrm{BH_4^-(aq) + ClO_3^-(aq) \rightarrow H_2BO_3^-(aq) + Cl^-(aq)}\)",
    "If the Nernst equation for the above balanced reaction is",
    r"\(E_{cell} = E_{cell}^\circ - \frac{RT}{nF}\ln Q\),",
    "Then the value of n is ____ . (Nearest integer)"),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(\mathrm{3BH_4^- + 4ClO_3^- \rightarrow 4Cl^- + 3H_2BO_3^- + 3H_2O}\)",
    "n -factor = 8",
    "moles = 3",
    r"\(\therefore n = 3 \times 8 = 24\)"))

q(73, "Coordination Compounds",
  p(r"X is the number of geometrical isomers exhibited by \(\mathrm{[Pt(NH_3)(H_2O)BrCl]}\).",
    r"Y is the number of optically inactive isomer(s) exhibited by \(\mathrm{[CrCl_2(ox)_2]^{3-}}\)",
    r"Z is the number of geometrical isomers exhibited by \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\)",
    "The value of X + Y + Z is ____ ."),
  [],
  {"value": 6, "tolerance": 0},
  p("Here",
    "X = 3 (Two cis + one trans isomers)",
    "Y = 1 (trans isomer)",
    "Z = 2 (Fac- mer isomer)",
    "X + Y + Z = 3 + 1 + 2 = 6"))

at(37)

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.53 g of an organic compound ( x ) when heated with excess of nitric acid (concentrated) and then with silver nitrate gave 0.75 g of silver bromide precipitate. 1.0 g of (x) gave 1.32 g of \(\mathrm{CO_2}\) gas on combustion. The percentage of hydrogen in the compound ( x ) is ____ %. [Nearest Integer]",
    r"[Given : Molar mass in g mol\(^{-1}\) H : 1, C : 12, Br : 80, Ag : 108, O : 16; Compound (x) : \(\mathrm{C_xH_yBr_z}\) ]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{C_xH_yBr_z \rightarrow CO_2}\)",
    "1 g &nbsp; 1.32 g",
    r"\(\%C = \frac{1.32 \times 12}{44 \times 1} \times 100 = 36\%\)",
    r"\(\mathrm{C_xH_yBr_z \rightarrow AgBr}\)",
    "0.53 g &nbsp; 0.75 g",
    r"\(\%Br = \frac{0.75 \times 80}{188 \times 0.53} \times 100 = 60.2\%\)",
    r"\(\%H = 100 - (36 + 60.2)\)",
    r"\(\%H \simeq 4\%\)"))

q(75, "Equilibrium",
  p(r"Consider the dissociation equilibrium of the following weak acid \(\mathrm{HA \rightleftharpoons H^+(aq) + A^-(aq)}\) If the pKa of the acid is 4 , then the pH of 10 mM HA solution is ____ . (Nearest integer)",
    "[Given : The degree of dissociation can be neglected with respect to unity]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(pH = \frac{1}{2}\left[pK_a - \log c\right]\)",
    r"\(pH = \frac{1}{2}\left[4 - \log 10^{-2}\right]\)",
    "pH = 3"))

paper.save()
