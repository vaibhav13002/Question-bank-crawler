"""28 Jan 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Alcohols, Phenols and Ethers",
  p("A molecule (“P”) on treatment with acid undergoes rearrangement and gives (“Q”). (“Q”) on ozonolysis followed by reflux under alkaline condition gives (“R”). The structure of (“R”) is",
    img(51, 3, (518, 218, 672, 352), "R: 1-acetyl-2-methylcyclopentene"),
    "The structure of (“P”) is"),
  opts(img(51, 3, (200, 372, 325, 456), "cyclobutane ring joined to a carbon bearing two methyl groups, with OH"),
       img(51, 3, (418, 372, 508, 462), "1-isopropylcyclopentan-1-ol"),
       img(51, 3, (632, 372, 755, 456), "1,2-dimethylcyclohexene"),
       img(51, 3, (848, 368, 915, 460), "isopropenylcyclopentane")),
  ["B"],
  p(img(51, 3, (170, 478, 805, 560), "1-isopropylcyclopentanol with acid on reflux gives 1,2-dimethylcyclohexene; O3/Zn, H2O gives octane-2,7-dione; aldol gives R")))

q(52, "Redox Reactions",
  p("Match the <strong>LIST-I</strong> with <strong>LIST-II</strong>.",
    r"<table><tr><th colspan='2'>LIST-I (Redox Reaction)</th><th colspan='2'>LIST-II (Type of Redox Reaction)</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{CH_{4(g)} + 2O_{2(g)} \xrightarrow{\Delta} CO_{2(g)} + H_2O_{(g)}}\)</td><td>I.</td><td>Disproportionation reaction</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{2NaH_{(s)} \xrightarrow{\Delta} 2Na_{(s)} + H_{2(g)}}\)</td><td>II.</td><td>Combination reaction</td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{V_2O_{5(s)} + 5Ca_{(s)} \xrightarrow{\Delta} 2V_{(s)} + 5CaO_{(s)}}\)</td><td>III.</td><td>Decomposition reaction</td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{2H_2O_{2(aq.)} \xrightarrow{\Delta} 2H_2O_{(l)} + O_{2(g)}}\)</td><td>IV.</td><td>Displacement reaction</td></tr></table>"),
  opts("A – IV, B – I, C – II, D – III", "A – II, B – III, C – I, D – IV",
       "A – III, B – IV, C – I, D – II", "A – II, B – III, C – IV, D – I"),
  ["D"],
  p("(A) This is Combustion reaction", "(B) Decomposition reaction", "(C) Displacement reaction",
    "(D) Disproportionation reaction.",
    "As option (A) is not correctly match so question should be Bonus."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance argues A is a combustion reaction and calls the question a bonus; NCERT classes combustion with elemental dioxygen as a combination reaction, which supports NTA's key (4).")

q(53, "Classification of Elements and Periodicity in Properties",
  p("The incorrect decreasing order of atomic radii is:"),
  opts(r"\(\mathrm{Si > P > Cl > F}\)", r"\(\mathrm{Mg > Al > C > O}\)", r"\(\mathrm{Al > B > N > F}\)", r"\(\mathrm{Be > Mg > Al > Si}\)"),
  ["D"],
  p(r"Correct decreasing order \(\Rightarrow \mathrm{Mg > Al > Si > Be}\)"))

q(54, "Aldehydes, Ketones and Carboxylic Acids",
  p("Both acetaldehyde and acetone (individually) undergo which of the following reactions?",
    "A. Iodoform Reaction", "B. Cannizaro Reaction", "C. Aldol Condensation", "D. Tollen's Test", "E. Clemmensen Reduction",
    "Choose the correct answer from the options given below:"),
  opts("C and E only", "B, C and D only", "A, B and D only", "A, C and E only"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}CO{-}H}\) Acetaldehyde; \(\mathrm{CH_3{-}CO{-}CH_3}\) Acetone",
    r"Tollen test is not given by ketone, cannizaro reaction is not given by compounds with \(\alpha\)H present"))

at(4)

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct order of stability of following carbocations is:",
    img(55, 4, (170, 152, 765, 288), "A: triphenylmethyl cation; B: diphenylmethyl cation; C: tropylium cation; D: butan-2-yl cation")),
  opts(r"\(A > B > C > D\)", r"\(C > A > B > D\)", r"\(C > B > A > D\)", r"\(B > C > A > D\)"),
  ["B"],
  p(img(55, 4, (170, 345, 250, 445), "tropylium cation"),
    "Tropylion ion is Aromatic cation hence maximum stable."))

q(56, "Practical Chemistry",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> In the oxalic acid vs \(\mathrm{KMnO_4}\) (in the presence of dil. \(\mathrm{H_2SO_4}\)) titration the solution needs to be heated initially to 60ºC, but no heating is required in Ferrous ammonium sulphate (FAS) vs \(\mathrm{KMnO_4}\) titration (in the presence of dil. \(\mathrm{H_2SO_4}\))",
    r"<strong>Statement II :</strong> In oxalic acid vs \(\mathrm{KMnO_4}\) titration, the initial formation of \(\mathrm{MnSO_4}\) takes place at high temperature, which then acts as catalyst for further reaction. In the case of FAS vs \(\mathrm{KMnO_4}\), heating oxidizes \(\mathrm{Fe^{2+}}\) into \(\mathrm{Fe^{3+}}\) by oxygen of air and error may be introduced in the experiment."),
  opts("Statement I is false but Statement II is true.", "Statement I is true but Statement II is false.",
       "Both Statement I and Statement II are false.", "Both Statement I and Statement II are true."),
  ["D"],
  p("Both Statement I and Statement II are true."))

q(57, "Equilibrium",
  p(r"A weak acid HA has degree of dissociation x. Which option gives the correct expression of \((pH - pK_a)\)?"),
  opts(r"\(\log\left(\frac{1-x}{x}\right)\)", r"\(\log\left(\frac{x}{1-x}\right)\)", "0", r"\(\log(1 + 2x)\)"),
  ["B"],
  p("For weak acid HA",
    r"\(\mathrm{HA \rightleftharpoons H^+(aq) + A^-(aq)}\)",
    r"\(c(1-x) \qquad cx \qquad cx\)",
    r"\([H^+] = Cx\) & \(K_a = \frac{Cx \cdot Cx}{C[1-x]} = \frac{Cx^2}{1-x}\)",
    r"\(K_a = \frac{[H^+]x}{(1-x)}\)",
    r"\(\log K_a = \log[H^+] + \log\left(\frac{x}{1-x}\right)\)",
    r"\(-\log K_a = -\log[H^+] - \log\left(\frac{x}{1-x}\right)\)",
    r"\((pH - pK_a) = \log\left(\frac{x}{1-x}\right)\)"))

at(5)

q(58, "Chemical Bonding and Molecular Structure",
  p(r"Consider 'n' is the number of lone pair of electrons present in the equatorial position of the most stable structure of \(\mathrm{ClF_3}\). The ions from the following with 'n' number of unpaired electrons are",
    r"A. \(\mathrm{V^{3+}}\)", r"B. \(\mathrm{Ti^{3+}}\)", r"C. \(\mathrm{Cu^{2+}}\)", r"D. \(\mathrm{Ni^{2+}}\)", r"E. \(\mathrm{Ti^{2+}}\)",
    "Choose the correct answer from the options given below:"),
  opts("A and C only", "B and C only", "A, D and E only", "B and D only"),
  ["C"],
  p(img(58, 5, (190, 400, 285, 518), "T-shaped ClF3 with two lone pairs in equatorial positions"),
    "No. of Lone pair = 2",
    r"<table><tr><td>Ion</td><td>\(\mathrm{V^{3+}}\)</td><td>\(\mathrm{Ti^{3+}}\)</td><td>\(\mathrm{Cu^{2+}}\)</td><td>\(\mathrm{Ni^{2+}}\)</td><td>\(\mathrm{Ti^{2+}}\)</td></tr>"
    r"<tr><td>(No. of lone pair)</td><td>2</td><td>1</td><td>1</td><td>2</td><td>2</td></tr></table>",
    r"so two lone pair ion \(= \mathrm{V^{3+}, Ni^{2+}, Ti^{2+}}\)"),
  note="In the working the table row and the last line say 'lone pair' where the number of unpaired electrons is meant; the counts (2, 1, 1, 2, 2) and the answer are right.")

q(59, "The p-Block Elements",
  p("Consider the following elements In, Ti, Al, Pb, Sn and Ge.",
    "The most stable oxidation states of elements with highest and lowest first ionisation enthalpies, respectively, are"),
  opts("+1 and +4", "+4 and +1", "+4 and +3", "+2 and +3"),
  ["B"],
  p("From In, Ti, Al, Pb, Sn, Ge.",
    "Highest IE = Ge & most stable oxidation state = +4",
    "Lowest IE = In, & most stable oxidisation state = +3"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 3)",
  note="Ge has the highest and In the lowest first ionisation enthalpy; In's most stable state is +3, which gives option (3) as in Resonance's working, not NTA's (2).")

q(60, "Structure of Atom",
  p("In a multi electron atom, which of the following orbitals described by three quantum numbers will have same energy in absence of electric and magnetic fields?",
    r"A. \(n = 1, l = 0, m_l = 0\)", r"B. \(n = 2, l = 0, m_l = 0\)", r"C. \(n = 2, l = 1, m_l = 1\)",
    r"D. \(n = 3, l = 2, m_l = 1\)", r"E. \(n = 3, l = 2, m_l = 0\)",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "A and B only", "D and E only", "C and D only"),
  ["C"],
  p("In case of multiple electronic species for same energy orbital their n and l are must be same.",
    r"(D: \(n = 3, l = 2, m_l = 1\); E: \(n = 3, l = 2, m_l = 0\)) have same energy."))

at(6)

q(61, "Chemical Kinetics",
  p(r"<table><tr><th>\([A]_0\) / mol \(\mathrm{L^{-1}}\)</th><th>\(t_{1/2}\) / min</th></tr>"
    r"<tr><td>0.100</td><td>200</td></tr><tr><td>0.025</td><td>100</td></tr></table>",
    r"For a given reaction \(\mathrm{R \to P}\), \(T_{1/2}\) is related to \([A]_0\) as given in table.",
    r"Given: \(\log 2 = 0.30\)",
    "Which of the following is <u>true</u>?",
    r"A. The order of the reaction is \(\frac{1}{2}\).",
    r"B. If \([A]_0\) is 1 M, then \(T_{1/2}\) is \(200\sqrt{10}\) min.",
    "C. The order of the reaction changes to 1 if the concentration of reactant changes from 0.100 M to 0.500 M.",
    r"D. \(t_{1/2}\) is 800 min for \([A]_0 = 1.6\) M.",
    "Choose the correct answer from the options given below:"),
  opts("A and C only", "A, B and D only", "C and D only", "A and B only"),
  ["B"],
  p(r"(A) \(\frac{(T_{1/2})_I}{(T_{1/2})_{II}} = \left(\frac{C_1}{C_2}\right)^{1-\text{order}}\)",
    r"\(\Rightarrow \left(\frac{200}{100}\right) = \left(\frac{0.100}{0.025}\right)^{1-\text{order}}\)",
    r"\(\Rightarrow 2 = (4)^{1-\text{order}}\)",
    r"\(\Rightarrow 2 = (2)^{2(1-\text{order})}\)",
    r"\(2(1-\text{order}) = 1\)",
    r"\(1-\text{order} = \frac{1}{2}\)",
    r"order \(= \frac{1}{2}\)",
    r"(B) \(\frac{(T_{1/2})_I}{200} = \left(\frac{1}{0.1}\right)^{1-\frac{1}{2}}\)",
    r"\((T_{1/2}) = 200\sqrt{10}\) min.",
    "(C) On changing initial concentration order of reaction is not change.",
    r"(D) \(\frac{T_{1/2}}{200} = \left(\frac{1.6}{0.1}\right)^{\frac{1}{2}}\)",
    r"\(T_{1/2} = 800\) min."))

at(7)

q(62, "Chemical Bonding and Molecular Structure",
  p("The molecules having square pyramidal geometry are"),
  opts(r"\(\mathrm{SbF_5}\) & \(\mathrm{PCl_5}\)", r"\(\mathrm{BrF_5}\) & \(\mathrm{PCl_5}\)", r"\(\mathrm{BrF_5}\) & \(\mathrm{XeOF_4}\)", r"\(\mathrm{SbF_5}\) & \(\mathrm{XeOF_4}\)"),
  ["C"],
  p("Square pyramidal geometry",
    img(62, 7, (170, 238, 445, 468), "square pyramidal structures of BrF5 and XeOF4, each with one lone pair")))

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The compounds that produce \(\mathrm{CO_2}\) with aqueous \(\mathrm{NaHCO_3}\) solution are:",
    img(63, 7, (170, 525, 385, 942), "A: benzoic acid; B: phenol; C: 2,4,6-trinitrophenol; D: cyclohexanecarboxylic acid; E: 4-methoxyphenol"),
    "Choose the correct answer from the options given below :"),
  opts("A and B only", "A, B and E only", "A, C and D only", "A and C only"),
  ["C"],
  p(r"Carboxylic acid and those which have acidic strength greater than Carboxylic acid gives \(\mathrm{CO_2}\) with \(\mathrm{NaHCO_3}\)."))

q(64, "Solutions",
  p(r"What is the freezing point depression constant of a solvent, 50 g of which contain 1 g non volatile solute (molar mass 256 g \(\mathrm{mol^{-1}}\)) and the decrease in freezing point is 0.40 K?"),
  opts(r"3.72 K kg \(\mathrm{mol^{-1}}\)", r"1.86 K kg \(\mathrm{mol^{-1}}\)", r"4.43 K kg \(\mathrm{mol^{-1}}\)", r"5.12 K kg \(\mathrm{mol^{-1}}\)"),
  ["D"],
  p(r"\(\Delta T_F = K_F \cdot m\)",
    r"\(0.4 = K_F\left(\frac{1 \times 1000}{256 \times 50}\right)\)",
    r"\(K_F = 5.12\) K kg/mole."))

at(8)

q(65, "Practical Chemistry",
  p("The metal ion whose electronic configuration is not affected by the nature of the ligand and which gives a violet colour in non-luminous flame under hot condition in borax bead test is"),
  opts(r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Cr^{3+}}\)", r"\(\mathrm{Ti^{3+}}\)"),
  ["A"],
  p(r"\(\mathrm{Cr^{3+}} = 3d^3 4s^0\)",
    r"Electronic configuration of \(\mathrm{Cr^{3+}}\) does not affected by nature of ligand and give violet colour in non-luminous flame under hot condition in borax bead test."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 3)",
  note="Ni2+ (d8, octahedral t2g6 eg2) is also unaffected by ligand strength and gives a violet bead in the hot oxidising flame, which supports NTA's key (1); Cr3+ gives a green bead.")

q(66, "The d- and f-Block Elements",
  p(r"Which of the following oxidation reactions are carried out by both \(\mathrm{K_2Cr_2O_7}\) and \(\mathrm{KMnO_4}\) in acidic medium?",
    r"A. \(\mathrm{I^- \to I_2}\)", r"B. \(\mathrm{S^{2-} \to S}\)", r"C. \(\mathrm{Fe^{2+} \to Fe^{3+}}\)",
    r"D. \(\mathrm{I^- \to IO_3^-}\)", r"E. \(\mathrm{S_2O_3^{2-} \to SO_4^{2-}}\)",
    "Choose the correct answer from the options given below:"),
  opts("B, C and D only", "C, D and E only", "A, D and E only", "A, B and C only"),
  ["D"],
  p(r"A. \(\mathrm{I^- \to I_2}\)", r"B. \(\mathrm{S^{2-} \to S}\)", r"C. \(\mathrm{Fe^{2+} \to Fe^{3+}}\)"))

q(67, "Haloalkanes and Haloarenes",
  p("The products A and B in the following reactions, respectively are",
    r"\(\mathrm{A \xleftarrow{Ag{-}NO_2} CH_3{-}CH_2{-}CH_2{-}Br \xrightarrow{AgCN} B}\)"),
  opts(r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}NO_2}\), \(\mathrm{CH_3{-}CH_2{-}CH_2{-}NC}\)",
       r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}NO_2}\), \(\mathrm{CH_3{-}CH_2{-}CH_2{-}CN}\)",
       r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}ONO}\), \(\mathrm{CH_3{-}CH_2{-}CH_2{-}CN}\)",
       r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}ONO}\), \(\mathrm{CH_3{-}CH_2{-}CH_2{-}NC}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}NO_2}\), \(\mathrm{CH_3{-}CH_2{-}CH_2{-}NC}\)"))

q(68, "Haloalkanes and Haloarenes",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> \(\mathrm{Et_2N{-}CH_2{-}CH_2{-}Cl}\) will undergo alkaline hydrolysis at a faster rate than \(\mathrm{Et_2CH{-}CH_2{-}CH_2{-}Cl}\).",
    r"<strong>Statement II :</strong> In \(\mathrm{Et_2N{-}CH_2{-}CH_2{-}Cl}\), intramolecular substitution takes place first by involving lone pair of electrons on nitrogen.",
    "In the light of the above statements, choose the most <strong>appropriate answer</strong> from the options given below"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."),
  ["D"],
  p(r"\(\mathrm{Et_2N{-}CH_2{-}CH_2{-}Cl}\) group provides anchimeric assistance due to NGP effect rate of reaction increases."))

at(9)

q(69, "Biomolecules",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> D-glucose pentaacetate reacts with 2,4-dinitrophenylhydrazine.",
    "<strong>Statement II :</strong> Starch, on heating with concentrated sulfuric acid at 100ºC and 2 – 3 atmosphere pressure produces glucose.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Statement I is false but Statement II is true.", "Statement I is true but Statement II is false.",
       "Both Statement I and Statement II are false.", "Both Statement I and Statement II are true."),
  ["A"],
  p("Glucose pentacetate is highly stable acetal hence does not reacts with DNP"))

q(70, "Equilibrium",
  p("Ice and water placed in a closed container at a pressure of 1 atm and temperature 273.15 K.",
    "If pressure of the system is increased 2 times, keeping temperature constant, then identify correct observation from following"),
  opts("The amount of ice decreases.", "Volume of system increases.",
       "The solid phase (ice) disappears completely.", "Liquid phase disappears completely."),
  ["C"],
  p(r"\(\mathrm{H_2O(s)}\) (High volume) \(\underset{T\, =\, 273.15\text{ K}}{\overset{P\, =\, 1\text{ atm}}{\rightleftharpoons}}\) \(\mathrm{H_2O(l)}\) (Low volume)",
    "On increasing pressure volume decrease so ice melt. So amount of ice decrease and finally disappears completely."))

q(71, "Amines",
  p("Consider the following sequence of reactions:",
    img(71, 9, (240, 762, 620, 882), "chlorobenzene with i) Mg, dry ether, ii) CO2, H3O+, iii) NH3, heat gives A; A with Br2, NaOH gives B"),
    r"11.25 mg of chlorobenzene will produce ______ \(\times 10^{-1}\) mg of product B.",
    "(Consider the reactions result in complete conversion.)",
    r"[Given molar mass of C, H, O, N and Cl as 12, 1, 16, 14 and 35.5 g \(\mathrm{mol^{-1}}\) respectively]"),
  [], {"value": 93, "tolerance": 0},
  p(img(71, 9, (170, 1005, 1010, 1122), "chlorobenzene to phenylmagnesium chloride to benzoic acid to benzamide to aniline")))

q(72, "Some Basic Concepts of Chemistry",
  p("Quantitative analysis of an organic compound (X) shows following % composition",
    "C : 14.5% &nbsp;&nbsp; Cl : 64.46% &nbsp;&nbsp; H : 1.8%",
    r"(Empirical formula mass of the compound (X) is ______ \(\times 10^{-1}\))",
    r"[Given molar mass in g \(\mathrm{mol^{-1}}\) of C : 12, H : 1, O : 16, Cl : 35.5]"),
  [], {"value": 1655, "tolerance": 0},
  p(r"<table><tr><th>Element</th><th>%</th><th>Mole</th><th>Simple ratio</th><th>Simplest whole no. ratio</th></tr>"
    r"<tr><td>C</td><td>14.5</td><td>\(\frac{14.5}{12} = 1.20\)</td><td>1</td><td>2</td></tr>"
    r"<tr><td>Cl</td><td>64.46</td><td>\(\frac{64.46}{35.5} = 1.82\)</td><td>1.5</td><td>3</td></tr>"
    r"<tr><td>H</td><td>1.8</td><td>\(\left(\frac{1.8}{1}\right) = 1.8\)</td><td>1.5</td><td>3</td></tr>"
    r"<tr><td>O</td><td>20.04</td><td>\(\frac{20.04}{16} = 1.25\)</td><td>1</td><td>2</td></tr></table>",
    r"Empirical formula \(= \mathrm{C_2Cl_3H_3O_2}\)",
    "Empirical formula mass = 165.5",
    r"\(= 1655 \times 10^{-1}\)"),
  note="The working takes O as 20.04%; it is 100 − 14.5 − 64.46 − 1.8 = 19.24% (19.24/16 = 1.20). The ratio C : Cl : H : O = 2 : 3 : 3 : 2 and the answer 1655 are unchanged.")

at(10)

q(73, "Thermodynamics",
  p(r"The formation enthalpies, \(\Delta H_f^\circ\) for \(\mathrm{H_{(g)}}\) and \(\mathrm{O_{(g)}}\) are 220.0 and 250.0 kJ \(\mathrm{mol^{-1}}\), respectively, at 298.15 K, and \(\Delta H_f^\circ\) for \(\mathrm{H_2O_{(g)}}\) is \(-242.0\) kJ \(\mathrm{mol^{-1}}\) at the same temperature. The average bond enthalpy of the O–H bond in water at 298.15 K ____ kJ \(\mathrm{mol^{-1}}\) (nearest integer)."),
  [], {"value": 466, "tolerance": 0},
  p(img(73, 10, (170, 670, 660, 822), "cycle: H2(g) + 1/2 O2(g) to H2O(g), ΔH = −242 kJ/mol, via 2H(g) and O(g)"),
    r"\(\Delta H = 2 \times 220 + 250 - 2\epsilon_{O-H} = -242\)",
    r"\(2\epsilon_{O-H} = 2 \times 220 + 250 + 242\)",
    r"\(= 932\)",
    r"\(\epsilon_{O-H} = 466\) kJ/mole."))

q(74, "Electrochemistry",
  p(r"Given below the plot of the molar conductivity vs \(\sqrt{\text{concentration}}\) for KCl in aqueous solution.",
    img(74, 10, (415, 1005, 780, 1225), "molar conductivity falling linearly with root concentration: 150 at 0.1 and 100 at 0.15 (mol/L)^1/2"),
    r"If, for the higher concentration of KCl solution, the resistance of the conductivity cell is 100 \(\Omega\), then the resistance of the same cell with the dilute solution is 'x' \(\Omega\).",
    "The value of x is ______ (Nearest integer)"),
  [], {"value": 150, "tolerance": 0},
  p(r"\(\lambda_m = \frac{K \times 1000}{M} = \left(\frac{l}{a}\right)\frac{1}{R}\left(\frac{1000}{M}\right)\)",
    r"\(\frac{(\lambda_m)_{Higher}}{(\lambda_m)_{dilute}} = \frac{R_{dilute} \times M_{dilute}}{R_{Higher} \times M_{Higher}}\)",
    r"\(\Rightarrow \frac{100}{150} = \frac{R_{dilute} \times (0.1)^2}{100 \times (0.15)^2}\)",
    r"\(R_{dilute} = 150\,\Omega\)"))

at(11)

q(75, "Some Basic Concepts of Chemistry",
  p(r"The molarity of a 70% (mass/mass) aqueous solution of a monobasic acid (X) is ______ \(\times 10^{-1}\) M (Nearest integer)",
    r"[Given: Density of aqueous solution of (X) is 1.25 g \(\mathrm{mL^{-1}}\), Molar mass of the acid is 70 g \(\mathrm{mol^{-1}}\)]"),
  [], {"value": 125, "tolerance": 0},
  p(r"\(M = \frac{\%(w/w) \times 10\,d}{GMM}\)",
    r"\(= \frac{70 \times 10 \times 1.25}{70}\)",
    "= 12.5 M",
    r"\(= 125 \times 10^{-1}\) M"))


paper.save()
