"""1 Sep 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF.

The paper prints Section A as 1-20 and Section B as 1-10; Section B is numbered 21-30 here so no two questions share a number.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-09-01-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "The p-Block Elements",
  p(r"The oxide <strong>without</strong> nitrogen-nitrogen bond is :"),
  opts(r"\(\mathrm{N_2O}\)", r"\(\mathrm{N_2O_3}\)", r"\(\mathrm{N_2O_5}\)", r"\(\mathrm{N_2O_4}\)"),
  ["C"],
  p(img(1, 2, (173, 335, 832, 737), "table of formula and resonance structure: N2O4 and N2O3 have an N-N bond; N2O is N=N=O and N#N-O; N2O5 has two NO2 groups joined through a bridging oxygen, O2N-O-NO2, with no N-N bond", level=215)))

q(2, "Chemical Kinetics",
  p(r"Which one of the following given graphs represents the variation of the constant (k) with temperature (T) for an endothermic reaction ?"),
  opts(img(2, 2, (200, 862, 290, 962), "graph of k against T: a curve rising steeply and getting steeper with T", level=215),
       img(2, 2, (415, 862, 520, 962), "graph of k against T: a curve falling from a high value and flattening as T increases", level=215),
       img(2, 2, (630, 862, 740, 962), "graph of k against T: a curve rising and flattening towards a plateau as T increases", level=215),
       img(2, 2, (845, 862, 955, 962), "graph of k against T: a straight line rising from the origin", level=215)),
  ["A"],
  p(r"\(\Delta G = \Delta H - T\Delta S\)",
    r"\(-RT\ln K_{eq} = \Delta H - T\Delta S\)",
    r"\(\ln K_{eq} = \left[\frac{-\Delta H}{R}\right]\frac{1}{T} + \left[\frac{\Delta S}{R}\right]\frac{1}{T}\)",
    r"Slope \(= \frac{-\Delta H}{R}\)"))

q(3, "General Principles and Processes of Isolation of Elements",
  p("Calamine and Malachite, respectively, are the ores of :"),
  opts("Nickel and aluminium", "Aluminium and Zinc", "Copper and Iron", "Zinc and Copper"),
  ["D"],
  p(r"Malachite \(\Rightarrow \mathrm{CuCO_3 \cdot Cu(OH)_2}\)", r"Calamine \(\Rightarrow \mathrm{ZnCO_3}\)"))

at(3)

q(4, "Surface Chemistry",
  p("Match List-I with List-II.",
    "<strong>List-I (Colloid Preparation Method)</strong>", "(a) Hydrolysis", "(b) Reduction", "(c) Oxidation", "(d) Double Decomposition",
    "<strong>List-II (Chemical Reaction)</strong>",
    r"(i) \(\mathrm{2AuCl_3 + 3HCHO + 3H_2O \rightarrow 2Au(sol) + 3HCOOH + 6HCl}\)",
    r"(ii) \(\mathrm{As_2O_3 + 3H_2S \rightarrow As_2S_3(sol) + 3H_2O}\)",
    r"(iii) \(\mathrm{SO_2 + 2H_2S \rightarrow 3S(sol) + 2H_2O}\)",
    r"(iv) \(\mathrm{FeCl_3 + 3H_2O \rightarrow Fe(OH)_3(sol) + 3HCl}\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(iv), (b)-(i), (c)-(iii), (d)-(ii)",
       "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)", "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)"),
  ["B"],
  None)

q(5, "Amines",
  p("Identify A in the following reaction.",
    img(5, 3, (240, 695, 445, 800), "aniline (benzene ring with NH2) treated with K2Cr2O7 to give A", level=215)),
  opts(img(5, 3, (200, 822, 370, 910), "a benzene ring with NH2 at the top right and KO at the bottom left, on opposite carbons (4-aminophenoxide, potassium salt)", level=215),
       img(5, 3, (418, 795, 480, 940), "p-benzoquinone: a six-membered ring with two C=O groups at opposite positions and two C=C double bonds", level=215),
       img(5, 3, (630, 820, 760, 892), "a cyclohexane ring with NO2 and H on the same carbon", level=215),
       img(5, 3, (850, 820, 975, 895), "nitrobenzene: a benzene ring with an NO2 group", level=215)),
  ["B"],
  p(img(5, 3, (170, 968, 425, 1110), "aniline treated with K2Cr2O7 (oxidation) gives p-benzoquinone", level=215)))

q(6, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one of the following compounds is aromatic in nature ?"),
  opts(img(6, 3, (200, 1200, 265, 1275), "cyclopentadienyl anion: a five-membered ring with two C=C double bonds and a negative charge on the top carbon", level=215),
       img(6, 3, (415, 1190, 535, 1297), "acenaphthene: a naphthalene ring system with a CH2-CH2 bridge joining the two peri positions", level=215),
       img(6, 3, (633, 1228, 698, 1278), "cyclobutadiene: a four-membered ring with two C=C double bonds", level=215),
       img(6, 3, (850, 1180, 925, 1278), "methylcyclopentadienyl cation: a five-membered ring with two C=C double bonds and a positively charged carbon bearing CH3", level=215)),
  ["A"],
  p(img(6, 3, (170, 1310, 240, 1385), "cyclopentadienyl anion", level=215),
    r"is aromatic due to cyclic conjugation of \(6\pi\)-electrons."))

at(4)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the following sequence of reactions,",
    r"\(\mathrm{C_3H_6 \xrightarrow{H^+/H_2O} A \xrightarrow[\text{dil. KOH}]{KIO} B + C}\)",
    "The compounds B and C respectively are:"),
  opts(r"\(\mathrm{CI_3COOK}\), \(\mathrm{CH_3I}\)", r"\(\mathrm{CHI_3}\), \(\mathrm{CH_3COOK}\)",
       r"\(\mathrm{CI_3COOK}\), HCOOH", r"\(\mathrm{CH_3I}\), HCOOK"),
  ["B"],
  p(r"\(\mathrm{CH_3-CH=CH_2 \xrightarrow{H^+/H_2O} CH_3-CH(OH)-CH_3 \xrightarrow[\text{dil. KOH}]{KIO} CHI_3 + CH_3COOK}\)"))

q(8, "The d- and f-Block Elements",
  p(r"In the given chemical reaction, colors of the \(\mathrm{Fe^{2+}}\) and \(\mathrm{Fe^{3+}}\) ions, are respectively :",
    r"\(\mathrm{5Fe^{2+} + MnO_4^- + 8H^+ \rightarrow Mn^{2+} + 4H_2O + 5Fe^{3+}}\)"),
  opts("Green, Yellow", "Yellow, Green", "Yellow, Orange", "Green, Orange"),
  ["A"],
  p(r"Configuration \(3d^6\): example \(\mathrm{Fe^{2+}}\), colour Green.",
    r"Configuration \(3d^5\): example \(\mathrm{Fe^{3+}}\), colour Yellow.",
    "Ref : NCERT, d-Block Page - 222"))

q(9, "Coordination Compounds",
  p(r"The Crystal Stabilization Energy (CFSE) and magnetic moment (spin-only) of an octahedral aqua complex of a metal ion (\(\mathrm{M^{Z+}}\)) are \(-0.8\ \Delta_0\) and 3.87 BM, respectively. Identify (\(\mathrm{M^{Z+}}\)):"),
  opts(r"\(\mathrm{Cr^{3+}}\)", r"\(\mathrm{Co^{2+}}\)", r"\(\mathrm{V^{3+}}\)", r"\(\mathrm{Mn^{4+}}\)"),
  ["B"],
  p(r"CFSE for octahedral complex \(= [-0.4n_{t_{2g}} + 0.6n_{e_g}]\Delta_0 + n(P)\)",
    r"As \(\mu = 3.87\) BM so number of unpaired electrons \(= 3\).",
    img(9, 4, (173, 1015, 605, 1197), "table of metal ion, configuration and CFSE: Co2+ = 3d7, t2g 2,2,1 and eg 1,1, CFSE = -0.8 delta0; Mn4+ = 3d3, t2g 1,1,1 and eg 0,0, CFSE = -1.2 delta0; V2+ = 3d3, t2g 1,1,1 and eg 0,0, CFSE = -1.2 delta0; Cr3+ = 3d3, t2g 1,1,1 and eg 0,0, CFSE = -1.2 delta0", level=215)),
  note="In the solution's table the source writes the vanadium ion as V2+ (3d3); the option is V3+ (3d2). This does not change the answer, Co2+.")

q(10, "Hydrogen",
  p("Hydrogen peroxide reacts with iodine in basic medium to give :"),
  opts(r"\(\mathrm{I^-}\)", r"\(\mathrm{IO_4^-}\)", r"\(\mathrm{IO_3^-}\)", r"\(\mathrm{IO^-}\)"),
  ["A"],
  p(r"\(\mathrm{H_2O_2 + I_2 + OH^- \longrightarrow O_2 + 2I^- + 2H_2O}\)"))

at(5)

q(11, "Practical Chemistry",
  p("The potassium ferrocyanide solution gives a Prussian blue colour, when added to :"),
  opts(r"\(\mathrm{CoCl_3}\)", r"\(\mathrm{FeCl_2}\)", r"\(\mathrm{FeCl_3}\)", r"\(\mathrm{CoCl_2}\)"),
  ["C"],
  p(r"\(\mathrm{6NaCN + FeSO_4 \longrightarrow Na_4[Fe(CN)_6]}\)",
    r"\(\mathrm{Na_4[Fe(CN)_6] + 4Fe^{3+} \xrightarrow{xH_2O} Fe_4[Fe(CN)_6]_3 \cdot xH_2O}\)",
    "Ferric ferrocyanide (Prussian blue complex)"))

q(12, "The d- and f-Block Elements",
  p(r"Identify the element for which electronic configuration in +3 oxidation state is \(\mathrm{[Ar]3d^5}\)."),
  opts("Ru", "Co", "Mn", "Fe"),
  ["D"],
  p(r"\(\mathrm{_{26}Fe^{3+} = 3d^5\,4s^0}\)", r"\(\mathrm{_{27}Co^{3+} = 3d^6\,4s^0}\)", r"\(\mathrm{_{24}Cr^{3+} = 3d^3\,4s^0}\)",
    r"\(\mathrm{_{25}Mn^{3+} = 3d^4\,4s^0}\)", r"\(\mathrm{M^{+3} = [_{18}Ar]\,3d^5\,4s^0}\)", r"\(\mathrm{M = [_{18}Ar]\,3d^6\,4s^2}\)",
    "so Z for M = 26 and M is Fe."))

q(13, "The s-Block Elements",
  p("Number of paramagnetic oxides among the following given oxides is ............. .",
    r"\(\mathrm{Li_2O}\), \(\mathrm{CaO}\), \(\mathrm{Na_2O_2}\), \(\mathrm{KO_2}\), \(\mathrm{MgO}\) and \(\mathrm{K_2O}\)"),
  opts("1", "3", "2", "0"),
  ["A"],
  p("<strong>Compound, Nature</strong>",
    r"\(\mathrm{K_2O}\): diamagnetic", r"\(\mathrm{Li_2O}\): diamagnetic", "MnO: paramagnetic", "ZnO: diamagnetic", r"\(\mathrm{Na_2O}\): diamagnetic"))

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the following sequence of reactions a compound A, (molecular formula \(\mathrm{C_6H_{12}O_2}\)) with a straight chain structure gives a \(\mathrm{C_4}\) carboxylic acid. A is :",
    r"\(\mathrm{A \xrightarrow[H_3O^+]{LiAlH_4} B \xrightarrow{Oxidation} C_4\text{-carboxylic acid}}\)"),
  opts(r"\(\mathrm{CH_3-CH_2-CH_2-COO-CH_2-CH_3}\)",
       r"\(\mathrm{CH_3-CH_2-CH(OH)-CH_2-O-CH=CH_2}\)",
       r"\(\mathrm{CH_3-CH_2-COO-CH_2-CH_2-CH_3}\)",
       r"\(\mathrm{CH_3-CH_2-CH_2-O-CH=CH-CH_2-OH}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3-CH_2-CH_2-COO-CH_2-CH_3 \xrightarrow[H_3O^+]{LiAlH_4} CH_3-CH_2-CH_2-CH_2-OH + CH_3-CH_2-OH}\)",
    r"\(\mathrm{\xrightarrow{Oxidation} CH_3-CH_2-CH_2-COOH + CH_3-COOH}\)"))

at(6)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are <strong>two</strong> statements:",
    "<strong>Statement I :</strong> The nucleophilic addition of sodium hydrogen sulphite to an aldehyde or a ketone involves proton transfer to form a stable ion.",
    "<strong>Statement II:</strong> The nucleophilic addition of hydrogen cyanide to an aldehyde or a ketone yields amine as final product.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is true but Statement II is false.", "Both Statement I and Statement II are true.",
       "Statement I is false but Statement II is true.", "Both Statement I and Statement II are false."),
  ["A"],
  p(img(15, 6, (165, 563, 760, 632), "a ketone C=O treated with NaHSO3 gives C(ONa)(SO3H), and proton transfer gives C(OH)(SO3- Na+)", level=215)))

q(16, "Hydrocarbons",
  p("The stereoisomers that are formed by electrophilic addition of bromine to trans-but-2-ene is/are:"),
  opts("1 racemic and 2 enantiomers", "2 enantiomers", "2 identical mesomers", "2 enantiomers and 2 mesomers"),
  ["C"],
  p(img(16, 6, (170, 840, 610, 985), "trans-but-2-ene with Br2, anti addition, gives meso-2,3-dibromobutane drawn as a Fischer projection with CH3 at top and bottom and H and Br on opposite sides at each middle carbon, H-C-Br at both carbons", level=215)))

q(17, "Environmental Chemistry",
  p("Water sample is called cleanest on the basis of which one of the BOD values given below:"),
  opts("11 ppm", "21 ppm", "15 ppm", "3 ppm"),
  ["D"],
  p("Clean water would have BOD value of less than 5 ppm whereas highly polluted water could have a BOD value of 17 ppm or more."))

q(18, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Experimentally reducing a functional group <strong>cannot</strong> be done by which one of the following reagent?"),
  opts(r"Pd-C/\(\mathrm{H_2}\)", r"Pt-C/\(\mathrm{H_2}\)", r"Zn/\(\mathrm{H_2O}\)", r"Na/\(\mathrm{H_2}\)"),
  ["D"],
  None)

at(7)

q(19, "Polymers",
  p("Monomer units of Dacron polymer are:"),
  opts("glycerol and terephthalic acid", "ethylene glycol and terephthalic acid", "glycerol and phthalic acid", "ethylene glycol and phthalic acid"),
  ["B"],
  p(img(19, 7, (180, 322, 822, 412), "n HOH2C-CH2OH (ethylene glycol, ethane-1,2-diol) plus n HOOC-C6H4-COOH (terephthalic acid, benzene-1,4-dicarboxylic acid) gives the polymer [-OCH2-CH2-O-C(=O)-C6H4-C(=O)-]n, terylene or dacron", level=240)))

q(20, "Amines",
  p("Which one of the following gives the most stable Diazonium salt?"),
  opts(img(20, 7, (200, 492, 370, 578), "p-toluidine: a benzene ring with NH2 at the top right and CH3 at the bottom left, on opposite carbons", level=215),
       img(20, 7, (634, 487, 750, 588), "isopropylamine: CH3-CH(NH2)-CH3 drawn with CH3 above, H below and NH2 to the right of the central carbon", level=215),
       r"\(\mathrm{CH_3-CH_2-CH_2-NH_2}\)",
       img(20, 7, (630, 585, 780, 660), "N-methylaniline: a benzene ring with an NHCH3 group", level=215)),
  ["A"],
  p(img(20, 7, (170, 690, 640, 790), "p-toluidine treated with NaNO2/HCl gives the p-methylbenzenediazonium chloride, a benzene ring with CH3 and N2+ Cl- on opposite carbons", level=215)))

q(21, "Coordination Compounds",
  p(r"The sum of oxidation states of two silver ions in \(\mathrm{[Ag(NH_3)_2][Ag(CN)_2]}\) complex is ............... ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{[\overset{+1}{Ag}(NH_3)_2]^+}\) ; \(\mathrm{[\overset{+1}{Ag}(CN)_2]^-}\)"))

q(22, "Equilibrium",
  p(r"The molar solubility of \(\mathrm{Zn(OH)_2}\) in 0.1 M NaOH solution is \(x \times 10^{-18}\) M. The value of x is .............. . (Nearest integer)",
    r"(Given: The solubility product of \(\mathrm{Zn(OH)_2}\) is \(2 \times 10^{-20}\))"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{Zn(OH)_2(s) \rightleftharpoons Zn^{2+}(aq) + 2OH^-(aq)}\)",
    r"Concentrations: \(S\) and \((0.1 + 2S) \approx 0.1\)",
    r"\(K_{sp} = S(0.1)^2\)",
    r"\(2 \times 10^{-20} = S \times 10^{-2} \Rightarrow S = 2 \times 10^{-18} = x \times 10^{-18}\)",
    r"\(x = 2\)"))

at(8)

q(23, "Biomolecules",
  p("A peptide synthesized by the reactions of one molecule each of Glycine, Leucine, Aspartic acid and Histidine will have ________ peptide linkages."),
  [],
  {"value": 3, "tolerance": 0},
  p("Two amino acids join together and form peptide bond.", "Glycine - Leucine - Aspartic acid - Histidine"))

q(24, "Electrochemistry",
  p(r"If the conductivity of mercury at \(0^\circ\)C is \(1.07 \times 10^6\ \mathrm{S\,m^{-1}}\) and the resistance of a cell containing mercury is 0.243 \(\Omega\), then the cell constant of the cell is \(x \times 10^4\ \mathrm{m^{-1}}\). The value of x is ................... . (Nearest integer)"),
  [],
  {"value": 26, "tolerance": 0},
  p(r"\(\kappa = 1.07 \times 10^6\ \mathrm{S\,m^{-1}}\), \(R = 0.243\ \Omega\)",
    r"\(G = \frac{1}{R} = \frac{1}{0.243}\ \Omega^{-1}\)",
    r"\(\kappa = G \times G^*\)",
    r"\(G^* = \frac{\kappa}{G} = \frac{1.07 \times 10^6}{\frac{1}{0.243}} = 26 \times 10^4\ \mathrm{m^{-1}}\)"))

q(25, "States of Matter",
  p("An empty LPG cylinder weighs 14.8 kg. When full, it weighs 29.0 kg and shows a pressure of 3.47 atm. In the course of use at ambient temperature, the mass of the cylinder is reduced to 23.0 kg. The final pressure inside the cylinder is __________ atm. (Nearest integer) (Assume LPG to be an ideal gas)"),
  [],
  {"value": 2, "tolerance": 0},
  p("Initial mass of gas = 29 - 14.8 = 14.2 Kg", "mass of gas used = 29 - 23 = 6 Kg", "gas left = 14.2 - 6 = 8.2 Kg",
    r"(1) \(3.47 \times V = \left(\frac{14.2 \times 10^3}{M}\right) \times R \times T\)",
    r"(2) \(p \times V = \left(\frac{8.2 \times 10^3}{M}\right) \times R \times T\)",
    "Divide :",
    r"(1)/(2) \(\Rightarrow \frac{3.47}{P} = \frac{14.2}{8.2}\)",
    r"\(P = 2.003\)"))

at(9)

q(26, "Some Basic Concepts of Chemistry",
  p(r"If 80 g of copper sulphate \(\mathrm{CuSO_4 \cdot 5H_2O}\) is dissolved in deionised water to make 5 L of solution. The concentration of the copper sulphate solution is \(x \times 10^{-3}\ \mathrm{mol\,L^{-1}}\). The value of x is ................... .",
    "[Atomic masses : Cu : 63.54 u, S: 32 u, O : 16 u, H : 1 u]"),
  [],
  {"value": 64, "tolerance": 0},
  p(r"Mole of \(\mathrm{CuSO_4 \cdot 5H_2O} = \frac{80}{249.5} = 0.32\)",
    r"Concentration of the copper sulphate solution \(= \frac{\text{mole}}{\text{volume (L)}} = \frac{0.32}{5} = 0.064\ \mathrm{mol/L} = 64 \times 10^{-3}\)"))

q(27, "Thermodynamics",
  p(r"For the reaction \(\mathrm{2NO_2(g) \rightleftharpoons N_2O_4(g)}\), when \(\Delta S = -176.0\ \mathrm{J\,K^{-1}}\) and \(\Delta H = -57.8\ \mathrm{kJ\,mol^{-1}}\), the magnitude of \(\Delta G\) at 298 K for the reaction is __________ \(\mathrm{kJ\,mol^{-1}}\). (Nearest integer)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\Delta G = \Delta H - T\Delta S\)",
    r"\(= -158.73 - \frac{298(-58.1)}{1000} = -158.73 + 17.31 = 141.4\ \mathrm{kJ}\)"),
  status="NEEDS_REVIEW",
  note="The source's working uses values that are not in the question (-158.73, -58.1) and ends at 141.4 kJ, which does not match its printed answer 5. With the question's data, ΔG = -57.8 + 298 × 176/1000 = -5.35 kJ/mol, magnitude 5, so the printed answer is kept.")

q(28, "Chemical Bonding and Molecular Structure",
  p(r"The spin-only magnetic moment value of \(\mathrm{B_2^+}\) species is ................ \(\times 10^{-2}\) BM. (Nearest integer)",
    r"[Given: \(\sqrt{3} = 1.73\)]"),
  [],
  {"value": 173, "tolerance": 0},
  p(r"In \(\mathrm{B_2^+}\) number of electron = 9",
    r"\(\mathrm{B_2^+ = (\sigma 1s)^2(\sigma^* 1s)^2(\sigma 2s)^2(\sigma^* 2s)^2(\pi 2p_x^1 = \pi 2p_y^0)}\), so unpaired electron = 1",
    r"\(\mu = \sqrt{n(n+2)}\) B.M.",
    r"\(\mu = \sqrt{3}\) B.M. \(= 1.73 = 173 \times 10^{-2}\) B.M."))

q(29, "Some Basic Concepts of Chemistry",
  p(r"The number of atoms in 8 g of sodium is \(x \times 10^{23}\). The value of x is ................... . (Nearest integer)",
    r"[Given: \(N_A = 6.02 \times 10^{23}\ \mathrm{mol^{-1}}\), Atomic mass of Na = 23.0 u]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Number of mole of sodium \(= \left[\frac{8}{23}\right]\)",
    r"Number of sodium atom \(= \left[\frac{8}{23}\right] \times 6 \times 10^{23} = 2.08 \times 10^{23}\)"))

at(10)

q(30, "Structure of Atom",
  p(r"A 50 watt bulb emits monochromatic red light of wavelength of 795 nm. The number of photons emitted per second by the bulb is \(x \times 10^{20}\). The value of x is .......................... . (Nearest integer)",
    r"[Given : \(h = 6.63 \times 10^{-34}\) Js and \(c = 3.0 \times 10^8\ \mathrm{ms^{-1}}\)]"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Power = 120 J/sec.",
    r"\(E = n\left[\frac{hc}{\lambda}\right]\)",
    r"\(120 = n\left[\frac{120 \times 920 \times 10^{-9}}{6.62 \times 10^{-34} \times 3 \times 10^8}\right] = 5558.9 \times 10^{17} = 5.5589 \times 10^{20}\)"),
  status="NEEDS_REVIEW",
  note="The source's working uses data that differ from the question (power 120 J/s instead of 50 W, wavelength 920 nm instead of 795 nm, h = 6.62) and gives 5.5589 × 10^20, which does not match its printed answer 2. With the question's data, n = 50 × 795 × 10^-9 / (6.63 × 10^-34 × 3 × 10^8) ≈ 2.0 × 10^20, so the printed answer 2 is kept.")

paper.save()
