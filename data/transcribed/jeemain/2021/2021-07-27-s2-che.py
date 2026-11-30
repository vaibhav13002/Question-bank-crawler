"""27 Jul 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s2-che")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

at(2)

q(1, "Hydrocarbons",
  p(img(1, 2, (165, 255, 660, 368), "methyl 2-(1-hydroxyethyl)acrylate, CH3-CH(OH)-C(=CH2)-C(=O)OCH3, treated with conc. HBr to give the major product P", level=215),
    "Consider the above reaction, the major product “P” formed is :"),
  opts(img(1, 2, (165, 405, 470, 520), "CH3-CHBr-C(=CH2)-C(=O)OCH3", level=215),
       img(1, 2, (600, 405, 880, 520), "CH3-CHBr-C(=CH2)-C(=O)Br", level=215),
       img(1, 2, (165, 550, 470, 665), "CH3-CH(OBr)-C(=CH2)-C(=O)OCH3", level=215),
       img(1, 2, (600, 512, 880, 665), "CH3-CH=C(CH2Br)-C(=O)OCH3", level=215)),
  ["D"],
  p(img(1, 2, (165, 700, 1040, 1000), "conc. HBr protonates and removes the OH as water to give an allylic carbocation, CH3-CH(+)-C(=CH2)-COOCH3, which is resonance stabilised as CH3-CH=C(-CH2(+))-COOCH3; Br- attacks the CH2 end to give CH3-CH=C(CH2Br)-COOCH3", level=215)))

q(2, "Alcohols, Phenols and Ethers",
  p(img(2, 2, (165, 1030, 760, 1160), "1-phenylbutan-1-ol heated with conc. H2SO4 gives A, the trans alkene (1-phenylbut-1-ene, with the chain drawn trans) and B, the cis isomer", level=215),
    "Consider the above reaction, and choose the correct statement:"),
  opts("Both compounds A and B are formed equally.", "Compound B will be the major product.",
       "The Reaction is not possible in acidic medium.", "Compound A will be the major product."),
  ["D"],
  p("Trans product is more stable than cis hence A will be major product."))

q(3, "Coordination Compounds",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : \(\mathrm{[Mn(CN)_6]^{3-}}\), \(\mathrm{[Fe(CN)_6]^{3-}}\) and \(\mathrm{[Co(C_2O_4)_3]^{3-}}\) are \(\mathrm{d^2sp^3}\) hybridised.",
    r"<strong>Statement II</strong>: \(\mathrm{[MnCl_6]^{3-}}\) and \(\mathrm{[FeF_6]^{3-}}\) are paramagnetic and have 4 and 5 unpaired electrons, respectively.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is incorrect but statement II is true.", "Both statement I and statement II are false.",
       "Both statement I and statement II are true.", "Statement I is correct but statement II is false."),
  ["C"],
  p(r"\(\mathrm{[Mn(CN)_6]^{3-}} \Rightarrow \mathrm{Mn^{3+}} \Rightarrow 3d^4 \Rightarrow t_{2g}^{2,1,1},\ e_g^{0,0}\ \ d^2sp^3\)",
    r"\(\mathrm{[Fe(CN)_6]^{3-}} \Rightarrow \mathrm{Fe^{3+}} \Rightarrow 3d^5 \Rightarrow t_{2g}^{2,2,1},\ e_g^{0,0}\ \ d^2sp^3\)",
    r"\(\mathrm{[Co(C_2O_4)_3]^{3-}} \Rightarrow \mathrm{Co^{3+}} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,2,2},\ e_g^{0,0}\ \ d^2sp^3\)",
    r"\(\mathrm{[MnCl_6]^{3-}} \Rightarrow \mathrm{Mn^{3+}} \Rightarrow 3d^4 \Rightarrow t_{2g}^{1,1,1},\ e_g^{1,0}\) 4 unpaired \(e^-\)",
    r"\(\mathrm{[FeF_6]^{3-}} \Rightarrow \mathrm{Fe^{3+}} \Rightarrow 3d^5 \Rightarrow t_{2g}^{1,1,1},\ e_g^{1,1}\) 5 unpaired \(e^-\)",
    r"So both \(S_1\) &amp; \(S_2\) are true."))

at(3)

q(4, "Biomolecules",
  p("Compound A gives D-Galactose &amp; D-Glucose on hydrolysis. The compound A is :"),
  opts("Sucrose", "Amylose", "Maltose", "Lactose"),
  ["D"],
  p(r"Lactose is disaccharide which is formed by forming \(C_1C_4\) glycosidic linkage between D-Galactose &amp; D-Glucose."))

q(5, "Practical Chemistry",
  p("Which one of the following set of elements can be detected using sodium fusion extract ?"),
  opts("Sulfur, Nitrogen, Phosphorous, Halogens", "Phosphorous, Oxygen, Nitrogen, Halogens",
       "Halogens, Nitrogen, Oxygen, Sulfur", "Nitrogen, Phosphorous, Carbon, Sulfur"),
  ["A"],
  p("Sodium fusion extract is lasagne method to detect Sulfur, Nitrogen, Phosphorous, Halogens."))

q(6, "The s-Block Elements",
  p("Match List-I with List-II.",
    "<strong>List-I</strong>", "(a) Li", "(b) Na", "(c) K", "(d) Cs",
    "<strong>List-II</strong>", "(i) photoelectric cell", r"(ii) absorbent of \(\mathrm{CO_2}\)",
    "(iii) coolant in fast breeder nuclear reactor", "(iv) treatment of cancer", "(v) bearings for motor engines",
    "Choose the correct answer from the options given below :"),
  opts("a – iv, b – iii, c – i, d – ii", "a – v, b – ii, c – iv, d – i",
       "a – v, b – iii, c – ii, d – i", "a – v, b – i, c – ii, d – iv"),
  ["C"],
  p("(a) Li ⇒ used in bearings for motor engines.",
    "(b) Na ⇒ used as coolant in fast breeder nuclear reactors",
    r"(c) K \(\Rightarrow\) used as an absorbent of \(\mathrm{CO_2}\)",
    "(d) Cs ⇒ used in photoelectric cell."))

at(4)

q(7, "Organic Chemistry: Some Basic Principles and Techniques",
  p("<strong>Statement-I :</strong> Hyperconjugation is a permanent effect.",
    r"<strong>Statement-II :</strong> Hyperconjugation in ethyl cation \(\mathrm{(CH_3-\overset{+}{C}H_2)}\) involves the overlapping of \(\mathrm{C_{sp^2}-H_{1s}}\) bond with empty 2p-orbital of other carbon.",
    "Choose the correct option:"),
  opts("Both statement I and statement II are true.", "Statement I is incorrect but statement II is true.",
       "Statement I is correct but statement II is false.", "Both statement I and statement II are false."),
  ["C"],
  p(r"Hyperconjugation is a permanent electronic effect in which \(\sigma\)-bond electrons of hydrogen and \(sp^3\) carbon overlaps with adjacent p-orbital."))

q(8, "Practical Chemistry",
  p(r"To an aqueous solution containing ions such as \(\mathrm{Al^{3+}}\), \(\mathrm{Zn^{2+}}\), \(\mathrm{Ca^{2+}}\), \(\mathrm{Fe^{3+}}\), \(\mathrm{Ni^{2+}}\), \(\mathrm{Ba^{2+}}\) and \(\mathrm{Cu^{2+}}\) was added conc. HCl, followed by \(\mathrm{H_2S}\).",
    "The total number of cations precipitated during this reaction is/are"),
  opts("1", "3", "2", "4"),
  ["A"],
  p(r"\(\mathrm{H_2S}\) + dil. HCl is \(2^{nd}\) group reagent so \(\mathrm{Cu^{2+}}\) get precipitate",
    r"\(2^{nd}\) group cation \(\mathrm{Cu^{2+}}\)",
    r"\(3^{rd}\) group cation \(\mathrm{Al^{3+}}\), \(\mathrm{Fe^{3+}}\)",
    r"\(4^{th}\) group cation \(\mathrm{Co^{2+}}\), \(\mathrm{Ni^{2+}}\), \(\mathrm{Zn^{2+}}\)",
    r"\(5^{th}\) group cation \(\mathrm{Ba^{2+}}\)"))

q(9, "The p-Block Elements",
  p("Number of Cl=O bonds in chlorous acid, chloric acid and perchloric acid respectively are:"),
  opts("4, 1 and 0", "1, 1 and 3", "3, 1 and 1", "1, 2 and 3"),
  ["D"],
  p(img(9, 5, (170, 165, 845, 605), "table of compounds, structures and total Cl=O bonds: perchloric acid HClO4, H-O-Cl(=O)(=O)=O, 3; chloric acid HClO3, a Cl with one lone pair bearing one O-H and two Cl=O, 2; chlorous acid HClO2, a Cl with two lone pairs bearing one O-H and one Cl=O, 1 (mu is not 0)", level=215)),
  key="Verified on review (printed key: option 2)",
  note="The printed key is option (2), but chlorous acid HOClO has 1, chloric acid HOClO2 has 2 and perchloric acid HOClO3 has 3 Cl=O bonds (as the source's own table shows), which is option (4).")

at(5)

q(10, "Structure of Atom",
  p("The number of neutrons and electrons, respectively, present in the radioactive isotope of hydrogen is :"),
  opts("1 and 1", "2 and 2", "3 and 1", "2 and 1"),
  ["D"],
  p(r"Radioactive isotope of Hydrogen is tritium (\(^3_1\mathrm{H}\))",
    r"Number of {P = 1, n = 2, \(e^-\) = 1}"))

q(11, "Amines",
  p("The correct sequence of correct reagents for the following transformation is :",
    img(11, 5, (170, 850, 430, 965), "nitrobenzene converted to 3-chlorophenol: a benzene ring with OH and Cl in the meta positions", level=215)),
  opts(r"(i) Fe, HCl &nbsp; (ii) \(\mathrm{NaNO_2}\)/HCl, 0\(^\circ\)C &nbsp; (iii) \(\mathrm{H_2O/H^+}\) &nbsp; (iv) \(\mathrm{Cl_2}\), \(\mathrm{FeCl_3}\)",
       r"(i) \(\mathrm{Cl_2}\), \(\mathrm{FeCl_3}\) &nbsp; (ii) \(\mathrm{NaNO_2}\)/HCl, 0\(^\circ\)C &nbsp; (iii) Fe, HCl &nbsp; (iv) \(\mathrm{H_2O/H^+}\)",
       r"(i) Fe, HCl &nbsp; (ii) \(\mathrm{Cl_2}\), HCl &nbsp; (iii) \(\mathrm{NaNO_2}\)/HCl, 0\(^\circ\)C &nbsp; (iv) \(\mathrm{H_2O/H^+}\)",
       r"(i) \(\mathrm{Cl_2}\), \(\mathrm{FeCl_3}\) &nbsp; (ii) Fe, HCl &nbsp; (iii) \(\mathrm{NaNO_2}\)/HCl, 0\(^\circ\)C &nbsp; (iv) \(\mathrm{H_2O/H^+}\)"),
  ["D"],
  p(img(11, 5, (170, 1140, 960, 1400), "nitrobenzene with Cl2/FeCl3 gives 3-chloronitrobenzene; Fe/HCl gives 3-chloroaniline; NaNO2/HCl at 0 C gives the 3-chlorobenzenediazonium ion; H2O/H+ gives 3-chlorophenol", level=215)))

at(6)

q(12, "Amines",
  p("What is A in the following reaction ?",
    img(12, 6, (165, 170, 740, 320), "benzyl bromide, a benzene ring with CH2Br, treated with (i) potassium phthalimide (N-K+ with the two C=O of a phthalimide ring) and (ii) hydroxide ion in water, to give A, the major product", level=215)),
  opts(img(12, 6, (165, 322, 480, 430), "N-benzylbenzamide: a benzene ring-C(=O)-NH-CH2-benzene ring", level=215),
       img(12, 6, (600, 340, 820, 430), "benzylamine: a benzene ring with CH2NH2", level=215),
       img(12, 6, (165, 430, 350, 570), "phthalimide: a benzene ring fused to a five-membered ring with two C=O and an NH", level=215),
       img(12, 6, (600, 455, 800, 538), "benzyl alcohol: a benzene ring with CH2OH", level=215)),
  ["B"],
  p(img(12, 6, (165, 600, 1000, 790), "benzyl bromide with potassium phthalimide gives N-benzylphthalimide, which with OH-/H2O gives benzylamine, a benzene ring with CH2NH2", level=215)))

q(13, "General Principles and Processes of Isolation of Elements",
  p("The addition of silica during the extraction of copper from its sulphide ore :"),
  opts("converts iron oxide into iron silicate", "converts copper sulphide into copper silicate",
       "reduces the melting point of the reaction mixture", "reduces copper sulphide into metallic copper"),
  ["A"],
  p("During metallurgy of copper from copper ore",
    r"\(\mathrm{FeO + SiO_2 \longrightarrow FeSiO_3}\)",
    "(FeO: Impurities; \\(\\mathrm{SiO_2}\\): Flux; \\(\\mathrm{FeSiO_3}\\): Slag)"))

q(14, "Structure of Atom",
  p("If the Thompson model of the atom was correct, then the result of Rutherford\u2019s gold foil experiment would have been:"),
  opts(r"\(\alpha\)-particles pass through the gold foil deflected by small angles and with reduced speed.",
       r"All \(\alpha\)-particles get bounced back by 180\(^\circ\).",
       r"All of the \(\alpha\)-particles pass through the gold foil without decrease in speed.",
       r"\(\alpha\)-particles are deflected over a wide range of angles."),
  ["A"],
  p("Theory Based."))

at(7)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{R{-}CN \xrightarrow[\text{(ii) } H_2O]{\text{(i) DIBAL{-}H}} R{-}Y}\)",
    'Consider the above reaction and identify "Y"'),
  opts(r"\(\mathrm{-CH_2NH_2}\)", r"\(\mathrm{-CHO}\)", r"\(\mathrm{-CONH_2}\)", r"\(\mathrm{-COOH}\)"),
  ["B"],
  p(r"\(\mathrm{R{-}CN \xrightarrow[\text{(ii) } H_2O]{\text{(i) DIBAL{-}H}} R{-}CHO}\)"))

q(16, "Classification of Elements and Periodicity in Properties",
  p("The CORRECT order of first ionisation enthalpy is :"),
  opts(r"\(\mathrm{Mg \lt Al \lt P \lt S}\)", r"\(\mathrm{Mg \lt S \lt Al \lt P}\)", r"\(\mathrm{Al \lt Mg \lt S \lt P}\)", r"\(\mathrm{Mg \lt Al \lt S \lt P}\)"),
  ["C"],
  p(r"Correct increasing order of \(1^{st}\) ionisation enthalpy is : \(\mathrm{Al \lt Mg \lt S \lt P}\)."))

q(17, "The Solid State",
  p("Select the correct statements.",
    "(A) Crystalline solids have long range order.", "(B) Crystalline solids are isotropic",
    "(C) Amorphous solids are sometimes called pseudo solids", "(D) Amorphous solids soften over a range of temperature",
    "(E) Amorphous solids have a definite heat of fusion",
    "Choose the most appropriate answer from the options given below:"),
  opts("(B), (D) only", "(A), (B), (E) only", "(C), (D) only", "(A), (C), (D) only"),
  ["D"],
  p(img(17, 7, (180, 880, 1065, 1290), "table comparing crystalline and amorphous solids. Shape: definite characteristic geometrical shape / irregular shape. Melting point: melt at a sharp and characteristic temperature / gradually soften over a range of temperature. Cleavage property: split into two pieces with plain and smooth surfaces / cut into two pieces with irregular surfaces. Heat of fusion: definite and characteristic / no definite heat of fusion. Anisotropy: anisotropic in nature / isotropic in nature. Nature: true solids / pseudo solids or super cooled liquids. Order in arrangement of constituent particles: long range order / only short range order", level=215)))

at(8)

q(18, "Chemistry in Everyday Life",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Penicillin is a bacteriostatic type antibiotic.",
    "<strong>Statement II :</strong> The general structure of Penicillin is :",
    img(18, 8, (440, 240, 750, 395), "general structure of penicillin: R-C(=O)-NH attached to a beta-lactam ring (four-membered ring containing N and C=O) fused to a five-membered ring containing S, with two CH3 groups and a COOH", level=215),
    "Choose the correct option:"),
  opts("Both statement I and statement II are false.", "Statement I is correct but statement II is false.",
       "Statement I is incorrect but statement II is true.", "Both statement I and statement II are true."),
  ["C"],
  p(img(18, 8, (170, 645, 670, 945), "table of bactericidal antibiotics (penicillin, aminoglycosides, ofloxacin) and bacteriostatic antibiotics (erythromycin, tetracycline, chloramphenicol), with the general structure of penicillin below it: R-C(=O)-NH on a beta-lactam ring fused to a thiazolidine ring bearing two CH3 and a COOH", level=215)))

q(19, "Environmental Chemistry",
  p("Match List-I with List-II :",
    "<strong>List - I (Compound)</strong>", "(a) Carbon monoxide", "(b) Sulphur dioxide", "(c) Polychlorinated biphenyls", "(d) Oxides of nitrogen",
    "<strong>List - II (Effect/affected species)</strong>", "(i) Carcinogenic", "(ii) Metabolized by pyrus plants", "(iii) Haemoglobin", "(iv) Stiffness of flower buds",
    "Choose the correct answer from the options given below:"),
  opts("(a) - (iii), (b) - (iv) , (c) - (i), (d) - (ii)", "(a) - (i), (b) - (ii), (c) - (iii), (d) - (iv)",
       "(a) - (iii), (b) - (iv) , (c)- (ii), (d) - (i)", "(a)- (iv) , (b) - (i), (c)- (iii), (d) - (ii)"),
  ["A"],
  p("NCERT Based."))

at(9)

q(20, "Surface Chemistry",
  p(r"Given below are two statement : one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A :</strong> \(\mathrm{SO_2(g)}\) is adsorbed to a larger extent than \(\mathrm{H_2(g)}\) on activated charcoal.",
    r"<strong>Reason R :</strong> \(\mathrm{SO_2(g)}\) has a higher critical temperature than \(\mathrm{H_2(g)}\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("A is not correct but R is correct.", "Both A and R are correct but R is not the correct explanation of A.",
       "A is correct but R is not correct.", "Both A and R are correct and R is the correct explanation of A."),
  ["D"],
  p(r"\(\mathrm{SO_2}\) is adsorb more than \(\mathrm{H_2}\) on activated charcoal as critical temperature of \(\mathrm{SO_2}\) is higher than \(\mathrm{H_2}\).",
    "As higher the critical temperature, easier is liquification of gas and more is adsorption of gas on charcoal."))

q(21, "Equilibrium",
  p(r"The equilibrium constant for the reaction",
    r"\(\mathrm{A(s) \rightarrow M\,(s) + \frac{1}{2}O_2(g)}\)",
    r"is \(K_p = 4\). At equilibrium the partial pressure of \(\mathrm{O_2}\) is ________ atm. (Round off to the nearest integer)"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(K_p = (P_{O_2})^{\frac{1}{2}} = 4\)", r"\(P_{O_2} = 16\)"),
  note=NUM_NOTE % 1)

q(22, "Solutions",
  p(r"In a solvent 50% of an acid HA dimerizes and the rest dissociates. The van't Hoff factor of the acid is ________ \(\times 10^{-2}\). (Round off to the nearest integer)."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(i = \dfrac{\text{Total no. of particle after dissociation/association}}{\text{Total number of particle before dissociation/association}}\)",
    "dissociation [Let total mole of acid HA = a]",
    r"\(\mathrm{HA \longrightarrow H^+ + A^-}\), with \(0.5a\), \(0.5a\), \(0.5a\)",
    "association",
    r"\(\mathrm{2HA \longrightarrow (HA)_2}\), with \(0.5a\) forming \(\left(\dfrac{0.5a}{2}\right)\)",
    r"\(i = \dfrac{a + 0.25a}{a} = 1.25 = 125 \times 10^{-2}\) &nbsp; Ans. 125"),
  note=NUM_NOTE % 2)

at(10)

q(23, "Coordination Compounds",
  p(r"3 moles of metal complex with formula \(\mathrm{Co(en)_2Cl_3}\) gives 3 moles of silver chloride on treatment with excess of silver nitrate. The secondary valency of Co in the complex is ______ (Round off to the nearest integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"3 moles of the complex give 3 moles of AgCl, so each formula unit has only one ionisable chloride: the complex is \(\mathrm{[Co(en)_2Cl_2]Cl}\).",
    r"Secondary valency (coordination number) of Co = 2 \(\times\) 2 (two bidentate en) + 2 (two Cl) = 6."),
  key="Verified on review (NTA key: 6, Resonance: 4)",
  note=NUM_NOTE % 3 + " Resonance's working (answer 4) wrongly treats all three chlorides as ionisable: 3 moles of complex giving 3 moles of AgCl means one ionisable Cl- per unit, [Co(en)2Cl2]Cl, so the secondary valency is 6, NTA's answer. The solution has been corrected accordingly.")

q(24, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The dihedral angle in staggered form of Newman projection of 1,1,1-Trichloro ethane is _____ degree, (Round off to the nearest integer)."),
  [],
  {"value": 60, "tolerance": 0},
  p(img(24, 10, (162, 520, 310, 655), "staggered Newman projection of 1,1,1-trichloroethane: three Cl on one carbon and three H on the other, alternating around the circle (H at the top, Cl at the upper right, H at the lower right, Cl at the bottom, H at the lower left, Cl at the upper left), adjacent bonds 60 degrees apart", level=215)),
  note=NUM_NOTE % 4)

q(25, "Chemical Kinetics",
  p(r"For the first order reaction \(\mathrm{A \rightarrow 2B}\), 1 mole of reactant A gives 0.2 moles of B after 100 minutes. The half life of the reaction is _________ min. (Round off to the nearest integer).",
    r"[Use : \(\ln 2 = 0.69\), \(\ln 10 = 2.3\)",
    r"Properties of logarithms : \(\ln x^y = y \ln x\); \(\ln\left(\dfrac{x}{y}\right) = \ln x - \ln y\)]"),
  [],
  {"value": 658, "tolerance": 0},
  p(r"\(\mathrm{A \longrightarrow 2B}\)",
    "Initially: 1 mole, 0",
    "After 100 min: (1 – 0.1) mole, 0.2 mole",
    r"\(k = \dfrac{1}{t}\ln\left(\dfrac{a}{a-x}\right)\)",
    r"\(k = \dfrac{2.303}{100}\log\left(\dfrac{1}{0.9}\right)\)",
    r"\(\dfrac{\ln 2}{t_{1/2}} = \dfrac{2.303}{100}[\log 10 - \log 9]\)",
    r"\(\dfrac{0.693}{t_{1/2}} = \dfrac{2.303}{100}[1 - 2 \times 0.48]\)",
    r"\(t_{1/2} = \dfrac{69.3}{2.303 \times 0.04}\) min",
    r"\(t_{1/2} = 752.3\) min",
    "Note : NTA answer (300), but Reso answer is (752)"),
  status="NEEDS_REVIEW",
  key="NTA answer: 300; Resonance: 752; value here is the reviewer's best answer",
  note=NUM_NOTE % 5 + " Please decide by hand. As printed (A -> 2B, so 0.2 mol B means 0.1 mol A used), k = ln(10/9)/100 and t1/2 = 0.693 x 100/0.10536 = 658 min (655 with ln 2 = 0.69); this needs ln 3, which the question does not give. NTA's 300 comes from treating 0.2 mol of A as used (ln(10/8) = 2.3 - 3 x 0.69 = 0.23, t1/2 = 300), which fits the given data but not the stoichiometry; Resonance's 752 uses log 9 = 0.96 (it is 0.954). Check NTA's final key: if it kept 300, consider marking the question BONUS; the value is set to 658 for now.")

at(11)

q(26, "Some Basic Concepts of Chemistry",
  p(r"10.0 mL of 0.05 M \(\mathrm{KMnO_4}\) solution was consumed in a titration with 10.0 mL of given oxalic acid dihydrate solution. The strength of given oxalic acid solution is _________ \(\times 10^{-2}\) g/L. (Round off to the Nearest integer)."),
  [],
  {"value": 1575, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + H_2C_2O_4 \cdot 2H_2O \xrightarrow{H^+} Mn^{2+} + CO_2}\)",
    r"Valency factor: \(\mathrm{MnO_4^-}\) = 5, \(\mathrm{H_2C_2O_4 \cdot 2H_2O}\) = 2",
    r"mili eq. of \(\mathrm{C_2O_4^{2-}}\) = mili eq. of \(\mathrm{MnO_4^-}\)",
    r"\(2\,[M \times 10] = 5\,[0.05 \times 10]\)",
    "M = 0.125 mole/lit.",
    r"Strength of oxalic acid = \(0.125 \times 126 = 15.75\) g/l.",
    r"\(= 1575 \times 10^{-2}\) g/l"),
  note=NUM_NOTE % 6)

q(27, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{2SO_2(g) + O_2(g) \rightarrow 2SO_3(g)}\)",
    r"The above reaction is carried out in a vessel starting with partial pressures \(P_{O_2} = 250\) m bar, \(P_{SO_2} = 750\) m bar and \(P_{SO_3} = 0\) bar. When the reaction is complete, the total pressure in the reaction vessel is _____ m bar. (Round off to the nearest integer)."),
  [],
  {"value": 750, "tolerance": 0},
  p(r"\(\mathrm{2SO_2(g) + O_2(g) \longrightarrow 2SO_3(g)}\)",
    r"Initially: \(\mathrm{SO_2}\) 750 m bar, \(\mathrm{O_2}\) 250 m bar, \(\mathrm{SO_3}\) 0 (LR is \(\mathrm{O_2}\))",
    r"Finally: \(750 - 2 \times 250 = 250\), 0, \(2 \times 250 = 500\)",
    r"\(P_{Total} = 250 + 500 = 750\) m bar"),
  key="Verified on review (NTA key: 875, Resonance: 750)",
  note=NUM_NOTE % 7 + " O2 is limiting: 250 m bar O2 uses 500 m bar SO2 and forms 500 m bar SO3, leaving 250 m bar SO2, so the total is 750 m bar (Resonance's answer); NTA's 875 does not follow from the data.")

q(28, "Chemical Bonding and Molecular Structure",
  p(r"The total number of electrons in all bonding molecular orbitals of \(\mathrm{O_2^{2-}}\) is ______ (Round off to the Nearest Integer)."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{O_2^{2-}}\) (Total electron = 18)",
    r"EC = \((\sigma 1s)^2(\sigma^* 1s)^2(\sigma 2s)^2(\sigma^* 2s)^2(\sigma 2p_z)^2(\pi 2p_x^2 = \pi 2p_y^2)(\pi^* 2p_x^2 = \pi^* 2p_y^2)\)",
    "Total electron in BMO = 10."),
  note=NUM_NOTE % 8)

q(29, "Electrochemistry",
  p(r"For the cell \(\mathrm{Cu(s)|Cu^{2+}(aq)\,(0.1M)\|\, Ag^+(aq)\,(0.01\ M)|Ag(s)}\) the cell potential \(E_1 = 0.3095\) V.",
    r"For the cell \(\mathrm{Cu(s)|Cu^{2+}(aq)\,(0.01M)\|\, Ag^+(aq)\,(0.001\ M)|Ag(s)}\) the cell potential = ________ \(\times 10^{-2}\) V. (Round off to the nearest integer)",
    r"[Use : \(\dfrac{2.303\,RT}{F} = 0.059\)]"),
  [],
  {"value": 28, "tolerance": 0},
  p(r"Anode : \(\mathrm{Cu(s) \longrightarrow Cu^{2+}(aq) + 2e^-}\)",
    r"Cathode : \(\mathrm{Ag^+(aq) + e^- \longrightarrow Ag(s)}\)",
    r"\(E_{cell} = E^\circ_{cell} - \dfrac{0.059}{2}\log\dfrac{[\mathrm{Cu^{2+}}]}{[\mathrm{Ag^+}]^2}\)",
    r"\(E_1 = E^\circ - \dfrac{0.059}{2}\log\dfrac{0.1}{(0.01)^2} = 0.3095\)",
    r"\(= E^\circ - \dfrac{0.059}{2}\log 10^3 = 0.3095\)",
    r"\(= E^\circ - \dfrac{0.059}{2} \times 3 = 0.3095\)",
    r"So, \(E^\circ_{cell} = 0.398\)",
    r"Again, \(E_2 = E^\circ_{cell} - \dfrac{0.059}{2}\log\dfrac{10^{-2}}{(10^{-3})^2}\)",
    r"\(= 0.398 - \dfrac{0.059}{2} \times 4\)",
    r"\(= 0.28 = 28 \times 10^{-2}\)",
    "Ans. 28"),
  note=NUM_NOTE % 9)

at(12)

q(30, "Thermodynamics",
  p(r"When 400 mL of 0.2 M \(\mathrm{H_2SO_4}\) solution is mixed with 600 mL of 0.1 M NaOH solution, the increase in temperature of the final solution is \(\ldots\ldots\ldots\) \(\times 10^{-2}\) K. (Round off to the nearest integer)",
    r"[Use : \(\mathrm{H^+(aq) + OH^- \rightarrow H_2O}\); \(\Delta_r H = -57.1\) kJ mol\(^{-1}\)",
    r"Specific heat of \(\mathrm{H_2O}\) = 4.18 J K\(^{-1}\) g\(^{-1}\)",
    r"Density of \(\mathrm{H_2O}\) = 1.0 g cm\(^{-3}\)",
    "Assume no. change in volume of solution on mixing.]"),
  [],
  {"value": 82, "tolerance": 0},
  p(r"\(\mathrm{H_2SO_4 + 2NaOH \longrightarrow Na_2SO_4 + 2H_2O}\)",
    "Milimole: 80, 60 &nbsp; LR is NaOH",
    r"Or \(\mathrm{H^+ + OH^- \longrightarrow H_2O}\)",
    "Milimole: 160, 60, –",
    "(160–60), 60, –",
    r"Heat released = \(57.1 \times 60 \times 10^{-3} = 3.426\)",
    "Total mass of solution = 1000 gram",
    r"\(Q = m.s.\Delta T \Rightarrow 3426 = 1000 \times 4.18 \times \Delta T\)",
    r"\(\Delta T = 0.8196 = 81.96 \times 10^{-2}\)",
    "Ans. 82"),
  note=NUM_NOTE % 10)

paper.save()
