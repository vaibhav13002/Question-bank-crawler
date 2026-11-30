"""24 Jan 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-answers PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-24-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Chemical Bonding and Molecular Structure",
  p(r"What is the number of unpaired electron(s) in the highest occupied molecular orbital of the following species : \(\mathrm{N_2}\) ; \(\mathrm{N_2^+}\) ; \(\mathrm{O_2}\) ; \(\mathrm{O_2^+}\) ?"),
  opts("0, 1, 2, 1", "2, 1, 2, 1", "0, 1, 0, 1", "2, 1, 0, 1"),
  ["A"],
  p("<strong>Species — number of unpaired electrons</strong>",
    r"\(\mathrm{N_2}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\pi 2p_x^2 = \pi 2p_y^2)(\sigma 2p_z)^2\) — 0",
    r"\(\mathrm{N_2^+}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\pi 2p_x^2 = \pi 2p_y^2)(\sigma 2p_z)^1\) — 1",
    r"\(\mathrm{O_2}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\sigma 2p_z)^2 (\pi 2p_x^2 = \pi 2p_y^2)(\pi^* 2p_x^1 = \pi^* 2p_y^1)\) — 2",
    r"\(\mathrm{O_2^+}\): \((\sigma 1s)^2 (\sigma^* 1s)^2 (\sigma 2s)^2 (\sigma^* 2s)^2 (\sigma 2p_z)^2 (\pi 2p_x^2 = \pi 2p_y^2)(\pi^* 2p_x^1 = \pi^* 2p_y^0)\) — 1"))

q(32, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements, one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<strong>Assertion A :</strong> Benzene is more stable than hypothetical cyclohexatriene",
    r"<strong>Reason R :</strong> The delocalized \(\pi\) electron cloud is attracted more strongly by nuclei of carbon atoms.",
    "In the light of the above statements, choose the correct answer from the option"),
  opts("A is false but R is true", "Both A and R are correct but R is not the correct explanation of A",
       "A is true but R is false", "Both A and R are correct and R is the correct explanation of A."),
  ["D"],
  p("Benzene has resonance energy 36 Kcal per mole."))

q(33, "The d- and f-Block Elements",
  p("Which one amongst the following are good oxidizing agents ?",
    r"A. \(\mathrm{Sm^{2+}}\)", r"B. \(\mathrm{Ce^{2+}}\)", r"C. \(\mathrm{Ce^{4+}}\)", r"D. \(\mathrm{Tb^{4+}}\)",
    "Choose the most appropriate answer from the option given below :"),
  opts("D only", "C and D only", "C only", "A and B only"),
  ["B"],
  p(r"Both \(\mathrm{Ce^{4+}}\) and \(\mathrm{Tb^{4+}}\) act as oxidising agent."))

q(34, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which will undergo deprotonating most readily in basic medium",
    img(34, 2, (170, 1103, 1010, 1185), "(a) pentane-2,4-dione CH3COCH2COCH3; (b) dimethyl malonate MeO-CO-CH2-CO-OMe; (c) methyl acetoacetate CH3COCH2COOMe")),
  opts("Both a and c", "a only", "b only", "c only"),
  ["B"],
  p("Most stable anion is produced by", img(34, 2, (470, 1262, 590, 1335), "pentane-2,4-dione, structure (a)")))

at(3)

q(35, "Redox Reactions",
  p("In which of the following reaction the hydrogen peroxide acts as a reducing agent ?"),
  opts(r"\(\mathrm{PbS + 4H_2O_2 \longrightarrow PbSO_4 + 4H_2O}\)",
       r"\(\mathrm{2Fe^{2+} + H_2O_2 \longrightarrow 2Fe^{3+} + 2OH^-}\)",
       r"\(\mathrm{HOCl + H_2O_2 \longrightarrow H_3O^+ + Cl^- + O_2}\)",
       r"\(\mathrm{Mn^{2+} + H_2O_2 \longrightarrow Mn^{4+} + 2OH^-}\)"),
  ["C"],
  p(r"\(\mathrm{HOCl + H_2O_2 \longrightarrow H_3O^+ + Cl^- + O_2}\)",
    r"In this reaction \(\mathrm{H_2O_2}\) reduce HOCl to \(\mathrm{Cl^-}\) and it self get oxidised to \(\mathrm{O_2}\)."))

q(36, "Structure of Atom",
  p("The number of s-electrons present in an ion with 55 protons in its unipositive state is"),
  opts("8", "12", "9", "10"),
  ["D"],
  p(r"\(\mathrm{Cs^{+}} = 1s^2\, 2s^2\, 2p^6\, 3s^2\, 3p^6\, 3d^{10}\, 4s^2\, 4p^6\, 4d^{10}\, 5s^2\, 5p^6\)", "Total number of s-electrons = 10"))

q(37, "Coordination Compounds",
  p("Which of the following cannot be explained by crystal field theory ?"),
  opts("Magnetic properties of trtansition metal complexes", "The order of spectrochemical series",
       "Colour of metal complexes", "Stability of metal complexes"),
  ["B"],
  p("CFT is used to explain many of the properties of coordination complex like the stability of complex, colour, magnetic properties of the complex and spin of the complex.",
    r"While size of splitting (\(\Delta\)) and the strength of ligand which decide spectro chemical series is explain by ligand field theory which is not explained by crystal field theory.",
    "Given NTA Answer (4)", "Reso Answer (2)"),
  key="Verified on review (NTA's answer as quoted by Resonance: option 4; Resonance: option 2)",
  note="Crystal field theory explains colour, magnetism and stability (through CFSE), but treating ligands as point charges it predicts anionic ligands to split most, while they lie at the weak end of the spectrochemical series; it cannot explain that order (NCERT). Answer option (2), not NTA's option (4).")

q(38, "Electrochemistry",
  p("Choose the correct representation of conductometric titration of benzoic acid vs sodium hydroxide"),
  opts(img(38, 3, (200, 835, 450, 1060), "conductance against volume of NaOH: rises, then falls (inverted V)"),
       img(38, 3, (635, 835, 880, 1060), "conductance against volume of NaOH: falls, then rises (V shape)"),
       img(38, 3, (200, 1070, 450, 1295), "conductance against volume of NaOH: small initial drop, gentle rise, then a steeper rise"),
       img(38, 3, (635, 1070, 880, 1295), "conductance against volume of NaOH: flat, then a steep rise")),
  ["C"],
  p(r"\(\mathrm{C_6H_5COOH + NaOH \longrightarrow C_6H_5COONa + H_2O}\)",
    r"The conductance first drops rapidly due to loss of more conducting \(\mathrm{H^+}\) already in the solution.",
    r"However soon, due to common ion effect of \(\mathrm{C_6H_5COO^-}\), the free \(\mathrm{H^+}\) concentration in solution is almost negligible, and then the added NaOH only increase the number of ions by forming more of \(\mathrm{C_6H_5COONa}\).",
    r"At the end point, the conductance rises much more rapidly due to addition of \(\mathrm{OH^-}\) which has higher conductivity."))

at(4)

q(39, "The s-Block Elements",
  p("Identify the correct statements about alkali metals.",
    r"A. The order of standard reduction potential (\(\mathrm{M^+ | M}\)) for alkali metal ions is Na &gt; Rb &gt; Li",
    "B. CsI is highly soluble in water",
    "C. Lithium carbonate is highly stable to heat",
    "D. Potassium dissolved in concentrated liquid ammonia is blue in colour and paramagnetic.",
    "E. All the alkali metal hydrides are ionic solids.",
    "Choose the correct answer from the option below."),
  opts("C and E only", "A and E only", "A, B &amp; D only", "A, B and E only"),
  ["B"],
  p(r"(A) \(E^0_{M^+/M}\) order of alkali metal ion is Na &gt; Rb &gt; Li",
    "(B) CsI is not highly soluble in water",
    "(C) Lithium carbonate decomposes on heating",
    r"\(\mathrm{Li_2CO_3 \xrightarrow{\Delta} Li_2O + CO_2(g)}\)",
    r"(D) \(\mathrm{K + (x+y)NH_3 \longrightarrow [K(NH_3)_x]^+ + [e^-(NH_3)_y]^-}\)",
    "In dilute ammonia solution it gives blue colour and paramagnetic in nature but in concentrated ammonia solution it gives copper bronze colour and diamagnetic in nature.",
    "(E) All alkali metal hydrides are ionic in nature."))

q(40, "Chemical Kinetics",
  p(r"A students has studied the decomposition of a gas \(\mathrm{AB_3}\) at 25° C. He obtained the following data.",
    "<table><tr><td>p(mm Hg)</td><td>50</td><td>100</td><td>200</td><td>400</td></tr>"
    r"<tr><td>relative \(t_{1/2}\)(s)</td><td>4</td><td>2</td><td>1</td><td>0.5</td></tr></table>",
    "The order of the reaction is"),
  opts("1", "0.5", "0 (Zero)", "2"),
  ["D"],
  p(r"\(T_{1/2} \propto (C_0)^{1-n}\)",
    r"\[\frac{(T_{1/2})_{1^{st}}}{(T_{1/2})_{2^{nd}}} = \left(\frac{P_1}{P_2}\right)^{1-n}\]",
    r"\[\frac{4}{2} = \left(\frac{50}{100}\right)^{1-n} \Rightarrow 2 = \left(\frac{1}{2}\right)^{1-n}\]",
    r"\(2 = (2)^{n-1}\)", r"\(n - 1 = 1 \Rightarrow n = 2\)", "Order = 2"))

at(5)

q(41, "Chemistry in Everyday Life",
  p("Match List - I with List - II",
    "<table><tr><th></th><th>List-I Type</th><th></th><th>List-II Name</th></tr>"
    "<tr><td>A.</td><td>Antifertility drug</td><td>I.</td><td>Norethindrone</td></tr>"
    "<tr><td>B.</td><td>Tranquilizer</td><td>II.</td><td>Meprobomate</td></tr>"
    "<tr><td>C.</td><td>Antihistamine</td><td>III.</td><td>Seldane</td></tr>"
    "<tr><td>D.</td><td>Antibiotic</td><td>IV.</td><td>Ampicillin</td></tr></table>",
    "Choose the correct answer from the option below."),
  opts("A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV"),
  ["D"],
  p("NCERT, Chemistry in everyday life"))

q(42, "Environmental Chemistry",
  p("Correct statements is :"),
  opts("An average human being consumes equal amount of food and air",
       "An average human being consumes more food than air",
       "An average human being consumes nearly 15 times more air than food",
       "An average human being consumes 100 times more air than food"),
  ["C"],
  p("An average human being requires nearly 12-15 times more air than the food. (Ref. NCERT 398)."))

q(43, "Amines",
  p("Choose the correct colour of the product for the following",
    img(43, 5, (170, 880, 520, 1025), "4-(acetoxy-diazo)benzenesulfonic acid, N=N-OOCCH3 on a benzene ring para to SO3H, plus 1-naphthylamine")),
  opts("Blue", "White", "Red", "Yellow"),
  ["C"],
  p(img(43, 5, (170, 1130, 760, 1275), "4-diazoniumbenzenesulfonic acid coupling with 1-naphthylamine gives the red orange azo dye: 4-amino-1-naphthyl-azo-benzene-4-sulfonic acid")))

at(6)

q(44, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below two statements",
    img(44, 6, (170, 158, 1095, 275), "Statement I: a chain with an NH2-bearing C=O and a second C=O under Clemmensen reduction condition gives HOOC-CH2CH2CH2CH3"),
    img(44, 6, (170, 280, 1095, 392), "Statement II: a chloro ketone, (CH3)2CH-CH2-CHCl-CO-CH3, under Wolff-Kishner reduction condition gives (CH3)2CH-CH2-CHCl-CH2-CH3"),
    "In the light of the above statements, choose the correct answer from the option given below :"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["A"],
  p(img(44, 6, (170, 525, 720, 640), "Statement I: Zn-Hg/conc. HCl converts the keto-amide chain to HOOC-CH2CH2CH2CH3"), img(44, 6, (170, 640, 600, 755), "Statement II: N2H4/OH-, heat on the chloro ketone gives an alkene (HCl eliminated), (CH3)2CH-CH2-CH=CH-CH3")))

q(45, "Alcohols, Phenols and Ethers",
  p("Find out the major products from the following reactions.",
    img(45, 6, (165, 810, 560, 898), "2-methylbut-1-ene: with BH3/THF then H2O2/OH- gives A; with 1. Hg(OAc)2 2. H2O 3. NaBH4 gives B")),
  opts(img(45, 6, (240, 895, 560, 1012), "A = tertiary alcohol 2-methylbutan-2-ol, B = primary alcohol 2-methylbutan-1-ol"),
       img(45, 6, (670, 895, 960, 1012), "A = primary alcohol 2-methylbutan-1-ol, B = tertiary alcohol 2-methylbutan-2-ol"),
       img(45, 6, (240, 1022, 560, 1120), "A and B both 2-methylbutan-1-ol (primary alcohol)"),
       img(45, 6, (670, 1022, 960, 1120), "A and B both 2-methylbutan-2-ol (tertiary alcohol)")),
  ["B"],
  p(img(45, 6, (170, 1185, 700, 1295), "2-methylbut-1-ene: 1. Hg(OAc)2 2. H2O 3. NaBH4 gives 2-methylbutan-2-ol; BH3/THF then H2O2/OH- gives 2-methylbutan-1-ol")))

at(7)

q(46, "The s-Block Elements",
  p("Given below are two statements, one is labelled as Assertion A and the order is labelled as Reason R.",
    "<strong>Assertion A :</strong> Beryllium has less negative value of reduction potential compared to the other alkaline earth metals.",
    r"<strong>Reason R :</strong> Beryllium has large hydration energy due to small size of \(\mathrm{Be^{2+}}\) but relatively large value of atomization enthalpy.",
    "In the light of the above statements, choose the most appropriate answer from the option given below."),
  opts("Both A and R are correct and R is the correct explanation of A", "A is not correct but R is correct",
       "Both A and R are correct but R is not the correct explanation of A", "A is correct but R is not correct."),
  ["A"],
  p("Be has least negative SRP value in alkaline earth metal group as it has high hydration enthalpy and high enthalpy of atomisation."))

q(47, "Coordination Compounds",
  p(r"The hybridization and magnetic behaviour of cobalt ion in \(\mathrm{[Co(NH_3)_6]^{3+}}\) complex respectively is"),
  opts(r"\(sp^3d^2\) and paramagnetic", r"\(d^2sp^3\) and paramagnetic", r"\(d^2sp^3\) and diamagnetic", r"\(sp^3d^2\) and diamagnetic"),
  ["C"],
  p(r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)",
    r"\(\mathrm{Co^{3+} = 3d^6 4s^0 \Rightarrow t_{2g}^{2,2,2},\ e_g^{0,0}}\)",
    r"Hybridisation = \(d^2sp^3\)", r"Magnetic moment (\(\mu\)) = 0, diamagnetic"))

q(48, "Amines",
  p("Given below are two statements :",
    "<strong>Statements I :</strong> Pure Aniline and other arylamines are usually colourless",
    "<strong>Statements II :</strong> Arylamines get coloured on storage due to atmospheric reduction",
    "In the light of the above statements, choose the most appropriate answer from the option given below :"),
  opts("Both Statement I and Statement II are correct", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are incorrect", "Statement I is correct but Statement II is incorrect"),
  ["D"],
  p("Arylamines get coloured due to atmospheric oxidation.", img(48, 7, (170, 1165, 400, 1310), "aniline treated with air gives p-benzoquinone")))

at(8)

q(49, "Practical Chemistry",
  p(r"\(\mathrm{K_2Cr_2O_7}\) paper acidified with dilute \(\mathrm{H_2SO_4}\) turns green when exposed to"),
  opts("Hydrogen sulphide", "Sulphur dioxide", "Carbon dioxide", "Sulphur trioxide"),
  ["B"],
  p(r"\(\mathrm{Cr_2O_7^{2-} + 2H^+ + 3SO_2 \longrightarrow 2Cr^{3+}\ (green) + 3SO_4^{2-} + H_2O}\)"))

q(50, "General Principles and Processes of Isolation of Elements",
  p("The metal which is extracted by oxidation and subsequent reduction from its ore is :"),
  opts("Al", "Cu", "Ag", "Fe"),
  ["C"],
  p("In the metallurgy of <strong>silver</strong> and that of <strong>gold</strong>, the respective metal/ore is leached with a dilute solution of NaCN or KCN in the presence of air (or \\(\\mathrm{O_2}\\)) from which the metal is obtained later by displacement with zinc scrap. So, in metallurgy of silver and gold first oxidation then reduction process is followed.",
    r"\(\mathrm{4M(s) + 8CN^-(aq) + 2H_2O(aq) + O_2(g) \longrightarrow 4[M(CN)_2]^-(aq) + 4OH^-(aq)}\) (M = Ag or Au)",
    r"\(\mathrm{2[M(CN)_2]^-(aq) + Zn(s) \longrightarrow [Zn(CN)_4]^{2-}(aq) + 2M(s)}\)"))

q(51, "Surface Chemistry",
  p("The number of statement/s which are the characteristics of physisorption is ______",
    "A. It is highly specific in nature",
    "B. Enthalpy of adsorption is high",
    "C. It is decreases with increase in temperature",
    "D. It is results into unimolecular layer",
    "E. No activation energy is needed"),
  [], {"value": 2, "tolerance": 0},
  p("(A) Physisorption is not depend on nature of Adsorbate. So it is not specific in nature.",
    "(B) In physisorption enthalpy of adsorption is low (20-40 KJ/mol).",
    "(C) Physisorption are decrease with increase in temperature.",
    "(D) Physisorption is multimolecular layered.",
    "(E) In Physisorption activation energy is not required."))

q(52, "Solutions",
  p("The total pressure observed by mixing two liquids A and B is 350 mm Hg when their mole fraction are 0.7 and 0.3 respectively.",
    "The total pressure becomes 410 mm Hg if the mole fractions are changed to 0.2 and 0.8 respectively for A and B. The vapour pressure of pure A is ______ mm Hg. (Nearest integer).",
    "Consider the liquids and solutions behave ideally."),
  [], {"value": 314, "tolerance": 0},
  p(r"\(X_A P_A^0 + X_B P_B^0 = P_s\)", r"\(0.7 P_A^0 + 0.3 P_B^0 = 350\)", r"and \(0.2 P_A^0 + 0.8 P_B^0 = 410\)", r"\(\therefore P_A^0 = 314\) torr."))

at(9)

q(53, "Chemical Bonding and Molecular Structure",
  p(r"Sum of \(\pi\)-bonds present in peroxodisulphuric acid and pyrosulphuric acid is ______"),
  [], {"value": 8, "tolerance": 0},
  p(r"(i) Peroxodisulphuric acid \(\mathrm{[H_2S_2O_8]}\) and (ii) Pyrosulphuric acid \(\mathrm{(H_2S_2O_7)}\)",
    img(53, 9, (170, 245, 900, 375), "structures: HO-S(=O)2-O-O-S(=O)2-OH and HO-S(=O)2-O-S(=O)2-OH"),
    r"Number of \(\pi\) bond = 4 in each, total = 8"))

q(54, "Solutions",
  p("The number of units, which are used to express concentration of solutions from the following is ______",
    "Mass percent, mole, mole fraction, molarity, ppm, molality"),
  [], {"value": 5, "tolerance": 0},
  p("Mole fraction, molarity, molality, mass % and ppm describes the concentration of solution."))

q(55, "Structure of Atom",
  p("Following figure shows spectrum of an ideal body at four different temperature. The number of correct statement/s from the following is ______.",
    img(55, 9, (430, 615, 830, 850), "energy distribution against wavelength for four temperatures T1 to T4; curve heights decrease from T1 (highest) to T4 (lowest)"),
    r"A. \(T_4 &gt; T_3 &gt; T_2 &gt; T_1\)",
    "B. The black body consists of particles performing simple harmonic motion.",
    "C. The peak of the spectrum shifts to shorter wavelength as temperature increases.",
    r"D. \(\frac{T_1}{v_1} = \frac{T_2}{v_2} = \frac{T_3}{v_3} \neq\) constant",
    "E. The given spectrum could be explained using quantisation of energy."),
  [], {"value": 2, "tolerance": 0},
  p("(A) The spectrum shows T<sub>1</sub> &gt; T<sub>2</sub> &gt; T<sub>3</sub> &gt; T<sub>4</sub>. Wavelength of radiation emitted by black body decreases with increase in temperature.",
    "(C) The peak of spectrum shift to shorter wavelength as temperature increases.",
    "(E) Given spectrum could be explained by quantization."))

at(10)

q(56, "States of Matter",
  p("The number of statement/s, which are correct with respect to the compression of carbon dioxide from point (a) in the Andrews isotherm from the following is ______",
    img(56, 10, (190, 195, 575, 425), "Andrews isotherms: pressure against volume, with points a, b, c and d marked; a and b on the gas side, c on the liquid side of the horizontal portion, d at higher pressure"),
    "A. Carbon dioxide remains as a gas upto point (b)",
    "B. Liquid carbon dioxide appears at point (c)",
    "C. Liquid and gaseous carbon dioxide coexist between points (b) and (c)",
    "D. As the volume decreases from (b) to (c), the amount of liquid decreases."),
  [], {"value": 2, "tolerance": 0},
  p("A. Up to point b carbon dioxide remains gas.", "C. Liquid and gaseous carbon dioxide coexists between point (b) and (c)."))

q(57, "Thermodynamics",
  p("One mole of an ideal monoatomic gas is subjected to change as shown in the graph. The magnitude of the work done (by the system or on the system) is ______ J (nearest integer)",
    img(57, 10, (395, 688, 800, 930), "pressure (bar) against volume (L): point 1 at 20 L and 1.0 bar, point 2 at 40 L and 1.0 bar, point 3 at 40 L and 0.5 bar; 1 to 2 isobaric, 2 to 3 isochoric, 3 to 1 isothermal curve"),
    r"Given \(\log 2 = 0.3\), \(\ln 10 = 2.3\)"),
  [], {"value": 620, "tolerance": 0},
  p(r"\(W_{1\to2} = -1(40 - 20) = -20\) bar lit.", r"\(W_{2\to3} = 0\)",
    r"\(W_{3\to1} = -nRT\ln\left(\frac{V_2}{V_1}\right) = -P_1V_1\ln\left(\frac{V_2}{V_1}\right) = -1 \times 20\ln\frac{20}{40} = 20\ln 2\)",
    r"\(= 20 \times 2.3 \times 0.3 = 13.8\) bar lit.",
    r"\(W_{total} = -20 + 13.8 = -6.2\) bar lit. (1 bar lit. = 100 J)",
    r"\(W_{total} = -6.2 \times 100 = -620\) J"))

at(11)

q(58, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Maximum number of isomeric monochloro derivatives which can be obtained from 2, 2, 5, 5-tetramethylhexane by chlorination is ______."),
  [], {"value": 3, "tolerance": 0},
  p(img(58, 11, (170, 270, 620, 355), "the two monochloro derivatives drawn on the skeleton of 2,2,5,5-tetramethylhexane (R + S)"), "Total = 3"))

q(59, "Biomolecules",
  p("Total number of tripeptides possible by mixing of valine and proline is ______."),
  [], {"value": 8, "tolerance": 0},
  p("Pro-Val-Pro, Pro-Val-Val, Val-Pro-Pro, Val-Pro-Val, Val-Val-Pro, Pro-Pro-Val, Val-Val-Val, Pro-Pro-Pro"))

q(60, "Equilibrium",
  p(r"If the pKa of lactic acid is 5, then the pH of 0.005 M calcium lactate solution at 25°C is ______ \(\times 10^{-1}\) (Nearest integer).",
    r"Lactic acid: \(\mathrm{CH_3{-}CH(OH){-}COOH}\)"),
  [], {"value": 85, "tolerance": 0},
  p(r"\(\mathrm{Ca(Lac)_2 \rightarrow Ca^{2+} + 2Lac^-}\): \(5 \times 10^{-3}\), \(5 \times 10^{-3}\), \(2 \times 5 \times 10^{-3} = 10^{-2}\) M",
    "Calcium lactate is a weak acid and strong base salt so",
    r"\[pH = 7 + \frac{1}{2}pK_a + \frac{1}{2}\log C = 7 + \frac{1}{2}\times 5 + \frac{1}{2}\log 10^{-2} = 7 + 2.5 - 1 = 8.5 = 85 \times 10^{-1}\]"))

paper.save()
