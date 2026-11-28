"""31 Jan 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(31, "Organic Chemistry: Some Basic Principles and Techniques",
  p("‘Adsorption’ principle is used for which of the following purification method?"),
  opts("Sublimation", "Chromatography", "Extraction", "Distillation"),
  ["B"],
  p("Adsorption chromatography is based upon the differential adsorption of the various components of a mixture on a suitable adsorbent such as silica gel or alumina."))

q(32, "Classification of Elements and Periodicity in Properties",
  p("The correct sequence of electron gain enthalpy of the elements listed below is",
    "A. Ar", "B. Br", "C. F", "D. S",
    "Choose the most appropriate from the options given below"),
  opts(r"A \(\gt\) D \(\gt\) C \(\gt\) B", r"C \(\gt\) B \(\gt\) D \(\gt\) A",
       r"A \(\gt\) D \(\gt\) B \(\gt\) C", r"D \(\gt\) C \(\gt\) B \(\gt\) A"),
  ["C"],
  p("Electron gain enthalpy of",
    r"D \(\Rightarrow\) S = –200 kJ mol<sup>–1</sup>",
    r"C \(\Rightarrow\) F = –333 kJ mol<sup>–1</sup>",
    r"B \(\Rightarrow\) Br = –325 kJ mol<sup>–1</sup>",
    r"A \(\Rightarrow\) Ar = 96 kJ mol<sup>–1</sup>",
    r"A \(\gt\) D \(\gt\) B \(\gt\) C (source NCERT)"))

q(33, "Practical Chemistry",
  p("The compound that is white in colour is"),
  opts("ammonium arsinomolybdate", "lead sulphate", "ammonium sulphide", "lead iodide"),
  ["B"],
  p("Lead sulphate is a white solid, which appears white in microcrystalline form."))

q(34, "Chemical Bonding and Molecular Structure",
  p("The linear combination of atomic orbitals to form molecular orbitals takes place only when the combining atomic orbitals",
    "A. have the same energy",
    "B. have the minimum overlap",
    "C. have same symmetry about the molecular axis",
    "D. have different symmetry about the molecular axis",
    "Choose the most appropriate from the options given below."),
  opts("B, C, D only", "B and D only", "A, B, C only", "A and C only"),
  ["D"],
  p("Linear combination of atomic orbitals to form molecular orbitals takes place when",
    "• They have same energy",
    "• Maximum overlap",
    "• Have same symmetry about the molecular axis",
    "Hence, only A and C are correct."))

q(35, "The p-Block Elements",
  p(r"Consider the oxides of group 14 elements \(\mathrm{SiO_2}\), \(\mathrm{GeO_2}\), \(\mathrm{SnO_2}\), \(\mathrm{PbO_2}\), CO and GeO. The amphoteric oxides are"),
  opts(r"\(\mathrm{SnO_2}\), CO", r"\(\mathrm{SiO_2}\), \(\mathrm{GeO_2}\)", r"GeO, \(\mathrm{GeO_2}\)", r"\(\mathrm{SnO_2}\), \(\mathrm{PbO_2}\)"),
  ["D"],
  p(r"\(\mathrm{SnO_2}\) and \(\mathrm{PbO_2}\) \(\rightarrow\) Amphoteric oxides",
    r"CO \(\rightarrow\) Neutral oxide",
    r"GeO, \(\mathrm{SiO_2}\), \(\mathrm{GeO_2}\) \(\rightarrow\) Acidic oxides"))

at(10)

q(36, "The d- and f-Block Elements",
  p("The metals that are employed in the battery industries are",
    "A. Fe", "B. Mn", "C. Ni", "D. Cr", "E. Cd",
    "Choose the correct answer from the options given below:"),
  opts("A, B, C and D only", "A, B, C, D and E", "B, C and E only", "B, D and E only"),
  ["C"],
  p("Mn, Ni and Cd are metals that are employed in the battery industries.",
    r"Commercial dry cell has \(\rightarrow\) Zinc anode and \(\mathrm{MnO_2}\) + carbon black + \(\mathrm{NH_4Cl}\) paste cathode.",
    "Ni – Cd cell is a rechargeable cell.",
    r"\(\mathrm{Cd(s) + Ni(OH)_3(s) \rightarrow CdO(s) + 2Ni(OH)_2(s) + H_2O(l)}\)"))

q(37, "Biomolecules",
  p("Match List I with List II",
    "<table><tr><th colspan='2'>LIST I</th><th colspan='2'>LIST II</th></tr>"
    r"<tr><td>A.</td><td>Glucose/\(\mathrm{NaHCO_3}\)/Δ</td><td>I.</td><td>Gluconic acid</td></tr>"
    r"<tr><td>B.</td><td>Glucose/\(\mathrm{HNO_3}\)</td><td>II.</td><td>No reaction</td></tr>"
    r"<tr><td>C.</td><td>Glucose/HI/Δ</td><td>III.</td><td>n-hexane</td></tr>"
    r"<tr><td>D.</td><td>Glucose/Bromine water</td><td>IV.</td><td>Saccharic acid</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-IV, C-III, D-II", "A-III, B-II, C-I, D-IV", "A-IV, B-I, C-III, D-II", "A-II, B-IV, C-III, D-I"),
  ["D"],
  p(img(37, 10, (180, 808, 565, 1135), "Glucose with NaHCO3/heat gives no reaction; with HNO3 gives saccharic acid COOH(CHOH)4COOH; with HI/heat gives n-hexane; with Br2/H2O gives gluconic acid COOH(CHOH)4CH2OH")))

q(38, "Haloalkanes and Haloarenes",
  p("The product (C) in the below mentioned reaction is:",
    r"\(\mathrm{CH_3-CH_2-CH_2-Br \xrightarrow[\Delta]{KOH(alc)} A \xrightarrow{HBr} B \xrightarrow[KOH(aq)]{\Delta} C}\)"),
  opts("Propene", "Propan-2-ol", "Propan-1-ol", "Propyne"),
  ["B"],
  p("Propan-2-ol",
    r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow[\Delta]{alc.\,KOH} CH_3-CH=CH_2}\) (A)",
    r"\(\mathrm{\xrightarrow{HBr} CH_3-CH(Br)-CH_3}\) (B)",
    r"\(\mathrm{\xrightarrow[\Delta]{aq.\,KOH} CH_3-CH(OH)-CH_3}\) (C)"))

at(11)

q(39, "The d- and f-Block Elements",
  p("Identify correct statements from below:",
    "A. The chromate ion is square planar.",
    "B. Dichromates are generally prepared from chromates.",
    "C. The green manganate ion is diamagnetic.",
    r"D. Dark green coloured \(\mathrm{K_2MnO_4}\) disproportionates in a neutral or acidic medium to give permanganate.",
    "E. With increasing oxidation number of transition metal, ionic character of the oxides decreases.",
    "Choose the correct answer from the options given below:"),
  opts("B, D, E only", "A, D, E only", "B, C, D only", "A, B, C only"),
  ["A"],
  p("(A) Chromate ions are tetrahedral and not square planar.",
    r"(B) \(\mathrm{FeCr_2O_4 + Na_2CO_3 + O_2 \rightarrow Na_2CrO_4 + Fe_2O_3 + CO_2}\)",
    r"\(\mathrm{Na_2CrO_4 + H^+ \rightarrow Na_2Cr_2O_7 + Na^+}\)",
    r"(C) Manganate \(\rightarrow\) \(\mathrm{MnO_4^{2-}}\) \(\rightarrow\) 1 unpaired e<sup>–</sup> in Mn<sup>+6</sup> \(\rightarrow\) Paramagnetic",
    r"(D) \(\mathrm{K_2\overset{+6}{Mn}O_4 \xrightarrow{H^+} K\overset{+7}{Mn}O_4 + \overset{+4}{Mn}O_2 + H_2O}\) (Disproportionation)",
    r"(E) \(\mathrm{Mn_2O_7}\) \(\rightarrow\) Covalent; \(\mathrm{CrO_3}\), \(\mathrm{V_2O_5}\) has low melting point. Oxidation state increases then ionic character decreases."))

q(40, "Coordination Compounds",
  p("The correct statements from following are:",
    "A. The strength of anionic ligands can be explained by crystal field theory.",
    "B. Valence bond theory does not give a quantitative interpretation of kinetic stability of coordination compounds.",
    r"C. The hybridisation involved in formation of \(\mathrm{[Ni(CN)_4]^{2-}}\) complex is dsp<sup>2</sup>",
    r"D. The number of possible isomer(s) of cis-\(\mathrm{[PtCl_2(en)_2]^{2+}}\) is one",
    "Choose the correct answer from the options given below :"),
  opts("A, C only", "A, D only", "B, D only", "B, C only"),
  ["D"],
  p("(A) Strength of anionic ligands cannot be explained by CFT instead LFT i.e., ligand field theory explains the strength of ligands.",
    "(B) VBT does not give a quantitative interpretation of kinetic stability of coordination compounds.",
    r"(C) \(\mathrm{[Ni(CN)_4]^{2-}}\) \(\rightarrow\) Ni<sup>2+</sup> in presence of CN<sup>–</sup> ligand.",
    img(40, 11, (180, 1152, 612, 1388), "Ni2+ d8 configuration; in presence of CN- the 3d electrons pair up and one 3d, the 4s and two 4p orbitals take four CN- pairs: dsp2 hybridisation"),
    r"Square planar geometry since \(\rightarrow\) 4 dsp<sup>2</sup> hybridised orbitals created.",
    r"(D) cis-\(\mathrm{[PtCl_2(en)_2]^{2+}}\) \(\Rightarrow\) It has two possible isomers",
    img(40, 12, (180, 132, 470, 262), "the two non-superimposable mirror-image forms of cis-[PtCl2(en)2]")))

at(12)

q(41, "Equilibrium",
  p(r"For the given reaction, choose the correct expression of \(\mathrm{K_C}\) from the following.",
    r"\(\mathrm{Fe^{3+}(aq.) + SCN^-(aq.) \rightleftharpoons (FeSCN)^{2+}(aq.)}\)"),
  opts(r"\(\mathrm{K_c = \frac{[Fe^{3+}][SCN^-]}{[FeSCN^{2+}]}}\)",
       r"\(\mathrm{K_c = \frac{[FeSCN^{2+}]^2}{[Fe^{3+}][SCN^-]}}\)",
       r"\(\mathrm{K_c = \frac{[FeSCN^{2+}]}{[Fe^{3+}]^2[SCN^-]^2}}\)",
       r"\(\mathrm{K_c = \frac{[FeSCN^{2+}]}{[Fe^{3+}][SCN^-]}}\)"),
  ["D"],
  p("Given reaction :",
    r"\(\mathrm{Fe^{3+}(aq.) + SCN^-(aq.) \rightleftharpoons (FeSCN)^{2+}(aq.)}\)",
    r"\(\mathrm{K_c} = \frac{[\text{Product ions}]}{[\text{Reactant ions}]} = \mathrm{\frac{[FeSCN^{2+}]}{[Fe^{3+}][SCN^-]}}\)",
    "Correct answer is (4)"))

q(42, "Chemical Kinetics",
  p("Integrated rate law equation for a first order gas phase reaction is given by",
    r"(where \(P_i\) is initial pressure and \(P_t\) is total pressure at time t)"),
  opts(r"\(K = \frac{2.303}{t} \times \log \frac{2P_i}{(2P_i - P_t)}\)",
       r"\(K = \frac{2.303}{t} \times \log \frac{P_i}{(2P_i - P_t)}\)",
       r"\(K = \frac{2.303}{t} \times \frac{P_i}{(2P_i - P_t)}\)",
       r"\(K = \frac{2.303}{t} \times \log \frac{(2P_i - P_t)}{P_i}\)"),
  ["B"],
  p(r"\(\mathrm{A(g) \longrightarrow 2B(g)}\)",
    r"Initial : \(P_i\)",
    r"Pressure at time t: \(P_i - x\), \(2x\)",
    r"\(P_t = P_i - x + 2x\)",
    r"\(P_t = P_i + x\)",
    r"\(x = P_t - P_i\)",
    r"\(K = \frac{2.303}{t} \log \frac{\text{Initial pressure of A}}{\text{Pressure of A at time t}}\)",
    r"\(K = \frac{2.303}{t} \log \frac{P_i}{P_i - x} \Rightarrow \frac{2.303}{t} \log \frac{P_i}{P_i - P_t + P_i}\)",
    r"\(K = \frac{2.303}{t} \log \frac{P_i}{2P_i - P_t}\)"))

q(43, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List I with List II",
    "<table><tr><th colspan='2'>LIST I (Technique)</th><th colspan='2'>LIST II (Application)</th></tr>"
    "<tr><td>A.</td><td>Distillation</td><td>I.</td><td>Separation of glycerol from spent-lye</td></tr>"
    "<tr><td>B.</td><td>Fractional distillation</td><td>II.</td><td>Aniline-Water mixture</td></tr>"
    "<tr><td>C.</td><td>Steam distillation</td><td>III.</td><td>Separation of crude oil fractions</td></tr>"
    "<tr><td>D.</td><td>Distillation under reduced pressure</td><td>IV.</td><td>Chloroform-Aniline</td></tr></table>",
    "Choose the correct answer from the options given below."),
  opts("A-IV, B-III, C-II, D-I", "A-IV, B-I, C-II, D-III", "A-I, B-II, C-IV, D-III", "A-II, B-III, C-I, D-IV"),
  ["A"],
  p("A-IV: Chloroform and aniline can be separated by distillation.",
    "B-III: Separation of crude oil fractions in petroleum industry is done by fractional distillation.",
    "C-II: Aniline water mixture can be separated by steam distillation due to difference in boiling point.",
    "D-I: Separation of glycerol from spent-lye done by distillation under reduced pressure (vacuum distillation)."))

at(13)

q(44, "Solutions",
  p("Identify the mixture that shows positive deviations from Raoult’s law."),
  opts(r"\(\mathrm{(CH_3)_2CO + C_6H_5NH_2}\)", r"\(\mathrm{CHCl_3 + C_6H_6}\)",
       r"\(\mathrm{CHCl_3 + (CH_3)_2CO}\)", r"\(\mathrm{(CH_3)_2CO + CS_2}\)"),
  ["D"],
  p(img(44, 13, (180, 370, 830, 800), "(1) acetone + aniline: H-bonding between acetone and aniline is stronger than acetone-acetone and aniline-aniline; (2) chloroform + benzene: H-bonding between pi-cloud of benzene and H of chloroform (negative deviation); (3) chloroform + acetone: negative deviation due to H-bonding; (4) acetone + CS2: positive deviation because solute-solvent interaction is weaker than solute-solute and solvent-solvent")))

q(45, "Alcohols, Phenols and Ethers",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Alcohols react both as nucleophiles and electrophiles.",
    "<strong>Reason R:</strong> Alcohols react with active metals such as sodium, potassium and aluminium to yield corresponding alkoxides and liberate hydrogen.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is true but <strong>R</strong> is false",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is false but <strong>R</strong> is true"),
  ["A"],
  p(r"Assertion is correct \(\Rightarrow\)",
    img(45, 13, (180, 1112, 870, 1388), "alcohol as nucleophile attacking a carbocation to give an oxonium ion that loses H+; the O–H bond breaks when alcohol acts as nucleophile; the C–OH bond breaks when alcohol acts as electrophile"),
    img(45, 14, (180, 108, 640, 210), "R-CH2-OH protonated to R-CH2-OH2+, which is attacked by Br- giving Br-CH2-R + H2O"),
    "Reason is also correct :",
    img(45, 14, (180, 236, 700, 525), "2R-OH + 2Na gives sodium alkoxide + H2; t-butyl alcohol + Al gives aluminium tert-butoxide + H2; phenol + Na gives sodium phenoxide + H2")))

at(14)

q(46, "Alcohols, Phenols and Ethers",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    r"<strong>Assertion A:</strong> \(\mathrm{pK_a}\) value of phenol is 10.0 while that of ethanol is 15.9.",
    "<strong>Reason R:</strong> Ethanol is stronger acid than phenol.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is NOT the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is true but <strong>R</strong> is false",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is false but <strong>R</strong> is true"),
  ["B"],
  p(r"\(\mathrm{pK_a}\) of phenol = 10.0",
    r"\(\mathrm{pK_a}\) of ethanol = 15.9",
    r"Acid which has more \(\mathrm{pK_a}\) is weaker acid.",
    "Ethanol is weaker acid than phenol",
    img(46, 14, (180, 890, 600, 1070), "ethoxide ion: negative charge destabilised by +I effect of ethyl group; phenoxide ion: negative charge stabilised by -R effect of benzene ring"),
    "Hence, removal of H<sup>+</sup> is easier in case of phenol as compared to ethanol."))

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("A species having carbon with sextet of electrons and can act as electrophile is called"),
  opts("Pentavalent carbon", "Carbon free radical", "Carbocation", "Carbanion"),
  ["C"],
  p("Sextet of electron means 6 electrons in outermost shell.",
    "A species having six electron in outermost shell is electron deficient and hence can act as electrophile (electron loving). Carbocation is a species which have 6e<sup>–</sup>s in outermost shell and can act as E<sup>+</sup>."))

q(48, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:",
    r"<strong>Statement I:</strong> IUPAC name of \(\mathrm{HO-CH_2-(CH_2)_3-CH_2-COCH_3}\) is 7-hydroxyheptan-2-one.",
    "<strong>Statement II:</strong> 2-oxoheptan-7-ol is the correct IUPAC name for above compound.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Both <strong>statement I</strong> and <strong>statement II</strong> are incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>statement II</strong> is correct",
       "<strong>Statement I</strong> is correct but <strong>statement II</strong> is incorrect",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are correct"),
  ["C"],
  p(r"\(\mathrm{HO-\overset{7}{C}H_2-\overset{6}{C}H_2-\overset{5}{C}H_2-\overset{4}{C}H_2-\overset{3}{C}H_2-\overset{2}{C}(=O)-\overset{1}{C}H_3}\)",
    "Correct IUPAC name is",
    "7-Hydroxyheptan-2-one",
    "Hence, <strong>statement I</strong> is correct and <strong>statement II</strong> is incorrect."))

at(15)

q(49, "The p-Block Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Noble gases have very high boiling points.",
    "<strong>Statement II:</strong> Noble gases are monoatomic gases. They are held together by strong dispersion forces. Because of this they are liquefied at very low temperature. Hence, they have very high boiling points.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both <strong>statement I</strong> and <strong>statement II</strong> are true",
       "Both <strong>statement I</strong> and <strong>statement II</strong> are false",
       "<strong>Statement I</strong> is false but <strong>statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>statement II</strong> is false"),
  ["B"],
  p("Noble gases have very low melting and boiling points because noble gases are held together by weak dispersion forces.",
    "Even helium has lowest boiling point (4.2 K) of any known substance.",
    "Therefore, both <strong>statement I</strong> and <strong>II</strong> are incorrect"))

q(50, "Electrochemistry",
  p("Identify the factor from the following that does not affect electrolytic conductance of a solution."),
  opts("The nature of solvent used", "Concentration of the electrolyte",
       "The nature of the electrolyte added", "The nature of the electrode used"),
  ["D"],
  p("Conductivity of electrolytic solution depends upon:",
    "(i) Nature of electrolyte added.",
    "(ii) Size of ions produced and their solvation",
    "(iii) Nature of the solvent and viscosity.",
    "(iv) Concentration of the electrolyte.",
    "(v) Temperature (Increases with increase of temp.).",
    "It does not depend on nature of electrode used."))

q(51, "Coordination Compounds",
  p(r"The ‘spin only’ magnetic moment for \(\mathrm{[Ni(NH_3)_6]^{2+}}\) is ________ \(\times 10^{-1}\) BM.",
    "(given = atomic number of Ni : 28)"),
  [],
  {"value": 28, "tolerance": 0},
  p(r"\(\mathrm{[Ni(NH_3)_6]^{2+}}\) \(\Rightarrow\) Nickel in +2 oxidation state Ni<sup>2+</sup> in presence of 6 \(\mathrm{NH_3}\) ligand (strong field).",
    img(51, 15, (180, 1245, 632, 1390), "Ni2+ d8: 3d boxes split into t2g6 (all paired) and eg2 (two unpaired)"),
    r"Ni<sup>2+</sup> have two unpaired electrons, and forms sp<sup>3</sup>d<sup>2</sup> hybridisation in presence of 6 \(\mathrm{NH_3}\) ligand",
    r"\(\mu = \sqrt{n(n+2)} = \sqrt{2(2+2)} = \sqrt{2 \times 4}\)",
    r"\(\mu = \sqrt{8} = 2.82 \approx 2.8\) BM \(\approx 28 \times 10^{-1}\) BM",
    r"Hence, answer is \(\Rightarrow\) 28"))

at(16)

q(52, "Some Basic Concepts of Chemistry",
  p(r"Number of moles of methane required to produce 22 g \(\mathrm{CO_{2(g)}}\) after combustion is \(x \times 10^{-2}\) moles. The value of x is ______."),
  [],
  {"value": 50, "tolerance": 0},
  p("Reaction of combustion of methane:",
    r"\(\mathrm{CH_4 + 2O_2 \longrightarrow CO_2 + 2H_2O}\)",
    r"1 mol methane produce 1 mol \(\mathrm{CO_2}\).",
    r"\(\therefore\) 1 mol methane produce 44 g \(\mathrm{CO_2}\).",
    r"Hence, \(\frac{1}{2}\) mol \(\mathrm{CH_4}\) will produce 22 g \(\mathrm{CO_2}\).",
    r"\(\therefore\) Moles of methane required to produce 22 g \(\mathrm{CO_2}\) \(\Rightarrow\) 0.5 mol \(\Rightarrow 50 \times 10^{-2}\) mol",
    "Hence, the value of x = 50"))

q(53, "Hydrocarbons",
  p(r"Number of alkanes obtained on electrolysis of a mixture of \(\mathrm{CH_3COONa}\) and \(\mathrm{C_2H_5COONa}\) is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(53, 16, (180, 712, 680, 868), "2CH3COO- loses 2e- to give 2CH3COO radicals which lose CO2 to give 2 methyl radicals; likewise 2C2H5COO- gives 2 ethyl radicals + 2CO2"),
    r"\(\mathrm{\dot{C}_2H_5}\) and \(\mathrm{\dot{C}H_3}\) created.",
    r"\(\mathrm{\dot{C}H_3 + \dot{C}H_3 \longrightarrow CH_3-CH_3}\) (Ethane)",
    r"\(\mathrm{\dot{C}H_3 + \dot{C}_2H_5 \longrightarrow CH_3CH_2CH_3}\) (Propane)",
    r"\(\mathrm{\dot{C}_2H_5 + \dot{C}_2H_5 \longrightarrow CH_3CH_2CH_2CH_3}\) (Butane)",
    r"3 alkanes were obtained on electrolysis of \(\mathrm{CH_3COO^-Na^+}\) and \(\mathrm{C_2H_5COO^-Na^+}\) mixture."))

q(54, "Practical Chemistry",
  p(r"Molar mass of the salt from NaBr, \(\mathrm{NaNO_3}\), KI and \(\mathrm{CaF_2}\) which does not evolve coloured vapours on heating with concentrated \(\mathrm{H_2SO_4}\) is ______ g mol<sup>–1</sup>.",
    "(Molar mass in g mol<sup>–1</sup> : Na : 23, N : 14, K : 39, O : 16, Br : 80, I : 127, F : 19, Ca : 40)"),
  [],
  {"value": 78, "tolerance": 0},
  p(r"(1) \(\mathrm{NaBr + H_2SO_4 \xrightarrow{\Delta} Br_2 + SO_2 + H_2O + Na_2SO_4}\)",
    r"(2) \(\mathrm{NaNO_3 + H_2SO_4 \xrightarrow{\Delta} NO_2 + O_2 + H_2O + Na_2SO_4}\)",
    r"(3) \(\mathrm{KI + H_2SO_4 \xrightarrow{\Delta} I_2 + H_2S + H_2O + K_2SO_4}\)",
    r"(4) \(\mathrm{CaF_2 + H_2SO_4 \xrightarrow{\Delta} CaSO_4 + HF}\)",
    r"\(\mathrm{CaF_2}\) will not give coloured vapours on heating with conc. \(\mathrm{H_2SO_4}\).",
    r"Other will give coloured vapours due to formation of \(\mathrm{Br_2}\), \(\mathrm{NO_2}\), \(\mathrm{I_2}\).",
    r"\(\mathrm{Br_2}\) \(\rightarrow\) Red-brown colour",
    r"\(\mathrm{I_2}\) \(\rightarrow\) Violet colour",
    r"\(\mathrm{NO_2}\) \(\rightarrow\) Deep red orange gas.",
    r"Molar mass of \(\mathrm{CaF_2}\) \(\Rightarrow\) 40 + 19 + 19 = 78 g/mol"))

at(17)

q(55, "Aldehydes, Ketones and Carboxylic Acids",
  p("The product of the following reaction is P.",
    img(55, 17, (180, 310, 470, 465), "4-hydroxybenzaldehyde treated with (i) PhMgBr (1 equiv.), (ii) aq. NH4Cl"),
    "The number of hydroxyl groups present in the product P is ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(img(55, 17, (180, 535, 590, 668), "4-hydroxybenzaldehyde with PhMgBr (1 eq.) gives 4-(OMgBr)benzaldehyde + benzene"),
    "Number of hydroxyl group = zero.",
    img(55, 17, (180, 695, 450, 825), "4-(OMgBr)benzaldehyde with aq. NH4Cl gives 4-hydroxybenzaldehyde"),
    "Phenolic (–OH) group = 1"))

q(56, "Structure of Atom",
  p("The ionization energy of sodium in kJ mol<sup>–1</sup>, if electromagnetic radiation of wavelength 242 nm is just sufficient to ionize sodium atom is ______."),
  [],
  {"value": 494, "tolerance": 0},
  p(r"\(\lambda = 242\ \text{nm} = 242 \times 10^{-9}\ \text{m}\)",
    "Energy to just remove 1 electron from 1 mol sodium atom = Energy for removal of 1e<sup>–</sup> from 1 atom",
    r"\(\Rightarrow E = \frac{hc}{\lambda} = \frac{6.62 \times 10^{-34} \times 3 \times 10^8}{242 \times 10^{-9}}\)",
    "Energy for removal of 1e<sup>–</sup> from 1 mol atoms",
    r"\(\Rightarrow E = \frac{hc}{\lambda} \times N_A\)",
    r"\(E = \frac{6.62 \times 10^{-34} \times 3 \times 10^8 \times 6.023 \times 10^{23}}{242 \times 10^{-9}}\)",
    "E = 494.28 kJ/mol ≈ 494"))

q(57, "Chemical Bonding and Molecular Structure",
  p(r"The number of species from the following in which the central atom uses sp<sup>3</sup> hybrid orbitals in its bonding is ______.",
    r"\(\mathrm{NH_3}\), \(\mathrm{SO_2}\), \(\mathrm{SiO_2}\), \(\mathrm{BeCl_2}\), \(\mathrm{CO_2}\), \(\mathrm{H_2O}\), \(\mathrm{CH_4}\), \(\mathrm{BF_3}\)"),
  [],
  {"value": 4, "tolerance": 0},
  p(img(57, 18, (180, 128, 670, 865), "NH3 sp3 (one lone pair); SO2 sp2; SiO2 network, Si sp3; BeCl2 sp; CO2 sp; H2O sp3 (two lone pairs); CH4 sp3; BF3 sp2"),
    r"sp<sup>3</sup>: \(\mathrm{NH_3}\), \(\mathrm{SiO_2}\), \(\mathrm{H_2O}\), \(\mathrm{CH_4}\) = 4"))

at(18)

q(58, "Electrochemistry",
  p(r"One Faraday of electricity liberates \(x \times 10^{-1}\) gram atom of copper from copper sulphate. x is ______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu}\)",
    "2 Faraday will liberate = 1 mol Cu = 1 gram atom Cu",
    "1 Faraday will liberate = 0.5 mol Cu = 0.5 gram atom Cu",
    r"\(0.5 = 5 \times 10^{-1}\)",
    r"\(\therefore\) Ans \(\Rightarrow\) x = 5"))

q(59, "Thermodynamics",
  p(r"Consider the following reaction at 298 K. \(\mathrm{\frac{3}{2}O_{2(g)} \rightleftharpoons O_{3(g)}}\). \(K_p = 2.47 \times 10^{-29}\).",
    r"\(\Delta_r G^\ominus\) for the reaction is ___________ kJ. (Given R = 8.314 J K<sup>–1</sup> mol<sup>–1</sup>)"),
  [],
  {"value": 163, "tolerance": 0},
  p(r"\(\Delta G^\circ = -8.314 \times 298 \times 2.303 \times \log (2.47 \times 10^{-29})\)",
    r"\(\Delta G^\circ = +163199.52\) J",
    r"\(\Delta G^\circ = 163.2\) kJ",
    r"\(\Delta G^\circ \approx 163\) kJ"))

at(19)

q(60, "Haloalkanes and Haloarenes",
  p(img(60, 19, (180, 105, 570, 195), "CH3CH2Br + NaOH: with C2H5OH gives Product A; with H2O gives Product B"),
    "The total number of hydrogen atoms in product A and product B is ______."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{CH_3CH_2Br + NaOH \xrightarrow{C_2H_5OH} CH_2=CH_2}\) (A)",
    r"\(\mathrm{CH_3CH_2Br + NaOH \xrightarrow{H_2O} CH_3CH_2-OH}\) (B)",
    "In product A = 4 Hydrogen atoms are present. In product B = 6 Hydrogen atoms are present. Total H-atom = 4 + 6 = 10"))

paper.save()
