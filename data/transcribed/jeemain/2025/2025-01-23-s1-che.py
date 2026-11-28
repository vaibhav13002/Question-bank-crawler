"""23 Jan 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Chemical Bonding and Molecular Structure",
  p("Match the List-I and List-II",
    r"<table><tr><th colspan='2'>List-I (Classification of molecules based on octet rule)</th><th colspan='2'>List-II (Example)</th></tr>"
    r"<tr><td>(A)</td><td>Molecules obeying octet rule</td><td>(I)</td><td>\(\mathrm{NO, NO_2}\)</td></tr>"
    r"<tr><td>(B)</td><td>Molecules with incomplete octet</td><td>(II)</td><td>\(\mathrm{BCl_3, AlCl_3}\)</td></tr>"
    r"<tr><td>(C)</td><td>Molecules with incomplete octet with odd electron</td><td>(III)</td><td>\(\mathrm{H_2SO_4, PCl_5}\)</td></tr>"
    r"<tr><td>(D)</td><td>Molecules with expanded octet</td><td>(IV)</td><td>\(\mathrm{CCl_4, CO_2}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts(r"(A) \(\rightarrow\) (III); (B) \(\rightarrow\) (II); (C) \(\rightarrow\) (I); (D) \(\rightarrow\) (IV)",
       r"(A) \(\rightarrow\) (IV); (B) \(\rightarrow\) (I); (C) \(\rightarrow\) (III); (D) \(\rightarrow\) (II)",
       r"(A) \(\rightarrow\) (IV); (B) \(\rightarrow\) (II); (C) \(\rightarrow\) (I); (D) \(\rightarrow\) (III)",
       r"(A) \(\rightarrow\) (II); (B) \(\rightarrow\) (IV); (C) \(\rightarrow\) (III); (D) \(\rightarrow\) (I)"),
  ["C"],
  p(r"Molecule obeying octet rule: \(\mathrm{CCl_4, CO_2}\)",
    img(51, 3, (170, 440, 470, 572), "Lewis structures of CCl4 and O=C=O with lone pairs"),
    r"Molecule with incomplete octet: \(\mathrm{BCl_3, AlCl_3}\)",
    r"Molecule with incomplete octet with odd electron: \(\mathrm{NO, NO_2}\)",
    r"Molecule with expanded octet: \(\mathrm{H_2SO_4, PCl_5}\)"),
  note="The source's Lewis structure of CCl4 labels the central atom Cl; it is C.")

q(52, "Haloalkanes and Haloarenes",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan='2'>List-I (Name reaction)</th><th colspan='2'>List-II (Product obtainable)</th></tr>"
    r"<tr><td>(A)</td><td>Swarts reaction</td><td>(I)</td><td>Ethyl benzene</td></tr>"
    r"<tr><td>(B)</td><td>Sandmeyer's reaction</td><td>(II)</td><td>Ethyl iodide</td></tr>"
    r"<tr><td>(C)</td><td>Wurtz Fittig reaction</td><td>(III)</td><td>Cyanobenzene</td></tr>"
    r"<tr><td>(D)</td><td>Finkelstein reaction</td><td>(IV)</td><td>Ethyl fluoride</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts(r"(A) \(\rightarrow\) (IV); (B) \(\rightarrow\) (I); (C) \(\rightarrow\) (III); (D) \(\rightarrow\) (II)",
       r"(A) \(\rightarrow\) (IV); (B) \(\rightarrow\) (III); (C) \(\rightarrow\) (I); (D) \(\rightarrow\) (II)",
       r"(A) \(\rightarrow\) (II); (B) \(\rightarrow\) (I); (C) \(\rightarrow\) (III); (D) \(\rightarrow\) (IV)",
       r"(A) \(\rightarrow\) (II); (B) \(\rightarrow\) (III); (C) \(\rightarrow\) (I); (D) \(\rightarrow\) (IV)"),
  ["B"],
  p("Fact Based."))

q(53, "Some Basic Concepts of Chemistry",
  p(r"What amount of bromine will be required to convert 2 g of phenol into 2,4,6-tribromophenol? (Given molar mass in g mol\(^{-1}\) of C, H, O, Br are 12, 1, 16, 80 respectively)"),
  opts("20.44 g", "4.0 g", "10.22 g", "6.0 g"),
  ["C"],
  p(img(53, 3, (170, 1065, 445, 1210), "phenol + Br2 gives 2,4,6-tribromophenol"),
    "1 : 3 mol ratio",
    r"\(\frac{2}{94}\) mol phenol needs \(\frac{2}{94} \times 3\) mol \(\mathrm{Br_2}\)",
    r"Hence \(\frac{2 \times 3}{94} \times 160\) g \(\mathrm{Br_2}\) used in reaction \(= 10.22\) g"))

at(4)

q(54, "Classification of Elements and Periodicity in Properties",
  p("The element that does not belong to the same period of the remaining elements (modern periodic table) is:"),
  opts("Palladium", "Platinum", "Iridium", "Osmium"),
  ["A"],
  p("Os, Ir and Pt are in same period.",
    "Ans. (1) Palladium"))

q(55, "Electrochemistry",
  p(r"\[\mathrm{FeO_4^{2-} \xrightarrow{+2.0\ V} Fe^{3+} \xrightarrow{0.8\ V} Fe^{2+} \xrightarrow{-0.5\ V} Fe^{0}}\]",
    r"In the above diagram, the standard electrode potentials are given in volts (over the arrow). The value of \(E^\ominus_{\mathrm{FeO_4^{2-}/Fe^{2+}}}\)"),
  opts("1.4 V", "2.1 V", "1.7 V", "1.2 V"),
  ["C"],
  p(r"(i) \(\mathrm{FeO_4^{2-} + 8H^+ + 3e^- \rightarrow Fe^{3+} + 4H_2O}\); \(E_1^\circ = 2\) Volt, \(\Delta G_1^\circ = -3F \times 2\) V",
    r"(ii) \(\mathrm{Fe^{3+} + 1e^- \rightarrow Fe^{2+}}\); \(E_2^\circ = 0.8\) Volt, \(\Delta G_2^\circ = -1 \times F \times 0.8\) V",
    r"(iii) \(\mathrm{FeO_4^{2-} + 8H^+ + 4e^- \rightarrow Fe^{2+} + 4H_2O}\)",
    r"\(\Delta G_3^\circ = \Delta G_1^\circ + \Delta G_2^\circ\)",
    r"\(-4 \times F \times x = -3F \times 2 + (-1 \times F \times 0.8)\)",
    r"\(-4x = -6.8\)",
    r"\(x = 1.7\) Volt",
    r"\(\therefore E^\circ_{\mathrm{FeO_4^{2-}/Fe^{2+}}} = 1.7\) Volt."))

q(56, "Coordination Compounds",
  p("The complex that shows Facial – Meridional isomerism is:"),
  opts(r"\(\mathrm{[Co(NH_3)_3Cl_3]}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{[Co(en)_3]^{3+}}\)", r"\(\mathrm{[Co(en)_2Cl_2]^+}\)"),
  ["A"],
  p(r"\(\mathrm{[Ma_3b_3]}\) type complex shows Facial – Meridional isomerism",
    r"\(\therefore\) (1) \(\mathrm{[Co(NH_3)_3Cl_3]}\)"))

q(57, "The p-Block Elements",
  p("The <strong>incorrect</strong> statement among the following is"),
  opts(r"\(\mathrm{NO_2}\) can dimerise easily.",
       r"\(\mathrm{SO_2}\) can act as an oxidizing agent, but not as a reducing agent.",
       r"\(\mathrm{PF_3}\) exists but \(\mathrm{NF_5}\) does not.",
       r"\(\mathrm{PH_3}\) shows lower proton affinity than \(\mathrm{NH_3}\)."),
  ["B"],
  p(r"\(\mathrm{SO_2}\): O.N. of S = +4 = Intermediate oxidation state of S",
    r"\(\Rightarrow\) oxidation state of S varies from \(-2\) to \(+6\)",
    r"\(\therefore\) \(\mathrm{SO_2}\) can act as both oxidising as well as reducing agent."))

q(58, "The d- and f-Block Elements",
  p("The correct set of ions (aqueous solution) with same colour from the following is:"),
  opts(r"\(\mathrm{V^{2+}, Cr^{3+}, Mn^{3+}}\)", r"\(\mathrm{Ti^{4+}, V^{4+}, Mn^{2+}}\)",
       r"\(\mathrm{Zn^{2+}, V^{3+}, Fe^{3+}}\)", r"\(\mathrm{Sc^{3+}, Ti^{3+}, Cr^{2+}}\)"),
  ["A"],
  p(r"\(\mathrm{V^{2+}, Cr^{3+}}\) &amp; \(\mathrm{Mn^{3+}}\) have same violet colour in aq. solution."))

at(5)

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product of the following reaction is:",
    r"\[\mathrm{CH_3CH_2CH{=}O \xrightarrow[\text{reflux}]{\text{excess HCHO, alkali}} ?}\]"),
  opts(r"\(\mathrm{CH_3{-}CH(CH_2{-}OH){-}CH{=}O}\)", r"\(\mathrm{CH_3{-}C(CH_2{-}OH)_3}\)",
       r"\(\mathrm{CH_3{-}C({=}CH_2){-}CH{=}O}\)", r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}OH}\)"),
  ["B"],
  p(img(59, 5, (170, 410, 650, 645), "CH3CH2CHO + HCHO aldol reaction gives 2,2-bis(hydroxymethyl)propanal, which with HCHO and OH− (Cannizzaro) gives HCOO− + CH3C(CH2OH)3")),
  note="Options 1-3 are drawn as branched structures in the source; written here as condensed formulae.")

q(60, "Amines",
  p("Which among the following react with Hinsberg's reagent?",
    img(60, 5, (170, 695, 800, 860), "A. aniline, B. N,N-dimethylaniline, C. CH3–NH2, D. N(CH3)3, E. diphenylamine")),
  opts("B and D only", "A, C and E only", "C and D only", "A, B and E only"),
  ["B"],
  p("Hinsberg's reagent reacts with only primary and secondary amine."))

q(61, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct stability order of the following species/molecules is:",
    img(61, 5, (170, 1006, 535, 1100), "p: cyclopropenyl anion; q: cyclopentadienyl anion; r: cyclooctatetraene")),
  opts("q > r > p", "p > q > r", "q > p > r", "r > q > p"),
  ["A"],
  p("Answer is (4).",
    "Charged species are less stable."),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 4)",
  note="NTA's order (q aromatic > r non-aromatic > p antiaromatic) is the usual one; Resonance's one-line solution gives option 4.")

q(62, "Equilibrium",
  p(r"Which of the following happens when \(\mathrm{NH_4OH}\) is added gradually to the solution containing 1 M \(\mathrm{A^{2+}}\) and 1 M \(\mathrm{B^{3+}}\) ions?",
    r"Given: \(K_{sp}[\mathrm{A(OH)_2}] = 9 \times 10^{-10}\) and \(K_{sp}[\mathrm{B(OH)_3}] = 27 \times 10^{-18}\) at 298 K."),
  opts(r"Both \(\mathrm{A(OH)_2}\) and \(\mathrm{B(OH)_3}\) do not show precipitation with \(\mathrm{NH_4OH}\)",
       r"\(\mathrm{A(OH)_2}\) will precipitate before \(\mathrm{B(OH)_3}\)",
       r"\(\mathrm{A(OH)_2}\) and \(\mathrm{B(OH)_3}\) will precipitate together",
       r"\(\mathrm{B(OH)_3}\) will precipitate before \(\mathrm{A(OH)_2}\)"),
  ["D"],
  p(r"\(\mathrm{A(OH)_2 \rightleftharpoons A^{2+} + 2OH^-}\)",
    r"\(\mathrm{A(OH)_2}\) will just start ppt. when \(Q_{IP} = 1 \times [\mathrm{OH^-}]^2 = 9 \times 10^{-10}\)",
    img(62, 6, (240, 230, 400, 470), "NH4OH added dropwise to a beaker containing 1 M A2+ and 1 M B3+"),
    r"\([\mathrm{OH^-}] = 3 \times 10^{-5}\) mol/L",
    r"\(\Rightarrow\) \(\mathrm{B(OH)_3}\) will just start ppt. when \(1 \times [\mathrm{OH^-}]^3 = 27 \times 10^{-18}\)",
    r"\([\mathrm{OH^-}] = 3 \times 10^{-6}\) mol/L",
    r"\(\therefore\) \(\mathrm{B(OH)_3}\) will precipitate before \(\mathrm{A(OH)_2}\)."))

at(6)

q(63, "Hydrocarbons",
  p(r"Propane molecule on chlorination under photochemical condition gives two di-chloro products, \"x\" and \"y\". Amongst \"x\" and \"y\", \"x\" is an optically active molecule. How many tri-chloro products (consider only structural isomers) will be obtained from \"x\" when it is further treated with chlorine under the photochemical condition?"),
  opts("3", "2", "4", "5"),
  ["A"],
  p(img(63, 6, (170, 800, 960, 910), "propane with Cl2/hν gives chiral 1,2-dichloropropane, which with Cl2/hν gives 1,1,2-trichloropropane (d + l), 1,2,2-trichloropropane and 1,2,3-trichloropropane"),
    "Total 3 products are formed."))

q(64, "Biomolecules",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Fructose does not contain an aldehydic group but still reduces Tollen's reagent",
    "<strong>Statement II:</strong> In the presence of base, fructose undergoes rearrangement to give glucose.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["A"],
  p("Both Statement I and Statement II are true"))

q(65, "Coordination Compounds",
  p("The d-electronic configuration of an octahedral Co(II) complex having magnetic moment of 3.95 BM is:"),
  opts(r"\(t_{2g}^6\,e_g^1\)", r"\(t_{2g}^5\,e_g^2\)", r"\(t_{2g}^3\,e_g^2\)", r"\(e^4\,t_2^3\)"),
  ["B"],
  p(r"\(\mathrm{Co^{2+}}\): [Ar] \(4s^0 3d^7\)",
    img(65, 7, (330, 112, 500, 195), "high-spin d7 splitting: two unpaired electrons in eg and t2g with 2, 2, 1 electrons")))

at(7)

q(66, "Structure of Atom",
  p(r"Heat treatment of muscular pain involves radiation of wavelength of about 900 nm. Which spectral line of H atom is suitable for this?",
    r"(Given: Rydberg constant \(R_H = 10^5\) cm\(^{-1}\), \(h = 6.6 \times 10^{-34}\) Js, \(c = 3 \times 10^8\) m/s)"),
  opts(r"Lyman series, \(\infty \rightarrow 1\)", r"Paschen series, \(5 \rightarrow 3\)",
       r"Paschen series, \(\infty \rightarrow 3\)", r"Balmer series, \(\infty \rightarrow 2\)"),
  ["C"],
  p(r"\(\frac{1}{\lambda} = RZ^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\frac{1}{\lambda} = 10^5\ \text{cm}^{-1} \times 1^2\left(\frac{1}{3^2} - \frac{1}{\infty^2}\right)\)",
    r"\(\lambda = 9 \times 10^{-5}\) cm \(= 9 \times 10^{-7}\) m",
    r"\(= 900 \times 10^{-9}\) m \(= 900\) nm, Paschen series, \(\infty \rightarrow 3\)"))

q(67, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> In Lassaigne's test, the covalent organic molecules are transformed into ionic compounds.",
    r"<strong>Statement II:</strong> The sodium fusion extract of an organic compound having N and S gives Prussian blue colour with \(\mathrm{FeSO_4}\) and \(\mathrm{Na_4[Fe(CN)_6]}\)",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are true", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["C"],
  p(r"\(\mathrm{CNS^- + FeCl_3 \rightarrow Fe(CNS)_3}\) (Blood red)"))

q(68, "Thermodynamics",
  p(r"Ice at \(-5^\circ\)C is heated to become vapour with temperature of \(110^\circ\)C at atmospheric pressure. The entropy change associated with this process can be obtained from"),
  opts(r"\(\int_{268\,K}^{273\,K} C_{p,m}\,dT + \frac{\Delta H_{m,\text{fusion}}}{T_f} + \frac{\Delta H_{m,\text{vaporisation}}}{T_b} + \int_{273\,K}^{373\,K} C_{p,m}\,dT + \int_{373\,K}^{383\,K} C_{p,m}\,dT\)",
       r"\(\int_{268\,K}^{273\,K} \frac{C_{p,m}}{T}\,dT + \frac{\Delta H_{m,\text{fusion}}}{T_f} + \frac{\Delta H_{m,\text{vaporisation}}}{T_b} + \int_{273\,K}^{373\,K} \frac{C_{p,m}\,dT}{T} + \int_{373\,K}^{383\,K} \frac{C_{p,m}\,dT}{T}\)",
       r"\(\int_{268\,K}^{383\,K} C_p\,dT + \frac{q_{rev}}{T}\)",
       r"\(\int_{268\,K}^{383\,K} C_p\,dT + \frac{\Delta H_{\text{melting}}}{273} + \frac{\Delta H_{\text{boiling}}}{373}\)"),
  ["B"],
  p(r"\(\mathrm{H_2O(s)}\) (Ice, \(-5^\circ\)C) \(\xrightarrow{\Delta S = ?}\) \(\mathrm{H_2O(g)}\) (\(110^\circ\)C)",
    r"\(\mathrm{H_2O(s)}\) (268 K) \(\xrightarrow{\text{(I) solid, }\Delta}\) \(\mathrm{H_2O(s)}\) (273 K) \(\xrightarrow{\text{(II) fusion}}\) \(\mathrm{H_2O(\ell)}\) (273 K) \(\xrightarrow{\text{(III) liq., }\Delta}\) \(\mathrm{H_2O(\ell)}\) (373 K) \(\xrightarrow{\text{(IV) vaporisation}}\) \(\mathrm{H_2O(g)}\) (373 K) \(\xrightarrow{\text{(V) gas, }\Delta}\) \(\mathrm{H_2O(g)}\) (383 K)",
    r"\(\Delta S_{Total} = \Delta S_{I} + \Delta S_{II} + \Delta S_{III} + \Delta S_{IV} + \Delta S_{V}\)",
    r"\(= \int_{268\,K}^{273\,K} \frac{C_{p,m}}{T}\,dT + \frac{\Delta H_{m,\text{fusion}}}{T_f} + \int_{273\,K}^{373\,K} \frac{C_{p,m}\,dT}{T} + \frac{\Delta H_{m,\text{vaporisation}}}{T_b} + \int_{373\,K}^{383\,K} \frac{C_{p,m}\,dT}{T}\)"))

at(8)

q(69, "Some Basic Concepts of Chemistry",
  p(r"\(2.8 \times 10^{-3}\) mol of \(\mathrm{CO_2}\) is left after removing \(10^{21}\) molecules from its 'x' mg sample. The mass of \(\mathrm{CO_2}\) taken initially is",
    r"Given: \(N_A = 6.02 \times 10^{23}\) mol\(^{-1}\)"),
  opts("150.4 mg", "196.2 mg", "98.3 mg", "48.2 mg"),
  ["B"],
  p(r"Total initial mole of \(\mathrm{CO_2} = \frac{10^{21}}{N_A} + (n_{\mathrm{CO_2}})_{\text{left}}\)",
    r"Total initial mole of \(\mathrm{CO_2} = 2.8 \times 10^{-3}\) mol \(+ \frac{10^{21}}{6.022 \times 10^{23}}\)",
    r"\(= 2.8 \times 10^{-3}\) mol \(+ 1.66 \times 10^{-3}\)",
    r"\(= 4.46 \times 10^{-3} \times 44\) g",
    r"\(= 196.24\) mg"))

q(70, "Solutions",
  p(r"\(\mathrm{CrCl_3 \cdot xNH_3}\) can exist as a complex. 0.1 molal aqueous solution of this complex shows a depression in freezing point of \(0.558^\circ\)C. Assuming 100% ionisation of this complex and coordination number of Cr is 6, the complex will be",
    r"(Given \(K_f = 1.86\) K kg mol\(^{-1}\))"),
  opts(r"\(\mathrm{[Cr(NH_3)_3Cl_3]}\)", r"\(\mathrm{[Cr(NH_3)_6]Cl_3}\)", r"\(\mathrm{[Cr(NH_3)_4Cl_2]Cl}\)", r"\(\mathrm{[Cr(NH_3)_5Cl]Cl_2}\)"),
  ["D"],
  p(r"\(\mathrm{CrCl_3 \cdot xNH_3}\): \(\Delta T_f = i \cdot K_f \cdot m\)",
    r"\(0.558 = i \times 1.86 \times 0.1\)",
    r"\(i = 3\)",
    r"\(\therefore \mathrm{CrCl_3 \cdot xNH_3 = [Cr(NH_3)_5Cl]Cl_2}\)"))

q(71, "Equilibrium",
  p(r"If 1 mM solution of ethylamine produces pH = 9, then the ionization constant \((K_b)\) of ethylamine is \(10^{-x}\). The value of x is ______ (nearest integer). [The degree of ionization of ethylamine can be neglected with respect to unity.]"),
  [], {"value": 7, "tolerance": 0},
  p(r"\(\mathrm{C_2H_5NH_2}\) solution \((\alpha \ll 1)\)",
    r"\(\therefore \text{pOH} = \frac{1}{2}(\text{p}K_b - \log c)\)",
    r"\(5 = \frac{1}{2}(\text{p}K_b - \log 10^{-3})\)",
    r"\(10 = \text{p}K_b + 3\)",
    r"\(\text{p}K_b = 7\), \(K_b = 10^{-7} = 10^{-x}\)",
    r"\(\therefore x = 7\)"))

at(9)

q(72, "Thermodynamics",
  p(r"The standard enthalpy and standard entropy of decomposition of \(\mathrm{N_2O_4}\) to \(\mathrm{NO_2}\) are 55.0 kJ mol\(^{-1}\) and 175.0 J/K/mol respectively. The standard free energy change for this reaction at \(25^\circ\)C in J mol\(^{-1}\) is ______ (Nearest integer)"),
  [], {"value": 2850, "tolerance": 0},
  p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"\(= 55\) kJ/mol \(- 298\ \text{K} \times \frac{175\ \text{kJ}}{1000\ \text{K mol}}\)",
    r"\(= 55 - 52.15\)",
    r"\(= 2.85\) kJ/mol",
    r"\(= 2850\) J/mol"))

q(73, "Chemical Kinetics",
  p(r"For the thermal decomposition of \(\mathrm{N_2O_5(g)}\) at constant volume, the following table can be formed, for the reaction mentioned below.",
    r"\(\mathrm{2N_2O_5(g) \rightarrow 2N_2O_4(g) + O_2(g)}\)",
    r"<table><tr><th>Sr. No.</th><th>Time/s</th><th>Total pressure/(atm)</th></tr>"
    r"<tr><td>1</td><td>0</td><td>0.6</td></tr>"
    r"<tr><td>2</td><td>100</td><td>'x'</td></tr></table>",
    r"x = ______ \(\times 10^{-3}\) atm [nearest integer]",
    r"Given: Rate constant for the reaction is \(4.606 \times 10^{-2}\) s\(^{-1}\)."),
  [], {"value": 897, "tolerance": 0},
  p(r"\(\mathrm{2N_2O_5(g) \rightarrow 2N_2O_4(g) + O_2(g)}\)",
    r"Given \(K = 4.606 \times 10^{-2}\) sec\(^{-1}\), Ist order:",
    r"<table><tr><td></td><td>\(\mathrm{2N_2O_5(g)}\)</td><td>\(\mathrm{2N_2O_4(g)}\)</td><td>\(\mathrm{O_2(g)}\)</td></tr>"
    r"<tr><td>t = 0</td><td>\(P_0\)</td><td>0</td><td>0</td></tr>"
    r"<tr><td>t = t</td><td>\(P_0 - y\)</td><td>y</td><td>y/2</td></tr>"
    r"<tr><td>t = ∞</td><td>0</td><td>\(P_0\)</td><td>\(P_0/2\)</td></tr></table>",
    r"t = 100 s: \(P_{Total} = P_0 + \frac{y}{2}\)",
    r"\(x = 0.6 + \frac{y}{2}\); \(y = 2x - 1.2\)",
    r"\(K = \frac{1}{100}\ln\frac{P_0}{P_0 - y}\)",
    r"\(4.606 \times 10^{-2} = \frac{1}{100} \times 2.303\log\frac{0.6}{0.6 - 2x + 1.2} = \frac{1}{100} \times 2.303\log\frac{0.6}{1.8 - 2x}\)",
    r"\(2 = \log\frac{0.6}{1.8 - 2x}\)",
    r"\(100(1.8 - 2x) = 0.6\)",
    r"\(180 - 200x = 0.6\)",
    r"\(x = \frac{179.4}{200} = 0.897 = 897 \times 10^{-3}\)"))

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"During \"S\" estimation, 160 mg of an organic compound gives 466 mg of barium sulphate. The percentage of Sulphur in the given compound is ______%.",
    r"(Given molar mass in g mol\(^{-1}\) of Ba: 137, S: 32, O: 16)"),
  [], {"value": 40, "tolerance": 0},
  p(r"\(\frac{32 \times 466}{233 \times 160} \times 100 = 40\)"))

at(10)

q(75, "Amines",
  p("Consider the following sequence of reactions to produce major product (A)",
    img(75, 10, (170, 220, 590, 340), "3-nitrotoluene treated with (i) Br2, Fe (ii) Sn, HCl (iii) NaNO2, HCl, 273 K (iv) H3PO2, H2O gives major product (A)"),
    r"Molar mass of product (A) is ______ g mol\(^{-1}\).",
    r"(Given molar mass in g mol\(^{-1}\) of C: 12, H: 1, O: 16, Br: 80, N: 14, P: 31)"),
  [], {"value": 171, "tolerance": 0},
  p(img(75, 10, (170, 419, 700, 785), "3-nitrotoluene with Br2/Fe gives 4-bromo-3-nitrotoluene; Sn/HCl gives 2-bromo-5-methylaniline; HNO2 gives the diazonium salt; H3PO2 gives 4-bromotoluene")))

paper.save()
