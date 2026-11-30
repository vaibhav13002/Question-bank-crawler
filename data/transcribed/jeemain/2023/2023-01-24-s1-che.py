"""24 Jan 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-answers PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-24-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Solutions",
  p("In the depression of freezing point experiment",
    "A. Vapour pressure of the solution is less than that of pure solvent",
    "B. Vapour pressure of the solution is more than that of pure solvent",
    "C. Only solute molecules solidify at the freezing point",
    "D. Only solvent molecules solidify at the freezing point",
    "Choose the most appropriate answer from the options given below:"),
  opts("A only", "B and C only", "A and C only", "A and D only"),
  ["D"], p("In the depression of freezing point experiment", "A. Vapour pressure of the solution is less than that of pure solvent", "B. Only solvent molecule get solidified."))

q(32, "Chemical Bonding and Molecular Structure",
  p("Order of Covalent bond;",
    r"A. \(\mathrm{KF \gt KI}\); \(\mathrm{LiF \gt KF}\)",
    r"B. \(\mathrm{KF \lt KI}\); \(\mathrm{LiF \gt KF}\)",
    r"C. \(\mathrm{SnCl_4 \gt SnCl_2}\); \(\mathrm{CuCl \gt NaCl}\)",
    r"D. \(\mathrm{LiF \gt KF}\); \(\mathrm{CuCl \lt NaCl}\)",
    r"E. \(\mathrm{KF \lt KI}\); \(\mathrm{CuCl \gt NaCl}\)",
    "Choose the correct answer from the options given below:"),
  opts("A, B only", "B, C only", "B, C, E only", "C, E only"),
  ["C"], p("Order of covalent character bond is", r"B. \(\mathrm{KF \lt KI}\) &amp; \(\mathrm{LiF \gt KF}\)", r"C. \(\mathrm{SnCl_4 \gt SnCl_2}\) &amp; \(\mathrm{CuCl \gt NaCl}\)", r"E. \(\mathrm{KF \lt KI}\) &amp; \(\mathrm{CuCl \gt NaCl}\)"))

q(33, "General Principles and Processes of Isolation of Elements",
  p("Match List I with List II.",
    "LIST-I: A. Reverberatory furnace; B. Electrolytic cell; C. Blast furnace; D. Zone Refining furnace",
    "LIST-II: I. Pig Iron; II. Aluminum; III. Silicon; IV. Copper",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-I, B-IV, C-II, D-III", "A-IV, B-II, C-I, D-III"),
  ["D"], None)

q(34, "Environmental Chemistry",
  p("Which of the following is true about freons?"),
  opts("These are radicals of chlorine and chlorine monoxide", "These are chlorofluorocarbon compounds",
       "All radicals are called freons", "These are chemicals causing skin cancer"),
  ["B"], p("Freons are chlorofluoro carbons", "Ex. Freon 012, 112 etc."))

at(3)

q(35, "The s-Block Elements",
  p("Match List I with List II",
    "LIST-I: A. Chlorophyll; B. Soda ash; C. Dentistry, Ornamental work; D. Used in white washing",
    r"LIST-II: I. \(\mathrm{Na_2CO_3}\); II. \(\mathrm{CaSO_4}\); III. \(\mathrm{Mg^{2+}}\); IV. \(\mathrm{Ca(OH)_2}\)",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-II, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-III, D-IV"),
  ["A"], p("Theory Based"))

q(36, "The d- and f-Block Elements",
  p("The magnetic moment of a transition metal compound has been calculated to be 3.87 B.M. The metal ion is"),
  opts(r"\(\mathrm{Ti^{2+}}\)", r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{V^{2+}}\)", r"\(\mathrm{Cr^{2+}}\)"),
  ["C"], p('<table border="1"><tr><th>Ion</th><th>Outer electronic configuration</th><th>no. of unpaired electron</th><th>Magnetic moment</th></tr>'
    r'<tr><td>\(\mathrm{Mn^{2+}}\)</td><td>\(3d^5 4s^0\)</td><td>5</td><td>\(\sqrt{35}\) BM</td></tr>'
    r'<tr><td>\(\mathrm{V^{2+}}\)</td><td>\(3d^3 4s^0\)</td><td>3</td><td>\(\sqrt{15}\) BM</td></tr>'
    r'<tr><td>\(\mathrm{Ti^{2+}}\)</td><td>\(3d^2 4s^0\)</td><td>2</td><td>\(\sqrt{8}\) BM</td></tr>'
    r'<tr><td>\(\mathrm{Cr^{2+}}\)</td><td>\(3d^4 4s^0\)</td><td>4</td><td>\(\sqrt{24}\) BM</td></tr></table>'))

q(37, "Hydrogen",
  p("Decreasing order of the hydrogen bonding in following forms of water is correctly represented by",
    "A. Liquid water &nbsp; B. Ice &nbsp; C. Impure water",
    "Choose the correct answer from the options given below:"),
  opts("C > B > A", "B > A > C", "A = B > C", "A > B > C"),
  ["B"], p(r"In ice each \(\mathrm{H_2O}\) molecule forms four H-bonds &amp; is tetrahedrally structured so strength of H bond is greater in ice than in pure water."))

at(4)

q(38, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"'R' formed in the following sequence of reactions is :",
    img(38, 4, (170, 115, 880, 265), "4-chloroacetophenone treated with NaCN/HOAc gives P, then EtOH/H+ gives Q, then (i) 2 MeMgBr (ii) H3O+ gives R, the major product")),
  opts(img(38, 4, (170, 265, 430, 388), "4-cyanophenyl attached to C(OH)(Me) bearing a tert-butyl group"),
       img(38, 4, (600, 265, 860, 388), "4-chlorophenyl-C(OH)(Me)2"),
       img(38, 4, (170, 388, 430, 501), "4-chlorophenyl attached to C(OH)(Me) bearing C(Me)2OH"),
       img(38, 4, (600, 385, 860, 510), "4-cyanophenyl-C(OH)(Me)2")),
  ["C"], p(img(38, 4, (170, 545, 930, 915), "worked scheme: 4-chloroacetophenone with NaCN then AcOH gives the cyanohydrin P; H3O+, C2H5OH gives the ethyl ester Q (hydroxy ester); MeMgBr then H3O+ gives R, a diol with 4-chlorophenyl, OH, CH3 and C(CH3)2OH on one carbon")))

q(39, "Aldehydes, Ketones and Carboxylic Acids",
  p("Compound (X) undergoes following sequence of reactions to give the Lactone (Y).",
    img(39, 4, (165, 960, 905, 1135), "Compound X reacts with (i) HCHO, KOH (ii) KCN(alc) (iii) H3O+ to give lactone Y: a five-membered lactone with OH on the carbon next to C=O and a gem-dimethyl carbon next to the ring CH2-O")),
  opts(r"\(\mathrm{HOCH_2{-}C(CH_3)_2{-}CHO}\)", r"\(\mathrm{(CH_3)_2CH{-}CH_2{-}CHO}\)",
       r"\(\mathrm{(CH_3)_2CH{-}CHO}\)", r"\(\mathrm{(CH_3)_2CH{-}CH_2{-}CH_2{-}CHO}\)"),
  ["C"], p(img(39, 5, (170, 125, 900, 390), "worked scheme: Me2CH-CHO with OH-, CH2O gives Me2C(CH2OH)CHO; CN- gives the cyanohydrin anion; H3O+ gives the hydroxy acid Me2C(CH2OH)CH(OH)COOH; esterification gives the lactone")))

at(5)

q(40, "Coordination Compounds",
  p("An ammoniacal metal salt solution gives a brilliant red precipitate on addition of dimethylglyoxime. The metal ion is:"),
  opts(r"\(\mathrm{Co^{2+}}\)", r"\(\mathrm{Fe^{2+}}\)", r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Cu^{2+}}\)"),
  ["C"], p(r"\(\mathrm{Ni^{2+} + dmg + NH_4OH \rightarrow [Ni(dmg)_2]\downarrow + NH_4^+ + H_2O}\)", "red ppt"))

q(41, "The s-Block Elements",
  p(r"Reaction of BeO with ammonia and hydrogen fluoride gives A which on thermal decomposition gives \(\mathrm{BeF_2}\) and \(\mathrm{NH_4F}\). What is 'A' ?"),
  opts(r"\(\mathrm{(NH_4)BeF_3}\)", r"\(\mathrm{H_3NBeF_3}\)", r"\(\mathrm{(NH_4)Be_2F_5}\)", r"\(\mathrm{(NH_4)_2BeF_4}\)"),
  ["D"], p(r"Thermal decomposition of \(\mathrm{(NH_4)_2BeF_4}\) is the best route for preparation of \(\mathrm{BeF_2}\)"))

q(42, "Haloalkanes and Haloarenes",
  p("<strong>Assertion A :</strong> Hydrolysis of an alkyl chloride is a slow reaction but in the presence of NaI, the rate of the hydrolysis increases.",
    r"<strong>Reason R :</strong> \(\mathrm{I^-}\) is a good nucleophile as well as a good leaving group.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is false but R is true", "A is true but R is false",
       "Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A"),
  ["D"], p(r"\(\mathrm{I^-}\) being good nucleophile form R-I which get hydrolysed readily"))

at(6)

q(43, "Chemistry in Everyday Life",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> Noradrenaline is a neurotransmitter.",
    "<strong>Statement II :</strong> Low level of noradrenaline is not the cause of depression in human.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are correct",
       "Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect"),
  ["C"], p("Low level of noradrenaline causes depression", "(NCERT Part-II, XII class)"))

q(44, "Structure of Atom",
  p(r"It is observed that characteristic X-ray spectra of elements show regularity. When frequency to the power \"n\" i.e. \(\nu^n\) of X-rays emitted is plotted against atomic number \"Z\", following graph is obtained.",
    img(44, 6, (170, 540, 380, 725), "graph of nu^n (vertical axis) against Z (horizontal axis): a straight line rising to the right that does not pass through the origin"),
    'The value of "n" is'),
  opts("2", "3", "1", r"\(\frac{1}{2}\)"),
  ["D"], p(r"\(\nu^n \propto Z\)", r"\(\sqrt{\nu} = a(Z - b)\)", r"\(\therefore n = \frac{1}{2}\)"))

q(45, "The p-Block Elements",
  p(r"Which of the Phosphorus oxoacid can create silver mirror from \(\mathrm{AgNO_3}\) solution?"),
  opts(r"\(\mathrm{H_4P_2O_7}\)", r"\(\mathrm{(HPO_3)_n}\)", r"\(\mathrm{H_4P_2O_6}\)", r"\(\mathrm{H_4P_2O_5}\)"),
  ["D"], p(r"The acids which contain P-H bond have strong reducing properties. Thus, \(\mathrm{H_4P_2O_5}\) acid acts as good reducing agent as it contains P-H bonds and reduces \(\mathrm{AgNO_3}\) to Ag.", img(45, 6, (170, 1200, 1100, 1370), "structures of pyrophosphoric acid H4P2O7, polymetaphosphoric acid (HPO3)n, H4P2O6 (two P joined directly, each with =O and two OH) and H4P2O5 (HO-P(=O)(H)-O-P(=O)(H)-OH, each phosphorus carrying one P-H bond)")))

at(7)

q(46, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Increasing order of stability of the resonance structures is:",
    img(46, 7, (170, 150, 960, 290), "four resonance structures of an aminodienal OHC-CH=CH-CH=CH-NH2: A has a positive charge on the carbon next to CHO and a negative charge on the carbon next to NH2; B has a negative charge on the carbon next to CHO and a positive charge on the carbon next to NH2; C has a positive charge on the carbonyl oxygen (H-C=O+) and a negative charge on the carbon next to NH2; D has a negative charge on the carbon next to CHO and a positive charge on nitrogen (=NH2+)"),
    "Choose the correct answer from the options given below:"),
  opts("D, C, A, B", "C, D, B, A", "D, C, B, A", "C, D, A, B"),
  ["A", "B", "C", "D"], None,
  status="BONUS",
  key="Bonus on review (NTA's answer as quoted by Resonance: option 4; Resonance: none correct)",
  note="No option is correct: C (positive charge on a sextet oxygen) is least stable, then A (charges on the wrong ends), then B, and D (all octets complete, charges on N and next to CHO) is most stable, i.e. C < A < B < D, which none of the options gives.")

q(47, "Hydrocarbons",
  p("In the following given reaction 'A' is",
    img(47, 7, (165, 490, 530, 618), "isopropenylcyclobutane (cyclobutyl-C(CH3)=CH2) plus HBr gives A, the major product")),
  opts(img(47, 7, (190, 615, 360, 725), "1-bromo-1,2-dimethylcyclopentane"),
       img(47, 7, (410, 615, 530, 725), "2-methylbromocyclohexane (bromine and methyl on adjacent carbons)"),
       img(47, 7, (620, 615, 790, 725), "1-bromo-2,2-dimethylcyclopentane"),
       img(47, 7, (840, 615, 960, 725), "1-bromo-1-methylcyclohexane")),
  ["A"], p(img(47, 7, (165, 785, 700, 1000), "mechanism: protonation of the alkene gives a cyclobutylmethyl-type tertiary carbocation; ring expansion gives a cyclopentyl carbocation bearing two methyl groups; methyl shift gives a tertiary 2-methylcyclopentyl cation; bromide attack gives 1-bromo-1,2-dimethylcyclopentane")))

q(48, "Coordination Compounds",
  p(r"The primary and secondary valencies of cobalt respectively in \(\mathrm{[Co(NH_3)_5Cl]Cl_2}\) are:"),
  opts("3 and 5", "2 and 6", "2 and 8", "3 and 6"),
  ["D"], p("Primary valency = Oxidation number of central metal.", "Secondary valency = Co-ordination number of central metal", r"In \(\mathrm{[Co(NH_3)_5Cl]Cl_2}\): Primary valency = 3, Secondary valency = 6"))

at(8)

q(49, "Surface Chemistry",
  p("<strong>Statement I:</strong> For colloidal particles, the values of colligative properties are of small order as compared to values shown by true solutions at same concentration.",
    "<strong>Statement II:</strong> For colloidal particles, the potential difference between the fixed layer and the diffused layer of same charges is called the electrokinetic potential or zeta potential.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["C"], p("<strong>Statement I :</strong> For colloidal particles, the values of colligative properties are small order as compared to values shown by true solutions at same concentration.", "<strong>Statement II :</strong> The potential difference between the fixed layer and diffused layer of opposite charge is called electro kinetics potential or zeta potential."))

q(50, "Alcohols, Phenols and Ethers",
  p("'A' and 'B' formed in the following set of reactions are:",
    img(50, 8, (170, 605, 780, 730), "3-(hydroxymethyl)phenol heated with HBr gives A; 3-methoxyphenol heated with HBr gives B")),
  opts(img(50, 8, (195, 755, 520, 880), "A = 3-(bromomethyl)phenol, B = 3-bromophenol"),
       img(50, 8, (195, 905, 520, 1030), "A = 3-(bromomethyl)phenol, B = 3-bromoanisole"),
       img(50, 8, (195, 1055, 520, 1180), "A = 3-bromobenzyl alcohol, B = 1,3-dibromobenzene"),
       img(50, 8, (195, 1205, 520, 1330), "A = 3-bromobenzyl bromide (Br on ring and CH2Br), B = resorcinol (1,3-dihydroxybenzene)")),
  ["D"], p(img(50, 9, (170, 120, 780, 455), "mechanisms: 3-(hydroxymethyl)phenol with HBr, protonation of the alcohol then SN2 by bromide gives A, 3-(bromomethyl)phenol; 3-methoxyphenol with HBr, protonation of the ether oxygen then SN2 attack of bromide on the methyl group gives B, resorcinol (1,3-dihydroxybenzene), plus MeBr")))

at(9)

q(51, "Some Basic Concepts of Chemistry",
  p("Uracil is a base present in RNA with the following structure. % of N in uracil is",
    img(51, 9, (235, 525, 355, 690), "uracil: six-membered ring with two ring nitrogens, one C=O between the nitrogens, another C=O adjacent to one N-H, and a C=C"),
    r"Given: Molar mass N = 14 g mol<sup>−1</sup>, O = 16 g mol<sup>−1</sup>, C = 12 g mol<sup>−1</sup>, H = 1 g mol<sup>−1</sup>"),
  [], {"value": 25, "tolerance": 0}, p(r"Uracil is \(\mathrm{C_4H_4O_2N_2}\)", r"\(\frac{2 \times 14}{4 \times 14 + 4 \times 1 + 2 \times 16 + 2 \times 14} \times 100 = 25\%\)"))

q(52, "Structure of Atom",
  p("Wavelength of the first line of the Paschen series of hydrogen atom is 720 nm, then the wavelength of the second line of this series is ______ nm. (Nearest integer)"),
  [], {"value": 492, "tolerance": 0}, p(r"\(\frac{1}{\lambda} = R_H \times \left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right] \times (Z)^2\)", "For 1st line of Paschen series : n<sub>1</sub> = 3; n<sub>2</sub> = 4", r"\(\frac{1}{720} = \frac{1}{\lambda_1} = R_H \times (Z)^2 \times \left[\frac{1}{3^2} - \frac{1}{4^2}\right]\) ....(1)", r"\(\frac{1}{720} = \frac{5}{9 \times 16} \times R_H \times (Z)^2\)", "For IInd line of Paschen series : n<sub>1</sub> = 3; n<sub>2</sub> = 5", r"\(\frac{1}{\lambda_2} = R_H \times (Z)^2 \times \left[\frac{1}{3^2} - \frac{1}{5^2}\right]\) ....(2)", "Dividing (1) by (2)", r"\(\frac{\lambda_2}{720} = \frac{7}{9 \times 16} \times \frac{9 \times 25}{16}\)", r"\(\lambda_2 = 492\) nm"))

at(10)

q(53, "Electrochemistry",
  p(r"At 298 K, a 1 litre solution containing 10 mmol of \(\mathrm{Cr_2O_7^{2-}}\) and 100 mmol of \(\mathrm{Cr^{3+}}\) shows a pH of 3.0.",
    r"Given: \(\mathrm{Cr_2O_7^{2-} \rightarrow Cr^{3+}}\); \(E^{\circ} = 1.33\) V and \(\frac{2.303RT}{F} = 0.059\) V",
    r"The potential for the half cell reaction is \(x \times 10^{-3}\) V. The value of x is"),
  [], {"value": 917, "tolerance": 0}, None)

q(54, "Equilibrium",
  p(r"The dissociation constant of acetic acid is \(x \times 10^{-5}\). When 25 mL of 0.2 M \(\mathrm{CH_3COONa}\) solution is mixed with 25 mL of 0.02 M \(\mathrm{CH_3COOH}\) solution, the pH of the resultant solution is found to be equal to 5. The value of x is"),
  [], {"value": 10, "tolerance": 0}, None)

q(55, "Thermodynamics",
  p("For independent processes at 300 K",
    '<table border="1"><tr><th>Process</th><th>ΔH / kJ mol<sup>−1</sup></th><th>ΔS / J mol<sup>−1</sup></th></tr>'
    "<tr><td>A</td><td>−25</td><td>−80</td></tr><tr><td>B</td><td>−22</td><td>40</td></tr>"
    "<tr><td>C</td><td>25</td><td>−50</td></tr><tr><td>D</td><td>22</td><td>20</td></tr></table>",
    "The number of non-spontaneous processes from the following is"),
  [], {"value": 2, "tolerance": 0}, p('<table border="1"><tr><th>Process</th><th>sign of ΔG</th><th>Spontaneity of process</th></tr>'
    '<tr><td>A</td><td>(−) ve</td><td>Spontaneous</td></tr><tr><td>B</td><td>(−)</td><td>Spontaneous</td></tr>'
    '<tr><td>C</td><td>(+)</td><td>Non spontaneous</td></tr><tr><td>D</td><td>(+)</td><td>non spontaneous</td></tr></table>'),
  note="The source prints the ΔS column heading as J mol^-1 (J K^-1 mol^-1 is meant).")

at(11)

q(56, "Haloalkanes and Haloarenes",
  p("Number of moles of AgCl formed in the following reaction is",
    img(56, 11, (170, 150, 900, 300), "a benzene ring bearing a ClCH=CH- (vinyl chloride) group, a Cl atom, and a CHCl-CH2-C(CH3)2Cl side chain, treated with AgNO3 to give (A) + X AgCl")),
  [], {"value": 2, "tolerance": 0}, p(img(56, 11, (170, 365, 960, 520), "the benzylic and tertiary chlorides of the side chain are replaced by OH (SN1 with AgNO3) giving a diol and 2 AgCl; the vinylic and aryl chlorines are unchanged")))

q(57, "Coordination Compounds",
  p(r"The d-electronic configuration of \(\mathrm{[CoCl_4]^{2-}}\) in tetrahedral crystal field is \(e^m t_2^n\). Sum of \"m\" and \"number of unpaired electrons\" is______"),
  [], {"value": 7, "tolerance": 0}, None)

q(58, "Some Basic Concepts of Chemistry",
  p("5 g of NaOH was dissolved in deionized water to prepare a 450 mL stock solution. What volume (in mL) of this solution would be required to prepare 500 mL of 0.1 M solution?",
    r"Given: Molar Mass of Na, O and H is 23, 16 and 1 g mol<sup>−1</sup> respectively"),
  [], {"value": 180, "tolerance": 0}, p(r"\((\text{Molarity})_i = \left\{\frac{5 \times 1000}{40 \times 450}\right\}\)", "By dilution law", r"\(M_i V_i = M_f V_f\)", r"\(\Rightarrow \left\{\frac{5 \times 1000}{40 \times 450}\right\} \times V = 0.1 \times 500\)", r"\(V = \frac{50 \times 40 \times 450}{5 \times 1000} = 5 \times 4 \times 9 = 180\) mL"))

q(59, "Chemical Kinetics",
  p("The number of correct statement/s from the following is ______",
    "A. Larger the activation energy, smaller is the value of the rate constant.",
    "B. The higher is the activation energy, higher is the value of the temperature coefficient.",
    "C. At lower temperatures, increase in temperature causes more change in the value of k than at higher temperature",
    r"D. A plot of \(\ln k\) vs \(\frac{1}{T}\) is a straight line with slope equal to \(-\frac{E_a}{R}\)"),
  [], {"value": 3, "tolerance": 0}, p("A. Larger the activation energy, smaller is the value of the rate constant ⇒ true statement", "B. The higher is the activation energy, higher is the value of the temperature coefficient ⇒ true statement", r"D. \(\ln k = \ln A - \left(\frac{E_a}{R}\right)\frac{1}{T}\); Slope \(= -\frac{E_a}{R}\)"))

at(12)

q(60, "The Solid State",
  p(r"When \(\mathrm{Fe_{0.93}O}\) is heated in presence of oxygen, it converts to \(\mathrm{Fe_2O_3}\). The number of correct statement/s from the following is ______",
    r"A. The equivalent weight of \(\mathrm{Fe_{0.93}O}\) is \(\frac{\text{Molecular weight}}{0.79}\)",
    r"B. The number of moles of \(\mathrm{Fe^{2+}}\) and \(\mathrm{Fe^{3+}}\) in 1 mole of \(\mathrm{Fe_{0.93}O}\) is 0.79 and 0.14 respectively",
    r"C. \(\mathrm{Fe_{0.93}O}\) is metal deficient with lattice comprising of cubic closed packed arrangement of \(\mathrm{O^{2-}}\) ions",
    r"D. The % composition of \(\mathrm{Fe^{2+}}\) and \(\mathrm{Fe^{3+}}\) in \(\mathrm{Fe_{0.93}O}\) is 85% and 15% respectively"),
  [], {"value": 4, "tolerance": 0}, p(r"1 mole \(\mathrm{Fe_{0.93}O}\) contain 0.79 mole \(\mathrm{Fe^{2+}}\) and 0.14 mole \(\mathrm{Fe^{3+}}\)", r"% of \(\mathrm{Fe^{3+}}\) = 15% &amp; % of \(\mathrm{Fe^{2+}}\) = 85%", r"Equivalent weight of \(\mathrm{Fe_{0.93}O}\) = \(\frac{\text{Molecular weight}}{0.79}\)"))

paper.save()
