"""8 Apr 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s2-che")
q, img, at = paper.q, paper.img, paper.at

BASIC = "Some Basic Concepts of Chemistry"
GOC = "Organic Chemistry: Some Basic Principles and Techniques"
BOND = "Chemical Bonding and Molecular Structure"
HC = "Hydrocarbons"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
COORD = "Coordination Compounds"
BIO = "Biomolecules"

at(12)

q(1, BASIC,
  p(r"0.27 g of a long chain fatty acid was dissolved in 100 cm\(^3\) of hexane, 10 mL of this solution was added dropwise to the surface of water in a round watch glass. Hexane evaporates and a monolayer is formed. The distance from edge to centre of the watch glass is 10 cm. What is the height of the monolayer ? [Density of fatty acid = 0.9 g cm\(^{-3}\), \(\pi\) = 3]"),
  opts(r"\(10^{-2}\) m", r"\(10^{-4}\) m", r"\(10^{-8}\) m", r"\(10^{-6}\) m"),
  ["D"],
  p("In 100 ml, mass of fatty acid = 0.27 g",
    r"1 ml contains \(\frac{0.27}{100}\) g",
    r"10 ml contains \(\frac{0.27}{100} \times 10 = 0.027\) g",
    r"\(d = \frac{m}{v}\), so \(d \times v = m\)",
    r"\(0.9\ \left(\frac{\text{g}}{\text{cm}^3}\right) \times \text{area} \times \text{height} = 0.027\) g, where Area = \(\pi r^2 = 3(10)^2\)",
    r"\(0.9 \times (3) \times (10)^2 \times h = 0.027\)",
    r"\(h = 10^{-4}\) cm",
    r"\(h = 10^{-6}\) m"))

q(2, "Thermodynamics",
  p(r"5 moles of an ideal gas at 100 K are allowed to undergo reversible compression till its temperature becomes 200 K. If \(C_V = 28\ \text{J K}^{-1}\ \text{mol}^{-1}\), calculate \(\Delta U\) and \(\Delta pV\)"),
  opts(r"\(\Delta U = 14\) J; \(\Delta(pV) = 0.8\) J", r"\(\Delta U = 14\) kJ; \(\Delta(pV) = 4\) kJ",
       r"\(\Delta U = 14\) kJ; \(\Delta(pV) = 18\) J", r"\(\Delta U = 2.8\) kJ; \(\Delta(pV) = 0.8\) kJ"),
  ["B"],
  p(r"\(\Delta U = nC_V \Delta T = 5(28)(100)\) J \(= 14000\) J \(= 14\) kJ",
    r"\(\Delta PV = P_2V_2 - P_1V_1 = nRT_2 - nRT_1 = nR(T_2 - T_1)\)",
    r"\(= 5(8)(100) = 4000\) J \(= 4\) kJ"))

at(13)

q(3, COORD,
  p(r"The calculated spin-only magnetic moments (BM) of the anionic and cationic species of \(\mathrm{[Fe(H_2O)_6]_2[Fe(CN)_6]}\), respectively, are"),
  opts("2.84 and 5.92", "0 and 5.92", "0 and 4.9", "4.9 and 0"),
  ["C"],
  p(r"Compound is \(\mathrm{[Fe(H_2O)_6]_2\,[Fe(CN)_6]}\)",
    r"Cation is \(\mathrm{[Fe(H_2O)_6]^{+2}}\)",
    r"Anion is \(\mathrm{[Fe(CN)_6]^{-4}}\)",
    r"Configuration of \(\mathrm{Fe^{+2}}\) = (Ar) \(3d^6\)",
    img(3, 13, (180, 340, 500, 500),
        "Orbital box diagram of Fe2+ 3d6: first box has paired arrows, other four boxes one up arrow each. Beside it, for H2O (weak field ligand) the d orbitals split into eg (two orbitals, one electron each) above and t2g (three orbitals, one pair and two single electrons) below"),
    r"For \(\mathrm{H_2O}\) weak field ligand: 4 unpaired \(e^-\), \(\therefore\ \mu = \sqrt{4(4+2)} = 4.9\) B.M.",
    r"For \(\mathrm{CN^-}\) and F ligand:",
    img(3, 13, (364, 535, 500, 600),
        "Crystal field splitting for a strong field ligand: eg orbitals empty above, and all three t2g orbitals filled with paired electrons below"),
    r"No unpaired \(e^-\), \(\mu = 0\)"),
  key="Verified on review (printed key: option 4)",
  note="The source printed 'of [Fe(H2O)6]2 and [Fe(CN)6]'; the stray 'and' is removed, since the species belong to the one salt [Fe(H2O)6]2[Fe(CN)6], as the solution says. The anion [Fe(CN)6]4- (low-spin d6) has μ = 0 and the cation [Fe(H2O)6]2+ (high-spin d6, 4 unpaired) has μ = 4.9 BM, so 'anionic and cationic, respectively' is 0 and 4.9, option 3; the printed key (4.9 and 0) has them in cation-anion order.")

q(4, COORD,
  p("The compound that inhibits the growth of tumors is -"),
  opts(r"cis-\(\mathrm{[Pd(Cl)_2(NH_3)_2]}\)", r"trans-\(\mathrm{[Pd(Cl)_2(NH_3)_2]}\)",
       r"cis-\(\mathrm{[Pt(Cl)_2(NH_3)_2]}\)", r"trans-\(\mathrm{[Pt(Cl)_2(NH_3)_2]}\)"),
  ["C"],
  p("cis platin is used to inhibit growth of tumor"))

q(5, GOC,
  p("Which of the following compounds will show the maximum 'enol' content ?"),
  opts(r"\(\mathrm{CH_3COCH_3}\)", r"\(\mathrm{CH_3COCH_2COOC_2H_5}\)",
       r"\(\mathrm{CH_3COCH_2COCH_3}\)", r"\(\mathrm{CH_3COCH_2CONH_2}\)"),
  ["C"],
  p(r"\(\beta\)-Dicarbonyl compound", r"\(\beta\)-Diketone", "Extended conjugation and intramolecular H-bonding in enolic form"))

q(6, HC,
  p("Which one of the following alkenes when treated with HCl yields majorly an anti Markovnikov product ?"),
  opts(r"\(\mathrm{CH_3O{-}CH{=}CH_2}\)", r"\(\mathrm{H_2N{-}CH{=}CH_2}\)",
       r"\(\mathrm{F_3C{-}CH{=}CH_2}\)", r"\(\mathrm{Cl{-}CH{=}CH_2}\)"),
  ["C"],
  p(img(6, 13, (170, 1225, 360, 1300),
        "A carbon bearing three F atoms bonded to CH=CH2, with an arrow showing the CF3 group pulling electrons from the double bond"),
    r"\(-\mathrm{CF_3} \rightarrow -I\) effect (written as \(-H\) effect in the source)",
    r"Most \(e^-\) withdrawing group"))

at(14)

q(7, ALD,
  p("The major product of the following reaction is -",
    img(7, 14, (520, 130, 690, 263),
        "Reaction: benzene ring with CH3 at the top and Cl at the bottom (para), arrow with conditions (1) Cl2/hv, (2) H2O, heat")),
  opts(img(7, 14, (205, 262, 300, 400), "Benzene ring with CHO at the top and Cl at the bottom (para)"),
       img(7, 14, (430, 262, 525, 400), "Benzene ring with CHCl2 at the top and Cl at the bottom (para)"),
       img(7, 14, (640, 262, 740, 400), "Benzene ring with CH2OH at the top and Cl at the bottom (para)"),
       img(7, 14, (850, 262, 945, 400), "Benzene ring with CO2H at the top and Cl at the bottom (para)")),
  ["A"],
  p(img(7, 14, (170, 465, 640, 800),
        "Reaction scheme: p-chlorotoluene with Cl2/hv gives p-chlorobenzal chloride (CHCl2); with H2O/heat this gives the gem-diol CH(OH)2, which loses water to give p-chlorobenzaldehyde (CHO)")),
)

q(8, "The Solid State",
  p("Consider the bcc unit cells of the solids 1 and 2 with the position of atoms as shown below. The radius of atom B is twice that of atom A. The unit cell edge length is 50% more in solid 2 than in 1. What is the approximate packing efficiency in solid 2 ?",
    img(8, 14, (400, 890, 830, 1105),
        "Two cubic unit cells. Solid 1: atom A at each of the eight corners and one A at the centre of the cube. Solid 2: atom A at each of the eight corners and one larger atom B at the centre")),
  opts("75%", "90%", "45%", "65%"),
  ["B"],
  p(r"\(r_B = 2r_A\), \(a_2 = 1.5a_1\)",
    r"\(4r_A = \sqrt{3}a_1\), \(a_1 = \frac{4r_A}{\sqrt{3}}\)",
    r"\(a_2 = 1.5\,a_1 = \frac{3}{2}\cdot\frac{4r_A}{\sqrt{3}}\)",
    r"\(a_2 = 2\sqrt{3}\,r_A\)",
    r"\(PE_2 = \frac{\left(\frac{4}{3}\pi r_A^3 \times 1\right) + \left(\frac{4}{3}\pi r_B^3 \times 1\right)}{a_2^3}\)",
    r"\(= \frac{\frac{4}{3}\pi r_A^3 + \frac{4}{3}\pi (2r_A)^3}{(2\sqrt{3}r_A)^3}\)",
    r"\(= \frac{\frac{4}{3}\pi r_A^3 \times 9}{8 \times 3\sqrt{3}\, r_A^3} = \frac{\pi}{2\sqrt{3}} = 90.64\%\)",
    r"\(= 90\%\)"))

at(15)

q(9, "Structure of Atom",
  p(r"If p is the momentum of the fastest electron ejected from a metal surface after the irradiation of light having wavelength \(\lambda\), then for 1.5 p momentum of the photoelectron, the wavelength of the light should be (Assume kinetic energy of ejected photoelectron to be very high in comparison to work function)"),
  opts(r"\(\frac{4}{9}\lambda\)", r"\(\frac{2}{3}\lambda\)", r"\(\frac{3}{4}\lambda\)", r"\(\frac{1}{2}\lambda\)"),
  ["A"],
  p(r"\(E = \phi + KE\)", r"\(E = KE\)",
    r"\(\frac{hc}{\lambda} = \frac{1}{2}mv^2\left(\frac{m}{m}\right) = \frac{P^2}{2m}\)",
    r"\(p^2 \propto \frac{1}{\lambda}\)",
    r"\(\left(\frac{P_2}{P_1}\right)^2 = \frac{\lambda_1}{\lambda_2}\)",
    r"\(\left(\frac{1.5P_1}{P_1}\right)^2 = \frac{\lambda_1}{\lambda_2}\)",
    r"\(\left(\frac{3}{2}\right)^2 = \frac{\lambda_1}{\lambda_2}\)",
    r"\(\frac{9}{4} = \frac{\lambda_1}{\lambda_2}\)",
    r"\(\lambda_2 = \frac{4}{9}\lambda_1\)"))

at(16)

q(10, ALD,
  p("The major product of the following reaction is -",
    img(10, 16, (170, 135, 610, 230),
        "Reaction: a benzene ring with an isopropyl group (meta position) and a CH2-C(=O)-CH2CH2-Cl side chain; arrow with conditions (1) tBuOK, (2) conc. H2SO4, heat")),
  opts(img(10, 16, (218, 245, 445, 350),
           "Tetralin skeleton (benzene fused to a six-membered ring) with a ketone C=O in the saturated ring next to the ring-fusion CH2, and an isopropyl group on the benzene ring"),
       img(10, 16, (725, 225, 900, 350),
           "Indane skeleton (benzene fused to a five-membered ring) with a ketone, a methyl group on the carbon next to the ketone, and an isopropyl group on the benzene ring"),
       img(10, 16, (218, 352, 445, 460),
           "Indane skeleton (benzene fused to a five-membered ring) with a ketone, a methyl group on the carbon next to the ketone, and an isopropyl group on the benzene ring, drawn at the other position from option 2"),
       img(10, 16, (725, 345, 900, 475),
           "Tetralin skeleton with a ketone in the saturated ring and an isopropyl group on the benzene ring, drawn at the other position from option 1")),
  ["A"],
  p(img(10, 16, (170, 515, 830, 1070),
        "Reaction scheme: the chloro ketone with tBuOK (E2 mechanism, strong base) gives the vinyl ketone (loss of HCl); with H+/heat the carbonyl is protonated and the ring closes onto the benzene ring (cyclisation) to give a cyclic carbocation, which loses H+ to give the enol; tautomerism of the enol gives the tetralone with isopropyl group on the benzene ring")))

q(11, "General Principles and Processes of Isolation of Elements",
  p("The Mond process is used for the -"),
  opts("purification of Ni", "extraction of Zn", "extraction of Mo", "purification of Zr and Ti"),
  ["A"],
  p("Mond process is used for Ni",
    r"\(\underset{\text{impure}}{\mathrm{Ni}} + 4\mathrm{CO} \xrightarrow{330-350\ \mathrm{K}} \mathrm{Ni(CO)_4} \xrightarrow{450-470\ \mathrm{K}} \underset{\text{pure}}{\mathrm{Ni}} + 4\mathrm{CO}\uparrow\)"))

at(17)

q(12, "Solutions",
  p(r"For the solution of the gases w, x, y and z in water at 298 K, the Henry law constants (\(K_H\)) are 0.5, 2, 35 and 40 kbar, respectively. The correct plot for the given data is -"),
  opts(img(12, 17, (214, 165, 470, 335),
           "Graph of partial pressure against mole fraction of water, with four lines starting at different heights on the axis and all sloping slightly downward: z highest, then y, then x, with w lowest near the axis. The x line falls more steeply than the others"),
       img(12, 17, (725, 165, 985, 335),
           "Graph of partial pressure against mole fraction of water, with four lines sloping downward from different starting heights: z highest and steepest, then y, then x, then w lowest and flattest"),
       img(12, 17, (214, 335, 470, 520),
           "Graph of partial pressure against mole fraction of water, with four lines sloping upward from different starting heights: z highest and steepest, then y, then x, then w lowest"),
       img(12, 17, (725, 335, 985, 520),
           "Graph of partial pressure against mole fraction of water, with four lines sloping upward from different starting heights: z and y highest, x and w lower, w lowest")),
  ["B"],
  p(r"\(k_H = \frac{p_g}{x_g}\) = bar",
    r"\(p_g = k_H x_g = k_H(1 - x_w) = k_H - k_H x_w = -k_H x_w + k_H\)",
    r"\(y = -mx + c\)",
    img(12, 17, (190, 715, 590, 870),
        "Two straight lines with negative slope on the same axes, with the steeper line labelled 'Higher slope = higher KH' and the shallower line labelled 'Lower slope = Lower KH'; angle theta marked at the x-axis for each"),
    r"\(k_{H_z} > k_{H_y} > k_{H_x} > k_{H_w}\)"))

q(13, "Classification of Elements and Periodicity in Properties",
  p("The IUPAC symbol for the element with atomic number 119 would be -"),
  opts("uue", "une", "uun", "unh"),
  ["A"],
  p("z = 119 is ununennium", r"\(\therefore\) uue"))

q(14, "Polymers",
  p("The structure of Nylon-6 is ?"),
  opts(img(14, 17, (215, 1165, 410, 1250),
           "Polymer repeat unit in square brackets with subscript n: (CH2)6 joined to C(=O) which is joined to NH, written as (CH2)6-C(=O)-NH"),
       img(14, 17, (725, 1165, 930, 1250),
           "Polymer repeat unit in square brackets with subscript n: (CH2)4 joined to C(=O) which is joined to NH, written as (CH2)4-C(=O)-NH"),
       img(14, 17, (215, 1255, 410, 1335),
           "Polymer repeat unit in square brackets with subscript n: C(=O) joined to (CH2)6 which is joined to NH, written as C(=O)-(CH2)6-NH"),
       img(14, 17, (725, 1255, 930, 1335),
           "Polymer repeat unit in square brackets with subscript n: C(=O) joined to (CH2)5 which is joined to NH, written as C(=O)-(CH2)5-NH")),
  ["D"],
  p(img(14, 18, (180, 165, 600, 305),
        "Caprolactam (six-membered ring lactam with C=O and N-H) converts by ring-opening polymerisation to Nylon-6, the repeat unit C(=O)-(CH2)5-NH in square brackets with subscript n")))

at(18)

q(15, BOND,
  p(r"The ion that has \(sp^3d^2\) hybridization for the central atom is -"),
  opts(r"\(\mathrm{[ICl_4]^-}\)", r"\(\mathrm{[ICl_2]^-}\)", r"\(\mathrm{[BrF_2]^-}\)", r"\(\mathrm{[IF_6]^-}\)"),
  ["A"],
  p(r"\(\mathrm{ICl_4^-}\): \(sp^3d^2\), square planar geometry (iodine with four Cl atoms in a plane and two lone pairs above and below)"))

q(16, "Chemical Kinetics",
  p(r"For a reaction scheme \(\mathrm{A} \xrightarrow{k_1} \mathrm{B} \xrightarrow{k_2} \mathrm{C}\), if the rate of formation of B is set to be zero then the concentration of B is given by -"),
  opts(r"\((k_1 - k_2)\,[\mathrm{A}]\)", r"\(k_1k_2[\mathrm{A}]\)", r"\((k_1 + k_2)\,[\mathrm{A}]\)", r"\(\left(\frac{k_1}{k_2}\right)[\mathrm{A}]\)"),
  ["D"],
  p(r"\(\frac{d[\mathrm{B}]}{dt} = K_1[\mathrm{A}] - K_2[\mathrm{B}] = 0\)",
    r"\(K_1[\mathrm{A}] = K_2[\mathrm{B}]\)",
    r"\([\mathrm{B}] = \frac{K_1}{K_2}[\mathrm{A}]\)",
    r"\(\frac{d_A}{dt} = K_1[\mathrm{A}]\)",
    r"\(\frac{d_C}{dt} = K_2[\mathrm{B}]\)"))

q(17, "Equilibrium",
  p("For the following reactions, equilibrium constants are given -",
    r"\(\mathrm{S(s) + O_2(g) \rightleftharpoons SO_2(g)}\); \(K_1 = 10^{52}\)",
    r"\(\mathrm{2S(s) + 3O_2(g) \rightleftharpoons 2SO_3(g)}\); \(K_2 = 10^{129}\)",
    "The equilibrium constant for the reaction,",
    r"\(\mathrm{2SO_2(g) + O_2(g) \rightleftharpoons 2SO_3(g)}\) is"),
  opts(r"\(10^{154}\)", r"\(10^{181}\)", r"\(10^{25}\)", r"\(10^{77}\)"),
  ["C"],
  p(r"\(\mathrm{S + O_2 \rightleftharpoons SO_2}\); \(K_1 = 10^{52}\)",
    r"\(\mathrm{2S + 3O_2 \rightleftharpoons 2SO_3}\); \(K_2 = 10^{129}\)",
    r"\(\mathrm{2SO_2 + O_2 \rightleftharpoons 2SO_3}\); \(K_3 = ?\)",
    r"\(K_3 = K_1^{-2} \cdot K_2 = \frac{K_2}{K_1^2} = \frac{10^{129}}{10^{104}} = 10^{25}\)"))

at(19)

q(18, "The d- and f-Block Elements",
  p("The statement that is incorrect about the interstitial compounds is -"),
  opts("they are very hard", "they have metallic conductivity", "they have high melting points", "they are chemically reactive"),
  ["D"],
  p("Interstitial compounds are -", "(i) hard", "(ii) chemically inert", "(iv) high m.p.",
    "As interstitial compounds are chemically inert"))

q(19, ALD,
  p("The major product obtained in the following reaction is",
    img(19, 19, (660, 365, 930, 445),
        "Reaction: an open-chain keto-aldehyde OHC-CH(CH3)-CH2-CH2-CH2-C(=O)-CH3 drawn in zigzag form, with a CH3 branch on the carbon next to CHO, and the reagent NaOH with heat over the arrow")),
  opts(img(19, 19, (216, 485, 365, 605),
           "Cyclopentene ring with a quaternary carbon bearing a CH3 group and a CHO group, and the neighbouring double-bond carbon bearing a CH3 group"),
       img(19, 19, (725, 440, 865, 605),
           "Cyclopentene ring with a CH3 group on the carbon at the top, the double bond adjacent to it, and an acetyl group (C(=O)CH3) on the other double-bond carbon"),
       img(19, 19, (216, 610, 335, 765),
           "Cyclopentene ring with a CH3 group on the double-bond carbon at the top and an acetyl group (C(=O)CH3) on the sp3 carbon next to it"),
       img(19, 19, (725, 655, 865, 770),
           "Cyclopentene ring with a quaternary carbon bearing a CH3 group and a CHO group, and the neighbouring ring carbon bearing an exocyclic =CH2")),
  ["B"],
  p(img(19, 19, (190, 825, 660, 1105),
        "The keto-aldehyde CH3-C(=O)-CH2CH2CH2-CH(CH3)-CHO undergoes intramolecular aldol condensation to give a cyclopentene ring bearing an acetyl group on the double-bond carbon and a CH3 group on the next ring carbon, an alpha,beta-unsaturated carbonyl compound")),
  note="The solution calls this an 'inter molecular' aldol condensation; the ring formation is intramolecular. Printed as in the source.")

q(20, BASIC,
  p("The percentage composition of carbon by mole in methane is -"),
  opts("75%", "80%", "20%", "25%"),
  ["C"],
  p(r"% composition of C by mole in \(\mathrm{CH_4}\)", r"\(\%\ \mathrm{C} = \frac{1}{5} \times 100\)", r"\(= 20\%\)"))

at(20)

q(21, BOND,
  p(r"Among the following molecules /ions, \(\mathrm{C_2^{2-},\ N_2^{2-},\ O_2^{2-},\ O_2}\) which one is diamagnetic and has the shortest bond length"),
  opts(r"\(\mathrm{N_2^{2-}}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{C_2^{2-}}\)", r"\(\mathrm{O_2^{2-}}\)"),
  ["C"],
  p(r"\(\mathrm{O_2,\ N_2^{-2}}\) = paramagnetic",
    r"\(\mathrm{C_2^{-2}}\) and \(\mathrm{O_2^{-2}}\) = diamagnetic",
    r"\(\mathrm{C_2^{-2}}\) has B.O. = 3",
    r"\(\therefore\) diamagnetic and shortest bond length, species is \(\mathrm{C_2^{-2}}\)."))

q(22, HC,
  p("Polysubstitution is a major drawback in -"),
  opts("Reimer Tiemann reaction", "Friedel-Crafts acylation", "Friedel-Crafts alkylation", "Acetylation of aniline"),
  ["C"],
  p("Polysubstitution is a major drawback of Friedel-Crafts alkylation",
    r"\(-\mathrm{CH_3}\) group is a highly activating group",
    r"due to its \(+H\) effect"))

q(23, "Electrochemistry",
  p("Calculate the standard cell potential (in V) of the cell in which following reaction takes place -",
    r"\(\mathrm{Fe^{2+}(aq) + Ag^+(aq) \rightarrow Fe^{3+}(aq) + Ag(s)}\)",
    "Given that",
    r"\(E^\circ_{\mathrm{Ag^+/Ag}} = x\) V",
    r"\(E^\circ_{\mathrm{Fe^{2+}/Fe}} = y\) V",
    r"\(E^\circ_{\mathrm{Fe^{3+}/Fe}} = z\) V"),
  opts(r"\(x + 2y - 3z\)", r"\(x + y - z\)", r"\(x - y\)", r"\(x - z\)"),
  ["A"],
  p(r"\(E^\circ_{\mathrm{Ag^+/Ag}} = x\)",
    r"\(E^\circ_{\mathrm{Fe^{2+}/Fe}} = z\)",
    r"\(E^\circ_{\mathrm{Fe^{3+}/Fe}} = y\)",
    r"\(\mathrm{Fe^{2+} + Ag^+ \rightarrow Fe^{+3} + Ag}\)",
    r"\(E^\circ_{cell} = E^\circ_C - E^\circ_A\) (both as reduction potentials)",
    r"\(= E^\circ_{\mathrm{Ag^+/Ag}} - E^\circ_{\mathrm{Fe^{+3}/Fe^{+2}}}\)",
    r"\(= x - (3z - 2y)\)",
    r"\(= x + 2y - 3z\)",
    r"\(E_3 = \frac{\pm n_1E_1 \pm n_2E_2}{n_3} = \frac{3z - 2y}{1} = 3z - 2y\)"),
  note="The solution labels the Fe couples the other way round from the question (it takes Fe2+/Fe as z and Fe3+/Fe as y), but the final expression x + 2y - 3z is the same as with the question's labels.")

q(24, "The s-Block Elements",
  p(r"The covalent alkaline earth metal halide (X = Cl, Br, I) is"),
  opts(r"\(\mathrm{BeX_2}\)", r"\(\mathrm{SrX_2}\)", r"\(\mathrm{MgX_2}\)", r"\(\mathrm{CaX_2}\)"),
  ["A"],
  p("Halides of Be are covalent"))

at(21)

q(25, BOND,
  p(r"The correct statement about \(\mathrm{ICl_5}\) and \(\mathrm{ICl_4^-}\)"),
  opts("both are isostructural",
       r"\(\mathrm{ICl_5}\) is square pyramidal and \(\mathrm{ICl_4^-}\) is square planar",
       r"\(\mathrm{ICl_5}\) is trigonal bipyramidal and \(\mathrm{ICl_4^-}\) is tetrahedral",
       r"\(\mathrm{ICl_5}\) is square pyramidal and \(\mathrm{ICl_4^-}\) is tetrahedral"),
  ["B"],
  p(r"\(\mathrm{ICl_5}\) is \(sp^3d^2\), square pyramidal (iodine with five Cl atoms and one lone pair)",
    r"\(\mathrm{ICl_4^-}\) square planar, \(sp^3d^2\)"))

q(26, BIO,
  p("The major product in the following reaction is ?",
    img(26, 21, (480, 450, 740, 580),
        "Reaction: adenine (a purine with NH2 on the six-membered ring and N-H in the five-membered ring) plus CH3I, with base over the arrow")),
  opts(img(26, 21, (216, 600, 335, 750),
           "Adenine skeleton with a CH3 group on the nitrogen of the five-membered ring (replacing the N-H hydrogen) and NH2 unchanged"),
       img(26, 21, (470, 590, 590, 750),
           "Adenine skeleton with N-H retained in the five-membered ring and a CH3 group on a ring nitrogen of the six-membered ring, which carries a positive charge; NH2 unchanged"),
       img(26, 21, (735, 625, 880, 745),
           "Adenine skeleton with N-H retained in the five-membered ring and the amino group methylated to NHCH3"),
       img(26, 21, (955, 620, 1110, 750),
           "Adenine skeleton with N-H retained in the five-membered ring and a CH3 group on the ring nitrogen next to the amino-bearing carbon, which carries a positive charge")),
  ["A"],
  p(img(26, 21, (180, 820, 540, 985),
        "Reaction scheme: adenine with CH3I and base gives the product with CH3 on a ring nitrogen of the six-membered ring (positively charged) and N-H retained in the five-membered ring, as in option 2"),
    "Official answer according to NTA → 1"),
  status="BONUS",
  note="The source marks this question 'Bonus'. It also prints 'Official answer according to NTA: 1', but its own solution scheme shows the product of option 2.")

q(27, "Environmental Chemistry",
  p("The maximum prescribed concentration of copper in drinking water is -"),
  opts("5 ppm", "0.5 ppm", "3 ppm", "0.05"),
  ["C"],
  p("The prescribed conc. of Cu in drinking water is 3 ppm"))

q(28, BIO,
  p("Fructose and glucose can be distinguished by -"),
  opts("Fehling's test", "Seliwanoff's test", "Barfoed's test", "Benedict's test"),
  ["B"],
  p("Glucose and fructose can be distinguished by Seliwanoff's test. It is used to distinguish aldose and ketose groups."))

at(22)

q(29, "Amines",
  p("The major product obtained in the following reaction is -",
    img(29, 22, (480, 140, 740, 265),
        "Reaction: a benzene ring with NH2 on one carbon, an acetyl group (C(=O)CH3) on the adjacent carbon and CN on the next carbon; arrow with reagents (i) CHCl3/KOH, (ii) Pd/C/H2")),
  opts(img(29, 22, (216, 300, 380, 435),
           "Benzene ring with NHCH3 at the top, CH(OH)CH3 on the adjacent carbon, and CH (as printed) on the next carbon"),
       img(29, 22, (725, 295, 900, 440),
           "Benzene ring with NHCH3 at the top, CH(OH)CH3 on the adjacent carbon, and CH2NH2 on the next carbon"),
       img(29, 22, (216, 445, 380, 575),
           "Benzene ring with NHCHCl2 at the top, CH(OH)CH3 on the adjacent carbon, and CN on the next carbon"),
       img(29, 22, (725, 445, 880, 580),
           "Benzene ring with NHCH3 at the top, C(=O)CH3 on the adjacent carbon, and CN on the next carbon")),
  ["B"],
  p(img(29, 22, (185, 635, 610, 920),
        "Reaction scheme: the amino nitrile ketone with CHCl3, KOH (carbylamine reaction) gives the isocyanide (N≡C in place of NH2) with the ketone and CN retained; reduction with H2/Pd-C gives NH-CH3 on the ring, CH(OH)CH3 (ketone reduced to alcohol) and CH2-NH2 (nitrile reduced to amine)")),
  note="Option 1 as printed shows 'CH' on the ring carbon where the other options show a group; it appears to be a printing error for CN or CH2NH2. Kept as printed.")

q(30, "Hydrogen",
  p(r"The strength of 11.2 volume solution of \(\mathrm{H_2O_2}\) is : [Given that molar mass of H = 1 g mol\(^{-1}\) and O = 16 g mol\(^{-1}\)]"),
  opts("1.7%", "34%", "3.4%", "13.6%"),
  ["C"],
  p(r"11.2 vol. \(\mathrm{H_2O_2}\), m = ?",
    "Vol. strength = 11.2 M",
    r"\(11.2 = 11.2\,m\)",
    r"\(m = 1\)",
    r"1 mole \(\mathrm{H_2O_2}\) present in 1 L solution",
    "34 g in 1000 g solution",
    r"\(\%\ \frac{w}{w} = \frac{(g_m)\text{solute}}{(g_m)\text{solution}} \times 100\)",
    r"\(= \frac{34}{1000} \times 100 = 3.4\%\)"))

paper.save()
