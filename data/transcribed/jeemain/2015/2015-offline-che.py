"""4 Apr 2015 (offline, Code A) Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-offline-che")
q, img, at = paper.q, paper.img, paper.at

at(17)

q(31, "Some Basic Concepts of Chemistry",
  p(r"The molecular formula of a commercial resin used for exchanging ions in water softening is \(\mathrm{C_8H_7SO_3Na}\) (Mol. Wt. 206). What would be the maximum uptake of \(\mathrm{Ca^{2+}}\) ions by the resin when expressed in mole per gram resin ?"),
  opts(r"\(\dfrac{1}{103}\)", r"\(\dfrac{1}{206}\)", r"\(\dfrac{2}{309}\)", r"\(\dfrac{1}{412}\)"),
  ["D"],
  p(r"\(\mathrm{2C_8H_7SO_3Na + Ca^{2+} \rightarrow (C_8H_7SO_3)_2Ca + 2Na^+}\)",
    "from stoichiometry of the reaction",
    r"2 mole i.e. \((206 \times 2)\) g of \(\mathrm{C_8H_7SO_3Na}\) (resin) changes 1 mole of \(\mathrm{Ca^{2+}}\)",
    r"i.e. 412 g of resin exchanges 1 mole of \(\mathrm{Ca^{2+}}\)",
    r"\(\therefore\) 1 g of resin exchanges \(\dfrac{1}{412}\) mole of \(\mathrm{Ca^{2+}}\)",
    r"So, maximum uptake of \(\mathrm{Ca^{2+}}\) ions by the resin is \(\dfrac{1}{412}\) mole per gram resin."))

q(32, "The Solid State",
  p("Sodium metal crystallizes in a body centred cubic lattice with a unit cell edge of 4.29 &#197;. The radius of sodium atom is approximately :"),
  opts(r"1.86 &#197;", r"3.22 &#197;", r"5.72 &#197;", r"0.93 &#197;"),
  ["A"],
  p(r"For BCC crystal structure",
    r"\(\sqrt{3}\,a = 4r\) and \(a = 4.29\) &#197;",
    r"\(\therefore\ r = \dfrac{\sqrt{3}}{4}a = \dfrac{\sqrt{3}}{4} \times 4.29\ \text{&#197;} = 1.86\ \text{&#197;}\)",
    "So, radius of sodium atom is 1.86 &#197; approx."))

q(33, "Structure of Atom",
  p("Which of the following is the energy of a possible excited state of hydrogen ?"),
  opts("+ 13.6 eV", r"&#8211; 6.8 eV", r"&#8211; 3.4 eV", "+ 6.8 eV"),
  ["C"],
  p("For hydrogen atom,",
    r"Energy of \(n^{th}\) level \(= -\dfrac{13.6}{n^2}\) eV",
    r"For excited state, \(n = 2, 3, 4, \ldots\)",
    r"\(\therefore\) for \(n = 2\), Energy \(= -\dfrac{13.6}{2^2}\) eV \(= -3.4\) eV."))

q(34, "States of Matter",
  p("The intermolecular interaction that is dependent on the inverse cube of distance between the molecules is :"),
  opts("Ion &#8211; ion interaction", "Ion &#8211; dipole interaction", "London force", "Hydrogen bond"),
  ["B"],
  p(r"Ion-Ion interaction \(\propto \dfrac{1}{r^2}\)",
    r"Ion-Dipole interaction \(\propto \dfrac{1}{r^3}\)",
    r"London force \(\propto \dfrac{1}{r^7}\)",
    r"Hydrogen bond \(\propto \dfrac{1}{r^4}\)"),
  note="The source prints London force as 1/r^7 (it is 1/r^6); this does not change the answer.")

at(18)

q(35, "Equilibrium",
  p(r"The following reaction is performed at 298 K.",
    r"\(\mathrm{2NO(g) + O_2(g) \rightleftharpoons 2NO_2(g)}\)",
    r"The standard free energy of formation of NO(g) is 86.6 kJ/mol at 298 K. What is the standard free energy of formation of \(\mathrm{NO_2(g)}\) at 298 K? (\(K_p = 1.6 \times 10^{12}\))"),
  opts(r"\(R(298)\ln(1.6 \times 10^{12}) - 86600\)",
       r"\(86600 + R(298)\ln(1.6 \times 10^{12})\)",
       r"\(86600 - \dfrac{\ln(1.6 \times 10^{12})}{R(298)}\)",
       r"\(0.5[2 \times 86{,}600 - R(298)\ln(1.6 \times 10^{12})]\)"),
  ["D"],
  p(r"\(\Delta G^\circ_{rxn} = -RT \ln K_p\)",
    r"and \(\Delta G^\circ_{rxn} = 2\Delta G^\circ_{NO_2} - 2\Delta G^\circ_{NO} - \Delta G^\circ_{O_2}\)",
    r"\(\therefore\ 2\{\Delta G^\circ_{NO_2} - \Delta G^\circ_{NO}\} = -RT \ln K_p\) \(\{\Delta G^\circ_{O_2} = 0\}\)",
    r"or \(2\{\Delta G^\circ_{NO_2} - 86600\} = -R(298)\ln(1.6 \times 10^{12})\)",
    r"\(\Delta G^\circ_{NO_2} = 0.5[2 \times 86600 - R(298)\ln(1.6 \times 10^{12})]\)"))

q(36, "Solutions",
  p(r"The vapour pressure of acetone at 20&#176;C is 185 torr. When 1.2 g of a non-volatile substance was dissolved in 100 g of acetone at 20&#176;C, its vapour pressure was 183 torr. The molar mass (g \(\mathrm{mol^{-1}}\)) of the substance is :"),
  opts("32", "64", "128", "488"),
  ["B"],
  p(r"\(P^\circ = 185\) torr, \(P_S = 183\) torr",
    r"\(W_{solute} = 1.2\) g, \(W_{solvent} = 100\) g",
    r"\(MM_{solute} = ?\), \(MM_{solvent} = 58\) g/mol",
    r"\(\therefore\ \dfrac{P^\circ - P_S}{P_S} = \dfrac{W_{solute} \times MM_{solvent}}{W_{solvent} \times MM_{solute}}\)",
    r"\(\dfrac{185 - 183}{183} = \dfrac{1.2 \times 58}{100 \times MM_{solute}}\)",
    r"\(MM_{solute} = \dfrac{1.2 \times 58 \times 183}{2 \times 100} \approx 64\) g/mol."))

q(37, "Equilibrium",
  p(r"The standard Gibbs energy change at 300 K for the reaction \(\mathrm{2A \rightleftharpoons B + C}\) is 2494.2 J. At a given time, the composition of the reaction mixture is \([A] = \dfrac{1}{2}\), \([B] = 2\) and \([C] = \dfrac{1}{2}\). The reaction proceeds in the :",
    r"[R = 8.314 J/K/mol, e = 2.718]"),
  opts(r"Forward direction because \(Q \gt K_C\)",
       r"Reverse direction because \(Q \gt K_C\)",
       r"Forward direction because \(Q \lt K_C\)",
       r"Reverse direction because \(Q \lt K_C\)"),
  ["B"],
  p(r"\(\Delta G^\circ_{rxn} = -RT \ln K_{eqm.}\)",
    r"\(2494.2 = -8.314 \times 300 \times \ln(K_{eqm.})\)",
    r"\(\ln(K_{eqm.}) = -1\)",
    r"or \(K_{eqm.} = 2.718^{-1} = \dfrac{1}{2.718} \cong 0.37\)",
    r"and, \(Q = \dfrac{[B][C]}{[A]^2} = \dfrac{(2) \times \left(\dfrac{1}{2}\right)}{\left(\dfrac{1}{2}\right)^2} = 4\)",
    r"\(\therefore\ Q \gt K_{eqm.}\)",
    "i.e. reaction proceed in reverse direction"))

at(19)

q(38, "Electrochemistry",
  p(r"Two Faraday of electricity is passed through a solution of \(\mathrm{CuSO_4}\). The mass of copper deposited at the cathode is :",
    "(at. Mass of Cu = 63.5 amu)"),
  opts("0 g", "63.5", "2 g", "127 g"),
  ["B"],
  p(r"\(\mathrm{Cu^{2+} + 2e^- \rightarrow Cu}\)",
    r"So, \(\dfrac{n_{e^-}}{2} = \dfrac{n_{Cu}}{1}\)",
    r"and \(n_{e^-}\) = charge in Faraday = 2",
    r"\(\therefore\ \dfrac{2}{2} = \dfrac{W_{Cu}}{63.5}\)",
    r"\(W_{Cu} = 63.5\) g."))

q(39, "Chemical Kinetics",
  p(r"Higher order (&gt;3) reactions are rare due to :"),
  opts("Low probability of simultaneous collision of all the reacting species",
       "Increase in entropy and activation energy as more molecules are involved",
       "Shifting or equilibrium towards reactants due to elastic collisions",
       "Loss of active species on collision"),
  ["A"],
  p("Higher order (&gt;3) reactions are rare due to low probability of simultaneous collision of all the reacting species."))

q(40, "Surface Chemistry",
  p("3 g of activated charcoal was added to 50 mL of acetic acid solution (0.06N) in a flask. After an hour it was filtered and the strength of the filtrate was found to be 0.042 N. The amount of acetic acid adsorbed (per gram of charcoal) is :"),
  opts("18 mg", "36 mg", "42 mg", "54 mg"),
  ["A"],
  p("Valency factor of acetic acid is 1.",
    r"\(\therefore\) Normality = Molarity",
    r"Now, Initial mole of acetic acid \(= (0.06 \times 50) \times 10^{-3}\)",
    r"Final mole of acetic acid \(= (0.042 \times 50) \times 10^{-3}\)",
    r"\(\therefore\) mole of acetic acid adsorbed \(= (0.06 - 0.042) \times 50 \times 10^{-3} = 0.9 \times 10^{-3}\)",
    r"\(\therefore\) mass of acetic acid adsorbed \(= (0.9 \times 10^{-3} \times 60)\) g \(= 0.054\) g or 54 mg",
    r"\(\therefore\) mass of acetic acid adsorbed per gram \(= \dfrac{54}{3}\) mg \(= 18\) mg"))

at(20)

q(41, "Classification of Elements and Periodicity in Properties",
  p(r"The ionic radii (in &#197;) of \(\mathrm{N^{3-}}\), \(\mathrm{O^{2-}}\) and \(\mathrm{F^-}\) are respectively :"),
  opts("1.36, 1.40 and 1.71", "1.36, 1.71 and 1.40", "1.71, 1.40 and 1.36", "1.71, 1.36 and 1.40"),
  ["C"],
  p(r"<table><tr><th>Ion</th><th>\(\mathrm{N^{-3}}\)</th><th>\(\mathrm{O^{-2}}\)</th><th>\(\mathrm{F^-}\)</th></tr>"
    r"<tr><td>Atomic no.</td><td>7</td><td>8</td><td>9</td></tr>"
    r"<tr><td>No. of electrons</td><td>10</td><td>10</td><td>10</td></tr></table>",
    "Hence, these are isoelectronic.",
    "In isoelectronic series as atomic number increases, radius decreases.",
    "Order of radius is,",
    r"\(\mathrm{N^{-3} \gt O^{-2} \gt F^-}\)",
    r"1.71 &#197; &nbsp; 1.40 &#197; &nbsp; 1.36 &#197;"))

q(42, "General Principles and Processes of Isolation of Elements",
  p(r"In the context of the Hall &#8211; Heroult process for the extraction of Al, which of the following statement is <b>false</b> ?"),
  opts(r"CO and \(\mathrm{CO_2}\) are produced in this process",
       r"\(\mathrm{Al_2O_3}\) is mixed with \(\mathrm{CaF_2}\) which lowers the melting point of the mixture and brings conductivity",
       r"\(\mathrm{Al^{3+}}\) is reduced at the cathode to form Al",
       r"\(\mathrm{Na_3AlF_6}\) serves as the electrolyte"),
  ["D"],
  p("Hall &#8211; Heroult process,",
    r"Electrolyte : Fused \(\mathrm{Al_2O_3}\) mixed with \(\mathrm{Na_3AlF_6}\) and \(\mathrm{CaF_2}\)",
    r"Cathode : \(\mathrm{Al^{+3} + 3e^- \rightarrow Al}\)",
    r"Anode : \(\mathrm{O^{-2} + C \rightarrow CO\uparrow + 2e^-}\)",
    r"or, \(\mathrm{2O^{-2} + C \rightarrow CO_2\uparrow + 4e^-}\)",
    "Incorrect statement is,",
    r"\(\mathrm{Na_3AlF_6}\) serves as the electrolyte."))

q(43, "Hydrogen",
  p(r"From the following statements regarding \(\mathrm{H_2O_2}\), choose the incorrect <b>statement</b> :"),
  opts("It can act only as an oxidizing agent",
       "It decomposes on exposure to light",
       "It has to be stored in plastic or wax lined glass bottles in dark",
       "It has to be kept away from dust"),
  ["A"],
  p(r"\(\mathrm{H_2O_2}\) acts as both oxidising and reducing agent. In \(\mathrm{H_2O_2}\), &#8216;O&#8217; is present in its intermediate oxidation state."))

q(44, "The s-Block Elements",
  p("Which one of the following alkaline earth metal sulphates has its hydration enthalpy greater than its lattice enthalpy ?"),
  opts(r"\(\mathrm{CaSO_4}\)", r"\(\mathrm{BeSO_4}\)", r"\(\mathrm{BaSO_4}\)", r"\(\mathrm{SrSO_4}\)"),
  ["B"],
  p("Order of solubility in water,",
    r"\(\mathrm{BeSO_4 \gt CaSO_4 \gt SrSO_4 \gt BaSO_4}\)",
    "Hydration energy is inversely proportional to ionic size.",
    r"\(\mathrm{Be^{+2}}\) smaller in size hence, \(\mathrm{BeSO_4}\) has greater hydration enthalpy than its lattice enthalpy."))

at(21)

q(45, "The p-Block Elements",
  p("Which among the following is the most reactive?"),
  opts(r"\(\mathrm{Cl_2}\)", r"\(\mathrm{Br_2}\)", r"\(\mathrm{I_2}\)", "ICl"),
  ["D"],
  p("ICl is an interhalogen compound. Interhalogen compounds are more reactive than constituent halogens because bond present in interhalogen is polar while bond present in pure halogen is non-polar."))

q(46, "Surface Chemistry",
  p("Match the catalysts to the correct processes :",
    r"<table><tr><th>Catalyst</th><th>Process</th></tr>"
    r"<tr><td>(A) \(\mathrm{TiCl_3}\)</td><td>(i) Wacker process</td></tr>"
    r"<tr><td>(B) \(\mathrm{PdCl_2}\)</td><td>(ii) Ziegler &#8211; Natta Polymerization</td></tr>"
    r"<tr><td>(C) \(\mathrm{CuCl_2}\)</td><td>(iii) Contact process</td></tr>"
    r"<tr><td>(D) \(\mathrm{V_2O_5}\)</td><td>(iv) Deacon's process</td></tr></table>"),
  opts("(A) &#8211; (iii), (B) &#8211; (ii), (C) &#8211; (iv), (D) &#8211; (i)",
       "(A) &#8211; (ii), (B) &#8211; (i), (C) &#8211; (iv), (D) &#8211; (iii)",
       "(A) &#8211; (ii), (B) &#8211; (iii), (C) &#8211; (iv), (D) &#8211; (i)",
       "(A) &#8211; (iii), (B) &#8211; (i), (C) &#8211; (ii), (D) &#8211; (iv)"),
  ["B"],
  p(r"\(\mathrm{TiCl_3 \longrightarrow}\) Ziegler &#8211; Natta polymerization",
    r"\(\mathrm{PdCl_2 \longrightarrow}\) Wacker process",
    r"\(\mathrm{CuCl_2 \longrightarrow}\) Deacon's process",
    r"\(\mathrm{V_2O_5 \longrightarrow}\) Contact process",
    "(A) &#8211; (ii), (B) &#8211; (i), (C) &#8211; (iv), (D) &#8211; (iii)"))

q(47, "The p-Block Elements",
  p("Which one has the highest boiling point?"),
  opts("He", "Ne", "Kr", "Xe"),
  ["D"],
  p("Order of boiling point is -",
    "He &lt; Ne &lt; Kr &lt; Xe",
    "Here, boiling point depends on strength of intermolecular bond. As the size increases London attraction force increases",
    "Boiling point &prop; molecular weight &prop; Vander Waal's force of Attraction"))

q(48, "Coordination Compounds",
  p(r"The number of geometric isomers that can exist for square planar \(\mathrm{[Pt\,(Cl)\,(py)\,(NH_3)\,(NH_2OH)]^+}\) is - (py = pyridine) :"),
  opts("2", "3", "4", "6"),
  ["B"],
  p(r"\(\mathrm{[Pt\,(Cl)\,(py)\,(NH_3)\,(NH_2OH)]^+}\)",
    "General form is Mabcd.",
    "Geometric isomers are -",
    img(48, 22, (185, 140, 600, 275),
        "Three square planar arrangements of M with ligands a, b, c, d at the corners. In the first, a is next to b and d is next to c; in the second a is next to c with d and b below; in the third a is next to c with b and d below, each drawn with dashed square outlines"),
    "Total geometric isomers = 3"))

at(22)

q(49, "The d- and f-Block Elements",
  p(r"The color of \(\mathrm{KMnO_4}\) is due to :"),
  opts(r"M \(\rightarrow\) L Charge transfer transition", "d &#8211; d transition",
       r"L \(\rightarrow\) M charge transfer transition", r"\(\sigma\) &#8211; \(\sigma^*\) transition"),
  ["C"],
  p(r"\(\mathrm{K^+}\): Colourless; \(\mathrm{MnO_4^-}\): Coloured",
    r"Cause of colour in \(\mathrm{MnO_4^-}\) is charge transfer from &#8216;O&#8217; to &#8216;Mn&#8217;.",
    r"Ligand (L) \(\longrightarrow\) Metal (M) charge transfer transition"))

q(50, "The p-Block Elements",
  p("<b>Assertion :</b> Nitrogen and Oxygen are the main components in the atmosphere but these do not react to form oxides of nitrogen.",
    "<b>Reason :</b> The reaction between nitrogen and oxygen requires high temperature."),
  opts("Both assertion and reason are correct, and the reason is the correct explanation for the assertion",
       "Both assertion and reason are correct, but the reason is not the correct explanation for the assertion",
       "The assertion is incorrect, but the reason is correct",
       "Both the assertion and reason are incorrect"),
  ["A"],
  p(r"Both \(\mathrm{N_2}\) and \(\mathrm{O_2}\) are less reactive at ordinary conditions. The reaction between nitrogen and oxygen requires high temperature."))

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Carius method of estimation of halogens, 250 mg of an organic compound gave 141 mg of AgBr. The percentage of bromine in the compound is :",
    "(at. mass Ag = 108; Br = 80)"),
  opts("24", "36", "48", "60"),
  ["A"],
  p(r"\(\%\) of Br \(= \dfrac{80}{188} \times \dfrac{\text{Weight of AgBr}}{\text{Weight of O.S.}} \times 100\)",
    r"\(= \dfrac{80}{188} \times \dfrac{141}{250} \times 100\)",
    r"\(= 24\%\)"))

q(52, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following compounds will exhibit geometrical isomerism?"),
  opts("1 &#8211; Phenyl &#8211; 2 - butene", "3 &#8211; Phenyl &#8211; 1 - butene",
       "2 &#8211; Phenyl &#8211; 1 - butene", "1, 1 &#8211; Diphenyl &#8211; 1 - propane"),
  ["A"],
  p(img(52, 23, (180, 290, 600, 825),
        "Structures of the four options with their geometrical isomerism: (1) 1-Phenyl-2-butene, CH3-CH=CH-CH2-Ph, geometrical isomerism shown; (2) 3-Phenyl-1-butene, CH3-CH(Ph)-CH=CH2, not shown; (3) 2-Phenyl-1-butene, CH3-CH2-C(Ph)=CH2, not shown; (4) 1,1-Diphenyl-1-propane written as CH3CH2-C(H)(Ph)(Ph), not shown"),
    "<b>Conditions :</b>",
    "Two different groups or atoms attached with double bonded carbon atom.",
    r"For a double bond carbon bearing groups a and b, a \(\neq\) b is required."))

at(23)

q(53, "Hydrocarbons",
  p("Which compound would give 5&#8211;Keto&#8211;2&#8211;methyl hexanal upon ozonolysis ?"),
  opts(img(53, 23, (185, 1160, 350, 1275),
           "Cyclopentene ring with a methyl group on each of the two double-bonded carbons "),
       img(53, 23, (380, 1160, 535, 1285),
           "Cyclopentene ring with a methyl group on the upper double-bonded carbon and another methyl on the ring carbon at the lower right, away from the double bond"),
       img(53, 23, (185, 1295, 345, 1430),
           "Cyclopentene ring with a methyl group on the upper double-bonded carbon and H3C on the ring carbon at the bottom left"),
       img(53, 23, (380, 1295, 545, 1415),
           "Cyclopentene ring with a methyl group on the top carbon of the double bond and H3C on the ring carbon next to the other double-bonded carbon at the upper left")),
  ["B"],
  p("5 &#8211; Keto &#8211; 2- methyl Hexanal",
    "In ozonolysis alkene undergo oxidation to form carbonyl compounds",
    img(53, 23, (700, 455, 1115, 595),
        "Retrozonolysis: 5-keto-2-methylhexanal (a six-carbon chain numbered 1 to 6 with CHO at C1, CH3 on C2, a C=O at C5 and CH3 at C6) is joined by a retrozonolysis arrow to a cyclopentene ring bearing two methyl groups")))

q(54, "Haloalkanes and Haloarenes",
  p("The synthesis of alkyl fluorides is best accomplished by :"),
  opts("Free radical fluorination", "Sandmeyer's reaction", "Finkelstein reaction", "Swarts reaction"),
  ["D"],
  p("The synthesis of alkyl fluoride is best accomplished by Swarts Reaction :",
    r"\(\mathrm{R - X \xrightarrow{AgF,\,HgF_2} R - F}\) (X = Cl, Br, I)",
    "When alkyl halide react with heavy metal fluoride then alkyl fluoride is prepared. Direct fluorination is not possible."))

at(24)

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the following sequence of reactions,",
    r"Toluene \(\xrightarrow{KMnO_4}\) A \(\xrightarrow{SOCl_2}\) B \(\xrightarrow[BaSO_4]{H_2/Pd}\) C,",
    "The product C is :"),
  opts(r"\(\mathrm{C_6H_5COOH}\)", r"\(\mathrm{C_6H_5CH_3}\)", r"\(\mathrm{C_6H_5CH_2OH}\)", r"\(\mathrm{C_6H_5CHO}\)"),
  ["D"],
  p(img(55, 24, (130, 563, 610, 830),
        "Toluene with KMnO4 (side chain oxidation) gives benzoic acid (benzene ring with COOH); with SOCl2 (loss of SO2 and HCl) gives benzoyl chloride (COCl); with H2/Pd-BaSO4 (Rosenmund's reduction, restricted reduction) gives benzaldehyde (CHO)")))

q(56, "Amines",
  p("In the reaction",
    img(56, 24, (180, 900, 600, 1040),
        "Reaction scheme: p-toluidine (benzene ring with NH2 at the top and CH3 at the bottom) with NaNO2/HCl at 0-5 degrees C gives D; D with CuCN/KCN and heat gives E + N2"),
    "the product E is :"),
  opts(img(56, 24, (185, 1070, 340, 1215), "Benzene ring with COOH at the top and CH3 at the bottom (p-toluic acid)"),
       img(56, 24, (185, 1215, 480, 1295), "Two benzene rings joined by a single bond (biphenyl) with CH3 at each far end (4,4'-dimethylbiphenyl)"),
       img(56, 24, (185, 1290, 340, 1430), "Benzene ring with CN at the top and CH3 at the bottom (p-tolunitrile)"),
       img(56, 24, (700, 105, 830, 215), "Benzene ring with CH3 at the top (toluene)")),
  ["C"],
  p(img(56, 24, (695, 390, 1125, 880),
        "p-Toluidine (NH2 on top, CH3 at bottom) with NaNO2 + HCl at 0 to 5 degrees C (diazotization) gives the diazonium chloride (N2+ Cl-); with CuCN/KCN and heat (Sandmeyer reaction) this gives p-tolunitrile (CN on top, CH3 at bottom) + N2 + CuCl")))

q(57, "Polymers",
  p("Which polymer is used in the manufacture of paints and lacquers?"),
  opts("Bakelite", "Glyptal", "Polypropene", "Poly vinyl chloride"),
  ["B"],
  p("Glyptal is used in manufacturing of paints and Lacquers",
    img(57, 24, (630, 1160, 1125, 1400),
        "Phthalic acid (benzene ring with two adjacent COOH groups) plus ethylene glycol, H-O-CH2-CH2-O-H, on polymerisation gives glyptal, a polymer with repeating unit -C(=O)-C6H4-C(=O)-O-CH2-CH2-O- (n times)")))

at(25)

q(58, "Biomolecules",
  p("Which of the vitamins given below is water soluble?"),
  opts("Vitamin C", "Vitamin D", "Vitamin E", "Vitamin K"),
  ["A"],
  p("Vitamin-C is water &#8211; soluble &amp; it is continuously secrete through urine and that is why continuous supply of vitamin C is necessary"))

q(59, "Chemistry in Everyday Life",
  p("Which of the following compounds is not an antacid?"),
  opts("Aluminium hydroxide", "Cimetidine", "Phenelzine", "Ranitidine"),
  ["C"],
  p("(1) Aluminium Hydroxide &#8211; Antacid",
    "(2) Cimetidine &#8211; Antacid",
    "(3) Phenelzine &#8211; Sedative",
    "(4) Ranitidine &#8211; Antacid",
    "&there4; Ans. is (3) Phenelzine"))

q(60, "The d- and f-Block Elements",
  p("Which of the following compounds is not colored yellow ?"),
  opts(r"\(\mathrm{Zn_2[Fe(CN)_6]}\)", r"\(\mathrm{K_3[Co(NO_2)_6]}\)",
       r"\(\mathrm{(NH_4)_3\,[As\,(Mo_3\,O_{10})_4]}\)", r"\(\mathrm{BaCrO_4}\)"),
  ["A"],
  p(r"\(\mathrm{Zn_2\,[Fe\,(CN)_6] \longrightarrow}\) White",
    r"\(\mathrm{K_3\,[Co\,(NO_2)_6] \longrightarrow}\) Yellow",
    r"\(\mathrm{(NH_4)_3\,[As\,(Mo_3O_{10})_4] \longrightarrow}\) Yellow",
    r"\(\mathrm{BaCrO_4 \longrightarrow}\) Yellow"))

paper.save()
