"""20 Jul 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Amines",
  p(r"Compound A is converted to B on reaction with \(\mathrm{CHCl_3}\) and KOH. The compound B is toxic and can be decomposed by C. A, B and C respectively are :"),
  opts("Primary amine, isonitrile compound, conc. HCl", "Secondary amine, nitrile compound, conc. NaOH",
       "Primary amine, nitrile compound, conc. HCl", "Secondary amine, isonitrile compound, conc. NaOH"),
  ["A"],
  p(r"Only 1° amines give carbylamine reaction.",
    r"\(\mathrm{R-NH_2 + CHCl_3 + 3KOH \longrightarrow R-NC + 3KCl + 3H_2O}\)",
    r"(\(\mathrm{R-NH_2}\): 1° amine, \(\mathrm{R-NC}\): isonitrile, the poisonous product)"))

q(2, "The Solid State",
  p(r"Given below are two statements. One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A :</strong> Sharp glass becomes smooth on heating it upto its melting point.",
    r"<strong>Reason R :</strong> The viscosity of glass decreases on melting.",
    "Choose the most appropriate answer from the options given below :"),
  opts("A is false but R is true.", "Both A and R are true but R is NOT the correct explanation of A.",
       "A is true but R is false.", "Both A and R are true and R is the correct explanation of A."),
  ["B"],
  p("On heating viscosity decreases, but does not have any relation with smoothing of glass on heating."))

q(3, "Chemical Bonding and Molecular Structure",
  p(r"Given below are two statements : One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A :</strong> The dihedral angles in \(\mathrm{H_2O_2}\) in gaseous phase is \(90.2^\circ\) and in solid phase is \(111.5^\circ\).",
    r"<strong>Reason R :</strong> The change in dihedral angle in solid and gaseous phase is due to the difference in the intermolecular forces.",
    "Choose the most appropriate answer from the options given below for A and R."),
  opts("A is correct but R is not correct.", "Both A and R are correct and R is the correct explanation of A.",
       "A is not correct but R is correct.", "Both A and R are correct but R is not the correct explanation of A."),
  ["C"],
  p(img(3, 3, (170, 120, 700, 345), "structure of H2O2 in (a) the gas phase, with dihedral angle 111.5 degrees, and (b) the solid phase, with dihedral angle 90.2 degrees; the O-H and O-O bond lengths and H-O-O angles are marked", level=215),
    r"(a) \(\mathrm{H_2O_2}\) structure in gas phase, dihedral is \(111.5^\circ\). (b) \(\mathrm{H_2O_2}\) structure in solid phase at 110 K, dihedral angle is \(90.2^\circ\).",
    r"The dihedral angle of \(\mathrm{H_2O_2}\) in gaseous phase is approximate \(111.5^\circ\). While dihydral angle in solid \(\mathrm{H_2O_2}\) is affected by hydrogen bonding and it is \(90.2^\circ\) in solid state."))

at(3)

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p(img(4, 3, (170, 535, 830, 690), "four carbocations: (A) benzyl cation, a benzene ring bearing CH2+; (B) allyl-type cation, H-CH=CH-CH2+ with H drawn below the double bond; (C) cyclohex-2-enyl-methyl cation, a cyclohexene ring with CH2+ on the ring carbon next to the sp3 carbon adjacent to the double bond; (D) CH3-CO-CH2-CH=CH+ , an acetonyl group attached to a vinyl cation carbon", level=215),
    "Among the given species the Resonance stabilised carbocations are :"),
  opts("(A), (B) and (C) only", "(A) and (B) only", "(C) and (D) only", "(A), (B) and (D) only"),
  ["B"],
  p(img(4, 3, (170, 840, 720, 1000), "benzyl cation (A) and the allyl-type cation H-CH=CH-CH2+ (B)", level=215),
    "are resonance stabilised carbocations."))

q(5, "Biomolecules",
  p("Identify the incorrect statement from the following :"),
  opts(r"Starch is a polymer of \(\alpha\)-D glucose", "Glycogen is called as animal starch",
       r"\(\beta\)-Glycosidic linkage makes cellulose polymer", "Amylose is a branched chain polymer of glucose"),
  ["D"],
  p(r"The <strong>amylose</strong> molecule is made up of D-glucose unit joined by \(\alpha\)-glycosidic linkages between C-1 of one glucose unit and C-4 of the next glucose unit.",
    img(5, 4, (170, 195, 1070, 450), "amylose: a chain of D-glucose units, repeated n times, joined by alpha(1-4) glucosidic linkages between C-1 of one unit and C-4 of the next; the label reads 1,4-Glycosidic linkage of alpha-D-Glucose", level=215)))

at(4)

q(6, "Environmental Chemistry",
  p("Green Chemistry in day-to-day life is in the use of :"),
  opts(r"Liquified \(\mathrm{CO_2}\) for dry cleaning of clothes", "Large amount of water alone for washing clothes",
       "Tetrachloroethene for laundry", "Chlorine for bleaching of paper"),
  ["A"],
  p(r"\(\mathrm{CCl_2{=}CCl_2}\) was earlier used as solvent for dry cleaning agent but it is carcinogen. So liquid \(\mathrm{CO_2}\) is used. Replacement of halogenated solvent by liquid \(\mathrm{CO_2}\) will result in less harm to ground water."))

q(7, "The p-Block Elements",
  p("The set in which compounds have different nature is :"),
  opts(r"\(\mathrm{B(OH)_3}\) and \(\mathrm{Al(OH)_3}\)", r"\(\mathrm{B(OH)_3}\) and \(\mathrm{H_3PO_3}\)",
       r"\(\mathrm{Be(OH)_2}\) and \(\mathrm{Al(OH)_3}\)", r"NaOH and \(\mathrm{Ca(OH)_2}\)"),
  ["A"],
  p(r"\(\mathrm{B(OH)_3}\) is \(\mathrm{H_3BO_3}\) is acidic in nature.", r"\(\mathrm{Al(OH)_3}\) is amphoteric in nature."))

q(8, "Redox Reactions",
  p("The species given below that does NOT show disproportionation reaction is :"),
  opts(r"\(\mathrm{BrO^-}\)", r"\(\mathrm{BrO_4^-}\)", r"\(\mathrm{BrO_3^-}\)", r"\(\mathrm{BrO_2^-}\)"),
  ["B"],
  p(r"In \(\mathrm{BrO_4^-}\), Br is in maximum oxidation state. So it can only reduce."))

q(9, "Polymers",
  p("Orlon fibres are made up of :"),
  opts("Polyacrylonitrile", "Cellulose", "Polyamide", "Polyesters"),
  ["A"],
  p("Orlon is a polymer of acrylonitrile also known as PAN",
    img(9, 4, (170, 1245, 560, 1370), "polymerisation of acrylonitrile, CH2=CH-C-triple bond-N, gives the polymer (-CH2-CH(CN)-)n, PAN or orlon", level=215)))

at(5)

q(10, "Practical Chemistry",
  p(r"An inorganic compound 'X' on treatment with concentrated \(\mathrm{H_2SO_4}\) produces brown fumes and gives dark brown ring with \(\mathrm{FeSO_4}\) in presence of concentrated \(\mathrm{H_2SO_4}\). Also compound 'X' gives precipitated 'Y', when its solution dilute HCl is treated with \(\mathrm{H_2S}\) gas. The precipitate 'Y' on treatment with concentrated \(\mathrm{HNO_3}\) followed by excess of \(\mathrm{NH_4OH}\) further gives deep blue coloured solution, Compound 'X' is :"),
  opts(r"\(\mathrm{Co(NO_3)_2}\)", r"\(\mathrm{Cu(NO_3)_2}\)", r"\(\mathrm{Pb(NO_3)_2}\)", r"\(\mathrm{Pb(NO_2)_2}\)"),
  ["B"],
  p("Nitrates give brown ring test.",
    r"\(\mathrm{Cu^{2+} + 4NH_3(aq) \longrightarrow [Cu(NH_3)_4]^{2+}(aq)}\) (Deep Blue)",
    r"\(\mathrm{Cu^{2+} + H_2S \xrightarrow{H^+} Cu_2S \downarrow}\) (Black)"))

q(11, "Coordination Compounds",
  p("The correct order of intensity of colors of the compounds is :"),
  opts(r"\(\mathrm{[Ni(H_2O)_6]^{2+} > [NiCl_4]^{2-} > [Ni(CN)_4]^{2-}}\)",
       r"\(\mathrm{[NiCl_4]^{2-} > [Ni(H_2O)_6]^{2+} > [Ni(CN)_4]^{2-}}\)",
       r"\(\mathrm{[NiCl_4]^{2-} > [Ni(CN)_4]^{2-} > [Ni(H_2O)_6]^{2+}}\)",
       r"\(\mathrm{[Ni(CN)_4]^{2-} > [NiCl_4]^{2-} > [Ni(H_2O)_6]^{2+}}\)"),
  ["B"],
  p(r"As all complexes are \(\mathrm{Ni^{2+}}\) so stronger the ligand greater is splitting and lighter is colour.",
    r"Order of strength of ligand \(\mathrm{Cl^- \lt H_2O \lt CN^-}\).",
    r"So, order of intensity of colour \(\mathrm{[NiCl_4]^{2-} > [Ni(H_2O)_6]^{2+} > [Ni(CN)_4]^{2-}}\)."))

q(12, "Hydrocarbons",
  p(img(12, 5, (170, 835, 520, 968), "two reactions of cyclohexene: with KMnO4 / H2SO4 / heat it gives 'A' (major product); with KMnO4 / H2O / 273 K it gives 'B' (major product)", level=215),
    "For above chemical reactions, identify the correct statement from the following."),
  opts("Compound 'A' is diol and compound 'B' is dicarboxylic acid.", "Both compound 'A' and compound 'B' are dicarboxylic acids.",
       "Both compound 'A' and compound 'B' are diols.", "Compound 'A' is dicarboxylic acid and compound 'B' is diol."),
  ["D"],
  p(img(12, 5, (170, 1170, 540, 1335), "cyclohexene with KMnO4 / H2SO4 / heat (strong oxidising agent) gives cyclohexane-1,2-dicarboxylic acid; with KMnO4 / H2O / 273 K (Bayer reagent, weak oxidising agent, hydroxylation) gives cyclohexane-1,2-diol", level=215)),
  note="The source's solution draws the strong-oxidation product as a ring with two adjacent COOH groups, although oxidative cleavage of cyclohexene gives the open-chain hexanedioic (adipic) acid; the answer, a dicarboxylic acid for A and a diol for B, is unaffected.")

at(6)

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(13, 6, (170, 125, 830, 235), "four compounds: (I) isobutyraldehyde, (CH3)2CH-CHO; (II) the enol CH2=C(OH)-CH3; (III) cyclohexylidene-methanol, a cyclohexane ring with =CH-OH; (IV) 2-hydroxytetrahydropyran, a six-membered ring with one ring O and OH on the carbon next to it", level=215),
    "Which among the above compound/s does/do not form silver mirror when treated with Tollen's reagent?"),
  opts("(I), (III) and (IV) only", "Only (II)", "(III) and (IV) only", "Only (IV)"),
  ["B"],
  p("Aldehyde &amp; hemi acetal group form silver mirror when treated with Tollen's reagent.",
    "Hence compound (I), (III) and (IV) gives this test.",
    img(13, 6, (170, 465, 900, 795), "(I) the aldehyde (CH3)2CH-CHO; (II) the enol CH2=C(OH)CH3 tautomerises to acetone, a ketone, which does not give the test; (III) the enol cyclohexylidene-methanol tautomerises to cyclohexanecarbaldehyde, an aldehyde; (IV) 2-hydroxytetrahydropyran, a hemiacetal", level=215)))

q(14, "General Principles and Processes of Isolation of Elements",
  p("The metal that can be purified economically by fractional distillation method is :"),
  opts("Cu", "Zn", "Fe", "Ni"),
  ["B"],
  p("Fractional distillation process utilizes the boiling point difference between metal and that of impurity. Using this process, crude zinc containing Cd, Fe and Pb as impurities can be refined."))

q(15, "Biomolecules",
  p("The correct structure of Rhumann's Purple, the compound formed in the reaction of ninhydrin with proteins is :"),
  opts(img(15, 6, (203, 1095, 465, 1230), "two indane rings joined through a nitrogen: the left ring has a ketone C=O and an O- on the carbon bonded by a double bond to N; the right ring has an O- on the carbon bonded to N and a C=O", level=215),
       img(15, 6, (634, 1095, 890, 1230), "two indane rings joined through a nitrogen by single bonds to N: both rings carry an O- on the carbon next to N and a C=O at the other end", level=215),
       img(15, 6, (203, 1240, 475, 1375), "a phthalimide-like ring with two C=O groups, N, then N=N, N+ and a second ring bearing O- and C=O", level=215),
       img(15, 6, (634, 1240, 890, 1375), "two indane rings joined through a nitrogen: the left ring has two C=O groups and is bonded to N by a double bond; the right ring has an O- on the carbon bonded to N and a C=O", level=215)),
  ["D"],
  p(img(15, 7, (165, 170, 1000, 355), "ninhydrin (indane-1,2,3-trione hydrate) reacts with an alpha-amino acid NH2-CH(R)-COOH in the presence of -OH to give Ruhemann's purple, two indane units joined through N (one with two C=O groups, the other with O- and C=O), plus R-CHO, CO2 and 4 H2O", level=215),
    "Ninhydrin is useful for identification of \\(\\alpha\\)-amino acid which react with ninhydrin and give deep blue colour."))

at(7)

q(16, "The p-Block Elements",
  p(r"Chemical nature of the nitrogen oxide compound obtained from a reaction of concentrated nitric and \(\mathrm{P_4O_{10}}\) (in 4 : 1 ratio) is :"),
  opts("amphoteric", "basic", "neutral", "acidic"),
  ["D"],
  p(r"\(\mathrm{P_4O_{10} + 4HNO_3 \longrightarrow 2N_2O_5 + 4HPO_3}\) (here \(\mathrm{N_2O_5}\) is 'A')",
    "Nature of oxide 'A' is \"acidic\"."))

q(17, "Coordination Compounds",
  p(r"According to the valence bond theory the hybridization of central metal atom is \(\mathrm{dsp^2}\) for which one of the following compound ?"),
  opts(r"\(\mathrm{Na_2[NiCl_4]}\)", r"\(\mathrm{[Ni(CO)_4]}\)", r"\(\mathrm{K_2[Ni(CN)_4]}\)", r"\(\mathrm{NiCl_2 \cdot 6H_2O}\)"),
  ["C"],
  p(r"Hybridisation of the complexes: (1) \(\mathrm{Na_2[NiCl_4]}\): \(\mathrm{sp^3}\); (2) \(\mathrm{[Ni(CO)_4]}\): \(\mathrm{sp^3}\); (3) \(\mathrm{K_2[Ni(CN)_4]}\): \(\mathrm{dsp^2}\); (4) \(\mathrm{NiCl_2 \cdot 6H_2O}\): \(\mathrm{sp^3d^2}\)."))

q(18, "Haloalkanes and Haloarenes",
  p(r"In the given reaction 3-Bromo-2,2-dimethyl butane \(\xrightarrow{\mathrm{C_2H_5OH}}\) 'A' (Major Product)", "Product A is :"),
  opts("2-Ethoxy-3,3-dimethyl butane", "2-Hydroxy-3,3-dimethyl butane", "2-Ethoxy-2,3-dimethyl butane", "1-Ethoxy-3,3-dimethyl butane"),
  ["C"],
  p(img(18, 8, (170, 130, 700, 430), "3-bromo-2,2-dimethylbutane in EtOH (SN1 reaction) loses Br- to give the secondary carbocation (CH3)3C-CH+-CH3; a 1,2-methyl shift gives the tertiary carbocation (CH3)2C+-CH(CH3)2; EtOH then gives 2-ethoxy-2,3-dimethylbutane, (CH3)2C(OEt)-CH(CH3)-CH3", level=215)))

at(8)

q(19, "Surface Chemistry",
  p("The conditions give below are in the context of observing Tyndall effect in colloidal solutions :",
    "(a) The diameter of the colloidal particles is comparable to the wavelength of light used.",
    "(b) The diameter of the colloidal is much smaller than the wavelength of light used.",
    "(c) The diameter of the colloidal particles is much larger than the wavelength of light used.",
    "(d) The refractive indices of the dispersed phase and the dispersion medium are comparable.",
    "(e) The dispersed phase has a very different refractive index from the dispersion medium.",
    "Choose the most appropriate conditions from the options given below :"),
  opts("(C) and (D) only", "(A) and (D) only", "(B) and (E) only", "(A) and (E) only"),
  ["D"],
  p("The conditions give below are in the context of observing Tyndall effect in colloidal solutions :",
    "(a) The diameter of the colloidal particles is comparable to the wavelength of light used.",
    "(e) The refractive index of the dispersed phase and dispersion medium differ greatly in magnitude."))

q(20, "The s-Block Elements",
  p(r"A s-block element (M) reacts with oxygen to form an oxide of the formula \(\mathrm{MO_2}\). The oxide is pale yellow in colour and paramagnetic. The element (M) is :"),
  opts("Mg", "K", "Na", "Ca"),
  ["B"],
  p(r"\(\mathrm{K + O_2}\) (excess) \(\longrightarrow \mathrm{KO_2}\)", "Potassium on reaction with excess oxygen give superoxide"))

# Section B: the source numbers these 1-10 again; they are numbered 21-30 here so that no two questions share a number.
SEC_B = "The source restarts the numbering in Section B at 1; this is Section B question {n}, numbered {m} here so that it does not share a number with a Section A question."

q(21, "Coordination Compounds",
  p(r"The spin-only magnetic moment value for the complex \(\mathrm{[Co(CN)_6]^{4-}}\) is..........BM.", r"[At. no. of Co = 27]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[Co(CN)_6]^{4-} \Rightarrow Co^{2+} \Rightarrow 3d^7\,4s^0}\)",
    "So number of unpaired electrons = 1.",
    r"\(\mu = \sqrt{n(n+2)} = \sqrt{3}\)",
    r"\(\mu = 1.73\) BM \(\approx\) 2 BM.",
    "Note : Answer given by NTA (2) but Reso answer should be (1.73). Since nearest integer not mentioned in the question."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 1.73)",
  note="The source notes: \"Answer given by NTA (2) but Reso answer should be (1.73). Since nearest integer not mentioned in the question.\" NTA's answer, 2, is used. " + SEC_B.format(n=1, m=21))

at(9)

q(22, "Thermodynamics",
  p(r"An average person needs about 10000 kJ energy per day. The amount of glucose (molar mass = 180.0 g \(\mathrm{mol^{-1}}\)) needed to meet this energy requirement is. ..........g.",
    "(Nearest integer)",
    r"(Use : \(\Delta_cH\)(glucose) = \(-2700\) kJ \(\mathrm{mol^{-1}}\))"),
  [],
  {"value": 667, "tolerance": 0},
  p(r"\(\mathrm{C_6H_{12}O_6 + 6H_2O \longrightarrow 6CO_{2(g)} + 6H_2O}\), \(\Delta H = 2700\) kJ/mole",
    r"No. of mole of glucose require for production of 10,000 kJ heat is \(= \dfrac{10000}{2700}\) mole.",
    r"Total mass of glucose \(= \dfrac{10000}{2700} \times 180 = 666.67\) gram."),
  note=SEC_B.format(n=2, m=22))

q(23, "Aldehydes, Ketones and Carboxylic Acids",
  p("The number of nitrogen atoms in a semicarbazone molecule of acetone is..............."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(23, 9, (170, 875, 780, 995), "acetone, (CH3)2C=O, reacts with semicarbazide H2N-NH-CO-NH2 to give the semicarbazone (CH3)2C=N-NH-CO-NH2 and H2O", level=215)),
  note=SEC_B.format(n=3, m=23))

q(24, "Chemical Kinetics",
  p(r"The inactivation rate of a viral preparation is proportional to the amount of virus. In the first minute after preparation, 10% of the virus is inactivated. The rate constant for viral inactivation is............\(\times 10^{-3}\) \(\mathrm{min^{-1}}\). (Nearest integer)",
    r"[Use : \(\ln 10 = 2.303\); \(\log_{10} 3 = 0.477\); Property of logarithm : \(\log x^y = y \log x\)]"),
  [],
  {"value": 106, "tolerance": 0},
  p(r"\(K = \dfrac{1}{t}\ln\left[\dfrac{a}{a-x}\right]\)",
    r"\(= \dfrac{2.303}{1}\log\left[\dfrac{100}{90}\right]\)",
    r"\(= \dfrac{2.303}{1}\log\left[\log 10 - 2\log 3\right]\)",
    r"\(= 2.303\,[1 - 2 \times 0.477]\)",
    r"\(= 2.303 \times 0.046 = 0.1059\)",
    r"\(= 105.9 \times 10^{-3} = 106 \times 10^{-3}\)"),
  note="The source's working has slips in the middle step (it writes log[log 10 - 2 log 3] where log(100/90) = 1 - 2 log 3 is meant); the answer, 106, is unaffected. " + SEC_B.format(n=4, m=24))

at(10)

q(25, "Some Basic Concepts of Chemistry",
  p(r"250 mL of 0.5 M NaOH was added to 500 mL of 1 M HCl. The number of unreacted HCl molecules in the solution after complete reaction is..........\(\times 10^{21}\). (Nearest integer)",
    r"(\(N_A = 6.022 \times 10^{23}\))"),
  [],
  {"value": 226, "tolerance": 0},
  p(r"\(\mathrm{NaOH + HCl \longrightarrow NaCl + H_2O}\)",
    "Millimole: NaOH 125, HCl 500; LR is NaOH. After reaction: NaOH 0, HCl 375.",
    "No. of molecules of HCl remaining unreacted",
    r"\(= 375 \times 10^{-3} \times 6.022 \times 10^{23}\)",
    r"\(= 2.258 \times 10^{23} = 225.8 \times 10^{21} \approx 226 \times 10^{21}\)"),
  note="The source's working says \"LR is HCl\" although NaOH (125 millimole) is the limiting reagent; the answer is unaffected. " + SEC_B.format(n=5, m=25))

q(26, "Chemical Bonding and Molecular Structure",
  p(r"The number of lone pairs of electrons on the central I atom in \(\mathrm{I_3^-}\) is.........."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(26, 10, (170, 705, 300, 830), "linear I-I-I anion with a negative charge; the central iodine atom carries three lone pairs", level=215),
    "Total lone pair on central atom = 3."),
  note=SEC_B.format(n=6, m=26))

q(27, "Structure of Atom",
  p(r"The Azimuthal quantum number for the valence electrons \(\mathrm{Ga^+}\) ion is..........", "(Atomic number of Ga = 31)"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{Ga = 1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^1}\)",
    r"\(\mathrm{Ga^+ = 1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2}\)",
    r"Azimuthal Quantum number (\(\ell\)) for valence shell electron is 0."),
  note=SEC_B.format(n=7, m=27))

q(28, "Equilibrium",
  p(r"\(\mathrm{2SO_2(g) + O_2(g) \rightleftharpoons 2SO_3(g)}\)",
    "In an equilibrium mixture, the partial pressures are",
    r"\(P_{\mathrm{SO_3}} = 43\) kPa; \(P_{\mathrm{O_2}} = 530\) Pa and \(P_{\mathrm{SO_2}} = 45\) kPa.",
    r"The equilibrium constant \(K_P = \) ..........\(\times 10^{-2}\). (Nearest integer)"),
  [],
  {"value": 172, "tolerance": 0},
  p(r"\(K_p = \dfrac{(P_{\mathrm{SO_3}})^2}{(P_{\mathrm{SO_2}})^2(P_{\mathrm{O_2}})} = \dfrac{(43)^2}{(45)^2(0.53)} = 1.72 \approx 172 \times 10^{-2}\)"),
  note=SEC_B.format(n=8, m=28))

at(11)

q(29, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"To synthesis 1.0 mole of 2-methylpropan-2-ol from Ethylethanoate........equivalents of \(\mathrm{CH_3MgBr}\) reagent will be required. (Integer value)"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(29, 11, (170, 230, 830, 360), "ethyl ethanoate, CH3-CO-O-C2H5, with CH3MgBr gives acetone, CH3-CO-CH3, which with (i) CH3MgBr (ii) H3O+ gives 2-methylpropan-2-ol, (CH3)3C-OH", level=215)),
  note=SEC_B.format(n=9, m=29))

q(30, "Solutions",
  p(r"At \(20^\circ\)C, the vapour of benzene is 70 torr and that of methyl benzene is 20 torr. The mole fraction of benzene in the vapour phase at \(20^\circ\)C above an equimolar mixture of benzene and methyl benzene is..............\(\times 10^{-2}\). (Nearest integer)"),
  [],
  {"value": 78, "tolerance": 0},
  p(r"\(P_{\mathrm{Total}} = P^\circ_{\mathrm{Benzene}} X_{\mathrm{Benzene}} + P^\circ_{\mathrm{Toluene}} X_{\mathrm{Toluene}}\)",
    r"\(= (70)\dfrac{1}{2} + (20)\dfrac{1}{2} = 35 + 10 = 45\)",
    r"\(P_{\mathrm{Benzene}} = P_{\mathrm{Total}} Y_{\mathrm{Benzene}} = P^\circ_{\mathrm{Benzene}} X_{\mathrm{Benzene}}\)",
    r"\(Y_{\mathrm{Benzene}} = \dfrac{70 \times \frac{1}{2}}{45} = \dfrac{35}{45} = 0.777 \approx 0.78 = 78 \times 10^{-2}\)"),
  note=SEC_B.format(n=10, m=30))

paper.save()
