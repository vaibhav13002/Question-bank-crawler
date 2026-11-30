"""12 Apr 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s1-che")
q, img, at = paper.q, paper.img, paper.at

PB = "The p-Block Elements"
GOC = "Organic Chemistry: Some Basic Principles and Techniques"
PHENOL = "Alcohols, Phenols and Ethers"
HC = "Hydrocarbons"
COORD = "Coordination Compounds"
DF = "The d- and f-Block Elements"

at(22)

q(1, PB,
  p("The basic structural unit of feldspar, zeolites, mica, and asbestos is:"),
  opts(img(1, 22, (185, 455, 392, 568), "A repeating unit: silicon atom carrying R above and R below, bonded to oxygen, in brackets with subscript n, with R = Me"),
       r"\(\mathrm{(SiO_4)^{4-}}\)",
       r"\(\mathrm{(SiO_3)^{2-}}\)",
       r"\(\mathrm{SiO_2}\)"),
  ["B"],
  p(r"Feldspar, zeolites, mica and asbestos are silicates which contain \(\mathrm{SiO_4^{4-}}\) basic unit"))

q(2, "Polymers",
  p("Which of the following is a thermosetting polymer?"),
  opts("Bakelite", "Nylon 6", "PVC", "Buna-N"),
  ["A"],
  p("Bakelite is a thermosetting polymer, thermosetting polymers are also called as 3D-polymer or cross link polymer."))

q(3, "Environmental Chemistry",
  p("The correct set of species responsible for the photochemical smog is:"),
  opts(r"\(\mathrm{NO, NO_2, O_3}\) and hydrocarbons",
       r"\(\mathrm{N_2, NO_2}\) and hydrocarbons",
       r"\(\mathrm{CO_2, NO_2, SO_2}\) and hydrocarbons",
       r"\(\mathrm{N_2, O_2, O_3}\) and hydrocarbons"),
  ["A"],
  p(r"\(\mathrm{NO, NO_2, O_3}\), hydrocarbon are the factors which causes smog."))

q(4, PHENOL,
  p("The major product of the following reaction is :",
    img(4, 22, (490, 1030, 730, 1160),
        "A benzene ring with an OH group at one position and a three-carbon chain ending in OH at the meta position (HO-CH2CH2CH2-), shown reacting with (1) CrO3, (2) SOCl2/heat, (3) heat")),
  opts(img(4, 22, (180, 1165, 385, 1310), "A benzene ring fused to a five-membered ring containing a ketone (C=O, indanone), with OH on the benzene ring"),
       img(4, 22, (400, 1165, 605, 1310), "A benzene ring fused to a five-membered ring containing a ketone (indanone), with Cl on the benzene ring"),
       img(4, 22, (615, 1165, 780, 1310), "A benzene ring fused to a five-membered ring containing a ketone next to the ring junction on the other side (indanone), with Cl on the benzene ring"),
       img(4, 22, (830, 1165, 990, 1310), "A benzene ring fused to a five-membered ring containing a ketone next to the ring junction on the other side (indanone), with OH on the benzene ring")),
  ["A"],
  p(img(4, 23, (180, 100, 870, 285),
        "Reaction scheme: the HO-substituted phenol with a propanol side chain, with (1) CrO3/H+, (2) SOCl2, (3) heat, gives the carboxylic acid HOOC-CH2CH2- on the phenol, which with SOCl2 and heat gives 5-hydroxyindan-1-one")))

at(23)

q(5, "Solutions",
  p(r"The mole fraction of a solvent in aqueous solution of a solute is 0.8. The molality (in \(\mathrm{mol\ kg^{-1}}\)) of the aqueous solution is :"),
  opts(r"\(13.88 \times 10^{-1}\)", r"\(13.88 \times 10^{-3}\)", "13.88", r"\(13.88 \times 10^{-2}\)"),
  ["C"],
  p(r"\(x_A = 0.8,\ x_B = 0.2\)",
    r"\(x_B = \dfrac{m M_A}{1000 + m M_A}\) or \(m = \dfrac{1000}{M_A} \times \dfrac{x_B}{1 - x_B}\)",
    r"\(m = \dfrac{1000}{18} \times \dfrac{0.2}{0.8}\)",
    r"\(m = 13.88\)"))

q(6, "Biomolecules",
  p("Glucose and Galactose are having identical configuration in all the positions except position."),
  opts(r"C\(-\)5", r"C\(-\)3", r"C\(-\)2", r"C\(-\)4"),
  ["D"],
  p(r"Glucose and galactose differs in configuration on \(\mathrm{C_4}\)."))

q(7, "The s-Block Elements",
  p("The correct sequence of thermal stability of the following carbonates is :"),
  opts(r"\(\mathrm{BaCO_3 \lt SrCO_3 \lt CaCO_3 \lt MgCO_3}\)",
       r"\(\mathrm{MgCO_3 \lt CaCO_3 \lt SrCO_3 \lt BaCO_3}\)",
       r"\(\mathrm{BaCO_3 \lt CaCO_3 \lt SrCO_3 \lt MgCO_3}\)",
       r"\(\mathrm{MgCO_3 \lt SrCO_3 \lt CaCO_3 \lt BaCO_3}\)"),
  ["B"],
  p("In 2nd group carbonates thermal stability increases down the group due to increase in lattice energy."))

q(8, "Equilibrium",
  p(r"What is the molar solubility of \(\mathrm{Al(OH)_3}\) in 0.2 M NaOH solution ? Given that, solubility product of \(\mathrm{Al(OH)_3} = 2.4 \times 10^{-24}\) :"),
  opts(r"\(3 \times 10^{-22}\)", r"\(3 \times 10^{-19}\)", r"\(12 \times 10^{-21}\)", r"\(12 \times 10^{-22}\)"),
  ["A"],
  p(r"\(\mathrm{Al(OH)_3 \rightleftharpoons Al^{3+} + 3OH^-}\)",
    r"Equilibrium: \(1 - S\), \(S\), \(3S + 0.2\)",
    r"\(\mathrm{NaOH \longrightarrow Na^+ + OH^-}\), giving 0.2 and 0.2",
    r"\(S(3S + 0.2)^3 = K_{sp}\) \(\because 0.2 \gg S\)",
    r"\(S \times 0.008 = 2.4 \times 10^{-24}\)",
    r"\(S = 3 \times 10^{-22}\)"))

at(24)

q(9, PHENOL,
  p("The major products of the following reaction are:",
    img(9, 24, (470, 140, 750, 295),
        "4-Chlorophenol (benzene ring with OH at the top and Cl at the bottom) reacting with (1) CHCl3/aq. NaOH, (2) HCHO, NaOH (conc.), (3) H3O+")),
  opts(img(9, 24, (185, 300, 520, 455), "2,5-Dihydroxybenzyl alcohol type structure: benzene ring with OH at the top, CH2OH at the upper right and OH at the bottom, followed by the words and Formic acid"),
       img(9, 24, (615, 300, 940, 455), "Benzene ring with OH at the top, CH2OH at the upper right and Cl at the bottom, followed by the words and Formic acid"),
       img(9, 24, (185, 462, 520, 620), "Benzene ring with OH at the top, COOH at the upper right and Cl at the bottom, followed by the words and Methanol"),
       img(9, 24, (615, 462, 940, 620), "Benzene ring with OH at the top, COOH at the upper right and OH at the bottom, followed by the words and Methanol")),
  ["B"],
  p(img(9, 24, (180, 650, 940, 815),
        "Reaction scheme: 4-chlorophenol with CHCl3 + NaOH gives 5-chlorosalicylaldehyde (OH and CHO adjacent, Cl para to OH); this with HCHO, NaOH/heat and then H3O+ gives the benzyl alcohol (CH2OH in place of CHO) plus HCOOH")))

q(10, "Biomolecules",
  p("Which of the following statements is not true about RNA?"),
  opts("It controls the synthesis of protein", "It is present in the nucleus of the cell",
       "It usually does not replicate", r"It has always double stranded \(\alpha\)-helix structure"),
  ["D"],
  p("RNA is single stranded helix structure"))

q(11, "Surface Chemistry",
  p("Peptization is a:"),
  opts("process of converting soluble particles to form colloidal solution",
       "process of converting precipitate into colloidal solution",
       "process of bringing colloidal molecule into solution",
       "process of converting a colloidal solution into precipitate"),
  ["B"],
  p("Peptization is a process of converting precipitate into colloidal solution."))

at(25)

q(12, "Thermodynamics",
  p(r"Enthalpy of sublimation of iodine is 24 cal \(\mathrm{g^{-1}}\) at 200 \(^\circ\)C. If specific heat of \(\mathrm{I_2(s)}\) and \(\mathrm{I_2}\) (vap) are 0.055 and 0.031 cal \(\mathrm{g^{-1}K^{-1}}\) respectively, then enthalpy of sublimation of iodine at 250\(^\circ\)C in cal \(\mathrm{g^{-1}}\) is :"),
  opts("2.85", "22.8", "11.4", "5.7"),
  ["B"],
  p(r"\(\mathrm{I_{2(s)} \rightleftharpoons I_{2(g)}}\), \(\Delta H_r = 24\)",
    r"\(\Delta H_{r,T_2} - \Delta H_{r,T_1} = \Delta C_p (T_2 - T_1)\)",
    r"\(\Delta H_{r,250} - 24 = (0.031 - 0.055) \times 50\)",
    r"\(\Delta H_{r,250} = 24 - 1.2 = 22.8\)"))

q(13, "General Principles and Processes of Isolation of Elements",
  p("The idea of froth floatation method came from a person X and this method is related to the process Y of ores. X and Y, respectively, are :"),
  opts("washer woman and concentration", "fisher woman and concentration",
       "washer man and reduction", "fisher man and reduction"),
  ["A"],
  p("froth floatation is used for concentration for sulphide ore"))

q(14, "Structure of Atom",
  p("The electrons are more likely to be found :",
    img(14, 25, (465, 525, 755, 750),
        "Graph of wave function psi(x) against x: a positive hump labelled a on the left of the vertical axis, the curve crossing the axis at the origin labelled b, and a negative dip labelled c on the right")),
  opts("in the region a and c", "only in the region c", "in the region a and b", "only in the region a"),
  ["A"],
  p(img(14, 25, (180, 870, 470, 1040),
        "Graph of probability (psi squared) against x: two equal humps labelled a on the left and mirror-image on the right, with the curve touching zero at the origin labelled b"),
    "At a & c, probability of finding electron is maximum"))

q(15, GOC,
  p(r"An organic compound 'A' is oxidized with \(\mathrm{Na_2O_2}\) followed by boiling with \(\mathrm{HNO_3}\). The resultant solution is then treated with ammonium molybdate to yield a yellow precipitate. Based on above observation, the element present in the given compound is:"),
  opts("Fluorine", "Phosphorus", "Nitrogen", "Sulphur"),
  ["B"],
  p("This is qualitative test for phosphorous",
    r"\(\mathrm{P + Na_2O_2 \longrightarrow Na_3PO_4 \xrightarrow{3HNO_3} H_3PO_4 + 3NaNO_3}\)",
    r"\(\mathrm{H_3PO_4 + 12(NH_4)MoO_4 + 21HNO_3 \longrightarrow (NH_4)_3PO_4.12MoO_3 + 21\ NH_4NO_3 + 12\ H_2O}\) (ammonium molybdate; yellow ppt)"))

at(26)

q(16, HC,
  p(r"But-2-ene on reaction with alkaline \(\mathrm{KMnO_4}\) at elevated temperature followed by acidification will give:"),
  opts(r"one molecule of \(\mathrm{CH_3CHO}\) and one molecule of \(\mathrm{CH_3COOH}\)",
       r"2 molecules of \(\mathrm{CH_3COOH}\)",
       r"\(\mathrm{CH_3-CH(OH)-CH(OH)-CH_3}\)",
       r"2 molecules of \(\mathrm{CH_3CHO}\)"),
  ["B"],
  p(r"\(\mathrm{CH_3-CH=CH-CH_3 \xrightarrow[H^+/\Delta]{KMnO_4} 2CH_3COOH}\)"))

q(17, "Thermodynamics",
  p("An ideal gas is allowed to expand from 1 L to 10 L against a constant external pressure of 1 bar. The work done in kJ is:"),
  opts("+10.0", r"\(-9.0\)", r"\(-2.0\)", r"\(-0.9\)"),
  ["D"],
  p(r"\(w = -P_{ext}(V_2 - V_1)\)",
    r"\(= -1(10 - 1)\)",
    r"\(= -9\) L-bar",
    r"\(= -9 \times 100\) J (1 L-bar = 100 J)",
    r"\(= -0.9\) kJ"))

q(18, HC,
  p(r"The major product of the following addition reaction is :",
    r"\(\mathrm{H_3C-CH=CH_2 \xrightarrow{Cl_2/H_2O}}\)"),
  opts(r"\(\mathrm{H_3C-CH(OH)-CH_2Cl}\)",
       img(18, 26, (615, 685, 745, 742), "A three-membered ring containing oxygen (epoxide) with a methyl group attached to one carbon"),
       r"\(\mathrm{CH_3-CH(Cl)-CH_2OH}\)",
       r"\(\mathrm{H_3C-CO-CH_3}\) (acetone)"),
  ["A"],
  p(r"\(\mathrm{H_3C-CH=CH_2 \xrightarrow{Cl_2/H_2O} H_3C-CH(OH)-CH_2Cl}\)"))

q(19, "The Solid State",
  p(r"An element has a face-centred cubic (fcc) structure with a cell edge of a. The distance between the centres of two nearest tetrahedral voids in the lattice is:"),
  opts("a", r"\(\dfrac{3}{2}a\)", r"\(\dfrac{a}{2}\)", r"\(\sqrt{2}a\)"),
  ["C"],
  p(img(19, 26, (180, 1120, 350, 1355),
        "A cube with a body diagonal drawn; two tetrahedral voids (TV) are marked near one edge, with distances a/4, a/2 and a/4 marked along the bottom edge"),
    r"Minimum distance between two tetrahedral voids is \(\dfrac{a}{2}\)"))

at(27)

q(20, "Chemical Kinetics",
  p(r"In the following reaction; \(xA \rightarrow yB\)",
    r"\(\log_{10}\left[-\dfrac{d[A]}{dt}\right] = \log_{10}\left[\dfrac{d[B]}{dt}\right] + 0.3010\)",
    "'A' and 'B' respectively can be :"),
  opts("n-Butane and Iso-butane", r"\(\mathrm{C_2H_4}\) and \(\mathrm{C_4H_8}\)",
       r"\(\mathrm{C_2H_4}\) and \(\mathrm{C_6H_6}\)", r"\(\mathrm{N_2O_4}\) and \(\mathrm{NO_2}\)"),
  ["B"],
  p(r"\(xA \longrightarrow yB\)",
    r"\(-\dfrac{1}{x}\dfrac{\Delta A}{dt} = +\dfrac{1}{y}\dfrac{\Delta B}{dt}\)",
    r"\(-\dfrac{\Delta A}{dt} = +\dfrac{x}{y}\dfrac{\Delta B}{dt}\) ____(1)",
    r"\(\because \log\left[-\dfrac{dA}{dt}\right] = \log\left[+\dfrac{dB}{dt}\right] + \log 2\)",
    r"\(-\dfrac{dA}{dt} = +\dfrac{2}{1}\dfrac{dB}{dt}\) ____(2)",
    "Compare (1) & (2)",
    r"\(x = 2,\ y = 1\)",
    r"\(\mathrm{2C_2H_4 \rightleftharpoons C_4H_8}\)"))

q(21, COORD,
  p(r"The complex ion that will lose its crystal field stabilization energy upon oxidation of its metal to +3 state is :",
    img(21, 27, (375, 735, 615, 826),
        "Structure of phen (1,10-phenanthroline): three fused six-membered rings with two nitrogen atoms at the bottom, each in the outer rings, facing each other"),
    "(Phen = the structure above, and ignore pairing energy)"),
  opts(r"\(\mathrm{[Fe(phen)_3]^{2+}}\)", r"\(\mathrm{[Zn(phen)_3]^{2+}}\)",
       r"\(\mathrm{[Co(phen)_3]^{2+}}\)", r"\(\mathrm{[Ni(phen)_3]^{2+}}\)"),
  ["A"],
  p(r"In the complexes of \(\mathrm{Fe^{2+}, Co^{2+}, Ni^{2+}}\) upon oxidation, complexes of \(\mathrm{Fe^{3+}, Co^{2+}}\) & \(\mathrm{Ni^{3+}}\) stabilizes whereas in case of removing 3rd electron from Zn becomes difficult."))

q(22, HC,
  p("The major product(s) obtained in the following reaction is/are :",
    img(22, 27, (515, 985, 710, 1095),
        "Cyclohexene with a bromine atom on the carbon next to the allylic carbon (3-bromocyclohexene), reacting with (i) KOtBu, (ii) O3/Me2S")),
  opts(img(22, 27, (185, 1118, 410, 1172), "A chain OHC-CH2-CH2-CH=CH-CHO drawn as a zigzag with an aldehyde at each end and a double bond near one end"),
       img(22, 27, (615, 1090, 845, 1166), "A chain OHC-CH2-CH(OtBu)-CH2-CH2-CHO drawn as a zigzag with an O-tert-butyl group on the middle carbon and an aldehyde at each end"),
       img(22, 27, (185, 1176, 360, 1206), "A chain OHC-CH2-CH2-CHO drawn as a zigzag"),
       img(22, 27, (615, 1165, 950, 1215), "Two products: OHC-CH2-CH2-CHO (drawn as a zigzag with a CHO branch) and OHC-CHO")),
  ["D"],
  p(img(22, 27, (180, 1265, 780, 1385),
        "Reaction scheme: 3-bromocyclohexene with KOBu-t gives cyclohexa-1,3-diene; with O3 then Me2S this gives OHC-CH2-CH2-CHO plus OHC-CHO (glyoxal)")))

at(28)

q(23, "Classification of Elements and Periodicity in Properties",
  p("The group number, number of valence electrons, and valency of an element with atomic number 15, respectively, are:"),
  opts("16, 6 and 3", "15, 6 and 12", "16, 5 and 2", "15, 5 and 3"),
  ["D"],
  p(r"\(Z = 15\) (\(\mathrm{3s^2\,3p^3}\))",
    "Group No. = 15",
    r"Valence \(\mathrm{e^-}\)s = 5",
    "Valence = 3"))

q(24, COORD,
  p("Complete removal of both the axial ligands (along the z-axis) from an octahedral complex leads to which of the following splitting patterns? (relative orbital energies not on scale)."),
  opts(img(24, 28, (185, 455, 365, 615), "Energy diagram, energy increasing upwards. From the top: d(x2-y2), d(xy), d(z2), and the lowest level is a degenerate pair d(xz), d(yz)"),
       img(24, 28, (405, 455, 585, 615), "Energy diagram, energy increasing upwards. From the top: d(x2-y2), d(z2), a degenerate pair d(yz), d(xz), and the lowest level d(xy)"),
       img(24, 28, (620, 455, 800, 615), "Energy diagram, energy increasing upwards. From the top: d(z2), d(x2-y2), a degenerate pair d(xz), d(yz), and the lowest level d(xy)"),
       img(24, 28, (835, 455, 1015, 615), "Energy diagram, energy increasing upwards. From the top: d(x2-y2), d(z2), d(xy), and the lowest level a degenerate pair d(xz), d(yz)")),
  ["A"],
  p("In this case, this leads to square planar complex",
    img(24, 28, (185, 685, 335, 840),
        "Energy diagram for a square planar complex, energy increasing upwards. From the top: d(x2-y2), d(xy), d(z2), and the lowest level a degenerate pair d(xz), d(yz)")))

q(25, "Some Basic Concepts of Chemistry",
  p(r"5 moles of \(\mathrm{AB_2}\) weigh \(125 \times 10^{-3}\) kg and 10 moles of \(\mathrm{A_2B_2}\) weigh \(300 \times 10^{-3}\) kg. The molar mass of A (\(M_A\)) and molar mass of B (\(M_B\)) in kg mol\(^{-1}\) are:"),
  opts(r"\(M_A = 10 \times 10^{-3}\) and \(M_B = 5 \times 10^{-3}\)",
       r"\(M_A = 25 \times 10^{-3}\) and \(M_B = 50 \times 10^{-3}\)",
       r"\(M_A = 5 \times 10^{-3}\) and \(M_B = 10 \times 10^{-3}\)",
       r"\(M_A = 50 \times 10^{-3}\) and \(M_B = 25 \times 10^{-3}\)"),
  ["C"],
  p(r"\(5 = \dfrac{125}{M_A + 2M_B}\)",
    r"\(M_A + 2M_B = 25\) ....(i)",
    r"\(10 = \dfrac{300}{2M_A + 2M_B}\)",
    r"\(2M_A + 2M_B = 30\) ....(2)",
    "Solving (1) & (2) ;",
    r"\(M_A = 5\) g/mol \(= 5 \times 10^{-3}\) kg/mol",
    r"\(M_B = 10\) g/mol \(= 10 \times 10^{-3}\) kg/mol"),
  key="Verified on review (Career Point key: option 3)",
  note="The source prints the mass of 5 moles of AB2 as 125 x 10^-5 kg, for which no option fits; restored it to 125 x 10^-3 kg, the value the solution uses. Then M_A + 2M_B = 25 g and 2M_A + 2M_B = 30 g give M_A = 5 g/mol and M_B = 10 g/mol, option 3.")

at(29)

q(26, GOC,
  p(r"The increasing order of the \(\mathrm{pK_b}\) of the following compound is:",
    img(26, 29, (180, 150, 960, 425),
        "Four diaryl thioureas, each with the group N(H)-C(=S)-N(H) joining a phenyl ring to a para-substituted phenyl ring: (A) para-F, (B) para-CH3O, (C) para-O2N, (D) para-H3C")),
  opts(r"(C) \(\lt\) (A) \(\lt\) (D) \(\lt\) (B)", r"(B) \(\lt\) (D) \(\lt\) (C) \(\lt\) (A)",
       r"(B) \(\lt\) (D) \(\lt\) (A) \(\lt\) (C)", r"(A) \(\lt\) (C) \(\lt\) (D) \(\lt\) (B)"),
  ["C"],
  p(r"Electron-donating groups on the ring make the N more basic (lower \(\mathrm{pK_b}\)); electron-withdrawing groups make it less basic (higher \(\mathrm{pK_b}\)).",
    r"B: \(-\mathrm{OCH_3}\) (\(+M\)); D: \(-\mathrm{CH_3}\) (\(+I\), hyperconjugation); A: \(-\mathrm{F}\) (\(-I\)); C: \(-\mathrm{NO_2}\) (\(-M\), \(-I\))",
    r"Increasing order of \(\mathrm{pK_b}\): B \(\lt\) D \(\lt\) A \(\lt\) C"),
  key="Verified on review (Career Point key: option 3)",
  note="The printed solution gave A < C < D < B with the effects of F and NO2 swapped, contradicting its key. Electron-donating OCH3 and CH3 raise the basicity (lower pKb) and electron-withdrawing F and NO2 lower it, so pKb increases B < D < A < C, option 3; the solution was corrected to this.")

q(27, "Redox Reactions",
  p("An example of a disproportionation reaction is :"),
  opts(r"\(\mathrm{2NaBr + Cl_2 \longrightarrow 2NaCl + Br_2}\)",
       r"\(\mathrm{2KMnO_4 \longrightarrow K_2MnO_4 + MnO_2 + O_2}\)",
       r"\(\mathrm{2CuBr \longrightarrow CuBr_2 + Cu}\)",
       r"\(\mathrm{2MnO_4^- + 10I^- + 16H^+ \longrightarrow 2Mn^{2+} + 5I_2 + 8H_2O}\)"),
  ["C"],
  p(r"\(\mathrm{2\overset{+1}{Cu}Br \longrightarrow \overset{+2}{Cu}Br_2 + \overset{0}{Cu}}\)"))

q(28, PB,
  p("The correct statement among the following is :"),
  opts(r"\(\mathrm{(SiH_3)_3N}\) is planar and more basic than \(\mathrm{(CH_3)_3N}\)",
       r"\(\mathrm{(SiH_3)_3N}\) is pyramidal and more basic than \(\mathrm{(CH_3)_3N}\)",
       r"\(\mathrm{(SiH_3)_3N}\) is pyramidal and less basic than \(\mathrm{(CH_3)_3N}\)",
       r"\(\mathrm{(SiH_3)_3N}\) is planar and less basic than \(\mathrm{(CH_3)_3N}\)"),
  ["D"],
  p(img(28, 29, (180, 1155, 540, 1355),
        "Two structures: on the left trisilylamine, N bonded to three SiH3 groups with dotted pi-bonding lines, labelled Planar and Less Basic; on the right trimethylamine, N with a lone pair drawn above and three CH3 groups, labelled Pyramidal and More Basic")))

at(30)

q(29, "Electrochemistry",
  p("Given",
    r"\(\mathrm{Co^{3+} + e^- \rightarrow Co^{2+}}\); \(E^\circ = +1.81\) V",
    r"\(\mathrm{Pb^{4+} + 2e^- \rightarrow Pb^{2+}}\); \(E^\circ = +1.67\) V",
    r"\(\mathrm{Ce^{4+} + e^- \rightarrow Ce^{3+}}\); \(E^\circ = +1.61\) V",
    r"\(\mathrm{Bi^{3+} + 3e^- \rightarrow Bi}\); \(E^\circ = +0.20\) V",
    "Oxidizing power of the species will increase in the order:"),
  opts(r"\(\mathrm{Co^{3+} \lt Ce^{4+} \lt Bi^{3+} \lt Pb^{4+}}\)",
       r"\(\mathrm{Co^{3+} \lt Pb^{4+} \lt Ce^{4+} \lt Bi^{3+}}\)",
       r"\(\mathrm{Ce^{4+} \lt Pb^{4+} \lt Bi^{3+} \lt Co^{3+}}\)",
       r"\(\mathrm{Bi^{3+} \lt Ce^{4+} \lt Pb^{4+} \lt Co^{3+}}\)"),
  ["D"],
  p("Higher reduction potential, higher oxidizing power.",
    r"\(\mathrm{Bi^{3+} \lt Ce^{4+} \lt Pb^{4+} \lt Co^{3+}}\)"))

q(30, DF,
  p("The metal that gives hydrogen gas upon treatment with both acid as well as base is:"),
  opts("mercury", "zinc", "iron", "magnesium"),
  ["B"],
  p(r"\(\mathrm{Zn + NaOH_{(dil)} \longrightarrow H_2\uparrow}\)",
    r"\(\mathrm{Zn + 2HCl_{(dil)} \longrightarrow H_2\uparrow}\)"))

paper.save()
