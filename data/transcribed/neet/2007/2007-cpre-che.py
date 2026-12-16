"""AIPMT (CBSE PMT) 2007 Screening (Preliminary), Chemistry (Q51 - Q100 as printed), from Easy Biology Class's solved paper (questions p6-p10, hints and solutions p23-p28)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-cpre-che")
q, img, at = paper.q, paper.img, paper.at

M = lambda s: r"\(\mathrm{" + s + r"}\)"

at(6)

q(51, "Amines",
  p("Which one of the following on reduction with lithium aluminium hydride yields a secondary amine?"),
  opts("Methyl isocyanide", "Acetamide", "Methyl cyanide", "Nitroethane"),
  ["A"],
  p(r"Reduction of alkyl isocyanides in presence of " + M("LiAlH_4") + " yields secondary amines containing methyl as one of the alkyl group.",
    r"\(\mathrm{R-N\equiv C + 4[H] \xrightarrow{LiAlH_4} R-NH-CH_3}\) (2° amine)",
    r"e.g., \(\mathrm{CH_3-N\equiv C + 4[H] \xrightarrow{LiAlH_4} CH_3-NH-CH_3}\) (dimethyl amine)",
    "whereas, alkyl cyanides give 1° amine on reduction."))

q(52, "Biomolecules",
  p("RNA and DNA are chiral molecules, their chirality is due to"),
  opts("chiral bases", "chiral phosphate ester units", "D-sugar component", "L-sugar component."),
  ["C"],
  p("Each nucleic acid consists of a pentose sugar, a heterocyclic base, and phosphoric acid. The sugar present in DNA is 2-deoxy-D(–) ribose and the sugar present in RNA is D(–)-ribose. The chirality of DNA and RNA molecules are due to the presence of sugar components."))

q(53, "Chemical Kinetics",
  p("The Langmuir adsorption isotherm is deduced using the assumption"),
  opts("the adsorption sites are equivalent in their ability to adsorb the particles",
       "the heat of adsorption varies with coverage",
       "the adsorbed molecules interact with each other",
       "the adsorption takes place in multilayers."),
  ["A"],
  p("Langmuir adsorption isotherm is based on the assumption that every adsorption site is equivalent and the ability of a particle to bind there is independent of whether or not nearby sites are occupied."),
  note="Syllabus: Surface Chemistry (placed under Chemical Kinetics, whose topic list includes Surface Chemistry).")

q(54, "Equilibrium",
  p(r"A weak acid, HA, has a " + r"\(K_a\)" + r" of \(1.00 \times 10^{-5}\). If 0.100 mole of this acid is dissolved in one litre of water, the percentage of acid dissociated at equilibrium is closest to"),
  opts("1.00%", "99.9%", "0.100%", "99.0%"),
  ["A"],
  p(r"Given \(K_a = 1.00 \times 10^{-5}\), \(C = 0.100\) mol",
    r"for a weak electrolyte, degree of dissociation",
    r"\(\alpha = \sqrt{\frac{K_a}{C}} = \sqrt{\frac{1 \times 10^{-5}}{0.100}} = 10^{-2} = 1\%\)"))

q(55, "Chemical Kinetics",
  p(r"The reaction of hydrogen and iodine monochloride is given as:",
    r"\(\mathrm{H_{2(g)} + 2ICl_{(g)} \longrightarrow 2HCl_{(g)} + I_{2(g)}}\)",
    r"The reaction is of first order with respect to \(\mathrm{H_{2(g)}}\) and \(\mathrm{ICl_{(g)}}\), following mechanisms were proposed.",
    "Mechanism A:",
    r"\(\mathrm{H_{2(g)} + 2ICl_{(g)} \longrightarrow 2HCl_{(g)} + I_{2(g)}}\)",
    "Mechanism B:",
    r"\(\mathrm{H_{2(g)} + ICl_{(g)} \longrightarrow HI_{(g)} + HCl_{(g)}}\); slow",
    r"\(\mathrm{HI_{(g)} + ICl_{(g)} \longrightarrow HCl_{(g)} + I_{2(g)}}\); fast",
    "Which of the above mechanism(s) can be consistent with the given information about the reaction?"),
  opts("A and B both", "neither A nor B", "A only", "B only"),
  ["D"],
  p(r"As the slowest step is the rate determining step thus the mechanism B will be more consistent with the given information also because it involves one molecule of \(\mathrm{H_2}\) and one molecule of ICl it can be expressed as",
    r"\(r = k[\mathrm{H_2}][\mathrm{ICl}]\)",
    r"which shows that the reaction is first order w.r.t. both \(\mathrm{H_2}\) and ICl."))

q(56, "Electrochemistry",
  p("The efficiency of a fuel cell is given by"),
  opts(r"\(\frac{\Delta G}{\Delta S}\)", r"\(\frac{\Delta G}{\Delta H}\)", r"\(\frac{\Delta S}{\Delta G}\)", r"\(\frac{\Delta H}{\Delta G}\)"),
  ["B"],
  p(r"Efficiency of a fuel cell \((\eta) = \frac{\Delta G}{\Delta H}\)"))

q(57, "Thermodynamics",
  p("Consider the following reactions:",
    r"(i) \(\mathrm{H^+_{(aq)} + OH^-_{(aq)} = H_2O_{(l)}}\), \(\Delta H = -X_1\) kJ mol<sup>−1</sup>",
    r"(ii) \(\mathrm{H_{2(g)} + \frac{1}{2}O_{2(g)} = H_2O(l)}\), \(\Delta H = -X_2\) kJ mol<sup>−1</sup>",
    r"(iii) \(\mathrm{CO_{2(g)} + H_{2(g)} = CO_{(g)} + H_2O}\), \(\Delta H = -X_3\) kJ mol<sup>−1</sup>",
    r"(iv) \(\mathrm{C_2H_{2(g)} + \frac{5}{2}O_{2(g)} = 2CO_2(g) + H_2O(l)}\), \(\Delta H = -X_4\) kJ mol<sup>−1</sup>",
    r"Enthalpy of formation of \(\mathrm{H_2O_{(l)}}\) is"),
  opts(r"\(+X_3\) kJ mol<sup>−1</sup>", r"\(-X_4\) kJ mol<sup>−1</sup>", r"\(+X_1\) kJ mol<sup>−1</sup>", r"\(-X_2\) kJ mol<sup>−1</sup>"),
  ["D"],
  p(r"This reaction shows the formation of \(\mathrm{H_2O}\), and the \(X_2\) represents the enthalpy of formation of \(\mathrm{H_2O}\) because as the definition suggests that the enthalpy of formation is the heat evolved or absorbed when one mole of substance is formed from its constituent atoms."))

q(58, "Classification of Elements and Periodicity in Properties",
  p(r"The correct order of increasing thermal stability of " + M("K_2CO_3") + ", " + M("MgCO_3") + ", " + M("CaCO_3") + " and " + M("BeCO_3") + " is"),
  opts(M("BeCO_3 &lt; MgCO_3 &lt; CaCO_3 &lt; K_2CO_3"), M("MgCO_3 &lt; BeCO_3 &lt; CaCO_3 &lt; K_2CO_3"),
       M("K_2CO_3 &lt; MgCO_3 &lt; CaCO_3 &lt; BeCO_3"), M("BeCO_3 &lt; MgCO_3 &lt; K_2CO_3 &lt; CaCO_3")),
  ["A"],
  p(r"As the basicity of metal hydroxides increases down the group from Be to Ba, the thermal stability of their carbonates also increases in the same order. Further group 1 compounds are more thermally stable than group 2 because their hydroxide are much basic than group 2 hydroxides therefore, the order of thermal stability is",
    M("BeCO_3 &lt; MgCO_3 &lt; CaCO_3 &lt; K_2CO_3") + "."),
  note="Syllabus: s-Block Elements (not in the NEET 2026 syllabus).")

q(59, "Chemical Bonding and Molecular Structure",
  p("In which of the following pairs, the two species are iso-structure?"),
  opts(r"\(\mathrm{SO_3^{2-}}\) and \(\mathrm{NO_3^-}\)", M("BF_3") + " and " + M("NF_3"),
       r"\(\mathrm{BrO_3^-}\) and " + M("XeO_3"), M("SF_4") + " and " + M("XeF_4")),
  ["C"],
  p(r"Hybridisation of \(\mathrm{BrO_3^-}\): total valence electrons = 7 + 3 × 6 = 25, charge = −1 hence total = 25 + 1 = 26",
    r"\(\frac{26}{8} = 3(Q) + 2(R) = 5\), hybridization = \(dsp^3\)",
    r"Hybridization of Xe in " + M("XeO_3") + r": total valence electrons = 8 + 3 × 6 = 26, \(\frac{26}{8} = 3(Q) + 2(R) = 5\), hybridization = \(dsp^3\)",
    "In both cases, the structure is trigonal pyramidal."))

q(60, "The p-Block Elements",
  p("Which of the following oxidation states are the most characteristic for lead and tin respectively?"),
  opts("+2, +4", "+4, +4", "+2, +2", "+4, +2"),
  ["A"],
  p(r"All the group IV elements show tetravalency which can be explained on the basis of shifting of one \(e^-\) of ns to the vacant np orbital. These four orbitals give rise to four \(sp^3\) hybrid orbitals.",
    r"When \(ns^2\) electrons of the outermost shell do not participate in bonding it is called inert pair and the effect is called inert pair effect. The last three elements of group 4 i.e. Ge, Sn and Pb, have a tendency to form divalent ions as well as tetravalent ions. Since the inert pair effect increases from Ge to Pb, the stability of tetravalent ion decreases and that of divalent ion increases that is why \(\mathrm{Pb^{++}}\) is more stable than \(\mathrm{Pb^{4+}}\) and \(\mathrm{Sn^{4+}}\) ions is more stable than \(\mathrm{Sn^{2+}}\)."))

q(61, "The d- and f-Block Elements",
  p("Which of the following statements, about the advantage of roasting of sulphide ore before reduction is not true?"),
  opts(r"The \(\Delta G^\circ_f\) of the sulphide is greater than those of " + M("CS_2") + " and " + M("H_2S") + ".",
       r"The \(\Delta G^\circ_f\) is negative for roasting of sulphide ore to oxide.",
       "Roasting of the sulphide to the oxide is thermodynamically feasible.",
       "Carbon and hydrogen are suitable reducing agents for metal sulphides."),
  ["D"],
  p(r"The sulphide ore is roasted to oxide before reduction because the \(\Delta G^\circ_f\) of most of the sulphides are greater than those of " + M("CS_2") + " and " + M("H_2S") + r", therefore neither C nor H can reduce metal sulphide to metal. Further, the standard free energies of formation of oxide are much less than those of " + M("SO_2") + ". Hence oxidation of metal sulphides to metal oxide is thermodynamically favourable."),
  note="Syllabus: Metallurgy (listed under The d- and f-Block Elements).")

q(62, "Chemical Kinetics",
  p(r"In a first-order reaction \(\mathrm{A \rightarrow B}\), if k is rate constant and initial concentration of the reactant A is 0.5 M, then the half-life is"),
  opts(r"\(\frac{\log 2}{k}\)", r"\(\frac{\log 2}{k\sqrt{0.5}}\)", r"\(\frac{\ln 2}{k}\)", r"\(\frac{0.693}{0.5k}\)"),
  ["C"],
  p(r"For a first order reaction \(k = \frac{2.303}{t}\log_{10}\frac{a}{a-x}\)",
    r"when \(t = t_{1/2}\): \(k = \frac{2.303}{t_{1/2}}\log_{10}\frac{a}{a - a/2}\)",
    r"or \(t_{1/2} = \frac{2.303}{k}\log_{10}2 = \frac{\ln 2}{k}\)"))

at(7)

q(63, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the following compounds.",
    r"(i) \(\mathrm{C_6H_5COCl}\)",
    r"(ii) \(\mathrm{O_2N-C_6H_4-COCl}\) (para)",
    r"(iii) \(\mathrm{H_3C-C_6H_4-COCl}\) (para)",
    r"(iv) \(\mathrm{OHC-C_6H_4-COCl}\) (para)",
    "The correct decreasing order of their reactivity towards hydrolysis is"),
  opts("(i) > (ii) > (iii) > (iv)", "(iv) > (ii) > (i) > (iii)", "(ii) > (iv) > (i) > (iii)", "(ii) > (iv) > (iii) > (i)"),
  ["C"],
  p(r"The degree of hydrolysis increases as the magnitude of positive charge on carbonyl group increases. Electron withdrawing group increases the positive charge and electron releasing group decreases the negative charge. Among these \(\mathrm{NO_2}\) &amp; CHO are electron withdrawing group from which \(\mathrm{NO_2}\) has more –I effect than –CHO. On the other hand \(\mathrm{CH_3}\) is a electron releasing group therefore the order of reactivity towards hydrolysis is",
    r"p-\(\mathrm{O_2N-C_6H_4-COCl}\) > p-\(\mathrm{OHC-C_6H_4-COCl}\) > \(\mathrm{C_6H_5COCl}\) > p-\(\mathrm{H_3C-C_6H_4-COCl}\)"))

q(64, "Hydrocarbons",
  p(r"Predict the product C obtained in the following reaction of butyne-1.",
    r"\(\mathrm{CH_3CH_2-C\equiv CH + HCl \longrightarrow B \xrightarrow{HI} C}\)"),
  opts(r"\(\mathrm{CH_3-CH_2-CH_2-CH(Cl)(I)}\)",
       r"\(\mathrm{CH_3-CH_2-CH(I)-CH_2Cl}\)",
       r"\(\mathrm{CH_3CH_2-C(Cl)(I)-CH_3}\)",
       r"\(\mathrm{CH_3-CH(Cl)-CH_2CH_2I}\)"),
  ["C"],
  p("This reaction occurs according to Markownikoff's rule which states that when an unsymmetrical alkene undergo hydrohalogenation, the negative part goes to that C-atom which contain lesser no. of H-atom.",
    r"\(\mathrm{CH_3-CH_2-C\equiv CH + HCl \longrightarrow CH_3-CH_2-C(Cl)=CH_2 \xrightarrow{HI} CH_3-CH_2-C(Cl)(I)-CH_3}\)"))

q(65, "Some Basic Concepts of Chemistry",
  p(r"Concentrated aqueous sulphuric acid is 98% " + M("H_2SO_4") + r" by mass and has a density of 1.80 g mL<sup>−1</sup>. Volume of acid required to make one litre of 0.1 M " + M("H_2SO_4") + " solution is"),
  opts("16.65 mL", "22.20 mL", "5.55 mL", "11.10 mL"),
  ["C"],
  None,
  note="The printed working uses density 1.84 g/mL (molarity 18.4, then 18.02) although the question says 1.80; with 1.80, M = 0.98 x 1.80 x 1000 / 98 = 18.0 M and V = 100/18 = 5.55 mL, option (c) as printed. Source solution dropped.")

q(66, "Aldehydes, Ketones and Carboxylic Acids",
  p("Reduction of aldehydes and ketones into hydrocarbons using zinc amalgam and conc. HCl is called"),
  opts("Cope reduction", "Dow reduction", "Wolf-Kishner reduction", "Clemmensen reduction."),
  ["D"],
  p(r"\(\mathrm{>C=O \xrightarrow{Zn-Hg/conc.\ HCl} >CH_2 + H_2O}\) Clemmensen reduction",
    r"e.g. \(\mathrm{CH_3COCH_3 \xrightarrow{Zn-Hg/conc.\ HCl} CH_3CH_2CH_3 + H_2O}\)"))

q(67, "Thermodynamics",
  p(r"Given that bond energies of H–H and Cl–Cl are 430 kJ mol<sup>−1</sup> and 240 kJ mol<sup>−1</sup> respectively and \(\Delta H_f\) for HCl is – 90 kJ mol<sup>−1</sup>, bond enthalpy of HCl is"),
  opts(r"380 kJ mol<sup>−1</sup>", r"425 kJ mol<sup>−1</sup>", r"245 kJ mol<sup>−1</sup>", r"290 kJ mol<sup>−1</sup>"),
  ["B"],
  p(r"\(\frac{1}{2}\mathrm{H_2} + \frac{1}{2}\mathrm{Cl_2} \longrightarrow \mathrm{HCl}\)",
    r"\(\Delta H_{HCl} = \sum \text{B.E. of reactant} - \sum \text{B.E. of products}\)",
    r"\(-90 = \frac{1}{2} \times 430 + \frac{1}{2} \times 240 - \text{B.E. of HCl}\)",
    r"\(\therefore\) B.E. of HCl = 215 + 120 + 90 = 425 kJ mol<sup>−1</sup>"))

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following represents the correct order of the acidity in the given compounds?"),
  opts(M("FCH_2COOH > CH_3COOH > BrCH_2COOH > ClCH_2COOH"), M("BrCH_2COOH > ClCH_2COOH > FCH_2COOH > CH_3COOH"),
       M("FCH_2COOH > ClCH_2COOH > BrCH_2COOH > CH_3COOH"), M("CH_3COOH > BrCH_2COOH > ClCH_2COOH > FCH_2COOH")),
  ["C"],
  p(r"Electron withdrawing substituent increases the acidity by increasing the ionic character of –O–H by inductive effect. Electronegativity decreases in the order F > Cl > Br and hence –I effect also decreases in the same order, therefore the correct order is",
    M("FCH_2COOH > ClCH_2COOH > BrCH_2COOH > CH_3COOH")))

q(69, "Haloalkanes and Haloarenes",
  p("If there is no rotation of plane polarized light by a compound in a specific solvent, though to be chiral, it may mean that"),
  opts("the compound is certainly meso", "there is no compound in the solvent", "the compound may be a racemic mixture", "the compound is certainly a chiral."),
  ["C"],
  None,
  note="Answer: the source gives (a), but (c) is correct: a chiral compound showing no rotation can be a racemic mixture (external compensation), while 'certainly meso' is wrong because a meso compound is achiral, not 'thought to be chiral' and the absence of rotation does not prove it. Source solution (about meso compounds) dropped.")

at(8)

q(70, "Haloalkanes and Haloarenes",
  p(r"\(\mathrm{CH_3-CHCl-CH_2-CH_3}\) has a chiral centre. Which one of the following represents its R-configuration?"),
  opts(img(70, 8, (685, 910, 800, 1020), "Fischer projection with C2H5 on top, H on the left, CH3 on the right and Cl at the bottom"),
       img(70, 8, (855, 910, 980, 1020), "Fischer projection with C2H5 on top, Cl on the left, CH3 on the right and H at the bottom"),
       img(70, 8, (685, 1030, 800, 1140), "Fischer projection with CH3 on top, H on the left, Cl on the right and C2H5 at the bottom"),
       img(70, 8, (855, 1030, 980, 1140), "Fischer projection with C2H5 on top, H3C on the left, Cl on the right and H at the bottom")),
  ["B"],
  p(r"Priority order: Cl > \(\mathrm{C_2H_5}\) > \(\mathrm{CH_3}\) > H. In (B) the sequence Cl → \(\mathrm{C_2H_5}\) → \(\mathrm{CH_3}\) is clockwise with H (lowest priority) pointing away, so the configuration is R."))

q(71, "Biomolecules",
  p("Which of the following is water-soluble?"),
  opts("Vitamin E", "Vitamin K", "Vitamin A", "Vitamin B"),
  ["D"],
  p("Vitamin B is water soluble whereas all other are water insoluble."))

q(72, "Classification of Elements and Periodicity in Properties",
  p("Identify the correct order of the size of the following:"),
  opts(r"\(\mathrm{Ca^{2+} &lt; K^+ &lt; Ar &lt; Cl^- &lt; S^{2-}}\)", r"\(\mathrm{Ar &lt; Ca^{2+} &lt; K^+ &lt; Cl^- &lt; S^{2-}}\)",
       r"\(\mathrm{Ca^{2+} &lt; Ar &lt; K^+ &lt; Cl^- &lt; S^{2-}}\)", r"\(\mathrm{Ca^{2+} &lt; K^+ &lt; Ar &lt; S^{2-} &lt; Cl^-}\)"),
  ["A"],
  p(r"For isoelectronic species, size of anion increases as negative charge increases whereas size of cation decreases with increase in positive charge. Further ionic radii of anions is more than that of cations. Thus the correct order is",
    r"\(\mathrm{Ca^{++} &lt; K^+ &lt; Ar &lt; Cl^- &lt; S^{--}}\)"))

q(73, "Solutions",
  p(r"0.5 molal aqueous solution of a weak acid (HX) is 20% ionised. If \(K_f\) for water is 1.86 K kg mol<sup>−1</sup>, the lowering in freezing point of the solution is"),
  opts("0.56 K", "1.12 K", "−0.56 K", "−1.12 K"),
  ["B"],
  p(r"As \(\Delta T_f = i K_f m\)",
    r"For \(\mathrm{HX \rightleftharpoons H^+ + X^-}\): at t = 0, 1, 0, 0; at equilibrium (1 – 0.20), 0.20, 0.20",
    r"Total no. of moles = 1 – 0.20 + 0.20 + 0.20 = 1.2, so i = 1.2",
    r"\(\therefore \Delta T_f = 1.2 \times 1.86 \times 0.5 = 1.1160 \approx 1.12\) K"))

at(9)

q(74, "The d- and f-Block Elements",
  p("Sulphide ores of metals are usually concentrated by froth floatation process. Which one of the following sulphide ores offer an exception and its concentrated by chemical leaching?"),
  opts("Galena", "Copper pyrite", "Sphalerite", "Argentite"),
  ["D"],
  p(r"Leaching is the selective dissolution of the desired mineral leaving behind the impurities in a suitable dissolving agent eg Argentitie or Silver glance, \(\mathrm{Ag_2S}\) is an ore of silver. Silver is extracted from argentite by the mac-Arthur and Forest process (leaching process).",
    r"\(\mathrm{Ag_2S + 4NaCN \rightarrow 2Na[Ag(CN)_2] + Na_2S}\)"),
  note="Syllabus: Metallurgy (listed under The d- and f-Block Elements).")

q(75, "Chemical Kinetics",
  p(r"If 60% of a first order reaction was completed in 60 minutes, 50% of the same reaction would be completed in approximately",
    r"(log 4 = 0.60, log 5 = 0.69)"),
  opts("45 minutes", "60 minutes", "40 minutes", "50 minutes"),
  ["A"],
  p(r"For a first order reaction \(k = \frac{2.303}{t}\log\frac{a}{a-x}\)",
    r"when t = 60 and x = 60%: \(k = \frac{2.303}{60}\log\frac{100}{100-60} = \frac{2.303}{60}\log\frac{100}{40}\)",
    r"Now, \(t_{1/2} = \frac{2.303}{0.0153}\log\frac{100}{100-50} = \frac{2.303}{0.0153} \times \log 2 = \frac{2.303}{0.0153} \times 0.3010 = 45.31\) min."))

q(76, "Coordination Compounds",
  p("Which of the following will give a pair of enantiomorphs?"),
  opts(r"\(\mathrm{[Cr(NH_3)_6][Co(CN)_6]}\)", r"\(\mathrm{[Co(en)_2Cl_2]Cl}\)", r"\(\mathrm{[Pt(NH_3)_4][PtCl_6]}\)",
       r"\(\mathrm{[Co(NH_3)_4Cl_2]NO_2}\) (en = \(\mathrm{NH_2CH_2CH_2NH_2}\))"),
  ["B"],
  p("Non superimposable mirror images are called optical isomers and may be described as “chiral”. They are also called enantiomers and rotate plane polarised light in opposite directions."))

q(77, "Chemical Bonding and Molecular Structure",
  p(r"If NaCl is doped with \(10^{-4}\) mol % of " + M("SrCl_2") + r", the concentration of cation vacancies will be (\(N_A = 6.02 \times 10^{23}\) mol<sup>−1</sup>)"),
  opts(r"\(6.02 \times 10^{16}\) mol<sup>−1</sup>", r"\(6.02 \times 10^{17}\) mol<sup>−1</sup>",
       r"\(6.02 \times 10^{14}\) mol<sup>−1</sup>", r"\(6.02 \times 10^{15}\) mol<sup>−1</sup>"),
  ["B"],
  p(r"Since each \(\mathrm{Sr^{++}}\) ion provides one cation vacancy, hence",
    r"Concentration of cation vacancies = mole % of " + M("SrCl_2") + r" added = \(10^{-4}\) mole % = \(\frac{10^{-4}}{100} \times 6.023 \times 10^{23} = 6.023 \times 10^{17}\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus).")

q(78, "Coordination Compounds",
  p(r"The d electron configurations of \(\mathrm{Cr^{2+}}\), \(\mathrm{Mn^{2+}}\), \(\mathrm{Fe^{2+}}\) and \(\mathrm{Ni^{2+}}\) are \(3d^4\), \(3d^5\), \(3d^6\) and \(3d^8\) respectively. Which one of the following aqua complexes will exhibit the minimum paramagnetic behaviour?",
    "(At. No. Cr = 24, Mn = 25, Fe = 26, Ni = 28)"),
  opts(r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Cr(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Mn(H_2O)_6]^{2+}}\)"),
  ["B"],
  p(r"Lesser is the number of unpaired electrons smaller will be the paramagnetic behaviour. \(\mathrm{Cr^{++}}\) (3d<sup>4</sup>) has 4 unpaired e<sup>–</sup>, \(\mathrm{Mn^{++}}\) (3d<sup>5</sup>) has 5, \(\mathrm{Fe^{++}}\) (3d<sup>6</sup>) has 4 and \(\mathrm{Ni^{++}}\) (3d<sup>8</sup>) has 2 unpaired e<sup>–</sup>.",
    r"As \(\mathrm{Ni^{++}}\) has minimum no. of unpaired e<sup>–</sup> thus this is least paramagnetic."))

q(79, "Chemical Bonding and Molecular Structure",
  p("In which of the following the hydration energy is higher than the lattice energy?"),
  opts(M("MgSO_4"), M("RaSO_4"), M("SrSO_4"), M("BaSO_4")),
  ["A"],
  p(r"The solubility of sulphates of alkaline earth metals decreases as we move down the group from Be to Ba due to the reason that ionic size increases down the group. The lattice energy remains constant because sulphate ion is so large, so that small change in cationic sizes do not make any difference. Thus the order:",
    M("BeSO_4 > MgSO_4 > CaSO_4 > SrSO_4 > BaSO_4")),
  note="Syllabus: s-Block Elements (not in the NEET 2026 syllabus).")

q(80, "Hydrocarbons",
  p(r"Which of the compounds with molecular formula " + M("C_5H_{10}") + " yields acetone on ozonolysis?"),
  opts("3-methyl-1-butene", "cyclopentane", "2-methyl-1-butene", "2-methyl-2-butene."),
  ["D"],
  p(r"\(\mathrm{CH_3-C(CH_3)=CH-CH_3 \xrightarrow{O_3}}\) ozonide \(\mathrm{\xrightarrow[-H_2O_2]{H_2O} CH_3COCH_3 + CH_3CHO}\) (acetone + acetaldehyde)"))

q(81, "Classification of Elements and Periodicity in Properties",
  p("With which of the following electronic configuration an atom has the lowest ionisation enthalpy?"),
  opts(r"\(1s^2\,2s^2\,2p^3\)", r"\(1s^2\,2s^2\,2p^5\,3s^1\)", r"\(1s^2\,2s^2\,2p^6\)", r"\(1s^2\,2s^2\,2p^5\)"),
  ["B"],
  p("The factors on which the ionisation energy depend are:",
    "(i) Atomic size – I.E. decreases as the atomic size increases. So the attractive force decreases.",
    "(ii) Number of electrons in the inner shell (screening effect). As the number of shells increases screening effect also increases and hence the I.E. tends to decrease."))

q(82, "Classification of Elements and Periodicity in Properties",
  p("Which one of the following ionic species has the greatest proton affinity to form stable compound?"),
  opts(r"\(\mathrm{NH_2^-}\)", r"\(\mathrm{F^-}\)", r"\(\mathrm{I^-}\)", r"\(\mathrm{HS^-}\)"),
  ["A"],
  p("Proton affinity decreases in moving across the period from left to right due to increase in charge, within a group the proton affinities decreases from top to bottom.",
    "Nitrogen family > Oxygen family > Halogens"))

q(83, "Equilibrium",
  p("The following equilibrium constants are given:",
    r"\(\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3};\ K_1\)",
    r"\(\mathrm{N_2 + O_2 \rightleftharpoons 2NO};\ K_2\)",
    r"\(\mathrm{H_2 + \frac{1}{2}O_2 \rightleftharpoons H_2O};\ K_3\)",
    "The equilibrium constant for the oxidation of " + M("NH_3") + " by oxygen to give NO is"),
  opts(r"\(\frac{K_2 K_3^2}{K_1}\)", r"\(\frac{K_2^2 K_3}{K_1}\)", r"\(\frac{K_1 K_2}{K_3}\)", r"\(\frac{K_2 K_3^3}{K_1}\)"),
  ["D"],
  p(r"We have to calculate \(\mathrm{4NH_3 + 5O_2 \longrightarrow 4NO + 6H_2O}\), or \(\mathrm{2NH_3 + \frac{5}{2}O_2 \longrightarrow 2NO + 3H_2O}\)",
    r"For this equation, \(K = \frac{[NO]^2[H_2O]^3}{[NH_3]^2[O_2]^{5/2}}\)",
    r"but \(K_1 = \frac{[NH_3]^2}{[N_2][H_2]^3}\), \(K_2 = \frac{[NO]^2}{[N_2][O_2]}\) and \(K_3 = \frac{[H_2O]}{[H_2][O_2]^{1/2}}\), or \(K_3^3 = \frac{[H_2O]^3}{[H_2]^3[O_2]^{3/2}}\)",
    r"Now operate, \(\frac{K_2 \cdot K_3^3}{K_1} = \frac{[NO]^2[H_2O]^3}{[NH_3]^2[O_2]^{5/2}} = K\)",
    r"\(\therefore K = \frac{K_2 \cdot K_3^3}{K_1}\)"))

q(84, "The d- and f-Block Elements",
  p("Which one of the following ions is the most stable in aqueous solution?", "(At.No. Ti = 22, V = 23, Cr = 24, Mn = 25)"),
  opts(r"\(\mathrm{V^{3+}}\)", r"\(\mathrm{Ti^{3+}}\)", r"\(\mathrm{Mn^{3+}}\)", r"\(\mathrm{Cr^{3+}}\)"),
  ["D"],
  p("For chromium ion +3 oxidation state is most stable."))

q(85, "Chemical Bonding and Molecular Structure",
  p(r"The correct order of C–O bond length among CO, " + r"\(\mathrm{CO_3^{2-}}\)" + ", " + M("CO_2") + " is"),
  opts(r"\(\mathrm{CO &lt; CO_3^{2-} &lt; CO_2}\)", r"\(\mathrm{CO_3^{2-} &lt; CO_2 &lt; CO}\)", r"\(\mathrm{CO &lt; CO_2 &lt; CO_3^{2-}}\)", r"\(\mathrm{CO_2 &lt; CO_3^{2-} &lt; CO}\)"),
  ["C"],
  p(r"All these structures exhibit resonance and can be represented by resonating structures. The more is the single bond character, the more will be the bond length. Hence, the correct order is: \(\mathrm{CO &lt; CO_2 &lt; CO_3^{2-}}\)"))

q(86, "The p-Block Elements",
  p("Which one of the following orders correctly represents the increasing acid strengths of the given acids?"),
  opts(M("HOClO &lt; HOCl &lt; HOClO_3 &lt; HOClO_2"), M("HOClO_2 &lt; HOClO_3 &lt; HClO &lt; HOCl"),
       M("HOClO_3 &lt; HOClO_2 &lt; HOClO &lt; HOCl"), M("HOCl &lt; HOClO &lt; HOClO_2 &lt; HOClO_3")),
  ["D"],
  p(r"\(\mathrm{HOCl &lt; HOClO &lt; HOClO_2 &lt; HOClO_3}\) (oxidation number of Cl: +1, +3, +5, +7)",
    "As the oxidation number of the central atom increases, strength of acid also increases."))

q(87, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following on treatment with 50% aqueous sodium hydroxide yields the corresponding alcohol and acid?"),
  opts(M("C_6H_5CHO"), M("CH_3CH_2CH_2CHO"), M("CH_3-CO-CH_3"), M("C_6H_5CH_2CHO")),
  ["A"],
  p(r"Aldehydes containing no \(\alpha\)-hydrogen atom on warming with 50% NaOH or KOH undergo disproportionation i.e. self oxidation-reduction known as cannizzaro's reaction.",
    r"\(\mathrm{2C_6H_5CHO + NaOH \xrightarrow{50\%\ NaOH} C_6H_5COONa + C_6H_5CH_2OH}\)"))

q(88, "Haloalkanes and Haloarenes",
  p(r"For (i) \(\mathrm{I^-}\), (ii) \(\mathrm{Cl^-}\), (iii) \(\mathrm{Br^-}\), the increasing order of nucleophilicity would be"),
  opts(r"\(\mathrm{Cl^- &lt; Br^- &lt; I^-}\)", r"\(\mathrm{I^- &lt; Cl^- &lt; Br^-}\)", r"\(\mathrm{Br^- &lt; Cl^- &lt; I^-}\)", r"\(\mathrm{I^- &lt; Br^- &lt; Cl^-}\)"),
  ["A"],
  p(r"Nucleophilicity increases down the periodic table. \(\mathrm{I^- > Br^- > Cl^- > F^-}\)"))

q(89, "Equilibrium",
  p(r"Calculate the pOH of a solution at 25°C that contains \(1 \times 10^{-10}\) M of hydronium ions, i.e. \(\mathrm{H_3O^+}\)."),
  opts("4.000", "9.0000", "1.000", "7.000"),
  ["A"],
  p(r"Given \([\mathrm{H_3O^+}] = 1 \times 10^{-10}\) M at 25ºC, \([\mathrm{H_3O^+}][\mathrm{OH^-}] = 10^{-14}\)",
    r"\(\therefore [\mathrm{OH^-}] = \frac{10^{-14}}{10^{-10}} = 10^{-4}\)",
    r"Now, \([\mathrm{OH^-}] = 10^{-pOH} = 10^{-4}\), \(\therefore pOH = 4\)"))

at(10)

q(90, "Structure of Atom",
  p("Consider the following sets of quantum numbers:",
    "<table><tr><th></th><th>n</th><th>l</th><th>m</th><th>s</th></tr>"
    "<tr><td>(i)</td><td>3</td><td>0</td><td>0</td><td>+1/2</td></tr>"
    "<tr><td>(ii)</td><td>2</td><td>2</td><td>1</td><td>+1/2</td></tr>"
    "<tr><td>(iii)</td><td>4</td><td>3</td><td>−2</td><td>−1/2</td></tr>"
    "<tr><td>(iv)</td><td>1</td><td>0</td><td>−1</td><td>−1/2</td></tr>"
    "<tr><td>(v)</td><td>3</td><td>2</td><td>3</td><td>+1/2</td></tr></table>",
    "Which of the following sets of quantum number is not possible?"),
  opts("(i), (ii), (iii) and (iv)", "(ii), (iv) and (v)", "(i) and (iii)", "(ii), (iii) and (iv)"),
  ["B"],
  p(r"(ii) is not possible for any value of n because \(l\) varies from 0 to (n – 1) thus for n = 2, \(l\) can be only 0, 1, 2.",
    r"(iv) is not possible because for \(l = 0\), m = 0.",
    r"(v) is not possible because for \(l = 2\), m varies from −2 to +2."))

q(91, "Electrochemistry",
  p(r"The equilibrium constant of the reaction:",
    r"\(\mathrm{Cu_{(s)} + 2Ag^+_{(aq)} \longrightarrow Cu^{2+}_{(aq)} + 2Ag_{(s)}}\);",
    r"\(E^\circ = 0.46\) V at 298 K is"),
  opts(r"\(2.0 \times 10^{10}\)", r"\(4.0 \times 10^{10}\)", r"\(4.0 \times 10^{15}\)", r"\(2.4 \times 10^{10}\)"),
  ["C"],
  p(r"As \(E^\circ_{cell} = \frac{0.0591}{n}\log K_c\)",
    r"\(\therefore 0.46 = \frac{0.0591}{2}\log K_c\)",
    r"\(\therefore \log K_c = \frac{2 \times 0.46}{0.0591} = 15.57\)",
    r"or \(K_c\) = Antilog 15.57 = \(3.7 \times 10^{15} \approx 4 \times 10^{15}\)"))

q(92, "Biomolecules",
  p("Which one of the following polymers is prepared by condensation polymerisation?"),
  opts("Teflon", "Natural rubber", "Styrene", "Nylon-66"),
  ["D"],
  p(r"Copolymer of adipic acid (6C) and hexamethylene diamine (6C).",
    r"\(\mathrm{n\,HOOC(CH_2)_4COOH + n\,H_2N(CH_2)_6NH_2 \rightarrow [-CO-(CH_2)_4-CO-NH-(CH_2)_6-NH-]_n}\) (Nylon 66)",
    "It has high tenacity and elasticity. It is resistant to abrasion and not affected by sea water. It is used for reinforcement of rubber tyres, manufacture of parachute, safety belts, carpets and fabrics."),
  note="Syllabus: Polymers (listed under Biomolecules).")

q(93, "Hydrocarbons",
  p("The order of decreasing reactivity towards an electrophilic reagent, for the following would be",
    "(i) benzene (ii) toluene (iii) chlorobenzene (iv) phenol"),
  opts("(ii) > (iv) > (i) > (iii)", "(iv) > (iii) > (ii) > (i)", "(iv) > (ii) > (i) > (iii)", "(i) > (ii) > (iii) > (iv)"),
  ["C"],
  p(r"Electrophiles have high affinity for electrons. They attack at the site where electron-density is highest. Electron withdrawing substances increases the electron density. The electron withdrawing tendency decreases in the order: –OH > –CH<sub>3</sub> > –H > –Cl",
    r"Therefore, the correct order of reactivity towards electrophile is \(\mathrm{C_6H_5OH > C_6H_5CH_3 > C_6H_6 > C_6H_5Cl}\)"))

q(94, "The p-Block Elements",
  p("Which of the following anions is present in the chain structure of silicates?"),
  opts(r"\(\mathrm{(Si_2O_5^{2-})_n}\)", r"\(\mathrm{(SiO_3^{2-})_n}\)", r"\(\mathrm{SiO_4^{4-}}\)", r"\(\mathrm{Si_2O_7^{6-}}\)"),
  ["B"],
  p(r"\(\mathrm{(SiO_3^{2-})_n}\). Two oxygen atoms per \(\mathrm{SiO_4}\) tetrahedron are shared giving polymeric anion chains.",
    r"Example: Spodumene \(\mathrm{LiAl(SiO_3)_2}\), Diposide \(\mathrm{CaMg(SiO_3)_2}\)."))

q(95, "Some Basic Concepts of Chemistry",
  p("An element, X has the following isotopic composition:",
    r"\(^{200}\mathrm{X}\): 90% &nbsp;&nbsp; \(^{199}\mathrm{X}\): 8.0% &nbsp;&nbsp; \(^{202}\mathrm{X}\): 2.0%",
    "The weighted average atomic mass of the naturally occuring element X is closest to"),
  opts("201 amu", "202 amu", "199 amu", "200 amu"),
  ["D"],
  p(r"Average isotopic mass of X = \(\frac{200 \times 90 + 199 \times 8 + 202 \times 2}{90 + 8 + 2} = \frac{18000 + 1592 + 404}{100} = \frac{19996}{100} = 199.96\) amu"),
  note="The printed working has a typo (1892 for 1592); the sum 19996 and the answer 199.96 amu are correct.")

q(96, "Chemical Bonding and Molecular Structure",
  p("The fraction of total volume occupied by the atoms present in a simple cube is"),
  opts(r"\(\frac{\pi}{3\sqrt{2}}\)", r"\(\frac{\pi}{4\sqrt{2}}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)"),
  ["D"],
  p(r"Number of atoms per unit cell = 1. Atoms touch each other along edges. Hence \(r = \frac{a}{2}\) (r = radius of atom and a = edge length)",
    r"Therefore % fraction = \(\frac{\frac{4}{3}\pi r^3}{(2r)^3} = \frac{\pi}{6} = 0.52\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus).")

q(97, "Alcohols, Phenols and Ethers",
  p("In the reaction:",
    r"\(\mathrm{CH_3-CH(CH_3)-CH_2-O-CH_2-CH_3 + HI \xrightarrow{Heated}}\)",
    "Which of the following compounds will be formed?"),
  opts(r"\(\mathrm{CH_3-CH(CH_3)-CH_3 + CH_3CH_2OH}\)", r"\(\mathrm{CH_3-CH(CH_3)-CH_2OH + CH_3CH_3}\)",
       r"\(\mathrm{CH_3-CH(CH_3)-CH_2OH + CH_3-CH_2-I}\)", r"\(\mathrm{CH_3-CH(CH_3)-CH_2-I + CH_3CH_2OH}\)"),
  ["C"],
  p("In the cleavage of mixed ethers with two different alkyl groups, the alcohol and alkyl iodide that form depend on the nature of alkyl group. When primary or secondary alkyl groups are present, it is the lower alkyl group that forms alkyl iodide therefore",
    r"\(\mathrm{CH_3-CH(CH_3)-CH_2-O-CH_2-CH_3 + HI \xrightarrow{\Delta} CH_3-CH(CH_3)-CH_2OH + CH_3CH_2I}\)"))

q(98, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product formed in Aldol condensation is"),
  opts("a beta-hydroxy aldehyde or a beta-hydroxy ketone", "an alpha-hydroxy aldehyde or ketone",
       "an alpha, beta unsaturated ester", "a beta-hydroxy acid"),
  ["A"],
  p(r"Aldehydes and ketones having at least one \(\alpha\)-hydrogen atom in presence of dilute alkali give \(\beta\)-hydroxy aldehyde or \(\beta\)-hydroxy ketone",
    r"\(\mathrm{CH_3CHO + CH_3CHO \xrightarrow{dil.NaOH} CH_3-CH(OH)-CH_2-CHO \xrightarrow[-H_2O]{\Delta} CH_3-CH=CH-CHO}\)",
    "(Aldol, then Crotonaldehyde)"))

q(99, "Redox Reactions",
  p(r"The number of moles of " + M("KMnO_4") + " that will be needed to react with one mole of sulphite ion in acidic solution is"),
  opts("4/5", "2/5", "1", "3/5"),
  ["B"],
  p(r"The balance chemical equation is:",
    r"\(\mathrm{2MnO_4^- + 6H^+ + 5SO_3^{--} \longrightarrow 2Mn^{++} + 5SO_4^{--} + 3H_2O}\)",
    r"From the equation it is clear that moles of \(\mathrm{MnO_4^-}\) require to oxidise 5 moles of \(\mathrm{SO_3^{--}}\) are 2. Moles of \(\mathrm{MnO_4^-}\) require to oxidise 1 mole of \(\mathrm{SO_3^{--}}\) are 2/5."))

q(100, "The d- and f-Block Elements",
  p("Identify the incorrect statement among the following:"),
  opts("Lanthanoid contraction is the accumulation of successive shrinkages.",
       "As a result of lanthanoid contraction, the properties of 4d series of the transition elements have no similarities with the 5d series of elements.",
       "Shielding power of 4f electrons is quite weak.",
       "There is a decrease in the radii of the atoms or ions as one proceeds from La to Lu."),
  ["B"],
  p("There is a steady decrease in the radii as the atomic number of the lanthanide elements increases. For every additional proton added in nucleus the corresponding electron goes to 4f subshell. The shape of f-orbitals is very much diffused and they have poor shielding effect. The effective nuclear charge increases which causes the contraction in the size of electron charge cloud. This contraction in size is quite regular and known as Lanthanoid contraction.",
    "Since the change in the ionic radii in the lanthanide series is very small, thus their chemical properties are similar."))

paper.save()
