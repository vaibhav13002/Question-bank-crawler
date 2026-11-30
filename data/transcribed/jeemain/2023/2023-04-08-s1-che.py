"""8 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-08-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "The s-Block Elements",
  p("Given below are two statements.",
    "<strong>Statement – I :</strong> Lithium and Magnesium do not form superoxide",
    r"<strong>Statement – II :</strong> The ionic radius of \(\mathrm{Li^+}\) is larger than ionic radius of \(\mathrm{Mg^{2+}}\).",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["C"],
  p(r"\(r_{\mathrm{Li^+}} \longrightarrow 0.76\) Å", r"\(r_{\mathrm{Mg^{2+}}} \longrightarrow 0.72\) Å"))

q(62, "The s-Block Elements",
  p("What is the purpose of adding gypsum to cement ?"),
  opts("To facilitate the hydration of cement", "To speed up the process of setting",
       "To give a hard mass", "To slow down the process of setting"),
  ["D"],
  p("The purpose of adding Gypsum is only to slow down the process of setting of the cement."))

q(63, "Amines",
  p("Match List I with List II:",
    img(63, 2, (175, 735, 345, 845), "benzenediazonium chloride, C6H5-N2+Cl-"),
    "is reacted with reagents in List I to form products in List II.",
    img(63, 2, (175, 850, 740, 1140), "table. List I (Reagent): A. aniline; B. HBF4, heat; C. Cu, HCl; D. CuCN / KCN. List II (Product): I. fluorobenzene; II. benzonitrile; III. 4-aminoazobenzene (C6H5-N=N-C6H4-NH2); IV. chlorobenzene"),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-I, B-III, C-IV, D-II"),
  ["C"],
  p(img(63, 3, (160, 130, 700, 635), "benzenediazonium chloride with CuCN gives benzonitrile (nucleophilic substitution); with Cu2Cl2/HCl gives chlorobenzene (Sandmayer reaction); with HBF4 gives fluorobenzene (nucleophilic substitution); with aniline gives 4-aminoazobenzene, C6H5-N=N-C6H4-NH2 (coupling reaction)")))

at(3)

q(64, "Biomolecules",
  p("Sulphur (S) containing amino acids from the following are:",
    "(a) isoleucine (b) cysteine (c) lysine (d) methionine (e) glutamic acid"),
  opts("b, c, e", "a, b, c", "a, d", "b, d"),
  ["D"],
  p("NCERT based factual question."))

q(65, "The p-Block Elements",
  p("Which halogen is known to cause the reaction given below :",
    r"\(\mathrm{2Cu^{2+} + 4X^- \longrightarrow Cu_2X_2(s) + X_2}\)"),
  opts("Only Chlorine", "Only Bromine", "All halogens", "Only Iodine"),
  ["D"],
  p(r"\(\mathrm{CuI_2}\) is unstable, \(E^\circ_{cell}\) for this reaction will be positive."),
  note="The source prints NTA (4) and leaves Resonance's own answer blank; NTA's answer is used.")

q(66, "Coordination Compounds",
  p("The correct order of spin only magnetic moments for the following complex ions is"),
  opts(r"\(\mathrm{[MnBr_4]^{2-} < [CoF_6]^{3-} < [Fe(CN)_6]^{3-} < [Mn(CN)_6]^{3-}}\)",
       r"\(\mathrm{[CoF_6]^{3-} < [MnBr_4]^{2-} < [Fe(CN)_6]^{3-} < [Mn(CN)_6]^{3-}}\)",
       r"\(\mathrm{[Fe(CN)_6]^{3-} < [CoF_6]^{3-} < [MnBr_4]^{2-} < [Mn(CN)_6]^{3-}}\)",
       r"\(\mathrm{[Fe(CN)_6]^{3-} < [Mn(CN)_6]^{3-} < [CoF_6]^{3-} < [MnBr_4]^{2-}}\)"),
  ["D"],
  p(r"\(\mathrm{[Fe(CN)_6]^{3-}} \rightarrow 3d^5 \xrightarrow{SFL} t_{2g}^{2,2,1}\,e_g^{0,0}\), n = 1",
    r"\(\mathrm{[Mn(CN)_6]^{3-}} \rightarrow 3d^4 \xrightarrow{SFL} t_{2g}^{2,1,1}\,e_g^{0,0}\), n = 2",
    r"\(\mathrm{[CoF_6]^{3-}} \rightarrow 3d^6 \xrightarrow{WSFL} t_{2g}^{2,1,1}\,e_g^{1,1}\), n = 4",
    r"\(\mathrm{[MnBr_4]^{2-}} \rightarrow 3d^5 \xrightarrow{WSFL,\ \text{Tetrahedral [C.N.=4]}} e_g^{1,1},\ t_{2g}^{1,1,1}\), n = 5"))

at(4)

q(67, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product formed in the following reaction is:",
    img(67, 4, (170, 395, 640, 500), "an ortho-disubstituted benzene ring with one short chain ending in CO2H and the other ending in CO2Et, treated with (i) LiBH4, EtOH then (ii) H3O+ to give the major product")),
  opts(img(67, 4, (200, 500, 370, 592), "benzene ring with one side chain ending in CO2H and the other side chain ending in OH", level=215),
       img(67, 4, (635, 512, 790, 592), "benzene ring with two side chains, each ending in OH", level=215),
       img(67, 4, (200, 598, 360, 668), "benzene ring with two side chains, each ending in CO2H", level=215),
       img(67, 4, (635, 600, 790, 668), "benzene ring with one side chain ending in OH and the other ending in CO2Et", level=215)),
  ["A"],
  p(r"\(\mathrm{LiBH_4}\) / EtOH is selective reducing agent which reduces carboxylic esters against carboxylic acids, reaction is chemo selective.",
    img(67, 4, (170, 755, 560, 840), "benzene ring with COOH and COOEt on adjacent carbons, with LiAlH4 over the arrow, gives a benzene ring with COOH and OH directly on adjacent ring carbons")),
  note="The solution's scheme shows LiAlH4 over the arrow, while the question and the text of the solution say LiBH4; the scheme draws the product with OH on the ring and COOH retained (a drawing slip: the intended product is the ester reduced to the alcohol with the acid retained, matching option (1)). The answer is unaffected.")

q(68, "General Principles and Processes of Isolation of Elements",
  p("Which of the following metals can be extracted through alkali leaching technique ?"),
  opts("Au", "Cu", "Sn", "Pb"),
  ["C"],
  p(r"Cassiterite ore \(\mathrm{[SnO_2]}\) is Amphoteric in nature. This property is used during hydrometallurgy of cassiterite ore. During alkali leaching NaOH/KOH can be used."))

q(69, "Alcohols, Phenols and Ethers",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R.",
    "Assertion A: Butan -1 – ol has higher boiling point than ethoxyethane.",
    "Reason R: Extensive hydrogen bonding leads to stronger association of molecules.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is not the correct explanation of A", "A is true but R is false"),
  ["B"],
  p("Due to intermolecular hydrogen bonding in Butane-2-ol, association of molecule increases which increase attraction between molecules and boiling point increase."),
  note="The solution says Butane-2-ol although the question is about butan-1-ol; the reasoning and the answer are unaffected.")

at(5)

q(70, "Practical Chemistry",
  p("Match List I with List II:",
    "<strong>List I (Reagents used)</strong>",
    "A. Alkaline solution of copper sulphate and sodium citrate",
    r"B. Neutral \(\mathrm{FeCl_3}\) solution",
    "C. Alkaline chloroform solution",
    "D. Potassium iodide and sodium hypochlorite",
    "<strong>List II (Compound with Functional group detected)</strong>",
    img(70, 5, (600, 255, 830, 600), "List II compounds: I. 1-phenylethanol, C6H5-CH(OH)-CH3; II. isopropylamine, (CH3)2CH-NH2; III. phenylacetaldehyde, C6H5-CH2-CHO; IV. 3-ethylphenol", level=215),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III", "A-II, B-IV, C-III, D-I", "A-III, B-IV, C-II, D-I"),
  ["D"],
  p(r"\(\mathrm{CuSO_4}\)/sodium tartarate \(\rightarrow\) Fehling solution used to identify aldehyde functional group.",
    "Sodium hypochlorite \\(\\rightarrow\\) Used to find out compound showing haloform test positively.",
    r"Neutral \(\mathrm{FeCl_3}\) \(\rightarrow\) Use to identify Phenol & Derivative.",
    r"\(\mathrm{CHCl_3}\)/KOH \(\rightarrow\) React with 1º amine and this is known as carbyl amine test."))

q(71, "Coordination Compounds",
  p("Which of the following complex is octahedral, diamagnetic and the most stable ?"),
  opts(r"\(\mathrm{[Co(H_2O)_6]Cl_2}\)", r"\(\mathrm{K_3[Co(CN)_6]}\)", r"\(\mathrm{[Ni(NH_3)_6]Cl_2}\)", r"\(\mathrm{Na_3[CoCl_6]}\)"),
  ["B"],
  p(r"\(\mathrm{K_3[Co(CN)_6]} \longrightarrow\) diamagnetic, \(d^2sp^3\) & most stable."))

at(6)

q(72, "Haloalkanes and Haloarenes",
  p(r"Choose the halogen which is most reactive towards \(\mathrm{S_N1}\) reaction in the given compounds (A, B, C & D)",
    img(72, 6, (185, 165, 500, 580), "four compounds each with two labelled halogens. A: a phenyl ring attached to CH(Br a)-CH(Br b)-CH3, i.e. Br(a) benzylic and Br(b) on the next carbon; B: I(a)-CH2-CH=CH-CH2-CH2-I(b), a chain with a central double bond, I(a) allylic and I(b) at the far end; C: a bicyclic (norbornane type) skeleton with Br(a) on one bridgehead-adjacent carbon and Br(b) with a methyl group on another carbon; D: a branched chain with Br(a) on a tertiary carbon and Br(b) on a terminal primary carbon", level=215)),
  opts(r"A – \(\mathrm{Br_{(b)}}\) ; B – \(\mathrm{I_{(b)}}\) ; C – \(\mathrm{Br_{(b)}}\) ; D – \(\mathrm{Br_{(b)}}\)",
       r"A – \(\mathrm{Br_{(b)}}\) ; B – \(\mathrm{I_{(a)}}\) ; C – \(\mathrm{Br_{(a)}}\) ; D – \(\mathrm{Br_{(a)}}\)",
       r"A – \(\mathrm{Br_{(a)}}\) ; B – \(\mathrm{I_{(a)}}\) ; C – \(\mathrm{Br_{(a)}}\) ; D – \(\mathrm{Br_{(a)}}\)",
       r"A – \(\mathrm{Br_{(a)}}\) ; B – \(\mathrm{I_{(a)}}\) ; C – \(\mathrm{Br_{(b)}}\) ; D – \(\mathrm{Br_{(a)}}\)"),
  ["D"],
  p(r"The reactivity of halogen for \(\mathrm{S_N1}\) reaction depend upon stability of carbocation."))

q(73, "Redox Reactions",
  p(r"\(\mathrm{2IO_3^- + xI^- + 12H^+ \longrightarrow 6I_2 + 6H_2O}\)", "What is the value of x ?"),
  opts("6", "12", "10", "2"),
  ["C"],
  p(r"\(\mathrm{2\,IO_3^- + 10I^- + 12H^+ \longrightarrow 6I_2 + 6H_2O}\)"))

q(74, "Classification of Elements and Periodicity in Properties",
  p("The correct order of electronegativity for given elements is :"),
  opts("P > Br > C > At", "Br > P > At > C", "Br > C > At > P", "C > P > At > Br"),
  ["C"],
  p("Element: C, P, Br, At", "Electronegativity: 2.5, 2.1, 2.8, 2.2"))

at(7)

q(75, "Chemistry in Everyday Life",
  p("Match List I with List II:",
    "<strong>List I</strong>", "A. Saccharin", "B. Aspartame", "C. Alitame", "D. Sucralose",
    "<strong>List II</strong>", "I. High potency sweetener", "II. First artificial sweetening agent",
    "III. Stable at cooking temperature", "IV. Unstable at cooking temperature",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-I, D-II", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I"),
  ["B"],
  p("NCERT based factual question."))

q(76, "Hydrogen",
  p("The water gas on reacting with cobalt as a catalyst forms"),
  opts("Ethanol", "Methanoic acid", "Methanal", "Methanol"),
  ["D"],
  p(r"\(\mathrm{CO(g) + 2H_2(g) \xrightarrow[\text{Catalyst}]{\text{Cobalt}} CH_3OH(l)}\)"))

q(77, "Environmental Chemistry",
  p("Match List I with List II:",
    "<strong>List I (Species)</strong>",
    r"A. \(\mathrm{F^-}\)", r"B. \(\mathrm{SO_4^{2-}}\)", r"C. \(\mathrm{NO_3^-}\)", "D. Zn",
    "<strong>List II (Maximum allowed concentration in ppm in drinking water)</strong>",
    r"I. \(\lt\) 50 ppm", r"II. \(\lt\) 5 ppm", r"III. \(\lt\) 2 ppm", r"IV. \(\lt\) 500 ppm",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-II, B-I, C-III, D-IV", "A-III, B-II, C-I, D-IV"),
  ["D"],
  None)

at(8)

q(78, "Surface Chemistry",
  p("Which of the following represent the Freundlich adsorption isotherms ?",
    img(78, 8, (180, 170, 470, 865), "four graphs. A: x/m against p, a curve rising steeply from the origin and flattening at higher p. B: log(x/m) against log p, a straight line with positive slope and a positive intercept marked 'constant'. C: x/m against c, a straight line with positive slope and a positive intercept marked 'constant'. D: x/m against p^(1/n), a straight line through the origin", level=210),
    "Choose the correct answer from the options given below:"),
  opts("B, C, D only", "A, B, D only", "A, C, D only", "A, B only"),
  ["B"],
  p("From Freundlich adsorption isotherm",
    "(a) for adsorption of gas",
    r"\(\frac{x}{m} = K(P)^{\frac{1}{n}}\)",
    r"\(\log\frac{x}{m} = \log K + \frac{1}{n}\log P\).",
    img(78, 8, (170, 1215, 670, 1360), "two graphs: x/m against P, a curve rising from the origin and levelling off; and log(x/m) against log P, a straight line of slope 1/n with intercept log K", level=210)))

at(9)

q(79, "Electrochemistry",
  p("The reaction",
    r"\(\mathrm{\frac{1}{2}H_2(g) + AgCl(s) \rightleftharpoons H^+(aq) + Cl^-(aq) + Ag(s)}\)",
    "occurs in which of the given galvanic cell."),
  opts(r"\(\mathrm{Pt \mid H_2(g) \mid HCl(sol^n) \mid AgNO_3(sol^n) \mid Ag}\)",
       r"\(\mathrm{Pt \mid H_2(g) \mid HCl(sol^n) \mid AgCl(s) \mid Ag}\)",
       r"\(\mathrm{Ag \mid AgCl(s) \mid KCl(sol^n) \mid AgNO_3 \mid Ag}\)",
       r"\(\mathrm{Pt \mid H_2(g) \mid KCl(sol^n) \mid AgCl(s) \mid Ag}\)"),
  ["B"],
  p(r"Anode : \(\mathrm{\frac{1}{2}H_2 \longrightarrow H^+ + e^-}\)",
    r"Cathode : \(\mathrm{AgCl(s) + e \longrightarrow Ag(s) + Cl^-}\)",
    r"\(\mathrm{\frac{1}{2}H_2 + AgCl(s) \longrightarrow Ag(s) + H^+ + Cl^-}\)"))

q(80, "The d- and f-Block Elements",
  p("In chromyl chloride, the number of d-electrons present on chromium is same as in (Given at no. of Ti : 22, V : 23, Cr ; 24, Mn : 25, Fe : 26)"),
  opts("Mn (VII)", "Fe (III)", "Ti (III)", "V (IV)"),
  ["A"],
  p(r"Formula : \(\mathrm{\overset{+6}{Cr}O_2Cl_2}\)",
    r"\(\therefore\) \(\mathrm{Cr^{+6}} \longrightarrow 3d^0\)",
    r"\(\mathrm{Mn^{+7}} \longrightarrow 3d^0\)"))

q(81, "Solutions",
  p("The vapour pressure vs, temperature curve for a solution solvent system is shown below.",
    img(81, 9, (175, 945, 505, 1235), "graph of vapour pressure (vertical axis, with the 1 atm level marked by a dotted line) against temperature (horizontal axis, marked 80, 81, 82, 83 degrees C): two rising curves, the upper one starting at 80 and the lower one starting at 81; the upper curve reaches 1 atm at 82 and the lower curve reaches 1 atm at 83", level=210),
    r"The boiling point of the solvent is ____________ \(^\circ\)C.",
    "Given 1.00"),
  [], {"value": 82, "tolerance": 0},
  p("the temp. at which V.P. of solvent become 1 atm is called normal B.P. of solvent", r"Ans. [\(82^\circ\)C]"))

at(10)

q(82, "Some Basic Concepts of Chemistry",
  p(r"0.5 g of an organic compound (X) with 60% carbon will produce ____________ x 10<sup>−1</sup> g of \(\mathrm{CO_2}\) on complete combustion."),
  [], {"value": 11, "tolerance": 0},
  p(r"\(60 = \frac{12}{44} \times \frac{\text{wt. of CO}_2}{0.5} \times 100\)",
    r"wt. of \(\mathrm{CO_2} = \frac{60 \times 44 \times 0.5}{12 \times 100} = 1.1\)"),
  key="Verified on review (NTA key: 11)",
  note="The exponent of 10 was cut off in the source ('x 10^- g'); restored to x 10^-1 g. 0.5 g with 60% carbon has 0.3 g C, giving 0.3 x 44/12 = 1.1 g CO2 = 11 x 10^-1 g.")

q(83, "Chemical Kinetics",
  p("The number of given statements which is/are correct is ____________",
    "(A) The stronger the temperature dependence of the rate constant, the higher is the activation energy.",
    "(B) If a reaction has Zero activation energy, its rate is independent of temperature.",
    "(C) The stronger the temperature dependence of the rate constant, the smaller is the activation energy.",
    "(D) It there is no correlation between the temperature and the rate constant then it means that the reaction has negative activation energy."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(K = Ae^{-E_a/RT}\)",
    r"\(\frac{1}{K}\left(\frac{dK}{dT}\right) = \frac{E_a}{RT^2}\)",
    "Ans. (A, B)"))

q(84, "Chemical Bonding and Molecular Structure",
  p("The number of following factors which affect the percent covalent character of the ionic bond is ____________",
    "(A) Polarising power of cation", "(B) Extent of distortion of anion",
    "(C) Polarisability of the anion", "(D) Polarising power of anion"),
  [], {"value": 3, "tolerance": 0},
  p("Fajan's rule."))

q(85, "Equilibrium",
  p(r"The titration curve of weak acid vs. strong base with phenolphthalein as indicator) is shown below. The \(K_{\text{phenolphthalein}} = 4 \times 10^{-10}\).",
    "Given : log2 = 0.3",
    img(85, 10, (185, 890, 515, 1165), "titration curve: pH (vertical axis, marked 0, 6, 8, 10, 12) against volume of NaOH (horizontal axis, marked 5, 10, 15, 20, 25): the curve rises from about pH 5 to a flat buffer region near pH 6 to 7, then jumps steeply at 10 mL of NaOH from about pH 7 to about pH 11, and continues to rise slowly to about pH 13 at 25 mL; dashed lines mark pH 9 and a volume of 10", level=210),
    r"The number of following statements which is/are <u>correct</u> about phenolphthalein is ____________",
    "A. It can be used as an indicator for the titration of weak acid with weak base.",
    "B. It begins to change colour at pH = 8.4",
    "C. It is a weak organic base",
    "D. It is colourless in acidic medium"),
  [], {"value": 2, "tolerance": 0},
  p("1. Working pH range is 8 to 10",
    "2. It is colourless in acidic medium and pink in basic medium.",
    "3. It is an acidic indicator."))

at(11)

q(86, "States of Matter",
  p(img(86, 11, (180, 165, 510, 320), "three bulbs joined by pipes with stopcocks: CH4(g) at P = 2 atm, V = 2 L; CO2(g) at P = 4 atm, V = 3 L; Ne(g) at P = 3 atm, V = 4 L", level=210),
    r"Three bulbs are filled with \(\mathrm{CH_4}\), \(\mathrm{CO_2}\) and Ne as shown in the picture. The bulbs are connected through pipes of zero volume. When the stopcocks are opened and the temperature is kept constant throughout, the pressure of the system is found to be ____________ atm. (Nearest integer)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(n_1 + n_2 + n_3 = n_{Total}\)",
    r"\(\frac{P_1V_1}{RT} + \frac{P_2V_2}{RT} + \frac{P_3V_3}{RT} = \frac{P_TV_T}{RT}\)",
    r"\(2 \times 2 + 4 \times 3 + 3 \times 4 = P_T \times 9\)",
    r"\(P_T = 3\) atm"))

q(87, "Hydrocarbons",
  p(r"Molar mass of the hydrocarbon (X) which on ozonolysis consumes one mole of \(\mathrm{O_3}\) per mole of (X) and gives one mole each of ethanol and propanone is ____________ g \(\mathrm{mol^{-1}}\) (Molar mass of C : 12 g \(\mathrm{mol^{-1}}\), H : 1 g \(\mathrm{mol^{-1}}\))"),
  [], {"value": 70, "tolerance": 0},
  p(r"Reactant \(\xrightarrow[\text{Zn–H}_2\text{O}]{\text{O}_3}\) propanone + \(\mathrm{CH_3CHO}\)",
    r"Reactant : \(\mathrm{(CH_3)_2C=CH-CH_3}\) (\(\mathrm{C_5H_{10}}\))"),
  note="The question says the hydrocarbon gives one mole each of 'ethanol' and propanone; the solution shows ethanal (CH3CHO) as the product, so 'ethanol' is a source error. The answer 70 is unaffected.")

q(88, "Structure of Atom",
  p("The number of following statements which is/are <u>incorrect</u> is ____________",
    "(A) Line emission spectra are used to study the electronic structure",
    "(B) The emission spectra of atoms in the gas phase show a continuous spread of wavelength from red to violet",
    "(C) An absorption spectrum is like the photographic negative of an emission spectrum",
    "(D) The element helium was discovered in the sun by spectroscopic method"),
  [], {"value": 1, "tolerance": 0},
  p("Emission spectrum of an atom is discrete spectrum."))

q(89, "Thermodynamics",
  p(r"When a 60 W electric heater is immersed in a gas for 100s in a constant volume container with adiabatic walls, the temperature of the gas rises by \(5^\circ\)C. The heat capacity of the given gas is ____________ \(\mathrm{JK^{-1}}\) (Nearest integer)"),
  [], {"value": 1200, "tolerance": 0},
  p(r"\(q = C\Delta T\)", r"\(60 \times 100 = C \times 5\)", r"\(C = 1200\ \mathrm{JK^{-1}}\)"))

at(12)

q(90, "The p-Block Elements",
  p(r"\(\mathrm{XeF_4}\) reacts with \(\mathrm{SbF_5}\) to form",
    r"\(\mathrm{[XeF_m]^{n+}\ [SbF_y]^{z-}}\)",
    "m + n + y + z = ____________"),
  [], {"value": 11, "tolerance": 0},
  p(r"\(\mathrm{XeF_4 + SbF_5 \longrightarrow [XeF_3]^{\oplus}\ [SbF_6]^-}\)",
    "m = 3, p = 6", "n = 1, q = +1",
    "m + n + p + q = 3 + 1 + 6 + 1 = 11"),
  note="The solution uses the letters p and q where the question has y and z; the values m = 3, n = 1, y = 6, z = 1 give 11.")

paper.save()
