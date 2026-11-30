"""JEE Advanced 2011 Paper 2, Chemistry (Q1 - Q20 as printed), from the official archived paper.

Skipped (matrix-match grid, no options): Q19, Q20.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "General Principles and Processes of Isolation of Elements",
  p(r"Oxidation states of the metal in the minerals haematite and magnetite, respectively, are"),
  opts("II, III in haematite and III in magnetite", "II, III in haematite and II in magnetite",
       "II in haematite and II, III in magnetite", "III in haematite and II, III in magnetite"),
  ["D"], None)

q(2, "Coordination Compounds",
  p(r"Among the following complexes (<b>K</b>&ndash;<b>P</b>),",
    r"\(\mathrm{K_3[Fe(CN)_6]}\) (<b>K</b>), \(\mathrm{[Co(NH_3)_6]Cl_3}\) (<b>L</b>), \(\mathrm{Na_3[Co(oxalate)_3]}\) (<b>M</b>), \(\mathrm{[Ni(H_2O)_6]Cl_2}\) (<b>N</b>), \(\mathrm{K_2[Pt(CN)_4]}\) (<b>O</b>) and \(\mathrm{[Zn(H_2O)_6](NO_3)_2}\) (<b>P</b>)",
    "the diamagnetic complexes are"),
  opts("K, L, M, N", "K, M, O, P", "L, M, O, P", "L, M, N, O"),
  ["C"], None)

q(3, "Equilibrium",
  p(r"Passing \(\mathrm{H_2S}\) gas into a mixture of \(\mathrm{Mn^{2+}}\), \(\mathrm{Ni^{2+}}\), \(\mathrm{Cu^{2+}}\) and \(\mathrm{Hg^{2+}}\) ions in an acidified aqueous solution precipitates"),
  opts("CuS and HgS", "MnS and CuS", "MnS and NiS", "NiS and HgS"),
  ["A"], None)

q(4, "Electrochemistry",
  p(r"Consider the following cell reaction:",
    r"\(\mathrm{2Fe(s) + O_2(g) + 4H^+(aq) \rightarrow 2Fe^{2+}(aq) + 2H_2O(l)}\) &nbsp;&nbsp; \(E^\circ = 1.67\) V",
    r"At \(\mathrm{[Fe^{2+}]} = 10^{-3}\) M, \(P(\mathrm{O_2}) = 0.1\) atm and pH = 3, the cell potential at 25 &deg;C is"),
  opts("1.47 V", "1.77 V", "1.87 V", "1.57 V"),
  ["D"], None)

at(2)

q(5, "Solutions",
  p(r"The freezing point (in &deg;C) of a solution containing 0.1 g of \(\mathrm{K_3[Fe(CN)_6]}\) (Mol. Wt. 329) in 100 g of water (\(K_f = 1.86\) K kg \(\mathrm{mol^{-1}}\)) is"),
  opts(r"\(-2.3 \times 10^{-2}\)", r"\(-5.7 \times 10^{-2}\)", r"\(-5.7 \times 10^{-3}\)", r"\(-1.2 \times 10^{-2}\)"),
  ["A"], None)

q(6, "Amines",
  p(r"Amongst the compounds given, the one that would form a brilliant colored dye on treatment with \(\mathrm{NaNO_2}\) in dil. HCl followed by addition to an alkaline solution of &beta;-naphthol is"),
  opts(img(6, 2, (200, 415, 460, 555), "N,N-dimethylaniline, C6H5-N(CH3)2"),
       img(6, 2, (640, 415, 890, 555), "N-methylaniline, C6H5-NHCH3"),
       img(6, 2, (195, 570, 485, 720), "p-toluidine, 4-methylaniline"),
       img(6, 2, (640, 580, 890, 720), "benzylamine, C6H5-CH2NH2")),
  ["C"], None)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product of the following reaction is",
    img(7, 2, (450, 795, 800, 930), "3,4-dihydro-2H-pyran (a six-membered ring with one oxygen and one C=C next to it) reacting with RCH2OH and anhydrous H+")),
  opts("a hemiacetal", "an acetal", "an ether", "an ester"),
  ["B"], None)

q(8, "Biomolecules",
  p(r"The following carbohydrate is",
    img(8, 2, (480, 1090, 790, 1260), "a pyranose ring drawn in chair form with OH, H and HO substituents and a CH2OH group, with OH at the anomeric carbon")),
  opts("a ketohexose", "an aldohexose", r"an &alpha;-furanose", r"an &alpha;-pyranose"),
  ["B"], None)

at(3)

q(9, "Redox Reactions", 
  p(r"Reduction of the metal centre in aqueous permanganate ion involves"),
  opts("3 electrons in neutral medium", "5 electrons in neutral medium", "3 electrons in alkaline medium", "5 electrons in acidic medium"),
  ["A", "C", "D"], None, multi=True)

q(10, "Equilibrium",
  p(r"The equilibrium",
    r"\(\mathrm{2Cu^{I} \rightleftharpoons Cu^{0} + Cu^{II}}\)",
    r"in aqueous medium at 25 &deg;C shifts towards the left in the presence of"),
  opts(r"\(\mathrm{NO_3^-}\)", r"\(\mathrm{Cl^-}\)", r"\(\mathrm{SCN^-}\)", r"\(\mathrm{CN^-}\)"),
  ["B", "C", "D"], None, multi=True)

at(4)

q(11, "Chemical Kinetics",
  p(r"For the first order reaction",
    r"\(\mathrm{2N_2O_5(g) \rightarrow 4NO_2(g) + O_2(g)}\)"),
  opts("the concentration of the reactant decreases exponentially with time.",
       "the half-life of the reaction decreases with increasing temperature.",
       "the half-life of the reaction depends on the initial concentration of the reactant.",
       "the reaction proceeds to 99.6 % completion in eight half-life duration."),
  ["A", "B", "D"], None, multi=True)

q(12, "Polymers",
  p(r"The correct functional group X and the reagent/reaction conditions Y in the following scheme are",
    img(12, 4, (225, 535, 985, 715), "scheme: X-(CH2)4-X, with (i) Y and (ii) HOOC-(CH2)4-COOH, heat, gives a condensation polymer")),
  opts(r"X = \(\mathrm{COOCH_3}\), Y = \(\mathrm{H_2}\)/Ni/heat", r"X = \(\mathrm{CONH_2}\), Y = \(\mathrm{H_2}\)/Ni/heat",
       r"X = \(\mathrm{CONH_2}\), Y = \(\mathrm{Br_2}\)/NaOH", r"X = CN, Y = \(\mathrm{H_2}\)/Ni/heat"),
  ["C", "D"], None, multi=True)

at(5)

q(13, "The p-Block Elements",
  p(r"Among the following, the number of compounds that can react with \(\mathrm{PCl_5}\) to give \(\mathrm{POCl_3}\) is",
    r"\(\mathrm{O_2}\), \(\mathrm{CO_2}\), \(\mathrm{SO_2}\), \(\mathrm{H_2O}\), \(\mathrm{H_2SO_4}\), \(\mathrm{P_4O_{10}}\)"),
  [], {"value": 4, "tolerance": 0}, None)

q(14, "Coordination Compounds",
  p(r"The volume (in mL) of 0.1 M \(\mathrm{AgNO_3}\) required for complete precipitation of chloride ions present in 30 mL of 0.01 M solution of \(\mathrm{[Cr(H_2O)_5Cl]Cl_2}\), as silver chloride is close to"),
  [], {"value": 6, "tolerance": 0}, None)

q(15, "Equilibrium",
  p(r"In 1 L saturated solution of AgCl [\(K_{sp}\)(AgCl) = \(1.6 \times 10^{-10}\)], 0.1 mol of CuCl [\(K_{sp}\)(CuCl) = \(1.0 \times 10^{-6}\)] is added. The resultant concentration of \(\mathrm{Ag^+}\) in the solution is \(1.6 \times 10^{-x}\). The value of &ldquo;x&rdquo; is"),
  [], {"value": 7, "tolerance": 0}, None)

q(16, "The Solid State",
  p(r"The number of hexagonal faces that are present in a truncated octahedron is"),
  [], {"value": 8, "tolerance": 0}, None)

q(17, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The maximum number of isomers (including stereoisomers) that are possible on mono-chlorination of the following compound, is",
    img(17, 5, (465, 930, 725, 1043), "3-methylpentane drawn as a central carbon bearing CH3, H, CH2CH3 and CH2CH3")),
  [], {"value": 8, "tolerance": 0}, None)

q(18, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The total number of contributing structures showing hyperconjugation (involving C-H bonds) for the following carbocation is",
    img(18, 5, (480, 1145, 705, 1310), "carbocation: a positively charged carbon bearing a CH3 group, a CH2CH3 group and a cyclohexyl ring")),
  [], {"value": 6, "tolerance": 0}, None)

paper.save()
