"""29 Jan 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(31, "Classification of Elements and Periodicity in Properties",
  p("The element having the highest first ionization enthalpy is"),
  opts("C", "N", "Al", "Si"),
  ["B"],
  p("In general ionisation enthalpy increases on moving left to right in the period and decreases on moving top to bottom in group. Hence 1<sup>st</sup> ionisation enthalpy is highest for N."))

q(32, "Hydrocarbons",
  p("Which of the following reaction is correct ?"),
  opts(r"\(\mathrm{C_2H_5CONH_2 + Br_2 + NaOH \longrightarrow C_2H_5CH_2NH_2 + Na_2CO_3 + NaBr + H_2O}\)",
       r"\(\mathrm{CH_3CH_2CH_2NH_2 \xrightarrow[H_2O]{HNO_2,\ 0^\circ C} CH_3CH_2OH + N_2 + HCl}\)",
       img(32, 11, (215, 783, 560, 865), "cyclohexene + Br2 with heat / UV light gives 1,2-dibromocyclohexane"),
       img(32, 11, (215, 872, 560, 958), "1-methylcyclohexene + HI gives 1-iodo-1-methylcyclohexane")),
  ["D"],
  p("The correct organic products of given reactions are as follows",
    r"1. \(\mathrm{C_2H_5CONH_2 + Br_2 + NaOH \rightarrow C_2H_5NH_2}\) (Hofmann-Bromamide reaction)",
    r"2. \(\mathrm{CH_3CH_2CH_2NH_2 \xrightarrow[H_2O]{HNO_2,\ 0^\circ C} CH_3CH_2CH_2OH}\)",
    "3.",
    img(32, 11, (205, 1098, 620, 1262), "cyclohexene + Br2 with heat / UV light gives 3-bromocyclohexene (major monobromination product)"),
    "4.",
    img(32, 11, (210, 1268, 560, 1352), "1-methylcyclohexene + HI gives 1-iodo-1-methylcyclohexane"),
    "Hence option (4) is correct."))

at(12)

q(33, "Practical Chemistry",
  p("A reagent which gives brilliant red precipitate with Nickel ions in basic medium is"),
  opts("Dimethyl glyoxime", "Meta-dinitrobenzene", r"Neutral \(\mathrm{FeCl_3}\)", "Sodium nitroprusside"),
  ["A"],
  p(img(33, 12, (180, 215, 985, 420), "Ni2+ + dimethyl glyoxime in basic medium gives [Ni(dmg)2], cherry red or brilliant red, square planar Ni with two dmg ligands and O-H...O hydrogen bonds")))

q(34, "Coordination Compounds",
  p(r"The correct IUPAC name of \(\mathrm{K_2MnO_4}\) is"),
  opts("Potassium tetraoxopermanganate (VI)", "Potassium tetraoxidomanganate (VI)",
       "Dipotassium tetraoxidomanganate (VII)", "Potassium tetraoxidomanganese (VI)"),
  ["B"],
  p(r"IUPAC name of \(\mathrm{K_2MnO_4}\) is", "Potassium tetraoxidomanganate (VI)"))

q(35, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Fluorine has most negative electron gain enthalpy in its group.",
    "<strong>Statement II :</strong> Oxygen has least negative electron gain enthalpy in its group.",
    "In the light of the above statements, choose the most appropriate from the options given below."),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["D"],
  p(r"\(-\Delta_{eg}H\) : \(\mathrm{Cl \gt F \gt Br \gt I}\) \(\Rightarrow\) 17<sup>th</sup> group",
    r"\(-\Delta_{eg}H\) : \(\mathrm{S \gt Se \gt Te \gt Po \gt O}\) \(\Rightarrow\) 16<sup>th</sup> group"))

q(36, "Haloalkanes and Haloarenes",
  p("Alkyl halide is converted into alkyl isocyanide by reaction with"),
  opts("KCN", "NaCN", r"\(\mathrm{NH_4CN}\)", "AgCN"),
  ["D"],
  p(r"\(\mathrm{P_1}\) \(\rightarrow\) KCN, NaCN, \(\mathrm{NH_4CN}\) are ionic in nature give \(\mathrm{CN^{\ominus}}\). So \(\mathrm{R{-}X + CN^{\ominus} \rightarrow R{-}CN}\)",
    r"\(\mathrm{P_2}\) \(\rightarrow\) AgCN is covalent in nature, only nitrogen donate its lone pair.",
    r"\(\mathrm{P_3}\) \(\rightarrow\) \(\mathrm{RX + AgCN \longrightarrow \underset{(Major)}{RNC} + AgX}\)"))

q(37, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Chromatographic technique/s based on the principle of differential adsorption is/are",
    "A. Column chromatography", "B. Thin layer chromatography", "C. Paper chromatography",
    "Choose the most appropriate answer from the options given below:"),
  opts("A only", "C only", "B only", "A & B only"),
  ["D"],
  p("Column chromatography and thin layer chromatography is based on principle of differential adsorption while paper chromatography is a type of partition chromatography."))

at(13)

q(38, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The ascending acidity order of the following H atoms is",
    img(38, 13, (185, 135, 900, 278), "circled H atoms: A HC≡C–H, B H2C=CH–H, C (CH3)3C–H, D H3C–CH2–H")),
  opts(r"\(\mathrm{D \lt C \lt B \lt A}\)", r"\(\mathrm{A \lt B \lt C \lt D}\)",
       r"\(\mathrm{C \lt D \lt B \lt A}\)", r"\(\mathrm{A \lt B \lt D \lt C}\)"),
  ["C"],
  p(r"Order of acidic strength of H attached to carbon : \(\mathrm{C_{sp} \gt C_{sp^2} \gt C_{sp^3}}\). Further differentiation is based on electronic effect of substituents, hence correct order is \(\mathrm{C \lt D \lt B \lt A}\)."))

q(39, "Amines",
  p("The product A formed in the following reaction is",
    img(39, 13, (460, 458, 770, 548), "aniline treated with NaNO2, HCl at 0 °C then Cu2Cl2 gives A")),
  opts(img(39, 13, (215, 585, 330, 678), "1,2-dichlorobenzene"),
       img(39, 13, (430, 572, 580, 670), "anilinium chloride"),
       img(39, 13, (645, 575, 760, 665), "chlorobenzene"),
       img(39, 13, (865, 585, 985, 678), "2-chloroaniline")),
  ["C"],
  p(img(39, 13, (180, 740, 720, 1045), "aniline with NaNO2, HCl at 0 °C gives benzenediazonium chloride, which with Cu2Cl2 (Sandmeyer's reaction) gives chlorobenzene (A)")))

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("According to IUPAC system, the compound",
    img(40, 13, (565, 1078, 677, 1160), "cyclohexene ring with OH on the carbon next to the double bond"),
    "is named as"),
  opts("1-Hydroxyhex-2-ene", "Cyclohex-1-en-2-ol", "Cyclohex-1-en-3-ol", "Cyclohex-2-en-1-ol"),
  ["D"],
  p(img(40, 13, (185, 1255, 315, 1370), "ring numbered with C1 bearing OH and the double bond between C2 and C3"),
    "is Cyclohex-2-en-1-ol"))

at(14)

q(41, "Biomolecules",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I<br>(Bio Polymer)</th><th></th><th>List-II<br>(Monomer)</th></tr>"
    "<tr><td>A.</td><td>Starch</td><td>I.</td><td>Nucleotide</td></tr>"
    "<tr><td>B.</td><td>Cellulose</td><td>II.</td><td>α-glucose</td></tr>"
    "<tr><td>C.</td><td>Nucleic acid</td><td>III.</td><td>β-glucose</td></tr>"
    "<tr><td>D.</td><td>Protein</td><td>IV.</td><td>α-amino acid</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A → I, B → III, C → IV, D → II", "A → IV, B → II, C → I, D → III",
       "A → II, B → III, C → I, D → IV", "A → II, B → I, C → III, D → IV"),
  ["C"],
  p("<table><tr><th>Biopolymer</th><th>Monomer</th></tr>"
    "<tr><td>Starch</td><td>α-D-glucose</td></tr>"
    "<tr><td>Cellulose</td><td>β-D-glucose</td></tr>"
    "<tr><td>Nucleic acid</td><td>Nucleotide</td></tr>"
    "<tr><td>Protein</td><td>α-amino acid (Natural amino acids)</td></tr></table>"))

q(42, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the reagents used for the following conversion",
    img(42, 14, (185, 599, 800, 818), "hydroxy cyclohexane bearing a CH2COOCH3 ester and a CH2CHO group is converted by A into the dialdehyde, by B into a bicyclic unsaturated aldehyde (CHO on the cyclopentene ring), and by C into the bicyclic alkene with a methyl group and a second ring double bond")),
  opts(r"A = DIBAL-H, B = \(\mathrm{NaOH_{(alc)}}\), C = Zn/HCl",
       r"A = DIBAL-H, B = \(\mathrm{NaOH_{(aq)}}\), C = \(\mathrm{NH_2{-}NH_2}\)/KOH, ethylene glycol",
       r"A = \(\mathrm{LiAlH_4}\), B = \(\mathrm{NaOH_{(alc)}}\), C = Zn/HCl",
       r"A = \(\mathrm{LiAlH_4}\), B = \(\mathrm{NaOH_{(aq)}}\), C = \(\mathrm{NH_2{-}NH_2}\)/KOH, ethylene glycol"),
  ["B"],
  p(img(42, 14, (180, 980, 1105, 1205), "ester reduced by DIBAL-H to the dialdehyde; intramolecular aldol condensation with aq NaOH gives the bicyclic enal; NH2-NH2/KOH, ethylene glycol (Wolff-Kishner reduction) gives the final product")))

q(43, "Alcohols, Phenols and Ethers",
  p("Phenol treated with chloroform in presence of sodium hydroxide, which further hydrolyzed in presence of an acid results"),
  opts("Benzene-1, 3-diol", "Salicylic acid", "2-Hydroxybenzaldehyde", "Benzene-1, 2-diol"),
  ["C"],
  p(img(43, 15, (180, 158, 530, 280), "phenol + NaOH, (i) CHCl3, (ii) H3O+ gives 2-hydroxybenzaldehyde with intramolecular H-bond"),
    "2-Hydroxybenzaldehyde or Salicylaldehyde",
    "is Reimer Tiemann reaction."))

at(15)

q(44, "The p-Block Elements",
  p("Anomalous behavior of oxygen is due to its"),
  opts("Small size and low electronegativity", "Large size and high electronegativity",
       "Large size and low electronegativity", "Small size and high electronegativity"),
  ["D"],
  p("Anomalous behavior of oxygen is due to small size and high electronegativity as compared to the elements of group 16."))

q(45, "Alcohols, Phenols and Ethers",
  p("Match List-I with List-II.",
    r"<table><tr><th></th><th>List-I<br>(Compound)</th><th></th><th>List-II<br>(pK<sub>a</sub> value)</th></tr>"
    "<tr><td>A.</td><td>Ethanol</td><td>I.</td><td>10.0</td></tr>"
    "<tr><td>B.</td><td>Phenol</td><td>II.</td><td>15.9</td></tr>"
    "<tr><td>C.</td><td>m-Nitrophenol</td><td>III.</td><td>7.1</td></tr>"
    "<tr><td>D.</td><td>p-Nitrophenol</td><td>IV.</td><td>8.3</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A → III, B → IV, C → I, D → II", "A → IV, B → I, C → II, D → III",
       "A → I, B → II, C → III, D → IV", "A → II, B → I, C → IV, D → III"),
  ["D"],
  p("Order of acidic strength of H attached to Oxygen depend on electronic effect of substituents attached to Oxygen.",
    r"pK<sub>a</sub> : Ethanol \(\gt\) Phenol \(\gt\) m-Nitrophenol \(\gt\) p-Nitrophenol is in the order of electro withdrawing effect/strength of substituent."))

q(46, "Structure of Atom",
  p("Match List I with List II.",
    "<table><tr><th></th><th>List I (Spectral Series for Hydrogen)</th><th></th><th>List II (Spectral Region/Higher Energy State)</th></tr>"
    "<tr><td>A.</td><td>Lyman</td><td>I.</td><td>Infrared region</td></tr>"
    "<tr><td>B.</td><td>Balmer</td><td>II.</td><td>UV region</td></tr>"
    "<tr><td>C.</td><td>Paschen</td><td>III.</td><td>Infrared region</td></tr>"
    "<tr><td>D.</td><td>Pfund</td><td>IV.</td><td>Visible region</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-II, B-IV, C-III, D-I"),
  ["D"],
  p("Correct match is as follows:",
    "<table><tr><th>Spectral series for hydrogen</th><th>Spectral region/Higher Energy state</th></tr>"
    "<tr><td>Lyman</td><td>UV region</td></tr>"
    "<tr><td>Balmer</td><td>Visible region</td></tr>"
    "<tr><td>Paschen</td><td>Infrared region</td></tr>"
    "<tr><td>Pfund</td><td>Infrared region</td></tr></table>"))

at(16)

q(47, "The d- and f-Block Elements",
  p("Which of the following acts as a strong reducing agent ? (Atomic number: Ce = 58, Eu = 63, Gd = 64, Lu = 71)"),
  opts(r"\(\mathrm{Gd^{3+}}\)", r"\(\mathrm{Eu^{2+}}\)", r"\(\mathrm{Lu^{3+}}\)", r"\(\mathrm{Ce^{4+}}\)"),
  ["B"],
  p(r"\(\mathrm{Eu^{2+}}\) is a strong reducing agent changing to the common +3 state while all other are provided at their higher oxidation states."))

q(48, "The d- and f-Block Elements",
  p("Which of the following statement are correct about Zn, Cd and Hg?",
    "A. They exhibit high enthalpy of atomization as the d-subshell is full.",
    "B. Zn and Cd do not show variable oxidation state while Hg shows +I and +II.",
    "C. Compounds of Zn, Cd and Hg are paramagnetic in nature.",
    "D. Zn, Cd and Hg are called soft metals.",
    "Choose the most appropriate from the options given below:"),
  opts("B, D only", "C, D only", "B, C only", "A, D only"),
  ["A"],
  p(r"Zn, Cd and Hg are not regarded as transition elements as they have \((n-1)d^{10}ns^2\) configuration so they have low enthalpy of atomization and their compounds are diamagnetic in general."))

q(49, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following will show geometrical isomerism?"),
  opts(img(49, 16, (215, 805, 355, 952), "3-bromo-1-methylidenecyclohexane"),
       img(49, 16, (428, 805, 580, 952), "3-bromo-1-(bromomethylidene)cyclohexane"),
       img(49, 16, (645, 776, 780, 952), "4-bromo-1-(bromomethylidene)cyclohexane"),
       img(49, 16, (860, 776, 995, 952), "4-bromo-1-methylidenecyclohexane")),
  ["B"],
  p("The geometrical isomers of",
    img(49, 16, (180, 1005, 700, 1172), "3-bromo-1-(bromomethylidene)cyclohexane is shown as two isomers with Br and H on the exocyclic carbon interchanged"),
    "While in case of other structures geometrical isomerism is not possible."))

q(50, "Practical Chemistry",
  p("On passing a gas, ‘X’, through Nessler’s reagent, a brown precipitate is obtained. The gas ‘X’ is"),
  opts(r"\(\mathrm{Cl_2}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{H_2S}\)", r"\(\mathrm{CO_2}\)"),
  ["B"],
  p(r"Nessler’s reagent is used for the test of \(\mathrm{NH_3}\).",
    r"\(\mathrm{NH_3 + HgI_4^{2-} \xrightarrow{OH^-} \underset{brown\ ppt}{HgO.Hg(NH_2)I}\downarrow}\)"))

at(17)

q(51, "Thermodynamics",
  p(r"Standard enthalpy of vapourisation for \(\mathrm{CCl_4}\) is 30.5 kJ mol<sup>–1</sup>. Heat required for vapourisation of 284 g of \(\mathrm{CCl_4}\) at constant temperature is ____ kJ. (Given molar mass in g mol<sup>–1</sup> ; C = 12, Cl = 35.5)"),
  [],
  {"value": 56, "tolerance": 0},
  p(r"Moles of \(\mathrm{CCl_4} = \frac{284}{154} = 1.844\)",
    r"Heat required = 1.844 mol \(\times\) 30.5 kJ mol<sup>–1</sup>",
    "= 56.24 kJ",
    r"\(\approx\) 56 kJ"),
  note="Solution corrected: moles of CCl4 = 1.844 (printed 1.8, which would not give 56.24 kJ)")

q(52, "Coordination Compounds",
  p(r"The oxidation number of iron in the compound formed during brown ring test for \(\mathrm{NO_3^-}\) ion is ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Brown ring complex is \(\mathrm{[Fe(H_2O)_5NO]^{2+}}\). It has Fe at +1 oxidation state that can be explained by magnetic moment data of complex. It is an example of ligand to metal charge transfer that is why Fe has +1 and NO has +1 oxidation state."))

q(53, "Equilibrium",
  p(r"The following concentrations were observed at 500K for the formation of \(\mathrm{NH_3}\) from \(\mathrm{N_2}\) and \(\mathrm{H_2}\). At equilibrium ; \(\mathrm{[N_2]} = 2 \times 10^{-2}\) M, \(\mathrm{[H_2]} = 3 \times 10^{-2}\) M and \(\mathrm{[NH_3]} = 1.5 \times 10^{-2}\) M. Equilibrium constant for the reaction is_____."),
  [],
  {"value": 417, "tolerance": 0},
  p(r"\(\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}\)",
    r"\[K_C = \frac{[\mathrm{NH_3}]^2}{[\mathrm{N_2}][\mathrm{H_2}]^3} = \frac{[1.5 \times 10^{-2}]^2}{[2 \times 10^{-2}][3 \times 10^{-2}]^3} = 416.67 \approx 417\]"))

q(54, "Electrochemistry",
  p(r"A constant current was passed through a solution of \(\mathrm{AuCl_4^-}\) ion between gold electrodes. After a period of 10.0 minutes, the increase in mass of cathode was 1.314g. The total charge passed through the solution is ____ \(\times 10^{-2}\) F. (Given atomic mass of Au = 197)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Moles of Au deposited \(= \frac{1.314}{197}\)",
    "Equivalents of Au deposited = Equivalents of Charge conducted",
    r"\(\frac{1.314 \times 3}{197}\) = Charge in F",
    "= 0.02001",
    r"\(\approx 2 \times 10^{-2}\)",
    "As one equivalent charge is one faraday."))

at(18)

q(55, "Chemical Kinetics",
  p(r"The half-life of radioisotope bromine-82 is 36 hours. The fraction which remains after one day is _____ \(\times 10^{-2}\). (Given antilog 0.2006 = 1.587)"),
  [],
  {"value": 63, "tolerance": 0},
  p(r"\(\lambda = \frac{2.303}{t}\log\frac{N_0}{N_t}\)",
    r"\(\frac{2.303 \times 0.301}{36} = \frac{2.303}{24}\log\frac{N_0}{N_t}\)",
    r"\(\log\frac{N_0}{N_t} = 0.2006\)",
    r"\(\frac{N_0}{N_t} = 1.587\)",
    r"\(\frac{N_t}{N_0} = 0.6301\)",
    r"\(= 63 \times 10^{-2}\)"))

q(56, "Chemical Bonding and Molecular Structure",
  p("The total number of anti bonding molecular orbitals, formed from 2s and 2p atomic orbitals in a diatomic molecules is"),
  [],
  {"value": 4, "tolerance": 0},
  p("In the formation of diatomic molecule, the total number of 2s and 2p orbitals participate is 8.",
    r"So, 8 molecular orbitals will form, four of which will be antibonding, hence answer will be 4, that are \(\sigma^*2s\), \(\pi^*2p_x\), \(\pi^*2p_y\), \(\sigma^*2p_z\)"))

q(57, "Some Basic Concepts of Chemistry",
  p(r"Molality of 0.8 M \(\mathrm{H_2SO_4}\) solution (density 1.06 g cm<sup>–3</sup>) is ________ \(\times 10^{-3}\) m."),
  [],
  {"value": 815, "tolerance": 0},
  p(r"\[\text{Molality} = \frac{\text{Molarity} \times 10^3}{(1000 \times d) - (\text{Molarity} \times \text{Molar mass})}\]",
    r"\[= \frac{0.8 \times 10^3}{1000 \times 1.06 - 0.8 \times 98}\]",
    "= 0.81499",
    r"\(= 815 \times 10^{-3}\)"))

q(58, "Chemical Bonding and Molecular Structure",
  p(r"The total number of molecules with zero dipole moment among \(\mathrm{CH_4}\), \(\mathrm{BF_3}\), \(\mathrm{H_2O}\), HF, \(\mathrm{NH_3}\), \(\mathrm{CO_2}\) and \(\mathrm{SO_2}\) is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{CH_4}\), \(\mathrm{BF_3}\), \(\mathrm{CO_2}\) are nonpolar while \(\mathrm{H_2O}\), HF, \(\mathrm{NH_3}\) and \(\mathrm{SO_2}\) are polar that can be explained by their geometry.",
    r"\(\mathrm{CH_4}\) : Tetrahedral, \(\mathrm{BF_3}\) : Trigonal planar,",
    r"\(\mathrm{CO_2}\) : Linear"))

q(59, "Some Basic Concepts of Chemistry",
  p("If 50 mL of 0.5 M oxalic acid is required to neutralize 25 mL of NaOH solution, the amount of NaOH in 50 mL of given NaOH solution is _________g."),
  [],
  {"value": 4, "tolerance": 0},
  p("Let molarity of NaOH is M.",
    r"Equivalents of \(\mathrm{H_2C_2O_4}\) = Equivalents of NaOH",
    r"\(0.5 \times 50 \times 10^{-3} \times 2 = M \times 25 \times 10^{-3} \times 1\)",
    "M = 2",
    "Mass of NaOH in 50 mL of such solution",
    r"\(= 2 \times 50 \times 10^{-3} \times 40\)",
    "= 4 g"))

at(19)

q(60, "Chemical Bonding and Molecular Structure",
  p("The total number of ‘Sigma’ and ‘Pi’ bonds in 2-formylhex-4-enoic acid is _______."),
  [],
  {"value": 22, "tolerance": 0},
  p("2-formylhex-4-enoic acid is",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CH(CHO){-}COOH}\)",
    "Sigma bonds : 19",
    "Pi bonds : 3"))

paper.save()
