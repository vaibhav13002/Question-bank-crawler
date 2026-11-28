"""7 Apr 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Coordination Compounds",
  p(r"An octahedral complex having molecular composition \(\mathrm{Co.5NH_3.Cl.SO_4}\) has two isomers A and B. The solution of A gives a white precipitate with \(\mathrm{AgNO_3}\) solution and the solution of B gives white precipitate with \(\mathrm{BaCl_2}\) solution. The type of isomerism exhibited by the complex is,"),
  opts("Linkage isomerism", "Ionisation isomerism", "Co-ordinate isomerism", "Geometrical isomerism"),
  ["B"],
  p(r"(A) Complex is \(\mathrm{[Co(NH_3)_5(SO_4)]Cl}\)", r"(B) Complex is \(\mathrm{[Co(NH_3)_5Cl]SO_4}\)", "Both (A) and (B) are ionisation isomers."))

q(52, "The d- and f-Block Elements",
  p(r"The first transition series metal 'M' has the highest enthalpy of atomisation in its series. One of its aquated ion (\(\mathrm{M^{n+}}\)) exists in green colour. The nature of the oxide formed by the above \(\mathrm{M^{n+}}\) ion is :"),
  opts("neutral", "amphoteric", "acidic", "basic"),
  ["D"],
  p(r"In 3d series vanadium has highest enthalpy of atomization and colour of \(\mathrm{V^{3+}}\) is green.", r"Oxide form by \(\mathrm{V^{3+}}\) is \(\mathrm{V_2O_3}\) (Basic oxide)"))

q(53, "The d- and f-Block Elements",
  p("The number of valence electrons present in the metal among Cr, Co, Fe and Ni which has the lowest enthalpy of atomisation is"),
  opts("10", "8", "6", "9"),
  ["C"],
  p("Out of Cr, Co, Fe and Ni", "Chromium has lowest heat of atomisation", r"\(\mathrm{Cr = [Ar]3d^5 4s^1}\)", r"\(\therefore\) Total six valance electron in Cr."))

q(54, "The p-Block Elements",
  p(r"When a salt is treated with sodium hydroxide solution it gives gas X. On passing gas X through reagent Y a brown coloured precipitate is formed. X and Y respectively, are"),
  opts(r"X = \(\mathrm{NH_4Cl}\) and Y = KOH", r"X = \(\mathrm{NH_3}\) and Y = HgO",
       r"X = HCl and Y = \(\mathrm{NH_4Cl}\)", r"X = \(\mathrm{NH_3}\) and Y = \(\mathrm{K_2HgI_4}\) + KOH"),
  ["D"],
  p(r"\(\mathrm{NH_4^+ + NaOH \longrightarrow H_2O + NH_3 \uparrow}\)",
    r"\(\mathrm{2[HgI_4]^{2-} + NH_3 + 3OH^- \longrightarrow HgO.Hg(NH_2)I + 7I^- + 2H_2O}\) (\(\mathrm{HgO.Hg(NH_2)I}\) is the brown ppt.)"))

q(55, "Structure of Atom",
  p(img(55, 2, (178, 1145, 750, 1370), "visible spectrum with wavelength scale 400 to 750 nm", level=252),
    r"Which of the following statements are correct, if the threshold frequency of caesium is \(5.16 \times 10^{14}\) Hz ?",
    "(A) When Cs is placed inside a vacuum chamber with an ammeter connected to it and yellow light is focused on Cs, the ammeter shows the presence of current.",
    "(B) When the brightness of the yellow light is dimmed, the value of the current in the ammeter is reduced.",
    "(C) When a red light is used instead of the yellow light, the current produced is higher with respect to the yellow light.",
    "(D) When a blue light is used, the ammeter shows the formation of current.",
    "(E) When a white light is used, the ammeter shows formation of current.",
    "Choose the correct answer from the option given below :"),
  opts("B, C and D only", "A, C, D and E only", "A, B, D and E only", "A, D and E only"),
  ["C"],
  p(r"\(\lambda = \frac{c}{\nu} = \frac{3 \times 10^8}{5.16 \times 10^{14}} = 581.39\) nm",
    r"* \(\lambda_{\text{photon}}\) is near and below yellow light it can show photoelectric effect.",
    "* If intensity of light decreases photocurrent decreases.",
    "* Red light will not produce photoelectric effect.",
    r"* \(\nu_{\text{blue}} \gt \nu_{\text{yellow}}\) so photoelectric current will be produced.",
    "* White light contain all frequencies so it will show photoelectric current.",
    "Correct statements are A, B, D and E."),
  note="Checked: the source prints 3 x 10 in the working for c; read as 3 x 10^8 m/s (the result 581.39 nm confirms it).")

at(3)

q(56, "Amines",
  p("Which of the following amine(s) show(s) positive carbylamine test ?",
    "(A) " + img(56, 3, (200, 738, 325, 802), "aniline (phenylamine)"),
    r"(B) \(\mathrm{(CH_3)_2NH}\)", r"(C) \(\mathrm{CH_3NH_2}\)", r"(D) \(\mathrm{(CH_3)_3N}\)",
    "(E) " + img(56, 3, (200, 892, 335, 985), "N-methylaniline"),
    "Choose the correct answer from the options given below :"),
  opts("C only", "A and C only", "B, C and D only", "A and E only"),
  ["B"],
  p(r"Only Primary Amine \(\mathrm{-NH_2}\) give this test."))

q(57, "States of Matter",
  p("At the sea level, the dry air mass percentage composition is given an nitrogen gas : 70.0, oxygen gas : 27.0 and argon gas : 3.0. If total pressure is 1.15 atm, then calculate the ratio of following respectively :",
    "(i) partial pressure of nitrogen gas to partial pressure of oxygen gas",
    "(ii) partial pressure of oxygen gas to partial pressure of argon gas",
    r"(Given : Molar mass of N, O and Ar are 14, 16 and 40 g mol<sup>−1</sup> respectively.)"),
  opts("4.26, 19.3", "2.96, 11.2", "2.59, 11.85", "5.46, 17.8"),
  ["B"],
  p(r"\(\frac{P_{N_2}}{P_{O_2}} = \frac{X_{N_2} \cdot P_T}{X_{O_2} \cdot P_T} = \frac{n_{N_2}}{n_{O_2}}\) {using Dalton's law of partial pressure}",
    r"\(= \frac{70/28}{27/32} = 2.96\)",
    r"\(\frac{P_{O_2}}{P_{Ar}} = \frac{n_{O_2}}{n_{Ar}} = \frac{27/32}{3/40} = 11.25\)"),
  note="Checked: working gives 11.25 for the second ratio; option (2) prints 11.2, accepted as the rounded value.")

at(4)

q(58, "Alcohols, Phenols and Ethers",
  p(r"Which of the following compounds is least likely to give effervescence of \(\mathrm{CO_2}\) in presence of aq. \(\mathrm{NaHCO_3}\)?"),
  opts(img(58, 4, (200, 378, 330, 518), "3-nitrophenol"),
       img(58, 4, (634, 390, 810, 498), "4-nitrobenzoic acid"),
       img(58, 4, (200, 520, 383, 686), "2,4,6-trinitrophenol (picric acid)"),
       r"\(\mathrm{Ph{-}\overset{(+)}{N}H_3\,\overset{(-)}{Cl}}\)"),
  ["A"],
  p(img(58, 4, (178, 718, 300, 858), "3-nitrophenol"),
    r"is weak acid moreover \(\mathrm{-NO_2}\) exerts only \(-I\) effect here."))

q(59, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Dimethyl ether is completely soluble in water. However, diethyl ether is soluble in water to a very small extent.",
    "<strong>Statement II :</strong> Sodium metal can be used to dry diethyl ether and not ethyl alcohol.",
    "In the light of given statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are False", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["B"],
  p(r"Increase in Hydrocarbon part decreases \(\mathrm{H_2O}\) solubility. Na metal test is not given by ether due to absence of acidic H."))

at(5)

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is the correct IUPAC name of given organic compound (X) ?",
    img(60, 5, (490, 165, 710, 335), "compound X: CH3-C(CH3)=CH-CH2Br, drawn as H3C and CH3 on one alkene carbon, H and CH2Br on the other")),
  opts("3-Bromo-3-methylprop-2-ene", "4-Bromo-3-methylbut-2-ene", "1-Bromo-2-methylbut-2-ene", "2-Bromo-2-methylbut-2-ene"),
  ["C"],
  p("Lowest locant rule."))

q(61, "Equilibrium",
  p(r"An aqueous solution of HCl with pH 1.0 is diluted by adding equal volume of water (ignoring of water). The pH of HCl solution would (Given log 2 = 0.30)"),
  opts("increase to 2", "reduce to 0.5", "remain same", "increase to 1.3"),
  ["D"],
  p(r"\(\mathrm{HCl_{(aq)}}\) pH = 1; \(\mathrm{[H^+]} = 10^{-1}\)", "If equal volume of water is added concentration will become half.",
    r"\(\mathrm{[H^+]_{sol.}} = \frac{10^{-1}}{2}\)", "pH = 1.3"))

q(62, "The p-Block Elements",
  p(r"The group 14 elements A and B have the first ionisation enthalpy values of 708 and 715 kJ mol<sup>−1</sup> respectively. The above values are lowest among their group members. The nature of their ions \(\mathrm{A^{2+}}\) and \(\mathrm{B^{4+}}\) respectively is"),
  opts("both oxidising", "reducing and oxidising", "oxidising and reducing", "both reducing"),
  ["B"],
  p("As per given information of ionisation energy", "A = Sn &amp; B = Pb",
    r"\(\mathrm{A^{+2} = Sn^{+2}}\) = Reducing agent", r"\(\mathrm{B^{+4} = Pb^{4+}}\) = Oxidising agent"))

at(6)

q(63, "Haloalkanes and Haloarenes",
  p("The reaction which cannot be applied to prepare and alkene by elimination, are",
    "(A) " + img(63, 6, (172, 152, 440, 265), "2-bromo-1-methylcyclohexane (Br on the ring carbon next to the methyl-bearing carbon) with NaOEt"),
    "(B) " + img(63, 6, (172, 262, 600, 348), "2-bromobutane, CH3-CH2-CHBr-CH3, with KOH (aq)"),
    "(C) " + img(63, 6, (172, 365, 520, 500), "tert-butyl bromide, (CH3)3C-Br, with NaOMe"),
    "(D) " + img(63, 6, (172, 500, 455, 588), "phenol with Na2Cr2O7 / H2SO4"),
    "(E) " + img(63, 6, (172, 588, 505, 715), "tert-butyl alcohol, (CH3)3C-OH, with Cu at 573 K"),
    "Choose the correct answer from the options given below :"),
  opts("A, C &amp; D only", "B &amp; D only", "B &amp; E only", "B, C &amp; D only"),
  ["B"],
  p(r"aq. KOH does \(\mathrm{S_N2}\) reaction with secondary halides. Phenol gets oxidised to benzoquinone."))

q(64, "Biomolecules",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> D-(+)-glucose + D-(+) fructose \(\xrightarrow{-H_2O}\) Sucrose",
    r"sucrose \(\xrightarrow{\text{hydrolysis}}\) D-(+) glucose + D-(+) fructose",
    "<strong>Statement II :</strong> Invert sugar is formed during sucrose hydrolysis",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["B"],
  p("Fact property of sucrose."))

q(65, "Chemical Kinetics",
  p(r"Reaction \(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\) is a first order reaction. It was started with pure A",
    img(65, 6, (145, 1207, 625, 1300), "table: at t = 10 min the pressure of the system is 160 mm Hg; at t = infinity it is 240 mm Hg"),
    "Which of the following option is incorrect ?"),
  opts("Initial pressure of A is 80 mm Hg", "The reaction never goes to completion",
       r"Rate constant of the reaction is 1.693 min<sup>−1</sup>", "Partial pressure of A after 10 minute is 40 mm Hg"),
  ["C"],
  p(r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\)",
    r"t = 0: \(P_0\); t = \(\infty\): 0, \(2P_0\), \(P_0\)",
    r"\(P_\infty = 3P_0 = 240\), \(P_0 = 80\) mm of Hg",
    r"\(Kt = \ln\left(\frac{P_\infty - P_0}{P_\infty - P_t}\right)\)",
    r"\(K \times 10 = \ln\left(\frac{240 - 80}{240 - 160}\right)\)",
    r"\(K = \frac{\ln 2}{10} = 0.0693\ \mathrm{min^{-1}}\)"))

at(7)

q(66, "Thermodynamics",
  p(r"Total enthalpy change for freezing of 1 mol of water at 10°C to ice at −10°C is _____",
    r"(Given : \(\Delta_{fus}H = x\) kJ/mol",
    r"\(C_p[\mathrm{H_2O(l)}] = y\) J mol<sup>−1</sup> K<sup>−1</sup>",
    r"\(C_p[\mathrm{H_2O(s)}] = z\) J mol<sup>−1</sup> K<sup>−1</sup>"),
  opts(r"\(-x - 10y - 10z\)", r"\(10(100x + y + z)\)", r"\(-10(100x + y + z)\)", r"\(x - 10y - 10z\)"),
  ["C"],
  p(img(66, 7, (170, 735, 600, 890), "thermodynamic cycle: water at 10 C cooled to water at 0 C (n Cp(l) dT), frozen to ice at 0 C, then cooled to ice at -10 C (n Cp(s) dT)"),
    r"\(\Delta H = 1 \times y(0 - 10) - x \times 1000 + 1 \times z(-10^\circ - 0^\circ)\)",
    r"\(\Delta H = -10(100x + y + z)\) Joule"))

q(67, "Chemical Kinetics",
  p("A person's wound was exposed to some bacteria and then bacterial growth started to happen at the same place. The wound was later treated with some antibacterial medicine and the rate of bacterial decay (r) was found to be proportional with the square of the existing number of bacteria at any instance. Which of the following set of graphs correctly represents the 'before' and 'after' situation of the application of the medicine ?",
    r"[Given : N = No. of bacteria, t = time, bacterial growth follows 1<sup>st</sup> order kinetics.]"),
  opts(img(67, 7, (172, 1165, 600, 1355), "option 1: before, N/N0 rises exponentially from 1 against t; after, r against N is a rising curve (parabola) through the origin"),
       img(67, 7, (605, 1165, 1020, 1355), "option 2: before, N/N0 rises exponentially from 1 against t; after, r against N is a straight line through the origin"),
       img(67, 8, (172, 125, 600, 315), "option 3: before, N/N0 rises exponentially from 1 against t; after, r against N is a rising curve (parabola) through the origin"),
       img(67, 8, (605, 125, 1020, 315), "option 4: before, N/N0 rises exponentially from 1 against t; after, r against N is a decreasing curve")),
  ["C"],
  p("Before applying medicine",
    r"\(\frac{dA}{dt} = K[A]\) (first order growth) (Rate law)",
    r"\(\frac{A}{A_0} = \frac{N}{N_0} = e^{kt}\)",
    "* After applying medicine", r"Active Bacteria \(\longrightarrow\) Inactive Bacteria (A) (B)",
    r"\(r = \frac{dA}{dt} = K[A]^2\) (Rate law)", r"\(y = kx^2\) parabola"))

at(8)

q(68, "Electrochemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Mohr's salt is composed of only three types of ions-ferrous, ammonium and sulfate.",
    r"<strong>Statement II :</strong> If the molar conductance at infinite dilution for ferrous, ammonium and sulfate ions are \(x_1\), \(x_2\) and \(x_3\) S cm<sup>2</sup> mol<sup>−1</sup>, respectively then the molar conductance for Mohr's salt solution at infinite dilution would be given by \(x_1 + x_2 + 2x_3\)",
    "In the light of the given statements, choose the correct answer from the options give below :"),
  opts("Statement I is true but Statement II are false", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["A"],
  p(r"Mohr's salt : \(\mathrm{FeSO_4.(NH_4)_2SO_4.6H_2O}\)", "using kohlrousch law",
    r"\(\lambda_m^\infty\) (Mohr's salt) = \(x_1 + 2x_2 + 3x_3\)"))

q(69, "Chemical Bonding and Molecular Structure",
  p(r"Match the <strong>List-I</strong> with <strong>List-II</strong>",
    img(69, 8, (172, 1035, 742, 1230), "table. List-I Molecule/ion: A. ICl2-, B. H2O, C. SO2, D. XeF4. List-II Bond pair : lone pair (on the central atom): I. 4 : 2, II. 4 : 1, III. 2 : 3, IV. 2 : 2"),
    "Choose the correct answer from the options given below :"),
  opts("A-IV, B-III, C-II, D-I", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II"),
  ["C"],
  p(img(69, 9, (170, 125, 500, 525), "structures with lone pairs: ICl2- has 2 bond pairs and 3 lone pairs (2:3); H2O 2:2; SO2 4:1 (double bonds counted as 2 bond pairs each); XeF4 4:2")))

at(9)

q(70, "Hydrocarbons",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Ozonolysis followed by treatment with Zn, H<sub>2</sub>O of cis-2-butene gives ethanal.",
    "<strong>Statement II :</strong> The product obtained by ozonolysis followed by treatment with Zn, H<sub>2</sub>O of 3, 6-dimethyloct-4-ene has no chiral carbon atom.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II are true"),
  ["A"],
  p(img(70, 9, (170, 905, 610, 1020), "3,6-dimethyloct-4-ene with O3, Zn gives 2-methylbutanal, CH3CH2CH(CH3)CH=O, which has one chiral carbon"),
    "1 chiral carbon"))

q(71, "Solutions",
  p(r"The percentage dissociation of a salt (\(\mathrm{MX_3}\)) solution at given temperature (van't Hoff factor i = 2) is ______% (Nearest integer)"),
  [], {"value": 33, "tolerance": 0},
  p(r"\(\mathrm{MX_3 \longrightarrow M^{+3} + 3X^-}\)", r"\(i = 1 + (n - 1)\alpha\)", r"\(i = 1 + (4 - 1)\alpha = 2\)",
    r"\(\alpha = \frac{1}{3} = 33.33\% \approx 33\%\)"))

at(10)

q(72, "Biomolecules",
  p("Thyroxine, the hormone has given below structure",
    img(72, 10, (310, 155, 720, 308), "structure of thyroxine: 4-hydroxy-3,5-diiodophenyl ether linked to a 3,5-diiodophenyl ring bearing CH2-CH(NH2)-COOH"),
    "The percentage of iodine in thyroxine is ______% (nearest integer)"),
  [], {"value": 65, "tolerance": 0}, None)

q(73, "Electrochemistry",
  p(r"1 Faraday electricity was passed through \(\mathrm{Cu^{2+}}\) (1.5 M, 1 L)/Cu and 0.1 Faraday was passed through \(\mathrm{Ag^+}\) (0.2 M, 1 L)/Ag electrolytic cells. After this the two cells were connected as shown below to make an electrochemical cell. The emf of the cell thus formed at 298 K is ______ mV (nearest integer)",
    img(73, 10, (442, 478, 750, 680), "cell: Cu electrode in Cu2+(aq) and Ag electrode in Ag+(aq), joined by a salt bridge and an ammeter"),
    r"Given : \(E^\circ_{Cu^{2+}/Cu} = 0.34\) V",
    r"\(E^\circ_{Ag^+/Ag} = 0.8\) V",
    r"\(\frac{2.303RT}{F} = 0.06\) V"),
  [], {"value": 400, "tolerance": 0},
  p(r"\(\mathrm{Cu^{+2} + 2e^- \longrightarrow Cu}\) (1 farraday = charge on 1 mole electron)",
    r"t = 0: 1.5, 1 mol; t = 1: 1, –, 0.5 mol",
    r"\(\mathrm{[Cu^{+2}]}\) = 1 M after electrolysis",
    r"\(\mathrm{Ag^+ + e^- \longrightarrow Ag}\)",
    "t = 0: 0.2, 0.1 mol; t = 1: 0.1, –, –",
    r"\(\mathrm{[Ag^+]}\) = 0.1 M after electrolysis",
    r"Cell reaction \(\mathrm{Cu(s) + 2Ag^+_{(aq)} \longrightarrow Cu^{+2}_{(aq)} + 2Ag(s)}\)",
    r"\(E = E^\circ - \frac{0.06}{n}\log\frac{[Cu^{+2}]}{[Ag^+]^2}\)",
    r"\(E = (0.8 - 0.34) - \frac{0.06}{2}\log\frac{1}{(0.1)^2} = 0.4\) V",
    "correct answer = 400 mV"))

at(11)

q(74, "Coordination Compounds",
  p(r"The number of paramagnetic complexes among \(\mathrm{[FeF_6]^{3-}}\), \(\mathrm{[Fe(CN)_6]^{3-}}\), \(\mathrm{[Mn(CN)_6]^{3-}}\), \(\mathrm{[Co(C_2O_4)_3]^{3-}}\), \(\mathrm{[MnCl_6]^{3-}}\) and \(\mathrm{[CoF_6]^{3-}}\), which involved \(\mathrm{d^2sp^3}\) hybridization is ______"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[FeF_6]^{3-}}\): Paramagnetic, \(sp^3d^2\)",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\): Paramagnetic, \(d^2sp^3\)",
    r"\(\mathrm{[Mn(CN)_6]^{3-}}\): Paramagnetic, \(d^2sp^3\)",
    r"\(\mathrm{[Co(C_2O_4)_3]^{3-}}\): Diamagnetic, \(d^2sp^3\)",
    r"\(\mathrm{[MnCl_6]^{3-}}\): Paramagnetic, \(sp^3d^2\)",
    r"\(\mathrm{[CoF_6]^{3-}}\): Paramagnetic, \(sp^3d^2\)",
    r"Only \(\mathrm{[Fe(CN)_6]^{3-}}\) and \(\mathrm{[Mn(CN)_6]^{3-}}\) are paramagnetic and \(d^2sp^3\) hybridisation of metal."))

q(75, "Some Basic Concepts of Chemistry",
  p(r"An organic compound weighing 500 mg, produced 220 mg of \(\mathrm{CO_2}\), on complete combustion. The percentage composition of carbon in the compounds is ______% (nearest integer)",
    r"(Given molar mass in g mol<sup>−1</sup> of C : 12, O : 16)"),
  [], {"value": 12, "tolerance": 0},
  p(r"\(\% = \frac{220}{500} \times \frac{12}{44} \times 100 = 12\)"))

paper.save()
