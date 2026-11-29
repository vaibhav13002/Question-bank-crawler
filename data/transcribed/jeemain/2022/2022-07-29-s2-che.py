"""29 Jul 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-29-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"Consider the reaction",
    r"\(\mathrm{4\,HNO_3(l) + 3\,KCl(s) \longrightarrow Cl_2(g) + NOCl(g) + 2\,H_2O(g) + 3\,KNO_3(s)}\)",
    r"The amount of \(\mathrm{HNO_3}\) required to produce 110.0 g of \(\mathrm{KNO_3}\) is",
    "(Given: Atomic masses of H, O, N and K are 1, 16, 14 and 39, respectively.)"),
  opts("32.2 g", "69.4 g", "91.5 g", "162.5 g"),
  ["C"],
  p(r"\(\mathrm{3KCl + 4HNO_3 \longrightarrow Cl_2(g) + 3KNO_3 + NOCl}\)",
    r"Moles of \(\mathrm{KNO_3}\) formed \(= \frac{110}{101}\); moles of \(\mathrm{HNO_3}\) used \(= \frac{4}{3}\left[\frac{110}{101}\right]\)",
    r"Mass of \(\mathrm{HNO_3}\) used \(= \left[\frac{4}{3} \times \frac{110}{101}\right] \times 63 = 91.485\) g"))

q(2, "Structure of Atom",
  p("Given below are the quantum numbers for 4 electrons.",
    r"A. \(n = 3,\ l = 2,\ m_l = 1,\ m_s = +1/2\)",
    r"B. \(n = 4,\ l = 1,\ m_l = 0,\ m_s = +1/2\)",
    r"C. \(n = 4,\ l = 2,\ m_l = -2,\ m_s = -1/2\)",
    r"D. \(n = 3,\ l = 1,\ m_l = -1,\ m_s = +1/2\)",
    "The correct order of increasing energy is"),
  opts(r"D \(\lt\) B \(\lt\) A \(\lt\) C", r"D \(\lt\) A \(\lt\) B \(\lt\) C", r"B \(\lt\) D \(\lt\) A \(\lt\) C", r"B \(\lt\) D \(\lt\) C \(\lt\) A"),
  ["B"],
  p(r"Greater the value of \((n + \ell)\) greater is energy."))

q(3, "Thermodynamics",
  p(r"\(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g) + 400\ kJ}\)",
    r"\(\mathrm{C(s) + \frac{1}{2}O_2(g) \longrightarrow CO(g) + 100\ kJ}\)",
    r"When coal of purity 60% is allowed to burn in presence of insufficient oxygen, 60% of carbon is converted into 'CO' and the remaining is converted into 'CO<sub>2</sub>'.",
    "The heat generated when 0.6 kg of coal is burnt is ________."),
  opts("1600 kJ", "3200 kJ", "4400 kJ", "6600 kJ"),
  ["D"],
  p(r"Mass of carbon \(= (0.6 \times 10^3)\frac{60}{100} = \frac{600 \times 60}{100} = 360\) gram",
    r"60% of carbon \(\Rightarrow \frac{360 \times 60}{100} = 216\) gram",
    r"(1) \(\mathrm{C(s) + \frac{1}{2}O_2 \longrightarrow CO(g)}\); \(\Delta H^\circ = -100\) kJ/mole",
    r"\(\Delta H = (-100)\frac{216}{12} = -1800\) kJ",
    r"(2) \(\mathrm{C(s) + O_2 \longrightarrow CO_2(g)}\); \(\Delta H^\circ = -400\) kJ/mole",
    r"The remaining carbon is 144 g, so \(\Delta H = (-400) \times \frac{144}{12} = -4800\) kJ",
    r"Total heat released \(= (1800 + 4800) = 6600\) kJ"))

at(3)

q(4, "Equilibrium",
  p(r"200 mL of 0.01 M HCl is mixed with 400 mL of 0.01M \(\mathrm{H_2SO_4}\). The pH of the mixture is __.",
    "Given: log 2 = 0.30, log 3 = 0.48, log 5 = 0.70, log 7 = 0.84, log 11 = 1.04"),
  opts("1.14", "1.78", "2.34", "3.02"),
  ["B"],
  p(r"\([\mathrm{H^+}] = \frac{0.01 \times 200 + 2 \times 0.01 \times 400}{600} = \frac{0.01 + 2 \times 0.01 \times 2}{3} = \frac{0.01 + 0.04}{3} = \frac{5}{3} \times 10^{-2}\)",
    r"\(\mathrm{pH} = -\log[\mathrm{H^+}] = -\log\left(\frac{5}{3} \times 10^{-2}\right) = -[\log 5 - \log 3 - 2]\)",
    r"\(= -0.7 + 0.48 + 2 = 2.48 - 0.7 = 1.78\)"))

at(4)

q(5, "Surface Chemistry",
  p("Given below are the critical temperatures of some of the gases:",
    img(5, 4, (305, 165, 845, 355), "table of critical temperature in K: He 5.2, CH4 190.0, CO2 304.2, NH3 405.5", level=215),
    "The gas showing least adsorption on a definite amount of charcoal is"),
  opts("He", r"\(\mathrm{CH_4}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{NH_3}\)"),
  ["A"],
  p("Greater the value of critical temperature greater is adsorption as He has least critical temperature so it adsorb least."))

q(6, "General Principles and Processes of Isolation of Elements",
  p("In liquation process used for tin (Sn), the metal"),
  opts("is reacted with acid.", "is dissolved in water.", "is brought to molten form which is made to flow on a slope.", r"is fused with NaOH."),
  ["C"],
  p("<strong>Liquation</strong>",
    "In this method a low melting metal like tin can be made to flow on a sloping surface. In this way it is separated from higher melting impurities"))

q(7, "Hydrogen",
  p("Given below are two statements.",
    "Statement I: Stannane is an example of a molecular hydride.",
    "Statement II: Stannane is a planar molecule.",
    r"In the light of the above statement, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."),
  ["C"],
  p(r"Stannane \(\Rightarrow \mathrm{SnH_4}\), a central Sn atom bonded to four H atoms.",
    r"\(\Rightarrow\) It is tetrahedral molecule"))

at(5)

q(8, "The s-Block Elements",
  p("Portland cement contains 'X' to enhance the setting time. What is 'X'?"),
  opts(r"\(\mathrm{CaSO_4 \cdot \frac{1}{2}H_2O}\)", r"\(\mathrm{CaSO_4 \cdot 2H_2O}\)", r"\(\mathrm{CaSO_4}\)", r"\(\mathrm{CaCO_3}\)"),
  ["B"],
  p("Gypsum is added in portland cement to slow down the process of setting of the cement so that it gets sufficient time to hardened."))

q(9, "Practical Chemistry",
  p("When borax is heated with CoO on a platinum loop, blue coloured bead formed is"),
  opts(r"\(\mathrm{B_2O_3}\)", r"\(\mathrm{Co(BO_2)_2}\)", r"\(\mathrm{CoB_4O_7}\)", r"\(\mathrm{Co[B_4O_5(OH)_4]}\)"),
  ["B"],
  p(r"\(\mathrm{CoO + B_2O_3 \longrightarrow Co(BO_2)_2}\)"))

q(10, "The d- and f-Block Elements",
  p(r"Which of the following 3d-metal ion will give the lowest enthalpy of hydration (\(\Delta_{hyd}H\)) when dissolved in water ?"),
  opts(r"\(\mathrm{Cr^{2+}}\)", r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Fe^{2+}}\)", r"\(\mathrm{Co^{2+}}\)"),
  ["B"],
  p(r"\(\Delta H^\circ_{hyd}\) (kJ/mole): (i) \(\mathrm{Cr^{2+}}\): \(-1925\); (ii) \(\mathrm{Mn^{2+}}\): \(-1862\); (iii) \(\mathrm{Fe^{2+}}\): \(-1998\); (iv) \(\mathrm{Co^{2+}}\): \(-2079\)"))

at(6)

q(11, "Coordination Compounds",
  p(r"Octahedral complexes of copper(II) undergo structural distortion (Jahn-Teller). Which one of the given copper (II) complexes will show the maximum structural distortion?(en \(-\) ethylenediamine; \(\mathrm{H_2N{-}CH_2{-}CH_2{-}NH_2}\))"),
  opts(r"\(\mathrm{[Cu(H_2O)_6]SO_4}\)", r"\(\mathrm{[Cu(en)(H_2O)_4]SO_4}\)", r"cis-\(\mathrm{[Cu(en)_2Cl_2]}\)", r"trans-\(\mathrm{[Cu(en)_2Cl_2]}\)"),
  ["A"],
  p(r"According to John teller any nonlinear molecular system in a degenerate electronic state will be unstable and will undergo some kind of distortion which will lower its symmetry and energy and split the degenerate state.",
    r"In case of octahedral \(d^9\) configuration, the last electron may occupy either \(d_{z^2}\) or \(d_{x^2-y^2}\) orbitals of \(e_g\) set.",
    r"If it occupies \(d_{z^2}\) orbital most of the electron density will be concentrated between the metal and the two ligands on the z axis. Thus there will be greater electrostatic repulsion associated with these ligands than with the other four on xy plane.",
    r"The Jahn Teller effect is mostly observed in octahedral environments. The considerable distortions are usually observed in high spin \(d^4\), low spin \(d^7\) and \(d^9\) configuration."))

q(12, "Environmental Chemistry",
  p("Dinitrogen is a robust compound, but reacts at high altitudes to form oxides. The oxide of nitrogen that can damage plant leaves and retard photosynthesis is"),
  opts(r"NO", r"\(\mathrm{NO_3^-}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{NO_2^-}\)"),
  ["C"],
  p(r"High concentration of \(\mathrm{NO_2}\) can damage plant leaves and retard photosynthesis."))

at(7)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Correct structure of \(\gamma\)-methylcyclohexane carbaldehyde is"),
  opts(img(13, 7, (201, 165, 455, 335), "cyclohexane ring with a methyl group at the upper left and a CHO group at the upper right, the two on carbons separated by one ring carbon (1,3-positions)", level=215),
       img(13, 7, (560, 165, 880, 328), "cyclohexane ring with a methyl group at the upper left and a CH2-CHO group at the upper right, on carbons 1,3 to each other", level=215),
       img(13, 7, (207, 335, 455, 490), "cyclohexane ring with a methyl group and a CHO group on adjacent ring carbons (1,2-positions)", level=215),
       img(13, 7, (566, 335, 850, 490), "cyclohexane ring with a methyl group and a CH2-CHO group on adjacent ring carbons (1,2-positions)", level=215)),
  ["A"],
  p(img(13, 7, (170, 580, 330, 690), "cyclohexane carbaldehyde with the ring carbon bearing CHO marked alpha, the next carbon beta and the next, carrying the methyl group, gamma", level=215)))

q(14, "Haloalkanes and Haloarenes",
  p(r"Compound 'A' undergoes following sequence of reactions to give compound 'B'. The correct structure and chirality of compound 'B' is",
    r"[where Et is \(\mathrm{-C_2H_5}\)]",
    img(14, 7, (185, 825, 600, 915), "2-bromo-3-methylbutane drawn as a skeletal structure with Br on the second carbon, treated with (i) Mg, Et2O and then (ii) D2O to give B", level=215)),
  opts(img(14, 7, (210, 925, 400, 1040), "skeletal structure of 2-deuterio-3-methylbutane, D on the second carbon") + ", Achiral",
       img(14, 7, (610, 930, 800, 1045), "skeletal structure of 3-methylbutan-2-ol with OD in place of OH") + ", Chiral",
       img(14, 7, (210, 1052, 394, 1160), "skeletal structure of 2-deuterio-3-methylbutane, D on the second carbon") + ", Chiral",
       img(14, 7, (620, 1070, 855, 1150), "skeletal structure of 3-methylbutan-1-ol with OD in place of OH") + ", Achiral"),
  ["C"],
  p(img(14, 7, (170, 1195, 700, 1262), "2-bromo-3-methylbutane with (1) Mg/Et2O and (2) D2O gives 2-deuterio-3-methylbutane, whose deuterium-bearing carbon is marked with an asterisk as a chiral centre; chiral", level=215)))

at(8)

q(15, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements.",
    "Statement I: The compound " + img(15, 8, (486, 136, 621, 370), "compound A: a carbon bearing NO2 (wedge) and H (hashed) joined to a CH=CH-CH3 group with a Z (cis) double bond on one side and an E (trans) double bond on the other, i.e. CH3-CH=CH-CH(NO2)-CH=CH-CH3 with one double bond cis and the other trans", level=215) + " is optically active.",
    "Statement II: " + img(15, 8, (338, 390, 541, 552), "the mirror image of compound A: the same CH3-CH=CH-CH(NO2)-CH=CH-CH3 skeleton drawn with NO2 on a hashed bond and H on a wedge, which is the claimed mirror image", level=215) + " is mirror image of above compound A.",
    "In the light of the above statement, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["C"],
  p(img(15, 8, (170, 876, 275, 1015), "compound A with its chiral carbon marked with an asterisk, bearing a wedge NO2, an H, and two different alkenyl arms (one E, one Z)", level=215),
    "(A) is optically active."))

q(16, "Hydrocarbons",
  p(r"When enthanol is heated with conc. \(\mathrm{H_2SO_4}\), a gas is produced. The compound formed, when this gas is treated with cold dilute aqueous solution of Baeyer's reagent, is"),
  opts("formaldehyde", "formic acid", "glycol", "ethanoic acid"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}OH \xrightarrow[\Delta]{Conc.\ H_2SO_4} CH_2{=}CH_2 \xrightarrow{Cold\ dil\ solution\ of\ Bayers\ reagent} OH{-}CH_2{-}CH_2{-}OH}\) (glycol)"))

at(9)

q(17, "Amines",
  p("The Hinsberg reagent is"),
  opts(img(17, 9, (230, 270, 460, 450), "benzenesulfonyl chloride: a benzene ring bonded to a sulfur atom carrying two double-bonded oxygens and a chlorine", level=215),
       img(17, 9, (235, 455, 445, 570), "benzenediazonium chloride: a benzene ring bonded to N2+ with Cl- as counter-ion", level=215),
       img(17, 9, (235, 575, 455, 730), "potassium phthalimide: a benzene ring fused to a five-membered ring with two C=O groups and N- K+", level=215),
       img(17, 9, (235, 735, 600, 890), "4-hydroxyazobenzene: a benzene ring with OH para to an N=N bridge linked to a second benzene ring", level=215)),
  ["A"],
  p(r"Hinsberg reagent is benzenesulfonyl chloride, \(\mathrm{C_6H_5SO_2Cl}\)."))

q(18, "Polymers",
  p("Which of the following is <strong>NOT</strong> a natural polymer?"),
  opts("Protein", "Starch", "Rubber", "Rayon"),
  ["D"],
  p("Starch, Protein, Rubber are natural polymer.",
    "Rayon is a semi-synthetic fiber, made from natural sources of regenerated cellulose, such as wood and related agricultural products."))

at(10)

q(19, "Biomolecules",
  p("Given below are two statements. One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A</strong>: Amylose is insoluble in water.",
    "<strong>Reason R</strong>: Amylose is a long linear molecule with more than 200 glucose units.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       "Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       "<strong>A</strong> is correct but <strong>R</strong> is not correct",
       "<strong>A</strong> is not correct but <strong>R</strong> is correct."),
  ["D"],
  p("Amylose is soluble in water and long unbranched chain polymer with more than 200 glucose units.",
    img(19, 10, (170, 675, 700, 935), "structure of amylose: repeating alpha-D-glucose units joined by alpha(1 to 4) glucosidic linkages between C-1 of one ring and C-4 of the next through an oxygen, with the repeat unit in square brackets and subscript n", level=215)))

q(20, "Practical Chemistry",
  p(r"A compound 'X' is a weak acid and it exhibits colour change at pH close to the equivalence point during neutralization of NaOH with \(\mathrm{CH_3COOH}\). Compound 'X' exists in ionized form in basic medium. The compound 'X' is"),
  opts("methyl orange", "methyl red", "phenolphthalein", "erichrome Black T"),
  ["C"],
  None)

at(11)

q(21, "States of Matter",
  p(r"'x' g of molecular oxygen (\(\mathrm{O_2}\)) is mixed with 200 g of neon (Ne). The total pressure of the non-reactive mixture of \(\mathrm{O_2}\) and Ne in the cylinder is 25 bar. The partial pressure of Ne is 20 bar at the same temperature and volume. The value of 'x' is ____.",
    r"[Given: Molar mass of \(\mathrm{O_2} = 32\) g mol<sup>\(-1\)</sup>.",
    r"Molar mass of Ne \(= 20\) g mol<sup>\(-1\)</sup>]"),
  [],
  {"value": 80, "tolerance": 0},
  p(r"\(P_{Ne} = P_{Total}\, X_{Ne}\)",
    r"\(20 = 25\,[X_{Ne}]\), so \([X_{Ne}] = \frac{4}{5}\)",
    r"\(\Rightarrow \frac{\frac{200}{20}}{\frac{200}{20} + \frac{x}{32}} = \frac{4}{5}\)",
    r"\(\frac{10}{10 + \frac{x}{32}} = \frac{4}{5}\)",
    r"\(50 = 40 + \frac{x}{8}\)",
    r"\(400 = 320 + x\), so \(x = 80\) gram"))

q(22, "Chemical Bonding and Molecular Structure",
  p(r"Consider \(\mathrm{PF_5}\), \(\mathrm{BrF_5}\), \(\mathrm{PCl_3}\), \(\mathrm{SF_6}\), \(\mathrm{[ICl_4]^-}\), \(\mathrm{ClF_3}\) and \(\mathrm{IF_5}\).",
    r"Amongst the above molecule(s)/ion(s), the number of molecule(s)/ion(s) having \(sp^3d^2\) hybridisation is ____."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"(i) \(\mathrm{PF_5}\): \(sp^3d\), trigonal bipyramidal",
    r"(ii) \(\mathrm{BrF_5}\): \(sp^3d^2\), square pyramidal",
    r"(iii) \(\mathrm{PCl_3}\): \(sp^3\), pyramidal",
    r"(iv) \(\mathrm{SF_6}\): \(sp^3d^2\), octahedral",
    r"(v) \(\mathrm{ClF_3}\): \(sp^3d\), T-shape",
    r"(vi) \(\mathrm{IF_5}\): \(sp^3d^2\), square pyramidal",
    r"(The source's working does not list \(\mathrm{[ICl_4]^-}\), which is also \(sp^3d^2\) (square planar), giving four in all.)"),
  note=r"The source's working lists six species and leaves out \([ICl_4]^-\) (also \(sp^3d^2\)); with it the count is 4, matching the key. It also labels the ClF3 structure with Br.")

at(12)

q(23, "Solutions",
  p(r"1.80 g of solute A was dissolved in 62.5 cm<sup>3</sup> of ethanol and freezing point of the solution was found to be 155.1 K. The molar mass of solute A is __ g mol<sup>\(-1\)</sup>.",
    r"[Given: Freezing point of ethanol is 156.0 K.",
    r"Density of ethanol is 0.80 g cm<sup>\(-3\)</sup>.",
    r"Freezing point depression constant of ethanol is 2.00 K kg mol<sup>\(-1\)</sup>]"),
  [],
  {"value": 80, "tolerance": 0},
  p(r"Mass of solvent \(= d \times v = 0.8 \times 62.5 = 50\) gram",
    r"\(\Delta T_f = k_f \times m\)",
    r"\(0.9 = 2\left[\frac{1.8 \times 1000}{M_{solute} \times 50}\right]\)",
    r"\(M_{solute} = \left(\frac{2 \times 1.8 \times 1000}{0.9 \times 50}\right) = 80\)"))

q(24, "Electrochemistry",
  p(r"For a cell, \(\mathrm{Cu(s) \mid Cu^{2+}(0.001M) \parallel Ag^+(0.01M) \mid Ag(s)}\)",
    r"the cell potential is found to be 0.43 V at 298 K. The magnitude of standard electrode potential for \(\mathrm{Cu^{2+}/Cu}\) is ____ \(\times 10^{-2}\) V.",
    r"[Given: \(E^\ominus_{Ag^+/Ag} = 0.80\) V and \(\frac{2.303RT}{F} = 0.06\) V]"),
  [],
  {"value": 34, "tolerance": 0},
  p(r"Anode: \(\mathrm{Cu(s) \longrightarrow Cu^{2+}(aq) + 2e^-}\)",
    r"Cathode: \(\mathrm{Ag^+ + e^- \longrightarrow Ag(s)}\)] \(\times 2\)",
    r"\(\mathrm{Cu(s) + 2Ag^+(aq) \longrightarrow Cu^{2+}(aq) + 2Ag(s)}\)",
    r"\(E_{cell} = E^0_{cell} - \frac{0.06}{2}\log\frac{[\mathrm{Cu^{2+}}]}{[\mathrm{Ag^+}]^2}\)",
    r"\(0.43 = E^0_{cell} - \frac{0.06}{2}\log\left(\frac{10^{-3}}{(10^{-2})^2}\right)\)",
    r"\(0.43 = E^0_{cell} - 0.03\log 10\)",
    r"\(E^0_{cell} = 0.46\) V",
    r"\(E^0_{cell} = E^0_{Ag^+/Ag} - E^0_{Cu^{2+}/Cu}\)",
    r"\(E^0_{Cu^{2+}/Cu} = (0.80 - 0.46) = 0.34\) V \(= 34 \times 10^{-2}\)"))

at(13)

q(25, "Chemical Kinetics",
  p(r"Assuming 1\(\mu\)g of trace radioactive element X with a half life of 30 years is absorbed by a growing tree. The amount of X remaining in the tree after 100 years is ____ \(\times 10^{-1}\mu\)g.",
    r"[Given: \(\ln 10 = 2.303\); \(\log 2 = 0.30\)]"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(t = \frac{1}{\lambda}\ln\left(\frac{a}{a - x}\right)\)",
    r"\(100 = \left(\frac{30}{\ln 2}\right)\left[\ln\left(\frac{1}{w}\right)\right]\)",
    r"\(\left[\frac{100 \times \log 2}{30}\right] = \log\left(\frac{1}{w}\right)\)",
    r"\(1 = \log\left(\frac{1}{w}\right)\)",
    r"\(\frac{1}{w} = 10\)",
    r"So \(w = 0.1\ \mu\)g"))

q(26, "Coordination Compounds",
  p(r"Sum of oxidation state (magnitude) and coordination number of cobalt in \(\mathrm{Na[Co(bpy)Cl_4]}\) is ____.",
    "(Given: bpy = " + img(26, 13, (320, 1060, 628, 1170), "2,2'-bipyridine: two pyridine rings joined by a single bond between the carbons next to nitrogen, with both nitrogen atoms at the bottom", level=215) + ")"),
  [],
  {"value": 9, "tolerance": 0},
  None)

q(27, "The p-Block Elements",
  p(r"Consider the following sulphur based oxoacids. \(\mathrm{H_2SO_3}\), \(\mathrm{H_2SO_4}\), \(\mathrm{H_2S_2O_8}\) and \(\mathrm{H_2S_2O_7}\).",
    "Amongst these oxoacids, the number of those with peroxo (O-O) bond is _______"),
  [],
  {"value": 1, "tolerance": 0},
  p(img(27, 14, (165, 118, 990, 385), "structures of the four oxoacids: H2SO4, HO-S(=O)2-OH; H2SO3, HO-S(=O)-OH with a lone pair on S; H2S2O7, HO-S(=O)2-O-S(=O)2-OH; and H2S2O8, HO-S(=O)2-O-O-S(=O)2-OH with a peroxo O-O bond", level=215)))

at(14)

q(28, "Alcohols, Phenols and Ethers",
  p(r"A 1.84 mg sample of polyhydric alcoholic compound 'X' of molar mass 92.0 g/mol gave 1.344 mL of \(\mathrm{H_2}\) gas at STP. The number of alcoholic hydrogens present in compound 'X' is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Volume of \(\mathrm{H_2}\) gas \(= 1.344\) mL.",
    r"Mole of \(\mathrm{H_2}\) gas \(= \frac{1.344}{22400} = 6 \times 10^{-5}\).",
    r"No of H atoms per molecule of \(\mathrm{H_2} = 2\).",
    r"No. of moles of organic compound \(= \frac{1.84 \times 10^{-3}}{92} = 2 \times 10^{-5}\)",
    r"No. of \(\mathrm{-OH}\) (hydroxyl group in one molecule) \(= \frac{6 \times 10^{-5}}{2 \times 10^{-5}} = 3\)"))

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of stereoisomers formed in a reaction of (\(\pm\))Ph(C=O)C(OH)(CN)Ph with HCN is ________.",
    r"[where Ph is \(\mathrm{-C_6H_5}\)]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"The product is Ph-C(OH)(CN)-C(OH)(CN)-Ph, with two chiral centres (each carbon bears OH, CN and Ph). RR, RS &amp; SS three products are formed."))

q(30, "Chemistry in Everyday Life",
  p("The number of chlorine atoms in bithionol is _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(30, 14, (170, 1205, 400, 1335), "bithionol: two benzene rings joined through a sulfur atom, each ring carrying an OH next to the S bridge and two Cl atoms, four Cl atoms in all", level=215)))

paper.save()
