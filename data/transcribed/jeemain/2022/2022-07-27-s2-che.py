"""27 Jul 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-27-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Structure of Atom",
  p("The correct decreasing order of energy for the orbitals having, following set of quantum numbers :",
    r"(A) \(n = 3,\ l = 0,\ m = 0\)", r"(B) \(n = 4,\ l = 0,\ m = 0\)",
    r"(C) \(n = 3,\ l = 1,\ m = 0\)", r"(D) \(n = 3,\ l = 2,\ m = 1\)", "is :"),
  opts("(D) > (B) > (C) > (A)", "(B) > (D) > (C) > (A)", "(C) > (B) > (D) > (A)", "(B) > (C) > (D) > (A)"),
  ["A"],
  p(r"Energy depends on \((n + l)\) so correct order \(\Rightarrow\) 3d > 4s > 3p > 3s",
    "i.e. (D) > (B) > (C) > (A)"),
  key="Verified on review (printed key: option B)",
  note="The printed key (B, 4s > 3d) contradicts its own solution. By the (n + l) rule 3d (5) > 4s (4, higher n) > 3p (4) > 3s (3), which is (D) > (B) > (C) > (A), option A.")

q(2, "Chemical Bonding and Molecular Structure",
  p("Match List - I with List - II.", "<strong>List - I</strong>",
    r"(A) \(\psi_{MO} = \psi_A - \psi_B\)", r"(B) \(\mu = Q \times r\)", r"(C) \(\dfrac{N_b - N_a}{2}\)",
    r"(D) \(\psi_{MO} = \psi_A + \psi_B\)",
    "<strong>List - II</strong>", "(I) Dipole moment", "(II) Bonding molecular orbital",
    "(III) Anti-bonding molecular orbital", "(IV) Bond order",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
       "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)", "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)"),
  ["C"],
  p(r"(A) \(\Psi_{MO} = \Psi_A - \Psi_B\) : (III) Anti-bonding molecular orbital",
    r"(B) \(\mu = Q \times r\) : (I) Dipole moment",
    r"(C) \(\frac{N_b - N_a}{2}\) : (IV) Bond order",
    r"(D) \(\Psi_{MO} = \Psi_A + \Psi_B\) : (II) Bonding molecular orbital"))

at(3)

q(3, "Equilibrium",
  p(r"The plot of pH-metric titration of weak base \(\mathrm{NH_4OH}\) vs strong acid HCl looks like :"),
  opts(img(3, 3, (200, 175, 405, 335), "pH against volume of acid: a curve starting high on the pH axis (above 7) and falling steeply through the middle to a low, nearly flat end", level=215),
       img(3, 3, (200, 340, 405, 500), "pH against volume of acid: a curve starting low (below 7) and rising through the middle to a high, nearly flat end", level=215),
       img(3, 3, (200, 505, 405, 665), "pH against volume of acid: a flat high pH (above 7) that drops sharply to a low flat line", level=215),
       img(3, 3, (200, 665, 410, 820), "pH against volume of acid: a flat low pH (below 7) that rises sharply to a high flat line", level=215)),
  ["A"],
  p(r"Titration graph for titration of \(\mathrm{NH_4OH}\) with HCl.",
    img(3, 3, (480, 905, 710, 1105), "pH against volume of acid for NH4OH titrated with HCl: pH starts high, falls gradually, drops steeply near the equivalence point and then levels off at a low value", level=215)))

q(4, "Electrochemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> For KI, molar conductivity increases steeply with dilution",
    "<strong>Statement II :</strong> For carbonic acid, molar conductivity increases slowly with dilution",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true"),
  ["B"],
  p("<strong>Statement-I :</strong> For KI, molar conductivity increases slowly with dilution.",
    "<strong>Statement-II :</strong> For carbonic acid, molar conductivity increases steeply with dilution."))

at(4)

q(5, "Surface Chemistry",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A) :</strong> Dissolved substances can be removed from a colloidal solution by diffusion through a parchment paper.",
    "<strong>Reason (R) :</strong> Particles in a true solution cannot pass through parchment paper but the colloidal particles can pass through the parchment paper.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is <strong>not</strong> the correct explanation of (A)",
       "(A) is correct but (R) is not correct",
       "(A) is not correct but (R) is correct"),
  ["C"],
  p("Colloidal solution particles can be separated using parchment paper.",
    "True solution can pass through parchment paper while colloidal particle cannot pass."))

q(6, "Classification of Elements and Periodicity in Properties",
  p("Outermost electronic configurations of four elements A, B, C, D are given below :",
    r"(A) \(3s^2\)", r"(B) \(3s^23p^1\)", r"(C) \(3s^23p^3\)", r"(D) \(3s^23p^4\)",
    "The <strong>correct</strong> order of first ionization enthalpy for them is :"),
  opts(r"(A) \(\lt\) (B) \(\lt\) (C) \(\lt\) (D)", r"(B) \(\lt\) (A) \(\lt\) (D) \(\lt\) (C)",
       r"(B) \(\lt\) (D) \(\lt\) (A) \(\lt\) (C)", r"(B) \(\lt\) (A) \(\lt\) (C) \(\lt\) (D)"),
  ["B"],
  p(r"Correct order of IE is \(s^1 \lt p^1 \lt s^2 \lt p^4 \lt p^3 \lt p^5\)"))

at(5)

q(7, "The s-Block Elements",
  p("An element A of group 1 shows similarity to an element B belonging to group 2. If A has maximum hydration enthalpy in group 1 then B is :"),
  opts("Mg", "Be", "Ca", "Sr"),
  ["A"],
  p("In group I Li has highest hydration enthalpy which has diagonal relationship with group II element Mg."))

q(8, "The p-Block Elements",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> Boron is unable to form \(\mathrm{BF_6^{3-}}\).",
    "<strong>Reason (R) :</strong> Size of B is very small.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is <strong>not</strong> the correct explanation of (A)",
       "(A) is true but (R) is false",
       "(A) is false but (R) is true"),
  ["B"],
  p(r"Boron do not form \(\mathrm{[BF_6]^{3-}}\). Since Boron does not have vacant d orbitals it can not expand octet."))

q(9, "The d- and f-Block Elements",
  p(r"In neutral or alkaline solution, \(\mathrm{MnO_4^-}\) oxidises thiosulphate to :"),
  opts(r"\(\mathrm{S_2O_7^{2-}}\)", r"\(\mathrm{S_2O_8^{2-}}\)", r"\(\mathrm{SO_3^{2-}}\)", r"\(\mathrm{SO_4^{2-}}\)"),
  ["D"],
  p("In neutral medium",
    r"\(\mathrm{8KMnO_4 + 3S_2O_3^{2-} + H_2O \longrightarrow 8MnO_2 + 6SO_4^{2-} + 2OH^-}\)"))

at(6)

q(10, "Coordination Compounds",
  p("Low oxidation state of metals in their complexes are common when ligands :"),
  opts(r"have good \(\pi\)-accepting character", r"have good \(\sigma\)-donor character",
       r"are having good \(\pi\)-donating ability", r"are having poor \(\sigma\)-donating ability"),
  ["A"],
  p(r"When metal has low oxidation state, it has more electron density in d orbital. So it has more tendency to back donate electrons. Thus compound must have good \(\pi\) acceptor ligand."))

q(11, "Environmental Chemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> The non bio-degradable fly ash and slag from steel industry can be used by cement industry.",
    "<strong>Statement II :</strong> The fuel obtained from plastic waste is lead free.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct"),
  ["A"],
  p("Plastic waste are called green fuel."))

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p("The structure of A in the given reaction is :",
    img(12, 6, (190, 1030, 670, 1175), "a ketone R-CO-CH3 (R on the carbonyl carbon, with a methyl group) treated with NaOH and then ethyl bromide, giving A as the major product", level=215)),
  opts(img(12, 6, (195, 1175, 450, 1370), "R-C(OH)(CH3) attached to a carbon bearing H3C and Br", level=215),
       img(12, 6, (620, 1225, 820, 1370), "R-C(OH)(CH3)(CH2CH3): a tertiary alcohol", level=215),
       img(12, 7, (195, 135, 460, 265), "ketone R-CO-CH2CH2CH3 (a four-carbon chain, zig-zag, on the carbonyl)", level=215),
       img(12, 7, (558, 135, 890, 265), "ketone R-CO-CH2CH2CH2-OH (a hydroxy-terminated four-carbon chain)", level=215)),
  ["C"],
  p(img(12, 7, (170, 295, 800, 400), "the ketone R-CO-CH3 with NaOH (step 1) gives the enolate R-CO-CH2(-); this reacts with ethyl bromide to give R-CO-CH2CH2CH3", level=215)))

at(7)

q(13, "Hydrocarbons",
  p(r"Major product 'B' of the following reaction sequence is :",
    img(13, 7, (175, 470, 750, 585), "2-methylbut-2-ene, (CH3)2C=CH-CH3, treated with Br2 in CH3OH to give A, then with HI to give B (major product)", level=215)),
  opts(img(13, 7, (195, 600, 440, 740), "(CH3)2C(OH)-CHBr-CH3: HO and CH3 on the first carbon with a second CH3 on it, Br on the neighbouring CH(CH3)", level=215),
       img(13, 7, (625, 600, 870, 740), "(CH3)2C(I)-CHBr-CH3: I on the tertiary carbon, Br on the neighbouring carbon", level=215),
       img(13, 7, (197, 750, 440, 880), "(CH3)2C(Br)-CH(OH)-CH3: Br on the tertiary carbon, OH on the neighbouring carbon", level=215),
       img(13, 7, (625, 750, 870, 880), "(CH3)2C(Br)-CH(I)-CH3: Br on the tertiary carbon, I on the neighbouring carbon", level=215)),
  ["B"],
  p(img(13, 7, (170, 915, 800, 1045), "2-methylbut-2-ene with Br2 in CH3OH gives the bromo methyl ether, (CH3)2C(OCH3)-CHBr-CH3; with HI by an SN1 path the OCH3 is replaced by I, giving (CH3)2C(I)-CHBr-CH3 plus CH3OH", level=215)))

at(8)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List - I with List - II.", "<strong>List - I</strong>",
    img(14, 8, (195, 215, 600, 818), "four reactions: (A) benzoyl chloride, C6H5COCl, with H2/Pd-BaSO4 gives benzaldehyde; (B) CH3-CN with SnCl2/HCl then H3O+ gives CH3-CHO; (C) toluene with CrO2Cl2 then H3O+ gives benzaldehyde; (D) benzene with CO, HCl and anhydrous AlCl3 gives benzaldehyde", level=215),
    "<strong>List - II</strong>", "(I) Gatterman Koch reaction", "(II) Etard reaction", "(III) Stephen reaction", "(IV) Rosenmund reaction",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (IV), (B) - (III), (C) - (II), (D) - (I)", "(A) - (I), (B) - (II), (C) - (III), (D) - (IV)",
       "(A) - (II), (B) - (III), (C) - (IV), (D) - (I)", "(A) - (III), (B) - (II), (C) - (I), (D) - (IV)"),
  ["A"],
  None)

at(9)

q(15, "Polymers",
  p("Match List - I with List - II.", "<strong>List - I (Polymer)</strong>", "(A) Neoprene", "(B) Teflon", "(C) Acrilan", "(D) Natural rubber",
    "<strong>List - II (Monomer)</strong>", "(I) Acrylonitrile", "(II) Chloroprene", "(III) Tetrafluoroethene", "(IV) Isoprene",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (II), (B) - (III), (C) - (I), (D) - (IV)", "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)",
       "(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (I), (B) - (II), (C) - (III), (D) - (IV)"),
  ["A"],
  p("Facts from XII NCERT."))

q(16, "Amines",
  p(r"An organic compound 'A' contains nitrogen and chlorine. It dissolves readily in water to give a solution that turns litmus red. Titration of compound 'A' with standard base indicates that the molecular weight of 'A' is \(131 \pm 2\). When a sample of 'A' is treated with aq. NaOH, a liquid separates which contains N but not Cl. Treatment of the obtained liquid with nitrous acid followed by phenol gives orange precipitate. The compound 'A' is :"),
  opts(img(16, 9, (200, 820, 400, 1080), "cyclohexa-1,3-diene (a six-membered ring with two double bonds) bearing an NH3+ Cl- group", level=215),
       img(16, 9, (630, 835, 860, 1075), "2-chloroaniline: a benzene ring with NH2 and an adjacent Cl", level=215),
       img(16, 9, (200, 1100, 430, 1335), "a cyclopentene ring (one double bond) bearing a CH2-NH3+ Cl- group", level=215),
       img(16, 9, (630, 1085, 860, 1335), "anilinium chloride: a benzene ring bearing an NH3+ Cl- group", level=215)),
  ["D"],
  p("Anilinium chloride is acidic in solution and turns blue litmus red. With Nitrous acid, it forms benzendiazonium chloride. Which react with phenol in alkaline medium gives orange coloured solution."))

at(10)

q(17, "Biomolecules",
  p("Match List - I with List - II.", "<strong>List - I</strong>", "(A) Glucose + HI", r"(B) Glucose + \(\mathrm{Br_2}\) water",
    "(C) Glucose + acetic anhydride", r"(D) Glucose + \(\mathrm{HNO_3}\)",
    "<strong>List - II</strong>", "(I) Gluconic acid", "(II) Glucose pentacetate", "(III) Saccharic acid", "(IV) Hexane",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (IV), (B) - (I), (C) - (II), (D) - (III)", "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)",
       "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)", "(A) - (I), (B) - (III), (C) - (IV), (D) - (II)"),
  ["A"],
  p("Chemical reaction of Glucose from XII NCERT."))

q(18, "Chemistry in Everyday Life",
  p("Which of the following enhances the lathering property of soap ?"),
  opts("Sodium stearate", "Sodium carbonate", "Sodium rosinate", "Trisodium phosphate"),
  ["C"],
  p("Sodium rosinate produced more lather."))

at(11)

q(19, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List - I with List - II.", "<strong>List - I (Mixture)</strong>", "(A) Chloroform &amp; Aniline", "(B) Benzoic acid &amp; Napthalene",
    "(C) Water &amp; Aniline", "(D) Napthalene &amp; Sodium chloride",
    "<strong>List - II (Purification Process)</strong>", "(I) Steam distillation", "(II) Sublimation", "(III) Distillation", "(IV) Crystallisation",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (IV), (B) - (III), (C) - (I), (D) - (II)", "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)",
       "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"),
  ["D"],
  p("Purification and separation methods from XI NCERT."))

q(20, "Coordination Compounds",
  p(r"\(\mathrm{Fe^{3+}}\) cation gives a prussian blue precipitate on addition of potassium ferrocyanide solution due to the formation of :"),
  opts(r"\(\mathrm{[Fe(H_2O)_6]_2\,[Fe(CN)_6]}\)", r"\(\mathrm{Fe_2[Fe(CN)_6]_2}\)",
       r"\(\mathrm{Fe_3[Fe(OH)_2\,(CN)_4]_2}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)"),
  ["D"],
  p(r"\(\mathrm{4Fe^{3+} + 3[Fe(CN)_6]^{4-} \longrightarrow Fe_4[Fe(CN)_6]_3 \downarrow}\) (Prussian Blue)"))

q(21, "Some Basic Concepts of Chemistry",
  p(r"The normality of \(\mathrm{H_2SO_4}\) in the solution obtained on mixing 100 mL of 0.1 M \(\mathrm{H_2SO_4}\) with 50 mL of 0.1 M NaOH is ________ \(\times 10^{-1}\) N. (Nearest Integer)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{H_2SO_4 + 2NaOH \longrightarrow Na_2SO_4 + 2H_2O}\)",
    "Initial millimoles: 10 and 5",
    "Final millimoles: 7.5 and 0",
    r"Molarity of \(\mathrm{H_2SO_4} = \dfrac{7.5}{150}\)",
    r"Normality of solution \(= \left[\dfrac{7.5}{150}\right] 2 = 1 \times 10^{-1}\) N"))

at(12)

q(22, "States of Matter",
  p(r"For a real gas at \(25^\circ\)C temperature and high pressure (99 bar) the value of compressibility factor is 2, so the value of Vander Waal's constant 'b' should be ________ \(\times 10^{-2}\) L \(\mathrm{mol^{-1}}\) (Nearest integer)",
    r"(Given \(R = 0.083\) L bar \(\mathrm{K^{-1}mol^{-1}}\))"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Vander waal equation for 1 mole",
    r"\[\left(P + \frac{a}{V_m^2}\right)(V_m - b) = RT\]",
    r"\(V_m\) = volume of 1 mole of gas",
    "At high pressure (moderate temp.)",
    r"\(V_m\) will be low",
    r"so b can't be neglected in comparision to \(V_m\)",
    r"but \(\dfrac{a}{V_m^2}\) can be neglected as compared to much higher values of P.",
    "Then vander Waals' equation will be",
    r"\[P(V_m - b) = RT\]", r"\[PV_m - Pb = RT\]",
    r"\[\frac{PV_m}{RT} = \frac{Pb}{RT} + 1\]",
    r"\[Z = \frac{Pb}{RT} + 1\]",
    r"\[2 = 1 + \frac{99 \times b}{0.083 \times 298}\]",
    r"\[b = \frac{0.083 \times 298}{99} = 0.25 = 25 \times 10^{-2}\ \text{Lit/mole}\]"))

q(23, "Thermodynamics",
  p(r"A gas (Molar mass = 280 g \(\mathrm{mol^{-1}}\)) was burnt in excess \(\mathrm{O_2}\) in a constant volume calorimeter and during combustion the temperature of calorimeter increased from 298.0 K to 298.45 K. If the heat capacity of calorimeter is 2.5 kJ \(\mathrm{K^{-1}}\) and enthalpy of combustion of gas is 9 kJ \(\mathrm{mol^{-1}}\) then amount of gas burnt is ________ g. (Nearest Integer)"),
  [],
  {"value": 35, "tolerance": 0},
  None)

at(13)

q(24, "Solutions",
  p(r"When a certain amount of solid A is dissolved in 100 g of water at \(25^\circ\)C to make a dilute solution, the vapour pressure of the solution is reduced to one-half of that of pure water. The vapour pressure of pure water is 23.76 mmHg. The number of moles of solute A added is ________. (Nearest Integer)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\[\frac{P^o - P_S}{P_S} = \frac{n_{solute}}{n_{solvent}}\]",
    r"\[\frac{P^o - \frac{P^o}{2}}{\frac{P^o}{2}} = \left[\frac{n_{solute}}{100}\right] 18\]",
    r"\[n_{solute} = \left(\frac{100}{18}\right) = 5.55\]"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 6)",
  note="Genuinely ambiguous; decide which convention to accept. Exact Raoult's law (P_s = x_water P0, so n_solute = n_water = 100/18) gives 5.56, i.e. 6 (Resonance, and the printed solution). The dilute-solution approximation that the question explicitly invokes (relative lowering = n_solute/n_water = 1/2) gives 2.78, i.e. 3 (NTA). 3 is kept as the intended answer; check NTA's final key for 27 Jul 2022 Shift 2 and, if it still says 3, keep 3 but replace the printed solution with the dilute-approximation working (or accept both).")

q(25, "Chemical Kinetics",
  p(r"\(\mathrm{[A] \rightarrow [B]}\)", "Reactant &nbsp; Product",
    r"If formation of compound [B] follows the first order of kinetics and after 70 minutes the concentration of [A] was found to be half of its initial concentration. Then the rate constant of the reaction is \(x \times 10^{-6}\ \mathrm{s^{-1}}\). The value of \(x\) is ________. (Nearest Integer)"),
  [],
  {"value": 165, "tolerance": 0},
  None)

q(26, "General Principles and Processes of Isolation of Elements",
  p("Among the following ores Bauxite, Siderite, Cuprite, Calamine, Haematite, Kaolinite, Malachite, Magnetite, Sphalerite, Limonite, Cryolite, the number of principal ores if iron is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p("<strong>Ore : Formula</strong>",
    r"Bauxite : \(\mathrm{Al_2O_3 \cdot 2H_2O}\)", r"Siderite : \(\mathrm{FeCO_3}\)", r"Cuprite : \(\mathrm{Cu_2O}\)",
    r"Calamine : \(\mathrm{ZnCO_3}\)", r"Haematite : \(\mathrm{Fe_2O_3}\)", r"Kaolinite : \(\mathrm{Al_2(OH)_4Si_2O_5}\)",
    r"Malachite : \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)", r"Magnetite : \(\mathrm{Fe_3O_4}\)", r"Sphalerite : \(\mathrm{ZnS}\)",
    r"Limonite : \(\mathrm{2Fe_2O_3 \cdot 3H_2O}\)", r"Cryolite : \(\mathrm{Na_3AlF_6}\)"))

at(14)

q(27, "The d- and f-Block Elements",
  p("The oxidation state of manganese in the product obtained in a reaction of potassium permanganate and hydrogen peroxide in basic medium is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p("In basic medium",
    r"\(\mathrm{KMnO_4 + H_2O_2 + H_2O \longrightarrow MnO_2 + O_2 + OH^-}\)"))

q(28, "Chemical Bonding and Molecular Structure",
  p("The number of molecule(s) or ion(s) from the following having non-planar structure is ________.",
    r"\(\mathrm{NO_3^-,\ H_2O_2,\ BF_3,\ PCl_3,\ XeF_4,\ SF_4,\ XeO_3,\ PH_4^+,\ SO_3,\ [Al(OH)_4]^-}\)"),
  [],
  {"value": 6, "tolerance": 0},
  p(img(28, 14, (170, 465, 700, 1225), "structures with shapes: PCl3 pyramidal, non planar; SO3 trigonal, planar; [Al(OH)4]- tetrahedral, non planar; BF3 trigonal, planar; NO3- trigonal, planar; H2O2 open book, labelled planar", level=215)),
  note="The solution labels H2O2 (open book structure) as \"planar\", which is a slip: its open-book shape is non-planar, and the answer, 6, counts it (non-planar: H2O2, PCl3, SF4, XeO3, PH4+, [Al(OH)4]-). The solution only works out some of the species.")

q(29, "Coordination Compounds",
  p("The spin only magnetic moment of the complex present in Fehling's reagent is ________ B.M. (Nearest integer)."),
  [],
  {"value": 2, "tolerance": 0},
  None)

at(15)

q(30, "Some Basic Concepts of Chemistry",
  p(img(30, 15, (195, 130, 470, 345), "toluene (5 g) converted to benzaldehyde (92 %): a benzene ring with CH3 goes to a benzene ring with CHO", level=215),
    r"In the above reaction, 5 g of toluene is converted into benzaldehyde with 92% yield. The amount of benzaldehyde produced is ________ \(\times 10^{-2}\) g. (Nearest integer)"),
  [],
  {"value": 530, "tolerance": 0},
  p(r"Mole of toluene \(= \dfrac{5}{92}\) mole",
    r"Mole of benzaldehyde \(= \dfrac{5}{92} \times \dfrac{92}{100}\)",
    r"Weight of benzaldehyde \(= \dfrac{5}{92} \times \dfrac{92}{100} \times 106 = 530 \times 10^{-2}\) gram.",
    r"\(x = 530\)"))

paper.save()
