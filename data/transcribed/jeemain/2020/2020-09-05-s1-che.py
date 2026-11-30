"""5 Sep 2020 Shift 1, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s1-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(3)

q(1, "Equilibrium",
  p(r"Consider the following reaction :",
    r"\(\mathrm{N_2O_4 \rightleftharpoons 2NO_2\,(g)}\); \(\Delta H^\circ = +58\) kJ",
    "For each of the following cases (a,b), the direction in which the equilibrium shifts is :",
    r"(a) Temperature is decreased.",
    r"(b) Pressure is increased by adding \(\mathrm{N_2}\) at constant T."),
  opts("(a) towards reactant, (b) no change", "(a) towards product, (b) no change",
       "(a) towards product, (b) towards reactant", "(a) towards reactant (b) towards product"),
  ["A"],
  p("(i) As reaction is endothermic so on decrease in temperature equilibrium shift in reactant side.",
    "(ii) On increase in pressure by adding inert gas at same temperature, no shifting will take place"))

q(2, "Amines",
  p("The increasing order of basicity of the following compounds is :",
    img(2, 3, (170, 705, 700, 860), "four nitrogen compounds: (A) pyridine, a six-membered aromatic ring with one N; (B) pyrrole, a five-membered ring with N-H and two C=C; (C) pyrrolidine, a saturated five-membered ring with N-H; (D) imidazole, a five-membered ring with N-H and a second ring N", level=L)),
  opts("(B) < (A) < (C) < (D)", "(A) < (B) < (C) < (D)", "(D) < (A) < (B) < (C)", "(B) < (A) < (D) < (C)"),
  ["D"],
  p(img(2, 3, (170, 945, 290, 1365), "structures of (A) pyridine, (B) pyrrole with N-H, (C) pyrrolidine with N-H and (D) imidazole with N-H, with the nitrogen lone pairs marked", level=L),
    r"(A) Nitrogen atom is \(sp^2\) hybridised and lone pair is localised",
    r"(B) Nitrogen atom is \(sp^2\) hybridised and lone pair is delocalised",
    r"(C) Nitrogen atom is \(sp^3\) hybridised and lone pair is localised",
    r"(D) Nitrogen atom is \(sp^2\) hybridised and lone pair is localised with partial negative charge."))

at(4)

q(3, "Chemistry in Everyday Life",
  p("If a person is suffering from the deficiency of nor-adrenaline, what kind of drug can be suggested ?"),
  opts("Antihistamine", "Analgesic", "Anti-inflammatory", "Antidepressant"),
  ["D"],
  p("If the level of noradrenaline is low for some reason, then the signal-sending activity becomes low, and the person suffers from depression. In such situations, antidepressant drugs are required."))

q(4, "Biomolecules",
  p("Which of the following is not an essential amino acid ?"),
  opts("Tyrosine", "Valine", "Leucine", "Lysine"),
  ["A"],
  p(r"Tyrosine \(\mathrm{HO{-}C_6H_4{-}CH_2{-}CH(NH_2){-}COOH}\) (a benzene ring with OH para to the side chain) is a non-essential amino acid."))

q(5, "General Principles and Processes of Isolation of Elements",
  p("An Ellingham diagram provides information about :"),
  opts("the kinetics of the reduction process.",
       "the conditions of pH and potential under which a species is thermodynamically stable.",
       "the pressure dependence of the standard electrode potentials of reduction reactions involved in the extraction of metals.",
       "the temperature dependence of the standard Gibbs energies of formation of some metal oxides."),
  ["D"],
  p(r"Ellingham diagram is graph of \(\Delta G^\circ\) vs T of any metal / element oxide. Since",
    r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    "for most metal oxide formation",
    "metal (s) + oxygen (g) \\(\\rightarrow\\) metal oxide (s)",
    r"\(\Delta H^\circ = -\)ve",
    r"\(\Delta S^\circ = -\)ve",
    "so graph will be a straight line with \\(-\\)ve y-intercept and +ve slope."))

q(6, "Environmental Chemistry",
  p("The condition that indicates a polluted environment is :"),
  opts(r"0.03% of \(\mathrm{CO_2}\) in the atmosphere", "eutrophication", "pH of rain water to be 5.6", "BOD value of 5 ppm"),
  ["B"],
  p("(2) Clean water would have B.O.D value of less than 5 ppm whereas highly polluted water could have a B.O.D value of 17 ppm or more.",
    "(3) The process in which nutrient enriched water bodies support a dense plant population which kill animal life by depriving it of oxygen results in subsequent loss of biodiversity is known as Eutrophication.",
    "(4) If the concentration of dissolved oxygen of water is below 6 ppm, the growth of fish get inhibited."),
  note="The solution's paragraphs are labelled (2), (3), (4) in a different order from the options: the text printed under (2) is about BOD and the one under (3) defines eutrophication. The key, option 2 (eutrophication), is correct.")

at(5)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following derivatives of alcohols is unstable in an aqueous base?"),
  opts(img(7, 5, (200, 165, 375, 240), "ester RO-C(=O)-Me: an acetyl group (C=O with a methyl) attached to the oxygen of RO", level=L),
       r"\(\mathrm{RO-CMe_3}\)",
       img(7, 5, (200, 260, 390, 345), "benzyl ether: RO attached to a CH2 group on a benzene ring", level=L),
       img(7, 5, (635, 250, 780, 350), "tetrahydropyranyl ether: a six-membered ring containing one O, with RO on the carbon next to the ring oxygen", level=L)),
  ["A"],
  p("Esters are hydrolysed in basic medium (saponification)"))

q(8, "Hydrogen",
  p("The equation that represents the water-gas shift reaction is :"),
  opts(r"\(\mathrm{CO(g) + H_2O(g) \xrightarrow[Catalyst]{673\,K} CO_2(g) + H_2(g)}\)",
       r"\(\mathrm{2C(s) + O_2(g) + 4N_2(g) \xrightarrow{1273\,K} 2CO(g) + 4N_2(g)}\)",
       r"\(\mathrm{C(s) + H_2O(g) \xrightarrow{1270\,K} CO(g) + H_2(g)}\)",
       r"\(\mathrm{CH_4(g) + H_2O(g) \xrightarrow[Ni]{1270\,K} CO(g) + 3H_2(g)}\)"),
  ["A"],
  p(r"\(\mathrm{CO(g) + H_2O(g) \xrightarrow[Catalyst]{673\,K} CO_2(g) + H_2(g)}\)",
    "Reaction is called water gas shift reaction"))

q(9, "Chemical Kinetics",
  p("A flask contains a mixture of compounds A and B. Both compounds decompose by first-order kinetics. The half-lives for A and B are 300 s and 180 s, respectively. If the concentrations of A and B are equal initially, the time required for the concentration of A to be four times that of B (in s) is : (use ln 2 = 0.693)"),
  opts("120", "300", "180", "900"),
  ["D"],
  p(r"\(C_t = C_0 e^{-kt}\); \(\left(k = \dfrac{\ln 2}{T_{1/2}}\right)\)",
    r"\(k_A = \dfrac{\ln 2}{180}\), \(k_B = \dfrac{\ln 2}{300}\)",
    r"\((C_t)_A = (C_0)_A\, e^{-k_A t}\)",
    r"\((C_t)_B = (C_0)_B\, e^{-k_B t}\)",
    r"\(\dfrac{(C_t)_B}{(C_t)_A} = \dfrac{(C_0)_B}{(C_0)_A} \times e^{(k_A - k_B)t}\)",
    r"\(4 = e^{(k_A - k_B)t}\)",
    r"\(2\ln 2 = \left[\dfrac{\ln 2}{180} - \dfrac{\ln 2}{300}\right] t\)",
    r"\(2 = \left(\dfrac{120}{180 \times 300}\right) t\)",
    r"\(t = \dfrac{2 \times 180 \times 300}{120} = 900\) sec"),
  note="The solution's labels for the rate constants are swapped (it writes k_A = ln2/180 and k_B = ln2/300, but the half-lives are A 300 s and B 180 s); the working is also set up for the ratio of B to A, so the swap cancels and the answer, 900 s, is right.")

at(6)

q(10, "Coordination Compounds",
  p(r"The value of the crystal field stabilization energies for a high spin \(d^6\) metal ion in octahedral and tetrahedral fields, respectively, are:"),
  opts(r"\(-2.4\Delta_0\) and \(-0.6\Delta_t\)", r"\(-1.6\Delta_0\) and \(-0.4\Delta_t\)",
       r"\(-0.4\Delta_0\) and \(-0.27\Delta_t\)", r"\(-0.4\Delta_0\) and \(-0.6\Delta_t\)"),
  ["D"],
  p(r"For \(d^6\) configuration, high spin",
    r"(i) In case of octahedral complex: \(t_{2g}^{2,1,1},\ e_g^{1,1}\)",
    r"CFSE \(= [-0.4 n_{t_{2g}} + 0.6 n_{e_g}]\Delta_0 + n(P)\)",
    r"\(= [-0.4 \times 4 + 0.6 \times 2]\Delta_0 + 0\)",
    r"\(= -0.4\Delta_0\)",
    r"(ii) In case of tetrahedral complex: \(e^{2,1},\ t_2^{1,1,1}\)",
    r"CFSE \(= [-0.6 n_e + 0.4 n_{t_2}]\Delta_t\)",
    r"\(= [-0.6 \times 3 + 0.4 \times 3]\Delta_t\)",
    r"\(= -0.6\Delta_t\)"),
  note="The solution labels both of its parts (i); the second is the tetrahedral case.")

q(11, "Hydrocarbons",
  p("In the following reaction sequence the major product A and B are :",
    img(11, 6, (175, 655, 610, 775), "reaction scheme: o-xylene (a benzene ring with two adjacent methyl groups) plus succinic anhydride with anhydrous AlCl3 gives A; then 1. Zn-Hg/HCl, 2. H3PO4 gives B", level=L)),
  opts(img(11, 6, (205, 780, 580, 908), "option 1: A is a 4-aryl-4-oxobutanoic acid (the dimethylphenyl ring with C=O then CH2CH2CO2H); B is the fused tetralone, a benzene ring with two methyl groups fused to a saturated six-membered ring bearing a C=O", level=L),
       img(11, 6, (205, 915, 595, 1055), "option 2: A is a 4-aryl-4-oxobutanoic acid with a methyl on the ring next to the acyl chain; B is a fused bicyclic ring with extra C=C double bonds in the second ring and a C=O", level=L),
       img(11, 6, (205, 1070, 580, 1197), "option 3: A is the 4-aryl-4-oxobutanoic acid with a single methyl on the ring next to the acyl chain; B is the fused tetralone with a methyl", level=L),
       img(11, 6, (205, 1210, 580, 1335), "option 4: A is the 4-aryl-4-oxobutanoic acid; B is the fused saturated tetralin ring without a C=O", level=L)),
  ["A"],
  p(img(11, 7, (170, 122, 1040, 300), "o-xylene plus succinic anhydride with anhydrous AlCl3 gives 4-(3,4-dimethylphenyl)-4-oxobutanoic acid; Zn-Hg/HCl reduces the C=O to CH2; H3PO4 closes the ring to give a dimethyl tetralone", level=L)))

at(7)

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The increasing order of the acidity of the \(\alpha\)-hydrogen of the following compounds is:",
    img(12, 7, (240, 360, 685, 450), "four carbonyl compounds: (A) acetone, CH3-CO-CH3; (B) PhCO-CH2-COPh, 1,3-diphenylpropane-1,3-dione; (C) methyl acetate, CH3-CO-OMe; (D) N,N-dimethylacetamide, CH3-CO-NMe2", level=L)),
  opts("(C) < (A) < (B) < (D)", "(B) < (C) < (A) < (D)", "(A) < (C) < (D) < (B)", "(D) < (C) < (A) < (B)"),
  ["D"],
  p(r"Acidity \(\alpha\) stability of conjugate base",
    img(12, 7, (170, 570, 800, 690), "conjugate bases in decreasing stability: the carbanion of PhCOCH2COPh, then CH2(-)-CO-CH3, then CH2(-)-CO-OCH3, then CH2(-)-CO-N(CH3)2", level=L),
    "(Stability of conjugate bases)"))

q(13, "Surface Chemistry",
  p(r"Identify the correct molecular picture showing what happens at the critical micellar concentration (CMC) of an aqueous solution of a surfactant (polar head; wavy line non-polar tail; filled circle water)",
    img(13, 7, (395, 775, 795, 885), "four beakers (A) to (D) of aqueous surfactant solution: (A) surfactant molecules only at the surface, with water molecules below; (B), (C) and (D) also have surfactant molecules grouped into clusters in the water, differing in the surface layer and in how the clusters are arranged", level=L)),
  opts("(A)", "(B)", "(D)", "(C)"),
  ["C"],
  p(r"In micelle formation, above “CMC” hydrocarbon chains are pointing towards the centre of sphere with \(\mathrm{COO^-}\) part remaining outward on the surface."))

q(14, "Classification of Elements and Periodicity in Properties",
  p("In the sixth period, the orbitals that are filled are:"),
  opts("6s, 5f, 6d, 6p", "6s, 5d, 5f, 6p", "6s, 6p, 6d, 6f", "6s, 4f, 5d, 6p"),
  ["D"],
  p(r"In 6th period 6s, 4f, 5d and 6p orbitals are gradually filled."))

q(15, "The Solid State",
  p(r"A diatomic molecule \(\mathrm{X_2}\) has a body-centred cubic (bcc) structure with a cell edge of 300 pm. The density of the molecule is 6.47 g cm\(^{-3}\). The number of molecules present in 200 g of \(\mathrm{X_2}\) is:"),
  opts(r"\(4N_A\)", r"\(2N_A\)", r"\(40N_A\)", r"\(8N_A\)"),
  ["A"],
  p(r"For BCC \(Z = 2\)",
    r"\(d = \dfrac{Z \times M}{N_A \times \text{Volume}}\)",
    r"\(6.17 = \dfrac{2 \times M}{6.02 \times 10^{23} \times [3 \times 10^{-8}]^3}\)",
    r"\(6.17 = \dfrac{2 \times M}{6.02 \times 2.7}\)",
    r"\(M = 50\)",
    r"No. of mole \(= \dfrac{200}{50} = 4\)",
    r"No. of molecule \(= 4N_A\)"),
  note="The question gives the density as 6.47 g cm^-3 but the solution uses 6.17; the molar mass comes out about 50 with 6.17 and the key, 4 N_A, follows from that.")

at(8)

q(16, "The p-Block Elements",
  p(r"The structure of \(\mathrm{PCl_5}\) in the solid state is :"),
  opts(r"tetrahedral \(\mathrm{[PCl_4]^+}\) and octahedral \(\mathrm{[PCl_6]^-}\)", "trigonal bipyramidal",
       r"square planar \(\mathrm{[PCl_4]^+}\) and octahedral \(\mathrm{[PCl_6]^-}\)", "square pyramidal"),
  ["A"],
  p(r"\(\mathrm{2PCl_5(s) \longrightarrow [PCl_4]^+ + [PCl_6]^-}\)",
    r"\(\mathrm{[PCl_4]^+}\) is tetrahedral and \(\mathrm{[PCl_6]^-}\) is octahedral."))

q(17, "Chemical Bonding and Molecular Structure",
  p(r"The potential energy curve for the \(\mathrm{H_2}\) molecule as a function of internuclear distance is:"),
  opts(img(17, 8, (200, 590, 415, 715), "option 1: graph of energy against internuclear distance, a curve falling steadily from high energy at small distance towards a low flat value", level=L),
       img(17, 8, (635, 590, 835, 715), "option 2: graph of energy against internuclear distance, a curve falling to a minimum at an intermediate distance and then rising to a flat value", level=L),
       img(17, 8, (200, 718, 430, 862), "option 3: graph of energy against internuclear distance, a curve rising steadily and levelling off", level=L),
       img(17, 8, (635, 727, 862, 862), "option 4: graph of energy against internuclear distance, a curve rising to a maximum and then falling", level=L)),
  ["B"],
  p(r"The potential energy curve for the formation of \(\mathrm{H_2}\) molecule as a function of internuclear distance of the H atoms. The minima in the curve corresponds to the most stable state of \(\mathrm{H_2}\).",
    img(17, 8, (215, 1015, 630, 1275), "potential energy curve of H2: energy in kJ/mol against internuclear distance, with the curve falling to a minimum of 435.8 kJ/mol below zero at the bond length of 74 pm, marked as the bond energy, and rising to zero at large separation; pairs of H atoms are drawn above at three separations", level=L)))

at(9)

q(18, "The d- and f-Block Elements",
  p(r"The correct electronic configuration and spin-only magnetic moment (BM) of \(\mathrm{Gd^{3+}}\) (Z=64), respectively, are:"),
  opts(r"[Xe] \(5f^7\) and 7.9", r"[Xe] \(5f^7\) and 8.9", r"[Xe] \(4f^7\) and 7.9", r"[Xe] \(4f^7\) and 8.9"),
  ["C"],
  p("Electronic configuration of",
    r"\(_{64}\mathrm{Gd} = [\mathrm{Xe}]\,4f^7\,5d^1\,6s^2\)",
    r"\(_{64}\mathrm{Gd^{3+}} = [\mathrm{Xe}]\,4f^7\)",
    "No. of unpaired electron = 7",
    r"\(\mu = \sqrt{n(n+2)}\) BM",
    r"\(= \sqrt{63}\)",
    "= 7.93 BM"))

q(19, "Structure of Atom",
  p(r"The difference between the radii of 3rd and 4th orbits of \(\mathrm{Li^{2+}}\) is \(\Delta R_1\). The difference between the radii of 3rd and 4th orbits of \(\mathrm{He^+}\) is \(\Delta R_2\). Ratio \(\Delta R_1 : \Delta R_2\) is :"),
  opts("2 : 3", "3 : 8", "3 : 2", "8 : 3"),
  ["A"],
  p(r"\(r = 0.529\,\dfrac{n^2}{Z}\) Å",
    r"For \(\mathrm{Li^{2+}}\)",
    r"\((r_{\mathrm{Li^{2+}}})_{n=4} - (r_{\mathrm{Li^{2+}}})_{n=3} = \dfrac{0.529}{3}[16 - 9] = \Delta R_1\)",
    r"For \(\mathrm{He^+}\)",
    r"\((r_{\mathrm{He^+}})_{n=4} - (r_{\mathrm{He^+}})_{n=3} = \dfrac{0.529}{2}[16 - 9] = \Delta R_2\)",
    r"\(\therefore\ \dfrac{\Delta R_1}{\Delta R_2} = \dfrac{2}{3}\)"))

q(20, "Amines",
  p(r"The most appropriate reagent for conversion of \(\mathrm{C_2H_5CN}\) into \(\mathrm{CH_3CH_2CH_2NH_2}\) is :"),
  opts(r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{LiAlH_4}\)", r"\(\mathrm{CaH_2}\)", r"\(\mathrm{Na(CN)BH_3}\)"),
  ["B"],
  p(r"\(\mathrm{CH_3CH_2{-}C{\equiv}N \xrightarrow{LiAlH_4} CH_3CH_2{-}CH_2{-}NH_2}\)",
    r"\(\mathrm{NaBH_4}\) does not reduce R–CN."))

at(10)

q(21, "Electrochemistry",
  p(r"An oxidation-reduction reaction in which 3 electrons are transferred has a \(\Delta G^\circ\) of 17.37 kJ mol\(^{-1}\) at 25°C. The value of \(E^0_{cell}\) (in V) is ………× \(10^{-2}\). (1F = 96,500 C mol\(^{-1}\))"),
  [],
  {"value": -6, "tolerance": 0},
  p(r"\(\Delta G^\circ = -nF E^\circ_{cell}\)",
    r"\(17.37 \times 10^3 = -3 \times 96500 \times E^0_{cell}\)",
    r"\(E_{cell} = -0.06\) V"))

q(22, "Biomolecules",
  p("The number of chiral carbon(s) present in peptide, Ile-Arg-Pro, is……."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(22, 10, (170, 700, 490, 925), "structure of the tripeptide Ile-Arg-Pro: NH2-CH(CH(CH3)CH2CH3)-CO-NH-CH((CH2)3-NH-C(=NH)NH2)-CO-N(proline ring) with COOH on the proline alpha carbon; the four chiral carbons are marked with asterisks: the alpha carbon of Ile, the CH of its side chain, the alpha carbon of Arg and the alpha carbon of Pro", level=L)))

q(23, "Some Basic Concepts of Chemistry",
  p(r"The minimum number of moles of \(\mathrm{O_2}\) required for complete combustion of 1 mole of propane and 2 moles of butane is…………."),
  [],
  {"value": 18, "tolerance": 0},
  p("(1) Combustion of propane.",
    r"\(\mathrm{C_3H_8 + 5O_2(g) \longrightarrow 3CO_2(g) + 4H_2O}\) (1 mole of propane needs 5 mole of \(\mathrm{O_2}\))",
    "(2) Combustion of butane",
    r"\(\mathrm{C_4H_{10} + \dfrac{13}{2}O_2 \longrightarrow 4CO_2(g) + 5H_2O}\) (1 mole of butane needs \(\frac{13}{2}\) mole of \(\mathrm{O_2}\))",
    r"so total mole of \(\mathrm{O_2}\) required \(= 5 + 13 = 18\)"))

at(11)

q(24, "Coordination Compounds",
  p(r"The total number of coordination sites in ethylenediaminetetraacetate (\(\mathrm{EDTA^{4-}}\)) is……."),
  [],
  {"value": 6, "tolerance": 0},
  p(img(24, 11, (175, 205, 590, 300), "structure of EDTA4-: two nitrogen atoms, each with a lone pair, joined by a CH2-CH2 bridge, and each nitrogen carrying two CH2-COO- arms", level=L)))

q(25, "Equilibrium",
  p(r"A soft drink was bottled with a partial pressure of \(\mathrm{CO_2}\) of 3 bar over the liquid at room temperature. The partial pressure of \(\mathrm{CO_2}\) over the solution approaches a value of 30 bar when 44 g of \(\mathrm{CO_2}\) is dissolved in 1 kg of water at room temperature. The approximate pH of the soft drink is……. \(\times\ 10^{-1}\).",
    r"(First dissociation constant of \(\mathrm{H_2CO_3}\) = \(4.0 \times 10^{-7}\); log2 = 0.3; density of the soft drink = 1 g mL\(^{-1}\))"),
  [],
  {"value": 37, "tolerance": 0},
  p(r"Amount of \(\mathrm{CO_2}\) in one litre of solution = 4.4 gram = 0.1 mole",
    r"\(pH = \dfrac{1}{2}\{pK_a - \log C\}\) for a weak acid solution",
    r"\(pH = \dfrac{1}{2}\{6.4 + 1\} = 3.7\)"))

paper.save()
