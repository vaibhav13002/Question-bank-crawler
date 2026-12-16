"""NEET (UG) 2021, code N2, Chemistry (Q51 - Q100 as printed, Section A and Section B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-cn2-che")
q, img, at = paper.q, paper.img, paper.at

at(31)

q(51, "Solutions",
  p(r"The following solutions were prepared by dissolving 10 g of glucose (\(\mathrm{C_6H_{12}O_6}\)) in 250 ml of water (P<sub>1</sub>), 10 g of urea (\(\mathrm{CH_4N_2O}\)) in 250 ml of water (P<sub>2</sub>) and 10 g of sucrose (\(\mathrm{C_{12}H_{22}O_{11}}\)) in 250 ml of water (P<sub>3</sub>). The right option for the decreasing order of osmotic pressure of these solutions is :"),
  opts("P<sub>1</sub> > P<sub>2</sub> > P<sub>3</sub>", "P<sub>2</sub> > P<sub>3</sub> > P<sub>1</sub>", "P<sub>3</sub> > P<sub>1</sub> > P<sub>2</sub>", "P<sub>2</sub> > P<sub>1</sub> > P<sub>3</sub>"),
  ["D"],
  p(r"\(\pi = iCRT\)",
    "C = Concentration of solution",
    "i = 1 for all non-electrolyte solute",
    r"molar mass of solute \(\downarrow \Rightarrow\) Concentration \(\uparrow \Rightarrow\) Osmotic pressure \(\uparrow\)",
    r"Osmotic pressure \(\propto \frac{1}{\text{Molar Mass}}\)",
    "Molar mass : Glucose 180 (P<sub>1</sub>), Urea 60 (P<sub>2</sub>), Sucrose 342 g/mole (P<sub>3</sub>)",
    "Order of osmotic pressure : P<sub>2</sub> > P<sub>1</sub> > P<sub>3</sub>"))

q(52, "Thermodynamics",
  p(r"Which one among the following is the correct option for right relationship between \(C_P\) and \(C_V\) for one mole of ideal gas ?"),
  opts(r"\(C_P - C_V = R\)", r"\(C_P = RC_V\)", r"\(C_V - RC_P\)", r"\(C_P + C_V = R\)"),
  ["A"],
  p(r"\(C_P - C_V = R\)", "Meyer's relation."))

q(53, "Haloalkanes and Haloarenes",
  p("The major product formed in dehydrohalogenation reaction of 2-Bromo pentane is Pent-2-ene. This product formation is based on ?"),
  opts("Hund's Rule", "Hofmann Rule", "Huckel's Rule", "Saytzeff's Rule"),
  ["D"],
  p(img(53, 32, (170, 125, 960, 205), "2-bromopentane undergoing elimination to give pent-2-ene, the major product during dehydrohalogenation"),
    "Major product formation decided by saytzeft's rule."))

at(32)

q(54, "Some Basic Concepts of Chemistry",
  p("An organic compound contains 78% (by wt.) carbon and remaining percentage of hydrogen. The right option for the empirical formula of this compound is : [Atomic wt. of C is 12, H is 1]"),
  opts(r"\(\mathrm{CH_2}\)", r"\(\mathrm{CH_3}\)", r"\(\mathrm{CH_4}\)", "CH"),
  ["B"],
  p("Remaining part of H = 100 − 78 = 22%",
    r"""<table><tr><th>Element</th><th>% by mass</th><th>Mole</th><th>Simple ratio</th></tr>
<tr><td>C</td><td>78%</td><td>\(\frac{78}{12} = 6.5\)</td><td>\(\frac{6.5}{6.5} = 1\)</td></tr>
<tr><td>H</td><td>22%</td><td>\(\frac{22}{1} = 22\)</td><td>\(\frac{22}{6.5} = 3.38\)</td></tr></table>""",
    r"\(\therefore\) Empirical formula of organic compound = \(\mathrm{CH_3}\)"))

q(55, "The d- and f-Block Elements",
  p("Zr (Z = 40) and Hf (Z = 72) have similar atomic and ionic radii because of :"),
  opts("diagonal relationship", "lanthanoid contraction", "having similar chemical properties", "belonging to same group"),
  ["B"],
  p("Zr(40) and Hf (Z = 72) have similar atomic and Ionic Radius because of Lanthanide contraction."))

q(56, "The d- and f-Block Elements",
  p("Which of the following reactions is the metal displacement reaction ? Choose the right option."),
  opts(r"\(\mathrm{Cr_2O_3 + 2Al \xrightarrow{\Delta} Al_2O_3 + 2Cr}\)",
       r"\(\mathrm{Fe + 2HCl \longrightarrow FeCl_2 + H_2\uparrow}\)",
       r"\(\mathrm{2Pb(NO_3)_2 \longrightarrow 2PbO + 4NO_2 + O_2\uparrow}\)",
       r"\(\mathrm{2KClO_3 \xrightarrow{\Delta} 2KCl + 3O_2}\)"),
  ["A"],
  p(r"\(\mathrm{Cr_2O_3 + 2Al \longrightarrow Al_2O_3 + 2Cr}\)",
    r"Al metal displaces Cr from \(\mathrm{Cr_2O_3}\) at high temperature in Alumino thermite process."),
  note="Syllabus: Metallurgy (not a separate chapter in the NEET 2026 syllabus); placed under General Principles of Metallurgy in The d- and f-Block Elements.")

q(57, "Classification of Elements and Periodicity in Properties",
  p("The structures of beryllium chloride in solid state and vapour phase, are :"),
  opts("Linear in both", "Dimer and Linear, respectively", "Chain in both", "Chain and dimer, respectively"),
  ["D"],
  p(r"\(\mathrm{BeCl_2}\) (g) – Vapour phase exist as dimer",
    r"\(\mathrm{BeCl_2}\) (s) – Solid phase form chain polymer",
    img(57, 33, (170, 150, 570, 400), "BeCl2 vapour phase as a chlorine-bridged dimer with sp2 Be, and solid phase as a chain polymer with chlorine-bridged sp3 Be")))

at(33)

q(58, "The d- and f-Block Elements",
  p(r"The <b>incorrect</b> statement among the following is :"),
  opts("Most of the trivalent Lanthanoid ions are colourless in the solid state.",
       "Lanthanoids are good conductros of heat and electricity.",
       "Actinoids are highly reactive metals, especially when finely divided.",
       "Actinoid contraction is greater for element to element than Lanthanoid contraction."),
  ["A"],
  p("Most of the trivalent Lanthanoid ions are coloured both in solid state and in aqueous solution."))

q(59, "Coordination Compounds",
  p("Ethylene diamineteraacetate (EDTA) ion is :"),
  opts("Unidentate ligand", 'Bidentate ligand with two "N" donor atoms', 'Tridentate ligand with three "N" donor atoms', 'Hexadentate ligand with four "O" and two "N" doner atoms'),
  ["D"],
  p("EDTA is a hexadentate ligand with 4-oxygen and two ‘N’ donar atom.",
    img(59, 33, (170, 1195, 560, 1275), "structure of the EDTA ion, (-OOCCH2)2N-CH2-CH2-N(CH2COO-)2, with a lone pair on each nitrogen")))

at(34)

q(60, "Structure of Atom",
  p(r"A particular station of All India Radio, New Delhi, broadcasts on a frequency of 1,368 kHz (kilohertz). The wavelength of the electromagnetic radiation emitted by the transmitter is :",
    r"[Speed of light, \(c = 3.0 \times 10^8\) ms<sup>−1</sup>]"),
  opts("219.2 m", "2192 m", "21.92 m", "219.3 m"),
  ["D"],
  p(r"Frequency \(\nu = 1368\) KHz",
    r"\(\nu = 1368 \times 10^3\) Hz",
    r"\(C = 3 \times 10^8\) m/sec.",
    r"We know that, \(\nu = \frac{C}{\lambda}\)",
    r"\(\lambda = \frac{3 \times 10^8}{1368 \times 10^3}\)",
    r"\(\lambda = 219.3\) metre."))

q(61, "The p-Block Elements",
  p(r"<b>Statement I :</b> Acid strength increases in the order given as HF &lt;&lt; HCl &lt;&lt; HBr &lt;&lt; HI.",
    r"<b>Statement II :</b> As the size of the elements F, Cl, Br, I increases down the group, the bond strength of HF, HCl, HBr and HI decreases and so the acid strength increases.",
    r"In the light of the above statements, choose the <b>correct</b> answer from the options given below."),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are false.",
       r"<b>Statement I</b> is correct but <b>Statement II</b> is false.",
       r"<b>Statement I</b> is incorrect but <b>Statement II</b> is true.",
       r"Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["D"],
  p("Going down the group (HF, HCl, HBr, HI): M–H, size of M increases, bond strength of M–H bond decreases, acidic strength increases."))

at(35)

q(62, "The p-Block Elements",
  p(r"Noble gases are named because of their inertness towards reactivity. Identify and <b>incorrect</b> statement about them."),
  opts("Noble gases have very high melting and boiling points", "Noble gases have weak dispersion forces.",
       "Noble gases have large positive values of electron gain enthalpy.", "Noble gases are sparingly soluble in water."),
  ["A"],
  p("Noble gases have very low melting and boiling points. Due to present of very weak vander wall force of attraction. (London force)"))

q(63, "Hydrocarbons",
  p("The major product of the following chemical reaction is :",
    img(63, 35, (170, 665, 590, 780), "3-methylbut-1-ene, (CH3)2CH-CH=CH2, plus HBr in the presence of benzoyl peroxide (C6H5CO)2O2")),
  opts(img(63, 35, (170, 780, 540, 860), "option 1: (CH3)2CH-CH2-CH2-O-COC6H5"),
       img(63, 35, (600, 765, 830, 860), "option 2: (CH3)2CH-CHBr-CH3"),
       img(63, 35, (170, 865, 520, 950), "option 3: (CH3)2CBr-CH2-CH3"),
       img(63, 35, (600, 870, 880, 950), "option 4: (CH3)2CH-CH2-CH2-Br")),
  ["D"],
  p(img(63, 35, (170, 1015, 790, 1102), "3-methylbut-1-ene plus HBr with benzoyl peroxide gives 1-bromo-3-methylbutane, (CH3)2CH-CH2-CH2-Br"),
    "This is kharas effect or peroxide effect. Which show free radical addition reaction by anti markovnikoff rule."))

q(64, "Electrochemistry",
  p(r"The molar conductance of NaCl, HCl and \(\mathrm{CH_3COONa}\) at infinite dilution are 126.45, 426.16 and 91.0 S cm<sup>2</sup> mol<sup>−1</sup> respectively. The moalr conductance of \(\mathrm{CH_3COOH}\) at infinite dilution is. Choose the right option for your answer."),
  opts("390.71 S cm<sup>2</sup> mol<sup>−1</sup>", "698.28 S cm<sup>2</sup> mol<sup>−1</sup>", "540.48 S cm<sup>2</sup> mol<sup>−1</sup>", "201.28 S cm<sup>2</sup> mol<sup>−1</sup>"),
  ["A"],
  p(r"\(\lambda^\infty_{m(NaCl)} = 126.45\) cm<sup>2</sup> mol<sup>−1</sup>, \(\lambda^\infty_{m(HCl)} = 426.16\) cm<sup>2</sup> mol<sup>−1</sup>, \(\lambda^\infty_{m(CH_3COOH)} = ?\)",
    r"\(\lambda^\infty_{m(CH_3COOH)} = \lambda^\infty_{m(CH_3COONa)} + \lambda^\infty_{m(HCl)} - \lambda^\infty_{m(NaCl)}\)",
    r"\(= 91 + 426.16 - 126.45\)",
    r"\(= 390.71\) S cm<sup>2</sup> mole<sup>−1</sup>"))

at(36)

q(65, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The compound which show metamerism is :"),
  opts(r"\(\mathrm{C_3H_8O}\)", r"\(\mathrm{C_3H_6O}\)", r"\(\mathrm{C_4H_{10}O}\)", r"\(\mathrm{C_5H_{12}}\)"),
  ["C"],
  p(r"\(\mathrm{C_4H_{10}O}\) can show metamerism because its ether structure can make metamers.",
    img(65, 36, (310, 440, 610, 505), "diethyl ether and methyl propyl ether drawn as skeletal formulas, metamers of each other"),
    r"\(\mathrm{C_5H_{12}, C_3H_8O, C_3H_6O}\) can not show metamerism because no change in alkyl group possible."))

q(66, "Haloalkanes and Haloarenes",
  p("The correct sequence of bond enthalpy of ‘C–X’ bond is :"),
  opts(r"\(\mathrm{CH_3-F > CH_3-Cl > CH_3-Br > CH_3-I}\)", r"\(\mathrm{CH_3-F \lt CH_3-Cl > CH_3-Br > CH_3-I}\)",
       r"\(\mathrm{CH_3-Cl > CH_3-F > CH_3-Br > CH_3-I}\)", r"\(\mathrm{CH_3-F \lt CH_3-Cl \lt CH_3-Br \lt CH_3-I}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3-F > CH_3-Cl > CH_3-Br > CH_3-I}\)",
    "485 , 328 , 276 , 240 kJ/mol"))

q(67, "Some Basic Concepts of Chemistry",
  p("Choose the correct option for graphical representation of Boyle's law, which shows a graph of pressure vs. Volume of a gas at different temperatures :"),
  opts(img(67, 36, (205, 900, 490, 1125), "option 1: pressure against volume, a horizontal line labelled 200 K, 400 K, 600 K"),
       img(67, 36, (640, 900, 935, 1125), "option 2: pressure against volume, straight lines through the origin, 200 K steepest, then 400 K, then 600 K"),
       img(67, 36, (205, 1140, 490, 1362), "option 3: pressure against volume, hyperbolic curves with 600 K the highest, then 400 K, then 200 K nearest the axes"),
       img(67, 36, (640, 1140, 935, 1362), "option 4: pressure against volume, hyperbolic curves with 200 K the highest, then 400 K, then 600 K nearest the axes")),
  ["C"],
  p(r"For Boyles Law, Temperature \(\rightarrow\) Constant, \(V \propto \frac{1}{P}\), P↑, V↓",
    img(67, 37, (170, 240, 830, 500), "pressure against volume curves for 200 K, 400 K and 600 K, the higher the temperature the farther the curve from the axes"),
    r"Area under curve = PV and \(PV \propto T\). So \(PV \uparrow \Rightarrow T \uparrow\)"))

at(37)

q(68, "Chemical Bonding and Molecular Structure",
  p("Right option of the number of tetrahedral and octahedral voids in hexagonal primitive unit cell are:"),
  opts("6, 12", "2, 1", "12, 6", "8, 4"),
  ["C"],
  p("For hexagonal primitive unit cell",
    "Number of effective atoms per unit cell Z = 6",
    r"\(\therefore\) Total no. of tetrahedral voids = 2Z = 2×6 = 12",
    "Total no. of octahedral voids = Z = 6"))

q(69, "Biomolecules",
  p(r"Given below are two statements :",
    r"<b>Statement I :</b> Aspirin and Paracetamol belong to the class of narcotic analgesics.",
    r"<b>Statement II :</b> Morphine and Heroin are non-narcotic analgesics.",
    r"In the light of the above statements, choose the correct answer from the options given below."),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are false", r"<b>Statement I</b> is correct but <b>Statement II</b> is false",
       r"<b>Statement I</b> is incorrect but <b>Statement II</b> is true", r"Both <b>Statement I</b> and <b>Statement II</b> are true"),
  ["A"],
  p("Aspirin and Paracetamol are non-narcotic analgesics where as Morphine and Heroin are narcotic analgesics."))

at(38)

q(70, "Hydrocarbons",
  p("Dihedral angle of least stable conformer of ethane is :"),
  opts("180°", "60°", "0°", "120°"),
  ["C"],
  p("Dihydral angel of least stable conformer (fully Eclipsed) is 0º.",
    img(70, 38, (170, 275, 420, 430), "Newman projection of fully eclipsed ethane, hydrogens on the front and back carbons overlapping, 0 degree angle")))

q(71, "The d- and f-Block Elements",
  p("Which one of the following methods can be used to obtain highly pure metal is liquid at room temperature?"),
  opts("Chromatography", "Distillation", "Zone refining", "Electrolysis"),
  ["C"],
  p("Zone refining method of purification is used for highly pure metal or semimetal Ga, Si, B, Ge, In.",
    "Ga is liquid at room temperature."),
  note="Syllabus: Metallurgy (not a separate chapter in the NEET 2026 syllabus); placed under General Principles of Metallurgy in The d- and f-Block Elements.")

q(72, "Chemical Bonding and Molecular Structure",
  p("Match <b>List-I</b> with <b>List-II</b>",
    r"""<table><tr><th>List-I</th><th>List-II</th></tr>
<tr><td>(a) \(\mathrm{PCl_5}\)</td><td>(i) Square pyramidal</td></tr>
<tr><td>(b) \(\mathrm{SF_6}\)</td><td>(ii) Trigonal planar</td></tr>
<tr><td>(c) \(\mathrm{BrF_5}\)</td><td>(iii) Octahedral</td></tr>
<tr><td>(d) \(\mathrm{BF_3}\)</td><td>(iv) Trigonal bipyramidal</td></tr></table>""",
    "Choose the <b>correct</b> answer from the options given below"),
  opts("(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)",
       "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)"),
  ["D"],
  p(r"\(\mathrm{PCl_5}\): bp = 5, lp = 0, total = 5, Trigonal bipyramidal",
    r"\(\mathrm{SF_6}\): bp = 6, lp = 0, total = 6, \(sp^3d^2\) octahedral",
    r"\(\mathrm{BF_3}\): bp = 3, lp = 0, total = 3, Trigonal planar",
    r"\(\mathrm{BrF_5}\): bp = 5, lp = 1, total = 6, \(sp^3d^2\) square pyramidal",
    "So correct answer",
    r"(a) \(\mathrm{PCl_5}\) ⟶ trigonal bipyramidal (iv)",
    r"(b) \(\mathrm{SF_6}\) ⟶ octahedral (iii)",
    r"(c) \(\mathrm{BrF_5}\) ⟶ square pyramidal (i)",
    r"(d) \(\mathrm{BF_3}\) ⟶ trigonal planar (ii)"))

at(39)

q(73, "Structure of Atom",
  p("Tritium, a radioactive isotopes of hydrogen, emits which of the following particles ?"),
  opts(r"Alpha (\(\alpha\))", r"Gamma(\(\gamma\))", "Neutron(n)", r"Beta(\(\beta^-\))"),
  ["D"],
  p(r"Tritium is a Radioactive and emit low energy \(\beta^-\) particle {\(t_{1/2}\) = 12.33 years}"),
  note="Syllabus: Radioactivity / nuclear chemistry (not in the NEET 2026 syllabus); closest chapter used.")

q(74, "Biomolecules",
  p("Which of the following polymers is prepared by addition polymerisation ?"),
  opts("Nylon-66", "Novolac", "Dacron", "Teflon"),
  ["D"],
  p("Teflon is a polymer of tetra fluoroethene so it is a Homo-polymer and addition polymer."))

at(40)

q(75, "Alcohols, Phenols and Ethers",
  p(r"What is the IUPAC name of the organic compound formed in the following chemical reaction ?",
    r"Acetone \(\xrightarrow[\text{(ii) } H_2O, H^+]{\text{(i) } C_2H_5MgBr,\ \text{dry Ether}}\) Product"),
  opts("pentan-2-ol", "pentan-3-ol", "2-methyl butan-2-ol", "2-methyl propan-2-ol"),
  ["C"],
  p(img(75, 40, (170, 465, 920, 645), "acetone, CH3-CO-CH3, plus C2H5MgBr gives the magnesium alkoxide CH3-C(OMgBr)(C2H5)-CH3, which on hydrolysis gives CH3-C(OH)(C2H5)-CH3"),
    "IUPAC name of product (2-Methyl butan-2-ol)"))

q(76, "Biomolecules",
  p("The RBC deficiency is deficiency disease of :"),
  opts("Vitamin B<sub>6</sub>", "Vitamin B<sub>1</sub>", "Vitamin B<sub>2</sub>", "Vitamin B<sub>12</sub>"),
  ["D"],
  p("RBC deficiency is deficiency disease of B-12."))

q(77, "Amines",
  p("Identify the compound that will react with Hinsberg's reagent to give a solid which dissolves in alkali"),
  opts(img(77, 40, (195, 955, 440, 1015), "option 1: diethylamine, CH3CH2-NH-CH2CH3"),
       img(77, 40, (633, 955, 830, 1015), "option 2: ethylamine, CH3CH2-NH2"),
       img(77, 40, (205, 1015, 480, 1125), "option 3: tertiary amine with two ethyl groups and one methyl group on nitrogen"),
       img(77, 40, (633, 1065, 830, 1125), "option 4: nitroethane, CH3CH2-NO2")),
  ["B"],
  p("Hinsberg reagent is used to identify amine (1º/2º/3º). If 1º amine react with Hinsberg reagent than white solid ppt appear which dissolve in alkali.",
    img(77, 40, (170, 1210, 480, 1265), "ethylamine, CH3CH2-NH2, a primary amine")))

at(41)

q(78, "Classification of Elements and Periodicity in Properties",
  p("Among the following alkaline earth metal halides one which is covalent and soluble in organic solvents is:"),
  opts("Strontium chloride", "Magnesium chloride", "Beryllium chloride", "Calcium chloride"),
  ["C"],
  p(r"Going down from \(\mathrm{BeCl_2}\), \(\mathrm{MgCl_2}\), \(\mathrm{CaCl_2}\) to \(\mathrm{SrCl_2}\): size of cation increases, covalent character decreases.",
    r"So \(\mathrm{BeCl_2}\) has covalent nature so it is soluble in organic solvent."))

q(79, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct structure of 2,6-Dimethyl-dec-4-ene is :"),
  opts(img(79, 41, (200, 660, 365, 775), "option 1: skeletal structure of a substituted decene"),
       img(79, 41, (425, 660, 565, 795), "option 2: skeletal structure of a substituted decene"),
       img(79, 41, (635, 655, 795, 795), "option 3: skeletal structure of a substituted decene"),
       img(79, 41, (850, 655, 1010, 790), "option 4: skeletal structure of a substituted decene")),
  ["D"],
  p("Correct structure of 2,6-Dimethyl dec-4-ene",
    img(79, 41, (170, 830, 340, 955), "numbered skeletal structure of 2,6-dimethyldec-4-ene, C1 to C10 with methyls on C2 and C6 and the double bond between C4 and C5")))

q(80, "Chemical Bonding and Molecular Structure",
  p("The correct option for the number of body centred unit cells in all 14 types of Bravais lattice unit cells is :"),
  opts("5", "2", "3", "7"),
  ["C"],
  p("3 body center found in cubic, tetragonal and orthorhombic in 14 type of bravis lattice."))

q(81, "Chemical Kinetics",
  p("The right option for the statement “Tyndall effect is exhibited by”………is :"),
  opts("Glucose solution", "Starch solution", "Urea solution", "NaCl solution"),
  ["B"],
  p("Starch solution is a type of colloidal solution and other are true solution so Starch solution shows Tyndall effect."),
  note="Syllabus: Surface Chemistry (not in the NEET 2026 syllabus); closest chapter used (Chemical Kinetics lists colloids).")

at(42)

q(82, "Equilibrium",
  p(r"The \(pK_b\) of dimethylamine and \(pK_a\) of acetic acid are 3.27 and 4.77 respectively at T(K). The correct option for the pH of dimethylammonium acetate solution is :"),
  opts("5.50", "7.75", "6.25", "8.50"),
  ["B"],
  p(r"\(pK_b = 3.27\) (dimethylamine)",
    r"\(pK_a = 4.77\) (acetic acid)",
    "for dimethyl ammonium acetate it is an (WA + WB) salt.",
    r"\(pH = 7 + \frac{1}{2}pK_a - \frac{1}{2}pK_b\)",
    r"\(= 7 + \frac{1}{2} \times 4.77 - \frac{1}{2} \times 3.27\)",
    r"\(pH = 7 + 2.385 - 1.635\)",
    r"\(pH = 7.75\)"))

q(83, "Chemical Bonding and Molecular Structure",
  p(r"\(\mathrm{BF_3}\) is planar and electron deficient compound. Hybridization and number of electrons around the central atom, respectively are :"),
  opts(r"\(sp^3\) and 6", r"\(sp^2\) and 6", r"\(sp^3\) and 8", r"\(sp^3\) and 4"),
  ["B"],
  p(r"\(\mathrm{BF_3}\) ⟶ F–B(F)F (\(sp^2\) and \(6e^-\))",
    r"Hybridisation of B is \(sp^2\) and \(6e^-\) around central atom."))

q(84, "The d- and f-Block Elements",
  p("The maximum temperature that can be achieved in blast furnace is :"),
  opts("upto 2200 K", "upto 1900 K", "upto 5000 K", "upto 1200 K"),
  ["A"],
  p("In blast furnace highest temperature 2170 K (2200k) is found in lower part."),
  note="Syllabus: Metallurgy (not a separate chapter in the NEET 2026 syllabus); placed under General Principles of Metallurgy in The d- and f-Block Elements.")

at(43)

q(85, "Chemical Kinetics",
  p(r"For a reaction A \(\rightarrow\) B enthalpy of reaction −4.2 kJ mol<sup>−1</sup> and enthalpy of activation is 9.6 kJ mol<sup>−1</sup>. The correct potential energy profile for the reaction is shown in option."),
  opts(img(85, 43, (195, 255, 485, 460), "option 1: potential energy against reaction progress, a high peak with B slightly below A"),
       img(85, 43, (630, 255, 925, 460), "option 2: potential energy against reaction progress, a lower peak with B well below A"),
       img(85, 43, (195, 555, 485, 745), "option 3: potential energy against reaction progress, a peak with B above A"),
       img(85, 43, (630, 555, 925, 745), "option 4: potential energy against reaction progress, a peak with B above A")),
  ["A"],
  p(r"A \(\rightarrow\) B reaction \(\Delta H = -4.2\) kJ/mol",
    "It is an exothermic reaction for this Energy of Reactant > Energy of product",
    img(85, 43, (190, 870, 470, 1110), "potential energy profile from A over a barrier of 9.6 kJ/mol down to B, which lies 4.2 kJ/mol below A"),
    r"\(E_a\) is approx. double of \(\Delta H\) reaction."))

at(44)

q(86, "The p-Block Elements",
  p("Match List – I with List – II.",
    r"""<table><tr><th>List – I</th><th>List – II</th></tr>
<tr><td>(a) \(\mathrm{2SO_2(g) + O_2(g) \longrightarrow 2SO_3(g)}\)</td><td>(i) Acid rain</td></tr>
<tr><td>(b) \(\mathrm{HOCl(g) \xrightarrow{h\nu} HO + Cl}\)</td><td>(ii) Smog</td></tr>
<tr><td>(c) \(\mathrm{CaCO_3 + H_2SO_4 \longrightarrow CaSO_4 + H_2O + CO_2}\)</td><td>(iii) Ozone depletion</td></tr>
<tr><td>(d) \(\mathrm{NO_2(g) \xrightarrow{h\nu} NO(g) + O(g)}\)</td><td>(iv) Tropospheric pollution</td></tr></table>""",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(a) – (ii), (b) – (iii), (c) – (iv), (d) – (i)", "(a) – (iv), (b) – (iii), (c) – (i), (d) – (ii)",
       "(a) – (iii), (b) – (ii), (c) – (iv), (d) – (i)", "(a) – (i), (b) – (ii), (c) – (iii), (d) – (iv)"),
  ["B"],
  p(r"(a) \(\mathrm{2SO_2(g) + O_2(g) \longrightarrow 2SO_3(g)}\) – (iv) Tropospheric pollution",
    r"(b) \(\mathrm{HOCl(g) \xrightarrow{h\nu} HO + Cl}\) – (iii) Ozone depletion",
    r"(c) \(\mathrm{CaCO_3 + H_2SO_4 \longrightarrow CaSO_4 + H_2O + CO_2}\) – (i) Acid rain",
    r"(d) \(\mathrm{NO_2(g) \xrightarrow{h\nu} NO(g) + O(g)}\) – (ii) Smog"))

q(87, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List – I with List – II.",
    "<table><tr><th>List – I</th><th>List – II</th></tr>"
    + "<tr><td>(a) " + img(87, 44, (170, 950, 430, 1020), "benzene treated with CO, HCl in the presence of anhydrous AlCl3 / CuCl") + "</td><td>(i) Hell-Volhard-Zelinsky reaction</td></tr>"
    + r"<tr><td>(b) \(\mathrm{R{-}CO{-}CH_3 + NaOX \longrightarrow}\)</td><td>(ii) Gattermann-Koch reaction</td></tr>"
    + r"<tr><td>(c) \(\mathrm{R{-}CH_2{-}OH + R'COOH \xrightarrow{Conc.\ H_2SO_4}}\)</td><td>(iii) Haloform reaction</td></tr>"
    + r"<tr><td>(d) \(\mathrm{R{-}CH_2COOH \xrightarrow[(ii)\ H_2O]{(i)\ X_2 / Red\ P}}\)</td><td>(iv) Esterification</td></tr></table>",
    "Choose the <b>correct</b> answer from the options given below."),
  opts("(a) – (iii), (b) – (ii), (c) – (i), (d) – (iv)", "(a) – (i), (b) – (iv), (c) – (iii), (d) – (ii)",
       "(a) – (ii), (b) – (iii), (c) – (iv), (d) – (i)", "(a) – (iv), (b) – (i), (c) – (ii), (d) – (iii)"),
  ["C"],
  p(r"(1) Benzene + CO \(\xrightarrow{HCl}\) Gatterman-Koch reaction (ii)",
    r"(2) \(\mathrm{R{-}CO{-}CH_3 + NaOX \longrightarrow}\) Haloform reaction (iii)",
    r"(3) \(\mathrm{R{-}CH_2{-}OH + R'COOH \longrightarrow}\) Esterification (iv)",
    r"(4) \(\mathrm{R{-}CH_2{-}COOH \xrightarrow[(2)\ H_2O]{(1)\ X_2 / Red\ P}}\) H.V.Z. reaction (i)"))

at(45)

q(88, "Aldehydes, Ketones and Carboxylic Acids",
  p("The intermediate compound ‘X’ in the following chemical reaction is :",
    img(88, 45, (170, 940, 720, 1050), "toluene plus CrO2Cl2 in CS2 gives X, which on H3O+ gives benzaldehyde")),
  opts(img(88, 45, (200, 1060, 410, 1131), "option 1: benzene ring bearing CH(OCOCH3)2"),
       img(88, 45, (635, 1040, 790, 1140), "option 2: benzene ring bearing CHCl2"),
       img(88, 45, (200, 1130, 360, 1232), "option 3: benzene ring bearing CH2Cl"),
       img(88, 45, (635, 1150, 830, 1232), "option 4: benzene ring bearing CH(OCrOHCl2)2")),
  ["D"],
  p(img(88, 45, (170, 1260, 960, 1380), "toluene plus CrO2Cl2 in CS2 gives the chromium complex, benzene ring bearing CH(OCrOHCl2)2, which on H3O+ gives benzaldehyde")))

at(46)

q(89, "Chemical Bonding and Molecular Structure",
  p("Which of the following molecules is non-polar in nature ?"),
  opts(r"\(\mathrm{CH_2O}\)", r"\(\mathrm{SbCl_5}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{POCl_3}\)"),
  ["B"],
  p(r"\(\mathrm{SbCl_5}\) is non-polar",
    r"Hybridisation \(sp^3d\)",
    r"Geometry \(\Rightarrow\) Trigonal bipyramidal which is symmetrical geometry so dipole moment is zero. So it is non-polar.",
    img(89, 46, (170, 355, 300, 460), "SbCl5 as a trigonal bipyramid with Sb at the centre and five chlorine atoms")))

q(90, "Hydrocarbons",
  p(r"\(\mathrm{CH_3CH_2COO^-Na^+ \xrightarrow[Heat]{NaOH + ?} CH_3CH_3 + Na_2CO_3}\).",
    "Consider the above reaction and identify the missing reagent/chemical."),
  opts("Red Phosphorus", "CaO", "DIBAL-H", r"\(\mathrm{B_2H_6}\)"),
  ["B"],
  p("This is sodalime decarboxylation so with NaOH, CaO is required."))

q(91, "The p-Block Elements",
  p("In which one of the following arrangements the given sequence is not strictly according to the properties indicated against it ?"),
  opts(r"\(\mathrm{H_2O \lt H_2S \lt H_2Se \lt H_2Te}\) : Increasing \(pK_a\) values",
       r"\(\mathrm{NH_3 \lt PH_3 \lt AsH_3 \lt SbH_3}\) : Increasing acidic character",
       r"\(\mathrm{CO_2 \lt SiO_2 \lt SnO_2 \lt PbO_2}\) : Increasing oxidizing power",
       r"\(\mathrm{HF \lt HCl \lt HBr \lt HI}\) : Increasing acidic strength"),
  ["A"],
  p(r"Acidic strength of Hydra acid increase from top to bottom in a group of p-block elements and \(pK_a\) value decrease.",
    r"So, \(pK_a\) = \(\mathrm{H_2O > H_2S > H_2Se > H_2Te}\)"))

at(47)

q(92, "Classification of Elements and Periodicity in Properties",
  p("From the following pairs of ions which one is not an iso-electronic pair ?"),
  opts(r"\(\mathrm{Na^+, Mg^{2+}}\)", r"\(\mathrm{Mn^{2+}, Fe^{3+}}\)", r"\(\mathrm{Fe^{2+}, Mn^{2+}}\)", r"\(\mathrm{O^{2-}, F^-}\)"),
  ["C"],
  p(r"\(\mathrm{Fe^{2+}}\): Z = 26, No. of \(e^-\) = 24; \(\mathrm{Mn^{2+}}\): Z = 25, No. of \(e^-\) = 23",
    r"\(\mathrm{O^{2-}}\): No. of \(e^-\) = 10; \(\mathrm{F^-}\): 10",
    r"\(\mathrm{Na^+}\): No. of \(e^-\) = 10; \(\mathrm{Mg^{2+}}\): 10",
    r"\(\mathrm{Mn^{2+}}\): No. of \(e^-\) = 23; \(\mathrm{Fe^{3+}}\): 23",
    r"Ans. \(\mathrm{Fe^{2+}}\) and \(\mathrm{Mn^{2+}}\) are not Iso-electronic"))

q(93, "Amines",
  p("The reagent ‘R’ in the given sequence of chemical reaction is :",
    img(93, 47, (170, 640, 790, 775), "2,4,6-tribromoaniline treated with NaNO2 and HCl at 0.5 degrees C to give the 2,4,6-tribromobenzenediazonium chloride, which with reagent R gives 1,3,5-tribromobenzene")),
  opts(r"\(\mathrm{CH_3CH_2OH}\)", "HI", "CuCN/KCN", r"\(\mathrm{H_2O}\)"),
  ["A"],
  p(r"Reagent R is either \(\mathrm{C_2H_5OH}\) or \(\mathrm{H_3PO_2}\) which reduce \(\mathrm{PhN_2^+Cl^-}\) into Benzene."))

q(94, "Coordination Compounds",
  p("Match List – I with List – II.",
    r"""<table><tr><th>List – I</th><th>List – II</th></tr>
<tr><td>(a) \(\mathrm{[Fe(CN)_6]^{3-}}\)</td><td>(i) 5.92 BM</td></tr>
<tr><td>(b) \(\mathrm{[Fe(H_2O)_6]^{3+}}\)</td><td>(ii) 0 BM</td></tr>
<tr><td>(c) \(\mathrm{[Fe(CN)_6]^{4-}}\)</td><td>(iii) 4.90 BM</td></tr>
<tr><td>(d) \(\mathrm{[Fe(H_2O)_6]^{2+}}\)</td><td>(iv) 1.73 BM</td></tr></table>""",
    "Choose the <b>correct</b> answer from the options given below."),
  opts("(a) – (ii), (b) – (iv), (c) – (iii), (d) – (i)", "(a) – (i), (b) – (iii), (c) – (iv), (d) – (ii)",
       "(a) – (iv), (b) – (i), (c) – (ii), (d) – (iii)", "(a) – (iv), (b) – (ii), (c) – (i), (d) – (iii)"),
  ["C"],
  p(r"(A) \(\mathrm{[Fe(CN)_6]^{3-}}\): \(\mathrm{Fe^{3+}}\) 3d<sup>5</sup>, \(\mathrm{CN^-}\) strong ligand, n = 1, \(\mu\) = 1.73 BM",
    r"(B) \(\mathrm{[Fe(H_2O)_6]^{3+}}\): \(\mathrm{Fe^{3+}}\) 3d<sup>5</sup>, \(\mathrm{H_2O}\) weak ligand, n = 5, \(\mu\) = 5.92 BM",
    r"(C) \(\mathrm{[Fe(CN)_6]^{4-}}\): \(\mathrm{Fe^{2+}}\) 3d<sup>6</sup>, \(\mathrm{CN^-}\) strong ligand, n = 0, \(\mu\) = 0",
    r"(D) \(\mathrm{[Fe(H_2O)_6]^{2+}}\): \(\mathrm{Fe^{2+}}\) 3d<sup>6</sup>, \(\mathrm{H_2O}\) weak ligand, n = 4, \(\mu\) = 4.9 BM"))

at(48)

q(95, "Solutions",
  p("The correct option for the value of vapour pressure of a solution at 45ºC with benzene to octane in molar ratio 3 : 2 is :",
    "[At 45ºC vapour pressure of benzene is 280 mm Hg and that of octane is 420 mm Hg. Assume Ideal gas]"),
  opts("168 mm of Hg", "336 mm of Hg", "350 mm of Hg", "160 mm of Hg"),
  ["B"],
  p(r"\(P^o_A\) for benzene = 280 mm of Hg",
    r"\(P^o_B\) for octane = 420 mm of Hg",
    r"\(\frac{n_A}{n_B} = \frac{3}{2}\)",
    "According to Raoult's law",
    r"\(P = P^o_A X_A + P^o_B X_B\)",
    r"\(= 280 \times \frac{3}{5} + 420 \times \frac{2}{5} = \frac{840 + 840}{5}\)",
    r"\(= \frac{1680}{5} = 336\) mm Hg"))

q(96, "Chemical Kinetics",
  p(r"The slope of Arrhenius Plot \(\left(\ln k\ v/s\ \frac{1}{T}\right)\) of first order reaction is \(-5 \times 10^3\) K. The value of \(E_a\) of the reaction is. Choose the correct option for your answer. [Given R = 8.314 JK<sup>−1</sup> mol<sup>−1</sup>]"),
  opts("83.0 kJ mol<sup>−1</sup>", "166 kJ mol<sup>−1</sup>", "−83 kJ mol<sup>−1</sup>", "41.5 kJ mol<sup>−1</sup>"),
  ["D"],
  p(r"\(\ln k = \frac{-E_a}{RT} + \ln A\)",
    r"slope \(= \frac{-E_a}{R}\)",
    r"\(-5 \times 10^3 = \frac{-E_a}{R}\)",
    r"\(E_a = 5 \times 10^3 \times R = 5 \times 10^3 \times 8.314\)",
    r"\(= 41.57 \times 10^3\) J \(= 41.57\) kJ mol<sup>−1</sup>"))

at(49)

q(97, "Thermodynamics",
  p("For irreversible expansion of an ideal gas under isothermal condition, the correct option is :"),
  opts(r"\(\Delta U \neq 0, \Delta S_{total} \neq 0\)", r"\(\Delta U = 0, \Delta S_{total} \neq 0\)", r"\(\Delta U \neq 0, \Delta S_{total} = 0\)", r"\(\Delta U = 0, \Delta S_{total} = 0\)"),
  ["B"],
  p("For irreversible isothermal expansion as temperature constant",
    r"\(\Delta U = \frac{f}{2}nR\Delta T = 0\)",
    r"\(\Delta S_{total} > 0\) for irreversible process",
    r"\(\Delta U = 0, \Delta S_{total} \neq 0\)"))

q(98, "Some Basic Concepts of Chemistry",
  p(r"Choose the correct option for the total pressure (in atm.) in a mixture of 4 g \(\mathrm{O_2}\) and 2 g \(\mathrm{H_2}\) confined in a total volume of one litre at 0ºC is : [Given R = 0.082 L atm mol<sup>−1</sup> K<sup>−1</sup>, T = 273 K]"),
  opts("2.602", "25.18", "26.02", "2.518"),
  ["B"],
  p(r"No. of mole of \(\mathrm{H_2} = \frac{2}{2} = 1\) mole",
    r"No. of mole of \(\mathrm{O_2} = \frac{4}{32} = \frac{1}{8}\) mole",
    r"Total no. of mole of gaseous \(= 1 + \frac{1}{8} = \frac{9}{8}\) mole",
    r"Acc to PV = nRT",
    r"\(P = \frac{nRT}{V} = \frac{9}{8} \times \frac{0.082 \times 273}{1}\)",
    "P = 25.18 atm."))

at(50)

q(99, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product formed in the following chemical reaction is :",
    img(99, 50, (170, 185, 470, 304), "a cyclohexanone ring with a CH2-CO-OCH3 side chain on the carbon next to the carbonyl and a CH3 on the next carbon, treated with NaBH4 in C2H5OH")),
  opts(img(99, 50, (195, 300, 400, 405), "option 1: ring carbon bearing OH, side chain CH2-CH2-OH, CH3 on the ring"),
       img(99, 50, (630, 295, 830, 405), "option 2: ring carbon bearing OH, side chain CH2-CH(OH)-CH3, CH3 on the ring"),
       img(99, 50, (195, 410, 400, 515), "option 3: ring carbon bearing OH, side chain CH2-CO-OCH3 unchanged, CH3 on the ring"),
       img(99, 50, (630, 410, 830, 515), "option 4: ring carbon bearing OH, side chain CH2-CH(OH)-OCH3, CH3 on the ring")),
  ["C"],
  p("NaBH<sub>4</sub> reduce only Ketone. Not ester.",
    img(99, 50, (170, 570, 400, 690), "the product: cyclohexanol ring with the CH2-CO-OCH3 side chain unchanged and a CH3 on the ring")))

q(100, "Electrochemistry",
  p(r"The molar conductivity of 0.007 M acetic acid is 20 S cm<sup>2</sup> mol<sup>−1</sup>. What is the dissociation constant of acetic acid ? Choose the correct option. [\(\Lambda^\circ_{H^+}\) = 350 S cm<sup>2</sup> mol<sup>−1</sup> ; \(\Lambda^\circ_{CH_3COO^-}\) = 50 S cm<sup>2</sup> mol<sup>−1</sup>]"),
  opts("2.50 × 10<sup>−4</sup> mol L<sup>−1</sup>", "1.75 × 10<sup>−5</sup> mol L<sup>−1</sup>", "2.50 × 10<sup>−5</sup> mol L<sup>−1</sup>", "1.75 × 10<sup>−4</sup> mol L<sup>−1</sup>"),
  ["B"],
  p(r"\(\alpha = \frac{\lambda^C_M}{\lambda^\infty_M} = \frac{\lambda^C_M}{\lambda^\infty_{(H^+)} + \lambda^\infty_{CH_3COO^-}} = \frac{20}{350 + 50}\)",
    r"\(= \frac{20}{400} = \frac{1}{20}\)",
    r"\(K_a = \frac{C\alpha^2}{1 - \alpha}\)",
    r"\(K_a = C\alpha^2 = 0.007 \times \left(\frac{1}{20}\right)^2 = \frac{7 \times 10^{-3}}{400}\)",
    r"\(K_a = \frac{7}{4} \times 10^{-5} = 1.75 \times 10^{-5}\) mol/lt"))

paper.save()
