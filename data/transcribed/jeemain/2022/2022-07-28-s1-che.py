"""28 Jul 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-28-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Structure of Atom",
  p("Identify the incorrect statement from the following."),
  opts("A circular path around the nucleus in which an electron moves is proposed as Bohr's orbit.",
       r"An orbital is the one electron wave function (\(\psi\)) in an atom.",
       "The existence of Bohr's orbits is supported by hydrogen spectrum.",
       r"Atomic orbital is characterised by the quantum numbers n and \(l\) only."),
  ["D"],
  p(r"An orbital is represented by only n, \(\ell\), m.", "Bohr model fails for explanation of the details of hydrogen atom spectrum."))

q(2, "Thermodynamics",
  p("Which of the following relation is not correct ?"),
  opts(r"\(\Delta H = \Delta U - P\Delta V\)", r"\(\Delta U = q + W\)",
       r"\(\Delta S_{sys} + \Delta S_{surr} \geq 0\)", r"\(\Delta G = \Delta H - T\Delta S\)"),
  ["A"],
  p(r"\(\Delta H = \Delta U + P\Delta V\)"))

q(3, "Electrochemistry",
  p("Match List - I with List - II.",
    "<strong>List - I</strong>",
    r"(A) \(\mathrm{Cd(s) + 2Ni(OH)_3(s) \rightarrow CdO(s) + 2Ni(OH)_2(s) + H_2O(l)}\)",
    r"(B) \(\mathrm{Zn(Hg) + HgO(s) \rightarrow ZnO(s) + Hg(l)}\)",
    r"(C) \(\mathrm{2PbSO_4(s) + 2H_2O(l) \rightarrow Pb(s) + PbO_2(s) + 2H_2SO_4(aq)}\)",
    r"(D) \(\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(l)}\)",
    "<strong>List - II</strong>",
    "(I) Primary battery", "(II) Discharging of secondary battery", "(III) Fuel cell", "(IV) Charging of secondary battery",
    "Choose the correct answer from the options given below :"),
  opts("(A) - (I), (B) - (II), (C) - (III), (D) - (IV)", "(A) - (IV), (B) - (I), (C) - (II), (D) - (III)",
       "(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)"),
  ["C"],
  p(r"\(\mathrm{Zn(Hg) + HgO(s) \longrightarrow ZnO(s) + Hg(l)}\) - Primary cell",
    r"\(\mathrm{Pb(s) + PbO_2(s) + 2H_2SO_4(aq) \longrightarrow 2PbSO_4(s) + 2H_2O(l)}\) - discharging reaction of Secondary cell",
    r"\(\mathrm{2H_2(g) + O_2(g) \longrightarrow 2H_2O(l)}\) - Fuel cell",
    r"\(\mathrm{Cd(s) + 2Ni(OH)_3(s) \longrightarrow CdO(s) + 2Ni(OH)_2(s) + H_2O(l)}\) - Secondary cell"))

at(3)

q(4, "Surface Chemistry",
  p("Match List - I with List - II.",
    "<strong>List - I (Reaction)</strong>",
    r"(A) \(\mathrm{4NH_3(g) + 5O_2(g) \rightarrow 4NO(g) + 6H_2O(g)}\)",
    r"(B) \(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)",
    r"(C) \(\mathrm{C_{12}H_{22}O_{11}(aq) + H_2O(l) \rightarrow C_6H_{12}O_6 + C_6H_{12}O_6}\) (Glucose, Fructose)",
    r"(D) \(\mathrm{2SO_2(g) + O_2(g) \rightarrow 2SO_3(g)}\)",
    "<strong>List - II (Catalyst)</strong>",
    r"(I) \(\mathrm{NO(g)}\)", r"(II) \(\mathrm{H_2SO_4(l)}\)", "(III) Pt(s)", "(IV) Fe(s)",
    "Choose the correct answer from the options given below :"),
  opts("(A) - (II), (B) - (III), (C) - (I), (D) - (IV)", "(A) - (III), (B) - (II), (C) - (I), (D) - (IV)",
       "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)", "(A) - (III), (B) - (II), (C) - (IV), (D) - (I)"),
  ["C"],
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \xrightarrow{Fe(s)} 2NH_3(g)}\)",
    r"\(\mathrm{2SO_2 + O_2 \xrightarrow{Pt} 2SO_3}\)",
    r"\(\mathrm{4NH_3(g) + 5O_2(g) \xrightarrow{Pt(s)} 4NO(g) + 6H_2O(g)}\)",
    r"\(\mathrm{C_{12}H_{22}O_{11}(aq) + H_2O(l) \xrightarrow{H_2SO_4(l)} C_6H_{12}O_6(aq) + C_6H_{12}O_6(aq)}\) (solution; glucose and fructose, solution)"))

q(5, "Classification of Elements and Periodicity in Properties",
  p("In which of the following pairs, electron gain enthalpies of constituent elements are nearly the same or identical ?",
    "(A) Rb and Cs", "(B) Na and K", "(C) Ar and Kr", "(D) I and At",
    "Choose the correct answer from the options given below :"),
  opts("(A) and (B) only", "(B) and (C) only", "(A) and (C) only", "(C) and (D) only"),
  ["C"],
  p(img(5, 4, (170, 395, 800, 490), "table of electron gain enthalpy (kJ/mole): Rb 46, Cs 46, At 233, I 296, Kr -96, Ar -96, Na 53, K 48", level=215)))

at(4)

q(6, "General Principles and Processes of Isolation of Elements",
  p("Which of the reaction is suitable for concentrating ore by leaching process ?"),
  opts(r"\(\mathrm{2Cu_2S + 3O_2 \rightarrow 2Cu_2O + 2SO_2}\)",
       r"\(\mathrm{Fe_3O_4 + CO \rightarrow 3FeO + CO_2}\)",
       r"\(\mathrm{Al_2O_3 + 2NaOH + 3H_2O \rightarrow 2Na[Al(OH)_4]}\)",
       r"\(\mathrm{Al_2O_3 + 6Mg \rightarrow 6MgO + 4Al}\)"),
  ["C"],
  p(r"(A) \(\mathrm{2Cu_2S + 3O_2 \rightarrow 2Cu_2O + 2SO_2}\): Roasting",
    r"(B) \(\mathrm{Fe_3O_4 + CO \rightarrow 3FeO + CO_2}\): Reduction by CO",
    r"(C) \(\mathrm{Al_2O_3 + 2NaOH + 3H_2O \rightarrow 2Na[Al(OH)_4]}\): Leaching",
    r"(D) \(\mathrm{Al_2O_3 + 6Mg \rightarrow 6MgO + 4Al}\): Thermite reaction"))

q(7, "Hydrogen",
  p("The metal salts formed during softening of hardwater using Clark's method are :"),
  opts(r"\(\mathrm{Ca(OH)_2}\) and \(\mathrm{Mg(OH)_2}\)", r"\(\mathrm{CaCO_3}\) and \(\mathrm{Mg(OH)_2}\)",
       r"\(\mathrm{Ca(OH)_2}\) and \(\mathrm{MgCO_3}\)", r"\(\mathrm{CaCO_3}\) and \(\mathrm{MgCO_3}\)"),
  ["B"],
  p("Clark method",
    r"\(\mathrm{Ca(HCO_3)_2 + Ca(OH)_2 \rightarrow 2CaCO_3 + 2H_2O}\)",
    r"\(\mathrm{Mg(HCO_3)_2 + 2Ca(OH)_2 \rightarrow 2CaCO_3 + Mg(OH)_2 + 2H_2O}\)"))

at(5)

q(8, "The s-Block Elements",
  p("Which of the following statement is incorrect ?"),
  opts("Low solubility of LiF in water is due to its small hydration enthalpy.",
       r"\(\mathrm{KO_2}\) is paramagnetic.",
       "Solution of sodium in liquid ammonia is conducting in nature.",
       "Sodium metal has higher density than potassium metal."),
  ["A"],
  p("LiF is less soluble in water due to high value of lattice energy."))

q(9, "The p-Block Elements",
  p("Match List - I with List - II, match the gas evolved during each reaction.",
    "<strong>List - I</strong>",
    r"(A) \(\mathrm{(NH_4)_2Cr_2O_7 \xrightarrow{\Delta}}\)",
    r"(B) \(\mathrm{KMnO_4 + HCl \rightarrow}\)",
    r"(C) \(\mathrm{Al + NaOH + H_2O \rightarrow}\)",
    r"(D) \(\mathrm{NaNO_3 \xrightarrow{\Delta}}\)",
    "<strong>List - II</strong>",
    r"(I) \(\mathrm{H_2}\)", r"(II) \(\mathrm{N_2}\)", r"(III) \(\mathrm{O_2}\)", r"(IV) \(\mathrm{Cl_2}\)",
    "Choose the correct answer from the options given below :"),
  opts("(A) - (II), (B) - (III), (C) - (I), (D) - (IV)", "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)",
       "(A) - (II), (B) - (IV), (C) - (I), (D) - (III)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"),
  ["C"],
  p(r"(i) \(\mathrm{(NH_4)_2Cr_2O_7 \xrightarrow{\Delta} N_2(g) + Cr_2O_3 + H_2O}\)",
    r"(ii) \(\mathrm{MnO_4^- + Cl^- \longrightarrow Cl_2(g) + Mn^{2+}}\)",
    r"(iii) \(\mathrm{Al + NaOH + H_2O \longrightarrow Na[Al(OH)_4] + H_2(g)}\)",
    r"(iv) \(\mathrm{NaNO_3(s) \xrightarrow{\Delta} NaNO_2(s) + O_2(g)}\)"))

q(10, "Electrochemistry",
  p(r"Which of the following has least tendency to liberate \(\mathrm{H_2}\) from mineral acids ?"),
  opts("Cu", "Mn", "Ni", "Zn"),
  ["A"],
  p(r"As \(E^{\circ}_{Cu^{2+}/Cu} = 0.34\) V, \(E^{\circ}_{Fe^{2+}/Fe} = -0.44\) V ; \(E^{\circ}_{Ni^{2+}/Ni} = -0.24\) V",
    r"As \(E^{\circ}_{H^+/H_2} = 0.0\) V",
    r"So Cu does not liberate \(\mathrm{H_2(g)}\) on reaction with acid."))

at(6)

q(11, "Environmental Chemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> In polluted water values of both dissolved oxygen and BOD are very low.",
    "<strong>Statement II :</strong> Eutrophication results in decrease in the amount of dissolved oxygen.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["D"],
  p("From NCERT."))

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List - I with List - II.",
    img(12, 6, (170, 830, 1060, 1292), "List I structures with List II names: (A) a five-membered ring containing one O atom and no double bonds (tetrahydrofuran), (B) two three-membered rings sharing an edge with a bond extending from each end (bicyclic skeleton), (C) two three-membered rings sharing one carbon atom (spiro skeleton), (D) a five-membered ring with one O atom and two C=C double bonds (furan). List II: (I) Spiro compound, (II) Aromatic compound, (III) Non-planar Heterocyclic compound, (IV) Bicyclo compound", level=215),
    "Choose the correct answer from the options given below :"),
  opts("(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (IV), (B) - (III), (C) - (I), (D) - (II)",
       "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)", "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)"),
  ["C"],
  p(img(12, 7, (170, 370, 660, 640), "four structures: tetrahydrofuran (heterocyclic non planar), a bicyclo compound (two three-membered rings sharing an edge), a spiro compound (two rings sharing one carbon atom), and furan (aromatic compound)", level=215)))

at(7)

q(13, "Hydrocarbons",
  p("Choose the correct option for the following reactions.",
    img(13, 7, (170, 700, 890, 875), "3,3-dimethylbut-1-ene, (CH3)3C-CH=CH2, treated with Hg(OAc)2, H2O then NaBH4 gives A, and with (BH3)2 then H2O2/OH- gives B", level=215)),
  opts("'A' and 'B' are both Markovnikov addition products.", "'A' is Markovnikov product and 'B' is anti-Markovnikov product.",
       "'A' and 'B' are both anti-Markovnikov products.", "'B' is Markovnikov and 'A' is anti-Markovnikov product."),
  ["B"],
  p("Product (A) is formed by oxymercuration-Demercuration reaction in which Markownikoff's product is formed as major product, while product (B) is formed by hyroboration oxidation reaction in which Anti Markownikoff's product is formed as major product."))

at(8)

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Among the following marked proton of which compound shows lowest \(\mathrm{pK_a}\) value ?"),
  opts(img(14, 8, (170, 175, 420, 285), "option A: acetic acid, H2C(-H)-COOH with the H on the CH2 carbon marked", level=215),
       img(14, 8, (620, 180, 850, 290), "option B: acetone, H2C(-H)-C(=O)-CH3 with the H on the CH2 carbon marked", level=215),
       img(14, 8, (190, 290, 600, 530), "option C: phenylacetone, a benzene ring attached to a carbon bearing the marked H, next to C(=O)-CH3", level=215),
       img(14, 8, (630, 300, 1000, 545), "option D: phenylacetic acid, a benzene ring attached to a carbon bearing the marked H, next to C(=O)-OH", level=215)),
  ["C"],
  p(img(14, 8, (170, 610, 650, 1050), "loss of the marked H+ from phenylacetic acid, phenylacetone (carbanion stabilised by the ring and C=O, the most stable anion), acetic acid and acetone, each giving the corresponding carbanion", level=215)))

q(15, "Alcohols, Phenols and Ethers",
  p("Identify the major products A and B for the below given reaction sequence.",
    img(15, 8, (170, 1130, 940, 1390), "benzene treated with (1) 2-chloropropane, AlCl3, (2) O2, (3) H+, H2O gives P; P with Na2Cr2O7/H2SO4 gives A and P with Br2 in CS2 gives B", level=215)),
  opts(img(15, 9, (180, 115, 600, 395), "option A: phenol and 4-bromophenol", level=215),
       img(15, 9, (610, 115, 1090, 395), "option B: 1,4-benzoquinone and 4-bromophenol", level=215),
       img(15, 9, (180, 400, 610, 680), "option C: 1,4-benzoquinone and 2,4,6-tribromophenol", level=215),
       img(15, 9, (615, 400, 1090, 680), "option D: phenol and 2,4,6-tribromophenol", level=215)),
  ["B"],
  p(img(15, 9, (170, 720, 670, 1040), "benzene with 2-chloropropane/AlCl3, O2, H3O+ gives phenol; phenol with K2Cr2O7/H+ gives 1,4-benzoquinone, and with Br2/CS2 gives 4-bromophenol", level=215)))

at(9)

q(16, "Amines",
  p("Identify the correct statement for the below given transformation.",
    img(16, 9, (170, 1140, 870, 1260), "2-pentyl trimethylammonium, CH3CH2CH2-CH(N+(CH3)3)-CH3, treated with C2H5ONa in C2H5OH gives A (major) and B (minor)", level=215)),
  opts(r"A - \(\mathrm{CH_3CH_2CH{=}CH{-}CH_3}\), B - \(\mathrm{CH_3CH_2CH_2CH{=}CH_2}\), Saytzeff products",
       r"A - \(\mathrm{CH_3CH_2CH{=}CH{-}CH_3}\), B - \(\mathrm{CH_3CH_2CH_2CH{=}CH_2}\), Hofmann products",
       r"A - \(\mathrm{CH_3CH_2CH_2CH{=}CH_2}\), B - \(\mathrm{CH_3CH_2CH{=}CHCH_3}\), Hofmann products",
       r"A - \(\mathrm{CH_3CH_2CH_2CH{=}CH_2}\), B - \(\mathrm{CH_3CH_2CH{=}CHCH_3}\), Saytzeff products"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}CH(N^+(CH_3)_3){-}CH_3 \xrightarrow{C_2H_5O^-Na/C_2H_5OH} CH_3{-}CH_2{-}CH_2{-}CH{=}CH_2}\) (major, Hoffman product) \(+\ \mathrm{CH_3{-}CH_2{-}CH{=}CH{-}CH_3}\) (minor, Saytzeff product)"))

q(17, "Polymers",
  p("Terylene polymer is obtained by condensation of :"),
  opts("Ethane-1, 2-diol and Benzene-1, 3 dicarboxylic acid", "Propane-1, 2-diol and Benzene-1, 4 dicarboxylic acid",
       "Ethane-1, 2-diol and Benzene-1, 4 dicarboxylic acid", "Ethane-1, 2-diol and Benzene-1, 2 dicarboxylic acid"),
  ["C"],
  p("Monomers of Terelyne (Dacron) are 1,4- benzene dicarboxylic acid &amp; ethane-1,2-diol",
    img(17, 10, (170, 790, 1030, 940), "n HOCH2-CH2OH (ethylene glycol, ethane-1,2-diol) plus n HOOC-C6H4-COOH (terephthalic acid, benzene-1,4-dicarboxylic acid) gives terylene or dacron, [-OCH2-CH2-O-C(=O)-C6H4-C(=O)-]n", level=215)))

q(18, "Biomolecules",
  p("For the below given cyclic hemiacetal (X), the correct pyranose structure is :",
    img(18, 10, (170, 1010, 430, 1400), "open Fischer-style chain closed through an O bridge: from the top HO-C-H, HO-C-H, H-C-OH, HO-C-H, H-C- (joined to the ring O) and CH2OH at the bottom, labelled (X)", level=215)),
  opts(img(18, 11, (180, 115, 560, 350), "option A: pyranose ring drawn in chair form with HOCH2 at the top left, ring O at the top right, OH groups at the lower positions", level=215),
       img(18, 11, (600, 115, 990, 350), "option B: pyranose ring in chair form with HOCH2 at the top left, ring O at the top right, OH groups at the lower positions", level=215),
       img(18, 11, (180, 365, 560, 600), "option C: pyranose ring in chair form with HOCH2 at the top left, ring O at the top right, OH groups at the lower positions", level=215),
       img(18, 11, (600, 375, 990, 610), "option D: pyranose ring in chair form with HOCH2 at the top left, ring O at the top right, OH groups at the lower positions", level=215)),
  ["D"],
  p(img(18, 11, (170, 625, 400, 790), "pyranose ring drawn with ring O at the top, CH2OH (HO at top left), H and OH substituents on each ring carbon", level=215)))

at(11)

q(19, "Chemistry in Everyday Life",
  p("Statements about Enzyme Inhibitor Drugs are given below :",
    "(A) There are Competitive and Non-competitive inhibitor drugs.",
    "(B) These can bind at the active sites and allosteric sites.",
    "(C) Competitive Drugs are allosteric site blocking drugs.",
    "(D) Non-competitive Drugs are active site blocking drugs.",
    "Choose the correct answer from the options given below :"),
  opts("(A), (D) only", "(A), (C) only", "(A), (B) only", "(A), (B), (C) only"),
  ["C"],
  p("Competitive Drugs are active site blocking drugs.", "Non-competitive Drugs are allosteric site blocking drugs."))

at(12)

q(20, "Practical Chemistry",
  p(r"For kinetic study of the reaction of iodide ion with \(\mathrm{H_2O_2}\) at room temperature :",
    "(A) Always use freshly prepared starch solution.",
    "(B) Always keep the concentration of sodium thiosulphate solution less than that of KI solution.",
    "(C) Record the time immediately after the appearance of blue colour.",
    "(D) Record the time immediately before the appearance of blue colour.",
    "(E) Always keep the concentration of sodium thiosulphate solution more than that of KI solution.",
    "Choose the correct answer from the options given below :"),
  opts("(A), (B), (C) only", "(A), (D), (E) only", "(D), (E) only", "(A), (B), (E) only"),
  ["A"],
  None)

q(21, "Some Basic Concepts of Chemistry",
  p(r"In the given reaction,", r"\(\mathrm{X + Y + 3Z \rightleftharpoons XYZ_3}\)",
    r"if one mole of each of X and Y with 0.05 mol of Z gives compound \(\mathrm{XYZ_3}\). (Given : Atomic masses of X, Y and Z are 10, 20 and 30 amu, respectively.) The yield of \(\mathrm{XYZ_3}\) is ________ g. (Nearest integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"Initial moles: X 1 mole, Y 1 mole, Z 0.05 mole. Z is the limiting reagent (LR).",
    r"Moles after reaction: X \(\left(1 - \frac{0.05}{3}\right)\), Y \(\left(1 - \frac{0.05}{3}\right)\), Z 0, \(\mathrm{XYZ_3}\) \(\left(\frac{0.05}{3}\right)\) mole.",
    r"Molar mass of \(\mathrm{XYZ_3}\) is \(= [10 + 20 + 90] = 120\) gram",
    r"yield of \(\mathrm{XYZ_3} = \left[\frac{0.05}{3} \times 120\right] = 2\) gram"))

q(22, "The Solid State",
  p(r"An element M crystallises in a body centred cubic unit cell with a cell edge of 300 pm. The density of the element is 6.0 g cm\(^{-3}\). The number of atoms present in 180 g of the element is ________ \(\times 10^{23}\). (Nearest integer)"),
  [], {"value": 22, "tolerance": 0},
  p(r"\(d = \frac{Z \times M}{N_A \times \text{volume}}\)",
    r"\(6 = \frac{2 \times M}{6.02 \times 10^{23}\,[3 \times 10^{-8}]^3}\)",
    r"\(M = \frac{6 \times 6.02 \times 10^{23} \times 27 \times 10^{-24}}{2}\)",
    r"\(M = 48.762\) gram",
    r"No. of atom in 180 gram \(= \frac{180}{48.762} \times N_A = 22.22 \times 10^{23}\)"),
  note="The source's solution writes \"b =\" where it means d (density) in the second line.")

at(13)

q(23, "Chemical Bonding and Molecular Structure",
  p("The number of paramagnetic species among the following is ________.",
    r"\(\mathrm{B_2, Li_2, C_2, C_2^-, O_2^{2-}, O_2^+}\) and \(\mathrm{He_2^+}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{He_2^+}\): \((\sigma 1s)^2 (\sigma^* 1s)^1\)",
    r"\(\mathrm{B_2}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\pi 2p_x^1 = \pi 2p_y^1) (\sigma p_z)^0\)",
    r"\(\mathrm{C_2}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\pi 2p_x^2 = \pi 2p_y^2)\)",
    r"\(\mathrm{C_2^-}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\pi 2p_x^2 = \pi 2p_y^2) (\sigma 2p_z)^2\)",
    r"\(\mathrm{O_2^+}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\sigma 2p_z)^2 (\pi 2p_x^2 = \pi 2p_y^2) (\pi^* 2p_x^1 = \pi^* 2p_y^0)\)",
    r"\(\mathrm{O_2^{2-}}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\sigma 2p_z)^2 (\pi 2p_x^2 = \pi 2p_y^2) (\pi^* 2p_x^2 = \pi^* 2p_y^2)\)",
    r"Magnetic character: \(\mathrm{B_2}\) PM, \(\mathrm{He_2^+}\) PM, \(\mathrm{O_2^{2-}}\) DM, \(\mathrm{O_2^+}\) PM, \(\mathrm{C_2}\) DM, \(\mathrm{C_2^-}\) PM"),
  note="The source writes the configuration of C2^- ending in (sigma 2pz)^2, which counts 14 electrons although C2^- has 13; it should be (sigma 2pz)^1. The magnetic character given (paramagnetic) and the answer are unaffected. Transcribed as printed.")

q(24, "Solutions",
  p(r"150 g of acetic acid was contaminated with 10.2 g ascorbic acid (\(\mathrm{C_6H_8O_6}\)) to lower down its freezing point by \((x \times 10^{-1})\)&deg;C. The value of \(x\) is ________. (Nearest integer)",
    r"[Given \(K_f = 3.9\) K kg mol\(^{-1}\); molar mass of ascorbic acid = 176 g mol\(^{-1}\)]"),
  [], {"value": 15, "tolerance": 0},
  None)

q(25, "Equilibrium",
  p(r"\(K_a\) for butyric acid (\(\mathrm{C_3H_7COOH}\)) is \(2 \times 10^{-5}\). The pH of 0.2 M solution of butyric acid is ________ \(\times 10^{-1}\). (Nearest integer)",
    "[Given log 2 = 0.30]"),
  [], {"value": 27, "tolerance": 0},
  p(r"\(\mathrm{pH} = \frac{1}{2}[\mathrm{p}K_a - \log c]\)",
    r"\(\mathrm{pH} = \frac{1}{2}[4.7 - \log 2 \times 10^{-1}]\)",
    r"\(\mathrm{pH} = \frac{1}{2}[4.7 - \log 2 + 1]\)",
    r"\(\mathrm{pH} = \frac{1}{2}[4.7 + 1 - 0.3]\)",
    r"\(\mathrm{pH} = \frac{1}{2}[5.4] = 2.7 = 27 \times 10^{-1}\)"))

q(26, "Chemical Kinetics",
  p(r"For the given first order reaction", r"\(\mathrm{A \rightarrow B}\)",
    "the half life of the reaction is 0.3010 min. The ratio of the initial concentration of reactant to the concentration of reactant at time 2.0 min will be equal to ________. (Nearest integer)"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(T_{1/2} = \frac{0.693}{k} \Rightarrow k = \left(\frac{0.693}{0.30}\right) = 2.303\ \mathrm{min^{-1}}\)",
    r"\(C_t = C_0 e^{-kt}\)",
    r"\(\frac{C_0}{C_t} = e^{kt} = e^{2.303 \times 2}\)",
    r"\(\frac{C_0}{C_t} = e^{(\ln 10) 2} = e^{\ln (10)^2}\)",
    r"\(\frac{C_0}{C_t} = 100\)"))

at(14)

q(27, "Chemical Bonding and Molecular Structure",
  p(r"The number of interhalogens from the following having square pyramidal structure is :",
    r"\(\mathrm{ClF_3, IF_7, BrF_5, BrF_3, I_2Cl_6, IF_5, ClF, ClF_5}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{BrF_5}\), \(\mathrm{ClF_5}\) and \(\mathrm{IF_5}\) are each square pyramidal (four F in the square base, one F at the apex and a lone pair on the central atom).",
    img(27, 14, (170, 500, 650, 845), "square pyramidal structures of BrF5, ClF5 and IF5: central halogen atom with four F atoms in a square plane, one F above and a lone pair below", level=215)))

q(28, "The d- and f-Block Elements",
  p(r"The disproportionation of \(\mathrm{MnO_4^{2-}}\) in acidic medium resulted in the formation of two manganese compounds A and B. If the oxidation state of Mn in B is smaller than that of A, then the spin-only magnetic moment (\(\mu\)) value of B in BM is ________. (Nearest integer)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{3MnO_4^{2-} + 4H^+ \longrightarrow 2MnO_4^- + MnO_2 + 2H_2O}\), with Mn in +6 in \(\mathrm{MnO_4^{2-}}\), +7 in 'A' (\(\mathrm{MnO_4^-}\)) and +4 in 'B' (\(\mathrm{MnO_2}\)).",
    r"Magnetic moment of \(\mathrm{MnO_2}\): \(\mathrm{Mn^{4+}} = 3d^3\), so unpaired electrons = 3",
    r"\(\mu\) (spin only) \(= \sqrt{3(3+2)} = \sqrt{15}\) BM \(= 3.87\) BM \(\approx 4\) BM"))

q(29, "Coordination Compounds",
  p(r"Total number of relatively more stable isomer(s) possible for octahedral complex \(\mathrm{[Cu(en)_2(SCN)_2]}\) will be ________."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{Cu^{2+}}\) bonds preferably through the N end of the ambidentate thiocyanate, so the more stable isomers are those of \(\mathrm{[Cu(en)_2(NCS)_2]}\).",
    "Geometrical isomers: trans (optically inactive) and cis (optically active, a pair of enantiomers).",
    "Total = 1 + 2 = 3"),
  key="Verified on review (NTA answer as quoted by Resonance: 3; Resonance: 6)",
  note="NTA (3) and Resonance (6) disagree. 'Relatively more stable' restricts the count to the N-bonded (isothiocyanato) form preferred by Cu2+; it has trans plus a cis enantiomeric pair, 3 isomers. No solution was printed; a short one is added.")

at(15)

q(30, "Some Basic Concepts of Chemistry",
  p(r"On complete combustion of 0.492 g of an organic compound containing C, H and O, 0.7938 g of \(\mathrm{CO_2}\) and 0.4428 g of \(\mathrm{H_2O}\) was produced. The % composition of oxygen in the compound is ________."),
  [], {"value": 46, "tolerance": 0},
  p(r"\(\mathrm{C_xH_yO_z + O_2(g) \rightarrow CO_2(g) + H_2O}\): 0.492 gram gives 0.7938 gram and 0.4428 gram",
    r"Mass of carbon \(= \left[\frac{0.7938}{44}\right] 12 = 0.2165\) gram",
    r"Mass of hydrogen \(= \left[\frac{0.4428}{18}\right] 2 = 0.0492\) gram",
    r"Total mass of oxygen \(= 0.4920 - [0.2165 + 0.0492] = 0.4920 - 0.2657 = 0.2263\) gram",
    r"% of oxygen \(= \frac{0.2263}{0.492} \times 100 = 0.4599 \approx 46\ \%\)"))

paper.save()
