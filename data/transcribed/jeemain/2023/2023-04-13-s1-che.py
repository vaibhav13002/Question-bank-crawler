"""13 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-13-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Hydrocarbons",
  p("In the following reaction 'X' is",
    r"\(\mathrm{CH_3(CH_2)_4CH_3 \xrightarrow[\Delta]{Anhy.\ AlCl_3,\ HCl} 'X'}\) (Major product)"),
  opts(img(61, 2, (198, 315, 360, 452), "option 1: cyclohexane, a six-membered ring of CH2 groups", level=215),
       r"\(\mathrm{Cl{-}CH_2{-}(CH_2)_4{-}CH_2Cl}\)",
       r"\(\mathrm{CH_3CH(CH_3){-}(CH_2)_2CH_3}\)",
       r"\(\mathrm{CH_3(CH_2)_4CH_2Cl}\)"),
  ["C"],
  p("This is isomerisation reaction of alkane."))

q(62, "Structure of Atom",
  p(r"The energy of an electron in the first Bohr orbit of hydrogen atom is \(-2.18 \times 10^{-18}\) J. Its energy in the third Bohr orbit is ________________"),
  opts("One third of this value", "Three times of this value", r"\(\dfrac{1}{27}\) of this value", r"\(\dfrac{1}{9}\) the of this value"),
  ["D"],
  p(r"\((E_H)_{n=1} = -2.18 \times 10^{-18}\) J",
    r"\((E_H)_{n} = (E_H)_{n=1} \times \dfrac{1}{n^2}\)",
    r"\((E_H)_{n=3} = (E_H)_{n=1} \times \dfrac{1}{9}\)",
    "Ans. 4"))

q(63, "The p-Block Elements",
  p(r"\(\mathrm{ClF_5}\) at room temperature is a:"),
  opts("Colourless gas with trigonal bipyramidal geometry.", "Colourless gas with square pyramidal geometry",
       "Colourless liquid with square pyramidal geometry", "Colourless liquid with trigonal bipyramidal geometry"),
  ["C"],
  p(r"\(\mathrm{ClF_5}\) is colourless liquid with square pyramidal geometry. (Refer to NCERT class XII Page No. = 206)",
    img(63, 3, (260, 135, 935, 735), "NCERT table 7.11, some properties of interhalogen compounds: type, formula, physical state and colour, and structure; ClF5, BrF5 and IF5 are square pyramidal, ClF5 is a colourless liquid")))

at(3)

q(64, "The d- and f-Block Elements",
  p("The pair of lanthanides in which both elements have high third-ionization energy is:"),
  opts("Eu, Yb", "Eu, Gd", "Dy, Gd", "Lu, Yb"),
  ["A"],
  p(r"Electronic configurations:",
    r"Europium (Eu): \(\mathrm{[Xe]\,4f^7 6s^2}\)",
    r"Gadolinium (Gd): \(\mathrm{[Xe]\,4f^7 5d^1 6s^2}\)",
    r"Dysprosium (Dy): \(\mathrm{[Xe]\,4f^{10} 6s^2}\)",
    r"Ytterbium (Yb): \(\mathrm{[Xe]\,4f^{14} 6s^2}\)",
    r"Lutetium (Lu): \(\mathrm{[Xe]\,4f^{14} 5d^1 6s^2}\)"))

q(65, "Alcohols, Phenols and Ethers",
  p(img(65, 4, (170, 150, 620, 275), "a tetralin (benzene ring fused to a six-membered ring) that carries, on the carbon next to the aromatic ring, an OH group and a CH2CH2NH2 chain, and that is spiro-fused at the neighbouring carbon to a cyclopentane ring; treated with (i) HCl and (ii) KOH gives B (major product)", level=215),
    "'B' is :"),
  opts(img(65, 4, (205, 315, 375, 450), "option 1: the tetralin skeleton with an exocyclic C=CH-CH2CH2... alkene on the carbon next to the aromatic ring, the cyclopentane spiro ring retained, and an NH2 group at the end of the chain", level=215),
       img(65, 4, (405, 320, 538, 452), "option 2: a ring-expanded fused tricyclic skeleton, benzene ring fused to two cyclohexane rings, with a CH2CH2NH2 chain at the ring-fusion carbon and no double bond", level=215),
       img(65, 4, (575, 310, 750, 450), "option 3: the tetralin skeleton with the spiro cyclopentane retained and a new spiro pyrrolidine ring (containing NH) at the carbon next to the aromatic ring", level=215),
       img(65, 4, (783, 332, 918, 452), "option 4: a ring-expanded fused tricyclic skeleton, benzene ring fused to two cyclohexane rings, with a C=C double bond in the middle ring next to the ring fusion and a CH2CH2NH2 chain at the ring-fusion carbon", level=215)),
  ["D"],
  p(img(65, 4, (170, 520, 650, 810), "mechanism: HCl protonates the OH and water leaves, giving a benzylic tertiary carbocation next to the spiro cyclopentane; ring expansion of the cyclopentane gives a six-membered ring with the cation on the new ring carbon; loss of a proton gives the alkene with the CH2CH2NH2 chain on the ring-fusion carbon", level=215)))

q(66, "Polymers",
  p("Match the following",
    "<strong>Column - A</strong>", "(a) Nylon 6", "(b) Vulcanized Rubber", "(c) cis-1,4-polyisoprene", "(d) Polychloroprene",
    "<strong>Column - B</strong>", "(I) Natural Rubber", "(II) Cross Linked", "(III) Caprolactam", "(IV) Neoprene",
    "Choose the correct answer from options given below :"),
  opts(r"a \(\rightarrow\) III, b \(\rightarrow\) II, c \(\rightarrow\) I, d \(\rightarrow\) IV", r"a \(\rightarrow\) II, b \(\rightarrow\) III, c \(\rightarrow\) IV, d \(\rightarrow\) I",
       r"a \(\rightarrow\) III, b \(\rightarrow\) IV, c \(\rightarrow\) I, d \(\rightarrow\) II", r"a \(\rightarrow\) IV, b \(\rightarrow\) III, c \(\rightarrow\) II, d \(\rightarrow\) I"),
  ["A"],
  p("NCERT based"))

q(67, "The s-Block Elements",
  p(r"\(\mathrm{Be(OH)_2}\) reacts with \(\mathrm{Sr(OH)_2}\) to yield an ionic salt. Choose the incorrect option related to this reaction from the following:"),
  opts("The reaction is an example of acid - base neutralization reaction.", "Both Sr and Be elements are present in the ionic salt.",
       "Be is tetrahedrally coordinated in the ionic salt.", "The element Be is present in the cationic part of the ionic salt."),
  ["D"],
  p(r"\(\underset{\text{base}}{\mathrm{Sr(OH)_2}} + \underset{\text{acid (amphoteric in nature)}}{\mathrm{Be(OH)_2}} \longrightarrow \mathrm{Sr[Be(OH)_4]}\) or \(\mathrm{SrBeO_2}\)"))

at(5)

q(68, "Haloalkanes and Haloarenes",
  p(r"2-Methyl propyl bromide reacts with \(\mathrm{C_2H_5O^-}\) and gives 'A' whereas on reaction with \(\mathrm{C_2H_5OH}\) it gives 'B'. The mechanism followed in these reactions and the products 'A' and 'B' respectively are:"),
  opts(r"\(\mathrm{S_N1}\), A = tert-butyl ethyl ether; \(\mathrm{S_N2}\), B = iso-butyl ethyl ether",
       r"\(\mathrm{S_N2}\), A = 2-butyl ethyl ether; \(\mathrm{S_N2}\), B = iso-butyl ethyl ether",
       r"\(\mathrm{S_N2}\), A = iso-butyl ethyl ether; \(\mathrm{S_N1}\), B = tert-butyl ethyl ether",
       r"\(\mathrm{S_N1}\), A = tert-butyl ethyl ether; \(\mathrm{S_N1}\), B = 2-butyl ethyl ether"),
  ["C"],
  p(img(68, 5, (170, 286, 660, 575), "2-methylpropyl bromide with EtO- (SN2) gives isobutyl ethyl ether (2-methylpropyl-O-Et); with EtOH (SN1) it forms the primary carbocation, which shifts a hydride to give the tertiary carbocation and then tert-butyl ethyl ether, (CH3)3C-OC2H5", level=215)))

q(69, "Surface Chemistry",
  p("What happens when a lyophilic sol is added to a lyophobic sol?"),
  opts("Film of lyophobic sol is formed over lyophilic sol.", "Lyophobic sol is coagulated",
       "Film of lyophilic sol is formed over lyophobic sol.", "Lyophilic sol is dispersed in lyophobic sol."),
  ["C"],
  p("Lyophilic colloids have a unique property of protecting lyophobic colloids. When a lyophilic sol is added to the lyophobic sol, the lyophilic particles form a layer around lyophobic particles and thus protect the latter from electrolytes."))

q(70, "Environmental Chemistry",
  p("The radical which mainly causes ozone depletion in the presence of UV radiations is :"),
  opts(r"\(\mathrm{\dot{O}H}\)", r"\(\mathrm{CH_3^{\bullet}}\)", r"\(\mathrm{NO^{\bullet}}\)", r"\(\mathrm{Cl^{\bullet}}\)"),
  ["D"],
  p(r"\(\mathrm{CF_2Cl_2(g) \xrightarrow{UV} \dot{C}l(g) + \dot{C}F_2Cl(g)}\)",
    "The chlorine radicals are continuously regenerated and cause breakdown of ozone layer."))

q(71, "Biomolecules",
  p(r"D-(+)-Glyceraldehyde \(\xrightarrow[\mathrm{(ii)\ H_2O/H^+}]{\mathrm{(i)\ HCN}}\) \(\xrightarrow{\mathrm{(iii)\ HNO_3}}\)",
    "The products formed in the above reaction are"),
  opts("One optically active and one meso product", "Two optically inactive products",
       "One optically inactive and one meso product.", "Two optically active products"),
  ["A"],
  p(img(71, 6, (170, 125, 770, 605), "D-glyceraldehyde (CHO on top, H and OH on the right and left, CH2OH at the bottom) with HCN gives the cyanohydrin, which on hydrolysis gives the hydroxy acid; HNO3 oxidation gives two tartaric acids: one chiral (HO-H, H-OH between COOH groups) and one meso (H-OH, H-OH, between COOH groups)", level=215)))

at(6)

q(72, "Classification of Elements and Periodicity in Properties",
  p(r"Which of the following statements are <strong>not</strong> correct?",
    "A. The electron gain enthalpy of F is more negative than that of Cl.",
    "B. Ionization enthalpy decreases in a group of periodic table.",
    "C. The electronegativity of an atom depends upon the atoms bonded to it.",
    r"D. \(\mathrm{Al_2O_3}\) and NO are examples of amphoteric oxides.",
    "Choose the most appropriate answer from the options given below:"),
  opts("B and D Only", "A, B, C and D", "A, B and D Only", "A, C and D Only"),
  ["C"],
  p(r"Option (A): \(\Delta H_{eg}\) (kJ/mole): F = \(-328\), Cl = \(-349\). So option (A) is incorrect.",
    "Option (B): ionisation enthalpy always does not decrease in a group in periodic table (exception in Boron family and d-block groups). So option (B) is incorrect.",
    "Option (C): The electronegativity of an element depends upon the atoms bonded to it (Reference NCERT Class XI Topic periodic table Page no. 88). Option (C) is correct.",
    r"Option (D): \(\mathrm{Al_2O_3}\) is amphoteric but NO is neutral oxide so option 'D' is incorrect."),
  key='Verified on review (NTA key: option 4, Resonance: option 3)',
  note="NTA's key (A, C and D) treats statement C as incorrect, but NCERT states that the electronegativity of an element varies with the atom it is bonded to, so C is correct. A and D are plainly incorrect, and B fails as a general rule (Ga, Tl and the 5d metals are exceptions), so the only option that fits is (3), A, B and D.")

at(8)

q(73, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Among the following compounds, the one which shows highest dipole moment is"),
  opts(img(73, 8, (205, 180, 345, 255), "option 1: a cyclopropane ring joined by a double bond to a cyclopentadiene ring (calicene-type, triafulvene-like)", level=215),
       img(73, 8, (418, 178, 592, 262), "option 2: two cyclohexadiene rings joined by a central C=C double bond", level=215),
       img(73, 8, (636, 183, 810, 257), "option 3: two cyclopentadiene-type rings joined by a central C=C double bond", level=215),
       img(73, 8, (850, 150, 930, 252), "option 4: cyclopropanone, a three-membered ring with C=O", level=215)),
  ["A"],
  p(img(73, 8, (170, 290, 378, 430), "the cyclopropene-cyclopentadiene compound with its C=C double bond polarised to a dipolar form: the three-membered ring carries a positive charge (aromatic cyclopropenyl cation) and the five-membered ring carries a negative charge (aromatic cyclopentadienyl anion)", level=215),
    "Both rings become aromatic, that is why it is the most polar compound."))

q(74, "Hydrogen",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> Permutit process is more efficient compared to the synthetic resin method for the softening of water.",
    "<strong>Statement II:</strong> Synthetic resin method results in the formation of soluble sodium salts.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both the Statements I and II are incorrect", "Statement I is incorrect but Statement II is correct",
       "Statement I is correct but Statement II is incorrect", "Both the Statements I and II are correct"),
  ["B"],
  p(r"S\(_1\) \(\Rightarrow\) Synthetic resins method is more efficient than zeolite process or Permutit process.",
    r"S\(_2\) \(\Rightarrow\) Synthetic resins method results soluble sodium salt with insoluble compound of \(\mathrm{Ca^{2+}}\) or \(\mathrm{Mg^{2+}}\).",
    r"\(\mathrm{2RNa(s) + M^{2+}(aq) \rightarrow R_2M(s) + 2Na^{+}(aq)}\)",
    "Reference NCERT Class XI Topic Hydrogen Page No. 284: hard water is softened by using synthetic cation exchangers. This method is more efficient than zeolite process. Cation exchange resins contain large organic molecule with -SO3H group and are water insoluble.",
    "So correct answer (2)"),
  key='Verified on review (NTA key: option 1, Resonance: option 2)',
  note="Statement I is wrong: NCERT says the synthetic resin method is more efficient than the zeolite (permutit) process. Statement II is right: the RNa cation exchanger releases Na+ into the water (2RNa + M2+ -> R2M + 2Na+), giving soluble sodium salts. So the answer is option (2), not NTA's (1).")

at(9)

q(75, "Amines",
  p(img(75, 9, (170, 150, 620, 280), "N-methyl-2-pyrrolidone, a five-membered lactam ring with N-methyl and a C=O, treated with (i) NaOH, heat and (ii) H+ gives A (major product)", level=215),
    "'A' is"),
  opts(img(75, 9, (205, 295, 335, 385), "option 1: a five-membered ring containing N-methyl and a C(OH)=C double bond next to the nitrogen (cyclic enol form)", level=215),
       img(75, 9, (560, 335, 885, 385), "option 2: the open-chain amino acid MeHN-CH2CH2CH2-COOH", level=215),
       img(75, 9, (205, 455, 462, 505), "option 3: the open-chain amino aldehyde MeHN-CH2CH2CH2-CHO", level=215),
       img(75, 9, (560, 385, 700, 505), "option 4: a five-membered ring containing N-methyl with a gem-diol carbon, C(OH)2", level=215)),
  ["B"],
  p(r"The lactam (N-methylpyrrolidone) on hydrolysis with NaOH/\(\mathrm{H_2O}\) gives \(\mathrm{Me{-}NH{-}CH_2{-}CH_2{-}CH_2{-}COOH}\)."))

q(76, "The p-Block Elements",
  p("The incorrect statement from the following for borazine is:"),
  opts("It has electronic delocalization.", "It contains banana bonds.", "It is a cyclic compound.", "It can react with water."),
  ["B"],
  p(r"Borazine \(\Rightarrow \mathrm{B_3N_3H_6}\)",
    "(i) The structure of borazine is similar to that of benzene, so it has electronic delocalization.",
    "(ii) It does not contain banana bonds.",
    "(iii) It is a cyclic compound.",
    "(iv) It reacts with water. Borazine decomposes slowly and is hydrolysed to \\(\\mathrm{NH_3}\\) and boric acid:",
    r"\(\mathrm{B_3N_3H_6 + 9H_2O \longrightarrow 3NH_3 + 3H_3BO_3 + 3H_2}\)"),
  key='Verified on review (NTA key: option 4, Resonance: option 2)',
  note="Borazine is cyclic, has delocalised pi electrons and is hydrolysed by water (to NH3, H3BO3 and H2), so statements 1, 3 and 4 are correct. It has no banana (3-centre) bonds, so the incorrect statement is option (2), not NTA's (4).")

at(10)

q(77, "Organic Chemistry: Some Basic Principles and Techniques",
  p(img(77, 10, (170, 125, 520, 225), "a cyclobutyl ring (A, left) and a cyclopentyl ring (B, right) joined through a CH(OH) carbon, treated with H+ and heat to give the major product", level=215),
    "In the above reaction, left hand side and right hand side rings are named as 'A' and 'B' respectively. They undergo ring expansion. The correct statement for this process is:"),
  opts("Only A will become 6 membered.", "Finally both rings will become five membered each.",
       "Ring expansion can go upto seven membered rings", "Finally both rings will become six membered each."),
  ["D"],
  p(img(77, 10, (170, 385, 870, 515), "the alcohol is protonated and loses water to give a carbocation between the cyclobutyl ring A and the cyclopentyl ring B; ring expansion and rearrangement give a fused bicyclic (decalin-type) skeleton of two six-membered rings with the carbocation at the ring fusion", level=215)))

q(78, "Coordination Compounds",
  p("The mismatched combinations are",
    "A. Chlorophyll - Co",
    "B. Water hardness - EDTA",
    r"C. Photography - \(\mathrm{[Ag(CN)_2]^-}\)",
    r"D. Wilkinson catalyst - \(\mathrm{[(Ph_3P)_3RhCl]}\)",
    "E. Chelating ligand - D-Penicillamine",
    "Choose the correct answer from the options given below :"),
  opts("D and E Only", "A, C, and E Only", "A and C Only", "A and E Only"),
  ["C"],
  p("Chlorophyll is complex of Mg"))

q(79, "General Principles and Processes of Isolation of Elements",
  p("Which one of the following is most likely a mismatch?"),
  opts("Titanium - van Arkel Method", "Zinc - Liquation", "Copper - Electrolysis", "Nickel - Mond process"),
  ["B"],
  p("The usual refining methods are:",
    "Titanium - Van Arkel Method.", "Zinc - Distillation (liquation is used for low-melting metals such as tin).", "Copper - Electrolysis.", "Nickel - Mond process.",
    "Purification or refining of metals. Physical methods: (i) Liquation process: this process is used for the purification of the metal, which itself is readily fusible, but the impurities present in it are not, i.e., the impurities are infusible. In other words, the melting point of the metal to be purified should be lower than that of each of the impurities associated with the metal. This process is used for the purification of Sn and Zn. Example: purification of crude zinc. The crude zinc or the spelter is melted on the slopping hearth of a reverberatory furnace. Molten zinc flows down while the non-fusible impurities are left on the hearth.",
    "(ii) Fractional distillation process: this process is used to purify those metals which themselves are volatile and the impurities in them are nonvolatile and vice-versa. Zn, Cd and Hg are purified by this process.",
    "Result: liquation can be applied to zinc, but the standard method for zinc is distillation, so the pair most likely to be a mismatch is Zinc - Liquation."),
  key='Verified on review (NTA key: option 2, Resonance: drop the question)',
  note="Resonance argued that all four pairs are correct and the question should be dropped. NCERT gives liquation for low-melting metals such as tin and distillation for zinc, so Zinc - Liquation is the most likely mismatch, NTA's option (2). The first and last lines of the printed working have been corrected to reach this.")

at(11)

q(80, "Chemical Bonding and Molecular Structure",
  p("In which of the following processes, the bond order increases and paramagnetic character changes to diamagnetic one?"),
  opts(r"\(\mathrm{O_2 \rightarrow O_2^+}\)", r"\(\mathrm{N_2 \rightarrow N_2^+}\)", r"\(\mathrm{O_2 \rightarrow O_2^{2-}}\)", r"\(\mathrm{NO \rightarrow NO^+}\)"),
  ["D"],
  p(img(80, 11, (160, 465, 1100, 825), "table of molecule or ion, molecular orbital electronic configuration, bond order and magnetic behaviour: N2 bond order 3 diamagnetic; N2+ 2.5 paramagnetic; O2 2 paramagnetic; O2+ 2.5 paramagnetic; O2 2- 1.0 diamagnetic; NO 2.5 paramagnetic; NO+ 3 diamagnetic", level=215)))

q(81, "Electrochemistry",
  p(r"A metal surface of \(100\ \mathrm{cm^2}\) area has to be coated with nickel layer of thickness 0.001 mm. A current of 2A was passed through a solution of \(\mathrm{Ni(NO_3)_2}\) for 'x' seconds to coat the desired layer. The value of x is ______ (Nearest integer) (\(\rho_{Ni}\) (density of Nickel) is \(10\ \mathrm{g\ mL^{-1}}\), molar mass of Nickel is \(60\ \mathrm{g\ mol^{-1}}\), \(F = 96500\ \mathrm{C\ mol^{-1}}\))"),
  [], {"value": 16, "tolerance": 0},
  p(r"Mass of Ni deposited \(= [A \times \text{thickness}] \times\) density",
    r"\(= [100 \times 10^{-4}] \times 10 = 0.1\) gram.",
    r"\(w = Z\,i\,t\)",
    r"\(0.1 = \left(\dfrac{E}{96500}\right) \times i \times t\)",
    r"\(0.1 = \left(\dfrac{60}{2 \times 96500}\right) \times 2 \times t\)",
    r"\(t = 16.08\) sec.", "Ans. 16"))

at(12)

q(82, "Redox Reactions",
  p(r"\(\mathrm{KMnO_4}\) is titrated with ferrous ammonium sulphate hexahydrate in presence of dilute \(\mathrm{H_2SO_4}\). Number of water molecules produced for 2 molecules of \(\mathrm{KMnO_4}\) is ____________"),
  [], {"value": 68, "tolerance": 0},
  p(r"\(\mathrm{KMnO_4 + FeSO_4(NH_4)_2SO_4 \cdot 6H_2O}\)",
    r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}\)",
    r"\(\mathrm{Fe^{2+} \longrightarrow Fe^{3+} + e^-}\)",
    r"\(\mathrm{MnO_4^- + 5Fe^{2+} + 8H^+ \longrightarrow Mn^{2+} + 5Fe^{3+} + 4H_2O}\)",
    "For 2 mole of permanganate: 10 mole of \\(\\mathrm{Fe^{2+}}\\), and 8 mole of water from the redox reaction.",
    "Total water molecules produced:",
    r"(i) From 10 molecules of used \(\mathrm{FeSO_4 \cdot (NH_4)_2SO_4 \cdot 6H_2O}\) = 10 \(\times\) 6 = 60",
    "(ii) From redox reaction = 8",
    "Total produced water molecules = 68."))

q(83, "Some Basic Concepts of Chemistry",
  p(r"An organic compound gives 0.220 g of \(\mathrm{CO_2}\) and 0.126 g of \(\mathrm{H_2O}\) on complete combustion. If the % of carbon is 24 then the % of hydrogen is __________ \(\times 10^{-1}\) (Nearest integer)"),
  [], {"value": 56, "tolerance": 0},
  p(r"\(n_{CO_2} = \dfrac{0.220}{44} = 0.005 \longrightarrow n_C = 0.005\)",
    r"\(n_{H_2O} = \dfrac{0.126}{18} = 0.007 \longrightarrow n_H = 0.014\)",
    r"\(m_C = 0.06\)",
    r"\(\dfrac{m_C}{m_H} = \dfrac{0.06}{0.014} = \dfrac{24}{x\%}\)",
    r"\(x\% = 5.6\% = 56 \times 10^{-1}\)"))

q(84, "Chemical Kinetics",
  p(r"\(t_{87.5}\) is the time required for the reaction to undergo 87.5% completion and \(t_{50}\) is the time required for the reaction to undergo 50% completion. The relation between \(t_{87.5}\) and \(t_{50}\) for a first order reaction is \(t_{87.5} = x \times t_{50}\). The value of x is ______. (Nearest integer)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(t_{87.5\%} = 3 \times t_{50\%}\)"))

q(85, "Thermodynamics",
  p(r"\(\mathrm{A_2 + B_2 \rightarrow 2AB}\). \(\Delta H_f^0 = -200\ \mathrm{kJ\ mol^{-1}}\)",
    r"AB, \(\mathrm{A_2}\) and \(\mathrm{B_2}\) are diatomic molecules. If the bond enthalpies of \(\mathrm{A_2}\), \(\mathrm{B_2}\) and AB are in the ratio 1 : 0.5 : 1, then the bond enthalpy of \(\mathrm{A_2}\) is ______________ kJ \(\mathrm{mol^{-1}}\) (Nearest integer)"),
  [], {"value": 400, "tolerance": 0},
  p(r"Let the bond enthalpies of \(\mathrm{A_2}\), \(\mathrm{B_2}\) and AB be \(x\), \(x/2\) and \(x\). Breaking \(\mathrm{A_2}\) and \(\mathrm{B_2}\) into atoms absorbs \(x\) and \(x/2\); forming 2 AB releases \(2x\).",
    r"\(\Delta H = x + x/2 - 2x = -200\)",
    r"\(-x/2 = -200\)",
    r"\(x = 400\) kJ"))

at(13)

q(86, "Some Basic Concepts of Chemistry",
  p(r"20 mL of calcium hydroxide was consumed when it was reacted with 10 mL of unknown solution of \(\mathrm{H_2SO_4}\). Also 20 mL standard solution of 0.5 M HCl containing 2 drops of phenolphthalein was titrated with calcium hydroxide. The mixture showed pink colour when burette displayed the value of 35.5 mL whereas the burette showed 25.5 mL initially. The concentration of \(\mathrm{H_2SO_4}\) is ____________ M. (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"(i) \(\mathrm{Ca(OH)_2 + 2HCl \longrightarrow CaCl_2 + 2H_2O}\)",
    r"Millimoles: \(M_1 \times 10\) and \((2 \times M_1)\,10\)",
    r"Millimole of HCl \(= (2 \times M_1)\,10 = 0.5 \times 20\)",
    r"\(M_{Ca(OH)_2} = 0.5\) M",
    r"(ii) With \(\mathrm{H_2SO_4}\): \(\mathrm{Ca(OH)_2 + H_2SO_4 \longrightarrow CaSO_4 + 2H_2O}\)",
    r"\(0.5 \times 20 = M_2 \times 10\)",
    r"\(M_2 = 1\)",
    r"Molarity of \(\mathrm{H_2SO_4} = 1\)", "Ans. 1"))

q(87, "Equilibrium",
  p(r"25.0 mL of 0.050 M \(\mathrm{Ba(NO_3)_2}\) is mixed with 25.0 mL of 0.020 M NaF. \(K_{sp}\) of \(\mathrm{BaF_2}\) is \(0.5 \times 10^{-6}\) at 298 K. The ratio of \(\mathrm{[Ba^{2+}][F^-]^2}\) and \(K_{sp}\) is (Nearest integer)"),
  [], {"value": 5, "tolerance": 0},
  p("On mixing equal volume concentration is half.",
    r"\(\mathrm{[Ba^{2+}]} = \dfrac{0.05}{2} = 0.025\)",
    r"\(\mathrm{[F^-]} = \dfrac{0.02}{2} = 0.01\)",
    r"\(K_{IP}\,[\mathrm{BaF_2}] = \mathrm{[Ba^{2+}][F^-]^2} = 2.5 \times 10^{-2} \times (10^{-2})^2 = 2.5 \times 10^{-6}\)",
    r"as \(K_{IP} > K_{SP}\) so precipitation occurs. As solution is super saturated so maximum possible value of \(K_{IP}\) is equal to \(K_{SP}\)",
    r"so \(\dfrac{\mathrm{[Ba^{2+}][F^-]^2}}{K_{SP}} = 1\)"),
  status='NEEDS_REVIEW',
  key="NTA answer as quoted by Resonance (Resonance's own answer: 1)",
  note="Two readings are possible. The ionic product just after mixing, 0.025 x (0.01)^2 = 2.5 x 10^-6, divided by Ksp gives 5 (NTA's key); at equilibrium, after BaF2 precipitates, the product equals Ksp and the ratio is 1 (Resonance's working). Check NTA's final answer key for this question. Best answer: 5, since the question appears to test the ionic product on mixing.")

q(88, "Alcohols, Phenols and Ethers",
  p("For the given reaction",
    img(88, 13, (180, 975, 585, 1140), "the alcohol A, 2,2,4-trimethylpentan-3-ol: (CH3)3C-CH(OH)-CH(CH3)2, treated with H+ and heat", level=215),
    "The total number of possible products formed by tertiary carbocation of A is _______."),
  [], {"value": 4, "tolerance": 0},
  p(img(88, 13, (170, 1215, 520, 1385), "protonation and loss of water gives a secondary carbocation next to the tert-butyl group; a methyl shift gives the tertiary carbocation; the first product shown is the alkene CH2=C(CH3)-CH(CH3)2, marked (d + l)", level=215),
    img(88, 14, (170, 125, 520, 490), "the remaining alkene products from the tertiary carbocation: (2) the tetrasubstituted alkene (CH3)2C=C(CH3)-CH(CH3)2 type, (3) the trisubstituted alkene (CH3)3C-CH=C(CH3)2 type, and (4) the alkene (CH3)3C-CH2-C(CH3)=CH2 type, each marked (1)", level=215)),
  status='NEEDS_REVIEW',
  key="NTA answer as quoted by Resonance (Resonance's own answer: 5)",
  note="The tertiary carbocations (from a methyl shift and from a hydride shift of the secondary cation) give four different alkenes; one of them, CH2=C(CH3)-CH(CH3)-CH(CH3)2, is chiral and forms as a d/l pair. So the count is 4 if enantiomers are not counted separately (NTA) and 5 if they are (Resonance). Check NTA's final answer key; best answer: 4.")

at(14)

q(89, "States of Matter",
  p(r"A certain quantity of real gas occupies a volume of 0.15 \(\mathrm{dm^3}\) at 100 atm and 500 K when its compressibility factor is 1.07. Its volume at 300 atm and 300 K (when its compressibility factor is 1.4) is ____________ \(\times 10^{-4}\ \mathrm{dm^3}\) (Nearest integer)"),
  [], {"value": 393, "tolerance": 0},
  p("For real gas",
    r"\(PV = ZnRT\)",
    r"\(\dfrac{P_1V_1}{P_2V_2} = \dfrac{Z_1(nR)T_1}{Z_2(nR)T_2}\)",
    r"\(\Rightarrow \dfrac{100 \times 0.15}{300 \times V_2} = \dfrac{1.07 \times 500}{1.4 \times 300}\)",
    r"\(V_2 = 0.03925\ \mathrm{dm^3} = 392.5234 \times 10^{-4}\ \mathrm{dm^3}\)",
    "on rounding of the Nearest integer = 393"),
  key='Verified on review (NTA key as printed: 292, Resonance: 393)',
  note="The NTA answer printed by the source, 292, does not follow from the data: V2 = (100 x 0.15 x 1.4 x 300)/(300 x 1.07 x 500) = 0.03925 dm^3 = 392.5 x 10^-4 dm^3, so the answer is 393. The printed working's unit (392.5234 dm^3) has been corrected to x 10^-4 dm^3.")

q(90, "Solutions",
  p(r"Solution of 12 g of non-electrolyte (A) prepared by dissolving it in 1000 mL of water exerts the same osmotic pressure as that of 0.05 M glucose solution at the same temperature. The empirical formula of A is \(\mathrm{CH_2O}\). The molecular mass of A is ________ g. (Nearest integer)"),
  [], {"value": 240, "tolerance": 0},
  p("For isotonic solution",
    r"\(\pi_1 = \pi_2\)",
    r"\(C_1 = C_2\) (for nonelectrolyte)",
    r"\(\left(\dfrac{12}{M_A \times 1}\right) = 0.05\)",
    r"\(M_A = 240\)"))

paper.save()
