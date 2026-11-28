"""29 Jan 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(31, "Coordination Compounds",
  p("Match List I with List II.",
    r"<table><tr><th colspan='2'>List I<br>(Substances)</th><th colspan='2'>List II<br>(Element Present)</th></tr>"
    r"<tr><td>A.</td><td>Ziegler catalyst</td><td>I.</td><td>Rhodium</td></tr>"
    r"<tr><td>B.</td><td>Blood pigment</td><td>II.</td><td>Cobalt</td></tr>"
    r"<tr><td>C.</td><td>Wilkinson catalyst</td><td>III.</td><td>Iron</td></tr>"
    r"<tr><td>D.</td><td>Vitamin B<sub>12</sub></td><td>IV.</td><td>Titanium</td></tr></table>",
    "Choose the correct answer from the options given below."),
  opts("A-II, B-IV, C-I, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-I, D-II"),
  ["D"],
  p(r"Ziegler catalyst – \(\mathrm{TiCl_4 \cdot Al(C_2H_5)_3}\)",
    "Blood pigment – Compound containing iron",
    r"Wilkinson catalyst – \(\mathrm{[RhCl(PPh_3)_3]}\)",
    "Vitamin B<sub>12</sub> – Compound containing cobalt",
    r"\(\therefore\) Correct match is A-IV, B-III, C-I, D-II."))

q(32, "The p-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I</strong> : The electronegativity of group 14- elements from Si to Pb, gradually decreases.",
    "<strong>Statement II</strong> : Group 14 contains non-metallic, metallic, as well as metalloid elements.",
    "In the light of the above statements, choose the most appropriate from the options given below."),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["D"],
  p("Statement-I is false because electronegativity of Group-14 elements from Si to Pb is almost constant, i.e., 1.8.",
    "Statement-II is correct because Group-14 contains non-metals, metalloids as well as metals.",
    "Carbon – Non-metal", "Silicon – Metalloid", "Germanium – Metalloid", "Tin – Metal", "Lead – Metal"))

q(33, "The d- and f-Block Elements",
  p(r"In chromyl chloride test for confirmation of \(\mathrm{Cl^-}\) ion, a yellow solution is obtained. Acidification of the solution and addition of amyl alcohol and 10% \(\mathrm{H_2O_2}\) turns organic layer blue indicating formation of chromium pentoxide. The oxidation state of chromium in that is"),
  opts("+6", "+10", "+5", "+3"),
  ["A"],
  p("The reactions involved in chromyl chloride test and subsequent formation of chromium pentaoxide are as follows :",
    r"\(\mathrm{Cr_2O_7^{2-} + 6H^+ + 4Cl^- \longrightarrow 2CrO_2Cl_2(g)\ (Red) + 3H_2O}\)",
    r"\(\mathrm{CrO_2Cl_2(g) + 4NaOH(aq) \longrightarrow Na_2CrO_4(aq)\ (Yellow) + 2NaCl + 2H_2O}\)",
    r"\(\mathrm{2Na_2CrO_4(aq)\ (Yellow) + 2H^+ \longrightarrow Na_2Cr_2O_7(aq)\ (Orange) + 2Na^+ + H_2O}\)",
    r"\(\mathrm{Na_2Cr_2O_7 + 4H_2O_2 + 2H^+ \longrightarrow 2CrO_5\ (Blue\ in\ amyl\ alcohol) + 5H_2O + 2Na^+}\)",
    r"Oxidation state of chromium in \(\mathrm{CrO_5}\) is +6.",
    img(33, 10, (245, 192, 375, 318), "butterfly structure of CrO5: Cr with one double-bonded O and two peroxo groups, Cr+6")))

at(10)

q(34, "General Principles and Processes of Isolation of Elements",
  p("Identify the incorrect pair from the following."),
  opts(r"Cryolite – \(\mathrm{Na_3AlF_6}\)", r"Fluoroapatite – \(\mathrm{3Ca_3(PO_4)_2 \cdot CaF_2}\)",
       r"Fluorspar – \(\mathrm{BF_3}\)", r"Carnallite – \(\mathrm{KCl \cdot MgCl_2 \cdot 6H_2O}\)"),
  ["C"],
  p("The correct pairs are",
    r"1. Cryolite – \(\mathrm{Na_3AlF_6}\)",
    r"2. Fluorapatite – \(\mathrm{3Ca_3(PO_4)_2 \cdot CaF_2}\)",
    r"3. Fluorspar – \(\mathrm{CaF_2}\)",
    r"4. Carnallite – \(\mathrm{KCl \cdot MgCl_2 \cdot 6H_2O}\)"))

q(35, "Haloalkanes and Haloarenes",
  p("Given below are two statements : one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A</strong> : Aryl halides cannot be prepared by replacement of hydroxyl group of phenol by halogen atom.",
    "<strong>Reason R</strong> : Phenols react with halogen acids violently.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below."),
  opts("<strong>A</strong> is false but <strong>R</strong> is true",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is true but <strong>R</strong> is false",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>"),
  ["C"],
  p("Assertion is true because aryl halides cannot be prepared by replacement of OH group of phenol by halogen atom, because of the partial double bond character between carbon and oxygen.",
    "Reason is false because phenols do not react with halogen acids."))

q(36, "Biomolecules",
  p("Type of amino acids obtained by hydrolysis of proteins is :"),
  opts(r"\(\beta\)", r"\(\gamma\)", r"\(\delta\)", r"\(\alpha\)"),
  ["D"],
  p(r"Hydrolysis of proteins results in the formation of \(\alpha\)-amino acids only."))

q(37, "Aldehydes, Ketones and Carboxylic Acids",
  p("The final product A formed in the following multistep reaction sequence is",
    img(37, 10, (180, 1062, 565, 1170), "styrene treated with (i) H2O, H+ (ii) CrO3 (iii) H2N-NH2, KOH, heating gives A")),
  opts(img(37, 10, (218, 1178, 335, 1248), "ethylbenzene"),
       img(37, 10, (728, 1170, 940, 1237), "Ph-CH2-CH=N-NH2"),
       img(37, 10, (212, 1262, 390, 1345), "phenylacetic acid Ph-CH2-COOH"),
       img(37, 10, (728, 1240, 885, 1348), "acetophenone hydrazone Ph-C(CH3)=N-NH2")),
  ["A"],
  p(img(37, 11, (180, 128, 730, 402), "styrene undergoes acidic hydration to 1-phenylethanol, CrO3 oxidation to acetophenone, then Wolff-Kishner reduction (H2N-NH2, KOH, heat) to ethylbenzene")))

at(11)

q(38, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Appearance of blood red colour, on treatment of the sodium fusion extract of an organic compound with \(\mathrm{FeSO_4}\) in presence of concentrated \(\mathrm{H_2SO_4}\) indicates the presence of element/s"),
  opts("N and S", "N", "Br", "S"),
  ["A"],
  p(r"Appearance of blood red colour on treatment of sodium fusion extract of an organic compound with \(\mathrm{FeSO_4}\) in presence of conc. \(\mathrm{H_2SO_4}\) is due to the formation of \(\mathrm{[Fe(SCN)]^{2+}}\)",
    r"\(\mathrm{Na + C + N + S \rightarrow NaSCN}\)",
    r"\(\mathrm{Fe^{3+} + SCN^- \rightarrow [Fe(SCN)]^{2+}}\) (Blood red)",
    "This indicates the presence of both N and S in the organic compound."))

q(39, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The difference in energy between the actual structure and the lowest energy resonance structure for the given compound is"),
  opts("hyperconjugation energy", "electromeric energy", "resonance energy", "ionization energy"),
  ["C"],
  p("The difference in energy between the actual structure and the lowest energy resonance structure of the given compound is resonance energy."))

q(40, "The d- and f-Block Elements",
  p(r"In alkaline medium, \(\mathrm{MnO_4^-}\), oxidises \(\mathrm{I^-}\) to"),
  opts(r"\(\mathrm{IO^-}\)", r"\(\mathrm{I_2}\)", r"\(\mathrm{IO_3^-}\)", r"\(\mathrm{IO_4^-}\)"),
  ["C"],
  p(r"In alkaline medium, \(\mathrm{MnO_4^-}\) oxidises \(\mathrm{I^-}\) to \(\mathrm{IO_3^-}\)",
    r"\(\mathrm{2MnO_4^- + I^- + H_2O \longrightarrow 2MnO_2 + IO_3^- + 2OH^-}\)"))

q(41, "Coordination Compounds",
  p("In which one of the following metal carbonyls, CO forms a bridge between metal atoms?"),
  opts(r"\(\mathrm{[Mn_2(CO)_{10}]}\)", r"\(\mathrm{[Co_2(CO)_8]}\)", r"\(\mathrm{[Ru_3(CO)_{12}]}\)", r"\(\mathrm{[Os_3(CO)_{12}]}\)"),
  ["B"],
  p(r"Among the given metal carbonyls, only \(\mathrm{[Co_2(CO)_8]}\) shows bridging CO ligands between two metal atoms.",
    img(41, 11, (278, 1170, 508, 1372), "Co2(CO)8 with two bridging CO groups between the Co atoms and three terminal CO on each Co"),
    "Structures of other metal carbonyls are",
    img(41, 12, (190, 105, 705, 442), "Mn2(CO)10 with a Mn-Mn bond and only terminal CO; Ru3(CO)12 and Os3(CO)12 triangles of metal atoms with only terminal CO")))

at(12)

q(42, "Redox Reactions",
  p("Chlorine undergoes disproportionation in alkaline medium as shown below :",
    r"\(\mathrm{aCl_{2(g)} + bOH^-_{(aq)} \rightarrow cClO^-_{(aq)} + dCl^-_{(aq)} + eH_2O_{(l)}}\)",
    "The values of a, b, c and d in a balanced redox reaction are respectively :"),
  opts("2, 4, 1 and 3", "1, 2, 1 and 1", "2, 2, 1 and 3", "3, 4, 4 and 2"),
  ["B"],
  p(r"The balanced disproportionation reaction of \(\mathrm{Cl_2}\) in alkaline medium is",
    r"\(\mathrm{Cl_2 + 2OH^- \rightarrow ClO^- + Cl^- + H_2O}\)",
    r"\(\therefore\) a = 1, b = 2, c = 1, d = 1"))

q(43, "Hydrocarbons",
  p("Identify product A and product B :",
    img(43, 12, (183, 722, 525, 822), "cyclohexene + Cl2: with hv gives product A, in CCl4 gives product B")),
  opts(img(43, 12, (215, 820, 440, 945), "A: 3,6-dichlorocyclohexene; B: 1,2-dichlorocyclohexane"),
       img(43, 12, (733, 850, 985, 925), "A: 1,2-dichlorocyclohexane; B: 1,2-dichlorocyclohexane"),
       img(43, 12, (215, 950, 420, 1075), "A: 3,6-dichlorocyclohexene; B: 3,6-dichlorocyclohexene"),
       img(43, 12, (733, 950, 945, 1075), "A: 1,2-dichlorocyclohexane; B: 3,6-dichlorocyclohexene")),
  ["A"],
  p(img(43, 12, (180, 1125, 815, 1395), "cyclohexene + Cl2: hv gives A (allylic chlorination, free radical mechanism); in CCl4 gives B, trans-1,2-dichlorocyclohexane (electrophilic addition on alkene)")))

at(13)

q(44, "Amines",
  p("The arenium ion which is not involved in the bromination of Aniline is _______."),
  opts(img(44, 13, (215, 138, 335, 252), "arenium ion with =NH2+ and Br, H on the ortho carbon"),
       img(44, 13, (465, 138, 580, 252), "arenium ion with NH2, Br and H on the ortho carbon and positive charge in the ring"),
       img(44, 13, (729, 130, 805, 285), "arenium ion with =NH2+ and Br, H on the para carbon"),
       img(44, 13, (962, 133, 1075, 258), "arenium ion with NH2, positive charge at ortho and Br, H on the meta carbon")),
  ["D"],
  p(r"Bromination of aniline results in the formation of 2, 4, 6-tribromoaniline because \(\mathrm{NH_2}\) group strongly activates the benzene ring particularly at the ortho and para positions. So, arenium ion will be formed when \(\mathrm{Br_2}\) attacks the ortho and para positions but not the meta position. Therefore arenium ion having Br atom at the meta position will not be involved in the given reaction.",
    img(44, 13, (198, 432, 905, 718), "mechanism of ortho and para bromination of aniline through arenium ions")))

q(45, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements : one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> The first ionisation enthalpy decreases across a period.",
    "<strong>Reason R:</strong> The increasing nuclear charge outweighs the shielding across the period.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> from the options given below :"),
  opts("<strong>A</strong> is true but <strong>R</strong> is false",
       "<strong>A</strong> is false but <strong>R</strong> is true",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>"),
  ["B"],
  p("Assertion is false because the first ionisation enthalpy generally increases across a period barring few exceptions.",
    "Reason is true because the increase in first ionisation enthalpy across a period is due to the increasing nuclear charge outweighs the shielding effect."))

q(46, "Alcohols, Phenols and Ethers",
  p("The major product(P) in the following reaction is",
    img(46, 13, (183, 1116, 670, 1262), "3-vinylphenyl ethyl ether treated with conc. HBr (excess), heat gives (P) major product")),
  opts(img(46, 13, (215, 1262, 345, 1385), "3-(2-bromoethyl)phenol"),
       img(46, 13, (465, 1262, 595, 1385), "1-bromo-3-(2-bromoethyl)benzene"),
       img(46, 13, (725, 1262, 862, 1385), "1-bromo-3-(1-bromoethyl)benzene"),
       img(46, 13, (960, 1262, 1100, 1385), "3-(1-bromoethyl)phenol")),
  ["D"],
  p(img(46, 14, (180, 133, 672, 442), "conc. HBr protonates the ether oxygen and the vinyl group (benzylic carbocation); two Br- give 3-(1-bromoethyl)phenol + CH3CH2Br")))

at(14)

q(47, "Thermodynamics",
  p("Which of the following is not correct?"),
  opts(r"\(\Delta G\) is negative for a spontaneous reaction", r"\(\Delta G\) is positive for a non-spontaneous reaction",
       r"\(\Delta G\) is zero for a reversible reaction", r"\(\Delta G\) is positive for a spontaneous reaction"),
  ["D"],
  p(r"\(\Delta G\) is negative for a spontaneous process, zero for a reversible process and positive for a non- spontaneous process."))

q(48, "Structure of Atom",
  p("The correct set of four quantum numbers for the valence electron of rubidium atom (Z = 37) is:"),
  opts(r"\(5, 0, 0, +\frac{1}{2}\)", r"\(5, 0, 1, +\frac{1}{2}\)", r"\(5, 1, 0, +\frac{1}{2}\)", r"\(5, 1, 1, +\frac{1}{2}\)"),
  ["A"],
  p("The electronic configuration of Rb-atom (Z = 37) is",
    "1s<sup>2</sup>2s<sup>2</sup>2p<sup>6</sup>3s<sup>2</sup>3p<sup>6</sup>3d<sup>10</sup>4s<sup>2</sup>4p<sup>6</sup>5s<sup>1</sup>",
    "The values of four quantum numbers of the valence electron of Rb-atom are",
    r"\(n = 5, l = 0, m = 0, s = +\frac{1}{2}\)"))

q(49, "The d- and f-Block Elements",
  p(r"\(\mathrm{KMnO_4}\) decomposes on heating at 513K to form \(\mathrm{O_2}\) along with"),
  opts(r"\(\mathrm{K_2MnO_4}\) & \(\mathrm{MnO_2}\)", r"\(\mathrm{K_2MnO_4}\) & Mn", r"\(\mathrm{MnO_2}\) & \(\mathrm{K_2O_2}\)", r"Mn & \(\mathrm{KO_2}\)"),
  ["A"],
  p(r"\(\mathrm{KMnO_4}\) decomposes on heating at 513 K as per the following reaction",
    r"\(\mathrm{2KMnO_4 \xrightarrow{513\ K} K_2MnO_4 + MnO_2 + O_2}\)",
    r"Therefore, \(\mathrm{K_2MnO_4}\) and \(\mathrm{MnO_2}\) are formed alongwith \(\mathrm{O_2}\)."))

q(50, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The interaction between \(\pi\) bond and lone pair of electrons present on an adjacent atom is responsible for"),
  opts("Hyperconjugation", "Inductive effect", "Resonance effect", "Electromeric effect"),
  ["C"],
  p(r"The interaction between \(\pi\) bond and lone pair of electrons present on adjacent atom is responsible for ‘Resonance effect’.",
    img(50, 14, (188, 1295, 708, 1402), "resonance structures of phenol")))

at(15)

q(51, "Solutions",
  p(r"The osmotic pressure of a dilute solution is \(7 \times 10^5\) Pa at 273K. Osmotic pressure of the same solution at 283K is ______ \(\times 10^4\) Nm<sup>–2</sup>."),
  [], {"value": 73, "tolerance": 0},
  p(r"\(P_1\), osmotic pressure at 273K = \(7 \times 10^5\) Pa",
    r"\(P_2\), osmotic pressure at 283K is given by",
    r"\(\frac{P_2}{P_1} = \frac{T_2}{T_1}\) \((P \propto T)\)",
    r"\(P_2 = 7 \times 10^5 \times \frac{283}{273} = 72.56 \times 10^4\) Pa \(\simeq 73 \times 10^4\) Nm<sup>–2</sup>"))

q(52, "Electrochemistry",
  p(r"The mass of zinc produced by the electrolysis of zinc sulphate solution with a steady current of 0.015 A for 15 minutes is ______ \(\times 10^{-4}\) g. (Atomic mass of zinc = 65.4 amu)"),
  [], {"value": 46, "tolerance": 0},
  p("I = 0.015 amp",
    r"\(t = 15 \times 60 = 900\) sec",
    r"\(Q = I \times t = 0.015 \times 900\) C = 13.5 C \(= \frac{13.5}{96500}\) F",
    r"\(\mathrm{Zn^{2+} + 2e \rightarrow Zn}\)",
    r"Number of moles of Zn produced = \(\frac{13.5}{2 \times 96500}\)",
    r"Mass of Zn produced = \(\frac{13.5 \times 65.4}{2 \times 96500}\) g \(= 45.75 \times 10^{-4}\) g \(\simeq 46 \times 10^{-4}\) g"))

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Number of compounds among the following which contain sulphur as heteroatom is ______.",
    "Furan, Thiophene, Pyridine, Pyrrole, Cysteine, Tyrosine"),
  [], {"value": 2, "tolerance": 0},
  p("The structures of the given compounds are",
    img(53, 15, (180, 968, 645, 1385), "structures of furan, thiophene, pyridine, pyrrole, cysteine (HS-CH2-CH(NH2)-COOH) and tyrosine"),
    "Number of compounds containing S-atom = 2"))

at(16)

q(54, "Aldehydes, Ketones and Carboxylic Acids",
  p("From the compounds given below, number of compounds which give positive Fehling’s test is ______.",
    "Benzaldehyde, Acetaldehyde, Acetone, Acetophenone, Methanal, 4-nitrobenzaldehyde, cyclohexane carbaldehyde."),
  [], {"value": 3, "tolerance": 0},
  p("Fehling’s test is given by aliphatic aldehydes only.",
    "The following compounds give positive Fehling’s test.",
    "Acetaldehyde, Methanal, Cyclohexane carbaldehyde"))

q(55, "Chemical Kinetics",
  p(r"For a reaction taking place in three steps at same temperature, overall rate constant \(K = \frac{K_1K_2}{K_3}\). If \(E_{a_1}\), \(E_{a_2}\) and \(E_{a_3}\) are 40, 50 and 60 kJ/mol respectively, the overall Ea is __________ kJ/mol."),
  [], {"value": 30, "tolerance": 0},
  p("The rate constant of a three steps reaction is",
    r"\(K = \frac{K_1K_2}{K_3}\)",
    r"If \(E_{a_1}\), \(E_{a_2}\) and \(E_{a_3}\) are activation energies of three steps respectively then",
    r"\(E_{a_1} = 40\) kJ mol<sup>–1</sup>, \(E_{a_2} = 50\) kJ mol<sup>–1</sup>, \(E_{a_3} = 60\) kJ mol<sup>–1</sup>",
    r"Using Arrhenius equation, \(K = Ae^{-E_a/RT}\)",
    r"\(E_a = E_{a_1} + E_{a_2} - E_{a_3} = 40 + 50 - 60 = 30\) kJ mol<sup>–1</sup>"))

q(56, "Chemical Bonding and Molecular Structure",
  p("Number of compounds with one lone pair of electrons on central atom amongst following is ________",
    r"\(\mathrm{O_3, H_2O, SF_4, ClF_3, NH_3, BrF_5, XeF_4}\)"),
  [], {"value": 4, "tolerance": 0},
  p("The structures of the given compounds are",
    img(56, 16, (183, 756, 665, 1132), "structures of O3, H2O, SF4, NH3, BrF5 and XeF4 showing lone pairs on the central atom"),
    r"\(\therefore\) No. of compounds with one lone pair of electrons on central atom = 4"))

q(57, "Equilibrium",
  p(r"For the reaction \(\mathrm{N_2O_{4(g)} \rightleftharpoons 2NO_{2(g)}}\), \(K_p\) = 0.492 atm at 300 K. \(K_C\) for the reaction at same temperature is ________ \(\times 10^{-2}\). (Given : R = 0.082 L atm mol<sup>–1</sup> K<sup>–1</sup>)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{N_2O_4(g) \rightleftharpoons 2NO_2(g)}\) \(K_p\) = 0.492 atm at 300 K",
    r"\(K_p = K_c(RT)^{\Delta n_g}\)",
    r"\(0.492 = K_c(0.082 \times 300)\) \((\because \Delta n_g = 1)\)",
    r"\(K_c = \frac{0.492}{24.6} = 2 \times 10^{-2}\)"))

at(17)

q(58, "Some Basic Concepts of Chemistry",
  p(r"A solution of \(\mathrm{H_2SO_4}\) is 31.4% \(\mathrm{H_2SO_4}\) by mass and has a density of 1.25g/mL. The molarity of the \(\mathrm{H_2SO_4}\) solution is ______M (nearest integer)",
    r"[Given molar mass of \(\mathrm{H_2SO_4}\) = 98g mol<sup>–1</sup>]"),
  [], {"value": 4, "tolerance": 0},
  p(r"Density of \(\mathrm{H_2SO_4}\) solution = 1.25 g mL<sup>–1</sup>",
    r"Mass percentage of \(\mathrm{H_2SO_4}\) = 31.4 %",
    r"Mass of 1 L \(\mathrm{H_2SO_4}\) solution = 1250 g",
    r"Mass of \(\mathrm{H_2SO_4}\) in 1L solution = \(\frac{1250 \times 31.4}{100}\) g",
    r"Molarity of \(\mathrm{H_2SO_4}\) solution = \(\frac{1250 \times 31.4}{98 \times 100} = 4.00\) M"))

q(59, "Chemical Bonding and Molecular Structure",
  p("The number of species from the following which are paramagnetic and with bond order equal to one is ______.",
    r"\(\mathrm{H_2, He_2^+, O_2^+, N_2^{2-}, O_2^{2-}, F_2, Ne_2^+, B_2}\)"),
  [], {"value": 1, "tolerance": 0},
  p("According to M.O. theory electronic configurations of the given species are",
    r"<table><tr><th>Species</th><th>Configuration</th><th>Bond order</th><th>Nature</th></tr>"
    r"<tr><td>\(\mathrm{H_2}\)</td><td>\(\sigma_{1s}^2\)</td><td>1</td><td>Diamagnetic</td></tr>"
    r"<tr><td>\(\mathrm{He_2^+}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*1}\)</td><td>0.5</td><td>Paramagnetic</td></tr>"
    r"<tr><td>\(\mathrm{O_2^+}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*2}\sigma_{2s}^2\sigma_{2s}^{*2}\sigma_{2p_z}^2\pi_{2p_x}^2\pi_{2p_y}^2\pi_{2p_x}^{*1}\)</td><td>2.5</td><td>Paramagnetic</td></tr>"
    r"<tr><td>\(\mathrm{N_2^{2-}}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*2}\sigma_{2s}^2\sigma_{2s}^{*2}\sigma_{2p_z}^2\pi_{2p_x}^2\pi_{2p_y}^2\pi_{2p_x}^{*1}\pi_{2p_y}^{*1}\)</td><td>2.0</td><td>Paramagnetic</td></tr>"
    r"<tr><td>\(\mathrm{F_2, O_2^{2-}}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*2}\sigma_{2s}^2\sigma_{2s}^{*2}\sigma_{2p_z}^2\pi_{2p_x}^2\pi_{2p_y}^2\pi_{2p_x}^{*2}\pi_{2p_y}^{*2}\)</td><td>1.0</td><td>Diamagnetic</td></tr>"
    r"<tr><td>\(\mathrm{Ne_2^+}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*2}\sigma_{2s}^2\sigma_{2s}^{*2}\sigma_{2p_z}^2\pi_{2p_x}^2\pi_{2p_y}^2\pi_{2p_x}^{*2}\pi_{2p_y}^{*2}\sigma_{2p_z}^{*1}\)</td><td>0.5</td><td>Paramagnetic</td></tr>"
    r"<tr><td>\(\mathrm{B_2}\)</td><td>\(\sigma_{1s}^2\sigma_{1s}^{*2}\sigma_{2s}^2\sigma_{2s}^{*2}\pi_{2p_x}^1\pi_{2p_y}^1\)</td><td>1.0</td><td>Paramagnetic</td></tr></table>",
    r"No. of species which are paramagnetic and with bond order equal to one is 1 i.e. only \(\mathrm{B_2}\)."))

at(18)

q(60, "Hydrocarbons",
  p("Consider the given reaction. The total number of oxygen atom/s present per molecule of the product (P) is _______.",
    img(60, 18, (183, 172, 548, 280), "trans-but-2-ene treated with (i) O3 (ii) Zn + H2O gives (P) product")),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{CH_3CH{=}CHCH_3 \xrightarrow[(ii)\ Zn,\ H_2O]{(i)\ O_3} 2CH_3CHO}\) (P)",
    "No. of O-atom present per molecule of (P) = 1"),
  note="Solution corrected: source drew the product as CH3(H)C=C; reductive ozonolysis gives acetaldehyde CH3CHO.")

paper.save()
