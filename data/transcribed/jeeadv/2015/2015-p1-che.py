"""JEE Advanced 2015 Paper 1, Chemistry (Q21 - Q40 as printed), from the official paper with its printed answers; solutions from Resonance's whole-paper solutions.

Skipped (matrix-match grid, no options): Q39, Q40.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(13)

q(21, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The total number of stereoisomers that can exist for <b>M</b> is",
    img(21, 13, (190, 545, 340, 695), "bicyclic ketone M: a bridged ring with a gem-dimethyl bridge, a methyl group on a bridgehead and a C=O group")),
  [], {"value": 2, "tolerance": 0},
  p("Total number of stereoisomers = 2",
    img(21, 24, (140, 1120, 460, 1300), "the d form of M with its mirror image", src="sol"),
    "This molecule cannot show geometrical isomerism, so only its mirror image is the other stereoisomer (a d + \\(\\ell\\) pair)."))

q(22, "Alcohols, Phenols and Ethers",
  p("The number of resonance structures for <b>N</b> is",
    img(22, 13, (180, 755, 520, 835), "2-naphthol treated with NaOH gives N")),
  [], {"value": 9, "tolerance": 0},
  p(img(22, 25, (140, 630, 1000, 1000), "2-naphthoxide ion N and its nine resonance structures", src="sol")))

q(23, "Chemical Bonding and Molecular Structure",
  p(r"The total number of lone pairs of electrons in \(\mathrm{N_2O_3}\) is"),
  [], {"value": 8, "tolerance": 0},
  p(img(23, 25, (140, 1125, 290, 1215), "Lewis structure of N2O3: O=N-N(=O)->O with lone pairs on each oxygen", src="sol")))

q(24, "Coordination Compounds",
  p(r"For the octahedral complexes of \(\mathrm{Fe^{3+}}\) in \(\mathrm{SCN^-}\) (thiocyanato-S) and in \(\mathrm{CN^-}\) ligand environments, the difference between the spin-only magnetic moments in Bohr magnetons (when approximated to the nearest integer) is",
    "[Atomic number of Fe = 26]"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{SCN^-}\) is a weak field ligand whereas \(\mathrm{CN^-}\) is a strong field ligand.",
    r"\([\mathrm{Fe(SCN)_6}]^{3-}\): \(\mathrm{Fe^{3+}} = 3d^5\) with five unpaired electrons (\(sp^3d^2\) hybridisation). Spin-only magnetic moment \(= \sqrt{5(5+2)} = \sqrt{35}\) BM.",
    r"\([\mathrm{Fe(CN)_6}]^{3-}\): \(\mathrm{Fe^{3+}} = 3d^5\) with one unpaired electron (\(d^2sp^3\) hybridisation). Spin-only magnetic moment \(= \sqrt{1(1+2)} = \sqrt{3}\) BM.",
    r"Difference \(= \sqrt{35} - \sqrt{3} \simeq 4\)"))

at(14)

q(25, "Chemical Bonding and Molecular Structure",
  p(r"Among the triatomic molecules/ions, \(\mathrm{BeCl_2}\), \(\mathrm{N_3^-}\), \(\mathrm{N_2O}\), \(\mathrm{NO_2^+}\), \(\mathrm{O_3}\), \(\mathrm{SCl_2}\), \(\mathrm{ICl_2^-}\), \(\mathrm{I_3^-}\) and \(\mathrm{XeF_2}\), the total number of linear molecule(s)/ion(s) where the hybridization of the central atom does not have contribution from the \(d\)-orbital(s) is",
    "[Atomic number : S = 16, Cl = 17, I = 53 and Xe = 54]"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{Cl-Be-Cl}\) (sp), \(\mathrm{\overset{-}{N}=\overset{+}{N}=N}\) (sp), \(\mathrm{N\equiv N \rightarrow O}\) (sp), \(\mathrm{O=\overset{+}{N}=O}\) (sp).",
    r"\(\mathrm{ICl_2^-}\), \(\mathrm{I_3^-}\) and \(\mathrm{XeF_2}\) are also linear but their central atoms use \(sp^3d\) hybridisation, and \(\mathrm{O_3}\), \(\mathrm{SCl_2}\) are bent. So the answer is 4."))

q(26, "Structure of Atom",
  p(r"Not considering the electronic spin, the degeneracy of the second excited state (\(n = 3\)) of H atom is 9, while the degeneracy of the second excited state of \(\mathrm{H^-}\) is"),
  [], {"value": 3, "tolerance": 0},
  p(r"The energy order of orbitals of H is decided by the principal quantum number \(n\) only, while that of \(\mathrm{H^-}\) is decided by the \((n + \ell)\) rule.",
    r"\(\mathrm{H^-} = 1s^2 2s^0 2p^0\). Its second excited state is \(2p\), and the degeneracy of \(2p\) is 3."))

q(27, "Electrochemistry",
  p(r"All the energy released from the reaction \(\mathrm{X \rightarrow Y}\), \(\Delta_r G^0 = -193\ \mathrm{kJ\ mol^{-1}}\) is used for oxidizing \(\mathrm{M^+}\) as \(\mathrm{M^+ \rightarrow M^{3+} + 2e^-}\), \(E^0 = -0.25\) V.",
    r"Under standard conditions, the number of moles of \(\mathrm{M^+}\) oxidized when <b>one</b> mole of X is converted to Y is",
    r"[\(F = 96500\ \mathrm{C\ mol^{-1}}\)]"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{M^+ \rightarrow M^{3+} + 2e^-}\)",
    r"\(\Delta G^0 = -nFE^0\) for 1 mole of \(\mathrm{M^+}\) \(= -2 \times 96500 \times (-0.25)\) J \(= +48250\) J/mol \(= 48.25\) kJ/mol",
    r"Energy released by conversion of 1 mole of X to Y \(= 193\) kJ",
    r"Hence moles of \(\mathrm{M^+}\) oxidised \(= \frac{193}{48.25} = 4\)"))

q(28, "Coordination Compounds",
  p(r"If the freezing point of a 0.01 molal aqueous solution of a cobalt(III) chloride-ammonia complex (which behaves as a strong electrolyte) is \(-0.0558\,^\circ\mathrm{C}\), the number of chloride(s) in the coordination sphere of the complex is",
    r"[\(K_f\) of water = 1.86 K kg \(\mathrm{mol^{-1}}\)]"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\Delta T_f = K_f \times i \times m\)",
    r"\(0.0558 = 1.86 \times i \times 0.01 \Rightarrow i = 3\)",
    r"The complex behaves as a strong electrolyte (\(\alpha = 100\%\)), so it gives 3 particles per formula unit: the complex is \([\mathrm{Co(NH_3)_5Cl}]\mathrm{Cl_2}\).",
    r"Number of \(\mathrm{Cl^-}\) ions in the coordination sphere = 1"))

at(15)

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Compound(s) that on hydrogenation produce(s) optically inactive compound(s) is(are)"),
  opts(img(29, 15, (240, 575, 420, 655), "(A) CH3-CH=CH-CH(Br)CH3 with the H and Br on the stereocentre shown by wedge and hash"),
       img(29, 15, (675, 585, 850, 650), "(B) CH2=CH-CH(Br)CH2CH3 with H wedge and Br hash"),
       img(29, 15, (230, 670, 400, 765), "(C) CH2=C(CH3)-CH(Br)CH3 with H wedge and Br hash"),
       img(29, 15, (675, 690, 850, 750), "(D) CH2=CH-CH(Br)CH2CH3 with Br wedge and H hash")),
  ["B", "D"],
  p(img(29, 29, (140, 420, 830, 1320), "hydrogenation (Ni/H2) of each of A to D: A and C give optically active products; B and D both give 3-bromopentane, which is optically inactive", src="sol")),
  multi=True)

q(30, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product of the following reaction is",
    img(30, 15, (460, 825, 845, 945), "2-(3-oxopentyl)cyclohexanone treated with i. KOH, H2O then ii. H+, heat")),
  opts(img(30, 15, (230, 950, 400, 1060), "bicyclic enone with a methyl group on the double bond carbon next to C=O"),
       img(30, 15, (670, 950, 830, 1060), "bicyclic ketone with a methyl group and no double bond drawn"),
       img(30, 15, (230, 1085, 420, 1190), "spiro cyclobutane product with an ethylidene group and C=O"),
       img(30, 15, (670, 1070, 870, 1175), "fused cyclobutene bearing a propanoyl group")),
  ["A"],
  p(img(30, 30, (140, 690, 820, 1075), "intramolecular aldol condensation: enolate of the side-chain ketone attacks the ring C=O, then dehydration gives the bicyclic enone", src="sol")))

at(16)

q(31, "Hydrocarbons",
  p("In the following reaction, the major product is",
    img(31, 16, (190, 225, 540, 295), "isoprene (2-methylbuta-1,3-diene) with 1 equivalent HBr")),
  opts(img(31, 16, (240, 310, 400, 420), "CH2=C(CH3)-CH(Br)-CH3"),
       img(31, 16, (680, 335, 810, 420), "(CH3)2C(Br)-CH=CH2"),
       img(31, 16, (240, 450, 420, 530), "CH2=C(CH3)-CH2-CH2Br"),
       img(31, 16, (680, 450, 850, 530), "CH3-C(CH3)=CH-CH2Br")),
  ["D"],
  p(img(31, 31, (140, 540, 890, 870), "protonation of the terminal CH2 gives an allylic tertiary cation stabilised by resonance; Br- adds at the primary allylic carbon to give the major product at room temperature", src="sol")))

q(32, "Biomolecules",
  p("The structure of D-(+)-glucose is",
    img(32, 16, (190, 605, 310, 780), "Fischer projection of D-(+)-glucose: CHO, H-OH, HO-H, H-OH, H-OH, CH2OH"),
    "The structure of L-(−)-glucose is"),
  opts(img(32, 16, (240, 845, 370, 1020), "Fischer projection: HO-H, H-OH, HO-H, HO-H"),
       img(32, 16, (455, 845, 585, 1020), "Fischer projection: H-OH, HO-H, H-OH, HO-H"),
       img(32, 16, (680, 840, 810, 1020), "Fischer projection: HO-H, HO-H, H-OH, HO-H"),
       img(32, 16, (915, 845, 1045, 1025), "Fischer projection: HO-H, HO-H, HO-H, H-OH")),
  ["A"],
  p("L-(−)-glucose is the mirror image of D-(+)-glucose, so every \\(-\\mathrm{OH}\\) is on the opposite side:",
    img(32, 32, (210, 760, 410, 950), "Fischer projection of L-glucose: HO-H, H-OH, HO-H, HO-H, CH2OH at the bottom", src="sol")))

at(17)

q(33, "Amines",
  p("The major product of the reaction is",
    img(33, 17, (170, 230, 590, 315), "amino acid with a CO2H group and NH2 on a wedge bond, treated with NaNO2, aqueous HCl at 0 C")),
  opts(img(33, 17, (230, 340, 410, 415), "product A: NH2 group at the chain end with OH on a hash bond"),
       img(33, 17, (670, 335, 860, 410), "product B: CO2H with OH on a hash bond"),
       img(33, 17, (230, 445, 420, 515), "product C: CO2H with OH on a wedge bond"),
       img(33, 17, (670, 440, 850, 510), "product D: NH2 group with OH on a wedge bond")),
  ["C"],
  p("Treating with nitrous acid (diazotisation) gives a hydroxyl group in the place of the amino group. The reaction occurs stereospecifically with retention of configuration (neighbouring group participation by the carboxyl group).",
    img(33, 33, (140, 180, 800, 650), "diazotisation of the amino acid; the carboxyl oxygen displaces N2 from the back, then water attacks from the front, giving the hydroxy acid with the OH on the same wedge as the original NH2", src="sol")))

q(34, "The d- and f-Block Elements",
  p(r"The correct statement(s) about \(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{3+}}\) is(are)",
    "[Atomic numbers of Cr = 24 and Mn = 25]"),
  opts(r"\(\mathrm{Cr^{2+}}\) is a reducing agent",
       r"\(\mathrm{Mn^{3+}}\) is an oxidizing agent",
       r"Both \(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{3+}}\) exhibit \(d^4\) electronic configuration",
       r"When \(\mathrm{Cr^{2+}}\) is used as a reducing agent, the chromium ion attains \(d^5\) electronic configuration"),
  ["A", "B", "C"],
  p(r"\(\mathrm{Cr^{2+} + Mn^{3+} \rightleftharpoons Cr^{3+} + Mn^{2+}}\)",
    r"\(\mathrm{Cr^{2+}}\) is a reducing agent, \(\mathrm{Mn^{3+}}\) is an oxidising agent, and both \(\mathrm{Cr^{2+}}\) and \(\mathrm{Mn^{3+}}\) exhibit \(d^4\) electronic configuration."),
  multi=True)

q(35, "General Principles and Processes of Isolation of Elements",
  p("Copper is purified by electrolytic refining of blister copper. The correct statement(s) about this process is (are)"),
  opts("Impure Cu strip is used as cathode",
       r"Acidified aqueous \(\mathrm{CuSO_4}\) is used as electrolyte",
       "Pure Cu deposits at cathode",
       "Impurities settle as anode-mud"),
  ["B", "C", "D"],
  p(r"Impure Cu is used as the anode and pure Cu is deposited at the cathode. The electrolyte is an acidified solution of \(\mathrm{CuSO_4}\). Impurities settle as anode mud."),
  multi=True)

q(36, "The d- and f-Block Elements",
  p(r"\(\mathrm{Fe^{3+}}\) is reduced to \(\mathrm{Fe^{2+}}\) by using"),
  opts(r"\(\mathrm{H_2O_2}\) in presence of NaOH",
       r"\(\mathrm{Na_2O_2}\) in water",
       r"\(\mathrm{H_2O_2}\) in presence of \(\mathrm{H_2SO_4}\)",
       r"\(\mathrm{Na_2O_2}\) in presence of \(\mathrm{H_2SO_4}\)"),
  ["A", "B"],
  None,
  multi=True,
  note="Resonance's answer: C and D (its solution says Fe3+ is precipitated as Fe(OH)3 in basic medium). The official answer printed in the paper, A and B, is kept: H2O2 acts as a reducing agent in basic medium (reducing Fe3+ to Fe2+), and Na2O2 in water gives NaOH and H2O2.")

at(18)

q(37, "Equilibrium",
  p(r"The %yield of ammonia as a function of time in the reaction",
    r"\(\mathrm{N_2}(g) + 3\mathrm{H_2}(g) \rightleftharpoons 2\mathrm{NH_3}(g)\), \(\Delta H \lt 0\)",
    r"at \((P, T_1)\) is given below.",
    img(37, 18, (470, 300, 780, 535), "% yield of ammonia against time at T1: a curve rising and levelling off"),
    r"If this reaction is conducted at \((P, T_2)\), with \(T_2 \gt T_1\), the %yield of ammonia as a function of time is represented by"),
  opts(img(37, 18, (255, 625, 570, 850), "T2 curve rises faster and levels off at the same yield as T1"),
       img(37, 18, (700, 625, 990, 850), "T2 curve rises faster initially but levels off below the T1 curve"),
       img(37, 18, (255, 880, 570, 1110), "T2 curve rises more slowly and levels off below T1"),
       img(37, 18, (700, 870, 1010, 1110), "T2 curve rises faster and levels off above the T1 curve")),
  ["B"],
  p(r"Initially, on increasing the temperature the rate of reaction increases, so the %yield rises faster with time. But at equilibrium the %yield at the higher temperature (\(T_2\)) is less than at \(T_1\), because the reaction is exothermic. The graph is therefore:",
    img(37, 35, (140, 250, 350, 460), "T2 curve rises faster than T1 but levels off lower", src="sol")))

q(38, "The Solid State",
  p(r"If the unit cell of a mineral has cubic close packed (ccp) array of oxygen atoms with \(m\) fraction of octahedral holes occupied by aluminium ions and \(n\) fraction of tetrahedral holes occupied by magnesium ions, \(m\) and \(n\), respectively, are"),
  opts(r"\(\frac{1}{2}, \frac{1}{8}\)", r"\(1, \frac{1}{4}\)", r"\(\frac{1}{2}, \frac{1}{2}\)", r"\(\frac{1}{4}, \frac{1}{8}\)"),
  ["A"],
  p(r"In ccp there are 4 \(\mathrm{O^{2-}}\) ions, so the total negative charge is \(-8\).",
    r"Let the number of \(\mathrm{Al^{3+}}\) ions be \(x\) and of \(\mathrm{Mg^{2+}}\) ions be \(y\). Total positive charge \(= 3x + 2y = 8\), which is satisfied only by \(x = 2\), \(y = 1\).",
    r"Octahedral holes = 4, so \(m = \frac{2}{4} = \frac{1}{2}\). Tetrahedral holes = 8, so \(n = \frac{1}{8}\).",
    "Hence the answer is (A)."))

paper.save()
