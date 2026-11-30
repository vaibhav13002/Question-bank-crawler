"""27 Aug 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF.

The paper prints Section A as 1-20 and Section B as 1-10; Section B is numbered 21-30 here so no two questions share a number.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-27-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>:",
    "<strong>List-I (Species)</strong>", r"(a) \(\mathrm{XeF_2}\)", r"(b) \(\mathrm{XeO_2F_2}\)", r"(c) \(\mathrm{XeO_3F_2}\)", r"(d) \(\mathrm{XeF_4}\)",
    "<strong>List-II (No. of lone pairs of electrons on the central atom)</strong>", "(i) 0", "(ii) 1", "(iii) 2", "(iv) 3",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a) – (iii), (b) – (ii), (c) – (iv), (d) – (i)", "(a) – (iii), (b) – (iv), (c) – (ii), (d) – (i)",
       "(a) – (iv), (b) – (i), (c) – (ii), (d) – (iii)", "(a) – (iv), (b) – (ii), (c) – (i), (d) – (iii)"),
  ["D"],
  p(img(1, 2, (165, 700, 720, 1200), "number of lone pairs on the central Xe atom drawn for each species: XeF2 (linear, 3 lone pairs), XeO2F2 (1 lone pair), XeO3F2 (0 lone pairs), XeF4 (square planar, 2 lone pairs)", level=200)))

q(2, "States of Matter",
  p(r"The unit of the van der Waals gas equation parameter 'a' in \(\left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT\) is:"),
  opts(r"\(\mathrm{kg\ ms^{-2}}\)", r"\(\mathrm{dm^3\ mol^{-1}}\)", r"\(\mathrm{atm\ dm^6\ mol^{-2}}\)", r"\(\mathrm{kg\ ms^{-1}}\)"),
  ["C"],
  p(r"Pressure correction \(\Delta P = \frac{an^2}{V^2}\)",
    r"\(a = \frac{\Delta P \times V^2}{n^2} = \frac{\mathrm{atm\,(Lit.)^2}}{\mathrm{(mole)^2}} = \frac{\mathrm{atm\,(dm^3)^2}}{\mathrm{(mole)^2}}\)",
    r"\(a = \mathrm{atm\,dm^6\,mol^{-2}}\)"))

at(3)

q(3, "General Principles and Processes of Isolation of Elements",
  p("Which refining process is generally used in the purification of low melting metals?."),
  opts("Liquation", "Chromatographic method", "Electrolysis", "Zone refining"),
  ["A"],
  p("<strong>Liquation :</strong> In this method a low melting metal like tin can be made to flow on a sloping surface. In this way it is separated from higher melting impurities.",
    "This process is used for the purification of the metal in which melting point of the metal to be purified should be lower than that of each of the impurities associated with the metal. This process is used for the purification of Sn and Zn, and for removing Pb from Zn-Ag alloy."))

q(4, "Hydrocarbons",
  p("In the following sequence of reactions, the final product D is:",
    img(4, 3, (165, 655, 985, 744), "propyne CH3-C≡C-H treated with NaNH2 gives (A); (A) with Br-CH2-CH2-CH(OH)-CH3 gives (B); (B) with H2/Pd-C gives (C); (C) with CrO3 gives the final product (D)", level=200)),
  opts(img(4, 3, (165, 744, 520, 806), "option 1: CH3-CH2-CH2-CH2-CH2-C(=O)-CH3, a ketone with the C=O above the carbon next to the terminal CH3", level=200),
       r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_2{-}CH_2{-}COOH}\)",
       img(4, 3, (165, 808, 500, 866), "option 3: H3C-CH2-CH2-CH2-CH2-C(=O)-H, an aldehyde with the C=O above the last carbon", level=200),
       r"\(\mathrm{H_3C{-}CH{=}CH{-}CH(OH){-}CH_2{-}CH_2{-}CH_3}\)"),
  ["A"],
  p(img(4, 3, (165, 890, 990, 1105), "propyne with NaNH2 (loss of NH3) gives CH3-C≡C-Na+ (A); with Br-CH2-CH2-CH(OH)-CH3 it gives the alkyne alcohol (B); H2/Pd-C gives the saturated alcohol heptan-2-ol (C); CrO3 oxidises it to the ketone heptan-2-one (D)", level=200)))

q(5, "Biomolecules",
  p("Out of following isomeric forms of uracil, which one is present in RNA ?"),
  opts(img(5, 3, (200, 1178, 322, 1322), "option 1: uracil as the hydroxy (enol) form, a pyrimidine ring with OH at the top, C=O at the bottom left and N-H at the bottom", level=200),
       img(5, 3, (415, 1178, 522, 1322), "option 2: uracil as the diketo form, a pyrimidine ring with C=O at the top, N-H next to it, C=O at the bottom left and N-H at the bottom", level=200),
       img(5, 3, (632, 1178, 752, 1322), "option 3: uracil as the dihydroxy form, a pyrimidine ring with OH at the top and HO at the bottom left, both ring nitrogens without H", level=200),
       img(5, 3, (848, 1178, 962, 1322), "option 4: uracil with C=O at the top, N-H next to it, HO at the bottom left and a ring N without H", level=200)),
  ["B"],
  p("Fact."))

at(4)

q(6, "Aldehydes, Ketones and Carboxylic Acids",
  p("The structure of the starting compound <strong>P</strong> used in the reaction given below is:",
    img(6, 4, (165, 182, 570, 262), "P treated with 1. NaOCl and 2. H3O+ gives but-2-enoic acid (crotonic acid), CH3-CH=CH-COOH, drawn as a zig-zag chain", level=200)),
  opts(img(6, 4, (200, 275, 350, 350), "option 1: pent-3-en-2-one, CH3-CH=CH-C(=O)-CH3, drawn as a zig-zag chain with the C=O at the bottom", level=200),
       img(6, 4, (635, 272, 825, 350), "option 2: pent-2-enal drawn as a zig-zag chain ending in CHO (C=O at the bottom, H at the right)", level=200),
       img(6, 4, (200, 392, 290, 468), "option 3: 3,4-dihydro-2H-pyran, a six-membered ring containing an O atom and one C=C", level=200),
       img(6, 4, (636, 358, 715, 458), "option 4: cyclopentanone, a five-membered ring with C=O at the top", level=200)),
  ["A"],
  p(img(6, 4, (165, 488, 880, 572), "pent-3-en-2-one with NaOCl (haloform reaction) gives the carboxylate ion of but-2-enoic acid, and H3O+ gives but-2-enoic acid", level=200)))

q(7, "Hydrogen",
  p("Deuterium resembles hydrogen in properties but:"),
  opts(r"emits \(\beta^+\) particles", "reacts slower than hydrogen", "reacts just as hydrogen", "reacts vigorously than hydrogen"),
  ["B"],
  p(r"Reactivity of Deuterium is less than hydrogen due to high bond dissociation energy of \(\mathrm{D_2}\).",
    r"Bond dissociation energy (kJ/mole): \(\mathrm{H_2}\) 435.88, \(\mathrm{D_2}\) 443.35"))

q(8, "The p-Block Elements",
  p(r"In polythionic acid, \(\mathrm{H_2S_xO_6}\) (x = 3 to 5) the oxidation state(s) of sulphur is/are:"),
  opts(r"+3 and +5 only", r"0 and + 5 only", r"+5 only", r"+6 only"),
  ["B"],
  p(img(8, 4, (170, 1011, 600, 1113), "H2SxO6 taken as H2S4O6, structure HO-S(=O)(=O)-S-S-S(=O)(=O)-OH: the two terminal sulphur atoms each carry two S=O and an OH (oxidation state +5) and the two middle sulphur atoms are in oxidation state 0", level=200)))

q(9, "The d- and f-Block Elements",
  p(r'The nature of oxides \(\mathrm{V_2O_3}\) and CrO is indexed as "X" and "Y" type respectively. The correct set of X and Y is:'),
  opts("X = basic Y = amphoteric", "X = amphoteric Y = basic", "X = basic Y = basic", "X = acidic Y = acidic"),
  ["C"],
  p(r"Nature of the oxides: (i) \(\mathrm{V_2O_3}\): Basic; (ii) CrO: Basic."))

at(5)

q(10, "Haloalkanes and Haloarenes",
  p("In the following sequence of reactions of P is:",
    img(10, 5, (165, 150, 730, 246), "chlorocyclopentane treated with Mg in dry ether gives [A], and [A] with ethanol gives P (major product)", level=200)),
  opts(img(10, 5, (203, 410, 282, 492), "option 1: cyclopentene, a five-membered ring with one C=C", level=200),
       img(10, 5, (635, 398, 850, 492), "option 2: a cyclopentene ring with an O-CH2CH3 group on a ring carbon next to the C=C", level=200),
       img(10, 5, (203, 498, 390, 582), "option 3: ethylcyclopentane, a five-membered ring with a CH2CH3 group", level=200),
       img(10, 5, (635, 503, 712, 582), "option 4: cyclopentane, a five-membered ring", level=200)),
  ["D"],
  p(img(10, 5, (165, 605, 750, 682), "chlorocyclopentane with Mg/ether gives cyclopentylmagnesium chloride, and C2H5OH then gives cyclopentane", level=200)))

q(11, "The Solid State",
  p(r"Match items of <strong>List-I</strong> with those of <strong>List-II</strong>:",
    "<strong>List-I (Property)</strong>", "(a) Diamagnetism", "(b) Ferrimagnetism", "(c) Paramagnetism", "(d) Antiferromagnetism",
    "<strong>List-II (Example)</strong>", r"(i) MnO", r"(ii) \(\mathrm{O_2}\)", r"(iii) NaCl", r"(iv) \(\mathrm{Fe_3O_4}\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a) – (i), (b) – (iii), (c) – (iv), (d) – (ii)", "(a) – (iv), (b) – (ii), (c) – (i), (d) – (iii)",
       "(a) – (iii), (b) – (iv), (c) – (ii), (d) – (i)", "(a) – (ii), (b) – (i), (c) – (iii), (d) – (iv)"),
  ["C"],
  p("MnO - Antiferromagnetism", r"\(\mathrm{O_2}\) - Paramagnetism", "NaCl - Diamagnetism", r"\(\mathrm{Fe_3O_4}\) - Ferrimagnetism"))

at(6)

q(12, "Chemical Bonding and Molecular Structure",
  p("In which one of the following molecules strongest back donation of an electron pair from halide to boron is expected?"),
  opts(r"\(\mathrm{BI_3}\)", r"\(\mathrm{BBr_3}\)", r"\(\mathrm{BCl_3}\)", r"\(\mathrm{BF_3}\)"),
  ["D"],
  p(img(12, 6, (180, 250, 530, 394), "back donation in BF3: a lone pair on each fluorine is donated into the empty p orbital of boron, shown with curved arrows between the p orbitals and, on the right, with arrows from the three F atoms towards B", level=200),
    r"Due to small size atom show strongest back bonding in \(\mathrm{BF_3}\).",
    r"In case of \(\mathrm{BF_3}\) (2P – 2P back bonding) while in \(\mathrm{BCl_3}\) (2P–3P), \(\mathrm{BBr_3}\) (2P – 4P) &amp; \(\mathrm{BI_3}\) (2P – 5P) back bonding.",
    "So extent of back bonding is maximum in (2P – 2P)"))

q(13, "Environmental Chemistry",
  p(r"The gas 'A' is having very low reactivity reaches to stratosphere. It is non-toxic and non-flammable but dissociated by UV-radiations in stratosphere. The intermediates formed initially from the gas 'A' are:"),
  opts(r"\(\mathrm{{}^{\bullet}CFCl_2 + {}^{\bullet}CH_3}\)", r"\(\mathrm{{}^{\bullet}Cl + {}^{\bullet}CF_2Cl}\)",
       r"\(\mathrm{{}^{\bullet}CH_3 + {}^{\bullet}CF_2Cl}\)", r"\(\mathrm{{}^{\bullet}ClO + {}^{\bullet}CF_2Cl}\)"),
  ["B"],
  p(r"\(\mathrm{\underset{(CFCs)}{CF_2Cl_2(g)} \xrightarrow{UV} {}^{\bullet}Cl(g) + {}^{\bullet}CF_2Cl(g)}\)"))

q(14, "Coordination Compounds",
  p("Acidic ferric chloride solution on treatment with excess of potassium ferrocyanide gives a Prussian blue coloured colloidal species. It is:"),
  opts(r"\(\mathrm{K_5Fe[Fe(CN)_6]_2}\)", r"\(\mathrm{HFe[Fe(CN)_6]}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"\(\mathrm{KFe[Fe(CN)_6]}\)"),
  ["D"],
  p(r"\(\mathrm{FeCl_3 + K_4[Fe(CN)_6] \longrightarrow KFe[Fe(CN)_6] + 3KCl}\)",
    r"\(\mathrm{FeCl_3}\) is limiting reagent. So not all potassium is displaced."))

q(15, "Amines",
  p(r"Which of the following is <strong>not</strong> a correct statement for primary aliphatic amines?"),
  opts("Primary amines on treating with nitrous acid solution form corresponding alcohols.",
       "Primary amines can be prepared by Gabriel phthalimide synthesis.",
       "The intermolecular association in primary amines is less than the intermolecular association in secondary amines.",
       "Primary amines are less basic than the secondary amines."),
  ["C"],
  p("The intermolecular association in primary amines is more than the intermolecular association in secondary amines due to 2-H atoms are present on nitrogen."))

at(7)

q(16, "The s-Block Elements",
  p("The number of water molecules in gypsum, dead bump plaster and plaster of Paris, respectively are:"),
  opts("5, 0 and 0.5", "0.5, 0 and 2", "2, 0 and 1", "2, 0 and 0.5"),
  ["D"],
  p(r"Gypsum = \(\mathrm{CaSO_4 \cdot 2H_2O}\)",
    r"Plaster of paris (POP) = \(\mathrm{CaSO_4 \cdot \frac{1}{2}H_2O}\)",
    r"Dead burnt of plaster = \(\mathrm{CaSO_4}\)"))

q(17, "Chemistry in Everyday Life",
  p(img(17, 7, (170, 375, 790, 885), "four structures: (A) morphine, a fused ring system with N-CH3, an aromatic ring bearing HO, an ether O bridge and an OH on the ring; (B) a benzodiazepine with N-CH3, a C=O, a ring N and a phenyl group on the seven-membered ring; (C) a hydroxy-substituted indoline with a CH2CH2NH2 side chain and ring N-H; (D) the same ring system as (A) with H3CO in place of HO (the methyl ether of morphine)", level=200),
    "The correct statement about (A), (B), (C) and (D) is:"),
  opts("(B), (C) and (D) are tranquillizers", "(A), (B) and (C) are narcotic analgesics", "(B) and (C) are tranquilizers", "(A) and (D) are tranquilizers"),
  ["C"],
  p(img(17, 7, (170, 1070, 700, 1315), "morphine (left) and heroin (right): the same ring system with N-CH3 and a ring OH; morphine has HO on the aromatic ring and heroin has H3CO", level=200),
    img(17, 8, (170, 125, 680, 365), "serotonin (left), a hydroxy-substituted indoline with a CH2CH2NH2 side chain, and Valium (right), a benzodiazepine with N-CH3, a C=O, a ring N and a phenyl group", level=200),
    "Morphine &amp; Heroin are Narcotic analgesic while Valium and Serotonin are tranquilizers."))

at(8)

q(18, "Surface Chemistry",
  p("Tyndall effect is more effectively shown by:"),
  opts("true solution", "suspension", "lyophilic colloidal", "lyophobic colloid"),
  ["D"],
  p("Tyndall effect is due to Scattering of light.",
    "Lyophilic colloids: They do not show tyndall effect.",
    "Lyophobic colloids: They show tyndall effect."))

q(19, "Amines",
  p(img(19, 8, (165, 618, 745, 728), "2-methylpentanoyl-type acid chloride, (CH3)2CH-CH2-CH2-C(=O)-Cl, treated with (i) alcoholic NH3, (ii) NaOH, Br2, (iii) NaNO2, HCl, (iv) H2O to give the major product", level=200)),
  opts(img(19, 8, (200, 835, 420, 905), "option 1: CH3-CH(CH3)-CH2-CH2OH, with a CH3 branch below the second carbon", level=200),
       img(19, 8, (630, 835, 850, 905), "option 2: CH3-CH(CH3)-CH2-CH2OH, with a CH3 branch below the second carbon (printed identical to option 1)", level=200),
       img(19, 8, (200, 905, 420, 1010), "option 3: CH3-CH(CH3)-CH(Br)-CH2OH, with Br above the third carbon and a CH3 branch below the second carbon", level=200),
       img(19, 8, (630, 945, 850, 1010), "option 4: CH3-CH(CH3)-CH2-CH2-Cl, with a CH3 branch below the second carbon", level=200)),
  ["A", "B"],
  p(img(19, 8, (165, 1060, 1090, 1195), "the acid chloride with alcoholic NH3 gives the amide (CH3)2CH-CH2-CH2-CONH2; NaOH, Br2 (Hofmann bromamide) gives the amine (CH3)2CH-CH2-CH2-NH2; NaNO2/HCl then gives the alcohol (CH3)2CH-CH2-CH2-OH", level=200)),
  key="Verified on review (printed key: option 1; option 2 is printed identical)",
  note="Options (1) and (2) are printed identically as CH3-CH(CH3)-CH2-CH2OH. The acid chloride gives the amide, Hofmann degradation gives (CH3)2CH-CH2-CH2-NH2 (one carbon fewer), and NaNO2/HCl then gives 3-methylbutan-1-ol, which is that structure, so both options are accepted.")

q(20, "Alcohols, Phenols and Ethers",
  p(r"Given below are two statements: one is labelled as <strong>Assertions (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertions (A)</strong> : Synthesis of ethyl phenyl ether may be achieved by Williamson synthesis.",
    "<strong>Reason (R)</strong> : Reaction of bromobenzene with sodium ethoxide yields ethyl phenyl ether.",
    r"In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts(r"<strong>(A)</strong> is correct but <strong>(R)</strong> is not correct.",
       r"<strong>(A)</strong> is not correct but <strong>(R)</strong> is correct.",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>.",
       r"Both <strong>(A)</strong> and <strong>(R)</strong> are correct but <strong>(R)</strong> is NOT the correct explanation of <strong>(A)</strong>."),
  ["A"],
  None)

at(9)

q(21, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In Carius method for estimation of halogens, 0.2 g of an organic compound gave 0.188 g of AgBr. The percentage of bromine in the compound is _________. (Nearest integer)",
    "[Atomic mass: Ag = 108, Br = 80]"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(\% \text{ of X} = \dfrac{\text{Atomic mass of X}}{\text{Molecular mass of AgX}} \times \dfrac{\text{wt. of AgX}}{\text{wt. of organic halide}} \times 100\)",
    r"\(= \dfrac{80}{188} \times \dfrac{0.188}{0.2} \times 100 = 40\%\)"),
  note="Section B of the paper restarts its numbering at 1; its questions are numbered 21-30 here, so this is printed as Section B question 1.")

q(22, "Thermodynamics",
  p(r"200 mL of 0.2 M HCl is mixed with 300 mL of 0.1 M NaOH. The molar heat of neutralization of this reaction is \(-57.1\) kJ. The increase in temperature in \(^\circ\)C of the system on mixing is \(x \times 10^{-2}\). The value of x is _________. (Nearest integer)",
    r"[Given Specific heat of water = 4.18 J \(\mathrm{g^{-1}K^{-1}}\) Density of water = 1.00 g \(\mathrm{cm^{-3}}\)]",
    "(Assume no volume change on mixing)"),
  [],
  {"value": 82, "tolerance": 0},
  p(r"\(\mathrm{HCl + NaOH \longrightarrow NaCl + H_2O}\), \(\Delta H_{neut} = -57.1\) kJ",
    "milimole: initially 40 and 30; after reaction 0 and 0, with 30 of NaCl and water formed",
    r"\(\Delta H = [-57.1 \times 30 \times 10^{-3} \times 10^3]\) J \(= 1713\) J",
    r"\(q = m \cdot s \cdot \Delta T\)",
    r"\(1713 = 500 \times 4.18 \times \Delta T\)",
    r"\(\Delta T = 0.8196\) K \(= 81.96 \times 10^{-2}\) K \(\approx 82 \times 10^{-2}\) K"))

q(23, "Chemical Kinetics",
  p("The reaction that occurs in a breath analyser, a device used to determine the alcohol level in a person's blood stream is",
    r"\(\mathrm{2K_2Cr_2O_7 + 8H_2SO_4 + 3C_2H_6O \rightarrow 2Cr_2(SO_4)_3 + 3C_2H_4O_2 + 2K_2SO_4 + 11H_2O}\)",
    r"If the rate of appearance of \(\mathrm{Cr_2(SO_4)_3}\) is 2.67 mol \(\mathrm{min^{-1}}\) at a particular time, the rate of disappearance of \(\mathrm{C_2H_6O}\) at the same time is _________ mol \(\mathrm{min^{-1}}\). (Nearest integer)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\dfrac{1}{3}\dfrac{-d[\mathrm{C_2H_6O}]}{dt} = \dfrac{1}{2}\dfrac{d[\mathrm{Cr_2(SO_4)_3}]}{dt}\)",
    r"\(\dfrac{1}{3}\)(Rate of disappearance of \(\mathrm{C_2H_6O}\)) \(= \dfrac{1}{2}\)(Rate of disappearance of \(\mathrm{Cr_2(SO_4)_3}\))",
    r"Rate of disappearance of \(\mathrm{C_2H_6O} = \left(\dfrac{2.67\ \mathrm{mol/min} \times 3}{2}\right) = 4.005\) mol/min"))

at(10)

q(24, "Coordination Compounds",
  p(r"1 mol of an octahedral metal complex with formula \(\mathrm{MCl_3 \cdot 2L}\) on reaction with excess of \(\mathrm{AgNO_3}\) gives 1 mol of AgCl. The denticity of Ligand L is _________. (Integer answer)"),
  [],
  {"value": 2, "tolerance": 0},
  p("As 1 mole complex give 1 mole mole AgCl precipitate.",
    "So only one Cl ion is in ionisation sphere.",
    r"\(\mathrm{[ML_2Cl_2]Cl \xrightarrow[Excess]{AgNO_3} AgCl \downarrow}\) (1 mole complex gives 1 mole AgCl)",
    "As complex is octahedral so denticity of Ligand (L) is = 2."))

q(25, "Structure of Atom",
  p(r"The kinetic energy of an electron in the second Bohr orbit of a hydrogen atom is equal to \(\dfrac{h^2}{x\,m\,a_0^2}\). The value of 10 x is _________. (\(a_0\) is radius of Bohr's orbit) (Nearest integer)",
    r"[Given : \(\pi = 3.14\)]"),
  [],
  {"value": 3155, "tolerance": 0},
  p(r"\(x = \dfrac{8\pi^2 \times 16}{4} = 32\pi^2\)",
    r"\(= 32\,(3.14)^2\)",
    r"\(= 315.5072\)",
    r"\(10x = 315.5072\)"),
  note="The working ends with 10x = 315.5072, but ten times 315.5072 is 3155.072; the key (3155) is right and the printed last line has lost a digit.")

q(26, "Structure of Atom",
  p(r"The number of f electrons in the ground state electronic configuration of Np (Z = 93) is _________. (Integer answer)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{1s^2\ 2s^2\ 2p^6\ 3s^2\ 3p^6\ 4s^2\ 3d^{10}\ 4p^6\ 5s^2\ 4d^{10}\ 5p^6\ 6s^2\ 4f^{14}\ 5d^{10}\ 6p^6\ 7s^2\ 5f^4\ 6d^1}\)",
    r"\(\mathrm{{}_{93}Np = [{}_{86}Rn]\ 5f^4\ 6d^1\ 7s^2}\)",
    r"Total no. of electron in f subshell = 14 in 4f and 4 in 5f = 18 \(e^-\)"),
  status="NEEDS_REVIEW",
  key="Printed key: 4 (the printed working counts 18)",
  note="Please decide by hand against NTA's final key. Np (Z = 93) is [Rn] 5f4 6d1 7s2; read literally, 'the number of f electrons in the ground state configuration' is 14 (4f) + 4 (5f) = 18, which is where the source's working ends, while its key 4 counts only the 5f electrons. If NTA's key is 4, keep 4 (and consider rewording the question to '5f electrons'); if it is 18, set the value to 18.")

at(11)

q(27, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of moles of CuO, that will be utilized in Dumas method for estimating nitrogen in a sample of 57.5 g of N, N-dimethylaminopentane is _________ \(\times 10^{-2}\). (Nearest integer)"),
  [],
  {"value": 1125, "tolerance": 0},
  p(r"Moles of N in N,N-dimethylaminopentane \(= \dfrac{57.5}{115} = 0.5\) mol",
    r"\(\mathrm{C_7H_{17}N + \dfrac{45}{2}CuO \longrightarrow 7CO_2 + \dfrac{17}{2}H_2O + \dfrac{1}{2}N_2 + \dfrac{45}{2}Cu}\)",
    r"\(\dfrac{\text{no. of moles of CuO reacted}}{45/2} = \dfrac{\text{no. of moles of } \mathrm{C_7H_{17}N} \text{ reacted}}{1}\)",
    r"\(\therefore\) no. of moles of CuO reacted \(= \dfrac{45}{2} \times 0.5 = 11.25 = 1125 \times 10^{-2}\)"))

q(28, "Redox Reactions",
  p(r"When 10 ml of an aqueous solution of \(\mathrm{KMnO_4}\) was titrated in acidic medium, equal volume of 0.1 M of an aqueous solution of ferrous sulphate was required for complete discharge of colour. The strength of \(\mathrm{KMnO_4}\) in grams per litre is _________ \(\times 10^{-2}\). (Nearest integer)",
    "[Atomic mass of K = 39, Mn = 53, O = 16]"),
  [],
  {"value": 312, "tolerance": 4},
  p(r"\(\mathrm{MnO_4^- + Fe^{2+} \longrightarrow Mn^{2+} + Fe^{3+}}\)",
    r"vf = 5 for \(\mathrm{MnO_4^-}\); vf = 1 for \(\mathrm{Fe^{2+}}\)",
    r"Mili equ. of \(\mathrm{MnO_4^-}\) = mili equ. of \(\mathrm{Fe^{2+}}\)",
    r"\(5[M \times 10] = 1[0.1 \times 10]\)",
    r"\(M = \left[\dfrac{0.1}{5}\right] = 0.02\ \dfrac{\text{mole}}{\text{Lit}}\)",
    r"Molar mass of \(\mathrm{KMnO_4}\) = 39 + 53 + 4 \(\times\) 16 = 156 g/mol (with the given Mn = 53)",
    r"Strength of \(\mathrm{KMnO_4} = 0.02 \times 156\ \dfrac{\text{gram}}{\text{Lit}} = 3.12\) g/L \(= 312 \times 10^{-2}\) g/L"),
  key="Verified on review (printed key: 316, which uses Mn = 55)",
  note="The question (English and Hindi) gives Mn = 53, so KMnO4 = 156 g/mol and the strength is 0.02 x 156 = 3.12 g/L = 312 x 10^-2; the printed key 316 uses the true Mn = 55 (158 g/mol). The value is set to 312 with a tolerance of 4 so that both 312 and 316 are accepted, and the solution now uses the given data.")

q(29, "Equilibrium",
  p(r"The number of moles of \(\mathrm{NH_3}\), that must be added to 2L of 0.80 M \(\mathrm{AgNO_3}\) in order to reduce the concentration of \(\mathrm{Ag^+}\) ions to \(5.0 \times 10^{-8}\) M (\(K_{formation}\) for \(\mathrm{[Ag(NH_3)_2]^+} = 1.0 \times 10^8\)) is _________. (Nearest integer)",
    r"[Assume no volume change on adding \(\mathrm{NH_3}\)]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Let no. moles of \(\mathrm{NH_3}\) added = x",
    r"\(\mathrm{Ag^+(aq) + 2NH_3(aq) \rightleftharpoons [Ag(NH_3)_2]^+(aq)}\)",
    r"t = 0: \(\mathrm{Ag^+}\) = 0.8, \(\mathrm{NH_3}\) = \(\dfrac{x}{2}\), complex = –",
    r"t = \(\infty\): \(\mathrm{Ag^+}\) = \(5 \times 10^{-8}\), \(\mathrm{NH_3}\) = \(\left(\dfrac{x}{2} - 1.6\right)\), complex = 0.8",
    r"\(K_{eq} = \dfrac{[\mathrm{[Ag(NH_3)_2]^+}]}{[\mathrm{Ag^+}][\mathrm{NH_3}]^2}\)",
    r"\(\dfrac{x}{2} - 1.6 = 0.4\)",
    r"\(x = 4\)"))

at(12)

q(30, "Solutions",
  p(r"1 kg of 0.75 molal aqueous solution of sucrose can be cooled up to \(-4^\circ\)C before freezing. The amount of ice (in g) that will be separated out is _______. (Integer integer)",
    r"[Given : \(K_f(\mathrm{H_2O}) = 1.86\) K kg \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 518, "tolerance": 0},
  p("Let mass of water initially present = x g",
    r"Mass of sucrose = \((1000 - x)\) g",
    r"Number of moles sucrose \(= \dfrac{1000 - x}{342}\)",
    r"Molality (M) \(= \dfrac{\dfrac{1000 - x}{342}}{x/1000} = 0.75\)",
    r"\(2565.5\,x = 10^6 - 1000x\)",
    r"\(x = 795.86\) g",
    "no. of moles of sucrose = 0.5969",
    r"\(\Delta T_f = i k_f m\)",
    r"\(4 = 1 \times 1.86 \times \dfrac{0.5969}{(795.86 - a)\,\mathrm{g}} \times 1000\)",
    "Ice separated = 518.3 g"))

paper.save()
