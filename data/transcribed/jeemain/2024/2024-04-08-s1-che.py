"""8 Apr 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-08-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
PHENOL = "Alcohols, Phenols and Ethers"
DF = "The d- and f-Block Elements"
COORD = "Coordination Compounds"
ALD = "Aldehydes, Ketones and Carboxylic Acids"

at(10)

q(31, GOC,
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> " + img(31, 10, (305, 780, 470, 870),
        "Compound-A: benzene ring with Cl at the top right, NO2 at the lower right (ortho to Cl) and O2N at the lower left (para to Cl)"),
    "IUPAC name of Compound A is 4-chloro-1, 3-dinitrobenzene.",
    r"<strong>Statement II :</strong> " + img(31, 10, (310, 895, 425, 1055),
        "Compound-B: benzene ring with NH2 at the top, CH3 on the adjacent carbon at the upper right and C2H5 at the bottom, para to NH2"),
    "IUPAC name of Compound B is 4-ethyl-2-methylaniline.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Both Statement I and Statement II are correct",
       "Statement I is incorrect but Statement II is correct",
       "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are incorrect"),
  ["B"],
  p(r"<strong>Statement I :</strong> " + img(31, 10, (305, 1230, 470, 1305),
        "Compound-A with ring numbering: Cl on C1, NO2 on C2, C3 unsubstituted, O2N on C4, C5 and C6 unsubstituted"),
    r"IUPAC name \(\Rightarrow\) 1-chloro-2, 4-dinitrobenzene",
    r"\(\Rightarrow\) statement-I is incorrect",
    r"<strong>Statement-II :</strong> " + img(31, 11, (320, 105, 430, 250),
        "Compound-B with ring numbering: NH on C1, CH3 on C2, C2H5 on C4"),
    r"\(\Rightarrow\) 4-ethyl-2-methylaniline",
    r"\(\Rightarrow\) statement-II is correct"))

at(11)

q(32, "Haloalkanes and Haloarenes",
  p(r"Which among the following compounds will undergo fastest \(\mathrm{S_N2}\) reaction."),
  opts(img(32, 11, (215, 360, 310, 425),
           "Cyclobutane ring bearing a carbon that carries two methyl groups and Br (tertiary bromide)"),
       img(32, 11, (435, 365, 525, 430),
           "Cyclobutane ring bearing a carbon that carries one methyl group and Br (secondary bromide)"),
       img(32, 11, (650, 370, 760, 430),
           "Cyclobutane ring bearing a CH2Br group (primary bromide)"),
       img(32, 11, (865, 365, 975, 430),
           "Cyclobutane ring attached to a CH carbon that bears a methyl group and Br (secondary bromide)")),
  ["C"],
  p(img(32, 11, (185, 455, 330, 720),
        "The four compounds again, numbered 1 to 4, each a cyclobutane ring with a bromo-bearing side chain"),
    r"fastest \(\mathrm{S_N2}\) reaction give "
    + img(32, 11, (395, 715, 520, 790),
          "Cyclobutane ring bearing a CH2Br group, the carbon bearing Br marked 1 degree"),
    r"Rate of \(\mathrm{S_N2}\) is Me \(-\) x \(\gt\) \(1^\circ\) \(-\) x \(\gt\) \(2^\circ\) \(-\) x \(\gt\) \(3^\circ\) \(-\) x"))

q(33, "Some Basic Concepts of Chemistry",
  p(r"Combustion of glucose (\(\mathrm{C_6H_{12}O_6}\)) produces \(\mathrm{CO_2}\) and water. The amount of oxygen (in g) required for the complete combustion of 900 g of glucose is: [Molar mass of glucose in g \(\mathrm{mol^{-1}}\) = 180]"),
  opts("480", "960", "800", "32"),
  ["B"],
  p(r"\(\mathrm{C_6H_{12}O_{6(s)} + 6O_{2(g)} \longrightarrow 6CO_{2(g)} + 6H_2O_{(\ell)}}\)",
    r"\(\frac{900}{180}\) = 5 mol, 30 mol",
    r"Mass of \(\mathrm{O_2}\) required = 30 \(\times\) 32 = 960 gm"))

q(34, PHENOL,
  p("Identify the major products A and B respectively in the following set of reactions.",
    img(34, 11, (185, 1140, 580, 1215),
        "Reaction scheme: a cyclohexane ring carrying CH3 and OH on the same carbon. With conc. H2SO4 and heat it gives A; with CH3COCl in pyridine it gives B")),
  opts(img(34, 11, (215, 1225, 580, 1290),
           "A = cyclohexene ring with CH3 on a double-bonded carbon (endocyclic double bond), B = cyclohexane ring with CH3 and OCOCH3 on the same carbon"),
       img(34, 11, (650, 1225, 1010, 1300),
           "A = cyclohexene ring with CH3 on a double-bonded carbon (endocyclic double bond), B = cyclohexane ring with CH3 and OH on the same carbon, with CH3CO attached to the ring at the lower left"),
       img(34, 11, (215, 1295, 590, 1370),
           "A = methylenecyclohexane (exocyclic C=CH2), B = cyclohexane ring with CH3 and COCH3 on the same carbon"),
       img(34, 11, (650, 1295, 1010, 1380),
           "A = methylenecyclohexane (exocyclic C=CH2), B = cyclohexane ring with CH3, OH and COCH3 on the same carbon")),
  ["A"],
  p(img(34, 12, (185, 135, 850, 235),
        "Reaction scheme: the tertiary alcohol (1-methylcyclohexanol) with conc. H2SO4 and heat, an E1 reaction, gives (A) 1-methylcyclohexene plus H2O; with CH3COCl and pyridine (acetylation) it gives (B), the acetate ester with CH3 and OCOCH3 on the same ring carbon")))

at(12)

q(35, "The p-Block Elements",
  p(r"Given below are two statements : One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>:",
    r"<strong>Assertion A :</strong> The stability order of +1 oxidation state of Ga, In and Tl is Ga \lt In \lt Tl.",
    r"<strong>Reason R :</strong> The inert pair effect stabilizes the lower oxidation state down the group.",
    r"In the light of the above statements, choose the <em>correct</em> answer from the options given below :"),
  opts(r"Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       r"<strong>A</strong> is true but <strong>R</strong> is false.",
       r"Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       r"<strong>A</strong> is false but <strong>R</strong> is true."),
  ["A"],
  p(r"The relative stability of +1 oxidation state progressively increases for heavier elements due to inert pair effect.",
    r"\(\therefore\) Stability of \(\mathrm{Al^{+1} \lt Ga^{+1} \lt In^{+1} \lt Tl^{+1}}\)"))

q(36, "Practical Chemistry",
  p(r"Match <strong>List I</strong> with <strong>List-II</strong>",
    img(36, 12, (185, 592, 1108, 785),
        "Table. List-I (Name of the test): A. Borax bead test, B. Charcoal cavity test, C. Cobalt nitrate test, D. Flame test. List-II (Reaction sequence involved) [M is metal]: I. MCO3 gives MO, which with Co(NO3)2 and heat gives CoO.MO. II. MCO3 gives MCl2, which gives M2+. III. MSO4 with Na2B4O7 and heat gives M(BO2)2, then MBO2, then M. IV. MSO4 with Na2CO3 and heat gives MCO3, then MO, then M"),
    r"Choose the <strong>correct</strong> answer from the option below :"),
  opts("A-III, B-II, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II"),
  ["D"],
  p(img(36, 12, (185, 895, 590, 1130),
        "Working. Cobalt nitrate test: MCO3 gives MO, which with Co(NO3)2 and heat gives CoO.MO. Flame test: MCO3 gives MCl2, which gives M2+. Borax bead test: MSO4 with Na2B4O7 and heat gives M(BO2)2, then MBO2, then M. Charcoal cavity test: MSO4 with Na2CO3 and heat gives MCO3, then MO, then M")))

q(37, BOND,
  p(r"Match <strong>List I</strong> and with <strong>List II</strong>",
    img(37, 12, (185, 1170, 1098, 1297),
        "Table. List-I (Molecule): A. NH3, B. BrF5, C. PCl5, D. CH4. List-II (Shape): I. Square pyramid, II. Tetrahedral, III. Trigonal pyramidal, IV. Trigonal bipyramidal"),
    r"Choose the <strong>correct</strong> answer from the option below :"),
  opts("A-IV, B-III, C-I, D-II", "A-II, B-IV, C-I, D-III", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II"),
  ["C"],
  p(img(37, 13, (185, 135, 910, 295),
        "Shapes. NH3: nitrogen with one lone pair and three H, trigonal pyramidal. BrF5: bromine with one lone pair and five F, square pyramidal. PCl5: phosphorus with five Cl, trigonal bipyramidal. CH4: carbon with four H, tetrahedral")))

at(13)

q(38, "Equilibrium",
  p(r"For the given hypothetical reactions, the equilibrium constants are as follows:",
    r"\(\mathrm{X \rightleftharpoons Y}\) ; \(K_1 = 1.0\)",
    r"\(\mathrm{Y \rightleftharpoons Z}\) ; \(K_2 = 2.0\)",
    r"\(\mathrm{Z \rightleftharpoons W}\) ; \(K_3 = 4.0\)",
    r"The equilibrium constant for the reaction \(\mathrm{X \rightleftharpoons W}\) is"),
  opts("6.0", "12.0", "8.0", "7.0"),
  ["C"],
  p(r"\(\mathrm{X \rightleftharpoons Y}\), \(k_1 = 1\)",
    r"\(\mathrm{Y \rightleftharpoons Z}\), \(k_2 = 2\)",
    r"\(\mathrm{Z \rightleftharpoons W}\), \(k_3 = 4\)",
    r"\(\mathrm{X \rightleftharpoons W}\), \(k = k_1 \cdot k_2 \cdot k_3 = 1 \times 2 \times 4 = 8\)"))

q(39, "Redox Reactions",
  p("Thiosulphate reacts differently with iodine and bromine in the reaction given below :",
    r"\(\mathrm{2S_2O_3^{2-} + I_2 \longrightarrow S_4O_6^{2-} + 2I^-}\)",
    r"\(\mathrm{S_2O_3^{2-} + 5Br_2 + 5H_2O \longrightarrow 2SO_4^{2-} + 4Br^- + 10H^+}\)",
    "Which of the following statement justifies the above dual behaviour of thiosulphate ?"),
  opts("Bromine undergoes oxidation and iodine undergoes reduction by iodine in these reactions",
       "Thiosulphate undergoes oxidation by bromine and reduction by iodine in these reaction",
       "Bromine is a stronger oxidant than iodine",
       "Bromine is a weaker oxidant than iodine"),
  ["C"],
  p(r"In the reaction of \(\mathrm{S_2O_3^{2-}}\) with \(\mathrm{I_2}\), oxidation state of sulphur changes to +2 to +2.5",
    r"In the reaction of \(\mathrm{S_2O_3^{2-}}\) with \(\mathrm{Br_2}\), oxidation state of sulphur changes from +2 to +6.",
    r"\(\therefore\) Both \(\mathrm{I_2}\) and \(\mathrm{Br_2}\) are oxidant (oxidising agent) and \(\mathrm{Br_2}\) is stronger oxidant than \(\mathrm{I_2}\)."))

q(40, COORD,
  p(r"An octahedral complex with the formula \(\mathrm{CoCl_3 \cdot nNH_3}\) upon reaction with excess of \(\mathrm{AgNO_3}\) solution given 2 moles of AgCl. Consider the oxidation state of Co in the complex is 'x'. The value of \"x + n\" is _____."),
  opts("3", "6", "8", "5"),
  ["C"],
  p(r"\(\mathrm{[Co(NH_3)_5Cl]Cl_2}\) + excess \(\mathrm{AgNO_3}\) \(\rightarrow\) 2AgCl (2 moles)",
    r"x + 0 \(-\) 1 \(-\) 2 = 0",
    r"x = +3",
    r"n = 5",
    r"\(\therefore\) x + n = 8"))

at(14)

q(41, "Biomolecules",
  p(img(41, 14, (185, 105, 330, 255),
        "Fischer projection of an aldohexose, top to bottom: CHO; H left, OH right; HO left, H right; H left, OH right; H left, OH right; CH2OH"),
    r"The <strong>incorrect</strong> statement regarding the given structure is"),
  opts(r"Can be oxidized to a dicarboxylic acid with \(\mathrm{Br_2}\) water",
       r"despite the presence of \(-\)CHO does not give Schiff's test",
       "has 4-asymmetric carbon atom",
       "will coexist in equilibrium with 2 other cyclic structure"),
  ["A"],
  p(img(41, 14, (185, 395, 785, 810),
        "Working. (1) The Fischer projection with the four asymmetric carbons marked by asterisks; with Br2/H2O the CHO group is oxidised to COOH, giving the monocarboxylic acid, with CH2OH unchanged. (3) four chiral centres. (4) alpha-D-glucose (pyranose ring) in equilibrium with the open-chain form and beta-D-glucose (pyranose ring)"),
    "statement 1 is incorrect (monocarboxylic acid)",
    "(2) correct",
    "(3) c.c. is 4 (correct)",
    "(4) correct"))

q(42, GOC,
  p(r"In the given compound, the number of \(2^\circ\) carbon atom/s is _____.",
    img(42, 14, (185, 860, 470, 925),
        "Condensed structure CH3-C(CH3)-CH-C(CH3)-CH3, with an H shown below the first C, the CH and the second C")),
  opts("Three", "One", "Two", "Four"),
  ["B"],
  p(img(42, 14, (185, 975, 440, 1090),
        "The compound with carbon types marked: the two end CH3 groups and the two branching CH3 groups are 1 degree, the two quaternary-type carbons carrying CH3 are 3 degree, and the middle CH is 2 degree"),
    r"only one \(2^\circ\) carbon is present in this compound."))

q(43, GOC,
  p("Which of the following are aromatic ?",
    img(43, 14, (185, 1170, 540, 1345),
        "Four structures. A: a dihydronaphthalene (two fused six-membered rings with four C=C and an sp3 CH2, no complete benzene ring). B: styrene, a benzene ring with a vinyl group. C: ten-carbon bicyclic fused ring system with alternating double bonds (cyclodecapentaene-type). D: a large annulene ring with alternating double bonds")),
  opts("B and D only", "A and C only", "A and B only", "C and D only"),
  ["A"],
  p(img(43, 15, (185, 105, 860, 290),
        "Classification of the four structures: A non aromatic, B aromatic, C non aromatic, D aromatic")),
  key="Verified on review (printed key: option 1)",
  note="A is drawn with only four C=C and an sp3 CH2 (a dihydronaphthalene with no complete benzene ring), not naphthalene, so it is non-aromatic as the solution says. B (styrene) and D (a planar 4n+2 annulene) are aromatic, C ([10]annulene) is not: B and D only.")

at(15)

q(44, "The p-Block Elements",
  p(r"Among the following halogens",
    r"\(\mathrm{F_2}\), \(\mathrm{Cl_2}\), \(\mathrm{Br_2}\) and \(\mathrm{I_2}\)",
    "Which can undergo disproportionation reaction?"),
  opts(r"Only \(\mathrm{I_2}\)", r"\(\mathrm{Cl_2}\), \(\mathrm{Br_2}\) and \(\mathrm{I_2}\)",
       r"\(\mathrm{F_2}\), \(\mathrm{Cl_2}\) and \(\mathrm{Br_2}\)", r"\(\mathrm{F_2}\) and \(\mathrm{Cl_2}\)"),
  ["B"],
  p(r"\(\mathrm{F_2}\) do not disproportionate because fluorine do not exist in positive oxidation state however \(\mathrm{Cl_2}\), \(\mathrm{Br_2}\) &amp; \(\mathrm{I_2}\) undergoes disproportionation."))

q(45, COORD,
  p(r"Given below are two statements:",
    r"<strong>Statement I :</strong> \(\mathrm{N(CH_3)_3}\) and \(\mathrm{P(CH_3)_3}\) can act as ligands to form transition metal complexes.",
    r"<strong>Statement II:</strong> As N and P are from same group, the nature of bonding of \(\mathrm{N(CH_3)_3}\) and \(\mathrm{P(CH_3)_3}\) is always same with transition metals.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are incorrect"),
  ["C"],
  p(r"\(\mathrm{N(CH_3)_3}\) and \(\mathrm{P(CH_3)_3}\) both are Lewis base and acts as ligand, However, \(\mathrm{P(CH_3)_3}\) has a \(\pi\)-acceptor character."))

q(46, "Classification of Elements and Periodicity in Properties",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>",
    img(46, 15, (185, 798, 1090, 927),
        "Table. List-I (Elements): A. Cl, S; B. Ge, As; C. Fr, Ra; D. F, O. List-II (Properties in their respective groups): I. Elements with highest electronegativity, II. Elements with largest atomic size, III. Elements which show properties of both metals and non metal, IV. Elements with highest negative electron gain enthalpy"),
    r"Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III"),
  ["C"],
  p(r"Elements with highest electronegativity \(\rightarrow\) F, O",
    r"Elements with largest atomic size \(\rightarrow\) Fr, Ra",
    r"Elements which shows properties of both metal and non-metals i.e. metalloids \(\rightarrow\) Ge, As",
    r"Elements with highest negative electron gain enthalpy \(\rightarrow\) Cl, S"))

q(47, DF,
  p(r"Iron (III) catalyses the reaction between iodide and persulphate ions, in which",
    r"A. \(\mathrm{Fe^{3+}}\) oxidises the iodide ion",
    r"B. \(\mathrm{Fe^{3+}}\) oxidises the persulphate ion",
    r"C. \(\mathrm{Fe^{2+}}\) reduces the iodide ion",
    r"D. \(\mathrm{Fe^{2+}}\) reduces the persulphate ion",
    r"Choose the <strong>most appropriate</strong> answer from the options below:"),
  opts("B and C only", "B only", "A only", "A and D only"),
  ["D"],
  p(r"\(\mathrm{2Fe^{3+} + 2I^- \rightarrow 2Fe^{2+} + I_2}\)",
    r"\(\mathrm{2Fe^{2+} + S_2O_8^{2-} \rightarrow 2Fe^{3+} + 2SO_4^{2-}}\)",
    r"\(\mathrm{Fe^{+3}}\) oxidises \(\mathrm{I^-}\) to \(\mathrm{I_2}\) and convert itself into \(\mathrm{Fe^{+2}}\). This \(\mathrm{Fe^{+2}}\) reduces \(\mathrm{S_2O_8^{2-}}\) to \(\mathrm{SO_4^{2-}}\) and converts itself into \(\mathrm{Fe^{+3}}\)."))

at(16)

q(48, COORD,
  p(r"Match <strong>List I</strong> with <strong>List II</strong>",
    img(48, 16, (185, 132, 1115, 262),
        "Table. List-I (Compound): A. Fe4[Fe(CN)6]3.xH2O, B. [Fe(CN)5NOS]4-, C. [Fe(SCN)]2+, D. (NH4)3PO4.12MoO3. List-II (Colour): I. Violet, II. Blood Red, III. Prussian Blue, IV. Yellow"),
    r"Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-III, B-I, C-II, D-IV", "A-IV, B-I, C-II, D-III", "A-II, B-III, C-IV, D-I", "A-I, B-II, C-III, D-IV"),
  ["A"],
  p(r"\(\mathrm{Fe_4[Fe(CN)_6]_3 \cdot xH_2O}\) \(\rightarrow\) Prussian Blue",
    r"\(\mathrm{[Fe(CN)_5NOS]^{4-}}\) \(\rightarrow\) Violet",
    r"\(\mathrm{[Fe(SCN)]^{2+}}\) \(\rightarrow\) Blood Red",
    r"\(\mathrm{(NH_4)_3PO_4 \cdot 12MoO_3}\) \(\rightarrow\) Yellow"))

q(49, COORD,
  p(r"Number of complexes with even number of electrons in \(\mathrm{t_{2g}}\) orbitals is -",
    r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\), \(\mathrm{[Co(H_2O)_6]^{2+}}\), \(\mathrm{[Co(H_2O)_6]^{3+}}\), \(\mathrm{[Cu(H_2O)_6]^{2+}}\), \(\mathrm{[Cr(H_2O)_6]^{2+}}\)"),
  opts("1", "3", "2", "5"),
  ["B"],
  p(img(49, 16, (185, 565, 610, 1385),
        "Crystal field diagrams, with the number of electrons in the t2g set: [Fe(H2O)6]2+ (Fe2+, d6) t2g has 4 electrons (even); [Co(H2O)6]2+ (Co2+, d7) t2g has 5 (odd); [Co(H2O)6]3+ (Co3+, d6) t2g has 6 (even); [Cu(H2O)6]2+ (Cu2+, d9) t2g has 6 (even); [Cr(H2O)6]2+ (Cr2+, d4) t2g has 3 (odd)")))

at(17)

q(50, ALD,
  p("Identify the product (P) in the following reaction:",
    img(50, 17, (185, 140, 490, 205),
        "Reaction: cyclopentane carboxylic acid (cyclopentane ring bearing COOH) with (i) Br2/Red P, (ii) H2O gives (P)")),
  opts(img(50, 17, (215, 210, 345, 270), "Cyclopentane ring with COOH and Br on the same carbon"),
       img(50, 17, (430, 210, 555, 265), "Cyclopentane ring with COBr"),
       img(50, 17, (650, 210, 765, 265), "Cyclopentane ring with CHO and Br on the same carbon"),
       img(50, 17, (865, 205, 1000, 285), "Cyclopentane ring with COOH on one carbon and Br on the adjacent carbon")),
  ["A"],
  p("HVZ Reaction",
    img(50, 17, (185, 340, 585, 410),
        "Reaction: cyclopentane carboxylic acid with (i) Br2/Red P, (ii) H2O gives the product with COOH and Br on the same ring carbon")))

q(51, "Structure of Atom",
  p("A hypothetical electromagnetic wave is show below.",
    img(51, 17, (505, 535, 715, 660),
        "A wave: a sine curve starting at zero, going up, down and up again, with a distance of 1.5 pm marked between the first zero crossing and the next peak position (a quarter of a wavelength)"),
    r"The frequency of the wave is x \(\times\) \(10^{19}\) Hz. x = ______ (nearest integer)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\lambda\) = 1.5 \(\times\) 4 pm",
    r"= 6 \(\times\) \(10^{-12}\) meter",
    r"\(\lambda\nu = C\)",
    r"6 \(\times\) \(10^{-12}\) \(\times\) \(\nu\) = 3 \(\times\) \(10^8\)",
    r"\(\nu\) = 5 \(\times\) \(10^{19}\) Hz"))

q(52, "Thermodynamics",
  p(img(52, 17, (185, 875, 310, 1055),
        "A cylinder with a piston: position A is at the bottom marked with 10 L, position B is above it at 90 L further up (total 100 L), with arrows showing the piston moving from A to B"),
    "Consider the figure provided.",
    r"1 mol of an ideal gas is kept in a cylinder, fitted with a piston, at the position A, at \(18^\circ\mathrm{C}\). If the piston is moved to position B, keeping the temperature unchanged, then 'x' L atm work is done in this reversible process. x = ______ L atm. (nearest integer)",
    r"[Given : Absolute temperature = \(^\circ\mathrm{C}\) + 273.15, R = 0.08206 L atm \(\mathrm{mol^{-1}\ K^{-1}}\)]"),
  [],
  {"value": 55, "tolerance": 0},
  p(r"\[\omega = -nRT\ln\left(\frac{V_2}{V_1}\right)\]",
    r"\[= -1 \times 0.08206 \times 291.15 \ln\left(\frac{100}{10}\right)\]",
    r"= \(-\)55.0128",
    "Work done by system \\(\\approx\\) 55 atm lit."))

at(18)

q(53, "Amines",
  p(r"Number of amine compounds from the following giving solids which are soluble in NaOH upon reaction with Hinsberg's reagent is _____.",
    img(53, 18, (310, 175, 925, 430),
        "Eleven compounds: aniline; benzamide (phenyl C(=O)NH2); semicarbazide H2N-NH-C(=O)-NH2; N-methylaniline; diphenylamine-type secondary amine with a cyclohexadiene ring and NH2; urea H2N-C(=O)-NH2; 2-methoxyaniline; propylamine (zig-zag chain with NH2); triethylamine; a tertiary amine with a cyclohexylmethyl group; cyclohexylamine")),
  [],
  {"value": 5, "tolerance": 0},
  p("Primary amine give an ionic solid upon reaction with Hinsberg reagent which is soluble in NaOH.",
    img(53, 18, (370, 515, 860, 710),
        "The five primary amines: aniline, a methoxy-substituted aniline (drawn with NH on the ring next to OCH3), propylamine, the aryl-amino compound with a cyclohexadiene ring carrying NH2, and cyclohexylamine")))

q(54, GOC,
  p(r"The number of optical isomers in following compound is : _____.",
    img(54, 18, (535, 780, 690, 875),
        "Three fused six-membered rings in a row (perhydroanthracene skeleton), with Br on a ring-fusion carbon at the top left and CH3 on the top right carbon of the right-hand ring")),
  [],
  {"value": 32, "tolerance": 0},
  p(img(54, 18, (185, 910, 325, 1010),
        "The same compound with the five chiral centres marked by asterisks"),
    "Total chiral centre = 5",
    r"No. of optical isomers = \(2^5\) = 32."))

q(55, DF,
  p(r"The 'spin only' magnetic moment value of \(\mathrm{MO_4^{2-}}\) is ____ BM. (Where M is a metal having least metallic radii. among Sc, Ti, V, Cr, Mn and Zn).",
    "(Given atomic number : Sc = 21, Ti = 22, V = 23, Cr = 24, Mn = 25 and Zn = 30)"),
  [],
  {"value": 0, "tolerance": 0},
  p("Metal having least metallic radii among Sc, Ti, V, Cr, Mn &amp; Zn is Cr.",
    r"Spin only magnetic moment of \(\mathrm{CrO_4^{2-}}\)",
    r"Here \(\mathrm{Cr^{+6}}\) is in \(d^0\) configuration (diamagnetic)."))

at(19)

q(56, BOND,
  p(r"Number of molecules from the following which are exceptions to octet rule is _____.",
    r"\(\mathrm{CO_2}\), \(\mathrm{NO_2}\), \(\mathrm{H_2SO_4}\), \(\mathrm{BF_3}\), \(\mathrm{CH_4}\), \(\mathrm{SiF_4}\), \(\mathrm{ClO_2}\), \(\mathrm{PCl_5}\), \(\mathrm{BeF_2}\), \(\mathrm{C_2H_6}\), \(\mathrm{CHCl_3}\), \(\mathrm{CBr_4}\)"),
  [],
  {"value": 6, "tolerance": 0},
  p(img(56, 19, (185, 245, 585, 880),
        "Lewis structures of the twelve molecules, each labelled. Complete octet: CO2, CH4, SiF4, C2H6, CHCl3, CBr4. Exception to octet rule: NO2 (odd electron on N), H2SO4 (expanded octet on S), BF3, ClO2 (odd electron), PCl5, BeF2")))

q(57, "Amines",
  p(r"If 279 g of aniline is reacted with one equivalent of benzenediazonium chloride, the maximum amount of aniline yellow formed will be _____ g. (nearest integer) (consider complete conversion)"),
  [],
  {"value": 591, "tolerance": 0},
  p(img(57, 19, (185, 1020, 550, 1370),
        "Reaction: aniline plus benzenediazonium chloride (C6H5-N2+ Cl-) with ESR (electrophilic substitution) gives aniline yellow, 4-aminoazobenzene (an aniline ring with NH2, para to N=N joined to a phenyl ring). Working: m.wt. of aniline = 93, given wt. = 279 gm, moles = 279/93 = 3; moles formed = 3, m.wt. = 197, amount formed = 197 x 3 = 591 gm")))

at(20)

q(58, "Chemical Kinetics",
  p(r"Consider the following reaction",
    r"\(\mathrm{A + B \rightarrow C}\)",
    r"The time taken for A to become 1/4<sup>th</sup> of its initial concentration is twice the time taken to become 1/2 of the same. Also, when the change of concentration of B is plotted against time, the resulting graph gives a straight line with a negative slope and a positive intercept on the concentration axis.",
    "The overall order of the reaction is ____."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"For \(1^{\text{st}}\) order reaction",
    r"75% life = 2 \(\times\) 50% life",
    "So order with respect to A will be first order.",
    img(58, 20, (185, 360, 410, 515),
        "Graph of [B] on the vertical axis against t on the horizontal axis: a straight line starting at a positive value on the [B] axis and falling linearly to the t axis"),
    r"So order with respect to B will be zero. Overall order of reaction = 1 + 0 = 1"))

q(59, "Hydrocarbons",
  p(r"Major product B of the following reaction has ____ \(\pi\)-bond.",
    img(59, 20, (185, 590, 570, 680),
        "Reaction: ethylbenzene (benzene ring bearing CH2CH3) with KMnO4-KOH and heat gives (A), which with HNO3/H2SO4 gives (B)")),
  [],
  {"value": 5, "tolerance": 0},
  p("Major product B is \\(\\rightarrow\\)",
    img(59, 20, (185, 730, 600, 890),
        "Reaction scheme: ethylbenzene with KMnO4-KOH and heat gives (A), potassium benzoate (benzene ring with C(=O)-OK); with HNO3/H2SO4 this gives (B), 3-nitrobenzoic acid (benzene ring with C(=O)-OH and NO2 meta to it)"),
    r"Total number of \(\pi\) bonds in B are 5"))

q(60, "Solutions",
  p(r"A solution containing 10g of an electrolyte \(\mathrm{AB_2}\) in 100g of water boils at 100.52\(^\circ\)C. The degree of ionization of the electrolyte (\(\alpha\)) is _____ \(\times\) \(10^{-1}\). (nearest integer)",
    r"[Given : Molar mass of \(\mathrm{AB_2}\) = 200g \(\mathrm{mol^{-1}}\). \(K_b\) (molal boiling point elevation const. of water) = 0.52 K kg \(\mathrm{mol^{-1}}\), boiling point of water = 100\(^\circ\)C ; \(\mathrm{AB_2}\) ionises as \(\mathrm{AB_2 \rightarrow A^{2+} + 2B^-}\)]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{AB_2 \rightarrow A^{+2} + 2B^{\Theta}}\)",
    r"\(i = 1 + (3-1)\alpha\)",
    r"\(i = 1 + 2\alpha\)",
    r"\(\Delta T_b = k_b\,im\)",
    r"\[0.52 = 0.52\,(1 + 2\alpha)\frac{\left(\frac{10}{200}\right)}{\left(\frac{100}{1000}\right)}\]",
    r"\[1 = (1 + 2\alpha)\frac{10}{20}\]",
    r"\(2 = 1 + 2\alpha\)",
    r"\(\alpha = 0.5\)",
    r"Ans. \(\alpha = 5 \times 10^{-1}\)"))

paper.save()
