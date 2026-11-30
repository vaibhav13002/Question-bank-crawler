"""27 Jul 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-27-s1-che")
q, img, at = paper.q, paper.img, paper.at

STMT = ("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
        "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true.")
AR = ("Both A and R are true and R is the correct explanation of A.", "Both A and R are true but R is NOT the correct explanation of A.",
      "A is true but R is false.", "A is false but R is true.")

at(2)

q(1, "Solutions",
  p(r"250 g solution of D-glucose in water contains 10.8% of carbon by weight. The molality of the solution is nearest to",
    r"(Given: Atomic Weights are, H, 1 u; C, 12 u; O, 16 u)"),
  opts("1.03", "2.06", "3.09", "5.40"),
  ["B"],
  p(r"Glucose \(\Rightarrow \mathrm{C_6H_{12}O_6}\) [GMM = 180]",
    r"Mass of carbon (in 250 gram solution) \(= \left[\dfrac{250 \times 10.8}{100}\right]\)",
    r"\(\therefore\) 72 gram of carbon in total mass of glucose (180)",
    r"\(\therefore \dfrac{250 \times 10.8}{100}\) gram carbon present in \(= \dfrac{180}{72} \times \dfrac{250 \times 10.8}{100} = 67.5\) gram",
    r"Mass of solvent \(= (250 - 67.5) = 182.5\) gram",
    r"Molality \(= \left(\dfrac{67.5 \times 1000}{180 \times 182.5}\right) = 2.055 \approx 2.06\)"))

q(2, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements.",
    r"Statement I: \(\mathrm{O_2}\), \(\mathrm{Cu^{2+}}\), and \(\mathrm{Fe^{3+}}\) are weakly attracted by magnetic field and are magnetized in the same direction as magnetic field.",
    r"Statement II: NaCl and \(\mathrm{H_2O}\) are weakly magnetized in opposite direction to magnetic field.",
    r"In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["A"],
  p(r"<strong>Statement I:</strong> \(\mathrm{O_2}\), \(\mathrm{Cu^{2+}}\), \(\mathrm{Fe^{3+}}\) and \(\mathrm{Fe^{3+}}\) are para magnetic and both are weakly attracted by magnetic field and get magnetise in same direction",
    r"<strong>Statement II:</strong> NaCl and \(\mathrm{H_2O}\) are diamagnetic and magnetise in opposite direction."))

at(3)

q(3, "Structure of Atom",
  p("Given below are two statements. One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A</strong>: Energy of 2s orbital of hydrogen atom is greater than that of 2s orbital of lithium.",
    "<strong>Reason R</strong>: Energies of the orbitals in the same subshell decrease with increase in the atomic number.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts(*AR), ["A"],
  p(r"Energies of the orbitals in the same subshell decrease with increase in the atomic number (\(Z_{eff}\)). For example, energy of 2s orbital of hydrogen atom is greater than that of 2s orbital of lithium and that of lithium is greater than that of sodium and so on, that is, \(E_{2s}(\mathrm{H}) > E_{2s}(\mathrm{Li}) > E_{2s}(\mathrm{Na}) > E_{2s}(\mathrm{K})\)."))

q(4, "Surface Chemistry",
  p("Given below are two statements. One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A</strong>: Activated charcoal adsorbs \(\mathrm{SO_2}\) more efficiently than \(\mathrm{CH_4}\).",
    "<strong>Reason R</strong>: Gases with lower critical temperatures are readily adsorbed by activated charcoal.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts("Both A and R are correct and R is the correct explanation of A.", "Both A and R are correct but R is NOT the correct explanation of A.",
       "A is correct but R is not correct.", "A is not correct but R is correct."),
  ["C"],
  p(r"<strong>Assertion :</strong> \(\mathrm{SO_2}\) adsorb more by charcoal than \(\mathrm{CH_4}\) as \(\mathrm{SO_2}\) is polar and \(\mathrm{CH_4}\) is non polar",
    "<strong>Reason :</strong> Gas with higher critical temperature will adsorb more by charcoal."))

at(4)

q(5, "Solutions",
  p("Boiling point of a 2% aqueous solution of a non-volatile solute A is equal to the boiling point of 8% aqueous solution of a non-volatile solute B. The relation between molecular weights of A and B is"),
  opts(r"\(M_A = 4M_B\)", r"\(M_B = 4M_A\)", r"\(M_A = 8M_B\)", r"\(M_B = 8M_A\)"),
  ["B"],
  p(r"\(\Delta T_b = K_b \times m\)",
    r"\((\Delta T_b)_A = (\Delta T_b)_B\)",
    r"\(m_A = m_B\)",
    r"Molality \(= \dfrac{\%(W/W) \times 1000}{M_A \times W_{solvent}}\)",
    r"\(\dfrac{2 \times 1000}{M_A \times 98} = \dfrac{8 \times 1000}{M_B \times 92}\)",
    r"\(M_B \approx 4M_A\)"))

q(6, "Classification of Elements and Periodicity in Properties",
  p(r"The <strong>incorrect</strong> statement is"),
  opts("The first ionization enthalpy of K is less than that of Na and Li.",
       "Xe does not have the lowest first ionization enthalpy in its group.",
       "The first ionization enthalpy of element with atomic number 37 is lower than that of the element with atomic number 38.",
       "The first ionization enthalpy of Ga is higher than that of the d-block element with atomic number 30."),
  ["D"],
  p(r"\({}_{30}\mathrm{Zn} = [\mathrm{Ar}]\,3d^{10}\,4s^2\)",
    r"\({}_{31}\mathrm{Ga} = [\mathrm{Ar}]\,3d^{10}\,4s^2\,4p^1\)",
    "IE of Zn > IE of Ga."))

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p("Which of the following methods are not used to refine any metal?",
    "A. Liquation", "B. Calcination", "C. Electrolysis", "D. Leaching", "E. Distillation",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("B and D only", "A, B, D and E only", "B, D and E only", "A, C and E only"),
  ["A"],
  p("Calcination and leaching are not used in refining"))

q(8, "Hydrogen",
  p("Given below are two statements.",
    "Statement I: Hydrogen peroxide can act as an oxidizing agent in both acidic and basic conditions.",
    r"Statement II: Density of hydrogen peroxide at 298 K is lower than that of \(\mathrm{D_2O}\).",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts(*STMT), ["C"],
  p(r"<strong>Statement I:</strong> \(\mathrm{H_2O_2}\) can act as an oxidising agent both in acidic and basic medium.",
    "<strong>Statement II:</strong> At 298K.",
    r"Density of \(\mathrm{D_2O}\) = 1.1059 gram / \(\mathrm{cm^3}\)",
    r"Density of \(\mathrm{H_2O_2}\) = 1.44 gram / \(\mathrm{cm^3}\)"))

at(6)

q(9, "The s-Block Elements",
  p("Given below are two statements.",
    "Statement I: The chlorides of Be and Al have Cl-bridged structure. Both are soluble in organic solvents and act as Lewis bases.",
    "Statement II: Hydroxides of Be and Al dissolve in excess alkali to give beryllate and aluminate ions.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts(*STMT), ["D"],
  p(r"The chlorides of both beryllium and aluminium have \(\mathrm{Cl^-}\) bridged chloride structure in vapour phase. Both the chlorides are soluble in organic solvents and are strong Lewis acids.",
    r"Beryllium hydroxide dissolves in excess of alkali to give a beryllate ion, \(\mathrm{[Be(OH)_4]^{2-}}\) just as aluminium hydroxide gives aluminate ion, \(\mathrm{[Al(OH)_4]^-}\)."))

q(10, "The p-Block Elements",
  p("Which oxoacid of phosphorous has the highest number of oxygen atoms present in its chemical formula?"),
  opts("Pyrophosphorus acid", "Hypophosphoric acid", "Phosphoric acid", "Pyrophosphoric acid"),
  ["D"],
  p("Name and formula:",
    r"Hypophosphorous (Phosphinic): \(\mathrm{H_3PO_2}\)",
    r"Pyrophosphorous: \(\mathrm{H_4P_2O_5}\)",
    r"Hypophosphoric: \(\mathrm{H_4P_2O_6}\)",
    r"Pyrophosphoric: \(\mathrm{H_4P_2O_7}\)"))

at(7)

q(11, "The d- and f-Block Elements",
  p("Given below are two statements.",
    r"Statement I: Iron (III) catalyst, acidified \(\mathrm{K_2Cr_2O_7}\) and neutral \(\mathrm{KMnO_4}\) have the ability to oxidise \(\mathrm{I^-}\) to \(\mathrm{I_2}\) independently.",
    r"Statement II: Manganate ion is paramagnetic in nature and involves \(p\pi - p\pi\) bonding.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below."),
  opts(*STMT), ["B"],
  p("<strong>Statement-I :</strong>",
    r"\(\mathrm{Fe^{3+} + I^- \longrightarrow Fe^{2+} + I_2}\)",
    r"\(\mathrm{MnO_4^- + I^- \longrightarrow MnO_2 + I_2}\)",
    r"\(\mathrm{Cr_2O_7^{2-} + I^- \longrightarrow Cr^{3+} + I_2}\)",
    "<strong>Statement-II :</strong>",
    r"In this reaction \(\mathrm{Fe^{3+}}\) not act as catalyst. It self \(\mathrm{Fe^{3+}}\) act as oxidising agent.",
    r"Manganate ion have \(p\pi\)-\(d\pi\) bonding."))

q(12, "The d- and f-Block Elements",
  p(r"The total number of Mn=O bonds in \(\mathrm{Mn_2O_7}\) is ____."),
  opts("4", "5", "6", "3"),
  ["C"],
  p(r"\(\Rightarrow\) structure of \(\mathrm{Mn_2O_7}\) is",
    img(12, 7, (170, 1150, 420, 1265), "structure of Mn2O7: two Mn atoms joined through one bridging O; each Mn carries three terminal O atoms joined by double bonds, six Mn=O bonds in all", level=215),
    r"Total Mn = O Bonds = 6"))

at(8)

q(13, "Environmental Chemistry",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I (Pollutant)</strong>", "A. Sulphate (>500 ppm)", "B. Nitrate (>50 ppm)", "C. Lead (>50 ppb)", "D. Fluoride (> 2ppm)",
    "<strong>List II (Disease/sickness)</strong>", "I. Methemoglobinemia", "II. Brown mottling of teeth", "III. Laxative effect", "IV. Kidney damage",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-I, C-II, D-III", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I"),
  ["B"],
  p("Fact from NCERT - XI."))

q(14, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and, the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> [6] Annulene, [8] Annulene and cis-[10] Annulene, are respectively aromatic, not-aromatic and aromatic.",
    img(14, 8, (165, 1050, 690, 1205), "[6] Annulene drawn as benzene, [8] Annulene as a planar-drawn eight-membered ring with alternating double bonds, and cis-[10] Annulene as a ten-membered ring with an inside H atom bridging across the ring", level=215),
    "<strong>Reason R:</strong> Planarity is one of the requirements of aromatic systems.",
    "In the light of the above statements, choose the <em>most appropriate</em> answer from the options given below."),
  opts("Both A and R are correct and R is the correct explanation of A.", "Both A and R are correct but R is NOT the correct explanation of A.",
       "A is correct but R is not correct.", "A is not correct but R is correct."),
  ["D"],
  p("(I) [6] Annulene (benzene): planar, 6 \u03c0 electrons, aromatic.",
    "(II) [8] Annulene: tub-shaped (non-planar), non-aromatic.",
    "(III) [10] Annulene: although it has 10 \u03c0 electrons, the two H atoms inside the ring repel each other, so the ring cannot be planar; it is non-aromatic.",
    "So Assertion A is not correct, while Reason R (planarity is a requirement for aromaticity) is correct."),
  key="Verified on review (NTA answer as quoted by Resonance: option A; Resonance: option D)",
  note="NTA (A) and Resonance (D) disagree. The [10] annulene drawn has two inward H atoms whose clash keeps the ring non-planar, so it is non-aromatic: A is false and R is true, option D. The printed solution labelled (III) aromatic; that step is corrected.")

at(9)

q(15, "Alcohols, Phenols and Ethers",
  p(img(15, 9, (170, 480, 570, 690), "4-hydroxybenzyl alcohol, a benzene ring with CH2OH at the top and OH at the bottom, reacts with HCl on heating to give A, which reacts with NaI to give B", level=215),
    "In the above reaction product B is:",
    "Product B is"),
  opts(img(15, 9, (175, 755, 330, 960), "benzene ring with CH2I at the top and OH at the bottom", level=215),
       img(15, 9, (390, 755, 545, 960), "benzene ring with CH2I at the top and I at the bottom", level=215),
       img(15, 9, (605, 755, 760, 960), "benzene ring with CH2Cl at the top and OH at the bottom", level=215),
       img(15, 9, (820, 755, 975, 960), "benzene ring with CH2Cl at the top and I at the bottom", level=215)),
  ["A"],
  p(img(15, 9, (170, 985, 680, 1125), "4-hydroxybenzyl alcohol with HCl on heating gives 4-hydroxybenzyl chloride (CH2Cl, OH); with NaI this gives 4-hydroxybenzyl iodide (CH2I, OH)", level=215)))

at(10)

q(16, "Polymers",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I (Polymers)</strong>", "A. Phenol-formaldehyde resin", "B. Copolymer of 1,3-butadiene and styrene", "C. Polyester of glycol and phthalic acid", "D. Polyester of glycol and terephthalic acid",
    "<strong>List II (Commercial names)</strong>", "I. Glyptal", "II. Novolac", "III. Buna-S", "IV. Dacron",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-II, B-I, C-III, D-IV", "A-III, B-II, C-IV, D-I"),
  ["B"],
  p("Polymer from Class XII NCERT."))

q(17, "Biomolecules",
  p("A sugar ‘X’ dehydrates very slowly under acidic condition to give furfural which on further reaction with resorcinol gives the coloured product after sometime.",
    "Sugar ‘X’ is"),
  opts("Aldopentose", "Aldotetrose", "Oxalic acid", "Ketotetrose"),
  ["A"],
  p("Only pentose on dehydration gives furfural."))

at(11)

q(18, "Chemistry in Everyday Life",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    img(18, 11, (175, 180, 945, 1015), "table. List I: A, a morphine-type structure with an N-CH3 bridge, a phenolic HO group, an ether O and an allylic OH; B, 4-chloro-3,5-dimethylphenol (OH at the top, CH3 on both sides, Cl at the bottom); C, phenylethylhydrazine, a benzene ring with a CH2CH2NHNH2 chain; D, saccharin, a benzene ring fused to a ring containing C=O, NH and SO2. List II: I Anti-depressant; II 550 times sweeter than cane sugar; III Narcotic analgesic; IV Antiseptic", level=215),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"),
  ["C"],
  p(r"Fact Class XII NCERT (Chemistry in everyday life)."))

at(12)

q(19, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius method of estimation of halogen, 0.45 g of an organic compound gave 0.36 g of AgBr. Find out the percentage of bromine in the compound.",
    r"(Molar masses : AgBr = 188 g \(\mathrm{mol^{-1}}\); Br = 80 g \(\mathrm{mol^{-1}}\))"),
  opts("34.04%", "40.04%", "36.03%", "38.04%"),
  ["A"],
  p(r"Weight of AgBr = 0.36",
    r"Mole of AgBr \(= \dfrac{0.36}{188}\)",
    r"Mole of Br \(= \dfrac{0.36}{188}\)",
    r"Weight of Br \(= \dfrac{0.36}{188} \times 80\)",
    r"% of Br \(= \dfrac{0.36}{188} \times \dfrac{80}{0.45} \times 100 = 34.04\) %"))

q(20, "Amines",
  p("Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I</strong>", "A. Benzenesulphonyl chloride", "B. Hoffmann bromamide reaction", "C. Carbylamine reaction", "D. Hoffmann orientation",
    "<strong>List II</strong>", "I. Test for primary amines", "II. Anti Saytzeff", "III. Hinsberg reagent", "IV. Known reaction of Isocyanates.",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-IV, B-II, C-I, D-III", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II"),
  ["C"],
  None)

at(13)

q(21, "Redox Reactions",
  p(r"20 mL of 0.02 M \(\mathrm{K_2Cr_2O_7}\) solution is used for the titration of 10 mL of \(\mathrm{Fe^{2+}}\) solution in the acidic medium.",
    r"The molarity of \(\mathrm{Fe^{2+}}\) solution is ____ \(\times 10^{-2}\) M. (Nearest Integer)"),
  [], {"value": 24, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + Fe^{2+} \rightarrow Cr^{3+} + Fe^{3+}}\)",
    r"\(V_f = 6\) &nbsp;&nbsp; \(V_f = 1\)",
    r"Mili. eq. of \(\mathrm{Cr_2O_7^{2-}} = 1[M \times 10]\)",
    r"\(M = 24 \times 10^{-2}\)"))

q(22, "Chemical Kinetics",
  p(r"\(\mathrm{2NO + 2H_2 \rightarrow N_2 + 2H_2O}\)",
    "The above reaction has been studied at 800°C. The related data are given in the table below",
    r"Reaction serial number 1: initial pressure of \(\mathrm{H_2}\) 65.6 kPa, initial pressure of NO 40.0 kPa, initial rate \(\left(\dfrac{-dp}{dt}\right)\) 0.135 kPa/s",
    r"Reaction serial number 2: initial pressure of \(\mathrm{H_2}\) 65.6 kPa, initial pressure of NO 20.1 kPa, initial rate 0.033 kPa/s",
    r"Reaction serial number 3: initial pressure of \(\mathrm{H_2}\) 38.6 kPa, initial pressure of NO 65.6 kPa, initial rate 0.214 kPa/s",
    r"Reaction serial number 4: initial pressure of \(\mathrm{H_2}\) 19.2 kPa, initial pressure of NO 65.6 kPa, initial rate 0.106 kPa/s",
    "The order of the reaction with respect to NO is ____."),
  [], {"value": 2, "tolerance": 0},
  p(r"Rate \(= K[\mathrm{H_2}]^X [\mathrm{NO}]^Y\)",
    "From exp I and Exp II",
    r"\(\dfrac{R_2}{R_1} = \dfrac{0.033}{0.135} = \left(\dfrac{20}{40}\right)^Y\)",
    r"\(= \dfrac{1}{4} = \left(\dfrac{1}{2}\right)^Y\)",
    "Y = 2", "Order = 2"))

q(23, "The p-Block Elements",
  p(r"Amongst the following, the number of oxide(s) which are paramagnetic in nature is",
    r"\(\mathrm{Na_2O, KO_2, NO_2, N_2O, ClO_2, NO, SO_2, Cl_2O}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"Diamagnetic \(\Rightarrow \mathrm{Na_2O, N_2O, SO_2, Cl_2O}\)",
    r"Paramagnetic \(\Rightarrow \mathrm{KO_2, NO_2, ClO_2, NO}\)",
    "Ans = 4"))

at(14)

q(24, "Thermodynamics",
  p(r"The molar heat capacity for an ideal gas at constant pressure is 20.785 \(\mathrm{J\,K^{-1}\,mol^{-1}}\). The change in internal energy is 5000 J upon heating it from 300 K to 500 K. The number of moles of the gas at constant volume is ____. [Nearest integer] (Given: R = 8.314 \(\mathrm{J\,K^{-1}\,mol^{-1}}\))"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(C_{p,m} = 20.785\) J/K-mole",
    r"\(\Delta U = 5000\) J",
    r"\(T_1 = 300\) K", r"\(T_2 = 500\) K",
    r"\(\Delta H = nC_p \cdot \Delta T = 1 \times 20.785 \times 20 = 4157\) J/mol",
    r"\(n(\Delta H) = \Delta U + nR\Delta T\)",
    r"\(\Rightarrow n \times 4157 = 5000 + n \times 8.314 \times 200\)",
    r"\(\Rightarrow n \times 4157 = 5000 + (1662.8)n\)",
    r"\(\Rightarrow (2494.2)n = 5000\)",
    r"\(\Rightarrow n = 2\)"))

q(25, "Chemical Bonding and Molecular Structure",
  p(r"According to MO theory, number of species/ions from the following having identical bond order is ____.",
    r"\(\mathrm{CN^-, NO^+, O_2, O_2^+, O_2^{2+}}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"Bond order: \(\mathrm{CN^-}\) 3, \(\mathrm{NO^+}\) 3, \(\mathrm{O_2}\) 2, \(\mathrm{O_2^{2+}}\) 3, \(\mathrm{O_2^+}\) 2.5"))

q(26, "Equilibrium",
  p(r"At 310 K, the solubility of \(\mathrm{CaF_2}\) in water is \(2.34 \times 10^{-3}\) g/100 mL. The solubility product of \(\mathrm{CaF_2}\) is ____ \(\times 10^{-8}\) \(\mathrm{(mol/L)^3}\). (Give molar mass : \(\mathrm{CaF_2}\) = 78 g \(\mathrm{mol^{-1}}\))"),
  [], {"value": 0, "tolerance": 0},
  p(r"Solubility (s) of \(\mathrm{CaF_2} = \dfrac{2.34 \times 10^{-3}}{78} \times 10\) Mole/lit",
    r"\(= \left(\dfrac{234}{78}\right) \times 10^{-4}\) Mole/lit",
    r"\(\mathrm{CaF_2(s) \rightleftharpoons Ca^{2+} + 2F^-}\), with concentrations S and 2s",
    r"\(K_{sp} = 4s^3 = 4\left[\dfrac{234 \times 10^{-4}}{78}\right]^3\)",
    r"\(= 4\,[3 \times 10^{-4}]^3\)",
    r"\(= 4 \times 27 \times 10^{-12} = 108 \times 10^{-12}\)",
    r"\(= 0.0108 \times 10^{-8}\ \left(\dfrac{\text{Mole}}{\text{lit}}\right)^3\)"))

at(15)

q(27, "Coordination Compounds",
  p(r"The conductivity of a solution of complex with formula \(\mathrm{CoCl_3(NH_3)_4}\) corresponds to 1:1 electrolyte, then the primary valency of central metal ion is ____"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{CoCl_3(NH_3)_4} \Rightarrow \mathrm{[Co(NH_3)_4Cl_2]Cl}\), in which the ligands inside the bracket (the \(\mathrm{NH_3}\) and the two \(\mathrm{Cl^-}\)) are secondary valency (SV), the two \(\mathrm{Cl^-}\) inside the bracket count in both primary valency (PV) and secondary valency (SV), and the \(\mathrm{Cl^-}\) outside the bracket is primary valency (PV).",
    "Primary valence of central atom = 3.."),
  key="Verified on review (NTA answer as quoted by Resonance: 1; Resonance: 3)",
  note="NTA (1) and Resonance (3) disagree. In Werner's theory the primary valency is the oxidation state of the metal; in [Co(NH3)4Cl2]Cl cobalt is +3, satisfied by all three chlorides (two of which also count as secondary valency), so the answer is 3.")

q(28, "Redox Reactions",
  p(r"In the titration of \(\mathrm{KMnO_4}\) and oxalic acid in acidic medium, the change in oxidation number of carbon at the end point is ____"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{MnO_4^- + \overset{+3}{C_2}O_4^{2-} \longrightarrow Mn^{2+} + \overset{+4}{C}O_2}\)",
    "Change in oxidation state of carbon = 1"))

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Optical activity of an enantiomeric mixture is +12.6° and the specific rotation of (+) isomer is +30°. The optical purity is ____%.".replace(r"°", "°")),
  [], {"value": 42, "tolerance": 0},
  p(r"Optical purely \(= \dfrac{12.6}{30} \times 100 = 42\%\)"))

q(30, "Hydrocarbons",
  p("In the following reaction",
    img(30, 15, (175, 1140, 690, 1300), "benzene reacts with oleum (reaction I) to give benzenesulphonic acid, C6H5SO3H, which reacts with excess NaOH followed by H+ (reaction II) to give phenol", level=215),
    "The % yield for reaction I is 60% and that of reaction II is 50%. The overall yield of the complete reaction is ____%. [nearest integer]"),
  [], {"value": 30, "tolerance": 0},
  p(r"Overall yield is \(\dfrac{60}{100} \times \dfrac{50}{100} \times 100 = 30\%\)"))

paper.save()
