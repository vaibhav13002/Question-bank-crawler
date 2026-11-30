"""JEE Advanced 2014 Paper 2, Chemistry (Q21 - Q40 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(13)

q(21, "Alcohols, Phenols and Ethers",
  p(r"The acidic hydrolysis of ether (<b>X</b>) shown below is fastest when",
    img(21, 13, (340, 500, 900, 740), "ether X, a trityl ether Ph3C-OR, hydrolysed with acid to triphenylmethanol Ph3C-OH and ROH")),
  opts("one phenyl group is replaced by a methyl group.", r"one phenyl group is replaced by a <i>para</i>-methoxyphenyl group.",
       r"two phenyl groups are replaced by two <i>para</i>-methoxyphenyl groups.", r"no structural change is made to <b>X</b>."),
  ["C"], None)

at(14)

q(22, "Hydrocarbons",
  p("Isomers of hexane, based on their branching, can be divided into three distinct classes as shown in the figure.",
    img(22, 14, (200, 255, 1000, 345), "three classes of hexane isomers: I, 2,3-dimethylbutane and 2,2-dimethylbutane; II, 2-methylpentane and 3-methylpentane; III, n-hexane"),
    "The correct order of their boiling point is"),
  opts("I &gt; II &gt; III", "III &gt; II &gt; I", "II &gt; III &gt; I", "III &gt; I &gt; II"),
  ["B"], None)

at(15)

q(23, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product in the following reaction is",
    img(23, 15, (350, 255, 840, 340), "5-chloropentan-2-one treated with 1. CH3MgBr, dry ether, 0 C, then 2. aqueous acid")),
  opts(img(23, 15, (140, 420, 360, 500), "hexan-2-one"),
       img(23, 15, (140, 555, 340, 650), "2-methylpent-4-en-2-ol"),
       img(23, 15, (140, 715, 275, 790), "2-methylenetetrahydrofuran"),
       img(23, 15, (140, 850, 275, 930), "2,2-dimethyltetrahydrofuran")),
  ["D"], None)

q(24, "Hydrogen",
  p(r"Hydrogen peroxide in its reaction with \(\mathrm{KIO_4}\) and \(\mathrm{NH_2OH}\) respectively, is acting as a"),
  opts("reducing agent, oxidising agent", "reducing agent, reducing agent", "oxidising agent, oxidising agent", "oxidising agent, reducing agent"),
  ["A"], None)

at(16)

q(25, "The p-Block Elements",
  p(r"The product formed in the reaction of \(\mathrm{SOCl_2}\) with white phosphorous is"),
  opts(r"\(\mathrm{PCl_3}\)", r"\(\mathrm{SO_2Cl_2}\)", r"\(\mathrm{SCl_2}\)", r"\(\mathrm{POCl_3}\)"),
  ["A"], None)

q(26, "The p-Block Elements",
  p("Under ambient conditions, the total number of gases released as products in the final step of the reaction scheme shown below is",
    img(26, 16, (270, 675, 960, 985), "XeF6 on complete hydrolysis gives P plus another product; P in OH-/H2O gives Q; Q undergoes slow disproportionation in OH-/H2O to give products")),
  opts("0", "1", "2", "3"),
  ["C"], None)

at(17)

q(27, "Practical Chemistry",
  p(r"For the identification of \(\beta\)-naphthol using dye test, it is necessary to use"),
  opts(r"dichloromethane solution of \(\beta\)-naphthol.", r"acidic solution of \(\beta\)-naphthol.",
       r"neutral solution of \(\beta\)-naphthol.", r"alkaline solution of \(\beta\)-naphthol."),
  ["D"], None)

q(28, "Chemical Kinetics",
  p(r"For the elementary reaction <b>M</b> \(\rightarrow\) <b>N</b>, the rate of disappearance of <b>M</b> increases by a factor of 8 upon doubling the concentration of <b>M</b>. The order of the reaction with respect to <b>M</b> is"),
  opts("4", "3", "2", "1"),
  ["B"], None)

q(29, "Thermodynamics",
  p("For the process", r"\[\mathrm{H_2O}\ (l) \rightarrow \mathrm{H_2O}\ (g)\]",
    r"at \(T = 100^\circ\mathrm{C}\) and 1 atmosphere pressure, the correct choice is"),
  opts(r"\(\Delta S_{\text{system}} \gt 0\) and \(\Delta S_{\text{surroundings}} \gt 0\)",
       r"\(\Delta S_{\text{system}} \gt 0\) and \(\Delta S_{\text{surroundings}} \lt 0\)",
       r"\(\Delta S_{\text{system}} \lt 0\) and \(\Delta S_{\text{surroundings}} \gt 0\)",
       r"\(\Delta S_{\text{system}} \lt 0\) and \(\Delta S_{\text{surroundings}} \lt 0\)"),
  ["B"], None)

at(18)

q(30, "Chemical Bonding and Molecular Structure",
  p(r"Assuming <i>2s-2p</i> mixing is <b>NOT</b> operative, the paramagnetic species among the following is"),
  opts(r"\(\mathrm{Be_2}\)", r"\(\mathrm{B_2}\)", r"\(\mathrm{C_2}\)", r"\(\mathrm{N_2}\)"),
  ["C"], None)

at(19)

SCHEME = "Scheme-1: alkyne M, HO-CH2CH2-C&equiv;CH, treated with 1. NaNH2 (excess), 2. CH3CH2I (1 equivalent), 3. CH3I (1 equivalent), 4. H2, Lindlar's catalyst to give X. Scheme-2: alkyne N, treated with 1. NaNH2 (2 equivalent), 2. a bromo-alcohol, 3. H3O+ (mild), 4. H2, Pd/C, 5. CrO3 to give Y"
PARA1 = lambda no: p("Schemes <b>1</b> and <b>2</b> describe sequential transformation of alkynes <b>M</b> and <b>N</b>. Consider only the <b>major products</b> formed in each step for both the schemes.",
    img(no, 19, (230, 430, 1000, 970), SCHEME))

q(31, "Hydrocarbons",
  PARA1(31) + p("The product <b>X</b> is"),
  opts(img(31, 19, (140, 1080, 340, 1190), "H3CO-CH2CH2-CH=CH-CH2CH3 with the two H on the same side (cis)"),
       img(31, 19, (140, 1250, 340, 1385), "H3CO-CH2CH2-CH=CH-CH2CH3 with the two H on opposite sides (trans)"),
       img(31, 20, (140, 155, 360, 265), "CH3CH2O-CH2CH2-CH=CH-CH3 with the two H on the same side (cis)"),
       img(31, 20, (140, 325, 360, 440), "CH3CH2O-CH2CH2-CH=CH-CH3 with the two H on opposite sides (trans)")),
  ["A"], None)

at(20)

q(32, "Hydrocarbons",
  PARA1(32) + p(r"The correct statement with respect to product <b>Y</b> is"),
  opts(r"It gives a positive Tollens test and is a functional isomer of <b>X</b>.",
       r"It gives a positive Tollens test and is a geometrical isomer of <b>X</b>.",
       r"It gives a positive iodoform test and is a functional isomer of <b>X</b>.",
       r"It gives a positive iodoform test and is a geometrical isomer of <b>X</b>."),
  ["C"], None)

at(21)

PARA2 = lambda no: p(r"An aqueous solution of metal ion <b>M1</b> reacts separately with reagents <b>Q</b> and <b>R</b> in excess to give tetrahedral and square planar complexes, respectively. An aqueous solution of another metal ion <b>M2</b> always forms tetrahedral complexes with these reagents. Aqueous solution of <b>M2</b> on reaction with reagent <b>S</b> gives white precipitate which dissolves in excess of <b>S</b>. The reactions are summarized in the scheme given below:",
    img(no, 21, (240, 340, 990, 745), "Scheme: M1 with excess Q gives a tetrahedral complex and with excess R gives a square planar complex; M2 with excess Q or excess R gives tetrahedral complexes; M2 with a stoichiometric amount of S gives a white precipitate which dissolves in excess S"))

q(33, "Coordination Compounds",
  PARA2(33) + p(r"<b>M1, Q</b> and <b>R</b>, respectively are"),
  opts(r"\(\mathrm{Zn^{2+}}\), KCN and HCl", r"\(\mathrm{Ni^{2+}}\), HCl and KCN", r"\(\mathrm{Cd^{2+}}\), KCN and HCl", r"\(\mathrm{Co^{2+}}\), HCl, and KCN"),
  ["B"], None)

at(22)

q(34, "Practical Chemistry",
  PARA2(34) + p("Reagent <b>S</b> is"),
  opts(r"\(\mathrm{K_4[Fe(CN)_6]}\)", r"\(\mathrm{Na_2HPO_4}\)", r"\(\mathrm{K_2CrO_4}\)", "KOH"),
  ["D"], None)

at(23)

PARA3 = lambda no: p(r"<b>X</b> and <b>Y</b> are two volatile liquids with molar weights of \(10\ \mathrm{g\ mol^{-1}}\) and \(40\ \mathrm{g\ mol^{-1}}\) respectively. Two cotton plugs, one soaked in <b>X</b> and the other soaked in <b>Y</b>, are simultaneously placed at the ends of a tube of length <b>L</b> = 24 cm, as shown in the figure. The tube is filled with an inert gas at 1 atmosphere pressure and a temperature of 300 K. Vapours of <b>X</b> and <b>Y</b> react to form a product which is first observed at a distance <b>d</b> cm from the plug soaked in <b>X</b>. Take <b>X</b> and <b>Y</b> to have equal molecular diameters and assume ideal behaviour for the inert gas and the two vapours.",
    img(no, 23, (140, 455, 1090, 735), "a tube of length L = 24 cm with cotton wool soaked in X at the left end and cotton wool soaked in Y at the right end; the product first forms at a distance d from the plug soaked in X"))

q(35, "States of Matter",
  PARA3(35) + p(r"The value of <b>d</b> in cm (shown in the figure), as estimated from Graham's law, is"),
  opts("8", "12", "16", "20"),
  ["C"], None)

at(24)

q(36, "States of Matter",
  PARA3(36) + p(r"The experimental value of <b>d</b> is found to be smaller than the estimate obtained using Graham's law. This is due to"),
  opts(r"larger mean free path for <b>X</b> as compared to that of <b>Y</b>.", r"larger mean free path for <b>Y</b> as compared to that of <b>X</b>.",
       r"increased collision frequency of <b>Y</b> with the inert gas as compared to that of <b>X</b> with the inert gas.",
       r"increased collision frequency of <b>X</b> with the inert gas as compared to that of <b>Y</b> with the inert gas."),
  ["D"], None)

at(25)

q(37, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Different possible <u><b>thermal</b></u> decomposition pathways for peroxyesters are shown below. Match each pathway from <b>List I</b> with an appropriate structure from <b>List II</b> and select the correct answer using the code given below the lists.",
    img(37, 25, (140, 370, 1050, 830), "thermal decomposition pathways of a peroxyester RC(=O)O-OR': P gives R. + R'O. with loss of CO2; Q gives R. + R'O. with loss of CO2, then R'O. gives R. + X. + a carbonyl compound; R gives RCO2. + R'O., which loses CO2 and gives R. + X'. + a carbonyl compound; S gives RCO2. + R'O., which loses CO2 and gives R. + R'O."),
    "<b>List-I</b>: P. Pathway <b>P</b>; Q. Pathway <b>Q</b>; R. Pathway <b>R</b>; S. Pathway <b>S</b>.",
    "<b>List-II</b>:",
    img(37, 25, (530, 870, 1030, 1095), "List II structures: 1, C6H5CH2-C(=O)-O-O-CH3; 2, C6H5-C(=O)-O-O-CH3; 3, C6H5CH2-C(=O)-O-O-C(CH3)2CH2C6H5; 4, C6H5-C(=O)-O-O-C(CH3)2C6H5")),
  opts("P-1, Q-3, R-4, S-2", "P-2, Q-4, R-3, S-1", "P-4, Q-1, R-2, S-3", "P-3, Q-2, R-1, S-4"),
  ["A"], None)

at(26)

q(38, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Match the four starting materials (<b>P, Q, R, S</b>) given in <b>List I</b> with the corresponding reaction schemes (<b>I, II, III, IV</b>) provided in <b>List II</b> and select the correct answer using the code given below the lists.",
    img(38, 26, (140, 260, 1060, 830), "List I: P, acetylene; Q, resorcinol (1,3-dihydroxybenzene); R, nitrobenzene; S, 4-nitrotoluene. List II: Scheme I, (i) KMnO4, HO-, heat (ii) H+, H2O (iii) SOCl2 (iv) NH3 gives C7H6N2O3; Scheme II, (i) Sn/HCl (ii) CH3COCl (iii) conc. H2SO4 (iv) HNO3 (v) dil. H2SO4, heat (vi) HO- gives C6H6N2O2; Scheme III, (i) red hot iron, 873 K (ii) fuming HNO3, H2SO4, heat (iii) H2S.NH3 (iv) NaNO2, H2SO4 (v) hydrolysis gives C6H5NO3; Scheme IV, (i) conc. H2SO4, 60 C (ii) conc. HNO3, conc. H2SO4 (iii) dil. H2SO4, heat gives C6H5NO4")),
  opts("P-1, Q-4, R-2, S-3", "P-3, Q-1, R-4, S-2", "P-3, Q-4, R-2, S-1", "P-4, Q-1, R-3, S-2"),
  ["C"], None)

at(27)

q(39, "Coordination Compounds",
  p(r"Match each coordination compound in <b>List-I</b> with an appropriate pair of characteristics from <b>List-II</b> and select the correct answer using the code given below the lists.",
    r"{en = \(\mathrm{H_2NCH_2CH_2NH_2}\); atomic numbers: Ti = 22; Cr = 24; Co = 27; Pt = 78}",
    r"<b>List-I</b>: P. \(\mathrm{[Cr(NH_3)_4Cl_2]Cl}\); Q. \(\mathrm{[Ti(H_2O)_5Cl](NO_3)_2}\); R. \(\mathrm{[Pt(en)(NH_3)Cl]NO_3}\); S. \(\mathrm{[Co(NH_3)_4(NO_3)_2]NO_3}\)",
    r"<b>List-II</b>: 1. Paramagnetic and exhibits ionisation isomerism; 2. Diamagnetic and exhibits <i>cis-trans</i> isomerism; 3. Paramagnetic and exhibits <i>cis-trans</i> isomerism; 4. Diamagnetic and exhibits ionisation isomerism"),
  opts("P-4, Q-2, R-3, S-1", "P-3, Q-1, R-4, S-2", "P-2, Q-1, R-3, S-4", "P-1, Q-3, R-4, S-2"),
  ["B"], None)

at(28)

q(40, "Chemical Bonding and Molecular Structure",
  p(r"Match the orbital overlap figures shown in <b>List-I</b> with the description given in <b>List-II</b> and select the correct answer using the code given below the lists.",
    img(40, 28, (240, 350, 500, 800), "List I: orbital overlap figures P, Q, R and S (P and S show d orbitals overlapping with d and p orbitals respectively, Q and R show a p orbital overlapping sideways with a d orbital)"),
    r"<b>List-II</b>: 1. <i>p&ndash;d</i> \(\pi\) antibonding; 2. <i>d&ndash;d</i> \(\sigma\) bonding; 3. <i>p&ndash;d</i> \(\pi\) bonding; 4. <i>d&ndash;d</i> \(\sigma\) antibonding"),
  opts("P-2, Q-1, R-3, S-4", "P-4, Q-3, R-1, S-2", "P-2, Q-3, R-1, S-4", "P-4, Q-1, R-3, S-2"),
  ["C"], None)

paper.save()
