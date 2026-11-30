"""6 Sep 2020 Shift 2, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The IUPAC name of the following compound is:",
    img(1, 3, (230, 395, 430, 545), "benzene ring with CH2OH at the top, NH2 at the upper right, CHO at the bottom and NO2 at the lower left", level=215)),
  opts("2-nitro-4-hydroxymethyl-5 amino benzaldehyde", "3-amino-4-hydroxymethyl-5-nitrogenzaldehyde",
       "4-amino-2-formyl-5-hydroxymethyl nitrogenzene", "5-amino-4-hydroxymethyl-2-nitrobenzaldehyde"),
  ["D"],
  p(img(1, 3, (165, 710, 350, 860), "the same compound numbered from the CHO carbon as C-1: NO2 on C-2, CH2OH on C-4, NH2 on C-5", level=215),
    "5-Amino-4-(hydroxymethyl)-2-nitro benzene carbaldehyde."))

q(2, "Practical Chemistry",
  p("Match the following :",
    "<strong>Test / Method</strong>", "(i) Lucas Test", "(ii) Dumas method", "(iii) Kjeldahl's method", "(iv) Hinsberg Test",
    "<strong>Reagent</strong>", r"(a) \(\mathrm{C_6H_5SO_2Cl}\)/aq. KOH", r"(b) \(\mathrm{HNO_3/AgNO_3}\)", r"(c) \(\mathrm{CuO/CO_3}\)",
    r"(d) Conc. HCl and \(\mathrm{ZnCl_2}\)", r"(e) \(\mathrm{H_2SO_4}\)"),
  opts("(i)-(d), (ii)-(c), (iii)-(b), (iv)-(e)", "(i)-(d), (ii)-(c), (iii)-(e), (iv)-(a)",
       "(i)-(b), (ii)-(a), (iii)-(c), (iv)-(d)", "(i)-(b), (ii)-(d), (iii)-(e), (iv)-(a)"),
  ["B"],
  p(r"(I) Lucas reagent \(\rightarrow\) Only \(\mathrm{ZnCl_2}\)/Conc.HCl",
    r"(II) Dumas method \(\rightarrow\) \(\mathrm{CuO}/\Delta\)",
    r"(III) Kjeldahl's method \(\rightarrow\) Conc. \(\mathrm{H_2SO_4}/\Delta\)",
    r"(IV) Heinsberg reagent \(\rightarrow\) \(\mathrm{C_6H_5\,SO_2Cl}\) / aq.NaOH"))

at(4)

q(3, "Coordination Compounds",
  p(r"For a \(\mathrm{d^4}\) metal ion in an octahedral field, the correct electronic configuration is:"),
  opts(r"\(t_{2g}^{4}e_g^{0}\) when \(\Delta_O \lt P\)", r"\(t_{2g}^{3}e_g^{1}\) when \(\Delta_O \gt P\)",
       r"\(t_{2g}^{3}e_g^{1}\) when \(\Delta_O \lt P\)", r"\(e_g^{2}t_{2g}^{2}\) when \(\Delta_O \lt P\)"),
  ["C"],
  p(r"For \(\mathrm{d^4}\) configuration if \(\Delta_O \lt P\) the electronic configuration is \(t_{2g}^{3}, e_g^{1}\)."))

q(4, "General Principles and Processes of Isolation of Elements",
  p("The element that can be refined by distillation is:"),
  opts("zinc", "tin", "gallium", "nickel"),
  ["A"],
  p("Zn, Cd &amp; Hg are purified by fractional distillation process."))

q(5, "The d- and f-Block Elements",
  p("Mischmetal is an alloy consisting mainly of:"),
  opts("Lanthanoid metals", "lanthanoid and actinoid metals", "actinoid metal", "actinoid and transition metals"),
  ["A"],
  p(r"Misch metal consists of Lanthanide metal (\(\approx\)95%) and iron (\(\approx\)5%) and traces of S, C, Ca and Al."))

q(6, "Hydrogen",
  p(r"Dihydrogen of high purity (\(\gt\)99.95%) is obtained through:"),
  opts(r"The electrolysis of warm \(\mathrm{Ba(OH)_2}\) solution using Ni elecrrodes.",
       "The electrolysis of brine solution.",
       "The reaction of Zn with dilute HCl.",
       "The electrolysis of acidified water using Pt electrodes."),
  ["A"],
  p(r"Dihydrogen of high degree of purity (\(\gt\)99.95%) is obtained by the electrolysis of warm aqueous barium hydroxide solution between nickel electrodes."),
  note="The source prints \"elecrrodes\" in option (1), a typo for electrodes; kept as printed.")

q(7, "Haloalkanes and Haloarenes",
  p("The increasing order of the boiling points of the major products A, B and C of the following reactions will be:",
    img(7, 4, (165, 960, 650, 1300), "three alkene reactions with HBr: (a) 1-butene with HBr and benzoyl peroxide gives A; (b) 2-methylpropene with HBr gives B; (c) 2-butene with HBr gives C", level=215)),
  opts(r"\(\mathrm{A \lt B \lt C}\)", r"\(\mathrm{A \lt C \lt B}\)", r"\(\mathrm{B \lt C \lt A}\)", r"\(\mathrm{C \lt A \lt B}\)"),
  ["C"],
  p(img(7, 5, (165, 135, 600, 375), "(a) 1-butene with HBr/peroxide gives 1-bromobutane (A); (b) 2-methylpropene with HBr gives tert-butyl bromide (B); (c) 2-butene with HBr gives 2-bromobutane (C)", level=215),
    "The boiling points of isomeric halo alkanes decrease with increase in branching."))

at(5)

q(8, "The s-Block Elements",
  p(r"Match the following compounds (Column-I) with their uses (Column-II):",
    "<strong>Column - I</strong>", r"(I) \(\mathrm{Ca(OH)_2}\)", r"(II) NaCl", r"(III) \(\mathrm{CaSO_4 \cdot \frac{1}{2}H_2O}\)", r"(IV) \(\mathrm{CaCO_3}\)",
    "<strong>Column - II</strong>", "(A) casts of statues", "(B) white wash", "(C) antacid", "(D) washing soda preparation"),
  opts("(I)-(D), (II)-(A), (III)-(C), (IV)-(B)", "(I)-(B), (II)-(D), (III)-(A), (IV)-(C)",
       "(I)-(D), (II)-(D), (III)-(B), (IV)-(A)", "(I)-(B), (II)-(C), (III)-(D), (IV)-(A)"),
  ["B"],
  p(r"(i) \(\mathrm{Ca(OH)_2}\) is used in white wash.",
    "(ii) Plaster of paris is used in making of molds for plaster statues.",
    "(iii) NaCl is used in preparation of washing soda.",
    r"(iv) A suspension of \(\mathrm{Mg(OH)_2}\) in water is used in medicine as an antacid under name of milk of magnesia."),
  note="The solution's items (i) to (iv) are not in the order of the question's items (I) to (IV) (it describes plaster of Paris second and NaCl third, and gives Mg(OH)2 rather than CaCO3 as the antacid), but they agree with the key, option 2. Option (3) of the question is printed as \"(II)-(D)\" for both (I) and (II) in the source and is kept as printed.")

q(9, "Solutions",
  p(r"A set of solutions is prepared using 180 g of water as a solvent and 10 g of different non-volatile solutes A, B and c. The relative lowering of vapour pressure in the presence of these solutes are in the order [Given, molar mass of A = 100 g \(\mathrm{mol^{-1}}\); B = 200 g \(\mathrm{mol^{-1}}\); C = 10,000 g \(\mathrm{mol^{-1}}\)]"),
  opts(r"\(\mathrm{A \gt B \gt C}\)", r"\(\mathrm{B \gt C \gt A}\)", r"\(\mathrm{C \gt B \gt A}\)", r"\(\mathrm{A \gt C \gt B}\)"),
  ["A"],
  p("Relative lowering in vapour pressure depends on no. of mole of solute greater the no. of mole of solute greater in RLVP and smaller will be vapour pressure.",
    r"So order of vapour pressure is \(\mathrm{B \gt C \gt A}\)."))

at(6)

q(10, "Equilibrium",
  p(r"The value of \(K_C\) us 64 at 800 K for the reaction",
    r"\(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2\,NH_3(g)}\)",
    r"The value of \(K_c\) for the following reaction is:",
    r"\(\mathrm{NH_3(g) \rightarrow \frac{1}{2}\,N_2(g) + \frac{3}{2}\,H_2(g)}\)"),
  opts(r"\(1/64\)", r"\(8\)", r"\(1/4\)", r"\(1/8\)"),
  ["D"],
  p(r"\(\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}\)",
    r"\[K_C = \frac{[\mathrm{NH_3}]^2}{[\mathrm{N_2}][\mathrm{H_2}]^3} = 64\]",
    "For the reaction",
    r"\(\mathrm{NH_3(g) \rightleftharpoons \frac{1}{2}\,N_2(g) + \frac{3}{2}\,H_2(g)}\)",
    r"\[K'_C = \frac{[\mathrm{N_2}]^{1/2}[\mathrm{H_2}]^{3/2}}{[\mathrm{NH_3}]} = \frac{1}{\sqrt{K_C}} = \frac{1}{\sqrt{64}} = \frac{1}{8}\]"),
  note="The source prints \"us\" for \"is\" in the question; kept as printed.")

q(11, "Polymers",
  p(r"The correct match between Item - I and Item - II is:",
    "<strong>Item - I</strong>", "(a) Natural rubber", "(b) Neoprene", "(c) Buna-N", "(d) Buna-S",
    "<strong>Item - II</strong>", r"(I) 1, 3-butadiene + styrene", r"(II) 1, 3-butadiene", "(III) Chloroprene", "(IV) Isoprene"),
  opts("(a)-(IV), (b)-(III), (c)-(II), (d)-(I)", "(a)-(III), (b)-(IV), (c)-(II), (d)-(I)",
       "(a)-(IV), (b)-(III), (c)-(I), (d)-(II)", "(a)-(III), (b)-(IV), (c)-(I), (d)-(II)"),
  ["A"],
  p(img(11, 6, (165, 950, 970, 1385), "isoprene polymerises by 1,4 addition to cis-polyisoprene (natural rubber); chloroprene gives neoprene; 1,3-butadiene with acrylonitrile (copolymerisation) gives Buna-N; 1,3-butadiene with styrene (with Na, heat) gives Buna-S", level=215)))

at(7)

q(12, "The Solid State",
  p(r"A crystal is made up of metal ions \(\mathrm{M_1}\) and \(\mathrm{M_2}\) and oxide ions. Oxide ions form a ccp lattice structure. The cation \(\mathrm{M_1}\) occupies 50% of octahedral voids and the cation \(\mathrm{M_2}\) occupies 12.5% of tetrahedral voids of oxide lattice. The oxidation numbers of \(\mathrm{M_1}\) and \(\mathrm{M_2}\) are, respectively:"),
  opts(r"\(+1, +3\)", r"\(+3, +1\)", r"\(+2, +4\)", r"\(+4, +2\)"),
  ["C"],
  p(r"In the ccp lattice of oxide ions effective number of \(\mathrm{O^{-2}}\) ions \(= 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4\)",
    "In the ccp lattice,",
    "No. of octahedral voids = 4",
    "No. of tetrahedral voids = 8",
    r"Given \(\mathrm{M_1}\) atoms occupies 50% of octahedral voids and \(\mathrm{M_2}\) atoms occupies 12.5 of tetrahedral voids",
    r"No. of \(\mathrm{M_1}\) metal atoms \(= 4 \times \frac{50}{100} = 2\)",
    r"No. of \(\mathrm{M_2}\) metal atoms \(= 8 \times \frac{12.5}{100} = 1\)",
    r"\(\therefore\) Formula of the compound \(= \mathrm{(M_1)_2(M_2)O_4}\)",
    r"\(\therefore\) Oxidation states of metals M1 &amp; M2 respectively are +2 and +4."))

q(13, "Amines",
  p("Which of the following compounds can be prepared in good yield by Gabriel phthalimide synthesis?"),
  [{"label": "A", "body": img(13, 7, (200, 720, 460, 855), "phenylacetamide: a benzene ring attached to CH2-C(=O)-NH2", level=215)},
   {"label": "B", "body": img(13, 7, (630, 715, 760, 848), "aniline: a benzene ring with NH2", level=215)},
   {"label": "C", "body": r"\(\mathrm{CH_3{-}CH_2{-}NHCH_3}\)"},
   {"label": "D", "body": img(13, 7, (630, 852, 760, 995), "benzylamine: a benzene ring with CH2NH2", level=215)}],
  ["D"],
  p(r"From Gabriel phthalimide reaction, 1\(^\circ\) Amine can be prepared.",
    img(13, 7, (165, 1055, 800, 1385), "Gabriel synthesis: phthalimide with KOH gives the potassium salt (N anion); with R-X by SN2 gives N-alkylphthalimide; with hydrazine (NH2-NH2) gives R-NH2 and phthalhydrazide", level=215)))

at(8)

q(14, "The p-Block Elements",
  p(r"Reaction of an inorganic sulphite X with dilute \(\mathrm{H_2SO_4}\) generates compound Y. Reaction of Y with NaOH gives X. Further, the reaction of X with Y and water affords compound Z. Y and X, respectively, are:"),
  opts(r"\(\mathrm{SO_2}\) and \(\mathrm{Na_2SO_3}\)", r"S and \(\mathrm{Na_2SO_3}\)", r"\(\mathrm{SO_2}\) and \(\mathrm{NaHSO_3}\)", r"\(\mathrm{SO_3}\) and \(\mathrm{NaHSO_3}\)"),
  ["C"],
  p(r"\(\mathrm{\underset{'X'}{NaHSO_3} + dil.\,H_2SO_4 \longrightarrow \underset{'Y'}{SO_2} \xrightarrow{NaOH} \underset{'X'}{NaHSO_3} \xrightarrow{dil.\,H_2SO_4} SO_2}\)"))

q(15, "Some Basic Concepts of Chemistry",
  p(r"The average molar mass of chlorine is 35.5 g \(\mathrm{mol^{-1}}\). The ratio of \(\mathrm{^{35}Cl}\) to \(\mathrm{^{37}Cl}\) in naturally occurring chlorine is close to:"),
  opts("3 : 1", "4 : 1", "2 : 1", "1 : 1"),
  ["A"],
  p(r"Molar ratio: \(\mathrm{^{35}Cl}\) is \(x\), \(\mathrm{^{37}Cl}\) is \(1 - x\)",
    r"\(M_{avg.} = 35 \times x + 37(1 - x) = 35.5\)",
    r"\(35x + 37 - 37x = 35.5\)",
    r"\(2x = 1.5\)",
    r"\(x = \frac{3}{4}\)",
    r"So, ratio of \(\mathrm{^{35}Cl : {^{37}Cl}} = 3 : 1\)"))

q(16, "The p-Block Elements",
  p(r"The reaction of NO with \(\mathrm{N_2O_4}\) at 250 K gives:"),
  opts(r"\(\mathrm{N_2O_5}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{N_2O_3}\)", r"\(\mathrm{N_2O}\)"),
  ["C"],
  p(r"\(\mathrm{2NO + N_2O_4 \longrightarrow 2N_2O_3}\)"))

q(17, "Electrochemistry",
  p(r"For the given cell;  \(\mathrm{Cu(s)|Cu^{2+}\,(C_1M)||Cu^{2+}(C_2M)|Cu(s)}\)",
    r"change in Gibbs energy (\(\Delta G\)) is negative, if:"),
  opts(r"\(C_2 = \frac{C_1}{\sqrt{2}}\)", r"\(C_2 = \sqrt{2}\,C_1\)", r"\(C_1 = C_2\)", r"\(C_1 = 2\,C_2\)"),
  ["B"],
  p(r"For concentration cell \(E^\circ_{cell} = 0\)",
    r"<strong>Anode :</strong> \(\mathrm{Cu(s) \longrightarrow Cu^{2+}(aq)_A}\)",
    r"<strong>Cathode :</strong> \(\mathrm{Cu^{2+}(aq)_C \longrightarrow Cu(s)}\)",
    r"<strong>Overall :</strong> \(\mathrm{Cu^{2+}(aq)_C \longrightarrow Cu^{2+}(aq)_A}\)",
    r"As \(\Delta G = -nF\,E_{cell}\)",
    r"If \(\Delta G = -\)ve then \(E_{cell}\) is positive.",
    r"\[E_{cell} = E^\circ_{cell} - \frac{0.059}{2}\log\frac{C_1}{C_2}\]",
    r"\[E_{cell} = \frac{-0.059}{2}\log\frac{C_1}{C_2}\]",
    r"\(E_{cell} \gt 0 \;\Rightarrow\; C_2 \gt C_1\)"))

at(9)

q(18, "Biomolecules",
  p("Which one of the following statement is not true?"),
  opts(r"Lactose contains \(\alpha\)-glycosidic linkage between \(\mathrm{C_1}\) of galactose and \(\mathrm{c_4}\) of glucose",
       r"On acid hydrolysis, lactose gives one molecule of D(+) \(-\) glucose and one molecule of D(+)-galactose.",
       r"Lactose is a reducing sugar and it gives Fehling's test.",
       r"Lactose (\(\mathrm{C_{11}H_{22}O_{11}}\)) is a disaccharide and it contains 8 hydroxyl groups."),
  ["A"],
  p(img(18, 9, (165, 590, 600, 770), "lactose: a galactose ring and a glucose ring joined by an oxygen bridge from C-1 of galactose to C-4 of glucose, each ring with its CH2OH (C-6), OH and H groups", level=215),
    "The linkage is between C-1 of Galactose and C-4 of Glucose",
    r"Lactose (Milk sugar) \(\mathrm{\xrightarrow{H_3O^{\oplus}}}\) \(\beta\)-galactose + \(\beta\)-glucose  (\(\mathrm{C_{12}H_{22}O_{11}}\))",
    "It is hydrolysed by dilute acids or by the enzyme lactase, to an equimolecular mixture of D(+)-glucose and D(+)-galactose. Lactose is a reducing sugar."),
  note="The source prints the formula of lactose as C11H22O11 in option (4) and C12H22O11 in the solution; the correct formula is C12H22O11. The key is option 1, which is the false statement (the linkage is beta, not alpha).")

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct match between Item - I (starting material) and Item-II (reagent) for the preparation of benzaldehyde is:",
    "<strong>Item-I</strong>", "(I) Benzene", "(II) Benzonitrile", "(III) Benzoyl Chloride",
    "<strong>Item-II</strong>", r"(P) HCl and \(\mathrm{SnCl_2}\), \(\mathrm{H_3O^+}\)", r"(Q) \(\mathrm{H_2}\), Pd-\(\mathrm{BaSO_4}\),S and quinoline", r"(R) Co, HCl and \(\mathrm{AlCl_3}\)"),
  opts("(I)-(R), (II)-(Q) and (III)-(P)", "(I)-(Q), (II)-(R) and (III)-(P)", "(I)-(P), (II)-(Q) and (III)-(R)", "(I)-(R), (II)-(P) and (III)-(Q)"),
  ["D"],
  p(img(19, 10, (165, 135, 800, 470), "benzene with Ca+HCl/AlCl3 gives benzaldehyde (Gatterman-Koach reaction); benzonitrile with SmCl2+HCl then H3O+ gives benzaldehyde (Stephan reduction); benzoyl chloride type step with Ca+HCl/AlCl3 gives benzaldehyde (Rosenmund reduction)", level=215)),
  note="The source's solution prints the reagents garbled (\"Ca+HCl\" for CO + HCl, \"SmCl2\" for SnCl2, and the Rosenmund step drawn from benzene instead of benzoyl chloride); the key is option 4.")

at(10)

q(20, "General Principles and Processes of Isolation of Elements",
  p(r"For a reaction,",
    r"\(\mathrm{4\,M(s) + nO_2(g) \rightarrow 2\,M_2O_n(s)}\)",
    "The free energy change is plotted as a function of temperature. The temperature below which the oxide is stable could be inferred from the plot as the point at which:"),
  opts("the slope change from positive to zero", "the slope changes from negative to positive",
       "The free energy change shows a change from negative to positive value", "the slope changes from positive to negative"),
  ["C"],
  p(r"For oxide to be stable its \(\Delta G\) value should be negative."))

q(21, "Classification of Elements and Periodicity in Properties",
  p("The atomic number of Unnilunium is______"),
  [],
  {"value": 101, "tolerance": 0},
  p("According to IUPAC convention for naming of elements with atomic number more than 100, different digits are written in order and at the end ium is added. For digits following naming is used.",
    "0-nil", "1-un", "2-bi", "3-tri", "and so on..."))

at(11)

q(22, "Chemical Kinetics",
  p(r"The rate of a reaction decreased by 3.555 times when the temperature was changed from 40\(^\circ\)C to 30\(^\circ\)C. The activation energy (in kJ \(\mathrm{mol^{-1}}\)) of the reaction is_________",
    r"Take; R = 8314 J \(\mathrm{mol^{-1}\,K^{-1}}\) ln 3.555 = 1.268"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\[\log\left(\frac{k_2}{k_1}\right) = \frac{E_a}{2.303R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\]",
    r"\[\log(3.555) = \frac{E_a}{2.303R}\left[\frac{1}{303} - \frac{1}{313}\right]\]",
    r"\(1.268 \times 8.314 \times 303 \times 313 = 10\,E_a\)",
    r"So, \(E_a = 100\) kJ"),
  note="The source gives R = 8314 J/mol/K (a typo for 8.314) and uses log in the solution where the data are for ln; the answer 100 kJ/mol is unaffected.")

q(23, "Surface Chemistry",
  p(r"For Freundlich adsorption isotherm, a plot of log (x/m) y(-axis) and log p (x-axis) gives a straight line. the intercept and slope for the line is 0.4771 and 2, respectively. The mass of gas, adsorbed per gram of adsorbent if the initial pressure is 0.04 atm is______\(\times 10^{-4}\)g.",
    r"(log 3 = 0.4771)"),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\[\left(\frac{x}{m}\right) = k(P)^{1/n}\]",
    r"\[\log\left(\frac{x}{m}\right) = \log k + \frac{1}{n}\log P\]",
    r"Slope \(= \frac{1}{n} = 2\), so \(n = \frac{1}{2}\).",
    r"Intercept \(\Rightarrow \log k = 0.477\), so \(k = \mathrm{Antilog}(0.477) = 3\)",
    r"So \(\left(\frac{x}{m}\right) = k(P)^{1/n} = 3[0.04]^2 = 48 \times 10^{-4}\)",
    img(23, 11, (750, 730, 1040, 970), "plot of log(x/m) on the vertical axis against log P on the horizontal axis: a straight line of slope 2 with intercept log k = 0.477", level=215)))

q(24, "Alcohols, Phenols and Ethers",
  p(r"A solution of phenol in chloroform when treated with aqueous NaOH gives compound P as a major product. The mass percentage of carbon in P is_______.",
    "(to the nearest integer)",
    "(Atomic mass : C = 12; H = 1; O = 16)"),
  [],
  {"value": 69, "tolerance": 0},
  p("<strong>Reimer-Tiemann formylation reaction :</strong>",
    img(24, 12, (165, 165, 720, 360), "phenol with (1) CHCl3/NaOH/heat and (2) H+ gives salicylaldehyde (2-hydroxybenzaldehyde, major) and 4-hydroxybenzaldehyde (minor)", level=215),
    r"Molecular formula of product is \(\mathrm{C_7H_6O_2}\)",
    r"Percentage weight of carbon \(= \left(\frac{84}{122} \times 100\right) = 68.85\)%"))

at(12)

q(25, "Equilibrium",
  p(r"If the solubility product of \(\mathrm{AB_2}\) is \(3.20 \times 10^{-11}\) \(\mathrm{M^3}\), then the solubility of \(\mathrm{AB_2}\) in pure water is___________ \(\times 10^{-4}\) mol \(\mathrm{L^{-1}}\)",
    "[Assuming that neither kind of ion reacts with water]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{AB_2 \rightleftharpoons A^{2+} + 2B^-}\)  (concentrations \(s\) and \(2s\))",
    r"\(K_{sp} = 4s^3 = 3.20 \times 10^{-11}\)",
    r"So solubility \(= 2 \times 10^{-4}\) mol \(\mathrm{L^{-1}}\)"))

paper.save()
