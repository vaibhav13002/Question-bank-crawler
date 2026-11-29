"""28 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "The Solid State",
  p(r"The <strong>incorrect</strong> statement about the imperfections in solids is :"),
  opts("Schottky defect decreases the density of the substance.",
       "Interstitial defect increases the density of the substance.",
       "Frenkel defect does not alter the density of the substance.",
       "Vacancy defect increases the density of the substance."),
  ["D"],
  p("Vacancy defect decrease density of substance."))

q(2, "Surface Chemistry",
  p("The Zeta potential is related to which property of colloids ?"),
  opts("Colour", "Tyndall effect", "Charge on the surface of colloidal particles", "Brownian movement"),
  ["C"],
  p("This potential difference between the fixed layer and diffused layer of opposite charges is called electrokinetic potential or zeta potential.",
    r"\(Z = \dfrac{4\pi\eta\mu}{D}\)",
    r"\(\eta\) = Viscosity coefficient",
    "D = Dielectric constant of medium",
    r"\(\mu\) = Velocity of colloidal particle when an electric field is applied.",
    r"e.g. \(\mathrm{AgNO_3 + KI_{(excess)} \longrightarrow AgI + KNO_3}\)",
    img(2, 3, (245, 116, 625, 330), "colloidal AgI sol with excess KI: an AgI core surrounded by a fixed layer of I- ions, with K+ ions in the diffused layer; the zeta potential is marked between the fixed layer and the diffused layer", level=215)))

at(3)

q(3, "Classification of Elements and Periodicity in Properties",
  p(r"Element “E” belongs to the period 4 and group 16 of the periodic table. The valence shell electron configuration of the element, which is just above “E” in the group is".replace(r"“", "“").replace(r"”", "”")),
  opts(r"\(3s^2, 3p^4\)", r"\(3d^{10}, 4s^2, 4p^4\)", r"\(4d^{10}, 5s^2, 5p^4\)", r"\(2s^2, 2p^4\)"),
  ["A"],
  p("16th group, with the electronic configuration (EC) of each period:",
    r"2nd period: \({}_{8}\mathrm{O}\): \(2s^2\,2p^4\)",
    r"3rd period: \({}_{16}\mathrm{S}\): \(3s^2\,3p^4\)",
    r"4th period: \({}_{34}\mathrm{Se}\): \(4s^2\,4p^4\)",
    r"5th period: \({}_{52}\mathrm{Te}\): \(5s^2\,5d^{10}\,4p^4\)"))

q(4, "General Principles and Processes of Isolation of Elements",
  p("Given are two statements one is labelled as <strong>Assertion A</strong> and other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A</strong> : Magnesium can reduce \(\mathrm{Al_2O_3}\) at a temperature below 1350\(^\circ\)C, while above 1350\(^\circ\)C aluminium can reduce MgO.",
    "<strong>Reason R</strong> : The melting and boiling points of magnesium are lower than those of aluminium.",
    "In light of the above statements, choose most appropriate answer from the options given below :"),
  opts("Both A and R are correct, and R is correct explanation of A.",
       "Both A and R are correct, but R is NOT the correct explanation of A.",
       "A is correct R is not correct.",
       "A is not correct, R is correct."),
  ["B"],
  p(r"Below 1350\(^\circ\)C graph of \(\Delta G^\circ\) v/s T of MgO is lower than \(\mathrm{Al_2O_3}\) while above 1350\(^\circ\)C graph of MgO is above than \(\mathrm{Al_2O_3}\) so assertion is true.",
    "Al: M.P. 933 K, B.P. 2740 K",
    "Mg: M.P. 924 K, B.P. 1363 K"))

at(4)

q(5, "Hydrogen",
  p("Dihydrogen reacts with CuO to give"),
  opts(r"\(\mathrm{CuH_2}\)", "Cu", r"\(\mathrm{Cu_2O}\)", r"\(\mathrm{Cu(OH)_2}\)"),
  ["B"],
  p(r"\(\mathrm{CuO + H_2 \longrightarrow Cu + H_2O}\)"))

q(6, "The p-Block Elements",
  p("Nitrogen gas is obtained by thermal decomposition of"),
  opts(r"\(\mathrm{Ba(NO_3)_2}\)", r"\(\mathrm{Ba(N_3)_2}\)", r"\(\mathrm{NaNO_2}\)", r"\(\mathrm{NaNO_3}\)"),
  ["B"],
  p(r"\(\mathrm{Ba(N_3)_2 \xrightarrow{\Delta} Ba + N_2}\)",
    r"\(\mathrm{2NaNO_2 \xrightarrow{\Delta} Na_2O + NO + NO_2}\)",
    r"\(\mathrm{NaNO_3 \xrightarrow{\Delta} NaNO_2 + O_2}\)",
    r"\(\mathrm{Ba(NO_3)_2 \xrightarrow{\Delta} BaO + NO_2 + O_2}\)"))

at(5)

q(7, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : The pentavalent oxide of group-15 element, \(\mathrm{E_2O_5}\), is less acidic than trivalent oxide, \(\mathrm{E_2O_3}\), of the same element.",
    r"<strong>Statement II</strong> : The acidic character of trivalent oxide of group 15 elements, \(\mathrm{E_2O_3}\), decreases down the group.",
    "In light of the above statements, choose <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I true, but statement II is false.", "Statement I is false but statement II is true."),
  ["D"],
  p("<strong>S<sub>1</sub></strong> : In 15th group oxide higher the oxidation state of element higher is acidic character.",
    r"<strong>Example</strong> : \(\mathrm{P_2O_3}\) less acidic than \(\mathrm{P_2O_5}\).",
    "15th group:",
    r"\(\mathrm{N_2O_3}\) Acidic",
    r"\(\mathrm{P_2O_3}\) Acidic",
    r"\(\mathrm{As_2O_3}\) Amphoteric",
    r"\(\mathrm{Sb_2O_3}\) Amphoteric",
    r"\(\mathrm{Bi_2O_3}\) Basic"))

q(8, "The d- and f-Block Elements",
  p("Which one of the lanthanoids given below is the most stable in divalent form?"),
  opts("Ce (Atomic Number 58)", "Sm (Atomic Number 62)", "Eu (Atomic Number 63)", "Yb (Atomic Number 70)"),
  ["C"],
  p(r"\({}_{63}\mathrm{Eu} = [\mathrm{Xe}]4f^7\,6s^2\), \({}_{63}\mathrm{Eu}^{2+} = [\mathrm{Xe}]4f^7\)",
    r"\({}_{62}\mathrm{Sm} = [\mathrm{Xe}]4f^6\,6s^2\), \({}_{62}\mathrm{Sm}^{2+} = [\mathrm{Xe}]4f^6\)",
    r"\({}_{65}\mathrm{Tb} = [\mathrm{Xe}]4f^9\,6s^2\), \({}_{65}\mathrm{Tb}^{2+} = [\mathrm{Xe}]4f^9\)",
    r"\({}_{58}\mathrm{Ce} = [\mathrm{Xe}]4f^1\,5d^1\,6s^2\), \({}_{58}\mathrm{Ce}^{2+} = [\mathrm{Xe}]4f^1\,5d^1\)"))

at(6)

q(9, "Coordination Compounds",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : \(\mathrm{[Ni(CN)_4]^{2-}}\) is square planar and diamagnetic complex, with \(dsp^2\) hybridization for Ni but \(\mathrm{[Ni(CO)_4]}\) is tetrahedral, paramagnetic and with \(sp^3\)-hybridization for Ni.",
    r"<strong>Statement II</strong> : \(\mathrm{[NiCl_4]^{2-}}\) and \(\mathrm{[Ni(CO)_4]}\) both have same d-electron configuration, have same geometry and are paramagnetic.",
    "In light the above statements, choose the <strong>correct</strong> answer form the options given below :"),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I is correct but statement II is false.", "Statement I is incorrect but statement II is true."),
  ["B"],
  p(r"\(\mathrm{[Ni(CN)_4]^{2-}} \Rightarrow \mathrm{Ni^{2+}} \Rightarrow 3d^8\,4s^0 \Rightarrow dsp^2\) = Square planar \(\Rightarrow\) diamagnetic",
    r"\(\mathrm{[Ni(CO)_4]} \Rightarrow \mathrm{Ni} \Rightarrow 3d^8\,4s^2 \Rightarrow 3d^{10} = sp^3\) \(\Rightarrow\) Tetrahedral \(\Rightarrow\) diamagnetic",
    r"\(\mathrm{[NiCl_4]^{2-}} \Rightarrow \mathrm{Ni^{2+}} \Rightarrow 3d^8\,4s^0 \Rightarrow sp^3\) \(\Rightarrow\) Tetrahedral \(\Rightarrow\) paramagnetic"))

q(10, "Environmental Chemistry",
  p("Which amongst the following is <strong>not</strong> a pesticide ?"),
  opts("DDT", "Organophosphates", "Dieldrin", "Sodium arsenite"),
  ["D"],
  p("Sodium arsenite is a herbiside."))

at(7)

q(11, "Practical Chemistry",
  p("Which one of the following techniques is <strong>not</strong> used to spot components of a mixture separated on thin layer chromatographic plate ?"),
  opts(r"\(\mathrm{I_2}\) (Solid)", "U.V. Light", "Visualisation agent as a component of mobile phase", "Spraying of an appropriate reagent"),
  ["C"],
  p("It is fact."))

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following structures are aromatic in nature ?",
    img(12, 7, (306, 552, 870, 722), "four ring structures labelled A to D: A is the cyclopentadienyl anion (five-membered ring with two C=C and a negative charge on the fifth carbon), B is the tropylium cation (seven-membered ring with three C=C and a positive charge), C is naphthalene (two fused benzene rings), D is the cycloheptatrienyl anion (seven-membered ring with three C=C and a negative charge)", level=215)),
  opts("A, B, C and D", "Only A and B", "Only A and C", "Only B, C and D"),
  ["B"],
  p("Only A and B follow Huckels rule."))

at(8)

q(13, "Hydrocarbons",
  p("The major product (P) in the reaction",
    img(13, 8, (280, 165, 1030, 250), "Ph-CH=CH-CH2-Br (a phenyl-substituted allyl bromide) treated with HBr gives ?(P); Ph is C6H5", level=215),
    "is"),
  opts(img(13, 8, (215, 325, 480, 520), "option A: Ph-CH(Br)-CH(Br)-CH2-Br, a three-carbon chain with Br on every carbon and Ph on the first", level=215),
       img(13, 8, (215, 535, 480, 700), "option B: Ph-CH2-CH(Br)-CH2-Br", level=215),
       img(13, 8, (215, 715, 540, 885), "option C: Ph-CH(Br)-CH2-CH2-Br", level=215),
       img(13, 8, (215, 905, 480, 1045), "option D: Ph-CH(Br)-CH=CH-Br", level=215)),
  ["C"],
  p(img(13, 8, (170, 1085, 780, 1185), "working as drawn in the source: Ph-CH=CH-Br with H+ gives a carbocation, and Br- then gives Ph-CH(Br)-CH2-Br", level=215)),
  note="The working in the source draws the substrate and product with one carbon fewer than the question and options (Ph-CH=CH-Br giving Ph-CH(Br)-CH2-Br); the answer, option C, is unaffected.")

at(9)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct structure of product ‘A’ formed in the following reaction,",
    img(14, 9, (270, 149, 920, 226), "PhCHO + Ph-CHO with NaOD in D2O gives A + the benzoate ion Ph-COO-; Ph is C6H5", level=215),
    "is"),
  opts(img(14, 9, (200, 275, 380, 405), "option A: a carbon bearing Ph, two H and OD, that is Ph-CH2-OD", level=215),
       img(14, 9, (200, 425, 380, 555), "option B: a carbon bearing Ph, two H and OH, that is Ph-CH2-OH", level=215),
       img(14, 9, (200, 575, 380, 705), "option C: a carbon bearing Ph, one D, one H and OD, that is Ph-CHD-OD", level=215),
       img(14, 9, (200, 725, 380, 855), "option D: a carbon bearing Ph, two D and OD, that is Ph-CD2-OD", level=215)),
  ["A"],
  p(img(14, 9, (170, 895, 820, 1115), "Cannizzaro reaction: PhCHO adds OD- to give the tetrahedral intermediate Ph-CH(O-)OD; it transfers its H as hydride to a second PhCHO, giving Ph-COOD and Ph-CH2-O-; proton exchange then gives Ph-COO- and Ph-CH2-OD", level=215)))

at(10)

q(15, "Haloalkanes and Haloarenes",
  p(r"Which one of the following compounds is inactive towards \(\mathrm{S_N1}\) reaction ?"),
  opts(img(15, 10, (210, 165, 380, 290), "option A: tert-butyl chloride, (CH3)3C-Cl", level=215),
       img(15, 10, (210, 295, 400, 370), "option B: allyl chloride, CH2=CH-CH2-Cl", level=215),
       img(15, 10, (210, 380, 450, 555), "option C: a bicyclic bridged ring system (norbornane type, with a one-carbon bridge) with Cl on a bridgehead carbon", level=215),
       img(15, 10, (225, 555, 410, 695), "option D: 1-phenylethyl chloride, a benzene ring attached to CH(CH3)-Cl", level=215)),
  ["C"],
  p(r"Bridge head carbocation formed in \(\mathrm{S_N^1}\) pathway is unstable."))

at(11)

q(16, "Amines",
  p("Identify the major product formed in the following sequence of reactions :",
    img(16, 11, (265, 160, 495, 280), "aniline treated in sequence with (1) Br2/H2O, (2) NaNO2/HCl, (3) H3PO2", level=215)),
  opts(img(16, 11, (205, 280, 290, 380), "option A: bromobenzene", level=215),
       img(16, 11, (205, 390, 330, 525), "option B: 4-bromophenylhydrazine, a benzene ring with NH-NH2 and Br para to each other", level=215),
       img(16, 11, (205, 535, 380, 660), "option C: 1,3,5-tribromobenzene", level=215),
       img(16, 11, (205, 670, 360, 805), "option D: 2,4,6-tribromophenol, a benzene ring with OH and three Br at the ortho and para positions", level=215)),
  ["C"],
  p(img(16, 11, (170, 865, 1100, 1020), "aniline with Br2/H2O gives 2,4,6-tribromoaniline; NaNO2/HCl gives the 2,4,6-tribromobenzenediazonium chloride; H3PO2 replaces the diazonium group by H, giving 1,3,5-tribromobenzene", level=215)))

q(17, "Amines",
  p("A primary aliphatic amine on reaction with nitrous acid in cold (273 K) and there after raising temperature of reaction mixture to room temperature (298 K), gives a/an"),
  opts("nitrile", "alcohol", "diazonium salt", "secondary amine"),
  ["B"],
  p(r"\(\mathrm{R{-}NH_2 \longrightarrow R{-}N_2^{+}Cl^{-} \xrightarrow{298\ K} R{-}OH}\)"))

at(12)

q(18, "Polymers",
  p("Which one of the following is <strong>NOT</strong> a copolymer ?"),
  opts("Buna-S", "Neoprene", "PHBV", "Butadiene-styrene"),
  ["B"],
  p("Neoprene is an addition homo polymer of chloroprene, \\(\\mathrm{CH_2{=}CH{-}C(Cl){=}CH_2}\\) (2-chlorobuta-1,3-diene)."))

q(19, "Biomolecules",
  p(r"Stability of \(\alpha\)-Helix structure of proteins depends upon"),
  opts("dipolar interaction", "H-bonding interaction", "van der Waals forces", r"\(\pi\)-stacking interaction"),
  ["B"],
  p(r"Stability of \(\alpha\)-Helix stracture of proteins depend upon H-bonding interactions.".replace("stracture", "structure")))

q(20, "Practical Chemistry",
  p("The formula of the purple colour formed in Laissaigne’s test for sulphur using sodium nitroprusside is"),
  opts(r"\(\mathrm{NaFe[Fe(CN)_6]}\)", r"\(\mathrm{Na[Cr(NH_3)_2(NCS)_4]}\)", r"\(\mathrm{Na_2[Fe(CN)_5(NO)]}\)", r"\(\mathrm{Na_4[Fe(CN)_5(NOS)]}\)"),
  ["D"],
  p(r"The formula of purple colour formed in Laissaine test for sulphur using Sodium nitroprusside is due to \(\mathrm{Na_4[Fe(CN)_5(NOS)]}\)".replace("Laissaine", "Lassaigne")))

at(13)

q(21, "Some Basic Concepts of Chemistry",
  p(r"A 2.0 g sample containing \(\mathrm{MnO_2}\) is treated with HCl liberating \(\mathrm{Cl_2}\). The \(\mathrm{Cl_2}\) gas is passed into a solution of KI and 60.0 mL of 0.1 M \(\mathrm{Na_2S_2O_3}\) is required to titrate the liberated iodine. The percentage of \(\mathrm{MnO_2}\) in the sample is _______. (Nearest integer)",
    "[Atomic masses (in u) Mn = 55; Cl = 35.5; O = 16, I = 127, Na = 23, K = 39, S = 32]"),
  [], {"value": 13, "tolerance": 0},
  p(r"\(\mathrm{MnO_2 + 4HCl \longrightarrow MnCl_2 + Cl_2(g) + 2H_2O}\)",
    r"\(\mathrm{Cl_2 + 2KI \longrightarrow I_2 + 2KCl}\)",
    r"\(\mathrm{I_2 + 2Na_2S_2O_3 \longrightarrow 2NaI + Na_2S_4O_6}\)",
    r"Mili eq. of \(\mathrm{MnO_2}\) = Mili eq. of \(\mathrm{Cl_2}\) = Mili eq. of \(\mathrm{I_2}\) = Mili eq. of Hypo.",
    r"\(2\left(\dfrac{w}{87}\right) = [0.1 \times 60]\)",
    "W = 261 miligram",
    r"\(\%\) of \(\mathrm{MnO_2} = \dfrac{0.261}{2} \times 100 = 13.05\% \approx 13\)"))

q(22, "Structure of Atom",
  p(r"If the work function of a metal is \(6.63 \times 10^{-19}\) J, the maximum wavelength of the photon required to remove a photoelectron from the metal is _______ nm. (Nearest integer)",
    r"[Given : \(h = 6.63 \times 10^{-34}\) J s, and \(c = 3 \times 10^8\ \mathrm{m\ s^{-1}}\)]"),
  [], {"value": 300, "tolerance": 0},
  p(r"\(E = E_0 + KE\)",
    "for just ejection of electron",
    r"\(E = E_0 = \dfrac{hc}{\lambda} = 6.63 \times 10^{-19}\)",
    r"\(\Rightarrow \dfrac{6.63 \times 10^{-34} \times 3 \times 10^8}{\lambda} = 6.63 \times 10^{-19}\)",
    r"\(\lambda = 3 \times 10^{-7}\) m",
    r"\(= 300 \times 10^{-9}\) m",
    "= 300 nm"))

at(14)

q(23, "Chemical Bonding and Molecular Structure",
  p(r"The hybridization of P exhibited in \(\mathrm{PF_5}\) is \(sp^x d^y\). The value of \(y\) is _______"),
  [], {"value": 1, "tolerance": 0},
  p(r"Hybridisation of \(\mathrm{PF_5}\) is \(\Rightarrow sp^3d\).", r"so \(y = 1\)"))

q(24, "Thermodynamics",
  p(r"4.0 L of an ideal gas is allowed to expand isothermally into vacuum until the total volume is 20 L. The amount of heat absorbed in this expansion is _______ L atm."),
  [], {"value": 0, "tolerance": 0},
  p("Work done against vaccum = 0",
    r"As process is isothermal so \(\Delta U = 0\)",
    r"\(\Delta U = q + w\)",
    "so q = 0"))

q(25, "Solutions",
  p(r"The vapour pressures of two volatile liquids A and B at 25\(^\circ\)C are 50 Torr and 100 Torr, respectively. If the liquid mixture contains 0.3 mole fraction of A, then the mole fraction of liquid B in the vapour phase is \(\dfrac{x}{17}\). The value of \(x\) is _______."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(P_{Total} = P^o_A \times X_A + P^o_B \times X_B\)",
    r"\(= (50)\,0.3 + (100)\,0.7\)",
    r"\(= 15 + 70\)",
    "= 85 mm of Hg.",
    r"\(P_B = (P_{Total})\,Y_B\)",
    r"\(\Rightarrow 70 = (85)\,Y_B\)",
    r"\(\Rightarrow Y_B = \dfrac{70}{85} = \dfrac{14}{17}\), so \(x = 14\)"))

q(26, "Electrochemistry",
  p(r"The solubility product of a sparingly soluble salt \(\mathrm{A_2X_3}\) is \(1.1 \times 10^{-23}\). If specific conductance of the solution is \(3 \times 10^{-5}\ \mathrm{S\ m^{-1}}\), the limiting molar conductivity of the solution is \(x \times 10^{-3}\ \mathrm{S\ m^2\ mol^{-1}}\). The value of \(x\) is _______."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(K_{sp}(\mathrm{A_2X_3}) = 1.1 \times 10^{-23} = 110 \times 10^{-25}\)",
    r"\(K_{sp} = (2)^2(3)^3(s)^5 = 110 \times 10^{-25}\)",
    r"\(4 \times 27\,(s)^5 = 110 \times 10^{-25}\); \(S = M = 1 \times 10^{-5}\)",
    r"\(K = 3 \times 10^{-5}\ \mathrm{S\ m^{-1}}\)",
    r"\(\lambda_m = [x] \times 10^{-3}\ \mathrm{S\ m^2\ mol^{-1}}\)",
    r"\(\lambda_m = \left[\dfrac{K \times 10^{-3}}{M}\right]\)",
    r"\(= \dfrac{3 \times 10^{-5} \times 10^{-3}}{1 \times 10^{-5}} = 3 \times 10^{-3}\ \mathrm{S\ m^2\ mol^{-1}}\)"))

at(15)

q(27, "Electrochemistry",
  p(r"The quantity of electricity in Faraday needed to reduce 1 mol of \(\mathrm{Cr_2O_7^{2-}}\) to \(\mathrm{Cr^{3+}}\) is _______"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \longrightarrow 2Cr^{3+} + 7H_2O}\)",
    "1 mole needs 6 mole of electrons",
    "Charge = 6F"))

q(28, "Chemical Kinetics",
  p(r"For a first order reaction \(\mathrm{A \to B}\), the rate constant, \(k = 5.5 \times 10^{-14}\ \mathrm{s^{-1}}\). The time required for 67% completion of reaction is \(x \times 10^{-1}\) times the half life of reaction. The value of \(x\) is _______ (Nearest integer)",
    "(Given : log 3 = 0.4771)"),
  [], {"value": 16, "tolerance": 0},
  p(r"\(t_{67\%} = \dfrac{1}{k}\ln\left(\dfrac{100}{33}\right)\)",
    r"\(t_{50\%} = \dfrac{1}{k}\ln(2)\)",
    r"\(\dfrac{t_{67\%}}{t_{50\%}} = \dfrac{\ln\left(\frac{100}{33}\right)}{\ln 2}\)",
    r"\(\Rightarrow \dfrac{t_{67\%}}{t_{50\%}} = \dfrac{\log\left(\frac{100}{33}\right)}{\log 2}\)",
    r"\(\Rightarrow \dfrac{\log 3}{\log 2} = \dfrac{0.4771}{0.3} = 1.585\)",
    r"So \(x = 15.85 \approx 16\)"))

at(16)

q(29, "Coordination Compounds",
  p(r"Number of complexes which will exhibit synergic bonding amongst, \(\mathrm{[Cr(CO)_6]}\), \(\mathrm{[Mn(CO)_5]}\) and \(\mathrm{[Mn_2(CO)_{10}]}\) is _______."),
  [], {"value": 3, "tolerance": 0},
  p(r"The M—C\(\pi\) bond is formed by the donation of a pair of electrons from a filled d orbital of metal into the vacant antibonding \(\pi^*\) orbital of carbon monoxide. Thus carbon monoxide acts as \(\sigma\) donor (OC \(\rightarrow\) M) and a \(\pi\) acceptor (OC \(\leftarrow\) M), with the two interactions creating a synergic effect which strengthens the bond between CO and the metal as shown in figure.".replace(r"—", "—"),
    img(29, 16, (470, 370, 830, 555), "synergic bonding in a metal carbonyl: CO donates a lone pair from carbon to an empty metal orbital (sigma donation, OC to M) and the metal donates electrons from a filled d orbital into the empty pi* antibonding orbital of CO (pi back-donation, M to CO)", level=215)))

q(30, "Practical Chemistry",
  p(r"In the estimation of bromine, 0.5 g of an organic compound gave 0.40 g of silver bromide. The percentage of bromine in the given compound is ______% (nearest integer)",
    "(Relative atomic masses of Ag and Br are 108u and 80u, respectively)."),
  [], {"value": 34, "tolerance": 0},
  p("Wt. of AgBr = 0.4 g",
    r"Moles of AgBr \(= \dfrac{0.4}{188}\)",
    r"Wt. of Br \(= \dfrac{0.4}{188} \times 80\) g",
    r"\(\%\) of Br \(= \dfrac{0.4}{188} \times \dfrac{80}{0.5} \times 100 = 34\%\)"))

paper.save()
