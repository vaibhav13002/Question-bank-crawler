"""25 Jan 2023 Shift 1, Chemistry (Q31-Q60), from Resonance's questions-and-answers PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Classification of Elements and Periodicity in Properties",
  p("Inert gases have positive electron gain enthalpy. Its correct order is"),
  opts(r"\(\mathrm{He \lt Ne \lt Kr \lt Xe}\)", r"\(\mathrm{He \lt Xe \lt Kr \lt Ne}\)",
       r"\(\mathrm{He \lt kr \lt Xe \lt Ne}\)", r"\(\mathrm{Xe \lt Kr \lt Ne \lt He}\)"),
  ["B"], p(r"Electron gain enthalpy (kJ/mol): He 48, Ne 116, Ar 96, Kr 96, Xe 77."))

q(32, "Structure of Atom",
  p(r"The radius of the 2<sup>nd</sup> orbit of \(\mathrm{Li^{2+}}\) is x. The expected radius of the 3rd orbit of \(\mathrm{Be^{3-}}\) is :"),
  opts(r"\(\frac{16}{27}x\)", r"\(\frac{4}{9}x\)", r"\(\frac{9}{4}x\)", r"\(\frac{27}{16}x\)"),
  ["D"], p(r"\(R = 0.529 \times \frac{n^2}{Z}\)", r"\((r_{\mathrm{Li^{2+}}})_{n=2} = 0.529 \times \frac{(2)^2}{3} = x\)", r"\((r_{\mathrm{Be^{3+}}})_{n=3} = 0.529 \times \frac{(3)^2}{4}\)", r"\(\frac{x}{(r_{\mathrm{Be^{3+}}})_{n=3}} = \frac{r_0 \times (2)^2/3}{r_0 \times (3)^2/4} = \frac{16}{27}\)", r"\(\therefore (r_{\mathrm{Be^{3+}}})_{n=3} = \frac{27x}{16}\)"),
  note=r"Source prints \(\mathrm{Be^{3-}}\) where \(\mathrm{Be^{3+}}\) is meant (its working uses Z = 4); the answer is unaffected.")

q(33, "Haloalkanes and Haloarenes",
  p(r"The compound which will have the lowest rate towards nucleophilc aromatic substitution on treatment with \(\mathrm{OH^-}\) is :"),
  opts(img(33, 2, (170, 1150, 325, 1285), "2,4-dinitrochlorobenzene (NO2 ortho and para to Cl)"),
       img(33, 2, (385, 1150, 545, 1285), "3-nitrochlorobenzene (meta-nitro)"),
       img(33, 2, (600, 1150, 715, 1285), "4-nitrochlorobenzene (para-nitro)"),
       img(33, 2, (820, 1150, 985, 1285), "2-nitrochlorobenzene (ortho-nitro)")),
  ["B"], p("3-Nitrochlorobenzene (Cl with NO<sub>2</sub> at the meta position).", r"Chlorobenzene with strong EWG (i.e. \(\mathrm{-NO_2}\)) undergoes nucleophilic aromatic substitution at faster rate with \(\mathrm{OH^-}\)."))

at(3)

q(34, "The p-Block Elements",
  p(r"Reaction of thionyl chloride with white phosphorus forms a compound [A], which on hydrolysis gives [B] a dibasic acid. [A] and [B] are respectively"),
  opts(r"\(\mathrm{P_4O_6}\) and \(\mathrm{H_3PO_3}\)", r"\(\mathrm{PCl_5}\) and \(\mathrm{H_3PO_3}\)",
       r"\(\mathrm{PCl_3}\) and \(\mathrm{H_3PO_3}\)", r"\(\mathrm{POCl_3}\) and \(\mathrm{H_3PO_4}\)"),
  ["C"], p(r"\(\mathrm{P_4 + 8SOCl_2 \rightarrow 4PCl_3 + 4SO_2 + 2S_2Cl_2}\)  (A = \(\mathrm{PCl_3}\))", r"\(\mathrm{PCl_3 + 3H_2O \rightarrow H_3PO_3 + 3HCl}\)  (B = \(\mathrm{H_3PO_3}\))"))

q(35, "Hydrocarbons",
  p(img(35, 3, (170, 575, 780, 645), "n-heptane skeleton (P) with reagent '?' gives PhCOOH (Q) and PhCH2OH (R)"),
    "The correct sequence of reagents for the preparation of Q and R is:"),
  opts(r"(i) \(\mathrm{Cr_2O_3}\), 770 K, 20 atm; (ii) \(\mathrm{CrO_2Cl_2}\), \(\mathrm{H_3O^+}\); (iii) NaOH; (iv) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{Mo_2O_3}\), \(\Delta\); (ii) \(\mathrm{CrO_2Cl_2}\), \(\mathrm{H_3O^+}\); (iii) NaOH; (iv) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{CrO_2Cl_2}\), \(\mathrm{H_3O^+}\); (ii) \(\mathrm{Cr_2O_3}\), 770 K, 20 atm; (iii) NaOH; (iv) \(\mathrm{H_3O^+}\)",
       r"(i) \(\mathrm{KMnO_4}\), \(\mathrm{OH^-}\); (ii) \(\mathrm{Mo_2O_3}\), \(\Delta\); (iii) NaOH; (iv) \(\mathrm{H_3O^+}\)"),
  ["A"], p(img(35, 3, (170, 850, 1075, 1010), "n-heptane over Cr2O3, 770 K, 20 atm gives toluene; CrO2Cl2 / H3O+ gives benzaldehyde; (iii) NaOH (iv) H3O+ gives Ph-COOH + PhCH2OH (Cannizzaro reaction)")))

q(36, "Practical Chemistry",
  p("Match the List-I with List-II;",
    r"List-I (Cations): A. \(\mathrm{Pb^{2+}}\), \(\mathrm{Cu^{2+}}\); B. \(\mathrm{Al^{3+}}\), \(\mathrm{Fe^{3+}}\); C. \(\mathrm{Co^{2+}}\), \(\mathrm{Ni^{2+}}\); D. \(\mathrm{Ba^{2+}}\), \(\mathrm{Ca^{2+}}\)",
    r"List-II (Group reagents): (i) \(\mathrm{H_2S}\) gas in presence of dilute HCl; (ii) \(\mathrm{(NH_4)_2CO_3}\) in presence of \(\mathrm{NH_4OH}\); (iii) \(\mathrm{NH_4OH}\) in presence of \(\mathrm{NH_4Cl}\); (iv) \(\mathrm{H_2S}\) in presence of \(\mathrm{NH_4OH}\)"),
  opts("A → iv, B → ii, C → iii, D → i", "A → i, B → iii, C → ii, D → iv",
       "A → iii, B → i, C → iv, D → ii", "A → i, B → iii, C → iv, D → ii"),
  ["D"], p("Related with qualitative analysis (Cations)."),
  note=r"Source prints \(\mathrm{Pb^{2-}}\) and \(\mathrm{Al^{3-}}\) where \(\mathrm{Pb^{2+}}\) and \(\mathrm{Al^{3+}}\) are meant; the answer is unaffected.")

at(4)

q(37, "The s-Block Elements",
  p(r"Compound A reacts with \(\mathrm{NH_4Cl}\) and forms a compound B. Compound B reacts with \(\mathrm{H_2O}\) and excess of \(\mathrm{CO_2}\) to form compound C which on passing through or reaction with saturated NaCl solution forms sodium hydrogen carbonate. Compound A, B and C, are respectively."),
  opts(r"\(\mathrm{CaCl_2}\), \(\mathrm{NH_4^+}\), \(\mathrm{(NH_4)_2CO_3}\)", r"\(\mathrm{CaCl_2}\), \(\mathrm{NH_3}\), \(\mathrm{NH_4HCO_3}\)",
       r"\(\mathrm{Ca(OH)_2}\), \(\mathrm{NH_3}\), \(\mathrm{NH_4HCO_3}\)", r"\(\mathrm{Ca(OH)_2}\), \(\mathrm{NH_4^+}\), \(\mathrm{(NH_4)_2CO_3}\)"),
  ["C"], p("Reactions related with Solvay process"))

q(38, "Amines",
  p("The correct order in aqueous medium of basic strength in case of methyl substituted amines is:"),
  opts(r"\(\mathrm{NH_3 \gt Me_3N \gt MeNH_2 \gt Me_2NH}\)", r"\(\mathrm{Me_2NH \gt Me_3N \gt MeNH_2 \gt NH_3}\)",
       r"\(\mathrm{Me_2NH \gt MeNH_2 \gt Me_3N \gt NH_3}\)", r"\(\mathrm{Me_3N \gt Me_2NH \gt MeNH_2 \gt NH_3}\)"),
  ["C"], p(r"The observed basic strength order in aq. medium is \(\mathrm{Me_2NH \gt MeNH_2 \gt Me_3N \gt NH_3}\)"))

q(39, "The s-Block Elements",
  p("Match the List-I with List-II.",
    "List-I (Elements): A. K; B. Ca; C. Sr; D. Ba",
    "List-II (Colour imparted to the flame): I. Brick Red; II. Violet; III. Apple Green; IV. Crimson Red",
    "Choose the correct answer from the options given below:"),
  opts("A – II, B – IV, C – I, D – III", "A – IV, B – III, C – II, D – I",
       "A – II, B – I, C – III, D – IV", "A – II, B – I, C – IV, D – III"),
  ["D"], p("Flame colours: K violet, Ca brick red, Sr crimson red, Ba apple green."))

q(40, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given-below are two statements: one is labelled as Assertion A and the other is labelled as Reason R:",
    "<strong>Assertion A:</strong> Acetal / Ketal is stable in basic medium.",
    "<strong>Reason R:</strong> The high leaving tendency of alkoxide ion gives the stability to acetal / ketal in basic medium.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both A and R are true but R is NOT the correct explanation of A", "A is false but R is true",
       "A is true but R is false", "Both A and R are true and R is the correct explanation of A"),
  ["C"], p("Acetals or ketals are stable in basic medium as alkoxide ion has poor leaving tendency."))

at(5)

q(41, "Biomolecules",
  p("The variation of the rate of an enzyme catalysed reaction with substrate concentration is correctly represented by graph",
    img(41, 5, (170, 170, 1000, 625), "four graphs of rate of reaction against substrate concentration: (a) straight line rising from the origin, (b) straight line falling, (c) curve rising steeply then levelling off (saturation), (d) curve falling and flattening")),
  opts("(b)", "(d)", "(a)", "(c)"),
  ["D"], p("Fact based"))

q(42, "Haloalkanes and Haloarenes",
  p("Identify the product formed (A and E)",
    img(42, 5, (170, 810, 980, 970), "4-nitrotoluene reacts with Br2 to give A, Sn/HCl gives B, NaNO2/HCl at 273-278 K gives C, H3PO2/H2O gives D, then (i) KMnO4/KOH (ii) H3O+ gives E")),
  opts(img(42, 5, (170, 1005, 700, 1165), "A = 2-bromo-4-nitrotoluene; E = 2-bromotoluene"),
       img(42, 5, (170, 1165, 700, 1325), "A = 2,5-dibromo-4-nitrotoluene; E = 2,5-dibromobenzoic acid"),
       img(42, 6, (170, 125, 700, 290), "A = 2-bromo-4-nitrotoluene; E = 2-bromobenzoic acid"),
       img(42, 6, (170, 290, 700, 455), "A = 2-bromo-4-nitrotoluene; E = 2-bromo-5-hydroxybenzoic acid")),
  ["C"], p(img(42, 6, (170, 500, 860, 870), "4-nitrotoluene with Br2 gives 2-bromo-4-nitrotoluene (A); Sn/HCl gives the amine B; NaNO2/HCl gives the diazonium chloride C; H3PO2/H2O gives 2-bromotoluene (D); (i) KMnO4/KOH (ii) H3O+ gives 2-bromobenzoic acid (E)")))

at(6)

q(43, "General Principles and Processes of Isolation of Elements",
  p("Which one the following reactions does not occur during extraction of copper?"),
  opts(r"\(\mathrm{CaO + SiO_2 \rightarrow CaSiO_3}\)", r"\(\mathrm{2\,Cu_2S + 3\,O_2 \rightarrow 2\,Cu_2O + 2\,SO_2}\)",
       r"\(\mathrm{FeO + SiO_2 \rightarrow FeSiO_3}\)", r"\(\mathrm{2\,FeS + 3\,O_2 \rightarrow 2\,FeO + 2\,SO_2}\)"),
  ["A"], p("Magnetic separation process is not involved during extraction of Cu."))

q(44, "Alcohols, Phenols and Ethers",
  p("In the cumene to phenol preparation in presence of air. the intermediate is"),
  opts(img(44, 6, (170, 1090, 325, 1225), "isopropyl phenyl ether"),
       img(44, 6, (385, 1100, 525, 1225), "cumene (isopropylbenzene)"),
       img(44, 6, (600, 1070, 775, 1215), "phenyl acetate"),
       img(44, 6, (815, 1100, 1010, 1235), "cumene hydroperoxide, PhC(CH3)2-O-O-H")),
  ["D"], p(r"Cumene on oxidation with \(\mathrm{O_2}\) gives cumene hydroperoxide, \(\mathrm{PhC(CH_3)_2{-}O{-}O{-}H}\)."))

at(7)

q(45, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following conformation will be the most stable?"),
  opts(img(45, 7, (170, 140, 360, 330), "Newman projection with two Me groups anti (staggered)"),
       img(45, 7, (600, 150, 790, 320), "eclipsed Newman projection with Me eclipsing H"),
       img(45, 7, (170, 325, 360, 490), "Newman projection with the two Me groups eclipsed"),
       img(45, 7, (650, 315, 820, 490), "staggered Newman projection with the two Me groups gauche")),
  ["A"], p("In the 1<sup>st</sup> option bulky Me groups are at anti position. It has least eclipsing as well as least vander-waal strain."),
  note="Option (4) is printed as '(4) 1' in the source; the stray '1' is not part of the option.")

q(46, "Hydrogen",
  p("'25 volume' hydrogen peroxide means"),
  opts(r"100 mL marketed solution contains 25 g of \(\mathrm{H_2O_2}\).", r"1 L marketed solution contains 75 g of \(\mathrm{H_2O_2}\).",
       r"1 L marketed solution contains 250 g of \(\mathrm{H_2O_2}\).", r"1 L marketed solution contains 25 g of \(\mathrm{H_2O_2}\)."),
  ["B"], p(r"25 V \(\mathrm{H_2O_2}\) means : 1 lit of \(\mathrm{H_2O_2}\) on decomposition give 25 lit of \(\mathrm{O_2}\)(g) at NTP", r"\(\mathrm{2H_2O_2(\ell) \longrightarrow 2H_2O(\ell) + O_2(g)}\)", r"\(2\left[\frac{25}{22.4}\right]\) mole \(\longrightarrow \left[\frac{25}{22.4}\right]\) mole", r"Mass of \(\mathrm{H_2O_2} = \frac{2 \times 25}{22.4} \times 34 = 75.89\) gram."))

q(47, "Chemistry in Everyday Life",
  p("Which of the following statement is incorrect for antibiotics?"),
  opts("An antibiotic must be a product of metabolism.", "An antibiotic should be effective in low concentrations.",
       "An antibiotic is a synthetic substance product as a structural analogue of naturally occuring antibiotic.",
       "An antibiotic should promote the growth or survival of microorganisms."),
  ["D"], p("An antibiotic does not promote the growth or survival of microorganisms."))

at(8)

q(48, "Biomolecules",
  p("Match items of Row I with those of Row II.",
    img(48, 8, (170, 185, 1075, 355), "Row I: A = pyranose ring with CH2OH, drawn as a glucopyranose; B = the anomer of A with OH on the right of the anomeric carbon; C = furanose ring with HOCH2 and CH2OH; D = the other anomer of C"),
    r"Row II: (i) \(\alpha\)–D-(–)–Fructofuranose; (ii) \(\beta\)–D-(–)–Fructofuranose; (iii) \(\alpha\)–D-(–)–Glucopyranose; (iv) \(\beta\)–D-(–)–Glucopyranose",
    "Correct match is"),
  opts("A → (iii), B → (iv), C → (ii), D → (i)", "A → (iv), B → (iii), C → (i), D → (ii)",
       "A → (iii), B → (iv), C → (i), D → (ii)", "A → (i), B → (ii), C → (iii), D → (iv)"),
  ["C"], p(img(48, 8, (170, 735, 780, 1290), "(i) alpha-D-(-)-glucopyranose, (ii) beta-D-(-)-glucopyranose, (iii) alpha-D-(-)-fructofuranose, (iv) beta-D-(-)-fructofuranose, drawn in full")))

at(9)

q(49, "Environmental Chemistry",
  p(r"Some reactions of \(\mathrm{NO_2}\) relevant to photochemical smog formation are",
    img(49, 9, (170, 140, 520, 280), "NO2 under sunlight gives X + Y; X reacts with A to give B"),
    "Identify A, B, X and Y"),
  opts(r"X = [O], Y = NO, A = \(\mathrm{O_2}\), B = \(\mathrm{O_3}\)", r"X = \(\mathrm{N_2O}\), Y = [O], A = \(\mathrm{O_3}\), B = NO",
       r"X = \(\frac{1}{2}\mathrm{O_2}\), Y = \(\mathrm{NO_2}\), A = \(\mathrm{O_3}\), B = \(\mathrm{O_2}\)", r"X = NO, Y = [O], A = \(\mathrm{O_2}\), B = \(\mathrm{N_2O_3}\)"),
  ["A"], p(r"\(\mathrm{NO_2 \xrightarrow{sunlight} O + NO}\)  (X = O, Y = NO)", r"\(\mathrm{O + O_2 \rightarrow O_3}\)  (A = \(\mathrm{O_2}\), B = \(\mathrm{O_3}\))"))

q(50, "The Solid State",
  p(r"A cubic solid is made up of two elements X and Y. Atoms of X are present on every alternate corner and one at the center of cube. Y is at \(\frac{1}{3}\)rd of the total faces. The empirical formula of the compound is"),
  opts(r"\(\mathrm{X_2Y_{1.5}}\)", r"\(\mathrm{X_{2.5}Y}\)", r"\(\mathrm{XY_{2.5}}\)", r"\(\mathrm{X_{1.5}Y_2}\)"),
  ["A", "B", "C", "D"], p(r"X = \(4 \times \frac{1}{8}\) [corner] + 1 [body centre] = \(\frac{1}{2} + 1 = \frac{3}{2}\)", r"Y = \(\frac{1}{3} \times 6\) [face centre] \(\times \frac{1}{2} = 1\)", r"Formula \(\Rightarrow \mathrm{X_{3/2}Y_1 = X_{1.5}Y_1}\)"),
  status="BONUS",
  key="Bonus on review (NTA's answer as quoted by Resonance: option 2; Resonance: Bonus)",
  note="No option is correct: X = 4 × 1/8 + 1 = 3/2 and Y = 2 faces × 1/2 = 1, so the formula is X1.5Y (X3Y2), which none of the options gives; NTA's option 2 (X2.5Y) does not follow.")

q(51, "Equilibrium",
  p(r"A litre of buffer solution contains 0.1 mole of each of \(\mathrm{NH_3}\) and \(\mathrm{NH_4Cl}\). On the addition of 0.02 mole of HCl by dissolving. gaseous HCl, the pH of the solution is found to be _______ \(\times 10^{-3}\) (Nearest integer)",
    r"[Given : \(\mathrm{pK_b(NH_3)}\) = 4.745",
    "log 2 = 0.301",
    "log 3 = 0.477",
    "T = 298 K ]"),
  [], {"value": 9079, "tolerance": 0}, p(r"\(\mathrm{NH_3}\) 0.1 mole + \(\mathrm{NH_4Cl}\) 0.1 mole; on adding HCl: \(\mathrm{NH_3 + HCl \rightarrow NH_4Cl}\) gives \(\mathrm{NH_3}\) 0.08 mole and \(\mathrm{NH_4Cl}\) 0.12 mole.", r"\(\mathrm{pOH = pK_b + \log\frac{[NH_4Cl]}{[NH_3]}} = 4.745 + \log\left(\frac{0.12}{0.08}\right) = 4.745 + \log\left(\frac{3}{2}\right)\)", r"\(= 4.745 + [0.48 - 0.30] = 4.745 + 0.18 = 4.921\)", r"pH = 14 − 4.921 = 9.079"))

at(10)

q(52, "Solutions",
  p("The osmotic pressure of solutions of PVC in cyclohexanone at 300 K are plotted on the graph . The molar mass of PVC is _____ g mol<sup>−1</sup> (Nearest integer)",
    img(52, 10, (170, 660, 570, 915), "graph of pi/C (atm per g/L) against C (g/L): a straight line from the origin with slope 6 x 10^-4"),
    r"(Given : R = 0.083 L atm \(\mathrm{K^{-1}}\) \(\mathrm{mol^{-1}}\))"),
  [], {"value": 41500, "tolerance": 0}, p(r"Assuming \(\pi\) v/s C graph then slope = \(RT/M = \frac{0.083 \times 300}{M} = 6 \times 10^{-4}\) or M = 41500 g/mol"),
  note=r"The graph's vertical axis is printed as \(\pi/C\) (atm / g L<sup>−1</sup>) with slope 6 × 10<sup>−4</sup>, while the working treats it as a plot of \(\pi\) against C (slope = RT/M); the key follows the working.")

q(53, "Chemical Kinetics",
  p(r"For the first order reaction A \(\rightarrow\) B, the half life is 30 min. The time taken for 75% completion of the reaction is ______ min. (Nearest integer)",
    "Given : log 2 = 0.3010",
    "log 3 = 0.4771",
    "log 5 = 0.6989"),
  [], {"value": 60, "tolerance": 0}, p(r"\(t_{75\%} = 2t_{1/2}\) [For 1<sup>st</sup> order reaction]", r"\(t_{75\%} = 2 \times 30 = 60\) min."))

at(11)

q(54, "Electrochemistry",
  p("Consider the cell",
    r"Pt(s) | \(\mathrm{H_2}\)(g) (1 atm) | \(\mathrm{H^+}\) (aq, [\(\mathrm{H^+}\)] = 1) || \(\mathrm{Fe^{3+}}\)(aq), \(\mathrm{Fe^{2+}}\)(aq) | Pt(s)",
    r"Given : \(E^{\circ}_{\mathrm{Fe^{3+}/Fe^{2+}}}\) = 0.771 V and \(E^{\circ}_{\mathrm{H^+/\frac{1}{2}H_2}}\) = 0 V, T = 298 K",
    r"If the potential of the cell is 0.712 V, the ratio of concentration of \(\mathrm{Fe^{2+}}\) to \(\mathrm{Fe^{3+}}\) is _________ (Nearest integer)"),
  [], {"value": 10, "tolerance": 0}, p(r"Anode: \(\mathrm{\frac{1}{2}H_2(g) \longrightarrow H^+(aq) + e^-}\)", r"Cathode: \(\mathrm{Fe^{3+} + e^- \longrightarrow Fe^{2+}}\)", r"Overall: \(\mathrm{\frac{1}{2}H_2 + Fe^{3+} \xrightarrow{n=1} H^+ + Fe^{2+}}\)", r"\(E_{cell} = E^0_{cell} - \frac{0.059}{1}\log\left(\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]} \times \frac{[\mathrm{H^+}]}{[P_{\mathrm{H_2}}]^{1/2}}\right)\)", r"\(0.712 = 0.771 - 0.059\log\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]}\)", r"\(\log\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]} = 1\), so \(\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]} = 10\)"))

q(55, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In sulphur estimation, 0.471 g of an organic compound gave 1.4439 g of barium sulphate. The percentage of sulphur in the compound is ________(Nearest integer)",
    "(Given : Atomic mass Ba : 137 u, S : 32 u, O : 16 u)"),
  [], {"value": 42, "tolerance": 0}, p(r"% sulphur = \(\frac{32}{233} \times \frac{\text{Weight of } \mathrm{BaSO_4} \text{ formed}}{\text{Weight of organic compound}} \times 100\)", r"\(= \frac{32}{233} \times \frac{1.4439}{0.471} \times 100 = 42.10\)"))

q(56, "The d- and f-Block Elements",
  p("How many of the following metal ions have similar value of spin only magnetic moment in gaseous state?",
    "(Given : Atomic number : V, 23 ; Cr, 24 ; Fe, 26 ; Ni, 28)",
    r"\(\mathrm{V^{3+}}\), \(\mathrm{Cr^{3+}}\), \(\mathrm{Fe^{2+}}\), \(\mathrm{Ni^{3+}}\)"),
  [], {"value": 2, "tolerance": 0}, p(img(56, 12, (170, 145, 985, 420), "table of ions with unpaired electrons: Ni2+ 3d8 two, Fe2+ 3d6 four, Cu2+ 3d9 one, Cr3+ 3d3 three, V3+ 3d2 two")),
  note=r"The source's working lists \(\mathrm{Ni^{2+}}\) (and other ions) rather than \(\mathrm{Ni^{3+}}\); either way exactly two ions match, so the key 2 holds.")

at(12)

q(57, "Some Basic Concepts of Chemistry",
  p(r"The density of a monobasic strong acid (Molar mass 24.2 g/mol) is 1.21 Kg/L. The volume of its solution required for the complete neutralization of 25 mL of 0.24 M NaOH is ________\(\times 10^{-2}\) mL (Nearest integer)"),
  [], {"value": 12, "tolerance": 0}, p(r"Molarity of acid = \(\frac{1.2 \times 10^3}{24.2} = \frac{1000}{20} = 50\) M", r"Neutralization reaction: \(\mathrm{HA + NaOH \longrightarrow NaA + H_2O}\)", r"\(M_1V_1 = M_2V_2\); \([50] \times V = [0.24 \times 25]\)", "V = 00.12 ml"))

q(58, "Chemical Bonding and Molecular Structure",
  p("The total number of lone pairs of electrons on oxygen atoms of ozone is ............"),
  [], {"value": 6, "tolerance": 0}, p(img(58, 12, (170, 865, 560, 925), "resonance structures of ozone showing two lone pairs on the terminal O with a single bond, one lone pair on the terminal O with a double bond, and one lone pair on the central O")))

q(59, "Thermodynamics",
  p(r"An athlete is given 100 g of glucose (\(\mathrm{C_6H_{12}O_6}\)) for energy. This is equivalent to 1800 KJ of energy. The 50% of this energy gained is utilized by the athlete for sports activities at the event . In order to avoid storage of energy, the weight of extra water he would need to perspire is _______g (Nearest integer)",
    "Assume that there is no other way of consuming stored energy.",
    r"Given : The enthalpy of evaporation of water is 45 KJ mol<sup>−1</sup>",
    r"Molar mass of C, H &amp; O are 12, 1 and 16 g mol<sup>−1</sup>"),
  [], {"value": 360, "tolerance": 0}, p(r"\(900 = n_{\mathrm{H_2O}} \times 45\) or \(n_{\mathrm{H_2O}} = 20\) mol or 360 g"))

at(13)

q(60, "Coordination Compounds",
  p("The number of paramagnetic species from the following is__________",
    r"\(\mathrm{[Ni(CN)_4]^{2-}}\), \(\mathrm{[Ni(CO)_4]}\), \(\mathrm{[NiCl_4]^{2-}}\)",
    r"\(\mathrm{[Fe(CN)_6]^{4-}}\), \(\mathrm{[Cu(NH_3)_4]^{2+}}\)",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\) and \(\mathrm{[Fe(H_2O)_6]^{2+}}\)"),
  [], {"value": 4, "tolerance": 0}, p(img(60, 13, (170, 340, 870, 590), "table of species with electronic configuration, hybridisation and magnetic character (diamagnetic or paramagnetic)")),
  note="The working's table lists some species that differ from the question (e.g. [Cu(CN)4] complexes); the question's own list gives 4 paramagnetic species, matching the key.")

paper.save()
