"""21 Jan 2026 Shift 1, Chemistry (Q51-Q75), from Career Point's whole-paper PDF (Chemistry on pages 28-39)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(51, "The p-Block Elements",
  p("Consider the following reactions.",
    r"\(\mathrm{PbCl_2 + K_2CrO_4 \rightarrow A + 2KCl}\) (Hot solution)",
    r"\(\mathrm{A + NaOH \rightleftharpoons B + Na_2CrO_4}\)",
    r"\(\mathrm{PbSO_4 + 4CH_3COONH_4 \rightarrow (NH_4)_2SO_4 + X}\)",
    "In the above reactions, A, B and X are respectively."),
  opts(r"\(\mathrm{Na_2[Pb(OH)_2]}\), \(\mathrm{PbCrO_4}\) and \(\mathrm{(NH_4)_2[Pb(CH_3COO)_4]}\)",
       r"\(\mathrm{PbCrO_4}\), \(\mathrm{Na_2[Pb(OH)_4]}\) and \(\mathrm{[Pb(NH_3)_4]SO_4}\)",
       r"\(\mathrm{Na_2[Pb(OH)_2]}\), \(\mathrm{PbCrO_4}\) and \(\mathrm{[Pb(NH_3)_4]SO_4}\)",
       r"\(\mathrm{PbCrO_4}\), \(\mathrm{Na_2[Pb(OH)_4]}\) and \(\mathrm{(NH_4)_2[Pb(CH_3COO)_4]}\)"),
  ["D"],
  p(r"\(\mathrm{PbCl_2 + K_2CrO_4 \rightarrow \underset{(A)}{PbCrO_4} + 2KCl}\) (Hot solution)",
    r"\(\mathrm{PbCrO_4 + 4NaOH\ (excess) \rightarrow \underset{(B)}{Na_2[Pb(OH)_4]} + Na_2CrO_4}\)",
    r"\(\mathrm{PbSO_4 + 4CH_3COONH_4 \rightarrow \underset{(X)}{(NH_4)_2[Pb(CH_3COO)_4]} + (NH_4)_2SO_4}\)"))

q(52, "Classification of Elements and Periodicity in Properties",
  p("Which of the following represents the correct trend for the mentioned property?",
    "A. F &gt; P &gt; S &gt; B &ndash; Frist Ionization Energy",
    "B. Cl &gt; F &gt; S &gt; P &ndash; Electron Affinity",
    "C. K &gt; Al &gt; Mg &gt; B &ndash; Metallic character",
    r"D. \(\mathrm{K_2O > Na_2O > MgO > Al_2O_3}\) &ndash; Basic character",
    "Choose the correct answer from the option given below."),
  opts("A, B and D only", "A, B, C and D", "A and B only", "B and C only"),
  ["A"],
  p(r"\(\Rightarrow\) On moving left to right in a period IE increases and from top to bottom in a group IE decreases.",
    "F &gt; P &gt; S &gt; B (IE order)",
    r"\(\Rightarrow\) On moving left to right in a period metallic and basic character decreases.",
    "K &gt; Mg &gt; Al &gt; B (Metallic character order)",
    r"\(\Rightarrow\) On moving top to bottom in a group metallic and basic character increases.",
    r"\(\mathrm{K_2O > Na_2O > MgO > Al_2O_3}\)",
    r"\(\Rightarrow\) EA : Group 17 &gt; Group 16 &gt; Group 15",
    "Cl &gt; F &gt; S &gt; P"))

at(29)

q(53, "Hydrocarbons",
  p("Identify A in the following reaction.",
    img(53, 29, (185, 262, 545, 428), "A gives decalin with 2H2/Pt, and cyclohexane-1,2-dicarboxylic acid plus oxalic acid with KMnO4")),
  [{"label": "A", "body": img(53, 29, (215, 428, 338, 494), "option 1 structure")},
   {"label": "B", "body": img(53, 29, (433, 428, 556, 494), "option 2 structure")},
   {"label": "C", "body": img(53, 29, (645, 425, 775, 494), "option 3 structure")},
   {"label": "D", "body": img(53, 29, (863, 425, 990, 494), "option 4 structure")}],
  ["C"],
  p(img(53, 29, (185, 550, 495, 618), "A with 2H2/Pt and heat gives decalin"),
    img(53, 29, (185, 630, 545, 802), "KMnO4 oxidation of A gives cyclohexane-1,2-dicarboxylic acid and oxalic acid")))

q(54, "Amines",
  p(r"A hydrocarbon 'P' \(\mathrm{(C_4H_8)}\) on reaction with HCl gives an optically active compound 'Q' \(\mathrm{(C_4H_9Cl)}\) which on reaction with one mole of ammonia gives compound 'R' \(\mathrm{(C_4H_{11}N)}\). 'R' on diazotization followed by hydrolysis gives 'S'. Identify P, Q, R and S."),
  [{"label": "A", "body": img(54, 29, (215, 935, 740, 1110), "option 1: P, Q, R, S")},
   {"label": "B", "body": img(54, 29, (213, 1112, 575, 1232), "option 2: P, Q, R, S with cyclopropane rings")},
   {"label": "C", "body": img(54, 29, (215, 1250, 740, 1402), "option 3: P but-2-ene, Q 2-chlorobutane, R butan-2-amine, S butan-2-ol")},
   {"label": "D", "body": img(54, 30, (215, 130, 765, 270), "option 4: P, Q, R, S")}],
  ["C"],
  p(img(54, 30, (185, 315, 690, 688), "but-2-ene with HCl gives 2-chlorobutane, with NH3 butan-2-amine, with NaNO2/aq. HCl butan-2-ol")))

at(30)

q(55, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I:</strong> The number of pairs among \(\mathrm{[SiO_2, CO_2]}\), \(\mathrm{[SnO, SnO_2]}\), \(\mathrm{[PbO, PbO_2]}\) and \(\mathrm{[GeO, GeO_2]}\), which contain oxides that are both amphoteric is 2.",
    r"<strong>Statement II</strong> : \(\mathrm{BF_3}\) is an electron deficient molecule can act as a lewis acid, forms adduct with \(\mathrm{NH_3}\) and has a trigonal planar geometry.",
    "In the light of the above statement, choose the correct answer from the option given below."),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I is true but Statement II is false.", "Statement I is false Statement II is true."),
  ["A"],
  p(r"\(\Rightarrow \mathrm{SiO_2, CO_2, GeO, GeO_2}\) are acidic in nature. \(\mathrm{SnO, SnO_2, PbO, PbO_2}\) are amphoteric in nature.",
    r"\(\Rightarrow \mathrm{BF_3}\) is lewis acid according to Lewis octet theory and has \(sp^2\) hybridization with trigonal planar geometry and it can accept lone pair form ammonia to form adduct."))

q(56, "Some Basic Concepts of Chemistry",
  p("80 mL of a hydrocarbon on mixing with 264 mL of oxygen in a closed U-tube undergoes complete combustion. The residual gases after cooling to 273 K occupy 224 mL. When the system is treated with KOH solution, the volume decreases to 64 mL. The formula of the hydrocarbon is :"),
  opts(r"\(\mathrm{C_2H_4}\)", r"\(\mathrm{C_4H_{10}}\)", r"\(\mathrm{C_2H_2}\)", r"\(\mathrm{C_2H_6}\)"),
  ["C"],
  p(r"\(\mathrm{C_xH_{y(g)}} + \left(x + \frac{y}{4}\right)\mathrm{O_{2(g)}} \longrightarrow x\mathrm{CO_{2(g)}} + \frac{y}{2}\mathrm{H_2O_{(\ell)}}\)",
    r"\(t = 0\): 80, 264, 0, &ndash;",
    r"\(t = t_{final}\): &ndash;, \(264 - 80\left(x + \frac{y}{4}\right)\), \(80x\), &ndash;",
    r"\(264 - 80\left(x + \frac{y}{4}\right) + 80x = 224\)",
    r"\(264 - \frac{80y}{4} = 224\)",
    r"\(40 = \frac{80y}{4} \Rightarrow y = 2\)",
    r"\(264 - 80\left(x + \frac{y}{4}\right) = 64\)",
    r"\(264 - 80\left(x + \frac{1}{2}\right) = 64\)",
    r"\(264 - 80x - 40 = 64\)",
    r"\(x = 2\)"))

at(31)

q(57, "Some Basic Concepts of Chemistry",
  p("14.0 g of calcium metal is allowed to react with excess HCl at 1.0 atm pressure and 273 K. Which of the following statements is incorrect?",
    r"[Given : Molar mass in \(\text{g mol}^{-1}\) of Ca &ndash; 40, Cl &ndash; 35.5, H &ndash; 1 ]"),
  opts(r"0.35 mol of \(\mathrm{H_2}\) gas is evolved.", r"7.84L of \(\mathrm{H_2}\) gas is evolved.",
       r"33.3 of \(\mathrm{CaCl_2}\) is produced.", "The limiting reagent is calcium metal."),
  ["C"],
  p(r"\(\mathrm{Ca_{(s)} + 2HCl_{(g)} \longrightarrow CaCl_{2(s)} + H_{2(g)}}\)",
    r"\(\frac{14}{40} = 0.35\) mole of Ca (HCl in excess) gives 0.35 mole \(\mathrm{CaCl_2}\) and 0.35 mole \(\mathrm{H_2}\)",
    r"Volume of \(\mathrm{H_{2(g)}}\) evolved \(= 0.35 \times 22.4 = 7.84\) L",
    r"(3) is wrong because weight of \(\mathrm{CaCl_2} = .35 \times 111 = 38.85\) gm"))

q(58, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius method, 0.75 g of an organic compound gave 1.2 g of barium sulphate, find percentage of sulphur (molar mass 32 \(\text{g mol}^{-1}\)). Molar mass of barium sulphate is 233 \(\text{g mol}^{-1}\)."),
  opts("4.55%", "10.30%", "21.97%", "16.48%"),
  ["C"],
  p(r"\(\frac{n_{\mathrm{BaSO_4}} \times 32}{W_{(\text{unknown comp.})}} \times 100 = \frac{1.2 \times 32}{233} \times \frac{100}{0.75} = 21.97\%\)"))

q(59, "Solutions",
  p(r"Elements P and Q form two types of non-volatile, non-ionizable compounds PQ and \(\mathrm{PQ_2}\). When 1 g of PQ is dissolved in 50 g of solvent 'A'. \(\Delta T_b\) was 1.176 K while when 1 g of \(\mathrm{PQ_2}\) is dissolved in 50 g of solvent 'A', \(\Delta T_b\) was 0.689 K. (\(K_b\) of 'A' \(= 5\ \text{K kg mol}^{-1}\)). The molar masses of elements P and Q (in \(\text{g mol}^{-1}\)) respectively, are :"),
  opts("70,110", "65,145", "60,25", "25,60"),
  ["D"],
  p(r"\((\Delta T_b)_{PQ} = K_b m\)",
    r"\(1.176 = 5 \times \frac{1}{M_1} \times \frac{1000}{50}\)",
    r"\(M_1 = 85.03\)",
    r"\((\Delta T_b)_{PQ_2} = 5 \times \frac{1}{M_2} \times \frac{1000}{50} = 0.689\)",
    r"\(M_2 = 145.13\)",
    r"Let molar mass of P &amp; Q are \(M_P\) and \(M_Q\) respectively",
    r"\(M_P + M_Q = 85.03\)",
    r"\(M_P + 2M_Q = 145.13\)",
    r"\(M_P = 24.93 \approx 25\)",
    r"\(M_Q = 60.1 \approx 60\)"))

at(32)

q(60, "Amines",
  p(r"An organic compound (P) on treatment with aqueous ammonia under hot condition forms compound (Q) which on heating with \(\mathrm{Br_2}\) and KOH forms compound (R) having molecular formula \(\mathrm{C_6H_7N}\). Names of P, Q and R respectively are."),
  opts("Benzoic acid, benzamide, aniline", "Toluic acid, methylbenzamide, 2-methylaniline",
       "Benzoic acid,4-methylbenzamide,4-methylaniline.", "Phenylethanoic acid, phenylethanamide, benzamine"),
  ["A"],
  p(img(60, 32, (185, 688, 445, 852), "benzoic acid with NH3 and heat gives benzamide, which with Br2/KOH gives aniline")))

q(61, "Aldehydes, Ketones and Carboxylic Acids",
  p(r'''An organic compound "P" of molecular formula \(\mathrm{C_6H_{12}O_3}\) gives positive Iodoform test but negative Tollen's test. When "P" is treated with dilute acid, it produces "Q". "Q" gives positive Tollen's test and also iodoform test. The structure of "P" is :'''),
  [{"label": "A", "body": img(61, 32, (215, 958, 428, 1027), "option 1 structure")},
   {"label": "B", "body": img(61, 32, (648, 958, 912, 1030), "option 2 structure: CH3-CO-CH2-CH(OCH3)2")},
   {"label": "C", "body": img(61, 32, (215, 1032, 527, 1137), "option 3 structure")},
   {"label": "D", "body": img(61, 32, (645, 1030, 832, 1137), "option 4 structure")}],
  ["B"],
  p(img(61, 32, (185, 1185, 622, 1397), "the acetal P gives +ve iodoform and -ve Tollen's test; with H2O/H+ it gives CH3COCH2CHO, +ve for both")))

at(33)

q(62, "Organic Chemistry: Some Basic Principles and Techniques",
  p("From the following, the least stable structure is :"),
  [{"label": "A", "body": img(62, 33, (215, 163, 397, 230), "resonance structure 1")},
   {"label": "B", "body": img(62, 33, (648, 168, 832, 237), "resonance structure 2")},
   {"label": "C", "body": img(62, 33, (215, 238, 387, 314), "resonance structure 3")},
   {"label": "D", "body": img(62, 33, (648, 243, 817, 314), "resonance structure 4")}],
  ["C"],
  p(img(62, 33, (185, 380, 402, 478), "structure with positive charges on adjacent carbon and nitrogen"),
    "This resonating structure having +ve charge on adjacent atoms so it is least stable."))

q(63, "The d- and f-Block Elements",
  p(r"\(\mathrm{MnO_4^{2-}}\), in acidic medium, disproportionates to :"),
  opts(r"\(\mathrm{Mn_2O_7}\) and \(\mathrm{MnO_2}\)", r"\(\mathrm{MnO_4^-}\) and \(\mathrm{MnO}\)",
       r"\(\mathrm{MnO_4^-}\) and \(\mathrm{MnO_2}\)", r"\(\mathrm{Mn_2O_7}\) and \(\mathrm{MnO}\)"),
  ["C"],
  p(r"\(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)"))

q(64, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements:",
    r"<strong>Statement I</strong>: The number of species among \(\mathrm{SF_4}\), \(\mathrm{NH_4^+}\), \(\mathrm{[NiCl_4]}\), \(\mathrm{XeF_4}\), \(\mathrm{[PtCl_4]^{2-}}\), \(\mathrm{SeF_4}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\), that have tetrahedral geometry is 3.",
    r"<strong>Statement II</strong>: In the set \(\mathrm{[NO_2, BeH_2, BF_3, AlCl_3]}\), all the molecules have incomplete octet around central atom.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["C"],
  p("Statement-I",
    r"\(\mathrm{SF_4}\) (See-saw), \(\mathrm{XeF_4}\) (square planar), \(\mathrm{[PtCl_4]^{2-}}\) (square planar), \(\mathrm{[NiCl_4]^{2-}}\) (Tetrahedral), \(\mathrm{[Ni(CN)_4]^{2-}}\) (square planar), \(\mathrm{SeF_4}\) (See-saw), \(\mathrm{NH_4^+}\) (Tetrahedral)",
    "Statement-II",
    r"\(\mathrm{NO_2}\) (seven electrons on N), \(\mathrm{BeH_2}\) (four electrons on Be), \(\mathrm{BF_3}\) (six electrons on B), \(\mathrm{AlCl_3}\) (six electrons on Al)"),
  note="The question prints [NiCl4] without its 2− charge; the solution uses [NiCl4]2−.")

at(34)

q(65, "Coordination Compounds",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> Among \(\mathrm{[Cu(NH_3)_4]^{2+}}\), \(\mathrm{[Ni(en)_3]^{2+}}\), \(\mathrm{[Ni(NH_3)_6]^{2+}}\) and \(\mathrm{[Mn(H_2O)_6]^{2+}}\), \(\mathrm{[Mn(H_2O)_6]^{2+}}\), has the maximum number of unpaired electrons.",
    r"<strong>Statement II:</strong> The number of pairs among \(\mathrm{\{[NiCl_4]^{2-}, [Ni(CO)_4]\}}\), \(\mathrm{\{[NiCl_4]^{2-}, [Ni(CN)_4]^{2-}\}}\) and \(\mathrm{\{[Ni(CO)_4], [Ni(CN)_4]^{2-}\}}\) that contain only diamagnetic species is two.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is true but Statement II is false"),
  ["D"],
  p(r"\(\mathrm{[Cu(NH_3)_4]^{2+}} \Rightarrow d^9, dsp^2\) one unpaired electron",
    r"\(\mathrm{[Ni(en)_3]^{2+}} \Rightarrow d^8, sp^3d^2\) two unpaired electrons",
    r"\(\mathrm{[Ni(NH_3)_6]^{2+}} \Rightarrow d^8, sp^3d^2\) two unpaired electrons",
    r"\(\mathrm{[Mn(H_2O)_6]^{2+}} \Rightarrow d^5, sp^3d^2\) five unpaired electrons",
    r"\(\mathrm{[Ni(CO)_4]}\) (diamagnetic)",
    r"\(\mathrm{[NiCl_4]^{2-}}\) (paramagnetic)",
    r"\(\mathrm{[Ni(CN)_4]^{2-}}\) (diamagnetic)"))

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Identify correct statement from the following :",
    "A. Propanal and propanone are functional isomers.",
    "B. Ethoxyethane and methoxypropane are metamers.",
    "C. But-2-ene shows optical isomerism.",
    "D. But-1-ene and but-2-ene are functional isomers.",
    "E. Pentane and 2, 2-dimethyl propane are chain isomers.",
    "Choose the correct answer from the options given below :"),
  opts("B, C and D only", "A, B and C only", "A, B and E only", "C, D and E only"),
  ["C"],
  p(img(66, 34, (185, 1255, 397, 1332), "propanal and propanone"),
    "are Functional isomer",
    r"\(\mathrm{CH_3-CH=CH-CH_3}\) &amp; \(\mathrm{CH_3-CH_2-CH=CH_2}\) Are Positional isomer",
    r"\(\mathrm{CH_3-CH_2-O-CH_2-CH_3}\) &amp; \(\mathrm{CH_3-CH_2-CH_2-O-CH_3}\) are Metamer",
    r"\(\mathrm{CH_3-CH=CH-CH_3}\) does not have optical isomer",
    img(66, 35, (185, 212, 440, 282), "pentane and 2,2-dimethylpropane"),
    "Chain isomer"))

at(35)

q(67, "Biomolecules",
  p("Identify the correct statements.",
    "A. Arginine and Tryptophan are essential amino acids.",
    "B. Histidine does not contain heterocyclic ring in its structure.",
    "C. Proline is a six membered cyclic ring amino acid.",
    "D. Glycine does not have chiral centre.",
    r"E. Cysteine has characteristic feature of side chain as \(\mathrm{MeS-CH_2-CH_2-}\).",
    "Choose the correct answer from the options given below:"),
  opts("C and E Only", "B and E Only", "C and D Only", "A and D Only"),
  ["D"],
  p("- Histidine does contain heterocyclic ring.",
    "Proline is a five membered cyclic ring amino acid.",
    r"Cysteine has characteristic feature of side chain as \(\mathrm{-CH_2-SH}\)"))

q(68, "Thermodynamics",
  p("Which of the following graphs between pressure 'P' versus volume 'V' represent the maximum work done?"),
  [{"label": "A", "body": img(68, 35, (215, 725, 480, 972), "graph 1: p/bar against V/L")},
   {"label": "B", "body": img(68, 35, (650, 722, 912, 967), "graph 2: p/bar against V/L")},
   {"label": "C", "body": img(68, 35, (215, 975, 480, 1227), "graph 3: p/bar against V/L")},
   {"label": "D", "body": img(68, 35, (650, 985, 905, 1230), "graph 4: p/bar against V/L")}],
  ["D"],
  p("Area under the P v/s V curve, is equal to magnitude of work.",
    "In option (2) work done is zero while in remaining options net work done is negative due to expansion. NTA has given the answer without considering the negative sign that is considered only magnitude."),
  note="The source says NTA's answer (4) compares only the magnitude of work; with sign, all but option (2) give negative work.")

at(36)

q(69, "Equilibrium",
  p(r"For the reaction, \(\mathrm{N_2O_4 \rightleftharpoons 2NO_2}\), graph is plotted as shown below. Identify correct statements.",
    r"A. Standard free energy change for the reaction is \(-5.40\ \text{kJ mol}^{-1}\).",
    r"B. As \(\Delta G^\ominus\) in graph is positive, \(\mathrm{N_2O_4}\) will not dissociate into \(\mathrm{NO_2}\) at all.",
    "C. Reverse reaction will go to completion.",
    r"D. When 1 mole of \(\mathrm{N_2O_4}\) changes into equilibrium mixture, value of \(\Delta G^\ominus = -0.84\ \text{kJ mol}^{-1}\)",
    r"E. When 2 mole of \(\mathrm{NO_2}\) changes into equilibrium mixture, \(\Delta G^\ominus\) for equilibrium mixture is \(-6.24\ \text{kJ mol}^{-1}\).",
    img(69, 36, (225, 360, 530, 545), "G against fraction of N2O4 dissociated at constant p, T: minimum E 0.84 below A, B 5.40 above A"),
    "Choose the correct answer from the options given below :"),
  opts("D and E only", "C and E only", "A and D only", "B and C only"),
  ["A"],
  p(r"(A) \(\Delta_r G^\circ = G^\circ_B - G^\circ_A = +\text{ve}\)",
    r"(B) \(\Delta_r G^\circ = +\text{ve}\), \(\mathrm{N_2O_4}\) will partially dissociates into \(\mathrm{NO_2}\).",
    "(C) For reverse reaction It is partially completed as there is equilibrium at E.",
    r"(D) For 1 mole \(\mathrm{N_2O_4}\); \(\Delta_r G^\circ = -0.84\ \text{kJ mol}^{-1}\)",
    r"(E) For 2 mole \(\mathrm{NO_2}\); \(\Delta G^\circ = -5.4 - 0.84 = -6.24\ \text{kJ mol}^{-1}\)"),
  note="The solution repeats the question's graph; left out.")

q(70, "Structure of Atom",
  p("Given below are two statements:",
    "<strong>Statement I</strong>: When an electric discharge is passed through gaseous hydrogen, the hydrogen molecules dissociate and the energetically excited hydrogen atoms produce electromagnetic radiation of discrete frequencies.",
    r"<strong>Statement II:</strong> The frequency of second line of Balmer series obtained from \(\mathrm{He^+}\) is equal to that of first line of Lyman series obtained from hydrogen atom.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["A"],
  p(r"\(\frac{1}{\lambda} = RZ^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"For I<sup>st</sup> line of lyman series in H -atom: \(\frac{1}{\lambda} = R(1)^2\left(\frac{1}{1^2} - \frac{1}{2^2}\right) = \frac{3R}{4}\)",
    r"for 2<sup>nd</sup> line of Balmer series of \(\mathrm{He^+}\): \(\frac{1}{\lambda'} = R(2)^2\left(\frac{1}{2^2} - \frac{1}{4^2}\right) = \frac{3R}{4}\)",
    r"As \(\lambda\) and \(\lambda'\) is equal so frequency of these lines will be also equal."))

at(37)

q(71, "Chemical Kinetics",
  p(r"Pre-exponential factors of two different reactions of same order are identical. Let activation energy of first reaction exceeds the activation energy of second reaction by \(20\ \text{kJ mol}^{-1}\). If \(k_1\) and \(k_2\) are the rate constants of first and second reaction respectively at 300 K, then \(\ln\frac{k_2}{k_1}\) will be (nearest integer) \(\left[R = 8.3\ \text{J K}^{-1}\text{mol}^{-1}\right]\)"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(A \xrightarrow{\text{RX}^n(1)}\) product \(E_1\); \(B \xrightarrow{\text{RX}^n(2)}\) product \(E_2\)",
    "Assuming 'A' same for both reaction.",
    r"\(\ln k_1 = \ln A - \frac{E_1}{300R}\)",
    r"\(\ln k_2 = \ln A - \frac{E_2}{300R}\)",
    r"\(\ln\left(\frac{k_2}{k_1}\right) = \frac{E_1 - E_2}{300R} = \frac{20 \times 1000}{300R} = 8.032\)"),
  note="Source typo: the second Arrhenius line is printed as ln k1; it is ln k2.")

q(72, "Electrochemistry",
  p(r"The pH and conductance of a weak acid (HX) was found to be 5 and \(4 \times 10^{-5}\) S, respectively. The conductance was measured under standard condition using a cell where the electrode plates having a surface area of \(1\ \text{cm}^2\) were at a distance of 15 cm apart. The value of the limiting molar conductivity is ______ \(\text{S m}^2\text{mol}^{-1}\). (nearest integer)",
    r"(Given: degree of dissociation of the weak acid (\(\alpha\)) \(\ll 1\))"),
  [], {"value": 6, "tolerance": 0},
  p(r"pH = 5",
    r"\([\mathrm{H^+}] = 10^{-5} = [\mathrm{HX}]\cdot\alpha = [\mathrm{HX}]\cdot\frac{\Lambda_m}{\Lambda_m^\infty}\)",
    r"\(\Lambda_m = \frac{k \times 1000}{[\mathrm{HX}]}\)",
    r"\(K = G \cdot G^* = 4 \times 10^{-5} \times \frac{15}{1} = 6 \times 10^{-4}\ \text{S cm}^{-1}\)",
    r"\([\mathrm{H^+}] = 10^{-5} = [\mathrm{HX}] \times \frac{6 \times 10^{-4} \times 1000}{\Lambda_m^\infty \times [\mathrm{HX}]}\)",
    r"\(\Lambda_m^\infty = 60000\ \text{S cm}^2\text{mol}^{-1}\)",
    r"\(\Lambda_m^\infty = 6\ \text{S m}^2\text{mol}^{-1}\)"))

at(38)

q(73, "Thermodynamics",
  p("Use the following data :",
    r"<table><tr><th>Substance</th><th>\(\Delta_f H^\ominus\) (500 K) \(\text{kJ mol}^{-1}\)</th><th>\(S^\ominus\) (500 K) \(\text{J K}^{-1}\text{mol}^{-1}\)</th></tr>"
    r"<tr><td>\(\mathrm{AB(g)}\)</td><td>32</td><td>222</td></tr>"
    r"<tr><td>\(\mathrm{A_2(g)}\)</td><td>6</td><td>146</td></tr>"
    r"<tr><td>\(\mathrm{B_2(g)}\)</td><td>X</td><td>280</td></tr></table>",
    r"One mole each of \(\mathrm{A_2(g)}\) and \(\mathrm{B_2(g)}\) are taken in a 1L closed flask and allowed to establish the equilibrium at 500 K.",
    r"\(\mathrm{A_2(g) + B_2(g) \rightleftharpoons 2AB(g)}\)",
    r"The value of x (in \(\text{kJ mol}^{-1}\)) is ______ (Nearest integer)",
    r"(Given: \(\log K = 2.2\), \(R = 8.3\ \text{J K}^{-1}\text{mol}^{-1}\))"),
  [], {"value": 70, "tolerance": 0},
  p(r"\(\mathrm{A_2 + B_2 \xrightarrow{500K} 2AB}\), \(\log K = 2.2\)",
    r"\(\Delta H^\circ = (2 \times 32) - (6 + x) = (58 - x)\) kJ",
    r"\(\Delta S^\circ = (2 \times 222) - (146 + 280) = 18\) Joule",
    r"\(\Delta G^\circ = -RT\ln K = -\frac{8.314 \times 500 \times 2.2 \times 2.303}{1000} = -21.06\)",
    r"\(\Delta H^\circ - T\Delta S^\circ = -21.06\)",
    r"\(58 - x - 500\left(\frac{18}{1000}\right) = -21.06\)",
    r"\(x = 70.06\) kJ/mol"))

at(39)

q(74, "Amines",
  p("Consider the following reaction sequence",
    img(74, 39, (185, 140, 805, 287), "benzene nitrated at 333 K to P, reduced by Sn/HCl to Q, acetylated to R, nitrated to S, hydrolysed with HCl/EtOH to T"),
    "The percentage of nitrogen in product 'T' formed is ______ %. (Nearest integer)",
    r"(Given molar mass in \(\text{g mol}^{-1}\) H : 1, C : 12, N : 14, O : 16 )"),
  [], {"value": 20, "tolerance": 0},
  p(img(74, 39, (185, 385, 590, 822), "benzene to nitrobenzene to aniline to acetanilide to p-nitroacetanilide to p-nitroaniline (T)"),
    r"Mol. wt \(= 6 \times 12 + (6 \times 1) + (2 \times 14) + (2 \times 16) = 138\)",
    r"\(\%\ \text{N} = \frac{28}{138} \times 100 = 20.29\%\)"))

q(75, "The d- and f-Block Elements",
  p("Consider the following reactions:",
    r"\(\mathrm{NaCl + K_2Cr_2O_7 + H_2SO_4 \rightarrow A + KHSO_4 + NaHSO_4 + H_2O}\)",
    r"\(\mathrm{A + NaOH \rightarrow B + NaCl + H_2O}\)",
    r"\(\mathrm{B + H_2SO_4 + H_2O_2 \rightarrow C + Na_2SO_4 + H_2O}\)",
    r"In the product 'C', 'X' is the number of \(\mathrm{O_2^{2-}}\) units, 'Y' is the total number oxygen atoms present and 'Z' is the oxidation state of Cr. The value of X + Y + Z is ______."),
  [], {"value": 13, "tolerance": 0},
  p(r"\(\mathrm{A \rightarrow CrO_2Cl_2}\)",
    r"\(\mathrm{B \rightarrow Na_2CrO_4}\)",
    r"\(\mathrm{C \rightarrow CrO_5}\)",
    img(75, 39, (185, 1285, 322, 1378), "butterfly structure of CrO5 with Cr in +6 state"),
    r"\(X = 2\), \(Y = 5\) and \(Z = 6\)"))


paper.save()
