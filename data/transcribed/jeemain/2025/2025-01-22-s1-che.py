"""22 Jan 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Classification of Elements and Periodicity in Properties",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{Al^{3+} \lt Mg^{2+} \lt Na^{+} \lt F^{-}}\)</td><td>(I)</td><td>Ionisation Enthalpy</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{B \lt C \lt O \lt N}\)</td><td>(II)</td><td>Metallic character</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{B \lt Al \lt Mg \lt K}\)</td><td>(III)</td><td>Electronegativity</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{Si \lt P \lt S \lt Cl}\)</td><td>(IV)</td><td>Ionic radii</td></tr></table>",
    r"Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)",
       "(A)-(I), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)"),
  ["B"],
  p(r"Ionic radius: \(\mathrm{Al^{3+} \lt Mg^{2+} \lt Na^{+} \lt F^{-}}\)",
    r"Ionisation Enthalpy: \(\mathrm{B \lt C \lt O \lt N}\)",
    r"Metallic character: \(\mathrm{B \lt Al \lt Mg \lt K}\)",
    r"Electronegativity: \(\mathrm{Si \lt P \lt S \lt Cl}\)"))

q(52, "The p-Block Elements",
  p(r"Which of the following electrolyte can be used to obtain \(\mathrm{H_2S_2O_8}\) by the process of electrolysis?"),
  opts("Dilute solution of sulphuric acid", "Dilute solution of sodium sulphate",
       "Acidified dilute solution of sodium sulphate", "Concentrated solution of sulphuric acid"),
  ["D"],
  p(r"Anode(O): \(\mathrm{2HSO_4^{-} \longrightarrow H_2S_2O_8 + 2e^{-}}\)"))

q(53, "Solutions",
  p("Arrange the following solutions in order of their increasing boiling points.",
    r"(i) \(10^{-4}\) M NaCl &nbsp;&nbsp; (ii) \(10^{-4}\) M Urea &nbsp;&nbsp; (iii) \(10^{-3}\) M NaCl &nbsp;&nbsp; (iv) \(10^{-2}\) M NaCl"),
  opts(r"(ii) &lt; (i) &lt; (iii) &lt; (iv)", r"(i) &lt; (ii) &lt; (iii) &lt; (iv)",
       r"(ii) &lt; (i) \(\equiv\) (iii) &lt; (iv)", r"(iv) &lt; (iii) &lt; (i) &lt; (ii)"),
  ["A"],
  p(r"\((\Delta T_b = i k_b m) \propto i \times \text{conc.}\)",
    r"\(10^{-4}\) M NaCl: \(i \times \text{conc.} = 2 \times 10^{-4}\)",
    r"\(10^{-4}\) M Urea: \(i \times \text{conc.} = 1 \times 10^{-4}\)",
    r"\(10^{-3}\) M NaCl: \(i \times \text{conc.} = 2 \times 10^{-3}\)",
    r"\(10^{-2}\) M NaCl: \(i \times \text{conc.} = 2 \times 10^{-2}\)"))

q(54, "Coordination Compounds",
  p(r"From the magnetic behaviour of \(\mathrm{[NiCl_4]^{2-}}\) (paramagnetic) and \(\mathrm{[Ni(CO)_4]}\) (diamagnetic), choose the correct geometry and oxidation state."),
  opts(r"\(\mathrm{[NiCl_4]^{2-}}\): \(\mathrm{Ni^{II}}\), tetrahedral; \(\mathrm{[Ni(CO)_4]}\): Ni(0), tetrahedral",
       r"\(\mathrm{[NiCl_4]^{2-}}\): \(\mathrm{Ni^{II}}\), tetrahedral; \(\mathrm{[Ni(CO)_4]}\): \(\mathrm{Ni^{II}}\), square planar",
       r"\(\mathrm{[NiCl_4]^{2-}}\): \(\mathrm{Ni^{II}}\), square planar; \(\mathrm{[Ni(CO)_4]}\): Ni(0), square planar",
       r"\(\mathrm{[NiCl_4]^{2-}}\): Ni(0), tetrahedral; \(\mathrm{[Ni(CO)_4]}\): Ni(0), square planar"),
  ["A"],
  p(r"\(\mathrm{[NiCl_4]^{2-}}\), \(\mathrm{Ni^{+2} = [Ar]3d^{8}, 4s^{0}}\) (wfl), \(\mathrm{sp^3}\) tetrahedral",
    r"\(\mathrm{[Ni(CO)_4]}\), \(\mathrm{Ni^{0}}\), sfl therefore after rearrangement \(\mathrm{3d^{10}, 4s^{0} \Rightarrow sp^3}\), tetrahedral."))

q(55, "Thermodynamics",
  p(r"A liquid when kept inside a thermally insulated closed vessel at \(25^\circ\)C was mechanically stirred from outside. What will be the correct option for the following thermodynamic parameters."),
  opts(r"\(\Delta U \gt 0,\ q = 0,\ w \gt 0\)", r"\(\Delta U \lt 0,\ q = 0,\ w \gt 0\)",
       r"\(\Delta U = 0,\ q = 0,\ w = 0\)", r"\(\Delta U = 0,\ q \lt 0,\ w \gt 0\)"),
  ["A"],
  p(r"Thermally insulated \(\Rightarrow q = 0\)",
    r"\(\Delta E\) or \(\Delta U = Q + W\)",
    r"\(\Delta U = W\) (because \(W \gt 0\) therefore \(\Delta U \gt 0\))."))

at(4)

q(56, "Amines",
  p("The products formed in the following reaction sequence are :",
    img(56, 4, (165, 243, 485, 356), "nitrobenzene treated with (i) Br2, AcOH (ii) Sn, HCl (iii) NaNO2, HCl, 273 K (iv) C2H5OH gives A + B")),
  opts(img(56, 4, (198, 356, 425, 466), "3-bromophenol and CH3-CHO"),
       img(56, 4, (630, 356, 862, 466), "3-bromophenol and 1-bromo-3-ethoxybenzene"),
       img(56, 4, (198, 468, 425, 574), "bromobenzene and CH3-CHO"),
       img(56, 4, (630, 462, 872, 574), "1-bromo-3-ethoxybenzene and CH3-COOH")),
  ["C"],
  p(img(56, 4, (168, 596, 985, 714), "nitrobenzene with Br2 gives 3-bromonitrobenzene; Sn reduces it to 3-bromoaniline; NaNO2/H+ then C2H5OH gives bromobenzene + CH3CHO")))

q(57, "Hydrocarbons",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> One mole of propyne reacts with excess of sodium to liberate half a mole of \(\mathrm{H_2}\) gas.",
    r"<strong>Statement II :</strong> Four g of propyne reacts with \(\mathrm{NaNH_2}\) to liberate \(\mathrm{NH_3}\) gas which occupies 224 mL at STP.",
    r"In the light of the above statements, choose the most <strong>appropriate answer</strong> from the options given below."),
  opts("<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct"),
  ["A"],
  p(r"\(\mathrm{CH_3C{\equiv}CH + Na \longrightarrow \frac{1}{2}H_2\uparrow + CH_3{-}C{\equiv}C^{-}Na^{+}}\)",
    r"\(\mathrm{CH_3{-}C{\equiv}CH + NaNH_2 \rightarrow NH_{3(g)}}\)",
    r"\(\mathrm{NH_3} = 224\) ml \(= 10^{-2}\) mol",
    r"Hence \(10^{-2} \times 40\) g \(= 0.4\) g propyne."))

q(58, "Biomolecules",
  p("Which of the following acids is a vitamin ?"),
  opts("Saccharic acid", "Adipic acid", "Ascorbic acid", "Aspartic acid"),
  ["C"],
  p("Fact"))

q(59, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The <strong>incorrect</strong> statements regarding geometrical isomerism are :",
    "(A) Propene shows geometrical isomerism.",
    "(B) Trans isomer has identical atoms/groups on the opposite sides of the double bond.",
    "(C) Cis-but-2-ene has higher dipole moment than trans-but-2-ene.",
    "(D) 2-methylbut-2-ene shows two geometrical isomers",
    "(E) Trans-isomer has lower melting point than cis isomer.",
    "Choose the correct answer from the options given below :"),
  opts("(A), (D) and (E) only", "(B) and (C) only", "(A) and (E) only", "(C), (D) and (E) only"),
  ["A"],
  p(img(59, 5, (165, 158, 880, 294), "(A) propene, (B) trans-but-2-ene, (C) 2-methylbut-2-ene"),
    "(D) Dipole moment trans &lt; cis",
    "(E) Melting point trans &gt; cis"))

at(5)

q(60, "Electrochemistry",
  p("A solution of aluminium chloride is electrolysed for 30 minutes using a current of 2A. The amount of the aluminium deposited at the cathode is ______.",
    r"[Given: molar mass of aluminium and chlorine are 27 g \(\text{mol}^{-1}\) and 35.5 g \(\text{mol}^{-1}\) respectively. Faraday constant = 96500 C \(\text{mol}^{-1}\)]"),
  opts("1.660 g", "1.007 g", "0.441 g", "0.336 g"),
  ["D"],
  p(r"\(\text{eq}_{Al} = \frac{It}{96500}\)",
    r"or \(\frac{m(g)}{27} \times 3 = \frac{2 \times 30 \times 60}{96500}\)",
    r"or \(m(g) = 0.336\) g"))

q(61, "Classification of Elements and Periodicity in Properties",
  p(r"Which of the following electronegativity order is <strong>incorrect</strong> ?"),
  opts(r"\(\mathrm{S \lt Cl \lt O \lt F}\)", r"\(\mathrm{Al \lt Mg \lt B \lt N}\)", r"\(\mathrm{Mg \lt Be \lt B \lt N}\)", r"\(\mathrm{Al \lt Si \lt C \lt N}\)"),
  ["B"],
  p(r"\(\mathrm{Mg \lt Al \lt B \lt N}\)", "EN : 1.2, 1.5, 2, 3"))

q(62, "Organic Chemistry: Some Basic Principles and Techniques",
  p("How many different stereoisomers are possible for the given molecule ?",
    r"\(\mathrm{CH_3{-}CH(OH){-}CH{=}CH{-}CH_3}\)"),
  opts("3", "4", "2", "1"),
  ["B"],
  p(r"\(2^2 = 4\)"))

q(63, "Coordination Compounds",
  p(r"In which of the following complexes the CFSE, \(\Delta_0\) will be equal to zero ?"),
  opts(r"\(\mathrm{[Fe(en)_3]Cl_3}\)", r"\(\mathrm{K_4[Fe(CN)_6]}\)", r"\(\mathrm{K_3[Fe(SCN)_6]}\)", r"\(\mathrm{[Fe(NH_3)_6]Br_2}\)"),
  ["C"],
  p(r"\(\mathrm{K_3[Fe(SCN)_6]}\)",
    r"\(\mathrm{_{26}Fe^{+3}\ [Ar]3d^{5}}\), \(\mathrm{SCN^{-}}\) is weak field ligand.",
    r"Therefore, \(t_{2g}^{1,1,1},\ e_g^{1,1}\)",
    r"\(\text{CFSE} = (-0.4 \times 3)\Delta_0 + (0.6 \times 2)\Delta_0\)",
    r"\(\text{CFSE} = 0\)"))

q(64, "Chemical Kinetics",
  p("Which of the following statements is not true for radioactive decay ?"),
  opts(r"Half life is ln 2 times of \(\frac{1}{\text{rate constant}}\)",
       "Decay constant does not depend upon temperature",
       r"Amount of radioactive substance remained after three half lives is \(\frac{1}{8}\)th of original amount",
       "Decay constant increases with increase in temperature"),
  ["D"],
  p("Decay constant is independent of temperature."),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance prints 'NTA ans. 4, Reso ans. Bonus'.")

at(6)

q(65, "Haloalkanes and Haloarenes",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> \(\mathrm{CH_3{-}O{-}CH_2{-}Cl}\) will undergo \(\mathrm{S_N1}\) reaction though it is a primary halide.",
    r"<strong>Statement II :</strong> \(\mathrm{CH_3{-}C(CH_3)_2{-}CH_2{-}Cl}\) (primary halide) will not undergo \(\mathrm{S_N2}\) reaction very easily though it is a primary halide.",
    r"In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below:"),
  opts("<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect"),
  ["C"],
  p(r"\(\mathrm{S_N1}\) rate \(\propto \mathrm{C^{+}}\) stability; \(\mathrm{CH_3O{-}CH_2^{+}}\) is +M stable.",
    r"\(\mathrm{S_N2}\) rate \(\propto \frac{1}{\text{hindrance}}\)",
    r"Hindrance of t-butyl group decrease \(\mathrm{S_N2}\) at \(\alpha\)-carbon."))

q(66, "The d- and f-Block Elements",
  p(r"Lanthanoid ions with \(\mathrm{4f^7}\) configuration are:",
    r"(A) \(\mathrm{Eu^{2+}}\) &nbsp;&nbsp; (B) \(\mathrm{Gd^{3+}}\) &nbsp;&nbsp; (C) \(\mathrm{Eu^{3+}}\) &nbsp;&nbsp; (D) \(\mathrm{Tb^{3+}}\) &nbsp;&nbsp; (E) \(\mathrm{Sm^{2+}}\)",
    "Choose the correct answer from the options given below :"),
  opts("(A) and (B) only", "(B) and (E) only", "(A) and (D) only", "(B) and (C) only"),
  ["A"],
  p("(A) and (B) only",
    r"\(\mathrm{_{63}Eu^{2+}\ [Xe]\,4f^{7}, 6s^{0}}\)",
    r"\(\mathrm{_{64}Gd^{3+}\ [Xe]\,4f^{7}, 5d^{0}, 6s^{0}}\)"))

q(67, "Equilibrium",
  p(r"A vessel at 1000 K contains \(\mathrm{CO_2}\) with a pressure of 0.5 atm. Some of \(\mathrm{CO_2}\) is converted into CO on addition of graphite. If total pressure at equilibrium is 0.8 atm, then \(K_p\) is :"),
  opts("3 atm", "1.8 atm", "0.3 atm", "0.18 atm"),
  ["B"],
  p(r"\(\mathrm{CO_2(g) + C(s) \rightleftharpoons 2CO(g)}\)",
    r"Initial: 0.5 atm, 0; at equilibrium: \(0.5 - x\), \(2x\)",
    r"\(P_T = 0.5 + x = 0.8\)",
    r"or \(x = 0.3\)",
    r"\(K_p = \frac{P_{CO}^2}{P_{CO_2}} = \frac{(0.6)^2}{0.2} = 1.8\) atm"))

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p("The compounds which give positive Fehling's test are :",
    img(68, 6, (168, 1070, 1085, 1236), "(A) benzaldehyde, (B) acetophenone, (C) HOCH2-CO-(CHOH)3-CH2-OH, (D) CH3-CHO, (E) phenylacetaldehyde"),
    r"Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(C), (D) and (E) only", "(A), (B) and (C) only", "(A), (C) and (D) only", "(A), (D) and (E) only"),
  ["A"],
  p("Fact based.", "Aldehyde gives Fehling's test.", "But not aromatic aldehyde."))

at(7)

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is :",
    r"\(\mathrm{CH_3{-}CH(COOH){-}CH_2{-}CH_2{-}CH(COOCH_3){-}CH_3}\)"),
  opts("6-Methoxycarbonyl-2,5-dimethylhexanoic acid", "Methyl-6-carboxy-2,5-dimethylhexanoate",
       "2-Carboxy-5-methoxycarbonylhexane", "Methyl-5-carboxy-2-methylhexanoate"),
  ["A"],
  p("–COOH functional group suffix is -oic acid."),
  note="The printed structure would be named 5-(methoxycarbonyl)-2-methylhexanoic acid, which matches no option exactly; the keyed option (1) needs the structure or name checked against the original paper.",
  status="NEEDS_REVIEW")

q(70, "Structure of Atom",
  p("Radius of the first excited state of Helium ion is given as:",
    r"\(a_0 \rightarrow\) radius of first stationary state of hydrogen atoms."),
  opts(r"\(r = 2a_0\)", r"\(r = 4a_0\)", r"\(r = \frac{a_0}{2}\)", r"\(r = \frac{a_0}{4}\)"),
  ["A"],
  p(r"\(r_n = (0.529\ \text{Å})\frac{n^2}{Z}\)",
    r"or \(r_2(\mathrm{He^{+}}) = a_0\frac{2^2}{2} = 2a_0\)"))

q(71, "Amines",
  p("Consider the following sequence of reactions:",
    img(71, 7, (168, 645, 522, 716), "nitrobenzene treated with (i) Sn + HCl (ii) NaNO2, HCl, 0 °C (iii) Cu2Cl2 (iv) Na/ether gives product A"),
    r"Molar mass of the product formed (A) is ______ g \(\text{mol}^{-1}\)."),
  [], {"value": 154, "tolerance": 0},
  p(img(71, 7, (168, 770, 950, 842), "nitrobenzene to aniline (Sn + HCl), to chlorobenzene (NaNO2, HCl; Cu2Cl2), to biphenyl (Na)")))

q(72, "Chemical Bonding and Molecular Structure",
  p("The number of molecules/ions that show linear geometry among the following is ______.",
    r"\(\mathrm{SO_2, BeCl_2, CO_2, N_3^{-}, NO_2, F_2O, XeF_2, NO_2^{+}, I_3^{-}, O_3}\)"),
  [], {"value": 6, "tolerance": 0},
  p("Linear species are",
    r"\(\mathrm{BeCl_2}\) (sp), \(\mathrm{CO_2}\) (sp), \(\mathrm{N_3^{-}}\) (sp), \(\mathrm{XeF_2}\) (\(\mathrm{sp^3d}\)) {2bp + 3lp}, \(\mathrm{NO_2^{+}}\) (sp), \(\mathrm{I_3^{-}}\) (\(\mathrm{sp^3d}\)), (2bp + 3lp)"))

q(73, "Some Basic Concepts of Chemistry",
  p(r"Some \(\mathrm{CO_2}\) gas was kept in a sealed container at a pressure of 1 atm and at 273 K. This entire amount of \(\mathrm{CO_2}\) gas was later passed through an aqueous solution of \(\mathrm{Ca(OH)_2}\). The excess unreacted \(\mathrm{Ca(OH)_2}\) was later neutralized with 0.1 M of 40 mL HCl. If the volume of the sealed container of \(\mathrm{CO_2}\) was x, then x is ______ \(\text{cm}^3\) (nearest integer).",
    r"[Given: The entire amount of \(\mathrm{CO_2(g)}\) reacted with exactly half the initial amount of \(\mathrm{Ca(OH)_2}\) present in the aqueous solution]"),
  [], {"value": 45, "tolerance": 0},
  p(r"Let moles of \(\mathrm{CO_2} = a\)",
    r"Excess moles of \(\mathrm{Ca(OH)_2} = a\)",
    r"\(\mathrm{Ca(OH)_2 + CO_2 \longrightarrow CaCO_3 + H_2O}\)",
    r"\(\text{eq}_{\mathrm{Ca(OH)_2}} = \text{eq}_{\mathrm{HCl}}\)",
    r"\(a \times 2 = 0.1 \times \frac{40}{1000} \times 1\)",
    r"or \(a = 2 \times 10^{-3}\) mol",
    r"Volume of \(\mathrm{CO_2} = 2 \times 10^{-3} \times 22400 = 44.8\ \text{cm}^3\)"))

at(8)

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius method for estimation of halogens, 180 mg of an organic compound produced 143.5 mg of AgCl. The percentage composition of chlorine in the compound is ______ %.",
    r"(Given: molar mass in g \(\text{mol}^{-1}\) of Ag : 108, Cl : 35.5)"),
  [], {"value": 20, "tolerance": 0},
  p(r"\(n_{Cl} = n_{AgCl} = \frac{143.5 \times 10^{-3}}{143.5} = 10^{-3}\)",
    r"\(\%\text{Cl} = \frac{10^{-3} \times 35.5}{180 \times 10^{-3}} \times 100 = 19.72\%\)"))

q(75, "Chemical Kinetics",
  p(r"\(\mathrm{A \rightarrow B}\)",
    r"The molecule A change into its isomeric form B by following a first order kinetics at a temperature of 1000 K. If the energy barrier with respect to reactant energy for such isomeric transformation is 191.48 kJ \(\text{mol}^{-1}\) and the frequency factor is \(10^{20}\), the time required for 50% molecules of A to become B is ______ picoseconds (nearest integer). [\(R = 8.314\ \text{J K}^{-1}\text{mol}^{-1}\)]"),
  [], {"value": 69, "tolerance": 0},
  p(r"\(t_{1/2} = \frac{0.693}{k}\)",
    r"\(k = Ae^{-E_a/RT}\)",
    r"\(k = 10^{20} \times e^{-\frac{191.48 \times 10^{3}}{8.314 \times 1000}} = 10^{10}\ \text{sec}^{-1}\)",
    r"\(t_{1/2} = \frac{0.693}{10^{10}} = 6.93 \times 10^{-11} = 69.3 \times 10^{-12}\) sec."))


paper.save()
