"""JEE Advanced 2018 Paper 2, Chemistry (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Coordination Compounds",
  p(r"The correct option(s) regarding the complex \(\mathrm{[Co(en)(NH_3)_3(H_2O)]^{3+}}\) (en = \(\mathrm{H_2NCH_2CH_2NH_2}\)) is (are)"),
  opts(r"It has two geometrical isomers",
       r"It will have three geometrical isomers if bidentate 'en' is replaced by two cyanide ligands",
       r"It is paramagnetic",
       r"It absorbs light at longer wavelength as compared to \(\mathrm{[Co(en)(NH_3)_4]^{3+}}\)"),
  ["A", "B", "D"],
  p(r"(A) \(\mathrm{[Co(en)(NH_3)_3(H_2O)]^{3+}}\) has 2 geometrical isomers",
    img(1, 3, (240, 856, 600, 960), "the two geometrical isomers of [Co(en)(NH3)3(H2O)]3+, differing in the position of H2O relative to en and the NH3 ligands"),
    r"(B) Compound \(\mathrm{[Co(CN)_2(NH_3)_3(H_2O)]^+}\) will have three geometrical isomers.",
    img(1, 3, (240, 988, 820, 1080), "the three geometrical isomers of [Co(CN)2(NH3)3(H2O)]+"),
    r"(C) \(\mathrm{[Co(en)(NH_3)_3(H_2O)]^{3+}}\) is diamagnetic",
    r"(D) \(\mathrm{[Co(en)(NH_3)_3(H_2O)]^{3+}}\) absorbs light at longer wavelength as compared to \(\mathrm{[Co(en)(NH_3)_4]^{3+}}\) as \(\mathrm{H_2O}\) is weaker ligand than \(\mathrm{NH_3}\)."),
  multi=True)

q(2, "Practical Chemistry",
  p(r"The correct option(s) to distinguish nitrate salts of \(\mathrm{Mn^{2+}}\) and \(\mathrm{Cu^{2+}}\) taken separately is (are)"),
  opts(r"\(\mathrm{Mn^{2+}}\) show the characteristic green colour in the flame test",
       r"Only \(\mathrm{Cu^{2+}}\) show the formation of precipitate by passing \(\mathrm{H_2S}\) in acidic medium",
       r"Only \(\mathrm{Mn^{2+}}\) show the formation of precipitate by passing \(\mathrm{H_2S}\) in faintly basic medium",
       r"\(\mathrm{Cu^{2+}/Cu}\) has higher reduction potential than \(\mathrm{Mn^{2+}/Mn}\) (measured under similar conditions)"),
  ["B", "D"],
  p(r"(A) \(\mathrm{Cu^{2+}}\) shows characteristic green colour in the flame test.",
    r"(B) Only \(\mathrm{Cu^{2+}}\) can give precipitate in acidic medium on passing \(\mathrm{H_2S}\).",
    r"(C) Both \(\mathrm{Cu^{2+}}\) and \(\mathrm{Mn^{2+}}\) show the formation of precipitate by passing \(\mathrm{H_2S}\) in faintly basic medium.",
    r"(D) \(E^\circ_{\mathrm{Cu^{2+}/Cu}} \gt E^\circ_{\mathrm{Mn^{2+}/Mn}}\), as per electrochemical series."),
  multi=True)

at(4)

q(3, "Amines",
  p(r"Aniline reacts with mixed acid (conc. \(\mathrm{HNO_3}\) and conc. \(\mathrm{H_2SO_4}\)) at 288 K to give <b>P</b> (51%), <b>Q</b> (47%) and R (2%). The major product(s) of the following reaction sequence is(are)",
    img(3, 4, (170, 189, 800, 292), "R reacts with (1) Ac2O, pyridine; (2) Br2, CH3CO2H; (3) H3O+; (4) NaNO2, HCl/273-278 K; (5) EtOH, heat to give S; S reacts with (1) Sn/HCl; (2) Br2/H2O; (3) NaNO2, HCl/273-278 K; (4) H3PO2 to give the major product(s)")),
  opts(img(3, 4, (170, 290, 335, 430), "Option A: 1,2,4,5-tetrabromobenzene"),
       img(3, 4, (385, 290, 535, 430), "Option B: 1,2,3,4-tetrabromobenzene"),
       img(3, 4, (600, 290, 785, 430), "Option C: 1,3,5-tribromobenzene"),
       img(3, 4, (820, 290, 1000, 430), "Option D: 1,2,3,5-tetrabromobenzene")),
  ["D"],
  p(img(3, 4, (170, 455, 1090, 640), "R (a nitroaniline) is converted to S (a bromonitrobenzene) by Ac2O/pyridine, Br2/CH3COOH, H3O+, NaNO2/HCl and EtOH heat; S is converted to the major product 1,2,3,5-tetrabromobenzene by Sn/HCl, Br2/H2O (excess), NaNO2/HCl and H3PO2")), multi=True)

q(4, "Biomolecules",
  p(r"The Fischer presentation of D-glucose is given below.",
    img(4, 4, (170, 680, 310, 865), "Fischer projection of D-glucose: CHO at the top; OH on both sides at C2, HO left and H right at C3, H left and OH right at C4 and C5, CH2OH at the bottom"),
    r"The correct structure(s) of \(\beta\)-L-glucopyranose is (are)"),
  opts(img(4, 4, (170, 925, 360, 1065), "Option A: a pyranose ring structure"),
       img(4, 4, (385, 925, 570, 1065), "Option B: a pyranose ring structure"),
       img(4, 4, (600, 925, 780, 1065), "Option C: a pyranose ring structure"),
       img(4, 4, (820, 925, 1000, 1065), "Option D: a pyranose ring structure")),
  ["D"],
  p(img(4, 4, (170, 1105, 480, 1340), "the pyranose ring structure of beta-L-glucopyranose with the substituents on each carbon")),
  multi=True)

at(5)

q(5, "Chemical Kinetics",
  p(r"For a first order reaction \(\mathrm{A(g)} \rightarrow \mathrm{2B(g) + C(g)}\) at constant volume and 300 K, the total pressure at the beginning (t = 0) and at time t are \(P_0\) and \(P_t\), respectively. Initially, only A is present with concentration \([\mathrm{A}]_0\), and \(t_{1/3}\) is the time required for the partial pressure of A to reach \(1/3^{\mathrm{rd}}\) of its initial value. The correct option(s) is (are)",
    "(Assume that all these gases behave as ideal gases)"),
  opts(img(5, 5, (170, 235, 420, 425), "Option A: a straight line of negative slope, ln(3P0 - Pt) against Time"),
       img(5, 5, (600, 235, 850, 425), "Option B: a straight line of negative slope, t1/3 against [A]0"),
       img(5, 5, (170, 450, 420, 640), "Option C: a straight line of negative slope, ln(P0 - Pt) against Time"),
       img(5, 5, (600, 450, 850, 640), "Option D: a straight line of negative slope, Rate constant against [A]0")),
  ["A", "D"],
  p(r"\(\mathrm{A(g)} \xrightarrow{\text{First order}} \mathrm{2B(g) + C(g)}\); V = constant, T = 300 K",
    r"At t = 0: \(P_0\), 0, 0",
    r"At \(t = t_{1/3}\): \(\left(P_0 - \frac{2P_0}{3}\right) = \frac{P_0}{3}\), \(\frac{4P_0}{3}\), \(\frac{2P_0}{3}\)",
    r"At t = t: \(P_0 - x\), \(2x\), \(x\)",
    r"So, \(P_t = P_0 - x + 2x + x = P_0 + 2x\), or \(2x = P_t - P_0\)",
    r"\(t = \frac{1}{k}\ln\frac{P_0}{P_0 - x}\)",
    r"or \(t = \frac{1}{k}\ln\frac{P_0}{P_0 - \frac{P_t - P_0}{2}} = \frac{1}{k}\ln\frac{2P_0}{2P_0 - P_t + P_0}\)",
    r"or \(kt = \ln\frac{2P_0}{3P_0 - P_t}\), \(kt = \ln 2P_0 - \ln(3P_0 - P_t)\)",
    r"or \(\ln(3P_0 - P_t) = -kt + \ln 2P_0\)",
    r"Graph between \(\ln(3P_0 - P_t)\) vs t is a straight line with negative slope. So (A) is correct option.",
    r"\(t_{1/3} = \frac{1}{k}\ln\frac{P_0}{P_0/3} = \frac{1}{k}\ln 3\) \(\Rightarrow\) It is independent of initial concentration. So (B) is wrong option.",
    r"As rate constant is a constant quantity and independent of initial concentration. So Graph (D) is correct."),
  multi=True)

at(6)

q(6, "Thermodynamics",
  p(r"For a reaction, \(\mathrm{A} \rightleftharpoons \mathrm{P}\), the plots of [A] and [P] with time at temperature \(T_1\) and \(T_2\) are given below.",
    img(6, 6, (170, 140, 830, 430), "Two graphs against time: [A] (mol per litre) falls and [P] (mol per litre) rises, each with curves for T1 and T2; at long time [A] is lower and [P] higher for T1 than for T2"),
    r"If \(T_2 \gt T_1\), the correct statement(s) is (are)",
    r"(Assume \(\Delta H^\theta\) and \(\Delta S^\theta\) are independent of temperature and ratio of \(\ln K\) at \(T_1\) to \(\ln K\) at \(T_2\) is greater than \(T_2/T_1\). Here H, S, G and K are enthalpy, entropy, Gibbs energy and equilibrium constant, respectively.)"),
  opts(r"\(\Delta H^\theta \lt 0,\ \Delta S^\theta \lt 0\)",
       r"\(\Delta G^\theta \lt 0,\ \Delta H^\theta \gt 0\)",
       r"\(\Delta G^\theta \lt 0,\ \Delta S^\theta \lt 0\)",
       r"\(\Delta G^\theta \lt 0,\ \Delta S^\theta \gt 0\)"),
  ["A", "C"],
  p(r"As temperature increases concentration of product decreases, so reaction is exothermic \(\Rightarrow \Delta H^\circ \lt 0\)",
    r"\(\frac{\ln K_{T_1}}{\ln K_{T_2}} \gt 1 \Rightarrow \ln K_{T_1} \gt \ln K_{T_2}\), so \(K_{T_1} \gt K_{T_2}\)",
    r"Also, \(\frac{\ln K_{T_1}}{\ln K_{T_2}} \gt \frac{T_2}{T_1}\)",
    r"or \(T_1 \ln K_{T_1} \gt T_2 \ln K_{T_2}\) \(\Rightarrow\) \(-RT_1 \ln K_{T_1} \lt -RT_2 \ln K_{T_2}\)",
    r"or \(\Delta G^\circ_{T_1} \lt \Delta G^\circ_{T_2}\)",
    r"or \(\Delta H^\circ - T_1\Delta S^\circ \lt \Delta H^\circ - T_2\Delta S^\circ\)",
    r"As \(\Delta G^\circ_{T_1} \lt \Delta G^\circ_{T_2}\), since as temperature increases \(\Delta G\) increases, this is possible only when \(\Delta S^\circ \lt 0\)"),
  multi=True)

q(7, "The p-Block Elements",
  p(r"The total number of compounds having at least one bridging oxo group among the molecules given below is _______.",
    r"\(\mathrm{N_2O_3,\ N_2O_5,\ P_4O_6,\ P_4O_7,\ H_4P_2O_5,\ H_5P_3O_{10},\ H_2S_2O_3,\ H_2S_2O_5}\)"),
  [],
  {"value": 6, "tolerance": 0},
  p(img(7, 6, (165, 1265, 640, 1405), "structures of N2O3 and N2O5 with their bridging oxygen atoms"),
    img(7, 7, (165, 122, 870, 690), "structures of H5P3O10, H2S2O3, H2S2O5, H4P2O5, P4O6 and P4O7")))

at(7)

q(8, "General Principles and Processes of Isolation of Elements",
  p(r"Galena (an ore) is partially oxidized by passing air through it at high temperature. After some time, the passage of air is stopped, but the heating is continued in a closed furnace such that the contents undergo self-reduction. The weight (in kg) of Pb produced per kg of \(\mathrm{O_2}\) consumed is _____.",
    r"(Atomic weights in g mol<sup>&minus;1</sup>: O = 16, S = 32, Pb = 207)"),
  [],
  {"value": 6.47, "tolerance": 0.01},
  p(r"\(\mathrm{PbS + O_2 \longrightarrow Pb + SO_2}\)",
    r"Mole of \(\mathrm{O_2}\) = \(\frac{10^3}{32}\)",
    r"Moles of Pb formed = \(\frac{10^3}{32}\)",
    r"\(\therefore\) Mass of Pb formed = \(\frac{10^3}{32} \times 207 = 6468.75\) gm = 6.46875 kg = 6.47 kg"))

q(9, "Some Basic Concepts of Chemistry",
  p(r"To measure the quantity of \(\mathrm{MnCl_2}\) dissolved in an aqueous solution, it was completely converted to \(\mathrm{KMnO_4}\) using the reaction,",
    r"\(\mathrm{MnCl_2 + K_2S_2O_8 + H_2O \rightarrow KMnO_4 + H_2SO_4 + HCl}\) (equation not balanced).",
    r"Few drops of concentrated HCl were added to this solution and gently warmed. Further, oxalic acid (225 mg) was added in portions till the colour of the permanganate ion disappeared. The quantity of \(\mathrm{MnCl_2}\) (in mg) present in the initial solution is _____.",
    r"(Atomic weights in g mol<sup>&minus;1</sup>: Mn = 55, Cl = 35.5)"),
  [],
  {"value": 126, "tolerance": 0},
  p(r"\(\mathrm{2MnCl_2 + 5K_2S_2O_8 + 8H_2O \longrightarrow 2KMnO_4 + 4K_2SO_4 + 6H_2SO_4 + 4HCl}\) \(\qquad\) .......(1)",
    r"\(\mathrm{2KMnO_4 + 5H_2C_2O_4 + 3H_2SO_4 \longrightarrow K_2SO_4 + 2MnSO_4 + 8H_2O + 10CO_2}\) \(\qquad\) .......(2)",
    "Mass of oxalic acid added = 225 mg",
    r"Millimoles of oxalic acid added = \(\frac{225}{90} = 2.5\)",
    "From equation (2)",
    r"Millimoles of \(\mathrm{KMnO_4}\) used to react with oxalic acid = 1",
    r"and millimoles of \(\mathrm{MnCl_2}\) required initially = 1",
    r"\(\therefore\) Mass of \(\mathrm{MnCl_2}\) required initially = 1 &times; 126 = 126 mg"))

at(8)

q(10, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"For the given compound X, the total number of optically active stereoisomers is .......",
    img(10, 8, (165, 408, 1030, 572), "compound X: a cyclopentane ring with two OH groups and two side chains each with a double bond and a C-OH carbon bearing a pentyl group; a wedge bond indicates that the configuration at the carbon and the geometry of the double bond is fixed, a wavy bond indicates that the configuration at the carbon and the geometry of the double bond is NOT fixed")),
  [],
  {"value": 7, "tolerance": 0},
  p(img(10, 8, (165, 600, 1090, 1290), "six stereoisomers of X drawn with their labels: the first optically inactive, the other five optically active"),
    img(10, 9, (165, 110, 880, 440), "two further stereoisomers of X, both optically active")))

at(9)

q(11, "Amines",
  p(r"In the following reaction sequence, the amount of D (in g) formed from 10 moles of acetophenone is.....",
    r"(Atomic weights in g mol<sup>&minus;1</sup>: H = 1, C = 12, N = 14, O = 16, Br = 80. The yield (%) corresponding to the product in each step is given in the parenthesis)",
    img(11, 9, (170, 525, 740, 635), "acetophenone reacts with NaOBr then H3O+ to give A (60%), with NH3 and heat to give B (50%), with Br2/KOH to give C (50%), with Br2 (3 equiv) in AcOH to give D (100%)")),
  [],
  {"value": 495, "tolerance": 0},
  p(img(11, 9, (165, 640, 1000, 1085), "acetophenone gives benzoic acid (A), benzamide (B), aniline (C) and 2,4,6-tribromoaniline (D)"),
    r"Moles of D formed = 10 &times; 0.6 &times; 0.5 &times; 0.5 &times; 1 = 1.5",
    r"Mass of D formed = 1.5 &times; 330 = 495 gram"))

at(10)

q(12, "Thermodynamics",
  p(r"The surface of copper gets tarnished by the formation of copper oxide. \(\mathrm{N_2}\) gas was passed to prevent the oxide formation during heating of copper at 1250 K. However, the \(\mathrm{N_2}\) gas contains 1 mole % of water vapour as impurity. The water vapour oxidises copper as per the reaction given below:",
    r"\(\mathrm{2Cu(s) + H_2O(g) \longrightarrow Cu_2O(s) + H_2(g)}\)",
    r"\(p_{\mathrm{H_2}}\) is the minimum partial pressure of \(\mathrm{H_2}\) (in bar) needed to prevent the oxidation at 1250 K. The value of \(\ln(p_{\mathrm{H_2}})\) is _______.",
    r"(Given: total pressure = 1 bar, R (universal gas constant) = 8 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, ln(10) = 2.3, Cu(s) and \(\mathrm{Cu_2O(s)}\) are mutually immiscible.",
    r"At 1250 K: \(\mathrm{2Cu(s) + \frac{1}{2}O_2(g) \longrightarrow Cu_2O(s)}\); \(\Delta G^\circ = -78{,}000\) J mol<sup>&minus;1</sup>",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(g)}\); \(\Delta G^\circ = -1{,}78{,}000\) J mol<sup>&minus;1</sup>; G is the Gibbs energy)"),
  [],
  {"value": -14.6, "tolerance": 0.01},
  p(r"(i) \(\mathrm{2Cu(s) + \frac{1}{2}O_2(g) \longrightarrow Cu_2O(s)}\): \(\Delta G^\circ = -78000\) J/mol",
    r"(ii) \(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(g)}\), \(\Delta G^\circ = -178000\) J/mol",
    r"(i) &minus; (ii) then",
    r"\(\mathrm{2Cu(s) + H_2O(g) \longrightarrow Cu_2O(s) + H_2(g)}\)",
    r"\(\Delta G^\circ = -78000 + 178000 = 100000\) J/mol",
    "Now for the above reaction",
    r"\(\Delta G = \Delta G^\circ + RT\ln\left(\frac{P_{\mathrm{H_2}}}{P_{\mathrm{H_2O}}}\right)\)",
    r"To prevent the above reaction: \(\Delta G \geq 0\)",
    r"\(\Delta G^\circ + RT\ln\left(\frac{P_{\mathrm{H_2}}}{P_{\mathrm{H_2O}}}\right) \geq 0\)",
    r"\(10^4(\ln P_{\mathrm{H_2}} - \ln P_{\mathrm{H_2O}}) \geq -10^5\)",
    r"\(\ln P_{\mathrm{H_2}} \geq -10 + \ln P_{\mathrm{H_2O}}\)",
    r"\(\geq -10 + 2.3\log(0.01)\)",
    r"\(\ln P_{\mathrm{H_2}} \geq -10 + 4.6\)",
    r"\(\ln P_{\mathrm{H_2}} \geq -14.6\)",
    r"\(\therefore\) Minimum \(\ln P_{\mathrm{H_2}} = -14.6\)"))

q(13, "Chemical Kinetics",
  p(r"Consider the following reversible reaction,",
    r"\(\mathrm{A(g) + B(g) \rightleftharpoons AB(g)}\)",
    r"The activation energy of the backward reaction exceeds that of the forward reaction by 2 RT (in J mol<sup>&minus;1</sup>). If the pre-exponential factor of the forward reaction is 4 times that of the reverse reaction, the absolute value of \(\Delta G^\theta\) (in J mol<sup>&minus;1</sup>) for the reaction at 300 K is _____.",
    r"(Given: ln(2) = 0.7, RT = 2500 J mol<sup>&minus;1</sup> at 300 K and G is the Gibbs energy)"),
  [],
  {"value": 8500, "tolerance": 0},
  p(r"\(\mathrm{A(g) + B(g) \rightleftharpoons AB(g)}\)",
    r"\(E_{a_b} = E_{a_f} + 2RT\) \(\qquad\) &amp; \(\qquad\) \(A_f = 4A_b\)",
    r"Now, rate constant of forward reaction \(k_f = A_f e^{-E_{a_f}/RT}\)",
    r"Rate constant of reverse reaction \(K_b = A_b e^{-E_{a_b}/RT}\)",
    "Equilibrium constant",
    r"\(K_{eq} = \frac{K_f}{K_b} = \frac{A_f}{A_b}e^{-(E_{a_f} - E_{a_b})/RT} = 4e^{+2} = 4e^2\)",
    r"Now, \(\Delta G^\circ = -RT\ln K_{eq} = -2500\ln(4e^2)\)",
    r"\(= -2500(\ln 4 + \ln e^2)\)",
    r"\(= -2500(1.4 + 2) = -2500 \times 3.4 = -8500\) J/mole",
    r"\"Absolute value = 8500 J/mole\""))

at(11)

q(14, "Electrochemistry",
  p(r"Consider an electrochemical cell: \(\mathrm{A(s) | A^{n+}(aq, 2\ M) \| B^{2n+}(aq, 1\ M) | B(s)}\). The value of \(\Delta H^\circ\) for the cell reaction is twice that of \(\Delta G^\circ\) at 300 K. If the emf of the cell is zero, the \(\Delta S^\circ\) (in J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>) of the cell reaction per mole of B formed at 300 K is ____.",
    r"(Given: ln(2) = 0.7, R (universal gas constant) = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>. H, S and G are enthalpy, entropy and Gibbs energy, respectively.)"),
  [],
  {"value": -11.62, "tolerance": 0.01},
  p(r"\(\mathrm{A(s) | A^{n+}(aq, 2M) \| B^{2n+}(aq, 1M) | B(s)}\)",
    "Reactions",
    r"Anode: \((\mathrm{A \longrightarrow A^{n+} + ne^-}) \times 2\)",
    r"Cathode: \(\mathrm{B^{2n+} + 2ne^- \longrightarrow B}\)",
    "Overall reaction:",
    r"\(\mathrm{2A(s) + B^{2n+} \longrightarrow 2A^{n+} + B}\)",
    r"\(E = E^\circ - \frac{RT}{2nF}\ln Q\)",
    r"\(0 = E^\circ - \frac{RT}{2nF}\ln\frac{[\mathrm{A^{n+}}]^2}{[\mathrm{B^{2n+}}]}\)",
    r"\(E^\circ = \frac{RT}{2nF}\ln 4\)",
    r"Now \(\Delta G^\circ = -2nFE^\circ = \frac{-2nFRT}{2nF}\ln 4 = -RT\ln 4\).",
    r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ = 2\Delta G^\circ - T\Delta S^\circ\)",
    r"\(T\Delta S^\circ = \Delta G^\circ\)",
    r"\(\Delta S^\circ = \frac{\Delta G^\circ}{T} = \frac{-RT\ln 4}{T} = -R\ln 4\)",
    r"\(= -8.3 \times 2 \times 0.7 = -11.62\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>"))

at(12)

q(15, "Coordination Compounds",
  p(r"Match each set of hybrid orbitals from LIST-I with complex(es) given in LIST-II.",
    r"<b>LIST-I</b>",
    r"(P) \(dsp^2\)",
    r"(Q) \(sp^3\)",
    r"(R) \(sp^3d^2\)",
    r"(S) \(d^2sp^3\)",
    r"<b>LIST-II</b>",
    r"(1) \(\mathrm{[FeF_6]^{4-}}\)",
    r"(2) \(\mathrm{[Ti(H_2O)_3Cl_3]}\)",
    r"(3) \(\mathrm{[Cr(NH_3)_6]^{3+}}\)",
    r"(4) \(\mathrm{[FeCl_4]^{2-}}\)",
    r"(5) \(\mathrm{Ni(CO)_4}\)",
    r"(6) \(\mathrm{[Ni(CN)_4]^{2-}}\)",
    "The correct option is"),
  opts(r"P &rarr; 5; Q &rarr; 4, 6; R &rarr; 2, 3; S &rarr; 1",
       r"P &rarr; 5, 6; Q &rarr; 4; R &rarr; 3; S &rarr; 1, 2",
       r"P &rarr; 6; Q &rarr; 4, 5; R &rarr; 1; S &rarr; 2, 3",
       r"P &rarr; 4, 6; Q &rarr; 5, 6; R &rarr; 1, 2; S &rarr; 3"),
  ["C"],
  p(r"(P &rarr; 6); (Q &rarr; 4, 5); (R &rarr; 1); (S &rarr; 2, 3)",
    r"1. \(\mathrm{FeF_6^{4-}}\): \(3d^6\) and weak field ligand. \(\therefore\) Hybridization is \(sp^3d^2\)",
    r"2. \(\mathrm{[Ti(H_2O)_3Cl_3]}\): \(3d^1\) and weak field ligand. \(\therefore\) Hybridization is \(d^2sp^3\)",
    r"3. \(\mathrm{[Cr(NH_3)_6]^{3+}}\): \(3d^3\) and strong field ligand. \(\therefore\) Hybridization is \(d^2sp^3\)",
    r"4. \(\mathrm{[FeCl_4]^{2-}}\): \(3d^6\) and weak field ligand. \(\therefore\) Hybridization is \(sp^3\)",
    r"5. \(\mathrm{Ni(CO)_4}\): \(3d^{10}\). \(\therefore\) Hybridization is \(sp^3\)",
    r"6. \(\mathrm{[Ni(CN)_4]^{2-}}\): \(3d^8\). \(\therefore\) \(dsp^2\) hybridization"))

at(13)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The desired product X can be prepared by reacting the major product of the reactions in LIST-I with one or more appropriate reagents in LIST-II.",
    "(given, order of migratory aptitude: aryl > alkyl > hydrogen)",
    img(16, 13, (300, 185, 470, 315), "X: 2,2-diphenylpropanoic acid, a carbon bearing Ph, Ph, Me and COOH"),
    r"<b>LIST-I</b>",
    img(16, 13, (165, 335, 560, 810), "LIST-I: (P) a diol with two Ph and two Me groups, with H2SO4; (Q) an amino alcohol H2N, Ph, Ph, H, Me, OH with HNO2; (R) a diol with Ph, Ph, Me, Me with H2SO4; (S) a bromo alcohol Br, Ph, Ph, H, Me, OH with AgNO3"),
    r"<b>LIST-II</b>",
    r"(1) \(\mathrm{I_2}\), NaOH",
    r"(2) \(\mathrm{[Ag(NH_3)_2]OH}\)",
    r"(3) Fehling solution",
    r"(4) HCHO, NaOH",
    r"(5) NaOBr",
    "The correct option is"),
  opts(r"P &rarr; 1; Q &rarr; 2, 3; R &rarr; 1, 4; S &rarr; 2, 4",
       r"P &rarr; 1, 5; Q &rarr; 3, 4; R &rarr; 4, 5; S &rarr; 3",
       r"P &rarr; 1, 5; Q &rarr; 3, 4; R &rarr; 5; S &rarr; 2, 4",
       r"P &rarr; 1, 5; Q &rarr; 2, 3; R &rarr; 1, 5; S &rarr; 2, 3"),
  ["D"],
  p(img(16, 13, (95, 975, 1110, 1250), "P: pinacol-type rearrangement with H2SO4 gives the ketone (Ph)2(CH3)C-CO-CH3, which with I2/NaOH or NaOBr gives X"),
    img(16, 14, (95, 100, 1110, 800), "Q: HNO2 gives the aldehyde (Ph)2(CH3)C-CHO, oxidised by Fehling solution or [Ag(NH3)2]OH to X; R: H2SO4 gives the methyl ketone, converted to X by I2/NaOH or NaOBr; S: AgNO3 gives the aldehyde, converted to X by [Ag(NH3)2]OH or Fehling solution")))

at(14)

q(17, "Haloalkanes and Haloarenes",
  p(r"LIST-I contains reactions and LIST-II contains major products.",
    img(17, 14, (165, 850, 900, 1195), "LIST-I: (P) tert-butoxide sodium salt + tert-butyl bromide; (Q) tert-butyl methyl ether + HBr; (R) tert-butyl bromide + NaOMe; (S) tert-butoxide sodium salt + MeBr. LIST-II: (1) tert-butanol; (2) tert-butyl bromide; (3) tert-butyl methyl ether; (4) isobutene; (5) di-tert-butyl ether"),
    "Match each reaction in LIST-I with one or more products in LIST-II and choose the correct option."),
  opts(r"P &rarr; 1, 5; Q &rarr; 2; R &rarr; 3; S &rarr; 4",
       r"P &rarr; 1, 4; Q &rarr; 2; R &rarr; 4; S &rarr; 3",
       r"P &rarr; 1, 4; Q &rarr; 1, 2; R &rarr; 3, 4; S &rarr; 4",
       r"P &rarr; 4, 5; Q &rarr; 4; R &rarr; 4; S &rarr; 3, 4"),
  ["B"],
  p(img(17, 15, (95, 110, 1100, 820), "P: E2 gives tert-butanol (1) and isobutene (4); Q: HBr gives tert-butyl bromide (2) and methanol; R: NaOMe, E2 gives isobutene (4); S: SN2 with MeBr gives tert-butyl methyl ether (3)")))

at(15)

q(18, "Equilibrium",
  p(r"Dilution processes of different aqueous solutions, with water, are given in LIST-I. The effects of dilution of the solution on \([\mathrm{H^+}]\) are given in LIST-II.",
    r"(Note: degree of dissociation (\(\alpha\)) of weak acid and weak base is \(\lt\lt\)1; degree of hydrolysis of salt \(\lt\lt\)1; \([\mathrm{H^+}]\) represents the concentration of \(\mathrm{H^+}\) ions)",
    r"<b>LIST-I</b>",
    r"(P) (10 mL of 0.1 M NaOH + 20 mL of 0.1 M acetic acid) diluted to 60 mL",
    r"(Q) (20 mL of 0.1 M NaOH + 20 mL of 0.1 M acetic acid) diluted to 80 mL",
    r"(R) (20 mL of 0.1 M HCl + 20 mL of 0.1 M ammonia solution) diluted to 80 mL",
    r"(S) 10 mL saturated solution of \(\mathrm{Ni(OH)_2}\) in equilibrium with excess solid \(\mathrm{Ni(OH)_2}\) is diluted to 20 mL (solid \(\mathrm{Ni(OH)_2}\) is still present after dilution).",
    r"<b>LIST-II</b>",
    r"(1) the value of \([\mathrm{H^+}]\) does not change on dilution",
    r"(2) the value of \([\mathrm{H^+}]\) changes to half of its initial value on dilution",
    r"(3) the value of \([\mathrm{H^+}]\) changes to two times of its initial value on dilution",
    r"(4) the value of \([\mathrm{H^+}]\) changes to \(\frac{1}{\sqrt{2}}\) times of its initial value on dilution",
    r"(5) the value of \([\mathrm{H^+}]\) changes to \(\sqrt{2}\) times of its initial value on dilution",
    "Match each process given in LIST-I with one or more effect(s) in LIST-II. The correct option is"),
  opts(r"P &rarr; 4; Q &rarr; 2; R &rarr; 3; S &rarr; 1",
       r"P &rarr; 4; Q &rarr; 3; R &rarr; 2; S &rarr; 3",
       r"P &rarr; 1; Q &rarr; 4; R &rarr; 5; S &rarr; 3",
       r"P &rarr; 1; Q &rarr; 5; R &rarr; 4; S &rarr; 1"),
  ["D"],
  p(r"(P &rarr; 1); (Q &rarr; 5); (R &rarr; 4); (S &rarr; 1)",
    r"(P) \(\mathrm{NaOH + CH_3COOH \longrightarrow CH_3COONa + H_2O}\); m.mole: 1, 2",
    r"Now solution contains 1 m.mole \(\mathrm{CH_3COOH}\) &amp; 1 m.mole \(\mathrm{CH_3COONa}\) in 30 ml solution. It is a buffer solution. \(\therefore\) \([\mathrm{H^+}]\) does not change with dilution.",
    r"(Q) \(\mathrm{NaOH + CH_3COOH \longrightarrow CH_3COONa + H_2O}\); m.mole: 2, 2",
    r"Now solution contains 2 m.mole of \(\mathrm{CH_3COONa}\) in 40 ml solution (salt of weak acid strong base)",
    r"\([\mathrm{H^+}]_{\text{initial}} = \sqrt{\frac{K_wK_a}{C}}\)",
    r"Now on dilution upto 80 ml, conc. becomes \(\frac{C}{2}\).",
    r"\(\therefore [\mathrm{H^+}]_{\text{new}} = \sqrt{\frac{K_wK_a}{C/2}} = [\mathrm{H^+}]_{\text{initial}} \times \sqrt{2}\)",
    r"(R) \(\mathrm{HCl + NH_3 \longrightarrow NH_4Cl}\); m.mole: 2, 2",
    r"Now solution contains 2 m.mole of \(\mathrm{NH_4Cl}\) in 40 ml solution (salt of SA &amp; WB)",
    r"\([\mathrm{H^+}]_{\text{initial}} = \sqrt{\frac{K_wC}{K_b}}\)",
    r"Now on dilution upto 80 ml, new conc. becomes \(\frac{C}{2}\).",
    r"\(\therefore [\mathrm{H^+}]_{\text{new}} = \sqrt{\frac{K_w}{K_b}\cdot\frac{C}{2}} = \frac{[\mathrm{H^+}]_{\text{initial}}}{\sqrt{2}}\)",
    r"(S) \(\mathrm{Ni(OH)_2(s) \longrightarrow Ni^{2+} + 2OH^-}\)",
    r"\(\because\) it is sparingly soluble salt",
    r"\(\therefore\) on dilution \([\mathrm{OH^-}]\) conc. in saturated solution of \(\mathrm{Ni(OH)_2}\) remains const.",
    r"\(\therefore [\mathrm{H^+}]_{\text{new}} = [\mathrm{H^+}]_{\text{initial}}\)"))

paper.save()
