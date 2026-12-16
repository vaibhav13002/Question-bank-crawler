"""AIPMT (NEET) 2011 Preliminary, Chemistry (Q51 - Q100 as printed), from the Aakash paper with hints and solutions (Code A)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cpre-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(51, "Structure of Atom",
  p("The total number of atomic orbitals in fourth energy level of an atom is"),
  opts("4", "8", "16", "32"),
  ["C"],
  p(r"Number of atomic orbitals in an orbit = \(n^2 = 4^2 = 16\)"))

q(52, "Electrochemistry",
  p(r"The electrode potentials for \(\mathrm{Cu^{2+}_{(aq)} + e^- \rightarrow Cu^+_{(aq)}}\) and \(\mathrm{Cu^+_{(aq)} + e^- \rightarrow Cu_{(s)}}\) are +0.15 V and +0.50 V respectively. The value of \(E^\circ_{\mathrm{Cu^{2+}/Cu}}\) will be"),
  opts("0.150 V", "0.500 V", "0.325 V", "0.650 V"),
  ["C"],
  p(r"\(\Delta G_3 = \Delta G_1 + \Delta G_2\)",
    r"\(\Rightarrow -2FE^\circ = -1F \times 0.15 + (-1F \times 0.50)\)",
    r"\(\Rightarrow -2FE^\circ = -0.15F - 0.50F\)",
    r"\(\Rightarrow -2FE^\circ = -F(0.15 + 0.50)\)",
    r"\(\therefore E^\circ = \frac{0.65}{2} = 0.325\) volt"))

q(53, "Solutions",
  p("Mole fraction of the solute in a 1.00 molal aqueous solution is"),
  opts("1.7700", "0.1770", "0.0177", "0.0344"),
  ["C"],
  p(r"Mole fraction of solute = \(\frac{1}{56.55} = 0.0177\)"))

q(54, "Some Basic Concepts of Chemistry",
  p("By what factors does the average velocity of a gaseous molecule increase when the temperature (in Kelvin) is doubled?"),
  opts("1.4", "2.0", "2.8", "4.0"),
  ["A"],
  p(r"Average velocity = \(\sqrt{\frac{8RT}{\pi M}}\)"))

q(55, "Equilibrium",
  p(r"A buffer solution is prepared in which the concentration of \(\mathrm{NH_3}\) is 0.30 M and the concentration of \(\mathrm{NH_4^+}\) is 0.20 M. If the equilibrium constant, \(K_b\) for \(\mathrm{NH_3}\) equals \(1.8 \times 10^{-5}\), what is the pH of this solution?"),
  opts("8.73", "9.08", "9.43", "11.72"),
  ["C"],
  p(r"\(pOH = pK_b + \log\frac{[\mathrm{Salt}]}{[\mathrm{Base}]} = 4.74 + \log\frac{0.20}{0.30} = 4.74 + (0.301 - 0.477)\)",
    r"\(= 4.74 - 0.176 = 4.56\)",
    r"\(\therefore pH = 14 - 4.56 = 9.44\)"))

at(15)

q(56, "Some Basic Concepts of Chemistry",
  p("Two gases A and B having the same volume diffuse through a porous partition in 20 and 10 seconds respectively. The molecular mass of A is 49 u. Molecular mass of B will be"),
  opts("25.00 u", "50.00 u", "12.25 u", "6.50 u"),
  ["C"],
  p(r"\(\frac{r_A}{r_B} = \sqrt{\frac{M_B}{M_A}}\)",
    r"\(\Rightarrow \frac{V_A}{t_A} \times \frac{t_B}{V_B} = \sqrt{\frac{M_B}{M_A}}\)",
    r"\(\Rightarrow \frac{10}{20} = \sqrt{\frac{M_B}{49}}\)",
    r"\(\Rightarrow \frac{1}{4} = \frac{M_B}{49}\)",
    r"\(\therefore M_B = \frac{49}{4} = 12.25\)"))

q(57, "Thermodynamics",
  p("Which of the following is correct option for free expansion of an ideal gas under adiabatic condition?"),
  opts(r"\(q = 0, \Delta T < 0, w \neq 0\)", r"\(q = 0, \Delta T \neq 0, w = 0\)", r"\(q \neq 0, \Delta T = 0, w = 0\)", r"\(q = 0, \Delta T = 0, w = 0\)"),
  ["D"],
  p("For an ideal gas, for free expansion", r"\(q = 0;\ \Delta T = 0\ \&\ w = 0\)"))

q(58, "Equilibrium",
  p(r"For the reaction \(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}\), the equilibrium constant is \(K_1\). The equilibrium constant is \(K_2\) for the reaction \(\mathrm{2NO(g) + O_2(g) \rightleftharpoons 2NO_2(g)}\). What is K for the reaction \(\mathrm{NO_2(g) \rightleftharpoons \frac{1}{2}N_2(g) + O_2(g)}\)?"),
  opts(r"\(\frac{1}{K_1K_2}\)", r"\(\frac{1}{2K_1K_2}\)", r"\(\frac{1}{4K_1K_2}\)", r"\(\left[\frac{1}{K_1K_2}\right]^{1/2}\)"),
  ["D"],
  p(r"\(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)};\ K_1\)",
    r"\(\mathrm{2NO(g) + O_2(g) \rightleftharpoons 2NO_2(g)};\ K_2\)",
    r"\(\mathrm{N_2(g) + 2O_2(g) \rightleftharpoons 2NO_2(g)};\ K = K_1 \times K_2\)",
    r"\(\therefore\) For \(\mathrm{NO_2(g) \rightleftharpoons \frac{1}{2}N_2(g) + O_2(g)};\ K' = \left[\frac{1}{K_1 \cdot K_2}\right]^{1/2}\)"))

at(16)

q(59, "Chemical Kinetics",
  p("If x is amount of adsorbate and m is amount of adsorbent, which of the following relations is not related to adsorption process?"),
  opts(r"\(\frac{x}{m} = p \times T\)", r"\(\frac{x}{m} = f(p)\) at constant T", r"\(\frac{x}{m} = f(T)\) at constant p", r"\(p = f(T)\) at constant \(\left(\frac{x}{m}\right)\)"),
  ["A"],
  p(r"\(x/m = P \times T\) is the incorrect relation"))

q(60, "Thermodynamics",
  p(r"If the enthalpy change for the transition of liquid water to steam is 30 kJ \(\mathrm{mol^{-1}}\) at 27\(^\circ\)C, the entropy change for the process would be"),
  opts(r"100 J \(\mathrm{mol^{-1}\,K^{-1}}\)", r"10 J \(\mathrm{mol^{-1}\,K^{-1}}\)", r"1.0 J \(\mathrm{mol^{-1}\,K^{-1}}\)", r"0.1 J \(\mathrm{mol^{-1}\,K^{-1}}\)"),
  ["A"],
  p(r"\(\Delta S_{vap} = \frac{\Delta H_{vap}}{T} = \frac{30\ \mathrm{kJ\,mol^{-1}}}{300\ \mathrm{K}} = 100\) J \(\mathrm{mol^{-1}\,K^{-1}}\)"))

q(61, "Solutions",
  p("The van't Hoff factor i for a compound which undergoes dissociation in one solvent and association in other solvent is respectively"),
  opts("Greater than one and greater than one", "Less than one and greater than one", "Less than one and less than one", "Greater than one and less than one"),
  ["D"],
  None)

q(62, "Electrochemistry",
  p(r"Standard electrode potential for \(\mathrm{Sn^{4+}/Sn^{2+}}\) couple is +0.15 V and that for the \(\mathrm{Cr^{3+}/Cr}\) couple is \(-\)0.74 V. These two couples in their standard state are connected to make a cell. The cell potential will be"),
  opts("+1.83 V", "+1.19 V", "+0.89 V", "+0.18 V"),
  ["C"],
  p(r"\(E^\circ_{cell} = E^\circ_{cathode(RP)} - E^\circ_{anode(RP)}\)", r"\(= 0.15 - (-0.74) = +0.89\) V"))

q(63, "Some Basic Concepts of Chemistry",
  p(r"A gaseous mixture was prepared by taking equal mole of CO and \(\mathrm{N_2}\). If the total pressure of the mixture was found 1 atmosphere, the partial pressure of the nitrogen (\(\mathrm{N_2}\)) in the mixture is"),
  opts("1 atm", "0.5 atm", "0.8 atm", "0.9 atm"),
  ["B"],
  None)

at(17)

q(64, "Electrochemistry",
  p(r"If the \(E^\circ_{cell}\) for a given reaction has a negative value, then which of the following gives the correct relationships for the values of \(\Delta G^\circ\) and \(K_{eq}\)?"),
  opts(r"\(\Delta G^\circ > 0;\ K_{eq} < 1\)", r"\(\Delta G^\circ > 0;\ K_{eq} > 1\)", r"\(\Delta G^\circ < 0;\ K_{eq} > 1\)", r"\(\Delta G^\circ < 0;\ K_{eq} < 1\)"),
  ["A"],
  p(r"\(\because \Delta G^\circ = -nFE^\circ\)", r"\(\&\ \Delta G^\circ = -RT\log_e K_{eq}\)"))

q(65, "Solutions",
  p(r"The freezing point depression constant for water is \(-1.86^\circ\mathrm{C\,m^{-1}}\). If 5.00 g \(\mathrm{Na_2SO_4}\) is dissolved in 45.0 g \(\mathrm{H_2O}\), the freezing point is changed by \(-3.82^\circ\)C. Calculate the van't Hoff factor for \(\mathrm{Na_2SO_4}\)"),
  opts("0.381", "2.05", "2.63", "3.11"),
  ["C"],
  p(r"Using, \(\Delta T_f = i \times K_f \times m\)",
    r"\(i = \frac{\Delta T_f \times W_A}{K_f \times n_B \times 1000} = \frac{3.82 \times 45}{1.86 \times \left(\frac{5}{142}\right) \times 1000} = 2.63\)"))

q(66, "Structure of Atom",
  p(r"The energies \(E_1\) and \(E_2\) of two radiations are 25 eV and 50 eV respectively. The relation between their wavelengths i.e. \(\lambda_1\) and \(\lambda_2\) will be"),
  opts(r"\(\lambda_1 = \frac{1}{2}\lambda_2\)", r"\(\lambda_1 = \lambda_2\)", r"\(\lambda_1 = 2\lambda_2\)", r"\(\lambda_1 = 4\lambda_2\)"),
  ["C"],
  p(r"\(\lambda_1 = 2\lambda_2\)"))

q(67, "Electrochemistry",
  p("Standard electrode potential of three metals X, Y and Z are −1.2 V, +0.5 V and −3.0 V respectively. The reducing power of these metals will be"),
  opts("X > Y > Z", "Y > Z > X", "Y > X > Z", "Z > X > Y"),
  ["D"],
  p("Z > X > Y; higher the reduction potential lesser the reducing power"))

q(68, "Chemical Kinetics",
  p("Which one of the following statements for the order of a reaction is incorrect?"),
  opts("Order of reaction is always whole number", "Order can be determined only experimentally", "Order is not influenced by stoichiometric coefficient of the reactants", "Order of reaction is sum of power to the concentration terms of reactants to express the rate of reaction"),
  ["A"],
  None)

at(18)

q(69, "Thermodynamics",
  p(r"Enthalpy change for the reaction, \(\mathrm{4H_{(g)} \rightarrow 2H_{2(g)}}\) is \(-869.6\) kJ. The dissociation energy of H – H bond is"),
  opts("+217.4 kJ", "−434.8 kJ", "−869.6 kJ", "+434.8 kJ"),
  ["D"],
  p(r"The dissociation energy of H–H bond is \(= \frac{869.6}{2} = 434.8\) kJ"))

q(70, "Structure of Atom",
  p("If n = 6, the correct sequence of filling of electrons will be"),
  opts(r"\(ns \rightarrow np\,(n-1)d \rightarrow (n-2)f\)", r"\(ns \rightarrow n(n-2)f \rightarrow (n-1)d \rightarrow np\)", r"\(ns \rightarrow (n-1)d \rightarrow (n-2)f \rightarrow np\)", r"\(ns \rightarrow (n-2)f \rightarrow np \rightarrow (n-1)d\)"),
  ["B"],
  None)

q(71, "Chemical Bonding and Molecular Structure",
  p("Which of the following compounds has the lowest melting point?"),
  opts(r"\(\mathrm{CaF_2}\)", r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{CaBr_2}\)", r"\(\mathrm{CaI_2}\)"),
  ["D"],
  p(r"\(\mathrm{CaI_2}\) has lowest melting point"))

q(72, "The d- and f-Block Elements",
  p("Which of the following pairs of metals is purified by van Arkel method?"),
  opts("Ni and Fe", "Ga and In", "Zr and Ti", "Ag and Au"),
  ["C"],
  p("Zr and Ti are purified by van Arkel method"))

q(73, "Chemical Bonding and Molecular Structure",
  p(r"The correct order of increasing bond length of C – H, C – O, C – C and C = C is"),
  opts(r"\(\mathrm{C-H \lt C-O \lt C-C \lt C=C}\)", r"\(\mathrm{C-H \lt C=C \lt C-O \lt C-C}\)", r"\(\mathrm{C-C \lt C=C \lt C-O \lt C-H}\)", r"\(\mathrm{C-O \lt C-H \lt C-C \lt C=C}\)"),
  ["B"],
  None)

q(74, "The d- and f-Block Elements",
  p(r"Acidified \(\mathrm{K_2Cr_2O_7}\) solution turns green when \(\mathrm{Na_2SO_3}\) is added to it. This is due to the formation of"),
  opts(r"\(\mathrm{CrSO_4}\)", r"\(\mathrm{Cr_2(SO_4)_3}\)", r"\(\mathrm{CrO_4^{2-}}\)", r"\(\mathrm{Cr_2(SO_3)_3}\)"),
  ["B"],
  p(r"\(\mathrm{K_2Cr_2O_7 + 3Na_2SO_3 + 4H_2SO_4 \rightarrow 3Na_2SO_4 + K_2SO_4 + Cr_2(SO_4)_3}\)"))

q(75, "The d- and f-Block Elements",
  p("For the four successive transition elements (Cr, Mn, Fe and Co), the stability of +2 oxidation state will be there in which of the following order?",
    "(At. nos. Cr = 24, Mn = 25, Fe = 26, Co = 27)"),
  opts("Cr > Mn > Co > Fe", "Mn > Fe > Cr > Co", "Fe > Mn > Co > Cr", "Co > Mn > Fe > Cr"),
  ["B"],
  p("On the basis of electrode potentials, the correct order is Mn > Fe > Cr > Co"))

at(19)

q(76, "Chemical Bonding and Molecular Structure",
  p(r"Which of the two ions from the list given below that have the geometry that is explained by the same hybridization of orbitals, \(\mathrm{NO_2^-, NO_3^-, NH_2^-, NH_4^+, SCN^-}\)?"),
  opts(r"\(\mathrm{NO_2^-}\) and \(\mathrm{NH_2^-}\)", r"\(\mathrm{NO_2^-}\) and \(\mathrm{NO_3^-}\)", r"\(\mathrm{NH_4^+}\) and \(\mathrm{NO_3^-}\)", r"\(\mathrm{SCN^-}\) and \(\mathrm{NH_2^-}\)"),
  ["B"],
  p(r"\(\mathrm{NO_2^-}\) and \(\mathrm{NO_3^-}\) both have same hybridisation"))

q(77, "The d- and f-Block Elements",
  p("Which of the following elements is present as the impurity to the maximum extent in the pig iron?"),
  opts("Phosphorus", "Manganese", "Carbon", "Silicon"),
  ["C"],
  None)

q(78, "Equilibrium",
  p("Which of the following is least likely to behave is Lewis base?"),
  opts(r"\(\mathrm{OH^-}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{BF_3}\)"),
  ["D"],
  p(r"\(\mathrm{BF_3}\) is an electron deficient species"))

q(79, "The p-Block Elements",
  p("Which one of the following is present as an active ingredient in bleaching powder for bleaching action?"),
  opts(r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{CaOCl_2}\)", r"\(\mathrm{Ca(OCl)_2}\)", r"\(\mathrm{CaO_2Cl}\)"),
  ["C"],
  None)

q(80, "Coordination Compounds",
  p(r"The complex, \([\mathrm{Pt(Py)(NH_3)BrCl}]\) will have how many geometrical isomers?"),
  opts("2", "3", "4", "0"),
  ["B"],
  p(img(80, 19, (130, 1060, 640, 1165), "three square planar geometrical isomers of [Pt(Py)(NH3)BrCl] with the four ligands Py, NH3, Br and Cl arranged in different cis and trans positions")))

q(81, "The p-Block Elements",
  p(r"Name the type of the structure of silicate in which one oxygen atom of \([\mathrm{SiO_4}]^{4-}\) is shared?"),
  opts("Three dimensional", "Linear chain silicate", "Sheet silicate", "Pyrosilicate"),
  ["D"],
  None)

at(20)

q(82, "Coordination Compounds",
  p(r"The complexes \([\mathrm{Co(NH_3)_6}][\mathrm{Cr(CN)_6}]\) and \([\mathrm{Cr(NH_3)_6}][\mathrm{Co(CN)_6}]\) are the examples of which type of isomerism?"),
  opts("Geometrical isomerism", "Linkage isomerism", "Ionization isomerism", "Coordination isomerism"),
  ["D"],
  p("Co-ordination isomerism"))

q(83, "Coordination Compounds",
  p(r"The d-electron configurations of \(\mathrm{Cr^{2+}}\), \(\mathrm{Mn^{2+}}\), \(\mathrm{Fe^{2+}}\) and \(\mathrm{Co^{2+}}\) are \(d^4\), \(d^5\), \(d^6\) and \(d^7\) respectively. Which one of the following will exhibit minimum paramagnetic behaviour?",
    "(At. nos. Cr = 24, Mn = 25, Fe = 26, Co = 27)"),
  opts(r"\([\mathrm{Cr(H_2O)_6}]^{2+}\)", r"\([\mathrm{Mn(H_2O)_6}]^{2+}\)", r"\([\mathrm{Fe(H_2O)_6}]^{2+}\)", r"\([\mathrm{Co(H_2O)_6}]^{2+}\)"),
  ["D"],
  p(r"\(\mathrm{Co^{2+}} \rightarrow 3d^7\,4s^0\)",
    img(83, 20, (130, 530, 330, 578), "orbital box diagram of Co2+ 3d7 with two paired orbitals and three singly occupied orbitals"),
    "having minimum no. of unpaired electrons"))

q(84, "Coordination Compounds",
  p("Of the following complex ions, which is diamagnetic in nature?"),
  opts(r"\([\mathrm{CoF_6}]^{3-}\)", r"\([\mathrm{NiCl_4}]^{2-}\)", r"\([\mathrm{Ni(CN)_4}]^{2-}\)", r"\([\mathrm{CuCl_4}]^{2-}\)"),
  ["C"],
  p(r"Ni has \(dsp^2\) hybridisation where \(\mathrm{CN^-}\) is a strong ligand",
    img(84, 20, (130, 795, 540, 915), "orbital box diagram of Ni2+ in [Ni(CN)4]2- showing dsp2 hybridisation with four CN- ligands and all 3d electrons paired")))

q(85, "Chemical Bonding and Molecular Structure",
  p("Which of the following has the minimum bond length?"),
  opts(r"\(\mathrm{O_2}\)", r"\(\mathrm{O_2^+}\)", r"\(\mathrm{O_2^-}\)", r"\(\mathrm{O_2^{2-}}\)"),
  ["B"],
  p(r"\(\mathrm{O_2^+}\) has B.O 2.5 and B.O \(\propto \frac{1}{\text{Bond length}}\)"))

q(86, "Equilibrium",
  p(r"The value of \(\Delta H\) for the reaction \(\mathrm{X_{2(g)} + 4Y_{2(g)} \rightleftharpoons 2XY_{4(g)}}\) is less than zero. Formation of \(\mathrm{XY_{4(g)}}\) will be favoured at"),
  opts("High pressure and low temperature", "High temperature and high pressure", "Low pressure and low temperature", "High temperature and low pressure"),
  ["A"],
  p(r"\(\Delta n_g = -\)ve and \(\Delta H = -\)ve"))

at(21)

q(87, "Biomolecules",
  p("Of the following which one is classified as polyester polymer?"),
  opts("Nylon-66", "Terylene", "Backelite", "Melamine"),
  ["B"],
  p("Terylene is a polyester polymer because it is formed by the monomer units terephthalic acid and ethylene glycol"))

q(88, "Amines",
  p("What is the product obtained in the following reaction",
    img(88, 21, (140, 270, 495, 375), "nitrobenzene treated with Zn and NH4Cl")),
  opts(img(88, 21, (170, 385, 340, 490), "aniline"),
       img(88, 21, (635, 385, 830, 490), "phenylhydroxylamine, benzene ring bearing NHOH"),
       img(88, 21, (170, 510, 480, 615), "azobenzene, two benzene rings joined by N=N"),
       img(88, 21, (635, 500, 925, 630), "azoxybenzene, two benzene rings joined by N=N with N-oxide")),
  ["B"],
  p(img(88, 21, (135, 675, 500, 755), "nitrobenzene with Zn, NH4Cl (neutral medium) gives phenylhydroxylamine")))

q(89, "Amines",
  p("In a set of reactions m-bromobenzoic acid gave a product D. Identify the product D.",
    img(89, 21, (135, 815, 625, 965), "m-bromobenzoic acid A reacts with SOCl2 to give B, then NH3 to give C, then NaOH and Br2 to give D")),
  opts(img(89, 21, (165, 985, 350, 1115), "m-bromobenzamide"),
       img(89, 21, (635, 985, 820, 1115), "m-bromobenzenesulphonamide"),
       img(89, 21, (165, 1125, 340, 1255), "m-aminobenzoic acid"),
       img(89, 21, (635, 1130, 790, 1265), "m-bromoaniline")),
  ["D"],
  p(r"m-Bromobenzoic acid (A) \(\xrightarrow{\mathrm{SOCl_2}}\) m-bromobenzoyl chloride (B) \(\xrightarrow{\mathrm{NH_3}}\) m-bromobenzamide (C) \(\xrightarrow{\mathrm{NaOH,\,Br_2}}\) m-bromoaniline (D)"))

at(22)

q(90, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Dumas' method of estimation of nitrogen 0.35 g of an organic compound gave 55 mL of nitrogen collected at 300 K temperature and 715 mm pressure. The percentage composition of nitrogen in the compound would be",
    "(Aqueous tension at 300 K = 15 mm)"),
  opts("14.45", "15.45", "16.45", "17.45"),
  ["C"],
  p(r"\(\frac{P_1V_1}{T_1} = \frac{P_2V_2}{T_2}\), on calculation",
    r"\(V_2 = 46.09\) ml",
    r"% of N \(= \frac{28 \times 46.09 \times 100}{22400 \times 0.35} = 16.45\)"))

q(91, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following is most reactive towards electrophilic reagent?"),
  opts(img(91, 22, (170, 485, 350, 600), "benzene ring with CH3 and CH2OH on adjacent carbons"),
       img(91, 22, (635, 485, 810, 600), "benzene ring with CH3 and OCH3 on adjacent carbons"),
       img(91, 22, (170, 610, 330, 730), "benzene ring with CH3 and OH on adjacent carbons"),
       img(91, 22, (635, 615, 845, 735), "benzene ring with CH3 and NHCOCH3 on adjacent carbons")),
  ["C"],
  p(r"+R effect of OH > \(\mathrm{OCH_3}\)"))

q(92, "Haloalkanes and Haloarenes",
  p("Which one is a nucleophilic substitution reaction among the following?"),
  opts(img(92, 22, (170, 855, 525, 895), "CH3CHO + HCN gives CH3CH(OH)CN"),
       img(92, 22, (170, 910, 620, 995), "CH3-CH=CH2 + H2O with H+ gives CH3-CH(OH)-CH3"),
       img(92, 22, (170, 995, 460, 1075), "RCHO + R'MgX gives R-CH(OH)-R'"),
       img(92, 22, (170, 1085, 810, 1165), "CH3-CH2-CH(CH3)-CH2Br + NH3 gives CH3-CH2-CH(CH3)-CH2NH2")),
  ["D"],
  None)

q(93, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Considering the state of hybridization of carbon atoms, find out the molecule among the following which is linear?"),
  opts(r"\(\mathrm{CH_3-CH_2-CH_2-CH_3}\)", r"\(\mathrm{CH_3-CH=CH-CH_3}\)", r"\(\mathrm{CH_3-C \equiv C-CH_3}\)", r"\(\mathrm{CH_2=CH-CH_2-C \equiv CH}\)"),
  ["C"],
  p(r"\(\mathrm{H_3C-C \equiv C-CH_3}\) (the two middle carbon atoms are sp hybridised)"))

at(24)

q(94, "Hydrocarbons",
  p("In the following reactions:",
    r"(a) 3-methylbutan-2-ol, \(\mathrm{CH_3-CH(CH_3)-CH(OH)-CH_3}\), on heating with \(\mathrm{H^+}\) gives A (major product) + B (minor product)",
    r"(b) A with HBr, dark, in absence of peroxide gives C (major product) + D (minor product)",
    "The major products (A) and (C) are respectively"),
  opts(img(94, 24, (170, 365, 640, 490), "CH2=C(CH3)-CH2-CH3 and CH3-C(CH3)(Br)-CH2-CH3"),
       img(94, 24, (170, 510, 640, 640), "CH2=C(CH3)-CH2-CH3 and BrCH2-CH(CH3)-CH2-CH3"),
       img(94, 24, (170, 660, 620, 785), "CH3-C(CH3)=CH-CH3 and CH3-C(CH3)(Br)-CH2-CH3"),
       img(94, 24, (170, 805, 620, 930), "CH3-C(CH3)=CH-CH3 and CH3-CH(CH3)-CH(Br)-CH3")),
  ["C"],
  p(img(94, 24, (130, 980, 830, 1250), "dehydration of 3-methylbutan-2-ol gives 2-methylbut-2-ene (A, major) and 3-methylbut-1-ene (B, minor); HBr in the dark adds to A to give the tertiary bromide C (major) and D (minor)")))

q(95, "Practical Chemistry",
  p("The Lassaigne's extract is boiled with conc. \\(\\mathrm{HNO_3}\\) while testing for halogens. By doing so it"),
  opts(r"Increase the concentration of \(\mathrm{NO_3^-}\) ions", r"Decomposes \(\mathrm{Na_2S}\) and NaCN, if formed", "Helps in the precipitation of AgCl", "Increases the solubility product of AgCl"),
  ["B"],
  None)

at(25)

q(96, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct IUPAC name of the compound",
    img(96, 25, (480, 95, 680, 245), "skeletal structure of a hexene with a vinyl group and a propyl group on one carbon and an ethyl group on the neighbouring carbon"),
    "is"),
  opts("3-(1-ethyl propyl) hex-1-ene", "4-Ethyl-3-propyl hex-1-ene", "3-Ethyl-4-ethenyl heptane", "3-Ethyl-4-propyl hex-5-ene"),
  ["B"],
  p(img(96, 25, (130, 380, 330, 525), "main chain numbered 1 to 6 from the vinyl end, with propyl on C3 and ethyl on C4"),
    "4–Ethyl-3-propylhex-1-ene"))

q(97, "Aldehydes, Ketones and Carboxylic Acids",
  p("Clemmensen reduction of a ketone is carried out in the presence of which of the following?"),
  opts(r"\(\mathrm{H_2}\) and Pt as catalyst", "Glycol with KOH", "Zn-Hg with HCl", r"\(\mathrm{LiAlH_4}\)"),
  ["C"],
  p(r"\(\mathrm{>C=O \xrightarrow{Zn\text{-}Hg,\,HCl} >CH_2}\); Clemmensen reduction"))

q(98, "Biomolecules",
  p("Which one of the following is employed as Antihistamine?"),
  opts("Omeprazole", "Chloramphenicol", "Diphenyl hydramine", "Norothindrone"),
  ["C"],
  p("Diphenyl hydramine is employed as Antihistamine"))

q(99, "Biomolecules",
  p("Which one of the following statements is not true regarding (+) Lactose?"),
  opts(r"(+) Lactose, \(\mathrm{C_{12}H_{22}O_{11}}\) contains 8-OH groups", "On hydrolysis (+) Lactose gives equal amount of D(+) glucose and D(+) galactose", r"(+) Lactose is a \(\beta\)-glycoside formed by the union of a molecule of D(+) glucose and a molecule of D(+) galactose", "(+) Lactose is reducing sugar and does not exhibit mutarotation"),
  ["D"],
  p("(+) lactose is a reducing sugar and it exhibit mutarotation"))

q(100, "The p-Block Elements",
  p("Which one of the following statement is not true?"),
  opts("Oxides of sulphur, nitrogen and carbon are the most widespread air pollutant", "pH of drinking water should be between 5.5 – 9.5", "Concentration of DO below 6 ppm is good for the growth of fish", "Clean water would have a BOD value of less than 5 ppm"),
  ["C"],
  None)

paper.save()
