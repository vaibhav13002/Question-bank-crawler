"""6 Apr 2023 Shift 1, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-06-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List I with List II :",
    "<strong>List I</strong>",
    "(A) Hell-Volhard-Zelinksly reaction", "(B) Iodoform reaction", "(C) Etard reaction", "(D) Gatterman-Koch reaction",
    "<strong>List II</strong>",
    r"(I) NaOH + \(\mathrm{I_2}\)",
    r"(II) (i) \(\mathrm{CrO_2Cl_2}\), \(\mathrm{CS_2}\) (ii) \(\mathrm{H_2O}\)",
    r"(III) (i) \(\mathrm{Br_2}\)/red phosphorus (ii) \(\mathrm{H_2O}\)",
    r"(IV) CO, HCl, anhyd. \(\mathrm{AlCl_3}\)",
    "Choose the correct answer from the options given below :"),
  opts("A – III, B – I, C – II, D – IV", "A – I, B – II, C – III, D – IV",
       "A – III, B – I, C – IV, D – II", "A – III, B – II, C – I, D – IV"),
  ["A"],
  p(img(61, 2, (165, 570, 1000, 1085), "(A) toluene with CrO2Cl2, CS2 gives benzaldehyde (Etard reaction); (B) benzene with CO + HCl gives benzaldehyde (Gattermann-Koch reaction); (C) CH3COOH with X2 and red P gives CH2(X)COOH (H.V.Z. reaction); (D) a methyl ketone CH3-CO-R with I2/NaOH gives CHI3 and the sodium carboxylate R-COONa (haloform reaction)")))

q(62, "Coordination Compounds",
  p("Given below are two statements, one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A :</strong> The spin only magnetic moment value for \(\mathrm{[Fe(CN)_6]^{3-}}\) is 1.74 BM, whereas for \(\mathrm{[Fe(H_2O)_6]^{3+}}\) is 5.92 BM.",
    "<strong>Reason R :</strong> In both complexes, Fe is present in +3 oxidation state.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both A and R are true and R is the correct explanation of A", "Both A and R are true but R is NOT the correct explanation of A",
       "A is true but R is false", "A is false but R is true"),
  ["B"],
  p(r"In \(\mathrm{[Fe(H_2O)_6]^{3+}}\), \(\mathrm{H_2O}\) is a weak field ligand so configuration of \(\mathrm{Fe^{3+}}\) is \(t_{2g}^{1,1,1}\), \(e_g^{1,1}\)",
    "so number of unpaired electron are 5 and magnetic momentum is 5.92 BM",
    r"In \(\mathrm{[Fe(CN)_6]^{3-}}\), \(\mathrm{CN^-}\) is a strong field ligand so configuration of \(\mathrm{Fe^{3+}}\) is \(t_{2g}^{2,2,1}\), \(e_g^{0,0}\)",
    "so number of unpaired electron are 1 and magnetic momentum is 1.73 BM"))

at(3)

q(63, "Polymers",
  p("Polymer used in orlon is :"),
  opts("Polycarbonate", "Polyacrylonitrile", "Polyethene", "Polyamide"),
  ["B"],
  p(img(63, 3, (170, 364, 600, 470), "CH2=CH-CN polymerises to the polymer with repeating unit [-CH2-CH(CN)-]n, polyacrylonitrile (PAN = orlon)")))

q(64, "The s-Block Elements",
  p("The setting time of Cement is increased by adding"),
  opts("Gypsum", "Silica", "Clay", "Limestone"),
  ["A"],
  p("The purpose of adding gypsum is only to slow down the process of setting of the cement so that it gets sufficiently hardened."))

q(65, "Biomolecules",
  p("Match List I with List II :",
    "<strong>List I (Vitamin)</strong>", "(A) Vitamin A", "(B) Thiamine", "(C) Ascorbic acid", "(D) Riboflavin",
    "<strong>List II (Deficiency disease)</strong>", "(I) Beri-Beri", "(II) Cheilosis", "(III) Xerophthalmia", "(IV) Scurvy",
    "Choose the correct answer from the options given below :"),
  opts("A – IV, B – II, C – III, D – I", "A – III, B – II, C – IV, D – I",
       "A – IV, B – I, C – III, D – II", "A – III, B – I, C – IV, D – II"),
  ["D"],
  p(r"Vitamin A \(\rightarrow\) Xerophthalmia", r"Thiamine \(\rightarrow\) Beri-Beri",
    r"Ascorbic acid \(\rightarrow\) Scurvy", r"Riboflavin \(\rightarrow\) Cheilosis"))

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List I with List II :",
    "<strong>List I (Element detected)</strong>", "(A) Nitrogen", "(B) Sulphur", "(C) Phosphorous", "(D) Halogen",
    "<strong>List II (Reagent used/Product formed)</strong>",
    r"(I) \(\mathrm{Na_2[Fe(CN)_5NO]}\)", r"(II) \(\mathrm{AgNO_3}\)", r"(III) \(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"(IV) \(\mathrm{(NH_4)_2MoO_4}\)",
    "Choose the correct answer from the options given below :"),
  opts("A – IV, B – II, C – I, D – III", "A – II, B – IV, C – I, D – III",
       "A – II, B – I, C – IV, D – III", "A – III, B – I, C – IV, D – II"),
  ["D"],
  p(r"(1) Halogen + \(\mathrm{AgNO_3}\) \(\rightarrow\) AgX ppt",
    r"(2) 'S' + Sodium nitro prusside \(\rightarrow\) Violet colour",
    r"(3) 'N' + \(\mathrm{[Fe(CN)_6]^{4-}}\) \(\rightarrow\) Blue colour",
    r"(4) 'P' + \(\mathrm{(NH_4)_2MoO_4}\) \(\rightarrow\) \(\mathrm{(NH_4)_3PO_4.12MoO_3}\) Yellow colour"))

at(4)

q(67, "The Solid State",
  p("A compound is formed by two elements X and Y. The element Y forms cubic close packed arrangement and those of element X occupy one third of the tetrahedral voids. What is the formula of the compound ?"),
  opts(r"\(\mathrm{X_2Y_3}\)", r"\(\mathrm{X_3Y_2}\)", r"\(\mathrm{X_3Y}\)", r"\(\mathrm{XY_3}\)"),
  ["A"],
  p("Effective number of Y atom = 4 (Y forms cubic close packed arrangement)",
    r"Effective number of X atom = \(\frac{1}{3} \times 8 = \frac{8}{3}\) (X occupy one third of the tetrahedral voids)",
    r"so formula of compound = \(\left(\mathrm{X}_{\frac{8}{3}}\mathrm{Y_4}\right) \times \frac{3}{4} = \mathrm{X_2Y_3}\)"))

q(68, "Equilibrium",
  p(r"For a concentrated solution of a weak electrolyte (\(K_{eq}\) = equilibrium constant) \(\mathrm{A_2B_3}\) of concentration 'c', the degree of dissociation '\(\alpha\)' is"),
  opts(r"\(\left(\frac{K_{eq}}{6c^5}\right)^{1/5}\)", r"\(\left(\frac{K_{eq}}{5c^4}\right)^{1/5}\)",
       r"\(\left(\frac{K_{eq}}{108c^4}\right)^{1/5}\)", r"\(\left(\frac{K_{eq}}{25c^2}\right)^{1/5}\)"),
  ["C"],
  p(r"\(\mathrm{A_2B_3 \rightleftharpoons 2A + 3B}\)",
    r"Initial conc.: \(C\), 0, 0",
    r"At equilibrium: \(C - C\alpha\), \(2C\alpha\), \(3C\alpha\)",
    r"\(K = \frac{(2C\alpha)^2(3C\alpha)^3}{(C - C\alpha)}\)",
    r"\(K = \frac{108C^5\alpha^5}{C} = 108C^4\alpha^5\)",
    r"\(\alpha = \left[\frac{K}{108C^4}\right]^{1/5}\)"))

q(69, "Amines",
  p("The major product formed in the following reaction is",
    img(69, 4, (175, 1018, 545, 1118), "methyl 2-(carbamoylmethyl)benzoate: a benzene ring with ortho CH2-CONH2 and COOCH3 groups, treated with Br2 / NaOH and heat")),
  opts(img(69, 4, (200, 1125, 380, 1250), "a benzene ring fused to a six-membered lactone ring: CH2, C=O, ring O, C=O"),
       img(69, 4, (425, 1125, 580, 1255), "a benzene ring fused to a six-membered carbocycle with two ketone groups (C=O)"),
       img(69, 4, (620, 1125, 790, 1255), "a benzene ring fused to a six-membered ring (imide) with two C=O groups and an NH between them"),
       img(69, 4, (850, 1125, 1025, 1255), "a benzene ring fused to a five-membered ring containing CH2, NH and C=O (isoindolinone lactam)")),
  ["D"],
  p(img(69, 5, (170, 125, 700, 420), "Hofmann bromamide reaction converts the CH2-CONH2 group into CH2-NH2; the amine then attacks the ester C=O (SN2Th, losing CH3OH) to close the ring, giving the six-membered lactam with CH2-CH2-NH and C=O fused to benzene")))

at(5)

q(70, "Electrochemistry",
  p(r"The standard electrode potential of \(\mathrm{M^+/M}\) in aqueous solution does not depend on"),
  opts("Ionisation of a gaseous metal atom", "Ionisation of a solid metal atom",
       "Hydration of a gaseous metal ion", "Sublimation of a solid metal"),
  ["B"],
  p(r"The standard electrode potential of \(\mathrm{M^+/M}\) in aqueous solution depend on",
    "* Ionisation of a gaseous metal atom", "* Hydration of a gaseous metal ion", "* Sublimation of a solid metal",
    r"\(E^0_{M^+/M}\) depends on",
    r"\(\mathrm{M(s) \rightarrow M(g)}\) ; \(\Delta H_{sub}\)",
    r"\(\mathrm{M(g) \rightarrow M^+(g)}\) ; \(\Delta H_{I.E.}\)",
    r"\(\mathrm{M^+(g) + aq \rightarrow M^+(aq)}\) ; \(\Delta H_{Hydration}\)."))

q(71, "Hydrogen",
  p("Given below are two statements, one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A :</strong> Loss of electron from hydrogen atom results in nucleus of \(\sim 1.5 \times 10^{-3}\) pm size.",
    r"<strong>Reason R :</strong> Proton (\(\mathrm{H^+}\)) always exists in combined form.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("A is correct but R is not correct", "A is not correct but R is correct",
       "Both A and R are correct and R is the correct explanation of A", "Both A and R are correct but R is NOT the correct explanation of A"),
  ["D"],
  p("Theory based"))

q(72, "The p-Block Elements",
  p("Match List I with List II :",
    "<strong>List I (Oxide)</strong>", r"(A) \(\mathrm{N_2O_4}\)", r"(B) \(\mathrm{NO_2}\)", r"(C) \(\mathrm{N_2O_5}\)", r"(D) \(\mathrm{N_2O}\)",
    "<strong>List II (Type of bond)</strong>", "(I) 1 N = O bond", "(II) 1 N–O–N bond", "(III) 1 N–N bond", r"(IV) 1 N=N/N\(\equiv\)N bond",
    "Choose the correct answer from the options given below :"),
  opts("A – III, B – I, C – II, D – IV", "A – III, B – I, C – IV, D – II",
       "A – II, B – I, C – III, D – IV", "A – II, B – IV, C – III, D – I"),
  ["A"],
  p(img(72, 6, (180, 125, 640, 440), "resonance structures with lone pairs of NO2 (one unpaired electron on N), N2O (N=N=O and N≡N-O), N2O4 (O2N-NO2 with an N-N bond) and N2O5 (O2N-O-NO2 with an N-O-N bond)")))

at(6)

q(73, "Amines",
  p("The major products A and B from the following reactions are :",
    img(73, 6, (180, 490, 720, 610), "acetanilide (C6H5-NH-CO-CH3) reacting with Br2 / AcOH to give A and with LiAlH4 to give B")),
  opts(img(73, 6, (200, 630, 700, 735), "A = para-bromoacetanilide (4-Br-C6H4-NHCOCH3), B = C6H5-NH-CH(OH)-CH3", level=215),
       img(73, 6, (200, 740, 700, 858), "A = 2,4,6-tribromoacetanilide, B = C6H5-NH-CH(OH)-CH3", level=215),
       img(73, 6, (200, 860, 700, 985), "A = 2,4,6-tribromoacetanilide, B = aniline (C6H5-NH2)", level=215),
       img(73, 6, (200, 992, 700, 1098), "A = para-bromoacetanilide, B = N-ethylaniline (C6H5-NH-CH2CH3)", level=215)),
  ["D"],
  p(img(73, 6, (170, 1180, 1020, 1320), "acetanilide with Br2 / AcOH gives p-bromoacetanilide; acetanilide with LiAlH4 gives N-ethylaniline, C6H5-NH-CH2-CH3")))

at(7)

q(74, "The d- and f-Block Elements",
  p("Strong reducing and oxidizing agents among the following, respectively, are :"),
  opts(r"\(\mathrm{Ce^{4+}}\) and \(\mathrm{Tb^{4+}}\)", r"\(\mathrm{Ce^{4+}}\) and \(\mathrm{Eu^{2+}}\)",
       r"\(\mathrm{Eu^{2+}}\) and \(\mathrm{Ce^{4+}}\)", r"\(\mathrm{Ce^{3+}}\) and \(\mathrm{Ce^{4+}}\)"),
  ["C"],
  p(r"\(\left(E^0_{Ce^{+4}/Ce^{+3}}\right)_{RP} = 1.74\) V",
    r"\(\mathrm{Eu^{+2}}\) is a strong reducing agent changing to common oxidation state +3.",
    "Most common oxidation no. of Eu & Ce are +3"))

q(75, "Biomolecules",
  p("Match List I with List II :",
    "<strong>List I (Enzymatic reaction)</strong>",
    r"(A) Sucrose \(\rightarrow\) Glucose and Fructose", r"(B) Glucose \(\rightarrow\) ethyl alcohol and \(\mathrm{CO_2}\)",
    r"(C) Starch \(\rightarrow\) Maltose", r"(D) Proteins \(\rightarrow\) Amino acids",
    "<strong>List II (Enzyme)</strong>", "(I) Zymase", "(II) Pepsin", "(III) Invertase", "(IV) Diastase",
    "Choose the correct answer from the options given below :"),
  opts("A – III, B – I, C – IV, D – II", "A – III, B – I, C – II, D – IV",
       "A – I, B – IV, C – III, D – II", "A – I, B – II, C – IV, D – III"),
  ["A"],
  p(r"Cane sugar (sucrose) \(\xrightarrow{\text{Invertase}}\) Glucose + Fructose",
    r"Glucose \(\xrightarrow{\text{Zymase}}\) ethyl alcohol",
    r"Starch \(\xrightarrow{\text{Diastase}}\) Maltose",
    r"Protein \(\xrightarrow{\text{Pepsin}}\) Amino acid"))

q(76, "Environmental Chemistry",
  p("The possibility of photochemical smog formation is more at"),
  opts("The places with healty vegetation", "Marshy lands", "Industrial areas", "Himalayan villages in winter"),
  ["C"],
  p("Fact based"))

q(77, "Classification of Elements and Periodicity in Properties",
  p("The difference between electron gain enthalpies will be maximum between :"),
  opts("Ne and F", "Ar and F", "Ne and Cl", "Ar and Cl"),
  ["C"],
  p(r"Cl has maximum –ve \(\Delta H_{eg}\) and Ne has most +ive \(\Delta H_{eg}\) hence difference will be maximum for Ne and Cl.",
    r"Element, \(\Delta H_{eg}\) (kJ/mole): F, –333; Cl, –349; Ne, +48; Ar, +116"))

at(8)

q(78, "Amines",
  p(img(78, 8, (170, 120, 700, 270), "Compound P (molecular formula C14H13ON) with HCl, heat, then filter: residue Q; the filtrate with NaOH gives an oily liquid R"),
    "Compound P is neutral, Q gives effervescence with \\(\\mathrm{NaHCO_3}\\) while R reacts with Hinsbergs reagent to give solid soluble in NaOH, compound P is"),
  opts(img(78, 8, (200, 360, 470, 475), "4-methyl-N-phenylbenzamide: p-CH3-C6H4-CO-NH-C6H5", level=215),
       img(78, 8, (640, 335, 895, 470), "3-methylbiphenyl-yl carboxamide: a biphenyl with CONH2 and CH3 on the same ring, meta to each other", level=215),
       img(78, 8, (205, 500, 460, 605), "3-(methylamino)benzophenone: C6H5-CO-C6H4-NH-CH3", level=215),
       img(78, 8, (640, 480, 895, 600), "N-methyl-N-phenylbenzamide: C6H5-CO-N(CH3)-C6H5", level=215)),
  ["A"],
  p(img(78, 8, (170, 670, 950, 980), "P is C14H13ON with 9 degrees of unsaturation; hydrolysis with H3O+ gives Q (gives CO2 with NaHCO3) and R (reacts with Hinsberg reagent): p-CH3-C6H4-CO-NH-C6H5 gives p-CH3-C6H4-COOH (Q) and aniline C6H5-NH2 (R)")))

q(79, "Redox Reactions",
  p(r"Which of the following options are correct for the reaction",
    r"\(\mathrm{2[Au(CN)_2]^-(aq) + Zn(s) \rightarrow 2Au(s) + [Zn(CN)_4]^{2-}(aq)}\)",
    "(A) Redox reaction", "(B) Displacement reaction", "(C) Decompositon reaction", "(D) Combination reaction",
    "Choose the correct answer from the options given below :"),
  opts("(A) and (B) only", "(A) only", "(C) and (D) only", "(A) and (D) only"),
  ["A"],
  p(r"\(\mathrm{2[Au(CN)_2]^-(aq) + Zn(s) \rightarrow 2Au(s) + [Zn(CN)_4]^{2-}(aq)}\)",
    "Above reaction is type of Redox reaction as well as Displacement reaction."))

at(9)

q(80, "Haloalkanes and Haloarenes",
  p("For the reaction",
    r"\(\mathrm{RCH_2Br + I^- \xrightarrow{Acetone} RCH_2I + Br^-}\) (major)",
    "The correct statement is"),
  opts("The solvent used in the reaction solvates the ions formed in rate determining step.",
       r"\(\mathrm{Br^-}\) can act as competing nucleophile.",
       "The transition state formed in the above reaction is less polar than the localised anion.",
       "The reaction can occur in acetic acid also."),
  ["C"],
  p(r"This is a \(\mathrm{S_N2}\) reaction complete by transition state which requires strong nucleophile in nonpolar/polar aprotic solvent."))

q(81, "Thermodynamics",
  p("Consider the graph of Gibbs free energy G vs Extent of reaction. The number of statement/s from the following which are true with respect to points (a), (b) and (c) is ____________",
    "(1) Reaction is spontaneous at (a) and (b)",
    "(2) Reaction is at equilibrium at point (b) and non-spontaneous at point (c)",
    "(3) Reaction is spontaneous at (a) and non-spontaneous at (c)",
    "(4) Reaction is non-spontaneous at (a) and (b)",
    img(81, 9, (180, 660, 430, 910), "graph of Gibbs energy (vertical axis) against extent of reaction (horizontal axis): a curve falling steeply from the top left, reaching a minimum, then rising slightly; point a is on the steep falling part, point b is at the minimum and point c is on the rising part just after the minimum", level=210)),
  [], {"value": 2, "tolerance": 0},
  p("Reaction is spontaneous in a direction in which Gibbs free energy decreases.",
    "Hence 2 statements i.e. B & C are correct."),
  note="The solution says the true statements are 'B & C' although the statements are numbered (1) to (4); statements (2) and (3) are the true ones, so the answer 2 stands.")

q(82, "Redox Reactions",
  p("In ammonium – phosphomolybdate, the oxidation state of Mo is + ____________"),
  [], {"value": 6, "tolerance": 0},
  p(r"The Oxidation state of Mo in ammonium phosphomolybdate = +6",
    r"\(\mathrm{(NH_4)_3PO_4.12MoO_3}\)"))

q(83, "Coordination Compounds",
  p(r"Number of ambidentate ligands in a representative metal complex \(\mathrm{[M(en)(SCN)_4]}\) is ____________.",
    "[en = ethylenediamine]"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{SCN^-}\) is an ambidentate ligand."))

at(10)

q(84, "Hydrocarbons",
  p("Number of bromo derivatives obtained on treating ethane with excess of \\(\\mathrm{Br_2}\\) in diffused sunlight is ____________"),
  [], {"value": 9, "tolerance": 0},
  p(img(84, 10, (170, 226, 1090, 490), "ethane with Br2/HCl gives nine bromo derivatives: (1) CH3-CH2Br, (2) CH3-CHBr2, (3) BrCH2-CH2Br, (4) CH3-CBr3, (5) BrCH2-CHBr2, (6) Br2CH-CHBr2, (7) CBr3-CH2Br, (8) CBr3-CHBr2, (9) CBr3-CBr3")))

q(85, "Solutions",
  p(r"Mass of Urea (\(\mathrm{NH_2CONH_2}\)) required to be dissolved in 1000 g of water in order to reduce the vapour pressure of water by 25% is ____________ g. (Nearest integer)",
    r"Given : Molar mass of N, C, O and H are 14, 12, 16 and 1 g \(\mathrm{mol^{-1}}\) respectively."),
  [], {"value": 1111, "tolerance": 0},
  p("For a solution",
    r"\(\frac{P^0 - P_S}{P_S} = \frac{n}{N}\)",
    r"\(\frac{100 - 75}{75} = \frac{w_{urea} \times 18}{60 \times 1000}\)",
    r"\(w_{urea} = 1111.1\) gm"))

q(86, "Some Basic Concepts of Chemistry",
  p(r"If 5 moles of \(\mathrm{BaCl_2}\) is mixed with 2 moles of \(\mathrm{Na_3PO_4}\), the maximum number of moles of \(\mathrm{Ba_3(PO_4)_2}\) formed is ____________ (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{3BaCl_2 + 2Na_3PO_4 \longrightarrow Ba_3(PO_4)_2 + 6NaCl}\)",
    "Initial mole: 5, 2",
    r"L.R.: \(\frac{5}{3} = 1.67\), \(\frac{2}{2} = 1\) (L.R. = \(\mathrm{Na_3PO_4}\))",
    r"\(\frac{\text{mole Na}_3\text{PO}_4}{2} = \frac{\text{mole Ba}_3(\text{PO}_4)_2}{1}\)",
    r"maximum number of mole of \(\mathrm{Ba_3(PO_4)_2} = \frac{2}{2} = 1\) mole"))

q(87, "Structure of Atom",
  p(r"The wavelength of an electron of kinetic energy \(4.50 \times 10^{-29}\) J is ____________ \(\times 10^{-5}\) m. (Nearest integer)",
    r"Given : mass of electron is \(9 \times 10^{-31}\) kg, \(h = 6.6 \times 10^{-34}\) J s"),
  [], {"value": 7, "tolerance": 0},
  p(r"\(\lambda = \frac{h}{\sqrt{2m\,\mathrm{K.E.}}} = \frac{6.6 \times 10^{-34}}{\sqrt{2 \times 9.1 \times 10^{-31} \times 4.5 \times 10^{-29}}}\)"))

at(11)

q(88, "Surface Chemistry",
  p(r"For the adsorption of hydrogen on platinum, the activation energy is 30 kJ \(\mathrm{mol^{-1}}\) and for the adsorption of hydrogen on nickel, the activation energy is 41.4 kJ \(\mathrm{mol^{-1}}\). The logarithm of the ratio of the rates of chemisorption on equal areas of the metals at 300 K is ____________ (Nearest integer)",
    r"R = 8.3 J \(\mathrm{K^{-1}\ mol^{-1}}\)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\ln\frac{K_1}{K_2} = \frac{E_{a_1} - E_{a_1}}{R.T.}\)",
    r"\(\ln\frac{K_1}{K_2} = 2.\)"),
  note="The solution prints the activation energies in the formula as E_a1 and E_a1 and gives 'ln K1/K2 = 2'; with the given data ln(K1/K2) is about 4.58, so log(K1/K2) is about 2. The answer 2 matches the log; the working is as printed.")

q(89, "Chemical Bonding and Molecular Structure",
  p("The number of species from the following which have square pyramidal structure is ____________",
    r"\(\mathrm{PF_5}\), \(\mathrm{BrF_4^-}\), \(\mathrm{IF_5}\), \(\mathrm{BrF_5}\), \(\mathrm{XeOF_4}\), \(\mathrm{ICl_4^-}\)"),
  [], {"value": 3, "tolerance": 0},
  p(img(89, 11, (170, 640, 740, 1330), "structures: PF5 triangular bipyramidal; BrF4- square planar with two lone pairs; IF5 square pyramidal with one lone pair; BrF5 square pyramidal with one lone pair; XeOF4 square pyramidal with one lone pair; ICl4- square planar with two lone pairs")))

at(12)

q(90, "Thermodynamics",
  p(r"The value of log K for the reaction \(\mathrm{A \rightleftharpoons B}\) at 298 K is ____________. (Nearest integer)",
    r"Given : \(\Delta H^\circ = -54.07\) kJ \(\mathrm{mol^{-1}}\)",
    r"\(\Delta S^\circ = 10\) J \(\mathrm{K^{-1}\ mol^{-1}}\)",
    r"(Take \(2.303 \times 8.314 \times 298 = 5705\))"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"\(\Delta G^\circ = -54070 - 293 \times 10 = -57000\) J",
    r"\(\Delta G^\circ = -2.303\,RT \log K_{eq}\)",
    r"\(-57000\ \mathrm{J} = -5705 \log K_{eq}\)",
    r"\(\log K_{eq} = 9.99 = 10\)"))

paper.save()
