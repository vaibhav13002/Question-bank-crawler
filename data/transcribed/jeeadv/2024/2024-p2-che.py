"""JEE Advanced 2024 Paper 2, Chemistry (Q1 - Q17 as printed), from Resonance's questions-and-solutions PDF (answers from the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Structure of Atom",
  p(r"According to Bohr's model, the highest kinetic energy is associated with the electron in the"),
  opts(r"first orbit of H atom", r"first orbit of \(\mathrm{He^+}\)", r"second orbit of \(\mathrm{He^+}\)", r"second orbit of \(\mathrm{Li^{2+}}\)"),
  ["B"],
  p(r"\(E_T = -KE = \frac{PE}{2}\)",
    r"\(KE = 13.6\,\frac{Z^2}{n^2}\) eV/species, or \(KE \propto \frac{Z^2}{n^2}\)"))

q(2, "The Solid State",
  p(r"In a metal deficient oxide sample, \(\mathrm{M_xY_2O_4}\) (M and Y are metals), M is present in both +2 and +3 oxidation states and Y is in +3 oxidation state. If the fraction of \(\mathrm{M^{2+}}\) ions present in M is \(\frac{1}{3}\), the value of X is _____."),
  opts("0.25", "0.33", "0.67", "0.75"),
  ["D"],
  p(r"\(\mathrm{M_XY_2O_4}\)",
    r"\(\mathrm{M^{+2}} = \frac{X}{3}\), \(\mathrm{M^{+3}} = \frac{2X}{3}\)",
    r"\(\frac{2X}{3} + 3\left(\frac{2X}{3}\right) + 2(+3) + 4(-2) = 0\)",
    r"\(\frac{2X}{3} + 2X + 6 - 8 = 0\)",
    r"\(\frac{8X}{3} = 2\)",
    r"\(X = \frac{6}{8} = \frac{3}{4} = 0.75\)"))

q(3, "Biomolecules",
  p(r"In the following reaction sequence, the major product <b>Q</b> is",
    r"\[\text{L-Glucose}\ \xrightarrow[\ \mathrm{Cr_2O_3,\ 775\ K,\ 10\text{-}20\ atm}\ ]{\ \text{i) HI, }\Delta\ }\ \mathbf{P}\ \xrightarrow[\ \mathrm{UV}\ ]{\ \mathrm{Cl_2\ (excess)}\ }\ \mathbf{Q}\]"),
  opts(img(3, 3, (240, 1235, 430, 1390), "option A: cyclohexane ring with six chlorine atoms, one on each carbon, drawn with ring bonds as in benzene"),
       img(3, 3, (460, 1245, 645, 1385), "option B: ring with three chlorine atoms on alternate carbons"),
       img(3, 3, (670, 1235, 790, 1385), "option C: benzene ring with two chlorine atoms para to each other"),
       img(3, 3, (820, 1245, 990, 1385), "option D: saturated cyclohexane ring with six chlorine atoms, one on each carbon (hexachlorocyclohexane)")),
  ["D"],
  p(img(3, 4, (95, 125, 740, 588), "L-glucose heated with HI gives n-hexane, which over Cr2O3 at 775 K and 10-20 atm gives benzene (P); benzene with excess Cl2 under UV gives benzene hexachloride (hexachlorocyclohexane)"),
    "Benzenehexachloride (BHC) or Hexachlorocyclohexane (HCC)"))

at(4)

q(4, "The p-Block Elements",
  p(r"The species formed on fluorination of phosphorus pentachloride in a polar organic solvent are"),
  opts(r"\(\mathrm{[PF_4]^+[PF_6]^-}\) and \(\mathrm{[PCl_4]^+[PF_6]^-}\)", r"\(\mathrm{[PCl_4]^+[PCl_4F_2]^-}\) and \(\mathrm{[PCl_4]^+[PF_6]^-}\)",
       r"\(\mathrm{PF_3}\) and \(\mathrm{PCl_3}\)", r"\(\mathrm{PF_5}\) and \(\mathrm{PCl_3}\)"),
  ["A", "B"],
  p(r"If \(\mathrm{PCl_5}\) is fluorinated in a polar solvent, ionic isomers are formed, e.g.:",
    r"\(\mathrm{[PCl_4]^+[PCl_4F_2]^-}\) (colourless crystals)",
    r"\(\mathrm{[PCl_4]^+[PF_6]^-}\) (white crystals)"),
  note="The official final key accepts (A) or (B). Resonance's answer: B.")

at(5)

q(5, "Electrochemistry",
  p(r"An aqueous solution of hydrazine (\(\mathrm{N_2H_4}\)) is electrochemically oxidized by \(\mathrm{O_2}\), thereby releasing chemical energy in the form of electrical energy. One of the products generated from the electrochemical reaction is \(\mathrm{N_2}\)(g).",
    "Choose the correct statement(s) about the above process"),
  opts(r"\(\mathrm{OH^-}\) ions react with \(\mathrm{N_2H_4}\) at the anode to form \(\mathrm{N_2}\)(g) and water, releasing 4 electrons to the anode.",
       r"At the cathode, \(\mathrm{N_2H_4}\) breaks to \(\mathrm{N_2}\)(g) and nascent hydrogen released at the electrode reacts with oxygen to form water.",
       r"At the cathode, molecular oxygen gets converted to \(\mathrm{OH^-}\).",
       "Oxides of nitrogen are major by-products of the electrochemical process."),
  ["A", "C"],
  p(r"Ideally, the combustion of hydrazine in oxygen produces nitrogen and water.",
    r"\(\mathrm{\overset{-2}{N_2}H_4 + \overset{0}{O_2} \longrightarrow \overset{0}{N_2} + H_2\overset{-2}{O}}\) (oxidation at the anode, reduction at the cathode)",
    r"At anode: \(\mathrm{N_2H_4 + 4OH^- \rightarrow N_2 + 4H_2O + 4e^-}\)",
    r"At cathode: \(\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}\)",
    r"Complete reaction: \(\mathrm{N_2H_4 + O_2 \rightarrow N_2 + 2H_2O}\)",
    "Statements (A) and (C) are correct."),
  note="The official final key gives (A), (C). Resonance's answer: (A), (C) or (A), (C), (D).")

q(6, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The option(s) with correct sequence of reagents for the conversion of <b>P</b> to <b>Q</b> is(are)",
    img(6, 5, (170, 960, 920, 1115), "structure P: a cyclopentanone ring carrying an acetate ester and two side chains, one with an alkyne and CO2Et, the other with an alkyne and CN; arrow with 'reagents' to structure Q: a cyclopentane diol with two cis alkene side chains ending in CO2H and CHO")),
  opts(r"i) Lindlar's catalyst, \(\mathrm{H_2}\); ii) \(\mathrm{SnCl_2/HCl}\); iii) \(\mathrm{NaBH_4}\); iv) \(\mathrm{H_3O^+}\)",
       r"i) Lindlar's catalyst, \(\mathrm{H_2}\); ii) \(\mathrm{H_3O^+}\); iii) \(\mathrm{SnCl_2/HCl}\); iv) \(\mathrm{NaBH_4}\)",
       r"i) \(\mathrm{NaBH_4}\); ii) \(\mathrm{SnCl_2/HCl}\); iii) \(\mathrm{H_3O^+}\); iv) Lindlar's catalyst, \(\mathrm{H_2}\)",
       r"i) Lindlar's catalyst, \(\mathrm{H_2}\); ii) \(\mathrm{NaBH_4}\); iii) \(\mathrm{SnCl_2/HCl}\); iv) \(\mathrm{H_3O^+}\)"),
  ["C", "D"],
  p(img(6, 6, (150, 100, 960, 1385), "working for options (A) and (B), as drawn in the source: the sequence of structures for each option, ending with the product of option (B) in which both side chains become CO2H (desired product not obtained)"),
    img(6, 7, (150, 100, 1000, 545), "working for option (C): NaBH4, SnCl2/HCl, H3O+ and finally Lindlar's catalyst give Q")),
  multi=True)

at(7)

q(7, "The p-Block Elements",
  p(r"The compound(s) having peroxide linkage is(are)"),
  opts(r"\(\mathrm{H_2S_2O_7}\)", r"\(\mathrm{H_2S_2O_8}\)", r"\(\mathrm{H_2S_2O_5}\)", r"\(\mathrm{H_2SO_5}\)"),
  ["B", "D"],
  p("Theory based."),
  multi=True)

q(8, "Surface Chemistry",
  p(r"To form a complete monolayer of acetic acid on 1 g of charcoal, 100 mL of 0.5 M acetic acid was used. Some of the acetic acid remained unadsorbed. To neutralize the unadsorbed acetic acid, 40 mL of 1 M NaOH solution was required. If each molecule of acetic acid occupies \(\mathbf{P} \times 10^{-23}\) \(\mathrm{m^2}\) surface area on charcoal, the value of <b>P</b> is _____.",
    r"[Use given data: Surface area of charcoal = \(1.5 \times 10^2\) \(\mathrm{m^2\,g^{-1}}\); Avogadro's number (\(N_A\)) = \(6.0 \times 10^{23}\) \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 2500, "tolerance": 0},
  p(r"Number of moles adsorbed \(\mathrm{CH_3COOH} = \frac{100 \times 0.5}{1000} - 4 \times 10^{-2} = 10^{-2}\)",
    r"Surface area occupied by one molecule of \(\mathrm{CH_3COOH}\) \(= \frac{1.5 \times 10^2}{10^{-2} \times 6 \times 10^{23}} = \frac{150 \times 10^2 \times 10^{-23}}{6} = 2500 \times 10^{-23}\ \mathrm{m^2}\)"))

at(8)

q(9, "Solutions",
  p(r"Vessel-1 contains \(\mathbf{w_2}\) g of a non-volatile solute <b>X</b> dissolved in \(\mathbf{w_1}\) g of water. Vessel-2 contains \(\mathbf{w_2}\) g of another non-volatile solute <b>Y</b> dissolved in \(\mathbf{w_1}\) g of water. Both the vessels are at the same temperature and pressure. The molar mass of <b>X</b> is 80% of that of <b>Y</b>. The van't Hoff factor for <b>X</b> is 1.2 times of that of <b>Y</b> for their respective concentrations.",
    "The elevation of boiling point for solution in Vessel-1 is _____ % of the solution in Vessel-2."),
  [],
  {"value": 150, "tolerance": 0},
  p(r"Vessel-I: \((\Delta T_b)_I = i_X\,\frac{w_2}{M_X}\cdot\frac{1}{w_1}\times 1000 \times K_b\)",
    r"Vessel-II: \((\Delta T_b)_{II} = i_Y\,\frac{w_2}{M_Y}\cdot\frac{1}{w_1}\times 1000 \times K_b\)",
    r"\(\frac{(\Delta T_b)_I}{(\Delta T_b)_{II}} \times 100 = \frac{i_X}{i_Y}\cdot\frac{M_Y}{M_X}\times 100 = 1.2 \times \frac{100}{80} \times 100 = 150\%\)"))

q(10, "Biomolecules",
  p("For a double strand DNA, one strand is given below:",
    img(10, 8, (170, 665, 750, 722), "one DNA strand written from the 5' end to the 3' end with the bases A G T C A C G T A A G T C"),
    r"The amount of energy required to split the double strand DNA into two single strands is _____ \(\mathrm{kcal\ mol^{-1}}\).",
    r"[Given: Average energy per H-bond for A-T base pair = 1.0 \(\mathrm{kcal\ mol^{-1}}\), G-C base pair = 1.5 \(\mathrm{kcal\ mol^{-1}}\), and A-U base pair = 1.25 \(\mathrm{kcal\ mol^{-1}}\). Ignore electrostatic repulsion between the phosphate groups.]"),
  [],
  {"value": 41, "tolerance": 0},
  p(img(10, 8, (170, 925, 610, 1115), "the double strand: the given strand 5'-AGTCACGTAAGTC-3' paired with the complementary strand 3'-TCAGTGCATTCAG-5', with two H-bonds for each A-T pair and three for each G-C pair"),
    r"Average energy per H bond for A-T pair = 1.0 kcal/mol. There are seven A-T pairs and each A-T pair has two H-bonds, so the total energy for the A-T pairs is \(1 \times 2 \times 7 = 14\) kcal/mol.",
    r"Average energy per H bond for C-G pair = 1.5 kcal/mol. There are six G-C pairs and each pair has three H-bonds, so the total energy required to split the six G-C pairs is \(1.5 \times 3 \times 6 = 27\) kcal/mol.",
    r"Total energy required to split the given double strand of DNA = \(27 + 14 = 41\) kcal/mol."))

at(9)

q(11, "Chemical Kinetics",
  p(r"A sample initially contains only U-238 isotope of uranium. With time, some of the U-238 radioactively decays into Pb-206 while the rest of it remains undisintegrated.",
    r"When the age of the sample is \(\mathbf{P} \times 10^8\) years, the ratio of mass of Pb-206 to that of U-238 in the sample is found to be 7. The value of <b>P</b> is _____.",
    r"[Given: Half-life of U-238 is \(4.5 \times 10^9\) years; \(\log_e 2 = 0.693\)]"),
  [],
  {"value": 143, "tolerance": 0},
  p(r"\(t = \frac{2.303}{k}\log\frac{[A]_0}{[A]_t}\) \(\quad\ldots(1)\)",
    r"\(\frac{[A]_0}{[A]_t} = \frac{\frac{1}{238} + \frac{7}{206}}{\frac{1}{238}} = \frac{0.0042 + 0.0340}{0.0042} \approx 9\) \(\quad\ldots(2)\)",
    r"\(k = \frac{0.693}{4.5 \times 10^9}\) \(\quad\ldots(3)\)",
    r"Putting (2) and (3) in (1): \(t = 14.27 \times 10^9\) years \(= 142.7 \times 10^8\) years",
    r"\(P = 142.7 \simeq 143\)"),
  status="BONUS",
  note="The official final key says: Question Dropped, marks to all. Resonance's answer: 143.")

q(12, "Coordination Compounds",
  p(r"Among \(\mathrm{[Co(CN)_4]^{4-}}\), \(\mathrm{[Co(CO)_3(NO)]}\), \(\mathrm{XeF_4}\), \(\mathrm{[PCl_4]^+}\), \(\mathrm{[PdCl_4]^{2-}}\), \(\mathrm{[ICl_4]^-}\), \(\mathrm{[Cu(CN)_4]^{3-}}\) and \(\mathrm{P_4}\) the total number of species with tetrahedral geometry is _____."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{[Co(CN)_4]^{4-}}\), \(\mathrm{[Co(CO)_3(NO)]}\), \(\mathrm{[PCl_4]^+}\), \(\mathrm{[Cu(CN)_4]^{3-}}\), \(\mathrm{P_4}\)",
    r"NO in \(\mathrm{[Co(CO)_3(NO)]}\) is a neutral 3-electron donor ligand."),
  status="NEEDS_REVIEW",
  note="The official final key accepts 4 OR 5. Resonance's answer 5 is entered; decide whether 4 should also be accepted.")

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"An organic compound <b>P</b> having molecular formula \(\mathrm{C_6H_6O_3}\) gives ferric chloride test and does not have intramolecular hydrogen bond. The compound <b>P</b> reacts with 3 equivalents of \(\mathrm{NH_2OH}\) to produce oxime <b>Q</b>. Treatment of <b>P</b> with excess methyl iodide in the presence of KOH produces compound <b>R</b> as the major product. Reaction of <b>R</b> with excess <i>iso</i>-butylmagnesium bromide followed by treatment with \(\mathrm{H_3O^+}\) gives compound <b>S</b> as the major product.",
    r"The total number of methyl (\(-\mathrm{CH_3}\)) group(s) in compound <b>S</b> is _____."),
  [],
  {"value": 12, "tolerance": 0},
  p(img(13, 9, (240, 985, 640, 1365), "P is cyclohexane-1,3,5-trione (phloroglucinol keto form); with 3 equivalents of NH2OH it gives the trioxime Q; with excess CH3I/KOH it gives R, the 2,2,4,4,6,6-hexamethyl-cyclohexane-1,3,5-trione; with excess iso-butylmagnesium bromide then H3O+ it gives the tri-tertiary alcohol S"),
    "No. of \\(\\mathrm{CH_3}\\) groups in S is 12."),
  status="NEEDS_REVIEW",
  note="The official final key accepts 6 OR 12. Resonance's answer 12 is entered; decide whether 6 should also be accepted.")

at(10)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"An organic compound <b>P</b> with molecular formula \(\mathrm{C_9H_{18}O_2}\) decolorizes bromine water and also shows positive iodoform test. <b>P</b> on ozonolysis followed by treatment with \(\mathrm{H_2O_2}\) gives <b>Q</b> and <b>R</b>. While compound <b>Q</b> shows positive iodoform test, compound <b>R</b> does not give positive iodoform test. <b>Q</b> and <b>R</b> on oxidation with pyridinium chlorochromate (PCC) followed by heating give <b>S</b> and <b>T</b>, respectively. Both <b>S</b> and <b>T</b> show positive iodoform test. Complete copolymerization of 500 moles of <b>Q</b> and 500 moles of <b>R</b> gives one mole of a single acyclic copolymer <b>U</b>.",
    "[Given, atomic mass: H = 1, C = 12, O = 16]",
    "Sum of number of oxygen atoms in <b>S</b> and <b>T</b> is _____."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(14, 11, (240, 120, 900, 1160), "P is CH3-CH(OH)-CH2-CH=CH-CH2-CH(OH)-CH2-CH3; ozonolysis with H2O2 gives Q = CH3-CH(OH)-CH2-COOH and R = CH3-CH2-CH(OH)-CH2-COOH; PCC oxidation then heating (loss of CO2) gives S = acetone and T = butanone; Q and R copolymerise to poly(3-hydroxybutyrate-co-3-hydroxyvalerate)")),
  status="NEEDS_REVIEW",
  note="The official final key accepts 2 OR 4. Resonance's answer 2 (S = acetone and T = butanone, one oxygen each) is entered; decide whether 4 should also be accepted.")

at(12)

q(15, "Polymers",
  p(r"An organic compound <b>P</b> with molecular formula \(\mathrm{C_9H_{18}O_2}\) decolorizes bromine water and also shows positive iodoform test. <b>P</b> on ozonolysis followed by treatment with \(\mathrm{H_2O_2}\) gives <b>Q</b> and <b>R</b>. While compound <b>Q</b> shows positive iodoform test, compound <b>R</b> does not give positive iodoform test. <b>Q</b> and <b>R</b> on oxidation with pyridinium chlorochromate (PCC) followed by heating give <b>S</b> and <b>T</b>, respectively. Both <b>S</b> and <b>T</b> show positive iodoform test. Complete copolymerization of 500 moles of <b>Q</b> and 500 moles of <b>R</b> gives one mole of a single acyclic copolymer <b>U</b>.",
    "[Given, atomic mass: H = 1, C = 12, O = 16]",
    "The molecular weight of <b>U</b> is _____."),
  [],
  {"value": 93018, "tolerance": 0},
  p(img(15, 12, (190, 460, 690, 585), "repeat unit of the copolymer: -O-CH(CH3)-CH2-CO-O-CH(CH2CH3)-CH2-CO- repeated 500 times"),
    r"In the acyclic polymer, loss of one \(\mathrm{H_2O}\) molecule is considered, so \(500 \times 186 + 18 = 93018\).",
    r"186 is the molar mass of the repeat unit (PHBV polymer) and 18 is the molar mass of one \(\mathrm{H_2O}\) molecule; the finite copolymer contains a free -OH at one terminal and a free -COOH at the other."))

q(16, "Coordination Compounds",
  p(r"When potassium iodide is added to an aqueous solution of potassium ferricyanide, a reversible reaction is observed in which a complex <b>P</b> is formed. In a strong acidic medium, the equilibrium shifts completely towards <b>P</b>. Addition of zinc chloride to <b>P</b> in a slightly acidic medium results in a sparingly soluble complex <b>Q</b>.",
    r"The number of moles of potassium iodide required to produce two moles of <b>P</b> is _____."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"From the equation we need 2 mol of KI:",
    r"\(\mathrm{2KI + 2K_3[Fe(CN)_6] \rightarrow I_2 + 2K_4[Fe(CN)_6]}\)"))

q(17, "Coordination Compounds",
  p(r"When potassium iodide is added to an aqueous solution of potassium ferricyanide, a reversible reaction is observed in which a complex <b>P</b> is formed. In a strong acidic medium, the equilibrium shifts completely towards <b>P</b>. Addition of zinc chloride to <b>P</b> in a slightly acidic medium results in a sparingly soluble complex <b>Q</b>.",
    r"The number of zinc ions present in the molecular formula of <b>Q</b> is _____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{2K_4[Fe(CN)_6] + 3ZnCl_2 \rightarrow K_2Zn_3[Fe(CN)_6]_2 + 6KCl}\)"),
  status="NEEDS_REVIEW",
  note="The official final key accepts 2 OR 3. Resonance's answer 3 (K2Zn3[Fe(CN)6]2) is entered; decide whether 2 should also be accepted.")

paper.save()
