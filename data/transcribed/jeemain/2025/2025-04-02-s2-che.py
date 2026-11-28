"""2 Apr 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Hydrocarbons",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> Neopentane forms only one monosubstituted derivative.",
    r"<strong>Statement (II) :</strong> Melting point of neopentane is higher than n-pentane.",
    r"In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below:"),
  opts("Both Statement I and Statement II are incorrect",
       "Statement I is correct but Statement II is incorrect",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}C(CH_3)_2{-}CH_3 \xrightarrow{Cl_2/h\nu} CH_3{-}C(CH_3)_2{-}CH_2{-}Cl}\)",
    r"\(\mathrm{CH_3{-}C(CH_3)_2{-}CH_3}\) is more symmetrical than n-pentane. So neopentane has higher melting point than n-pentane."))

q(52, "Coordination Compounds",
  p(r"The type of hybridization and the magnetic property of \(\mathrm{[MnCl_6]^{3-}}\) are,"),
  opts(r"d<sup>2</sup>sp<sup>3</sup>, paramagnetic with four unpaired electrons.",
       r"sp<sup>3</sup>d<sup>2</sup>, paramagnetic with two unpaired electrons.",
       r"d<sup>2</sup>sp<sup>3</sup>, paramagnetic with two unpaired electrons.",
       r"sp<sup>3</sup>d<sup>2</sup>, paramagnetic with four unpaired electrons."),
  ["D"],
  p(r"\(\mathrm{[MnCl_6]^{3-} \Rightarrow Mn^{3+}\ (3d^4)}\) + wfl \(\Rightarrow t_{2g}^3\, e_g^1\)",
    r"So, sp<sup>3</sup>d<sup>2</sup>, paramagnetic with four unpaired electrons."))

q(53, "Chemical Bonding and Molecular Structure",
  p(r"Which among the following molecules is(a) involved in sp<sup>3</sup>d hybridization, (b) has different bond lengths and (c) has lone pair of electrons on the central atom ?"),
  opts(r"\(\mathrm{XeF_2}\)", r"\(\mathrm{XeF_4}\)", r"\(\mathrm{PF_5}\)", r"\(\mathrm{SF_4}\)"),
  ["D"],
  p(img(53, 2, (170, 938, 335, 1022), "SF4: S with one lone pair bonded to four F atoms"),
    r"sp<sup>3</sup>d (4BP + 1LP) &amp; axial bond length will be greater than equatorial bond length."))

q(54, "Solutions",
  p(r"'x' g of NaCl is added to water in a beaker with a lid. The temperature of the system is raised from 1°C to 25°C. Which out of the following plots, is best suited for the change in the molarity (M) of the solution with respect to temperature ?",
    "[Consider the solubility of NaCl remains unchanged over the temperature range]"),
  opts(img(54, 2, (205, 1138, 378, 1292), "M versus t/°C: straight line increasing"),
       img(54, 2, (412, 1140, 582, 1292), "M versus t/°C: dips slightly then increases"),
       img(54, 2, (628, 1146, 800, 1292), "M versus t/°C: straight line decreasing"),
       img(54, 2, (916, 1146, 1094, 1292), "M versus t/°C: rises to a maximum near 4 °C then decreases")),
  ["D"],
  p("Density of water increases from 1°C to 4°C and then decreases with increasing temperature.",
    "So volume of water/solution decreases from 1°C to 4°C and then increases with increasing temperature.",
    "So molarity of solution increases from 1°C to 4°C and then decreases with increasing temperature."))

at(3)

q(55, "Haloalkanes and Haloarenes",
  p("Match List-I with List-II.",
    r"<table><tr><th colspan='2'>List-I<br>(Reaction)</th><th colspan='2'>List-II<br>(Name of reaction)</th></tr>"
    r"<tr><td>(A)</td><td>\(\mathrm{2\,C_6H_5{-}X + 2Na \xrightarrow{Dry\ Ether} C_6H_5{-}C_6H_5 + 2NaX}\)</td><td>(I)</td><td>Lucas reaction</td></tr>"
    r"<tr><td>(B)</td><td>\(\mathrm{ArN_2^{+}X^{-} \xrightarrow[HCl]{Cu} ArCl + N_2\uparrow + CuX}\)</td><td>(II)</td><td>Finkelstein reaction</td></tr>"
    r"<tr><td>(C)</td><td>\(\mathrm{C_2H_5Br + NaI \xrightarrow[Acetone]{Dry} C_2H_5I + NaBr}\)</td><td>(III)</td><td>Fitting reaction</td></tr>"
    r"<tr><td>(D)</td><td>\(\mathrm{CH_3C(OH)(CH_3)CH_3 \xrightarrow[ZnCl_2]{HCl} CH_3C(Cl)(CH_3)CH_3}\)</td><td>(IV)</td><td>Gatterman reaction</td></tr></table>",
    r"Choose the <strong>correct</strong> answer from the options given below:"),
  opts("(A) – (III), (B) – (IV), (C) – (II), (D) – (I)", "(A) – (IV), (B) – (I), (C) – (II), (D) – (III)",
       "(A) – (III), (B) – (II), (C) – (IV), (D) – (I)", "(A) – (IV), (B) – (III), (C) – (I), (D) – (II)"),
  ["A"],
  p(r"\(\mathrm{2\,C_6H_5{-}X \xrightarrow[dry\ ether]{Na} C_6H_5{-}C_6H_5}\) : Fitting reaction",
    r"\(\mathrm{ArN_2^{+}X^{-} \xrightarrow[HCl]{Cu} Ar{-}Cl}\) : Gatterman reaction",
    r"\(\mathrm{C_2H_5Br \xrightarrow[Acetone]{NaI} C_2H_5I}\) : Finkelstein reaction"))

q(56, "Structure of Atom",
  p(r"Which of the following statements are <strong>true</strong> ?",
    r"(A) The subsidiary quantum number \(\ell\) describes the shape of the orbital occupied by the electron.",
    "(B) The figure below is the boundary surface diagram of the 2p<sub>x</sub> orbital.",
    img(56, 3, (200, 735, 322, 824), "two lobes along the x-axis touching at the origin"),
    "(C) The + and – signs in the wave function of the 2p<sub>x</sub> orbital refer to charge.",
    "(D) The wave function of 2p<sub>x</sub> orbital is zero everywhere in the xy plane.",
    r"Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A), (B) and (C) only", "(B) and (D) only", "(C) and (D) only", "(A) and (B) only"),
  ["D"],
  p("(C) Sign (+) &amp; (–) represent mathematical sign (sign of angular part of wave function of orbital), not charge.",
    "(D) The wave function of 2p<sub>x</sub> orbital is zero everywhere in the yz plane."))

q(57, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Dumas' method for estimation of nitrogen, 0.5 gram of an organic compound gave 60 mL of nitrogen collected at 300 K temperature and 715 mm Hg pressure. The percentage composition of nitrogen in the compound (Aqueous tension at 300 K = 15 mm Hg) is________%."),
  opts("1.257", "12.57", "20.87", "18.67"),
  ["B"],
  p("Actual pressure = 715 – 15 = 700 mm",
    r"volume of \(\mathrm{N_2}\) at STP = \(\frac{273 \times 700 \times 60}{300 \times 760} = 50.28\) ml",
    r"60 ml of \(\mathrm{N_2}\) weight = \(\frac{28 \times 50.28}{22400} = 0.0628\) gm",
    r"% of \(\mathrm{N_2}\) = \(\frac{0.0628}{0.5} \times 100 = 12.57\) %"))

at(4)

q(58, "Thermodynamics",
  p("Arrange the following in order of magnitude of work done by the system/on the system at constant temperature.",
    r"(a) \(|w_{\text{reversible}}|\) for expansion in infinite stages.",
    r"(b) \(|w_{\text{irreversible}}|\) for expansion in single stage.",
    r"(c) \(|w_{\text{reversible}}|\) for compression in infinite stages.",
    r"(d) \(|w_{\text{irreversible}}|\) for compression in single stage.",
    "Choose the correct answer from the options given below :"),
  opts(r"a \(\gt\) c \(\gt\) b \(\gt\) d", r"d \(\gt\) c = a \(\gt\) b", r"c = a \(\gt\) d \(\gt\) b", r"a \(\gt\) b \(\gt\) c \(\gt\) d"),
  ["B"],
  p("During expansion, as number of stages increase, more and more work is done by the gas.",
    "During compression, as number of stages increase, less and less work is done on the gas.",
    r"\(|w_{\text{irreversible}}|\) for compression in single stage \(\gt\) \(|w_{\text{reversible}}|\) for compression in infinite stages = \(|w_{\text{reversible}}|\) for expansion in infinite stages \(\gt\) \(|w_{\text{irreversible}}|\) for expansion in single stage."))

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following reaction. From these reactions which reaction will give carboxylic acid as a major product ?",
    r"(A) \(\mathrm{R{-}C{\equiv}N \xrightarrow[\text{mild condition}]{(i)\ H^+/H_2O}}\)",
    r"(B) \(\mathrm{R{-}MgX \xrightarrow[(ii)\ H_3O^+]{(i)\ CO_2}}\)",
    r"(C) \(\mathrm{R{-}C{\equiv}N \xrightarrow[(ii)\ H_3O^+]{(i)\ SnCl_2/HCl}}\)",
    r"(D) \(\mathrm{R{-}CH_2{-}OH \xrightarrow{PCC}}\)",
    r"(E) \(\mathrm{C_6H_5{-}COCl \xrightarrow[(ii)\ Br_2\ water]{(i)\ H_2|Pd{-}BaSO_4}}\)",
    r"Choose the <strong>correct</strong> answer from the options given below :"),
  opts("A, B and E only", "A and D only", "B and E only", "B, C and E only"),
  ["C"],
  p(r"(A) \(\mathrm{R{-}C{\equiv}N \xrightarrow[\text{in drastic condition (conc. HCl \& High temp)}]{H_3O^+} R{-}COOH + NH_4^+}\)",
    r"(B) \(\mathrm{R{-}MgX \xrightarrow[2.\ H^+]{1.\ CO_2} R{-}COOH}\)",
    r"(C) \(\mathrm{R{-}C{\equiv}N \xrightarrow[HCl]{SnCl_2} R{-}CH{=}NH \xrightarrow{H_3O^+} R{-}CH{=}O}\)",
    r"(D) \(\mathrm{R{-}CH_2OH \xrightarrow{PCC} R{-}CH{=}O}\)",
    r"(E) \(\mathrm{Ph{-}CO{-}Cl \xrightarrow{H_2/Pd,\ BaSO_4} Ph{-}CH{=}O \xrightarrow{Br_2/H_2O} Ph{-}COOH}\)"))

q(60, "Classification of Elements and Periodicity in Properties",
  p("Electronic configuration of four elements A, B, C and D are given below :",
    "(A) 1s<sup>2</sup>2s<sup>2</sup>2p<sup>3</sup> &nbsp; (B) 1s<sup>2</sup>2s<sup>2</sup>2p<sup>4</sup> &nbsp; (C) 1s<sup>2</sup>2s<sup>2</sup>2p<sup>5</sup> &nbsp; (D) 1s<sup>2</sup>2s<sup>2</sup>2p<sup>2</sup>",
    "Which of the following is the correct order of increasing electronegativity (Pauling's scale) ?"),
  opts(r"A \(\lt\) C \(\lt\) B \(\lt\) D", r"A \(\lt\) D \(\lt\) B \(\lt\) C", r"D \(\lt\) A \(\lt\) B \(\lt\) C", r"A \(\lt\) B \(\lt\) C \(\lt\) D"),
  ["C"],
  p(r"F \(\gt\) O \(\gt\) N \(\gt\) C (4, 3.5, 3, 2.5)",
    r"(On moving L \(\rightarrow\) R in periodic table, \(Z_{\text{eff}}\uparrow\). So, EN\(\uparrow\))"))

q(61, "Biomolecules",
  p('A tetrapeptide, "x" on complete hydrolysis produced glycine (Gly), alanine (Ala), valine (Val), leucine (Leu) in equimolar proportion each. The number of tetrapeptides (sequences) possible involving each of these amino acids is :'),
  opts("8", "24", "32", "16"),
  ["B"],
  p(r"Number of sequences = \(4 \times 3 \times 2 \times 1 = 24\) of tetrapeptide"))

at(5)

q(62, "The p-Block Elements",
  p(r"The nature of oxide (\(\mathrm{TeO_2}\)) and hydride (\(\mathrm{TeH_2}\)) formed by Te, respectively are :"),
  opts("Reducing and basic", "Reducing and acidic", "Oxidising and acidic", "Oxidising and basic"),
  ["C"],
  p(r"\(\mathrm{TeO_2}\) acts as an oxidising agent (according to NCERT) as it can be reduced to lower more stable oxidation state. \(\mathrm{TeH_2}\) (or \(\mathrm{H_2Te}\)) is reducing agent &amp; acidic, due to more bond length, less bond energy &amp; Te in minimum oxidation state (–2)."))

q(63, "Coordination Compounds",
  p(r"The d-orbital electronic configuration of the complex among \(\mathrm{[Co(en)_3]^{3+}}\), \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[Mn(H_2O)_6]^{2+}}\) and \(\mathrm{[Zn(H_2O)_6]^{2+}}\) that has the highest CFSE is :"),
  opts(r"\(t_{2g}^6\, e_g^4\)", r"\(t_{2g}^6\, e_g^0\)", r"\(t_{2g}^3\, e_g^2\)", r"\(t_{2g}^4\, e_g^2\)"),
  ["B"],
  p(r"\(\mathrm{Co^{3+}}\) (d<sup>6</sup>) with strong field ligand has maximum magnitude of CFSE = \(-2.4\Delta_0 + 2P\) (\(\Delta_0 \gt P\)) &amp; electronic configuration \(t_{2g}^{2,2,2}\), \(e_g^{0,0}\)."))

q(64, "Practical Chemistry",
  p(r"Formation of \(\mathrm{Na_4[Fe(CN)_5NOS]}\), a purple coloured complex formed by addition of sodium nitroprusside in sodium carbonate extract of salt indicates the presence of :"),
  opts("Sulphate ion", "Sulphide ion", "Sodium ion", "Sulphite ion"),
  ["B"],
  p(r"\(\mathrm{Na_2[Fe(CN)_5NO] + Na_2S \Rightarrow Na_4[Fe(CN)_5NOS]}\)"))

q(65, "Equilibrium",
  p("Consider the following chemical equilibrium of the gas phase reaction at a constant temperature :",
    r"\(\mathrm{A(g) \rightleftharpoons B(g) + C(g)}\)",
    r"If p being the total pressure, \(K_p\) is the pressure equilibrium constant and \(\alpha\) is the degree of dissociation, then which of the following is true at equilibrium ?"),
  opts(r"When p increases \(\alpha\) increases",
       r"When p increases \(\alpha\) decreases",
       r"If p value is extremely high compared to \(K_p\), \(\alpha \approx 1\)",
       r"If \(K_p\) value is extremely high compared to p, \(\alpha\) becomes much less than unity"),
  ["B"],
  p(r"\(\mathrm{A(g) \rightleftharpoons B(g) + C(g)}\)",
    r"\(K_p = \frac{\alpha^2 p}{1 - \alpha^2}\)",
    r"On increase in pressure, \(\alpha\) decreases. (According to LCP towards lesser number of gaseous moles as well as to keep \(K_p\) constant)"))

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List - I with List – II :",
    r"<table><tr><th colspan='2'>List – I<br>(Purification technique)</th><th colspan='2'>List – II<br>(Mixture of organic compounds)</th></tr>"
    r"<tr><td>(A)</td><td>Distillation (simple)</td><td>(I)</td><td>Diesel + Petrol</td></tr>"
    r"<tr><td>(B)</td><td>Fractional distillation</td><td>(II)</td><td>Aniline + Water</td></tr>"
    r"<tr><td>(C)</td><td>Distillation under reduced pressure</td><td>(III)</td><td>Chloroform + Aniline</td></tr>"
    r"<tr><td>(D)</td><td>Steam distillation</td><td>(IV)</td><td>Glycerol + Spent-lye</td></tr></table>",
    r"Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) – (III), (B) – (I), (C) – (IV), (D) – (II)", "(A) – (II), (B) – (III), (C) – (IV), (D) – (I)",
       "(A) – (III), (B) – (IV), (C) – (II), (D) – (I)", "(A) – (II), (B) – (IV), (C) – (I), (D) – (III)"),
  ["A"],
  p(r"Distillation \(\rightarrow\) \(\mathrm{CHCl_3}\) + Aniline",
    r"Fractional distillation \(\rightarrow\) Diesel + Petrol",
    r"Distillation under reduced pressure \(\rightarrow\) Glycerol + Spent-lye",
    r"Steam distillation \(\rightarrow\) Aniline + water"))

at(6)

q(67, "Amines",
  p(r"When a concentrated solution of sulphanilic acid and 1-naphthylamine is treated with nitrous acid (273 K) and acidified with acetic acid, the mass (g) of 0.1 mole of product formed is :",
    r"(Given molar mass in g mol<sup>–1</sup> H : 1, C : 12, N : 14, O : 16, S : 32)"),
  opts("66", "343", "330", "33"),
  ["D"],
  p(img(67, 6, (170, 262, 835, 482), "sulphanilic acid is diazotised with HNO2 to the diazonium chloride, which couples with 1-naphthylamine to give 4-amino-1-naphthyl azo benzenesulphonic acid"),
    r"Mol formula of product is \(\mathrm{C_{16}H_{13}SO_3N_3}\)",
    "Molar mass = 327",
    r"Weight of 0.1 mol product is = \(0.1 \times 327 = 32.7 \approx 33\)"))

q(68, "Chemical Kinetics",
  p("Reactant A converts to product D through the given mechanism (with the net evolution of heat) :",
    r"\(\mathrm{A \rightarrow B}\) slow : \(\Delta H\) = +ve",
    r"\(\mathrm{B \rightarrow C}\) fast : \(\Delta H\) = –ve",
    r"\(\mathrm{C \rightarrow D}\) fast : \(\Delta H\) = –ve",
    "Which of the following represents the above reaction mechanism ?"),
  opts(img(68, 6, (196, 697, 416, 886), "energy profile: A low, first very high hump, two smaller humps, D above A"),
       img(68, 6, (632, 698, 868, 886), "energy profile: A, highest first hump, B above A, two smaller humps, D below A"),
       img(68, 6, (196, 886, 406, 1082), "energy profile: three humps rising in height, D below A"),
       img(68, 6, (632, 886, 878, 1082), "energy profile: A low, three tall humps with the last highest, D above A")),
  ["B"],
  p(img(68, 6, (170, 1105, 398, 1288), "energy profile with first hump marked RDS, ΔH = –ve for later steps, D below A")))

q(69, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In 3,3-dimethylhex-1-en-4-yne, there are_____sp<sup>3</sup>, and _____sp<sup>2</sup> and _____sp hybridised carbon atoms respectively."),
  opts("2, 4, 2", "3, 3, 2", "2, 2, 4", "4, 2, 2"),
  ["D"],
  p(img(69, 7, (170, 148, 400, 277), "H3C–C≡C–C(CH3)2–CH=CH2 with each carbon labelled sp3, sp or sp2"),
    r"sp<sup>3</sup> = 4 , sp<sup>2</sup> = 2 , sp = 2"))

at(7)

q(70, "Thermodynamics",
  p("Which of the following graphs correctly represents the variation of thermodynamic properties of Haber's process ?"),
  opts(img(70, 7, (206, 370, 466, 534), "plot vs T/K: −ΔH/T near 300 falling, −ΔG/T from 100 falling below 0, ΔH flat near −100, ΔS flat near −200"),
       img(70, 7, (636, 370, 890, 534), "plot vs T/K: −ΔH flat near 200, −ΔG/T falling from 100, ΔH/T near −100, ΔS/T near −200"),
       img(70, 7, (206, 538, 464, 710), "plot vs T/K: −ΔG/T near 300 falling, −ΔH/T from 100 falling, ΔH near −100, ΔS near −200"),
       img(70, 7, (634, 538, 916, 710), "plot vs T/K: ΔS and ΔH converging near 100, ΔG/T and −ΔH/T rising from negative values")),
  ["A"],
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\);",
    r"\(\Delta H_R^\circ \lt 0\) (varies negligibly with temperature)",
    r"\(\Delta S_R^\circ \lt 0\) (varies negligibly with temperature)",
    r"\(-\Delta H_R^\circ/T\) decreases as T increases",
    r"\(-\Delta G_R^\circ/T\) (\(\propto K_{eq}\)) decreases as T increases (since reaction is exothermic)."))

q(71, "Solutions",
  p(r"When 1 g each of compounds AB and \(\mathrm{AB_2}\) are dissolved in 15 g of water separately, they increased the boiling point of water by 2.7 K and 1.5 K respectively. The atomic mass of A (in amu) is ____ \(\times 10^{-1}\) (Nearest integer)",
    r"(Given: Molal boiling point elevation constant is 0.5 K kg mol<sup>–1</sup>)"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(\Delta T_b = K_b(m)\)",
    r"For AB \(\Rightarrow \Delta T_b = 0.5 \left[\frac{1}{M_A + M_B}\right] \times \frac{1000}{15} = 2.7\)",
    r"\(M_A + M_B = 12.346\) .....(1)",
    r"For \(\mathrm{AB_2} \Rightarrow \Delta T_b = 0.5 \left[\frac{1}{M_A + 2M_B}\right] \times \frac{1000}{15} = 1.5\)",
    r"\(M_A + 2M_B = 22.22\) .....(2)",
    r"So \(M_A = 2.472\) amu \(\approx 25 \times 10^{-1}\)"))

q(72, "Electrochemistry",
  p(r"0.2% (w/v) solution of NaOH is measured to have resistivity 870.0 mΩ m. The molar conductivity of the solution will be ______ \(\times 10^2\) mS dm<sup>2</sup> mol<sup>–1</sup>. (Nearest integer)"),
  [], {"value": 23, "tolerance": 0},
  p(r"\[\lambda_m = \frac{\left(\frac{1}{\rho}\right) \times 10^{-3}}{M} = \frac{\frac{1}{0.87} \times 10^{-3}}{\frac{0.2 \times 10}{40}} = 2.3 \times 10^{-2}\ \text{S m}^2\ \text{mol}^{-1} = 23 \times 10^2\ \text{mS dm}^2\ \text{mol}^{-1}\]"))

at(8)

q(73, "The d- and f-Block Elements",
  p(r"The spin-only magnetic moment value of \(\mathrm{M^{n+}}\) ion formed among Ni, Zn, Mn and Cu that has the least enthalpy of atomisation is . (in nearest integer)",
    r"Here n is equal to the number of diamagnetic complexes among \(\mathrm{K_2[NiCl_4]}\), \(\mathrm{[Zn(H_2O)_6]Cl_2}\), \(\mathrm{K_3[Mn(CN)_6]}\) and \(\mathrm{[Cu(PPh_3)_3I]}\)"),
  [], {"value": 0, "tolerance": 0},
  p(r"n = 2 (\(\mathrm{[Zn(H_2O)_6]Cl_2}\), \(\mathrm{[Cu(PPh_3)_3I]}\))",
    "Zn has least enthalpy of atomisation (fully filled configuration, so lesser electrons take part in metallic bonding).",
    r"\(\mathrm{Zn^{2+}}\) (3d<sup>10</sup>) \(\Rightarrow \mu = 0\)."))

q(74, "Chemical Kinetics",
  p(r"For the reaction \(\mathrm{A \rightarrow B}\) the following graph was obtained. The time required (in seconds) for the concentration of A to reduce to 2.5 g L<sup>–1</sup> (if the initial concentration of A was 50 g L<sup>–1</sup>) is __________. (Nearest integer)",
    "Given: log 2 = 0.3010",
    img(74, 8, (460, 588, 732, 840), "concentration of A (g/L) versus time (s): decaying curve through 50 at 0, 40 at 5, 30 at 10, 20 at 15 and 10 at 25 s")),
  [], {"value": 43, "tolerance": 0},
  p(r"From the graph the concentration falls from 40 to 20 g L<sup>–1</sup> between 5 s and 15 s and from 20 to 10 g L<sup>–1</sup> between 15 s and 25 s, so the reaction is first order with \(t_{1/2} = 10\) s.",
    r"\[t = \frac{t_{1/2}}{\log 2} \log\frac{[A]_0}{[A]} = \frac{10}{0.3010} \log\frac{50}{2.5} = \frac{10 \times 1.3010}{0.3010} = 43.2 \approx 43\ \text{s}\]"),
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Checked: graph gives first order with t½ = 10 s (40→20 over 5-15 s, 20→10 over 15-25 s), t = 10·log20/log2 = 43.2 s, agrees with NTA. Solution corrected: source only said the graph is not proper.")

q(75, "Hydrocarbons",
  p(img(75, 8, (168, 908, 522, 1002), "2-Bromopentane with alcoholic KOH gives major product P, which with Br2 gives Q"),
    "Consider the above sequence of reactions. 151 g of 2-bromopentane is made to react.",
    "Yield of major product P is 80% whereas Q is 100%.",
    "Mass of product Q obtained is _________g.",
    r"(Given molar mass in g mol<sup>–1</sup> H : 1, C : 12, O : 16, Br : 80)"),
  [], {"value": 184, "tolerance": 0},
  p(img(75, 8, (170, 1115, 692, 1205), "2-bromopentane with alc. KOH gives pent-2-ene (P), which with Br2 gives 2,3-dibromopentane"),
    "Molar mass of 2-Bromopentane is 151 so moles of 2-Bromopentane will be 1.0",
    r"Moles of 'P' = \(1.0 \times 0.8 = 0.8\)",
    "moles of Q = 0.8",
    r"mass of product Q = \(0.8 \times 230 = 184\)",
    "Molar mass of Q is 230."))

paper.save()
