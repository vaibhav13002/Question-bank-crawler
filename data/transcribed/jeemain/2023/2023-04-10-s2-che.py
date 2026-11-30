"""10 Apr 2023 Shift 2, Chemistry (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-10-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Alcohols, Phenols and Ethers",
  p("Incorrect method of preparation for alcohols from the following is:"),
  opts("Hydroboration-oxidation of alkene.", "Reaction of Ketone with RMgBr followed by hydrolysis.",
       "Reaction of alkyl halide with aqueous NaOH.", "Ozonolysis of alkene."),
  ["D"],
  p("In ozonolysis of alkene reaction aldehyde or ketones are formed as product."))

q(62, "Coordination Compounds",
  p("The correct order of the number of unpaired electrons in the given complexes is",
    r"A. \(\mathrm{[Fe(CN)_6]^{3-}}\)", r"B. \(\mathrm{[FeF_6]^{3-}}\)", r"C. \(\mathrm{[CoF_6]^{3-}}\)",
    r"D. \(\mathrm{[Cr(oxalate)_3]^{3-}}\)", r"E. \(\mathrm{[Ni(CO)_4]}\)",
    "Choose the correct answer from the options given below:"),
  opts(r"A \(\lt\) E \(\lt\) D \(\lt\) C \(\lt\) B", r"E \(\lt\) A \(\lt\) B \(\lt\) D \(\lt\) C",
       r"E \(\lt\) A \(\lt\) D \(\lt\) C \(\lt\) B", r"A \(\lt\) E \(\lt\) C \(\lt\) B \(\lt\) D"),
  ["C"],
  p(r"E \(\longrightarrow\) n = 0, A \(\longrightarrow\) n = 1, D \(\longrightarrow\) n = 3, C \(\longrightarrow\) n = 4, B \(\longrightarrow\) n = 5"))

q(63, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The decreasing order of hydride affinity for following carbocations is:",
    img(63, 2, (170, 785, 380, 1115), "four carbocations. A: CH2=CH-C+(CH3)-CH3, an allylic tertiary cation. B: triphenylmethyl cation, C6H5-C+(C6H5)-C6H5. C: tert-butyl cation, H3C-C+(CH3)-CH3. D: tricyclopropylmethyl cation, a carbon bearing a positive charge attached to three cyclopropyl rings"),
    "Choose the correct answer from the options given below:"),
  opts("C, A, D, B", "A, C, D, B", "C, A, B, D", "A, C, B, D"),
  ["C"],
  p("Greater the hydride affinity, lesser the stability of carbocation."))

at(3)

q(64, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius tube, an organic compound 'X' is treated with sodium peroxide to form a mineral acid 'Y'. The solution of \(\mathrm{BaCl_2}\), is added to 'Y' to form a precipitate 'Z'. 'Z' is used for the quantitative estimation of an extra element. 'X' could be"),
  opts("A nucleotide", "Chioroxylenol", "Methionine", "Cytosine"),
  ["C"],
  p(r"Methionine has 'S', and 'S' with fuming \(\mathrm{HNO_3}\) get oxidised to \(\mathrm{SO_4^{2-}}\) ion, which gives while ppt with \(\mathrm{BaCl_2}\).",
    r"Methionine: \(\mathrm{H_3C{-}S{-}CH_2{-}CH_2{-}CH(NH_3^+){-}COO^-}\)"))

q(65, "Chemistry in Everyday Life",
  p("The reaction used for preparation of soap from fat is :"),
  opts("reduction reaction", "an addition reaction", "alkaline hydrolysis reaction", "an oxidation reaction"),
  ["C"],
  p("Formation of soap by the alkaline hydrolysis of fat is called saponification."))

q(66, "Polymers",
  p("Buna-S can be represented as:"),
  opts(img(66, 3, (195, 650, 630, 745), "a polymer repeat unit in square brackets with subscript n: CH2-CH=CH-CH=C(C6H5)-CH2"),
       img(66, 3, (195, 750, 640, 845), "a polymer repeat unit in square brackets with subscript n: CH2-CH=C(C6H5)-CH=CH-CH2"),
       img(66, 3, (195, 850, 640, 935), "a polymer repeat unit in square brackets with subscript n: CH=CH-CH=CH-CH(C6H5)-CH2"),
       img(66, 3, (195, 945, 640, 1035), "a polymer repeat unit in square brackets with subscript n: CH2-CH=CH-CH2-CH(C6H5)-CH2")),
  ["D"],
  p(r"1,3-butadiene \(\mathrm{CH_2{=}CH{-}CH{=}CH_2}\) + styrene \(\mathrm{C_6H_5{-}CH{=}CH_2}\) \(\longrightarrow\) \(\mathrm{[{-}CH_2{-}CH{=}CH{-}CH_2{-}CH(C_6H_5){-}CH_2{-}]_n}\)"))

q(67, "Classification of Elements and Periodicity in Properties",
  p("The correct order of metallic character is"),
  opts("Be > Ca > K", "Ca > K > Be", "K > Ca > Be", "K > Be > Ca"),
  ["C"],
  p("Li, Na, K, Rb, Cs, Fr and Be, Mg, Ca, Sr, Ba, Ra: metallic character increases down a group and increases from right to left across the period (Be towards Li)."))

at(4)

q(68, "Coordination Compounds",
  p("Match List I with List II",
    r"<strong>List I (Complex)</strong>", r"A. \(\mathrm{[Ti(H_2O)_6]^{2+}}\)", r"B. \(\mathrm{[V(H_2O)_6]^{2+}}\)",
    r"C. \(\mathrm{[Mn(H_2O)_6]^{3+}}\)", r"D. \(\mathrm{[Fe(H_2O)_6]^{3+}}\)",
    r"<strong>List II (Crystal Field Splitting energy (\(\Delta_o\)))</strong>", r"I. \(-1.2\)", r"II. \(-0.6\)", "III. 0", r"IV. \(-0.8\)",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-IV, B-I, C-II, D-III", "A-II, B-IV, C-I, D-III", "A-IV, B-I, C-III, D-II"),
  ["B"],
  p(r"\(\mathrm{[Ti(H_2O)_6]^{2+}}\) : ON of Ti = +2, \(\mathrm{Ti^{+2}}\) = 3d² (\(t_{2g}^{1,1,0}\), \(e_g^{0,0}\)), C.F.S.E = \(-0.8\,\Delta_o\)",
    r"\(\mathrm{[V(H_2O)_6]^{2+}}\) : ON of V = +2, \(\mathrm{V^{+2}}\) = 3d³ (\(t_{2g}^{1,1,1}\), \(e_g^{0,0}\)), C.F.S.E = \(-1.2\,\Delta_o\)",
    r"\(\mathrm{[Mn(H_2O)_6]^{3+}}\) : ON of Mn = +3, \(\mathrm{Mn^{+3}}\) = 3d⁴ (W.F.L), \(t_{2g}^{1,1,1}\), \(e_g^{1,0}\), C.F.S.E = \((-1.2 + 0.6)\,\Delta_o = -0.6\,\Delta_o\)",
    r"\(\mathrm{[Fe(H_2O)_6]^{3+}}\) : ON of Fe = +3 (W.F.L) \(\Rightarrow\) 3d⁵, \(t_{2g}^{1,1,1}\), \(e_g^{1,1}\), C.F.S.E = 0"),
  note="The printed working writes the eg occupation of Mn3+ as e_g^{0,0}; for 3d4 in a weak field it is e_g^{1,0}, which is what the printed C.F.S.E. (-0.6) uses. Written as e_g^{1,0}.")

at(5)

q(69, "Amines",
  p("In the reaction given below :",
    img(69, 5, (170, 170, 580, 320), "a compound H2N-C(=O)-CH(CH3)-C(=CH2)-C(=O)-CH2-CH3 (a primary amide attached to a carbon bearing a methyl group, then a carbon with an exocyclic methylene, then a ketone with an ethyl group) treated with (i) LiAlH4, (ii) H3O+ to give X"),
    "The Product 'X' is:"),
  opts(img(69, 5, (195, 320, 500, 440), "zigzag chain with H2N at the left end, an OH on the second carbon, a methyl branch, and an OH on a later carbon near the ethyl end; no double bond"),
       img(69, 5, (635, 340, 945, 440), "zigzag chain with H2N-CH2 at the left end, a methyl branch, a carbon with an exocyclic methylene (=CH2) and a CH(OH) carbon next to the ethyl group"),
       img(69, 5, (195, 440, 495, 575), "zigzag chain with H2N at the left end, a carbon bearing OH, a methyl branch, a carbon with an exocyclic methylene (=CH2) and a CH(OH) carbon next to the ethyl group"),
       img(69, 5, (635, 455, 950, 575), "saturated zigzag chain with H2N-CH2 at the left end, two methyl branches and an OH on a carbon near the ethyl end")),
  ["B"],
  p(img(69, 5, (170, 666, 580, 758), "the amide-ketone with LiAlH4 then H3O+ gives H2N-CH2-CH(CH3)-C(=CH2)-CH(OH)-CH3: the amide is reduced to an amine and the ketone to an alcohol"),
    r"\(\mathrm{LiAlH_4}\) reduced amide to amine and ketone to alcohol."))

q(70, "Some Basic Concepts of Chemistry",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A:</strong> 3.1500g of hydrated oxalic acid dissolved in water to make 250.0 mL solution will result in 0.1 M oxalic acid solution.",
    r"<strong>Reason R:</strong> Molar mass of hydrated oxalic acid is 126 g \(\mathrm{mol^{-1}}\)",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A", "A is true but R is false"),
  ["C"],
  p(r"\(\mathrm{H_2C_2O_4.2H_2O}\)",
    r"\(M = \frac{3.15/126}{250/1000} = 0.1\ \mathrm{M}\)"))

q(71, "The s-Block Elements",
  p("Number of water molecules in washing soda and soda ash respectively are :"),
  opts("1 and 10", "1 and 0", "10 and 1", "10 and 0"),
  ["D"],
  p(r"Soda ash \(\rightarrow\) \(\mathrm{Na_2CO_3}\)",
    r"Washing Soda \(\rightarrow\) \(\mathrm{Na_2CO_3 . 10H_2O}\)"))

at(6)

q(72, "Hydrocarbons",
  p("The major product 'P' formed in the given reaction is:",
    img(72, 6, (170, 170, 600, 290), "a benzene ring with OCH3 and NO2 on adjacent carbons (OCH3 at the top, NO2 below it), and para to OCH3 a side chain CH2-CH2-CH2-CH(CH3)-Cl; treated with anhydrous AlCl3 to give P (major)")),
  opts(img(72, 6, (195, 290, 395, 490), "a tetralin (tetrahydronaphthalene) with CH3 on the saturated ring carbon next to the aromatic ring, and on the aromatic ring OCH3 and NO2 adjacent, with OCH3 next to the CH3-bearing side"),
       img(72, 6, (635, 350, 945, 490), "a tetralin with OCH3 and NO2 on the aromatic ring and a CH3 at the far end of the saturated ring (the position away from the ring fusion)"),
       img(72, 6, (200, 495, 550, 660), "a dimeric twelve-membered macrocycle made of two substituted benzene rings (each with OCH3 and NO2) joined by two CH(CH3)-CH2-CH2-CH(CH3) bridges"),
       img(72, 6, (635, 495, 890, 665), "a tetralin with OCH3 and NO2 on the aromatic ring and a CH3 on the saturated ring carbon next to the aromatic ring, on the side away from OCH3")),
  ["D"],
  p(img(72, 6, (170, 730, 670, 851), "intramolecular Friedel-Crafts alkylation: the chloroalkyl chain closes onto the ring with anhydrous AlCl3, giving the tetralin with OCH3 and NO2 on the aromatic ring and CH3 on the saturated ring carbon attached to the ring")))

q(73, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A:</strong> The energy required to form \(\mathrm{Mg^{2+}}\) from Mg is much higher than that required to produce \(\mathrm{Mg^{+}}\)",
    r"<strong>Reason R:</strong> \(\mathrm{Mg^{2+}}\) is small ion and carry more charge than \(\mathrm{Mg^{+}}\)",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A"),
  ["C"],
  p(r"\(\mathrm{Mg \xrightarrow{IE_1} Mg^+}\)",
    r"\(\mathrm{Mg \xrightarrow{IE_1} Mg^+ \xrightarrow{IE_2} Mg^{+2}}\)",
    "The second ionization enthalpy will be higher than that of first ionization enthalpy. Due to it's small size, it has more effective nuclear charge"))

at(7)

q(74, "General Principles and Processes of Isolation of Elements",
  p("Gibbs energy vs T plot for the formation of oxides is given below.",
    img(74, 7, (170, 175, 640, 530), "Ellingham diagram: Delta G of O2 (kJ/mol, from -100 to -800) against temperature (0 to 1400 degrees C). Lines for Fe + O2 giving 2FeO and 2CO + O2 giving 2CO2 slope upward; the horizontal line C + O2 giving CO2 lies near -400; the Zn + O2 giving 2ZnO line is lowest and rises more steeply after about 800 degrees C"),
    "For the given diagram, the correct statement is -"),
  opts(r"At 600 \(^\circ\)C, CO cannot reduce FeO", r"At 600 \(^\circ\)C, C can reduce FeO",
       r"At 600 \(^\circ\)C, C can reduce ZnO", r"At 600 \(^\circ\)C, CO can reduce ZnO"),
  ["B"],
  p(r"At 600\(^\circ\)C",
    r"\(\mathrm{FeO + C \longrightarrow Fe + CO_2}\)"))

q(75, "Alcohols, Phenols and Ethers",
  p("The correct order for acidity of the following hydroxyl compound is:",
    img(75, 7, (170, 785, 440, 1100), "five hydroxyl compounds. A: CH3OH. B: (CH3)3COH. C: phenol. D: 4-methoxyphenol (MeO para to OH). E: 4-nitrophenol (O2N para to OH)"),
    "Choose the correct answer from the options given below:"),
  opts("C > E > D > B > A", "D > E > C > A > B", "E > D > C > B > A", "E > C > D > A > B"),
  ["D"],
  p(r"Greater the stability of conjugate base, greater the acidity. For phenols, \(-M\) group (\(\mathrm{-NO_2}\)) present at para position stabilize the conjugate base, whereas hyperconjugation of \(\mathrm{-CH_3}\) decreases the stability."))

at(8)

q(76, "Some Basic Concepts of Chemistry",
  p("Match List I with List II",
    "<strong>List I</strong>", r"A. 16 g of \(\mathrm{CH_4}\) (g)", r"B. 1 g of \(\mathrm{H_2}\) (g)", r"C. 1 mole of \(\mathrm{N_2}\) (g)", r"D. 0.5 mol of \(\mathrm{SO_2}\) (g)",
    "<strong>List II</strong>", "I. Weight 28g", r"II. \(60.2 \times 10^{23}\) electrons", "III. Weighs 32 g", "IV. Occupies 11.4 L volume at STP",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-I, B-III, C-II, D-IV", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III"),
  ["D"],
  p(r"(A) 16 g or 1 mol \(\mathrm{CH_4}\) or \(6.02 \times 10^{23} \times 10\) electrons",
    r"(B) 1 g \(\mathrm{H_2}\) or \(\frac{1}{2}\) mol \(\mathrm{H_2}\) or 11.35 L volume at STP",
    r"(C) 1 mol \(\mathrm{N_2}\) = 28 g \(\mathrm{N_2}\)",
    r"(D) 0.5 mol \(\mathrm{SO_2}\) = 32 g \(\mathrm{SO_2}\)"),
  key="Verified on review (printed key: option 3 for both NTA and Resonance)",
  note="The source prints option 3, but its own working gives option 4: 16 g CH4 is 1 mol with 10 electrons per molecule (A-II), 1 g H2 is 0.5 mol, about 11.35 L at STP (B-IV), 1 mol N2 weighs 28 g (C-I) and 0.5 mol SO2 weighs 32 g (D-III). Option 3 would need 1 mol N2 to occupy 11.4 L, which is wrong.")

q(77, "The Solid State",
  p(r"The correct relationships between unit cell edge length 'a' and radius of sphere 'r' for face-centred and body-centred cubic structures respectively are:"),
  opts(r"\(2\sqrt{2}\,r = a\) and \(4r = \sqrt{3}\,a\)", r"\(r = 2\sqrt{2}\,a\) and \(\sqrt{3}\,r = 4a\)",
       r"\(r = 2\sqrt{2}\,a\) and \(4r = \sqrt{3}\,a\)", r"\(2\sqrt{2}\,r = a\) and \(\sqrt{3}\,r = 4a\)"),
  ["A"],
  p(r"F.C.C. \(a\sqrt{2} = 4r\)", r"for BCC \(\sqrt{3}\,a = 4r\)", r"\(a = \frac{4r}{\sqrt{2}} = 2\sqrt{2}\,r\)"))

q(78, "Hydrogen",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A</strong>: Physical properties of isotopes of hydrogen are different.",
    "<strong>Reason R</strong>: Mass difference between isotopes of hydrogen is very large.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below:"),
  opts("A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A", "A is true but R is false",
       "Both A and R are true and R is the correct explanation of A"),
  ["D"],
  p("Isotopes of hydrogen differ in physical properties due to their large mass difference."))

q(79, "Surface Chemistry",
  p(r"Ferric chloride is applied to stop bleeding because -"),
  opts(r"\(\mathrm{Fe^{3+}}\) ions coagulate blood which is a negatively charged sol.",
       r"\(\mathrm{FeCl_3}\) reacts with the constituents of blood which is a positively charged sol.",
       r"Blood absorbs \(\mathrm{FeCl_3}\) and forms a complex.",
       r"\(\mathrm{Cl^-}\) ions cause coagulation of blood."),
  ["A"],
  p(r"Blood is a negative charge colloid hence cation of \(\mathrm{FeCl_3}\) is \(\mathrm{Fe^{+3}}\) will act as coagulation agent"))

at(9)

q(80, "Environmental Chemistry",
  p(r"The delicate balance of \(\mathrm{CO_2}\) and \(\mathrm{O_2}\) is NOT disturbed by"),
  opts("Burning of Coal", "Burning of petroleum", "Deforestation", "Respiration"),
  ["D"],
  p("It is fact (Respiration is a natural phenomenon)."))

q(81, "Equilibrium",
  p(r"\(\mathrm{A(g) \rightleftharpoons 2B(g) + C(g)}\)",
    r"For the given reaction, if the initial pressure is 450 mm Hg and the pressure at time t is 720 mm Hg at a constant temperature T and constant volume V. The fraction of A(g) decomposed under these conditions is \(x \times 10^{-1}\). The value of x is (nearest integer)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{A(g) \rightleftharpoons 2B(g) + C(g)}\)",
    "t = 0 : 450, 0, 0",
    "t = t : 450 − x, 2x, x",
    "720 = 450 − x + 2x + x",
    "or x = 135",
    r"\(\frac{135}{450} = 0.3 = 3 \times 10^{-1}\)"))

q(82, "Chemical Kinetics",
  p("The number of incorrect statement/s from the following is ____________",
    "A. The successive half lives of zero order reactions decreases with time.",
    "B. A substance appearing as reactant in the chemical equation may not affect the rate of reaction",
    "C. Order and molecularity of a chemical reaction can be a fractional number",
    r"D. The rate constant units of zero and second order reaction are \(\mathrm{mol\,L^{-1}\,s^{-1}}\) and \(\mathrm{mol^{-1}\,L\,s^{-1}}\) respectively"),
  [], {"value": 1, "tolerance": 0},
  p(r"(C) \(\longrightarrow\) incorrect, order can be fractional but molecularity cannot"))

q(83, "Thermodynamics",
  p("The number of endothermic process/es from the following is ____________",
    r"A. \(\mathrm{I_2(g) \longrightarrow 2I(g)}\)",
    r"B. \(\mathrm{HCl(g) \longrightarrow H(g) + Cl(g)}\)",
    r"C. \(\mathrm{H_2O(l) \longrightarrow H_2O(g)}\)",
    r"D. \(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g)}\)",
    "E. Dissolution of ammonium chloride in water"),
  [], {"value": 4, "tolerance": 0},
  p("except D"))

at(10)

q(84, "Electrochemistry",
  p(r"The specific conductance of 0.0025 M acetic acid is \(5 \times 10^{-5}\ \mathrm{S\,cm^{-1}}\) at a certain temperature. The dissociation constant of acetic acid is ____________ \(\times 10^{-7}\). (Nearest integer)",
    r"Consider limiting molar conductivity of \(\mathrm{CH_3COOH}\) as 400 \(\mathrm{S\,cm^2\,mol^{-1}}\)"),
  [], {"value": 66, "tolerance": 0},
  p(r"\(\Lambda_m = \frac{1000 \times \kappa}{C_M} = \frac{1000 \times 5 \times 10^{-5}}{0.0025} = 20\ \mathrm{S\,cm^2\,mol^{-1}}\)",
    r"\(\alpha = \frac{20}{400} = \frac{1}{20}\)",
    r"\(K_a = \frac{C\alpha^2}{1-\alpha^2} = 66 \times 10^{-7}\)"))

q(85, "Coordination Compounds",
  p("For a metal ion, the calculated magnetic moment is 4.90 BM. This metal ion has ____________ number of unpaired electrons."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\sqrt{n(n+2)} = 4.9\)", "Upon solving we get n = 4"))

q(86, "Solutions",
  p(r"An aqueous solution of volume 300 \(\mathrm{cm^3}\) contains 0.63 g of protein. The osmotic pressure of the solution at 300 K is 1.29 mbar. The molar mass of the protein is ____________ \(\mathrm{g\,mol^{-1}}\)",
    r"Given: \(R = 0.083\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}}\)"),
  [], {"value": 40535, "tolerance": 0},
  p(r"\(\pi = \frac{W/M}{V}RT\)",
    r"or \(M = \frac{0.63 \times 0.083 \times 300}{1.29 \times 10^{-3} \times 300 \times 10^{-3}}\)",
    "or M = 40535 g/mol"))

q(87, "The p-Block Elements",
  p(r"The difference in the oxidation state of Xe between the oxidised product of Xe formed on complete hydrolysis of \(\mathrm{XeF_4}\) and \(\mathrm{XeF_4}\) is ____________"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{\overset{4}{Xe}F_4 + H_2O \longrightarrow \overset{6}{Xe}O_3 + Xe + HF + O_2}\)"))

at(11)

q(88, "Structure of Atom",
  p(img(88, 11, (170, 140, 560, 295), "energy level diagram: a lower level n and an upper level n+1, with a wavy arrow from n up to n+1 labelled with the radiation energy 1.47 x 10^-17 J"),
    r"The electron in the \(n^{th}\) orbit of \(\mathrm{Li^{2+}}\) is excited to \((n + 1)\) orbit using the radiation of energy \(1.47 \times 10^{-17}\) J (as shown in the diagram). The value of n is ____________",
    r"Given: \(R_H = 2.18 \times 10^{-18}\) J"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\Delta E = R_H Z^2 \left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    "or",
    r"\(1.47 \times 10^{-17} = 2.18 \times 10^{-18} \times 9 \left(\frac{1}{n^2} - \frac{1}{(n+1)^2}\right)\)",
    "on solving n = 1"))

q(89, "Chemical Bonding and Molecular Structure",
  p(r"The number of molecules from the following which contain only two lone pair of electrons is ____________",
    r"\(\mathrm{H_2O}\), \(\mathrm{N_2}\), CO, \(\mathrm{XeF_4}\), \(\mathrm{NH_3}\), NO, \(\mathrm{CO_2}\), \(\mathrm{F_2}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{H_2O}\), CO, \(\mathrm{N_2}\), \(\mathrm{XeF_4}\)"))

q(90, "Redox Reactions",
  p("In alkaline medium, the reduction of permanganate anion involves a gain of ____________ electrons."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + 3e^- + 2H_2O \longrightarrow MnO_2 + 4OH^-}\)"),
  key="Verified on review (NTA key: 3, Resonance: 3)",
  note="The source has no blank before 'electrons'; a blank was added so it reads as a numerical question. In (faintly) alkaline medium permanganate is reduced to MnO2 (Mn +7 to +4), a gain of 3 electrons, as in NCERT.")

paper.save()
