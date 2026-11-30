"""1 Feb 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-02-01-s2-che")
q, img, at = paper.q, paper.img, paper.at

AR = ["(1) (A) is not correct but (R) is correct", "(2) Both (A) and (R) are correct and (R) is the correct explanation of (A)"]

at(2)

q(31, "The s-Block Elements",
  p("Given below are two statement : one is labelled as Assertion (A) and the other is labelled as reason (R).",
    "Assertion (A) : Gypsum is used for making fireproof wall boards.",
    "Reason (R) : Gypsum is unstable at high temperatures.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("(A) is not correct but (R) is correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "(A) is correct but (R) is not correct"),
  ["C"],
  p("Gypsum is used for fire proof wall bound; at high temperature gypsum dissociates."))

q(32, "Hydrocarbons",
  p(img(32, 2, (170, 520, 600, 600), "benzene + methylenecyclohexane (cyclohexane with an exocyclic =CH2) with HF and heat gives X, the major product"),
    "'X' is :"),
  opts(img(32, 2, (170, 605, 290, 735), "cyclohexane carrying both a phenyl and a methyl group on the same carbon (1-methyl-1-phenylcyclohexane)"),
       img(32, 2, (385, 605, 510, 735), "cyclohexyl group attached to the ring carbon next to a methyl group on a benzene ring (2-cyclohexyltoluene)"),
       img(32, 2, (600, 605, 730, 735), "cyclohexane carrying a phenyl group and, on the adjacent carbon, a methyl group (1-methyl-2-phenylcyclohexane)"),
       img(32, 2, (815, 605, 930, 735), "cyclohexane carrying a phenyl group and, on the 3-position, a methyl group (1-methyl-3-phenylcyclohexane)")),
  ["A"],
  p(img(32, 2, (95, 780, 580, 925), "methylenecyclohexane with HF gives the tertiary 1-methylcyclohexyl carbocation, which attacks benzene by electrophilic aromatic substitution (EAS) to give 1-methyl-1-phenylcyclohexane")))

q(33, "Environmental Chemistry",
  p("The industrial activity held least responsible for global warming is :"),
  opts("steel manufacturing", "manufacturing of cement", "Industrial production of urea", "Electricity generation in thermal power plants"),
  ["C"],
  p(r"In urea industry \(\mathrm{N_2}\), \(\mathrm{CO_2}\) and \(\mathrm{H_2}\) are consumed and no green house gases are emitted."))

q(34, "Hydrogen",
  p(r"The starting material for convenient preparation of deuterated hydrogen peroxide (\(\mathrm{D_2O_2}\)) in laboratory is:"),
  opts("2-ethylanthraquinol", r"\(\mathrm{BaO_2}\)", "BaO", r"\(\mathrm{K_2S_2O_8}\)"),
  ["D"],
  p(r"Peroxodisulphate, obtained by electrolytic oxidation of acidified sulphate solutions at high current density, on hydrolysis yields hydrogen peroxide.",
    r"\(\mathrm{2HSO_4^-(aq) \xrightarrow{Electrolysis} HO_3SOOSO_3H(aq) \xrightarrow{Hydrolysis} 2HSO_4^-(aq) + 2H^+(aq) + H_2O_2(aq)}\)",
    r"This method is now used for the laboratory preparation of \(\mathrm{D_2O_2}\).",
    r"\(\mathrm{K_2S_2O_8(s) + 2D_2O(l) \rightarrow 2KDSO_4(aq) + D_2O_2(l)}\)"))

at(3)

q(35, "Equilibrium",
  p(r"The effect of addition of helium gas to the following reaction in equilibrium state, is :",
    r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\)"),
  opts("addition of helium will not affect the equilibrium",
       r"the equilibrium will shift in the forward direction and more of \(\mathrm{Cl_2}\) and \(\mathrm{PCl_3}\) gases will be produced.",
       r"the equilibrium will go backward due to suppression of dissociation of \(\mathrm{PCl_5}\).",
       r"helium will deactivate \(\mathrm{PCl_5}\) and reaction will stop."),
  ["B"],
  p("At constant pressure equilibrium shift where number of moles of gas increases so this reaction goes forward direction."),
  key="NTA answer as quoted by Resonance (Resonance's own answer: options 1 and 2)",
  status='NEEDS_REVIEW',
  note="Still open: the question does not say whether helium is added at constant volume (no effect, option 1) or constant pressure (forward shift, option 2); both readings are standard. Check NTA's final key: if it accepts both, set the answer to options 1 and 2.")

q(36, "Biomolecules",
  p("All structures given below are of vitamin C. Most stable of them is :"),
  opts(img(36, 3, (170, 670, 430, 810), "vitamin C lactone ring with the enediol C=C bearing two OH groups, and the side chain CH(OH)CH2OH"),
       img(36, 3, (600, 670, 860, 810), "lactone ring with a ketone and a CH(OH)... that is, a 3-keto and 2-OH (saturated carbon) form, with the side chain CH(OH)CH2OH"),
       img(36, 3, (170, 815, 430, 950), "lactone ring in which the carbonyl carbon is a C(OH) enol, with a ring ketone and an OH on the C=C, side chain CH(OH)CH2OH"),
       img(36, 3, (600, 815, 860, 950), "lactone ring with two ketone groups and one CH(OH), side chain CH(OH)CH2OH")),
  ["A"],
  p(img(36, 3, (170, 1040, 540, 1150), "structure (1) of vitamin C with an intramolecular hydrogen bond between the enol OH and the lactone carbonyl oxygen; labelled H-bonding, most stable")))

q(37, "Classification of Elements and Periodicity in Properties",
  p(r"Which one of the following sets of ions represents a collection of isoelectronic species ?",
    "(Given : Atomic Number : F : 9, Cl : 17, Na = 11, Mg = 12, Al = 13, K = 19, Ca = 20, Sc = 21)"),
  opts(r"\(\mathrm{N^{3-}}\), \(\mathrm{O^{2-}}\), \(\mathrm{F^-}\), \(\mathrm{S^{2-}}\)",
       r"\(\mathrm{Li^+}\), \(\mathrm{Na^+}\), \(\mathrm{Mg^{2+}}\), \(\mathrm{Ca^{2+}}\)",
       r"\(\mathrm{Ba^{2+}}\), \(\mathrm{Sr^{2+}}\), \(\mathrm{K^+}\), \(\mathrm{Ca^{2+}}\)",
       r"\(\mathrm{K^+}\), \(\mathrm{Cl^-}\), \(\mathrm{Ca^{2+}}\), \(\mathrm{Sc^{3+}}\)"),
  ["D"],
  p(r"\(\mathrm{Ca^{2+}}\), \(\mathrm{K^+}\), \(\mathrm{Sc^{3+}}\), \(\mathrm{Cl^-}\) contain same no. of electrons."))

at(4)

q(38, "The p-Block Elements",
  p(r"The correct order of bond enthalpy (kJ mol\(^{-1}\)) is :"),
  opts("C – C > Si – Si > Ge – Ge > Sn – Sn", "C – C > Si – Si > Sn – Sn > Ge – Ge",
       "Si – Si > C – C > Ge – Ge > Sn – Sn", "Si – Si > C – C > Sn – Sn > Ge – Ge"),
  ["A"],
  p("As bond length increases, bond energy decreases."))

q(39, "Coordination Compounds",
  p("The complex cation which has two isomers is :"),
  opts(r"\(\mathrm{[Co(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Co(NH_3)_5Cl]^{+}}\)", r"\(\mathrm{[Co(NH_3)_5NO_2]^{2+}}\)", r"\(\mathrm{[Co(NH_3)_5Cl]^{2+}}\)"),
  ["C"],
  p(r"\(\mathrm{[Co(NH_3)_5(NO_2)]^{2+}}\) will show structural isomerism as \(\mathrm{NO_2^-}\) is ambidentate ligand.",
    r"\(\mathrm{NO_2^-}\) \(\rightarrow\) nitrito-N", r"\(\mathrm{ONO^-}\) \(\rightarrow\) nitrito-O"))

q(40, "Aldehydes, Ketones and Carboxylic Acids",
  p("The structures of major products A, B and C in the following reaction are sequence.",
    img(40, 4, (170, 610, 630, 690), "2-methylpentanal, CH3CH2CH2CH(CH3)CHO, reacts with NaHSO3, dil. HCl and NaCN, H2O to give [A]; [A] with LiAlH4 gives [B]; [A] with HCl/H2O and heat gives [C]")),
  opts(img(40, 4, (170, 720, 880, 800), "(1) A = cyanohydrin-like C(OH)(SO3H)H on the 2-methylpentyl chain; B = 3-methylhexan-1-ol type primary alcohol; C = C(OH)(SO2Cl)H chain"),
       img(40, 4, (170, 805, 880, 890), "(2) A = CH(OSO3Na) on the chain; B = CH(OH) alcohol; C = CH(Cl) chloride"),
       img(40, 4, (170, 895, 880, 975), "(3) A = C(OH)(CN)H on the chain; B = C(OH)(CH2NH2)H; C = C(OH)(CO2H)H"),
       img(40, 4, (170, 985, 880, 1065), "(4) A = C(OH)(CN)H on the chain; B = C(OH)(CHO)H; C = C(OH)(CO2H)H")),
  ["C"],
  p(img(40, 4, (170, 1155, 830, 1330), "the aldehyde with NaHSO3, dil. HCl and NaCN, H2O gives the cyanohydrin A; LiAlH4 reduces the nitrile to the amino alcohol B (CH2NH2); HCl/H2O with heat hydrolyses it to the hydroxy acid C (CO2H)")))

at(5)

q(41, "Practical Chemistry",
  p("Which element is not present in Nessler's reagent ?"),
  opts("Iodine", "Oxygen", "Mercury", "Potassium"),
  ["B"],
  p(r"Nessler's reagent is alkaline \(\mathrm{K_2HgI_4}\)."))

q(42, "Haloalkanes and Haloarenes",
  p(r"The graph which represents the following reaction is :",
    r"\(\mathrm{(C_6H_5)_3C-Cl \xrightarrow[Pyridine]{OH^-} (C_6H_5)_3C-OH}\)"),
  opts(img(42, 5, (170, 395, 420, 580), "graph of rate (y-axis) against [(C6H5)3C-Cl] (x-axis): a horizontal straight line"),
       img(42, 5, (600, 395, 850, 580), "graph of rate (y-axis) against [Pyridine] (x-axis): a straight line rising from the origin"),
       img(42, 5, (170, 615, 420, 800), "graph of rate (y-axis) against [OH-] (x-axis): a straight line rising from the origin"),
       img(42, 5, (600, 615, 850, 800), "graph of rate (y-axis) against [(C6H5)3C-Cl] (x-axis): a straight line rising from the origin")),
  ["D"],
  None,
  key='Verified on review (NTA and Resonance: option 3)',
  note='The printed key (3) (rate proportional to [OH-]) is wrong: trityl chloride reacts by SN1, rate = k[(C6H5)3C-Cl], independent of [OH-] and [pyridine], which is graph 4. The source prints the reactant as (C6H5)2C-Cl; corrected to (C6H5)3C-Cl.')

q(43, "The d- and f-Block Elements",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    r"Assertion (A) : \(\mathrm{Cu^{2+}}\) in water is more stable then \(\mathrm{Cu^+}\).",
    r"Reason (R) : Enthalpy of hydration for \(\mathrm{Cu^{2+}}\) is much less than of \(\mathrm{Cu^+}\).",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A)", "(A) is correct but (R) is not correct",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)", "(A) is not correct but (R) is correct"),
  ["A"],
  p(r"In aqueous solution \(\mathrm{Cu^{+1}}\) is unstable and it disproportionate.",
    r"\(\mathrm{2Cu^{+1} \longrightarrow Cu(s) + Cu^{+2}(aq)}\)",
    r"Hydration energy of \(\mathrm{Cu^{2+}}\) is higher than \(\mathrm{Cu^{+1}}\) and this compensate it's ionisation energy."),
  key='Verified on review (NTA and Resonance: option 1)',
  note="Reason (R) is right as a signed statement: the hydration enthalpy of Cu2+ (about -2100 kJ/mol) is much less (more negative) than that of Cu+ (about -580 kJ/mol), and this is why Cu2+(aq) is more stable, so option 1. The source's assertion 'Cu2+ ... more stable than Cu2+' is a typo for Cu+.")

at(6)

q(44, "Practical Chemistry",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A) : An aqueous solution of KOH when used for volumetric analysis, its concentration should be checked before the use.",
    r"Reason (R) : On aging, KOH solution absorbs atmospheric \(\mathrm{CO_2}\).",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)"),
  ["D"],
  p(r"\(\mathrm{KOH + CO_2 \rightarrow K_2CO_3}\)"))

q(45, "Classification of Elements and Periodicity in Properties",
  p(r"For electron gain enthalpies of the elements denoted as \(\Delta_{eg}H\), the incorrect option is :"),
  opts(r"\(\Delta_{eg}H\) (Cl) \(\lt\) \(\Delta_{eg}H\) (F)", r"\(\Delta_{eg}H\) (I) \(\lt\) \(\Delta_{eg}H\) (At)",
       r"\(\Delta_{eg}H\) (Te) \(\lt\) \(\Delta_{eg}H\) (Po)", r"\(\Delta_{eg}H\) (Se) \(\lt\) \(\Delta_{eg}H\) (S)"),
  ["D"],
  p("Negative electron gain enthalpy of Cl is more than F.", "Negative electron gain enthalpy of S is more than Se."))

q(46, "Alcohols, Phenols and Ethers",
  p("In a reaction,",
    img(46, 6, (170, 870, 800, 985), "salicylic acid (2-hydroxybenzoic acid) with reagent 'X' gives acetylsalicylic acid (2-acetoxybenzoic acid), and with reagent 'Y' gives methyl salicylate (2-hydroxybenzoic acid methyl ester)"),
    "reagents 'X' and 'Y' respectively are :"),
  opts(r"\(\mathrm{CH_3OH/H^+}\), \(\Delta\) and \(\mathrm{CH_3OH/H^+}\), \(\Delta\)",
       r"\(\mathrm{(CH_3CO)_2O/H^+}\) and \(\mathrm{CH_3OH/H^+}\), \(\Delta\)",
       r"\(\mathrm{(CH_3CO)_2O/H^+}\) and \(\mathrm{(CH_3CO)_2O/H^+}\)",
       r"\(\mathrm{CH_3OH/H^+}\), \(\Delta\) and \(\mathrm{(CH_3CO)_2O/H^+}\)"),
  ["B"],
  p(img(46, 6, (170, 1230, 880, 1345), "salicylic acid with CH3OH gives methyl salicylate; with acetic anhydride (CH3CO)2O gives acetylsalicylic acid")))

at(7)

q(47, "Amines",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    r"Assertion (A) : \(\alpha\)-halocarboxylic acid on reaction with dill \(\mathrm{NH_3}\) gives good yield of \(\alpha\)-amino carboxylic acid where as the yield of amines is very low when prepared form alkyl halides.",
    "Reason (R) : Amino acids exist in zwitter ion form in aqueous medium.",
    "In the light of the above statements, choose the correct answer form the options given below :"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A)", "(A) is not correct but (R) is correct",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)", "(A) is correct but (R) is not correct"),
  ["A"],
  p(r"\(\alpha\)-halocarboxylic acid react with dill \(\mathrm{NH_3}\) at faster then amines and Amino acids exist in zwitter ion form in aqueous medium."))

q(48, "Practical Chemistry",
  p("Given below are two statements :",
    "Statement I : Sulphanilic acid gives esterification test for carboxyl group.",
    "Statement II : Sulphanilic acid gives red colour in Lassigne's test for extra element detection.",
    "In the light of the above statements, choose the most appropriate answer from the option given below :"),
  opts("Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect",
       "Statement I is incorrect but Statement II is correct", "Statement I is incorrect but Statement II is incorrect"),
  ["C"],
  p("Sulphanilic acid has no –COOH group hence no esterification test for carboxyl group. But it has Sulpher, and nitrogen atom hence gives red colour in Lassigne's test for extra element detection."),
  key='Verified on review (NTA and Resonance: option 3)',
  note="Sulphanilic acid has no -COOH (Statement I false) and contains both N and S, giving blood-red Fe(SCN) colour in Lassaigne's test (Statement II true), so option 3. Option 4 is printed as 'Statement I is incorrect but Statement II is incorrect' (meant: I correct, II incorrect); it does not affect the answer.")

q(49, "Surface Chemistry",
  p(r"In figure, a straight line is given for Freundrich Adsorption (y = 3x + 2.505). The value of \(\frac{1}{n}\) and log K are respectively.",
    img(49, 7, (170, 1050, 430, 1265), "graph of log(x/m) on the Y axis against log P on the X axis: a straight line with positive slope, intercept log K on the Y axis, with the rise and run of the slope marked")),
  opts("3 and 2.505", "3 and 0.7033", r"0.3 and log 2.505", "0.3 and 0.7033"),
  ["A"],
  p(r"For straight line y = mx + c",
    r"\(\log\left(\frac{x}{m}\right) = m[\log P] + C\)",
    "From freundlich adsorption",
    r"\(\log\left(\frac{x}{m}\right) = \frac{1}{n}\log P + \log K\)",
    r"so \(\frac{1}{n}\) = 3 and log K = 2.505"))

at(8)

q(50, "The p-Block Elements",
  p(r"O – O bond length in \(\mathrm{H_2O_2}\) is X than the O – O bond length in \(\mathrm{F_2O_2}\). The O – H bond length in \(\mathrm{H_2O_2}\) is Y than that of the O – F bond in \(\mathrm{F_2O_2}\).",
    "Choose the correct option for X and Y from those given below :"),
  opts("X : Longer Y : Shorter", "X : Shorter Y : Longer", "X : Shorter Y : Shorter", "X : Longer Y : Longer"),
  ["A"],
  p(r"\(\mathrm{H_2O_2}\): O–H = 95 pm, O–O = 147.5 pm. \(\mathrm{O_2F_2}\): O–F = 157 pm, O–O = 122 pm.",
    r"O–O BL in \(\mathrm{H_2O_2}\) in longer then O–O BL in \(\mathrm{O_2F_2}\)",
    r"O–H BL in \(\mathrm{H_2O_2}\) in shorter then O–F BL in \(\mathrm{O_2F_2}\)"))

q(51, "Chemistry in Everyday Life",
  p("Among the following, the number of tranquilizer/s is/are ______ .",
    "(1) Chloroliazepoxide", "(2) Veronal", "(3) Valium", "(4) Salvarsan"),
  [], {"value": 3, "tolerance": 0},
  p("Veronal, Valium, and Chlorodiazeproxide are tranquilizers."))

q(52, "Solutions",
  p(r"20% of acetic acid is dissociated when its 5g is added to 500 mL of water. The depression in freezing point of such water is ______ \(\times 10^{-3}\)°C.",
    r"Atomci mass of C, H and O are 12, 1 and 16 a.m.u. respectively.",
    r"[Given : Molal depression constant and density of water are 1.86 K kg mol\(^{-1}\) and 1g cm\(^{-3}\) respectively.]"),
  [], {"value": 372, "tolerance": 0},
  p("Degree of dissociation = 0.2",
    r"\(\mathrm{CH_3COOH}\)",
    r"\(\Delta T_f = K_f \times m \times i\)",
    r"\(= \frac{1.86 \times 5 \times 1.2}{0.5 \times 60}\)",
    "= 0.372"),
  note="The printed working has 0.5 × 7 in the denominator; the molar mass of acetic acid is 60, which gives the printed 0.372, so it is written as 60.")

at(9)

q(53, "Solutions",
  p(r"The molality of a 10% (v/v) solution of di-bromine solution in \(\mathrm{CCl_4}\) (carbon tetrachloride) is 'x'.",
    r"x = ________ \(\times 10^{-2}\) M. (Nearest integer)",
    r"[Given : molar mass of \(\mathrm{Br_2}\) = 160 g mol\(^{-1}\)",
    r"atomic mass of C = 12 g mol\(^{-1}\)",
    r"atomic mass of Cl = 35.5 g mol\(^{-1}\)",
    r"density of dibromine = 3.2 g cm\(^{-3}\)",
    r"density of \(\mathrm{CCl_4}\) = 1.6 g cm\(^{-3}\)]"),
  [], {"value": 139, "tolerance": 0},
  p(r"Molality 10% \(\frac{V}{V}\)",
    r"Solvent = \(\mathrm{CCl_4}\)", r"Solute = \(\mathrm{Br_2}\)",
    r"100 mL has 10 mL \(\mathrm{Br_2}\) & 90 mL \(\mathrm{CCl_4}\)",
    r"m = 10 \(\times\) 3.2 = 32 g",
    r"\(n = \frac{32}{160} = \frac{1}{5}\) mol",
    r"\(m_{\mathrm{CCl_4}}\) = 90 \(\times\) 1.6 = 144 g = 0.144 kg",
    r"\(m = \frac{1/5}{0.144} = 1.39 = 139 \times 10^{-2}\)"),
  note="The printed working has 'Solvent = Br2' for the solute and 'm = 10 × 3.0 = 32 g'; written as Solute and 3.2, which is what the question's data and the 32 g result give.")

q(54, "General Principles and Processes of Isolation of Elements",
  p("Among following compounds, the number of those present in copper matte is ______ .",
    r"A. \(\mathrm{CuCO_3}\)  B. \(\mathrm{Cu_2S}\)  C. \(\mathrm{Cu_2O}\)  D. FeO"),
  [], {"value": 3, "tolerance": 0},
  p(r"Copper matte as \(\mathrm{Cu_2S}\) & FeS."),
  status='NEEDS_REVIEW',
  note="Still open: copper matte is Cu2S + FeS (NCERT), which gives 1 from this list (only Cu2S), yet NTA and Resonance both key 3 (presumably counting Cu2S, Cu2O and FeO). Check NTA's final key and the intended textbook definition; by NCERT the answer is 1.")

q(55, "Thermodynamics",
  p(r"0.3 g of ethane undergoes combustion at 27°C in a bomb calorimeter. The temperature of calorimeter system (including the water) is found to rise by 0.5°C. The heat evolved during the combustion of ethane at constant pressure is ______ kJ mol<sup>-1</sup>. (Nearest integer)",
    r"[Given : The heat capacity of the calorimeter system is 20 kJ K\(^{-1}\), R = 8.3 J K\(^{-1}\) mol\(^{-1}\).",
    "Assume ideal gas behaviour.",
    r"Atomic mass of C and H are 12 and 1 g mol\(^{-1}\) respectively]"),
  [], {"value": 1006, "tolerance": 0},
  p("Moles of ethane = 0.3/30 = 0.01",
    r"\(q_V = C\Delta T = 20 \times 0.5 = 10\) kJ for 0.01 mol, so \(\Delta E = -1000\) kJ/mol",
    r"\(\Delta H = \Delta E + \Delta n_g RT\).",
    r"\(\Delta n_g = -5/2\)",
    r"\(\Delta H = -1000 + \left(-\frac{5}{2}\right) \times 8.3 \times 300 \times 10^{-3} = -1006\) kJ/mol."),
  key='Verified on review (NTA and Resonance: 1006)',
  note="The source cuts the question off after 'The heat evolved during'; completed as 'the combustion of ethane at constant pressure is ___ kJ mol^-1', which is what the working and both keys compute. The working's moles of ethane (0.1) were corrected to 0.01: dE = -1000 kJ/mol, dH = -1000 - 6.2 = -1006 kJ/mol.")

at(10)

q(56, "Electrochemistry",
  p(r"1 \(\times\) 10\(^{-5}\) M \(\mathrm{AgNO_3}\) is added to 1 L of saturated solution of AgBr. The conductivity of this solution at 298 K is ________ \(\times 10^{-8}\) S m\(^{-1}\).",
    r"[Given : \(K_{SP}\)(AgBr) = 4.9 \(\times 10^{-13}\) at 298 K",
    r"\(\lambda^0_{\mathrm{Ag^+}} = 6 \times 10^{-3}\) S m\(^2\) mol\(^{-1}\)",
    r"\(\lambda^0_{\mathrm{Br^-}} = 8 \times 10^{-3}\) S m\(^2\) mol\(^{-1}\)",
    r"\(\lambda^0_{\mathrm{NO_3^-}} = 7 \times 10^{-3}\) S m\(^2\) mol\(^{-1}\)]"),
  [], {"value": 14, "tolerance": 0},
  p(r"\(10^{-5}\) M \(\mathrm{AgNO_3}\) in saturate AgBr",
    r"\(K_{sp} = (s + 10^{-5})(s)\)",
    r"\(= s(10^{-5}) = 4.9 \times 10^{-13}\)",
    r"\(s = 4.9 \times 10^{-8}\)",
    "solution has",
    r"\([\mathrm{Ag^+}] = 10^{-5}\), \([\mathrm{NO_3^-}] = 10^{-5}\)",
    r"\([\mathrm{Br^-}] = 5 \times 10^{-8}\)",
    r"\(\lambda = \frac{K \times 1000}{C}\)",
    r"\(K_{Total} = \frac{\lambda_1 C_1}{1000} + \frac{\lambda_2 C_2}{1000} + \frac{\lambda_3 C_3}{1000}\)",
    r"\(\Rightarrow \frac{6 \times 10^{-3} \times 10^{4} \times 10^{-5}}{1000} + \frac{7 \times 10^{-3} \times 10^{4} \times 10^{-5}}{1000} + \frac{8 \times 10^{-3} \times 10^{4} \times 10^{-8}}{1000}\)",
    r"\(\Rightarrow 6 \times 10^{-7} + 7 \times 10^{-7} + 40 \times 10^{-10}\)",
    r"\(= 13.04 \times 10^{-7}\) S cm\(^{-1}\) \(\Rightarrow 13.04 \times 10^{-5}\) S m\(^{-1}\)",
    r"\(13040 \times 10^{-8}\) S m\(^{-1}\)",
    "= 13040"),
  key="NTA answer as quoted by Resonance (Resonance's own answer: 13040)",
  status='NEEDS_REVIEW',
  note="Still open: NTA's 14 does not fit the question as printed (x 10^-8 S m^-1). kappa = 6e-3 x 1e-2 + 7e-3 x 1e-2 + 8e-3 x 4.9e-5 = 1.3039e-4 S m^-1 = 13039 x 10^-8 (Resonance's 13040; 13069 if the Ag+ from AgBr is also counted). Check NTA's official paper for the unit (x 10^-5 would give 13) and its final key.")

q(57, "The Solid State",
  p(r"A metal M crystallizes into two lattices :- face centred cubic (fcc) and body centred cubic (bcc) with unit cell edge length of 2.0 and 2.5 Å respectively. The ratio of densities of lattices fcc to bcc for the metal M is ________ . (Nearest integer)"),
  [], {"value": 4, "tolerance": 0},
  p(r"Density = \(\frac{Z \times M}{N_A (a)^3}\)", "For FCC Z = 4", "For BCC Z = 2"),
  note="The printed solution stops after Z for bcc. Completing it: ratio = (4/2.0^3)/(2/2.5^3) = 3.9, nearest integer 4.")

at(11)

q(58, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Testosterone, which is a steroidal hormone, has the following structure.",
    img(58, 11, (180, 175, 500, 370), "testosterone: a four-ring steroid skeleton with an enone (C=O and C=C) in ring A, two angular methyl groups and an OH on the five-membered ring D"),
    "The total number of asymmetric carbon atom/s in testosterone is __________."),
  [], {"value": 6, "tolerance": 0},
  p(img(58, 11, (170, 480, 500, 680), "testosterone with its six asymmetric carbons marked by asterisks: the two carbons bearing the angular methyl groups, the carbon bearing OH, and three ring-junction carbons"),
    "Total number of unsymmetrical carbon = 6"))

q(59, "Coordination Compounds",
  p(r"The spin only magnetic moment of \(\mathrm{[Mn(H_2O)_6]^{2+}}\) complexes is _____ B.M. (Nearest integer)",
    "(Given : Atomic no. of Mn is 25)"),
  [], {"value": 6, "tolerance": 0},
  None)

q(60, "Chemical Kinetics",
  p(r"A \(\rightarrow\) B",
    "The above reaction is of zero order. Half life of this reaction is 50 min. The time taken for the concentration of A to reduce to one-fourth of its initial value is _____ min. (Nearest integer)"),
  [], {"value": 75, "tolerance": 0},
  p("Zero order", r"\(t_{1/2} = 50\)", r"\(t_{3/4} = 1.5\, t_{1/2} = 75\)."))

paper.save()
