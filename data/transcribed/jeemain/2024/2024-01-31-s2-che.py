"""31 Jan 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(31, "Coordination Compounds",
  p("Select the option with correct property-"),
  opts(r"\(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[NiCl_4]^{2-}}\) both Paramagnetic",
       r"\(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[NiCl_4]^{2-}}\) both Diamagnetic",
       r"\(\mathrm{[NiCl_4]^{2-}}\) Diamagnetic, \(\mathrm{[Ni(CO)_4]}\) Paramagnetic",
       r"\(\mathrm{[Ni(CO)_4]}\) Diamagnetic, \(\mathrm{[NiCl_4]^{2-}}\) Paramagnetic"),
  ["D"],
  p(r"\(\mathrm{[Ni(CO)_4]}\) is diamagnetic due to d<sup>10</sup> configuration. \(\mathrm{Ni^{2+}}\) with no pairing will be paramagnetic due to presence of 2 unpaired electrons."))

q(32, "Structure of Atom",
  p("The four quantum numbers for the electron in the outer most orbital of potassium (atomic no. 19) are"),
  opts(r"\(n = 4,\ \ell = 0,\ m = 0,\ s = +\frac{1}{2}\)",
       r"\(n = 4,\ \ell = 2,\ m = -1,\ s = +\frac{1}{2}\)",
       r"\(n = 3,\ \ell = 0,\ m = 1,\ s = +\frac{1}{2}\)",
       r"\(n = 2,\ \ell = 0,\ m = 0,\ s = +\frac{1}{2}\)"),
  ["A"],
  p(r"\(\mathrm{K_{19}}\) : 1s<sup>2</sup>2s<sup>2</sup>2p<sup>6</sup>3s<sup>2</sup>3p<sup>6</sup>4s<sup>1</sup>",
    "Outermost electron is 4s<sup>1</sup>",
    r"\(n = 4\), \(\ell = 0\), \(m = 0\), \(s = +\frac{1}{2}\)"))

at(11)

q(33, "Haloalkanes and Haloarenes",
  p("Identify A and B in the following reaction sequence.",
    img(33, 11, (180, 275, 540, 372), "bromobenzene with conc. HNO3 / conc. H2SO4 gives A, which with (i) NaOH (ii) HCl gives B")),
  opts(img(33, 11, (214, 392, 662, 528), "A = 1-bromo-2,4,6-trinitrobenzene, B = 2,4,6-trinitrophenol"),
       img(33, 11, (214, 528, 462, 662), "A = 1-bromo-4-nitrobenzene, B = 4-nitrophenol"),
       img(33, 11, (214, 662, 522, 768), "A = nitrobenzene, B = 3-bromophenol"),
       img(33, 11, (214, 768, 582, 900), "A = 1-bromo-2,4-dinitrobenzene, B = 4-bromobenzene-1,3-diol")),
  ["B"],
  p(img(33, 11, (180, 925, 432, 1062), "A = 1-bromo-4-nitrobenzene, B = 4-nitrophenol")))

q(34, "Redox Reactions",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> \(\mathrm{S_8}\) solid undergoes disproportionation reaction under alkaline conditions to form \(\mathrm{S^{2-}}\) and \(\mathrm{S_2O_3^{2-}}\).",
    r"<strong>Statement II:</strong> \(\mathrm{ClO_4^-}\) can undergo disproportionation reaction under acidic condition.",
    "In the light of the above statements, choose the <strong>most appropriate answer</strong> from the options given below:"),
  opts("Both <strong>statement I</strong> and <strong>statement II</strong> are correct",
       "<strong>Statement I</strong> is incorrect but <strong>statement II</strong> is correct",
       "<strong>Statement I</strong> is correct but <strong>statement II</strong> is incorrect",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are incorrect"),
  ["C"],
  p("Cl is present in highest oxidation state (+7) and hence cannot undergo disproportionation reaction.",
    "<strong>Statement I</strong> is correct but <strong>statement II</strong> is incorrect"))

at(12)

q(35, "Classification of Elements and Periodicity in Properties",
  p("Consider the following elements.",
    img(35, 12, (185, 134, 400, 202), "A' and B' in one period (A' left of B'), C' and D' in the next period below them in the same groups"),
    "Which of the following is/are true about A', B', C' and D' ?",
    "A. Order of atomic radii: B' &lt; A' &lt; D' &lt; C'",
    "B. Order of metallic character: B' &lt; A' &lt; D' &lt; C'",
    "C. Size of the element: D' &lt; C' &lt; B' &lt; A'",
    "D. Order of ionic radii : B'<sup>+</sup> &lt; A'<sup>+</sup> &lt; D'<sup>+</sup> &lt; C'<sup>+</sup>",
    "Choose the correct answer from the option given below:"),
  opts("A only", "A and B only", "B, C and D only", "A, B and D only"),
  ["D"],
  p("Size of element : B' &lt; A' &lt; D' &lt; C'",
    "Statement A, B and D are correct."))

q(36, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify major product 'P' formed in the following reaction.",
    img(36, 12, (180, 521, 672, 630), "benzene + benzoyl chloride with anhydrous AlCl3 gives P (major product)")),
  opts(img(36, 12, (213, 630, 362, 702), "acetophenone, C6H5COCH3"),
       img(36, 12, (213, 702, 342, 805), "benzaldehyde, C6H5CHO"),
       img(36, 12, (213, 805, 377, 910), "benzophenone, C6H5COC6H5"),
       img(36, 12, (213, 910, 447, 1012), "3-phenoxybenzoyl chloride")),
  ["C"],
  p("Friedel craft acylation reaction to produce benzophenone"))

q(37, "Chemical Bonding and Molecular Structure",
  p("Which of the following is least ionic?"),
  opts(r"\(\mathrm{BaCl_2}\)", r"\(\mathrm{KCl}\)", r"\(\mathrm{CoCl_2}\)", r"\(\mathrm{AgCl}\)"),
  ["D"],
  p("AgCl is least ionic due to pseudo inert gas configuration"))

q(38, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the name reaction.",
    img(38, 12, (180, 1235, 560, 1302), "benzene with CO, HCl and anhydrous AlCl3 / CuCl gives benzaldehyde")),
  opts("Gatterman-Koch Reaction", "Rosenmund Reduction", "Stephen Reaction", "Etard Reaction"),
  ["A"],
  p("Named reaction Gattermann – Koch reaction is used to convert benzene directly into benzenecarbaldehyde."))

at(13)

q(39, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The fragrance of flowers is due to the presence of some steam volatile organic compounds called essential oils. These are generally insoluble in water at room temperature but are miscible with water vapour in vapour phase. A suitable method for the extraction these oils from the flower is-"),
  opts("distillation", "crystallisation", "distillation under reduced pressure", "steam distillation"),
  ["D"],
  p("Steam distillation is used for those substances which are miscible with water vapour."))

q(40, "Amines",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> Aniline reacts with con. \(\mathrm{H_2SO_4}\), followed by heating at 453-473 K gives p-aminobenzene sulphonic acid, which gives blood red colour in the ‘Lassaigne’s test’.",
    r"<strong>Statement II:</strong> In Friedel-Craft’s alkylation and acylation reactions, aniline forms salt with the \(\mathrm{AlCl_3}\) catalyst. Due to this, nitrogen of aniline acquires a positive charge and acts as deactivating group.",
    "In the light of the above statements, choose the <strong>correct answer</strong> from the options given below:"),
  opts("<strong>Statement I</strong> is true but <strong>statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>statement II</strong> is true",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are true",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are false"),
  ["C"],
  p("Due to presence of sulphur, carbon and nitrogen compound will give blood red colour in “Lassaigne” test.",
    "Aniline forms salt which makes it deactivating group.",
    "Both S(I) and S(II) are correct."))

q(41, "Hydrocarbons",
  p("Major product of the following reaction is –",
    img(41, 13, (180, 740, 362, 822), "1-methylcyclopentene treated with D-Cl")),
  opts(img(41, 13, (213, 818, 292, 912), "cyclopentane with H and Cl on one carbon, D and CH3 on the adjacent carbon"),
       img(41, 13, (466, 818, 545, 918), "cyclopentane with D and H on one carbon, Cl and CH3 on the adjacent carbon"),
       img(41, 13, (727, 818, 822, 912), "cyclopentane with Cl and H on one carbon, D and CH3 on the adjacent carbon"),
       img(41, 13, (962, 818, 1032, 912), "cyclopentane with D and H on one carbon, CH3 and Cl on the adjacent carbon")),
  ["D"],
  p(img(41, 13, (180, 955, 452, 1052), "1-methylcyclopentene with D-Cl gives 1-chloro-1-methyl-2-deuteriocyclopentane")))

q(42, "The d- and f-Block Elements",
  p("Choose the correct statements from the following",
    r"A. \(\mathrm{Mn_2O_7}\) is an oil at room temperature",
    r"B. \(\mathrm{V_2O_4}\) reacts with acid to give \(\mathrm{VO_2^{2+}}\)",
    r"C. \(\mathrm{CrO}\) is a basic oxide",
    r"D. \(\mathrm{V_2O_5}\) does not react with acid",
    "Choose the correct answer from the options given below:"),
  opts("A, B and D only", "A, B and C only", "B and C only", "A and C only"),
  ["D"],
  p(r"\(\mathrm{V_2O_5}\) is Amphoteric and hence can react with acid as well as base.",
    r"\(\mathrm{V_2O_4}\) reacts with acid to give \(\mathrm{VO^{2+}}\)",
    "Statements A and C are correct."))

at(14)

q(43, "The p-Block Elements",
  p("Choose the correct statements from the following",
    r"A. All group 16 elements form oxides of general formula \(\mathrm{EO_2}\) and \(\mathrm{EO_3}\), where E = S, Se, Te and Po. Both the types of oxides are acidic in nature.",
    r"B. \(\mathrm{TeO_2}\) is an oxidising agent while \(\mathrm{SO_2}\) is reducing in nature.",
    r"C. The reducing property decreases from \(\mathrm{H_2S}\) to \(\mathrm{H_2Te}\) down the group.",
    "D. The ozone molecule contains five lone pairs of electrons.",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "B and C only", "A and D only", "A and B only"),
  ["D"],
  p(r"(C) Reducing property increases from \(\mathrm{H_2S}\) to \(\mathrm{H_2Te}\)",
    "(D) Ozone molecule have 6 lone pair of electrons.",
    r"\(\Rightarrow\) Statements A and B are correct."))

q(44, "Equilibrium",
  p(r"\(\mathrm{A_{(g)} \rightleftharpoons B_{(g)} + \frac{C}{2}(g)}\). The correct relationship between \(K_P\), \(\alpha\) and equilibrium pressure P is"),
  opts(r"\(K_P = \frac{\alpha^{1/2}P^{1/2}}{(2+\alpha)^{1/2}}\)",
       r"\(K_P = \frac{\alpha^{1/2}P^{3/2}}{(2+\alpha)^{3/2}}\)",
       r"\(K_P = \frac{\alpha^{3/2}P^{1/2}}{(2+\alpha)^{1/2}(1-\alpha)}\)",
       r"\(K_P = \frac{\alpha^{1/2}P^{1/2}}{(2+\alpha)^{3/2}}\)"),
  ["C"],
  p(r"\(\mathrm{A_{(g)} \rightleftharpoons B_{(g)} + \frac{C}{2}(g)}\)",
    r"\((1-\alpha)\qquad \alpha \qquad \frac{\alpha}{2}\)",
    r"\(K_p = K_x (P_{total})^{1/2}\)",
    r"\(K_P = \frac{\alpha^{3/2}}{(2+\alpha)^{1/2}(1-\alpha)}(P)^{1/2}\)",
    "Option (3) is correct."))

q(45, "Hydrocarbons",
  p("The correct order of reactivity in electrophilic substitution reaction of the following compound is:",
    img(45, 14, (440, 1114, 782, 1242), "A benzene, B toluene, C chlorobenzene, D nitrobenzene")),
  opts("A &gt; B &gt; C &gt; D", "B &gt; A &gt; C &gt; D", "D &gt; C &gt; B &gt; A", "B &gt; C &gt; A &gt; D"),
  ["B"],
  p(r"Rate \(\propto\) electron density on benzene ring.",
    "Correct order is B &gt; A &gt; C &gt; D",
    "Option (2) is correct."))

at(15)

q(46, "Some Basic Concepts of Chemistry",
  p(r"A sample of \(\mathrm{CaCO_3}\) and \(\mathrm{MgCO_3}\) weighed 2.21 g is ignited to constant weight of 1.152 g. The composition of mixture is:",
    r"(Given molar mass in g mol<sup>–1</sup> \(\mathrm{CaCO_3}\) : 100, \(\mathrm{MgCO_3}\) : 84)"),
  opts(r"1.187 g \(\mathrm{CaCO_3}\) + 1.023 g \(\mathrm{MgCO_3}\)",
       r"1.187 g \(\mathrm{CaCO_3}\) + 1.187 g \(\mathrm{MgCO_3}\)",
       r"1.023 g \(\mathrm{CaCO_3}\) + 1.187 g \(\mathrm{MgCO_3}\)",
       r"1.023 g \(\mathrm{CaCO_3}\) + 1.023 g \(\mathrm{MgCO_3}\)"),
  ["A"],
  p(r"Assume mass of \(\mathrm{CaCO_3}\) = x gm",
    r"Mass of \(\mathrm{MgCO_3}\) = (2.21 – x) gm",
    r"\(\mathrm{CaCO_3 \xrightarrow{\Delta} CaO + CO_2\uparrow}\)",
    r"\(\mathrm{MgCO_3 \xrightarrow{\Delta} MgO + CO_2\uparrow}\)",
    "(Mass of CaO) + (Mass of MgO) = 1.152 gm",
    r"\(\left(\frac{x}{100} \times 56\right) + \left(\frac{2.21 - x}{84}\right) \times 40 = 1.152\) gm",
    "x = 1.187 gm",
    r"\(\Rightarrow\) \(\mathrm{CaCO_3}\) = 1.187 gm",
    r"\(\Rightarrow\) \(\mathrm{MgCO_3}\) = 1.023 gm"))

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Identify structure of 2,3-dibromo-1-phenylpentane."),
  opts(img(47, 15, (213, 700, 367, 797), "Ph-CH2-CH2-CH(Br)-CH(Br)-CH3"),
       img(47, 15, (465, 700, 617, 797), "Ph-CH2-CH(Br)-CH(Br)-CH2-CH3"),
       img(47, 15, (727, 700, 877, 797), "Ph-CH(Br)-CH(Br)-CH2-CH2-CH3"),
       img(47, 15, (962, 700, 1112, 797), "Ph-CH(Br)-CH2-CH(Br)-CH2-CH3")),
  ["B"],
  p("2,3–dibromo-1-phenylpentane",
    img(47, 15, (185, 855, 412, 932), "C1H2(Ph)-C2H(Br)-C3H(Br)-C4H2-C5H3")))

q(48, "Amines",
  p("The azo-dye (Y) formed in the following reaction is",
    r"Sulphanilic acid + \(\mathrm{NaNO_2 + CH_3COOH \rightarrow X}\).",
    img(48, 15, (185, 1033, 442, 1142), "X + 1-naphthylamine gives Y")),
  opts(img(48, 15, (214, 1148, 522, 1262), "naphthalene bearing two HO3S groups, each ring azo-linked to a 4-aminonaphthyl group"),
       img(48, 15, (214, 1268, 522, 1372), "4-sulphophenyl-N=N- attached to naphthalene at position 1 with NH2 on the other ring"),
       img(48, 16, (214, 108, 522, 217), "4-sulphophenyl-N=N- attached to 1-naphthylamine para to NH2 (4-amino-1-naphthyl azo)"),
       img(48, 16, (214, 226, 652, 337), "naphthalene bearing two 4-sulphophenyl azo groups")),
  ["C"],
  p(r"Coupling reaction at para-position of \(\mathrm{NH_2}\) will take place.",
    "Option (3) is correct."))

at(16)

q(49, "Coordination Compounds",
  p("Match List I with List II",
    r"<table><tr><th></th><th>List I<br>(Complex ion)</th><th></th><th>List II<br>(Electronic Configuration)</th></tr>"
    r"<tr><td>A.</td><td>\(\mathrm{[Cr(H_2O)_6]^{3+}}\)</td><td>I.</td><td>\(t_{2g}^2e_g^0\)</td></tr>"
    r"<tr><td>B.</td><td>\(\mathrm{[Fe(H_2O)_6]^{3+}}\)</td><td>II.</td><td>\(t_{2g}^3e_g^0\)</td></tr>"
    r"<tr><td>C.</td><td>\(\mathrm{[Ni(H_2O)_6]^{2+}}\)</td><td>III.</td><td>\(t_{2g}^3e_g^2\)</td></tr>"
    r"<tr><td>D.</td><td>\(\mathrm{[V(H_2O)_6]^{3+}}\)</td><td>IV.</td><td>\(t_{2g}^6e_g^2\)</td></tr></table>",
    "Choose the correct answer from the option given below:"),
  opts("A-IV, B-I, C-II, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-I, D-II"),
  ["C"],
  p(r"A : \(\mathrm{Cr^{3+}}\) : \(t_{2g}^3e_g^0\)",
    r"B : \(\mathrm{Fe^{3+}}\) : \(t_{2g}^3e_g^2\)",
    r"C : \(\mathrm{Ni^{2+}}\) : \(t_{2g}^6e_g^2\)",
    r"D : \(\mathrm{V^{3+}}\) : \(t_{2g}^2e_g^0\)"))

q(50, "The p-Block Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Group 13 trivalent halides get easily hydrolyzed by water due to their covalent nature.",
    r"<strong>Statement II:</strong> \(\mathrm{AlCl_3}\) upon hydrolysis in acidified aqueous solution forms octahedral \(\mathrm{[Al(H_2O)_6]^{3+}}\) ion.",
    "In the light of the above statements, choose the <strong>correct answer</strong> from the options given below:"),
  opts("Both <strong>statement I</strong> and <strong>statement II</strong> are true",
       "<strong>Statement I</strong> is true but <strong>statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>statement II</strong> is true",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are false"),
  ["A"],
  p("Al can expand its octet due to presence of vacant d-orbital.",
    "Both <strong>statement I</strong> and <strong>statement II</strong> are true."))

at(17)

q(51, "Solutions",
  p(r"The molarity of 1 L orthophosphoric acid (\(\mathrm{H_3PO_4}\)) having 70% purity by weight (specific gravity 1.54 g cm<sup>–3</sup>) is _______ M.",
    r"(Molar mass of \(\mathrm{H_3PO_4}\) = 98 g mol<sup>–1</sup>)"),
  [], {"value": 11, "tolerance": 0},
  p("Mass of solution = 1540 gm",
    r"Mass of \(\mathrm{H_3PO_4}\) = \(1540 \times \frac{70}{100} = 1078\) gm",
    r"Moles of solute = \(\frac{1078}{98} = 11\)"))

q(52, "Amines",
  p("A compound (x) with molar mass 108 g mol<sup>–1</sup> undergoes acetylation to give product with molar mass 192 g mol<sup>–1</sup>. The number of amino groups in the compound (x) is ______."),
  [], {"value": 2, "tolerance": 0},
  p(r"Number of amino groups = \(\left(\frac{192 - 108}{42}\right) = 2\)"))

q(53, "Chemical Kinetics",
  p("r = k[A] for a reaction, 50% of A is decomposed in 120 minutes. The time taken for 90% decomposition of A is _______ minutes."),
  [], {"value": 399, "tolerance": 0},
  p(r"\(t_{90} = \frac{2.303}{K}\log 10 = \frac{2.303}{K}\)",
    r"\(t_{50} = \frac{2.303}{K}\log 2 = 120\)",
    r"\(\frac{2.303}{K} = \frac{120}{\log 2}\)",
    r"\(t_{90} = \frac{120}{0.3010} = 398.67\)",
    "Nearest integer = 399"))

q(54, "Chemical Bonding and Molecular Structure",
  p("A diatomic molecule has a dipole moment of 1.2 D. If the bond distance is 1 Å, then fractional charge on each atom is ______ × 10<sup>–1</sup> esu. (Given 1 D = 10<sup>–18</sup> esu cm)"),
  [], {"value": 1.2e-9, "tolerance": 0},
  p(r"Dipole moment : 1.2 D = \(1.2 \times 10^{-18}\) esu cm",
    r"\(\mu = q \cdot d\)",
    r"\(1.2 \times 10^{-18} = (q) \times 10^{-8}\)",
    r"\(q = 1.2 \times 10^{-10}\) esu",
    r"\(q = 1.2 \times 10^{-9} \times 10^{-1}\) esu"),
  status="NEEDS_REVIEW",
  note="Check NTA's final key for this numeric question and store that value. As printed, q = μ/d = 1.2×10^-10 esu = 0.0000000012 × 10^-1 esu, which rounds to 0; if 'fractional charge' means the fraction of the electronic charge, δ = 1.2×10^-10 / 4.8×10^-10 = 0.25 = 2.5 × 10^-1 (rounds to 3). Career Point's key 1.2×10^-9 is not an integer answer; it is kept until checked.")

q(55, "Electrochemistry",
  p(r"The values of conductivity of some materials at 298.15 K in Sm<sup>–1</sup> are \(2.1 \times 10^3\), \(1.0 \times 10^{-16}\), \(1.2 \times 10\), 3.91, \(1.5 \times 10^{-2}\), \(1 \times 10^{-7}\), \(1.0 \times 10^3\). The number of conductors among the materials is _____."),
  [], {"value": 4, "tolerance": 0},
  p("Conductors with conductivity",
    r"\(2.1 \times 10^3\) : Sodium",
    r"\(1.2 \times 10\) : Graphite",
    r"3.91 : 0.1 M HCl",
    r"\(1.0 \times 10^3\) : Iron",
    "[Ref. - NCERT]"))

at(18)

q(56, "Thermodynamics",
  p("If 5 moles of an ideal gas expands from 10 L to a volume of 100 L at 300 K under isothermal and reversible condition then work, w, is –x J. The value of x is _____.",
    "(Given R = 8.314 J K<sup>–1</sup> mol<sup>–1</sup>)"),
  [], {"value": 28721, "tolerance": 0},
  p(r"\(W = -2.303(5)(8.314)(300)\log 10\)",
    r"\(= -28720.713\) J",
    "x = 28720.713",
    "Nearest integer = 28721"))

q(57, "The d- and f-Block Elements",
  p("In the reaction of potassium dichromate, potassium chloride and sulfuric acid (conc.), the oxidation state of the chromium in the product is (+) _____."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{K_2Cr_2O_7 + KCl + H_2SO_4 \longrightarrow KHSO_4 + CrO_2Cl_2 + H_2O}\)",
    r"Product is \(\mathrm{CrO_2Cl_2}\)",
    "Oxidation state of Cr is +6."))

q(58, "Redox Reactions",
  p(r"Number of moles of \(\mathrm{H^+}\) ions required by 1 mole of \(\mathrm{MnO_4^-}\) to oxidise oxalate ion to \(\mathrm{CO_2}\) is _______."),
  [], {"value": 8, "tolerance": 0},
  p("Balanced reaction:",
    r"\(\mathrm{16H^+ + 2MnO_4^- + 5C_2O_4^{2-} \longrightarrow 10CO_2 + 2Mn^{2+} + 8H_2O}\)",
    r"Moles of \(\mathrm{H^+}\) required = 8"))

q(59, "Haloalkanes and Haloarenes",
  p("Number of isomeric products formed by monochlorination of 2-methylbutane in presence of sunlight is ______."),
  [], {"value": 6, "tolerance": 0},
  p(img(59, 18, (185, 760, 562, 828), "2-methylbutane with Cl2 / hv gives 6 products"),
    "4 structural isomers are possible out of which 2 are optically active.",
    r"\(\Rightarrow\) Total 6 isomers are possible"))

q(60, "Biomolecules",
  p("From the vitamins A, B<sub>1</sub>, B<sub>6</sub>, B<sub>12</sub>, C, D, E and K, the number of vitamins that can be stored in our body is _____."),
  [], {"value": 5, "tolerance": 0},
  p("Following vitamins can be stored in human body Vitamin A, D, E, K, B<sub>12</sub>"))

paper.save()
