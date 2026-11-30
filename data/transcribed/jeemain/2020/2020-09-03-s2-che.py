"""3 Sep 2020 Shift 2, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s2-che")
q, img, at = paper.q, paper.img, paper.at
L = 215

at(3)

q(1, "Environmental Chemistry",
  p("The incorrect statement(s) among (a) – (d) regarding acid rain is (are):",
    "(a) It can corrode water pipes", "(b) It can damage structures made up of stone.",
    "(c) It cannot cause respiratory ailments in animals", "(d) It is not harmful for trees"),
  opts("(a), (c) and (d)", "(b), (c) and (d)", "(a), (b) and (d)", "(c) only"),
  ["B"],
  p("(B) It is harmful for trees and plants", "(C) It causes breathing problem in human being and animals"))

q(2, "Chemical Kinetics",
  p(r"For the reaction \(\mathrm{2A + 3B + \frac{3}{2}C \to 3P}\), which statement is correct?"),
  opts(r"\(\frac{dn_A}{dt} = \frac{2}{3}\frac{dn_B}{dt} = \frac{3}{4}\frac{dn_C}{dt}\)",
       r"\(\frac{dn_A}{dt} = \frac{dn_B}{dt} = \frac{dn_C}{dt}\)",
       r"\(\frac{dn_A}{dt} = \frac{2}{3}\frac{dn_B}{dt} = \frac{4}{3}\frac{dn_C}{dt}\)",
       r"\(\frac{dn_A}{dt} = \frac{3}{2}\frac{dn_B}{dt} = \frac{3}{4}\frac{dn_C}{dt}\)"),
  ["C"],
  p(r"For a given reaction, rate \(= -\frac{1}{2}\frac{dn_A}{dt} = -\frac{1}{3}\frac{dn_B}{dt} = -\frac{2}{3}\frac{dn_C}{dt}\)",
    r"rate \(= \frac{dn_A}{dt} = \frac{2}{3}\frac{dn_B}{dt} = \frac{4}{3}\frac{dn_C}{dt}\)"))

q(3, "Amines",
  p(r"Three isomers A, B and C (mol. formula \(\mathrm{C_8H_{11}N}\)) give the following results:",
    img(3, 3, (170, 1175, 780, 1268), "A and C undergo diazotization to give P and Q, which on (i) hydrolysis and (ii) oxidation with KMnO4/H+ give R (product of A) and S (product of C)", level=L),
    "R has lower boiling point than S",
    r"B \(\xrightarrow{\mathrm{C_6H_5SO_2Cl}}\) alkali-insoluble product",
    "A, B and C, respectively, are:"),
  opts(img(3, 4, (200, 115, 730, 260), "option 1: three aromatic amines drawn side by side: a ring with NH2 and CH2CH3 on adjacent carbons, a ring with CH2NH2 and CH3, and a ring with NH2 and CH2CH3", level=L),
       img(3, 4, (200, 262, 730, 396), "option 2: three aromatic amines: a ring with CH2CH3 and NH2, N-methylbenzylamine (ring with CH2NHCH3), and a ring with NH2 and CH2CH3 on adjacent carbons", level=L),
       img(3, 4, (200, 400, 760, 523), "option 3: three aromatic amines: a ring with CH2CH3 and NH2, N-ethylaniline (ring with NHCH2CH3), and a ring with NH2 and CH2CH3 on adjacent carbons", level=L),
       img(3, 4, (200, 528, 730, 648), "option 4: 2-ethylaniline (NH2 and CH2CH3 on adjacent carbons), N-methylbenzylamine (ring with CH2NHCH3), and 4-ethylaniline (NH2 and CH2CH3 on opposite carbons)", level=L)),
  ["D"],
  p(img(3, 4, (170, 705, 1040, 1405), "A (2-ethylaniline) with HNO2 at 0-5 C gives the diazonium salt P, hydrolysis gives 2-ethylphenol and KMnO4/H+ gives salicylic acid R; B (N-methylbenzylamine) with C6H5SO2Cl (Hinsberg reagent) gives Ph-CH2-N(CH3)-SO2-Ph, insoluble in alkali; C (4-ethylaniline) gives the diazonium salt, then 4-ethylphenol, then with KMnO4/H+ the hydroxy acid S", level=L)))

at(5)

q(4, "Classification of Elements and Periodicity in Properties",
  p(r"The five successive ionization enthalpies of an element are 800, 2427, 3658, 35024 and 32824 kJ \(\mathrm{mol^{-1}}\). The number of valence electrons in the element is:"),
  opts("4", "3", "5", "2"),
  ["B"],
  p(r"As difference in \(3^{rd}\) and \(4^{th}\) ionisation energies is high so atom contains 3 valence electrons."))

q(5, "Aldehydes, Ketones and Carboxylic Acids",
  p("The increasing order of the reactivity of the following compounds in nucleophile addition reaction is:",
    "Propanal, Benzaldehyde, Propanone, Butanone"),
  opts("Benzaldehyde &gt; Butanone &lt; Propanone &lt; Propanal",
       "Butanone &lt; Propanone &lt; Benzaldehyde &lt; Propanal",
       "Benzaldehyde &lt; Propanal &lt; Propanone &lt; Butanone",
       "Propanal &lt; Propanone &lt; Butanone &lt; Benzaldehyde"),
  ["B"],
  p(r"Rate of NAR \(\propto\) \(-I\), \(-M\) effect on substrate.",
    r"(1) \(\mathrm{CH_3CH_2CH{=}O}\) (propanal), (2) \(\mathrm{CH_3COCH_3}\) (propanone), (3) \(\mathrm{CH_3COCH_2CH_3}\) (butanone), (4) \(\mathrm{Ph{-}CHO}\)",
    "1 &gt; 4 &gt; 2 &gt; 3"))

q(6, "Equilibrium",
  p("100 mL of 0.1 M HCl is taken in a beaker and to it 100 mL of 0.1 M NaOH is added in steps of 2 mL and the pH is continuously measured. Which of the following graphs correctly depicts the change in pH?"),
  opts(img(6, 5, (170, 875, 450, 1085), "option 1: pH against volume of NaOH, a rising S-shaped curve that starts below the dashed pH 7 line and rises steeply through pH 7 to level off above it", level=L),
       img(6, 5, (600, 875, 870, 1085), "option 2: pH against volume of NaOH, a straight line rising from the origin through the dashed pH 7 line", level=L),
       img(6, 5, (170, 1095, 450, 1305), "option 3: pH against volume of NaOH, a rising S-shaped curve that starts well below pH 7 and levels off at pH 7", level=L),
       img(6, 5, (600, 1095, 870, 1305), "option 4: pH against volume of NaOH, a falling S-shaped curve from pH 7 down to a low flat level", level=L)),
  ["A"],
  p("At equivalence point pH is 7 and pH increases with addition of NaOH so correct graph is (1)."))

at(6)

q(7, "Haloalkanes and Haloarenes",
  p(r"The decreasing order of reactivity of the following compounds towards nucleophilic substitution (\(\mathrm{S_N2}\)) is:",
    img(7, 6, (170, 190, 990, 415), "four benzyl chlorides: (I) C6H5CH2Cl; (II) CH2Cl on a ring with two NO2 groups on adjacent carbons (2,3); (III) CH2Cl on a ring with NO2 groups at the 3 and 4 positions; (IV) CH2Cl on a ring with NO2 groups at the two meta positions (3,5)", level=L)),
  opts(r"(II) &gt; (III) &gt; (I) &gt; (IV)", r"(II) &gt; (III) &gt; (IV) &gt; (I)",
       r"(III) &gt; (II) &gt; (IV) &gt; (I)", r"(IV) &gt; (II) &gt; (III) &gt; (I)"),
  ["B"],
  p(r"\(\mathrm{S_N2}\) reaction depend upon \(-I\), \(-M\) effect on substrate. On increase \(-I\), \(-M\) effect rate of \(\mathrm{S_N2}\) reaction increase."))

q(8, "Structure of Atom",
  p(r"Consider the hypothetical situation where the azimuthal quantum number, \(l\), takes values \(0, 1, 2, \ldots, n+1\), where \(n\) is the principal quantum number. Then, the element with atomic number:"),
  opts("6 has a 2p-valence subshell", "9 is the first alkali metal", "8 is the first noble gas", "13 has a half-filled valence subshell"),
  ["D"],
  p(r"For \(n = 1\), value of \(\ell = 0, 1, 2\)",
    r"For \(n = 2\), value of \(\ell = 0, 1, 2, 3\)",
    r"So, according to \(n + l\) rule the filling order of subshells will be: 1s 1p 2s 1d 2p 3s 2d 3p 4s ........",
    r"(1) \(1^{st}\) noble gas will have configuration \(1s^2\,1p^6\) so atomic number will be 8.",
    r"(2) \(1^{st}\) alkali metal will have electronic configuration \(\Rightarrow 1s^1 \Rightarrow (Z = 1)\)",
    r"(3) Electronic configuration of C (\(Z = 6\)) \(\Rightarrow 1s^2\,1p^4\)",
    r"(4) \(Z = 13\), Electronic configuration \(= 1s^2\,1p^6\,2s^2\,1d^3\)",
    "So it will not have half-filled electronic configuration."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 3)",
  note="Checked on review: the current answer (4) is wrong. With l = 0 to n+1 the filling order is 1s 1p 2s 1d 2p 3s, so Z = 13 is 1s2 1p6 2s2 1d3 (a d subshell half-fills at 5). Z = 8 (1s2 1p6) is the first noble gas, option (3), Resonance's key; but Z = 9 (1s2 1p6 2s1) is then the first alkali metal by the same analogy (Li after He), so option (2) is also defensible. Human: check the final NTA key for 3 Sep 2020 Shift 2 Q8; set ['C'] if it is (3), ['B', 'C'] if both were accepted. The solution's numbering (1)-(4) does not follow the option order.")

at(7)

q(9, "Surface Chemistry",
  p("An ionic micelle is formed on the addition of:"),
  opts(img(9, 7, (195, 160, 445, 295), "excess water added to the ionic liquid 1,3-dimethylimidazolium hexafluorophosphate: an imidazolium ring with N-CH3 groups and N+, with PF6- as the anion", level=L),
       "liquid diethyl ether to aqueous NaCl solution",
       img(9, 7, (205, 328, 660, 468), "excess water added to an ionic liquid: 1,3-dimethylimidazolium cation with a long straight alkyl chain carrying a sulfate group, the SO4- anion", level=L),
       "Sodium stearate to pure toluene"),
  ["C"],
  p(img(9, 7, (180, 545, 630, 690), "excess water added to the ionic liquid: 1,3-dimethylimidazolium cation with a long hydrophobic alkyl chain ending in a sulfate (SO4-) group", level=L),
    "Due to presence of hydrophobic chain it forms micelle."))

q(10, "Coordination Compounds",
  p(r"The d-electron configuration of \(\mathrm{[Ru(en)_3]Cl_2}\) and \(\mathrm{[Fe(H_2O)_6]Cl_2}\), respectively are:"),
  opts(r"\(t_{2g}^6 e_g^0\) and \(t_{2g}^4 e_g^2\)", r"\(t_{2g}^4 e_g^2\) and \(t_{2g}^4 e_g^2\)",
       r"\(t_{2g}^6 e_g^0\) and \(t_{2g}^6 e_g^0\)", r"\(t_{2g}^4 e_g^2\) and \(t_{2g}^6 e_g^0\)"),
  ["A"],
  p(r"\(\mathrm{[Ru(en)_3]Cl_2} \Rightarrow \mathrm{Ru^{2+}} = 4d^6 = t_{2g}^6, e_g^0\)",
    r"\(\mathrm{[Fe(H_2O)_6]^{2+}} \Rightarrow \mathrm{Fe^{2+}} = 3d^6 = t_{2g}^4, e_g^2\)",
    "So, correct answer is (1)."))

q(11, "Some Basic Concepts of Chemistry",
  p("The strengths of 5.6 volume hydrogen peroxide (of density 1 g/mL) in terms of mass percentage and molarity (M) respectively, are:",
    "(Take molar mass of hydrogen peroxide as 34 g/mol)"),
  opts("1.7 and 0.5", "0.85 and 0.5", "1.7 and 0.25", "0.85 and 0.25"),
  ["A"],
  p(r"For \(\mathrm{H_2O_2}\)",
    r"Molarity \(= \frac{\text{Volume strength}}{11.2} = \frac{5.6}{11.2} = 0.5\) M",
    r"Molarity \(= \frac{\%(w/w) \times 10 \times d}{\text{GMM}}\)",
    r"\(0.5 = \frac{\%(w/w) \times 10 \times 1}{34}\)",
    r"\(\%(w/w) = \frac{0.5 \times 34}{10} = 1.7\)"))

at(8)

q(12, "Chemical Bonding and Molecular Structure",
  p("Consider the following molecules and statements related to them:",
    img(12, 8, (170, 195, 830, 358), "(A) salicylic acid, 2-hydroxybenzoic acid: a benzene ring with OH and COOH on adjacent carbons; (B) 4-hydroxybenzoic acid: a benzene ring with OH and COOH on opposite carbons", level=L),
    "(a) (B) is more likely to be crystalline than (A)", "(b) (B) has higher boiling point than (A)",
    "(c) (B) dissolves more readily than (A) in water", "Identify the correct option from below:"),
  opts("only (a) is true", "(a) and (b) are true", "(b) and (c) are true", "(a) and (c) are true"),
  ["B"],
  p("Due to inter molecular H-Bonding in B, than A, B is more soluble and having more B.P point than A."),
  status="NEEDS_REVIEW",
  note="Checked on review: all three statements look true. (B) has intermolecular H-bonding, so it is more crystalline (m.p. 214 vs 159 C) and higher boiling, and it H-bonds with water more readily (solubility about 5 g/L vs 2.2 g/L for salicylic acid), while (A) is held by intramolecular H-bonding. No option lists (a), (b) and (c) together. Human: check the final NTA key; if it stays (2), keep (2), otherwise mark the question BONUS.")

q(13, "The d- and f-Block Elements",
  p("The incorrect statement is:"),
  opts("Manganate and permanganate ions are tetrahedral", "Manganate and permanganate ions are paramagnetic",
       r"In manganate and permanganate ion, the \(\pi\)-bonding takes place by overlap of p-orbitals of oxygen and d-orbitals of manganese",
       "Manganate ion is green in colour and permanganate ion is purple in colour"),
  ["B"],
  p(img(13, 8, (170, 925, 880, 1140), "manganate MnO4 2- (Mn at +6) and permanganate MnO4 - (Mn at +7), each drawn with Mn bonded to four O atoms: two O=Mn double bonds and two O- singles in manganate, three O=Mn double bonds and one O- in permanganate", level=L),
    r"Manganate \(\mathrm{MnO_4^{2-}}\): paramagnetic, green in colour, tetrahedral and contains \(p\pi\)-\(d\pi\) bond.",
    r"Permanganate \(\mathrm{MnO_4^-}\): diamagnetic, purple in colour, tetrahedral and contains \(p\pi\)-\(d\pi\) bond."))

at(9)

q(14, "Coordination Compounds",
  p(r"Complex A has a composition of \(\mathrm{H_{12}O_6Cl_3Cr}\). If the complex on treatment with conc. \(\mathrm{H_2SO_4}\) loses 13.5% of its original mass, the correct molecular formulas of A is:",
    "[Given : atomic mass of Cr = 52 amu and Cl = 35 amu]"),
  opts(r"\(\mathrm{[Cr(H_2O)_6]Cl_3}\)", r"\(\mathrm{[Cr(H_2O)_4Cl_2]Cl \cdot 2H_2O}\)",
       r"\(\mathrm{[Cr(H_2O)_3Cl_3] \cdot 3H_2O}\)", r"\(\mathrm{[Cr(H_2O)_5Cl]Cl_2 \cdot H_2O}\)"),
  ["B"],
  p(r"Conc. \(\mathrm{H_2SO_4}\) acts as dehydrating agent.",
    "Molar mass of given complex = 266.5 g/mol.",
    r"On treating with conc. \(\mathrm{H_2SO_4}\) the mass lost by the complex \(= \frac{13.5}{100}(266.5) \approx 36\) g \(= 2\) moles of \(\mathrm{H_2O}\)",
    r"Formula of the complex \(= \mathrm{[Cr(H_2O)_4Cl_2]Cl \cdot 2H_2O}\)"))

q(15, "States of Matter",
  p(r"A mixture of one mole each of \(\mathrm{H_2}\), He and \(\mathrm{O_2}\) each are enclosed in a cylinder of volume V at temperature T. If the partial pressure of \(\mathrm{H_2}\) is 2 atm, the total pressure of the gases in the cylinder is:"),
  opts("22 atm", "14 atm", "6 atm", "38 atm"),
  ["C"],
  p(r"\(P_{gas} = \frac{n_{gas}RT}{V}\)",
    r"as n, T and V constant so \(P_{H_2} = P_{O_2} = P_{He} = 2\) atm",
    r"So, \(P_{Total} = P_{H_2} + P_{O_2} + P_{He} = 6\) atm"))

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p("The compound A in the following reactions is:",
    img(16, 9, (165, 1050, 830, 1335), "A reacts with (i) CH3MgBr/H2O then (ii) conc. H2SO4 with heat to give B; B with (i) O3 then (ii) Zn/H2O gives C + D; C with (i) conc. KOH then (ii) heat gives potassium benzoate, C6H5-COO- K+, plus benzyl alcohol, C6H5-CH2OH", level=L),
    img(16, 10, (165, 118, 630, 215), "D with Ba(OH)2 and heat gives (CH3)2C=CH-CO-CH3", level=L)),
  opts(r"\(\mathrm{C_6H_5{-}CO{-}CH(CH_3)_2}\)", r"\(\mathrm{C_6H_5{-}CH_2{-}CO{-}CH_3}\)",
       r"\(\mathrm{C_6H_5{-}CO{-}CH_2CH_3}\)", r"\(\mathrm{C_6H_5{-}CO{-}CH_3}\)"),
  ["B"],
  p(img(16, 10, (170, 560, 1030, 935), "A, C6H5-CH2-CO-CH3, with (i) CH3MgBr and (ii) H3O+ gives the tertiary alcohol C6H5-CH2-C(OH)(CH3)2, which with conc. H2SO4 and heat gives B, C6H5-CH=C(CH3)2; ozonolysis with O3 and Zn/H2O gives C, benzaldehyde, and D, acetone; D with Ba(OH)2 and heat undergoes aldol condensation to (CH3)2C=CH-CO-CH3; C with conc. KOH and heat gives Ph-COO-K+ and Ph-CH2-OH", level=L)))

at(10)

q(17, "Classification of Elements and Periodicity in Properties",
  p("Among the statement (I – IV), the correct ones are:",
    "(I) Be has smaller atomic radius compared to Mg.", "(II) Be has higher ionization enthalpy than Al.",
    "(III) Charge/radius ratio of Be is greater than that of Al.", "(IV) Both Be and Al form mainly covalent compounds."),
  opts("(II), (III) and (IV)", "(I), (III) and (IV)", "(I), (II) and (III)", "(I), (II) and (IV)"),
  ["D"],
  p("Charge / radius ratio of Be and Al is same because of diagonal relationship. Remaining statements are correct."))

at(11)

q(18, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction:",
    img(18, 11, (170, 175, 870, 308), "a fused tricyclic ring system (a benzene ring fused to two six-membered rings) with four OH groups labelled: d, the phenolic OH on the benzene ring; c, a secondary OH on the top carbon of the middle ring; b, a tertiary OH next to a CH3 on the right-hand ring; and a, the OH at the end of a CH=CH-CH2-OH side chain; treated with chromic anhydride to give P", level=L),
    "The product 'P' gives positive ceric ammonium nitrate test. This is because of the presence of which of these –OH group(s)?"),
  opts("(b) only", "(d) only", "(b) and (d)", "(c) and (d)"),
  ["A"],
  p(img(18, 11, (165, 440, 945, 600), "the same ring system with chromic anhydride gives product P: the secondary OH (c) becomes C=O, the CH2OH side chain becomes CH=CH-COOH, while the phenolic OH and the tertiary OH next to the CH3 remain", level=L),
    r"\(3^\circ\) Alcohol gives Red colour with ceric ammonium nitrate"))

q(19, "Chemistry in Everyday Life",
  p("Match the following drugs with their therapeutic actions:",
    "(i) Ranitidine", "(ii) Nardil (Phenelzine)", "(iii) Chloramphenicol", "(iv) Dimetane (Brompheniramine)",
    "(a) Antidepressant", "(b) Antibiotic", "(c) Antihistamine", "(d) Antacid", "(e) Analgesic"),
  opts("(i)-(a); (ii)-(c); (iii)-(b); (iv)-(e);", "(i)-(d); (ii)-(c); (iii)-(a); (iv)-(e);",
       "(i)-(d); (ii)-(a); (iii)-(b); (iv)-(c);", "(i)-(e); (ii)-(a); (iii)-(c); (iv)-(d);"),
  ["C"],
  p(img(19, 11, (165, 1000, 730, 1385), "structures of ranitidine (a furan ring with a Me2N-CH2 group and a CH2-S-CH2CH2-NH-C(=CH(NO2))-NHMe chain), an antacid; phenelzine (Nardil), C6H5-CH2CH2-NHNH2, an antidepressant; and chloramphenicol, O2N-C6H4-CH(OH)-CH(NHCOCHCl2)-CH2OH, an antibiotic", level=L),
    img(19, 12, (170, 118, 600, 358), "brompheniramine (Dimetapp, Dimetane): a pyridine ring and a 4-bromophenyl ring on one carbon carrying a CH2CH2N(CH3)2 chain, an antihistamine", level=L)))

at(12)

q(20, "Haloalkanes and Haloarenes",
  p("The major product in the following reaction is:",
    img(20, 12, (240, 420, 555, 555), "a branched skeletal alkyl iodide (iodine on a secondary carbon next to a carbon bearing a methyl branch) heated with t-BuOH", level=L)),
  opts(img(20, 12, (225, 580, 350, 685), "option 1: a skeletal alkene with a tetrasubstituted-looking C=C in the middle of the chain and an ethyl end", level=L),
       img(20, 12, (415, 560, 600, 685), "option 2: the ether, the same carbon skeleton with an Ot-Bu group on the third carbon", level=L),
       img(20, 12, (630, 575, 765, 685), "option 3: a branched skeletal alkene with the C=C at the end of the chain", level=L),
       img(20, 12, (850, 580, 1005, 685), "option 4: a skeletal alkene with the C=C in the chain and a methyl branch below it", level=L)),
  ["A"],
  p(img(20, 12, (170, 725, 1030, 810), "E1 reaction in t-BuOH: the starting iodide ionises to a secondary carbocation, a 1,2-hydride shift gives a tertiary carbocation, and loss of a proton gives the more substituted alkene", level=L)))

at(13)

q(21, "Electrochemistry",
  p(r"An acidic solution of dichromate is electrolyzed for 8 minutes using 2A current. As per the following equation \(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \to 2Cr^{3+} + 7H_2O}\)",
    r"The amount of \(\mathrm{Cr^{3+}}\) obtained was 0.104 g. The efficiency of the process (in%) is (Take : F = 96000 C, At. mass of chromium = 52)"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"Charge \((q) = it = 2 \times 8 \times 60 = 960\) C",
    r"\(\frac{960}{96000} = 0.01\) F",
    r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \longrightarrow 2Cr^{3+} + 7H_2O}\): 0.01 F gives \(\frac{1}{3} \times 0.01\) mole of \(\mathrm{Cr^{3+}}\)",
    r"Theoritical mass of \(\mathrm{Cr^{3+}} = \frac{1}{3} \times \frac{960}{96000} \times 52 = 0.173\) g",
    r"So, efficiency \(= \frac{w_{actual}}{w_{Theoritical}} \times 100 = \frac{0.104}{0.173} \times 100 = 60\%\)"),
  key="Verified on review (printed key: 60)",
  note="The question printed F = 960000 C, a misprint for 96000 C (the value the solution uses), and the working printed 600/96000 for 960/96000; both are corrected. 960 C = 0.01 F gives 0.01/3 mol = 0.173 g of Cr3+, so efficiency = 0.104/0.173 = 60% (60 also with F = 96500).")

q(22, "Biomolecules",
  p(r"The number of \(\mathrm{>C{=}O}\) groups present in a tripeptide Asp – Glu – Lys is"),
  [],
  {"value": 5, "tolerance": 0},
  p("Asp – Glu – Lys tripeptide is:",
    img(22, 13, (170, 825, 620, 925), "tripeptide Asp-Glu-Lys drawn as H2N-CH(CH2-COOH)-C(=O)-NH-CH(CH2-CH2-COOH)-C(=O)-NH-CH2-COOH with a (CH2)4-NH2 side chain hanging from the last carbon", level=L),
    "No. of CO group = 5"),
  note="The solution's drawing ends the chain with -NH-CH2-COOH and hangs the (CH2)4-NH2 side chain below it, a drawing slip; the count of 5 is unaffected.")

at(13)

q(23, "Solutions",
  p(r"If 250 \(\mathrm{cm^3}\) of an aqueous solution containing 0.73 g of a protein A is isotonic with one litre of another aqueous solution containing 1.65 g of a protein B, at 298 K, the ratio of the molecular masses of A and B is_______ \(\times 10^{-2}\) (to the nearest integer)"),
  [],
  {"value": 177, "tolerance": 0},
  p("For isotonic solution",
    r"\(i_1C_1 = i_2C_2\) {For protein \(i = 1\)}",
    r"\(C_1 = C_2\)",
    r"\(\Rightarrow \frac{0.73 \times 1000}{M_A \times 250} = \frac{1.65}{M_B \times 1}\)",
    r"\(\frac{M_A}{M_B} = \frac{0.73 \times 4}{1.65} = 1.77 = 177 \times 10^{-2}\)"))

at(14)

q(24, "The p-Block Elements",
  p("The volume (in mL) of 0.1 N NaOH required to neutralise 10 mL of 0.1 N phosphinic acid is"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Phosphinic acid is hypo phosphorous acid (\(\mathrm{H_3PO_2}\)).",
    r"\(\mathrm{NaOH + H_3PO_2 \longrightarrow NaH_2PO_2 + H_2O}\)",
    "For neutralization",
    r"\((N_1V_1)_{acid} = (N_2V_2)_{base}\)",
    r"\(0.1 \times 10 = 0.1 \times (V_{mL})_{NaOH}\)",
    r"\(V_{NaOH} = 10\) mL"))

q(25, "Some Basic Concepts of Chemistry",
  p(r"6.022 \(\times 10^{22}\) molecules are present in 10g of a substance 'x'. The molarity of a solution containing 5 g of substance 'x' in 2 L solution is_________ \(\times 10^{-3}\)."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Number of mole of X \(= \frac{6.022 \times 10^{22}}{6.022 \times 10^{23}} = \frac{10}{\text{Molar mass of X}}\)",
    "So molar mass of X = 100g",
    r"Molarity \(= \frac{5}{100 \times 2} = 0.025\) M",
    "Ans. = 0.025 M",
    r"M = \(25 \times 10^{-3}\)",
    "So P = 25"),
  key="Verified on review (printed key: 25)",
  note="The question printed 0.023 x 10^22 molecules, with the leading 6 lost; it is restored to 6.022 x 10^22, the value the solution uses. That is 0.1 mol in 10 g, so M = 100 g/mol and 5 g in 2 L is 0.025 M = 25 x 10^-3.")

paper.save()
