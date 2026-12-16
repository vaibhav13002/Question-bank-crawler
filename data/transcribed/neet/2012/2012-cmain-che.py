"""AIPMT 2012 Mains (13 May 2012, code A), Chemistry (Q31 - Q60 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cmain-che")
q, img, at = paper.q, paper.img, paper.at

GAS = "Syllabus: States of Matter: Gases and Liquids (not in the NEET 2026 syllabus)"
SOLID = "Syllabus: Solid State (not in the NEET 2026 syllabus)"
MET = "Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)"
EVERY = "Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)"
POLY = "Syllabus: Polymers (not in the NEET 2026 syllabus)"

at(14)

q(31, "Equilibrium",
  p(r"Given that the equilibrium constant for the reaction \(\mathrm{2SO_2(g) + O_2(g) \rightleftharpoons 2SO_3(g)}\) has a value of 278 at a particular temperature. What is the value of the equilibrium constant for the following reaction at the same temperature ?",
    r"\(\mathrm{SO_3(g) \rightleftharpoons SO_2(g) + \frac{1}{2} O_2(g)}\)"),
  opts(r"\(1.8 \times 10^{-3}\)", r"\(3.6 \times 10^{-3}\)", r"\(6.0 \times 10^{-2}\)", r"\(1.3 \times 10^{-5}\)"),
  ["C"],
  p(r"\(\mathrm{2SO_2 + O_2 \rightleftharpoons 2SO_3}\), \(K = 278\)",
    r"\(\mathrm{SO_3 \rightleftharpoons SO_2 + \frac{1}{2}O_2}\), \(K' = \sqrt{\frac{1}{K}}\)",
    r"\(= \sqrt{\frac{1}{278}} = \sqrt{35.97 \times 10^{-4}} = 6 \times 10^{-2}\)"))

q(32, "Some Basic Concepts of Chemistry",
  p(r"Structure of a mixed oxide is cubic close - packed (c.c.p). The cubic unit cell of mixed oxide is composed of oxide ions. One fourth of the tetrahedral voids are occupied by divalent metal A and the octahedral voids are occupied by a monovalent metal B. The formula of the oxide is :"),
  opts(r"\(\mathrm{ABO_2}\)", r"\(\mathrm{A_2BO_2}\)", r"\(\mathrm{A_2B_3O_4}\)", r"\(\mathrm{AB_2O_2}\)"),
  ["D"],
  p(r"\(A^{2+} = \frac{1}{4} \times 8 = 2\)",
    r"\(B^{+} = 4 \times 1 = 4\)",
    r"\(O^{2-} = 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4\)",
    r"\(\mathrm{A_2B_4O_4}\), i.e. \(\mathrm{AB_2O_2}\)"),
  note=SOLID)

q(33, "Equilibrium",
  p(r"Given the reaction between 2 gases represented by \(\mathrm{A_2}\) and \(\mathrm{B_2}\) to give the compound AB(g).",
    r"\(\mathrm{A_2(g) + B_2(g) \rightleftharpoons 2AB(g)}\).",
    "At equilibrium, the concentration",
    r"of \(\mathrm{A_2} = 3.0 \times 10^{-3}\) M",
    r"of \(\mathrm{B_2} = 4.2 \times 10^{-3}\) M",
    r"of \(\mathrm{AB} = 2.8 \times 10^{-3}\) M.",
    r"If the reaction takes place in a sealed vessel at \(527^\circ\)C, then the value of \(K_c\) will be :"),
  opts("2.0", "1.9", "0.62", "4.5"),
  ["C"],
  p(r"\(\mathrm{A_2 + B_2 \rightleftharpoons 2AB}\)",
    r"\(K_c = \frac{(2.8 \times 10^{-3})^2}{3 \times 10^{-3} \times 4.2 \times 10^{-3}} = \frac{(2.8)^2}{3 \times 4.2} = 0.62\)"))

at(15)

q(34, "Chemical Kinetics",
  p(r"Activation energy (\(E_a\)) and rate constants (\(k_1\) and \(k_2\)) of a chemical reaction at two different temperatures (\(T_1\) and \(T_2\)) are related by :"),
  opts(r"\(\ln \frac{k_2}{k_1} = -\frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\)",
       r"\(\ln \frac{k_2}{k_1} = -\frac{E_a}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)\)",
       r"\(\ln \frac{k_2}{k_1} = -\frac{E_a}{R}\left(\frac{1}{T_2} + \frac{1}{T_1}\right)\)",
       r"\(\ln \frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\)"),
  ["B"],
  p(r"\(\ln \frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\)"),
  alt=[["D"]],
  note="Resonance's printed answer and key both give (2) or (4): the two expressions are identical, so either is accepted (recorded as B with D as accepted alternative).")

q(35, "Chemical Bonding and Molecular Structure",
  p(r"During change of \(\mathrm{O_2}\) to \(\mathrm{O_2^-}\) ion, the electron adds on which one of the following orbitals ?"),
  opts(r"\(\pi^*\) orbital", r"\(\pi\) orbital", r"\(\sigma^*\) orbital", r"\(\sigma\) orbital"),
  ["A"],
  p(r"For \(\mathrm{O_2^-}\) : \(\sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \sigma 2p_z^2\, \pi 2p_x^2 = \pi 2p_y^2\, \pi^* 2p_x^2 = \pi^* 2p_y^1\, \sigma^* 2p_z^0\)"))

q(36, "Electrochemistry",
  p("Standard reduction potentials of the half reactions are given below :",
    r"\(\mathrm{F_2(g) + 2e^- \rightarrow 2F^-(aq)}\) ; \(E^\circ = +2.85\) V",
    r"\(\mathrm{Cl_2(g) + 2e^- \rightarrow 2Cl^-(aq)}\) ; \(E^\circ = +1.36\) V",
    r"\(\mathrm{Br_2(l) + 2e^- \rightarrow 2Br^-(aq)}\) ; \(E^\circ = +1.06\) V",
    r"\(\mathrm{I_2(s) + 2e^- \rightarrow 2I^-(aq)}\) ; \(E^\circ = +0.53\) V",
    "The strongest oxidising and reducing agents respectively are :"),
  opts(r"\(\mathrm{F_2}\) and \(\mathrm{I^-}\)", r"\(\mathrm{Br_2}\) and \(\mathrm{Cl^-}\)", r"\(\mathrm{Cl_2}\) and \(\mathrm{Br^-}\)", r"\(\mathrm{Cl_2}\) and \(\mathrm{I_2}\)"),
  ["A"],
  None)

q(37, "Some Basic Concepts of Chemistry",
  p("A certain gas takes three times as long to effuse out as helium. Its molecular mass will be :"),
  opts("27 u", "36 u", "64 u", "9 u"),
  ["B"],
  p(r"\(r \propto \sqrt{\frac{1}{M}}\)",
    r"\(\frac{r_2}{r_1} = \sqrt{\frac{M_2}{M_1}}\)",
    r"\(\frac{V_g / 3t}{V_{He} / t} = \sqrt{\frac{4}{M}}\)",
    r"\(\frac{1}{9} = \frac{4}{M}\)",
    "M = 36 g/mole"),
  note=GAS)

at(16)

q(38, "Structure of Atom",
  p("The orbital angular momentum of a p-electron is given as :"),
  opts(r"\(\frac{h}{\sqrt{2}\pi}\)", r"\(\sqrt{3}\,\frac{h}{2\pi}\)", r"\(\sqrt{\frac{3}{2}}\,\frac{h}{\pi}\)", r"\(\sqrt{6}\,\frac{h}{2\pi}\)"),
  ["A"],
  p(r"Orbital angular momentum \(= \frac{h}{2\pi}\sqrt{\ell(\ell+1)}\)",
    r"\(\ell = 1\)",
    r"So \(= \frac{h}{2\pi}\sqrt{2} = \frac{h}{\sqrt{2}\pi}\)"))

q(39, "Solutions",
  p(r"Vapour pressure of chloroform (\(\mathrm{CHCl_3}\)) and dichloromethane (\(\mathrm{CH_2Cl_2}\)) at \(25^\circ\)C are 200 mm Hg and 41.5 mm Hg respectively. Vapour pressure of the solution obtained by mixing 25.5 g of \(\mathrm{CHCl_3}\) and 40 g of \(\mathrm{CH_2Cl_2}\) at the same temperature will be : (Molecular mass of \(\mathrm{CHCl_3}\) = 119.5 u and molecular mass of \(\mathrm{CH_2Cl_2}\) = 85 u)."),
  opts("173.9 mm Hg", "615.0 mm Hg", "347.9 mm Hg", "285.5 mm Hg"),
  ["A"],
  p(r"\(n_{CHCl_3} = \frac{25.5}{119.5} = 0.213\)",
    r"\(n_{CH_2Cl_2} = \frac{40}{85} = 0.47\)",
    r"\(P_T = P^\circ_A X_A + P^\circ_B X_B\)",
    r"\(= 200 \times \frac{0.213}{0.683} + 41.5 \times \frac{0.47}{0.683}\)",
    "= 62.37 + 28.55",
    "= 90.92"),
  status="BONUS",
  note="Resonance's printed answer and its key both give 'Bonus': the correct vapour pressure is about 90.9 mm Hg, which is none of the four options, so the question has no correct option. Answer A is a placeholder only. The printed solution wrote the denominator for the second term as 8.683, corrected here to 0.683.")

q(40, "Electrochemistry",
  p(r"Molar conductivities (\(\Lambda^\circ_m\)) at infinite dilution of NaCl, HCl and \(\mathrm{CH_3COONa}\) are 126.4, 425.9 and 91.0 S cm<sup>2</sup> mol<sup>-1</sup> respectively. \(\Lambda^\circ_m\) for \(\mathrm{CH_3COOH}\) will be :"),
  opts(r"425.5 S cm<sup>2</sup> mol<sup>-1</sup>", r"180.5 S cm<sup>2</sup> mol<sup>-1</sup>", r"290.8 S cm<sup>2</sup> mol<sup>-1</sup>", r"390.5 S cm<sup>2</sup> mol<sup>-1</sup>"),
  ["D"],
  p(r"\(\lambda^0_M = \lambda^0_{CH_3COONa} + \lambda^0_{HCl} - \lambda^0_{NaCl}\)",
    "= 91 + 425.9 - 126.4",
    "= 390.5"))

at(17)

q(41, "Some Basic Concepts of Chemistry",
  p(r"For real gases van der Waals equation is written as",
    r"\[\left(p + \frac{an^2}{V^2}\right)(V - nb) = nRT\]",
    "where 'a' and 'b' are van der Waals constants.",
    "Two sets of gases are :",
    r"(I) \(\mathrm{O_2}\), \(\mathrm{CO_2}\), \(\mathrm{H_2}\) and He &nbsp;&nbsp;&nbsp; (II) \(\mathrm{CH_4}\), \(\mathrm{O_2}\) and \(\mathrm{H_2}\)",
    "The gases given in set-I in increasing order of 'b' and gases given in set-II in decreasing order of 'a', are arranged below. Select the correct order from the following :"),
  opts(r"(I) \(\mathrm{He  \lt  H_2  \lt  CO_2  \lt  O_2}\) (II) \(\mathrm{CH_4 > H_2 > O_2}\)",
       r"(I) \(\mathrm{O_2  \lt  He  \lt  H_2  \lt  CO_2}\) (II) \(\mathrm{H_2 > O_2 > CH_4}\)",
       r"(I) \(\mathrm{H_2  \lt  He  \lt  O_2  \lt  CO_2}\) (II) \(\mathrm{CH_4 > O_2 > H_2}\)",
       r"(I) \(\mathrm{H_2  \lt  O_2  \lt  He  \lt  CO_2}\) (II) \(\mathrm{O_2 > CH_4 > H_2}\)"),
  ["C"],
  p(r"Molar mass \(\uparrow\), 'a' increases",
    r"size of molecule \(\uparrow\), 'b' increases",
    r"b (L/mol): \(\mathrm{H_2}\) \(\rightarrow\) 0.02661, He \(\rightarrow\) 0.0237, \(\mathrm{O_2}\) \(\rightarrow\) 0.03183, \(\mathrm{CO_2}\) \(\rightarrow\) 0.04267",
    r"a (bar.L<sup>2</sup>/mol<sup>2</sup>): \(\mathrm{CH_4}\) \(\rightarrow\) 2.283, \(\mathrm{O_2}\) \(\rightarrow\) 1.378, \(\mathrm{H_2}\) \(\rightarrow\) 0.2476"),
  note="Answer: Resonance's printed solution gives (4) but its answer key for code A gives (3); (3) is correct because set II must be CH4 > O2 > H2 (a = 2.283, 1.378, 0.2476), which only option (3) states (option (4) has O2 > CH4). The printed solution is kept for its data.")

q(42, "Thermodynamics",
  p(r"Equal volumes of two monoatomic gases, A and B, at same temperature and pressure are mixed. The ratio of specific heats (\(C_p/C_v\)) of the mixture will be :"),
  opts("0.83", "1.50", "3.3", "1.67"),
  ["D"],
  p(r"\(\frac{C_P}{C_V} = \frac{\frac{5}{2}R}{\frac{3}{2}R} = \frac{5}{3} = 1.67\)"),
  note=GAS)

q(43, "Coordination Compounds",
  p(r"Red precipitate is obtained when ethanol solution of dimethylglyoxime is added to ammoniacal Ni(II). Which of the following statements is not true ?",
    img(43, 17, (235, 1245, 590, 1365), "structure of dimethylglyoxime: H3C-C(=N-OH) joined to H3C-C(=N-OH)")),
  opts("Red complex has a square planar geometry.", "Complex has symmetrical H-bonding", "Red complex has a tetrahedral geometry.", "Dimethylglyoxime functions as bidentate ligand."),
  ["C"],
  p(r"\(\mathrm{NiCl_2 + DMG \longrightarrow [Ni(dmg)_2]}\) (square planar)",
    "It is not tetrahedral"))

at(18)

q(44, "Coordination Compounds",
  p(r"Low spin complex of \(d^6\)-cation in an octahedral field will have the following energy :"),
  opts(r"\(\frac{-12}{5}\Delta_0 + P\)", r"\(\frac{-12}{5}\Delta_0 + 3P\)", r"\(\frac{-2}{5}\Delta_0 + 2P\)", r"\(\frac{-2}{5}\Delta_0 + P\)"),
  ["B"],
  p(r"(\(\Delta_0\) = Crystal Field Splitting Energy in an octahedral field, P = Electron pairing energy)",
    r"\(d^6 - t_{2g}^{2,2,2}\, e_g^{0,0}\) (in low spin)",
    r"C.F.S.E. \(= -0.4 \times 6\,\Delta_0 + 3P = -\frac{12}{5}\Delta_0 + 3P\)"))

q(45, "The d- and f-Block Elements",
  p("Which one of the following does not correctly represent the correct order of the property indicated against it?"),
  opts(r"Ti &lt; V &lt; Cr &lt; Mn : increasing number of oxidation states",
       r"\(\mathrm{Ti^{3+}  \lt  V^{3+}  \lt  Cr^{3+}  \lt  Mn^{3+}}\) : increasing magnetic moment",
       r"Ti &lt; V &lt; Cr &lt; Mn : increasing melting points",
       r"Ti &lt; V &lt; Mn &lt; Cr : increasing 2<sup>nd</sup> ionization enthalpy"),
  ["C"],
  p("Melting point of Mn and Zn has low M.P. than their adjacent element due to stable configuration."))

q(46, "The d- and f-Block Elements",
  p(r"Four successive members of the first series of the transition metals are listed below. For which one of them the standard potential (\(E^0_{M^{2+}/M}\)) value has a positive sign ?"),
  opts("Co (Z = 27)", "Ni (Z = 28)", "Cu (Z = 29)", "Fe (Z = 26)"),
  ["C"],
  p(r"\(E^0_{Cu^{2+}/Cu} = 0.34\) volt, other has negative \(E^0_{R.P.}\)"))

q(47, "Haloalkanes and Haloarenes",
  p("In the replacement reaction",
    img(47, 18, (235, 1008, 495, 1048), "reaction of a tertiary alkyl iodide with MF giving the tertiary alkyl fluoride and MI"),
    "The reaction will be most favourable if M happens to be :"),
  opts("Na", "K", "Rb", "Li"),
  ["C"],
  p("Tertiary halide can show ionic reaction with MF so, MF should be most ionic for reaction to proceed forward. Hence 'M' should be 'Rb'."))

q(48, "The p-Block Elements",
  p("In which of the following arrangements the given sequence is not strictly according to the property indicated against it ?"),
  opts(r"\(\mathrm{HF  \lt  HCl  \lt  HBr  \lt  HI}\) : increasing acidic strength",
       r"\(\mathrm{H_2O  \lt  H_2S  \lt  H_2Se  \lt  H_2Te}\) : increasing \(pK_a\) values",
       r"\(\mathrm{NH_3  \lt  PH_3  \lt  AsH_3  \lt  SbH_3}\) : increasing acidic character",
       r"\(\mathrm{CO_2  \lt  SiO_2  \lt  SnO_2  \lt  PbO_2}\) : increasing oxidising power"),
  ["B"],
  p(r"If acidic nature is high, \(K_a\) is high and \(pK_a\) is low",
    r"\(\mathrm{H_2O  \lt  H_2S  \lt  H_2Se  \lt  H_2Te}\) : acidic nature (order of \(K_a\))",
    r"\(\mathrm{H_2O > H_2S > H_2Se > H_2Te}\) : order of \(pK_a\)"))

at(19)

q(49, "Chemical Bonding and Molecular Structure",
  p("Four diatomic species are listed below. Identify the correct order in which the bond order is increasing in them:"),
  opts(r"\(\mathrm{NO  \lt  O_2^-  \lt  C_2^{2-}  \lt  He_2^+}\)", r"\(\mathrm{O_2^-  \lt  NO  \lt  C_2^{2-}  \lt  He_2^+}\)",
       r"\(\mathrm{C_2^{2-}  \lt  He_2^+  \lt  O_2^-  \lt  NO}\)", r"\(\mathrm{He_2^+  \lt  O_2^-  \lt  NO  \lt  C_2^{2-}}\)"),
  ["D"],
  p(r"\(\mathrm{He_2^+}\): B.O. = 0.5",
    r"\(\mathrm{O_2^-}\): B.O. = 1.5",
    "NO: B.O. = 2.5",
    r"\(\mathrm{C_2^{2-}}\): B.O. = 3.0"))

q(50, "The d- and f-Block Elements",
  p("The catalytic activity of transition metals and their compounds is ascribed mainly to :"),
  opts("their magnetic behaviour", "their unfilled d-orbitals", "their ability to adopt variable oxidation state", "their chemical reactivity"),
  ["C"],
  p(r"Has variable oxidation state e.g. \(\mathrm{V_2O_5}\) catalyst in contact process."))

q(51, "The d- and f-Block Elements",
  p("Which of the following exhibit only + 3 oxidation state ?"),
  opts("U", "Th", "Ac", "Pa"),
  ["C"],
  p(r"Only Ac forms \(\mathrm{Ac^{+3}}\)"))

q(52, "Electrochemistry",
  p(r"The Gibbs' energy for the decomposition of \(\mathrm{Al_2O_3}\) at \(500^\circ\)C is as follows :",
    r"\(\mathrm{\frac{2}{3}Al_2O_3 \longrightarrow \frac{4}{3}Al + O_2}\) ; \(\Delta_r G = +960\) kJ mol<sup>-1</sup>",
    r"The potential difference needed for the electrolytic reduction of aluminium oxide (\(\mathrm{Al_2O_3}\)) at \(500^\circ\)C is at least :"),
  opts("4.5 V", "3.0 V", "2.5 V", "5.0 V"),
  ["C"],
  p(r"\(\Delta G = -nFE^\circ\), \(n = \frac{2}{3} \times 2 \times 3\)",
    r"\(960 \times 10^3 = -4 \times 96500 \times E^\circ\) (n = 4 for the reaction)",
    r"\(E^\circ = -2.5\) volt",
    "So, it needs 2.5 volt for reduction"),
  note=MET)

q(53, "Biomolecules",
  p("Chloroamphenicol is an :"),
  opts("antifertility drug", "antihistaminic", "antiseptic and disinfectant", "antibiotic-broad spectrum"),
  ["D"],
  p("Chloroamphenicol is a broad spectrum antibiotic."),
  note=EVERY)

at(20)

q(54, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following reaction :",
    img(54, 20, (235, 135, 540, 215), "benzoyl chloride (C6H5COCl) treated with H2 over Pd-BaSO4 to give product A"),
    "The product 'A' is :"),
  opts(r"\(\mathrm{C_6H_5CHO}\)", r"\(\mathrm{C_6H_5OH}\)", r"\(\mathrm{C_6H_5COCH_3}\)", r"\(\mathrm{C_6H_5Cl}\)"),
  ["A"],
  p(img(54, 20, (170, 345, 530, 455), "benzoyl chloride reduced by H2 over Pd-BaSO4 to benzaldehyde"),
    "It is Rosenmund reaction."))

q(55, "Biomolecules",
  p("Which one of the following sets forms the biodegradable polymer?"),
  opts(r"\(\mathrm{CH_2{=}CH{-}CN}\) and \(\mathrm{CH_2{=}CH{-}CH{=}CH_2}\)",
       r"\(\mathrm{H_2N{-}CH_2{-}COOH}\) and \(\mathrm{H_2N{-}(CH_2)_5{-}COOH}\)",
       (img(55, 20, (198, 640, 620, 695), "HO-CH2-CH2-OH and terephthalic acid, HOOC-C6H4-COOH")),
       (img(55, 20, (198, 715, 560, 772), "styrene, C6H5-CH=CH2, and CH2=CH-CH=CH2"))),
  ["B"],
  p(r"Biodegradable polymer is Nylon-2-Nylon-6 which is copolymer of glycine (\(\mathrm{H_2N{-}CH_2{-}COOH}\)) and amino caproic acid (\(\mathrm{H_2N{-}(CH_2)_5{-}COOH}\))."),
  note=POLY)

q(56, "Amines",
  p(r"An organic compound (\(\mathrm{C_3H_9N}\)) (A), when treated with nitrous acid, gave an alcohol and \(\mathrm{N_2}\) gas was evolved. (A) on warming with \(\mathrm{CHCl_3}\) and caustic potash gave (C) which on reduction gave isopropylmethylamine. Predict the structure of (A)."),
  opts((img(56, 20, (198, 1015, 350, 1105), "isopropylamine, (CH3)2CH-NH2")),
       r"\(\mathrm{CH_3CH_2{-}NH{-}CH_3}\)",
       (img(56, 20, (198, 1110, 340, 1182), "trimethylamine, N(CH3)3")),
       r"\(\mathrm{CH_3CH_2CH_2{-}NH_2}\)"),
  ["A"],
  p(img(56, 20, (170, 1285, 780, 1490), "isopropylamine reacts with HNO2 to give isopropyl alcohol and N2; with CHCl3/KOH it gives isopropyl isocyanide, which on reduction gives isopropyl methyl amine")))

at(21)

q(57, "Hydrocarbons",
  p("Which of the following reagents will be able to distinguish between 1-butyne and 2-butyne?"),
  opts(r"\(\mathrm{NaNH_2}\)", "HCl", r"\(\mathrm{O_2}\)", r"\(\mathrm{Br_2}\)"),
  ["A"],
  p(r"1-Butyne and 2-butyne are distinguished by \(\mathrm{NaNH_2}\) because 1-Butyne reacts with \(\mathrm{NaNH_2}\) due to active hydrogen."))

q(58, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the reaction :",
    r"\(\mathrm{RCHO + NH_2NH_2 \rightarrow RCH{=}N{-}NH_2}\)",
    "What sort of reaction is it ?"),
  opts("Electrophilic addition - elimination reaction", "Free radical addition - elimination reaction",
       "Electrophilic substitution - elimination reaction", "Nucleophilic addition - elimination reaction"),
  ["D"],
  p(r"\(\mathrm{R{-}CH{=}O + H_2N{-}NH_2 \longrightarrow R{-}CH{=}N{-}NH_2}\)",
    "It is a Nucleophilic addition-elimination reaction."))

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following compounds will give a yellow precipitate with iodine and alkali ?"),
  opts("Acetophenone", "Methyl acetate", "Acetamide", "2-Hydroxypropane"),
  ["A"],
  p("It is Iodoform reaction. Acetophenone",
    img(59, 21, (505, 908, 632, 975), "acetophenone, C6H5-CO-CH3"),
    "and 2-Hydroxypropane",
    img(59, 21, (852, 908, 992, 975), "2-hydroxypropane, CH3-CH(OH)-CH3"),
    r"both give a yellow precipitate of \(\mathrm{CHI_3}\) (iodoform) with iodine & alkali."),
  alt=[["D"]],
  note="Resonance's printed answer and key both give (1, 4): both acetophenone and 2-hydroxypropane give the iodoform test, so either is accepted (recorded as A with D as accepted alternative).")

q(60, "Alcohols, Phenols and Ethers",
  p("Which of the following compounds can be used as antifreeze in automobile radiators ?"),
  opts("Methyl alcohol", "Glycol", "Nitrophenol", "Ethyl alcohol"),
  ["B"],
  p("Glycol is used as an antifreeze in automobiles."))

paper.save()
