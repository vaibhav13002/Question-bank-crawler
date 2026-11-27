"""22 Jan 2026 Shift 1, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 26-35)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(51, "Coordination Compounds",
  p(r"Consider the transition metal ions \(\mathrm{Mn^{3+}, Cr^{3+}, Fe^{3+}}\) and \(\mathrm{Co^{3+}}\) and all form low spin octahedral complexes. The correct decreasing order of unpaired electrons in their respective d-orbitals of the complexes is"),
  opts(r"\(\mathrm{Cr^{3+} > Fe^{3+} > Co^{3+} > Mn^{3+}}\)", r"\(\mathrm{Mn^{3+} > Fe^{3+} > Co^{3+} > Cr^{3+}}\)",
       r"\(\mathrm{Fe^{3+} > Co^{3+} > Mn^{3+} > Cr^{3+}}\)", r"\(\mathrm{Cr^{3+} > Mn^{3+} > Fe^{3+} > Co^{3+}}\)"),
  ["D"],
  p(r"\(\mathrm{Co^{3+}} \rightarrow 3d^6 \Rightarrow t_{2g}^{2,2,2}e_g^{0,0}\), unpaired electron = 0",
    r"\(\mathrm{Fe^{3+}} \rightarrow 3d^5 \Rightarrow t_{2g}^{2,2,1}e_g^{0,0}\), unpaired electron = 1",
    r"\(\mathrm{Cr^{3+}} \rightarrow 3d^3 \Rightarrow t_{2g}^{1,1,1}e_g^{0,0}\), unpaired electron = 3",
    r"\(\mathrm{Mn^{3+}} \rightarrow 3d^4 \Rightarrow t_{2g}^{2,1,1}e_g^{0,0}\), unpaired electron = 2"))

q(52, "Chemical Bonding and Molecular Structure",
  p(r"The formal charges on the atoms marked as (1) to (4) in the Lewis representation of \(\mathrm{HNO_3}\) molecule respectively are",
    img(52, 26, (525, 796, 697, 947), "Lewis structure of HNO3 with atoms marked 1 (O of OH), 2 (N), 3 (double-bonded O), 4 (single-bonded O)")),
  opts("+1, 0, 0, &ndash;1", "0, &ndash;1, 0, +1", "0, +1, 0, &ndash;1", "0, 0, &ndash;1, +1"),
  ["C"],
  p(r"Consider the structure of \(\mathrm{HNO_3}\)",
    img(52, 26, (260, 1063, 442, 1222), "HNO3 with atoms 1 to 4 marked"),
    "1 :- 0", "2 :- (+1)", "3 :- 0", "4 :- (&ndash;1)",
    r"Formal charge = valence e's &ndash; non bonding e's &ndash; \(\left(\frac{\text{bonding electrons}}{2}\right)\)"),
  note="Corrected source typos: 'formal changes' (charges) and 'HnO3' (HNO3).")

at(27)

q(53, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : Phenol on treatment with \(\mathrm{CHCl_3}\)/ aq. KOH under refluxing condition, followed by acidification produces <em>p</em>-hydroxy benzaldehyde as the major product and <em>o</em>-hydroxy benzaldehyde as the minor product.",
    "<strong>Statement II</strong> : The mixture of <em>p</em>-hydroxybenzaldehyde and <em>o</em>-hydroxybenzaldehyde can be easily separated through steam distillation.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["D"],
  p(img(53, 27, (395, 493, 832, 664), "phenol with CHCl3/KOH then H+ gives o-hydroxybenzaldehyde (major) and p-hydroxybenzaldehyde (minor)"),
    "(can be separated by steam distillation)"),
  note="Corrected source spelling 'benzladehyde'.")

q(54, "Structure of Atom",
  p(r"The energy required by electrons, present in the first Bohr orbit of hydrogen atom to be excited to second Bohr orbit is ______ \(\text{J mol}^{-1}\).",
    r"Given : \(R_H = 2.18 \times 10^{-11}\) ergs."),
  opts(r"\(1.635 \times 10^{-18}\)", r"\(9.835 \times 10^{5}\)", r"\(9.835 \times 10^{12}\)", r"\(1.635 \times 10^{-11}\)"),
  ["B"],
  p(r"\(E_n = -R_H \times \frac{Z^2}{n^2}\)",
    r"\(\Delta E = 2.18 \times 10^{-11} \times 10^{-7} \times 1^2\left[\frac{1}{1^2} - \frac{1}{2^2}\right] = 1.635 \times 10^{-18}\) Joule/atom",
    r"\(= 1.635 \times 10^{-18} \times 6.02 \times 10^{23}\) Joule/mole \(= 9.835 \times 10^{5}\) Joule/mole"))

q(55, "The p-Block Elements",
  p(r"A 'p'-block element (E) and hydrogen form a binary cation \(\left(\mathrm{EH_x}\right)^+\), while \(\mathrm{EH_3}\) on treatment with \(\mathrm{K_2HgI_4}\) in alkaline medium gives a precipitate of basic mercury(II)amido-iodine. Given below are first ionisation enthalpy values (\(\text{kJ mol}^{-1}\)) for first element each from group 13, 14, 15 and 16. Identify the correct first ionisation enthalpy value for element E."),
  opts("1312", "1086", "1402", "801"),
  ["C"],
  p(r"Element E is N, the species is \(\mathrm{NH_4^+}\), among B, C, N and O, N has highest first ionization energy."))

at(28)

q(56, "Some Basic Concepts of Chemistry",
  p("In the reaction,",
    r"\(\mathrm{2Al(s) + 6HCl(aq) \rightarrow 2Al^{3+}(aq) + 6Cl^-(aq) + 3H_2(g)}\)"),
  opts(r"11.2 L \(\mathrm{H_{2(g)}}\) at STP is produced for every mole of HCl consumed.",
       r"67.2 L \(\mathrm{H_{2(g)}}\) at STP is produced for every mole of Al that reacts.",
       r"12 L \(\mathrm{HCl_{(aq)}}\) is consumed for every 6 L \(\mathrm{H_{2(g)}}\) produced.",
       r"33.6 L \(\mathrm{H_{2(g)}}\) is produced regardless of temperature and pressure for every mole of Al that reacts."),
  ["A"],
  p(r"\(\mathrm{2Al(s) + 6HCl(aq) \rightarrow 2Al^{3+}(aq) + 6Cl^-(aq) + 3H_2(g)}\)",
    r"Mole of \(\mathrm{H_2}\) produced \(= \frac{1}{2} \times\) mole of HCl used \(= \frac{3}{2} \times\) mole of Al used",
    r"So 1 mole HCl gives 0.5 mole \(\mathrm{H_2}\) = 11.2 L at STP."),
  note="Corrected source errors in the working: it writes moles of H2 = 2 × moles of HCl and = 2/3 × moles of Al, where 1/2 and 3/2 are right; the last line is added.")

q(57, "Solutions",
  p(r"Consider a solution of \(\mathrm{CO_2(g)}\) dissolved in water in a closed container.",
    r"Which one of the following plots correctly represents variation of log (partial pressure of \(\mathrm{CO_2}\) in vapour phase above water) [y-axis] with log (mole fraction of \(\mathrm{CO_2}\) in water) [x-axis] at \(25^\circ\)C ?"),
  [{"label": "A", "body": img(57, 28, (222, 573, 362, 724), "graph 1: falling straight line")},
   {"label": "B", "body": img(57, 28, (434, 573, 577, 724), "graph 2: rising straight line through the origin")},
   {"label": "C", "body": img(57, 28, (652, 573, 792, 724), "graph 3: rising straight line with a positive intercept on the y-axis")},
   {"label": "D", "body": img(57, 28, (866, 573, 1010, 724), "graph 4: horizontal line")}],
  ["C"],
  p("From Henry's law :",
    r"\(P(g) = K_H \cdot X(g)\)",
    r"\(\log P(g) = \log K_H + \log X(g)\)"))

q(58, "The d- and f-Block Elements",
  p(r"A first row transition metal (M) does not liberate \(\mathrm{H_2}\) gas from dilute HCl. 1 mol of aqueous solution of \(\mathrm{MSO_4}\) is treated with excess of aqueous KCN and then \(\mathrm{H_2S(g)}\) is passed through the solution. The amount of MS (metal sulphide) formed from the above reaction is ______ mol."),
  opts("2", "1", "3", "0"),
  ["D"],
  p(r"Cu \(\xrightarrow{\text{dil. HCl}}\) no reaction",
    r"\(\mathrm{CuSO_4 \xrightarrow{KCN} [Cu(CN)_4]^{3-}}\) (perfect complex) \(\xrightarrow{\mathrm{H_2S}}\) no sulphide ppt"))

q(59, "Haloalkanes and Haloarenes",
  p(r"The correct order of reactivity of \(\mathrm{CH_3Br}\) in methanol with the following nucleophiles is \(\mathrm{F^-, I^-, C_2H_5O^-}\) and \(\mathrm{C_6H_5O^-}\)"),
  opts(r"\(\mathrm{I^- > C_6H_5O^- > F^- > C_2H_5O^-}\)", r"\(\mathrm{I^- > C_2H_5O^- > C_6H_5O^- > F^-}\)",
       r"\(\mathrm{I^- > C_2H_5O^- > F^- > C_6H_5O^-}\)", r"\(\mathrm{I^- > F^- > C_6H_5O^- > C_2H_5O^-}\)"),
  ["B"],
  p("Order of nucleophilicity :",
    r"\(\mathrm{I^\ominus > C_2H_5O^\ominus > PhO^\ominus > F^\ominus}\)"))

at(29)

q(60, "Thermodynamics",
  p("Match the <strong>LIST-I</strong> with <strong>LIST-II</strong>",
    r"<table><tr><th></th><th>List-I<br>Thermodynamic Process</th><th></th><th>List-II<br>Magnitude in kJ</th></tr>"
    r"<tr><td>A.</td><td>Work done in reversible, isothermal expansion of 2 mol of ideal gas from 2 \(\text{dm}^3\) to 20 \(\text{dm}^3\) at 300 K.</td><td>I.</td><td>4</td></tr>"
    r"<tr><td>B.</td><td>Work done in irreversible isothermal expansion of 1 mol ideal gas from 1 \(\text{m}^3\) to 3 \(\text{m}^3\) at 300 K against A constant pressure of 3 kPa.</td><td>II.</td><td>11.5</td></tr>"
    r"<tr><td>C.</td><td>Change in internal energy for adiabatic expansion of a 1 mol ideal gas with change of temperature = 320 K and \(\bar{C}_V = \frac{3}{2}R\).</td><td>III.</td><td>6</td></tr>"
    r"<tr><td>D.</td><td>Change in enthalpy at constant pressure of 1 mole ideal gas with change of temperature = 337 K and \(\bar{C}_p = \frac{5}{2}R\).</td><td>IV.</td><td>7</td></tr></table>",
    "Choose the correct answer from the option given below :"),
  opts("A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-III, D-IV"),
  ["B"],
  p(r"Option (A): \(W = -nRT\ln\frac{V_2}{V_1} = \frac{-2 \times 8.314 \times 300}{1000} \times \ln\left(\frac{20}{2}\right)\) kJ \(= -11.5\) kJ",
    r"Option (B): \(W = -P_{ext}[V_2 - V_1] = -3[3 - 1] = -6\) kJ",
    r"Option (C): \(\Delta U = nC_v\Delta T = 1 \times \frac{3}{2} \times \frac{8.314 \times 320}{1000}\) kJ \(= 3.99\)",
    r"Option (D): \(\Delta H = nC_p\Delta T = 1 \times \frac{5}{2} \times \frac{8.314 \times 337}{1000}\) kJ \(= 7\) kJ"),
  note="Corrected source typo in the working: option (C) prints '× 100 kJ' at the end; it is kJ.")

at(30)

q(61, "Hydrocarbons",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : Benzene is nitrated to give nitrobenzene, which on further treatment with \(\mathrm{CH_3COCl/AlCl_3}\) will give",
    img(61, 30, (255, 186, 417, 312), "m-nitroacetophenone"),
    r"<strong>Statement II</strong> : \(\mathrm{NO_2}\) group is a m-directing, and deactivating group.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Statement I is correct but Statement II is incorrect.", "Both Statement I and Statement II are correct.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II is are incorrect."),
  ["C"],
  p("Nitrobenzene does not give Friedel-Crafts acylation since it is highly deactivated ring."))

q(62, "Chemical Kinetics",
  p("A &rarr; products (First order reaction).",
    "Three sets of experiment were performed for a reaction under similar experimental conditions.",
    r"Run 1 \(\Rightarrow\) 100 mL of 10 M solution of reactant A",
    r"Run 2 \(\Rightarrow\) 200 mL of 10 M solution of reactant A",
    r"Run 3 \(\Rightarrow\) 100 mL of 10 M solution of reactant A + 100 mL of \(\mathrm{H_2O}\) added.",
    "The correct variation of rate of reaction is"),
  opts("Run 1 = Run 2 = Run 3", "Run 3 &lt; Run 1 = Run 2", "Run 3 &lt; Run 1 &lt; Run 2", "Run 1 &lt; Run 2 &lt; Run 3"),
  ["B"],
  p(r"For I<sup>st</sup> order reaction Rate \(= k[A]\)",
    "with decrease in concentration of A, rate of reaction decreases."))

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match the <strong>LIST-I</strong> with <strong>LIST-II</strong>",
    r"<table><tr><th></th><th>List-I<br>Reagents</th><th></th><th>List-II<br>Name of Reaction involving carbonyl compound</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{NH_2-NH_2, KOH}\)</td><td>I.</td><td>Tollen's Test</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{Ag(NH_3)_2OH}\)</td><td>II.</td><td>Clemmensen Reduction</td></tr>"
    r"<tr><td>C.</td><td>Aq. \(\mathrm{CuSO_4}\), Sodium Potassium tartarate, KOH</td><td>III.</td><td>Wolff-Kishner Reduction</td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{Zn-Hg, HCl}\)</td><td>IV.</td><td>Fehling's Test</td></tr></table>",
    "Choose the correct answer from the options given below"),
  opts("A-III, B-I, C-IV, D-II", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II"),
  ["A"],
  p("Theoretical (NCERT Based)"))

at(31)

q(64, "The p-Block Elements",
  p("Given below are two statements :",
    "<strong>Statement I</strong>: The halogen that makes longest bond with hydrogen in HX, has the smallest covalent radius in its group.",
    r"<strong>Statement II</strong> : A group 15 element's hydride \(\mathrm{EH_3}\) has the lowest boiling point among corresponding hydrides of other group 15 elements. The maximum covalency of that element E is 4.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both Statement I and Statement II are true.", "Statement I is false but Statement II is true.",
       "Both Statement I and Statement II are false.", "Statement I is true but Statement II is false."),
  ["C"],
  p("HF &lt; HCl &lt; HBr &lt; HI (bond length order)",
    "F &lt; Cl &lt; Br &lt; I (radius order)",
    r"\(\mathrm{PH_3 \lt AsH_3 \lt NH_3 \lt SbH_3 \lt BiH_3}\) (Boiling point order)",
    "Maximum possible covalency of phosphorous is 6"))

q(65, "Biomolecules",
  p("Given below are two statements:",
    "<strong>Statement I</strong>: Sucrose is dextrorotatory. However sucrose upon hydrolysis gives a solution having mixture of products. This solution shows laevorotation.",
    "<strong>Statement II</strong> : Hydrolysis of sucrose gives glucose and fructose. Since the laevorotation of glucose is more than the dextrorotation of fructose the resulting solution becomes laevorotatory.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Statement I is false but Statement II is true.", "Both Statement I and Statement II are false.",
       "Both Statement I and Statement II are true.", "Statement I is true but Statement II is false."),
  ["D"],
  p(r"\(\mathrm{C_{12}H_{22}O_{11} + H_2O \xrightarrow{HCl} C_6H_{12}O_6 + C_6H_{12}O_6}\) (D-Glucose + D fructose)",
    r"\([\alpha]_{\text{D-sucrose}} = +66.5^\circ\), \([\alpha]_{\text{D-Glucose}} = +52.5^\circ\), \([\alpha]_{\text{D-Fructose}} = -92.4^\circ\)",
    r"\(\Rightarrow\) Sucrose is dextrorotatory and hydrolysed product is laevorotatory."))

q(66, "Amines",
  p(r"'A' is a neutral organic compound (M. F : \(\mathrm{C_8H_9ON}\)). On treatment with aqueous \(\mathrm{Br_2/HO^{(-)}}\), 'A' forms a compound 'B' which is soluble in dilute acid. 'B' on treatment with aqueous \(\mathrm{NaNO_2/HCl}\) (0&ndash;5&deg;C) produces a compound 'C' which on treatment with CuCN/NaCN produces 'D'. Hydrolysis of 'D' produces 'E' which is also obtainable from the hydrolysis of 'A'. 'E' on treatment with acidified \(\mathrm{KMnO_4}\) produces 'F'. 'F' contains two different types of hydrogen atoms. The structure of 'A' is"),
  [{"label": "A", "body": img(66, 32, (215, 138, 422, 267), "N-methylbenzamide")},
   {"label": "B", "body": img(66, 32, (648, 103, 812, 267), "m-methylbenzamide")},
   {"label": "C", "body": img(66, 32, (215, 270, 427, 402), "p-methylbenzamide")},
   {"label": "D", "body": img(66, 32, (648, 288, 817, 402), "o-methylbenzamide")}],
  ["C"],
  p(img(66, 32, (405, 493, 822, 964), "p-methylbenzamide to p-toluidine to its diazonium salt to p-tolunitrile to p-toluic acid (also from hydrolysis of A), then KMnO4 gives terephthalic acid"))),

q(67, "Haloalkanes and Haloarenes",
  p(r"The correct order of the rate of reaction of the following reactants with nucleophile by \(\mathrm{S_N1}\) mechanism is : (Given : Structure I and II are rigid)",
    img(67, 32, (255, 1062, 602, 1207), "(I) 1-bromobicyclo[2.2.2]octane, (II) 1-bromonorbornane, (III) tert-butyl bromide, (IV) triphenylmethyl bromide")),
  opts("IV &lt; III &lt; II &lt; I", "III &lt; I &lt; II &lt; IV", "II &lt; I &lt; III &lt; IV", "I &lt; II &lt; III &lt; IV"),
  ["C"],
  p(r"Rate of \(\mathrm{S_N1} \propto\) Stability of \(\mathrm{C^\oplus}\) formed",
    "(I) and (II) are unstable due to Bredt's rule, (I) has more +I effect.",
    "(II) &lt; (I) &lt; (III) &lt; (IV)"))

at(33)

q(68, "Chemical Bonding and Molecular Structure",
  p(r"Two p-block elements X and Y form fluorides of the type \(\mathrm{EF_3}\). The fluoride compound \(\mathrm{XF_3}\) is a Lewis acid and \(\mathrm{YF_3}\) is a Lewis base. The hybridization of the central atoms of \(\mathrm{XF_3}\) and \(\mathrm{YF_3}\) respectively are"),
  opts(r"Both \(sp^3\)", r"\(sp^2\) and \(sp^3\)", r"\(sp^3\) and \(sp^2\)", r"Both \(sp^2\)"),
  ["B"],
  p(r"\(\mathrm{XF_3 = BF_3}\); \(sp^2\)", r"\(\mathrm{YF_3 = NF_3}\); \(sp^3\)"))

q(69, "Haloalkanes and Haloarenes",
  p("As compared with chlorocyclohexane, which of the following statements correctly apply to chlorobenzene ?",
    "A. The magnitude of negative charge is more on chlorine atoms",
    "B. The C &ndash; Cl bond has partial double bond character",
    "C. C &ndash; Cl bond is less polar",
    "D. C &ndash; Cl bond is longer due to repulsion between delocalised electrons of the aromatic ring and lone pairs of electrons of chlorine.",
    r"E. The C &ndash; Cl bond is formed using \(sp^2\) hybridised orbital of carbon.",
    "Choose the correct answer from the options given below :"),
  opts("A, C and E only", "B, C and D only", "A, D and E only", "B, C and E only"),
  ["D"],
  p("Chlorocyclohexane is more polar due to -I effect of -Cl,",
    "Whereas chlorobenzene has &ndash;I &gt; +M, so it is less polar &amp; also has partial double bond character."))

q(70, "Solutions",
  p("Given below are two statements:",
    r"<strong>Statement I</strong>: The Henry's law constant \(K_H\) is constant with respect to variations in solution's concentration over the range for which the solutions is ideally dilute.",
    r"<strong>Statement II</strong> : \(K_H\) does not differ for the same solute in different solvents.",
    "In the light of the above statements, choose the correct answer from the options."),
  opts("Statement I is false but Statement II is true.", "Statement I is true but Statement II is false.",
       "Both Statement I and Statement II are true.", "Both Statement I and Statement II are false."),
  ["B"],
  p(r"\(K_H\) depends on the nature of gas and solvent."))

q(71, "Hydrocarbons",
  p("The cycloalkane (X) on bromination consumes one mole of bromine per mole of (X) and gives the product (Y) in which C : Br ratio is 3 : 1. The percentage of bromine in the product (Y) is ______ %. (Nearest integer)",
    r"(Given : Molar mass in \(\text{g mol}^{-1}\) H : 1, C : 12, O : 16, Br : 80 )"),
  [], {"value": 66, "tolerance": 0},
  p(r"\(\mathrm{C_6H_{10} \xrightarrow{Br_2} C_6H_{10}Br_2}\)",
    r"Molecular mass of \(\mathrm{C_6H_{10}Br_2}\) is : \(12 \times 6 + 10 + 160 = 72 + 10 + 160 = 242\)",
    r"% of Br \(= \frac{160}{242} \times 100 = 66.11\% \approx 66\%\)"),
  note="The question says 'cycloalkane', but adding one mole of Br2 needs a cycloalkene; the solution uses cyclohexene (C6H10).")

at(34)

q(72, "Electrochemistry",
  p("Consider the following electrochemical cell at 298 K",
    r"\(\mathrm{Pt \mid HSnO_2^-(aq) \mid Sn(OH)_6^{2-}(aq) \mid Bi_2O_3(s) \mid Bi(s)}\).",
    r"If the reaction quotient at a given time is \(10^6\), then the cell EMF (\(E_{cell}\)) is ______ \(\times 10^{-1}\) V (Nearest integer).",
    "Given the standard half-cell reduction potential as",
    r"\(E^0_{\mathrm{Bi_2O_3/Bi, OH^-}} = -0.44\) V and \(E^0_{\mathrm{Sn(OH)_6^{2-}/HSnO_2^-, OH^-}} = -0.90\) V"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(E^\circ_{cell} = -0.44 - (-0.90) = +0.46\) V",
    "Applying Nernst equation :-",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.06}{n}\log Q\)",
    r"\(E_{cell} = 0.46 - \frac{0.06}{6}\log 10^6\)",
    r"\(E_{cell} = 4 \times 10^{-1}\), x = 4"))

q(73, "Chemical Kinetics",
  p("The temperature at which the rate constants of the given below two gaseous reactions become equal is ______ K. (Nearest integer).",
    r"\(X \longrightarrow Y\quad k_1 = 10^6e^{\frac{-30000}{T}}\)",
    r"\(P \longrightarrow Q\quad k_2 = 10^4e^{\frac{-24000}{T}}\)",
    "Given : ln 10 = 2.303"),
  [], {"value": 1303, "tolerance": 0},
  p(r"\(10^4e^{\frac{-24000}{T}} = 10^6e^{\frac{-30000}{T}}\)",
    r"\(e^{\frac{6000}{T}} = 100\)",
    r"\(\frac{6000}{T} = 2\ln 10\)",
    r"\(T = \frac{6000}{2 \times 2.303} = 1302.64\) K \(\approx 1303\) K"))

at(35)

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Sodium fusion extract of an organic compound (Y) with \(\mathrm{CHCl_3}\) and chlorine water gives violet color to the \(\mathrm{CHCl_3}\) layer. 0.15 g of (Y) gave 0.12 g of the silver halide precipitate in Carius method. Percentage of halogen in the compound (Y) is ______. (Nearest integer).",
    r"(Given : molar mass \(\text{g mol}^{-1}\) C : 12, H : 1, Cl : 35.5, Br : 80, I = 127)"),
  [], {"value": 43, "tolerance": 0},
  p("Iodine gives violet colour",
    r"% of I \(= \frac{\text{Atomic weight of I}}{\text{Molecular weight of AgI}} \times \frac{m}{W} \times 100 = \frac{127}{235} \times \frac{0.12}{0.15} \times 100\)",
    r"% of I = 43.23 % \(\approx\) 43%"))

q(75, "Equilibrium",
  p(r"Dissociation of a gas \(\mathrm{A_2}\) takes place according to the following chemical reactions. At equilibrium, the total pressure is 1 bar at 300 K.",
    r"\(\mathrm{A_2(g) \rightleftharpoons 2A(g)}\)",
    "The standard Gibbs energy of formation of the involved substances has been provided below:",
    r"<table><tr><th>Substance</th><th>\(\Delta G_f^\circ\) / \(\text{kJ mol}^{-1}\)</th></tr><tr><td>\(\mathrm{A_2}\)</td><td>-100.00</td></tr><tr><td>A</td><td>-50.832</td></tr></table>",
    r"The degree of dissociation of \(\mathrm{A_2(g)}\) is given by \(\left(x \times 10^{-2}\right)^{1/2}\) where x = ______. (Nearest integer).",
    r"[Given : \(R = 8\ \text{J mol}^{-1}\text{K}^{-1}\), log 2 = 0.3010, log 3 = 0.48]"),
  [], {"value": 33, "tolerance": 0},
  p(r"\(\Delta G^\circ = 2(-50.832) - (-100) = -1.664\) kJ",
    r"\(-1.664 \times 10^3 = -8 \times 300\ln K_P\)",
    r"\(\ln K_P = 0.693\)",
    r"\(K_p = 2\)",
    r"\(2 = \frac{4\alpha^2P_0}{1 - \alpha^2}\)",
    r"\(\alpha = \frac{1}{\sqrt{3}}\)",
    r"\(\alpha = \left(\frac{100}{3} \times 10^{-2}\right)^{1/2} = \left(33.33 \times 10^{-2}\right)^{1/2}\)"),
  note="Corrected source typo in the working: R is printed as 8.3 where the given value 8 is needed for ln K = 0.693; the first line, ΔG° = −1.664 kJ, is added.")


paper.save()
