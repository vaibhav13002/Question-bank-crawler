"""12 Apr 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
HC = "Hydrocarbons"
HAL = "Haloalkanes and Haloarenes"
SURF = "Surface Chemistry"
ATOM = "Structure of Atom"
EQ = "Equilibrium"
ALC = "Alcohols, Phenols and Ethers"
PB = "The p-Block Elements"
BASIC = "Some Basic Concepts of Chemistry"
COORD = "Coordination Compounds"
ENV = "Environmental Chemistry"
DF = "The d- and f-Block Elements"
THERMO = "Thermodynamics"
SBLOCK = "The s-Block Elements"
METAL = "General Principles and Processes of Isolation of Elements"
BIO = "Biomolecules"
KIN = "Chemical Kinetics"
POLY = "Polymers"
SOLN = "Solutions"
SOLID = "The Solid State"
PERIOD = "Classification of Elements and Periodicity in Properties"
HYD = "Hydrogen"
AMINE = "Amines"

at(19)

q(1, SURF,
  p("Among the following, the INCORRECT statement about colloids is :"),
  opts("The range of diameters of colloidal particles is between 1 to 1000 nm",
       "they are larger than small molecules and have high molar mass",
       "They can scatter light",
       "The osmotic pressure of a colloidal solution is of higher order than the true solution at the same concentration."),
  ["D"],
  p("Osmotic pressure of colloidal solution is lower than true solution of same concentration."))

q(2, HC,
  p(r"In the following skew conformation of ethane, H\(\prime\)&ndash;C&ndash;C&ndash;H\(\prime\prime\) dihedral angle is :",
    img(2, 19, (490, 695, 745, 885),
        "Newman projection of ethane. Front carbon at the centre with bonds to H (upper left), H' (upper right) and H (straight down); back carbon on the circle with H and H (upper left), H (right, 29 degrees from H' as marked by an arc) and H'' (lower left)")),
  opts(r"\(120^\circ\)", r"\(58^\circ\)", r"\(151^\circ\)", r"\(149^\circ\)"),
  ["D"],
  p(r"The back-carbon H next to H\(\prime\) is \(29^\circ\) from it, and H\(\prime\prime\) is a further \(120^\circ\) round from that H.",
    r"H\(\prime\)&ndash;C&ndash;C&ndash;H\(\prime\prime\) = \(29^\circ + 120^\circ = 149^\circ\)"),
  key="Verified on review (Career Point key: option 4)",
  note="The printed solution said 120 degrees, contradicting its key. In the figure the back-carbon H next to H' is 29 degrees from it and H'' is 120 degrees further round, so the dihedral angle is 29 + 120 = 149 degrees, option 4; the solution was corrected.")

q(3, HAL,
  p("An 'Assertion' and a 'Reason' are given below. Choose the correct answer from the following options :",
    r"<b>Assertion (A) :</b> Vinyl halides do not undergo nucleophilic substitution easily.",
    r"<b>Reason (R) :</b> Even though the intermediate carbocation is stabilized by loosely held p-electrons, the cleavage is difficult because of strong bonding."),
  opts(r"Both (A) and (R) are correct statements but (R) is not the correct explanation of (A)",
       r"Both (A) and (R) are correct statements and (R) is the correct explanation of (A)",
       r"(A) is correct statement but (R) is a wrong statement",
       r"Both (A) and (R) are wrong statements."),
  ["C"],
  p(r"\(\mathrm{CH_2{=}CH{-}\ddot{C}l \leftrightarrow \overset{\ominus}{C}H_2{-}CH{=}\overset{\oplus}{C}l}\)",
    "C&ndash;Cl bond is stronger due to resonance."))

at(20)

q(4, GOC,
  p("The IUPAC name for the following compound is :",
    img(4, 20, (440, 130, 785, 325),
        "Skeletal structure: a propyl chain (H3C at the left end) attached to a carbon that carries, on one side, a CH(CH3) group bonded to a terminal alkyne (C triple bond CH), and on the other side a CH(CH3) group bonded to a vinyl group (CH=CH2)")),
  opts("3, 5-dimethyl-4-propylhept-1-en-6-yne",
       "3-methyl-4-(3-methylprop-1-enyl)-1-heptyne",
       "3-methyl-4-(1-methylprop-2-enyl)-1-heptene",
       "3,5-dimethyl-4-propylhept-6-en-1-yne"),
  ["A"],
  p(img(4, 20, (270, 465, 555, 632),
        "The same skeleton with the main chain numbered: C1 and C2 are the vinyl carbons, C3 carries a methyl, C4 carries the propyl chain, C5 carries a methyl, and C6 and C7 are the alkyne carbons"),
    "IUPAC : &minus; 3,5-dimethyl-4-propylhept-1-en-6-yne"))

q(5, ATOM,
  p("Among the following, the energy of 2s orbital is lowest in :"),
  opts("Li", "H", "Na", "K"),
  ["D"],
  p(r"\(E_H = \dfrac{-13.6Z^2}{n^2}\)", r"As \(Z\uparrow\ E_H\downarrow\)"))

q(6, EQ,
  p("The decreasing order of electrical conductivity of the following aqueous solutions is :",
    "0.1 M Formic acid (A),", "0.1 M Acetic acid (B),", "0.1 M Benzoic acid (C)"),
  opts(r"\(\mathrm{A > B > C}\)", r"\(\mathrm{A > C > B}\)", r"\(\mathrm{C > B > A}\)", r"\(\mathrm{C > A > B}\)"),
  ["B"],
  p(r"Order of acidity : \(\mathrm{A > C > B}\)", r"Order of electrical conductivity : \(\mathrm{A > C > B}\)"))

q(7, ALC,
  p(r"What will be the major product when m-cresol is reacted with propargyl bromide (\(\mathrm{HC{\equiv}C{-}CH_2Br}\)) in presence of \(\mathrm{K_2CO_3}\) in acetone ?"),
  opts(img(7, 20, (180, 1140, 425, 1265),
           "Benzene ring with OH and a CH2-C triple bond CH group on adjacent carbons, and CH3 on the carbon para to the propargyl group (propargyl para to CH3, ortho to OH)"),
       img(7, 20, (440, 1140, 640, 1265),
           "Benzene ring with OH on one carbon, CH2-C triple bond CH on the next carbon, and CH3 on the following carbon, so the propargyl group is between OH and CH3"),
       img(7, 20, (695, 1140, 855, 1265),
           "Benzene ring with OH at the top, CH3 at lower left, and a C triple bond CH chain through a CH2 at the lower right, on the ring carbon next to CH3"),
       img(7, 20, (930, 1140, 1100, 1265),
           "Benzene ring with an O-CH2-C triple bond CH (propargyl ether) group at the top right and CH3 at the bottom, meta to the ether")),
  ["D"],
  p(img(7, 20, (180, 1295, 810, 1415),
        "m-cresol with K2CO3 gives the phenoxide ion; the phenoxide oxygen attacks BrCH2-C triple bond CH (curved arrow, Br leaves as bromide) to give the m-methylphenyl propargyl ether, ring-O-CH2-C triple bond CH")))

at(21)

q(8, PB,
  p("The C&ndash;C bond length is maximum in :"),
  opts(r"\(\mathrm{C_{60}}\)", "diamond", "graphite", r"\(\mathrm{C_{70}}\)"),
  ["B"],
  p(r"C&ndash;C in \(\mathrm{C_{60}}\) = 1.4 &Aring;",
    r"C&ndash;C in \(\mathrm{C_{70}}\) = 1.37 to 1.46 &Aring;",
    r"Diamond = \(\ell\) &gt; 1.54 &Aring;",
    r"Graphite = 1.54 &Aring;"),
  note="The printed values for diamond and graphite are as in the source; the answer (diamond, 1.54 Angstrom, graphite 1.42 Angstrom) is unaffected.")

q(9, BASIC,
  p(r"25 g of an unknown hydrocarbon upon burning produces 88 g of \(\mathrm{CO_2}\) and 9 g of \(\mathrm{H_2O}\). This unknown hydrocarbon contains :"),
  opts("18 g of carbon and 7 g of hydrogen", "20 g of carbon and 5 g of hydrogen",
       "22 g of carbon and 3 g of hydrogen", "24 g of carbon and 1 g of hydrogen"),
  ["D"],
  p(r"Let hydrocarbon is \(\mathrm{C_xH_y}\)",
    r"\(\mathrm{C_xH_y + O_2 \longrightarrow xCO_2 + \dfrac{y}{2}H_2O}\)",
    r"wt of carbon = \(\dfrac{88}{44} \times 12 = 24\) g",
    r"wt of hydrogen = \(\dfrac{9}{18} \times 1\) g"))

q(10, COORD,
  p(r"The coordination numbers of Co and Al in \(\mathrm{[Co(Cl)(en)_2]Cl}\) and \(\mathrm{K_3[Al(C_2O_4)_3]}\), respectively, are :",
    "(en = ethane-1, 2-diamine)"),
  opts("3 and 3", "6 and 6", "5 and 3", "5 and 6"),
  ["D"],
  p(r"\(\mathrm{[CoCl(en)_2]Cl}\)",
    r"en \(\rightarrow\) bidentate; Cl &ndash; monodentate. So C.N. of Co is 5.",
    r"\(\mathrm{K_3[Al(C_2O_4)_3]}\)",
    r"\(\mathrm{C_2O_4^{2-}}\) \(\rightarrow\) is bidentate so C.N. of Al is 6"))

q(11, ENV,
  p("The primary pollutant that leads to photochemical smog is :"),
  opts("acrolein", "ozone", "sulphur dioxide", "nitrogen oxides"),
  ["D"],
  p("Photochemical smog contains oxides of nitrogen"))

q(12, DF,
  p(r"Thermal decomposition of a Mn compound (X) at 513 K results in compound Y, \(\mathrm{MnO_2}\) and gaseous product. \(\mathrm{MnO_2}\) reacts with NaCl and concentrated \(\mathrm{H_2SO_4}\) to give a pungent gas Z. X, Y and Z, respectively, are :"),
  opts(r"\(\mathrm{KMnO_4}\), \(\mathrm{K_2MnO_4}\) and \(\mathrm{Cl_2}\)",
       r"\(\mathrm{K_2MnO_4}\), \(\mathrm{KMnO_4}\) and \(\mathrm{SO_2}\)",
       r"\(\mathrm{K_3MnO_4}\), \(\mathrm{K_2MnO_4}\) and \(\mathrm{Cl_2}\)",
       r"\(\mathrm{K_2MnO_4}\), \(\mathrm{KMnO_4}\) and \(\mathrm{Cl_2}\)"),
  ["A"],
  p(r"\(\mathrm{\underset{(X)}{KMnO_4} \xrightarrow{\Delta} \underset{(Y)}{K_2MnO_4} + MnO_2 + O_2}\)",
    r"\(\mathrm{MnO_2 + NaCl + H_2SO_4 \longrightarrow MnSO_4 + \underset{(Z)}{Cl_2} + Na_2SO_4 + H_2O}\)",
    r"X = \(\mathrm{KMnO_4}\), Y = \(\mathrm{K_2MnO_4}\), Z = \(\mathrm{Cl_2}\)"))

at(22)

q(13, THERMO,
  p("The INCORRECT match in the following is :"),
  opts(r"\(\Delta G^0 = 0,\ K = 1\)", r"\(\Delta G^0 < 0,\ K < 1\)", r"\(\Delta G^0 > 0,\ K < 1\)", r"\(\Delta G^0 < 0,\ K > 1\)"),
  ["B"],
  p(r"\(\Delta G = \Delta G^\circ + RT\ln\theta_1\)",
    r"at equil. \(\Delta G = 0\)",
    r"\(\Delta G^\circ = -2.303\,RT\log K\)",
    r"if \(\Delta G^\circ < 0\)",
    r"\(\Rightarrow -2.303RT\log K < 0\)",
    r"\(\Rightarrow \log K > 0\)",
    r"\(\Rightarrow K > 1\)"))

q(14, SBLOCK,
  p("The INCORRECT statement is :"),
  opts("Lithium is least reactive with water among the alkali metals",
       r"LiCl crystallises from aqueous solution as \(\mathrm{LiCl{\cdot}2H_2O}\)",
       "Lithium is the strongest reducing agent among the alkali metals",
       r"\(\mathrm{LiNO_3}\) decomposes on heating to give \(\mathrm{LiNO_2}\) and \(\mathrm{O_2}\)"),
  ["D"],
  p(r"\(\mathrm{LiNO_3 \xrightarrow{\Delta} Li_2O + NO_2 + O_2}\)", "(which is incorrect)"))

q(15, DF,
  p("The pair that has similar atomic radii is :"),
  opts("Mo and W", "Mn and Re", "Ti and Hf", "Sc and Ni"),
  ["A"],
  p("Size of 3d &lt; 4d = 5d (due to lanthanoid contraction)", r"So, size Mo \(\simeq\) W"))

q(16, METAL,
  p("The correct statement is :"),
  opts("leaching of bauxite using concentrated NaOH solution gives sodium aluminate and sodium silicate",
       "the Hall-Heroult process is used for the production of aluminium and iron",
       "pig iron is obtained from cast iron",
       r"the blistered appearance of copper during the metallurgical process is due to the evolution of \(\mathrm{CO_2}\)"),
  ["A"],
  p(r"\(\mathrm{Al_2O_3 + 2NaOH + 3H_2O \xrightarrow[35-36\,bar]{473-523\,K} Na[Al(OH)_4]}\)",
    r"\(\mathrm{NaOH + SiO_2 \longrightarrow Na_2SiO_3 + H_2O}\)"))

q(17, BIO,
  p("Which of the given statements is INCORRECT about glycogen ?"),
  opts("It is a straight chain polymer similar to amylose",
       "It is present in animal cells",
       "It is present in some yeast and fungi",
       r"Only \(\alpha\)-linkages are present in the molecule"),
  ["A"],
  p(r"Amylose is a straight chain polymer of \(\beta\)-D-(+) glucose."))

q(18, KIN,
  p(r"\(\mathrm{NO_2}\) required for a reaction is produced by the decomposition of \(\mathrm{N_2O_5}\) in \(\mathrm{CCl_4}\) as per the equation,",
    r"\(\mathrm{2N_2O_5(g) \rightarrow 4NO_2(g) + O_2(g)}\).",
    r"The initial concentration of \(\mathrm{N_2O_5}\) is 3.00 mol \(\mathrm{L^{-1}}\) and it is 2.75 mol \(\mathrm{L^{-1}}\) after 30 minutes. The rate of formation of \(\mathrm{NO_2}\) is :"),
  opts(r"\(2.083 \times 10^{-3}\) mol \(\mathrm{L^{-1}\,min^{-1}}\)", r"\(8.333 \times 10^{-3}\) mol \(\mathrm{L^{-1}\,min^{-1}}\)",
       r"\(4.167 \times 10^{-3}\) mol \(\mathrm{L^{-1}\,min^{-1}}\)", r"\(1.667 \times 10^{-2}\) mol \(\mathrm{L^{-1}\,min^{-1}}\)"),
  ["D"],
  p(r"\(\dfrac{1}{2}\dfrac{d[\mathrm{N_2O_5}]}{dt} = -\dfrac{1}{4}\dfrac{d[\mathrm{NO_2}]}{dt}\)",
    r"\(\Rightarrow \dfrac{d[\mathrm{NO_2}]}{dt} = -2\dfrac{d[\mathrm{N_2O_5}]}{dt}\)",
    r"\(\Rightarrow \dfrac{d[\mathrm{NO_2}]}{dt} = 2\dfrac{(3-2.75)}{30}\)",
    r"\(\dfrac{d[\mathrm{NO_2}]}{dt} = \dfrac{2\times 0.25}{30} = 1.667 \times 10^{-2}\) mol \(\mathrm{L^{-1}\,min^{-1}}\)"))

at(23)

q(19, POLY,
  p("The correct name of the following polymer is :",
    img(19, 23, (540, 430, 700, 530),
        "Repeating unit in brackets with subscript n: a zigzag chain of a CH2 and a carbon carrying two CH3 groups (a quaternary carbon with two methyls), the open bonds at each end of the bracket")),
  opts("Polytert-butylene", "Polyisobutane", "Polyisobutylene", "Polyisoprene"),
  ["C"],
  None)

q(20, HC,
  p(r"Heating of 2-chloro-1-phenylbutane with EtOK/EtOH gives X as the major product. Reaction of X with \(\mathrm{Hg(OAc)_2/H_2O}\) followed by \(\mathrm{NaBH_4}\) gives Y as the major product. Y is :"),
  opts(img(20, 23, (180, 678, 440, 755),
           "Ph attached to a CH(OH) carbon, followed by a CH2CH2CH3 chain: 1-phenylbutan-1-ol"),
       img(20, 23, (690, 700, 940, 745),
           "Ph attached to an unbranched four-carbon zigzag chain with no substituent: butylbenzene"),
       img(20, 23, (180, 775, 440, 850),
           "Ph-CH2-CH(OH)-CH2-CH3 zigzag with OH on the third carbon from phenyl: 1-phenylbutan-2-ol"),
       img(20, 23, (690, 750, 940, 830),
           "Ph-CH2-CH2-CH(OH)-CH3 zigzag: 4-phenylbutan-2-ol")),
  ["A"],
  p(img(20, 23, (140, 910, 1110, 995),
        "Ph-CHCl-CH2-CH2-CH3 (Cl on the carbon attached to Ph, as drawn) with EtOK/EtOH gives X, Ph-CH=CH-CH2-CH3; X with (1) Hg(OAc)2/H2O then (2) NaBH4 gives Y, Ph-CH(OH)-CH2-CH2-CH3"),
    r"(The named chloride is \(\mathrm{PhCH_2CHClCH_2CH_3}\); the drawing puts Cl on the benzylic carbon. Either way EtOK/EtOH gives the conjugated alkene \(\mathrm{PhCH{=}CHCH_2CH_3}\), and oxymercuration&ndash;demercuration puts OH on the benzylic carbon.)"),
  key="Verified on review (Career Point key: option 1)",
  note="The printed solution draws the chloride with Cl on the benzylic carbon instead of PhCH2CHClCH2CH3 as named; both eliminate to the conjugated alkene PhCH=CHCH2CH3, and Markovnikov hydration (OH on the benzylic carbon) gives 1-phenylbutan-1-ol, option 1. A line noting this was added to the solution.")

q(21, SOLN,
  p(r"A solution is prepared by dissolving 0.6 g of urea (molar mass = 60 g \(\mathrm{mol^{-1}}\)) and 1.8 g of glucose (molar mass = 180 g \(\mathrm{mol^{-1}}\)) in 100 mL of water at 27&deg;C. The osmotic pressure of the solution is :",
    r"(R = 0.08206 L atm \(\mathrm{K^{-1}\,mol^{-1}}\))"),
  opts("8.2 atm", "2.46 atm", "4.92 atm", "1.64 atm"),
  ["C"],
  p(r"\(\Pi = i_1C_1RT + i_2C_2RT\)",
    r"\(= (i_1C_1 + i_2C_2)RT\)",
    r"\(= \left[\left(\dfrac{0.6\times1000}{60\times1000}\right) + \left(\dfrac{1.8\times1000}{180\times1000}\right)\right]RT\)",
    r"\(= (0.1 + 0.1)RT\)",
    r"\(= 0.2\,RT\)",
    r"\(= 0.2 \times 0.082 \times 300\)"))

at(24)

q(22, SOLID,
  p("The ratio of number of atoms present in a simple cubic, body centered cubic and face centered cubic structure are, respectively :"),
  opts(r"8 : 1 : 6", r"4 : 2 : 1", r"1 : 2 : 4", r"4 : 2 : 3"),
  ["C"],
  p(r"\(Z_{SC} : Z_{BCC} : Z_{FCC}\)", r"1 : 2 : 4"))

q(23, HC,
  p("Consider the following reactions :",
    img(23, 24, (180, 295, 620, 435),
        "Reaction scheme: A reacts with Ag2O on heating to give a precipitate; A with Hg2+/H+ gives B; B with NaBH4 gives C; C with ZnCl2/conc. HCl gives turbidity within 5 minutes"),
    "'A' is :"),
  opts(r"\(\mathrm{CH_3{-}C{\equiv}CH}\)", r"\(\mathrm{CH_2{=}CH_2}\)", r"\(\mathrm{CH_3{-}C{\equiv}C{-}CH_3}\)", r"\(\mathrm{CH{\equiv}CH}\)"),
  ["A"],
  p(img(23, 24, (180, 526, 620, 890),
        "Propyne CH3-C triple bond CH: with Ag2O gives the silver salt CH3-C triple bond C-Ag as a precipitate; with Hg2+/H+ gives acetone CH3-CO-CH3; NaBH4 gives propan-2-ol CH3-CH(OH)-CH3; ZnCl2/HCl gives turbidity in 5 minutes")))

q(24, PERIOD,
  p("In comparison to boron, beryllium has :"),
  opts("lesser nuclear charge and greater first ionisation enthalpy",
       "greater nuclear charge and greater first ionisation enthalpy",
       "greater nuclear charge and lesser first ionisation enthalpy",
       "lesser nuclear charge and lesser first ionisation enthalpy"),
  ["A"],
  None)

q(25, COORD,
  p("The compound used in the treatment of lead poisoning is :"),
  opts("desferrioxime B", "Cis-platin", "D-penicillamine", "EDTA"),
  ["D"],
  None)

q(26, HYD,
  p("The temporary hardness of a water sample is due to compound X. Boiling this sample converts X to compound Y. X and Y, respectively, are :"),
  opts(r"\(\mathrm{Mg(HCO_3)_2}\) and \(\mathrm{MgCO_3}\)", r"\(\mathrm{Ca(HCO_3)_2}\) and \(\mathrm{CaO}\)",
       r"\(\mathrm{Ca(HCO_3)_2}\) and \(\mathrm{Ca(OH)_2}\)", r"\(\mathrm{Mg(HCO_3)_2}\) and \(\mathrm{Mg(OH)_2}\)"),
  ["D"],
  p(r"\(\mathrm{Mg(HCO_3)_2 \xrightarrow{\Delta} Mg(OH)_2 + CO_2 + H_2O}\)"),
  note="Option 2 is printed as Ca(HO3)2 in the source and corrected here to Ca(HCO3)2.")

at(25)

q(27, EQ,
  p(r"The molar solubility of \(\mathrm{Cd(OH)_2}\) is \(1.84 \times 10^{-5}\) M in water. The expected solubility of \(\mathrm{Cd(OH)_2}\) in a buffer solution of pH = 12 is :"),
  opts(r"\(2.49 \times 10^{-10}\) M", r"\(1.84 \times 10^{-9}\) M", r"\(6.23 \times 10^{-11}\) M", r"\(\dfrac{2.49}{1.84} \times 10^{-9}\) M"),
  ["A"],
  p(r"\([\mathrm{OH^-}] = 10^{-2}\) for Buffer solution",
    r"\(K_{SP} = [\mathrm{Cd^{+2}}][\mathrm{OH^-}]^2\)",
    r"\([\mathrm{Cd^{+2}}] = \dfrac{K_{SP}}{[\mathrm{OH^-}]^2}\) = solubility in buffer solution &hellip; (1)",
    r"while \(K_{SP} = 4S^3\) for \(\mathrm{Cd(OH)_2}\)",
    r"\(\Rightarrow K_{SP} = 4 \times (1.84\times10^{-5})^3\) &hellip; (2)",
    "So solubility in Buffer solution is",
    r"\([\mathrm{Cd^{+2}}] = \dfrac{K_{SP}}{[\mathrm{OH^-}]^2} = \dfrac{4\times(1.84\times10^{-5})^3}{(10^{-2})^2} = 24.9\times10^{-11}\)",
    r"\([\mathrm{Cd^{+2}}] = 24.9\times10^{-11}\)",
    r"Solubility = \(2.49\times10^{-10}\)"))

q(28, EQ,
  p(r"In which one of the following equilibria, \(K_p \neq K_C\) ?"),
  opts(r"\(\mathrm{2NO(g) \rightleftharpoons N_2(g) + O_2(g)}\)", r"\(\mathrm{2C(s) + O_2(g) \rightleftharpoons 2CO(g)}\)",
       r"\(\mathrm{2HI(g) \rightleftharpoons H_2(g) + I_2(g)}\)", r"\(\mathrm{NO_2(g) + SO_2(g) \rightleftharpoons NO(g) + SO_3(g)}\)"),
  ["B"],
  p(r"\(K_p = K_C(RT)^{\Delta n_g}\)",
    r"\(\Delta n_g = 0\) so \(K_p = K_C\)",
    r"\(\Delta n_g \neq 0\)  \(K_p \neq K_C\)"))

q(29, HAL,
  p(r"Which one of the following is likely to give a precipitate with \(\mathrm{AgNO_3}\) solution ?"),
  opts(r"\(\mathrm{CHCl_3}\)", r"\(\mathrm{(CH_3)_3CCl}\)", r"\(\mathrm{CCl_4}\)", r"\(\mathrm{CH_2{=}CH{-}Cl}\)"),
  ["B"],
  p(r"\(\mathrm{(CH_3)_3C{-}Cl \xrightarrow{AgNO_3} (CH_3)_3C^{\oplus}}\)", "stabilises due to hyper conjugation"))

q(30, AMINE,
  p("Benzene diazonium chloride on reaction with aniline in the presence of dilute hydrochloric acid gives :"),
  opts(img(30, 25, (180, 1050, 430, 1120), "Biphenyl with an NH2 group at the para position of one ring (4-aminobiphenyl)"),
       img(30, 25, (695, 1058, 995, 1120), "Two benzene rings joined by the chain N=N-NH (a diazoamino compound, triazene)"),
       img(30, 25, (180, 1120, 440, 1210), "Two benzene rings joined by an N=N group, with NH2 on the ortho position of the second ring (2-aminoazobenzene)"),
       img(30, 25, (695, 1120, 1000, 1190), "Two benzene rings joined by an N=N group, with NH2 at the para position of the second ring (4-aminoazobenzene)")),
  ["D"],
  p(img(30, 25, (180, 1250, 650, 1362),
        "Benzene diazonium chloride (ring with N2+ Cl-) reacts with aniline in dil. HCl to give the azo compound: two benzene rings joined by N=N, with NH2 para on the second ring")))

paper.save()
