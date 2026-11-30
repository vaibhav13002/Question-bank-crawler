"""26 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-26-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"A commercially sold conc. HCl is 35% HCl by mass. If the density of this commercial acid is 1.46 g/mL, the molarity of this solution is :",
    r"(Atomic mass : Cl = 35.5 amu, H = 1 amu)"),
  opts("10.2 M", "12.5 M", "14.0 M", "18.2 M"),
  ["C"],
  p(r"\(M = \dfrac{(w/w\%) \cdot d \cdot 10}{(MM)_{\text{solute}}}\)",
    r"\(M = \dfrac{35 \times 1.46 \times 10}{36.5} = 14.0\ M\)"))

q(2, "States of Matter",
  p(r"An evacuated glass vessel weighs 40.0 g when empty, 135.0 g when filled with a liquid of density 0.95 g mL\(^{-1}\) and 40.5 g when filled with an ideal gas at 0.82 atm at 250 K. The molar mass of the gas in g mol\(^{-1}\) is :",
    r"(Given : R = 0.082 L atm K\(^{-1}\) mol\(^{-1}\))"),
  opts("35", "50", "75", "125"),
  ["D"],
  p(r"Weight of gas = 40.5 \(-\) 40 = 0.5 g",
    r"Mass of liquid = 135.5 \(-\) 40 = 95 g.",
    r"Volume of glass vessel = \(\dfrac{95.0\ g}{0.95\ g/ml} = 100\) ml.",
    r"\(\therefore\ PV = \left(\dfrac{W}{M}\right)RT\)",
    r"\((0.82\ \text{atm})(100 \times 10^{-3}) = \left(\dfrac{0.5}{M}\right)(0.0821)(250)\)",
    r"\(M = 125\) g/mol"),
  note="The solution uses R = 0.0821 although the question gives R = 0.082.")

at(3)

q(3, "Structure of Atom",
  p(r"If the radius of the 3\(^{\text{rd}}\) Bohr's orbit of hydrogen atom is \(r_3\) and the radius of 4\(^{\text{th}}\) Bohr's orbit is \(r_4\). Then :"),
  opts(r"\(r_4 = \dfrac{9}{16}r_3\)", r"\(r_4 = \dfrac{16}{9}r_3\)", r"\(r_4 = \dfrac{3}{4}r_3\)", r"\(r_4 = \dfrac{4}{3}r_3\)"),
  ["B"],
  p(r"\(r_{n,z} = 0.529\,\dfrac{n^2}{Z}\) Å",
    r"\(r_{3,H} = 0.529 \times \dfrac{9}{1}\) Å",
    r"\(r_{4,H} = 0.529 \times \dfrac{16}{1}\) Å",
    r"\(\therefore\ \dfrac{r_3}{r_4} = \dfrac{9}{16}\)",
    r"\(r_4 = \dfrac{16}{9}r_3\)"))

q(4, "Chemical Bonding and Molecular Structure",
  p(r"Consider the ions/molecule",
    r"\(\mathrm{O_2^+,\ O_2,\ O_2^-,\ O_2^{2-}}\)",
    r"For increasing bond order the correct option is :"),
  opts(r"\(\mathrm{O_2^{2-} \lt O_2^- \lt O_2 \lt O_2^+}\)",
       r"\(\mathrm{O_2^- \lt O_2^{2-} \lt O_2 \lt O_2^+}\)",
       r"\(\mathrm{O_2^- \lt O_2^{2-} \lt O_2^+ \lt O_2}\)",
       r"\(\mathrm{O_2^- \lt O_2^+ \lt O_2^{2-} \lt O_2}\)"),
  ["A"],
  p(r"<table><tr><td>Species</td><td>\(\mathrm{O_2^{2+}}\)</td><td>\(\mathrm{O_2^+}\)</td><td>\(\mathrm{O_2}\)</td><td>\(\mathrm{O_2^-}\)</td><td>\(\mathrm{O_2^{2-}}\)</td></tr>"
    r"<tr><td>No. of \(e^-\)</td><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td></tr>"
    r"<tr><td>Bond order</td><td>3</td><td>2.5</td><td>2</td><td>1.5</td><td>1</td></tr></table>"))

at(4)

q(5, "Electrochemistry",
  p(r"The \(\left(\dfrac{\partial E}{\partial T}\right)_P\) of different types of half cells are as follows :",
    r"<table><tr><td>A</td><td>B</td><td>C</td><td>D</td></tr>"
    r"<tr><td>\(1 \times 10^{-4}\)</td><td>\(2 \times 10^{-4}\)</td><td>\(0.1 \times 10^{-4}\)</td><td>\(0.2 \times 10^{-4}\)</td></tr></table>",
    r"(Where E is the electromotive force)",
    r"Which of the above half cells would be preferred to be used as reference electrode"),
  opts("A", "B", "C", "D"),
  ["C"],
  p(r"Metal which have lower value of \(\left(\dfrac{dE}{dT}\right)_P\) is best used for standard or reference half electrode."))

q(6, "The p-Block Elements",
  p(r"Choose the correct stability order of group 13 elements in their \(+1\) oxidation state."),
  opts(r"Al \(\lt\) Ga \(\lt\) In \(\lt\) Tl", r"Tl \(\lt\) In \(\lt\) Ga \(\lt\) Al",
       r"Al \(\lt\) Ga \(\lt\) Tl \(\lt\) In", r"Al \(\lt\) Tl \(\lt\) Ga \(\lt\) In"),
  ["A"],
  p("In boron family as we move down the group, stability of +1 state increase due to inert pair effect"))

q(7, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> According to the Ellingham diagram, any metal oxide with higher \(\Delta G^\circ\) is more stable than the one with lower \(\Delta G^\circ\).",
    r"<strong>Statement II :</strong> The metal involved in the formation of oxide placed lower in the Ellingham diagram can reduce the oxide of a metal placed higher in the diagram.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["D"],
  p(r"\(\rightarrow\) Higher value of \(\Delta G\) like HgO, \(\mathrm{Ag_2O}\) are less stable.",
    r"\(\rightarrow\) In Ellingham diagram lower situated metals is more reactive, it can reduce higher metal oxide."))

at(5)

q(8, "The p-Block Elements",
  p(r"Consider the following reaction :",
    r"\(\mathrm{2HSO_4^-(aq) \xrightarrow[(2)\ Hydrolysis]{(1)\ Electrolysis} 2HSO_4^- + 2H^+ + A}\)",
    r"The dihedral angle in product <strong>A</strong> in its solid phase at 110 K is :"),
  opts(r"\(104^\circ\)", r"\(111.5^\circ\)", r"\(90.2^\circ\)", r"\(111.0^\circ\)"),
  ["C"],
  p("Peroxodisulphate, obtained by electrolytic oxidation of acidified sulphate solutions at high current density, on hydrolysis yields hydrogen peroxide.",
    r"\(\mathrm{2HSO_4^-(aq) \xrightarrow{Electrolysis} HO_3SOOSO_3H(aq) \xrightarrow{Hydrolysis} 2HSO_4^-(aq) + 2H^+(aq) + H_2O_2(aq)}\)",
    img(8, 5, (470, 685, 800, 940), "solid-phase structure of hydrogen peroxide drawn as two planes: O-O 145.8 pm, O-H 98.8 pm, O-O-H angle 101.9 degrees, dihedral angle 90.2 degrees; labelled Solid phase", level=215)))

q(9, "The s-Block Elements",
  p("The correct order of melting point is :"),
  opts(r"Be \(\gt\) Mg \(\gt\) Ca \(\gt\) Sr", r"Sr \(\gt\) Ca \(\gt\) Mg \(\gt\) Be",
       r"Be \(\gt\) Ca \(\gt\) Mg \(\gt\) Sr", r"Be \(\gt\) Ca \(\gt\) Sr \(\gt\) Mg"),
  ["D"],
  p(r"<table><tr><td>Property</td><td>Beryllium Be</td><td>Magnesium Mg</td><td>Calcium Ca</td><td>Strontium Sr</td><td>Barium Ba</td><td>Radium Ra</td></tr>"
    r"<tr><td>m.p. / K</td><td>1560</td><td>924</td><td>1124</td><td>1062</td><td>1002</td><td>973</td></tr></table>"))

at(6)

q(10, "The p-Block Elements",
  p("The correct order of melting points of hydrides of group 16 elements is :"),
  opts(r"\(\mathrm{H_2S \lt H_2Se \lt H_2Te \lt H_2O}\)", r"\(\mathrm{H_2O \lt H_2S \lt H_2Se \lt H_2Te}\)",
       r"\(\mathrm{H_2S \lt H_2Te \lt H_2Se \lt H_2O}\)", r"\(\mathrm{H_2Se \lt H_2S \lt H_2Te \lt H_2O}\)"),
  ["A"],
  p(r"In general molar mass \(\uparrow\), MP \(\uparrow\) but in \(\mathrm{H_2O}\) due to H-bonding, it is maximum among the following:",
    r"<table><tr><td>Property</td><td>\(\mathrm{H_2O}\)</td><td>\(\mathrm{H_2S}\)</td><td>\(\mathrm{H_2Se}\)</td><td>\(\mathrm{H_2Te}\)</td></tr>"
    r"<tr><td>m.p. / K</td><td>273</td><td>188</td><td>208</td><td>222</td></tr></table>"))

q(11, "The p-Block Elements",
  p(r"Consider the following reaction :",
    r"\(\mathrm{A + alkali \rightarrow B}\) (Major Product)",
    r"If B is an oxoacid of phosphorus with no P-H bond, then A is :"),
  opts(r"White \(\mathrm{P_4}\)", r"Red \(\mathrm{P_4}\)", r"\(\mathrm{P_2O_3}\)", r"\(\mathrm{H_3PO_3}\)"),
  ["B"],
  p(r"Red P on reaction with alkali gives hypophosphoric acid (\(\mathrm{H_4P_2O_6}\))",
    img(11, 6, (240, 895, 570, 1085), "structure of hypophosphoric acid, H4P2O6: two phosphorus atoms joined by a P-P bond, each carrying one =O and two OH groups", level=215)))

q(12, "Environmental Chemistry",
  p("Polar stratospheric clouds facilitate the formation of :"),
  opts(r"\(\mathrm{ClONO_2}\)", "HOCl", "ClO", r"\(\mathrm{CH_4}\)"),
  ["B"],
  p(r"On the surface of polar stratospheric clouds, chlorine nitrate is hydrolysed to hypochlorous acid: \(\mathrm{ClONO_2 + H_2O \to HOCl + HNO_3}\) (and \(\mathrm{ClONO_2 + HCl \to Cl_2 + HNO_3}\)).",
    "Polar stratospheric clouds (PSCs) surfaces act as catalysts that convert more benign forms of human-made chlorine into active free radicals (for example ClO, chlorine monoxide). During the return of spring sunlight these radicals destroy many ozone molecules in a series of chain reactions."),
  key="Verified on review (NTA key as quoted by Resonance: option 2; Resonance: option 3)",
  note="Resonance's own answer was C (ClO). What the cloud surfaces help form is HOCl: chlorine nitrate is hydrolysed on them to hypochlorous acid (NCERT), and ClO forms only later when sunlight splits HOCl and Cl2. So B, NTA's answer, is right; a line on this has been added before the printed working.")

at(7)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> In 'Lassaigne's Test', when both nitrogen and sulphur are present in an organic compound, sodium thiocyanate is formed.",
    r"<strong>Statement II :</strong> If both nitrogen and sulphur are present in an organic compound, then the excess of sodium used in sodium fusion will decompose the sodium thiocyanate formed to give NaCN and \(\mathrm{Na_2S}\).",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["A"],
  p("Both statement-I & II are correct.",
    r"(In case, nitrogen and sulphur both are present in an organic compound, then sodium thiocyanate (Blood red colour) is formed with neutral \(\mathrm{FeCl_3}\).",
    r"\(\mathrm{Na + C + N + S \longrightarrow NaSCN}\)",
    r"\(\mathrm{Neutral\ FeCl_3 + NaSCN \longrightarrow Fe(SCN)_3}\) (Blood red)",
    r"If Na is taken in excess, it destroy \(\mathrm{SCN^-}\) and form \(\mathrm{Na_2S}\) and NaCN."))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"\(\mathrm{(C_7H_5O_2)_2 \xrightarrow{h\nu} [X] \rightarrow 2\dot{C}_6H_5 + 2CO_2}\)",
    "Consider the above reaction and identify the intermediate 'X'"),
  opts(img(14, 7, (195, 1062, 335, 1125), "option A: benzoyl cation, C6H5-C(=O) with a positive charge on carbon", level=215),
       img(14, 7, (195, 1135, 340, 1198), "option B: benzoate anion, C6H5-C(=O)-O with a negative charge on oxygen", level=215),
       img(14, 7, (195, 1205, 335, 1268), "option C: C6H5-C(=O)-O with two lone pairs on oxygen and no charge or radical dot shown", level=215),
       img(14, 7, (195, 1275, 340, 1338), "option D: benzoyloxy radical, C6H5-C(=O)-O with two lone pairs and an unpaired electron dot on oxygen", level=215)),
  ["D"],
  p(r"Benzoate radical " + img(14, 8, (335, 118, 452, 200), "the benzoyloxy radical C6H5-C(=O)-O with an unpaired electron on oxygen", level=215) + " is formed as intermediate."))

at(8)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(15, 8, (240, 235, 950, 385), "a cyclic 1,4-di-Grignard reagent, BrMg-CH2CH2CH2CH2-MgBr drawn as a chain with MgBr at each end, plus pentane-2,4-dione CH3-CO-CH2-CO-CH3, giving A and then with H2O the major product B", level=215),
    "Consider the above reaction sequence and identify the product <strong>B</strong>."),
  opts(img(15, 8, (195, 430, 430, 595), "option A: cyclopentane ring with a CH3 and OH on two 1,3-related carbons (1,3-dimethylcyclopentane-1,3-diol)", level=215),
       img(15, 8, (195, 600, 300, 795), "option B: cyclohexane-1,4-diol", level=215),
       img(15, 8, (195, 800, 370, 945), "option C: cyclopentane with two CH3 groups and two OH groups on ring carbons", level=215),
       img(15, 8, (195, 950, 370, 1050), "option D: cyclopentane-1,3-dione with two CH3 groups on the other ring carbons", level=215)),
  ["A"],
  p(img(15, 8, (170, 1095, 800, 1180), "pentane-2,4-dione R-CO-CH2-CO-R reacts with the di-Grignard BrMg-CH2-CH2-MgBr (as printed), then H3O+ gives a cyclopentane ring bearing OH and CH3 on two carbons, 1,3-dimethylcyclopentane-1,3-diol", level=215)))

at(9)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which will have the highest enol content ?"),
  opts(img(16, 9, (195, 150, 340, 300), "option A: cyclohexane-1,2-dione", level=215),
       img(16, 9, (195, 300, 340, 455), "option B: cyclohexane-1,3-dione", level=215),
       img(16, 9, (195, 455, 380, 610), "option C: cyclohexane-1,3,5-trione", level=215),
       img(16, 9, (195, 615, 300, 810), "option D: cyclohexane-1,4-dione", level=215)),
  ["C"],
  p(r"Enol form of (4) " + img(16, 9, (321, 860, 435, 970), "cyclohexane-1,3,5-trione", level=215)
    + " is more stable due to formation of aromatic " + img(16, 9, (825, 860, 968, 970), "benzene-1,3,5-triol, a benzene ring with OH at positions 1, 3 and 5", level=215) + " benzene-1,3,5-triol."),
  note="The solution refers to the compound as (4), but it is the structure in option C (cyclohexane-1,3,5-trione).")

q(17, "Amines",
  p("Among the following structures, which will show the most stable enamine formation ?",
    r"(Where Me is \(-\mathrm{CH_3}\))"),
  opts(img(17, 9, (198, 1140, 420, 1305), "option A: a proline-type ring (piperidine-2-carboxylic acid with COOH on a wedge bond) with N attached to a C(Me)=CH-OMe group, OMe pointing down", level=215),
       img(17, 10, (198, 115, 420, 232), "option B: piperidine-2-carboxylic acid with N attached to a C(Me)=CH-OMe group, Me and OMe on the same side", level=215),
       img(17, 10, (198, 235, 420, 385), "option C: piperidine-2-carboxylic acid with N attached to a C(Me)=CH-OMe group, with Me and OMe on opposite sides of the double bond", level=215),
       img(17, 10, (198, 390, 425, 500), "option D: piperidine-2-carboxylic acid with N attached to a C(Me)=CH-OMe group drawn as MeO-CH=C(Me)-N", level=215)),
  ["C"],
  p("Enamine form is more stable due to intramolecular hydrogen bonding."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option B)",
  note="Still open: NTA's key is C and Resonance's own answer is B, and the only printed reasoning ('enamine form is more stable due to intramolecular hydrogen bonding') does not say which drawing allows it; the four stereo drawings (pages 9-10) are too ambiguous to settle it with confidence. Check the NTA final key for 26 Jun 2022 Shift 1 Chemistry Q17 and set the answer to it (C is kept for now).")

at(10)

q(18, "Polymers",
  p("Which of the following sets are <strong>correct</strong> regarding polymers",
    "(A) Copolymer : Buna-S", "(B) Condensation polymer : Nylon-6,6", "(C) Fibres : Nylon-6,6",
    "(D) Thermosetting polymer : Terylene", "(E) Homopolymer : Buna-N",
    "Choose the <strong>correct</strong> answer from given options below :"),
  opts("(A), (B) and (C) are correct", "(B), (C) and (D) are correct", "(A), (C) and (E) are correct", "(A), (B) and (D) are correct"),
  ["A"],
  p("It is fact."),
  note="The question line is cut off at the end in the source (\"regarding polyme\"); completed as \"regarding polymers\".")

q(19, "Chemistry in Everyday Life",
  p("A chemical which stimulates the secretion of pepsin is :"),
  opts("Anti histamine", "Cimetidine", "Histamine", "Zantac"),
  ["C"],
  p("Excess of acidity (pepsin in stomach) is due to release of excess of histamine. Therefore modern synthetic drugs are antihistamines for the treatment of gastic ulcers by blocking the acid release action of histamine."))

at(11)

q(20, "Practical Chemistry",
  p(r"Which statement is <strong>not</strong> true with respect to nitrate ion test ?"),
  opts("A dark brown ring is formed at the junction of two solutions.",
       "Ring is formed due to nitroferrous sulphate complex.",
       r"The brown complex is \(\mathrm{[Fe(H_2O)_5(NO)]SO_4}\).",
       r"Heating the nitrate salt with conc. \(\mathrm{H_2SO_4}\), light brown fumes are evolved."),
  ["B"],
  p(r"<strong>Brown ring test :</strong> When a freshly prepared saturated solution of iron (II) sulphate is added to nitrate solution and then concentrated \(\mathrm{H_2SO_4}\) is added slowly from the side of the test tube, a <strong>brown ring</strong> is obtained at the junction of two layers.",
    img(20, 11, (520, 585, 760, 765), "a test tube held in a hand, tilted, with conc. H2SO4 being poured in from a bottle at the top; the brown ring is labelled at the junction of the two layers near the bottom of the tube", level=215),
    r"\(\mathrm{NaNO_3 + H_2SO_4 \longrightarrow NaHSO_4 + HNO_3}\)",
    r"\(\mathrm{6FeSO_4 + 2HNO_3 + 3H_2SO_4 \longrightarrow 3Fe_2(SO_4)_3 + 2NO + 4H_2O}\)",
    r"or \(\mathrm{2NO_3^- + 4H_2SO_4 + 6Fe^{2+} \longrightarrow 6Fe^{3+} + 2NO\uparrow + 4SO_4^{2-} + 4H_2O}\).",
    r"\(\mathrm{Fe^{2+} + NO\uparrow + 5H_2O \longrightarrow [Fe^I(H_2O)_5NO^+]^{2+}}\) (brown ring)."))

q(21, "Thermodynamics",
  p(r"For complete combustion of methanol",
    r"\(\mathrm{CH_3OH(l) + \dfrac{3}{2}O_2(g) \rightarrow CO_2(g) + 2H_2O(l)}\)",
    r"the amount of heat produced as measured by bomb calorimeter is 726 kJ mol\(^{-1}\) at 27\(^\circ\)C. The enthalpy of combustion for the reaction is \(-x\) kJ mol\(^{-1}\), where \(x\) is ________. (Nearest integer)",
    r"(Given : R = 8.3 J K\(^{-1}\) mol\(^{-1}\))"),
  [],
  {"value": 727, "tolerance": 0},
  p(r"\(\mathrm{CH_3OH(\ell) + \dfrac{3}{2}O_2(g) \rightarrow CO_2(g) + 2H_2O(\ell)}\).",
    r"For chemical reaction : \(\Delta H = \Delta U + \Delta n_{(g)}RT\)",
    r"\(\Delta H = -726 + (-1/2)\,8.314 \times 10^{-3} \times 300\)",
    r"\(= -727.245\) kJ/mole",
    r"\(\therefore\ x = 727\)"))

at(12)

q(22, "Solutions",
  p(r"A 0.5 percent solution of potassium chloride was found to freeze at \(-0.24^\circ\)C. The percentage dissociation of potassium chloride is ________. (Nearest integer)",
    r"(Molal depression constant for water is 1.80 K kg mol\(^{-1}\) and molar mass of KCl is 74.6 g mol\(^{-1}\))"),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\(\Delta T_f = iK_f m\)",
    r"\(0.24 = i \times 1.80\left[\dfrac{0.5 \times 1000}{74.6 \times 99.5}\right]\)",
    r"\(i = 1.979\)",
    r"\(i = (1 + (n - 1)\alpha)\); \(n = 2\) for KCl",
    r"so, \(1.979 = 1 + \alpha\); \(\alpha = 0.979 \approx 98\%\)"))

q(23, "Equilibrium",
  p(r"50 mL of 0.1 M \(\mathrm{CH_3COOH}\) is being titrated against 0.1 M NaOH. When 25 mL of NaOH has been added, the pH of the solution will be ________ \(\times 10^{-2}\). (Nearest integer)",
    r"(Given : \(pK_a\) (\(\mathrm{CH_3COOH}\)) = 4.76",
    r"log 2 = 0.30", r"log 3 = 0.48", r"log 5 = 0.69", r"log 7 = 0.84", r"log 11 = 1.04)"),
  [],
  {"value": 476, "tolerance": 0},
  p(r"\(\mathrm{CH_3COOH(aq) + NaOH(aq) \rightarrow CH_3COONa(aq) + H_2O(\ell)}\)",
    r"milli moles: 5, 2.5",
    r"After reaction, milli moles: 2.5, \(-\), 2.5",
    r"Resultant solution is acidic buffer solution with same concentration of acid and salts. So, pH of solution \(= pK_a = 4.76 = 476 \times 10^{-2}\)."))

q(24, "Chemical Kinetics",
  p(r"A flask is filled with equal moles of A and B. The half lives of A and B are 100 s and 50 s respectively and are independent of the initial concentration. The time required for the concentration of A to be four times that of B is ________ s.",
    r"(Given : \(\ln 2 = 0.693\))"),
  [],
  {"value": 200, "tolerance": 0},
  p(r"For first order reaction \(k = \dfrac{0.693}{t_{1/2}}\)",
    r"\([A] = 4[B]\)",
    r"\([A]_0\,e^{-k_A t} = 4[B]_0\,e^{-k_B t}\)",
    r"\(\therefore\) as \([A]_0 = [B]_0\); \(e^{-k_A t} = 4e^{-k_B t}\)",
    r"\(-k_A t = \ln 4 - k_B t\)",
    r"\(\therefore\ t(k_B - k_A) = 2\,\ln 2\)",
    r"\(t = \dfrac{2 \times 0.693}{\left(\dfrac{0.693}{50} - \dfrac{0.693}{100}\right)} = \dfrac{2 \times 100}{2 - 1} = 200\) sec."))

at(13)

q(25, "Surface Chemistry",
  p(r"2.0 g of \(\mathrm{H_2}\) gas is adsorbed on 2.5 g of platinum powder at 300 K and 1 bar pressure. The volume of the gas adsorbed per gram of the adsorbent is ________ mL.",
    r"(Given : R = 0.083 L bar K\(^{-1}\) mol\(^{-1}\))"),
  [],
  {"value": 9960, "tolerance": 0},
  p(r"\(V_{H_2}(g) = \left(\dfrac{2}{2}\right)\dfrac{(0.083)300}{1} = 24.9\) L",
    r"\(\therefore\) Volume of \(\mathrm{H_2(g)}\) adsorbed on 2.5 Pt = 24.9 L",
    r"\(\therefore\) Volume of \(\mathrm{H_2(g)}\) adsorbed on 1 g Pt = \(\dfrac{24.9}{2.5} = 9.96\) L = 9960 ml"))

q(26, "The d- and f-Block Elements",
  p(r"The spin-only magnetic moment value of the most basic oxide of vanadium among \(\mathrm{V_2O_3}\), \(\mathrm{V_2O_4}\) and \(\mathrm{V_2O_5}\) is ________ B.M. (Nearest integer)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\rightarrow\) \(\mathrm{V_2O_3}\) (\(\mathrm{V^{+3}}\)) is most basic oxide amongs the following",
    r"\(\rightarrow\) Total no. of unpaired electrons in \(\mathrm{V^{3+}}\) is \(n = 2\).",
    r"\(_{23}\mathrm{V^{+3}} = [\mathrm{Ar}]3d^2\)",
    r"\(\rightarrow \sqrt{n(n+2)}\) or \(\sqrt{8} = 2.87\) BM \(\approx 3\)"))

q(27, "Coordination Compounds",
  p(r"The spin-only magnetic moment value of an octahedral complex among \(\mathrm{CoCl_3 \cdot 4NH_3}\), \(\mathrm{NiCl_2 \cdot 6H_2O}\) and \(\mathrm{PtCl_4 \cdot 2HCl}\), which upon reaction with excess of \(\mathrm{AgNO_3}\) gives 2 moles of AgCl is ________ B.M. (Nearest Integer)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"(I) \(\mathrm{H_2[PtCl_6]}\) \(\rightarrow\) no ppt with \(\mathrm{AgNO_3}\); \(\mathrm{Pt^{+4}}\), CN = 6",
    r"(II) \(\mathrm{[Ni(H_2O)_6]Cl_2 \xrightarrow[excess]{AgNO_3} 2}\) mole of AgCl \(\downarrow\), \(\mathrm{Ni^{+2}}\), CN = 6, \(n = 2\), \(\mu_m = \sqrt{n(n+2)}\) BM \(= \sqrt{8} = 2.82\) BM \(\sim 3\)",
    "Aqua complexes, generally have CN = 6",
    r"(III) \(\mathrm{[CoCl_2(NH_3)_4]Cl \xrightarrow[excess]{AgNO_3}}\) 1 Mole of AgCl \(\downarrow\), \(\mathrm{Co^{+3}}\), CN = 6"))

at(14)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"On complete combustion 0.30 g of an organic compound gave 0.20 g of carbon dioxide and 0.10 g of water. The percentage of carbon in the given organic compound is ________. (Nearest Integer)"),
  [],
  {"value": 18, "tolerance": 0},
  p(r"Moles of \(\mathrm{CO_2} = \dfrac{0.2}{44}\)",
    r"Moles of carbon \(= \dfrac{0.2}{44}\)",
    r"Weight of carbon \(= \dfrac{0.2}{44} \times 12\) g",
    r"% of carbon \(= \dfrac{0.2}{44} \times 12 \times \dfrac{100}{0.3} = 18.11\)"))

q(29, "Alcohols, Phenols and Ethers",
  p(r"Compound 'P' on nitration with dil. \(\mathrm{HNO_3}\) yields two isomers (A) and (B). These isomers can be separated by steam distillation. Isomers (A) and (B) show the intramolecular and intermolecular hydrogen bonding respectively. Compound (P) on reaction with conc. \(\mathrm{HNO_3}\) yields a yellow compound 'C', a strong acid. The number of oxygen atoms is present in compound 'C' ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(img(29, 14, (175, 860, 700, 1200), "phenol (A) reacts with dilute HNO3 to give 2-nitrophenol (P) and 4-nitrophenol (Q), and with conc. HNO3 to give 2,4,6-trinitrophenol, picric acid", level=215)),
  note="The solution's scheme labels the starting phenol A and the two nitrophenols P and Q, whereas the question calls the starting compound P and the isomers A and B.")

q(30, "Biomolecules",
  p(r"The number of oxygens present in a nucleotide formed from a base, that is present only in RNA is ________."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(30, 15, (180, 115, 520, 495), "uridine 5'-monophosphate: uracil (C=O at positions 2 and 4, NH at 3) attached through N-1 to C-1' of a ribose ring carrying OH at 2' and 3', with a phosphate group on the 5' CH2", level=215),
    "Nucleotide with uracile base present in RNA."))

paper.save()
