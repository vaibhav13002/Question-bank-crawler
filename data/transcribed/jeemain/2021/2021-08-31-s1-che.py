"""31 Aug 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF.

The paper prints Section A as 1-20 and Section B as 1-10; Section B is numbered 21-30 here so no two questions share a number.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-31-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Aldehydes, Ketones and Carboxylic Acids",
  p("The structure of product C, formed by the following sequence of reactions is:",
    img(1, 2, (240, 265, 745, 315), "CH3COOH with SOCl2 gives A; A with benzene and AlCl3 gives B; B with KCN and hydroxide gives C", level=215)),
  opts(img(1, 2, (170, 310, 385, 420), "option 1: a benzene ring carrying a carbon that bears CN, OH and CH3", level=215),
       img(1, 2, (392, 310, 600, 420), "option 2: a benzene ring carrying a carbon that bears H, COOH and CH3", level=215),
       img(1, 2, (600, 330, 830, 420), "option 3: a benzene ring carrying a CH2-CH2CN chain", level=215),
       img(1, 2, (835, 310, 1010, 420), "option 4: a benzene ring with an acetyl group (C=O, CH3) and a CN group on adjacent carbons", level=215)),
  ["A"],
  p(img(1, 2, (170, 440, 1060, 560), "CH3COOH with SOCl2 gives CH3COCl; with C6H6 and AlCl3 this gives acetophenone; with KCN and OH- it gives the cyanohydrin, a benzene ring on a carbon bearing CN, OH and CH3", level=215)))

q(2, "The d- and f-Block Elements",
  p("Which one of the following lanthanides exhibits +2 oxidation state with diamagnetic nature? (Given Z for Nd = 60, Yb = 70, La = 57, Ce = 58)"),
  opts("Yb", "La", "Nd", "Ce"),
  ["A"],
  p(r"\(\mathrm{La^{2+}}\) (Z = 57) = \(\mathrm{5d^1}\)", r"\(\mathrm{Ce^{2+}}\) (Z = 58) = \(\mathrm{4f^2}\)",
    r"\(\mathrm{Nd^{2+}}\) (Z = 60) = \(\mathrm{4f^4}\)", r"\(\mathrm{Yb^{2+}}\) (Z = 70) = \(\mathrm{4f^{14}}\)",
    r"\(\mathrm{Yb^{2+}}\) contain no unpaired electron. So it is diamagnetic and colourless."))

q(3, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A):</strong> Aluminium is extracted from bauxite by the electrolysis of molten mixture of \(\mathrm{Al_2O_3}\) with cryolite.",
    "<strong>Reason (R):</strong> The oxidation state of Al in cryolite is +3.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("(A) is false but (R) is true.", "(A) is true but (R) is false.",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct and (R) is not the correct explanation of (A)."),
  ["D"],
  p(r"In electrolytic reduction of \(\mathrm{Al_2O_3}\) we use cryolite to increase conductivity and decrease melting point. Cryolite is \(\mathrm{Na_3AlF_6}\), oxidation number of Al is +3."))

at(3)

q(4, "Hydrogen",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> The process of producing syn-gas is called gasification of coal.",
    r"<strong>Statement II:</strong> The composition of syn-gas is \(\mathrm{CO + CO_2 + H_2}\) (1 : 1 : 1)",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are true.",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false.",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false."),
  ["D"],
  p(r"\(\Rightarrow\) Mixture of CO and \(\mathrm{H_2}\) is called water gas or syn gas",
    r"\(\Rightarrow\) Syn gas is produced by coal gasification \(\mathrm{C(s) + H_2O(g) \xrightarrow{1270\ K} CO(g) + H_2(g)}\)"))

q(5, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major products A and B in the following set of reactions are:",
    img(5, 3, (170, 580, 640, 658), "a tertiary carbon bearing OH and CN on a skeleton; with LiAlH4 then H3O+ it gives A, and with H3O+ and H2SO4 it gives B", level=215)),
  opts(img(5, 3, (170, 665, 590, 737), "option 1: A is the compound with OH and CH2-NH2 on the same carbon; B is the alkene with COOH (CH2=C(CH3)-COOH type skeleton)", level=215),
       img(5, 3, (600, 665, 1010, 737), "option 2: A is the compound with OH and CH2-NH2; B is the compound with OH and CHO", level=215),
       img(5, 3, (170, 738, 590, 814), "option 3: A is the diol with OH and CH2-OH; B is the compound with OH and CHO", level=215),
       img(5, 3, (600, 738, 1010, 814), "option 4: A is the compound with OH and CHO; B is the compound with OH and CO2H", level=215)),
  ["A"],
  p(img(5, 3, (170, 825, 950, 975), "the cyanohydrin with LiAlH4 and H3O+ gives the amino alcohol (CN reduced to CH2NH2); with H2SO4 and H3O+ the CN is hydrolysed to COOH and the alcohol is eliminated to give the alkene acid", level=215),
    r"\(\mathrm{LiAlH_4}\) reduces \(\mathrm{-CN}\) to \(\mathrm{-CH_2-NH_2}\). \(\mathrm{H_2SO_4/H_3O^{\oplus}}\) hydrolyses \(\mathrm{-CN}\) to \(\mathrm{-COOH}\).",
    r"Alcohol undergoes elimination reaction in presence of \(\mathrm{H_2SO_4/H_3O^+}\)."))

q(6, "States of Matter",
  p("Which one of the following is the correct PV vs P plot at constant temperature for an ideal gas? (P and V stand for pressure and volume of the gas respectively)"),
  opts(img(6, 3, (205, 1120, 395, 1262), "option 1: PV on the vertical axis against P; a curve falling steeply and flattening, like a hyperbola", level=215),
       img(6, 3, (420, 1120, 610, 1262), "option 2: PV against P; a straight line rising from the origin", level=215),
       img(6, 3, (640, 1120, 830, 1262), "option 3: PV against P; a horizontal straight line", level=215),
       img(6, 3, (868, 1120, 1050, 1262), "option 4: PV against P; a straight line falling from the top left", level=215)),
  ["C"],
  p("From ideal gas equation", r"\(PV = nRT\) [at constant temperature for fixed amount of ideal gas]", r"\(PV = \text{constant}\)",
    r"So, as \(P\uparrow\ \Rightarrow\) PV remains constant."))

at(4)

q(7, "Haloalkanes and Haloarenes",
  p("The correct order of reactivity of the given chlorides with acetate in acetic acids is:"),
  opts(img(7, 4, (170, 175, 790, 318), "option 1: four chlorocyclohexene derivatives ordered with > signs: 6-methyl-cyclohex-ene with Cl on the adjacent carbon, then a methyl-substituted cyclohexene with Cl at the allylic carbon bearing a methyl at the opposite carbon, then cyclohexenylmethyl chloride, then a 3-chloro-5-methylcyclohexene", level=215),
       img(7, 4, (170, 322, 780, 465), "option 2: the same four chlorides ordered: cyclohexenylmethyl chloride > the methyl and Cl adjacent compound > the Cl and opposite methyl compound > the 3-chloro-5-methyl compound", level=215),
       img(7, 4, (170, 466, 780, 612), "option 3: the same four chlorides ordered: the Cl and opposite methyl compound > the methyl and Cl adjacent compound > the 3-chloro-5-methyl compound > cyclohexenylmethyl chloride", level=215),
       img(7, 4, (170, 610, 790, 755), "option 4: the same four chlorides ordered: the Cl and opposite methyl compound > cyclohexenylmethyl chloride > the 3-chloro-5-methyl compound > the methyl and Cl adjacent compound", level=215)),
  ["C"],
  p(r"The given compounds in acetate in acetic acid solution react through \(\mathrm{S_N1}\) mechanism.",
    r"The stability of carbocation is directly proportional to reactivity via \(\mathrm{S_N1}\) mechanism."))

q(8, "Hydrocarbons",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> Treatment of bromine water with propene yields 1-bromopropan-2-ol.",
    "<strong>Reason (R):</strong> Attack of water on bromonium ion follows Markovnikov rule and results in 1-bromopropan-2-ol.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("(A) is false but (R) is true.", "Both (A) and (R) are true and (R) is the correct explanation of (A).",
       "(A) is true but (R) is false.", "Both (A) and (R) are true and (R) is not the correct explanation of (A)."),
  ["B"],
  p(r"\(\mathrm{CH_3{-}CH{=}CH_2 \xrightarrow[H_2O]{Br_2} CH_3{-}CH(OH){-}CH_2Br}\) (1-bromopropan-2-ol)",
    "<strong>Markovnikov's rule of addition:</strong> In an electrophilic addition reaction to alkenes and alkynes the electrophile attacks in such a way that a more stable carbocation intermediate is formed on which nucleophile attacks in the next step."))

at(5)

q(9, "Coordination Compounds",
  p("The denticity of an organic ligand, biuret is:"),
  opts("6", "2", "3", "4"),
  ["B"],
  p(img(9, 5, (350, 390, 640, 490), "structure of biuret: H2N-C(=O)-NH-C(=O)-NH2, with lone pairs on the two terminal NH2 nitrogens", level=215),
    "In biuret the donor atoms are 2 nitrogen atoms, so it is a bidentate ligand."))

q(10, "The d- and f-Block Elements",
  p("In the structure of the dichromate ion, there is a:"),
  opts("non-linear unsymmetrical Cr-O-Cr bond.", "non-linear symmetrical Cr-O-Cr bond.",
       "linear unsymmetrical Cr-O-Cr bond.", "linear symmetrical Cr-O-Cr bond."),
  ["B"],
  p(img(10, 5, (170, 780, 680, 925), "dichromate ion: two CrO3 units (each Cr with two double-bonded O and one O-) joined through a bridging O, with a bent Cr-O-Cr angle of about 126 degrees; a ball-and-stick drawing labelled dichromate ion shows the bent bridge", level=215),
    "Non-linear, symmetrical Cr-O-Cr bond."))

q(11, "The s-Block Elements",
  p("The major component/ingredient of Portland Cement is:"),
  opts("tricalcium aluminate", "tricalcium silicate", "dicalcium silicate", "dicalcium aluminate"),
  ["B"],
  p("Portland cement contains (i) dicalcium silicate = 26%, (ii) tricalcium silicate = 51%, (iii) tricalcium aluminate = 11%"))

q(12, "Polymers",
  p("Monomer of Novolac is:"),
  opts("phenol and melamine.", "3-Hydroxybutanoic acid.", "1,3-Butadiene and styrene.", "o-Hydroxymethylphenol."),
  ["D"],
  p(r"Novolac: <strong>It is linear polymer of</strong> o-hydroxymethylphenol.",
    img(12, 6, (170, 150, 1010, 375), "phenol with formaldehyde and H+ or OH- gives o-hydroxymethylphenol, 2,4-bis(hydroxymethyl)phenol and 2,4,6-tris(hydroxymethyl)phenol; n o-hydroxymethylphenol with H+ gives novolac, a chain of phenol rings joined ortho and para through CH2 links", level=215)))

at(6)

q(13, "Environmental Chemistry",
  p("BOD values (in ppm) for clean water (A) and polluted water (B) are expected respectively"),
  opts("A > 50, B < 27", "A < 5, B > 17", "A > 25, B < 17", "A > 15, B > 47"),
  ["B"],
  p("Clean water would have BOD value of less than 5 ppm whereas highly polluted water could have a BOD value of 17 ppm or more."))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Choose the correct name for compound given below",
    img(14, 6, (165, 575, 520, 660), "skeletal structure: a methyl group on the left joined by a triple bond to a CH, then a CH=C double bond to a carbon that bears a CH3 and a Br", level=215)),
  opts("(2E)-2-Bromo-hex-4-yn-2-ene", "(2E)-2-Bromo-hex-2-en-4-yne", "(4E)-5-Bromo-hex-2-en-4-yne", "(4E)-5-Bromo-hex-4-en-2-yne"),
  ["B"],
  p(img(14, 6, (170, 915, 400, 1000), "the chain numbered 1 to 6 from the CH3 on the C-Br carbon: C1 methyl, C2 carbon bearing Br, C3=C2 double bond, C4 and C5 triple bond, C6 methyl", level=215),
    "(2E)-2-Bromo-hex-2-en-4-yne"))

q(15, "Surface Chemistry",
  p(r"Select the graph that correctly describes the adsorption isotherms at two temperatures \(T_1\) and \(T_2\) (\(T_1 \gt T_2\)) for a gas: (x - mass of the gas adsorbed, m - mass of adsorbent, P - pressure)"),
  opts(img(15, 6, (205, 1125, 392, 1262), "option 1: x/m against P; two rising curves that level off, T2 above and T1 below", level=215),
       img(15, 6, (420, 1125, 612, 1262), "option 2: x/m against P; two rising curves that level off, T1 above and T2 below", level=215),
       img(15, 6, (645, 1125, 835, 1262), "option 3: x/m against P; two straight lines from the origin, T1 steeper and T2 flatter", level=215),
       img(15, 6, (868, 1125, 1065, 1262), "option 4: x/m against P; two straight lines from the origin, T2 steeper and T1 flatter", level=215)),
  ["A"],
  p(r"On increase in temperature \(\left(\frac{x}{m}\right)\) decreases."))

at(7)

q(16, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> A simple distillation can be used to separate a mixture of propanol and propanone.",
    r"<strong>Reason (R):</strong> Two liquids with a difference of more than \(20^\circ\mathrm{C}\) in their boiling points can be separated by simple distillations.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("(A) is false but (R) is true.", "Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct and (R) is not the correct explanation of (A).", "(A) is true but (R) is false."),
  ["B"],
  None)

q(17, "Biomolecules",
  p(r"Which one of the following compounds contains \(\beta\)-C\(_1\)-C\(_4\) glycosidic linkage?"),
  opts("Maltose", "Sucrose", "Lactose", "Amylose"),
  ["C"],
  p(r"Structure of lactose (\(\mathrm{C_{12}H_{22}O_{11}}\))",
    img(17, 7, (170, 865, 600, 1050), "structure of lactose: a galactose ring (CH2OH at C6) joined through an O bridge from its C1 to C4 of a glucose ring whose C1 carries a free OH", level=215),
    r"The linkage is between C-1 of \(\beta\)-galactose and C-4 of \(\beta\)-glucose."))

q(18, "Alcohols, Phenols and Ethers",
  p("The major product formed in the following reactions is:",
    img(18, 7, (170, 1125, 670, 1240), "a carbon bearing CH3 (left), CH2-CH3 (right), CH3 (below) and an O drawn above it, treated with a few drops of conc. H2SO4 to give the major product", level=215)),
  opts(img(18, 8, (170, 125, 420, 245), "option 1: (CH3)3C-CH=CH2, 3,3-dimethylbut-1-ene", level=215),
       img(18, 8, (600, 140, 900, 240), "option 2: (CH3)2C=CH-CH2CH3, 2-methylpent-2-ene type skeleton drawn as CH3-C(CH3)=CH-CH2CH3", level=215),
       img(18, 8, (170, 255, 420, 365), "option 3: tetramethylethylene, (CH3)2C=C(CH3)2, 2,3-dimethylbut-2-ene", level=215),
       img(18, 8, (600, 265, 900, 375), "option 4: (CH3)2C=CH-CH3, 2-methylbut-2-ene", level=215)),
  ["C"],
  p(img(18, 8, (170, 400, 880, 690), "mechanism: 3,3-dimethylbutan-2-ol is protonated at OH by H+, loses water to give a secondary carbocation, a methyl shift gives the tertiary carbocation, and loss of H+ gives 2,3-dimethylbut-2-ene", level=215)),
  status="NEEDS_REVIEW",
  key="Printed key: option 3 (follows the solution's starting alcohol)",
  note="Please check the reactant against the original NTA paper. The question figure (English and Hindi) shows CH3-C(O)(CH3)-CH2-CH3, i.e. 2-methylbutan-2-ol with OH printed as O, which on dehydration gives 2-methylbut-2-ene, option 4; the printed solution instead starts from 3,3-dimethylbutan-2-ol, which after a methyl shift gives 2,3-dimethylbut-2-ene, option 3 (the key). If the original reactant is 3,3-dimethylbutan-2-ol, redraw the question figure and keep option 3; if it is 2-methylbutan-2-ol, change the answer to option 4 and the solution.")

at(8)

q(19, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> Metallic character decreases and non-metallic character increases on moving from left to right in a period.",
    "<strong>Reason (R):</strong> It is due to increase in ionisation enthalpy and decrease in electron gain enthalpy, when one moves from left to right in a period.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A).", "(A) is false but (R) is true.",
       "(A) is true but (R) is false.", "Both (A) and (R) are correct and (R) is not the correct explanation of (A)."),
  ["C"],
  p(r"On moving L \(\to\) R \(\Rightarrow\) metallic character \(\downarrow\), non-metallic character \(\uparrow\).", "It is due to increase in both IE and EA."))

at(9)

q(20, "Solutions",
  p("Which one of the following 0.10 M aqueous solutions will exhibit the largest freezing point depression?"),
  opts("hydrazine", "glucose", r"\(\mathrm{KHSO_4}\)", "glycine"),
  ["C"],
  p(r"\(\Delta T_f = i\,k_f\,m\)", r"As m is same for all electrolyte so \(\Delta T_f \propto i\,m\)",
    "Greater the value of i greater is depression in freezing point",
    r"For \(\mathrm{KHSO_4}\) i = 3", "And for glucose, ethylene glycol and glycerol i = 1"))

q(21, "The d- and f-Block Elements",
  p(r"The number of hydrogen bonded water molecule(s) associated with stoichiometry \(\mathrm{CuSO_4{\cdot}5H_2O}\) is ____________"),
  [],
  {"value": 1, "tolerance": 0},
  p(img(21, 9, (180, 595, 650, 820), "structure of CuSO4.5H2O: Cu2+ bonded to four water molecules, a fifth water molecule linked by hydrogen bonds to two of the coordinated waters and to oxygens of the sulphate group; the hydrogen bonds are marked", level=215)),
  note="Section B of the paper restarts its numbering at 1; this is printed Section B question 1.")

q(22, "Chemical Kinetics",
  p("For a first order reaction, the ratio of the time for 75% completion of a reaction to the time for 50% completion is __________ (Integer answer)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(T = \frac{2.303}{k}\log\left(\frac{100}{100-x\%}\right)\)", r"\(T_{75\%} = \frac{2.303}{k}\log\left(\frac{100}{25}\right)\)",
    r"\(T_{50\%} = \frac{2.303}{k}\log\left(\frac{100}{50}\right)\)", r"\(\frac{T_{75\%}}{T_{50\%}} = \frac{\log 4}{\log 2} = 2\)"),
  note="Printed as Section B question 2.")

at(10)

q(23, "Thermodynamics",
  p(r"According to the following figure, the magnitude of the enthalpy change of the reaction \(\mathrm{A + B \to M + N}\) in \(\mathrm{kJ\ mol^{-1}}\) is equal to ________. (Integer answer)",
    img(23, 10, (170, 200, 560, 465), "energy against reaction coordinate: reactants A + B at a higher level, a barrier of height x above them, and products M + N at a lower level; y is the vertical gap from the A + B level down to M + N level (marked from the top of the dashed line) and z is the gap from the M + N level to a dashed line below it; x = 20 kJ/mol, y = 45 kJ/mol, z = 15 kJ/mol", level=215)),
  [],
  {"value": 45, "tolerance": 0},
  p(r"Here \(\Delta H_{rxn} = y = 45\ \mathrm{kJ/mol}\)"),
  note="Printed as Section B question 3.")

q(24, "The p-Block Elements",
  p("The number of halogen/(s) forming halic (V) acid is ____________"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Except F all other halogens form \(\mathrm{XO_3^-}\) ion like \(\mathrm{ClO_3^-}\), \(\mathrm{BrO_3^-}\), \(\mathrm{IO_3^-}\)"),
  note="Printed as Section B question 4.")

q(25, "Amines",
  p("The total number of reagents from those given below, that can convert nitrobenzene into aniline is _______. (integer answer)",
    r"I. Sn \(-\) HCl", r"II. Sn \(-\) \(\mathrm{NH_4OH}\)", r"III. Fe \(-\) HCl", r"IV. Zn \(-\) HCl", r"V. \(\mathrm{H_2}\) \(-\) Pd", r"VI. \(\mathrm{H_2}\) \(-\) Raney Nickel"),
  [],
  {"value": 5, "tolerance": 0},
  p("Nitrobenzene is converted into aniline by Sn + HCl, Fe + HCl, Zn + HCl, H2/Pd and H2/Raney Ni: 5 reagents. Sn - NH4OH (no acid) is not used for this reduction."),
  key="Verified on review (printed key: 5)",
  note="Printed as Section B question 5. The printed solution lists only four reagents, but Zn-HCl (IV) also reduces nitrobenzene to aniline, so the count is 5 (I, III, IV, V, VI), the printed key; Zn-HCl has been added to the solution.")

at(11)

q(26, "Some Basic Concepts of Chemistry",
  p(r"The molarity of the solution prepared by dissolving 6.3 g of oxalic acid (\(\mathrm{H_2C_2O_4{\cdot}2H_2O}\)) in 250 mL of water in \(\mathrm{mol\ L^{-1}}\) is \(x \times 10^{-2}\). The value of x is ________ (Nearest integer)",
    "[Atomic mass: H: 1.0, C: 12.0, O: 16.0]"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(M = \frac{W_{solute}\times 1000}{GMM_{solute}\times V_{ml}}\)", r"\(= \frac{6.3\times 1000}{126\times 250} = 0.2\ \mathrm{M}\)",
    r"\(= 20\times 10^{-2}\)", "So x = 20"),
  note="Printed as Section B question 6.")

q(27, "Practical Chemistry",
  p(r"Consider the sulphides HgS, PbS, CuS, \(\mathrm{Sb_2S_3}\), \(\mathrm{As_2S_3}\) and CdS. Number of these sulphides soluble in 50% \(\mathrm{HNO_3}\) is ________"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"CdS, PbS, \(\mathrm{As_2S_3}\) and CuS are soluble in 50% \(\mathrm{HNO_3}\) while HgS and \(\mathrm{Sb_2S_3}\) are insoluble in 50% \(\mathrm{HNO_3}\) but HgS soluble in aqua regia."),
  note="Printed as Section B question 7.")

q(28, "Equilibrium",
  p(r"\(\mathrm{A_3B_2}\) is a sparingly soluble salt of molar mass M (g \(\mathrm{mol^{-1}}\)) and solubility x g \(\mathrm{L^{-1}}\). The solubility product satisfies \(K_{sp} = a\left(\frac{x}{M}\right)^5\). The value of a is ________. (Integer answer)"),
  [],
  {"value": 108, "tolerance": 0},
  p(r"Solubility = \(\left(\frac{x}{M}\right)\) mole/lit",
    r"\(\mathrm{A_3B_2(s) \rightleftharpoons 3A^{2+}(aq) + 2B^{3-}(aq)}\)", r"with concentrations \(\frac{3x}{M}\) and \(2\left(\frac{x}{M}\right)\)",
    r"\(K_{sp} = \left(\frac{3x}{M}\right)^3\left(\frac{2x}{M}\right)^2 = (3)^3(2)^2\left(\frac{x}{M}\right)^5 = 27\times 4\left(\frac{x}{M}\right)^5 = 108\left(\frac{x}{M}\right)^5 = a\left(\frac{x}{M}\right)^5\)",
    "So a = 108"),
  note="Printed as Section B question 8.")

at(12)

q(29, "Electrochemistry",
  p("Consider the following cell reaction",
    r"\(\mathrm{Cd_{(s)} + Hg_2SO_{4(s)} + \frac{9}{5}H_2O_{(l)} \rightleftharpoons CdSO_4{\cdot}\frac{9}{5}H_2O_{(s)} + 2Hg_{(l)}}\)",
    r"The value of \(E^\circ_{cell}\) is 4.315 V at 25 \(^\circ\)C. If \(\Delta H^\circ = -825.2\ \mathrm{kJ\ mol^{-1}}\), the standard entropy change \(\Delta S^\circ\) in \(\mathrm{J\ K^{-1}}\) is ______. (Nearest integer)",
    r"[Given: Faraday constant = 96487 C \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"For given cell reaction n = 2 and \(\Delta G^\circ = -nFE^\circ_{cell}\), \(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"Then \(\Delta H^\circ - T\Delta S^\circ = -nFE^\circ_{cell}\)",
    r"\(\Delta H^\circ = 825.2\times 10^3\ \mathrm{J/mole}\), T = 298 K, \(E^\circ_{cell} = 4.315\ \mathrm{V}\), F = 96485 C",
    r"\(\Delta S^\circ = \frac{-(-nFE^\circ_{cell} - \Delta H)}{T}\)",
    r"\(\Delta S^\circ = \frac{-(-2\times 96487\times 4.315 - (-825.2\times 10^3))}{298} = \frac{832.682\times 10^3 - 825.2\times 10^3}{298} = \frac{7482}{298}\times 10^3\)",
    r"\(\Delta S^\circ = 25.1\ \mathrm{J/K}\)"),
  note="Printed as Section B question 9. The solution quotes F as 96485 once and 96487 elsewhere; the answer, 25, is unchanged.")

q(30, "Structure of Atom",
  p(r"Ge (Z = 32) in its ground state electronic configuration has x completely filled orbitals with \(m_l = 0\). The value of x is ____________"),
  [],
  {"value": 7, "tolerance": 0},
  p(img(30, 12, (170, 950, 1090, 1085), "orbital box diagram for Ge (Z = 32): 1s2, 2s2, 2p6, 3s2, 3p6, 3d10, 4s2 all fully filled with their l and m_l values shown, and 4p2 with one electron in each of the first two p orbitals", level=215),
    r"So in Ge (Z = 32) in its ground state electronic configuration has 7 completely filled orbitals with \(m_l = 0\)"),
  note="Printed as Section B question 10.")

paper.save()
