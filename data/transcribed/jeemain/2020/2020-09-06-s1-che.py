"""6 Sep 2020 Shift 1, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Environmental Chemistry",
  p("The presence of soluble fluoride ion upto 1 ppm concentration in drinking water, is :"),
  opts("harmful to bones", "harmful to skin", "safe for teeth", "harmful for teeth"),
  ["C"],
  p(r"Soluble fluoride is often added to drinking water to make concentration upto 1 ppm because \(\mathrm{F^-}\) ions make the enamel on teeth much harder. But above 2 ppm cause brown mottling of teeth. Cause harmful effect on bones and teeth."))

q(2, "Equilibrium",
  p(r"Arrange the following solutions in the decreasing order of pOH :",
    r"(A) 0.01 M HCl", r"(B) 0.01 M NaOH", r"(C) 0.01 M \(\mathrm{CH_3COONa}\)", r"(D) 0.01 M NaCl"),
  opts(r"(B) \(\gt\) (C) \(\gt\) (D) \(\gt\) (A)", r"(A) \(\gt\) (C) \(\gt\) (D) \(\gt\) (B)",
       r"(B) \(\gt\) (D) \(\gt\) (C) \(\gt\) (A)", r"(A) \(\gt\) (D) \(\gt\) (C) \(\gt\) (B)"),
  ["D"],
  p(r"pH of 0.01 M HCl = 2", r"pH of 0.01 M NaOH = 12", r"pH of 0.01 M \(\mathrm{CH_3COONa}\) \(\gt\) 7", r"pH of 0.01 M NaCl = 7",
    r"So the order of pH : B \(\gt\) C \(\gt\) D \(\gt\) A"))

q(3, "Amines",
  p(r"The increasing order of \(\mathrm{pK_b}\) values of the following compounds is :",
    img(3, 3, (170, 965, 530, 1125), "four substituted N,N-dimethyl or N-methyl anilines: I is 4-methoxy-N,N-dimethylaniline (N(CH3)2 at the top and OCH3 at the bottom of the ring), II is N,N-dimethylaniline, III is 3-cyano-N-methylaniline (NHCH3 and CN on the ring), IV is 3-hydroxy-N-methylaniline (NHCH3 and OH on the ring)", level=215)),
  opts(r"II \(\lt\) I \(\lt\) III \(\lt\) IV", r"II \(\lt\) IV \(\lt\) III \(\lt\) I",
       r"I \(\lt\) II \(\lt\) IV \(\lt\) III", r"I \(\lt\) II \(\lt\) III \(\lt\) IV"),
  ["C"],
  p(r"\(\mathrm{pK_b} \propto \dfrac{1}{\text{Basic strength}\,(K_b)}\)",
    r"\(K_b \propto +I, +M\) effect (electron density)",
    r"\(K_b \propto \dfrac{1}{-I,\,-M\ \text{effect}}\)",
    r"\(K_b\): I \(\gt\) II \(\gt\) IV \(\gt\) III, so \(\mathrm{pK_b}\): I \(\lt\) II \(\lt\) IV \(\lt\) III",
    img(3, 4, (170, 143, 960, 310), "the four amines with their effects: I (N(CH3)2 and a para CH3 group, +I and hyperconjugation), II (no substituent), III (CN, strong -I) and IV (OH, weak -I)", level=215)),
  note="The question figure draws I with OCH3 and III and IV with NHCH3, while the solution figure draws all four as N(CH3)2 compounds (I with CH3, II plain, III with CN, IV with OH). The answer key is unaffected.")

at(4)

q(4, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following reactions :",
    img(4, 4, (170, 365, 530, 645), "'A' (C7H14) on ozonolysis gives 'B' and 'C'. 'B' with I2 + NaOH on heating gives a yellow precipitate, and with Ag2O on heating gives a silver mirror. 'C' with I2 + NaOH on heating gives no yellow precipitate; 'C' with LiAlH4 gives 'D', which with anhydrous ZnCl2 and concentrated HCl gives white turbidity within 5 minutes", level=215),
    "'A' is"),
  opts(img(4, 4, (200, 672, 322, 752), "skeleton formula: a double bond to a carbon that carries two ethyl groups (3-ethylpent-2-ene)", level=215),
       img(4, 4, (630, 676, 805, 740), "skeleton formula of a seven-carbon alkene: a chain with a double bond near the left end and a methyl branch on the double-bonded carbon", level=215),
       img(4, 4, (200, 750, 393, 817), "skeleton formula of a seven-carbon alkene: a methyl branch on the double-bonded carbon at the left and a long straight chain", level=215),
       img(4, 4, (630, 762, 930, 814), "skeleton formula of a straight-chain seven-carbon alkene with the double bond near the left end", level=215)),
  ["A"],
  p(img(4, 4, (170, 846, 700, 1115), "ozonolysis (O3, then Zn, H2O) of 3-methylpent-2-ene gives CH3CHO (B) and butan-2-one (C); B gives a positive iodoform test and a positive Tollens' test; C gives a negative iodoform test and a negative Tollens' test; LiAlH4 reduces C to the secondary alcohol butan-2-ol", level=215)))

q(5, "Hydrocarbons",
  p("Which of the following compounds shows geometrical isomerism ?"),
  opts("4-methylpent-1-ene", "2-methylpent-2-ene", "4-methylpent-2-ene", "2-methylpent-1-ene"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH(CH_3){-}CH{=}CH{-}CH_3}\)",
    "Can show G.I. because both doubly bonded carbon have two different groups."))

at(5)

q(6, "The d- and f-Block Elements",
  p("The set that contains atomic numbers of only transition elements, is :"),
  opts("37, 42, 50, 64", "21, 32, 53, 64", "21, 25, 42, 72", "9, 17, 34, 38"),
  ["C"],
  p(r"A transition element is defined as the one which has incompletely filled d orbitals in its ground state or in any one of the oxidation state.",
    r"Zn (z = 30), Cd (z = 48), Hg (z = 80) are not transition element."))

q(7, "Chemical Kinetics",
  p(r"Consider the following reactions",
    r"\(\mathrm{A \rightarrow P_1}\) ; \(\mathrm{B \rightarrow P_2}\) ; \(\mathrm{C \rightarrow P_3}\) ; \(\mathrm{D \rightarrow P_4}\),",
    "The order of the above reactions are a, b, c and d, respectively. The following graph is obtained when log[rate] vs. log[conc.] are plotted :",
    img(7, 5, (170, 415, 380, 580), "graph of log[rate] (vertical axis) against log[conc.] (horizontal axis) with four lines: the dashed lines for [D], [B] and [A] rise with decreasing steepness in that order, and the solid line for [C] is the least steep", level=215),
    "Among the following, the correct sequence for the order of the reactions is :"),
  opts(r"d \(\gt\) b \(\gt\) a \(\gt\) c", r"a \(\gt\) b \(\gt\) c \(\gt\) d", r"c \(\gt\) a \(\gt\) b \(\gt\) d", r"d \(\gt\) a \(\gt\) b \(\gt\) c"),
  ["A"],
  p(r"Rate = K[Conc]\(^{\text{order}}\)",
    r"log Rate = log K + order log[conc]",
    "so slope of graph is order of reaction.",
    "greater the slope greater is order of reaction",
    r"so order of reaction \(\Rightarrow\) “C \(\lt\) A \(\lt\) B \(\lt\) D”, i.e. d \(\gt\) b \(\gt\) a \(\gt\) c"),
  key="Verified on review (printed key: option 1)",
  note="The slope of log rate against log conc is the order; in the graph D is steepest, then B, then A, and C is flattest, so d > b > a > c, option (1). The printed solution's last line said A < B < C < D; it is corrected to C < A < B < D.")

q(8, "Equilibrium",
  p("For the reaction",
    r"\(\mathrm{Fe_2N(s) + \dfrac{3}{2}H_2(g) \rightleftharpoons 2Fe(s) + NH_3(g)}\)"),
  opts(r"\(K_c = K_p(RT)\)", r"\(K_c = K_p(RT)^{3/2}\)", r"\(K_c = K_p(RT)^{1/2}\)", r"\(K_c = K_p(RT)^{-1/2}\)"),
  ["C"],
  p(r"\(K_c = K_p(RT)^{\Delta n_g} = K_c = K_p(RT)^{1/2}\) as \(\Delta n_g = 1/2\)"),
  note="The solution prints Δn_g = 1/2 and the formula in an incorrectly written form; for this reaction Δn_g = 1 − 3/2 = −1/2, and K_c = K_p(RT)^{1/2} follows from K_p = K_c(RT)^{−1/2}. The answer (3) is correct.")

q(9, "Thermodynamics",
  p("The variation of equilibrium constant with temperature is given below :",
    r"Temperature &nbsp;&nbsp; Equilibrium Constant",
    r"\(T_1 = 25^\circ\text{C}\) &nbsp;&nbsp; \(K_1 = 10\)",
    r"\(T_2 = 100^\circ\text{C}\) &nbsp;&nbsp; \(K_2 = 100\)",
    r"The values of \(\Delta H^\circ\), \(\Delta G^\circ\) at \(T_1\) and \(\Delta G^\circ\) at \(T_2\) (in kJ mol\(^{-1}\)) respectively, are close to",
    r"[use R = 8.314 J K\(^{-1}\) mol\(^{-1}\)]"),
  opts(r"0.64, \(-7.14\) and \(-5.71\)", r"28.4, \(-5.71\) and \(-14.29\)", r"28.4, \(-7.14\) and \(-5.71\)", r"0.64, \(-5.71\) and \(-14.29\)"),
  ["B"],
  p(r"\(T_1 = 323\) K, \(T_2 = 373\) K, \(k_1 = 10\), \(k_2 = 100\)",
    r"\[\log\left(\frac{k_2}{k_1}\right) = \frac{\Delta H}{2.303R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\]",
    r"\[\log\left(\frac{100}{10}\right) = \frac{\Delta H}{2.303 \times 8.314}\left[\frac{1}{298} - \frac{1}{373}\right]\]",
    r"\[\log 10 = \frac{\Delta H}{2.303 \times 8.314}\left[\frac{75}{298 \times 373}\right]\]",
    r"\[\Delta H = \frac{2.303 \times 8.314 \times 298 \times 373}{75} = 28.4\ \text{kJ}\]",
    r"At \(T_1 = 25^\circ\text{C} = 298\) K, \(K_1 = 10\)",
    r"\(\Delta G = -2.303\,RT_1 \log K_1\)",
    r"\(= -2.303 \times 8.314 \times 298 \times \log(10)\)",
    r"\(= -2.303 \times 8.314 \times 298 \times 1\)",
    r"\(= -5.7\) kJ",
    r"At \(T_2 = 100^\circ\text{C} = 373\) K, \(K_2 = 100\)",
    r"\(\Delta G = -2.303\,RT_2 \log K_2\)",
    r"\(= -2.303 \times 8.314 \times 373 \times \log(10)^2\)",
    r"\(= -2.303 \times 2 \times 8.314 \times 373 \times 1\)",
    r"\(= -14283.7\) J",
    r"\(= -14.29\) kJ"),
  note="The solution writes T_1 = 323 K in its first line, but then uses 298 K (25 °C) throughout, which is correct.")

at(6)

q(10, "Hydrocarbons",
  p("The major product of the following reaction is :",
    img(10, 6, (170, 665, 315, 795), "a six-membered ring with CH3 on the top carbon, a double bond between the top-left and left carbons, another between the lower carbons, and NO2 on the bottom carbon, reacting with 2HBr", level=215)),
  opts(img(10, 6, (200, 797, 322, 922), "cyclohexane ring with CH3 at the top, Br on the upper right carbon, Br on the lower left carbon and NO2 at the bottom", level=215),
       img(10, 6, (415, 798, 525, 930), "cyclohexane ring with CH3 at the top, Br on the upper right carbon, and Br and NO2 both on the bottom carbon", level=215),
       img(10, 6, (630, 798, 748, 930), "cyclohexane ring with CH3 and Br both on the top carbon, Br on the lower left carbon and NO2 at the bottom", level=215),
       img(10, 6, (848, 798, 945, 930), "cyclohexane ring with CH3 and Br on the top carbon, and Br and NO2 both on the bottom carbon", level=215)),
  ["C"],
  p(img(10, 6, (170, 970, 600, 1350), "first HBr: H+ adds to the ring double bond next to the CH3-bearing carbon, giving a tertiary carbocation, and Br- adds there (CH3 and Br on the same carbon); second HBr: H+ adds to the other ring double bond, giving a second carbocation, and Br- adds to give the final dibromide", level=215)))

at(7)

q(11, "Haloalkanes and Haloarenes",
  p("The major products of the following reaction are :",
    r"\(\mathrm{CH_3{-}CH(CH_3){-}CH(OSO_2CH_3){-}CH_3}\) &nbsp; (i) \(\mathrm{KO^tBu}\)/\(\Delta\), (ii) \(\mathrm{O_3/H_2O_2}\)"),
  opts(r"\(\mathrm{(CH_3)_2C{=}O + CH_3CHO}\)", r"\(\mathrm{(CH_3)_2CH{-}CHO + HCHO}\)",
       r"\(\mathrm{(CH_3)_2C{=}O + CH_3COOH}\)", r"\(\mathrm{(CH_3)_2CH{-}COOH + HCOOH}\)"),
  ["D"],
  p(r"Due to bulky base at high temperature first reaction is \(\mathrm{E_2}\) and produce Hoffman alkene which further show oxidative ozonolysis.",
    r"\(\mathrm{CH_3{-}CH(CH_3){-}CH(OSO_2{-}CH_3){-}CH_3 \xrightarrow{t\text{-BuO}^-/\Delta} CH_3{-}CH(CH_3){-}CH{=}CH_2 \xrightarrow{O_3/H_2O_2} CH_3{-}CH(CH_3){-}COOH + HCOOH}\)",
    "Given in option (C). So answer goes to 3"),
  note="The solution ends with \"Given in option (C). So answer goes to 3\", but the product it derives, (CH3)2CHCOOH + HCOOH, is option (4), which is also the printed answer.")

q(12, "Surface Chemistry",
  p("Kraft temperature is the temperature :"),
  opts("above which the aqueous solution of detergents starts boiling.",
       "below which the aqueous solution of detergents starts freezing.",
       "above which the formation of micelles takes place.",
       "below which the formation of micelles takes place."),
  ["C"],
  p(r"(i) Micelles formation take place only above a particular temperature called as kraft temperature (\(T_k\))",
    "(ii) Concentration above which micelle formation become appreciable is critical micells concentration."))

q(13, "The d- and f-Block Elements",
  p(r"The lanthanoid that does NOT show +4 oxidation state is :"),
  opts("Ce", "Tb", "Dy", "Eu"),
  ["D"],
  p(r"Eu (z = 63) = \(\mathrm{4f^7 6s^2}\)",
    r"Dy (z = 66) = \(\mathrm{4f^{10} 6s^2}\)",
    r"Tb (z = 65) = \(\mathrm{4f^9 6s^2}\)",
    r"Ce (z = 58) = \(\mathrm{4f^1 5d^1 6s^2}\)",
    "Dy, Tb and Ce show +4 oxidation state while Eu do not show +4 oxidation state."),
  note="The source prints the first configuration as Cu (z = 63), which is a typo for Eu (corrected here), and writes Ce as 4F^15d^16s^2 where 4f^1 5d^1 6s^2 is meant.")

q(14, "Polymers",
  p("Consider the Assertion and Reason given below.",
    "<strong>Assertion (A) :</strong> Ethene polymerized in the presence of Ziegler Natta Catalyst at high temperature and pressure is used to make buckets and dustbins.",
    "<strong>Reason (R) :</strong> High density polymers are closely packed and are chemically inert. Choose the correct answer from the following :"),
  opts("Both (A) and (R) are correct but (R) is not the correct explanation of (A).",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "(A) is correct but (R) is wrong.",
       "(A) and (R) both are wrong."),
  ["B"],
  p("Based on NCERT-XII-II, Page. No 430 (Polymer)",
    "High density polythene: It is formed when addition polymerisation of ethene takes place in a hydrocarbon solvent in the presence of a catalyst such as triethylaluminium and titanium tetrachloride (Ziegler-Natta catalyst) at a temperature of 333 K to 343 K and under a pressure of 6-7 atmospheres. High density polythene (HDP) thus produced, consists of linear molecules and has a high density due to close packing. It is also chemically inert and more tougher and harder. It is used for manufacturing buckets, dustbins, bottles, pipes, etc."))

at(8)

q(15, "Coordination Compounds",
  p(r"The species that has a spin-only magnetic moment of 5.9 BM, is :",
    r"(\(T_d\) = tetrahedral)"),
  opts(r"\(\mathrm{Ni(CO)_4}\) (\(T_d\))", r"\(\mathrm{[Ni(CN)_4]^{2-}}\) (square planar)",
       r"\(\mathrm{[NiCl_4]^{2-}}\) (\(T_d\))", r"\(\mathrm{[MnBr_4]^{2-}}\) (\(T_d\))"),
  ["D"],
  p(r"(1) \(\mathrm{Ni(CO)_4}\) &nbsp; \(3d^{10}\) &nbsp; 0 unpaired electrons",
    r"(2) \(\mathrm{[Ni(CN)_4]^{2-}}\) &nbsp; \(3d^{8}\) &nbsp; 0",
    r"(3) \(\mathrm{[NiCl_4]^{2-}}\) &nbsp; \(3d^{8}\) &nbsp; 2",
    r"(4) \(\mathrm{[MnBr_4]^{2-}}\) &nbsp; \(3d^{5}\) &nbsp; 5"))

q(16, "Solutions",
  p(r"A solution of two components containing \(n_1\) moles of the \(1^{\text{st}}\) component and \(n_2\) moles of the \(2^{\text{nd}}\) component is prepared. \(M_1\) and \(M_2\) are the molecular weights of component 1 and 2 respectively. If d is the density of the solution in g ml\(^{-1}\), \(C_2\) is the molarity and \(x_2\) is the mole fraction of the \(2^{\text{nd}}\) component, then \(C_2\) can be expressed as :"),
  opts(r"\(C_2 = \dfrac{d\,x_1}{M_2 + x_2(M_2 - M_1)}\)", r"\(C_2 = \dfrac{1000\,x_2}{M_1 + x_2(M_2 - M_1)}\)",
       r"\(C_2 = \dfrac{1000\,d\,x_2}{M_1 + x_2(M_2 - M_1)}\)", r"\(C_2 = \dfrac{d\,x_2}{M_2 + x_2(M_2 - M_1)}\)"),
  ["C"],
  p(r"\[C_2 = \frac{1000\,d\,x_2}{M_1 + x_2(M_2 - M_1)}\]"))

q(17, "The s-Block Elements",
  p(r"Among the sulphates of alkaline earth metals, the solubilities of \(\mathrm{BeSO_4}\) and \(\mathrm{MgSO_4}\) in water, respectively, are :"),
  opts("poor and poor", "poor and high", "high and poor", "high and high"),
  ["D"],
  p(r"\(\mathrm{BeSO_4}\), \(\mathrm{MgSO_4}\), \(\mathrm{CaSO_4}\), \(\mathrm{SrSO_4}\), \(\mathrm{BaSO_4}\): on moving down the group, solubility decreases.",
    r"So, \(\mathrm{BeSO_4}\) and \(\mathrm{MgSO_4}\) have high solubility in water."))

q(18, "The p-Block Elements",
  p("The correct statement with respect to dinitrogen is :"),
  opts("liquid dinitrogen is not used in cryosurgery.",
       r"\(\mathrm{N_2}\) is paramagnetic in nature.",
       r"it can combine with dioxygen at \(25^\circ\text{C}\).",
       "it can be used as an inert diluent for reactive chemicals."),
  ["D"],
  p("(1) liquid dinitrogen is used in cryosurgery.",
    r"(2) \(\mathrm{N_2}\) is diamagnetic in nature.",
    r"(3) it can not combine with dioxygen at \(25^\circ\text{C}\).",
    "(4) is correct"))

at(9)

q(19, "Hydrocarbons",
  p("The major product obtained from the following reaction is :",
    img(19, 9, (170, 280, 560, 330), "4-nitrophenyl-C triple bond C-4-methoxyphenyl, O2N on the left ring and OCH3 on the right ring, treated with Hg2+/H+ and H2O", level=215)),
  opts(img(19, 9, (200, 345, 435, 450), "ketone: 4-nitrophenyl-CH2-C(=O)... drawn with the C=O next to the 4-nitrophenyl ring and CH2 joined to the 4-methoxyphenyl ring (OCH3)", level=215),
       img(19, 9, (632, 338, 865, 450), "ketone with 4-nitrophenyl and 4-hydroxyphenyl (OH) rings, C=O next to the nitrophenyl ring", level=215),
       img(19, 9, (200, 452, 485, 578), "ketone: 4-nitrophenyl-CH2-C(=O)-4-methoxyphenyl (OCH3), the CH2 next to the nitrophenyl ring and C=O next to the methoxyphenyl ring", level=215),
       img(19, 9, (632, 462, 875, 578), "ketone with 4-nitrophenyl-CH2 and C(=O)-4-hydroxyphenyl (OH) rings", level=215)),
  ["C"],
  p(img(19, 9, (170, 610, 740, 950), "hydration of the alkyne (Hg2+, H2O) gives the enol O2N-C6H4-CH=C(OH)-C6H4-OCH3, which tautomerises to the ketone O2N-C6H4-CH2-C(=O)-C6H4-OCH3 (final product)", level=215)))

q(20, "The d- and f-Block Elements",
  p("The INCORRECT statement is :"),
  opts("bronze is an alloy of copper and tin.", "brass is an alloy of copper and nickel.",
       "cast iron is used to manufacture wrought iron.", "german silver is an alloy of zinc, copper and nickel."),
  ["B"],
  p(r"Bronze: Cu (75 – 90%) + Sn (10, 25%)",
    "Brass: Cu (60 – 80%) + Zn (20 – 40%)",
    "German Silver: Cu (50 – 62%) + Zn (17 – 19%) + Ni (21 – 30%)",
    "Cast iron is used to manufacture wrought iron."))

at(10)

q(21, "Coordination Compounds",
  p(r"The elevation of boiling point of 0.10 m aqueous \(\mathrm{CrCl_3{\cdot}xNH_3}\) solution is two times that of 0.05 m aqueous \(\mathrm{CaCl_2}\) solution. The value of x is …………..",
    r"[Assume 100% ionisation of the complex and \(\mathrm{CaCl_2}\), coordination number of Cr as 6, and that all \(\mathrm{NH_3}\) molecules are present inside the coordination sphere]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"0.05 m aqueous \(\mathrm{CaCl_2}\) solution = 0.15 molal solution of non electrolyte",
    "Since the elevation in boiling point is double so the molality of given solution of complex = 0.3 m",
    r"Hence the complex must be producing three ions in the solution, so its formula = \(\mathrm{[Cr(NH_3)_5Cl]Cl_2}\)",
    "so x = 5"))

q(22, "Chemical Bonding and Molecular Structure",
  p(r"The number of Cl=O bonds in perchloric acid is, “………….”"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Perchloric acid \(\Rightarrow\) \(\mathrm{HClO_4}\)",
    r"Structure: H–O–Cl with three oxygen atoms double bonded to Cl (O=Cl(=O)(=O)–OH).",
    "Total Cl=O bonds = 3"))

q(23, "Electrochemistry",
  p(r"Potassium chlorate is prepared by the electrolysis of KCl in basic solution",
    r"\(\mathrm{6OH^- + Cl^- \rightarrow ClO_3^- + 3H_2O + 6e^-}\)",
    r"If only 60% of the current is utilized in the reaction, the time (rounded to the nearest hour) required to produce 10 g of \(\mathrm{KClO_3}\) using a current of 2 A is …………….",
    r"(Given : F = 96,500 C mol\(^{-1}\); molar mass of \(\mathrm{KClO_3}\) = 122 g mol\(^{-1}\))"),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\[\left\{\frac{2 \times t \times 60 \times 60}{96500}\right\} \times 0.60 \times \frac{122}{6} = 10\]",
    "So t = 10.98 hours"))

at(11)

q(24, "States of Matter",
  p(r"A spherical balloon of radius 3 cm containing helium gas has a pressure of \(48 \times 10^{-3}\) bar. At the same temperature, the pressure, of a spherical balloon of radius 12 cm containing the same amount of gas will be ………….. \(\times 10^{-6}\) bar."),
  [],
  {"value": 750, "tolerance": 0},
  p("if volume of 3 cm balloon is = V",
    "then volume of 12 cm radius balloon = 64V",
    r"So pressure will become 1/64 times = \(\frac{1}{64} \times 48 \times 10^{-3}\) bar = \(750 \times 10^{-3}\) bar"),
  note="The solution prints the result as 750 × 10^-3 bar, which is a typo: 48 × 10^-3 / 64 = 0.75 × 10^-3 bar = 750 × 10^-6 bar. The answer 750 (in units of 10^-6 bar) is correct.")

q(25, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In an estimation of bromine by Carius method, 1.6 g of an organic compound gave 1.88 g of AgBr. The mass percentage of bromine in the compound is ………….",
    r"(Atomic mass, Ag = 108, Br = 80 g mol\(^{-1}\))"),
  [],
  {"value": 50, "tolerance": 0},
  p("if molar mass of compound is M",
    r"\(1.6/M = 1.88/188 = 0.01\)",
    "so m = 160 gram/mole",
    r"Now % of bromine = \(80/160 \times 100\,\% = 50\%\)"))

paper.save()
