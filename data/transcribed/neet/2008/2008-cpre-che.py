"""AIPMT 2008 Preliminary, Chemistry (Q51 - Q100 as printed), from Easy Biology Class's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-cpre-che")
q, img, at = paper.q, paper.img, paper.at

at(6)

q(51, "Chemical Bonding and Molecular Structure",
  p("Which one of the following arrangements does not give the correct picture of the trends indicated against it ?"),
  opts(r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) Bond dissociation energy",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) Electronegativity",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) Oxidizing power",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\) Electron gain enthalpy"),
  ["A"], None)

q(52, "Some Basic Concepts of Chemistry",
  p("If a gas expands at constant temperature, it indicates that :"),
  opts("kinetic energy of molecules remains the same", "number of the molecules of gas increases",
       "kinetic energy of molecules decreases", "pressure of the gas increases"),
  ["A"], None)

q(53, "Equilibrium",
  p(r"The dissociation equilibrium of a gas \(\mathrm{AB_2}\) can be represented as :",
    r"\(\mathrm{2AB_2(g) \rightleftharpoons 2AB(g) + B_2(g)}\)",
    r"The degree of dissociation is 'x' and is small compared to 1. The expression relating the degree of dissociation (x) with equilibrium constant \(K_p\) and total pressure P is -"),
  opts(r"\((2K_p/P)^{1/2}\)", r"\((K_p/P)\)", r"\((2K_p/P)\)", r"\((2K_p/P)^{1/3}\)"),
  ["D"],
  p(r"For x small, total moles \(\approx 2\), so \(p_{AB_2} \approx P\), \(p_{AB} = xP\), \(p_{B_2} = xP/2\).",
    r"\(K_p = \frac{(xP)^2 (xP/2)}{P^2} = \frac{x^3 P}{2}\), so \(x = (2K_p/P)^{1/3}\)."),
  note="Answer: the source prints (3), but (4) is correct: with 2 mol AB2 taking x small, Kp = x^3 P / 2, so x = (2Kp/P)^(1/3).")

q(54, "Chemical Kinetics",
  p(r"The bromination of acetone that occurs in acid solution is represented by this equation.",
    r"\(\mathrm{CH_3COCH_3(aq.) + Br_2(aq.) \longrightarrow CH_3COCH_2Br(aq.) + H^+(aq.) + Br^-(aq.)}\)",
    "These kinetic data were obtained from given reaction concentrations.",
    "<table><tr><th colspan=\"3\">Initial concentrations, (M)</th><th>Initial rate, disappearance of \\(\\mathrm{Br_2}\\), \\(\\mathrm{Ms^{-1}}\\)</th></tr>"
    r"<tr><th>\([\mathrm{CH_3COCH_3}]\)</th><th>\([\mathrm{Br_2}]\)</th><th>\([\mathrm{H^+}]\)</th><th></th></tr>"
    r"<tr><td>0.30</td><td>0.05</td><td>0.05</td><td>\(5.7 \times 10^{-5}\)</td></tr>"
    r"<tr><td>0.30</td><td>0.10</td><td>0.05</td><td>\(5.7 \times 10^{-5}\)</td></tr>"
    r"<tr><td>0.30</td><td>0.10</td><td>0.10</td><td>\(1.2 \times 10^{-4}\)</td></tr>"
    r"<tr><td>0.40</td><td>0.05</td><td>0.20</td><td>\(3.1 \times 10^{-4}\)</td></tr></table>",
    "Based on these data, the rate equation is :"),
  opts(r"Rate = \(k[\mathrm{CH_3COCH_3}][\mathrm{Br_2}][\mathrm{H^+}]^2\)",
       r"Rate = \(k[\mathrm{CH_3COCH_3}][\mathrm{Br_2}][\mathrm{H^+}]\)",
       r"Rate = \(k[\mathrm{CH_3COCH_3}][\mathrm{H^+}]\)",
       r"Rate = \(k[\mathrm{CH_3COCH_3}][\mathrm{Br_2}]\)"),
  ["C"], None)

q(55, "Equilibrium",
  p(r"If the concentration of \(\mathrm{OH^-}\) ions in the reaction",
    r"\(\mathrm{Fe(OH)_3(s) \rightleftharpoons Fe^{3+}(aq.) + 3OH^-(aq.)}\)",
    r"is decreased by \(\frac{1}{4}\) times, then equilibrium concentration of \(\mathrm{Fe^{3+}}\) will increase by -"),
  opts("64 times", "4 times", "8 times", "16 times"),
  ["A"],
  p(r"\(K_{sp} = [\mathrm{Fe^{3+}}][\mathrm{OH^-}]^3\) is constant, so if \([\mathrm{OH^-}]\) falls to \(\frac14\), \([\mathrm{Fe^{3+}}]\) rises by \(4^3 = 64\) times."))

at(7)

q(56, "Some Basic Concepts of Chemistry",
  p(r"What volume of oxygen gas (\(\mathrm{O_2}\)) measured at \(0^\circ\)C and 1 atm, is needed to burn completely one litre, of propane gas (\(\mathrm{C_3H_8}\)) measured under the same conditions ?"),
  opts("5 L", "10 L", "7 L", "6 L"),
  ["A"],
  p(r"\(\mathrm{C_3H_8 + 5O_2 \rightarrow 3CO_2 + 4H_2O}\): 1 L of propane needs 5 L of \(\mathrm{O_2}\)."))

q(57, "Equilibrium",
  p(r"Equal volumes of three acid solutions of pH 3, 4 and 5 are mixed in a vessel. What will be the \(\mathrm{H^+}\) ion concentration in the mixture ?"),
  opts(r"\(3.7 \times 10^{-3}\) M", r"\(1.11 \times 10^{-3}\) M", r"\(1.11 \times 10^{-4}\) M", r"\(3.7 \times 10^{-4}\) M"),
  ["D"],
  p(r"\([\mathrm{H^+}] = \frac{10^{-3} + 10^{-4} + 10^{-5}}{3} = \frac{1.11 \times 10^{-3}}{3} = 3.7 \times 10^{-4}\) M"))

q(58, "Aldehydes, Ketones and Carboxylic Acids",
  p("The relative reactivities of acyl compounds towards nucleophilic substitution are in the order of -"),
  opts("acid anhydride > amide > ester > acyl chloride", "acyl chloride > ester > acid anhydride > amide",
       "acyl chloride > acid anhydride > ester > amide", "ester > acyl chloride > amide > acid anhydride"),
  ["C"], None)

q(59, "Biomolecules",
  p("In DNA, the complementary bases are -"),
  opts("adenine and guanine, thymine and cytosine", "uracil and adenine, cytosine and guanine",
       "adenine and thymine, guanine and cytosine", "adenine and thymine, guanine and uracil"),
  ["C"], None)

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Base strength of -",
    r"(i) \(\mathrm{H_3C\overset{\ominus}{C}H_2}\)  (ii) \(\mathrm{H_2C=\overset{\ominus}{C}H}\) and (iii) \(\mathrm{H-C\equiv\overset{\ominus}{C}}\)",
    "is in the order of -"),
  opts("(i) > (iii) > (ii)", "(i) > (ii) > (iii)", "(ii) > (i) > (iii)", "(iii) > (ii) > (i)"),
  ["B"], None)

q(61, "Equilibrium",
  p("Equimolar solutions of the following were prepared in water separately. Which one of the solutions will record the highest pH ?"),
  opts(r"\(\mathrm{MgCl_2}\)", r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{SrCl_2}\)", r"\(\mathrm{BaCl_2}\)"),
  ["D"], None)

q(62, "Electrochemistry",
  p("The sequence of ionic mobility in aqueous solutions is -"),
  opts(r"\(\mathrm{Rb^+ > K^+ > Cs^+ > Na^+}\)", r"\(\mathrm{Na^+ > K^+ > Rb^+ > Cs^+}\)",
       r"\(\mathrm{K^+ > Na^+ > Rb^+ > Cs^+}\)", r"\(\mathrm{Cs^+ > Rb^+ > K^+ > Na^+}\)"),
  ["D"], None)

q(63, "Structure of Atom",
  p("If uncertainty in position and momentum are equal, then uncertainty in velocity is -"),
  opts(r"\(\frac{1}{m}\sqrt{\frac{h}{\pi}}\)", r"\(\sqrt{\frac{h}{\pi}}\)", r"\(\frac{1}{2m}\sqrt{\frac{h}{\pi}}\)", r"\(\sqrt{\frac{h}{2\pi}}\)"),
  ["C"],
  p(r"\(\Delta x \cdot \Delta p = \frac{h}{4\pi}\) with \(\Delta x = \Delta p\), so \(\Delta p = \sqrt{\frac{h}{4\pi}}\) and \(\Delta v = \frac{\Delta p}{m} = \frac{1}{2m}\sqrt{\frac{h}{\pi}}\)."))

q(64, "Organic Chemistry: Some Basic Principles and Techniques",
  p("How many stereoisomers does this molecule have ?",
    r"\(\mathrm{CH_3CH=CHCH_2CHBrCH_3}\)"),
  opts("8", "2", "4", "6"),
  ["C"],
  p("The double bond gives cis and trans forms (2) and the carbon bearing Br is a chiral centre (2): 2 x 2 = 4 stereoisomers."))

q(65, "Electrochemistry",
  p(r"On the basis of the following \(E^\circ\) values, the strongest oxidizing agent is :",
    r"\(\mathrm{[Fe(CN)_6]^{4-} \rightarrow [Fe(CN)_6]^{3-} + e^-}\), \(E^\circ = -0.35\) V",
    r"\(\mathrm{Fe^{2+} \rightarrow Fe^{3+} + e^-}\), \(E^\circ = -0.77\) V"),
  opts(r"\(\mathrm{Fe^{3+}}\)", r"\(\mathrm{[Fe(CN)_6]^{3-}}\)", r"\(\mathrm{[Fe(CN)_6]^{4-}}\)", r"\(\mathrm{Fe^{2+}}\)"),
  ["A"],
  p(r"The reduction potentials are \(+0.35\) V for \(\mathrm{[Fe(CN)_6]^{3-}}\) and \(+0.77\) V for \(\mathrm{Fe^{3+}}\); the higher one, \(\mathrm{Fe^{3+}}\), is the strongest oxidizing agent."),
  note="Answer: the source prints (2), but (1) is correct: Fe3+ has the higher reduction potential (+0.77 V against +0.35 V for [Fe(CN)6]3-), so it is the stronger oxidizing agent.")

q(66, "Classification of Elements and Periodicity in Properties",
  p(r"The correct order of decreasing second ionization enthalpy of Ti (22), V (23), Cr (24) and Mn (25) is -"),
  opts("Mn > Cr > Ti > V", "Ti > V > Cr > Mn", "Cr > Mn > V > Ti", "V > Mn > Cr > Ti"),
  ["C"], None)

q(67, "Hydrocarbons",
  p("Which one of the following is most reactive towards electrophilic attack ?"),
  opts(img(67, 7, (725, 900, 850, 985), "benzene ring bearing an OH group (phenol)"),
       img(67, 7, (899, 884, 970, 990), "benzene ring bearing a Cl atom (chlorobenzene)"),
       img(67, 7, (725, 985, 875, 1070), "benzene ring bearing a CH2OH group (benzyl alcohol)"),
       img(67, 7, (900, 985, 1035, 1075), "benzene ring bearing a NO2 group (nitrobenzene)")),
  ["A"], None)

q(68, "Chemical Bonding and Molecular Structure",
  p("Four diatomic species are listed below in different sequences. Which of these presents the correct order of their increasing bond order ?"),
  opts(r"\(\mathrm{C_2^{2-} \lt He_2^+ \lt NO \lt O_2^-}\)", r"\(\mathrm{He_2^+ \lt O_2^- \lt NO \lt C_2^{2-}}\)",
       r"\(\mathrm{O_2^- \lt NO \lt C_2^{2-} \lt He_2^+}\)", r"\(\mathrm{NO \lt C_2^{2-} \lt O_2^- \lt He_2^+}\)"),
  ["B"],
  p(r"Bond orders: \(\mathrm{He_2^+}\) 0.5, \(\mathrm{O_2^-}\) 1.5, NO 2.5, \(\mathrm{C_2^{2-}}\) 3."))

q(69, "Some Basic Concepts of Chemistry",
  p("How many moles of lead (II) chloride will be formed from a reaction between 6.5 g of PbO and 3.2 g of HCl ?"),
  opts("0.011", "0.029", "0.044", "0.333"),
  ["B"],
  p(r"\(\mathrm{PbO + 2HCl \rightarrow PbCl_2 + H_2O}\). Moles of PbO = 6.5/223 = 0.029; moles of HCl = 3.2/36.5 = 0.088, which would give 0.044 mol of \(\mathrm{PbCl_2}\); PbO is limiting, so 0.029 mol of \(\mathrm{PbCl_2}\) forms."))

at(8)

q(70, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The stability of carbanions in the following :",
    r"(i) \(\mathrm{R-C\equiv\overset{\ominus}{C}}\)  (ii) phenyl carbanion (a benzene ring carrying the negative charge with a lone pair)  (iii) \(\mathrm{R_2C=\overset{\ominus}{C}H}\)  (iv) \(\mathrm{R_3C-\overset{\ominus}{C}H_2}\)",
    "is in the order of :"),
  opts("(iv) > (ii) > (iii) > (i)", "(i) > (iii) > (ii) > (iv)", "(i) > (ii) > (iii) > (iv)", "(ii) > (iii) > (iv) > (i)"),
  ["C"], None)

q(71, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Acetophenone when reacted with a base, \(\mathrm{C_2H_5ONa}\), yields a stable compound which has the structure :"),
  opts(img(71, 8, (208, 545, 425, 645), "two C(CH3)(OH) carbons joined, each bearing a phenyl group"),
       img(71, 8, (208, 665, 430, 735), "two CH(OH) carbons joined, each bearing a phenyl group"),
       img(71, 8, (208, 735, 455, 800), "phenyl-C(CH3)=CH-C(=O)-phenyl"),
       img(71, 8, (208, 795, 445, 860), "phenyl-CH(CH3)-CH2-C(=O)-phenyl")),
  ["C"], None)

q(72, "Some Basic Concepts of Chemistry",
  p(r"Volume occupied by one molecule of water (density = 1 g cm<sup>-3</sup>) is :"),
  opts(r"\(3.0 \times 10^{-23}\) cm<sup>3</sup>", r"\(5.5 \times 10^{-23}\) cm<sup>3</sup>",
       r"\(9.0 \times 10^{-23}\) cm<sup>3</sup>", r"\(6.023 \times 10^{-23}\) cm<sup>3</sup>"),
  ["A"],
  p(r"Volume = \(\frac{18}{6.023 \times 10^{23}} = 3.0 \times 10^{-23}\) cm<sup>3</sup>"))

q(73, "Thermodynamics",
  p(r"Bond dissociation enthalpy of \(\mathrm{H_2}\), \(\mathrm{Cl_2}\) and HCl are 434, 242 and 431 kJ mol<sup>-1</sup> respectively. Enthalpy of formation of HCl is -"),
  opts(r"\(-93\) kJ mol<sup>-1</sup>", r"245 kJ mol<sup>-1</sup>", r"93 kJ mol<sup>-1</sup>", r"\(-245\) kJ mol<sup>-1</sup>"),
  ["A"],
  p(r"\(\mathrm{H_2 + Cl_2 \rightarrow 2HCl}\): \(\Delta H = (434 + 242) - 2(431) = -186\) kJ, so \(\Delta H_f(\mathrm{HCl}) = -93\) kJ mol<sup>-1</sup>."))

q(74, "Coordination Compounds",
  p("Which of the following complexes exhibits the highest paramagnetic behaviour ?",
    "Where gly = glycine, en = ethylenediamine and bpy = bipyridyl moieties",
    "(Atomic number Ti = 22, V = 23, Fe = 26, Co = 27)"),
  opts(r"\(\mathrm{[Co(OX)_2(OH)_2]^-}\)", r"\(\mathrm{[Ti(NH_3)_6]^{3+}}\)",
       r"\(\mathrm{[V(gly)_2(OH)_2(NH_3)_2]^+}\)", r"\(\mathrm{[Fe(en)(bpy)(NH_3)_2]^{2+}}\)"),
  ["A"], None)

q(75, "Biomolecules",
  p("Which one of the following statements is not true ?"),
  opts("Buna-S is a copolymer of butadiene and styrene", "Natural rubber is a 1, 4-polymer of isoprene",
       "In vulcanization, the formation of sulphur bridges between different chains make rubber harder and stronger",
       "Natural rubber has the trans-configuration at every double bond"),
  ["D"], None,
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(76, "Amines",
  p(r"In a reaction of aniline a coloured product (C) was obtained.",
    img(76, 8, (695, 530, 1040, 689), "aniline (A) treated with NaNO2/HCl gives (B), which reacts with N,N-dimethylaniline in the cold to give the coloured product (C)"),
    "The structure of (C) would be -"),
  opts(img(76, 8, (725, 715, 1050, 785), "phenyl-NH-NH-phenyl with an N(CH3)2 group on the second ring"),
       img(76, 8, (725, 785, 1020, 855), "phenyl-N=N-phenyl with an N(CH3)2 group on the second ring"),
       img(76, 8, (725, 855, 1020, 935), "phenyl-N=N-CH2-N(CH3)-phenyl"),
       img(76, 8, (725, 935, 935, 1030), "two methyl-substituted benzene rings joined by an N=N bond")),
  ["B"], None)

q(77, "Thermodynamics",
  p(r"For the gas phase reaction,",
    r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)",
    "Which of the following conditions are correct ?"),
  opts(r"\(\Delta H < 0\) and \(\Delta S < 0\)", r"\(\Delta H > 0\) and \(\Delta S < 0\)",
       r"\(\Delta H = 0\) and \(\Delta S < 0\)", r"\(\Delta H > 0\) and \(\Delta S > 0\)"),
  ["D"], None)

q(78, "Structure of Atom",
  p(r"The measurement of the electron position is associated with an uncertainty in momentum, which is equal to \(1 \times 10^{-18}\) g cm s<sup>-1</sup>. The uncertainty in electron velocity is :",
    r"(Mass of an electron is \(9 \times 10^{-28}\) g)"),
  opts(r"\(1 \times 10^5\) cm s<sup>-1</sup>", r"\(1 \times 10^{11}\) cm s<sup>-1</sup>",
       r"\(1 \times 10^9\) cm s<sup>-1</sup>", r"\(1 \times 10^6\) cm s<sup>-1</sup>"),
  ["C"],
  p(r"\(\Delta v = \frac{\Delta p}{m} = \frac{10^{-18}}{9 \times 10^{-28}} \approx 1 \times 10^9\) cm s<sup>-1</sup>"))

at(9)

q(79, "Chemical Bonding and Molecular Structure",
  p(r"The angular shape of ozone molecule (\(\mathrm{O_3}\)) consists of -"),
  opts(r"1 sigma and 1 pi bonds", r"2 sigma and 1 pi bonds", r"1 sigma and 2 pi bonds", r"2 sigma and 2 pi bonds"),
  ["B"], None)

q(80, "Chemical Bonding and Molecular Structure",
  p("Percentage of free space in a body centered cubic unit cell is -"),
  opts("34 %", "28 %", "30 %", "32 %"),
  ["D"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(81, "Equilibrium",
  p(r"The value of equilibrium constant of the reaction,",
    r"\(\mathrm{HI(g) \rightleftharpoons \frac{1}{2}H_2(g) + \frac{1}{2}I_2(g)}\) is 8.0.",
    r"The equilibrium constant of the reaction, \(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\) will be -"),
  opts("16", "1/8", "1/16", "1/64"),
  ["D"],
  p(r"For \(\mathrm{2HI \rightleftharpoons H_2 + I_2}\), \(K = 8^2 = 64\); the reverse reaction has \(K = 1/64\)."))

q(82, "Equilibrium",
  p(r"The value of \(K_{p_1}\) and \(K_{p_2}\) for the reactions",
    r"\(\mathrm{X \rightleftharpoons Y + Z}\)  ....(1) and",
    r"\(\mathrm{A \rightleftharpoons 2B}\)  ....(2)",
    r"are in ratio of 9 : 1. If degree of dissociation of X and A be equal, then total pressure at equilibrium (1) and (2) are in the ratio :"),
  opts("36 : 1", "1 : 1", "3 : 1", "1 : 9"),
  ["A"],
  p(r"\(K_{p_1} = \frac{\alpha^2 P_1}{1-\alpha^2}\), \(K_{p_2} = \frac{4\alpha^2 P_2}{1-\alpha^2}\), so \(\frac{K_{p_1}}{K_{p_2}} = \frac{P_1}{4P_2} = 9\) and \(P_1 : P_2 = 36 : 1\)."))

q(83, "Biomolecules",
  p("Which one of the following is an amine hormone ?"),
  opts("Insulin", "Progesterone", "Thyroxine", "Oxypurin"),
  ["C"], None)

q(84, "Electrochemistry",
  p("Kohlrausch's Law states that at :"),
  opts("infinite dilution, each ion makes definite contribution to conductance of an electrolyte whatever be the nature of the other ion of the electrolyte",
       "infinite dilution, each ion makes definite contribution to equivalent conductance of an electrolyte whatever be the nature of the other ion of the electrolyte",
       "finite dilution, each ion makes definite contribution to equivalent conductance of an electrolyte whatever be the nature of the other ion of electrolyte",
       "infinite dilution each ion makes definite contribution to equivalent conductance of an electrolyte depending on the nature of the other ion of electrolyte"),
  ["B"], None)

q(85, "Biomolecules",
  p("Green chemistry means such reactions which -"),
  opts("are related to the depletion of ozone layer", "study the reactions in plants",
       "produce colour during reactions", "reduce the use and production of hazardous chemicals"),
  ["D"], None,
  note="Syllabus: Chemistry in Everyday Life / Environmental Chemistry (not in the NEET 2026 syllabus)")

q(86, "Chemical Bonding and Molecular Structure",
  p("Which of the following statements is not correct ?"),
  opts("The number of carbon atoms in an unit cell of diamond is 4",
       "The number of Bravais lattices in which a crystal can be categorized is 14",
       "The fraction of the total volume occupied by the atoms in a primitive cell is 0.48",
       "Molecular solids are generally volatile"),
  ["C"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(87, "Haloalkanes and Haloarenes",
  p(r"In a \(\mathrm{S_N2}\) substitution reaction of the type",
    r"\(\mathrm{R{-}Br + Cl^- \xrightarrow{DMF} R{-}Cl + Br^-}\)",
    "Which one of the following has the highest relative rate ?"),
  opts(r"\(\mathrm{CH_3{-}C(CH_3)_2{-}CH_2Br}\)", r"\(\mathrm{CH_3CH_2Br}\)",
       r"\(\mathrm{CH_3{-}CH_2{-}CH_2Br}\)", r"\(\mathrm{CH_3{-}CH(CH_3){-}CH_2Br}\)"),
  ["B"], None)

q(88, "Chemical Bonding and Molecular Structure",
  p("The correct order of increasing bond angles in the following triatomic species is :"),
  opts(r"\(\mathrm{NO_2^+ \lt NO_2 \lt NO_2^-}\)", r"\(\mathrm{NO_2^+ \lt NO_2^- \lt NO_2}\)",
       r"\(\mathrm{NO_2^- \lt NO_2^+ \lt NO_2}\)", r"\(\mathrm{NO_2^- \lt NO_2 \lt NO_2^+}\)"),
  ["D"], None)

q(89, "Classification of Elements and Periodicity in Properties",
  p("With which one of the following elements silicon should be doped so as to give p-type of semiconductor?"),
  opts("Selenium", "Boron", "Germanium", "Arsenic"),
  ["B"], None,
  note="Syllabus: Solid State / semiconductors (not in the NEET 2026 syllabus)")

at(11)

q(90, "Hydrocarbons",
  p(r"\(\mathrm{H_3C{-}CH(CH_3){-}CH{=}CH_2 + HBr \rightarrow (X)}\)",
    "Here (X) (predominantly) is :"),
  opts(r"\(\mathrm{CH_3{-}CHBr{-}CH(CH_3){-}CH_3}\)", r"\(\mathrm{CH_3{-}CH(CH_3){-}CHBr{-}CH_3}\)",
       r"\(\mathrm{CH_3{-}CH(CH_3){-}CH_2{-}CH_2Br}\)", r"\(\mathrm{CH_3{-}CBr(CH_3){-}CH_2CH_3}\)"),
  ["D"], None)

q(91, "Some Basic Concepts of Chemistry",
  p("An organic compound contains carbon, hydrogen and oxygen. Its elemental analysis gave C, 38.71% and H, 9.67%. The empirical formula of the compound would be :"),
  opts(r"\(\mathrm{CHO}\)", r"\(\mathrm{CH_4O}\)", r"\(\mathrm{CH_3O}\)", r"\(\mathrm{CH_2O}\)"),
  ["C"],
  p(r"O = 51.62%. Mole ratio C : H : O = 3.23 : 9.67 : 3.23 = 1 : 3 : 1, so the empirical formula is \(\mathrm{CH_3O}\)."))

q(92, "Coordination Compounds",
  p(r"In which of the following co-ordination entities the magnitude of \(\Delta_O\) (CFSE in octahedral field) will be maximum?",
    "(Atomic number of Co = 27)"),
  opts(r"\(\mathrm{[Co(CN)_6]^{3-}}\)", r"\(\mathrm{[Co(C_2O_4)_3]^{3-}}\)", r"\(\mathrm{[Co(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)"),
  ["A"], None)

q(93, "Classification of Elements and Periodicity in Properties",
  p("The alkali metals form salt-like hydrides by the direct synthesis at elevated temperature. The thermal stability of these hydrides decreases in which of the following orders?"),
  opts("NaH > LiH > KH > RbH > CsH", "LiH > NaH > KH > RbH > CsH", "CsH > RbH > KH > NaH > LiH", "KH > NaH > LiH > CsH > RbH"),
  ["B"], None,
  note="Syllabus: s-Block Elements / Hydrogen and Its Compounds, closest chapter used")

q(94, "Thermodynamics",
  p("Which of the following are not state functions?",
    r"(I) \(q + w\)  (II) \(q\)  (III) \(w\)  (IV) \(H - TS\)"),
  opts("(I), (II) and (III)", "(II) and (III)", "(I) and (IV)", "(II), (III) and (IV)"),
  ["B"], None)

q(95, "Hydrocarbons",
  p("In the hydrocarbon,",
    r"\(\mathrm{\overset{6}{C}H_3{-}\overset{5}{C}H{=}\overset{4}{C}H{-}\overset{3}{C}H_2{-}\overset{2}{C}{\equiv}\overset{1}{C}H}\)",
    "The state of hybridization of carbons 1, 3 and 5 are in the following sequence :"),
  opts(r"\(sp, sp^2, sp^3\)", r"\(sp^3, sp^2, sp\)", r"\(sp^2, sp, sp^3\)", r"\(sp, sp^3, sp^2\)"),
  ["D"], None)

q(96, "Redox Reactions",
  p(r"Number of moles of \(\mathrm{MnO_4^-}\) required to oxidize one mole of ferrous oxalate completely in acidic medium will be :"),
  opts("7.5 mole", "0.2 mole", "0.6 mole", "0.4 mole"),
  ["C"],
  p(r"\(\mathrm{FeC_2O_4}\) loses 3 electrons per mole (\(\mathrm{Fe^{2+} \rightarrow Fe^{3+}}\): 1, \(\mathrm{C_2O_4^{2-} \rightarrow 2CO_2}\): 2); \(\mathrm{MnO_4^-}\) gains 5. Moles of \(\mathrm{MnO_4^-}\) = 3/5 = 0.6."),
  note="Answer: the source prints (4), but (3) is correct: ferrous oxalate gives 3 electrons per mole and MnO4- takes 5, so 3/5 = 0.6 mol.")

q(97, "Chemical Kinetics",
  p(r"The rate constants \(k_1\) and \(k_2\) for two different reactions are \(10^{16} \cdot e^{-2000/T}\) and \(10^{15} \cdot e^{-1000/T}\), respectively, the temperature at which \(k_1 = k_2\), is:"),
  opts("2000 K", "1000/2.303 K", "1000 K", "2000/2.303 K"),
  ["B"],
  p(r"\(10^{16} e^{-2000/T} = 10^{15} e^{-1000/T} \Rightarrow e^{1000/T} = 10 \Rightarrow \frac{1000}{T} = 2.303\), so \(T = \frac{1000}{2.303}\) K."))

q(98, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"A strong base can abstract an \(\alpha\)-hydrogen from:"),
  opts("ketone", "alkane", "alkene", "amine"),
  ["A"], None)

q(99, "Electrochemistry",
  p(r"Standard free energies of formation (in kJ/mol) at 298 K are \(-237.2\), \(-394.4\) and \(-8.2\) for \(\mathrm{H_2O(\ell)}\), \(\mathrm{CO_2(g)}\) and pentane(g) respectively. The value of \(E^\circ_{cell}\) for the pentane-oxygen fuel cell is:"),
  opts("1.0968 V", "0.0968 V", "1.968 V", "2.0968 V"),
  ["A"],
  p(r"\(\mathrm{C_5H_{12} + 8O_2 \rightarrow 5CO_2 + 6H_2O}\), n = 32.",
    r"\(\Delta G^\circ = 5(-394.4) + 6(-237.2) - (-8.2) = -3387\) kJ",
    r"\(E^\circ = \frac{3387 \times 10^3}{32 \times 96500} = 1.0968\) V"))

q(100, "Chemical Bonding and Molecular Structure",
  p(r"If 'a' stands for the edge length of the cubic systems : simple cubic, body centered cubic and face centered cubic, then the ratio of radii of the spheres in these systems will be respectively."),
  opts(r"\(\frac{1}{2}a : \frac{\sqrt{3}}{2}a : \frac{\sqrt{2}}{2}a\)", r"\(1a : \sqrt{3}a : \sqrt{2}a\)",
       r"\(\frac{1}{2}a : \frac{\sqrt{3}}{4}a : \frac{1}{2\sqrt{2}}a\)", r"\(\frac{1}{2}a : \sqrt{3}a : \frac{1}{\sqrt{2}}a\)"),
  ["C"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

paper.save()
