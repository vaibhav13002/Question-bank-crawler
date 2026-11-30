"""6 Apr 2014 (offline, Code F), Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-offline-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Solutions",
  p(r"Consider separate solutions of 0.500 M \(\mathrm{C_2H_5OH(aq)}\), 0.100 M \(\mathrm{Mg_3(PO_4)_2(aq)}\), 0.250 M KBr(aq) and 0.125 M \(\mathrm{Na_3PO_4(aq)}\) at 25\(^\circ\)C. Which statement is <strong>true</strong> about these solutions, assuming all salts to be strong electrolytes ?"),
  opts(r"0.100 M \(\mathrm{Mg_3(PO_4)_2(aq)}\) has the highest osmotic pressure",
       r"0.125 M \(\mathrm{Na_3PO_4(aq)}\) has the highest osmotic pressure",
       r"0.500 M \(\mathrm{C_2H_5OH(aq)}\) has the highest osmotic pressure.",
       "They all have the same osmotic pressure"),
  ["D"],
  p(r"\(\because\ \alpha = 100\%\)",
    r"\(\therefore\ i\) = no. of particles given by an electrolyte",
    r"0.500 M \(\mathrm{C_2H_5OH}\)(aq.) ; \(i = 1\)",
    r"0.100 M \(\mathrm{Mg_3(PO_4)_2}\)(aq.) ; \(i = 5\)",
    r"0.250 M KBr(aq.) ; \(i = 2\)",
    r"0.125 M \(\mathrm{Na_3PO_4}\)(aq.) ; \(i = 4\)",
    r"According to the formula of osmotic pressure, \(\pi \propto (i \times C)\)",
    r"\(\pi_{(\mathrm{C_2H_5OH})} \propto 1 \times 0.5\)",
    r"\(\pi_{(\mathrm{Mg_3(PO_4)_2})} \propto 5 \times 0.1\)",
    r"\(\pi_{(\mathrm{KBr})} \propto 2 \times 0.25\)",
    r"\(\pi_{(\mathrm{Na_3PO_4})} \propto 4 \times 0.125\)",
    "All have the same osmotic pressure"))

q(2, "Biomolecules",
  p("Which one of the following bases is <strong>not</strong> present in DNA ?"),
  opts("Adenine", "Cytosine", "Thymine", "Quinoline"),
  ["D"],
  p("D.N.A contain four bases", "Adenine", "Guanine", "Cytosine", "Thymine",
    "So that quinoline is not present in D.N.A."))

q(3, "Amines",
  p(r"Considering the basic strength of amines in aqueous solution, which one has the smallest \(\mathrm{pK_b}\) value ?"),
  opts(r"\(\mathrm{CH_3NH_2}\)", r"\(\mathrm{(CH_3)_3N}\)", r"\(\mathrm{C_6H_5NH_2}\)", r"\(\mathrm{(CH_3)_2NH}\)"),
  ["D"],
  p("In aqueous solution",
    r"If alkyl group (R) = \(\mathrm{CH_3}\) then basic strength order is",
    r"2\(^\circ\)amine &gt; 1\(^\circ\)amine &gt; 3\(^\circ\)amine &gt; Aniline",
    r"\(\mathrm{(CH_3)_2NH \gt CH_3NH_2 \gt (CH_3)_3N \gt C_6H_5NH_2}\)",
    r"basic strength \(\uparrow\ K_b \uparrow\ \mathrm{p}K_b \downarrow\)",
    r"so that \(\mathrm{(CH_3)_2NH}\) has the smallest \(\mathrm{pK_b}\)"))

at(2)

q(4, "General Principles and Processes of Isolation of Elements",
  p("The metal that cannot be obtained by electrolysis of an aqueous solution of its salts is"),
  opts("Ca", "Cu", "Cr", "Ag"),
  ["A"],
  p("Highly electropositive metals can not be obtained by electrolysis of an aqueous solution of its salt.",
    "Ca is an s-block metal which is highly electropositive."))

q(5, "Amines",
  p("On heating an aliphatic primary amine with chloroform and ethanolic potassium hydroxide, the organic compound formed is:"),
  opts("an alkane diol", "an alkyl cyanide", "an alkyl isocyanide", "an alkanol"),
  ["C"],
  p("Carbylamine reaction [isocyanide test]",
    r"\(\mathrm{R-NH_2 + CHCl_3 \xrightarrow{\text{Ethanolic KOH}} R-N \equiv C + KCl + H_2O}\)",
    "(R–N≡C is an alkyl isocyanide, with a pungent smell)"))

q(6, "Equilibrium",
  p(r"For the reaction \(\mathrm{SO_{2(g)} + \frac{1}{2}O_2(g) \rightleftharpoons SO_{3(g)}}\) if \(K_P = K_C(RT)^x\) where the symbols have usual meaning then the value of x is: (assuming ideality)"),
  opts(r"\(-\frac{1}{2}\)", r"\(\frac{1}{2}\)", r"\(1\)", r"\(-1\)"),
  ["A"],
  p(r"\(\mathrm{SO_2(g) + \frac{1}{2}O_2(g) \rightleftharpoons SO_3(g)}\)",
    r"\(\Delta n = \Sigma\) moles of products \(- \Sigma\) moles of reactants \(= (1) - \left(1 + \frac{1}{2}\right) = -\frac{1}{2}\)",
    r"We know that, \(K_P = K_C(RT)^{\Delta n}\)",
    r"\(\therefore\ \Delta n = -\frac{1}{2} = x\)"))

at(3)

q(7, "Electrochemistry",
  p("Given below are the half-cell reactions :",
    r"\(\mathrm{Mn^{2+} + 2e^- \rightarrow Mn;\ E^\circ = -1.18\ V}\)",
    r"\(\mathrm{2(Mn^{3+} + e^- \rightarrow Mn^{2+});\ E^\circ = +1.51\ V}\)",
    r"The \(E^\circ\) for \(\mathrm{3Mn^{2+} \rightarrow Mn + 2Mn^{3+}}\) will be :"),
  opts(r"\(-2.69\) V; the reaction will occur", r"\(-0.33\) V; the reaction will not occur",
       r"\(-0.33\) V; the reaction will occur", r"\(-2.69\) V; the reaction will not occur"),
  ["D"],
  p("Reaction at cathode :",
    r"\(\mathrm{Mn^{+2} + 2e^- \rightarrow Mn}\)  \(E^\circ_{red.} = -1.18\) V",
    "Reaction at anode :",
    r"\(\mathrm{2Mn^{+2} \rightarrow 2Mn^{+3} + 2e^-}\)  \(E^\circ_{red.} = 1.51\) V",
    "Overall reaction",
    r"\(\mathrm{3Mn^{+2} \rightarrow 2Mn^{+3} + Mn}\)",
    r"\(E^\circ = E^\circ_{cathode} - E^\circ_{anode} = -1.18 - 1.51 = -2.69\) V",
    r"Since the value of \(E^\circ\) is negative therefore the reaction will not occur."))

q(8, "States of Matter",
  p("If Z is a compressibility factor, Van der Waals equation at low pressure can be written as :"),
  opts(r"\(Z = 1 - \frac{a}{VRT}\)", r"\(Z = 1 - \frac{Pb}{RT}\)", r"\(Z = 1 + \frac{Pb}{RT}\)", r"\(Z = 1 + \frac{RT}{Pb}\)"),
  ["A"],
  p("We know that,",
    r"\(\left(P + \frac{a}{V^2}\right)(V - b) = RT\)",
    r"At low pressure \(V \gg b\) or \(V - b \simeq V\)",
    r"\(\left(P + \frac{a}{V^2}\right)V = RT\)",
    r"\(PV + \frac{a}{V} = RT\)",
    r"\(PV = RT - \frac{a}{V}\)",
    r"\(\frac{PV}{RT} = 1 - \frac{a}{VRT}\)  \(\left[Z = 1 - \frac{a}{VRT}\right]\)"))

at(4)

q(9, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the reaction \(\mathrm{CH_3COOH \xrightarrow{LiAlH_4} A \xrightarrow{PCl_5} B \xrightarrow{Alc.KOH} C}\) the product C is -"),
  opts("Acetylene", "Ethylene", "Acetyl chloride", "Acetaldehyde"),
  ["B"],
  p(r"\(\mathrm{CH_3COOH \xrightarrow[Reduction]{LiAlH_4} CH_3{-}CH_2{-}OH \xrightarrow{PCl_5} CH_3{-}CH_2{-}Cl \xrightarrow[\beta\text{-elimination}]{Alc.\ KOH} CH_2{=}CH_2}\)",
    "Ethylene"))

q(10, "The p-Block Elements",
  p("Among the following oxoacids, the correct decreasing order of acid strength is -"),
  opts(r"\(\mathrm{HClO_4 \gt HOCl \gt HClO_2 \gt HClO_3}\)", r"\(\mathrm{HClO_4 \gt HClO_3 \gt HClO_2 \gt HOCl}\)",
       r"\(\mathrm{HClO_2 \gt HClO_4 \gt HClO_3 \gt HOCl}\)", r"\(\mathrm{HOCl \gt HClO_2 \gt HClO_3 \gt HClO_4}\)"),
  ["B"],
  p(r"General form of an oxyacid is \(\mathrm{(HO)_mZO_n}\)",
    "m = basicity", "Z = central atom", "n = no. of remaining O-atoms",
    "As value of n increases, acidic strength also increases.",
    r"\(\mathrm{HClO_4 \gt HClO_3 \gt HClO_2 \gt HOCl}\) (n = 3, n = 2, n = 1, n = 0)"))

q(11, "Some Basic Concepts of Chemistry",
  p("The ratio of masses of oxygen and nitrogen in a particular gaseous mixture is 1 : 4. The ratio of number of their molecule is -"),
  opts("7 : 32", "1 : 8", "3 : 16", "1 : 4"),
  ["A"],
  p(r"Let mass of \(\mathrm{O_2}\) = x g, \(\mathrm{N_2}\) = 4x g",
    r"No. of moles of \(\mathrm{O_2} = \frac{x}{32}\)",
    r"No. of moles of \(\mathrm{N_2} = \frac{4x}{28}\)",
    r"\(\therefore\) no. of molecules of \(\mathrm{O_2} = \frac{x}{32}N_A\)",
    r"no. of molecules of \(\mathrm{N_2} = \frac{4x}{28}N_A\)",
    r"\(\therefore\) Ratio of number of molecules of \(\mathrm{O_2}\) and \(\mathrm{N_2} = \dfrac{\frac{xN_A}{32}}{\frac{4xN_A}{28}} = \dfrac{7}{32}\)"))

q(12, "The p-Block Elements",
  p("Which one of the following properties is not shown by NO ?"),
  opts("It is a neutral oxide", "It combines with oxygen to form nitrogen dioxide", r"It's bond order is 2.5",
       "It is diamagnetic in gaseous state"),
  ["D"],
  p(r"NO is paramagnetic in gaseous state because it has one unpaired \(\mathrm{e^-}\).",
    r"\(\mathrm{:\dot{N}=\ddot{O}:}\)"))

at(5)

q(13, "General Principles and Processes of Isolation of Elements",
  p("Which series of reactions correctly represents chemical relations related to iron and its compound ?"),
  opts(r"\(\mathrm{Fe \xrightarrow{O_2,\ heat} FeO \xrightarrow{dil.H_2SO_4} FeSO_4 \xrightarrow{heat} Fe}\)",
       r"\(\mathrm{Fe \xrightarrow{Cl_2,\ heat} FeCl_3 \xrightarrow{heat,\ air} FeCl_2 \xrightarrow{Zn} Fe}\)",
       r"\(\mathrm{Fe \xrightarrow{O_2,\ heat} Fe_3O_4 \xrightarrow{CO,\ 600^\circ C} FeO \xrightarrow{CO,\ 700^\circ C} Fe}\)",
       r"\(\mathrm{Fe \xrightarrow{dil.H_2SO_4} FeSO_4 \xrightarrow{H_2SO_4,\ O_2} Fe_2(SO_4)_3 \xrightarrow{heat} Fe}\)"),
  ["C"],
  p(r"\(\mathrm{Fe \xrightarrow{O_2,\ heat} \underset{(FeO + Fe_2O_3)}{Fe_3O_4} \xrightarrow[600^\circ C]{CO,\ (R.A.)} FeO \xrightarrow[700^\circ C]{CO,\ (R.A.)} Fe}\)",
    "CO acts as reducing agent in this reaction."))

q(14, "Chemical Bonding and Molecular Structure",
  p(r"For which of the following molecule significant \(\mu \neq 0\) ?",
    img(14, 5, (670, 285, 1010, 615),
        "Four para-disubstituted benzene rings: (a) 1,4-dichlorobenzene with Cl at top and bottom, (b) 1,4-dicyanobenzene with CN at top and bottom, (c) 1,4-dihydroxybenzene with OH at top and bottom, (d) 1,4-dimercaptobenzene with SH at top and bottom")),
  opts("(a) and (b)", "Only (c)", "(c) and (d)", "Only (a)"),
  ["C"],
  p(r"In (c) and (d) a net dipole moment is present, \(\mu \neq 0\) (about the O-atoms and about the S-atoms the shape is angular / not planar)."))

at(6)

q(15, "The Solid State",
  p(r"CsCl crystallises in body centred cubic lattice. If 'a' is its edge length then which of the following expressions is correct ?"),
  opts(r"\(r_{Cs^+} + r_{Cl^-} = \frac{3a}{2}\)", r"\(r_{Cs^+} + r_{Cl^-} = \frac{\sqrt{3}}{2}a\)",
       r"\(r_{Cs^+} + r_{Cl^-} = \sqrt{3}a\)", r"\(r_{Cs^+} + r_{Cl^-} = 3a\)"),
  ["B"],
  p(img(15, 6, (180, 780, 550, 1020),
        "Body-centred cubic unit cell of CsCl of edge a: Cl- (open circles) at the eight corners and Cs+ (filled circle) at the centre, with the body diagonal of length root 3 a drawn through the centre; key: filled circle Cs, open circle Cl"),
    r"\(r_{Cl^-} + 2r_{Cs^+} + r_{Cl^-} = \sqrt{3}a\)",
    r"\(\therefore\ r_{Cs^+} + r_{Cl^-} = \frac{\sqrt{3}\,a}{2}\)"))

q(16, "Polymers",
  p("Which one is classified as a condensation polymer ?"),
  opts("Neoprene", "Teflon", "Acrylonitrile", "Dacron"),
  ["D"],
  p("Removal of small molecule like \\(\\mathrm{H_2O}\\) during polymerisation is known as condensation polymer.",
    r"\(\mathrm{n\,HO{-}CH_2{-}CH_2{-}OH}\) (ethylene glycol) \(+\ \mathrm{n\,HOOC{-}C_6H_4{-}COOH}\) (terephthalic acid) \(\xrightarrow{-H_2O}\) \(\mathrm{[{-}O{-}CH_2{-}CH_2{-}O{-}CO{-}C_6H_4{-}CO{-}]_n}\), Dacron [Terelene]"))

q(17, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"For the estimation of nitrogen, 1.4 g of an organic compound was digested by Kjeldhal method and the evolved ammonia was absorbed in 60 mL of \(\frac{M}{10}\) sulphuric acid. The unreacted acid required 20 mL of \(\frac{M}{10}\) sodium hydroxide for complete neutralization. The percentage of nitrogen in the compound is -"),
  opts(r"10%", r"3%", r"5%", r"6%"),
  ["A"],
  p(r"\(\%N = \frac{1.4 \times N \times V}{W}\)",
    r"N \(\rightarrow\) Normality of Acid; \(N \times V\) = equivalent of acid consumed for \(\mathrm{NH_3}\)",
    r"\(N = n \times M = 2 \times \frac{1}{10}\), where n \(\rightarrow\) basicity of acid, n = 2",
    r"eq. of acid \(= 60 \times \frac{1}{10} \times 2 = 12\)",
    r"excess eq. of acid \(\equiv\) eq. of NaOH \(= 20 \times \frac{1}{10} = 2\)",
    r"eq. of acid used \(= 12 - 2 = 10\)",
    r"\(\because\ \%N = \frac{1.4 \times 10}{1.4} = 10\%\)"))

at(7)

q(18, "Thermodynamics",
  p(r"For complete combustion of ethanol, \(\mathrm{C_2H_5OH}(l) + 3O_2(g) \rightarrow 2CO_2(g) + 3H_2O(l)\), the amount of heat produced as measured in bomb calorimeter, is 1364.47 kJ \(\mathrm{mol^{-1}}\) at 25\(^\circ\)C. Assuming ideality the Enthalpy of combustion, \(\Delta_cH\), for the reaction will be : (R = 8.314 kJ \(\mathrm{mol^{-1}}\))"),
  opts(r"\(-1361.95\) kJ \(\mathrm{mol^{-1}}\)", r"\(-1460.50\) kJ \(\mathrm{mol^{-1}}\)",
       r"\(-1350.50\) kJ \(\mathrm{mol^{-1}}\)", r"\(-1366.95\) kJ \(\mathrm{mol^{-1}}\)"),
  ["D"],
  p(r"\(\mathrm{C_2H_5OH}(\ell) + 3O_2(g) \rightarrow 2CO_2(g) + 3H_2O(\ell)\)",
    r"\(\Delta H = \Delta E + \Delta nRT\)",
    r"\(\Delta n = 2 - 3 = -1\)",
    r"We know that heat produced in bomb calorimeter is \(\Delta E\)",
    r"\(= -1364.47 - 1 \times \frac{8.314 \times 298}{1000} = -1364.47 - 8.314 \times 298 \times 10^{-3} = -1364.47 - 2476.38 \times 10^{-3} = -1366.9\) kJ",
    r"Note:- Value of R given is wrong, standard value of R = 8.314 J \(\mathrm{K^{-1}\,mol^{-1}}\)"),
  note="The question gives R = 8.314 kJ mol^-1 (the standard value is 8.314 J K^-1 mol^-1); the source's solution points this out.")

at(8)

q(19, "Coordination Compounds",
  p(r"The octahedral complex of a metal ion \(\mathrm{M^{3+}}\) with four monodentate ligands \(\mathrm{L_1}\), \(\mathrm{L_2}\), \(\mathrm{L_3}\) and \(\mathrm{L_4}\) absorb wavelengths in the region of red, green, yellow and blue, respectively. The increasing order of ligand strength of the four ligands is:"),
  opts(r"\(\mathrm{L_1 \lt L_3 \lt L_2 \lt L_4}\)", r"\(\mathrm{L_3 \lt L_2 \lt L_4 \lt L_1}\)",
       r"\(\mathrm{L_1 \lt L_2 \lt L_4 \lt L_3}\)", r"\(\mathrm{L_4 \lt L_3 \lt L_2 \lt L_1}\)"),
  ["A"],
  p("Order of increasing wavelength: V (Violet), I (Indigo), B (Blue), G (Green), Y (Yellow), O (Orange), R (Red)",
    r"\(\Delta\)(CFSE) \(\propto \frac{1}{\lambda\,(\text{wavelength})}\)",
    r"[\(\Delta\) or CFSE \(\propto\) strength of ligands]",
    "Hence, order of strength of ligand is :",
    r"\(\underset{(\text{Red})}{L_1} \lt \underset{(\text{Yellow})}{L_3} \lt \underset{(\text{Green})}{L_2} \lt \underset{(\text{Blue})}{L_4}\)"))

q(20, "Alcohols, Phenols and Ethers",
  p(r"The most suitable reagent for the conversion of \(\mathrm{R{-}CH_2{-}OH \rightarrow R{-}CHO}\) is-"),
  opts(r"\(\mathrm{K_2Cr_2O_7}\)", r"\(\mathrm{CrO_3}\)", "PCC (Pyridinium Chlorochromate)", r"\(\mathrm{KMnO_4}\)"),
  ["C"],
  p(r"\(\mathrm{R{-}CH_2{-}OH \longrightarrow R{-}CH{=}O}\)",
    "PCC (Pyridinium chloro chromate) is specific oxidising reagent which oxidised only alcohol to carbonyl substances."))

q(21, "Hydrogen",
  p(r"In which of the following reactions \(\mathrm{H_2O_2}\) acts as a reducing agent ?",
    r"(a) \(\mathrm{H_2O_2 + 2H^+ + 2e^- \rightarrow 2H_2O}\)",
    r"(b) \(\mathrm{H_2O_2 - 2e^- \rightarrow O_2 + 2H^+}\)",
    r"(c) \(\mathrm{H_2O_2 + 2e^- \rightarrow 2OH^-}\)",
    r"(d) \(\mathrm{H_2O_2 + 2OH^- - 2e^- \rightarrow O_2 + 2H_2O}\)"),
  opts("(c), (d)", "(a), (c)", "(b), (d)", "(a), (b)"),
  ["C"],
  p(r"Loss of electron is oxidation. In (b) and (d) reactions \(\mathrm{H_2O_2}\) loose electrons. Hence, it behaves as reducing agent.",
    r"(b) \(\mathrm{H_2O_2 - 2e^- \rightarrow O_2 + 2H^+}\) or, \(\mathrm{H_2O_2 \rightarrow O_2 + 2H^+ + 2e^-}\)",
    r"(d) \(\mathrm{H_2O_2 + 2OH^- - 2e^- \rightarrow O_2 + 2H_2O}\) or, \(\mathrm{H_2O_2 + 2OH^- \rightarrow O_2 + 2H_2O + 2e^-}\)"))

q(22, "The p-Block Elements",
  p(r"The correct statement for the molecule \(\mathrm{CsI_3}\), is-"),
  opts(r"it contains \(\mathrm{Cs^+}\) and \(\mathrm{I_3^-}\) ions", r"it contains \(\mathrm{Cs^{3+}}\) and \(\mathrm{I^-}\) ions",
       r"it contains \(\mathrm{Cs^+}\), \(\mathrm{I^-}\) and lattice \(\mathrm{I_2}\) molecule", "it is a covalent molecule"),
  ["A"],
  p(r"In \(\mathrm{CsI_3}\), cation is \(\mathrm{Cs^+}\) and anion is \(\mathrm{I_3^-}\)"))

at(9)

q(23, "Haloalkanes and Haloarenes",
  p("The major organic compound formed by the reaction of 1, 1, 1– trichloroethane with silver powder is:"),
  opts("Ethene", "2-Butyne", "2-Butene", "Acetylene"),
  ["B"],
  p(r"\(\mathrm{CH_3{-}CCl_3 \xrightarrow{Ag/\Delta} CH_3{-}C{\equiv}C{-}CH_3}\)",
    "1,1,1-trichloro ethane gives 2-butyne"))

q(24, "Electrochemistry",
  p(r"The equivalent conductance of NaCl at concentration C and at infinite dilution are \(\lambda_C\) and \(\lambda_\infty\), respectively. The correct relationship between \(\lambda_C\) and \(\lambda_\infty\) is given as: (where the constant B is positive)"),
  opts(r"\(\lambda_C = \lambda_\infty - (B)C\)", r"\(\lambda_C = \lambda_\infty - (B)\sqrt{C}\)",
       r"\(\lambda_C = \lambda_\infty + (B)\sqrt{C}\)", r"\(\lambda_C = \lambda_\infty + (B)C\)"),
  ["B"],
  p("Debye and Huckel equation for strong electrolyte",
    r"\(\lambda_m = \lambda_m^\infty - b\sqrt{C}\)",
    r"\(\therefore\) for NaCl that is strong electrolyte",
    r"\(\lambda_C = \lambda^\infty - B\sqrt{C}\)"))

q(25, "Electrochemistry",
  p(r"Resistance of 0.2 M solution of an electrolyte is 50 \(\Omega\). The specific conductance of the solution is 1.4 \(\mathrm{S\,m^{-1}}\). The resistance of 0.5 M solution of the same electrolyte is 280 \(\Omega\). The molar conductivity of 0.5 M solution of the electrolyte in \(\mathrm{S\,m^2\,mol^{-1}}\) is:"),
  opts(r"\(5 \times 10^{-3}\)", r"\(5 \times 10^{3}\)", r"\(5 \times 10^{2}\)", r"\(5 \times 10^{-4}\)"),
  ["D"],
  p(r"<strong>I-Case</strong> C = 0.2 M; R = 50 \(\Omega\); \(k_V\) = 1.4 S/m",
    r"\(k_V = \frac{1}{R} \times \frac{\ell}{a}\), so \(\frac{\ell}{a} = k_V \times R = 1.4 \times 50 = 70\ \mathrm{m^{-1}}\)",
    r"because cell is similar so cell constant \(\left(\frac{\ell}{a}\right)\) also remain constant",
    r"<strong>II-Case</strong> \(\frac{\ell}{a} = 70\ \mathrm{m^{-1}}\); R = 280 \(\Omega\); C = 0.5 M",
    r"\(\lambda_M = k_V \times \frac{1000}{C}\)",
    r"But when length is given in 'm'",
    r"So, \(\lambda_M = k_V \times \frac{10^{-3}}{C} = \frac{\ell}{a} \times \frac{1}{R} \times \frac{10^{-3}}{C}\)",
    r"\(\lambda_M = 70 \times \frac{1}{280} \times \frac{10^{-3}}{0.5} = \frac{1}{2} \times 10^{-3} = 5 \times 10^{-4}\ \mathrm{S\,m^2\,mole^{-1}}\)"))

at(10)

q(26, "Alcohols, Phenols and Ethers",
  p(r"Sodium phenoxide when heated with \(\mathrm{CO_2}\) under pressure at 125\(^\circ\) yields a product which on acetylation produces C.",
    r"\(\mathrm{C_6H_5ONa + CO_2 \xrightarrow[5\ Atm]{125^\circ} B \xrightarrow[Ac_2O]{H^+} C}\)",
    "The major product C would be:"),
  opts(img(26, 10, (212, 950, 355, 1100),
           "Benzene ring with OH at the top, COCH3 on the right and COCH3 at the bottom"),
       img(26, 10, (402, 950, 545, 1060),
           "Benzene ring with OH at the top and COCH3 on the right (adjacent)"),
       img(26, 10, (212, 1115, 345, 1215),
           "Benzene ring with OCOCH3 at the top and COOH at the lower right (meta position)"),
       img(26, 10, (402, 1115, 545, 1210),
           "Benzene ring with OCOCH3 at the top and COOH on the right (adjacent, ortho)")),
  ["D"],
  p(img(26, 10, (612, 175, 1085, 685),
        "Reaction scheme: sodium phenoxide with CO2 at 125 degrees C and 5 atm (Kolbe reaction, aromatic electrophilic substitution) gives sodium salicylate (ortho COONa and OH); acidification with H+ gives salicylic acid (ortho COOH and OH); acetylation with Ac2O gives O-acetoxy benzoic acid (ortho OCOCH3 and COOH)")))

q(27, "Coordination Compounds",
  p("The equation which is balanced and represents the correct product(s) is -"),
  opts(r"\(\mathrm{[CoCl(NH_3)_5]^+ + 5H^+ \rightarrow Co^{2+} + 5NH_4^+ + Cl^-}\)",
       r"\(\mathrm{[Mg(H_2O)_6]^{2+} + (EDTA)^{4-} \xrightarrow{excess\ NaOH} [Mg(EDTA)]^{2+} + 6H_2O}\)",
       r"\(\mathrm{CuSO_4 + 4KCN \rightarrow K_2[Cu(CN)_4] + K_2SO_4}\)",
       r"\(\mathrm{Li_2O + 2KCl \rightarrow 2LiCl + K_2O}\)"),
  ["A"],
  p(r"\(\mathrm{[CoCl(NH_3)_5]^+ + 5H^+ \rightarrow Co^{2+} + 5NH_4^+ + Cl^-}\)",
    "(Base, Acid, Salt)"))

q(28, "Structure of Atom",
  p(r"The correct set of four quantum numbers for the valence electrons of rubidium atom (Z = 37) is -"),
  opts(r"\(5,\ 1,\ 0,\ +\frac{1}{2}\)", r"\(5,\ 1,\ 1,\ +\frac{1}{2}\)", r"\(5,\ 0,\ 1,\ +\frac{1}{2}\)", r"\(5,\ 0,\ 0,\ +\frac{1}{2}\)"),
  ["D"],
  p(r"Z = 37",
    r"\(\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^6\,5s^1}\)",
    r"\(\therefore\ n = 5,\ \ell = 0,\ m = 0,\ m_s = +\frac{1}{2}\)"))

at(11)

q(29, "Chemical Kinetics",
  p(r"For the non – stoichiometre reaction \(\mathrm{2A + B \rightarrow C + D}\), the following kinetic data were obtained in three separate experiments all at 298 K.",
    "<table><tr><th>Initial Concentration (A)</th><th>Initial Concentration (B)</th><th>Initial rate of formation of C (mol L<sup>−1</sup> s<sup>−1</sup>)</th></tr>"
    "<tr><td>0.1 M</td><td>0.1 M</td><td>1.2 × 10<sup>−3</sup></td></tr>"
    "<tr><td>0.1 M</td><td>0.2 M</td><td>1.2 × 10<sup>−3</sup></td></tr>"
    "<tr><td>0.2 M</td><td>0.1 M</td><td>2.4 × 10<sup>−3</sup></td></tr></table>",
    "The rate law for the formation of C is -"),
  opts(r"\(\frac{dc}{dt} = k[A]^2[B]\)", r"\(\frac{dc}{dt} = k[A][B]^2\)", r"\(\frac{dc}{dt} = k[A]\)", r"\(\frac{dc}{dt} = k[A][B]\)"),
  ["C"],
  p(r"\(r = k[A]^x[B]^y\) (Rate law expression)",
    r"\(1.2 \times 10^{-3} = k[0.1]^x[0.1]^y\) ....(1)",
    r"\(1.2 \times 10^{-3} = k[0.1]^x[0.2]^y\) ....(2)",
    r"\(2.4 \times 10^{-3} = k[0.2]^x[0.1]^y\) ....(3)",
    "Dividing equation (1) by (2) we get y = 0",
    "Dividing equation (1) by (3) we get x = 1",
    r"\(\therefore\) rate law = k[A]"))

q(30, "Haloalkanes and Haloarenes",
  p(r"In \(\mathrm{S_N2}\) reactions, the correct order of reactivity for the following compounds : \(\mathrm{CH_3Cl, CH_3CH_2Cl, (CH_3)_2CHCl}\) and \(\mathrm{(CH_3)_3CCl}\) is"),
  opts(r"\(\mathrm{CH_3Cl \gt CH_3CH_2Cl \gt (CH_3)_2CHCl \gt (CH_3)_3CCl}\)",
       r"\(\mathrm{CH_3CH_2Cl \gt CH_3Cl \gt (CH_3)_2CHCl \gt (CH_3)_3CCl}\)",
       r"\(\mathrm{(CH_3)_2CHCl \gt CH_3CH_2Cl \gt CH_3Cl \gt (CH_3)_3CCl}\)",
       r"\(\mathrm{CH_3Cl \gt (CH_3)_2CHCl \gt CH_3CH_2Cl \gt (CH_3)_3CCl}\)"),
  ["A"],
  p(r"Reactivity of \(\mathrm{S_N2} \propto \frac{1}{\text{Steric hindrance}}\)",
    "So that",
    r"\(\mathrm{CH_3{-}Cl \gt CH_3{-}CH_2{-}Cl \gt (CH_3)_2CHCl \gt (CH_3)_3CCl}\)"))

paper.save()
