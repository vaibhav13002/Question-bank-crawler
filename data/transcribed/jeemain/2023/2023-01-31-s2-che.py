"""31 Jan 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Dumas method for the estimation of \(\mathrm{N_2}\), the sample is heated with copper oxide and the gas evolved is passed over :"),
  opts("Copper gauze", "Pd", "Ni", "Copper oxide"),
  ["A"],
  p(r"In Dumas method for the estimation of \(\mathrm{N_2}\), the sample is heated with copper oxide and the gas evolved is passed over copper gauze to reduce traces of nitrogen oxides into nitrogen gas."))

q(32, "Aldehydes, Ketones and Carboxylic Acids",
  p("Cyclohexylamine when treated with nitrous acid yields (P). On treating (P) with PCC results in (Q). When (Q) is heated with dil. NaOH we get (R). The final product (R) is :"),
  opts(img(32, 2, (200, 490, 350, 610), "1-hydroxy-1-cyclohexylcyclohexanone: a cyclohexanone ring whose carbon next to C=O carries OH and a cyclohexyl group"),
       img(32, 2, (415, 487, 600, 625), "2-cyclohexylidenecyclohexanone: cyclohexanone ring with a C=C double bond from the alpha carbon to a cyclohexane ring"),
       img(32, 2, (633, 490, 790, 610), "2-(cyclohex-1-enyl)cyclohexanone: cyclohexanone ring joined at the alpha carbon to a cyclohexene ring"),
       img(32, 2, (845, 485, 995, 595), "bicyclohexyl-2,2'-dione: two cyclohexanone rings joined by a single bond at their alpha carbons")),
  ["B"],
  p(img(32, 2, (170, 668, 975, 810), "cyclohexylamine with HNO2 gives cyclohexanol (P); PCC gives cyclohexanone (Q); dil. NaOH, heat (aldol condensation) gives 2-cyclohexylidenecyclohexanone (R)")))

q(33, "Some Basic Concepts of Chemistry",
  p("When a hydrocarbon A undergoes complete combustion it requires 11 equivalents of oxygen and produces 4 equivalents of water. What is the molecular formula of A ?"),
  opts(r"\(\mathrm{C_{11}H_8}\)", r"\(\mathrm{C_{11}H_4}\)", r"\(\mathrm{C_5H_8}\)", r"\(\mathrm{C_9H_8}\)"),
  ["D"],
  p(r"\(\mathrm{C_xH_y + \left(x + \frac{y}{4}\right)O_2 \rightarrow CO_2 + \frac{y}{2}H_2O}\)",
    r"\(\left(x + \frac{y}{4}\right)a = 11a\), so \(x + \frac{y}{4} = 11\)",
    r"\(\frac{y}{2}a = 4a\), so \(y = 8\); then \(x + \frac{8}{4} = 11\), \(x = 9\)",
    r"Formula = \(\mathrm{C_9H_8}\)"))

at(3)

q(34, "Equilibrium",
  p("Incorrect statement for the use of indicator in acid-base titration is :"),
  opts("Methyl orange may be used for a weak acid vs weak base titration.",
       "Phenolphthalein may be used for a strong acid vs strong base titration.",
       "Methyl orange is a suitable indicator for a strong acid vs weak base titration.",
       "Phenolphthalein is a suitable indicator for a weak acid vs strong base titration."),
  ["A"],
  p("Methyl orange is a suitable indicator for strong acid vs strong base and strong acid vs weak base titration.",
    "Phenolphthalein is a suitable indicator for strong acid vs strong base and weak acid vs strong base titration."))

q(35, "Structure of Atom",
  p("Arrange the following orbitals in decreasing order of energy.",
    "A. n = 3, l = 0, m = 0", "B. n = 4, l = 0, m = 0", "C. n = 3, l = 1, m = 0", "D. n = 3, l = 2, m = 1",
    "The correct option for the order is :"),
  opts("D > B > C > A", "B > D > C > A", "A > C > B > D", "D > B > A > C"),
  ["A"],
  p(r"In multi electronic species energy is decided on the basis of \((n + l)\) rule. So decreasing order of energy is 3d > 4s > 3p > 3s."))

q(36, "Chemistry in Everyday Life",
  p("Which of the following compounds are not used as disinfectants ?",
    "A. Chloroxylenol", "B. Bithional", "C. Veronal", "D. Prontosil", "E. Terpineol",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A, B, E", "C, D", "A, B", "B, D, E"),
  ["B"],
  p("Prontosil is an antibiotic, whereas veronal is a tranquilizer."))

q(37, "Chemistry in Everyday Life",
  p("In the following halogenated organic compounds the one with maximum number of chlorine atoms in its structure is :"),
  opts("Chloral", "Gammaxene", "Chloropicrin", "Freon-12"),
  ["B"],
  p(r"Chloral = \(\mathrm{CCl_3CHO}\)", r"Gammaxene = \(\mathrm{C_6H_6Cl_6}\)", r"Freon-12 = \(\mathrm{CF_2Cl_2}\)", r"DDT = \(\mathrm{C_{14}H_9Cl_5}\)"))

at(4)

q(38, "The d- and f-Block Elements",
  p(r"Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A) :</strong> The first ionization enthalpy of 3d series elements is more than that of group 2 metals",
    "<strong>Reason (R) :</strong> In 3d series of elements successive filling of d-orbitals takes place.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts(r"Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       r"<strong>(A)</strong> is true but <strong>(R)</strong> is false",
       r"<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is <strong>not</strong> the correct explanation of <strong>(A)</strong>"),
  ["A"],
  p(img(38, 4, (170, 455, 850, 520), "table of first ionization energies (kJ/mol) of 3d metals: Sc 631, Ti 656, V 650, Cr 653, Mn 717, Fe 762, Co 758, Ni 736, Cu 745, Zn 906"),
    img(38, 4, (170, 540, 630, 605), "table of first ionization energies (kJ/mol) of group 2 metals: Be 899, Mg 737, Ca 590, Sr 549, Ba 503, Ra 509")))

q(39, "Surface Chemistry",
  p("Match <strong>List I</strong> with <strong>List II</strong>",
    "<strong>List I</strong>", "A. Physisorption", "B. Chemisorption", r"C. \(\mathrm{N_2(g) + 3H_2(g) \xrightarrow{Fe(s)} 2NH_3(g)}\)", "D. Analytical Application or Adsorption",
    "<strong>List II</strong>", "I. Single Layer Adsorption", r"II. 20 – 40 kJ \(\mathrm{mol^{-1}}\)", "III. Chromatography", "IV. Heterogeneous catalysis",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A-III, B-IV, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-II, C-III, D-I"),
  ["C"],
  p("Chemisorption is single layer. Physisorption has \\(\\Delta H\\) = 20 – 40 kJ/mol.",
    r"\(\mathrm{N_2 + 3H_2 \xrightarrow{Fe} 2NH_3}\) is an example of heterogeneous catalysis.",
    "Analytical application of adsorption is used in chromatography."))

q(40, "Solutions",
  p("Evaluate the following statements for their correctness.",
    r"A. The elevation in boiling point temperature of water will be same for 0.1 M NaCl and 0.1 M urea.",
    "B. Azeotropic mixture boil without change in their composition.",
    "C. Osmosis always takes place from hypertonic to hypotonic solution.",
    r"D. The density of 32% \(\mathrm{H_2SO_4}\) solution having molarity 4.09 M is approximately 1.26 g \(\mathrm{mL^{-1}}\).",
    "E. A negatively charged sol is obtained when KI solution is added to silver nitrate solution.",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("B and D only", "B, D and E only", "A and C only", "A, B and C only"),
  ["A"],
  p(r"(A) \(\Delta T_b\) is not same, as 'i' value is different for two solutions.",
    "(B) Azeotropic mixture : Liquid mixtures which distill over without changes in composition are called constant boiling mixtures or Azeotropes or Azeotropic mixtures.",
    "(C) Osmosis takes place from hypotonic to hypertonic.",
    r"(D) \(M = \frac{32 \times 10 \times 1.26}{98} \approx 4.09\) M",
    r"(E) When KI is added to \(\mathrm{AgNO_3}\) solution then positively charged sol is formed."))

at(5)

q(41, "The d- and f-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Upon heating a borax bead dipped in cupric sulphate in a luminous flame, the colour of the bead becomes green.",
    "<strong>Statement II :</strong> The green colour observed is due to the formation of copper(I) metaborate",
    "In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below :"),
  opts(r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       r"<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       r"<strong>Statement I</strong> is true but <strong>Statement II</strong> is false"),
  ["A"],
  p("As blue colour is obtained due to copper(II) metaborate while copper(I) metaborate is colourless."))

q(42, "Amines",
  p(r"An organic compound [A] (\(\mathrm{C_4H_{11}N}\)), shows optical activity and gives \(\mathrm{N_2}\) gas on treatment with \(\mathrm{HNO_2}\). The compound [A] reacts with \(\mathrm{PhSO_2Cl}\) producing a compound which is soluble in KOH. The structure of A is :"),
  opts(img(42, 5, (200, 880, 375, 925), "straight-chain butylamine: CH3CH2CH2CH2-NH2 in skeletal form"),
       img(42, 5, (635, 820, 745, 970), "N-ethyl-N,N-dimethylamine: tertiary amine with nitrogen lone pair, bearing two methyl groups and an ethyl group"),
       img(42, 5, (199, 975, 365, 1125), "N-methylpropylamine: secondary amine with nitrogen lone pair, a methyl group, an H and a propyl chain"),
       img(42, 5, (630, 1015, 765, 1080), "sec-butylamine (butan-2-amine): skeletal chain with NH2 on the second carbon")),
  ["D"],
  p("Given :",
    "1. Compound is optically active, so it contains a chiral carbon/nitrogen.",
    r"2. Compound liberates \(\mathrm{N_2}\) gas with \(\mathrm{HNO_2}\), so it is a primary amine.",
    r"3. Compound reacts with \(\mathrm{PhSO_2Cl}\) and the product is soluble in KOH, so it is a primary amine.",
    "Therefore only the following structure satisfies all the above conditions.",
    img(42, 5, (305, 1295, 445, 1340), "sec-butylamine with the chiral carbon marked by an asterisk and NH2 on it")))

at(6)

q(43, "Biomolecules",
  p(r"Compound A, \(\mathrm{C_5H_{10}O_5}\), given a tetraacetate with \(\mathrm{Ac_2O}\) and oxidation of A with \(\mathrm{Br_2}\)–\(\mathrm{H_2O}\) gives an acid, \(\mathrm{C_5H_{10}O_6}\). Reduction of A with HI gives isopentane. The possible structure of A is :"),
  opts(img(43, 6, (198, 175, 330, 345), "ketose: CH2OH-C(=O)-C(OH)(CH2OH)(CH2OH)-like structure with a branched carbon carrying two CH2OH groups and an OH, next to a C=O and CH2OH"),
       img(43, 6, (630, 220, 730, 345), "straight-chain aldopentose: CHO-(CHOH)3-CH2OH"),
       img(43, 6, (199, 345, 320, 550), "branched aldopentose: CHO-CH(OH)-C(OH)(CH2OH)(CH2OH)"),
       img(43, 6, (635, 410, 930, 550), "ketose-like structure: HOCH2-C(=O)-CH(OH)-... with CH(OH) and CH2OH groups")),
  ["C"],
  p(img(43, 6, (172, 588, 800, 790), "branched aldopentose CHO-CH(OH)-C(OH)(CH2OH)(CH2OH): with Br2/H2O gives the corresponding acid, with Ac2O gives the tetraacetate, with HI gives isopentane")))

q(44, "Hydrogen",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> \(\mathrm{H_2O_2}\) is used in the synthesis of Cephalosporin",
    r"<strong>Statement II :</strong> \(\mathrm{H_2O_2}\) is used for the restoration of aerobic conditions to sewage wastes.",
    "In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below :"),
  opts(r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect"),
  ["B"],
  p(r"\(\mathrm{H_2O_2}\) is used in the manufacture of cephalosporin and in oxidation of cyanides, restoration of aerobic conditions to sewage wastes, etc.",
    "From NCERT. Page no. 294 (XI)"))

q(45, "Hydrocarbons",
  p(r"A hydrocarbon 'X' with formula \(\mathrm{C_6H_8}\) uses two moles of \(\mathrm{H_2}\) on catalytic hydrogenation of its one mole. On ozonolysis, 'X' yields two moles of methane dicarbaldehyde. The hydrocarbon 'X' is :"),
  opts("hexa-1,3,5-triene", "1-methylcyclopenta-1,4-diene", "cyclohexa-1,3-diene", "cyclohexa-1,4-diene"),
  ["D"],
  p(img(45, 7, (170, 125, 610, 260), "cyclohexa-1,4-diene (C6H8) with O3 (ozonolysis), then Zn/H2O gives 2 moles of OHC-CH2-CHO")))

at(7)

q(46, "The d- and f-Block Elements",
  p("Which of the following elements have half-filled f-orbitals in their ground state ?",
    "(Given : atomic number Sm - 62 ; Eu - 63; Tb - 65; Gd - 64, Pm - 61)",
    "A. Sm", "B. Eu", "C. Tb", "D. Gd", "E. Pm",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A and B only", "C and D only", "B and D only", "A and E only"),
  ["C"],
  p(r"Sm (Z = 62) = \(4f^6 6s^2\)", r"Eu (Z = 63) = \(4f^7 6s^2\)", r"Tb (Z = 65) = \(4f^9 6s^2\)",
    r"Gd (Z = 64) = \(4f^7 5d^1 6s^2\)", r"Pm (Z = 61) = \(4f^5 6s^2\)",
    "Here Eu and Gd have half-filled configuration."))

q(47, "The p-Block Elements",
  p("The Lewis acid character of boron tri halides follows the order :"),
  opts(r"\(\mathrm{BCl_3 > BF_3 > BBr_3 > BI_3}\)", r"\(\mathrm{BI_3 > BBr_3 > BCl_3 > BF_3}\)",
       r"\(\mathrm{BBr_3 > BI_3 > BCl_3 > BF_3}\)", r"\(\mathrm{BF_3 > BCl_3 > BBr_3 > BI_3}\)"),
  ["B"],
  p(r"Due to back bonding, acidic strength of boron tri halide follows the order",
    r"\(\mathrm{BF_3 \lt BCl_3 \lt BBr_3 \lt BI_3}\)"))

q(48, "Environmental Chemistry",
  p("The normal rain water is slightly acidic and its pH value is 5.6 because of which one of the following ?"),
  opts(r"\(\mathrm{CO_2 + H_2O \rightarrow H_2CO_3}\)", r"\(\mathrm{N_2O_5 + H_2O \rightarrow 2HNO_3}\)",
       r"\(\mathrm{2SO_2 + O_2 + 2H_2O \rightarrow 2H_2SO_4}\)", r"\(\mathrm{4NO_2 + O_2 + 2H_2O \rightarrow 4HNO_3}\)"),
  ["A"],
  p(r"Rain water has pH 5 – 6 due to presence of \(\mathrm{H^+}\) ion formed by the reaction of rain water with carbon dioxide present in the atmosphere.",
    r"\(\mathrm{H_2O(l) + CO_2(g) \rightleftharpoons H_2CO_3}\)",
    r"\(\mathrm{H_2CO_3 \rightleftharpoons H^+ + HCO_3^-}\)"))

q(49, "General Principles and Processes of Isolation of Elements",
  p("Which one of the following statements is incorrect ?"),
  opts("van Arkel method is used to purify tungsten.",
       "The malleable iron is prepared from cast iron by oxidising impurities in a reverberatory furnace.",
       "Cast iron is obtained by melting pig iron with scrap iron and coke using hot air blast.",
       "Boron and Indium can be purified by zone refining method."),
  ["A"],
  p("van Arkel method is used to purify Zirconium and Titanium."))

at(8)

q(50, "The s-Block Elements",
  p("The element playing significant role in neuromuscular function and interneuronal transmission is :"),
  opts("Be", "Mg", "Ca", "Li"),
  ["C"],
  p("Calcium plays important role in neuromuscular function, interneuronal transmission, cell membrane integrity and blood coagulation.", "From NCERT."))

q(51, "Thermodynamics",
  p(r"Enthalpies of formation of \(\mathrm{CCl_4(g)}\), \(\mathrm{H_2O(g)}\), \(\mathrm{CO_2(g)}\) and HCl are –105, –242, –394 and –92 kJ \(\mathrm{mol^{-1}}\) respectively. The magnitude of enthalpy of the reaction given below is ________ kJ \(\mathrm{mol^{-1}}\). (nearest integer)",
    r"\(\mathrm{CCl_4(g) + 2H_2O(g) \rightarrow CO_2(g) + 4HCl(g)}\)"),
  [],
  {"value": 173, "tolerance": 0},
  p(r"\(\Delta H = \Delta H_f^\circ(\mathrm{CO_2, g}) + 4\Delta H_f^\circ(\mathrm{HCl}) - \Delta H_f^\circ(\mathrm{CCl_4}) - 2\Delta H_f^\circ(\mathrm{H_2O, g})\)",
    r"\(= [-394] + 4[-92] + 105 - 2 \times [-242]\)",
    r"\(= -394 - 368 + 105 + 484\)",
    r"\(= -173\) kJ/mol"))

q(52, "Coordination Compounds",
  p(r"If the CFSE of \(\mathrm{[Ti(H_2O)_6]^{3+}}\) is –96.0 kJ/mol, this complex will absorb maximum at wavelength ______ nm. (nearest integer)",
    r"Assume Planck's constant (h) = \(6.4 \times 10^{-34}\) Js, Speed of light (c) = \(3.0 \times 10^8\) m/s and Avogadro's constant (\(N_A\)) = \(6 \times 10^{23}\)/mol."),
  [],
  {"value": 480, "tolerance": 0},
  p(r"\(\mathrm{[Ti(H_2O)_6]^{3+}}\)",
    r"\(\mathrm{Ti^{3+}}\) : \(3d^1\), so \(t_{2g}^{1,0,0}\), \(e_g^{0,0}\)",
    r"CFSE = \([-0.4\,n_{t_{2g}} + 0.6\,n_{e_g}]\Delta_o\)",
    r"\(\frac{-96 \times 10^3}{6 \times 10^{23}} = -0.4\,\Delta_o\)",
    r"\(\Delta_o = \frac{96 \times 10^3}{0.4 \times 6 \times 10^{23}} = 4 \times 10^{-19}\) J",
    r"\(\Delta_o = \frac{hc}{\lambda} = 4 \times 10^{-19}\) J",
    r"\(\lambda = \frac{6.4 \times 10^{-34} \times 3 \times 10^8}{4 \times 10^{-19}} = 4.8 \times 10^{-7}\) m",
    r"\(\lambda = 480 \times 10^{-9}\) m = 480 nm"))

q(53, "The s-Block Elements",
  p(r"The number of alkali metal(s), from Li, K, Cs, Rb having ionization enthalpy greater than 400 kJ \(\mathrm{mol^{-1}}\) and forming stable super oxide is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(53, 9, (170, 150, 575, 205), "table of first ionization energies (kJ/mol): Li 520, Na 496, K 419, Rb 403, Cs 376"),
    r"The super oxide \(\mathrm{O_2^-}\) ion is stable only in the presence of large cations K, Rb, Cs.",
    r"K, Rb have \(\mathrm{IE_1}\) > 400 kJ/mol."))

at(9)

q(54, "Equilibrium",
  p(r"At 298 K, the solubility of silver chloride in water is \(1.434 \times 10^{-3}\) g \(\mathrm{L^{-1}}\). The value of \(-\log K_{sp}\) for silver chloride is ________.",
    r"(Given mass of Ag is 107.9 g \(\mathrm{mol^{-1}}\), and mass of Cl is 35.5 g \(\mathrm{mol^{-1}}\))"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Solubility \(s = \frac{1.434}{143.4} \times 10^{-3} = 10^{-5}\) M",
    r"\(K_{sp}(\mathrm{AgCl}) = s^2 = 10^{-10}\)",
    r"\(-\log K_{sp} = 10\)"))

q(55, "Some Basic Concepts of Chemistry",
  p(r"A sample of a metal oxide has formula \(\mathrm{M_{0.83}O_{1.00}}\). The metal M can exist in two oxidation states +2 and +3. In the sample of \(\mathrm{M_{0.83}O_{1.00}}\), the percentage of metal ions existing in +2 oxidation state is ________%. (nearest integer)"),
  [],
  {"value": 59, "tolerance": 0},
  p(r"Let no. of ions of \(\mathrm{M^{2+}} = x\) and \(\mathrm{M^{3+}} = 0.83 - x\)",
    r"\(2x + 3(0.83 - x) + 1(-2) = 0\)",
    r"\(2x + 2.49 - 3x - 2 = 0\), \(x = 0.49\)",
    r"\(\%\ \mathrm{M^{2+}}\) ions \(= \frac{0.49}{0.83} \times 100 = 59.03\)"))

q(56, "Aldehydes, Ketones and Carboxylic Acids",
  p("The number of molecules which gives haloform test among the following molecules is ________.",
    img(56, 9, (170, 925, 1030, 1160), "six molecules: 2,4-dimethylacetophenone (aryl methyl ketone), ethyl 3-oxopentanoate (CH3CH2COCH2COOEt), acetophenone, pentan-3-ol, butan-2-ol, and 2-methyl-5,5-dimethylcyclohexane-1,3-dione")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(56, 9, (170, 1215, 600, 1312), "three structures that give the haloform test: acetophenone, a methyl ketone, and a secondary alcohol with CH3-CH(OH)- group"),
    r"Aldehydes or ketones with acyl group \(\mathrm{-C(=O)-CH_3}\) or \(\mathrm{-CH(OH)-CH_3}\) group give haloform test."),
  note="The structures drawn in the solution differ slightly from those in the question (it shows a methyl ketone and a hexan-2-ol type alcohol); the count of 3 (the two aryl/alkyl methyl ketone type molecules and butan-2-ol) matches the answer.")

at(10)

q(57, "Chemical Bonding and Molecular Structure",
  p(r"Amongst the following, the number of species having the linear shape is ________.",
    r"\(\mathrm{XeF_2}\), \(\mathrm{I_3^+}\), \(\mathrm{C_3O_2}\), \(\mathrm{I_3^-}\), \(\mathrm{CO_2}\), \(\mathrm{SO_2}\), \(\mathrm{BeCl_2}\) and \(\mathrm{BCl_2^-}\)"),
  [],
  {"value": 5, "tolerance": 0},
  p(img(57, 10, (170, 260, 1010, 720), "shapes: XeF2 linear; I3+ V-shaped; C3O2 (O=C=C=C=O) linear; I3- linear; CO2 linear; SO2 V-shaped; BeCl2 linear; BCl2- V-shaped")))

q(58, "Chemical Kinetics",
  p(r"The rate constant for a first order reaction is 20 \(\mathrm{min^{-1}}\). The time required for the initial concentration of the reactant to reduce to its \(\frac{1}{32}\) level is ________ \(\times 10^{-2}\) min. (Nearest integer)",
    r"(Given : ln 10 = 2.303, log 2 = 0.3010)"),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(t_{1/2} = \frac{0.693}{k} = \frac{0.693}{20} = 0.03465\) min",
    r"\(\left(\frac{1}{2}\right)^n = \frac{1}{32} = \left(\frac{1}{2}\right)^5\)",
    "No. of half life = 5",
    r"Time required = \(0.03465 \times 5 = 0.17325\) min = \(17.325 \times 10^{-2}\) min"))

at(11)

q(59, "Some Basic Concepts of Chemistry",
  p("Assume carbon burns according to following equation :",
    r"\(\mathrm{2C(s) + O_2(g) \rightarrow 2CO(g)}\)",
    r"when 12 g carbon is burnt in 48 g of oxygen, the volume of carbon monoxide produced is ________ \(\times 10^{-1}\) L at STP [nearest integer]",
    r"[Given : Assume CO as ideal gas, Mass of C is 12 g \(\mathrm{mol^{-1}}\), mass of O is 16 g \(\mathrm{mol^{-1}}\) and molar volume of an ideal gas at STP is 22.7 L \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 227, "tolerance": 0},
  p(r"\(\mathrm{2C + O_2 \rightarrow 2CO}\)",
    r"Moles of C = \(\frac{12}{12} = 1\) mole (limiting reagent); moles of \(\mathrm{O_2}\) = \(\frac{48}{32} = 1.5\) mole",
    r"After reaction: C = 0, \(\mathrm{O_2}\) = 1.5 – 0.5 = 1.0 mole, CO = 1 mole",
    r"Mole of CO = 1 mole",
    r"\((V_{CO})_{\text{at STP}} = 22.7\) L \(= 227 \times 10^{-1}\) L"))

q(60, "Electrochemistry",
  p(r"The resistivity of a 0.8 M solution of an electrolyte is \(5 \times 10^{-3}\ \Omega\) cm. Its molar conductivity is ________ \(\times 10^4\ \Omega^{-1}\) \(\mathrm{cm^2\ mol^{-1}}\). (Nearest integer)"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Resistivity (\(\rho\)) = \(5 \times 10^{-3}\ \Omega\) cm, Molarity (M) = 0.8 M",
    r"Molar conductivity \(\lambda_M = \frac{1}{\rho} \times \frac{1000}{M}\)",
    r"\(= \frac{1}{5 \times 10^{-3}} \times \frac{1000}{0.8}\)",
    r"\(= 0.25 \times 10^6\)",
    r"\(= 25 \times 10^4\ \mathrm{cm^2\ mol^{-1}}\)"))

paper.save()
