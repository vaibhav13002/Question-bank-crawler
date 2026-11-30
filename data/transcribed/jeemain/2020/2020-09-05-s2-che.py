"""5 Sep 2020 Shift 2, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s2-che")
q, img, at = paper.q, paper.img, paper.at
L = 215

at(3)

q(1, "Coordination Compounds",
  p(r"Consider the complex ions, <em>trans</em>-\(\mathrm{[Co(en)_2Cl_2]^+}\) (A) and <em>cis</em>-\(\mathrm{[Co(en)_2Cl_2]^+}\) (B). The correct statement regarding them is :"),
  opts(r"(A) can be optically active, but (B) cannot be optically active.",
       r"Both (A) and (B) cannot be optically active.",
       r"(A) cannot be optically active.",
       r"both (A) and (B) can be optically active."),
  ["C"],
  p(img(1, 3, (170, 545, 378, 750), "trans-[Co(en)2Cl2]+: Co3+ at the centre with two en ligands in the plane and Cl above and below; it has a plane of symmetry, so it is optically inactive", level=L),
    img(1, 3, (170, 760, 520, 935), "cis-[Co(en)2Cl2]+ drawn with its mirror image on the other side of a mirror line, the two not superimposable", level=L),
    r"<em>cis</em>-\(\mathrm{[Co(en)_2Cl_2]^+}\) is optically active without a plane of symmetry."))

q(2, "Surface Chemistry",
  p(r"Adsorption of a gas follows Freudlich adsorption isotherm. If x is the mass of the gas adsorbed on mass m of the adsorbent, the correct plot of \(\frac{x}{m}\) versus p is :"),
  opts(img(2, 3, (200, 1090, 460, 1245), "option 1: x/m against p, three straight lines through the origin; the 270 K line is steepest, then 250 K, then 200 K", level=L),
       img(2, 3, (680, 1120, 940, 1245), "option 2: x/m against p, three curves rising and levelling off; the 200 K curve is highest, then 250 K, then 270 K", level=L),
       img(2, 3, (200, 1260, 460, 1390), "option 3: x/m against p, three curves rising and levelling off; the 270 K curve is highest, then 250 K, then 200 K", level=L),
       img(2, 3, (680, 1250, 940, 1390), "option 4: x/m against p, three straight lines through the origin; the 200 K line is steepest, then 250 K, then 270 K", level=L)),
  ["B"],
  p("From Freundlich adsorption isotherm",
    r"\(\frac{x}{m} \propto P\) (At low pressure)",
    r"\(\frac{x}{m} \propto P^{0}\) (At high pressure)",
    r"\(\rightarrow\) On increasing temperature physical adsorption decreases.",
    img(2, 4, (250, 370, 470, 545), "x/m plotted against temperature: a curve falling steeply at low temperature and then flattening", level=L)))

at(4)

q(3, "Electrochemistry",
  p("The variation of molar conductively with concentration of an electrolyte (X) in aqueous solution is shown in the given figure.",
    img(3, 4, (430, 655, 765, 845), "molar conductivity on the vertical axis against the square root of c on the horizontal axis: a curve falling steeply at low concentration and then flattening", level=L),
    "The electrolyte X is :"),
  opts(r"\(\mathrm{CH_3COOH}\)", r"\(\mathrm{KNO_3}\)", "HCl", "NaCl"),
  ["A"],
  p(r"Graph represent variation of \(\lambda_M^C\) with respect to \(\sqrt{C}\) for weak electrolyte."))

q(4, "Chemical Bonding and Molecular Structure",
  p(r"The compound that has the largest H&ndash;M&ndash;H bond angle (M = N, O, S, C), is :"),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{CH_4}\)", r"\(\mathrm{H_2S}\)", r"\(\mathrm{H_2O}\)"),
  ["B"],
  p(r"\(\mathrm{H_2O}\): \(sp^3\), lone pairs = 2, bond angle = 104°30'",
    r"\(\mathrm{H_2S}\) \(\rightarrow\) No hybridisation [Drago's rule], bond angle = 92°",
    r"\(\mathrm{NH_3}\): \(sp^3\), lone pairs = 1, bond angle = 107°",
    r"\(\mathrm{CH_4}\): \(sp^3\), lone pairs = 0, bond angle = 109°28'"))

at(5)

q(5, "Structure of Atom",
  p("The correct statement about probability density (except at infinite distance from nucleus) is :"),
  opts("It can be zero for 1s orbital", "It can never be zero for 2s orbital", "It can be negative for 2p orbital", "It can be zero for 3p orbital"),
  ["D"],
  p(r"From the following \(\Psi^2\) function graph (\(\Psi^2\) = probability density)",
    r"\(\Psi^2\) can be zero for 3p orbital other than infinity.",
    img(5, 5, (345, 365, 845, 770), "graphs of probability density against r: 1s falls steadily with no node; 2s falls to a node and then has a small hump; 2p rises to a single maximum and falls; 3p has two humps separated by a node where the density is zero", level=L)))

q(6, "Hydrocarbons",
  p("The major product formed in the following reaction is :",
    r"\(\mathrm{CH_3CH{=}CHCH(CH_3)_2 \xrightarrow{HBr}}\)"),
  opts(r"\(\mathrm{CH_3CH(Br)CH_2CH(CH_3)_2}\)", r"\(\mathrm{Br(CH_2)_3CH(CH_3)_2}\)",
       r"\(\mathrm{CH_3CH_2CH_2C(Br)(CH_3)_2}\)", r"\(\mathrm{CH_3CH_2CH(Br)CH(CH_3)_2}\)"),
  ["C"],
  p(r"\(\mathrm{CH_3CH{=}CHCH(CH_3)_2 \xrightarrow{H^+} CH_3CH_2{-}\overset{+}{C}H{-}CH(CH_3)_2 \xrightarrow{1,2\text{-}H^- \text{ shift}} CH_3CH_2{-}CH_2{-}\overset{+}{C}(CH_3)_2 \xrightarrow{Br^-} CH_3CH_2CH_2C(Br)(CH_3)_2}\)"))

at(6)

q(7, "Chemistry in Everyday Life",
  p("The following molecule acts as an :",
    img(7, 6, (170, 180, 590, 430), "brompheniramine: a pyridine ring and a 4-bromophenyl ring both attached to one CH carbon, which carries a (CH2)2-N(CH3)2 chain", level=L)),
  opts(r"Anti&ndash;depressant", "Antiseptic", r"Anti&ndash;histamine", r"Anti&ndash;bacterial"),
  ["C"],
  p("Synthetic drugs, brompheniramine (Dimetapp) act as antihistamines."))

q(8, "Thermodynamics",
  p(r"Lattice enthalpy and enthalpy of solution of NaCl are 788 kJ \(\mathrm{mol^{-1}}\) and 4 kJ \(\mathrm{mol^{-1}}\), respectively. The hydration enthalpy of NaCl is :"),
  opts(r"\(-784\) kJ \(\mathrm{mol^{-1}}\)", r"\(-780\) kJ \(\mathrm{mol^{-1}}\)", r"780 kJ \(\mathrm{mol^{-1}}\)", r"784 kJ \(\mathrm{mol^{-1}}\)"),
  ["A"],
  p("Incorrect terminology is used in the question.",
    r"\(\Delta_{sol}H = \Delta_{lattice}H + \Delta_{hyd}H \Rightarrow \Delta_{hyd}H = 4 - 788 = -784\) kJ \(\mathrm{mol^{-1}}\)"),
  key="Verified on review (printed key: option 4)",
  note="Dissolution = breaking the lattice (+788) followed by hydration, so the hydration enthalpy is 4 - 788 = -784 kJ/mol, option (1); hydration is always exothermic, so +784 (the printed key) cannot be right. A line with this working is added to the solution.")

q(9, "Classification of Elements and Periodicity in Properties",
  p(r"The correct order of the ionic radii of \(\mathrm{O^{2-}}\), \(\mathrm{N^{3-}}\), \(\mathrm{F^-}\), \(\mathrm{Mg^{2+}}\), \(\mathrm{Na^+}\) and \(\mathrm{Al^{3+}}\) is :"),
  opts(r"\(\mathrm{N^{3-} \lt F^- \lt O^{2-} \lt Mg^{2+} \lt Na^+ \lt Al^{3+}}\)",
       r"\(\mathrm{Al^{3+} \lt Mg^{2+} \lt Na^+ \lt F^- \lt O^{2-} \lt N^{3-}}\)",
       r"\(\mathrm{Al^{3+} \lt Na^+ \lt Mg^{2+} \lt O^{2-} \lt F^- \lt N^{3-}}\)",
       r"\(\mathrm{N^{3-} \lt O^{2-} \lt F^- \lt Na^+ \lt Mg^{2+} \lt Al^{3+}}\)"),
  ["B"],
  p(r"\(\mathrm{Al^{3+} \lt Mg^{2+} \lt Na^+ \lt F^- \lt O^{2-} \lt N^{3-}}\)",
    r"All are isoelectronic species so more is the \(Z_{eff}\) less will be the ionic size."))

q(10, "General Principles and Processes of Isolation of Elements",
  p("Boron and silicon of very high purity can be obtained through :"),
  opts("liquation", "electrolytic refining", "zone refining", "vapour phase refining"),
  ["C"],
  p("Germanium, Silicon, Boron, Gallium and Indium can be obtained in pure state by zone refining process."))

at(7)

q(11, "Alcohols, Phenols and Ethers",
  p("The major product of the following reaction is :",
    img(11, 7, (280, 170, 520, 292), "3-ethyl-3-hydroxycyclohexanone: a cyclohexane ring with OH and CH2CH3 on the same carbon and a C=O on the carbon two positions away, treated with H2SO4", level=L)),
  opts(img(11, 7, (200, 305, 360, 460), "option 1: 3-ethylidenecyclohexanone, the ring carbon bearing =CH-CH3 (exocyclic double bond), with the C=O on the ring", level=L),
       img(11, 7, (410, 305, 570, 460), "option 2: 3-ethylcyclohex-2-en-1-one, the ring double bond between C2 and C3 conjugated with the C=O, with CH2CH3 on C3", level=L),
       img(11, 7, (595, 305, 760, 460), "option 3: ethyl-substituted cyclohexenone with the ring double bond on the side away from the C=O, CH2CH3 on the double-bond carbon", level=L),
       img(11, 7, (790, 300, 950, 460), "option 4: 3-vinylcyclohexanone, a ring carbon bearing CH=CH2, with the C=O on the ring", level=L)),
  ["B"],
  p(img(11, 7, (170, 505, 540, 805), "acid-catalysed loss of water (H+, -H2O) from the tertiary alcohol gives a tertiary carbocation; loss of H+ gives the conjugated enone, 3-ethylcyclohex-2-en-1-one", level=L),
    "Conjugated enone"))

q(12, "Polymers",
  p("Which of the following polymers is not obtained by condensation polymerisation ?"),
  opts(r"Nylon 6, 6", r"Buna &ndash; N", "Bakelite", "Nylon 6"),
  ["B"],
  p(img(12, 7, (170, 935, 940, 1320), "(1) 6-aminohexanoic acid on heating gives nylon-6; (2) hexamethylenediamine with adipic acid gives nylon-6,6; (3) 1,3-butadiene with acrylonitrile by copolymerisation gives Buna-N; (4) phenol with CH2O under acid or base gives o- and p-hydroxymethylphenols and the tri-substituted product", level=L),
    img(12, 8, (170, 130, 670, 335), "polymerisation of the hydroxymethylphenols gives Bakelite, a cross-linked network of phenol rings joined by CH2 groups", level=L)))

at(8)

q(13, "Chemical Kinetics",
  p(r"The rate constant (k) of a reaction is measured at different temperature (T), and the data are plotted in the given figure. the activation energy of the reaction in kJ \(\mathrm{mol^{-1}}\) is : (R is gas constant)",
    img(13, 8, (280, 445, 545, 680), "ln k on the vertical axis against 10^3/T on the horizontal axis: a straight line falling from ln k = 10 at 10^3/T = 0 to ln k = 0 at 10^3/T = 5", level=L)),
  opts("R", "2R", r"\(\frac{2}{R}\)", r"\(\frac{1}{R}\)"),
  ["B"],
  p(r"\(k = A e^{-E_a/RT}\)",
    r"\(\ln k = \ln A - \left(\frac{E_a}{R}\right)\frac{1}{T}\)",
    r"\(\ln k = \ln A - \left(\frac{E_a}{R \times 10^3}\right) \times \frac{10^3}{T}\)",
    r"Slope of graph \(= \frac{-E_a}{R \times 10^3} = \frac{-10}{5}\)",
    r"\(E_a = 2R \times 10^3\) J",
    r"\(E_a = 2R\) kJ"))

q(14, "Hydrogen",
  p("The one that is not suitable for the removal of permanent hardness of water is :"),
  opts("Treatment with sodium carbonate", r"Ion&ndash;exchange method", r"Calgon's method", r"Clark's method"),
  ["D"],
  p(r"Clark's Method is used to remove temporary hardness by using lime water (or) \(\mathrm{Ca(OH)_2}\)."))

at(9)

q(15, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Among the following compounds, geometrical isomerism is exhibited by :"),
  opts(img(15, 9, (210, 165, 420, 330), "option 1: cyclohexane ring with =CHCl on one carbon and a CH3 on the carbon two positions away (3-methyl)", level=L),
       img(15, 9, (590, 165, 690, 322), "option 2: cyclohexane ring with =CHCl on one carbon and no other substituent", level=L),
       img(15, 9, (200, 345, 420, 515), "option 3: cyclohexane ring with =CHCl on one carbon and a CH3 on each of the two carbons at the 3 and 5 positions", level=L),
       img(15, 9, (590, 340, 690, 522), "option 4: cyclohexane ring with =CH2 on one carbon and Cl on the opposite carbon (4-chloro)", level=L)),
  ["A"],
  p("Geometrical isomerism arises due to",
    "(1) The presence of a restricted rotation (double bond or a ring structure).",
    "(2) Two different groups should be attached to any two carbon atoms of restricted rotation."),
  status="NEEDS_REVIEW",
  note="Checked on review: two options qualify, so a single key cannot be settled. (1) shows E/Z isomerism about the exocyclic C=CHCl because the two ring sides differ (one leads to C-CH3). (3) has no E/Z isomer about the double bond for trans-3,5-dimethyl, but it does show ring cis/trans isomerism (CH3 and H on C3 and C5), which the printed solution's own criterion counts; (2) and (4) show none. Human: check the final NTA key for 5 Sep 2020 Shift 2 Q15; set ['A', 'C'] if both were accepted, otherwise ['A'].")

q(16, "Amines",
  p("The final major product of the following reaction is :",
    img(16, 9, (170, 775, 520, 935), "m-toluidine (3-methylaniline: benzene ring with Me and NH2 in the 1,3 positions) treated successively with (i) Ac2O/pyridine, (ii) Br2, FeCl3, (iii) OH-/heat", level=L)),
  opts(img(16, 9, (195, 950, 350, 1140), "option 1: benzene ring with NH2 at the bottom, Me at the upper left and Br at the top (Br ortho to the methyl, para to the amino group)", level=L),
       img(16, 9, (414, 975, 553, 1140), "option 2: benzene ring with NH2 at the bottom right, Me at the top and Br at the lower left (Br and Me both ortho to the carbon between them)", level=L),
       img(16, 9, (591, 975, 760, 1140), "option 3: benzene ring with NH2 at the bottom, Me at the upper left and Br at the upper right (1,3,5 arrangement)", level=L),
       img(16, 9, (792, 975, 960, 1140), "option 4: benzene ring with Me at the upper left, NH2 at the lower left and Br at the lower right", level=L)),
  ["A"],
  p(img(16, 9, (170, 1195, 1030, 1380), "m-toluidine with (Ac2O)/pyridine gives the acetanilide; Br2/FeBr3 brominates para to the NHCOCH3 group; OH-/heat hydrolyses the amide to give 4-bromo-3-methylaniline", level=L)))

at(10)

q(17, "The Solid State",
  p(r"An element crystallises in a face&ndash;centred cubic (fcc) unit cell with cell edge a. The distance between the centres of two nearest octahedral voids in the crystal lattice is :"),
  opts(r"\(\frac{a}{\sqrt{2}}\)", "a", r"\(\frac{a}{2}\)", r"\(\sqrt{2}a\)"),
  ["A"],
  p("In FCC octahedral voids are present at the edge centers and body center.",
    img(17, 10, (515, 345, 670, 512), "an fcc unit cell with the octahedral voids marked; a right triangle with both short sides a/2 and hypotenuse x joins the body centre to an edge centre", level=L),
    "Minimum distance between centers of two octahedral voids",
    r"\(= x = \sqrt{\left(\frac{a}{2}\right)^2 + \left(\frac{a}{2}\right)^2}\)",
    r"\(= \sqrt{\frac{a^2}{4} + \frac{a^2}{4}} = \frac{a}{\sqrt{2}}\)"))

q(18, "The p-Block Elements",
  p(r"Reaction of ammonia with excess \(\mathrm{Cl_2}\) gives :"),
  opts(r"\(\mathrm{NCl_3}\) and \(\mathrm{NH_4Cl}\)", r"\(\mathrm{NCl_3}\) and HCl", r"\(\mathrm{NH_4Cl}\) and HCl", r"\(\mathrm{NH_4Cl}\) and \(\mathrm{N_2}\)"),
  ["B"],
  p(r"\(\mathrm{NH_3 + 3Cl_2 \longrightarrow NCl_3 + 3HCl}\) (\(\mathrm{NH_3}\) limiting, \(\mathrm{Cl_2}\) excess)",
    r"\(\mathrm{8NH_3 + 3Cl_2 \longrightarrow 6NH_4Cl + N_2}\) (\(\mathrm{NH_3}\) excess, \(\mathrm{Cl_2}\) limiting)"))

q(19, "Hydrogen",
  p("Hydrogen peroxide, in the pure state, is :"),
  opts("Linear and almost colorless", "Linear and blue in color", r"non&ndash;planar and almost colorless", "planar and blue in color"),
  ["C"],
  p(r"Structure of \(\mathrm{H_2O_2}\) is of open book shape. It is a colour less viscous liquid but in large quantity appears blue in colour."))

at(11)

q(20, "Alcohols, Phenols and Ethers",
  p("The increasing order of boiling points of the following compounds is :",
    img(20, 11, (170, 170, 500, 365), "four para-substituted phenols labelled I to IV: I p-cresol (CH3), II p-nitrophenol (NO2), III p-aminophenol (NH2), IV p-methoxyphenol (OCH3)", level=L)),
  opts(r"\(\mathrm{I \lt IV \lt III \lt II}\)", r"\(\mathrm{IV \lt I \lt II \lt III}\)", r"\(\mathrm{I \lt III \lt IV \lt II}\)", r"\(\mathrm{III \lt I \lt II \lt IV}\)"),
  ["A"],
  p("(II) and (III) compound almost have same boiling point. In the given options, (1) option will be answer.",
    "(i) p-cresol: B.P. \\(\\rightarrow\\) 202°C",
    "(ii) p-nitrophenol: B.P. \\(\\rightarrow\\) 279°C",
    "(iii) p-aminophenol: B.P. \\(\\rightarrow\\) 284°C",
    "(iv) p-methoxyphenol: B.P. \\(\\rightarrow\\) 243°C"))

q(21, "Redox Reactions",
  p(r"The volume, in mL, of 0.02 M \(\mathrm{K_2Cr_2O_7}\) solution required to react with 0.288 g of ferrous oxalate in acidic medium is &hellip;&hellip;&hellip;. (Molar mass of Fe = 56 g \(\mathrm{mol^{-1}}\))"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"milliequivalent of \(\mathrm{K_2Cr_2O_7}\) = milliequivalent of \(\mathrm{FeC_2O_4}\)",
    r"\(V_{ml} \times 0.02 \times 6 = \frac{0.288}{144} \times 3 \times 1000\)",
    r"\(V_{ml} \times 0.02 \times 6 = 6\)",
    r"\(V_{ml} = 50\) ml"),
  key="Verified on review (NTA key: 50, Resonance: 100)",
  note="FeC2O4 (144 g/mol) has n-factor 3, so 0.288 g is 0.002 x 3 x 1000 = 6 meq, and V x 0.02 x 6 = 6 gives 50 mL. Resonance's working slipped to 2 x 6 = 12 (giving 100); that line and the result are corrected to 6 and 50 mL.")

at(12)

q(22, "Equilibrium",
  p(r"For a reaction X + Y = 2Z, 1.0 mol of X, 1.5 mol of Y and 0.5 mol of Z were taken in a 1L vessel and allowed to react. At equilibrium, the concentration of Z was 1.0 mol \(\mathrm{L^{-1}}\). the equilibrium constant of the reaction is &hellip;&hellip;&hellip;. \(\frac{x}{15}\). The value of x is &hellip;&hellip;."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\mathrm{x + y \rightleftharpoons 2z}\)",
    r"t = 0: 1 mol, 1.5 mol, 0.5 mol",
    "Since moles of Z are increased at equilibrium therefore reaction goes in forward direction to attain the equilibrium.",
    r"t = \(t_{eq}\): \(1 - a\), \(1.5 - a\), \(0.5 + 2a = 1\) mole",
    r"\(\Rightarrow a = 0.25\)",
    r"So at equilibrium: x = 0.75 mol, y = 1.25 mol, z = 1 mol",
    r"\(K_{eq} = \frac{[z]^2}{[x][y]} = \frac{1}{0.75 \times 1.25} = \frac{X}{15}\)",
    r"\(X = \frac{15}{0.75 \times 1.25} = 16\)"))

q(23, "Biomolecules",
  p("The number of chiral carbons present in sucrose is &hellip;&hellip;&hellip;."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(23, 12, (180, 915, 720, 1075), "structure of sucrose, a glucose ring joined through an oxygen bridge to a fructose ring, with the chiral carbons marked by asterisks: five in the glucose ring, and four in the fructose ring", level=L)))

q(24, "Coordination Compounds",
  p(r"Considering that \(\Delta_0 \gt P\), the magnetic moment (in BM) of \(\mathrm{[Ru(H_2O)_6]^{2+}}\) would be &hellip;&hellip;"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{Ru^{2+} = 4d^6 = t_{2g}^{2,2,2}e_g^{0,0}}\) since \(\Delta_0 \gt P\)",
    "No. of unpaired electrons = zero",
    "Magnetic Moment = 0"))

at(13)

q(25, "Thermodynamics",
  p(r"For a dimerization reaction,",
    r"\(\mathrm{2A(g) \rightarrow A_2(g)}\),",
    r"at 298 K, \(\Delta U^\circ = -20\) kJ \(\mathrm{mol^{-1}}\), \(\Delta S^\circ = -30\) J \(\mathrm{K^{-1}\,mol^{-1}}\), then the \(\Delta G^\circ\) will be &hellip;..J."),
  [],
  {"value": -13538, "tolerance": 0},
  p(r"From \(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(\Delta H = -20 \times 1000 - 1 \times 8.314\) J/mol.K \(\times\) 298 K",
    r"\(= -22477.572\) J",
    r"\(\Delta G = \Delta H - T\Delta S\)",
    r"\(= -13537.572\) J",
    r"\(= -13538\) J"))

paper.save()
