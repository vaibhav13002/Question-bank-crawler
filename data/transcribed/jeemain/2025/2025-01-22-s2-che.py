"""22 Jan 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Thermodynamics",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I (Partial Derivatives)</th><th colspan='2'>List-II (Thermodynamic Quantity)</th></tr>"
    r"<tr><td>(A)</td><td>\(\left(\frac{\partial G}{\partial T}\right)_P\)</td><td>(I)</td><td>\(C_P\)</td></tr>"
    r"<tr><td>(B)</td><td>\(\left(\frac{\partial H}{\partial T}\right)_P\)</td><td>(II)</td><td>\(-S\)</td></tr>"
    r"<tr><td>(C)</td><td>\(\left(\frac{\partial G}{\partial P}\right)_T\)</td><td>(III)</td><td>\(C_V\)</td></tr>"
    r"<tr><td>(D)</td><td>\(\left(\frac{\partial U}{\partial T}\right)_V\)</td><td>(IV)</td><td>\(V\)</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A)-(I), (B)-(II), (C)-(IV), (D)-(III)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)"),
  ["D"],
  p(r"(A) \(dG = VdP - SdT\). At const. P, \(dG = -SdT\) or \(\left(\frac{\partial G}{\partial T}\right)_P = -S\)",
    r"(B) \(dH = (dQ)_P = nC_PdT\) or \(\left(\frac{\partial H}{\partial T}\right)_P = C_P\)",
    r"(C) \(dG = VdP - SdT\). At const. temperature \(dG = VdP\) or \(\left(\frac{\partial G}{\partial P}\right)_T = V\)",
    r"(D) \(dU = (dQ)_V = nC_VdT\) or \(\left(\frac{\partial U}{\partial T}\right)_V = C_V\)"))

q(52, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The most stable carbocation from the following is:"),
  opts(img(52, 3, (195, 935, 380, 1035), "4-methylbenzyl carbocation"),
       img(52, 3, (415, 935, 540, 1070), "3-methoxybenzyl carbocation"),
       img(52, 3, (630, 925, 755, 1020), "benzyl carbocation"),
       img(52, 3, (850, 925, 1035, 1030), "4-methoxybenzyl carbocation")),
  ["D"],
  p("Stability of carbocation is increased by electron donating group in given order +M > Hyperconjugation > +I",
    img(52, 3, (170, 1140, 840, 1340), "the four carbocations: p-CH3 (H.C.), m-OMe (−I), unsubstituted, and p-OMe (+M, most stable)")))

at(4)

q(53, "Chemical Bonding and Molecular Structure",
  p(r"Arrange the following compounds in increasing order of their dipole moment: \(\mathrm{HBr}\), \(\mathrm{H_2S}\), \(\mathrm{NF_3}\) and \(\mathrm{CHCl_3}\)"),
  opts(r"\(\mathrm{CHCl_3 \lt NF_3 \lt HBr \lt H_2S}\)", r"\(\mathrm{NF_3 \lt HBr \lt H_2S \lt CHCl_3}\)",
       r"\(\mathrm{H_2S \lt HBr \lt NF_3 \lt CHCl_3}\)", r"\(\mathrm{HBr \lt H_2S \lt NF_3 \lt CHCl_3}\)"),
  ["B"],
  p(r"Increasing order of dipole moment: \(\mathrm{NF_3 \lt HBr \lt H_2S \lt CHCl_3}\)"))

q(54, "Electrochemistry",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> Corrosion is an electrochemical phenomenon in which pure metal acts as an anode and impure metal as a cathode.",
    "<strong>Statement (II):</strong> The rate of corrosion is more in alkaline medium than in acidic medium.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["B"],
  p("<strong>Statement (I)</strong> true",
    "<strong>Statement (II)</strong> corrosion is more favourable in acid medium than alkaline so rate of corrosion is high in acid medium."),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 3)",
  note="Resonance's answer (option 3) contradicts its own solution, which calls Statement I true and Statement II false (option 2, NTA's key).")

q(55, "Solutions",
  p("Density of 3 M NaCl solution is 1.25 g/mL. The molality of the solution is:"),
  opts("2 m", "3 m", "1.79 m", "2.79 m"),
  ["D"],
  p(r"\(d = M\left[\frac{1}{m} + \frac{\text{mol. mass}_{\text{solute}}}{1000}\right]\) or \(1.25 = 3\left[\frac{1}{m} + \frac{58.5}{1000}\right]\)",
    r"or \(m = 2.79\) m"))

q(56, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> Nitrogen, sulphur, halogen and phosphorus present in an organic compound are detected by Lassaigne's Test.",
    "<strong>Statement (II):</strong> The elements present in the compound are converted from covalent form into ionic form by fusing the compound with Magnesium in Lassaigne's Test.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are false"),
  ["A"],
  p("In the Lassaigne's test organic compound that contains N, S, X and P are fused with sodium metal."))

at(5)

q(57, "Amines",
  p("Match the Compounds <strong>(List-I)</strong> with appropriate Catalyst/Reagents <strong>(List-II)</strong> for their reduction into corresponding amines.",
    img(57, 5, (172, 193, 618, 612), "List-I: (A) R–CO–NH2, (B) nitrobenzene, (C) R–C≡N, (D) N-alkylphthalimide; List-II: (I) NaOH (aqueous), (II) H2/Ni, (III) LiAlH4, H2O, (IV) Sn, HCl"),
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
       "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)"),
  ["A"],
  p(img(57, 5, (170, 750, 740, 1125), "R–CONH2 with LiAlH4 gives R–CH2NH2; nitrobenzene with Sn/HCl gives aniline; R–C≡N with H2/Ni gives R–CH2NH2; N-alkylphthalimide with NaOH/H2O gives phthalate and R–NH2")),
  note="The source heads the second column 'List-I'; it is List-II.")

q(58, "Redox Reactions",
  p("The species which does not undergo disproportionation reaction is:"),
  opts(r"\(\mathrm{ClO_3^-}\)", r"\(\mathrm{ClO_4^-}\)", r"\(\mathrm{ClO_2^-}\)", r"\(\mathrm{ClO^-}\)"),
  ["B"],
  p(r"In \(\mathrm{ClO_4^-}\), Cl is in max. oxidation state +7"))

at(6)

q(59, "Hydrocarbons",
  p("The alkane from below having two secondary hydrogens is:"),
  opts("2,2,3,3-Tetramethylpentane", "2,2,4,5-Tetramethylheptane", "2,2,4,4-Tetramethylhexane", "4-Ethyl-3,4-dimethyloctane"),
  ["A"],
  p("2,2,3,3-Tetramethylpentane",
    img(59, 6, (170, 298, 400, 428), "structure of 2,2,3,3-tetramethylpentane with the one CH2 marked 2° and all other carbons 1°")))

q(60, "Coordination Compounds",
  p("The correct order of the following complexes in terms of their crystal field stabilization energies is:"),
  opts(r"\(\mathrm{[Co(en)_3]^{3+} \lt [Co(NH_3)_6]^{3+} \lt [Co(NH_3)_6]^{2+} \lt [Co(NH_3)_4]^{2+}}\)",
       r"\(\mathrm{[Co(NH_3)_6]^{2+} \lt [Co(NH_3)_6]^{3+} \lt [Co(NH_3)_4]^{2+} \lt [Co(en)_3]^{3+}}\)",
       r"\(\mathrm{[Co(NH_3)_4]^{2+} \lt [Co(NH_3)_6]^{2+} \lt [Co(NH_3)_6]^{3+} \lt [Co(en)_3]^{3+}}\)",
       r"\(\mathrm{[Co(NH_3)_4]^{2+} \lt [Co(NH_3)_6]^{2+} \lt [Co(en)_3]^{3+} \lt [Co(NH_3)_6]^{3+}}\)"),
  ["C"],
  p("Order of CFSE",
    r"\(\mathrm{[Co(NH_3)_4]^{2+} \lt [Co(NH_3)_6]^{2+} \lt [Co(NH_3)_6]^{3+} \lt [Co(en)_3]^{3+}}\)",
    r"From \(\mathrm{[Co(NH_3)_6]^{2+}}\) to \(\mathrm{[Co(NH_3)_6]^{3+}}\): charge increases, CFSE increases. From \(\mathrm{[Co(NH_3)_6]^{3+}}\) to \(\mathrm{[Co(en)_3]^{3+}}\): on increasing strength of ligand, CFSE increases."),
  note="The source's solution marks the two steps with arrows under the order; written as text here.")

q(61, "The p-Block Elements",
  p("The maximum covalency of a non-metallic group 15 element 'E' with weakest E–E bond is:"),
  opts("3", "5", "4", "6"),
  ["C"],
  p("Bond energy order: N–N < P–P",
    r"Maximum possible covalency of N \(\rightarrow\) 4"))

q(62, "Hydrocarbons",
  p("When sec-butylcyclohexane reacts with bromine in the presence of sunlight, the major product is:"),
  opts(img(62, 6, (195, 1148, 292, 1282), "Br on the side-chain carbon next to the CH attached to the ring"),
       img(62, 6, (418, 1155, 505, 1282), "Br on the side-chain carbon attached to the ring"),
       img(62, 6, (632, 1160, 742, 1282), "Br on the ring carbon next to the substituted one"),
       img(62, 6, (848, 1170, 935, 1285), "Br on the ring carbon bearing the sec-butyl group")),
  ["B"],
  p(img(62, 7, (170, 125, 570, 555), "Br2/hv gives Br radicals; H abstraction at the tertiary side-chain carbon gives the most stable free radical, which takes Br from Br2")))

at(7)

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(63, 7, (170, 600, 620, 720), "toluene (excess) treated with (i) CrO2Cl2, CS2 (ii) H3O+ (iii) NaHSO3, then filtered to give residue (A)"),
    r"Residue (A) + HCl(dil) \(\rightarrow\) Compound (B)",
    "Structure of residue (A) and compound (B) formed respectively is:"),
  opts(img(63, 7, (195, 768, 580, 925), "A: benzaldehyde; B: benzoic acid"),
       img(63, 7, (630, 768, 1000, 925), "A: benzaldehyde; B: sodium benzoate"),
       img(63, 7, (195, 940, 600, 1050), "A: sodium salt of the benzaldehyde bisulphite adduct, PhCH(OH)SO3Na; B: benzaldehyde"),
       img(63, 7, (630, 925, 1000, 1060), "A: PhCH(OCrOHCl2)2; B: benzaldehyde")),
  ["C"],
  p(img(63, 7, (170, 1088, 720, 1355), "toluene with CrO2Cl2, CS2 gives the chromium complex, H3O+ gives benzaldehyde, NaHSO3 gives the bisulphite adduct A, dil. HCl gives benzaldehyde B")))

at(8)

q(64, "Equilibrium",
  p(r"The molar solubility(s) of zirconium phosphate with molecular formula \(\mathrm{(Zr^{4+})_3(PO_4^{3-})_4}\) is given by relation:"),
  opts(r"\(\left(\frac{K_{sp}}{5348}\right)^{\frac{1}{6}}\)", r"\(\left(\frac{K_{sp}}{9612}\right)^{\frac{1}{3}}\)",
       r"\(\left(\frac{K_{sp}}{6912}\right)^{\frac{1}{7}}\)", r"\(\left(\frac{K_{sp}}{8435}\right)^{\frac{1}{7}}\)"),
  ["C"],
  p(r"\(\mathrm{Zr_3(PO_4)_4(s) \rightleftharpoons 3Zr^{4+}(aq) + 4PO_4^{3-}(aq)}\) with concentrations 3s and 4s",
    r"\(K_{sp} = (3s)^3(4s)^4\)",
    r"or \(s = \left(\frac{K_{sp}}{6912}\right)^{\frac{1}{7}}\)"))

q(65, "Structure of Atom",
  p("Given below are two statements:",
    r"<strong>Statement (I):</strong> A spectral line will be observed for a \(2p_x \rightarrow 2p_y\) transition.",
    r"<strong>Statement (II):</strong> \(2p_x\) and \(2p_y\) are degenerate orbitals.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["A"],
  p(r"No spectral line will be observed as \(2p_x\) and \(2p_y\) orbitals are degenerate orbitals."))

q(66, "Chemical Kinetics",
  p("Consider the given figure and choose the <strong>correct</strong> option:",
    img(66, 8, (430, 858, 760, 1055), "energy profile: product above reactant by E2, activated complex above product by E1")),
  opts(r"Activation energy of forward reaction is \(E_1 + E_2\) and product is less stable than reactant.",
       r"Activation energy of backward reaction is \(E_1\) and product is more stable than reactant.",
       r"Activation energy of both forward and backward reaction is \(E_1 + E_2\) and reactant is more stable than product.",
       r"Activation energy of forward reaction is \(E_1 + E_2\) and product is more stable than reactant."),
  ["A"],
  p(r"Activation energy of forward reaction \(= E_1 + E_2\)",
    r"\(E_{product} > E_{reactant}\)",
    "Therefore reactant is more stable than product."))

at(9)

q(67, "Haloalkanes and Haloarenes",
  p(img(67, 9, (170, 125, 495, 190), "RBr treated with (i) Mg, dry ether (ii) H2O gives 2-methylbutane"),
    "The maximum number of RBr producing 2-methylbutane by above sequence of reactions is ______. (Consider the structural isomers only)"),
  opts("4", "3", "1", "5"),
  ["A"],
  p(img(67, 9, (170, 310, 775, 400), "the four bromides with the 2-methylbutane skeleton: Br on C1, C2, C3 and C4")))

q(68, "Coordination Compounds",
  p("Identify the homoleptic complex(es) that is/are low spin.",
    r"(A) \(\mathrm{[Fe(CN)_5NO]^{2-}}\)", r"(B) \(\mathrm{[CoF_6]^{3-}}\)", r"(C) \(\mathrm{[Fe(CN)_6]^{4-}}\)",
    r"(D) \(\mathrm{[Co(NH_3)_6]^{3+}}\)", r"(E) \(\mathrm{[Cr(H_2O)_6]^{2+}}\)",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A) and (C) only", "(C) and (D) only", "(B) and (E) only", "(C) only"),
  ["B"],
  p(r"(C) \(\mathrm{[Fe(CN)_6]^{4-}}\), homoleptic, SFL \(t_{2g}^6 e_g^0\) (low spin)"))

q(69, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> An element in the extreme left of the periodic table forms acidic oxides.",
    "<strong>Statement (II):</strong> Acid is formed during the reaction between water and oxide of a reactive element present in the extreme right of the periodic table.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are false"),
  ["C"],
  p(r"\(\rightarrow\) On extreme left alkali metals are present and their oxides are basic",
    r"\(\rightarrow\) Non-metallic character \(\uparrow\), acid strength of oxide \(\uparrow\)"))

q(70, "Biomolecules",
  p("Identify the number of structure/s from the following which can be correlated to D-glyceraldehyde.",
    img(70, 9, (170, 1055, 890, 1268), "four Fischer projections (A) to (D)")),
  opts("two", "four", "three", "one"),
  ["C"],
  p("Following sugar are related to D-glyceraldehyde.",
    img(70, 10, (170, 160, 680, 345), "structures (A), (B) and (D)")))

at(10)

q(71, "Hydrocarbons",
  p(r"The compound with molecular formula \(\mathrm{C_6H_6}\), which gives only one monobromo derivative and takes up four moles of hydrogen per mole for complete hydrogenation has ______ \(\pi\) electrons."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{H{-}C{\equiv}C{-}CH_2{-}CH_2{-}C{\equiv}CH}\)", "or",
    r"\(\mathrm{CH_3{-}C{\equiv}C{-}C{\equiv}C{-}CH_3}\)"),
  note="The source prints 'π elements'; the answer 8 counts π electrons (four π bonds). The first structure in the solution would give two monobromo derivatives; only hexa-2,4-diyne fits.")

q(72, "Some Basic Concepts of Chemistry",
  p(r"20 mL of 2 M NaOH solution is added to 400 mL of 0.5 M NaOH solution. The final concentration of the solution is ______ \(\times 10^{-2}\) M. (Nearest integer)"),
  [], {"value": 57, "tolerance": 0},
  p(r"Dilution formula \(M_1V_1 + M_2V_2 = M_fV_f\)",
    r"or \(M_f = \frac{2 \times 20 + 0.5 \times 400}{420} = 0.571\) M \(= 57.1 \times 10^{-2}\) M"))

q(73, "Thermodynamics",
  p(r"Consider the following cases of standard enthalpy of reaction (\(\Delta H_r^\circ\) in kJ mol\(^{-1}\))",
    r"\(\mathrm{C_2H_6(g) + \frac{7}{2}O_2(g) \rightarrow 2CO_2(g) + 3H_2O(\ell)}\) \(\quad \Delta H_1^\circ = -1550\)",
    r"\(\mathrm{C(graphite) + O_2(g) \rightarrow CO_2(g)}\) \(\quad \Delta H_2^\circ = -393.5\)",
    r"\(\mathrm{H_2(g) + \frac{1}{2}O_2(g) \rightarrow H_2O(\ell)}\) \(\quad \Delta H_3^\circ = -286\)",
    r"The magnitude of \(\Delta H^\circ_{f\,\mathrm{C_2H_6(g)}}\) is ______ kJ mol\(^{-1}\) (Nearest integer)."),
  [], {"value": 95, "tolerance": 0},
  p(r"\(\mathrm{2C(s) + 3H_2(g) \longrightarrow C_2H_6(g)}\), \(\Delta H_f^\circ\)",
    r"\(\Delta H_f^\circ = \Sigma (\Delta H^\circ_{c})_R - \Sigma (\Delta H^\circ_{c})_P\)",
    r"\(= 2\Delta H_2^\circ + 3\Delta H_3^\circ - \Delta H_1^\circ\)",
    r"\(= -95\) kJ/mol, magnitude 95"))

at(11)

q(74, "Structure of Atom",
  p(r'Niobium (Nb) and ruthenium (Ru) have "x" and "y" number of electrons in their respective 4d orbitals. The value of x + y is ______.'),
  [], {"value": 11, "tolerance": 0},
  p(r"\(_{41}\mathrm{Nb}\ [\mathrm{Kr}]4d^4 5s^1\), \(_{44}\mathrm{Ru}\ [\mathrm{Kr}]4d^7 5s^1\)",
    r"Number of electrons in 4d \(= 4 + 7 = 11\)"))

q(75, "Coordination Compounds",
  p(r"The complex of \(\mathrm{Ni^{2+}}\) ion and dimethyl glyoxime contains ______ number of Hydrogen (H) atoms."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(\mathrm{[Ni(dmg)_2]}\downarrow\) red ppt.",
    img(75, 11, (170, 435, 545, 615), "structure of bis(dimethylglyoximato)nickel(II) with two O–H···O hydrogen bonds")))


paper.save()
