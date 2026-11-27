"""24 Jan 2026 Shift 1, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 27-38)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-24-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(27)

q(51, "Coordination Compounds",
  p("Given below are two statements :",
    r"<b>Statement-I</b> Hybridisation, shape and spin only magnetic moment of \(\mathrm{K_3[Co(CO_3)_3]}\) is \(\mathrm{sp^3d^2}\), octahedral and 4.9 BM respectively.",
    r"<b>Statement-II</b> Geometry, hybridisation and spin only magnetic moment values (BM) of the ions \(\mathrm{[Ni(CN)_4]^{2-}}\), \(\mathrm{[MnBr_4]^{2-}}\) and \(\mathrm{[CoF_6]^{3-}}\) respectively are square planar, tetrahedral, octahedral : \(\mathrm{dsp^2}\), \(\mathrm{sp^3}\), \(\mathrm{sp^3d^2}\) and 0, 5.9, 4.9.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both statement-I and statement-II are false", "Statement I is false but statement-II is true",
       "Both statement-I and statement-II are true", "Statement-I is true but statement-II is false"),
  ["C"],
  p(r"In \(\mathrm{K_3[Co(CO_3)_3]} \Rightarrow \mathrm{sp^3d^2}\) hybridized, octahedral",
    r"\(\Rightarrow\) 4 unpaired electron",
    r"\(\Rightarrow\) 4.9 B.M.",
    r"\(\mathrm{[Ni(CN)_4]^{2-}} \Rightarrow \mathrm{dsp^2}\) hybridized, square planar",
    r"\(\Rightarrow\) 0 unpaired electron",
    r"\(\Rightarrow\) 0 B.M.",
    r"\(\mathrm{[MnBr_4]^{2-}} \Rightarrow \mathrm{sp^3}\) hybridized, tetrahedral",
    r"\(\Rightarrow\) 5 unpaired electron",
    r"\(\Rightarrow\) 5.9 B.M.",
    r"\(\mathrm{[CoF_6]^{3-}} \Rightarrow \mathrm{sp^3d^2}\) hybridized, octahedral",
    r"\(\Rightarrow\) 4 unpaired electron",
    r"\(\Rightarrow\) 4.9 B.M."))

at(28)

q(52, "Chemical Kinetics",
  p(r"\(\mathrm{A \to D}\) is an endothermic reaction occurring in three steps (elementary).",
    r"(i) \(\mathrm{A \to B}\) \(\Delta H_i = +\)ve",
    r"(ii) \(\mathrm{B \to C}\) \(\Delta H_{ii} = -\)ve",
    r"(iii) \(\mathrm{C \to D}\) \(\Delta H_{iii} = -\)ve",
    r"Which of the following graphs between potential energy (y-axis) vs reaction coordinate (x-axis) correctly represents the reaction profile of \(\mathrm{A \to D}\) ?"),
  opts(img(52, 28, (215, 308, 415, 478), "potential energy against reaction coordinate with three humps, profile (1)"),
       img(52, 28, (650, 305, 862, 478), "potential energy against reaction coordinate with three humps, profile (2)"),
       img(52, 28, (215, 485, 415, 652), "potential energy against reaction coordinate with three humps, profile (3)"),
       img(52, 28, (650, 483, 862, 652), "potential energy against reaction coordinate with three humps, profile (4)")),
  ["C"],
  p("Given",
    r"\(\mathrm{A \to D}\) ; \(\Delta_rH = (+)\)ve \(= E_D - E_A \therefore E_D > E_A\)",
    "Mechanism",
    r"\(\mathrm{A \to B}\) ; \(\Delta_rH = (+)\)ve \(\Rightarrow E_B > E_A\)",
    r"\(\mathrm{B \to C}\) ; \(\Delta_rH = (-)\)ve \(\Rightarrow E_C \lt E_B\)",
    r"\(\mathrm{C \to D}\) ; \(\Delta_rH = (-)\)ve \(\Rightarrow E_D \lt E_C\)",
    img(52, 28, (185, 890, 442, 1062), "P.E. against reaction co-ordinate: A, a hump to B, a hump to C, a higher hump down to D above A")))

q(53, "Hydrocarbons",
  p("Arrange the following alkenes in decreasing order of stability",
    img(53, 28, (185, 1130, 540, 1318), "I: tetrasubstituted alkene; II: trans disubstituted alkene (H on each carbon, opposite sides); III: trisubstituted alkene; IV: cis disubstituted alkene (both H on the same side)"),
    "Choose the correct answer from the options given below :"),
  opts("III > I > II > IV", "III > II > I > IV", "I > III > II > IV", "I > III > IV > II"),
  ["C"],
  p("Stability order :",
    img(53, 29, (185, 165, 650, 345), "tetrasubstituted (αH = 12) > trisubstituted (αH = 9) > trans (αH = 6) > cis (αH = 6)"),
    "Trans is more stable than cis"))

at(29)

q(54, "Chemical Bonding and Molecular Structure",
  p("Given below are statements about some molecules/ions.",
    "Identify the CORRECT statements.",
    r"A. The dipole moment value of \(\mathrm{NF_3}\) is higher than that of \(\mathrm{NH_3}\).",
    r"B. The dipole moment value of \(\mathrm{BeH_2}\) is zero.",
    r"C. The bond order of \(\mathrm{O_2^{2-}}\) and \(\mathrm{F_2}\) is same.",
    "D. The formal charge on the central oxygen atom of ozone is -1 .",
    r"E. In \(\mathrm{NO_2}\), all the three atoms satisfy the octet rule, hence it is very stable.",
    "Choose the correct answer from the options given below :"),
  opts("A, B, C, D & E", "B & C only", "B, C & D only", "A, C & D only"),
  ["B"],
  p(r"(A) Dipole moment : \(\mathrm{NF_3 \lt NH_3}\)",
    r"(B) \(\mathrm{BeH_2}\) is 'sp' hybridized, linear molecule with zero dipole moment.",
    r"(C) \(\mathrm{O_2^{2-}} \Rightarrow\) bond order = 1",
    r"\(\mathrm{F_2} \Rightarrow\) bond order = 1",
    r"(D) Formal charge on central oxygen atom in \(\mathrm{O_3}\) is +1 .",
    r"(E) In \(\mathrm{NO_2}\); nitrogen does not follow octet rule."))

q(55, "Solutions",
  p(r"A solution is prepared by dissolving 0.3 g of a nonvolatile non-electrolyte solute 'A' of molar mass 60 g mol<sup>−1</sup> and 0.9 g of a non-volatile nonelectrolyte solute 'B' of molar mass 180 g mol<sup>−1</sup> in 100 mL \(\mathrm{H_2O}\) at \(27^\circ\)C. Osmotic pressure of the solution will be [Given : R = 0.082 L atm K<sup>−1</sup> mol<sup>−1</sup> ]"),
  opts("1.23 atm", "2.46 atm", "0.82 atm", "1.47 atm"),
  ["B"],
  p("Mass of solute 'A' = 0.3 g",
    r"Moles of solute 'A' \(= \frac{0.3\text{ g}}{60\text{ g/mol}} = \frac{1}{200}\) mol",
    "Mass of solute 'B' = 0.9 g",
    r"Moles of solute 'B' \(= \frac{0.9\text{ gm}}{180\text{ g/mol}} = \frac{1}{200}\) mol",
    "Total molarity of all solutes",
    r"\(= \frac{2/200}{100} \times 1000 = \frac{1}{10}\) M",
    r"\(\therefore \pi = \frac{1}{10} \times 0.082 \times 300\)",
    r"\(\pi = 2.46\) atm."))

at(30)

q(56, "Chemical Bonding and Molecular Structure",
  p("Among the following, the CORRECT combinations are :",
    r"A. \(\mathrm{IF_3} \to\) T-shaped ( \(\mathrm{sp^3d}\) )",
    r"B. \(\mathrm{IF_5} \to\) Square pyramidal ( \(\mathrm{sp^3d^2}\) )",
    r"C. \(\mathrm{IF_7} \to\) Pentagonal bipyramidal ( \(\mathrm{sp^3d^3}\) )",
    r"D. \(\mathrm{ClO_4^-} \to\) Square planar ( \(\mathrm{sp^2d}\) )",
    "Choose the correct answer from the options given below :"),
  opts("A, B and C only", "A and B only", "A, B, C and D", "B, C and D Only"),
  ["A"],
  p(img(56, 30, (185, 690, 602, 1097), "IF3 T-shaped with two lone pairs (sp³d); IF5 square pyramidal with one lone pair (sp³d²); IF7 pentagonal bipyramidal (sp³d³); ClO4⁻ tetrahedral (sp³)")))

q(57, "Amines",
  p("The correct stability order of the following diazonium salts is ?",
    img(57, 30, (185, 1158, 568, 1345), "benzenediazonium chlorides: (A) p-OCH3, (B) p-NO2, (C) unsubstituted, (D) p-CN")),
  opts("A > B > C > D", "C > D > B > A", "A > C > D > B", "C > A > D > B"),
  ["C"],
  p("Correct order of stability",
    r"A > C > D > B",
    r"(A: +M; D: −M; B: −M)",
    "EDG increases stability",
    "EWG decreases stability"))

at(31)

q(58, "Coordination Compounds",
  p(r"Consider a mixture 'X' which is made by dissolving 0.4 mol of \(\mathrm{[Co(NH_3)_5SO_4]Br}\) and 0.4 mol of \(\mathrm{[Co(NH_3)_5Br]SO_4}\) in water to make 4 L of solution. When 2 L of mixture 'X' is allowed to react with excess of \(\mathrm{AgNO_3}\), it forms precipitate 'Y'. The rest 2 L of mixture 'X' reacts with excess \(\mathrm{BaCl_2}\) to form precipitate 'Z'. Which of the following statements is CORRECT.?"),
  opts("0.2 mol of 'Z' is formed", r"'Y' is \(\mathrm{BaSO_4}\) and 'Z' is AgBr", "0.4 mol of 'Z' is formed", "0.1 mol of 'Y' is formed"),
  ["A"],
  p(r"0.4 mol \(\mathrm{[Co(NH_3)_5SO_4]Br}\) + 0.4 mol \(\mathrm{[Co(NH_3)_5Br]SO_4}\) are present in 4 lit. solution.",
    "2 lit. of mixture will contain 0.2 mol of each complex.",
    r"2 lit. mixture on reaction with excess \(\mathrm{AgNO_3}\), 0.2 mole AgBr will be formed (Y).",
    r"2 lit. mixture on reaction with excess \(\mathrm{BaCl_2}\), 0.2 mole \(\mathrm{BaSO_4}\) will be formed (Z)."))

q(59, "Coordination Compounds",
  p("Given below are two statements",
    r"Statements-I : The number of paramagnetic species among \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[TiF_6]^{3-}}\), \(\mathrm{V_2O_5}\) and \(\mathrm{[Fe(CN)_6]^{3-}}\) is 3 .",
    r"Statement-II : \(\mathrm{K_4[Fe(CN)_6] \lt K_3[Fe(CN)_6] \lt [Fe(H_2O)_6]SO_4 \cdot H_2O \lt [Fe(H_2O)_6]Cl_3}\) is the correct order in terms of number of unpaired electron(s) in the complexes.",
    "In the light of the above statements, choose the correct answer from the options given below.?"),
  opts("Both statement-I and statement-II are true", "Both statement-I and statement-II are false",
       "Statement-I is true but statement-II is false", "Statement-I is false but statement-II is true"),
  ["A"],
  p("Paramagnetic species :",
    r"\(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[TiF_6]^{3-}}\), \(\mathrm{[Fe(CN)_6]^{3-}}\)",
    r"Diamagnetic species : \(\mathrm{V_2O_5}\)",
    r"In \(\mathrm{K_4[Fe(CN)_6]} \Rightarrow\) No. of unpaired electron = 0",
    r"\(\mathrm{K_3[Fe(CN)_6]} \Rightarrow\) No. of unpaired electron = 1",
    r"\(\mathrm{[Fe(H_2O)_6]SO_4 \cdot H_2O} \Rightarrow\) No. of unpaired electron = 4",
    r"\(\mathrm{[Fe(H_2O)_6]Cl_3} \Rightarrow\) No. of unpaired electron = 5"))

q(60, "Practical Chemistry",
  p(r"Consider three metal chlorides x, y and z, where x is water soluble at room temperature, y is sparingly soluble in water at room temperature and z is soluble in hot water. x, y and z are respectively"),
  opts(r"\(\mathrm{MgCl_2}\), AgCl and \(\mathrm{AlCl_3}\)", r"AgCl, \(\mathrm{Hg_2Cl_2}\) and \(\mathrm{PbCl_2}\)",
       r"\(\mathrm{AlCl_3}\), \(\mathrm{PbCl_2}\) and \(\mathrm{BaCl_2}\)", r"\(\mathrm{CuCl_2}\), AgCl and \(\mathrm{PbCl_2}\)"),
  ["D"],
  p(r"\(\mathrm{MgCl_2}\), \(\mathrm{AlCl_3}\), \(\mathrm{CuCl_2}\) are water soluble at room temperature.",
    r"AgCl, \(\mathrm{Hg_2Cl_2}\) are sparingly soluble in water \(\mathrm{PbCl_2}\) is soluble in hot water."))

at(32)

q(61, "Haloalkanes and Haloarenes",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan=2>List-I (Chloro derivative)</th><th colspan=2>List-II (Example)</th></tr>"
    r"<tr><td>A.</td><td>Vinyl Chloride</td><td>I.</td><td>\(\mathrm{CH_2{=}CH{-}CH_2Cl}\)</td></tr>"
    r"<tr><td>B.</td><td>Benzyl chloride</td><td>II.</td><td>\(\mathrm{CH_3{-}CH(Cl){-}CH_3}\)</td></tr>"
    r"<tr><td>C.</td><td>Alkyl chloride</td><td>III.</td><td>\(\mathrm{CH_2{=}CHCl}\)</td></tr>"
    r"<tr><td>D.</td><td>Allyl chloride</td><td>IV.</td><td>\(\mathrm{C_6H_5{-}CH(Cl){-}CH_3}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-I, C-III, D-II", "A-III, B-IV, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-I, B-II, C-IV, D-III"),
  ["C"],
  p("Common Name (Theory based)"))

q(62, "Solutions",
  p(r"'W' g of a non-volatile electrolyte solid solute of molar mass 'M' g mol<sup>−1</sup> when dissolved in 100 mL water, decreases vapour pressure of water from 640 mm Hg to 600 mm Hg. If aqueous solution of the electrolyte boils at 375 K and \(K_b\) for water is 0.52 K kg mol<sup>−1</sup>, then the mole fraction of the electrolyte solute ( \(x_2\) ) in the solution can be expressed as",
    "(Given : density of water = 1 g/mL and boiling point of water = 373 K )"),
  opts(r"\(\frac{1.3}{8} \times \frac{W}{M}\)", r"\(\frac{16}{2.6} \times \frac{W}{M}\)", r"\(\frac{2.6}{16} \times \frac{M}{W}\)", r"\(\frac{1.3}{8} \times \frac{M}{W}\)"),
  ["A"],
  p(r"\(P^\circ = 640\) mmHg",
    r"\(P_s = 600\) mmHg",
    r"\(\Delta P = 40\) mmHg",
    r"moles of solute \(= \frac{W}{M}\)",
    r"\(\frac{\Delta P}{P^\circ} = i \cdot X_{solute}\)",
    "Again :",
    r"\(\Delta T_b = i \times k_b \times m\)",
    r"\(2 = i \times 0.52 \times \frac{W/M}{100} \times 1000\)",
    r"\(i = \frac{2}{5.2} \times \frac{M}{W}\)",
    r"\(X_{solute} = \frac{40}{640} \times \frac{1}{i} = \frac{1}{16} \times \frac{5.2}{2} \times \frac{W}{M}\)",
    r"\(X_{solute} = \frac{1.3}{8} \times \frac{W}{M}\)"))

at(33)

q(63, "Thermodynamics",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan=2>List-I (Isothermal process for ideal gas system)</th><th colspan=2>List-II Work done ( if \(V_f > V_i\) )</th></tr>"
    r"<tr><td>A.</td><td>Reversible expansion</td><td>I.</td><td>\(w = 0\)</td></tr>"
    r"<tr><td>B.</td><td>Free expansion</td><td>II.</td><td>\(w = -nRT\ln\frac{V_f}{V_i}\)</td></tr>"
    r"<tr><td>C.</td><td>Irreversible expansion</td><td>III.</td><td>\(w = -p_{ex}\left(V_f - V_i\right)\)</td></tr>"
    r"<tr><td>D.</td><td>Irreversible compression</td><td>IV.</td><td>\(w = -p_{ex}\left(V_i - V_f\right)\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-IV, B-I, C-III, D-II", "A-IV, B-II, C-III, D-I", "A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-IV"),
  ["D"],
  p(r"(A) \(W_{Rev.} = -\int P_{gas}\,dV\)",
    r"\(W_{Rev.\,Isot.\,Exp.} = -nRT\ln\left[\frac{V_f}{V_i}\right]\)",
    r"(A) \(\to\) (II)",
    "(B) Free expansion",
    r"\(W_{irrev.} = -P_{ext}\Delta V\)",
    r"\(P_{ext} = 0\)",
    r"\(W = 0\)",
    r"(B) \(\to\) (I)",
    "(C) Irreversible expansion",
    r"\(W_{irrev.} = -P_{ext}\Delta V\)",
    r"\(W_{irrev.} = -P_{ext}\left(V_f - V_i\right)\)",
    r"(C) \(\to\) (III)",
    "(D) Irreversible compression",
    r"\(W_{irrev.} = -P_{ext}\Delta V\)",
    r"\(W_{irrev.} = -P_{ext}\left(V_i - V_f\right)\)"))

q(64, "Aldehydes, Ketones and Carboxylic Acids",
  p("A student is given one compound among the following compounds that gives positive test with Tollen's reagent.",
    img(64, 33, (345, 1185, 862, 1312), "tetrahydrofuran rings: A with OCH3 on C2; B with OCH3 on C3; C with OH on C2; D with OH on C3"),
    "The compound is :"),
  opts("D", "A", "B", "C"),
  ["D"],
  p(img(64, 34, (185, 150, 492, 420), "the hemiacetal C opens with base to 4-hydroxybutanal, which Tollen's reagent oxidises to HO-(CH2)3-COO⁻NH4⁺ with a silver mirror")))

at(34)

q(65, "Alcohols, Phenols and Ethers",
  p(r"A hydroxy compound ( X ) with molar mass 122 g mol<sup>−1</sup> is acetylated with acetic anhydride, using a large excess of the reagent ensuring complete acetylation of all hydroxyl groups. The product obtained has a molar mass of 290 g mol<sup>−1</sup>. The number of hydroxyl groups present in compound (X) is :"),
  opts("3", "5", "2", "4"),
  ["D"],
  p(img(65, 34, (185, 588, 557, 858), "compound with four OH groups (M = 122) and excess acetic anhydride giving the tetra-acetate (M = 290)"),
    r"No. of OH groups \(= \frac{290 - 122}{42} = 4\)"))

q(66, "Chemical Kinetics",
  p(r"At \(27^\circ\)C in presence of a catalyst, activation energy of a reaction is lowered by 10 kJ mol<sup>−1</sup>. The logarithm ratio of \(\frac{k\,(\text{catalysed})}{k\,(\text{uncatalysed})}\) is ..........",
    "(Consider that the frequency factor for both the reactions is same)"),
  opts("17.41", "1.741", "3.482", "0.1741"),
  ["B"],
  p(r"\(\frac{K_{catalyst}}{K_{uncatalyst}} = e^{\frac{\Delta E_a}{RT}}\)",
    r"\(\ln\frac{K_{catalyst}}{K_{uncatalyst}} = \frac{\Delta E_a}{RT}\)",
    r"\(\log\frac{K_{catalyst}}{K_{uncatalyst}} = \frac{\Delta E_a}{2.303RT}\)",
    r"\(= \frac{10 \times 1000}{2.303 \times 8.314 \times 300}\)",
    r"\(\log\frac{K_{catalyst}}{K_{uncatalyst}} = 1.741\)"))

at(35)

q(67, "Haloalkanes and Haloarenes",
  p("Given below are two statements :",
    r"<b>Statement I:</b> 'C − Cl' bond is stronger in \(\mathrm{CH_2{=}CH{-}Cl}\) than \(\mathrm{CH_3{-}CH_2{-}Cl}\)",
    r"<b>Statement II :</b> The given optically active molecule, " + img(67, 35, (640, 183, 768, 292), "chiral carbon bearing Ph, Me, Et and Cl") + " on hydrolysis gives a solution that can rotate the plane polarized light.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is true but Statement II is false"),
  ["D"],
  p(r"<b>Statement-I :</b>",
    img(67, 35, (185, 598, 632, 660), "resonance in vinyl chloride: CH2=CH-Cl ↔ ⁻CH2-CH=Cl⁺, giving partial double bond character to C-Cl"),
    r"C − Cl bond is strong in vinyl chloride because of double bond character.",
    r"<b>Statement-II :</b>",
    img(67, 35, (185, 755, 740, 902), "the chiral chloride undergoes SN1 hydrolysis with HOH to give both enantiomers of the alcohol: a racemic mixture"),
    "Racemic mixture is optically inactive, which can not rotate PPL."))

q(68, "Alcohols, Phenols and Ethers",
  p("Consider the following two reactions A and B ?",
    img(68, 35, (185, 1025, 668, 1177), "(A) phenol with Na gives main product + gas (x); (B) benzoic acid with NaHCO3 gives main product + gas (y)"),
    "Numerical value of [molar mass of x + molar mass of y ] is ____"),
  opts("4", "88", "46", "160"),
  ["C"],
  p(r"\(x = \mathrm{H_2}\) (gas), \(y = \mathrm{CO_2}\) (gas)",
    r"Sum of molar mass = 2 + 44 = 46"))

at(36)

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Arrange the following carbanions in the decreasing order of stability",
    r"I. \(\mathrm{p{-}Br{-}C_6H_4{-}\overset{\ominus}{C}H_2}\)",
    r"II. \(\mathrm{C_6H_5{-}\overset{\ominus}{C}H_2}\)",
    r"III. \(\mathrm{p{-}CH_3O{-}C_6H_4{-}\overset{\ominus}{C}H_2}\)",
    r"IV. \(\mathrm{p{-}CHO{-}C_6H_4{-}\overset{\ominus}{C}H_2}\)",
    r"V. \(\mathrm{p{-}CH_3{-}C_6H_4{-}\overset{\ominus}{C}H_2}\)",
    "Choose the correct answer from the options given below :"),
  opts("I > II > IV > V > III", "I > IV > II > V > III", "IV > I > II > V > III", "IV > II > I > III > V"),
  ["C"],
  p("Electron withdrawing groups increases stability of carbanion and electron donating groups decreases stability of carbanion."))

q(70, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    r"<b>Statement I:</b> K > Mg > Al > B is the correct order in terms of metallic character.",
    r"<b>Statement II :</b> Atomic radius is always greater than the ionic radius for any element.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["D"],
  p("Metallic character of s-block elements is greater than p-block elements. Anionic radius is greater than atomic radius but cationic radius is always less than atomic radius for any element."))

q(71, "Electrochemistry",
  p(r"Electricity is passed through an acidic solution of \(\mathrm{Cu^{2+}}\) till all the \(\mathrm{Cu^{2+}}\) was exhausted, leading to the deposition of 300 mg of Cu metal. However, a current of 600 mA was continued to pass through the same solution for another 28 minutes by keeping the total volume of the solution fixed at 200 mL. The total volume of oxygen evolved at STP during the entire process is ____ mL. (Nearest integer)",
    "[Given :",
    r"\(\mathrm{Cu^{2+}(aq) + 2e^- \to Cu(s)}\) \(E^0_{red} = +0.34\) V",
    r"\(\mathrm{O_2(g) + 4H^+ + 4e^- \to 2H_2O}\) \(E^0_{red} = +1.23\) V",
    r"Molar mass of Cu = 63.54 g mol<sup>−1</sup>",
    r"Molar mass of \(\mathrm{O_2}\) = 32 g mol<sup>−1</sup>",
    r"Faraday Constant = 96500 C mol<sup>−1</sup>",
    "Molar volume at STP = 22.4 L ]"),
  [],
  {"value": 111, "tolerance": 0},
  p(r"Eq of Cu = Eq of \(\mathrm{O_2}\)",
    r"\(\frac{300 \times 10^{-3} \times 2}{63.54} = n_{O_2} \times 4\).",
    r"\(2.36 \times 10^{-3} = n_{O_2}\)",
    "When current is further passed",
    r"\(n_{O_2} \times 4 = \frac{600 \times 28 \times 60}{96500 \times 1000}\)",
    r"\(n_{O_2} = 2.611 \times 10^{-3}\)",
    r"Total \(\mathrm{O_2}\) released",
    r"\(= \left[10^{-3} \times (2.36 + 2.611)\right] \times 22400\) ml",
    r"\(= 111.35\) ml"))

at(37)

q(72, "Equilibrium",
  p(r"Consider two Group IV metal ions \(\mathrm{X^{2+}}\) and \(\mathrm{Y^{2+}}\).",
    r"A solution containing 0.01 M \(\mathrm{X^{2+}}\) and 0.01 M \(\mathrm{Y^{2+}}\) is saturated with \(\mathrm{H_2S}\). The pH at which the metal sulphide YS will form as a precipitate is ____",
    "(Nearest integer)",
    r"(Given : \(K_{sp}(\mathrm{XS}) = 1 \times 10^{-22}\) at \(25^\circ\)C, \(K_{sp}(\mathrm{YS}) = 4 \times 10^{-16}\) at \(25^\circ\)C, \([\mathrm{H_2S}] = 0.1\) M in solution, \(K_{a1} \times K_{a2}(\mathrm{H_2S}) = 1.0 \times 10^{-21}\), log 2 = 0.30, log 3 = 0.48, log 5 = 0.70 )"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{XS(s) \rightleftharpoons X^{+2}(aq.) + S^{2-}(aq.)}\)",
    r"For precipitation of XS(s)",
    r"\(\left[\mathrm{X^{+2}}\right]\left[\mathrm{S^{2-}}\right] \ge K_{SP}(\mathrm{XS})\)",
    r"\(\left[\mathrm{S^{2-}}\right] \ge \frac{1 \times 10^{-22}}{0.01} = 10^{-20}\)",
    r"\(\mathrm{YS(s) \rightleftharpoons Y^{+2}(aq) + S^{2-}(aq)}\)",
    r"For precipitation of YS(s)",
    r"\(\left[\mathrm{Y^{+2}}\right]\left[\mathrm{S^{2-}}\right] \ge K_{SP}(\mathrm{YS})\)",
    r"\(\left[\mathrm{S^{2-}}\right] \ge \frac{4 \times 10^{-16}}{10^{-2}} = 4 \times 10^{-14}\)",
    r"Now, \(\mathrm{H_2S(aq) \rightleftharpoons 2H^+(aq) + S^{2-}(aq)}\)",
    r"\(\frac{\left[\mathrm{S^{2-}}\right]\left[\mathrm{H^+}\right]^2}{\mathrm{H_2S}} = K_{a_1} \times K_{a_2} = 1 \times 10^{-21}\)",
    r"\(\left[\mathrm{S^{2-}}\right] = \frac{1 \times 10^{-21} \times [\mathrm{H_2S}]}{\left[\mathrm{H^+}\right]^2} \ge 4 \times 10^{-14}\)",
    r"\(\left[\mathrm{H^+}\right]^2 \le \frac{1}{4} \times 10^{-7} \times 10^{-1}\)",
    r"\(\left[\mathrm{H^+}\right] \le \frac{1}{2} \times 10^{-4} \Rightarrow \mathrm{pH} \ge 4.3\)"))

at(38)

q(73, "Structure of Atom",
  p(r"The hydrogen spectrum consists of several spectral lines in Lyman series \(\left(L_1, L_2, L_3 \ldots; L_1\right.\) has lowest energy among Lyman series). Similarly it consists of several spectral lines in Balmer series ( \(B_1, B_2, B_3 \ldots; B_1\) has lowest energy among Balmer lines). The energy of \(L_1\) is x times the energy of \(B_1\). The value of x is ____ \(\times 10^{-1}\) (Nearest integer)"),
  [],
  {"value": 54, "tolerance": 0},
  p(r"\(\Delta E\left(L_1\right) = 13.6 \times Z^2\left(\frac{1}{1^2} - \frac{1}{2^2}\right) = 13.6Z^2 \times \frac{3}{4}\)",
    r"\(\Delta E\left(B_1\right) = 13.6 \times Z^2 \times \left(\frac{1}{2^2} - \frac{1}{3^2}\right) = 13.6 \times Z^2 \times \frac{5}{4 \times 9}\)",
    r"\(\frac{\Delta E\left(L_1\right)}{\Delta E\left(B_1\right)} = \frac{3}{5} \times 9 = \frac{27}{5} = x\)",
    r"\(x = \left(\frac{27}{5} \times 10\right) \times 10^{-1} = 54 \times 10^{-1}\)"))

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Dumas method for estimation of nitrogen, 0.50 g of an organic compound gave 70 mL of nitrogen collected at 300 K and 715 mm pressure. The percentage of nitrogen in the organic compound is ____ %",
    "(Aqueous tension at 300 K is 15 mm )."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(P_{N_2} = (715 - 15)\text{ mm} = \frac{700}{760}\) atm",
    r"\(V_{N_2} = 70\text{ ml} = \frac{70}{1000}\) l",
    r"\(n_{N_2} = \frac{PV}{RT} = \frac{\left(\frac{700}{760}\right) \times \left(\frac{70}{1000}\right)}{0.0821 \times 300}\)",
    r"\(W_{N_2} = \frac{700}{760} \times \frac{\frac{70}{1000}}{0.0821 \times 300} \times 28\)",
    r"\(\% N = \frac{W_{N_2}}{0.5} \times 100 = \frac{700}{760} \times \frac{\frac{70/1000}{0.0821 \times 300} \times 28}{0.5} \times 100\)",
    r"\(= 14.65\% \approx 15\)"))

q(75, "Redox Reactions",
  p(r"X and Y are the number of electrons involved, respectively during the oxidation of \(\mathrm{I^-}\) to \(\mathrm{I_2}\) and \(\mathrm{S^{2-}}\) to S by acidified \(\mathrm{K_2Cr_2O_7}\). The value of X + Y is ____ ."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6I^- \to 2Cr^{3+} + 3I_2 + 7H_2O}\)",
    r"no. of moles \(\mathrm{e^-}\) involved = x = 6",
    r"\(\mathrm{Cr_2O_7^{2-} + 3S^{2-} + 14H^+ \to 3S + 2Cr^{3+} + 7H_2O}\)",
    r"No. of moles \(\mathrm{e^-}\) involved = y = 6",
    "Sum of x + y = 6 + 6 = 12"))

paper.save()
