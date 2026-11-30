"""26 Feb 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-26-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Hydrocarbons",
  p("For the given reaction:",
    img(1, 2, (170, 235, 670, 355), "3-ethylbenzonitrile (a benzene ring with CH2CH3 at the top and CN at the bottom) treated with Br2 and UV light to give A, the major monobrominated product", level=215),
    "What is 'A'?"),
  opts(img(1, 2, (200, 415, 385, 540), "benzene ring with CH2CH3 at the top, Br at the lower left and CN at the lower right", level=215),
       img(1, 2, (413, 405, 595, 540), "benzene ring with a CH(Br)CH3 side chain at the top and CN at the lower right", level=215),
       img(1, 2, (626, 420, 790, 565), "benzene ring with CH2CH3 at the top, CN at the right and Br at the bottom", level=215),
       img(1, 2, (843, 420, 985, 540), "benzene ring with CH2CH3 at the top, Br next to it on the upper right and CN at the lower right", level=215)),
  ["B"],
  p(img(1, 2, (170, 610, 800, 770), "3-ethylbenzonitrile with Br2 and UV light gives 3-(1-bromoethyl)benzonitrile, bromine on the carbon next to the ring", level=215),
    "Based on free radical stability by free radical substitution mechanism."))

q(2, "The p-Block Elements",
  p(r"On treating a compound with warm dil. \(\mathrm{H_2SO_4}\), gas X is evolved which turns \(\mathrm{K_2Cr_2O_7}\) paper acidified with dil. \(\mathrm{H_2SO_4}\) to a green compound Y. X and Y respectively are:"),
  opts(r"X = \(\mathrm{SO_2}\), Y = \(\mathrm{Cr_2(SO_4)_3}\)", r"X = \(\mathrm{SO_2}\), Y = \(\mathrm{Cr_2O_3}\)",
       r"X = \(\mathrm{SO_3}\), Y = \(\mathrm{Cr_2(SO_4)_3}\)", r"X = \(\mathrm{SO_3}\), Y = \(\mathrm{Cr_2O_3}\)"),
  ["A"],
  p(r"\(\mathrm{K_2Cr_2O_7 + H_2SO_4 + SO_2 \longrightarrow K_2SO_4 + Cr_2(SO_4)_3 + H_2O}\) (\(\mathrm{Cr_2(SO_4)_3}\) is green)"))

q(3, "General Principles and Processes of Isolation of Elements",
  p("Match List-I with List-II.",
    "<strong>List-I (Ore)</strong>", "(a) Kernite", "(b) Cassiterite", "(c) Calamine", "(d) Cryolite",
    "<strong>List-II (Element Present)</strong>", "(i) Tin", "(ii) Boron", "(iii) Fluorine", "(iv) Zinc",
    "Choose the most appropriate answer from the options given below:"),
  opts(r"a \(\to\) (ii), b \(\to\) (i), c \(\to\) (iv), d \(\to\) (iii)", r"a \(\to\) (i), b \(\to\) (iii), c \(\to\) (iv), d \(\to\) (ii)",
       r"a \(\to\) (iii), b \(\to\) (i), c \(\to\) (ii), d \(\to\) (iv)", r"a \(\to\) (ii), b \(\to\) (iv), c \(\to\) (i), d \(\to\) (iii)"),
  ["A"],
  p("Cryolite: \\(\\mathrm{Na_3AlF_6}\\); Calamine: \\(\\mathrm{ZnCO_3}\\); Cassiterite: \\(\\mathrm{SnO_2}\\); Kernite: \\(\\mathrm{Na_2B_4O_7 \\cdot 4H_2O}\\)."))

at(3)

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    "<strong>Statement-I :</strong> A mixture of chloroform and aniline can be separated by simple distillation.",
    "<strong>Statement-II :</strong> When separating aniline from a mixture of aniline and water by steam distillation aniline boils below its boiling point."),
  opts("Statement-I is true but Statement-II is false.", "Both Statement-I and Statement-II are false.",
       "Statement-I is false but Statement-II is true.", "Both Statement-I and Statement-II are true."),
  ["D"],
  None)

q(5, "Hydrogen",
  p("Statements about heavy water are given below.",
    "A. Heavy water is used in exchange reactions for the study of reaction mechanism.",
    "B. Heavy water is prepared by exhaustive electrolysis of water.",
    "C. Heavy water has higher boiling point than ordinary water.",
    r"D. Viscosity of \(\mathrm{H_2O}\) is greater than \(\mathrm{D_2O}\)."),
  opts("A and D only", "A and C only", "A and B only", "A, B and C only"),
  ["D"],
  p("(A) Chemical reactions of heavy water are slower than water.",
    "(B) Heavy water prepared by exhaustive electrolysis of water.",
    r"(C) \((\mathrm{BP})_{\mathrm{D_2O}} \gt (\mathrm{BP})_{\mathrm{H_2O}}\)",
    r"(D) Viscosity of \(\mathrm{D_2O}\) \(\gt\) viscosity of \(\mathrm{H_2O}\)."))

q(6, "The d- and f-Block Elements",
  p(r"Which one of the following lanthanoids does not form \(\mathrm{MO_2}\)?", "[M is lanthanoid metal]"),
  opts("Nd", "Yb", "Dy", "Pr"),
  ["B"],
  p(r"Nd, Dy and Pr exhibit +4 state in oxide \(\mathrm{MO_2}\)."))

at(4)

q(7, "Environmental Chemistry",
  p("The presence of ozone in troposphere:"),
  opts("Protect us from greenhouse effect", "generates photochemical smog", "protects us from the X-ray radiation", "protects us from the UV radiation"),
  ["B"],
  p("From NCERT (Environmental chemistry)"))

q(8, "Biomolecules",
  p("Which of the following vitamin is helpful in delaying the blood clotting."),
  opts("Vitamin B", "Vitamin C", "Vitamin E", "Vitamin K"),
  ["D"],
  p("From NCERT (Biomolecules)"))

q(9, "Hydrocarbons",
  p("For the given reaction:",
    img(9, 4, (170, 490, 675, 585), "CH3-CH=CHBr (written as CH=CHBr with CH3 below) treated with 1. NaNH2 and 2. red hot iron tube at 873 K to give A, the major product", level=215),
    "What is 'A'?"),
  opts(img(9, 4, (200, 625, 390, 745), "1,3,5-trimethylbenzene: a benzene ring with methyl groups at alternate positions", level=215),
       img(9, 4, (484, 660, 620, 745), "CH=CH-NH2 with a CH3 group attached below the first carbon", level=215),
       img(9, 4, (700, 650, 770, 715), "benzene", level=215),
       r"\(\mathrm{CH_3CH_2CH_2NH_2}\)"),
  ["A"],
  p(img(9, 4, (170, 795, 830, 895), "CH3-CH=CH-Br with NaNH2 heated gives propyne CH3-C triple bond CH, which on heating in a red hot Fe tube gives mesitylene, 1,3,5-trimethylbenzene", level=215)))

q(10, "Polymers",
  p("The structure of Neoprene is:"),
  opts(img(10, 4, (208, 960, 505, 1060), "polymer repeat unit: -CH2CH=CH-CH2-CH2-CH(CN)- with brackets and subscript n (nitrile rubber)", level=215),
       img(10, 4, (640, 960, 785, 1060), "polymer repeat unit: -CH2-CH(CN)- with brackets and subscript n (polyacrylonitrile)", level=215),
       img(10, 4, (208, 1085, 410, 1185), "polymer repeat unit: -CH2-C(Cl)=CH-CH2- with brackets and subscript n (polychloroprene)", level=215),
       img(10, 4, (640, 1065, 890, 1250), "melamine-formaldehyde polymer: a triazine ring with NH groups and -NHCH2- linkages, bracketed with subscript n", level=215)),
  ["C"],
  p(r"Neoprene is polymer of Chloroprene \(\mathrm{(CH_2{=}C(Cl){-}CH{=}CH_2)}\)."))

at(5)

q(11, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"A (\(\mathrm{C_4H_8Cl_2}\)) on hydrolysis at 373 K gives B (\(\mathrm{C_4H_8O}\)).",
    "B reacts with Hydroxyl amine but does not give Tollen's test. Identify A and B."),
  opts("1,1-Dichlorobutane and 2-Butanone", "2,2-Dichlorobutane and Butanal", "1,1-Dichlorobutane and Butanal", "2,2-Dichlorobutane and Butan-2-one"),
  ["D"],
  p(img(11, 5, (170, 335, 750, 505), "2,2-dichlorobutane (A) with H3O+ gives the gem-diol, which loses H2O to give butan-2-one (B), a ketone that gives a negative Tollen's test", level=215)))

q(12, "Structure of Atom",
  p("The orbital having two radial as well as two angular nodes is:"),
  opts("4d", "4f", "3p", "5d"),
  ["D"],
  p(r"Angular node \(= \ell = 2\)",
    r"Radial node \(= (n - \ell - 1) = 2\)",
    r"\(n - 2 - 1 = 2\)",
    r"\(n = 5\)",
    "So orbital is 5d."))

q(13, "Alcohols, Phenols and Ethers",
  p("Identify the major products A and B respectively in the following reaction of phenol:",
    img(13, 5, (170, 885, 580, 1010), "phenol: with Br2 in CS2 at 273 K it gives A; with (i) CHCl3, NaOH and (ii) H3O+ it gives B", level=215)),
  opts(img(13, 5, (205, 1015, 450, 1170), "A is 2-bromophenol (Br next to OH) and B is 4-hydroxybenzaldehyde (CHO para to OH)", level=215),
       img(13, 5, (630, 1015, 850, 1170), "A is 4-bromobenzaldehyde (CHO at the top, Br at the bottom) and B is 4-hydroxybenzaldehyde", level=215),
       img(13, 5, (205, 1190, 450, 1340), "A is 4-bromophenol (OH at the top, Br at the bottom) and B is salicylaldehyde (2-hydroxybenzaldehyde)", level=215),
       img(13, 5, (632, 1190, 950, 1320), "A is 2-bromophenol (OH at the top, Br next to it) and B is salicylaldehyde (2-hydroxybenzaldehyde)", level=215)),
  ["C"],
  p(img(13, 6, (95, 135, 880, 545), "phenol with Br2 in CS2 gives 4-bromophenol (major) and 2-bromophenol; phenol with CHCl3 and NaOH, then H2O, gives salicylaldehyde (major, due to hydrogen bonding) and 4-hydroxybenzaldehyde (minor), the Reimer-Tiemann reaction", level=215)))

at(6)

q(14, "The s-Block Elements",
  p("Find A, B and C in the following reactions:",
    r"\(\mathrm{NH_3 + \mathbf{A} + CO_2 \to (NH_4)_2CO_3}\)",
    r"\(\mathrm{(NH_4)_2CO_3 + H_2O + \mathbf{B} \to NH_4HCO_3}\)",
    r"\(\mathrm{NH_4HCO_3 + NaCl \to NH_4Cl + \mathbf{C}}\)"),
  opts(r"A \(-\) \(\mathrm{O_2}\); B \(-\) \(\mathrm{CO_2}\); C \(-\) \(\mathrm{Na_2CO_3}\)", r"A \(-\) \(\mathrm{H_2O}\); B \(-\) \(\mathrm{CO_2}\); C \(-\) \(\mathrm{NaHCO_3}\)",
       r"A \(-\) \(\mathrm{H_2O}\); B \(-\) \(\mathrm{O_2}\); C \(-\) \(\mathrm{NaHCO_3}\)", r"A \(-\) \(\mathrm{H_2O}\); B \(-\) \(\mathrm{O_2}\); C \(-\) \(\mathrm{Na_2CO_3}\)"),
  ["B"],
  p(r"\(\mathrm{2NH_3 + CO_2 + H_2O \longrightarrow (NH_4)_2CO_3}\)",
    r"\(\mathrm{(NH_4)_2CO_3 + H_2O + CO_2 \to 2NH_4HCO_3}\)",
    r"\(\mathrm{NH_4HCO_3 + NaCl \to NH_4Cl + NaHCO_3}\)"))

q(15, "Amines",
  p("An amine on reaction with benzenesulphonyl chloride produces a compound insoluble in alkaline solution. This amine can be prepared by ammonolysis of ethyl chloride. The correct structure of amines is :"),
  opts(r"\(\mathrm{CH_3CH_2CH_2NHCH_3}\)", r"\(\mathrm{CH_3CH_2CH_2{-}NH{-}CH_2CH_3}\)", r"\(\mathrm{CH_3CH_2NH_2}\)",
       img(15, 6, (630, 1095, 870, 1180), "a benzene ring attached to NH-CH2CH2CH3 (N-propylaniline)", level=215)),
  ["B"],
  p(r"2° Amine with Hinsberg's reagent \(\mathrm{PhSO_2Cl}\) gives benzenesulphonamide (insoluble in base).",
    "Amine which is formed by ammonolysis of ethyl chloride should contain atleast one ethyl group."))

at(7)

q(16, "Alcohols, Phenols and Ethers",
  p("Given below are two statements:",
    "<strong>Statement-I :</strong> o-Nitrophenol is steam volatile due to intramolecular hydrogen bonding.",
    "<strong>Statement-II :</strong> o-Nitrophenol has high melting point due to hydrogen bonding."),
  opts("Both Statement I and Statement II are true", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["C"],
  p("Ortho nitro phenol is steam volatile due to intramolecular H-bonding while p-nitro phenol is less volatile due to intermolecular H-bonding.",
    "p-nitro phenol has high melting point due to more symmetric in nature."))

q(17, "Chemical Bonding and Molecular Structure",
  p(r"Given below are two statements: one labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A :</strong> Dipole-dipole interactions are the only non-covalent interactions, resulting in hydrogen bond formation.",
    "<strong>Reason R:</strong> Fluorine is the most electronegative element and hydrogen bonds in HF are symmetrical.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("<strong>A</strong> is true but <strong>R</strong> is false", "<strong>A</strong> is false but <strong>R</strong> is true",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>"),
  ["B"],
  p("Hydrogen bond is attractive force which binds H atom of one molecule with electronegative atom [F, O, N] of another molecule. It is electro-static attraction between the pole of H atom and lone pair of electron on other electro negative atom."))

q(18, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is a FALSE statement?"),
  opts("Kjeldhal's method is used for estimation of nitrogen in organic compound.",
       "Carius tube is used in the estimation of sulphur in an organic compound.",
       r"Phosphoric acid produced on oxidation of phosphorus present in organic compound is precipitated as \(\mathrm{Mg_2P_2O_7}\) by adding magnesia mixture.",
       "Carius method is used for the estimation of nitrogen in organic compound."),
  ["D"],
  p("Carius method is used for estimation of S &amp; halogens.", "Kjeldhal's and Dumas method is used for nitrogen estimation."))

at(8)

q(19, "Classification of Elements and Periodicity in Properties",
  p("Match List-I with List-II.",
    r"<strong>List-I (Electronic configuration)</strong>", r"(a) \(1s^2 2s^2\)", r"(b) \(1s^2 2s^2 2p^4\)", r"(c) \(1s^2 2s^2 2p^3\)", r"(d) \(1s^2 2s^2 2p^1\)",
    r"<strong>List-II (\(\Delta_i H\) in kJ \(\mathrm{mol^{-1}}\))</strong>", "(i) 801", "(ii) 899", "(iii) 1314", "(iv) 1402",
    "Choose the most appropriate answer from the options given below:"),
  opts(r"a \(\to\) (i), (b) \(\to\) (iv), (c) \(\to\) (iii), d \(\to\) (ii)", r"a \(\to\) (ii), (b) \(\to\) (iii), (c) \(\to\) (iv), d \(\to\) (i)",
       r"a \(\to\) (iv), (b) \(\to\) (i), (c) \(\to\) (ii), d \(\to\) (iii)", r"a \(\to\) (i), (b) \(\to\) (iii), (c) \(\to\) (iv), d \(\to\) (ii)"),
  ["B"],
  p("Order of IE is B &lt; Be &lt; O &lt; N"))

q(20, "The p-Block Elements",
  p("Compound A used as a strong oxidizing agent is amphoteric in nature. It is the part of lead storage batteries. Compound A is :"),
  opts(r"\(\mathrm{Pb_3O_4}\)", r"\(\mathrm{PbSO_4}\)", "PbO", r"\(\mathrm{PbO_2}\)"),
  ["D"],
  p(r"\(\mathrm{\overset{+4}{Pb}O_2}\) \(\Rightarrow\) Amphoteric and oxidising agent.", r"\(\Rightarrow\) Used in lead storage battery."))

q(21, "Some Basic Concepts of Chemistry",
  p(r"The number of significant figures in \(50000.020 \times 10^{-3}\) is ................."),
  [],
  {"value": 8, "tolerance": 0},
  p("From NCERT [Some basic concept of chemistry]"))

q(22, "Electrochemistry",
  p(r"Consider the following reaction",
    r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}\), \(E^\circ = 1.51\) V.",
    r"The quantity of electricity required in Faraday to reduce five moles of \(\mathrm{MnO_4^-}\) is ................."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}\)",
    r"5 mole of \(\mathrm{MnO_4^-}\) needs 25 mole of electrons, that is 25 F."))

q(23, "The d- and f-Block Elements",
  p("Dichromate ion is treated with base, the oxidation number of Cr in the product formed is ................."),
  [],
  {"value": 6, "tolerance": 0},
  p("In basic medium dichromate ion convert to chromate ion",
    r"\(\mathrm{Cr_2O_7^{2-} \xrightarrow{OH^-} CrO_4^{2-}}\)"))

at(9)

q(24, "Chemical Kinetics",
  p(r"An exothermic reaction X \(\to\) Y has an activation 30 kJ \(\mathrm{mole^{-1}}\). If energy change \(\Delta E\) during the reaction is \(-20\) kJ, then activation energy for the reverse reaction in kJ is ................. (Integer answer)"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(\Delta H_{\text{reaction}} = (E_{af}) - (E_{ab})\)", r"\(-20 = 30 - (E_{ab})\)", r"\((E_{ab}) = 50\) kJ/mole."))

q(25, "States of Matter",
  p(r"A certain gas obeys \(P(V_m - b) = RT\). The value of \(\left(\frac{\partial Z}{\partial P}\right)_T\) is \(\frac{xb}{RT}\). Then value of x is ................. (Integer answer) (Z : compressibility factor)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(P(V_m - b) = RT\)", r"\(PV_m - Pb = RT\)", r"\(\left(\frac{PV_m}{RT}\right) - \frac{Pb}{RT} = 1\)",
    r"\(Z - \frac{Pb}{RT} = 1\)", r"so \(Z = 1 + \frac{Pb}{RT}\)", r"\(\left(\frac{\partial Z}{\partial P}\right)_T = \frac{b}{RT}\)", "So x = 1"))

q(26, "Solutions",
  p(r"224 ml \(\mathrm{SO_{2(g)}}\) at 298 K and 1 atm is passed through 100 mL of 0.1 M NaOH solution. the non-volatile soluble produced is dissolve in 36 g of water. Then lowering of vapour pressure of solution (assuming the solution is dilute) (\(P^\circ_{\mathrm{H_2O}} = 24\) mm of Hg) is \(x \times 10^{-2}\) mm of Hg, the value of x is ................. (integer answer)"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\mathrm{NaOH + SO_2 \longrightarrow NaHSO_3 + H_2O}\)",
    r"NaOH: \(10^{-2}\) mol = 10 mmole; \(\mathrm{SO_2}\): \(\frac{224 \times 1}{0.0821 \times 298} = 9.15\) mmol",
    r"L.R. = NaOH", r"mmol of \(\mathrm{Na_2SO_3}\) = 5 mmol (i = 3)",
    r"acc. to R.L. \(= P^\circ \times X_{\text{solvent}} = 24 \times \frac{2}{2 \times 15 \times 10^{-3}} = 23.82\) mm of Hg",
    r"\(= 2382 \times 10^{-2}\) mm of Hg",
    "Note : Reso answer is 2382 but NTA answer is 12."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 2382)",
  note="Check NTA's final answer key for 26 Feb 2021 Shift 1 Chemistry. The printed key is 12 (NTA) and Resonance's own 2382 is not a lowering at all (it is the vapour pressure of the solution). The answer depends on which salt is assumed: 9.15 mmol SO2 with 10 mmol NaOH gives, at full dissociation, 10 mmol Na+ plus 9.15 mmol sulphite/bisulphite = 19.15 mmol particles, so the lowering is 24 x 19.15/2000 = 0.23 mm (x = 23); taking 5 mmol Na2SO3 with i = 3 (Resonance's step) gives x = 18. No reading found gives 12; if NTA's final key is not confirmed, consider the question a bonus.")

at(10)

q(27, "Surface Chemistry",
  p(r"3.12 g of oxygen is adsorbed on 1.2 g of platinum metal. The volume of oxygen adsorbed per gram of the adsorbent at 1 atm and 300 K in L is ........",
    r"[R = 0.0821 L atm \(\mathrm{K^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(PV = nRT\)", r"\(1 \times V = \left[\frac{3.12}{32}\right] \times 0.0821 \times 300\)", r"\(V = 2.4\) lit.",
    r"Volume of \(\mathrm{O_2}\) adsorbed by per gram of adsorbent \(= \frac{2.4}{1.2} = 2\)"))

q(28, "Equilibrium",
  p(r"A homogeneous ideal gaseous reaction \(\mathrm{AB_{2(g)} \rightleftharpoons A_{(g)} + 2B_{(g)}}\) is carried out in a 25 litre flask at \(27^\circ\)C. The initial amount of \(\mathrm{AB_2}\) was 1 mole and the equilibrium pressure was 1.9 atm. the value of \(K_p\) is \(x \times 10^{-2}\). The value of x is ........ . (Integer answer)",
    r"[R = 0.08206 \(\mathrm{dm^3\,atm\,K^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 73, "tolerance": 0},
  p(r"\(\mathrm{AB_{2(g)} \rightleftharpoons A_{(g)} + 2B_{(g)}}\)",
    r"Initially: 1, 0, 0; at equilibrium: \((1-\alpha)\), \(\alpha\), \(2\alpha\)",
    r"\((n_{\text{total}})_{\text{at equilibrium}} = (1 + 2\alpha)\)",
    r"\(PV = n_{\text{total}}RT\)", r"\(1.9 \times 25 = n_{\text{total}} \times 0.082 \times 300\)",
    r"\(n_{\text{total}} = 1.93\)", r"\(n_{\text{total}} = (1 + 2\alpha) = 1.93\)", r"\(\alpha = 0.465\)",
    r"\(K_p = \frac{(p_A)(p_B)^2}{(p_{AB_2})} = \frac{\left[\frac{0.465}{1.93} \times 1.9\right]\left[\frac{0.93}{1.93} \times 1.9\right]^2}{\left[\frac{0.535}{1.93} \times 1.9\right]} = 0.727 \approx 72.7 \times 10^{-2}\)",
    r"so \(x = 72.7 \approx 73\)",
    "Note : Reso answer is 73 but NTA answer is 74."),
  key="Verified on review (NTA key: 74, Resonance: 73)",
  note="NTA gives 74, Resonance 73. With R = 0.08206, n_total = 1.9 x 25/(0.08206 x 300) = 1.9295, alpha = 0.4648 and Kp = 4 alpha^3/(1 - alpha) x (RT/V)^2 = 0.727, so x = 72.7, which rounds to 73.")

at(11)

q(29, "Coordination Compounds",
  p(r"Number of bridging CO ligands in \(\mathrm{[Mn_2(CO)_{10}]}\) is ........."),
  [],
  {"value": 0, "tolerance": 0},
  p(img(29, 11, (170, 235, 490, 410), "structure of [Mn2(CO)10]: two Mn atoms joined by a Mn-Mn bond, each bonded to five terminal CO ligands (one axial CO above or below, four equatorial)", level=215),
    "So there is no bridging CO ligand."))

q(30, "Thermodynamics",
  p(r"For a chemical reaction \(\mathrm{A + B \rightleftharpoons C + D}\) (\(\Delta H^\ominus = 80\) kJ \(\mathrm{mol^{-1}}\)) the entropy change \(\Delta_r S^\ominus\) depends on the temperature T (in K) as \(\Delta_r S^\ominus = 2T\) (J \(\mathrm{K^{-1}\,mol^{-1}}\)).",
    "Minimum temperature at which it will become spontaneous is ............. K. (Integer)"),
  [],
  {"value": 200, "tolerance": 0},
  p("For a reaction to be spontaneous", r"\(\Delta G = (\Delta H - T\Delta S) \lt 0\)", r"As \(\Delta H = +\text{ve}\) and \(\Delta S = +\text{ve}\)",
    "So reaction will be spontaneous above equilibrium temperature.", r"At equilibrium \(\Delta H - T\Delta S = 0\)",
    r"\(80 - \frac{T[2T]}{1000} = 0\)", r"\(80 = \frac{2T^2}{1000}\)", r"\(T^2 = 40 \times 10^3\)", r"\(T = 200\) K"))

paper.save()
