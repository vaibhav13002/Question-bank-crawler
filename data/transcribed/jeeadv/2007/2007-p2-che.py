"""JEE Advanced 2007 Paper 2, Chemistry (Q23 - Q44 as printed), from the official archived paper.
Skipped (matrix-match grid, no options): Q42, Q43, Q44."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(23, "Redox Reactions",
  p("Consider a titration of potassium dichromate solution with acidified Mohr's salt solution using diphenylamine as indicator. The number of moles of Mohr's salt required per mole of dichromate is"),
  opts("3", "4", "5", "6"),
  ["D"], None)

q(24, "Coordination Compounds",
  p("Among the following metal carbonyls, the C&ndash;O bond order is lowest in"),
  opts(r"\(\mathrm{[Mn(CO)_6]^+}\)", r"\(\mathrm{[Fe(CO)_5]}\)", r"\(\mathrm{[Cr(CO)_6]}\)", r"\(\mathrm{[V(CO)_6]^-}\)"),
  ["D"], None)

q(25, "Coordination Compounds",
  p("A solution of a metal ion when treated with KI gives a red precipitate which dissolves in excess KI to give a colourless solution. Moreover, the solution of metal ion on treatment with a solution of cobalt(II) thiocyanate gives rise to a deep blue crystalline precipitate. The metal ion is"),
  opts(r"\(\mathrm{Pb^{2+}}\)", r"\(\mathrm{Hg^{2+}}\)", r"\(\mathrm{Cu^{2+}}\)", r"\(\mathrm{Co^{2+}}\)"),
  ["B"], None)

at(12)

q(26, "Hydrocarbons",
  p("Cyclohexene on ozonolysis followed by reaction with zinc dust and water gives compound E. Compound E on further treatment with aqueous KOH yields compound F. Compound F is"),
  opts(img(26, 12, (150, 170, 540, 258), "Option A: cyclopentene ring bearing a CHO group on the double-bond carbon"),
       img(26, 12, (560, 170, 900, 260), "Option B: cyclopentene ring bearing a CHO group on the carbon next to the double bond"),
       img(26, 12, (150, 272, 540, 360), "Option C: cyclopentene ring bearing a COOH group"),
       img(26, 12, (560, 262, 900, 362), "Option D: hexanedioic acid, HO2C-(CH2)4-CO2H")),
  ["A"], None)

q(27, "Hydrocarbons",
  p("The number of stereoisomers obtained by bromination of <i>trans</i>-2-butene is"),
  opts("1", "2", "3", "4"),
  ["A"], None)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Among the following, the least stable resonance structure is"),
  opts(img(28, 12, (170, 880, 560, 1035), "Option A: resonance structure of a nitro-butene with a positive charge on the carbon next to the nitro nitrogen and a negative charge on the allylic carbon"),
       img(28, 12, (680, 880, 1045, 1035), "Option B: resonance structure with a negative charge on the carbon next to the nitro nitrogen and a positive charge on the allylic carbon"),
       img(28, 12, (170, 1035, 560, 1180), "Option C: resonance structure of a conjugated diene-nitro compound with a terminal positive charge and a negative charge on the next carbon"),
       img(28, 12, (680, 1035, 1045, 1195), "Option D: resonance structure of a conjugated nitro-alkene with a terminal positive charge")),
  ["A"], None)

at(13)

q(29, "Structure of Atom",
  p(r"A positron is emitted from \(\mathrm{{}^{23}_{11}Na}\). The ratio of the atomic mass and atomic number of the resulting nuclide is"),
  opts("22/10", "22/11", "23/10", "23/12"),
  ["C"], None)

q(30, "Thermodynamics",
  p(r"For the process \(\mathrm{H_2O}(l)\) (1 bar, 373 K) \(\rightarrow\) \(\mathrm{H_2O}(g)\) (1 bar, 373 K), the correct set of thermodynamic parameters is"),
  opts(r"\(\Delta G = 0,\ \Delta S = +\text{ve}\)", r"\(\Delta G = 0,\ \Delta S = -\text{ve}\)",
       r"\(\Delta G = +\text{ve},\ \Delta S = 0\)", r"\(\Delta G = -\text{ve},\ \Delta S = +\text{ve}\)"),
  ["A"], None)

q(31, "Chemical Kinetics",
  p(r"Consider a reaction aG + bH \(\rightarrow\) Products. When concentration of both the reactants G and H is doubled, the rate increases by eight times. However, when concentration of G is doubled keeping the concentration of H fixed, the rate is doubled. The overall order of the reaction is"),
  opts("0", "1", "2", "3"),
  ["D"], None)

at(14)

STMT_OPTS = opts("Statement-1 is True, Statement-2 is True; Statement-2 is a correct explanation for Statement-1",
                 "Statement-1 is True, Statement-2 is True; Statement-2 is NOT a correct explanation for Statement-1",
                 "Statement-1 is True, Statement-2 is False",
                 "Statement-1 is False, Statement-2 is True")

q(32, "The s-Block Elements",
  p("STATEMENT-1: Alkali metals dissolve in liquid ammonia to give blue solutions.",
    "because",
    r"STATEMENT-2: Alkali metals in liquid ammonia give solvated species of the type \(\mathrm{[M(NH_3)_n]^+}\) (M = alkali metals)."),
  STMT_OPTS, ["B"], None)

q(33, "Biomolecules",
  p("STATEMENT-1: Glucose gives a reddish-brown precipitate with Fehling's solution.",
    "because",
    r"STATEMENT-2: Reaction of glucose with Fehling's solution gives CuO and gluconic acid."),
  STMT_OPTS, ["C"], None)

at(15)

q(34, "Organic Chemistry: Some Basic Principles and Techniques",
  p("STATEMENT-1: Molecules that are not superimposable on their mirror images are chiral.",
    "because",
    "STATEMENT-2: All chiral molecules have chiral centres."),
  STMT_OPTS, ["C"], None)

q(35, "The Solid State",
  p("STATEMENT-1: Band gap in germanium is small.",
    "because",
    "STATEMENT-2: The energy spread of each germanium atomic energy level is infinitesimally small."),
  STMT_OPTS, ["B"], None)

at(16)

q(36, "Redox Reactions",
  p("Among the following, identify the correct statement."),
  opts("Chloride ion is oxidised by \\(\\mathrm{O_2}\\)", r"\(\mathrm{Fe^{2+}}\) is oxidised by iodine",
       "Iodide ion is oxidised by chlorine", r"\(\mathrm{Mn^{2+}}\) is oxidised by chlorine"),
  ["C"], None)

q(37, "The d- and f-Block Elements",
  p(r"While \(\mathrm{Fe^{3+}}\) is stable, \(\mathrm{Mn^{3+}}\) is not stable in acid solution because"),
  opts(r"\(\mathrm{O_2}\) oxidises \(\mathrm{Mn^{2+}}\) to \(\mathrm{Mn^{3+}}\)",
       r"\(\mathrm{O_2}\) oxidises both \(\mathrm{Mn^{2+}}\) to \(\mathrm{Mn^{3+}}\) and \(\mathrm{Fe^{2+}}\) to \(\mathrm{Fe^{3+}}\)",
       r"\(\mathrm{Fe^{3+}}\) oxidises \(\mathrm{H_2O}\) to \(\mathrm{O_2}\)",
       r"\(\mathrm{Mn^{3+}}\) oxidises \(\mathrm{H_2O}\) to \(\mathrm{O_2}\)"),
  ["D"], None)

q(38, "Practical Chemistry",
  p(r"Sodium fusion extract, obtained from aniline, on treatment with iron(II) sulphate and \(\mathrm{H_2SO_4}\) in presence of air gives a Prussian blue precipitate. The blue colour is due to the formation of"),
  opts(r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"\(\mathrm{Fe_3[Fe(CN)_6]_2}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_2}\)", r"\(\mathrm{Fe_3[Fe(CN)_6]_3}\)"),
  ["A"], None)

MISSING = ("The passage and reaction scheme that Q39-Q41 refer to (\"the above reaction\") are not in the archived "
           "paper; the questions are kept as printed. Check against the original paper (the Reimer-Tiemann reaction "
           "of p-cresol, with intermediate I).")

q(39, "Alcohols, Phenols and Ethers",
  p("Which one of the following reagents is used in the above reaction?"),
  opts(r"aq. NaOH + \(\mathrm{CH_3Cl}\)", r"aq. NaOH + \(\mathrm{CH_2Cl_2}\)", r"aq. NaOH + \(\mathrm{CHCl_3}\)", r"aq. NaOH + \(\mathrm{CCl_4}\)"),
  ["C"], None, status="NEEDS_REVIEW", note=MISSING)

at(17)

q(40, "Alcohols, Phenols and Ethers",
  p("The electrophile in this reaction is"),
  opts(r"\(\mathrm{:CHCl}\)", r"\(\mathrm{{}^+CHCl_2}\)", r"\(\mathrm{:CCl_2}\)", r"\(\mathrm{\cdot CCl_3}\)"),
  ["C"], None, status="NEEDS_REVIEW", note=MISSING)

q(41, "Alcohols, Phenols and Ethers",
  p("The structure of the intermediate I is"),
  opts(img(41, 17, (170, 390, 640, 690), "Option A: sodium 2-(chloromethyl)-4-methylphenoxide"),
       img(41, 17, (700, 390, 1045, 690), "Option B: sodium 2-(dichloromethyl)-4-methylphenoxide"),
       img(41, 17, (170, 715, 640, 1025), "Option C: sodium 2-(trichloromethyl)-4-methylphenoxide"),
       img(41, 17, (700, 715, 1045, 1025), "Option D: sodium 2-(hydroxymethyl)-4-methylphenoxide")),
  ["B"], None, status="NEEDS_REVIEW", note=MISSING)

paper.save()
