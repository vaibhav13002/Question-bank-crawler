"""4 Sep 2020 Shift 1, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s1-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(3)

q(1, "Classification of Elements and Periodicity in Properties",
  p("The elements with atomic numbers 101 and 104 belong to, respectively :"),
  opts("Actinoids and Group 4", "Group 11 and Group 4", "Group 6 and Actinoids", "Actinoids and Group 6"),
  ["A"],
  p(r"\(\mathrm{_{89}Ac \longrightarrow {_{103}Lr}}\)",
    "Belongs to actinoids series and they all belongs to 3rd group. So atomic no. 101 element is actinoids and atomic number 104 element belongs to 4th group."))

q(2, "Classification of Elements and Periodicity in Properties",
  p(r"The ionic radii of \(\mathrm{O^{2-}}\), \(\mathrm{F^-}\), \(\mathrm{Na^+}\) and \(\mathrm{Mg^{2+}}\) are in the order :"),
  opts(r"\(\mathrm{O^{2-} > F^- > Na^+ > Mg^{2+}}\)", r"\(\mathrm{F^- > O^{2-} > Na^+ > Mg^{2+}}\)",
       r"\(\mathrm{O^{2-} > F^- > Mg^{2+} > Na^+}\)", r"\(\mathrm{Mg^{2+} > Na^+ > F^- > O^{2-}}\)"),
  ["A"],
  p(r"Atomic number Z: \(\mathrm{O^{2-}}\) 8, \(\mathrm{F^-}\) 9, \(\mathrm{Na^+}\) 11, \(\mathrm{Mg^{2+}}\) 12. Number of electrons: 10 in each.",
    r"In isoelectronic species greater is Z smaller is radius so order is \(\mathrm{O^{2-} > F^- > Na^+ > Mg^{2+}}\)."))

q(3, "Hydrocarbons",
  p(r"[P] on treatment with \(\mathrm{Br_2/FeBr_3}\) in \(\mathrm{CCl_4}\) produced a single isomer \(\mathrm{C_8H_7O_2Br}\) while heating [P] with sodalime gas toluene. The compound [P] is :"),
  opts(img(3, 3, (202, 950, 300, 1100), "option 1: benzoic acid with CH3 para to COOH (4-methylbenzoic acid)", level=L),
       img(3, 3, (415, 950, 545, 1065), "option 2: benzene ring with COOH and CH3 on adjacent carbons (2-methylbenzoic acid)", level=L),
       img(3, 3, (635, 960, 770, 1070), "option 3: phenylacetic acid, benzene ring bearing CH2COOH", level=L),
       img(3, 3, (850, 950, 975, 1085), "option 4: benzene ring with COOH and CH3 meta to each other (3-methylbenzoic acid)", level=L)),
  ["A"],
  p(img(3, 4, (95, 116, 580, 410), "4-methylbenzoic acid with Br2/FeBr3 gives a single product, COOH and CH3 para with Br ortho to CH3 (meta to COOH); with NaOH/CaO heat it loses COOH to give toluene", level=L),
    "Only one product."))

at(4)

q(4, "Thermodynamics",
  p("For one mole of an ideal gas, which of these statements must be true ?",
    "(a) U and H each depends only on temperature",
    "(b) Compressibility factor z is not equal to 1",
    r"(c) \(C_{P,m} - C_{V,m} = R\)",
    r"(d) \(dU = C_V dT\) for any process"),
  opts("(b), (c) and (d)", "(a) and (c)", "(a), (c) and (d)", "(c) and (d)"),
  ["C"],
  p(r"(a) For ideal gas U and H are function of temperature \(U = \frac{f}{2}nRT\)",
    r"(c) \(C_P - C_V = R\)",
    r"(d) \(\Delta U = C_V dT\) for all processes"))

q(5, "General Principles and Processes of Isolation of Elements",
  p("Among statements (a) - (d), the correct ones are :",
    "(a) Lime stone is decomposed to CaO during the extraction of iron from its oxides.",
    "(b) In the extraction of silver, silver is extracted as an anionic complex.",
    "(c) Nickel is purified by Mond's process.",
    "(d) Zr and Ti are purified by Van Arkel method."),
  opts("(c) and (d) only", "(a), (b), (c) and (d)", "(b), (c) and (d) only", "(a), (c) and (d) only"),
  ["B"],
  p("All statements are correct."))

at(5)

q(6, "Chemical Bonding and Molecular Structure",
  p("The intermolecular potential energy for the molecules A, B, C and D given below suggests that :",
    img(6, 5, (170, 140, 620, 465), "graph of potential energy (kJ per mol, from 0 down to -600) against interatomic distance (50 to 150 pm) with four curves: A-A has its minimum near -450 at about 60 pm, A-B near -600 at about 80 pm, A-C near -430 at about 125 pm (dotted), and A-D near -330 at about 135 pm", level=L)),
  opts("A-D has the shortest bond length", "A-A has the largest bond enthalpy", "D is more electronegative than other atoms.", "A-B has the stiffest bond."),
  ["D"],
  p("Bond enthalpy of AB bond is highest so A-B bond is more strong and B is highest electronegative atom.",
    r"Order of bond length \(\Rightarrow\) A-A \(\lt\) A-B \(\lt\) A-C \(\lt\) A-D"))

q(7, "Alcohols, Phenols and Ethers",
  p("When neopentyl alcohol is heated with an acid, it slowly converted into an 85 : 15 mixture of alkenes A and B, respectively. What are these alkenes ?"),
  opts(img(7, 5, (205, 760, 495, 850), "option 1: 2-methylbut-2-ene (CH3)2C=CH-CH3 and 3-methylbut-1-ene (CH3)2CH-CH=CH2", level=L),
       img(7, 5, (630, 750, 905, 850), "option 2: 2-methylbut-2-ene (CH3)2C=CH-CH3 and 2-methylbut-1-ene CH2=C(CH3)-CH2CH3", level=L),
       img(7, 5, (205, 865, 490, 962), "option 3: 3-methylbut-1-ene and 2-methylbut-1-ene", level=L),
       img(7, 5, (630, 852, 925, 962), "option 4: 2-methylbut-1-ene and 3-methylbut-1-ene", level=L)),
  ["B"],
  p(img(7, 5, (170, 990, 1070, 1095), "neopentyl alcohol with conc. H2SO4 (E1) gives the primary carbocation, which rearranges to the tertiary carbocation (CH3)2C(+)-CH2CH3; loss of H+ gives 85% Saytzeff alkene 2-methylbut-2-ene (major) and 15% 2-methylbut-1-ene", level=L)))

q(8, "Structure of Atom",
  p("The region in the electromagnetic spectrum where the Balmer series lines appear is :"),
  opts("Infrared", "Microwave", "Ultraviolet", "Visible"),
  ["D"],
  p("In hydrogen spectrum maximum lines of Balmer series lies in visible region."))

q(9, "The s-Block Elements",
  p("On combustion of Li, Na and K in excess of air, the major oxides formed, respectively, are :"),
  opts(r"\(\mathrm{Li_2O}\), \(\mathrm{Na_2O}\) and \(\mathrm{K_2O_2}\)", r"\(\mathrm{Li_2O_2}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{K_2O_2}\)",
       r"\(\mathrm{Li_2O}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{K_2O}\)", r"\(\mathrm{Li_2O}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{KO_2}\)"),
  ["D"],
  p("On heating in excess air Li form oxide sodium form peroxide while K, Rb, Cs form superoxide."))

at(6)

q(10, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is :",
    img(10, 6, (170, 170, 340, 290), "cyclopentane ring with a COOH group on one carbon, CH3 on the adjacent carbon, and Br on the carbon two positions further round the ring", level=L)),
  opts("3-Bromo-5-methylcyclopentane", "3-Bromo-5-methylcyclopentanoic", "5-Bromo-5-methylcyclopentanoic", "4-Bromo-2-methylcyclopentane carboxylic acid"),
  ["D"],
  p(img(10, 6, (170, 370, 312, 495), "the ring numbered 1 at the carbon bearing COOH, 2 at the carbon bearing CH3, 3 and 4 next, Br on carbon 4, 5 the last carbon", level=L),
    "4-Bromo-2-methylcyclopentane carboxylic acid"))

q(11, "Alcohols, Phenols and Ethers",
  p(r"An organic compound (A) (molecular formula \(\mathrm{C_6H_{12}O_2}\)) was hydrolysed with dil. \(\mathrm{H_2SO_4}\) to give a carboxylic acid (B) and an alcohol (C). 'C' gives white turbidity immediately when treated with anhydrous \(\mathrm{ZnCl_2}\) and conc. HCl. The organic compound (A) is :"),
  opts(img(11, 6, (205, 595, 350, 680), "option 1: tert-butyl ethanoate, CH3-CO-O-C(CH3)3 in line-angle form", level=L),
       img(11, 6, (630, 600, 800, 680), "option 2: sec-butyl ethanoate, CH3-CO-O-CH(CH3)CH2CH3 in line-angle form", level=L),
       img(11, 6, (205, 700, 380, 770), "option 3: propyl propanoate, CH3CH2-CO-O-CH2CH2CH3 in line-angle form", level=L),
       img(11, 6, (630, 680, 790, 770), "option 4: isobutyl ethanoate, CH3-CO-O-CH2CH(CH3)2 in line-angle form", level=L)),
  ["A"],
  p(img(11, 6, (170, 795, 620, 935), "tert-butyl ethanoate with H3O+ gives ethanoic acid and tert-butyl alcohol, a 3 degree alcohol which gives the Lucas test immediately", level=L)))

q(12, "The p-Block Elements",
  p(r"On heating, lead (II) nitrate gives a brown gas (A). The gas (A) on cooling changes to a colourless solid/liquid (B). (B) on heating with NO changes to a blue solid (C). The oxidation number of nitrogen in solid (C) is :"),
  opts("+5", "+3", "+4", "+2"),
  ["B"],
  p(r"\(\mathrm{Pb(NO_3)_2 \xrightarrow{\Delta} PbO + 2NO_2(g)}\) (brown gas)",
    r"\(\mathrm{2NO_2(g) \xrightarrow{cooling} N_2O_4}\)",
    r"\(\mathrm{NO_2(g) + NO(g) \longrightarrow \overset{+3}{N_2}O_3}\)"),
  note="The labels in the printed solution do not match the question: it marks NO2 as 'B', N2O4 as 'C' and N2O3 as 'D', while the question calls them A, B and C. The answer (+3, in N2O3) is unaffected.")

at(7)

q(13, "Equilibrium",
  p(r"For the equilibrium \(\mathrm{A \rightleftharpoons B}\), the variation of the rate of the forward (a) and reverse (b) reaction with time is given by :"),
  opts(img(13, 7, (200, 170, 480, 310), "option 1: rate of reaction against time; curve a falls and curve b rises, meeting smoothly at one level marked equilibrium", level=L),
       img(13, 7, (705, 170, 960, 310), "option 2: rate of reaction against time; curve a falls and curve b rises but they stay apart with a gap at equilibrium", level=L),
       img(13, 7, (200, 315, 500, 445), "option 3: rate of reaction against time; curves a and b cross each other and then separate, a ending below b, at equilibrium", level=L),
       img(13, 7, (705, 315, 960, 445), "option 4: rate of reaction against time; curve a falls then rises, curve b rises then falls, with a gap at equilibrium", level=L)),
  ["A"],
  p("At equilibrium, rate of forward reaction = Rate of backward reaction."))

q(14, "Amines",
  p(r"Which of the following will react with \(\mathrm{CHCl_3}\) + alc. KOH ?"),
  opts("Adenine and lysine", "Adenine and thymine", "Adenine and proline", "Thymine and proline"),
  ["A"],
  p(r"Compounds having 1\(^\circ\) amine give carbylamine reaction with \(\mathrm{CHCl_3}\) &amp; alc. KOH",
    img(14, 7, (160, 677, 1030, 910), "structures of lysine (H2N-CH(COOH)-(CH2)4-NH2), proline (a pyrrolidine ring with COOH on the carbon next to NH), thymine (a pyrimidine-2,4-dione with a CH3), cytosine (an aminopyrimidinone) and adenine (a purine with NH2)", level=L)))

q(15, "Coordination Compounds",
  p(r"The number of isomers possible for \(\mathrm{[Pt(en)(NO_2)_2]}\) is :"),
  opts("1", "2", "3", "4"),
  ["C"],
  p(r"\(\mathrm{[Pt(en)(NO_2)_2]}\)",
    img(15, 7, (165, 1065, 1010, 1210), "three square planar Pt complexes with en on one side: both other ligands NO2; one NO2 and one ONO; both ONO", level=L),
    "So, total possible isomers are 3."))

at(8)

q(16, "Haloalkanes and Haloarenes",
  p(r"The decreasing order of reactivity of the following organic molecules towards \(\mathrm{AgNO_3}\) solution is :",
    img(16, 8, (180, 140, 490, 360), "(A) chlorocyclopropene (a three-membered ring with one C=C and Cl on the sp3 carbon); (B) the same ring with Cl and OMe on the sp3 carbon; (C) CH3CHClCH3; (D) CH3CHClCH2NO2", level=L)),
  opts("(C) > (D) > (A) > (B)", "(A) > (B) > (C) > (D)", "(B) > (A) > (C) > (D)", "(A) > (B) > (D) > (C)"),
  ["C"],
  p(r"Given reaction is \(\mathrm{S_N1}\) reaction. In \(\mathrm{S_N1}\) reaction: rate of reaction \(\propto\) stability of \(\mathrm{C^+}\).",
    img(16, 8, (165, 490, 1075, 754), "loss of Cl- from each: (A) gives the aromatic cyclopropenyl cation (i); (B) gives the aromatic cyclopropenyl cation with an OCH3 group, +M (ii); (C) gives the 2 degree cation CH3-CH(+)-CH3 (iii); (D) gives CH3-CH(+)-CH2NO2, with the -M group (iv)", level=L),
    r"Stability of \(\mathrm{C^+}\): ii \(\gt\) i \(\gt\) iii \(\gt\) iv",
    r"Reactivity order : B \(\gt\) A \(\gt\) C \(\gt\) D"))

q(17, "Surface Chemistry",
  p("Match the following :",
    "(i) Foam", "(ii) Gel", "(iii) Aerosol", "(iv) Emulsion",
    "(a) smoke", "(b) cell fluid", "(c) jellies", "(d) rubber", "(e) froth", "(f) milk"),
  opts("(i) - (d), (ii) - (b), (iii) - (a), (iv) - (e)", "(i) - (e), (ii) - (c), (iii) - (a), (iv) - (f)",
       "(i) - (d), (ii) - (b), (iii) - (e), (iv) - (f)", "(i) - (b), (ii) - (c), (iii) - (e), (iv) - (d)"),
  ["B"],
  p("From NCERT [Surface chemistry]",
    "Types of colloids (dispersed phase, dispersion medium, type of colloid, examples): Solid, Solid, Solid sol, some coloured glasses and gem stones; Solid, Liquid, Sol, paints, cell fluids; Solid, Gas, Aerosol, smoke, dust; Liquid, Solid, Gel, cheese, butter, jellies; Liquid, Liquid, Emulsion, milk, hair cream; Liquid, Gas, Aerosol, fog, mist, cloud, insecticide sprays; Gas, Solid, Solid sol, pumice stone, foam rubber; Gas, Liquid, Foam, froth, whipped cream, soap lather."))

at(9)

q(18, "Biomolecules",
  p("What are the functional groups present in the structure of maltose ?"),
  opts("Two acetals", "One acetal and one ketal", "One ketal and one hemiketal", "One acetal and one hemiacetal"),
  ["D"],
  p(img(18, 9, (160, 285, 700, 520), "maltose: two six-membered glucose rings joined through an oxygen bridge; the ring carbon at the glycosidic link is marked acetal and the other ring's carbon bearing OH is marked hemiacetal", level=L)))

q(19, "Electrochemistry",
  p(img(19, 9, (170, 565, 480, 775), "electrochemical cell: Zn rod (negative) in 1 M ZnSO4 solution and Cu rod (positive) in 1 M CuSO4 solution joined by a salt bridge, with an external voltage source E_ext and a galvanometer in the outer circuit", level=L),
    r"\(E^0_{Cu^{2+}|Cu} = +0.34\) V",
    r"\(E^0_{Zn^{2+}|Zn} = -0.76\) V",
    "Identify the incorrect statement from the options below for the above cell :"),
  opts(r"If \(E_{ext} = 1.1\) V, no flow of \(\mathrm{e^-}\) or current occurs",
       r"If \(E_{ext} \lt 1.1\) V, Zn dissolves at anode and Cu deposits at cathode",
       r"If \(E_{ext} \gt 1.1\) V, \(\mathrm{e^-}\) flow from Cu to Zn",
       r"If \(E_{ext} \gt 1.1\) V, Zn dissolves at Zn electrode and Cu deposits at Cu electrode"),
  ["D"],
  p(r"\(E^\circ_{cell} = E^\circ_{Cu^{2+}|Cu} - E^\circ_{Zn^{2+}|Zn} = 1.1\) V",
    "so If E = 1.1 V no electron will flow",
    r"At E \(\gt\) 1.1 V cell act as electrolytic cell and electron will flow from Cu to Zn.",
    r"At E \(\lt\) 1.1 V cell act as electrochemical cell so Zn dissolve and Cu deposit."))

q(20, "Coordination Compounds",
  p("The pair in which both the species have the same magnetic moment (spin only) is :"),
  opts(r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\) and \(\mathrm{[Fe(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Co(OH)_4]^{2-}}\) and \(\mathrm{[Fe(NH_3)_6]^{2+}}\)",
       r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\) and \(\mathrm{[CoCl_4]^{2-}}\)", r"\(\mathrm{[Mn(H_2O)_6]^{2+}}\) and \(\mathrm{[Cr(H_2O)_6]^{2+}}\)"),
  ["A"],
  p(r"Number of unpaired \(\mathrm{e^-}\):",
    r"\(\mathrm{[Cr(H_2O)_6]^{2+} \Rightarrow Cr^{2+} \Rightarrow 3d^4 \Rightarrow t_{2g}^{1,1,1}, e_g^{1,0}}\): 4",
    r"\(\mathrm{[Fe(H_2O)_6]^{2+} \Rightarrow Fe^{2+} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,1,1}, e_g^{1,1}}\): 4",
    r"\(\mathrm{[Fe(NH_3)_6]^{2+} \Rightarrow Fe^{2+} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,1,1}, e_g^{1,1}}\): 4",
    r"\(\mathrm{[Co(OH)_4]^{2-} \Rightarrow Co^{2+} \Rightarrow 3d^7 \Rightarrow e^{2,2}, t_2^{1,1,1}}\): 3",
    r"\(\mathrm{[CoCl_4]^{2-} \Rightarrow Co^{2+} \Rightarrow 3d^7 \Rightarrow e^{2,2}, t_2^{1,1,1}}\): 3",
    r"\(\mathrm{[Mn(H_2O)_6]^{2+} \Rightarrow Mn^{2+} \Rightarrow 3d^5 \Rightarrow t_{2g}^{1,1,1}, e_g^{1,1}}\): 5",
    r"So \(\mathrm{[Cr(H_2O)_6]^{2+}}\) and \(\mathrm{[Fe(H_2O)_6]^{2+}}\) have same magnetic moment (spin only)"))

at(10)

q(21, "Some Basic Concepts of Chemistry",
  p(r"A 20.0 mL solution containing 0.2 g impure \(\mathrm{H_2O_2}\) reacts completely with 0.316 g of \(\mathrm{KMnO_4}\) in acid solution. The purity of \(\mathrm{H_2O_2}\) (in %) is ............. (mol. wt. of \(\mathrm{H_2O_2}\) = 34; mol. wt. of \(\mathrm{KMnO_4}\) = 158)"),
  [], {"value": 85, "tolerance": 0},
  p(r"Let mass of pure \(\mathrm{H_2O_2}\) is x gram",
    r"\(\mathrm{\overset{+7}{MnO_4^-} + \overset{-1}{H_2O_2} \longrightarrow \overset{+2}{Mn^{2+}} + \overset{0}{O_2}}\)",
    r"vf = 5 for \(\mathrm{MnO_4^-}\); vf = 2 for \(\mathrm{H_2O_2}\)",
    r"Eq. of \(\mathrm{H_2O_2}\) = Eq. of \(\mathrm{MnO_4^-}\)",
    r"\[\left[\frac{x}{34}\right]2 = \left[\frac{0.316}{158}\right]5\]",
    r"x = 0.17",
    r"So, % purity of \(\mathrm{H_2O_2}\) solution = \(\frac{0.17}{0.2} \times 100 = 85\%\)"))

at(11)

q(22, "Some Basic Concepts of Chemistry",
  p(r"The mass of ammonia in grams produced when 2.8 kg of dinitrogen quantitatively reacts with 1 kg of dihydrogen is .................."),
  [], {"value": 3400, "tolerance": 0},
  p(r"Mole of \(\mathrm{N_2} = \frac{2800}{28} = 100\) &amp; Mole of \(\mathrm{H_2} = \frac{1000}{2} = 500\)",
    r"\(\mathrm{N_2(g) + 3H_2(g) \longrightarrow 2NH_3(g)}\)",
    "Initial mole: 100, 500. Limiting reagent is N<sub>2</sub>. Final mole: 0, 500 - 300, 200.",
    r"Mass of \(\mathrm{NH_3}\) formed = 200 \(\times\) 17 = 3400 gram"))

q(23, "Chemical Kinetics",
  p("If 75% of a first order reaction was completed in 90 minutes, 60% of the same reaction would be completed in approximately (in minutes) ............. (Take : log 2 = 0.30 ; log 2.5 = 0.40)"),
  [], {"value": 60, "tolerance": 0},
  p(r"\(T = \frac{2.303}{K}\log\left[\frac{100}{100 - x\%}\right]\)",
    r"\(T_{75\%} = \frac{2.303}{K}\log\left[\frac{100}{25}\right] = 90\)",
    r"\(T_{60\%} = \frac{2.303}{K}\log\left[\frac{100}{40}\right]\)",
    r"\(\frac{T_{75\%}}{T_{60\%}} = \frac{2\log 2}{\log 2.5} \Rightarrow \frac{90}{T_{60\%}} = \frac{2 \times 0.3}{0.4}\)",
    r"\(T_{60\%} = \frac{90 \times 4}{6} = 60\) min."))

q(24, "Solutions",
  p("At 300 K, the vapour pressure of a solution containing 1 mole of n-hexane and 3 moles of n-heptane is 550 mm of Hg. At the same temperature, if one more mole of n-heptane is added to this solution, the vapour pressure of the solution increases by 10 mm of Hg. What is the vapour pressure in mmHg of n-heptane in its pure state .................. ?"),
  [], {"value": 600, "tolerance": 0},
  p(r"\(P_{total} = P^o_{hexane} \cdot X_{hexane} + P^o_{heptane} \cdot X_{heptane}\)",
    r"\(550 = [P^o_{hexane}] \times \frac{1}{4} + [P^o_{heptane}] \times \frac{3}{4}\) ....(i)",
    "After mixing 1 mole n-heptane",
    r"\(560 = [P^o_{hexane}] \times \frac{1}{5} + [P^o_{heptane}] \times \frac{4}{5}\) ....(ii)",
    "On solving eq. (i) and (ii)",
    r"\(P^o_{heptane} = 600\) mm of Hg"))

at(12)

q(25, "Aldehydes, Ketones and Carboxylic Acids",
  p("The number of chiral centres present in [B] is ..................",
    img(25, 12, (175, 140, 640, 365), "3-methylcyclohexyl-CH(CH3)-C≡N treated with (i) C2H5MgBr, (ii) H3O+ gives [A]; [A] treated with (i) CH3MgBr, (ii) H2O gives [B]", level=L)),
  [], {"value": 4, "tolerance": 0},
  p(img(25, 12, (165, 400, 1070, 500), "the nitrile gives the ketone A, 3-methylcyclohexyl-CH(CH3)-CO-CH2CH3; this gives the tertiary alcohol B, 3-methylcyclohexyl-CH(CH3)-C(OH)(CH3)-CH2CH3, with four chiral centres starred: the ring carbon bearing the side chain, the ring carbon bearing CH3, the CH(CH3) carbon and the C(OH) carbon", level=L)))

paper.save()
