"""8 Jan 2020 Shift 2, Chemistry (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
COORD = "Coordination Compounds"
HC = "Hydrocarbons"
SB = "The s-Block Elements"
PB = "The p-Block Elements"
ATOM = "Structure of Atom"
ALC = "Alcohols, Phenols and Ethers"

at(15)

q(1, "Classification of Elements and Periodicity in Properties",
  p(r"The increasing order of the atomic radii of the following elements is :",
    r"(a) C &nbsp;&nbsp; (b) O &nbsp;&nbsp; (c) F &nbsp;&nbsp; (d) Cl &nbsp;&nbsp; (e) Br"),
  opts(r"(a) \(\lt\) (b) \(\lt\) (c) \(\lt\) (d) \(\lt\) (e)", r"(d) \(\lt\) (c) \(\lt\) (b) \(\lt\) (a) \(\lt\) (e)",
       r"(c) \(\lt\) (b) \(\lt\) (a) \(\lt\) (d) \(\lt\) (e)", r"(b) \(\lt\) (c) \(\lt\) (d) \(\lt\) (a) \(\lt\) (e)"),
  ["C"],
  p("Generally in a period, going left to right, atomic radius decreases, and in a group, going top to bottom, atomic radius increases.",
    r"Along the period: C &gt; N &gt; O &gt; F (decreases). Down the group F, Cl, Br: increases.",
    r"Br &gt; Cl &gt; C &gt; O &gt; F",
    r"e &gt; d &gt; a &gt; b &gt; c"))

q(2, "Some Basic Concepts of Chemistry",
  p("Kjeldahl's method cannot be used to estimate nitrogen for which of the following compounds?"),
  opts(img(2, 15, (180, 895, 360, 962), "Urea: a carbonyl carbon (C=O) joined to two NH2 groups"),
       r"\(\mathrm{C_6H_5NH_2}\)", r"\(\mathrm{C_6H_5NO_2}\)", r"\(\mathrm{CH_3CH_2-C{\equiv}N}\)"),
  ["C"],
  p("Kjeldahl's method cannot be used to test nitrogen in nitro and diazo compounds and in compounds with nitrogen in the ring, because nitrogen in the nitro group cannot be converted into ammonium sulphate. Hence it does not give the test."))

q(3, "Chemical Kinetics",
  p(r"Consider the following plots of rate constant versus \(\dfrac{1}{T}\) for four different reactions. Which of the following orders is correct for the activation energies of these reactions?",
    img(3, 15, (490, 1155, 730, 1350),
        "Graph of log k (vertical axis) against 1/T (horizontal axis) with four falling straight lines labelled a, b, c and d. Line a is the highest and falls moderately; line c is the steepest; line d falls a little less steeply than a and crosses c; line b is nearly flat, the lowest slope")),
  opts(r"\(\mathrm{E_c > E_a > E_d > E_b}\)", r"\(\mathrm{E_b > E_d > E_c > E_a}\)",
       r"\(\mathrm{E_a > E_c > E_d > E_b}\)", r"\(\mathrm{E_b > E_a > E_d > E_c}\)"),
  ["A"],
  p(r"We know that \(k = A e^{-E_a/RT}\)",
    r"\(\log k = \log A - \dfrac{E_a}{2.303\,RT}\)",
    r"Slope \(= -\dfrac{E_a}{2.303\,R}\)",
    r"Slope: c &gt; a &gt; d &gt; b.",
    r"\(\mathrm{E_c > E_a > E_d > E_b}\)"),
  note="The printed solution writes the slope as -Ea/(2.303 RT); the slope of log k against 1/T is -Ea/(2.303 R). The answer is unaffected.")

at(16)

q(4, "Equilibrium",
  p(r"For the following Assertion and Reason, the correct option is :",
    r"<b>Assertion :</b> The pH of water increases with increase in temperature.",
    r"<b>Reason :</b> The dissociation of water into \(\mathrm{H^+}\) and \(\mathrm{OH^-}\) is an exothermic reaction"),
  opts("Assertion is not true, but reason is true", "Both assertion and reason are false",
       "but the reason is not the correct explanation for the assertion",
       "Both assertion and reason are true, and the reason is the correct explanation for the assertion"),
  ["B"],
  p(r"\(\mathrm{K_w = [H^+][OH^-]}\)",
    r"\(\mathrm{T\uparrow\ K_w\uparrow}\)",
    r"In water \(\mathrm{[H^+] = [OH^-]}\), so \(\mathrm{K_w = [H^+]^2 \Rightarrow [H^+] = \sqrt{K_w}}\)",
    r"On increasing T, \(\mathrm{K_w\uparrow}\), \(\mathrm{[H^+]\uparrow}\), \(\mathrm{pH\downarrow}\). Assertion is false.",
    r"Dissociation of \(\mathrm{H_2O}\) is endothermic: \(\mathrm{H_2O \rightleftharpoons H^+ + OH^-}\), \(\Delta H = +ve\). Hence the reason is also false."),
  note="Option (3) is printed incomplete (the beginning of the sentence is missing). Kept as printed; the answer (2) is not affected.")

q(5, PB,
  p(r"White phosphorus on reaction with concentrated NaOH solution in an inert atmosphere of \(\mathrm{CO_2}\) gives phosphine and compound (X). (X) on acidification with HCl gives compound (Y). The basicity of compound (Y) is :"),
  opts("2", "4", "3", "1"),
  ["D"],
  p(r"\(\mathrm{P_4 + NaOH + H_2O \longrightarrow PH_3 + NaH_2PO_2 \xrightarrow{HCl} H_3PO_2}\)",
    r"\(\mathrm{H_3PO_2}\) has the structure \(\mathrm{H_2P(=O)OH}\): one P=O, two P-H and one P-OH.",
    "Basicity = 1"))

q(6, HC,
  p(r"The major product [B] in the following sequence is :",
    img(6, 16, (185, 1160, 720, 1235),
        "Reaction sequence: the alkene CH3-C(CH(CH3)2)=CH-CH2CH3 (a trisubstituted alkene carrying an isopropyl group on the double-bonded carbon) with (i) B2H6, (ii) H2O2, OH- gives [A]; [A] with dilute H2SO4 and heat gives [B]")),
  opts(img(6, 16, (185, 1235, 440, 1305), "CH3-CH(CH(CH3)2)-CH=CH-CH3: alkene between the third and fourth carbons with an isopropyl group on the second carbon"),
       img(6, 16, (628, 1235, 850, 1305), "CH3-C(CH(CH3)2)=CH-CH2CH3: the starting alkene, trisubstituted, isopropyl group on the double-bonded carbon"),
       img(6, 16, (185, 1305, 420, 1375), "CH2=C(CH(CH3)2)-CH2CH2CH3: a terminal alkene with an isopropyl group on the double-bonded carbon"),
       img(6, 16, (612, 1305, 850, 1405), "CH3-C(CH2CH2CH3)=C(CH3)2: a tetrasubstituted alkene, a propyl and a methyl on one carbon and two methyls on the other")),
  ["D"],
  p(img(6, 17, (185, 133, 1100, 365),
        "Starting alkene with (i) B2H6, (ii) H2O2, OH- gives the alcohol CH3-CH(H)... with OH on the carbon bearing the isopropyl group; this on dil. H2SO4 and heat gives the tetrasubstituted alkene CH3-C(CH2CH2CH3)=C(CH3)2 as the major product (more hyperconjugation) and the minor product, the alkene with the isopropyl group")),
  note="The printed solution is partly garbled (the structure of the alcohol and of the minor product); answer (4) is the more substituted alkene, as printed.")

at(17)

q(7, COORD,
  p(r"Among (a) - (d), the complexes that can display geometrical isomerism are :",
    r"(a) \(\mathrm{[Pt(NH_3)_3Cl]^+}\) &nbsp;&nbsp; (b) \(\mathrm{[Pt(NH_3)Cl_5]^-}\) &nbsp;&nbsp; (c) \(\mathrm{[Pt(NH_3)_2Cl(NO_2)]}\) &nbsp;&nbsp; (d) \(\mathrm{[Pt(NH_3)_4ClBr]^{2+}}\)"),
  opts("(d) and (a)", "(c) and (d)", "(b) and (c)", "(a) and (b)"),
  ["B"],
  p(r"\(\mathrm{[Pt(NH_3)_2Cl(NO_2)]}\) is of the \(\mathrm{[MA_2BC]}\) type: (AA)(BC), (AB)(AC): 2 geometrical isomers.",
    r"\(\mathrm{[Pt(NH_3)_4ClBr]^{2+}}\) is of the \(\mathrm{[MA_4BC]}\) type: (AA)(AA)(BC), (AB)(AC)(AA): 2 geometrical isomers.",
    "Hence these two show geometrical isomerism."))

q(8, "Surface Chemistry",
  p(r"For the following Assertion and Reason, the correct option is :",
    r"<b>Assertion :</b> For hydrogenation reactions, the catalytic activity increases from Group 5 to Group 11 metals with maximum activity shown by Group 7-9 elements.",
    r"<b>Reason :</b> The reactants are most strongly adsorbed on group 7-9 elements."),
  opts("Both assertion and reason are true and the reason is the correct explanation for the assertion.",
       "The assertion is true, but the reason is false.",
       "Both assertion and reason are true but the reason is not the correct explanation for the assertion.",
       "Both assertion and reason are false."),
  ["A"],
  p("For hydrogenation reactions the catalytic activity increases because reactants are more strongly adsorbed on group 7-9 elements. So assertion and reason both are correct."))

q(9, GOC,
  p(r"The major product in the following reaction is :",
    img(9, 17, (190, 980, 410, 1080),
        "Cyclopropenone (three-membered ring with a C=C double bond and a carbonyl C=O at the top) with a methyl group on the ring carbon at the lower right, plus H3O+ and an arrow")),
  opts(img(9, 17, (230, 1095, 400, 1195), "Cyclopropenyl ring with C-OH and a positive charge at the top, a C=C double bond at the bottom of the ring and a CH3 at the lower right"),
       img(9, 17, (440, 1100, 580, 1195), "Cyclopropenyl ring with two OH groups at the top and a CH3 at the lower right"),
       img(9, 17, (650, 1085, 830, 1185), "Cyclopropanone (C=O at the top) with HO at the lower left and CH3 at the lower right", level=200),
       img(9, 17, (860, 1085, 1010, 1190), "Cyclopropanone (C=O at the top) with OH and CH3 at the lower right", level=200)),
  ["A"],
  p(img(9, 17, (180, 1255, 620, 1410),
        "Cyclopropenone with a methyl group plus H3O+ gives the protonated cyclopropenone (C-OH with a positive charge on the ring) with the CH3 group, labelled Aromatic")))

at(18)

q(10, "General Principles and Processes of Isolation of Elements",
  p(r"Among the reactions (a)-(d), the reaction(s) that does/do not occur in the blast furnace during the extraction of iron is/are :",
    r"(a) \(\mathrm{CaO + SiO_2 \rightarrow CaSiO_3}\) &nbsp;&nbsp; (b) \(\mathrm{3Fe_2O_3 + CO \rightarrow 2Fe_3O_4 + CO_2}\)",
    r"(c) \(\mathrm{FeO + SiO_2 \rightarrow FeSiO_3}\) &nbsp;&nbsp; (d) \(\mathrm{FeO \rightarrow Fe + \tfrac{1}{2}O_2}\)"),
  opts("(c) and (d)", "(a)", "(a) and (d)", "(d)"),
  ["A"],
  p(r"\(\mathrm{CaO + SiO_2 \rightarrow CaSiO_3}\) : used as flux.",
    r"\(\mathrm{3Fe_2O_3 + CO \rightarrow 2Fe_3O_4 + CO_2}\) : reduction done by CO.",
    "Hence these two reactions take place, but",
    r"\(\mathrm{FeO \rightarrow Fe + \tfrac{1}{2}O_2}\) and \(\mathrm{FeO + SiO_2 \rightarrow FeSiO_3}\) do not take place."))

q(11, SB,
  p(r"A metal (A) on heating in nitrogen gas gives compound B. B on treatment with \(\mathrm{H_2O}\) gives a colourless gas which when passed through \(\mathrm{CuSO_4}\) solution gives a dark blue-violet coloured solution. A and B respectively, are :"),
  opts(r"Mg and \(\mathrm{Mg(NO_3)_2}\)", r"Na and \(\mathrm{NaNO_3}\)", r"Mg and \(\mathrm{Mg_3N_2}\)", r"Na and \(\mathrm{Na_3N}\)"),
  ["C"],
  p(r"\(\mathrm{A + N_2 \longrightarrow}\) nitride (B) \(\mathrm{\xrightarrow{H_2O} NH_3}\); \(\mathrm{NH_3 + CuSO_4 \longrightarrow}\) blue-violet coloured solution.",
    r"\(\mathrm{3Mg}\) (A) \(\mathrm{+ N_2 \longrightarrow Mg_3N_2}\) (B) \(\mathrm{\xrightarrow{H_2O} Mg(OH)_2 + NH_3}\)"))

q(12, "Biomolecules",
  p("Two monomers in maltose are :"),
  opts(r"\(\alpha\)-D-glucose and \(\alpha\)-D-galactose", r"\(\alpha\)-D-glucose and \(\beta\)-D-glucose",
       r"\(\alpha\)-D-glucose and \(\alpha\)-D-glucose", r"\(\alpha\)-D-glucose and \(\alpha\)-D-Fructose"),
  ["C"],
  p(r"Maltose on hydrolysis gives 2 moles of \(\alpha\)-D-glucose, because in maltose the glycosidic linkage is present between \(\mathrm{C_1}\) and \(\mathrm{C_4}\) of \(\alpha\)-D-glucose."))

q(13, COORD,
  p(r"The correct order of the calculated spin-only magnetic moments of complexes (A) to (D) is :",
    r"(A) \(\mathrm{Ni(CO)_4}\) &nbsp;&nbsp; (B) \(\mathrm{[Ni(H_2O)_6]Cl_2}\) &nbsp;&nbsp; (C) \(\mathrm{Na_2[Ni(CN)_4]}\) &nbsp;&nbsp; (D) \(\mathrm{PdCl_2(PPh_3)_2}\)"),
  opts(r"(C) \(\approx\) (D) \(\lt\) (B) \(\lt\) (A)", r"(A) \(\approx\) (C) \(\lt\) (B) \(\approx\) (D)",
       r"(A) \(\approx\) (C) \(\approx\) (D) \(\lt\) (B)", r"(C) \(\lt\) (D) \(\lt\) (B) \(\lt\) (A)"),
  ["C"],
  p(r"(a) \(\mathrm{Ni(CO)_4}\): Ni = \(\mathrm{3d^8 4s^2}\); CO is a strong field ligand, so no unpaired electrons; M = 0.",
    r"(b) \(\mathrm{[Ni(H_2O)_6]Cl_2}\): \(\mathrm{Ni^{2+} = 3d^8}\); weak field ligand, so the configuration is \(\mathrm{t_{2g}^6 e_g^2}\) with 2 unpaired electrons: \(M = \sqrt{n(n+2)} = \sqrt{2(2+2)} = \sqrt{8}\) B.M.",
    r"(c) \(\mathrm{Na_2[Ni(CN)_4]}\): \(\mathrm{Ni^{2+} - 3d^8}\) (strong field ligand); pairing takes place (n = 0); M = 0.",
    r"(d) \(\mathrm{PdCl_2(PPh_3)_2}\): \(\mathrm{Pd^{2+} = 4d^8}\); square planar; M = 0."),
  note="The printed solution for (b) is partly garbled ('3d^8 45 degrees', 'Weak field ligand' with orbital boxes); typed as the intended weak-field octahedral Ni(II) working. Option labels (D) corrected from the misprinted '(4)'.")

at(19)

q(14, HC,
  p(r"An unsaturated hydrocarbon X absorbs two hydrogen molecules on catalytic hydrogenation, and also gives following reaction :",
    r"\(\mathrm{X \xrightarrow[Zn/H_2O]{O_3} A \xrightarrow{[Ag(NH_3)_2]^+} B}\) (3-oxo-hexanedicarboxylic acid) X will be :"),
  opts(img(14, 19, (215, 510, 295, 628), "Cyclohexene ring with a carbonyl (C=O) on the carbon next to the ring double bond"),
       img(14, 19, (435, 525, 505, 628), "Cyclohexene ring with an exocyclic =CH2 on the ring carbon next to the ring double bond"),
       img(14, 19, (647, 525, 740, 628), "Cyclohexane ring with two exocyclic =CH2 groups, at the top and at the lower left (1,3 positions)"),
       img(14, 19, (865, 540, 955, 628), "Cyclohexene ring with an exocyclic =CH2 on a ring carbon at the upper left; the ring double bond is on the right side")),
  ["D"],
  p(img(14, 19, (180, 670, 720, 830),
        "Methylenecyclohexene (option 4) with 2H2 (hydrogenation) gives methylcyclohexane; with O3/H2O2 (oxidative ozonolysis) gives HOOC-CH2-C(=O)-CH2-CH2-COOH")),
  note="The question text prints 'B (3-oxo-hexanedicarboxylic acid)'; the solution's product is HOOC-CH2-CO-CH2-CH2-COOH (3-oxohexanedioic acid). Kept as printed.")

q(15, ATOM,
  p(r"Hydrogen has three isotopes (A), (B) and (C). If the number of neutron(s) in (A), (B) and (C) respectively, are (x), (y) and (z), the sum of (x), (y) and (z) is :"),
  opts("4", "3", "2", "1"),
  ["B"],
  p(r"The isotopes are \(\mathrm{^1_1H}\), \(\mathrm{^2_1H}\), \(\mathrm{^3_1H}\), with numbers of neutrons 0 (x), 1 (y) and 2 (z).",
    r"x + y + z = 0 + 1 + 2 = 3"),
  note="The printed solution lists the neutron count of the third isotope as 1 and writes '0 = 1 + 2 = 3'; typed as 0, 1, 2 (sum 3), which matches the answer.")

q(16, "The Solid State",
  p(r"Which of the following compound is likely to show both Frenkel and Schottky defects in its crystalline form?"),
  opts("CsCl", "AgBr", "ZnS", "KBr"),
  ["B"],
  p("AgBr shows both Frenkel and Schottky defects."))

q(17, BOND,
  p(r"Arrange the following bonds according to their average bond energies in descending order:",
    r"C-Cl, C-Br, C-F, C-I"),
  opts("C-F &gt; C-Cl &gt; C-Br &gt; C-I", "C-I &gt; C-Br &gt; C-Cl &gt; C-F",
       "C-Cl &gt; C-Br &gt; C-I &gt; C-F", "C-Br &gt; C-I &gt; C-Cl &gt; C-F"),
  ["A"],
  p(r"Bond energy \(\propto \dfrac{1}{\text{Bond length}}\).",
    "Down the group size increases.",
    "Bond energy: C-F &gt; C-Cl &gt; C-Br &gt; C-I"))

at(20)

q(18, "Polymers",
  p("Preparation of Bakelite proceeds via reactions :"),
  opts("Electrophilic substitution and dehydration", "Condensation and elimination",
       "Electrophilic addition and dehydration", "Nucleophilic addition and dehydration"),
  ["A"],
  p("Formation of Bakelite follows electrophilic substitution of phenol and formaldehyde followed by dehydration."))

q(19, ATOM,
  p(r"The radius of the second Bohr orbit, in terms of the Bohr radius, \(a_0\), in \(\mathrm{Li^{2+}}\) is :"),
  opts(r"\(\dfrac{4a_0}{3}\)", r"\(\dfrac{2a_0}{9}\)", r"\(\dfrac{2a_0}{3}\)", r"\(\dfrac{4a_0}{9}\)"),
  ["A"],
  p(r"We know \(r = 0.529 \times \dfrac{n^2}{Z}\ \text{Å}\)",
    r"\(r = a_0 \times \dfrac{n^2}{Z}\)",
    r"n = 2, Z = 3",
    r"\(r = \dfrac{a_0 \times 4}{3} = \dfrac{4a_0}{3}\)"))

q(20, ALC,
  p(r"Among the compounds A and B with molecular formula \(\mathrm{C_9H_{18}O_3}\), A is having higher boiling point than B. The possible structures of A and B are :"),
  opts(img(20, 20, (212, 880, 880, 1005),
           "Option 1: A is a cyclohexane ring with three OCH3 groups at the 1,3,5 positions; B is a cyclohexane ring with HO at the upper left, OH at the bottom and a side chain at the upper right ending in OH"),
       img(20, 20, (212, 1010, 820, 1135),
           "Option 2: A is a cyclohexane ring with three OCH3 groups at the 1,3,5 positions; B is a cyclohexane ring with three CH2OH groups at the 1,3,5 positions"),
       img(20, 20, (212, 1145, 880, 1274),
           "Option 3: A is a cyclohexane ring with three CH2OH groups at the 1,3,5 positions; B is a cyclohexane ring with HO at the upper left, OH at the bottom and a side chain at the upper right ending in OH"),
       img(20, 20, (212, 1274, 820, 1410),
           "Option 4: A is a cyclohexane ring with three CH2OH groups at the 1,3,5 positions; B is a cyclohexane ring with three OCH3 groups at the 1,3,5 positions")),
  ["D"],
  p("A has the higher boiling point than B: in the case of A, intermolecular H-bonding is possible, while in the case of B intermolecular H-bonding is not possible, hence B has the lower boiling point."))

at(21)

q(21, COORD,
  p(r"Complexes (\(\mathrm{ML_5}\)) of metals Ni and Fe have ideal square pyramidal and trigonal bipyramidal geometries, respectively. The sum of the \(90^\circ\), \(120^\circ\) and \(180^\circ\) L-M-L angles in the two complexes is _______"),
  [], {"value": 20, "tolerance": 0},
  p(r"Square pyramidal \(\mathrm{ML_5}\): \(90^\circ = 8\), \(180^\circ = 2\), total = 10 (as printed: \(90^\circ = 8\), \(180^\circ = 8\), total = 10).",
    r"Trigonal bipyramidal \(\mathrm{ML_5}\): \(120^\circ = 3\), \(90^\circ = 6\), \(180^\circ = 1\), total = 10.",
    "Sum = 20"),
  note="The printed solution is partly wrong or cut off: for the square pyramid it lists 180 degrees = 8 (the total of 10 needs 180 degrees = 2), and for the trigonal bipyramid it prints '12 degrees = 3' and 'total = 1'. The final answer 20 is unaffected. Question text prints 'Niand Fe'; typed as 'Ni and Fe'.")

q(22, "Thermodynamics",
  p(r"At constant volume, 4 mol of an ideal gas when heated from 300 K to 500 K changes its internal energy by 5000 J. The molar heat capacity at constant volume is _______"),
  [], {"value": 6.25, "tolerance": 0},
  p(r"\(\Delta U = n C_v \Delta T\)",
    r"\(5000 = 4 \times C_v (500 - 300)\)",
    r"\(C_v = 6.25\ \mathrm{J\,K^{-1}\,mol^{-1}}\)"))

q(23, HC,
  p(r"In the following sequence of reactions the maximum number of atoms present in molecule 'C' in one plane is _______.",
    r"\(\mathrm{A \xrightarrow[\text{Cu tube}]{\text{Red hot}} B \xrightarrow[\text{Anhydrous AlCl}_3]{\mathrm{CH_3Cl}\ (1\ \text{eq.})} C}\) (A is a lowest molecular weight alkyne)"),
  [], {"value": 13, "tolerance": 0},
  p(r"\(\mathrm{H{-}C{\equiv}C{-}H \xrightarrow{\text{Cu tube}}}\) benzene \(\mathrm{\xrightarrow[AlCl_3]{CH_3Cl}}\) toluene (C).",
    "In toluene all 6 ring carbons, the 5 ring hydrogens and the methyl carbon lie in one plane, and one hydrogen of the methyl group can also lie in that plane: 13 atoms."))

q(24, "Electrochemistry",
  p(r"For an electrochemical cell \(\mathrm{Sn(s)|Sn^{2+}(aq, 1M)||Pb^{2+}(aq, 1M)|Pb(s)}\) the ratio \(\dfrac{[\mathrm{Sn^{2+}}]}{[\mathrm{Pb^{2+}}]}\) when this cell attains equilibrium is _______.",
    r"(Given : \(E^0_{\mathrm{Sn^{2+}|Sn}} = -0.14\) V, \(E^0_{\mathrm{Pb^{2+}|Pb}} = -0.13\) V, \(\dfrac{2.303RT}{F} = 0.06\))"),
  [], {"value": 2.15, "tolerance": 0.01},
  p(r"At equilibrium \(E_{cell} = 0\); \(E^0_{cell} = 0.01\) V",
    r"\(\mathrm{Sn + Pb^{2+} \longrightarrow Sn^{2+} + Pb}\)",
    r"\(E_{cell} = E^0_{cell} - \dfrac{0.06}{n}\log Q\)",
    r"\(0 = 0.01 - \dfrac{0.06}{2}\log\dfrac{[\mathrm{Sn^{2+}}]}{[\mathrm{Pb^{2+}}]}\)",
    r"\(\dfrac{1}{3} = \log\dfrac{[\mathrm{Sn^{2+}}]}{[\mathrm{Pb^{2+}}]}\)",
    r"\(\dfrac{[\mathrm{Sn^{2+}}]}{[\mathrm{Pb^{2+}}]} = 10^{1/3} = 2.15\)"))

at(22)

q(25, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{NaClO_3}\) is used, even in spacecraft, to produce \(\mathrm{O_2}\). The daily consumption of pure \(\mathrm{O_2}\) by a person is 492 L at 1 atm, 300 K. How much amount of \(\mathrm{NaClO_3}\), in grams, is required to produce \(\mathrm{O_2}\) for the daily consumption of a person at 1 atm, 300 K? __________",
    r"\(\mathrm{NaClO_3(s) + Fe(s) \rightarrow O_2(g) + NaCl(s) + FeO(s)}\)",
    r"\(R = 0.082\ \mathrm{L\,atm\,mol^{-1}\,K^{-1}}\)"),
  [], {"value": 2130, "tolerance": 0},
  p(r"Moles of \(\mathrm{NaClO_3}\) = moles of \(\mathrm{O_2}\)",
    r"Moles of \(\mathrm{O_2} = \dfrac{PV}{RT} = \dfrac{1 \times 492}{0.082 \times 300} = 20\) mol",
    r"Mass of \(\mathrm{NaClO_3} = 20 \times 106.5 = 2130\) g"))

paper.save()
