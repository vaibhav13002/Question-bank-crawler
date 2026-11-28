"""3 Apr 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Equilibrium",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> A catalyst cannot alter the equilibrium constant (K<sub>C</sub>) of the reaction, temperature remaining constant.",
    r"<strong>Statement II :</strong> A homogenous catalyst can change the equilibrium composition of a system, temperature remaining constant.",
    r"In the light of the above statements, choose the <strong><em>correct</em></strong> answer from the options given below."),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["D"],
  p(r"<strong>Statement I :</strong> Catalyst cannot alter the equilibrium constant (K<sub>eq</sub>) of the reaction as equilibrium constant only depends on temperature.",
    r"<strong>Statement II :</strong> A homogenous catalyst can change the equilibrium composition of a system."),
  status="NEEDS_REVIEW",
  note="Source key (4). My working: a catalyst (homogeneous or not) speeds forward and backward reactions equally and does not change the equilibrium composition, so Statement II is false and the answer would be (2).")

q(52, "Chemical Bonding and Molecular Structure",
  p(r"Match the <strong>LIST-I</strong> with <strong>LIST-II</strong>",
    r"<table><tr><th colspan='2'>List-I<br>(Molecules/ion)</th><th colspan='2'>List-II<br>(Hybridisation of central atom)</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{PF_5}\)</td><td>I.</td><td>dsp<sup>2</sup></td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{SF_6}\)</td><td>II.</td><td>sp<sup>3</sup>d</td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{Ni(CO)_4}\)</td><td>III.</td><td>sp<sup>3</sup>d<sup>2</sup></td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{[PtCl_4]^{2-}}\)</td><td>IV.</td><td>sp<sup>3</sup></td></tr></table>",
    r"Choose the <strong><em>correct</em></strong> answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-II, D-III"),
  ["B"],
  p(r"<table><tr><th colspan='2'>Molecules/ion</th><th>Hybridisation of central atom</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{PF_5}\)</td><td>sp<sup>3</sup>d</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{SF_6}\)</td><td>sp<sup>3</sup>d<sup>2</sup></td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{Ni(CO)_4}\)</td><td>sp<sup>3</sup></td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{[PtCl_4]^{2-}}\)</td><td>dsp<sup>2</sup></td></tr></table>"))

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The least acidic compound, among the following is:",
    img(53, 2, (175, 909, 728, 1012), "(A) 3-ethoxyphenol, (B) benzenesulphonic acid, (C) butanoic acid, (D) ethyl propiolate EtO2C-C≡C-H")),
  opts("C", "D", "B", "A"),
  ["B"],
  p("O–H is more acidic than C–H bonds."))

q(54, "Structure of Atom",
  p("Which of the following postulate of Bohr's model of hydrogen atom is not in agreement with quantum mechanical model of an atom?"),
  opts("The electron in a H atom's stationary state moves in a circle around the nucleus.",
       r"An atom can take only certain distinct energies E<sub>1</sub>, E<sub>2</sub>, E<sub>3</sub>, etc. These allowed states of constant energy are called the stationary states of atom.",
       "When an electron makes a transition from a higher energy stationary state to a lower energy stationary state, then it emits a photon of light.",
       "An atom in a stationary state does not emit electromagnetic radiation as long as it stays in the same state."),
  ["A"],
  p("In H-atom electron does not move in circle around the nucleus."))

at(3)

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p("Number of molecules from below which <u>cannot</u> give iodoform reaction is:",
    "Ethanol, Isopropyl alcohol, Bromoacetone, 2-Butanol, 2-Butanone, Butanal, 2-Pentanone, 3-Pentanone, Pentanal and 3-Pentanol."),
  opts("2", "4", "3", "5"),
  ["B"],
  p("Ethanol, isopropyl alcohol, Bromoacetone, 2-Butanol, 2-Butanone, 2-Pentanone gives Iodoform test."))

q(56, "The d- and f-Block Elements",
  p("The metal ions that have the calculated spin-only magnetic moment value of 4.9 B.M. are:",
    r"A. \(\mathrm{Cr^{2+}}\)", r"B. \(\mathrm{Fe^{2+}}\)", r"C. \(\mathrm{Fe^{3+}}\)", r"D. \(\mathrm{Co^{2+}}\)", r"E. \(\mathrm{Mn^{3+}}\)",
    "Choose the correct answer from the options given below:"),
  opts("A, B and E Only", "A, D and E Only", "A, C and E Only", "B and E Only"),
  ["A"],
  p("For magnetic moment (spin only) = 4.9 BM total required unpaired electron = 4.",
    r"<table><tr><th colspan='2'>Ion</th><th>No. of unpaired electron</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{Cr^{2+}}\)</td><td>4</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{Fe^{2+}}\)</td><td>4</td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{Fe^{3+}}\)</td><td>5</td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{Co^{2+}}\)</td><td>3</td></tr>"
    r"<tr><td>E.</td><td>\(\mathrm{Mn^{3+}}\)</td><td>4</td></tr></table>"))

q(57, "Solutions",
  p(r"2 moles each of ethylene glycol and glucose are dissolved in 500 g of water. The boiling point of the resulting solution is: (Given: Ebullioscopic constant of water = 0.52 K kg mol<sup>–1</sup>)"),
  opts("277.3 K", "375.3 K", "379.2 K", "377.3 K"),
  ["D"],
  p(r"\(\Delta T_b = k_b \times m\)",
    r"\(= 0.52 \times \left\lbrace \frac{4}{0.5} \right\rbrace\)",
    r"\(T'_b - 373 = 4.16\)",
    r"\(T'_b = 377.16\) K"))

q(58, "Some Basic Concepts of Chemistry",
  p(r"Among \(10^{-9}\) g (each) of the following elements, which one will have the highest number of atoms?",
    "Element: Pb, Po, Pr and Pt"),
  opts("Pb", "Po", "Pr", "Pt"),
  ["C"],
  p("Element with minimum atomic mass have maximum number of atom."))

q(59, "Chemical Kinetics",
  p(r"In a reaction \(\mathrm{A + B \longrightarrow C}\), initial concentrations of A and B are related as \([\mathrm{A}]_0 = 8[\mathrm{B}]_0\). The half lives of A and B are 10 min and 40 min respectively. If they start to disappear at the same time, both following first order kinetics, after how much time will the concentration of both the reactants be same?"),
  opts("80 min", "60 min", "20 min", "40 min"),
  ["D"],
  p(r"\(C_t = C_0 e^{-kt}\)",
    r"\(\Rightarrow (C_t)_A = [\mathrm{A}]_0 e^{-k_A t}\)",
    r"\((C_t)_B = [\mathrm{B}]_0 e^{-k_B t}\)",
    r"\((C_t)_A = (C_t)_B\)",
    r"\(8[\mathrm{B}]_0 e^{-\frac{\ln 2}{10} t} = [\mathrm{B}]_0 e^{-\frac{\ln 2}{40} t}\)",
    r"\((2)^3 = e^{\ln 2 \left(\frac{1}{10} - \frac{1}{40}\right)t}\)",
    r"\((2)^3 = e^{\ln 2 \left(\frac{3}{40}\right)t}\)",
    r"t = 40 min"),
  note="Solution corrected: source wrote the exponents with the 8 on the wrong side and (1/40 − 1/10); fixed the working to [A]0 = 8[B]0.")

at(4)

q(60, "Amines",
  p("Identify [A], [B] and [C], respectively in the following reaction sequence:",
    img(60, 4, (305, 500, 882, 640), "[A] with NaNO2, HCl at 273-278 K gives benzenediazonium chloride, which with KI gives [B], which with 2Na in dry ether gives [C]")),
  opts(img(60, 4, (200, 640, 515, 760), "[A] aniline, [B] chlorobenzene, [C] benzene"),
       img(60, 4, (634, 640, 960, 760), "[A] aniline, [B] chlorobenzene, [C] iodobenzene"),
       img(60, 4, (200, 760, 580, 885), "[A] aniline, [B] iodobenzene, [C] biphenyl"),
       img(60, 4, (634, 760, 1040, 885), "[A] nitrobenzene, [B] iodobenzene, [C] biphenyl")),
  ["C"],
  p(img(60, 4, (170, 915, 680, 1048), "aniline with HNO2 gives PhN2+, with KI gives Ph-I, with Na (Fittig reaction) gives biphenyl")))

q(61, "Thermodynamics",
  p("Which of the following properties will change when system containing solution 1 will become solution 2?",
    img(61, 4, (175, 1100, 610, 1312), "Solution 1: 10 mol of solute x + 10 L of water; arrow to Solution 2: 1 L of solution 1 + 1 mol of solute x + 1 L of water")),
  opts("Gibbs free energy", "Molar heat capacity", "Density", "Concentration"),
  ["A"],
  p("As concentration remain same so molar heat capacity. Density remain same but Gibb's free energy change."))

at(5)

q(62, "Equilibrium",
  p(r"In the following system, \(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\) at equilibrium, upon addition of xenon gas at constant T & p, the concentration of"),
  opts(r"\(\mathrm{PCl_5}\) will increase", r"\(\mathrm{Cl_2}\) will decrease", r"\(\mathrm{PCl_3}\) will increase", r"\(\mathrm{PCl_5}\), \(\mathrm{PCl_3}\) & \(\mathrm{Cl_2}\) remain constant"),
  ["C"],
  p("To maintain pressure constant volume must increase so equilibrium shift in forward direction."),
  status="NEEDS_REVIEW",
  note="Source key (3). My working: at constant P the volume grows, all concentrations fall; the forward shift only partly offsets this. With [PCl3]=[Cl2]=x, Kc=x²/[PCl5], so x falls too (p_PCl3 = Kp(1−α)/α falls as α rises). [Cl2] decreases, so answer would be (2).")

q(63, "The p-Block Elements",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> The N–N single bond is weaker and longer than that of P–P single bond.",
    r"<strong>Statement II:</strong> Compounds of group 15 elements in +3 oxidation states readily undergo disproportionation reactions.",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["A"],
  p("Statement I : Single N–N bond is weaker but shorter than single P–P bond.",
    "Statement II : All element of 15 group does not easily undergoes disproportionation reaction."))

q(64, "Coordination Compounds",
  p(r"The correct order of the complexes \(\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}\) (A), \(\mathrm{[Co(NH_3)_6]^{3+}}\) (B), \(\mathrm{[Co(CN)_6]^{3-}}\) (C) and \(\mathrm{[CoCl(NH_3)_5]^{2+}}\) (D) in terms of wavelength of light absorbed is"),
  opts(r"D \(\gt\) C \(\gt\) B \(\gt\) A", r"C \(\gt\) B \(\gt\) A \(\gt\) D", r"C \(\gt\) B \(\gt\) D \(\gt\) A", r"D \(\gt\) A \(\gt\) B \(\gt\) C"),
  ["D"],
  p("Stronger the ligand greater will be splitting so higher will be energy of absorbed light & smaller will be wave length.",
    r"so correct order of \(\lambda\) absorbed is \(\Rightarrow\) D \(\gt\) A \(\gt\) B \(\gt\) C."))

q(65, "Biomolecules",
  p("Which of the following is the correct structure of L–Fructose ?"),
  opts(img(65, 5, (200, 800, 345, 995), "Fischer projection: CH2OH, C=O, then HO on left at C3, C4 and C5, CH2OH"),
       img(65, 5, (418, 800, 570, 995), "Fischer projection: CH2OH, C=O, OH on right at C3 and C4, HO on left at C5, CH2OH"),
       img(65, 5, (633, 800, 785, 995), "Fischer projection: CH2OH, C=O, OH on right at C3, HO on left at C4 and C5, CH2OH"),
       img(65, 5, (850, 800, 1000, 995), "Fischer projection: CH2OH, C=O, HO on left at C3, OH on right at C4, HO on left at C5, CH2OH")),
  ["C"],
  p("D-Fructose: C3 –OH on the left, C4 and C5 –OH on the right.",
    "L-Fructose is its mirror image: C3 –OH on the right, C4 and C5 –OH on the left, which is structure (3).",
    img(65, 5, (170, 1012, 320, 1205), "Fischer projection of L-fructose: CH2OH, C=O, OH right at C3, HO left at C4 and C5, CH2OH")),
  note="Solution corrected: the source labels the drawn structure (which is L-fructose) as D-fructose; reworded the explanation.")

at(6)

q(66, "Hydrocarbons",
  p("Which compound would give 3-methyl-6-oxoheptanal upon ozonolysis?"),
  opts(img(66, 6, (198, 148, 272, 262), "1,4-dimethylcyclohexene"),
       img(66, 6, (418, 148, 505, 262), "1,5-dimethylcyclohexene"),
       img(66, 6, (633, 148, 725, 262), "1,6-dimethylcyclohexene"),
       img(66, 6, (850, 148, 945, 262), "1,5-dimethylcyclohexene drawn with methyl at lower right")),
  ["A"],
  p(img(66, 6, (170, 290, 425, 425), "1,4-dimethylcyclohexene on ozonolysis gives CH3-CO-CH2-CH2-CH(CH3)-CH2-CHO numbered 7 to 1")))

q(67, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Identify the correct statements from the following.",
    img(67, 6, (170, 469, 852, 778), "A. pentan-3-one and pentan-2-one are metamers; B. butanenitrile and propyl isocyanide are functional isomers; C. two alcohols are position isomers; D. butylamine and N-ethylpropylamine-type secondary amine are homologous"),
    r"Choose the <strong><em>correct</em></strong> answer from the options given below:"),
  opts("C & D Only", "B & C Only", "A & B Only", "A, B & C Only"),
  ["C"],
  p("Ketone show metamerism", "Because they are bivalent functional groups."))

q(68, "Amines",
  p("In the following reactions, which one is NOT correct?"),
  opts(img(68, 6, (198, 968, 535, 1082), "benzenediazonium chloride with H3PO2/H2O gives benzene"),
       img(68, 6, (634, 938, 1040, 1082), "benzenediazonium chloride with potassium iodide gives iodobenzene"),
       img(68, 6, (198, 1090, 600, 1197), "benzenediazonium chloride with EtOH gives ethoxybenzene"),
       img(68, 6, (634, 1090, 1040, 1197), "benzenediazonium chloride with CuCN/KCN gives benzonitrile")),
  ["C"],
  p(img(68, 6, (170, 1230, 560, 1340), "benzenediazonium with C2H5OH gives benzene and CH3CHO")))

at(7)

q(69, "Classification of Elements and Periodicity in Properties",
  p("Which of the following statements are correct ?",
    "A. The process of adding an electron to a neutral gaseous atom is always exothermic.",
    "B. The process of removing an electron from an isolated gaseous atom is always endothermic.",
    r"C. The 1<sup>st</sup> ionization energy of boron is less than that of beryllium.",
    r"D. The electronegativity of C is 2.5 in \(\mathrm{CH_4}\) and \(\mathrm{CCl_4}\)",
    "E. Li is the most electropositive among elements of group I.",
    r"Choose the <strong><em>correct</em></strong> answer from the options given below:"),
  opts("B, C and E Only", "B and C Only", "B and D Only", "A, C and D Only"),
  ["B"],
  p("(i) The process of removing an electron from isolated gaseous atom is always endothermic.",
    r"(ii) 1<sup>st</sup> IE of B \(\lt\) Be."),
  note="Solution corrected: source says removing an electron is 'always exothermic'; it is endothermic (Statement B).")

q(70, "Electrochemistry",
  p("Correct order of limiting molar conductivity for cations in water at 298 K is:"),
  opts(r"\(\mathrm{H^+ \gt Ca^{2+} \gt Mg^{2+} \gt K^+ \gt Na^+}\)",
       r"\(\mathrm{H^+ \gt Na^{+} \gt Ca^{2+} \gt Mg^{2+} \gt K^+}\)",
       r"\(\mathrm{H^+ \gt Na^{+} \gt K^+ \gt Ca^{2+} \gt Mg^{2+}}\)",
       r"\(\mathrm{Mg^{2+} \gt H^+ \gt Ca^{2+} \gt K^+ \gt Na^+}\)"),
  ["A"],
  p("Order of limiting molar conductivity",
    r"\(\Rightarrow \mathrm{H^+ \gt Ca^{2+} \gt Mg^{2+} \gt K^+ \gt Na^+}\)"))

q(71, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.5 g of an organic compound on combustion gave 1.46 g of \(\mathrm{CO_2}\) and 0.9 g of \(\mathrm{H_2O}\). The percentage of carbon in the compound is. (Nearest integer)",
    r"[Given: Molar mass (in g mol<sup>–1</sup>) C : 12, H : 1, O : 16]"),
  [],
  {"value": 80, "tolerance": 0},
  p(r"Mass of C \(= \frac{12}{44} \times 1.46 = 0.398\) g",
    r"% C \(= \frac{0.398}{0.5} \times 100 = 79.6 \approx 80\)"),
  note="Solution corrected: source printed Q72's solution under this question; wrote the % carbon calculation.")

q(72, "Coordination Compounds",
  p(r"The number of optical isomers exhibited by the iron complex (A) obtained from the following reaction is .",
    r"\(\mathrm{FeCl_3 + KOH + H_2C_2O_4 \longrightarrow A}\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{FeCl_3 + KOH + H_2C_2O_4 \longrightarrow [Fe(C_2O_4)_3]^{3-}}\)",
    "the complex is [M(AA)<sub>3</sub>] type which has 2 optical isomers."),
  note="Solution corrected: source printed this solution under Q71 (solutions shifted by one); moved here.")

q(73, "Thermodynamics",
  p("Given:",
    r"\(\Delta H^\ominus_{sub}\) [C(graphite)] = 710 kJ mol<sup>–1</sup>",
    r"\(\Delta_{C-H}H^\ominus\) = 414 kJ mol<sup>–1</sup>",
    r"\(\Delta_{H-H}H^\ominus\) = 436 kJ mol<sup>–1</sup>",
    r"\(\Delta_{C=C}H^\ominus\) = 611 kJ mol<sup>–1</sup>",
    r"The \(\Delta H_f^\ominus\) for \(\mathrm{CH_2{=}CH_2}\) is ______ kJ mol<sup>–1</sup> (nearest integer value)"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\mathrm{2C(graphite) + 2H_2(g) \longrightarrow C_2H_4(g)}\), \(\Delta H_f = ?\)",
    r"Path: 2C(graphite) \(\to\) 2C(g); 2H–H(g) \(\to\) 4H(g); then 2C(g) + 4H(g) \(\to\) \(\mathrm{CH_2{=}CH_2}\)",
    r"\(\Delta H_{reaction} = 2\Delta H_{sub} + 2E_{H-H} - 4E_{C-H} - E_{C=C}\)",
    r"\(= 2 \times 710 + 2 \times 436 - 4 \times 414 - 611\)",
    "= 25 kJ/mole"),
  note="Solution corrected: source printed this solution under Q72 (solutions shifted by one); moved here and wrote its cycle diagram as text.")

at(8)

q(74, "The d- and f-Block Elements",
  p("Consider the following reactions",
    r"\(\mathrm{A + NaCl + H_2SO_4 \longrightarrow CrO_2Cl_2}\) + Side Products  (A: little amount)",
    r"\(\mathrm{CrO_2Cl_2(Vapour) + NaOH \longrightarrow B + NaCl + H_2O}\)",
    r"\(\mathrm{B + H^+ \longrightarrow C + H_2O}\)",
    "The number of terminal 'O' present in the compound C is ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"C is \(\Rightarrow \mathrm{Cr_2O_7^{2-}}\)",
    img(74, 8, (170, 335, 380, 425), "dichromate ion: two CrO4 tetrahedra sharing one bridging O, six terminal O"),
    "So number of terminal atom = 6"))

q(75, "Organic Chemistry: Some Basic Principles and Techniques",
  p("During estimation of nitrogen by Dumas' method of compound X (0.42 g)",
    img(75, 8, (545, 495, 640, 668), "X: piperazine, a six-membered ring with two NH groups at 1,4 positions"),
    r"______ mL of \(\mathrm{N_2}\) gas will be liberated at STP. (nearest integer)",
    r"(Given molar mass in g mol<sup>–1</sup> : C : 12, H : 1, N : 14)"),
  [],
  {"value": 108.5, "tolerance": 0.5},
  p(r"X is piperazine, \(\mathrm{C_4H_{10}N_2}\), molar mass = 86; 1 mol X gives 1 mol \(\mathrm{N_2}\)",
    r"mL of \(\mathrm{N_2}\) \(= \frac{0.42}{86} \times 22400 = 109.4 \approx 109\) answer."),
  note="Solution corrected: source arithmetic gave 108.6; 0.42/86 × 22400 = 109.4. Key range 108-109 kept as printed.")

paper.save()
