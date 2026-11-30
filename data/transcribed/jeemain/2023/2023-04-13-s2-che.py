"""13 Apr 2023 Shift 2, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-13-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Environmental Chemistry",
  p("Which of the following are the green house gases?",
    "A. Water vapour", "B. Ozone", r"C. \(\mathrm{I_2}\)", "D. Molecular hydrogen",
    "Choose the most appropriate answer from the options given below"),
  opts("A and B only", "A and D only", "B and C only", "C and D only"),
  ["A"],
  p("Based on fact."))

q(62, "Hydrogen",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Isotopes of hydrogen have almost same chemical properties, but difference in their rates of reaction.",
    "<strong>Reason R:</strong> Isotopes of hydrogen have different enthalpy of bond dissociation.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both A and R are correct and R is the correct explanation of A", "A is not correct but R is correct",
       "A is correct but R is not correct", "Both A and R are correct but R is NOT the correct explanation of A"),
  ["A"],
  p("Due to difference in bond enthalpy the rate of reaction of isotopes of hydrogen is different."))

q(63, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> \(\mathrm{SO_2}\) and \(\mathrm{H_2O}\) both possess V-shaped structure.",
    r"<strong>Statement II:</strong> The bond angle of \(\mathrm{SO_2}\) is less than that of \(\mathrm{H_2O}\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are correct",
       "Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect"),
  ["C"],
  p(r"\(\mathrm{SO_2}\): bond angle 119°, hybridisation \(sp^2\), number of lone pair = 1",
    r"\(\mathrm{H_2O}\): bond angle 104°30', hybridisation \(sp^3\), number of lone pair = 2"))

q(64, "Alcohols, Phenols and Ethers",
  p("The major product for the following reaction is:",
    img(64, 2, (165, 1182, 440, 1240), "acrylonitrile, CH2=CH-CN, reacting with HO-CH2-CH2-CH2-SH (3-mercaptopropan-1-ol)")),
  opts(img(64, 2, (205, 1238, 445, 1300), "HS-CH2-CH2-CH2-O-CH2-CH2-CN, an ether linking the HS-propyl chain to the cyanoethyl group"),
       img(64, 2, (632, 1238, 880, 1300), "HO-CH2-CH2-CH2-S-CH2-CH2-CN, a thioether linking the hydroxypropyl chain to the cyanoethyl group"),
       img(64, 2, (199, 1316, 365, 1398), "CH2=CH-C(=NH)-O-CH2-CH2-CH2-SH style imidate: a vinyl group on a C=NH carbon bonded to an oxygen that carries a chain ending in S"),
       img(64, 2, (631, 1316, 810, 1398), "CH2=CH-C(=NH)-S-CH2-CH2-CH2-OH style thioimidate: a vinyl group on a C=NH carbon bonded to a sulphur that carries a chain ending in OH")),
  ["B"],
  p(img(64, 3, (165, 148, 790, 412), "mechanism: the sulphur of HO-(CH2)3-SH attacks the CH2= carbon of acrylonitrile, the C=C and C≡N electrons shift, then loss of H+ from sulphur gives HO-(CH2)3-S-CH2-CH2-CN")))

q(65, "Polymers",
  p("Match List I with List II",
    "<strong>List I</strong>", "A. Weak intermolecular forces of attraction", "B. Hydrogen bonding", "C. Heavily branched polymer",
    "<strong>List II</strong>", r"I. Hexamethylenediamine + adipic acid", r"II. \(\mathrm{AlEt_3 + TiCl_4}\)", "III. 2-chloro-1,3-butadiene",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-IV, B-I, C-III, D-II", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III"),
  ["A"],
  p("(i) Formation of high density polythene uses Ziegler-Natta catalyst.",
    "(ii) Phenol formaldehyde resin is highly branched.",
    "(iii) Nylon-6,6 is formed by Hexamethylenediamine and adipic acid and it has inter molecular H-bonding due to amide group."),
  status='NEEDS_REVIEW',
  note="The source's lists are incomplete: List I has only A-C and List II only I-III, while the options use a fourth pair (D and IV); the printed working mentions high density polythene (Ziegler-Natta) and phenol-formaldehyde resin, probably the missing items. Copy the full lists from the NTA paper and check the answer. From the printed items, A (weak forces) - III (neoprene) and B (H-bonding) - I (nylon-6,6) fit only option 1, NTA's key.")

at(3)

q(66, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements related to Ellingham diagram:",
    "<strong>Statement I:</strong> Ellingham diagrams can be constructed for formation of oxides, sulfides and halides of metals.",
    r"<strong>Statement II:</strong> It consists of plots of \(\Delta H\) vs T for formation of oxides of elements.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are correct",
       "Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect"),
  ["D"],
  p(r"S\(_1\): Ellingham diagrams can be constructed for formation of oxides of metals.",
    r"S\(_2\): It consists of plots of \(\Delta G\) vs T for formation of oxides of elements."))

q(67, "The s-Block Elements",
  p(r"Better method for preparation of \(\mathrm{BeF_2}\) among the following is"),
  opts(r"\(\mathrm{BeH_2 + F_2 \xrightarrow{\Delta} BeF_2}\)", r"\(\mathrm{(NH_4)_2BeF_4 \xrightarrow{\Delta} BeF_2}\)",
       r"\(\mathrm{BeO + C + F_2 \xrightarrow{\Delta} BeF_2}\)", r"\(\mathrm{Be + F_2 \xrightarrow{\Delta} BeF_2}\)"),
  ["B"],
  p(r"Thermal decomposition of \(\mathrm{(NH_4)_2BeF_4}\) is the best route for the preparation of \(\mathrm{BeF_2}\)",
    r"\(\mathrm{(NH_4)_2BeF_4 \longrightarrow 2NH_4F + BeF_2}\)"))

at(4)

q(68, "Alcohols, Phenols and Ethers",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Order of acidic nature of the following compounds is A &gt; B &gt; C.",
    img(68, 4, (180, 183, 545, 325), "three cyclohexanols. A: OH on carbon 1 and Cl on the adjacent carbon 2. B: OH on carbon 1 and F on the opposite carbon 4. C: OH on carbon 1 and CH3 on carbon 3"),
    "<strong>Reason R:</strong> Fluoro is a stronger electron withdrawing group than Chloro group.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both A and R are correct and R is the correct explanation of A", "A is not correct but R is correct",
       "A is correct but R is not correct", "Both A and R are correct but R is NOT the correct explanation of A"),
  ["C"],
  p(r"Chlorine at \(\alpha\) carbon is more electron withdrawing \(-I\) than F at \(\alpha\) carbon, where \(\mathrm{CH_3}\) is \(+I\) group."))

q(69, "Biomolecules",
  p("The naturally occurring amino acid that contains only one basic functional group in its chemical structure is"),
  opts("Arginine", "Histidine", "Lysine", "Asparagine"),
  ["D"],
  p("Lysine, Arginine and Histidine are basic amino acids with one extra basic functional group, whereas Asparagine has additional-amide group, which is not classified as basic functional group."))

q(70, "Coordination Compounds",
  p("Which of the following complexes will exhibit maximum attraction to an applied magnetic field?"),
  opts(r"\(\mathrm{[Zn(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Co(en)_3]^{3+}}\)", r"\(\mathrm{[Co(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\)"),
  ["C"],
  p("Complex: electronic configuration: number of unpaired electrons",
    r"\(\mathrm{[Co(en)_3]^{3+}}\): \(\mathrm{Co^{3+}}\): 3d\(^6\) \(\Rightarrow t_{2g}^{2,2,2}, e_g^{0,0}\): 0",
    r"\(\mathrm{[Co(H_2O)_6]^{2+}}\): \(\mathrm{Co^{2+}}\): 3d\(^7\) \(\Rightarrow t_{2g}^{2,2,1}, e_g^{1,1}\): 3",
    r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\): \(\mathrm{Ni^{2+}}\): 3d\(^8\) \(\Rightarrow t_{2g}^{2,2,2}, e_g^{1,1}\): 2",
    r"\(\mathrm{[Zn(H_2O)_6]^{2+}}\): \(\mathrm{Zn^{2+}}\): 3d\(^{10}\) \(\Rightarrow t_{2g}^{2,2,2}, e_g^{2,2}\): 0",
    "Greater the number of unpaired electrons greater is the interaction in magnetic field."))

at(5)

q(71, "Thermodynamics",
  p("Identify the correct order of standard enthalpy of formation of sodium halides."),
  opts(r"\(\mathrm{NaI \lt NaBr \lt NaCl \lt NaF}\)", r"\(\mathrm{NaI \lt NaBr \lt NaF \lt NaCl}\)",
       r"\(\mathrm{NaF \lt NaCl \lt NaBr \lt NaI}\)", r"\(\mathrm{NaCl \lt NaF \lt NaBr \lt NaI}\)"),
  ["A"],
  p(r"Compound: \(\Delta H_f\) (kJ/mol)", "NaF: −569", "NaCl: −400", "NaBr: −360", "NaI: −288"))

q(72, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> Tropolone is an aromatic compound and has 8 \(\pi\) electrons.",
    r"<strong>Statement II:</strong> \(\pi\) electrons of \(\mathrm{{>}C{=}O}\) group in tropolone is involved in aromaticity."),
  opts("Both statement I and statement II are false", "Statement I is false but statement II is true",
       "Statement I is true but statement II is false", "Both statement I and statement II are true"),
  ["C"],
  p(img(72, 5, (170, 636, 500, 800), "tropolone drawn as a seven-membered ring with C=O and an adjacent OH: the neutral form, 8 pi electrons, non-aromatic; an arrow leads to the dipolar form with O minus and a positive ring, 6 pi electrons, aromatic")))

q(73, "Amines",
  p("Compound A from the following reaction sequence is:",
    img(73, 5, (170, 858, 680, 975), "A reacts with Br2/CS2 at 0-5 degrees C to give B; B with NaNO2/HCl gives A; A with H3PO2 on heating gives 1,3,5-tribromobenzene")),
  opts("Salicylic acid", "Benzoic acid", "Phenol", "Aniline"),
  ["D"],
  p(img(73, 5, (165, 1105, 1090, 1255), "aniline with Br2/CS2 gives 2,4,6-tribromoaniline; with NaNO2/HCl gives 2,4,6-tribromobenzenediazonium chloride; with H3PO2 gives 1,3,5-tribromobenzene")))

at(6)

q(74, "Haloalkanes and Haloarenes",
  p("Match List-I with List-II",
    "1-Bromopropane is reacted with reagents in List I to give product in List II",
    "<strong>List-I (Reagent)</strong>", "A. KOH (alc)", "B. KCN(alc)", r"C. \(\mathrm{AgNO_2}\)", r"D. \(\mathrm{H_3CCOOAg}\)",
    "<strong>List-II (Product)</strong>", "I. Nitrile", "II. Ester", "III. Alkene", "IV. Nitroalkane",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-I, C-IV, D-II", "A-I, B-III, C-IV, D-II"),
  ["C"],
  p(r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow[\Delta]{Alc.\ KOH} CH_3CH{=}CH_2}\)",
    r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow{KCN} CH_3CH_2CH_2C{\equiv}N}\)",
    r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow{Ag{-}O{-}\ddot N{=}O} CH_3CH_2CH_2NO_2}\)",
    r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow{CH_3COOAg} CH_3COO{-}CH_2CH_2CH_3}\)"))

q(75, "Coordination Compounds",
  p(r"The total number of stereoisomers for the complex \(\mathrm{[Cr(ox)_2ClBr]^{3-}}\) (where ox = oxalate) is:"),
  opts("2", "3", "1", "4"),
  ["B"],
  p(r"\(\mathrm{[Cr(ox)_2ClBr]^{3-}}\): type \(\mathrm{[M(AA)_2ab]}\)",
    img(75, 6, (165, 1055, 850, 1225), "three octahedral structures of Co with two bidentate oxalate (Ox) ligands plus Cl and Br. Trans: Cl and Br on opposite sides of the central atom. cis-l and cis-d: Cl and Br adjacent, the two being mirror images of each other")))

at(7)

q(76, "Surface Chemistry",
  p("Given below are two statements, one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> The diameter of colloidal particles in solution should not be much smaller than wavelength of light to show Tyndall effect.",
    "<strong>Reason R:</strong> The light scatters in all directions when the size of particles is large enough.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is false but R is true", "Both A and R are correct and R is the correct explanation of A",
       "Both A and R are correct but R is NOT the correct explanation of A", "A is true but R is false"),
  ["B"],
  p("The diameter of colloidal particles in solution should not be much smaller than wavelength of light to show Tyndall effect. Because the light scatters in all directions when the size of particles is large enough."))

q(77, "Electrochemistry",
  p("The correct group of halide ions which can be oxidised by oxygen in acidic medium is"),
  opts(r"\(\mathrm{I^-}\) only", r"\(\mathrm{Br^-}\) and \(\mathrm{I^-}\) only", r"\(\mathrm{Cl^-}\), \(\mathrm{Br^-}\) and \(\mathrm{I^-}\) only", r"\(\mathrm{Br^-}\) only"),
  ["A"],
  p("Reduction potential",
    r"\(E^\circ_{I_2/I^-} = 0.54\) V",
    r"\(E^\circ_{Br_2/Br^-} = 1.09\) V",
    r"\(E^\circ_{O_2/H_2O} = 1.23\) V",
    r"\(E^\circ_{Cl_2/Cl^-} = 1.36\) V",
    r"R.P. is in order \(\mathrm{Cl_2 \gt Br_2 \gt I_2}\)",
    "O.P. is reverse in order",
    r"So, \(\mathrm{I^-}\) and \(\mathrm{Br^-}\) ion will get oxidised."),
  status='NEEDS_REVIEW',
  key="NTA answer as quoted by Resonance (Resonance's working indicates option 2)",
  note="On standard potentials, O2/H2O in acid (1.23 V) lies above Br2/Br- (1.09 V) and I2/I- (0.54 V), so both Br- and I- can be oxidised (option 2, as the printed working concludes); NTA's key, option 1 (I- only), follows NCERT, which cites only the oxidation of I- by O2. Check NTA's final answer key; best answer on the potentials: option 2.")

q(78, "Thermodynamics",
  p("What happens when methane undergoes combustion in system A and B respectively?",
    "System A: Adiabatic system", "System B: Diathermic container"),
  opts("System A: Temperature falls; System B: Temperature rises", "System A: Temperature rises; System B: Temperature remains same",
       "System A: Temperature falls; System B: Temperature remains same", "System A: Temperature remains same; System B: Temperature rises"),
  ["B"],
  None)

at(8)

q(79, "Chemical Bonding and Molecular Structure",
  p(r"The covalency and oxidation state of boron in \(\mathrm{[BF_4]^-}\), are"),
  opts("3 and 5", "4 and 3", "3 and 4", "4 and 4"),
  ["B"],
  p(r"Covalency = 4 (four B\(-\)F bonds, with a negative charge on B)",
    r"For oxidation number \(x + 4(-1) = -1\), \(\therefore x = 3\)"))

q(80, "Practical Chemistry",
  p(r"In the wet tests for detection of various cations by precipitation, \(\mathrm{Ba^{2+}}\) cations are detected by obtaining precipitate of"),
  opts(r"\(\mathrm{BaSO_4}\)", r"\(\mathrm{BaCO_3}\)", r"\(\mathrm{Ba(OAc)_2}\)", r"\(\mathrm{Ba(ox)}\) : Barium oxalate"),
  ["B"],
  p(r"Tests for detection of various cations by precipitation, \(\mathrm{Ba^{2+}}\) cations are detected by obtaining precipitate of \(\mathrm{BaCO_3}\)"))

q(81, "Redox Reactions",
  p("See the following chemical reaction:",
    r"\(\mathrm{Cr_2O_7^{2-} + XH^+ + 6Fe^{2+} \longrightarrow YCr^{3+} + 6Fe^{3+} + ZH_2O}\)",
    "The sum of X, Y and Z is _________."),
  [], {"value": 23, "tolerance": 0},
  p("Balanced reaction is:",
    r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6Fe^{2+} \rightarrow 6Fe^{3+} + 2Cr^{3+} + 7H_2O}\)",
    "X = 14, Y = 2, Z = 7",
    "Hence (X + Y + Z) = 14 + 2 + 7 = 23"))

q(82, "Chemical Kinetics",
  p(r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\) is a first order reaction. The initial pressure of the system was found to be 800 mm Hg which increased to 1600 mm Hg after 10 min. The total pressure of the system after 30 min will be ________ mm Hg. (Nearest integer)"),
  [], {"value": 2200, "tolerance": 0},
  p(r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\)",
    "t = 0: 800, –, –",
    "t = 10 min: 800 − P, 2P, P",
    r"\(P_T = 800 - P + 2P + P = 800 + 2P = 1600\)",
    "So P = 400 mm",
    r"So \(t_{1/2}\) = 10 min",
    "Given time 30 min",
    r"So for 1st order reaction \(C_t = \frac{C_0}{(2)^n}\)",
    r"\(n = \frac{t}{t_{1/2}} = \frac{30}{10} = 3\); n = number of half life",
    r"\(C_t = \frac{800}{(2)^3} = 100\) mm of Hg",
    "So after 30 min P = 700 mm",
    r"\(P_A = 800 - 700 = 100\), \(P_B = 1400\), \(P_C = 700\)",
    r"\(P_T\) of reaction mixture = 100 + 1400 + 700 = 2200 mm of Hg"))

at(9)

q(83, "Some Basic Concepts of Chemistry",
  p(r"1 g of a carbonate (\(\mathrm{M_2CO_3}\)) on treatment with excess HCl produces 0.01 mol of \(\mathrm{CO_2}\). The molar mass of \(\mathrm{M_2CO_3}\) is ________ g \(\mathrm{mol^{-1}}\). (Nearest integer)"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\mathrm{M_2CO_3 + HCl \longrightarrow 2MCl + H_2O + CO_2}\)",
    "1 g of carbonate, 0.02 mole of MCl, 0.01 mole of CO₂",
    "POAC on C-atom",
    r"Mole of \(\mathrm{M_2CO_3} \times 1\) = Mole of \(\mathrm{CO_2} \times 1\)",
    r"\(\frac{1}{MM} \times 1 = (0.01) \times 1\)",
    r"molar mass of \(\mathrm{M_2CO_3}\) = 100 g/mol"))

q(84, "The Solid State",
  p(r"Sodium metal crystallizes in a body centred cubic lattice with unit cell edge length of 4 \(\mathrm{\mathring{A}}\). The radius of sodium atom is ________ \(\times 10^{-1}\) \(\mathrm{\mathring{A}}\) (Nearest integer)"),
  [], {"value": 17, "tolerance": 0},
  p(r"The relation between edge length and radius in bcc lattice is \(4R = \sqrt{3}\,a\)",
    r"given a = 4 \(\mathrm{\mathring{A}}\)",
    r"\(4R = \sqrt{3} \times 4\)",
    r"\(R = 1.732\ \mathrm{\mathring{A}} = 17.32 \times 10^{-1} = 17\)"))

q(85, "Electrochemistry",
  p(r"At 298 K, the standard reduction potential for \(\mathrm{Cu^{2+}/Cu}\) electrode is 0.34 V.",
    r"Given: \(K_{sp}\ \mathrm{Cu(OH)_2} = 1 \times 10^{-20}\)",
    r"Take \(\frac{2.303RT}{F} = 0.059\) V",
    r"The reduction potential at pH = 14 for the above couple is (\(-\))x \(\times 10^{-2}\) V.",
    "The value of x is ______________."),
  [], {"value": 25, "tolerance": 0},
  p(r"pH = 14 \(\Rightarrow\) pOH = 0",
    r"\([\mathrm{OH^-}] = 1\)",
    r"\(K_{sp}\ \mathrm{Cu(OH)_2} = [\mathrm{Cu^{2+}}][\mathrm{OH^-}]^2 = 1 \times 10^{-20}\)",
    r"\([\mathrm{Cu^{2+}}] = 10^{-20}\)",
    r"\(E_{Cu^{2+}|Cu} = E^0_{Cu^{2+}|Cu} - \frac{0.059}{2}\log\frac{1}{[Cu^{2+}]}\)",
    r"\(= 0.34 - \frac{0.059}{2}\log 10^{20}\)",
    r"\(= -0.25\)",
    r"\(= -25 \times 10^{-2}\) V"))

at(10)

q(86, "The p-Block Elements",
  p(r"If the formula of Borax is \(\mathrm{Na_2B_4O_x(OH)_y \cdot zH_2O}\), then x + y + z = ________."),
  [], {"value": 17, "tolerance": 0},
  p(r"Formula of borax is \(\mathrm{Na_2B_4O_5(OH)_4 \cdot 8H_2O}\)",
    "x + y + z = 5 + 4 + 8 = 17"))

q(87, "Equilibrium",
  p(r"20 mL of 0.1 M NaOH is added to 50 mL of 0.1 M acetic acid solution. The pH of the resulting solution is ________ \(\times 10^{-2}\) (Nearest integer)",
    r"Given: \(\mathrm{pK_a(CH_3COOH)} = 4.76\)",
    r"log 2 = 0.30", r"log 3 = 0.48"),
  [], {"value": 458, "tolerance": 0},
  p(r"\(\mathrm{NaOH + CH_3COOH \rightarrow CH_3COONa + H_2O}\)",
    r"0.1 M, 20 mL and 0.1 M, 50 mL",
    "Millimole = 0.1 × 20 = 2, 0.1 × 50 = 5",
    "L.R. = NaOH",
    "After reaction: NaOH = 0, acetic acid = 5 − 2 = 3, salt = 2",
    "So resultant solution is acidic buffer solution",
    r"So \(\mathrm{pH = pK_a + \log\left(\frac{salt}{acid}\right)}\)",
    r"\(\mathrm{pH} = 4.76 + \log\frac{2}{3}\)",
    r"\(\mathrm{pH} = 4.76 + (-0.18) = 4.58 = 458 \times 10^{-2}\)"))

q(88, "Solutions",
  p(r"Sea water contains 29.25% NaCl and 19% \(\mathrm{MgCl_2}\) by weight of solution. The normal boiling point of the sea water is ____________ \(^\circ\)C (Nearest integer)",
    r"Assume 100% ionization for both NaCl and \(\mathrm{MgCl_2}\)",
    r"Given: \(K_b(\mathrm{H_2O}) = 0.52\) K kg \(\mathrm{mol^{-1}}\)",
    r"Molar mass of NaCl and \(\mathrm{MgCl_2}\) is 58.5 and 95 g \(\mathrm{mol^{-1}}\) respectively."),
  [], {"value": 116, "tolerance": 0},
  p("Total weight of solute in solution = 29.25 + 19 = 48.25 gm",
    "Total weight of solvent in solution = 100 − 48.25 = 51.75 gm",
    r"So \(\Delta T_b = i \times K_b \times m = (i \times m) \times K_b\)",
    r"mole of NaCl \(= \frac{29.25}{58.5} = 0.5\)",
    r"Mole of \(\mathrm{MgCl_2} = \frac{19}{95} = 0.2\)",
    r"\(\Delta T_b = \left(2 \times \frac{29.25}{58.5} \times \frac{1000}{51.75} + 3 \times \frac{19}{95} \times \frac{1000}{51.75}\right) \times 0.52\)",
    r"So \(T_b\) boiling point of solution \(T_b = 100 + \Delta T_b = 116\)"))

q(89, "Structure of Atom",
  p(r"The orbital angular momentum of an electron in 3s orbital is \(\frac{xh}{2\pi}\). The value of x is ________ (Nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p("orbital angular momentum for 3s orbital = 0"))

at(12)

q(90, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.400 g of an organic compound (X) gave 0.376 g of AgBr in Carius method for estimation of bromine. % of bromine in the compound (X) is ____________.",
    r"Given: Molar mass AgBr = 188 g \(\mathrm{mol^{-1}}\)",
    r"Br = 80 g \(\mathrm{mol^{-1}}\)"),
  [], {"value": 40, "tolerance": 0},
  p(r"Organic compound (X) \(\xrightarrow{Ag^+}\) AgBr",
    "0.40 gram: 0.376 gram",
    r"Mole of AgBr \(= \frac{0.376}{188} = 0.002\)",
    "Mole of Br = 0.002",
    r"Mass of Br = 0.002 \(\times\) 80 = 0.16",
    r"% of Br \(= \frac{0.16}{0.4} \times 100 = 40\%\)"))

paper.save()
