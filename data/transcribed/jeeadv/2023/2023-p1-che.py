"""JEE Advanced 2023 Paper 1, Chemistry (Q1 - Q17 as printed), from Resonance's solutions PDF; answers from the official final key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "General Principles and Processes of Isolation of Elements",
  p("The correct statement(s) related to processes involved in the extraction of metals is(are)"),
  opts("Roasting of Malachite produces Cuprite.",
       "Calcination of Calamine produces Zincite.",
       "Copper pyrites is heated with silica in a reverberatory furnace to remove iron.",
       "Impure silver is treated with aqueous KCN in the presence of oxygen followed by reduction with zinc metal."),
  ["B", "C", "D"],
  p(img(1, 4, (100, 125, 1000, 700), "working: heating malachite gives CuO, not cuprite; calcination of calamine gives zincite ZnO; copper pyrites heated with silica gives iron silicate slag; impure silver with KCN and oxygen gives soluble [Ag(CN)2]-, reduced by zinc")),
  multi=True)

at(4)

q(2, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the following reactions, P, Q, R, and S are the major products.",
    img(2, 21, (170, 160, 740, 575), "four reaction schemes: CH3CH2CH(CH3)CH2CN with (i) PhMgBr then H3O+, (ii) PhMgBr then H2O gives P; benzene with acetyl chloride and anhydrous AlCl3, then PhMgBr and H2O gives Q; propanoyl chloride with half (PhCH2)2Cd then PhMgBr and H2O gives R; PhCH2CHO with PhMgBr and H2O, CrO3 and dil. H2SO4, HCN, then H2SO4 and heat gives S", src="key"),
    r"The correct statement(s) about P, Q, R, and S is(are)"),
  opts(r"Both P and Q have asymmetric carbon(s).",
       r"Both Q and R have asymmetric carbon(s).",
       r"Both P and R have asymmetric carbon(s).",
       r"P has asymmetric carbon(s), S does not have any asymmetric carbon."),
  ["C", "D"],
  p(img(2, 5, (100, 130, 1000, 1230), "working: P is a tertiary alcohol (Ph, OH, CH3-type substituents on the carbon next to a CH(CH3)CH2CH3 chain) with an asymmetric carbon; Q is PhC(OH)(CH3)Ph with none; R is CH3CH2C(OH)(Ph)CH2Ph with an asymmetric carbon; S is PhCH=C(Ph)COOH with none")),
  multi=True)

at(6)

q(3, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Consider the following reaction scheme and choose the correct option(s) for the major products Q, R and S.",
    img(3, 22, (195, 195, 830, 425), "reaction scheme: styrene with (i) B2H6, (ii) NaOH, H2O2, H2O gives P; P with (i) CrO3, H2SO4, (ii) Cl2, red phosphorus, (iii) H2O gives Q; P with (i) SOCl2, (ii) NaCN, (iii) H3O+, heat gives R; R with conc. H2SO4 gives S", src="key")),
  opts(img(3, 22, (225, 490, 660, 690), "option A: Q is alpha-chlorophenylacetic acid; R is 3-phenylpropanamide; S is 3-(4-sulfophenyl)propanamide", src="key"),
       img(3, 22, (225, 750, 625, 915), "option B: Q is alpha-chlorophenylacetic acid; R is 3-phenylpropanoic acid; S is 1-indanone", src="key"),
       img(3, 22, (225, 980, 590, 1165), "option C: Q is phenylacetyl chloride; R is 3-phenylpropanoic acid; S is 1-indanone", src="key"),
       img(3, 22, (225, 1230, 640, 1430), "option D: Q is phenylacetyl chloride; R is 3-phenylpropanamide; S is 3-(4-sulfophenyl)propanamide", src="key")),
  ["B"],
  p(img(3, 7, (100, 130, 1000, 830), "working: styrene gives 2-phenylethanol (P); oxidation then Hell-Volhard-Zelinsky gives alpha-chlorophenylacetic acid (Q); P with SOCl2, KCN and hydrolysis gives 3-phenylpropanoic acid (R); conc. H2SO4 gives 1-indanone (S)")),
  multi=True)

at(8)

q(4, "The d- and f-Block Elements",
  p(r"In the scheme given below, X and Y, respectively, are",
    img(4, 23, (270, 680, 1005, 960), "scheme: a metal halide with aq. NaOH gives a white precipitate P and filtrate Q; P with aq. H2SO4, excess PbO2 and heat gives X, a coloured species in solution; Q with MnO(OH)2, conc. H2SO4 and warming gives Y, which gives blue colouration with KI-starch paper", src="key")),
  opts(r"\(\mathrm{CrO_4^{2-}}\) and \(\mathrm{Br_2}\)", r"\(\mathrm{MnO_4^{2-}}\) and \(\mathrm{Cl_2}\)", r"\(\mathrm{MnO_4^{-}}\) and \(\mathrm{Cl_2}\)", r"\(\mathrm{MnSO_4}\) and HOCl"),
  ["C"],
  p(r"\(\mathrm{MnCl_2 \xrightarrow{aq\ NaOH} \underset{(P)\ \text{white ppt}}{Mn(OH)_2} + \underset{(Q)}{NaCl(aq)}}\)",
    r"\(\mathrm{Mn(OH)_2 \xrightarrow[\Delta]{PbO_2,\ H^+} \underset{(X)\ \text{violet solution}}{HMnO_4}}\)",
    r"\(\mathrm{NaCl\ (Q) \xrightarrow[conc.\ H_2SO_4/\Delta]{MnO(OH)_2} Cl_2 + NaHSO_4 + MnCl_2 + H_2O}\)"))

q(5, "Electrochemistry",
  p(r"Plotting \(1/\Lambda_m\) against \(c\Lambda_m\) for aqueous solutions of a monobasic weak acid (HX) resulted in a straight line with y-axis intercept of P and slope of S. The ratio P/S is",
    r"[\(\Lambda_m\) = molar conductivity",
    r"\(\Lambda_m^\circ\) = limiting molar conductivity",
    r"c = molar concentration",
    r"\(K_a\) = dissociation constant of HX]"),
  opts(r"\(K_a \Lambda_m^\circ\)", r"\(K_a \Lambda_m^\circ/2\)", r"\(2K_a \Lambda_m^\circ\)", r"\(1/(K_a \Lambda_m^\circ)\)"),
  ["A"],
  p(r"\(\alpha = \dfrac{\Lambda_m}{\Lambda_m^\circ},\quad K_a = \dfrac{c\alpha^2}{1-\alpha}\)",
    r"\(K_a = c\left(\dfrac{\Lambda_m}{\Lambda_m^\circ}\right)^2 \Big/ \left(1-\dfrac{\Lambda_m}{\Lambda_m^\circ}\right) = \dfrac{c\Lambda_m^2}{\Lambda_m^\circ(\Lambda_m^\circ - \Lambda_m)} = \dfrac{c\Lambda_m}{\Lambda_m^\circ\left(\dfrac{\Lambda_m^\circ}{\Lambda_m}-1\right)}\)",
    r"\(\dfrac{\Lambda_m^\circ}{\Lambda_m} - 1 = \dfrac{c\Lambda_m}{\Lambda_m^\circ K_a}\)",
    r"\(\dfrac{\Lambda_m^\circ}{\Lambda_m} = 1 + \dfrac{c\Lambda_m}{\Lambda_m^\circ K_a}\)",
    r"\(\dfrac{1}{\Lambda_m} = \dfrac{1}{\Lambda_m^\circ} + \dfrac{c\Lambda_m}{(\Lambda_m^\circ)^2 K_a}\)",
    r"Intercept \(= \dfrac{1}{\Lambda_m^\circ} = P\), slope \(= S = \dfrac{1}{(\Lambda_m^\circ)^2 K_a}\)",
    r"\(P/S = \Lambda_m^\circ K_a\)"))

at(9)

q(6, "Equilibrium",
  p(r"On decreasing the pH from 7 to 2, the solubility of a sparingly soluble salt (MX) of a weak acid (HX) increased from \(10^{-4}\ \mathrm{mol\ L^{-1}}\) to \(10^{-3}\ \mathrm{mol\ L^{-1}}\). The \(\mathrm{p}K_a\) of HX is"),
  opts("3", "4", "5", "2"),
  ["B"],
  p(r"pH: 7 \(\rightarrow\) 2; \(K_{sp} = (10^{-4})^2 = 10^{-8}\)",
    r"\(\mathrm{MX \rightleftharpoons M^+ + X^-}\), with solubility S' and \([\mathrm{X^-}]\) left free",
    r"\(\mathrm{X^- + H^+ \rightleftharpoons HX}\): at pH 2, \([\mathrm{H^+}] = 10^{-2}\) M and \([\mathrm{HX}] = S' - [\mathrm{X^-}]\)",
    r"\(K_{sp} = S'[\mathrm{X^-}] \Rightarrow 10^{-8} = 10^{-3}[\mathrm{X^-}] \Rightarrow [\mathrm{X^-}] = 10^{-5}\) ...(1)",
    r"\(K_a = \dfrac{[\mathrm{X^-}]\,10^{-2}}{S'} = \dfrac{10^{-5} \times 10^{-2}}{10^{-3}} = 10^{-4}\)",
    r"\(\mathrm{p}K_a = 4\)"))

at(10)

q(7, "Chemistry in Everyday Life",
  p(r"In the given reaction scheme, P is a phenyl alkyl ether, Q is an aromatic compound; R and S are the major products.",
    img(7, 24, (195, 470, 745, 580), "scheme: P with HI gives Q; Q with (i) NaOH, (ii) CO2, (iii) H3O+ gives R; R with (i) (CH3CO)2O, (ii) H3O+ gives S", src="key"),
    "The correct statement about S is"),
  opts("It primarily inhibits noradrenaline degrading enzymes.",
       "It inhibits the synthesis of prostaglandin.",
       "It is a narcotic drug.",
       r"It is <i>ortho</i>-acetylbenzoic acid."),
  ["B"],
  p(img(7, 10, (100, 540, 800, 830), "working: the phenyl alkyl ether P with HI gives phenol Q; Kolbe reaction gives salicylic acid R; acetylation with acetic anhydride gives aspirin S")))

at(11)

q(8, "The p-Block Elements",
  p(r"The stoichiometric reaction of 516 g of dimethyldichlorosilane with water results in a tetrameric cyclic product X in 75% yield. The weight (in g) of X obtained is ______.",
    r"[Use, molar mass (g mol<sup>&minus;1</sup>): H = 1, C = 12, O = 16, Si = 28, Cl = 35.5]"),
  [], {"value": 222, "tolerance": 0},
  p(r"\(\mathrm{(CH_3)_2SiCl_2 \xrightarrow{\text{hydrolysis, polymerisation}}}\) cyclic tetramer \(\mathrm{[(CH_3)_2SiO]_4}\)",
    r"Moles of \(\mathrm{(CH_3)_2SiCl_2} = \dfrac{516}{129} = 4\) mol",
    r"POAC on Si: \(1 \times 4 = 4 \times n_{\text{tetramer}} \Rightarrow n_{\text{tetramer}} = 1\) mol",
    r"Molar mass of tetramer \(= 4 \times 74 = 296\) g/mol, so mass \(= 296\) g",
    r"Mass obtained at 75% yield \(= 296 \times \dfrac{75}{100} = 222\) g"))

q(9, "States of Matter",
  p(r"A gas has a compressibility factor of 0.5 and a molar volume of 0.4 \(\mathrm{dm^3\ mol^{-1}}\) at a temperature of 800 K and pressure x atm. If it shows ideal gas behaviour at the same temperature and pressure, the molar volume will be y \(\mathrm{dm^3\ mol^{-1}}\). The value of x/y is ______.",
    r"[Use: Gas constant, R = \(8 \times 10^{-2}\ \mathrm{L\ atm\ K^{-1}\ mol^{-1}}\)]"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(Z = \dfrac{PV_m}{RT}\)",
    r"\(0.5 = \dfrac{x \times 0.4}{RT} \Rightarrow x \times 0.4 = 0.5 \times R \times 800 \Rightarrow x = 1000R\)",
    r"Ideal behaviour: \(PV_m = RT \Rightarrow 1000R \times y = R \times 800 \Rightarrow y = 0.8\)",
    r"\(\dfrac{x}{y} = \dfrac{1000 \times 0.08}{0.8} = 100\)"))

at(12)

q(10, "Chemical Kinetics",
  p(r"The plot of \(\log k_f\) versus \(\dfrac{1}{T}\) for a reversible reaction A (g) \(\rightleftharpoons\) P (g) is shown.",
    img(10, 26, (195, 200, 630, 490), "plot of log kf against 1/T: a straight line of negative slope; log kf = 9 at 1/T = 0.002 per kelvin", src="key"),
    r"Pre-exponential factors for the forward and backward reactions are \(10^{15}\ \mathrm{s^{-1}}\) and \(10^{11}\ \mathrm{s^{-1}}\), respectively. If the value of \(\log K\) for the reaction at 500 K is 6, the value of \(|\log k_b|\) at 250 K is ______.",
    r"[K = equilibrium constant of the reaction",
    r"\(k_f\) = rate constant of forward reaction",
    r"\(k_b\) = rate constant of backward reaction]"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\dfrac{1}{T} = 0.002 \Rightarrow T = 500\) K, \(\log k_f = 9 \Rightarrow k_f = 10^9\)",
    r"\(\log K_{eq} = 6 \Rightarrow K_{eq} = 10^6 = \dfrac{k_f}{k_b} = \dfrac{10^9}{k_b} \Rightarrow k_b = 10^3\) (at 500 K); \(A_b = 10^{11}\)",
    r"\(\log k_b = \log A_b - \dfrac{(E_a)_b}{2.303R \times 500} \Rightarrow 3 = 11 - \dfrac{(E_a)_b}{2.303R \times 500} \Rightarrow \dfrac{(E_a)_b}{2.303R} = 4000\)",
    r"At 250 K: \(\log k_b = 11 - \dfrac{4000}{250} = 11 - 16 = -5\)",
    r"\(|\log k_b| = 5\)"))

at(13)

q(11, "Thermodynamics",
  p(r"One mole of an ideal monoatomic gas undergoes two reversible processes (A \(\rightarrow\) B and B \(\rightarrow\) C) as shown in the given figure:",
    img(11, 26, (195, 950, 550, 1230), "temperature against volume: A (V1, T1 = 600 K, V1 = 10 cubic metres) falls along a curve to B (V2, T2 = 60 K), then a horizontal line at T2 runs from B to C (V3, T2)", src="key"),
    r"A \(\rightarrow\) B is an adiabatic process. If the total heat absorbed in the entire process (A \(\rightarrow\) B and B \(\rightarrow\) C) is \(RT_2 \ln 10\), the value of \(2\log V_3\) is ______.",
    r"[Use, molar heat capacity of the gas at constant pressure, \(C_{p,m} = \dfrac{5}{2}R\)]"),
  [], {"value": 7, "tolerance": 0},
  p(r"A \(\rightarrow\) B (adiabatic), monoatomic gas, \(\gamma = 5/3\):",
    r"\(T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1} \Rightarrow 600 \times 10^{2/3} = 60 \times V_2^{2/3}\)",
    r"\(10 \times 10^{2/3} = V_2^{2/3} \Rightarrow V_2 = 10^{5/2}\) ...(i)",
    r"\(q_{A\rightarrow B} = 0,\quad q_{B\rightarrow C} = W = RT_2 \ln\dfrac{V_3}{V_2}\)",
    r"\(q_{total} = RT_2 \ln 10 = RT_2 \ln\dfrac{V_3}{V_2} \Rightarrow \dfrac{V_3}{V_2} = 10\)",
    r"\(V_3 = 10\,V_2 = 10^{7/2}\) (using (i)), so \(\log V_3 = \dfrac{7}{2}\)",
    r"\(2\log V_3 = 7\)"))

at(14)

q(12, "Thermodynamics",
  p(r"In a one-litre flask, 6 moles of A undergoes the reaction A (g) \(\rightleftharpoons\) P (g). The progress of product formation at two temperatures (in Kelvin), \(T_1\) and \(T_2\), is shown in the figure:",
    img(12, 27, (420, 195, 850, 475), "concentration of P in mol per litre against time in hours: the curve for T1 levels off at 4, the curve for T2 levels off at 2", src="key"),
    r"If \(T_1 = 2T_2\) and \((\Delta G_2^\ominus - \Delta G_1^\ominus) = RT_2 \ln x\), then the value of x is ______.",
    r"[\(\Delta G_1^\ominus\) and \(\Delta G_2^\ominus\) are standard Gibbs free energy change for the reaction at temperatures \(T_1\) and \(T_2\), respectively.]"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\Delta G_1^\circ = -RT_1 \ln\dfrac{4}{2}\)",
    r"\(\Delta G_2^\circ = -RT_2 \ln\dfrac{2}{4}\)",
    r"\(\Delta G_2^\circ - \Delta G_1^\circ = -RT_2 \ln\dfrac{1}{2} + RT_1 \ln 2 = -RT_2 \ln\dfrac{1}{2} + 2RT_2 \ln 2 = RT_2 \ln\dfrac{4}{1/2}\)",
    r"\(= RT_2 \ln 8 = RT_2 \ln x \Rightarrow x = 8\)"))

q(13, "Amines",
  p(r"The total number of \(sp^2\) hybridised carbon atoms in the major product P (a non-heterocyclic compound) of the following reaction is ______.",
    img(13, 27, (195, 820, 660, 910), "reaction: the tetranitrile NC-CH(CN)-CH(CN)-CN (two carbons each carrying two CN groups, joined) with (i) LiAlH4 (excess), then H2O, (ii) acetophenone (excess) gives P", src="key")),
  [], {"value": 28, "tolerance": 0},
  p(img(13, 15, (100, 130, 1000, 660), "working: LiAlH4 reduces the four nitriles to four CH2NH2 groups; each amine condenses with acetophenone to an imine, giving four C=N(Ph)(Me) units")))

at(15)

q(14, "The p-Block Elements",
  p(r"Match the reactions (in the given stoichiometry of the reactants) in List-I with one of their products given in List-II and choose the correct option.",
    r"<b>List-I</b>",
    r"(P) \(\mathrm{P_2O_3 + 3H_2O \rightarrow}\)",
    r"(Q) \(\mathrm{P_4 + 3NaOH + 3H_2O \rightarrow}\)",
    r"(R) \(\mathrm{PCl_5 + CH_3COOH \rightarrow}\)",
    r"(S) \(\mathrm{H_3PO_2 + 2H_2O + 4AgNO_3 \rightarrow}\)",
    r"<b>List-II</b>",
    r"(1) \(\mathrm{P(O)(OCH_3)Cl_2}\)",
    r"(2) \(\mathrm{H_3PO_3}\)",
    r"(3) \(\mathrm{PH_3}\)",
    r"(4) \(\mathrm{POCl_3}\)",
    r"(5) \(\mathrm{H_3PO_4}\)"),
  opts(r"P \(\rightarrow\) 2; Q \(\rightarrow\) 3; R \(\rightarrow\) 1; S \(\rightarrow\) 5",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 5; R \(\rightarrow\) 4; S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 5; Q \(\rightarrow\) 2; R \(\rightarrow\) 1; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 3; R \(\rightarrow\) 4; S \(\rightarrow\) 5"),
  ["D"],
  p(r"\(\mathrm{P_2O_3 + 3H_2O \longrightarrow 2H_3PO_3}\)",
    r"\(\mathrm{P_4 + 3NaOH + 3H_2O \longrightarrow PH_3 + 3NaH_2PO_2}\)",
    r"\(\mathrm{PCl_5 + CH_3COOH \longrightarrow CH_3COCl + POCl_3 + HCl}\)",
    r"\(\mathrm{H_3PO_2 + 2H_2O + 4AgNO_3 \longrightarrow H_3PO_4 + 4HNO_3 + 4Ag}\)"))

at(16)

q(15, "Coordination Compounds",
  p(r"Match the electronic configurations in List-I with appropriate metal complex ions in List-II and choose the correct option.",
    r"[Atomic Number: Fe = 26, Mn = 25, Co = 27]",
    r"<b>List-I</b>",
    r"(P) \(t_{2g}^6 e_g^0\)",
    r"(Q) \(t_{2g}^3 e_g^2\)",
    r"(R) \(e^2 t_2^3\)",
    r"(S) \(t_{2g}^4 e_g^2\)",
    r"<b>List-II</b>",
    r"(1) \(\mathrm{[Fe(H_2O)_6]^{2+}}\)",
    r"(2) \(\mathrm{[Mn(H_2O)_6]^{2+}}\)",
    r"(3) \(\mathrm{[Co(NH_3)_6]^{3+}}\)",
    r"(4) \(\mathrm{[FeCl_4]^{-}}\)",
    r"(5) \(\mathrm{[CoCl_4]^{2-}}\)"),
  opts(r"P \(\rightarrow\) 1; Q \(\rightarrow\) 4; R \(\rightarrow\) 2; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 1; Q \(\rightarrow\) 2; R \(\rightarrow\) 4; S \(\rightarrow\) 5",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 2; R \(\rightarrow\) 5; S \(\rightarrow\) 1",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 2; R \(\rightarrow\) 4; S \(\rightarrow\) 1"),
  ["D"],
  p(r"\(\mathrm{[Mn(H_2O)_6]^{2+}}\): \(3d^5\), weak ligand, \(t_{2g}^3 e_g^2\)",
    r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\): \(3d^6\), weak ligand, \(t_{2g}^4 e_g^2\)",
    r"\(\mathrm{[Co(NH_3)_6]^{3+}}\): \(3d^6\), strong ligand, \(t_{2g}^6 e_g^0\)",
    r"\(\mathrm{[FeCl_4]^{-}}\): \(3d^5\), weak ligand (tetrahedral), \(e^2 t_2^3\)"))

q(16, "Haloalkanes and Haloarenes",
  p(r"Match the reactions in List-I with the features of their products in List-II and choose the correct option.",
    img(16, 29, (205, 860, 650, 1135), "List-I: (P) (-)-1-bromo-2-ethylpentane (single enantiomer) with aq. NaOH, SN2 reaction; (Q) (-)-2-bromopentane (single enantiomer) with aq. NaOH, SN2 reaction; (R) (-)-3-bromo-3-methylhexane (single enantiomer) with aq. NaOH, SN1 reaction; (S) a skeletal structure with two stereocentres bearing Me, H, Me and Br (single enantiomer) with aq. NaOH, SN1 reaction", src="key"),
    r"<b>List-II</b>",
    r"(1) Inversion of configuration",
    r"(2) Retention of configuration",
    r"(3) Mixture of enantiomers",
    r"(4) Mixture of structural isomers",
    r"(5) Mixture of diastereomers"),
  opts(r"P \(\rightarrow\) 1; Q \(\rightarrow\) 2; R \(\rightarrow\) 5; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 1; R \(\rightarrow\) 3; S \(\rightarrow\) 5",
       r"P \(\rightarrow\) 1; Q \(\rightarrow\) 2; R \(\rightarrow\) 5; S \(\rightarrow\) 4",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 4; R \(\rightarrow\) 3; S \(\rightarrow\) 5"),
  ["B"],
  p(img(16, 17, (100, 125, 1000, 790), "working: (P) the stereocentre is not the carbon bearing Br, so configuration is retained; (Q) SN2 at the stereocentre inverts it; (R) SN1 gives a mixture of enantiomers; (S) SN1 at one centre while the other is unchanged gives a mixture of diastereomers")))

at(17)

q(17, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major products obtained from the reactions in List-II are the reactants for the named reactions mentioned in List-I. Match List-I with List-II and choose the correct option.",
    r"<b>List-I</b>",
    r"(P) Etard reaction",
    r"(Q) Gattermann reaction",
    r"(R) Gattermann-Koch reaction",
    r"(S) Rosenmund reduction",
    r"<b>List-II</b>",
    img(17, 30, (555, 270, 900, 575), "List-II: (1) acetophenone with Zn-Hg, HCl; (2) toluene with (i) KMnO4, KOH, heat, (ii) SOCl2; (3) benzene with CH3Cl and anhydrous AlCl3; (4) aniline with NaNO2/HCl at 273-278 K; (5) phenol with Zn, heat", src="key")),
  opts(r"P \(\rightarrow\) 2; Q \(\rightarrow\) 4; R \(\rightarrow\) 1; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 1; Q \(\rightarrow\) 3; R \(\rightarrow\) 5; S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 2; R \(\rightarrow\) 1; S \(\rightarrow\) 4",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 4; R \(\rightarrow\) 5; S \(\rightarrow\) 2"),
  ["D"],
  p(img(17, 18, (100, 125, 800, 800), "working: (1) acetophenone with Zn-Hg/HCl gives ethylbenzene; (2) toluene gives benzoic acid then benzoyl chloride (Rosenmund reduction); (3) benzene with CH3Cl/AlCl3 gives toluene (Etard reaction); (4) aniline with NaNO2/HCl gives benzenediazonium chloride (Gattermann reaction); (5) phenol with Zn dust gives benzene (Gattermann-Koch reaction)")))

paper.save()
