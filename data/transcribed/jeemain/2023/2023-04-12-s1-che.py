"""12 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-12-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Hydrocarbons",
  p(r"2-hexene \(\xrightarrow[\text{(ii) } \mathrm{H_2O}]{\text{(i) } \mathrm{O_3}}\) Products",
    "The two products formed in above reaction are -"),
  opts("Butanoic acid and acetaldehyde", "Butanal and acetic acid", "Butanoic acid and acetic acid", "Butanal and acetaldehyde"),
  ["C"],
  p("This is oxidative Ozonolysis of alkene which will give carboxylic acid",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CH_2{-}CH_3 \xrightarrow{O_3/H_2O_2} CH_3{-}COOH + CH_3{-}CH_2{-}CH_2{-}COOH}\)"))

q(62, "Amines",
  p("The incorrect statement regarding the reaction given below is",
    img(62, 2, (385, 648, 775, 775), "N,N-dimethylaniline (a benzene ring bearing an N(CH3)2 group) treated with NaNO2 and HX gives product B", level=215)),
  opts("'B' is N-nitroso ammonium compound", "The product 'B' formed in the above reaction is p-nitroso compound at low temperature",
       "The electrophile involved in the reaction is NO<sup>+</sup>", "The reaction occurs at low temperature"),
  ["A"],
  p(img(62, 2, (170, 895, 600, 1030), "N,N-dimethylaniline with NaNO2 + HX gives the ring nitroso compound, N,N-dimethyl-nitrosoaniline with N=O on the ring", level=215)))

q(63, "Hydrogen",
  p("Match list I with List II.",
    "<strong>List - I</strong>", "A. Electron deficient hydride", "B. Electron rich hydride", "C. Electron precise hydride", "D. Saline hydride",
    "<strong>List - II</strong>", r"I. \(\mathrm{MgH_2}\)", "II. HF", r"III. \(\mathrm{B_2H_6}\)", r"IV. \(\mathrm{CH_4}\)",
    "Choose the correct answer from the options given below."),
  opts("A-II, B-III, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-II, B-III, C-I, D-III", "A-III, B-II, C-IV, D-I"),
  ["D"],
  p(r"Electron deficient hydride : Hydride which of not sufficient number of electron to form normal covalent bond. e.g. Hydride of group 13 (\(\mathrm{BH_3}\), (\(\mathrm{B_2H_6}\)), \(\mathrm{AlH_3}\)(\(\mathrm{Al_2H_6}\)))",
    r"Electron precise hydride : hydride which contain sufficient valence electron to form covalent bond e.g. Hydride of group 14 (\(\mathrm{CH_4}\), \(\mathrm{SiH_4}\), \(\mathrm{GeH_4}\), \(\mathrm{SnH_4}\), \(\mathrm{PbH_4}\))",
    r"Electron rich hydride which contains excess of valence electron to form covalent bond. e.g. Hydride of group 15 (\(\mathrm{NH_3}\), \(\mathrm{PH_3}\)), and hydride of group 17 (HF, HCl, Br)",
    r"Saline hydride : hydrides of Alkaline and alkaline earth metal e.g. (NaH, KH, \(\mathrm{MgH_2}\), \(\mathrm{CH_2}\))"))

at(3)

q(64, "The p-Block Elements",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> \(\mathrm{SbCl_5}\) is more covalent than \(\mathrm{SbCl_3}\)",
    "<strong>Statement II:</strong> The higher oxides of halogens also tend to be more stable than the lower ones.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both Statement I and Statement II are incorrect", "Both statement I and Statement II are correct",
       "Statement I is incorrect but Statement II is correct", "Statement I is correct but Statement II is incorrect"),
  ["B"],
  p("The halides in higher oxidation state will be more covalent than the one in lower oxidation state.",
    "Higher stability of higher oxides is due to greater polarisability and multiple bond formation."))

q(65, "The s-Block Elements",
  p("The density of alkali metals is in the order"),
  opts(r"Na \(\lt\) Rb \(\lt\) K \(\lt\) Cs", r"K \(\lt\) Na \(\lt\) Rb \(\lt\) Cs", r"K \(\lt\) Cs \(\lt\) Na \(\lt\) Rb", r"Na \(\lt\) K \(\lt\) Cs \(\lt\) Rb"),
  ["B"],
  p("Density increase down the group but K is lighter than Na.",
    r"<strong>Order</strong> = Li \(\lt\) K \(\lt\) Na \(\lt\) Rb \(\lt\) Cs",
    r"Density / g \(\mathrm{cm^{-3}}\) ; Li = 0.53 ; Na = 0.97 ; K = 0.86 ; Rb = 1.53 ; Cs = 1.90",
    "Due to their large size the atoms of alkali metals are less closely packed.",
    "Consequently have low density",
    "On going down the group, both the atomic size and atomic mass increase but the increase in atomic mass compensates the bigger atomic size.",
    "As a result, the density of alkali metals increases from Li to Cs.",
    "K is however, lighter than Na. It is probably due to an unusual increase in atomic size of potassium."))

q(66, "The d- and f-Block Elements",
  p("Given below are two statement: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> 5f electrons can participate in bonding to a far greater extent than 4f electrons",
    "<strong>Reason R:</strong> 5f orbitals are not as buried as 4f orbitals",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is true but R is false", "Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A", "A is false but R is true"),
  ["C"],
  p("As number of valence shell is higher, electrons of its orbitals can participate in bonding in greater extents. 4f electron is more shielded as compared to 5f electrons. 5f orbitals is not as buried as 4f orbitals."))

at(4)

q(67, "Haloalkanes and Haloarenes",
  p("In the following reaction.",
    img(67, 4, (170, 175, 710, 293), "4-bromo-2-methylbutan... a keto bromide, CH3-CO-CH2-CH(CH3)-Br written as a skeletal structure (a methyl ketone with a bromine on the carbon bearing a methyl group), treated with (i) Mg and (ii) H2O to give A (major product)", level=215),
    "A is"),
  opts(img(67, 4, (165, 320, 415, 445), "option 1: the skeletal structure with a gem-diol (two OH groups on the former carbonyl carbon) and a CH(CH3)-MgBr end", level=215),
       img(67, 4, (165, 455, 465, 580), "option 2: the keto Grignard reagent, CH3-CO-CH2-CH(CH3)-MgBr, with the ketone intact", level=215),
       img(67, 4, (165, 590, 465, 715), "option 3: the dimeric product in which the Grignard carbon has added to the C=O of a second molecule, giving a tertiary alcohol (OH and CH3 on the same carbon) with one ketone at the left end and a Br at the right end", level=215),
       img(67, 4, (150, 725, 320, 895), "option 4: a cyclopropanol, a three-membered ring with OH and CH3 on one ring carbon", level=215)),
  ["C"],
  p(img(67, 4, (170, 935, 700, 1020), "the Grignard reagent (keto MgBr compound) adds to the C=O of a second molecule of the keto bromide, giving the tertiary alcohol that still bears the original ketone at one end and the Br at the other end", level=215)))

at(5)

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(68, 5, (170, 140, 725, 265), "a diketone, Me-CO-CH2CH2CH2CH2-CO-CH3 (hexane-2,7... a chain with a methyl ketone at each end separated by four CH2 groups), treated with OEt- and heat gives A (major product)", level=215),
    "A in the above reaction is:"),
  opts(img(68, 5, (165, 290, 365, 453), "option 1: a seven-membered ring ketone (cycloheptenone) with a methyl group on the C=C carbon next to the CH, and C=O in the ring", level=215),
       img(68, 5, (165, 455, 965, 630), "option 2: a long chain: Me-CO-(CH2)4 chain-C(Me)=CH-CO-(CH2)4-CO-CH3, a dimeric aldol condensation product", level=215),
       img(68, 5, (165, 635, 660, 790), "option 3: a long chain dimer: Me-CO-chain-C(Me)=C(COCH3)-chain-CO-CH3, with a C=C bearing a methyl, an acetyl and chains carrying ketone ends", level=215),
       img(68, 5, (165, 800, 455, 960), "option 4: a cyclopentene ring with a methyl group on one alkene carbon and an acetyl group (C(=O)CH3) on the other alkene carbon", level=215)),
  ["D"],
  p(img(68, 5, (170, 1010, 835, 1160), "the diketone with OEt- and heat undergoes intramolecular aldol condensation to give 1-acetyl-2-methylcyclopentene", level=215)))

q(69, "The p-Block Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Boron is extremely hard indicating its high lattice energy",
    "<strong>Statement II:</strong> Boron has highest melting and boiling point compared to its other group members.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both Statement I and Statement II are incorrect", "Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct", "Both statement I and Statement II are correct"),
  ["D"],
  p("Boron is non-metallic in nature. It is extremely hard and black coloured solid. Due to very strong crystalline lattice, boron has unusually high melting point. Rest of the member are soft metals with low melting point and high electrical conductivity.",
    r"Melting point / K (\(B \gt Al \gt Ga \lt In \lt Tl\)): 2453, 933, 303, 430, 576",
    r"Boiling point / K (\(B \gt Al \gt Ga \gt In \gt Tl\)): 3923, 2740, 2676, 2353, 1730"))

at(6)

q(70, "Amines",
  p("The major product 'P' formed in the following sequence of reactions is",
    img(70, 6, (168, 370, 725, 525), "3-butenoic acid with a phenyl group on the C=C end (PhCH=CH-CH2-COOH, trans alkene) treated successively with (i) SOCl2, (ii) R-NH2, (iii) LiAlH4, (iv) H3O+ to give P (major product)", level=215)),
  opts(img(70, 6, (165, 525, 510, 678), "option 1: a phenyl ring attached to a saturated chain with an NH-R group on the carbon next to the ring, a Cl on the next carbon, and a terminal CH2OH-type OH at the chain end", level=215),
       img(70, 6, (165, 680, 550, 830), "option 2: Ph-CH=CH-CH2-CH2-NH-R, an alkene chain between the phenyl ring and a terminal secondary amine NH-R", level=215),
       img(70, 6, (165, 830, 530, 983), "option 3: Ph-CH2CH2CH2-C(=O)-NH-R, a saturated chain ending in an N-substituted amide", level=215),
       img(70, 6, (165, 985, 550, 1138), "option 4: Ph-CH=CH-CH2-CH(OH)-NH-R, an alkene chain ending in a carbon bearing both OH and NH-R", level=215)),
  ["B"],
  p(img(70, 6, (170, 1180, 1050, 1350), "the acid is converted by SOCl2 to the acid chloride, by R-NH2 to the N-substituted amide, and LiAlH4 reduces the amide to the secondary amine Ph-CH=CH-CH2-CH2-NH-R, leaving the C=C intact", level=215)))

at(7)

q(71, "Polymers",
  p("Match list I with List II.",
    "<strong>List - I</strong>", "A. 2-chloro-1,3-butadiene", "B. Nylon 2-nylon 6", "C. Polyacrylonitrile", "D. Dacron",
    "<strong>List - II</strong>", "I. Biodegradable polymer", "II. Synthetic Rubber", "III. Polyester", "IV. Addition polymer",
    "Choose the correct answer from the options given below."),
  opts("A-II, B-IV, C-I, D-III", "A-IV, B-I, C-III, D-II", "A-IV, B-III, C-I, D-II", "A-II, B-I, C-IV, D-III"),
  ["D"],
  p("Nylon-2-Nylon-6 is Biodegradable polymer.",
    "Polyacrylonitrile (PAN) is synthetic rubber.",
    "2-Chlorobuta-1,3-diene is a Addition polymer.",
    "Dacron is polyester of Terphthalic acid and Glycol."))

q(72, "Surface Chemistry",
  p("Four gases A, B, C and D have critical temperatures 5.3, 33.2, 126.0 and 154.3K respectively.",
    "For their adsorption on a fixed amount of charcoal, the correct order is:"),
  opts(r"C\(\gt\)D\(\gt\)B\(\gt\)A", r"C\(\gt\)B\(\gt\)D\(\gt\)A", r"D\(\gt\)C\(\gt\)B\(\gt\)A", r"D\(\gt\)C\(\gt\)A\(\gt\)B"),
  ["C"],
  p("Gas which has higher value of critical temperature shows more adsorption or get easily liquefied."))

q(73, "Coordination Compounds",
  p("Match list I with List II.",
    "<strong>List - I Complex</strong>", r"A. \(\mathrm{[Cu(NH_3)_6]^{2+}}\)", r"B. \(\mathrm{[Ti(H_2O)_6]^{3+}}\)", r"C. \(\mathrm{[Fe(CN)_6]^{3-}}\)", r"D. \(\mathrm{[NiF_6]^{4-}}\)",
    r"<strong>List - II CFSE (\(\Delta_0\))</strong>", "I. -0.6", "II. -2.0", "III. -1.2", "IV. -0.4",
    "Choose the correct answer from the options given below."),
  opts("A-I, B-IV, C-II, D-III", "A-III, B-IV, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-IV, D-III"),
  ["A"],
  p(r"For octahedral complex : CFSE = [\(-0.4\) (n) \(t_{2g}\) + 0.6 (n') \(e_g\)] \(\Delta_0\) + *nP.",
    r"\(\mathrm{[Ti(H_2O)_6]^{+3}}\): Ti<sup>+3</sup>, \(d^1\), ligand \(\mathrm{H_2O}\), WFL, \(t_{2g}^{1,0,0}\,e_g^{0,0}\), CFSE \(-0.4\,\Delta_0\)",
    r"\(\mathrm{[Cu(NH_3)_6]^{+2}}\): Cu<sup>+2</sup>, \(d^9\), ligand \(\mathrm{NH_3}\), SFL, \(t_{2g}^{2,2,2}\,e_g^{2,1}\), CFSE \(-0.6\,\Delta_0\)",
    r"\(\mathrm{[Fe(Cl)_6]^{-3}}\): Fe<sup>+3</sup>, \(d^5\), ligand Cl, WFL, \(t_{2g}^{1,1,1}\,e_g^{1,1}\), CFSE \(0\,\Delta_0\)",
    r"\(\mathrm{[NiF_6]^{-4}}\): Ni<sup>+2</sup>, \(d^8\), ligand F, WFL, \(t_{2g}^{2,2,2}\,e_g^{1,1}\), CFSE \(-1.2\,\Delta_0\)"),
  note="The solution's table lists [Fe(Cl)6]3- (weak field, CFSE 0) where the question has [Fe(CN)6]3-. The answer key (A-I, B-IV, C-II, D-III) fits the cyanide complex, which is low spin d5 with CFSE -2.0. The solution is kept as printed.")

at(8)

q(74, "Chemical Bonding and Molecular Structure",
  p("The bond order and magnetic property of acetylide ion are same as that of"),
  opts(r"\(\mathrm{O_2^-}\)", r"\(\mathrm{O_2^+}\)", r"\(\mathrm{N_2^+}\)", r"\(\mathrm{NO^+}\)"),
  ["D"],
  p(r"Species (total number of electrons; bond order; unpaired electrons n; magnetic moment \(\sqrt{n(n+2)}\) BM):",
    r"Acetylide ion (\(\mathrm{C_2^{2-}}\)): 14; 3; 0; 0",
    r"\(\mathrm{O_2^-}\): 17; 1.5; 1; \(\sqrt{3}\)",
    r"\(\mathrm{O_2^+}\): 15; 2.5; 1; \(\sqrt{3}\)",
    r"\(\mathrm{N_2^-}\): 15; 2.5; 1; \(\sqrt{3}\)",
    r"\(\mathrm{NO^+}\): 14; 3; 0; 0"))

q(75, "The s-Block Elements",
  p("In the given reaction cycle",
    img(75, 8, (175, 835, 450, 920), "reaction cycle: CaCl2 + Na2CO3 gives X + Y, and an arrow labelled Z leads from X back to CaCl2", level=215),
    "X, Y and Z respectively are"),
  opts(r"X = CaO, Y = NaCl + \(\mathrm{CO_2}\), Z = KCl", r"X = CaO, Y = NaCl + \(\mathrm{CO_2}\), Z = NaCl",
       r"X = \(\mathrm{CaCO_3}\), Y = NaCl, Z = HCl", r"X = \(\mathrm{CaCO_3}\), Y = NaCl, Z = KCl"),
  ["C"],
  p(r"\(\mathrm{CaCl_2 + Na_2CO_3 \longrightarrow CaCO_3 + NaCl}\), and \(\mathrm{CaCO_3}\) is converted back to \(\mathrm{CaCl_2}\) by HCl."))

at(9)

q(76, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Correct statements for the given reaction are:",
    img(76, 9, (170, 160, 560, 300), "squaric acid A, a four-membered ring with two C=O groups on adjacent carbons and two OH groups on the other two carbons (a C=C between the OH-bearing carbons), treated with 2 equivalents of OH- to give B", level=215),
    "A. Compound 'B' is aromatic", "B. The completion of above reaction is very slow", "C. 'A' shows tautomerism", "D. The bond lengths of C-C in compound B are found to be same",
    "Choose the correct answer from the options given below:"),
  opts("A, B and C only", "A, C and D only", "B, C and D only", "A, B and D only"),
  ["B"],
  p(img(76, 9, (170, 650, 700, 870), "squaric acid with OH- gives the squarate dianion, a four-membered ring with two C=O groups and two O- groups; it is an aromatic compound with the same C-C bond length", level=215)))

q(77, "Environmental Chemistry",
  p("Match list I with List II.",
    "<strong>List - I</strong>", "A. Nitrogen oxides in air", "B. Methane in air", "C. Carbon oxides", "D. Phosphate fertilisers in water",
    "<strong>List - II</strong>", "I. Eutrophication", "II. pH of rain water becomes 5.6", "III. Global warming", "IV. Acid rain",
    "Choose the correct answer from the options given below."),
  opts("A-II, B-III, C-I, D-IV", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV"),
  ["C"],
  p("NCERT"))

at(10)

q(78, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> In the Ellingham diagram, a sharp change in slope of the line is observed for Mg MgO at 1120 °C",
    "<strong>Reason R:</strong> There is a large change of entropy associated with the change of state",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both A and R are true but R is NOT the correct explanation of A", "Both A and R are true and R is the correct explanation of A",
       "A is true but R is false", "A is false but R is true"),
  ["B"],
  p("The diagram predicts that MgO and ZnO ought to decompose if heated strongly enough, but it does not hold out much hope for obtaining say pure Mg by straight forward heating of the oxide to a high temperature where the boiling point of the metal is exceeded. However the slope increases since the reaction is now involving a larger entropy change as the randomness increases in reactants. For example,",
    r"\(\mathrm{2\,Mg(g) + O_2(g) \longrightarrow 2\,MgO(s)}\)",
    "Here, three moles of gas phases are converted into solid phase in the reaction. This takes place above 1120ºC, which is the boiling point of Mg.",
    img(78, 10, (360, 595, 835, 1070), "Ellingham diagram: free energy change (kJ/mole, from about +250 down to below -1000) against temperature (0 to 2500 degrees C) for the oxides HgO, Ag2O, CuO, ZnO, FeO, SiO2, TiO2, Al2O3, MgO and CaO and for the reactions C to CO2, CO to CO2 and C to CO. The lines slope upwards, the C to CO line slopes downwards, and the lines for ZnO and MgO bend upward more steeply at higher temperature", level=215)))

q(79, "Some Basic Concepts of Chemistry",
  p("A metal chloride contains 55.0% of chlorine by weight. 100 mL vapours of the metal chloride at STP weigh 0.57 g. The molecular formula of the metal chloride is (Given: Atomic mass of chlorine is 35.5u)"),
  opts(r"\(\mathrm{MCl_3}\)", r"\(\mathrm{MCl_2}\)", "MCl", r"\(\mathrm{MCl_4}\)"),
  ["B"],
  p(r"number of mole of metal chloride \(= \dfrac{100}{22400}\)",
    r"100 ml of metal chloride gives \(= 0.57\) g of \(\mathrm{Cl_2}\) at STP",
    r"so 22400 ml = 1 mole of metal chloride gives \(= \dfrac{0.57}{100} \times 22400\) g of \(\mathrm{Cl_2}\) at STP \(= 127.68\) gm",
    r"Mass of chlorine = 55 % by Mass of metal chloride \(= \dfrac{55}{100} \times 127.68 = 70.224\)",
    r"Number of moles of chlorine in metal chloride \(= \dfrac{70.224}{35.5} = 1.978 \approx 2\)",
    r"Formula of metal chloride : \(\mathrm{MCl_2}\)"))

at(11)

q(80, "Electrochemistry",
  p("For lead storage battery pick the correct statements",
    r"<strong>A.</strong> During charging of battery, \(\mathrm{PbSO_4}\) on anode is converted into \(\mathrm{PbO_2}\)",
    r"<strong>B.</strong> During charging of battery, \(\mathrm{PbSO_4}\) on cathode is converted into \(\mathrm{PbO_2}\)",
    r"<strong>C.</strong> Lead storage battery consists of grid of lead packed with \(\mathrm{PbO_2}\) as anode",
    "<strong>D.</strong> Lead storage battery has 38% solution of sulphuric acid as an electrolyte",
    "Choose the correct answer from the options given below:"),
  opts("B, C, D only", "A, B, D only", "B, C only", "B, D only"),
  ["D"],
  p(r"Lead storage batteries used is automobiles (Cars/bikes): <strong>Anode :</strong> Pb(s); <strong>Cathode :</strong> \(\mathrm{PbO_2}\)(s)",
    r"\(\mathrm{H_2SO_4}\)(conc.) about 38% solution of \(\mathrm{H_2SO_4}\) is taken as an electrolyte.",
    r"<strong>Anode :</strong> \(\mathrm{Pb(s) \longrightarrow Pb^{2+}(aq) + 2e^-}\)",
    r"\(\mathrm{Pb^{2+}(aq) + SO_4^{2-}(aq) \longrightarrow PbSO_4(s)}\)",
    r"\(\mathrm{Pb(s) + SO_4^{2-}(aq) \longrightarrow PbSO_4 + 2e^-}\)",
    r"Most of the \(\mathrm{PbSO_4}\)(s) ppt sticks to the lead rod.",
    r"<strong>Cathode :</strong> \(\mathrm{2e^- + 4H^+ + PbO_2(s) \longrightarrow Pb^{2+}(aq) + 2H_2O(\ell)}\)",
    r"\(\mathrm{Pb^{2+}(aq) + SO_4^{2-}(aq) + 4H^+ + 2e^- \longrightarrow PbSO_4(s) + 2H_2O(\ell)}\)",
    r"\(\mathrm{PbSO_4}\)(s) sticks to cathode rod.",
    r"\(\mathrm{Pb(s) + PbO_2 + 4H^+ + 2SO_4^{2-}(aq) \longrightarrow 2PbSO_4(s) + 2H_2O(\ell)}\)",
    r"\(E_{cell} = 2.05\) V"))

at(12)

q(81, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Three organic compounds A, B and C were allowed to run in thin layer chromatography using hexane and gave the following result (see figure). The \(R_f\) value of the most polar compound is_______ \(\times 10^{-2}\)",
    img(81, 12, (170, 190, 370, 345), "a TLC plate in a chamber, the solvent front 8 cm from the baseline; spot A has travelled 6 cm, spot B 4 cm and spot C 2 cm from the baseline", level=215)),
  [], {"value": 25, "tolerance": 0},
  p("Organic compound C is more polar",
    r"\(R_f = \dfrac{\text{distance travelled by substance}}{\text{distance travelled by solvent}} = \dfrac{2}{8} = 0.25 = 25 \times 10^{-2}\)"))

q(82, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The mass of \(\mathrm{NH_3}\) produced when 131.8 kg of cyclohexanecarbaldehyde undergoes Tollen's test is______ kg. (Nearest Integer)",
    "Molar Mass of C = 12g/mol", "N = 14g/mol", "O = 16g/mol"),
  [], {"value": 60, "tolerance": 0},
  p(img(82, 12, (170, 750, 700, 880), "cyclohexanecarbaldehyde (131.8 kg) with 2 [Ag(NH3)2]OH- gives the cyclohexanecarboxylate ion (COO-) + 2 Ag + 3 NH3 + 2 H2O", level=215),
    r"\(W_{\mathrm{NH_3}} = \dfrac{131.8 \times 1000}{112} \times 3 \times 17 = 60\) Kg"))

q(83, "Thermodynamics",
  p(r"One mole of an ideal gas at 350K is in a 2.0 L vessel of thermally conducting walls, which are in contact with the surroundings. It undergoes isothermal reversible expansion from 2.0L to 3.0L against a constant pressure of 4 atm. The change in entropy of the surroundings (\(\Delta S\)) is_______\(\mathrm{JK^{-1}}\) (Nearest integer)",
    r"Given: R= 8.314 J \(\mathrm{K^{-1}\,mol^{-1}}\). (Challengeble)"),
  [], {"value": -3, "tolerance": 0},
  p(r"\(\Delta S_{Surr} = \dfrac{-P_{ext}(V_2 - V_1)}{T}\)",
    r"\(\Delta S_{Surr} = \dfrac{-4(3-2) \times 101.3}{350}\)",
    r"\(= -1.157\) J",
    r"For a reversible isothermal expansion instead, \(\Delta S_{Surr} = -\Delta S_{sys} = -nR\ln\frac{V_2}{V_1} = -8.314 \times \ln 1.5 = -3.37\ \mathrm{JK^{-1}}\)"),
  status='BONUS',
  key='Bonus on review (NTA key: 3, Resonance: -2)',
  note="The question is self-contradictory: a reversible isothermal expansion cannot take place against a constant external pressure of 4 atm. Read as reversible, the surroundings' entropy change is -nR ln 1.5 = -3.37, about -3; read as expansion against 4 atm, it is -405.3/350 = -1.16, about -1. Neither gives NTA's +3 or Resonance's -2. The value -3 is kept as the closest to the intended (reversible) reading; a line for that case has been added to the working.")

at(13)

q(84, "Chemical Kinetics",
  p(r"The reaction \(\mathrm{2NO + Br_2 \rightarrow 2NOBr}\)",
    "takes place through the mechanism given below:",
    r"\(\mathrm{NO + Br_2 \rightleftharpoons NOBr_2}\) (fast)",
    r"\(\mathrm{NOBr_2 + NO \rightarrow 2NOBr}\) (slow)",
    "The overall order of the reaction is _________."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{2NO + Br_2 \longrightarrow 2NOBr}\)",
    r"(i) \(\mathrm{NO + Br_2 \underset{k_2}{\overset{k_1}{\rightleftharpoons}} NOBr_2}\) Fast",
    r"(ii) \(\mathrm{NOBr_2 + NO \xrightarrow[\text{Slow}]{k_3} 2NOBr}\) \(\qquad r = k_3\,[\mathrm{NOBr_2}][\mathrm{NO}]\)",
    r"\(K_{eq} = \dfrac{k_1}{k_2} = \dfrac{[\mathrm{NOBr_2}]}{[\mathrm{NO}][\mathrm{Br_2}]} \Rightarrow [\mathrm{NOBr_2}] = \dfrac{k_1 \times [\mathrm{NO}][\mathrm{Br_2}]}{k_2}\)",
    r"\(r = \dfrac{k_1 k_3}{k_2}\,[\mathrm{NO}]^2\,[\mathrm{Br_2}]\) \(\qquad r = k\,[\mathrm{NO}]^2\,[\mathrm{Br_2}]\)",
    "so net order of reaction = 2 + 1 = 3"))

q(85, "Solutions",
  p(r"80 mole percent of \(\mathrm{MgCl_2}\) is dissociated in aqueous solution. The vapour pressure of 1.0 molal aqueous solution of \(\mathrm{MgCl_2}\) at 38°C is _______ mm Hg. (Nearest integer)",
    "Given: Vapour pressure of water at 38°C is 50 mm Hg"),
  [], {"value": 48, "tolerance": 0},
  p(r"\(\dfrac{P^o - P_s}{P_s} = i \times \text{molality} \times \dfrac{M}{1000}\)",
    r"\(i = 1 + (n-1)\alpha\)", r"\(i = 1 + (3-1) \times 0.8 = 2.6\)",
    r"1 m = 1 mole of solute \(\mathrm{MgCl_2}\) dissolve in 1000 g of solvent water.",
    r"so \(\dfrac{50 - P_s}{P_s} = \dfrac{2.6 \times 1}{1000/18}\)",
    r"\(50 - P_s = 0.0468 \times P_s\)", r"\(1.0468\,P_s = 50\)",
    r"so \(P_s = \dfrac{50}{1.0468} = 47.764 \approx 48\) mm of Hg"))

q(86, "Biomolecules",
  p("In an oligopeptide named Alanylglycylphenyl alanyl isoleucine, the number of \\(sp^2\\) hybridised carbons is."),
  [], {"value": 10, "tolerance": 0},
  p(img(86, 13, (170, 1150, 700, 1335), "the oligopeptide drawn out: NH2-CH(H)-CO-NH-CH(CH3)-CO-NH-CH(CH(CH3)CH2CH3)-CO-NH-CH(CH2Ph)-COOH, with three amide C=O groups and the terminal COOH", level=215)))

at(14)

q(87, "States of Matter",
  p("At 600K, the root mean square (rms) speed of gas X (molar mass = 40) is equal to the most probable speed of gas Y at 90K. The molar mass of the gas Y is _______ g \\(\\mathrm{mol^{-1}}\\). (Nearest integer)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\((U_{rms})_{X\,gas} = (U_{mps})_{Y\,gas}\)",
    r"\(\sqrt{\dfrac{3RT}{M_X}} = \sqrt{\dfrac{2RT}{M_Y}}\)",
    r"\(\sqrt{\dfrac{3R \cdot 600}{40}} = \sqrt{\dfrac{2R \cdot 90}{M_Y}}\)",
    r"\(M_Y = 4\) g \(\mathrm{mol^{-1}}\)"))

q(88, "Structure of Atom",
  p("Value of work function (\\(W_0\\)) for a few metals are given below",
    "Metal: Li, Na, K, Mg, Cu, Ag",
    r"\(W_0\)/eV: 2.42, 2.3, 2.25, 3.7, 4.8, 4.3",
    "The number of metals which will show photoelectric effect when light of wavelength 400nm falls on it is",
    r"Given: \(h = 6.6 \times 10^{-34}\) Js", r"\(c = 3 \times 10^8\ \mathrm{m\,s^{-1}}\)", r"\(e = 1.6 \times 10^{-19}\) C"),
  [], {"value": 3, "tolerance": 0},
  p(r"The energy photon \((E) = \dfrac{hc}{\lambda}\)",
    r"\(\lambda = 400\) nm",
    r"\(E = \dfrac{6.6 \times 10^{-34} \times 3 \times 10^8}{400 \times 10^{-9}}\)",
    r"\(E\) (in eV) \(= \dfrac{6.6 \times 10^{-34} \times 3 \times 10^8}{400 \times 10^{-9} \times 1.6 \times 10^{-19}}\) eV",
    "The metals Li, Na, k have a work function less than the energy of a photon. So in presence of light with wavelength 400 nm, they exhibit photo electric effect."))

q(89, "Equilibrium",
  p("An analyst wants to convert 1L HCl of pH=1 to a solution of HCl of pH 2. The volume of water needed to do this dilution is__________ mL. (Nearest integer)"),
  [], {"value": 9000, "tolerance": 0},
  p("At pH = 1", r"Concentration of \([\mathrm{H^+}] = 10^{-1} = 0.1\) M",
    "At pH = 2", r"Concentration of \([\mathrm{H^+}] = 10^{-2} = 0.01\) M",
    "Now for dilution", r"\(M_1V_1 = M_2V_2\)", r"\(0.1 \times 1 = 0.01 \times V_2\)", r"\(V_2 = 10\) L",
    "Final Volume is = 10 - 1 = 9 L = 9000 mL"))

at(15)

q(90, "Amines",
  p(img(90, 15, (150, 140, 860, 362), "4-ethoxyphenylacetaldehyde, H5C2O-C6H4-CH2CHO, treated with (i) NH4Cl/KCN and (ii) H2SO4/H+ to give A; A with conc. HNO3-H2SO4 (2 eq) gives B; B is taken through (i) (CH3CO)2O, (ii) EtOH with heat, (iii) H2 with Pd/C, (iv) HNO2, (v) NaI to give D, of formula CxH19NO4I2",
        level=215),
    "The value of x in compound 'D' is________."),
  [], {"value": 15, "tolerance": 0},
  None)

paper.save()
