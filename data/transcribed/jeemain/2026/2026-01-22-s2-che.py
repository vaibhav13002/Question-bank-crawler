"""22 Jan 2026 Shift 2, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 27-38)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(27)

q(51, "Solutions",
  p(r"At T(K), 100 g of 98% \(\mathrm{H_2SO_4}\) (w/w) aqueous solution is mixed with 100 g of 49% \(\mathrm{H_2SO_4}\) (w/w) aqueous solution. What is the mole fraction of \(\mathrm{H_2SO_4}\) in the resultant solution?",
    "(Given : Atomic mass H = 1u; S = 32u; O = 16u ) (Assume that temperature after mixing remains constant)"),
  opts("0.9", "0.1", "0.337", "0.663"),
  ["C"],
  p(r"Total weight of \(\mathrm{H_2SO_4} = \left(100 \times \frac{98}{100}\right) + \left(100 \times \frac{49}{100}\right) = 147\) gm",
    r"Total weight of \(\mathrm{H_2O} = 200 - 147 = 53\) gm",
    r"Mole fraction of \(\mathrm{H_2SO_4} = \frac{\frac{147}{98}}{\left(\frac{147}{98} + \frac{53}{18}\right)} = 0.337\)"),
  status="NEEDS_REVIEW",
  note="Career Point prints Ans. [4] (0.663), but its own working gives 0.337, which is option (3); option (3) is recorded. Check the NTA key.")

q(52, "Hydrocarbons",
  p("Consider the following reaction :",
    img(52, 27, (190, 923, 507, 1074), "1,2-dibromobutane with 2NaNH2 gives X, which with (i) NaNH2 (ii) isopropyl bromide gives Y"),
    "The product Y formed is :"),
  opts("2-methylhex-2-yne", "5-methylhex-2-yne", "2-methylhex-3-yne", "Isopropylbut-1-yne"),
  ["C"],
  p(img(52, 27, (185, 1226, 562, 1342), "1,2-dibromobutane with 2NaNH2 by E2 gives but-1-yne (X)"),
    img(52, 28, (185, 106, 397, 402), "sodium butynide from NaNH2 reacts with isopropyl bromide by SN2 to give 2-methylhex-3-yne")))

at(28)

q(53, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{A + 2B \longrightarrow AB_2}\). 36.0 g of 'A' (Molar mass : 60 \(\text{g mol}^{-1}\)) and 56.0 g of 'B' (Molar mass : 80 \(\text{g mol}^{-1}\)) are allowed to react. Which of the following statements are correct?",
    "(A) 'A' is the limiting reagent",
    r"(B) 77.0 g of \(\mathrm{AB_2}\) is formed",
    r"(C) Molar mass of \(\mathrm{AB_2}\) is 140 \(\text{g mol}^{-1}\)",
    "(D) 15.0 g of A is left unreacted after the completion of reaction.",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "A and C only", "B and D only", "A and B only"),
  ["C"],
  p(r"\(\mathrm{A + 2B \longrightarrow AB_2}\)",
    r"Mole: \(\frac{36}{60} = 0.6\) mole A, \(\frac{56}{80} = 0.7\) mole B; after reaction 0.25 mole A, &ndash;, 0.35 mole \(\mathrm{AB_2}\)",
    r"Molecular wt. of \(\mathrm{AB_2}\) is \(60 + 2 \times 80 = 220\) g/mol",
    "LR is B.",
    r"Wt. of A remaining \(= 0.25 \times 60 = 15\) g",
    r"wt. of \(\mathrm{AB_2}\) formed \(= 0.35 \times 220 = 77\) gm."),
  note="Corrected source slip: the working says 'LR is AB'; the limiting reagent is B. The source's (A)–(D) labels on its working lines do not match the statements and are left out.")

q(54, "The d- and f-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement-I:</strong> The first ionization enthalpy of Cr is lower than that of Mn.",
    "<strong>Statement-II :</strong> The second and third ionization enthalpies of Cr are higher than those of Mn.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement-I and Statement-II are false.", "Statement-I is true but Statement-II is false.",
       "Both Statement-I and Statement-II are true.", "Statement-I is false but Statement-II is true."),
  ["B"],
  p(r"\(\mathrm{Cr = (Ar)3d^54s^1}\)",
    r"\(\mathrm{Mn = (Ar)3d^54s^2}\)",
    r"\(\mathrm{IE_1(Cr) \lt IE_1(Mn)}\)",
    r"\(\mathrm{IE_2(Cr) > IE_2(Mn)}\)",
    r"\(\mathrm{IE_3(Cr) \lt IE_3(Mn)}\)"),
  note="Corrected source typo: 'Statement-I L:'.")

at(29)

q(55, "Amines",
  p(img(55, 29, (190, 108, 612, 184), "cyclohexylmethylamine with C6H5COCl/NaOH gives A, which with LiAlH4/H2O gives B"),
    "The final product [B] is :"),
  [{"label": "A", "body": img(55, 29, (217, 216, 452, 324), "N-(cyclohexylmethyl)benzamide")},
   {"label": "B", "body": img(55, 29, (217, 326, 454, 424), "amino alcohol with OH on the benzylic carbon")},
   {"label": "C", "body": img(55, 29, (217, 428, 454, 499), "N-benzyl-cyclohexylmethylamine")},
   {"label": "D", "body": img(55, 29, (217, 501, 454, 602), "N-benzylcyclohexanecarboxamide")}],
  ["C"],
  p(img(55, 29, (185, 653, 624, 842), "benzoylation gives the amide A; LiAlH4 reduces it to the secondary amine B")))

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"When 1 g of compound (X) is subjected to Kjeldahl's method for estimation of nitrogen, 15 mL, 1M \(\mathrm{H_2SO_4}\) was neutralized by ammonia evolved. The percentage of nitrogen in compound (X) is :"),
  opts("21", "0.42", "42", "0.21"),
  ["C"],
  p(r"eq. of \(\mathrm{H_2SO_4}\) = eq. of Ammonia",
    r"\(\Rightarrow \frac{15 \times 1 \times 2}{1000} =\) moles of ammonia \(\times 1\)",
    r"\(\Rightarrow\) Moles of ammonia = moles of 'N'",
    r"\(\Rightarrow\) Weight of nitrogen \(= \frac{15 \times 1 \times 2}{1000} \times 14 = 0.42\)",
    r"% weight of 'N' \(= \frac{0.42}{1} \times 100 = 42\%\)"))

q(57, "Chemical Kinetics",
  p("Correct statements regarding Arrhenius equation among the following are :",
    r"(A) Factor \(e^{-E_a/RT}\) corresponds to fraction of molecules having kinetic energy less than Ea.",
    "(B) At a given temperature, lower the Ea, faster is the reaction.",
    "(C) Increase in temperature by about 10&deg;C, generally doubles the rate of reaction.",
    r"(D) Plot of log k vs \(\frac{1}{T}\) gives a straight line with slope \(= -\frac{E_a}{R}\).",
    "Choose the correct answer from the options given below:"),
  opts("B and D only", "A and B only", "A and C only", "B and C only"),
  ["D"],
  p("Fact based."))

at(30)

q(58, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is :",
    img(58, 30, (185, 220, 382, 300), "propyl ester of a 2-bromo acid with a 5-methyl and ethyl branch")),
  opts("n-propyl-2-bromo-5-methylheptanoate", "2-bromo-5-methylhexylpropanoate", "2-bromo-5-methylpropanoate", "n-propyl-1-bromo-4-methylhexanoate"),
  ["A"],
  p(img(58, 30, (185, 443, 602, 594), "the main chain numbered 1 to 7 from the ester carbon, Br at C2 and methyl at C5"),
    "Propyl-2-Bromo-5-Methylheptanoate"),
  note="Corrected source spelling 'comopound'.")

q(59, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement-I :</strong> Element 'X' and 'Y' are the most and least electronegative elements, respectively among N, As, Sb and P. The nature of the oxides \(\mathrm{X_2O_3}\) and \(\mathrm{Y_2O_3}\) is acidic and amphoteric, respectively.",
    r"<strong>Statement-II :</strong> \(\mathrm{BCl_3}\) is covalent in nature and gets hydrolysed in water. It produces \(\mathrm{[B(OH)_4]^-}\) and \(\mathrm{[B(H_2O)_6]^{3+}}\) in aqueous medium.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement-I and Statement-II are true.", "Statement-I is true but Statement-II is false.",
       "Both Statement-I and Statement-II are false.", "Statement-I is false but Statement-II is true."),
  ["B"],
  p("Electronegativity order : N &gt; P &gt; As &gt; Sb (N most electronegative, Sb least electronegative)",
    r"X = N, \(\mathrm{X_2O_3 = N_2O_3}\) (Acidic); Y = Sb, \(\mathrm{Y_2O_3 = Sb_2O_3}\) (Amphoteric)",
    "Statement-I is true",
    r"\(\mathrm{BCl_3 + 3H_2O \rightarrow B(OH)_3 + 3HCl}\)",
    "Statement-II is false"))

q(60, "Biomolecules",
  p("Match List-I with List-II.",
    r"<table><tr><th></th><th>List-I<br>Reaction of glucose with</th><th></th><th>List-II<br>Product formed</th></tr>"
    r"<tr><td>A.</td><td>Hydroxylamine</td><td>I.</td><td>Gluconic acid</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{Br_2}\) water</td><td>II.</td><td>Glucose pentaacetate</td></tr>"
    r"<tr><td>C.</td><td>Excess acetic anhydride</td><td>III.</td><td>Saccharic acid</td></tr>"
    r"<tr><td>D.</td><td>Concentrated \(\mathrm{HNO_3}\)</td><td>IV.</td><td>Glucoxime</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-II, D-I"),
  ["B"],
  p(img(60, 31, (185, 243, 607, 597), "glucose with NH2OH gives glucoxime, with Br2 water gluconic acid, with acetic anhydride glucose pentaacetate, with conc. HNO3 saccharic acid")),
  note="Corrected source spellings 'Glouconic acid' and 'Glucose pentacetate'.")

at(31)

q(61, "Chemical Bonding and Molecular Structure",
  p(r"Among \(\mathrm{H_2S, H_2O, NF_3, NH_3}\) and \(\mathrm{CHCl_3}\), identify the molecule (X) with lowest dipole moment value. The number of lone pairs of electrons present on the central atom of the molecule (X) is :"),
  opts("2", "0", "1", "3"),
  ["C"],
  p(r"<table><tr><th>Molecule</th><th>Dipole moment</th></tr><tr><td>\(\mathrm{H_2S}\)</td><td>0.95</td></tr><tr><td>\(\mathrm{H_2O}\)</td><td>1.85</td></tr><tr><td>\(\mathrm{NF_3}\)</td><td>0.23 (minimum)</td></tr><tr><td>\(\mathrm{NH_3}\)</td><td>1.47</td></tr><tr><td>\(\mathrm{CHCl_3}\)</td><td>1.04</td></tr></table>",
    r"\(\mathrm{NF_3}\): N with three F atoms and one lone pair",
    "Number of lone pair on central atom = 1"),
  note="The source's sketch of NF3 is written as text.")

q(62, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    "<strong>Statement-I :</strong> C &lt; O &lt; N &lt; F is the correct order in terms of first ionization enthalpy values.",
    "<strong>Statement-II :</strong> S &gt; Se &gt; Te &gt; Po &gt; O is the correct order in terms of the magnitude of electron gain enthalpy values.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement-I is false but Statement-II is true.", "Both Statement-I and Statement-II are true.",
       "Both Statement-I and Statement-II are false.", "Statement-I is true but Statement-II is false."),
  ["B"],
  p(r"C &lt; O &lt; N &lt; F (\(2p^2, 2p^4, 2p^3, 2p^5\)): \(Z_{eff}\uparrow\), I. E. \(\uparrow\)",
    "Statement-I is correct",
    r"S &gt; Se &gt; Te &gt; Po &gt; O: \(|\Delta_{eg}H|\) = 200, 195, 190, 174, 141 (in kJ/mol)",
    "Statement-II is correct."))

at(32)

q(63, "Equilibrium",
  p(r"Which of the following mixture gives a buffer solution with pH = 9.25 ? Given : \(pK_b(\mathrm{NH_4OH}) = 4.75\)"),
  opts(r"0.2M \(\mathrm{NH_4OH}\)(0.4 L) + 0.1M HCl(1 L)", r"0.2M \(\mathrm{NH_4OH}\)(0.5 L) + 0.1M HCl(0.5 L)",
       r"0.5M \(\mathrm{NH_4OH}\)(0.2 L) + 0.2M HCl(0.5 L)", r"0.4M \(\mathrm{NH_4OH}\)(1 L) + 0.1M HCl(1 L)"),
  ["B"],
  p(r"\(pOH = pK_b + \log\frac{\text{Salt}}{\text{Base}}\)",
    r"\(4.75 = 4.75 + \log\frac{\text{Salt}}{\text{Base}}\)",
    "Milimoles of [Salt] = milimoles of [Base]",
    r"Option (2) : \(\mathrm{NH_4OH + HCl \rightarrow NH_4Cl + H_2O}\); 0.2M, 0.5L and 0.1M, 0.5L: 100 mmole and 50 mmole, leaving 50 mmole \(\mathrm{NH_4OH}\) and 50 mmole \(\mathrm{NH_4Cl}\)",
    r"Milimoles of \(\mathrm{NH_4OH}\) = milimoles of \(\mathrm{NH_4Cl}\)"),
  note="Corrected source typo in the working: the data worked through are option (2)'s, labelled 'Option (4)'.")

q(64, "Structure of Atom",
  p("The energy of first (lowest) Balmer line of H atom is x J. The energy (in J) of second Balmer line of H atom is :"),
  opts(r"\(x^2\)", r"\(\frac{x}{1.35}\)", "2x", "1.35 x"),
  ["D"],
  p(r"Transition of first Balmer line \(n_1 = 2; n_2 = 3\): \(\Delta E = x = 13.6(1)^2\left[\frac{1}{2^2} - \frac{1}{3^2}\right]\) ......(i)",
    r"Transition of 2<sup>nd</sup> Balmer line \(n_1 = 2; n_2 = 4\): \(\Delta E = 13.6(1)^2\left[\frac{1}{2^2} - \frac{1}{4^2}\right]\) ......(ii)",
    "Divide Eq. (ii) by eq. (i)",
    r"\(\frac{\Delta E}{x} = \frac{\frac{1}{4} - \frac{1}{16}}{\frac{1}{4} - \frac{1}{9}} = \frac{\frac{3}{16}}{\frac{5}{36}} = \frac{27}{20}\)",
    r"\(\Delta E = 1.35x\)."))

at(33)

q(65, "Practical Chemistry",
  p("Identify the <strong>correct</strong> statements :",
    "A. Hydrated salts can be used as primary standard.",
    "B. Primary standard should not undergo any reaction with air.",
    "C. Reactions of primary standard with another substance should be instantaneous and stoichiometric.",
    "D. Primary standard should not be soluble in water.",
    "E. Primary standard should have low relative molar mass.",
    "Choose the correct answer from the options given below :"),
  opts("A, B, C and E only", "A, B, and C only", "A, B and E only", "D and E only"),
  ["B"],
  p("Primary standard must be soluble for standard solution formation."))

q(66, "Coordination Compounds",
  p(r"\(\mathrm{[Ni(PPh_3)_2Cl_2]}\) is a paramagnetic complex. Identify the <strong>INCORRECT</strong> statements about this complex.",
    "A. The complex exhibits geometrical isomerism.",
    "B. The complex is white in colour.",
    "C. The calculated spin-only magnetic moment of the complex is 2.84 BM.",
    r"D. The calculated CFSE (Crystal Field Stabilization Energy) of Ni in this complex is \(-0.8\Delta_0\).",
    r"E. The geometrical arrangement of ligands in this complex is similar to that in \(\mathrm{Ni(CO)_4}\).",
    "Choose the correct answer from the options given below :"),
  opts("A and B only", "A, B and D only", "C and D only", "C, D and E only"),
  ["B"],
  p(r"\(\mathrm{[Ni(PPh_3)_2Cl_2]}\)",
    "Given : Paramagnetic complex hence it must be tetrahedral so",
    "Crystal field splitting :",
    img(66, 33, (185, 1123, 422, 1264), "tetrahedral splitting for Ni2+ (Ar)3d8: e^4 below and t2^4 above"),
    "(A) Tetrahedral complex not show geometrical isomerism.",
    "(B) Complex is Blue colour",
    "(C) Calculated spin only magnetic moment of the complex is 2.84 B.M.",
    r"(D) C.F.S.E \(= -0.6\Delta_t(4) + 0.4\Delta_t(4) = -0.8\Delta_t\) (not \(-0.8\Delta_0\))",
    r"(E) \(\mathrm{Ni(CO)_4}\) also tetrahedral",
    "Hence only A, B, D are incorrect."),
  note="Corrected source wording: the solution ends 'Hence only A, B, D correct', meaning these are the incorrect statements asked for.")

at(34)

q(67, "Electrochemistry",
  p("Consider the following reduction processes :",
    r"\(\mathrm{Al^{3+} + 3e^- \rightarrow Al(s)}, E^\circ = -1.66\) V",
    r"\(\mathrm{Fe^{3+} + e^- \rightarrow Fe^{2+}}, E^0 = +0.77\) V",
    r"\(\mathrm{Co^{3+} + e^- \rightarrow Co^{2+}}, E^\circ = +1.81\) V",
    r"\(\mathrm{Cr^{3+} + 3e^- \rightarrow Cr(s)}, E^\circ = -0.74\) V",
    "The tendency to act as reducing agent decreases in the order :"),
  opts(r"\(\mathrm{Al > Cr > Fe^{2+} > Co^{2+}}\)", r"\(\mathrm{Al > Fe^{2+} > Cr > Co^{2+}}\)",
       r"\(\mathrm{Al > Cr > Co^{2+} > Fe^{2+}}\)", r"\(\mathrm{Cr > Fe^{2+} > Al > Co^{2+}}\)"),
  ["A"],
  p(r"Reducing power \(\propto \frac{1}{\text{Reduction potential}}\)"))

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The compound A, \(\mathrm{C_8H_8O_2}\) reacts with acetophenone to form a single product via cross Aldol condensation. The compound A on reaction with conc. NaOH forms a substituted benzyl alcohol as"),
  opts("2-hydroxy acetophenone", "4-methoxy benzaldehyde", "4-hydroxy benzylaldehyde", "4-methyl benzoic acid"),
  ["B"],
  p(img(68, 34, (185, 893, 692, 1392), "4-methoxybenzaldehyde (A) with acetophenone and NaOH gives the chalcone B; with conc. NaOH (Cannizzaro) gives 4-methoxybenzyl alcohol and 4-methoxybenzoate"),
    "(On cross aldol reaction, a single structure is obtained but it can show geometrical isomerism)."),
  note="Corrected source spelling '4-methyoxy benzaldehyde'.")

at(35)

q(69, "Alcohols, Phenols and Ethers",
  p("3, 3-Dimethyl-2-butanol cannot be prepared by :",
    img(69, 35, (185, 133, 502, 582), "routes A to E: A pivaldehyde with MeMgBr; B a terminal alkene with H2O/H+; C a tetrasubstituted alkene with O3/Zn-H2O then NaBH4; D pinacolone with LiAlH4; E tert-butylacetylene with H2O, Hg2+/H+"),
    "Choose the correct answer from the options given below :"),
  opts("B only", "B and E only", "B and C only", "B, C and E only"),
  ["B"],
  p(img(69, 35, (185, 658, 722, 916), "B: protonation and an ethyl shift give a rearranged alcohol; E: hydration of the alkyne gives a ketone")),
  note="Corrected source spelling '3, 3-Dimenthyl-2-butanol'.")

q(70, "Hydrocarbons",
  p(r"The dibromo compound [P] (molecular formula : \(\mathrm{C_9H_{10}Br_2}\) ) when heated with excess sodamide followed by treatment with dilute HCl gives [Q]. On warming [Q] with mercuric sulphate and dilute sulphuric acid yield [R] which gives positive Iodoform test but negative Tollen's test. The compound [P] is :"),
  [{"label": "A", "body": img(70, 35, (215, 1043, 402, 1245), "dibromide option 1")},
   {"label": "B", "body": img(70, 35, (648, 1060, 832, 1197), "dibromide option 2")},
   {"label": "C", "body": img(70, 35, (215, 1253, 412, 1377), "gem-dibromide on a p-tolyl ethyl carbon")},
   {"label": "D", "body": img(70, 35, (648, 1248, 842, 1382), "dibromide option 4")}],
  ["C"],
  p(img(70, 36, (185, 163, 667, 527), "P with NaNH2 then dil. HCl gives p-tolylacetylene Q; HgSO4/dil. H2SO4 gives 4-methylacetophenone R")))

at(36)

q(71, "Electrochemistry",
  p("Consider the following electrochemical cell :",
    r"\(\mathrm{Pt \mid O_2(g)(1bar) \mid HCl(aq) \parallel M^{2+}(aq, 1.0M) \mid M(s)}\)",
    "The pH above which, oxygen gas would start to evolve at anode is ______ (nearest integer).",
    r"[Given : \(E^0_{M^{2+}/M} = 0.994\) V, \(E^0_{O_2/H_2O} = 1.23\) V (standard reduction potential) and \(\frac{RT}{F}(2.303) = 0.059\) V at the given condition ]"),
  [], {"value": 4, "tolerance": 0},
  p(r"For spontaneity \(E_{cell} > 0\)",
    r"<strong>At limiting condition :</strong> \(E_{Oxi}\) (anode) \(= -E_{Red}\) (cathode)",
    r"\(\mathrm{H_2O \rightarrow 2H^+ + \frac{1}{2}O_2 + 2e^-}\)",
    r"\(E = E^\circ - \frac{0.059}{2}\log\left[\frac{[\mathrm{H^+}]^2 \times P_{O_2}^{1/2}}{1}\right]\)",
    r"\(-0.994 = -1.23 + 0.059 \times pH\)",
    r"\(pH = 4.0 \simeq 4\)"),
  note="Corrected source typos in the working: it uses −0.997 (and so pH 3.94) where the given 0.994 V gives pH = 4.0.")

at(37)

q(72, "Thermodynamics",
  p(r"If the enthalpy of sublimation of Li is 155 \(\text{kJ mol}^{-1}\), enthalpy of dissociation of \(\mathrm{F_2}\) is 150 \(\text{kJ mol}^{-1}\), ionization enthalpy of Li is 520 \(\text{kJ mol}^{-1}\), electron gain enthalpy of F is &ndash;313 \(\text{kJ mol}^{-1}\), standard enthalpy of formation of LiF is &ndash;594 \(\text{kJ mol}^{-1}\). The magnitude of lattice enthalpy of LiF is ______ \(\text{kJ mol}^{-1}\) (Nearest integer)."),
  [], {"value": 1031, "tolerance": 0},
  p(img(72, 37, (185, 163, 482, 397), "Born-Haber cycle for LiF"),
    r"\(-594 = 155 + 520 + \frac{150}{2} - 313 + (\text{L.E.})\)",
    r"L.E. \(= -1031\) kJ/mol"))

q(73, "The d- and f-Block Elements",
  p(r"Among the following oxides of 3d elements, the number of mixed oxides are ______.",
    r"\(\mathrm{Ti_2O_3, V_2O_4, Cr_2O_3, Mn_3O_4, Fe_3O_4, Fe_2O_3, Co_3O_4}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{Mn_3O_4 = MnO \cdot Mn_2O_3}\)",
    r"\(\mathrm{Fe_3O_4 = FeO \cdot Fe_2O_3}\)",
    r"\(\mathrm{Co_3O_4 = CoO \cdot Co_2O_3}\)",
    "Only three mixed oxides"))

q(74, "Amines",
  p(r"The mass of benzanilide obtained from the benzoylation reaction of 5.8 g of aniline, if yield of product is 82%, is ______ g (nearest integer). (Given molar mass in \(\text{g mol}^{-1}\) H : 1, C : 12, N : 14, O : 16)"),
  [], {"value": 10, "tolerance": 0},
  p(img(74, 37, (185, 1003, 522, 1162), "aniline with benzoyl chloride gives benzanilide"),
    r"5.8 gm aniline: \(n = \frac{5.8}{93} = 0.0623\)",
    r"Benzanilide: \(n = 0.0623 \times \frac{82}{100}\), mass \(= 0.051 \times 197 = 10.047\)"))

at(38)

q(75, "Chemical Kinetics",
  p(r"Consider \(A \xrightarrow{k_1} B\) and \(C \xrightarrow{k_2} D\) are two reactions. If the rate constant (\(k_1\)) of the A &rarr; B reaction can be expressed by the following equation \(\log_{10}k = 14.34 - \frac{1.5 \times 10^4}{T/K}\) and activation energy of C &rarr; D reaction (\(Ea_2\)) is \(\frac{1}{5}\)th of the A &rarr; B reaction (\(Ea_1\)), then the value of (\(Ea_2\)) is ______ \(\text{kJ mol}^{-1}\). (Nearest Integer)"),
  [], {"value": 57, "tolerance": 0},
  p(r"\(\frac{E_{a_1}}{2.303R} = 1.5 \times 10^4\)",
    r"\(E_{a_1} = 1.5 \times 10^4 \times 2.303 \times 8.314 = 28.7207 \times 10^4\) J \(= 287.207\) kJ",
    r"\(E_{a_2} = \frac{E_{a_1}}{5} = \frac{287.207}{5} = 57.44\) kJ"))


paper.save()
