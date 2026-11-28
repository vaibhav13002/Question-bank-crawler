"""7 Apr 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Coordination Compounds",
  p(r"'X' is the number of acidic oxides among \(\mathrm{VO_2}\), \(\mathrm{V_2O_3}\), \(\mathrm{CrO_3}\), \(\mathrm{V_2O_5}\) and \(\mathrm{Mn_2O_7}\). The primary valency of cobalt in \(\mathrm{[Co(H_2NCH_2CH_2NH_2)_3]_2(SO_4)_3}\) is Y. The value of X + Y is :"),
  opts("5", "4", "2", "3"),
  ["A"],
  p(r"\(\mathrm{CrO_3}\) = acidic, \(\mathrm{Mn_2O_7}\) = acidic, so X = 2.",
    r"\(\mathrm{[Co(H_2NCH_2CH_2NH_2)_3]_2(SO_4)_3 \rightleftharpoons 2[Co(H_2NCH_2CH_2NH_2)_3]^{3+} + 3SO_4^{2-}}\) (Co is in the +3 state).",
    "Primary valency = 3, so Y = 3.", "X + Y = 5"))

q(52, "Haloalkanes and Haloarenes",
  p("Match List-I with List-II.",
    img(52, 2, (172, 497, 1082, 1102), "table: List-I conversions (A) chlorobenzene to phenol, (B) 4-chloronitrobenzene to 4-nitrophenol, (C) 1-chloro-2,4-dinitrobenzene to 2,4-dinitrophenol, (D) 2-chloro-1,3,5-trinitrobenzene (picryl chloride) to picric acid; List-II reagents (i) warm H2O, (ii) (a) NaOH, 368 K; (b) H3O+, (iii) (a) NaOH, 443 K; (b) H3O+, (iv) (a) NaOH, 623 K, 300 atm, 300 atm; (b) H3O+"),
    "Choose the correct answer from the options given below :"),
  opts("(A)–(IV), (B)–(III), (C)–(I), (D)–(II)", "(A)–(III), (B)–(IV), (C)–(II), (D)–(I)",
       "(A)–(IV), (B)–(III), (C)–(II), (D)–(I)", "(A)–(II), (B)–(III), (C)–(I), (D)–(IV)"),
  ["C"],
  p(r"In \(\mathrm{ArS_N2}\), the rate of reaction increases as the number of \(-M\) groups at the ortho and para positions of chlorobenzene increases."))

q(53, "Coordination Compounds",
  p(r"The number of unpaired electrons responsible for the paramagnetic nature of the following complex species are respectively :",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\), \(\mathrm{[FeF_6]^{3-}}\), \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[Mn(CN)_6]^{3-}}\)"),
  opts("1, 5, 5, 2", "1, 4, 4, 2", "1, 5, 4, 2", "1, 1, 4, 2"),
  ["C"],
  p(r"\(\mathrm{[Fe(CN)_6]^{3-}}\): \(\mathrm{Fe^{3+}}\), \(3d^5\), \(t_{2g}^{2,2,1}e_g^{0,0}\), unpaired electrons = 1",
    r"\(\mathrm{[FeF_6]^{3-}}\): \(\mathrm{Fe^{3+}}\), \(3d^5\), \(t_{2g}^{1,1,1}e_g^{1,1}\), unpaired electrons = 5",
    r"\(\mathrm{[CoF_6]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,1,1}e_g^{1,1}\), unpaired electrons = 4",
    r"\(\mathrm{[Mn(CN)_6]^{3-}}\): \(\mathrm{Mn^{3+}}\), \(3d^4\), \(t_{2g}^{2,1,1}e_g^{0,0}\), unpaired electrons = 2"))

at(3)

q(54, "Thermodynamics",
  p(r"The hydration energies of \(\mathrm{K^+}\) and \(\mathrm{Cl^-}\) are \(-x\) and \(-y\) kJ/mol respectively. If lattice energy of KCl is \(-z\) kJ/mol, then the heat of solution of KCl is :"),
  opts(r"\(-z-(x+y)\)", r"\(x+y+z\)", r"\(z-(x+y)\)", r"\(+x-y-z\)"),
  ["C"],
  p(img(54, 3, (170, 400, 530, 600), "Born-Haber cycle: KCl(s) + H2O gives K+(aq) + Cl-(aq) with enthalpy of solution; KCl(s) goes to K+(g) + Cl-(g) by the lattice energy L.E., then each gaseous ion goes to its aqueous ion by its hydration energy H.E."),
    r"\(\Delta H_{sol} = \) L.E. + (H.E.)\(_{\mathrm{K^+(g)}}\) + (H.E.)\(_{\mathrm{Cl^-(g)}}\) = \(z - x - y = z-(x+y)\)"))

q(55, "Thermodynamics",
  p("The correct statement amongst the following is :"),
  opts("The term 'standard state' implies that the temperature is 0°C.",
       "The standard state of pure gas is the pure gas at a pressure of 1 bar and temperature 273 K.",
       r"\(\Delta_f H^{\ominus}_{500}\) is zero for \(\mathrm{O_2(g)}\)",
       r"\(\Delta_f H^{\ominus}_{298}\) is zero for O(g)"),
  ["C"],
  p(r"For the standard state, pressure = 1 bar and the temperature is only specified. \(\Rightarrow (\Delta H^0_F)_{\mathrm{O_2(g)}} = 0\)"))

q(56, "Biomolecules",
  p("Given below are two statements :",
    r"<strong>Statement (I):</strong> On hydrolysis, oligo peptides give rise to fewer number of \(\alpha\)-amino acids while proteins give rise to a large number of \(\beta\)-amino acids.",
    r"<strong>Statement (II):</strong> Natural proteins are denatured by acids which convert the water soluble form of fibrous proteins to their water insoluble form.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect"),
  ["D"],
  p(r"Oligo peptides and proteins both give \(\alpha\)-amino acids on hydrolysis; in denaturation, water soluble globular proteins are converted to fibrous proteins."))

q(57, "Hydrocarbons",
  p("The number of optically active products obtained from the complete ozonolysis of the given compound is",
    img(57, 3, (170, 1212, 600, 1338), "a nine-carbon triene H3C-CH=CH-C-CH=CH-C-CH=CH-CH3 whose first sp3 carbon carries CH3 (wedge) and H (hash) and whose second sp3 carbon carries H (wedge) and H (hash)")),
  opts("4", "0", "2", "1"),
  ["B"],
  p(img(57, 4, (170, 125, 990, 250), "ozonolysis with O3/H2O gives 2 CH3-CH=O and 2 O=CH-CH(H)-CH=O")))

at(4)

q(58, "Organic Chemistry: Some Basic Principles and Techniques",
  p("A mixture of 1 g each of chlorobenzene, aniline and benzoic acid is dissolved in 50 mL ethyl acetate and placed in a separating funnel. 5M NaOH (30 mL) was added in the same funnel. The funnel was shaken vigorously and then kept aside. The ethyl acetate layer in the funnel contains :"),
  opts("benzoic acid and aniline", "chlorobenzene and aniline", "benzoic acid and chlorobenzene", "benzoic acid"),
  ["B"],
  p(img(58, 4, (170, 410, 670, 515), "chlorobenzene + aniline + benzoic acid in CH3COOC2H5, then NaOH"),
    r"The ethyl acetate layer will contain chlorobenzene and aniline while \(\mathrm{Ph{-}COO^-}\) will be soluble in the aqueous NaOH layer."))

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\"P\" is an optically active compound with molecular formula \(\mathrm{C_6H_{12}O}\). When 'P' is treated with 2,4-dinitrophenylhydrazine, it gives a positive test. However, in presence of Tollens reagent, \"P\" gives a negative test. Predict the structure of \"P\""),
  opts(img(59, 4, (202, 660, 450, 748), "3-methylpentanal: H-CO-CH2-CH(CH3)-CH2CH3"),
       img(59, 4, (560, 688, 870, 746), "hexan-2-one: CH3-CO-CH2-CH2-CH2-CH3"),
       img(59, 4, (202, 750, 450, 842), "4-methylpentan-2-one: CH3-CO-CH2-CH(CH3)-CH3"),
       img(59, 4, (560, 750, 870, 842), "3-methylpentan-2-one: CH3-CO-CH(CH3)-CH2-CH3")),
  ["D"],
  p(img(59, 4, (240, 885, 950, 962), "compound P is CH3-CO-CH(CH3)(C2H5); with 2,4-DNP it gives a yellow orange precipitate")))

q(60, "Solutions",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<strong>List-I</strong>",
    "(A) Solution of chloroform and acetone", "(B) Solution of ethanol and water", "(C) Solution of benzene and toluene", "(D) Solution of acetic acid in benzene",
    "<strong>List-II</strong>",
    "(I) Minimum boiling azeotrope", "(II) Dimerizes", "(III) Maximum boiling azeotrope", r"(IV) \(\Delta V_{mix} = 0\)",
    "Choose the correct answer from the options given below :"),
  opts("(A)–(II), (B)–(I), (C)–(IV), (D)–(III)", "(A)–(II), (B)–(IV), (C)–(I), (D)–(III)",
       "(A)–(III), (B)–(IV), (C)–(I), (D)–(II)", "(A)–(III), (B)–(I), (C)–(IV), (D)–(II)"),
  ["D"],
  p("(A) A solution of chloroform and acetone shows negative deviation, so it is a maximum boiling azeotrope.",
    "(B) A solution of ethanol and water shows positive deviation, so it is a minimum boiling azeotrope.",
    r"(C) A solution of benzene and toluene forms an ideal solution, \(\Delta V_{mix} = 0\).",
    "(D) Acetic acid in benzene forms a dimer."))

q(61, "Classification of Elements and Periodicity in Properties",
  p("Choose the incorrect trend in the atomic radii (r) of the elements;"),
  opts(r"\(r_{Rb} \lt r_{Cs}\)", r"\(r_{Br} \lt r_{K}\)", r"\(r_{Mg} \lt r_{Al}\)", r"\(r_{At} \lt r_{Cs}\)"),
  ["C"],
  p("In a period, from left to right, atomic size decreases."))

at(5)

q(62, "Solutions",
  p(r"Liquid A and B form an ideal solution. The vapour pressures of pure liquids A and B are 350 and 750 mm. Hg respectively at the same temperature. If \(x_A\) and \(x_B\) are the mole fraction of A and B in solution while \(y_A\) and \(y_B\) are the mole fraction of A and B in vapour phase then,"),
  opts(r"\(\frac{x_A}{x_B} \gt \frac{y_A}{y_B}\)", r"\(\frac{x_A}{x_B} \lt \frac{y_A}{y_B}\)",
       r"\((x_A - y_A) \lt (x_B - y_B)\)", r"\(\frac{x_A}{x_B} = \frac{y_A}{y_B}\)"),
  ["A", "C"],
  p(r"\(P_A^0 \lt P_B^0\), so \(\frac{P_A^0}{P_B^0} \lt 1\).",
    r"\(\frac{y_A}{y_B} = \frac{P_A^0 x_A}{P_B^0 x_B}\), so \(\frac{y_A/y_B}{x_A/x_B} \lt 1 \Rightarrow \frac{y_A}{y_B} \lt \frac{x_A}{x_B}\)"),
  status="NEEDS_REVIEW",
  key="Resonance prints Ans. (13), i.e. options 1 and 3",
  note=r"Resonance's key is options (1) and (3), recorded here as A and C, but its working proves only option (1). Option (3) looks false: since x_A + x_B = 1 = y_A + y_B and y_A < x_A, x_A - y_A is positive while x_B - y_B is negative, so (x_A - y_A) < (x_B - y_B) fails. Option (1) alone appears to be correct; check against NTA's key.")

q(63, "Amines",
  p("The descending order of basicity of following amines is :",
    "(A)", img(63, 5, (205, 712, 360, 826), "aniline"),
    "(B)", img(63, 5, (420, 712, 630, 826), "4-methoxyaniline"),
    "(C)", img(63, 5, (665, 712, 898, 826), "4-nitroaniline"),
    r"(D) \(\mathrm{CH_3NH_2}\)", r"(E) \(\mathrm{(CH_3)_2NH}\)",
    "Choose the correct answer from the options given below :"),
  opts("B &gt; E &gt; D &gt; A &gt; C", "E &gt; D &gt; B &gt; A &gt; C", "E &gt; A &gt; D &gt; C &gt; B", "E &gt; D &gt; A &gt; B &gt; C"),
  ["B"],
  p(r"\(sp^3\) amines are more basic; a \(+M\) group increases basic strength and a \(-M\) group decreases basic strength.",
    img(63, 5, (240, 952, 1062, 1056), "(CH3)2NH > CH3NH2 > 4-methoxyaniline > aniline > 4-nitroaniline")))

q(64, "Coordination Compounds",
  p("Match List-I with List-II",
    "<strong>List-I (Complex)</strong>",
    r"(A) \(\mathrm{[Co(en)_2Cl_2]Cl}\)", r"(B) \(\mathrm{[Pt(NH_3)_2Cl(NO_2)]}\)", r"(C) \(\mathrm{Hg[Co(SCN)_4]}\)", r"(D) \(\mathrm{[Mg(EDTA)]^{2-}}\)",
    "<strong>List-II (Primary valency and Secondary valency)</strong>",
    "(I) 3 and 6", "(II) 3 and 4", "(III) 2 and 6", "(IV) 2 and 4"),
  opts("(A)–(III), (B)–(I), (C)–(II), (D)–(IV)", "(A)–(I), (B)–(III), (C)–(II), (D)–(IV)",
       "(A)–(I), (B)–(IV), (C)–(II), (D)–(III)", "(A)–(II), (B)–(III), (C)–(IV), (D)–(I)"),
  ["C"],
  p("Primary valency = oxidation state; secondary valency = co-ordination number.",
    r"(A) \(\mathrm{[Co(en)_2Cl_2]Cl}\): 3, 6", r"(B) \(\mathrm{[Pt(NH_3)_2Cl(NO_2)]}\): 2, 4",
    r"(C) \(\mathrm{Hg[Co(SCN)_4]}\): 3, 4", r"(D) \(\mathrm{[Mg(EDTA)]^{2-}}\): 2, 6"),
  note="The printed List-II has primary and secondary valency in two columns; they are shown here as 'primary and secondary'.")

at(6)

q(65, "The p-Block Elements",
  p("The correct statements from the following are :",
    r"(A) \(\mathrm{Tl^{3+}}\) is a powerful oxidising agent", r"(B) \(\mathrm{Al^{3+}}\) does not get reduced easily",
    r"(C) Both \(\mathrm{Al^{3+}}\) and \(\mathrm{Tl^{3+}}\) are very stable in solution", r"(D) \(\mathrm{Tl^{+}}\) is more stable than \(\mathrm{Tl^{3+}}\)",
    r"(E) \(\mathrm{Al^{3+}}\) and \(\mathrm{Tl^{+}}\) are highly stable"),
  opts("(A), (C) and (D) only", "(B), (D) and (E) only", "(A), (B), (D) and (E) only", "(A), (B), (C), (D) and (E)"),
  ["C"],
  p(r"(A) True. \(\mathrm{Tl^{+}}\) is more stable than \(\mathrm{Tl^{3+}}\) due to the inert pair effect, so \(\mathrm{Tl^{3+}}\) is a powerful oxidising agent.",
    r"(B) True. \(E^0_{\mathrm{Al^{3+}/Al}} = -1.66\) V, so it is difficult to reduce \(\mathrm{Al^{3+}}\); \(\mathrm{Al^{3+}}\) is highly stable.",
    r"(C) False, as \(\mathrm{Tl^{3+}}\) is unstable.",
    r"(D) True. \(\mathrm{Tl^{+}}\) is more stable than \(\mathrm{Tl^{3+}}\).",
    r"(E) True. \(\mathrm{Al^{3+}}\) and \(\mathrm{Tl^{+}}\) are highly stable."))

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements",
    img(66, 6, (170, 780, 1092, 1012), "Statement (I): cis-1,2-dichloroethene is more polar than cis-1,2-dibromoethene. Statement (II): the boiling point of trans-1,2-dibromoethene is lower than that of cis-1,2-dibromoethene but it is more polar than cis-1,2-dibromoethene"),
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct"),
  ["B"],
  p(img(66, 6, (170, 1170, 1092, 1330), "cis-1,2-dichloroethene is more polar than cis-1,2-dibromoethene due to resonance, while cis-1,2-dibromoethene is more polar than trans-1,2-dibromoethene")))

at(7)

q(67, "Chemical Kinetics",
  p(r"\(\mathrm{A(g) \rightarrow B(g) + C(g)}\) is a first order reaction",
    r"Time: \(t\), \(\infty\)", r"\(P_{system}\): \(P_t\), \(P_\infty\)",
    "The reaction was started with reactant A only. Which of the following expression is correct for rate constant k ?"),
  opts(r"\(k = \frac{1}{t}\ln\frac{2(p_\infty - p_t)}{p_t}\)", r"\(k = \frac{1}{t}\ln\frac{p_\infty}{2(p_\infty - p_t)}\)",
       r"\(k = \frac{1}{t}\ln\frac{p_\infty}{p_t}\)", r"\(k = \frac{1}{t}\ln\frac{p_\infty}{(p_\infty - p_t)}\)"),
  ["B"],
  p(r"A(g) \(\rightarrow\) B(g) + C(g): pressures are \(P^0, 0, 0\) at t = 0; \(P^0 - x, x, x\) at t = t; \(0, P^0, P^0\) at t = \(\infty\).",
    r"\(P_t = P^0 + x \Rightarrow x = P_t - P^0 = P_t - \frac{P_\infty}{2}\)",
    r"\(k = \frac{1}{t}\ln\frac{P^0}{P^0 - x} = \frac{1}{t}\ln\frac{P_\infty}{2(P_\infty - P_t)}\)"))

q(68, "Electrochemistry",
  p(r"Given below are two statements:",
    r"1M aqueous solutions of each of \(\mathrm{Cu(NO_3)_2}\), \(\mathrm{AgNO_3}\), \(\mathrm{Hg_2(NO_3)_2}\); \(\mathrm{Mg(NO_3)_2}\) are electrolysed using inert electrodes. Given : \(E^0_{\mathrm{Ag^+/Ag}} = 0.80\) V, \(E^0_{\mathrm{Hg_2^{2+}/Hg}} = 0.79\) V, \(E^0_{\mathrm{Cu^{2+}/Cu}} = 0.24\) V and \(E^0_{\mathrm{Mg^{2+}/Mg}} = -2.37\) V.",
    "<strong>Statement (I):</strong> With increasing voltage, the sequence of deposition of metals on the cathode will be Ag, Hg and Cu.",
    "<strong>Statement (II):</strong> Magnesium will not be deposited at cathode instead oxygen gas will be evolved at the cathode.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement-I and Statement-II are incorrect", "Statement-I is incorrect but Statement-II is correct",
       "Both Statement-I and Statement-II are correct", "Statement-I is correct but Statement-II is incorrect"),
  ["D"],
  p(r"Statement II is incorrect: at the cathode, instead of Mg, \(\mathrm{H_2O(l)}\) is reduced and \(\mathrm{H_2}\) gas is evolved."))

q(69, "Chemical Bonding and Molecular Structure",
  p(r"In \(\mathrm{SO_2}\), \(\mathrm{NO_2^-}\) and \(\mathrm{N_3^-}\) the hybridizations at the central atom are respectively :"),
  opts(r"\(sp^2\), \(sp\) and \(sp\)", r"\(sp^2\), \(sp^2\) and \(sp^2\)", r"\(sp\), \(sp^2\) and \(sp\)", r"\(sp^2\), \(sp^2\) and \(sp\)"),
  ["D"],
  p(r"\(\mathrm{SO_2}\): \(sp^2\)", r"\(\mathrm{NO_2^-}\): \(sp^2\)",
    r"\(\mathrm{N_3^-}\): \(\mathrm{\overset{-}{N}=\overset{+}{N}=\overset{-}{N}}\), the central atom is \(sp\)"),
  note="Resonance's working labels the central atom of N3- as sp2, which contradicts its own answer (option 4, sp); the working here uses sp.")

at(8)

q(70, "Structure of Atom",
  p("The extra stability of half-filled subshell is due to :",
    "(A) Symmetrical distribution of electrons", "(B) Smaller coulombic repulsion energy",
    "(C) The presence of electrons with the same spin in non-degenerate orbitals", "(D) Larger exchange energy",
    "(E) Relatively smaller shielding of electrons by one another"),
  opts("(B), (D) and (E) only", "(A), (B) and (D) only", "(A), (B) and (E) only", "(B), (C) and (D) only"),
  ["C"],
  p("Extra stability of a half-filled subshell is due to :",
    "(i) Symmetrical distribution of electrons.", "(ii) Large exchange energy.",
    "(iii) Smaller coulombic repulsion.", "(iv) Smaller shielding of electrons by one another."))

q(71, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Dumas method 292 mg of an organic compound released 50 mL of nitrogen gas (\(\mathrm{N_2}\)) at 300 K temperature and 715 mm Hg pressure. The percentage composition of 'N' in the organic compound is ______% [Nearest integer] (Aqueous tension at 300 K = 15 mm Hg)"),
  [], {"value": 18, "tolerance": 0},
  p(r"Actual pressure = 715 − 15 = 700 mm Hg",
    r"Volume of \(\mathrm{N_2}\) at STP = \(\frac{273 \times 700 \times 50}{300 \times 760} = 41.90\) mL",
    r"Mass of 50 mL \(\mathrm{N_2}\) = \(\frac{28 \times 41.90}{22400} = 0.0523\) g",
    r"\(\%\mathrm{N} = \frac{0.0523}{0.292} \times 100 = 17.93 \approx 18\)"))

q(72, "Equilibrium",
  p(r"One litre solution was prepared by adding 0.10 mol each of \(\mathrm{NH_3}\) and \(\mathrm{NH_4Cl}\) in deionised water. The change in pH on addition of 0.05 mol of HCl to the above solution is ______ \(\times 10^{-12}\). (Nearest integer)",
    r"Given : \(pK_b\) of \(\mathrm{NH_3}\) = 4.745 and \(\log_{10}3\) = 0.477"),
  [], {"value": 48, "tolerance": 0},
  p(r"\(pOH = pK_b + \log\frac{[\mathrm{NH_4^+}]}{[\mathrm{NH_3}]} = 4.745\)",
    r"On adding 0.05 mol HCl: \(\mathrm{NH_3 + H^+ \rightarrow NH_4^+}\); 0.1, 0.05, 0.1 becomes 0.05, 0, 0.15",
    r"\(pOH' = 4.745 + \log 3\), so \(pOH' - pOH = 0.477\), i.e. \(\Delta pH = 0.477 = 47.7 \times 10^{-2} \approx 48 \times 10^{-2}\)"),
  status="NEEDS_REVIEW",
  note=r"The question prints the unit as 10^-12, but the working gives 0.477 = 48 x 10^-2 and the answer key is 48; the exponent looks like a typo for 10^-2. Left as printed.")

q(73, "Hydrocarbons",
  p("Identify the structure of the final product (D) in the following sequence of the reactions :",
    img(73, 8, (170, 1195, 790, 1275), "acetophenone with PCl5 on heating gives A; 3 eq. NaNH2/NH3 gives B; acidify gives C; 1. B2H6, 2. H2O2/OH- gives D"),
    "Total number of \\(sp^2\\) hybridised carbon atoms in product D is ______."),
  [], {"value": 7, "tolerance": 0},
  p(img(73, 9, (170, 122, 780, 312), "acetophenone with PCl5 gives Ph-CCl2-CH3 (A); 3 eq. NaNH2/NH3 gives Ph-C triple bond C-Na+ (B); acidify gives Ph-C triple bond CH (C); hydroboration-oxidation gives Ph-CH2-CH=O (D), with the six ring carbons and the CHO carbon sp2 and CH2 sp3")))

at(9)

q(74, "Some Basic Concepts of Chemistry",
  p(r"Butane reacts with oxygen to produce carbon dioxide and water following the equation given below :",
    r"\(\mathrm{C_4H_{10}(g) + \frac{13}{2}O_2(g) \rightarrow 4CO_2(g) + 5H_2O(l)}\)",
    r"If 174.0 kg of butane is mixed with 320.0 kg of \(\mathrm{O_2}\), the volume of water formed in liters is ______. (Nearest integer)",
    r"[Given: (a) Molar mass of C, H, O are 12, 1, 16 g mol<sup>−1</sup> respectively, (b) Density of water = 1 g mL<sup>−1</sup>]"),
  [], {"value": 138, "tolerance": 0},
  p(r"\(\mathrm{C_4H_{10} + \frac{13}{2}O_2 \rightarrow 4CO_2 + 5H_2O}\)",
    r"Amounts: butane \(3 \times 10^3\) mol, \(\mathrm{O_2}\) \(10 \times 10^3\) mol (\(\mathrm{O_2}\) is limiting).",
    r"Moles of \(\mathrm{H_2O}\) formed = \(5 \times \frac{2}{13} \times 10 \times 10^3\)",
    r"Mass of \(\mathrm{H_2O}\) = \(\frac{10^5}{13} \times 18 = 1.3846 \times 10^5\) g, so the volume of \(\mathrm{H_2O}\) = 138.46 litre"))

q(75, "Coordination Compounds",
  p(r"The number of paramagnetic metal complex species among \(\mathrm{[Co(NH_3)_6]^{3+}}\), \(\mathrm{[Co(C_2O_4)_3]^{3-}}\), \(\mathrm{[MnCl_6]^{3-}}\), \(\mathrm{[Mn(CN)_6]^{3-}}\), \(\mathrm{[CoF_6]^{3-}}\) and \(\mathrm{[FeF_6]^{3-}}\) with same number of unpaired electrons is ______"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[Co(NH_3)_6]^{3+}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,2,2}e_g^{0,0}\), diamagnetic (0 unpaired).",
    r"\(\mathrm{[Co(C_2O_4)_3]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,2,2}e_g^{0,0}\), diamagnetic (0 unpaired).",
    r"\(\mathrm{[MnCl_6]^{3-}}\): \(\mathrm{Mn^{3+}}\), \(3d^4\), \(t_{2g}^{1,1,1}e_g^{1,0}\), paramagnetic (4 unpaired).",
    r"\(\mathrm{[Mn(CN)_6]^{3-}}\): \(\mathrm{Mn^{3+}}\), \(3d^4\), \(t_{2g}^{2,1,1}e_g^{0,0}\), paramagnetic (2 unpaired).",
    r"\(\mathrm{[CoF_6]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), \(t_{2g}^{2,1,1}e_g^{1,1}\), paramagnetic (4 unpaired).",
    r"\(\mathrm{[FeF_6]^{3-}}\): \(\mathrm{Fe^{3+}}\), \(3d^5\), \(t_{2g}^{1,1,1}e_g^{1,1}\), paramagnetic (5 unpaired).",
    r"\(\mathrm{[MnCl_6]^{3-}}\) and \(\mathrm{[CoF_6]^{3-}}\) both have 4 unpaired electrons, so the answer is 2."))

paper.save()
