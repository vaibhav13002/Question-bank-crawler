"""JEE Advanced 2025 Paper 1, Chemistry (Q1 - Q16 as printed), from Resonance's solutions PDF; answers from the official final key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "The p-Block Elements",
  p(r"The heating of \(\mathrm{NH_4NO_2}\) at 60&ndash;70&deg;C and \(\mathrm{NH_4NO_3}\) at 200&ndash;250&deg;C is associated with the formation of nitrogen containing compounds X and Y, respectively. X and Y, respectively, are"),
  opts(r"\(\mathrm{N_2}\) and \(\mathrm{N_2O}\)", r"\(\mathrm{NH_3}\) and \(\mathrm{NO_2}\)", r"NO and \(\mathrm{N_2O}\)", r"\(\mathrm{N_2}\) and \(\mathrm{NH_3}\)"),
  ["A"],
  p(r"\(\mathrm{NH_4NO_2 \xrightarrow{\Delta} N_2 + 2H_2O}\)",
    r"\(\mathrm{NH_4NO_3 \xrightarrow{\Delta} N_2O + 2H_2O}\)"))

q(2, "Coordination Compounds",
  p(r"The correct order of the wavelength maxima of the absorption band in the ultraviolet-visible region for the given complexes is :"),
  opts(r"\(\mathrm{[Co(CN)_6]^{3-} \lt [Co(NH_3)_6]^{3+} \lt [Co(NH_3)_5(H_2O)]^{3+} \lt [Co(NH_3)_5(Cl)]^{2+}}\)",
       r"\(\mathrm{[Co(NH_3)_5(Cl)]^{2+} \lt [Co(NH_3)_5(H_2O)]^{3+} \lt [Co(NH_3)_6]^{3+} \lt [Co(CN)_6]^{3-}}\)",
       r"\(\mathrm{[Co(CN)_6]^{3-} \lt [Co(NH_3)_5(Cl)]^{2+} \lt [Co(NH_3)_5(H_2O)]^{3+} \lt [Co(NH_3)_6]^{3+}}\)",
       r"\(\mathrm{[Co(NH_3)_6]^{3+} \lt [Co(CN)_6]^{3-} \lt [Co(NH_3)_5(Cl)]^{2+} \lt [Co(NH_3)_5(H_2O)]^{3+}}\)"),
  ["A"],
  p(r"\(\lambda_{absorbed} \propto \dfrac{1}{\text{strength of ligand}}\)",
    r"Order: \(\mathrm{[Co(CN)_6]^{3-} \lt [Co(NH_3)_6]^{3+} \lt [Co(NH_3)_5(H_2O)]^{3+} \lt [Co(NH_3)_5(Cl)]^{2+}}\)"))

q(3, "The d- and f-Block Elements",
  p("One of the products formed from the reaction of permanganate ion with iodide ion in neutral aqueous medium is :"),
  opts(r"\(\mathrm{I_2}\)", r"\(\mathrm{IO_3^-}\)", r"\(\mathrm{IO_4^-}\)", r"\(\mathrm{IO_2^-}\)"),
  ["B"],
  p(r"\(\mathrm{MnO_4^- + I^- + H_2O \longrightarrow MnO_2 + IO_3^- + OH^-}\)"))

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Consider the depicted hydrogen (H) in the hydrocarbons given below. The most acidic hydrogen (H) is"),
  opts(img(4, 24, (240, 205, 345, 340), "option A: a methylenecyclopentadiene ring carrying an isopropyl group whose tertiary hydrogen H is marked", src="key"),
       img(4, 24, (685, 207, 800, 335), "option B: a methylcyclopentadiene ring joined by a double bond to a carbon carrying a methyl group and a CH2 group whose hydrogen H is marked", src="key"),
       img(4, 24, (240, 350, 350, 435), "option C: a methylenecyclopentadiene ring carrying an isopropyl group whose tertiary hydrogen H is marked", src="key"),
       img(4, 24, (685, 350, 800, 480), "option D: a methylenecyclopentene ring joined by a double bond to a carbon carrying a methyl group and a CH2 group whose hydrogen H is marked", src="key")),
  ["B"],
  p(img(4, 5, (95, 100, 1000, 700), "removal of the marked hydrogen from each of A, B, C and D with the resulting anion and its resonance; the anion from B is an aromatic cyclopentadienyl anion, the most stable")),
  )

at(6)

q(5, "Chemical Bonding and Molecular Structure",
  p(r"Regarding the molecular orbital (MO) energy levels for homonuclear diatomic molecules, the INCORRECT statement(s) is (are)"),
  opts(r"Bond order of \(\mathrm{Ne_2}\) is zero",
       r"The highest occupied molecular orbital (HOMO) of \(\mathrm{F_2}\) is \(\sigma\)-type.",
       r"Bond energy of \(\mathrm{O_2^+}\) is smaller than the bond energy of \(\mathrm{O_2}\).",
       r"Bond length of \(\mathrm{Li_2}\) is larger than the bond length of \(\mathrm{B_2}\)."),
  ["B", "C"],
  p(r"\(\mathrm{Ne_2}\): Bond order \(= \dfrac{10-10}{2} = 0\)",
    r"\(\mathrm{F_2}\): HOMO is \(\pi^*2p_x = \pi^*2p_y\)",
    r"Bond energy (\(\propto\) Bond order): \(\mathrm{O_2}\) (2) \(\lt\) \(\mathrm{O_2^+}\) (2.5)",
    r"Bond length: \(\mathrm{B_2} \gt \mathrm{Li_2}\) (larger atom forms longer bond)"),
  multi=True)

q(6, "The d- and f-Block Elements",
  p("The pair(s) of diamagnetic ions is (are)"),
  opts(r"\(\mathrm{La^{3+}}\), \(\mathrm{Ce^{4+}}\)", r"\(\mathrm{Yb^{2+}}\), \(\mathrm{Lu^{3+}}\)", r"\(\mathrm{La^{2+}}\), \(\mathrm{Ce^{3+}}\)", r"\(\mathrm{Yb^{3+}}\), \(\mathrm{Lu^{2+}}\)"),
  ["A", "B"],
  p(r"\(\mathrm{La^{3+}}\): [Xe] \(4f^0 5d^0 6s^0\), 0 unpaired electrons, diamagnetic",
    r"\(\mathrm{Ce^{4+}}\): [Xe] \(4f^0 5d^0 6s^0\), 0 unpaired electrons, diamagnetic",
    r"\(\mathrm{Yb^{2+}}\): [Xe] \(4f^{14} 5d^0 6s^0\), 0 unpaired electrons, diamagnetic",
    r"\(\mathrm{Lu^{3+}}\): [Xe] \(4f^{14} 5d^0 6s^0\), 0 unpaired electrons, diamagnetic",
    r"\(\mathrm{La^{2+}}\): [Xe] \(4f^0 5d^1 6s^0\), 1 unpaired electron, paramagnetic",
    r"\(\mathrm{Ce^{3+}}\): [Xe] \(4f^1 5d^0 6s^0\), 1 unpaired electron, paramagnetic",
    r"\(\mathrm{Yb^{3+}}\): [Xe] \(4f^{13} 5d^0 6s^0\), 1 unpaired electron, paramagnetic",
    r"\(\mathrm{Lu^{2+}}\): [Xe] \(4f^{14} 5d^1 6s^0\), 1 unpaired electron, paramagnetic"),
  multi=True)

q(7, "Haloalkanes and Haloarenes",
  p("For the reaction sequence given below, the correct statement(s) is (are)",
    img(7, 6, (170, 905, 640, 1085), "cyclohexene reacts with HBr to give P; P gives Q by the Finkelstein reaction and R by the Swarts reaction"),
    "(In the options, X is any atom other than carbon and hydrogen, and it is different in P, Q and R)"),
  opts(r"C&ndash;X bond length in P, Q and R follows the order Q &gt; R &gt; P.",
       r"C&ndash;X bond enthalpy in P, Q and R follows the order R &gt; P &gt; Q.",
       r"Relative reactivity toward S<sub>N</sub>2 reaction in P, Q and R follows the order P &gt; R &gt; Q.",
       r"p<i>K</i><sub>a</sub> value of the conjugate acids of the leaving groups in P, Q and R follows the order R &gt; Q &gt; P."),
  ["B"],
  p(img(7, 7, (150, 100, 640, 385), "cyclohexene with HBr gives bromocyclohexane (P); NaI in acetone (Finkelstein reaction) gives iodocyclohexane (Q); AgF (Swarts reaction) gives fluorocyclohexane (R)"),
    r"C&ndash;X bond length: Q &gt; P &gt; R",
    r"C&ndash;X bond enthalpy: R &gt; P &gt; Q",
    r"S<sub>N</sub>2 reaction order: Q &gt; P &gt; R",
    r"p<i>K</i><sub>a</sub> value: (HF &gt; HBr &gt; HI) R &gt; P &gt; Q"),
  multi=True)

at(7)

q(8, "Electrochemistry",
  p(r"In an electrochemical cell, dichromate ions in aqueous acidic medium are reduced to \(\mathrm{Cr^{3+}}\). The current (in amperes) that flows through the cell for 48.25 minutes to produce 1 mole of \(\mathrm{Cr^{3+}}\) is ______.",
    r"Use: 1 Faraday = 96500 C mol<sup>&minus;1</sup>"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \longrightarrow 2Cr^{3+} + 7H_2O}\)",
    r"3 mole of electrons produce 1 mole of \(\mathrm{Cr^{3+}}\)",
    r"\(Q = it\)",
    r"\(i \times 48.25 \times 60 = 3 \times 96500\)",
    r"\(i = \dfrac{3 \times 96500}{48.25 \times 60} = 100\) amp"))

q(9, "Equilibrium",
  p(r"At 25&deg;C, the concentration of \(\mathrm{H^+}\) ions in \(1.00 \times 10^{-3}\) M aqueous solution of a weak monobasic acid having acid dissociation constant (\(K_a\)) of \(4.00 \times 10^{-11}\) is \(X \times 10^{-7}\) M. The value of \(X\) is ______.",
    r"Use: Ionic product of water (\(K_w\)) \(= 1.00 \times 10^{-14}\) at 25&deg;C"),
  [],
  {"value": 2.25, "tolerance": 0.05},
  p(r"\([\mathrm{H^+}] = \sqrt{C_1 K_{a_1} + K_w}\)",
    r"\(= \sqrt{1 \times 10^{-3} \times 4 \times 10^{-11} + 10^{-14}}\)",
    r"\(= \sqrt{5 \times 10^{-14}}\)",
    r"\(= 2.23 \times 10^{-7}\) M"),
  key="JEE (Advanced) 2025 final answer key (accepted range 2.2 to 2.3)")

at(8)

q(10, "States of Matter",
  p(r"Molar volume (\(V_m\)) of a van der Waals gas can be calculated by expressing the van der Waals equation as a cubic equation with \(V_m\) as the variable. The ratio (in mol dm<sup>&minus;3</sup>) of the coefficient of \(V_m^2\) to the coefficient of \(V_m\) for a gas having van der Waals constants \(a = 6.0\) dm<sup>6</sup> atm mol<sup>&minus;2</sup> and \(b = 0.060\) dm<sup>3</sup> mol<sup>&minus;1</sup> at 300 K and 300 atm is ______.",
    r"Use: Universal gas constant (R) = 0.082 dm<sup>3</sup> atm mol<sup>&minus;1</sup> K<sup>&minus;1</sup>"),
  [],
  {"value": -7.1, "tolerance": 0.1},
  p(r"van der Waals equation: \(\left(P + \dfrac{a}{V_m^2}\right)(V_m - b) = RT\)",
    r"\((PV_m^2 + a)(V_m - b) = V_m^2 RT\)",
    r"\(PV_m^3 + aV_m - PbV_m^2 - ab = V_m^2 RT\)",
    r"\(PV_m^3 - [Pb + RT]V_m^2 + aV_m - ab = 0\)",
    r"So the ratio of coefficients of \(V_m^2\) and \(V_m\) is",
    r"\(\dfrac{-[Pb + RT]}{a} = \dfrac{-[300 \times 0.06 + 0.082 \times 300]}{6} = \dfrac{-[18 + 24.6]}{6} = -7.1\)"),
  key="JEE (Advanced) 2025 final answer key (accepted range -7.2 to -7)")

q(11, "Thermodynamics",
  p(r"Considering ideal gas behavior, the expansion work done (in kJ) when 144 g of water is electrolyzed completely under constant pressure at 300 K is ______.",
    r"Use: Universal gas constant (R) = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>; Atomic mass (in amu): H = 1, O = 16"),
  [],
  {"value": 29.875, "tolerance": 0.075},
  p(r"\(\mathrm{2H_2O(l) \longrightarrow 2H_2(g) + O_2(g)}\)",
    r"144 g \(= \dfrac{144}{18} = 8\) mol water gives 8 mol \(\mathrm{H_2}\) and 4 mol \(\mathrm{O_2}\)",
    r"\(w = -\Delta n_g RT\)",
    r"\(= -\dfrac{12 \times 8.3 \times 300}{1000}\) kJ \(= -29.88\) kJ"),
  status="NEEDS_REVIEW",
  key="JEE (Advanced) 2025 final answer key (accepted ranges -29.95 to -29.8 or 29.8 to 29.95)",
  note="The official key accepts either sign, -29.95 to -29.8 or 29.8 to 29.95. Stored as the magnitude 29.875 with tolerance 0.075; the grader cannot accept the negative range, so check how a negative entry should be handled.")

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The monomer (X) involved in the synthesis of Nylon 6,6 gives positive carbylamine test. If 10 moles of X are analyzed using Dumas method, the amount (in grams) of nitrogen gas evolved is ______.",
    r"Use: Atomic mass of N (in amu) = 14"),
  [],
  {"value": 280, "tolerance": 0},
  p(r"1 mole \(\mathrm{NH_2{-}(CH_2)_6{-}NH_2}\) gives 1 mole \(\mathrm{N_2}\) gas in the Dumas method.",
    r"So, 10 mole \(\mathrm{NH_2{-}(CH_2)_6{-}NH_2}\) gives 10 mole or 280 g \(\mathrm{N_2}\) gas."))

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p("The reaction sequence given below is carried out with 16 moles of X. The yield of the major product in each step is given below the product in parentheses. The amount (in grams) of S produced is ______.",
    img(13, 8, (160, 990, 1095, 1265), "X is 2-bromophenyl-1,3-dioxolane; (i) Na, dry ether (ii) H3O+ gives P (molar mass 210, 100%); (i) NaOH, heat (ii) H3O+, heat gives Q (50%); (i) NaOH, CaO (ii) heat gives R (50%); PBr3 in diethyl ether gives T (50%); R with NaH in diethyl ether and T gives S (50%)"),
    r"Use: Atomic mass (in amu): H = 1, C = 12, O = 16, Br = 80"),
  [],
  {"value": 175, "tolerance": 0},
  p(img(13, 9, (95, 100, 1095, 1022), "16 moles of X give 8 moles of the biphenyl-2,2'-dialdehyde P; Cannizzaro reaction gives 4 moles of the hydroxymethyl carboxylic acid Q; decarboxylation gives 2 moles of 2-biphenylmethanol R; PBr5 gives 1 mole of the bromomethyl compound T; R with NaH and T gives 1/2 mole of the ether S"),
    r"Molar mass of S is 350 amu, so mass of S is 175 g."))

at(10)

q(14, "Practical Chemistry",
  p("The correct match of the group reagents in List-I for precipitating the metal ion given in List-II from solutions, is",
    r"List-I: (P) Passing \(\mathrm{H_2S}\) in the presence of \(\mathrm{NH_4OH}\); (Q) \(\mathrm{(NH_4)_2CO_3}\) in the presence of \(\mathrm{NH_4OH}\); (R) \(\mathrm{NH_4OH}\) in the presence of \(\mathrm{NH_4Cl}\); (S) Passing \(\mathrm{H_2S}\) in the presence of dilute HCl",
    r"List-II: (1) \(\mathrm{Cu^{2+}}\); (2) \(\mathrm{Al^{3+}}\); (3) \(\mathrm{Mn^{2+}}\); (4) \(\mathrm{Ba^{2+}}\); (5) \(\mathrm{Mg^{2+}}\)"),
  opts(r"P \(\rightarrow\) 3; Q \(\rightarrow\) 4; R \(\rightarrow\) 2; S \(\rightarrow\) 1",
       r"P \(\rightarrow\) 4; Q \(\rightarrow\) 2; R \(\rightarrow\) 3; S \(\rightarrow\) 1",
       r"P \(\rightarrow\) 3; Q \(\rightarrow\) 4; R \(\rightarrow\) 1; S \(\rightarrow\) 5",
       r"P \(\rightarrow\) 5; Q \(\rightarrow\) 3; R \(\rightarrow\) 2; S \(\rightarrow\) 4"),
  ["A"],
  p(r"(P) Passing \(\mathrm{H_2S}\) in the presence of \(\mathrm{NH_4OH}\) (group IV) \(\rightarrow\) (3) \(\mathrm{Mn^{2+}}\)",
    r"(Q) \(\mathrm{(NH_4)_2CO_3}\) in the presence of \(\mathrm{NH_4OH}\) (group V) \(\rightarrow\) (4) \(\mathrm{Ba^{2+}}\)",
    r"(R) \(\mathrm{NH_4OH}\) in the presence of \(\mathrm{NH_4Cl}\) (group III) \(\rightarrow\) (2) \(\mathrm{Al^{3+}}\)",
    r"(S) Passing \(\mathrm{H_2S}\) in the presence of dilute HCl (group II) \(\rightarrow\) (1) \(\mathrm{Cu^{2+}}\)"))

q(15, "Amines",
  p("The major products obtained from the reactions in List-II are the reactants for the named reactions mentioned in List-I. Match each entry in List-I with the appropriate entry in List-II and choose the correct option.",
    img(15, 30, (200, 280, 1085, 1110), "List-I: (P) Stephen reaction, (Q) Sandmeyer reaction, (R) Hoffmann bromamide degradation reaction, (S) Cannizzaro reaction. List-II: (1) toluene with (i) CrO2Cl2/CS2 (ii) H3O+; (2) benzoic acid with (i) PCl5 (ii) NH3 (iii) P4O10, heat; (3) nitrobenzene with (i) Fe, HCl (ii) HCl, NaNO2 (273-278 K), H2O; (4) toluene with (i) Cl2/hv, H2O (ii) Tollen's reagent (iii) SO2Cl2 (iv) NH3; (5) aniline with (i) (CH3CO)2O, pyridine (ii) HNO3, H2SO4, 288 K (iii) aq. NaOH", src="key")),
  opts(r"P \(\rightarrow\) 2; Q \(\rightarrow\) 4; R \(\rightarrow\) 1; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 3; R \(\rightarrow\) 4; S \(\rightarrow\) 1",
       r"P \(\rightarrow\) 5; Q \(\rightarrow\) 3; R \(\rightarrow\) 4; S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 5; Q \(\rightarrow\) 4; R \(\rightarrow\) 2; S \(\rightarrow\) 1"),
  ["B"],
  p("List-II",
    img(15, 11, (95, 100, 1095, 1265), "the five List-II reaction sequences: (1) toluene to benzaldehyde, which gives the Cannizzaro reaction (S); (2) benzoic acid to benzonitrile, which is the Stephen reaction (P); (3) nitrobenzene to benzenediazonium chloride, which gives the Sandmeyer reaction (Q); (4) toluene to benzaldehyde, benzoic acid, benzoyl chloride and benzamide, which gives the Hoffmann bromamide degradation reaction (R); (5) aniline to acetanilide, p-nitroacetanilide and p-nitroaniline")))

at(12)

q(16, "Biomolecules",
  p("Match the compounds in List-I with the appropriate observations in List-II and choose the correct option.",
    img(16, 31, (200, 200, 1085, 1120), "List-I: (P) a tyrosine-glycine methyl ester dipeptide with a free phenol group, (Q) N-acetyl phenylalanyl-valine methyl ester, (R) anilinium chloride, (S) 2,4,6-trimethylphenylhydrazine. List-II: (1) reaction with phenyl diazonium salt gives yellow dye; (2) reaction with ninhydrin gives purple color and it also reacts with FeCl3 to give violet color; (3) reaction with glucose will give corresponding hydrazone; (4) Lassaigne extract of the compound treated with dilute HCl followed by addition of aqueous FeCl3 gives blood red color; (5) after complete hydrolysis, it will give ninhydrin test and it DOES NOT give positive phthalein dye test", src="key")),
  opts(r"P \(\rightarrow\) 1; Q \(\rightarrow\) 5; R \(\rightarrow\) 4; S \(\rightarrow\) 2",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 5; R \(\rightarrow\) 1; S \(\rightarrow\) 3",
       r"P \(\rightarrow\) 5; Q \(\rightarrow\) 2; R \(\rightarrow\) 1; S \(\rightarrow\) 4",
       r"P \(\rightarrow\) 2; Q \(\rightarrow\) 1; R \(\rightarrow\) 5; S \(\rightarrow\) 3"),
  ["B"],
  p(img(16, 12, (95, 812, 1000, 1150), "(P) with neutral FeCl3 gives a violet color due to the phenol structure; with ninhydrin it gives Ruhemann's purple (blue-violet)"),
    img(16, 13, (95, 95, 1095, 930), "(Q) on complete hydrolysis gives acetyl-phenylalanine fragments, valine, methanol and acetic acid, and with ninhydrin gives Ruhemann's purple, but there is no phenol with a free para position so no phthalein dye test; (R) anilinium chloride with benzenediazonium chloride gives aniline yellow, a yellow dye; (S) with glucose and HCl gives glucose phenylhydrazone"),
    ))

paper.save()
