"""26 Feb 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-26-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Biomolecules",
  p(r"Seliwanoff test and Xanthoproteic test are used for the identification of \(\ldots\) and \(\ldots\) respectively."),
  opts("proteins, ketoses", "aldoses, ketoses", "ketoses, proteins", "ketoses, aldoses"),
  ["C"],
  p("Seliwanoff's test: reagent 0.5% resorcinol in conc. HCl, heat for 5 minutes. Observation: fiery red colour or coloured solution. Reason: complex formation. Test given by: fructose gives a fiery red solution but glucose, maltose and sucrose give brown/violet coloured solutions (difference between fructose and glucose).",
    "Xanthoproteic test is used to detect a presence of protein."))

q(2, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify A in the following, chemical reaction.",
    img(2, 2, (170, 820, 840, 930), "4-methoxybenzaldehyde (a benzene ring with CHO at the top and OCH3 at the bottom) treated with i) HCHO, NaOH; ii) CH3CH2Br, NaH, DMF; iii) HI, heat, giving A", level=215)),
  opts(img(2, 2, (200, 930, 420, 1025), "4-(iodomethyl)phenol: a benzene ring with CH2I at the top right and OH at the bottom left", level=215),
       img(2, 2, (635, 930, 960, 1025), "4-(hydroxymethyl)phenol: a benzene ring with CH2OH at the top right and OH at the bottom left", level=215),
       img(2, 2, (200, 1068, 460, 1160), "4-methoxybenzyl alcohol: a benzene ring with CH2OH at the top right and OCH3 at the bottom left", level=215),
       img(2, 2, (635, 1035, 960, 1165), "ethyl 4-hydroxybenzoate: a benzene ring with COOCH2CH3 at the top and OH at the bottom left", level=215)),
  ["A"],
  p(img(2, 2, (170, 1205, 1100, 1360), "4-methoxybenzaldehyde with HCHO, NaOH (crossed Cannizzaro) gives HCOONa and 4-methoxybenzyl alcohol; EtBr gives the ethyl ether CH2OEt; HI gives 4-(iodomethyl)phenol (CH2I and OH) plus EtOH and CH3I", level=215)))

at(3)

q(3, "Classification of Elements and Periodicity in Properties",
  p("Which pair of oxides is acidic in nature ?"),
  opts(r"\(\mathrm{CaO, SiO_2}\)", r"\(\mathrm{B_2O_3, SiO_2}\)", r"\(\mathrm{N_2O, BaO}\)", r"\(\mathrm{B_2O_3, CaO}\)"),
  ["B"],
  p(r"Acidic oxides = \(\mathrm{B_2O_3, SiO_2}\)", r"Basic oxides = \(\mathrm{Na_2O, BaO, CaO}\)"))

q(4, "Chemical Bonding and Molecular Structure",
  p(r"In \(\overset{1}{\mathrm{C}}\mathrm{H_2} = \overset{2}{\mathrm{C}} = \overset{3}{\mathrm{C}}\mathrm{H} - \overset{4}{\mathrm{C}}\mathrm{H_3}\) molecule, the hybridization of carbon 1, 2, 3 and 4 respectively are:"),
  opts(r"\(sp^2, sp^3, sp^2, sp^3\)", r"\(sp^3, sp, sp^3, sp^3\)", r"\(sp^2, sp, sp^2, sp^3\)", r"\(sp^2, sp^2, sp^2, sp^3\)"),
  ["C"],
  None)

q(5, "General Principles and Processes of Isolation of Elements",
  p("Match List-I with List-II.",
    "<strong>List-I</strong>: (a) Siderite, (b) Calamine, (c) Malachite, (d) Cryolite",
    "<strong>List-II</strong>: (i) Cu, (ii) Ca, (iii) Fe, (iv) Al, (v) Zn",
    "Choose the correct answer from the options given below:"),
  opts("a - iii, b - i, c - v, d - ii", "a - i, b - ii, c - v, d - iii",
       "a - iii, b - v, c - i, d - iv", "a - i, b - ii, c - iii, d - iv"),
  ["C"],
  p(r"(a) Siderite - \(\mathrm{FeCO_3}\); (b) Calamine - \(\mathrm{ZnCO_3}\); (c) Cryolite - \(\mathrm{Na_3AlF_6}\); (d) Malachite - \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)."))

q(6, "The p-Block Elements",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A :</strong> In \(\mathrm{TlI_3}\), isomorphous to \(\mathrm{CsI_3}\), the metal is present in +1 oxidation state.",
    r"<strong>Reason R :</strong> Tl metal has fourteen \(f\) electrons in its electronic configuration.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(r"Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>.",
       r"Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>.",
       r"<strong>A</strong> is not correct but <strong>R</strong> is correct.",
       r"<strong>A</strong> is correct but <strong>R</strong> is not correct."),
  ["B"],
  p(r"\(\mathrm{TlI_3 \rightarrow Tl^{+}I_3^{-}}\) ; \(\mathrm{CsI_3 \rightarrow Cs^{+}I_3^{-}}\)",
    r"\(_{81}\mathrm{Tl} = [\mathrm{Xe}]_{54}\, 4f^{14}, 5d^{10}, 6s^2, 6p^1\)"))

at(4)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify A in the given chemical reaction.",
    img(7, 4, (230, 275, 720, 370), "benzene ring with two ortho CH2CH2CHO chains, treated with NaOH, C2H5OH/H2O and heat, giving A (major product)", level=215)),
  opts(img(7, 4, (200, 375, 420, 460), "a benzene ring fused to a six-membered ring containing a C=C bearing CHO (a dihydronaphthalene carbaldehyde)", level=215),
       img(7, 4, (635, 375, 800, 470), "a benzene ring fused to a six-membered ring carrying two adjacent C=O groups (a naphthalene-2,3-dione, with CH2 groups on either side)", level=215),
       img(7, 4, (200, 475, 420, 610), "a benzene ring fused to a seven-membered ring containing a C=C bearing CHO (a benzocycloheptene carbaldehyde)", level=215),
       img(7, 4, (635, 500, 860, 610), "a benzene ring with ortho CH2CH2COOH and CH2CH2CH2OH side chains", level=215)),
  ["C"],
  p(img(7, 4, (170, 650, 1100, 800), "the dialdehyde undergoes intramolecular aldol addition with NaOH to give a seven-membered ring beta-hydroxy aldehyde fused to benzene, which on heating loses H2O to give the seven-membered ring alpha,beta-unsaturated aldehyde (CHO on the C=C)", level=215)))

q(8, "Amines",
  p("A. Phenyl methanamine", "B. N,N-Dimethylaniline", "C. N-Methyl aniline", "D. Benzenamine",
    "Choose the correct order of basic nature of the above amines."),
  opts("D > B > C > A", "A > B > C > D", "D > C > B > A", "A > C > B > D"),
  ["B"],
  p("Basic strength order is",
    img(8, 4, (170, 1090, 930, 1260), "phenylmethanamine (C6H5CH2NH2) > N,N-dimethylaniline (C6H5N(CH3)2) > N-methylaniline (C6H5NHCH3) > benzenamine (aniline, C6H5NH2)", level=215)))

at(5)

q(9, "Chemical Bonding and Molecular Structure",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<strong>Column-I (Molecule)</strong>: (a) \\(\\mathrm{Ne_2}\\), (b) \\(\\mathrm{N_2}\\), (c) \\(\\mathrm{F_2}\\), (d) \\(\\mathrm{O_2}\\)",
    "<strong>Column-II (Bond Order)</strong>: (i) 1, (ii) 2, (iii) 0, (iv) 3"),
  opts("a - ii, b - i, c - iv, d - iii", "a - iii, b - iv, c - i, d - ii",
       "a - i, b - ii, c - iii, d - iv", "a - iv, b - iii, c - ii, d - i"),
  ["B"],
  p(r"Bond order: (a) \(\mathrm{Ne_2}\) - 0; (b) \(\mathrm{N_2}\) - 3; (c) \(\mathrm{F_2}\) - 1; (d) \(\mathrm{O_2}\) - 2."))

q(10, "Haloalkanes and Haloarenes",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<strong>List-I</strong>",
    "(a) " + img(10, 5, (228, 797, 668, 912), "benzenediazonium chloride (C6H5N2+ Cl-) with Cu2Cl2 gives chlorobenzene plus N2", level=215),
    "(b) " + img(10, 5, (228, 922, 668, 1038), "benzenediazonium chloride (C6H5N2+ Cl-) with Cu, HCl gives chlorobenzene plus N2", level=215),
    r"(c) \(\mathrm{2CH_3CH_2Cl + 2Na \xrightarrow{Ether} C_2H_5\text{-}C_2H_5 + 2NaCl}\)",
    r"(d) \(\mathrm{2C_6H_5Cl + 2Na \xrightarrow{Ether} C_6H_5\text{-}C_6H_5 + 2NaCl}\)",
    "<strong>List-II</strong>: (i) Wurtz reaction, (ii) Sandmeyer reaction, (iii) Fittig reaction, (iv) Gatterman reaction"),
  opts("a - iii, b - i, c - iv, d - ii", "a - ii, b - i, c - iv, d - iii",
       "a - iii, b - iv, c - i, d - ii", "a - ii, b - iv, c - i, d - iii"),
  ["D"],
  p("From theory."))

at(6)

q(11, "Biomolecules",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<strong>List-I</strong>: (a) Sucrose, (b) Lactose, (c) Maltose",
    r"<strong>List-II</strong>: (i) \(\beta\)-D-Galactose and \(\beta\)-D-Glucose, (ii) \(\alpha\)-D-Glucose and \(\beta\)-D-Fructose, (iii) \(\alpha\)-D-Glucose and \(\alpha\)-D-Glucose",
    "Choose the correct answer from the options given below:"),
  opts("a - i, b - iii, c - ii", "a - iii, b - ii, c - i", "a - iii, b - i, c - ii", "a - ii, b - i, c - iii"),
  ["D"],
  p(img(11, 6, (185, 448, 1005, 995), "table of disaccharides with structure and monomeric unit linkage: maltose, two alpha-D-glucose units joined by an alpha-1,4-glycosidic linkage; sucrose, alpha-D-glucose and beta-D-fructose joined by an alpha-1,beta-2 glycosidic linkage; lactose, beta-D-glucose and beta-D-galactose joined by a beta-1,4 linkage", level=215)))

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p("2,4-DNP test can be used to identify:"),
  opts("aldehyde", "halogens", "ether", "amine"),
  ["A"],
  p("Carbonyl group (aldehyde &amp; ketone) give positive test with 2,4-DNP."))

q(13, "Surface Chemistry",
  p(r"The nature of charge on resulting colloidal particles when \(\mathrm{FeCl_3}\) is added to excess of hot water is:"),
  opts("sometimes positive and sometimes negative", "neutral", "positive", "negative"),
  ["C"],
  p(r"\(\mathrm{Fe(OH)_3}\) sol prepared by the hydrolysis of \(\mathrm{FeCl_3}\) solution adsorbs \(\mathrm{Fe^{3+}}\) and this is positively charged.",
    r"\(\mathrm{FeCl_3 + 3H_2O \rightleftharpoons Fe(OH)_3 + 3HCl}\) ; \(\mathrm{Fe(OH)_3 + FeCl_3 \rightarrow Fe(OH)_3\,Fe^{3+} : 3Cl^-}\) (\(\mathrm{Fe(OH)_3\,Fe^{3+}}\) is the fixed part, \(\mathrm{3Cl^-}\) the diffused part).",
    r"Positive charge on colloidal sol is due to adsorption of \(\mathrm{Fe^{3+}}\) ion (common ion between \(\mathrm{Fe(OH)_3}\) and \(\mathrm{FeCl_3}\))."))

at(7)

q(14, "Hydrocarbons",
  p(img(14, 7, (170, 335, 460, 445), "skeletal structure of 4-ethylhexan-3-one (a zig-zag chain with a C=O and an ethyl branch on the carbon next to it), treated with 1) Zn/HCl, 2) Cr2O3, 773 K, 10-20 atm", level=215),
    "Considering the above reaction, the major product among the following is :"),
  opts(img(14, 7, (202, 495, 330, 610), "ethylbenzene: a benzene ring with a CH2CH3 group", level=215),
       img(14, 7, (418, 495, 560, 610), "o-xylene: a benzene ring with two adjacent CH3 groups", level=215),
       img(14, 7, (636, 495, 790, 610), "propylbenzene: a benzene ring with a CH2CH2CH3 group", level=215),
       img(14, 7, (852, 495, 990, 610), "propiophenone: a benzene ring with a COCH2CH3 group", level=215)),
  ["A"],
  p(img(14, 7, (170, 650, 760, 770), "the ketone is reduced by Zn/Hg, HCl (Clemmensen) to the alkane 3-ethylhexane skeleton, which on Cr2O3 at 773 K (aromatisation) gives ethylbenzene", level=215)))

q(15, "Practical Chemistry",
  p(r"Ceric ammonium nitrate and \(\mathrm{CHCl_3}\)/alc. KOH and used for the identification functional groups present in \(\ldots\) and \(\ldots\) Respectively."),
  opts("amine, alcohol", "alcohol, phenol", "alcohol, amine", "amine, phenol"),
  ["C"],
  p(r"Alcohols give positive test with Ceric ammonium nitrate &amp; 1\(^\circ\) amines give positive test with \(\mathrm{CHCl_3}\) + KOH i.e. carbylamine test."),
  key="Verified on review (printed key: option 2)",
  note="The printed key is option 2 (alcohol, phenol), but ceric ammonium nitrate tests for alcohols and CHCl3/alc. KOH is the carbylamine test for primary amines, as the printed solution itself says, so the answer is option 3 (alcohol, amine).")

q(16, "General Principles and Processes of Isolation of Elements",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<strong>List-I</strong>: (a) Sodium Carbonate, (b) Titanium, (c) Chlorine, (d) Sodium Hydroxide",
    "<strong>List-II</strong>: (i) Deacon, (ii) Castner-Kellner, (iii) Van-Arkel, (iv) Solvay",
    "Choose the correct answer from the options given below:"),
  opts("a - i, b - iii, c - iv, d - ii", "a - iv, b - i, c - ii, d - iii",
       "a - iv, b - iii, c - i, d - ii", "a - iii, b - ii, c - i, d - iv"),
  ["C"],
  p(r"(a) \(\mathrm{Na_2CO_3}\) - (i) Solvay's process; (b) Ti - (ii) Van Arkel process; (c) \(\mathrm{Cl_2}\) - (iii) Deacon's process; (d) NaOH - (iv) Castner Kellner process.",
    "(In the source's solution the roman numerals are listed in a different order, but the matches are the same as in option (3).)"))

at(8)

q(17, "Alcohols, Phenols and Ethers",
  p("Identify A in the given reaction,",
    img(17, 8, (230, 440, 700, 610), "a tetralin (tetrahydronaphthalene) with a phenolic OH on the aromatic ring, a CH2OH on the ring next to it, and an alcoholic OH on the saturated ring, treated with SOCl2 to give A (major product)", level=215)),
  opts(img(17, 8, (202, 620, 340, 780), "tetralin with Cl on the aromatic ring, CH2Cl on the ring and Cl on the saturated ring", level=215),
       img(17, 8, (418, 620, 560, 780), "tetralin with the phenolic OH retained on the aromatic ring, CH2Cl on the ring and Cl on the saturated ring", level=215),
       img(17, 8, (636, 620, 780, 780), "tetralin with the phenolic OH and the alcoholic OH retained and CH2Cl on the ring", level=215),
       img(17, 8, (852, 620, 990, 780), "tetralin with Cl on the aromatic ring, alcoholic OH retained and CH2OH retained", level=215)),
  ["B"],
  p(img(17, 8, (170, 820, 600, 990), "SOCl2 converts the alcoholic OH and the benzylic CH2OH to Cl and CH2Cl, while the phenolic OH is retained", level=215)))

q(18, "Classification of Elements and Periodicity in Properties",
  p("The correct order of electron gain enthalpy is :"),
  opts(r"\(\mathrm{S > Se > Te > O}\)", r"\(\mathrm{Te > Se > S > O}\)", r"\(\mathrm{O > S > Se > Te}\)", r"\(\mathrm{S > O > Se > Te}\)"),
  ["A"],
  p(r"Electron gain enthalpy (kJ/mol): O \(-141\), S \(-200\), Se \(-195\), Te \(-190\), Po \(-174\).",
    r"Correct order of \(\Delta H_{eg} = \mathrm{S > Se > Te > O}\)"))

at(9)

q(19, "Hydrogen",
  p(r"Which of the following forms of hydrogen emits low energy \(\beta^-\) particles ?"),
  opts(r"Deuterium \(^2_1\mathrm{H}\)", r"Protium \(^1_1\mathrm{H}\)", r"Proton \(\mathrm{H^+}\)", r"Tritium \(^3_1\mathrm{H}\)"),
  ["D"],
  p(r"\(_1\mathrm{H}^3\) (Tritium) is radioactive.",
    r"\(\frac{n}{p}\) ratio is 2, which is highly unstable, so to reach the stability range of \(\frac{n}{p}\) 1 to 1.5, \(_1\mathrm{H}^3\) emits \(\beta^-\) particle:",
    r"\(_1\mathrm{H}^3 \longrightarrow {_2\mathrm{He}^3} + {_{-1}e^0}\)"))

q(20, "Hydrogen",
  p("Calgon is used for water treatment. Which of the following statement is NOT true about calgon ?"),
  opts("It is also known as Graham's salt.", "It is polymeric compound and is water soluble.",
       r"Calgon contains the \(2^{nd}\) most abundant element by weight in the Earth's crust.",
       r"It doesnot remove \(\mathrm{Ca^{2+}}\) ion by precipitation."),
  ["C"],
  p("(1) Sodium hexametaphosphate is also known as Graham's salt.",
    r"(2) Calgon is sodium hexametaphosphate (\(\mathrm{Na_6P_6O_{18}}\)) or \(\mathrm{(NaPO_3)_6}\).",
    "(3) Fe is second most abundant metal in earth crust. Calgon does not contain it.",
    r"(4) It keeps the \(\mathrm{Mg^{2+}}\) &amp; \(\mathrm{Ca^{2+}}\) in solution.",
    r"\(\mathrm{Na_6P_6O_{18} \longrightarrow Na_4P_6O_{18}^{2-} + 2Na^+}\)",
    r"\(\mathrm{M^{2+} + Na_4P_6O_{18}^{2-} \longrightarrow [Na_2MP_6O_{18}]^{2-} + 2Na^+}\)"))

q(21, "Redox Reactions",
  p(r"In mildly alkaline medium, thiosulphate ion is oxidized by \(\mathrm{MnO_4^-}\) to A. The oxidation state of sulphur in A is \(\ldots\)."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{S_2O_3^{2-} + MnO_4^- \xrightarrow[\text{(Weakly Basic)}]{OH^-} SO_4^{2-}(aq) + MnO_2}\) (A is \(\mathrm{SO_4^{2-}}\))",
    "So oxidation state of sulphur in product A is +6."))

at(10)

q(22, "Equilibrium",
  p(r"The pH of ammonium phosphate solution, if \(\mathrm{p}K_a\) of phosphoric acid and \(\mathrm{p}K_b\) of ammonium hydroxide are 5.23 and 4.75 respectively, is \(\ldots\)."),
  [],
  {"value": 7, "tolerance": 0},
  p("It is salt of WAWB",
    r"\(\mathrm{pH} = 7 + \frac{1}{2}\mathrm{p}K_a - \frac{1}{2}\mathrm{p}K_b\)",
    r"\(= 7 + \frac{5.23}{2} - \frac{4.75}{2}\)",
    r"\(= 7 + 2.615 - 2.375\)",
    r"\(\mathrm{pH} = 7.24\)"))

q(23, "Coordination Compounds",
  p(r"The number of stereoisomers possible for \(\mathrm{[Co(Ox)_2(Br)(NH_3)]^{2-}}\) is \(\ldots\). [Ox = oxalate]"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(23, 10, (170, 635, 620, 915), "two octahedral complexes of Co with two bidentate oxalate (Ox) ligands, Br and NH3: the trans isomer with Br and NH3 on the vertical axis, and the cis isomer (d + l pair, optically active)", level=215)))

q(24, "Chemical Kinetics",
  p(r"If the activation energy of a reaction is 80.9 kJ \(\mathrm{mol^{-1}}\), the fraction of molecules at 700 K, having enough energy to react to form products is \(e^{-x}\). The value of x is \(\ldots\). [Use R = 8.31 \(\mathrm{JK^{-1}\,mol^{-1}}\)]"),
  [],
  {"value": 14, "tolerance": 0},
  p(r"Fraction of molecules crossing activation energy barrier \(= e^{-E_a/RT}\)",
    r"\(= e^{-\frac{80.3 \times 10^3}{8.314 \times 700}}\)",
    r"\(= e^{-13.8}\)",
    r"So \(x = 13.8 \approx 14\)"),
  note="The solution uses E_a = 80.3 kJ/mol and R = 8.314, whereas the question gives 80.9 kJ/mol and R = 8.31. With the question's values x = 80900/(8.31 x 700) = 13.9, which also rounds to 14.")

at(11)

q(25, "Solutions",
  p(r"When 12.2 g of benzoic acid is dissolved in 100 g of water, freezing point of solution was found to be \(-0.93^\circ\)C (\(K_f(\mathrm{H_2O}) = 1.86\) K kg \(\mathrm{mol^{-1}}\)). The number (n) of benzoic acid molecules associated (assuming 100% association) is \(\ldots\)."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\Delta T_f = i k_f m\)",
    r"\(0.93 = i \times 1.86 \left\{\frac{12.2 \times 1000}{122 \times 100}\right\}\)",
    r"\(i = 0.5\)",
    "Therefore benzoic acid associated as dimer.",
    r"\(n(\mathrm{C_6H_5COOH}) \longrightarrow (\mathrm{C_6H_5COOH})_n\)",
    r"\(i = 1 + \left(\frac{1}{n} - 1\right)\beta\) (\(\beta = 1\) for 100% association)",
    r"\(0.5 = \left\{1 + \left(\frac{1}{n} - 1\right)1\right\}\)",
    r"so \(n = 2\)"))

q(26, "Structure of Atom",
  p(r"A ball weighing 10 g is moving with a velocity of 90 \(\mathrm{ms^{-1}}\). If the uncertainty in its velocity is 5%, then the uncertainty in its position is \(\ldots \times 10^{-33}\) m. (Rounded off to the nearest integer). (Given h = \(6.63 \times 10^{-34}\) Js)."),
  [],
  {"value": 1, "tolerance": 0},
  p("From Heisenberg's principle of uncertainty",
    r"\((\Delta x)(\Delta p) = \frac{h}{4\pi}\) (SI unit)",
    r"\((\Delta P = m \Delta V)\)",
    r"\(\Delta x \times \frac{10}{1000} \times 90 \times \frac{5}{100} = \frac{6.62 \times 10^{-34}}{4 \times \frac{22}{7}}\)",
    r"\(\Delta x = 1.17 \times 10^{-33}\)",
    r"Or \(= x \times 10^{-33}\), so \(x = 1\)"))

q(27, "Some Basic Concepts of Chemistry",
  p(r"The \(\mathrm{NaNO_3}\) weighed out to make 50 ml of an aqueous solution containing 70.0 mg \(\mathrm{Na^+}\) per mL is \(\ldots\) g. (Rounded of to the nearest integer) [Given : Atomic weight in g \(\mathrm{mol^{-1}}\), Na : 23, N : 14, O : 16]"),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\([\mathrm{Na^+}] = \frac{70 \times 10^{-3}/23}{1/1000} = \frac{70}{23}\) M",
    r"Also, \([\mathrm{Na^+}] = [\mathrm{NaNO_3}] = \frac{70}{23}\) M",
    r"Millimoles of \(\mathrm{NaNO_3} = \frac{70}{23} \times 50\)",
    r"moles of \(\mathrm{NaNO_3} = \frac{70}{23} \times 50 \times 10^{-3}\)",
    r"mass of \(\mathrm{NaNO_3}\)(g) \(= \frac{70}{23} \times 50 \times 10^{-3} \times 85 = 12.93\) g"))

at(12)

q(28, "The Solid State",
  p(r"The number of octahedral voids per lattice site in a lattice is \(\ldots\). (Rounded off to the nearest integer)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"For FCC unit cell Z = 4",
    r"TV = 2(Z) and OV = (Z)",
    "So, no. of octahedral void in FCC lattice = 4.",
    "So, Number of octahedral voids per lattice site in a lattice is = 1"))

q(29, "Electrochemistry",
  p(r"Emf of the following cell at 298 K in V is \(x \times 10^{-2}\).",
    r"\(\mathrm{Zn \mid Zn^{2+}(0.1\ M) \parallel Ag^{+}(0.01\ M) \mid Ag}\)",
    r"The value of x is \(\ldots\). (Rounded off to the nearest integer)",
    r"[Given : \(E^\circ_{\mathrm{Zn^{2+}|Zn}} = -0.76\) V, \(E^\circ_{\mathrm{Ag^{+}|Ag}} = 0.80\) V; \(\frac{2.303\,RT}{F} = 0.059\)]"),
  [],
  {"value": 147, "tolerance": 0},
  p(r"Anode (oxidation): \(\mathrm{Zn(s) \longrightarrow Zn^{2+}(aq) + 2e^-}\)",
    r"Cathode (reduction): \(\mathrm{2Ag^+(aq) + 2e^- \longrightarrow 2Ag(s)}\)",
    r"Overall reaction: \(\mathrm{Zn(s) + 2Ag^+(aq) \longrightarrow Zn^{2+}(aq) + 2Ag(s)}\)",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.059}{2}\log\frac{[\mathrm{Zn^{2+}}]}{[\mathrm{Ag^+}]^2}\)",
    r"\(= (0.76 + 0.8) - \frac{0.059}{2}\log\frac{0.1}{(0.01)^2}\)",
    r"\(= 1.56 - \frac{0.059}{2}\log 10^3\)",
    r"\(= 1.56 - \frac{0.059}{2} \times 3\)",
    r"\(= 1.56 - 0.09\)",
    r"\(= 1.47 = 147 \times 10^{-2}\) V"))

at(13)

q(30, "Thermodynamics",
  p(r"The average S-F bond energy in kJ \(\mathrm{mol^{-1}}\) of \(\mathrm{SF_6}\) is \(\ldots\). (Rounded off to the nearest integer). [Given : The values of standard enthalpy of formation of \(\mathrm{SF_6(g)}\), S(g) and F(g) are \(-1100\), 275 and 80 kJ \(\mathrm{mol^{-1}}\) respectively]"),
  [],
  {"value": 309, "tolerance": 0},
  p(r"\(\mathrm{SF_6(g) \longrightarrow S(g) + 6F(g)}\)",
    r"\(\Delta H^\circ_{reaction} = 6(\mathrm{BE_{S-F}}) = \Delta H^\circ_f(\mathrm{S,g}) + 6\Delta H^\circ_f(\mathrm{F,g}) - \Delta H^\circ_f(\mathrm{SF_6,g})\)",
    r"\(= 275 + 6 \times 80 - (-1100)\)",
    r"\(= 1855\)",
    r"\(\mathrm{BE_{S-F}} = \frac{1855}{6} = 309.17\) kJ/mol \(\approx 309\) kJ/mol"))

paper.save()
