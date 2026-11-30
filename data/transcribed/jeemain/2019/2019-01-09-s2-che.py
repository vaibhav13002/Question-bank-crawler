"""9 Jan 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
ENV = "Environmental Chemistry"

at(16)

q(1, "Structure of Atom",
  p("Which of the following combination of statements is true regarding the interpretation of the atomic orbitals ?",
    "(a) An electron in an orbital of high angular momentum stays away from the nucleus than an electron in the orbital of lower angular momentum.",
    "(b) For a given value of the principal quantum number, the size of the orbit is inversely proportional to the azimuthal quantum number.",
    r"(c) According to wave mechanics, the ground state angular momentum is equal to \(\frac{h}{2\pi}\).",
    r"(d) The plot of \(\psi\) Vs r for various azimuthal quantum numbers, shows peak shifting towards higher r value."),
  opts("(b), (c)", "(a), (d)", "(a), (b)", "(a), (c)"),
  ["B"],
  p("In ground state (1s orbital)",
    r"\(\therefore\) Orbital angular momentum = \(\sqrt{\ell(\ell+1)}\,\frac{h}{2\pi}\)."))

q(2, "Solutions",
  p(r"A solution containing 62 g ethylene glycol in 250 g water is cooled to \(-10^\circ\mathrm{C}\). If \(\mathrm{K_f}\) for water is 1.86 K kg mol\(^{-1}\), the amount of water (in g) separated as ice is :"),
  opts("32", "16", "64", "48"),
  ["C"],
  p(r"\(\Delta T_f = K_f \times m\)",
    r"\(10 = 1.86 \times \frac{62/62}{W_{(gm)}} \times 1000\)",
    r"\(W = 186\) gm",
    r"\(\therefore\) Amount of water separated as ice = (250 \(-\) 186) = 64 gm"))

q(3, "Surface Chemistry",
  p("For coagulation of arsenious sulphide sol which one of the following salt solution will be most effective ?"),
  opts(r"\(\mathrm{AlCl_3}\)", r"\(\mathrm{NaCl}\)", r"\(\mathrm{Na_3PO_4}\)", r"\(\mathrm{BaCl_2}\)"),
  ["A"],
  p(r"Arsenic sulphide is a negatively changed sol so cation having maximum charge will be most effective for coagulation of \(\mathrm{As_2S_3}\) sol."))

at(17)

q(4, "Chemical Bonding and Molecular Structure",
  p("In which of the following processes, the bond order has increased and paramagnetic character has changed to diamagnetic?"),
  opts(r"\(\mathrm{NO \rightarrow NO^+}\)", r"\(\mathrm{O_2 \rightarrow O_2^+}\)",
       r"\(\mathrm{N_2 \rightarrow N_2^+}\)", r"\(\mathrm{O_2 \rightarrow O_2^{2-}}\)"),
  ["A"],
  p(r"Process : Change in magnetic nature : Bond order change",
    r"\(\mathrm{N_2 \rightarrow N_2^+}\) : Dia \(\rightarrow\) Para : 3 \(\rightarrow\) 2.5",
    r"\(\mathrm{NO \rightarrow NO^+}\) : Para \(\rightarrow\) dia : 2.5 \(\rightarrow\) 3",
    r"\(\mathrm{O_2 \rightarrow O_2^{-2}}\) : Para \(\rightarrow\) dia : 2 \(\rightarrow\) 1",
    r"\(\mathrm{O_2 \rightarrow O_2^+}\) : Para \(\rightarrow\) Para : 2 \(\rightarrow\) 2.5"))

q(5, "Coordination Compounds",
  p(r"The complex that has highest crystal field splitting energy (\(\Delta\)), is :"),
  opts(r"\(\mathrm{K_3[Co(CN)_6]}\)", r"\(\mathrm{K_2[CoCl_4]}\)",
       r"\(\mathrm{[Co(NH_3)_5Cl]\,Cl_2}\)", r"\(\mathrm{[Co(NH_3)_5(H_2O)Cl_3]}\)"),
  ["A"],
  p(r"Complex \(\mathrm{K_3\,[Co(CN)_6]}\) have \(\mathrm{CN^-}\) ligand which is a strong field ligand amongst the given ligands in all complexes, therefore CFSE is highest."))

q(6, "Some Basic Concepts of Chemistry",
  p(r"For the following reaction, the mass of water produced from 445 g of \(\mathrm{C_{57}H_{110}O_6}\) is :",
    r"\(\mathrm{2C_{57}H_{110}O_6(s) + 163O_2(g) \rightarrow 114CO_2(g) + 110\,H_2O(\ell)}\)"),
  opts("445g", "490 g", "495g", "890 g"),
  ["C"],
  p(r"Moles of \(\mathrm{C_{57}H_{110}O_6}\) = \(\frac{445}{890}\) = 0.5",
    r"\(\frac{n_{C_{57}H_{110}O_6}}{2} = \frac{n_{H_2O}}{110}\)",
    r"Mass of \(\mathrm{H_2O}\) = 55 \(\times\) 0.5 \(\times\) 18 = 495 gm"),
  key="Verified on review (printed key: option 3)",
  note="The question printed 4.45 g, a misprint for 445 g (the solution and all options use 445 g); restored to 445 g. M = 890 g/mol, so 0.5 mol gives 0.5 × 55 = 27.5 mol of water = 495 g, option 3.")

q(7, "Electrochemistry",
  p(r"If the standard electrode potential for a cell is 2 V at 300 K, the equilibrium constant (K) for the reaction",
    r"\(\mathrm{Zn(s) + Cu^{2+}(aq) \rightleftharpoons Zn^{2+}(aq) + Cu(s)}\)",
    r"At 300 K is approximately",
    r"(R = 8 J K\(^{-1}\) mol\(^{-1}\), F = 96000 C mol\(^{-1}\))"),
  opts(r"\(e^{160}\)", r"\(e^{-160}\)", r"\(e^{-80}\)", r"\(e^{320}\)"),
  ["A"],
  p(r"\(\Delta G^o = -RT\,\ell nk\)",
    r"\(-nF\,E^o_{cell} = -RT\,\ell nK\)",
    r"\(-2 \times 96000 \times 2 = -8 \times 300 \times \ell nk\)",
    r"\(k = e^{160}\)"))

at(18)

q(8, "Thermodynamics",
  p(r"The entropy change associated with the conversion of 1 kg of ice at 273 K to water vapours at 383 K is : (Specific heat of water liquid and water vapour are 4.2 kJ K\(^{-1}\) kg\(^{-1}\) and 2.0 kJ K\(^{-1}\) kg\(^{-1}\) heat of liquid fusion and vapourisation of water are 334 kJ kg\(^{-1}\) and 2491 kJ kg\(^{-1}\), respectively). (log 273 = 2.436, log 373 = 2.572, log 383 = 2.583)"),
  opts(r"2.64 kJ kg\(^{-1}\) K\(^{-1}\)", r"9.26 kJ kg\(^{-1}\) K\(^{-1}\)",
       r"7.90 kJ kg\(^{-1}\) K\(^{-1}\)", r"8.49 kJ kg\(^{-1}\) K\(^{-1}\)"),
  ["B"],
  p(r"\(\mathrm{H_2O_{(s)}\ (273K) \rightarrow H_2O_{(\ell)}\ (273K)}\)  \(\Delta S_1 = \frac{\Delta H_{fusion}}{T} = \frac{334}{273} = 1.22\)",
    r"\(\mathrm{H_2O_{(\ell)}\ (273K) \rightarrow H_2O_{(\ell)}\ (373K)}\)  \(\Delta S_2 = 4.2 \times \ell n\left(\frac{373}{273}\right) = 1.31\)",
    r"\(\mathrm{H_2O_{(\ell)}\ (373K) \rightarrow H_2O_{(g)}\ (373K)}\)  \(\Delta S_3 = \frac{\Delta H_{vap}}{T} = \frac{2491}{373} = 6.67\)",
    r"\(\mathrm{H_2O_{(g)}\ (373K) \rightarrow H_2O_{(g)}\ (383K)}\)  \(\Delta S_4 = 2\ell n\left(\frac{383}{373}\right) = .0529\)",
    r"\(\Delta S_{total}\) = 9.26 kJ kg\(^{-1}\) K\(^{-1}\)"))

q(9, "Chemical Kinetics",
  p(r"For the reaction, 2A + B \(\rightarrow\) products, when the concentrations of A and B both were doubled, the rate of the reaction increased from 0.3 mol L\(^{-1}\) s\(^{-1}\) to 2.4 mol L\(^{-1}\) s\(^{-1}\). When the concentration of A alone is doubled, the rate increased from 0.3 mol L\(^{-1}\) s\(^{-1}\) to 0.6 mol L\(^{-1}\) s\(^{-1}\). Which one of the following statements is correct?"),
  opts("Order of the reaction with respect to A is 2.", "Total order of the reaction is 4.",
       "Order of the reaction with respect to B is 1.", "Order of the reaction with respect to B is 2."),
  ["D"],
  p(r"\(r = k\,[A]^x\,[B]^y\)",
    r"\(8 \propto (2)^x\,(2)^y\)  ....(1)",
    r"\(2 \propto (2)^x\)  ....(2)",
    r"\(\therefore\) x = 1, y = 2",
    r"\(\therefore\) order w.r.t. B is two"))

q(10, "Amines",
  p("The major product obtained in the following reaction is :",
    img(10, 18, (185, 1115, 585, 1220),
        "Reaction scheme: a benzene ring attached to a carbon bearing OH, which is joined to a carbon bearing CH3 and NH2 below; reagent (CH3CO)2O / Pyridine (1 eqv.), room temp.")),
  opts(img(10, 18, (185, 1235, 420, 1340),
           "Benzene ring attached to a carbon bearing OH, next to a carbon with CH3 and NHCOCH3 (the amine acetylated, OH unchanged)"),
       img(10, 18, (700, 1225, 880, 1340),
           "Benzene ring with a COCH3 group on the ring next to the side chain, which has a carbon bearing OH and a carbon with CH3 and NH2"),
       img(10, 19, (185, 100, 385, 198),
           "Benzene ring attached to a carbon bearing OCOCH3, next to a carbon with CH3 and NH2 (the alcohol acetylated)"),
       img(10, 19, (700, 118, 920, 198),
           "Benzene ring attached to a carbon double bonded to a carbon bearing CH3 and NHCOCH3 (alkene)")),
  ["A"],
  p(img(10, 19, (185, 265, 650, 470),
        "Reaction scheme: the amino alcohol with (CH3CO)2O / pyridine, 1 equivalent, room temp. gives the same compound with NH converted to NH-C(=O)-CH3 and the OH unchanged; a note says NH2 is the better nucleophilic atom, on which acetylation will occur first")))

at(19)

q(11, "Amines",
  p(r"The increasing basicity order of the following compounds is :",
    r"(A) \(\mathrm{CH_3CH_2NH_2}\)  (B) \(\mathrm{CH_3CH_2NHCH_2CH_3}\)  (C) \(\mathrm{(CH_3)_3N}\) (i.e. \(\mathrm{H_3C-N(CH_3)-CH_3}\))  (D) \(\mathrm{Ph-NH-CH_3}\)"),
  opts(r"\((A) \lt (B) \lt (C) \lt (D)\)", r"\((D) \lt (C) \lt (B) \lt (A)\)", r"\((D) \lt (C) \lt (A) \lt (B)\)", r"\((A) \lt (B) \lt (D) \lt (C)\)"),
  ["C"],
  p(r"Basic strength",
    r"\(\mathrm{CH_3CH_2NHCH_2CH_3}\) (2\(^\circ\), lone pair does not participate in resonance) > \(\mathrm{CH_3CH_2NH_2}\) (1\(^\circ\)) > \(\mathrm{(CH_3)_3N}\) > \(\mathrm{Ph-NH-CH_3}\) (lone pair participates in resonance)"))

q(12, "Coordination Compounds",
  p(r"Homoleptic octahedral complexes of a metal ion \(\mathrm{M^{3+}}\) with three monodentate ligands \(\mathrm{L_1}\), \(\mathrm{L_2}\) and \(\mathrm{L_3}\) absorb wavelengths in the region of green, blue and red respectively. The increasing order of the ligand strength is -"),
  opts(r"\(\mathrm{L_3 \lt L_2 \lt L_1}\)", r"\(\mathrm{L_3 \lt L_1 \lt L_2}\)", r"\(\mathrm{L_1 \lt L_2 \lt L_3}\)", r"\(\mathrm{L_2 \lt L_1 \lt L_3}\)"),
  ["B"],
  p(r"Order of \(\lambda_{absorbed}\) = Red > Green > Blue (corresponding to \(\mathrm{L_3 > L_1 > L_2}\))",
    r"\(\left[\Delta_0 \propto \frac{1}{\lambda_{abs}}\right]\)",
    r"\(\therefore\) Order of \(\Delta_0\) will be \(\Rightarrow\) \(\mathrm{L_2 > L_1 > L_3}\)"))

q(13, "Classification of Elements and Periodicity in Properties",
  p(r"When the first electron gain enthalpy (\(\Delta_{eg}H\)) of oxygen is \(-141\) kJ/mol, Its second electron gain enthalpy is :"),
  opts("a positive value", "a more negative value than the first", "almost the same as that of the first",
       "negative, but less negative than the first"),
  ["A"],
  p(r"Second electron gain enthalpy is always positive for every element due to repulsion between some charge.",
    r"\(\mathrm{O(g) + 1e^- \rightarrow e^-(g)}\)  \(\Delta H_{eg}\) \(-141\) kJ/mol",
    r"\(\mathrm{O^-(g) + 1e^- \rightarrow O^{-2}(g)}\)  \(\Delta H\) = \(\oplus\)ve"))

at(20)

q(14, "Equilibrium",
  p("Consider the following reversible chemical reactions :",
    r"\(\mathrm{A_2(g) + B_2(g) \overset{K_1}{\rightleftharpoons} 2AB(g)}\)  ...(1)",
    r"\(\mathrm{6AB(g) \overset{K_2}{\rightleftharpoons} 3A_2(g) + 3B_2(g)}\)  ...(2)",
    r"The relation between \(K_1\) and \(K_2\) is :"),
  opts(r"\(K_2 = K_1^{-3}\)", r"\(K_1K_2 = \frac{1}{3}\)", r"\(K_1K_2 = 3\)", r"\(K_2 = K_1^{3}\)"),
  ["A"],
  p(r"\(K_1 = \frac{[AB]^2}{[A_2][B_2]}\)  ....(1)",
    r"\(K_2 = \frac{[A_2]^3[B_2]^3}{[AB]^6}\)  ....(2)",
    r"From Eq. (1) & (2)",
    r"\(K_2 = \left(\frac{1}{k_1}\right)^3\)",
    r"\(K_2 = K_1^{-3}\)"))

q(15, "The p-Block Elements",
  p(r"Good reducing nature of \(\mathrm{H_3PO_2}\) is attributed to the presence of :"),
  opts("One P–H bond", "Two P–OH bonds", "One P–OH bond", "Two P–H bonds"),
  ["D"],
  p(r"\(\mathrm{H_3PO_2}\) is a good reducing agent due to presence of two P–H bonds (structure: P bonded to one =O, one OH and two H)."))

q(16, ALD,
  p("The tests performed on compound X and their inferences are :",
    "Test (a) 2, 4-DNP test : Coloured Precipitate; (b) Iodoform test : Yellow Precipitate; (c) Azo-dye test : No dye formation",
    "Compound ‘X’ is -"),
  opts(img(16, 20, (185, 995, 400, 1090),
           "Benzene ring with N(CH3)2 and a CH2CHO group on adjacent ring carbons"),
       img(16, 20, (465, 1000, 615, 1090),
           "Benzene ring with NH2 and a CH2CHO group on adjacent ring carbons"),
       img(16, 20, (700, 995, 915, 1090),
           "Benzene ring with N(CH3)2 and a COCH3 group on adjacent ring carbons"),
       img(16, 20, (930, 1000, 1100, 1090),
           "Benzene ring with NH2 and a CH(OH)CH3 group on adjacent ring carbons")),
  ["C"],
  p(r"2, 4 DNP Test \(\Rightarrow\) Carbonyl confirm",
    r"Iodoform test \(\Rightarrow\) \(\mathrm{-C-CH_3}\) with C=O, confirm",
    r"No Azodye test \(\Rightarrow\) No aromatic 1\(^\circ\) Amine",
    r"The compound with N(CH3)2 and COCH3 on the ring passes the 2,4-DNP and iodoform tests."))

at(21)

q(17, ENV,
  p("The pH rain water, is approximately :"),
  opts("5.6", "6.5", "7.5", "7.0"),
  ["A"],
  p("pH of rain water is approximately 5.6."))

q(18, GOC,
  p("Which of the following compounds is not aromatic?"),
  opts(img(18, 21, (185, 285, 295, 385), "Pyrrole: five-membered ring with two double bonds and NH"),
       img(18, 21, (440, 285, 550, 365), "Cyclopentadienyl cation: five-membered ring with two double bonds and a positive charge on the fifth carbon"),
       img(18, 21, (700, 285, 800, 365), "Pyridine: six-membered ring with nitrogen"),
       img(18, 21, (928, 285, 1045, 365), "Cyclopentadienyl anion: five-membered ring with two double bonds and a negative charge on the fifth carbon")),
  ["B"],
  p(r"(1) pyrrole : 6\(\pi\) e\(^-\) aromatic",
    r"(2) pyridine : 6\(\pi\) e\(^-\) aromatic",
    r"(3) cyclopentadienyl cation : 4\(\pi\) e\(^-\) antiaromatic",
    r"(4) cyclopentadienyl anion : 6\(\pi\) e\(^-\) aromatic"),
  note="In the printed solution the structures are listed in the wrong order: (2) is shown as pyridine and (3) as the cation, but in the question (2) is the cation and (3) is pyridine. The answer (2) is consistent with the question; the solution text is transcribed as printed.")

q(19, "General Principles and Processes of Isolation of Elements",
  p("The correct statement regarding the given Ellingham diagram is :",
    img(19, 21, (190, 838, 575, 1155),
        "Ellingham diagram: delta G (kJ/mol) with marks at -300, -600, -1050 against temperature (degrees C) with vertical lines at 500, 800 and 2000. The line for 4Cu + O2 giving 2Cu2O is near the top, rising slightly; the line for 2Zn + O2 giving 2ZnO starts near -600 and rises; the line for 2C + O2 giving 2CO falls steeply across the diagram; the line for 4/3 Al + O2 giving 2/3 Al2O3 is lowest, near -1050, rising slightly")),
  opts(r"Coke cannot be used for the extraction of Cu from \(\mathrm{Cu_2O}\)",
       r"At 500\(^\circ\)C, coke can be used for the extraction of Zn from ZnO",
       r"At 1400\(^\circ\)C, Al can be used for the extraction of Zn from ZnO",
       r"At 800\(^\circ\)C Cu can be used for the extraction of Zn from ZnO"),
  ["C"],
  p(r"The element which present below in diagram can replace element from oxide which is present above in the diagram. So according to diagram Al can reduce ZnO.",
    r"\(\mathrm{3ZnO + 2Al \rightarrow 3Zn + Al_2O_3}\)"))

at(22)

q(20, "Hydrogen",
  p("The temporary hardness of water is due to :"),
  opts(r"\(\mathrm{Na_2SO_4}\)", r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{NaCl}\)", r"\(\mathrm{Ca(HCO_3)_2}\)"),
  ["D"],
  p(r"Temporary hardness of water is due to presence of \(\mathrm{Ca(HCO_3)_2}\)"))

q(21, "Hydrocarbons",
  p("The major product of the following reaction is :",
    img(21, 22, (180, 305, 560, 420),
        "Reaction scheme: gamma-butyrolactone (five-membered ring with C=O and ring oxygen) plus o-cresol (phenol with CH3 on the adjacent ring carbon), with AlCl3, heat")),
  opts(img(21, 22, (185, 420, 320, 585),
           "Tetralone: benzene ring fused to a six-membered ring with C=O; OH and CH3 on adjacent ring carbons, OH on the upper side, CH3 on the right, C=O at the lower right of the second ring"),
       img(21, 22, (440, 450, 655, 625),
           "Indanone-type: benzene ring fused to a five-membered ring with C=O on the left and a methyl branch at the lower right; OH and CH3 on the benzene ring"),
       img(21, 22, (700, 425, 915, 590),
           "Tetralone: benzene ring fused to a six-membered ring with C=O at the upper right; H3C and OH on adjacent ring carbons at the top"),
       img(21, 22, (930, 450, 1095, 630),
           "Indanone-type: benzene ring fused to a five-membered ring with C=O on the right and a methyl branch at the lower left; OH and CH3 on the benzene ring")),
  ["C"],
  p(img(21, 22, (180, 680, 800, 1075),
        "Reaction scheme: the lactone with AlCl3 and heat gives an acylium ion with O-AlCl3 anion; Friedel-Crafts reaction with o-cresol gives a 4-hydroxybutanoyl aryl ketone (HO-CH2CH2CH2-C(=O)-aryl with OH and CH3 on the ring); AlCl3 then closes the ring to give the tetralone with OH and CH3 on the benzene ring"),
    "As shown answer is 1 but NTA has given ans. 3 which is incorrect."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 1)",
  note="Decide between option 1 and option 3 against NTA's final key. Option 1 (C=O para to OH) follows from direct C-acylation of o-cresol para to OH, then ring closure para to CH3, as Career Point argues; option 3 (C=O ortho to OH) follows if the acylation goes ortho, as in a high-temperature Fries rearrangement. Both options are drawn consistently with o-cresol. Best answer: option 1 on directing effects, but NTA kept 3 (used here); check NTA's final key and pick.")

q(22, "Alcohols, Phenols and Ethers",
  p(r"The products formed in the reaction of cumene with \(\mathrm{O_2}\) followed by treatment with dil. HCl are :"),
  opts(img(22, 22, (185, 1170, 480, 1285), "Phenol and propan-2-ol"),
       img(22, 22, (700, 1170, 985, 1285), "Phenol and acetone"),
       img(22, 22, (185, 1290, 450, 1415), "Acetophenone and methanol (CH3-OH)"),
       img(22, 22, (700, 1305, 985, 1415), "Benzene and acetone")),
  ["B"],
  p(img(22, 23, (165, 155, 830, 595),
        "Reaction scheme: cumene with hv gives the cumyl radical; with O=O and hv gives cumene hydroperoxide; H+ gives the protonated hydroperoxide; loss of H2O with phenyl group migration gives an oxocarbenium ion; H2O and loss of H+ gives the hemiketal ether; hydrolysis gives acetone and phenol")))

at(23)

q(23, "The Solid State",
  p(r"At 100\(^\circ\)C, copper (Cu) has FCC unit cell structure with cell edge length of x \(\mathrm{\AA}\). What is the approximate density of Cu (in g cm\(^{-3}\)) at this temperature? [Atomic Mass of Cu = 63.55u]"),
  opts(r"\(\frac{422}{x^3}\)", r"\(\frac{205}{x^3}\)", r"\(\frac{211}{x^3}\)", r"\(\frac{105}{x^3}\)"),
  ["A"],
  p(r"\(d = \frac{Z \times M}{N_A \times a^3}\)",
    r"For fcc unit cell Z = 4",
    r"\(d = \frac{4 \times 63.55}{6.023 \times 10^{23} \times (x \times 10^{-8})^3}\)",
    r"\(\therefore\) \(d \cong \frac{422}{x^3}\)"))

q(24, "The d- and f-Block Elements",
  p("The transition element that has lowest enthalpy of atomization, is :"),
  opts("Zn", "Fe", "Cu", "V"),
  ["A"],
  p("Zn is not a transition element",
    "So transition element having lowest atomization energy out of Cu, V, Fe is Cu and therefore answer should be (3)",
    "but NTA has given Ans. 1 (Zn)",
    "but Zn is not transition element."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 3)",
  note="Enthalpies of atomization: Zn 126, Cu 339, Fe 416, V 515 kJ/mol. The intended answer is clearly Zn (NTA's key, option 1), but strictly Zn is not a transition element, which makes Cu (option 3) the answer, as Career Point argues. Decide whether to keep option 1 (NTA), or accept both 1 and 3.")

q(25, ENV,
  p("Which of the following conditions in drinking water causes methemoglobinemia?"),
  opts("> 50 ppm of nitrate", "> 50 ppm of chloride", "> 50 ppm of lead", "> 100 ppm of sulphate"),
  ["A"],
  p("Concentration of nitrate > 50 ppm in drinking water cause methemoglobinemia."))

at(24)

q(26, ALD,
  p("The major product formed in the following reaction is :",
    img(26, 24, (180, 135, 520, 240),
        "Reaction scheme: acetaldehyde (CH3-CHO) plus acetophenone (benzene ring with COCH3), with dil. NaOH")),
  opts(img(26, 24, (185, 255, 430, 365), "CH3-CH(OH)-CH2-C(=O)-phenyl"),
       img(26, 24, (700, 255, 960, 370), "Phenyl-C(=O)-CH2-C(OH)(CH3)-phenyl"),
       img(26, 24, (185, 370, 425, 480), "OHC-CH2-C(OH)(CH3)-phenyl"),
       img(26, 24, (700, 400, 910, 485), "CH3-CH(OH)-CH2-CHO")),
  ["A"],
  p(img(26, 24, (180, 540, 520, 658),
        "Reaction scheme: acetaldehyde (CH3-CHO) plus acetophenone (benzene ring with COCH3), with dil. NaOH"),
    "When one aldehyde and one ketone is present then in major product ketone attack on aldehyde",
    img(26, 24, (180, 695, 560, 1030),
        "Mechanism: acetophenone with dil. NaOH gives its enolate (benzene ring, C=O, CH2 with negative charge); this attacks the carbonyl carbon of acetaldehyde CH3-C(=O)-H to give CH3-CH(OH)-CH2-C(=O)-Ph, a beta-hydroxy carbonyl")))

q(27, "Practical Chemistry",
  p("The correct match between Item-I and Item-II is :",
    "Item-I : (A) Benzaldehyde, (B) Alumina, (C) Acetonitrile",
    "Item-II : (P) Mobile phase, (Q) Adsorbent, (R) Adsorbate"),
  opts(r"(A) \(\rightarrow\) (Q); (B) \(\rightarrow\) (P); (C) \(\rightarrow\) (R)",
       r"(A) \(\rightarrow\) (Q); (B) \(\rightarrow\) (R); (C) \(\rightarrow\) (P)",
       r"(A) \(\rightarrow\) (P); (B) \(\rightarrow\) (R); (C) \(\rightarrow\) (Q)",
       r"(A) \(\rightarrow\) (R); (B) \(\rightarrow\) (Q); (C) \(\rightarrow\) (P)"),
  ["D"],
  p("Benzaldehyde : Adsorbate", "Alumina : Adsorbent", "Acetonitrile : Mobile phase"))

at(25)

q(28, "The s-Block Elements",
  p(r"The metal that forms nitride by reacting directly with \(\mathrm{N_2}\) of air, is :"),
  opts("Li", "Cs", "K", "Rb"),
  ["A"],
  p(r"Only Li directly react with \(\mathrm{N_2}\)",
    r"\(\mathrm{6Li + N_2 \rightarrow 2Li_3N}\)"))

q(29, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is :",
    img(29, 25, (180, 270, 510, 405),
        "Reaction scheme: a benzene ring bearing a CONH2 group and, on the adjacent ring carbon, a CH2CH3 group; reagents (i) Br2/hv, (ii) KOH (dil)")),
  opts(img(29, 25, (185, 420, 375, 545),
           "Benzene ring fused to a ring containing O and NH, with a CH(CH3) group as printed"),
       img(29, 25, (465, 425, 620, 505), "Isoindoline: benzene ring fused to a five-membered ring containing NH and a CH2"),
       img(29, 25, (725, 425, 905, 510), "Benzene ring fused to a four-membered ring containing NH, with a CH3 on the carbon next to N"),
       img(29, 25, (960, 395, 1105, 505), "3,4-Dihydroisoquinolin-1-one: benzene ring fused to a six-membered ring with C=O, NH and CH2CH2")),
  ["A"],
  p(img(29, 25, (180, 569, 780, 975),
        "Reaction scheme: the amide undergoes benzylic bromination with Br2/hv to give the compound with CH(Br)CH3; KOH (dil.) removes N-H (acid-base reaction) to give the amide anion; intramolecular nucleophilic substitution gives the ring product, a benzene ring fused to a five-membered lactam C(=O)-NH-CH(CH3)")),
  key="Verified on review (printed key: option 1)",
  note="Benzylic bromination gives ArCH(Br)CH3, and the amide anion closes a five-membered ring onto that carbon, giving 3-methylisoindolin-1-one. Option 1 is the only option with a five-membered ring carrying the methyl group (its carbonyl is drawn as a ring O in the source); options 2, 3 and 4 lack the methyl, the carbonyl or the right ring size.")

q(30, "Biomolecules",
  p("The correct sequence of amino acids present in the tripetide given below is :",
    img(30, 25, (450, 1014, 830, 1150),
        "Skeletal structure of a tripeptide: H2N-CH(isopropyl)-C(=O)-NH-CH(CH2OH)-C(=O)-NH-CH(CH(OH)CH3)-COOH")),
  opts("Val - Ser - Thr", "Thr - Ser - Val", "Thr - Ser - Leu", "Leu - Ser - Thr"),
  ["A"],
  p(img(30, 25, (180, 1225, 670, 1405),
        "Structure of the tripeptide showing it is formed from valine (isopropyl side chain, free NH2 end), serine (CH2OH side chain) and threonine (CH(OH)CH3 side chain, free COOH end), with the peptide bonds circled"),
    "This is formed by Valine, Serine and Threonine."))

paper.save()
