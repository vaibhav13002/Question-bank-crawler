"""5 Apr 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-05-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(31, "Some Basic Concepts of Chemistry",
  p("The incorrect postulates of the Dalton's atomic theory are :",
    "(A) Atoms of different elements differ in mass.",
    "(B) Matter consists of divisible atoms.",
    "(C) Compounds are formed when atoms of different element combine in a fixed ratio.",
    "(D) All the atoms of given element have different properties including mass.",
    "(E) Chemical reactions involve reorganisation of atoms.",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(B), (D), (E) only", "(A), (B), (D) only", "(C), (D), (E) only", "(B), (D) only"),
  ["D"],
  p("B, D"))

q(32, "Equilibrium",
  p("The following reaction occurs in the Blast furnace where iron ore is reduced to iron metal",
    r"\(\mathrm{Fe_2O_{3(s)} + 3CO_{(g)} \rightleftharpoons Fe_{(l)} + 3CO_{2(g)}}\)",
    "Using the Le-chatelier's principle, predict which one of the following will not disturb the equilibrium."),
  opts(r"Addition of \(\mathrm{Fe_2O_3}\)", r"Addition of \(\mathrm{CO_2}\)", "Removal of CO", r"Removal of \(\mathrm{CO_2}\)"),
  ["A"],
  p("When solid added no effect on equilibrium."))

q(33, "Haloalkanes and Haloarenes",
  p("Identify compound (Z) in the following reaction sequence.",
    img(33, 12, (190, 815, 630, 937), "chlorobenzene treated with NaOH at 623 K and 300 atm gives X; X treated with HCl gives Y; Y treated with conc. HNO3 gives Z")),
  opts(img(33, 12, (225, 950, 350, 1065), "2-nitrophenol: benzene ring with OH and an adjacent NO2"),
       img(33, 12, (470, 940, 595, 1092), "2,4-dinitrophenol: benzene ring with OH at the top, an NO2 at the adjacent upper-right position and an NO2 at the bottom (para) position"),
       img(33, 12, (735, 930, 910, 1075), "2,4,6-trinitrophenol (picric acid): benzene ring with OH at the top and NO2 groups at both ortho positions and the para position"),
       img(33, 12, (965, 930, 1045, 1090), "4-nitrophenol: benzene ring with OH at the top and NO2 at the bottom")),
  ["C"],
  p(img(33, 12, (180, 1195, 960, 1365), "chlorobenzene + NaOH at 623 K and 300 atm gives sodium phenoxide (X); HCl gives phenol (Y); conc. HNO3 gives 2,4,6-trinitrophenol (Z)")))

at(13)

q(34, "Thermodynamics",
  p("Given below are two statements : One is labeled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>",
    r"<strong>Assertion (A) :</strong> Enthalpy of neutralisation of strong monobasic acid with strong monoacidic base is always \(-57\) kJ \(\mathrm{mol^{-1}}\)",
    r"<strong>Reason (R) :</strong> Enthalpy of neutralisation is the amount of heat liberated when one mole of \(\mathrm{H^+}\) ions furnished by acid combine with one mole of \(\mathrm{^-OH}\) ions furnished by base to form one mole of water.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("(A) is true but (R) is false", "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is false but (R) is true", "Both (A) and (R) are true but (R) is not the correct explanation of (A)"),
  ["B"],
  p(r"Enthalpy of neutralization of SA & SB is always \(-57\) kJ / mol because strong monoacid gives one mole of \(\mathrm{H^+}\) and strong mono base gives one mole of \(\mathrm{OH^-}\) which form one mole of water."))

q(35, "Classification of Elements and Periodicity in Properties",
  p(r"The statement (s) that are correct about the species \(\mathrm{O^{2-}}\), \(\mathrm{F^-}\), \(\mathrm{Na^+}\) and \(\mathrm{Mg^{2+}}\).",
    "(A) All are isoelectronic",
    "(B) All have the same nuclear charge",
    r"(C) \(\mathrm{O^{2-}}\) has the largest ionic radii",
    r"(D) \(\mathrm{Mg^{2+}}\) has the smallest ionic radii",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(B), (C) and (D) only", "(A), (B), (C) and (D)", "(C) and (D) only", "(A), (C) and (D) only"),
  ["D"],
  p("<table><tr><td></td><td>\\(\\mathrm{O^{-2}}\\)</td><td>\\(\\mathrm{F^-}\\)</td><td>\\(\\mathrm{Na^+}\\)</td><td>\\(\\mathrm{Mg^{+2}}\\)</td></tr>"
    "<tr><td>(No. of e<sup>-</sup>)</td><td>10</td><td>10</td><td>10</td><td>10</td></tr></table>",
    r"(Ionic radius) \(\mathrm{O^{-2} \gt F^- \gt Na^+ \gt Mg^{+2}}\)",
    r"Zeff \(\mathrm{O^{-2} \lt F^- \lt Na^+ \lt Mg^{+2}}\)"))

q(36, "Alcohols, Phenols and Ethers",
  p("For the compounds :",
    img(36, 13, (180, 995, 500, 1185), "four compounds: (A) H3C-CH2-O-CH2-CH2-CH3 (an ether); (B) H3C-CH2-CH2-CH2-CH3 (pentane); (C) CH3-CH2-C(=O)-CH2-CH3 (pentan-3-one); (D) H3C-CH(OH)-CH2-CH2-CH3 (pentan-2-ol)"),
    "The increasing order of boiling point is :",
    "Choose the correct answer from the options given below :"),
  opts(r"(A) \(\lt\) (B) \(\lt\) (C) \(\lt\) (D)", r"(B) \(\lt\) (A) \(\lt\) (C) \(\lt\) (D)",
       r"(D) \(\lt\) (C) \(\lt\) (A) \(\lt\) (B)", r"(B) \(\lt\) (A) \(\lt\) (D) \(\lt\) (C)"),
  ["B"],
  p("Compounds having same number of carbon atoms follow the boiling point order as:",
    r"(Boiling point)<sub>Hydrogen bonding</sub> \(\gt\) (Boiling point)<sub>high polarity</sub> \(\gt\) (Boiling point)<sub>low polarity</sub> \(\gt\) (Boiling point)<sub>non polar</sub>"))

at(14)

q(37, "The p-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> In group 13, the stability of +1 oxidation state increases down the group.",
    "<strong>Statement II:</strong> The atomic size of gallium is greater than that of aluminium.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect", "Statement I is correct but Statement II is incorrect"),
  ["D"],
  p(r"<strong>Statement I :</strong> Number of d & f electrons, increases down the group and due to poor shielding of d & f \(\mathrm{e^-}\), stability of lower oxidation states increases down the group",
    "<strong>Statement II :</strong> The atomic size of aluminium is greater than that of gallium."))

q(38, "Chemical Bonding and Molecular Structure",
  p(r"Number of \(\sigma\) and \(\pi\) bonds present in ethylene molecule is respectively :"),
  opts("3 and 1", "5 and 2", "4 and 1", "5 and 1"),
  ["D"],
  p("ethylene is",
    img(38, 14, (285, 540, 405, 605), "ethylene H2C=CH2 with each C-H bond labelled sigma, the C-C double bond labelled with one sigma and one pi bond"),
    r", it has 5\(\sigma\) bonds and 1\(\pi\) bond."))

q(39, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify 'A' in the following reaction :",
    img(39, 14, (190, 670, 580, 785), "butan-2-one (CH3-C(=O)-CH2-CH3, skeletal) treated with (i) N2H4 and (ii) ethylene glycol / KOH gives A")),
  opts(img(39, 14, (212, 790, 420, 875), "butan-2-ol in skeletal form: CH3 and CH3 ends with an OH on the second carbon"),
       img(39, 14, (730, 785, 940, 840), "butane in skeletal form with CH3 at both ends"),
       img(39, 14, (225, 880, 420, 1010), "the hydrazone of butan-2-one: C(CH3)(C2H5)=N-NH2"),
       img(39, 14, (725, 880, 925, 1010), "the hydrazone of propanone: C(CH3)(CH3)=N-NH2")),
  ["B"],
  p(img(39, 14, (190, 1055, 630, 1235), "butan-2-one with (i) N2H4 and (ii) ethylene glycol/KOH gives butane (Wolff-Kishner reduction)")))

q(40, "Electrochemistry",
  p("The reaction at cathode in the cells commonly used in clocks involves."),
  opts("reduction of Mn from +4 to +3", "oxidation of Mn from +3 to +4", "reduction of Mn from +7 to +2", "oxidation of Mn from +2 to +7"),
  ["A"],
  p("In the cathode reaction manganese (Mn) is reduced from the +4 oxidation state to the +3 state."))

at(15)

q(41, "Coordination Compounds",
  p("Which one of the following complexes will exhibit the least paramagnetic behaviour ?",
    "[Atomic number, Cr = 24, Mn = 25, Fe = 26, Co = 27]"),
  opts(r"\(\mathrm{[Co(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Mn(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\)"),
  ["A"],
  p("<table><tr><th></th><th>Number of unpaired \\(\\mathrm{e^-}\\)</th><th>\\(\\mu = \\sqrt{n(n+2)}\\) B.M.</th></tr>"
    "<tr><td>\\(\\mathrm{[Co(H_2O)_6]^{2+}}\\)</td><td>3</td><td>3.87</td></tr>"
    "<tr><td>\\(\\mathrm{[Fe(H_2O)_6]^{2+}}\\)</td><td>4</td><td>4.89</td></tr>"
    "<tr><td>\\(\\mathrm{[Mn(H_2O)_6]^{2+}}\\)</td><td>5</td><td>5.92</td></tr>"
    "<tr><td>\\(\\mathrm{[Cr(H_2O)_6]^{2+}}\\)</td><td>4</td><td>4.89</td></tr></table>",
    r"Least paramagnetic behaviour = \(\mathrm{[Co(H_2O)_6]^{2+}}\)"))

q(42, "Hydrocarbons",
  p("Given below are two statements : one is labeled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> Cis form of alkene is found to be more polar than the trans form",
    "<strong>Reason (R):</strong> Dipole moment of trans isomer of 2-butene is zero.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both (A) and (R) are true but (R) is NOT the correct explanation of (A)", "(A) is true but (R) is false",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is false but (R) is true"),
  ["C"],
  p("Dipole moment is a vector quantity and for compound net dipole moment is the vector sum of all dipoles hence dipole moment of cis form is greater than trans form.",
    img(42, 15, (190, 842, 580, 955), "cis-2-butene (both CH3 groups on the same side, net dipole moment greater than 0) has a larger dipole moment than trans-2-butene (CH3 groups on opposite sides, dipole moment 0)")))

q(43, "Hydrocarbons",
  p("Given below are two statements :",
    "<strong>Statement I</strong>: Nitration of benzene involves the following step –",
    img(43, 15, (440, 1040, 740, 1115), "protonated nitric acid H-O(+)(H)-NO2 (oxygen with two H and a lone pair, carrying a positive charge) in equilibrium with H2O and NO2+"),
    "<strong>Statement II</strong>: Use of Lewis base promotes the electrophilic substitution of benzene.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect", "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are correct", "Statement I is incorrect but Statement II is correct"),
  ["B"],
  p(r"In nitration of benzene concentrated \(\mathrm{H_2SO_4}\) and \(\mathrm{HNO_3}\) is used as reagent which generates electrophile \(\mathrm{NO_2^+}\) in following steps:",
    img(43, 16, (180, 115, 610, 305), "H2SO4 + HNO3 in equilibrium with HSO4(-) and protonated nitric acid H-O(+)(H)-NO2, which in turn is in equilibrium with HSO4(-) + H2O + NO2(+)"),
    "Lewis acids can promote the formation of electrophiles not Lewis base"))

at(16)

q(44, "Coordination Compounds",
  p("The correct order of ligands arranged in increasing field strength."),
  opts(r"\(\mathrm{Cl^- \lt {}^-OH \lt Br^- \lt CN^-}\)", r"\(\mathrm{F^- \lt Br^- \lt I^- \lt NH_3}\)",
       r"\(\mathrm{Br^- \lt F^- \lt H_2O \lt NH_3}\)", r"\(\mathrm{H_2O \lt {}^-OH \lt CN^- \lt NH_3}\)"),
  ["C"],
  p(r"Experimental order \(\mathrm{Br^- \lt F^- \lt H_2O \lt NH_3}\)"))

q(45, "Biomolecules",
  p("Which of the following gives a positive test with ninhydrin ?"),
  opts("Cellulose", "Starch", "Polyvinyl chloride", "Egg albumin"),
  ["D"],
  p("Ninhydrin test is a test of amino acids. Egg albumin contains protein which is a natural polymer of amino acids which will show positive ninhydrin test"))

q(46, "The d- and f-Block Elements",
  p("The metal that shows highest and maximum number of oxidation state is:"),
  opts("Fe", "Mn", "Ti", "Co"),
  ["B"],
  p(r"Mn shows highest oxidation state \(\mathrm{(Mn^{+7})}\) in 3d series metals."))

q(47, "Some Basic Concepts of Chemistry",
  p("A organic compound has 42.1% carbon, 6.4 % hydrogen and remainder is oxygen. If its molecular weight is 342, then its molecular formula is :"),
  opts(r"\(\mathrm{C_{11}H_{18}O_{12}}\)", r"\(\mathrm{C_{12}H_{20}O_{12}}\)", r"\(\mathrm{C_{14}H_{20}O_{10}}\)", r"\(\mathrm{C_{12}H_{22}O_{11}}\)"),
  ["D"],
  p(r"Only \(\mathrm{C_{12}H_{22}O_{11}}\) has 42.1% carbon, 6.4% hydrogen & 51.5 percent oxygen."))

q(48, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> Bromination of phenol in solvent with low polarity such as \(\mathrm{CHCl_3}\) or \(\mathrm{CS_2}\) requires Lewis acid catalyst.",
    r"<strong>Statement II :</strong> The lewis acid catalyst polarises the bromine to generate \(\mathrm{Br^+}\).",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Statement I is true but Statement II is false.", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false.", "Statement I is false but Statement II is true."),
  ["D"],
  p("Phenol is a highly activated compound which can undergo bromination directly with Bromine without any lewis acid."))

at(17)

q(49, "Electrochemistry",
  p(r"Molar ionic conductivities of divalent cation and anion are 57 S \(\mathrm{cm^2\ mol^{-1}}\) and 73 S \(\mathrm{cm^2\ mol^{-1}}\) respectively. The molar conductivity of solution of an electrolyte with the above cation and anion will be :"),
  opts(r"65 S \(\mathrm{cm^2\ mol^{-1}}\)", r"130 S \(\mathrm{cm^2\ mol^{-1}}\)", r"187 S \(\mathrm{cm^2\ mol^{-1}}\)", r"260 S \(\mathrm{cm^2\ mol^{-1}}\)"),
  ["B"],
  p(r"\(\Lambda_C^{+2} = 57\) S \(\mathrm{cm^2\ mol^{-1}}\)",
    r"\(\Lambda_A^{-2} = 73\) S \(\mathrm{cm^2\ mol^{-1}}\)",
    r"\(\Lambda_{\text{Solution}} = \lambda_C^{+2} + \Lambda_A^{-2}\)",
    "= 57 + 73 = 130"))

q(50, "The p-Block Elements",
  p("The number of neutrons present in the more abundant isotope of boron is 'x'. Amorphous boron upon heating with air forms a product, in which the oxidation state of boron is 'y'. The value of x + y is …"),
  opts("4", "6", "3", "9"),
  ["D"],
  p(r"More abundant isotope = \(\mathrm{B^{11}}\)",
    "[Number of neutrons = 6]",
    "x = 6",
    r"\(\mathrm{B + O_2 \rightarrow B_2O_3}\)",
    r"Oxidation state of B in \(\mathrm{B_2O_3}\) = + 3",
    "SO, y = 3",
    "Hence x + y = 9"))

q(51, "Structure of Atom",
  p(r"The value of Rydberg constant (RH) is \(2.18 \times 10^{-18}\) J. The velocity of electron having mass \(9.1 \times 10^{-31}\) kg in Bohr's first orbit of hydrogen atom = ……… \(\times 10^5\) \(\mathrm{ms^{-1}}\) (nearest integer)"),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(V = 2.18 \times 10^6 \times \frac{Z}{n}\)",
    r"\(= 21.8 \times 10^5 \times \frac{1}{1} \approx 22 \times 10^5\) (nearest)"))

q(52, "Practical Chemistry",
  p(img(52, 17, (210, 1020, 290, 1170), "a burner flame with two marked points: A near the top (outer zone) and B just below it (inner zone), with two small circles in the flame"),
    r"In a borax bead test under hot condition, a metal salt (one from the given) is heated at point B of the flame, resulted in green colour salt bead. The spin-only magnetic moment value of the salt is …………. BM (Nearest integer) [Given atomic number of Cu = 29, Ni = 28, Mn = 25, Fe = 26]"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{Fe^{+3}}\) will give green coloured bead when heated at point B.",
    r"Number of unpaired \(\mathrm{e^-}\) in \(\mathrm{Fe^{+3}} = 5\)",
    r"\(\mu = 5.92\)",
    "Nearest integer = 6"))

at(18)

q(53, "Thermodynamics",
  p(r"The heat of combustion of solid benzoic acid at constant volume is \(-321.30\) kJ at 27°C. The heat of combustion at constant pressure is \((-321.30 - xR)\) kJ, the value of x is ……………."),
  [],
  {"value": 0.15, "tolerance": 0},
  p(r"\(\mathrm{C_6H_5COOH(S) + \frac{15}{2}O_2(g) \rightarrow 7CO_2(g) + 3H_2O(\ell)}\)",
    r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(= -321.30 - \frac{1}{2}\frac{R}{1000} \times 300\)",
    r"\(= (-321.30 - 0.15R)\) kJ"))

q(54, "Alcohols, Phenols and Ethers",
  p("Consider the given chemical reaction sequence :",
    img(54, 18, (200, 420, 660, 535), "phenol treated with conc. H2SO4 gives Product A; Product A treated with conc. HNO3 gives Product B"),
    "Total sum of oxygen atoms in Product A and Product B are …………."),
  [],
  {"value": 14, "tolerance": 0},
  p("phenol first react with concentrated sulphuric acid which converts it to phenol-2,4-disulphonic acid and then with concentrated nitric acid to get 2, 4, 6 trinitrophenol."))

q(55, "The d- and f-Block Elements",
  p(r"The spin only magnetic moment value of the ion among \(\mathrm{Ti^{2+}}\), \(\mathrm{V^{2+}}\), \(\mathrm{Co^{3+}}\) and \(\mathrm{Cr^{2+}}\), that acts as strong oxidising agent in aqueous solution is ……….. BM (Near integer).",
    "(Given atomic numbers : Ti : 22, V : 23, Cr : 24, Co : 27)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Strong oxidising agent = \(\mathrm{Co^{+3}}\)",
    r"No. of unpaired \(\mathrm{e^-}\) in \(\mathrm{Co^{+3}[3d^6]} = 4\)",
    r"Hence \(\mu = \sqrt{n(n+2)} = \sqrt{24}\) BM",
    "Nearest integer = 5"))

q(56, "Chemical Kinetics",
  p(r"During Kinetic study of reaction \(\mathrm{2A + B \rightarrow C + D}\), the following results were obtained",
    "<table><tr><th></th><th>A[M]</th><th>B[M]</th><th>Initial rate of formation of D</th></tr>"
    "<tr><td>I</td><td>0.1</td><td>0.1</td><td>\\(6.0 \\times 10^{-3}\\)</td></tr>"
    "<tr><td>II</td><td>0.3</td><td>0.2</td><td>\\(7.2 \\times 10^{-2}\\)</td></tr>"
    "<tr><td>III</td><td>0.3</td><td>0.4</td><td>\\(2.88 \\times 10^{-1}\\)</td></tr>"
    "<tr><td>IV</td><td>0.4</td><td>0.1</td><td>\\(2.40 \\times 10^{-2}\\)</td></tr></table>",
    "Based on above data, overall order of the reaction is ………."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(r = K[A]^x[B]^y\)",
    r"(I) \(6 \times 10^{-3} = K[0.1]^x[0.1]^y\)",
    r"(IV) \(2.4 \times 10^{-2} = k[0.4]^x[0.1]^y\)",
    "(IV)/(I)",
    r"\(4 = (4)^x\)",
    "x = 1",
    r"\(r = K[A]^x[B]^y\)",
    r"(III) \(2.88 \times 10^{-1} = K[0.3]^x[0.4]^y\)",
    r"(II) \(7.2 \times 10^{-2} = K[0.3]^x[0.2]^y\)",
    "(III)/(II)",
    r"\(4 = 2^y\)",
    "y = 2",
    "Overall order = x + y = 1 + 2 = 3"))

at(19)

q(57, "Solutions",
  p(r"An artificial cell is made by encapsulating 0.2 M glucose solution within a semipermeable memberane. The osmotic pressure developed when the artifical celll is placed within a 0.05 M solution of NaCl at 300 K is _______ \(\times 10^{-1}\) bar (Nearest Integer)",
    r"[Given : R = 0.083 L bar \(\mathrm{mol^{-1}\ K^{-1}}\)]",
    "Assume complete dissociation of NaCl"),
  [],
  {"value": 25, "tolerance": 0},
  p("0.2 M glucose inside a membrane, surrounded by 0.05 M NaCl solution.",
    r"\(\mathrm{NaCl \longrightarrow Na^+ + Cl^-}\)",
    r"0.05 M, 0.05M, 0.05M",
    r"Total \(C_1 = 0.05 + 0.05 = 0.1\) M (NaCl)",
    r"\(C_2 = 0.2\) M (glucose)",
    r"\(\pi = (C_2 - C_1)RT\)",
    r"\(= (0.2 - 0.1) \times 0.083 \times 300\)",
    "= 2.49 bar",
    r"\(= 24.9 \times 10^{-1}\) bar"))

q(58, "Amines",
  p("The number of halobenzenes from the following that can be prepared by Sandmeyer's reaction is …..",
    img(58, 19, (200, 890, 670, 1045), "five halobenzenes labelled I to V: I fluorobenzene (F), II chlorobenzene (Cl), III bromobenzene (Br), IV iodobenzene (I), V astatobenzene (At)")),
  [],
  {"value": 2, "tolerance": 0},
  p("In Sandmayer reaction only bromobenzene & chlorobenzene are prepared"))

q(59, "Chemical Bonding and Molecular Structure",
  p(r"In the lewis dot structure for \(\mathrm{NO_2^-}\), total number of valence electrons around nitrogen is …….."),
  [],
  {"value": 8, "tolerance": 0},
  p(img(59, 19, (190, 1225, 340, 1365), "Lewis structure of NO2-: nitrogen with a lone pair on top, a double bond to one oxygen and a single bond to an oxygen carrying a negative charge"),
    r"Number of valence \(\mathrm{e^-}\) around N-atom = 8"))

at(20)

q(60, "Amines",
  p(r"9.3 g of pure aniline is treated with bromine water at room temperature to give a white precipitate of the product 'P'. the mass of product 'P' obtained is 26.4 g. The percentage yield is ………. %."),
  [],
  {"value": 80, "tolerance": 0},
  p(img(60, 20, (185, 220, 580, 415), "aniline treated with Br2 + H2O gives 2,4,6-tribromoaniline (white ppt)"),
    "93 g of aniline produces 330 g of 2, 4, 6-tribromoaniline. Hence 9.3 g of aniline should produce 33g of 2, 4, 6-tribromoaniline. Hence percentage yield",
    r"\(\frac{26.4 \times 100}{33} = 80\ \%\)"))

paper.save()
