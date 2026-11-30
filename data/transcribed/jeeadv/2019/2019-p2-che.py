"""JEE Advanced 2019 Paper 2, Chemistry (Q1 - Q18 as printed), from the official paper; worked solutions from Resonance's solutions PDF, matched to the official questions by content."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(1, "General Principles and Processes of Isolation of Elements",
  p(r"The cyanide process of gold extraction involves leaching out gold from its ore with \(\mathrm{CN^-}\) in the presence of <b>Q</b> in water to form <b>R</b>. Subsequently, <b>R</b> is treated with <b>T</b> to obtain Au and <b>Z</b>. Choose the correct option(s)"),
  opts(r"<b>Q</b> is \(\mathrm{O_2}\)", r"<b>T</b> is Zn", r"<b>Z</b> is \(\mathrm{[Zn(CN)_4]^{2-}}\)", r"<b>R</b> is \(\mathrm{[Au(CN)_4]^-}\)"),
  ["A", "B", "C"],
  p(r"\(\mathrm{Au \xrightarrow{NaCN + O_2} [Au(CN)_2]^{\ominus}\ (R) \xrightarrow{Zn\ (T)} [Zn(CN)_4]^{2-}\ (Z) + Au}\)"),
  multi=True)

q(2, "The p-Block Elements",
  p(r"With reference to <i>aqua regia</i>, choose the correct option(s)"),
  opts(r"<i>Aqua regia</i> is prepared by mixing conc. HCl and conc. \(\mathrm{HNO_3}\) in 3:1 (\(v/v\)) ratio",
       r"Reaction of gold with <i>aqua regia</i> produces an anion having Au in +3 oxidation state",
       r"Reaction of gold with <i>aqua regia</i> produces \(\mathrm{NO_2}\) in the absence of air",
       r"The yellow colour of <i>aqua regia</i> is due to the presence of NOCl and \(\mathrm{Cl_2}\)"),
  ["A", "B", "D"],
  p(r"\(\mathrm{Au + 4H^+ + NO_3^- + 4Cl^- \longrightarrow [AuCl_4]^{\ominus} + NO + 2H_2O}\)",
    "(D) NOCl/NO is formed.",
    r"(B) \(\mathrm{[AuCl_4]^-}\) gets formed; Au(+3)."),
  multi=True)

at(15)

q(3, "The p-Block Elements",
  p("Consider the following reactions (unbalanced)",
    r"\(\mathrm{Zn + hot\ conc.\ H_2SO_4 \rightarrow G + R + X}\)",
    r"\(\mathrm{Zn + conc.\ NaOH \rightarrow T + Q}\)",
    r"\(\mathrm{G + H_2S + NH_4OH \rightarrow Z\ (a\ precipitate) + X + Y}\)",
    "Choose the correct option(s)"),
  opts(r"<b>Z</b> is dirty white in colour",
       r"The oxidation state of Zn in <b>T</b> is +1",
       r"<b>R</b> is a V-shaped molecule",
       r"Bond order of <b>Q</b> is 1 in its ground state"),
  ["A", "C", "D"],
  p(r"\(\mathrm{Zn + H_2SO_4\ (hot\ \&\ conc.) \longrightarrow ZnSO_4\ (G) + SO_2\ (R) + H_2O\ (X)}\)",
    r"\(\mathrm{Zn + conc.\ NaOH \longrightarrow Na_2ZnO_2\ (T) + H_2\ (Q)}\)",
    r"\(\mathrm{ZnSO_4\ (G) + H_2S + NH_4OH(aq) \longrightarrow ZnS\downarrow\ (Z) + (NH_4)_2SO_4\ (Y) + H_2O\ (X)}\)"),
  multi=True)

q(4, "Structure of Atom",
  p(r"The ground state energy of hydrogen atom is \(-13.6\) eV. Consider an electronic state \(\Psi\) of \(\mathrm{He^+}\) whose energy, azimuthal quantum number and magnetic quantum number are \(-3.4\) eV, 2 and 0, respectively. Which of the following statement(s) is(are) true for the state \(\Psi\)?"),
  opts("It is a 4d state",
       "It has 2 angular nodes",
       "It has 3 radial nodes",
       r"The nuclear charge experienced by the electron in this state is less than \(2e\), where \(e\) is the magnitude of the electronic charge"),
  ["A", "B"],
  p(r"\(E_{He^+} = -13.6 \times \dfrac{(2)^2}{n^2} = -3.4 = \dfrac{-13.6}{4}\)",
    r"\(n^2 = 16\), so \(n = 4\)",
    "quantum numbers are",
    r"\(n = 4,\ \ell = 2,\ m = 0\)",
    "so subshell is d.",
    r"angular node \(= \ell = 2\)",
    r"Radial node \(= n - \ell - 1 = 4 - 2 - 1 = 1\)"),
  multi=True)

q(5, "Haloalkanes and Haloarenes",
  p("Which of the following reactions produce(s) propane as a major product?"),
  opts(img(5, 15, (215, 1035, 590, 1085), "sodium butanoate heated with NaOH, CaO"),
       img(5, 15, (215, 1130, 665, 1182), "sodium butanoate plus water, electrolysis"),
       img(5, 15, (215, 1210, 565, 1262), "1-chloropropane with Zn, dil. HCl"),
       img(5, 15, (215, 1310, 575, 1380), "1,2-dibromopropane with Zn")),
  ["A", "C"],
  p("In the working below, the reactions of options (A) and (C) are shown (numbered (1) and (3) there).",
    img(5, 10, (165, 125, 700, 285), "sodium butanoate with NaOH, CaO, heat gives propane; 1-chloropropane with Zn, dil. HCl gives propane", src="sol")),
  multi=True)

at(16)

q(6, "Hydrocarbons",
  p("Choose the correct option(s) that give(s) an aromatic compound as the major product"),
  opts(img(6, 16, (255, 215, 680, 315), "1,2-dibromopropane type substrate H3C-CH(Br)-CH2-Br treated with (i) alc. KOH, (ii) NaNH2, (iii) red hot iron tube, 873 K"),
       img(6, 16, (255, 380, 495, 440), "cyclopentadiene treated with NaOMe"),
       img(6, 16, (255, 495, 510, 560), "bromocyclobutene treated with NaOEt"),
       img(6, 16, (255, 625, 640, 692), "benzene plus excess Cl2, UV, 500 K")),
  ["A", "B"],
  p("In the working below, the reactions of options (A) and (B) are shown (numbered (1) and (2) there).",
    img(6, 6, (165, 385, 900, 590), "the dibromide with alc. KOH and NaNH2 gives propyne, which on a red hot iron tube trimerises to 1,3,5-trimethylbenzene, aromatic; cyclopentadiene with a base gives the aromatic cyclopentadienyl anion", src="sol")),
  multi=True)

at(17)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p("Choose the correct option(s) for the following reaction sequence",
    img(7, 17, (185, 165, 1075, 272), "4-methoxyphenyl-C triple bond C-CH2-CHO treated with (i) Hg2+, dil. H2SO4, (ii) AgNO3, NH4OH, (iii) Zn-Hg, conc. HCl to give Q; then (i) SOCl2, pyridine, (ii) AlCl3 to give R; then Zn-Hg, conc. HCl to give S"),
    "Consider <b>Q</b>, <b>R</b> and <b>S</b> as major products"),
  opts(img(7, 17, (215, 435, 700, 575), "Q is 4-hydroxy-4-(4-methoxyphenyl)butanoic acid; S is a dihydronaphthalene"),
       img(7, 17, (215, 645, 720, 775), "R is the dihydronaphthalenone with a C=C in the ring; S is 6-methoxytetralin"),
       img(7, 17, (215, 850, 720, 965), "Q is 4-(4-methoxyphenyl)butanoic acid; R is 7-methoxy-1-tetralone"),
       img(7, 17, (215, 1040, 720, 1170), "R is 7-methoxy-1-tetralone; S is 6-methoxytetralin")),
  ["C", "D"],
  p(img(7, 7, (160, 905, 1095, 1345), "the sequence: Hg2+ hydration gives the ketoaldehyde; AgNO3/NH4OH gives the keto acid; Zn-Hg/HCl gives Q, 4-(4-methoxyphenyl)butanoic acid; SOCl2/pyridine gives the acid chloride; AlCl3 gives R, the tetralone; Zn-Hg/HCl gives S, the tetralin", src="sol")),
  multi=True)

q(8, "Polymers",
  p("Choose the correct option(s) from the following"),
  opts(r"Natural rubber is polyisoprene containing <i>trans</i> alkene units",
       "Nylon-6 has amide linkages",
       "Teflon is prepared by heating tetrafluoroethene in presence of a persulphate catalyst at high pressure",
       r"Cellulose has only \(\alpha\)-D-glucose units that are joined by glycosidic linkages"),
  ["B", "C"],
  p("(A) Natural rubber is polyisoprene containing <i>cis</i> alkene units.",
    "(B) Nylon-6 has amide linkages. It is fact.",
    "(C) Teflon is prepared by heating tetrafluoroethene in presence of a persulphate catalyst at high pressure via radical addition mechanism.",
    r"(D) Cellulose has only \(\beta\)-D-glucose units that are joined by glycosidic linkages"),
  multi=True)

at(18)

q(9, "Some Basic Concepts of Chemistry",
  p(r"The amount of water produced (in g) in the oxidation of 1 mole of rhombic sulphur by conc. \(\mathrm{HNO_3}\) to a compound with the highest oxidation state of sulphur is_____",
    r"(Given data: Molar mass of water = 18 g mol\(^{-1}\))"),
  [],
  {"value": 288.15, "tolerance": 0.15},
  p(r"\(\mathrm{32H_2O + S_8 \longrightarrow 8H_2SO_4 + 48H^{\oplus} + 48e^{\ominus}}\)",
    r"\(\mathrm{[e^{\ominus} + H^{\oplus} + HNO_3 \longrightarrow NO_2 + H_2O] \times 48}\)",
    r"\(\mathrm{S_8 + 48HNO_3 \longrightarrow 8H_2SO_4 + 48NO_2 + 16H_2O}\)",
    "1 mol gives 16 mol of water.",
    r"\(\Rightarrow\) mass of \(\mathrm{H_2O}\) formed \(= (16)(18)\) g \(= 288\) g"))

q(10, "Coordination Compounds",
  p(r"Total number of <i>cis</i> N\(-\)Mn\(-\)Cl bond angles (that is, Mn\(-\)N and Mn\(-\)Cl bonds in <i>cis</i> positions) present in a molecule of <i>cis</i>-\(\mathrm{[Mn(en)_2Cl_2]}\) complex is_____",
    r"(<i>en</i> = \(\mathrm{NH_2CH_2CH_2NH_2}\))"),
  [],
  {"value": 6, "tolerance": 0},
  p(img(10, 13, (175, 385, 530, 545), "cis-[Mn(en)2Cl2]: octahedral Mn with two Cl in cis positions and two bidentate en ligands (N atoms shown)", src="sol")))

q(11, "Chemical Kinetics",
  p(r"The decomposition reaction \(\mathrm{2N_2O_5(g) \xrightarrow{\Delta} 2N_2O_4(g) + O_2(g)}\) is started in a closed cylinder under isothermal isochoric condition at an initial pressure of 1 atm. After \(Y \times 10^3\) s, the pressure inside the cylinder is found to be 1.45 atm. If the rate constant of the reaction is \(5 \times 10^{-4}\ \mathrm{s^{-1}}\), assuming ideal gas behavior, the value of \(Y\) is_____"),
  [],
  {"value": 2.305, "tolerance": 0.005},
  p("From unit of \\(k\\) reaction is first order",
    r"\(\mathrm{2N_2O_5 \xrightarrow{\Delta} 2N_2O_4 + O_2}\)",
    r"\(t = 0:\ 1\) atm, 0, 0",
    r"\(t = t:\ (1 - P),\ P,\ \dfrac{P}{2}\)",
    r"\(t = \infty:\ 0,\ 1\) atm, 0.5 atm",
    r"\(P_0 = 1\) atm, \(P_t = 1.45\) atm, \(P_\infty = 1.5\) atm",
    r"\(t = \dfrac{1}{2K}\ln\left(\dfrac{P_\infty - P_0}{P_\infty - P_t}\right)\)",
    r"\(t = \dfrac{2.303}{2 \times 5 \times 10^{-4}} \log\left(\dfrac{1.5 - 1}{1.5 - 1.45}\right)\)",
    r"\(t = 2.303 \times 10^3 = y \times 10^3\)",
    r"so \(y = 2.303\)",
    "Answer after rounding off & truncation = 2.30."))

q(12, "Solutions",
  p(r"The mole fraction of urea in an aqueous urea solution containing 900 g of water is 0.05. If the density of the solution is 1.2 g cm\(^{-3}\), the molarity of urea solution is_____",
    r"(Given data: Molar masses of urea and water are 60 g mol\(^{-1}\) and 18 g mol\(^{-1}\), respectively)"),
  [],
  {"value": 2.925, "tolerance": 0.125},
  p("Mole fraction of urea in aqueous solution = 0.05",
    "Let number of moles of solution be 1 mole",
    "Solute: 0.05 mol, 3 g. Solvent: 0.95 mol, 17.1 g. Solution: 1 mol, 20.1 g, volume \\(20.1/1.2\\ \\mathrm{cm^3}\\).",
    r"Molarity \(= \dfrac{n_{solute}}{V_{solution}\ (\text{in mL})} \times 1000\)",
    r"\(= \dfrac{0.05 \times 1.2}{20.1} \times 1000 = \dfrac{60}{20.1} = 2.985\)",
    "Answer after rounding off = 2.98",
    "Answer after truncation = 2.98"))

at(19)

q(13, "Hydrocarbons",
  p(r"Total number of hydroxyl groups present in a molecule of the major product P is_____",
    img(13, 19, (180, 160, 760, 320), "a cyclopentene ring and a cyclohexene ring joined through a CH2-C triple bond-C-CH2 chain, treated with (i) H2, Pd-BaSO4, quinoline, (ii) dil. KMnO4 (excess), 273 K to give P")),
  [],
  {"value": 6, "tolerance": 0},
  p(img(13, 14, (170, 975, 790, 1265), "Lindlar reduction gives the cis alkene; cold dilute KMnO4 then gives the tetrol product with two OH groups on each former C=C: six OH groups in all", src="sol")))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Total number of isomers, considering both structural and stereoisomers, of cyclic ethers with the molecular formula \(\mathrm{C_4H_8O}\) is_____"),
  [],
  {"value": 10, "tolerance": 0},
  p(img(14, 14, (170, 135, 930, 290), "the cyclic ethers of C4H8O: tetrahydrofuran, 2-methyloxetane (R and S), 3-methyloxetane, 2-ethyloxirane (R and S), 2,2-dimethyloxirane, and 2,3-dimethyloxirane (R,R), (S,S) and (R,S); total 10", src="sol")))

at(20)

def passage1(n):
    return p("Answer Q.15 and Q.16 by appropriately matching the lists based on the information given in the paragraph",
             r"Consider the Bohr's model of a one-electron atom where the electron moves around the nucleus. In the following, List-I contains some quantities for the \(n^{th}\) orbit of the atom and List-II contains options showing how they depend on \(n\).",
             img(n, 20, (115, 765, 790, 1040), "List-I: (I) radius of the nth orbit, (II) angular momentum of the electron in the nth orbit, (III) kinetic energy of the electron in the nth orbit, (IV) potential energy of the electron in the nth orbit. List-II: (P) proportional to n^-2, (Q) n^-1, (R) n^0, (S) n^1, (T) n^2, (U) n^(1/2)"))

SOL1 = p(r"\(r_n = 0.529\left(\dfrac{n^2}{Z}\right)\) Å \(\Rightarrow r_n \propto n^2\)",
         r"Angular momentum \(\ell = \dfrac{nh}{2\pi} \Rightarrow \ell \propto n^1\)",
         r"K.E. \(= \dfrac{1}{2}mv^2 = \dfrac{1}{2}m\left[2.18 \times 10^6\,\dfrac{Z}{n}\right]^2 \Rightarrow\) K.E. \(\propto \dfrac{Z^2}{n^2} \Rightarrow\) K.E. \(\propto n^{-2}\)",
         r"P.E. \(= -2\) K.E. \(\Rightarrow\) P.E. \(\propto \dfrac{Z^2}{n^2} \Rightarrow\) P.E. \(\propto n^{-2}\)")

q(15, "Structure of Atom",
  passage1(15) + p("Which of the following options has the correct combination considering List-I and List-II?"),
  opts("(I), (P)", "(I), (T)", "(II), (Q)", "(II), (R)"),
  ["B"], SOL1)

q(16, "Structure of Atom",
  passage1(16) + p("Which of the following options has the correct combination considering List-I and List-II?"),
  opts("(III), (P)", "(III), (S)", "(IV), (Q)", "(IV), (U)"),
  ["A"], SOL1)

at(21)

def passage2(n):
    return p("Answer Q.17 and Q.18 by appropriately matching the lists based on the information given in the paragraph",
             "List-I includes starting materials and reagents of selected chemical reactions. List-II gives structures of compounds that may be formed as intermediate products and/or final products from the reactions of List-I.",
             img(n, 21, (105, 280, 1090, 1430), "List-I: (I) 2-(cyanomethyl)benzaldehyde ethylene acetal with (i) DIBAL-H, (ii) dil. HCl, (iii) NaBH4, (iv) conc. H2SO4; (II) 2-allylbenzoic acid with (i) O3, (ii) Zn, H2O, (iii) NaBH4, (iv) conc. H2SO4; (III) methyl 2-(chloromethyl)benzoate with (i) KCN, (ii) H3O+, heat, (iii) LiAlH4, (iv) conc. H2SO4; (IV) dimethyl homophthalate with (i) LiAlH4, (ii) conc. H2SO4. List-II: (P) 2-(formylmethyl)benzoic acid, (Q) 2-(2-hydroxyethyl)benzyl alcohol, (R) isochroman, (S) 2-(2-hydroxyethyl)benzoic acid, (T) homophthalic acid, (U) isochroman-1-one"))

def sol2(n):
    return p(img(n, 19, (95, 480, 1000, 1355), "(I) DIBAL-H gives the aldehyde, dil. HCl removes the acetal, NaBH4 gives Q (diol), conc. H2SO4 gives R; (II) O3/Zn-H2O gives P, NaBH4 gives S, conc. H2SO4 gives U; (III) KCN gives the nitrile, H3O+/heat gives T (diacid), LiAlH4 gives Q, conc. H2SO4 gives R; (IV) LiAlH4 gives Q, conc. H2SO4 gives R", src="sol"))

q(17, "Aldehydes, Ketones and Carboxylic Acids",
  passage2(17) + p("Which of the following options has correct combination considering List-I and List-II?"),
  opts("(I), (Q), (T), (U)", "(II), (P), (S), (T)", "(II), (P), (S), (U)", "(I), (S), (Q), (R)"),
  ["C"], sol2(17))

q(18, "Aldehydes, Ketones and Carboxylic Acids",
  passage2(18) + p("Which of the following options has correct combination considering List-I and List-II?"),
  opts("(III), (S), (R)", "(IV), (Q), (U)", "(III), (T), (U)", "(IV), (Q), (R)"),
  ["D"], sol2(18))

paper.save()
