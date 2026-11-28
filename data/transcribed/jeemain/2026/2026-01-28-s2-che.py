"""28 Jan 2026 Shift 2, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 25-37)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s2-che")
q, img, at = paper.q, paper.img, paper.at

STMT2 = ("Both Statement I and Statement II are true", "Statement I is true but Statement II is false",
         "Both Statement I and Statement II are false", "Statement I is false but Statement II is true")

at(25)

q(51, "Hydrocarbons",
  p("Identify the correct statements :",
    r"The presence of \(\mathrm{-NO_2}\) group in benzene ring",
    "A. activates the ring towards electrophilic substitutions.",
    "B. deactivates the ring towards electrophilic substitutions.",
    "C. activates the ring towards nucleophilic substitutions.",
    "D. deactivates the ring towards nucleophilic substitutions."),
  opts("B and D Only", "C and A Only", "A and D Only", "B and C Only"),
  ["D"],
  p(r"Presence of \(\mathrm{NO_2}\) group in Benzene ring deactivate ring towards electrophilic substitution reaction due to -M effective &amp; activate ring towards nucleophilic substitution.",
    r"Ans. \(\rightarrow\) (4) B &amp; C"))

q(52, "The p-Block Elements",
  p("Given below are two statements :",
    r"<b>Statement I</b> : The increasing order of boiling point of hydrogen halides is \(\mathrm{HCl \lt HBr \lt HI \lt HF}\).",
    r"<b>Statement II</b> : The increasing order of melting point of hydrogen halides is \(\mathrm{HCl \lt HBr \lt HF \lt HI}\).",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts(*STMT2),
  ["A"],
  p("Correct order of",
    r"(i) Boiling point : \(\mathrm{HF > HI > HBr > HCl}\)",
    r"(ii) Melting point : \(\mathrm{HI > HF > HBr > HCl}\)"))

q(53, "Classification of Elements and Periodicity in Properties",
  p("Consider the elements N, P, O, S, Cl and F . The number of valence electrons present in the elements with most and least metallic character from the above list is respectively."),
  opts("7 and 5", "5 and 6", "5 and 7", "6 and 7"),
  ["C"],
  p("Least metallic = F , valence electrons = 7",
    "Most metallic = P , valence electrons = 5"))

at(26)

q(54, "Equilibrium",
  p("Observe the following equilibrium in a 1 L flask.",
    r"\(\mathrm{A(g) \rightleftharpoons B(g)}\)",
    "At T(K) , the equilibrium concentrations of A and B are 0.5 M and 0.375 M respectively. 0.1 moles of A is added into the flask and heated to T(K) to establish the equilibrium again. The new equilibrium concentrations (in M ) of A and B are respectively."),
  opts("0.367 , 0.275", "0.53 , 0.4", "0.742 , 0.557", "0.557 , 0.418"),
  ["D"],
  p(r"\(\mathrm{A \rightleftharpoons B}\)",
    "0.5M &nbsp; 0.375M (At equilibrium)",
    r"\(K_{eq} = \frac{[B]_{eq}}{[A]_{eq}} = \frac{0.375}{0.5} = 0.75\)",
    "Now 0.1 mole of A is added so reaction will move in forward direction.",
    r"\(\mathrm{A \rightleftharpoons B}\)",
    r"\(0.6 - x \quad 0.375 + x\)",
    r"\(K_{eq} = 0.75 = \frac{0.375 + x}{0.6 - x}\)",
    r"\(0.45 - 0.75x = 0.375 + x\)",
    r"\(1.75x = 0.075\)",
    r"\(x = \frac{0.075}{1.75} = \frac{3}{70} = 0.043\)",
    r"Moles of A \(= 0.6 - 0.043 = 0.557\)",
    "Moles of B = 0.418",
    "Ans. (4) is correct."))

q(55, "Equilibrium",
  p(r"The plot of \(\log_{10}K\) vs \(\frac{1}{T}\) gives a straight line. The intercept and slope respectively are (where K is equilibrium constant)."),
  opts(r"\(\frac{2.303R}{\Delta H^\circ}, \frac{2.303R}{\Delta S^\circ}\)", r"\(\frac{\Delta S^\circ}{2.303R}, -\frac{\Delta H^\circ}{2.303R}\)",
       r"\(-\frac{\Delta S^\circ R}{2.303}, \frac{\Delta H^\circ R}{2.303}\)", r"\(-\frac{\Delta H^\circ}{2.303R}, \frac{\Delta S^\circ}{2.303R}\)"),
  ["B"],
  p(r"\(\log_{10}K = -\frac{\Delta H^\circ}{2.303RT} + \frac{\Delta S^\circ}{2.303R}\)",
    r"y -intercept \(= \frac{\Delta S^\circ}{2.303R}\)",
    r"Slope \(= -\frac{\Delta H^\circ}{2.303R}\)",
    "Ans. (2) is correct."))

at(27)

q(56, "Alcohols, Phenols and Ethers",
  p("The reactions which produce alcohol as the product :",
    r"A. \(\mathrm{CH_4 + O_2 \xrightarrow[\Delta]{Mo_2O_3}}\)",
    r"B. \(\mathrm{2CH_3CH_3 + 3O_2 \xrightarrow[\Delta]{(CH_3COO)_2Mn}}\)",
    r"C. \(\mathrm{(CH_3)_3CH \xrightarrow{KMnO_4}}\)",
    r"D. \(\mathrm{2CH_4 + O_2 \xrightarrow{Cu/523\,K/100\,atm.}}\)",
    r"E. \(\mathrm{CH_3{-}CH{=}CH{-}CH_3 \xrightarrow{KMnO_4/H^+}}\)",
    "Choose the correct answer from the options given below :"),
  opts("A and D Only", "A, C and E Only", "C and D Only", "B, D and E Only"),
  ["C"],
  p("Reaction given Alcohol",
    r"(A) \(\mathrm{CH_4 + O_2 \xrightarrow[\Delta]{Mo_2O_3} HCHO}\)",
    r"(B) \(\mathrm{2CH_3CH_3 + 3O_2 \xrightarrow[\Delta]{(CH_3COO)_2Mn} CH_3COOH}\)",
    r"(C) \(\mathrm{(CH_3)_3CH \xrightarrow{KMnO_4} (CH_3)_3C{-}OH}\)",
    r"(D) \(\mathrm{2CH_4 + O_2 \xrightarrow[523\,K,100\,atm.]{Cu} CH_3{-}OH}\)",
    r"(E) \(\mathrm{CH_3{-}CH{=}CH{-}CH_3 \xrightarrow{KMnO_4/H^+} CH_3COOH}\)",
    r"Ans. \(\rightarrow\) (3) C, D"))

q(57, "The d- and f-Block Elements",
  p("Consider the following statements about manganate and permanganate ions. Identify the correct statements :",
    "A. The geometry of both manganate and permanganate ions is tetrahedral.",
    "B. The oxidation states of Mn in manganate and permanganate are +7 and +6, respectively.",
    "C. Oxidation of Mn (II) salt by peroxodisulphate gives manganate ion as the final product.",
    "D. Manganate ion is paramagnetic and permanganate ions is diamagnetic.",
    "E. Acidified permanganate ion reduces oxalate, nitrite and iodide ions.",
    "Choose the correct answer from the options given below:"),
  opts("A, C and D Only", "A, B and C Only", "A, D and E Only", "A and D Only"),
  ["D"],
  p(r"Manganate ion \(\rightarrow \mathrm{MnO_4^{2-}}\)",
    r"Permanganate ion \(\rightarrow \mathrm{MnO_4^-}\)",
    r"(A) Both are tetrahedral ( \(d^3s\) Hybridisation)",
    r"(B) \(\mathrm{MnO_4^-}\) ( +7 oxidation state)",
    r"\(\mathrm{MnO_4^{2-}}\) ( +6 oxidation state)",
    r"(C) \(\mathrm{Mn^{2+} + S_2O_8^{2-} \rightarrow MnO_4^-}\) (Permanganate ion)",
    r"(D) \(\mathrm{MnO_4^-} \rightarrow\) Diamagnetic",
    r"\(\mathrm{MnO_4^{2-}} \rightarrow\) Paramagnetic",
    "(E) It is oxidising agent"))

at(28)

q(58, "Haloalkanes and Haloarenes",
  p("Which of the following reaction is NOT correctly represented?"),
  opts(img(58, 28, (215, 285, 500, 432), "1-methylcyclohexene with Br2, hν gives 1-(bromomethyl)cyclohexene (major product)"),
       img(58, 28, (650, 283, 935, 405), "benzenediazonium chloride with Cu2Br2/HBr gives bromobenzene"),
       img(58, 28, (215, 440, 530, 557), "toluene with Br2, hν gives benzyl bromide"),
       img(58, 28, (650, 440, 1105, 545), "toluene with Br2, Fe in the dark gives ortho and para bromotoluenes")),
  ["A"],
  p(img(58, 28, (185, 588, 632, 1140), "the four reactions as written: (1) 1-methylcyclohexene to 1-(bromomethyl)cyclohexene, (2) Sandmeyer reaction to bromobenzene, (3) toluene to benzyl bromide, (4) toluene with Br2/Fe to o- and p-bromotoluene"),
    "Major product of reaction (1) will be",
    img(58, 28, (185, 1175, 500, 1290), "1-methylcyclohexene + Br2, hν gives the allylic bromide with Br on the ring carbon next to the double bond, beside the methyl group"),
    r"As \(3^\circ\) radical more stable",
    "Ans. (1)"))

at(29)

q(59, "Structure of Atom",
  p(r"The wavelength of photon ' A ' is 400 nm. The frequency of photon ' B ' is \(10^{16}\) s\(^{-1}\). The wave number of photon ' C ' is \(10^{4}\) cm\(^{-1}\). The correct order of energy of these photons is :"),
  opts("C > B > A", "B > A > C", "A > B > C", "A > C > B"),
  ["B"],
  p("(1) Wavelength of A = 400 nm .",
    r"(2) Wavelength of \(B(\lambda) = \frac{C}{v} = \frac{3 \times 10^{8}}{10^{16}} = 3 \times 10^{-8} = 30 \times 10^{-9} = 30\) nm .",
    r"(3) Wavelength of \(C(\lambda) = \frac{1}{\bar{v}} = \frac{1}{10^{4}} = 10^{-4}\) cm \(= 10^{-6}\) m = 1000 nm",
    r"Here \(\lambda_C > \lambda_A > \lambda_B\)",
    r"Energy \((E) \propto \frac{1}{\lambda}\)",
    r"So \(E_B > E_A > E_C\)",
    "Ans. (2) is correct."))

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The cyclic cations having the same number of hyperconjugation are :",
    img(60, 29, (185, 668, 968, 772), "four cyclohexyl cations A, B, C and D with different alkyl substituents next to the positive carbon"),
    "Choose the correct answer from the options given below:"),
  opts("A and C Only", "B and C Only", "A and B Only", "A, C and D only"),
  ["A"],
  p(img(60, 29, (185, 908, 462, 1278), "the four cations with their α-hydrogen counts: (A) 6 αH, (B) 7 αH, (C) 6 αH, (D) 5 αH"),
    "Ans. – (1) A &amp; C"))

at(30)

q(61, "Biomolecules",
  p("Structures of four disaccharides are given below. Among the given disaccharides, the non-reducing sugar is :"),
  opts(img(61, 30, (215, 133, 618, 330), "a glucopyranose joined through O to the anomeric carbon of a fructofuranose (sucrose)"),
       img(61, 30, (215, 333, 582, 527), "two glucopyranose rings joined C1–O–C4; the second ring has a free OH at its anomeric carbon"),
       img(61, 30, (215, 533, 592, 727), "two pyranose rings joined C1–O–C4; the second ring has a free anomeric OH"),
       img(61, 30, (215, 730, 592, 925), "two pyranose rings joined C1–O–C4; the second ring has a free anomeric OH")),
  ["A"],
  p("Structure (1) given is of sucrose which is non reducing.",
    "For non reducing sugar compound should have acetal linkage not hemi acetal linkage.",
    img(61, 30, (258, 998, 382, 1077), "a carbon bearing two OR groups (acetal)")))

q(62, "Chemical Bonding and Molecular Structure",
  p("Match List-I with List-II according to shape.",
    r"<table><tr><th>List-I</th><th>List-II</th></tr>"
    r"<tr><td>A. \(\mathrm{XeO_3}\)</td><td>I. \(\mathrm{BrF_5}\)</td></tr>"
    r"<tr><td>B. \(\mathrm{XeF_2}\)</td><td>II. \(\mathrm{NH_3}\)</td></tr>"
    r"<tr><td>C. \(\mathrm{XeO_2F_2}\)</td><td>III. \(\mathrm{[I_3]^-}\)</td></tr>"
    r"<tr><td>D. \(\mathrm{XeOF_4}\)</td><td>IV. \(\mathrm{SF_4}\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-II, B-I, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I"),
  ["B"],
  p(r"\(\mathrm{XeF_2}\) &amp; \(\mathrm{I_3^-}\) : 2 bond pair 3 lone pair ; Linear",
    r"\(\mathrm{XeOF_4}\) &amp; \(\mathrm{BrF_5}\) : 5 bond pair 1 lone pair ; Square pyramidal",
    r"\(\mathrm{XeO_2F_2}\) &amp; \(\mathrm{SF_4}\) : 4 bond pair 1 lone pair ; See saw",
    r"\(\mathrm{XeO_3}\) &amp; \(\mathrm{NH_3}\) : 3 bond pair 1 lone pair ; Pyramidal"))

at(31)

q(63, "Amines",
  p(r"A student performed analysis of aliphatic organic compound ' X ' which on analysis gave C = 61.01%, H = 15.25%, N = 23.74% .",
    r"This compound, on treatment with \(\mathrm{HNO_2/H_2O}\) produced another compound ' Y ' which did not contain any nitrogen atom. However, the compound 'Y' upon controlled oxidation produced another compound ' Z ' that responded to iodoform test. The structure of ' X ' is:"),
  opts(r"\(\mathrm{CH_3CH_2CH_2NH_2}\)", r"\(\mathrm{Ph{-}CH(CH_3){-}NH_2}\)",
       r"\(\mathrm{(CH_3)_2CH{-}NH_2}\)", r"\(\mathrm{CH_3{-}CH_2{-}CH(NH_2){-}CH_3}\)"),
  ["C"],
  p(img(63, 31, (185, 580, 652, 832), "isopropylamine with HNO2 gives the diazonium ion, which loses N2 to the isopropyl cation; with H2O it gives propan-2-ol (Y), which on oxidation gives acetone (Z), which gives the iodoform test")))

q(64, "Solutions",
  p("Consider the following aqueous solutions.",
    "I. 2.2 g Glucose in 125 mL of solution.",
    "II. 1.9 g Calcium chloride in 250 mL of solution.",
    "III. 9.0 g Urea in 500 mL of solution.",
    "IV. 20.5 g Aluminium sulphate in 750 mL of solution.",
    "The correct increasing order of boiling point of these solutions will be:",
    r"[Given: Molar mass in g mol\(^{-1}\) : H = 1 , C = 12 , N = 14 , O = 16 , Cl = 35.5 , Ca = 40 , Al = 27 and S = 32 ]"),
  opts("I &lt; II &lt; III &lt; IV", "III &lt; I &lt; II &lt; IV", "II &lt; III &lt; I &lt; IV", "II &lt; III &lt; IV &lt; I"),
  ["A"],
  p(r"\(\Delta T_b = i \cdot k_b \cdot m\)",
    "For dilute solution ( M = m )",
    r"<table><tr><th>Molarity</th><th>\(i \times m\)</th></tr>"
    r"<tr><td>(I) \(M_{glucose} = \frac{2.2}{180} \times \frac{1000}{125} = 0.098\)</td><td>\(0.098 \times 1\)</td></tr>"
    r"<tr><td>(II) \(M_{CaCl_2} = \frac{1.9}{111} \times \frac{1000}{250} = 0.068\)</td><td>\(0.068 \times 3\)</td></tr>"
    r"<tr><td>(III) \(M_{urea} = \frac{9}{60} \times \frac{1000}{500} = 0.3\)</td><td>\(0.3 \times 1\)</td></tr>"
    r"<tr><td>(IV) \(M_{Al_2(SO_4)_3} = \frac{20.5}{342} \times \frac{1000}{750} \simeq 0.08\)</td><td>\(0.08 \times 5\)</td></tr></table>",
    r"Order of \(\Delta T_b = \mathrm{Al_2(SO_4)_3} >\) Urea \(> \mathrm{CaCl_2} >\) Glucose",
    r"So order of BP \(= \mathrm{Al_2(SO_4)_3} >\) Urea \(> \mathrm{CaCl_2} >\) Glucose",
    "So Answer will be I &lt; II &lt; III &lt; IV"))

at(32)

q(65, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct order of acidic strength of the major products formed in the given reactions, is :",
    r"A. \(\mathrm{PhNH_2 \xrightarrow[(2)\,CuCN,\ (3)\,H_3O^+/\Delta]{(1)\,NaNO_2 + HCl(\lt 5^\circ C)} [A]}\)",
    r"B. \(\mathrm{CH_3CH_2CHO \xrightarrow[\Delta]{[Ag(NH_3)_2]^+,\,OH^-} [B]}\)",
    r"C. \(\mathrm{CH_4 + O_2 \xrightarrow[(ii)\,Na_2Cr_2O_7/H^+]{(i)\,Mo_2O_3} [C]}\)",
    r"D. \(\mathrm{PhCH_2MgBr + CO_2 \xrightarrow[H_3O^+]{Dry\ ether} [D]}\)",
    "Choose the correct answer from the options given below :"),
  opts("C &gt; B &gt; A &gt; D", "A &gt; D &gt; C &gt; B", "A &gt; D &gt; B &gt; C", "C &gt; A &gt; D &gt; B"),
  ["D"],
  p("Correct order of acidic strength of major product formed in the given reaction is",
    r"(A) \(\mathrm{PhNH_2 \xrightarrow[(2)\,CuCN,\ (3)\,H_3O^+]{(1)\,NaNO_2 + HCl} PhCOOH}\)",
    r"(B) \(\mathrm{CH_3CH_2{-}CHO \xrightarrow[\Delta]{Ag(NH_3)_2OH} CH_3{-}CH_2{-}COOH}\)",
    r"(C) \(\mathrm{CH_4 + O_2 \xrightarrow[Na_2Cr_2O_7/H^+]{Mo_2O_3} HCOOH}\)",
    r"(D) \(\mathrm{Ph{-}CH_2MgBr + CO_2 \xrightarrow[H_3O^+]{Dry\ ether} Ph{-}CH_2{-}COOH}\)",
    "Ans. (4) C &gt; A &gt; D &gt; B"))

q(66, "Amines",
  p("Total number of alkali insoluble solid sulphonamides obtained by reaction of given amines with Hinsberg's reagent is.......",
    "Aniline, N-Methylaniline, Methanamine, N, N-Dimethylmethanamine, N-Methyl methanamine, Phenylmethanamine, N-propylaniline, N-phenylaniline, N, N-Dimethylaniline, Allyl amine, Isopropyl amine"),
  opts("4", "2", "8", "5"),
  ["A"],
  p(r"\(2^\circ\) Amine are insoluble with hinsberg reagent.",
    r"\(\mathrm{Ph{-}NH{-}CH_3}\), \(\mathrm{Me{-}NH{-}Me}\),",
    r"\(\mathrm{Ph{-}NH{-}CH_2{-}CH_2{-}CH_3}\), \(\mathrm{Ph{-}NH{-}Ph}\)",
    "Ans. (1) 4"))

at(33)

q(67, "Practical Chemistry",
  p("Consider the following reactions.",
    r"\(\mathrm{Na_2B_4O_7 \xrightarrow{\Delta} 2X + Y}\)",
    r"\(\mathrm{CuSO_4 + Y \xrightarrow{Non\text{-}Luminous\ flame} Z + SO_3}\)",
    r"\(\mathrm{2Z + 2X + Carbon \xrightarrow{Luminous\ flame} 2Q + Na_2B_4O_7 + CO}\)",
    "The oxidation states of Cu in Z and Q , respectively are :"),
  opts("+2 and +2", "+2 and +1", "+1 and +2", "+1 and +1"),
  ["B"],
  p(r"\(\mathrm{Na_2B_4O_7 \xrightarrow{\Delta} \underset{(X)}{(2NaBO_2)} + B_2O_3}\)",
    r"\(\mathrm{CuSO_4 + B_2O_3 \xrightarrow[Non\text{-}luminous\ flame]{\Delta} \underset{(Blue\ bead)\ (Z)}{\overset{+2}{Cu}(BO_2)_2} + SO_3}\)",
    r"\(\mathrm{2Cu(BO_2)_2 + 2NaBO_2 + C \xrightarrow[Luminous\ flame]{\Delta} \underset{Colourless\ (Q)}{2\overset{+1}{Cu}BO_2} + Na_2B_4O_7 + CO}\)"))

q(68, "Some Basic Concepts of Chemistry",
  p("For the given reaction;",
    r"\(\mathrm{CaCO_3 + 2HCl \rightarrow CaCl_2 + H_2O + CO_2}\)",
    r"If 90 g \(\mathrm{CaCO_3}\) is added to 300 mL of HCl which contains 38.55%HCl by mass and has density 1.13 g mL\(^{-1}\), then which of the following option is correct?",
    r"Given molar mass of H , Cl , Ca and O are 1, 35.5, 40 and 16 g mol\(^{-1}\) respectively."),
  opts("64.97 g of HCl remains unreacted", r"32.85 g of \(\mathrm{CaCO_3}\) remains unreacted",
       "97.30 g of HCl reacted", "60.32 g of HCl reamains unreacted"),
  ["A"],
  p("Density of HCl solution (d) = 1.13 g/ml",
    "V = 300ml",
    "Wt. of HCl solution = 339 g",
    r"Wt. of HCl \(= 339 \times \frac{38.55}{100} = 130.68\) g",
    "(LR)",
    r"\(\mathrm{CaCO_3 + 2HCl \rightarrow CaCl_2 + H_2O + CO_2}\)",
    r"\(\frac{90}{100} = 0.90\) mole &nbsp; \(\frac{130.68}{36.5} = 3.58\) mole",
    "Moles of HCl remained = 1.78 mole.",
    "Mass of HCl remained = 64.97 g ."))

q(69, "Coordination Compounds",
  p(r"The correct increasing order of spin-only magnetic moment values of the complex ions \(\mathrm{[MnBr_4]^{2-}}\) (A), \(\mathrm{[Cu(H_2O)_6]^{2+}}\) (B), \(\mathrm{[Ni(CN)_4]^{2-}}\) (C) and \(\mathrm{[Ni(H_2O)_6]^{2+}}\) (D) is:"),
  opts("A = B &lt; C &lt; D", "A = B &lt; D &lt; C", "C = D &lt; B &lt; A", "C &lt; B &lt; D &lt; A"),
  ["D"],
  p(r"\(\mathrm{Mn^{2+}}\ 3d^5 \quad n = 5\)",
    r"\(\mathrm{Cu^{2+}}\ 3d^9\ t_{2g}^{2,2,2}\ e_g^{2,1} \quad n = 1\)",
    r"\(\mathrm{Ni^{2+}}\ 3d^8\) square planar \(n = 0\)",
    r"\(\mathrm{Ni^{2+}}\ 3d^8\) tetrahedral \(e^{2,2}\ t_2^{2,1,1} \quad n = 2\)"),
  note="The working calls [Ni(H₂O)₆]²⁺ tetrahedral; it is octahedral (t₂g⁶ e_g²), which also has 2 unpaired electrons, so the answer is unchanged.")

at(34)

q(70, "Organic Chemistry: Some Basic Principles and Techniques",
  p("A student has been given 0.314 g of an organic compound and asked to estimate Sulphur. During the experiment, the student has obtained 0.4813 g of barium sulphate. The percentage of sulphur present in the compound is ____ .",
    r"(Given Molar mass in g mol\(^{-1}\) S : 32 , \(\mathrm{BaSO_4}\) : 233 )"),
  opts("42.10%", "63.15%", "21.05%", "48.24%"),
  ["C"],
  p(r"\(\%S = \frac{32}{233} \times \frac{0.4813}{0.314} \times 100\)",
    r"\(= 21.052\%\)",
    "Ans. (3) 21.05%"))

q(71, "Structure of Atom",
  p(r"Two positively charged particles \(m_1\) and \(m_2\) have been accelerated across the same potential difference of 200 keV as shown below.",
    img(71, 34, (455, 758, 782, 947), "two positive particles m1 and m2 accelerated in vacuum towards a negative plate, connected to a 200 keV power supply"),
    r"[Given mass of \(m_1 = 1\) amu and \(m_2 = 4\) amu]",
    r"The deBroglie wavelength of \(m_1\) will be x times of \(m_2\). The value of x is ____ . (nearest integer)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\lambda_d = \frac{h}{\sqrt{2mK.E.}}\)",
    "Here KE is same i.e. 200 k eV",
    r"So \(\lambda_d \propto \frac{1}{\sqrt{m}}\)",
    r"\(\frac{(\lambda_d)_{m_1}}{(\lambda_d)_{m_2}} = \sqrt{\frac{m_2}{m_1}} = \sqrt{4} = 2\)",
    r"\((\lambda_d)_{m_1} = 2(\lambda_d)_{m_2}\)",
    "So x = 2 ."))

at(35)

q(72, "Chemical Kinetics",
  p(r"\(\mathrm{A \rightarrow B}\) (first reaction)",
    r"\(\mathrm{C \rightarrow D}\) (second reaction)",
    r"Consider the above two first-order reactions. The rate constant for first reaction at 500 K is double of the same at 300 K . At 500 K, 50% of the reaction becomes complete in 2 hour. The activation energy of the second reaction is half of that of first reaction. If the rate constant at 500 K of the second reaction becomes double of the rate constant of first reaction at the same temperature; then rate constant for the second reaction at 300 K is ____ \(\times 10^{-1}\) hour\(^{-1}\) (nearest integer)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"For \(\mathrm{A \xrightarrow{K_1} B}\)",
    r"\(\ln(2) = \frac{E_{a_1}}{R}\left[\frac{1}{300} - \frac{1}{500}\right]\)",
    r"\(E_{a_1} = \frac{\ln 2 \times R \times 1500}{2}\)",
    r"\(E_{a_2} = \frac{E_{a_1}}{2} = \frac{\ln 2 \times R \times 1500}{4}\)",
    r"\((K_1)_{at\,500\,K} = \frac{\ln 2}{2}\)",
    r"\((K_2)_{at\,500\,K} = \ln 2\)",
    r"Now for \(\mathrm{C \xrightarrow{K_2} D}\)",
    r"\(\ln\left[\frac{(K_2)_{at\,500\,K}}{(K_2)_{at\,300\,K}}\right] = \left(\frac{\ln 2 \times R \times 1500}{4}\right) \times \frac{1}{R} \times \left[\frac{1}{300} - \frac{1}{500}\right]\)",
    r"\((K_2)_{at\,300\,K} = \frac{\ln 2}{\sqrt{2}} = 0.49\)",
    r"\((K_2)_{at\,300\,K} = 4.9 \times 10^{-1}\)",
    "Ans is 5."))

q(73, "Electrochemistry",
  p(r"For strong electrolyte \(\Lambda_m\) increases slowly with dilution and can be represented by the equation \(\Lambda_m = \Lambda_m^\circ - Ac^{1/2}\)",
    r"Molar conductivity values of the solutions of strong electrolyte AB at \(18^\circ\)C are given below :",
    r"<table><tr><td>c [mol L\(^{-1}\)]</td><td>0.04</td><td>0.09</td><td>0.16</td><td>0.25</td></tr>"
    r"<tr><td>\(\Lambda_m\) [S cm\(^2\) mol\(^{-1}\)]</td><td>96.1</td><td>95.7</td><td>95.3</td><td>94.9</td></tr></table>",
    r"The value of constant A based on the above data [ in S cm\(^2\) mol\(^{-1}\)/(mol/L)\(^{1/2}\) ] unit is ____ ."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Using equation : \(\Lambda_m = \Lambda_m^0 - A\sqrt{c}\)",
    r"\(96.1 = \Lambda_m^0 - A\sqrt{0.04}\)",
    r"\(96.1 = \Lambda_m^0 - A \times 0.2\) ...(1)",
    r"\(95.7 = \Lambda_m^0 - A \times \sqrt{0.09}\)",
    r"\(95.7 = \Lambda_m^0 - A \times 0.3\) ...(2)",
    "From eq. (1) and eq. (2)",
    "A = 4"))

at(36)

q(74, "Electrochemistry",
  p(r"A volume of x mL of 5M \(\mathrm{NaHCO_3}\) solution was mixed with 10 mL of 2M \(\mathrm{H_2CO_3}\) solution to make an electrolytic buffer. If the same buffer was used in the following electrochemical cell to record a cell potential of 235.3 mV , then the value of x = ____ mL (nearest integer).",
    r"\(\mathrm{Sn(s) | Sn(OH)_6^{2-}(0.5M) | HSnO_2^-(0.05M) | OH^- | Bi_2O_3(s) | Bi(s)}\)",
    "Consider up to one place of decimal for intermediate calculations",
    r"Given : \(E^\circ_{\mathrm{HSnO_2^-|Sn(OH)_6^{2-}}} = -0.9\) V, \(E^\circ_{\mathrm{Bi_2O_3|Bi}} = -0.44\) V, \(pK_{a(\mathrm{H_2CO_3})} = 6.11\), \(\frac{2.303RT}{F} = 0.059\) V, Anti log(1.29) = 19.5"),
  [],
  {"value": 78, "tolerance": 0},
  p(r"<b>NTA Ans. (78)</b>",
    "We have considered",
    r"\(E^\circ_{\mathrm{[Sn(OH)_6]^{2-}/HSnO_2^-}} = -0.9\) V",
    r"\(\mathrm{Pt | HSnO_2^-(aq), [Sn(OH)_6]^{2-}(aq), OH^-(aq) | Bi_2O_3(s) | Bi(s)}\)",
    "0.5M &nbsp; 0.05M",
    r"\(E^\circ_{cell} = +0.9 - 0.44 = 0.46\) V",
    img(74, 36, (185, 832, 602, 1308), "oxidation half HSnO2− + H2O + 3OH− → [Sn(OH)6]2− + 2e−; reduction half Bi2O3 + 3H2O + 6e− → 2Bi + 6OH−; Nernst equation 0.2353 = 0.46 − (0.059/6) × 3 log[10/[OH−]], giving log[10/OH−] = 7.6, pOH = 6.6, pH = 7.4"),
    img(74, 37, (185, 105, 448, 395), "pH = pKa1 + log([HCO3−]/[H2CO3]); 7.4 = 6.11 + log(5x/20); 1.29 = log(x/4); x/4 = 19.5; x = 78"),
    r"Note : In question paper, \(E^\circ_{\mathrm{HSnO_2^-/[Sn(OH)_6]^{2-}}} = -0.9\) V data is given, but NTA has given answer by considering \(E^\circ_{\mathrm{[Sn(OH)_6]^{2-}/HSnO_2^-}} = -0.9\) V therefore this question should be <b>BONUS</b>."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: Bonus)",
  note="NTA's key is 78, but it reverses the given standard potential (it takes E° of [Sn(OH)₆]²⁻/HSnO₂⁻ as −0.9 V where the question gives E° of HSnO₂⁻/[Sn(OH)₆]²⁻). Career Point says it should be a bonus. Check NTA's final key.")

at(37)

q(75, "Coordination Compounds",
  p(r"The number of isoelectronic species among \(\mathrm{Sc^{3+}, Cr^{2+}, Mn^{3+}, Co^{3+}}\) and \(\mathrm{Fe^{3+}}\) is ' n '. If ' n ' moles of AgCl is formed during the reaction of complex with formula \(\mathrm{CoCl_3(en)_2NH_3}\) with excess of \(\mathrm{AgNO_3}\) solution, then the number of electrons present in the \(t_{2g}\) orbital of the complex is ____ ."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"<table><tr><td>\(\mathrm{Sc^{+3}}\)</td><td>18</td></tr><tr><td>\(\mathrm{Cr^{+2}}\)</td><td>22</td></tr>"
    r"<tr><td>\(\mathrm{Mn^{+3}}\)</td><td>22</td></tr><tr><td>\(\mathrm{Co^{+3}}\)</td><td>24</td></tr>"
    r"<tr><td>\(\mathrm{Fe^{+3}}\)</td><td>23</td></tr></table>",
    r"\(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{3+}}\) are isoelectronic",
    "n = 2",
    r"Complex is : \(\mathrm{[Co(en)_2NH_3Cl]Cl_2}\)",
    r"\(\Rightarrow \mathrm{Co^{3+}}\ 3d^6\ t_{2g}^{2,2,2}\ e_g^{0,0}\)"))

paper.save()
