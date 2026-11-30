"""11 Apr 2023 Shift 2, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "The s-Block Elements",
  p("Alkali metal from the following with least melting point is:"),
  opts("Rb", "Na", "K", "Cs"),
  ["D"],
  p("On moving down the group size of the kernel increases so metallic bond strength decreases and hence melting point decreases."))

q(62, "Hydrogen",
  p("Which hydride among the following is less stable?"),
  opts(r"\(\mathrm{HF}\)", r"\(\mathrm{BeH_2}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{LiH}\)"),
  ["B"],
  p(r"\(\mathrm{BeH_2}\) exist in polymeric form \(\mathrm{(BeH_2)_n}\) and polymerisation occurs through banana bonding.",
    r"\(\mathrm{(BeH_2)_n}\): 3c \(-\) 2e\(^-\) bonds, \(sp^3\)\(-\)s\(-\)\(sp^3\) overlap, non planar; each Be is joined to the next through two bridging H atoms. All bonds except the extreme ends are 3C \(-\) 2e\(^-\) bonds."))

q(63, "Coordination Compounds",
  p("The magnetic moment is measured in Bohr Magneton (BM).",
    r"Spin only magnetic moment of Fe in \(\mathrm{[Fe(H_2O)_6]^{3+}}\) and \(\mathrm{[Fe(CN)_6]^{3-}}\) complexes respectively is:"),
  opts("5.92 B.M. and 1.732 B.M.", "6.92 B.M. in both", "3.87 B.M. and 1.732 B.M.", "4.89 B.M. and 6.92 B.M."),
  ["A"],
  p(r"\(\mathrm{[Fe(H_2O)_6]^{3+}}\)",
    r"Oxidation number of Fe = +3",
    r"\(\mathrm{Fe^{+3}}\) = 3d\(^5\); \(\mathrm{H_2O}\) is W.F.L so configuration is \(t_{2g}^{1,1,1}\,e_g^{1,1}\)",
    "Number of unpaired electron n = 5",
    r"magnetic moment (spin only) \(\mu = \sqrt{n(n+2)}\) B.M.",
    r"so \(\mu = \sqrt{35}\) B.M. = 5.85 B.M.",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\)",
    "Oxidation number of Fe = +3",
    r"\(\mathrm{Fe^{+3}}\) = 3d\(^5\); \(\mathrm{CN^-}\) is S.F.L so configuration is \(t_{2g}^{2,2,1}\,e_g^{0,0}\)",
    "Number of unpaired electron n = 1",
    r"magnetic moment (spin only) \(\mu = \sqrt{n(n+2)}\) B.M.",
    r"so \(\mu = \sqrt{3}\) B.M. = 1.73 B.M."),
  note="The printed working gives 5.85 B.M. for the first complex while the key option reads 5.92 B.M. (the value for 5 unpaired electrons); the answer is not affected.")

at(3)

q(64, "Solutions",
  p(r"A solution is prepared by adding 2 g of \(\mathrm{X}\) to 1 mole of water. Mass percent of \(\mathrm{X}\) in the solution is"),
  opts("20%", "5%", "10%", "2%"),
  ["C"],
  p(r"Mass % of A in solution \(= \frac{W_A}{S_{Solution}} \times 100\)",
    r"\(= \frac{2}{20} \times 100 = 10\,\%\)"))

q(65, "Haloalkanes and Haloarenes",
  p(r"Compound from the following that will not produce precipitate on reaction with \(\mathrm{AgNO_3}\) is:"),
  opts(img(65, 3, (205, 500, 575, 600), "benzene ring attached to CH=CH-CH2-Br (3-bromoprop-1-enyl benzene, an allylic bromide)"),
       img(65, 3, (630, 495, 800, 600), "cyclopropene ring with the bromine on the sp3 carbon of the ring opposite the double bond"),
       img(65, 3, (205, 620, 365, 712), "benzyl bromide: benzene ring attached to CH2-Br"),
       img(65, 3, (632, 595, 775, 712), "1-bromocyclohexene: cyclohexene ring with Br on a carbon of the double bond")),
  ["D"],
  p(r"Vinylic halides are inert for \(\mathrm{AgNO_3}\) due to strong C\(-\)X bond and less stable carbocation."))

q(66, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements. one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A:</strong> " + img(66, 3, (298, 818, 410, 912), "3-chlorobutan-2-one drawn as a skeleton: CH3-CH(CH3)... a ketone C=O with a chlorine on the adjacent carbon, in a chain with a methyl branch")
    + " can be subjected to Wolff-Kishner reduction to give " + img(66, 3, (862, 824, 965, 900), "a skeleton chain with a chlorine on the carbon next to a CH3-bearing carbon, the CH2 reduction product of the ketone"),
    r"<strong>Reason R:</strong> Wolff-Kishner reduction is used to convert \(\mathrm{>C{=}O}\) into \(\mathrm{>CH_2}\)",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "Both A and R are true and R is the correct explanation of A",
       "A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A"),
  ["C"],
  p(img(66, 3, (170, 1150, 740, 1245), "the chloro ketone treated with N2H4/OH- gives the chloro alkane (C=O becomes CH2), which with OH-, heat undergoes elimination to give the alkene")))

at(4)

q(67, "Chemical Kinetics",
  p(r"For a chemical reaction \(\mathrm{A + B \longrightarrow Product}\), the order is 1 with respect to A and B.",
    img(67, 4, (178, 160, 716, 276), "table with columns Rate (mol L^-1 s^-1), [A] (mol L^-1), [B] (mol L^-1). Row 1: 0.10, 20, 0.5. Row 2: 0.40, x, 0.5. Row 3: 0.80, 40, y"),
    "What is the value of x and y?"),
  opts("80 and 4", "160 and 4", "40 and 4", "80 and 2"),
  ["D"],
  p(r"For reaction \(\mathrm{A + B \longrightarrow product}\); rate = \(k[A]^1[B]^1\)",
    r"From Exp. No. 2/1: \(\frac{0.4}{0.1} = \frac{k[x]^1[0.5]^1}{k[20]^1[0.5]^1}\); \(\frac{4}{1} = \frac{x}{20}\); x = 80",
    r"From Exp. No. 3/1: \(\frac{0.8}{0.1} = \frac{k[40]^1[y]^1}{k[20]^1[0.5]^1}\); \(\frac{8}{1} = \frac{40 \times y}{20 \times 0.5}\); y = 2"))

q(68, "The p-Block Elements",
  p(r"One mole of \(\mathrm{P_4}\) reacts with 8 moles of \(\mathrm{SOCl_2}\) to give 4 moles of A. x mole of \(\mathrm{SO_2}\) and 2 moles of B. A, B and x respectively are"),
  opts(r"\(\mathrm{POCl_3}\), \(\mathrm{S_2Cl_2}\) and 4", r"\(\mathrm{PCl_3}\), \(\mathrm{S_2Cl_2}\) and 2",
       r"\(\mathrm{PCl_3}\), \(\mathrm{S_2Cl_2}\) and 4", r"\(\mathrm{POCl_3}\), \(\mathrm{S_2Cl_2}\) and 2"),
  ["C"],
  p(r"\(\mathrm{P_4 + 8SOCl_2 \longrightarrow 2S_2Cl_2 + 4SO_2 + 4PCl_3}\)"))

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements. one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> A solution of the product obtained by heating a mole of glycine with a mole of chlorine in presence of red phosphorous generates chiral carbon atom.",
    "<strong>Reason R:</strong> A molecule with 2 chiral carbons is always optically active.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A", "A is false but R is true"),
  ["A"],
  p(r"\(\mathrm{NH_2{-}CH_2{-}COOH \xrightarrow{Cl_2/red\ P} NH_2{-}\overset{*}{C}H(Cl){-}COOH}\)",
    "Optical activity does not depend on chiral carbon."))

at(5)

q(70, "Alcohols, Phenols and Ethers",
  p(img(70, 5, (175, 125, 660, 235), "butan-2-ol, CH3-CH2-CH(OH)-CH3, treated with (i) NaI, H3PO4; (ii) Mg, dry ether; (iii) D2O to give the product [X]"),
    "Product [X] formed in the above reaction is:"),
  opts(img(70, 5, (195, 262, 460, 372), "butan-2-ol: CH3-CH2-C(H)(OH)-CH3"),
       r"\(\mathrm{H_3C{-}CH_2{-}CH{=}CH_2}\)", r"\(\mathrm{H_3C{-}CH{=}CH{-}CH_3}\)",
       img(70, 5, (200, 425, 415, 488), "2-deuteriobutane: CH3-CH2-CH(D)-CH3")),
  ["D"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH(OH){-}CH_3 \xrightarrow{H_2SO_4/I^-} CH_3{-}CH_2{-}CH(I){-}CH_3}\)",
    r"\(\mathrm{CH_3{-}CH_2{-}CH(I){-}CH_3 \xrightarrow{Mg/ether} CH_3{-}CH_2{-}CH(MgI){-}CH_3}\)",
    r"\(\mathrm{CH_3{-}CH_2{-}CH(MgI){-}CH_3 \xrightarrow{D_2O} CH_3{-}CH_2{-}CH(D){-}CH_3}\)"))

q(71, "Haloalkanes and Haloarenes",
  p("Which of the following compounds is an example of Freon?"),
  opts(r"\(\mathrm{C_2Cl_2F_2}\)", r"\(\mathrm{C_2HF_3}\)", r"\(\mathrm{C_2F_4}\)", r"\(\mathrm{C_2H_2F_2}\)"),
  ["A"],
  p(r"\(\mathrm{C_2Cl_2F_2}\) is 012 Freon"))

q(72, "Polymers",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> Ethene at 333 to 343 K and 6-7 atm pressure in the presence of \(\mathrm{AlEt_3}\) and \(\mathrm{TiCl_4}\) undergoes addition polymerization to give LDP.",
    r"<strong>Statement II:</strong> Caprolactam at 533-543 K in \(\mathrm{H_2O}\) through step growth polymerizes to give Nylon 6.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["D"],
  p(r"\(\mathrm{nCH_2{=}CH_2 \xrightarrow{TiCl_4 + AlEt_3} HDP}\)",
    r"Caprolactam (cyclic amide with seven-membered ring) \(\xrightarrow{H_3O^+}\) \(\mathrm{NH_2{-}(CH_2)_5{-}COOH}\), which on polymerisation gives nylon\(-\)6."))

at(6)

q(73, "Coordination Compounds",
  p(r"If \(\mathrm{Ni^{2+}}\) is replaced by \(\mathrm{Pt^{2+}}\) in the complex \(\mathrm{[NiCl_2Br_2]^{2-}}\), which of the following properties are expected to get changed?",
    "A. Geometry", "B. Geometrical isomerism", "C. Optical isomerism", "D. Magnetic properties"),
  opts("A, B and C", "B and D", "B and C", "A, B and D"),
  ["D"],
  p(r"\(\mathrm{[NiCl_2Br_2]^{2-}}\) \(\longrightarrow\) \(sp^3\), unpaired electron = 2 (no geometrical isomerism)",
    r"\(\mathrm{[PtCl_2Br_2]^{2-}}\) \(\longrightarrow\) \(dsp^2\) \(\longrightarrow\) shows geometrical isomerism, unpaired electron = 0",
    "No optical isomerism by both."))

q(74, "Practical Chemistry",
  p("Match List I with List II",
    "<strong>List I (Complex)</strong>", r"A. \(\mathrm{Mg(NH_4)PO_4}\)", r"B. \(\mathrm{K_3[Co(NO_2)_6]}\)", r"C. \(\mathrm{MnO(OH)_2}\)", r"D. \(\mathrm{Fe_4[Fe(CN)_6]_3}\)",
    "<strong>List II (Colour)</strong>", "I. brown", "II. white", "III. yellow", "IV. blue",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-I, D-III", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-II, B-III, C-IV, D-I"),
  ["B"],
  p("Factual"))

at(7)

q(75, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product formed in the following reaction is",
    img(75, 7, (170, 158, 700, 248), "C6H5-CH(OH)-CH(CH3)-CH2-CHO treated with Zn(Hg)/HCl, heat, to give the major product"),
    img(75, 7, (175, 255, 440, 532), "four structures. A: C6H5-CH(OH)-CH(CH3)-C2H5. B: C6H5-CH=C(CH3)-C2H5. C: C6H5-C(CH3)=CH-C2H5. D: a tetrahydrofuran ring bearing a phenyl group on the carbon next to oxygen and a methyl group on the next carbon"),
    "Choose the correct answer from the options given below:"),
  opts("C only", "A only", "D only", "B only"),
  ["D"],
  p(r"\(\mathrm{C_6H_5{-}CH(OH){-}CH(CH_3){-}CH_2{-}CHO \xrightarrow{Zn{-}Hg + HCl} C_6H_5{-}CH(OH){-}CH(CH_3){-}CH_2{-}CH_3}\)",
    r"\(\xrightarrow[\Delta]{H^+}\) \(\mathrm{C_6H_5{-}CH{=}C(CH_3){-}C_2H_5}\)"))

q(76, "The Solid State",
  p("Which one of the following pairs is an example of polar molecular solids?"),
  opts(r"HCl (s), AlN (s)", r"MgO (s), \(\mathrm{SO_2}\)(s)", r"\(\mathrm{SO_2}\)(s), \(\mathrm{NH_3}\)(s)", r"\(\mathrm{SO_2}\)(s), \(\mathrm{CO_2}\)(s)"),
  ["C"],
  p(r"Polar molecules are \(\mathrm{SO_2}\), \(\mathrm{NH_3}\), AlN", r"Non-polar molecules is \(\mathrm{CO_2}\)"))

q(77, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> In the metallurgy process, sulphide ore is converted to oxide before reduction.",
    "<strong>Statement II:</strong> Oxide ores in general are easier to reduce.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are incorrect"),
  ["A"],
  p(r"\(\mathrm{MS \xrightarrow{O_2} MO + SO_2\uparrow}\)", "oxide can be easily reduced."))

at(8)

q(78, "Solutions",
  p("What weight of glucose must be dissolved in 100 g of water to lower the vapour pressure by 0.20 mm Hg?",
    "(Assume dilute solution is being formed)",
    r"Given: Vapour pressure of pure water is 54.2 mm Hg at room temperature. Molar mass of glucose is 180 g \(\mathrm{mol^{-1}}\)."),
  opts("4.69 g", "2.59 g", "3.59 g", "3.69 g"),
  ["D"],
  p(r"For a solution \(\frac{P_A^0 - P_s}{P_s} = \frac{n}{N}\)",
    r"\(\frac{54.2 - 54}{54} = \frac{w/180}{100/18}\)",
    r"Amount of glucose \(w = \frac{200}{54} = 3.69\) g"))

q(79, "Amines",
  p(r"Compound 'B' is",
    img(79, 8, (172, 715, 495, 842), "a benzene ring with a methyl group at the top, OH on the lower right carbon and an isopropyl group on the lower left carbon, treated with NaNO2/HCl to give A, then with NH4SH/H2O to give B (major)")),
  opts(img(79, 8, (200, 836, 330, 962), "benzene ring with methyl at top, OH at lower right, isopropyl at bottom, and an SH group at the upper left carbon"),
       img(79, 8, (200, 955, 345, 1078), "benzene ring with methyl at top, OH at lower right, isopropyl at bottom, and an NH2 group at the upper left carbon"),
       img(79, 8, (200, 1078, 308, 1210), "benzene ring with methyl at top, an SH group at lower right and isopropyl at bottom"),
       img(79, 8, (200, 1207, 282, 1352), "benzene ring with a methyl group at top and an isopropyl group at bottom, with no other substituent")),
  ["B"],
  p(img(79, 9, (170, 130, 860, 240), "the phenol (methyl, OH, isopropyl on the ring) treated with NaNO2/HCl gives the nitroso compound (O=N- on the ring, ortho to the methyl position next to OH-bearing carbon's neighbour), which with NH4SH gives the amino compound with H2N- on the ring, OH and isopropyl retained")))

at(9)

q(80, "Coordination Compounds",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A:</strong> \(\mathrm{[CoCl(NH_3)_5]^{2+}}\) absorbs at lower wavelength of light with respect to \(\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}\)",
    "<strong>Reason R:</strong> It is because the wavelength of the light absorbed depends on the oxidation state of the metal ion.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both A and R are true and R is the correct explanation of A", "A is true but R is false",
       "Both A and R are true but R is NOT the correct explanation of A", "A is false but R is true"),
  ["D"],
  p(r"\(\mathrm{Cl^-}\) is weaker than water",
    r"\(\Delta\): \(\mathrm{Cl^-} \lt \mathrm{H_2O}\)",
    r"\(\lambda\): \(\mathrm{Cl^-} \gt \mathrm{H_2O}\)",
    r"oxidation state affects value of \(\Delta\) as well as \(\lambda\)"))

q(81, "The s-Block Elements",
  p(r"\(\mathrm{Mg(NO_3)_2.XH_2O}\) and \(\mathrm{Ba(NO_3)_2.YH_2O}\), represent formula of the crystalline forms of nitrate salts. Sum of X and Y is ____________."),
  [], {"value": 6, "tolerance": 0},
  p("Factual"))

q(82, "Thermodynamics",
  p("The total number of intensive properties from the following is ____________",
    r"Volume, Molar heat capacity, Molarity, \(\mathrm{E^\theta}\) cell, Gibbs free energy change, Molar mass, Mole"),
  [], {"value": 4, "tolerance": 0},
  p("Intensive properties does not depends of mass or size of the system or substance",
    "Molar Gibb's Free energy, Molar mass, Molarity and specific heat capacity are intensive properties"))

q(83, "Chemical Bonding and Molecular Structure",
  p("The maximum number of lone pairs of electron on the central atom from the following species is ____________",
    r"\(\mathrm{ClO_3^-}\), \(\mathrm{XeF_4}\), \(\mathrm{SF_4}\) and \(\mathrm{I_3^-}\)"),
  [], {"value": 3, "tolerance": 0},
  p("Molecule/Species: number of lone pairs on central atom",
    r"\(\mathrm{XeF_4}\) (square planar, two lone pairs on Xe above and below the plane): 2",
    r"\(\mathrm{SOCl_2}\) (one lone pair on S): 1",
    r"\(\mathrm{I_3^-}\) (linear, three lone pairs on the central I in the equatorial plane): 3",
    r"\(\mathrm{XeF_6}\) (one lone pair on Xe): 1"),
  note="The printed working tabulates SOCl2 and XeF6, which are not among the species listed in the question (ClO3-, SF4 are missing from it); the answer 3 (from I3-) is not affected.")

at(10)

q(84, "Electrochemistry",
  p("The number of correct statements from the following is ______",
    r"A. \(\mathrm{E_{cell}}\) is an intensive parameter",
    r"B. A negative \(\mathrm{E^\ominus}\) means that the redox couple is a stronger reducing agent than the \(\mathrm{H^-\,H_2}\) couple.",
    "C. The amount of electricity required for oxidation or reduction depends on the stoichiometry of the electrode reaction.",
    "D. The amount of chemical reaction which occurs at any electrode during electrolysis by a current is proportional to the quantity of electricity passed through the electrolyte."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{E_{cell}}\) is intensive property", r"amount \(\propto\) charge (Faraday's law)"))

q(85, "Surface Chemistry",
  p("The number of correct statements about modern adsorption theory of heterogeneous catalysis from the following is _______",
    "A. The catalyst is diffused over the surface of reactants.",
    "B. Reactants are adsorbed on the surface of the catalyst.",
    "C. Occurrence of chemical reaction on the catalysts surface through formation of an intermediate.",
    "D. It is a combination of intermediate compound formation theory and the old adsorption theory",
    "E. It explains the action of the catalyst as well as those of catalytic promoters and poisons."),
  [], {"value": 3, "tolerance": 0},
  p("Reactants are adsorbed on surface of catalyst, intermediate are formed."))

q(86, "Biomolecules",
  p("Number of compounds from the following which will not produce orange red precipitate with Benedict solution is ____________",
    "Glucose, maltose, sucrose, ribose, 2-deoxyribose, amylose, lactose"),
  [], {"value": 2, "tolerance": 0},
  p("Sucrose and amylose are non-reducing carbohydrates"),
  key="Verified on review (NTA key: 3, Resonance: 2)",
  note="Glucose, maltose, ribose, 2-deoxyribose and lactose are reducing sugars (2-deoxyribose still has a free aldehyde group) and give the orange-red Cu2O precipitate; only sucrose and amylose do not, so the answer is 2.")

q(87, "Structure of Atom",
  p("The number of correct statement from the following is ________.",
    "A. For 1s orbital, the probability density is maximum at the nucleus",
    "B. For 2s orbital, the probability density first increases to maximum and then decreases sharply to zero.",
    "C. Boundary surface diagram of the orbitals encloses a region of 100% probability of finding the electron.",
    "D. p and d-orbitals have 1 and 2 angular nodes respectively",
    "E. probability density of p-orbital is zero at the nucleus"),
  [], {"value": 3, "tolerance": 0},
  p("p has 1 angular node and d has 2 angular nodes.",
    img(87, 11, (170, 155, 1090, 370), "three plots of probability density P against distance. Left, 1s: P falls steadily from a maximum at the nucleus. Middle, 2s: P falls from the nucleus to a minimum of zero, then rises to a smaller maximum and falls again. Right, 2s: P starts at zero, rises to a maximum and falls back to zero")))

at(11)

q(88, "Some Basic Concepts of Chemistry",
  p(r"The volume of hydrogen liberated at STP by treating 2.4 g of magnesium with excess of hydrochloric acid is ____________ \(\times 10^{-2}\) L",
    "Given: Molar volume of gas is 22.4 L at STP.",
    r"Molar mass of magnesium is 24 g \(\mathrm{mol^{-1}}\)"),
  [], {"value": 224, "tolerance": 0},
  p(r"\(\mathrm{Mg + 2HCl \longrightarrow MgCl_2 + H_2}\)",
    "1 mole : 1 mole",
    "2.4 g of Mg = 0.1 moles : 0.1 moles",
    r"So volume of \(\mathrm{H_2}\) gas evolved at STP = \(0.1 \times 22.4 = 2.24\) litre"))

q(89, "Haloalkanes and Haloarenes",
  p("The number of possible isomeric products formed when 3-chloro-1-butene reacts with HCl through carbocation formation is ___________"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{CH_3{-}CH(Cl){-}CH{=}CH_2 \xrightarrow{HCl} CH_3{-}CH(Cl){-}\overset{+}{C}H{-}CH_3 \xrightarrow{Cl^-} CH_3{-}CH(Cl){-}CH(Cl){-}CH_3}\) (RR, SS, RS)",
    r"\(\mathrm{CH_3{-}CH(Cl){-}CH{=}CH_2 \xrightarrow{HCl} CH_3{-}CH(Cl){-}CH_2{-}\overset{\oplus}{C}H_2 \xrightarrow{Cl^-} CH_3{-}CH(Cl){-}CH_2{-}CH_2Cl}\) (R + S)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 5)",
  note="Check the final NTA key; the count depends on which carbocations are allowed. The Markovnikov secondary cation gives 2,3-dichlorobutane (RR, SS, meso = 3); a hydride shift to the Cl-stabilised cation adds 2,2-dichlorobutane, giving 4 (NTA). Resonance instead adds 1,3-dichlorobutane (R, S) from a primary cation, which is unlikely, giving 5. Best answer: 4.")

q(90, "Equilibrium",
  p(r"4.5 moles each of hydrogen and iodine is heated in a sealed ten litre vessel. At equilibrium, 3 moles of HI were found. The equilibrium constant for \(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\) is ____________."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\)",
    "Initial moles: 4.5, 4.5, 0",
    "Moles at eq.: 4.5 − 1.5 = 3, 4.5 − 1.5 = 3, 3",
    r"\(K_{eq} = \frac{[HI]^2}{[H_2]^1[I_2]^1} = \frac{[3]^2}{3 \times 3} = 1\)"))

paper.save()
