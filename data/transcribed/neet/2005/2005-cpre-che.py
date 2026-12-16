"""AIPMT (CBSE PMT) 2005 Preliminary, Chemistry (Q51 - Q100 as printed), from the Easy Biology Class paper with answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2005-cpre-che")
q, img, at = paper.q, paper.img, paper.at

OC = "Organic Chemistry: Some Basic Principles and Techniques"
ELEM = "Classification of Elements and Periodicity in Properties"
BOND = "Chemical Bonding and Molecular Structure"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
DF = "The d- and f-Block Elements"

at(11)

q(51, OC,
  p("Which amongst the following is the most stable carbocation ?"),
  opts(r"\(\mathrm{CH_3-\overset{+}{C}H-CH_3}\)",
       r"\(\mathrm{(CH_3)_3C^+}\)",
       r"\(\mathrm{\overset{+}{C}H_3}\)",
       r"\(\mathrm{CH_3\overset{+}{C}H_2}\)"),
  ["B"], None)

q(52, "Hydrocarbons",
  p(r"Products of the following reaction : \(\mathrm{CH_3C{\equiv}C{\cdot}CH_2CH_3}\) \(\xrightarrow[\text{(2) Hydrolysis}]{\text{(1) O}_3}\) ..... are :"),
  opts(r"\(\mathrm{CH_3CHO + CH_3CH_2CHO}\)",
       r"\(\mathrm{CH_3COOH + CH_3COCH_3}\)",
       r"\(\mathrm{CH_3COOH + HOOC \cdot CH_2CH_3}\)",
       r"\(\mathrm{CH_3COOH + CO_2}\)"),
  ["C"], None)

at(12)

q(53, "Equilibrium",
  p(r"At 25\(^\circ\)C, the dissociation constant of a base, BOH, is \(1.0 \times 10^{-12}\). The concentration of hydroxyl ions in 0.01 M aqueous solution of the base would be :"),
  opts(r"\(1.0 \times 10^{-6}\) mol L<sup>-1</sup>",
       r"\(1.0 \times 10^{-5}\) mol L<sup>-1</sup>",
       r"\(1.0 \times 10^{-8}\) mol L<sup>-1</sup>",
       r"\(1.0 \times 10^{-7}\) mol L<sup>-1</sup>"),
  ["D"], None)

q(54, OC,
  p("Which one of the following pairs represents stereoisomerism ?"),
  opts("Chain isomerism and rotational isomerism",
       "Structural isomerism and geometric isomerism",
       "Linkage isomerism and geometric isomerism",
       "Optical isomerism and geometric isomerism"),
  ["D"], None)

q(55, "Amines",
  p("Aniline in a set of reactions yielded a product D.",
    img(55, 12, (170, 825, 670, 912), "reaction scheme: aniline with NaNO2/HCl gives A, A with CuCN gives B, B with H2/Ni gives C, C with HNO2 gives D"),
    "The structure of the product D would be :"),
  opts(r"\(\mathrm{C_6H_5CH_2NH_2}\)",
       r"\(\mathrm{C_6H_5NHCH_2CH_3}\)",
       r"\(\mathrm{C_6H_5NHOH}\)",
       r"\(\mathrm{C_6H_5CH_2OH}\)"),
  ["D"], None)

q(56, BOND,
  p(r"The correct order in which the O \(-\) O bond length increases in the following is :"),
  opts(r"\(\mathrm{H_2O_2 \lt O_2 \lt O_3}\)",
       r"\(\mathrm{O_3 \lt H_2O_2 \lt O_2}\)",
       r"\(\mathrm{O_2 \lt O_3 \lt H_2O_2}\)",
       r"\(\mathrm{O_2 \lt H_2O_2 \lt O_3}\)"),
  ["C"], None)

q(57, "Electrochemistry",
  p("The mass of carbon anode consumed (giving only carbondioxide) in the production of 270 kg of aluminium metal from bauxite by the Hall process is : (Atomic mass Al = 27)"),
  opts("180 kg", "120 kg", "360 kg", "90 kg"),
  ["D"], None,
  note="Syllabus: Metallurgy / General Principles of Isolation of Elements (not in the NEET 2026 syllabus)")

at(13)

q(58, ALD,
  p("In a set of reactions, acetic acid yielded a product D.",
    img(58, 13, (170, 200, 650, 256), "reaction scheme: CH3COOH with SOCl2 gives A, A with benzene and anhydrous AlCl3 gives B, B with HCN gives C, C with HOH gives D"),
    "The structure of D would be :"),
  opts(img(58, 13, (205, 288, 420, 400), "benzene ring attached to a carbon bearing OH, COOH and CH3"),
       img(58, 13, (205, 395, 430, 498), "benzene ring attached through CH2 to a carbon bearing COOH, CH3 and OH"),
       img(58, 13, (205, 498, 430, 600), "benzene ring attached through CH2 to a carbon bearing OH, CH3 and CN"),
       img(58, 13, (205, 600, 430, 706), "benzene ring attached to a carbon bearing CN, CH3 and OH")),
  ["A"], None)

q(59, "Biomolecules",
  p("The cell membranes are mainly composed of :"),
  opts("carbohydrates", "proteins", "phospholipids", "fats"),
  ["C"], None)

q(60, ALD,
  p("The major organic product formed from the following reaction :",
    img(60, 13, (170, 965, 580, 1035), "a ketone treated with (i) CH3NH2, (ii) LiAlH4, (iii) H2O"),
    "......is :"),
  opts(img(60, 13, (205, 1040, 420, 1120), "skeletal structure of the alcohol with a CH3 and an OH on the same carbon"),
       img(60, 13, (205, 1120, 430, 1192), "skeletal structure of the secondary amine with NHCH3 on the carbon"),
       img(60, 13, (205, 1192, 460, 1270), "skeletal structure with O-NHCH3 and OH on the same carbon"),
       img(60, 13, (205, 1270, 430, 1350), "skeletal structure with NHCH3 and OH on the same carbon")),
  ["B"], None)

q(61, "Redox Reactions",
  p(r"The number of moles of \(\mathrm{KMnO_4}\) reduced by one mole of KI in alkaline medium is :"),
  opts("one fifth", "five", "one", "two"),
  ["D"], None)

at(14)

q(62, BOND,
  p("Which of the following molecules has trigonal planar geometry ?"),
  opts(r"\(\mathrm{IF_3}\)", r"\(\mathrm{PCl_3}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{BF_3}\)"),
  ["D"], None)

q(63, DF,
  p(r"The aqueous solution containing which one of the following ions will be colourless ? (Atomic no. : Sc = 21, Fe = 26, Ti = 22, Mn = 25)"),
  opts(r"\(\mathrm{Sc^{3+}}\)", r"\(\mathrm{Fe^{2+}}\)", r"\(\mathrm{Ti^{3+}}\)", r"\(\mathrm{Mn^{2+}}\)"),
  ["A"], None)

q(64, DF,
  p("Four successive members of the first row transition elements are listed below with their atomic numbers. Which one of them is expected to have the highest third ionization enthalpy ?"),
  opts("Vanadium (Z = 23)", "Chromium (Z = 24)", "Iron (Z = 26)", "Manganese (Z = 25)"),
  ["D"], None)

q(65, "Alcohols, Phenols and Ethers",
  p("Which one of the following compounds is most acidic ?"),
  opts(r"\(\mathrm{Cl-CH_2-CH_2-OH}\)",
       img(65, 14, (205, 985, 335, 1065), "2-nitrophenol: benzene ring with adjacent OH and NO2"),
       img(65, 14, (205, 1065, 335, 1137), "phenol: benzene ring with OH"),
       img(65, 14, (205, 1137, 335, 1225), "2-methylphenol: benzene ring with adjacent OH and CH3")),
  ["B"], None)

q(66, "Thermodynamics",
  p("A reaction occurs spontaneously if :"),
  opts(r"\(T\Delta S \lt \Delta H\) and both \(\Delta H\) and \(\Delta S\) are +ve",
       r"\(T\Delta S > \Delta H\) and both \(\Delta H\) and \(\Delta S\) are +ve",
       r"\(T\Delta S = \Delta H\) and both \(\Delta H\) and \(\Delta S\) are +ve",
       r"\(T\Delta S > \Delta H\) and \(\Delta H\) is +ve and \(\Delta S\) is -ve"),
  ["B"], None)

q(67, "Hydrocarbons",
  p("The monomer of the polymer :",
    img(67, 15, (170, 105, 450, 205), "carbocation (CH3)3C-CH2-C+(CH3)2"),
    "is :"),
  opts(img(67, 15, (205, 210, 370, 292), "H2C=C(CH3)2, 2-methylpropene"),
       r"\(\mathrm{(CH_3)_2C=C(CH_3)_2}\)",
       r"\(\mathrm{CH_3CH=CH \cdot CH_3}\)",
       r"\(\mathrm{CH_3CH=CH_2}\)"),
  ["A"], None,
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

at(15)

q(68, BOND,
  p("The correct sequence of increasing covalent character is represented by :"),
  opts(r"\(\mathrm{LiCl \lt NaCl \lt BeCl_2}\)",
       r"\(\mathrm{BeCl_2 \lt NaCl \lt LiCl}\)",
       r"\(\mathrm{NaCl \lt LiCl \lt BeCl_2}\)",
       r"\(\mathrm{BeCl_2 \lt LiCl \lt NaCl}\)"),
  ["C"], None)

q(69, "Equilibrium",
  p(r"What is the correct relationship between the pHs of isomolar solutions of sodium oxide (\(\mathrm{pH_1}\)), sodium sulphide (\(\mathrm{pH_2}\)), sodium selenide (\(\mathrm{pH_3}\)) and sodium telluride (\(\mathrm{pH_4}\)) ?"),
  opts(r"\(\mathrm{pH_1 > pH_2 \approx pH_3 > pH_4}\)",
       r"\(\mathrm{pH_1 \lt pH_2 \lt pH_3 \lt pH_4}\)",
       r"\(\mathrm{pH_1 \lt pH_2 \lt pH_3 \approx pH_4}\)",
       r"\(\mathrm{pH_1 > pH_2 > pH_3 > pH_4}\)"),
  ["D"], None)

q(70, "Thermodynamics",
  p("Which of the following pairs of a chemical reaction is certain to result in a spontaneous reaction ?"),
  opts("Exothermic and decreasing disorder",
       "Endothermic and increasing disorder",
       "Exothermic and increasing disorder",
       "Endothermic and decreasing disorder"),
  ["C"], None)

q(71, "Solutions",
  p("The vapour pressure of two liquids P and Q are 80 and 60 torr, respectively. The total vapour pressure of solution obtained by mixing 3 moles of P and 2 moles of Q would be :"),
  opts("144 torr", "288 torr", "14 torr", "72 torr"),
  ["D"], None)

q(72, "Hydrocarbons",
  p("Which one of the following alkenes will react faster with H<sub>2</sub> under catalytic hydrogenation conditions ?",
    "(R = Alkyl substituent)"),
  opts(img(72, 16, (205, 105, 420, 212), "alkene with two R groups on one carbon and two H on the other carbon"),
       img(72, 16, (205, 212, 420, 312), "alkene with two R groups on each carbon"),
       img(72, 16, (205, 312, 420, 412), "alkene with R and H on each carbon, both R groups on the same side"),
       img(72, 16, (205, 412, 420, 512), "alkene with R,R on one carbon and R,H on the other carbon")),
  ["A"], None)

at(16)

q(73, "Chemical Kinetics",
  p(r"For a first order reaction A \(\rightarrow\) B, the reaction rate at reactant concentration of 0.01 M is found to be \(2.0 \times 10^{-5}\) mol L<sup>-1</sup> s<sup>-1</sup>. The half life period of the reaction is :"),
  opts("227 s", "327 s", "527 s", "347 s"),
  ["D"], None)

q(74, "The p-Block Elements",
  p("Which of the following is the electron deficient molecule ?"),
  opts(r"\(\mathrm{B_2H_6}\)", r"\(\mathrm{C_2H_6}\)", r"\(\mathrm{PH_3}\)", r"\(\mathrm{SiH_4}\)"),
  ["A"], None)

q(75, "Structure of Atom",
  p(r"A nuclide of an alkaline earth metal undergoes radioactive decay by emission of three \(\alpha\)-particles in succession. The group of the periodic table to which the resulting daughter element would belong is :"),
  opts("Group 14", "Group 16", "Group 4", "Group 6"),
  ["A"], None,
  note="Syllabus: Nuclear Chemistry / Radioactivity (not in the NEET 2026 syllabus)")

q(76, BOND,
  p("The surface tension of which of the following liquid is maximum ?"),
  opts(r"\(\mathrm{H_2O}\)", r"\(\mathrm{C_6H_6}\)", r"\(\mathrm{CH_3OH}\)", r"\(\mathrm{C_2H_5OH}\)"),
  ["A"], None,
  note="Syllabus: States of Matter, liquid state (not in the NEET 2026 syllabus)")

q(77, "Thermodynamics",
  p(r"The absolute enthalpy of neutralisation of the reaction : \(\mathrm{MgO(s) + 2HCl(aq) \rightarrow MgCl_2(aq) + H_2O(l)}\) will be :"),
  opts(r"less than \(-57.33\) kJ mol<sup>-1</sup>",
       r"\(-57.33\) kJ mol<sup>-1</sup>",
       r"greater than \(-57.33\) kJ mol<sup>-1</sup>",
       r"\(57.33\) kJ mol<sup>-1</sup>"),
  ["A"], None)

at(17)

q(78, "Solutions",
  p("Which one of the following forms micelles in aqueous solution above certain concentration ?"),
  opts("Urea", "Dodecyl trimethyl ammonium chloride", "Pyridinium chloride", "Glucose"),
  ["B"], None,
  note="Syllabus: Surface Chemistry (not in the NEET 2026 syllabus)")

q(79, "Amines",
  p("Electrolytic reduction of nitrobenzene in weakly acidic medium gives :"),
  opts("aniline", "nitrosobenzene", "N-phenylhydroxylamine", "p-hydroxyaniline"),
  ["C"], None)

q(80, "Equilibrium",
  p(r"Equilibrium constants \(K_1\) and \(K_2\) for the following equilibria : \(\mathrm{NO(g) + \tfrac{1}{2}O_2(g)} \overset{K_1}{\rightleftharpoons} \mathrm{NO_2(g)}\) and \(\mathrm{2NO_2(g)} \overset{K_2}{\rightleftharpoons} \mathrm{2NO(g) + O_2(g)}\) are related as :"),
  opts(r"\(K_2 = 1/K_1\)", r"\(K_2 = K_1^2\)", r"\(K_2 = K_1/2\)", r"\(K_2 = 1/K_1^2\)"),
  ["D"], None)

q(81, BOND,
  p("Which of the following would have a permanent dipole moment ?"),
  opts(r"\(\mathrm{BF_3}\)", r"\(\mathrm{SiF_4}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{XeF_4}\)"),
  ["C"], None)

q(82, "Haloalkanes and Haloarenes",
  p("Which of the following undergoes nucleophilic substitution exclusively by S<sub>N</sub>1 mechanism ?"),
  opts("Benzyl chloride", "Ethyl chloride", "Chlorobenzene", "Isopropyl chloride"),
  ["A"], None)

q(83, "Chemical Kinetics",
  p("The rate of reaction between two reactants A and B decreases by a factor of 4, if the concentration of reactant B is doubled. The order of this reaction with respect to reactant B is :"),
  opts("-1", "-2", "1", "2"),
  ["B"], None)

at(18)

q(84, "Solutions",
  p("In a face-centered cubic lattice, a unit cell is shared equally by how many unit cells ?"),
  opts("8", "4", "2", "6"),
  ["D"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(85, "Solutions",
  p(r"A solution of urea (mol. mass 56 g mol<sup>-1</sup>) boils at 100.18\(^\circ\)C at the atmospheric pressure. If \(K_f\) and \(K_b\) for water are 1.86 and 0.512 K kg mol<sup>-1</sup> respectively, the above solution will freeze at :"),
  opts(r"\(-6.54^\circ\) C", r"\(-65.4^\circ\) C", r"\(65.4^\circ\) C", r"\(-0.654^\circ\) C"),
  ["D"], None)

q(86, "Biomolecules",
  p("Which functional group participates in disulphide bond formation in proteins ?"),
  opts("Thiolactone", "Thiol", "Thioether", "Thioester"),
  ["B"], None)

q(87, "Coordination Compounds",
  p("Which one of the following is an inner orbital complex as well as diamagnetic in behaviour ? (Atomic no. : Zn = 30, Cr = 24, Co = 27, Ni = 28)"),
  opts(r"\(\mathrm{[Zn(NH_3)_6]^{2+}}\)", r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\)",
       r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Ni(NH_3)_6]^{2+}}\)"),
  ["C"], None)

q(88, OC,
  p("The chirality of the compound",
    img(88, 18, (170, 1145, 340, 1250), "a stereocentre carbon bearing Br at the top, CH3 at lower left, Cl on a wedge at lower right and H on a hashed bond at right"),
    "is :"),
  opts("R", "S", "Z", "E"),
  ["A"], None)

q(89, "Equilibrium",
  p(r"\(\mathrm{H_2S}\) gas when passed through a solution of cations containing HCl precipitates the cations of second group of qualitative analysis but not those belonging to the fourth group. It is because :"),
  opts("presence of HCl decreases the sulphide ion concentration",
       "presence of HCl increases the sulphide ion concentration",
       "solubility product of group II sulphides is more than that of group IV sulphides",
       "sulphides of group IV cations are unstable in HCl"),
  ["A"], None)

at(19)

q(90, "The p-Block Elements",
  p("Which one of the following oxides is expected to exhibit paramagnetic behaviour ?"),
  opts(r"\(\mathrm{CO_2}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{ClO_2}\)", r"\(\mathrm{SiO_2}\)"),
  ["C"], None)

q(91, "Coordination Compounds",
  p("Which one of the following is expected to exhibit optical isomerism ? (en = ethylenediamine)"),
  opts(r"cis-\(\mathrm{[Pt(NH_3)_2Cl_2]}\)", r"trans-\(\mathrm{[Co(en)_2Cl_2]}\)",
       r"trans-\(\mathrm{[Pt(NH_3)_2Cl_2]}\)", r"cis-\(\mathrm{[Co(en)_2Cl_2]}\)"),
  ["D"], None)

q(92, "Structure of Atom",
  p(r"The energy of second Bohr orbit of the hydrogen atom is \(-328\) kJ mol<sup>-1</sup>; hence the energy of fourth Bohr orbit would be :"),
  opts(r"\(-41\) kJ mol<sup>-1</sup>", r"\(-1224\) kJ mol<sup>-1</sup>", r"\(-284\) kJ mol<sup>-1</sup>", r"\(-82\) kJ mol<sup>-1</sup>"),
  ["D"], None)

q(93, "The p-Block Elements",
  p("The correct order of acid strength is :"),
  opts(r"\(\mathrm{HClO \lt HClO_2 \lt HClO_3 \lt HClO_4}\)",
       r"\(\mathrm{HClO_4 \lt HClO \lt HClO_2 \lt HClO_3}\)",
       r"\(\mathrm{HClO_2 \lt HClO_3 \lt HClO_4 \lt HClO}\)",
       r"\(\mathrm{HClO_4 \lt HClO_3 \lt HClO_2 \lt HClO}\)"),
  ["A"], None)

q(94, DF,
  p("The main reason for larger number of oxidation states exhibited by the actinides than the corresponding lanthanides, is :"),
  opts("lesser energy difference between 5f and 6d orbitals than between 4f and 5d orbitals",
       "larger atomic size of actinides than the lanthanides",
       "more energy difference between 5f and 6d orbitals than between 4f and 5d orbitals",
       "greater reactive nature of the actinides than the lanthanides"),
  ["A"], None)

q(95, OC,
  p("Names of some compounds are given. Which one is not correct in IUPAC system ?"),
  opts(img(95, 19, (205, 1400, 420, 1465), "CH3-CH(OH)-CH(CH3)-CH3") + "<p>3-methyl-2 butanol</p>",
       r"\(\mathrm{CH_3-C{\equiv}C-CH(CH_3)_2}\) 4-methyl-2-pentyne",
       img(95, 20, (205, 145, 475, 210), "CH3-CH2-C(=CH2)-CH(CH3)-CH3 drawn with the ethyl and methyl branches below") + "<p>2-ethyl-3 methyl-but-1-ene</p>",
       img(95, 20, (205, 240, 560, 350), "CH3-CH2-CH2-CH(CH2CH3)-CH(CH3)-CH2CH3") + "<p>3-methyl-4 ethyl heptane</p>"),
  ["D"], None)

at(20)

q(96, ELEM,
  p("Which one of the following arrangements represents the correct order of electron gain enthalpy (with negative sign) of the given atomic species ?"),
  opts("Cl &lt; F &lt; S &lt; O", "O &lt; S &lt; F &lt; Cl", "S &lt; O &lt; Cl &lt; F", "F &lt; Cl &lt; O &lt; S"),
  ["B"], None)

q(97, "Solutions",
  p("A solution has a 1 : 4 mole ratio of pentane to hexane. The vapour pressure of the pure hydrocarbons at 20°C are 440 mm of Hg for pentane and 120 mm of Hg for hexane. The mole fraction of pentane in the vapour phase would be :"),
  opts("0.178", "0.278", "0.378", "0.478"),
  ["D"], None)

q(98, "Electrochemistry",
  p(r"4.5 g of aluminium (at. mass 27 amu) is deposited at cathode from \(\mathrm{Al^{3+}}\) solution by a certain quantity of electric charge. The volume of hydrogen produced at STP from \(\mathrm{H^+}\) ions in solution by the same quantity of electric charge will be :"),
  opts("22.4 L", "32.8 L", "5.6 L", "11.2 L"),
  ["C"], None)

q(99, OC,
  p("The best method for the separation of naphthalene and benzoic acid from their mixture is :"),
  opts("chromatography", "crystallisation", "distillation", "sublimation"),
  ["D"], None)

q(100, "Solutions",
  p("The mole fraction of the solute in one molal aqueous solution is :"),
  opts("0.054", "0.042", "0.018", "0.009"),
  ["C"], None)

paper.save()
