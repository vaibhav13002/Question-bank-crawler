"""8 Apr 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-answers PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-08-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Alcohols, Phenols and Ethers",
  p(r"Which one of the following reactions will not lead to the desired ether formation in major proportion ?",
    r"(iso-Bu \(\Rightarrow\) isobutyl, sec-Bu \(\Rightarrow\) sec-butyl, nPr \(\Rightarrow\) n-propyl, <sup>t</sup>Bu \(\Rightarrow\) tert-butyl, Et \(\Rightarrow\) ethyl)"),
  opts(img(51, 2, (170, 225, 670, 305), "sodium phenoxide plus n-PrBr gives n-propyl phenyl ether"),
       r"\(\mathrm{{}^tBuO^-Na^+ + EtBr \longrightarrow {}^tBu{-}O{-}Et}\)",
       r"\(\mathrm{iso{-}BuO^-Na^+ + sec{-}BuBr \longrightarrow sec{-}Bu{-}O{-}iso{-}Bu}\)",
       img(51, 2, (170, 385, 650, 445), "sodium cyclohexoxide plus CH3Br gives cyclohexyl methyl ether")),
  ["C"], None)

q(52, "Classification of Elements and Periodicity in Properties",
  p(r"The atomic number of the element from the following with lowest 1<sup>st</sup> ionisation enthalpy is :"),
  opts("35", "87", "32", "19"),
  ["B"], None)

q(53, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(53, 2, (170, 595, 550, 652), "A treated with (i) NaOH then (ii) H3O+ gives B; B treated with (i) EtOH then (ii) H2SO4, heat gives C"),
    r"'A' shows positive Lassaign's test for N and its molar mass is 121.",
    r"'B' gives effervescence with aq. \(\mathrm{NaHCO_3}\)",
    "'C' gives fruity smell.",
    "Identify A, B and C from the following."),
  opts(img(53, 2, (170, 745, 740, 995), "A = 4-aminobenzaldehyde, B = 4-aminobenzoin (alpha-hydroxy ketone bearing two 4-aminophenyl groups), C = hemiketal-type diol ether with OEt and two 4-aminophenyl groups"),
       img(53, 2, (170, 990, 590, 1103), "A = benzyl hydrazine (C6H5CH2NHNH2), B = benzoic acid, C = ethyl benzoate"),
       img(53, 2, (170, 1104, 560, 1212), "A = benzamide, B = benzoic acid, C = ethyl benzoate"),
       img(53, 2, (170, 1212, 740, 1325), "A = 2-aminobenzaldehyde, B = 2-aminobenzoic acid, C = ethyl 2-(ethylamino)benzoate")),
  ["C"], None)

at(3)

q(54, "Chemical Kinetics",
  p(r"In a first order decomposition reaction, the time taken for the decomposition of reactant to one fourth and one eighth of its initial concentration are \(t_1\) and \(t_2\) (s), respectively. The ratio \(t_1 / t_2\) will be :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{4}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{4}\)"),
  ["C"], None)

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"On combustion 0.210 g of an organic compound containing C,H and O gave 0.127 g \(\mathrm{H_2O}\) and 0.307 g \(\mathrm{CO_2}\). The percentages of hydrogen and oxygen in the given organic compound respectively are :"),
  opts("7.55, 43.85", "53.41, 39.6", "6.72, 39.87", "6.72, 53.41"),
  ["D"], None)

q(56, "Coordination Compounds",
  p(r"The number of species from the following that are involved in \(sp^3d^2\) hybridization is",
    r"\(\mathrm{[Co(NH_3)_6]^{3+}}\), \(\mathrm{SF_6}\), \(\mathrm{[CrF_6]^{3-}}\), \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[Mn(CN)_6]^{3-}}\) and \(\mathrm{[MnCl_6]^{3-}}\)"),
  opts("5", "4", "3", "6"),
  ["B"], None, status="NEEDS_REVIEW",
  note=r"Source key is option 2 (4). By the usual reading only \(\mathrm{SF_6}\), \(\mathrm{[CoF_6]^{3-}}\) and \(\mathrm{[MnCl_6]^{3-}}\) are sp3d2 (the Co(III), Cr(III) and cyanide-Mn(III) complexes are d2sp3), which gives 3 (option 3). Printed key kept.")

q(57, "Coordination Compounds",
  p("Given below are statements :",
    r"<strong>Statement I:</strong> A homoleptic octahedral complex, formed using monodentate ligands, will not show stereoisomerism.",
    r"<strong>Statement II:</strong> cis- and trans-platin are heteroleptic complexes of Pd.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["D"], None,
  note="Source prints Pd in Statement II; cis- and trans-platin are complexes of Pt. The answer (Statement II is false) is unaffected.")

q(58, "Solutions",
  p("Which of the following binary mixture does not show the behaviour of minimum boiling azeotropes ?"),
  opts(r"\(\mathrm{CS_2 + CH_3COCH_3}\)", r"\(\mathrm{C_6H_5OH + C_6H_5NH_2}\)",
       r"\(\mathrm{H_2O + CH_3COC_2H_5}\)", r"\(\mathrm{CH_3OH + CHCl_3}\)"),
  ["B"], None)

q(59, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I:</strong> \(\mathrm{H_2Se}\) is more acidic than \(\mathrm{H_2Te}\).",
    r"<strong>Statement II:</strong> \(\mathrm{H_2Se}\) has higher bond enthalpy for dissociation than \(\mathrm{H_2Te}\).",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["B"], None)

q(60, "Organic Chemistry: Some Basic Principles and Techniques",
  p("What is the correct IUPAC name of",
    img(60, 3, (170, 1118, 420, 1238), "cyclopentene ring with OH on the sp3 carbon next to the double bond and an ethyl group on the other sp3 carbon next to the double bond")),
  opts("4-Ethyl-1-hydroxycyclopent-2-ene", "1-Ethyl-3-hydroxycyclopent-2-ene",
       "1-Ethylcyclopent-2-en-3-ol", "4-Ethylcyclopent-2-en-1-ol"),
  ["D"], None)

at(4)

q(61, "Haloalkanes and Haloarenes",
  p("Choose the correct set of reagents for the following conversion.",
    img(61, 4, (170, 150, 520, 325), "ethylbenzene converted to 4-bromostyrene (para-bromovinylbenzene)")),
  opts(r"\(\mathrm{Cl_2}\) / Fe ; \(\mathrm{Br_2}\) / anhy.\(\mathrm{AlCl_3}\) ; aq.KOH",
       r"\(\mathrm{Br_2}\) / Fe ; \(\mathrm{Cl_2}\), \(\Delta\) ; alc. KOH",
       r"\(\mathrm{Cl_2}\) / anhy.\(\mathrm{AlCl_3}\) ; \(\mathrm{Br_2}\) / Fe ; alc. KOH",
       r"\(\mathrm{Br_2}\) / anhy. \(\mathrm{AlCl_3}\) ; \(\mathrm{Cl_2}\), \(\Delta\) ; aq. KOH"),
  ["B"], None)

q(62, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match the List-I with List-II.",
    "List-I: A. Carbocation; B. C-Free radical; C. Nucleophile; D. Electrophile",
    r"List-II: I. Species that can supply a pair of electrons. II. Species that can receive a pair of electrons. III. \(sp^2\) hybridized carbon with empty p-orbital. IV. \(sp^2 / sp^3\) hybridized carbon with one unpaired electron.",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-I, D-II", "A-IV, B-II, C-III, D-I", "A-III, B-IV, C-II, D-I", "A-II, B-III, C-I, D-IV"),
  ["A"], None)

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p("When",
    img(63, 4, (225, 710, 436, 792), "7-oxooctanal skeleton: a methyl ketone at one end and an aldehyde at the other, joined by a zig-zag chain of four CH2 groups"),
    "undergoes intramolecular aldol condensation the major product formed is :"),
  opts(img(63, 4, (198, 790, 302, 905), "cycloheptenone"),
       img(63, 4, (424, 790, 545, 915), "1-acetylcyclopentene"),
       img(63, 4, (633, 818, 728, 915), "3-methylcyclopent-2-en-1-one"),
       img(63, 4, (849, 793, 992, 915), "2-methylcyclopent-1-ene-1-carbaldehyde")),
  ["B"], None)

q(64, "Biomolecules",
  p(img(64, 4, (170, 965, 395, 1115), "valine, H2N-CH(CH(CH3)2)-COOH, converted at pH = 2 to A and at pH = 10 to B"),
    "Choose the correct option for structure of A and B, respectively :"),
  opts(img(64, 4, (170, 1145, 545, 1232), "A = H2N-CH(CH(CH3)2)-COO-, B = H3N+-CH(CH(CH3)2)-COO-"),
       img(64, 4, (600, 1145, 990, 1232), "A = H3N+-CH(CH(CH3)2)-COO-, B = H3N+-CH(CH(CH3)2)-COOH"),
       img(64, 4, (170, 1235, 555, 1318), "A = H2N-CH(CH(CH3)2)-COO-, B = H3N+-CH(CH(CH3)2)-COOH"),
       img(64, 4, (600, 1235, 1005, 1318), "A = H3N+-CH(CH(CH3)2)-COOH, B = H2N-CH(CH(CH3)2)-COO-")),
  ["D"], None)

at(5)

q(65, "Hydrocarbons",
  p(img(65, 5, (170, 125, 620, 255), "1,2-dibromocyclooctane treated with (i) alcoholic KOH, (ii) NaNH2, (iii) Hg2+/H+, (iv) Zn-Hg/H+ gives P, the major product"),
    "'P' is :"),
  opts(img(65, 5, (190, 255, 335, 350), "cyclooctanol"),
       img(65, 5, (420, 255, 510, 350), "cyclooctane"),
       img(65, 5, (630, 255, 745, 350), "cyclooctanone"),
       img(65, 5, (850, 255, 945, 350), "cyclooctyne")),
  ["B"], None)

q(66, "Structure of Atom",
  p("Correct statements for an element with atomic number 9 are",
    r"(A) There can be 5 electrons for which \(m_s = +\frac{1}{2}\) and 4 electrons for which \(m_s = -\frac{1}{2}\)",
    r"(B) There is only one electrons in \(P_z\) orbital",
    r"(C) The last electron goes to orbital with \(n = 2\) and \(l = 1\).",
    "(D) The sum of angular nodes of all the atomic orbitals is 1.",
    "Choose the correct answer from the options given below :"),
  opts("A, C and D only", "C and D only", "A and B only", "A and C only"),
  ["D"], None)

q(67, "Solutions",
  p(r"\(\mathrm{HA(aq) \rightleftharpoons H^+(aq) + A^-(aq)}\)",
    r"The freezing point depression of a 0.1 m aqueous solution of a monobasic is weak acid HA is 0.20 °C. The dissociation constant for the acid is: [Given: \(K_f(\mathrm{H_2O}) = 1.8\) K kg mol<sup>−1</sup>, molarity \(\equiv\) molarity]"),
  opts(r"\(1.1 \times 10^{-2}\)", r"\(1.38 \times 10^{-3}\)", r"\(1.90 \times 10^{-3}\)", r"\(1.89 \times 10^{-1}\)"),
  ["B"], None,
  note="Source prints 'molarity ≡ molarity' where 'molality ≡ molarity' is meant; the answer is unaffected.")

q(68, "Coordination Compounds",
  p("Match the List-I with List-II",
    r"List-I (Complex/Species): A. \(\mathrm{[Ni(CO)_4]}\); B. \(\mathrm{[Ni(CN)_4]^{2-}}\); C. \(\mathrm{[NiCl_4]^{2-}}\); D. \(\mathrm{[MnBr_4]^{2-}}\)",
    "List-II (Shape &amp; magnetic moment): I. Tetrahedral, 2.8 BM; II. Square planar, 0 BM; III. Tetrahedral, 0 BM; IV. Tetrahedral, 5.9 BM",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-IV, B-I, C-III, D-II", "A-I, B-II, C-I, D-IV", "A-III, B-II, C-I, D-IV"),
  ["D"], None)

q(69, "Practical Chemistry",
  p("Match the List-I with List-II",
    r"List-I (Reagent): A. Sodium bicarbonate solution; B. Neutral ferric chloride; C. Ceric ammonium nitrate; D. Alkaline \(\mathrm{KMnO_4}\)",
    "List-II (Functional Group detected): I. double bond/unsaturation; II. carboxylic acid; III. phenolic -OH; IV. alcoholic -OH",
    "Choose the correct answer from the options given below :"),
  opts("A-II, B-III, C-I, D-IV", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-III, D-I"),
  ["C"], None)

at(6)

q(70, "The d- and f-Block Elements",
  p(r"The correct decreasing order of spin only magnetic moment values (BM) of \(\mathrm{Cu^+}\), \(\mathrm{Cu^{2+}}\), \(\mathrm{Cr^{2+}}\) and \(\mathrm{Cr^{3+}}\) ions is :"),
  opts(r"\(\mathrm{Cr^{3+} \gt Cr^{2+} \gt Cu^+ \gt Cu^{2+}}\)", r"\(\mathrm{Cr^{2+} \gt Cr^{3+} \gt Cu^{2+} \gt Cu^+}\)",
       r"\(\mathrm{Cu^+ \gt Cu^{2+} \gt Cr^{3+} \gt Cr^{2+}}\)", r"\(\mathrm{Cu^{2+} \gt Cu^+ \gt Cr^{2+} \gt Cr^{3+}}\)"),
  ["B"], None)

q(71, "Structure of Atom",
  p(r"The energy of an electron in first Bohr orbit of H-atom is −13.6 eV. The magnitude of energy value of electron in the first excited state of \(\mathrm{Be^{3+}}\) is ______ eV. (nearest integer value)"),
  [], {"value": 54, "tolerance": 0}, None)

q(72, "Chemical Bonding and Molecular Structure",
  p(r"Resonance in \(\mathrm{X_2Y}\) can be represented as",
    img(72, 6, (175, 430, 440, 492), "resonance between :X(-)=X(+)=Y(:) with charges on the first X (negative) and middle X (positive), and :X triple bond X(+)-Y(-): with positive charge on the second X and negative charge on Y"),
    r"The enthalpy of formation of \(\mathrm{X_2Y}\) \(\left(\mathrm{X{=}X(g) + \frac{1}{2}Y{=}Y(g) \rightarrow X_2Y(g)}\right)\) is 80 kJ mol<sup>−1</sup>. The magnitude of resonance energy of \(\mathrm{X_2Y}\) is ______ kJ mol<sup>−1</sup>. (nearest integer value)",
    r"[Given: Bond energies of \(\mathrm{X \equiv X}\), \(\mathrm{X = X}\), \(\mathrm{Y = Y}\) and \(\mathrm{X + Y}\) are 940, 410, 500 and 602 kJ mol<sup>−1</sup> respectively].",
    "Valence X : d, Y: 2"),
  [], {"value": 98, "tolerance": 0}, None, status="NEEDS_REVIEW",
  note=r"Printed as in the source, which looks garbled: the reactant is written X=X (the resonance forms show X≡X, i.e. N2), 'X + Y' is probably X=Y, and 'Valence X : d' is probably 3. The key 98 follows only with reactant X≡X (940): 940 + 250 − 80 = 1110 actual bond energy, minus (410 + 602 = 1012) for the form X=X=Y.")

q(73, "Some Basic Concepts of Chemistry",
  p("20 mL of sodium iodide solution gave 4.74 g silver iodide when treated with excess of silver nitrate solution. The molarity of the sodium iodide solution is ______ M. (Nearest integer value)",
    "[Given: Na = 23, I = 127, Ag = 108, N = 14, O = 16 g mol<sup>−1</sup>]"),
  [], {"value": 1, "tolerance": 0}, None)

q(74, "Electrochemistry",
  p("Consider the following half cell reaction",
    r"\(\mathrm{Cr_2O_7^{2-} + 6e^- + 14H^+(aq) \longrightarrow 2Cr^{3+}(aq) + 7H_2O(l)}\)",
    r"The reaction was conducted with the ratio of \(\frac{[\mathrm{Cr^{3+}}]^2}{[\mathrm{Cr_2O_7^{2-}}]} - 10^{-6}\). The pH value at which the EMF of the half cell will become zero is ______. (nearest integer value)",
    r"[Given: standard cell reduction potential \(E^{\circ}_{\mathrm{Cr_2O_7^{2-},H^+/Cr^{3+}}} = 1.33\) V, \(\frac{2.303RT}{F} = 0.059\) V ]."),
  [], {"value": 10, "tolerance": 0}, None,
  note=r"Source prints '−10^−6' after the ratio, where '= 10^−6' is meant (the key 10 follows from ratio = 10^−6); also prints '2.203RT/F' for 2.303RT/F. Printed minus kept.")

q(75, "Equilibrium",
  p(r"The equilibrium constant for decomposition of \(\mathrm{H_2O(g)}\)",
    r"\(\mathrm{H_2O(g) \rightleftharpoons H_2(g) + \frac{1}{2}O_2(g)}\) \((\Delta G^{\circ} = 92.34\) kJ mol<sup>−1</sup>)",
    r"is \(8.0 \times 10^{-3}\) at 2300 K and total pressure at equilibrium is 1 bar. Under this condition the degree of dissociation (\(\alpha\)) of water is ______ \(\times 10^{-2}\). (nearest integer value)",
    r"(Assume \(\alpha\) is negligible with respect to 1)"),
  [], {"value": 5, "tolerance": 0}, None)

paper.save()
