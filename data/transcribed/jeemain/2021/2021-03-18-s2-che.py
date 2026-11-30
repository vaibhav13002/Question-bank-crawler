"""18 Mar 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Haloalkanes and Haloarenes",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> \(\mathrm{C_2H_5OH}\) and AgCN both can generate nucleophile",
    r"<strong>Statement II :</strong> KCN and AgCN both will generate nitrile nucleophile with all reaction conditions.",
    "Choose the most appropriate option"),
  opts("Both statement I and statement II are false.", "Statement I is true but statement II is false.",
       "Both statement I and statement II are true.", "Statement I is true but statement II is true."),
  ["B"],
  p("AgCN generates isocyanide as a nucleophile but KCN generates cyanide as a nucleophile."))

q(2, "Biomolecules",
  p("Deficiency of vitamin K causes :"),
  opts(r"Increase in fragility of RBC's", "Decrease in blood clotting time", "Increase in blood clotting time", "Cheilosis"),
  ["C"],
  p("From NCERT"))

q(3, "Surface Chemistry",
  p(r"The charge on the CdS sol and \(\mathrm{TiO_2}\) sol are, respectively :"),
  opts("Positive and negative", "Negative and Positive", "Positive and Positive", "Negative and Negative"),
  ["B"],
  p(r"\(\Rightarrow\) Oxides &amp; Hydroxide sol are positive so \(\mathrm{TiO_2}\) is positive sol.",
    r"\(\Rightarrow\) Sulphide sol are negatively charge so CdS is negatively charge sol."))

q(4, "Redox Reactions",
  p(r"The oxidation states of nitrogen in NO, \(\mathrm{NO_2}\), \(\mathrm{N_2O}\) and \(\mathrm{NO_3^-}\) are in the order of :"),
  opts(r"\(\mathrm{N_2O > NO_2 > NO > NO_3^-}\)", r"\(\mathrm{NO_3^- > NO_2 > NO > N_2O}\)",
       r"\(\mathrm{NO > NO_2 > N_2O > NO_3^-}\)", r"\(\mathrm{NO_2 > NO_3^- > NO > N_2O}\)"),
  ["B"],
  p("Species and the oxidation state of nitrogen:",
    r"(i) \(\mathrm{N_2O}\): +1", "(ii) NO: +2", r"(iii) \(\mathrm{NO_2}\): +4", r"(iv) \(\mathrm{NO_3^-}\): +5"))

at(3)

q(5, "Structure of Atom",
  p("Given below are two statements:",
    r"<strong>Statement I :</strong> Bohr's theory accounts for the stability and line spectrum of \(\mathrm{Li^+}\) ion.",
    "<strong>Statement II :</strong> Bohr's theory was unable to explain the splitting of spectral lines in the presence of a magnetic field.",
    "In the light of the above statement, choose most appropriate answer from the option given below:"),
  opts("Statement I is false but statement II is true.", "Statement I is true but statement II is false.",
       "Both statement I and statement II are false.", "Both statement I and statement II are true."),
  ["A"],
  p("Bohr's theory : unable to explain the splitting of spectral lines in magnetic field (Zeeman effect) and in electric field (Stark effect)"))

q(6, "Hydrogen",
  p(r"In basic medium, \(\mathrm{H_2O_2}\) exhibits which of the following reactions ?",
    r"(A) \(\mathrm{Mn^{2+} \rightarrow Mn^{4+}}\) &nbsp; (B) \(\mathrm{I_2 \rightarrow I^-}\) &nbsp; (C) \(\mathrm{PbS \rightarrow PbSO_4}\)",
    "Choose the most appropriate answer the option given below :"),
  opts("(A), (C) only", "(A) only", "(A), (B) only", "(B) only"),
  ["C"],
  p(r"(a) \(\mathrm{H_2O_2 + Mn^{2+} \longrightarrow Mn^{4+} + 2OH^-}\)",
    r"(b) \(\mathrm{H_2O_2 + I_2 + 2OH^- \longrightarrow 2I^- + O_2 + 2H_2O}\)",
    r"(c) \(\mathrm{4H_2O_2 + PbS \xrightarrow{H^+} PbSO_4 + 4H_2O}\)"))

q(7, "Amines",
  p("In the reaction of hypobromite with amide, the carbonyl carbon is lost as :"),
  opts(r"\(\mathrm{HCO_3^-}\)", r"\(\mathrm{CO_2}\)", "CO", r"\(\mathrm{CO_3^{2-}}\)"),
  ["D"],
  p(r"\(\mathrm{R{-}CO{-}NH_2 + Br_2 + 4NaOH \longrightarrow R{-}NH_2 + Na_2CO_3 + 2NaBr + 2H_2O}\)"))

q(8, "The s-Block Elements",
  p("Match List - I with list - II",
    "<strong>List-I</strong>", "(a) Be", "(b) Mg", "(c) Ca", "(d) Ra",
    "<strong>List -II</strong>", "(i) treatment of cancer", "(ii) extraction of metals", "(iii) incendiary bombs and signals",
    "(iv) windows of X-ray tube", "(v) bearings for motor engines.",
    "Choose the most appropriate answer from the option given below :"),
  opts("(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(v)",
       "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(iii), (b)-(iv), (c)-(v), (d)-(ii)"),
  ["A"],
  p("Beryllium is used in the manufacture of alloys. Metallic beryllium is used for making windows of X-ray tubes. Radium salts are used in radiotherapy, for example, in the treatment of cancer. Magnesium (powder and ribbon) is used in flash powders and bulbs, incendiary bombs and signals. Calcium is used in the extraction of metals from oxides which are difficult to reduce with carbon."))

at(4)

q(9, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(9, 4, (165, 140, 590, 235), "two molecules of cyclopentanone react with dilute NaOH to give X, which on heating with H+ gives Y", level=215),
    "Consider the above reaction, product 'X' and 'Y' respectively are :"),
  opts(img(9, 4, (205, 265, 660, 385), "X: 2-(1-hydroxycyclopentyl)cyclopentanone; Y: 2-(cyclopent-2-en-1-ylidene)cyclopentanone, an exocyclic double bond to a cyclopentene ring", level=215),
       img(9, 4, (700, 265, 1150, 385), "X: 2-(1-hydroxycyclopentyl)cyclopentanone; Y: 2-(cyclopent-2-en-1-yl)cyclopentanone", level=215),
       img(9, 4, (205, 415, 560, 555), "X: two linked cyclopentane rings, one carrying a C-OH group (OH at the top) and the other a ring C=O (O at the bottom), both on carbons next to the link; Y: 2-(cyclopent-1-en-1-yl)cyclopentanone", level=215),
       img(9, 4, (635, 435, 1150, 555), "X: 2-(1-hydroxycyclopentyl)cyclopentanone; Y: 2-cyclopentylidenecyclopentanone", level=215)),
  ["D"],
  p("This is a intermolecular Aldol condensation",
    img(9, 4, (170, 620, 760, 740), "cyclopentanone with NaOH gives the aldol 2-(1-hydroxycyclopentyl)cyclopentanone, which with H+/heat and loss of water gives 2-cyclopentylidenecyclopentanone", level=215)))

q(10, "The Solid State",
  p("A hard substance melts at high temperature and is an insulator in both solid and in molten state. This solid is most likely to be a/an:"),
  opts("Covalent solid", "Molecular solid", "Metallic solid", "Ionic solid"),
  ["A"],
  p("Covalent or network solid are insulator (except graphite) and have very high melting point"))

q(11, "General Principles and Processes of Isolation of Elements",
  p("Match List -I with List -II :",
    "<strong>List-I</strong>", "(a) Mercury", "(b) Copper", "(c) Silicon", "(d) Nickel",
    "<strong>List-II</strong>", "(i) Vapour phase refining", "(ii) Distillation refining", "(iii) Electrolytic refining", "(iv) Zone Refining"),
  opts("(a)-(i), (b)-(iv), (c)-(ii), (d)-(ii)", "(a)-(ii), (b)-(iii), (c)-(i), (d)-(iv)",
       "(a)-(ii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)"),
  ["D"],
  p("“Theory based”"))

q(12, "Coordination Compounds",
  p(r"The secondary valency and the number of hydrogen bonded water molecules(s) in \(\mathrm{CuSO_4 \cdot 5H_2O}\), respectively, are"),
  opts("6 and 4", "5 and 1", "6 and 5", "4 and 1"),
  ["D"],
  p(r"\(\mathrm{CuSO_4{\cdot}5H_2O \Rightarrow [Cu(H_2O)_4]SO_4{\cdot}H_2O}\)",
    r"In \(\mathrm{CuSO_4{\cdot}5H_2O}\), Cu is co-ordinated with 4 water molecule and two more oxygen atom from sulphate ion and fifth water molecule is hydrogen bonded.",
    "So secondary valency = 4", "No. of hydrogen bond per molecule = 1"))

at(5)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In the following molecule,",
    img(13, 5, (170, 345, 420, 450), "CH3-CH=CH-O-phenyl: carbon a is the CH3 carbon, carbon b is the =CH- carbon next to oxygen, and c is the phenyl carbon attached to oxygen", level=215),
    "Hybridisation of Carbon, a, b and c respectively are :"),
  opts(r"\(sp^3, sp^2, sp^2\)", r"\(sp^3, sp, sp^2\)", r"\(sp^3, sp^2, sp\)", r"\(sp^3, sp, sp\)"),
  ["A"],
  p(img(13, 5, (170, 545, 420, 660), "the same molecule with hybridisation marked: a is sp3, b is sp2, c is sp2", level=215)))

q(14, "The d- and f-Block Elements",
  p("The oxide that shows magnetic property is"),
  opts(r"\(\mathrm{Na_2O}\)", r"\(\mathrm{SiO_2}\)", r"\(\mathrm{Mn_3O_4}\)", "MgO"),
  ["C"],
  p(r"In \(\mathrm{Mn_3O_4}\), is paramagnetic"))

q(15, "Classification of Elements and Periodicity in Properties",
  p("The first ionization energy of magnesium is smaller as compared to that of elements X and Y, but higher than of Z. The elements X, Y and Z respectively, are"),
  opts("Neon, sodium, and chlorine", "Chlorine, Lithium and sodium", "argon, lithium and sodium", "argon, chlorine and sodium"),
  ["D"],
  p(r"Ionisation energy of \(\mathrm{{}^{24}_{12}Mg}\) is less than \(\mathrm{{}_{17}Cl}\) &amp; \(\mathrm{{}_{18}Ar}\) and greater than \(\mathrm{{}_{11}Na}\)."))

q(16, "Amines",
  p("An organic compound \"A\" on treatment with benzene sulphonyl chloride gives compound B. B is soluble in dil. NaOH solution. Compound A is:"),
  opts(r"\(\mathrm{C_6H_5{-}N{-}(CH_3)_2}\)", r"\(\mathrm{C_6H_5{-}CH_2NHCH_3}\)",
       r"\(\mathrm{C_6H_5{-}CH(CH_3){-}NH_2}\)", r"\(\mathrm{C_6H_5{-}NHCH_2CH_3}\)"),
  ["C"],
  p(img(16, 5, (170, 1265, 860, 1395), "a primary amine R-NH2 reacts with benzenesulphonyl chloride to give R-NH-SO2-Ph (precipitate) and HCl; with NaOH this forms the soluble sodium salt of R-N(-)-SO2-Ph", level=215)))

at(6)

q(17, "Amines",
  p(img(17, 6, (170, 135, 800, 310), "aniline reacts with HNO3 and H2SO4 at 288 K to give three products: (A) 2-nitroaniline, (B) 3-nitroaniline and (C) 4-nitroaniline", level=215)),
  opts("C &gt; B &gt; A", "B &gt; C &gt; A", "A &gt; C &gt; B", "C &gt; A &gt; B"),
  ["A"],
  p(img(17, 6, (170, 380, 740, 570), "aniline with HNO3/H2SO4 gives 2-nitroaniline (2%), 3-nitroaniline (47%) and 4-nitroaniline (51%)", level=215)))

q(18, "Alcohols, Phenols and Ethers",
  p("Main Products formed during a reaction of 1-methoxy naphthalene with hydroiodic acid are :"),
  opts(img(18, 6, (205, 635, 430, 750), "1-naphthol and CH3I", level=215),
       img(18, 6, (636, 635, 860, 750), "1-naphthol and CH3OH", level=215),
       img(18, 6, (205, 755, 430, 865), "1-iodonaphthalene and CH3I", level=215),
       img(18, 6, (636, 755, 860, 865), "1-iodonaphthalene and CH3OH", level=215)),
  ["A"],
  p(img(18, 6, (170, 900, 590, 1015), "1-methoxynaphthalene with HI (SN2) gives 1-naphthol and CH3I", level=215)))

q(19, "Chemistry in Everyday Life",
  p("Match List -I with List - II",
    "<strong>List-I (Class of Chemicals)</strong>", "(a) Antifertilty drug", "(b) Antibiotic", "(c) Tranquilizer", "(d) Artificial Sweetener",
    "<strong>List-II (Example)</strong>", "(i) Meprobamate", "(ii) Alitame", "(iii) Norethindrone", "(iv) Salvarsan",
    "Choose the most appropriate match :"),
  opts("(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)",
       "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)"),
  ["D"],
  p("(A) Norethindrone - Antifertility drugs", "(B) Salvarsan - Antibiotics", "(C) Alitame - Artificial sweetening", "(D) Meprobamate - Tranquilizer"))

at(7)

q(20, "Environmental Chemistry",
  p("Given below are two statements",
    "<strong>Statement I :</strong> Non-biodegradable wastes are generated by the thermal power plants",
    "<strong>Statement II :</strong> Bio-degradable detergents leads to eutrophication.",
    "In the light of the above statement, choose most appropriate answer from the option given below:"),
  opts("Statement I is true but statement II is false.", "Both statement I and statement II are false.",
       "Statement I is true but statement II is true.", "Both statement I and statement II are true."),
  ["D"],
  p("Non-biodegradable wastes are generated by thermal power which produce fly ash.",
    "Nowadays most of the detergents available are biodegradable. The bacteria responsible for degrading biodegradable detergent feed on it and grow rapidly. While growing, they may use up all the oxygen dissolved in water which cause Eutrophication."))

q(21, "Chemical Bonding and Molecular Structure",
  p(r"The number of species below that have two pairs of electrons in their central atom is ______ (Round off to Nearest Integer).",
    r"\(\mathrm{SH_4, BF_4, ClF_3, AsF_3, PCl_5, XeF_4, SF_6}\)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{XeF_4}\) &amp; \(\mathrm{ClF_3}\) contain two electrons"))

q(22, "Practical Chemistry",
  p(r"10.0 mL of \(\mathrm{Na_2CO_3}\) solution is titrated against 0.2 M HCl solution. The following titre value were obtained is 5 reading :",
    "4.8 mL, 4.9 mL, 5.0 mL, and 5.0 mL",
    r"Based on these readings, and convention of titrimetric estimation the concentration of \(\mathrm{Na_2CO_3}\) solution is ______ mM (Round off to the Nearest Integer)."),
  [], {"value": 50, "tolerance": 0},
  p("From given values of HCl it is clear that most appropriate volume of HCl used is 5 mL.",
    r"\(\mathrm{Na_2CO_3 + 2HCl \longrightarrow 2NaCl + CO_2 + H_2O}\)",
    "V.F. = 2, V.F. = 1",
    r"Milli equivalents of \(\mathrm{Na_2CO_3}\) = Milli equivalents of HCl",
    r"\(2[M \times 10] = 1 \times 0.2 \times 5\)", r"\(M = 0.05 = 50 \times 10^{-3}\)"))

at(8)

q(23, "The p-Block Elements",
  p(r"A xenon compound 'A' upon partial hydrolysis given \(\mathrm{XeO_2F_2}\). The number of lone of electrons present in compound A is _______ (Round off to the Nearest Integer)."),
  [], {"value": 19, "tolerance": 0},
  p(r"\(\mathrm{XeF_6}\) on partial hydrolysis form \(\mathrm{XeO_2F_2}\).",
    r"\(\mathrm{XeF_6 + 2H_2O \xrightarrow{Partial\ hydrolysis} XeO_2F_2 + 4HF}\)  (A = \(\mathrm{XeF_6}\))",
    r"In \(\mathrm{XeF_6}\), central atom has one lone pair and all 6 fluorine's have 3 lone pairs each. so total number of lone pair on A = 1 + (6 \(\times\) 3) = 19."),
  key="Verified on review (NTA key: 1, Resonance: 19)",
  note="NTA gives 1 (the lone pair on Xe only), Resonance 19. The question asks for the lone pairs in compound A = XeF6: 1 on Xe plus 3 on each of the 6 F atoms = 19. The hydrolysis equation in the working was balanced (2H2O, 4HF).")

q(24, "Chemical Kinetics",
  p("A reaction has a half life of 1 min. The time required for 99.9% completion of the reaction is ______ min. (Round off to the Nearest Integer)."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(k = \frac{1}{t}\ln\left(\frac{100}{100 - \%x}\right)\)",
    r"\(\frac{\ln 2}{1} = \frac{1}{t}\ln\left(\frac{100}{0.1}\right)\)",
    r"\(\frac{\ln 2}{1} = \frac{1}{t}\ln 10^3\)",
    r"\(0.3 = \frac{1}{t} \times 3\)",
    r"\(t = \left(\frac{3}{0.3}\right) = 10\) min"))

q(25, "Some Basic Concepts of Chemistry",
  p(img(25, 8, (170, 830, 620, 960), "benzoic acid reacts with Br2 and FeBr3 to give m-bromobenzoic acid and HBr", level=215),
    "Consider the above reaction where 6.1 g of Benzoic acid used to get 7.8 g of m-bromo benzoic acid. The percentage yield of the product is_____ (Round off to the Nearest Integer).",
    r"[Given : Atomic masses : C : 12.0 u, H : 1.0 u, O : 16.0 u, Br : 80.0 u]"),
  [], {"value": 78, "tolerance": 0},
  p(img(25, 8, (310, 1120, 620, 1225), "benzoic acid with Br2/FeBr3 gives m-bromobenzoic acid", level=215),
    r"No. of mole of benzoic acid = \(\frac{6.1}{122}\); no. of mole of m-bromobenzoic acid = \(\frac{6.1}{122}\)",
    r"Theoretical mass of \(\mathrm{C_6H_5(COOH)Br}\) = \(\frac{6.1}{122} \times 201 = 10.05\)",
    r"\(\%\) yield = \(\frac{W_{actual}}{W_{theoretical}} \times 100 = \frac{7.8}{10.05} \times 100 = 77.61\)"))

at(9)

q(26, "Electrochemistry",
  p(r"The molar conductivities at infinite dilution of barium chloride, sulphuric acid and hydrochloric acid are 280, 860 and 426 \(\mathrm{cm^2\,mol^{-1}}\) respectively, the molar conductivity at infinite dilution of barium sulphate is ______ \(\mathrm{S\,cm^2\,mol^{-1}}\) (Round off to the Nearest Integer)."),
  [], {"value": 288, "tolerance": 0},
  p(r"\(\lambda_m^\infty(\mathrm{BaSO_4}) = \lambda_m^\infty(\mathrm{BaCl_2}) + \lambda_m^\infty(\mathrm{H_2SO_4}) - 2\lambda_m^\infty(\mathrm{HCl})\)",
    r"\(= 280 + 860 - 2 \times 426\)",
    r"\(= 288\ \Omega^{-1}\mathrm{cm^2\,mole^{-1}}\)"))

q(27, "Solutions",
  p(r"A solute A dimerizes in water. The boiling point of a 2 molal solution of A is 100.52\(^\circ\)C. The percentage association of A is ______ (Round off to the Nearest Integer).",
    r"[Use: \(K_b\) for water = 0.52 K kg \(\mathrm{mol^{-1}}\), Boiling point of water = 100\(^\circ\)C]"),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\Delta T_b = i \times K_b \times m\)", r"\(0.52 = i \times 0.52 \times 2\)", r"\(i = \frac{1}{2}\)",
    r"\(i = 1 + \left(\frac{1}{n} - 1\right)\beta = \frac{1}{2}\)",
    r"\(1 + \left(\frac{1}{2} - 1\right)\beta = \frac{1}{2}\)", r"\(1 - \frac{\beta}{2} = \frac{1}{2}\)",
    r"So, \(\beta = 1\)", "% association = 100"),
  key="Verified on review (printed key: 100)",
  note="The source prints the boiling point as 100.25 &deg;C, which would need i = 0.24 and an impossible association of 152%; it was restored to 100.52 &deg;C, the elevation the working uses. Then i = 0.52/(0.52 x 2) = 1/2 and 1 - beta/2 = 1/2 gives 100% association.")

q(28, "Equilibrium",
  p(r"The gas phase reaction", r"\(\mathrm{2A(g) \rightleftharpoons A_2(g)}\)",
    r"At 400 K has \(\Delta G = +25.2\ \mathrm{kJ\,mol^{-1}}\)",
    r"The equilibrium constant \(K_C\) for this reaction is _______ \(\times 10^{-2}\) (Round off to the Nearest Integer).",
    r"[Use: R = 8.3 J \(\mathrm{mol^{-1}K^{-1}}\), ln 10 = 2.3",
    r"\(\log_{10} 2 = 0.30\), 1 atm = 1 bar]", "[antilog (−0.3) = 0.501]"),
  [], {"value": 166, "tolerance": 0},
  p(r"\(\Delta G^\circ = -2.3\,RT \log K_p\)",
    r"\(25.2 \times 10^3 = -2.3 \times 8.3 \times 400 \log K_p\)",
    r"\(\log K_p = -3.3\)", r"\(K_p = \text{Antilog}(-3.3)\)", r"\(K_p = \text{Antilog}(-0.3) \times 10^{-4}\)",
    r"\(K_p = 5.01 \times 10^{-4}\)", r"\(K_c = 166.33 \times 10^{-2}\)", "Ans = 166"))

at(10)

q(29, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In Tollen's test for aldehyde, the overall number of electron(s) transferred to the Tollen's reagent formula \(\mathrm{[Ag(NH_3)_2]^+}\) per aldehyde group to form silver mirror is _______. (Round off to the Nearest Integer)."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{R{-}CHO + 2[Ag(NH_3)_2]^+ + 3OH^- \longrightarrow RCOO^- + 2Ag + 2H_2O + 4NH_3}\)"))

q(30, "Equilibrium",
  p(r"The solubility of \(\mathrm{CdSO_4}\) in water is \(8.0 \times 10^{-4}\ \mathrm{mol\,L^{-1}}\). Its solubility in 0.01 M \(\mathrm{H_2SO_4}\) solution is ______ \(\times 10^{-6}\ \mathrm{mol\,L^{-1}}\) (Round off to the Nearest Integer).",
    "(Assume that solubility is much less than 0.01 M)"),
  [], {"value": 64, "tolerance": 0},
  p("In pure water",
    r"\(\mathrm{CdSO_4(s) \rightleftharpoons Cd^{2+}_{(S)} + SO_4^{2-}{}_{(S)}}\)",
    r"\(K_{sp} = (S)^2 = (8 \times 10^{-4})^2 = 64 \times 10^{-8}\)",
    r"In \(\mathrm{H_2SO_4}\) solution: \(\mathrm{H_2SO_4 \longrightarrow 2H^+ + SO_4^{2-}}\) (0.01 M, 2 \(\times\) 0.01 M, 0.01 M)",
    r"\(\mathrm{CdSO_4(s) \rightleftharpoons Cd^{2+}_{(S')} + SO_4^{2-}}\), with \([\mathrm{SO_4^{2-}}] = (S' + 0.01) \approx 0.01\)",
    r"\(K_{sp} = S' \times 0.01 = 64 \times 10^{-8}\)",
    r"\(S' = 64 \times 10^{-6} = 64\)"))

paper.save()
