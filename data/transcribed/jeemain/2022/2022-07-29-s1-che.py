"""29 Jul 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-29-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p("Which of the following pair of molecules contain odd electron molecule and an expanded octet molecule ?"),
  opts(r"\(\mathrm{BCl_3}\) and \(\mathrm{SF_6}\)", r"NO and \(\mathrm{H_2SO_4}\)", r"\(\mathrm{SF_6}\) and \(\mathrm{H_2SO_4}\)", r"\(\mathrm{BCl_3}\) and NO"),
  ["B"],
  p(r"(A) \(\mathrm{BCl_3}\) - even electron molecule; \(\mathrm{SF_6}\) - expanded octet molecule.",
    r"(B) NO - odd electron molecule; \(\mathrm{H_2SO_4}\) - expanded octet.",
    r"(C) \(\mathrm{SF_6}\) - even electron molecule; \(\mathrm{H_2SO_4}\) - expanded octet.",
    r"(D) \(\mathrm{BCl_3}\) - even electron molecule; NO - odd electron molecule."))

q(2, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{N_{2(g)} + 3H_{2(g)} \rightleftharpoons 2NH_{3(g)}}\)", r"20 g &nbsp;&nbsp;&nbsp; 5 g",
    r"Consider the above reaction, the limiting reagent of the reaction and number of moles of \(\mathrm{NH_3}\) formed respectively are :"),
  opts(r"\(\mathrm{H_2}\), 1.42 moles", r"\(\mathrm{H_2}\), 0.71 moles", r"\(\mathrm{N_2}\), 1.42 moles", r"\(\mathrm{N_2}\), 0.71 moles"),
  ["C"],
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)",
    r"Moles: \(\mathrm{N_2} = \frac{20}{28}\), \(\mathrm{H_2} = \frac{5}{2}\)",
    r"Stoichiometric amount: \(\mathrm{N_2} = \frac{20/28}{1} = \frac{20}{28}\), \(\mathrm{H_2} = \frac{5/2}{3} = \frac{5}{6}\)",
    r"\(\therefore\) \(\mathrm{N_2}\) is the limiting reagent",
    r"\(\therefore\) \(n(\mathrm{NH_3}) = 2 \times n(\mathrm{N_2}) = 2 \times \frac{20}{28} = 1.42\)"))

at(3)

q(3, "Surface Chemistry",
  p(r"100 mL of 5% (w/v) solution of NaCl in water was prepared in 250 mL beaker. Albumin from the egg was poured into NaCl solution and stirred well. This resulted in a/an :"),
  opts("Lyophilic sol", "Lyophobic sol", "Emulsion", "Precipitate"),
  ["A"],
  p("Given in Lab manual", "This is process of Lyophilic sol formation."))

q(4, "Classification of Elements and Periodicity in Properties",
  p(r"The first ionization enthalpy of Na, Mg and Si, respectively, are : 496, 737 and 786 kJ \(\mathrm{mol^{-1}}\). The first ionization enthalpy (kJ \(\mathrm{mol^{-1}}\)) of Al is :"),
  opts("487", "768", "577", "856"),
  ["C"],
  p(r"I.E. Na \(\lt\) Al \(\lt\) Mg \(\lt\) Si",
    r"\(\because\) \(496 \lt \text{I.E. (Al)} \lt 737\)",
    r"Option (C), matches the condition, i.e. I.E. (Al) = 577 kJ \(\mathrm{mol^{-1}}\)"))

q(5, "General Principles and Processes of Isolation of Elements",
  p("In metallurgy the term “gangue” is used for :"),
  opts("Contamination of undesired earthy materials.", "Contamination of metals, other than desired metal.",
       "Minerals which are naturally occuring in pure form", "Magnetic impurities in an ore."),
  ["A"],
  p("Earthy and undesired materials present in the ore other then the desired metal is known as gangue."))

at(4)

q(6, "The d- and f-Block Elements",
  p("The reaction of zinc with excess of aqueous alkali, evolves hydrogen gas and gives :"),
  opts(r"\(\mathrm{Zn(OH)_2}\)", "ZnO", r"\(\mathrm{[Zn(OH)_4]^{2-}}\)", r"\(\mathrm{[ZnO_2]^{2-}}\)"),
  ["C", "D"],
  p("Zinc dissolves in excess of aqueous alkali.",
    r"\(\mathrm{Zn + 2OH^- + 2H_2O \longrightarrow [Zn(OH)_4]^{2-} + H_2\uparrow}\) (tetrahydroxozincate(II) ion)",
    "However, this reaction in NCERT is given as",
    r"\(\mathrm{Zn + 2NaOH \longrightarrow Na_2ZnO_2 + H_2\uparrow}\)",
    r"\(\mathrm{ZnO_2^{2-}}\) is anhydrous form of \(\mathrm{[Zn(OH)_4]^{2-}}\).",
    r"\(\mathrm{ZnO_2^{2-} + 2H_2O \rightleftharpoons [Zn(OH)_4]^{2-}}\)",
    r"So in aqueous medium best answer of this question is \(\mathrm{[Zn(OH)_4]^{2-}}\)."),
  key="Verified on review (NTA answer as quoted by Resonance: option D; Resonance: options C and D)",
  note="Both C and D are accepted: they are the same zincate product, written as [Zn(OH)4]2- (the actual species in aqueous alkali) and as ZnO2^2- (NCERT's Na2ZnO2); Zn(OH)2 and ZnO dissolve in excess alkali and are wrong.")

q(7, "The s-Block Elements",
  p("Lithium nitrate and sodium nitrate, when heated separately, respectively, give :"),
  opts(r"\(\mathrm{LiNO_2}\) and \(\mathrm{NaNO_2}\)", r"\(\mathrm{Li_2O}\) and \(\mathrm{Na_2O}\)", r"\(\mathrm{Li_2O}\) and \(\mathrm{NaNO_2}\)", r"\(\mathrm{LiNO_2}\) and \(\mathrm{Na_2O}\)"),
  ["C"],
  p(r"\(\mathrm{Li_2O}\), \(\mathrm{NaNO_2}\)",
    r"As per NCERT lithium nitrate when heated gives lithium oxide, \(\mathrm{Li_2O}\). Whereas other alkali metal nitrates decompose to give the corresponding nitrite.",
    r"\(\mathrm{4LiNO_3 \longrightarrow 2Li_2O + 4NO_2 + O_2}\)",
    r"\(\mathrm{2NaNO_3 \longrightarrow 2NaNO_2 + O_2}\)",
    r"However, the decomposition product of \(\mathrm{NaNO_3}\) are temperature dependent process as shown in the below reaction.",
    r"\(\mathrm{NaNO_3 \xrightarrow[500\,^\circ C]{\Delta} NaNO_2(s) + \frac{1}{2}O_2(g)}\), and on heating further to 800\(^\circ\)C, \(\mathrm{Na_2O(s) + N_2(g) + O_2(g)}\).",
    "As temperature is not mentioned, we can go by answer. (C)"))

at(5)

q(8, "Chemical Bonding and Molecular Structure",
  p(r"Number of lone pairs of electrons in the central atom of \(\mathrm{SCl_2}\), \(\mathrm{O_3}\), \(\mathrm{ClF_3}\) and \(\mathrm{SF_6}\), respectively, are :"),
  opts("0, 1, 2 and 2", "2, 1, 2 and 0", "1, 2, 2 and 0", "2, 1, 0 and 2"),
  ["B"],
  p(img(8, 5, (170, 400, 945, 550), "Lewis structures: SCl2 with two lone pairs on S (2 l.p.), O3 with one lone pair on the central O (1 l.p.), ClF3 with two lone pairs on Cl (2 l.p.), SF6 with no lone pair on S (0 l.p.)", level=215)))

q(9, "The d- and f-Block Elements",
  p("In following pairs, the one in which both transition metal ions are colourless is :"),
  opts(r"\(\mathrm{Sc^{3+}}\), \(\mathrm{Zn^{2+}}\)", r"\(\mathrm{Ti^{4+}}\), \(\mathrm{Cu^{2+}}\)", r"\(\mathrm{V^{2+}}\), \(\mathrm{Ti^{3+}}\)", r"\(\mathrm{Zn^{2+}}\), \(\mathrm{Mn^{2+}}\)"),
  ["A"],
  p(r"(A) \(\mathrm{Sc^{3+}}\), \(\mathrm{Zn^{2+}}\): \(3d^0\), \(3d^{10}\)",
    r"(B) \(\mathrm{Ti^{4+}}\), \(\mathrm{Cu^{2+}}\): \(3d^0\), \(3d^9\)",
    r"(C) \(\mathrm{V^{2+}}\), \(\mathrm{Ti^{3+}}\): \(3d^3\), \(3d^1\)",
    r"(D) \(\mathrm{Zn^{2+}}\), \(\mathrm{Mn^{2+}}\): \(3d^{10}\), \(3d^5\)"))

q(10, "The d- and f-Block Elements",
  p(r"In neutral or faintly alkaline medium, \(\mathrm{KMnO_4}\) being a powerful oxidant can oxidize, thiosulphate almost quantitatively, to sulphate. In this reaction overall change in oxidation state of manganese will be :"),
  opts("5", "1", "0", "3"),
  ["D"],
  p(r"\(\mathrm{8MnO_4^- + 3S_2O_3^{2-} + H_2O \longrightarrow 8MnO_2 + 6SO_4^{2-} + 2OH^-}\)",
    "Change in oxidation state of Mn is from +7 to +4 which is 3."))

at(6)

q(11, "Chemistry in Everyday Life",
  p("Which among the following pairs has only herbicides ?"),
  opts("Aldrin and Dieldrin", "Sodium chlorate and Aldrin", "Sodium arsinate and Dieldrin", "Sodium chlorate and sodium arsinite."),
  ["D"],
  p("Both sodium chlorate and sodium arsenate behave as herbicide."),
  note="The solution says \"sodium arsenate\" where option D has \"sodium arsinite\"; kept as printed. It does not change the answer.")

q(12, "Amines",
  p("Which among the following is the strongest Bronsted base ?"),
  [{"label": "A", "body": img(12, 6, (225, 500, 430, 702), "triethylamine: N bearing three ethyl groups", level=215)},
   {"label": "B", "body": img(12, 6, (610, 500, 760, 702), "diethylamine: N bearing H and two ethyl groups", level=215)},
   {"label": "C", "body": img(12, 6, (235, 698, 350, 862), "N-methyl-2,3-dihydropyrrole: a five-membered ring containing N-CH3 and one C=C double bond", level=215)},
   {"label": "D", "body": img(12, 6, (620, 730, 740, 862), "quinuclidine: a bicyclic tertiary amine with N at the bridgehead", level=215)}],
  ["D"],
  p(r"\(\mathrm{p}K_a\) of conjugate acid of " + img(12, 6, (385, 895, 485, 1000), "quinuclidine", level=215) + " = 11",
    r"\(\mathrm{p}K_a\) of conjugate acid of " + img(12, 6, (385, 1010, 565, 1240), "diethylamine: N bearing H and two ethyl groups", level=215) + " = 10.98"),
  key="Verified on review (NTA answer as quoted by Resonance: option D; Resonance: option B)",
  note="NTA (D) and Resonance (B) disagree; Resonance's own working (conjugate-acid pKa 11 for quinuclidine against 10.98 for diethylamine) supports D. Quinuclidine's lone pair is held back by the rigid cage, so it is unhindered for protonation and is the strongest base; triethylamine (10.75) and the enamine are weaker.")

at(7)

q(13, "Hydrocarbons",
  p("Which among the following pairs of the structures will give different products on ozonolysis ? (Consider the double bonds in the structures are rigid and not delocalized.)"),
  [{"label": "A", "body": img(13, 7, (230, 195, 775, 400), "pair of resonance structures of m-xylene (1,3-dimethylbenzene) joined by a double-headed arrow", level=215)},
   {"label": "B", "body": img(13, 7, (230, 405, 650, 675), "pair of resonance structures of p-xylene (1,4-dimethylbenzene) joined by a double-headed arrow", level=215)},
   {"label": "C", "body": img(13, 7, (230, 680, 790, 870), "pair of resonance structures of o-xylene (1,2-dimethylbenzene) joined by a double-headed arrow", level=215)},
   {"label": "D", "body": img(13, 7, (250, 870, 645, 1065), "pair of resonance structures of toluene joined by a double-headed arrow", level=215)}],
  ["C"],
  p("O-xylene has different resonating structures which will produce different ozonolysis products. m-xylene, p-xylene and toluene have identical resonating structures which will give identical ozonolysis products."))

at(8)

q(14, "Haloalkanes and Haloarenes",
  p(img(14, 8, (200, 120, 1040, 200), "1-chloropropane: with AgCN in C2H5OH-H2O it gives 'A' (major product), with NaCN in C2H5OH-H2O it gives 'B' (major product)", level=215),
    "Considering the above reactions, the compound ‘A’ and compound ‘B’ respectively are :"),
  [{"label": "A", "body": img(14, 8, (200, 255, 610, 322), "A is propyl isocyanide (propyl-N+≡C-) and B is propyl isocyanide", level=215)},
   {"label": "B", "body": img(14, 8, (200, 330, 610, 396), "A is propyl cyanide (propyl-C≡N) and B is propyl cyanide", level=215)},
   {"label": "C", "body": img(14, 8, (200, 408, 610, 472), "A is propyl isocyanide (propyl-N+≡C-) and B is propyl cyanide (propyl-C≡N)", level=215)},
   {"label": "D", "body": img(14, 8, (200, 483, 610, 546), "A is propyl cyanide (propyl-C≡N) and B is propyl isocyanide (propyl-N+≡C-)", level=215)}],
  ["C"],
  p(img(14, 8, (170, 570, 640, 730), "1-chloropropane + AgCN gives propyl isocyanide (major) + AgCl; 1-chloropropane + NaCN gives propyl cyanide (major) + NaCl", level=215)))

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(15, 8, (200, 755, 900, 1020), "4-hydroxybenzaldehyde treated with Br2 to give A, then with NH2OH to give B, then with P2O5 and heat to give C", level=215),
    "Consider the above reaction sequence, the Product ‘C’ is :"),
  [{"label": "A", "body": img(15, 8, (240, 1070, 520, 1275), "benzene ring with Br at positions 3 and 5 and CN at position 1", level=215)},
   {"label": "B", "body": img(15, 9, (250, 120, 510, 392), "benzene ring with OH at the top, Br at both positions next to it, and CHO opposite OH", level=215)},
   {"label": "C", "body": img(15, 9, (250, 398, 510, 598), "benzene ring with Br at positions 3 and 5 and CHO at position 1", level=215)},
   {"label": "D", "body": img(15, 9, (255, 600, 510, 862), "benzene ring with OH at the top, Br at both positions next to it, and CN opposite OH", level=215)}],
  ["D"],
  p(img(15, 9, (170, 890, 1000, 1045), "4-hydroxybenzaldehyde with Br2 gives 3,5-dibromo-4-hydroxybenzaldehyde; NH2OH gives the oxime (CH=N-OH); P2O5/heat gives 3,5-dibromo-4-hydroxybenzonitrile (CN)", level=215)))

at(9)

q(16, "Amines",
  p(img(16, 9, (200, 1065, 1070, 1275), "compound A (C8H6Cl2O) with NH3 gives C8H8ClNO, which with Br2/NaOH gives 4-chloro-3-methylaniline (benzene ring with NH2, Cl and CH3)", level=215),
    "Consider the above reaction, the compound ‘A’ is :"),
  [{"label": "A", "body": img(16, 10, (220, 125, 520, 335), "benzoyl chloride ring with Cl para to COCl and CH3 ortho to COCl", level=215)},
   {"label": "B", "body": img(16, 10, (650, 125, 980, 335), "benzoyl chloride ring with Cl at position 3 (meta) and CH3 at position 4 (para to COCl)", level=215)},
   {"label": "C", "body": img(16, 10, (225, 350, 520, 610), "benzoyl chloride ring with Cl at position 4 and CH3 at position 3", level=215)},
   {"label": "D", "body": img(16, 10, (660, 350, 950, 610), "benzaldehyde ring with Cl at position 4 and CH2Cl at position 3", level=215)}],
  ["C"],
  p(img(16, 10, (170, 630, 880, 790), "4-chloro-3-methylbenzoyl chloride with NH3 gives 4-chloro-3-methylbenzamide; Br2/OH- gives 4-chloro-3-methylaniline", level=215)))

at(10)

q(17, "Amines",
  p(img(17, 10, (200, 795, 870, 950), "benzenediazonium chloride + reagent A with NaOH gives a product (orange-red dye)", level=215),
    "Which among the following represent reagent ‘A’ ?"),
  [{"label": "A", "body": img(17, 10, (230, 1040, 520, 1175), "2-naphthol (naphthalene with OH at position 2)", level=215)},
   {"label": "B", "body": img(17, 10, (655, 990, 870, 1175), "1-naphthol (naphthalene with OH at position 1)", level=215)},
   {"label": "C", "body": img(17, 10, (230, 1175, 350, 1360), "aniline", level=215)},
   {"label": "D", "body": img(17, 10, (655, 1175, 860, 1360), "1-naphthylamine", level=215)}],
  ["A"],
  p(img(17, 11, (170, 125, 660, 268), "benzenediazonium chloride + beta-naphthol gives the red-orange azo dye (1-phenylazo-2-naphthol)", level=215)))

at(11)

q(18, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(18, 11, (200, 335, 960, 600), "4-aminobenzonitrile treated with (i) AlH(i-Bu)2 and (ii) H2O to give A, then with CH3CHO and dil. NaOH with heating to give B (major product)", level=215),
    "The product ‘B’ is :"),
  [{"label": "A", "body": img(18, 11, (225, 650, 670, 745), "OHC-C6H4-N=CH-CH3 (4-(ethylideneamino)benzaldehyde)", level=215)},
   {"label": "B", "body": img(18, 11, (225, 760, 700, 862), "H2N-C6H4-CH=CH-CHO (4-aminocinnamaldehyde)", level=215)},
   {"label": "C", "body": img(18, 11, (225, 865, 745, 965), "H2N-C6H4-CH2-N=CH-CH3", level=215)},
   {"label": "D", "body": img(18, 11, (225, 975, 700, 1086), "H2N-C6H4-C(=O)-N=CH-CHO", level=215)}],
  ["B"],
  p(r"DIBAL-H reduces the nitrile to the aldehyde: A = \(\mathrm{H_2N{-}C_6H_4{-}CHO}\) (4-aminobenzaldehyde).",
    r"With \(\mathrm{CH_3CHO}\) and dil. NaOH on heating, a cross aldol (Claisen-Schmidt) condensation follows: the enolate of \(\mathrm{CH_3CHO}\) adds to the aromatic aldehyde and the aldol dehydrates.",
    r"B = \(\mathrm{H_2N{-}C_6H_4{-}CH{=}CH{-}CHO}\) (4-aminocinnamaldehyde)"),
  key="Verified on review (printed key: option B)",
  note="The printed solution belonged to a different question (it continued with NH2OH and a Beckmann rearrangement); it is replaced with the working for this question. DIBAL-H gives 4-aminobenzaldehyde, and cross aldol condensation with CH3CHO gives 4-aminocinnamaldehyde, option B, the printed key.")

at(12)

q(19, "Chemistry in Everyday Life",
  p("Which of the following compounds is an example of hypnotic drug ?"),
  opts("Seldane", "Amytal", "Aspartame", "Prontosil"),
  ["B"],
  p(img(19, 12, (172, 398, 470, 552), "structure of Amytal (sodium salt of amobarbital): a barbiturate ring with an ethyl and an isopentyl group on the carbon between the two carbonyls and O-Na+ on the ring", level=215)))

q(20, "Alcohols, Phenols and Ethers",
  p(r"A compound ‘X’ is acidic and it is soluble in NaOH solution, but insoluble in \(\mathrm{NaHCO_3}\) solution. Compound ‘X’ also gives violet colour with neutral \(\mathrm{FeCl_3}\) solution. The compound ‘X’ is :"),
  [{"label": "A", "body": img(20, 12, (210, 635, 332, 825), "cyclohexanol", level=215)},
   {"label": "B", "body": img(20, 12, (420, 635, 540, 825), "phenol", level=215)},
   {"label": "C", "body": img(20, 12, (638, 635, 800, 825), "benzyl alcohol (benzene ring with CH2OH)", level=215)},
   {"label": "D", "body": img(20, 12, (855, 635, 990, 825), "cyclohexylmethanol (cyclohexane ring with CH2OH)", level=215)}],
  ["B"],
  p(r"\(\mathrm{6\,C_6H_5OH + FeCl_3 \longrightarrow [(C_6H_5O)_6Fe]^{3-}}\) (violet colour)"))

q(21, "Electrochemistry",
  p(r"Resistance of a conductivity cell (cell constant 129 \(\mathrm{m^{-1}}\)) filled with 74.5 ppm solution of KCl is 100 \(\Omega\) (labelled as solution 1). When the same cell is filled with KCl solution of 149 ppm, the resistance is 50 \(\Omega\) (labelled as solution 2). The ratio of molar conductivity of solution 1 and solution 2 is i.e. \(\frac{\Lambda_1}{\Lambda_2} = x \times 10^{-3}\). The value of \(x\) is ________. (Nearest integer)",
    r"Given, molar mass of KCl is 74.5 g \(\mathrm{mol^{-1}}\)."),
  [], {"value": 1000, "tolerance": 0},
  p(r"\(\frac{l}{A} = 129\ \mathrm{m^{-1}}\)",
    r"KCl solution 1: 74.5 ppm, \(R_1 = 100\ \Omega\); KCl solution 2: 149 ppm, \(R_2 = 50\ \Omega\)",
    r"Here, \(\frac{ppm_1}{ppm_2} = \frac{M_1}{M_2} = \left(\frac{w_1/M_0}{V} \times \frac{V}{w_2/M_0}\right)\)",
    r"\(\frac{\Lambda_1}{\Lambda_2} = \frac{k_1 \times \frac{1000}{M_1}}{k_2 \times \frac{1000}{M_2}} = \frac{k_1}{k_2} \times \frac{M_2}{M_1} = \frac{50}{100} \times 2\)",
    r"\(\frac{\Lambda_1}{\Lambda_2} = 1000 \times 10^{-3}\)",
    "Ans. 1000"),
  note="The printed solution writes the concentration ratio as M₁/M₂ and then uses M₁/M₂ in the conductivity ratio where it needs M₂/M₁; transcribed with the corrected ratio so the working agrees with the answer, 1000.")

at(13)

q(22, "The Solid State",
  p(r"Ionic radii of cation \(\mathrm{A^+}\) and anion \(\mathrm{B^-}\) are 102 and 181 pm respectively. These ions are allowed to crystallize into an ionic solid. This crystal has cubic close packing for \(\mathrm{B^-}\). \(\mathrm{A^+}\) is present in all octahedral voids. The edge length of the unit cell of the crystal AB is ________ pm. (Nearest Integer)"),
  [], {"value": 566, "tolerance": 0},
  p(r"\(a = 2(r_+ + r_-)\)", r"\(a = 2(102 + 181)\)", r"\(a = 2(283)\)", r"\(a = 566\) pm"),
  key="Verified on review (NTA answer as quoted by Resonance: 512; Resonance: 566)",
  note="NTA (512) and Resonance (566) disagree. 512 = 2√2 × 181 assumes the anions touch, but A+ (102 pm) is larger than an octahedral void (0.414 × 181 = 75 pm), so the cation-anion contact sets the edge: a = 2(102 + 181) = 566 pm.")

q(23, "Structure of Atom",
  p(r"The minimum uncertainty in the speed of an electron in an one dimensional region of length \(2a_0\) (Where \(a_0\) = Bohr radius 52.9 pm) is ________ km \(\mathrm{s^{-1}}\).",
    r"(Given : Mass of electron = \(9.1 \times 10^{-31}\) kg, Planck's constant h = \(6.63 \times 10^{-34}\) Js)"),
  [], {"value": 548, "tolerance": 0},
  p("Heisenberg's uncertainty principle",
    r"\(\Delta x \times \Delta P_x \geq \frac{h}{4\pi}\)",
    r"\(\Rightarrow 2a_0 \times m\Delta v_x = \frac{h}{4\pi}\) (minimum)",
    r"\(\Rightarrow \Delta v_x = \frac{h}{4\pi} \times \frac{1}{2a_0} \times \frac{1}{m}\)",
    r"\(= \frac{6.63 \times 10^{-34}}{4 \times 3.14 \times 2 \times 52.9 \times 10^{-12} \times 9.1 \times 10^{-31}}\)",
    r"\(= 548273\ \mathrm{m\,s^{-1}} = 548.273\ \mathrm{km\,s^{-1}} = 548\ \mathrm{km\,s^{-1}}\)"))

q(24, "Thermodynamics",
  p(r"When 600 mL of 0.2 M \(\mathrm{HNO_3}\) is mixed with 400 mL of 0.1 M NaOH solution in a flask, the rise in temperature of the flask is ________ \(\times 10^{-2}\) \(^\circ\)C.",
    r"(Enthalpy of neutralisation = 57 kJ \(\mathrm{mol^{-1}}\) and Specific heat of water = 4.2 \(\mathrm{J\,K^{-1}\,g^{-1}}\))",
    "(Neglect heat capacity of flask)"),
  [], {"value": 54, "tolerance": 0},
  p(r"\(\mathrm{HNO_3}\): 600 mL \(\times\) 0.2 M = 120 m mol; NaOH: 400 mL \(\times\) 0.1 M = 40 m mol",
    r"\(\mathrm{HNO_3 + NaOH \longrightarrow NaNO_3 + H_2O}\)",
    "Before: 120, 40; after: 80, 0, 40 m mol",
    r"\(\Delta_r H = 40\ \mathrm{m\,mol} \times (57 \times 10^3)\ \mathrm{J/mol} = 40 \times 10^{-3}\ \mathrm{mol} \times 57 \times 10^3\ \mathrm{J/mol} = 2280\ \mathrm{J}\)",
    r"\(mS\Delta T = 2280\)",
    r"\(\Rightarrow 1000\ \mathrm{mL} \times \frac{1\ \mathrm{g}}{\mathrm{mL}} \times 4.2 \times \Delta T = 2280\)",
    r"\(\Delta T = \frac{2280}{4.2} \times 10^{-3} = \frac{22800}{42} \times 10^{-3} = 542.86 \times 10^{-3}\)",
    r"\(\Delta T = 54.286 \times 10^{-2}\) K \(= 54.286 \times 10^{-2}\ ^\circ\)C",
    r"Ans. \(54.286 \approx 54\)"))

at(14)

q(25, "Solutions",
  p(r"If \(\mathrm{O_2}\) gas is bubbled through water at 303 K, the number of millimoles of \(\mathrm{O_2}\) gas that dissolve in 1 litre of water is ________. (Nearest Integer)",
    r"(Given : Henry's Law constant for \(\mathrm{O_2}\) at 303 K is 46.82 k bar and partial pressure of \(\mathrm{O_2}\) = 0.920 bar)",
    r"(Assume solubility of \(\mathrm{O_2}\) in water is too small, nearly negligible)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(P = K_H \times X\)",
    r"\(0.920\ \mathrm{bar} = 46.82 \times 10^3\ \mathrm{bar} \times \frac{\mathrm{mol\ of\ O_2}}{\mathrm{mol\ of\ H_2O}}\)",
    r"\(0.920 = 46.82 \times 10^3 \times \frac{\mathrm{mol\ of\ O_2}}{1000/18}\)",
    r"\(0.920 = 46.82 \times n_{O_2}\)",
    r"\(n_{O_2} = \frac{0.920}{46.82 \times 18} \Rightarrow 1.09 \times 10^{-3}\)",
    r"\(\Rightarrow\) m mol of \(\mathrm{O_2}\) = 1"))

q(26, "Equilibrium",
  p(r"If the solubility product of PbS is \(8 \times 10^{-28}\), then the solubility of PbS in pure water at 298 K is \(x \times 10^{-16}\) mol \(\mathrm{L^{-1}}\). The value of \(x\) is ________. (Nearest Integer)",
    r"[Given : \(\sqrt{2} = 1.41\)]"),
  [], {"value": 282, "tolerance": 0},
  p(r"\(K_{sp} = S^2\)",
    r"\(S = \sqrt{K_{sp}} = \sqrt{8 \times 10^{-28}} = 2\sqrt{2} \times 10^{-14}\)",
    r"\(= 2.82 \times 10^{-14} = 282 \times 10^{-16}\)",
    "Ans. 282"))

at(15)

q(27, "Chemical Kinetics",
  p(r"The reaction between X and Y is first order with respect to X and zero order with respect to Y.",
    '<table><thead><tr><th>Experiment</th><th>[X] / mol L<sup>-1</sup></th><th>[Y] / mol L<sup>-1</sup></th><th>Initial rate / mol L<sup>-1</sup> min<sup>-1</sup></th></tr></thead>'
    '<tbody><tr><td>I</td><td>0.1</td><td>0.1</td><td>\\(2 \\times 10^{-3}\\)</td></tr>'
    '<tr><td>II</td><td>L</td><td>0.2</td><td>\\(4 \\times 10^{-3}\\)</td></tr>'
    '<tr><td>III</td><td>0.4</td><td>0.4</td><td>\\(M \\times 10^{-3}\\)</td></tr>'
    '<tr><td>IV</td><td>0.1</td><td>0.2</td><td>\\(2 \\times 10^{-3}\\)</td></tr></tbody></table>',
    "Examine the data of table and calculate ratio of numerical values of M and L. (Nearest Integer)"),
  [], {"value": 40, "tolerance": 0},
  p(r"\(r = k[X][Y]^0 = k[X]\)",
    r"Using I &amp; II: \(\frac{4 \times 10^{-3}}{2 \times 10^{-3}} = \left(\frac{L}{0.1}\right) \Rightarrow L = 0.2\)",
    r"Using I &amp; III: \(\frac{M \times 10^{-3}}{2 \times 10^{-3}} = \frac{0.4}{0.1} \Rightarrow M = 8\)",
    r"\(\frac{M}{L} = \frac{8}{0.2} = 40\)",
    "Ans. 40"))

q(28, "Biomolecules",
  p("In a linear tetrapeptide (Constituted with different amino acids), (number of amino acids) − (number of peptide bonds) is ________."),
  [], {"value": 1, "tolerance": 0},
  p("In tetrapeptide", "No. of amino acids = 4", "No. of peptide bonds = 3", "Hence, (1)"))

q(29, "Hydrocarbons",
  p(r"In bromination of Propyne, with Bromine 1, 1, 2, 2-tetrabromopropane is obtained in 27% yield. The amount of 1, 1, 2, 2-tetrabromopropane obtained from 1 g of Bromine in this reaction is ________ \(\times 10^{-1}\) g. (Nearest integer)",
    "(Molar Mass : Bromine = 80 g/mol )"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{CH_3{-}C{\equiv}CH + 2Br_2 \xrightarrow{27\%\ yield} CH_3{-}CBr_2{-}CHBr_2}\)",
    r"\(= \frac{1}{160} \times \frac{1}{2} \times 360 \times 0.27\)",
    r"\(= 0.30375 = 3.0375 \times 10^{-1}\)",
    "Ans. 3"))

at(16)

q(30, "Coordination Compounds",
  p(r"\(\mathrm{[Fe(CN)_6]^{3-}}\) should be an inner orbital complex. Ignoring the pairing energy, the value of crystal field stabilization energy for this complex is (\(-\)) ________ \(\Delta_o\). (Nearest integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[Fe(CN)_6]^{3-}}\)",
    r"\(\mathrm{CN^-}\) is strong field ligand",
    r"\(\mathrm{Fe^{+3}}\) \(3d^5\) (\(t_{2g}^5 e_g^0\)): three orbitals of \(t_{2g}\) holding 2, 2 and 1 electrons; \(e_g\) empty",
    r"CFSE = 5 (\(-0.4\Delta_o\)) = \(-2.0\ \Delta_o\)",
    "Ans. (2)"),
  key="Verified on review (printed answer line: 1; printed solution: 2)",
  note="The answer line printed (1), contradicting the solution's Ans. (2). Fe3+ (3d5) with strong-field CN- is t2g5 eg0, so CFSE = 5 × (−0.4 Δo) = −2.0 Δo; the answer is 2.")

paper.save()
