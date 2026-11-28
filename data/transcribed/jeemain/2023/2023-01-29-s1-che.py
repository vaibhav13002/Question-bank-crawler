"""29 Jan 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-answers PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-29-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Alcohols, Phenols and Ethers",
  p(r"The increasing order of \(\mathrm{pK_a}\) for the following phenols is",
    "(A) 2,4-Dinitrophenol", "(B) 4-Nitrophenol", "(C) 2, 4, 5-Trimethylphenol", "(D) Phenol", "(E) 3-Chlorophenol"),
  opts("(A), (E), (B), (D), (C)", "(C), (E), (D), (B), (A)", "(C), (D), (E), (B), (A)", "(A), (B), (E), (D), (C)"),
  ["D"],
  p(img(31, 2, (170, 485, 830, 620), "structures: (A) 2,4-dinitrophenol, (B) 4-nitrophenol, (C) 2,4,5-trimethylphenol, (D) phenol, (E) a chlorophenol (Cl drawn para to OH)"),
    r"Increasing order of \(\mathrm{pK_a}\) means the most acidic will be placed first.",
    r"\(-M\) groups at ortho and para position increase the acidic strength in phenol, hence (A) is most acidic.",
    r"\(+M\), hyperconjugation, \(+I\) decrease the \(K_a\) value, hence (C) is least acidic."),
  note="The question names 3-chlorophenol for (E) but the source's figure draws the chlorine para to OH; the answer is the same either way.")

q(32, "Practical Chemistry",
  p(r"During the borax bead test with \(\mathrm{CuSO_4}\), a blue green colour of the bead was observed in oxidising flame due to the formation of"),
  opts(r"\(\mathrm{Cu_3B_2}\)", r"\(\mathrm{Cu(BO_2)_2}\)", r"\(\mathrm{Cu}\)", r"\(\mathrm{CuO}\)"),
  ["B"],
  p(r"\(\mathrm{CuSO_4 \xrightarrow{\Delta} CuO + SO_3}\)",
    r"\(\mathrm{CuO + B_2O_3 \longrightarrow Cu(BO_2)_2}\) (Blue-green)"))

q(33, "General Principles and Processes of Isolation of Elements",
  p("The reaction representing the Mond process for metal refining is ____________."),
  opts(r"\(\mathrm{Ni + 4CO \xrightarrow{\Delta} Ni(CO)_4}\)",
       r"\(\mathrm{2K[Au(CN)_2] + Zn \xrightarrow{\Delta} K_2[Zn(CN)_4] + 2Au}\)",
       r"\(\mathrm{Zr + 2I_2 \xrightarrow{\Delta} ZrI_4}\)",
       r"\(\mathrm{ZnO + C \xrightarrow{\Delta} Zn + CO}\)"),
  ["A"],
  p(r"Mond's process is : \(\mathrm{Ni + 4CO \xrightarrow{\Delta} Ni(CO)_4}\)"))

at(3)

q(34, "Chemistry in Everyday Life",
  p("Match List I with List II.",
    "<table><tr><th></th><th>List-I (Antimicrobials)</th><th></th><th>List-II (Names)</th></tr>"
    "<tr><td>(A)</td><td>Narrow Spectrum Antibiotic</td><td>(I)</td><td>Furacin</td></tr>"
    "<tr><td>(B)</td><td>Antiseptic</td><td>(II)</td><td>Sulphur dioxide</td></tr>"
    "<tr><td>(C)</td><td>Disinfectants</td><td>(III)</td><td>Penicillin G</td></tr>"
    "<tr><td>(D)</td><td>Broad spectrum antibiotic</td><td>(IV)</td><td>Chloramphenicol</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(III), (B)-(I), (C)-(II), (D)-(IV)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(I), (B)-(II), (C)-(IV), (D)-(III)"),
  ["A"], None)

q(35, "Chemical Bonding and Molecular Structure",
  p("The bond dissociation energy is highest for"),
  opts(r"\(\mathrm{F_2}\)", r"\(\mathrm{Cl_2}\)", r"\(\mathrm{I_2}\)", r"\(\mathrm{Br_2}\)"),
  ["B"],
  p(r"In \(\mathrm{F_2}\), due to small size, lone pair - lone pair repulsion is high, so the bond dissociation energy is low.",
    "<table><tr><th>Halogens</th><th>Bond dissociation energy (kJ/mol)</th></tr>"
    r"<tr><td>\(\mathrm{F_2}\)</td><td>158.8</td></tr>"
    r"<tr><td>\(\mathrm{Cl_2}\)</td><td>242.6</td></tr>"
    r"<tr><td>\(\mathrm{Br_2}\)</td><td>192.8</td></tr>"
    r"<tr><td>\(\mathrm{I_2}\)</td><td>151.1</td></tr></table>",
    r"Order of bond dissociation energy is Cl - Cl \(\gt\) Br - Br \(\gt\) F - F \(\gt\) I - I."))

q(36, "Environmental Chemistry",
  p("Correct statement about smog is:"),
  opts(r"Both \(\mathrm{NO_2}\) and \(\mathrm{SO_2}\) are present in classical smog.",
       "Classical smog also has high concentration of oxidizing agents.",
       r"\(\mathrm{NO_2}\) is present in classical smog.",
       "Photochemical smog has high concentration of oxidizing agents."),
  ["D"],
  p("Photochemical smog has high concentration of oxidising agent like oxides of nitrogen, oxides of sulphur, acrolein and ozone."))

q(37, "Haloalkanes and Haloarenes",
  p("Identify the correct order for the given property for following compounds.",
    img(37, 3, (170, 1140, 1000, 1395), "five property comparisons drawn as structures: (A) boiling points of chloroethane, 1-chloropropane and 1-chlorobutane in increasing order; (B) densities of bromoethane, chloroethane and iodoethane in increasing order; (C) boiling points of bromoethane, 2-bromopropane and a tribromo compound in increasing order; (D) densities of a bromo-iodo, a 1-bromopropane and a bromo-chloro compound in increasing order"),
    img(37, 4, (170, 125, 1000, 188), "(E) Boiling point: 1-chlorobutane, 1-chloro-3-methylbutane and a tertiary chloride, in increasing order of boiling point")),
  opts("(B), (C) and (D) only", "(A), (C) and (E) only", "(A), (C) and (D) only", "(A), (B) and (E) only"),
  ["B"],
  p(r"BP for almost same alkyl groups follows the order RI \(\gt\) RBr, RCl \(\gt\) RF and in general BP \(\propto\) homologous series.",
    "Density of halides increases with number of carbon atoms and with mass of the halogen present."))

at(4)

q(38, "States of Matter",
  p("For 1 mole of gas, the plot of pV vs p is the pressure and V",
    img(38, 4, (310, 450, 570, 665), "graph of PV against P: a curve starting at the dashed ideal-gas line, dipping to a minimum near point A, then rising through point B"),
    "What is the value of compressibility factor at point A?"),
  opts(r"\(1 - \frac{b}{V}\)", r"\(1 - \frac{a}{RTV}\)", r"\(1 + \frac{b}{V}\)", r"\(1 + \frac{a}{RTV}\)"),
  ["B"],
  p("For 1 mole of real gas",
    r"\(\left(p + \frac{a}{V^2}\right)(V - b) = RT\)",
    "In low pressure range",
    r"\(\left(p + \frac{a}{V^2}\right)V = RT\)",
    r"\(\Rightarrow PV + \frac{a}{V} = RT\)",
    r"\(\frac{PV}{RT} + \frac{a}{VRT} = 1\)",
    r"\(Z = 1 - \frac{a}{VRT}\)"))

q(39, "Hydrogen",
  p("Which of the given compounds can enhance the efficiency of hydrogen storage tank?"),
  opts(r"\(\mathrm{Li/P_4}\)", "Di-isobutylaluminium hydride", r"\(\mathrm{SiH_4}\)", r"\(\mathrm{NaNi_5}\)"),
  ["D"],
  p(r"Tanks of metal alloy like \(\mathrm{NaNi_5}\), \(\mathrm{Ti{-}TiH_2}\), \(\mathrm{Mg{-}MgH_2}\) etc., are in use for storage of dihydrogen."))

at(5)

q(40, "Biomolecules",
  p("Number of cyclic tripeptides formed with 2 amino acids A and B is:"),
  opts("2", "4", "3", "5"),
  ["B"],
  p("AAA, BBB, ABA, BAB are 4 possible cyclic structures."))

q(41, "The s-Block Elements",
  p(r"The magnetic behaviour of \(\mathrm{Li_2O}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{KO_2}\), respectively, are"),
  opts("diamagnetic, paramagnetic and diamagnetic", "diamagnetic, diamagnetic and paramagnetic",
       "paramagnetic, paramagnetic and diamagnetic", "paramagnetic, diamagnetic and paramagnetic"),
  ["B"],
  p(r"\(\mathrm{O^{2-}}\) and \(\mathrm{O_2^{2-}}\) are diamagnetic, \(\mathrm{O_2^-}\) is paramagnetic."))

q(42, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product 'P' for the following sequence of reactions is:",
    img(42, 5, (170, 530, 900, 645), "PhCO-CH2CH2CH2-CONH2 treated with (1) Zn-Hg/HCl, (2) LiAlH4, (3) H3O+ gives P, the major product")),
  opts(img(42, 5, (170, 655, 500, 745), "Ph-CH(OH)-(CH2)4-NH2"),
       img(42, 5, (595, 650, 880, 740), "Ph-CH(OH)-(CH2)4-OH"),
       img(42, 5, (170, 745, 500, 830), "Ph-CH(OH)-(CH2)4-CH(OH)NH2"),
       img(42, 5, (595, 780, 880, 830), "Ph-(CH2)5-NH2")),
  ["D"],
  p(img(42, 5, (170, 880, 800, 1125), "Zn-Hg/HCl reduces the ketone C=O to CH2 giving Ph-CH2-(CH2)3-CONH2, then LiAlH4 reduces the amide to the amine Ph-(CH2)5-NH2")))

q(43, "Coordination Compounds",
  p("Chiral complex from the following is:", r"Here en = ethylene diamine"),
  opts(r"\(\mathrm{cis{-}[PtCl_2(NH_3)_2]}\)", r"\(\mathrm{trans{-}[PtCl_2(en)_2]^{2+}}\)",
       r"\(\mathrm{trans{-}[Co(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{cis{-}[PtCl_2(en)_2]^{2+}}\)"),
  ["D"],
  p(img(43, 6, (160, 120, 570, 260), "cis-[PtCl2(en)2]2+ drawn as an octahedral complex with two en ligands and two cis chlorides"),
    r"\(\mathrm{cis{-}[PtCl_2(en)_2]^{2+}}\) is chiral."))

at(6)

q(44, "The s-Block Elements",
  p("The correct order of hydration enthalpies is",
    r"(A) \(\mathrm{K^+}\) (B) \(\mathrm{Rb^+}\) (C) \(\mathrm{Mg^{2+}}\) (D) \(\mathrm{Cs^+}\) (E) \(\mathrm{Ca^{2+}}\)",
    "Choose the correct answer from the options given below:"),
  opts("C > E > A > B > D", "C > E > A > D > B", "C > A > E > B > D", "E > C > A > B > D"),
  ["A"],
  p(r"\(\mathrm{Mg^{2+} \gt Ca^{2+} \gt K^+ \gt Rb^+ \gt Cs^+}\)", "As the size decreases, hydration energy increases."))

q(45, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I (Reaction)</th><th></th><th>List-II (Reagents)</th></tr>"
    "<tr><td>(A)</td><td>Hoffmann Degradation</td><td>(I)</td><td>Conc. KOH, \\(\\Delta\\)</td></tr>"
    "<tr><td>(B)</td><td>Clemenson reduction</td><td>(II)</td><td>\\(\\mathrm{CHCl_3}\\), \\(\\mathrm{NaOH/H_3O^{\\oplus}}\\)</td></tr>"
    "<tr><td>(C)</td><td>Cannizaro reaction</td><td>(III)</td><td>\\(\\mathrm{Br_2}\\), NaOH</td></tr>"
    "<tr><td>(D)</td><td>Reimer-Tiemann Reaction</td><td>(IV)</td><td>Zn-Hg, HCl</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)",
       "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)"),
  ["B"], p("Based on Facts."))

q(46, "The p-Block Elements",
  p(r"\"A\" obtained by Ostwald's method involving air oxidation of \(\mathrm{NH_3}\), upon further air oxidation produces \"B\". \"B\" on hydration forms an oxoacid of Nitrogen along with evolution of \"A\". The oxyacid also produces \"A\" gives positive brown ring test.",
    "Identify and A and B, respectively."),
  opts(r"NO, \(\mathrm{NO_2}\)", r"\(\mathrm{NO_2}\), \(\mathrm{N_2O_4}\)", r"\(\mathrm{N_2O_3}\), \(\mathrm{NO_2}\)", r"\(\mathrm{NO_2}\), \(\mathrm{N_2O_5}\)"),
  ["A"],
  p(r"\(\mathrm{4NH_3 + 5O_2 \longrightarrow 4NO + 6H_2O}\) (A = NO)",
    r"\(\mathrm{2NO + O_2 \xrightarrow{\Delta} 2NO_2}\) (B = \(\mathrm{NO_2}\))",
    r"\(\mathrm{NO_2 + H_2O \longrightarrow HNO_2 + HNO_3}\)",
    r"\(\mathrm{HNO_2 \longrightarrow NO + H_2O + HNO_3}\)"))

at(7)

q(47, "Structure of Atom",
  p(r"The shortest wavelength of hydrogen atom in Lyman series is \(\lambda\). The longest wavelength in Balmer series of \(\mathrm{He^+}\) is"),
  opts(r"\(\frac{9\lambda}{5}\)", r"\(\frac{36\lambda}{5}\)", r"\(\frac{5\lambda}{9}\)", r"\(\frac{5}{9\lambda}\)"),
  ["A"],
  p(r"(1) For hydrogen atom (Z = 1): \(\left(\frac{1}{\lambda}\right)_H = R_H (1)^2 \left[\frac{1}{1^2} - \frac{1}{\infty^2}\right]\) \(\rightarrow\) last line",
    r"(2) For \(\mathrm{He^+}\) atom (Z = 2): \(\left(\frac{1}{\lambda}\right)_{He^+} = R_H (2)^2 \left[\frac{1}{2^2} - \frac{1}{3^2}\right] = R_H\left[1 - \frac{4}{9}\right] = R_H\left(\frac{5}{9}\right)\) \(\rightarrow\) first line",
    r"From (1) and (2): \(\frac{\lambda_{He^+}}{\lambda_H} = \frac{9}{5}\)",
    r"\(\lambda_{He^+} = \frac{9\lambda}{5}\)"))

q(48, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Compound that will give positive Lassaigne's test for both nitrogen and halogen is:"),
  opts(r"\(\mathrm{NH_2OH.HCl}\)", r"\(\mathrm{CH_3NH_2HCl}\)", r"\(\mathrm{NH_4Cl}\)", r"\(\mathrm{N_2H_4HCl}\)"),
  ["B"],
  p("Lassaigne test for both nitrogen and halogen is given by the compound which has C, N as well as X atom in the compound."))

q(49, "The d- and f-Block Elements",
  p(r"The standard electrode potential (\(\mathrm{M^{3+}/M^{2+}}\)) for V, Cr, Mn and Co are -0.26 V, -0.41 V, +1.57 V and 1.97 V, respectively. The metal ions which can liberate \(\mathrm{H_2}\) from a dilute acid are"),
  opts(r"\(\mathrm{V^{2+}}\) and \(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Mn^{2+}}\) and \(\mathrm{Co^{2+}}\)",
       r"\(\mathrm{Cr^{2+}}\) and \(\mathrm{Co^{2+}}\)", r"\(\mathrm{V^{2+}}\) and \(\mathrm{Cr^{2+}}\)"),
  ["D"],
  p(r"The metal ion which has a reduction potential less than that of \(\mathrm{H^+|H_2}\) (\(E^0 = 0\)) can release \(\mathrm{H_2}\) on reaction with dilute acid. So, \(\mathrm{V^{2+}}\) and \(\mathrm{Cr^{2+}}\) reduce \(\mathrm{H^+}\) to \(\mathrm{H_2}\)."))

q(50, "Surface Chemistry",
  p(r"Which of the following salt solutions would coagulate the colloid solution formed when \(\mathrm{FeCl_3}\) is added to NaOH solution, at the fastest rate?"),
  opts(r"10 mL of 0.1 mol dm\(^{-3}\) \(\mathrm{AlCl_3}\)", r"10 mL of 0.2 mol dm\(^{-3}\) \(\mathrm{AlCl_3}\)",
       r"10 mL of 0.15 mol dm\(^{-3}\) \(\mathrm{CaCl_2}\)", r"10 mL of 0.1 mol dm\(^{-3}\) \(\mathrm{Na_2SO_4}\)"),
  ["B"],
  p(r"When \(\mathrm{FeCl_3}\) is added to NaOH solution, a negatively charged sol is formed. So \(\mathrm{Al^{3+}}\) with more concentration has high coagulation power."))

q(51, "Coordination Compounds",
  p(r"The sum of bridging carbonyl is \(\mathrm{W(CO)_6}\) and \(\mathrm{Mn_2(CO)_{10}}\) is ____________."),
  [], {"value": 0, "tolerance": 0},
  p(img(51, 8, (170, 125, 640, 305), "Mn2(CO)10 with a Mn-Mn bond and five terminal CO on each Mn (X = 0 bridging CO); W(CO)6 with six terminal CO (Y = 0)"),
    "X + Y = 0"))

at(8)

q(52, "Electrochemistry",
  p(r"Following figure shows dependence of molar conductance of two electrolytes on concentration, \(\Lambda_m^o\) is the limiting molar conductivity.",
    img(52, 8, (470, 395, 710, 620), "graph of molar conductivity against square root of concentration: curve A falls steeply and flattens, straight line B slopes gently down"),
    "The number of incorrect statement(s) from the following is ________________.",
    r"(A) \(\Lambda_m^o\) for electrolyte A is obtained by extrapolation",
    r"(B) For electrolyte B, \(\Lambda_m\) vs \(\sqrt{c}\) graph is a straight line with intercept equal to \(\Lambda_m^o\)",
    "(C) At infinite dilution, the value of degree of dissociation approaches zero for electrolyte B.",
    r"(D) \(\Lambda_m^o\) for any electrolyte A or B can be calculated using \(\lambda^o\) for individual ions."),
  [], {"value": 2, "tolerance": 0},
  p("Both (A) and (C) are incorrect."))

q(53, "Chemical Bonding and Molecular Structure",
  p("The number of molecules or ions from the following which do not have odd number of electrons are ____.",
    r"(A) \(\mathrm{NO_2}\)", r"(B) \(\mathrm{ICl_4^-}\)", r"(C) \(\mathrm{BrF_3}\)", r"(D) \(\mathrm{ClO_2}\)", r"(E) \(\mathrm{NO_2^+}\)", "(F) NO"),
  [], {"value": 3, "tolerance": 0},
  p("<table><tr><th>Species</th><th>Total electron</th></tr>"
    r"<tr><td>\(\mathrm{NO_2}\)</td><td>23</td></tr>"
    r"<tr><td>\(\mathrm{ICl_4^-}\)</td><td>122</td></tr>"
    r"<tr><td>\(\mathrm{BrF_3}\)</td><td>62</td></tr>"
    r"<tr><td>\(\mathrm{ClO_2}\)</td><td>33</td></tr>"
    r"<tr><td>\(\mathrm{NO_2^+}\)</td><td>22</td></tr>"
    r"<tr><td>NO</td><td>15</td></tr></table>",
    r"\(\mathrm{ICl_4^-}\), \(\mathrm{BrF_3}\) and \(\mathrm{NO_2^+}\) do not have an odd number of electrons. \(\mathrm{NO_2}\), \(\mathrm{ClO_2}\) and NO have an odd number of electrons."),
  note="The source prints NTA answer 3 and its own key as 2, but its working (three species with an even number of electrons) gives 3; the key line 2 is taken as a typo.")

at(9)

q(54, "Hydrocarbons",
  p(r"17 mg of a hydrocarbon (M.F. \(\mathrm{C_{10}H_{16}}\)) takes up 8.40 mL of the \(\mathrm{H_2}\) gas measured at 0\(^\circ\)C and 760 mm of Hg. Ozonolysis of the same hydrocarbon yields",
    img(54, 9, (170, 180, 650, 240), "ozonolysis products: acetone CH3-CO-CH3, formaldehyde H-CHO, and OHC-CH2-CH2-CH2-CO-CHO"),
    "The number of double bond/s present in the hydrocarbon is ________."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{C_{10}H_{16}}\) has DU = 3",
    "Now millimoles of hydrocarbon and \\(\\mathrm{H_2}\\) gas are as follows respectively:",
    r"\(\frac{17}{136}\) = millimoles of hydrocarbon = 0.125",
    r"\(\frac{8.40}{22400} \times 10^3\) = 0.375 millimoles of \(\mathrm{H_2}\) gas",
    r"Hence, they are in ratio 1 : 3 to confirm 3 \(\pi\) bonds in the molecule."))

q(55, "Equilibrium",
  p(r"Water decomposes at 2300 K",
    r"\(\mathrm{H_2O(g) \rightarrow H_2(g) + \frac{1}{2}O_2(g)}\)",
    "The percent of water decomposing at 2300 K and 1 bar is ____________ (Nearest integer).",
    r"Equilibrium constant for the reactions is \(2 \times 10^{-3}\) at 2300 K."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{H_2O(g) \rightleftharpoons H_2(g) + \frac{1}{2}O_2(g)}\)",
    r"\(1-\alpha \qquad \alpha \qquad \alpha/2\)",
    r"\(K_p = \frac{\alpha\left(\frac{\alpha}{2}\right)^{1/2}}{1-\alpha} = 2 \times 10^{-3}\)",
    r"\(= \frac{(\alpha)^{3/2}}{\sqrt{2}\,(1-\alpha)} = 2 \times 10^{-3}\)",
    r"\(= (\alpha)^{3/2} = 2\sqrt{2} \times 10^{-3}\) (\(\alpha \ll 1\))",
    r"\((\alpha)^{3/2} = \sqrt{8} \times 10^{-3}\)",
    r"\((\alpha)^3 = (2)^3 \times 10^{-6}\)",
    r"\(\alpha = 2 \times 10^{-2}\)",
    r"\(\%\alpha = 2 \times 10^{-2} \times 100 = 2\)"))

at(10)

q(56, "Practical Chemistry",
  p(r"Following chromatogram was developed by adsorption of compound 'A' on a 6 cm TLC glass plate. Retardation factor of the compound 'A' is ____________ \(\times 10^{-1}\).",
    img(56, 10, (250, 195, 790, 445), "TLC plate 6 cm tall: baseline 0.5 cm above the bottom edge, solvent front 0.5 cm below the top edge, compound A spot 3.5 cm from the bottom edge")),
  [], {"value": 6, "tolerance": 0}, None)

q(57, "Solutions",
  p(r"Solid Lead nitrate is dissolved in 1 litre of water. The solution was found to boil at 100.15\(^\circ\)C. When 0.2 mol of NaCl is added to the resulting solution, it was observed that the solution froze at -0.8\(^\circ\)C. The solubility product of \(\mathrm{PbCl_2}\) formed is ____________ \(\times 10^{6}\) at 298 K. (Nearest integer)",
    r"Given: \(K_b = 0.5\) K kg mol\(^{-1}\) and \(K_f = 1.8\) K kg mol\(^{-1}\). Assume molality to be equal to molarity in all cases."),
  [], {"value": 13, "tolerance": 0},
  p(r"\(\mathrm{Pb(NO_3)_2 \rightarrow Pb^{2+} + 2NO_3^-}\)",
    r"\(\Delta T_b = i k_b m\)",
    r"\((100.15 - 100) = 3 \times 0.5 \times m\)",
    r"\(0.15 = 1.5 \times m\)",
    r"\(m = \frac{0.15}{1.5} = 0.1\)",
    r"No. of moles of \(\mathrm{Pb^{2+}}\) = 0.1",
    r"\(\mathrm{NaCl \longrightarrow Na^+ + Cl^-}\) (0.2, 0.2, 0.2)",
    r"\(\mathrm{Pb^{2+} + 2Cl^- \longrightarrow PbCl_2 \downarrow}\): initially 0.1 and 0.2; at the end \((0.1-\alpha)\), \((0.2-2\alpha)\) and \(2\alpha\)",
    r"\(\Delta T_f = i \times k_f \times m\)",
    r"\(0.8 = 1.8\left[\frac{0.1-\alpha + 0.2-2\alpha + 0.2 + 0.2}{1}\right]\)",
    r"\(0.8 = 1.8[0.7 - 3\alpha]\)",
    r"\(\alpha = \frac{1.8 \times 0.7 - 0.8}{1.8 \times 3} = 0.085\)",
    r"\([\mathrm{Pb^{2+}}] = 0.1 - 0.085 = 0.015\)",
    r"\([\mathrm{Cl^-}] = 0.2 - 0.085 \times 2 = 0.03\)",
    r"\(\mathrm{PbCl_2 \rightleftharpoons Pb^{2+} + 2Cl^-}\)",
    r"\(K_{sp} = [\mathrm{Pb^{2+}}][\mathrm{Cl^-}]^2\)",
    r"\(K_{sp} = 13.5 \times 10^{-6}\)"),
  note=r"The question prints '\(\times 10^{6}\)' but the working gives \(K_{sp} = 13.5 \times 10^{-6}\), so \(10^{-6}\) is meant. NTA's key is 13.")

at(11)

q(58, "Chemical Kinetics",
  p("For certain chemical reaction X\\(\\rightarrow\\)Y, the rate of formation of product is plotted against the time as shown in the figure. The number of correct statement/s from the following is ____________.",
    img(58, 11, (250, 200, 730, 455), "rate of formation of product against time: region I linear, region II asymptotic, region III constant"),
    "(A) Over all order of this reaction is one",
    "(B) Order of this reaction can't be determined",
    "(C) In region I and III, the reaction is of first and zero order respectively",
    "(D) In region-II, the reaction is on first order",
    "(E) In region-II, the order of reaction is in the range of 0.1 to 0.9."),
  [], {"value": 2, "tolerance": 0},
  p("(B) Order of this reaction can't be determined.",
    "(C) In region I and III, the reaction is of first and zero order respectively."))

q(59, "Thermodynamics",
  p("Consider the following reaction approaching equilibrium at 27\\(^\\circ\\)C and 1 atm pressure",
    r"\(\mathrm{A + B \underset{K_b = 10^2}{\overset{K_F = 10^3}{\rightleftharpoons}} C + D}\)",
    r"The standard Gibbs' energy change (\(\Delta_r G^\circ\)) at 27\(^\circ\)C is (-) ____________ kJ mol\(^{-1}\) (Nearest integer).",
    r"(Given: R = 8.3 J K\(^{-1}\)mol\(^{-1}\) and ln 10 = 2.3)"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(K_{eq} = \frac{K_f}{K_b} = \frac{10^3}{10^2} = 10\)",
    r"\(\Delta G^\circ = -RT \ln K_{eq}\)",
    r"\(= -8.3 \times 300 \ln(10)\)",
    r"\(= -8.3 \times 300 \times 2.3\)",
    r"\(= -5.72 \times 10^3\) J mol\(^{-1}\)",
    r"\(= -5.72\) kJ mol\(^{-1}\)",
    r"\(\approx 6\) kJ mol\(^{-1}\)"))

at(12)

q(60, "Equilibrium",
  p(r"Millimoles of calcium hydroxide required to produce mL of the aqueous solution of pH 12 is x \(\times 10^{-1}\). the value of x is ____________ (Nearest integer).",
    "Assume complete dissociation."),
  [], {"value": 5, "tolerance": 0},
  p(r"pH = 12 \(\Rightarrow\) pOH = 2 so \([\mathrm{OH^-}] = 10^{-2}\) M.",
    r"Millimole of \([\mathrm{OH^-}] = 10^{-2} \times 100 = 1\)",
    r"\(\mathrm{Ca(OH)_2(s) \longrightarrow Ca^{2+}(aq.) + 2OH^-(aq.)}\): \(\frac{1}{2}\) millimole gives 1 millimole",
    r"Millimole of \(\mathrm{Ca(OH)_2} = \frac{1}{2} = 5 \times 10^{-1}\) millimole."),
  note="The question omits the volume (100 mL, used in the working) before 'mL'.")

paper.save()
