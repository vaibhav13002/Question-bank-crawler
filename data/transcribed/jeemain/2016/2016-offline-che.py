"""JEE Main 2016 (offline, 3 Apr 2016, Code E), Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-offline-che")
q, img, at = paper.q, paper.img, paper.at

at(20)

q(31, "Some Basic Concepts of Chemistry",
  p(r"At 300 K and 1 atm, 15 mL of a gaseous hydrocarbon requires 375 mL air containing 20% \(\mathrm{O_2}\) by volume for combustion. After combustion the gaseous occupy 330 mL. Assuming that the water formed is in liquid form and the volumes were measured at the same temperature and pressure, the formula of the hydrocarbon is :"),
  opts(r"\(\mathrm{C_3H_6}\)", r"\(\mathrm{C_3H_8}\)", r"\(\mathrm{C_4H_8}\)", r"\(\mathrm{C_4H_{10}}\)"),
  ["A", "B", "C", "D"],
  p(r"\(\mathrm{C_xH_y(g) + \left(x + \frac{y}{4}\right)O_2(g) \longrightarrow x\,CO_2(g) + \frac{y}{2}H_2O(\ell)}\)",
    r"Initially: 15 ml of hydrocarbon, 75 ml of \(\mathrm{O_2}\), 0 of \(\mathrm{CO_2}\). After reaction: 0, 0, \(15x\).",
    r"As per problem : \(\frac{15}{1} = \frac{75}{x + \frac{y}{4}}\)",
    r"So, \(x + \frac{y}{4} = 5\) ....(i)",
    r"and \(15x = 330 - 300\), \(x = 2\) ....(ii)",
    r"from eq. (i) &amp; (ii) \(y = 12\)",
    r"In this problem it seems to be there is a printing error if volume of gaseous products after combustion is 345 ml instead of 330 ml.",
    r"\(15x = 345 - 300\), \(x = 3\) &amp; \(x + \frac{y}{4} = 5\) \(\therefore y = 8\)",
    r"\(\mathrm{C_3H_8}\) Ans."),
  status="BONUS",
  key="Career Point answer key: Bonus (marks to all); no option is marked correct",
  note=r"Career Point's answer is Bonus: with 330 mL the working gives \(\mathrm{C_2H_{12}}\), which is not an option. Career Point says a printing error is likely (345 mL instead of 330 mL), which would give \(\mathrm{C_3H_8}\) (option B).")

q(32, "States of Matter",
  p(r"Two closed bulbs of equal volume (V) containing an ideal gas initially at pressure \(p_i\) and temperature \(T_1\) are connected through a narrow tube of negligible volume as shown in the figure below. The temperature of one of the bulbs is then raised to \(T_2\). The final pressure \(p_f\) is :",
    img(32, 20, (375, 1125, 850, 1215),
        "Two equal bulbs, each at temperature T1 and pressure p_i with volume V, joined by a narrow tube; an arrow leads to the same two bulbs where the left stays at T1 and the right is at T2, both at pressure p_f with volume V")),
  opts(r"\(p_i\left(\frac{T_1T_2}{T_1 + T_2}\right)\)", r"\(2p_i\left(\frac{T_1}{T_1 + T_2}\right)\)",
       r"\(2p_i\left(\frac{T_2}{T_1 + T_2}\right)\)", r"\(2p_i\left(\frac{T_1T_2}{T_1 + T_2}\right)\)"),
  ["C"],
  p("Initial condition",
    img(32, 21, (185, 140, 385, 222), "Two bulbs both at T1, each with p_i and V, joined by a narrow tube"),
    r"So, initial mole in both the bulb is same, say \(n\). So, \(n = \frac{p_iV}{RT_i}\)",
    "Final condition",
    img(32, 21, (185, 362, 385, 445), "Two bulbs joined by a narrow tube: left at T1 with n1 moles, right at T2 with n2 moles, both at pressure p_f and volume V"),
    r"So, \(n_1 + n_2 = 2n\) [Total mole must be same]",
    r"\(\frac{P_fV}{RT_1} + \frac{P_fV}{RT_2} = 2\left(\frac{P_iV}{RT_1}\right)\)",
    r"\(P_f\left[\frac{1}{T_1} + \frac{1}{T_2}\right] = \frac{2P_i}{T_1}\)",
    r"\(P_f = 2P_i\left\{\frac{T_2}{T_1 + T_2}\right\}\)"))

at(21)

q(33, "Structure of Atom",
  p(r"A stream of electrons from a heated filament was passed between two charged plates kept at a potential difference V esu. If e and m are charge and mass of an electron, respectively, then the value of \(h/\lambda\) (where \(\lambda\) is wavelength associated with electron wave) is given by :"),
  opts(r"\(meV\)", r"\(2meV\)", r"\(\sqrt{meV}\)", r"\(\sqrt{2meV}\)"),
  ["D"],
  p(r"\(\lambda = \frac{h}{p}\) ....(1)",
    r"\(p = mv\) ....(2)",
    r"\(K.E. = \frac{1}{2}mv^2\)",
    r"\(v = \sqrt{\frac{2KE}{m}}\) .....(3)",
    "from eq. (1), (2) &amp; (3)",
    r"\(\lambda = \frac{h}{m\sqrt{\frac{2KE}{m}}}\)",
    r"\(\lambda = \frac{h}{\sqrt{2mKE}}\) ....(4)",
    "If electron is accelerated by potential difference of V then its K.E. is given as follows",
    r"\(K.E. = eV\) ....(5)",
    "from eq. (4) and (5)",
    r"\(\lambda = \frac{h}{\sqrt{2meV}}\)",
    r"\(\frac{h}{\lambda} = \sqrt{2meV}\)"))

at(22)

q(34, "Chemical Bonding and Molecular Structure",
  p("The species in which the N atom is in a state of sp hybridization is :"),
  opts(r"\(\mathrm{NO_2^+}\)", r"\(\mathrm{NO_2^-}\)", r"\(\mathrm{NO_3^-}\)", r"\(\mathrm{NO_2}\)"),
  ["A"],
  p(r"In \(\mathrm{NO_2^+}\), 'N' has zero lone pair and two bond pairs (\(\sigma\)-bond). Hence, hybridization is sp."))

q(35, "Thermodynamics",
  p(r"The heats of combustion of carbon and carbon monoxide are \(-393.5\) and \(-283.5\ \mathrm{kJ\ mol^{-1}}\), respectively. The heat of formation (in kJ) of carbon monoxide per mole is :"),
  opts(r"\(110.5\)", r"\(676.5\)", r"\(-676.5\)", r"\(-110.5\)"),
  ["D"],
  p("Given",
    r"\(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g)}\), \(\Delta H_1 = -393.5\) kJ/mol",
    r"\(\mathrm{CO(g) + \frac{1}{2}O_2(g) \longrightarrow CO_2(g)}\), \(\Delta H_2 = -283.5\) kJ/mol",
    "Object reaction,",
    r"\(\mathrm{C(s) + \frac{1}{2}O_2(g) \longrightarrow CO(g)}\), \(\Delta H = ?\)",
    "eq (i) - eq (ii)",
    r"\(\Delta H = \Delta H_1 - \Delta H_2 = -393.5 + 283.5 = -110\) kJ/mol."))

q(36, "Solutions",
  p(r"18 g glucose (\(\mathrm{C_6H_{12}O_6}\)) is added to 178.2 g water. The vapour pressure of water (in torr) for this aqueous solution is:"),
  opts("7.6", "76.0", "752.4", "759.0"),
  ["C"],
  p(r"We assume the solution is prepared at boiling point temperature of water",
    r"\(\therefore P^\circ = 760\) mm Hg",
    r"\(\frac{P^\circ - P_s}{P^\circ} = \frac{n}{n + N}\)",
    r"\(\frac{760 - P_s}{760} = \frac{0.1}{9.9 + 0.1}\)",
    r"\(1 - \frac{P_s}{760} = \frac{0.1}{10}\)",
    r"\(1 - 0.01 = \frac{P_s}{760}\)",
    r"\(P_s = 752.4\) mm Hg or torr."))

at(23)

q(37, "Equilibrium",
  p(r"The equilibrium constant at 298 K for a reaction \(\mathrm{A + B \rightleftharpoons C + D}\) is 100. If the initial concentration of all the four species were 1 M each, then equilibrium concentration of D (in \(\mathrm{mol\ L^{-1}}\)) will be :"),
  opts("0.182", "0.818", "1.818", "1.182"),
  ["C"],
  p(r"\(\mathrm{A + B \rightleftharpoons C + D}\)",
    r"At \(t = 0\): 1, 1, 1, 1. At equilibrium: \(1-x\), \(1-x\), \(1+x\), \(1+x\).",
    r"At the given state \(Q = 1\); therefore \(Q \lt K\) \(\therefore\) reaction will move in forward direction.",
    r"So, \(100 = \frac{(1+x)(1+x)}{(1-x)(1-x)}\)",
    r"\(10 = \frac{1+x}{1-x}\)",
    r"\(10 - 10x = 1 + x\)",
    r"\(11x = 9\)",
    r"\(x = \frac{9}{11}\)",
    r"So, \([D] = 1 + x = 1 + \frac{9}{11} = \frac{20}{11} = 1.818\) M"))

at(24)

q(38, "Electrochemistry",
  p("Galvanization is applying a coating of :"),
  opts("Pb", "Cr", "Cu", "Zn"),
  ["D"],
  p(r"In Galvanization Zn coating is applied on iron.",
    r"\(E^0_{\mathrm{OX\ Zn}} &gt; E^0_{\mathrm{OX\ Fe}}\)"))

q(39, "Chemical Kinetics",
  p(r"Decomposition of \(\mathrm{H_2O_2}\) follows a first order reaction. In fifty minutes the concentration of \(\mathrm{H_2O_2}\) decreases from 0.5 to 0.125 M in one such decomposition. When the concentration of \(\mathrm{H_2O_2}\) reaches 0.05 M, the rate of formation of \(\mathrm{O_2}\) will be :"),
  opts(r"\(6.93 \times 10^{-2}\ \mathrm{mol\ min^{-1}}\)", r"\(6.93 \times 10^{-4}\ \mathrm{mol\ min^{-1}}\)",
       r"\(2.66\ \mathrm{L\ min^{-1}}\) at STP", r"\(1.34 \times 10^{-2}\ \mathrm{mol\ min^{-1}}\)"),
  ["B"],
  p(r"Here solution is given assuming unit of rate is the option to be \(\mathrm{mol\ L^{-1}\ min^{-1}}\).",
    r"For 1st order reaction, \(K = \frac{1}{50}\ln\frac{0.5}{0.125}\)",
    r"\(K = \frac{\ln 4}{50}\ \mathrm{min^{-1}}\)",
    r"Now, \(R = K[\mathrm{H_2O_2}]^1\)",
    r"\(R = \left(\frac{\ln 4}{50}\right) \times 0.05\ \mathrm{M\ min^{-1}}\)",
    r"\(R = 2 \times 0.693 \times 10^{-3}\ \mathrm{mol\ lit^{-1}\ min^{-1}}\)",
    r"And, \(\mathrm{H_2O_2 \longrightarrow H_2O + \frac{1}{2}O_2}\)",
    r"So rate of reaction, \(R = \frac{R_{\mathrm{O_2}}\ (\text{Rate of formation of } \mathrm{O_2})}{\left(\frac{1}{2}\right)}\)",
    r"Or \(R_{\mathrm{O_2}} = \frac{1}{2}R = \frac{2 \times 0.693 \times 10^{-3}}{2}\ \mathrm{mol\ L^{-1}\ min^{-1}}\)",
    r"\(R_{\mathrm{O_2}} = 6.93 \times 10^{-4}\ \mathrm{mol\ L^{-1}\ min^{-1}}\)"))

at(25)

q(40, "Surface Chemistry",
  p(r"For a linear plot of \(\log(x/m)\) versus \(\log p\) in a Freundlich adsorption isotherm, which of the following statements is correct ? (k and n are constants)"),
  opts(r"Both \(k\) and \(1/n\) appear in the slope term", r"\(1/n\) appears as the intercept",
       r"Only \(1/n\) appears as the slope", r"\(\log(1/n)\) appears as the intercept"),
  ["C"],
  p(r"\(\frac{x}{m} = KP^{1/n}\)",
    r"\(\log\frac{x}{m} = \frac{1}{n}\log P + \log K\)",
    r"\(\therefore\) Slope is \(\frac{1}{n}\)"))

q(41, "Classification of Elements and Periodicity in Properties",
  p("Which of the following atoms has the highest first ionization energy ?"),
  opts("Rb", "Na", "K", "Sc"),
  ["D"],
  p("Order of first ionization energy : Sc &gt; Na &gt; K &gt; Rb"))

q(42, "General Principles and Processes of Isolation of Elements",
  p("Which one of the following ores is best concentrated by froth floatation method ?"),
  opts("Magnetite", "Siderite", "Galena", "Malachite"),
  ["C"],
  p("Froth floatation method is mainly used for sulphide ores",
    r"Magnetite \(\rightarrow \mathrm{Fe_3O_4}\)",
    r"Siderite \(\rightarrow \mathrm{FeCO_3}\)",
    r"Galena \(\rightarrow \mathrm{PbS}\)",
    r"Malachite \(\rightarrow \mathrm{Cu(OH)_2 \cdot CuCO_3}\)"))

q(43, "Hydrogen",
  p(r"Which one of the following statements about water is <b>FALSE</b> ?"),
  opts("Water is oxidized to oxygen during photosynthesis", "Water can act both as an acid and as a base",
       "There is extensive intramolecular hydrogen bonding in the condensed phase",
       "Ice formed by heavy water sinks in normal water"),
  ["C"],
  p("In water, there is intermolecular hydrogen bonding, not intramolecular hydrogen bonding"))

at(26)

q(44, "The s-Block Elements",
  p("The main oxides formed on combustion of Li, Na and K in excess of air are, respectively :"),
  opts(r"\(\mathrm{Li_2O}\), \(\mathrm{Na_2O}\) and \(\mathrm{KO_2}\)", r"\(\mathrm{LiO_2}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{K_2O}\)",
       r"\(\mathrm{Li_2O_2}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{KO_2}\)", r"\(\mathrm{Li_2O}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{KO_2}\)"),
  ["D"],
  p(r"\(\mathrm{2Li + \frac{1}{2}O_{2(excess)} \xrightarrow{\Delta} Li_2O}\)",
    r"\(\mathrm{2Na + O_{2(excess)} \xrightarrow{\Delta} Na_2O_2}\)",
    r"\(\mathrm{K + O_{2(excess)} \xrightarrow{\Delta} KO_2}\)"))

q(45, "The p-Block Elements",
  p("The reaction of zinc with dilute and concentrated nitric acid, respectively, produces :"),
  opts(r"\(\mathrm{N_2O}\) and \(\mathrm{NO_2}\)", r"\(\mathrm{NO_2}\) and \(\mathrm{NO}\)", r"\(\mathrm{NO}\) and \(\mathrm{N_2O}\)", r"\(\mathrm{NO_2}\) and \(\mathrm{N_2O}\)"),
  ["A"],
  p(r"\(\mathrm{Zn + HNO_{3(dil)} \longrightarrow Zn(NO_3)_2 + NH_4NO_3 + H_2O}\), and \(\mathrm{NH_4NO_3}\) on heating (\(\Delta\)) gives \(\mathrm{N_2O\uparrow}\)",
    r"\(\mathrm{Zn + HNO_{3(conc.)} \longrightarrow Zn(NO_3)_2 + NO_2\uparrow + H_2O}\)"))

q(46, "The p-Block Elements",
  p(r"The pair in which phosphorous atoms have a formal oxidation state of +3 is :"),
  opts("Orthophosphorous and pyrophosphorous acids", "Pyrophosphorous and hypophosphoric acids",
       "Orthophosphorous and hypophosphoric acids", "Pyrophosphorous and pyrophosphoric acids"),
  ["A"],
  p(r"Orthophosphorous acid is \(\mathrm{H_3PO_3}\) and Pyrophosphorous acid is \(\mathrm{H_4P_2O_5}\). In both compounds, oxidation state of 'P' is +3"))

q(47, "The Solid State",
  p("Which of the following compounds is metallic and ferromagnetic ?"),
  opts(r"\(\mathrm{TiO_2}\)", r"\(\mathrm{CrO_2}\)", r"\(\mathrm{VO_2}\)", r"\(\mathrm{MnO_2}\)"),
  ["B"],
  p(r"Ferromagnetic materials are Fe, Co, Ni, Gd, \(\mathrm{CrO_2}\) etc."))

at(27)

q(48, "Coordination Compounds",
  p("The pair having the same magnetic moment is :", "[At. No. : Cr = 24, Mn = 25, Fe = 26, Co = 27]"),
  opts(r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\) and \(\mathrm{[CoCl_4]^{2-}}\)", r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\) and \(\mathrm{[Fe(H_2O)_6]^{2+}}\)",
       r"\(\mathrm{[Mn(H_2O)_6]^{2+}}\) and \(\mathrm{[Cr(H_2O)_6]^{2+}}\)", r"\(\mathrm{[CoCl_4]^{2-}}\) and \(\mathrm{[Fe(H_2O)_6]^{2+}}\)"),
  ["B"],
  p(r"\(\mathrm{[Cr(H_2O)_6]^{+2}}\)",
    r"\(\mathrm{Cr^{+2}} = [\mathrm{Ar}]\ 4s^03d^4\)",
    img(48, 27, (185, 470, 805, 595), "Orbital diagram for Cr2+: 3d boxes with four single up arrows and one empty box, then empty 4s, 4p and 4d boxes; the 4s, 4p and 4d boxes are bracketed together as sp3d2"),
    "It has 4 unpaired electrons",
    r"\(\mathrm{[Fe(H_2O)_6]^{+2}}\)",
    r"\(\mathrm{Fe^{+2}} = [\mathrm{Ar}]\ 4s^03d^6\)",
    img(48, 27, (185, 710, 805, 830), "Orbital diagram for Fe2+: 3d boxes with one pair of opposite arrows then four single up arrows, then empty 4s, 4p and 4d boxes; the 4s, 4p and 4d boxes are bracketed together as sp3d2"),
    "It has 4 unpaired electrons"))

q(49, "Coordination Compounds",
  p("Which one of the following complexes shows optical isomerism ?"),
  opts(r"\(\mathrm{[Co(NH_3)_3Cl_3]}\)", r"\(\mathrm{cis[Co(en)_2Cl_2]Cl}\)", r"\(\mathrm{trans[Co(en)_2Cl_2]Cl}\)", r"\(\mathrm{[Co(NH_3)_4Cl_2]Cl}\)"),
  ["B"],
  p(r"\(\mathrm{cis\text{-}[Co(en)_2Cl_2]Cl}\) shows optical isomerism. It's general case is \(\mathrm{M(aa)_2b_2}\)",
    img(49, 27, (435, 1150, 800, 1320),
        "Two octahedral Co(2+) complexes, each with two en ligands and two cis Cl ligands, drawn as mirror images on either side of a vertical mirror line", level=225),
    "Mirror image is non-super imposable. Hence, this compound is optically active."))

at(28)

q(50, "Environmental Chemistry",
  p("The concentration of fluoride, lead, nitrate and iron in a water sample from an underground lake was found to be 1000 ppb, 40 ppb, 100 ppm and 0.2 ppm, respectively. This water is unsuitable for drinking due to high concentration of :"),
  opts("Fluoride", "Lead", "Nitrate", "Iron"),
  ["C"],
  p("Upper limits: Fluoride 2 ppm or 2000 ppb; Lead 0.05 ppm or 50 ppb; Nitrate 50 ppm; Fe 0.2 ppm",
    "In water sample, concentration of nitrate is higher than upper limit. Hence, this water is unsuitable for drinking."))

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The distillation technique most suited for separating glycerol from spent-lye in the soap industry is :"),
  opts("Simple distillation", "Fractional distillation", "Steam distillation", "Distillation under reduced pressure"),
  ["D"],
  p("Distillation under reduced pressure is the technique most suited for separation of Glycerol from Spent-lye (Soap Solution obtain from basic hydrolysis of fats)",
    "(Mentioned in NCERRT in chapter purification methods)"))

q(52, "Hydrocarbons",
  p("The product of the reaction given below is :",
    img(52, 28, (180, 872, 375, 955),
        "Cyclohexene with a substituent at the ring carbon opposite the double bond (shown as a vertical line with a crossbar), treated with 1. NBS/hv then 2. H2O/K2CO3, giving X")),
  opts(img(52, 28, (215, 960, 295, 1045), "Cyclohexene ring with the double bond at the top right and the same substituent at the bottom, no other group"),
       img(52, 28, (467, 960, 575, 1045), "The same cyclohexene ring with an OH group on the carbon next to the double bond"),
       img(52, 28, (729, 960, 815, 1045), "The same cyclohexene ring with a C=O (ketone) on the carbon next to the double bond"),
       img(52, 28, (962, 960, 1075, 1045), "The same cyclohexene ring with a CO2H group on the carbon next to the double bond")),
  ["B"],
  p(img(52, 28, (180, 1175, 585, 1395),
        "Allylic bromination by free radical mechanism: NBS/hv converts the cyclohexene to an allylic radical shown in two resonance forms, which gives the allylic bromide; H2O/K2CO3 (nucleophilic substitution) then converts the bromide to the allylic alcohol, the product with OH next to the double bond")))

at(29)

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The absolute configuration of",
    img(53, 29, (180, 140, 360, 290),
        "Fischer projection with CO2H at the top, then H on the left and OH on the right, then H on the left and Cl on the right, and CH3 at the bottom"),
    "is :"),
  opts("(2R, 3S)", "(2S, 3R)", "(2S, 3S)", "(2R, 3R)"),
  ["B"],
  p(img(53, 29, (180, 450, 850, 800),
        "Priorities numbered on the Fischer projection (C1 is CO2H, C2 has OH, C3 has Cl, C4 is CH3), giving 2S 3R; two redrawn views show a clockwise path but with the lowest priority group on the vertical line, so the configuration is S at the second carbon, and an anticlockwise path with the same caveat, so it is R at the third carbon")))

q(54, "Haloalkanes and Haloarenes",
  p("2-chloro-2-methylpentane on reaction with sodium methoxide in methanol yields :",
    r"(a) \(\mathrm{C_2H_5CH_2C(CH_3)_2OCH_3}\)",
    r"(b) \(\mathrm{C_2H_5CH_2C(CH_3){=}CH_2}\)",
    r"(c) \(\mathrm{C_2H_5CH{=}C(CH_3)_2}\)"),
  opts("All of these", "(a) and (c)", "(c) only", "(a) and (b)"),
  ["A"],
  p(img(54, 29, (180, 1130, 780, 1415),
        "2-chloro-2-methylpentane (CH3CH2CH2C(CH3)2Cl) with NaOCH3/CH3OH gives three products: CH3CH2CH=C(CH3)2 and CH3CH2CH2C(CH3)=CH2 by elimination, and CH3CH2CH2C(CH3)2OCH3 by substitution")))

at(30)

q(55, "Hydrocarbons",
  p(r"The reaction of propene with HOCl (\(\mathrm{Cl_2 + H_2O}\)) proceeds through the intermediate :"),
  opts(r"\(\mathrm{CH_3{-}CH^+{-}CH_2{-}OH}\)", r"\(\mathrm{CH_3{-}CH^+{-}CH_2{-}Cl}\)",
       r"\(\mathrm{CH_3{-}CH(OH){-}CH_2^+}\)", r"\(\mathrm{CH_3{-}CHCl{-}CH_2^+}\)"),
  ["B"],
  p(img(55, 30, (180, 330, 970, 440),
        "Propene with Cl2 + H2O (HOCl) gives the carbocation CH3-CH(+)-CH2Cl, which goes through a chloronium-bridged form and with OH(-) gives CH3-CH(OH)-CH2-Cl"),
    r"Ans. is (2) \(\mathrm{CH_3{-}CH^+{-}CH_2{-}Cl}\)"))

q(56, "Amines",
  p(r"In the Hofmann bromamide degradation reaction, the number of moles of NaOH and \(\mathrm{Br_2}\) used per mole of amine produced are :"),
  opts(r"One mole of NaOH and one mole of \(\mathrm{Br_2}\).", r"Four moles of NaOH and two moles of \(\mathrm{Br_2}\)",
       r"Two moles of NaOH and two moles of \(\mathrm{Br_2}\).", r"Four moles of NaOH and one mole of \(\mathrm{Br_2}\)."),
  ["D"],
  p(img(56, 30, (180, 840, 1110, 1345),
        "Hofmann bromamide degradation of benzamide: the first mole of NaOH removes an N-H proton, Br2 brominates the nitrogen to give the N-bromoamide, the second mole of NaOH removes the other N-H proton, loss of bromide with Wolff-type rearrangement gives phenyl isocyanate, and two more moles of NaOH give aniline, carbon dioxide and water"),
    r"Total (4) moles of NaOH and 1 mole of \(\mathrm{Br_2}\) is required for conversion from benzamide to per mole of amine"))

at(31)

q(57, "Polymers",
  p("Which of the following statements about low density polythene is FALSE?"),
  opts("Its synthesis requires high pressure.", "It is a poor conductor of electricity.",
       "Its synthesis requires dioxygen or a peroxide initiator as a catalyst.", "It is used in the manufacture of buckets, dust-bins etc."),
  ["D"],
  p("(1) Its synthesis requires high pressure : <b>TRUE</b>",
    "(2) Low density polythene is not poor conductor of electricity so it is : <b>TRUE</b>",
    "(3) Its synthesis requires dioxygen or a peroxide initiator as a catalyst : <b>TRUE</b>",
    "(4) It is used in the manufacture of buckets, dust-bins etc : <b>FALSE</b>"))

q(58, "Biomolecules",
  p("Thiol group is present in :"),
  opts("Cytosine", "Cystine", "Cysteine", "Methionine"),
  ["C"],
  p(r"Thiol (\(\mathrm{-SH}\)) group is present in cysteine Amino Acid",
    "Structure of Cysteine :",
    img(58, 31, (185, 820, 490, 995),
        "Fischer projection of cysteine: HOOC at the left, NH2 at the right, H at the top and CH2-SH at the bottom")))

q(59, "Chemistry in Everyday Life",
  p("Which of the following is an anionic detergent?"),
  opts("Sodium stearate", "Sodium lauryl sulphate", "Cetyltrimethyl ammonium bromide", "Glyceryl oleate"),
  ["B"],
  p("Sodium lauryl sulphate is an example of anionic detergent"))

at(32)

q(60, "Practical Chemistry",
  p("The hottest region of Bunsen flame shown in the figure below is :",
    img(60, 32, (535, 135, 705, 390),
        "A Bunsen flame on a burner tube with four labelled regions: region 1 at the base, region 2 at the top of the small inner cone, region 3 in the middle of the flame and region 4 at the tip")),
  opts("region 1", "region 2", "region 3", "region 4"),
  ["B"],
  p(img(60, 32, (505, 485, 805, 735),
        "The same Bunsen flame with region 2, at the top of the inner cone, marked as the hottest region"),
    "The very top of the inner cone is Hottest because when you have a definite inner cone, that's when there is the most air flow through the Bunsen burner and the most heat and that is concentrated at the tip of inner cone."))

paper.save()
