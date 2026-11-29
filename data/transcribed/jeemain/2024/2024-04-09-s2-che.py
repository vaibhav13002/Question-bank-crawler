"""9 Apr 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-09-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(13)

q(31, "Some Basic Concepts of Chemistry",
  p(r"The candela is the luminous intensity, in a given direction, of a source that emits monochromatic radiation of frequency 'A' \(\times 10^{12}\) hertz and that has a radiant intensity in that direction of \(\dfrac{1}{'B'}\) watt per steradian. 'A' and 'B' are respectively"),
  opts(r"540 and \(\dfrac{1}{683}\)", "540 and 683", r"450 and \(\dfrac{1}{683}\)", "450 and 683"),
  ["B"],
  p(r"The candela is the luminous intensity of a source that emits monochromatic radiation of frequency \(540 \times 10^{12}\) Hz and has a radiant intensity in that direction of \(\dfrac{1}{683}\) W/sr. It is the unit of candela."))

at(14)

q(32, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The correct stability order of the following resonance structures of \(\mathrm{CH_3-CH=CH-CHO}\) is",
    img(32, 14, (180, 135, 570, 320), "Three resonance structures of CH3-CH=CH-CHO. I: CH3-CH(-)-CH=CH-O(+) with a lone-pair oxygen carrying a positive charge and a carbanion on the carbon next to CH3. II: CH3-CH(+)-CH=CH-O(-), a carbocation with a negatively charged oxygen. III: CH3-CH=CH-CH=O, the neutral aldehyde")),
  opts("II &gt; III &gt; I", "III &gt; II &gt; I", "I &gt; II &gt; III", "II &gt; I &gt; III"),
  ["B"],
  p(r"Structure III, \(\mathrm{CH_3-CH=CH-CHO}\), is a non-polar resonance structure with more covalent bonds, so it is the most stable.",
    r"Structure II has the negative charge on the more electronegative atom (oxygen).",
    r"Structure I has the negative charge on the less electronegative atom (carbon) and a positive charge on oxygen, so it is the least stable.",
    "Stability order III &gt; II &gt; I"))

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Total number of stereo isomers possible for the given structure:",
    img(33, 14, (190, 890, 420, 1010), "Skeletal structure: a chain with a (CH3)2C=CH-CH2 end, then a carbon bearing Br, then a carbon-carbon double bond that carries a Br and a methyl group")),
  opts("8", "2", "4", "3"),
  ["A"],
  p(img(33, 14, (185, 1075, 430, 1215), "The same structure with the stereo centres circled: the carbon bearing Br and the double bond that has Br on one carbon, and the other double bond"),
    "There are three stereo centres",
    r"So number of stereoisomers \(= 2^3 = 8\)"))

q(34, "Chemical Bonding and Molecular Structure",
  p(r"The correct increasing order for bond angles among \(\mathrm{BF_3}\), \(\mathrm{PF_3}\) and \(\mathrm{ClF_3}\) is :"),
  opts(r"\(\mathrm{PF_3 \lt BF_3 \lt ClF_3}\)", r"\(\mathrm{BF_3 \lt PF_3 \lt ClF_3}\)",
       r"\(\mathrm{ClF_3 \lt PF_3 \lt BF_3}\)", r"\(\mathrm{BF_3 = PF_3 \lt ClF_3}\)"),
  ["C"],
  p(img(34, 15, (185, 170, 480, 430), "Structures: BF3 trigonal planar with F-B-F angle 120 degrees; ClF3 T-shaped with two lone pairs on Cl and F-Cl-F angle 87.5 degrees; PF3 pyramidal with one lone pair on P and F-P-F angle 97 degrees"),
    "Order of bond angle is",
    r"\(\mathrm{ClF_3 \lt PF_3 \lt BF_3}\)"))

at(15)

q(35, "Practical Chemistry",
  p("Match List I with List II",
    '<table><tr><th>LIST-I (Test)</th><th>LIST-II (Observation)</th></tr>'
    r'<tr><td>A. \(\mathrm{Br_2}\) water test</td><td>I. Yellow orange or orange red precipitate formed</td></tr>'
    '<tr><td>B. Ceric ammonium nitrate test</td><td>II. Reddish orange colour disappears</td></tr>'
    '<tr><td>C. Ferric chloride test</td><td>III. Red colour appears</td></tr>'
    '<tr><td>D. 2, 4-DNP test</td><td>IV. Blue, Green, Violet or Red colour appear</td></tr></table>',
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III"),
  ["B"],
  p(r"(A) \(\mathrm{Br_2}\) water test is the test of unsaturation in which the reddish orange colour of bromine water disappears.",
    "(B) Alcohols give red colour with ceric ammonium nitrate.",
    "(C) Phenol gives violet colour with neutral ferric chloride.",
    "(D) Aldehydes and ketones give yellow/orange/red coloured compounds with 2, 4-DNP, i.e., 2,4-dinitrophenylhydrazine."))

q(36, "Electrochemistry",
  p("Match List I with List II",
    '<table><tr><th>LIST-I (Cell)</th><th>LIST-II (Use/Property/Reaction)</th></tr>'
    '<tr><td>A. Leclanche cell</td><td>I. Converts energy of combustion into electrical energy</td></tr>'
    '<tr><td>B. Ni-Cd cell</td><td>II. Does not involve any ion in solution and is used in hearing aids</td></tr>'
    '<tr><td>C. Fuel cell</td><td>III. Rechargeable</td></tr>'
    r'<tr><td>D. Mercury cell</td><td>IV. Reaction at anode \(\mathrm{Zn \rightarrow Zn^{2+} + 2e^-}\)</td></tr></table>',
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-III, C-I, D-II", "A-II, B-III, C-IV, D-I"),
  ["C"],
  p("A-IV, B-III, C-I, D-II"))

at(16)

q(37, "Coordination Compounds",
  p("Match List I with List II",
    '<table><tr><th>LIST-I</th><th>LIST-II</th></tr>'
    r'<tr><td>A. \(\mathrm{K_2[Ni(CN)_4]}\)</td><td>I. \(sp^3\)</td></tr>'
    r'<tr><td>B. \(\mathrm{[Ni(CO)_4]}\)</td><td>II. \(sp^3d^2\)</td></tr>'
    r'<tr><td>C. \(\mathrm{[Co(NH_3)_6]Cl_3}\)</td><td>III. \(dsp^2\)</td></tr>'
    r'<tr><td>D. \(\mathrm{Na_3[CoF_6]}\)</td><td>IV. \(d^2sp^3\)</td></tr></table>',
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-I, C-II, D-IV", "A-III, B-II, C-IV, D-I", "A-I, B-III, C-II, D-IV", "A-III, B-I, C-IV, D-II"),
  ["D"],
  p(r"(A) \(\mathrm{K_2[Ni(CN)_4]}\): \(\mathrm{Ni^{2+}}\): \(\mathrm{[Ar]\,3d^8 4s^0}\) (\(\mathrm{CN^-}\) is a strong field ligand). In the pre-hybridisation state of \(\mathrm{Ni^{2+}}\) the eight 3d electrons are paired in four 3d orbitals, leaving one 3d, the 4s and two 4p orbitals for bonding: \(dsp^2\).",
    r"(B) \(\mathrm{[Ni(CO)_4]}\): Ni: \(\mathrm{[Ar]\,3d^8 4s^2}\). CO is a strong field ligand, so pairing occurs and all ten electrons are in the five 3d orbitals; the 4s and three 4p orbitals are used: \(sp^3\).",
    r"(C) \(\mathrm{[Co(NH_3)_6]Cl_3}\): \(\mathrm{Co^{3+}}\): \(\mathrm{[Ar]\,3d^6 4s^0}\). With \(\mathrm{Co^{3+}}\), \(\mathrm{NH_3}\) acts as a strong field ligand, the six electrons pair in three 3d orbitals, and two 3d, the 4s and three 4p orbitals are used: \(d^2sp^3\).",
    r"(D) \(\mathrm{Na_3[CoF_6]}\): \(\mathrm{Co^{3+}}\): \(\mathrm{[Ar]\,3d^6}\) (\(\mathrm{F^-}\): weak field ligand). No pairing occurs; the 4s, three 4p and two 4d orbitals are used: \(sp^3d^2\)."))

q(38, "Coordination Compounds",
  p(r"The coordination environment of \(\mathrm{Ca^{2+}}\) ion in its complex with \(\mathrm{EDTA^{4-}}\) is :"),
  opts("tetrahedral", "octahedral", "square planar", "trigonal prismatic"),
  ["B"],
  p(r"\(\mathrm{EDTA^{4-}}\) is a hexadentate ligand.",
    r"\(\mathrm{[Ca(EDTA)]^{2-}}\)",
    "So the coordination environment is octahedral"))

at(17)

q(39, "Biomolecules",
  p(r"The <strong>incorrect</strong> statement about Glucose is :"),
  opts("Glucose is soluble in water because of having aldehyde functional group",
       "Glucose remains in multiple isomeric form in its aqueous solution",
       "Glucose is an aldohexose",
       "Glucose is one of the monomer unit in sucrose"),
  ["A"],
  p("Glucose is soluble in water due to presence of alcohol functional group and extensive hydrogen bonding.",
    "Glucose exist in open chain as well as cyclic forms in its aqueous solution.",
    "Glucose having 6 C atoms so it is hexose and having aldehyde functional group so it is aldose. Thus, aldohexose.",
    "Glucose is monomer unit in sucrose with fructose."))

q(40, "Haloalkanes and Haloarenes",
  p(img(40, 17, (185, 460, 620, 550), "Reaction: a benzene ring joined to a CH(CH3) carbon, which is joined to a carbon bearing Br and OCH3, treated with KCN (alc), heat, to give major product P"),
    "In the above reaction product 'P' is"),
  opts(img(40, 17, (215, 585, 395, 685), "Benzene ring joined to CH(CH3), then a carbon bearing CN and OCH3 (CN replaces Br, OCH3 stays on the same carbon)"),
       img(40, 17, (727, 572, 892, 684), "Benzene ring joined to a carbon bearing OCH3, then a carbon bearing CN with a methyl group (OCH3 on the carbon next to the ring, CN on the next carbon)"),
       img(40, 17, (214, 686, 395, 792), "Benzene ring joined to a carbon bearing CN, then a carbon bearing OCH3 and a methyl group"),
       img(40, 17, (725, 695, 890, 795), "Benzene ring joined to a carbon bearing CN and a methyl group, then a CH2 bearing OCH3")),
  ["A"],
  p(img(40, 17, (185, 855, 545, 1110), "Mechanism: loss of Br- is assisted by the phenyl ring, which forms a bridged phenonium-type cation; cyanide ion then attacks to give the product with CN on the carbon that lost Br, OCH3 unchanged"),
    "Due to NGP effect of phenyl ring nucleophilic substitution of Br will occur."))

q(41, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following compound can give positive iodoform test when treated with aqueous KOH solution followed by potassium hypoiodite."),
  opts(r"\(\mathrm{CH_3CH_2-CO-CH_2CH_3}\)",
       r"\(\mathrm{CH_3CH_2-CCl_2-CH_3}\)",
       r"\(\mathrm{CH_3CH_2CH_2CHO}\)",
       img(41, 17, (725, 1325, 895, 1395), "2-Ethyloxirane: an epoxide ring (three-membered ring with oxygen) with an ethyl group, CH3CH2-CH-CH2")),
  ["B"],
  p(r"\(\mathrm{CH_3-CH_2-CCl_2-CH_3 \xrightarrow{aq.\ KOH} CH_3-CH_2-C(OH)_2-CH_3}\)",
    r"\(\xrightarrow{-H_2O} \mathrm{CH_3-CH_2-CO-CH_3}\)",
    r"\(\xrightarrow{KOI} \mathrm{CH_3-CH_2-COOK + CHI_3\downarrow}\) (yellow ppt)"))

at(18)

q(42, "Equilibrium",
  p(r"For a sparingly soluble salt \(\mathrm{AB_2}\), the equilibrium concentrations of \(\mathrm{A^{2+}}\) ions and \(\mathrm{B^-}\) ions are \(1.2 \times 10^{-4}\) M and \(0.24 \times 10^{-3}\) M, respectively. The solubility product of \(\mathrm{AB_2}\) is :"),
  opts(r"\(0.069 \times 10^{-12}\)", r"\(6.91 \times 10^{-12}\)", r"\(0.276 \times 10^{-12}\)", r"\(27.65 \times 10^{-12}\)"),
  ["B"],
  p(r"\(\mathrm{AB_{2(s)} \rightleftharpoons A^{+2}_{(aq)} + 2B^-_{(aq)}}\)",
    r"\(K_{sp} = [\mathrm{A^{+2}}][\mathrm{B^-}]^2\)",
    r"\(= 1.2 \times 10^{-4} \times (2.4 \times 10^{-4})^2\)",
    r"\(= 6.91 \times 10^{-12}\ \mathrm{M^3}\)"))

q(43, "Aldehydes, Ketones and Carboxylic Acids",
  p("Major product of the following reaction is",
    img(43, 18, (180, 885, 470, 1030), "Reactant: a benzene ring with a CN group on one carbon and a CO2CH3 (methyl ester) group para to it, treated with (i) CH3MgBr (excess), (ii) H3O+")),
  opts(img(43, 18, (216, 1045, 350, 1215), "Benzene ring with CN on one carbon and C(OH)(CH3)2 on the para carbon"),
       img(43, 18, (725, 1035, 870, 1215), "Benzene ring with a C(=O)CH3 acetyl group on one carbon and C(OH)(CH3)2 on the para carbon"),
       img(43, 18, (216, 1215, 340, 1375), "Benzene ring with a C(=O)CH3 acetyl group on one carbon and CO2CH3 on the para carbon"),
       img(43, 18, (725, 1215, 860, 1380), "Benzene ring with CN on one carbon and a C(=O)CH3 acetyl group on the para carbon")),
  ["B"],
  p(img(43, 19, (185, 165, 660, 590), "Mechanism: the nitrile group reacts with CH3MgBr to give the imine salt C(CH3)=NMgBr, and the ester reacts with excess CH3MgBr to give the alkoxide BrMgO-C(CH3)2; on H3O+ the imine is hydrolysed to the ketone, giving the benzene ring with an acetyl group C(=O)CH3 and a C(OH)(CH3)2 group")))

at(19)

q(44, "The d- and f-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> The higher oxidation states are more stable down the group among transition elements unlike p-block elements.",
    "<strong>Statement II :</strong> Copper can not liberate hydrogen from weak acids.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["C"],
  p("On moving down the group in transition elements, stability of higher oxidation state increases, due to increase in effective nuclear charge.",
    r"\(\Rightarrow E^\circ_{\mathrm{Cu^{+2}/Cu}} = 0.34\) V",
    r"\(\Rightarrow E^\circ_{\mathrm{H^+/H_2}} = 0\)",
    r"SRP : \(\mathrm{Cu^{2+} \gt H^+}\)",
    "Cu can't liberate hydrogen gas from weak acid."))

q(45, "Hydrocarbons",
  p(r"The <strong>incorrect</strong> statement regarding ethyne is"),
  opts(r"The C&ndash;C bonds in ethyne is shorter than that in ethene",
       "Both carbons are sp hybridised",
       "Ethyne is linear",
       "The carbon-carbon bonds in ethyne is weaker than that in ethene"),
  ["D"],
  p("The carbon-carbon bonds in ethyne is stronger than that in ethene.",
    r"(\(\mathrm{H-C\equiv C-H}\)) Ethyne is linear and carbon atoms are SP hybridised."))

at(20)

q(46, "Classification of Elements and Periodicity in Properties",
  p("Match List I with List II",
    '<table><tr><th>List-I (Element)</th><th>List-II (Electronic Configuration)</th></tr>'
    r'<tr><td>A. N</td><td>I. \(\mathrm{[Ar]\,3d^{10} 4s^2 4p^5}\)</td></tr>'
    r'<tr><td>B. S</td><td>II. \(\mathrm{[Ne]\,3s^2 3p^4}\)</td></tr>'
    r'<tr><td>C. Br</td><td>III. \(\mathrm{[He]\,2s^2 2p^3}\)</td></tr>'
    r'<tr><td>D. Kr</td><td>IV. \(\mathrm{[Ar]\,3d^{10} 4s^2 4p^6}\)</td></tr></table>',
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-III, B-II, C-I, D-IV", "A-I, B-IV, C-III, D-II", "A-II, B-I, C-IV, D-III"),
  ["B"],
  p(r"(A) \(_7\mathrm{N}\) : \(\mathrm{[He]\,2s^2 2p^3}\)",
    r"(B) \(_{16}\mathrm{S}\) : \(\mathrm{[Ne]\,3s^2 3p^4}\)",
    r"(C) \(_{35}\mathrm{Br}\) : \(\mathrm{[Ar]\,3d^{10} 4s^2 4p^5}\)",
    r"(D) \(_{36}\mathrm{Kr}\) : \(\mathrm{[Ar]\,3d^{10} 4s^2 4p^6}\)"))

q(47, "The p-Block Elements",
  p("Match List I with List II",
    '<table><tr><th>List-I</th><th>List-II</th></tr>'
    r'<tr><td>A. Melting point [K]</td><td>I. \(\mathrm{Tl \gt In \gt Ga \gt Al \gt B}\)</td></tr>'
    r'<tr><td>B. Ionic Radius \([\mathrm{M^{+3}}/\mathrm{pm}]\)</td><td>II. \(\mathrm{B \gt Tl \gt Al \approx Ga \gt In}\)</td></tr>'
    r'<tr><td>C. \(\Delta_i H_1\) [kJ mol<sup>&minus;1</sup>]</td><td>III. \(\mathrm{Tl \gt In \gt Al \gt Ga \gt B}\)</td></tr>'
    r'<tr><td>D. Atomic Radius [pm]</td><td>IV. \(\mathrm{B \gt Al \gt Tl \gt In \gt Ga}\)</td></tr></table>',
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-I, D-II", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-II, D-III", "A-I, B-II, C-III, D-IV"),
  ["C"],
  p(r"Melting point : \(\mathrm{B \gt Al \gt Tl \gt In \gt Ga}\)",
    r"Ionic radius (\(\mathrm{M^{+3}}\)/pm) : \(\mathrm{Tl \gt In \gt Ga \gt Al \gt B}\)",
    r"\((\Delta_{IE}H)_1\left[\dfrac{\mathrm{kJ}}{\mathrm{mol}}\right]\) : \(\mathrm{B \gt Tl \gt Al \approx Ga \gt In}\)",
    r"Atomic radius (in pm) : \(\mathrm{Tl \gt In \gt Al \gt Ga \gt B}\)"))

q(48, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following compounds will give silver mirror with ammoniacal silver nitrate?",
    "(A) Formic acid", "(B) Formaldehyde", "(C) Benzaldehyde", "(D) Acetone",
    "Choose the correct answer from the options given below :"),
  opts("C and D only", "A, B and C only", "A only", "B and C only"),
  ["B"],
  p(r"Apart from aldehydes, formic acid (\(\mathrm{H-COOH}\), which also contains an aldehyde group) also gives silver mirror test with ammoniacal silver nitrate."))

at(21)

q(49, "Electrochemistry",
  p("Which out of the following is a correct equation to show change in molar conductivity with respect to concentration for a weak electrolyte, if the symbols carry their usual meaning :"),
  opts(r"\(\Lambda_m^2 C - K_a \Lambda_m^{\circ 2} + K_a \Lambda_m \Lambda_m^{\circ} = 0\)",
       r"\(\Lambda_m - \Lambda_m^{\circ} + A C^{1/2} = 0\)",
       r"\(\Lambda_m - \Lambda_m^{\circ} - A C^{1/2} = 0\)",
       r"\(\Lambda_m^2 C + K_a \Lambda_m^{\circ 2} - K_a \Lambda_m \Lambda_m^{\circ} = 0\)"),
  ["A"],
  p(r"\(\mathrm{HA(aq) \rightleftharpoons H^+(aq) + A^-(aq)}\)",
    r"\(K_a = \dfrac{\alpha^2 C}{1-\alpha}\)",
    r"\(\alpha^2 C + K_a \alpha - K_a = 0\)",
    r"\(\left(\dfrac{\lambda_m}{\lambda_m^{\infty}}\right)^2 C + K_a \dfrac{\lambda_m}{\lambda_m^{\infty}} - K_a = 0\)",
    r"\(\lambda_m^2 C + K_a \lambda_m \lambda_m^{\infty} - K_a (\lambda_m^{\infty})^2 = 0\)"))

q(50, "The d- and f-Block Elements",
  p("The electronic configuration of Einsteinium is : (Given atomic number of Einsteinium = 99)"),
  opts(r"\(\mathrm{[Rn]\,5f^{12} 6d^0 7s^2}\)", r"\(\mathrm{[Rn]\,5f^{11} 6d^0 7s^2}\)",
       r"\(\mathrm{[Rn]\,5f^{13} 6d^0 7s^2}\)", r"\(\mathrm{[Rn]\,5f^{10} 6d^0 7s^2}\)"),
  ["B"],
  p(r"Einsteinium (atomic No = 99) : \(\mathrm{[Rn]\,5f^{11} 6d^0 7s^2}\)"))

q(51, "The p-Block Elements",
  p("Number of oxygen atoms present in chemical formula of fuming sulphuric acid is ________."),
  [], {"value": 7, "tolerance": 0},
  p(r"Fuming sulphuric acid is a mixture of conc. \(\mathrm{H_2SO_4 + SO_3}\) or \(\mathrm{H_2S_2O_7}\)",
    "So, number of oxygen atoms = 7"))

q(52, "The d- and f-Block Elements",
  p(r"A transition metal 'M' among Sc, Ti, V, Cr, Mn and Fe has the highest second ionisation enthalpy. The spin only magnetic moment value of \(\mathrm{M^+}\) ion is ______ BM (Near integer)",
    "(Given atomic number Sc : 21, Ti : 22, V : 23, Cr : 24, Mn : 25, Fe : 26)"),
  [], {"value": 6, "tolerance": 0},
  p(r"Among given metals, Cr has maximum \(\mathrm{IE_2}\) because the second electron is removed from the stable configuration \(3d^5\)",
    r"\(\mathrm{Cr^+}\) : \(\mathrm{[Ar]\,3d^5 4s^0}\)",
    r"\(\therefore\) No of unpaired \(e^-\) in \(\mathrm{Cr^+}\) is 5, \(n = 5\)",
    r"So, magnetic moment \(= \sqrt{n(n+2)}\) BM \(= \sqrt{5(5+2)} = 5.92\) BM \(\approx 6\)"))

q(53, "Solutions",
  p(r"The vapour pressure of pure benzene and methyl benzene at \(27^\circ\)C is given as 80 Torr and 24 Torr, respectively. The mole fraction of methyl benzene in vapour phase, in equilibrium with an equimolar mixture of those two liquids (ideal solution) at the same temperature is ____\(\times 10^{-2}\) (nearest integer)"),
  [], {"value": 23, "tolerance": 0},
  p(r"\(X_{\text{methylbenzene}} = 0.5\)",
    r"\(Y_{\text{methylbenzene}} = \dfrac{P_{\text{methylbenzene}}}{P_{\text{total}}}\)",
    r"\(Y_{\text{methylbenzene}} = \dfrac{0.5 \times 24}{0.5 \times 80 + 0.5 \times 24} = \dfrac{12}{40+12} = 0.23 = 23 \times 10^{-2}\)"))

at(22)

q(54, "Practical Chemistry",
  p(r"Consider the following test for a group-IV cation. \(\mathrm{M^{2+} + H_2S \rightarrow A}\) (Black precipitate) + byproduct",
    r"A + aqua regia \(\rightarrow\) B + NOCl + S + \(\mathrm{H_2O}\)",
    r"B + \(\mathrm{KNO_2 + CH_3COOH \rightarrow}\) C + byproduct",
    "The spin only magnetic moment value of the metal complex C is ______ BM. (Nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{Co^{2+} + H_2S \rightarrow CoS\downarrow}\) (Black) (A)",
    r"\(\mathrm{CoS + Aqua\text{-}regia \rightarrow Co^{2+}(aq) + NOCl + S + H_2O}\) (B is \(\mathrm{Co^{2+}(aq)}\))",
    r"\(\mathrm{Co^{2+}(aq) + KNO_2 + CH_3COOH \rightarrow K_3[Co(NO_2)_6] + NO + S + H_2O}\)",
    r"In \(\mathrm{K_3[Co(NO_2)_6]}\), \(\mathrm{Co^{+3}}\) : \(\mathrm{3d^6 4s^0}\)",
    r"\(\mathrm{Co^{3+}}\) : \(d^2sp^3\) hybridisation",
    r"Number of unpaired \(e^- = 0\)",
    r"Magnetic moment \(= \sqrt{n(n+2)} = 0\) B.M"))

q(55, "Chemical Kinetics",
  p(r"Consider the following first order gas phase reaction at constant temperature",
    r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\)",
    r"If the total pressure of the gases is found to be 200 torr after 23 sec. and 300 torr upon the complete decomposition of A after a very long time, then the rate constant of the given reaction is ____\(\times 10^{-2}\ \mathrm{s^{-1}}\) (nearest integer) [Given : \(\log_{10}(2) = 0.301\)]"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{A(g) \rightarrow 2B(g) + C(g)}\)",
    r"\(P_{23} = P_0 + 2x = 200\)",
    r"\(P_\infty = 3P_0 = 300\)",
    r"\(P_0 = 100\)",
    r"\(K = \dfrac{1}{t}\ln\dfrac{P_\infty - P_0}{P_\infty - P_t}\)",
    r"\(K = \dfrac{2.3}{23}\log\dfrac{300-100}{300-200}\)",
    r"\(= \dfrac{2.3 \times 0.301}{23} = 0.0301 = 3.01 \times 10^{-2}\ \mathrm{sec^{-1}}\)"))

at(23)

q(56, "Practical Chemistry",
  p(img(56, 23, (185, 105, 445, 355), "TLC plate 10 cm tall with a 1 cm margin at the bottom and a dashed solvent front line 1 cm from the top; spot B is near the top, spot A is below it and above the bottom margin; the top, solvent front and bottom are labelled"),
    r"In the given TLC, the distance of spot A &amp; B are 5 cm &amp; 7 cm, from the bottom of TLC plate, respectively. \(R_f\) value of B is x \(\times 10^{-1}\) times more than A. The value of x is_______."),
  [], {"value": 15, "tolerance": 0},
  p(r"\(R_f = \dfrac{\text{Distance moved by substance from base line}}{\text{Distance moved by solvent from base line}}\)",
    img(56, 23, (185, 510, 520, 800), "The TLC plate with the base line 1 cm from the bottom: spot A is 4 cm above the base line, spot B is 6 cm above the base line, and the solvent front is 8 cm above the base line"),
    r"\((R_f)_A = \dfrac{4}{8}\), \((R_f)_B = \dfrac{6}{8}\)",
    r"\(\dfrac{(R_f)_B}{(R_f)_A} = \dfrac{6}{8} \times \dfrac{8}{4}\)",
    r"\((R_f)_B = 1.5\,(R_f)_A\)",
    "x = 15"))

q(57, "Structure of Atom",
  p(r"Based on Heisenberg's uncertainty principle, the uncertainty in the velocity of the electron to be found within an atomic nucleus of diameter \(10^{-15}\) m is ______\(\times 10^{9}\ \mathrm{ms^{-1}}\) (nearest integer)",
    r"[Given : mass of electron \(= 9.1 \times 10^{-31}\) kg, Plank's constant (h) \(= 6.626 \times 10^{-34}\) Js] (Value of \(\pi = 3.14\))"),
  [], {"value": 58, "tolerance": 0},
  p(r"\(m\Delta V \cdot \Delta x = \dfrac{h}{4\pi}\)",
    r"\(\Delta V = \dfrac{6.626 \times 10^{-34}}{9.1 \times 10^{-31} \times 10^{-15} \times 4 \times 3.14}\)",
    r"\(= 57.97 \times 10^{+9}\) m/sec"))

q(58, "Hydrocarbons",
  p("Number of compounds from the following which cannot undergo Friedel-Crafts reactions is :____",
    "toluene, nitrobenzene, xylene, cumene, aniline, chlorobenzene, m-nitroaniline, m-dinitrobenzene"),
  [], {"value": 4, "tolerance": 0},
  p("Compounds which can not undergo Friedel Crafts reaction are",
    img(58, 24, (190, 140, 705, 285), "Four structures: nitrobenzene (benzene with NO2), aniline (benzene with NH2), m-nitroaniline (benzene with NH2 and NO2 meta to each other), m-dinitrobenzene (benzene with two NO2 groups meta to each other)")))

at(24)

q(59, "Chemical Bonding and Molecular Structure",
  p(r"Total number of electron present in (\(\pi^*\)) molecular orbitals of \(\mathrm{O_2}\), \(\mathrm{O_2^+}\) and \(\mathrm{O_2^-}\) is_______."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{O_2}\) (16e) : \((\sigma_{1s})^2 (\sigma^*_{1s})^2 (\sigma_{2s})^2 (\sigma^*_{2s})^2 (\sigma_{2p})^2\,[(\pi_{2p})^2 = (\pi_{2p})^2],\ [(\pi^*_{2p})^1 = (\pi^*_{2p})^1]\)",
    r"Number of \(e^-\) present in (\(\pi^*\)) of \(\mathrm{O_2} = 2\)",
    r"Number of \(e^-\) present in (\(\pi^*\)) of \(\mathrm{O_2^+} = 1\)",
    r"Number of \(e^-\) present in (\(\pi^*\)) of \(\mathrm{O_2^-} = 3\)",
    r"So total \(e^-\) in (\(\pi^*\)) \(= 2 + 1 + 3 = 6\)"))

q(60, "Thermodynamics",
  p(r"When \(\Delta H_{vap} = 30\) kJ/mol and \(\Delta S_{vap} = 75\ \mathrm{J\ mol^{-1}\ K^{-1}}\), then the temperature of vapour, at one atmosphere is ______ K."),
  [], {"value": 400, "tolerance": 0},
  p(r"At equilibrium \(\Delta G_{PT} = 0\)",
    r"\(\Delta H_{vap} = T\Delta S_{vap}\)",
    r"\(30 \times 1000 = T \times 75\)",
    r"\(T = 400\) K"))

paper.save()
