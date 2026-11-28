"""30 Jan 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Chemical Bonding and Molecular Structure",
  p(r"For \(\mathrm{OF_2}\) molecule consider the following :",
    "A. Number of lone pairs on oxygen is 2.",
    "B. FOF angle is less than 104.5°.",
    "C. Oxidation state of O is –2.",
    "D. Molecule is bent V' shaped.",
    "E. Molecular geometry is linear.",
    "correct options are:"),
  opts("A, C, D only", "C, D, E only", "B, E, A only", "A, B, D only"),
  ["D"],
  p(r"\(\mathrm{OF_2}\) has a bent shape with the FOF angle 103° and two lone pairs on oxygen.",
    "Oxidation number of oxygen is +2."))

q(32, "Hydrogen",
  p("Lithium aluminium hydride can be prepared from the reaction of :"),
  opts(r"LiH and \(\mathrm{Al(OH)_3}\)", r"LiCl and \(\mathrm{Al_2H_6}\)", r"LiCl Al and \(\mathrm{H_2}\)", r"LiH and \(\mathrm{Al_2Cl_6}\)"),
  ["D"],
  p(r"\(\mathrm{8LiH + Al_2Cl_6 \longrightarrow 2LiAlH_4 + 6LiCl}\)"))

q(33, "Practical Chemistry",
  p("Which of the following compounds would give the following set of qualitative analysis?",
    "(i)) Fehlings Test : Positive",
    "(ii) Na fusion extract upon treatment with sodium nitroprusside gives a blood red colour but not prussian blue."),
  opts(img(33, 2, (200, 925, 325, 995), "oxazole ring (N and O) carrying a CHO group"),
       img(33, 2, (420, 925, 590, 995), "thiazole ring (N and S) carrying a CH2CH2CHO side chain"),
       img(33, 2, (635, 925, 745, 995), "thiazole ring (N and S) carrying a CHO group"),
       img(33, 2, (849, 925, 985, 995), "imidazole ring (two N) carrying a CHO group")),
  ["B"],
  p("Fehling test given by aldehyde but not aromatic aldehyde and if N and S attached with carbon atom give blood red with sodium nitroprusside gives a blood red colour but not prussian blue."),
  note="The printed solution says 'blood ted colour' for 'blood red colour'; corrected.")

q(34, "Practical Chemistry",
  p(r"During the qualitative analysis of \(\mathrm{SO_3^{2-}}\) using dilute \(\mathrm{H_2SO_4}\), \(\mathrm{SO_2}\) gas is evolved which turns \(\mathrm{K_2Cr_2O_7}\) solution (acidified with dilue \(\mathrm{H_2SO_4}\)) :"),
  opts("red", "blue", "green", "black"),
  ["C"],
  p(r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \longrightarrow 2Cr^{3+} + 7H_2O}\)",
    "(Orange Red) → (Green)"))

at(3)

q(35, "Organic Chemistry: Some Basic Principles and Techniques",
  p("What is the correct order of acidity of the protons marked A–D in the given compounds?",
    img(35, 3, (500, 155, 720, 320), "a benzene ring with two meta substituents: CH(H_D)-CO2H_C and CH(H_B)-C triple bond C-H_A")),
  opts(r"\(\mathrm{H_C > H_D > H_A > H_B}\)", r"\(\mathrm{H_C > H_D > H_B > H_A}\)",
       r"\(\mathrm{H_C > H_A > H_D > H_B}\)", r"\(\mathrm{H_D > H_C > H_B > H_A}\)"),
  ["A"],
  p(r"(–COOH) carboxylic acid is more acidic than alcohol or terminal alkyne. \(K_a = \mathrm{H_C > H_D > H_A > H_B}\)."))

q(36, "Environmental Chemistry",
  p(r"Formation of photochemical smog involves the following reaction in which A, B and C are respectively.",
    r"(i) \(\mathrm{NO_2 \xrightarrow{h\nu} A + B}\)",
    r"(ii) \(\mathrm{B + O_2 \longrightarrow C}\)",
    r"(iii) \(\mathrm{A + C \longrightarrow NO_2 + O_2}\)",
    "Choose the correct answer from the options given below :"),
  opts(r"N, \(\mathrm{O_2}\) &amp; \(\mathrm{O_3}\)", r"NO, O &amp; \(\mathrm{O_3}\)", r"O, \(\mathrm{NO_2}\) &amp; NO", r"O, NO &amp; \(\mathrm{NO_3^-}\)"),
  ["B"],
  p(r"(i) \(\mathrm{NO_2 \xrightarrow{h\nu} NO^{\bullet} + O^{\bullet}}\) (A = NO, B = O)",
    r"(ii) \(\mathrm{O^{\bullet} + O_2 \longrightarrow O_3}\) (C = \(\mathrm{O_3}\))",
    r"(iii) \(\mathrm{NO^{\bullet} + O_3 \longrightarrow NO_2 + O_2}\)"))

q(37, "Chemistry in Everyday Life",
  p("Amongst the following compounds, which one is an antacid ?"),
  opts("Ranitidine", "Brompheniramine", "Terfenadine", "Meprobamate"),
  ["A"],
  p("Ranitidine is an antacid. It is an antihistamine and decreases the reaction of gastric juice in stomach."))

q(38, "Polymers",
  p("Caprolactam when heated at high temperature in presence of water, gives"),
  opts("Dacron", "Nylon 6", "Teflon", "Nylon-6,6"),
  ["B"],
  p(img(38, 3, (170, 1215, 520, 1330), "caprolactam (a seven-membered cyclic amide) on heating gives the polymer -[NH-(CH2)5-C(=O)]n- , Nylon-6"),
    "Caprolactam → Nylon-6"),
  note="The source prints Resonance's own key as (3) but NTA's as (2); its own working gives Nylon-6, which is option (2), so (3) is a misprint and (2) is used.")

at(4)

q(39, "Coordination Compounds",
  p("Which of the following is correct order of ligand field strength?"),
  opts(r"\(\mathrm{S^{2-} \lt NH_3 \lt en \lt CO \lt C_2O_4^{2-}}\)", r"\(\mathrm{NH_3 \lt en \lt CO \lt S^{2-} \lt C_2O_4^{2-}}\)",
       r"\(\mathrm{CO \lt en \lt NH_3 \lt C_2O_4^{2-} \lt S^{2-}}\)", r"\(\mathrm{S^{2-} \lt C_2O_4^{2-} \lt NH_3 \lt en \lt CO}\)"),
  ["D"],
  p("From spectro chemical series the increasing order of field strength of ligands is :",
    r"\(\mathrm{I^- \lt Br^- \lt SCN^- \lt Cl^- \lt S^{2-} \lt F^- \lt OH^- \lt C_2O_4^{2-} \lt H_2O}\)",
    r"\(\mathrm{NCS^- \lt edta^{4-} \lt NH_3 \lt en \lt CN^- \lt CO}\)."))

q(40, "Practical Chemistry",
  p("In the wet tests for identification of various cations by precipitation, which transition element cation doesn't belong to group IV in qualitative inorganic analysis ?"),
  opts(r"\(\mathrm{Zn^{2+}}\)", r"\(\mathrm{Fe^{3+}}\)", r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Co^{2+}}\)"),
  ["B"],
  p(r"Group IV cations are: \(\mathrm{Zn^{2+}}\), \(\mathrm{Mn^{2+}}\), \(\mathrm{Co^{2+}}\) and \(\mathrm{Ni^{2+}}\), \(\mathrm{Fe^{3+}}\) belongs to group III."))

q(41, "Hydrocarbons",
  p("The major products 'A' and 'B' respectively, are",
    img(41, 4, (230, 640, 600, 720), "2-methylpropene (isobutylene): with cold H2SO4 it gives A, with H2SO4 at 80 degrees C it gives B")),
  opts(img(41, 4, (170, 725, 530, 825), "option 1: (CH3)2C=CH-C(CH3)3 and (CH3)3C-OSO3H"),
       img(41, 4, (170, 830, 510, 925), "option 2: (CH3)3C-OSO3H and (CH3)2C=CH-C(CH3)3"),
       img(41, 4, (170, 930, 595, 1025), "option 3: (CH3)2CH-CH2CH2-CH(CH3)2 and (CH3)3C-OSO3H"),
       img(41, 4, (170, 1035, 590, 1130), "option 4: (CH3)3C-OSO3H and (CH3)2CH-CH2CH2-CH(CH3)2")),
  ["B"],
  p(img(41, 4, (170, 1210, 610, 1385), "with cold H2SO4, isobutylene gives tert-butyl hydrogen sulphate (tert-butyl-SO3H); at 80 degrees C, H+ gives the tert-butyl carbocation, which attacks a second isobutylene molecule to give the dimer (CH3)3C-CH=C(CH3)2")))

at(5)

q(42, "Chemical Bonding and Molecular Structure",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I (Molecules/ions)</strong>",
    r"(A) \(\mathrm{IF_7}\)", r"(B) \(\mathrm{ICl_4^-}\)", r"(C) \(\mathrm{XeF_6}\)", r"(D) \(\mathrm{XeF_2}\)",
    r"<strong>List-II (No. of lone pairs of \(e^-\) on central atom)</strong>",
    "(I) Three", "(II) One", "(III) Two", "(IV) Zero",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A – IV ; B – I ; C – II ; D – III", "A – II ; B – I ; C – IV ; D – III",
       "A – II ; B – III ; C – IV ; D – I", "A – IV ; B – III ; C – II ; D – I"),
  ["D"],
  p(img(42, 5, (160, 550, 960, 770), "structures: IF7 pentagonal bipyramidal with no lone pair; ICl4- square planar with two lone pairs; XeF6 with one lone pair; XeF2 linear with three lone pairs")))

q(43, "Biomolecules",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> Ketoses give Seliwanoff's test faster than Aldoses.",
    r"<strong>Reason (R) :</strong> Ketoses undergo \(\beta\)-elimination followed by formation of furfural.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("<strong>Both (A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is <strong>not</strong> the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>"),
  ["C"],
  p("<strong>Statement-1:</strong> Ketose-(example Fructose) gives fiery red solution at faster rate than aldose",
    "<strong>Statement-2:</strong> Ketose on dehydration with acid (HCl) give furfural which on further heating with resorcinol give red colour in Seliwanoff's test."))

at(6)

q(44, "Amines",
  p("Benzyl isocyanide can be obtained by :",
    img(44, 6, (170, 150, 900, 338), "(1) benzyl bromide with AgCN; (2) benzylamine (C6H5CH2NH2) with CHCl3 / aq. KOH, heat; (3) C6H5CH2-NHCH3 with CHCl3 / aq. KOH; (4) benzyl tosylate (C6H5CH2OTs) with KCN"),
    "Choose the correct answer from the options given below:"),
  opts("Only B", "B and C", "A and B", "A and D"),
  ["C"],
  p(img(44, 6, (170, 460, 700, 670), "(A) benzyl bromide with AgCN gives benzyl isocyanide, C6H5CH2-NC (SN2 mechanism); (B) benzylamine with CHCl3 / KOH gives C6H5CH2-NC (isocyanide test)")),
  note="The four reactions are labelled (1)-(4) in the figure but are referred to as A-D in the options and the solution; (1)-(4) correspond to A-D.")

q(45, "General Principles and Processes of Isolation of Elements",
  p("In the extraction of copper, its sulphide ore is heated in a reverberatory furnace after mixing with silica to:"),
  opts(r"remove FeO as \(\mathrm{FeSiO_3}\)", r"separate CuO as \(\mathrm{CuSiO_3}\)",
       r"decrease the temperature needed for roasting of \(\mathrm{Cu_2S}\)", r"remove calcium as \(\mathrm{CaSiO_3}\)"),
  ["A"],
  p("The ore is heated in a reverberatory furnace after mixing with silica. In the furnace, iron oxide 'slags off as iron silicate",
    r"\(\mathrm{FeO + SiO_2 \longrightarrow FeSiO_3}\) (slag)"))

q(46, "The s-Block Elements",
  p("The alkaline earth metal sulphate(s) which are readily soluble in water is/are :",
    r"A. \(\mathrm{BeSO_4}\)", r"B. \(\mathrm{MgSO_4}\)", r"C. \(\mathrm{CaSO_4}\)", r"D. \(\mathrm{SrSO_4}\)", r"E. \(\mathrm{BaSO_4}\)",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A and B", "A only", "B only", "B and C"),
  ["A"],
  p(r"\(\mathrm{BeSO_4}\) and \(\mathrm{MgSO_4}\) are readily soluble in water. The greater hydration enthalpies of \(\mathrm{Be^{2+}}\) and \(\mathrm{Mg^{2+}}\) ions overcome the lattice enthalpy factor and hence sulphates of \(\mathrm{Be^{2+}}\) &amp; \(\mathrm{Mg^{2+}}\) are soluble in water."))

at(7)

q(47, "Haloalkanes and Haloarenes",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    img(47, 7, (180, 155, 865, 570), "table: List-I (A) chlorobenzene + CH3Cl with Na gives toluene; (B) chlorobenzene + 2Na gives biphenyl; (C) benzenediazonium chloride with Cu2Cl2 gives chlorobenzene + N2; (D) C2H5Cl + NaI gives C2H5I + NaCl. List-II (I) Fitting reaction, (II) Wurtz Fitting reaction, (III) Finkelstein reaction, (IV) Sandmeyer reaction"),
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(III), (B)-(II), (C)-(IV), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)"),
  ["B"],
  p(r"Alkylhalide \(\xrightarrow[\text{ether}]{\mathrm{Na}}\) alkane → Wurtz reaction",
    r"Arylhalide \(\xrightarrow[\text{ether}]{\mathrm{Na}}\) Aromatic hydrocarbon → Fitting reaction",
    r"Alkylhalide + Arylhalide \(\xrightarrow[\text{ether}]{\mathrm{Na}}\) alkane → Wurtz Fitting reaction",
    r"\(\mathrm{PhN_2Cl \xrightarrow{Cu_2Cl_2}}\) → Sandmeyer reaction"))

q(48, "Surface Chemistry",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A) :</strong> In expensive scientific instruments, silica gel is kept in watch-glasses or in semipermeable membrane bags.",
    "<strong>Reason (R) :</strong> Silica gel adsorbs moisture from air via adsorption, thus protects the instrument from water corrosion (rusting) and/or prevents malfunctioning.",
    "In the Light of the above statements, choose the correct answer from the options given below :"),
  opts("<strong>Both (A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>Both (A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false"),
  ["A"],
  p("Silica gel adsorbs moisture from air via adsorption, thus protects the instrument from water corrosion (rusting) and/or prevents malfunctioning."))

at(8)

q(49, "Coordination Compounds",
  p("To inhibit the growth of tumours, identify the compounds used from the following:",
    "A. EDTA", "B. Coordination Compounds of Pt", "C. D - Penicillanine", "D. Cis - Platin",
    "Choose the correct answer from the option given below:"),
  opts("A and C Only", "B and D Only", "A and B Only", "C and D Only"),
  ["B"],
  p(r"Cis platin, \(\mathrm{[Pt(NH_3)_2Cl_2]}\) (the two \(\mathrm{NH_3}\) and the two Cl on the same side of Pt in a square plane), is used to inhibit the growth of tumors."))

q(50, "Classification of Elements and Periodicity in Properties",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I (Atomic Number)</strong>", "(A) 37", "(B) 78", "(C) 52", "(D) 65",
    "<strong>List-II (Block of periodic table)</strong>", "(I) p-block", "(II) d-block", "(III) f-block", "(IV) s-block"),
  opts("A – IV ; B – II ; C – I ; D – III", "A – IV ; B – III ; C – II ; D – I",
       "A – I ; B – III ; C – IV ; D – II", "A – II ; B – IV ; C – I ; D – III"),
  ["A"],
  p(r"(A) Z = 37 (Rb): \(\mathrm{[_{36}Kr]\,5s^1}\), s-block",
    r"(B) Z = 78 (Pt): \(\mathrm{[_{54}Xe]\,4f^{14}\,5d^9\,6s^1}\), d-block",
    r"(C) Z = 52 (Te): \(\mathrm{[_{36}Kr]\,4d^{10}\,5s^2\,5p^4}\), p-block",
    r"(D) Z = 65 (Tb): \(\mathrm{[Xe]\,4f^9\,6s^2}\), f-block"),
  note="The printed working gives K for Z = 37 (it is Rb), Pt as 6s2 6d8 and Te as 4f10; corrected to the actual configurations. The block assignments and the answer are unchanged.")

q(51, "Alcohols, Phenols and Ethers",
  p(r"A trisubstituted compound 'A' \(\mathrm{C_{10}H_{12}O_2}\) gives neutral \(\mathrm{FeCl_3}\) test positive. Treatment of compound 'A' with NaOH and \(\mathrm{CH_3Br}\) gives \(\mathrm{C_{11}H_{14}O_2}\), with hydroiodic acid gives methyl iodide and with hot conc. NaOH gives a compound B, \(\mathrm{C_{10}H_{12}O_2}\). Compound 'A' also decolorises alkaline \(\mathrm{KMnO_4}\).",
    r"The number of \(\pi\) bond/s present in the compound 'A' is ______ ."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{C_{10}H_{12}O_2}\), DU = 5 (1-phenyl ring present with unsaturation in side alkyl chain)",
    r"Given information: neutral \(\mathrm{FeCl_3}\) test positive → Phenol present",
    r"Compound 'A' also decolorises alkaline \(\mathrm{KMnO_4}\) → unsaturation in side alkyl chain",
    r"Number of \(\pi\)-bond/s present in the compound 'A' is 4."))

at(9)

q(52, "Thermodynamics",
  p(r"When 2 litre of ideal gas expands isothermally into vacuum to a total volume of 6 litre, the change in internal energy is ______ J. (Nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\Delta U = \frac{F}{2} nR\Delta T\) (where F = degree of freedom)",
    r"as process is isothermal so \(\Delta T = 0\)",
    r"so \(\Delta U = 0\)"))

q(53, "Solutions",
  p(r"A solution containing 2 g of a non-volatile solute in 20 g of water boils at 373.52 K. The molecular mass of the solute is ______ g mol<sup>–1</sup>. (Nearest integer)",
    r"Given, water boils at 373 K, \(K_b\) for water = 0.52 K kg mol<sup>–1</sup>"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\Delta T_b = K_b m\)",
    r"\((373.52 - 373) = 0.52 \times \left(\frac{2 \times 1000}{M \times 20}\right)\)",
    r"\(M = \frac{2 \times 1000}{20} = 100\) g/mol",
    "Molecular mass of solute = 100 gm/mol."))

q(54, "Electrochemistry",
  p("Consider the cell",
    r"\(\mathrm{Pt(s)|H_2\,(g,\,1\,atm)|H^+\,(aq,\,1\,M)||\,Fe^{3+}(aq),\,Fe^{2+}(aq)|Pt(s)}\)",
    r"When the potential of the cell is 0.712 V at 298 K, the ratio \(\mathrm{[Fe^{2+}]/[Fe^{3+}]}\) is ______ . (Nearest integer)",
    r"Given: \(\mathrm{Fe^{3+} + e^- \rightleftharpoons Fe^{2+}}\), \(E^0_{\mathrm{Fe^{3+},Fe^{2+}|Pt}} = 0.771\)",
    r"\(\frac{2.303RT}{F} = 0.06\,\mathrm{V}\)"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{Pt(s)|H_2\,(g,\,1\,atm)|H^+\,(aq,\,1\,M)||\,Fe^{3+}(aq),\,Fe^{2+}(aq)|Pt(s)}\)",
    r"At anode: \(\mathrm{H_2 \longrightarrow 2H^+ + 2e^-}\)",
    r"At cathode: \(\mathrm{(Fe^{3+}(aq) + e^- \longrightarrow Fe^{2+}(aq)) \times 2}\)",
    r"overall cell reaction : \(\mathrm{H_2(g) + 2Fe^{3+} \longrightarrow 2H^+(aq) + 2Fe^{2+}(aq)}\)",
    r"\(E^\circ_{cell} = E^\circ_{cathode} - E^\circ_{anode} = 0.771 - 0 = 0.771\) V",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.06}{n}\log\frac{[\mathrm{Fe^{2+}}]^2[\mathrm{H^+}]^2}{P_{\mathrm{H_2}} \cdot [\mathrm{Fe^{3+}}]^2}\)",
    r"\(0.712 = 0.771 - \frac{0.06}{2}\log\frac{[\mathrm{Fe^{2+}}]^2}{[\mathrm{Fe^{3+}}]^2}\)",
    r"\(\log\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]} = \frac{0.771 - 0.712}{0.06} = 1\)",
    r"\(\therefore \frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]} = 10\)"))

at(10)

q(55, "Structure of Atom",
  p(r"The energy of one mole of photons of radiation of frequency \(2 \times 10^{12}\) Hz in J mol<sup>–1</sup> is ______. (Nearest integer)",
    r"[Given: \(h = 6.626 \times 10^{-34}\) Js", r"\(N_A = 6.022 \times 10^{23}\) mol<sup>–1</sup>]"),
  [], {"value": 798, "tolerance": 0},
  p(r"\(E = nh\nu\)",
    r"For one mole photons (E) = \(6.022 \times 10^{23} \times 6.626 \times 10^{-34} \times 2 \times 10^{12}\) = 798.03 J"))

q(56, "Equilibrium",
  p(r"600 mL of 0.01 M HCl is mixed with 400 mL of 0.01 M \(\mathrm{H_2SO_4}\). The pH of the mixture is ______ \(\times 10^{-2}\). (Nearest integer)",
    r"[Given", r"\(\log 2 = 0.30\)", r"\(\log 3 = 0.48\)", r"\(\log 5 = 0.69\)", r"\(\log 7 = 0.84\)", r"\(\log 11 = 1.04\)"),
  [], {"value": 186, "tolerance": 0},
  p(r"HCl → \(\mathrm{H^+ + Cl^-}\): milli moles of HCl = 0.01 × 600 = 6",
    r"\(\mathrm{H_2SO_4 \longrightarrow 2H^+ + SO_4^{2-}}\): milli moles = 0.01 × 400 = 4, so \(\mathrm{H^+}\) = 2 × 4 = 8",
    r"\([\mathrm{H^+}] = \frac{8 + 6}{1000} = 14 \times 10^{-3}\)",
    r"pH = −log(14 × 10<sup>−3</sup>) = 3 − log 14 = 3 − log(2 × 7) = 3 − log 2 − log 7 = 3 − 0.30 − 0.84",
    r"= 1.86 = 186 × 10<sup>−2</sup>"),
  note="The printed question says '0.0 1M HCl'; read as 0.01 M, as the working uses.")

at(11)

q(57, "Some Basic Concepts of Chemistry",
  p(r"Some amount of dichloromethane (\(\mathrm{CH_2Cl_2}\)) is added to 671.141 mL of chloroform (\(\mathrm{CHCl_3}\)) to prepare \(2.6 \times 10^{-3}\) M solution of \(\mathrm{CH_2Cl_2}\) (DCM). The concentration of DCM is ______ ppm (by mass).",
    r"Given : atomic mass : C = 12, H = 1, Cl = 35.5 density of \(\mathrm{CHCl_3}\) = 1.49 g cm<sup>–3</sup>"),
  [], {"value": 221, "tolerance": 0},
  p(r"Molarity = \(\frac{W \times 1000}{M_W \times V}\)",
    r"\(2.6 \times 10^{-3} = \frac{W \times 1000}{85 \times 671.141}\)",
    r"\(W = \frac{2.6 \times 10^{-3} \times 85 \times 671.141}{1000} = 0.148\) g",
    r"Conc. of DCM (in ppm) = \(\frac{0.148}{1.49 \times 671.141} \times 10^6\) = 148 ppm"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 148)",
  note="The source prints NTA's answer as 221 and Resonance's own answer as 148; its working gives 148 ppm. NTA's 221 is used here; check which is right.")

q(58, "Chemical Kinetics",
  p(r"If compound A reacts with B following first order kinetics with rate constant \(2.011 \times 10^{-3}\) s<sup>–1</sup>. The time taken by A (in seconds) to reduce from 7 g to 2 g will be ______. (Nearest Integer)",
    r"[log 5 = 0.698, log 7 = 0.845, log 2 = 0.301]"),
  [], {"value": 623, "tolerance": 0},
  p(r"\(K = \frac{1}{t}\ln\left(\frac{a}{a-x}\right)\)",
    r"\(K = \frac{1}{t}\ln\left(\frac{w_0}{w_t}\right)\)",
    r"\(t = \frac{1}{K}\ln\left(\frac{7}{2}\right)\)",
    r"\(t = \frac{2.303}{K}[\log 7 - \log 2] = \frac{2.303}{K}[0.845 - 0.301]\)",
    r"\(= \frac{2.303}{2.011 \times 10^{-3}} \times 0.544 = 622.989\) sec"))

q(59, "Redox Reactions",
  p("The number of electrons involved in the reduction of permanganate to manganese dioxide in acidic medium is ______ ."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{\overset{+7}{Mn}O_4^- + 4H^+ + 3e^- \longrightarrow \overset{+4}{Mn}O_2 + 2H_2O}\)",
    "Number of electrons involved in this reaction is 3."))

at(12)

q(60, "Some Basic Concepts of Chemistry",
  p(r"A 300 mL bottle of soft drink has 0.2 M \(\mathrm{CO_2}\) dissolved in it. Assuming \(\mathrm{CO_2}\) behaves as an ideal gas, the volume of the dissolved \(\mathrm{CO_2}\) at STP is ______ mL. (Nearest integer)",
    r"Given : At STP, molar volume of an ideal gas is 22.7 L mol<sup>–1</sup>"),
  [], {"value": 1362, "tolerance": 0},
  p(r"Number of mole of \(\mathrm{CO_2}\) = M × V × 10<sup>−3</sup> = 0.2 × 300 × 10<sup>−3</sup> = 0.06 mole",
    r"Volume of \(\mathrm{CO_2}\) (at STP) = 0.06 × 22.7 = 1.362 L = 1362 mL"))

paper.save()
