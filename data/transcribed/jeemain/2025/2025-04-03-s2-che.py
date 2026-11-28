"""3 Apr 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Some Basic Concepts of Chemistry",
  p(r"10 mL of 2 M NaOH solution is added to 20 mL of 1 M HCl solution kept in a beaker. Now, 10 mL of this mixture is poured into a volumetric flask of 100 mL containing 2 moles of HCl and made the volume upto the mark with distilled water. The solution in this flask is:"),
  opts("10 M HCl solution", "0.2 M NaCl solution", "Neutral solution", "20 M HCl solution"),
  ["D"],
  p(r"\(\mathrm{NaOH + HCl \longrightarrow NaCl + H_2O}\)",
    r"Millimole: \(2 \times 10\), \(1 \times 20\) \(\rightarrow\) 0, 0, 20 millimole NaCl",
    "Total volume = 30 mL",
    r"In 10 mL millimole of NaCl \(= \frac{20}{30} \times 10 = \frac{20}{3}\)",
    r"Again molarity of HCl \(= \frac{2}{100} \times 1000 = 20\) M"))

q(52, "Some Basic Concepts of Chemistry",
  p(r"Mass of magnesium required to produce 220 mL of hydrogen gas at STP on reaction with excess of dil. HCl is",
    r"Given: Molar mass of Mg is 24 g mol<sup>–1</sup>."),
  opts("236 mg", "0.24 mg", "2.444 g", "235.7 g"),
  ["A"],
  p(r"\(\mathrm{Mg + 2HCl \longrightarrow MgCl_2 + H_2(g)}\)",
    r"Moles of \(\mathrm{H_2} = \frac{220}{22400}\) = moles of Mg (HCl in excess)",
    r"Mass of Mg \(= \left(\frac{220}{22400}\right) \times 24 = 0.236\) gram = 236 mg"))

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Hyperconjugation is not a permanent effect.",
    "<strong>Statement II:</strong> In general, greater the number of alkyl groups attached to a positively charged C-atom, greater is the hyperconjugation interaction and stabilization of the cation.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["C"],
  p("Hyperconjugation is a permanent effect."))

q(54, "The p-Block Elements",
  p("The correct orders among the following are",
    r"(A) Atomic radius : \(\mathrm{B \lt Al \lt Ga \lt In \lt Tl}\)",
    r"(B) Electronegativity : \(\mathrm{Al \lt Ga \lt In \lt Tl \lt B}\)",
    r"(C) Density : \(\mathrm{Tl \lt In \lt Ga \lt Al \lt B}\)",
    r"(D) 1st Ionisation Energy: \(\mathrm{In \lt Al \lt Ga \lt Tl \lt B}\)",
    "Choose the correct answer from the options given below:"),
  opts("C and D Only", "B and D Only", "A and B Only", "A and C Only"),
  ["B"],
  p("Order of ionisation energy and electronegativity is correct."))

at(3)

q(55, "Biomolecules",
  p("Fat soluble vitamins are:",
    "A. Vitamin B<sub>1</sub>", "B. Vitamin C", "C. Vitamin E", "D. Vitamin B<sub>12</sub>", "E. Vitamin K",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("C &amp; E Only", "A &amp; B Only", "C &amp; D Only", "B &amp; C Only"),
  ["A"],
  p("Fat soluble vitamins are A, D, E &amp; K."))

q(56, "Thermodynamics",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> When a system containing ice in equilibrium with water (liquid) is heated, heat is absorbed by the system and there is no change in the temperature of the system until whole ice gets melted.",
    "<strong>Statement II:</strong> At melting point of ice, there is absorption of heat in order to overcome intermolecular forces of attraction within the molecules of water in ice and kinetic energy of molecules is not increased at melting point.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is true but Statement II is false"),
  ["B"],
  p(r"\(\mathrm{H_2O(s) \rightleftharpoons H_2O(\ell)}\)",
    "If heat is given to this equilibrium system there is no change in temperature until all ice is melted."))

q(57, "Electrochemistry",
  p(r"40 mL of a mixture of \(\mathrm{CH_3COOH}\) and HCl (aqueous solution) is titrated against 0.1 M NaOH solution conductometrically. Which of the following statement is <strong>correct</strong>?",
    img(57, 3, (170, 856, 470, 1097), "conductance (mS) versus volume of NaOH (mL): falls from A to B at 2.0 mL, rises slowly from B to C at 5.0 mL, then rises steeply from C to D")),
  opts("Point 'C' indicates the complete neutralisation of HCl",
       r"\(\mathrm{CH_3COOH}\) is neutralised first followed by neutralisation of HCl",
       r"The concentration of \(\mathrm{CH_3COOH}\) in the original mixture is 0.005 M",
       "The concentration of HCl in the original mixture is 0.005 M"),
  ["D"],
  p("At point B complete neutralization of HCl will take place.",
    r"\(\mathrm{HCl + NaOH \longrightarrow NaCl + H_2O}\)",
    "0.2 millimole HCl reacts with 0.2 millimole NaOH",
    r"Concentration of HCl \(= \frac{0.2}{40} = 0.005\) M"))

at(4)

q(58, "Structure of Atom",
  p("For electrons in '2s' and '2p' orbitals, the angular momentum values, respectively are :"),
  opts(r"0 and \(\sqrt{6}\frac{h}{2\pi}\)", r"\(\frac{h}{2\pi}\) and \(\sqrt{2}\frac{h}{2\pi}\)",
       r"\(\sqrt{2}\frac{h}{2\pi}\) and 0", r"0 and \(\sqrt{2}\frac{h}{2\pi}\)"),
  ["D"],
  p(r"<table><tr><th>Orbital</th><th>Angular momentum</th></tr>"
    r"<tr><td>2s</td><td>0</td></tr>"
    r"<tr><td>2p</td><td>\(\sqrt{2}\frac{h}{2\pi}\)</td></tr></table>"))

q(59, "Classification of Elements and Periodicity in Properties",
  p(r"Match the <strong>LIST-I</strong> and <strong>LIST-II</strong>",
    r"<table><tr><th colspan='2'>List-I (Family)</th><th colspan='2'>List-II (Symbol of Element)</th></tr>"
    r"<tr><td>A.</td><td>Pnictogen (group 15)</td><td>I.</td><td>Ts</td></tr>"
    r"<tr><td>B.</td><td>Chalcogen</td><td>II.</td><td>Og</td></tr>"
    r"<tr><td>C.</td><td>Halogen</td><td>III.</td><td>Lv</td></tr>"
    r"<tr><td>D.</td><td>Noble gas</td><td>IV.</td><td>Mc</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-IV, B-III, C-I, D-II", "A-II, B-III, C-IV, D-I"),
  ["C"],
  p(r"<table><tr><th colspan='2'>(Family)</th><th>(Symbol of Element)</th></tr>"
    r"<tr><td>A.</td><td>group 15</td><td>Mc</td></tr>"
    r"<tr><td>B.</td><td>Chalcogen</td><td>Lv</td></tr>"
    r"<tr><td>C.</td><td>Halogen</td><td>Ts</td></tr>"
    r"<tr><td>D.</td><td>Noble gas</td><td>Og</td></tr></table>"))

q(60, "Haloalkanes and Haloarenes",
  p("In the following series of reactions identify the major products A &amp; B respectively",
    img(60, 4, (355, 928, 832, 1066), "bromobenzene treated with SO3/H2SO4 gives major product A, which with Br2, Fe gives major product B")),
  opts(img(60, 4, (198, 1070, 520, 1225), "A: 4-bromobenzenesulfonic acid; B: 3,4-dibromobenzenesulfonic acid"),
       img(60, 4, (630, 1070, 960, 1225), "A: 2-bromobenzenesulfonic acid; B: 2,6-dibromobenzenesulfonic acid"),
       img(60, 4, (198, 1235, 525, 1382), "A: 2-bromobenzenesulfonic acid; B: 2,5-dibromobenzenesulfonic acid"),
       img(60, 4, (630, 1222, 960, 1382), "A: 4-bromobenzenesulfonic acid; B: 2,4-dibromobenzenesulfonic acid")),
  ["A"],
  p(img(60, 5, (175, 132, 562, 282), "bromobenzene with SO3/H2SO4 gives p-bromobenzenesulfonic acid; Br2/Fe then gives 3,4-dibromobenzenesulfonic acid")))

at(5)

q(61, "Amines",
  p("The sequence from the following that would result in giving predominantly 3, 4, 5-Tribromoaniline is :"),
  opts(img(61, 5, (198, 332, 515, 428), "aniline with Br2, water"),
       img(61, 5, (198, 430, 478, 532), "benzene with (i) Br2, AlBr3 (ii) NH3"),
       img(61, 5, (198, 538, 706, 665), "4-nitroaniline with (i) Br2 (excess), acetic acid (ii) NaNO2, HCl, CuBr (iii) Sn, HCl"),
       img(61, 5, (198, 667, 566, 770), "nitrobenzene with (i) Br2, acetic acid (ii) Sn, HCl")),
  ["C"],
  p(img(61, 5, (170, 808, 920, 952), "4-nitroaniline with Br2/AcOH gives 2,6-dibromo-4-nitroaniline; NaNO2/HCl/CuBr gives 3,4,5-tribromonitrobenzene; Sn/HCl gives 3,4,5-tribromoaniline")))

q(62, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product (P) in the following reaction is :",
    r"\[\mathrm{Ph-CO-CHO \xrightarrow[\Delta]{KOH} P\ (Major\ Product)}\]"),
  opts(r"\(\mathrm{Ph-CH(OH)-COO^- K^+}\)", r"\(\mathrm{Ph-CO-CH_2OH}\)",
       r"\(\mathrm{Ph-CO-COO^- K^+}\)", r"\(\mathrm{Ph-CH(OH)-CH_2OH}\)"),
  ["A"],
  p(r"\[\mathrm{Ph-CO-CHO \xrightarrow[\Delta]{KOH} Ph-CH(OH)-COO^- K^+}\]",
    "Cannizzaro's reaction"))

at(6)

q(63, "Polymers",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Wet cotton clothes made of cellulose based carbohydrate takes comparatively longer time to get dried than wet nylon polymer based clothes.",
    "<strong>Statement II:</strong> Intermolecular hydrogen bonding with water molecule is more in nylon-based clothes than in the case of cotton clothes.",
    "In the light of above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["B"],
  p("Cellulose has three hydroxyl groups in one glucose unit so cellulose forms more intermolecular H-bonds with water than nylon does."))

q(64, "The d- and f-Block Elements",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> \(\mathrm{CrO_3}\) is a stronger oxidizing agent than \(\mathrm{MoO_3}\)",
    "<strong>Statement II:</strong> Cr(VI) is more stable than Mo(VI)",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["D"],
  p("Mo(VI) is more stable than Cr(VI)",
    r"So \(\mathrm{CrO_3}\) is stronger oxidising agent than \(\mathrm{MoO_3}\)"))

q(65, "Chemical Kinetics",
  p("Consider the following statements related to temperature dependence of rate constants. Identify the correct statements.",
    "A. The Arrhenius equation holds true only for an elementary homogenous reaction.",
    "B. The unit of A is same as that of k in Arrhenius equation.",
    "C. At a given temperature, a low activation energy means a fast reaction.",
    "D. A and Ea as used in Arrhenius equation depend on temperature.",
    r"E. When \(E_a \gg RT\), A and Ea become interdependent.",
    "Choose the correct answer from the options given below:"),
  opts("B and C Only", "A, C and D Only", "A and B Only", "B, D and E Only"),
  ["A"],
  p("Arrhenius equation",
    r"\(k = Ae^{-E_a/RT}\)",
    "So unit of A &amp; k is same.",
    "At given temperature, low activation energy means a fast reaction."))

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("What is the correct IUPAC name of",
    img(66, 6, (486, 1172, 658, 1287), "benzene ring with CO2H, OH ortho to it, Br next to OH, and NO2 para to OH")),
  opts("3-Bromo-2-hydroxy-5-nitrobenzoic acid", "3-Bromo-4-hydroxy-1-nitrobenzoic acid",
       "2-Hydroxy-3-bromo-5-nitrobenzoic acid", "5-Nitro-3-bromo-2-hydroxybenzoic acid"),
  ["A"],
  p(img(66, 7, (175, 128, 372, 250), "ring numbered: C1 COOH, C2 OH, C3 Br, C5 NO2"),
    "3-Bromo-2-hydroxy-5-nitrobenzoic acid"))

at(7)

q(67, "Practical Chemistry",
  p("Compounds that should not be used as primary standards in titrimetric analysis are :",
    r"A. \(\mathrm{Na_2Cr_2O_7}\)", "B. Oxalic acid", "C. NaOH",
    r"D. \(\mathrm{FeSO_4 \cdot 6H_2O}\)", "E. Sodium tetraborate",
    "Choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("B and D Only", "A, C and D Only", "C, D and E Only", "D and E Only"),
  ["B"],
  p("Oxalic acid &amp; sodium tetraborate are used as primary standards."))

q(68, "Electrochemistry",
  p(r"The standard cell potential \(\left(E^{\ominus}_{cell}\right)\) of a fuel cell based on the oxidation of methanol in air that has been used to power television relay station is measured as 1.21 V. The standard half cell reduction potential for \(\mathrm{O_2}\) \(\left(E^{0}_{\mathrm{O_2/H_2O}}\right)\) is 1.229 V.",
    "Choose the correct statement:"),
  opts(r"The standard half cell reduction potential for the reduction of \(\mathrm{CO_2}\) \(\left(E^{0}_{\mathrm{CO_2/CH_3OH}}\right)\) is 19 mV",
       "Reduction of methanol takes place at the cathode.",
       "Oxygen is formed at the anode.",
       "Reactants are fed at one go to each electrode."),
  ["A"],
  p(r"\(E^0_{cell} = (E^0_{RP})_{Cathode} - (E^0_{RP})_{Anode}\)",
    r"\(E^0_{cell} = E^0_{\mathrm{O_2/H_2O}} - E^0_{\mathrm{CO_2/CH_3OH}}\)",
    r"\(1.21 = 1.229 - E^0_{\mathrm{CO_2/CH_3OH}}\)",
    r"\(E^0_{\mathrm{CO_2/CH_3OH}} = 0.019\) V = 19 mV"))

q(69, "Coordination Compounds",
  p("Identify the diamagnetic octahedral complex ions from below ;",
    r"A. \(\mathrm{[Mn(CN)_6]^{3-}}\)", r"B. \(\mathrm{[Co(NH_3)_6]^{3+}}\)",
    r"C. \(\mathrm{[Fe(CN)_6]^{4-}}\)", r"D. \(\mathrm{[Co(H_2O)_3F_3]}\)",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A and C Only", "B and C Only", "A and D Only", "B and D Only"),
  ["B"],
  p(r"<table><tr><th>Complex</th><th>Magnetic Character</th></tr>"
    r"<tr><td>A. \(\mathrm{[Mn(CN)_6]^{3-}}\)</td><td>paramagnetic</td></tr>"
    r"<tr><td>B. \(\mathrm{[Co(NH_3)_6]^{3+}}\)</td><td>diamagnetic</td></tr>"
    r"<tr><td>C. \(\mathrm{[Fe(CN)_6]^{4-}}\)</td><td>diamagnetic</td></tr>"
    r"<tr><td>D. \(\mathrm{[Co(H_2O)_3F_3]}\)</td><td>paramagnetic</td></tr></table>"))

at(8)

q(70, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Dumas' method for estimation of nitrogen 0.4 g of an organic compound gave 60 mL of nitrogen collected at 300 K temperature and 715 mm Hg pressure. The percentage composition of nitrogen in the compound is",
    "(Given : Aqueous tension at 300 K = 15 mm Hg)"),
  opts("7.85 %", "20.95 %", "17.46 %", "15.71 %"),
  ["D"],
  p("Actual pressure = 715 – 15 = 700 mm",
    r"Volume of \(\mathrm{N_2}\) at STP \(= \frac{273 \times 700 \times 60}{300 \times 760} = 50.28\) mL",
    r"60 mL \(\mathrm{N_2}\) weight \(= \frac{28 \times 50.28}{22400} = 0.0628\) g",
    r"% of \(\mathrm{N_2} = \frac{0.0628}{0.4} \times 100 = 15.7\%\)"))

q(71, "Thermodynamics",
  p(r"A sample of n-octane (1.14 g) was completely burnt in excess of oxygen in a bomb calorimeter, whose heat capacity is 5 kJ K<sup>–1</sup>. As a result of combustion reaction, the temperature of the calorimeter is increased by 5 K. The magnitude of the heat of combustion of octane at constant volume is ________ kJ mol<sup>–1</sup> (nearest integer)."),
  [],
  {"value": 2500, "tolerance": 0},
  p(r"Bomb calorimeter works at constant volume so heat released must be equal to \(\Delta U\)",
    r"Heat released \(= 5 \times 5 = 25\) kJ for \(\frac{1.14}{114} = 0.01\) mol",
    r"So \(q_V = 2500\) kJ/mol"))

q(72, "Thermodynamics",
  p(img(72, 8, (170, 955, 500, 1197), "P (atm) versus V (cm3): 1 at (1000, 1.00) up to 2 at (1000, 3.00), across to 3 at (2000, 3.00), down to 4 at (2000, 1.00)"),
    r"A perfect gas (0.1 mol) having \(\bar{C}_V = 1.50R\) (independent of temperature) undergoes the above transformation from point 1 to point 4. If each step is reversible, the total work done (w) while going from point 1 to point 4 is (–) ________ J (nearest integer)",
    r"[Given: R = 0.082 L atm K<sup>–1</sup> mol<sup>–1</sup>]"),
  [],
  {"value": 304, "tolerance": 0},
  p(r"Work is done only in process 2 to 3",
    r"\(W_{2\to3} = -\int p\,dV\)",
    r"\(= -3 \times 1\) atm L",
    r"\(= -3 \times 101.3\) J",
    r"\(= -304\) J"))

at(9)

q(73, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The total number of structural isomers possible for the substituted benzene derivatives with the molecular formula \(\mathrm{C_9H_{12}}\) is ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(img(73, 9, (170, 412, 972, 722), "eight isomers: n-propylbenzene, isopropylbenzene (cumene), o-, m- and p-ethyltoluene, 1,2,3-, 1,2,4- and 1,3,5-trimethylbenzene")))

q(74, "The d- and f-Block Elements",
  p("Among Sc, Mn, Co and Cu, identify the element with highest enthalpy of atomisation. The spin only magnetic moment value of that element in its +2 oxidation state is ________ BM (in nearest integer)."),
  [],
  {"value": 4, "tolerance": 0},
  p("Among Sc, Mn, Co and Cu highest enthalpy of atomisation is Co",
    r"\(\mathrm{Co^{2+}} = 3d^7\)",
    "So unpaired electrons = 3",
    r"\(\mu = \sqrt{15}\) BM \(\approx 3.87 \approx 4\) BM"))

q(75, "Some Basic Concepts of Chemistry",
  p("X g of nitrobenzene on nitration gave 4.2 g of m-dinitrobenzene.",
    "X = ________ g. (nearest integer)",
    r"[Given : molar mass (in g mol<sup>–1</sup>) C : 12, H : 1, O : 16, N : 14]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{C_6H_5NO_2 \xrightarrow{Nitration} m\text{-}C_6H_4(NO_2)_2}\)",
    "Nitrobenzene: molar mass = 123",
    "m-Dinitrobenzene: wt. 4.2 g, molar mass = 168, moles = 0.025",
    r"\(x = 123 \times 0.025 = 3.075\) g \(\approx 3\) g"))

paper.save()
