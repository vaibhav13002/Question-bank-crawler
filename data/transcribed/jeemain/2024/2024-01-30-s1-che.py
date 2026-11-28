"""30 Jan 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(31, "Haloalkanes and Haloarenes",
  p("Example of vinylic halide is"),
  opts(img(31, 10, (212, 262, 340, 360), "halobenzene (X on benzene ring)"),
       img(31, 10, (645, 268, 785, 360), "cyclohexane with exocyclic C=CHX (halomethylenecyclohexane)"),
       img(31, 10, (212, 360, 300, 487), "3-halocyclohexene (X on carbon next to the ring C=C)"),
       img(31, 10, (645, 390, 805, 487), "1-(halomethyl)cyclohexene (CH2X on the ring double-bond carbon)")),
  ["B"],
  p(img(31, 10, (185, 515, 309, 602), "cyclohexylidene-methyl halide, C=CHX"),
    "vinylic halide",
    img(31, 10, (185, 605, 450, 730), "3-halocyclohexene and 1-(halomethyl)cyclohexene"),
    "are allylic halide."))

q(32, "Practical Chemistry",
  p("Given below are two statements.",
    r"<strong>Statement (I) :</strong> The gas liberated on warming a salt with dil \(\mathrm{H_2SO_4}\), turns a piece of paper dipped in lead acetate into black, it is a confirmatory test for sulphide ion.",
    r"<strong>Statement (II) :</strong> In statement-I the colour of paper turns black because of formation of lead sulphite.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true"),
  ["B"],
  p(r"\(\mathrm{H_2S}\) turns \(\mathrm{Pb(CH_3COO)_2}\) black.",
    r"\(\mathrm{Pb(CH_3COO)_2 + H_2S \longrightarrow \underset{Black}{PbS} + 2CH_3COOH}\)",
    "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false."))

q(33, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(33, 10, (185, 1103, 570, 1222), "benzoyl chloride with H2, Pd-BaSO4 gives benzaldehyde"),
    "This reduction reaction is known as"),
  opts("Etard reduction", "Wolff-Kishner reduction", "Stephen reduction", "Rosenmund reduction"),
  ["D"],
  p(r"\(\mathrm{C_6H_5COCl \xrightarrow{H_2/Pd/BaSO_4} C_6H_5CHO}\)",
    "Rosenmund's reduction convert acid halides to aldehydes."))

at(11)

q(34, "Amines",
  p("The final product A, formed in the following multistep reaction sequence is",
    img(34, 11, (185, 134, 580, 232), "bromobenzene; (i) Mg, ether then CO2, H+ (ii) NH3, heat (iii) Br2, NaOH gives A")),
  opts(img(34, 11, (215, 252, 365, 345), "aniline"),
       img(34, 11, (428, 235, 600, 345), "benzamide"),
       img(34, 11, (645, 235, 800, 345), "benzoic acid"),
       img(34, 11, (843, 235, 995, 345), "benzoyl bromide")),
  ["A"],
  p(r"\(\mathrm{C_6H_5Br \xrightarrow[CO_2,\ H^+]{Mg,\ ether} C_6H_5COOH \xrightarrow{NH_3,\ \Delta} C_6H_5CONH_2}\)",
    r"\(\mathrm{C_6H_5CONH_2 \xrightarrow{Br_2,\ NaOH} \underset{Aniline}{C_6H_5NH_2}}\)"))

q(35, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the given reactions, identify the reagent A and reagent B.",
    img(35, 11, (185, 518, 662, 752), "toluene with 'A' + (CH3CO)2O at 273-283 K gives an intermediate, then H3O+, heat gives benzaldehyde; toluene with 'B' + CS2 gives an intermediate, then H3O+ gives benzaldehyde")),
  opts(r"A-\(\mathrm{CrO_2Cl_2}\), B-\(\mathrm{CrO_3}\)", r"A-\(\mathrm{CrO_3}\), B-\(\mathrm{CrO_2Cl_2}\)",
       r"A-\(\mathrm{CrO_2Cl_2}\), B-\(\mathrm{CrO_2Cl_2}\)", r"A-\(\mathrm{CrO_3}\), B-\(\mathrm{CrO_3}\)"),
  ["B"],
  p(img(35, 11, (185, 845, 560, 1088), "toluene with CrO3, (CH3CO)2O then H3O+, heat gives benzaldehyde; toluene with CrO2Cl2, CS2 then H3O+ gives benzaldehyde"),
    r"A = \(\mathrm{CrO_3}\)",
    r"B = \(\mathrm{CrO_2Cl_2}\)"))

q(36, "The d- and f-Block Elements",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I<br>Species</th><th colspan='2'>List-II<br>Electronic distribution</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{Cr^{+2}}\)</td><td>(I)</td><td>3d<sup>8</sup></td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{Mn^{+}}\)</td><td>(II)</td><td>3d<sup>3</sup>4s<sup>1</sup></td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{Ni^{+2}}\)</td><td>(III)</td><td>3d<sup>4</sup></td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{V^{+}}\)</td><td>(IV)</td><td>3d<sup>5</sup>4s<sup>1</sup></td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)",
       "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)"),
  ["B"],
  p(r"\(\mathrm{Cr^{+2}}\) = 3d<sup>4</sup>",
    r"\(\mathrm{Mn^{+}}\) = 3d<sup>5</sup>4s<sup>1</sup>",
    r"\(\mathrm{Ni^{+2}}\) = 3d<sup>8</sup>",
    r"\(\mathrm{V^{+}}\) = 3d<sup>3</sup>4s<sup>1</sup>"))

at(12)

q(37, "The d- and f-Block Elements",
  p("Diamagnetic Lanthanoid ions are"),
  opts(r"\(\mathrm{Nd^{3+}}\) & \(\mathrm{Ce^{4+}}\)", r"\(\mathrm{La^{3+}}\) & \(\mathrm{Ce^{4+}}\)",
       r"\(\mathrm{Nd^{3+}}\) & \(\mathrm{Eu^{3+}}\)", r"\(\mathrm{Lu^{3+}}\) & \(\mathrm{Eu^{3+}}\)"),
  ["B"],
  p(r"\(\mathrm{La^{+3}}\) = 4f<sup>0</sup>",
    r"\(\mathrm{Ce^{+4}}\) = 4f<sup>0</sup>",
    "Diamagnetic"))

q(38, "Biomolecules",
  p("Sugar which does not give reddish brown precipitate with Fehling's reagent, is"),
  opts("Maltose", "Glucose", "Lactose", "Sucrose"),
  ["D"],
  p("Aldehyde (carbonyl) group is not free in sucrose."))

q(39, "Chemical Bonding and Molecular Structure",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I<br>Molecule</th><th colspan='2'>List-II<br>Shape</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{BrF_5}\)</td><td>(I)</td><td>T-shape</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{H_2O}\)</td><td>(II)</td><td>See saw</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{ClF_3}\)</td><td>(III)</td><td>Bent</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{SF_4}\)</td><td>(IV)</td><td>Square pyramidal</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below"),
  opts("(A)-(I), (B)-(II), (C)-(IV), (D)-(III)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"),
  ["D"],
  p(r"\(\mathrm{BrF_5}\)",
    r"Electron pair \(= \frac{7+5}{2} = 6\)",
    img(39, 12, (185, 912, 309, 1062), "square pyramidal BrF5 with one lone pair on Br"),
    "square pyramidal",
    img(39, 12, (185, 1078, 380, 1155), "bent H2O with two lone pairs on O"),
    r"\(\mathrm{H_2O}\) Bent",
    r"\(\mathrm{ClF_3}\) e<sup>–</sup> pair \(= \frac{7+3}{2} = 5\)",
    img(39, 12, (185, 1240, 375, 1402), "T-shaped ClF3 with two lone pairs on Cl"),
    "T-shape",
    r"\(\mathrm{SF_4}\) e<sup>–</sup> pair \(= \frac{6+4}{2} = 5\)",
    img(39, 13, (380, 108, 530, 240), "see-saw SF4 with one equatorial lone pair on S"),
    "See saw"))

at(13)

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Structure of 4-Methylpent-2-enal is"),
  opts(img(40, 13, (215, 312, 475, 418), "CH3-CH2-C(CH3)=CH-CHO"),
       img(40, 13, (532, 312, 800, 418), "CH3-CH(CH3)-CH=CH-CHO"),
       img(40, 13, (214, 418, 462, 518), "H2C=CH-CH(CH3)-CH2-CHO"),
       img(40, 13, (522, 418, 782, 520), "CH3-CH2-CH=C(CH3)-CHO")),
  ["B"],
  p(img(40, 13, (185, 543, 450, 642), "numbered chain: C5H3-C4H(CH3)-C3H=C2H-C1HO"),
    "4-Methylpent-2-enal"))

q(41, "Hydrocarbons",
  p("Compound A formed in the following reaction reacts with B gives the product C. Find out A and B.",
    r"\(\mathrm{CH_3-C\equiv CH + Na \longrightarrow A \xrightarrow{B} \underset{(C)}{CH_3-C\equiv C-CH_2-CH_2-CH_3} + NaBr}\)"),
  opts(r"A = \(\mathrm{CH_3-C\equiv \overset{-}{C}\overset{+}{N}a}\), B = \(\mathrm{CH_3-CH_2-CH_2-Br}\)",
       r"A = \(\mathrm{CH_3-C\equiv \overset{-}{C}\overset{+}{N}a}\), B = \(\mathrm{CH_3-CH_2-CH_3}\)",
       r"A = \(\mathrm{CH_3-CH_2-CH_3}\), B = \(\mathrm{CH_3-C\equiv CH}\)",
       r"A = \(\mathrm{CH_3-CH=CH_2}\), B = \(\mathrm{CH_3-CH_2-CH_2-Br}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3-C\equiv CH \xrightarrow{Na} \underset{(A)}{CH_3-C\equiv C^-Na^+}}\)",
    r"\(\mathrm{CH_3-C\equiv C^-Na^+ + \underset{(B)}{CH_3CH_2CH_2Br} \longrightarrow CH_3-C\equiv C-CH_2CH_2CH_3}\)"))

q(42, "Coordination Compounds",
  p("Choose the correct statements from the following :",
    "(A) Ethane-1, 2-diamine is a chelating ligand.",
    "(B) Metallic aluminium is produced by electrolysis of aluminium oxide in presence of cryolite.",
    "(C) Cyanide ion is used as ligand for leaching of silver",
    "(D) Phosphine act as a ligand in Wilkinson catalyst.",
    r"(E) The stability constants of \(\mathrm{Ca^{2+}}\) and \(\mathrm{Mg^{2+}}\) are similar with EDTA complexes.",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(C), (D), (E) only", "(A), (B), (C) only", "(A), (D), (E) only", "(B), (C), (E) only"),
  ["B"],
  p(r"(A) \(\mathrm{H_2N-CH_2-CH_2-NH_2}\) is a chelating ligand.",
    r"(B) Aluminium is extracted by electrolysis of \(\mathrm{Al_2O_3}\) in the presence of cryolite.",
    r"(C) Cyanide ion form complex with silver \(\mathrm{Ag_2S + CN^- \longrightarrow [Ag(CN)_2]^-}\)",
    "(A), (B) and (C) are true."))

at(14)

q(43, "Structure of Atom",
  p("Given below are two statements",
    "<strong>Statement (I)</strong> : The orbitals having same energy are called as degenerate orbitals.",
    "<strong>Statement (II)</strong> : In hydrogen atom, 3p and 3d orbitals are not degenerate orbitals.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true"),
  ["C"],
  p("In hydrogen 3s, 3p and 3d orbitals have same energy."))

q(44, "Haloalkanes and Haloarenes",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A)</strong> : \(\mathrm{CH_2=CH-CH_2-Cl}\) is an example of allyl halide.",
    "<strong>Reason (R)</strong> : Allyl halides are the compounds in which the halogen atom is attached to sp<sup>2</sup> hybridised carbon atom.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>"),
  ["C"],
  p(r"\(\mathrm{CH_2=CH-\overset{sp^3}{CH_2}-Cl}\) is allyl halide.",
    "Halogen is attached to sp<sup>3</sup> hybridised carbon in allyl halide."))

q(45, "Amines",
  p("Following is a confirmatory test for aromatic primary amines. Identify reagent (A) and (B).",
    img(45, 14, (185, 625, 625, 745), "aniline with reagent A gives benzenediazonium chloride, which with B and NaOH gives a scarlet red dye")),
  opts(r"A = \(\mathrm{HNO_3/H_2SO_4}\); B =" + " " + img(45, 14, (410, 742, 520, 818), "phenol"),
       r"A = \(\mathrm{NaNO_2 + HCl}\), 0 – 5°C; B =" + " " + img(45, 14, (493, 815, 610, 895), "aniline"),
       r"A = \(\mathrm{NaNO_2 + HCl}\), 0 – 5°C; B =" + " " + img(45, 14, (493, 895, 610, 997), "1-naphthol"),
       r"A = \(\mathrm{NaNO_2 + HCl}\), 0 – 5°C; B =" + " " + img(45, 14, (495, 997, 655, 1077), "2-naphthol")),
  ["D"],
  p(img(45, 14, (185, 1120, 570, 1402), "aniline with NaNO2, HCl at 0-5 C gives benzenediazonium chloride; with beta-naphthol and NaOH it gives 1-phenylazo-2-naphthol (scarlet red dye) + HCl")))

at(15)

q(46, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The Lassaigne's extract is boiled with dil. \(\mathrm{HNO_3}\) before testing for halogens because,"),
  opts(r"Silver halides are soluble in \(\mathrm{HNO_3}\)", r"\(\mathrm{Ag_2S}\) is soluble in \(\mathrm{HNO_3}\)",
       r"\(\mathrm{Na_2S}\) and NaCN are decomposed by \(\mathrm{HNO_3}\)", r"AgCN is soluble in \(\mathrm{HNO_3}\)"),
  ["C"],
  p(r"The Lassaigne's extract is boiled with dil. \(\mathrm{HNO_3}\) because it decomposes \(\mathrm{Na_2S}\) and NaCN, if formed",
    r"\(\mathrm{NaCN + HNO_3 \longrightarrow NaNO_3 + HCN\uparrow}\)",
    r"\(\mathrm{Na_2S + 2HNO_3 \longrightarrow 2NaNO_3 + H_2S}\)"))

q(47, "The p-Block Elements",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A) :</strong> There is a considerable increase in covalent radius from N to P. However from As to Bi only a small increase in covalent radius is observed.",
    "<strong>Reason (R) :</strong> Covalent and ionic radii in a particular oxidation state increases down the group.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true"),
  ["A"],
  p("There is considerable increase in covalent radius from N to P. However from As to Bi increment in covalent radii is very small due to presence of <i>d</i> and <i>f</i> orbital electron results in increase in effective nuclear charge.",
    "Covalent and ionic radius at particular oxidation state generally increases down the group, due to increase in shell number."))

q(48, "The p-Block Elements",
  p("Aluminium chloride in acidified aqueous solution forms an ion having geometry"),
  opts("Octahedral", "Tetrahedral", "Square planar", "Trigonal bipyramidal"),
  ["A"],
  p(r"\(\mathrm{AlCl_3 \xrightarrow[Aq.\ solution]{Acidified} [Al(H_2O)_6]^{3+}}\)",
    r"Hybridisation of \(\mathrm{Al^{+3}}\) in \(\mathrm{[Al(H_2O)_6]^{3+}}\) is sp<sup>3</sup>d<sup>2</sup> and geometry is octahedral.",
    img(48, 15, (185, 940, 412, 1148), "octahedral [Al(H2O)6]3+ with six H2O ligands around Al")))

q(49, "Solutions",
  p("What happens to freezing point of benzene when small quantity of naphthalene is added to benzene?"),
  opts("First decreases and then increases", "Increases", "Decreases", "Remains unchanged"),
  ["C"],
  p("When small quantity of naphthalene is added to benzene freezing point decreases due to decrease in vapour pressure of solution."))

at(16)

q(50, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following molecule/species is most stable?"),
  opts(img(50, 16, (218, 142, 308, 236), "cyclopropenyl cation"),
       img(50, 16, (432, 142, 515, 236), "cyclopentadienyl cation"),
       img(50, 16, (645, 152, 735, 236), "cyclopropenyl anion (lone pair)"),
       img(50, 16, (860, 140, 948, 236), "cyclohexa-1,3-diene")),
  ["A"],
  p("The compound cyclopropenium ion is most stable, because it is an aromatic compound",
    img(50, 16, (185, 296, 272, 390), "cyclopropenyl cation"), r"\(\Rightarrow\) Aromatic",
    img(50, 16, (185, 396, 268, 490), "cyclopentadienyl cation"), r"\(\Rightarrow\) Anti aromatic",
    img(50, 16, (185, 506, 272, 594), "cyclopropenyl anion"), r"\(\Rightarrow\) Anti aromatic",
    img(50, 16, (185, 594, 268, 688), "cyclohexa-1,3-diene"), r"\(\Rightarrow\) Non aromatic"))

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"On a thin layer chromatographic plate, an organic compound moved by 3.5 cm, while the solvent moved by 5 cm. The retardation factor of the organic compound is _______ \(\times 10^{-1}\)."),
  [], {"value": 7, "tolerance": 0},
  p(r"Retardation factor \(= \frac{\text{Distance travelled by solute}}{\text{Distance travelled by solvent}}\)",
    r"\(R_f = \frac{3.5}{5} = 0.7\)",
    r"\(= 7 \times 10^{-1}\)",
    "Ans = 7"))

q(52, "Redox Reactions",
  p(r"\(\mathrm{2MnO_4^- + bI^- + cH_2O \rightarrow xI_2 + yMnO_2 + z\overline{O}H}\)",
    "If the above equation is balanced with integer coefficients, the value of z is _________."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{2MnO_4^- + bI^- + cH_2O \rightarrow xI_2 + yMnO_2 + z\overline{O}H}\)",
    "Balanced chemical reaction is",
    r"\(\mathrm{2MnO_4^{\ominus} + 6I^{\ominus} + 4H_2O \longrightarrow 3I_2 + 2MnO_2 + 8OH^{\ominus}}\)",
    "z = 8"))

q(53, "Some Basic Concepts of Chemistry",
  p(r"0.05 cm thick coating of silver is deposited on a plate of 0.05 m<sup>2</sup> area. The number of silver atoms deposited on plate are _______ \(\times 10^{23}\). (At mass Ag = 108, d = 7.9 g cm<sup>–3</sup>)"),
  [], {"value": 11, "tolerance": 0},
  p("Given density of silver coating = 7.9 g/cm<sup>3</sup>",
    r"Volume of silver coating \(= 0.05 \times 10^4\) cm<sup>2</sup> \(\times\) 0.05 cm = 25 cm<sup>3</sup>",
    r"\(d = \frac{\text{Mass of silver coating}}{\text{Volume of silver coating}}\)",
    r"\(7.9 = \frac{\text{Mass of silver coating}}{25\ \text{cm}^3}\)",
    r"Mass of silver coating \(= 7.9 \times 25\) g = 197.5 g",
    r"Moles of silver coating \(= \frac{197.5}{108} = 1.83\) mol",
    r"Atoms of silver \(= 1.83 \times 6.022 \times 10^{23} = 11.02 \times 10^{23}\)",
    "Ans = 11"))

at(17)

q(54, "Thermodynamics",
  p(img(54, 17, (392, 472, 692, 692), "V (dm3) against P (kPa): A at (10, 10), B at (10, 30), C at (30, 10); cycle A to B (vertical), B to C (straight line), C to A (horizontal)"),
    r"An ideal gas undergoes a cyclic transformation starting from the point A and coming back to the same point by tracing the path A \(\rightarrow\) B \(\rightarrow\) C \(\rightarrow\) A as shown in the diagram above. The total work done in the process is ______ J."),
  [], {"value": 200, "tolerance": 0},
  p("Work done = Area under curve",
    r"Work done \(= \frac{1}{2} \times AC \times AB\)",
    "1 dm<sup>3</sup> = 0.001 m<sup>3</sup>",
    "AB = 20 dm<sup>3</sup> = 0.02 m<sup>3</sup>",
    "1 kPa = 1000 Nm<sup>–2</sup>",
    "20 kPa = 20000 Nm<sup>–2</sup>",
    r"Work done \(= \frac{1}{2} \times 0.02 \times 20000\) J = 200 J"),
  note="Checked: enclosed area = 1/2 x 20 kPa x 20 dm3 = 200 J (net work done on the gas; by the gas it is -200 J for this sense of the cycle)")

q(55, "Some Basic Concepts of Chemistry",
  p(r"The mass of sodium acetate (\(\mathrm{CH_3COONa}\)) required to prepare 250 mL of 0.35 M aqueous solution is _____ g. (Molar mass of \(\mathrm{CH_3COONa}\) is 82.02 g mol<sup>–1</sup>)"),
  [], {"value": 7, "tolerance": 0},
  p("Given volume of solution = 250 mL",
    r"Molarity of solution of \(\mathrm{CH_3COONa}\) = 0.35 M",
    r"Molarity \(= \frac{\text{Moles of CH}_3\text{COONa}}{\text{Volume of solution (in mL)}} \times 1000\)",
    r"\(0.35 = \frac{\text{Moles of CH}_3\text{COONa}}{250} \times 1000\)",
    r"Moles of \(\mathrm{CH_3COONa} = \frac{0.35 \times 250}{1000} = 0.0875\) mol",
    r"Mass of \(\mathrm{CH_3COONa} = 0.0875 \times 82.02\) g = 7.18 g"))

at(18)

q(56, "Classification of Elements and Periodicity in Properties",
  p("If IUPAC name of an element is “Unununnium” then the element belongs to n<sup>th</sup> group of Periodic table. The value of n is _____."),
  [], {"value": 11, "tolerance": 0},
  p("IUPAC name given is Unununnium",
    "un = 1", "un = 1", "un = 1",
    "Atomic number is 111 belongs to group 11<sup>th</sup>."))

q(57, "Aldehydes, Ketones and Carboxylic Acids",
  p("The compound formed by the reaction of ethanal with semicarbazide contains ______ number of nitrogen atoms."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{\underset{Ethanal}{CH_3-CO-H} + \underset{Semicarbazide}{H_2N-NH-CO-NH_2} \longrightarrow \underset{Semicarbazone}{CH_3-CH=N-NH-CO-NH_2}}\)",
    "When ethanal reacts with semicarbazide, semi carbazone is formed via condensation, number of nitrogen atoms present in product is 3."))

q(58, "Chemical Bonding and Molecular Structure",
  p("The total number of molecular orbitals from 2s and 2p atomic orbitals of a diatomic molecule is _____."),
  [], {"value": 8, "tolerance": 0},
  p(r"2s – 2s combine to form two molecular orbitals \(\sigma_{2s}\) and \(\sigma^*_{2s}\)",
    "2p – 2p combine to form 6 molecular orbital",
    r"\(\sigma_{2p_z}, \sigma^*_{2p_z}, \pi_{2p_x}, \pi_{2p_y}, \pi^*_{2p_x}, \pi^*_{2p_y}\)",
    "Total molecular orbitals formed are 6 + 2 = 8"))

q(59, "Chemical Kinetics",
  p(r"The rate of First order reaction is 0.04 mol L<sup>–1</sup> s<sup>–1</sup> at 10 minutes and 0.03 mol L<sup>–1</sup> s<sup>–1</sup> at 20 minutes after initiation. Half life of the reaction is ______ minutes. (Given log2 = 0.3010, log3 = 0.4771)"),
  [], {"value": 24, "tolerance": 0},
  p("Rate of first order reaction = 0.04 mol L<sup>–1</sup>s<sup>–1</sup> at time = 10 min",
    "Rate of first order reaction = 0.03 mol L<sup>–1</sup>s<sup>–1</sup> at time = 20 min",
    r"\(r_1\) = 0.04 mol L<sup>–1</sup>s<sup>–1</sup>",
    r"\(r_2\) = 0.03 mol L<sup>–1</sup>s<sup>–1</sup>",
    r"\(t_1\) = 10 min",
    r"\(t_2\) = 20 min",
    r"\(k = \frac{2.303}{t_2 - t_1}\log\frac{r_1}{r_2}\)",
    r"\(k = \frac{2.303}{10}\log\frac{0.04}{0.03}\)",
    "k = 0.02876 min<sup>–1</sup>",
    r"\(t_{1/2} = \frac{0.693}{k} = \frac{0.693}{0.02876} = 24.09\)",
    r"\(\approx\) 24 min"))

q(60, "Equilibrium",
  p(r"The pH at which \(\mathrm{Mg(OH)_2}\) [\(K_{sp} = 1 \times 10^{-11}\)] begins to precipitate from a solution containing 0.10 M \(\mathrm{Mg^{2+}}\) ions is ______."),
  [], {"value": 9, "tolerance": 0},
  p(r"\(\mathrm{Mg(OH)_2(s) \rightleftharpoons Mg^{+2}(aq) + 2OH^{\ominus}(aq)}\)",
    r"At limiting condition, for precipitation to be start \(K_{sp} = Q_{sp}\)",
    r"\(K_{sp} = [\mathrm{Mg^{+2}}][\mathrm{OH^-}]^2\)",
    r"\(1 \times 10^{-11} = [0.1][\mathrm{OH^-}]^2\)",
    r"\([\mathrm{OH^-}]^2 = \frac{10^{-11}}{0.1}\)",
    r"\(10^{-10} = [\mathrm{OH^-}]^2\)",
    r"\([\mathrm{OH^-}] = 10^{-5}\) M",
    r"pOH = –log [\(\mathrm{OH^-}\)] = 5",
    "pH = 14 – 5 = 9"))

paper.save()
