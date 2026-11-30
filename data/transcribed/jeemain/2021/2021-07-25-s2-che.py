"""25 Jul 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s2-che")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

at(2)

q(1, "Surface Chemistry",
  p("Match List I with List II",
    "<strong>List-I (Example of Colloids)</strong>", "(a) Cheese", "(b) Pumice stone", "(c) Hair cream", "(d) Cloud",
    "<strong>List-II (Classification)</strong>", "(i) dispersion of liquid in liquid", "(ii) dispersion of liquid in gas",
    "(iii) dispersion of gas in solid", "(iv) dispersion of liquid in solid",
    "Choose the most appropriate answer from the option given below:"),
  opts("(a) - (iv), (b) - (iii), (c) - (i), (d) - (ii)", "(a) - (iv), (b) - (i), (c) - (iii), (d) - (ii)",
       "(a) - (iv), (b) - (iii), (c) - (ii), (d) - (i)", "(a) - (iii), (b) - (iv), (c) - (i), (d) - (ii)"),
  ["A"],
  p(img(1, 2, (180, 680, 785, 910), "table of colloid types: dispersed phase, dispersion medium, type of colloid and examples; e.g. liquid in solid is a gel (cheese, butter, jellies), liquid in liquid is an emulsion (milk, hair cream), liquid in gas is an aerosol (fog, mist, cloud), gas in solid is a solid sol (pumice stone, foam rubber)", level=215)),
  key="Verified on review (printed key: option 1)",
  note='Option 1 is misprinted in the source as "(d) - (iii)" (the same as pumice stone); it is restored here to "(d) - (ii)". Cheese is a gel (iv), pumice stone a solid sol (iii), hair cream an emulsion (i) and cloud an aerosol of liquid in gas (ii), which is option 1, the printed key.')

q(2, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(2, 2, (170, 955, 790, 1050), "bromoacetaldehyde, Br-CH2-CHO, treated with excess EtOH and dry HCl gas gives A (major product), which with tBuO-K+ gives B (major product)", level=215),
    r"[where Et \(\Rightarrow -\mathrm{C_2H_5}\), t-Bu \(\Rightarrow \mathrm{(CH_3)_3C-}\)]",
    "Consider the above reaction sequence, Product \"A\" and Product \"B\" formed respectively are :"),
  opts(img(2, 2, (208, 1130, 600, 1245), "option 1: A is BrCH2-CH(OEt)2, the diethyl acetal of bromoacetaldehyde; B is H2C=C(OEt)2, a ketene diethyl acetal", level=215),
       img(2, 2, (632, 1130, 1030, 1245), "option 2: A is EtO-CH2-CH(OEt)2; B is H2C=C(OEt)2", level=215),
       img(2, 2, (200, 1250, 600, 1355), "option 3: A is BrCH2-CH(OEt)2; B is tBuO-CH2-CH(OEt)2", level=215),
       img(2, 2, (632, 1250, 1030, 1355), "option 4: A is EtO-CH2-CHO; B is EtO-CH2-CH(OEt)(OtBu) with an OH group on the carbon", level=215)),
  ["A"],
  p(img(2, 3, (170, 165, 960, 290), "BrCH2CHO with excess EtOH and dry HCl gas gives BrCH2-CH(OEt)2; with tBuO-K+ (elimination of HBr) this gives H2C=C(OEt)2", level=215)))

at(3)

q(3, "Environmental Chemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Chlorofluoro carbons breakdown by radiation in the visible energy region and release chlorine gas in the atmosphere which then reacts with stratospheric ozone.",
    "<strong>Statement II :</strong> Atmospheric ozone reacts with nitric oxide to given nitrogen and oxygen gases, which add to the atmosphere.",
    "For the above statements choose the correct answer from the options given below :"),
  opts("Both statement I and II are false", "Both statement I and II are correct",
       "Statement I is incorrect but statement II is true", "Statement I is incorrect but statement II is False"),
  ["A"],
  p(r"\(\mathrm{CFCs + UV \longrightarrow Cl^{\bullet}}\)", r"\(\mathrm{O_3 + NO \longrightarrow NO_2 + O_2}\)"))

q(4, "Coordination Compounds",
  p("Which one of the following metal complexes is most stable ?"),
  opts(r"\(\mathrm{[Co(en)_2(NH_3)_2]Cl_2}\)", r"\(\mathrm{[Co(NH_3)_6]Cl_2}\)", r"\(\mathrm{[Co(en)_3]Cl_2}\)",
       r"\(\mathrm{[Co(en)_2(NH_3)_4]Cl_2}\)"),
  ["C"],
  p("Chelation due to bidentate ligand. Greater the chelation greater is the stability."))

q(5, "Haloalkanes and Haloarenes",
  p("The correct decreasing order of densities of the following compounds:",
    img(5, 3, (170, 1090, 1000, 1250), "four compounds: (A) benzene; (B) chlorobenzene; (C) 1,3-dichlorobenzene; (D) 1-bromo-3-chlorobenzene"),
    "Options"),
  opts("(D) > (C) > (B) > (A)", "(C) > (B) > (A) > (D)", "(A) > (B) > (C) > (D)", "(C) > (D) > (A) > (B)"),
  ["A"],
  p("Density is directly proportional to molecular mass."))

at(4)

q(6, "Hydrogen",
  p("Which one of the following metals forms interstitial hydride easily ?"),
  opts("Cr", "Fe", "Co", "Mn"),
  ["A"],
  p(r"These are formed by many d-block and f-block elements. However, the metals of group 7, 8 and 9 do not form hydride. Even from group 6, only chromium forms CrH."))

q(7, "The d- and f-Block Elements",
  p(r"The spin only magnetic moments (in BM) for free \(\mathrm{Ti^{3+}}\), \(\mathrm{V^{2+}}\) and \(\mathrm{Sc^{3+}}\) ions respectively are (At.No. Sc : 21; Ti : 22; V : 23)"),
  opts("1.73, 0, 3.87", "1.73, 3.87, 0", "0, 3.87, 1.73", "3.87, 1.73, 0"),
  ["B"],
  p(r"\(\mathrm{Ti^{3+}}\) {Unpaired electron = 1}", r"\(\mathrm{Sc^{3+}}\) {Unpaired electron = 0}", r"\(\mathrm{V^{2+}}\) {Unpaired electron = 3}",
    r"\(\mu = \sqrt{n(n+2)}\) B.M."))

q(8, "Redox Reactions",
  p("Identify the process in which change in the oxidation state is five"),
  opts(r"\(\mathrm{MnO_4^- \to Mn^{2+}}\)", r"\(\mathrm{CrO_4^{2-} \to Cr^{3+}}\)", r"\(\mathrm{C_2O_4^{2-} \to 2CO_2}\)",
       r"\(\mathrm{Cr_2O_7^{2-} \to 2Cr^{3+}}\)"),
  ["A"],
  p(r"Mn changes from +7 in \(\mathrm{MnO_4^-}\) to +2 in \(\mathrm{Mn^{2+}}\), a change of +5."))

q(9, "Chemical Bonding and Molecular Structure",
  p(r"Identify the species having one \(\pi\)-bond and maximum number of canonical forms from the following"),
  opts(r"\(\mathrm{CO_3^{2-}}\)", r"\(\mathrm{SO_3}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{SO_2}\)"),
  ["A"],
  p(img(9, 4, (180, 1095, 570, 1195), "three canonical (resonance) structures of the carbonate ion, each with one C=O double bond and two C-O(-) single bonds, the double bond at a different oxygen in each", level=215),
    "3 canonical structures"))

at(5)

q(10, "Biomolecules",
  p("Which one of the following is correct structure for cytosine ?"),
  opts(img(10, 5, (200, 205, 320, 400), "option 1: pyrimidine ring with an NH2 group at carbon 4, a C=O at carbon 2 and an N-H at position 1 (cytosine)", level=215),
       img(10, 5, (412, 205, 598, 400), "option 2: pyrimidine ring with a CH3 group at carbon 5, C=O at carbon 4, N-H at position 3 and a C=O at carbon 2, N-H at position 1 (thymine)", level=215),
       img(10, 5, (628, 245, 822, 400), "option 3: pyrimidine ring with an NH2 group at carbon 5, a ring C=N and a C=O at carbon 2 with N-H at position 1", level=215),
       img(10, 5, (845, 250, 1030, 400), "option 4: pyrimidine ring with a CH3 group at carbon 6, a ring C=N and a C=O at carbon 2 with N-H at position 1", level=215)),
  ["A"],
  p("NCERT Based."))

q(11, "Classification of Elements and Periodicity in Properties",
  p(r"The ionic radii of \(\mathrm{F^-}\) and \(\mathrm{O^{2-}}\) respectively are 1.33 Å and 1.4 Å while the covalent radius of N is 0.74 Å. The correct statement about ionic radius of \(\mathrm{N^{3-}}\) from the following is :",
    "Options"),
  opts(r"It is bigger than \(\mathrm{F^-}\) and N, but smaller than of \(\mathrm{O^{2-}}\)",
       r"It is smaller than \(\mathrm{O^{2-}}\) and \(\mathrm{F^-}\), but bigger than of N",
       r"It is bigger than \(\mathrm{O^{2-}}\) and \(\mathrm{F^-}\)",
       r"It is smaller than \(\mathrm{F^-}\) and N"),
  ["C"],
  p(r"\(\mathrm{F^-}\) = 1.33 Å, N = 0.74 Å, \(\mathrm{O^{2-}}\) = 1.40 Å, \(\mathrm{N^{3-}}\) = 1.46 Å",
    r"Ionic radius of \(\mathrm{N^{3-}}\) is greater than \(\mathrm{F^-}\) and \(\mathrm{O^{2-}}\)",
    r"Size of anion \(\propto\) magnitude of negative charge"))

q(12, "General Principles and Processes of Isolation of Elements",
  p("Match List I with List II : (Both having metallurgical terms)",
    "<strong>List-I</strong>", "(a) Concentration of Ag ore", "(b) Blast furnace", "(c) Blister copper", "(d) Froth floatation method",
    "<strong>List-II</strong>", "(i) Reverberatory furnace", "(ii) Pig iron", r"(iii) Leaching with dilute NaCN solution", "(iv) sulfide ores",
    "Choose the correct answer from the options given below"),
  opts("(a) - (iii), (b) - (iv), (c) - (i), (d) - (ii)", "(a) - (iv), (b) - (iii), (c) - (ii), (d) - (i)",
       "(a) - (iii), (b) - (ii), (c) - (i), (d) - (iv)", "(a) - (iv), (b) - (i), (c) - (iii), (d) - (ii)"),
  ["C"],
  p("NCERT Based"))

at(6)

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"A reaction of benzonitrile with one equivalent \(\mathrm{CH_3MgBr}\) followed by hydrolysis produces a yellow liquid 'P'. The compound 'P' will give positive"),
  opts("Tollen's test", "Iodoform test", "Ninhydrin's test", "Schiff's test"),
  ["B"],
  p(img(13, 6, (170, 260, 860, 410), "benzonitrile, C6H5-C(triple bond)N, with CH3MgBr gives the imine salt C6H5-C(CH3)=NMgBr, which on H3O+ gives acetophenone, C6H5-CO-CH3 (P)", level=215)))

q(14, "Chemical Bonding and Molecular Structure",
  p("In the following the correct bond order sequence is :"),
  opts(r"\(\mathrm{O_2 > O_2^- > O_2^{2-} > O_2^+}\)", r"\(\mathrm{O_2^{2-} > O_2 > O_2^- > O_2}\)",
       r"\(\mathrm{O_2^+ > O_2 > O_2^- > O_2^{2-}}\)", r"\(\mathrm{O_2^+ > O_2^- > O_2^{2-} > O_2}\)"),
  ["C"],
  p("According to Molecular orbital theory",
    r"\(\mathrm{B.O.} = \frac{1}{2}[N_b - N_a]\)",
    r"\(\mathrm{O_2}\) = 2.0", r"\(\mathrm{O_2^+}\) = 2.5", r"\(\mathrm{O_2^-}\) = 1.5", r"\(\mathrm{O_2^{2-}}\) = 1.0"))

q(15, "The s-Block Elements",
  p("Match List I with list II :",
    "<strong>List-I (Elements)</strong>", "(a) Li", "(b) Na", "(c) K", "(d) Cs",
    "<strong>List-II (Properties)</strong>", r"(i) Poor water solubility of \(\mathrm{I^-}\) salt", "(ii) most abundant elements in cell fluid",
    "(iii) bicarbonate salt used in fire extinguisher", "(iv) Carbonate salt decomposes easily on heating",
    "Choose the correct from the options given below"),
  opts("(a) - (i), (b) - (ii), (c) - (iii), (d) - (iv)", "(a) - (iv), (b) - (ii), (c) - (iii), (d) - (i)",
       "(a) - (i), (b) - (ii), (c) - (ii), (d) - (iv)", "(a) - (iv), (b) - (iii), (c) - (ii), (d) - (i)"),
  ["D"],
  p(r"(i) \(\mathrm{Li_2CO_3 \xrightarrow{\Delta} Li_2O + CO_2}\)",
    r"(ii) \(\mathrm{NaHCO_3}\) is used in dry fire extinguishers.",
    "(iii) Potassium has vital role in biological systems.",
    "(iv) CsI is least soluble due to smaller hydration enthalpy of its two ions."))

at(7)

q(16, "Polymers",
  p("A biodegradable polyamide can be made from :"),
  opts("Glycine and aminocaproic acid", "Glycine and isoprene", "Styrene and caproic acid", "Hexamethylene diamine and adipic acid"),
  ["A"],
  p("Nylon 2-Nylon 6 (Polyamide copolymer) is biodegradable polymer.",
    "Its monomer units are : Glycine + Aminocaproic acid",
    r"[\(\mathrm{H_2N-CH_2-COOH + NH_2(CH_2)_5-COOH}\)]",
    "Glycine, Aminocaproic acid"))

q(17, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which among the following is the strongest acid ?"),
  opts(img(17, 7, (200, 490, 285, 560), "option 1: cyclopropene, a three-membered ring with one C=C double bond", level=215),
       img(17, 7, (418, 482, 508, 555), "option 2: toluene, a benzene ring with a methyl group", level=215),
       r"\(\mathrm{CH_3CH_2CH_2CH_3}\)",
       img(17, 7, (845, 488, 940, 580), "option 4: cyclopentadiene, a five-membered ring with two C=C double bonds", level=215)),
  ["D"],
  p(r"Acidic strength \(\propto\) stability of conjugate base."))

q(18, "Amines",
  p("What is the major product \"P\" of the following reaction ?",
    img(18, 7, (180, 755, 700, 845), "1-(aminomethyl)-1-methylcycloheptane, a seven-membered ring carrying CH3 and CH2-NH2 on the same carbon, treated with (i) NaNO2, HCl, 278 K and (ii) H2O gives P (major product)", level=215)),
  opts(img(18, 7, (200, 860, 386, 945), "option 1: the cycloheptane ring carbon carrying OH and CH2-N2(+)Cl(-), a diazonium chloride", level=215),
       img(18, 7, (418, 860, 595, 945), "option 2: the cycloheptane carrying CH3 and CH2-OH", level=215),
       img(18, 7, (632, 865, 785, 945), "option 3: the cycloheptane carrying CH3 and CH2-CH3", level=215),
       img(18, 7, (850, 860, 1020, 945), "option 4: the cycloheptane carrying CH3 and CH2-Cl", level=215)),
  ["B"],
  p(img(18, 7, (180, 988, 740, 1075), "1-(aminomethyl)-1-methylcycloheptane with (i) NaNO2, HCl, 278 K and (ii) H2O gives (1-methylcycloheptyl)methanol, the ring carbon carrying CH3 and CH2-OH", level=215)))

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(19, 7, (190, 1120, 275, 1260), "maleic anhydride: a five-membered ring containing one oxygen atom, with two C=O groups and a C=C double bond between the other two ring carbons", level=215),
    "Maleic anhydride", "Maleic anhydride can be prepared by :", "Options"),
  opts("Treating trans-but-2-enedioic acid with alcohol and acid", "Heating trans-but-2-enedioic acid",
       "Heating cis-but-2-enedioic acid", "Treating cis-but-2-enedioic acid with alcohol and acid"),
  ["C"],
  p(img(19, 8, (175, 340, 430, 480), "maleic acid (cis-but-2-enedioic acid, the two COOH groups on the same side of the C=C) on heating (delta) gives maleic anhydride", level=215)))

at(8)

q(20, "Amines",
  p(r"\(\mathrm{C_6H_5NO_2 \xrightarrow{Sn + HCl} \text{A} \xrightarrow[H^+]{C_6H_5N_2^+Cl^-} P}\) (Yellow coloured compound)",
    "Consider the above reaction, the Product \"P\" is:"),
  opts(img(20, 8, (205, 645, 430, 750), "option 1: azobenzene, two benzene rings joined by N=N, with an NH2 group at the ortho position of the right ring", level=215),
       img(20, 8, (635, 650, 925, 750), "option 2: p-aminoazobenzene, two benzene rings joined by N=N, with an NH2 group at the para position of the right ring", level=215),
       img(20, 8, (205, 780, 410, 895), "option 3: diphenylamine, two benzene rings joined through an N-H", level=215),
       img(20, 8, (635, 780, 890, 895), "option 4: two benzene rings joined by the chain N=N-NH (diazoamino compound)", level=215)),
  ["B"],
  p(img(20, 8, (170, 960, 880, 1100), "nitrobenzene with Sn + HCl gives aniline (A); aniline with benzenediazonium chloride gives p-aminoazobenzene, H2N-C6H4-N=N-C6H5 (P)", level=215)))

at(8)

q(21, "Solutions",
  p(r"When 3.00 g of a substance 'X' is dissolved in 100 g of \(\mathrm{CCl_4}\), it raises the boiling point by 0.60 K. The molar mass of the substance is ____ \(\mathrm{g\ mol^{-1}}\). (Nearest integer)",
    r"[Given \(K_b\) for \(\mathrm{CCl_4}\) is 5.0 K kg \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 250, "tolerance": 0},
  p(r"\(\Delta T_b = K_b\, m\)",
    r"\(= 5 \times \left(\frac{\mathrm{Wt.} \times 1000}{\mathrm{M.M} \times \text{Mass of solvent (g)}}\right)\)",
    r"\(= 5 \times \frac{3 \times 1000}{\mathrm{M.M} \times 100}\)",
    r"\(0.6 = \frac{150}{\mathrm{M.M}}\)",
    r"\(\mathrm{M.M} = \frac{150}{0.6} = 250\) g/mol."),
  note=NUM_NOTE % 1)

at(9)

q(22, "Structure of Atom",
  p(r"An accelerated electron, has a speed of \(5\times10^6\ \mathrm{ms^{-1}}\) with an uncertainty of 0.02%. The uncertainty in finding its location while in motion is \(x\times10^{-9}\) m. The value of x is ____. (Nearest integer)",
    r"[Use mass of electron = \(9.1\times10^{-31}\) Kg, h = \(6.63\times10^{-34}\) Js, \(\pi\) = 3.14]"),
  [],
  {"value": 58, "tolerance": 0},
  p(r"\(\Delta x \cdot \Delta p = \frac{h}{4\pi}\)",
    r"\(\Delta x \cdot m\Delta V = \frac{h}{4\pi}\)",
    r"\(\Delta v = 5\times10^6 \times \frac{0.02}{100}\)",
    r"\(\Delta v \to 1000\) m/s",
    r"\(\Delta x = \frac{h}{4\pi \times m \cdot \Delta V} = \frac{6.63\times10^{-34}}{4\times3.14\times9.1\times10^{-31}\times1000\ \mathrm{m/s}} = 5.8\times10^{-8}\) m \(= 58\times10^{-9}\) m"),
  note=NUM_NOTE % 2 + " The source's working writes the units of the result as \"s\" instead of m; corrected.")

q(23, "Some Basic Concepts of Chemistry",
  p("The number of significant figures in 0.00340 is ____."),
  [],
  {"value": 3, "tolerance": 0},
  p("Number of significant figures in 0.00340 are 3."),
  note=NUM_NOTE % 3)

q(24, "Chemical Kinetics",
  p(r"For a chemical reaction A \(\to\) B, it was found that concentration of B is increased by 0.2 mol \(\mathrm{L^{-1}}\) in 30 min. The average rate of the reaction is ____ \(\times\ 10^{-1}\ \mathrm{mol\ L^{-1}h^{-1}}\). (in nearest integer)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"A \(\longrightarrow\) B",
    r"t = 0: a, 0",
    r"t = 30 min: (a - x), x = 0.2 mol/lit",
    r"Avg. rate \(= \frac{d[B]}{dt} = \frac{0.2\ \mathrm{mol\ L^{-1}}}{0.5\ \mathrm{hours}}\)",
    r"\(\Rightarrow 0.4\ \mathrm{mol\ L^{-1}\,hr^{-1}}\)"),
  note=NUM_NOTE % 4)

q(25, "Equilibrium",
  p(r"Assuming that \(\mathrm{Ba(OH)_2}\) is completely ionised in aqueous solution under the given conditions the concentration of \(\mathrm{H_3O^+}\) ions in 0.005 M aqueous solution of \(\mathrm{Ba(OH)_2}\) at 298 K is ____ \(\times\ 10^{-12}\ \mathrm{mol\ L^{-1}}\). (Nearest integer)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{Ba(OH)_2 \rightleftharpoons Ba^{2+} + 2OH^-}\)",
    r"0.005 M gives 0.005 M \(\mathrm{Ba^{2+}}\) and 0.010 M \(\mathrm{OH^-}\)",
    r"\([\mathrm{OH^-}] = 0.01 = 10^{-2}\) M",
    r"Now \([\mathrm{H^+}][\mathrm{OH^-}] = K_w\)",
    r"\([\mathrm{H_3O^+}] = \frac{K_w}{[\mathrm{OH^-}]} = \frac{10^{-14}}{10^{-2}} = 10^{-12}\ \mathrm{M} = 1\times10^{-12}\) M"),
  note=NUM_NOTE % 5)

at(10)

q(26, "Hydrocarbons",
  p(img(26, 10, (170, 840, 545, 950), "trans-but-2-ene (H3C and H on opposite ends of the double bond, CH3 groups on opposite sides) plus Br2 in CCl4 gives product P", level=215),
    "Consider the above chemical reaction. The total number of stereoisomers possible for product 'P' is ____."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(26, 10, (170, 1105, 770, 1275), "trans-but-2-ene with Br2 in CCl4 (anti addition) gives 2,3-dibromobutane as a racemic mixture of two enantiomers, drawn as Fischer projections: one with H, Br on the top carbon and Br, H on the bottom carbon, and its mirror image", level=215)),
  note=NUM_NOTE % 6)

at(11)

q(27, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.8 g of an organic compound was analysed by Kjeldahl's method for the estimation of nitrogen. If the percentage of nitrogen in the compound was found to be 42%, then ____ mL of 1M \(\mathrm{H_2SO_4}\) would have been neutralized by the ammonia evolved during the analysis."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\%\ \mathrm{N} = \frac{1.4\ N V}{W}\)",
    r"\(42 = \frac{1.4 \times (1\times2) \times V}{0.8}\)",
    r"V = 12 ml"),
  note=NUM_NOTE % 7)

q(28, "States of Matter",
  p(r"An LPG cylinder contains gas at a pressure of 300 kPa at \(27^\circ\)C. The cylinder can withstand the pressure of \(1.2\times10^6\) Pa. The room in which the cylinder is kept catches fire. The minimum temperature at which the bursting of cylinder will take place is ____ \(^\circ\)C. (Nearest integer)"),
  [],
  {"value": 927, "tolerance": 0},
  p(r"\(P_1 = 300\) kPa \(= 3\times10^5\) Pa = 3 bar &amp; \(T_1 = 300\) K",
    r"Maximum that can withstand by cylinder \(= 12\times10^5\) Pa = 12 bar",
    r"\(\frac{P_1}{T_1} = \frac{P_2}{T_2}\)",
    r"\(\Rightarrow \frac{3}{300} = \frac{12}{T_2}\)",
    r"\(\Rightarrow T_2 = \frac{300\times12}{3} = 1200\) K",
    r"\(\Rightarrow T_2 = (1200 - 273)\) K \(= 927^\circ\)C",
    "Ans. 927"),
  note=NUM_NOTE % 8)

q(29, "Thermodynamics",
  p(r"A system does 200 J of work and at the same time absorbs 150 J of heat. The magnitude of the change in internal energy is ____ J. (Nearest integer)"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"q = 150 Joules", r"W = -200 Joules",
    r"\(\Delta E = q + w\) (First law of thermodynamics)",
    r"\(\Delta E = 150 + (-200)\)", r"\(\Delta E = -50\) Joule"),
  note=NUM_NOTE % 9)

q(30, "Structure of Atom",
  p(r"Number of electrons present in 4f orbital of \(\mathrm{Ho^{3+}}\) ion is ____. (Given Atomic No. of Ho = 67)"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Holmium (Z = 67) : \(\mathrm{4f^{11},\ 6s^2}\)", r"\(\mathrm{Ho^{3+}}\) : \(\mathrm{4f^{10}}\)"),
  note=NUM_NOTE % 10)

paper.save()
