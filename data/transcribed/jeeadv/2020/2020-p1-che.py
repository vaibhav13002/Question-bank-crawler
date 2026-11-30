"""JEE Advanced 2020 Paper 1, Chemistry (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "States of Matter",
  p("If the distribution of molecular speeds of a gas is as per the figure shown below, then the ratio of the most probable, the average, and the root mean square speeds, respectively, is",
    img(1, 3, (468, 870, 722, 1095), "a symmetric bell-shaped curve of fraction of molecules against speed")),
  opts("1 : 1 : 1", "1 : 1 : 1.224", "1 : 1.128 : 1.224", "1 : 1.128 : 1"),
  ["B"],
  p("Due to symmetrical graph given, the average value of velocities will be at the middle, symmetrical velocity which is also most probable velocity.",
    "While calculating rms speed, we have to take average of square of speeds and its root. In square of speeds, higher speeds will give more contribution so the value will be more than the average value."))

at(4)

q(2, "The s-Block Elements",
  p(r"Which of the following liberates \(\mathrm{O_2}\) upon hydrolysis?"),
  opts(r"\(\mathrm{Pb_3O_4}\)", r"\(\mathrm{KO_2}\)", r"\(\mathrm{Na_2O_2}\)", r"\(\mathrm{Li_2O_2}\)"),
  ["B"],
  p(r"(A) \(\mathrm{Pb_3O_4 + H_2O \longrightarrow}\) No reaction",
    r"(B) \(\mathrm{2KO_2 + 2H_2O \longrightarrow 2KOH + H_2O_2 + O_2}\)",
    r"(C) \(\mathrm{Na_2O_2 + 2H_2O \longrightarrow 2NaOH + H_2O_2}\)",
    r"(D) \(\mathrm{Li_2O_2 + 2H_2O \longrightarrow 2LiOH + H_2O_2}\)"))

q(3, "Practical Chemistry",
  p(r"A colorless aqueous solution contains nitrates of two metals, X and Y. When it was added to an aqueous solution of NaCl, a white precipitate was formed. This precipitate was found to be partly soluble in hot water to give a residue P and a solution Q. The residue P was soluble in aq. \(\mathrm{NH_3}\) and also in excess sodium thiosulfate. The hot solution Q gave a yellow precipitate with KI. The metals X and Y, respectively, are :"),
  opts("Ag and Pb", "Ag and Cd", "Cd and Pb", "Cd and Zn"),
  ["A"],
  p(r"\(\mathrm{X = AgNO_3,\ \ Y = Pb(NO_3)_2}\)",
    r"\(\mathrm{AgNO_3 + NaCl \longrightarrow AgCl\downarrow + NaNO_3}\) (P = AgCl)",
    r"\(\mathrm{AgCl + 2NH_3 \longrightarrow [Ag(NH_3)_2]^+Cl^-}\) (soluble)",
    r"\(\mathrm{AgCl + 2Na_2S_2O_3 \longrightarrow Na_3[Ag(S_2O_3)_2] + NaCl}\) (soluble)",
    r"\(\mathrm{Pb(NO_3)_2 + 2NaCl \longrightarrow PbCl_2\downarrow + 2NaNO_3}\) (white ppt, Q; soluble in hot water)",
    r"\(\mathrm{PbCl_2 + 2KI \longrightarrow PbI_2 + 2KCl}\) (yellow ppt)"))

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Newman projections P, Q, R and S are shown below:",
    img(4, 4, (170, 1060, 1040, 1240), "four Newman projections P, Q, R and S carrying the groups HO, CH3, C2H5, H and CH(CH3)2 on the front and back carbons"),
    "Which one of the following options represents identical molecules?"),
  opts("P and Q", "Q and S", "Q and R", "R and S"),
  ["C"],
  p(img(4, 5, (95, 140, 900, 880), "the four Newman projections converted to condensed structures: P is 2,3,3-trimethylpentan-2-ol, Q and R are both 3-ethyl-2-methylpentan-2-ol, S is 3-ethyl-2-methylpentan-3-ol")))

at(5)

q(5, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following structures has the IUPAC name 3-ethynyl-2-hydroxy-4-methylhex-3-en-5-ynoic acid?"),
  opts(img(5, 5, (205, 985, 352, 1097), "structure A"),
       img(5, 5, (420, 985, 565, 1100), "structure B"),
       img(5, 5, (632, 985, 775, 1097), "structure C"),
       img(5, 5, (853, 983, 993, 1097), "structure D")),
  ["D"],
  p(img(5, 5, (170, 1135, 330, 1235), "the structure numbered C1 (CO2H) to C6, with OH on C2, an ethynyl group on C3, a double bond C3=C4, a methyl group on C4 and a triple bond C5-C6"),
    "3-ethynyl-2-hydroxy-4-methylhex-3-en-5-ynoic acid"))

at(6)

q(6, "Biomolecules",
  p("The Fischer projection of D-erythrose is shown below.",
    img(6, 6, (535, 165, 655, 315), "Fischer projection of D-erythrose: CHO at top, then H/OH and H/OH with OH on the right, CH2OH at the bottom"),
    "D-Erythrose and its isomers are listed as P, Q, R, and S in Column-I. Choose the correct relationship of P, Q, R, and S with D-erythrose from Column II.",
    img(6, 6, (383, 405, 810, 885), "Column-I: four wedge-dash structures P, Q, R and S of erythrose isomers; Column-II: 1 Diastereomer, 2 Identical, 3 Enantiomer")),
  opts(r"P \(\rightarrow\) 2, Q \(\rightarrow\) 3, R \(\rightarrow\) 2, S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 3, Q \(\rightarrow\) 1, R \(\rightarrow\) 1, S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 2, Q \(\rightarrow\) 1, R \(\rightarrow\) 1, S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 2, Q \(\rightarrow\) 3, R \(\rightarrow\) 3, S \(\rightarrow\) 1"),
  ["C"],
  p(img(6, 6, (170, 1030, 980, 1320), "each of P, Q, R and S converted to a Fischer projection: P is identical to D-erythrose (H/OH, H/OH), Q has OH/H, H/OH, R has H/OH, HO/H, S has HO/H, HO/H")))

at(7)

q(7, "Thermodynamics",
  p(r"In thermodynamics, the \(P - V\) work done is given by",
    r"\[w = -\int dV\, P_{\mathrm{ext}}.\]",
    "For a system undergoing a particular process, the work done is,",
    r"\[w = -\int dV \left(\frac{RT}{V - b} - \frac{a}{V^2}\right).\]",
    "This equation is applicable to a"),
  opts("system that satisfies the van der Waals equation of state.",
       "process that is reversible and isothermal.",
       "process that is reversible and adiabatic.",
       "process that is irreversible and at constant pressure."),
  ["A", "B", "C"],
  p(r"\(W = -\int P_{\mathrm{ext}}\, dV\)",
    "From van der Waals equation of state for one mole gas",
    r"\(\left(P + \frac{a}{V^2}\right)(V - b) = RT\)",
    r"\(P = \frac{RT}{V - b} - \frac{a}{V^2}\)",
    "For reversible process",
    r"\(P_{\mathrm{ext}} = P_{\mathrm{gas}}\)",
    r"\(W = -\int \left(\frac{RT}{V - b} - \frac{a}{V^2}\right) dV\)",
    "process is only not applicable for irreversible process."),
  multi=True)

at(8)

q(8, "Organic Chemistry: Some Basic Principles and Techniques",
  p("With respect to the compounds I-V, choose the correct statement(s).",
    img(8, 8, (335, 595, 858, 765), "compounds I triphenylmethane, II benzene, III methane (H-CH3), IV cyclopentadiene, V ethyne (H-C triple bond C-H), with the acidic hydrogen marked H"),
    ),
  opts("The acidity of compound I is due to delocalization in the conjugate base.",
       "The conjugate base of compound IV is aromatic.",
       r"Compound II becomes more acidic, when it has a \(\mathrm{-NO_2}\) substituent.",
       "The acidity of compounds follows the order I > IV > V > II > III."),
  ["A", "B", "C"],
  p(r"(A) " + img(8, 8, (205, 935, 380, 1105), "the triphenylmethyl anion, the conjugate base of I") + " is stabilised by conjugation",
    r"(B) Conjugate base of " + img(8, 8, (370, 1115, 505, 1190), "cyclopentadiene and its anion, the cyclopentadienyl anion") + ", which is an aromatic anion",
    r"(C) \(\mathrm{-NO_2}\) group is an electron withdrawing group, it increases acidic strength of any compound to which it is added.",
    r"(D) The acidic strength order on the basis of \(\mathrm{pK_a}\) data is IV > V > I > II > III"),
  multi=True)

at(9)

q(9, "Hydrocarbons",
  p("In the reaction scheme shown below, Q, R, and S are the major products.",
    img(9, 9, (170, 170, 920, 345), "compound P (a tert-butyl and gem-dimethyl substituted indane) treated with succinic anhydride and AlCl3 to give Q, then (i) Zn-Hg/HCl and (ii) H3PO4 to give R, then (i) CH3MgBr (ii) H3O+ (iii) H2SO4/heat to give S"),
    "The correct structure of"),
  opts("S is " + img(9, 9, (240, 385, 437, 528), "option A: S drawn as a tetracyclic compound with the methyl group on the cyclohexene double bond"),
       "Q is " + img(9, 9, (678, 385, 888, 528), "option B: Q drawn with the aromatic ring carrying a C(=O)CH2CH2CO2H side chain"),
       "R is " + img(9, 9, (246, 543, 442, 682), "option C: R drawn as the ring-closed ketone"),
       "S is " + img(9, 9, (680, 548, 878, 682), "option D: S drawn with the methyl group on the cyclohexene double bond")),
  ["B", "D"],
  p(img(9, 9, (95, 720, 880, 1240), "reaction sequence: P with succinic anhydride and AlCl3 gives the keto acid Q; Zn-Hg/HCl gives the acid R which cyclises with H3PO4 to the ketone R; CH3MgBr gives the tertiary alcohol, and H+/heat gives the alkene S")),
  multi=True)

at(10)

q(10, "Coordination Compounds",
  p("Choose the correct statement(s) among the following:"),
  opts(r"\(\mathrm{[FeCl_4]^-}\) has tetrahedral geometry.",
       r"\(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\) has 2 geometrical isomers.",
       r"\(\mathrm{[FeCl_4]^-}\) has higher spin-only magnetic moment than \(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\).",
       r"The cobalt ion in \(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\) has \(\mathrm{sp^3d^2}\) hybridization."),
  ["A", "C"],
  p(r"(A) \(\mathrm{[FeCl_4]^-}\)",
    "Oxidation number of Fe atom = +3",
    r"Fe \(\rightarrow 3d^6 4s^2\)",
    r"\(\mathrm{Fe^{3+}} \rightarrow 3d^5\ 4s^0\ 4p^0\)",
    img(10, 10, (275, 435, 420, 515), "orbital boxes of Fe3+ with one 4s and three 4p orbitals forming four sp3 hybrid orbitals") ,
    r"\(\therefore\ \mathrm{[FeCl_4]^-}\) is having tetrahedral geometry",
    r"(B) \(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\) have three geometrical isomers.",
    img(10, 10, (170, 590, 770, 695), "the three geometrical isomers of [Co(en)(NH3)2Cl2]+ drawn as octahedra with en, two NH3 and two Cl in different arrangements"),
    r"(C) \(\mathrm{[FeCl_4]^-}\) is \(\mathrm{sp^3}\) hybridized with 5 unpaired electrons. While \(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\) is \(\mathrm{d^2sp^3}\) hybridised with zero unpaired electrons.",
    r"(D) \(\mathrm{[Co(en)(NH_3)_2Cl_2]^+}\) has \(\mathrm{d^2sp^3}\) hybridization."),
  multi=True)

q(11, "The p-Block Elements",
  p("With respect to hypochlorite, chlorate and perchlorate ions, choose the correct statement(s)."),
  opts("The hypochlorite ion is the strongest conjugate base.",
       "The molecular shape of only chlorate ion is influenced by the lone pair of electrons of Cl.",
       "The hypochlorite and chlorate ions disproportionate to give rise to identical set of ions.",
       "The hypochlorite ion oxidizes the sulfite ion."),
  ["A", "B", "D"],
  p(r"(A) Since HOCl is weakest oxyacid of chlorine. Therefore \(\mathrm{ClO^-}\) become strongest conjugate base.",
    r"(B)",
    img(11, 10, (205, 1025, 720, 1175), "Lewis structures of the hypochlorite ion (three lone pairs on Cl), the chlorate ion (one lone pair on Cl) and the perchlorate ion (no lone pair on Cl)"),
    r"(C) \(\mathrm{3ClO^- \longrightarrow 2Cl^- + ClO_3^-}\) \(\quad K_{eq} = 10^{27}\)",
    "In hot solution rate of disproportionation is fairly rapid.",
    r"\(\mathrm{4ClO_3^- \longrightarrow Cl^- + 3ClO_4^-}\) \(\quad K_{eq} = 10^{29}\)",
    "It is thermodynamically possible but kinetically, it is very slow reaction.",
    "(D) Lower oxyacids are good oxidizing agents.",
    r"\(\mathrm{SO_3^{2-} + OCl^- \longrightarrow SO_4^{2-} + Cl^-}\)"),
  multi=True)

at(11)

q(12, "The Solid State",
  p("The cubic unit cell structure of a compound containing cation M and anion X is shown below. When compared to the anion, the cation has smaller ionic radius. Choose the correct statement(s).",
    img(12, 11, (515, 205, 672, 405), "a cubic unit cell with M (filled circles) at the centres of two opposite faces and X (open circles) at the centres of the top and bottom faces and of two further faces; legend: filled circle M, open circle X"),
    ),
  opts("The empirical formula of the compound is MX.",
       "The cation M and anion X have different coordination geometries.",
       "The ratio of M-X bond length to the cubic unit cell edge length is 0.866.",
       "The ratio of the ionic radii of cation M to anion X is 0.414."),
  ["A", "C"],
  None,
  multi=True,
  note="Question text taken from the official paper because the question text on Resonance's page is garbled; the figure is Resonance's. Resonance's printed working for this question is partly in garbled text, so no solution is given.")

at(12)

q(13, "Some Basic Concepts of Chemistry",
  p("5.00 mL of 0.10 M oxalic acid solution taken in a conical flask is titrated against NaOH from a burette using phenolphthalein indicator. The volume of NaOH required for the appearance of permanent faint pink color is tabulated below for five experiments. What is the concentration, in molarity, of the NaOH solution?")
  + "<table><tr><th>Exp. No.</th><th>Vol. of NaOH (mL)</th></tr>"
    "<tr><td>1</td><td>12.5</td></tr><tr><td>2</td><td>10.5</td></tr><tr><td>3</td><td>9.0</td></tr>"
    "<tr><td>4</td><td>9.0</td></tr><tr><td>5</td><td>9.0</td></tr></table>",
  [],
  {"value": 0.11, "tolerance": 0.01},
  p("True data for NaOH used volume = 9 ml",
    r"Milli equivalent of \(\mathrm{H_2C_2O_4}\) = Milli equivalent of NaOH",
    r"\(5 \times 0.1 \times 2 = 9 \times x \times M \times 1\)",
    r"\(x = \frac{1}{9} = 0.11\) M"))

at(13)

q(14, "Thermodynamics",
  p(r"Consider the reaction \(\mathrm{A \rightleftharpoons B}\) at 1000 K. At time \(t'\), the temperature of the system was increased to 2000 K and the system was allowed to reach equilibrium. Throughout this experiment the partial pressure of A was maintained at 1 bar. Given below is the plot of the partial pressure of B with time.",
    "What is the ratio of the standard Gibbs energy of the reaction at 1000 K to that at 2000 K?",
    img(14, 13, (465, 270, 725, 510), "plot of partial pressure of B (bar) against time: about 10 bar before time t', rising sharply at t' to a peak of about 115 and settling at 100 bar")),
  [],
  {"value": 0.25, "tolerance": 0.01},
  p(r"Use \(\Delta G^\circ = -RT \ln K_P\) at equilibrium",
    r"\(\Delta G_1^\circ = -RT_1 \ln K_{P_1}\) .......(1)",
    r"\(\Delta G_2^\circ = -RT_2 \ln K_{P_2}\) .......(2)",
    r"\(\frac{\Delta G_1^\circ}{\Delta G_2^\circ} = \frac{T_1}{T_2} \times \frac{\ln K_{P_1}}{\ln K_{P_2}} = \frac{1000}{2000} \times \frac{\ln(10)}{\ln(100)}\)",
    r"\(= \frac{1}{2} \times \frac{1}{2} = \frac{1}{4} = 0.25\)"))

q(15, "Electrochemistry",
  p(r"Consider a 70% efficient hydrogen-oxygen fuel cell working under standard conditions at 1 bar and 298 K. Its cell reaction is",
    r"\[\mathrm{H_2(g) + \tfrac{1}{2}O_2(g) \rightarrow H_2O(l)}.\]",
    r"The work derived from the cell on the consumption of \(1.0 \times 10^{-3}\) mol of \(\mathrm{H_2(g)}\) is used to compress 1.00 mol of a monoatomic ideal gas in a thermally insulated container. What is the change in the temperature (in K) of the ideal gas?",
    "The standard reduction potentials for the two half-cells are given below.",
    r"\(\mathrm{O_2(g) + 4H^+(aq) + 4e^- \rightarrow 2H_2O(l)},\quad E^0 = 1.23\) V,",
    r"\(\mathrm{2H^+(aq) + 2e^- \rightarrow H_2(g)},\quad E^0 = 0.00\) V.",
    r"Use \(F = 96500\ \mathrm{C\ mol^{-1}}\), \(R = 8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}\)."),
  [],
  {"value": 13.32, "tolerance": 0.01},
  p(r"For given reaction \(\mathrm{H_2(g) + \tfrac{1}{2}O_2(g) \xrightarrow{2e^-} H_2O(l)}\), \(E^\circ = 1.23\) V",
    r"\(\Delta G^\circ = -nFE^\circ_{cell} = [-2 \times 96500 \times 1.23] \times 1 \times 10^{-3} \times 0.7 = -166.173\) J",
    r"\(W = 166.173\) J",
    r"\(W = \frac{nR\Delta T}{\gamma - 1}\)",
    r"\(166.173 = \frac{1 \times 8.314 \times \Delta T}{\left(\frac{5}{3} - 1\right)} = \frac{8.314 \times 3}{2}\Delta T\)",
    r"\(\Delta T = \frac{166.173 \times 2}{8.314 \times 3} = 13.32\)"))

at(14)

q(16, "Some Basic Concepts of Chemistry",
  p("Aluminium reacts with sulfuric acid to form aluminium sulfate and hydrogen. What is the volume of hydrogen gas in liters (L) produced at 300 K and 1.0 atm pressure, when 5.4 g of aluminium and 50.0 mL of 5.0 M sulfuric acid are combined for the reaction?",
    r"(Use molar mass of aluminium as 27.0 g mol<sup>&minus;1</sup>, \(R = 0.082\) atm L mol<sup>&minus;1</sup> K<sup>&minus;1</sup>)"),
  [],
  {"value": 6.15, "tolerance": 0.01},
  p(r"\(\mathrm{2Al + 3H_2SO_4 \longrightarrow Al_2(SO_4)_3 + 3H_2}\)",
    r"\(\frac{5.4}{27} = 0.2\) mole, \(\quad \frac{50 \times 5}{1000} = 0.25\) mole (limiting reagent)",
    r"\(\therefore\) 0.25 mole \(\mathrm{H_2}\) is formed",
    r"\(PV = nRT\)",
    r"\(V = \frac{nRT}{P} = \frac{0.25 \times 0.082 \times 300}{1\ \mathrm{atm}} = 6.15\) litre"))

q(17, "Structure of Atom",
  p(r"\(^{238}_{92}\mathrm{U}\) is known to undergo radioactive decay to form \(^{206}_{82}\mathrm{Pb}\) by emitting alpha and beta particles. A rock initially contained \(68 \times 10^{-6}\) g of \(^{238}_{92}\mathrm{U}\). If the number of alpha particles that it would emit during its radioactive decay of \(^{238}_{92}\mathrm{U}\) to \(^{206}_{82}\mathrm{Pb}\) in three half-lives is \(Z \times 10^{18}\), then what is the value of Z ?"),
  [],
  {"value": 1.2, "tolerance": 0.01},
  p(r"\(^{238}_{92}\mathrm{U} \longrightarrow\ ^{206}_{82}\mathrm{Pb} + 8\ ^{4}_{2}\mathrm{He} + 6\ ^{0}_{-1}\beta\)",
    r"\(0.286 \times 10^{-6}\) mole",
    r"\([0.286 \times 10^{-6} \times N_a] = 0.286 \times 6.02 \times 10^{17} = 1.72 \times 10^{17}\)",
    "After 3 half lives",
    r"\(N = \frac{N_0}{(2)^3} = \frac{1.72 \times 10^{17}}{8} = 0.215 \times 10^{17}\)",
    "So, no. of molecule of uranium decayed",
    r"\(= [1.72 - 0.215] \times 10^{17} = 1.5 \times 10^{17}\)",
    r"So No. of \(\alpha\) particle produced \(= 8 \times 1.5 \times 10^{17} = 12 \times 10^{17} = 1.2 \times 10^{18}\)"))

at(15)

q(18, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In the following reaction, compound Q is obtained from compound P via an ionic intermediate.",
    img(18, 15, (170, 535, 720, 715), "compound P, a benzene ring with CO2CH3 between two C6H5 groups and a third C6H5 para to it, treated with conc. H2SO4 to give Q, a colored compound"),
    "What is the degree of unsaturation of Q?"),
  [],
  {"value": 18, "tolerance": 0},
  p(img(18, 15, (170, 785, 890, 985), "the ester P in conc. H2SO4 forms an acylium ion, which attacks the neighbouring phenyl ring to close a five-membered ring giving the fluorenone Q")))

paper.save()
