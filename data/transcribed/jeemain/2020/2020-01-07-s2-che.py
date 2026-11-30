"""7 Jan 2020 Shift 2, Chemistry (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
COORD = "Coordination Compounds"
HAL = "Haloalkanes and Haloarenes"

at(13)

q(1, COORD,
  p(r"Among the statements (a)-(d), the incorrect ones are :",
    r"(a) Octahedral Co(III) complexes with strong field ligands have very high magnetic moments",
    r"(b) When \(\Delta_0 \lt P\), the d-electron configuration of Co(III) in an octahedral complex is \(\mathrm{t_{2g}^4 e_g^2}\)",
    r"(c) Wavelength of light absorbed by \(\mathrm{[Co(en)_3]^{3+}}\) is lower than that of \(\mathrm{[CoF_6]^{3-}}\)",
    r"(d) If the \(\Delta_0\) for an octahedral complex of Co(III) is 18,000 \(\mathrm{cm^{-1}}\), the \(\Delta_t\) for its tetrahedral complex with the same ligand will be 16,000 \(\mathrm{cm^{-1}}\)"),
  opts("(c) and (d) only", "(a) and (d) only", "(a) and (b) only", "(b) and (c) only"),
  ["B"],
  p("Strong field ligands have high pairing energy.",
    r"For strong field ligand : \(\Delta_0 = \Delta_t \times 1.125\)",
    r"\(\dfrac{18000}{1.125} = \Delta_t\)",
    r"\(16000 = \Delta_t\)"))

q(2, "Amines",
  p(r"If the following reaction sequence,",
    img(2, 13, (180, 905, 640, 1045),
        "Reaction sequence: p-methylaniline (benzene ring with NH2 and CH3 para to each other) with Ac2O gives A; A with Br2 in AcOH gives B"),
    "the major product B is :"),
  opts(img(2, 13, (185, 1045, 350, 1185),
           "Benzene ring with NHCOCH3 at the top, Br at the lower right (meta to NHCOCH3) and CH3 at the bottom"),
       img(2, 13, (430, 1045, 625, 1185),
           "Benzene ring with NHCOCH3 at the top, COCH3 at the upper right (ortho) and CH3 at the bottom"),
       img(2, 13, (695, 1045, 885, 1185),
           "Benzene ring with NHCOCH3 at the top, Br at the upper left (ortho) and CH2Br at the bottom"),
       img(2, 13, (925, 1045, 1100, 1185),
           "Benzene ring with NHCOCH3 at the top, Br at the upper right (ortho to NHCOCH3) and CH3 at the bottom")),
  ["D"],
  p(img(2, 13, (180, 1215, 670, 1390),
        "p-Methylaniline with Ac2O gives A, p-methylacetanilide (NH-CO-CH3 and CH3 para); A with Br2 in AcOH gives the product with Br on the ring ortho to the NHCOCH3 group and CH3 still para")))

at(14)

q(3, "Solutions",
  p("Two open beakers one containing a solvent and the other containing a mixture of that solvent with a non volatile solute are together sealed in a container. Over time :"),
  opts("the volume of the solution decreases and the volume of the solvent increases",
       "the volume of the solution and the solvent does not change",
       "the volume of the solution increases and the volume of the solvent decreases",
       "the volume of the solution does not change and the volume of the solvent decreases"),
  ["C"],
  p("Lowering of V.P in second Beaker will take place."))

q(4, "Hydrogen",
  p(r"Among statement (a) \(-\) (d), the correct ones are :",
    r"(a) Decomposition of hydrogen peroxide gives dioxygen.",
    r"(b) Like hydrogen peroxide, compounds such as \(\mathrm{KClO_3}\), \(\mathrm{Pb(NO_3)_2}\) and \(\mathrm{NaNO_3}\) when heated liberate dioxygen.",
    r"(c) 2-Ethylanthraquinone is useful for the industrial preparation of hydrogen peroxide.",
    r"(d) Hydrogen peroxide is used for the manufacture of sodium perborate."),
  opts("(a), (c) and (d) only", "(a), (b), (c) and (d)", "(a) and (c) only", "(a), (b) and (c) only"),
  ["B"],
  p("Theory Based"))

q(5, GOC,
  p("The correct order of stability for the following alkoxides is :",
    img(5, 14, (180, 715, 490, 825),
        "Three alkoxide ions. (A): O- on a carbon of a CH(CH3)-type skeleton, with NO2 on the carbon below it. (B): O- on a carbon that is double-bonded to a CH2 group, with NO2 on the carbon below it. (C): O2N-CH=CH-O-, a nitro group on one end of a C=C bond and O- on the other end")),
  opts("(C) > (A) > (B)", "(B) > (C) > (A)", "(B) > (A) > (C)", "(C) > (B) > (A)"),
  ["D"],
  p(img(5, 14, (185, 915, 590, 1065),
        "Two resonance-stabilised structures. First: O(-)-CH=CH-N(=O)->O (stable by the -M effect of NO2). Second: O(-)-C(NO2)=CH2 with NO2 on the carbon bearing O- (stable by resonance)")))

q(6, GOC,
  p("A chromatography column, packed with silica gel as stationary phase, was used to separate a mixture of compounds consisting of (A) benzanilide (B) aniline and (C) acetophenone. When the column is eluted with a mixture of solvent, hexane : ethyl acetate (20 : 80), the sequence of obtained compounds is :"),
  opts("(B), (C) and (A)", "(C), (A) and (B)", "(A), (B) and (C)", "(B), (A) and (C)"),
  ["B"],
  p(img(6, 14, (180, 1240, 740, 1390),
        "Acetophenone (C) > Acetannilide (A) > Anniline (B): structures of acetophenone (benzene ring with CO-CH3), an amide (benzene ring with CO-NH2) and aniline (benzene ring with NH2) in that order, with greater-than signs between them"),
    "Anniline has higher viscosity due to efficient H-Bonding."))

at(15)

q(7, "The p-Block Elements",
  p(r"In the following reactions, products (A) and (B), respectively, are :",
    r"\(\mathrm{NaOH + Cl_2 \rightarrow (A) + side\ products}\) (hot and conc.)",
    r"\(\mathrm{Ca(OH)_2 + Cl_2 \rightarrow (B) + side\ products}\) (dry)"),
  opts(r"\(\mathrm{NaClO_3}\) and \(\mathrm{Ca(ClO_3)_2}\)", r"\(\mathrm{NaClO_3}\) and \(\mathrm{Ca(OCl)_2}\)",
       r"\(\mathrm{NaOCl}\) and \(\mathrm{Ca(OCl)_2}\)", r"\(\mathrm{NaOCl}\) and \(\mathrm{Ca(ClO_3)_2}\)"),
  ["B"],
  p(r"\(\mathrm{6NaOH + 3Cl_2 \longrightarrow 5NaCl + NaClO_3 + 3H_2O}\)",
    r"\(\mathrm{2Ca(OH)_2 + Cl_2 \longrightarrow Ca(OCl)_2 + CaCl_2 + H_2O}\)"))

q(8, "Some Basic Concepts of Chemistry",
  p(r"The ammonia (\(\mathrm{NH_3}\)) released on quantitative reaction of 0.6 g urea (\(\mathrm{NH_2CONH_2}\)) with sodium hydroxide (NaOH) can be neutralized by :"),
  opts("200 ml of 0.4 N HCl", "200 ml of 0.2 N HCl", "100 ml of 0.1 N HCl", "100 ml of 0.2 N HCl"),
  ["D"],
  p(r"\(2 \times\) moles of urea = moles of \(\mathrm{NH_3}\)",
    r"moles of \(\mathrm{NH_3}\) = moles of HCl",
    r"\(\dfrac{100 \times 0.2}{1000}\) = moles of HCl = 0.02 mole of HCl"))

q(9, HAL,
  p("For the following reactions",
    img(9, 15, (180, 744, 700, 1055),
        "Reaction scheme: CH3CH2CH2Br + Z(-) gives, by substitution with rate constant ks, CH3CH2CH2Z + Br(-), and by elimination with rate constant ke, CH3CH=CH2 + HZ + Br(-). Where Z(-) is CH3CH2O(-) (A) or (CH3)3C-O(-), tert-butoxide (B)"),
    r"\(k_s\) and \(k_e\) are, respectively, the rate constants for substitution and elimination, and \(\mu = \dfrac{k_s}{k_e}\), the correct option is _______."),
  opts(r"\(\mu_B \gt \mu_A\) and \(k_e(A) \gt k_e(B)\)", r"\(\mu_B \gt \mu_A\) and \(k_e(B) \gt k_e(A)\)",
       r"\(\mu_A \gt \mu_B\) and \(k_e(B) \gt k_e(A)\)", r"\(\mu_A \gt \mu_B\) and \(k_e(A) \gt k_e(B)\)"),
  ["C"],
  p("Bulkier the base, elimination will be favoured",
    r"\(\mu_A = \dfrac{k_{s_A}}{k_{e_A}}\) (For A : \(k_s \gt k_e\))",
    r"\(\mu_B = \dfrac{k_{s_B}}{k_{e_B}}\) (For B : \(k_s \lt k_e\))"))

at(16)

q(10, "States of Matter",
  p("Identify the correct labels of A, B and C in the following graph from the option given below :",
    img(10, 16, (455, 140, 775, 335),
        "Maxwell distribution curve of number of molecules (vertical axis) against speed (horizontal axis). The curve rises to a peak and falls with a long tail to the right. Three vertical lines near the peak are labelled A (at the peak), B (just right of it) and C (furthest right)"),
    r"Root mean square speed (\(V_{rms}\)); most probable speed (\(V_{mp}\)); Average speed (\(V_{av}\))"),
  opts(r"A \(-\) \(V_{rms}\); B \(-\) \(V_{mp}\); C-\(V_{av}\)", r"A-\(V_{mp}\); B-\(V_{av}\); C-\(V_{rms}\)",
       r"A-\(V_{mp}\); B-\(V_{rms}\); C-\(V_{av}\)", r"A-\(V_{av}\); B-\(V_{rms}\); C-\(V_{mp}\)"),
  ["B"],
  p(r"\(V_{rms} \gt V_{avg} \gt V_{mps}\)"))

q(11, "Electrochemistry",
  p("The equation that is incorrect is :"),
  opts(r"\((\Lambda_m^0)_{NaBr} - (\Lambda_m^0)_{NaCl} = (\Lambda_m^0)_{KBr} - (\Lambda_m^0)_{KCl}\)",
       r"\((\Lambda_m^0)_{H_2O} = (\Lambda_m^0)_{HCl} + (\Lambda_m^0)_{NaOH} - (\Lambda_m^0)_{NaCl}\)",
       r"\((\Lambda_m^0)_{NaBr} - (\Lambda_m^0)_{NaI} = (\Lambda_m^0)_{KBr} - (\Lambda_m^0)_{NaBr}\)",
       r"\((\Lambda_m^0)_{KCl} - (\Lambda_m^0)_{NaCl} = (\Lambda_m^0)_{KBr} - (\Lambda_m^0)_{NaBr}\)"),
  ["C"],
  p(r"\(\Lambda_m^0\,\mathrm{NaI} - \Lambda_m^0\,\mathrm{NaBr} = \Lambda_m^0\mathrm{I} - \Lambda_m^0\mathrm{Br}\)",
    r"\(\Lambda_m^0\,\mathrm{NaBr} - \Lambda_m^0\,\mathrm{KBr} = \Lambda_m^0\mathrm{Na} - \Lambda_m^0\mathrm{K}\)"))

q(12, "Redox Reactions",
  p("The redox reaction among the following is :"),
  opts("combination of dinitrogen with dioxygen at 200 K",
       r"reaction of \(\mathrm{H_2SO_4}\) with NaOH",
       "formation of ozone from atmospheric oxygen in the presence of sunlight",
       r"reaction of \(\mathrm{[Co(H_2O)_6]Cl_3}\) with \(\mathrm{AgNO_3}\)"),
  ["A"],
  p(r"\(\mathrm{N_2 + O_2 \longrightarrow 2NO}\) (Ox. state charge)",
    r"\(\mathrm{3O_2 \longrightarrow 2O_3}\)",
    r"\(\mathrm{2NaOH + H_2SO_4 \longrightarrow Na_2SO_4 + 2H_2O}\)",
    r"\(\mathrm{AgNO_3 + NaCl \longrightarrow NaNO_3 + AgCl}\)"))

q(13, "Chemical Kinetics",
  p(r"For the reaction",
    r"\(\mathrm{2H_2(g) + 2NO(g) \rightarrow N_2(g) + 2H_2O(g)}\)",
    r"the observed rate expression is, rate = \(k_f[\mathrm{NO}]^2\,[\mathrm{H_2}]\). The rate expression for the reverse reaction is :"),
  opts(r"\(k_b[\mathrm{N_2}][\mathrm{H_2O}]^2/[\mathrm{H_2}]\)", r"\(k_b[\mathrm{N_2}][\mathrm{H_2O}]\)",
       r"\(k_b[\mathrm{N_2}][\mathrm{H_2O}]^2/[\mathrm{NO}]\)", r"\(k_b[\mathrm{N_2}][\mathrm{H_2O}]^2\)"),
  ["A"],
  p(r"\(\mathrm{2H_2(g) + 2NO(g) \rightarrow N_2(g) + 2H_2O(g)}\)",
    r"According to Rate expression forward",
    r"\(\mathrm{2NO + H_2}\) are Reactants",
    r"Hence one mole of \(\mathrm{H_2}\) is reacted in second step",
    r"\(k_b[\mathrm{N_2}][\mathrm{H_2O}]^2/[\mathrm{H_2}]\)"))

at(17)

q(14, BOND,
  p(r"The bond order and the magnetic characteristics of \(\mathrm{CN^-}\) are :"),
  opts(r"\(2\frac{1}{2}\), diamagnetic", "3, paramagnetic", r"\(2\frac{1}{2}\), paramagnetic", "3, diamagnetic"),
  ["D"],
  p(r"\(\mathrm{CN^{\ominus}}\) has 14 electron",
    r"\(\sigma 1s^2,\ \sigma^* 1s^2\ \sigma 2s^2\ \sigma^* 2s^2\ \pi 2p_y^2 = \pi 2p_z^2\ \pi^* 2p_y^2 = \pi^* 2p_z^2\)",
    r"Bond order = \(\dfrac{N_b - N_a}{2} = 3\ (\mathrm{C^{\ominus} \equiv N})\)",
    r"diamagnetic \(\rightarrow\) all electrons are paired"))

q(15, "Alcohols, Phenols and Ethers",
  p("In the following reaction sequence, structures of A and B, respectively will be :",
    img(15, 17, (180, 675, 690, 800),
        "Reaction sequence: chroman (a benzene ring fused to a six-membered ring containing an O atom) carrying a CH2Br group on the benzene ring next to the fused carbon; with HBr and heat it gives A; A with Na in ether gives B, the intramolecular product")),
  opts(img(15, 17, (214, 800, 580, 915),
           "Option 1: A is a benzene ring with Br at the top and CH2Br at the bottom, and a chain CH2CH2CH2OH on the adjacent carbon; B is an isochroman-type fused ring with Br on the benzene ring and an O in the saturated ring"),
       img(15, 17, (728, 800, 1080, 915),
           "Option 2: A is a benzene ring with Br at the top and CH2Br at the bottom, and a chain CH2CH2CH2OH on the adjacent carbon; B is a chroman-type fused ring with CH2Br on the benzene ring and an O in the saturated ring"),
       img(15, 17, (214, 920, 580, 1030),
           "Option 3: A is a benzene ring with OH at the top and CH2Br at the bottom, and a chain CH2CH2CH2Br on the adjacent carbon; B is a benzene ring with OH fused to a five-membered ring carrying a methyl group"),
       img(15, 17, (728, 920, 1080, 1030),
           "Option 4: A is a benzene ring with OH at the top and CH2Br at the bottom, and a chain CH2CH2CH2Br on the adjacent carbon; B is a benzene ring with OH fused to a six-membered saturated ring (tetralin type)")),
  ["D"],
  p(img(15, 17, (180, 1060, 860, 1200),
        "The ether oxygen of the chroman is protonated and opened by HBr (SN2) to give A, a benzene ring with OH, CH2Br and a CH2CH2CH2Br chain; then (i) Br(-), (ii) Na/ether gives B, the OH-substituted benzene ring fused to a saturated six-membered ring (CH2-CH2-CH2-CH2)")))

q(16, "Biomolecules",
  p("Which of the following statements is correct ?"),
  opts(r"Gluconic acid is obtained by oxidation of glucose with \(\mathrm{HNO_3}\)",
       "Gluconic acid is a partial oxidation product of glucose",
       "Gluconic acid can form cyclic (acetal/hemiacetal) structure",
       "Gluconic acid is a dicarboxylic acid"),
  ["B"],
  p(img(16, 18, (180, 135, 700, 395),
        "Fischer projection of glucose (CHO at top; OH on the right at C2, left at C3, right at C4 and C5; CH2OH at bottom) reacting with AgNO3 or CuSO4 or Br2 + H2O to give gluconic acid, the same chain with COOH at the top")))

at(18)

q(17, "Classification of Elements and Periodicity in Properties",
  p("Within each pair of element F & Cl, S & Se, and Li & Na, respectively, the elements that release more energy upon electron gain are :"),
  opts("Cl, S and Li", "F, Se and Na", "Cl, Se and Na", "F, S and Li"),
  ["A"],
  p(r"Cl \(\gt\) F (exception)",
    r"S \(\gt\) Se (exception)",
    r"Li \(\gt\) Na (small size)",
    r"{3rd period \(\gt\) 2nd period} For non metals"))

q(18, "General Principles and Processes of Isolation of Elements",
  p("The refining method used when the metal and the impurities have low and high melting temperatures, respectively, is :"),
  opts("distillation", "liquation", "zone refining", "vapour phase refining"),
  ["B"],
  p("Theory Based"))

q(19, COORD,
  p(r"The number of possible optical isomers for the complexes \(\mathrm{MA_2B_2}\) with \(\mathrm{sp^3}\) and \(\mathrm{dsp^2}\) hybridized metal atom, respectively, is :",
    "Note : A and B are unidentate neutral and unidentate monoanionic ligands, respectively."),
  opts("0 and 1", "0 and 0", "0 and 2", "2 and 2"),
  ["B"],
  p(r"\(\mathrm{MA_2B_2}\) shows geometrical isomerism not optical isomerism."))

q(20, "Hydrocarbons",
  p("Consider the following reaction :",
    img(20, 18, (180, 1060, 760, 1370),
        "Four reactions. (a) benzene + chlorobenzene with anhydrous AlCl3 gives biphenyl. (b) benzene + Cl2 (excess) with anhydrous AlCl3 in the dark gives hexachlorobenzene. (c) benzene + Cl2=CH-Cl (as printed) with anhydrous AlCl3 gives styrene (benzene-CH=CH2). (d) benzene + CH2=CH-CH2Cl with anhydrous AlCl3 gives allylbenzene (benzene-CH2-CH=CH2)"),
    "Which of these reactions are possible ?"),
  opts("(a) and (b)", "(b) and (d)", "(a) and (d)", "(b), (c) and (d)"),
  ["B"],
  p("Vinyl halides and Aryl halides do not give Friedel Craft Reaction due to partial double bond character."))

at(19)

q(21, "Surface Chemistry",
  p(r"The flocculation value of HCl for arsenic sulphide sol. is 30 m mol \(\mathrm{L^{-1}}\). If \(\mathrm{H_2SO_4}\) is used for the flocculation of arsenic sulphide, the amount, in grams, of \(\mathrm{H_2SO_4}\) in 250 ml required for the above purpose is _________. (molecular mass of \(\mathrm{H_2SO_4}\) = 98 g/mol)"),
  [],
  {"value": 0.3675, "tolerance": 0},
  p(r"\(\rightarrow\) 1 litre solution of 30 m mol of HCl is required",
    r"\(\rightarrow\) For 1 litre solution 15 m mol \(\mathrm{H_2SO_4}\) is required.",
    r"250 ml of solution required : - \(\dfrac{15}{4} \times 10^{-3}\) (m mol) of \(\mathrm{H_2SO_4}\)",
    r"= 0.3675 gm"),
  note="The printed working writes 250 ml of solution needing (15/4) x 10^-3 (m mol); it means 15/4 m mol = 3.75 m mol, i.e. 3.75 x 10^-3 mol x 98 g/mol = 0.3675 g.")

q(22, "Equilibrium",
  p(r"3 g of acetic acid is added to 250 mL of 0.1 M HCl and the solution made up to 500 mL. To 20 mL of this solution \(\frac{1}{2}\) mL of 5 M NaOH is added. The pH of the solution is _________.",
    r"[Given : pKa of acetic acid = 4.75, molar mass of acetic acid = 60 g/mol, log3 = 0.4771]",
    "Neglect any changes in volume."),
  [],
  {"value": 5.22, "tolerance": 0.01},
  p("m mole of acetic acid in 20 ml = 2",
    "m mole of HCl in 20 ml = 1",
    "m mole of NaOH 20 ml = 2.5",
    r"\(\mathrm{NaOH + CH_3COOH \longrightarrow CH_3COONa + H_2O}\)",
    "NaOH left: 1.5 (after HCl); acetic acid left: 0.5; salt formed: 1.5",
    r"pH = pKa + log \(\dfrac{3/2}{2}\)",
    r"= 4.74 + log 3 = 5.22"),
  note="The printed working has typos: the acid left is 0.5 m mol (the ratio should be 1.5/0.5, not (3/2)/2) and pKa is written 4.74 instead of 4.75. The printed answer 5.22 is kept.")

q(23, "The d- and f-Block Elements",
  p(r"Consider the following reactions :",
    r"\(\mathrm{NaCl + K_2Cr_2O_7 + H_2SO_4 \rightarrow (A) + side\ products}\) (Conc.)",
    r"\((A) + \mathrm{NaOH} \rightarrow (B) + \mathrm{side\ products}\)",
    r"\((B) + \mathrm{H_2SO_4 + H_2O_2} \rightarrow (C) + \mathrm{Side\ products}\) (dilute)",
    "The sum of the total number of atoms in one molecule each of (A), (B) and (C) is ___________."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{NaCl \xrightarrow[H^{\oplus}]{K_2Cr_2O_7} CrO_2Cl_2 \xrightarrow{NaOH} Na_2CrO_4 \xrightarrow{H_2O_2/H^{\oplus}} CrO_5}\)",
    r"(A) = \(\mathrm{CrO_2Cl_2}\), (B) = \(\mathrm{Na_2CrO_4}\), (C) = \(\mathrm{CrO_5}\)",
    r"\(\mathrm{CrO_2Cl_2 \rightarrow 5}\)",
    r"\(\mathrm{Na_2CrO_4 \rightarrow 7}\)",
    r"\(\mathrm{CrO_5 \rightarrow 6}\)",
    "18 atoms"),
  note="The printed working writes B as NaCrO4 (but counts 7 atoms); corrected to Na2CrO4, which has 7 atoms.")

at(20)

q(24, "Thermodynamics",
  p(r"The standard heat of formation (\(\Delta_f H^0_{298}\)) of ethane (in kJ/mol), if the heat of combustion of ethane, hydrogen and graphite are \(-1560\), \(-393.5\) and \(-286\) kJ/mol, respectively is ________."),
  [],
  {"value": 192.5, "tolerance": 0},
  p(r"\(\mathrm{2C(graphite) + 3H_2(g) \longrightarrow 1C_2H_6}\)  \(\Delta H_f(\mathrm{C_2H_6})\)",
    r"(1) \(\mathrm{C_2H_6 + \frac{7}{2}O_2 \longrightarrow 2CO_2 + 3H_2O}\)  \(\Delta H_C = -1560\)",
    r"(2) \(\mathrm{H_2 + \frac{1}{2}O_2 \longrightarrow H_2O}\)  \(\Delta H_C = -393.5\)",
    r"(3) \(\mathrm{C(graphite) + O_2 \longrightarrow CO_2}\)  \(\Delta H_C = -286\) kJ/mol",
    r"\(\Delta H_f(\mathrm{C_2H_6}) = 3(-393.5) + 2(-286) + 1560\)",
    r"\(= -1180.5 + (-572) + 1560\)",
    r"\(= 192.5\)"))

q(25, BOND,
  p(r"The number of \(\mathrm{sp^2}\) hybridised carbons present in \"Aspartame\" is ____."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(25, 20, (180, 625, 540, 800),
        "Structure of aspartame: HO-C(=O)-CH2-CH(NH2)-C(=O)-NH-CH(CH2-phenyl)-C(=O)-O-CH3, with dots marking the sp2 carbons: the three carbonyl carbons and the six carbons of the benzene ring")))

paper.save()
