"""15 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-15-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Alcohols, Phenols and Ethers",
  p(img(61, 2, (170, 190, 420, 310), "4-nitrotoluene converted in several steps to 2-bromo-4-chlorobenzoic acid: a benzene ring with COOH at the top, Br on the upper right and Cl at the bottom", level=215),
    "In the above conversion the correct sequence of reagents to be added is"),
  opts(r"(i) \(\mathrm{Br_2/Fe}\), (ii) \(\mathrm{Fe/H^+}\), (iii) \(\mathrm{KMnO_4}\), (iv) \(\mathrm{Cl_2}\)",
       r"(i) \(\mathrm{KMnO_4}\), (ii) \(\mathrm{Br_2/Fe}\), (iii) \(\mathrm{Fe/H^+}\), (iv) \(\mathrm{Cl_2}\)",
       r"(i) \(\mathrm{Fe/H^+}\), (ii) HONO, (iii) CuCl, (iv) \(\mathrm{KMnO_4}\), (v) \(\mathrm{Br_2}\)",
       r"(i) \(\mathrm{Br_2/Fe}\), (ii) \(\mathrm{Fe/H^+}\), (iii) HONO, (iv) CuCl, (v) \(\mathrm{KMnO_4}\)"),
  ["D"],
  p(img(61, 2, (170, 470, 1100, 775), "4-nitrotoluene with Br2/Fe gives 2-bromo-4-nitrotoluene; Fe/H+ reduces NO2 to NH2; HONO gives the diazonium chloride; CuCl replaces it by Cl; KMnO4 oxidises CH3 to COOH, giving 2-bromo-4-chlorobenzoic acid", level=215)))

q(62, "The p-Block Elements",
  p(r"The number of P \(-\) O \(-\) bonds in \(\mathrm{H_4P_2O_7}\), \(\mathrm{(HPO_3)_3}\) and \(\mathrm{P_4O_{10}}\) are respectively"),
  opts("1, 3, 6", "0, 3, 4", "0, 3, 6", "1, 2, 4"),
  ["A"],
  p(img(62, 2, (170, 905, 1060, 1065), "structures: H4P2O7 (pyrophosphoric acid, two P atoms joined through one bridging O), (HPO3)3 (cyclotrimetaphosphoric acid, a six-membered P-O ring), and P4O10 (dimer of phosphorus pentaoxide, a cage with six bridging O atoms)", level=215),
    "Number of P-O-P bonds: pyrophosphoric acid 1; cyclotrimetaphosphoric acid 3; dimer of phosphorus pentaoxide 6."))

q(63, "Practical Chemistry",
  p("Which of the following statement is correct for paper chromatography?"),
  opts("Water present in the pores of the paper forms the stationary phase.",
       "Paper and water present in its pores together form the stationary phase.",
       "Water present in the mobile phase gets absorbed by the paper which then forms the stationary phase.",
       "Paper sheet forms the stationary phase."),
  ["A"],
  p("Based on fact"))

at(3)

q(64, "General Principles and Processes of Isolation of Elements",
  p("Which one of the following is not an example of calcination?"),
  opts(r"\(\mathrm{CaCO_3 \cdot MgCO_3 \xrightarrow{\Delta} CaO + MgO + 2CO_2}\)",
       r"\(\mathrm{CaCO_3 \xrightarrow{\Delta} CaO + CO_2}\)",
       r"\(\mathrm{Fe_2O_3 \cdot xH_2O \xrightarrow{\Delta} Fe_2O_3 + xH_2O}\)",
       r"\(\mathrm{2PbS + 3O_2 \xrightarrow{\Delta} 2PbO + 2SO_2}\)"),
  ["D"],
  p(r"\(\mathrm{PbS + O_2 \longrightarrow PbO + SO_2}\) is a roasting reaction."))

q(65, "Polymers",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>:",
    "<strong>List I (Monomer)</strong>", "(A) Tetrafluoroethene", "(B) Acrylonitrile", "(C) Caprolactam", "(D) Isoprene",
    "<strong>List II (Polymer)</strong>", "(1) Orlon", "(II) Natural rubber", "(III) Teflon", "(IV) Nylon-6",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)"),
  ["B"],
  p("The correct match is: (A) Tetrafluoroethene - Teflon; (B) Acrylonitrile - Orlon; (C) Caprolactam - Nylon-6; (D) Isoprene - Natural rubber.",
    "(The source re-lists the options in a different order in its solution, with the answer printed there as option (3); the match is the same.)",
    img(65, 3, (170, 1120, 620, 1390), "polymerisation of acrylonitrile, nCH2=CH-CN, gives polyacrylonitrile (Orlon), and of tetrafluoroethylene, nCF2=CF2, gives Teflon, (-CF2-CF2-)n", level=215),
    img(65, 4, (170, 140, 700, 325), "polymerisation of isoprene by 1,4 addition gives cis-polyisoprene, natural rubber", level=215),
    img(65, 4, (170, 345, 700, 530), "caprolactam heated at 533-543 K with water gives nylon-6, (-CO-(CH2)5-NH-)n", level=215)),
  note="The source prints \"Match List I with d\" in the question, which is a typo for List II. The solution restates the match with the options in a different order (its answer is shown there as option 3); the question's own key, option 2, is the same match.")

at(4)

q(66, "Coordination Compounds",
  p(r"The complex with highest magnitude of crystal field splitting energy (\(\Delta_0\)) is"),
  opts(r"\(\mathrm{[Mn(OH_2)_6]^{3+}}\)", r"\(\mathrm{[Fe(OH_2)_6]^{3+}}\)", r"\(\mathrm{[Cr(OH_2)_6]^{3+}}\)", r"\(\mathrm{[Ti(OH_2)_6]^{3+}}\)"),
  ["C"],
  p(r"In 3d series as \(\mathrm{M^{3+}}\) ion size decreases, charge density increases, so attraction between \(\mathrm{M^{3+}}\) and the ligand increases, so \(\Delta_0\) increases. \(\mathrm{Ti^{3+}} = 67\) pm, \(\mathrm{Cr^{3+}} = 62\) pm, \(\mathrm{Mn^{3+}} = 65\) pm, \(\mathrm{Fe^{3+}} = 65\) pm.",
    r"So \(\mathrm{Cr^{3+}} = 62\) pm has the highest tendency to attract the ligand. Hence \(\Delta_0\) is more for the \(\mathrm{Cr^{3+}}\) complex."))

q(67, "Environmental Chemistry",
  p("The possibility of photochemical smog formation will be minimum at"),
  opts("Kolkata in October", "New-Delhi in August (Summer)", "Srinagar, Jammu and Kashmir in January", "Mumbai in May"),
  ["C"],
  p("Photochemical smog is created by automobile pollution of big cities. Srinagar, Jammu and Kashmir in January is frozen with least traffic and pollution."))

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(68, 4, (180, 915, 460, 1002), "ninhydrin, indane-1,2,3-trione (a benzene ring fused to a five-membered ring with three C=O groups), treated with H2O to give A (major product)", level=215),
    "'A' formed in the above reaction is"),
  opts(img(68, 4, (198, 1030, 320, 1120), "option 1: indane-1-one skeleton with OH on the top carbon (CH-OH), C=O on the right carbon and OH on the bottom carbon", level=215),
       img(68, 4, (420, 1030, 545, 1120), "option 2: indanone skeleton with a gem-diol C(OH)2 at the top, a C=O on the right carbon and a C=O at the bottom", level=215),
       img(68, 4, (635, 1030, 760, 1105), "option 3: indane skeleton with an OH on the top carbon, an OH on the right carbon and a C=O at the bottom", level=215),
       img(68, 4, (850, 1030, 975, 1120), "option 4: indane-1,3-dione skeleton with C=O at the top and bottom carbons and a gem-diol C(OH)2 on the right carbon", level=215)),
  ["D"],
  p(img(68, 4, (170, 1165, 560, 1335), "ninhydrin with H2O gives ninhydrin hydrate, where the middle carbonyl carbon becomes C(OH)2 and the two outer C=O groups remain", level=215)))

at(5)

q(69, "Chemical Bonding and Molecular Structure",
  p("Consider the following statements:",
    r"(A) \(\mathrm{NF_3}\) molecule has a trigonal planar structure.",
    r"(B) Bond length of \(\mathrm{N_2}\) is shorter than \(\mathrm{O_2}\).",
    "(C) Isoelectronic molecules or ions have identical bond order.",
    r"(D) Dipole moment of \(\mathrm{H_2S}\) is higher than that of water molecule.",
    "Choose the correct answer from the options given below:"),
  opts("(C) and (D) are correct", "(B) and (C) are correct", "(A) and (B) are correct", "(A) and (D) are correct"),
  ["B"],
  p(r"(A) \(\mathrm{NF_3}\) has triangular pyramidal structure.",
    r"(B) Molecule: \(\mathrm{N_2}\), \(\mathrm{O_2}\). Bond order: 3, 2. Bond length: \(\mathrm{N_2} < \mathrm{O_2}\).",
    "(C) Isoelectronic molecules or ions have identical bond order.",
    r"(D) Dipole moment \(\mathrm{H_2S} < \mathrm{H_2O}\) due to less EN difference between H and S as compared to H and O."))

q(70, "The s-Block Elements",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>:",
    r"<strong>Assertion (A):</strong> \(\mathrm{BeCl_2}\) and \(\mathrm{MgCl_2}\) produce characteristic flame",
    r"<strong>Reason (R):</strong> The excitation energy is high in \(\mathrm{BeCl_2}\) and \(\mathrm{MgCl_2}\)",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("(A) is false but (R) is true", "Both (A) and (R) are true but (R) is NOT the correct explanation of (A)",
       "(A) is true but (R) is false", "Both (A) and (R) are true and (R) is the correct explanation of (A)"),
  ["A"],
  p("Due small size and high EN of Be and Mg."))

q(71, "Amines",
  p("Consider the following sequence of reactions:",
    img(71, 5, (170, 920, 650, 1000), "aniline treated with NaNO2 at 0-5 C gives A; A with N,N-dimethylaniline gives B", level=215),
    "The product 'B' is"),
  opts(img(71, 5, (200, 1030, 450, 1092), "option 1: a benzene ring joined by N(CH3)-N(CH3) (a hydrazine with two methyl groups) to a benzene ring bearing NH2", level=215),
       img(71, 5, (630, 1030, 890, 1094), "option 2: H2N-NH- on a biphenyl, the second ring carrying N(CH3)2", level=215),
       img(71, 5, (200, 1100, 450, 1150), "option 3: azobenzene type, a benzene ring joined by N=N to a benzene ring bearing N(CH3)2", level=215),
       img(71, 5, (630, 1100, 890, 1160), "option 4: a benzene ring joined by NH-NH to a benzene ring bearing N(CH3)2", level=215)),
  ["C"],
  p(img(71, 5, (170, 1210, 820, 1390), "aniline with HNO2 at 0-5 C gives benzenediazonium chloride; coupling with N,N-dimethylaniline gives 4-(dimethylamino)azobenzene, Ph-N=N-C6H4-N(CH3)2", level=215)))

at(6)

q(72, "Alcohols, Phenols and Ethers",
  p("The product formed in the following multistep reaction is:",
    img(72, 6, (170, 170, 540, 292), "propene, CH3-CH=CH2, treated in sequence with (i) B2H6, (ii) H2O2, NaOH, (iii) PCC, (iv) CH3MgBr", level=215)),
  opts(img(72, 6, (201, 296, 510, 395), "option 1: the ester CH3-CH2-C(=O)-OCH3", level=215),
       r"\(\mathrm{CH_3-CH_2-CH_2-CH_2-OH}\)",
       img(72, 6, (200, 426, 420, 580), "option 3: the tertiary alcohol (CH3)2C(OH)-CH3 drawn as CH3-C(OH)(CH3)-CH3", level=215),
       img(72, 6, (201, 580, 520, 675), "option 4: butan-2-ol, CH3-CH2-CH(OH)-CH3", level=215)),
  ["D"],
  p(img(72, 6, (170, 725, 640, 930), "hydroboration-oxidation of propene gives propan-1-ol; PCC oxidises it to propanal; CH3MgX adds to give butan-2-ol, CH3-CH2-CH(OH)-CH3", level=215)))

q(73, "Equilibrium",
  p("Which of the following statement(s) is/are correct?",
    r"(A) The pH of \(1 \times 10^{-8}\) M HCl solution is 8.",
    r"(B) The conjugate base of \(\mathrm{H_2PO_4^-}\) is \(\mathrm{HPO_4^{2-}}\).",
    r"(C) \(K_w\) increases with increase in temperature.",
    r"(D) When a solution of a weak monoprotic acid is titrated against a strong base at half neutralisation point, \(\mathrm{pH} = \dfrac{1}{2}\mathrm{p}K_a\).",
    "Choose the correct answer from the options given below:"),
  opts("(A), (B), (C)", "(B), (C)", "(A), (D)", "(B), (C), (D)"),
  ["B"],
  p(r"(A) \(\mathrm{H_2O \rightleftharpoons H^+ + OH^-}\), with \([\mathrm{H^+}] = 10^{-8} + x\) and \([\mathrm{OH^-}] = x\).",
    r"\(K_w = [\mathrm{H^+}][\mathrm{OH^-}]\)",
    r"\(10^{-14} = x(x + 10^{-8})\)",
    r"\(\Rightarrow x^2 + x \times 10^{-8} - 10^{-14} = 0\)",
    r"\(x = \dfrac{-10^{-8} \pm \sqrt{10^{-16} + 4 \times 10^{-14}}}{2}\)",
    r"\(= \dfrac{-10^{-8} + 10^{-7}\sqrt{4 + \frac{1}{100}}}{2}\)",
    r"\(= \dfrac{(\sqrt{401} - 1)10^{-8}}{2} = 0.95 \times 10^{-7}\)",
    r"\([\mathrm{H^+}] = 10.5 \times 10^{-8} = 1.05 \times 10^{-7}\)",
    r"\(\mathrm{pH} = 7 - \log 1.05 \approx 6.98\)",
    r"(B) The conjugate base of \(\mathrm{H_2PO_4^-}\) is \(\mathrm{HPO_4^{2-}}\).",
    r"(C) \(K_w\) increases with increase in temperature. As the temperature increases, the dissociation of water increases.",
    "(D) At half neutralisation point, half of the acid is present in the form of salt. So it forms acidic buffer solution.",
    r"\(\mathrm{pH} = \mathrm{p}K_a + \log\dfrac{[\mathrm{salt}]}{[\mathrm{acid}]}\)",
    r"\(\mathrm{pH} = \mathrm{p}K_a + \log\dfrac{1}{1}\)",
    r"\(\mathrm{pH} = \mathrm{p}K_a\)."))

at(7)

q(74, "Hydrogen",
  p("During water-gas shift reaction"),
  opts("carbon is oxidized to carbon monoxide.", "water is evaporated in presence of catalyst.",
       "carbon dioxide is reduced to carbon monoxide.", "carbon monoxide is oxidized to carbon dioxide."),
  ["D"],
  p("The production of dihydrogen can be increased by reacting CO of Syn gas mixture with steam in the presence of iron chromate as catalyst. In this reaction carbon monoxide is oxidized to carbon dioxide.",
    r"\(\mathrm{CO(g) + H_2O(g) \xrightarrow[\text{Catalyst}]{673\ K} CO_2(g) + H_2(g)}\)",
    "Water gas shift reaction."))

q(75, "Biomolecules",
  p("Which is not true for arginine?"),
  opts("It is a crystalline solid.", "It has a fairly high melting point.", r"It is associated with more than one \(\mathrm{p}K_a\) values.", "It has high solubility in benzene."),
  ["D"],
  p('Arginine exists as zwitter ion, and such ionic compounds are insoluble in non polar solvent "benzene".'))

at(8)

q(76, "Structure of Atom",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> According to Bohr's model of hydrogen atom, the angular momentum of an electron in a given stationary state is quantised.",
    "<strong>Statement II:</strong> The concept of electron in Bohr's orbit, violates the Heisenberg uncertainty principle.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are incorrect",
       "Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are correct"),
  ["D"],
  p(r"According to Bohr's model, the orbit angular momentum of a stationary orbit is quantized; it is equal to \(\dfrac{nh}{2\pi}\) (n = No. of orbit). Heisenberg's uncertainty principle explains the orbital concept, which depends on finding probability of electron."))

q(77, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Decreasing order of reactivity towards electrophilic substitution for the following compounds is:",
    img(77, 8, (170, 540, 700, 700), "five benzene derivatives: (a) toluene (CH3), (b) benzene, (c) trifluoromethylbenzene (CF3), (d) methoxybenzene (OCH3), (e) N,N-dimethylaniline (NMe2)", level=215)),
  opts("d > a > e > c > b", "c > b > a > d > e", "a > d > e > b > c", "e > d > a > b > c"),
  ["D"],
  p(r"Rate of electrophilic substitution reaction \(\propto\) electron density in the benzene ring."))

q(78, "The Solid State",
  p(r"Which of the following expressions is correct in case of a CsCl unit cell (edge length 'a')?"),
  opts(r"\(r_{Cs^+} + r_{Cl^-} = \dfrac{a}{\sqrt{2}}\)", r"\(r_{Cs^+} + r_{Cl^-} = \dfrac{\sqrt{3}}{2}a\)",
       r"\(r_{Cs^+} + r_{Cl^-} = \dfrac{a}{2}\)", r"\(r_{Cs^+} + r_{Cl^-} = a\)"),
  ["B"],
  p("CsCl has body centred unit cell.",
    r"So body diagonal \(\sqrt{3}a = 2(r^+ + r^-)\)",
    r"\((r^+ + r^-) = \dfrac{\sqrt{3}a}{2}\)"))

at(9)

q(79, "Haloalkanes and Haloarenes",
  p("The major product formed in the Friedel-Craft acylation of chlorobenzene is"),
  opts(img(79, 9, (200, 162, 350, 290), "option 1: chlorobenzene with COCH3 at the meta position", level=215),
       img(79, 9, (560, 165, 710, 285), "option 2: chlorobenzene with two COCH3 groups at the ortho and meta positions", level=215),
       img(79, 9, (203, 300, 350, 440), "option 3: chlorobenzene with two COCH3 groups at adjacent carbons, para and meta to Cl", level=215),
       img(79, 9, (570, 290, 680, 440), "option 4: 4-chloroacetophenone, chlorobenzene with COCH3 at the para position", level=215)),
  ["D"],
  p(img(79, 9, (170, 487, 640, 660), "chlorobenzene with CH3COCl/AlCl3 gives mainly the para product, 4-chloroacetophenone, and also the ortho product, 2-chloroacetophenone", level=215)))

q(80, "Chemistry in Everyday Life",
  p("For a good quality cement, the ratio of silica to alumina is found to be"),
  opts("1.5", "2", "3", "4.5"),
  ["C"],
  p(r"For good quality of cement the ratio of silica (\(\mathrm{SiO_2}\)) to alumina (\(\mathrm{Al_2O_3}\)) should be between 2.5 and 4."))

q(81, "Electrochemistry",
  p("The number of correct statements from the following is ____________",
    "(A) Conductivity always decreases with decrease in concentration for both strong and weak electrolytes.",
    "(B) The number of ions per unit volume that carry current in a solution increases on dilution.",
    "(C) Molar conductivity increases with decrease in concentration.",
    "(D) The variation in molar conductivity is different for strong and weak electrolytes.",
    "(E) For weak electrolytes, the change in molar conductivity with dilution is due to decrease in degree of dissociation."),
  [], {"value": 3, "tolerance": 0},
  p("(A) Conductivity always decreases with decrease in concentration for both strong and weak electrolytes.",
    "(B) The number of ions per unit volume that carry current in a solution decreases on dilution.",
    "(C) Molar conductivity increases with decrease in concentration.",
    "(D) The variation in molar conductivity is different for strong and weak electrolytes.",
    "(E) For weak electrolytes, the change in molar conductivity with dilution is due to increase in degree of dissociation.",
    "The correct statements are (A), (C) and (D)."))

at(10)

q(82, "Classification of Elements and Periodicity in Properties",
  p("The total number of isoelectronic species from the given set is ______________.",
    r"\(\mathrm{O^{2-}}\), \(\mathrm{F^-}\), Al, \(\mathrm{Mg^{2+}}\), \(\mathrm{Na^+}\), \(\mathrm{O^+}\), Mg, \(\mathrm{Al^{3+}}\), F"),
  [], {"value": 5, "tolerance": 0},
  p("Number of electrons in each species:",
    r"\(\mathrm{O^{2-}}\): 10, \(\mathrm{F^-}\): 10, Al: 13, \(\mathrm{Mg^{2+}}\): 10, \(\mathrm{Na^+}\): 10, \(\mathrm{O^+}\): 7, Mg: 12, \(\mathrm{Al^{3+}}\): 10, F: 9."))

q(83, "Redox Reactions",
  p(r"The total change in the oxidation state of manganese involved in the reaction of \(\mathrm{KMnO_4}\) and potassium iodide in the acidic medium is ________________."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{10KI + 2KMnO_4 + 8H_2SO_4 \longrightarrow 2MnSO_4 + 8H_2O + 5I_2 + 6K_2SO_4}\) (Mn: \(+7 \rightarrow +2\))",
    r"Change in oxidation number of Mn = \((+7) - (+2) = 5\)"))

q(84, "Coordination Compounds",
  p(r"The volume (in mL) of 0.1 M \(\mathrm{AgNO_3}\) required for complete precipitation of chloride ions present in 20 mL of 0.01 M solution of \(\mathrm{[Cr(H_2O)_5Cl]Cl_2}\), as silver chloride is ____________."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{[Cr(H_2O)_5Cl]Cl_2 + 2AgNO_3 \longrightarrow [Cr(H_2O)_5Cl](NO_3)_2 + 2AgCl\downarrow}\)",
    r"\(0.01\ \mathrm{M} \times 20\ \mathrm{mL} = 0.2\) millimole",
    r"0.2 millimole of \(\mathrm{[Cr(H_2O)_5Cl]Cl_2}\) requires 0.4 millimole of \(\mathrm{AgNO_3}\)",
    r"\(0.1 \times V = 0.4\)",
    r"\(V = \dfrac{0.4}{0.1} = 4\) mL"))

q(85, "Coordination Compounds",
  p("In Chromyl chloride, the oxidation state of chromium is (+)____________."),
  [], {"value": 6, "tolerance": 0},
  p(r"Chromyl chloride: \(\mathrm{CrO_2Cl_2}\)",
    r"\(x + 2(-2) + 2(-1) = 0\)",
    r"\(x = +6\)"))

q(86, "Coordination Compounds",
  p(r"The homoleptic and octahedral complex of \(\mathrm{Co^{2+}}\) and \(\mathrm{H_2O}\) has ____________ unpaired electron(s) in the \(t_{2g}\) set of orbitals."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{[Co(H_2O)_6]^{2+}}\); \(\mathrm{Co^{2+}}\) = \(d^7\) configuration",
    r"\(t_{2g}^{2,2,1}\ e_g^{1,1}\)",
    r"No. of unpaired electron = 1 in \(t_{2g}\)"))

q(87, "Surface Chemistry",
  p(r"20 mL of 0.5 M NaCl is required to coagulate 200 mL of \(\mathrm{As_2S_3}\) solution in 2 hours. The coagulating value of NaCl is ____________."),
  [], {"value": 50, "tolerance": 0},
  p("The minimum concentration of electrolyte in millimoles required to cause coagulation of one litre of colloidal solution is called coagulation value. It is expressed in terms of millimoles/litre.",
    r"Coagulation value \(= \dfrac{\text{millimoles of electrolyte}}{\text{volume of sol in litre}}\)",
    r"Coagulating value \(= \dfrac{20 \times 0.5}{200} \times 1000 = 50\)"))

at(11)

q(88, "Thermodynamics",
  p(r"30.4 kJ of heat is required to melt one mole of sodium chloride and the entropy change at the melting point is 28.4 J \(\mathrm{K^{-1}\,mol^{-1}}\) at 1 atm. The melting point of sodium chloride is ____________ K (Nearest Integer)"),
  [], {"value": 1070, "tolerance": 0},
  p(r"\(\Delta S = \dfrac{\Delta H_{fus}}{T_{mp}}\)",
    r"\(28.4 = \dfrac{30.4 \times 1000}{T_{mp}}\)",
    r"\(T_{mp} = 1070.422\) K"))

q(89, "Solutions",
  p(r"The vapour pressure of 30% (w/v) aqueous solution of glucose is ____________ mm Hg at 25\(^\circ\)C.",
    r"[Given: The density of 30% (w/v) aqueous solution of glucose is 1.2 g \(\mathrm{cm^{-3}}\) and vapour pressure of pure water is 24 mm Hg.]",
    r"(Molar mass of glucose is 180 g \(\mathrm{mol^{-1}}\).)"),
  [], {"value": 23, "tolerance": 0},
  p(r"\(\dfrac{P^o - P_s}{P_s} = \dfrac{n}{N}\)",
    r"Density of solution = \(\dfrac{\text{Mass}}{\text{volume}}\); volume = 100 mL, so mass = 120 g",
    r"Weight of glucose = \(120 \times \dfrac{30}{100} = 36\) g",
    r"Weight of \(\mathrm{H_2O} = 120 - 36 = 84\) g",
    r"Mole of glucose = 36/180 = 0.2 mole",
    r"Mole of \(\mathrm{H_2O} = \dfrac{84}{18} = 4.67\) mole",
    r"\(\dfrac{24 - P_s}{P_s} = \dfrac{0.2}{4.67}\)",
    r"\(24 - P_s = 0.0428\,P_s\)",
    r"\(P_s = \dfrac{24}{1.0428} = 23.015\) mm Hg \(= 23\) mm Hg"))

q(90, "Chemical Kinetics",
  p(r"For a reversible reaction \(\mathrm{A \rightleftharpoons B}\), the \(\Delta H_{\text{forward reaction}} = 20\ \mathrm{kJ\ mol^{-1}}\). The activation energy of the uncatalysed forward reaction is 300 kJ \(\mathrm{mol^{-1}}\). When the reaction is catalysed keeping the reactant concentration same, the rate of the catalysed forward reaction at 27\(^\circ\)C is found to be same as that of the uncatalysed reaction at 327\(^\circ\)C. The activation energy of the catalysed backward reaction is ____________ kJ \(\mathrm{mol^{-1}}\)."),
  [], {"value": 130, "tolerance": 0},
  p(r"\(E_a = 300\) kJ/mol",
    r"\(\dfrac{E_a}{T} = \left(\dfrac{E_a^1}{T^1}\right)_{cat}\)",
    r"\(\dfrac{300}{600} = \dfrac{(E_a^1)_f}{300}\)",
    r"\((E_a^1)_f = 150\)",
    r"\(\Delta H = (E_a^1)_f - (E_a^1)_b\)",
    r"\(20 = 150 - (E_a^1)_b\)",
    r"\((E_a^1)_b = 130\) kJ/mol"))

paper.save()
