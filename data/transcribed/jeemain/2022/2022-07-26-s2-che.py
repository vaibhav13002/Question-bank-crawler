"""26 Jul 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-26-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"Hemoglobin contains 0.34% of iron by mass. The number of Fe atoms in 3.3 g of hemoglobin is",
    r"(Given: Atomic mass of Fe is 56 u, \(\mathrm{N_A = 6.022 \times 10^{23}\ mol^{-1}}\).)"),
  opts(r"\(1.21 \times 10^{5}\)", r"\(12.0 \times 10^{16}\)", r"\(1.21 \times 10^{20}\)", r"\(3.4 \times 10^{22}\)"),
  ["C"],
  p("Mass of hemoglobin = 3.3 g",
    r"Mass of iron atoms = \(\left(\frac{0.34}{100}\right) \times 3.3 = 0.01122\) g",
    r"56 g of iron contains 1 mole of iron or \(6.023 \times 10^{23}\) atoms",
    r"0.01122 g of iron contains moles = \(\frac{0.01122}{56} \times 6.023 \times 10^{23} = 0.00121 \times 10^{23}\)",
    r"Number of Fe atoms = \(0.00121 \times 10^{23} = 1.21 \times 10^{20}\) atoms of Fe"))

q(2, "Chemical Bonding and Molecular Structure",
  p(r"Arrange the following in increasing order of their covalent character.",
    r"A. \(\mathrm{CaF_2}\)", r"B. \(\mathrm{CaCl_2}\)", r"C. \(\mathrm{CaBr_2}\)", r"D. \(\mathrm{CaI_2}\)",
    "Choose the correct answer from the options given below."),
  opts(r"\(\mathrm{B \lt A \lt C \lt D}\)", r"\(\mathrm{A \lt B \lt C \lt D}\)", r"\(\mathrm{A \lt B \lt D \lt C}\)", r"\(\mathrm{A \lt C \lt B \lt D}\)"),
  ["B"],
  p("As per Fazan rule as the size of anion increases covalent character increase.",
    "So order of covalent character is",
    r"\(\Rightarrow \mathrm{CaF_2 \lt CaCl_2 \lt CaBr_2 \lt CaI_2}\)"))

at(3)

q(3, "Equilibrium",
  p(r"Class XII students were asked to prepare one litre of buffer solution of pH 8.26 by their Chemistry teacher. The amount of ammonium chloride to be dissolved by the student in 0.2 M ammonia solution to make one litre of the buffer is",
    r"(Given: \(\mathrm{pK_b(NH_3) = 4.74}\)",
    r"Molar mass of \(\mathrm{NH_3 = 17\ g\ mol^{-1}}\)",
    r"Molar mass of \(\mathrm{NH_4Cl = 53.5\ g\ mol^{-1}}\))"),
  opts("53.5 g", "72.3 g", "107.0 g", "126.0 g"),
  ["C"],
  p(r"pH = 8.26, pOH = 5.74",
    r"\(\mathrm{NH_3 + NH_4Cl}\) \(\Rightarrow\) Basic buffer solution.",
    r"\(\mathrm{pOH = pK_b + \log\frac{[NH_4Cl]}{[NH_3]}}\)",
    r"\(5.74 = 4.74 + \log\frac{[\mathrm{NH_4Cl}]}{[\mathrm{NH_3}]}\)",
    r"\(\frac{[\mathrm{NH_4Cl}]}{[\mathrm{NH_3}]} = 10\)",
    r"\(n_{\mathrm{NH_4Cl}} = n_{\mathrm{NH_3}} \times 10 = 2\) mole",
    r"\(= 2 \times 53.5 = 107\) gram."))

q(4, "Chemical Kinetics",
  p(r"At \(30^\circ\)C, the half life for the decomposition of \(\mathrm{AB_2}\) is 200 s and is independent of the initial concentration of \(\mathrm{AB_2}\). The time required for 80% of the \(\mathrm{AB_2}\) to decompose is",
    r"Given: \(\log 2 = 0.30\), \(\log 3 = 0.48\)"),
  opts("200 s", "323 s", "467 s", "532 s"),
  ["C"],
  p(r"As \(t_{1/2}\) is independent of initial concentration so reaction is 1st order.",
    r"\(t = \frac{2.303}{k}\log\left(\frac{100}{100 - x\%}\right)\)",
    r"\(t = \frac{2.303}{0.693} \times 200 \log\left(\frac{100}{20}\right)\)",
    r"\(= \frac{2.303 \times 200}{0.693} \times \log 5\)",
    r"\(= 664.65 \times 0.7 = 466.66 \approx 467\) sec"))

at(4)

q(5, "Surface Chemistry",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Finest gold is red in colour, as the size of the particles increases, it appears purple then blue and finally gold.",
    "<strong>Reason R:</strong> The colour of the colloidal solution depends on the wavelength of light scattered by the dispersed particles.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are true and R is the correct explanation of A.", "Both A and R are true but R is NOT the correct explanation of A.",
       "A is true but R is false.", "A is false but R is true."),
  ["A"],
  p("The colour of colloidal solution depends on the wavelength of light scattered by the dispersed particles. The wavelength of light further depends on the size and nature of the particles. The colour of colloidal solution also changes with the manner in which the observer receives the light. For example, a mixture of milk and water appears blue when viewed by the reflected light and red when viewed by the transmitted light. Finest gold sol is red in colour; as the size of particles increases, it appears purple, then blue and finally golden."))

at(5)

q(6, "Classification of Elements and Periodicity in Properties",
  p("The metal that has very low melting point and its periodic position is closer to a metalloid is"),
  opts("Al", "Ga", "Se", "In"),
  ["B"],
  p("13th group, melting point (MP): B 2453 K; Al 933 K; Ga 303 K; In 430 K; Tl 576 K.",
    "Ga have low melting point and it is closer to metalloid in periodic table."))

q(7, "General Principles and Processes of Isolation of Elements",
  p("The metal that is not extracted from its sulfide ore is"),
  opts("Aluminium", "Iron", "Lead", "Zinc"),
  ["A"],
  p("Al is not obtained from sulphide ore."))

q(8, "Hydrogen",
  p("The products obtained from a reaction of hydrogen peroxide and acidified potassium permanganate are"),
  opts(r"\(\mathrm{Mn^{4+}}\), \(\mathrm{H_2O}\) only", r"\(\mathrm{Mn^{2+}}\), \(\mathrm{H_2O}\) only",
       r"\(\mathrm{Mn^{4+}}\), \(\mathrm{H_2O}\), \(\mathrm{O_2}\) only", r"\(\mathrm{Mn^{2+}}\), \(\mathrm{H_2O}\), \(\mathrm{O_2}\) only"),
  ["D"],
  p(r"\(\mathrm{H_2O_2 + H^+ + KMnO_4 \rightarrow Mn^{+2} + H_2O + O_2}\)",
    r"In acidic medium \(\mathrm{KMnO_4}\) changes in \(\mathrm{Mn^{+2}}\) compound."))

at(6)

q(9, "The s-Block Elements",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A:</strong> LiF is sparingly soluble in water.",
    r"<strong>Reason R:</strong> The ionic radius of \(\mathrm{Li^+}\) ion is smallest among its group members, hence has least hydration enthalpy.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are true and R is the correct explanation of A.", "Both A and R are true but R is NOT the correct explanation of A.",
       "A is true but R is false.", "A is false but R is true."),
  ["C"],
  p("LiF is sparingly soluble due to high value of lattice energy.",
    r"\(\mathrm{Li^+}\) has small size and has very high hydration enthalpy."))

q(10, "The p-Block Elements",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Boric acid is a weak acid.",
    r"<strong>Reason R:</strong> Boric acid is not able to release \(\mathrm{H^+}\) ion on its own. It receives \(\mathrm{OH^-}\) ion from water and releases \(\mathrm{H^+}\) ion.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are correct and R is the correct explanation of A.", "Both A and R are correct but R is NOT the correct explanation of A.",
       "A is correct but R is not correct.", "A is not correct but R is correct."),
  ["A"],
  p(r"It is a weak monobasic acid, soluble in water and in aqueous solution the boron atom completes its octet by accepting \(\mathrm{OH^-}\) from water molecules:",
    r"\(\mathrm{B(OH)_3(aq) + 2H_2O(\ell) \rightleftharpoons [B(OH)_4]^-(aq) + H_3O^+(aq)}\), pK = 9.25.",
    "It, therefore, functions as a Lewis acid and not as a proton donor like most acids.",
    r"Since \(\mathrm{B(OH)_3}\) only partially reacts with water to form \(\mathrm{H_3O^+}\) and \(\mathrm{[B(OH)_4]^-}\), it behaves as a weak acid."))

at(7)

q(11, "Coordination Compounds",
  p(r"The metal complex that is diamagnetic is (Atomic number: Fe, 26; Cu, 29)"),
  opts(r"\(\mathrm{K_3[Cu(CN)_4]}\)", r"\(\mathrm{K_2[Cu(CN)_4]}\)", r"\(\mathrm{K_3[Fe(CN)_4]}\)", r"\(\mathrm{K_4[FeCl_6]}\)"),
  ["A"],
  p("Complex, metal ion, number of unpaired electrons:",
    r"(i) \(\mathrm{K_3[Cu(CN)_4]}\): \(\mathrm{Cu^{+1} = 3d^{10}}\), 0 unpaired electrons, diamagnetic (DM)",
    r"(ii) \(\mathrm{K_2[Cu(CN)_4]}\): \(\mathrm{Cu^{2+} = 3d^{9}}\), 1 unpaired electron, paramagnetic (PM)",
    r"(iii) \(\mathrm{K_3[Fe(CN)_6]}\): \(\mathrm{Fe^{3+} = 3d^{5}}\), 5 unpaired electrons, paramagnetic (PM)",
    r"(iv) \(\mathrm{K_4[FeCl_6]}\): \(\mathrm{Fe^{2+} = 3d^{6}}\), 4 unpaired electrons, paramagnetic (PM)"),
  note="Option C prints the formula as K3[Fe(CN)4], while the solution (and the usual complex) is K3[Fe(CN)6]. The answer, A, is not affected.")

q(12, "Environmental Chemistry",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I (Pollutant)</strong>", "A. Microorganisms", "B. Plant nutrients", "C. Toxic heavy metals", "D. Sediment",
    "<strong>List II (Source)</strong>", "I. Strip mining", "II. Domestic sewage", "III. Chemical fertilizer", "IV. Chemical factory",
    "Choose the correct answer from the options given below :"),
  opts("A-II, B-III, C-IV, D-I", "A-II, B-I, C-IV D-III", "A-I, B-IV, C-II, D-III", "A-I, B-IV, C-III, D-II"),
  ["A"],
  p("Fact From NCERT."))

at(8)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct decreasing order of priority of functional groups in naming an organic compound as per IUPAC system of nomenclature is"),
  opts(r"\(\mathrm{-COOH > -CONH_2 > -COCl > -CHO}\)", r"\(\mathrm{-SO_3H > -COCl > -CONH_2 > -CN}\)",
       r"\(\mathrm{-COOR > -COCl > -NH_2 > \gt C=O}\)", r"\(\mathrm{-COOH > -COOR > -CONH_2 > -COCl}\)"),
  ["B"],
  p(r"The correct order of priority of functional groups as per IUPAC is",
    r"\(\mathrm{RSO_3H > RCOCl > RCONH_2 > -CN}\)"))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is not an example of benzenoid compound?"),
  opts(img(14, 8, (243, 610, 405, 768), "option A: phenalene, a tricyclic fused ring system of three six-membered rings sharing one central carbon, with alternating double bonds", level=215),
       img(14, 8, (243, 773, 345, 875), "option B: cyclooctatetraene, an eight-membered ring with four alternating double bonds", level=215),
       img(14, 8, (243, 880, 415, 985), "option C: naphthalene, two fused benzene rings", level=215),
       img(14, 8, (243, 992, 415, 1090), "option D: aniline, a benzene ring with an NH2 group", level=215)),
  ["B"],
  p(r"The eight-membered ring with four double bonds (cyclooctatetraene) is not a benzenoid compound. Benzenoid refers to structures similar to benzene."))

at(9)

q(15, "Amines",
  p("Hydrolysis of which compound will give carbolic acid?"),
  opts("Cumene", "Benzenediazonium chloride", "Benzal chloride", "Ethylene glycol ketal"),
  ["B"],
  p(img(15, 9, (165, 405, 440, 535), r"benzenediazonium chloride (a benzene ring bearing N2+ Cl-) heated with water gives phenol (a benzene ring bearing OH)", level=215)))

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(16, 9, (170, 565, 780, 665), "ethyl ester group EtO-C(=O)-CH2- attached to a cyclopentene ring (one C=C in the ring), whose other substituent is CH2CH2CN, treated with (i) DiBAL-H, (ii) H2O to give ?", level=215),
    "[Et is \\(\\mathrm{-C_2H_5}\\)]", "Consider the above reaction and predict the major product."),
  opts(img(16, 9, (205, 745, 620, 820), "option A: OHC-H2C- on the cyclopentene ring and CH2CH2CHO on the ring", level=215),
       img(16, 9, (205, 830, 670, 940), "option B: EtO-C(=O)-H2C- on the cyclopentene ring and CH2CH2CHO on the ring", level=215),
       img(16, 9, (205, 955, 685, 1060), "option C: EtO-C(=O)-H2C- on the cyclopentene ring and CH2CH2COOH on the ring", level=215),
       img(16, 9, (205, 1090, 650, 1170), "option D: OHC-H2C- on the cyclopentene ring and CH2CH2COOH on the ring", level=215)),
  ["A"],
  p(img(16, 9, (165, 1215, 935, 1335), "the solution's drawing: EtO-C(=O)-CH2-CH2- on a cyclopentene ring with CH2-CN, treated with DIBAL-H then H2O, gives H-C(=O)-CH2-CH2- on the ring with CH2-C(=O)-H, i.e. both the ester and the nitrile become aldehyde groups", level=215)),
  note="In the solution's drawing the starting material has an EtO-C(=O)-CH2-CH2- chain and CH2-CN, which differs slightly from the structure in the question (EtO-C(=O)-CH2- and CH2CH2CN); the key, option A (both groups reduced to aldehydes), is as printed.")

at(10)

q(17, "Amines",
  p("The correct sequential order of the reagents for the given reaction is",
    img(17, 10, (170, 155, 530, 370), "4-nitroaniline (a benzene ring with NO2 at the top and NH2 at the bottom) converted into 4-iodophenol (a benzene ring with OH at the top and I at the bottom)", level=215)),
  opts(r"\(\mathrm{HNO_2}\), \(\mathrm{Fe/H^+}\), \(\mathrm{HNO_2}\), KI, \(\mathrm{H_2O/H^+}\)",
       r"\(\mathrm{HNO_2}\), KI, \(\mathrm{Fe/H^+}\), \(\mathrm{HNO_2}\), \(\mathrm{H_2O}\)/warm",
       r"\(\mathrm{HNO_2}\), KI, \(\mathrm{HNO_2}\), \(\mathrm{Fe/H^+}\), \(\mathrm{H_2O/H^+}\)",
       r"\(\mathrm{HNO_2}\), \(\mathrm{Fe/H^+}\), KI, \(\mathrm{HNO_2}\), \(\mathrm{H_2O}\)/warm"),
  ["B"],
  p(img(17, 10, (170, 670, 640, 805), "4-nitroaniline with 1. HNO2, 2. KI gives 1-iodo-4-nitrobenzene; then 1. Fe/H+, 2. HNO2, 3. warm water gives 4-iodophenol", level=215)))

q(18, "Polymers",
  p("Vulcanization of rubber is carried out by heating a mixture of"),
  opts("isoprene and styrene", "neoprene and sulphur", "isoprene and sulphur", "neoprene and styrene"),
  ["C"],
  p(img(18, 10, (165, 1150, 700, 1315), "cross-linking in vulcanisation: two polyisoprene chains joined by S-S (disulphide) bridges between their methyl-bearing carbons, and by a single S bridge between allylic CH carbons of the two chains", level=215),
    "Introduces cross linking in vulcanization."))

at(11)

q(19, "Biomolecules",
  p("Animal starch is the other name of"),
  opts("amylose.", "maltose.", "glycogen.", "amylopectin."),
  ["C"],
  p("Glycogen is an animal starch."))

q(20, "Equilibrium",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Phenolphthalein is a pH dependent indicator, remains colourless in acidic solution and gives pink colour in basic medium.",
    "<strong>Reason R:</strong> Phenolphthalein is a weak acid. It doesn't dissociate in basic medium.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are true and R is the correct explanation of A.", "Both A and R are true but R is NOT the correct explanation of A.",
       "A is true but R is false.", "A is false but R is true."),
  ["C"],
  p(r"\(\mathrm{HPh \rightleftharpoons H^+ + Ph^-}\)",
    "HPh is colourless (acidic medium); \\(\\mathrm{Ph^-}\\) is pink in colour (basic medium)."))

q(21, "States of Matter",
  p(r"A 10 g mixture of hydrogen and helium is contained in a vessel of capacity \(0.0125\ \mathrm{m^3}\) at 6 bar and \(27^\circ\)C. The mass of helium in the mixture is ________ g. (nearest integer)",
    r"Given: \(\mathrm{R = 8.3\ J\ K^{-1}\ mol^{-1}}\)",
    "(Atomic masses of H and He are 1 u and 4 u, respectively)"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(PV = nRT\)",
    r"\([6 \times 0.0125 \times 10^3] = n_{\mathrm{total}} \times 0.082 \times 300\)",
    r"\(n_{\mathrm{total}} = 3\) mole",
    r"\(\frac{W_{\mathrm{H_2}}}{2} + \frac{W_{\mathrm{He}}}{4} = 3\)",
    r"\(2W_{\mathrm{H_2}} + W_{\mathrm{He}} = 12\) ...(1)",
    r"\(W_{\mathrm{H_2}} + W_{\mathrm{He}} = 10\) ...(2)",
    r"On solving, \(W_{\mathrm{H_2}} = 2\) and \(W_{\mathrm{He}} = 8\)"))

at(12)

q(22, "Structure of Atom",
  p(r"Consider an imaginary ion \(^{48}_{22}\mathrm{X}^{3-}\). The nucleus contains 'a'% more neutrons than the number of electrons in the ion. The value of 'a' is ________. [nearest integer]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(^{48}_{22}\mathrm{X}^{-3}\): 22 proton, 25 electron, 26 neutron.",
    "One neutron more than the number of electrons.",
    r"% neutron (more) \(= \frac{1}{25} \times 100 = 4\)% Ans. (4)"))

q(23, "Thermodynamics",
  p(r"For the reaction \(\mathrm{H_2F_2(g) \rightarrow H_2(g) + F_2(g)}\)",
    r"\(\Delta U = -59.6\ \mathrm{kJ\ mol^{-1}}\) at \(27^\circ\)C.",
    r"The enthalpy change for the above reaction is (\(-\)) ________ \(\mathrm{kJ\ mol^{-1}}\) [nearest integer]",
    r"Given: \(\mathrm{R = 8.314\ J\ K^{-1}\ mol^{-1}}\)."),
  [],
  {"value": 57, "tolerance": 0},
  p(r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(= -59.6 + \frac{1 \times 8.314 \times 300}{1000}\)",
    r"\(= -59.6 + 2.49\)",
    r"\(= -57.11\) kJ/mole"))

at(13)

q(24, "Solutions",
  p(r"The elevation in boiling point for 1 molal solution of non-volatile solute A is 3 K. The depression in freezing point for 2 molal solution of A in the same solvent is 6 K. The ratio of \(K_b\) and \(K_f\) i.e., \(K_b/K_f\) is 1 : X. The value of X is [nearest integer]"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\Delta T_b = k_b \times m\)",
    r"\(\Delta T_f = k_f \times m\)",
    r"\(\Rightarrow \frac{3}{6} = \frac{k_b}{k_f} \times \frac{1}{2}\)",
    r"\(\frac{k_b}{k_f} = \frac{1}{1}\)",
    "So, X = 1"))

q(25, "Redox Reactions",
  p(r"20 mL of 0.02 M hypo solution is used for the titration of 10 mL of copper sulphate solution, in the presence of excess of KI using starch as an indicator. The molarity of \(\mathrm{Cu^{2+}}\) is found to be ________ \(\times 10^{-2}\) M. [nearest integer]",
    r"Given: \(\mathrm{2Cu^{2+} + 4I^- \rightarrow Cu_2I_2 + I_2}\)",
    r"\(\mathrm{I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}}\)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Mili eq. of \(\mathrm{Cu^{2+}}\) = mili eq. of \(\mathrm{I_2}\) = mili eq. of Hypo",
    r"\(1[M \times 10] = 1[0.02 \times 20]\)",
    r"\(M = 4 \times 10^{-2}\)"))

q(26, "The p-Block Elements",
  p(r"The number of non-ionisable protons present in the product B obtained from the following reactions is ________.",
    r"\(\mathrm{C_2H_5OH + PCl_3 \rightarrow C_2H_5Cl + A}\)",
    r"\(\mathrm{A + PCl_3 \rightarrow B}\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{3C_2H_5OH + PCl_3 \longrightarrow 3C_2H_5Cl + H_3PO_3}\)",
    r"\(\mathrm{H_3PO_3 + PCl_3 \longrightarrow H_4P_2O_5}\)",
    img(26, 13, (170, 1155, 570, 1350), "pyrophosphorous acid: HO-P(=O)(H)-O-P(=O)(H)-OH, two phosphorus atoms joined by an oxygen, each with one P=O, one OH and one P-H", level=215),
    "No. of non-ionisable hydrogen atoms are two."))

at(14)

q(27, "The d- and f-Block Elements",
  p(r"The spin-only magnetic moment value of the compound with strongest oxidizing ability among \(\mathrm{MnF_4}\), \(\mathrm{MnF_3}\) and \(\mathrm{MnF_2}\) is ________ B.M. [nearest integer]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"The change from \(\mathrm{Mn^{2+}}\) to \(\mathrm{Mn^{3+}}\) results in the half-filled (\(d^5\)) configuration which has extra stability.",
    r"So, \(\mathrm{MnF_3}\) has most oxidising tendency.",
    r"\(\mathrm{MnF_3} \Rightarrow \mathrm{Mn^{3+}} \Rightarrow 3d^4\), \(n = 4\)",
    r"\(\mu = \sqrt{4(4+2)} = \sqrt{24}\) BM \(= 4.89\) BM \(\approx 5\) BM"))

q(28, "Hydrocarbons",
  p("Total number of isomers (including stereoisomers) obtained on monochlorination of methylcyclohexane is ________."),
  [],
  {"value": 12, "tolerance": 0},
  p(img(28, 14, (170, 565, 800, 770), "monochlorination of methylcyclohexane: chlorine on the methyl group (CH2Cl) gives 1 isomer; chlorine on the ring carbon bearing methyl gives 1; chlorine at the 2-position gives 4 stereoisomers (RR, RS, SR, SS); at the 3-position 4 stereoisomers (RR, RS, SR, SS); at the 4-position 2 isomers (E and Z)", level=215)))

q(29, "Haloalkanes and Haloarenes",
  p(r"A 100 mL solution of \(\mathrm{CH_3CH_2MgBr}\) on treatment with methanol produces 2.24 mL of a gas at STP. The weight of gas produced is ________ mg. [nearest integer]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{C_2H_5MgBr + CH_3OH \longrightarrow C_2H_6(g) + CH_3OMgBr}\)",
    "Volume of ethane = 2.24 ml",
    r"Mole of ethane \(= \frac{2.24}{22400} = \frac{2.24}{2.24 \times 10^4}\)",
    r"Weight of ethane \(= \frac{2.24}{2.24} \times \frac{30}{10^4} = 3 \times 10^{-3}\) gm = 3 mg"))

q(30, "Chemistry in Everyday Life",
  p("How many of the following drugs is/are example(s) of broad spectrum antibiotics ?",
    "Ofloxacin, Penicillin G, Terpineol, Salvarsan."),
  [],
  {"value": 1, "tolerance": 0},
  p("Ofloxacin is a broad spectrum antibiotic."))

paper.save()
