"""25 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Structure of Atom",
  p("The minimum energy that must be possessed by photons in order to produce the photoelectric effect with platinum metal is:",
    r"[Given: The threshold frequency of platinum is \(1.3 \times 10^{15}\ \mathrm{s^{-1}}\) and \(h = 6.6 \times 10^{-34}\) J s.]"),
  opts(r"\(3.21 \times 10^{-14}\) J", r"\(6.24 \times 10^{-16}\) J", r"\(8.58 \times 10^{-19}\) J", r"\(9.76 \times 10^{-20}\) J"),
  ["C"],
  p(r"\(E = E_0 + KE\)",
    r"For minimum energy \(E = E_0\)",
    r"\(E = \left(\frac{hc}{\lambda}\right) = h\nu\)",
    r"\(= 6.6 \times 10^{-34} \times 1.3 \times 10^{+15}\)",
    r"\(= 8.58 \times 10^{-19}\) J"))

q(2, "Thermodynamics",
  p(r"At 25\(^\circ\)C and 1 atm pressure, the enthalpy of combustion of benzene (l) and acetylene (g) are \(-3268\ \mathrm{kJ\ mol^{-1}}\) and \(-1300\ \mathrm{kJ\ mol^{-1}}\), respectively. The change in enthalpy for the reaction \(\mathrm{3\,C_2H_2(g) \to C_6H_6(l)}\), is"),
  opts(r"\(+324\ \mathrm{kJ\ mol^{-1}}\)", r"\(+632\ \mathrm{kJ\ mol^{-1}}\)", r"\(-632\ \mathrm{kJ\ mol^{-1}}\)", r"\(-732\ \mathrm{kJ\ mol^{-1}}\)"),
  ["C"],
  p(r"\(\Delta H_r = (\Delta H_C)_{reactant} - (\Delta H_C)_{product}\)",
    r"\(= 3[\Delta H_C(\mathrm{C_2H_2, g})] - [\Delta H_C(\mathrm{C_6H_6, \ell})]\)",
    r"\(= 3 \times (-1300) - (-3268)\)",
    r"\(= -3900 + 3268 = -632\) kJ/mole"))

at(3)

q(3, "Solutions",
  p("Solute A associates in water. When 0.7 g of solute A is dissolved in 42.0 g of water, it depresses the freezing point by 0.2 °C. The percentage association of solute A in water, is :",
    r"[Given: Molar mass of A = 93 g \(\mathrm{mol^{-1}}\). Molal depression constant of water is 1.86 K kg \(\mathrm{mol^{-1}}\).]"),
  opts("50%", "60%", "70%", "80%"),
  ["D"],
  p(r"\(\Delta T_f = i[K_f \times m]\)",
    r"\(2.0 = i\left[1.86 \times \frac{7 \times 1000}{93 \times 42}\right]\)",
    r"\(2.0 = i[3.33]\)",
    r"\(i = 0.6\)",
    r"\(i = 1 + \left[\frac{1}{n} - 1\right]\beta\)",
    r"\(0.6 = 1 + \left[\frac{1}{2} - 1\right]\beta\)",
    r"\(\beta = 0.8\)",
    r"\(\%\beta = 80\)"),
  note="The working uses 2.0 for the depression (the question says 0.2 °C) and 7 for the mass (the question says 0.7 g); the two slips cancel, giving the same i = 0.6. The answer D is unaffected.")

q(4, "Equilibrium",
  p(r"The \(K_{sp}\) for bismuth sulphide (\(\mathrm{Bi_2S_3}\)) is \(1.08 \times 10^{-73}\). The solubility of \(\mathrm{Bi_2S_3}\) in \(\mathrm{mol\ L^{-1}}\) at 298 K is"),
  opts(r"\(1.0 \times 10^{-15}\)", r"\(2.7 \times 10^{-12}\)", r"\(3.2 \times 10^{-10}\)", r"\(4.2 \times 10^{-8}\)"),
  ["A"],
  p(r"\(\mathrm{Bi_2S_3(s) \rightleftharpoons 2Bi^{3+} + 3S^{2-}}\)",
    r"Concentrations: \(2S\) and \(3S\)",
    r"\(K_{sp}(\mathrm{Bi_2S_3}) = (2S)^2 (3S)^3 = (2)^2 (3)^3 (S)^5\)",
    r"\(1.08 \times 10^{-73} = 4 \times 27 (S)^5\)",
    r"\(108 \times 10^{-75} = 108 (S)^5\)",
    r"\(S = 1 \times 10^{-15}\)"),
  note="The source prints the sulphide ion as 3s^2- (lower-case s) in the working; corrected to S.")

at(4)

q(5, "Biomolecules",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I</strong>", "A. Zymase", "B. Diastase", "C. Urease", "D. Pepsin",
    "<strong>List II</strong>", "I. Stomach", "II. Yeast", "III. Malt", "IV. Soyabean",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-II, C-I, D-IV"),
  ["B"],
  None)

q(6, "Classification of Elements and Periodicity in Properties",
  p("The correct order of electron gain enthalpies of Cl, F, Te and Po is"),
  opts(r"\(1.0 \times 10^{-15}\)", r"\(2.7 \times 10^{-12}\)", r"\(3.2 \times 10^{-10}\)", r"\(4.2 \times 10^{-8}\)"),
  ["B"],
  p(r"Electron gain enthalpies (kJ \(\mathrm{mol^{-1}}\)): F \(-328\); Cl \(-349\); Te \(-190\); Po \(-174\)."),
  status="NEEDS_REVIEW",
  note="Options missing: the source prints Question 4's numerical options (1.0 x 10^-15 ... 4.2 x 10^-8) under this question, so the real options are not available. To finish: copy the four orders from the official paper (25 Jun 2022 Shift 2, Chemistry Q6) and set the answer to the option that reads Po < Te < F < Cl (Cl most negative, then F, Te, Po), which is what the working's values (F -328, Cl -349, Te -190, Po -174 kJ/mol) give; the key says this is option B.")

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements.",
    "Statement I: During electrolytic refining, blister copper deposits precious metals.",
    "Statement II: In the process of obtaining pure copper by electrolysis method, copper blister is used to make the anode.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both Statement I and Statement II are <strong>true</strong>.",
       "Both Statement I and Statement II are <strong>false</strong>.",
       "Statement I is <strong>true</strong> but Statement II is <strong>false</strong>.",
       "Statement I is <strong>false</strong> but Statement II is <strong>true</strong>."),
  ["A"],
  p(r"Impure Cu obtained from ores is converted to pure Cu in an electrolyte cell that the impure copper as the anode an pure copper as the cathode. The electrolyte is an aqueous solution of \(\mathrm{CuSO_4}\). At the impure Cu anode, Cu is oxidized along with the more easily oxidized metallic impurities such as Zn and Fe. The less easily oxidized impurities such as Ag, Au, and Pt fall to the bottom of the cell as anode mud, which is reprocessed to recover the precious metals. At the pure Cu cathode, \(\mathrm{Cu^{2+}}\) ions get reduced to pure copper metal",
    r"Anode (oxidation) : \(\mathrm{M(s) \longrightarrow M^{2+}(aq) + 2e^-}\) (M = Cu, Zn, Fe)",
    r"Cathode (reduction) : \(\mathrm{Cu^{2+}(aq) + 2e^- \longrightarrow Cu(s)}\)",
    "Thus, the net cell reaction simply involves transfer of Cu metal from the impure anode to the pure cathode, Cu obtained by this process is 99.95% pure."))

q(8, "Equilibrium",
  p("Given below are two statements one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong> :",
    r"<strong>Assertion A</strong> : The amphoteric nature of water is explained by using Lewis acid/base concept.",
    r"<strong>Reason R</strong> : Water acts as an acid with \(\mathrm{NH_3}\) and as a base with \(\mathrm{H_2S}\).",
    "In the light of the above statements choose the <em>correct</em> answer from the options given below :"),
  opts("Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is <strong>NOT</strong> the correct explanation of <strong>A</strong>.",
       "<strong>A</strong> is true but <strong>R</strong> is false.",
       "<strong>A</strong> is false but <strong>R</strong> is true."),
  ["D"],
  p("According to Lewis concept water act as Base."))

at(6)

q(9, "Electrochemistry",
  p("The correct order of reduction potentials of the following pairs is",
    r"A. \(\mathrm{Cl_2/Cl^-}\)", r"B. \(\mathrm{I_2/I^-}\)", r"C. \(\mathrm{Ag^+/Ag}\)", r"D. \(\mathrm{Na^+/Na}\)", r"E. \(\mathrm{Li^+/Li}\)",
    "Choose the correct answer from the options given below."),
  opts(r"A \(\gt\) C \(\gt\) B \(\gt\) D \(\gt\) E", r"A \(\gt\) B \(\gt\) C \(\gt\) D \(\gt\) E",
       r"A \(\gt\) C \(\gt\) B \(\gt\) E \(\gt\) D", r"A \(\gt\) B \(\gt\) C \(\gt\) E \(\gt\) D"),
  ["A"],
  p(r"\(E^\circ_{\mathrm{Cl_2/Cl^-}} = 1.36\) V",
    r"\(E^\circ_{\mathrm{I_2/I^-}} = +0.54\) V",
    r"\(E^\circ_{\mathrm{Ag^+/Ag}} = 0.80\) V",
    r"\(E^\circ_{\mathrm{Na^+/Na}} = -2.71\) V",
    r"\(E^\circ_{\mathrm{Li^+/Li}} = -3.05\) V"),
  note="The working lists the potentials in the order A, B, C, D, E, which gives A > C > B > D > E, option A. The source's printed answer matches this.")

q(10, "The p-Block Elements",
  p("The number of bridged oxygen atoms present in compound B formed from the following reactions is",
    r"\(\mathrm{Pb(NO_3)_2 \xrightarrow{673\ K} A + PbO + O_2}\)",
    r"\(\mathrm{A \xrightarrow{Dimerise} B}\)"),
  opts("0", "1", "2", "3"),
  ["A"],
  p(r"\(\mathrm{2Pb(NO_3)_2 \xrightarrow[673\ K]{\Delta} 2PbO + 4NO_2 + O_2}\)",
    r"\(\mathrm{2NO_2 \xrightarrow{Dimerisation} N_2O_4}\)",
    img(10, 7, (180, 415, 380, 520), "planar structure of N2O4: two NO2 groups joined by an N-N bond of 175 pm; each N carries two O atoms, the O-N-O angle is 135 degrees and the N-O bond length is 121 pm", level=215)))

at(7)

q(11, "The d- and f-Block Elements",
  p("The metal ion (in gaseous state) with lowest spin-only magnetic moment value is"),
  opts(r"\(\mathrm{V^{2+}}\)", r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Cr^{2+}}\)", r"\(\mathrm{Fe^{2+}}\)"),
  ["B"],
  p(r"\(\mathrm{Cr^{2+}}\): \(3d^4\), 4 unpaired electrons; \(\mathrm{V^{2+}}\): \(3d^3\), 3 unpaired; \(\mathrm{Fe^{2+}}\): \(3d^6\), 4 unpaired; \(\mathrm{Ni^{2+}}\): \(3d^8\), 2 unpaired.",
    "Less is no. of unpaired electron less is magnetic moment (spin only)."))

q(12, "Environmental Chemistry",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Polluted water may have a value of BOD of the order of 17 ppm.",
    "<strong>Reason R:</strong> BOD is a measure of oxygen required to oxidise both the bio-degradable and non-biodegradable organic material in water.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       "Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       "<strong>A</strong> is correct but <strong>R</strong> is not correct.",
       "<strong>A</strong> is not correct but <strong>R</strong> is correct."),
  ["C"],
  p("The amount of BOD in the water is a measure of the amount of organic material in the water, in terms of how much oxygen will be required to break it down biologically. Clean water would have BOD value of less than 5 ppm whereas highly polluted water could have a BOD value of 17 ppm or more."))

at(8)

q(13, "Practical Chemistry",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> A mixture contains benzoic acid and napthalene. The pure benzoic acid can be separated out by the use of benzene.",
    "<strong>Reason R:</strong> Benzoic acid is soluble in hot water.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       "<strong>A</strong> is true but <strong>R</strong> is false.",
       "<strong>A</strong> is false but <strong>R</strong> is true."),
  ["D"],
  p(r"Aromatic acids are insoluble in water but soluble in aqueous \(\mathrm{NaHCO_3}\) solution or NaOH solution, due to salt formation."))

q(14, "Practical Chemistry",
  p(r"During halogen test, sodium fusion extract is boiled with concentrated \(\mathrm{HNO_3}\) to"),
  opts("remove unreacted sodium", "decompose cyanide or sulphide of sodium", "extract halogen from organic compound", "maintain the pH of extract."),
  ["B"],
  p("The sodium fusion extract is first boiled with concentrated nitric acid to decompose cyanide or sulphide of sodium formed during Lassaigne’s test. These ions would otherwise interfere with silver nitrate test for halogens."))

at(9)

q(15, "Hydrocarbons",
  p("Amongst the following, the major product of the given chemical reaction is",
    img(15, 9, (180, 300, 560, 400), "3,4-dihydro-2H-pyran, a six-membered ring with one ring oxygen and a C=C double bond next to it, treated with Br2 in CH3OH to give the major product", level=215)),
  opts(img(15, 9, (225, 410, 415, 530), "option A: tetrahydropyran ring with Br on a hashed bond on the upper carbon and OCH3 on a wedge (bold) bond on the lower carbon next to the ring oxygen", level=215),
       img(15, 9, (225, 545, 415, 670), "option B: tetrahydropyran ring with Br on a bold wedge on the upper carbon and OCH3 on a bold wedge on the lower carbon next to the ring oxygen", level=215),
       img(15, 9, (660, 410, 870, 535), "option C: tetrahydropyran ring with OCH3 on a hashed bond on the upper carbon and Br on a bold wedge on the lower carbon next to the ring oxygen", level=215),
       img(15, 9, (660, 545, 870, 670), "option D: tetrahydropyran ring with OCH3 on a bold wedge on the upper carbon and Br on a hashed bond on the lower carbon next to the ring oxygen", level=215)),
  ["A"],
  p("The reaction proceed via cyclic bromonium ion with anti addition mechanism.",
    img(15, 9, (180, 770, 800, 885), "the alkene reacts with Br+ to give a cyclic bromonium ion, which is opened by CH3OH from the opposite face to give the trans product with Br hashed on the upper carbon and OCH3 bold on the carbon next to the ring oxygen", level=215)))

q(16, "Haloalkanes and Haloarenes",
  p("In the given reaction",
    img(16, 9, (180, 955, 860, 1170), "2 A reacts with (i) 2 Mg, THF (ii) methyl benzoate (iii) H2O/H+ to give triphenylmethanol, a carbon bearing OH and three phenyl rings", level=215),
    "‘A’ can be"),
  opts("benzyl bromide", "bromobenzene", "cyclohexyl bromide", "methyl bromide"),
  ["B"],
  p(img(16, 10, (180, 368, 700, 500), "bromobenzene with Mg gives phenylmagnesium bromide, which reacts with methyl benzoate (Ph-COO-CH3) and then H3O+ to give triphenylmethanol, Ph3C-OH", level=215)))

at(10)

q(17, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following conditions or reaction sequence will <strong>NOT</strong> give acetophenone as the major product ?"),
  opts(img(17, 10, (230, 645, 840, 745), "option A: (a) benzaldehyde, C6H5-CHO, plus CH3MgBr, (b) Na2Cr2O7, H+", level=215),
       img(17, 10, (230, 765, 800, 860), "option B: (a) acetaldehyde, H3C-CHO, plus C6H5MgBr, (b) PCC, DCM", level=215),
       img(17, 10, (230, 880, 610, 975), "option C: ethyl benzoate, C6H5-CO-OC2H5, plus 2 CH3MgBr", level=215),
       img(17, 10, (235, 1010, 650, 1105), "option D: benzoyl chloride, C6H5-CO-Cl, plus CH3MgBr plus CdCl2", level=215)),
  ["C"],
  p(r"\(\mathrm{Ph{-}COO{-}C_2H_5 + CH_3MgBr \longrightarrow PhCOCH_3 \xrightarrow{CH_3MgBr} PhC(CH_3)_2OH}\)"))

q(18, "Alcohols, Phenols and Ethers",
  p("The major product formed in the following reaction, is",
    img(18, 10, (185, 1280, 580, 1345), "3-methylbutan-1-ol, (CH3)2CH-CH2-CH2-OH, plus 3,4-dihydro-2H-pyran (six-membered ring with one oxygen and a C=C next to it), with H+", level=215)),
  opts(img(18, 11, (230, 140, 495, 225), "option A: 3-methylbutyl group attached through O to the C3 carbon of a tetrahydropyran ring (the ether O is on the carbon away from the ring oxygen)", level=215),
       img(18, 11, (230, 235, 650, 310), "option B: 3-methylbutyl ether of an open-chain unsaturated alcohol, the O attached to a chain ending in CH=CH-OH", level=215),
       img(18, 11, (230, 320, 650, 410), "option C: 3-methylbutyl ether of an open-chain aldehyde, the O attached to a chain ending in CHO", level=215),
       img(18, 11, (230, 430, 495, 515), "option D: 3-methylbutyl group attached through O to the C2 carbon of a tetrahydropyran ring (the ether O is on the carbon next to the ring oxygen, an acetal)", level=215)),
  ["D"],
  p(img(18, 11, (185, 572, 820, 690), "the 2-(3-methylbutoxy)tetrahydropyran acetal on treatment with H+ gives back 3-methylbutan-1-ol plus dihydropyran", level=215)),
  note="The solution's scheme runs the reaction in reverse (the acetal with H+ gives the alcohol and dihydropyran), which is the deprotection of the protecting group; the answer D is the THP ether formed in the forward reaction.")

at(11)

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Which of the following ketone will <strong>NOT</strong> give enamine on treatment with secondary amines? [where t-Bu is \(\mathrm{-C(CH_3)_3}\)]"),
  opts(img(19, 11, (225, 810, 440, 935), "option A: pentan-3-one, a C=O with two ethyl groups, C2H5-CO-C2H5", level=215),
       img(19, 11, (225, 945, 410, 1060), "option B: butan-2-one, C2H5-CO-CH3", level=215),
       img(19, 11, (225, 1070, 440, 1195), "option C: a C=O with two tert-butyl groups, t-Bu-CO-t-Bu", level=215),
       img(19, 11, (220, 1225, 300, 1345), "option D: cyclohexanone, a six-membered ring with one C=O", level=215)),
  ["C"],
  p(r"t-Bu\(-\)CO\(-\)t-Bu neither has \(\alpha\) H, as well as sterically crowded for any nucleophilic attack by 2\(^\circ\) amine."))

at(12)

q(20, "Chemistry in Everyday Life",
  p(r"An antiseptic dettol is a mixture of two compounds ‘A’ and ‘B’ where A has \(6\pi\) electrons and B has \(2\pi\) electrons. What is ‘B’?"),
  opts("Bithionol", "Terpineol", "Chloroxylenol", "Chloramphenicol"),
  ["B"],
  p(img(20, 12, (180, 560, 530, 760), "chloroxylenol, a benzene ring with OH, two CH3 groups and a Cl, and terpineol, a cyclohexene ring with a CH3 on the double bond and a C(CH3)2OH group", level=215)))

q(21, "Biomolecules",
  p(r"A protein ‘A’ contains 0.30% of glycine (molecular weight 75). The minimum molar mass of the protein ‘A’ is _________ \(\times 10^3\ \mathrm{g\ mol^{-1}}\) [nearest integer]"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"% of glycine = \(\left[\frac{75 \times 1}{GMM}\right] \times 100 = 0.3\)",
    r"\(GMM = \left[\frac{75 \times 100}{0.3}\right] = 25 \times 10^3\)"))

q(22, "States of Matter",
  p(r"A rigid nitrogen tank stored inside a laboratory has a pressure of 30 atm at 06:00 am when the temperature is 27 °C. At 03:00 pm, when the temperature is 45°C, the pressure in the tank will be _________ atm. [nearest integer]"),
  [],
  {"value": 32, "tolerance": 0},
  p("At constant volume and mole",
    r"\(\frac{P_1}{T_1} = \frac{P_2}{T_2}\)",
    r"\(\frac{30}{300} = \frac{P_2}{318}\)",
    r"\(P_2 = \left(\frac{30}{300}\right) \times 318 = 31.8 \approx 32\)"))

at(13)

q(23, "Chemical Bonding and Molecular Structure",
  p(r"Amongst \(\mathrm{BeF_2}\), \(\mathrm{BF_3}\), \(\mathrm{H_2O}\), \(\mathrm{NH_3}\), \(\mathrm{CCl_4}\) and HCl, the number of molecules with non-zero net dipole moment is _________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Polar molecules = \(\mathrm{H_2O}\), \(\mathrm{NH_3}\), HCl",
    r"Non-polar molecules = \(\mathrm{BeF_2}\), \(\mathrm{BF_3}\), \(\mathrm{CCl_4}\)"))

q(24, "Chemical Kinetics",
  p("At 345 K, the half life for the decomposition of a sample of a gaseous compound initially at 55.5 kPa was 340 s. When the pressure was 27.8 kPa, the half life was found to be 170 s. The order of the reaction is _________. [integer answer]"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\frac{(t_{1/2})_1}{(t_{1/2})_2} = \left(\frac{P_1}{P_2}\right)^{1-n} \Rightarrow \frac{340}{170} = \left(\frac{55.5}{27.8}\right)^{1-n}\)",
    r"\((2)^1 = (2)^{1-n}\)",
    r"\(1 = 1 - n \Rightarrow n = 0\)"))

q(25, "Electrochemistry",
  p(r"A solution of \(\mathrm{Fe_2(SO_4)_3}\) is electrolyzed for ‘x’ min with a current of 1.5 A to deposit 0.3482 g of Fe. The value of x is _________. [nearest integer]",
    r"Given : 1 F = 96500 C \(\mathrm{mol^{-1}}\)",
    r"Atomic mass of Fe = 56 g \(\mathrm{mol^{-1}}\)"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\mathrm{Fe_2(SO_4)_3 \longrightarrow 2Fe}\)",
    r"\(w = Zit\)",
    r"\(w = \left(\frac{E}{96500}\right) it\)",
    r"\(0.3482 = \left(\frac{56}{3 \times 96500}\right) \times 1.5 \times t\)",
    r"\(t = 1200\) sec = 20 min"))

at(14)

q(26, "The p-Block Elements",
  p("Consider the following reactions :",
    r"\(\mathrm{PCl_3 + H_2O \to A + HCl}\)",
    r"\(\mathrm{A + H_2O \to B + HCl}\)",
    "The number of ionisable protons present in the product B is _________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{PCl_3}\) is hydrolysed step by step (one Cl replaced by OH in each step); overall \(\mathrm{PCl_3 + 3H_2O \longrightarrow H_3PO_3 + 3HCl}\), so B is \(\mathrm{H_3PO_3}\).",
    r"\(\mathrm{H_3PO_3}\) is \(\mathrm{HP(O)(OH)_2}\): two P\(-\)OH groups and one P\(-\)H bond. Only the O\(-\)H hydrogens are ionisable (the acid is dibasic).",
    "No. of ionisable protons = 2"),
  key="Verified on review (printed key: 2)",
  note="The printed working hydrolysed PCl5 (via POCl3 to H3PO4, 3 ionisable H), which is not the question; it has been replaced. PCl3 hydrolyses to H3PO3, which has 2 ionisable protons, matching the key 2.")

q(27, "Coordination Compounds",
  p(r"Amongst \(\mathrm{FeCl_3 \cdot 3H_2O}\), \(\mathrm{K_3[Fe(CN)_6]}\) and \(\mathrm{[Co(NH_3)_6]Cl_3}\), the spin-only magnetic moment value of the inner-orbital complex that absorbs light at shortest wavelength is _________ B.M. [nearest integer]"),
  [],
  {"value": 2, "tolerance": 0},
  p("<strong>Complex</strong> | <strong>EC</strong> | <strong>Hybridisation</strong> | <strong>No. of unpaired e<sup>-</sup></strong>",
    r"(i) \(\mathrm{FeCl_3 \cdot 3H_2O}\) | \(\mathrm{Fe^{3+}} = 3d^5\) | \(sp^3d^2\) | 5",
    r"(ii) \(\mathrm{K_3[Fe(CN)_6]}\) | \(\mathrm{Fe^{3+}} = 3d^5\) | \(d^2sp^3\) | 1",
    r"(iii) \(\mathrm{[Co(NH_3)_6]^{3+}}\) | \(\mathrm{Co^{3+}} = 3d^6\) | \(d^2sp^3\) | 0",
    r"\(\mathrm{CN^-}\) is strong ligand than \(\mathrm{NH_3}\) so splitting in \(\mathrm{K_3[Fe(CN)_6]}\) is higher and it absorb light of shortest wave length",
    r"\(\mu\) (spin only) = \(\sqrt{n(n+2)} = \sqrt{3} = 1.73\) BM \(\approx 2\) BM"))

q(28, "Polymers",
  p("The Novolac polymer has mass of 963 g. The number of monomer units present in it are"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Monomer of NOVOLAC is " + img(28, 14, (415, 1262, 575, 1365), "o-hydroxybenzyl alcohol: a benzene ring with an OH and, on the neighbouring carbon, a CH2OH group", level=215) + " with molar mass 124.",
    r"Let there is n no. of monomer unit, therefore in Novalac formation \((n-1)\) unit of water is removed.",
    r"or \(n \times 124 = 963 + (n-1) \times 18\)",
    r"\(n = 9\)."))

at(15)

q(29, "Biomolecules",
  p("How many of the given compounds will give a positive Biuret test _________ ?",
    "Glycine, Glycylalanine, Tripeptide, Biuret"),
  [],
  {"value": 2, "tolerance": 0},
  p("The biuret test needs at least two peptide (–CO–NH–) linkages.",
    "Glycine (no peptide bond) and glycylalanine (a dipeptide, one peptide bond) give a negative test.",
    "The tripeptide (two peptide bonds) and biuret itself (H₂N–CO–NH–CO–NH₂) give a positive test.",
    "Number of compounds = 2"),
  key="Verified on review (printed key: 2)",
  note="The printed working ('Tripeptide, only species with peptide bond gives biureate test') counted only the tripeptide; biuret itself also gives the test, so the answer is 2 as keyed. The working has been completed accordingly.")

q(30, "Some Basic Concepts of Chemistry",
  p(r"The neutralization occurs when 10 mL of 0.1M acid ‘A’ is allowed to react with 30 mL of 0.05 M base \(\mathrm{M(OH)_2}\). The basicity of the acid ‘A’ is _________. [M is a metal]"),
  [],
  {"value": 3, "tolerance": 0},
  p("Let basicity of acid is x",
    r"\(\mathrm{A + M(OH)_2 \longrightarrow Salt + Water}\)",
    "At complete neutralization.",
    "Milli eq. of acid = Milli eq. of base",
    r"\(n[0.1 \times 10] = 2[0.05 \times 30]\)",
    r"\(n = 3\)"))

paper.save()
