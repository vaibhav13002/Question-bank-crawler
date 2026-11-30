"""27 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-27-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "States of Matter",
  p("Which amongst the given plots is the correct plot for pressure (p) vs density (d) for an ideal gas?"),
  opts(img(1, 2, (200, 255, 440, 425), "option A: p (atm) against d (g cm-3), three falling hyperbola-like curves labelled T1, T2, T3 from the top, with T3 > T2 > T1", level=215),
       img(1, 2, (200, 440, 440, 608), "option B: p (atm) against d (g cm-3), three straight lines through the origin; T3 has the steepest slope, then T2, then T1, with T3 > T2 > T1", level=215),
       img(1, 2, (200, 625, 440, 790), "option C: p (atm) against d (g cm-3), three straight lines through the origin; T1 has the steepest slope, then T2, then T3, with T3 > T2 > T1", level=215),
       img(1, 2, (200, 805, 440, 970), "option D: p (atm) against d (g cm-3), three falling hyperbola-like curves labelled T3, T2, T1 from the top, with T3 > T2 > T1", level=215)),
  ["B"],
  p(r"\(PV = nRT\)",
    r"\(P = \left[\frac{w}{V}\right]\frac{RT}{M}\)",
    r"\(P = \frac{dRT}{M}\) so \(P \propto d\); slope \(= \frac{RT}{M}\)",
    "Greater is the slope, greater is the temperature."))

at(3)

q(2, "Chemical Bonding and Molecular Structure",
  p(r"Identify the <strong>incorrect</strong> statement for \(\mathrm{PCl_5}\) from the following."),
  opts(r"In this molecule, orbitals of phosphorous are assumed to undergo \(sp^3d\) hybridization.",
       r"The geometry of \(\mathrm{PCl_5}\) is trigonal bipyramidal.",
       r"\(\mathrm{PCl_5}\) has two axial bonds stronger than three equatorial bonds.",
       r"The three equatorial bonds of \(\mathrm{PCl_5}\) lie in a plane."),
  ["C"],
  p(img(2, 3, (170, 445, 310, 580), "structure of PCl5: phosphorus at the centre with three Cl atoms in a plane (equatorial) and two Cl atoms above and below (axial), drawn as a trigonal bipyramid", level=215),
    r"Hybridisation \(= sp^3d\)"))

q(3, "General Principles and Processes of Isolation of Elements",
  p(r"<strong>Statement I:</strong> Leaching of gold with cyanide ion in absence of air / \(\mathrm{O_2}\) leads to cyano complex of Au(III).",
    r"<strong>Statement II:</strong> Zinc is oxidized during the displacement reaction carried out for gold extraction.",
    r"In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("Both statement I and statement II are correct.", "Both statement I and statement II are incorrect.",
       "Statement I is correct but statement II is incorrect.", "Statement I is incorrect but statement II is correct."),
  ["D"],
  p(r"\(\mathrm{4Au(s) + 8CN^-(aq) + 2H_2O(aq) + O_2(g) \longrightarrow 4[Au(CN)_2]^-(aq) + 4OH^-(aq)}\)",
    r"\(\mathrm{2[Au(CN)_2]^-(aq) + Zn(s) \longrightarrow 2Au(s) + [Zn(CN)_4]^{2-}(aq)}\)"))

q(4, "Chemical Bonding and Molecular Structure",
  p("The correct order of increasing intermolecular hydrogen bond strength is"),
  opts(r"\(\mathrm{HCN \lt H_2O \lt NH_3}\)", r"\(\mathrm{HCN \lt CH_4 \lt NH_3}\)",
       r"\(\mathrm{CH_4 \lt HCN \lt NH_3}\)", r"\(\mathrm{CH_4 \lt NH_3 \lt HCN}\)"),
  ["C"],
  p(r"Correct order of H-bond strength is \(\mathrm{CH_4 \lt HCN \lt NH_3}\)."))

at(4)

q(5, "Classification of Elements and Periodicity in Properties",
  p("The correct order of increasing ionic radii is"),
  opts(r"\(\mathrm{Mg^{2+} \lt Na^+ \lt F^- \lt O^{2-} \lt N^{3-}}\)", r"\(\mathrm{N^{3-} \lt O^{2-} \lt F^- \lt Na^+ \lt Mg^{2+}}\)",
       r"\(\mathrm{F^- \lt Na^+ \lt O^{2-} \lt Mg^{2+} \lt N^{3-}}\)", r"\(\mathrm{Na^+ \lt F^- \lt Mg^{2+} \lt O^{2-} \lt N^{3-}}\)"),
  ["A"],
  p(r"Species: \(\mathrm{N^{3-}}\), \(\mathrm{O^{2-}}\), \(\mathrm{F^-}\), \(\mathrm{Na^+}\), \(\mathrm{Mg^{2+}}\). Number of electrons: 10 in each. Atomic number Z: 7, 8, 9, 11, 12 respectively.",
    "For isoelectronic species, the greater the Z, the smaller the size of the ion."))

q(6, "The p-Block Elements",
  p("The gas produced by treating an aqueous solution of ammonium chloride with sodium nitrite is"),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{N_2}\)", r"\(\mathrm{N_2O}\)", r"\(\mathrm{Cl_2}\)"),
  ["B"],
  p(r"\(\mathrm{NH_4Cl + NaNO_2 \xrightarrow{\Delta} NaCl + NH_4NO_2}\)",
    r"\(\mathrm{NH_4NO_2 \xrightarrow{\Delta} N_2(g) + 2H_2O}\)"))

at(5)

q(7, "The p-Block Elements",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Flourine forms one oxoacid.",
    "<strong>Reason R:</strong> Flourine has smallest size amongst all halogens and is highly electronegative.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are correct and R is the correct explanation of A.", "Both A and R are correct but R is NOT the correct explanation of A.",
       "A is correct but R is not correct.", "A is not correct but R is correct."),
  ["A"],
  p("Due to small size and high electronegativity F cannot act as central atom in higher oxidation state, so F forms only one oxyacid, HOF."))

q(8, "The d- and f-Block Elements",
  p(r"In 3d series, the metal having the highest \(\mathrm{M^{2+}/M}\) standard electrode potential is"),
  opts("Cr", "Fe", "Cu", "Zn"),
  ["C"],
  p(r"\(E^\circ_{\mathrm{Zn^{2+}|Zn}} = -0.76\) V", r"\(E^\circ_{\mathrm{Cr^{2+}|Cr}} = -0.91\) V",
    r"\(E^\circ_{\mathrm{Cu^{2+}|Cu}} = 0.34\) V", r"\(E^\circ_{\mathrm{Fe^{2+}|Fe}} = -0.44\) V"))

q(9, "The d- and f-Block Elements",
  p("The 'f' orbitals are half and completely filled, respectively, in lanthanide ions",
    "[Given: Atomic no. Eu, 63; Sm, 62; Tm, 69; Tb, 65; Yb, 70; Dy, 66]"),
  opts(r"\(\mathrm{Eu^{2+}}\) and \(\mathrm{Tm^{2+}}\)", r"\(\mathrm{Sm^{2+}}\) and \(\mathrm{Tm^{3+}}\)",
       r"\(\mathrm{Tb^{4+}}\) and \(\mathrm{Yb^{2+}}\)", r"\(\mathrm{Dy^{3+}}\) and \(\mathrm{Yb^{3+}}\)"),
  ["C"],
  p(r"Electronic configurations: \(\mathrm{Eu^{2+}}\): \(4f^7\); \(\mathrm{Tm^{2+}}\): \(4f^{13}\); \(\mathrm{Sm^{2+}}\): \(4f^6\); \(\mathrm{Tm^{3+}}\): \(4f^{12}\); \(\mathrm{Tb^{4+}}\): \(4f^7\); \(\mathrm{Yb^{2+}}\): \(4f^{14}\); \(\mathrm{Dy^{3+}}\): \(4f^9\); \(\mathrm{Yb^{3+}}\): \(4f^{13}\)."))

at(6)

q(10, "Coordination Compounds",
  p("Arrange the following coordination compounds in the increasing order of magnetic moments. (Atomic numbers: Mn = 25; Fe = 26)",
    r"A. \(\mathrm{[FeF_6]^{3-}}\)", r"B. \(\mathrm{[Fe(CN)_6]^{3-}}\)", r"C. \(\mathrm{[MnCl_6]^{3-}}\) (high spin)", r"D. \(\mathrm{[Mn(CN)_6]^{3-}}\)",
    "Choose the correct answer from the options given below:"),
  opts(r"\(A \lt B \lt D \lt C\)", r"\(B \lt D \lt C \lt A\)", r"\(A \lt C \lt D \lt B\)", r"\(B \lt D \lt A \lt C\)"),
  ["B"],
  p(r"(a) \(\mathrm{[FeF_6]^{3-}}\): \(\mathrm{Fe^{3+}} \Rightarrow 3d^5 \Rightarrow t_{2g}^{1,1,1}, e_g^{1,1}\); unpaired electrons 5",
    r"(b) \(\mathrm{[Fe(CN)_6]^{3-}}\): \(\mathrm{Fe^{3+}} \Rightarrow 3d^5 \Rightarrow t_{2g}^{2,2,1}, e_g^{0,0}\); unpaired electrons 1",
    r"(c) \(\mathrm{[Mn(CN)_6]^{3-}}\): \(\mathrm{Mn^{3+}} \Rightarrow 3d^4 \Rightarrow t_{2g}^{2,1,1}, e_g^{0,0}\); unpaired electrons 2",
    r"(d) \(\mathrm{[Mn(Cl)_6]^{3-}}\) (high spin): \(\mathrm{Mn^{4+}} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,1,1}, e_g^{1,1}\); unpaired electrons 4"),
  note="The solution labels the Mn complexes the other way round to the question (it calls [Mn(CN)6]3- (c) and [MnCl6]3- (d)) and writes Mn4+ and 3d6 for the Mn3+ (3d4) high-spin complex; its unpaired-electron counts 5, 1, 2, 4 for A, B, D, C give the key B < D < C < A.")

at(7)

q(11, "Environmental Chemistry",
  p("On the surface of polar stratospheric clouds, hydrolysis of chlorine nitrate gives A and B while its reaction with HCl produces B and C. A, B and C are, respectively"),
  opts(r"\(\mathrm{HOCl, HNO_3, Cl_2}\)", r"\(\mathrm{Cl_2, HNO_3, HOCl}\)", r"\(\mathrm{HClO_2, HNO_2, HOCl}\)", r"\(\mathrm{HOCl, HNO_2, Cl_2O}\)"),
  ["A"],
  p(r"\(\mathrm{ClONO_2 \xrightarrow{H_2O} HOCl + HNO_3}\) (A = HOCl, B = \(\mathrm{HNO_3}\))",
    r"\(\mathrm{ClONO_2 \xrightarrow{HCl} Cl_2 + HNO_3}\) (C = \(\mathrm{Cl_2}\), B = \(\mathrm{HNO_3}\))"))

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is most stable?"),
  opts(img(12, 7, (210, 655, 315, 765), "option A: cyclopropenyl cation, a three-membered ring with one C=C double bond and a positive charge on the top carbon", level=215),
       img(12, 7, (210, 775, 315, 885), "option B: cyclopropenyl anion, a three-membered ring with one C=C double bond and a lone pair with negative charge on the top carbon", level=215),
       img(12, 7, (210, 895, 315, 1008), "option C: cyclopentadienyl cation, a five-membered ring with two C=C double bonds and a positive charge on the top carbon", level=215),
       img(12, 7, (210, 1015, 315, 1125), "option D: 1,3-cyclohexadiene, a six-membered ring with two C=C double bonds", level=215)),
  ["A"],
  p("Due to aromaticity."))

at(8)

q(13, "Hydrocarbons",
  p(r"What will be the major product of following sequence of reactions?",
    r"\(\mathrm{n\text{-}Bu{-}C{\equiv}C{-}H}\) \(\xrightarrow[\text{(ii) Lindlar cat., } H_2]{\text{(i) n-BuLi, n-}C_5H_{11}Cl}\)"),
  opts(img(13, 8, (210, 250, 450, 375), "option A: alkene with the two n-Bu groups on the same carbon and H11C5 on the other carbon (n-Bu, n-Bu geminal)", level=215),
       img(13, 8, (210, 395, 450, 525), "option B: trans alkene with n-Bu and C5H11 on opposite sides of the double bond", level=215),
       img(13, 8, (210, 540, 460, 640), "option C: cis alkene with H11C5 and n-Bu on the same side of the double bond", level=215),
       img(13, 8, (210, 650, 450, 805), "option D: trans alkene with C5H11 and n-Bu on opposite sides of the double bond", level=215)),
  ["C"],
  p(r"\(\mathrm{n\text{-}Bu{-}C{\equiv}C{-}H \xrightarrow[\text{n-}C_5H_{11}Cl]{\text{(i) n-BuLi}} n\text{-}Bu{-}C{\equiv}C{-}C_5H_{11}}\)",
    r"(ii) Lindlar cat., \(H_2\) gives the cis alkene, \(\mathrm{H_{11}C_5}\) and n-Bu on the same side of the double bond."))

q(14, "Hydrocarbons",
  p(r"Product 'A' of following sequence of reactions is",
    r"Ethylbenzene \(\xrightarrow[\text{(b) } Cl_2,\ \Delta\ \text{(c) alc. KOH}]{\text{(a) } Br_2,\ Fe}\) 'A' (Major Product)"),
  opts(img(14, 9, (200, 115, 310, 250), "option A: benzene ring with a C(Cl)=CH2 group attached", level=215),
       img(14, 9, (200, 265, 310, 395), "option B: benzene ring with a C(Br)=CH2 group attached", level=215),
       img(14, 9, (200, 415, 310, 575), "option C: benzene ring with a C(Cl) triple-bonded group attached at the top and Br at the bottom (para)", level=215),
       img(14, 9, (200, 590, 310, 715), "option D: 4-bromostyrene, a benzene ring with CH=CH2 at the top and Br at the bottom (para)", level=215)),
  ["D"],
  p(img(14, 9, (170, 765, 880, 930), "ethylbenzene with Br2/Fe gives 4-bromoethylbenzene; Cl2 with heat gives 1-(4-bromophenyl)-1-chloroethane; alc. KOH gives 4-bromostyrene", level=215)))

at(10)

q(15, "Alcohols, Phenols and Ethers",
  p("Match List I with List II.",
    img(15, 10, (270, 165, 945, 698), "table of List I (conversions of phenol) and List II (reagents). A: phenol to salicylaldehyde (2-hydroxybenzaldehyde), I. Br2 in CS2. B: phenol to benzene, II. Na2Cr2O7/H2SO4. C: phenol to p-benzoquinone, III. Zn. D: phenol to 4-bromophenol, IV. CHCl3/NaOH", level=215),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-IV, B-III, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-IV, B-II, C-III, D-I"),
  ["A"],
  p(img(15, 10, (170, 985, 530, 1350), "phenol with CHCl3/NaOH gives salicylaldehyde; phenol with Zn gives benzene; phenol with Na2Cr2O7/H2SO4 gives p-benzoquinone", level=215),
    img(15, 11, (170, 119, 520, 250), "phenol with Br2 in CS2 gives 4-bromophenol", level=215)))

at(11)

q(16, "Amines",
  p(r"Decarboxylation of all six possible forms of diaminobenzoic acids \(\mathrm{C_6H_3(NH_2)_2COOH}\) yields three products A, B and C. Three acids give a product 'A', two acids gives a product 'B' and one acid give a product 'C'. The melting point of product 'C' is"),
  opts(r"\(63^\circ\mathrm{C}\)", r"\(90^\circ\mathrm{C}\)", r"\(104^\circ\mathrm{C}\)", r"\(142^\circ\mathrm{C}\)"),
  ["D"],
  p(img(16, 11, (170, 625, 1075, 1100), "three groups of diaminobenzoic acids with COOH and two NH2 groups on a benzene ring: three acids on decarboxylation give A, 1,3-diaminobenzene; two acids give B, 1,2-diaminobenzene; one acid gives C, 1,4-diaminobenzene", level=215),
    "(C) has highest melting point."))

at(12)

q(17, "Polymers",
  p("Which is true about Buna-N?"),
  opts("It is a linear polymer of 1,3-butadiene.", "It is obtained by copolymerization of 1,3-butadiene and styrene.",
       "It is obtained by copolymerization of 1,3-butadiene and acrylonitrile.", "The suffix N in Buna-N stands for its natural occurrence."),
  ["C"],
  p("Buna-N is obtained by copolymerisation of 1,3-butadiene and acrylonitrile."))

q(18, "Biomolecules",
  p("Given below are two statements.",
    r"Statement I: Maltose has two \(\alpha\)-D-glucose units linked at \(\mathrm{C_1}\) and \(\mathrm{C_4}\) and is a reducing sugar.",
    r"Statement II: Maltose has two monosaccharides: \(\alpha\)-D-glucose and \(\beta\)-D-glucose linked at \(\mathrm{C_1}\) and \(\mathrm{C_6}\) and it is a non-reducing sugar.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."),
  ["C"],
  p(r"Maltose has two \(\alpha\)-D glucose unit linked at C1 and C4 and maltose is a reducing sugar due to hemi-acetal group."))

q(19, "Chemistry in Everyday Life",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I</strong>", "A. Antipyretic", "B. Analgesic", "C. Tranquilizer", "D. Antacid",
    "<strong>List II</strong>", "I. Reduces pain", "II. Reduces stress", "III. Reduces fever", "IV. Reduces acidity (stomach)",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-II, D-IV", "A-III, B-I, C-IV, D-II", "A-I, B-IV, C-II, D-III", "A-I, B-III, C-II, D-IV"),
  ["A"],
  p("It is fact."))

at(13)

q(20, "Practical Chemistry",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I (Anion)</strong>", r"A. \(\mathrm{CO_3^{2-}}\)", r"B. \(\mathrm{S^{2-}}\)", r"C. \(\mathrm{SO_3^{2-}}\)", r"D. \(\mathrm{NO_2^-}\)",
    r"<strong>List II (gas evolved on reaction with dil. \(\mathrm{H_2SO_4}\))</strong>",
    "I. Colourless gas which turns lead acetate paper black.",
    "II. Colourless gas which turns acidified potassium dichromate solution green.",
    "III. Brown fumes which turns acidified KI solution containing starch blue.",
    "IV. Colourless gas evolved with brisk effervescence, which turns lime water milky.",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-II, D-IV", "A-II, B-I, C-IV, D-III", "A-IV, B-I, C-III, D-II", "A-IV, B-I, C-II, D-III"),
  ["D"],
  p(r"(i) \(\mathrm{CO_3^{2-} \xrightarrow{H^+} CO_2\uparrow}\)",
    r"(i) \(\mathrm{NO_3^- + FeSO_4 + H_2SO_4 \longrightarrow [Fe(H_2O)_5(NO^+)]SO_4}\) (brown ring)",
    r"(iii) \(\mathrm{SO_4^{2-} \xrightarrow{BaCl_2} BaSO_4\downarrow}\) (white ppt.)",
    r"(iv) \(\mathrm{S^{2-} \xrightarrow{H^+} H_2S\uparrow}\) (rotten egg smell)"),
  note="The printed working does not match the question: it treats the nitrate brown-ring test and sulphate with BaCl2 instead of the sulphite and nitrite of the question, and it repeats the numbering (i). The key D (A-IV, B-I, C-II, D-III) is consistent with the question.")

at(14)

q(21, "Some Basic Concepts of Chemistry",
  p(r"116 g of a substance upon dissociation reaction, yields 7.5 g of hydrogen, 60 g of oxygen and 48.5 g of carbon. Given that the atomic masses of H, O and C are 1, 16 and 12, respectively. The data agrees with how many formulae of the following?",
    r"A. \(\mathrm{CH_3COOH}\)  B. \(\mathrm{HCHO}\)  C. \(\mathrm{CH_3OOCH_3}\)  D. \(\mathrm{CH_3CHO}\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Organic compound containing C, H, O \(\xrightarrow{\text{dissociation}}\) H (7.5 gram) + O (60 gram) + C (48.5 gram)",
    r"% of H in organic compound \(= \frac{7.5}{116} \times 100 = 6.465\ \%\)",
    r"(A) % of H \(= \frac{4}{60} \times 100 = 6.6\)",
    r"(B) % of H \(= \frac{2}{30} \times 100 = 6.6\)",
    r"(C) % of H \(= \frac{6}{62} \times 100 = 7.677\)",
    r"(D) % of H \(= \frac{4}{44} \times 100 = 9.09\)"))

q(22, "Structure of Atom",
  p("Consider the following set of quantum numbers.",
    r"A. \(n = 3,\ l = 3,\ m_l = -3\)", r"B. \(n = 3,\ l = 2,\ m_l = -2\)", r"C. \(n = 2,\ l = 1,\ m_l = +1\)", r"D. \(n = 2,\ l = 2,\ m_l = +2\)",
    "The number of correct sets of quantum numbers is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"For possible set of quantum numbers, \(n > \ell\), \(m = -\ell\) to \(+\ell\) (including zero)."))

q(23, "The s-Block Elements",
  p(r"BeO reacts with HF in presence of ammonia to give [A] which on thermal decomposition produces [B] and ammonium fluoride. Oxidation state of Be in [A] is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{BeO + NH_3 \longrightarrow Be_3N_2 + H_2O}\) (A)",
    r"\(\mathrm{Be_3N_2 + HF \longrightarrow BeF_2 + NH_4F}\) (B)",
    "Oxidation state of Be is +2."),
  note="The printed working is not consistent with the question: it makes A = Be3N2 and B = BeF2 (the real compounds are A = (NH4)2BeF4 and B = BeF2). Oxidation state of Be is +2 either way, matching the key 2.")

at(15)

q(24, "Thermodynamics",
  p(r"When 5 moles of He gas expand isothermally and reversibly at 300 K from 10 litre to 20 litre, the magnitude of the maximum work obtained is ________ J. [nearest integer] (Given: \(R = 8.3\ \mathrm{J\,K^{-1}\,mol^{-1}}\) and \(\log 2 = 0.3010\))"),
  [],
  {"value": 8630, "tolerance": 0},
  p("For isothermal reversible process",
    r"\(W = -2.303\, nRT \log\left(\frac{V_2}{V_1}\right)\)",
    r"\(= -2.303 \times 5 \times 8.3 \times 300 \log\left(\frac{20}{10}\right)\)",
    r"\(= -8630.37\) J"))

q(25, "Solutions",
  p(r"A solution containing \(2.5 \times 10^{-3}\) kg of a solute dissolved in \(75 \times 10^{-3}\) kg of water boils at 373.535 K. The molar mass of the solute is ________ g mol\(^{-1}\). [nearest integer] (Given: \(K_b(\mathrm{H_2O}) = 0.52\ \mathrm{K\,kg\,mol^{-1}}\) and boiling point of water = 373.15 K)"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"Boiling point of solution \((T_b) = 373.535\) K",
    r"Boiling point of solvent \((T_b^\circ) = 373.15\) K",
    r"\(\Delta T_b = (T_b - T_b^\circ) = 373.535 - 373.15 = 0.385\)",
    r"\(\Delta T_b = (K_b)m\)",
    r"\(0.385 = 0.52\left[\frac{2.5 \times 1000}{M_{solute} \times 75}\right]\)",
    r"\(M_{solute} = 45.02\) g/mol"))

q(26, "Equilibrium",
  p("pH value of 0.001 M NaOH solution is ________."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(\mathrm{NaOH \longrightarrow Na^+ + OH^-}\) (each \(10^{-3}\) M)",
    r"\([\mathrm{OH^-}] = 10^{-3}\), \(pOH = 3\)", "pH = 11"))

at(16)

q(27, "Electrochemistry",
  p("For the reaction taking place in the cell:",
    r"\(\mathrm{Pt(s)|H_2(g)|H^+(aq)||Ag^+(aq)|Ag(s)}\)",
    r"\(E^\circ_{cell} = +0.5332\) V.",
    r"The value of \(\Delta_f G^\ominus\) is __________ kJ mol\(^{-1}\). (in nearest integer)"),
  [],
  {"value": 51, "tolerance": 0},
  p(r"Anode \(\Rightarrow \frac{1}{2}\mathrm{H_2(g)} \longrightarrow \mathrm{H^+(aq)} + e^-\)",
    r"Cathode \(\Rightarrow \mathrm{Ag^+} + e^- \longrightarrow \mathrm{Ag(s)}\)",
    r"\(\frac{1}{2}\mathrm{H_2(g)} + \mathrm{Ag^+(aq)} \xrightarrow{n=1} \mathrm{H^+(aq)} + \mathrm{Ag(s)}\)",
    r"\(\Delta_r G^\circ = -nFE^\circ_{cell} = -1 \times 96500 \times 0.5332 = -51453.8\ \mathrm{J\,mol^{-1}} = -51.4538\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(\Delta_r G^\circ = \Delta_f G^\circ(\mathrm{H^+}) + \Delta_f G^\circ(\mathrm{Ag}) - \Delta_f G^\circ(\mathrm{Ag^+}) - \frac{1}{2}\Delta_f G^\circ(\mathrm{H_2}) = -\Delta_f G^\circ(\mathrm{Ag^+})\)",
    r"(\(\Delta_f G^\circ\) is zero for \(\mathrm{H^+(aq)}\), \(\mathrm{H_2(g)}\) and \(\mathrm{Ag(s)}\))",
    r"\(\Delta_f G^\circ(\mathrm{Ag^+}) = +51.45\ \mathrm{kJ\,mol^{-1}} \approx 51\)"),
  key="Verified on review (printed key: 51)",
  note="The printed working wrote -1 x 96500 x 0.5332 = +51453.8 J, dropping the sign. The cell reaction's ΔrG° is -51.45 kJ/mol; the ΔfG° asked can only be that of Ag+(aq) (it is zero for H+(aq), H2 and Ag), which is +51.45 kJ/mol, so 51 is right. The sign has been corrected and the last two steps added.")

q(28, "Chemical Kinetics",
  p(r"It has been found that for a chemical reaction with rise in temperature by 9 K the rate constant gets doubled. Assuming a reaction to be occurring at 300 K, the value of activation energy is found to be __________ kJ mol\(^{-1}\). [nearest integer]",
    r"(Given: \(\ln 10 = 2.3\), \(R = 8.3\ \mathrm{J\,K^{-1}\,mol^{-1}}\), \(\log 2 = 0.30\))"),
  [],
  {"value": 59, "tolerance": 0},
  p("Rise in temperature = 9 K", "Initial temperature = 300 K",
    r"\(\log\left(\frac{K_{309}}{K_{300}}\right) = \frac{E_a}{2.3R}\left[\frac{1}{300} - \frac{1}{309}\right]\)",
    r"\(\log 2 = \frac{E_a}{2.3R}\left[\frac{9}{300 \times 309}\right]\)",
    r"\(E_a = \frac{2.3 \times 0.30 \times 300 \times 309}{9}\)",
    r"\(E_a = 58.988 \times 10^3\) J \(= 58.988\) kJ \(= 59\) kJ"))

at(17)

q(29, "Surface Chemistry",
  p(img(29, 17, (170, 115, 470, 352), "graph of log(x/m) against log p: a straight line of slope 1 with intercept 0.602 on the log(x/m) axis", level=215),
    "If the initial pressure of a gas is 0.03 atm, the mass of the gas adsorbed per gram of the adsorbent is __________ \\(\\times 10^{-2}\\) g."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\left(\frac{x}{m}\right) = K P^{1/n}\)",
    r"\(\log\left(\frac{x}{m}\right) = \log K + \frac{1}{n}\log P\)",
    r"Intercept \(\log K = 0.602 = \log 4\), so \(K = 4\)",
    r"Slope \(\Rightarrow \frac{1}{n} = 1\), so \(n = 1\)",
    r"so \(\left(\frac{x}{m}\right) = 4(0.03) = 0.12 = 12 \times 10^{-2}\)"),
  note="The source's question text before the graph (the statement introducing the graph) is cut off at the top of the page; only the graph and the final sentence are printed.")

q(30, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"0.25 g of an organic compound containing chlorine gave 0.40 g of silver chloride in Carius estimation. The percentage of chlorine present in the compound is __________. [in nearest integer]",
    r"(Given: Molar mass of Ag is 108 g mol\(^{-1}\) and that of Cl is 35.5 g mol\(^{-1}\))"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Organic compound (containing chlorine, 0.25 gram) \(\xrightarrow{AgNO_3}\) AgCl (0.4 gram)",
    r"Mole of AgCl \(= \left(\frac{0.4}{143.5}\right)\)",
    r"\(w_{Cl} = \left(\frac{0.4}{143.5}\right) \times 35.5\)",
    r"% of Cl \(= \left[\frac{0.4}{143.5} \times 35.5\right] \times \frac{100}{0.25} = 39.58 \approx 40\)"))

paper.save()
