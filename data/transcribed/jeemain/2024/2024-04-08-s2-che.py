"""8 Apr 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-08-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(31, "The p-Block Elements",
  p(r"In qualitative test for identification of presence of phosphorous, the compound is heated with an oxidising agent. Which is further treated with nitric acid and ammonium molybdate respectively. The yellow coloured precipitate obtained is :"),
  opts(r"\(\mathrm{Na_3PO_4 \cdot 12MoO_3}\)", r"\(\mathrm{(NH_4)_3PO_4 \cdot 12(NH_4)_2MoO_4}\)",
       r"\(\mathrm{(NH_4)_3PO_4 \cdot 12MoO_3}\)", r"\(\mathrm{MoPO_4 \cdot 21NH_4NO_3}\)"),
  ["C"],
  p(r"\(\mathrm{PO_4^{3-}\ (or\ HPO_4^-) + (NH_4)_2MoO_4 \xrightarrow{H^+} (NH_4)_3PO_4 \cdot 12MoO_3 \downarrow}\)",
    "Canary yellow ppt. (Ammonium phospho molybdate)"))

q(32, "Chemical Kinetics",
  p(r"For a reaction \(\mathrm{A \xrightarrow{K_1} B \xrightarrow{K_2} C}\)",
    "If the rate of formation of B is set to be zero then the concentration of B is given by :"),
  opts(r"\(K_1K_2[A]\)", r"\((K_1 - K_2)[A]\)", r"\((K_1 + K_2)[A]\)", r"\((K_1/K_2)[A]\)"),
  ["D"],
  p("Rate of formation of B is",
    r"\(\dfrac{d[B]}{dt} = K_1[A] - K_2[B]\)",
    r"\(0 = K_1[A] - K_2[B]\)",
    r"\(\left(\dfrac{K_1}{K_2}\right)[A] = [B]\)"))

q(33, "Chemical Bonding and Molecular Structure",
  p(r"When \(\psi_A\) and \(\Psi_B\) are the wave functions of atomic orbitals, then \(\sigma^*\) is represented by :"),
  opts(r"\(\psi_A - 2\psi_B\)", r"\(\psi_A - \psi_B\)", r"\(\psi_A + 2\psi_B\)", r"\(\psi_A + \psi_B\)"),
  ["B"],
  p("Antibonding molecular orbitals are formed by destructive interference of wave functions.",
    r"(ABMO) \(\sigma^* = \psi_A - \psi_B\)"))

q(34, "Alcohols, Phenols and Ethers",
  p(r"Which one the following compounds will readily react with dilute NaOH?"),
  opts(r"\(\mathrm{C_6H_5CH_2OH}\)", r"\(\mathrm{C_2H_5OH}\)", r"\(\mathrm{(CH_3)_3COH}\)", r"\(\mathrm{C_6H_5OH}\)"),
  ["D"],
  p(img(34, 13, (185, 135, 500, 295), "Phenol reacts with NaOH to give sodium phenoxide and water; phenol is a stronger acid than H2O")))

at(13)

q(35, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The shape of carbocation is :"),
  opts("trigonal planar", "diagonal pyramidal", "tetrahedral", "diagonal"),
  ["A"],
  p(img(35, 13, (185, 405, 450, 545), "The methyl carbocation: a carbon with a positive charge bonded to three hydrogen atoms, trigonal planar")))

q(36, "Haloalkanes and Haloarenes",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> \(\mathrm{S_N2}\) reactions are 'stereospecific', indicating that they result in the formation only one stereo-isomers as the product.",
    r"<strong>Statement (II) :</strong> \(\mathrm{S_N1}\) reactions generally result in formation of product as racemic mixtures.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II is true", "Both Statement I and Statement II is false"),
  ["C"],
  p(r"\(\mathrm{S_N2}\) \(\rightarrow\) Inversion", r"\(\mathrm{S_N1}\) \(\rightarrow\) Racemisation"))

q(37, "Alcohols, Phenols and Ethers",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    img(37, 13, (190, 885, 832, 1405), "Table of List-I (Reactions) and List-II (Products). (A) aniline with (i) NaNO2 + HCl, (ii) H2O, warm; (B) phenol with Na2Cr2O7, H2SO4; (C) phenol with (i) CHCl3 + aq NaOH, (ii) H+; (D) phenol with (i) NaOH, (ii) CO2, (iii) H+. (I) salicylaldehyde (benzene ring with OH and CHO on adjacent carbons); (II) phenol; (III) salicylic acid (OH and COOH on adjacent carbons); (IV) p-benzoquinone"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(III), (B)-(II), (C)-(I), (D)-(IV)", "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(I), (B)-(IV), (C)-(II), (D)-(III)", "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)"),
  ["D"],
  p(img(37, 14, (185, 235, 570, 750), "Four reactions: aniline with NaNO2 + HCl then H2O, warm gives phenol; phenol with Na2Cr2O7/H2SO4 gives p-benzoquinone; phenol with CHCl3 + aq NaOH then H+ gives salicylaldehyde; phenol with NaOH, then CO2, then H+ gives salicylic acid")))

at(14)

q(38, "Practical Chemistry",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    '<table><tr><th colspan="2">List-I<br>(Test)</th><th colspan="2">List-II<br>(Identification)</th></tr>'
    '<tr><td>(A)</td><td>Bayer\'s test</td><td>(I)</td><td>Phenol</td></tr>'
    '<tr><td>(B)</td><td>Ceric ammonium nitrate test</td><td>(II)</td><td>Aldehyde</td></tr>'
    '<tr><td>(C)</td><td>Phthalein dye test</td><td>(III)</td><td>Alcoholic-OH group</td></tr>'
    '<tr><td>(D)</td><td>Schiff\'s test</td><td>(IV)</td><td>Unsaturation</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"),
  ["D"],
  p(r"(A) Bayer's test \(\rightarrow\) Unsaturation",
    r"(B) Ceric ammonium nitrate test \(\rightarrow\) Alcoholic-OH group",
    r"(C) Phthalein dye test \(\rightarrow\) Phenol",
    r"(D) Schiff's test \(\rightarrow\) Aldehyde"))

q(39, "The p-Block Elements",
  p("Identify the <strong>incorrect</strong> statements about group 15 elements :",
    "(A) Dinitrogen is a diatomic gas which acts like an inert gas at room temperature.",
    r"(B) The common oxidation states of these elements are &minus;3, +3 and +5.",
    r"(C) Nitrogen has unique ability to form \(p\pi\)&ndash;\(p\pi\) multiple bonds.",
    "(D) The stability of +5 oxidation states increases down the group.",
    "(E) Nitrogen shows a maximum covalency of 6.",
    "Choose the <strong>correct</strong> answer from the options given below."),
  opts("(A), (B), (D) only", "(A), (C), (E) only", "(B), (D), (E) only", "(D) and (E) only"),
  ["D"],
  p("(D) Due to inert pair effect lower oxidation state is more stable.",
    r"(E) Nitrogen belongs to 2<sup>nd</sup> period and cannot expand its octet."))

at(15)

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("IUPAC name of following hydrocarbon (X) is :",
    img(40, 15, (185, 240, 670, 316), "Hydrocarbon (X): the chain CH3-CH-CH2-CH2-CH-CH-CH2-CH3 with a CH3 branch on the second carbon, and a CH3 branch on each of the fifth and sixth carbons")),
  opts("2-Ethyl-3,6-dimethylheptane", "2-Ethyl-2,6-diethylheptane", "2,5,6-Trimethyloctane", "3,4,7-Trimethyloctane"),
  ["C"],
  p(img(40, 15, (190, 470, 665, 625), "The main chain numbered 1 to 8 from the left: CH3 groups on carbons 2, 5 and 6, giving 2,5,6-trimethyloctane")))

q(41, "Equilibrium",
  p(r"The equilibrium \(\mathrm{Cr_2O_7^{2-} \rightleftharpoons 2CrO_4^{2-}}\) is shifted to the right in :"),
  opts("an acidic medium", "a basic medium", "a weakly acidic medium", "a neutral medium"),
  ["B"],
  p(r"\(\mathrm{Cr_2O_7^{2-} \underset{H^+}{\overset{OH^-}{\rightleftharpoons}} 2CrO_4^{2-}}\)"))

q(42, "Equilibrium",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> A Buffer solution is the mixture of a salt and an acid or a base mixed in any particular quantities.",
    r"<strong>Statement (II) :</strong> Blood is naturally occurring buffer solution whose pH is maintained by \(\mathrm{H_2CO_3/HCO_3^{\ominus}}\) concentrations.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II is true",
       "Both Statement I and Statement II is false", "Statement I is true but Statement II is false"),
  ["A"],
  p(r"Buffer solution is a mixture of either weak acid / weak base and its respective conjugate.",
    r"Blood is a buffer solution of carbonic acid \(\mathrm{H_2CO_3}\) and bicarbonate \(\mathrm{HCO_3^-}\)",
    "Statement 1 is false but Statement II is true."))

q(43, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct sequence of acidic strength of the following aliphatic acids in their decreasing order is :",
    r"\(\mathrm{CH_3CH_2COOH,\ CH_3COOH,\ CH_3CH_2CH_2COOH,\ HCOOH}\)"),
  opts(r"\(\mathrm{HCOOH > CH_3COOH > CH_3CH_2COOH > CH_3CH_2CH_2COOH}\)",
       r"\(\mathrm{HCOOH > CH_3CH_2CH_2COOH > CH_3CH_2COOH > CH_3COOH}\)",
       r"\(\mathrm{CH_3CH_2CH_2COOH > CH_3CH_2COOH > CH_3COOH > HCOOH}\)",
       r"\(\mathrm{CH_3COOH > CH_3CH_2COOH > CH_3CH_2CH_2COOH > HCOOH}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3CH_2COOH,\ CH_3COOH,\ CH_3CH_2CH_2COOH,\ HCOOH}\)",
    "The correct order is :",
    r"\(\mathrm{HCOOH > CH_3COOH > CH_3CH_2COOH > CH_3CH_2CH_2COOH}\)"))

at(16)

q(44, "Amines",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> All the following compounds react with p-toluenesulfonyl chloride.",
    r"\(\mathrm{C_6H_5NH_2}\)&nbsp;&nbsp;&nbsp;\(\mathrm{(C_6H_5)_2NH}\)&nbsp;&nbsp;&nbsp;\(\mathrm{(C_6H_5)_3N}\)",
    r"<strong>Statement (II)</strong> : Their products in the above reaction are soluble in aqueous NaOH.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II is false", "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II is true"),
  ["A"],
  p(r"Hinsberg test given by 1&deg; amine only."))

q(45, "Electrochemistry",
  p(r"The emf of cell \(\mathrm{Tl \,|\, Tl^+ (0.001\,M) \,||\, Cu^{2+} (0.01\,M) \,|\, Cu}\) is 0.83 V at 298 K. It could be increased by :"),
  opts(r"increasing concentration of \(\mathrm{Tl^+}\) ions", r"increasing concentration of both \(\mathrm{Tl^+}\) and \(\mathrm{Cu^{2+}}\) ions",
       r"decreasing concentration of both \(\mathrm{Tl^+}\) and \(\mathrm{Cu^{2+}}\) ions", r"increasing concentration of \(\mathrm{Cu^{2+}}\) ions"),
  ["D"],
  p(r"Anodic Reaction: \(\mathrm{[Tl_{(s)} \rightarrow Tl^+_{(aq)} + e^-]\times 2}\)",
    r"Cathodic Reaction: \(\mathrm{Cu^{2+}_{(aq)} + 2e^- \rightarrow Cu_{(s)}}\)",
    r"Overall Redox Reaction: \(\mathrm{2Tl_{(s)} + Cu^{2+}_{(aq)} \rightarrow 2Tl^+_{(aq)} + Cu_{(s)}}\)",
    r"\(E_{cell} = E^o_{cell} - \dfrac{0.0591}{2}\log\dfrac{[\mathrm{Tl^+}]^2}{[\mathrm{Cu^{2+}}]}\)",
    r"\(E_{cell}\) increases by increasing concentration of \(\mathrm{[Cu^{2+}]}\) ions."))

q(46, "Classification of Elements and Periodicity in Properties",
  p("Identify the <strong>correct</strong> statements about p-block elements and their compounds.",
    "(A) Non metals have higher electronegativity than metals.",
    "(B) Non metals have lower ionisation enthalpy than metals.",
    "(C) Compounds formed between highly reactive nonmetals and highly reactive metals are generally ionic.",
    "(D) The non-metal oxides are generally basic in nature.",
    "(E) The metal oxides are generally acidic or neutral in nature.",
    "Choose the correct answer from the options given below :"),
  opts("(D) and (E) only", "(A) and (C) only", "(B) and (E) only", "(B) and (D) only"),
  ["B"],
  p("As electronegativity increases non-metallic nature increases.",
    "Along the period ionisation energy increases.",
    "High electronegativity difference results in ionic bond formation.",
    "Oxides of metals are generally basic and that of non-metals are acidic in nature."))

at(17)

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements :",
    "<strong>Statement (I) :</strong> Kjeldahl method is applicable to estimate nitrogen in pyridine.",
    "<strong>Statement (II) :</strong> The nitrogen present in pyridine can easily be converted into ammonium sulphate in Kjeldahl method.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("Both Statement I and Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II is true", "Statement I is true but Statement II is false"),
  ["A"],
  p("Nitrogen present in pyridine can not be estimated by Kjeldahl method as the nitrogen present in pyridine can not be easily converted into ammonium sulphate."))

q(48, "Electrochemistry",
  p("The reaction ;",
    r"\(\mathrm{\frac{1}{2}H_{2(g)} + AgCl_{(s)} \rightarrow H^+_{(aq)} + Cl^-_{(aq)} + Ag_{(s)}}\)",
    "occurs in which of the following galvanic cell :"),
  opts(r"\(\mathrm{Pt|H_{2(g)}|HCl_{(soln.)}|AgCl_{(s)}|Ag}\)", r"\(\mathrm{Pt|H_{2(g)}|HCl_{(soln.)}|AgNO_{3(aq)}|Ag}\)",
       r"\(\mathrm{Pt|H_{2(g)}|KCl_{(Soln.)}|AgCl_{(s)}|Ag}\)", r"\(\mathrm{Ag|AgCl_{(s)}|KCl_{(Soln.)}|AgNO_{3(aq.)}|Ag}\)"),
  ["C"],
  p("Anodic half cell", "Gas &ndash; gas ion electrode",
    r"\(\mathrm{\frac{1}{2}H_{2(g)} \rightarrow H^+_{(aq)} + e^-}\)",
    "Cathodic Reaction", "Metal-metal insoluble salt anion electrode",
    r"\(\mathrm{Ag^+_{(aq)} + e^- \rightarrow Ag_{(s)}}\)",
    r"\(\mathrm{AgCl_{(s)} \rightleftharpoons Ag^+_{(aq)} + Cl^-_{(aq)}}\)",
    r"\(\mathrm{AgCl_{(s)} + e^- \rightarrow Ag_{(s)} + Cl^-_{(aq)}}\)",
    "Overall redox reaction",
    r"\(\mathrm{\frac{1}{2}H_{2(g)} + AgCl_{(s)} \rightarrow H^+_{(aq)} + Cl^-_{(aq)} + Ag_{(s)}}\)",
    "Cell Representation",
    r"\(\mathrm{Pt|H_{2(g)}|KCl_{(sol)}|AgCl_{(s)}|Ag}\)"))

q(49, "The d- and f-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> Fusion of \(\mathrm{MnO_2}\) with KOH and an oxidising agent gives dark green \(\mathrm{K_2MnO_4}\).",
    "<strong>Statement (II) :</strong> Manganate ion on electrolytic oxidation in alkaline medium gives permanganate ion.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("Both Statement I and Statement II is true", "Both Statement I and Statement II is false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["A"],
  p(r"\(\mathrm{MnO_2 + 4KOH + O_2 \xrightarrow{fused} 2K_2MnO_4 + 2H_2O}\) (Dark green)",
    "Electrolytic oxidation in alkaline medium :",
    "<strong>At anode :</strong>",
    r"\(\mathrm{MnO_4^{2-} \rightarrow MnO_4^- + e^-}\)"))

at(18)

q(50, "Coordination Compounds",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    '<table><tr><th colspan="2">List-I<br>(Complex ion)</th><th colspan="2">List-II<br>(Spin only magnetic moment in B.M.)</th></tr>'
    r'<tr><td>(A)</td><td>\(\mathrm{[Cr(NH_3)_6]^{3+}}\)</td><td>(I)</td><td>4.90</td></tr>'
    r'<tr><td>(B)</td><td>\(\mathrm{[NiCl_4]^{2-}}\)</td><td>(II)</td><td>3.87</td></tr>'
    r'<tr><td>(C)</td><td>\(\mathrm{[CoF_6]^{3-}}\)</td><td>(III)</td><td>0.0</td></tr>'
    r'<tr><td>(D)</td><td>\(\mathrm{[Ni(CN)_4]^{2-}}\)</td><td>(IV)</td><td>2.83</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(I), (B)-(IV), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)",
       "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)", "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)"),
  ["C"],
  p(r"(A) \(\mathrm{[Cr(NH_3)_6]^{3+}}\): \(\mathrm{Cr^{3+}}\) : \(3d^3\), n = 3 (unpaired electrons), \(\mu \approx 3.87\) B.M. (II)",
    r"(B) \(\mathrm{[NiCl_4]^{2-}}\): \(\mathrm{Ni^{2+}}\) : \(3d^8\), n = 2, \(\mu \approx 2.83\) B.M. (IV)",
    r"(C) \(\mathrm{[CoF_6]^{3-}}\): \(\mathrm{Co^{3+}}\) : \(3d^6\), n = 4, \(\mu \approx 4.90\) B.M. (I)",
    r"(D) \(\mathrm{[Ni(CN)_4]^{2-}}\): \(\mathrm{Ni^{2+}}\) : \(3d^8\), n = 0, \(\mu = 0\) B.M. (III)"))

q(51, "Thermodynamics",
  p(r"\(\Delta_{vap}H^{\ominus}\) for water is +40.49 kJ mol<sup>&minus;1</sup> at 1 bar and 100&deg;C. Change in internal energy for this vapourisation under same condition is ______ kJ mol<sup>&minus;1</sup>. (Integer answer)",
    r"(Given R = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>)"),
  [], {"value": 37, "tolerance": 0},
  p(r"\(\mathrm{H_2O(\ell) \rightleftharpoons H_2O(g)}\)&nbsp;&nbsp;&nbsp;\(\Delta H^0_{vap} = 40.49\) kJ / mole",
    r"\(\Delta H^0_{vap} = \Delta U^0_{vap} + \Delta n_g RT\)",
    r"\(40.49 = \Delta U^0_{vap} + \dfrac{1 \times 8.3 \times 373.15}{1000}\)",
    r"\(\Delta U^0_{vap} = 40.49 - 3.0971 = 37.3929\)",
    r"\(\Delta U^0_{vap} \simeq 37\)"),
  key="Verified on review (Career Point's key: 38)",
  note="The source's working uses 40.79 kJ/mol instead of the 40.49 kJ/mol given in the question, which gives 38. With 40.49, ΔU = 40.49 - 3.097 = 37.39 ≈ 37; the solution is corrected to use the given value.")

at(19)

q(52, "Chemical Bonding and Molecular Structure",
  p(r"Number of molecules having bond order 2 from the following molecule is _______.",
    r"\(\mathrm{C_2,\ O_2,\ Be_2,\ Li_2,\ Ne_2,\ N_2,\ He_2}\)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{C_2}\) (12e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2, \sigma^*2s^2\) \([\pi 2p_x^2 = \pi 2p_y^2]\)",
    r"B.O. \(= \dfrac{8-4}{2} = 2\)",
    r"\(\mathrm{O_2}\) (16e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2, \sigma^*2s^2, \sigma 2p_z^2\) \([\pi 2p_x^2 = \pi 2p_y^2]\) \([\pi^* 2p_x^1 = \pi^* 2p_y^1]\)",
    r"B.O. \(= \dfrac{10-6}{2} = 2\)",
    r"\(\mathrm{Be_2}\) (8e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2, \sigma^*2s^2\)",
    r"B.O. \(= \dfrac{4-4}{2} = 0\)",
    r"\(\mathrm{Li_2}\) (6e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2\)",
    r"B.O. \(= \dfrac{4-2}{2} = 1\)",
    r"\(\mathrm{Ne_2}\) (20e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2, \sigma^*2s^2, \sigma 2p_z^2\) \([\pi 2p_x^2 = \pi 2p_y^2]\) \([\pi^* 2p_x^2 = \pi^* 2p_y^2]\) \(\sigma^* 2p_z^2\)",
    r"B.O. \(= \dfrac{10-10}{2} = 0\)",
    r"\(\mathrm{N_2}\) (14e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2, \sigma 2s^2, \sigma^*2s^2\) \([\pi 2p_x^2 = \pi 2p_y^2]\) \(\sigma 2p_z^2\)",
    r"B.O. \(= \dfrac{10-4}{2} = 6\)",
    r"\(\mathrm{He_2}\) (4e<sup>&minus;</sup>) : \(\sigma 1s^2, \sigma^*1s^2\)",
    r"B.O. \(= \dfrac{2-2}{2} = 0\)"),
  note="The solution prints the bond order of N2 as 6 (10-4)/2 = 6; the correct value is 3. This does not change the answer (2).")

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Total number of optically active compounds from the following is _______.",
    img(53, 19, (185, 1130, 625, 1262), "Six compounds. First: a Fischer projection with CH3 at the top, then H-C-OH, then H-C-OH, then CH3 at the bottom. Second: a zig-zag chain bearing three OH groups, two on adjacent upper carbons and one on a lower carbon. Third: CH3-CH2-CH2-CH2-OH. Fourth: CH3-CH2-CH(Cl)-CH3. Fifth: CH3-CH2-CH2-CH2-Cl. Sixth: (CH3)2CH-CH2-CH2-Cl")),
  [], {"value": 1, "tolerance": 0},
  p(img(53, 19, (185, 1315, 480, 1410), "2-Chlorobutane, CH3-CH2-CH(Cl)-CH3, the optically active compound")))

at(20)

q(54, "Biomolecules",
  p("The total number of carbon atoms present in tyrosine, an amino acid, is _______."),
  [], {"value": 9, "tolerance": 0},
  p("Tyrosine",
    img(54, 20, (190, 190, 490, 330), "Tyrosine: a benzene ring with an OH group at the para position from a CH2 group, which is joined to a CH carrying NH2 and a COOH group"),
    "Number of carbon atoms = 9"))

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Two moles of benzaldehyde and one mole of acetone under alkaline conditions using aqueous NaOH after heating gives x as the major product. The number of \(\pi\) bonds in the product x is :"),
  [], {"value": 9, "tolerance": 0},
  p(img(55, 20, (190, 515, 680, 720), "Two benzaldehyde molecules and acetone with NaOH/heat (aldol condensation) give dibenzalacetone, PhCH=CH-CO-CH=CHPh")))

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Total number of aromatic compounds among the following compounds is _______.",
    img(56, 20, (185, 790, 650, 910), "Six structures: a bicyclic compound with one benzene ring fused to a cyclohexene ring (dihydronaphthalene type); two cyclopentene rings joined through a shared double bond; a cyclopentadienyl cation (five-membered ring with two C=C and a positive charge); cyclooctatetraene (eight-membered ring with four C=C); pyridine (with the nitrogen lone pair shown); cycloheptatriene (seven-membered ring with three C=C and one CH2)")),
  [], {"value": 1, "tolerance": 0},
  p(img(56, 20, (190, 950, 270, 1050), "Pyridine, the aromatic compound, with the lone pair on nitrogen")))

q(57, "Solutions",
  p(r"Molality of an aqueous solution of urea is 4.44 m. Mole fraction of urea in solution is x &times; 10<sup>&minus;3</sup>. Value of x is _______. (integer answer)"),
  [], {"value": 74, "tolerance": 0},
  p("Molality of urea is 4.44 m, that means 4.44 moles of urea present in 1000 gm of water.",
    r"\(\therefore X_{urea} = \dfrac{4.44}{4.44 + \frac{1000}{18}} = 0.0740\)",
    r"OR \(74 \times 10^{-3}\)",
    r"x = 74"))

at(21)

q(58, "Coordination Compounds",
  p(r"Total number of unpaired electrons in the complex ion \(\mathrm{[Co(NH_3)_6]^{3+}}\) and \(\mathrm{[NiCl_4]^{2-}}\) is :"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{Co^{+3}}\) : \(3d^6\)&nbsp;&nbsp;\(t_{2g}^{2,2,2}\ e_g^{0,0}\)",
    r"Unpaired e<sup>&minus;</sup> = 0",
    r"\(\mathrm{Ni^{+2}}\) : \(3d^8\)&nbsp;&nbsp;\(e^{2,2}\ t_2^{2,1,1}\)",
    r"Unpaired e<sup>&minus;</sup> = 2"))

q(59, "Structure of Atom",
  p(r"Wavenumber for a radiation having 5800 &Aring; wavelength is x &times; 10 cm<sup>&minus;1</sup>. The value of x is _____."),
  [], {"value": 1724, "tolerance": 0},
  p(r"\(\bar{\nu}\) (wave no.) \(= \dfrac{1}{\lambda} = \dfrac{1}{5800 \times 10^{-8}\ \text{cm}} = 17241\)",
    r"OR \(1724 \times 10\ \text{cm}^{-1} \Rightarrow x = 1724\)"))

q(60, "Some Basic Concepts of Chemistry",
  p(r"A solution is prepared by adding 1 mole ethyl alcohol in 9 mole water. The mass percent of solute in the solution is _______ (Integer Answer) (Given : Molar mass in g mol<sup>&minus;1</sup> Ethyl alcohol : 46, water : 18)"),
  [], {"value": 22, "tolerance": 0},
  p(r"Mass percent of Alcohol \(= \dfrac{\text{Mass of ethyl alcohol}}{\text{Total mass of solution}} \times 100\)",
    r"\(= \dfrac{1 \times 46}{1 \times 46 + 9 \times 18} \times 100 = \dfrac{4600}{208}\)",
    r"= 22.11 Or 22"))

paper.save()
