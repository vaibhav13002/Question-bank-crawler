"""27 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-27-s1-che")
q, img, at = paper.q, paper.img, paper.at

AR = ["Both (A) and (R) are true and (R) is the correct explanation of (A).",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A).",
      "(A) is true but (R) is false.",
      "(A) is false but (R) is true."]

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> At 10°C, the density of a 5 M solution of KCl [atomic masses of K &amp; Cl are 39 &amp; 35.5 g mol\(^{-1}\) respectively], is 'x' g ml\(^{-1}\). The solution is cooled to \(-21\)°C. The molality of the solution will remain unchanged.",
    "<strong>Reason (R) :</strong> The molality of a solution does not change with temperature as mass remains unaffected with temperature.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts(*AR),
  ["A"],
  p("Molality & mass are temperature independent so on changing temperature molality & mass remain unchanged."))

q(2, "Chemical Bonding and Molecular Structure",
  p("Based upon VSEPR theory, match the shape (geometry) of the molecules in <strong>List-I</strong> with the molecules in <strong>List - II</strong> and select the <strong>most appropriate</strong> option.",
    "<strong>List - I (Shape)</strong>", "(A) T-shaped", "(B) Trigonal planar", "(C) Square planar", "(D) See-saw",
    "<strong>List - II (Molecules)</strong>", r"(I) \(\mathrm{XeF_4}\)", r"(II) \(\mathrm{SF_4}\)", r"(III) \(\mathrm{ClF_3}\)", r"(IV) \(\mathrm{BF_3}\)"),
  opts("(A) - (I), (B) - (II), (C) - (III), (D) - (IV)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
       "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)", "(A) - (IV), (B) - (III), (C) - (I), (D) - (II)"),
  ["B"],
  p(r"(i) \(\mathrm{BF_3}\): (a) trigonal planar", r"(ii) \(\mathrm{SF_4}\): (b) see-saw", r"(iii) \(\mathrm{XeF_4}\): (c) square planar", r"(iv) \(\mathrm{ClF_3}\): (d) T-shape",
    img(2, 3, (105, 260, 1010, 450), "structures: BF3 trigonal planar; SF4 see-saw with a lone pair on S; XeF4 square planar with two lone pairs on Xe above and below; ClF3 T-shape with two lone pairs on Cl", level=215)))

at(3)

q(3, "Thermodynamics",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I</strong>", "(A) Spontaneous process", r"(B) Process with \(\Delta P = 0,\ \Delta T = 0\)", r"(C) \(\Delta H_{\text{reaction}}\)", "(D) Exothermic Process",
    "<strong>List - II</strong>", r"(I) \(\Delta H \lt 0\)", r"(II) \(\Delta G_{T,P} \lt 0\)", "(III) Isothermal and isobaric process",
    "(IV) [Bond energies of molecules in reactants] − [Bond energies of product molecules]",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (III), (B) - (II), (C) - (IV), (D) - (I)", "(A) - (II), (B) - (III), (C) - (IV), (D) - (I)",
       "(A) - (II), (B) - (III), (C) - (I), (D) - (IV)", "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)"),
  ["B"],
  p(r"(i) For spontaneous process \(\Rightarrow \Delta G \lt 0\)", r"(ii) For exothermic process \(\Rightarrow \Delta H \lt 0\)",
    r"(iii) For isothermal process \(\Rightarrow \Delta T \lt 0\)", r"(iv) For isobaric process \(\Rightarrow \Delta P \lt 0\)"),
  note="The solution writes ΔT < 0 and ΔP < 0 for isothermal and isobaric processes where ΔT = 0 and ΔP = 0 is meant; the printed answer is unaffected.")

at(4)

q(4, "Surface Chemistry",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I</strong>", "(A) Lyophilic colloid", "(B) Emulsion", "(C) Positively charged colloid", "(D) Negatively charged colloid",
    "<strong>List - II</strong>", "(I) Liquid-liquid colloid", "(II) Protective colloid", r"(III) \(\mathrm{FeCl_3 + NaOH}\)", r"(IV) \(\mathrm{FeCl_3}\) + hot water",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)",
       "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)", "(A) - (III), (B) - (II), (C) - (I), (D) - (IV)"),
  ["A"],
  p(r"(A) Lyophilic colloid \(\Rightarrow\) Protective colloid", r"(B) Emulsion \(\Rightarrow\) Liquid-Liquid colloid",
    r"(C) Positive charge colloid \(\Rightarrow\) \(\mathrm{FeCl_3}\) + Hot water", r"(D) Negative charge colloid \(\Rightarrow\) \(\mathrm{FeCl_3 + NaOH}\)"))

q(5, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> The ionic radii of \(\mathrm{O^{2-}}\) and \(\mathrm{Mg^{2+}}\) are same.",
    r"<strong>Reason (R) :</strong> Both \(\mathrm{O^{2-}}\) and \(\mathrm{Mg^{2+}}\) are isoelectronic species.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts(*AR),
  ["D"],
  p(r"Ion: \(\mathrm{O^{2-}}\), \(\mathrm{Mg^{2+}}\); No. of \(e^-\): 10, 10; Z: 8, 12",
    r"Order of ionic size \(\Rightarrow \mathrm{O^{2-} > Mg^{2+}}\)"))

at(5)

q(6, "General Principles and Processes of Isolation of Elements",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I</strong>", "(A) Concentration of gold ore", "(B) Leaching of alumina", "(C) Froth stabiliser", "(D) Blister copper",
    "<strong>List - II</strong>", "(I) Aniline", "(II) NaOH", r"(III) \(\mathrm{SO_2}\)", "(IV) NaCN",
    "Choose the <strong>correct</strong> answer from the options given below."),
  opts("(A) - (IV), (B) - (III), (C) - (II), (D) - (I)", "(A) - (IV), (B) - (II), (C) - (I), (D) - (III)",
       "(A) - (III), (B) - (II), (C) - (I), (D) - (IV)", "(A) - (II), (B) - (IV), (C) - (III), (D) - (I)"),
  ["B"],
  p("Theory based."))

q(7, "The s-Block Elements",
  p(r"Addition of \(\mathrm{H_2SO_4}\) to \(\mathrm{BaO_2}\) produces :"),
  opts(r"BaO, \(\mathrm{SO_2}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{BaHSO_4}\) and \(\mathrm{O_2}\)", r"\(\mathrm{BaSO_4}\), \(\mathrm{H_2}\) and \(\mathrm{O_2}\)", r"\(\mathrm{BaSO_4}\) and \(\mathrm{H_2O_2}\)"),
  ["D"],
  p(r"\(\mathrm{BaO_2 \cdot 8H_2O(s) + H_2SO_4(aq) \longrightarrow BaSO_4(s) + H_2O_2(aq) + 8H_2O(l)}\)"))

q(8, "The s-Block Elements",
  p(r"\(\mathrm{BeCl_2}\) reacts with \(\mathrm{LiAlH_4}\) to give :"),
  opts(r"\(\mathrm{Be + Li[AlCl_4] + H_2}\)", r"\(\mathrm{Be + AlH_3 + LiCl + HCl}\)", r"\(\mathrm{BeH_2 + LiCl + AlCl_3}\)", r"\(\mathrm{BeH_2 + Li[AlCl_4]}\)"),
  ["C"],
  p(r"\(\mathrm{2BeCl_2 + LiAlH_4 \rightarrow 2BeH_2 + LiCl + AlCl_3}\)"))

at(6)

q(9, "The p-Block Elements",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I (Si-Compounds)</strong>", r"(A) \(\mathrm{(CH_3)_4Si}\)", r"(B) \(\mathrm{(CH_3)Si(OH)_3}\)", r"(C) \(\mathrm{(CH_3)_2Si(OH)_2}\)", r"(D) \(\mathrm{(CH_3)_3Si(OH)}\)",
    "<strong>List - II (Si-Polymeric/Other Products)</strong>", "(I) Chain Silicone", "(II) Dimeric Silicone", "(III) Silane", "(IV) 2D - Silicone",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (III), (B) - (II), (C) - (I), (D) - (IV)", "(A) - (IV), (B) - (I), (C) - (II), (D) - (III)",
       "(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"),
  ["D"],
  p(r"(i) \(\mathrm{Si(CH_3)_4}\): Silane", r"(ii) \(\mathrm{Si(CH_3)_2(OH)_2}\): Chain silicone",
    r"(iii) \(\mathrm{Si(CH_3)(OH)_3}\): 2D silicone", r"(iv) \(\mathrm{Si(CH_3)_3(OH)}\): Dimeric silicone"))

q(10, "The p-Block Elements",
  p("Heating white phosphorus with conc. NaOH solution gives mainly :"),
  opts(r"\(\mathrm{Na_3P}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{H_3PO}\) and NaH", r"\(\mathrm{P(OH)_3}\) and \(\mathrm{NaH_2PO_4}\)", r"\(\mathrm{PH_3}\) and \(\mathrm{NaH_2PO_2}\)"),
  ["D"],
  p(r"\(\mathrm{P_4(white) + NaOH \longrightarrow PH_3 + NaH_2PO_2}\)"))

at(7)

q(11, "Coordination Compounds",
  p("Which of the following will have maximum stabilization due to crystal field ?"),
  opts(r"\(\mathrm{[Ti(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Co(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Co(CN)_6]^{3-}}\)", r"\(\mathrm{[Cu(NH_3)_4]^{2+}}\)"),
  ["C"],
  p("Complex and hybridisation:",
    r"(1) \(\mathrm{[Ti(H_2O)_6]^{3+}}\): \(\mathrm{d^2sp^3}\)", r"(2) \(\mathrm{[Co(H_2O)_6]^{2+}}\): \(\mathrm{sp^3d^2}\)",
    r"(3) \(\mathrm{[Co(CN)_6]^{3-}}\): \(\mathrm{d^2sp^3}\)", r"(4) \(\mathrm{[Cu(NH_3)_4]^{2+}}\): \(\mathrm{dsp^2}\)",
    r"\(\Delta_{sp} = 1.3\,\Delta_0\)"))

q(12, "Environmental Chemistry",
  p("Given below are two Statements :",
    "<strong>Statement I :</strong> Classical smog occurs in cool humid climate. It is a reducing mixture of smoke, fog and sulphur dioxide.",
    "<strong>Statement II :</strong> Photochemical smog has components, ozone, nitric oxide, acrolein, formaldehyde, PAN etc.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["A"],
  p("It is fact."))

at(8)

q(13, "Practical Chemistry",
  p("Which of the following is structure of a separating funnel ?"),
  opts(img(13, 8, (185, 170, 275, 305), "option A: a pear-shaped separating funnel with a stopper at the top and a stopcock at the bottom", level=215),
       img(13, 8, (185, 315, 275, 410), "option B: a plain conical funnel with a stem", level=215),
       img(13, 8, (185, 420, 275, 540), "option C: a Buchner funnel, a cylindrical funnel with a perforated plate", level=215),
       img(13, 8, (185, 545, 280, 620), "option D: a short bent glass tube with a bulb, a delivery tube", level=215)),
  ["A"],
  p("It is fact."))

q(14, "Hydrocarbons",
  p(r"'A' and 'B' respectively are :",
    r"A \(\xrightarrow[\text{(2) Zn - H}_2\text{O}]{\text{(1) O}_3}\) Ethane-1,2-dicarbaldehyde + Glyoxal/Oxaldehyde",
    r"B \(\xrightarrow[\text{(2) Zn - H}_2\text{O}]{\text{(1) O}_3}\) 5-oxohexanal"),
  opts("1-methylcyclohex-1,3-diene &amp; cyclopentene.", "Cyclohex-1,3-diene &amp; cyclopentene",
       "1-methylcyclohex-1,4-diene &amp; 1-methylcyclopent-1-ene", "Cyclohex-1,3-diene &amp; 1-methylcyclopent-1-ene"),
  ["D"],
  p(img(14, 8, (170, 1195, 740, 1360), "cyclohexa-1,3-diene with O3 then Zn, H2O gives ethane-1,2-dicarbaldehyde + glyoxal; 1-methylcyclopentene with O3 then Zn, H2O gives 5-oxohexanal", level=215)))

at(9)

q(15, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is :",
    img(15, 9, (225, 180, 500, 395), "a butyl chain on a benzene ring through a stereocentre carrying I (wedge bond); the ring has F ortho to that carbon and NO2 para to it; treated with PhS- Na+ in DMF", level=215)),
  opts(img(15, 9, (190, 400, 345, 655), "option A: the same skeleton with SPh on a hashed bond in place of I (inversion), F and NO2 unchanged", level=215),
       img(15, 9, (190, 665, 345, 900), "option B: the I stays on the wedge bond and the F on the ring is replaced by SPh", level=215),
       img(15, 9, (190, 905, 350, 1135), "option C: SPh on a wedge bond in place of I (retention), F and NO2 unchanged", level=215),
       img(15, 9, (190, 1140, 365, 1365), "option D: SPh on a wedge bond in place of I, and a second SPh in place of the ring F", level=215)),
  ["A"],
  p(r"In \(\mathrm{S_N2}\) reaction inversion takes place.",
    img(15, 10, (165, 190, 560, 390), "the iodide with PhS- Na+ in DMF gives the product in which SPh replaces I with inversion (hashed bond), the ring F and NO2 unchanged", level=215)))

at(10)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following reactions will yield benzaldehyde as a product ?",
    img(16, 10, (215, 465, 785, 960), "four reactions: (A) benzoic acid with (i) SOCl2, quinoline then (ii) H2/Pd/BaSO4; (B) benzyl alcohol with CrO3/H2SO4; (C) methyl benzoate with (i) NaBH4 then (ii) PCC; (D) toluene with (i) CrO3, (CH3CO)2O then (ii) H3O+, heat", level=215)),
  opts("(B) and (C)", "(C) and (D)", "(A) and (D)", "(A) and (C)"),
  ["C"],
  p(img(16, 10, (160, 1170, 740, 1385), "benzoic acid with SOCl2 and quinoline gives benzoyl chloride, which with H2/Pd/BaSO4 gives benzaldehyde; toluene with (i) CrO3, (CH3CO)2O and (ii) H3O+, heat gives benzaldehyde", level=215)))

at(11)

q(17, "Amines",
  p("Given below are two statements :",
    "<strong>Statement - I :</strong> In Hofmann degradation reaction, the migration of only an alkyl group takes place from carbonyl carbon of the amide to the nitrogen atom.",
    "<strong>Statement - II :</strong> The group is migrated in Hofmann degradation reaction to electron deficient atom.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["D"],
  p("Both Statement I and Statement II are incorrect statement is given in the frame of Hofmann degradation reaction but there is no such methyl migration in Hofmann degradation."),
  status="BONUS",
  note="The source marks the answer \"(D) (BONUS)\", so marks are given to all. Its solution says both statements are incorrect, which does not match option D.")

q(18, "Polymers",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I (Polymer)</strong>", "(A) Bakelite", "(B) Glyptal", "(C) PVC", "(D) Polystyrene",
    "<strong>List - II (Used in)</strong>", "(I) Radio and television cabinets", "(II) Electrical switches", "(III) Paints and Lacquers", "(IV) Water pipes",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (II), (B) - (III), (C) - (IV), (D) - (I)", "(A) - (I), (B) - (II), (C) - (III), (D) - (IV)",
       "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)", "(A) - (II), (B) - (III), (C) - (I), (D) - (IV)"),
  ["A"],
  p("It is fact."))

at(12)

q(19, "Biomolecules",
  p(r"L-isomer of a compound 'A' (\(\mathrm{C_4H_8O_4}\)) gives a positive test with \(\mathrm{[Ag(NH_3)_2]^+}\). Treatment of 'A' with acetic anhydride yields triacetate derivative. Compound 'A' produces an optically active compound (B) and an optically inactive compound (C) on treatment with bromine water and \(\mathrm{HNO_3}\) respectively. Compound (A) is :"),
  opts(img(19, 12, (185, 265, 400, 440), "option A: Fischer projection, CHO at the top, then HO on the left and H on the right, then HO on the left and H on the right, CH2OH at the bottom", level=215),
       img(19, 12, (185, 450, 400, 620), "option B: Fischer projection, CHO at the top, then H on the left and OH on the right, then HO on the left and H on the right, CH2OH at the bottom", level=215),
       img(19, 12, (195, 635, 380, 800), "option C: Fischer projection, CHO at the top, then H on the left and OH on the right, then H on the left and OH on the right, CH2OH at the bottom", level=215),
       img(19, 12, (195, 810, 380, 975), "option D: Fischer projection, CHO at the top, then HO on the left and H on the right, then H on the left and OH on the right, CH2OH at the bottom", level=215)),
  ["A"],
  p(r"\(\mathrm{C_6H_8O_4}\) (A) \(\to\) DU = 1",
    r"A with \(\mathrm{Ag(NH_3)_2^+}\): + test (can be = CHO)",
    r"A with \(\mathrm{Br_2 + H_2O}\): optically active",
    r"A with conc. \(\mathrm{HNO_3}\): optically inactive",
    "The given condition is satisfied by",
    img(19, 12, (470, 1185, 620, 1315), "Fischer projection, CHO at the top, then HO on the left and H on the right, then HO on the left and H on the right, CH2OH at the bottom", level=215)),
  note="The question gives the formula C4H8O4, while the solution starts from C6H8O4; the structures are four-carbon sugars (tetroses), so the solution's formula is a typo.")

at(13)

q(20, "Chemistry in Everyday Life",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I</strong>",
    "(A)", img(20, 13, (235, 205, 545, 345), "cetyltrimethylammonium bromide: a nitrogen carrying three methyl groups and a CH3(CH2)15 chain, as the cation, with Br- as the counter-ion", level=215),
    "(B)", img(20, 13, (225, 348, 650, 435), "sodium dodecylbenzenesulphonate: CH3-(CH2)11 attached to a benzene ring that carries SO3- Na+ in the para position", level=215),
    r"(C) \(\mathrm{C_{17}H_{35}COO^-Na^+ + Na_2CO_3}\) + Rosinate",
    r"(D) \(\mathrm{CH_3(CH_2)_{16}COO(CH_2CH_2O)_nCH_2CH_2OH}\)",
    "<strong>List - II</strong>", "(I) Dishwashing powder", "(II) Toothpaste", "(III) Laundry soap", "(IV) Hair conditioner",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (III), (B) - (II), (C) - (IV), (D) - (I)", "(A) - (IV), (B) - (II), (C) - (III), (D) - (I)",
       "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)", "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)"),
  ["B"],
  p("It is fact."))

q(21, "The Solid State",
  p(r"Metal deficiency defect is shown by \(\mathrm{Fe_{0.93}O}\). In the crystal, some \(\mathrm{Fe^{2+}}\) cations are missing and loss of positive charge is compensated by the presence of \(\mathrm{Fe^{3+}}\) ions. The percentage of \(\mathrm{Fe^{2+}}\) ions in the \(\mathrm{Fe_{0.93}O}\) crystals is ________. (Nearest integer)"),
  [],
  {"value": 85, "tolerance": 0},
  p(r"\(\mathrm{Fe_{0.93}O}\): let \(\mathrm{Fe^{2+}}\) be \(x\) and \(\mathrm{Fe^{3+}}\) be \((0.93 - x)\).",
    r"\(2x + 3(0.93 - x) = 2\)",
    r"\(2x + 0.93 \times 3 - 3x = 2\)",
    r"\(2.79 - 2 = x\)",
    r"\(x = 0.79\)",
    r"% of \(\mathrm{Fe^{2+}} = \dfrac{0.79}{0.93} \times 100 = 84.94\%\)",
    "Ans = 85"))

at(14)

q(22, "Structure of Atom",
  p(r"If the uncertainty in velocity and position of a minute particle in space are, \(2.4 \times 10^{-26}\) (m s\(^{-1}\)) and \(10^{-7}\) (m) respectively. The mass of the particle in g is ________. (Nearest integer)",
    r"(Given : \(h = 6.626 \times 10^{-34}\) Js)"),
  [],
  {"value": 22, "tolerance": 0},
  p("According to Heisenberg uncertainty Principle",
    r"\(\Delta x \times \Delta P \geq \dfrac{h}{4\pi}\)",
    r"\(\Rightarrow 10^{-7} \times m \cdot \Delta V = \dfrac{6.62 \times 10^{-34}}{4 \times 3.14}\)",
    r"\(\Rightarrow 10^{-7} \times m \times 2.4 \times 10^{-24} = \dfrac{6.62 \times 10^{-34}}{4 \times 3.14}\)",
    r"\(M = 0.2196 \times 10^{-3}\) Kg",
    r"\(= 21.96 \times 10^{-5}\) kg",
    "Ans = 22"),
  note="The solution uses a velocity uncertainty of 2.4 × 10^-24 where the question gives 2.4 × 10^-26 (and its mass conversion is likewise inconsistent). With the question's data the mass is about 22 g, matching the printed answer.")

q(23, "Solutions",
  p(r"2 g of a non-volatile non-electrolyte solute is disolved in 200 g of two different solvents A and B whose ebullioscopic constants are in the ratio of 1 : 8. The elevation in boiling points of A and B are in the ratio \(\dfrac{x}{y}\) \((x : y)\). The value of \(y\) is ________. (Nearest Integer)"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\Delta T_b = K_b \times m\)",
    r"\(\dfrac{(\Delta T_b)_I}{(\Delta T_b)_{II}} = \dfrac{(K_b)_I}{(K_b)_{II}} = \dfrac{1}{8} = \dfrac{x}{y}\)",
    r"So \(y = 8\)"))

q(24, "Equilibrium",
  p(r"\(\mathrm{2NOCl(g) \rightleftharpoons 2NO(g) + Cl_2(g)}\)",
    r"In an experiment, 2.0 moles of NOCl was placed in a one-litre flask and the concentration of NO after equilibrium established, was found to be 0.4 mol/L. The equilibrium constant at 30°C is ________ \(\times 10^{-4}\)."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(\mathrm{2NOCl \rightleftharpoons 2NO + Cl_2}\)",
    "Initially: 2 mole, 0, 0",
    "At equilibrium: (2 − 0.4) = 1.6, 0.4, 0.2",
    r"\(K_c = \dfrac{(NO)^2(Cl_2)}{(NOCl)^2} = \dfrac{(0.4)^2(0.2)}{(1.6)^2} = 0.0125 = 125 \times 10^{-4}\)",
    "Ans. = 125"))

at(15)

q(25, "Electrochemistry",
  p(r"The limiting molar conductivities of NaI, \(\mathrm{NaNO_3}\) and \(\mathrm{AgNO_3}\) are 12.7, 12.0 and 13.3 mS m\(^2\) mol\(^{-1}\), respectively (all at 25°C). The limiting molar conductivity of AgI at this temperature is ________ mS m\(^2\) mol\(^{-1}\)."),
  [],
  {"value": 14, "tolerance": 0},
  p("Given",
    r"\(\lambda_m^\infty\)(NaI) = 12.7 S m\(^2\) mole\(^{-2}\)",
    r"\(\lambda_m^\infty\)(\(\mathrm{AgNO_3}\)) = 13.3 S m\(^2\) mole\(^{-2}\)",
    r"\(\lambda_m^\infty\)(\(\mathrm{NaNO_3}\)) = 12 S m\(^2\) mole\(^{-2}\)",
    r"\(\lambda_m^\infty(\mathrm{AgI}) = \lambda_m^\infty(\mathrm{AgNO_3}) + \lambda_m^\infty(\mathrm{NaI}) - \lambda_m^\infty(\mathrm{NaNO_3})\)",
    r"\(= 13.3 + 12.7 - 12\)",
    r"\(= 14\) S m\(^2\) mole\(^{-2}\)"))

q(26, "Chemical Kinetics",
  p("The rate constant for a first order reaction is given by the following equation :",
    r"\(\ln k = 33.24 - \dfrac{2.0 \times 10^4\ \mathrm{K}}{T}\)",
    r"The Activation energy for the reaction is given by ________ kJ mol\(^{-1}\). (In Nearest integer)",
    r"(Given : R = 8.3 J K\(^{-1}\) mol\(^{-1}\))"),
  [],
  {"value": 166, "tolerance": 0},
  p(r"\(\ln k = 33.24 - \dfrac{2.0 \times 10^4}{T}\) K",
    r"\(k = Ae^{-E_a/RT}\)",
    r"\(\ln k = \ln A - \dfrac{E_a}{10000 \times R} \times \dfrac{10^4}{T}\)",
    r"so \(\left(\dfrac{E_a}{10^4 \times R}\right) = 2\)",
    r"\(E_a = 2 \times 8.3 \times 10^4\)",
    r"\(E_a = 166\) kJ"))

at(16)

q(27, "The d- and f-Block Elements",
  p(r"The number of statement(s) <strong>correct</strong> from the following for Copper (at. no. 29) is/are ________.",
    "(A) Cu(II) complexes are always paramagnetic", "(B) Cu(I) complexes are generally colourless",
    "(C) Cu(I) is easily oxidized", "(D) In Fehling solution, the active reagent has Cu(I)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"(A) \(\mathrm{Cu^{2+}}\) has \(\mathrm{3d^9}\) Electronic configuration so its complexes are paramagnetic",
    r"(B) \(\mathrm{Cu^{+1}}\) has \(\mathrm{3d^{10}}\) Electronic configuration so its complexes are colourless",
    r"(C) Fehling solution contain aqueous solution of \(\mathrm{CuSO_4}\)",
    "All three statement are correct."),
  note="The solution's third item is labelled (C) but discusses Fehling's solution (statement D); the printed key is 3.")

q(28, "The d- and f-Block Elements",
  p("Acidified potassium permanganate solution oxidises oxalic acid. The spin-only magnetic moment of the manganese product formed from the above reaction is ________ B.M. (Nearest Integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{2MnO_4^- + 5C_2O_4^{2-} + 16H^+ \longrightarrow 2Mn^{2+} + 10CO_2 + 8H_2O}\)",
    r"\(\mathrm{_{25}Mn^{2+} = 3d^5}\)",
    "No. of unpaired electron = 5",
    r"\(\mu\)(spin only) \(= \sqrt{n(n+2)}\) BM",
    r"\(= \sqrt{5(5+2)} = \sqrt{35}\)",
    r"\(= 5.916 \approx 6\)"))

q(29, "Some Basic Concepts of Chemistry",
  p(r"Two elements A and B which form 0.15 moles of \(\mathrm{A_2B}\) and \(\mathrm{AB_3}\) type compounds. If both \(\mathrm{A_2B}\) and \(\mathrm{AB_3}\) weigh equally, then the atomic weight of A is ________ times of atomic weight of B."),
  [],
  {"value": 2, "tolerance": 0},
  p("Let molar mass of A is a, B is b",
    r"Again \(\Rightarrow 0.15\,[2a + b] = 0.15\,[a + 3b]\)",
    r"\(a = 2b \Rightarrow \left(\dfrac{a}{b}\right) = \dfrac{2}{1}\)"))

q(30, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Total number of possible stereoisomers of dimethyl cyclopentane is ________."),
  [],
  {"value": 6, "tolerance": 0},
  None,
  note="No solution is printed. Counting the 1,2- and 1,3-dimethylcyclopentanes (cis and trans) gives 6 stereoisomers, matching the key.")

paper.save()
