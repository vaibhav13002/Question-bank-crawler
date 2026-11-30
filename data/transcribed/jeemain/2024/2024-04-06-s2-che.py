"""6 Apr 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-06-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(13)

q(31, "Hydrocarbons",
  p(img(31, 13, (185, 215, 700, 330), "Four benzene derivatives: (I) toluene (CH3), (II) benzene, (III) anisole (OCH3), (IV) trifluoromethylbenzene (CF3)"),
    "The <strong>correct</strong> arrangement for decreasing order of electrophilic substitution for above compounds"),
  opts(r"(IV) &gt; (I) &gt; (II) &gt; (III)", r"(III) &gt; (I) &gt; (II) &gt; (IV)",
       r"(II) &gt; (IV) &gt; (III) &gt; (I)", r"(III) &gt; (IV) &gt; (II) &gt; (I)"),
  ["B"],
  p(img(31, 13, (185, 455, 600, 555), "Order of reactivity: anisole (OMe, +M) greater than toluene (CH3, +H/+I) greater than benzene greater than trifluoromethylbenzene (CF3, -I)")))

q(32, "Solutions",
  p(r"Molality (m) of 3 M aqueous solution of NaCl is :",
    r"(Given : Density of solution = 1.25 g mL<sup>&minus;1</sup>, Molar mass in g mol<sup>&minus;1</sup> : Na-23, Cl-35.5)"),
  opts("2.90 m", "2.79 m", "1.90 m", "3.85 m"),
  ["B"],
  p("3 moles are present in 1 litre solution",
    r"\(\text{molality} = \dfrac{3 \times 1000}{1.25 \times 1000 - [3 \times 58.5]} = 2.79\ m\)"))

q(33, "Biomolecules",
  p("The incorrect statements regarding enzymes are:",
    "(A) Enzymes are biocatalysts.",
    "(B) Enzymes are non-specific and can catalyse different kinds of reactions.",
    "(C) Most Enzymes are globular proteins.",
    "(D) Enzyme - oxidase catalyses the hydrolysis of maltose into glucose.",
    "Choose the correct answer from the option given below:"),
  opts("(B) and (C)", "(B), (C) and (D)", "(B) and (D)", "(A), (B) and (C)"),
  ["C"],
  p("Direct NCERT Based"))

q(34, "Haloalkanes and Haloarenes",
  p(img(34, 13, (185, 1030, 640, 1130), "(1-Chloropropyl)cyclohexane, i.e. a cyclohexane ring joined to CH(Cl)CH2CH3, treated with NaOH in H2O to give major product A"),
    r"Consider the above chemical reaction. Product \"A\" is :"),
  opts(img(34, 13, (215, 1165, 430, 1255), "1-Cyclohexylpropan-2-ol: a cyclohexane ring joined to a CH2, then a CH bearing OH and a CH3"),
       img(34, 13, (650, 1175, 860, 1263), "1-Propylcyclohexan-1-ol: a cyclohexane ring in which one carbon carries both an OH and a propyl group"),
       img(34, 13, (215, 1305, 415, 1405), "2-Propylcyclohexan-1-ol: a cyclohexane ring with an OH on one carbon and, on the adjacent carbon, a propyl group"),
       img(34, 13, (645, 1260, 860, 1385), "1-Cyclohexylpropan-1-ol: a cyclohexane ring joined to a CH bearing OH and an ethyl group")),
  ["B"],
  p(img(34, 14, (195, 165, 700, 600), "SN1 mechanism: the chloro compound with NaOH/H2O gives a secondary carbocation next to the ring; a 1,2-hydride shift gives the tertiary carbocation on the ring carbon, which is attacked by OH to give 1-propylcyclohexan-1-ol (major product)")))

at(14)

q(35, "Practical Chemistry",
  p("During the detection of acidic radical present in a salt, a student gets a pale yellow precipitate soluble with difficulty in NH<sub>4</sub>OH solution when sodium carbonate extract was first acidified with dil. HNO<sub>3</sub> and then AgNO<sub>3</sub> solution was added. This indicates presence of :"),
  opts(r"\(\mathrm{Br^-}\)", r"\(\mathrm{CO_3^{2-}}\)", r"\(\mathrm{I^-}\)", r"\(\mathrm{Cl^-}\)"),
  ["A"],
  p(r"\(\mathrm{Ag^+ + I^- \rightarrow AgI}\) Yellow ppt.",
    r"\(\mathrm{Ag^+ + Cl^- \rightarrow AgCl}\) White ppt",
    r"\(\mathrm{Ag^+ + Br^- \rightarrow AgBr}\) Pale yellow ppt"))

q(36, "Electrochemistry",
  p("How can an electrochemical cell be converted into an electrolytic cell ?"),
  opts(r"Applying an external opposite potential greater than \(E^0_{cell}\)",
       "Reversing the flow of ions in salt bridge.",
       r"Applying an external opposite potential lower than \(E^0_{cell}\)",
       "Exchanging the electrodes at anode and cathode."),
  ["A"],
  p(r"Applied external potential should be greater than \(E^0_{cell}\) in opposite direction"))

q(37, "The d- and f-Block Elements",
  p("Arrange the following elements in the increasing order of number of unpaired electrons in it.",
    "(A) Sc", "(B) Cr", "(C) V", "(D) Ti", "(E) Mn",
    "Choose the correct answer from the options given below:"),
  opts(r"(C) &lt; (E) &lt; (B) &lt; (A) &lt; (D)", r"(B) &lt; (C) &lt; (D) &lt; (E) &lt; (A)",
       r"(A) &lt; (D) &lt; (C) &lt; (B) &lt; (E)", r"(A) &lt; (D) &lt; (C) &lt; (E) &lt; (B)"),
  ["D"],
  p("Unpaired electron",
    r"Sc [Ar] \(4s^2 3d^1\): 1",
    r"Cr [Ar] \(4s^1 3d^5\): 6",
    r"V [Ar] \(4s^2 3d^3\): 3",
    r"Ti : [Ar] \(4s^2 3d^2\): 2",
    r"Mn : [Ar] \(4s^2 3d^5\): 5"))

at(15)

q(38, "The s-Block Elements",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    '<table><tr><th colspan="2">List-I<br>Alkali Metal</th><th colspan="2">List-II<br>Emission Wavelength in nm</th></tr>'
    '<tr><td>(A)</td><td>Li</td><td>(I)</td><td>589.2</td></tr>'
    '<tr><td>(B)</td><td>Na</td><td>(II)</td><td>455.5</td></tr>'
    '<tr><td>(C)</td><td>Rb</td><td>(III)</td><td>670.8</td></tr>'
    '<tr><td>(D)</td><td>Cs</td><td>(IV)</td><td>780.0</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A)-(I), (B)-(IV), (C)-(III), (D)-(II)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)", "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)"),
  ["B"],
  p("Fact Based"))

q(39, "Hydrocarbons",
  p("The major products formed:",
    img(39, 15, (185, 500, 640, 618), "Anisole (methoxybenzene) treated with HNO3, H2SO4 to give A, which with Br2 (excess) and Fe gives B"),
    "A and B respectively are :"),
  opts(img(39, 15, (185, 655, 565, 815), "(1) A: 2-nitroanisole (OCH3 with NO2 on the adjacent carbon); B: OCH3 with an ortho Br on one side, an ortho NO2 on the other side, and a Br para to OCH3"),
       img(39, 15, (615, 650, 990, 820), "(2) A: 4-nitroanisole (OCH3 and NO2 para to each other); B: 2,6-dibromo-4-nitroanisole (OCH3 at the top, a Br on each ortho position, NO2 para)"),
       img(39, 15, (185, 820, 590, 990), "(3) A: 2-nitroanisole (OCH3 and NO2 adjacent); B: OCH3 with an ortho NO2 and a Br para to OCH3"),
       img(39, 15, (615, 820, 1000, 990), "(4) A: 4-nitroanisole (OCH3 and NO2 para to each other); B: OCH3 with one Br ortho and NO2 para")),
  ["B"],
  p(img(39, 15, (185, 1040, 560, 1355), "Anisole with HNO3-H2SO4 gives 4-nitroanisole (A); A with Br2 (excess)/Fe gives 2,6-dibromo-4-nitroanisole (B)")))

at(16)

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The incorrect statement regarding the geometrical isomers of 2-butene is:"),
  opts("cis-2-butene and trans-2-butene are not interconvertible at room temperature.",
       "cis-2-butene has less dipole moment than trans-2-butene.",
       "trans-2-butene is more stable than cis-2-butene.",
       "cis-2-butene and trans-2-butene are stereoisomers."),
  ["B"],
  p(img(40, 16, (185, 300, 610, 490), "Cis-but-2-ene (both CH3 groups on the same side of C=C, with the bond dipoles adding: polar) and trans-but-2-ene (CH3 groups on opposite sides, the dipoles cancelling: non-polar)"),
    "Cis&ndash;but&ndash;2&ndash;ene has higher Dipole moment than trans&ndash;but&ndash;2&ndash;ene."))

q(41, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> \(\mathrm{PF_5}\) and \(\mathrm{BrF_5}\) both exhibit \(sp^3d\) hybridisation.",
    r"<strong>Statement II:</strong> Both \(\mathrm{SF_6}\) and \(\mathrm{[Co(NH_3)_6]^{3+}}\) exhibit \(sp^3d^2\) hybridisation.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["C"],
  p('<table><tr><th></th><th>Hybridisation</th><th></th><th>Hybridisation</th></tr>'
    r'<tr><td>\(\mathrm{PF_5}\)</td><td>\(sp^3d\)</td><td>\(\mathrm{SF_6}\)</td><td>\(sp^3d^2\)</td></tr>'
    r'<tr><td>\(\mathrm{BrF_5}\)</td><td>\(sp^3d^2\)</td><td>\(\mathrm{[Co(NH_3)_6]^{3+}}\)</td><td>\(d^2sp^3\)</td></tr></table>',
    "Both Statement (1) and (2) are false."))

q(42, "The p-Block Elements",
  p(r"The number of ions from the following that are expected to behave as oxidising agent is",
    r"\(\mathrm{Sn^{4+},\ Sn^{2+},\ Pb^{2+},\ Tl^{3+},\ Pb^{4+},\ Tl^{1+}}\)"),
  opts("3", "4", "1", "2"),
  ["D"],
  p(r"Due to inert pair effect; \(\mathrm{Tl^{+3}}\) and \(\mathrm{Pb^{+4}}\) can behave as oxidising agents."))

q(43, "Amines",
  p("Identify the product (A) in the following reaction",
    img(43, 16, (195, 1090, 500, 1170), "Aniline treated successively with (i) NaNO2 + HCl, (ii) Cu2Cl2, (iii) NaOH, 623 K, 300 atm, (iv) H+, to give product A")),
  opts(img(43, 16, (220, 1170, 300, 1335), "p-Aminophenol: a benzene ring with NH2 and OH para to each other"),
       img(43, 16, (430, 1180, 510, 1300), "Phenol: a benzene ring with one OH"),
       img(43, 16, (645, 1190, 710, 1325), "p-Chloroaniline: a benzene ring with NH2 and Cl para to each other"),
       img(43, 16, (860, 1190, 925, 1315), "p-Chlorophenol: a benzene ring with Cl and OH para to each other")),
  ["B"],
  p(img(43, 17, (185, 105, 680, 470), "Aniline with NaNO2 + HCl gives the diazonium chloride (drawn with an NO2 on the ring, as printed); with Cu2Cl2 this gives chlorobenzene; with NaOH at 623 K, 300 atm and then H+ this gives phenol (A)")))

at(17)

q(44, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The correct statements among the following, for a \"chromatography\" purification method is:"),
  opts("Organic compounds run faster than solvent in the thin layer chromatography plate.",
       "Non-polar compounds are retained at top and polar compounds come down in column chromatography.",
       r"\(R_f\) of a polar compound is smaller than that of a non-polar compound.",
       r"\(R_f\) is an integral value."),
  ["C"],
  p(r"Non polar compounds are having higher value of \(R_f\) than polar compound."))

q(45, "The p-Block Elements",
  p("Evaluate the following statements related to group 14 elements for their correctness.",
    "(A) Covalent radius decreases down the group from C to Pb in a regular manner.",
    "(B) Electronegativity decreases from C to Pb down the group gradually.",
    "(C) Maximum covalence of C is 4 whereas other elements can expand their covalence due to presence of d orbitals.",
    r"(D) Heavier elements do not form \(p\pi\)-\(p\pi\) bonds.",
    "(E) Carbon can exhibit negative oxidation states.",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(C), (D) and (E) Only", "(A) and (B) Only", "(A), (B) and (C) Only", "(C) and (D) Only"),
  ["A"],
  p("(A) Down the group ; radius increase",
    "(B) EN does not decrease gradually from C to Pb.",
    "(C) Correct",
    "(D) Correct.",
    "(E) Range of oxidation state of carbon ; &minus;4 to +4"))

at(18)

q(46, "Redox Reactions",
  p("Match <strong>List-I</strong> with the <strong>List-II</strong>",
    '<table><tr><th colspan="2">List-I<br>Reaction</th><th colspan="2">List-II<br>Type of redox reaction</th></tr>'
    r'<tr><td>(A)</td><td>\(\mathrm{N_{2(g)} + O_{2(g)} \rightarrow 2NO_{(g)}}\)</td><td>(I)</td><td>Decomposition</td></tr>'
    r'<tr><td>(B)</td><td>\(\mathrm{2Pb(NO_3)_{2(s)} \rightarrow 2PbO_{(s)} + 4NO_{2(g)} + O_{2(g)}}\)</td><td>(II)</td><td>Displacement</td></tr>'
    r'<tr><td>(C)</td><td>\(\mathrm{2Na_{(s)} + 2H_2O_{(l)} \rightarrow 2NaOH_{(aq)} + H_{2(g)}}\)</td><td>(III)</td><td>Disproportionation</td></tr>'
    r'<tr><td>(D)</td><td>\(\mathrm{2NO_{2(g)} + 2^-OH_{(aq)} \rightarrow NO_{2(aq)}^- + NO_{3(aq)}^- + H_2O_{(l)}}\)</td><td>(IV)</td><td>Combination</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)"),
  ["D"],
  p(r"A \(\rightarrow\) (IV)", r"B \(\rightarrow\) (I)", r"C \(\rightarrow\) (II)", r"D \(\rightarrow\) (III)"))

q(47, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the given reaction, identify the major product P.",
    r"\(\mathrm{CH_3-COOH \xrightarrow[(iv)\ H_2O/\overline{O}H,\ \Delta]{(i)\ LiAlH_4\ \ (ii)\ PCC\ \ (iii)\ HCN/\overline{O}H} \text{\"P\"}}\)"),
  opts(r"\(\mathrm{CH_3-CH_2-CH_2-OH}\)", r"\(\mathrm{CH_3-CH_2-CO-NH_2}\)",
       r"\(\mathrm{CH_3-CO-CH_2CH_3}\)", r"\(\mathrm{CH_3-CH(OH)-COOH}\)"),
  ["D"],
  p(r"\(\mathrm{CH_3COOH \xrightarrow{LiAlH_4} CH_3CH_2OH}\)",
    r"\(\mathrm{CH_3CH_2OH \xrightarrow{PCC} CH_3CHO}\)",
    r"\(\mathrm{CH_3CHO \xrightarrow{HCN/\overline{O}H} CH_3CH(OH)CN}\)",
    r"\(\mathrm{CH_3CH(OH)CN \xrightarrow{H_2O/\overline{O}H,\ \Delta} CH_3CH(OH)COOH}\)"))

at(19)

q(48, "Coordination Compounds",
  p(r"The correct IUPAC name of \(\mathrm{[PtBr_2(PMe_3)_2]}\) is:"),
  opts("bis(trimethylphosphine)dibromoplatinum(II)", "bis[bromo(trimethylphosphine)]platinum(II)",
       "dibromobis(trimethylphosphine)platinum(II)", "dibromodi(trimethylphosphine)platinum(II)"),
  ["C"],
  p("Dibromo bis(trimethylphosphine) platinum (II)"))

q(49, "Coordination Compounds",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    '<table><tr><th colspan="2">List-I<br>Tetrahedral Complex</th><th colspan="2">List-II<br>Electronic configuration</th></tr>'
    r'<tr><td>(A)</td><td>\(\mathrm{TiCl_4}\)</td><td>(I)</td><td>\(e^2,\ t_2^0\)</td></tr>'
    r'<tr><td>(B)</td><td>\(\mathrm{[FeO_4]^{2-}}\)</td><td>(II)</td><td>\(e^4,\ t_2^3\)</td></tr>'
    r'<tr><td>(C)</td><td>\(\mathrm{[FeCl_4]^-}\)</td><td>(III)</td><td>\(e^0,\ t_2^0\)</td></tr>'
    r'<tr><td>(D)</td><td>\(\mathrm{[CoCl_4]^{2-}}\)</td><td>(IV)</td><td>\(e^2,\ t_2^3\)</td></tr></table>',
    "Choose the <strong>correct</strong> answer from the option given below:"),
  opts("(A)-(I), (B)-(III), (C)-(IV), (D)-(II)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)",
       "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)"),
  ["D"],
  p(r"\(\mathrm{TiCl_4 \rightarrow Ti^{4+}}\): \(e^0,\ t_2^0\)",
    r"\(\mathrm{[FeO_4]^{2-} \rightarrow Fe^{6+}}\): \(e^2,\ t_2^0\)",
    r"\(\mathrm{[FeCl_4]^- \rightarrow Fe^{3+}}\): \(e^2,\ t_2^3\)",
    r"\(\mathrm{[CoCl_4]^{2-} \rightarrow Co^{2+}}\): \(e^4,\ t_2^3\)"))

q(50, "Equilibrium",
  p(r"The ratio \(\dfrac{K_P}{K_C}\) for the reaction :",
    r"\(\mathrm{CO_{(g)} + \frac{1}{2}O_{2(g)} \rightleftharpoons CO_{2(g)}}\) is ;"),
  opts(r"\((RT)^{1/2}\)", r"\(RT\)", "1", r"\(\dfrac{1}{\sqrt{RT}}\)"),
  ["D"],
  p(r"\(\mathrm{CO_{(g)} + \frac{1}{2}O_{2(g)} \rightleftharpoons CO_{2(g)}}\)",
    r"\(\Delta n_g = 1 - \left(1 + \frac{1}{2}\right) = -\frac{1}{2}\)",
    r"\(\dfrac{K_P}{K_C} = (RT)^{\Delta n_g} = \dfrac{1}{\sqrt{RT}}\)"))

at(20)

q(51, "Amines",
  p(r"An amine (X) is prepared by ammonolysis of benzyl chloride. On adding p-toluenesulphonyl chloride to it the solution remains clear. Molar mass of the amine (X) formed is______ g mol<sup>&minus;1</sup>.",
    r"(Given molar mass in g mol<sup>&minus;1</sup> C : 12, H : 1, O : 16, N : 14)"),
  [], {"value": 287, "tolerance": 0},
  p(r"Benzyl chloride (excess) with \(\mathrm{NH_3}\) gives \(\mathrm{(PhCH_2)_3N}\), X (3&deg; amine).",
    r"Molar Mass of (X) is 287 g mol<sup>&minus;1</sup>"))

q(52, "Coordination Compounds",
  p("Consider the following reactions",
    r"\(\mathrm{NiS + HNO_3 + HCl \rightarrow A + NO + S + H_2O}\)",
    r"\(\mathrm{A + NH_4OH + \underset{CH_3-C=N-OH}{\overset{CH_3-C=N-OH}{|}} \rightarrow B + NH_4Cl + H_2O}\)",
    "The number of protons that do not involve in hydrogen bonding in the product B is______."),
  [], {"value": 12, "tolerance": 0},
  p(img(52, 20, (185, 700, 540, 950), "Structure of B, nickel dimethylglyoximate: Ni at the centre bonded to four N atoms of two dimethylglyoxime units; two O-H...O hydrogen bonds link the two units, and each unit carries two CH3 groups"),
    r"\(\mathrm{3NiS + 2HNO_3 + 6HCl \longrightarrow 3NiCl_2 + 2NO + 3S + 4H_2O}\)",
    r"\(\mathrm{NiCl_2 + 2NH_4OH + dimethylglyoxime \rightarrow NH_4Cl + H_2O + (B)}\)"))

q(53, "Solutions",
  p(r"When 'x' &times; 10<sup>&minus;2</sup> mL methanol (molar mass = 32 g ; density = 0.792 g/cm<sup>3</sup>) is added to 100 mL water (density = 1 g/cm<sup>3</sup>), the following diagram is obtained.",
    img(53, 20, (480, 1150, 780, 1360), "Vapour pressure against temperature: curves for water and for the methanolic solution, and the frozen-system curve; the freezing point of the solution is marked at 270.65 K and that of water at 273.15 K"),
    r"x = ........................(nearest integer)",
    r"[Given : Molal freezing point depression constant of water at 273.15 K is 1.86 K kg mol<sup>&minus;1</sup>]"),
  [], {"value": 543, "tolerance": 0},
  p(r"\(\Delta T_f = 273.15 - 270.65 = 2.5\ \text{K}\)",
    r"\(\Delta T_f = K_f m \Rightarrow 2.5 = 1.86 \times \dfrac{n}{0.1}\)",
    r"\(\Rightarrow n = 0.1344\) moles",
    r"\(\Rightarrow w = 0.1344 \times 32 = 4.3\) g",
    r"Volume \(= \dfrac{4.3}{0.792} = 5.43\) ml \(= 543 \times 10^{-2}\) ml"))

at(21)

q(54, "Alcohols, Phenols and Ethers",
  p(img(54, 21, (185, 380, 680, 510), "Ethoxybenzene (phenetole) treated with HNO3, H2SO4 to give major product P, which with 2 Br2 and Fe gives major product Q"),
    r"The ratio of number of oxygen atoms to bromine atoms in the product Q is_____ &times; 10<sup>&minus;1</sup>."),
  [], {"value": 15, "tolerance": 0},
  p(img(54, 21, (180, 605, 565, 1030), "Ethoxybenzene with HNO3 + H2SO4 gives 4-nitroethoxybenzene (P); with 2 Br2-Fe this gives 2,6-dibromo-4-nitroethoxybenzene (Q), with OC2H5 at the top, a Br on each ortho position and NO2 para")))

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Number of carbocation from the following that are not stabilized by hyperconjugation is ............",
    img(55, 21, (425, 1110, 820, 1390), "Seven carbocations as printed: a branched alkyl cation with the + on a carbon in a branched chain, a second alkyl cation labelled (tert.-Butyl), another labelled (tert.-Butyl), the methyl cation CH3+, the cyclopentadienyl cation (five-membered ring with two C=C and a + on the remaining carbon), CH2+-O-CH3, a tert-butyl cation (+ on a carbon bonded to three methyl groups), and (CH3)2N-CH2+")),
  [], {"value": 5, "tolerance": 0},
  p(img(55, 22, (200, 150, 520, 390), "The solution's carbocations: a cation with the charge on a carbon bonded to two tert-butyl groups, CH3+, the cyclopentadienyl cation, +CH2-O-CH3 and a dimethylaminomethyl cation (CH3)2N-CH2+"),
    "These five have no C-H bond on a carbon next to the positive carbon, so they are not stabilized by hyperconjugation; the other two (the branched alkyl cation and the tert-butyl cation) are.",
    "Answer = 5"),
  key="Verified on review (printed key: 5)",
  note="In the question figure the structure with ⊕ flanked by the labels '(tert.-Butyl) (tert.-Butyl)' is the di-tert-butylmethyl cation, as in the solution. Of the seven, (tBu)2CH+, CH3+, the cyclopentadienyl cation, +CH2-O-CH3 and (CH3)2N-CH2+ have no α C-H, so 5 are not stabilized by hyperconjugation.")

at(22)

q(56, "Thermodynamics",
  p(r"For the reaction at 298 K, \(\mathrm{2A + B \rightarrow C}\). \(\Delta H = 400\ \text{kJ mol}^{-1}\) and \(\Delta S = 0.2\ \text{kJ mol}^{-1}\text{K}^{-1}\). The reaction will become spontaneous above______ K."),
  [], {"value": 2000, "tolerance": 0},
  p(r"\(\Delta G = 0\)",
    r"\(T = \dfrac{\Delta H}{\Delta S} = \dfrac{400}{0.2} = 2000\ \text{K}\)"))

q(57, "Chemical Bonding and Molecular Structure",
  p(r"Total number of species from the following with central atom utilising \(sp^2\) hybrid orbitals for bonding is.............",
    r"\(\mathrm{NH_3,\ SO_2,\ SiO_2,\ BeCl_2,\ C_2H_2,\ C_2H_4,\ BCl_3,\ HCHO,\ C_6H_6,\ BF_3,\ C_2H_4Cl_2}\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"Central atom utilising \(sp^2\) hybrid orbitals: \(\mathrm{SO_2,\ C_2H_4,\ BCl_3,\ HCHO,\ C_6H_6,\ BF_3}\)"))

q(58, "Chemical Kinetics",
  p("Consider the two different first order reactions given below",
    r"\(\mathrm{A + B \rightarrow C}\) (Reaction 1)",
    r"\(\mathrm{P \rightarrow Q}\) (Reaction 2)",
    r"The ratio of the half life of Reaction 1 : Reaction 2 is 5 : 2. If \(t_1\) and \(t_2\) represent the time taken to complete \(\frac{2}{3}\)rd and \(\frac{4}{5}\)th of reaction 1 and Reaction 2, respectively, then the value of the ratio \(t_1 : t_2\) is ________ &times; 10<sup>&minus;1</sup> (nearest integer).",
    r"[Given : \(\log_{10}(3) = 0.477\) and \(\log_{10}(5) = 0.699\)]"),
  [], {"value": 17, "tolerance": 0},
  p(r"\(\dfrac{(t_{1/2})_I}{(t_{1/2})_{II}} = \dfrac{K_2}{K_1} = \dfrac{5}{2}\)",
    r"\(\therefore K_1 t_1 = \ln \dfrac{1}{1 - \frac{2}{3}} = \ln 3\)",
    r"\(K_2 t_2 = \ln \dfrac{1}{1 - \frac{4}{5}} = \ln 5\)",
    r"\(\Rightarrow \dfrac{K_1}{K_2} \times \dfrac{t_1}{t_2} = \dfrac{0.477}{0.699}\)",
    r"\(\Rightarrow \dfrac{t_1}{t_2} = \dfrac{0.477}{0.699} \times \dfrac{5}{2} = 1.7 = 17 \times 10^{-1}\)"))

at(23)

q(59, "Structure of Atom",
  p(r"For hydrogen atom, energy of an electron in first excited state is &minus; 3.4 eV, K.E. of the same electron of hydrogen atom is x eV. Value of x is______ &times; 10<sup>&minus;1</sup> eV. (Nearest integer)"),
  [], {"value": 34, "tolerance": 0},
  p(r"\(E_2 = -3.4\) eV",
    r"\(KE = -E_2\)",
    r"\(KE = 3.4\) eV",
    r"\(KE = 34 \times 10^{-1}\) eV",
    r"\(x = 34\)"))

q(60, "The d- and f-Block Elements",
  p(r"Among \(\mathrm{VO_2^+}\), \(\mathrm{MnO_4^-}\) and \(\mathrm{Cr_2O_7^{2-}}\), the spin-only magnetic moment value of the species with least oxidizing ability is ....................BM (Nearest integer).",
    "(Given atomic member V = 23, Mn = 25, Cr = 24)"),
  [], {"value": 0, "tolerance": 0},
  p("For 3d transition series;",
    r"Oxidising power : \(\mathrm{V^{+5} \lt Cr^{+6} \lt Mn^{+7}}\)",
    r"\(\mathrm{V^{+5}}\) : [Ar] \(4s^0\,3d^0\)",
    "Number of unpaired electron = 0",
    r"\(\mu = 0\)"))

paper.save()
