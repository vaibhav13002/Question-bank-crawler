"""29 Jan 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Classification of Elements and Periodicity in Properties",
  p("The type of oxide formed by the element among Li, Na, Be, Mg, B and Al that has the least atomic radius is :"),
  opts(r"\(\mathrm{A_2O_3}\)", "AO", r"\(\mathrm{AO_2}\)", r"\(\mathrm{A_2O}\)"),
  ["A"],
  p(r"Smallest is B, which will form \(\mathrm{B_2O_3}\)"))

q(52, "The p-Block Elements",
  p("First ionisation enthalpy values of first four group 15 elements are given below. Choose the correct value of the element that is a main component of apatite family :"),
  opts(r"1402 kJ mol<sup>–1</sup>", r"1012 kJ mol<sup>–1</sup>", r"834 kJ mol<sup>–1</sup>", r"947 kJ mol<sup>–1</sup>"),
  ["B"],
  p("Element is P phosphorous"))

q(53, "Electrochemistry",
  p("Match List - I with List - II.",
    r"<table><tr><th colspan='2'>List - I<br>(Applications)</th><th colspan='2'>List – II<br>(Batteries / Cell)</th></tr>"
    r"<tr><td>(A)</td><td>Transistors</td><td>(I)</td><td>Anode - Zn/Hg; Cathode - HgO + C</td></tr>"
    r"<tr><td>(B)</td><td>Hearing aids</td><td>(II)</td><td>Hydrogen fuel cell</td></tr>"
    r"<tr><td>(C)</td><td>Invertors</td><td>(III)</td><td>Anode - Zn; Cathode - Carbon</td></tr>"
    r"<tr><td>(D)</td><td>Apollo space ship</td><td>(IV)</td><td>Anode - Pb; Cathode - Pb | \(\mathrm{PbO_2}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A) – (III), (B) – (I), (C) – (IV) ; (D) – (II)", "(A) – (IV), (B) – (III), (C) – (II) ; (D) – (I)",
       "(A) – (III), (B) – (II), (C) – (IV) ; (D) – (I)", "(A) – (II), (B) – (III), (C) – (IV) ; (D) – (I)"),
  ["A"],
  None)

q(54, "Structure of Atom",
  p("Given below are two statements:",
    r"<strong>Statement (I) :</strong> It is impossible to specify simultaneously with arbitrary precision, both the linear momentum and the position of a particle.",
    r"<strong>Statement (II) :</strong> If the uncertainty in the measurement of position and uncertainty in measurement of momentum are equal for an electron, then the uncertainty in the measurement of velocity is \(\ge \sqrt{\frac{h}{\pi}} \times \frac{1}{2m}\).",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Both statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["C"],
  p(r"\(\Delta P\,\Delta x \ge \frac{h}{4\pi}\)",
    r"also \(\Delta P = \Delta x\)",
    r"\((\Delta P)^2 \ge \frac{h}{4\pi}\)",
    r"\((m\Delta v)^2 \ge \frac{h}{4\pi}\)",
    r"\(\Delta v \ge \sqrt{\frac{h}{\pi}} \times \frac{1}{2m}\)"))

at(4)

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    r"<strong>Statement (I) :</strong> In partition chromatography, stationary phase is thin film of liquid present in the inert support.",
    r"<strong>Statement (II) :</strong> In paper chromatography, the material of paper acts as a stationary phase.",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Both statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["D"],
  p("Conceptual (Refer lab manual)"))

q(56, "Electrochemistry",
  p(r"\(\mathrm{O_2}\) gas will be evolved as a product of electrolysis of:",
    r"(A) an aqueous solution of \(\mathrm{AgNO_3}\) using silver electrodes.",
    r"(B) an aqueous solution of \(\mathrm{AgNO_3}\) using platinum electrodes.",
    r"(C) a dilute solution of \(\mathrm{H_2SO_4}\) using platinum electrodes.",
    r"(D) a high concentration solution of \(\mathrm{H_2SO_4}\) using platinum electrodes.",
    "Choose the correct answer from the options given below."),
  opts("(A) and (C) only", "(A) and (D) only", "(B) and (C) only", "(B) and (D) only"),
  ["C"],
  p(r"aq. \(\mathrm{AgNO_3}\) solution using Pt electrodes",
    r"\(\mathrm{AgNO_3 \longrightarrow Ag^+ + NO_3^-}\)",
    r"\(\mathrm{H_2O \rightleftharpoons H^+ + OH^-}\)",
    r"At cathode: \(\mathrm{Ag^+ + e^- \rightarrow Ag}\); At anode: \(\mathrm{2OH^- \rightarrow O_2 + 2H^+ + 4e^-}\)",
    r"aq. dil \(\mathrm{H_2SO_4}\) using Pt electrodes",
    r"\(\mathrm{H_2SO_4 \rightarrow 2H^+ + SO_4^{2-}}\)",
    r"\(\mathrm{H_2O \rightleftharpoons H^+ + OH^-}\)",
    r"At cathode: \(\mathrm{2H^+ + 2e^- \rightarrow H_2}\); At anode: \(\mathrm{2OH^- \rightarrow 2H^+ + O_2 + 4e^-}\)"))

q(57, "Haloalkanes and Haloarenes",
  p("Which among the following halides will generates the most stable carbocation in the nucleophilic substitution reaction"),
  opts(img(57, 4, (198, 918, 302, 988), "allyl bromide CH2=CH-CH2-Br"),
       img(57, 4, (415, 912, 548, 992), "benzyl bromide"),
       img(57, 4, (630, 918, 742, 995), "3-bromocyclohexene"),
       img(57, 4, (845, 908, 975, 1002), "triphenylmethyl bromide Ph3C-Br")),
  ["D"],
  p(r"\(\mathrm{Ph_3C^+}\) (Ph–C<sup>⊕</sup>(Ph)–Ph) is more stable carbocation."))

q(58, "Thermodynamics",
  p("If",
    r"C(diamond) \(\rightarrow\) C(graphite) + X kJ mol<sup>–1</sup>",
    r"C(diamond) + \(\mathrm{O_2(g) \rightarrow CO_2(g)}\) + Y kJ mol<sup>–1</sup>",
    r"C(graphite) + \(\mathrm{O_2(g) \rightarrow CO_2(g)}\) + Z kJ mol<sup>–1</sup>",
    "at constant temperature. Then"),
  opts("X = – Y + Z", "X = Y – Z", "X = Y + Z", "– X = Y + Z"),
  ["B"],
  p(r"\(\Delta H_a = -X\) ; \(\Delta H_b = -Y\) ; \(\Delta H_c = -Z\)",
    "(a) = (b) – (c)",
    "X = Y – Z"))

at(5)

q(59, "Chemical Kinetics",
  p("Drug X becomes ineffective after 50% decomposition. The original concentration of drug in a bottle was 16 mg/mL which becomes 4 mg/mL in 12 months. The expiry time of the drug in months is __________. Assume that the decomposition of the drug follows first order kinetics."),
  opts("6", "3", "2", "12"),
  ["A"],
  p(r"\(t_{75\%} = 2 \times t_{1/2}\) or \(12 = 2 \times t_{1/2}\)",
    "[For first order kinetics]",
    r"\(\Rightarrow t_{1/2} = 6\) month"))

q(60, "Coordination Compounds",
  p(r"The calculated spin-only magnetic moments of \(\mathrm{K_3[Fe(OH)_6]}\) and \(\mathrm{K_4[Fe(OH)_6]}\) respectively are :"),
  opts("4.90 and 5.92 B.M.", "4.90 and 4.90 B.M.", "3.87 and 4.90 B.M.", "5.92 and 4.90 B.M."),
  ["D"],
  p(r"For \(\mathrm{K_3[Fe(OH)_6]}\)",
    r"Oxidation number of Fe = +3 \(\Rightarrow\) Fe(+3) = 3d<sup>5</sup>",
    r"Configuration in W.F.L. \(\Rightarrow t_{2g}^{1,1,1}\ e_g^{1,1}\)",
    "5 unpaired electrons",
    r"\(\mu = \sqrt{5(5+2)} = 5.92\) B.M.",
    r"For \(\mathrm{K_4[Fe(OH)_6]}\)",
    "Oxidation number of Fe = +2",
    "Fe(+2) = 3d<sup>6</sup> (W.F.L.)",
    r"Configuration will be \(t_{2g}^{2,1,1}\ e_g^{1,1}\)",
    "4 unpaired electrons",
    r"\(\mu = \sqrt{4(4+2)} = 4.9\) B.M."))

q(61, "Alcohols, Phenols and Ethers",
  p("Which one of the following, with HBr will give a phenol?"),
  opts(img(61, 5, (200, 815, 412, 922), "benzyl tert-butyl ether PhCH2-O-C(CH3)3"),
       img(61, 5, (630, 838, 862, 928), "PhCH2-CH(OCH3)2"),
       img(61, 5, (200, 933, 362, 1002), "benzyl methyl ether PhCH2-OCH3"),
       img(61, 5, (630, 925, 792, 1002), "anisole Ph-O-CH3")),
  ["D"],
  p(img(61, 5, (172, 1030, 612, 1102), "anisole reacts with HBr to give phenol + CH3-Br")))

q(62, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Total number of sigma (\(\sigma\)) ________ and (\(\pi\)) ________ bonds respectively present in hex-1-en-4-yne are:"),
  opts("13 and 3", "3 and 13", "14 and 3", "11 and 3"),
  ["A"],
  p(img(62, 5, (170, 1190, 532, 1302), "structure of hex-1-en-4-yne with all 13 sigma and 3 pi bonds labelled")))

at(6)

q(63, "Coordination Compounds",
  p("Identify the homoleptic complexes with odd number of d electrons in the central metal :",
    r"(A) \(\mathrm{[FeO_4]^{2-}}\)",
    r"(B) \(\mathrm{[Fe(CN)_6]^{3-}}\)",
    r"(C) \(\mathrm{[Fe(CN)_5NO]^{2-}}\)",
    r"(D) \(\mathrm{[CoCl_4]^{2-}}\)",
    r"(E) \(\mathrm{[Co(H_2O)_3F_3]}\)",
    "Choose the correct answer from the options given below:"),
  opts("(A), (B) and (D) only", "(A), (C) and (E) only", "(B) and (D) only", "(C) and (E) only"),
  ["C"],
  p("Only A, B, D are homoleptic complex (contains only one type of ligands)",
    r"in \(\mathrm{[FeO_4]^{2-}}\) \(\Rightarrow\) Oxidation number of Fe = +6 so it has 2d electrons",
    r"in \(\mathrm{[Fe(CN)_6]^{3-}}\) \(\Rightarrow\) Oxidation number of Fe = +3 so it has 5d electrons",
    r"in \(\mathrm{[CoCl_4]^{2-}}\) \(\Rightarrow\) Oxidation number of Co = +2 so it has 7d electrons"))

q(64, "Structure of Atom",
  p("For hydrogen like species, which of the following graphs provides the most appropriate representation of E vs Z plot for a constant n ?",
    "[E : Energy of the stationary state,",
    "Z = atomic number, n = principal quantum number]"),
  opts(img(64, 6, (200, 525, 345, 648), "straight line rising from origin in positive E region"),
       img(64, 6, (630, 525, 782, 648), "straight line falling from origin into negative E region"),
       img(64, 6, (200, 660, 362, 782), "curve from origin bending downward into negative E region, increasingly steep"),
       img(64, 6, (630, 658, 792, 782), "curve from origin bending upward into positive E region")),
  ["C"],
  p(r"\(E_n = -13.6\,\frac{Z^2}{n^2}\)",
    r"\(E_n = -\frac{13.6}{n^2}(Z)^2\)",
    r"\(y = a(x)^2\)"))

q(65, "Amines",
  p("Which one of the following reaction sequences will give an azo dye ?"),
  opts(img(65, 6, (200, 1022, 518, 1098), "nitrobenzene; (i) Sn/HCl (ii) NaNO2/HCl (iii) beta-naphthol, NaOH"),
       img(65, 6, (630, 1028, 952, 1152), "benzenesulphonic acid; (i) SOCl2 (ii) NH3 (iii) benzyl chloride"),
       img(65, 6, (200, 1185, 492, 1318), "aniline; (i) HCl/NaNO2 (ii) toluene"),
       img(65, 6, (630, 1158, 892, 1318), "benzonitrile; (i) 70% H2SO4 (ii) PCl5 (iii) aniline")),
  ["A"],
  p(img(65, 7, (165, 128, 1005, 372), "nitrobenzene -> aniline (Sn/HCl) -> benzenediazonium chloride (NaNO2/HCl), coupled with sodium 2-naphthoxide to give 1-phenylazo-2-naphthol")))

at(7)

q(66, "Hydrocarbons",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> On nitration of m-xylene with \(\mathrm{HNO_3}\), \(\mathrm{H_2SO_4}\) followed by oxidation, 4-nitrobenzene-1,3-dicarboxylic acid is obtained as the major products.",
    r"<strong>Statement (II) :</strong> \(\mathrm{-CH_3}\) group is o/p-directing while \(\mathrm{-NO_2}\) group is m-directing group.",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["B"],
  p(r"In m-xylene both \(\mathrm{-CH_3}\) groups are o/p-directing; position 4 is ortho to one and para to the other, so nitration gives 4-nitro-1,3-dimethylbenzene as the major product.",
    r"Oxidation of both \(\mathrm{-CH_3}\) groups to \(\mathrm{-COOH}\) gives 4-nitrobenzene-1,3-dicarboxylic acid. Hence Statement I is true.",
    r"\(\mathrm{-CH_3}\) is activating o/p-directing and \(\mathrm{-NO_2}\) is deactivating m-directing. Statement II is true."),
  note="Solution corrected: source printed a figure and text belonging to Q71; wrote a short solution for this question")

q(67, "Redox Reactions",
  p(r"0.1 M solution of KI reacts with excess of \(\mathrm{H_2SO_4}\) and \(\mathrm{KIO_3}\) solutions. According to equation",
    r"\[\mathrm{5I^- + IO_3^- + 6H^+ \rightarrow 3I_2 + 3H_2O}\]",
    "Identify the correct statements:",
    r"(A) 200 mL of KI solution reacts with 0.004 mol of \(\mathrm{KIO_3}\)",
    r"(B) 200 mL of KI solution reacts with 0.006 mol of \(\mathrm{H_2SO_4}\)",
    r"(C) 0.5 L of KI solution produced 0.005 mole of \(\mathrm{I_2}\)",
    r"(D) Equivalent weight of \(\mathrm{KIO_3}\) is equal to \(\left(\frac{\text{Molecular weight}}{5}\right)\)",
    "Choose the correct answer from the options given below :"),
  opts("(C) and (D) only", "(B) and (C) only", "(A) and (D) only", "(A) and (B) only"),
  ["C"],
  p(r"(A) \(\mathrm{5I^- + IO_3^- + 6H^+ \rightarrow 3I_2 + 3H_2O}\)",
    r"\(n_{KI} = \frac{1}{5} \times 0.1 = 0.02\)",
    r"\(\frac{n_{I^-}}{n_{IO_3^-}} = \frac{0.02}{0.004} = \frac{5}{1}\)",
    r"(D) \(\mathrm{I^- + IO_3^- \rightarrow I_2}\); I changes from +5 to 0",
    "x = 5",
    "E = M/5",
    "Ans. (A, D)"))

at(8)

q(68, "Biomolecules",
  p("Identify the essential amino acids from below :",
    "(A) Valine", "(B) Proline", "(C) Lysine", "(D) Threonine", "(E) Tyrosine",
    "Choose the correct answer from the options given below :"),
  opts("(A), (C) and (D) only", "(A), (C) and (E) only", "(B), (C) and (E) only", "(C), (D) and (E) only"),
  ["A"],
  p("Conceptual"))

q(69, "Equilibrium",
  p("Consider the equilibrium",
    r"\[\mathrm{CO(g) + 3H_2(g) \rightleftharpoons CH_4(g) + H_2O(g)}\]",
    "If the pressure applied over the system increases by two fold at constant temperature then",
    "(A) Concentration of reactants and products increases.",
    "(B) Equilibrium will shift in forward direction.",
    "(C) Equilibrium constant increases since concentration of products increases.",
    "(D) Equilibrium constant remain unchanged as concentration of reactants and products remain same",
    "Choose the correct answer from the options given below :"),
  opts("(A), (B) and (C) only", "(B) and (C) only", "(B), (B) and (D) only", "(A) and (B) only"),
  ["D"],
  p(r"P\(\uparrow\) - Eq. shifts towards lesser no. of gaseous moles.",
    "- Forward shift.",
    "Conc. of all species increases, to keep eq. constant value same."))

q(70, "Solutions",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> NaCl is added to the ice at 0°C, present in the ice cream box to prevent the melting of ice cream.",
    r"<strong>Statement (II) :</strong> On addition of NaCl to ice at 0°C, there is a depression in freezing point.",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["C"],
  None)

q(71, "Hydrocarbons",
  p(r"Isomeric hydrocarbons \(\rightarrow\) negative Baeyer's test",
    r"(Molecular formula \(\mathrm{C_9H_{12}}\))",
    "The total number of isomers from above with four different non-aliphatic substitution sites is -"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Aromatic isomers of \(\mathrm{C_9H_{12}}\) (negative Baeyer's test): propylbenzene and isopropylbenzene (3 different ring sites each), 2-, 3- and 4-ethyltoluene (4, 4 and 2 sites), 1,2,3-, 1,2,4- and 1,3,5-trimethylbenzene (2, 3 and 1 sites).",
    "Only 2-ethyltoluene and 3-ethyltoluene have four different sites for aromatic electrophilic substitution reaction. Ans. 2"),
  note="Solution corrected: source's solution for this question was printed under Q66 with a wrong figure; wrote the isomer count")

q(72, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the Claisen-Schmidt reaction to prepare, dibenzalaceone from 5.3 g of benzaldehyde, a total of 3.51 g of product was obtained. The percentage yield in this reaction was ___________%."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(\mathrm{2Ph{-}CHO + CH_3{-}CO{-}CH_3 \xrightarrow{NaOH} Ph{-}CH{=}CH{-}CO{-}CH{=}CH{-}Ph}\)",
    r"Mole \(= \frac{5.3}{106} = 0.05 \longrightarrow \frac{0.05}{2} \times 234 = 5.85\) gm",
    r"% yield \(= \frac{\text{Actual mole} \times 100}{\text{Theoretical mole}} = \frac{\text{Actual weight} \times 100}{\text{Theoretical weight}} = 60\%\)"))

at(9)

q(73, "Coordination Compounds",
  p(r"Consider the following low-spin complexes.",
    r"\(\mathrm{K_3[Co(NO_2)_6]}\), \(\mathrm{K_4[Fe(CN)_6]}\), \(\mathrm{K_3[Fe(CN)_6]}\), \(\mathrm{Cu_2[Fe(CN)_6]}\) and \(\mathrm{Zn_2[Fe(CN)_6]}\).",
    "The sum of the spin-only magnetic moment values of complexes having yellow colour is _________ B.M. (answer in nearest integer)"),
  [],
  {"value": 0, "tolerance": 0},
  p("Yellow complex is",
    r"\(\mathrm{K_3[Co(NO_2)_6]}\)",
    "Oxidation number of Co = +3",
    "Co(+3) = 3d<sup>6</sup> (S.F.L.)",
    "configuration in ligand field",
    r"\(t_{2g}^{2,2,2}\ e_g^{0,0}\)",
    r"\(\mu = 0\)"))

q(74, "Chemical Bonding and Molecular Structure",
  p(r"Total number of non bonded electrons present in \(\mathrm{NO_2^-}\) ion based on Lewis theory is _______."),
  [],
  {"value": 12, "tolerance": 0},
  p(img(74, 9, (170, 503, 282, 557), "Lewis structure of nitrite ion: O=N-O with lone pairs, one on N, two on double-bonded O, three on singly bonded O")))

q(75, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In the sulphur estimation, 0.20 g of a pure organic compound gave 0.40 g of barium sulphate. The percentage of sulphur in the compound is _________ × 10<sup>–1</sup>%.",
    r"(Molar mass : O = 16, S = 32, Ba = 137 in g mol<sup>–1</sup>)"),
  [],
  {"value": 275, "tolerance": 0},
  p(r"Pure Organic compound \(\longrightarrow\) \(\mathrm{BaSO_4}\)",
    "0.2 g    0.4 g",
    r"Weight of sulphur in \(\mathrm{BaSO_4}\) = Weight of sulphur in pure organic compound",
    r"\(\therefore\) % of sulphur in pure organic compound \(= \frac{0.4}{233} \times \frac{32}{0.2} \times 100\)",
    r"\(= \frac{0.05493}{0.2} \times 100 = 27.46\% = 274.6 \times 10^{-1}\% = 275 \times 10^{-1}\%\)",
    "or",
    r"\(n_{BaSO_4} = \frac{0.4}{233}\)",
    r"\(n_S = \frac{0.4}{233}\)",
    r"\(W_S = \frac{0.4}{233} \times 32 = 0.05493\)",
    r"\(\%S = \frac{0.05493}{0.2} \times 100 = 275 \times 10^{-1}\%\)"))

paper.save()
