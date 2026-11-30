"""22 Jul 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-22-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following molecules does not show stereo isomerism?"),
  opts("3,4-Dimethylhex-3-ene", "3-Ethylhex-3-ene", "3-Methylhex-1-ene", "4-Methylhex-1-ene"),
  ["B"],
  p(img(1, 2, (170, 425, 430, 505), "3-ethylhex-3-ene drawn as CH3-CH2-C(=CH-CH2-CH3) with a CH2-CH3 group hanging below the carbon that carries the double bond"),
    "Neither show geometrical nor show optical isomerism."))

q(2, "Alcohols, Phenols and Ethers",
  p(r"Which one of the following compounds will provide a tertiary alcohol on reaction with excess of \(\mathrm{CH_3MgBr}\) followed by hydrolysis?"),
  opts(img(2, 2, (200, 655, 400, 740), "phenyl acetate: a benzene ring bonded to O-C(=O)-CH3"),
       img(2, 2, (630, 650, 900, 775), "a benzene ring bearing CH2OCH2CH3 at the top right, NC (a nitrile group) at the left and C triple bond CH at the bottom"),
       img(2, 2, (200, 790, 360, 945), "3-hydroxyacetophenone: a benzene ring bearing C(=O)CH3 at the top right and OH at the bottom"),
       img(2, 2, (630, 790, 760, 945), "1,4-naphthoquinone: a benzene ring fused to a ring with two C=O groups opposite each other")),
  ["A"],
  p(img(2, 2, (170, 990, 1000, 1345), "3-hydroxyphenyl acetate reacts with CH3MgBr to give the ketone CH3-CO-CH3 plus resorcinol; the ketone with CH3MgBr then H3O+ gives (CH3)3C-OH, a tertiary alcohol")))

at(3)

q(3, "Surface Chemistry",
  p(r"When \(\mathrm{AgNO_3}\) solution is added to KI solution then the sol produced is"),
  opts(r"\(\mathrm{AgI/Ag^+}\)", r"\(\mathrm{KI/NO_3^-}\)", r"\(\mathrm{AgNO_3/NO_3^-}\)", r"\(\mathrm{AgI/I^-}\)"),
  ["D"],
  p(r"\(\mathrm{AgNO_3 + KI \longrightarrow AgI/I^-}\)"))

q(4, "Alcohols, Phenols and Ethers",
  p(r"An organic compound A(\(\mathrm{C_6H_6O}\)) gives dark green colouration with ferric chloride. On treatment with \(\mathrm{CHCl_3}\) and KOH followed by acidification gives compound B. Compound B can also be obtained from compound C on reaction with pyridinium chlorochromate (PCC)."),
  opts(img(4, 3, (200, 400, 720, 512), "option (1): A is 2-hydroxybenzyl alcohol (CH2OH and OH on adjacent ring carbons), B is salicylaldehyde (OH and CHO adjacent), C is phenol"),
       img(4, 3, (200, 512, 790, 628), "option (2): A is phenol, B is 2-hydroxybenzyl alcohol, C is salicylaldehyde"),
       img(4, 3, (200, 628, 800, 742), "option (3): A is phenol, B is salicylaldehyde, C is 2-hydroxybenzyl alcohol"),
       img(4, 3, (200, 742, 720, 858), "option (4): A is salicylaldehyde, B is 2-hydroxybenzyl alcohol, C is phenol")),
  ["C"],
  p(img(4, 3, (170, 890, 800, 1040), "phenol (A) with CHCl3/KOH gives salicylaldehyde (B); 2-hydroxybenzyl alcohol (C) with PCC also gives salicylaldehyde (B)")))

q(5, "Biomolecules",
  p("Thiamine &amp; pyridoxine are also known respectively as:"),
  opts(r"Vitamin \(\mathrm{B_2}\) and Vitamin E", r"Vitamin \(\mathrm{B_1}\) and Vitamin \(\mathrm{B_6}\)",
       r"Vitamin \(\mathrm{B_6}\) and Vitamin \(\mathrm{B_2}\)", r"Vitamin E &amp; Vitamin \(\mathrm{B_2}\)"),
  ["B"],
  p("NCERT"))

q(6, "The d- and f-Block Elements",
  p("The set having ions which are coloured and paramagnetic both is:"),
  opts(r"\(\mathrm{Cu^+, Zn^{2+}, Mn^{4+}}\)", r"\(\mathrm{Sc^{3+}, V^{5+}, Ti^{4+}}\)",
       r"\(\mathrm{Ni^{2+}, Mn^{7+}, Hg^{2+}}\)", r"\(\mathrm{Cu^{2+}, Cr^{3+}, Sc^+}\)"),
  ["D"],
  p(r"Number of unpaired electrons: \(\mathrm{Cu^{2+}}\) 1, \(\mathrm{Sc^+}\) 2, \(\mathrm{Cr^{3+}}\) 3.",
    'This set is "paramagnetic &amp; coloured".'))

at(4)

q(7, "The p-Block Elements",
  p("Given below are the statements about diborane",
    r"(a) Diborane is prepared by the oxidation of \(\mathrm{NaBH_4}\) with \(\mathrm{I_2}\).",
    r"(b) Each boron atom is in \(sp^2\) hybridized state.",
    "(c) Diborane has one bridged 3 center-2 electron bond.",
    "(d) Diborane is a planer molecule.",
    "The option with correct statement(s) is:"),
  opts("(a) and (b) only", "(a) only", "(c) and (d) only", "(c) only"),
  ["B"],
  p(r"\(\mathrm{2NaBH_4 + I_2 \xrightarrow{ether} B_2H_6 + 2NaI + H_2\uparrow}\)",
    img(7, 4, (170, 590, 480, 790), "structure of diborane: two B atoms joined by two bridging H atoms (3C-2e bonds above and below), each B also bonded to two terminal H atoms; angles theta 1 and theta 2 are marked")))

q(8, "Polymers",
  p("Match List-I with List-II :",
    "<strong>List-I</strong>", "(a) Chloroprene", "(b) Neoprene", "(c) Acrylonitrile", "(d) Isoprene",
    "<strong>List-II</strong>",
    img(8, 4, (455, 878, 760, 1165), "(i) isoprene, CH2=C(CH3)-CH=CH2 drawn as a skeleton with a methyl branch; (ii) chloroprene, CH2=C(Cl)-CH=CH2 drawn as a skeleton with Cl; (iii) the neoprene repeat unit, a chain of four carbons with a C=C and a Cl on the double-bonded carbon, in brackets with subscript n"),
    r"(iv) \(\mathrm{CH_2{=}CH{-}CN}\)",
    "Choose the correct answer from the options given below:"),
  opts("(a) - (ii), (b) - (i), (c) - (iv), (d) - (iii)", "(a) - (ii), (b) - (iii), (c) - (iv), (d) - (i)",
       "(a) - (iii), (b) - (i), (c) - (iv), (d) - (ii)", "(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)"),
  ["B"],
  p("NCERT"))

at(5)

q(9, "The s-Block Elements",
  p("Match List-I with List-II :",
    "<strong>List-I</strong>", "(a) Ba", "(b) Ca", "(c) Li", "(d) Na",
    "<strong>List-II</strong>", "(i) Organic solvent soluble compounds", r"(ii) Outer electronic configuration \(6s^2\)",
    "(iii) Oxalate insoluble in water", "(iv) Formation of very strong monoacidic base",
    "Choose the correct answer from the options given below:"),
  opts("(a)–(iii), (b)–(ii), (c)-(iv) and (d)–(i)", "(a)–(ii), (b)–(iii), (c)-(i) and (d)–(iv)",
       "(a)–(i), (b)–(iv), (c)-(ii) and (d)–(iii)", "(a)–(iv), (b)–(i), (c)-(ii) and (d)–(iii)"),
  ["B"],
  p(r"Ba - \(\mathrm{[Xe]\,6s^2}\)",
    r"Ca - \(\mathrm{CaC_2O_4}\) is highly insoluble in water.",
    "Li - Organic solvent soluble compounds due to covalent nature.",
    "Na - Formation of very strong monoacidic base. eg. NaOH"))

q(10, "Hydrogen",
  p(r"Isotopes of hydrogen which emits low energy \(\beta^-\) particle with half life greater than 12 year is/are :"),
  opts("Tritium", "Deuterium", "Deuterium and Tritium", "Protium"),
  ["A"],
  p(r"Only tritium is radioactive and emits low energy \(\beta\) particles (\(t_{1/2}\) 12.33 years)"))

q(11, "Environmental Chemistry",
  p(r"The water having more dissolved \(\mathrm{O_2}\) is:"),
  opts(r"water at 4°C", "polluted water", "boiling water", r"water at 80°C"),
  ["A"],
  p("Solubility of oxygen is increase with decrease in temperature."))

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which purification technique is used for high boiling organic liquid compound (decomposes near its boiling point)?"),
  opts("Steam distillation", "Fractional distillation", "Simple distillation", "Reduced pressure distillation"),
  ["D"],
  None)

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following compounds does not exhibit resonance?"),
  opts(r"\(\mathrm{CH_3CH_2CH_2CONH_2}\)", r"\(\mathrm{CH_3CH_2OCH{=}CH_2}\)",
       img(13, 5, (200, 1305, 370, 1385), "benzyl alcohol: a benzene ring bearing a CH2OH group"),
       r"\(\mathrm{CH_3CH_2CH{=}CHCH_2NH_2}\)"),
  ["D"],
  p(r"\(\mathrm{CH_3CH_2CH{=}CHCH_2NH_2}\) has no conjugation between \(\pi\)-bond and lone-pair hence there will be no resonance in this compound."))

at(6)

q(14, "Amines",
  p(img(14, 6, (170, 285, 900, 410), "benzenediazonium chloride + A + H2O gives benzene as the major product; benzene with B and anhydrous AlCl3 gives ethylbenzene"),
    "In the chemical reaction given above A &amp; B respectively are:"),
  opts(r"\(\mathrm{H_3PO_2}\) and \(\mathrm{CH_3CH_2Cl}\)", r"\(\mathrm{CH_3CH_2Cl}\) and \(\mathrm{H_3PO_2}\)",
       r"\(\mathrm{H_3PO_2}\) and \(\mathrm{CH_3CH_2OH}\)", r"\(\mathrm{CH_3CH_2OH}\) and \(\mathrm{H_3PO_2}\)"),
  ["A"],
  p(r"\(\mathrm{C_6H_5N_2^+Cl^- \xrightarrow{H_3PO_2} C_6H_6 \xrightarrow[AlCl_3]{CH_3CH_2Cl} C_6H_5CH_2CH_3}\)"))

q(15, "Classification of Elements and Periodicity in Properties",
  p("Which one of the following statements for D.I. Mendeleeff, is incorrect?"),
  opts("He authored the textbook-Principles of Chemistry.", "Element with atomic number 101 is named after him.",
       "At the time, he proposed Periodic Table of elements structure of atom was known.", "He invented accurate barometer."),
  ["C"],
  p("NCERT based.",
    "Preliminary work for his great textbook “Principles of Chemistry” led Mendeleev to propose the <strong>Periodic Law</strong> and to construct his <strong>Periodic Table</strong> of elements. At that time, the structure of atom was unknown and Mendeleev’s idea to consider that the properties of the elements were in someway related to their atomic masses was a very imaginative one.",
    "You will notice from the modern Period Table (Fig.) that Mendeleev’s name has been immortalized by naming the element with atomic number 101, as Mendelevium."))

q(16, "Chemical Bonding and Molecular Structure",
  p("Match List-I with List-II:",
    "<strong>List-I (Species)</strong>", r"(a) \(\mathrm{SF_4}\)", r"(b) \(\mathrm{IF_5}\)", r"(c) \(\mathrm{NO_2^{\oplus}}\),", r"(d) \(\mathrm{NH_4^{\oplus}}\)",
    "<strong>List-II (Hybrid orbitals)</strong>", r"(i) \(sp^3d^2\)", r"(ii) \(d^2sp^3\)", r"(iii) \(sp^3d\)", r"(iv) \(sp^3\)", "(v) sp",
    "Choose the correct answer from the options given below:"),
  opts("(a)–(ii), (b)–(i), (c)-(iv) and (d)–(v)", "(a)–(iv), (b)–(iii), (c)-(ii) and (d)–(v)",
       "(a)–(i), (b)–(ii), (c)-(v) and (d)–(iii)", "(a)–(iii), (b)–(i), (c)-(v) and (d)–(iv)"),
  ["D"],
  p(img(16, 7, (170, 265, 600, 730), "structures with hybridisation: NH4+ tetrahedral, sp3; NO2+ linear O=N=O, sp; SF4 see-saw with one lone pair, sp3d; IF5 square pyramidal with one lone pair, sp3d2")))

at(7)

q(17, "The p-Block Elements",
  p("Which one of the following group-15 hydride is the strongest reducing agent?"),
  opts(r"\(\mathrm{BiH_3}\)", r"\(\mathrm{SbH_3}\)", r"\(\mathrm{AsH_3}\)", r"\(\mathrm{PH_3}\)"),
  ["A"],
  p(r"\(\mathrm{NH_3, PH_3, AsH_3, SbH_3, BiH_3}\)", "As we move down the group reducing power is increase."))

q(18, "General Principles and Processes of Isolation of Elements",
  p("Sulphide ion is soft base and its ores are common for metals.",
    "(a) Pb", "(b) Al", "(c) Ag", "(d) Mg",
    "Choose the correct answer from the options given below:"),
  opts("(c) and (d) only", "(a) and (d) only", "(a) and (c) only", "(a) and (b) only"),
  ["C"],
  p(r"Sulphide ore \(\Rightarrow\) PbS, \(\mathrm{Ag_2S}\), \(\mathrm{CuFeS_2}\), ZnS."))

at(8)

q(19, "Amines",
  p("Which one of the following reactions does not occur?"),
  opts(img(19, 8, (170, 160, 520, 300), "aniline + HNO3/H2SO4 gives p-nitroaniline"),
       img(19, 8, (605, 160, 1070, 290), "aniline + (CH3CO)2O/pyridine gives acetanilide (NHCOCH3)"),
       img(19, 8, (170, 315, 520, 460), "aniline + AlCl3 + CH3Cl gives p-methylaniline"),
       img(19, 8, (605, 320, 920, 460), "aniline + H2SO4 gives p-aminobenzenesulfonic acid (SO3H para to NH2)")),
  ["C"],
  p("Aniline does not give Friedel craft reaction."))

q(20, "Solutions",
  p(r"Which one of the following 0.06 M aqueous solutions has lowest freezing point?"),
  opts(r"\(\mathrm{C_6H_{12}O_6}\)", r"\(\mathrm{Al_2(SO_4)_3}\)", "KI", r"\(\mathrm{K_2SO_4}\)"),
  ["B"],
  p(r"\(\Delta T_f = iK_fm\)", "Greater the i value lower will be freezing point"))

q(21, "Equilibrium",
  p(r"Value of \(K_P\) for the equilibrium reaction \(\mathrm{N_2O_{4(g)} \rightleftharpoons 2NO_{2(g)}}\) at 288 K is 47·9. The \(K_C\) for this reaction at same temperature is __________. (Nearest integer)",
    r"(R = 0.083 L bar \(\mathrm{K^{-1}\,mol^{-1}}\))"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(K_P = K_C(RT)^{\Delta n_g}\)", r"\(47.9 = K_C(0.083 \times 288)^1\)", r"\(K_C = 2\)"))

q(22, "Some Basic Concepts of Chemistry",
  p("Methylation of 10 g of benzene gave 9.2 g of toluene. Calculate the percentage yield of toluene __________. (Nearest integer)"),
  [],
  {"value": 78, "tolerance": 0},
  p(r"\(\mathrm{C_6H_6 \xrightarrow{Methylation} C_6H_5CH_3}\)",
    r"\(\frac{10}{78}\) mole \(\rightarrow\) \(\frac{10}{78}\) mole",
    r"\(W_{theoretical} = \frac{10}{78} \times 92\)",
    r"\(\%\) yield \(= \frac{W_{actual}}{W_{theoretical}} \times 100\)",
    r"\(= \left[\frac{9.2}{10 \times 92} \times 78\right] \times 100 = 78\%\)"))

at(9)

q(23, "Electrochemistry",
  p("Assume a cell with the following reaction",
    r"\(\mathrm{Cu_{(s)} + 2Ag^+}\) (\(1 \times 10^{-3}\) M) \(\rightarrow \mathrm{Cu^{2+}}\) (0.250 M) \(+\ \mathrm{2Ag_{(s)}}\)",
    r"\(E^0_{cell} = 2.97\) V",
    r"\(E_{cell}\) for the above reaction is __________ V. (Nearest integer)",
    r"[Given : log 2.5 = 0.3979, T = 298 K]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(E_{cell} = E^\circ_{cell} - \frac{0.059}{2}\log\frac{[\mathrm{Cu^{2+}}]}{[\mathrm{Ag^+}]^2} = 2.97 - \frac{0.059}{2}\log\left\{\frac{0.250}{(10^{-3})^2}\right\}\)",
    r"\(= 2.97 - 0.177\,(-0.602) = 3.07\)", "Ans. = 3"),
  note="The printed working has an arithmetic slip (the log term should be about 5.4, giving about 2.81), but both round to the printed answer 3.")

q(24, "Thermodynamics",
  p(r"If the standard molar enthalpy change for combustion of graphite powder is \(-2.48 \times 10^2\) kJ \(\mathrm{mol^{-1}}\), the amount of heat generated on combustion of 1 g of graphite powder is _________ kJ. (Nearest integer)"),
  [],
  {"value": 21, "tolerance": 0},
  p(r"\(\mathrm{C(graphite) + O_2 \rightarrow CO_2(g)}\) \(\Delta H = -2.48\) kJ mole",
    "1 gram",
    r"Total heat released \(= 2.48 \times \frac{1}{12} \times 10^2\)", "= 20.67", "Ans. 21"),
  note="The solution's first line prints the enthalpy as 2.48 kJ per mole (the factor 10^2 is dropped); the working that follows uses 2.48 x 10^2.")

q(25, "Coordination Compounds",
  p(r"The total number of unpaired electrons present in \(\mathrm{[Co(NH_3)_6]Cl_2}\) and \(\mathrm{[Co(NH_3)_6]Cl_3}\) is ________."),
  [],
  {"value": 1, "tolerance": 0},
  p("Complex",
    r"(i) \(\mathrm{[Co(NH_3)_6]Cl_2} \Rightarrow \mathrm{Co^{2+}} = 3d^7\) unpaired electron = 1",
    r"(ii) \(\mathrm{[Co(NH_3)_6]Cl_3} \Rightarrow \mathrm{Co^{3+}} = 3d^6\) unpaired electron = 0",
    "Total unpaired electrons = 1"))

at(10)

q(26, "Some Basic Concepts of Chemistry",
  p(r"If the concentration of glucose (\(\mathrm{C_6H_{12}O_6}\)) in blood is 0.72 g \(\mathrm{L^{-1}}\), the molarity of glucose in blood is __________ \(\times 10^{-3}\) M. (Nearest integer)",
    "(Given : Atomic mas of C = 12, H = 1, O = 16 u)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(M = \frac{W_{solute}}{M_{solute} \times V_{soln}(\text{in lit})} = \frac{0.72}{180}\)",
    r"\(= 0.004 = 4 \times 10^{-3}\)"))

q(27, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The number of acyclic structural isomers (including geometrical isomers) for pentene are ________."),
  [],
  {"value": 6, "tolerance": 0},
  p(img(27, 10, (170, 470, 350, 710), "carbon skeletons of the pentene isomers with the number of isomers of each: C-C-C-C=C (1); C-C-C=C-C (2, cis and trans); a branched chain with C=C at the end next to a methyl branch (1); another branched chain with the double bond at the end (1); a branched chain with the double bond inside, C-C(CH3)=C-C (1)")))

q(28, "The Solid State",
  p(r"A copper complex crystallising in a CCP lattice with a cell edge of 0.4518 nm has been revealed by employing X-ray diffraction studies. The density of a copper complex is found to be 7.62 g \(\mathrm{cm^{-3}}\). The molar mass of copper complex is __________ g \(\mathrm{mol^{-1}}\). (Nearest integer)",
    r"[Given : \(N_A = 6.022 \times 10^{23}\ \mathrm{mol^{-1}}\)]"),
  [],
  {"value": 106, "tolerance": 0},
  p(r"\(d = \left\{\frac{Z \times M}{N_A \times \text{Volume}}\right\}\)",
    r"\(7.62 = \frac{4 \times M}{6.022 \times 10^{23} \times [0.4518 \times 10^{-7}]^3}\)",
    r"\(M = \frac{7.62 \times 6.022 \times 10^{23} \times [0.4518 \times 10^{-7}]^3}{4}\)",
    r"\(= 1.057 \times 10^2\)", "= 105.7 gram/mole", "Ans. 106"))

at(11)

q(29, "Chemical Kinetics",
  p(r"\(\mathrm{N_2O_{5(g)} \rightarrow 2NO_{2(g)} + \frac{1}{2}O_{2(g)}}\)",
    r"In the above first order reaction the initial concentration of \(\mathrm{N_2O_5}\) is \(2.40 \times 10^{-2}\) mol \(\mathrm{L^{-1}}\) at 318 K. the concentration of \(\mathrm{N_2O_5}\) after 1 hour was \(1.60 \times 10^{-2}\) mol \(\mathrm{L^{-1}}\). The rate constant of the reaction at 318 K is __________ \(\times 10^{-3}\ \mathrm{min^{-1}}\). (Nearest integer)",
    "[Given : log 3 = 0.477, log 5 = 0.699]"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\mathrm{N_2O_5(g) \rightarrow 2NO_2(g) + \frac{1}{2}O_2(g)}\)",
    r"Initial \(2.4 \times 10^{-2}\) M; After 1 hour \(1.6 \times 10^{-2}\) M",
    r"\(K = \frac{1}{t}\ln\left(\frac{a}{a-x}\right)\)",
    r"\(k = \frac{2.303}{60}\log\left(\frac{2.4 \times 10^{-2}}{1.6 \times 10^{-2}}\right)\)",
    r"\(k = \frac{2.303}{60}\log\left(\frac{3}{2}\right)\)",
    r"\(k = 0.0069 = 6.9 \times 10^{-3}\ \mathrm{min^{-1}}\)", "k = 7"))

q(30, "Structure of Atom",
  p("Number of electrons that Vanadium (Z = 23) has in p-orbitals is equal to _________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(_{23}\mathrm{V} = 1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^3\,4s^2\)"))

paper.save()
