"""JEE Advanced 2024 Paper 1, Chemistry (Q1 - Q17 as printed), from Resonance's questions-and-solutions PDF (answers from the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "States of Matter",
  p(r"A closed vessel contains 10 g of an ideal gas X at 300 K, which exerts 2 atm pressure. At the same temperature, 80 g of another ideal gas Y is added to it and the pressure becomes 6 atm. The ratio of root mean square velocities of X and Y at 300 K is"),
  opts(r"\(2\sqrt{2} : \sqrt{3}\)", r"\(2\sqrt{2} : 1\)", r"\(1 : 2\)", r"\(2 : 1\)"),
  ["D"],
  p(r"Given: \(W_X = 10\) g, \(P_X = 2\) atm, \(W_Y = 80\) g",
    r"\(P_Y = P_{total} - P_X = 6 - 2 = 4\) atm",
    r"As \(v_{rms} = \sqrt{\frac{3RT}{M}}\), \(\frac{(v_{rms})_X}{(v_{rms})_Y} = \sqrt{\frac{M_Y}{M_X}}\) \(\quad\ldots(1)\)",
    r"Volume and temperature remain the same, so from \(PV = nRT\):",
    r"\(P_XV = \frac{W_X}{M_X}RT\) \(\quad\ldots(2)\)",
    r"\(P_YV = \frac{W_Y}{M_Y}RT\) \(\quad\ldots(3)\)",
    r"From (1), (2) and (3): \(\frac{(v_{rms})_X}{(v_{rms})_Y} = \sqrt{\frac{W_Y}{P_Y}\cdot\frac{P_X}{W_X}} = \sqrt{\frac{80}{4}\times\frac{2}{10}} = \sqrt{4} = \frac{2}{1} = 2 : 1\)"))

q(2, "The p-Block Elements",
  p(r"At room temperature, disproportionation of an aqueous solution of <i>in situ</i> generated nitrous acid (\(\mathrm{HNO_2}\)) gives the species"),
  opts(r"\(\mathrm{H_3O^+}\), \(\mathrm{NO_3^-}\) and NO", r"\(\mathrm{H_3O^+}\), \(\mathrm{NO_3^-}\) and \(\mathrm{NO_2}\)",
       r"\(\mathrm{H_3O^+}\), \(\mathrm{NO^-}\) and \(\mathrm{NO_2}\)", r"\(\mathrm{H_3O^+}\), \(\mathrm{NO_3^-}\) and \(\mathrm{N_2O}\)"),
  ["A"],
  p(r"\(\mathrm{HNO_2(aq) \rightarrow HNO_3 + NO + H_2O}\), or in ionic form \(\mathrm{NO_2^- \rightarrow NO_3^- + H_3O^+ + NO}\)",
    r"\(\mathrm{HNO_2}\) is unstable and undergoes disproportionation as above."))

at(4)

q(3, "Biomolecules",
  p("Aspartame, an artificial sweetener, is a dipeptide aspartyl phenylalanine methyl ester. The structure of aspartame is",
    img(3, 20, (300, 175, 940, 390), "structures of phenylalanine and aspartic acid given as reference", src="key")),
  opts(img(3, 20, (260, 445, 520, 565), "option A: dipeptide drawn with the aspartic acid unit joined through its side-chain carbonyl to the amide nitrogen of the phenylalanine methyl ester", src="key"),
       img(3, 20, (720, 445, 970, 605), "option B: aspartic acid unit joined through its alpha carboxyl group (CO-NH) to phenylalanine methyl ester", src="key"),
       img(3, 20, (270, 630, 510, 785), "option C: phenylalanine unit acylated by the amino group side with aspartic acid methyl ester, free carboxylic acid on the aspartate side chain", src="key"),
       img(3, 20, (720, 630, 970, 790), "option D: aspartic acid side-chain methyl ester joined to free phenylalanine carboxylic acid", src="key")),
  ["B"],
  p(r"In the given dipeptide the parent amino acid is phenylalanine (it carries the methyl ester).",
    img(3, 4, (100, 790, 1010, 1290), "aspartic acid plus phenylalanine methyl ester giving the dipeptide aspartame (shown in two drawings)")))

at(5)

q(4, "Coordination Compounds",
  p(r"Among the following options, select the option in which each complex in <b>Set-I</b> shows geometrical isomerism and the two complexes in <b>Set-II</b> are ionization isomers of each other.",
    r"[en = \(\mathrm{H_2NCH_2CH_2NH_2}\)]"),
  opts("<br>".join([r"<b>Set-I</b>: \(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[PdCl_2(PPh_3)_2]}\)", r"<b>Set-II</b>: \(\mathrm{[Co(NH_3)_5Cl]SO_4}\) and \(\mathrm{[Co(NH_3)_5(SO_4)]Cl}\)"]),
       "<br>".join([r"<b>Set-I</b>: \(\mathrm{[Co(en)(NH_3)_2Cl_2]}\) and \(\mathrm{[PdCl_2(PPh_3)_2]}\)", r"<b>Set-II</b>: \(\mathrm{[Co(NH_3)_6][Cr(CN)_6]}\) and \(\mathrm{[Cr(NH_3)_6][Co(CN)_6]}\)"]),
       "<br>".join([r"<b>Set-I</b>: \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\) and \(\mathrm{[Co(en)_2Cl_2]}\)", r"<b>Set-II</b>: \(\mathrm{[Co(NH_3)_5Cl]SO_4}\) and \(\mathrm{[Co(NH_3)_5(SO_4)]Cl}\)"]),
       "<br>".join([r"<b>Set-I</b>: \(\mathrm{[Cr(NH_3)_5Cl]Cl_2}\) and \(\mathrm{[Co(en)(NH_3)_2Cl_2]}\)", r"<b>Set-II</b>: \(\mathrm{[Cr(H_2O)_6]Cl_3}\) and \(\mathrm{[Cr(H_2O)_5Cl]Cl_2{\cdot}H_2O}\)"])),
  ["C"],
  p(r"<b>Set-I</b>: \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\) and \(\mathrm{[Co(en)_2Cl_2]}\)",
    r"(i) \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\) is of type \([Ma_3b_3]\) and shows two geometrical isomers, fac and mer.",
    r"(ii) \(\mathrm{[Co(en)_2Cl_2]}\) is of type \([M(AA)_2a_2]\) and shows two geometrical isomers, cis and trans.",
    r"<b>Set-II</b>: \(\mathrm{[Co(NH_3)_5Cl]SO_4}\) and \(\mathrm{[Co(NH_3)_5(SO_4)]Cl}\) exhibit ionisation isomerism."))

q(5, "Structure of Atom",
  p(r"Among the following, the correct statement(s) for electrons in an atom is(are)"),
  opts("Uncertainty principle rules out the existence of definite paths for electrons.",
       "The energy of an electron in 2s orbital of an atom is lower than the energy of an electron that is infinitely far away from the nucleus.",
       "According to Bohr's model, the most negative energy value for an electron is given by n = 1, which corresponds to the most stable orbit.",
       "According to Bohr's model, the magnitude of velocity of electrons increases with increase in values of n."),
  ["A", "B", "C"],
  p("(A) Uncertainty principle rules out the existence of definite paths or trajectories of electrons and other similar particles. So, option (A) is correct.",
    "(B) A shell or orbit nearer to the nucleus has less energy than one far away. So, option (B) is also correct.",
    r"(C) \(E = -13.6\,\frac{Z^2}{n^2}\) eV/atom. So, \(n = 1\) has the most negative energy. So, option (C) is also correct.",
    r"(D) \(v = v_0 \times \frac{Z}{n}\). When \(n\) increases, the velocity decreases. So, option (D) is incorrect."),
  multi=True)

at(6)

q(6, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Reaction of <i>iso</i>-propylbenzene with \(\mathrm{O_2}\) followed by the treatment with \(\mathrm{H_3O^+}\) forms phenol and a by-product <b>P</b>. Reaction of <b>P</b> with 3 equivalents of \(\mathrm{Cl_2}\) gives compound <b>Q</b>. Treatment of <b>Q</b> with \(\mathrm{Ca(OH)_2}\) produces compound <b>R</b> and calcium salt <b>S</b>.",
    r"The correct statement(s) regarding <b>P</b>, <b>Q</b>, <b>R</b> and <b>S</b> is(are)"),
  opts("Reaction of <b>P</b> with <b>R</b> in the presence of KOH followed by acidification gives " +
         img(6, 22, (230, 310, 350, 385), "2-methyl-1,1,1-trichloropropan-2-ol: a carbon bearing OH, CCl3 and two CH3 groups", src="key"),
       r"Reaction of <b>R</b> with \(\mathrm{O_2}\) in the presence of light gives phosgene gas",
       r"<b>Q</b> reacts with aqueous NaOH to produce \(\mathrm{Cl_3CCH_2OH}\) and \(\mathrm{Cl_3CCOONa}\)",
       r"<b>S</b> on heating gives <b>P</b>"),
  ["A", "B", "D"],
  p(img(6, 6, (100, 690, 1000, 1370), "reaction scheme: isopropylbenzene gives phenol and acetone (P); P with 3 eq Cl2 gives CCl3COCH3 (Q); Q with Ca(OH)2 gives CHCl3 (R) and calcium acetate (S); then the reactions of options A to D")),
  multi=True)

at(7)

q(7, "Chemical Bonding and Molecular Structure",
  p("The option(s) in which at least three molecules follow Octet Rule is(are)"),
  opts(r"\(\mathrm{CO_2}\), \(\mathrm{C_2H_4}\), NO and HCl", r"\(\mathrm{NO_2}\), \(\mathrm{O_3}\), HCl and \(\mathrm{H_2SO_4}\)",
       r"\(\mathrm{BCl_3}\), NO, \(\mathrm{NO_2}\) and \(\mathrm{H_2SO_4}\)", r"\(\mathrm{CO_2}\), \(\mathrm{BCl_3}\), \(\mathrm{O_3}\) and \(\mathrm{C_2H_4}\)"),
  ["A", "D"],
  p(r"(A) \(\mathrm{CO_2}\), \(\mathrm{C_2H_4}\) and HCl follow the octet rule; NO (odd-electron molecule) does not.",
    r"(D) \(\mathrm{CO_2}\), \(\mathrm{O_3}\) and \(\mathrm{C_2H_4}\) follow the octet rule; \(\mathrm{BCl_3}\) does not.",
    img(7, 7, (230, 240, 700, 540), "Lewis structures of CO2, C2H4, NO and HCl, and of CO2, BCl3, O3 and C2H4")),
  multi=True)

q(8, "Thermodynamics",
  p(r"Consider the following volume&minus;temperature (V&minus;T) diagram for the expansion of 5 moles of an ideal monoatomic gas.",
    img(8, 23, (380, 650, 830, 1005), "V-T diagram: X at 335 K and 10 L, Y at 335 K and 20 L (vertical line up), Z at 415 K and 20 L (horizontal line to the right)", src="key"),
    r"Considering only P-V work is involved, the total change in enthalpy (in Joule) for the transformation of state in the sequence X\(\rightarrow\)Y\(\rightarrow\)Z is ______.",
    r"[Use the given data: Molar heat capacity of the gas for the given temperature range, \(C_{V,m}\) = 12 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup> and gas constant, R = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>]"),
  [],
  {"value": 8120, "tolerance": 0},
  p(r"X \(\rightarrow\) Y is an isothermal process and for an ideal gas \(\Delta H = 0\).",
    r"Y \(\rightarrow\) Z is an isochoric process:",
    r"\(\Delta U = nC_{V,m}(T_2 - T_1) = 5 \times 12 \times (415 - 335) = 4800\) J",
    r"\(\Delta H = \Delta U + \Delta(PV) = \Delta U + nR\Delta T = 4800 + 5 \times 8.3 \times (415 - 335) = 8120\) J"),
  status="NEEDS_REVIEW",
  note="The official final key accepts three answers: 8000 OR 8120 OR 8300 (8120 is the value from the standard working, so it is entered here). Decide whether 8000 and 8300 should also be accepted.")

at(8)

q(9, "Chemical Kinetics",
  p(r"Consider the following reaction,",
    r"\(\mathrm{2H_2(g) + 2NO(g) \rightarrow N_2(g) + 2H_2O(g)}\)",
    "which follows the mechanism given below:",
    r"\(\mathrm{2NO(g)} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \mathrm{N_2O_2(g)}\) (fast equilibrium)",
    r"\(\mathrm{N_2O_2(g) + H_2(g)} \overset{k_2}{\rightarrow} \mathrm{N_2O(g) + H_2O(g)}\) (slow reaction)",
    r"\(\mathrm{N_2O(g) + H_2(g)} \overset{k_3}{\rightarrow} \mathrm{N_2(g) + H_2O(g)}\) (fast reaction)",
    "The order of the reaction is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Rate of reaction (according to the slowest step): \(r = k_2[\mathrm{N_2O_2}][\mathrm{H_2}]\) \(\quad\ldots(1)\)",
    r"For the intermediate \(\mathrm{N_2O_2}\): \(\frac{k_1}{k_{-1}} = \frac{[\mathrm{N_2O_2}]}{[\mathrm{NO}]^2}\), so \([\mathrm{N_2O_2}] = \frac{k_1}{k_{-1}}[\mathrm{NO}]^2\) \(\quad\ldots(2)\)",
    r"From (1) and (2): \(r = \frac{k_2k_1}{k_{-1}}[\mathrm{NO}]^2[\mathrm{H_2}]\)",
    r"Overall order of reaction \(= 2 + 1 = 3\)"))

q(10, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Complete reaction of acetaldehyde with excess formaldehyde, upon heating with conc. NaOH solution, gives <b>P</b> and <b>Q</b>. Compound <b>P</b> does not give Tollens' test, whereas <b>Q</b> on acidification gives positive Tollens' test. Treatment of <b>P</b> with excess cyclohexanone in the presence of catalytic amount of p-toluenesulfonic acid (PTSA) gives product <b>R</b>.",
    r"Sum of the number of methylene groups (\(\mathrm{-CH_2-}\)) and oxygen atoms in <b>R</b> is ______."),
  [],
  {"value": 18, "tolerance": 0},
  p(img(10, 8, (170, 960, 1060, 1260), "acetaldehyde with excess formaldehyde and NaOH gives pentaerythritol (P) and sodium formate (Q); Q on acidification gives HCOOH which gives a silver mirror; P with cyclohexanone and PTSA gives the bis-ketal R"),
    "Number of O atoms in <b>R</b> is 4; number of \\(\\mathrm{-CH_2-}\\) in <b>R</b> is 14; sum = 18."))

q(11, "Coordination Compounds",
  p(r"Among \(\mathrm{V(CO)_6}\), \(\mathrm{Cr(CO)_5}\), \(\mathrm{Cu(CO)_3}\), \(\mathrm{Mn(CO)_5}\), \(\mathrm{Fe(CO)_5}\), \(\mathrm{[Co(CO)_3]^{3-}}\), \(\mathrm{[Cr(CO)_4]^{4-}}\), and \(\mathrm{Ir(CO)_3}\), the total number of species isoelectronic with \(\mathrm{Ni(CO)_4}\) is ______.",
    "[Given, atomic number: V = 23, Cr = 24, Mn = 25, Fe = 26, Co = 27, Ni = 28, Cu = 29, Ir = 77]"),
  [],
  {"value": 3, "tolerance": 0},
  None,
  note="Resonance's answer: 1 (it compares total electron counts and finds only [Cr(CO)4]4-). The official key gives 3, counting valence (metal d plus ligand) electrons: Fe(CO)5, [Co(CO)3]3- and [Cr(CO)4]4- all have 18, like Ni(CO)4. Resonance's solution is therefore left out.")

at(9)

q(12, "Chemistry in Everyday Life",
  p("In the following reaction sequence, the major product <b>P</b> is formed.",
    img(12, 25, (425, 150, 775, 270), "terminal alkyne HC&#8801;C-(CH2)15-CO2Et treated with (i) Hg2+, H3O+ (ii) Zn-Hg/HCl (iii) H3O+, heat gives P", src="key"),
    r"Glycerol reacts completely with excess <b>P</b> in the presence of an acid catalyst to form <b>Q</b>. Reaction of <b>Q</b> with excess NaOH followed by the treatment with \(\mathrm{CaCl_2}\) yields Ca-soap <b>R</b>, quantitatively.",
    "Starting with one mole of <b>Q</b>, the amount of <b>R</b> produced in gram is ______.",
    "[Given, atomic weight: H = 1, C = 12, N = 14, O = 16, Na = 23, Cl = 35, Ca = 40]"),
  [],
  {"value": 909, "tolerance": 0},
  p(img(12, 9, (190, 680, 850, 1180), "sequence: hydration, Clemmensen reduction and ester hydrolysis give stearic acid CH3(CH2)16COOH (P); with glycerol gives the triglyceride Q; saponification with excess NaOH and then CaCl2 gives calcium stearate"),
    r"Molar mass of calcium stearate \(= 606\) g/mol; one mole of Q gives 3 mol of soap, i.e. 1.5 mol of \(\mathrm{(C_{17}H_{35}COO)_2Ca}\).",
    r"Weight of Ca-soap \(= 606 \times 1.5 = 909\) g"))

q(13, "Coordination Compounds",
  p(r"Among the following complexes, the total number of diamagnetic species is ______.",
    r"\(\mathrm{[Mn(NH_3)_6]^{3+}}\), \(\mathrm{[MnCl_6]^{3-}}\), \(\mathrm{[FeF_6]^{3-}}\), \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[Fe(NH_3)_6]^{3+}}\) and \(\mathrm{[Co(en)_3]^{3+}}\)",
    r"[Given, atomic number: Mn = 25, Fe = 26, Co = 27; en = \(\mathrm{H_2NCH_2CH_2NH_2}\)]"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{[Co(en)_3]^{3+}}\) is diamagnetic (low-spin \(d^6\), no unpaired electrons). Only 1 complex is diamagnetic."))

at(10)

q(14, "Electrochemistry",
  p("In a conductometric titration, small volume of titrant of higher concentration is added stepwise to a larger volume of titrate of much lower concentration, and the conductance is measured after each addition.",
    r"The limiting ionic conductivity (\(\Lambda_0\)) values (in mS m<sup>2</sup> mol<sup>&minus;1</sup>) for different ions in aqueous solutions are given below:",
    '<table border="1" cellpadding="4"><tr><th>Ions</th><td>\\(\\mathrm{Ag^+}\\)</td><td>\\(\\mathrm{K^+}\\)</td><td>\\(\\mathrm{Na^+}\\)</td><td>\\(\\mathrm{H^+}\\)</td><td>\\(\\mathrm{NO_3^-}\\)</td><td>\\(\\mathrm{Cl^-}\\)</td><td>\\(\\mathrm{SO_4^{2-}}\\)</td><td>\\(\\mathrm{OH^-}\\)</td><td>\\(\\mathrm{CH_3COO^-}\\)</td></tr>'
    '<tr><th>\\(\\Lambda_0\\)</th><td>6.2</td><td>7.4</td><td>5.0</td><td>35.0</td><td>7.2</td><td>7.6</td><td>16.0</td><td>19.9</td><td>4.1</td></tr></table>',
    r"For different combinations of titrates and titrants given in List-I, the graphs of 'conductance' versus 'volume of titrant' are given in List-II. Match each entry in List-I with the appropriate entry in List-II and choose the correct option.",
    r"<b>List-I</b>",
    r"(P) Titrate: KCl; Titrant: \(\mathrm{AgNO_3}\)",
    r"(Q) Titrate: \(\mathrm{AgNO_3}\); Titrant: KCl",
    r"(R) Titrate: NaOH; Titrant: HCl",
    r"(S) Titrate: NaOH; Titrant: \(\mathrm{CH_3COOH}\)",
    r"<b>List-II</b>",
    "(1) " + img(14, 27, (740, 610, 930, 760), "graph 1: conductance falls slightly to a shallow minimum, rises gently, then rises steeply", src="key"),
    "(2) " + img(14, 27, (740, 770, 930, 915), "graph 2: conductance falls linearly to a minimum, then rises steeply", src="key"),
    "(3) " + img(14, 27, (740, 925, 930, 1070), "graph 3: conductance falls slightly to a minimum, then rises", src="key"),
    "(4) " + img(14, 27, (740, 1085, 930, 1230), "graph 4: conductance rises gently, then rises steeply", src="key"),
    "(5) " + img(14, 27, (740, 1245, 930, 1390), "graph 5: conductance falls linearly, then stays constant", src="key")),
  opts("P-4, Q-3, R-2, S-5", "P-2, Q-4, R-3, S-1", "P-3, Q-4, R-2, S-5", "P-4, Q-3, R-2, S-1"),
  ["C"],
  p(r"(P) \(\mathrm{KCl + AgNO_3 \rightarrow AgCl\downarrow + KNO_3}\): \(\mathrm{Cl^-}\) is replaced by \(\mathrm{NO_3^-}\). Since \(\Lambda_0\) of \(\mathrm{Cl^-}\) is greater than that of \(\mathrm{NO_3^-}\), the conductance first decreases and, after the equivalence point, increases. P \(\rightarrow\) 3.",
    r"(Q) \(\mathrm{AgNO_3 + KCl \rightarrow AgCl\downarrow + KNO_3}\): \(\mathrm{Ag^+}\) is replaced by \(\mathrm{K^+}\). The conductance first increases slightly and then increases further. Q \(\rightarrow\) 4.",
    r"(R) \(\mathrm{NaOH + HCl \rightarrow NaCl + H_2O}\): \(\mathrm{OH^-}\) is replaced by \(\mathrm{Cl^-}\). The conductance first decreases and then increases. R \(\rightarrow\) 2.",
    r"(S) \(\mathrm{NaOH + CH_3COOH \rightarrow CH_3COONa + H_2O}\): \(\mathrm{OH^-}\) is replaced by \(\mathrm{CH_3COO^-}\). The conductance first decreases and then becomes almost constant due to buffer formation. S \(\rightarrow\) 5."))

at(11)

q(15, "Chemical Bonding and Molecular Structure",
  p("Based on VSEPR model, match the xenon compounds given in <b>List-I</b> with the corresponding geometries and the number of lone pairs on xenon given in <b>List-II</b> and choose the correct option.",
    "<b>List-I</b>",
    r"(P) \(\mathrm{XeF_2}\)", r"(Q) \(\mathrm{XeF_4}\)", r"(R) \(\mathrm{XeO_3}\)", r"(S) \(\mathrm{XeO_3F_2}\)",
    "<b>List-II</b>",
    "(1) Trigonal bipyramidal and two lone pair of electrons",
    "(2) Tetrahedral and one lone pair of electrons",
    "(3) Octahedral and two lone pair of electrons",
    "(4) Trigonal bipyramidal and no lone pair of electrons",
    "(5) Trigonal bipyramidal and three lone pair of electrons"),
  opts("P-5, Q-2, R-3, S-1", "P-5, Q-3, R-2, S-4", "P-4, Q-3, R-2, S-1", "P-4, Q-2, R-5, S-3"),
  ["B"],
  None)

_q16_stem = p("<b>List-I</b> contains various reaction sequences and <b>List-II</b> contains the possible products. Match each entry in <b>List-I</b> with the appropriate entry in <b>List-II</b> and choose the correct option.",
              "<b>List-I</b>",
              "(P) " + img(16, 29, (190, 270, 590, 450), "P: cyclohexene with (i) O3, Zn (ii) aq. NaOH, heat (iii) ethylene glycol, PTSA (iv) BH3 then H2O2, NaOH (v) H3O+ (vi) NaBH4", src="key"),
              "(Q) " + img(16, 29, (190, 490, 640, 665), "Q: 1-methylcyclohexene with (i) O3, Zn (ii) aq. NaOH, heat (iii) ethylene glycol, PTSA (iv) BH3 then H2O2, NaOH (v) H3O+ (vi) NaBH4", src="key"),
              "(R) " + img(16, 29, (190, 705, 640, 840), "R: 2-methylcyclopent-2-en-1-one with (i) ethylene glycol, PTSA (ii) Hg(OAc)2, H2O then NaBH4 (iii) H3O+ (iv) NaBH4", src="key"),
              "(S) " + img(16, 29, (190, 880, 580, 1020), "S: 2-methylcyclopent-2-en-1-one with (i) ethylene glycol, PTSA (ii) BH3 then H2O2, NaOH (iii) H3O+ (iv) NaBH4", src="key"),
              "<b>List-II</b>",
              "(1) " + img(16, 29, (885, 270, 1010, 385), "product 1: cyclopentane with OH, CH3 and OH on three adjacent ring carbons (1,3-diol, methyl between)", src="key"),
              "(2) " + img(16, 29, (880, 485, 1015, 595), "product 2: cyclopentane with CH2OH, CH3 and OH substituents", src="key"),
              "(3) " + img(16, 29, (885, 705, 1010, 795), "product 3: cyclopentane with CH2OH and OH on adjacent-and-next ring positions", src="key"),
              "(4) " + img(16, 29, (890, 880, 1005, 975), "product 4: cyclopentane with OH on one carbon and CH3 and OH on the next carbon", src="key"),
              "(5) " + img(16, 29, (885, 1060, 1010, 1180), "product 5: cyclopentane with a CH(CH3)OH side chain and a ring OH", src="key"))

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  _q16_stem,
  opts("P-3, Q-5, R-4, S-1", "P-3, Q-2, R-4, S-1", "P-3, Q-5, R-1, S-4", "P-5, Q-2, R-4, S-1"),
  ["A"],
  p(img(16, 12, (240, 485, 950, 995), "P: ozonolysis gives hexanedial, aldol condensation gives cyclopentene carbaldehyde, ketal protection, hydroboration-oxidation, deprotection and NaBH4 reduction give product 3"),
    img(16, 12, (240, 1030, 900, 1340), "Q: ozonolysis and aldol condensation give 1-acetylcyclopentene, ketal protection, hydroboration-oxidation, deprotection and NaBH4 give product 5"),
    img(16, 13, (240, 100, 700, 445), "R: ketal protection, oxymercuration-demercuration, deprotection and NaBH4 give product 4"),
    img(16, 13, (240, 460, 700, 790), "S: ketal protection, hydroboration-oxidation, deprotection and NaBH4 give product 1")))

at(13)

q(17, "Alcohols, Phenols and Ethers",
  p("<b>List-I</b> contains various reaction sequences and <b>List-II</b> contains different phenolic compounds. Match each entry in <b>List-I</b> with the appropriate entry in <b>List-II</b> and choose the correct option.",
    "<b>List-I</b>",
    "(P) " + img(17, 30, (195, 295, 525, 400), "P: benzenesulfonic acid with (i) molten NaOH, H3O+ (ii) conc. HNO3", src="key"),
    "(Q) " + img(17, 30, (195, 455, 615, 625), "Q: nitrobenzene with (i) conc. HNO3/conc. H2SO4 (ii) Sn/HCl (iii) NaNO2/HCl, 0-5 C (iv) H2O (v) conc. HNO3/conc. H2SO4", src="key"),
    "(R) " + img(17, 30, (195, 665, 465, 775), "R: resorcinol with (i) conc. H2SO4 (ii) conc. HNO3 (iii) H3O+, heat", src="key"),
    "(S) " + img(17, 30, (195, 850, 630, 1045), "S: toluene with (i) KMnO4/KOH then H3O+ (ii) conc. HNO3/conc. H2SO4, heat (iii) SOCl2 then NH3 (iv) Br2, NaOH (v) NaNO2/HCl, 0-5 C (vi) H2O", src="key"),
    "<b>List-II</b>",
    "(1) " + img(17, 30, (840, 300, 1000, 415), "3,5-dinitrophenol", src="key"),
    "(2) " + img(17, 30, (860, 455, 980, 600), "2,4-dinitrophenol", src="key"),
    "(3) " + img(17, 30, (840, 665, 1000, 810), "2,4,6-trinitrophenol (picric acid)", src="key"),
    "(4) " + img(17, 30, (860, 850, 980, 960), "2-nitroresorcinol: a benzene ring with two OH groups meta to each other and a NO2 group between them", src="key"),
    "(5) " + img(17, 30, (840, 1075, 1000, 1215), "2,4,6-trinitroresorcinol (styphnic acid): ring with two meta OH groups and three NO2 groups", src="key")),
  opts("P-2, Q-3, R-4, S-5", "P-2, Q-3, R-5, S-1", "P-3, Q-5, R-4, S-1", "P-3, Q-2, R-5, S-4"),
  ["C"],
  p(img(17, 14, (200, 500, 760, 700), "P: sulfonic acid fusion with NaOH gives phenol, then conc. HNO3 gives picric acid (3)"),
    img(17, 14, (170, 700, 830, 1070), "Q: nitration gives m-dinitrobenzene, Sn/HCl gives m-phenylenediamine, diazotisation and H2O give resorcinol, then nitration gives styphnic acid (5)"),
    img(17, 14, (170, 1080, 620, 1240), "R: sulfonation, nitration and desulfonation of resorcinol give the 2-nitro compound (4)"),
    img(17, 15, (170, 100, 920, 650), "S: oxidation to benzoic acid, dinitration, acid chloride, amide, Hofmann bromamide, diazotisation and hydrolysis give 3,5-dinitrophenol (1)")))

paper.save()
