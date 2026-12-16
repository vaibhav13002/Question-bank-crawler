"""NEET (UG) 2016 Phase 1 (AIPMT, 1 May 2016), code C, Chemistry (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cc-che")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column I", h2="Column II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def M(s):
    return r"\(\mathrm{" + s + "}\\)"


at(56)

q(136, "Thermodynamics",
  p(r"Which one of the following characteristics is associated with adsorption ?"),
  opts(r"\(\Delta G\) and \(\Delta S\) are negative but \(\Delta H\) is positive",
       r"\(\Delta G\) is negative but \(\Delta H\) and \(\Delta S\) are positive",
       r"\(\Delta G\), \(\Delta H\) and \(\Delta S\) all are negative",
       r"\(\Delta G\) and \(\Delta H\) are negative but \(\Delta S\) is positive"),
  ["C"],
  p(r"According to Gibbs Helmholtz equation, \(\Delta G = \Delta H - T\Delta S\)",
    r"Adsorption is a spontaneous process (where \(\Delta S < 0\), \(\Delta G < 0\) and \(\Delta H < 0\))"),
  note="Syllabus: Surface Chemistry (not in the NEET 2026 syllabus)")

q(137, "Electrochemistry",
  p(r"The pressure of \(\mathrm{H_2}\) required to make the potential of \(\mathrm{H_2}\)-electrode zero in pure water at 298 K is :"),
  opts(r"\(10^{-4}\) atm", r"\(10^{-14}\) atm", r"\(10^{-12}\) atm", r"\(10^{-10}\) atm"),
  ["B"],
  p(r"\(\mathrm{2H^+_{(aq.)} + 2e^- \longrightarrow H_2}\) (reduction reaction)",
    r"\(E = E^\circ - \dfrac{0.059}{2}\log\dfrac{P_{\mathrm{H_2}}}{[\mathrm{H^+_{(aq.)}}]^2}\)",
    r"\(0 = 0 - \dfrac{0.059}{2}\log\dfrac{P_{\mathrm{H_2}}}{[10^{-7}]^2}\)",
    r"(In order to make \(\log 1 = 0\))",
    r"\(P_{\mathrm{H_2}} = (10^{-7})^2 = 10^{-14}\) atm"))

at(57)

q(138, "Chemical Kinetics",
  p("The addition of a catalyst during a chemical reaction alters which of the following quantities ?"),
  opts("Activation energy", "Entropy", "Internal energy", "Enthalpy"),
  ["A"],
  p(r"Catalyst can affect only activation energy of the chemical reaction and cannot alter any thermodynamic parameters :",
    r"(ie. \(\Delta H\), \(\Delta G\), \(\Delta S\))"))

q(139, "Organic Chemistry: Some Basic Principles and Techniques",
  p("For the following reaction :",
    img(139, 57, (205, 520, 700, 690), "three reactions: (a) 1-bromopropane with KOH gives propene, KBr and water; (b) 2-bromopropane with KOH gives propan-2-ol and KBr; (c) cyclohexene with Br2 gives 1,2-dibromocyclohexane"),
    "Which of the following statements is correct ?"),
  opts("(a) is substitution, (b) and (c) are addition reactions.",
       "(a) and (b) are elimination reactions and (c) is addition reaction.",
       "(a) is elimination, (b) is substitution and (c) is addition reaction.",
       "(a) is elimination, (b) and (c) are substitution reaction."),
  ["C"],
  p(img(139, 58, (205, 111, 1080, 410), "reaction (a) is an elimination reaction, (b) a substitution reaction and (c) an addition reaction, each with its definition")))

at(58)

q(140, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product formed by the reaction of an aldehyde with a primary amine is :"),
  opts("Aromatic acid", "Schiff base", "Ketone", "Carboxylic acid"),
  ["B"],
  p(img(140, 58, (210, 985, 600, 1050), "an aldehyde or ketone C=O reacts with a primary amine H2N-R to give the Schiff base C=N-R")))

at(59)

q(141, "Amines",
  p("The correct statement regarding the basicity of arylamines is :"),
  opts("Arylamines are generally more basic than alkylamines, because the nitrogen atom in arylamines is sp-hybridized.",
       r"Arylamines are generally less basic than alkylamines because the nitrogen lone pair electrons are delocalized by interaction with the aromatic ring \(\pi\) electrons system.",
       r"Arylamines are generally more basic than alkylamines because the nitrogen lone pair electrons are not delocalized by interaction with the aromatic ring \(\pi\) electron system.",
       "Arylamines are generally more basic than alkylamines because of aryl group"),
  ["B"],
  p(img(141, 59, (205, 585, 1030, 792), "in an arylamine the lone pair on the nitrogen is delocalised into the benzene ring, whereas in an alkylamine the lone pair is not delocalised"),
    ))

q(142, "Some Basic Concepts of Chemistry",
  p("Equal moles of hydrogen and oxygen gases are placed in a container with a pin-hole through which both can escape. What fraction of the oxygen escapes in the time required for one-half of the hydrogen to escape ?"),
  opts("1/2", "1/8", "1/4", "3/8"),
  ["B"],
  p("Equal moles are given so partial pressure is equal (let = x)",
    r"\(\dfrac{r_{\mathrm{O_2}}}{r_{\mathrm{H_2}}} = \sqrt{\dfrac{M_{\mathrm{H_2}}}{M_{\mathrm{O_2}}}}\)",
    r"\(\dfrac{n_{\mathrm{O_2}}/t}{\dfrac{x}{2}/t} = \sqrt{\dfrac{2}{32}} = \dfrac{1}{4}\)",
    r"\(\Rightarrow \dfrac{n_{\mathrm{O_2}}}{x} = \dfrac{1}{8}\)",
    r"fraction of oxygen escaped = \(\dfrac{1}{8}\)."),
  note="Syllabus: Gaseous State (not in the NEET 2026 syllabus)")

at(60)

q(143, "Hydrocarbons",
  p("The correct statement regarding the comparison of staggered and eclipsed conformations of ethane, is:"),
  opts("The staggered conformation of ethane is more stable than eclipsed conformation, because staggered conformation has no torsional strain.",
       "The staggered conformation of ethane is less stable than eclipsed conformation, because staggered conformation has torsional strain.",
       "The eclipsed conformation of ethane is more stable than staggered conformation, because eclipsed conformation has no torsional strain.",
       "The eclipsed conformation of ethane is more stable than staggered conformation even though the eclipsed conformation has torsional strain."),
  ["A"],
  p(img(143, 61, (210, 112, 500, 300), "staggered and eclipsed Newman projections of ethane"),
    "due to bond pair - bond pair repulsion (Torsional strain) Eclipsed conformation is less stable than staggered conformation."))

at(61)

q(144, "Classification of Elements and Periodicity in Properties",
  p("In which of the following options the order of arrangement does not agree with the variation of property indicated against it ?"),
  opts("Li &lt; Na &lt; K &lt; Rb (increasing metallic radius)",
       r"\(\mathrm{Al^{3+} &lt; Mg^{2+} &lt; Na^+ &lt; F^-}\) (increasing ionic size)",
       "B &lt; C &lt; N &lt; O (increasing first ionization enthalpy)",
       "I &lt; Br &lt; Cl &lt; F (increasing electron gain enthalpy)"),
  ["C", "D"],
  p("Incorrect option are 3 &amp; 4",
    r"Correct order of increasing \(\mathrm{I^{st}}\) I.E \(\rightarrow\) B &lt; C &lt; O &lt; N",
    "correct order of increasing electron gain Enthalpy \\(\\rightarrow\\) I &lt; Br &lt; F &lt; Cl (in magnitude)",
    r"Values (in KJ/mol) \(\rightarrow\) 296, 325, 333, 349."),
  note="Answer: the printed answer and Resonance's answer key both accept (3) and (4), so both are listed.")

at(62)

q(145, "Chemical Kinetics",
  p(r"The rate of a first-order reaction is \(0.04\ \mathrm{mol\ \ell^{-1}\ s^{-1}}\) at 10 seconds and \(0.03\ \mathrm{mol\ \ell^{-1}\ s^{-1}}\) at 20 seconds after initiation of the reaction. The half-life period of the reaction is :"),
  opts("54.1 s", "24.1 s", "34.1 s", "44.1 s"),
  ["B"],
  p(r"\(\dfrac{r_2}{r_1} = \dfrac{C_2}{C_1}\) ( for first order reaction)",
    r"\(k = \dfrac{1}{t_2 - t_1}\ell n\dfrac{C_2}{C_1} = \dfrac{1}{t_2 - t_1}\ell n\dfrac{r_2}{r_1}\)",
    r"\(k = \dfrac{1}{20 - 10}\ell n\dfrac{0.04}{0.03} = \dfrac{1}{10}\ell n\dfrac{4}{3}\)",
    r"\(t_{1/2} = \dfrac{\ell n 2}{k} = \dfrac{\ell n 2}{\ell n 4/3} \times 10\)",
    r"\(= \dfrac{2.3 \times 0.3}{2.3(0.6 - 0.477)} \times 10\)",
    "= 24.4 sec."))

q(146, "The p-Block Elements",
  p(r"When copper is heated with conc. \(\mathrm{HNO_3}\) it produces :"),
  opts(r"\(\mathrm{Cu(NO_3)_2}\) and \(\mathrm{N_2O}\)", r"\(\mathrm{Cu(NO_3)_2}\) and \(\mathrm{NO_2}\)",
       r"\(\mathrm{Cu(NO_3)_2}\) and NO", r"\(\mathrm{Cu(NO_3)_2}\), NO and \(\mathrm{NO_2}\)"),
  ["B"],
  p(r"\(\mathrm{Cu + 4HNO_3\,(conc) \longrightarrow Cu(NO_3)_2 + 2NO_2 + 2H_2O}\) (brown gas)",
    r"\(\mathrm{Cu + conc\ HNO_3 \longrightarrow NO_2}\)",
    r"\(\mathrm{Cu + dil\ HNO_3 \longrightarrow NO}\)"))

q(147, "Biomolecules",
  p("In a protein molecule various amino acids are linked together by :"),
  opts("dative bond", r"\(\alpha\)-glycosidic bond", r"\(\beta\)-glycosidic bond", "peptide bond"),
  ["D"],
  p(img(147, 63, (210, 112, 670, 440), "two amino acids joining with loss of water to form a dipeptide, the linkage C(=O)-NH being the peptide bond")))

at(63)

q(148, "Solutions",
  p("Fog is a colloidal solution of :"),
  opts("Gas in gas", "Liquid in gas", "Gas in liquid", "Solid in gas"),
  ["B"],
  p("Fog : Dispersed phase is liquid", "Dispersion medium is gas"),
  note="Syllabus: Surface Chemistry (not in the NEET 2026 syllabus)")

q(149, "The d- and f-Block Elements",
  p("Match items of Column I with the items of Column II and assign the correct code :",
    table([("(a) Cyanide process", "(i) Ultrapure Ge"), ("(b) Froth floatation process", "(ii) Dressing of ZnS"),
           ("(c) Electrolytic reduction", "(iii) Extraction of Al"), ("(d) Zone refining", "(iv) Extraction of Au"),
           ("", "(v) Purification of Ni")])),
  opts("(a)-(iii), (b)-(iv), (c)-(v), (d)-(i)", "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)",
       "(a)-(ii), (b)-(iii), (c)-(i), (d)-(v)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"),
  ["B"],
  p(r"Cyanide process \(\longrightarrow\) Leaching process of Au",
    r"\(\mathrm{Au + 2NaCN \xrightarrow{O_2,\ aq.} Au(CN)_2^- + Na^+}\)",
    r"Froth floatation process \(\longrightarrow\) Dressing of ZnS (It is applicable for concentration of sulphide ore)",
    r"Electrolytic reduction \(\longrightarrow\) Extraction of Al",
    r"Zone refining \(\longrightarrow\) Purification of Si, Ge"),
  note="Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)")

at(64)

q(150, "Biomolecules",
  p("Which one given below is a non-reducing sugar ?"),
  opts("Sucrose", "Maltose", "Lactose", "Glucose"),
  ["A"],
  p("Sucrose is Non Reducing sugar. (both the anomeric carbon are bonded to each other thus such sugars are non reducing)"))

q(151, "Biomolecules",
  p("The correct statement regarding RNA and DNA, respectively is :"),
  opts("The sugar component in RNA is 2'-deoxyribose and the sugar component in DNA is arabinose.",
       "The sugar component in RNA is arabinose and the sugar component in DNA is 2'-deoxyribose.",
       "The sugar component in RNA is ribose and the sugar component in DNA is 2'-deoxyribose.",
       "The sugar component in RNA is arabinose and the sugar component in DNA is ribose."),
  ["C"],
  p("DNA : De-oxy Ribose sugar", "RNA : Ribose Sugar"))

at(65)

q(152, "Thermodynamics",
  p("The correct thermodynamic conditions for the spontaneous reaction at all temperatures is :"),
  opts(r"\(\Delta H < 0\) and \(\Delta S < 0\)", r"\(\Delta H < 0\) and \(\Delta S = 0\)",
       r"\(\Delta H > 0\) and \(\Delta S < 0\)", r"\(\Delta H < 0\) and \(\Delta S > 0\)"),
  ["D"],
  p(r"\(\Delta G = \Delta H - T\Delta S\)",
    r"For spontaneous process (\(\Delta G\) = -Ve) at all temperature, \(\Delta H < 0\) &amp; \(\Delta S > 0\)."))

q(153, "The p-Block Elements",
  p("Which is the correct statement for the given acids?"),
  opts("Phosphinic acid is a diprotic acid while phosphonic acid is a monoprotic acid.",
       "Phosphinic acid is a monoprotic acid while phosphonic acid is a diprotic acid.",
       "Both are diprotic acids.",
       "Both are triprotic acids."),
  ["B"],
  p(r"Phosphoric acid (Phosphonic acid) \(\mathrm{H_3PO_3}\) (dibasic)",
    img(153, 66, (405, 108, 545, 228), "structure of phosphonic acid HP(=O)(OH)2"),
    r"Hypophosphorous acid (Phosphinic acid) \(\mathrm{H_3PO_2}\) (monobasic)",
    img(153, 66, (405, 255, 545, 375), "structure of phosphinic acid H2P(=O)OH")))

at(66)

q(154, "Equilibrium",
  p(r"MY and \(\mathrm{NY_3}\), two nearly insoluble salts, have the same \(K_{sp}\) values of \(6.2 \times 10^{-13}\) at room temperature, which statements would be true in regard to MY and \(\mathrm{NY_3}\)?"),
  opts("The addition of the salt of KY to solution of MY and NY<sub>3</sub> will have no effect on their solubilities.",
       "The molar solubilities of MY and NY<sub>3</sub> in water are identical.",
       "The molar solubility of MY in water is less than that of NY<sub>3</sub>.",
       "The salts MY and NY<sub>3</sub> are more soluble in 0.5 M KY than in pure water."),
  ["C"],
  p(r"MY \(K_{sp} = S_1^2 = 6.2 \times 10^{-13} = 62 \times 10^{-14}\)",
    r"\(S_1 = 7.9 \times 10^{-7}\) mole/lt = Solubility in pure water",
    r"\(\mathrm{MY_3}\) \(K_{sp} = 27\,S_2^4 = 6.2 \times 10^{-13} = 62 \times 10^{-14}\)",
    r"\(S_2 \simeq 10^{-3.5}\) mole/lt = Solubility in pure water",
    r"Solubility of \(\mathrm{NY_3}\) &gt; solubility of MY so 3<sup>rd</sup> statement is true",
    "Addition of KY will decrease the solubility due to common ion effect."))

q(155, "Biomolecules",
  p("Which of the following is an analgesic?"),
  opts("Chloromycetin", "Novalgin", "Penicillin", "Streptomycin"),
  ["B"],
  p("Novalgin is an analgesic it is a fact."),
  note="Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)")

at(67)

q(156, "Chemical Bonding and Molecular Structure",
  p(r"The pair of electron in the given carbanion, \(\mathrm{CH_3C \equiv C^{\ominus}}\), is present in which of the following orbitals?"),
  opts("sp", "2p", r"\(\mathrm{sp^3}\)", r"\(\mathrm{sp^2}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3{-}C{\equiv}C^{\ominus}}\) : sp hybridisation",
    r"Steric Number (\(1\sigma + 1\) -ve charge) \(\longrightarrow\) sp"))

q(157, "The p-Block Elements",
  p("Among the following, the <b>correct</b> order of acidity is :"),
  opts(r"\(\mathrm{HClO_4 &lt; HClO_2 &lt; HClO &lt; HClO_3}\)", r"\(\mathrm{HClO_3 &lt; HClO_4 &lt; HClO_2 &lt; HClO}\)",
       r"\(\mathrm{HClO &lt; HClO_2 &lt; HClO_3 &lt; HClO_4}\)", r"\(\mathrm{HClO_2 &lt; HClO &lt; HClO_3 &lt; HClO_4}\)"),
  ["C"],
  p("As oxidation number of central atom increases, acidic nature increases.",
    r"\(\mathrm{HClO &lt; HClO_2 &lt; HClO_3 &lt; HClO_4}\)"))

at(68)

q(158, "The p-Block Elements",
  p(r"Which one of the following statements is <b>correct</b> when \(\mathrm{SO_2}\) is passed through acidified \(\mathrm{K_2Cr_2O_7}\) solution?"),
  opts(r"Green \(\mathrm{Cr_2(SO_4)_3}\) is formed.", "The solution turns blue.", "The solution is decolourized.", r"\(\mathrm{SO_2}\) is reduced."),
  ["A"],
  p(r"\(\mathrm{K_2Cr_2O_7 \longrightarrow Cr_2(SO_4)_3}\) green solution obtain where as \(\mathrm{SO_2}\) oxidise into sulphate \(\mathrm{SO_4^{2-}}\)",
    r"\(\mathrm{(K_2Cr_2O_7 + SO_2 + H_2SO_4 \longrightarrow Cr_2(SO_4)_3 + H_2O + K_2SO_4)}\)"))

q(159, "Chemical Bonding and Molecular Structure",
  p("Predict the <b>correct</b> order among the following :"),
  opts("lone pair - bond pair > bond pair - bond pair > lone pair - lone pair",
       "lone pair - lone pair > lone pair - bond pair > bond pair - bond pair",
       "lone pair - lone pair > bond pair - bond pair > lone pair - bond pair",
       "bond pair - bond pair > lone pair - bond pair > lone pair - lone pair"),
  ["B"],
  p("The order of repulsion force according to VSEPR theory :",
    "lone pair - lone pair &gt; lone pair - bond pair &gt; bond pair - bond pair"))

q(160, "Structure of Atom",
  p("Two electrons occupying the same orbital are distinguished by :"),
  opts("Spin quantum number", "Principal quantum number", "Magnetic quantum number", "Azimuthal quantum number"),
  ["A"],
  p(r"Same orbital can have two different values of spin of \(e^-\) of +1/2 and -1/2 (spin quantum number)"))

at(69)

q(161, "The p-Block Elements",
  p(r"The product obtained as a result of a reaction of nitrogen with \(\mathrm{CaC_2}\) is :"),
  opts(r"\(\mathrm{Ca_2CN}\)", r"\(\mathrm{Ca(CN)_2}\)", "CaCN", r"\(\mathrm{CaCN_3}\)"),
  ["A"],
  p(r"Reaction of \(\mathrm{CaC_2}\) and nitrogen at 1100&deg;C form nitrolim (calcium cyanamide and carbon mixture).",
    r"\(\mathrm{CaC_2 + N_2 \longrightarrow CaCN_2 + C}\)",
    "(No answer in matching)"),
  status="BONUS",
  note="Resonance's key gives Bonus for this question: the real product is calcium cyanamide, CaCN2, which is not among the four options, so no option is correct. The answer stored (A) is only a placeholder; the question should be dropped or marked as bonus.")

q(162, "Hydrocarbons",
  p("Natural rubber has :"),
  opts("Random cis - and trans-configuration", "All cis-configuration", "All trans-configuration", "Alternate cis- and trans-configuration"),
  ["B"],
  p("It is fact"),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(163, "The p-Block Elements",
  p("Which one of the following orders is correct for the bond dissociation enthalpy of halogen molecules?"),
  opts(r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\)", r"\(\mathrm{I_2 > Br_2 > Cl_2 > F_2}\)",
       r"\(\mathrm{Cl_2 > Br_2 > F_2 > I_2}\)", r"\(\mathrm{Br_2 > I_2 > F_2 > Cl_2}\)"),
  ["C"],
  p("Bond dissociation enthalpy",
    r"\(\mathrm{Cl_2 > Br_2 > F_2 > I_2}\)",
    "242.6 &nbsp; 192.8 &nbsp; 158.8 &nbsp; 151.1 (kJ/mole)"))

at(70)

q(164, "Alcohols, Phenols and Ethers",
  p("The reaction :",
    img(164, 70, (205, 130, 780, 200), "cyclopentanol reacts with NaH to give sodium cyclopentoxide, which reacts with methyl iodide to give cyclopentyl methyl ether"),
    "can be classified as :"),
  opts("Williamson alcohol synthesis reaction", "Williamson ether synthesis reaction", "Alcohol formation reaction", "Dehydration reaction"),
  ["B"],
  p(img(164, 70, (205, 565, 700, 790), "cyclopentanol and NaH give the alkoxide in an acid-base reaction, which reacts with CH3-I by SN2 to give cyclopentyl methyl ether"),
    "This williamson ether synthesis"))

q(165, "Solutions",
  p(r"Lithium has bcc structure. Its density is \(530\ \mathrm{kg\ m^{-3}}\) and its atomic mass is \(6.94\ \mathrm{g\ mol^{-1}}\). Calculate the edge length of a unit cell of Lithium metal. (\(N_A = 6.02 \times 10^{23}\ \mathrm{mol^{-1}}\))"),
  opts("264 pm", "154 pm", "352 pm", "527 pm"),
  ["C"],
  p(r"\(d = \dfrac{ZA}{N_A \cdot a^3}\) for BCC \(Z = 2\)",
    r"\(530\ \mathrm{kg/m^3} = \dfrac{2 \times 6.94 \times 10^{-3}}{6.02 \times 10^{23} \times a^3}\)",
    r"\(a^3 = 43.50 \times 10^{-30}\)",
    r"\(a = 3.52 \times 10^{-10}\) m = 352 pm."),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

at(71)

q(166, "Solutions",
  p(r"The ionic radii of \(\mathrm{A^+}\) and \(\mathrm{B^-}\) ions are \(0.98 \times 10^{-10}\) m and \(1.81 \times 10^{-10}\) m. The coordination number of each ion in AB is"),
  opts("2", "6", "4", "8"),
  ["B"],
  p(r"\(\dfrac{r_{A^+}}{r_{B^-}} = \dfrac{0.98 \times 10^{-10}}{1.81 \times 10^{-10}} = 0.54\)",
    r"Octahedral range \(0.414 \le \dfrac{r^+}{r^-} < 0.732\)",
    "Co-ordination no. of each ion is 6 like NaCl structure."),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(167, "Solutions",
  p(r"At \(100^\circ\) C the vapour pressure of a solution of 6.5 g of a solute in 100 g water is 732 mm. If \(K_b = 0.52\), the boiling point of this solution will be :"),
  opts(r"\(103^\circ\) C", r"\(101^\circ\) C", r"\(100^\circ\) C", r"\(102^\circ\) C"),
  ["B"],
  p(r"At B.P. \(P_0 = 760\) torr",
    r"\(\dfrac{P^0 - P_s}{P_s} = \dfrac{W_A/M_A}{W_B/M_B}\)",
    r"\(\dfrac{760 - 732}{732} = \dfrac{6.5/M}{100/18}\)",
    "On solving M = 32.",
    "for elevation of B.P.",
    r"\(\Delta T_B = i\,K_b m = 1 \times 0.52 \times \dfrac{(6.5/32)}{100} \times 1000 = 1\)",
    r"So B.P. = \(100 + \Delta T_B = 101^\circ\)C"))

q(168, "The d- and f-Block Elements",
  p("The electronic configurations of Eu (Atomic No. 63) Gd (Atomic No. 64) and Tb (Atomic No. 65) are :"),
  opts(r"\(\mathrm{[Xe]4f^7 6s^2}\), \(\mathrm{[Xe]4f^7 5d^1 6s^2}\) and \(\mathrm{[Xe]4f^9 6s^2}\)",
       r"\(\mathrm{[Xe]4f^7 6s^2}\), \(\mathrm{[Xe]4f^8 6s^2}\) and \(\mathrm{[Xe]4f^8 5d^1 6s^2}\)",
       r"\(\mathrm{[Xe]4f^6 5d^1 6s^2}\), \(\mathrm{[Xe]4f^7 5d^1 6s^2}\) and \(\mathrm{[Xe]4f^9 5d^1 6s^2}\)",
       r"\(\mathrm{[Xe]4f^6 5d^1 6s^2}\), \(\mathrm{[Xe]4f^7 5d^1 6s^2}\) and \(\mathrm{[Xe]4f^8 5d^1 6s^2}\)"),
  ["A"],
  p(r"\(\mathrm{_{63}Eu \rightarrow [Xe]\,4f^7\,6s^2}\)",
    r"\(\mathrm{_{64}Gd \rightarrow [Xe]\,4f^7\,5d^1 6s^2}\)",
    r"\(\mathrm{_{65}Tb \rightarrow [Xe]\,4f^9\,5d^0 6s^2}\)"))

at(72)

q(169, "The p-Block Elements",
  p("Which of the following statements about hydrogen is <b>incorrect</b> ?"),
  opts("Dihydrogen does not act as a reducing agent.",
       "Hydrogen has three isotopes of which tritium is the most common.",
       "Hydrogen never acts as cation in ionic salts.",
       r"Hydronium ion, \(\mathrm{H_3O^+}\) exists freely in solution."),
  ["A", "B"],
  p("1 and 2 option are incorrect",
    r"Correct - Dihydrogen act as reducing agent for eg \(\mathrm{3H_2 + N_2 \longrightarrow 2NH_3}\)",
    r"Correct - Hydrogen has three isotopes of which protium (\(\mathrm{_1H^1}\)) is the most common."),
  note="Answer: the printed answer is (1) and (2) and Resonance's answer key gives '1 or 2', so both are listed. Syllabus: Hydrogen (not in the NEET 2026 syllabus)")

q(170, "Hydrocarbons",
  p("In the reaction",
    img(170, 72, (205, 800, 640, 840), "ethyne treated with NaNH2 in liquid NH3 then CH3CH2Br gives X, and X treated again with NaNH2 in liquid NH3 then CH3CH2Br gives Y"),
    "X and Y are :"),
  opts("X = 1-Butyne ; y = 2-Hexyne", "X = 1-Butyne ; y = 3-Hexyne", "X = 2-Butyne ; y = 3-Hexyne", "X = 2-Butyne ; y = 2-Hexyne"),
  ["B"],
  p(img(170, 73, (205, 105, 730, 380), "ethyne with NaNH2/NH3 gives the acetylide, which with CH3CH2Br by SN2 gives 1-butyne; a second NaNH2 and CH3CH2Br give hex-3-yne")))

at(73)

q(171, "Equilibrium",
  p("Consider the following liquid-vapour equilibrium.",
    r"Liquid \(\rightleftharpoons\) Vapour",
    "Which of the following relations is correct ?"),
  opts(r"\(\dfrac{d\ln P}{dT} = \dfrac{\Delta H_v}{RT^2}\)", r"\(\dfrac{d\ln G}{dT^2} = \dfrac{\Delta H_v}{RT^2}\)",
       r"\(\dfrac{d\ln P}{dT} = \dfrac{-\Delta H_v}{RT}\)", r"\(\dfrac{d\ln P}{dT^2} = \dfrac{-\Delta H_v}{T^2}\)"),
  ["A"],
  p(r"The variation of vapour pressure and temperature is \(\ell_n P = -\dfrac{\Delta H^o}{RT} + \text{constant}\)",
    r"on differentiate \(\dfrac{d(\ell nP)}{dT} = +\dfrac{\Delta H^o}{RT^2} + 0\)",
    r"\(\dfrac{d(\ell nP)}{dT} = \dfrac{\Delta H^o}{RT^2}\)"))

q(172, "Solutions",
  p("Which of the following statements about the composition of the vapour over an ideal 1 : 1 molar mixture of benzene and toluene is correct ? Assume that the temperature is constant at 25&deg;C. (Given, Vapour Pressure Data at 25&deg;C, Benzene = 12.8kPa, toluene = 3.85kPa)"),
  opts("Not enough information is given to make a prediction.", "The vapour will contain a higher percentage of benzene.",
       "The vapour will contain a higher percentage of toluene.", "The vapour will contain equal amounts of benzene and toluene."),
  ["B"],
  p("Due to high partial vapour pressure of Benzene as compare to that of toluene so the mole fraction of Benzene will be higher than that of toluene. As a result the vapour will contain a higher percentage of Benzene."))

at(74)

q(173, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following biphenyls is optically active"),
  [{"label": "A", "body": img(173, 74, (210, 575, 410, 695), "biphenyl with two methyl groups on one ring at both ortho positions and an unsubstituted second ring")},
   {"label": "B", "body": img(173, 74, (615, 575, 845, 695), "biphenyl with a nitro group ortho on one ring and an iodine para on the other ring")},
   {"label": "C", "body": img(173, 74, (210, 695, 415, 810), "biphenyl with bromine and iodine at the two ortho positions of each ring")},
   {"label": "D", "body": img(173, 74, (615, 695, 815, 810), "biphenyl with one iodine ortho on each ring")}],
  ["C"],
  p("O-substituted biphenyls are optically active as both the rings are not in one plane hence their mirror images are non-super imposable."))

q(174, "Alcohols, Phenols and Ethers",
  p("Which of the following reagents would distinguish cis-cyclopenta-1,2- diol from the trans-isomer ?"),
  opts("Aluminium isopropoxide", "Acetone", "Ozone", r"\(\mathrm{MnO_2}\)"),
  ["B"],
  p(img(174, 74, (205, 1165, 650, 1250), "cis-cyclopentane-1,2-diol reacts with acetone to give the cyclic acetal (isopropylidene ketal)")))

at(75)

q(175, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct statement regarding a carbonyl compound with a hydrogen atom on its alpha-carbon, is :"),
  opts("a carbonyl compound with a hydrogen atom on its alpha-carbon rapidly equilibrates with its corresponding enol and this processes is known as keto-enol tautomerism .",
       "a carbonyl compound with a hydrogen atom on its alpha-carbon never equilibrates with its corresponding enol.",
       "a carbonyl compound with a hydrogen atom on its alpha-carbon rapidly equilibrates with its corresponding enol and this process is known as aldehyde-ketone equilibration.",
       "a carbonyl compound with a hydrogen atom on its alpha-carbon rapidly equilibrates with its corresponding enol and this process is known a carbonylation."),
  ["A"],
  p(r"It is known that basic need for the existance of Keto-enol tautomers is the presence of at least one hydrogen atom at adjacent \(\mathrm{sp^3}\) carbon of carbonyl carbon."))

q(176, "Chemical Bonding and Molecular Structure",
  p(r"Consider the molecules \(\mathrm{CH_4}\), \(\mathrm{NH_3}\) and \(\mathrm{H_2O}\). Which of the given statement is <b>false</b> ?"),
  opts(r"The H-C-H bond angle is in \(\mathrm{CH_4}\) is larger than the H-N-H bond angle is in \(\mathrm{NH_3}\)",
       r"The H-C-H bond angle is in \(\mathrm{CH_4}\) the H-N-H bond angle in \(\mathrm{NH_3}\) and the H-O-H bond angle in \(\mathrm{H_2O}\) are all greater than \(90^\circ\).",
       r"Then H-O-H bond angle in \(\mathrm{H_2O}\) is larger than the H-C-H bond angle in \(\mathrm{CH_4}\)",
       r"The H-O-H bond angle in \(\mathrm{H_2O}\) is smaller than the H-N-H bond angle in \(\mathrm{NH_3}\)"),
  ["C"],
  p(img(176, 76, (210, 112, 760, 330), "CH4, NH3 and H2O are all sp3 hybridised with bond angles 109 degrees 28 minutes, 107 degrees and 104.5 degrees")))

at(76)

q(177, "Chemical Bonding and Molecular Structure",
  p("Match the compound given in column I with the hybridization and shape given in column II and mark the correct option.",
    table([("(a) " + M("XeF_6"), "(i) distorted octahedral"), ("(b) " + M("XeO_3"), "(ii) square planar"),
           ("(c) " + M("XeOF_4"), "(iii) pyramidal"), ("(d) " + M("XeF_4"), "(iv) square pyramidal")],
          "Column-I", "Column-II")),
  opts("(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)", "(a)-(i), (b)-(iii), (c)-(iv), (d)-(ii)",
       "(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)"),
  ["B"],
  p(img(177, 77, (210, 112, 780, 690), "XeF6 sp3d3 distorted octahedral, XeO3 sp3 pyramidal, XeOF4 sp3d2 square pyramidal, XeF4 sp3d2 square planar, each with its structure")),
  note="The printed solution labels the XeOF4 structure as XeF4 (a typo in the source).")

at(77)

q(178, "Hydrocarbons",
  p(r"Consider the nitration of benzene using mixed conc. \(\mathrm{H_2SO_4}\) and \(\mathrm{HNO_3}\). If a larger amount of \(\mathrm{KHSO_4}\) is added to the mixture the rate of nitration will be :"),
  opts("doubled", "faster", "slower", "unchanged"),
  ["C"],
  p(r"If large amount of \(\mathrm{KHSO_4}\) is added, Concentration of \(\mathrm{NO_2^+}\) will decrease and hence the rate of nitration will be slower."))

q(179, "Classification of Elements and Periodicity in Properties",
  p("Which of the following statement is false ?"),
  opts(r"\(\mathrm{Mg^{2+}}\) ions are important in the green parts of plants.", r"\(\mathrm{Mg^{2+}}\) ions from a complex with ATP.",
       r"\(\mathrm{Ca^{2+}}\) ions are important in blood clotting.", r"\(\mathrm{Ca^{2+}}\) ions are not important in maintaining the regular beating of the heart."),
  ["D"],
  p(r"\(\mathrm{Ca^{+2}}\) are important in blood clotting and are also important in maintaining the regular beating of the heart."),
  note="Syllabus: s-Block Elements, biological importance of Mg and Ca (not in the NEET 2026 syllabus)")

at(78)

q(180, "Coordination Compounds",
  p(r"Which of the following has longest C-O bond length ? (Free C-O bond length in CO is 1.128&Aring;)"),
  opts(r"\(\mathrm{[Mn(CO)_6]^+}\)", r"\(\mathrm{Ni(CO)_4}\)", r"\(\mathrm{[Co(CO)_4]^{\ominus}}\)", r"\(\mathrm{[Fe(CO)_4]^{2-}}\)"),
  ["D"],
  p(r"Due to back bonding between metal-carbon bond length of C-O increase (B.O of M-C \(\uparrow\) B.O of C-C \(\downarrow\) B.L. of C-O \(\uparrow\)) Higher is negative charge on metal, higher is back bonding (synergic effect) so bond length is higher so answer is \(\mathrm{[Fe(CO)_4]^{2-}}\)"))

paper.save()
