"""25 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p("Bonding in which of the following diatomic molecule(s) become(s) stronger, on the basis of MO Theory, by removal of an electron?",
    "(A) NO", r"(B) \(\mathrm{N_2}\)", r"(C) \(\mathrm{O_2}\)", r"(D) \(\mathrm{C_2}\)", r"(E) \(\mathrm{B_2}\)",
    "Choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("(A), (B), (C) only", "(B), (C), (E) only", "(A), (C) only", "(D) only"),
  ["C"],
  p(r"<table><tr><td>Species</td><td>\(\mathrm{B_2}\)</td><td>NO</td><td>\(\mathrm{N_2}\)</td><td>\(\mathrm{O_2}\)</td><td>\(\mathrm{C_2}\)</td></tr>"
    r"<tr><td>Bond order</td><td>1</td><td>2.5</td><td>3</td><td>2</td><td>2</td></tr>"
    r"<tr><td>Species</td><td>\(\mathrm{B_2^+}\)</td><td>\(\mathrm{NO^+}\)</td><td>\(\mathrm{N_2^+}\)</td><td>\(\mathrm{O_2^+}\)</td><td>\(\mathrm{C_2^+}\)</td></tr>"
    r"<tr><td>Bond order</td><td>0.5</td><td>3</td><td>2.5</td><td>2.5</td><td>1.5</td></tr></table>"))

q(2, "Surface Chemistry",
  p(r"<strong>Incorrect</strong> statement for Tyndall effect is:"),
  opts("The refractive indices of the dispersed phase and the dispersion medium differ greatly in magnitude.",
       "The diameter of the dispersed particles is much smaller than the wavelength of the light used.",
       "During projection of movies in the cinemas hall, Tyndall effect is noticed.",
       "It is used to distinguish a true solution from a colloidal solution."),
  ["B"],
  p("According to NCERT text",
    "*The diameter of the dispersed particles is not much smaller than the wavelength of the light used",
    "*The intensity of scattered light depends on the difference between the refractive indice of the D.P and D.M., In lyophobic colloids, this difference is appreciable and therefore the tyndal effect is quite well defined but in lyophilic sols the difference is very small and the tyndal effect is very weak.",
    "So, to show Tyndall effect the refractive indices of the dispersed phase and dispersion medium differ greatly in magnitude."))

at(3)

q(3, "Classification of Elements and Periodicity in Properties",
  p(r"The pair, in which ions are isoelectronic with \(\mathrm{Al^{3+}}\) is:"),
  opts(r"\(\mathrm{Br^-}\) and \(\mathrm{Be^{2+}}\)", r"\(\mathrm{Cl^-}\) and \(\mathrm{Li^+}\)",
       r"\(\mathrm{S^{2-}}\) and \(\mathrm{K^+}\)", r"\(\mathrm{O^{2-}}\) and \(\mathrm{Mg^{2+}}\)"),
  ["D"],
  p(r"<table><tr><td>Species</td><td>\(\mathrm{Al^{3+}}\)</td><td>\(\mathrm{Mg^{2+}}\)</td><td>\(\mathrm{Be^{2+}}\)</td><td>\(\mathrm{O^{2-}}\)</td><td>\(\mathrm{Br^-}\)</td><td>\(\mathrm{Cl^-}\)</td><td>\(\mathrm{Li^+}\)</td><td>\(\mathrm{S^{2-}}\)</td><td>\(\mathrm{K^+}\)</td></tr>"
    r"<tr><td>No. of \(e^-\)</td><td>10</td><td>10</td><td>2</td><td>10</td><td>36</td><td>18</td><td>2</td><td>18</td><td>18</td></tr></table>",
    r"So \(\mathrm{Mg^{2+}}\) and \(\mathrm{O^{2-}}\) are isoelectronic with \(\mathrm{Al^{3+}}\)"))

q(4, "General Principles and Processes of Isolation of Elements",
  p(r"Leaching of gold with dilute aqueous solution of NaCN in presence of oxygen gives complex [A], which on reaction with zinc forms the elemental gold and another complex [B]. [A] and [B], respectively are:"),
  opts(r"\(\mathrm{[Au(CN)_4]^-}\) and \(\mathrm{[Zn(CN)_2(OH)_2]^{2-}}\)", r"\(\mathrm{[Au(CN)_2]^-}\) and \(\mathrm{[Zn(OH)_4]^{2-}}\)",
       r"\(\mathrm{[Au(CN)_2]^-}\) and \(\mathrm{[Zn(CN)_4]^{2-}}\)", r"\(\mathrm{[Au(CN)_4]^{2-}}\) and \(\mathrm{[Zn(CN)_6]^{4-}}\)"),
  ["C"],
  p(r"\(\mathrm{4Au(s) + 8CN^-(aq) + 2H_2O(aq) + O_2(g) \longrightarrow 4[Au(CN)_2]^-(aq) + 4OH^-(aq)}\)",
    r"\(\mathrm{2[Au(CN)_2]^-(aq) + Zn(s) \longrightarrow [Zn(CN)_4]^{2-}(aq) + 2Au(s)}\)"))

q(5, "Chemical Bonding and Molecular Structure",
  p(r"Number of electron deficient molecules among the following",
    r"\(\mathrm{PH_3, B_2H_6, CCl_4, NH_3, LiH}\) and \(\mathrm{BCl_3}\) is"),
  opts("0", "1", "2", "3"),
  ["C"],
  p(r"Electron deficient among the given compounds: \(\mathrm{B_2H_6}\), \(\mathrm{BCl_3}\)"))

at(4)

q(6, "The s-Block Elements",
  p("Which one of the following alkaline earth metal ions has the highest ionic mobility in its aqueous solution?"),
  opts(r"\(\mathrm{Be^{2+}}\)", r"\(\mathrm{Mg^{2+}}\)", r"\(\mathrm{Ca^{2+}}\)", r"\(\mathrm{Sr^{2+}}\)"),
  ["D"],
  p("Smaller the size of ion greater is it's hydration &amp; greater is it's hydrated radii &amp; smaller is ionic mobility.",
    r"So order of ionic mobility: \(\mathrm{Be^{2+} \lt Mg^{2+} \lt Ca^{2+} \lt Sr^{2+} \lt Ba^{2+}}\)"),
  note="The solution's order of ionic mobility ends with Ba2+ (not an option), so among the options Sr2+ is the highest, matching the printed answer (D).")

q(7, "Coordination Compounds",
  p(r"White precipitate of AgCl dissolves in aqueous ammonia solution due to formation of:"),
  opts(r"\(\mathrm{[Ag(NH_3)_4]Cl_2}\)", r"\(\mathrm{[Ag(Cl)_2(NH_3)_2]}\)", r"\(\mathrm{[Ag(NH_3)_2]Cl}\)", r"\(\mathrm{[Ag(NH_3)Cl]Cl}\)"),
  ["C"],
  p(r"\(\mathrm{AgCl\downarrow + 2NH_4OH \rightarrow [Ag(NH_3)_2]Cl + 2H_2O}\)"))

at(5)

q(8, "The d- and f-Block Elements",
  p("Cerium (IV) has a noble gas configuration. Which of the following is <strong>correct</strong> statement about it?"),
  opts("It will not prefer to undergo redox reactions.", "It will prefer to gain electron and act as an oxidizing agent.",
       "It will prefer to give away an electron and behave as reducing agent.", "It acts as both, oxidizing and reducing agent."),
  ["B"],
  p(r"Formation of \(\mathrm{Ce^{IV}}\) is favoured by it's noble gas configuration but it is strong oxidant reverting to the +3 state. The \(E^\circ\) value for \(\mathrm{Ce^{4+}/Ce^{3+}}\) is \(E^0_{\mathrm{Ce^{4+}/Ce^{3+}}} = 1.74\) V is favourable for its oxidising nature."))

q(9, "The d- and f-Block Elements",
  p("Among the following, which is the strongest oxidizing agent?"),
  opts(r"\(\mathrm{Mn^{3+}}\)", r"\(\mathrm{Fe^{3+}}\)", r"\(\mathrm{Ti^{3+}}\)", r"\(\mathrm{Cr^{3+}}\)"),
  ["A"],
  p("Oxidising agent gets reduced.",
    r"Due to much large third ionization energy of Mn (required for changing \(d^5\) to \(d^4\)) is responsible for strong oxidising agent property of \(\mathrm{Mn^{3+}}\)",
    "Most stable oxidation state of",
    r"Ti \(\rightarrow\) +4; Cr \(\rightarrow\) +3; Fe \(\rightarrow\) +2; Mn \(\rightarrow\) +2 (acidic medium), 4 (basic medium)"))

q(10, "Environmental Chemistry",
  p("The eutrophication of water body results in:"),
  opts("loss of Biodiversity.", "breakdown of organic matter.", "increase in biodiversity.", "decrease in BOD."),
  ["A"],
  p("This process in which nutrient enriched water bodies support a dense plant population, which kills animal life by depriving it of oxygen and results in subsequent loss of biodiversity is known as Eutrophication."))

at(6)

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Phenol on reaction with dilute nitric acid, gives two products. Which method will be most efficient for large scale separation?"),
  opts("Chromatographic separation", "Fractional Crystallisation", "Steam distillation", "Sublimation"),
  ["C"],
  p(img(11, 6, (165, 525, 620, 690), "phenol with conc. HNO3 and H2SO4 gives 2-nitrophenol (labelled more volatile) and 4-nitrophenol", level=215),
    "Mixture of ortho &amp; para nitro phenol is separated by steam distillation as ortho isomer is steam volatile."))

q(12, "Hydrocarbons",
  p("In the following structures, which one is having staggered conformation with maximum dihedral angle?"),
  opts(img(12, 6, (225, 850, 480, 1090), "Newman projection with CH3 at top, CH3 at upper right, H at upper left, H at lower right, H at bottom", level=215),
       img(12, 6, (225, 1090, 480, 1305), "Newman projection with CH3 and H at top, H and H at left, H at lower right and CH3 at bottom right", level=215),
       img(12, 6, (655, 860, 890, 1100), "Newman projection with CH3 at top and CH3 at bottom (anti), H at upper left, upper right, lower left and lower right", level=215),
       img(12, 6, (655, 1100, 890, 1305), "Newman projection with CH3 and CH3 both at the top, H at left, H at lower left, H at lower right and H at right", level=215)),
  ["C"],
  p(r"Anti-conformation of butane along \(\mathrm{C_2{-}C_3}\) bond has maximum dihedral angle i.e. \(180^\circ\)."))

at(7)

q(13, "Hydrocarbons",
  p(r"The product formed in the following reaction \(\mathrm{(CH_3)_2C{=}CH_2 + H{-}C(CH_3)_3 \xrightarrow{H^\oplus}}\) ? is:"),
  opts(r"\(\mathrm{(CH_3)_2CH{-}CH_2{-}CH_2{-}CH(CH_3)_2}\)",
       r"\(\mathrm{(CH_3)_2CH{-}CH_2{-}C(CH_3)_3}\)",
       r"\(\mathrm{CH_3{-}CH(CH_3){-}CH(CH_3){-}CH(CH_3)_2}\)",
       r"\(\mathrm{(CH_3)_3C{-}C(CH_3)_3}\)"),
  ["B"],
  p(r"\(\mathrm{(CH_3)_2C{=}CH_2 \xrightarrow{H^+} (CH_3)_3C^+ + (CH_3)_2C{=}CH_2 \longrightarrow (CH_3)_3C{-}CH_2{-}C^+(CH_3)_2 \longrightarrow (CH_3)_3C{-}CH_2{-}CH(CH_3)_2}\)"))

q(14, "Haloalkanes and Haloarenes",
  p("The IUPAC name of ethylidene chloride is:"),
  opts("1-Chloroethene", "1-Chloroethyne", "1,2-Dichloroethane", "1,1-Dichloroethane"),
  ["D"],
  p(r"\(\mathrm{CH_3{-}CHCl_2}\) (1,1-Dichloroethane)"))

at(8)

q(15, "Haloalkanes and Haloarenes",
  p(r"The major product in the reaction \(\mathrm{(CH_3)_3C{-}Cl + K^+\,{}^-O{-}C(CH_3)_3 \longrightarrow}\) ? is:"),
  opts(r"<em>t</em>-Butyl ethyl ether", "2,2-Dimethyl butane", "2-Methyl pent-1-ene", "2-Methyl prop-1-ene"),
  ["D"],
  p(img(15, 8, (170, 555, 660, 720), "tert-butoxide removes a hydrogen from a methyl of tert-butyl chloride (E2) giving 2-methylpropene (CH3)2C=CH2 and t-BuOH", level=215),
    "t-butoxide ion carryout Elimination reaction at 3º alkyl halide"))

q(16, "Alcohols, Phenols and Ethers",
  p("The intermediate X, in the reaction:",
    img(16, 8, (170, 850, 745, 1230), "phenol treated with CHCl3 and aqueous NaOH gives intermediate [X], which on (1) NaOH, (2) H+ gives salicylaldehyde (2-hydroxybenzaldehyde)", level=215),
    "is:"),
  opts(img(16, 9, (210, 140, 450, 346), "2-(trichloromethyl)phenol: benzene ring with OH and CCl3 on adjacent carbons", level=215),
       img(16, 9, (210, 350, 450, 540), "2-(dichloromethyl)phenol: benzene ring with OH and CHCl2 on adjacent carbons", level=215),
       img(16, 9, (640, 130, 890, 345), "sodium 2-(dichloromethyl)phenoxide: benzene ring with O-Na+ and CHCl2 on adjacent carbons", level=215),
       img(16, 9, (640, 340, 890, 540), "sodium 2-(trichloromethyl)phenoxide: benzene ring with O-Na+ and CCl3 on adjacent carbons", level=215)),
  ["C"],
  p(img(16, 9, (170, 575, 700, 845), "Reimer-Tiemann mechanism: phenoxide attacks dichlorocarbene to give a cyclohexadienone with CCl2 anion, which takes a proton (from water) to give CHCl2 and then loses a proton to give the 2-(dichloromethyl)phenoxide ion", level=215)))

at(9)

q(17, "Alcohols, Phenols and Ethers",
  p("In the following reaction:",
    img(17, 9, (170, 950, 940, 1162), "cumene (isopropylbenzene) plus O2 gives cumene hydroperoxide, C6H5-C(CH3)2-O-O-H, which with H+/H2O gives A and B", level=215),
    "The compounds A and B respectively are:"),
  opts(img(17, 10, (205, 135, 545, 332), "toluene and CH3COOH", level=215),
       img(17, 10, (205, 328, 545, 508), "resorcinol (benzene-1,3-diol) and CH3COCH3", level=215),
       img(17, 10, (640, 135, 990, 335), "phenol and CH3COCH3", level=215),
       img(17, 10, (640, 326, 990, 508), "catechol (benzene-1,2-diol) and CH3COCH3", level=215)),
  ["C"],
  p(img(17, 10, (170, 565, 700, 850), "cumene with O2/hv gives cumene hydroperoxide; protonation of the O-OH, migration of the phenyl group and several steps give phenol and acetone", level=215),
    "Cumene hydroperoxide undergoes rearrangement to give phenol and acetone."))

at(10)

q(18, "Amines",
  p(r"The reaction of \(\mathrm{R{-}CO{-}NH_2}\) with bromine and KOH gives \(\mathrm{RNH_2}\) as the end product. Which one of the following is the intermediate product formed in this reaction?"),
  opts(r"\(\mathrm{R{-}CO{-}NH{-}Br}\)", r"\(\mathrm{R{-}NH{-}Br}\)", r"\(\mathrm{R{-}N{=}C{=}O}\)", r"\(\mathrm{R{-}CO{-}NBr_2}\)"),
  ["C"],
  p(img(18, 11, (170, 130, 700, 280), "Hofmann bromamide reaction: RCONH2 with KOH gives the amide anion, which reacts with Br-Br to give RCONHBr; migration of R gives the intermediate isocyanate R-N=C=O", level=215)))

at(11)

q(19, "Chemistry in Everyday Life",
  p("Using very little soap while washing clothes, does not serve the purpose of cleaning of clothes, because:"),
  opts("soap particles remain floating in water as ions.", "the hydrophobic part of soap is not able to take away grease.",
       "the micelles are not formed due to concentration of soap, below its CMC value.",
       "colloidal structure of soap in water is completely disturbed."),
  ["C"],
  p("Micelle or associate colloid formation occurs above a certain conc. known as CMC."))

q(20, "Chemistry in Everyday Life",
  p("Which one of the following is an example of artificial sweetner?"),
  opts("Bithional", "Alitame", "Salvarsan", "Lactose"),
  ["B"],
  p("Alitame is an aspartic acid containing dipeptide artificial sweetner."))

q(21, "Some Basic Concepts of Chemistry",
  p(r"The number of N atoms in 681 g of \(\mathrm{C_7H_5N_3O_6}\) is \(x \times 10^{21}\). The value of \(x\) is ________. (\(N_A = 6.02 \times 10^{23}\) mol\(^{-1}\)) (Nearest Integer)"),
  [],
  {"value": 5418, "tolerance": 0},
  p(r"Moles of compound (\(\mathrm{C_6H_5N_3O_6}\)) = \(\frac{645}{215}\) = 3 mol",
    "moles of Nitrogen = 9 mole",
    r"No. of atoms of Nitrogen = \(9 \times 6.02 \times 10^{23}\)",
    r"= \(54.18 \times 10^{23}\)",
    r"= \(5418 \times 10^{21}\)"),
  note="The solution misprints the formula as C6H5N3O6 and uses 645 g and 215 g/mol instead of 681 g and 227 g/mol for C7H5N3O6; the mole count (3) and the answer 5418 are correct.")

at(12)

q(22, "The Solid State",
  p(r"The distance between \(\mathrm{Na^+}\) and \(\mathrm{Cl^-}\) ions in solid NaCl of density 43.1 g cm\(^{-3}\) is ________ \(\times 10^{-10}\) m. (Nearest Integer)",
    r"(Given: \(N_A = 6.02 \times 10^{23}\) mol\(^{-1}\))"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"For NaCl Z = 4 &amp; M = 58.5 gram",
    r"\(d = \frac{Z \times M}{N_A \times Volume}\)",
    r"\(43.1 = \frac{4 \times 58.5}{6 \times 10^{23} \times [a]^3}\)",
    r"\(a^3 = \frac{4 \times 58.5}{6 \times 43.1} \times 10^{-23}\) = \(0.9 \times 10^{-23}\) = \(9 \times 10^{-24}\)",
    r"a = \(2.08 \times 10^{-8}\) cm",
    r"\(d_{\mathrm{Na^+ + Cl^-}} = \frac{a}{2} = \frac{2.08 \times 10^{-10}}{2}\) m",
    "Ans: 1"))

q(23, "Structure of Atom",
  p(r"The longest wavelength of light that can be used for the ionisation of lithium atom (Li) in its ground state is \(x \times 10^{-8}\) m. The value of \(x\) is ________. (Nearest Integer)",
    r"(Given: Energy of the electron in the first shell of the hydrogen atom is \(-2.2 \times 10^{-18}\) J; \(h = 6.63 \times 10^{-34}\) Js and \(c = 3 \times 10^8\) ms\(^{-1}\))"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Electronic configuration of Li = \(1s^2\,2s^1\)",
    r"\((E_{\mathrm{Li}})_{n=2} = (E_{\mathrm H})\,\frac{Z^2}{n^2} = -2.2 \times 10^{-18} \times \frac{9}{4}\)",
    r"\(E = \left(\frac{hc}{\lambda}\right) = 2.2 \times 10^{-18} \times \frac{9}{4}\)",
    r"\(\frac{6.63 \times 10^{-34} \times 3 \times 10^8}{\lambda} = 2.2 \times 10^{-18} \times \frac{9}{4}\)",
    r"\(\lambda = 4 \times 10^{-8}\) m"))

at(13)

q(24, "Thermodynamics",
  p(r"The standard entropy change for the reaction",
    r"\(\mathrm{4Fe(s) + 3O_2(g) \rightarrow 2Fe_2O_3(s)}\) is \(-550\) J K\(^{-1}\) at 298 K.",
    r"[Given: The standard enthalpy change for the reaction is \(-165\) kJ mol\(^{-1}\)]. The temperature in K at which the reaction attains equilibrium is ________. (Nearest Integer)"),
  [],
  {"value": 300, "tolerance": 0},
  p(r"\(\mathrm{4Fe(s) + 3O_2(g) \rightarrow 3Fe_2O_3(s)}\)  \(\Delta S_r = -550\) J/K",
    r"\(\Delta S_r = -165\) kJ/mole",
    r"At equilibrium \(\Delta G = 0\)",
    r"\(T = \left(\frac{\Delta H}{\Delta S}\right)\) at equilibrium",
    r"\(= \frac{-165 \times 10^3}{-550}\) = 300 K"),
  note="The solution writes the product as 3Fe2O3 (the question has 2Fe2O3) and labels the enthalpy change as ΔS_r; the working and the answer 300 are unaffected.")

q(25, "Some Basic Concepts of Chemistry",
  p(r"1 L aqueous solution of \(\mathrm{H_2SO_4}\) contains 0.02 m mol \(\mathrm{H_2SO_4}\). 50% of this solution is diluted with deionized water to give 1 L solution (A). In solution (A), 0.01 m mol of \(\mathrm{H_2SO_4}\) are added. Total m mols of \(\mathrm{H_2SO_4}\) in the final solution is ________ \(\times 10^{-3}\) m mols."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"Initial moles of \(\mathrm{H_2SO_4}\) (in/Lit.) = 0.02",
    r"In 50% solution moles of \(\mathrm{H_2SO_4}\) = 0.01",
    r"Added moles of \(\mathrm{H_2SO_4}\) = 0.01",
    r"Total m mols of \(\mathrm{H_2SO_4}\) in resulting solution = 0.02",
    r"= \(20 \times 10^{-3}\) m mols",
    "Ans 20"),
  key='Verified on review (NTA key: 15, Resonance: 20)',
  note="Half the solution holds 0.01 mmol and 0.01 mmol more is added, so the final solution has 0.02 mmol = 20 x 10^-3 mmol; NTA's 15 does not follow from the data. The source prints the unit as x 10^3 m mols, a misprint for x 10^-3 that has been corrected in the question, and the working's 'moles'/'milimoles' have been corrected to m mols.")

q(26, "Thermodynamics",
  p(r"The standard free energy change (\(\Delta G^\circ\)) for 50% dissociation of \(\mathrm{N_2O_4}\) into \(\mathrm{NO_2}\) at 27°C and 1 atm pressure is \(-x\) J mol\(^{-1}\). The value of \(x\) is ________. (Nearest Integer)",
    r"[Given: \(R = 8.31\) J K\(^{-1}\) mol\(^{-1}\), \(\log 1.33 = 0.1239\), \(\ln 10 = 2.3\)]"),
  [],
  {"value": 710, "tolerance": 0},
  p(r"\(\mathrm{N_2O_4(g) \rightleftharpoons 2NO_2(g)}\)",
    r"\(1-\alpha\) \quad \(2\alpha\)",
    r"\(k_p = \frac{4\alpha^2 p}{1-\alpha^2} = \frac{4 \times (0.5)^2 \times 1}{1-(0.5)^2} = \frac{1}{0.75}\)",
    r"\(k_p = \frac{4}{3}\)",
    r"\(\Delta G^\circ = -2.3\,RT \log k_p\)",
    r"\(= -2.3 \times 8.31 \times 300 \times \log(1.33) = 710.4\) J mol\(^{-1}\) \(\approx 710\) J mol\(^{-1}\)"))

at(14)

q(27, "Electrochemistry",
  p("In a cell, the following reactions take place",
    r"\(\mathrm{Fe^{2+} \rightarrow Fe^{3+} + e^-}\) \quad \(E^\circ_{\mathrm{Fe^{3+}/Fe^{2+}}} = 0.77\) V",
    r"\(\mathrm{2I^- \rightarrow I_2 + 2e^-}\) \quad \(E^\circ_{\mathrm{I_2/I^-}} = 0.54\) V",
    r"The standard electrode potential for the spontaneous reaction in the cell is \(x \times 10^{-2}\) V 298 K. The value of \(x\) is ________. (Nearest Integer)"),
  [],
  {"value": 23, "tolerance": 0},
  p(r"\(E^0_{\mathrm{Cell}} = (E^0_{\mathrm{RP}})_C - (E^0_{\mathrm{RP}})_A\)",
    "= 0.77 − 0.54",
    "= 0.23 V",
    r"= \(23 \times 10^{-2}\) V",
    "Ans 23"))

q(28, "Chemical Kinetics",
  p(r"For a given chemical reaction",
    r"\(\gamma_1 A + \gamma_2 B \rightarrow \gamma_3 C + \gamma_4 D\)",
    r"Concentration of C changes from 10 mmol dm\(^{-3}\) to 20 mmol dm\(^{-3}\) in 10 seconds. Rate of appearance of D is 1.5 times the rate of disappearance of B which is twice the rate of disappearance A. The rate of appearance of D has been experimentally determined to be 9 mmol dm\(^{-3}\) s\(^{-1}\). Therefore the rate of reaction is ________ mmol dm\(^{-3}\) s\(^{-1}\). (Nearest Integer)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\frac{d[C]}{dt} = \left(\frac{20-10}{10}\right)\) = 1 milimole/dm\(^3\) sec",
    r"\(\gamma_1 A + \gamma_2 B \rightarrow \gamma_3 C + \gamma_4 D\)",
    r"\(\frac{d[D]}{dt} = 1.5\left(-\frac{d}{dt}[B]\right) = 9\) milimole/dm\(^3\) sec",
    r"\(\left(-\frac{d}{dt}[B]\right) = 2\left(-\frac{d}{dt}[A]\right)\)",
    r"Rate = \(-\frac{1}{\gamma_1}\frac{d[A]}{dt} = -\frac{1}{\gamma_2}\frac{d[B]}{dt} = \frac{1}{\gamma_3}\frac{d[C]}{dt} = \frac{1}{\gamma_4}\frac{d[D]}{dt}\)",
    r"(i) \(\frac{d[D]}{dt} = \frac{\gamma_4}{\gamma_2}\left[-\frac{d[B]}{dt}\right] = 1.5\left(-\frac{d}{dt}[B]\right)\), so \(\frac{\gamma_4}{\gamma_2} = 1.5\)",
    r"(ii) \(\frac{\gamma_2}{\gamma_1}\left[-\frac{d[A]}{dt}\right] = \left(-\frac{d}{dt}[B]\right) = 2\left(-\frac{d}{dt}[A]\right)\), so \(\frac{\gamma_2}{\gamma_1} = 2\)",
    r"(iii) \(\frac{d[C]}{dt} = \frac{\gamma_3}{\gamma_4}\left[\frac{d[D]}{dt}\right]\), \(1 = \frac{\gamma_3}{\gamma_4} \times 9\), so \(\frac{\gamma_4}{\gamma_3} = 9\)"),
  note="The printed solution stops at the ratios of the stoichiometric coefficients and does not show the final step. The printed answer is 1.")

at(15)

q(29, "Coordination Compounds",
  p(r"If \(\mathrm{[Cu(H_2O)_4]^{2+}}\) absorbs a light of wavelength 600 nm for d-d transition, then the value of octahedral crystal field splitting energy for \(\mathrm{[Cu(H_2O)_6]^{2+}}\) will be ________ \(\times 10^{-21}\) J. [Nearest integer]",
    r"(Given: \(h = 6.63 \times 10^{-34}\) Js and \(c = 3.08 \times 10^8\) ms\(^{-1}\))"),
  [],
  {"value": 766, "tolerance": 0},
  p(r"\(\Delta_t = \frac{hc}{\lambda} = \left(\frac{6.63 \times 10^{-34} \times 3.08 \times 10^8}{600 \times 10^{-9}}\right) = 340.34 \times 10^{-21}\) J",
    r"\(\Delta_o = \frac{9}{4}\Delta_t = \frac{9}{4} \times 340.34 \times 10^{-21} = 765.765 \times 10^{-21} \approx 766 \times 10^{-21}\) J"),
  key='Verified on review (printed key: 745)',
  note='With the given h and c = 3.08 x 10^8 m/s, the tetrahedral splitting is hc/lambda = 340.34 x 10^-21 J and the octahedral splitting is (9/4) x 340.34 = 765.8 x 10^-21 J, so the answer is 766 (taking the 4-coordinate complex as tetrahedral, as intended). The printed key 745 comes from c = 3 x 10^8 m/s and does not fit the given data.')

q(30, "Hydrocarbons",
  p(r"Number of grams of bromine that will completely react with 5.0 g of pent-1-ene is ________ \(\times 10^{-2}\) g. (Atomic mass of Br = 80 g/mol) [Nearest integer]"),
  [],
  {"value": 1143, "tolerance": 0},
  p(r"Moles of Pent-1-ene = \(\frac{5}{70}\)",
    r"Moles of \(\mathrm{Br_2}\) = \(\frac{5}{70}\)",
    r"Weight of \(\mathrm{Br_2}\) = \(\frac{5}{70} \times 160\)",
    "= 11.4286",
    r"= \(1142.86 \times 10^{-2}\) g \(\approx 1143 \times 10^{-2}\) g."),
  key='Verified on review (NTA key: 1136, Resonance: 1142)',
  note="One mole of Br2 (160 g) adds to one mole of pent-1-ene (C5H10, 70 g/mol), so the mass is (5/70) x 160 = 11.4286 g = 1142.86 x 10^-2 g, which rounds to 1143. Neither NTA's 1136 nor Resonance's truncated 1142 is the nearest integer; the working's last step has been corrected.")

paper.save()
