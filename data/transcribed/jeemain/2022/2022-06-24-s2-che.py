"""24 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-24-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"120 g of an organic compound that contains only carbon and hydrogen gives 330 g of \(\mathrm{CO_2}\) and 270 g of water on complete combustion. The percentage of carbon and hydrogen, respectively are"),
  opts("25 and 75", "40 and 60", "60 and 40", "75 and 25"),
  ["D"],
  p(r"Weight of \(\mathrm{CO_2}\) = 330 gram",
    r"Mole of \(\mathrm{CO_2} = \frac{330}{44}\) gram",
    r"Mole of C = \(\frac{330}{44}\) gram",
    r"Weight of C = \(\frac{330}{44} \times 12\) gram",
    r"% of C = \(\frac{330 \times 12 \times 100}{44 \times 120}\) = 75%",
    r"Weight of \(\mathrm{H_2O}\) = 270 gram",
    r"Mole of \(\mathrm{H_2O} = \frac{270}{18}\) gram",
    r"Weight of H = \(\frac{270}{18} \times 1\) gram",
    r"% of H = \(\frac{270 \times 100}{18 \times 120}\) = 25%"),
  note="In the working, the weight of H is printed as 270/18 x 1 g and the percentage as 270 x 100/(18 x 120), which are missing the factor 2 (each water has two H atoms); with it, H = 30 g = 25%, as printed. The answer D (75 and 25) is unaffected.")

q(2, "Structure of Atom",
  p(r"The energy of one mole of photons of radiation of wavelength 300 nm is",
    r"(Given : \(h = 6.63 \times 10^{-34}\) J s, \(N_A = 6.02 \times 10^{23}\ \mathrm{mol^{-1}}\), \(c = 3 \times 10^8\ \mathrm{m\ s^{-1}}\))"),
  opts(r"235 \(\mathrm{kJ\ mol^{-1}}\)", r"325 \(\mathrm{kJ\ mol^{-1}}\)", r"399 \(\mathrm{kJ\ mol^{-1}}\)", r"435 \(\mathrm{kJ\ mol^{-1}}\)"),
  ["C"],
  p(r"\(E_T = \frac{N_A h c}{\lambda}\)",
    r"or \(E_T = \frac{6.02 \times 10^{23} \times 6.63 \times 10^{-34} \times 3 \times 10^8}{300 \times 10^{-9}}\)",
    r"= \(0.399 \times 10^6\) = 399 kJ/mole"))

at(3)

q(3, "Chemical Bonding and Molecular Structure",
  p(r"The correct order of bond orders of \(\mathrm{C_2^{2-}}\), \(\mathrm{N_2^{2-}}\) and \(\mathrm{O_2^{2-}}\) is, respectively"),
  opts(r"\(\mathrm{C_2^{2-} \lt N_2^{2-} \lt O_2^{2-}}\)", r"\(\mathrm{O_2^{2-} \lt N_2^{2-} \lt C_2^{2-}}\)",
       r"\(\mathrm{C_2^{2-} \lt O_2^{2-} \lt N_2^{2-}}\)", r"\(\mathrm{N_2^{2-} \lt C_2^{2-} \lt O_2^{2-}}\)"),
  ["B"],
  p(r"Bond order: (i) \(\mathrm{C_2^{2-}}\): 3; (ii) \(\mathrm{N_2^{2-}}\): 2; (iii) \(\mathrm{O_2^{2-}}\): 1."))

q(4, "Thermodynamics",
  p(r"At 25\(^\circ\)C and 1 atm pressure, the enthalpies of combustion are as given below:",
    r"Substance H\(_2\): \(\Delta_c H^\ominus\) = \(-286.0\ \mathrm{kJ\ mol^{-1}}\); C (graphite): \(-394.0\ \mathrm{kJ\ mol^{-1}}\); \(\mathrm{C_2H_6(g)}\): \(-1560.0\ \mathrm{kJ\ mol^{-1}}\).",
    "The enthalpy of formation of ethane is"),
  opts(r"+54.0 \(\mathrm{kJ\ mol^{-1}}\)", r"\(-68.0\ \mathrm{kJ\ mol^{-1}}\)", r"\(-86.0\ \mathrm{kJ\ mol^{-1}}\)", r"+97.0 \(\mathrm{kJ\ mol^{-1}}\)"),
  ["C"],
  p("Given",
    r"(i) \(\mathrm{C_2H_6(g) + \frac{7}{2}O_2(g) \longrightarrow 2CO_2(g) + 3H_2O(l)}\), \(\Delta H^\circ_{comb} = -1560.0\) kJ/mole",
    r"(ii) \(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g)}\), \(\Delta H^\circ_{comb} = -394.0\) kJ/mole",
    r"(iii) \(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \longrightarrow H_2O(g)}\), \(\Delta H^\circ_{comb} = -286.0\) kJ/mole",
    r"Target: \(\mathrm{2C(s) + 3H_2(g) \longrightarrow C_2H_6(g)}\), \(\Delta H^\circ_{rxn} = \Delta H^\circ_f(\mathrm{C_2H_6, g})\)",
    r"\(\Delta H^\circ_r = \Delta H^\circ_c\)(reactant) \(-\) \(\Delta H^\circ_c\)(Product)",
    r"\(= 2 \times (-394) + 3(-286) - (-1560)\)",
    r"\(= -788 - 858 + 1560\)",
    r"= \(-86.0\) kJ/mole"))

at(4)

q(5, "Chemical Kinetics",
  p(r"For a first order reaction, the time required for completion of 90% reaction is \(x\) times the half life of the reaction. The value of \(x\) is",
    r"(Given: \(\ln 10 = 2.303\) and \(\log 2 = 0.3010\))"),
  opts("1.12", "2.43", "3.32", "33.31"),
  ["C"],
  p(r"\(T_{90\%} = \frac{2.303}{K}\log\left(\frac{100}{10}\right) = \frac{2.303}{K}\log 10\)",
    r"\(T_{50\%} = \frac{2.303}{K}\log\left(\frac{100}{50}\right) = \frac{2.303}{K}\log 2\)",
    r"\(\frac{T_{90\%}}{T_{50\%}} = \frac{\log 10}{\log 2} = \frac{1}{0.3010} = 3.32\)"))

q(6, "Classification of Elements and Periodicity in Properties",
  p("Metals generally melt at very high temperature. Amongst the following, the metal with the highest melting point will be"),
  opts("Hg", "Ag", "Ga", "Cs"),
  ["B"],
  p("Melting points: Ag 961.8°C; Ga 29.76°C; Cs 28.5°C; Hg −38.3°C."))

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p("Which of the following chemical reactions represents Hall-Heroult Process?"),
  opts(r"\(\mathrm{Cr_2O_3 + 2Al \rightarrow Al_2O_3 + 2Cr}\)", r"\(\mathrm{2Al_2O_3 + 3C \rightarrow 4Al + 3CO_2}\)",
       r"\(\mathrm{FeO + CO \rightarrow Fe + CO_2}\)", r"\(\mathrm{2[Au(CN)_2]^-_{(aq)} + Zn(s) \rightarrow 2Au(s) + [Zn(CN_4)]^{2-}}\)"),
  ["B"],
  p(r"The electrolysis of the molten mass is carried out in an electrolytic cell using carbon electrodes. The oxygen liberated at anode reacts with the carbon of anode producing CO and \(\mathrm{CO_2}\). The electrolytic reactions are :",
    r"Cathode : \(\mathrm{Al^{3+}}\) (melt) + \(3e^-\) \(\longrightarrow\) Al(l)",
    r"Anode : C(s) + \(\mathrm{O^{2-}}\) (melt) \(\longrightarrow\) CO(g) + \(2e^-\)",
    r"C(s) + \(\mathrm{2O^{2-}}\) (melt) \(\longrightarrow\) \(\mathrm{CO_2}\) (g) + \(4e^-\)",
    r"Net Reaction : \(\mathrm{2Al_2O_3 + 3C \longrightarrow 4Al + 3CO_2}\)"))

q(8, "The s-Block Elements",
  p("In the industrial production of which of the following, molecular hydrogen is obtained as a byproduct ?"),
  opts("NaOH", "NaCl", "Na metal", r"\(\mathrm{Na_2CO_3}\)"),
  ["A"],
  p(r"Cathode: \(\mathrm{Na^+ + e^- \xrightarrow{Hg} }\) Na-amalgam",
    r"Anode : \(\mathrm{Cl^- \longrightarrow \frac{1}{2}Cl_2 + e^-}\)",
    r"\(\mathrm{2Na\text{-}amalgam + 2H_2O \longrightarrow 2NaOH + 2Hg + H_2}\)",
    img(8, 6, (175, 125, 640, 540), "diaphragm cell for brine electrolysis: brine enters on the left of a porous diaphragm, chlorine gas leaves from the anode side, hydrogen gas leaves from the cathode side, and sodium hydroxide and sodium chloride solution flows out at the bottom right", level=215)))

at(6)

q(9, "The s-Block Elements",
  p("Which one of the following compounds is used as a chemical in certain type of fire extinguishers?"),
  opts("Baking soda", "Soda ash", "Washing soda", "Caustic Soda"),
  ["A"],
  p("Fire extinguisher contain sodium bicarbonate (Baking soda)"))

q(10, "The p-Block Elements",
  p(r"\(\mathrm{PCl_5}\) is well known, but \(\mathrm{NCl_5}\) is not. Because,"),
  opts("nitrogen is less reactive than phosphorous.", "nitrogen doesn't have d-orbitals in its valence shell.",
       "catenation tendency is weaker in nitrogen than phosphorous.", "size of phosphorous is larger than nitrogen."),
  ["B"],
  p("Nitrogen do not have vacant d-orbitals so it do not expands its octet, while phosphorous have vacant 3d orbitals so it can expands its octet."))

at(7)

q(11, "Coordination Compounds",
  p(r"Transition metal complex with highest value of crystal field splitting (\(\Delta_0\)) will be"),
  opts(r"\(\mathrm{[Cr(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Mo(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Fe(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Os(H_2O)_6]^{3+}}\)"),
  ["D"],
  p(r"5d series member have more value of \(\Delta_0\) in comparison to 3d & 4d complexes."))

q(12, "Environmental Chemistry",
  p("Some gases are responsible for heating of atmosphere (green house effect). Identify from the following the gaseous species which does not cause it."),
  opts(r"\(\mathrm{CH_4}\)", r"\(\mathrm{O_3}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{N_2}\)"),
  ["D"],
  p(r"Green house gases are \(\mathrm{CO_2}\), \(\mathrm{CH_4}\), Chlorofluoro carbon, \(\mathrm{O_3}\), \(\mathrm{N_2O}\), \(\mathrm{H_2O}\)",
    "<strong>Note :</strong> Gas, which is not a green house gas is nitrogen."))

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Arrange the following carbocations in decreasing order of stability.",
    img(13, 7, (280, 965, 750, 1110), "three carbocations: A is a cyclopentyl cation (positive charge on a ring carbon of cyclopentane); B is a tetrahydrofuran ring with the positive charge on the carbon next to the ring oxygen; C is a tetrahydrofuran ring with the positive charge on the carbon one position further from the oxygen (the carbon beta to oxygen)", level=215)),
  opts(r"\(\mathrm{A} > \mathrm{C} > \mathrm{B}\)", r"\(\mathrm{A} > \mathrm{B} > \mathrm{C}\)", r"\(\mathrm{C} > \mathrm{B} > \mathrm{A}\)", r"\(\mathrm{C} > \mathrm{A} > \mathrm{B}\)"),
  ["A", "B", "C", "D"],
  p("No correct answer given.",
    "Correct answer is B > A > C, due to resonance in B.",
    img(13, 8, (175, 190, 440, 310), "the correct order shown by the source: B > A > C, where B is the oxygen-stabilised cation next to the ring oxygen, A the cyclopentyl cation and C the cation beta to the oxygen", level=215)),
  status="BONUS",
  key="Resonance: BONUS",
  note="Resonance marks this Bonus: none of the four options is correct. Its working gives the correct order as B > A > C, which is not among the options. All four options are listed as accepted.")

at(8)

q(14, "Hydrocarbons",
  p("Given below are two statements.",
    r"Statement I: The presence of weaker \(\pi\)-bonds make alkenes less stable than alkanes.",
    "Statement II: The strength of the double bond is greater than that of carbon-carbon single bond.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["A"],
  p(r"\(\pi\) bond is weaker than \(\sigma\) bond"))

q(15, "Hydrocarbons",
  p(r"Which of the following reagents / reactions will convert 'A' to 'B'?",
    img(15, 8, (290, 1014, 840, 1128), "compound A, 4-methyl-1-methylenecyclohexane (a cyclohexane ring with CH3 on one carbon and an exocyclic =CH2 on the carbon opposite), is converted to compound B, 4-methylcyclohexane-1-carbaldehyde (the same ring with CHO in place of =CH2)", level=215)),
  opts("PCC oxidation", "Ozonolysis", r"\(\mathrm{BH_3}\), \(\mathrm{H_2O_2}\) / \(\mathrm{^-OH}\) followed by PCC oxidation", r"HBr, hydrolysis followed by oxidation by \(\mathrm{K_2Cr_2O_7}\)."),
  ["C"],
  p(img(15, 9, (180, 140, 820, 245), "4-methyl-1-methylenecyclohexane with BH3/THF then H2O2/OH- gives 4-methylcyclohexylmethanol (CH2OH), which on PCC gives 4-methylcyclohexane-1-carbaldehyde (CHO)", level=215)))

at(9)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Hex-4-ene-2-ol on treatment with PCC gives 'A'. 'A' on reaction with sodium hypoiodite gives 'B', which on further heating with soda lime gives 'C'. The compound 'C' is"),
  opts("2-pentene", "proponaldehyde", "2-butene", "4-methylpent-2-ene"),
  ["C"],
  p(img(16, 9, (180, 670, 870, 900), "hex-4-en-2-ol is oxidised to hex-4-en-2-one; with I2/OH- this gives pent-3-enoic acid and CHI3; the acid heated with NaOH, CaO gives 2-butene", level=215)))

q(17, "Amines",
  p("The conversion of propan-1-ol to n-butylamine involves the sequential addition of reagents. The correct sequential order of reagents is"),
  opts(r"(i) \(\mathrm{SOCl_2}\) (ii) KCN (iii) \(\mathrm{H_2}\)/Ni, Na(Hg)/\(\mathrm{C_2H_5OH}\)",
       r"(i) HCl (ii) \(\mathrm{H_2}\)/Ni, Na(Hg)/\(\mathrm{C_2H_5OH}\)",
       r"(i) \(\mathrm{SOCl_2}\) (ii) KCN (iii) \(\mathrm{CH_3NH_2}\)",
       r"(i) HCl (ii) \(\mathrm{CH_3NH_2}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3CH_2CH_2OH \xrightarrow{SOCl_2} CH_3CH_2CH_2Cl \xrightarrow{KCN} CH_3CH_2CH_2CN \xrightarrow[Na\text{-}Hg/C_2H_5OH]{H_2/Ni} CH_3CH_2CH_2CH_2NH_2}\)"))

at(10)

q(18, "Polymers",
  p("Which of the following is <strong>not</strong> an example of a condensation polymer?"),
  opts("Nylon 6,6", "Decron", "Buna-N", "Silicone"),
  ["C"],
  p("Buna-N is a addition polymer of Buta-di-en and styrene."))

q(19, "Chemistry in Everyday Life",
  p("The structure shown below is of which well-known drug molecule ?",
    img(19, 10, (305, 525, 830, 722), "structure of a drug: an imidazole ring (with an NH) carrying a methyl group and a CH2-S-CH2CH2-NH chain, whose nitrogen is bonded to a guanidine carbon that carries =N-CN (cyanoimino) and NHCH3", level=215)),
  opts("Ranitidine", "Seldane", "Cimetidine", "Codeine"),
  ["C"],
  p("It is fact"))

q(20, "Practical Chemistry",
  p("In the flame test of a mixture of salts, a green flame with blue centre was observed. Which one of the following cations may be present?"),
  opts(r"\(\mathrm{Cu^{2+}}\)", r"\(\mathrm{Sr^{2+}}\)", r"\(\mathrm{Ba^{2+}}\)", r"\(\mathrm{Ca^{2+}}\)"),
  ["A"],
  p(r"Colour of flame and metal ion in salt: Green with blue center: \(\mathrm{Cu^{+2}}\); Apple green: \(\mathrm{Ba^{+2}}\); Pink violet: \(\mathrm{K^{+2}}\); Crimson Red: \(\mathrm{Li^{+2}}\)."),
  note="The source's table prints the charges of K and Li as +2 (K+2, Li+2); they are +1 ions. Printed as is; the answer is unaffected.")

at(11)

q(21, "States of Matter",
  p(r"At 300 K, a sample of 3.0 g of gas A occupies the same volume as 0.2 g of hydrogen at 200 K at the same pressure. The molar mass of gas A is ________ \(\mathrm{g\ mol^{-1}}\). (nearest integer) Assume that the behaviour of gases as ideal.",
    r"(Given: The molar mass of hydrogen (\(\mathrm{H_2}\)) gas is 2.0 \(\mathrm{g\ mol^{-1}}\).)"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"From \(PV = nRT\), according to question :",
    r"\((PV)_{gas} = (PV)_{H_2}\)",
    r"\((nRT)_{gas} = (nRT)_{H_2}\)",
    r"\(\frac{3}{(MM)_{gas}} \times R \times 300 = \frac{0.2}{2} \times R \times 200\)",
    r"\((MM)_{gas}\) = 45 g/mole"))

q(22, "Solutions",
  p(r"A company dissolves 'x' amount of \(\mathrm{CO_2}\) at 298 K in 1 litre of water to prepare soda water. X = ________ \(\times 10^{-3}\) g. (nearest integer)",
    r"(Given: partial pressure of \(\mathrm{CO_2}\) at 298 K = 0.835 bar.",
    r"Henry's law constant for \(\mathrm{CO_2}\) at 298K = 1.67 kbar.",
    r"Atomic mass of H, C and O is 1, 12, and 16 g \(\mathrm{mol^{-1}}\), respectively)"),
  [],
  {"value": 1221, "tolerance": 0},
  p("Using Henry's law",
    r"\(P_{gas} = K_H X_{gas}\)",
    r"\(10^{-3} \times [0.835] = 1.67\left[\frac{n_{CO_2}}{n_{CO_2} + 55.5}\right]\)",
    r"\(10^{-3} \times [0.5] = \frac{n_{CO_2}}{n_{CO_2} + 55.5}\)",
    r"\(\frac{n_{CO_2}}{55.5} = 0.5 \times 10^{-3}\)",
    r"\(n_{CO_2} = 27.75 \times 10^{-3}\) mole",
    r"\(n_{CO_2} = (27.75 \times 10^{-3}) \times 44\)",
    r"\(= 1221 \times 10^{-3}\) gram"))

at(12)

q(23, "Equilibrium",
  p(r"\(\mathrm{PCl_5}\) dissociates as",
    r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)",
    r"5 moles of \(\mathrm{PCl_5}\) are placed in a 200 litre vessel which contains 2 moles of \(\mathrm{N_2}\) and is maintained at 600 K. The equilibrium pressure is 2.46 atm. The equilibrium constant \(K_p\) for the dissociation of \(\mathrm{PCl_5}\) is ________ \(\times 10^{-3}\). (nearest integer)",
    r"(Given: R = 0.082 L atm \(\mathrm{K^{-1}\ mol^{-1}}\); Assume ideal gas behaviour)"),
  [],
  {"value": 1107, "tolerance": 0},
  p("Volume = 200 liter",
    r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)",
    r"Initial mole: 5 mole, \(-\), \(-\)",
    r"At equilibrium: \((5 - x)\), \(x\), \(x\)",
    r"\(n_{total} = (5 + x) + n_{N_2} = (7 + x)\)",
    r"At equilibrium \(\Rightarrow PV = nRT\)",
    r"\(n_{total} = \frac{PV}{RT} = \frac{2.46 \times 200}{0.082 \times 600} = 10\)",
    r"\(n_{total} = (7 + x) = 10\); \(x = 3\)",
    r"\(K_p = \frac{\left(\frac{3}{10} \times 2.46\right)\left(\frac{3}{10} \times 2.46\right)}{\left(\frac{2}{10} \times 2.46\right)} = \frac{3}{10 \times 2} \times 2.46 \times 3 = \frac{9 \times 2.46}{10 \times 2} = 1107\)"))

q(24, "Electrochemistry",
  p(r"The resistance of a conductivity cell containing 0.01 M KCl solution at 298 K is 1750 \(\Omega\). If the conductivity of 0.01M KCl solution at 298 K is \(0.152 \times 10^{-3}\ \mathrm{S\ cm^{-1}}\), then the cell constant of the conductivity cell is ________ \(\times 10^{-3}\ \mathrm{cm^{-1}}\)."),
  [],
  {"value": 266, "tolerance": 0},
  p(r"For KCl solution \(\Rightarrow R = 1750\ \Omega\)",
    r"\(K = 0.152 \times 10^{-3}\ \mathrm{S\ cm^{-1}}\)",
    r"\(K = \left(\frac{\ell}{a}\right)\frac{1}{R}\)",
    r"Cell Constant = \(\left(\frac{\ell}{a}\right) = (K) \times R\)",
    r"\(= [0.152 \times 10^{-3} \times 1750]\)",
    r"\(= 266 \times 10^{-3}\ \mathrm{cm^{-1}}\)"))

at(13)

q(25, "Surface Chemistry",
  p(r"When 200 mL of 0.2 M acetic acid is shaken with 0.6 g of wood charcoal, the final concentration of acetic acid after adsorption is 0.1 M. The mass of acetic acid adsorbed per gram of carbon is ________ g."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Mole of acetic acid absorbed (on 0.6 gram charcoal) = \([0.2 \times 200] \times 10^{-3} - (0.1 \times 200)10^{-3}\)",
    r"\(= 40 \times 10^{-3} - 20 \times 10^{-3} = 20 \times 10^{-3}\)",
    r"Weight of \(\mathrm{CH_3COOH}\) absorbed (on 0.6 gram charcoal) = \((20 \times 10^{-3})\ 60\)",
    r"\(= 1200 \times 10^{-3}\) gram = 1.2 gram",
    r"Mass of \(\mathrm{CH_3COOH}\) absorbed per gram = \(\frac{1.2}{0.6}\) = 2 gram"))

q(26, "General Principles and Processes of Isolation of Elements",
  p("(a) Baryte, (b) Galena, (c) Zinc blende and (d) Copper pyrites. How many of these minerals are sulphide based?"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"(a) \(\mathrm{BaSO_4}\) - Baryte",
    r"(b) PbS - Galena",
    r"(c) ZnS - Zinc blende",
    r"(d) \(\mathrm{CuFeS_2}\) - Copper pyrite"))

q(27, "The d- and f-Block Elements",
  p("Manganese (VI) has ability to disproportionate in acidic solution. The difference in oxidation states of two ions it forms in acidic solution is ________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"In acidic solution Mn(VI) become unstable relative to Mn(VII) and Mn(IV)",
    r"\(\mathrm{3MnO_4^{2-}(aq.) + 4H^+(aq.) \longrightarrow 2\overset{+7}{Mn}O_4^- + \overset{+4}{Mn}O_2 + 2H_2O}\)",
    "So difference in oxidation state of product ions of Mn is = 3"))

at(14)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.2 g of an organic compound was subjected to estimation of nitrogen by Dumas method in which volume of \(\mathrm{N_2}\) evolved (at STP) was found to be 22.400 mL. The percentage of nitrogen in the compound is ________. [nearest integer]",
    r"(Given: Molar mass of \(\mathrm{N_2}\) is 28 \(\mathrm{g\ mol^{-1}}\), Molar volume of \(\mathrm{N_2}\) at STP : 22.4L )"),
  [],
  {"value": 14, "tolerance": 0},
  p(r"Vol of \(\mathrm{N_2}\) gas = 22.4 ml at STP",
    r"Mole of \(\mathrm{N_2}\) gas = \(\frac{22.4}{22400} = \frac{1}{1000}\) mole",
    r"Weight of \(\mathrm{N_2}\) gas = \(\frac{1}{1000} \times 28\)",
    r"% of N in organic compound = \(\frac{28}{1000} \times \frac{100}{0.2}\) = 14%"))

q(29, "Haloalkanes and Haloarenes",
  p(img(29, 14, (170, 600, 640, 715), "4-chloro-3-methylpent-1-ene drawn as a skeletal chain with Cl on the second carbon from the left, a methyl branch on the next carbon and a terminal C=C double bond, treated with NaOH/H2O to give the major product P", level=215),
    r"Consider the above reaction. The number of \(\pi\) electrons present in the product 'P' is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(29, 14, (170, 885, 540, 975), "the chloro compound with NaOH/H2O by SN2 gives the corresponding alcohol, with OH replacing Cl and the double bond unchanged", level=215)))

q(30, "Biomolecules",
  p("In alanylglycylleucylalanylvaline, the number of peptide linkages is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p("Ala-Gly-Leu-Ala-Val",
    "The amino acids are connected to each other by peptide linkage."))

paper.save()
