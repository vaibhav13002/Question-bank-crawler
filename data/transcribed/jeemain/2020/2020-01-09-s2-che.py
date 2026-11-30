"""9 Jan 2020 Shift 2, Chemistry (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
COORD = "Coordination Compounds"
ENV = "Environmental Chemistry"
KIN = "Chemical Kinetics"
HAL = "Haloalkanes and Haloarenes"

at(13)

q(1, "Electrochemistry",
  p("Amongst the following, the form of water with the lowest ionic conductance at 298 K is :"),
  opts("sea water", "distilled water", "saline water used for intravenous injection", "water from a well"),
  ["B"],
  p(r"The form of \(\mathrm{H_2O}\) with the lowest ionic conductance at 298 K is distilled water."))

q(2, COORD,
  p("The correct order of the spin-only magnetic moments of the following complexes is :",
    r"(I) \(\mathrm{[Cr(H_2O)_6]Br_2}\)",
    r"(II) \(\mathrm{Na_4[Fe(CN)_6]}\)",
    r"(III) \(\mathrm{Na_3[Fe(C_2O_4)_3]}\) (\(\Delta_0 \gt P\))",
    r"(IV) \(\mathrm{(Et_4N)_2[CoCl_4]}\)"),
  opts(r"(I) \(\gt\) (IV) \(\gt\) (III) \(\gt\) (II)",
       r"(II) \(\approx\) (I) \(\gt\) (IV) \(\gt\) (III)",
       r"(III) \(\gt\) (I) \(\gt\) (IV) \(\gt\) (II)",
       r"(III) \(\gt\) (I) \(\gt\) (II) \(\gt\) (IV)"),
  ["A"],
  p(r"\(\mathrm{[Cr(H_2O)_6]Br_2}\) : \(\mathrm{Cr^{2+}}\) = [Ar] \(4s^0\,3d^4\), \(t_{2g}^3\,e_g^1\); n = 4, \(\mu = \sqrt{n(n+2)} = \sqrt{24}\) BM",
    r"\(\mathrm{Na_4[Fe(CN)_6]}\) : \(\mathrm{Fe^{2+}}\) = [Ar] \(4s^0\,3d^6\), \(t_{2g}^6\,e_g^0\); n = 0, \(\mu = 0\)",
    r"\(\mathrm{Na_3[Fe(C_2O_4)_3]}\) : \(\mathrm{Fe^{3+}}\) = [Ar] \(3d^5\), \(t_{2g}^5\,e_g^0\); n = 1, \(\mu = \sqrt{3}\) BM",
    r"\(\mathrm{(Et_4N)_2[CoCl_4]}\) : \(\mathrm{Co^{2+}}\) = [Ar] \(3d^7\), \(e_g^4\,t_{2g}^3\); n = 3, \(\mu = \sqrt{15}\) BM"))

q(3, "Polymers",
  p("Which polymer has 'chiral' monomer(s) ?"),
  opts("Nylon 6, 6", "Neoprene", "PHBV", "Buna-N"),
  ["C"],
  p(img(3, 14, (110, 100, 830, 320),
        "Structure of PHBV: a polyester chain with repeating units -O-CH(CH3)-CH2-C(=O)- and -O-CH(C2H5)-CH2-C(=O)-, repeated n times. Monomers: CH3-CH(OH)-CH2-COOH (3-hydroxybutanoic acid) and CH3-CH2-CH(OH)-CH2-COOH (3-hydroxypentanoic acid), each with the carbon bearing OH marked with a star as chiral")))

at(14)

q(4, "Classification of Elements and Periodicity in Properties",
  p(r"The first and second ionisation enthalpies of a metal are 496 and 4560 kJ \(\mathrm{mol^{-1}}\), respectively. How many moles of HCl and \(\mathrm{H_2SO_4}\), respectively, will be needed to react completely with 1 mole of the metal hydroxide ?"),
  opts("1 and 1", "1 and 2", "2 and 0.5", "1 and 0.5"),
  ["D"],
  p(r"Metal : first ionisation enthalpy = 496 kJ/mol, second ionisation enthalpy = 4560 kJ/mol.",
    "According to the given information, the metal belongs to group 1, i.e. it forms a monovalent cation.",
    r"\(\underset{\text{1 mole}}{\mathrm{MOH}} + \underset{\text{1 mole}}{\mathrm{HCl}} \rightarrow \mathrm{MCl} + \mathrm{H_2O}\)",
    r"\(\underset{\text{1 mole}}{\mathrm{2MOH}} + \underset{\text{1/2 mole}}{\mathrm{H_2SO_4}} \rightarrow \mathrm{M_2SO_4} + \mathrm{H_2O}\)"))

q(5, "The s-Block Elements",
  p(r"Among the statements (a) – (d), the correct ones are :",
    "(a) Lithium has the highest hydration enthalpy among the alkali metals.",
    "(b) Lithium chloride is insoluble in pyridine.",
    "(c) Lithium cannot form ethynide upon its reaction with ethyne",
    r"(d) Both lithium and magnesium react slowly with \(\mathrm{H_2O}\)"),
  opts("(a), (b) and (d) only", "(a) and (d) only", "(b) and (c) only", "(a), (c) and (d) only"),
  ["D"],
  p("Lithium has the highest hydration enthalpy among the alkali metals due to small size.",
    "Lithium chloride is covalent in nature so it's soluble in non-polar solvent.",
    r"Lithium and magnesium react slowly with \(\mathrm{H_2O}\)."))

q(6, "Equilibrium",
  p(r"The solubility product of \(\mathrm{Cr(OH)_3}\) at 298 K is \(6.0 \times 10^{-31}\). The concentration of hydroxide ions in a saturated solution of \(\mathrm{Cr(OH)_3}\) will be :"),
  opts(r"\((18 \times 10^{-31})^{1/4}\)", r"\((4.86 \times 10^{-29})^{1/4}\)",
       r"\((18 \times 10^{-31})^{1/2}\)", r"\((2.22 \times 10^{-31})^{1/4}\)"),
  ["A"],
  p(r"\(\mathrm{Cr(OH)_3} \rightleftharpoons \underset{s}{\mathrm{Cr^{3+}}} + \underset{3s}{\mathrm{3OH^-}}\)",
    r"\(K_{sp} = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3\)",
    r"\(6 \times 10^{-31} = S \times (3S)^3\)",
    r"\(6 \times 10^{-31} = 27 S^4\)",
    r"\(S = \left(\frac{6}{27} \times 10^{-31}\right)^{1/4}\)",
    r"\([\mathrm{OH^-}] = 3S = 3\left(\frac{6}{27} \times 10^{-31}\right)^{1/4} = (18 \times 10^{-31})^{1/4}\) M"))

at(15)

q(7, "The d- and f-Block Elements",
  p(r"5 g of zinc is treated separately with an excess of",
    "(a) dilute hydrochloric acid and",
    "(b) aqueous sodium hydroxide.",
    r"The ratio of the volumes of \(\mathrm{H_2}\) evolved in these two reactions is : -"),
  opts("1 : 4", "1 : 1", "1 : 2", "2 : 1"),
  ["B"],
  p(r"\(\mathrm{Zn} + 2\,\text{dil. HCl} \longrightarrow \mathrm{ZnCl_2} + \mathrm{H_2}\)",
    r"\(\mathrm{Zn} + 2\mathrm{NaOH} \longrightarrow \mathrm{Na_2ZnO_2} + \mathrm{H_2}\)",
    r"Mole of Zn = \(\frac{\text{Mole of dil HCl}}{2} = \frac{\text{Mole of NaOH}}{2}\)",
    r"\(\frac{\text{volume of HCl}}{\text{volume of NaOH}} = \frac{1}{1}\)"))

q(8, "Equilibrium",
  p(r"If the figure shown below reactant A (represented by square) is in equilibrium with product B (represented by circle). The equilibrium constant is :",
    img(8, 15, (540, 585, 722, 740),
        "A box containing 6 squares (reactant A) and 11 circles (product B) scattered at random")),
  opts("8", "2", "4", "1"),
  ["B"],
  p(r"\(\mathrm{A} \longrightarrow \mathrm{B}\)",
    r"\(K_{eq.} = \frac{[\mathrm{B}]}{[\mathrm{A}]} = \frac{11}{6}\)"),
  note="The solution gives K = 11/6 (about 1.8), which is closest to option (2); the answer key is option (2).")

q(9, "Equilibrium",
  p(r"A mixture of gases \(\mathrm{O_2}\), \(\mathrm{H_2}\) and CO are taken in a closed vessel containing charcoal. The graph that represents the correct behaviour of pressure with time is :"),
  opts(img(9, 15, (215, 1000, 410, 1170), "Graph of pressure against time: a horizontal straight line at constant pressure"),
       img(9, 15, (725, 1000, 925, 1170), "Graph of pressure against time: a straight line falling steadily from a high value to zero"),
       img(9, 15, (215, 1175, 410, 1345), "Graph of pressure against time: pressure rises steeply at first, then levels off to a constant value"),
       img(9, 15, (725, 1175, 925, 1345), "Graph of pressure against time: pressure falls as a decaying curve that flattens out near the axis")),
  ["D"],
  p(img(9, 16, (185, 100, 380, 275),
        "Graph of pressure against time: pressure falls as a decaying curve that flattens out near the axis"),
    "On increasing time, pressure will decrease."))

at(16)

q(10, "Chemical Bonding and Molecular Structure",
  p(r"The number of \(sp^2\) hybrid orbitals in a molecule of benzene is -"),
  opts("18", "6", "12", "24"),
  ["A"],
  p(r"Benzene : \(\mathrm{C_6H_6}\), each carbon is \(sp^2\) hybridised.",
    r"Total number of carbon = 6 (\(sp^2\) hybridised)",
    r"\(\therefore\) Total hybrid orbitals = 6 \(\times\) 3 = 18"))

q(11, ENV,
  p("Biochemical Oxygen Demand (BOD) is the amount of oxygen required (in ppm) :"),
  opts(r"for the photochemical breakdown of waste present in 1 \(\mathrm{m^3}\) volume of a water body.",
       "for sustaining life in a water body.",
       "by bacteria to break-down organic waste in a certain volume of a water sample.",
       "by anaerobic bacteria to breakdown inorganic waste present in a water body."),
  ["C"],
  p("Biochemical oxygen demand (BOD)",
    "The amount of oxygen required by bacteria to break down the organic matter present in a certain volume of a sample of water."))

q(12, "Thermodynamics",
  p("The true statement amongst the following is :"),
  opts(r"S is a function of temperature but \(\Delta S\) is not a function of temperature.",
       r"Both \(\Delta S\) and S are functions of temperature.",
       r"S is not a function of temperature but \(\Delta S\) is a function of temperature.",
       r"Both S and \(\Delta S\) are not functions of temperature."),
  ["B"],
  p(r"\(S = \int \frac{dq}{T}\)",
    r"\(\Delta S = nC \int_{T_1}^{T_2} \frac{dT}{T}\)",
    r"Both \(\Delta S\) and S are function of temperature."))

at(17)

q(13, "Biomolecules",
  p("A, B and C are three biomolecules. The results of the tests performed on them are given below :",
    "<table><tr><th></th><th>Molisch's Test</th><th>Barfoed Test</th><th>Biuret Test</th></tr>"
    "<tr><td>A</td><td>Positive</td><td>Negative</td><td>Negative</td></tr>"
    "<tr><td>B</td><td>Positive</td><td>Positive</td><td>Negative</td></tr>"
    "<tr><td>C</td><td>Negative</td><td>Negative</td><td>Positive</td></tr></table>",
    "A, B and C are respectively :"),
  opts("A = Lactose, B = Glucose, C = Alanine", "A = Lactose, B = Glucose, C = Albumin",
       "A = Glucose, B = Fructose, C = Albumin", "A = Lactose, B = Fructose, C = Alanine"),
  ["B"],
  p("Lactose : Molisch's Test", "Glucose : Molisch's Test and Barfoed Test", "Albumin : Biuret Test"))

q(14, "Amines",
  p("Consider the following reactions,",
    r"\[\mathrm{[P]} \xrightarrow[\text{(ii) }\beta\text{-naphthol/NaOH}]{\text{(i) NaNO}_2\text{/HCl, 0-5}^\circ\text{C}} \text{Colored Solid}\]",
    r"\[\mathrm{[P]} \xrightarrow{\mathrm{Br_2/H_2O}} \mathrm{C_7H_6NBr_3}\]",
    "The compound [P] is :"),
  opts(img(14, 17, (213, 850, 335, 965), "Benzene ring with NH2 and CH3 on adjacent carbons (ortho-toluidine)"),
       img(14, 17, (465, 850, 580, 965), "Benzene ring with NH2 and CH3 on carbons one apart (meta-toluidine)"),
       img(14, 17, (725, 845, 800, 985), "Benzene ring with NH2 at the top and CH3 at the bottom, para (para-toluidine)"),
       img(14, 17, (966, 850, 1075, 965), "Benzene ring with NHCH3 and CH3 on carbons one apart (meta)")),
  ["B"],
  p(img(14, 17, (180, 1050, 920, 1360),
        "Reaction scheme: m-toluidine (benzene with NH2 and CH3 meta) with NaNO2/HCl, 0-5 C gives the diazonium chloride (N2+ Cl-); this with beta-naphthol/NaOH gives the coloured azo dye (N=N linked to 1-hydroxynaphthalene). The same m-toluidine with Br2/H2O gives the tribromo compound with Br at the three positions ortho and para to NH2, CH3 retained")))

at(18)

q(15, GOC,
  p("Which of the following reactions will not produce a racemic product ?"),
  opts(img(15, 18, (214, 135, 405, 240), "A cyclohexene ring with CH3 on the double-bond carbon and a second CH3 on the ring carbon next to it, reacting with HCl"),
       r"\(\mathrm{CH_3CH_2CH{=}CH_2} \xrightarrow{\mathrm{HBr}}\)",
       img(15, 18, (215, 240, 420, 305), "Butanone, CH3-C(=O)-CH2CH3, reacting with HCN"),
       img(15, 18, (725, 240, 955, 335), "CH3-C(CH3)(H)-CH=CH2 (3-methylbut-1-ene) reacting with HCl")),
  ["D"],
  p(img(15, 18, (180, 360, 570, 475),
        "3-Methylbut-1-ene, CH3-CH(CH3)-CH=CH2, with HCl gives CH3-C(CH3)(Cl)-CH2-CH3, optically inactive")))

q(16, HAL,
  p("Which of the following has the shortest C–Cl bond ?"),
  opts(r"\(\mathrm{Cl{-}CH{=}CH{-}NO_2}\)", r"\(\mathrm{Cl{-}CH{=}CH{-}CH_3}\)",
       r"\(\mathrm{Cl{-}CH{=}CH{-}OCH_3}\)", r"\(\mathrm{Cl{-}CH{=}CH_2}\)"),
  ["A"],
  p(img(16, 18, (180, 615, 880, 725),
        "Resonance of Cl-CH=CH-NO2: electrons shift from the Cl lone pair through the double bond into the nitro group, giving the forms Cl(+)=CH-CH=N(O-)O, which show double bond character in the C-Cl bond")))

q(17, "Amines",
  p("The decreasing order of basicity of the following amines is :",
    img(17, 18, (180, 775, 1000, 940),
        "Four amines: (I) aniline (benzene ring with NH2), (II) pyridine, (III) cyclohexylamine (cyclohexane ring with NH2), (IV) pyrrole (five-membered ring with NH)")),
  opts(r"(III) \(\gt\) (I) \(\gt\) (II) \(\gt\) (IV)", r"(II) \(\gt\) (III) \(\gt\) (IV) \(\gt\) (I)",
       r"(I) \(\gt\) (III) \(\gt\) (IV) \(\gt\) (II)", r"(III) \(\gt\) (II) \(\gt\) (I) \(\gt\) (IV)"),
  ["D"],
  p(r"Cyclohexylamine : nitrogen lone pair does not participate in resonance.",
    r"Aniline : nitrogen lone pair participates in resonance.",
    r"Pyrrole : nitrogen lone pair participates in resonance and increases the stability of the compound due to aromaticity.",
    r"Pyridine : nitrogen lone pair does not participate in resonance due to increase the stability of the compound."))

at(19)

q(18, "The p-Block Elements",
  p(r"The reaction of \(\mathrm{H_3N_3B_3Cl_3}\) (A) with \(\mathrm{LiBH_4}\) in tetrahydrofuran gives inorganic benzene (B). Further, the reaction of (A) with (C) leads to \(\mathrm{H_3N_3B_3(Me)_3}\). Compounds (B) and (C) respectively, are :"),
  opts("Borazine and MeBr", "Boron nitride and MeBr", "Diborane and MeMgBr", "Borazine and MeMgBr"),
  ["D"],
  p(r"\(\underset{\text{(A)}}{\mathrm{B_3N_3H_3Cl_3}} + \mathrm{LiBH_4} \longrightarrow \underset{\text{(B), inorganic benzene or borazine}}{\mathrm{B_3N_3H_6}}\)",
    r"\(\mathrm{B_3N_3H_3Cl_3} + \underset{\text{(C)}}{\mathrm{MeMgBr}} \longrightarrow \mathrm{B_3N_3H_3(CH_3)_3} + 3\mathrm{MgBrCl}\)"))

q(19, "Hydrocarbons",
  p("In the following reaction A is :",
    img(19, 19, (185, 495, 480, 665),
        "A reacts with (i) Br2, hv; (ii) KOH (alc.); (iii) O3; (iv) (CH3)2S; (v) NaOH(aq) + heat to give cyclopentene-1-carbaldehyde (a cyclopentene ring with a CHO group on the double-bond carbon)")),
  opts(img(19, 19, (215, 675, 280, 765), "A cyclopentane ring with an ethyl group"),
       img(19, 19, (465, 700, 530, 770), "A cyclohexane ring"),
       img(19, 19, (725, 690, 810, 770), "A cyclobutane ring with two methyl groups on adjacent carbons"),
       img(19, 19, (960, 685, 1025, 765), "A cyclopentane ring with a methyl group")),
  ["B"],
  p(img(19, 19, (180, 830, 1070, 960),
        "Cyclohexane with Br2, hv gives bromocyclohexane; with alc. KOH gives cyclohexene; with O3 then (CH3)2S gives hexane-1,6-dial (OHC-CH2CH2CH2CH2-CHO); with NaOH(aq) and heat (intramolecular aldol condensation) gives cyclopentene-1-carbaldehyde")))

q(20, COORD,
  p(r"The isomer (s) of \(\mathrm{[Co(NH_3)_4Cl_2]}\) that has/have a Cl–Co–Cl angle of 90\(^\circ\), is/are :"),
  opts("meridional and trans", "cis only", "trans only", "cis and trans"),
  ["B"],
  p(r"\(\mathrm{[Co(NH_3)_4Cl_2]}\)",
    img(20, 19, (180, 1115, 380, 1270),
        "Octahedral complex drawn with Co at the centre, Cl at the top and at the upper right, and NH3 at the upper left, lower left, lower right and bottom, arrows pointing to Co")))

q(21, "The d- and f-Block Elements",
  p("The sum of the total number of bonds between chromium and oxygen atoms in chromate and dichromate ions is ________"),
  [], {"value": 12, "tolerance": 0},
  p(r"Chromate = \(\mathrm{CrO_4^{2-}}\)",
    img(21, 20, (180, 105, 580, 302),
        "Structure of chromate: Cr bonded to four O, two by double bonds (top and bottom) and two as O- (left and right). Below it, structure of dichromate: two Cr each with two double-bonded O and one O-, joined through a bridging O"),
    r"Dichromate = \(\mathrm{Cr_2O_7^{2-}}\)",
    "Total number of Cr–O bond = 12"))

at(20)

q(22, KIN,
  p(r"A sample of milk splits after 60 min. at 300 K and after 40 min. at 400 K when the population of <i>lactobacillus acidophilus</i> in it doubles. The activation energy (in kJ/mol) for this process is closest to ______",
    r"(Given, R = 8.3 J \(\mathrm{mol^{-1}K^{-1}}\), \(\ln\left(\frac{2}{3}\right) = 0.4\), \(e^{-3} = 4.0\))"),
  [], {"value": 3.98, "tolerance": 0},
  p(r"\(\ln\frac{K_2}{K_1} = \frac{E_a}{R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\)",
    r"\(\ln\frac{60}{40} = \frac{E_a}{8.3}\left[\frac{1}{300} - \frac{1}{400}\right]\)",
    r"\(E_a = 3.98\) kJ/mole"))

q(23, "Solutions",
  p(r"A Cylinder containing an ideal gas (0.1 mol of 1.0 \(\mathrm{dm^3}\)) is in thermal equilibrium with a large volume of 0.5 molal aqueous solution of ethylene glycol at its freezing point. If the stoppers \(\mathrm{S_1}\) and \(\mathrm{S_2}\) (as shown in the figure) are suddenly withdrawn, the volume of the gas in litres after equilibrium is achieved will be ______.",
    r"(Given, \(K_f\) (water) = 2.0 K kg \(\mathrm{mol^{-1}}\), R = 0.08 \(\mathrm{dm^3}\) atm \(\mathrm{K^{-1}\,mol^{-1}}\))",
    img(23, 20, (480, 775, 745, 1000),
        "A cylinder holding ideal gas below a frictionless piston, held down by stoppers S1 and S2 at the two sides of the piston; the cylinder is surrounded by aqueous ethylene glycol")),
  [], {"value": 2.18, "tolerance": 0},
  p(r"\(\Delta T_f = K_f \times i \times m\)",
    r"\(\Delta T_f = 2.0 \times 1 \times 0.5\)",
    r"\(\Delta T_f = 1\)",
    r"\(273 - T_i = 1\)",
    r"\(T_i = 272\) K",
    r"\(P = \frac{nRT}{V}\)",
    r"\(P = \frac{0.1 \times 0.08 \times 272}{1}\)",
    r"\(P = 2.176\) atm",
    "Apply Boyle's law",
    r"\(P_1V_1 = P_2V_2\)",
    r"\(2.176 \times 1 = 1 \times V_2\)",
    r"\(V_2 = 2.17\)"),
  note="The working ends with V2 = 2.17 (2.176 truncated), while the printed answer is 2.18, which is 2.176 rounded.")

at(21)

q(24, "Alcohols, Phenols and Ethers",
  p("Consider the following reactions",
    r"\[\mathrm{A} \xrightarrow[\text{(ii) H}_3\text{O}^+]{\text{(i) CH}_3\text{MgBr}} \mathrm{B} \xrightarrow[573\ \text{K}]{\mathrm{Cu}} \text{2-methyl-2-butene}\]",
    "The mass percentage of carbon in A is ________."),
  [], {"value": 66.67, "tolerance": 0},
  p(img(24, 21, (180, 285, 660, 515),
        "Butanone, CH3-C(=O)-CH2-CH3, with CH3MgBr then H3O+ gives CH3-C(OH)(CH3)-CH2-CH3 (2-methylbutan-2-ol); this with Cu at 573 K gives CH3-C(CH3)=CH-CH3 (2-methyl-2-butene)"),
    r"\(\%\) carbon = \(\frac{\text{Atomic mass} \times \text{Atomicity}}{\text{Molar mass}} \times 100\)",
    r"\(= \frac{12 \times 4}{72} \times 100 = 66.66\%\)"))

q(25, "Solutions",
  p(r"10.30 mg of \(\mathrm{O_2}\) is dissolved into a liter of sea water of density 1.03 g/mL. The concentration of \(\mathrm{O_2}\) in ppm is ______."),
  [], {"value": 10, "tolerance": 0},
  p(r"PPM = \(\frac{\text{Mass of } \mathrm{O_2}}{\text{Mass of water}} \times 10^6\)",
    r"\(= \frac{10.30 \times 10^{-3}}{1030} \times 10^6 = 10\)"))

paper.save()
