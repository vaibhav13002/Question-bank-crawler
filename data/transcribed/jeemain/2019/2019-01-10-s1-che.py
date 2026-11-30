"""10 Jan 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
HC = "Hydrocarbons"
HAL = "Haloalkanes and Haloarenes"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PHENOL = "Alcohols, Phenols and Ethers"
EQ = "Equilibrium"
COORD = "Coordination Compounds"
DF = "The d- and f-Block Elements"

at(17)

q(1, BOND,
  p(r"The type of hybridisation and number of lone pair (s) of electrons of Xe in \(\mathrm{XeOF_4}\), respectively, are:"),
  opts(r"\(\mathrm{sp^3d}\) and 2", r"\(\mathrm{sp^3d^2}\) and 2", r"\(\mathrm{sp^3d}\) and 1", r"\(\mathrm{sp^3d^2}\) and 1"),
  ["D"],
  p(img(1, 17, (180, 548, 360, 675),
        "Structure of XeOF4: Xe at the centre with a lone pair, double bonded to O at the top and single bonded to four F atoms"),
    r"number of b.p = 5",
    r"number of l.p = 1",
    r"\(\mathrm{sp^3d^2}\) hybridisation"))

q(2, "Surface Chemistry",
  p("Which of the following is not an example of heterogenous catalytic reaction ?"),
  opts(r"Ostwald's process", "Combustion of coal", "Hydrogenation of vegetable oils", r"Haber's process"),
  ["B"],
  p("Combustion of coal donot use heterogeneous catalyst",
    r"Ostwald process \(\mathrm{V_2O_5(s)}\)",
    r"Hydrogenation of vegetable oils \(\mathrm{Ni(s)}\)",
    r"Haber process \(\mathrm{Fe/Mo(s)}\)"))

q(3, HC,
  p("Which hydrogen in compound (E) is easily replaceable during bromination reaction in presence of light ?",
    r"\(\mathrm{\overset{\delta}{CH_3}{-}\overset{\gamma}{CH_2}{-}\overset{\beta}{CH}{=}\overset{\alpha}{CH_2}}\)  (E)"),
  opts(r"\(\beta\) - hydrogen", r"\(\alpha\) - hydrogen", r"\(\gamma\) - hydrogen", r"\(\delta\)- hydrogen"),
  ["C"],
  p(img(3, 17, (185, 1200, 1020, 1370),
        "Reaction scheme: CH3-CH2-CH=CH2 (E), with the positions labelled delta, gamma, beta, alpha from the CH3 end, reacts with Br2/hv to give the resonance stabilised allylic free radical CH3-CH(dot)-CH=CH2, then CH3-CHBr-CH=CH2 with Br on the gamma carbon"),
    "resonance stabilize free radical"))

at(18)

q(4, "Hydrogen",
  p("The total number of isotopes of hydrogen and number of radioactive isotopes among them, respectively, are :"),
  opts("3 and 2", "2 and 1", "2 and 0", "3 and 1"),
  ["D"],
  p(r"Total number of isotopes of hydrogen are \(\mathrm{{}_1H^1,\ {}_1H^2,\ {}_1H^3}\) (P), (D), (T)",
    r"and only \(\mathrm{{}_1H^3}\) or T is a radioactive isotope"))

q(5, "Thermodynamics",
  p(r"A process has \(\Delta H = 200\ \mathrm{J\ mol^{-1}}\) and \(\Delta S = 40\ \mathrm{JK^{-1}\ mol^{-1}}\). Out of the values given below, choose the minimum temperature above which the process will be spontaneous:"),
  opts("4 K", "20 K", "5 K", "12 K"),
  ["C"],
  p(r"For a process to be spontaneous, \(\Delta G \lt 0\)",
    r"&amp; \(\Delta G = \Delta H - T\Delta S\)",
    "at equilibrium",
    r"\(\Delta G = 0\), \(\therefore\ \Delta H = T_e\Delta S\)",
    r"\(\therefore\ T_e = \frac{\Delta H}{\Delta S} = \frac{200}{40} = 5\) K",
    r"\(\therefore\) If \(T &gt; T_e\), \(\Delta G \lt 0\) and the process will be spontaneous"))

q(6, EQ,
  p(r"A mixture of 100 m mol of \(\mathrm{Ca(OH)_2}\) and 2 g of sodium sulphate was dissolved in water and the volume was made up to 100 mL. The mass of calcium sulphate formed and the concentration of \(\mathrm{OH^-}\) in resulting solution, respectively, are : (Molar mass of \(\mathrm{Ca(OH)_2}\), \(\mathrm{Na_2SO_4}\) and \(\mathrm{CaSO_4}\) are 74, 143 and 136 g \(\mathrm{mol^{-1}}\), respectively; \(K_{sp}\) of \(\mathrm{Ca(OH)_2}\) is \(5.5 \times 10^{-6}\))"),
  opts(r"13.6g, 0.28 mol \(\mathrm{L^{-1}}\)", r"13.6g, 0.14 mol \(\mathrm{L^{-1}}\)",
       r"1.9g, 0.28 mol \(\mathrm{L^{-1}}\)", r"1.9g, 0.14 mol \(\mathrm{L^{-1}}\)"),
  ["C"],
  p(r"\(\mathrm{Ca(OH)_2 + Na_2SO_4 \rightarrow CaSO_4 + 2NaOH}\)",
    "100 m mole, 14 m mole",
    "86 m mole, –, 14 m mole, 28 m mole",
    r"\(\therefore\ W_{\mathrm{CaSO_4}} = 14 \times 10^{-3} \times 136 = 1.9\) gm",
    r"\(\mathrm{[OH^-]} = \frac{28}{100} = 0.28\) M"))

at(19)

q(7, PHENOL,
  p("The increasing order of the pKa values of the following compounds is :",
    img(7, 19, (180, 135, 630, 335),
        "Four phenols: A is phenol; B is 4-nitrophenol (NO2 para to OH); C is 3-nitrophenol (NO2 meta to OH); D is 4-methoxyphenol (OMe para to OH)")),
  opts(r"B \(\lt\) C \(\lt\) D \(\lt\) A", r"B \(\lt\) C \(\lt\) A \(\lt\) D", r"D \(\lt\) A \(\lt\) C \(\lt\) B", r"C \(\lt\) B \(\lt\) A \(\lt\) D"),
  ["B"],
  p(img(7, 19, (180, 385, 700, 615),
        "Acidity order drawn as structures: B (4-nitrophenol, -I and -m) greater than C (3-nitrophenol, -I) greater than A (phenol) greater than D (4-methoxyphenol, +m)"),
    r"pKa order = B \(\lt\) C \(\lt\) A \(\lt\) D"))

q(8, "General Principles and Processes of Isolation of Elements",
  p("Hall- Heroult's process is given by :"),
  opts(r"\(\mathrm{Cu^{2+}(aq) + H_2(g) \rightarrow Cu(s) + 2H^+(aq)}\)",
       r"\(\mathrm{Cr_2O_3 + 2Al \rightarrow Al_2O_3 + 2Cr}\)",
       r"\(\mathrm{2Al_2O_3 + 3C \rightarrow 4Al + 3CO_2}\)",
       r"\(\mathrm{ZnO + C \xrightarrow{Coke,\,1673\,K} Zn + CO}\)"),
  ["C"],
  p("Hall heroult's process is given by",
    r"\(\mathrm{2Al_2O_3 + 3C \rightarrow 4Al + 3CO_2}\)"))

q(9, "Classification of Elements and Periodicity in Properties",
  p("The electronegativity of aluminium is similar to :"),
  opts("Beryllium", "Carbon", "Boron", "Lithium"),
  ["A"],
  p("EN of Al = 1.5", "EN of Be = 1.5"))

q(10, "The s-Block Elements",
  p(r"The metal used for making X–ray tube window is :".replace(r"–", "–")),
  opts("Ca", "Na", "Mg", "Be"),
  ["D"],
  p("'Be' metal is used in x ray tube window it is transparent to x rays"))

q(11, "The Solid State",
  p(r"Which primitive unit cell has unequal edge lengths (\(a \neq b \neq c\)) and all axial angles different from \(90^\circ\)?"),
  opts("Hexagonal", "Tetragonal", "Triclinic", "Monoclinic"),
  ["C"],
  p(r"Triclinic primitive cell has unequal edge lengths &amp; all axial angles different from \(90^\circ\)"))

at(20)

q(12, "Structure of Atom",
  p("Which of the graphs shown below does not represent the relationship between incident light and the electron ejected from metal surface ?"),
  opts(img(12, 20, (215, 190, 460, 385),
           "Graph of K.E. of electrons against energy of light: zero along the axis up to a threshold, then a straight line rising"),
       img(12, 20, (725, 190, 970, 385),
           "Graph of K.E. of electrons against frequency of light: a straight line rising from the origin"),
       img(12, 20, (212, 405, 460, 600),
           "Graph of K.E. of electrons against intensity of light: a horizontal line at constant height"),
       img(12, 20, (725, 405, 1030, 600),
           "Graph of number of electrons against frequency of light: zero up to a threshold frequency, then a step up to a constant value")),
  ["B"],
  p(r"\(\mathrm{K.E.} = h\nu - h\nu_0\)",
    r"\(y = mx - c\)",
    "intercept is negative so option (2) is incorrect"))

q(13, "Amines",
  p("The major product formed in the reaction given below will be :",
    img(13, 20, (180, 950, 520, 1050),
        "A bicyclic compound (cyclohexane fused to cyclopentane) with a CH2NH2 group on the five-membered ring, treated with NaNO2, aqueous HCl, 0 to 5 degrees C")),
  opts(img(13, 20, (217, 1095, 430, 1180),
           "Two fused six-membered rings (decalin) with a CH2NO2 group on one ring"),
       img(13, 20, (724, 1095, 920, 1180),
           "Cyclohexane fused to cyclopentane with NO2 on the five-membered ring"),
       img(13, 20, (216, 1205, 390, 1295),
           "Cyclohexane fused to cyclopentane with OH on the five-membered ring"),
       img(13, 20, (724, 1200, 925, 1295),
           "Two fused six-membered rings (decalin) with an OH group on one ring")),
  ["D"],
  p(img(13, 21, (175, 145, 845, 605),
        "Mechanism: the CH2NH2 compound with NaNO2/aq HCl, 0-5 C gives the diazonium ion CH2-N2+, loss of N2 gives the primary carbocation, ring expansion gives the decalin-type secondary carbocation, and H2O gives the decalin alcohol (major product)")),
  status="DROPPED", key="Career Point: question dropped",
  note="The source marks this question as dropped (no answer key). Its solution works to option (4), the ring-expanded alcohol, which is stored as the answer.")

at(21)

q(14, EQ,
  p(r"The values of \(K_p/K_c\) for the following reactions at 300 K are, respectively : (At 300 K, \(RT = 24.62\ \mathrm{dm^3\ atm\ mol^{-1}}\))",
    r"\(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}\)",
    r"\(\mathrm{N_2O_4(g) \rightleftharpoons 2NO(g)}\)",
    r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)"),
  opts(r"\(24.62\ \mathrm{dm^3\ atm\ mol^{-1}}\), \(606.0\ \mathrm{dm^6\ atm^2\ mol^{-2}}\), \(1.65 \times 10^{-3}\ \mathrm{dm^{-6}\ atm^{-2}\ mol^2}\)",
       r"1, \(4.1 \times 10^{-2}\ \mathrm{dm^3\ atm^{-1}\ mol}\), \(606\ \mathrm{dm^6\ atm^2\ mol^{-2}}\)",
       r"1, \(24.62\ \mathrm{dm^3\ atm\ mol^{-1}}\), \(1.65 \times 10^{-3}\ \mathrm{dm^{-6}\ atm^{-2}\ mol^2}\)",
       r"1, \(24.62\ \mathrm{dm^3\ atm\ mol^{-1}}\), \(606.0\ \mathrm{dm^6\ atm^2\ mol^{-2}}\)"),
  ["C"],
  p(r"\(\frac{K_P}{K_c} = (RT)^{\Delta n_g}\)",
    r"for reaction I, \(\Delta n_g = 0\)",
    r"\(\therefore\ K_P = K_c \Rightarrow \frac{K_P}{K_c} = 1\)",
    r"for reaction II, \(\Delta n_g = 1\)",
    r"\(\therefore\ \frac{K_P}{K_c} = (RT)^1 = 24.62\ \mathrm{dm^3\ atm\ mol^{-1}}\)",
    r"for reaction III, \(\Delta n_g = (-2)\)",
    r"\(\therefore\ \frac{K_P}{K_c} = (RT)^{-2} = 1.649 \times 10^{-3}\ \mathrm{dm^{-6}\ atm^{-2}\ mol^2}\)"),
  note="The second reaction is printed as N2O4 giving 2NO; it is presumably N2O4 giving 2NO2. Delta n = 1 either way, so the answer is unaffected.")

at(22)

q(15, "Chemical Kinetics",
  p(r"Consider the given plots for a reaction obeying Arrhenius equation (\(0^\circ\mathrm{C} \lt T \lt 300^\circ\mathrm{C}\)) : (K and \(E_a\) are rate constant and activation energy, respectively)",
    img(15, 22, (170, 170, 500, 360),
        "Two graphs. Plot I: K against Ea, a curve starting high and falling steadily towards the axis. Plot II: K against T (degrees C), a curve starting at a nonzero value, rising slowly and then more and more steeply"),
    "Choose the correct option :"),
  opts("I is right but II is wrong", "Both I and II are correct", "Both I and II are wrong", "I is wrong but II is right"),
  ["B"],
  p(r"\(K = Ae^{-E_a/RT}\)",
    "On increasing activation energy K decreases &amp; on increasing temperature K increases."))

q(16, GOC,
  p(r"If dichloromethane (DCM) and water (\(\mathrm{H_2O}\)) are used for differential extraction, which one of the following statements is correct ?"),
  opts(r"DCM and \(\mathrm{H_2O}\) would stay as upper and lower layer respectively in the separating funnel (S.F.)",
       r"DCM and \(\mathrm{H_2O}\) will make turbid/ colloidal mixture",
       r"DCM and \(\mathrm{H_2O}\) would stay as lower and upper layer respectively in the S.F.",
       r"DCM and \(\mathrm{H_2O}\) will be miscible clearly"),
  ["C"],
  p("DCM has higher density and it is immiscible with water it will form lower layer and water will form upper layer in separating funnel"))

q(17, ALD,
  p("Which dicarboxylic acid in presence of a dehydrating agent is least reactive to give an anhydride?"),
  opts(img(17, 22, (180, 975, 420, 1145),
           "Hexanedioic (adipic) acid drawn as a horseshoe: a chain of four CH2 groups with a COOH group at each end"),
       img(17, 22, (545, 985, 790, 1085),
           "Benzene-1,2-dicarboxylic acid (phthalic acid): two COOH groups on adjacent carbons of a benzene ring"),
       img(17, 22, (180, 1150, 400, 1390),
           "Succinic acid: HOOC-CH2-CH2-COOH drawn as a chain with two C(=O)OH ends and two CH2 groups"),
       img(17, 22, (540, 1160, 810, 1345),
           "Cyclopentane with two adjacent CO2H groups, one on a wedge bond and one on a hashed bond (trans)")),
  ["A"],
  p(img(17, 23, (180, 143, 625, 750),
        "Four reactions: (1) the long-chain dicarboxylic acid on strong heating gives cyclopentanone and CO2; (2) phthalic acid with P2O5 loses H2O to give phthalic anhydride; (3) succinic acid with P2O5 loses H2O to give succinic anhydride; (4) cyclopentane-1,2-dicarboxylic acid with P2O5 loses H2O to give the bicyclic cyclic anhydride")))

at(23)

q(18, HAL,
  p("The major product of the following reaction is",
    img(18, 23, (180, 795, 520, 935),
        "Reactant: a chain bearing a phenyl group and a methyl branch, with Br on two carbons, treated with excess alcoholic KOH and heat")),
  opts(img(18, 23, (215, 935, 440, 1015),
           "Ph-C(CH3)=CH-CH=CH-CH2-CH3 drawn as a skeletal conjugated diene with phenyl on a methyl-substituted double bond"),
       img(18, 23, (725, 955, 950, 1012),
           "Ph-CH(CH3)-CH=CH-CH=CH-CH3 drawn as a skeletal conjugated diene with phenyl on a methyl-substituted sp3 carbon"),
       img(18, 23, (215, 1030, 400, 1140),
           "Ph-C(CH3)=CH-CH2-CH=CH-CH3 drawn as a skeletal non-conjugated diene"),
       img(18, 23, (725, 1000, 850, 1140),
           "Ph-CH(CH3)-CH=CH-CH=CH-CH3 drawn with a zigzag chain turning back, with a cis-type double bond in the middle")),
  ["A"],
  p(img(18, 23, (180, 1180, 700, 1315),
        "The dibromo compound with excess alcoholic KOH and heat gives the conjugated diene product Ph-C(CH3)=CH-CH=CH-CH2-CH3"),
    r"This is example of dehydrohalogenation by \(\mathrm{E_2}\) mechanism"))

at(24)

q(19, ALD,
  p("The major product 'X' formed in the following reaction is :",
    img(19, 24, (170, 140, 560, 280),
        "A cyclohexenone ring (C=O next to a ring carbon bearing CH2-C(=O)-OCH3, with a C=C in the ring) treated with NaBH4 in MeOH to give X")),
  opts(img(19, 24, (215, 290, 430, 415),
           "Cyclohexane ring with OH on one carbon and CH2CH2OH on the next carbon"),
       img(19, 24, (725, 290, 930, 415),
           "Cyclohexene ring with OH on one carbon and CH2CH2OH on the next carbon, the C=C kept"),
       img(19, 24, (220, 420, 440, 555),
           "Cyclohexene ring with OH on one carbon and CH2-C(=O)-OCH3 on the next carbon, the C=C kept"),
       img(19, 24, (725, 420, 920, 555),
           "Cyclohexenone ring with C=O and a CH2-C(=O)-H group on the next carbon")),
  ["C"],
  p(img(19, 24, (180, 700, 760, 850),
        "The keto ester with NaBH4/MeOH gives the hydroxy ester: the ring C=O becomes CH-OH while the ester and C=C are unchanged"),
    r"\(\mathrm{NaBH_4}\) is metal hydride it can reduce carbonyl group (\(&gt;C=O\)) in alcohol but it do not reduce ester and C = C"))

q(20, BOND,
  p("Two pi and half sigma bonds are present in :"),
  opts(r"\(\mathrm{O_2}\)", r"\(\mathrm{N_2^+}\)", r"\(\mathrm{O_2^+}\)", r"\(\mathrm{N_2}\)"),
  ["B"],
  p(r"\(\mathrm{N_2^+}\) (13e\(^-\)) = \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \pi 2p_x^2 = \pi 2p_y^2\ \sigma 2p_z^1\)",
    r"\(\mathrm{N_2^+} \Rightarrow\) BO = 2.5 \(\Rightarrow\) [\(\pi\)-bond = 2, \(\sigma\) bond = \(\frac{1}{2}\)]",
    "Similarly",
    r"\(\mathrm{N_2} \Rightarrow\) BO = 3 \(\Rightarrow\) [\(\pi\)-bond = 2, \(\sigma\) bond = 1]",
    r"\(\mathrm{O_2^+} \Rightarrow\) BO = 2.5 \(\Rightarrow\) [\(\pi\)-bond = 1.5, \(\sigma\) bond = 1]",
    r"\(\mathrm{O_2} \Rightarrow\) BO = 2 \(\Rightarrow\) [\(\pi\)-bond = 1, \(\sigma\) bond = 1]"))

at(25)

q(21, "Biomolecules",
  p(r"The correct structure of product 'P' in the following reactions is :",
    r"Asn – Ser + \(\mathrm{(CH_3CO)_2O}\) (excess) \(\xrightarrow{\mathrm{NEt_3}}\) P".replace(r"–", "–")),
  opts(img(21, 25, (215, 195, 560, 385),
           "Peptide: N-acetylated serine (CH2OCOCH3 side chain) joined by an amide bond to asparagine with free CH2CONH2 side chain and free COOH at the end"),
       img(21, 25, (725, 170, 1085, 385),
           "Peptide: N-acetylated asparagine (CH2CONH2 side chain kept) joined by an amide bond to serine whose CH2OH is acetylated to CH2OCOCH3, with free COOH"),
       img(21, 25, (213, 390, 590, 575),
           "Peptide: N-acetylated serine (CH2OCOCH3) joined by an amide bond to asparagine whose side chain ends in an ester-like OCOCH3 group, with free COOH"),
       img(21, 25, (725, 385, 1085, 575),
           "Peptide: N-acetylated asparagine with side chain CONHCOCH3, joined by an amide bond to serine with CH2OCOCH3 and free COOH")),
  ["B"],
  p(img(21, 25, (190, 640, 640, 1340),
        "Asparagine and serine join to give the dipeptide Asn-Ser (NH2-CH(CH2CONH2)-CO-NH-CH(CH2OH)-COOH); with (CH3CO)2O/NEt3 (acetylation) the N-terminal NH2 becomes NHCOCH3 and the serine OH becomes OCOCH3, giving CH3CO-NH-CH(CH2CONH2)-CO-NH-CH(CH2-O-CO-CH3)-COOH")))

at(26)

q(22, COORD,
  p(r"Wilkinson catalyst is : (Et = \(\mathrm{C_2H_5}\))"),
  opts(r"\(\mathrm{[(Ph_3P)_3\ RhCl]}\)", r"\(\mathrm{[(Et_3P)_3RhCl]}\)", r"\(\mathrm{[(Et_3P)_3IrCl]}\)", r"\(\mathrm{[(Ph_3P)_3IrCl]}\)"),
  ["A"],
  p(r"Wilkinson catalyst is \(\mathrm{[(Ph_3P)_3\ RhCl]}\)"))

q(23, "Hydrogen",
  p("The chemical nature of hydrogen peroxide is :"),
  opts("Oxidising agent in acidic medium, but not in basic medium",
       "Oxidising and reducing agent in both acidic and basic medium",
       "Reducing agent in basic medium, but not in acidic medium",
       "Oxidising and reducing agent in acidic medium, but not in basic medium."),
  ["B"],
  p(r"\(\mathrm{H_2O_2}\) act as O.A and R.A in both acidic and basic medium"))

q(24, HC,
  p("The major product of the following reaction is :",
    img(24, 26, (180, 800, 600, 915),
        "A 3-methoxyphenyl ring bearing a chain CH2CH2-CH(CH3)-CH2Cl, treated with (i) anhydrous AlCl3 and (ii) H2O")),
  opts(img(24, 26, (215, 960, 420, 1050),
           "Methoxy-substituted benzene fused to a five-membered ring carrying a gem-dimethyl carbon (indane type)"),
       img(24, 26, (725, 930, 920, 1050),
           "Methoxy-substituted benzene fused to a six-membered ring with a CH3 substituent (tetralin type), OCH3 next to the ring fusion"),
       img(24, 26, (214, 1060, 370, 1195),
           "Benzene with OCH3 fused to a five-membered ring carrying a gem-dimethyl carbon next to the OCH3 side (indane type)"),
       img(24, 26, (725, 1070, 990, 1200),
           "Methoxy-substituted benzene fused to a six-membered ring with a CH3 substituent (tetralin type), OCH3 away from the ring fusion")),
  ["A"],
  p(img(24, 27, (180, 170, 770, 775),
        "With AlCl3 (loss of AlCl4-) the CH2Cl compound gives the primary carbocation CH2+, which rearranges (hydride shift) to the tertiary carbocation; intramolecular Friedel-Crafts attack gives the methoxy indane with a gem-dimethyl group")))

at(27)

q(25, DF,
  p("The effect of lanthanoid contraction in the lanthanoid series of elements by and large means :"),
  opts("increase in atomic radii and decrease in ionic radii", "increase in both atomic and ionic radii",
       "decrease in both atomic and ionic radii", "decrease in atomic radii and increase in ionic radii"),
  ["C"],
  p("Due to lanthanoid contraction both atomic radii and ionic radius decreases gradually in the lanthanoid series"))

q(26, "Environmental Chemistry",
  p("Water filled in two glasses A and B have BOD values of 10 and 20, respectively. The correct statement regarding them, is :"),
  opts("B is more polluted than A.", "A is suitable for drinking, whereas B is not .",
       "Both A and B are suitable for drinking", "A is more polluted than B."),
  ["A"],
  p("Drinkable water would have BOD value of less than 5 ppm whereas highly polluted water could have a BOD value of 17 ppM or more so B is more polluted than A."))

at(28)

q(27, ALD,
  p("The decreasing order of ease of alkaline hydrolysis for the following esters in",
    img(27, 28, (180, 134, 450, 570),
        "Four ethyl benzoates: (I) ethyl benzoate, C6H5-COOC2H5; (II) 4-chloro (Cl para to the ester); (III) 4-nitro (O2N para to the ester); (IV) 4-methoxy (CH3O para to the ester)")),
  opts(r"III &gt; II &gt; IV &gt; I", r"IV &gt; II &gt; III &gt; I", r"III &gt; II &gt; I &gt; IV", r"II &gt; III &gt; I &gt; IV"),
  ["C"],
  p("Rate of alkaline Hydrolysis of ester occur through nucleophillic substitution by addition elimination in which attack of nucleophile is RDS",
    r"Rate of \(\mathrm{S_NAE}\) \(\propto\) the charge on acyl carbon",
    "so rate of alkaline hydrolysis is",
    img(27, 28, (185, 757, 745, 1000),
        "Order of ease of hydrolysis: 4-nitro ester (III, -I) greater than 4-chloro ester (II) greater than ethyl benzoate (I) greater than 4-methoxy ester (IV)")),
  note="The solution's figure labels the four esters with different numerals from the question's figure (the nitro ester is III in the question and the chloro ester is II); the order III > II > I > IV is consistent with the question.")

q(28, "Solutions",
  p(r"Liquids A and B form an ideal solution in the entire composition range. At 350 K, the vapor pressures of pure A and pure B are \(7 \times 10^3\) Pa and \(12 \times 10^3\) Pa, respectively. The composition of the vapor in equilibrium with a solution containing 40 mole percent of A at this temperature is :"),
  opts(r"\(x_A = 0.76;\ x_B = 0.24\)", r"\(x_A = 0.28;\ x_B = 0.72\)", r"\(x_A = 0.4;\ x_B = 0.6\)", r"\(x_A = 0.37;\ x_B = 0.63\)"),
  ["B"],
  p(r"\(Y_A = \frac{P_A}{P_T} = \frac{P_A^O X_A}{P_A^O X_A + P_B^O X_B}\)",
    r"\(= \frac{7 \times 10^3 \times 0.4}{7 \times 10^3 \times 0.4 + 12 \times 10^3 \times 0.6}\)",
    r"\(= 0.28\)",
    r"\(\therefore\ y_B = 1 - 0.28 = 0.72\)"))

at(29)

q(29, COORD,
  p(r"The total number of isomers for a square planar complex \(\mathrm{[M(F)(Cl)(SCN)(NO_2)]}\) is :"),
  opts("16", "8", "12", "4"),
  ["C"],
  p(img(29, 29, (180, 200, 780, 920),
        "Square planar complex drawn with Cl, NH3, NO2 and SCN around M gives three geometrical isomers (A), (B), (C) by changing the positions of the ligands; for each of (A), (B), (C) three further linkage isomers (using NCS for SCN and ONO for NO2) are shown, so each geometrical isomer gives four forms in all"),
    "for above complex three G.I. are possible",
    "Similarly for (C) also three linkage isomers are present"),
  note="The solution's figure draws the fourth ligand as NH3 instead of F (a misprint in the source); the count of 3 geometrical isomers times 4 linkage forms = 12 is unaffected.")

q(30, "Electrochemistry",
  p("Consider the following reduction processes :",
    r"\(\mathrm{Zn^{2+} + 2e^- \rightarrow Zn(s)}\); \(E^\circ = -0.76\) V",
    r"\(\mathrm{Ca^{2+} + 2e^- \rightarrow Ca(s)}\); \(E^\circ = -2.87\) V",
    r"\(\mathrm{Mg^{2+} + 2e^- \rightarrow Mg(s)}\); \(E^\circ = -2.36\) V",
    r"\(\mathrm{Ni^{2+} + 2e^- \rightarrow Ni(s)}\); \(E^\circ = -0.25\) V",
    "The reducing power of the metals increases in the order :"),
  opts(r"Ca \(\lt\) Mg \(\lt\) Zn \(\lt\) Ni", r"Ni \(\lt\) Zn \(\lt\) Mg \(\lt\) Ca",
       r"Zn \(\lt\) Mg \(\lt\) Ni \(\lt\) Ca", r"Ca \(\lt\) Zn \(\lt\) Mg \(\lt\) Ni"),
  ["B"],
  p("Higher is the oxidation potential better is the tendency to get oxidised and better is the reducing power",
    r"\(\therefore\) Ni \(\lt\) Zn \(\lt\) Mg \(\lt\) Ca is the correct reducing power of the metals"))

paper.save()
