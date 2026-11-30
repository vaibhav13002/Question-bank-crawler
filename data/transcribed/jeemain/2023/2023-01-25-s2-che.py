"""25 Jan 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> In froth floatation method a rotating paddle agitates the mixture to drive air out of it.",
    "<strong>Statement II:</strong> Iron pyrites are generally avoided for extraction of iron due to environmental reasons.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and statement II are false", "Both Statement I and statement II are true",
       "Statement I is false but statement II is true", "Statement I is true but statement II is false."),
  ["C"], p("Theory Based"))

q(32, "Amines",
  p("Match List I with List II",
    img(32, 2, (170, 543, 665, 690), "table: List I (Amines) A. Aniline, B. Ethanamine, C. N-Ethylethanamine, D. N,N-Diethylethanamine; List II (pKb) I. 3.25, II. 3.00, III. 9.38, IV. 3.29"),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-I, B-IV, C-II, D-III", "A-III, B-II, C-I, D-IV"),
  ["A"], p(r"Greater the basic strength, smaller the \(\mathrm{pK_b}\) value."))

q(33, "Environmental Chemistry",
  p("A. Ammonium salts produce haze in atmosphere.",
    "B. Ozone gets produced when atmospheric oxygen reacts with chlorine radicals.",
    "C. Polychlorinated biphenyls act as cleansing solvents.",
    "D. 'Blue baby' syndrome occurs due to the presence of excess of sulphate ions in water.",
    "Choose the correct answer from the options given below :"),
  opts("B and C only", "A and C only", "A and D only", "A, B and C only"),
  ["B"], p("It is fact."))

q(34, "Polymers",
  p("Match List I with List II",
    img(34, 2, (170, 1185, 720, 1325), "table: List I (Name of polymer) A. Glyptal, B. Neoprene, C. Acrilan, D. LDP; List II (use) I. Flexible pipes, II. Synthetic wool, III. Paints and Lacquers, IV. Gaskets"),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II"),
  ["B"], p("Fact"))

at(3)

q(35, "Alcohols, Phenols and Ethers",
  p("Find out the major product from the following reaction.",
    img(35, 3, (160, 260, 600, 440), r"2,2,6-trimethylcyclohexanol (OH next to the carbon bearing the methyl group, adjacent to the gem-dimethyl carbon) heated with concentrated H2SO4")),
  opts(img(35, 3, (170, 440, 360, 630), "cyclohexane with a methyl group and an exocyclic methylene (=CH2) on adjacent carbons and a second methyl group on the next carbon"),
       img(35, 3, (600, 440, 800, 622), "cyclohexene with a methyl on one alkene carbon (the other alkene carbon is CH) and a gem-dimethyl carbon in the ring"),
       img(35, 3, (170, 620, 380, 800), "cyclohexene with a methyl on one alkene carbon and a gem-dimethyl carbon next to the other alkene carbon"),
       img(35, 3, (600, 620, 800, 800), "tetrasubstituted cyclohexene: both alkene carbons carry methyl groups (1,2-dimethyl on the double bond) and another methyl on an adjacent carbon")),
  ["D"],
  p(img(35, 3, (160, 865, 720, 965), "protonated alcohol loses water to give a secondary carbocation, then methyl shift gives a tertiary carbocation, then loss of a proton gives the tetrasubstituted alkene")))

q(36, "The s-Block Elements",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> The alkali metals and their salts impart characteristic colour to reducing flame.",
    "<strong>Reason R:</strong> Alkali metals can be detected using flame tests.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("A is not correct but R is correct", "Both A and R are correct but R is NOT the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A", "A is correct but R is not correct"),
  ["A"], p("Theory Based"))

at(4)

q(37, "Aldehydes, Ketones and Carboxylic Acids",
  p("'A' in the given reaction is",
    img(37, 4, (170, 170, 735, 320), "2,2-dimethylpropanal (pivalaldehyde) plus 2-hydroxy-2-methylpropanoic acid, with H+, gives 'A' (major)")),
  opts(img(37, 4, (170, 350, 500, 550), "five-membered ring with two O atoms (1,3-dioxolane) carrying a tert-butyl group, a hydroxyl group and a gem-dimethyl carbon"),
       img(37, 4, (605, 370, 920, 545), "open-chain ether: tert-butyl-CH(OH)-O-C(CH3)2-COOH"),
       img(37, 4, (210, 570, 510, 730), "ester: (CH3)3C-C(=O)-O-C(CH3)3 drawn with an OH on the tert-butyl carbon"),
       img(37, 4, (635, 545, 880, 720), "1,3-dioxolan-4-one ring bearing a tert-butyl group at C2 and a gem-dimethyl at C5, with a C=O in the ring")),
  ["D"],
  p(img(37, 4, (170, 790, 990, 985), "aldehyde plus hydroxy acid with H+ gives a hemiacetal, which closes to the five-membered 1,3-dioxolan-4-one ring")))

q(38, "Hydrogen",
  p("Match List I with List II",
    img(38, 4, (195, 1035, 815, 1185), "table: List I A. Cobalt catalyst, B. Syngas, C. Nickel catalyst, D. Brine solution; List II I. (H2+Cl2) production, II. Water gas production, III. Coal gasification, IV. Methanol production"),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-I, D-II", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-II, D-III", "A-IV, B-III, C-II, D-I"),
  ["D"], p("Theory Based."))

at(5)

q(39, "The p-Block Elements",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A:</strong> Carbon forms two important oxides \(-\) CO and \(\mathrm{CO_2}\). CO is neutral whereas \(\mathrm{CO_2}\) is acidic in nature",
    r"<strong>Reason R:</strong> \(\mathrm{CO_2}\) can combine with water in a limited way to form carbonic acid, while CO is sparingly soluble in water.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("A is not correct but R is correct", "Both A and R are correct but R is NOT the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A", "A is correct but R is not correct"),
  ["C"],
  p(r"(i) \(\mathrm{CO_2}\) is acidic as it form carbonic acid.",
    r"\(\mathrm{CO_2(g) + H_2O \longrightarrow H_2CO_3}\)",
    "(ii) CO is almost insoluble in water."))

q(40, "Coordination Compounds",
  p("Match List I with List II",
    img(40, 5, (198, 597, 820, 798), "table: List I coordination entity A. [CoCl(NH3)5]2+, B. [Co(NH3)6]3+, C. [Co(CN)6]3-, D. [Cu(H2O)4]2+; List II wavelength of light absorbed in nm I. 310, II. 475, III. 535, IV. 600"),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-II, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-III, D-II", "A-III, B-I, C-II, D-IV"),
  ["A"], p(r"\(\Delta_o \uparrow\ \lambda \downarrow\ \left\{\Delta_o = \frac{hc}{\lambda}\right\}\)"))

q(41, "Solutions",
  p(r"What is the mass ratio of ethylene glycol (\(\mathrm{C_2H_6O_2}\), molar mass=62 g/mol) required for making 500 g of 0.25 molal aqueous solution and 250 mL of 0.25 molal aqueous solution?"),
  opts("1:2", "1:1", "3:1", "2:1"),
  ["D"],
  p(r"\(\frac{\text{Millimole of I case}}{\text{Millimole of II case}} = \frac{500 \times 0.25}{250 \times 0.25} = \frac{2}{1}\)", "2 : 1"))

at(6)

q(42, "The s-Block Elements",
  p("Which one among the following metals is the weakest reducing agent?"),
  opts("Rb", "Na", "Li", "K"),
  ["B"],
  p("According to electrochemical series",
    r"\(\mathrm{Li^+/Li \longrightarrow -3.05\,V}\)", r"\(\mathrm{Cs^+/Cs \longrightarrow -2.92\,V}\)",
    r"\(\mathrm{Na^+/Na \longrightarrow -2.71\,V}\)", r"\(\mathrm{K^+/K \longrightarrow -2.93\,V}\)"),
  note="The working lists Cs instead of Rb (Rb is the option); Na has the least negative potential in either case, so the key holds.")

q(43, "The d- and f-Block Elements",
  p("Potassium dichromate acts as a strong oxidizing agent in acidic solution. During this process, the oxidation state changes from"),
  opts("+6 to +3", "+6 to +2", "+3 to +1", "+2 to +1"),
  ["A"], p(r"\(\mathrm{Cr_2O_7^{-2} \xrightarrow{H^+} Cr^{+3}}\)"))

q(44, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List I with List II",
    img(44, 6, (180, 650, 836, 822), "table: List I isometric pairs A. Propanamine and N-methylethanamine, B. Hexan-2-one and Hexan-3-one, C. Ethanamide and Hydroxyethanimine, D. o-nitrophenol and p-nitrophenol; List II type of isomers I. Metamers, II. Positional isomers, III. Functional isomers, IV. Tautomers"),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-I, D-IV", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II"),
  ["B"], p("Based on definition of positional, functional, Metamers and Tautomers form of isomerism."))

q(45, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The isomeric deuterated bromide with molecular formula \(\mathrm{C_4H_8DBr}\) having two chiral carbon atoms is"),
  opts(r"2 \(-\) Bromo \(-\)1 \(-\) deuterobutane", r"2 \(-\) Bromo \(-\)2 \(-\) deuterobutane",
       r"2 \(-\) Bromo \(-\)3 \(-\) deuterobutane", r"2 \(-\) Bromo \(-\)1 \(-\) deuteron \(-\) 2 \(-\) methylpropane"),
  ["C"],
  p(r"\(\mathrm{CH_3-C^*HBr-C^*HD-CH_3}\) (C-2 and C-3 are the chiral carbons)", "2-Bromo-3-deuterobutane"),
  note="The working is headed '(2)' but describes 2-bromo-3-deuterobutane, which is option 3, the key.")

at(7)

q(46, "Equilibrium",
  p(r"When the hydrogen ion concentration \(\mathrm{[H^+]}\) changes by a factor of 1000, the value of pH of the solution ______"),
  opts("decreases by 3 units", "decreases by 2 units", "increases by 3 units", "increases by 1000 units"),
  ["C"],
  p(r"\((\mathrm{pH})_1 = -\log C\)", r"\((\mathrm{pH})_2 = -\log 10^3 C = -[\log 10^3 + \log C]\)", r"\(= -3 - \log C\)",
    r"\((\mathrm{pH})_2 - (\mathrm{pH})_1 = -3\)", r"\(\Rightarrow\) Decreased by 3"),
  status="NEEDS_REVIEW",
  note="The question does not say whether [H+] rises or falls by the factor of 1000, so both option (1) (decreases by 3, if [H+] rises) and option (3) (increases by 3, if it falls) can be right; the source's working ends with 'decreased by 3' while NTA and Resonance key option 3. Decide whether to keep NTA's option 3, accept both 1 and 3, or mark it bonus.")

q(47, "Chemical Bonding and Molecular Structure",
  p("<strong>Statement I:</strong> Dipole moment is a vector quantity and by convention it is depicted by a small arrow with tail on the negative centre and head pointing towards the positive centre.",
    "<strong>Statement II:</strong> The crossed arrow of the dipole moment symbolizes the direction of the shift of charges in the molecules.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are correct.", "Statement I is correct but statement II is incorrect.",
       "Statement I is incorrect but statement II is correct.", "Both Statement I and Statement II are incorrect."),
  ["B"], p("Theory Based"),
  status="NEEDS_REVIEW",
  note="Check against NCERT Class 11, Chemical Bonding (dipole moment): it says the dipole is 'depicted by a small arrow with tail on the negative centre and head pointing towards the positive centre' (Statement I) and that the crossed arrow 'symbolises the direction of the shift of electron density' (Statement II), which would make both correct, option (1). NTA keys option 2 and Resonance option 4; NTA's option 2 kept until checked.")

q(48, "Practical Chemistry",
  p(r"A chloride salt solution acidified with dil \(\mathrm{HNO_3}\) gives a curdy white precipitate, [A] on addition of \(\mathrm{AgNO_3}\). [A] on treatment with \(\mathrm{NH_4OH}\) gives a clear solution B. A and B are respectively."),
  opts(r"\(\mathrm{H[AgCl_3]}\) & \(\mathrm{(NH_4)[Ag(OH)_2]}\)", r"\(\mathrm{H[AgCl_3]}\) & \(\mathrm{[Ag(NH_3)_2]Cl}\)",
       r"AgCl & \(\mathrm{[Ag(NH_3)_2]Cl}\)", r"AgCl & \(\mathrm{(NH_4)[Ag(OH)_2]}\)"),
  ["C"],
  p(r"\(\mathrm{MCl + AgNO_3 \longrightarrow AgCl\!\downarrow +}\)  (A = AgCl)",
    r"\(\mathrm{AgCl \xrightarrow{NH_4OH} [Ag(NH_3)_2]^+Cl^-}\)  (B)"))

q(49, "Classification of Elements and Periodicity in Properties",
  p("Which of the following represents the correct order of metallic character of the given elements?"),
  opts("Be &lt; Si &lt; Mg &lt; K", "K &lt; Mg &lt; Be &lt; Si", "Be &lt; Si &lt; K &lt; Mg", "Si &lt; Be &lt; Mg &lt; K"),
  ["D"], p("According to electropositive character", "Si is having non metallic character"))

at(8)

q(50, "Chemistry in Everyday Life",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> Butylated hydroxy anisole when added to butter increases its shelf life.",
    "<strong>Reason R:</strong> Butylated hydroxy anisole is more reactive towards oxygen than food.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("A is correct but R is not correct", "Both A and R are correct but R is NOT the correct explanation of A",
       "A is not correct but R is correct", "Both A and R are correct but R is the correct explanation of A"),
  ["D"], p("Fact NCERT-XII part-2 Page 458."))

q(51, "Alcohols, Phenols and Ethers",
  p("Number of compounds giving (i) red colouration with ceric ammonium nitrate and also (ii) positive iodoform test from the following is ______",
    img(51, 8, (170, 470, 700, 890), "eight compounds: acetophenone; 1-phenylpropan-2-ol; acetaldehyde; butan-2-ol; ethyl methyl ether-type ether (CH3CH2-O-CH2CH3); 2-phenylethanol; 1-cyclohexylpropan-2-ol; 2-cyclohexylpropan-2-ol (cyclohexane carrying C(OH)(CH3)2)")),
  [], {"value": 3, "tolerance": 0},
  p(r"Only I, II, III gives iodoform test as well as red colour with ceric ammonium nitrate as they have \(\mathrm{CH_3CH(OH)-}\) group."),
  note="The working says 'I, II, III' but its numbering does not match the order of the figure; the compounds with the CH3CH(OH)- group in the figure are the 1-phenylpropan-2-ol, butan-2-ol and 1-cyclohexylpropan-2-ol, three in all, which matches the key.")

q(52, "Some Basic Concepts of Chemistry",
  p(r"Number of hydrogen atoms per molecule of a hydrocarbon A having 85.8% carbon is ______ (Given: Molar mass of A= 84 g \(\mathrm{mol^{-1}}\))"),
  [], {"value": 12, "tolerance": 0},
  p(r"C = \(\frac{85.8}{12}\), H = \(\frac{14.2}{1}\)", r"\(\mathrm{C_{7.15}H_{14.2}}\)", r"\(\mathrm{CH_2}\)",
    r"\(n \times \mathrm{EF_{mass}} = \mathrm{MF_{mass}}\)", r"\(14 \times n = 84\)", r"\(n = 6\)", r"\(\mathrm{C_6H_{12}}\)"))

at(9)

q(53, "Electrochemistry",
  p(r"\(\mathrm{Pt(s)\ H_2(g)(1\ bar)|H^+(aq)\ (1\ M)\ ||\ M^{+3}(aq),\ M^+(aq)\ |\ Pt(s)}\)",
    r"The \(\mathrm{E_{cell}}\) for the given cell is 0.1115 V at 298 K when \(\frac{[\mathrm{M^+(aq)}]}{[\mathrm{M^{+3}(aq)}]} = 10^a\)",
    "The value of a is ______",
    r"Given: \(E^\theta_{\mathrm{M^{+3}/M^+}} = 0.2\,\mathrm{V}\)",
    r"\(\frac{2.303RT}{F} = 0.059\,\mathrm{V}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(0.1115 = \frac{0.059}{2}\log\frac{[\mathrm{M^+}]}{[\mathrm{M^{+3}}]}\) or \(\frac{[\mathrm{M^+}]}{[\mathrm{M^{+3}}]} = 10^3\)"),
  note="The printed working omits the standard potential term (0.2 V); with it, 0.1115 = 0.2 − (0.059/2) log([M+]/[M3+]) gives a = 3, the key.")

q(54, "Solutions",
  p(r"The number of pairs of the solutions having the same value of the osmotic pressure from the following is______ . (Assume 100% ionization)",
    r"A. 0.500 M \(\mathrm{C_2H_5OH}\) (aq) and 0.25 M KBr (aq)",
    r"B. 0.100 M \(\mathrm{K_4[Fe(CN)_6]}\) (aq) and 0.100 M \(\mathrm{FeSO_4(NH_4)_2SO_4}\) (aq)",
    r"C. 0.05 M \(\mathrm{K_4[Fe(CN)_6]}\) (aq) and 0.25 M NaCl (aq)",
    r"D. 0.15 M NaCl (aq) and 0.1 M \(\mathrm{BaCl_2}\) (aq)",
    r"E. 0.02 M \(\mathrm{KCl.MgCl_2.6H_2O}\) (aq) and 0.05 M KCl (aq)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\pi \propto iC\)", "A, B, D and E"))

q(55, "Thermodynamics",
  p(r"28.0 L of \(\mathrm{CO_2}\) is produced on complete combustion of 16.8 L gaseous mixture of ethene and methane at 25°C and 1 atm. Heat evolved during the combustion process is ______ kJ.",
    r"Given: \(\Delta H_c(\mathrm{CH_4}) = -900\ \mathrm{kJ\ mol^{-1}}\)",
    r"\(\Delta H_c(\mathrm{C_2H_4}) = -1400\ \mathrm{kJ\ mol^{-1}}\)"),
  [], {"value": 925, "tolerance": 0},
  p(r"\(\mathrm{CH_4 + 2O_2 \longrightarrow CO_2 + 2H_2O}\)  (x L of \(\mathrm{CH_4}\) gives x L of \(\mathrm{CO_2}\))",
    r"\(\mathrm{C_2H_4 + 3O_2 \longrightarrow 2CO_2 + 2H_2O}\)  ((16.8 − x) L of \(\mathrm{C_2H_4}\) gives 2(16.8 − x) L of \(\mathrm{CO_2}\))",
    r"\(x + 2(16.8 - x) = 28\)", r"\(\mathrm{CH_4} = x = 5.6\ \mathrm{L}\)", r"\(\mathrm{C_2H_4} = 16.8 - 5.6 = 11.2\ \mathrm{L}\)",
    r"\(n_{\mathrm{CH_4}} = \frac{5.6}{22.4} = \frac{1}{4}\)", r"\(n_{\mathrm{C_2H_4}} = \frac{11.2}{22.4} = \frac{1}{2}\)",
    r"\(\therefore\) Heat released = \(\frac{1}{4} \times 900 + \frac{1}{2} \times 1400\)", r"= 225 + 700 = 925 kJ"))

at(10)

q(56, "States of Matter",
  p("Based on the given figure the number of correct statement/ is/are",
    img(56, 10, (445, 150, 760, 345), "a beaker of liquid with a molecule on the surface and a molecule in the bulk marked"),
    "(1) Surface tension is the outcome of equal attractive and repulsive forces acting on the liquid molecule in bulk.",
    "(2) Surface tension is due to uneven forces acting on the molecules present on the surface.",
    "(3) The molecule in the bulk can never come to the liquid surface",
    "(4) The molecules on the surface are responsible for vapour pressure if the system is a closed system."),
  [], {"value": 2, "tolerance": 0},
  p("Theory Based 2 and 4"))

q(57, "Structure of Atom",
  p(r"The number of given orbitals which have electron density along the axis is ______________",
    r"\(p_x,\ p_y,\ p_z,\ d_{xy},\ d_{xz},\ d_{z^2},\ d_{x^2-y^2}\)"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(p_x\), \(p_y\), \(p_z\), \(d_{x^2-y^2}\) & \(d_{z^2}\) orbital (\(e_g\)) are axial orbitals"))

q(58, "Surface Chemistry",
  p("The number of <strong>incorrect</strong> statement/s from the following is/are______",
    "(1) Water vapours are adsorbed by anhydrous calcium chloride.",
    "(2) There is a decrease in surface energy during adsorption.",
    r"(3) As the adsorption proceeds, \(\Delta H\) becomes more and more negative.",
    "(4) Adsorption is accompanied by decrease in entropy of the system."),
  [], {"value": 2, "tolerance": 0},
  p("Theory Based (1) and (3)"))

at(11)

q(59, "Chemical Kinetics",
  p(r"A first order reaction has the rate constant, k = 4.6 \(\times\) \(10^{-3}\ \mathrm{s^{-1}}\). The number of <strong>correct</strong> statement/s from the following is/are______",
    "Given: log 3 = 0.48",
    "A. Reaction completes in 1000 s.",
    "B. The reaction has a half-life of 500 s.",
    "C. The time required for 10% completion is 25 times the time required for 90% completion.",
    r"D. The degree of dissociation is equal to \((1 - e^{-kt})\)",
    "E. The rate and the rate constant have the same unit."),
  [], {"value": 1, "tolerance": 0},
  p("Only D is correct.", "A: a first order reaction never completes. B: half-life = 0.693/(4.6 × 10<sup>–3</sup>) ≈ 150 s. C: t<sub>90%</sub>/t<sub>10%</sub> = log 10 / log(10/9) = 1/0.04 = 25, so the 90% time is 25 times the 10% time, not the reverse. E: units differ (mol L<sup>–1</sup> s<sup>–1</sup> and s<sup>–1</sup>).", "D is correct:",
    r"\(C_t = C_o e^{-kt}\)", r"\(C_o \rightarrow C_o - C_t\)", r"\(1 \rightarrow \frac{C_o - C_t}{C_o}\)"),
  key="Verified on review (NTA and Resonance key: 2)",
  note="The key 2 counts statement C, but C as printed is reversed: with log 3 = 0.48 the time for 90% completion is 25 times that for 10%, not the other way round. A, B and E are false too, so only D is correct and the answer is 1; the solution is corrected.")

q(60, "Coordination Compounds",
  p(r"Total number of moles of AgCl precipitated on addition of excess of \(\mathrm{AgNO_3}\) to one mole each of the following complexes \(\mathrm{[Co(NH_3)_4Cl_2]Cl}\), \(\mathrm{[Ni(H_2O)_6]Cl_2}\), \(\mathrm{[Pt(NH_3)_2Cl_2]}\) and \(\mathrm{[Pd(NH_3)_4]Cl_2}\) is ______ ."),
  [], {"value": 5, "tolerance": 0},
  p(r"Theory Based (PPT will occur by free \(\mathrm{Cl^-}\) ions)"))

paper.save()
