"""11 Jan 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PHENOL = "Alcohols, Phenols and Ethers"
HC = "Hydrocarbons"
ENV = "Environmental Chemistry"
BIO = "Biomolecules"
COORD = "Coordination Compounds"
THERMO = "Thermodynamics"

at(15)

q(1, ALD,
  p("The major product obtained in the following reaction is :",
    img(1, 15, (440, 422, 780, 605),
        "Reactant: a cyclohexane ring with a COOH group on one carbon, a vinyl group on the next carbon, an acetyl group (C(=O)CH3) on the next, and NO2 on the carbon opposite the COOH. Reagent: LiAlH4 (excess)")),
  opts(img(1, 15, (216, 600, 430, 790),
           "The ring with COOH, vinyl, CH(OH)CH3 and NO2 (COOH and NO2 unchanged, ketone reduced to alcohol)"),
       img(1, 15, (648, 600, 860, 790),
           "The ring with CH2OH, ethyl, CH(OH)CH3 and NH2 (vinyl reduced to ethyl)"),
       img(1, 15, (216, 785, 430, 975),
           "The ring with CH2OH, vinyl, CH(OH)CH3 and NO2 (nitro group unchanged)"),
       img(1, 15, (648, 785, 860, 975),
           "The ring with CH2OH, vinyl, CH(OH)CH3 and NH2")),
  ["D"],
  p(img(1, 15, (180, 995, 740, 1240),
        "Scheme: the reactant with COOH, vinyl, acetyl and NO2 on LiAlH4 (excess) gives the ring with CH2OH, vinyl, CH(OH)CH3 and NH2. Note below: LiAlH4 reduces COOH, NO2 and C=O but does not reduce C=C")))

q(2, "Classification of Elements and Periodicity in Properties",
  p("The correct option with respect to the Pauling electronegativity values of the element is :"),
  opts(r"\(\mathrm{Ga \lt Ge}\)", r"\(\mathrm{Si \lt Al}\)", r"\(\mathrm{Te \gt Se}\)", r"\(\mathrm{P \gt S}\)"),
  ["A"],
  p("Ga &lt; Ge", "Theoretical question", "Along the period, electronegativity increases."))

at(16)

q(3, BIO,
  p("The correct match between Item I and Item II is :",
    "Item I: (A) Ester test; (B) Carbylamine test; (C) Phthalein dye test",
    "Item II: (P) Tyr; (Q) Asp; (R) Ser; (S) Lys"),
  opts(r"(A)\(\rightarrow\)(Q); (B)\(\rightarrow\)(S); (C)\(\rightarrow\)(P)",
       r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(S); (C)\(\rightarrow\)(Q)",
       r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(Q); (C)\(\rightarrow\)(P)",
       r"(A)\(\rightarrow\)(Q); (B)\(\rightarrow\)(S); (C)\(\rightarrow\)(R)"),
  ["A"],
  p("(A) Ester test : Asp", "(B) Carbylamine test : Lys", "(C) Phthalein dye test : Tyr"))

q(4, "Equilibrium",
  p(r"For the equilibrium, \(\mathrm{2H_2O \rightleftharpoons H_3O^+ + OH^-}\), the value of \(\Delta G^\circ\) at 298 K is approximately :"),
  opts(r"\(-80\ \text{kJ mol}^{-1}\)", r"\(100\ \text{kJ mol}^{-1}\)", r"\(-100\ \text{kJ mol}^{-1}\)", r"\(80\ \text{kJ mol}^{-1}\)"),
  ["D"],
  p(r"\(\mathrm{2H_2O \rightleftharpoons H_3O^+ + OH^-}\), \(K = 10^{-14}\)",
    r"\(\Delta G^\circ = -RT\ln K\)",
    r"\(= -\dfrac{8.314}{1000} \times 298 \ln 10^{-14}\)",
    r"\(= 80\ \text{kJ/mole}\)"))

q(5, "The Solid State",
  p(r"The radius of the largest sphere which fits properly at the centre of the edge of a body centred cubic unit cell is : (Edge length is represented by 'a')"),
  opts(r"\(0.134\,a\)", r"\(0.067\,a\)", r"\(0.047\,a\)", r"\(0.027\,a\)"),
  ["B"],
  p(r"\(a = 2(R + r)\)",
    r"\(\dfrac{a}{2} = (R + r)\) &nbsp;&nbsp; ........(i)",
    r"\(\sqrt{3}a = 4R\) &nbsp;&nbsp; ........(ii)",
    "Using (i) &amp; (ii)",
    r"\(\dfrac{a}{2} = \dfrac{a\sqrt{3}}{4} = r\)",
    r"\(\Rightarrow a\left(\dfrac{2 - \sqrt{3}}{4}\right) = r\)",
    r"\(\Rightarrow r = 0.067\,a\)"))

at(17)

q(6, HC,
  p("The major product of the following reaction is :",
    img(6, 17, (360, 135, 870, 240),
        "Reactant: phenol with OH, and at the meta position a but-3-enyl chain (CH2CH2CH=CH2). Reagents: (i) HCl, (ii) AlCl3 (Anhyd.)")),
  opts(img(6, 17, (213, 235, 380, 380),
           "Benzene ring with OH, fused to a cyclopentane ring that carries a methyl group on the carbon next to the ring junction on the OH side"),
       img(6, 17, (430, 235, 654, 380),
           "Benzene ring with OH, fused to a cyclopentane ring that carries a methyl group on the carbon adjacent to the ring junction on the far side from OH"),
       img(6, 17, (683, 235, 830, 380),
           "Same as option 1 with Cl instead of OH"),
       img(6, 17, (862, 235, 1090, 380),
           "Same as option 2 with Cl instead of OH")),
  ["B"],
  p(img(6, 17, (280, 415, 940, 730),
        "Scheme: the phenol with the butenyl chain reacts with HCl to give the secondary chloride (Cl on the second carbon from the chain end); AlCl3 (anhydrous) gives the secondary carbocation on the chain; intramolecular attack on the ring gives the indane with OH and a methyl group on the five-membered ring")))

q(7, ENV,
  p("The higher concentration of which gas in air can cause stiffness of flower buds ?"),
  opts(r"\(\mathrm{CO_2}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{NO_2}\)", "CO"),
  ["B"],
  p(r"\(\mathrm{SO_2}\)", r"Due to acid rain in plants, high conc. of \(\mathrm{SO_2}\) makes the flower buds stiff and makes them fall."))

q(8, "Solutions",
  p(r"\(\mathrm{K_2HgI_4}\) is 40% ionised in aqueous solution. The value of its van't Hoff factor (i) is :"),
  opts("1.6", "2.2", "2.0", "1.8"),
  ["D"],
  p(r"For \(\mathrm{K_2[HgI_4]}\)", r"\(i = 1 + 0.4(3 - 1)\)", r"\(\Rightarrow i = 1.8\)"))

q(9, PHENOL,
  p("Which of the following compounds reacts with ethylmagnesium bromide and also decolourizes bromine water solution :"),
  opts(img(9, 17, (215, 1105, 400, 1245),
           "Benzene ring with OCH3 and, on the adjacent carbon, a vinyl group (CH=CH2)"),
       img(9, 17, (650, 1105, 900, 1245),
           "Cyclohexadiene ring with CN on a double-bonded carbon and CH2-CO2CH3 on the other carbon of the double bond, CN at the bottom of the ring"),
       img(9, 17, (215, 1245, 420, 1385),
           "Benzene ring with OH and, on the adjacent carbon, a vinyl group"),
       img(9, 17, (650, 1245, 820, 1385),
           "Benzene ring with CN and, on the adjacent carbon, an acetyl group (C(=O)CH3)")),
  ["C"],
  p(img(9, 18, (180, 136, 560, 320),
        "2-Vinylphenol: the OH group reacts with the Grignard reagent, and the C=C of the vinyl group gives the Br2/H2O test")))

at(18)

q(10, "The s-Block Elements",
  p("Match the following items in column I with the corresponding items in column II.",
    r"Column I: (i) \(\mathrm{Na_2CO_3.10H_2O}\); (ii) \(\mathrm{Mg(HCO_3)_2}\); (iii) NaOH; (iv) \(\mathrm{Ca_3Al_2O_6}\)",
    "Column II: (A) Portland cement ingredient; (B) Castner-Kellner process; (C) Solvay process; (D) Temporary hardness"),
  opts(r"(i)\(\rightarrow\)(D); (ii)\(\rightarrow\)(A); (iii)\(\rightarrow\)(B); (iv)\(\rightarrow\)(C)",
       r"(i)\(\rightarrow\)(B); (ii)\(\rightarrow\)(C); (iii)\(\rightarrow\)(A); (iv)\(\rightarrow\)(D)",
       r"(i)\(\rightarrow\)(C); (ii)\(\rightarrow\)(B); (iii)\(\rightarrow\)(D); (iv)\(\rightarrow\)(A)",
       r"(i)\(\rightarrow\)(C); (ii)\(\rightarrow\)(D); (iii)\(\rightarrow\)(B); (iv)\(\rightarrow\)(A)"),
  ["D"],
  p(r"\(\mathrm{Na_2CO_3.10H_2O \rightarrow}\) Solvay process",
    r"\(\mathrm{Mg(HCO_3)_2 \rightarrow}\) Temporary hardness",
    r"NaOH \(\rightarrow\) Castner-Kellner process",
    r"\(\mathrm{Ca_3Al_2O_6 \rightarrow}\) Portland cement ingredient"))

q(11, THERMO,
  p(r"The reaction, \(\mathrm{MgO(s) + C(s) \rightarrow Mg(s) + CO(g)}\), for which \(\Delta_rH^\circ = +491.1\ \text{kJ mol}^{-1}\) and \(\Delta_rS^\circ = 198.0\ \text{J K}^{-1}\text{mol}^{-1}\), is not feasible at 298 K. Temperature above which reaction will be feasible is :"),
  opts("2480.3 K", "2040.5 K", "2380.5 K", "1890.0 K"),
  ["A"],
  p(r"\(T_{eq} = \dfrac{\Delta H}{\Delta S}\)", r"\(= \dfrac{491.1 \times 1000}{198}\)", r"\(= 2480.3\ \text{K}\)"))

q(12, "Structure of Atom",
  p(r"The de Broglie wavelength (\(\lambda\)) associated with a photoelectron varies with the frequency (\(\nu\)) of the incident radiation as, [\(\nu_0\) is threshold frequency] :"),
  opts(r"\(\lambda \propto \dfrac{1}{(\nu - \nu_0)^{3/2}}\)", r"\(\lambda \propto \dfrac{1}{(\nu - \nu_0)^{1/4}}\)",
       r"\(\lambda \propto \dfrac{1}{(\nu - \nu_0)}\)", r"\(\lambda \propto \dfrac{1}{(\nu - \nu_0)^{1/2}}\)"),
  ["D"],
  p("For electron :",
    r"\(\lambda = \dfrac{h}{\sqrt{2m\,K.E}}\)",
    "By photoelectric effect :",
    r"\(h\nu = h\nu_0 + KE\)",
    r"\(\Rightarrow K.E = h\nu - h\nu_0\)",
    r"\(\Rightarrow \lambda = \dfrac{h}{\sqrt{2m(h\nu - h\nu_0)}}\)",
    r"\(\lambda \propto \dfrac{1}{(\nu - \nu_0)^{1/2}}\)"))

at(19)

q(13, "Some Basic Concepts of Chemistry",
  p("25 ml of the given HCl solution requires 30 mL of 0.1 M sodium carbonate solution. What is the volume of this HCl solution required to titrate 30 mL of 0.2 M aqueous NaOH solutions ?"),
  opts("50 mL", "12.5 mL", "25 mL", "75 mL"),
  ["C"],
  p(r"\(\mathrm{Na_2CO_3 + 2HCl \rightarrow 2NaCl + H_2CO_3}\)",
    r"eq. of HCl = eq. of \(\mathrm{Na_2CO_3}\)",
    r"\(\dfrac{25}{1000} \times M \times 1 = \dfrac{30}{1000} \times 0.1 \times 2\)",
    r"\(\Rightarrow M = \dfrac{6}{25}\,M\)",
    "eq. of HCl = eq. of NaOH",
    r"\(\dfrac{6}{25} \times 1 \times \dfrac{V}{1000} = \dfrac{30}{1000} \times 0.2 \times 1\)",
    r"\(\Rightarrow V = 25\ \text{mL}\)"))

q(14, "The d- and f-Block Elements",
  p(r"\(\mathrm{\underline{A} \xrightarrow{4KOH,\,O_2} 2\underline{B} + 2H_2O}\) (B is Green)",
    r"\(\mathrm{3\underline{B} \xrightarrow{4HCl} 2\underline{C} + MnO_2 + 2H_2O}\) (C is Purple)",
    r"\(\mathrm{2\underline{C} \xrightarrow{H_2O,\,KI} 2\underline{A} + 2KOH + \underline{D}}\)",
    r"In the above sequence of reactions, \(\underline{A}\) and \(\underline{D}\), respectively, are :"),
  opts(r"KI and \(\mathrm{KMnO_4}\)", r"KI and \(\mathrm{K_2MnO_4}\)", r"\(\mathrm{KIO_3}\) and \(\mathrm{MnO_2}\)", r"\(\mathrm{MnO_2}\) and \(\mathrm{KIO_3}\)"),
  ["D"],
  p(r"\(\mathrm{MnO_2 \xrightarrow{4KOH,\,O_2} 2K_2MnO_4 + 2H_2O}\) (Green)",
    r"\(\mathrm{3K_2MnO_4 \xrightarrow{4HCl} 2KMnO_4 + MnO_2 + 2H_2O}\) (Purple)",
    r"\(\mathrm{2KMnO_4 \xrightarrow{H_2O,\,KI} 2MnO_2 + 2KOH + KIO_3}\)",
    r"\(A \rightarrow \mathrm{MnO_2}\)",
    r"\(D \rightarrow \mathrm{KIO_3}\)"),
  note="The source's working has typos (the second step is printed as 3K2MnO4 -> 2KMnO4 + 2H2O, the third as 2KMnO4 -> 2MnO4); written here with the balanced products.")

q(15, "General Principles and Processes of Isolation of Elements",
  p("The reaction that does NOT define calcination is :"),
  opts(r"\(\mathrm{2Cu_2S + 3O_2 \xrightarrow{\Delta} 2Cu_2O + 2SO_2}\)",
       r"\(\mathrm{CaCO_3.MgCO_3 \xrightarrow{\Delta} CaO + MgO + 2CO_2}\)",
       r"\(\mathrm{ZnCO_3 \xrightarrow{\Delta} ZnO + CO_2}\)",
       r"\(\mathrm{Fe_2O_3.XH_2O \xrightarrow{\Delta} Fe_2O_3 + XH_2O}\)"),
  ["A"],
  p("Calcination is carried out for carbonates and oxide ores in absence of oxygen. Roasting is carried out mainly for sulphide ores in presence of excess of oxygen."))

q(16, ENV,
  p("Taj Mahal is being slowly disfigured and discoloured. This is primarily due to :"),
  opts("acid rain", "soil pollution", "global warming", "water pollution"),
  ["A"],
  p("Taj Mahal is slowly disfigured and discoloured due to acid rain."))

at(20)

q(17, THERMO,
  p(r"The standard reaction Gibbs energy for a chemical reaction at an absolute temperature T is given by",
    r"\(\Delta_rG^\circ = A - BT\)",
    "Where A and B are non-zero constants. Which of the following is TRUE about this reaction ?"),
  opts(r"Exothermic if \(B \lt 0\)", r"Endothermic if \(A \gt 0\)",
       r"Exothermic if \(A \gt 0\) and \(B \lt 0\)", r"Endothermic if \(A \lt 0\) and \(B \gt 0\)"),
  ["B"],
  p("Theoretical."))

q(18, "Surface Chemistry",
  p("Among the colloids cheese (C), milk (M), and smoke (S), the correct combination of the dispersed phase and dispersion medium, respectively is :"),
  opts("C : liquid in solid ; M : liquid in liquid ; S : solid in gas",
       "C : liquid in solid ; M : liquid in solid ; S : solid in gas",
       "C : solid in liquid ; M : liquid in liquid ; S : gas in solid",
       "C : solid in liquid ; M : solid in liquid ; S : solid in gas"),
  ["A"],
  p("Dispersed phase and dispersion medium :", "Cheese : liquid, solid", "Milk : liquid, liquid", "Smoke : solid, gas"))

q(19, "Amines",
  p(r"A compound 'X' on treatment with \(\mathrm{Br_2/NaOH}\), provided \(\mathrm{C_3H_9N}\), which gives positive carbylamine test. Compound 'X' is :"),
  opts(r"\(\mathrm{CH_3CH_2CH_2CONH_2}\)", r"\(\mathrm{CH_3CON(CH_3)_2}\)",
       r"\(\mathrm{CH_3CH_2COCH_2NH_2}\)", r"\(\mathrm{CH_3COCH_2NHCH_3}\)"),
  ["A"],
  p(r"X \(\xrightarrow[\text{Hoffmann Bromamide}]{\mathrm{Br_2/NaOH}}\) \(\mathrm{C_3H_9N}\) [1° amine, positive carbylamine test]",
    r"X is \(\mathrm{CH_3CH_2CH_2CONH_2}\)"))

q(20, "Chemistry in Everyday Life",
  p("The correct match between Item I and Item II is :",
    "Item I: (A) Allosteric effect; (B) Competitive inhibitor; (C) Receptor; (D) Poison",
    "Item II: (P) Molecule binding to the active site of enzyme; (Q) Molecule crucial for communication in the body; (R) Molecule binding to a site other than the active site of enzyme; (S) Molecule binding to the enzyme covalently"),
  opts(r"(A)\(\rightarrow\)(P); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(Q); (D)\(\rightarrow\)(S)",
       r"(A)\(\rightarrow\)(P); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(S); (D)\(\rightarrow\)(Q)",
       r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(S); (D)\(\rightarrow\)(Q)",
       r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(Q); (D)\(\rightarrow\)(S)"),
  ["D"],
  p("Theoretical"))

at(21)

q(21, "Chemical Kinetics",
  p(r"The reaction \(\mathrm{2X \rightarrow B}\) is a zeroth order reaction. If the initial concentration of X is 0.2 M, the half-life is 6 h. When the initial concentration of X is 0.5 M, the time required to reach its final concentration of 0.2 M will be :"),
  opts("18.0 h", "9.0 h", "7.2 h", "12.0 h"),
  ["A"],
  p("For zero order reaction.",
    r"\([A]_t = [A_0] - Kt\)",
    r"\(\Rightarrow [A_0] - [A_t] = Kt\)",
    r"\(\Rightarrow 0.2 - 0.1 = K \times 6\)",
    r"\(\Rightarrow K = \dfrac{1}{60}\ \text{M/hr}\)",
    r"\(0.5 - 0.2 = \dfrac{1}{60} \times t\)",
    r"\(\Rightarrow t = 18\ \text{hrs}\)"))

q(22, "Electrochemistry",
  p(r"Given the equilibrium constant \(K_C\) of the reaction : \(\mathrm{Cu(s) + 2Ag^+(aq) \rightarrow Cu^{2+}(aq) + 2Ag(s)}\) is \(10 \times 10^{15}\), calculate the \(E^0_{cell}\) of this reaction at 298 K",
    r"\(\left[2.303\dfrac{RT}{F}\ \text{at}\ 298\ \text{K} = 0.059\ \text{V}\right]\)"),
  opts(r"\(0.4736\ \text{mV}\)", r"\(0.04736\ \text{V}\)", r"\(0.4736\ \text{V}\)", r"\(0.04736\ \text{mV}\)"),
  ["C"],
  p(r"\(E_{cell} = E^\circ_{cell} - \dfrac{0.059}{n}\log Q\)",
    "At equilibrium :",
    r"\(E^\circ_{cell} = \dfrac{0.059}{2}\log 10^{16}\)",
    r"\(\Rightarrow E^\circ_{cell} = 0.472\)"))

q(23, COORD,
  p(r"The number of bridging CO ligand(s) and Co-Co bond(s) in \(\mathrm{Co_2(CO)_8}\), respectively are :"),
  opts(r"2 and 0", r"0 and 2", r"4 and 0", r"2 and 1"),
  ["D"],
  p("Bridging CO are 2 and Co-Co bond is 1.",
    img(23, 21, (180, 980, 560, 1080),
        "Structure of Co2(CO)8: two Co atoms joined by a Co-Co bond, each with two terminal CO ligands (one on the outer side, one above or below), and two CO groups bridging the two Co atoms, one above and one below")))

q(24, "Polymers",
  p("The homopolymer formed from 4-hydroxy-butanoic acid is :"),
  opts(img(24, 21, (218, 1124, 420, 1240),
           "Repeating unit in brackets, n times: C(=O)-(CH2)2-C(=O)-O"),
       img(24, 21, (650, 1124, 830, 1240),
           "Repeating unit in brackets, n times: O-C(=O)-(CH2)3-O, written as OC(CH2)3-O with C=O"),
       img(24, 21, (218, 1255, 380, 1370),
           "Repeating unit in brackets, n times: C(=O)-(CH2)3-O"),
       img(24, 21, (650, 1255, 810, 1370),
           "Repeating unit in brackets, n times: C(=O)-(CH2)2-C(=O)")),
  ["C"],
  p(img(24, 22, (210, 125, 780, 285),
        "4-Hydroxybutanoic acid, HO-CH2-CH2-CH2-C(=O)-OH, on polymerisation gives the polyester with repeating unit O-(CH2)3-C(=O), n times")))

at(22)

q(25, HC,
  p("The major product obtained in the following conversion is :",
    img(25, 22, (440, 315, 780, 505),
        "Reactant: benzene ring with an acetate ester (O-C(=O)CH3) on one carbon and, on the adjacent carbon, a C(=O)-CH=CH-CH3 chain (enone). Reagent: Br2 (1 eqv.) in MeOH")),
  opts(img(25, 22, (215, 495, 430, 684),
           "Ring with OAc and a C(=O)-CH(Br)-CH(OMe)-CH3 chain (bromine on the carbon next to C=O, OMe on the next carbon)"),
       img(25, 22, (648, 495, 830, 684),
           "Ring brominated at the position next to OAc (Br on the ring carbon adjacent to the OAc-bearing carbon), with the enone chain unchanged"),
       img(25, 22, (214, 688, 430, 870),
           "Ring brominated para to the OAc group, with the enone chain unchanged"),
       img(25, 22, (648, 688, 870, 870),
           "Ring with OAc and a C(=O)-CH(OMe)-CH(Br)-CH3 chain (OMe on the carbon next to C=O, bromine on the next carbon)")),
  ["A"],
  p(img(25, 22, (180, 885, 720, 1075),
        "Scheme: the enone with Br2 (1 eqv.) in MeOH gives the ring with OAc and the chain C(=O)-CH(Br)-CH(OMe)-CH3")))

q(26, GOC,
  p("In the following compound,",
    img(26, 22, (180, 1103, 380, 1275),
        "Adenine: a fused bicyclic purine ring system with an NH2 group labelled (a) on the six-membered ring, ring nitrogens labelled (b) and (c) in the six-membered ring, ring nitrogen (d) in the five-membered ring and the NH nitrogen labelled (e) in the five-membered ring"),
    "the favourable site/s for protonation is/are :"),
  opts("(b), (c) and (d)", "(a) and (e)", "(a) and (d)", "(a)"),
  ["A"],
  p(r"In case of b, c, d lone pair do not participate in resonance (localised \(\ell p\)) so it is favourable site for protonation."))

at(23)

q(27, "Hydrogen",
  p("The hydride that is NOT electron deficient is :"),
  opts(r"\(\mathrm{B_2H_6}\)", r"\(\mathrm{AlH_3}\)", r"\(\mathrm{GaH_3}\)", r"\(\mathrm{SiH_4}\)"),
  ["D"],
  p(r"\(\mathrm{B_2H_6 \rightarrow}\) Electron deficient.",
    r"\(\mathrm{AlH_3 \rightarrow}\) Electron deficient.",
    r"\(\mathrm{SiH_4 \rightarrow}\) Electron precise.",
    r"\(\mathrm{GaH_3 \rightarrow}\) Electron deficient."))

q(28, COORD,
  p(r"The coordination number of Th in \(\mathrm{K_4[Th(C_2O_4)_4(OH_2)_2]}\) is : \(\left(\mathrm{C_2O_4^{2-}} = \text{Oxalato}\right)\)"),
  opts("14", "10", "8", "6"),
  ["B"],
  p(r"\(\mathrm{C_2O_4^{2-}} \rightarrow\) bidentate", r"\(\mathrm{H_2O} \rightarrow\) Monodentate"))

q(29, "The p-Block Elements",
  p("The relative stability of +1 oxidation state of group 13 elements follows the order :"),
  opts(r"\(\mathrm{Tl \lt In \lt Ga \lt Al}\)", r"\(\mathrm{Al \lt Ga \lt Tl \lt In}\)",
       r"\(\mathrm{Al \lt Ga \lt In \lt Tl}\)", r"\(\mathrm{Ga \lt Al \lt In \lt Tl}\)"),
  ["C"],
  p(r"\(\mathrm{Al \lt Ga \lt In \lt Tl}\)",
    "Due to inert pair effect, as we move down the group; in 13th group, lower oxidation state becomes more stable."))

q(30, "Haloalkanes and Haloarenes",
  p(r"Which of the following compounds will produce a precipitate with \(\mathrm{AgNO_3}\) ?"),
  opts(img(30, 23, (215, 870, 360, 1020), "3-Bromopyridine: a pyridine ring with Br on the carbon meta to N"),
       img(30, 23, (430, 865, 540, 1020), "Bromocycloheptatriene: a seven-membered ring with three double bonds and one sp3 carbon carrying Br"),
       img(30, 23, (648, 875, 740, 1020), "Bromocyclohexane"),
       img(30, 23, (936, 875, 1030, 1020), "Bromobenzene")),
  ["B"],
  p(r"Those alkyl halides which form stable carbocation give precipitate with \(\mathrm{AgNO_3}\)",
    img(30, 23, (180, 1090, 450, 1275),
        "Bromocycloheptatriene with AgNO3 gives the cycloheptatrienyl (tropylium) cation, labelled as a stable carbocation with 6 pi electrons, aromatic")))

paper.save()
