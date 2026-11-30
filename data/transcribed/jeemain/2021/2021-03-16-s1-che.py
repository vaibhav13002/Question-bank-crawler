"""16 Mar 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "The p-Block Elements",
  p(r"A group 15 element, which is a metal and forms a hydride with strongest reducing power among group 15 hydrides. The element is :"),
  opts(r"P", r"Bi", r"Sb", r"As"),
  ["B"],
  p(r"Reducing power of the group 15 hydrides increases down the group: \(\mathrm{NH_3 \lt PH_3 \lt AsH_3 \lt SbH_3 \lt BiH_3}\)."))

q(2, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Assertion A : Enol form of acetone [\(\mathrm{CH_3COCH_3}\)] exists in \(\lt\)0.1% quantity. However, the enol form of acetyl acetone [\(\mathrm{CH_3COCH_2OCCH_3}\)] exists in approximately 15% quantity.",
    r"Reason R : Enol form of acetylacetone is stabilized by intramolecular hydrogen bonding, which is not possible in enol form of acetone.",
    r"Choose the correct statement :"),
  opts(r"A is false but R is true", r"Both A and R are true and R is the correct explanation of A",
       r"A is true but R is false", r"Both A and R are true but R is not the correct explanation of A"),
  ["B"],
  p(img(2, 2, (170, 895, 1075, 1005), "keto form CH3-CO-CH2-CO-O-C2H5 converts to the enol form, a six-membered ring in which the enolic OH is hydrogen-bonded to the ester C=O oxygen, labelled the more stable enol form due to H-bonding", level=215)))

q(3, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Among the following, the aromatic compounds are :",
    img(3, 2, (170, 1060, 1090, 1150), "(A) a six-membered ring with two C=C and an exocyclic =CH2 (methylenecyclohexadiene), (B) benzene, (C) cyclopentadienyl anion (five-membered ring with two C=C and a negative charge on the sp3 carbon), (D) cyclopentadienyl cation (five-membered ring with two C=C and a positive charge on the sp3 carbon)", level=215),
    r"Choose the correct answer from the following options :"),
  opts(r"(A) and (B) only", r"(A), (B) and (C) only", r"(B), (C) and (D) only", r"(B) and (C) only"),
  ["D"],
  p(img(3, 2, (170, 1250, 340, 1355), "benzene (B) and the cyclopentadienyl anion (C)", level=215),
    "According to Huckel's rules, these are aromatic compounds."))

at(3)

q(4, "The d- and f-Block Elements",
  p(r"Given below are two statements :",
    r"<strong>Statement I :</strong> The \(\mathrm{E^\circ}\) value for \(\mathrm{Ce^{4+}/Ce^{3+}}\) is +1.74 V.",
    r"<strong>Statement II :</strong> Ce is more stable in \(\mathrm{Ce^{4+}}\) state than \(\mathrm{Ce^{3+}}\) state.",
    r"In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts(r"Both statement I and statement II are correct", r"Statement I is incorrect but statement II is correct",
       r"Both statement I and statement II are incorrect", r"Statement I is correct but statement II is incorrect"),
  ["D"],
  p(r"Option (4) is correct.", r"\(\mathrm{Ce^{4+}/Ce^{3+}}\) has a positive \(\mathrm{E^\circ_{RP}}\) value."))

q(5, "Hydrocarbons",
  p(r"Which of the following is Lindlar catalyst ?"),
  opts(r"Cold dilute solution of \(\mathrm{KMnO_4}\)", r"Partially deactivated palladised charcoal",
       r"Zinc chloride and HCl", r"Sodium and Liquid \(\mathrm{NH_3}\)"),
  ["B"],
  p(r"Lindlar's reagent is partially deactivated palladised charcoal."))

q(6, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In chromatography technique, the purification of compound is independent of :"),
  opts(r"Length of the column or TLC plate", r"Physical state of the pure compound",
       r"Mobility or flow of solvent system", r"Solubility of the compound"),
  ["B"],
  p(r"Theory Based"))

q(7, "Biomolecules",
  p(r"Which among the following pairs of Vitamins is stored in our body relatively for longer duration ?"),
  opts(r"Thiamine and Vitamin A", r"Vitamin A and Vitamin D", r"Thiamine and Ascorbic acid", r"Ascorbic acid and Vitamin D"),
  ["B"],
  p(r"Theory Based"))

q(8, "General Principles and Processes of Isolation of Elements",
  p(r"The process that involves the removal of sulphur from the ores is :"),
  opts(r"Roasting", r"Smelting", r"Leaching", r"Refining"),
  ["A"],
  p(r"Roasting is used for drying and conversion of sulphide ore to oxide."))

q(9, "Amines",
  p(r"Which of the following reaction DOES NOT involve Hoffmann bromamide degradation ?"),
  opts(img(9, 3, (200, 965, 700, 1072), "option 1: phenylacetamide C6H5-CH2-CO-NH2 with Br2, NaOH gives benzylamine C6H5-CH2-NH2", level=215),
       img(9, 3, (200, 1072, 700, 1155), "option 2: benzonitrile C6H5-CN with (i) KOH, H2O (ii) Br2, NaOH gives aniline C6H5-NH2", level=215),
       img(9, 3, (200, 1155, 700, 1244), "option 3: benzoyl chloride C6H5-CO-Cl with (i) NH3, NaOH (ii) Br2, NaOH gives aniline C6H5-NH2", level=215),
       img(9, 3, (200, 1230, 760, 1358), "option 4: benzyl methyl ketone C6H5-CH2-CO-CH3 with (i) Br2, NaOH/H+ (ii) NH3/heat (iii) LiAlH4/H2O gives benzylamine C6H5-CH2-NH2", level=215)),
  ["D"],
  p(img(9, 4, (170, 125, 1060, 245), "acetophenone C6H5-CO-CH3 with (1) Br2 + NaOH/heat, (2) NH3 gives benzamide C6H5-CO-NH2 (will not show Hoffmann bromamide reaction)", level=215)))

at(4)

q(10, "Chemical Bonding and Molecular Structure",
  p(r"Given below two statements : one is labelled as Assertion A and the other is labelled as <strong>Reason R :</strong>",
    r"<strong>Assertion A :</strong> The H\(-\)O\(-\)H bond angle in water molecule is \(104.5^\circ\).",
    r"<strong>Reason R :</strong> The lone pair \(-\) lone pair repulsion of electrons is higher than the bond pair \(-\) bond pair repulsion.",
    r"In the light of the above statements, choose the correct answer from the options given below :"),
  opts(r"Both A and R are true, and R is the correct explanation of A", r"Both A and R are true, but R is not the correct explanation of A",
       r"A is false but R is true", r"A is true but R is false"),
  ["A"],
  p(r"Water molecule: the oxygen atom is \(sp^3\) hybridised with the H-O-H angle \(104.5^\circ\).",
    r"Due to lp - lp repulsion the bond angle decreases."))

q(11, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(11, 4, (170, 700, 760, 842), "a lactone: a naphthalene-derived ring system (benzene ring fused to a six-membered ring with one C=C) with a five-membered lactone ring (ring O attached to a ring carbon, C=O in the ring), treated with (i) DIBAL-H, toluene, -78 C and (ii) H3O+ to give P (major product)", level=215),
    r"The product \"P\" in the above reaction is :"),
  opts(img(11, 4, (203, 870, 420, 985), "option 1: dihydronaphthalene with OH on the ring carbon next to the benzene ring and a CH2-CHO side chain on the adjacent carbon, ring C=C retained", level=215),
       img(11, 4, (633, 905, 870, 990), "option 2: dihydronaphthalene (ring C=C retained) with a CH2-COOH side chain", level=215),
       img(11, 4, (203, 985, 350, 1130), "option 3: dihydronaphthalene with an O-CHO (formate ester, O-C(=O)-H) group on the ring carbon next to the benzene ring and a methyl group on the adjacent carbon", level=215),
       img(11, 4, (633, 1055, 870, 1135), "option 4: tetralin (fully saturated six-membered ring fused to benzene) with a CH2-CHO side chain", level=215)),
  ["A"],
  p(img(11, 4, (170, 1170, 1075, 1300), "the lactone with DIBAL-H at -78 C / H3O+ gives the hydroxy aldehyde: dihydronaphthalene with OH on the carbon next to the benzene ring and a CH2-CHO side chain on the adjacent carbon", level=215)))

at(5)

q(12, "Haloalkanes and Haloarenes",
  p(img(12, 5, (150, 125, 1050, 225), "reaction A: 1-methylcyclohexanol (CH3 and OH on the same ring carbon) with 20% H3PO4 at 358 K gives A (major product); reaction B: 1-chloro-1-methylcyclohexane with 20% H3PO4 and (CH3)3CO- K+ gives B (major product)", level=215),
    r"The products \"A\" and \"B\" formed in above reactions are :"),
  opts(img(12, 5, (200, 255, 500, 360), "option 1: A is 1-methylcyclohexene (endocyclic double bond, CH3 on the alkene carbon); B is 1-methylcyclohexene", level=215),
       img(12, 5, (200, 370, 500, 475), "option 2: A is methylenecyclohexane (exocyclic =CH2); B is 1-methylcyclohexene", level=215),
       img(12, 5, (200, 485, 500, 590), "option 3: A is 1-methylcyclohexene; B is methylenecyclohexane (exocyclic =CH2)", level=215),
       img(12, 5, (200, 595, 500, 715), "option 4: A is methylenecyclohexane; B is methylenecyclohexane", level=215)),
  ["C"],
  p(img(12, 5, (160, 740, 900, 1035), "1-methylcyclohexanol with 20% H3PO4/heat (E1 reaction) goes through the tertiary carbocation to 1-methylcyclohexene (major Satyzeff alkene) plus methylenecyclohexane; 1-chloro-1-methylcyclohexane with (CH3)3CO- K+ /heat gives 1-methylcyclohexene plus methylenecyclohexane as the major Hoffman alkene", level=215)))

q(13, "The d- and f-Block Elements",
  p(r"Given below are two statement : One is labelled as Assertion A and the other is labelled as <strong>Reason R :</strong>",
    r"Assertion A : Size of \(\mathrm{Bk^{3+}}\) ion is less than \(\mathrm{Np^{3+}}\) ion.",
    r"Reason R : The above is a consequence of the lanthanoid contraction.",
    r"In the light of the above statements, choose the correct answer from the options given below :"),
  opts(r"A is true but R is false", r"Both A and R are true and R is the correct explanation of A",
       r"A is false but R is true", r"Both A and R are true but R is not the correct explanation of A"),
  ["A"],
  p(r"The general trend observed in the actinoids is a gradual decrease in the size of atoms or \(\mathrm{M^{3+}}\) ions across the series. This may be referred to as the actinoid contraction (like lanthanoid contraction). The contraction is, however, greater from element to element in this series resulting from poor shielding by 5f electrons. So size of \(\mathrm{_{97}Bk^{3+}}\) ion is less than that of \(\mathrm{_{93}Np^{3+}}\) due to actinoid contraction."),
  note="The source prints \"(NTA New answer given option (1))\" after the answer, i.e. NTA's updated key is option 1.")

at(6)

q(14, "Hydrogen",
  p(r"Given below are two statements :",
    r"<strong>Statement I :</strong> \(\mathrm{H_2O_2}\) can act as both oxidising and reducing agent in basic medium.",
    r"<strong>Statement II :</strong> In the hydrogen economy, the energy is transmitted in the form of dihydrogen.",
    r"In the light of the above statements, choose the correct answer from the options given below :"),
  opts(r"Statement I is false but statement II is true", r"Statement I is true but statement II is false",
       r"Both statement I and statement II are true", r"Both statement I and statement II are false"),
  ["C"],
  p(r"Theory Based"))

q(15, "Chemistry in Everyday Life",
  p(r"The functions of antihistamine are :"),
  opts(r"Analgesic and antacid", r"Antiallergic and Analgesic", r"Antacid and antiallergic", r"Antiallergic and antidepressant"),
  ["C"],
  p(r"Anti-Histamine acts as a Antiallergic and antacid."))

q(16, "The s-Block Elements",
  p(r"Given below are two statements :",
    r"<strong>Statement I :</strong> Both \(\mathrm{CaCl_2 \cdot 6H_2O}\) and \(\mathrm{MgCl_2 \cdot 8H_2O}\) undergo dehydration on heating.",
    r"<strong>Statement II :</strong> BeO is amphoteric whereas the oxides of other elements in the same group are acidic.",
    r"In the light of the above statements, choose the correct answer from the options given below :"),
  opts(r"Statement I is false but statement II is true", r"Both statement I and statement II are false",
       r"Statement I is true but statement II is false", r"Both statement I and statement II are true"),
  ["B"],
  p(r"\(\mathrm{MgCl_2 \cdot 6H_2O}\) is not made anhydrous by simple heating because it gets hydrolysed.",
    r"\(\mathrm{MgCl_2 \cdot 6H_2O \xrightarrow{\Delta} MgO + 5H_2O + 2HCl}\)",
    r"It is made anhydrous by heating in presence of dry HCl.",
    r"\(\mathrm{MgCl_2 \cdot 6H_2O \xrightarrow[dry\ HCl_{(g)}]{\Delta (calcination)} MgCl_2 + 6H_2O}\)",
    r"Among the oxides of alkaline earth metals, BeO is amphoteric while the other oxides are basic."))

at(7)

q(17, "The p-Block Elements",
  p(r"Match List - I with List - II :",
    r"<strong>List - I (Industrial process)</strong>", r"(a) Haber's process", r"(b) Ostwald's process", r"(c) Contact process", r"(d) hall-Heroult process",
    r"<strong>List - II (Application)</strong>", r"(i) \(\mathrm{HNO_3}\) synthesis", r"(ii) Aluminium extraction", r"(iii) \(\mathrm{NH_3}\) synthesis", r"(iv) \(\mathrm{H_2SO_4}\) synthesis",
    r"Choose the correct answer from the options given below :"),
  opts(r"(a) \(-\) (ii); (b) \(-\) (iii); (c) \(-\) (iv); (d) \(-\) (i)", r"(a) \(-\) (iv); (b) \(-\) (i); (c) \(-\) (ii); (d) \(-\) (iii)",
       r"(a) \(-\) (iii); (b) \(-\) (iv); (c) \(-\) (i); (d) \(-\) (ii)", r"(a) \(-\) (iii); (b) \(-\) (i); (c) \(-\) (iv); (d) \(-\) (ii)"),
  ["D"],
  p(r"Theory based."))

q(18, "Amines",
  p(img(18, 7, (160, 540, 640, 685), "aniline (benzene ring with NH2) treated with NaNO2, HCl at 273-278 K gives X, which with reagent A gives phenol (benzene ring with OH) as the major product", level=215),
    r"In the above chemical reaction, intermediate \"X\" and reagent/condition \"A\" are :"),
  opts(r"X \(-\) " + img(18, 7, (240, 705, 315, 828), "aniline, benzene ring with NH2", level=215) + r"; A \(-\) \(\mathrm{H_2O/NaOH}\)",
       r"X \(-\) " + img(18, 7, (240, 828, 315, 942), "aniline, benzene ring with NH2", level=215) + r"; A \(-\) \(\mathrm{H_2O/\Delta}\)",
       r"X \(-\) " + img(18, 7, (240, 954, 325, 1060), "benzenediazonium chloride, benzene ring with N2+ Cl-", level=215) + r"; A \(-\) \(\mathrm{H_2O/\Delta}\)",
       r"X \(-\) " + img(18, 7, (240, 1062, 325, 1186), "benzenediazonium chloride, benzene ring with N2+ Cl-", level=215) + r"; A \(-\) \(\mathrm{H_2O/NaOH}\)"),
  ["C"],
  p(img(18, 7, (165, 1205, 680, 1348), "aniline with NaNO2/HCl at 273-278 K gives benzenediazonium chloride (N2+ Cl-), which with H2O/heat gives phenol", level=215)))

at(8)

q(19, "Environmental Chemistry",
  p(r"The type of pollution that gets increased during the day time and in the presence of \(\mathrm{O_3}\) is :"),
  opts(r"Global warming", r"Oxidising smog", r"Acid rain", r"Reducing smog"),
  ["B"],
  p(r"Photochemical smog (oxidising smog) main components are ozone, nitric oxide, acrolein, formaldehyde.",
    r"Ref. : (NCERT Page No. 404)"))

q(20, "The p-Block Elements",
  p(r"Match List - I with List - II :",
    r"<strong>List - I (Name of oxo acid)</strong>", r"(a) Hypophosphorous acid", r"(b) Orthophosphoric acid", r"(c) Hypophosphoric acid", r"(d) Orthophosphorous acid",
    r"<strong>List - II (Oxidation state of 'P')</strong>", r"(i) +5", r"(ii) +4", r"(iii) +3", r"(iv) +2", r"(v) +1",
    r"Choose the correct answer from the options given below :"),
  opts(r"(a) \(-\) (v); (b) \(-\) (i); (c) \(-\) (ii); (d) \(-\) (iii)", r"(a) \(-\) (iv); (b) \(-\) (v); (c) \(-\) (ii); (d) \(-\) (iii)",
       r"(a) \(-\) (iv); (b) \(-\) (i); (c) \(-\) (ii); (d) \(-\) (iii)", r"(a) \(-\) (v); (b) \(-\) (iv); (c) \(-\) (ii); (d) \(-\) (iii)"),
  ["A"],
  p(r"Oxidation number of phosphorus:",
    r"(a) Hypophosphorous acid (\(\mathrm{H_3PO_2}\)): +1",
    r"(b) Orthophosphoric acid (\(\mathrm{H_3PO_4}\)): +5",
    r"(c) Hypophosphoric acid (\(\mathrm{H_4P_2O_6}\)): +4",
    r"(d) Orthophosphorous acid (\(\mathrm{H_3PO_3}\)): +3"))

q(21, "The Solid State",
  p(r"A certain element crystallises in a bcc lattice of unit cell edge, length 27 \(\mathrm{\AA}\). If the same element under the same conditions crystallises in the fcc lattice, the edge length of the unit cell in \(\mathrm{\AA}\) will be………",
    r"(Assume each lattice point has a single atom)",
    r"[Assume \(\sqrt{3}\) = 1.73, \(\sqrt{2}\) = 1.41]"),
  [], {"value": 33, "tolerance": 0},
  p(r"For bcc structure \(4r = \sqrt{3}\,a\), so \[ r = \frac{\sqrt{3} \times a_{(bcc)}}{4} \quad \ldots(1) \]",
    r"For fcc structure \(4r = \sqrt{2}\,a\), so \[ r = \frac{\sqrt{2} \times a_{(fcc)}}{4} \quad \ldots(2) \]",
    r"From eq. (1) and (2): \[ \frac{\sqrt{3} \times a_{(bcc)}}{4} = \frac{\sqrt{2} \times a_{(fcc)}}{4} \]",
    r"\[ a_{(fcc)} = \frac{\sqrt{3} \times a_{(bcc)}}{\sqrt{2}} = \frac{1.732 \times 27}{1.414} \]",
    r"\(a_{(fcc)} = 33\ \mathrm{\AA}\)"))

at(9)

q(22, "Some Basic Concepts of Chemistry",
  p(r"Complete combustion of 750 g of an organic compound provides 420 g of \(\mathrm{CO_2}\) and 210 g of \(\mathrm{H_2O}\). The percentage composition of carbon and hydrogen in organic compound is 15.3 and…………. respectively. (Round off to the Nearest Integer)."),
  [], {"value": 3, "tolerance": 0},
  p(r"This is a Liebeg method for estimation of carbon and H-percentage.",
    r"% of H-element \[ = \frac{2}{18} \times \frac{\text{Mass of } \mathrm{H_2O}}{\text{Mass of compound}} \times 100 = \frac{2}{18} \times \frac{210}{750} \times 100 = 3.11 \]"))

q(23, "Coordination Compounds",
  p(r"The equivalents of ethylene diamine required to replace the neutral ligands from the coordination sphere of the trans-complex of \(\mathrm{CoCl_3 \cdot 4NH_3}\) is…………… (Round off to the Nearest Integer)."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[Co(NH_3)_4Cl_2]Cl + 2en \longrightarrow [Co(en)_2Cl_2]Cl + 4NH_3}\)."))

q(24, "Chemical Kinetics",
  p(r"The decomposition of formic acid on gold surface follows first order kinetics. If the rate constant at 300 K is \(1.0 \times 10^{-3}\ \mathrm{s^{-1}}\) and the activation energy \(E_a\) = 11.488 kJ \(\mathrm{mol^{-1}}\), the rate constant at 200 K is………… \(\times 10^{-1}\). (Round off to the nearest Integer).",
    r"(Given : R = 8.314 J \(\mathrm{mol^{-1}\,K^{-1}}\))"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(T_1\) = 300 K, \(K_1 = 1 \times 10^{-3}\ \mathrm{s^{-1}}\); \(T_2\) = 200 K, \(K_2\) = ?",
    r"\[ \log\frac{K_2}{K_1} = \frac{E_a}{2.303\,R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right] \]",
    r"\[ \log\frac{K_2}{10^{-3}} = \frac{11.488 \times 10^{3}}{2.303 \times 8.314} \times \left(\frac{-1}{600}\right) \]",
    r"\[ \log\frac{10^{-3}}{K_2} = 1 = \log 10 \]",
    r"\[ \frac{10^{-3}}{K_2} = 10 \]",
    r"\(K_2 = \dfrac{10^{-3}}{10} = 10^{-4} = 10 \times 10^{-5}\ \mathrm{s^{-1}}\)"),
  status="NEEDS_REVIEW",
  note="The question asks for the value in units of \\(\\times 10^{-1}\\), but the solution works out \\(K_2 = 10 \\times 10^{-5}\\ \\mathrm{s^{-1}}\\) (= \\(10^{-4}\\ \\mathrm{s^{-1}}\\)) and gives the answer 10. The printed unit \\(10^{-1}\\) does not match the working (the original question probably reads \\(\\times 10^{-5}\\)). The printed question and answer are kept.")

q(25, "Solutions",
  p(r"\(\mathrm{AB_2}\) is 10% dissociated in water to \(\mathrm{A^{2+}}\) and \(\mathrm{B^-}\). The boiling point of a 10.0 molar aqueous solution of \(\mathrm{AB_2}\) is …………°C. (Round off to the Nearest Integer).",
    r"[Given : Molar elevation constant of water \(K_b\) = 0.5 K kg \(\mathrm{mol^{-1}}\) boiling point of pure water = 100°C]"),
  [], {"value": 106, "tolerance": 0},
  p(r"\(\Delta T_b = i K_b m\)",
    r"\(i = 1 + (n-1)\alpha\) {For \(\mathrm{AB_2}\), n = 3 and \(\alpha\) = 10%}",
    r"\(i = 1 + (3-1) \times 0.1 = 1.2\)",
    r"\(\Delta T_b = 1.2 \times 0.5 \times 10 = 6\)",
    r"\(T_b - T_b^0 = 6\)",
    r"\(T_b - 100 = 6\)",
    r"\(T_b = 106\,^\circ\mathrm{C}\)"),
  note="The question says \"10.0 molar\" but the solution treats the concentration as molality (m = 10).")

q(26, "Redox Reactions",
  p(r"\[ 2\mathrm{MnO_4^-} + b\mathrm{C_2O_4^{2-}} + c\mathrm{H^+} \rightarrow x\mathrm{Mn^{2+}} + y\mathrm{CO_2} + 2\mathrm{H_2O} \]",
    r"If the above equation is balanced with integer coefficients, the value of c is………… (Round off to the Nearest integer)."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(2\mathrm{MnO_4^-}_{(aq)} + 5\mathrm{C_2O_4^{2-}}_{(aq)} + 16\mathrm{H^+}_{(aq)} \rightarrow 2\mathrm{Mn^{2+}}_{(aq)} + 10\mathrm{CO_{2(g)}} + 8\mathrm{H_2O_{(l)}}\)"))

q(27, "Structure of Atom",
  p(r"When light of wavelength 248 nm falls on a metal of threshold energy 3.0 eV, the de-Broglie wavelength of emitted electrons is………Å. (Round off to the Nearest Integer).",
    r"[Use : \(\sqrt{3}\) = 1.73, h = \(6.63 \times 10^{-34}\) Js, \(m_e = 9.1 \times 10^{-31}\) kg; c = \(3.0 \times 10^{8}\ \mathrm{ms^{-1}}\); 1 eV = \(1.6 \times 10^{-19}\) J]"),
  [], {"value": 9, "tolerance": 0},
  p(r"\(E = \dfrac{12400}{\lambda_{\mathrm{\AA}}} = \dfrac{12400}{2480} = 5\) eV",
    r"\(E = \phi + K.E.\), so \(5 = 3 + KE\), \(KE = 2\) eV",
    r"\[ \lambda = \sqrt{\frac{150}{V}} = \sqrt{\frac{150}{2}} = 8.6\ \mathrm{\AA} \]"))

q(28, "Equilibrium",
  p(r"For the reaction \(\mathrm{A(g) \rightleftharpoons B(g)}\) at 495 K, \(\Delta_r G^\circ\) = \(-\)9.478 kJ \(\mathrm{mol^{-1}}\).",
    r"If we start the reaction in a closed container at 495 K with 22 millimoles of A, the amount of B in the equilibrium mixture is……… milimoles. (Round off to the Nearest Integer).",
    r"[R = 8.314 J \(\mathrm{mol^{-1}\,K^{-1}}\); ln 10 = 2.303]"),
  [], {"value": 20, "tolerance": 0},
  p(r"\(\Delta G^\circ = -2.303\,RT \log\dfrac{[B]}{[A]}\)",
    r"\[ \frac{9.478 \times 1000}{2.303 \times 8.314 \times 495} = \log\frac{[B]}{[A]} \]",
    r"\(1 = \log\dfrac{[B]}{[A]}\), so \(\dfrac{n_B}{n_A} = 10\)",
    r"\(\mathrm{A(g) \rightleftharpoons B(g)}\): at t = 0, 22 and 0; at t = t, \(22 - x\) and \(x\).",
    r"\(K_{eq} = \dfrac{[B]}{[A]} = \dfrac{x}{22 - x} = 10\), so x = 20 and millimoles of B = 20."))

at(10)

q(29, "Solutions",
  p(r"A 6.50 molar solution of KOH(aq.) has a density of 1.89 g \(\mathrm{cm^{-3}}\). The molarity of the solution is………… mol \(\mathrm{dm^{-3}}\).",
    r"(Round off to the Nearest Integer).",
    r"[Atomic masses : K : 39.0 u; O : 16.0 u; H : 1.0 u]"),
  [], {"value": 9, "tolerance": 0},
  p(r"Molality \(m = \dfrac{M \times 1000}{1000 \times d - M \times M_{solute}}\)",
    r"\[ \Rightarrow 6.50 = \frac{M \times 1000}{1000 \times 1.89 - M \times 56} \]",
    r"\[ \Rightarrow 6.50 = \frac{1000\,M}{1890 - 56M} \]",
    r"\(12285 - 364M = 1000M\)",
    r"\(1364M = 12285\)",
    r"\(M = \dfrac{12285}{1364}\)",
    r"\(M = 9\ \mathrm{M} = 9\ \mathrm{mol\,dm^{-3}}\)"),
  status="NEEDS_REVIEW",
  note="The question calls the 6.50 value a \"molar\" solution and asks for the molarity, but the solution treats 6.50 as the molality (it finds the molarity 9 from the molality 6.50). As printed the question is inconsistent with its own answer (the original most likely says 6.50 molal).")

q(30, "Equilibrium",
  p(r"Two salts \(\mathrm{A_2X}\) and MX have the same value of solubility product of \(4.0 \times 10^{-12}\). The ratio of their molar solubilities i.e. \(\dfrac{S(\mathrm{A_2X})}{S(\mathrm{MX})}\) = ………",
    r"(Round off to the Nearest Integer)."),
  [], {"value": 50, "tolerance": 0},
  p(r"\(K_{sp}\) (\(\mathrm{A_2X}\)) = \(4S_1^3 = 4 \times 10^{-12}\) : \(S_1 = 10^{-4}\) M",
    r"\(K_{sp}\) (MX) = \(S_2^2 = 4 \times 10^{-12}\) : \(S_2 = 2 \times 10^{-6}\) M",
    r"\[ \frac{S(\mathrm{A_2X})}{S(\mathrm{MX})} = \frac{S_1}{S_2} = \frac{10^{-4}}{2 \times 10^{-6}} = 50 \]"))

paper.save()
