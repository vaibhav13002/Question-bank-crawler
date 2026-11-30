"""20 Jul 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s2-che")
q, img, at = paper.q, paper.img, paper.at

SEC_B = "The source numbers the numerical questions of Section B as 1-10, repeating the numbers of Section A; they are numbered 21-30 here."
L = 215

at(2)

q(1, "Amines",
  p(img(1, 2, (170, 190, 600, 345), "3-bromobenzamide (a benzene ring with Br and CONH2 in the meta positions) treated with KOBr gives A (major product)", level=L),
    img(1, 2, (170, 345, 600, 500), "3-bromobenzamide treated with LiAlH4 gives B (major product)", level=L),
    "In the above reactions, product A and product B respectively are :"),
  opts(img(1, 2, (200, 550, 530, 660), "option 1: aniline (benzene ring with NH2), and 3-bromobenzylamine (benzene ring with CH2NH2 and Br in the meta position)", level=L),
       img(1, 2, (631, 545, 960, 660), "option 2: 3-bromoaniline (benzene ring with NH2 and Br in the meta position), and 3-bromobenzylamine (benzene ring with CH2NH2 and Br in the meta position)", level=L),
       img(1, 2, (201, 668, 530, 778), "option 3: 3-bromoaniline, and benzylamine (benzene ring with CH2NH2)", level=L),
       img(1, 2, (631, 668, 960, 745), "option 4: aniline, and benzylamine", level=L)),
  ["B"],
  p(img(1, 2, (170, 820, 1070, 1125), "3-bromobenzamide with KOBr gives 3-bromoaniline (Hofmann bromamide reaction); 3-bromobenzamide with LiAlH4 gives 3-bromobenzylamine (reduction: LiAlH4 reduces amide to primary amine)", level=L)))

q(2, "Hydrocarbons",
  p("Metallic sodium does not react normally with :"),
  opts("Tert-butyl alcohol", "Gaseous ammonia", "But-2-yne", "Ethyne"),
  ["C"],
  p("But-2-yne does not have any acidic hydrogen."))

at(3)

q(3, "Hydrocarbons",
  p(img(3, 3, (170, 125, 650, 200), "4-bromoallylbenzene (a benzene ring with Br and CH2-CH=CH2 in the para positions) treated with (i) (C6H5CO)2, Br and (ii) CoF2 gives P (major product)", level=L),
    "Major product P of above reaction, is :"),
  opts(img(3, 3, (206, 275, 440, 350), "option 1: benzene ring with F in the para position and a CH2CH2CH2F chain", level=L),
       img(3, 3, (631, 225, 830, 350), "option 2: benzene ring with Br in the para position and a CH(F)-CH=CH2 chain", level=L),
       img(3, 3, (206, 360, 440, 435), "option 3: benzene ring with Br in the para position and a CH2CH2CH2F chain", level=L),
       img(3, 3, (631, 345, 830, 430), "option 4: benzene ring with Br in the para position and a CH2-CHF-CH3 chain", level=L)),
  ["C"],
  p(img(3, 3, (170, 462, 1080, 540), "4-bromoallylbenzene with (C6H5CO)2, Br gives the anti-Markovnikov product, the 3-bromopropyl-substituted bromobenzene; this with CoF2 gives the 3-fluoropropyl-substituted bromobenzene", level=L)))

q(4, "Classification of Elements and Periodicity in Properties",
  p(r"Outermost electronic configuration of a group 13 element, E, is \(4s^2, 4p^1\). The electronic configuration of an element of p-block period-five placed diagonally to element, E is :"),
  opts(r"\(\mathrm{[Xe]\ 5d^{10}\ 6s^2\ 6p^2}\)", r"\(\mathrm{[Ar]\ 3d^{10}\ 4s^2\ 4p^2}\)", r"\(\mathrm{[Kr]\ 3d^{10}\ 4s^2\ 4p^2}\)", r"\(\mathrm{[Kr]\ 4d^{10}\ 5s^2\ 5p^2}\)"),
  ["D"],
  p("Group 13, 14 and 15 elements by period:",
    r"2nd period: \(2s^22p^1\) B, C, N",
    r"3rd period: \(3s^23p^1\) Al, Si, P",
    r"4th period: \(4s^24p^1\) Ga, Ge, As",
    r"5th period: \(5s^25p^1\) In, Sn, Sb",
    "The element diagonal to Ga (E) is Sn (the arrow in the source goes from Ga to Sn).",
    r"That element is \(_{50}\mathrm{Sn} \Rightarrow \mathrm{[Kr]\ 4d^{10}\ 5s^2\ 5p^2}\)"))

q(5, "General Principles and Processes of Isolation of Elements",
  p("Consider two chemical reactions (A) and (B) that take place during metallurgical process :",
    r"(A) \(\mathrm{ZnCO_3(g) \xrightarrow{\Delta} ZnO(s) + CO_2(g)}\)",
    r"(B) \(\mathrm{2ZnS(s) + 3O_2(g) \xrightarrow{\Delta} 2ZnO(s) + 2SO_2(g)}\)",
    "The correct option of names give to them respectively is :"),
  opts("Both (A) and (B) are producing same product so both are calcination",
       "Both (A) and (B) are producing same product so both are roasting",
       "(A) is roasting and (B) is calcination",
       "(A) is calcination and (B) is roasting"),
  ["D"],
  p(r"(A) Calcination \(\Rightarrow \mathrm{ZnCO_3(g) \xrightarrow{\Delta} ZnO(s) + CO_2(g)}\)",
    r"(B) Roasting \(\Rightarrow \mathrm{2ZnS(s) + 3O_2(g) \xrightarrow{\Delta} 2ZnO(s) + 2SO_2(g)}\)"))

at(4)

q(6, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product (P) in the following reaction is :",
    img(6, 4, (170, 155, 600, 270), "a cyclohexanone ring with a quaternary carbon (next to the ring C=O) carrying a CHO group and a CH2CH2C(=O)CH3 chain, treated with (i) KOH (alc.), (ii) H+, heat, gives P (major product)", level=L)),
  opts(img(6, 4, (201, 295, 365, 405), "option 1: a bicyclic fused six-six ring (decalin type) with CHO at the ring junction, a C=C in one ring and C=O in the other ring", level=L),
       img(6, 4, (415, 270, 595, 400), "option 2: a cyclohexanone ring spiro-joined to a cyclobutene ring that carries an acetyl group", level=L),
       img(6, 4, (636, 295, 805, 400), "option 3: a cyclohexanone ring spiro-joined to a cyclohexenone ring (C=C next to the spiro carbon and C=O in the ring)", level=L),
       img(6, 4, (856, 265, 995, 400), "option 4: a bridged bicyclic compound with OHC and C=O groups and a methyl on a C=C", level=L)),
  ["C"],
  p("Intramolecular aldol condensation."))

q(7, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following pairs of isomers is an example of metamerism ?"),
  opts(img(7, 4, (201, 520, 560, 605), "option 1: acetophenone, CH3-C(=O)-C6H5, and 3-phenylpropanal, C6H5-CH2-CH2-CHO", level=L),
       img(7, 4, (636, 510, 965, 595), "option 2: C6H5-CH2CH2CH2-OH (3-phenylpropan-1-ol) and C6H5-CH2-CH(OH)-CH3 (1-phenylpropan-2-ol)", level=L),
       r"\(\mathrm{CH_3CH_2CH_2CH_2CH_3}\) and \(\mathrm{H_3C-C(CH_3)_2-CH_3}\) (neopentane, a central carbon bonded to four methyl groups)",
       img(7, 4, (636, 620, 1045, 690), "option 4: two skeletal ketones, heptan-3-one (carbonyl with an ethyl group on one side and a butyl group on the other) and heptan-4-one (propyl groups on both sides)", level=L)),
  ["D"],
  p("Metamers are compounds which have different alkyl groups present along both side of polyvalent functional group.",
    img(7, 4, (200, 805, 720, 870), "heptan-3-one (ethyl and butyl groups on either side of C=O) and heptan-4-one (propyl groups on both sides), labelled as metamers", level=L)))

q(8, "Hydrogen",
  p("The single largest industrial application of dihydrogen is :"),
  opts("Rocket fuel in space research", "Manufacture of metal hydrides", "In the synthesis of ammonia", "In the synthesis of nitric acid"),
  ["C"],
  p("The largest single industrial application of dihydrogen in the synthesis of ammonia [NCERT page 287]"))

q(9, "Biomolecules",
  p(r"Which one of the following statement is <strong>not</strong> true about enzymes ?"),
  opts("Enzymes are non-specific for a reaction and substrate.", "Almost all enzymes are proteins", "The action of enzymes is temperature and pH specific",
       "Enzymes work as catalysis by lowering the activation energy of a biochemical reaction."),
  ["A"],
  p("Enzymes are highly specific in nature"))

at(5)

q(10, "Polymers",
  p("Bakelite is a cross-linked polymer of formaldehyde and :"),
  opts("PHBV", "Dacron", "Buna-S", "Novolac"),
  ["D"],
  p(img(10, 5, (170, 210, 860, 450), "phenol with CH2O under H+ or OH- gives ortho- and para-hydroxymethylphenols and 2,4,6-tris(hydroxymethyl)phenol; these condense with H+ to a Novolac chain of phenol rings joined by CH2 groups, and further to Bakelite", level=L)))

q(11, "Hydrocarbons",
  p(r"Benzene on nitration gives nitrobenzene in presence of \(\mathrm{HNO_3}\) and \(\mathrm{H_2SO_4}\) mixture, where :"),
  opts(r"both \(\mathrm{H_2SO_4}\) and \(\mathrm{HNO_3}\) act as bases", r"\(\mathrm{HNO_3}\) acts as a base and \(\mathrm{H_2SO_4}\) acts as an acid",
       r"both \(\mathrm{H_2SO_4}\) and \(\mathrm{HNO_3}\) act as acids", r"\(\mathrm{HNO_3}\) acts as a acid and \(\mathrm{H_2SO_4}\) acts as a base"),
  ["B"],
  p(r"\(\mathrm{HNO_3 + H_2SO_4 \longrightarrow NO_2^+ + HSO_4^- + H_2O}\)"))

q(12, "Coordination Compounds",
  p(r"Spin only magnetic moment of an octahedral complex of \(\mathrm{Fe^{2+}}\) in the presence of a strong field ligand in BM is :"),
  opts("0", "2.82", "4.89", "3.46"),
  ["A"],
  p(r"\(\mathrm{Fe^{2+} = [Ar],\ 3d^6}\)",
    r"in presence of strong field ligand \(\mathrm{Fe^{2+}} = t_{2g}^{2,2,2},\ e_g^{0,0}\)",
    r"Unpaired \(e^-\) [n = 0]",
    r"\(\mu = \sqrt{n(n+2)} = 0\)"))

q(13, "Amines",
  p(img(13, 5, (170, 950, 660, 1100), "4-aminobenzenesulfonic acid (benzene ring with NH2 and SO3H in the para positions) gives A (major product), which reacts with N,N-dimethylaniline at 273 K to give B (major product)", level=L),
    "Consider the above reaction, compound B is :"),
  opts(img(13, 5, (201, 1130, 525, 1225), "option 1: azo compound, a phenyl ring joined by N=N to the para position of an N,N-dimethylaniline ring", level=L),
       img(13, 5, (631, 1130, 1030, 1225), "option 2: azo compound, HO3S on a benzene ring joined by N=N to the para position of an N,N-dimethylaniline ring", level=L),
       img(13, 5, (201, 1270, 525, 1370), "option 3: biphenyl compound, HO3S on one ring directly bonded to the para position of an N,N-dimethylaniline ring (no N=N)", level=L),
       img(13, 5, (631, 1225, 1030, 1368), "option 4: azo compound, HO3S on a benzene ring joined by N=N to the meta position of an N,N-dimethylaniline ring", level=L)),
  ["B"],
  p(img(13, 6, (170, 120, 1010, 385), "4-aminobenzenesulfonic acid with NaNO2 + HCl at 0-5 C (diazotisation reaction) gives the diazonium chloride, which couples with N,N-dimethylaniline to give the azo compound P, HO3S-C6H4-N=N-C6H4-N(CH3)2", level=L)))

at(6)

q(14, "Environmental Chemistry",
  p("Which one of the following gases is reported to retard photosynthesis ?"),
  opts(r"\(\mathrm{CO_2}\)", "CO", "CFCs", r"\(\mathrm{NO_2}\)"),
  ["D"],
  p(r"<strong>Reason:</strong> \(\mathrm{NO_2}\) damage the leaves of plants and retard the photosynthesis."))

q(15, "Chemical Bonding and Molecular Structure",
  p(r"The hybridisation of the atomic orbitals of nitrogen in \(\mathrm{NO_2^-}\), \(\mathrm{NO_2^+}\) and \(\mathrm{NH_4^+}\) respectively are :"),
  opts(r"\(sp^2\), \(sp\) and \(sp^3\)", r"\(sp\), \(sp^2\) and \(sp^3\)", r"\(sp^3\), \(sp\) and \(sp^2\)", r"\(sp^3\), \(sp^2\) and \(sp\)"),
  ["A"],
  p(r"\(\mathrm{NO_2^-}\): nitrogen with one lone pair, bonded to two oxygen atoms (O=N-O\(^-\)), \(sp^2\)",
    r"\(\mathrm{NO_2^+}\): O=N\(^+\)=O, \(sp\)",
    r"\(\mathrm{NH_4^+}\): nitrogen bonded to four hydrogen atoms, \(sp^3\)"))

q(16, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Carius method, halogen containing organic compound is heated with fuming nitric acid in the presence of :"),
  opts(r"\(\mathrm{BaSO_4}\)", r"\(\mathrm{HNO_3}\)", r"\(\mathrm{AgNO_3}\)", r"\(\mathrm{CuSO_4}\)"),
  ["C"],
  None)

q(17, "The d- and f-Block Elements",
  p(r"\(\mathrm{Cu^{2+}}\) salt reacts with potassium iodide to give :"),
  opts("CuI", r"\(\mathrm{Cu_2I_2}\)", r"\(\mathrm{Cu(I_3)_2}\)", r"\(\mathrm{Cu_2I_3}\)"),
  ["B"],
  p(r"\(\mathrm{2Cu^{2+} + 4KI \longrightarrow Cu_2I_2(S) + I_2 + 4K^+}\)"))

at(7)

q(18, "Equilibrium",
  p(r"A solution is 0.1 M in \(\mathrm{Cl^-}\) and 0.001 M in \(\mathrm{CrO_4^{2-}}\). Solid \(\mathrm{AgNO_3}\) is gradually added to it. Assuming that the addition does not change in volume and \(K_{sp}(\mathrm{AgCl}) = 1.7 \times 10^{-10}\ \mathrm{M^2}\) and \(K_{sp}(\mathrm{Ag_2CrO_4}) = 1.9 \times 10^{-12}\ \mathrm{M^3}\). Select correct statement from the following :"),
  opts(r"AgCl will precipitate first as the amount of \(\mathrm{Ag^+}\) needed to precipitate is low.",
       r"AgCl precipitate first because its \(K_{sp}\) is high.",
       r"\(\mathrm{Ag_2CrO_4}\) precipitates first because the amount of \(\mathrm{Ag^+}\) needed is low.",
       r"\(\mathrm{Ag_2CrO_4}\) precipitate first as its \(K_{sp}\) is low."),
  ["A"],
  p(r"(i) Concentration of \(\mathrm{Ag^+}\) required for precipitation of AgCl",
    r"\(K_{sp}(\mathrm{AgCl}) = [\mathrm{Ag^+}][\mathrm{Cl^-}]\)",
    r"\(1.7 \times 10^{-10} = [\mathrm{Ag^+}](0.1)\)",
    r"\([\mathrm{Ag^+}] = 1.7 \times 10^{-9}\ \mathrm{M}\)",
    r"(ii) Concentration of \(\mathrm{Ag^+}\) required for precipitation of \(\mathrm{Ag_2CrO_4}\)",
    r"\(K_{sp}(\mathrm{Ag_2CrO_4}) = [\mathrm{Ag^+}]^2[\mathrm{CrO_4^{2-}}]\)",
    r"\(1.9 \times 10^{-12} = [\mathrm{Ag^+}]^2(0.001)\)",
    r"\([\mathrm{Ag^+}] = \sqrt{1.9 \times 10^{-9}} = \sqrt{19} \times 10^{-5}\)",
    "So, AgCl get precipitated first."))

q(19, "Chemical Bonding and Molecular Structure",
  p(r"Which one of the following species <strong>doesn't</strong> have a magnetic moment of 1.73 BM, (spin only value) ?"),
  opts(r"\(\mathrm{O_2^-}\)", "CuI", r"\(\mathrm{O_2^+}\)", r"\(\mathrm{[Cu(NH_3)_4]Cl_2}\)"),
  ["B"],
  p(r"\(\mu = 1.73\) BM. It means number of unpaired electron = 1",
    r"Unpaired electrons: \(\mathrm{O_2^-}\) 1; \(\mathrm{O_2^+}\) 1; \(\mathrm{Cu^+}\) 0; \(\mathrm{Cu^{2+}}\) 1."))

q(20, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(20, 7, (170, 1000, 860, 1200), "four carboxylic acid derivatives: (A) acid chloride R-CO-Cl, (B) acid anhydride R-CO-O-CO-R, (C) ester R-CO-O-R, (D) amide R-CO-NH2", level=L),
    "The correct order of their reactivity towards hydrolysis at room temperature is :"),
  opts("(D) &gt; (A) &gt; (B) &gt; (C)", "(A) &gt; (C) &gt; (B) &gt; (D)", "(D) &gt; (B) &gt; (A) &gt; (C)", "(A) &gt; (B) &gt; (C) &gt; (D)"),
  ["D"],
  p(r"Rate of hydrolysis is directly proportional to \(\delta\) positive charged present on carbon of C=O group.",
    "Rate of hydrolysis - Acid chloride &gt; Acid anhydride &gt; ester &gt; amide"))

at(8)

q(21, "Solutions",
  p(r"The vapour pressures of A and B at \(25^\circ\)C are 90 mm Hg and 15 mm Hg respectively. If A and B are mixed such that the mole fraction of A in the mixture is 0.6, then the mole fraction of B in the vapour phase is \(x \times 10^{-1}\). The value of x is __________. (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(P^\circ_A = 90\) &amp; \(P^\circ_B = 15\)",
    r"\(P_{total} = 90 \times 0.6 + (15)\,0.4 = 54 + 6 = 60\) mm of Hg",
    r"\(P_B = P_{total}\,Y_B = P^\circ_B Y_B\)",
    r"\(Y_B = \dfrac{15 \times 0.4}{60} = 0.1 = 1 \times 10^{-1}\)",
    "Ans. 1"),
  note=SEC_B)

q(22, "Some Basic Concepts of Chemistry",
  p(r"4 g equimolar mixture of NaOH and \(\mathrm{Na_2CO_3}\) contains x g of NaOH and y g of \(\mathrm{Na_2CO_3}\). The value of x is ________ g. (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"Given (i) \(x + y = 4\)",
    r"(ii) \(\dfrac{X}{40} = \dfrac{Y}{106}\) [Equimolar]",
    r"\(Y = \left[\dfrac{106}{40}\right]X\)",
    r"So \(X + \dfrac{106}{40}X = 4\)",
    r"\(X + 2.065X = 4\)",
    r"\(3.65X = 4\)",
    r"\(X = 1.096\) gram."),
  note=SEC_B + " In the solution the source writes 2.065 for 106/40 (which is 2.65); the following steps and the answer 1.096 use 2.65.")

q(23, "Thermodynamics",
  p(r"For a given chemical reaction A \(\rightleftharpoons\) B at 300 K the free energy change is \(-49.4\ \mathrm{kJ\ mol^{-1}}\) and the enthalpy of reaction is \(51.4\ \mathrm{kJ\ mol^{-1}}\). The entropy change of the reaction is ________ \(\mathrm{JK^{-1}\ mol^{-1}}\). (Nearest integer)"),
  [], {"value": 336, "tolerance": 0},
  p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"\(-49.4 = 51.4 - T\Delta S^\circ\)",
    r"\(-\Delta S^\circ = -\left[\dfrac{49.4 + 51.4}{300}\right]\)",
    r"\(= 0.336\ \mathrm{kJ/K} = 336\ \mathrm{J/K}\)"),
  note=SEC_B)

at(9)

q(24, "The Solid State",
  p("Diamond has a three dimensional structure of C atoms formed by covalent bonds. The structure of diamond has face centred cubic lattice where 50% of the tetrahedral voids are also occupied by carbon atoms. The number of carbon atoms present per unit cell of diamond is ________."),
  [], {"value": 8, "tolerance": 0},
  p("In diamond carbon formed : FCC unit cell + 50% (TV) are occupied",
    r"effective number of atoms of carbon \(= 4 + 8 \times \dfrac{1}{2} = 8\)"),
  note=SEC_B)

q(25, "Structure of Atom",
  p(r"The wavelengths of electrons accelerated from rest through a potential difference of 40 kV is \(x \times 10^{-12}\) m. The value of x is ________. (Nearest integer)",
    r"Given : Mass of electron \(= 9.1 \times 10^{-31}\) kg",
    r"Charge on an electron \(= 1.6 \times 10^{-19}\) C",
    r"Planck's constant \(= 6.63 \times 10^{-34}\) Js"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\lambda = \dfrac{12.3}{\sqrt{V}}\)",
    r"\(V = 40 \times 10^3\)",
    r"\(\lambda = \dfrac{12.3}{\sqrt{40 \times 10^3}} = \dfrac{12.3}{2 \times 10^2}\)",
    r"\(= 0.0615\ \text{Å} = 6.15 \times 10^{-12}\) m",
    "Ans. 6"),
  note=SEC_B + " The source prints the charge of an electron in kg; corrected to C.")

q(26, "Surface Chemistry",
  p(r"100 ml 0.0018% (w/v) solution of \(\mathrm{Cl^-}\) ion was the minimum concentration of \(\mathrm{Cl^-}\) required to precipitate a negative sol in one h. The coagulating value of \(\mathrm{Cl^-}\) ion is ________. (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p("<strong>Coagulation value :</strong> The minimum concentration of electrolyte in millimoles required to cause coagulation of 1 lit. of colloidal solution",
    r"Given : 0.0018 gram \(\mathrm{Cl^-}\) present in 100 ml solution.",
    r"Coagulation value of \(\mathrm{Cl^-} = \dfrac{\left\{\dfrac{0.0018}{35.5} \times 10^3\right\}}{0.1} = 0.5070\)",
    "Ans. (1)"),
  note=SEC_B)

q(27, "Chemical Kinetics",
  p(r"\(\mathrm{PCl_5(g) \longrightarrow PCl_3(g) + Cl_2(g)}\)",
    r"In the above first order reaction the concentration of \(\mathrm{PCl_5}\) reduces from initial concentration 50 mol \(\mathrm{L^{-1}}\) to 10 mol \(\mathrm{L^{-1}}\) in 120 minutes at 300 K. The rate constant for the reaction at 300 K is \(x \times 10^{-2}\ \mathrm{min^{-1}}\). The value of x is ________.",
    "[Given log5 = 0.6989]"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{PCl_5(g) \longrightarrow PCl_3(g) + Cl_2(g)}\)",
    r"t = 0: 50 moles; t = 120 minutes: 10 mole",
    r"\(K = \dfrac{1}{t}\ln\left(\dfrac{a}{a-x}\right)\)",
    r"\(= \dfrac{2.303}{120}\log\left(\dfrac{50}{10}\right)\)",
    r"\(= \dfrac{2.303 \times 0.693}{120} = 0.0133\ \mathrm{minutes^{-1}}\)",
    r"\(= 1.33 \times 10^{-2}\ \mathrm{minutes^{-1}} \approx 1\ \mathrm{minutes^{-1}}\)"),
  note=SEC_B + " The solution uses 0.693 for log 5, while the question gives log 5 = 0.6989; the result (1.33, so x = 1) is the same.")

at(10)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p("When 0.15 g of an organic compound was analysed using Carius method estimation of bromine, 0.2397 g of AgBr was obtained. The percentage of bromine in the organic compound is ______. (Nearest integer)",
    "(Atomic mass : Silver = 108, Bromine = 80)"),
  [], {"value": 68, "tolerance": 0},
  p(r"Organic compound \(\xrightarrow{\mathrm{AgNO_3}}\) AgBr (0.15 gram gives 0.2397 gram)",
    r"Mole of AgBr \(= \left\{\dfrac{0.2397}{188}\right\}\)",
    r"Mole of \(\mathrm{Br^-} = \left\{\dfrac{0.2397}{188}\right\} \times 80 = 0.102\) gram",
    r"% of Bromine in organic \(= \left\{\dfrac{0.102}{0.15}\right\} \times 100 = 68\)",
    "Ans. 68"),
  note=SEC_B)

q(29, "Electrochemistry",
  p("Potassium chlorate is prepared by electrolysis of KCl in basic solution as shown by following equation.",
    r"\(\mathrm{6OH^- + Cl^- \longrightarrow ClO_3^- + 3H_2O + 6e^-}\)",
    r"A current of xA has to be passed for 10 h to produce 10.0 g of potassium chlorate. The value of x is _______. (Nearest integer)",
    r"(Molar mass of \(\mathrm{KClO_3} = 122.6\ \mathrm{g\ mol^{-1}}\), F = 96500 C)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{6OH^- + Cl^- \longrightarrow ClO_3^- + 3H_2O + 6e^-}\)",
    r"\(w = \left[\dfrac{E}{96500}\right] i \times t\)",
    r"\(10 = \left[\dfrac{122.6}{6 \times 96500}\right] x \times 10 \times 60 \times 60\)",
    r"\(x = 1.31\) A",
    "Ans. 1"),
  note=SEC_B)

at(11)

q(30, "Coordination Compounds",
  p(r"An aqueous solution of \(\mathrm{NiCl_2}\) was heated with excess sodium cyanide in presence of strong oxidizing agent to form \(\mathrm{[Ni(CN)_6]^{2-}}\). The total change in number of unpaired electron on metal centre is _______ ."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{NiCl_2 \Rightarrow Ni^{2+} \Rightarrow 3d^8}\): three paired d orbitals and two orbitals with one unpaired electron each (\(\uparrow\downarrow\ \uparrow\downarrow\ \uparrow\downarrow\ \uparrow\ \uparrow\))",
    "Unpaired electron n = 2",
    r"\(\mathrm{[Ni(CN)_6]^{2-} \Rightarrow Ni^{4+} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,2,2},\ e_g^{0,0}}\)",
    "unpaired electron = 0",
    "difference in unpaired electron = 2"),
  note=SEC_B)

paper.save()
