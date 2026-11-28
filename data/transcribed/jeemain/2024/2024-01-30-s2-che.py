"""30 Jan 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(31, "The p-Block Elements",
  p("Choose the correct statements about the hydrides of group 15 elements.",
    r"A. The stability of the hydrides decreases in the order \(\mathrm{NH_3 \gt PH_3 \gt AsH_3 \gt SbH_3 \gt BiH_3}\)",
    r"B. The reducing ability of the hydride increases in the order \(\mathrm{NH_3 \lt PH_3 \lt AsH_3 \lt SbH_3 \lt BiH_3}\)",
    r"C. Among the hydrides, \(\mathrm{NH_3}\) is strong reducing agent while \(\mathrm{BiH_3}\) is mild reducing agent.",
    r"D. The basicity of the hydrides increases in the order \(\mathrm{NH_3 \lt PH_3 \lt AsH_3 \lt SbH_3 \lt BiH_3}\)",
    "Choose the <strong>most appropriate</strong> from the option given below"),
  opts("B and C only", "A and B only", "A and D only", "C and D only"),
  ["B"],
  p(r"\(\mathrm{BiH_3}\) is a stronger reducing agent than \(\mathrm{NH_3}\). Basicity of hydrides decreases down the group."))

at(11)

q(32, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements :",
    r"<strong>Statement-I :</strong> Since Fluorine is more electronegative than nitrogen, the net dipole moment of \(\mathrm{NF_3}\) is greater than \(\mathrm{NH_3}\).",
    r"<strong>Statement-II :</strong> In \(\mathrm{NH_3}\), the orbital dipole due to lone pair and the dipole moment of NH bonds are in opposite direction, but in \(\mathrm{NF_3}\) the orbital dipole due to lone pair and dipole moments of N-F bonds are in same direction.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false"),
  ["B"],
  p(r"In \(\mathrm{NF_3}\) the orbital dipole due to lone pair and dipole moments of N – F bonds are in opposite direction. In \(\mathrm{NH_3}\), they are in the same direction.",
    img(32, 11, (470, 495, 745, 635), "NF3 with lone-pair dipole opposite to the N-F bond dipoles, and NH3 with lone-pair dipole in the same direction as the N-H bond dipoles"),
    r"Thus, in \(\mathrm{NH_3}\) the dipole moments add up which leads to higher dipole moment than \(\mathrm{NF_3}\). Statement I is false, and Statement II states the directions the wrong way round, so it is also false."),
  note="Checked: Career Point printed Ans. (3), but its own solution says the lone-pair and bond dipoles are opposed in NF3 and aligned in NH3, the reverse of Statement II, so both statements are false (option 2)")

q(33, "Aldehydes, Ketones and Carboxylic Acids",
  p("m-chlorobenzaldehyde, on treatement with 50% KOH solution yields"),
  opts(img(33, 11, (212, 740, 560, 870), "m-chlorobenzoate ion + m-chlorobenzyl alcohol"),
       img(33, 11, (647, 732, 880, 870), "3-ClC6H4-CH(OH)-CO-C6H4-3-Cl (benzoin type product)"),
       img(33, 11, (212, 872, 580, 1022), "m-hydroxybenzaldehyde + m-hydroxybenzaldehyde"),
       img(33, 11, (647, 895, 975, 1022), "m-hydroxybenzoate ion + m-hydroxybenzyl alcohol")),
  ["A"],
  p(img(33, 11, (185, 1052, 745, 1170), "m-chlorobenzaldehyde with 50% KOH gives m-chlorobenzoate and m-chlorobenzyl alcohol"),
    "Cannizzaro reaction."))

q(34, "Redox Reactions",
  p("Reduction potential of ions are given below:",
    r"\(\mathrm{ClO_4^-}\): \(E^\circ = 1.19\) V; \(\mathrm{IO_4^-}\): \(E^\circ = 1.65\) V; \(\mathrm{BrO_4^-}\): \(E^\circ = 1.74\) V",
    "The correct order of their oxidising power is"),
  opts(r"\(\mathrm{IO_4^- \gt BrO_4^- \gt ClO_4^-}\)", r"\(\mathrm{BrO_4^- \gt IO_4^- \gt ClO_4^-}\)",
       r"\(\mathrm{ClO_4^- \gt IO_4^- \gt BrO_4^-}\)", r"\(\mathrm{BrO_4^- \gt ClO_4^- \gt IO_4^-}\)"),
  ["B"],
  p("Higher the reduction potential higher is the oxidizing power."))

at(12)

q(35, "Alcohols, Phenols and Ethers",
  p("Product A and B formed in the following set of reaction are",
    img(35, 12, (185, 200, 740, 290), "1-methylcyclohexene gives B with B2H6 then H2O2, NaOH(aq), and gives A with H+/H2O")),
  opts(img(35, 12, (212, 288, 600, 380), "A = cyclohexylmethanol, B = 2-(hydroxymethyl)cyclohexanol"),
       img(35, 12, (647, 288, 1000, 380), "A = 1-methylcyclohexanol, B = 2-methylcyclohexanol"),
       img(35, 12, (212, 380, 600, 472), "A = cyclohexylmethanol, B = 2-methylcyclohexanol"),
       img(35, 12, (652, 380, 1000, 472), "A = 2-methylcyclohexanol, B = 1-methylcyclohexanol")),
  ["B"],
  p(img(35, 12, (180, 505, 560, 742), "anti-Markovnikov hydroboration-oxidation gives 2-methylcyclohexanol (B); Markovnikov acid-catalysed hydration gives 1-methylcyclohexanol (A)")))

q(36, "Haloalkanes and Haloarenes",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> High concentration of strong nucleophilic reagent with secondary alkyl halides which do not have bulky substituents will follow \(\mathrm{S_N2}\) mechanism.",
    r"<strong>Statement II :</strong> A secondary alkyl halide when treated with a larger excess of ethanol follows \(\mathrm{S_N1}\) mechanism.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below :"),
  opts("<strong>Statement I</strong> true but <strong>Statement II</strong> is false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true"),
  ["B"],
  p(r"High concentration of strong nucleophile and lack of bulky substituents favors \(\mathrm{S_N2}\) mechanism.",
    r"Ethanol is a weak nucleophile so \(\mathrm{S_N1}\) mechanism should be preferred."))

q(37, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct stability order of carbocations is"),
  opts(r"\(\mathrm{\overset{+}{C}H_3 \gt CH_3-\overset{+}{C}H_2 \gt CH_3-\overset{+}{C}H-CH_3 \gt (CH_3)_3\overset{+}{C}}\)",
       r"\(\mathrm{(CH_3)_3C^+ \gt CH_3-\overset{+}{C}H_2 \gt (CH_3)_2\overset{+}{C}H \gt \overset{+}{C}H_3}\)",
       r"\(\mathrm{\overset{+}{C}H_3 \gt (CH_3)_2\overset{+}{C}H \gt CH_3-\overset{+}{C}H_2 \gt (CH_3)_3\overset{+}{C}}\)",
       r"\(\mathrm{(CH_3)_3\overset{+}{C} \gt (CH_3)_2\overset{+}{C}H \gt CH_3-\overset{+}{C}H_2 \gt \overset{+}{C}H_3}\)"),
  ["D"],
  p("Stability order of carbocations",
    "tertiary > secondary > primary > methyl",
    "More is alkyl substituents in a carbocation more is hyperconjugation and inductive effect, thus more is the stability."))

at(13)

q(38, "Solutions",
  p("The solution from the following with highest depression in freezing point/lowest freezing point is"),
  opts("180 g of acetic acid dissolved in benzene", "180 g of acetic acid dissolved in water",
       "180 g of benzoic acid dissolved in benzene", "180 g of glucose dissolved in water"),
  ["B"],
  p("Assuming same quantity of solvent, 180 g of acetic acid will have highest moles among given solutes.",
    "Further, in water acetic acid will dissociate leading to increase in number of solute particles."))

q(39, "Coordination Compounds",
  p("The coordination geometry around the manganese in decacarbonyldimanganese(0) is"),
  opts("Square pyramidal", "Square planar", "Octahedral", "Trigonal bipyramidal"),
  ["C"],
  p(img(39, 13, (185, 665, 512, 780), "(CO)5Mn-Mn(CO)5 with five CO groups and a Mn-Mn bond on each Mn"),
    "Each Mn has 6 atoms surrounding it in an octahedral geometry"))

q(40, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    "<strong>Statement-I</strong> : Along the period, the chemical reactivity of the elements gradually increases from group 1 to group 18.",
    "<strong>Statement-II</strong> : The nature of oxides formed by group 1 elements is basic while that of group 17 elements is acidic.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false"),
  ["C"],
  p("Chemical reactivity decreases in a period from left to right. Group-1 elements being metals form basic oxides, while group 17 elements being non-metals form acidic oxides."))

q(41, "The d- and f-Block Elements",
  p("A and B formed in the following reaction are :",
    r"\(\mathrm{CrO_2Cl_2 + 4NaOH \rightarrow A + 2NaCl + 2H_2O}\),",
    r"\(\mathrm{A + 2HCl + 2H_2O_2 \rightarrow B + 3H_2O}\)"),
  opts(r"\(\mathrm{A = Na_2Cr_2O_7,\ B = CrO_3}\)", r"\(\mathrm{A = Na_2Cr_2O_7,\ B = CrO_5}\)",
       r"\(\mathrm{A = Na_2Cr_2O_4,\ B = CrO_4}\)", r"\(\mathrm{A = Na_2CrO_4,\ B = CrO_5}\)"),
  ["D"],
  p(r"A is \(\mathrm{Na_2CrO_4}\)", r"B is \(\mathrm{CrO_5}\)"))

at(14)

q(42, "Solutions",
  p(r"If a substance 'A' dissolves in solution of a mixture of 'B' and 'C' with their respective number of moles in \(n_A\), \(n_B\) and \(n_C\), mole fraction C in the solution is"),
  opts(r"\(\frac{n_B}{n_A + n_B}\)", r"\(\frac{n_C}{n_A - n_B - n_C}\)",
       r"\(\frac{n_C}{n_A + n_B + n_C}\)", r"\(\frac{n_C}{n_A \times n_B \times n_C}\)"),
  ["C"],
  p(r"Moles fraction \(= \frac{\text{Moles of a component}}{\text{total moles of all components}} = \frac{n_C}{n_A + n_B + n_C}\)"))

q(43, "The d- and f-Block Elements",
  p(r'Alkaline oxidative fusion of \(\mathrm{MnO_2}\) gives "A" which on electrolytic oxidation in alkaline solution produces B. A and B respectively are'),
  opts(r"\(\mathrm{MnO_4^{2-}}\) and \(\mathrm{Mn_2O_7}\)", r"\(\mathrm{Mn_2O_7}\) and \(\mathrm{MnO_4^-}\)",
       r"\(\mathrm{Mn_2O_3}\) and \(\mathrm{MnO_4^{2-}}\)", r"\(\mathrm{MnO_4^{2-}}\) and \(\mathrm{MnO_4^-}\)"),
  ["D"],
  p(r"\(\mathrm{2MnO_2 + 4KOH + O_2 \longrightarrow \underset{A}{2K_2MnO_4} + 2H_2O}\)",
    r"\(\mathrm{\underset{A}{MnO_4^{2-}} \xrightarrow{\text{Electrolytic Oxidation}} \underset{B}{MnO_4^{-}}}\)",
    r"A is \(\mathrm{MnO_4^{2-}}\) ; B is \(\mathrm{MnO_4^-}\)"))

q(44, "Chemical Bonding and Molecular Structure",
  p("The molecular/ion with square pyramidal shape is"),
  opts(r"\(\mathrm{PCl_5}\)", r"\(\mathrm{PF_5}\)", r"\(\mathrm{[Ni(CN)_4]^{2-}}\)", r"\(\mathrm{BrF_5}\)"),
  ["D"],
  p(r"\(\mathrm{BrF_5}\) has 1 lone pair and 5 bond pair",
    img(44, 14, (185, 758, 300, 888), "BrF5 with five F atoms and one lone pair on Br"),
    "It has square pyramidal shape."))

q(45, "Alcohols, Phenols and Ethers",
  p("Salicyladehyde is synthesized from phenol, when reacted with"),
  opts(r"\(\mathrm{CO_2}\), NaOH",
       img(45, 14, (428, 975, 522, 1082), "HCOCl (formyl chloride)") + ", NaOH",
       r"\(\mathrm{CCl_4}\), NaOH", r"\(\mathrm{HCCl_3}\), NaOH"),
  ["D"],
  p(r"Phenol reacts with \(\mathrm{CHCl_3}\), NaOH to give salicyladehyde. This is Reimer-Tiemann reaction."))

q(46, "Amines",
  p("The products A and B formed in the following reaction scheme are respectively",
    img(46, 14, (185, 1208, 760, 1318), "benzene, i) con. HNO3/con. H2SO4 323-333 K, ii) Sn/HCl gives A; A with i) NaNO2, HCl, 273-278 K, ii) Phenol gives B")),
  opts(img(46, 14, (212, 1320, 645, 1405), "aniline, p-hydroxyazobenzene"),
       img(46, 15, (212, 105, 550, 245), "aniline, 2-amino-4'-hydroxybiphenyl"),
       img(46, 15, (212, 248, 642, 370), "aniline, o-hydroxyazobenzene"),
       img(46, 15, (212, 375, 645, 508), "1-chloro-3-nitrobenzene, 3'-nitrobiphenyl-4-ol")),
  ["A"],
  p(img(46, 15, (185, 540, 1045, 875), "benzene nitrated to nitrobenzene, reduced by Sn/HCl to aniline (A), diazotised to benzenediazonium chloride, coupled with phenol to p-hydroxyazobenzene (B)"),
    img(46, 15, (185, 875, 560, 1035), "A is aniline; B is p-hydroxyazobenzene")))

at(15)

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("IUPAC name of following compound is :",
    img(47, 15, (395, 1088, 605, 1168), "CH3-CH(NH2)-CH2-CN")),
  opts("2-Aminopentanenitrile", "2-Aminobutanenitrile", "3-Aminopropanenitrile", "3-Aminobutanenitrile"),
  ["D"],
  p(img(47, 15, (185, 1256, 385, 1354), "CH3-CH(NH2)-CH2-CN numbered 4, 3, 2, 1 from CH3 to CN"),
    "3-Aminobutanenitrile"))

at(16)

q(48, "The d- and f-Block Elements",
  p(r"The orange colour of \(\mathrm{K_2Cr_2O_7}\) and purple colour of \(\mathrm{KMnO_4}\) is due to"),
  opts(r"\(d \rightarrow d\) transitions in \(\mathrm{K_2Cr_2O_7}\) and charge transfer transitions in \(\mathrm{KMnO_4}\)",
       r"\(d \rightarrow d\) transitions in \(\mathrm{KMnO_4}\) and charge transfer transitions in \(\mathrm{K_2Cr_2O_7}\)",
       "Charge transfer transition in both",
       r"\(d \rightarrow d\) transitions in both"),
  ["C"],
  p(r"Colour in \(\mathrm{K_2Cr_2O_7}\) and \(\mathrm{KMnO_4}\), both d<sup>0</sup> complexes is due to charge transfer transitions."))

q(49, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which among the following purification methods is based on the principle of “Solubility” in two different solvents?"),
  opts("Distillation", "Differential Extraction", "Column Chromatography", "Sublimation"),
  ["B"],
  p("Differential extraction is based on the principle of solubility in two different solvents."))

q(50, "The p-Block Elements",
  p("Given below are two statements : One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A :</strong> \(\mathrm{H_2Te}\) is more acidic than \(\mathrm{H_2S}\).",
    r"<strong>Reason R :</strong> Bond dissociation enthalpy of \(\mathrm{H_2Te}\) is lower than \(\mathrm{H_2S}\).",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below :"),
  opts("<strong>A</strong> is false but <strong>R</strong> is true",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is true but <strong>R</strong> is false",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>"),
  ["D"],
  p(r"Bond enthalpy of \(\mathrm{H_2Te}\) is lower than \(\mathrm{H_2S}\), thus \(\mathrm{H_2Te}\) releases \(\mathrm{H^+}\) more easily. So, it is a stronger acid."))

q(51, "Biomolecules",
  p("The total number of correct statements, regarding the nucleic acid is ______.",
    "A. RNA is regarded as the reserve of genetic information.",
    "B. DNA molecule self-duplicates during cell division.",
    "C. DNA synthesizes proteins in the cell.",
    "D. The message for the synthesis of particular proteins is present in DNA.",
    "E. Identical DNA strands are transferred to daughter cells."),
  [], {"value": 3, "tolerance": 0},
  p("DNA is regarded as reserve of genetic information. Proteins are synthesised by various RNA molecules in the cell. Statements B, D, E are correct"))

q(52, "Redox Reactions",
  p("Total number of species from the following which can undergo disproportionation reaction is ____.",
    r"\(\mathrm{H_2O_2}\), \(\mathrm{ClO_3^-}\), \(\mathrm{P_4}\), \(\mathrm{Cl_2}\), Ag, \(\mathrm{Cu^{+1}}\), \(\mathrm{F_2}\), \(\mathrm{NO_2}\), \(\mathrm{K^+}\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{H_2O_2}\), \(\mathrm{ClO_3^-}\), \(\mathrm{P_4}\), \(\mathrm{Cl_2}\), \(\mathrm{Cu^{+1}}\), \(\mathrm{NO_2}\), have atoms in intermediate oxidation states."))

q(53, "Coordination Compounds",
  p("Number of complexes which show optical isomerism among the following is ____.",
    r"cis-\(\mathrm{[Cr(ox)_2Cl_2]^{3-}}\), \(\mathrm{[Co(en)_3]^{3+}}\), cis-\(\mathrm{[Pt(en)_2Cl_2]^{2+}}\), cis-\(\mathrm{[Co(en)_2Cl_2]^{+}}\), trans-\(\mathrm{[Pt(en)_2Cl_2]^{2+}}\), trans-\(\mathrm{[Cr(ox)_2Cl_2]^{3-}}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"cis-\(\mathrm{[Cr(ox)_2Cl_2]^{3-}}\), \(\mathrm{[Co(en)_3]^{3+}}\), cis-\(\mathrm{[Pt(en)_2Cl_2]^{2+}}\), cis-\(\mathrm{[Co(en)_2Cl_2]^{+}}\) show optical isomerism"))

at(17)

q(54, "Chemical Kinetics",
  p(r"\(\mathrm{NO_2}\) required for a reaction is produced by decomposition of \(\mathrm{N_2O_5}\) in \(\mathrm{CCl_4}\) as by equation",
    r"\(\mathrm{2N_2O_5(g) \rightarrow 4NO_2(g) + O_2(g)}\)",
    r"The initial concentration of \(\mathrm{N_2O_5}\) is 3 mol L<sup>–1</sup> and it is 2.75 mol L<sup>–1</sup> after 30 minutes.",
    r"The rate of formation of \(\mathrm{NO_2}\) is \(x \times 10^{-3}\) mol L<sup>–1</sup> min<sup>–1</sup>, value of x is _______. (nearest integer)"),
  [], {"value": 17, "tolerance": 0},
  p(r"\(\frac{-\Delta[\mathrm{N_2O_5}]}{\Delta t} = \frac{3 - 2.75}{30} = \frac{0.25}{30}\)",
    r"\(\frac{\Delta[\mathrm{NO_2}]}{\Delta t} = 2 \times \left[\frac{-\Delta[\mathrm{N_2O_5}]}{\Delta t}\right] = 2 \times \frac{0.25}{30}\)",
    r"= 0.017 mol L<sup>–1</sup> min<sup>–1</sup>",
    r"\(= 17 \times 10^{-3}\) mol L<sup>–1</sup> min<sup>–1</sup>"))

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Number of geometrical isomers possible for the given structure is/are _____.",
    img(55, 17, (475, 585, 750, 765), "triene: DHC=C(CH3)-CH2-C(=CH-CH3)-CH2-C(CH3)=CHD")),
  [], {"value": 4, "tolerance": 0},
  p("Possible geometries",
    "<table><tr><th>Left DB</th><th>Middle DB</th><th>Right DB</th></tr>"
    "<tr><td>E</td><td>–</td><td>E</td></tr>"
    "<tr><td>Z</td><td>–</td><td>Z</td></tr>"
    "<tr><td>E</td><td>Z</td><td>Z</td></tr>"
    "<tr><td>Z</td><td>E</td><td>Z</td></tr></table>",
    "Total 4 possibilities"))

q(56, "Structure of Atom",
  p(r"Number of spectral lines obtained in \(\mathrm{He^+}\) spectra, when an electron makes transition from fifth excited state to first excited state will be"),
  [], {"value": 10, "tolerance": 0},
  p(r"Number of spectral lines \(= \frac{(n_2 - n_1)(n_2 - n_1 + 1)}{2}\)",
    r"Where, \(n_2 = 6\), \(n_1 = 2\)",
    r"\(\Rightarrow\) Number of spectral lines \(= \frac{(6-2)(6-2+1)}{2} = \frac{4 \times 5}{2} = 10\)"))

at(18)

q(57, "Practical Chemistry",
  p("Number of metal ions characterized by flame test among the following is _____.",
    r"\(\mathrm{Sr^{2+}}\), \(\mathrm{Ba^{2+}}\), \(\mathrm{Ca^{2+}}\), \(\mathrm{Cu^{2+}}\), \(\mathrm{Zn^{2+}}\), \(\mathrm{Co^{2+}}\), \(\mathrm{Fe^{2+}}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{Ca^{2+}}\) – Brick red", r"\(\mathrm{Sr^{2+}}\) – Crimson red",
    r"\(\mathrm{Ba^{2+}}\) – Grassy green", r"\(\mathrm{Cu^{2+}}\) – Blue green"))

q(58, "Thermodynamics",
  p("Two reaction are given below :",
    r"\(\mathrm{2Fe_{(s)} + \frac{3}{2}O_{2(g)} \rightarrow Fe_2O_{3(s)}}\), \(\Delta H^\circ = -822\) kJ/mol",
    r"\(\mathrm{C_{(s)} + \frac{1}{2}O_{2(g)} \rightarrow CO_{(g)}}\), \(\Delta H^\circ = -110\) kJ/mol",
    "Then enthalpy change for following reaction",
    r"\(\mathrm{3C_{(s)} + Fe_2O_{3(s)} \rightarrow 2Fe_{(s)} + 3CO_{(g)}}\) is ____kJ/mol."),
  [], {"value": 492, "tolerance": 0},
  p("Net enthalpy change", "= –(Enthalpy change of first reaction) +3 (Enthalpy change of second reaction)",
    "= 822 – 330", "= 492"))

q(59, "Haloalkanes and Haloarenes",
  p(r"2-chlorobutane + \(\mathrm{Cl_2 \rightarrow C_4H_8Cl_2}\) (isomers)",
    r"Total number of optically active isomers shown by \(\mathrm{C_4H_8Cl_2}\), obtained in the above reaction is ____."),
  [], {"value": 6, "tolerance": 0},
  p(img(59, 18, (185, 790, 382, 962), "2-chlorobutane skeleton with carbons labelled A, B (bearing Cl), C and D"),
    "When Cl attaches to",
    r"Carbon A \(\rightarrow\) 2 optically active isomers are formed",
    r"Carbon B \(\rightarrow\) No optically active isomer",
    r"Carbon C \(\rightarrow\) 2 optically active isomers",
    r"Carbon D \(\rightarrow\) 2 optically active isomers"))

q(60, "Equilibrium",
  p(r"The pH of an aqueous solution containing 1 M benzoic acid (\(\mathrm{p}K_a = 4.20\)) and 1 M sodium benzoate is 4.5. The volume of benzoic acid solution in 300 mL of this buffer solution is _____ mL. (given : log2 = 0.3)"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\mathrm{pH} = \mathrm{p}K_a + \log\left[\frac{300 - V}{V}\right]\)",
    r"\(\Rightarrow 4.5 = 4.2 + \log\frac{300 - V}{V}\)",
    r"\(\Rightarrow \frac{300 - V}{V} = 2 \Rightarrow V = 100\) mL"))

paper.save()
