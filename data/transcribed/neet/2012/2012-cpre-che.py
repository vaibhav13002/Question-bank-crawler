"""AIPMT 2012 Preliminary (1 April 2012, code D), Chemistry (Q151 - Q200 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cpre-che")
q, img, at = paper.q, paper.img, paper.at

MET = "Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)"
SURF = "Syllabus: Surface Chemistry (not in the NEET 2026 syllabus)"
POLY = "Syllabus: Polymers (not in the NEET 2026 syllabus)"

at(42)

q(151, "The d- and f-Block Elements",
  p(r"Aluminium is extracted from alumina (\(\mathrm{Al_2O_3}\)) by electrolysis of a molten mixture of :"),
  opts(r"\(\mathrm{Al_2O_3 + HF + NaAlF_4}\)", r"\(\mathrm{Al_2O_3 + CaF_2 + NaAlF_4}\)",
       r"\(\mathrm{Al_2O_3 + Na_3AlF_6 + CaF_2}\)", r"\(\mathrm{Al_2O_3 + KF + Na_3AlF_6}\)"),
  ["C"],
  p(r"\(\mathrm{Na_3AlF_6}\), \(\mathrm{CaF_2}\) increase conductance and decrease M.P. of \(\mathrm{Al_2O_3}\)."),
  note=MET)

q(152, "Equilibrium",
  p(r"pH of a saturated solution of \(\mathrm{Ba(OH)_2}\) is 12. The value of solubility product (\(K_{sp}\)) of \(\mathrm{Ba(OH)_2}\) is :"),
  opts(r"\(3.3 \times 10^{-7}\)", r"\(5.0 \times 10^{-7}\)", r"\(4.0 \times 10^{-6}\)", r"\(5.0 \times 10^{-6}\)"),
  ["B"],
  p(r"\(\mathrm{Ba(OH)_2 \rightleftharpoons Ba^{2+} + 2OH^-}\) (solubility s, 2s)",
    r"\([\mathrm{OH^-}] = 10^{-2}\), so \(2s = 10^{-2}\) and \(s = \frac{10^{-2}}{2}\)",
    r"\(K_{sp} = 4s^3 = 4 \times \left(\frac{10^{-2}}{2}\right)^3 = 5 \times 10^{-7}\)"))

q(153, "Redox Reactions",
  p(r"When \(\mathrm{Cl_2}\) gas reacts with hot and concentrated sodium hydroxide solution, the oxidation number of chlorine changes from :"),
  opts(r"Zero to +1 and zero to \(-5\)", r"Zero to \(-1\) and zero to +5", r"Zero to \(-1\) and zero to +3", r"Zero to +1 and zero to \(-3\)"),
  ["B"],
  p(r"\(\mathrm{Cl_2 + OH^- \longrightarrow NaCl + NaClO_3}\)",
    "Oxidation number of Cl: 0 in Cl<sub>2</sub>, −1 in NaCl, +5 in NaClO<sub>3</sub>."))

q(154, "Structure of Atom",
  p(r"Maximum number of electrons in a subshell with \(l = 3\) and \(n = 4\) is :"),
  opts("14", "16", "10", "12"),
  ["A"],
  p(r"\((n = 4, \ell = 3) \Rightarrow\) 4f subshell",
    r"So, total number of electrons in the subshell = \(2(2\ell + 1) = 2(2 \times 3 + 1) = 14\) electrons."))

at(43)

q(155, "Coordination Compounds",
  p("Which one of the following is an outer orbital complex and exhibits paramagnetic behaviour ?"),
  opts(r"\(\mathrm{[Ni(NH_3)_6]^{2+}}\)", r"\(\mathrm{[Zn(NH_3)_6]^{2+}}\)", r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)"),
  ["A"],
  p(r"\(\mathrm{[Ni(NH_3)_6]^{2+}}\)",
    r"\(\mathrm{Ni^{2+}} = 3d^8\), according to CFT \(t_{2g}^{2,2,2}\, e_g^{1,1}\),",
    r"therefore, hybridisation is \(sp^3d^2\) and the complex is paramagnetic."))

q(156, "Chemical Kinetics",
  p(r"In a reaction, A + B \(\rightarrow\) Product, rate is doubled when the concentration of B is doubled, and rate increases by a factor of 8 when the concentrations of both the reactants (A and B) are doubled, rate law for the reaction can be written as :"),
  opts(r"Rate = k[A][B]<sup>2</sup>", r"Rate = k[A]<sup>2</sup>[B]<sup>2</sup>", "Rate = k[A] [B]", r"Rate = k[A]<sup>2</sup>[B]"),
  ["D"],
  p("<table><tr><th>[A]</th><th>[B]</th><th>Rate</th></tr><tr><td>x</td><td>y</td><td>R<sub>1</sub></td></tr><tr><td>x</td><td>2y</td><td>2R<sub>1</sub></td></tr><tr><td>2x</td><td>2y</td><td>8R<sub>1</sub></td></tr></table>",
    "That means order of reaction with respect to B is 1 and with respect to A is 2.",
    "Hence, Rate = k[A]<sup>2</sup>[B]<sup>1</sup>"))

q(157, "Thermodynamics",
  p(r"In which of the following reactions, standard reaction entropy change (\(\Delta S^\circ\)) is positive and standard Gibb's energy change (\(\Delta G^\circ\)) decreases sharply with increasing temperature ?"),
  opts(r"C graphite + \(\frac{1}{2}\mathrm{O_2(g)} \rightarrow \mathrm{CO(g)}\)", r"\(\mathrm{CO(g)} + \frac{1}{2}\mathrm{O_2(g)} \rightarrow \mathrm{CO_2(g)}\)",
       r"\(\mathrm{Mg(s)} + \frac{1}{2}\mathrm{O_2(g)} \rightarrow \mathrm{MgO(s)}\)", r"\(\frac{1}{2}\)C graphite + \(\frac{1}{2}\mathrm{O_2(g)} \rightarrow \frac{1}{2}\mathrm{CO_2(g)}\)"),
  ["A"],
  p(r"In the first reaction C(gr.) + \(\frac{1}{2}\mathrm{O_2(g)} \rightarrow \mathrm{CO(g)}\), \(\Delta S^\circ\) = +ve",
    r"therefore \(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\) means that the value of \(\Delta G\) decreases on increasing temperature."))

q(158, "The d- and f-Block Elements",
  p("Which one of the following is a mineral of iron ?"),
  opts("Malachite", "Cassiterite", "Pyrolusite", "Magnetite"),
  ["D"],
  p(r"\(\mathrm{Fe_3O_4} \Rightarrow\) Magnetite"),
  note=MET)

q(159, "Chemical Kinetics",
  p("In Freundlich Adsorption isotherm, the value of 1/n is :"),
  opts("between 0 and 1 in all cases", "between 2 and 4 in all cases", "1 in case of physical adsorption", "1 in case of chemisorption"),
  ["A"],
  p(r"\(\frac{x}{M} = KP^{1/n} \Rightarrow 0 \le \frac{1}{n} \le 1\)"),
  note=SURF)

at(44)

q(160, "Equilibrium",
  p("Equimolar solutions of the following substances were prepared separately. Which one of these will record the highest pH value ?"),
  opts(r"\(\mathrm{BaCl_2}\)", r"\(\mathrm{AlCl_3}\)", "LiCl", r"\(\mathrm{BeCl_2}\)"),
  ["A"],
  p(r"(\(\mathrm{AlCl_3}\), LiCl and \(\mathrm{BeCl_2}\)) all these solutions are acidic due to cationic hydrolysis, whereas \(\mathrm{BaCl_2}\) is a salt of a strong base and a strong acid."))

q(161, "Some Basic Concepts of Chemistry",
  p(r"50 mL of each gas A and of gas B takes 150 and 200 seconds respectively for effusing through a pin hole under the similar condition. If molecular mass of gas B is 36, the molecular mass of gas A will be :"),
  opts("96", "128", "32", "64"),
  ["C"],
  p(r"\(\frac{V_A}{t_A} \Big/ \frac{V_B}{t_B} = \sqrt{\frac{M_B}{M_A}}\)",
    r"\(\Rightarrow \frac{200}{150} = \sqrt{\frac{36}{M_A}} \Rightarrow \frac{4}{3} = \sqrt{\frac{36}{M_A}}\)",
    r"\(\Rightarrow \frac{16}{9} = \frac{36}{M_A} \Rightarrow M_A = \frac{81}{4} = 20.25\)",
    "So, the most approximate answer is 32."),
  status="NEEDS_REVIEW", note="Doubtful: with tA = 150 s and tB = 200 s gas A is lighter, M_A = 36 x 9/16 = 20.25, which is no option; Resonance picks the nearest (32). If the times were swapped M_A = 64 (option 4). Check the official paper.")

q(162, "Structure of Atom",
  p(r"The correct set of four quantum numbers for the valence electron of rubidium atom (Z = 37) is :"),
  opts(r"5, 1, +1/2", r"6, 0, 0, +1/2", r"5, 0, 0, +1/2", r"5, 1, 0, +1/2"),
  ["C"],
  p(r"Electronic configuration = [Kr] \(5s^1\)",
    r"Set of quantum numbers \(\Rightarrow n = 5\), \(\ell = 0\), \(m = 0\), \(s = 1/2\)"))

q(163, "Redox Reactions",
  p("In which of the following compounds, nitrogen exhibits highest oxidation state ?"),
  opts(r"\(\mathrm{N_2H_4}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{N_3H}\)", r"\(\mathrm{NH_2OH}\)"),
  ["C"],
  p("<table><tr><th>Compound</th><th>Oxidation number of nitrogen</th></tr><tr><td>N<sub>2</sub>H<sub>4</sub></td><td>−2</td></tr><tr><td>NH<sub>3</sub></td><td>−3</td></tr><tr><td>N<sub>3</sub>H</td><td>−1/3</td></tr><tr><td>NH<sub>2</sub>OH</td><td>−1</td></tr></table>"))

at(45)

q(164, "Aldehydes, Ketones and Carboxylic Acids",
  p("Predict the product in the given reaction.",
    img(164, 45, (200, 140, 450, 265), "3-chlorobenzaldehyde treated with 50% KOH")),
  opts(img(164, 45, (188, 305, 560, 405), "option 1: 3-chlorobenzyl alcohol and 3-chlorophenylacetate (ring-CH2COO-)"),
       img(164, 45, (620, 305, 930, 405), "option 2: 3-hydroxybenzyl alcohol and resorcinol-type dihydroxybenzene (1,3-dihydroxybenzene)"),
       img(164, 45, (188, 455, 560, 555), "option 3: 3-chlorobenzyl alcohol and 3-chlorobenzoate"),
       img(164, 45, (620, 455, 930, 560), "option 4: 3-hydroxybenzyl alcohol and 3-hydroxybenzoate")),
  ["C"],
  p("Cannizzaro reaction",
    img(164, 45, (210, 660, 680, 840), "3-chlorobenzaldehyde with 50% KOH gives 3-chlorobenzoate and 3-chlorobenzyl alcohol")))

q(165, "Aldehydes, Ketones and Carboxylic Acids",
  p("Acetone is treated with excess of ethanol in the presence of hydrochloric acid. The product obtained is :"),
  opts(r"\(\mathrm{CH_3CH_2CH_2COCH_3}\)", r"\(\mathrm{CH_3CH_2CH_2COCH_2CH_2CH_3}\)",
       r"\(\mathrm{(CH_3)_2C(OH)(OC_2H_5)}\)", r"\(\mathrm{(CH_3)_2C(OC_2H_5)_2}\)"),
  ["D"],
  p(img(165, 45, (150, 1165, 740, 1350), "acetone with C2H5OH gives the hemiacetal CH3-C(OC2H5)(OH)-CH3, which with C2H5OH gives the acetal CH3-C(OC2H5)2-CH3")))

at(46)

q(166, "Chemical Bonding and Molecular Structure",
  p("A metal crystallizes with a face-centered cubic lattice. The edge of the unit cell is 408 pm. The diameter of the metal atom is:"),
  opts("288 pm", "408 pm", "144 pm", "204 pm"),
  ["A"],
  p(r"For CCP, \(\sqrt{2}\,a = 4R\)",
    r"\(\frac{\sqrt{2} \times 408}{2} = 2R\) (2R = Diameter)",
    "Diameter = 288.5 pm"))

q(167, "Biomolecules",
  p("Which one of the following, statements is incorrect about enzyme catalysis ?"),
  opts("Enzymes are mostly proteinous in nature", "Enzyme action is specific",
       "Enzymes are denaturated by ultraviolet rays and at high temperature", "Enzymes are least reactive at optimum temperature"),
  ["D"],
  p("Enzymes are most reactive at optimum temperature."))

q(168, "Chemical Kinetics",
  p(r"In a zero- order reaction for every \(10^\circ\) rise of temperature, the rate is doubled. If the temperature is increased from \(10^\circ\)C to \(100^\circ\)C, the rate of the reaction will become :"),
  opts("256 times", "512 times", "64 times", "128 times"),
  ["B"],
  p(r"\(\frac{r_{100^\circ C}}{r_{10^\circ C}} = 2^{\left(\frac{100-10}{10}\right)} = 2^9 = 512\)"))

q(169, "Biomolecules",
  p(r"Deficiency of vitamin \(\mathrm{B_1}\) causes the disease"),
  opts("Convulsions", "Beri-Beri", "Cheilosis", "Sterility"),
  ["B"],
  p("Beri-Beri."))

q(170, "Hydrocarbons",
  p("Among the following compounds the one that is most reactive towards electrophilic nitration is :"),
  opts("Benzoic Acid", "Nitrobenzene", "Toluene", "Benzene"),
  ["C"],
  p("Electrophilic rate order: toluene > benzene > benzoic acid > nitrobenzene.",
    "Toluene is most reactive."))

at(47)

q(171, "Equilibrium",
  p("Buffer solutions have constant acidity and alkalinity because :"),
  opts(r"these give unionised acid or base on reaction with added acid or alkali.",
       "acids and alkalies in these solution are shielded from attack by other ions.",
       r"they have large excess of \(\mathrm{H^+}\) or \(\mathrm{OH^-}\) ions",
       "they have fixed value of pH."),
  ["A"],
  p(r"On adding a small amount of acid (\(\mathrm{H^+}\)) and base (\(\mathrm{OH^-}\)), weak acid or weak base will be formed respectively."))

q(172, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct order of decreasing acid strength of trichloroacetic acid (A), trifluoroacetic acid (B), acetic acid (C) and formic acid (D) is :"),
  opts("B > A > D > C", "B > D > C > A", "A > B > C > D", "A > C > B > D"),
  ["A"],
  p(r"\(\mathrm{CF_3{-}COOH > CCl_3{-}COOH > HCOOH > CH_3COOH}\) (\(K_a\) order)"))

q(173, "Biomolecules",
  p("Which one of the following sets of monosaccharides forms sucrose ?"),
  opts(r"\(\alpha\)-D-Galactopyranose and \(\alpha\)-D-Glucopyranose", r"\(\alpha\)-D-Glucopyranose and \(\beta\)-D-fructofuranose",
       r"\(\beta\)-D-Glucopyranose and \(\alpha\)-D-fructofuranose", r"\(\alpha\)-D-Glucopyranose and \(\beta\)-D-fructopyranose"),
  ["B"],
  p(r"Sucrose is a disaccharide of \(\alpha\)-D-Glucopyranose and \(\beta\)-D-fructofuranose."))

q(174, "Thermodynamics",
  p(r"The enthalpy of fusion of water is 1.435 kcal/mol. The molar entropy change for the melting of ice at \(0^\circ\)C is :"),
  opts("10.52 cal / (mol K)", "21.04 cal / (mol K)", "5.260 cal / (mol K)", "0.526 cal / (mol K)"),
  ["C"],
  p(r"\(\Delta S = \frac{\Delta H}{T} = \frac{1.435 \times 10^3}{273} = 5.260\) cal/mol-K"))

q(175, "Chemical Bonding and Molecular Structure",
  p("Which one of the following pairs is isostructural (i.e. having the same shape and hybridization) ?"),
  opts(r"\(\mathrm{BCl_3}\) and \(\mathrm{BrCl_3}\)", r"\(\mathrm{NH_3}\) and \(\mathrm{NO_3^-}\)", r"\(\mathrm{NF_3}\) and \(\mathrm{BF_3}\)", r"\(\mathrm{BF_4^-}\) and \(\mathrm{NH_4^+}\)"),
  ["D"],
  p(r"\(\mathrm{BF_4^-}\): hybridisation \(sp^3\), tetrahedral structure.",
    r"\(\mathrm{NH_4^+}\): hybridisation \(sp^3\), tetrahedral structure."))

q(176, "Chemical Bonding and Molecular Structure",
  p("Bond order of 1.5 is shown by :"),
  opts(r"\(\mathrm{O_2^+}\)", r"\(\mathrm{O_2^-}\)", r"\(\mathrm{O_2^{2-}}\)", r"\(\mathrm{O_2}\)"),
  ["B"],
  p("<table><tr><th>Species</th><th>Bond order</th></tr><tr><td>O<sub>2</sub><sup>+</sup></td><td>2.5</td></tr><tr><td>O<sub>2</sub><sup>−</sup></td><td>1.5</td></tr><tr><td>O<sub>2</sub><sup>2−</sup></td><td>1</td></tr><tr><td>O<sub>2</sub></td><td>2</td></tr></table>"))

at(48)

q(177, "Biomolecules",
  p("Which one of the following is not a condensation polymer ?"),
  opts("Melamine", "Glyptal", "Dacron", "Neoprene"),
  ["D"],
  p("Neoprene is an addition polymer of isoprene (chloroprene)."),
  note=POLY)

q(178, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the following sequence of reactions",
    r"\(\mathrm{CH_3{-}Br \xrightarrow{KCN} A \xrightarrow{H_3O^+} B \xrightarrow[ether]{LiAlH_4} C}\), the end product (C) is :"),
  opts("Acetone", "Methane", "Acetaldehyde", "Ethyl alcohol"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}Br \xrightarrow{KCN} CH_3{-}CN \xrightarrow{H_3O^+} CH_3{-}COOH \xrightarrow{LiAlH_4} CH_3{-}CH_2{-}OH}\)",
    "A = CH<sub>3</sub>−CN, B = CH<sub>3</sub>−COOH, C = ethyl alcohol."))

q(179, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which nomenclature is not according to IUPAC system ?"),
  opts(r"\(\mathrm{Br{-}CH_2{-}CH{=}CH_2}\), 1–Bromo–prop–2–ene",
       img(179, 48, (186, 695, 790, 810), "option 2: CH3-CH2-C(CH3)(Br)-CH2-CH(CH3)CH3, 4-Bromo, 2, 4-di-methylhexane"),
       img(179, 48, (186, 850, 660, 925), "option 3: CH3-CH(CH3)-CH(phenyl)-CH2-CH3, 2-Methyl-3-phenylpentane"),
       img(179, 48, (186, 955, 700, 1030), "option 4: CH3-CO-CH2-CH2-CH2COOH, 5-oxohexanoic acid")),
  ["A"],
  p(r"\(\mathrm{Br{-}\overset{3}{C}H_2{-}\overset{2}{C}H{=}\overset{1}{C}H_2}\)",
    "The correct name is 3-Bromoprop-1-ene."))

q(180, "Chemical Bonding and Molecular Structure",
  p("The number of octahedral void(s) per atom present in a cubic close-packed structure is :"),
  opts("1", "3", "2", "4"),
  ["A"],
  p("Number of octahedral voids in ccp is equal to the effective number of atoms.",
    "In ccp, the effective number of atoms is 4, so there are 4 octahedral voids.",
    "So, 1 octahedral void per atom."))

at(49)

q(181, "The d- and f-Block Elements",
  p("In the extraction of copper from its sulphide ore, the metal is finally obtained by the reduction of cuprous oxide with :"),
  opts(r"Copper (I) sulphide (\(\mathrm{Cu_2S}\))", r"Sulphur dioxide (\(\mathrm{SO_2}\))", "Iron sulphide (FeS)", "Carbon monoxide (CO)"),
  ["A"],
  p(r"\(\mathrm{2Cu_2O + Cu_2S \longrightarrow 6Cu + SO_2(g)}\)"),
  note=MET)

q(182, "The d- and f-Block Elements",
  p("Identify the alloy containing a non-metal as a constituent in it."),
  opts("Invar", "Steel", "Bell metal", "Bronze"),
  ["B"],
  p("Steel always has a few % of carbon."),
  note=MET)

q(183, "Redox Reactions",
  p("A mixture of potassium chlorate, oxalic acid and sulphuric acid is heated. During the reaction which element undergoes maximum change in the oxidation number ?"),
  opts("S", "H", "Cl", "C"),
  ["C"],
  p(r"\(\mathrm{KClO_3 + H_2C_2O_4 + H_2SO_4 \longrightarrow K_2SO_4 + KCl + CO_2 + H_2O}\)",
    "Maximum change in oxidation number is observed in Cl (+5 to −1)."))

q(184, "Classification of Elements and Periodicity in Properties",
  p(r"Which one of the alkali metals, forms only, the normal oxide, \(\mathrm{M_2O}\) on heating in air ?"),
  opts("Rb", "K", "Li", "Na"),
  ["C"],
  p(r"\(\mathrm{2Li + \frac{1}{2}O_2 \longrightarrow Li_2O}\)"))

q(185, "Classification of Elements and Periodicity in Properties",
  p("The ease of adsorption of the hydrated alkali metal ions on an ion-exchange resins follows the order :"),
  opts(r"\(\mathrm{Li^+ \lt K^+ \lt Na^+ \lt Rb^+}\)", r"\(\mathrm{Rb^+ \lt K^+ \lt Na^+ \lt Li^+}\)",
       r"\(\mathrm{K^+ \lt Na^+ \lt Rb^+ \lt Li^+}\)", r"\(\mathrm{Na^+ \lt Li^+ \lt K^+ \lt Rb^+}\)"),
  ["B"],
  p(r"\(\mathrm{Rb^+ \lt K^+ \lt Na^+ \lt Li^+}\)."),
  status="NEEDS_REVIEW", note="Doubtful: by hydrated-ion size the ease of adsorption is Li+ < Na+ < K+ < Rb+, which is no option; Resonance prints (2). Check the official CBSE key.")

q(186, "The p-Block Elements",
  p(r"Which one of the following statements regarding photochemical smog is <b>not</b> correct ?"),
  opts("Carbon monoxide does not play any role in photochemical smog formation", "Photochemical smog is an oxidising agent in character",
       "Photochemical smog is formed through photochemical reaction involving solar energy.", "Photochemical smog does not cause irritation in eyes and throat."),
  ["D"],
  p("Photochemical smog causes irritation in nose, eyes and throat."),
  note="Syllabus: Environmental Chemistry (not in the NEET 2026 syllabus)")

at(50)

q(187, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{CH_3CHO}\) and \(\mathrm{C_6H_5CH_2CHO}\) can be distinguished chemically by :"),
  opts("Benedict test", "Iodoform test", r"Tollen's reagent test", "Fehling solution test"),
  ["B"],
  p(r"\(\mathrm{CH_3{-}CH{=}O}\) gives Iodoform test but \(\mathrm{C_6H_5CH_2CH{=}O}\) does not give Iodoform test."))

q(188, "The d- and f-Block Elements",
  p(r"Which of the statements is <b>not</b> true ?"),
  opts(r"On passing \(\mathrm{H_2S}\) through acidified \(\mathrm{K_2Cr_2O_7}\) solution, a milky colour is observed",
       r"\(\mathrm{Na_2Cr_2O_7}\) is preferred over \(\mathrm{K_2Cr_2O_7}\) in volumetric analysis",
       r"\(\mathrm{K_2Cr_2O_7}\) solution in acidic medium is orange",
       r"\(\mathrm{K_2Cr_2O_7}\) solution becomes yellow on increasing the pH beyond 7"),
  ["B"],
  p(r"\(\mathrm{Na_2Cr_2O_7}\) is hygroscopic."))

q(189, "Thermodynamics",
  p(r"Standard enthalpy of vapourisation \(\Delta_{vap}H^\circ\) for water at \(100^\circ\)C is 40.66 kJ mol<sup>−1</sup>. The internal energy of vaporisation of water at \(100^\circ\)C (in kJ mol<sup>−1</sup>) is :",
    "(Assume water vapour to behave like an ideal gas)."),
  opts("+ 37.56", "− 43.76", "+ 43.76", "+ 40.66"),
  ["A"],
  p(r"\(\Delta H = \Delta E + \Delta n(g)RT\)",
    r"\(40.66 \times 1000 = \Delta E + (1) \times 8.314 \times 373\)",
    r"\(\Delta E = 37.56\) kJ mol<sup>−1</sup>"))

q(190, "Classification of Elements and Periodicity in Properties",
  p(r"Identify the <b>wrong</b> statement in the following :"),
  opts("Amongst isoelectronic species, smaller the positive charge on the cation, smaller is the ionic radius.",
       "Amongst isoelectronic species, greater the negative charge on the anion, larger is the ionic radius.",
       "Atomic radius of the elements increases as one moves down the first group of the periodic table.",
       r"Atomic radius of the elements decreases as one moves across from left to right in the 2<sup>nd</sup> period of the periodic table."),
  ["A"],
  p("As the positive charge increases on a metal cation, the radius decreases."))

q(191, "The p-Block Elements",
  p("Which of the following statements is not valid for oxoacids of phosphorus ?"),
  opts("Orthophosphoric acid is used in the manufacture of triple superphosphate", "Hypophosphorous acid is a diprotic acid",
       "All oxoacids contain tetrahedral four coordinated phosphorus", r"All oxoacids contain atleast one P=O unit and one P–OH group"),
  ["B"],
  p(img(191, 50, (150, 1350, 262, 1475), "structure of hypophosphorous acid: P with two H atoms, one =O and one OH"),
    r"Hypophosphorous acid (\(\mathrm{H_3PO_2}\)) is a monobasic acid."))

at(51)

q(192, "Solutions",
  p("The protecting power of lyophilic colloidal sol is expressed in terms of :"),
  opts("Coagulation value", "Gold number", "Critical miscelle concentration", "Oxidation number"),
  ["B"],
  p("By definition it is gold number."),
  note=SURF)

q(193, "The p-Block Elements",
  p("Sulphur trioxide can be obtained by which of the following reaction :"),
  opts(r"\(\mathrm{CaSO_4 + C \xrightarrow{\Delta}}\)", r"\(\mathrm{Fe_2(SO_4)_3 \xrightarrow{\Delta}}\)",
       r"\(\mathrm{S + H_2SO_4 \xrightarrow{\Delta}}\)", r"\(\mathrm{H_2SO_4 + PCl_5 \xrightarrow{\Delta}}\)"),
  ["B"],
  p(r"\(\mathrm{Fe_2(SO_4)_3 \xrightarrow{\Delta} Fe_2O_3 + SO_3}\)"))

q(194, "Solutions",
  p(r"\(P_A\) and \(P_B\) are the vapour pressure of pure liquid components, A and B, respectively of an ideal binary solution. If \(X_A\) represents the mole fraction of component A, the total pressure of the solution will be."),
  opts(r"\(P_A + X_A(P_B - P_A)\)", r"\(P_A + X_A(P_A - P_B)\)", r"\(P_B + X_A(P_B - P_A)\)", r"\(P_B + X_A(P_A - P_B)\)"),
  ["D"],
  p(r"\(P = P_AX_A + P_BX_B = P_AX_A + P_B(1 - X_A) = P_AX_A + P_B - P_BX_A\)",
    r"\(\Rightarrow P_B + X_A(P_A - P_B)\)"))

q(195, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following acids does not exhibit optical isomerism ?"),
  opts("Maleic acid", r"\(\alpha\)-amino acids", "Lactic acid", "Tartaric acid"),
  ["A"],
  p(img(195, 51, (150, 1005, 380, 1130), "maleic acid: HOOC-CH=CH-COOH with the two COOH groups on the same side (cis)"),
    "It shows geometrical isomerism but does not show optical isomerism."))

q(196, "Chemical Bonding and Molecular Structure",
  p("Which of the following species contains three bond pairs and one lone pair around the central atom ?"),
  opts(r"\(\mathrm{H_2O}\)", r"\(\mathrm{BF_3}\)", r"\(\mathrm{NH_2^-}\)", r"\(\mathrm{PCl_3}\)"),
  ["D"],
  p(img(196, 51, (290, 1310, 430, 1395), "Lewis structure of PCl3: phosphorus with one lone pair bonded to three chlorine atoms")))

at(52)

q(197, "Electrochemistry",
  p(r"Limiting molar conductivity of \(\mathrm{NH_4OH}\) (i.e. \(\Lambda_m^0(\mathrm{NH_4OH})\)) is equal to :"),
  opts(r"\(\Lambda_m^0(\mathrm{NH_4Cl}) + \Lambda_m^0(\mathrm{NaCl}) - \Lambda_m^0(\mathrm{NaOH})\)",
       r"\(\Lambda_m^0(\mathrm{NaOH}) + \Lambda_m^0(\mathrm{NaCl}) - \Lambda_m^0(\mathrm{NH_4Cl})\)",
       r"\(\Lambda_m^0(\mathrm{NH_4OH}) + \Lambda_m^0(\mathrm{NH_4Cl}) - \Lambda_m^0(\mathrm{HCl})\)",
       r"\(\Lambda_m^0(\mathrm{NH_4Cl}) + \Lambda_m^0(\mathrm{NaOH}) - \Lambda_m^0(\mathrm{NaCl})\)"),
  ["D"],
  p(r"\(\Lambda^o_{m(\mathrm{NH_4OH})} = \Lambda^o_{m(\mathrm{NH_4Cl})} + \Lambda^o_{m(\mathrm{NaOH})} - \Lambda^o_{m(\mathrm{NaCl})}\)"))

q(198, "Chemical Bonding and Molecular Structure",
  p("The pair of species with the same bond order is :"),
  opts(r"\(\mathrm{O_2^{2-}}\), \(\mathrm{B_2}\)", r"\(\mathrm{O_2^+}\), \(\mathrm{NO^+}\)", "NO, CO", r"\(\mathrm{N_2}\), \(\mathrm{O_2}\)"),
  ["A"],
  p(r"Both \(\mathrm{O_2^{2-}}\) and \(\mathrm{B_2}\) have bond order equal to 1."))

q(199, "Biomolecules",
  p("Which of the following statements is false ?"),
  opts("Artificial silk is derived from cellulose.", "Nylon-66 is an example of elastomer.",
       "The repeat unit in natural rubber is isoprene.", "Both starch and cellulose are polymers of glucose."),
  ["B"],
  p("Nylon-66 is an example of fibres."),
  note=POLY)

q(200, "Hydrocarbons",
  p("In the following reaction :",
    img(200, 52, (380, 915, 890, 1050), "3,3-dimethylbut-1-ene, (CH3)3C-CH=CH2, treated with H2O/H+ to give A (major product) and B (minor product)"),
    "The major product is :"),
  opts(img(200, 52, (190, 1135, 420, 1255), "option 1: (CH3)2C(OH)-CH(CH3)-CH3, 2,3-dimethylbutan-2-ol"),
       img(200, 52, (620, 1135, 850, 1255), "option 2: HOCH2-C(CH3)2-CH2-CH3"),
       img(200, 52, (190, 1295, 420, 1420), "option 3: (CH3)3C-CH(OH)-CH3, 3,3-dimethylbutan-2-ol"),
       img(200, 52, (620, 1295, 850, 1420), "option 4: (CH3)3C-CH2-CH2OH")),
  ["A"],
  p(img(200, 53, (150, 160, 790, 450), "protonation of the alkene gives a secondary carbocation; water attack gives the minor product 3,3-dimethylbutan-2-ol; a 1,2-methyl shift gives a tertiary carbocation, and water attack gives the major product 2,3-dimethylbutan-2-ol")))

paper.save()
