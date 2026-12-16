"""NEET (UG) 2013, code W, Chemistry (Q46 - Q90 as printed), from the solved paper with answers (easybiologyclass copy of Resonance's solutions)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-c1-che")
q, img, at = paper.q, paper.img, paper.at

OLD = "Syllabus: {} (not in the NEET 2026 syllabus)"

at(20)

q(46, "Structure of Atom",
  p(r"The value of Planck's constant is \(6.63 \times 10^{-34}\) Js. The speed of light is \(3 \times 10^{17}\) nm s<sup>-1</sup>. Which value is closest to the wavelength in nanometer of a quantum of light with frequency of \(6 \times 10^{15}\) s<sup>-1</sup> ?"),
  opts("10", "25", "50", "75"),
  ["C"],
  p(r"\(h = 6.63 \times 10^{-34}\) Js.", r"\(C = 3 \times 10^{17}\) nm/sec.", r"\(\nu = 6 \times 10^{15}\) sec<sup>-1</sup>",
    r"\(\lambda = \frac{C}{\nu} = \frac{3 \times 10^{17}}{6 \times 10^{15}} = 50\) nm"))

q(47, "Structure of Atom",
  p("What is the maximum numbers of electrons that can be associated with the following set of quantum numbers ?",
    r"\(n = 3,\ \ell = 1\) and \(m = -1\)."),
  opts("10", "6", "4", "2"),
  ["D"],
  p(r"\(n = 3,\ \ell = 1,\ m = -1\)", r"3p<sub>x</sub> or 3p<sub>y</sub>, number of e<sup>-</sup> = 2"))

at(21)

q(48, "Chemical Kinetics",
  p(r"What is the activation energy for a reaction if its rate doubles when the temperature is raised from 20\(^\circ\)C to 35\(^\circ\)C ? (R = 8.314 J mol<sup>-1</sup> K<sup>-1</sup>)"),
  opts(r"342 kJ mol<sup>-1</sup>", r"269 kJ mol<sup>-1</sup>", r"34.7 kJ mol<sup>-1</sup>", r"15.1 kJ mol<sup>-1</sup>"),
  ["C"],
  p(r"\(\log\frac{k_2}{k_1} = \frac{E_a}{2.303 \times R}\left(\frac{1}{293} - \frac{1}{308}\right)\)",
    r"\(\log 2 = \frac{E_a}{2.303R}\left(\frac{308 - 293}{293 \times 308}\right)\)",
    r"\(E_a = 34673\) J = 34.67 kJ"))

q(49, "Electrochemistry",
  p("A hydrogen gas electrode is made by dipping platinum wire in a solution of HCl of pH = 10 and by passing hydrogen gas around the platinum wire at one atm pressure. The oxidation potential of electrode would be ?"),
  opts("0.059 V", "0.59 V", "0.118 V", "1.18 V"),
  ["B"],
  p(r"\(\mathrm{H_2} \longrightarrow 2\mathrm{H^+} + 2e^-\)",
    r"\(E_{oxi} = E^o_{oxi} - \frac{0.059}{2}\log\frac{[\mathrm{H^+}]^2}{P_{\mathrm{H_2}}}\)",
    r"\(= 0 - \frac{0.059}{2}\log\frac{[10^{-10}]^2}{1}\)",
    r"\(= -\frac{0.059}{2} \times (-20)\)",
    "= 0.59 V"))

q(50, "Chemical Kinetics",
  p("A reaction having equal energies of activation for forward and reverse reactions has -"),
  opts(r"\(\Delta S = 0\)", r"\(\Delta G = 0\)", r"\(\Delta H = 0\)", r"\(\Delta H = \Delta G = \Delta S = 0\)"),
  ["C"],
  p(r"\(\Delta H = (E_a)_f - (E_a)_b\)", r"Given \((E_a)_f = (E_a)_b\)", r"so \(\Delta H = 0\)"))

at(22)

q(51, "Electrochemistry",
  p(r"At 25\(^\circ\)C molar conductance of 0.1 molar aqueous solution of ammonium hydroxide is 9.54 ohm<sup>-1</sup> cm<sup>2</sup> mol<sup>-1</sup> and at infinite dilution its molar conductance is 238 ohm<sup>-1</sup> cm<sup>2</sup> mol<sup>-1</sup>. The degree of ionisation of ammonium hydroxide at the same concentration and temperature is -"),
  opts("2.080 %", "20.800 %", "4.008 %", "40.800 %"),
  ["C"],
  p(r"\(\alpha = \frac{\Lambda_m}{\Lambda_m^\infty} = \frac{9.54}{238} = 0.04008\)", "or 4.008 %"))

q(52, "Structure of Atom",
  p(r"Based on equation \(E = -2.178 \times 10^{-18}\) J \(\left(\frac{Z^2}{n^2}\right)\), certain conclusions are written. Which of them is not correct ?"),
  opts("The negative sign in equation simply means that the energy of electron bound to the nucleus is lower than it would be if the electrons were at the infinite distance from the nucleus.",
       "Larger the value of n, the larger is the orbit radius.",
       "Equation can be used to calculate the change in energy when the electron changes orbit.",
       "For n = 1, the electron has a more negative energy than it does for n = 6 which means that the electron is more loosely bound in the smallest allowed orbit."),
  ["D"],
  p(r"As we move nearer to the nucleus e<sup>-</sup> are more strongly bonded."))

q(53, "Electrochemistry",
  p("A button cell used in watches functions as following",
    r"\(\mathrm{Zn(s) + Ag_2O(s) + H_2O(\ell) \rightleftharpoons 2Ag(s) + Zn^{2+}(aq) + 2OH^-(aq)}\)",
    "If half cell potentials are",
    r"\(\mathrm{Zn^{2+}(aq) + 2e^- \rightarrow Zn(s)}\) ; \(E^o = -0.76\) V",
    r"\(\mathrm{Ag_2O(s) + H_2O(l) + 2e^- \rightarrow 2Ag(s) + 2OH^-(aq)}\), \(E^o = 0.34\) V",
    "The cell potential will be -"),
  opts("1.10 V", "0.42 V", "0.84 V", "1.34 V"),
  ["A"],
  p(r"Cell rep. \(\mathrm{Zn/Zn^{2+} \| Ag^+ | Ag}\)", r"\(E^o_{cell} = 0.76 + (0.34) = 1.1\) V"))

q(54, "Some Basic Concepts of Chemistry",
  p(r"How many grams of concentrated nitric acid solution should be used to prepare 250 mL of 2.0 M \(\mathrm{HNO_3}\) ? The concentrated acid is 70 % \(\mathrm{HNO_3}\)."),
  opts(r"45.0 g conc. \(\mathrm{HNO_3}\)", r"90.0 g conc. \(\mathrm{HNO_3}\)", r"70.0 conc. \(\mathrm{HNO_3}\)", r"54.0 g conc. \(\mathrm{HNO_3}\)"),
  ["A"],
  p(r"\(\frac{w}{E} = NV\)", r"\(\frac{w}{63} = 2 \times \frac{250}{1000}\)", r"\(w = \frac{63}{2} = 31.5\) g",
    "but 70 % solution", "70 g is used the wt. of solution is 100 g", "31.5 g is used the wt. of solution is ?",
    r"\(\frac{100}{70} \times 31.5 = 45\) g"))

at(23)

q(55, "Chemical Bonding and Molecular Structure",
  p("The number of carbon atoms per unit cell of diamond unit cell is -"),
  opts("4", "8", "6", "1"),
  ["B"],
  p(r"Effective atoms \(= \frac{1}{8} \times 8 + \frac{1}{2} \times 6 + 4 = 8\)",
    img(55, 23, (180, 750, 405, 945), "diamond unit cell with carbon atoms at the corners, the face centres and four alternate tetrahedral holes")),
  note=OLD.format("Solid State"))

q(56, "Some Basic Concepts of Chemistry",
  p("Maximum deviation from ideal gas is expected from :"),
  opts(r"\(\mathrm{H_2(g)}\)", r"\(\mathrm{N_2(g)}\)", r"\(\mathrm{CH_4(g)}\)", r"\(\mathrm{NH_3(g)}\)"),
  ["D"],
  p(r"NH<sub>3</sub> is polar molecule", r"\(\therefore\) intermolecular force of attraction are very high",
    r"\(\therefore\) a is maximum and deviation is maximum."))

q(57, "Chemical Bonding and Molecular Structure",
  p(r"A metal has a fcc lattice. The edge length of the unit cell is 404 pm. The density of the metal is 2.72 g cm<sup>-3</sup>. The molar mass of the metal is :",
    r"[\(N_A\) Avogadro's constant = \(6.02 \times 10^{23}\) mol<sup>-1</sup>]"),
  opts(r"40 g mol<sup>-1</sup>", r"30 g mol<sup>-1</sup>", r"27 g mol<sup>-1</sup>", r"20 g mol<sup>-1</sup>"),
  ["C"],
  p(r"\(\rho = \frac{Z \times M_w}{N_A \times V}\),  \(V = a^3\)",
    r"\(V = (404 \times 10^{-10})^3 = 6.6 \times 10^{-23}\)",
    r"\(2.72 = \frac{4 \times M_w}{6.02 \times 10^{23} \times 6.6 \times 10^{-23}}\)",
    r"\(M_w = \frac{2.72 \times 6.023 \times 6.6}{4} = 27\) g/mol."),
  note=OLD.format("Solid State"))

at(24)

q(58, "Chemical Bonding and Molecular Structure",
  p("Dipole - induced dipole interactions are present in which of the following pairs :"),
  opts(r"\(\mathrm{H_2O}\) and alcohol", r"\(\mathrm{Cl_2}\) and \(\mathrm{CCl_4}\)", "HCl and He atoms", r"\(\mathrm{SiF_4}\) and He atoms"),
  ["C"],
  p("Dipole - induced dipole interaction present in HCl & He atom. Because HCl molecule is polar and induces dipole in He atom."))

q(59, "Coordination Compounds",
  p("A magnetic moment of 1.73 BM will be shown by one among the following -"),
  opts(r"\(\mathrm{[Cu(NH_3)_4]^{2+}}\)", r"\(\mathrm{[Ni(CN)_4]^{2-}}\)", r"\(\mathrm{TiCl_4}\)", r"\(\mathrm{[CoCl_6]^{4-}}\)"),
  ["A"],
  p(r"\(\mathrm{[Cu(NH_3)_4]^{2+}}\)", r"\(\mathrm{Cu^{+2}} = \mathrm{[Ar]}\,3d^9\),  n = 1",
    r"\(\mu = \sqrt{n(n+2)}\) B.M.", r"\(\mu = \sqrt{1(1+2)} = \sqrt{3}\)", r"\(\mu = 1.73\) B.M."))

q(60, "The p-Block Elements",
  p("Roasting of sulphides gives the gas X as a byproduct. This is colourless gas with choking smell of burnt sulphur and causes great damage to respiratory organs as a result of acid rain. Its aqueous solution is acidic, acts as a reducing agent and its acid has never been isolated. The gas X is -"),
  opts(r"\(\mathrm{H_2S}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{SO_3}\)"),
  ["B"],
  p("Roasting process carried out in reverberatory furnace. It is used for sulphide ore's to convert in metal oxide.",
    r"\(\mathrm{MS + O_2 \xrightarrow{\Delta} MO + SO_2}\)  (SO<sub>2</sub>: colourless gas)"))

at(25)

q(61, "Equilibrium",
  p("Which is the strongest acid in the following ?"),
  opts(r"\(\mathrm{H_2SO_4}\)", r"\(\mathrm{HClO_3}\)", r"\(\mathrm{HClO_4}\)", r"\(\mathrm{H_2SO_3}\)"),
  ["C"],
  p(r"According to relative acid base strength, HClO<sub>4</sub> has maximum acidic strength."))

q(62, "Chemical Bonding and Molecular Structure",
  p("Which of the following is paramagnetic ?"),
  opts("CO", r"\(\mathrm{O_2^-}\)", r"\(\mathrm{CN^-}\)", r"\(\mathrm{NO^+}\)"),
  ["B"],
  p(r"\(\mathrm{O_2^-} \Rightarrow \sigma 1s^2\, \sigma^* 1s^2\, \sigma 2s^2\, \sigma^* 2s^2\, \sigma 2p_z^2\, (\pi 2p_x^2 = \pi 2p_y^2)\, (\pi^* 2p_x^2 = \pi^* 2p_y^1)\)",
    r"One unpaired electron present in \(\pi^*\) abmo."))

q(63, "The p-Block Elements",
  p("Which of the following structure is similar to graphite ?"),
  opts("BN", "B", r"\(\mathrm{B_4C}\)", r"\(\mathrm{B_2H_6}\)"),
  ["A"],
  p(r"BN (Inorganic graphite) and graphite have hexagonal structure (sp<sup>2</sup>)"))

q(64, "The p-Block Elements",
  p("The basic structural unit of silicates is -"),
  opts(r"\(\mathrm{SiO^-}\)", r"\(\mathrm{SiO_4^{4-}}\)", r"\(\mathrm{SiO_3^{2-}}\)", r"\(\mathrm{SiO_4^{2-}}\)"),
  ["B"],
  p(r"Basic unit of silicate is tetrahedral \(\mathrm{SiO_4^{-4}}\)",
    img(64, 25, (175, 845, 300, 985), "tetrahedral SiO4 unit: a silicon atom bonded to four oxygen atoms, each carrying a negative charge")))

q(65, "Aldehydes, Ketones and Carboxylic Acids",
  p("Reaction by which Benzaldehyde cannot be prepared-"),
  opts(img(65, 25, (205, 1035, 680, 1120), "toluene plus CrO2Cl2 in CS2 followed by H3O+"),
       img(65, 25, (205, 1118, 630, 1205), "benzoyl chloride plus H2 in presence of Pd-BaSO4"),
       img(65, 25, (205, 1200, 740, 1290), "benzene plus CO + HCl in presence of anhydrous AlCl3"),
       img(65, 25, (205, 1285, 570, 1370), "benzoic acid plus Zn/Hg and conc. HCl")),
  ["D"],
  p("Zn-Hg/conc.HCl is Clemmenson reduction. It can be used for C=O only."))

at(26)

q(66, "The d- and f-Block Elements",
  p("Which of the following does not give oxygen on heating ?"),
  opts(r"\(\mathrm{KClO_3}\)", r"\(\mathrm{Zn(ClO_3)_2}\)", r"\(\mathrm{K_2Cr_2O_7}\)", r"\(\mathrm{(NH_4)_2Cr_2O_7}\)"),
  ["D"],
  p(r"\(\mathrm{(NH_4)_2Cr_2O_7 \xrightarrow{\Delta} N_2 + Cr_2O_3 + 2H_2O}\)",
    r"\(\mathrm{2KClO_3 \xrightarrow{\Delta} 2KCl + 3O_2}\)",
    r"\(\mathrm{Zn(ClO_3)_2 \xrightarrow{\Delta} ZnCl_2 + 3O_2}\)",
    r"\(\mathrm{K_2Cr_2O_7 \xrightarrow{\Delta} 2K_2CrO_4 + Cr_2O_3 + \frac{3}{2}O_2}\)"))

q(67, "The d- and f-Block Elements",
  p(r"Which of the following lanthanoid ions is diamagnetic ? (At. No. Ce = 58, Sm = 62, Eu = 63, Yb = 70)"),
  opts(r"\(\mathrm{Ce^{2+}}\)", r"\(\mathrm{Sm^{2+}}\)", r"\(\mathrm{Eu^{2+}}\)", r"\(\mathrm{Yb^{2+}}\)"),
  ["D"],
  p(r"\(_{70}\mathrm{Yb} = [\mathrm{Xe}]\ 4f^{14}5d^0 6s^2\)", r"\(\mathrm{Yb^{+2}} = [\mathrm{Xe}]\ 4f^{14}\)", r"n = 0 \(\therefore\) Diamagnetic"))

q(68, "Practical Chemistry",
  p("Identify the correct order of solubility in aqueous medium-"),
  opts(r"\(\mathrm{CuS > ZnS > Na_2S}\)", r"\(\mathrm{ZnS > Na_2S > CuS}\)", r"\(\mathrm{Na_2S > CuS > ZnS}\)", r"\(\mathrm{Na_2S > ZnS > CuS}\)"),
  ["D"],
  p(r"IA group elements sulphide are highly soluble, \(\mathrm{Zn^{+2}}\) is IV group radical and \(\mathrm{Cu^{+2}}\) is II group radical",
    r"\(\therefore\ \mathrm{Na_2S > ZnS > CuS}\)"))

q(69, "Chemical Bonding and Molecular Structure",
  p(r"\(\mathrm{XeF_2}\) is isostructural with-"),
  opts(r"\(\mathrm{TeF_2}\)", r"\(\mathrm{ICl_2^-}\)", r"\(\mathrm{SbCl_3}\)", r"\(\mathrm{BaCl_2}\)"),
  ["B"],
  p(img(69, 26, (175, 1170, 545, 1415), "structures of XeF2 (sp3d) and ICl2 minus (linear), each with three lone pairs on the central atom")))

at(28)

q(70, "Coordination Compounds",
  p(r"An excess of \(\mathrm{AgNO_3}\) is added to 100 mL of a 0.01 M solution of dichlorotetraaquachrominum (III) chloride. The number of moles of AgCl precipitated would be-"),
  opts("0.001", "0.002", "0.003", "0.01"),
  ["A"],
  p(r"\(\mathrm{AgNO_3 + [Cr(H_2O)_4Cl_2]Cl \rightarrow AgCl}\)  (AgNO<sub>3</sub> in excess)",
    r"mole = M V<sub>(lit)</sub> = \(0.01 \times \frac{100}{1000}\) = 0.001"))

q(71, "Equilibrium",
  p("Which of these is least likely to act as a Lewis base ?"),
  opts("CO", r"\(\mathrm{F^-}\)", r"\(\mathrm{BF_3}\)", r"\(\mathrm{PF_3}\)"),
  ["C"],
  p(r"BF<sub>3</sub> is electron deficient so act as Lewis acid."))

q(72, "The d- and f-Block Elements",
  p(r"\(\mathrm{KMnO_4}\) can be prepared from \(\mathrm{K_2MnO_4}\) as per the reaction : \(\mathrm{3MnO_4^{2-} + 2H_2O \rightleftharpoons 2MnO_4^- + MnO_2 + 4OH^-}\). The reaction can go to completion by removing \(\mathrm{OH^-}\) ions by adding-"),
  opts("HCl", "KOH", r"\(\mathrm{CO_2}\)", r"\(\mathrm{SO_2}\)"),
  ["C"],
  p(r"\(\mathrm{MnO_4^-}\) oxidizes HCl and \(\mathrm{SO_2}\) to \(\mathrm{Cl_2}\) and \(\mathrm{SO_3}\) respectively.",
    r"\(\mathrm{MnO_4^-}\) does not oxidizes \(\mathrm{H_2CO_3}\) (maximum oxidation state of C)"))

q(73, "Chemical Bonding and Molecular Structure",
  p("Which of the following is electron-deficient ?"),
  opts(r"\(\mathrm{(CH_3)_2}\)", r"\(\mathrm{(SiH_3)_2}\)", r"\(\mathrm{(BH_3)_2}\)", r"\(\mathrm{PH_3}\)"),
  ["C"],
  p(r"CH<sub>3</sub> - CH<sub>3</sub>, SiH<sub>3</sub> - SiH<sub>3</sub> and PH<sub>3</sub> contain eight electron in valence shell. In B<sub>2</sub>H<sub>6</sub> molecule sufficient electron are not available for bonding and it contain tricentric bond. So B<sub>2</sub>H<sub>6</sub> molecule is electron deficient."))

q(74, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Structure of the compound whose IUPAC name is 3-Ethyl-2-hydroxy-4-methylhex-3-en-5-ynoic acid is-"),
  opts(img(74, 28, (205, 1105, 420, 1225), "option 1: skeletal structure with a terminal alkyne and a methyl-bearing carbon in the chain, OH on the carbon next to COOH, no ethyl group"),
       img(74, 28, (645, 1105, 840, 1225), "option 2: skeletal structure with an ethyl group on a C=C double bond, a methyl group, a terminal alkyne, OH on carbon 2 and COOH"),
       img(74, 28, (205, 1235, 420, 1340), "option 3: skeletal structure with OH on a carbon bearing a vinyl and an alkyne-containing branch, then CH2-COOH"),
       img(74, 28, (645, 1235, 840, 1345), "option 4: skeletal structure with a vinyl group, a terminal alkyne, OH at the bottom of the chain and a methyl-substituted COOH carbon")),
  ["B"],
  p(img(74, 29, (180, 205, 370, 340), "numbered skeletal structure: C1 COOH, C2 CH-OH, C3 carrying ethyl and double bonded to C4 carrying methyl, C5 and C6 a terminal alkyne"),
    "3-Ethyl-2-hydroxy-4-methyl hex-3-en-5-ynoic acid"))

at(29)

q(75, "The p-Block Elements",
  p("Which of these is not a monomer for a high molecular mass silicone polymer ?"),
  opts(r"\(\mathrm{MeSiCl_3}\)", r"\(\mathrm{Me_2SiCl_2}\)", r"\(\mathrm{Me_3SiCl}\)", r"\(\mathrm{PhSiCl_3}\)"),
  ["C"],
  p(r"Linear chain silicone form by hydrolysis of Me<sub>2</sub>SiCl<sub>2</sub> followed by condensation.",
    r"Cross link silicone form by hydrolysis of MeSiCl<sub>3</sub>.",
    r"Me<sub>3</sub>SiCl is used to stop chain length",
    r"\(\mathrm{Me_3SiCl \xrightarrow{HOH} Me_3SiOH}\)",
    r"\(\mathrm{Me_3SiOH + HOSiMe_3 \rightarrow Me_3Si - O - OSiMe_3}\)"))

q(76, "The d- and f-Block Elements",
  p("Which of the following statements about the interstitial compounds is incorrect ?"),
  opts("They retain metallic conductivity", "They are chemically reactive", "They are much harder than the pure metal", "They have higher melting points than the pure metal"),
  ["B"],
  p("Interstitial compound are chemically inert."))

q(77, "Chemical Bonding and Molecular Structure",
  p(r"Which one of the following molecules contains no \(\pi\) bond ?"),
  opts(r"\(\mathrm{CO_2}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{NO_2}\)"),
  ["B"],
  p(r"CO<sub>2</sub>: O = C = O", r"SO<sub>2</sub>: O = S = O",
    r"NO<sub>2</sub> contains an N = O double bond",
    r"H<sub>2</sub>O molecule does not contain \(\pi\) bond."))

at(30)

q(78, "Biomolecules",
  p("Antiseptics and disinfectants either kill or prevent growth of microrganisms. Identify which of the following statements is not true-"),
  opts(r"A 0.2 % solution of phenol is an antiseptic while 1 % solution acts as a disinfectant",
       "Chlorine and Iodine are used as strong disinfectants",
       "Dilute solutions of boric acid and hydrogen peroxide are strong antiseptics",
       "Disinfectants harm the living tissues"),
  ["B"],
  p("Chlorine is disinfectants but Iodine is antiseptics."),
  note=OLD.format("Chemistry in Everyday Life"))

q(79, "Alcohols, Phenols and Ethers",
  p("Among the following ethers, which one will produce methyl alcohol on treatment with hot concentrated HI ?"),
  opts(r"CH<sub>3</sub> - CH<sub>2</sub> - CH<sub>2</sub> - CH<sub>2</sub> - O - CH<sub>3</sub>",
       r"CH<sub>3</sub> - CH<sub>2</sub> - CH(CH<sub>3</sub>) - O - CH<sub>3</sub>",
       r"(CH<sub>3</sub>)<sub>3</sub>C - O - CH<sub>3</sub>",
       r"CH<sub>3</sub> - CH(CH<sub>3</sub>) - CH<sub>2</sub> - O - CH<sub>3</sub>"),
  ["C"],
  p(r"\(\mathrm{(CH_3)_3C - O - CH_3 \xrightarrow[S_N1]{HI} (CH_3)_3C - I + CH_3 - OH}\)"))

q(80, "Biomolecules",
  p("Nylon is an example of-"),
  opts("Polyester", "Polysaccharide", "Polyamide", "Polythene"),
  ["C"],
  p("Nylon is polyamide."),
  note=OLD.format("Polymers"))

q(81, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The structure of isobutyl group in an organic compound is-"),
  opts(r"(CH<sub>3</sub>)<sub>2</sub>CH - CH<sub>2</sub> -",
       r"CH<sub>3</sub> - CH(-) - CH<sub>2</sub> - CH<sub>3</sub>",
       r"CH<sub>3</sub> - CH<sub>2</sub> - CH<sub>2</sub> - CH<sub>2</sub> -",
       r"(CH<sub>3</sub>)<sub>3</sub>C -"),
  ["A"],
  p(r"(CH<sub>3</sub>)<sub>2</sub>CH - CH<sub>2</sub> - is isobutyl group."))

at(31)

q(82, "Hydrocarbons",
  p(r"Nitrobenzene on reaction with conc. \(\mathrm{HNO_3/H_2SO_4}\) at 80 - 100\(^\circ\)C forms which one of the following products?"),
  opts("1,2-Dinitrobenzene", "1,3-Dinitrobenzene", "1,4-Dinitrobenzene", "1,2,4-Trinitrobenzene"),
  ["B"],
  p(img(82, 31, (175, 300, 520, 430), "nitrobenzene reacting with HNO3 and H2SO4 at 100 C to give 1,3-dinitrobenzene"),
    r"\(\because\) \(-\mathrm{NO_2}\) group is meta directing group."))

q(83, "Hydrocarbons",
  p("Some meta - directing substitution in aromatic substitution are given. Which one is most deactivating ?"),
  opts(r"\(-\mathrm{C \equiv N}\)", r"\(-\mathrm{SO_3H}\)", r"\(-\mathrm{COOH}\)", r"\(-\mathrm{NO_2}\)"),
  ["D"],
  p(r"\(-\mathrm{NO_2}\) is strong deactivating group."))

q(84, "Some Basic Concepts of Chemistry",
  p(r"\(6.02 \times 10^{20}\) molecules of urea are present in 100 mL of its solution. The concentration of solution is-"),
  opts("0.02 M", "0.01 M", "0.001 M", "0.1 M"),
  ["B"],
  p(r"\(M = \frac{\text{mole}}{V_{(ml)}} \times 1000 = \frac{0.001}{100} \times 1000 = 0.01\) M"))

q(85, "Chemical Bonding and Molecular Structure",
  p("Which of the following is a polar molecule ?"),
  opts(r"\(\mathrm{BF_3}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{SiF_4}\)", r"\(\mathrm{XeF_4}\)"),
  ["B"],
  p(img(85, 31, (225, 925, 730, 1380), "structures: BF3 trigonal planar, SiF4 tetrahedral, XeF4 square planar (all with zero dipole moment, non polar) and SF4 sp3d see-saw with non-zero dipole moment, polar")))

at(32)

q(86, "Biomolecules",
  p("Which is the monomer of Neoprene in the following ?"),
  opts(r"CH<sub>2</sub> = CH - CH = CH<sub>2</sub>",
       r"CH<sub>2</sub> = C(CH<sub>3</sub>) - CH = CH<sub>2</sub>",
       r"CH<sub>2</sub> = C(Cl) - CH = CH<sub>2</sub>",
       r"CH<sub>2</sub> = CH - C \(\equiv\) CH"),
  ["C"],
  p(r"n CH<sub>2</sub> = C(Cl) - CH = CH<sub>2</sub> (chloroprene, monomer) \(\xrightarrow{\text{Polymerisation}}\) [-CH<sub>2</sub> - C(Cl) = CH - CH<sub>2</sub>-]<sub>n</sub> (Neoprene, polymer)"),
  note=OLD.format("Polymers"))

q(87, "Amines",
  p("In the reaction",
    img(87, 32, (304, 565, 690, 740), "2-bromo-4-nitrobenzenediazonium chloride is converted by A into 3-bromonitrobenzene, the diazonium group being replaced by hydrogen"),
    "; A is-"),
  opts(r"\(\mathrm{HgSO_4/H_2SO_4}\)", r"\(\mathrm{Cu_2Cl_2}\)", r"\(\mathrm{H_3PO_2}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{H^+/H_2O}\)"),
  ["C"],
  p(r"H<sub>3</sub>PO<sub>2</sub> and H<sub>2</sub>O works as a reducing agent."))

q(88, "Hydrocarbons",
  p("The radical,",
    img(88, 32, (280, 878, 450, 968), "benzyl radical: a benzene ring attached to a CH2 group carrying a single unpaired electron"),
    "is aromatic because it has-"),
  opts("6 p-orbitals and 6 unpaired electrons", "7 p-orbitals and 6 unpaired electrons",
       "7 p-orbitals and 7 unpaired electrons", "6 p-orbitals and 7 unpaired electrons"),
  ["A"],
  p(r"Only benzene is considered in aromatic.", r"\(\therefore\) 6p-orbitals (\(\pi\)-electrons) and 6 unpaired electrons are present."),
  status="NEEDS_REVIEW",
  note="Printed answer (1) kept. The question is flawed: the benzyl radical has 7 p-orbitals and 7 pi electrons (one unpaired), which matches none of the options exactly; the printed solution argues that only the 6 ring p-orbitals count. Check against the official NTA/CBSE key.")

q(89, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The order of stability of the following tautomeric compounds is-",
    img(89, 32, (175, 1215, 940, 1315), "three tautomers: (I) CH2=C(OH)-CH2-C(=O)-CH3 (enol), (II) CH3-C(=O)-CH2-C(=O)-CH3 (diketo), (III) CH3-C(OH)=CH-C(=O)-CH3 (conjugated enol)")),
  opts("I > II > III", "III > II > I", "II > I > III", "II > III > I"),
  ["B"],
  p(img(89, 33, (385, 205, 880, 330), "stability order III > II > I, III being the enol with pi-pi conjugation and intramolecular H-bonding, II the keto form"),
    r"Enol with \(\pi-\pi\) conjugation & intramolecular H-bonding is most stable."))

at(33)

q(90, "Hydrocarbons",
  p("Which of the following compounds will not undergo Friedal-Craft reaction easily-"),
  opts("Cumene", "Xylene", "Nitrobenzene", "Toluene"),
  ["C"],
  p(r"\(-\mathrm{NO_2}\) group is strong deactivating.", r"\(\therefore\) It inhibits F.C.R."))

paper.save()
