"""NEET (UG) 2023, code F6 (main exam, 7 May), Chemistry (Q51 - Q100 as printed, Section A 51-85 and Section B 86-100),
from Resonance's Chemistry paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmain-che")
q, img, at = paper.q, paper.img, paper.at

SB = "Syllabus: s-Block Elements (not in the NEET 2026 syllabus)"

at(2)

q(51, "Classification of Elements and Periodicity in Properties",
  p(r"Given below are two statements: one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>:",
    r"<b>Assertion A:</b> Metallic sodium dissolves in liquid ammonia giving a deep blue solution, which is paramagnetic.",
    r"<b>Reasons R:</b> The deep blue solution is due to the formation of amide.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(r"Both <b>A</b> and <b>R</b> are true but <b>R</b> is <b>NOT</b> the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false.",
       r"<b>A</b> is false but <b>R</b> is true.",
       r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is the correct explanation of <b>A</b>."),
  ["B"],
  p("A is true but R is false",
    "The deep blue solutions is due to ammoniated electron.",
    r"\(\mathrm{M + (x+y)NH_3 \longrightarrow [M(NH_3)_x]^+ + [e^-(NH_3)_y]^-}\) (ammoniated cation and ammoniated electron)",
    "Blue colour is due to ammoniated electron. Paramagnetic nature is due to ammoniated electron."),
  note=SB)

q(52, "Electrochemistry",
  p(r"The conductivity of centimolar solution of KCl at \(25^\circ\)C is 0.0210 ohm<sup>-1</sup> cm<sup>-1</sup> and the resistance of the cell containing the solution at \(25^\circ\)C is 60 ohm. The value of cell constant is -"),
  opts(r"3.28 cm<sup>-1</sup>", r"1.26 cm<sup>-1</sup>", r"3.34 cm<sup>-1</sup>", r"1.34 cm<sup>-1</sup>"),
  ["B"],
  p(r"For KCl solution, \(\kappa = 0.0210\) ohm<sup>-1</sup> cm<sup>-1</sup>, \(R = 60\ \Omega\)",
    r"conductivity \((\kappa) = \left(\frac{\ell}{a}\right)\frac{1}{R}\)",
    r"cell constant \(\left(\frac{\ell}{a}\right) = \kappa R = 0.0210 \times 60 = 1.26\) cm<sup>-1</sup>"))

at(3)

q(53, "Chemical Kinetics",
  p(r"For a certain reaction, the rate = \(k[A]^2[B]\), when the initial concentration of A is tripled keeping concentration of B constant, the initial rate would"),
  opts("increase by a factor of six.", "increase by a factor of nine.", "increase by a factor of three.", "decrease by a factor of nine."),
  ["B"],
  p(r"Rate = \(k[A]^2[B]\)",
    r"\(r_1 = k(a)^2(b)\)",
    r"\(r_2 = k(3a)^2(b)\)",
    r"\(\frac{r_2}{r_1} = 9\)",
    r"\(r_2 = 9r_1\)"))

q(54, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify product (A) in the following reaction:",
    img(54, 3, (170, 700, 630, 800), r"a cyclohexane ring bearing an acetyl group, joined to a benzene ring bearing an acetyl group, heated with Zn-Hg and conc. HCl to give (A) + 2H2O")),
  opts(img(54, 3, (200, 805, 460, 925), "option 1: both acetyl groups reduced to CH(OH)CH3 groups"),
       img(54, 3, (635, 805, 915, 942), "option 2: both acetyl groups converted to CH2CH2OH and CH2OH groups"),
       img(54, 3, (205, 930, 480, 1050), "option 3: the two acyl carbons become methyl groups directly on the rings"),
       img(54, 3, (635, 930, 885, 1050), "option 4: both acetyl groups reduced to ethyl groups")),
  ["D"],
  p(img(54, 3, (170, 1078, 880, 1215), "Zn-Hg / conc. HCl reduces both C=O groups to CH2, giving the diethyl compound A and 2H2O")))

q(55, "Chemical Kinetics",
  p("Which one is an example of heterogenous catalysis?"),
  opts(r"Hydrolysis of sugar catalysed by \(\mathrm{H^+}\) ions.",
       "Decomposition of ozone in presence of nitrogen monoxide.",
       "Combination between dinitrogen and dihydrogen to form ammonia in the presence of finely divided iron.",
       "Oxidation of sulphur dioxide into sulphur trioxide in the presence of oxides of nitrogen."),
  ["C"],
  p("In heterogeneous catalysis physical state of reactant and catalyst is different.",
    "Haber's process",
    r"\(\mathrm{N_2(g) + 3H_2(g) \xrightarrow[Fe(s)]{500^\circ,\ 200\ atm} 2NH_3(g)}\)"),
  note="Syllabus: Surface Chemistry, catalysis (not in the NEET 2026 syllabus)")

at(4)

q(56, "The p-Block Elements",
  p(r"Given below are two statements: one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>:",
    r"<b>Assertion A:</b> Helium is used to dilute oxygen in diving apparatus.",
    r"<b>Reasons R:</b> Helium has high solubility in \(\mathrm{O_2}\).",
    r"In the light of the above statements, choose the <b>correct</b> answer from the options given below:"),
  opts(r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is <b>NOT</b> the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false.",
       r"<b>A</b> is false but <b>R</b> is true.",
       r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is the correct explanation of <b>A</b>."),
  ["B"],
  p("Helium is used to dilute oxygen in diving apparatus because at high pressure Helium have low solubility in blood."))

q(57, "Chemical Bonding and Molecular Structure",
  p(r"Amongst the following, the total number of species NOT having eight electrons around central atom in its outer most shell, is \(\mathrm{NH_3, AlCl_3, BeCl_2, CCl_4, PCl_5}\)"),
  opts("2", "4", "1", "3"),
  ["D"],
  p(img(57, 4, (175, 798, 852, 1345), "table of species, structures and electrons around the central atom: NH3 8, AlCl3 6, BeCl2 4, CCl4 8, PCl5 10")),
  note="Answer: the source prints (3) (= 1), but its own table shows 6, 4 and 10 electrons for AlCl3, BeCl2 and PCl5, i.e. three species; (4) = 3 is correct.")

at(5)

q(58, "Chemical Bonding and Molecular Structure",
  p(r"The <b>correct</b> order of energies of molecular orbitals of \(\mathrm{N_2}\) molecule, is:"),
  opts(r"\(\sigma 1s < \sigma^* 1s < \sigma 2s < \sigma^* 2s < \sigma 2p_z < (\pi 2p_x = \pi 2p_y) < (\pi^* 2p_x = \pi^* 2p_y) < \sigma^* 2p_z\)",
       r"\(\sigma 1s < \sigma^* 1s < \sigma 2s < \sigma^* 2s < \sigma 2p_z < \sigma^* 2p_z < (\pi 2p_x = \pi 2p_y) < (\pi^* 2p_x = \pi^* 2p_y)\)",
       r"\(\sigma 1s < \sigma^* 1s < \sigma 2s < \sigma^* 2s < (\pi 2p_x = \pi 2p_y) < (\pi^* 2p_x = \pi^* 2p_y) < \sigma 2p_z < \sigma^* 2p_z\)",
       r"\(\sigma 1s < \sigma^* 1s < \sigma 2s < \sigma^* 2s < (\pi 2p_x = \pi 2p_y) < \sigma 2p_z < (\pi^* 2p_x = \pi^* 2p_y) < \sigma^* 2p_z\)"),
  ["D"],
  p(r"By Molecular orbital theory, the energy order of \(\mathrm{N_2}\) molecule is",
    r"\(\sigma 1s < \sigma^* 1s < \sigma 2s < \sigma^* 2s < (\pi 2p_x = \pi 2p_y) < \sigma 2p_z < (\pi^* 2p_x = \pi^* 2p_y) < \sigma^* 2p_z\)"))

q(59, "The p-Block Elements",
  p("Match List-I with List-II :",
    """<table><tr><th>List-I</th><th>List-II</th></tr>
<tr><td>A. Coke</td><td>I. Carbon atoms are sp<sup>3</sup> hybridised.</td></tr>
<tr><td>B. Diamond</td><td>II. Used as a dry lubricant</td></tr>
<tr><td>C. Fullerene</td><td>III. Used as a reducing agent</td></tr>
<tr><td>D. Graphite</td><td>IV. Cage like molecules</td></tr></table>""",
    "Choose the correct answer from the options given below :"),
  opts("A-IV, B-I, C-II, D-III", "A-III, B-I, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-II, B-IV, C-I, D-III"),
  ["B"],
  p("Coke is used as a reducing agent.",
    r"In diamond the carbon atoms are \(sp^3\) hybridised.",
    "Fullerenes are cage like molecules.",
    "Graphite is used as a dry lubricant."))

q(60, "Chemical Bonding and Molecular Structure",
  p(r"The number of \(\sigma\) bonds, \(\pi\) bonds and lone pair of electrons in pyridine, respectively are:"),
  opts("12, 3, 0", "11, 3, 1", "12, 2, 1", "11, 2, 0"),
  ["B"],
  p(img(60, 5, (175, 1160, 300, 1266), "structure of pyridine, a benzene ring with one CH replaced by N, with its five hydrogens"),
    r"\(\sigma\) Bonds = 11",
    r"\(\pi\) Bonds = 3",
    "Lone pair = 1"))

at(6)

q(61, "Classification of Elements and Periodicity in Properties",
  p("The element expected to form largest ion to achieve the nearest noble gas configuration is :"),
  opts("F", "N", "Na", "O"),
  ["B"],
  p(r"Ion formed to reach a noble gas electronic configuration: F gives \(\mathrm{F^-}\), N gives \(\mathrm{N^{3-}}\), Na gives \(\mathrm{Na^+}\), O gives \(\mathrm{O^{2-}}\).",
    r"order of ionic size \(\Rightarrow \mathrm{N^{3-} > O^{2-} > F^- > Na^+}\)"))

q(62, "Chemical Kinetics",
  p(r"Given below are two statements: one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b> :",
    r"<b>Assertion A :</b> A reaction can have zero activation energy.",
    r"<b>Reasons R :</b> The minimum extra amount of energy absorbed by reactant molecules so that their energy becomes equal to threshold value, is called activation energy.",
    r"In the light of the above statements, choose the <b>correct</b> answer from the option given below :"),
  opts(r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is <b>NOT</b> the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false.",
       r"<b>A</b> is false but <b>R</b> is true.",
       r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is the correct explanation of <b>A</b>."),
  ["A"],
  p("Radioactive substance have zero activation energy. So Assertion is true, but reason is not correct explanation because it simple give definition of activation energy."))

q(63, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction and identify the product (P).",
    r"\(\mathrm{CH_3-CH(CH_3)-CH(OH)-CH_3 \xrightarrow{HBr} Product\ (P)}\)",
    "3 - Methylbutan-2-ol"),
  opts(r"\(\mathrm{CH_3-CH=CH-CH_3}\)",
       r"\(\mathrm{CH_3-CH(CH_3)-CH(Br)-CH_3}\)",
       r"\(\mathrm{CH_3-C(CH_3)_2-CH_2Br}\)",
       r"\(\mathrm{CH_3-C(CH_3)(Br)-CH_2-CH_3}\)"),
  ["D"],
  p(img(63, 7, (165, 118, 700, 385), "3-methylbutan-2-ol protonated, losing water to a secondary carbocation, a 1,2-hydride shift to the tertiary carbocation and attack by bromide to give 2-bromo-2-methylbutane")),
  note="The printed working begins with a sentence about allylic halides that belongs to another question; left out.")

at(7)

q(64, "Electrochemistry",
  p(r"Given below are two statements: one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b> :",
    r"<b>Assertion A :</b> In equation \(\Delta_r G = -nFE_{cell}\), value of \(\Delta_r G\) depends on n.",
    r"<b>Reasons R :</b> \(E_{cell}\) is an intensive property and \(\Delta_r G\) is an extensive property.",
    r"In the light of the above statements, choose the correct explanation of answer from the options given below :"),
  opts(r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is <b>NOT</b> the correct explanation of <b>A</b>.",
       r"<b>A</b> is true but <b>R</b> is false",
       r"<b>A</b> is false but <b>R</b> is true.",
       r"Both <b>A</b> and <b>R</b> are true and <b>R</b> is the correct explanation of <b>A</b>."),
  ["D"],
  p(r"\(\Delta G = -nFE_{cell}\)",
    r"value of \(\Delta G\) depends on value of n and because \(\Delta G\) is an extensive property while \(E_{cell}\) is an intensive property"))

q(65, "Some Basic Concepts of Chemistry",
  p("Which amongst the following options is correct graphical representation of Boyle's Law?"),
  opts(img(65, 7, (200, 765, 400, 945), "option 1: P against 1/V, three straight lines through the origin for T3, T2 and T1 (T3 the highest temperature)"),
       img(65, 7, (635, 755, 850, 945), "option 2: P against 1/V, three falling curves for T3, T2 and T1 (T3 the highest temperature)"),
       img(65, 7, (200, 945, 415, 1120), "option 3: P against T, three straight lines through the origin for V1, V2 and V3 (V1 the smallest volume)"),
       img(65, 7, (638, 945, 850, 1120), "option 4: P against V, three falling curves for T3, T2 and T1 (T3 the highest temperature)")),
  ["A"],
  p(r"Boyle's Law: \(P \propto \frac{1}{V}\) [at constant temperature and constant amount of gas.]",
    img(65, 8, (170, 125, 420, 440), "P against 1/V: three straight lines through the origin, T3 steepest, then T2, then T1"),
    r"\(PV = nRT\)",
    r"for same value of \(\frac{1}{V}\) higher the value of P, higher is temperature. So order of temperature \(\Rightarrow T_3 > T_2 > T_1\)"),
  note="Syllabus: States of Matter, gaseous state (not in the NEET 2026 syllabus)")

at(8)

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Lassaigne's extract of an organic compound, both nitrogen and sulphur are present. Which gives blood red colour with \(\mathrm{Fe^{3+}}\) due to the formation of -"),
  opts(r"\(\mathrm{NaSCN}\)", r"\(\mathrm{[Fe(CN)_5NOS]^{4-}}\)", r"\(\mathrm{[Fe(SCN)]^{2+}}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3 \cdot xH_2O}\)"),
  ["C"],
  p(r"In Lassaigne's extract, when both nitrogen and sulphur are present, blood red colour is formed with \(\mathrm{Fe^{3+}}\) due to formation of \(\mathrm{[Fe(SCN)]^{2+}}\)",
    r"\(\mathrm{Na + S + C + N \rightarrow NaSCN}\)",
    r"\(\mathrm{Fe^{3+} + SCN^- \rightarrow [Fe(SCN)]^{2+}}\) (blood red colour)"))

q(67, "Amines",
  p("Identify the product in the following reaction:",
    img(67, 8, (205, 1020, 665, 1180), "benzenediazonium chloride treated with (i) Cu2Br2/HBr, (ii) Mg/dry ether, (iii) H2O to give a product")),
  opts(img(67, 8, (200, 1215, 310, 1335), "option 1: benzene"),
       img(67, 8, (495, 1215, 580, 1335), "option 2: phenylmagnesium bromide"),
       img(67, 8, (712, 1205, 785, 1340), "option 3: 4-bromophenol"),
       img(67, 8, (925, 1215, 1005, 1335), "option 4: phenol")),
  ["A"],
  p(img(67, 9, (170, 115, 920, 235), "benzenediazonium chloride gives bromobenzene (Cu2Br2/HBr), then phenylmagnesium bromide (Mg, dry ether), then benzene plus Mg(OH)Br on adding water")))

at(9)

q(68, "Structure of Atom",
  p("Select the correct <b>statements</b> from the following",
    "A. Atoms of all elements are composed of two fundamental particles.",
    r"B. The mass of the electron is \(9.10939 \times 10^{-31}\) kg.",
    "C. All the isotopes of a given element show same chemical properties",
    "D. Protons and electrons are collectively known as nucleons.",
    "E. Dalton's atomic theory, regarded the atom as an ultimate particle of matter."),
  opts("C, D and E only", "A and E only", "B, C and E only", "A, B and C only"),
  ["C"],
  p("(A) Atoms of all elements are composed of three fundamental particles",
    r"(B) Mass of electron is \(9.1 \times 10^{-31}\) kg.",
    "(C) All isotopes of a given element show same chemical properties",
    "(D) Proton and Neutron are collectively known as nucleons",
    "(E) Dalton's atomic theory, regard the atom as an ultimate particle of matter",
    "correct option B, C, E"))

q(69, "Chemical Bonding and Molecular Structure",
  p(r"A compound is formed by two elements A and B. The element B forms cubic close packed structure and atoms of A occupy 1/3 of tetrahedral voids. If the formula of the compound is \(\mathrm{A_xB_y}\), the then value of x+y is in options"),
  opts("4", "3", "2", "5"),
  ["D"],
  p("Effective number of atoms B in a unit cell = 4 [CCP]",
    r"Effective number of atoms A in a unit cell = 8 [TV] \(\frac{1}{3} = \frac{8}{3}\)",
    r"Formula of compound = \(\mathrm{A_{8/3}B_4 \Rightarrow A_2B_3}\)",
    r"\(\mathrm{A_xB_y = A_2B_3}\); so, x + y = 5"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(70, "Biomolecules",
  p("Given below are two statements:",
    r"<b>Statement I :</b> A unit formed by the attachment of a base to 1' position of sugar is known as nucleoside",
    r"<b>Statement II :</b> When nucleoside is linked to phosphorous acid at 5' -position of sugar moiety, we get nucleotide.",
    r"In the light of the above statements, choose the <b>correct</b> answer from the options given below :"),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are false.",
       r"<b>Statement I</b> is true but <b>Statement II</b> is false.",
       r"<b>Statement I</b> is false but <b>Statement II</b> is true.",
       r"Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["D"],
  None)

at(10)

q(71, "Biomolecules",
  p("Which amongst the following molecules on polymerization produces neoprene?"),
  opts(r"\(\mathrm{H_2C=C(Cl)-CH=CH_2}\)", r"\(\mathrm{H_2C=CH-C{\equiv}CH}\)", r"\(\mathrm{H_2C=C(CH_3)-CH=CH_2}\)", r"\(\mathrm{H_2C=CH-CH=CH_2}\)"),
  ["A"],
  p(r"\(\mathrm{n\,CH_2=C(Cl)-CH=CH_2 \xrightarrow{Polymerisation} [-CH_2-C(Cl)=CH-CH_2-]_n}\)",
    "Chloroprene gives Neoprene"),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(72, "The p-Block Elements",
  p("Taking stability as the factor, which one of the following represents <b>correct</b> relationship?"),
  opts(r"\(\mathrm{InI_3 > InI}\)", r"\(\mathrm{AlCl > AlCl_3}\)", r"\(\mathrm{TlI > TlI_3}\)", r"\(\mathrm{TlCl_3 > TlCl}\)"),
  ["C"],
  p(r"due to Inert pair effect in TlI (+1) oxidation state is more stable than (+3) oxidation state in \(\mathrm{TlI_3}\)."))

q(73, "Biomolecules",
  p("Some tranquilizers are listed below. Which one from the following belongs to barbiturates?"),
  opts("Meprobamate", "Valium", "Veronal", "Chlordiazepoxide"),
  ["C"],
  p("veronal is the barbiturates (fact based on NCERT page no. 445)"),
  note="Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)")

at(11)

q(74, "Classification of Elements and Periodicity in Properties",
  p(r"Which of the following statements are <b>NOT</b> correct?",
    "A. Hydrogen is used to reduce heavy metal oxides to metals.",
    "B. Heavy water is used to study reactions mechanism.",
    "C. Hydrogen is used to make saturated fats from oils",
    "D. The H-H bond dissociation enthalpy is lowest as compared to single bond between two atoms of any element.",
    "E. Hydrogen reduces oxides of metal that are more active than iron.",
    "Choose the most appropriate answer from the options given below."),
  opts("B, D only", "D, E only", "A, B, C only", "B, C, D, E only"),
  ["B"],
  p(r"(D) Bond dissociation enthalpy: \(\mathrm{H_2}\) 435.88 kJ/mol, \(\mathrm{F_2}\) 158.8 kJ/mol",
    "The H-H bond dissociation enthalpy of dihydrogen is highest for single bond between two atom of any element.",
    "(E) Hydrogen can not reduce oxides of metal that are more active than iron.",
    "so statements D and E are incorrect."),
  note="Syllabus: Hydrogen (not in the NEET 2026 syllabus)")

q(75, "Chemical Bonding and Molecular Structure",
  p("Intermolecular forces are forces of attraction and repulsion between interacting particles that will include",
    "A. dipole - dipole forces.",
    "B. dipole - Induced dipole forces.",
    "C. hydrogen bonding.",
    "D. covalent bonding.",
    "E. dispersion forces",
    "Choose the most appropriate answer form the options given below:"),
  opts("A, B, C, D are correct.", "A, B, C, E are correct.", "A, C, D, E are correct.", "B, C, D, E are correct."),
  ["B"],
  p("Covalent bond is not intermolecular force of attraction, it is bond between two atom.",
    "Apart from covalent bonding all the other given inter molecular forces will be included for interacting particles."))

at(12)

q(76, "Equilibrium",
  p(r"Amongst the given options which of the following molecules/ ion acts as a Lewis acid?"),
  opts(r"\(\mathrm{H_2O}\)", r"\(\mathrm{BF_3}\)", r"\(\mathrm{OH^-}\)", r"\(\mathrm{NH_3}\)"),
  ["B"],
  p(r"\(\mathrm{BF_3}\) act as Lewis acid it has vacant orbitals (6 electron on central atom)"))

q(77, "Some Basic Concepts of Chemistry",
  p(r"The <b>right</b> option for the mass of \(\mathrm{CO_2}\) produced by heating 20 g of 20% pure limestone is (Atomic mass of Ca = 40)",
    r"\(\mathrm{[CaCO_3 \xrightarrow{1200\ K} CaO + CO_2]}\)"),
  opts("1.76 g", "2.64 g", "1.32 g", "1.12 g"),
  ["A"],
  p(r"Mass of pure limestone \((\mathrm{CaCO_3}) = \frac{20 \times 20}{100} = 4\) gram",
    r"\(\mathrm{CaCO_3(s) \xrightarrow{1200\ K} CaO(s) + CO_2(g)}\)",
    r"\(\frac{4}{100}\) mole of \(\mathrm{CaCO_3}\) gives \(\frac{4}{100}\) mole of \(\mathrm{CO_2}\)",
    r"Mass of \(\mathrm{CO_2} = \frac{4}{100} \times 44 = 1.76\) gram"))

q(78, "Structure of Atom",
  p(r"The relations between \(n_m\) (\(n_m\) = the number of permissible values of magnetic quantum number (m)) for a given value of azimuthal quantum number (\(l\))"),
  opts(r"\(l = 2n_m + 1\)", r"\(n_m = 2l^2 + 1\)", r"\(n_m = l + 2\)", r"\(l = \frac{n_m - 1}{2}\)"),
  ["D"],
  p(r"Total possible value of \(n_m = (2l + 1)\)",
    r"So \(l = \left(\frac{n_m - 1}{2}\right)\)"))

at(13)

q(79, "The d- and f-Block Elements",
  p(r"The stability of \(\mathrm{Cu^{2+}}\) is more then \(\mathrm{Cu^+}\) salts in aqueous solution due to -"),
  opts("enthalpy of atomization.", "hydration energy", "second ionisation enthalpy", "first ionisation enthalpy"),
  ["B"],
  p(r"Cu(I) compounds are unstable in aqueous solution and undergoes disproportionation",
    r"\(\mathrm{2Cu^+ \longrightarrow Cu^{2+} + Cu}\)",
    r"The stability of \(\mathrm{Cu^{2+}(aq)}\) rather than \(\mathrm{Cu^{+}(aq)}\) is due to the much more negative \(\Delta H^\circ_{Hyd}\) of \(\mathrm{Cu^{2+}(aq)}\) than \(\mathrm{Cu^+(aq)}\), which is more than compensates for the second ionisation enthalpy of Cu."))

q(80, "Classification of Elements and Periodicity in Properties",
  p("Which one of the following statements is correct?"),
  opts("All enzymes that utilise ATP in phosphate transfer require Ca are the cofactor.",
       "The bone in human body I an inert and unchanging substance.",
       "Mg plays roles in neuromuscular function and interneuroanl transmission",
       "The daily requirement of Mg and Ca in the human body is estimated to be 0.2 - 0.3 g"),
  ["D"],
  p("The daily requirement is the human body has been estimated to be 200-300 mg.",
    "(1) All enzymes that utilize ATP in phosphate transfer require magnesium as the co factor.",
    "(2) The bone is human body is not inert and unchanging substance.",
    "(3) Ca plays roles in neuromuscular function and interneuronal transmission."),
  note=SB)

q(81, "Amines",
  p("Which of the following reactions will NOT give primary amine as the product?"),
  opts(r"\(\mathrm{CH_3CN \xrightarrow[(ii)\ H_3O^+]{(i)\ LiAlH_4} Product}\)",
       r"\(\mathrm{CH_3NC \xrightarrow[(ii)\ H_3O^+]{(i)\ LiAlH_4} Product}\)",
       r"\(\mathrm{CH_3CONH_2 \xrightarrow[(ii)\ H_3O^+]{(i)\ LiAlH_4} Product}\)",
       r"\(\mathrm{CH_3CONH_2 \xrightarrow{Br_2/KOH} Product}\)"),
  ["B"],
  p(r"(i) \(\mathrm{CH_3-CO-NH_2 \xrightarrow{Br_2/KOH} CH_3-NH_2}\) (Hoffmann Bromamide Reaction)",
    r"(ii) \(\mathrm{CH_3-CN \xrightarrow[H_3O^+]{LiAlH_4} CH_3-CH_2-NH_2}\)",
    r"(iii) \(\mathrm{CH_3-NC \xrightarrow[H_3O^+]{LiAlH_4} CH_3-NH-CH_3}\)",
    r"(iv) \(\mathrm{CH_3-CO-NH_2 \xrightarrow[H_3O^+]{LiAlH_4} CH_3-CH_2-NH_2}\)",
    r"(iii) Is forming 2\(^\circ\) Amine"))

at(14)

q(82, "Haloalkanes and Haloarenes",
  p("The given compound (O)",
    img(82, 14, (200, 495, 520, 640), "a benzene ring joined to CH=CH-CH(X)-CH2-CH3"),
    "is an example of _______"),
  opts("aryl halide", "allylic halide", "vinylic halide", "benzylic halide"),
  ["B"],
  p(img(82, 14, (180, 825, 420, 930), "a benzene ring joined to CH=CH-CH(X)-CH2-CH3, with the halogen on the carbon next to the double bond")))

q(83, "Aldehydes, Ketones and Carboxylic Acids",
  p("Complete the following reaction:",
    img(83, 14, (190, 975, 505, 1083), "cyclohexanone [A] with HCN gives the cyanohydrin [B] (1-hydroxycyclohexanecarbonitrile), which with conc. H2SO4 and heat gives [C]"),
    "(C) is _______________"),
  opts(img(83, 14, (205, 1120, 385, 1195), "option 1: cyclohexanecarboxylic acid"),
       img(83, 14, (640, 1120, 800, 1195), "option 2: cyclohexene carbaldehyde"),
       img(83, 14, (205, 1210, 365, 1286), "option 3: cyclohex-1-ene carboxylic acid"),
       img(83, 14, (640, 1210, 780, 1280), "option 4: cyclohexanol")),
  ["C"],
  p(r"\(\mathrm{HCN \rightarrow H^+ + CN^-}\)",
    img(83, 15, (170, 150, 700, 285), "cyclohexanone A with HCN gives cyanohydrin B, which with conc. H2SO4 and heat gives cyclohex-1-ene carboxylic acid C"),
    "Dehydration followed by hydrolysis of cyanide group"))

at(15)

q(84, "Coordination Compounds",
  p("Homoleptic complex from the following complexes is:"),
  opts("Damminechloridonitrito - N - platinum (II)", "Pentaamminecarbonatocabalt (III) choride", "Trimminetriaquachromium (III) choride", "Potassium trioxalatoaluminate (III)"),
  ["D"],
  p("""<table><tr><th>Complex</th><th>Nature of complex</th></tr>
<tr><td>(1) \\(\\mathrm{[Pt(NH_3)_2Cl(NO_2)]}\\)</td><td>Heteroleptic</td></tr>
<tr><td>(2) \\(\\mathrm{[Co(NH_3)_5(CO_3)]Cl}\\)</td><td>Heteroleptic</td></tr>
<tr><td>(3) \\(\\mathrm{[Cr(NH_3)_5(H_2O)_3]Cl_3}\\)</td><td>Heteroleptic</td></tr>
<tr><td>(4) \\(\\mathrm{K_3[Al(C_2O_4)_3]}\\)</td><td>Homoleptic</td></tr></table>""",
    r"Homoleptic complexes are the complexes in which all ligands are identical : \(\mathrm{K_3[Al(C_2O_4)_3]}\)"))

q(85, "Aldehydes, Ketones and Carboxylic Acids",
  p("Weight (g) of two moles of the organic compound, which is obtained by heating sodium ethanoate with sodium hydroxide in presence of calcium oxide is:"),
  opts("32", "30", "18", "16"),
  ["A"],
  p(r"\(\mathrm{CH_3COONa \xrightarrow[CaO]{NaOH} CH_4 + Na_2CO_3}\)",
    r"Mass of 1 mole of \(\mathrm{CH_4}\) = 16 gm",
    r"Hence, mass of 2 mole of \(\mathrm{CH_4}\) = 32 gm"))

q(86, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction :",
    img(86, 15, (185, 1112, 485, 1175), "benzyl phenyl ether (C6H5-CH2-O-C6H5) heated with HI to give A + B"),
    "Identify products A and B."),
  opts(img(86, 15, (210, 1208, 510, 1265), "option 1: A = benzyl alcohol and B = iodobenzene"),
       img(86, 15, (640, 1208, 950, 1265), "option 2: A = benzyl iodide and B = phenol"),
       img(86, 15, (210, 1272, 490, 1337), "option 3: A = toluene and B = iodobenzene"),
       img(86, 15, (640, 1272, 935, 1337), "option 4: A = toluene and B = phenol")),
  ["B"],
  p(img(86, 16, (190, 115, 950, 570), "mechanism: protonation of the ether oxygen by HI, cleavage to a benzyl carbocation and phenol, then attack of iodide gives benzyl iodide (A) and phenol (B)")))

at(16)

q(87, "Alcohols, Phenols and Ethers",
  p("Which amongst the following will be most readily dehydrated under acidic conditions?"),
  opts(img(87, 16, (205, 688, 345, 762), "option 1: a diol with the two OH groups on a chain carrying CH3"),
       img(87, 16, (635, 685, 765, 765), "option 2: a chain with NO2, an OH on the carbon next to it and a terminal CH2OH"),
       img(87, 16, (210, 768, 340, 848), "option 3: a chain with NO2 and a terminal secondary OH"),
       img(87, 16, (635, 765, 765, 848), "option 4: a chain with NO2, a tertiary OH and CH3")),
  ["B"],
  p(img(87, 17, (170, 130, 900, 745), "option 2 is protonated on the terminal OH, loses water, a hydride shift gives a carbocation stabilised by the neighbouring OH (back-bonding), which is then dehydrated")))

at(17)

q(88, "Equilibrium",
  p(r"The equilibrium concentrations of the species in the reaction \(\mathrm{A + B \rightleftharpoons C + D}\) are 2, 3, 10 and 6 mol L<sup>-1</sup>, respectively at 300 K. \(\Delta G^\circ\) for the reaction is (R = 2 cal / mol K)"),
  opts("-137.26 cal", "-1381.80 cal", "-13.73 cal", "1372.60 cal"),
  ["B"],
  p(r"Equilibrium concentrations: A = 2, B = 3, C = 10, D = 6",
    r"\(K_c = \frac{10 \times 6}{2 \times 3} = 10\)",
    r"\(\Delta G^\circ = -2.303\,RT \log K_c\)",
    r"\(= -2.303 \times 2 \times 300 \times \log 10\)",
    r"\(= -1381.80\) cal"))

at(18)

q(89, "Some Basic Concepts of Chemistry",
  p("Given below are two statements:",
    r"<b>Statement I:</b> The nutrient deficient water bodies lead to eutrophication.",
    r"<b>Statement II:</b> Eutrophication leads to decrease in the level of oxygen in the water bodies.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(r"Both <b>Statement I</b> and <b>Statement II</b> are false.",
       r"<b>Statement I</b> is correct but <b>Statement II</b> is false.",
       r"<b>Statement I</b> is incorrect but <b>Statement II</b> is true.",
       r"Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["C"],
  p("The correct option is 3",
    "Statement I is incorrect, the correct explanation is that in eutrophication water bodies nutrient enriched",
    "Statement II true"),
  note="Syllabus: Environmental Chemistry (not in the NEET 2026 syllabus)")

q(90, "Thermodynamics",
  p("Which amongst the following options is the correct relation between change in enthalpy and change in internal energy?"),
  opts(r"\(\Delta H = \Delta U + \Delta n_g RT\)", r"\(\Delta H - \Delta U = -\Delta nRT\)", r"\(\Delta H + \Delta U = \Delta nR\)", r"\(\Delta H = \Delta U - \Delta n_g RT\)"),
  ["A"],
  p(r"Relation between change in enthalpy and change in internal energy: \(\Delta H = \Delta U + \Delta n_g RT\)"))

q(91, "The p-Block Elements",
  p("Match List I with List - II :",
    """<table><tr><th>List I (Oxoacids of Sulphur)</th><th>List - II (Bonds)</th></tr>
<tr><td>A. Peroxodisulphuric acid</td><td>i. Two S-OH, Four S=O, One S-O-S</td></tr>
<tr><td>B. Sulphuric acid</td><td>ii. Two S-OH, One S=O</td></tr>
<tr><td>C. Pyrosulphuric acid</td><td>iii. Two S-OH, Four S=O, One S-O-O-S</td></tr>
<tr><td>D. Sulphurous acid</td><td>iv. Two S-OH, Two S=O</td></tr></table>""",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-I, D-II", "A-I, B-III, C-IV, D-II", "A-III, B-IV, C-II, D-I", "A-I, B-III, C-II, D-IV"),
  ["A"],
  p(img(91, 18, (175, 1055, 790, 1277), "structures of (A) peroxodisulphuric acid H2S2O8 and (B) sulphuric acid H2SO4"),
    img(91, 19, (170, 120, 800, 355), "structures of (C) pyrosulphuric acid (oleum) H2S2O7 and (D) sulphurous acid H2SO3"),
    "A - III, B - IV, C - I, D - II"))

at(19)

q(92, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the major product obtained in the following reaction:",
    img(92, 19, (195, 455, 455, 582), "2-acetylbenzaldehyde treated with 2 [Ag(NH3)2]+ and 3 OH-, heated, to give the major product")),
  opts(img(92, 19, (205, 590, 355, 700), "option 1: acetyl group and CH2OH on adjacent ring positions"),
       img(92, 19, (418, 590, 555, 700), "option 2: acetyl group and carboxylate COO- on adjacent ring positions"),
       img(92, 19, (635, 590, 785, 700), "option 3: CH(OH)CH3 group and carboxylate COO- on adjacent ring positions"),
       img(92, 19, (850, 590, 1015, 700), "option 4: CH(OH)CH3 group and CH2OH on adjacent ring positions")),
  ["B"],
  p(img(92, 19, (170, 735, 850, 962), "the aldehyde group is oxidised by ammoniacal silver (Tollens' reagent) to the carboxylate while the ketone is unchanged"),
    "So, aldehyde oxidised to carboxylate in basic medium"))

q(93, "Solutions",
  p("Pumice stone is an example of -"),
  opts("gel", "solid sol", "foam", "sol"),
  ["B"],
  p("Pumice stone.",
    """<table><tr><th>Example</th><th>Disperse phase</th><th>Dispersion medium</th><th>Type of Colloid</th></tr>
<tr><td>Pumice Stone</td><td>Gas</td><td>Solid</td><td>Solid sol.</td></tr></table>"""),
  note="Syllabus: Surface Chemistry, colloids (not in the NEET 2026 syllabus)")

at(20)

q(94, "The d- and f-Block Elements",
  p("The reaction that does NOT take place in a blast furnace between 900 K to 1500 K temperature range during extraction of iron is:"),
  opts(r"\(\mathrm{FeO + CO \rightarrow Fe + CO_2}\)", r"\(\mathrm{C + CO_2 \rightarrow 2CO}\)", r"\(\mathrm{CaO + SiO_2 \rightarrow CaSiO_3}\)", r"\(\mathrm{Fe_2O_3 + CO \rightarrow 2FeO + CO_2}\)"),
  ["D"],
  p("In blast furnace following reactions take place in temperature range 900 K to 1500 K",
    r"\(\mathrm{FeO + CO \longrightarrow Fe + CO_2}\)",
    r"\(\mathrm{C + CO_2 \longrightarrow 2CO}\)",
    r"\(\mathrm{CaO + SiO_2 \longrightarrow CaSiO_3}\) (Slag)",
    "While reaction at temperature range 500 K to 800 K",
    r"\(\mathrm{Fe_2O_3 + CO \longrightarrow 2FeO + CO_2}\)"),
  note="Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)")

q(95, "The d- and f-Block Elements",
  p(r"Which of the following statements are <b>INCORRECT</b>?",
    r"A. All the transition metals except scandium form MO oxides which are ionic.",
    r"B. The highest oxidation number corresponding to the group number in transition metal oxides is attained in \(\mathrm{Sc_2O_3}\) to \(\mathrm{Mn_2O_7}\).",
    r"C. Basic character increases from \(\mathrm{V_2O_3}\) to \(\mathrm{V_2O_4}\) to \(\mathrm{V_2O_5}\).",
    r"D. \(\mathrm{V_2O_4}\) dissolves in acids to give \(\mathrm{VO_4^{-3}}\) salts.",
    r"E. CrO is basic but \(\mathrm{Cr_2O_3}\), is amphoteric.",
    "Choose the correct answer from the options given below:"),
  opts("B and D only", "C and D only", "B and C only", "A and E only"),
  ["B"],
  None,
  note="Answer: Resonance gives (3), B and C, but its own working shows B is a correct statement (highest oxidation state equal to group number is reached from Sc2O3 to Mn2O7) and that V2O4 gives VO2+ (not VO4 3-) with acids, so D is incorrect. The incorrect statements are C (basic character decreases from V2O3 to V2O5) and D; (2) is correct. The printed solution argues the wrong answer and is dropped.")

q(96, "Hydrocarbons",
  p("Consider the following compound / species :",
    img(96, 20, (170, 1110, 1080, 1300), "seven species: (i) naphthalene, (ii) cyclopentadienyl anion, (iii) cyclobutadiene, (iv) cyclopropenyl anion, (v) cyclopropenyl cation, (vi) cyclooctatetraene, (vii) anthracene"),
    r"The number of compounds / species which obey Huckel's rule is _________"),
  opts("6", "2", "5", "4"),
  ["D"],
  p(r"Huckel's rule: compound should follow \((4n + 2)\ \pi\) electron",
    img(96, 21, (170, 150, 560, 650), "pi electron counts: (i) 10, (ii) 6, (iii) 4, (iv) 4, (v) 2, (vi) 8, (vii) 14"),
    "(i), (ii), (v) and (vii) follows Huckel's rule."))

at(21)

q(97, "Chemical Bonding and Molecular Structure",
  p("What fraction of one edge centred octahedral void lies in one unit cell of fcc?"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{12}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"Contribution of edge centred octahedral void in fcc unit cell = \(\frac{1}{4}\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(98, "Coordination Compounds",
  p("Which complex compound is most stable?"),
  opts(r"\(\mathrm{[Co(NH_3)_3(NO_3)_3]}\)", r"\(\mathrm{[CoCl_2(en)_2]NO_3}\)", r"\(\mathrm{[Co(NH_3)_6]_2(SO_4)_3}\)", r"\(\mathrm{[Co(NH_3)_4(H_2O)Br](NO_3)_2}\)"),
  ["B"],
  p("Because its form stable chelate complex.",
    img(98, 21, (175, 1090, 500, 1260), "the complex [CoCl2(en)2]NO3 with two bidentate ethylenediamine (en) rings and two chloride ligands around cobalt"),
    "Complex which contain chelating ligand have more stability."))

at(22)

q(99, "Redox Reactions",
  p("On balancing the given redox reaction.",
    r"\(\mathrm{a\,Cr_2O_7^{2-} + b\,SO_3^{2-}(aq) + c\,H^+(aq) \rightarrow 2a\,Cr^{3+}(aq) + b\,SO_4^{2-}(aq) + \frac{c}{2}H_2O(\ell)}\)",
    "the coefficients a, b and c are found to be, respectively-"),
  opts("3, 8, 1", "1, 8, 3", "8, 1, 3", "1, 3, 8"),
  ["D"],
  p(r"Reduction half: \(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O}\)",
    r"Oxidation half: \(\mathrm{[SO_3^{2-} + H_2O \rightarrow SO_4^{2-} + 2H^+ + 2e^-] \times 3}\)",
    r"\(\mathrm{Cr_2O_7^{2-} + 3SO_3^{2-} + 8H^+ \rightarrow 2Cr^{3+} + 3SO_4^{2-} + \frac{8}{2}H_2O}\)",
    "a = 1, b = 3, c = 8"),
  note="The printed working ends with 'b = 2', but its balanced equation has 3 SO3 2- and the printed answer (4) is 1, 3, 8; corrected to b = 3.")

q(100, "Haloalkanes and Haloarenes",
  p("Identify the final product [D] obtained in the following sequence of reactions",
    img(100, 22, (175, 595, 430, 715), "CH3CHO treated with (i) LiAlH4 (ii) H3O+ gives [A]; H2SO4 and heat gives [B]; HBr gives [C]; bromobenzene with Na in dry ether gives [D]")),
  opts(img(100, 22, (205, 718, 375, 790), "option 1: biphenyl"),
       r"\(\mathrm{C_4H_{10}}\)",
       img(100, 22, (205, 802, 385, 850), "option 3: sodium acetylide, HC triple bond C- Na+"),
       img(100, 22, (640, 793, 765, 868), "option 4: ethylbenzene")),
  ["D"],
  p(img(100, 23, (170, 120, 900, 640), "CH3CHO is reduced to ethanol A, dehydrated to ethene B, HBr gives bromoethane C, and Na with bromobenzene in dry ether (Wurtz-Fittig) gives ethylbenzene D")))

paper.save()
