"""23 Jan 2026 Shift 2, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 26-37)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(51, "Chemical Kinetics",
  p(img(51, 26, (385, 445, 835, 752), "concentration (M) against t (min): A falls from 0.05 towards 0.01, B rises from 0 towards 0.045; at 10 min A is 0.04 and B is 0.03"),
    r"Given above is the concentration vs time plot for a dissociation reaction : \(\mathrm{A \rightarrow nB}\).",
    "Based on the data of the initial phase of the reaction (initial 10 min ), the value of n is ____ ."),
  opts("4", "3", "2", "5"),
  ["B"],
  p(r"\(\mathrm{A \rightarrow nB}\)",
    "t = 0: A = 0.05, B = 0",
    r"t = 10 min: A = 0.04, B = \(0.01 \times n\)",
    r"\(0.01 \times n = 0.03\)",
    "n = 3"))

q(52, "The p-Block Elements",
  p(r"It is noticed that \(\mathrm{Pb^{2+}}\) is more stable than \(\mathrm{Pb^{4+}}\) but \(\mathrm{Sn^{2+}}\) is less stable than \(\mathrm{Sn^{4+}}\). Observe the following reactions",
    r"\(\mathrm{PbO_2 + Pb \rightarrow 2PbO}\); \(\Delta_rG^\circ\) ...(1)",
    r"\(\mathrm{SnO_2 + Sn \rightarrow 2SnO}\); \(\Delta_rG^\circ\) ...(2)",
    "Identify the correct set from the following."),
  opts(r"\(\Delta_rG^\circ(1) \gt 0; \Delta_rG^\circ(2) \lt 0\)", r"\(\Delta_rG^\circ(1) \lt 0; \Delta_rG^\circ(2) \lt 0\)",
       r"\(\Delta_rG^\circ(1) \lt 0; \Delta_rG^\circ(2) \gt 0\)", r"\(\Delta_rG^\circ(1) \gt 0; \Delta_rG^\circ(2) \gt 0\)"),
  ["C"],
  p(r"\(\mathrm{PbO_2 + Pb \rightarrow 2PbO}\)",
    r"\(\mathrm{Pb^{2+}}\) is more stable hence reaction will be spontaneous. So \(\Delta_rG^\circ(1)\) is negative.",
    r"\(\mathrm{SnO_2 + Sn \rightarrow 2SnO}\)",
    r"\(\mathrm{Sn^{+2}}\) is less stable, so reaction will be nonspontaneous hence \(\Delta_rG^\circ(2)\) is positive."))

at(27)

q(53, "Electrochemistry",
  p(img(53, 27, (455, 290, 777, 652), "two M electrodes in M+X- solutions of concentrations c2 (left) and c1 (right) separated by a semi permeable membrane"),
    r"Consider the above electrochemical cell where a metal electrode ( M ) is undergoing redox reaction by forming \(\mathrm{M^+}\) \(\left(\mathrm{M \rightarrow M^+ + e}\right)\). The cation \(\mathrm{M^+}\) is present in two different concentrations \(c_1\) and \(c_2\) as shown above. Which of the following statement is correct for generating a positive cell potential?"),
  opts(r"If \(c_1\) is present at anode, then \(c_1 = c_2\)", r"If \(c_1\) is present at cathode, then \(c_1 \lt c_2\)",
       r"If \(c_1\) is present at cathode, then \(c_1 \gt c_2\)", r"If \(c_1\) is present at anode, then \(c_1 \gt c_2\)"),
  ["C"],
  p(r"(1) If \(C_1\) is at anode \(\Rightarrow\) cell reaction",
    r"\(\mathrm{M^+(C_2) \rightarrow M^+(C_1)}\)",
    r"\(E_{cell} = -0.059\log\frac{C_1}{C_2}\)",
    r"\(\therefore E_{cell} \gt 0 \Rightarrow C_1 \lt C_2\)",
    r"(2) If \(C_1\) is at cathode",
    r"\(\mathrm{M^+(C_1) \rightarrow M^+(C_2)}\)",
    r"\(E_{cell} = -0.059\log\frac{C_2}{C_1} \gt 0\)",
    r"\(C_2 \lt C_1\)"))

q(54, "Biomolecules",
  p("Both human DNA and RNA are chiral molecules. The chirality in DNA and RNA arises due to the presence of"),
  opts("Base unit", "Chiral phosphate unit", "D-sugar component", "L-sugar component"),
  ["C"],
  p("DNA &amp; RNA are chiral molecules due to presence of chiral 2-deoxy-Ribose &amp; Ribose sugar unit respectively."))

at(28)

q(55, "Coordination Compounds",
  p("Identify the CORRECT set of details from the following :",
    r"A. \(\mathrm{[Co(NH_3)_6]^{3+}}\) : Inner orbital complex ; \(d^2sp^3\) hybridized",
    r"B. \(\mathrm{[MnCl_6]^{3-}}\) Outer orbital complex; \(sp^3d^2\) hybridized",
    r"C. \(\mathrm{[CoF_6]^{3-}}\) : Outer orbital complex ; \(d^2sp^3\) hybridized",
    r"D. \(\mathrm{[FeF_6]^{3-}}\) : Outer orbital complex: \(sp^3d^2\) hybridized",
    r"E. \(\mathrm{[Ni(CN)_4]^{2-}}\) : Inner orbital complex ; \(sp^3\) hybridized",
    "Choose the correct answer from the options given below:"),
  opts("C &amp; D only", "A, B &amp; D only", "A, C &amp; E only", "A, B, C, D &amp; E"),
  ["B"],
  p(r"(A) \(\mathrm{Co^{3+}}\) : \(3d^6\)", r"\(\mathrm{NH_3} \Rightarrow\) S.F.L", r"Hybridisation \(\Rightarrow d^2sp^3\), Inner orbital complex",
    r"(B) \(\mathrm{Mn^{3+}}\) : \(3d^4\)", r"\(\mathrm{Cl^-} \Rightarrow\) W.F.L", r"Hybridisation \(\Rightarrow sp^3d^2\), Outer orbital complex",
    r"(C) \(\mathrm{Co^{3+}}\) : \(3d^6\)", r"\(\mathrm{F^-} \Rightarrow\) W.F.L", r"Hybridisation \(\Rightarrow sp^3d^2\), Outer orbital complex",
    r"(D) \(\mathrm{Fe^{3+}}\) : \(3d^5\)", r"\(\mathrm{F^-} \Rightarrow\) W.F.L", r"Hybridisation \(\Rightarrow sp^3d^2\), Outer orbital complex",
    r"(E) \(\mathrm{Ni^{2+}}\) : \(3d^8\)", r"\(\mathrm{CN^-} \Rightarrow\) S.F.L", r"Hybridisation \(\Rightarrow dsp^2\), Inner orbital complex"))

q(56, "Classification of Elements and Periodicity in Properties",
  p("Elements X and Y belong to Group 15. The difference between the electronegativity values of ' X ' and phosphorus is higher than that of the difference between phosphorus and ' Y '. ' X ' &amp; ' Y ' are respectively"),
  opts("N &amp; As", "As &amp; Bi", "Bi &amp; N", "As &amp; Sb"),
  ["A"],
  p("<table><tr><th>Element</th><th>EN</th></tr><tr><td>N</td><td>3.0</td></tr><tr><td>P</td><td>2.1</td></tr>"
    "<tr><td>As</td><td>2.0</td></tr><tr><td>Sb</td><td>1.9</td></tr><tr><td>Bi</td><td>1.9</td></tr></table>",
    "X = Nitrogen (N)",
    "Y = Arsenic (As)"))

at(29)

q(57, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    r"<b>Statement I</b>: \(\mathrm{(CH_3)_3\overset{\oplus}{C}}\) is more stable than \(\mathrm{\overset{\oplus}{C}H_3}\) as nine hyperconjugation interactions are possible in \(\mathrm{(CH_3)_3\overset{\oplus}{C}}\).",
    r"<b>Statement II</b>: \(\mathrm{\overset{\oplus}{C}H_3}\) is less stable than \(\mathrm{(CH_3)_3\overset{\oplus}{C}}\) as only three hyperconjugation interactions are possible in \(\mathrm{\overset{\oplus}{C}H_3}\).",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["A"],
  p(r"S-1: \(\mathrm{(CH_3)_3C^+ \gt \overset{+}{C}H_3}\); due to hyperconjugation interaction",
    r"\(\mathrm{CH_3{-}\overset{\oplus}{C}(CH_3){-}CH_3}\)",
    "S-2 : False"))

q(58, "Aldehydes, Ketones and Carboxylic Acids",
  p("Iodoform test can differentiate between",
    "A. Methanol and Ethanol",
    r"B. \(\mathrm{CH_3COOH}\) and \(\mathrm{CH_3CH_2COOH}\)",
    "C. Cyclohexene and cyclohexanone",
    "D. Diethyl ether and Pentan-3-one",
    "E. Anisole and acetone",
    "Choose the correct answer from the options given below:"),
  opts("A &amp; E only", "A &amp; D only", "A, B &amp; E only", "B, C &amp; E only"),
  ["A"],
  p(img(58, 29, (185, 960, 517, 1382), "R-CO-CH3 or R-CH(OH)-CH3 with NaOH + I2 gives R-COO-Na+ + CHI3 (yellow ppt); (A) CH3-OH and CH3-CH2-OH; anisole and CH3-CO-CH3")))

at(30)

q(59, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    "<b>Statement I</b>: The second ionisation enthalpy of Na is larger than the corresponding ionisation enthalpy of Mg.",
    r"<b>Statement II</b> : The ionic radius of \(\mathrm{O^{2-}}\) is larger than that of \(\mathrm{F^-}\).",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both statement I and statement II are true", "Both statement I and statement II are false",
       "Statement I is false but statement II is true", "Statement I is true but statement II is false"),
  ["A"],
  p(r"\(\mathrm{Na^+}\) : \(1s^22s^22p^6\) (fully filled electronic configuration)",
    r"\(\mathrm{Mg^+}\) : \(1s^22s^22p^63s^1\)",
    r"\(IE_2\) of Na &gt; \(IE_2\) of Mg",
    r"Size of \(\mathrm{O^{2-} \gt F^-}\)"))

q(60, "Hydrocarbons",
  p(img(60, 30, (185, 515, 492, 612), "trans-1,2-dibromo-cyclopentane bearing an ethyl and a methyl group, treated with (i) Zn, Δ (ii) HBr to give the major product (P)"),
    "Identify (P)"),
  [{"label": "A", "body": img(60, 30, (215, 640, 314, 737), "option 1: substituted bromocyclopentane")},
   {"label": "B", "body": img(60, 30, (430, 660, 557, 727), "option 2: ethylcyclopentane with Br and CH3 on the same ring carbon")},
   {"label": "C", "body": img(60, 30, (645, 648, 747, 724), "option 3: substituted bromocyclopentane")},
   {"label": "D", "body": img(60, 30, (865, 633, 967, 737), "option 4: substituted bromocyclopentane")}],
  ["B"],
  p(img(60, 30, (185, 780, 567, 1142), "Zn/Δ gives the cyclopentene; HBr gives a carbocation, a 1,2-hydride shift gives the tertiary carbocation, Br- attack gives the tertiary bromide")))

q(61, "Chemical Kinetics",
  p(r"Observe the following reactions at T(K)",
    r"I. A \(\rightarrow\) products.",
    r"II. \(\mathrm{5Br^-(aq) + BrO_3^-(aq) + 6H^+(aq) \rightarrow 3Br_2(aq) + 3H_2O(l)}\)",
    r"Both the reactions are started at 10.00 am. The rates of these reactions at 10.10 am are same. The value of \(-\frac{\Delta\left[\mathrm{Br^-}\right]}{\Delta t}\) at 10.10 am is \(2 \times 10^{-4}\) mol L<sup>-1</sup>Min<sup>-1</sup>. The concentration of A at 10.10 am is \(10^{-2}\) mol L<sup>-1</sup>. What is the first order rate constant (in min<sup>-1</sup>) of reaction I?"),
  opts(r"\(2 \times 10^{-3}\)", r"\(10^{-3}\)", r"\(10^{-2}\)", r"\(4 \times 10^{-3}\)"),
  ["D"],
  p("At t = 10 minutes",
    r"Rate of reaction \(= -\frac{1}{5}\frac{\Delta\left[\mathrm{Br^-}\right]}{\Delta t} = \frac{1}{5} \times \left(2 \times 10^{-4}\right) = 4 \times 10^{-5}\)",
    r"For reaction A \(\rightarrow\) P",
    "at t = 10 minutes",
    r"Rate of reaction \(= 4 \times 10^{-5} = k[A]\)",
    r"\(k = 4 \times 10^{-3}\) min<sup>-1</sup>."))

at(31)

q(62, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following statements are TRUE about Haloform reaction?",
    "A. Sodium hypochlorite reacts with KI to give KOI.",
    "B. KOI is a reducing agent.",
    r"C. \(\alpha,\beta\)-unsaturated methylketone \(\mathrm{(CH_3{-}CH{=}CH{-}CO{-}CH_3)}\) will give iodoform reaction.",
    "D. Isopropyl alcohol will not give iodoform test.",
    "E. Methanoic acid will give positive iodoform test.",
    "Choose the correct answer from the options given below:"),
  opts("A, C &amp; E only", "A, B &amp; C only", "A &amp; C only", "B, D &amp; E only"),
  ["C"],
  p(r"(A) \(\mathrm{NaOCl + KI \rightarrow NaCl + KOI}\)",
    "(B) Incorrect statement",
    r"(C) \(\mathrm{CH_3{-}CH{=}CH{-}CO{-}CH_3}\) gives iodoform reaction.",
    "(D) Incorrect statement",
    "(E) Incorrect statement"))

q(63, "The p-Block Elements",
  p(r"Which statements are NOT TRUE about \(\mathrm{XeO_2F_2}\) ?",
    "A. It has a see-saw shape.",
    r"B. Xe has 5 electron pairs in its valence shell in \(\mathrm{XeO_2F_2}\).",
    r"C. The O &minus; Xe &minus; O bond angle is close to \(180^\circ\).",
    r"D. The F &minus; Xe &minus; F bond angle is close to \(180^\circ\)",
    r"E. Xe has 16 valence electrons in \(\mathrm{XeO_2F_2}\).",
    "Choose the correct answer from the options given below."),
  opts("B, C and E only", "B and D only", "A and D only", "B, D and E only"),
  ["A"],
  p("(A)", img(63, 31, (215, 1135, 347, 1262), "see-saw XeO2F2: two axial F, two equatorial O and a lone pair on Xe"),
    "(B) Xe has 7 electron pair in its valence shell",
    r"(C) O &minus; Xe &minus; O Bond angle is close to \(120^\circ\)",
    r"(D) F&minus;Xe&minus;F Bond angle is close to \(180^\circ\)",
    r"(E) Xe has 14 valence electron in \(\mathrm{XeO_2F_2}\)"))

at(32)

q(64, "Structure of Atom",
  p("Identify the INCORRECT statements from the following:",
    r"A. Notation \({}_{12}^{24}\text{Mg}\) represents 24 protons and 12 neutrons.",
    r"B. Wavelength of a radiation of frequency \(4.5 \times 10^{15}\) s<sup>-1</sup> is \(6.7 \times 10^{-8}\) m.",
    r"C. One radiation has wavelength \(= \lambda_1\) (900 nm) and energy \(= E_1\). Other radiation has wavelength \(= \lambda_2\) (300 nm) and energy \(= E_2\), \(E_1 : E_2 = 3 : 1\).",
    r"D. Number of photons of light of wavelength 2000 pm that provides 1 J of energy is \(1.006 \times 10^{16}\).",
    "Choose the correct answer from the options given below:"),
  opts("A and D only", "A and C only", "A and B only", "B and C only"),
  ["B"],
  p(r"(A) \({}_{12}\text{Mg}^{24}\) represents 12 protons and 12 neutrons.",
    r"(B) \(\lambda = \frac{C}{\nu} = \frac{3 \times 10^8}{4.5 \times 10^{15}} = 6.67 \times 10^{-8}\) m.",
    r"(C) \(\frac{E_1}{E_2} = \frac{hC/\lambda_1}{hC/\lambda_2} = \frac{\lambda_2}{\lambda_1}\)",
    r"\(\frac{E_1}{E_2} = \frac{300}{900} = \frac{1}{3}\) (false)",
    r"(D) No. of photons \(= \frac{\text{Energy}}{hC/\lambda} = 10^{16}\) (True)"))

q(65, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Carius method 0.2425 g of an organic compounds gave 0.5253 g silver chloride. The percentage of chlorine in the organic compound is"),
  opts("53.58%", "87.65%", "37.57%", "34.79%"),
  ["A"],
  p("Organic compound : 0.2425 gm",
    "AgCl obtained : 0.5253 gm",
    "In carius method for estimation of halogen amount of AgCl obtained is 0.5253 gm from 0.2425 gm of organic compound.",
    "Hence percentage of Cl.",
    r"Percentage of Cl \(= \frac{35.5}{143.5} \times \frac{0.5253}{0.2425} \times 100 = 53.58\%\)"))

q(66, "Alcohols, Phenols and Ethers",
  p("A mixed ether ( P ), when heated with excess of hot concentrated hydrogen iodide produces two different alkyl iodides which when treated with aq. NaOH give compounds (Q) and (R). Both (Q) and (R) give yellow precipitate with NaOI. Identify the mixed ether (P):"),
  [{"label": "A", "body": img(66, 32, (213, 1275, 337, 1337), "ethyl sec-butyl ether")},
   {"label": "B", "body": img(66, 32, (430, 1250, 547, 1337), "ethyl 1-phenylpropyl ether")},
   {"label": "C", "body": img(66, 32, (645, 1270, 757, 1337), "ethyl tert-butyl ether")},
   {"label": "D", "body": img(66, 32, (858, 1278, 992, 1337), "benzyl isopropyl ether")}],
  ["A"],
  p(img(66, 33, (225, 100, 652, 717), "ethyl sec-butyl ether (P) with excess conc. HI gives ethyl iodide and 2-iodobutane; aq. NaOH gives ethanol (Q) and butan-2-ol (R); with NaOI both give CHI3 (yellow ppt) with HCOO-Na+ and CH3CH2COO-Na+")))

at(33)

q(67, "The d- and f-Block Elements",
  p(r"The oxidation state of chromium in the final product formed in the reaction between KI and acidified \(\mathrm{K_2Cr_2O_7}\) solution is:"),
  opts("+4", "+3", "+2", "+6"),
  ["B"],
  p(r"\(\mathrm{K_2Cr_2O_7 + KI \xrightarrow{H^+} I_2 + Cr^{3+}}\)"))

q(68, "Structure of Atom",
  p(r"The work functions of two metals ( \(M_A\) and \(M_B\) ) are in the 1 : 2 ratio. When these metals are exposed to photons of energy 6 eV, the kinetic energy of liberated electrons of \(M_A : M_B\) is in the ratio of 2.642 : 1. The work functions (in eV ) of \(M_A\) and \(M_B\) are respectively."),
  opts("3.1, 6.2", "2.3, 4.6", "1.4, 2.8", "1.5, 3.0"),
  ["B"],
  p(r"\(KE_{max} = E - \phi\)",
    r"\(\left(KE_{max}\right)_1 = 6 - \phi_1\) ...(1)",
    r"\(\left(KE_{max}\right)_2 = 6 - \phi_2\) ...(2)",
    "By eq. (1) divide eq. (2)",
    r"\(\frac{\left(KE_{max}\right)_1}{\left(KE_{max}\right)_2} = \frac{2.642}{1} = \frac{6 - \phi_1}{6 - \phi_2}\)",
    r"\(\frac{2.642}{1} = \frac{6 - \phi_1}{6 - 2\phi_1}\)",
    r"\(\phi_1 = 2.3\) eV",
    r"\(\phi_2 = 4.6\) eV."))

at(34)

q(69, "Amines",
  p("Given below are two statements:",
    "<b>Statement I</b> : " + img(69, 34, (305, 250, 427, 347), "benzene-1,2-diamine")
    + " can be synthesized from " + img(69, 34, (645, 250, 885, 347), "1,2-dipropylbenzene")
    + r" using simpler reagents in the order i) Acidic \(\mathrm{KMnO_4}\), ii) Ammonia, iii) Bromine and alkali",
    "<b>Statement II</b> : " + img(69, 34, (315, 383, 390, 537), "4-methylaniline (p-toluidine)")
    + " can be converted into " + img(69, 34, (580, 388, 712, 517), "3,5-dibromotoluene")
    + r" using reagents in the order (i) Bromine-\(\mathrm{H_2O}\) (ii) \(\mathrm{NaNO_2/HCl}\) (0 &minus; 5\(^\circ\)C) (iii) aq. \(\mathrm{H_3PO_2}\).",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["C"],
  p("Statement-I",
    img(69, 34, (225, 795, 682, 917), "1,2-dipropylbenzene with (i) KMnO4/H+ (ii) NH3 (iii) Br2 + KOH gives benzene-1,2-diamine"),
    "Statement-II",
    img(69, 34, (225, 965, 707, 1142), "p-toluidine with (i) Br2 + H2O (ii) NaNO2 + HCl (0-5 °C) (iii) aq. H3PO2 gives 3,5-dibromotoluene"),
    "Both statement (I) and (II) are true."))

q(70, "Amines",
  p(r"""A student has been given a compound "x" of molecular formula \(\mathrm{C_6H_7N}\). 'x' is sparingly soluble in water. However, on addition of dilute mineral acid, 'x' becomes soluble in water. 'x' when treated with \(\mathrm{CHCl_3}\) and KOH (alc.) 'y' is produced. 'y' has a specific unpleasant smell. On treatment with benzenesulphonyl chloride, 'x' gives a compound 'z' which is soluble in alkali. The number of different "H" atoms present in 'z' is:-"""),
  opts("5", "8", "4", "7"),
  ["D"],
  p(img(70, 35, (185, 135, 577, 647), "aniline (X) with CHCl3/KOH gives phenyl isocyanide (Y, unpleasant smell); with benzenesulphonyl chloride gives N-phenylbenzenesulphonamide (Z), soluble in aq. KOH; Z has 7 different H atoms")))

at(35)

q(71, "Equilibrium",
  p(r"\(\mathrm{X_2(g) + Y_2(g) \rightleftharpoons 2Z(g)}\)",
    r"\(\mathrm{X_2(g)}\) and \(\mathrm{Y_2(g)}\) are added to a 1 L flask and it is found that the system attains the above equilibrium at T(K) with the number of moles of \(\mathrm{X_2(g), Y_2(g)}\) and \(\mathrm{Z(g)}\) being 3, 3 and 9 mol respectively (equilibrium moles). Under this conditions of equilibrium, 10 mol of \(\mathrm{Z(g)}\) is added to the flask and the temperature is maintained at T(K). Then the number of moles of \(\mathrm{Z(g)}\) in the flask when the new equilibrium is established is ____ . (Nearest integer)."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\mathrm{X_2(g) + Y_2(g) \rightleftharpoons 2Z(g)}\)",
    r"\(K_C = \frac{(9)^2}{3 \times 3} = 9\)",
    "Now 10 moles of Z are added then reaction will move in backward direction.",
    r"\(\mathrm{X_2(g) + Y_2(g) \rightleftharpoons 2Z(g)}\): 3 + X, 3 + X, 19 &minus; 2X",
    r"\(K_C = \frac{(19 - 2X)^2}{(3 + X)(3 + X)} = 9\)",
    r"\(\frac{19 - 2X}{3 + X} = 3\)",
    r"\(19 - 2X = 9 + 3X\)",
    r"\(10 = 5X\)",
    "X = 2",
    r"At equilibrium \(\Rightarrow\) moles of \(Z = 19 - 2 \times 2 = 15\) moles"))

at(36)

q(72, "Solutions",
  p("Two liquids A and B form an ideal solution. At 320 K, the vapour pressure of the solution, containing 3 mol of A and 1 mol of B is 500 mm Hg. At the same temperature, if 1 mol of A is further added to this solution, vapour pressure of the solution increases by 20 mm Hg. Vapour pressure (in mm Hg ) of B in the pure state is ____ . (Nearest integer)"),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(X_A = \frac{3}{4}, X_B = \frac{1}{4}\)",
    r"\(P_S = P_A^\circ X_A + P_B^\circ X_B\)",
    r"\(500 = P_A^\circ \times \frac{3}{4} + P_B^\circ \times \frac{1}{4}\)",
    r"\(3P_A^\circ + P_B^\circ = 2000\) ...(1)",
    r"Now 1 moles of A is further added so \(n_A = 4\) mole, \(n_B = 1\) mole",
    r"\(X_A' = \frac{4}{5}, X_B' = \frac{1}{5}\)",
    r"\(P_s = 520 = P_A^\circ \times \frac{4}{5} + P_B^\circ \times \frac{1}{5}\)",
    r"\(4P_A^\circ + P_B^\circ = 2600\) ...(2)",
    "By equation (2) - equation (1)",
    r"\(P_A^\circ = 600\) mmHg",
    r"\(P_B^\circ = 200\) mmHg"))

q(73, "Redox Reactions",
  p(r"200 cc of \(x \times 10^{-3}\) M potassium dichromate is required to oxidise 750 cc of 0.6 M Mohr's salt solution in acidic medium.",
    "Here x ="),
  [],
  {"value": 375, "tolerance": 0},
  None)

q(74, "Coordination Compounds",
  p(r"Total number of unpaired electrons present in the central metal atoms/ions of \(\mathrm{[Ni(CO)_4], [NiCl_4]^{2-}, [PtCl_2(NH_3)_2], [Ni(CN)_4]^{2-}}\) and \(\mathrm{[Pt(CN)_4]^{2-}}\) is ____ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"In \(\mathrm{[Ni(CO)_4]}\), \(\mathrm{Ni^0}\) : \(3d^84s^2\)", r"Hybridisation state: \(sp^3\)", "Unpaired electron = 0",
    r"In \(\mathrm{[NiCl_4]^{2-}}\), \(\mathrm{Ni^{2+}}\) : \(3d^8\)", r"Hybridisation state: \(sp^3\)", "Unpaired electron = 2",
    r"In \(\mathrm{[PtCl_4]^{2-}}\), \(\mathrm{Pt^{2+}}\) : \(5d^8\)", r"Hybridisation state: \(dsp^2\)", "Unpaired electron = 0",
    r"In \(\mathrm{[Ni(CN)_4]^{2-}}\), \(\mathrm{Ni^{2+}}\) : \(3d^8\)", r"Hybridisation state: \(dsp^2\)", "Unpaired electron = 0",
    r"In \(\mathrm{[Pt(NH_3)_2Cl_2]}\), \(\mathrm{Pt^{2+}}\) : \(5d^8\)", r"Hybridisation state: \(dsp^2\)", "Unpaired electron = 0"),
  note="The solution works out [PtCl4]2- where the question has [Pt(CN)4]2-; both are dsp2 with no unpaired electrons, so the answer is unaffected.")

at(37)

q(75, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(75, 37, (185, 245, 802, 322), "benzene + CH3-CO-CH2-CH2-CO-Cl with anhydrous AlCl3 gives (P); (P) with aq. NaOH, Δ gives (Q)"),
    "In compound (Q) , the percentage of oxygen is ____ %. (Nearest integer)"),
  [],
  {"value": 10, "tolerance": 0},
  p(img(75, 37, (185, 400, 557, 672), "Friedel-Crafts acylation gives PhCO-CH2CH2-COCH3 (P); intramolecular aldol with aq. NaOH gives 3-phenylcyclopent-2-en-1-one (Q)"),
    "Molecular mass of Q is = 158",
    r"% of oxygen in product 'Q' is \(= 10.12\% \approx 10\%\)"))

paper.save()
