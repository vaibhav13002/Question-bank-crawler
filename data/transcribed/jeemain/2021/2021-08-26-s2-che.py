"""26 Aug 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-26-s2-che")
q, img, at = paper.q, paper.img, paper.at

L = 215
NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

AR = lambda a, r: p(f"Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
                    f"<strong>Assertion (A) :</strong> {a}", f"<strong>Reason (R) :</strong> {r}",
                    "Choose the most appropriate answer from the options given below:")

at(2)

q(1, "Hydrocarbons",
  p("Which one of the following compounds is not aromatic?"),
  opts(img(1, 2, (200, 280, 280, 350), "option 1: cyclooctatetraene, an eight-membered ring with alternating double bonds", level=L),
       img(1, 2, (418, 262, 565, 350), "option 2: phenol-type structure, a benzene ring attached to an oxygen atom carrying two lone pairs and a hydrogen", level=L),
       img(1, 2, (635, 280, 700, 370), "option 3: a six-membered ring with alternating double bonds and a positive charge on one carbon (cyclohexadienyl-type cation)", level=L),
       img(1, 2, (850, 285, 920, 365), "option 4: a five-membered ring with two double bonds and a negative charge on one carbon (cyclopentadienyl anion)", level=L)),
  ["A"],
  p(img(1, 2, (170, 385, 440, 490), "cyclooctatetraene drawn as a ring, with an arrow to its non-planar tub-shaped form", level=L),
    "It exists as non-planar tab-shaped so it is non aromatic."))

q(2, "Alcohols, Phenols and Ethers",
  p("Which one of the following phenols does not give colour when condensed with phthalic anhydride in presence of conc. \\(\\mathrm{H_2SO_4}\\)?".replace("\\(\\mathrm{H_2SO_4}\\)", r"\(\mathrm{H_2SO_4}\)")),
  opts(img(2, 2, (200, 665, 325, 790), "option 1: resorcinol, a benzene ring with two OH groups meta to each other", level=L),
       img(2, 2, (415, 670, 535, 770), "option 2: catechol, a benzene ring with two OH groups on adjacent carbons", level=L),
       img(2, 2, (630, 665, 705, 810), "option 3: p-cresol, a benzene ring with OH at the top and CH3 at the bottom (para)", level=L),
       img(2, 2, (845, 690, 965, 775), "option 4: phenol, a benzene ring with one OH", level=L)),
  ["C"],
  p(img(2, 2, (170, 835, 840, 1140), "phthalic anhydride plus phenol with conc. H2SO4 and NaOH gives phenolphthalein, a lactone with two 4-hydroxyphenyl groups on the central carbon, pink in colour", level=L),
    "Phenol and its derivatives react at para position with phthalic anhydride. In p-cresol para position is blocked. So reaction not possible."))

q(3, "The p-Block Elements",
  p("Chalcogen group elements are:"),
  opts("O, Ti and Po", "Se, Te and Po", "Se, Tb and Pu", "S, Te and Pm"),
  ["B"],
  p("Oxygen family also called as chalcogen family So, O, S, Se, Te, Po are chalcogen family member"))

at(3)

q(4, "Hydrogen",
  AR("Heavy water is used for the study of reaction mechanism.",
     "The rate of reaction for the cleavage of O-H bonds is slower than that of O–D bond."),
  opts("Both (A) and (R) are true but (R) is not the true explanation of (A).",
       "(A) is false but (R) is true.",
       "(A) is true but (R) is false.",
       "Both (A) and (R) are true and (R) is the true explanation of (A)."),
  ["C"],
  p(r"<strong>Statement-1 :</strong> \(\mathrm{D_2O}\) is used as a moderator in nuclear reactor and in exchange reactions for the study of reaction mechanisms",
    "<strong>Statement-2 :</strong> Bond energy of O-H &lt; Bond energy of O-D.",
    "So rate of reation of cleavage of O-H bond is faster than that of O-D bond."))

q(5, "Biomolecules",
  AR("Sucrose is a disaccharide and a non-reducing sugar.",
     r"Sucrose involves glycosidic linkage between \(\mathrm{C_1}\) of \(\beta\)-glucose and \(\mathrm{C_2}\) of \(\alpha\)-fructose."),
  opts("(A) is true but (R) is false.",
       "Both (A) and (R) are true but (R) is not the true explanation of (A).",
       "(A) is false but (R) is true.",
       "Both (A) and (R) are true and (R) is the true explanation of (A)."),
  ["A"],
  p("In sucrose two monosaccharides are joined together by an oxide linkage formed by loss of water molecule. Such linkage through oxygen atom is called glycosidic linkage. In sucrose linkage in between C1 of \\(\\alpha\\)-glucose and C2 of \\(\\beta\\)-fructose. Since the reducing group of glucose &amp; fructose are involved in glycosidic bond formation, sucrose is non reducing sugar.",
    img(5, 3, (240, 1204, 995, 1405), "sucrose: alpha-D-glucose (ring carbons 1 to 5, CH2OH at C5) joined through an oxygen at C1 to beta-D-fructose (ring carbons 1 to 5, HOH2C at C2); the C1-O-C2 bridge is boxed and labelled glycosidic linkage; boxed note: C1 alpha-D-glucose + C2 beta-D-fructose", level=L)),
  note="The question's reason says C1 of beta-glucose and C2 of alpha-fructose, while the solution says C1 of alpha-glucose and C2 of beta-fructose; the answer given (option 1, reason false) follows the solution.")

at(4)

q(6, "Chemical Bonding and Molecular Structure",
  p(r"The bond order and magnetic behavior of \(\mathrm{O_2^-}\) ion are, respectively:"),
  opts("2 and diamagnetic.", "1.5 and paramagnetic.", "1 and paramagnetic.", "1.5 and diamagnetic."),
  ["B"],
  p(r"\(\mathrm{O_2^-}\) (Total electron = 17) {Bond order = 1.5, Paramagnetic}",
    r"\(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, \pi 2p_x^2 = \pi 2p_y^2, \pi^* 2p_x^2 = \pi^* 2p_y^1, \sigma^* 2p_z^0\)",
    "Number of unpaired electron = 1",
    "so it is paramagnetic",
    r"Bond order \(= \dfrac{n_b - n_a}{2} = \dfrac{10 - 7}{2} = 1.5\)"))

q(7, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements:",
    "<strong>Statements I :</strong> Sphalerite is a sulphide ore of zinc and copper glance is a sulphide ore of copper.",
    "<strong>Statements II:</strong> It is possible to separate two sulphide ores by adjusting proportion of oil to water or by using 'depressants' in a froth flotation method.",
    "Choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are true", "Statement I is true but Statement II is false.",
       "Statement I is false but Statement II is true.", "Both Statement I and Statement II are false."),
  ["A"],
  p(r"Sphalerite \(\mathrm{ZnS}\)", r"Copper glance \(\mathrm{Cu_2S}\)",
    r"it is possible to separate two sulphide ores by adjusting proportion of oil to water or by using 'depressants'. For example, in case of an ore containing ZnS and PbS, the depressant used is NaCN. It selectively prevents ZnS from coming to the froth but allows PbS to come with the froth."))

q(8, "States of Matter",
  p(r"The interaction energy of London forces between two particles is proportional to \(r^x\), where r is the distance between the particles. The value of x is:"),
  opts("6", r"\(-6\)", r"\(-3\)", "3"),
  ["B"],
  p(r"In London force interaction energy is inversely proportional the sixth power of the distance between two interacting particles \(\left(\dfrac{1}{r^6}\right)\)"))

at(5)

q(9, "Chemistry in Everyday Life",
  p(img(9, 5, (170, 125, 400, 335), "structure of chlordiazepoxide: a benzene ring with Cl fused to a seven-membered ring containing C=N-oxide and N=C-NHCH3 groups, with a phenyl group on the carbon bearing the N-oxide (N+ with O-)", level=L),
    "The class of drug to which chlordiazepoxide with above structure belongs is:"),
  opts("Analgesic", "Tranquilizer", "Antibiotic", "Antacid"),
  ["B"],
  p("Belongs to tranquilizer drug."))

q(10, "Coordination Compounds",
  p("Arrange the following Cobalt complexes in the order of increasing Crystal Field Stabilization Energy (CFSE) value.",
    r"Complexes : \(\mathrm{[CoF_6]^{3-}}\) (A), \(\mathrm{[Co(H_2O)_6]^{2+}}\) (B), \(\mathrm{[Co(NH_3)_6]^{3+}}\) (C) and \(\mathrm{[Co(en)_6]^{3+}}\) (D)",
    "Choose the correct option:"),
  opts("B &lt; C &lt; D &lt; A", "A &lt; B &lt; C &lt; D", "C &lt; D &lt; B &lt; A", "B &lt; A &lt; C &lt; D"),
  ["D"],
  p(r"CFSE \(\propto\) strength of ligand",
    r"en \(\gt\) \(\mathrm{NH_3}\) \(\gt\) \(\mathrm{H_2O}\) \(\gt\) \(\mathrm{F^-}\)",
    r"CFSE \(\propto\) oxidation number of central metal.",
    r"\(\therefore\) Order of CFSE \(\mathrm{[Co(H_2O)_6]^{2+} \lt [CoF_6]^{3-} \lt [Co(NH_3)_6]^{3+} \lt [Co(en)_6]^{3+}}\)"))

q(11, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match List-I with List-II.",
    "<strong>List-I (Chemical Reaction)</strong>",
    r"(a) \(\mathrm{CH_3COOCH_2CH_3 \rightarrow CH_3CH_2OH}\)",
    r"(b) \(\mathrm{CH_3COOCH_3 \rightarrow CH_3CHO}\)",
    r"(c) \(\mathrm{CH_3{\equiv}N \rightarrow CH_3CHO}\)",
    r"(d) \(\mathrm{CH_3C{\equiv}N \rightarrow}\) propanone (acetone, \(\mathrm{CH_3COCH_3}\))",
    "<strong>List-II (Reagent used)</strong>",
    r"(i) \(\mathrm{CH_3MgBr/H_3O^+}\) (1 equivalent)",
    r"(ii) \(\mathrm{H_2SO_4/H_2O}\)",
    "(iii) DI*BAL-H/\\(\\mathrm{H_2O}\\)",
    r"(iv) \(\mathrm{SnCl_2}\), \(\mathrm{HCl/H_2O}\)",
    "Choose the most appropriate match."),
  opts("(a) – (iii), (b) – (ii), (c) – (i), (d) – (iv)",
       "(a) – (ii), (b) – (iii), (c) – (iv), (d) – (i)",
       "(a) – (iv), (b) – (ii), (c) – (iii), (d) – (i)",
       "(a) – (ii), (b) – (iv), (c) – (iii), (d) – (i)"),
  ["B"],
  p(r"(a) \(\mathrm{CH_3COOCH_2CH_3 \xrightarrow{H_2SO_4/H_2O} CH_3CH_2OH}\) (Hydrolysis of ester)",
    r"(b) \(\mathrm{CH_3COOCH_3 \xrightarrow{DI*BAL-H} CH_3CHO}\) (Reduction of ester)",
    r"(c) \(\mathrm{CH_3{\equiv}N \xrightarrow{SnCl_2,\ HCl/H_2O} CH_3CHO}\) (Reduction followed by hydrolysis)",
    r"(d) \(\mathrm{CH_3C{\equiv}N \xrightarrow{CH_3MgBr/H_3O^+\ (1\ equivalent)}}\) propanone (Nucleophillic addition reaction)"),
  note="The source prints the nitrile in (c) as \"CH3 ≡ N\" (without the carbon); it is acetonitrile, CH3-C≡N.")

at(6)

q(12, "Amines",
  p(img(12, 6, (170, 700, 600, 840), "3-(aminomethyl)benzamide: a benzene ring with a CH2NH2 group at the top and a C(=O)NH2 group at the lower right (meta), treated with (CH3CO)2O to give P, the major product", level=L),
    "The major product in the above reaction is:"),
  opts(img(12, 6, (170, 1040, 420, 1210), "option 1: benzene ring with CH2NHCOCH3 at the top and a CONH2 amide at the lower right", level=L),
       img(12, 6, (600, 1030, 860, 1210), "option 2: benzene ring with CH2NH3+ CH3COO- at the top and a CONHCOCH3 group at the lower right", level=L),
       img(12, 6, (170, 1215, 430, 1380), "option 3: benzene ring with CH2NH2 at the top and a CONHCOCH3 group at the lower right", level=L),
       img(12, 6, (600, 1215, 860, 1380), "option 4: benzene ring with CH2NHCOCH3 at the top and a CONHCOCH3 group at the lower right", level=L)),
  ["A"],
  p(img(12, 7, (170, 125, 830, 268), "3-(aminomethyl)benzamide reacts with acetic anhydride to give 3-(acetamidomethyl)benzamide (the CH2NH2 group is acetylated, the CONH2 amide unchanged) plus acetic acid", level=L),
    r"since \(\mathrm{-CH_2-NH_2}\) is more nucleophillic."))

at(7)

q(13, "The s-Block Elements",
  AR("Barium carbonate is insoluble in water and is highly stable.",
     "The thermal stability of the carbonates increases with cationic size."),
  opts("Both (A) and (R) are true but (R) is the true explanation of (A).",
       "Both (A) and (R) are true and (R) is not the true explanation of (A).",
       "(A) is false but (R) is true.",
       "(A) is true but (R) is false."),
  ["A"],
  p(r"\(\mathrm{BeCO_3 \;\; MgCO_3 \;\; CaCO_3 \;\; SrCO_3 \;\; BaCO_3}\) (in the direction of increasing cation size)",
    r"(i) Stability \(\uparrow\) as size of cation \(\uparrow\), ionic character \(\uparrow\)",
    r"(ii) Solubility in water \(\downarrow\)"))

q(14, "Environmental Chemistry",
  AR("Photochemical smog causes cracking of rubber.",
     "Presence of ozone, nitric oxide, acrolein, formaldehyde and peroxyacetyl nitrate in photochemical smog makes it oxidizing."),
  opts("(A) is false but (R) is true.", "Both (A) and (R) are true but (R) is not the true explanation of (A).",
       "(A) is true but (R) is false.", "Both (A) and (R) are true and (R) is the true explanation of (A)."),
  ["D"],
  p("Photochemical smog has high concentration of oxidising agents and is, therefore, called as oxidising smog.",
    "The common components of photochemical smog are ozone, nitric oxide, acrolein, formaldehyde and peroxyacetyl nitrate (PAN). Photochemical smog causes serious health problems. Both ozone and PAN act as powerful eye irritants. Ozone and nitric oxide irritate the nose and throat and their high concentration causes headache, chest pain, dryness of the throat, cough and difficulty in breathing. Photochemical smog leads to cracking of rubber and extensive damage to plant life. It also causes corrosion of metals, stones, building materials, rubber and painted surfaces."))

at(8)

q(15, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The number of stereoisomers possible for 1,2-dimethyl cyclopropane is:"),
  opts("Three", "Two", "Four", "One"),
  ["A"],
  p(img(15, 8, (170, 468, 600, 555), "(i) the cis isomer of 1,2-dimethylcyclopropane, with both methyl groups on the same side, labelled meso; (ii) the trans isomer as a pair of mirror-image structures with a mirror plane drawn between them", level=L)))

q(16, "Hydrocarbons",
  p(img(16, 8, (170, 575, 720, 668), "phenyl pentyl ketone (a benzene ring attached to C=O and an n-butyl chain) treated with Br2 and AlBr3(C2H5)2O to give A, the major product", level=L),
    "Consider the given reaction the product A is:"),
  opts(img(16, 8, (170, 745, 400, 880), "option 1: the ketone with Br on the benzene ring meta to the acyl group", level=L),
       img(16, 8, (600, 745, 850, 850), "option 2: the ketone with Br on the second carbon from the chain end (a secondary bromide, CH(Br)CH3 end of the chain)", level=L),
       img(16, 8, (170, 890, 440, 1000), "option 3: the ketone with Br on the benzene ring para to the acyl group", level=L),
       img(16, 8, (600, 880, 850, 1000), "option 4: the ketone with Br on the terminal carbon of the chain (a primary bromide)", level=L)),
  ["A"],
  p("Halogenation of the ketone (phenyl pentyl ketone) by electrophilic substitution reaction mechanism in presence of Lewis acid take place at meta position."))

q(17, "The p-Block Elements",
  p(r"The number of non-ionisable hydrogen atoms present in the final product obtained from the hydrolysis of \(\mathrm{PCl_5}\) is:"),
  opts("2", "3", "1", "0"),
  ["D"],
  p(r"\(\mathrm{PCl_5 \xrightarrow{H_2O} POCl_3 \xrightarrow{H_2O} H_3PO_4}\)",
    r"\(\mathrm{H_3PO_4}\) has the structure O=P(OH)(OH)(OH), that is H-O, O-H and OH groups on the phosphorus atom, which also carries one P=O; all three hydrogens are ionisable."))

at(9)

q(18, "Coordination Compounds",
  p("Indicate the complex/complex ion which did not show any geometrical isomerism:"),
  opts(r"\(\mathrm{[Co(NH_3)_4Cl_2]^+}\)", r"\(\mathrm{[CoCl_2(en)_2]}\)", r"\(\mathrm{[Co(NH_3)_3(NO_2)_3]}\)", r"\(\mathrm{[Co(CN)_5(NC)]^{3+}}\)"),
  ["D"],
  p(r"(1) \(\mathrm{[Co(NH_3)_4Cl_2]^+}\) show cis-trans isomerism.",
    r"(2) \(\mathrm{[CoCl_2(en)_2]}\) show cis-trans isomerism.",
    r"(3) \(\mathrm{[Co(NH_3)_3(NO_2)_3]}\) show fac-mer isomerism.",
    r"(4) \(\mathrm{[Co(CN)_5(NC)]^{3+}}\) can't show geometrical isomerism due to the presence of plane of symmetry."))

q(19, "Surface Chemistry",
  p("The sol given below with negatively charged colloidal particles is:"),
  opts(r"\(\mathrm{FeCl_3}\) added to hot water", r"\(\mathrm{AgNO_3}\) added to KI solution",
       r"KI added to \(\mathrm{AgNO_3}\) solution", r"\(\mathrm{Al_2O_3 \cdot xH_2O}\) in water"),
  ["B"],
  p(r"(1) \(\mathrm{FeCl_3}\) added to hot water gives \(\mathrm{Fe(OH)_3}\) sol: \(\mathrm{Fe(OH)_3 \mid Fe^{3+}}\), positive charge.",
    r"(2) When \(\mathrm{AgNO_3}\) is added to KI (KI in excess), \(\mathrm{AgI}\downarrow\) is formed: \(\mathrm{AgI \mid I^-}\), negative charge.",
    r"(3) When KI is added to \(\mathrm{AgNO_3}\) (\(\mathrm{AgNO_3}\) in excess), \(\mathrm{AgI}\downarrow\) is formed: \(\mathrm{AgI \mid Ag^+}\), positive charge.",
    r"(4) \(\mathrm{Al_2O_3 \cdot 2H_2O}\) in water gives \(\mathrm{Al(OH)_3 \mid Al^{3+}}\), positive charge."))

q(20, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the given reaction, identify 'X' and 'Y'",
    img(20, 9, (240, 1085, 880, 1185), "2-methylbutanal, CH3CH2CH(CH3)CHO, reacts with X and HCN/H2O to give the cyanohydrin CH3CH2CH(CH3)CH(OH)CN, which with LiAlH4 then H3O+ gives Y, the major product", level=L)),
  opts(r"X \(-\) \(\mathrm{HNO_3}\); Y \(-\) " + img(20, 9, (345, 1190, 520, 1290), "option 1, Y: CH3CH2CH(CH3)CH(OH)CH2NH2 drawn as a zig-zag chain with OH on the carbon next to a CH2NH2 group", level=L),
       r"X \(-\) \(\mathrm{HNO_3}\); Y \(-\) " + img(20, 9, (750, 1190, 910, 1280), "option 2, Y: CH3CH2CH(CH3)CH(OH)NH2 drawn as a zig-zag chain with OH and NH2 on the same carbon", level=L),
       r"X \(-\) NaOH; Y \(-\) " + img(20, 9, (322, 1290, 485, 1390), "option 3, Y: CH3CH2CH(CH3)CH(OH)NH2 drawn as a zig-zag chain with OH and NH2 on the same carbon", level=L),
       r"X \(-\) NaOH; Y \(-\) " + img(20, 9, (762, 1300, 930, 1390), "option 4, Y: CH3CH2CH(CH3)CH(OH)CH2NH2 drawn as a zig-zag chain with OH on the carbon next to a CH2NH2 group", level=L)),
  ["D"],
  p(img(20, 10, (170, 152, 850, 275), "2-methylbutanal with NaOH and HCN/H2O gives the cyanohydrin CH3CH2CH(CH3)CH(OH)CN, which with LiAlH4 then H3O+ gives the major product, a 1-amino-2-ol with CH2NH2 next to the CH(OH)", level=L)))

at(10)

q(21, "Equilibrium",
  p(r"The equilibrium constant \(\mathrm{K_C}\) at 298 K for the reaction \(\mathrm{A + B \rightleftharpoons C + D}\) is 100. Starting with an equimolar solution with concentrations of A, B, C and D all equal to 1 M, the equilibrium concentration of D is ______ \(\times 10^{-2}\) M. (Nearest integer).".replace("A + B", "A + B")),
  [], {"value": 182, "tolerance": 0},
  p(r"\(\mathrm{A + B \rightleftharpoons C + D}\), \(\mathrm{K_C = 100}\)",
    "Initially: A = 1, B = 1, C = 1, D = 1",
    r"At eq.: A = \((1 - x)\), B = \((1 - x)\), C = \((1 + x)\), D = \((1 + x)\)",
    r"\(\mathrm{K_C} = \left[\dfrac{1 + x}{1 - x}\right]^2 = 100\)",
    r"\(\dfrac{1 + x}{1 - x} = 10\), so \(1 + x = 10 - 10x\), \(11x = 9\), \(x = \dfrac{9}{11}\)",
    r"\([\mathrm{D}] = 1 + \dfrac{9}{11} = \dfrac{20}{11} = 1.818 = 1.82\) (approx) \(\Rightarrow 182 \times 10^{-2}\)",
    "Ans. 182"),
  note=NUM_NOTE % 1)

q(22, "Solutions",
  p(r"83 g of ethylene glycol dissolved in 625 g of water. The freezing point of the solution is ______K. (Nearest integer)",
    r"[Use : Molal freezing point depression constant of water = 1.86 K kg \(\mathrm{mol^{-1}}\)]",
    "Freezing point of water = 273 K",
    "Atomic masses : C : 12.0 u, O : 16.0 u, H : 1.0 u]"),
  [], {"value": 269, "tolerance": 0},
  p(r"\(\Delta T_f = i K_f \times m = 1 \times 1.86 \times \dfrac{83 \times 1000}{62 \times 625}\)",
    r"\(\Delta T_f = 3.98\)",
    "So, freezing point of solution = 273 – 3.98 = 269.02 = 269 K"),
  note=NUM_NOTE % 2)

at(11)

q(23, "Some Basic Concepts of Chemistry",
  p(r"100 mL of \(\mathrm{Na_3PO_4}\) solution contains 3.45 g of sodium. The molarity of the solution is __________ \(\times 10^{-2}\) mol \(\mathrm{L^{-1}}\). (Nearest integer)",
    r"[Atomic Masses – Na : 23.0 u, O : 16.0 u, P : 31.0 u]".replace(r"–", "–")),
  [], {"value": 50, "tolerance": 0},
  p(r"Number of mole of \(\mathrm{Na^+}\) ion \(= \dfrac{3.45}{23}\)",
    r"So number of mole of \(\mathrm{Na_3PO_4} = \dfrac{3.45}{3 \times 23} = 0.050\)",
    r"Molarity \(= \dfrac{0.050}{100} \times 1000 = 0.50 = 50 \times 10^{-2}\) M",
    "Ans. 50"),
  note=NUM_NOTE % 3)

q(24, "Chemical Kinetics",
  p(r"The reaction rate for the reaction",
    r"\(\mathrm{[PtCl_4]^{2-} + H_2O \rightleftharpoons [Pt(H_2O)Cl_3]^- + Cl^-}\)",
    "Was measured as a function of concentrations of different species. It was observed that",
    r"\(\dfrac{-d[\mathrm{PtCl_4^{2-}}]}{dt} = 4.8 \times 10^{-5}[\mathrm{PtCl_4^{2-}}] - 2.4 \times 10^{-3}[\mathrm{Pt(H_2O)Cl_3^-}][\mathrm{Cl^-}]\)",
    r"where square brackets are used to denote molar concentration. The equilibrium constant \(\mathrm{K_C}\) = __________. (Nearest integer)"),
  [], {"value": 50, "tolerance": 0},
  p(r"\(\mathrm{K_C} = \dfrac{K_f}{K_b} = \dfrac{4.8 \times 10^{-5}}{2.4 \times 10^{-3}} = 2 \times 10^{-2}\)",
    r"<strong>Note :</strong> NTA ans. is 50, but Reso ans. is \(2 \times 10^{-2}\)."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 2 x 10^-2)",
  note=NUM_NOTE % 4 + " The source prints \"Ans. (50)\" and, in its solution, \"NTA ans. is 50, but Reso ans. is 2 x 10^-2\"; its working gives K_f/K_b = 2 x 10^-2, not 50. NTA's answer, 50, is used. The source also writes the last term of the rate law with \"Cr-\" instead of Cl-.")

q(25, "Electrochemistry",
  p(r"For the galvanic cell,",
    r"\(\mathrm{Zn(s) + Cu^{2+}(0.02\,M) \rightarrow Zn^{2+}(0.04\,M) + Cu(s)}\)",
    r"\(\mathrm{E_{cell}}\) = ____________ \(\times 10^{-2}\) V. (Nearest integer)",
    r"[Use : \(E^0_{\mathrm{Cu/Cu^{2+}}} = -0.34\) V, \(E^0_{\mathrm{Zn/Zn^{2+}}} = -0.76\) V, \(\dfrac{2.303RT}{F} = 0.059\) V]"),
  [], {"value": 109, "tolerance": 0},
  p(r"Cell reaction \(\mathrm{Cu^{2+}(aq) + Zn \rightleftharpoons Cu(s) + Zn^{2+}(aq)}\), with \(\mathrm{[Cu^{2+}]} = 0.02\) M and \(\mathrm{[Zn^{2+}]} = 0.04\) M",
    r"\(E^0_{cell} = \left|E^0_{\mathrm{Cu^{2+}|Cu}} - E^0_{\mathrm{Zn^{2+}|Zn}}\right| = 0.34 - (-0.75) = 1.1\) V",
    r"\(E_{cell} = E^0_{cell} - \dfrac{0.059}{2}\log\dfrac{[\mathrm{Zn^{2+}}]}{[\mathrm{Cu^{2+}}]} = 1.1 - \dfrac{0.059}{2}\log\left(\dfrac{0.04}{0.02}\right)\)",
    r"\(= 1.1 - 0.03 \log 2 = 1.1 - 0.03 \times 0.30\)",
    r"\(= 1.0915 = 1.09\) V \(= 109 \times 10^{-2}\) V",
    "Ans = 109"),
  note=NUM_NOTE % 5 + " The working uses -0.75 V for the zinc potential where the question gives -0.76 V (1.1 V either way); the answer is not affected.")

q(26, "Hydrocarbons",
  p(r"A chloro compound \"A\"",
    "(i) forms aldehydes on ozonolysis followed by the hydrolysis.",
    "(ii) when vaporized completely 1.53 g of A, given 448 mL of vapour at STP.",
    "The number of carbon atoms in a molecules of compound A is_________."),
  [], {"value": 3, "tolerance": 0},
  p("448 mL of A gives 1.53 g of A",
    r"22400 mL gives \(\dfrac{1.53}{448} \times 22400\) g of A = 76.5 g",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}Cl \xrightarrow[Zn/H_2O]{O_3} CH_3CHO}\) (aldehyde)",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}Cl}\) has 3 carbon atoms and molecular mass = 76.5."),
  note=NUM_NOTE % 6)

q(27, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In the sulphur estimation 0.471 g of an organic compound gave 1.44 g of barium sulfate. The percentage of sulphur in the compound is ________%. (Nearest integer)",
    "(Atomic Mass of Ba = 137 u)"),
  [], {"value": 42, "tolerance": 0},
  p(r"233 g of \(\mathrm{BaSO_4}\) contains 32 g sulphur.",
    r"Amount of S in 1.44 g of \(\mathrm{BaSO_4} = \dfrac{32}{233} \times 1.44\)",
    r"So percentage of S in 0.471 g of organic compound \(= \dfrac{32}{233} \times \dfrac{1.44}{0.471} \times 100 = 42\%\)"),
  note=NUM_NOTE % 7)

at(12)

q(28, "Structure of Atom",
  p(r"A metal surface is exposed to 500 nm radiation. The threshold frequency of the metal for photoelectric current is \(4.3 \times 10^{14}\) Hz. The velocity of ejected electron is ____________\(\times 10^5\) \(\mathrm{ms^{-1}}\). (Nearest integer)",
    r"[Use : \(h = 6.63 \times 10^{-34}\) Js, \(m_e = 9.0 \times 10^{-31}\) Kg]"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\lambda = 500\,\mathrm{nm} \rightarrow \nu = \dfrac{c}{\lambda} = \dfrac{3 \times 10^8}{500 \times 10^{-9}} = 6 \times 10^{14}\) Hz",
    r"\(\nu_0 = 4.3 \times 10^{14}\) Hz",
    r"For PEE, \(h\nu = h\nu_0 + K\varepsilon\)",
    r"KE \(= h\nu - h\nu_0 = h(\nu - \nu_0) = 6.6 \times 10^{-34}(6 \times 10^{14} - 4.3 \times 10^{14}) = 6.6 \times 1.7 \times 10^{-20}\) J",
    r"K.E. \(= \dfrac{1}{2}mv^2\); \(v = \sqrt{\dfrac{2 \times K.E.}{m}}\)",
    r"\(v = \sqrt{\dfrac{2 \times 6.6 \times 1.7 \times 10^{-20}}{9.1 \times 10^{-31}}} = \sqrt{24.65 \times 10^{10}} = 5 \times 10^5\) m/s"),
  note=NUM_NOTE % 8)

q(29, "Coordination Compounds",
  p(r"The overall stability constant of the complex ion \(\mathrm{[Cu(NH_3)_4]^{2+}}\) is \(2.1 \times 10^{13}\). The overall dissociation constant is \(y \times 10^{-14}\). Then y is __________. (Nearest integer)"),
  [], {"value": 5, "tolerance": 0},
  p(r"Dissociation constant \(= \dfrac{1}{\text{stability constant}} = \dfrac{1}{2.1 \times 10^{13}} = \dfrac{100 \times 10^{-14}}{21}\)",
    r"\(= 4.7 \times 10^{-14} \approx 5 \times 10^{-11}\)",
    "Ans. 5"),
  note=NUM_NOTE % 9 + " The working's last line, \"5 x 10^-11\", should be 5 x 10^-14 (4.7 x 10^-14 rounds to y = 5); the answer is not affected.")

q(30, "Thermodynamics",
  p(r"For water \(\Delta_{vap}H = 41\) kJ \(\mathrm{mol^{-1}}\) at 373 K and 1 bar pressure. Assuming that water vapour is an ideal gas that occupies a much larger volume than liquid water, the internal energy changing during evaporation of water is ____________ kJ \(\mathrm{mol^{-1}}\).",
    r"[Use : R = 8.3 J \(\mathrm{mol^{-1}\,K^{-1}}\)]"),
  [], {"value": 38, "tolerance": 0},
  p(r"\(\mathrm{H_2O(l) \rightleftharpoons H_2O(g)}\); \(\Delta H_{vap} = 41\) kJ/mol",
    r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\(41 = \Delta U + (1)\dfrac{8.3}{1000} \times 373\)",
    r"\(\Delta U = 41 - 3.0959\)",
    r"\(\Delta U = 38\) kJ/mol."),
  note=NUM_NOTE % 10 + " The source prints R as 8.3 mol^-1 K^-1 (the unit J is missing); it is 8.3 J mol^-1 K^-1.")

paper.save()
