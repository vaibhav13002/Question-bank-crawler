"""15 Apr 2018 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-15-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(6)

q(31, "Biomolecules",
  p("Which of the following will not exist in zwitter ionic at pH = 7 ?"),
  opts(img(31, 6, (185, 655, 420, 765), "Cyclohexane ring with NH2 and COOH on adjacent carbons"),
       img(31, 6, (185, 765, 440, 880), "An amide: CH3-C(=O)-NH-CH(CH3)-CO2H, with the NH shown with its H"),
       img(31, 6, (185, 880, 380, 990), "Benzene ring with NH2 and SO3H on adjacent carbons"),
       img(31, 6, (185, 985, 380, 1095), "Cyclohexane ring with NH2 and SO3H on adjacent carbons")),
  ["B"],
  p("The N atom of amide is not basic."))

q(32, "Some Basic Concepts of Chemistry",
  p(r"A sample of \(\mathrm{NaClO_3}\) is converted by heat to NaCl with a loss of 0.16 g of oxygen. The residue is dissolved in water and precipitated as AgCl. The mass of AgCl (in g) obtained will be :",
    r"(Given: Molar mass of AgCl = 143.5 g mol\(^{-1}\))"),
  opts("0.35", "0.54", "0.41", "0.48"),
  ["D"],
  p(r"No. of moles of oxygen in 0.16 g of oxygen molecule \(= \dfrac{0.16\ \text{g}}{32\ \text{g/mol}} = 0.005\) mole",
    r"\(2\mathrm{NaClO_3} \xrightarrow{\Delta} 2\mathrm{NaCl} + 3\mathrm{O_2}\)",
    r"According to the reaction, 3 moles of \(\mathrm{O_2}\) = 2 moles of NaCl = 2 moles of AgCl",
    r"Molar mass of AgCl = 143.5 g/mol",
    r"0.005 moles of \(\mathrm{O_2}\) will precipitate \(= 0.005 \times \dfrac{2}{3}\) moles AgCl \(= 0.0033\) moles of AgCl",
    r"\(\therefore\) Mass of AgCl (in g) obtained will be \(= 143.5\ \text{g/mol} \times 0.0033\) moles \(= 0.48\) g."))

q(33, "Thermodynamics",
  p(r"For which of the following reactions, \(\Delta H\) is equal to \(\Delta U\)?"),
  opts(r"\(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)",
       r"\(\mathrm{2HI(g) \rightarrow H_2(g) + I_2(g)}\)",
       r"\(\mathrm{2SO_2(g) + O_2(g) \rightarrow 2SO_3(g)}\)",
       r"\(\mathrm{2NO_2(g) \rightarrow N_2O_4(g)}\)"),
  ["B"],
  p(r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(\mathrm{2HI(g) \rightarrow H_2(g) + I_2(g)}\); \(\Delta n_g = (1+1) - 2 = 0\)",
    r"\(\therefore \Delta H = \Delta U + 0\)"))

q(34, "Chemical Kinetics",
  p(r"\(\mathrm{N_2O_5}\) decomposes to \(\mathrm{NO_2}\) and \(\mathrm{O_2}\) and follows first order kinetics. After 50 minutes, the pressure inside the vessel increases from 50 mm Hg to 87.5 mm Hg. The pressure of the gaseous mixture after 100 minutes at constant temperature will the ________."),
  opts("136.25 mm Hg", "106.25 mm Hg", "175.0 mm Hg", "116.25 mm Hg"),
  ["B"],
  p(r"\(\mathrm{N_2O_5 \rightarrow 2NO_2 + \tfrac{1}{2}O_2}\)",
    r"At t = 0: 50, 0, 0",
    r"At t = 50 min: \(50 - p_1\), \(2p_1\), \(\dfrac{p_1}{2}\)",
    r"Total pressure at 50 minutes \(= 50 - p_1 + 2p_1 + \dfrac{p_1}{2} = 87.5\)",
    r"\(50 + \dfrac{3p_1}{2} = 87.5\), so \(\dfrac{3p_1}{2} = 37.5\), \(\therefore p_1 = \dfrac{37.5 \times 2}{3} = 25\)",
    r"At t = 100 min: \(50 - p_2\), \(2p_2\), \(\dfrac{p_2}{2}\)",
    r"50 minutes is half life period. For 100 minutes i.e. for 2 half lives \(50 - p_2 = 12.5\)",
    r"\(\therefore p_2 = 37.5\) mm of Hg",
    r"Total pressure at 100 minutes \(= 50 - p_2 + 2p_2 + \dfrac{p_2}{2} = 50 + \dfrac{3p_2}{2} = 50 + \dfrac{3}{2} \times 37.5 = 50 + 56.25 = 106.25\) mm of Hg"))

q(35, "Chemical Bonding and Molecular Structure",
  p(r"In the molecular orbital diagram for the molecular ion, \(\mathrm{N_2^+}\), the number of electrons in the \(\sigma_{2p}\) molecular orbital is :"),
  opts("0", "2", "3", "1"),
  ["D"],
  p(r"Total electrons in \(\mathrm{N_2^+} = (7 \times 2) - 1 = 13\)",
    r"\(\mathrm{N_2^+} \rightarrow \sigma_{1s}^2, \sigma_{1s}^{*2}, \sigma_{2s}^2, \sigma_{2s}^{*2}, [\pi_{2p_x}^2 = \pi_{2p_y}^2]\sigma_{2p_z}^1\)",
    r"Number of electron in \(\sigma_{2p_z}\) is 1"))

q(36, "Haloalkanes and Haloarenes",
  p("Which of the following will most readily give the dehydrohalogenation product?"),
  opts(img(36, 6, (700, 985, 950, 1045), "A bromo-diene: CH2=CH-C(Br)=CH-Ph, the Br on the middle carbon between a vinyl group and a styryl group"),
       img(36, 6, (700, 1050, 950, 1118), "A bromo-diene: CH2=CH-C(Br)=CH-CH3"),
       img(36, 6, (700, 1120, 950, 1222), "Bromocyclohexene with Br on the sp2 carbon of the ring double bond"),
       img(36, 6, (700, 1224, 950, 1315), "Bromobenzene")),
  ["A"],
  p(r"Here dehydrohalogenation goes by E1cB and most stable carbanion formation is favoured in (a)."))

q(37, "Chemical Bonding and Molecular Structure",
  p("Identify the pair in which the geometry of the species is T-shape and square pyramidal, respectively"),
  opts(r"\(\mathrm{ICl_2^-}\) and \(\mathrm{ICl_5}\)",
       r"\(\mathrm{IO_3^-}\) and \(\mathrm{IO_2F_2^-}\)",
       r"\(\mathrm{ClF_3}\) and \(\mathrm{IO_4^-}\)",
       r"\(\mathrm{XeOF_2}\) and \(\mathrm{XeOF_4}\)"),
  ["D"],
  p(img(37, 19, (115, 320, 590, 530),
        "Structures: XeOF2 is T-shaped, with Xe bonded to two F atoms (up and down), double bonded to O, and two lone pairs; XeOF4 is square pyramidal, with O at the apex double bonded to Xe, four F atoms at the base, and one lone pair")))

at(7)

q(38, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product of the following reaction is",
    img(38, 7, (180, 400, 530, 520),
        "3-Methoxyphenol (benzene ring with MeO and OH meta to each other) treated with (i) ClCH2CH2C(=O)Cl, (ii) AlCl3 (anhyd.)")),
  opts(img(38, 7, (185, 545, 430, 690), "A dihydrocoumarin (lactone) with OMe on the benzene carbon next to the ring fusion carbon, on the side of the CH2 chain"),
       img(38, 7, (185, 690, 470, 830), "A chroman-4-one (ketone on the ring carbon next to the benzene ring) with MeO on the benzene ring"),
       img(38, 7, (185, 830, 470, 935), "A dihydrocoumarin (lactone, C=O next to the ring O) with MeO on the benzene ring para to the CH2 side"),
       img(38, 7, (185, 930, 420, 1075), "A chroman-4-one (ketone) with OMe on the benzene carbon next to the ring fusion carbon")),
  ["C"],
  p(r"The major product of the reaction is given by the option (c). Since acid chloride is more reactive than alkyl halide, \(-\)COCl group will react first. In the second step, Friedel Craft's alkylation occurs in a position that is ortho to alkoxy group and para to methoxy group. Both methoxy and alkoxy groups are ortho para directing groups.",
    img(38, 19, (115, 785, 600, 1200),
        "Reaction scheme: 3-methoxyphenol reacts with ClCH2CH2COCl with loss of HCl to give the ester 3-methoxyphenyl 3-chloropropanoate; with anhydrous AlCl3 (Friedel Craft's alkylation) this gives the major product, 7-methoxy-3,4-dihydrocoumarin")))

q(39, "Chemical Bonding and Molecular Structure",
  p(r"\(\qquad\) (I) \(\quad\) (II)",
    r"\(\mathrm{H - N \text{ ---- } N \text{ ---- } N}\)",
    r"In hydrogen azide, the bond orders of bonds (I) and (II) are _______."),
  opts(r"I\(\lt\)2, II\(\gt\)2", r"I\(\gt\)2, II\(\gt\)2", r"I\(\gt\)2, II\(\lt\)2", r"I\(\lt\)2, II\(\lt\)2"),
  ["A"],
  p(r"As in the resonance structure of hydrogen azide, it can be seen that number of N-N bonds is \(\le 2\)",
    r"Resonance structures: \(\mathrm{H-N^{-}-N\equiv N^{+}}\) \(\leftrightarrow\) \(\mathrm{H-N=N^{+}=N^{-}}\) \(\leftrightarrow\) \(\mathrm{H-N-N=N^{-}}\), with bond (I) the first N-N bond and bond (II) the second.",
    r"Hence for bond (I), bond order will be \(\lt 2\) whereas for bond (II), number of bond \(\ge 2\). Thus its bond order will be \(\gt 2\)."))

q(40, "Classification of Elements and Periodicity in Properties",
  p(r"For \(\mathrm{Na^+}\), \(\mathrm{Mg^{2+}}\), \(\mathrm{F^-}\) and \(\mathrm{O^{2-}}\); the correct order of increasing Ionic radii is:"),
  opts(r"\(\mathrm{O^{2-} \lt F^- \lt Na^+ \lt Mg^{2+}}\)",
       r"\(\mathrm{Na^+ \lt Mg^{2+} \lt F^- \lt O^{2-}}\)",
       r"\(\mathrm{Mg^{2+} \lt Na^+ \lt F^- \lt O^{2-}}\)",
       r"\(\mathrm{Mg^{2+} \lt O^{2-} \lt Na^+ \lt F^-}\)"),
  ["C"],
  p(r"All species are isoelectronic (10e\(^-\)). In an isoelectronic series, when negative charge increases the radius of ion increases.",
    r"\(\therefore \mathrm{Mg^{2+} \lt Na^+ \lt F^- \lt O^{2-}}\)"))

q(41, "Hydrocarbons",
  p("The increasing order of nitration of the following compound is:",
    img(41, 7, (690, 325, 1060, 490),
        "Four monosubstituted benzenes: (a) aniline (NH2), (b) chlorobenzene (Cl), (c) anisole (OCH3), (d) toluene (CH3)")),
  opts(r"(a) \(\lt\) (b) \(\lt\) (d) \(\lt\) (c)", r"(a) \(\lt\) (b) \(\lt\) (c) \(\lt\) (d)",
       r"(b) \(\lt\) (a) \(\lt\) (c) \(\lt\) (d)", r"(b) \(\lt\) (a) \(\lt\) (d) \(\lt\) (c)"),
  ["A"],
  p(r"In the given substituted benzene rings, the substitutents methoxy (\(-\)OCH\(_3\)) and amino (\(-\)NH\(_2\)) are strongly activating groups while methyl (\(-\)CH\(_3\)) is weakly activating and chloro (\(-\)Cl) is a deactivating group towards electrophilic aromatic substitution reaction. Since among methyl and methoxy group, methoxy is more reactive than methyl group, (c) is more reactive than (d).",
    r"Although amino group is strongly activating group, it gets protonated in presence of acid to form anilinium ion (\(-\mathrm{\overset{+}{N}H_3}\)) which is strongly deactivating. Hence, (a) is less reactive than (c) and (d). Chloro group is also deactivating group but less deactivating than (\(-\mathrm{\overset{+}{N}H_3}\)). Thus order is (a) \(\lt\) (b) \(\lt\) (d) \(\lt\) (c).",
    r"Note: The activating groups increases the electron density on benzene ring and increases the rate of electrophilic aromatic substitution reaction. The deactivating groups decreases the electron density on benzene ring and decreases the rate of electrophilic aromatic substitution reaction."))

q(42, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct match between items of List-I and List-II is:",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>i.</td><td>Coloured impurity</td><td>(p)</td><td>Steam distillation</td></tr>"
    "<tr><td>ii.</td><td>Mixture of o-nitrophenol and p-nitophenol</td><td>(q)</td><td>Fractional distillation</td></tr>"
    "<tr><td>iii.</td><td>Crude naptha</td><td>(r)</td><td>Charcoal treatment</td></tr>"
    "<tr><td>iv.</td><td>Mixture of glycerol and sugars</td><td>(s)</td><td>Distillation under reduced pressure</td></tr></table>"),
  opts("(i)-(r), (ii)-(s), (iii)-(p), (iv)-(q)", "(i)-(p), (ii)-(s), (iii)-(r), (iv)-(q)",
       "(i)-(r), (ii)-(p), (iii)-(q), (iv)-(s)", "(i)-(r), (ii)-(p), (iii)-(s), (iv)-(q)"),
  ["C"],
  p("(a) Charcoal treatment removes coloured impurity through adsorption.",
    "(b) Steam distillation separates the mixture of o-nitrophenol and p-nitrophenol. The o-nitrophenol is steam volatile (due to intramolecular hydrogen bonding), and the para isomer is not volatile.",
    "(c) Fractional distillation separates crude naphtha. Naphtha is a flammable liquid hydrocarbon mixture.",
    "(d) Distillation under reduced pressure separates mixture of glycerol and sugars. Vacuum distillation lowers the boiling point and prevents decomposition."))

q(43, "Polymers",
  p("The copolymer formed by addition polymerization of styrene and acrylonitrile in the presence of peroxide is :"),
  opts(img(43, 7, (700, 1212, 945, 1327), "A polymer repeat unit in brackets with subscript n: a carbon bearing C6H5 and CH3, bonded to CH(CN), then CH2"),
       img(43, 7, (700, 1330, 1030, 1415), "A polymer repeat unit in brackets with subscript n: CH2-CH(C6H5)-CH2-CH(CN)"),
       img(43, 8, (185, 158, 515, 243), "A polymer repeat unit in brackets with subscript n: CH2-CH(C6H5)-CH(CN)-CH2"),
       img(43, 8, (185, 246, 515, 350), "A polymer repeat unit in brackets with subscript n: CH(C6H5)-CH2-CH2-CH(CN)")),
  ["B"],
  None)


at(8)

q(44, "The p-Block Elements",
  p("Which of the following is a lewis acid?"),
  opts(r"\(\mathrm{PH_3}\)", r"\(\mathrm{NF_3}\)", "NaH", r"\(\mathrm{B(CH_3)_3}\)"),
  ["D"],
  p(r"\(\mathrm{B(CH_3)_3}\) has only 6 electrons around boron, so it is electron deficient and accepts an electron pair."))

q(45, "Surface Chemistry",
  p("Which of the following statements about colloids is false?"),
  opts("When slilver nitrate solution is added to potassium iodide solution, a negatively charged colloidal solution is formed",
       "Freezing point of colloidal solution is lower than true solution at same concentration of a solute",
       "Colloidal particles can pass through ordinary filter paper",
       "When excess of electrolyte is added to colloidal solution, colloidal particle will be precipitated"),
  ["B"],
  p("(a) Colloidal particles are so small that they can pass through ordinary filter paper. Also, they cannot be seen with ordinary microscope.",
    "(b) Freezing point of colloidal solution is same as that of true solution at same concentration of solute. The depression in freezing point is a colloidal property and independent of size or shape of solute particles.",
    "(c) When silver nitrate solution is added to potassium iodide solution, a negatively charged colloidal solution is formed due to selective adsorption of I\\(^-\\) ion from the dispersion medium. However, if the order of addition is reversed, i.e, potassium iodide solution is added to silver nitrate solution, due to selective adsorption of Ag\\(^+\\) ion from the dispersion medium, a positively charged colloidal solution is obtained.",
    "(d) When excess of electrolyte is added to colloidal solution, colloidal particle will be precipitated. Although electrolytes in minute quantities are necessary for the stability of colloids, they cause coagulation of disperse phase if present in large quantities."))

q(46, "Biomolecules",
  p("Which of the following is the correct structure of adenosine?"),
  opts(img(46, 8, (185, 965, 420, 1130), "Adenosine: a purine with NH2 on the six-membered ring carbon, the five-membered ring N-9 attached to ribose"),
       img(46, 8, (185, 1130, 430, 1270), "A purine with NH2 on the carbon between the two ring nitrogens of the six-membered ring and ribose on a ring nitrogen"),
       img(46, 8, (185, 1270, 430, 1445), "A purine with NH2 on the six-membered ring and ribose on a six-membered ring nitrogen"),
       img(46, 8, (700, 160, 950, 295), "A purine with NH2 on the carbon between two ring nitrogens of the six-membered ring and ribose on the five-membered ring nitrogen")),
  ["A"],
  None)

q(47, "Coordination Compounds",
  p("The correct combination is:"),
  opts(r"\(\mathrm{[NiCl_4]^{2-}}\) -square-planar; \(\mathrm{[Ni(CN)_4]^{2-}}\) -paramagnetic",
       r"\(\mathrm{[Ni(CN)_4]^{2-}}\) -tetrahedral; \(\mathrm{[Ni(CO)_4]}\) -paramagnetic",
       r"\(\mathrm{[NiCl_4]^{2-}}\) -paramagnetic; \(\mathrm{[Ni(CO)_4]}\) -tetrahedral",
       r"\(\mathrm{[NiCl_4]^{2-}}\) -dimagnetic; \(\mathrm{[Ni(CO)_4]}\) \(-\) square-planar"),
  ["C"],
  p(r"\(\mathrm{[Ni(CN)_4]^{2-}}\) is square planar, diamagnetic (0 unpaired electrons) with \(dsp^2\) hybridisation. \(\mathrm{[Ni(CO)_4]}\) is tetrahedral, diamagnetic (0 unpaired electrons) with \(sp^3\) hybridisation. \(\mathrm{[NiCl_4]^{2-}}\) is tetrahedral, paramagnetic (2 unpaired electrons) with \(sp^3\) hybridisation. Hence, the option (c) is the correct answer."))

q(48, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is :",
    img(48, 8, (770, 640, 985, 748),
        "Skeletal structure: a carbon chain with a double bond, a methyl branch on one double-bond carbon, and a CH carbon bearing an ethyl group")),
  opts("3-ethyl-4-methylhex-4-ene", "4, 4-diethyl-3-methylbut-2-ene", "4-methyl-3-ethylhex-4-ene", "4-ethyl-3-methylhex-2-ene"),
  ["D"],
  p(img(48, 20, (180, 1300, 400, 1445),
        "The same skeletal structure with the chain numbered 1 to 6: C1 and C2 at the double bond, methyl on C3, ethyl on C4, then C5 and C6. Labelled 4-Ethyl-3-methylhex-2-ene")))

q(49, "Thermodynamics",
  p("An ideal gas undergoes a cyclic process as shown in figure.",
    img(49, 8, (815, 945, 935, 1045),
        "P-V diagram with pressure P on the vertical axis and volume V on the horizontal axis: a triangular cycle ABC, with A at top left, B at top right (arrow from A to B), C below B (arrow from B down to C), and an arrow from C back to A"),
    r"\(\Delta U_{BC} = -5\) kJ mol\(^{-1}\), \(q_{AB} = 2\) kJ mol\(^{-1}\)",
    r"\(W_{AB} = -5\) kJ mol\(^{-1}\), \(W_{CA} = 3\) kJ mol\(^{-1}\),",
    "Heat absorbed by the system during process CA is:"),
  opts(r"\(-5\) kJ mol\(^{-1}\)", r"\(+5\) kJ mol\(^{-1}\)", r"18 kJ mol\(^{-1}\)", r"\(-18\) kJ mol\(^{-1}\)"),
  ["B"],
  p(r"\(\Delta U_{AB} = q_{AB} + W_{AB} = 2 + (-5) = -3\) kJ/mol",
    r"\(\Delta U_{BC} = -5\) kJ/mol",
    r"For cyclic process, \(\Delta U = 0\), so \(\Delta U_{AB} + \Delta U_{BC} + \Delta U_{CA} = 0\)",
    r"\(\Delta U_{CA} = -\Delta U_{AB} - \Delta U_{BC} = -(-3) - (-5) = 8\) kJ/mol",
    r"\(\Delta U_{CA} = q_{CA} + W_{CA}\), so \(8 = q_{CA} + 3\), \(q_{CA} = +5\) kJ/mol",
    "Heat absorbed has positive sign."))

q(50, "Structure of Atom",
  p("Ejection of the photoelectron from metal in the photoelectric effect experiment can be stopped by applying 0.5 V when the radiation of 250 nm is used. The work function of the metal is :"),
  opts("4 eV", "5.5 eV", "4.5 eV", "5 eV"),
  ["C"],
  p(r"\(\lambda = 250\) nm \(= 2500\) Å",
    r"\(E = \dfrac{hc}{\lambda} = \dfrac{12400}{2500} = 4.96\) eV",
    r"KE = stopping potential = 0.5 eV",
    r"\(E = W_0 + K.E.\), so \(4.96 = W_0 + 0.5\)",
    r"\(W_0 = 4.46 \approx 4.5\) eV"))

at(9)

q(51, "Chemical Bonding and Molecular Structure",
  p("In graphite and diamond, the percentage of p-character of the hybrid orbitals in hybridisation are respectively:"),
  opts("33 and 25", "67 and 75", "50 and 75", "33 and 75"),
  ["B"],
  p(r"% of p in graphite (\(sp^2\)) \(= \dfrac{2}{3} \times 100 = 67\)%",
    r"% of p in diamond (\(sp^3\)) \(= \dfrac{3}{4} \times 100 = 75\)%"))

q(52, "Electrochemistry",
  p("When an electric current is passes through acidified water, 112 mL of hydrogen gas at N.T.P. was collected at the cathode in 965 seconds. The current passed, in ampere, is:"),
  opts("2.0", "0.1", "0.5", "1.0"),
  ["D"],
  p(r"Reduction at cathode: \(2e^- + 2H_2O \rightarrow H_2 + 2OH^-\) (valence factor) \(H_2 = 2\)",
    r"At NTP 22400 mL of \(H_2\) = 1 mole, so 112 mL of \(H_2 = \dfrac{1}{22400} \times 112 = 0.005\) mole of \(H_2\)",
    r"Moles of \(H_2\) produced \(= \dfrac{I \times t}{96500} \times\) mole ratio",
    r"\(0.005 = \dfrac{I \times 965}{96500} \times \dfrac{1\ \text{mole of } H_2}{2\ \text{mole of } e^-}\)",
    r"\(I = 1.0\) A"))

q(53, "Equilibrium",
  p(r"The minimum volume of water required to dissolve 0.1 g lead (II) chloride to get a saturated solution (\(K_{SP}\) of \(\mathrm{PbCl_2} = 3.2 \times 10^{-8}\); atomic mass of Pb = 207 u) is:"),
  opts("1.798 L", "0.36 L", "17.95 L", "0.18 L"),
  ["D"],
  p(r"\((K_{sp})_{PbCl_2} = 3.2 \times 10^{-8} = 32 \times 10^{-9}\)",
    r"\(\mathrm{PbCl_2 \rightleftharpoons Pb^{2+} + 2Cl^-}\) (s and 2s)",
    r"\(K_{sp} = [Pb^{2+}][Cl^-]^2 = 4s^3 = 32 \times 10^{-9}\)",
    r"\(s^3 = 8 \times 10^{-9}\), so \(s = 2 \times 10^{-3}\) M",
    r"\(\dfrac{w}{M.W.} \times \dfrac{1}{V_L} = 2 \times 10^{-3}\)",
    r"\(\dfrac{0.1}{278} \times \dfrac{1}{V_L} = 2 \times 10^{-3}\)",
    r"\(V_L = \dfrac{0.1 \times 1000}{278 \times 2} = 0.18\) L"))

q(54, "Equilibrium",
  p("In which of the following reactions, an increase in the volume of the container will favour the formation of products?"),
  opts(r"\(\mathrm{4NH_3(g) + 5O_2(g) \rightleftharpoons 4NO(g) + 6H_2O(l)}\)",
       r"\(\mathrm{2NO_2(g) \rightleftharpoons 2NO(g) + O_2}\)",
       r"\(\mathrm{3O_2 \rightleftharpoons 2O_3}\)",
       r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\)"),
  ["B"],
  p(r"Volume \(\uparrow\), P \(\downarrow\), reaction proceeds in which direction where the number of mole of gases increases.",
    r"\(\mathrm{2NO_2(g) \rightleftharpoons 2NO(g) + O_2(g)}\); \(\Delta n_g = (2+1) - 2 = 1\)"))

q(55, "Chemical Bonding and Molecular Structure",
  p(r"The decreasing order of bond angles in \(\mathrm{BF_3}\), \(\mathrm{NH_3}\), \(\mathrm{PF_3}\), and \(\mathrm{I_3^-}\) is :"),
  opts(r"\(\mathrm{I_3^- \gt BF_3 \gt NH_3 \gt PF_3}\)", r"\(\mathrm{BF_3 \gt I_3^- \gt PF_3 \gt NH_3}\)",
       r"\(\mathrm{BF_3 \gt NH_3 \gt PF_3 \gt I_3^-}\)", r"\(\mathrm{I_3^- \gt NH_3 \gt PF_3 \gt BF_3}\)"),
  ["A"],
  p(r"B in \(\mathrm{BF_3}\) is \(sp^2\). Bond angle = 120\(^\circ\).",
    r"N in \(\mathrm{NH_3}\) is \(sp^3\) with 1 lp, bond angle = 107\(^\circ\).",
    r"P in \(\mathrm{PF_3}\) is \(sp^3\) with 1 lp; when central atom size \(\uparrow\), bond angle \(\downarrow\), \(\therefore \mathrm{NH_3 \gt PF_3}\).",
    r"I in \(\mathrm{I_3^-}\) is \(sp^3d\) (linear), bond angle = 180\(^\circ\).",
    r"\(\therefore\) Decreasing order of bond angle: \(\mathrm{I_3^- \gt BF_3 \gt NH_3 \gt PF_3}\)"))

q(56, "The Solid State",
  p("Which of the following arrangements shown the schematic alignment of magnetic moments of antiferromagnetic substance?"),
  opts(img(56, 9, (185, 1244, 425, 1271), "Six circles with arrows in a row: up, down, down, down, down, up"),
       img(56, 9, (185, 1275, 425, 1296), "Six circles with arrows in a row: up, up, up, up, up, up"),
       img(56, 9, (185, 1300, 425, 1323), "Six circles with arrows in a row: up, up, down, up, up, down"),
       img(56, 9, (185, 1327, 425, 1350), "Six circles with arrows in a row: up, down, up, down, up, down")),
  ["D"],
  p("When the magnetic moments align in a regular pattern with neighbouring spins pointing in opposite directions (as in d), the substance shows antiferromagnetism."))

q(57, "Aldehydes, Ketones and Carboxylic Acids",
  p("The reagent(s) required for the following conversion are:",
    img(57, 9, (675, 235, 1090, 415),
        "Conversion: a benzene ring with EtO2C, CO2H and CN at the 1,3,5 positions is converted into a tetrahydropyran ring bearing CH2OH, CO2H and CHO groups")),
  opts(r"(i) \(\mathrm{NaBH_4}\), (ii) Raney \(\mathrm{NiH_2}\), (iii) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{LiAlH_4}\), (ii) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{B_2H_6}\), (ii) DIBAL-H, (iii) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{B_2H_6}\), (ii) \(\mathrm{SnCl_2}\)/HCl, (iii) \(\mathrm{H_3O^+}\)"),
  ["D"],
  p(img(57, 21, (110, 1003, 595, 1275),
        "Reaction sequence: the benzene derivative with EtO2C, COOH and CN is reduced with B2H6 so that COOH becomes CH2OH; SnCl2/HCl then reduces CN to CHO; (iii) H3O+ hydrolyses the ester to give the acid, giving a ring with HOOC, CH2OH and CHO")))

q(58, "Aldehydes, Ketones and Carboxylic Acids",
  p("The main reduction product of the following compound with NaBH\\(_4\\) in methanol is:",
    img(58, 9, (745, 628, 985, 757),
        "Cyclohexene ring with a ketone (C=O) on the carbon adjacent to the double bond and a C(=O)NMe2 amide group on the next ring carbon")),
  opts(img(58, 9, (700, 760, 990, 890), "Cyclohexene with OH on the carbon next to the ring double bond and the C(=O)NMe2 amide group retained"),
       img(58, 9, (700, 896, 990, 1020), "Saturated cyclohexane ring with OH and the C(=O)NMe2 amide group"),
       img(58, 9, (700, 1028, 990, 1158), "Cyclohexene with OH and a CH2NMe2 group (amide reduced to amine)"),
       img(58, 9, (700, 1162, 990, 1290), "Saturated cyclohexanone ring with the C(=O)NMe2 amide group")),
  ["A"],
  p(r"Sodium borohydride reduces ketonic group to alcohol, but not the amide group and C=C double bond."))

q(59, "The p-Block Elements",
  p("Xenon hexafluoride on partial hydrolysis produces 'X' and 'Y'. Compounds 'X' and 'Y' and the oxidation state of Xe are respectively:"),
  opts(r"\(\mathrm{XeOF_4}\)(+6) and \(\mathrm{XeO_3}\)(+6)", r"\(\mathrm{XeO_2}\)(+4) and \(\mathrm{XeO_3}\) (+6)",
       r"\(\mathrm{XeOF_4}\)(+6) and \(\mathrm{XeO_2F_2}\)(+6)", r"\(\mathrm{XeO_2F_4}\)(+6) and \(\mathrm{XeO_2}\)(+4)"),
  ["C"],
  p(r"\(\mathrm{XeF_6 + H_2O \xrightarrow{partial\ hydrolysis} \overset{+6}{Xe}OF_4 + 2HF}\) ('X')",
    r"\(\mathrm{\overset{+6}{Xe}OF_4 + H_2O \rightarrow \overset{+6}{Xe}O_2F_2 + 2HF}\) ('Y')"))

at(10)

q(60, "Practical Chemistry",
  p("A white sodium salt dissolves readily in water to give a solution which is neutral to litmus. When silver nitrate solution is added to the aforementioned solution, a white precipitate is obtained which does not dissolve in dil. nitric acid. The anion is:"),
  opts(r"\(\mathrm{CO_3^{2-}}\)", r"\(\mathrm{SO_4^{2-}}\)", r"\(\mathrm{S^{2-}}\)", r"\(\mathrm{Cl^-}\)"),
  ["D"],
  p(r"\(\mathrm{Cl^- + Na^+ \rightarrow NaCl\ (neutral) \xrightarrow{AgNO_3} AgCl\ (white\ ppt,\ insoluble\ in\ dilute\ HNO_3)}\)"))

paper.save()
