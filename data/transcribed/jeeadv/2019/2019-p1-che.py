"""JEE Advanced 2019 Paper 1, Chemistry (Q.1 - Q.18 as printed), from the official question paper; worked solutions from Resonance's solutions PDF, matched by content."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(1, "Practical Chemistry",
  p("The green colour produced in the borax bead test of a chromium(III) salt is due to"),
  opts(r"\(\mathrm{Cr(BO_2)_3}\)", r"\(\mathrm{Cr_2(B_4O_7)_3}\)", r"\(\mathrm{Cr_2O_3}\)", r"\(\mathrm{CrB}\)"),
  ["A"],
  p(r"\(\mathrm{Na_2B_4O_7{\cdot}10H_2O \xrightarrow{\Delta} Na_2B_4O_7 \xrightarrow{\Delta} NaBO_2 + B_2O_3}\)",
    r"\(\mathrm{Cr_2O_3 + B_2O_3 \xrightarrow{\Delta} Cr(BO_2)_3}\) (green)"))

q(2, "General Principles and Processes of Isolation of Elements",
  p("Calamine, malachite, magnetite and cryolite, respectively, are"),
  opts(r"\(\mathrm{ZnSO_4, CuCO_3, Fe_2O_3, AlF_3}\)", r"\(\mathrm{ZnSO_4, Cu(OH)_2, Fe_3O_4, Na_3AlF_6}\)",
       r"\(\mathrm{ZnCO_3, CuCO_3{\cdot}Cu(OH)_2, Fe_3O_4, Na_3AlF_6}\)", r"\(\mathrm{ZnCO_3, CuCO_3, Fe_2O_3, Na_3AlF_6}\)"),
  ["C"],
  p(r"(i) Calamine, \(\mathrm{ZnCO_3}\)", r"(ii) Malachite, \(\mathrm{CuCO_3{\cdot}Cu(OH)_2}\)",
    r"(iii) Magnetite, \(\mathrm{Fe_3O_4}\)", r"(iv) Cryolite, \(\mathrm{Na_3AlF_6}\)"))

q(3, "Surface Chemistry",
  p("Molar conductivity (Λm) of aqueous solution of sodium stearate, which behaves as a strong electrolyte, is recorded at varying concentrations (c) of sodium stearate. Which one of the following plots provides the correct representation of micelle formation in the solution?",
    "(critical micelle concentration (CMC) is marked with an arrow in the figures)"),
  opts(img(3, 12, (170, 1080, 430, 1270), "plot of molar conductivity decreasing to CMC then constant"),
       img(3, 12, (595, 1085, 850, 1280), "plot of molar conductivity increasing to CMC then decreasing"),
       img(3, 12, (170, 1340, 430, 1525), "plot of molar conductivity with a kink at CMC and a steeper decrease after it"),
       img(3, 12, (595, 1340, 850, 1525), "plot of molar conductivity decreasing to CMC then increasing")),
  ["C"],
  p(r"As the concentration of sodium stearate increases beyond CMC, stearate ions get clubbed together and form micelles. This abruptly causes the concentration of the current carrier anions to decrease. This is reflected by the sharp change in \(\Lambda_m\) at CMC, followed by greater rate of decrease of \(\Lambda_m\) with \(\sqrt{C}\)."))

at(13)

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct order of acid strength of the following carboxylic acids is",
    img(4, 13, (190, 175, 1000, 310), "four carboxylic acids: (I) propiolic acid HC≡C-COOH, (II) acrylic acid, (III) 4-methoxybenzoic acid, (IV) propanoic acid")),
  opts("III > II > I > IV", "I > II > III > IV", "I > III > II > IV", "II > I > IV > III"),
  ["B"],
  p(r"pKa values:",
    r"(i) \(\mathrm{HC{\equiv}C{-}COOH}\): 1.89",
    r"(ii) \(\mathrm{H_2C{=}CH{-}COOH}\): 4.3",
    r"(iii) 4-\(\mathrm{MeO{-}C_6H_4{-}COOH}\): 4.5",
    r"(iv) \(\mathrm{CH_3{-}CH_2{-}COOH}\): 4.87"))

at(14)

q(5, "The p-Block Elements",
  p(r"A tin chloride <b>Q</b> undergoes the following reactions (not balanced)",
    r"\(\mathrm{Q + Cl^- \rightarrow X}\)",
    r"\(\mathrm{Q + Me_3N \rightarrow Y}\)",
    r"\(\mathrm{Q + CuCl_2 \rightarrow Z + CuCl}\)",
    "X is a monoanion having pyramidal geometry. Both Y and Z are neutral compounds. Choose the correct option(s)"),
  opts(r"The central atom in X is \(sp^3\) hybridized",
       r"There is a coordinate bond in Y",
       r"The oxidation state of the central atom in Z is +2",
       r"The central atom in Z has one lone pair of electrons"),
  ["A", "B"],
  p(r"\(\underset{(Q)}{\mathrm{SnCl_2}} + \mathrm{Cl^-} \longrightarrow \underset{(X)}{\mathrm{SnCl_3^-}}\)",
    r"\(\underset{(Q)}{\mathrm{SnCl_2}} + \mathrm{Me_3N} \longrightarrow \underset{(Y)}{\mathrm{SnCl_2[N(CH_3)_3]}}\)",
    r"\(\underset{(Q)}{\mathrm{SnCl_2}} + \mathrm{2CuCl_2} \longrightarrow \underset{(Z)}{\mathrm{SnCl_4}} + \mathrm{CuCl}\)"),
  multi=True)

at(15)

q(6, "The d- and f-Block Elements",
  p(r"Fusion of \(\mathrm{MnO_2}\) with KOH in presence of \(\mathrm{O_2}\) produces a salt W. Alkaline solution of W upon electrolytic oxidation yields another salt X. The manganese containing ions present in W and X, respectively, are Y and Z. Correct statement(s) is(are)"),
  opts(r"In aqueous acidic solution, Y undergoes disproportionation reaction to give Z and \(\mathrm{MnO_2}\)",
       r"Both Y and Z are coloured and have tetrahedral shape",
       r"Y is diamagnetic in nature while Z is paramagnetic",
       r"In both Y and Z, \(\pi\)-bonding occurs between p-orbitals of oxygen and d-orbitals of manganese"),
  ["A", "B", "D"],
  p(img(6, 11, (170, 960, 620, 1145), "MnO2 with KOH and O2 gives MnO4 2- (Y), which on electrolytic oxidation gives MnO4 - (Z) and in acidic medium gives MnO4 - and MnO2", src="sol")),
  multi=True)

q(7, "Thermodynamics",
  p("Choose the reaction(s) from the following options, for which the standard enthalpy of reaction is equal to the standard enthalpy of formation."),
  opts(r"\(\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(l)}\)", r"\(\mathrm{2C(g) + 3H_2(g) \rightarrow C_2H_6(g)}\)",
       r"\(\frac{3}{2}\mathrm{O_2(g) \rightarrow O_3(g)}\)", r"\(\frac{1}{8}\mathrm{S_8(s) + O_2(g) \rightarrow SO_2(g)}\)"),
  ["C", "D"],
  p(r"<b>Standard enthalpy of formation:</b> &ldquo;The standard enthalpy of formation of a compound is the change in the standard enthalpy when one mole of the compound is formed starting from the requisite amounts of elements in their stable state of aggregation&rdquo;."),
  multi=True)

q(8, "States of Matter",
  p(r"Which of the following statement(s) is(are) correct regarding the root mean square speed (\(U_{rms}\)) and average translational kinetic energy (\(\varepsilon_{av}\)) of a molecule in a gas at equilibrium ?"),
  opts(r"\(U_{rms}\) is doubled when its temperature is increased four times",
       r"\(\varepsilon_{av}\) is doubled when its temperature is increased four times",
       r"\(\varepsilon_{av}\) at a given temperature <b>does not</b> depend on its molecular mass",
       r"\(U_{rms}\) is inversely proportional to the square root of its molecular mass"),
  ["A", "C", "D"],
  p(r"\(\varepsilon_{av} = \frac{3}{2}RT\), \(\quad U_{rms} = \sqrt{\frac{3RT}{M}}\) and \(U_{rms} \propto \frac{1}{\sqrt{M}}\)",
    r"\(\therefore\ \varepsilon_{av}\) doesn't depend on its molecular mass"),
  multi=True)

q(9, "Chemical Bonding and Molecular Structure",
  p("Each of the following options contains a set of four molecules. Identify the option(s) where all four molecules possess permanent dipole moment at room temperature."),
  opts(r"\(\mathrm{BeCl_2, CO_2, BCl_3, CHCl_3}\)", r"\(\mathrm{NO_2, NH_3, POCl_3, CH_3Cl}\)",
       r"\(\mathrm{BF_3, O_3, SF_6, XeF_6}\)", r"\(\mathrm{SO_2, C_6H_5Cl, H_2Se, BrF_5}\)"),
  ["B", "D"],
  p(img(9, 7, (198, 120, 960, 365), "structures of NO2, NH3, POCl3, CH3Cl, SO2, chlorobenzene and H2Se", src="sol")),
  multi=True)

at(16)

q(10, "Structure of Atom",
  p("In the decay sequence,",
    r"\(\mathrm{{}^{238}_{92}U \xrightarrow{-x_1} {}^{234}_{90}Th \xrightarrow{-x_2} {}^{234}_{91}Pa \xrightarrow{-x_3} {}^{234}Z \xrightarrow{-x_4} {}^{230}_{90}Th}\)",
    r"\(x_1, x_2, x_3\) and \(x_4\) are particles/radiation emitted by the respective isotopes. The correct option(s) is(are)"),
  opts(r"\(x_1\) will deflect towards negatively charged plate",
       r"\(x_2\) is \(\beta^-\)",
       r"\(x_3\) is \(\gamma\)-ray",
       r"<b>Z</b> is an isotope of uranium"),
  ["A", "B", "D"],
  p(r"\(x_1 = \alpha\)", r"\(x_2 = \beta\)", r"\(x_3 = \beta\)", r"\(x_4 = \alpha\)"),
  multi=True)

q(11, "Biomolecules",
  p("Which of the following statement(s) is(are) true?"),
  opts(r"Monosaccharides <b>cannot</b> be hydrolysed to give polyhydroxy aldehydes and ketones",
       r"Oxidation of glucose with bromine water gives glutamic acid",
       r"Hydrolysis of sucrose gives dextrorotatory glucose and laevorotatory fructose",
       r"The two six-membered cyclic hemiacetal forms of D-(+)-glucose are called anomers"),
  ["A", "C", "D"],
  p(img(11, 8, (205, 140, 395, 325), "alpha-D-glucopyranose", src="sol") + " and " + img(11, 8, (455, 140, 640, 325), "beta-D-glucopyranose", src="sol") + " are anomers of each other.",
    r"(C) Sucrose \(\xrightarrow{H^+/H_2O}\) D(+)Glucose [dextrorotatory] + D(+)Fructose [laevorotatory]",
    r"(B) Oxidation of glucose with bromine water gives gluconic acid."),
  multi=True)

at(17)

q(12, "Hydrocarbons",
  p("Choose the correct option(s) for the following set of reactions",
    img(12, 17, (190, 150, 925, 395), "C6H10O with (i) MeMgBr (ii) H2O gives Q; Q with conc. HCl gives S; Q with 20% H3PO4 at 360 K gives R; R with (i) H2, Ni (ii) Br2, hv gives T; R with HBr and benzoyl peroxide, heat gives U")),
  opts(img(12, 17, (220, 500, 530, 635), "S is 3-chloro-1-methylcyclohexene and T is 1-bromo-1-methylcyclohexane"),
       img(12, 17, (645, 500, 950, 635), "U is 1-bromo-1-methylcyclohexane and S is 1-chloro-2-methylcyclohexane"),
       img(12, 17, (220, 730, 530, 865), "S is 1-chloro-1-methylcyclohexane and U is 1-bromo-2-methylcyclohexane"),
       img(12, 17, (640, 730, 960, 865), "U is 1-bromo-2-methylcyclohexane and T is 1-bromo-1-methylcyclohexane")),
  ["C", "D"],
  p(img(12, 10, (170, 960, 660, 1400), "cyclohexanone with CH3MgBr gives 1-methylcyclohexanol Q, which gives S with conc. HCl and R (1-methylcyclohexene) with H3PO4; R gives T with H2/Ni then Br2/hv and U with HBr and benzoyl peroxide", src="sol")),
  multi=True)

at(18)

q(13, "Chemical Bonding and Molecular Structure",
  p(r"Among \(\mathrm{B_2H_6}\), \(\mathrm{B_3N_3H_6}\), \(\mathrm{N_2O}\), \(\mathrm{N_2O_4}\), \(\mathrm{H_2S_2O_3}\) and \(\mathrm{H_2S_2O_8}\), the total number of molecules containing covalent bond between two atoms of the same kind is ______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{N_2O_4,\ H_2S_2O_3,\ N_2O,\ H_2S_2O_8}\)",
    img(13, 15, (170, 530, 910, 670), "structures of N2O, N2O4, H2S2O3 and H2S2O8", src="sol")))

q(14, "The p-Block Elements",
  p(r"At 143 K, the reaction of \(\mathrm{XeF_4}\) with \(\mathrm{O_2F_2}\) produces a xenon compound Y. The total number of lone pair(s) of electrons present on the whole molecule of Y is ______"),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(\mathrm{XeF_4 + O_2F_2 \longrightarrow \underset{(Y)}{XeF_6} + O_2}\)",
    img(14, 13, (170, 495, 312, 632), "structure of XeF6 with one lone pair on Xe", src="sol"),
    "(3 lp on each F and 1 lp on Xe)"))

q(15, "Equilibrium",
  p(r"For the following reaction, the equilibrium constant \(K_c\) at 298 K is \(1.6 \times 10^{17}\).",
    r"\(\mathrm{Fe^{2+}(aq) + S^{2-}(aq) \rightleftharpoons FeS(s)}\)",
    r"When equal volumes of 0.06 M \(\mathrm{Fe^{2+}(aq)}\) and 0.2 M \(\mathrm{S^{2-}(aq)}\) solutions are mixed, the equilibrium concentration of \(\mathrm{Fe^{2+}(aq)}\) is found to be \(Y \times 10^{-17}\) M. The value of Y is ______"),
  [],
  {"value": 8.9, "tolerance": 0.2},
  p(r"\(\mathrm{Fe^{2+}(aq) + S^{2-}(aq) \rightleftharpoons FeS(s)}\), \(K_c = 1.6 \times 10^{17}\)",
    r"Initial: 0.06 M, 0.2 M. After mixing: 0.03 M, 0.1 M. At equilibrium: ?, 0.07 M",
    r"\(1.6 \times 10^{17} = \frac{1}{[\mathrm{Fe^{2+}}] \times 0.07}\)",
    r"or \([\mathrm{Fe^{2+}}] = \frac{10^{-17}}{1.6 \times 0.07} = \frac{10^{-15}}{11.2} = \frac{100}{11.2} \times 10^{-17} = 8.928 \times 10^{-17} = Y \times 10^{-17}\)",
    "Answer after rounding is = 8.93", "Answer after truncation is = 8.92"),
  note="Official key accepts 8.70 to 9.10 (Resonance: 8.92).")

q(16, "Solutions",
  p(r"On dissolving 0.5 g of a non-volatile non-ionic solute to 39 g of benzene, its vapor pressure decreases from 650 mm Hg to 640 mm Hg. The depression of freezing point of benzene (in K) upon addition of the solute is ______",
    r"(Given data: Molar mass and the molal freezing point depression constant of benzene are 78 g mol<sup>&minus;1</sup> and 5.12 K kg mol<sup>&minus;1</sup>, respectively)"),
  [],
  {"value": 1.015, "tolerance": 0.045},
  p(r"\(\frac{P^0 - P_s}{P_s} = i\left[\frac{n_{solute}}{n_{solvent}}\right]\)",
    r"\(\frac{650 - 640}{640} = 1 \times \frac{0.5 \times 78}{M \times 39} \Rightarrow M_{solute} = 64\) gm",
    r"\(\Delta T_f = K_f \times m = 5.12 \times \frac{0.5 \times 1000}{64 \times 39} \Rightarrow \Delta T_f = 1.02\)"),
  note="Official key accepts 0.97 to 1.06 (Resonance: 1.02).")

q(17, "Chemical Kinetics",
  p(r"Consider the kinetic data given in the following table for the reaction A + B + C \(\rightarrow\) Product.")
  + "<table><tr><th>Experiment No.</th><th>[A] (mol dm<sup>&minus;3</sup>)</th><th>[B] (mol dm<sup>&minus;3</sup>)</th><th>[C] (mol dm<sup>&minus;3</sup>)</th><th>Rate of reaction (mol dm<sup>&minus;3</sup> s<sup>&minus;1</sup>)</th></tr>"
    "<tr><td>1</td><td>0.2</td><td>0.1</td><td>0.1</td><td>6.0 &times; 10<sup>&minus;5</sup></td></tr>"
    "<tr><td>2</td><td>0.2</td><td>0.2</td><td>0.1</td><td>6.0 &times; 10<sup>&minus;5</sup></td></tr>"
    "<tr><td>3</td><td>0.2</td><td>0.1</td><td>0.2</td><td>1.2 &times; 10<sup>&minus;4</sup></td></tr>"
    "<tr><td>4</td><td>0.3</td><td>0.1</td><td>0.1</td><td>9.0 &times; 10<sup>&minus;5</sup></td></tr></table>"
  + p(r"The rate of the reaction for [A] = 0.15 mol dm<sup>&minus;3</sup>, [B] = 0.25 mol dm<sup>&minus;3</sup> and [C] = 0.15 mol dm<sup>&minus;3</sup> is found to be \(Y \times 10^{-5}\) mol dm<sup>&minus;3</sup>s<sup>&minus;1</sup>. The value of Y is ______"),
  [],
  {"value": 6.75, "tolerance": 0.05},
  p(r"\(r = k[A]^a[B]^b[C]^c\)",
    "by experiment no. 1 &amp; 2: b = 0", "by experiment no. 1 &amp; 3: c = 1", "by experiment no. 1 &amp; 4: a = 1",
    r"\(r = k[A]^1[B]^0[C]^1\)",
    r"From Ex. no. 1: \(6 \times 10^{-5} = k(0.2)(0.1)\), \(k = 3 \times 10^{-3}\)",
    r"Given [A] = 0.15, [B] = 0.25, [C] = 0.15",
    r"\(r = 3 \times 10^{-3} \times 0.15 \times 1 \times 0.15 = 3 \times 0.025 \times 10^{-3} = 6.75 \times 10^{-5}\) mol L<sup>&minus;1</sup> sec<sup>&minus;1</sup>",
    "Y = 6.75"),
  note="Official key accepts 6.70 to 6.80 (Resonance: 6.75).")

at(19)

q(18, "Amines",
  p("Schemes 1 and 2 describe the conversion of P to Q and R to S, respectively. Scheme 3 describes the synthesis of T from Q and S. The total number of Br atoms in a molecule of T is ______",
    img(18, 19, (200, 235, 630, 850), "Scheme 1: aniline P with (i) Br2 excess, H2O (ii) NaNO2, HCl, 273 K (iii) CuCN/KCN (iv) H3O+, heat (v) SOCl2, pyridine gives Q. Scheme 2: benzene R with (i) oleum (ii) NaOH, heat (iii) H+ (iv) Br2, CS2, 273 K gives S. Scheme 3: S with (i) NaOH (ii) Q gives T")),
  [],
  {"value": 4, "tolerance": 0},
  p("Scheme 1:",
    img(18, 14, (170, 662, 1090, 1030), "aniline to 2,4,6-tribromoaniline, diazonium salt, nitrile, carboxylic acid and acid chloride Q", src="sol"),
    "Scheme 2:",
    img(18, 14, (170, 1040, 840, 1240), "benzene to benzenesulfonic acid, phenol and 4-bromophenol S", src="sol"),
    "Scheme 3:",
    img(18, 15, (170, 125, 1040, 330), "4-bromophenoxide attacks acid chloride Q to give ester T", src="sol")))

paper.save()
