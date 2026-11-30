"""JEE Advanced 2021 Paper 2, Chemistry (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "Aldehydes, Ketones and Carboxylic Acids",
  p("The reaction sequence(s) that would lead to O-xylene as the major product is(are)",
    img(1, 4, (110, 825, 1000, 1170), "four reaction sequences: (A) 2-methylaniline with NaNO2/HCl 273 K, CuCN, DIBAL-H then H3O+, N2H4/KOH heat; (B) 2-bromotoluene with Mg, CO2, H3O+, then SOCl2, H2/Pd-BaSO4, Zn-Hg/HCl; (C) 2-methylstyrene with BH3 then H2O2/NaOH, PBr3, Zn/dil. HCl; (D) indene with O3, Zn/H2O then N2H4, KOH, heat")),
  opts("(A)", "(B)", "(C)", "(D)"),
  ["A", "B"],
  p(img(1, 5, (95, 160, 830, 1160), "the intermediates of each sequence: (A) and (B) end in o-xylene, (C) ends in 2-ethyltoluene, (D) ends in a non-xylene product"),
    "Option A, B correct"),
  multi=True)

at(6)

q(2, "Amines",
  p("Correct option(s) for the following sequence of reactions is (are)",
    img(2, 6, (140, 150, 900, 410), "reaction scheme: Ph-CH3 with Br2/light gives P; P with 1. Q, 2. H2/Pd-C gives R; R with CHCl3/KOH gives foul-smelling S; P also gives S through V; Ph-CH3 with KMnO4/KOH heat then H3O+ gives T; T with 1. NH3, 2. heat gives U; U gives R through W")),
  opts(r"\(\mathbf{Q} = \mathrm{KNO_2}\), \(\mathbf{W} = \mathrm{LiAlH_4}\)",
       r"\(\mathbf{R}\) = benzenamine, \(\mathbf{V} = \mathrm{KCN}\)",
       r"\(\mathbf{Q} = \mathrm{AgNO_2}\), \(\mathbf{R}\) = phenylmethanamine",
       r"\(\mathbf{W} = \mathrm{LiAlH_4}\), \(\mathbf{V} = \mathrm{AgCN}\)"),
  ["C", "D"],
  p(img(2, 6, (95, 490, 800, 760), "worked scheme: toluene to benzyl bromide P, then with AgNO2 and H2/Pd-C to phenylmethanamine R and with CHCl3/KOH to the isocyanide S; toluene to benzoic acid T, then to benzamide, which LiAlH4 (W) reduces to R")),
  multi=True)

q(3, "Chemical Kinetics",
  p(r"For the following reaction",
    r"\(2\mathrm{X} + \mathrm{Y} \xrightarrow{k} \mathrm{P}\)",
    r"the rate of reaction is \(\dfrac{d[\mathrm{P}]}{dt} = k[\mathrm{X}]\). Two moles of \(\mathbf{X}\) are mixed with one mole of \(\mathbf{Y}\) to make 1.0 L of solution. At 50 s, 0.5 mole of \(\mathbf{Y}\) is left in the reaction mixture. The correct statement(s) about the reaction is(are) (Use: ln 2 = 0.693)"),
  opts(r"The rate constant, \(k\), of the reaction is \(13.86 \times 10^{-4}\ \mathrm{s^{-1}}\).",
       r"Half-life of X is 50 s.",
       r"At 50 s, \(-\dfrac{d[\mathrm{X}]}{dt} = 13.86 \times 10^{-3}\ \mathrm{mol\ L^{-1}\ s^{-1}}\).",
       r"At 100 s, \(-\dfrac{d[\mathrm{Y}]}{dt} = 3.46 \times 10^{-3}\ \mathrm{mol\ L^{-1}\ s^{-1}}\)."),
  ["B", "C", "D"],
  p(r"\(2\mathrm{X} + \mathrm{Y} \longrightarrow \mathrm{P}\)",
    r"Initially: X 2 mole, Y 1 mole, P 0",
    r"At \(t = 50\) s: X \((2-1)\), Y \((1-0.5)\), P 0.5",
    r"Rate \(= -\dfrac{1}{2}\dfrac{d}{dt}[\mathrm{X}] = \dfrac{-d[\mathrm{Y}]}{dt} = \dfrac{d[\mathrm{P}]}{dt} = K[\mathrm{X}]\)",
    r"Reaction is 1st order w.r.t. X and \(T_{1/2} = 50\) sec",
    r"(i) As \(-\dfrac{1}{2}\dfrac{d[\mathrm{X}]}{dt} = K[\mathrm{X}]\)",
    r"\(-\dfrac{d[\mathrm{X}]}{dt} = 2K[\mathrm{X}]\)  {For X, \(T_{1/2} = \dfrac{\ln 2}{2K}\)}",
    r"\(= 2\left[\dfrac{\ln 2}{2 \times 50}\right] = 13.86 \times 10^{-3}\) mole/Lit sec<sup>&minus;1</sup>",
    r"(ii) \(-\dfrac{dy}{dt} = K[\mathrm{X}]\)  [At \(t = 100\) sec]",
    r"\(= \dfrac{\ln 2}{100} \times 0.5 = 3.46 \times 10^{-3}\) mole/Lit sec<sup>&minus;1</sup>",
    r"(iii) As \(\dfrac{\ln 2}{2K} = 50\)",
    r"so \(K = 6.93 \times 10^{-3}\)"),
  multi=True)

at(7)

q(4, "Electrochemistry",
  p("Some standard electrode potentials at 298 K are given below:",
    r"\(\mathrm{Pb^{2+}/Pb}\): &minus;0.13 V",
    r"\(\mathrm{Ni^{2+}/Ni}\): &minus;0.24 V",
    r"\(\mathrm{Cd^{2+}/Cd}\): &minus;0.40 V",
    r"\(\mathrm{Fe^{2+}/Fe}\): &minus;0.44 V",
    r"To a solution containing 0.001 M of \(\mathrm{X^{2+}}\) and 0.1 M of \(\mathrm{Y^{2+}}\), the metal rods X and Y are inserted (at 298 K) and connected by a conducting wire. This resulted in dissolution of X. The correct combination(s) of X and Y, respectively, is(are)",
    r"(Given: Gas constant, \(R = 8.314\ \mathrm{J\ K^{-1}\ mol^{-1}}\), Faraday constant, \(F = 96500\ \mathrm{C\ mol^{-1}}\))"),
  opts("Cd and Ni", "Cd and Fe", "Ni and Pb", "Ni and Fe"),
  ["A", "B", "C"],
  p(r"Given reaction is",
    r"\(\mathrm{x + y^{2+} \longrightarrow x^{2+} + y}\)",
    r"\(E = E^\circ_{cell} - \dfrac{0.06}{2}\log\dfrac{[\mathrm{x^{2+}}]}{[\mathrm{y^{2+}}]}\)",
    r"\(= E^\circ_{cell} - 0.03\log\left(\dfrac{10^{-3}}{10^{-1}}\right)\)",
    r"\(= E^\circ_{cell} + 0.06\)",
    r"(A) \(E^\circ = -0.24 - (-0.40) \Rightarrow E^\circ_{cell} \gt 0\)",
    r"(B) \(E^\circ_{cell} = -0.44 - (-0.40) \Rightarrow E^\circ_{cell} = -0.04\). Although \(E^\circ_{cell}\) is negative but \(E_{cell}\) is positive",
    r"(C) \(E^\circ_{cell} = -0.13 - (-0.24) \Rightarrow E^\circ_{cell} \gt 0\)",
    r"(D) \(E^\circ_{cell} = -0.44 - (-0.24) \Rightarrow E^\circ_{cell} \lt 0\)"),
  multi=True)

at(8)

q(5, "Coordination Compounds",
  p("The pair(s) of complexes wherein both exhibit tetrahedral geometry is(are)",
    "(Note : py = pyridine",
    "Given: Atomic numbers of Fe, Co, Ni and Cu are 26, 27, 28 and 29, respectively)"),
  opts(r"\(\mathrm{[FeCl_4]^-}\) and \(\mathrm{[Fe(CO)_4]^{2-}}\)",
       r"\(\mathrm{[Co(CO)_4]^-}\) and \(\mathrm{[CoCl_4]^{2-}}\)",
       r"\(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\)",
       r"\(\mathrm{[Cu(py)_4]^+}\) and \(\mathrm{[Cu(CN)_4]^{3-}}\)"),
  ["A", "B", "D"],
  p(r"Only \(\mathrm{[Ni(CN)_4]^{2-}}\) has \(dsp^2\) hybridisation, rest all have \(sp^3\) hybridisation."),
  multi=True)

q(6, "The p-Block Elements",
  p("The correct statement(s) related to oxoacids of phosphorous is(are)"),
  opts(r"Upon heating, \(\mathrm{H_3PO_3}\) undergoes disproportionation reaction to produce \(\mathrm{H_3PO_4}\) and \(\mathrm{PH_3}\).",
       r"While \(\mathrm{H_3PO_3}\) can act as reducing agent, \(\mathrm{H_3PO_4}\) cannot.",
       r"\(\mathrm{H_3PO_3}\) is a monobasic acid.",
       r"The H atom of P&minus;H bond in \(\mathrm{H_3PO_3}\) is not ionisable in water."),
  ["A", "B", "D"],
  p(r"\(\mathrm{H_3PO_3 \xrightarrow{\Delta} H_3PO_4 + PH_3}\) (Redox and disproportionation)",
    r"It is a dibasic acid",
    r"It has one reducing H (P&minus;H bond), in \(\mathrm{H_3PO_4}\) no P&minus;H bond",
    r"\(X_P = X_H = 2.1\) (electronegativity)"),
  multi=True)

STEM78 = (r"At 298 K, the limiting molar conductivity of a weak monobasic acid is \(4 \times 10^2\ \mathrm{S\ cm^2\ mol^{-1}}\). At 298 K, for an aqueous solution of the acid the degree of dissociation is \(\alpha\) and the molar conductivity is \(\mathbf{y} \times 10^2\ \mathrm{S\ cm^2\ mol^{-1}}\). At 298 K, upon 20 times dilution with water, the molar conductivity of the solution becomes \(3\mathbf{y} \times 10^2\ \mathrm{S\ cm^2\ mol^{-1}}\).")
SOL78 = p(r"\(\lambda_m^\infty\) [weak acid] \(= 4 \times 10^{+2}\ \mathrm{S\ cm^2\ mole^{-1}}\)",
          r"\(\lambda_m^{C_1}\) [weak acid] \(= y \times 10^{+2}\ \mathrm{S\ cm^2\ mole^{-1}}\)",
          r"\(\alpha = \dfrac{\lambda_m^C}{\lambda_m^\infty} = \dfrac{y \times 10^{+2}}{4 \times 10^{+2}} = \dfrac{y}{4}\)",
          r"\(K_a = \dfrac{C_1\alpha_1^2}{1-\alpha_1}\)",
          r"\(\dfrac{\alpha_1^2}{1-\alpha_1} = \dfrac{K_a}{C_1}\)  ....(i)",
          r"After dilution",
          r"\(\alpha_2 = \dfrac{3y}{4}\)",
          r"\(K_a = \dfrac{C_2\alpha_2^2}{1-\alpha_2}\)",
          r"\(\dfrac{\alpha_2^2}{1-\alpha_2} = \dfrac{K_a}{C_2}\)  ....(ii)",
          r"From (i) and (ii)",
          r"\(\dfrac{\left(\dfrac{\alpha_2^2}{1-\alpha_2}\right)}{\left(\dfrac{\alpha_1^2}{1-\alpha_1}\right)} = \dfrac{\left(\dfrac{K_a}{C_2}\right)}{\left(\dfrac{K_a}{C_1}\right)} = \dfrac{C_1}{C_2} = 20\)",
          r"\(\left(\dfrac{\alpha_2^2}{1-\alpha_2}\right) = 20\left[\dfrac{\alpha_1^2}{1-\alpha_1}\right]\)  [put \(\alpha_2 = 3\alpha_1\)]",
          r"on solving \(\alpha_1 = 0.22\) and \(y = 0.88\)")

q(7, "Electrochemistry",
  p(STEM78, r"The value of \(\alpha\) is ___."),
  [], {"value": 0.22, "tolerance": 0.01}, SOL78)

q(8, "Electrochemistry",
  p(STEM78, r"The value of \(\mathbf{y}\) is ___"),
  [], {"value": 0.88, "tolerance": 0.01}, SOL78)

at(9)

STEM910 = (r"Reaction of \(\mathbf{x}\) g of Sn with HCl quantitatively produced a salt. Entire amount of the salt reacted with \(\mathbf{y}\) g of nitrobenzene in the presence of required amount of HCl to produce 1.29 g of an organic salt (quantitatively).",
           r"(Use Molar masses (in g mol<sup>&minus;1</sup>) of H, C, N, O, Cl and Sn as 1, 12, 14, 16, 35 and 119, respectively).")

q(9, "Some Basic Concepts of Chemistry",
  p(*STEM910, r"The value of \(\mathbf{x}\) is ______."),
  [], {"value": 3.57, "tolerance": 0.01},
  p(r"\(\mathrm{Sn} + 2\mathrm{HCl} \longrightarrow \mathrm{SnCl_2} + \mathrm{H_2}\)",
    r"0.03 mole, 0.03 mole",
    r"\(\mathrm{C_6H_5NO_2} + 6\mathrm{H^+} + 6e^- \xrightarrow{\mathrm{SnCl_2 + H_2}} \mathrm{C_6H_5NH_3^{\oplus}Cl^-}\)",
    r"0.01 mole, 0.06 mole, \(\left[\dfrac{1.29}{129}\right] = 0.01\) mole",
    r"So value of \(\mathbf{x}\) = 0.03 Sn = \(0.03 \times 119\) = 3.57 gram"),
  note="Resonance's printed answer line reads (3.75), but its own solution and answer key give 3.57; 3.57 is used.")

at(10)

q(10, "Some Basic Concepts of Chemistry",
  p(*STEM910, r"The value of \(\mathbf{y}\) is ______."),
  [], {"value": 1.23, "tolerance": 0.01},
  p(r"Value of \(y = 0.01 \times 123 = 1.23\) gram"))

STEM1112 = (r"A sample (5.6 g) containing iron is completely dissolved in cold dilute HCl to prepare a 250 mL of solution. Titration of 25.0 mL of this solution requires 12.5 mL of 0.03 M \(\mathrm{KMnO_4}\) solution to reach the end point. Number of moles of \(\mathrm{Fe^{2+}}\) present in 250 mL solution is \(\mathrm{x} \times 10^{-2}\) (consider complete dissolution of \(\mathrm{FeCl_2}\)). The amount of iron present in the sample is y% by weight.",
            r"(Assume: \(\mathrm{KMnO_4}\) reacts only with \(\mathrm{Fe^{2+}}\) in the solution Use: Molar mass of iron as 56 g mol<sup>&minus;1</sup>)")

q(11, "Redox Reactions",
  p(*STEM1112, r"The value of x is ___."),
  [], {"value": 1.875, "tolerance": 0.01},
  p(r"\(\mathrm{Fe^{2+} + MnO_4^- + H^+ \longrightarrow Fe^{3+} + Mn^{2+}}\)",
    r"vf = 1 for \(\mathrm{Fe^{2+}}\), vf = 5 for \(\mathrm{MnO_4^-}\)",
    r"For 25 ml",
    r"mili eq. of \(\mathrm{Fe^{2+}}\) = mili eq. of \(\mathrm{MnO_4^-}\)",
    r"\(M \times 25 \times 1 = 5 \times 0.03 \times 12.5\)",
    r"\(M = \dfrac{5 \times 0.03 \times 12.5}{25} = 0.03 \times 2.5\)",
    r"For 250 ml",
    r"mili of \(\mathrm{Fe^{2+}}\) = \([0.03 \times 2.5] \times 250 = 18.75\)",
    r"mole of \(\mathrm{Fe^{2+}} = 18.75 \times 10^{-3} = 1.875 \times 10^{-2}\)"))

q(12, "Redox Reactions",
  p(*STEM1112, r"The value of y is ___."),
  [], {"value": 18.75, "tolerance": 0.01},
  p(r"% of Fe in sample \(= \dfrac{1.875 \times 10^{-2} \times 56}{5.6} \times 100 = 18.75\) %"))

at(11)

PARA1314 = (r"The amount of energy required to break a bond is same as the amount of energy released when the same bond is formed. In gaseous state, the energy required for homolytic cleavage of a bond is called Bond Dissociation Energy (BDE) or Bond Strength. BDE is affected by s-character of the bond and the stability of the radicals formed. Shorter bonds are typically stronger bonds. BDEs for some bonds are given below :",
            r"\(\mathrm{H_3C{-}H(g) \longrightarrow H_3\dot{C}(g) + \dot{H}(g)}\)  \(\Delta H^\circ = 105\) kcal mol<sup>&minus;1</sup>",
            r"\(\mathrm{Cl{-}Cl(g) \longrightarrow \dot{Cl}(g) + \dot{Cl}(g)}\)  \(\Delta H^\circ = 58\) kcal mol<sup>&minus;1</sup>",
            r"\(\mathrm{H_3C{-}Cl(g) \longrightarrow H_3\dot{C}(g) + \dot{Cl}(g)}\)  \(\Delta H^\circ = 85\) kcal mol<sup>&minus;1</sup>",
            r"\(\mathrm{H{-}Cl(g) \longrightarrow \dot{H}(g) + \dot{Cl}(g)}\)  \(\Delta H^\circ = 103\) kcal mol<sup>&minus;1</sup>")

q(13, "Hydrocarbons",
  p(*PARA1314,
    r"Correct match of the C&minus;H bonds (shown in bold) in Column <b>J</b> with their BDE in Column <b>K</b> is",
    img(13, 11, (160, 580, 925, 727), "table matching molecules in Column J: (P) H-CH(CH3)2, (Q) H-CH2Ph, (R) H-CH=CH2, (S) H-C triple bond CH, with BDE values in Column K (kcal per mol): (i) 132, (ii) 110, (iii) 95, (iv) 88")),
  opts("P - iii, Q - iv, R - ii, S - i", "P - i, Q - ii, R - iii, S - iv",
       "P - iii, Q - ii, R - i, S - iv", "P - ii, Q - i, R - iv, S - iii"),
  ["A"],
  p(img(13, 11, (170, 796, 920, 940), "the radicals formed: (P) isopropyl radical with 6 alpha-H, (Q) benzyl radical, resonance stabilised, (R) vinyl radical on an sp2 carbon, (S) ethynyl radical on an sp carbon"),
    r"Stability of radical = Q &gt; P &gt; R &gt; S",
    r"Bond energy = S &gt; R &gt; P &gt; Q",
    "so (A)"),
  note="Option (A) is printed as 'S - I' in the source; read as S - i.")

q(14, "Hydrocarbons",
  p(*PARA1314,
    r"For the following reaction",
    r"\(\mathrm{CH_4(g) + Cl_2(g) \xrightarrow{light} CH_3Cl(g) + HCl(g)}\)",
    "the correct statement is"),
  opts(r"Initiation step is exothermic with \(\Delta H^\circ = -58\) kcal mol<sup>&minus;1</sup>.",
       r"Propagation step involving \(\mathrm{CH_3}\) formation is exothermic with \(\Delta H^\circ = -2\) kcal mol<sup>&minus;1</sup>",
       r"Propagation step involving \(\mathrm{CH_3Cl}\) formation is endothermic with \(\Delta H^\circ = +27\) kcal mol<sup>&minus;1</sup>",
       r"the reaction is exothermic with \(\Delta H^\circ = -25\) kcal mol<sup>&minus;1</sup>."),
  ["D"],
  p(r"\(\mathrm{CH_3{-}H \xrightarrow{HCl} CH_3{-}Cl + HCl}\)",
    r"Eq.(1) + eq. (2) &minus; eq. (3) &minus; eq.(4) [From given data in paragraph]",
    r"\(= 105 + 58 - 85 - 103 = -25\) kcal mol<sup>&minus;1</sup>"))

at(12)

PARA1516 = (r"The reaction of \(\mathrm{K_3[Fe(CN)_6]}\) with freshly prepared \(\mathrm{FeSO_4}\) solution produces a dark blue precipitate called Turnbull's blue. Reaction of \(\mathrm{K_4[Fe(CN)_6]}\) with the \(\mathrm{FeSO_4}\) solution in complete absence of air produces a white precipitate \(\mathbf{X}\), which turns blue in air. Mixing the \(\mathrm{FeSO_4}\) solution with \(\mathrm{NaNO_3}\), followed by a slow addition of concentrated \(\mathrm{H_2SO_4}\) through the side of the test tube produces a brown ring.",)

q(15, "Coordination Compounds",
  p(*PARA1516, "Precipitate X is"),
  opts(r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"\(\mathrm{Fe[Fe(CN)_6]}\)", r"\(\mathrm{K_2Fe[Fe(CN)_6]}\)", r"\(\mathrm{KFe[Fe(CN)_6]}\)"),
  ["C"],
  p(r"\(\mathrm{Fe^{2+} + K_4[Fe(CN)_6] \rightarrow K_2Fe[Fe(CN)_6]\downarrow}\) (white ppt)"))

q(16, "Practical Chemistry",
  p(*PARA1516, "Among the following, the brown ring is due to the formation of"),
  opts(r"\(\mathrm{[Fe(NO)_2(SO_4)_2]^{2-}}\)", r"\(\mathrm{[Fe(NO)_2(H_2O)_4]^{3+}}\)",
       r"\(\mathrm{[Fe(NO)_4(SO_4)_2]}\)", r"\(\mathrm{[Fe(NO)(H_2O)_5]^{2+}}\)"),
  ["D"],
  p(r"\(\mathrm{KNO_3 + H_2SO_4 \rightarrow KHSO_4 + HNO_3}\)",
    r"\(\mathrm{FeSO_4 + H_2SO_4 + HNO_3 \rightarrow Fe_2(SO_4)_3 + NO + H_2O}\)",
    r"\(\mathrm{FeSO_4 + NO + 5H_2O \rightarrow [Fe(H_2O)_5(NO)]SO_4}\) (Brown ring complex)"))

q(17, "Thermodynamics",
  p(r"One mole of an ideal gas at 900 K, undergoes two reversible processes, <b>I</b> followed by <b>II</b>, as shown below. If the work done by the gas in the two processes are same, the value of \(\ln\dfrac{V_3}{V_2}\) is ___.",
    img(17, 12, (160, 985, 450, 1210), "graph of U/R (in K) against S: process I falls vertically from (p1, V1) at 2250 to (p2, V2) at 450, then process II runs horizontally to (p3, V3)"),
    r"(<i>U</i>: internal energy, <i>S</i>: entropy, <i>p</i>: pressure, <i>V</i>: volume, <i>R</i>: gas constant)",
    r"(Given: molar heat capacity at constant volume, \(C_{V,m}\) of the gas is \(\dfrac{5}{2}R\))"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\Delta U_1 = nC_v\Delta T\)",
    r"\(-1800R = 1 \times \dfrac{5R}{2} \times \Delta T\)",
    r"\(\Delta T_1 = -720\) K",
    r"\(T_2 - T_1 = -720\)  [\(T_1 = 900\) K]",
    r"\(T_2 = 180\) K.",
    r"Process II is reversible isothermal",
    r"\(W_{II} = -nRT\ln\left(\dfrac{V_3}{V_2}\right)\)",
    r"\(W_I = W_{II} = -1800R\)",
    r"So \(-1800R = -180R\ln\left(\dfrac{V_3}{V_2}\right)\)",
    r"So \(\ln\left(\dfrac{V_3}{V_2}\right) = 10\)"))

at(13)

q(18, "Structure of Atom",
  p(r"Consider a helium (He) atom that absorbs a photon of wavelength 330 nm. The change in the velocity (in cm s<sup>&minus;1</sup>) of He atom after the photon absorption is ___.",
    r"(Assume: Momentum is conserved when photon is absorbed.",
    r"<b>Use:</b> Planck constant = \(6.6 \times 10^{-34}\) J s, Avogadro number = \(6 \times 10^{23}\ \mathrm{mol^{-1}}\), Molar mass of He = 4 g mol<sup>&minus;1</sup>)"),
  [], {"value": 30, "tolerance": 0},
  p(r"\(\lambda = \dfrac{h}{m\Delta V}\)",
    r"\(\Delta V = \dfrac{h}{m\lambda} = \dfrac{6.62 \times 10^{-34}}{\left[\dfrac{4}{6 \times 10^{23}} \times 10^{-3}\right] \times 330 \times 10^{-9}} = 0.3\) M/sec = 30 cm/sec"))

q(19, "The p-Block Elements",
  p(r"Ozonolysis of \(\mathrm{ClO_2}\) produces an oxide of chlorine. The average oxidation state of chlorine in this oxide is ___."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{ClO_2 + O_3 \longrightarrow Cl_2O_6 + O_2}\)",
    r"Average oxidation state of Cl in product oxide is 6."))

paper.save()
