"""25 Feb 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-25-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p("The correct order of bond dissociation enthalpy of halogens is :"),
  opts(r"\(\mathrm{Cl_2 > Br_2 > F_2 > I_2}\)", r"\(\mathrm{I_2 > Br_2 > Cl_2 > F_2}\)",
       r"\(\mathrm{F_2 > Cl_2 > Br_2 > I_2}\)", r"\(\mathrm{Cl_2 > F_2 > Br_2 > I_2}\)"),
  ["A"],
  p(r"Enthalpy of dissociation \(\mathrm{(X_2)}\)/kJ mol\(^{-1}\): Cl&ndash;Cl 242.6, Br&ndash;Br 192.8, F&ndash;F 158.8, I&ndash;I 151.1, i.e. Cl&ndash;Cl > Br&ndash;Br > F&ndash;F > I&ndash;I.",
    r"Smaller enthalpy of dissociation of \(\mathrm{F_2}\) is due to relatively larger electron-electron repulsion among the lone pairs in \(\mathrm{F_2}\) molecule."))

q(2, "Amines",
  p(img(2, 2, (170, 660, 860, 835), "aniline treated with HNO3/H2SO4 at 288 K gives three products: (A) 4-nitroaniline (para), (B) 3-nitroaniline (meta) and (C) 2-nitroaniline (ortho)", level=215),
    "Correct statement about the given chemical reaction is :"),
  opts(r"\(-\ddot{\mathrm{N}}\mathrm{H_2}\) group is <em>ortho</em> and <em>para</em> directive, so product (B) is not possible.",
       "The reaction will form sulphonated product instead of nitration.",
       "Reaction is possible and compound (A) will be major product.",
       "Reaction is possible and compound (B) will be the major product."),
  ["C"],
  p("In nitration of aniline, Due to formation of anilinium ion, meta product is also formed.",
    "Product formed are : para &rarr; 51%, meta &rarr; 49%, ortho &rarr; 2%"))

at(3)

q(3, "The p-Block Elements",
  p("Given below are two statements :",
    r"Statement I : \(\alpha\) and \(\beta\) forms of sulphur can change reversibly between themselves with slow heating or slow cooling.",
    "Statement II : At room temperature the stable crystalline form of sulphur is monoclinic sulphur.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II is true",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II is false"),
  ["A"],
  p(r"Statement-1 : \(\alpha\)-sulphur and \(\beta\)-sulphur are stable at 393K. So by applying some heat and cold both would be interconvertible. So statement one is true.",
    "Statement-2 : Most stable form of sulphur is rhombic, so statement two is false.",
    "Correct option : Statement one is true but statement two is false."))

q(4, "Hydrogen",
  p("Water does not produce CO on reacting with :"),
  opts(r"\(\mathrm{C_3H_8}\)", r"\(\mathrm{C}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{CH_4}\)"),
  ["C"],
  None)

q(5, "Organic Chemistry: Some Basic Principles and Techniques",
  p(img(5, 3, (170, 850, 640, 1030), "four compounds: (I) phenol, (II) 4-nitrobenzoic acid, (III) benzoic acid, (IV) 4-methylbenzoic acid", level=215),
    "Correct order of acidic character of the following compound is :"),
  opts("I > II > III > IV", "IV > III > II > I", "III > II > I > IV", "II > III > IV > I"),
  ["D"],
  p(r"Stability of conjugate bases : 4-nitrobenzoate ion > benzoate ion > 4-methylbenzoate ion > phenoxide ion.",
    r"Hence, acidic strength order will be \(K_a\) : (II) > (III) > (IV) > (I)"))

at(4)

q(6, "The d- and f-Block Elements",
  p("The major components of German Silver are :"),
  opts("Cu, Zn and Ag", "Zn, Ni and Ag", "Cu, Zn and Ni", "Ge, Cu and Ag"),
  ["C"],
  p("Cu : 50 % ; Zn : 20 % ; Ni : 30 % ; (Approximates)"))

q(7, "Surface Chemistry",
  p(r"Which one of the following statements is <strong>False</strong> for hydrophilic sols ?"),
  opts("These sols are reversible in nature.", r"Their viscosity is of the order of that of \(\mathrm{H_2O}\).",
       "They do not require electrolytes for stability.", "The sols cannot be easily coagulated."),
  ["B"],
  p("From NCERT"))

q(8, "General Principles and Processes of Isolation of Elements",
  p("The method used for the purification of Indium is :"),
  opts("vapour phase refining", "van Arkel method", "liquation", "zone refining"),
  ["D"],
  p("Zone refining",
    "Principle : An impure molten metal on gradual cooling with deposit crystal of pure metal while the impurities will be left in remaining molten part of molten metal. Impurities are more soluble in molten metal then solid metal.",
    "Used when metal of very high purity is needed.",
    "Example : Si, Ge, B, Ga, In."))

q(9, "Equilibrium",
  p(r"The solubility of \(\mathrm{Ca(OH)_2}\) in water is :",
    r"[Given : The solubility product of \(\mathrm{Ca(OH)_2}\) in water = \(5.5 \times 10^{-6}\)]"),
  opts(r"\(1.11 \times 10^{-2}\)", r"\(1.77 \times 10^{-2}\)", r"\(1.11 \times 10^{-6}\)", r"\(1.77 \times 10^{-6}\)"),
  ["A"],
  p(r"\(\mathrm{Ca(OH)_2 \rightleftharpoons Ca^{2+} + 2OH^-}\), with solubility S giving \(\mathrm{[Ca^{2+}]} = S\) and \(\mathrm{[OH^-]} = 2S\).",
    r"\(K_{sp} = 4S^3 = 5.5 \times 10^{-6}\)",
    r"\(S = \left(\frac{5.5 \times 10^{-6}}{4}\right)^{1/3} = (1.375 \times 10^{-6})^{1/3} = 1.110 \times 10^{-2}\ \mathrm{M}\)"))

at(5)

q(10, "Coordination Compounds",
  p("Given below are two statements :",
    r"Statement I : The identification of \(\mathrm{Ni^{2+}}\) is carried out by dimethyl glyoxime in the presence of \(\mathrm{NH_4OH}\).",
    "Statement II : The dimethyl glyoxime is a bidentate neutral ligand.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II is true", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II is false", "Statement I is true but Statement II is false"),
  ["D"],
  p(r"DMG + Ni(II) salt + \(\mathrm{NH_4OH \longrightarrow [Ni(DMG)_2]}\)",
    img(10, 5, (230, 415, 640, 595), "red precipitate of bis(dimethylglyoximato)nickel(II), a square planar complex: Ni2+ at the centre bound to four N atoms of two dimethylglyoxime ligands (CH3-C=N-OH units), with two O...H...O hydrogen bridges", level=215),
    "DMG structure :",
    img(10, 5, (310, 595, 520, 750), "dimethylglyoxime structure: H3C-C(=N-OH)-C(=N-OH)-CH3, with the two N-O units on the same side and a dotted line showing the O-H...O hydrogen bond", level=215)))

q(11, "Environmental Chemistry",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> pH of rain water is normally ~5.6",
    r"<strong>Statement II :</strong> If the pH of rain water drops below 5.6, it is called acid rain.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II is false",
       "Both Statement I and Statement II is true", "Statement I is false but Statement II is true"),
  ["C"],
  p("pH range of rain is between 5&ndash;5.6 approximately and when pH of rain water becomes less than 5.6 (pH \\(\\lt\\) 5.6) we call it as acid rain. So both statements are true."))

q(12, "Amines",
  p("Carbylamine test is used to detect the presence of primary amino group in an organic compound. Which of the following compound is formed when this test is performed with aniline ?"),
  opts(img(12, 5, (200, 1205, 360, 1285), "option 1: benzene ring with an NHCH3 group", level=215),
       img(12, 5, (424, 1205, 545, 1290), "option 2: benzene ring with an NC (isocyanide) group", level=215),
       img(12, 5, (638, 1205, 800, 1290), "option 3: benzene ring with a CONH2 group", level=215),
       img(12, 5, (855, 1205, 965, 1285), "option 4: benzene ring with a CN group", level=215)),
  ["B"],
  p(img(12, 6, (170, 130, 440, 260), "aniline with CHCl3/KOH gives phenyl isocyanide (benzene ring with NC)", level=215)))

at(6)

q(13, "Coordination Compounds",
  p("In which of the following order the given complex ions are arranged correctly with respect to their decreasing spin only magnetic moment ?",
    r"(i) \(\mathrm{[FeF_6]^{3-}}\) (ii) \(\mathrm{[Co(NH_3)_6]^{3+}}\) (iii) \(\mathrm{[NiCl_4]^{2-}}\) (iv) \(\mathrm{[Cu(NH_3)_4]^{2+}}\)"),
  opts("(iii) < (iv) < (ii) < (i)", "(i) < (iii) < (iv) < (ii)", "(ii) < (i) < (iii) < (iv)", "(i) > (iii) > (iv) > (ii)"),
  ["D"],
  p(r"(i) \(\mathrm{[FeF_6]^{3-}}\): \(\mathrm{Fe^{3+}}\), \(3d^5\), 5 unpaired electrons",
    r"(ii) \(\mathrm{[Co(CN)_6]^{3-}}\): \(\mathrm{Co^{3+}}\), \(3d^6\), 0 unpaired electrons",
    r"(iii) \(\mathrm{[NiCl_4]^{2-}}\): \(\mathrm{Ni^{2+}}\), \(3d^8\), 2 unpaired electrons",
    r"(iv) \(\mathrm{[Cu(NH_3)_4]^{2+}}\): \(\mathrm{Cu^{2+}}\), \(3d^9\), 1 unpaired electron"),
  note="The question lists (ii) as [Co(NH3)6]3+ but the solution works with [Co(CN)6]3-; in both the Co3+ is low spin with no unpaired electrons, so the answer is the same.")

q(14, "Chemical Bonding and Molecular Structure",
  p("Which among of the following species has unequal bond lengths ?"),
  opts(r"\(\mathrm{XeF_4}\)", r"\(\mathrm{BF_4^-}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{SiF_4}\)"),
  ["C"],
  p(img(14, 6, (170, 850, 1000, 1050), "structures: SF4 (seesaw, with a lone pair, two axial and two equatorial F), SiF4 (tetrahedral), XeF4 (square planar with two lone pairs, one above and one below), and [BF4]- (tetrahedral, sp3 hybridised)", level=215)))

q(15, "Hydrocarbons",
  p(r"The major product of the following reaction is :",
    img(15, 6, (170, 1120, 380, 1225), "benzene treated with 3-nitrobut-1-ene (CH2=CH-CH(NO2)-CH3) in the presence of H2SO4", level=215)),
  opts(img(15, 6, (200, 1235, 385, 1345), "option 1: 3-nitro-1-phenylbutane, a benzene ring joined through a CH2-CH2 chain to CH(NO2)-CH3", level=215),
       img(15, 6, (412, 1235, 605, 1345), "option 2: 2-nitro-3-phenylbutane, a benzene ring on CH(CH3) joined to CH(NO2)-CH3", level=215),
       img(15, 6, (630, 1235, 805, 1345), "option 3: 2-nitro-2-phenylbutane, a benzene ring and NO2 on the same carbon, which carries CH3 and CH2CH3", level=215),
       img(15, 6, (848, 1235, 1005, 1345), "option 4: 1-nitro-1-phenyl-2-methylpropane, a benzene ring and NO2 on the same carbon, which carries an isopropyl group", level=215)),
  ["A"],
  p(img(15, 7, (170, 132, 780, 245), "3-nitrobut-1-ene with H2SO4 gives the primary carbocation CH3-CH(NO2)-CH2-CH2(+), which reacts with benzene to give 3-nitro-1-phenylbutane", level=215),
    "Note : Reso Ans. is (2) but NTA Ans. is (1)"),
  key="Verified on review (NTA key: option 1, Resonance: option 2)",
  note="NTA gives option 1, Resonance option 2. The secondary (Markovnikov) carbocation would sit next to the carbon carrying the strongly electron-withdrawing NO2 group, so protonation goes anti-Markovnikov (as in CH2=CH-CF3) and the primary carbocation alkylates benzene, giving option 1.")

at(7)

q(16, "Biomolecules",
  p(r"Which of the following is correct structure of \(\alpha\)-anomer of maltose ?"),
  opts(img(16, 7, (200, 362, 690, 532), "option 1: maltose drawn as two six-membered glucopyranose rings joined through an O link, the right ring with OH at the lower right carbon", level=215),
       img(16, 7, (200, 540, 690, 710), "option 2: maltose drawn as two glucopyranose rings joined through an O link, the right ring with OH at the upper right carbon", level=215),
       img(16, 7, (200, 714, 690, 890), "option 3: maltose drawn as two glucopyranose rings joined through an O link, with OH groups on the right ring at the lower positions", level=215),
       img(16, 7, (200, 898, 690, 1068), "option 4: maltose drawn as two glucopyranose rings joined through an O link, with HO at the bottom of the right ring", level=215)),
  ["A"],
  p("From NCERT (Biomolecule)"))

q(17, "Hydrocarbons",
  p("The correct sequence of reagents used in the preparation of 4-bromo-2-nitroethylbenzene :"),
  opts(r"\(\mathrm{HNO_3/H_2SO_4}\), \(\mathrm{Br_2/AlCl_3}\), \(\mathrm{CH_2COCl/AlCl_3}\), Zn-Hg/HCl",
       r"\(\mathrm{Br_2/AlBr_3}\), \(\mathrm{CH_3COCl/AlCl_3}\), \(\mathrm{HNO_3/H_2SO_4}\), Zn/HCl",
       r"\(\mathrm{CH_3COCl/AlCl_3}\), Zn-Hg/HCl, \(\mathrm{Br_2/AlBr_3}\), \(\mathrm{HNO_3/H_2SO_4}\)",
       r"\(\mathrm{CH_3COCl/AlCl_3}\), \(\mathrm{Br_2/AlBr_3}\), \(\mathrm{HNO_3/H_2SO_4}\), Zn/HCl"),
  ["C"],
  p(img(17, 8, (170, 150, 1000, 330), "benzene with CH3COCl/AlCl3 gives acetophenone; Zn-Hg/HCl gives ethylbenzene; Br2/AlBr3 gives 4-bromoethylbenzene; HNO3/H2SO4 gives 4-bromo-2-nitroethylbenzene", level=215)))

at(8)

q(18, "Practical Chemistry",
  p("Which of the following compound is added to the sodium extract before addition of silver nitrate for testing of halogens ?"),
  opts("Ammonia", "Hydrochloric acid", "Sodium hydroxide", "Nitric acid"),
  ["D"],
  p(r"Sodium carbonate extract is acidified with \(\mathrm{HNO_3}\) only in identification of halide."))

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product of the following reaction is :",
    r"\(\mathrm{CH_3{-}CH_2{-}CH{=}CH_2 \xrightarrow[\text{Rh catalyst}]{H_2/CO}}\)"),
  opts(r"\(\mathrm{CH_3CH_2CH{=}CH{-}CHO}\)", r"\(\mathrm{CH_3CH_2CH_2CHO}\)",
       r"\(\mathrm{CH_3CH_2CH_2CH_2CHO}\)", r"\(\mathrm{CH_3CH_2C(CHO){=}CH_2}\)"),
  ["C"],
  p("This is oxo process to prepare aldehyde from alkene."))

q(20, "Alcohols, Phenols and Ethers",
  p("What is 'X' in the a given reaction ?",
    img(20, 8, (240, 1040, 680, 1115), "ethylene glycol, HOCH2-CH2OH, plus oxalic acid at 210 degrees C gives X (major product)", level=215)),
  opts(r"\(\mathrm{OHC{-}CHO}\)", r"\(\mathrm{CH_2{=}CH_2}\)", r"\(\mathrm{HOCH_2{-}CHO}\)", r"\(\mathrm{HOCH{=}CH_2}\)"),
  ["B"],
  p(r"Like glycerol with oxalic acid (which gives allyl alcohol), the two adjacent OH groups of ethylene glycol form an oxalate (diformate) ester with oxalic acid; on heating this ester loses \(\mathrm{CO_2}\) and \(\mathrm{H_2O}\) and the two carbons are left joined by a double bond.",
    r"\(\mathrm{HOCH_2{-}CH_2OH \xrightarrow[210^\circ C]{(COOH)_2} CH_2{=}CH_2}\)"),
  key="Verified on review (printed key: option 2)",
  note="The printed working ended with CH3CHO (a pinacol-type rearrangement), which is not an option and does not match the key. It was replaced by the glycerol/oxalic acid analogy (adjacent diol to C=C), which gives CH2=CH2, the printed answer.")

at(9)

q(21, "The s-Block Elements",
  p(r"Among the following, number of metal/s which can be used as electrodes in the photoelectric cell is ______. (Integer answer)",
    "(1) Li", "(2) Na", "(3) Rb", "(4) Cs"),
  [],
  {"value": 1, "tolerance": 0},
  p("Cs is used as electrode in photoelectric cell. [NCERT Page No.301]"))

q(22, "The Solid State",
  p(r"The unit cell of copper corresponds to a face centered cube of edge length 3.596 &Aring; with one copper atom at each lattice point. The calculated density of copper in kg/m\(^3\) is ______ .",
    r"[Molar mass of Cu : 63.54 g ; Avogadro Number = \(6.022 \times 10^{23}\)]"),
  [],
  {"value": 9076, "tolerance": 1},
  p(r"FCC unit cell : \(Z = 4\), \(a = 3.596\) &Aring;",
    r"\[d = \frac{Z \times M}{N_A \times \text{Volume}} = \frac{4 \times 63.54}{6.022 \times 10^{23} \times [3.596 \times 10^{-8}]^3} = \frac{4 \times 63.54}{6.022 \times 10^{23} \times 46.50 \times 10^{-24}}\]",
    r"\(= 9.076\ \frac{\text{gram}}{\text{cm}^3} = 9076\ \frac{\text{kg}}{\text{m}^3}\)",
    "Note : Reso Ans. is 9122 but NTA Ans. is 9077."),
  key="Verified on review (NTA key: 9077, Resonance: 9122)",
  note="Resonance's 9122 comes from a wrong cube: 3.596^3 = 46.50, not 46.268. With the correct value the density is 9076.3 kg/m^3; the answer is 9076 with tolerance 1 so NTA's 9077 is also accepted. The cube and the result in the working were corrected.")

q(23, "Chemical Kinetics",
  p(r"The rate constant of reaction increases by five times on increase in temperature from 27\(^\circ\)C to 52\(^\circ\)C. The value of activation energy in kJ mol\(^{-1}\) is ________ . (Rounded-off to the nearest integer)",
    r"[R = 8.314 J K\(^{-1}\) mol\(^{-1}\)]"),
  [],
  {"value": 52, "tolerance": 0},
  p(r"\[\log\left(\frac{K_2}{K_1}\right) = \frac{E_a}{2.303R}\left[\frac{1}{T_1} - \frac{1}{T_2}\right]\]",
    r"\[\log 5 = \frac{E_a}{2.303 \times 8.314}\left[\frac{1}{300} - \frac{1}{325}\right]\]",
    r"\[0.7 = \frac{E_a}{2.303 \times 8.314} \times \left[\frac{25}{300 \times 325}\right]\]",
    r"\(E_a = 0.7 \times 8.314 \times 2.303 \times 300 \times 13\)",
    r"\(E_a = 52271.697\ \mathrm{J}\)",
    r"\(E_a = 52.27 \times 10^3\ \mathrm{J} = 52\ \mathrm{kJ}\)"))

at(10)

q(24, "Thermodynamics",
  p(r"Five moles of an ideal gas at 293 K is expanded isothermally from an initial pressure of 2.1 MPa to 1.3 MPa against a constant external pressure 4.3 MPa. The heat transferred in this process is ______ kJ mol\(^{-1}\). (Rounded-off to the nearest integer)",
    r"(Use R = 8.314 J mol\(^{-1}\) K\(^{-1}\))"),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(V_f = \frac{5 \times 8.314 \times 293}{1.3 \times 10^6} = 9369.23 \times 10^{-6}\)",
    r"\(V_i = \frac{5 \times 8.314 \times 293}{2.1 \times 10^6} = 5800 \times 10^{-6}\)",
    r"\(W = -P_{ext}(V_f - V_i)\)",
    r"\(= -4.3 \times 10^6\,(9369.23 - 5800) \times 10^{-6}\ \mathrm{J\,mol^{-1}}\)",
    r"\(= -4.3 \times 3569.23\ \mathrm{J\,mol^{-1}}\)",
    r"\(= -1547.7\ \mathrm{J\,mol^{-1}}\)",
    r"\(= -15.34\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(Q = -W\), so \(Q = 15\ \mathrm{kJ\,mol^{-1}}\)"))

q(25, "Solutions",
  p(r"If a compound AB dissociates to the extent of 75% in an aqueous solution, the molality of the solution which shows a 2.5 K rise in the boiling point of the solution is ______ molal.",
    r"[\(K_b\) = 0.52 K kg mol\(^{-1}\)]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\Delta T_b = iK_b m\)",
    r"\(i = 1 + (n-1)\alpha = 1 + [2-1]\,0.75 = 1.75\)",
    r"\(\Delta T_b = 2.5\ \mathrm{K}\)",
    r"\(2.5 = 1.75\,[0.52]\,m\)",
    r"\(m = 2.74\)",
    "So Ans. is 3"))

q(26, "Electrochemistry",
  p(r"Copper reduces \(\mathrm{NO_3^-}\) into NO and \(\mathrm{NO_2}\) depending upon the concentration of \(\mathrm{HNO_3}\) in solution. (Assuming fixed \(\mathrm{[Cu^{2+}]}\) and \(P_{NO} = P_{NO_2}\)), the \(\mathrm{HNO_3}\) concentration at which of the thermodynamic tendency for reduction of \(\mathrm{NO_3^-}\) into NO and \(\mathrm{NO_2}\) by copper is same is \(10^x\) M. The value of 2x is _____ . (Rounded-off to the nearest integer)",
    r"[Given, \(E^0_{Cu^{2+}/Cu} = 0.34\) V, \(E^0_{NO_3^-/NO} = 0.96\) V, \(E^0_{NO_3^-/NO_2} = 0.79\) V and at 298 K, \(\frac{RT}{F}(2.303) = 0.059\)]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"(i) \(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu}\) &nbsp; \(E^\circ = 0.34\) V",
    r"(ii) \(\mathrm{NO_3^- + 2H^+ + e^- \longrightarrow NO + 2H_2O}\) &nbsp; \(E^\circ = 0.96\) V",
    r"(iii) \(\mathrm{NO_3^- + 2H^+ + e^- \longrightarrow NO_2 + H_2O}\) &nbsp; \(E^\circ = 0.79\) V",
    r"<strong>1st Cell</strong>",
    r"\(\mathrm{2NO_3^- + 3Cu + 8H^+ \xrightarrow{6e^-} 2NO + 3Cu^{2+} + 4H_2O}\) &nbsp; \((E^\circ_{cell})_1 = 0.62\)",
    r"<strong>2nd Cell</strong>",
    r"\(\mathrm{6NO_3^- + 3Cu + 12H^+ \xrightarrow{2e^-} 6NO_2 + 3Cu^{2+} + 3H_2O}\) &nbsp; \((E^\circ_{cell})_2 = 0.45\)",
    r"to reduce \(\mathrm{NO_3^-}\) to NO and \(\mathrm{NO_2}\) : \(E_1 = E_2\)",
    r"\[E_1^\circ - \frac{0.059}{6}\log\frac{(P_{NO})^2[\mathrm{Cu^{2+}}]^3}{[\mathrm{NO_3^-}]^2[\mathrm{H^+}]^8} = E_2^\circ - \frac{0.059}{6}\log\frac{(P_{NO_2})^6[\mathrm{Cu^{2+}}]^3}{[\mathrm{NO_3^-}]^6[\mathrm{H^+}]^2}\]",
    "<strong>Data Insufficient.</strong>"),
  status="NEEDS_REVIEW",
  note="Check against NTA's final answer key for 25 Feb 2021 Shift 2 Chemistry: Resonance prints answer 1 but its working ends with \"Data Insufficient\". Equating the two cell EMFs (Cu2+ terms cancel) gives 0.17 = (0.059/6)(8 log c - 4 log P); only if P_NO = P_NO2 = 1 bar is taken does log c = 2.16, so 2x = 4.32, i.e. 4. Best answer: 4 (if pressures are taken as standard); otherwise the data are insufficient and the question is a bonus.")

at(11)

q(27, "Structure of Atom",
  p(r"Electromagnetic radiation of wavelength 663 nm is just sufficient to ionise the atom of metal A. The ionization energy of metal A in kJ mol\(^{-1}\) is ________ . (Rounded-off to the nearest integer)",
    r"[h = \(6.63 \times 10^{-34}\) Js, c = \(3.00 \times 10^8\) ms\(^{-1}\), \(N_A = 6.02 \times 10^{23}\) mol\(^{-1}\)]"),
  [],
  {"value": 180, "tolerance": 0},
  p(r"\[E = \frac{hc}{\lambda} = \frac{6.62 \times 10^{-34} \times 3 \times 10^8}{663 \times 10^{-9}}\ \mathrm{J}\]",
    r"\(= \frac{19.86}{663} \times 10^{-17} = \frac{1986}{663} \times 10^{-19} = 2.995 \times 10^{-19}\ \mathrm{J}\)",
    r"\(= 2.995 \times 10^{-19} \times 10^{-3} \times 6.02 \times 10^{23}\ \frac{\mathrm{kJ}}{\mathrm{mole}}\)",
    r"\(= 2.995 \times 6.02 \times 10 = 180.33\ \mathrm{kJ/mole}\)",
    "Ans. = 180"),
  note="The working uses h = 6.62 × 10⁻³⁴ Js although the question gives 6.63 × 10⁻³⁴ Js; the rounded answer, 180, is unchanged.")

at(12)

q(28, "The d- and f-Block Elements",
  p("The spin only magnetic moment of a divalent ion in aqueous solution (atomic number 29) is ________ BM."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{{}_{29}Cu = [Ar]3d^{10}4s^1}\)",
    r"\(\mathrm{Cu^{2+} = [Ar]\,3d^9 4s^0}\)",
    r"so \(n = 1\)",
    r"\(\mu = \sqrt{n(n+2)} = \sqrt{3}\ \mathrm{BM} = 1.73\ \mathrm{BM}\)"))

q(29, "Chemistry in Everyday Life",
  p(r"The number of compound/s given below which contain/s \(-\)COOH group is _______ . (Integer answer)",
    "(A) Sulphanilic acid", "(B) Picric acid", "(C) Aspirin", "(D) Ascorbic acid"),
  [],
  {"value": 1, "tolerance": 0},
  p(img(29, 12, (170, 600, 950, 900), "structures: sulphanilic acid (4-aminobenzenesulphonic acid, SO3H on the ring), picric acid (2,4,6-trinitrophenol), aspirin (2-acetoxybenzoic acid, COOH and OCOCH3 on adjacent ring carbons) and ascorbic acid (a five-membered lactone ring with an enediol and a CH(OH)CH2OH side chain)", level=215),
    "Only aspirin contains a -COOH group."))

q(30, "Some Basic Concepts of Chemistry",
  p("Consider titration of NaOH solution versus 1.25 M oxalic acid solution. At the end point following burette readings were obtained.",
    "(i) 4.5 mL &nbsp; (ii) 4.5 mL &nbsp; (iii) 4.4 mL &nbsp; (iv) 4.4 mL &nbsp; (v) 4.4 mL",
    "If the volume of oxalic acid taken was 10.0 mL then the molarity of the NaOH solution is _______ M. (Rounded-off to the nearest integer)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{H_2C_2O_4 + 2NaOH \longrightarrow Na_2C_2O_4 + 2H_2O}\)",
    "VF = 2 &nbsp; VF = 1",
    r"Milli eq. of \(\mathrm{H_2C_2O_4}\) = Milli eq. of NaOH",
    r"\(2 \times 1.25 \times 10 = 1 \times M \times 4.4\)",
    r"\(M = 5.68\)",
    "Ans. 6"))

paper.save()
