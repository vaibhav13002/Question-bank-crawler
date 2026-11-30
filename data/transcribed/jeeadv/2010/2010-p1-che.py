"""JEE Advanced 2010 Paper 1, Chemistry (Q1 - Q28 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Coordination Compounds",
  p("The correct structure of ethylenediaminetetraacetic acid (EDTA) is"),
  opts(img(1, 1, (212, 320, 610, 420), "N,N,N',N'-tetra(carboxymethyl) compound with an N-CH=CH-N link"),
       img(1, 1, (660, 320, 970, 420), "two N atoms joined by CH2-CH2, each carrying two COOH groups directly on nitrogen"),
       img(1, 1, (212, 495, 610, 595), "(HOOC-CH2)2N-CH2-CH2-N(CH2-COOH)2"),
       img(1, 1, (660, 455, 1050, 620), "N-H amine structure with CH(COOH)CH2 branches")),
  ["C"], None)

q(2, "Coordination Compounds",
  p(r"The ionization isomer of \(\mathrm{[Cr(H_2O)_4Cl(NO_2)]Cl}\) is"),
  opts(r"\(\mathrm{[Cr(H_2O)_4(O_2N)]Cl_2}\)", r"\(\mathrm{[Cr(H_2O)_4Cl_2](NO_2)}\)",
       r"\(\mathrm{[Cr(H_2O)_4Cl(ONO)]Cl}\)", r"\(\mathrm{[Cr(H_2O)_4Cl_2(NO_2)]\cdot H_2O}\)"),
  ["B"], None)

q(3, "Hydrocarbons",
  p("The synthesis of 3-octyne is achieved by adding a bromoalkane into a mixture of sodium amide and an alkyne. The bromoalkane and alkyne respectively are"),
  opts(r"\(\mathrm{BrCH_2CH_2CH_2CH_2CH_3}\) and \(\mathrm{CH_3CH_2C\equiv CH}\)",
       r"\(\mathrm{BrCH_2CH_2CH_3}\) and \(\mathrm{CH_3CH_2CH_2C\equiv CH}\)",
       r"\(\mathrm{BrCH_2CH_2CH_2CH_2CH_3}\) and \(\mathrm{CH_3C\equiv CH}\)",
       r"\(\mathrm{BrCH_2CH_2CH_2CH_3}\) and \(\mathrm{CH_3CH_2C\equiv CH}\)"),
  ["D"], None)

at(2)

q(4, "Biomolecules",
  p("The correct statement about the following disaccharide is",
    img(4, 2, (140, 176, 1130, 410), "disaccharide: ring (a) is a six-membered glucose-type ring and ring (b) a five-membered fructose-type ring, joined through an O-CH2CH2-O style glycosidic link")),
  opts(r"Ring (a) is pyranose with \(\alpha\)-glycosidic link", r"Ring (a) is furanose with \(\alpha\)-glycosidic link",
       r"Ring (b) is furanose with \(\alpha\)-glycosidic link", r"Ring (b) is pyranose with \(\beta\)-glycosidic link"),
  ["A"], None)

q(5, "Alcohols, Phenols and Ethers",
  p("In the reaction",
    img(5, 2, (170, 703, 1090, 805), "methoxybenzene (anisole) treated with HBr; the products are")),
  opts(img(5, 2, (255, 805, 570, 860), "4-bromoanisole and H2"),
       img(5, 2, (820, 805, 1090, 860), "bromobenzene and CH3Br"),
       img(5, 2, (255, 880, 530, 935), "bromobenzene and CH3OH"),
       img(5, 2, (820, 880, 1090, 935), "phenol and CH3Br")),
  ["D"], None)

at(3)

q(6, "Chemical Kinetics",
  p("Plots showing the variation of the rate constant (k) with temperature (T) are given below. The plot that follows Arrhenius equation is"),
  opts(img(6, 3, (230, 235, 530, 475), "k rises exponentially with T from near zero"),
       img(6, 3, (780, 235, 1080, 480), "k rises linearly with T from a positive intercept"),
       img(6, 3, (230, 490, 530, 740), "k falls exponentially with T"),
       img(6, 3, (780, 500, 1080, 760), "k falls linearly with T")),
  ["A"], None)

q(7, "Thermodynamics",
  p(r"The species which by definition has ZERO standard molar enthalpy of formation at 298 K is"),
  opts(r"\(\mathrm{Br_2}\) (g)", r"\(\mathrm{Cl_2}\) (g)", r"\(\mathrm{H_2O}\) (g)", r"\(\mathrm{CH_4}\) (g)"),
  ["B"], None)

q(8, "Chemical Bonding and Molecular Structure",
  p(r"The bond energy (in kcal mol<sup>&minus;1</sup>) of a C&ndash;C single bond is approximately"),
  opts("1", "10", "100", "1000"),
  ["C"], None)

at(4)

q(9, "The s-Block Elements",
  p("The reagent(s) used for softening the temporary hardness of water is(are)"),
  opts(r"\(\mathrm{Ca_3(PO_4)_2}\)", r"\(\mathrm{Ca(OH)_2}\)", r"\(\mathrm{Na_2CO_3}\)", "NaOCl"),
  ["B"], None, multi=True)

q(10, "Alcohols, Phenols and Ethers",
  p("In the reaction",
    img(10, 4, (390, 395, 715, 514), "phenol treated with NaOH(aq)/Br2"), "the intermediate(s) is(are)"),
  opts(img(10, 4, (210, 480, 360, 650), "2,4-dibromophenoxide ion"),
       img(10, 4, (490, 490, 600, 645), "4,4-dibromocyclohexa-2,5-dienone"),
       img(10, 4, (720, 480, 830, 665), "4-bromophenoxide ion"),
       img(10, 4, (960, 480, 1090, 630), "3-bromophenoxide ion")),
  ["A", "C"], None, multi=True)

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In the Newman projection for 2,2-dimethylbutane",
    img(11, 4, (730, 800, 920, 970), "Newman projection with H3C and CH3 on the front carbon's upper left and right, H on lower left and right, X at top and Y at bottom"),
    "X and Y can respectively be"),
  opts("H and H", r"H and \(\mathrm{C_2H_5}\)", r"\(\mathrm{C_2H_5}\) and H", r"\(\mathrm{CH_3}\) and \(\mathrm{CH_3}\)"),
  ["B", "D"], None, multi=True)

q(12, "Thermodynamics",
  p("Among the following, the intensive property is (properties are)"),
  opts("molar conductivity", "electromotive force", "resistance", "heat capacity"),
  ["A", "B"], None, multi=True)

at(5)

q(13, "Equilibrium",
  p(r"Aqueous solutions of \(\mathrm{HNO_3}\), KOH, \(\mathrm{CH_3COOH}\), and \(\mathrm{CH_3COONa}\) of identical concentrations are provided. The pair(s) of solutions which form a buffer upon mixing is(are)"),
  opts(r"\(\mathrm{HNO_3}\) and \(\mathrm{CH_3COOH}\)", r"KOH and \(\mathrm{CH_3COONa}\)",
       r"\(\mathrm{HNO_3}\) and \(\mathrm{CH_3COONa}\)", r"\(\mathrm{CH_3COOH}\) and \(\mathrm{CH_3COONa}\)"),
  ["C", "D"], None, multi=True)

PARA1 = (r"Copper is the most noble of the first row transition metals and occurs in small deposits in several countries. "
         r"Ores of copper include chalcanthite (\(\mathrm{CuSO_4\cdot 5H_2O}\)), atacamite (\(\mathrm{Cu_2Cl(OH)_3}\)), "
         r"cuprite (\(\mathrm{Cu_2O}\)), copper glance (\(\mathrm{Cu_2S}\)) and malachite (\(\mathrm{Cu_2(OH)_2CO_3}\)). "
         r"However, 80% of the world copper production comes from the ore chalcopyrite (\(\mathrm{CuFeS_2}\)). "
         r"The extraction of copper from chalcopyrite involves partial roasting, removal of iron and self-reduction.")

q(14, "General Principles and Processes of Isolation of Elements",
  p(PARA1, "Partial roasting of chalcopyrite produces"),
  opts(r"\(\mathrm{Cu_2S}\) and FeO", r"\(\mathrm{Cu_2O}\) and FeO", r"CuS and \(\mathrm{Fe_2O_3}\)", r"\(\mathrm{Cu_2O}\) and \(\mathrm{Fe_2O_3}\)"),
  ["A"], None)

q(15, "General Principles and Processes of Isolation of Elements",
  p(PARA1, "Iron is removed from chalcopyrite as"),
  opts("FeO", "FeS", r"\(\mathrm{Fe_2O_3}\)", r"\(\mathrm{FeSiO_3}\)"),
  ["D"], None)

at(6)

q(16, "General Principles and Processes of Isolation of Elements",
  p(PARA1, "In self-reduction, the reducing species is"),
  opts("S", r"\(\mathrm{O^{2-}}\)", r"\(\mathrm{S^{2-}}\)", r"\(\mathrm{SO_2}\)"),
  ["C"], None)

PARA2 = (r"The concentration of potassium ions inside a biological cell is at least twenty times higher than the outside. "
         r"The resulting potential difference across the cell is important in several processes such as transmission of nerve impulses "
         r"and maintaining the ion balance. A simple model for such a concentration cell involving a metal M is:",
         r"\(\mathrm{M(s)\,|\,M^+(aq;\ 0.05\ molar)\,||\,M^+(aq;\ 1\ molar)\,|\,M(s)}\)",
         r"For the above electrolytic cell the magnitude of the cell potential \(|E_{cell}| = 70\) mV.")

q(17, "Electrochemistry",
  p(*PARA2, "For the above cell"),
  opts(r"\(E_{cell} \lt 0;\ \Delta G \gt 0\)", r"\(E_{cell} \gt 0;\ \Delta G \lt 0\)",
       r"\(E_{cell} \lt 0;\ \Delta G^\circ \gt 0\)", r"\(E_{cell} \gt 0;\ \Delta G^\circ \lt 0\)"),
  ["B"], None)

q(18, "Electrochemistry",
  p(*PARA2, r"If the 0.05 molar solution of \(\mathrm{M^+}\) is replaced by a 0.0025 molar \(\mathrm{M^+}\) solution, then the magnitude of the cell potential would be"),
  opts("35 mV", "70 mV", "140 mV", "700 mV"),
  ["C"], None)

at(7)

q(19, "Biomolecules",
  p("The total number of basic groups in the following form of lysine is",
    img(19, 7, (140, 255, 720, 405), "lysine zwitterion: H3N+ at the end of a four-CH2 chain, then CH bearing NH2 and COO-")),
  [], {"value": 2, "tolerance": 0}, None)

q(20, "Hydrocarbons",
  p(r"The total number of cyclic isomers possible for a hydrocarbon with the molecular formula \(\mathrm{C_4H_6}\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(21, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the scheme given below, the total number of intramolecular aldol condensation products formed from Y is",
    img(21, 7, (280, 655, 860, 745), "bicyclic alkene (octalin) treated with 1. O3, 2. Zn, H2O to give Y, then 1. NaOH(aq), 2. heat")),
  [], {"value": 1, "tolerance": 0}, None,
  note="The printed question line is partly cut off in the source PDF; the wording is reconstructed from the visible fragments (In the ... intramolecular aldol condensation produ...). Check against the original paper.",
  status="NEEDS_REVIEW")

q(22, "Alcohols, Phenols and Ethers",
  p("Amongst the following, the total number of compounds soluble in aqueous NaOH is",
    img(22, 7, (190, 975, 1040, 1310), "eight compounds: N,N-dimethylaniline; cyclohexanecarboxylic acid; 2-(ethoxy)benzyl alcohol; phenol; nitrobenzene; 4-(dimethylamino)phenol; 1,2-diethylbenzene; 1-naphthoic acid")),
  [], {"value": 4, "tolerance": 0}, None)

at(8)

q(23, "Equilibrium",
  p("Amongst the following, the total number of compounds whose aqueous solution turns red litmus paper blue is",
    r"\(\mathrm{KCN}\), \(\mathrm{K_2SO_4}\), \(\mathrm{(NH_4)_2C_2O_4}\), NaCl, \(\mathrm{Zn(NO_3)_2}\), \(\mathrm{FeCl_3}\), \(\mathrm{K_2CO_3}\), \(\mathrm{NH_4NO_3}\), LiCN"),
  [], {"value": 3, "tolerance": 0}, None)

q(24, "Chemical Bonding and Molecular Structure",
  p(r"Based on VSEPR theory, the number of 90 degree F&ndash;Br&ndash;F angles in \(\mathrm{BrF_5}\) is"),
  [], {"value": 8, "tolerance": 0}, None,
  status="NEEDS_REVIEW",
  note="The official answer is printed as 'either 0 or 8'. Stored 8 (square pyramidal BrF5 has 8 F-Br-F angles of 90 degrees); the alternative 0 is also accepted by the official key.")

q(25, "The p-Block Elements",
  p(r"The value of n in the molecular formula \(\mathrm{Be_nAl_2Si_6O_{18}}\) is"),
  [], {"value": 3, "tolerance": 0}, None)

q(26, "Practical Chemistry",
  p(r"A student performs a titration with different burettes and finds titre values of 25.2 mL, 25.25 mL, and 25.0 mL. The number of significant figures in the average titre value is"),
  [], {"value": 3, "tolerance": 0}, None)

q(27, "Chemical Kinetics",
  p(r"The concentration of R in the reaction R \(\rightarrow\) P was measured as a function of time and the following data is obtained:",
    img(27, 8, (360, 890, 962, 1008), "table: [R] (molar) 1.0, 0.75, 0.40, 0.10 at t (min.) 0.0, 0.05, 0.12, 0.18"),
    "The order of the reaction is"),
  [], {"value": 0, "tolerance": 0}, None)

q(28, "Some Basic Concepts of Chemistry",
  p(r"The number of neutrons emitted when \(\mathrm{{}^{235}_{92}U}\) undergoes controlled nuclear fission to \(\mathrm{{}^{142}_{54}Xe}\) and \(\mathrm{{}^{90}_{38}Sr}\) is"),
  [], {"value": 4, "tolerance": 0}, None)

paper.save()
