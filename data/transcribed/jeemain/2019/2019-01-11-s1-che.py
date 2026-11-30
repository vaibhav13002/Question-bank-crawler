"""11 Jan 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
DF = "The d- and f-Block Elements"
PB = "The p-Block Elements"
ENV = "Environmental Chemistry"
HAL = "Haloalkanes and Haloarenes"
THERMO = "Thermodynamics"

at(16)

q(1, "The s-Block Elements",
  p("The amphoteric hydroxide is :"),
  opts(r"\(\mathrm{Ca(OH)_2}\)", r"\(\mathrm{Be(OH)_2}\)", r"\(\mathrm{Mg(OH)_2}\)", r"\(\mathrm{Sr(OH)_2}\)"),
  ["B"],
  p(r"\(\mathrm{Be(OH)_2}\) is amphoteric"))

q(2, "Chemical Kinetics",
  p(r"If a reaction follows the Arrhenius equation, the plot \(\ln k\) vs \(\frac{1}{(RT)}\) gives straight line with a gradient (\(-y\)) unit.",
    "The energy required to activate the reactant is :"),
  opts("y unit", "y/R unit", "yR unit", r"\(-y\) unit"),
  ["A"],
  p(r"\(\ln k = \ln A - \frac{E_a}{RT}\)",
    r"\(m = -E_a = -y\)",
    r"\(y = E_a\)"))

q(3, "Amines",
  p("The major product of the following reaction is :",
    img(3, 16, (430, 985, 790, 1135),
        "Reaction: ethyl 2-(cyanomethyl)benzoate, a benzene ring with a CO-OEt group and, on the adjacent carbon, a CH2-CN group; reagents (i) Ni/H2, (ii) DIBAL-H")),
  opts(img(3, 16, (215, 1130, 440, 1280),
           "Benzene ring with a CHO group on one carbon and a CH2-CHO group on the adjacent carbon"),
       img(3, 16, (650, 1170, 870, 1277),
           "Benzene ring fused to a saturated six-membered ring containing NH: 1,2,3,4-tetrahydroisoquinoline"),
       img(3, 16, (215, 1280, 400, 1390),
           "Benzene ring fused to a six-membered ring containing a C=N double bond next to the ring junction: 3,4-dihydroisoquinoline"),
       img(3, 16, (648, 1280, 880, 1390),
           "Benzene ring with a CH2-OH group on one carbon and a CH2-CH2-NH2 group on the adjacent carbon")),
  ["C"],
  p(img(3, 17, (180, 155, 1080, 530),
        "Reaction scheme: the cyano ester with Ni/H2 gives the ethyl ester with a CH2-CH2-NH2 side chain; with DiBAl-H this gives the aldehyde (CHO) with the CH2-CH2-NH2 side chain; intramolecular attack of the amine on the aldehyde gives 3,4-dihydroisoquinoline, a benzene ring fused to a six-membered ring with C=N")))

at(17)

q(4, ENV,
  p("The concentration of dissolved oxygen (DO) in cold water can go upto :"),
  opts("14 ppm", "16 ppm", "8 ppm", "10 ppm"),
  ["D"],
  p(r"The concentration of dissolved \(\mathrm{O_2}\) in cold water can go up to 10 ppm"))

q(5, "Coordination Compounds",
  p("Match the metals (column I) with the coordination compound(s)/enzyme(s) (column II) :",
    '<table><tr><th>(Column I) Metals</th><th></th><th>(Column II) Coordination compounds(s) enzyme(s)</th></tr>'
    '<tr><td>(A) Co</td><td>(i)</td><td>Wilkinson catalyst</td></tr>'
    '<tr><td>(B) Zn</td><td>(ii)</td><td>Chlorophyll</td></tr>'
    '<tr><td>(C) Rh</td><td>(iii)</td><td>Vitamin B<sub>12</sub></td></tr>'
    '<tr><td>(D) Mg</td><td>(iv)</td><td>Carbonic anhydrase</td></tr></table>'),
  opts("(A)-(iii); (B)-(iv); (C)-(i); (D)-(ii)",
       "(A)-(iv); (B)-(iii); (C)-(i); (D)-(ii)",
       "(A)-(i); (B)-(ii); (C)-(iii); (D)-(iv)",
       "(A)-(ii); (B)-(i); (C)-(iv); (D)-(iii)"),
  ["A"],
  p(r"(A) Co : Cynocobalmine vitamin \(\mathrm{B_{12}}\)",
    "(B) Zn : Carbonic anhydrase",
    r"(C) Rh : Wilkinson catalyst \(\mathrm{[Rh\,Cl\,(PPh_3)_3]}\)",
    "(D) Mg : Chlorophyll"))

q(6, PB,
  p("The chloride that CANNOT get hydrolysed is :"),
  opts(r"\(\mathrm{SnCl_4}\)", r"\(\mathrm{SiCl_4}\)", r"\(\mathrm{PbCl_4}\)", r"\(\mathrm{CCl_4}\)"),
  ["D"],
  p(r"\(\mathrm{CCl_4}\) do not possess d orbital so it do not get hydrolysed"))

q(7, "Hydrogen",
  p(r"The correct statements among (a) to (d) regarding \(\mathrm{H_2}\) as a fuel are :",
    "(a) It produces less pollutants than petrol.",
    "(b) A cylinder of compressed dihydrogen weighs ~ 30 times more than a petrol tank producing the same amount of energy.",
    r"(c) Dihydrogen is stored in tanks of metal alloys like \(\mathrm{NaNi_5}\).",
    "(d) On combustion, values of energy released per gram of liquid dihydrogen and LPG are 50 and 142 KJ, respectively."),
  opts("(a) and (c) only", "(b) and (d) only", "(a), (b) and (c) only", "(b), (c) and (d) only"),
  ["C"],
  p("Fact."))

at(18)

q(8, ENV,
  p("Peroxyacetyl nitrate (PAN), an eye irritant is produced by :"),
  opts("classical smog", "acid rain", "photochemical smog", "organic waste"),
  ["C"],
  p("Peroxy Acetyl Nitrate (PAN), an eye irritant is produced by photochemical smog"))

q(9, DF,
  p("The element that usually does NOT show variable oxidation states is :"),
  opts("V", "Cu", "Sc", "Ti"),
  ["C"],
  p(r"Scandium \(\mathrm{[Ar\,3d^14s^2]}\) shows only +3 oxidation state so variable oxidation state is not shown by scandium",
    r"Sc \(\Rightarrow\) +3",
    r"V \(\Rightarrow\) +2 to +5",
    r"Ti \(\Rightarrow\) +2 to +4",
    r"Cu \(\Rightarrow\) +1, +2"))

q(10, "Electrochemistry",
  p(r"For the cell \(\mathrm{Zn(s)\,|Zn^{2+}(aq)|\,|M^{x+}(aq)|\,M(s)}\), different half cells and their standard electrode potentials are given below :",
    '<table><tr><th>\\(\\mathrm{M^{x+}(aq)/M(s)}\\)</th><th>\\(\\mathrm{Au^{3+}(aq)/Au(s)}\\)</th><th>\\(\\mathrm{Ag^{+}(aq)/Ag(s)}\\)</th>'
    '<th>\\(\\mathrm{Fe^{3+}(aq)/Fe^{2+}(aq)}\\)</th><th>\\(\\mathrm{Fe^{2+}(aq)/Fe(s)}\\)</th></tr>'
    r'<tr><td>\(E^0_{M^{x+}/M}\) (V)</td><td>1.40</td><td>0.80</td><td>0.77</td><td>\(-0.44\)</td></tr></table>',
    r"If \(E^0_{Zn^{2+}/Zn} = -0.76\) V, which cathode will give maximum value of \(E^0_{cell}\) per electron transferred?"),
  opts(r"\(\mathrm{Ag^+/Ag}\)", r"\(\mathrm{Fe^{3+}/Fe^{2+}}\)", r"\(\mathrm{Au^{3+}/Au}\)", r"\(\mathrm{Fe^{2+}/Fe}\)"),
  ["A"],
  p(r"\(\mathrm{Zn(s)\,|Zn^{+2}(aq)|\,|Ag^{+}(aq)|\,Ag(s)}\)",
    r"\(E^0_{cell}\) = SRP(Cathode) \(-\) SRP(anode)",
    r"\(= 0.8 - (-0.76)\)",
    r"\(= 1.56\) V",
    r"\(\therefore\) Maximum value of \(E^0_{cell}\) per electron transferred will be of \(\mathrm{Ag^+/Ag}\) electrode."))

q(11, "Biomolecules",
  p("Among the following compounds, which one is found in RNA ?"),
  opts(img(11, 18, (215, 1005, 420, 1195),
           "Thymine: a six-membered ring with C=O, NH, C=O and N-H, a C=C double bond and a CH3 group on the carbon next to the first C=O"),
       img(11, 18, (650, 1005, 800, 1195),
           "A uracil-type ring with C=O, N-Me, C=O and N-Me (both nitrogens carry methyl groups) and a C=C double bond"),
       img(11, 18, (218, 1195, 360, 1390),
           "Uracil: a six-membered ring with C=O, NH, C=O and N-H and a C=C double bond, no methyl group"),
       img(11, 18, (648, 1200, 790, 1390),
           "Cytosine-type ring with NH2 on the top carbon, ring N, C=C, C=O and N-H")),
  ["C"],
  p("Uracil base is present in RNA",
    img(11, 19, (420, 150, 830, 400),
        "Uracil in the keto form (ring with C=O, NH, C=O, N-H) in equilibrium with uracil in the enol form (ring with two OH groups and two ring nitrogens)"),
    "Uracil (u) (Keto form)    Uracil (u) (enol form)"))

at(19)

q(12, GOC,
  p("Which compound (s) out of the following is/are not aromatic ?",
    img(12, 19, (350, 445, 880, 580),
        "Four ring structures labelled A to D in order: (A) cyclopropenyl cation, a three-membered ring with one double bond and a positive charge; (B) cyclopentadienyl cation, a five-membered ring with two double bonds and a positive charge; (C) cycloheptatrienyl-type anion, a seven-membered ring with three double bonds and a negative charge on the sp3 carbon; (D) cycloheptatriene, a seven-membered ring with three double bonds and a CH2 group")),
  opts("(A) and (C)", "(C) and (D)", "(B)", "(B), (C) and (D)"),
  ["D"],
  p("b, c d are not aromatic",
    img(12, 19, (180, 652, 730, 840),
        "The same four rings labelled: A cyclopropenyl cation, 2 pi electrons, aromatic; B cyclopentadienyl cation, 4 pi electrons, antiaromatic; C seven-membered ring anion, 8 pi electrons, not aromatic; D cycloheptatriene, sp3 carbon, non aromatic")))

q(13, "Hydrocarbons",
  p("The major product of the following reaction is",
    img(13, 19, (395, 886, 830, 996),
        "Reaction: a benzene ring with a COCH3 group and, para to it, a CH3 group; reagents (i) KMnO4/KOH, heat, (ii) dilute H2SO4")),
  opts(img(13, 19, (215, 1000, 470, 1110),
           "Benzene ring with COCH3 and, para to it, COOH"),
       img(13, 19, (650, 997, 900, 1110),
           "Benzene ring with COOH groups at the two para positions (terephthalic acid)"),
       img(13, 19, (215, 1112, 450, 1225),
           "Benzene ring with COOH and, para to it, CHO"),
       img(13, 19, (647, 1105, 930, 1225),
           "Benzene ring with COCOOH and, para to it, COOH")),
  ["B"],
  p(img(13, 19, (180, 1245, 980, 1410),
        "Reaction scheme: p-methylacetophenone with KMnO4/KOH (oxidising agent) gives the potassium salt of benzene-1,4-dicarboxylic acid (COOK on both para positions); with H+ this gives benzene-1,4-dicarboxylic acid with COOH at both positions")))

at(20)

q(14, "Some Basic Concepts of Chemistry",
  p(r"A 10 mg effervescent tablet containing sodium bicarbonate and oxalic acid releases 0.25 ml of \(\mathrm{CO_2}\) at T = 298.15 K and p = 1 bar. If molar volume of \(\mathrm{CO_2}\) is 25.0 L under such condition, what is the percentage of sodium bicarbonate in each tablet ?",
    r"[Molar mass of \(\mathrm{NaHCO_3}\) = 84 g mol\(^{-1}\)]"),
  opts("33.6", "0.84", "8.4", "16.8"),
  ["C"],
  p(r"\(\mathrm{2NaHCO_3 + H_2C_2O_4 \rightarrow Na_2CO_3 + H_2O + CO_2}\)",
    r"(0.25 ml of \(\mathrm{CO_2}\))",
    r"\(n_{CO_2} = \frac{0.25}{25} \times 10^{-3} = 10^{-5}\) mole",
    r"\(n_{NaHCO_3} = 1 \times 10^{-5}\) mole",
    r"\(W_{NaHCO_3} = 1 \times 84 \times 10^{-5}\) gm",
    r"\(= 84 \times 10^{-5}\) gm",
    r"\(\%\ \mathrm{NaHCO_3} = \frac{84 \times 10^{-5}}{10 \times 10^{-3}} \times 100 = 8.4\) gm"))

q(15, "Classification of Elements and Periodicity in Properties",
  p("The correct order of the atomic radii of C, Cs, Al, and S is :"),
  opts(r"S \(\lt\) C \(\lt\) Al \(\lt\) Cs", r"S \(\lt\) C \(\lt\) Cs \(\lt\) Al",
       r"C \(\lt\) S \(\lt\) Al \(\lt\) Cs", r"C \(\lt\) S \(\lt\) Cs \(\lt\) Al"),
  ["C"],
  p("Size order",
    r"C \(\lt\) S \(\lt\) Al \(\lt\) Cs",
    "C is in the 2nd period; S and Al are in the 3rd period, and S has more \\(Z_{eff}\\) than Al; Cs is in the 6th period."))

q(16, "General Principles and Processes of Isolation of Elements",
  p("Match the ores (column A) with the metals (column B) :",
    '<table><tr><th>(Column A) ores</th><th>(Column B) Metals</th></tr>'
    '<tr><td>(I) Siderite</td><td>(a) Zinc</td></tr>'
    '<tr><td>(II) Kaolinite</td><td>(b) Copper</td></tr>'
    '<tr><td>(III) Malachite</td><td>(c) Iron</td></tr>'
    '<tr><td>(IV) Calamine</td><td>(d) Aluminium</td></tr></table>'),
  opts("(I)-(c); (II)-(d); (III)-(b); (IV)-(a)", "(I)-(a); (II)-(b); (III)-(c); (IV)-(d)",
       "(I)-(b); (II)-(c); (III)-(d); (IV)-(a)", "(I)-(c); (II)-(d); (III)-(a); (IV)-(b)"),
  ["A"],
  p(r"Siderite \(\Rightarrow\) \(\mathrm{FeCO_3}\)",
    r"kaolinite \(\Rightarrow\) \(\mathrm{Al_2(OH)_4\,Si_2O_5}\)",
    r"Malachite \(\Rightarrow\) \(\mathrm{CuO_3.\,Cu(OH)_2}\)",
    r"Calamine \(\Rightarrow\) \(\mathrm{ZnCO_3}\)"))

at(21)

q(17, "Surface Chemistry",
  p("An example of solid sol is :"),
  opts("Butter", "Hair cream", "Gem stones", "Paint"),
  ["C"],
  p(r"Butter \(\Rightarrow\) GEL",
    r"Hair cream \(\Rightarrow\) Emulsion",
    r"Gem stone \(\Rightarrow\) solid sol",
    r"Paints \(\Rightarrow\) Sol"))

q(18, "Hydrogen",
  p("NaH is an example of :"),
  opts("metallic hydride", "saline hydride", "electron-rich hydride", "molecular hydride"),
  ["B"],
  p("NaH is saline hydride"))

q(19, "Equilibrium",
  p("Consider the reaction",
    r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)",
    r"The equilibrium constant of the above reaction is \(K_p\). If pure ammonia is left to dissociate, the partial pressure of ammonia at equilibrium is given by (Assume that \(P_{NH_3} \ll P_{total}\) at equilibrium)"),
  opts(r"\(\frac{3^{3/2} K^{1/2} P^2}{4}\)", r"\(\frac{K_p^{1/2} P^2}{4}\)",
       r"\(\frac{3^{3/2} K_p^{1/2} P^2}{16}\)", r"\(\frac{K_p^{1/2} P^2}{16}\)"),
  ["C"],
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)",
    r"\(K_p = \frac{P_{NH_3}^2}{P_{N_2} \times P_{H_2}^3}\)",
    r"\(K_p = \frac{P_{NH_3}^2}{\left(\frac{P}{4}\right)\left(\frac{3P}{4}\right)^3}\)",
    r"\(P_{NH_3}^2 = K_p \left(\frac{P}{4}\right)\left(\frac{3P}{4}\right)^3\)",
    r"\(P_{NH_3} = \frac{K_p^{1/2} P^2 3^{3/2}}{16}\)"))

q(20, "Chemistry in Everyday Life",
  p("The correct match between item (I) and item (II) is :",
    '<table><tr><th>Item-I</th><th>Item-II</th></tr>'
    '<tr><td>(A) Norethindrone</td><td>(P) Anti-biotic</td></tr>'
    '<tr><td>(B) Ofloxacin</td><td>(Q) Anti-fertility</td></tr>'
    '<tr><td>(C) Equanil</td><td>(R) Hypertension</td></tr>'
    '<tr><td></td><td>(S) Analgesics</td></tr></table>'),
  opts(r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(R)",
       r"(A)\(\rightarrow\)(R); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(S)",
       r"(A)\(\rightarrow\)(Q); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(R)",
       r"(A)\(\rightarrow\)(Q); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(S)"),
  ["C"],
  p(r"(A) Norethindrone \(\rightarrow\) (Q) antifertility",
    r"(B) Ofloxacin \(\rightarrow\) (P) antibiotic",
    r"(C) Equanil \(\rightarrow\) (R) Hyper tension"))

at(22)

q(21, "Alcohols, Phenols and Ethers",
  p("The major product of the following reaction is :",
    img(21, 22, (480, 135, 740, 312),
        "Reaction: 4-hydroxybenzenesulfonic acid, a benzene ring with OH at the top and SO3H at the bottom, with excess Br2")),
  opts(img(21, 22, (215, 318, 420, 495),
           "Phenol ring with OH at the top and Br atoms at both meta positions and at the position para to OH"),
       img(21, 22, (648, 318, 820, 495),
           "Phenol ring with OH at the top, Br at both ortho positions and Br at the para position (2,4,6-tribromophenol)"),
       img(21, 22, (215, 497, 350, 675),
           "Benzene ring with OH at the top, one Br ortho to OH, and SO3H at the bottom"),
       img(21, 22, (648, 492, 820, 675),
           "Benzene ring with OH at the top, Br at both ortho positions, and SO3H at the bottom")),
  ["B"],
  p(r"Due to activating nature of phenol it get tribrominated (even \(-\)COOH and \(-\mathrm{SO_3H}\) can be replaced by IPSO attack)",
    img(21, 22, (215, 750, 600, 935),
        "Reaction scheme: 4-hydroxybenzenesulfonic acid with excess Br2 gives 2,4,6-tribromophenol (OH at the top, Br at both ortho positions and at the para position)")))

q(22, "The Solid State",
  p(r"A solid having density of \(9 \times 10^3\) kg m\(^{-3}\) forms face centred cubic crystals of edge length \(200\sqrt{2}\) pm. What is the molar mass of the solid?",
    r"[Avogadro constant \(\cong 6 \times 10^{23}\) mol\(^{-1}\), \(\pi \cong 3\)]"),
  opts(r"0.0305 kg mol\(^{-1}\)", r"0.4320 kg mol\(^{-1}\)", r"0.0216 kg mol\(^{-1}\)", r"0.0432 kg mol\(^{-1}\)"),
  ["A"],
  p(r"\(d = \frac{N \times M}{N_A \times a^3}\)",
    r"\(9 \times 10^3 = \frac{4 \times M}{6 \times 10^{23} \times (200\sqrt{2} \times 10^{-12})^3}\)",
    r"\(M = 0.0305\) kg/mol"))

q(23, THERMO,
  p(r"For the chemical reaction \(\mathrm{X \rightleftharpoons Y}\), the standard reaction Gibbs energy depends on temperature T (in K) as",
    r"\(\Delta_rG^\circ\) (in kJ mol\(^{-1}\)) = \(120 - \frac{3}{8}T\).",
    "The major component of the reaction mixture at T is :"),
  opts("Y if T = 300 K", "Y if T = 280 K", "X if T = 350 K", "X if T = 315 K"),
  ["D"],
  p(r"\(\Delta G^\circ = 120 - \frac{3}{8}T\)",
    r"for non spontaneous reaction \(\Delta G^\circ \gt 0\)",
    r"\(120 - \frac{3}{8}T \gt 0\)",
    r"\(120 \gt \frac{3}{8}T\)",
    r"\(T \lt \frac{120 \times 8}{3}\)",
    r"\(T \lt 320\) K \(\rightarrow\) x is major product"))

at(23)

q(24, HAL,
  p("The major product of the following reaction is :",
    img(24, 23, (480, 455, 740, 598),
        "Reaction: 5-chlorocyclohex-3-en-1-one, a six-membered ring with C=O at the bottom, a C=C double bond and Cl on the carbon next to the double bond; reagents (i) HBr, (ii) alc. KOH")),
  opts(img(24, 23, (215, 602, 340, 745),
           "Six-membered ring with C=O, a C=C double bond and Cl on the carbon next to the double bond (the starting compound)"),
       img(24, 23, (430, 602, 580, 745),
           "The same ring with OH in place of Cl"),
       img(24, 23, (648, 618, 790, 745),
           "Phenol: a benzene ring with an OH group"),
       img(24, 23, (865, 590, 990, 745),
           "Six-membered ring with C=O and a C=C double bond bearing Cl on the double bond carbon")),
  ["C"],
  p(img(24, 23, (180, 780, 1010, 1105),
        "Reaction scheme: the chloro-enone with HBr gives the chloro-bromo-cyclohexanone; with alc. KOH it loses HBr to give the chloro-enone again; with further alc. KOH it gives cyclohexa-2,4-dienone, which by tautomerism gives phenol")))

q(25, "Structure of Atom",
  p("Heat treatment of muscular pain involves radiation of wavelength of about 900 nm. Which spectral line of H-atom is suitable for this purpose ?",
    r"[\(R_H = 1 \times 10^5\) cm\(^{-1}\), \(h = 6.6 \times 10^{-34}\) Js, \(c = 3 \times 10^8\) ms\(^{-1}\)]"),
  opts(r"Balmer, \(\infty \rightarrow 2\)", r"Paschen, \(5 \rightarrow 3\)", r"Paschen, \(\infty \rightarrow 3\)", r"Lyman, \(\infty \rightarrow 1\)"),
  ["C"],
  p(r"\(\frac{1}{\lambda} = R_H Z^2 \left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(= 10^5 \times (1)^2 \left[\frac{1}{3^2} - \frac{1}{\infty^2}\right]\)",
    r"\(\lambda = 900\) nm"))

at(24)

q(26, GOC,
  p("The correct match between items I and II is :",
    '<table><tr><th>Item-I (Mixture)</th><th>Item-II (Seperation method)</th></tr>'
    '<tr><td>(A) H<sub>2</sub>O : Sugar</td><td>(P) Sublimation</td></tr>'
    '<tr><td>(B) H<sub>2</sub>O : Aniline</td><td>(Q) Recrystallization</td></tr>'
    '<tr><td>(C) H<sub>2</sub>O : Toluene</td><td>(R) Steam distillation</td></tr>'
    '<tr><td></td><td>(S) Differential extraction</td></tr></table>'),
  opts(r"A\(\rightarrow\)(R); (B)\(\rightarrow\)(P); (C)\(\rightarrow\)(S)",
       r"A\(\rightarrow\)(Q); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(S)",
       r"A\(\rightarrow\)(Q); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(P)",
       r"A\(\rightarrow\)(S); (B)\(\rightarrow\)(R); (C)\(\rightarrow\)(P)"),
  ["B"],
  p(r"\(\mathrm{H_2O}\) &ndash; Sugar \(\rightarrow\) (Q) Recrystallisation",
    r"\(\mathrm{H_2O}\) &ndash; Aniline \(\rightarrow\) (R) Steam Distillation",
    r"\(\mathrm{H_2O}\) &ndash; Toluene \(\rightarrow\) (S) Differential Extraction"))

q(27, "Solutions",
  p("The freezing point of a diluted milk sample is found to be \\(-0.2^\\circ\\)C, while it should have been \\(-0.5^\\circ\\)C for pure milk. How much water has been added to pure milk to make the diluted sample?"),
  opts("1 cup of water to 2 cups of pure milk", "2 cups of water to 3 cups of pure milk",
       "3 cups of water to 2 cups of pure milk", "1 cup of water to 3 cups of pure milk"),
  ["C"],
  p(r"\(\Delta T_f = K_f m\)",
    r"\(0.5 = K_f \times m_1\)",
    r"\(0.2 = K_f \times m_2\)",
    r"\(\frac{5}{2} = \frac{m_1}{m_2} = \frac{W_{A_2}}{W_{A_1}}\)",
    "Therefore 3 cups of water is added in 2 cups of pure milk"))

q(28, "Polymers",
  p("The polymer obtained from the following reaction is :",
    img(28, 24, (390, 890, 840, 955),
        "Reaction: 6-aminohexanoic acid, HOOC-(CH2)5-NH2 drawn as a zigzag chain, with (i) NaNO2/H3O+, (ii) polymerisation")),
  opts(img(28, 24, (220, 950, 395, 1042),
           "Repeating unit in brackets, subscript n: C(=O)-(CH2)4-N(H), with C=O at the left end and NH at the right end"),
       img(28, 24, (650, 953, 895, 1042),
           "Repeating unit in brackets, subscript n: HN-C(=O)-(CH2)4-C(=O)-N(H)"),
       img(28, 24, (220, 1043, 395, 1140),
           "Repeating unit in brackets, subscript n: O-C(=O)-(CH2)4-O"),
       img(28, 24, (655, 1043, 830, 1140),
           "Repeating unit in brackets, subscript n: O-(CH2)4-C(=O)")),
  ["D"],
  p(img(28, 24, (180, 1160, 810, 1410),
        "Reaction scheme: the amino acid HOOC-(CH2)5-NH2 with NaNO2/H3O+ gives the hydroxy acid HOOC-(CH2)5-OH; polymerisation gives the polyester with repeating unit O-(CH2)4-C(=O), written either as [O-(CH2)4-C(=O)]n or [C(=O)-(CH2)4-O]n")))

at(25)

q(29, GOC,
  p("An organic compound is estimated through Duma's method and was found to evolve 6 moles of \\(\\mathrm{CO_2}\\). 4 moles of \\(\\mathrm{H_2O}\\) and 1 mole of nitrogen gas. The formula of the compound is :"),
  opts(r"\(\mathrm{C_6H_8N}\)", r"\(\mathrm{C_6H_8N_2}\)", r"\(\mathrm{C_{12}H_8N}\)", r"\(\mathrm{C_{12}H_8N_2}\)"),
  ["B"],
  p(r"Organic compound \(\xrightarrow{\text{DUMA method}}\) 6 mole \(\mathrm{CO_2}\) (6C) + 4 mole of \(\mathrm{H_2O}\) (8H) + 1 mole of \(\mathrm{N_2}\) (2N)",
    r"\(\mathrm{(C_6H_8N_2)}\)"))

q(30, THERMO,
  p("Two blocks of the same metal having same mass and at temperature \\(T_1\\) and \\(T_2\\), respectively, are brought in contact with each other and allowed to attain thermal equilibrium at constant pressure. The change in entropy, \\(\\Delta S\\), for this process is :"),
  opts(r"\(2C_p \ln\left[\frac{(T_1+T_2)^{\frac{1}{2}}}{T_1T_2}\right]\)",
       r"\(2C_p \ln\left[\frac{(T_1+T_2)}{2T_1T_2}\right]\)",
       r"\(C_p \ln\left[\frac{(T_1+T_2)^2}{4T_1T_2}\right]\)",
       r"\(2C_p \ln\left[\frac{(T_1+T_2)}{4T_1T_2}\right]\)"),
  ["C"],
  p(r"\(\Delta S_T = C_p\int_{T_1}^{T_f} \frac{dT}{T} + C_p\int_{T_2}^{T_f} \frac{dT}{T}\)",
    r"\(= C_p \ln \frac{T_f^2}{T_1T_2}\)  \(\{T_f = \frac{T_1+T_2}{2}\}\)",
    r"\(= C_p \ln \frac{(T_1+T_2)^2}{4T_1T_2}\)"))

paper.save()
