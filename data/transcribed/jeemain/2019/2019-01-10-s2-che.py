"""10 Jan 2019 Shift 2, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s2-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PHENOL = "Alcohols, Phenols and Ethers"
HC = "Hydrocarbons"
AMINE = "Amines"
BIO = "Biomolecules"
PB = "The p-Block Elements"

at(16)

q(1, "Coordination Compounds",
  p("A reaction of cobalt (III) chloride and ethylenediamine in a 1 : 2 mole ratio generates two isomeric products A (violet coloured) and B (green coloured). A can show optical activity, but B is optically inactive. What type of isomers does A and B represent ?"),
  opts("Ionisation isomers", "Linkage isomers", "Coordination isomers", "Geometrical isomers"),
  ["D"],
  p(img(1, 16, (180, 625, 760, 1005),
        "Scheme: CoCl3 (1 mole) with ethylenediamine (2 mole) gives [Co(en)2Cl2]Cl. The cis form has the two Cl on adjacent positions and is optically active (it has a non-superimposable mirror image drawn beside it). The trans form has the two Cl on opposite positions with the en rings at the sides, and is optically inactive")))

q(2, PB,
  p(r"The pair that contains two P\(-\)H bonds in each of the oxoacids is :"),
  opts(r"\(\mathrm{H_3PO_2}\) and \(\mathrm{H_4P_2O_5}\)", r"\(\mathrm{H_4P_2O_5}\) and \(\mathrm{H_4P_2O_6}\)",
       r"\(\mathrm{H_4P_2O_5}\) and \(\mathrm{H_3PO_3}\)", r"\(\mathrm{H_3PO_3}\) and \(\mathrm{H_3PO_2}\)"),
  ["A"],
  p(img(2, 16, (180, 1170, 530, 1305),
        "Structures: H3PO2 is a P atom with one =O, one OH and two H. H4P2O5 is HO-P(=O)(H)-O-P(=O)(H)-OH, a P-O-P bridge with each P carrying one =O, one OH and one H"),
    "Both contain 2 p–H bonds."))

at(17)

q(3, "Redox Reactions",
  p(r"In the reaction of oxalate with permanganate in acidic medium, the number of electrons involved in producing one molecule of \(\mathrm{CO_2}\) is :"),
  opts("10", "2", "1", "5"),
  ["C"],
  p(r"\(2\mathrm{MnO_4^-} + 5\mathrm{C_2O_4^{2-}} + 16\mathrm{H^+} \longrightarrow 2\mathrm{Mn^{2+}} + 10\mathrm{CO_2} + 8\mathrm{H_2O}\)",
    r"The number of \(e^-\) involved in producing 10 mole of \(\mathrm{CO_2}\) is 10, so number of \(e^-\) involved in producing 1 mole of \(\mathrm{CO_2}\) will be 1."))

q(4, "Environmental Chemistry",
  p("The reaction that is NOT involved in the ozone layer depletion mechanism in the stratosphere is :"),
  opts(r"\(\dot{\mathrm{Cl}}\mathrm{O(g)} + \mathrm{O(g)} \rightarrow \dot{\mathrm{Cl}}\mathrm{(g)} + \mathrm{O_2(g)}\)",
       r"\(\mathrm{CF_2Cl_2(g)} \xrightarrow{\text{uv}} \dot{\mathrm{Cl}}\mathrm{(g)} + \dot{\mathrm{C}}\mathrm{F_2Cl(g)}\)",
       r"\(\mathrm{CH_4} + 2\mathrm{O_3} \rightarrow 3\mathrm{CH_2{=}O} + 3\mathrm{H_2O}\)",
       r"\(\mathrm{HOCl(g)} \xrightarrow{h\nu} \dot{\mathrm{O}}\mathrm{H(g)} + \dot{\mathrm{Cl}}\mathrm{(g)}\)"),
  ["C"],
  p(r"\(\dot{\mathrm{Cl}}\mathrm{O(g)} + \mathrm{O(g)} \longrightarrow \dot{\mathrm{Cl}}\mathrm{(g)} + \mathrm{O_2(g)}\)",
    r"\(\mathrm{CF_2Cl_2(g)} \xrightarrow{\text{uv}} \dot{\mathrm{Cl}}\mathrm{(g)} + \dot{\mathrm{C}}\mathrm{F_2Cl(g)}\)",
    r"\(\mathrm{HOCl(g)} \xrightarrow{h\nu} \dot{\mathrm{O}}\mathrm{H(g)} + \dot{\mathrm{Cl}}\mathrm{(g)}\)",
    "All the above three reaction are involved in the ozone layer deplection mechanism.",
    r"\(\mathrm{CH_4} + 2\mathrm{O_3} \longrightarrow 3\mathrm{CH_2{=}O} + 3\mathrm{H_2O}\) [not involved]"))

q(5, "Amines",
  p(r"An aromatic compound 'A' having molecular formula \(\mathrm{C_7H_6O_2}\) on treating with aqueous ammonia and heating forms compound 'B'. The compound 'B' on reaction with molecular bromine and potassium hydroxide provides compound 'C' having molecular formula \(\mathrm{C_6H_7N}\).. The structure of 'A' is :"),
  opts(img(5, 17, (185, 1095, 400, 1210), "Benzene ring with CHO and OH on opposite (para) carbons"),
       img(5, 17, (700, 1105, 900, 1210), "Benzoic acid: benzene ring with COOH"),
       img(5, 17, (185, 1210, 400, 1315), "Benzene ring with CHO and OH on adjacent (ortho) carbons"),
       img(5, 17, (700, 1215, 990, 1320), "Furan ring (five-membered, with O) bearing a CH=CH-CHO side chain on the carbon next to O")),
  ["B"],
  p(img(5, 18, (180, 170, 780, 590),
        "Scheme: benzoic acid (A, C7H6O2) with NH3 (aq.) and heating gives ammonium benzoate, which on heating with loss of H2O gives benzamide (B); benzamide with Br2/KOH (Hoffmann bromamide reaction) gives aniline (C, C6H7N)")))

at(18)

q(6, "Chemical Kinetics",
  p(r"For an elementary chemical reaction, \(\mathrm{A_2} \underset{K_{-1}}{\overset{K_1}{\rightleftharpoons}} 2\mathrm{A}\), the expression for \(\frac{d[A]}{dt}\) is"),
  opts(r"\(2K_1[\mathrm{A_2}] - K_{-1}[\mathrm{A}]^2\)", r"\(K_1[\mathrm{A_2}] - K_{-1}[\mathrm{A}]^2\)",
       r"\(K_1[\mathrm{A_2}] + K_{-1}[\mathrm{A}]^2\)", r"\(2K_1[\mathrm{A_2}] - 2K_{-1}[\mathrm{A}]^2\)"),
  ["D"],
  p(r"\(\frac{d[A]}{dt} = 2K_1[\mathrm{A_2}] - 2K_{-1}[\mathrm{A}]^2\)"))

q(7, "Electrochemistry",
  p("The electrolytes usually used in the electroplating of gold and silver, respectively are:"),
  opts(r"\([\mathrm{Au(CN)_2}]^-\) and \([\mathrm{Ag(CN)_2}]^-\)", r"\([\mathrm{Au(CN)_2}]^-\) and \([\mathrm{Ag(Cl_2)}]^-\)",
       r"\([\mathrm{Au(OH)_4}]^-\) and \([\mathrm{Ag(OH)_2}]^-\)", r"\([\mathrm{Au(NH_3)_2}]^+\) and \([\mathrm{Ag(CN)_2}]^-\)"),
  ["A"],
  p("Theoretical."))

q(8, "Hydrogen",
  p("Among the following reactions of hydrogen with halogens, the one that requires a catalyst is"),
  opts(r"\(\mathrm{H_2} + \mathrm{Br_2} \rightarrow 2\mathrm{HBr}\)", r"\(\mathrm{H_2} + \mathrm{Cl_2} \rightarrow 2\mathrm{HCl}\)",
       r"\(\mathrm{H_2} + \mathrm{F_2} \rightarrow 2\mathrm{HF}\)", r"\(\mathrm{H_2} + \mathrm{I_2} \rightarrow 2\mathrm{HI}\)"),
  ["D"],
  p(r"\(\mathrm{H_2} + \mathrm{I_2} \rightleftharpoons 2\mathrm{HI}\)",
    r"In this reaction catalyst is required because \(\mathrm{I_2}\) is a less reactive."))

at(19)

q(9, "Polymers",
  p("The major product of the following reaction is",
    img(9, 19, (180, 135, 600, 255),
        "Reactant: a benzene ring with OCOCH3 (acetate ester) on one carbon, OH on the adjacent carbon and OCH3 on the carbon para to the ester; reagents (i) dil. HCl/heat, (ii) (COOH)2 / polymerisation")),
  opts(img(9, 19, (215, 252, 450, 450), "Polymer repeat unit in brackets with n: ring bearing O-, O-CO-CO- linkage on adjacent carbons and an OH para to the first O"),
       img(9, 19, (735, 270, 985, 450), "Polymer repeat unit in brackets with n: ring bearing O- and O-CO-CO- linkage on adjacent carbons, and OCOCH3 on the ring"),
       img(9, 19, (215, 480, 465, 655), "Polymer repeat unit in brackets with n: ring bearing O- and O-CO-CO- linkage on adjacent carbons, and OH on the ring next to the ester O"),
       img(9, 19, (725, 450, 950, 655), "Polymer repeat unit in brackets with n: ring bearing O- and O-CO-CO- linkage on adjacent carbons, and OCH3 on the ring")),
  ["D"],
  p(img(9, 19, (180, 715, 790, 1095),
        "Scheme: the acetate ester with dil. HCl/heat (hydrolysis) gives the catechol with one OCH3 (two adjacent OH groups); with (COOH)2 by polymerisation it gives the polyester in brackets with n, with ester linkages O-CO-CO- between the two adjacent oxygens and OCH3 on the ring")))

q(10, HC,
  p("What is the IUPAC name of the following compound ?",
    img(10, 19, (180, 1160, 345, 1270),
        "Structure: CH3-CH=C(CH3)-CH(CH3)Br drawn in zigzag form: a C=C double bond with H and CH3 on one carbon, CH3 on the other carbon, which is joined to a carbon bearing H, CH3 and Br")),
  opts("4–Bromo-3-methylpent-2-ene", "3–Bromo 1, 2-dimethylbut-1-ene",
       "3–Bromo-3-methyl-1, 2-dimethylprop-1-ene", "2-Bromo-3-methylpent-3-ene"),
  ["A"],
  p(img(10, 20, (180, 165, 600, 335),
        "The same structure with carbons numbered 1 to 5 along the chain: C1 is CH3, C2 and C3 are the double bond carbons, C4 carries Br and C5 is CH3; the 3-methyl branch is on C3. Named 4-Bromo-3-methylpent-2-ene")))

at(20)

q(11, "The Solid State",
  p(r"A compound of formula \(\mathrm{A_2B_3}\) has the hcp lattice. Which atom forms the hcp lattice and what fraction of tetrahedral voids is occupied by the other atoms :"),
  opts(r"hcp lattice \(-\) A, \(\frac{1}{3}\) Tetrahedral voids-B", r"hcp lattice - B, \(\frac{1}{3}\) Tetrahedral voids -A",
       r"hcp lattice - A, \(\frac{2}{3}\) Tetrahedral voids -B", r"hcp lattice -B, \(\frac{2}{3}\) Tetrahedral voids-A"),
  ["B"],
  p("Total effective atoms in HCP unit cell = 6",
    "Total no. of tetrahedral voids = 12",
    r"If B is placed at HCP lattice points then \(\frac{1}{3}\) of tetrahedral voids will be occupied by A.",
    r"So the general formulae becomes \(\mathrm{A_2B_3}\)."))

q(12, "The s-Block Elements",
  p("Sodium metal on dissolution in liquid ammonia gives a deep blue solution due to the formation of :"),
  opts("ammoniated electrons", "sodamide", "sodium-ammonia complex", "sodium ion-ammonia complex"),
  ["A"],
  p(r"\(\mathrm{Na} + (x+y)\,\mathrm{NH_3} \longrightarrow \mathrm{Na^+(NH_3)_x} + e^-(\mathrm{NH_3})_y\)",
    "(ammoniated cation and ammoniated electron)",
    "Ammoniated electron is responsible for blue colour of the solution."))

q(13, BIO,
  p("Which of the following test cannot be used for identifying amino acids ?"),
  opts("Ninhydrin test", "Barfoed test", "Xanthoproteic test", "Biuret test"),
  ["B"],
  p("Ninhydrin, xantho proteic and biuret test is used for test of protein and amino acid but barfoed's test is used to detect the presence of monosaccharide (reducing).",
    r"Monosaccharide \(\xrightarrow[\text{Copper II Acetate (Barfoed reagent)}]{\text{ethanoic acid}}\) Red colour"))

at(21)

q(14, "Amines",
  p("What will be the major product in the following mononitration reaction ?",
    img(14, 21, (180, 145, 530, 275),
        "Reactant: N-phenylbenzamide (a benzene ring joined through NH to a C=O which is joined to a second benzene ring), with reagents HNO3 and conc. H2SO4")),
  opts(img(14, 21, (216, 275, 490, 430), "N-phenylbenzamide with NO2 on the para position of the ring attached to N"),
       img(14, 21, (725, 275, 985, 430), "N-phenylbenzamide with NO2 on the para position of the benzoyl ring (the ring attached to C=O)"),
       img(14, 21, (217, 430, 480, 570), "N-phenylbenzamide with NO2 on the meta position of the ring attached to N"),
       img(14, 21, (725, 430, 935, 570), "N-phenylbenzamide with NO2 on the ortho position of the benzoyl ring (the ring attached to C=O)")),
  ["A"],
  p(img(14, 21, (180, 610, 540, 905),
        "The N-phenylbenzamide with the N-attached ring circled and labelled 'More e- rich so E+ will attack here'; with HNO3 + H2SO4 it gives the product with NO2 para on the N-attached ring")))

q(15, "Coordination Compounds",
  p("The difference in the number of unpaired electrons of a metal ion in its high spin and low-spin octahedral complexes is two. The metal ion is"),
  opts(r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Ni^{2+}}\)", r"\(\mathrm{Co^{2+}}\)", r"\(\mathrm{Fe^{2+}}\)"),
  ["C"],
  p(img(15, 21, (180, 1035, 760, 1395),
        r"Orbital box diagrams for Co2+ = [Ar] 3d7 4s0 4p0: for a weak field ligand the 3d boxes hold 2 paired electrons and 3 single electrons, giving 3 unpaired electrons; for a strong field ligand one electron is promoted to 4d, the 3d boxes hold three paired sets and the 4d has one single electron, giving 1 unpaired electron")))

at(22)

q(16, "Structure of Atom",
  p(r"The ground state energy of hydrogen atom is \(-13.6\) eV. The energy of second excited state of \(\mathrm{He^+}\) ion in eV is :"),
  opts(r"\(-6.04\)", r"\(-54.4\)", r"\(-27.2\)", r"\(-3.4\)"),
  ["A"],
  p(r"\(E = -13.6\,\frac{z^2}{n^2}\) eV",
    r"\(\therefore E = -13.6 \times \frac{2^2}{3^2} = -6.04\) eV"))

q(17, "Structure of Atom",
  p(r"The 71\(^{\text{st}}\) electron of an element X with an atomic number of 71 enters into the orbital;"),
  opts("4f", "6s", "6p", "5d"),
  ["D"],
  p(r"Electronic configuration of element having atomic number 71 is [Xe] \(4f^{14}6s^2\,5d^1\)."))

q(18, PHENOL,
  p("The major product of the following reaction",
    img(18, 22, (235, 500, 500, 645),
        "Reactant: o-cresol, a benzene ring with CH3 and OH on adjacent carbons, with reagents (i) aq. NaOH, (ii) CH3I")),
  opts(img(18, 22, (215, 655, 375, 790), "Benzene ring with CH3 and OCH3 on adjacent carbons"),
       img(18, 22, (725, 640, 900, 800), "Benzene ring with OH, a CH3 on the adjacent carbon and a second CH3 on the carbon para to the OH"),
       img(18, 22, (215, 795, 340, 990), "Benzene ring with CH3 and OH on adjacent carbons and a second CH3 on the ring para to the first CH3"),
       img(18, 22, (725, 840, 880, 990), "Benzene ring with OH flanked by CH3 on both adjacent carbons (2,6-dimethylphenol)")),
  ["A"],
  p(img(18, 22, (180, 1065, 530, 1390),
        "Scheme: o-cresol with aq. NaOH (acid-base) gives the phenoxide; with CH3-I by nucleophilic substitution (Williamson synthesis) it gives 2-methylanisole, CH3 and OCH3 on adjacent ring carbons")),
  key="Verified on review (printed key: option 1)",
  note="The source figure has a stray, unbonded 'O2N' label beside the ring that no option or the solution carries; the figure is re-cropped to leave it out. o-Cresol with NaOH then CH3I undergoes Williamson O-methylation to 2-methylanisole, option 1 (options 2 to 4 are ring-methylated phenols).")

at(23)

q(19, ALD,
  p("The major product obtained in the following reaction is :",
    img(19, 23, (180, 133, 600, 280),
        "Reactant: a cyclopentanone ring joined through its carbon next to C=O to a chain CH2-C(=O)-CH2-CH2-CO2Et; reagent NaOEt, heat")),
  opts(img(19, 23, (215, 285, 480, 390), "Bicyclic: cyclopentane fused to a cyclopentenone, with C=C at the ring fusion, a C=O in the new ring, and a CH2CO2Et substituent on the carbon next to the double bond"),
       img(19, 23, (725, 268, 1015, 395), "Bicyclic: cyclopentane fused to a cyclopentenone with C=C at the ring fusion and CH2CO2Et on the ring carbon between the C=C and C=O"),
       img(19, 23, (215, 385, 480, 545), "Bicyclic: cyclopentane fused to a six-membered ring with C=C, a C=O, and CO2Et on the carbon at the end of the double bond"),
       img(19, 23, (725, 395, 960, 545), "Bicyclic: cyclopentane fused to a six-membered ring with C=C at the fusion, a C=O, and CO2Et on the sp3 carbon")),
  ["A"],
  p(img(19, 23, (180, 590, 600, 950),
        "Scheme: the keto ester with NaOEt base forms the carbanion next to the ester C(=O)OEt; intramolecular attack on the ring ketone gives the fused bicyclic compound with a CH2CO2Et side chain")))

q(20, "Electrochemistry",
  p(r"In the cell Pt(s)|H\(_2\)(g, 1 bar)|HCl(aq)|AgCl(s)|Ag(s)|Pt(s) the cell potential is 0.92 V when a \(10^{-6}\) molal HCl solution is used. The standard electrode potential of (AgCl/Ag,Cl\(^-\)) electrode is :",
    r"\(\left\{\text{Given, } \frac{2.303RT}{F} = 0.06\,\text{V at 298 K}\right\}\)"),
  opts("0.94 V", "0.40 V", "0.76 V", "0.20 V"),
  ["D"],
  p(r"\(\mathrm{H_{2(g)}} + 2\mathrm{AgCl_{(s)}} \longrightarrow 2\mathrm{Ag_{(s)}} + 2\mathrm{Cl^-_{(aq)}} + 2\mathrm{H^+_{(aq)}}\)",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.06}{2}\log\left[[\mathrm{H^+}]^2[\mathrm{Cl^-}]^2\right]\)",
    r"\(0.92 = 0 + E^\circ_{\mathrm{AgCl/Ag,Cl^-}} - \frac{0.06}{2}\log\left[(10^{-6})^2(10^{-6})^2\right]\)",
    r"\(0.92 + \frac{0.06}{2}\log 10^{-24} = E^\circ_{\mathrm{AgCl/Ag,Cl^-}}\)",
    r"\(E^\circ_{\mathrm{AgCl/Ag,Cl^-}} = 0.20\)"))

at(24)

q(21, PHENOL,
  p("Which is the most suitable reagent for the following transformation ?",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CH(OH){-}CH_3} \rightarrow \mathrm{CH_3{-}CH{=}CH{-}CH_2CO_2H}\)"),
  opts(r"alkaline \(\mathrm{KMnO_4}\)", r"Tollen's reagent", r"\(\mathrm{I_2}\)/NaOH", r"\(\mathrm{CrO_2Cl_2/CS_2}\)"),
  ["C"],
  p(r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CH(OH){-}CH_3} \xrightarrow{\mathrm{I_2/NaOH}} \mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CO{-}CH_3}\)",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CO{-}CH_3} \xrightarrow[\text{Iodoform Reaction}]{\mathrm{I_2/NaOH}} \mathrm{CH_3{-}CH{=}CH{-}CH_2{-}COO^-Na^+} + \mathrm{CHI_3}\)",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}COO^-Na^+} \xrightarrow{\mathrm{H^+}} \mathrm{CH_3{-}CH{=}CH{-}CH_2{-}COOH}\)"))

q(22, "Thermodynamics",
  p("The process with negative entropy change is"),
  opts(r"Dissociation of \(\mathrm{CaSO_4}\) (s) to CaO(s) and \(\mathrm{SO_3}\)(g)", "Dissolution of iodine in water",
       r"Synthesis of ammonia from \(\mathrm{N_2}\) and \(\mathrm{H_2}\)", "Sublimation of dry ice"),
  ["C"],
  p(r"\(\mathrm{N_{2(g)}} + \mathrm{H_{2(g)}} \rightleftharpoons 2\mathrm{NH_{3(g)}}\); \(\Delta n_g \lt 0\)",
    "entropy decreases in above reaction."))

q(23, "Solutions",
  p("Elevation in the boiling point for 1 molar solution of glucose is 2 K. The depression in the freezing point for 2 molal solution of glucose in the same solvent is 2 K. The relation between \\(K_b\\) and \\(K_f\\) is :"),
  opts(r"\(K_b = K_f\)", r"\(K_b = 0.5\,K_f\)", r"\(K_b = 1.5\,K_f\)", r"\(K_b = 2\,K_f\)"),
  ["D"],
  p(r"\(\Delta T_b = K_b m\)", r"\(2 = K_b \times 1\)", r"\(\therefore K_b = 2\)",
    r"\(\Delta T_f = K_f m\)", r"\(2 = K_f \times 2\)", r"\(\therefore K_f = 1\)", r"\(\therefore K_b = 2K_f\)"))

at(25)

q(24, "Some Basic Concepts of Chemistry",
  p(r"The amount of sugar (\(\mathrm{C_{12}H_{22}O_{11}}\)) required to prepare 2L of its 0.1 M aqueous solution is :"),
  opts("17.1 g", "34.2 g", "68.4 g", "136.8 g"),
  ["C"],
  p(r"\(n_{\mathrm{C_{12}H_{22}O_{11}}} = 0.1 \times 2 = 0.2\)",
    r"\(w_{\mathrm{C_{12}H_{22}O_{11}}} = 0.2 \times 342 = 68.4\) gm"))

q(25, BIO,
  p(r"The correct match between item 'I' and item 'II' is :",
    "Item 'I' (compound): (A) Lysine, (B) Furfural, (C) Benzylalcohol, (D) Styrene",
    "Item 'II' (reagent): (P) 1-naphthol, (Q) ninhydrin, (R) \\(\\mathrm{KMnO_4}\\), (S) Ceric ammonium nitrate"),
  opts(r"(A) \(\rightarrow\) (Q); (B) \(\rightarrow\) (R); (C) \(\rightarrow\) (S); (D) \(\rightarrow\) (P)",
       r"(A) \(\rightarrow\) (Q); (B) \(\rightarrow\) (P); (C) \(\rightarrow\) (S); (D) \(\rightarrow\) (R)",
       r"(A) \(\rightarrow\) (R); (B) \(\rightarrow\) (P); (C) \(\rightarrow\) (Q); (D) \(\rightarrow\) (S)",
       r"(A) \(\rightarrow\) (Q); (B) \(\rightarrow\) (P); (C) \(\rightarrow\) (R); (D) \(\rightarrow\) (S)"),
  ["B"],
  p(r"(A) Lysine \(\longrightarrow\) (Q) Ninhydrin",
    r"(B) Furfural \(\longrightarrow\) (P) 1 Napthol (Molisch reagent)",
    r"(C) Benzyl alcohol \(\longrightarrow\) (S) Cerric Ammonium nitrate",
    r"(D) Styrene \(\longrightarrow\) (R) \(\mathrm{KMnO_4}\) (Unsaturation test)"))

q(26, "Thermodynamics",
  p(r"An ideal gas undergoes isothermal compression from 5 m\(^3\) to 1 m\(^3\) against a constant external pressure of 4 Nm\(^{-2}\). Heat released in this process is used to increase the temperature of 1 mole of Al. If molar heat capacity of Al is 24 J mol\(^{-1}\) K\(^{-1}\), the temperature of Al increases by :"),
  opts(r"\(\frac{2}{3}\) K", r"\(\frac{3}{2}\) K", "1 K", "2 K"),
  ["A"],
  p(r"\(w = -\int P_{ext}\,dV\)", r"\(= -4(1-5) = 16\) J",
    r"\(\Delta U = 0\) for isothermal process (ideal gas)",
    r"\(\therefore q = -w\)",
    r"\(\therefore q = -16\) J & \(|q| = nC_V\Delta T\)",
    r"\(|-16| = 1 \times 24 \times \Delta T\)",
    r"\(\therefore \Delta T = \frac{2}{3}\) K"))

at(26)

q(27, ALD,
  p("The major product of the following reaction is :",
    img(27, 26, (180, 145, 620, 235),
        "Reactant: CH3-N=CH-CH2-CH=CH-CH2-C(=O)-CH3 drawn in skeletal zigzag form (an imine at one end, a C=C in the chain and a methyl ketone at the other end), with NaBH4")),
  opts(img(27, 26, (213, 235, 550, 320), "Skeletal chain CH3NH-CH2CH2CH2CH2CH2-C(=O)-CH3: secondary amine at one end, saturated chain, methyl ketone at the other end"),
       img(27, 26, (728, 235, 1040, 320), "Skeletal chain CH3N=CH-CH2CH2CH2CH2-CH(OH)-CH3: imine at one end, saturated chain, secondary alcohol at the other end"),
       img(27, 26, (212, 325, 535, 415), "Skeletal chain CH3N=CH-CH2-CH=CH-CH2-CH(OH)-CH3: imine at one end, C=C in the chain, secondary alcohol at the other end"),
       img(27, 26, (727, 325, 1050, 415), "Skeletal chain CH3NH-CH2-CH2-CH=CH-CH2-CH(OH)-CH3: secondary amine at one end, C=C in the chain, secondary alcohol at the other end")),
  ["D"],
  p(img(27, 26, (180, 490, 580, 665),
        "Scheme: CH3-N=CH-CH2-CH=CH-CH2-C(=O)-CH3 with NaBH4 gives CH3-NH-CH2-CH2-CH=CH-CH2-CH(OH)-CH3")))

q(28, "Chemical Bonding and Molecular Structure",
  p(r"The number of 2-centre-2-electron and 3-centre-2-electron bonds in \(\mathrm{B_2H_6}\), respectively, are :"),
  opts("2 and 2", "2 and 1", "2 and 4", "4 and 2"),
  ["D"],
  p(img(28, 26, (180, 815, 500, 950),
        "Structure of B2H6: two B atoms, each bonded to two terminal H atoms, with two bridging H atoms (one above, one below) joined to both B atoms by curved banana bonds"),
    "2-centre-2 electron bond = 4",
    "3-centre-2 electron bond = 2"))

q(29, "Surface Chemistry",
  p("Haemoglobin and gold sol are examples of :"),
  opts("positively charged sols", "negatively charged sols", "Positively and negatively charged sols, respectively", "negatively and positively charged sols, respectively"),
  ["C"],
  p("Fact"))

at(27)

q(30, "Equilibrium",
  p(r"5.1 g \(\mathrm{NH_4SH}\) is introduced in 3.0 L evacuated flask at 327\(^\circ\)C. 30% of the solid \(\mathrm{NH_4SH}\) decomposed to \(\mathrm{NH_3}\) and \(\mathrm{H_2S}\) as gases . The \(K_p\) of the reaction at 327\(^\circ\)C is (R = 0.082 L atm mol\(^{-1}\) K\(^{-1}\), Molar mass of S = 32 g mol\(^{-1}\) molar mass of N = 14 g mol\(^{-1}\))"),
  opts(r"\(0.242 \times 10^{-4}\) atm\(^2\)", r"\(1 \times 10^{-4}\) atm\(^2\)", r"\(4.9 \times 10^{-3}\) atm\(^2\)", r"0.242 atm\(^2\)"),
  ["D"],
  p(r"\(\mathrm{NH_4SH_{(s)}} \rightleftharpoons \mathrm{NH_{3(g)}} + \mathrm{H_2S_{(g)}}\)",
    r"t = 0: \(\frac{5.1}{51} = 0.1\) mole",
    r"t = t: \(0.1 - 0.1 \times 0.3\); 0.03; 0.03",
    r"\(n_{\mathrm{NH_3}} + n_{\mathrm{H_2S}} = 0.06\)",
    r"\(PV = nRT\)",
    r"\(P_T \times 3 = 0.06 \times 0.082 \times 600\)",
    r"\(P_T = 0.984\)",
    r"\(\therefore P_{\mathrm{NH_3}} = P_{\mathrm{H_2S}} = 0.492\)",
    r"\(\therefore K_P = (0.492)^2 = 0.242\) atm\(^2\)"))

paper.save()
