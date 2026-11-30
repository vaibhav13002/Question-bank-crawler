"""25 Jul 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s1-che")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

at(2)

q(1, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which one among the following resonating structure is not correct ?"),
  opts(img(1, 2, (202, 300, 458, 405), "option 1: CH2 with a positive charge, CH with a negative charge, then CH=CH-N(+)(=O)O(-): an allyl-type chain ending in a nitro group, with charges + and - on the first two carbons", level=215),
       img(1, 2, (632, 300, 872, 405), "option 2: CH2=CH with a negative charge on the next carbon, a positive charge on the carbon after it, then a nitro group", level=215),
       img(1, 2, (202, 398, 470, 510), "option 3: positive charge on the first carbon, a CH=CH-CH=N(+)(O-)(O-) chain in which the nitro nitrogen is double bonded to carbon", level=215),
       img(1, 2, (632, 398, 872, 505), "option 4: CH2=CH with a positive charge on the next carbon, a negative charge on the carbon after it, then a nitro group", level=215)),
  ["C"],
  p("Same charge on adjacent atoms."))

q(2, "Amines",
  p("Given below are two statements, one is labelled as Assertion (A) and other is labelled as <strong>Reason (R).</strong>",
    "<strong>Assertion (A) :</strong> Gabriel phthalimide synthesis cannot be used to prepare aromatic primary amines.",
    "<strong>Reason (R) :</strong> Aryl halides do not undergo nucleophilic substitution reaction.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("(A) is true but (R) is false", "(A) is false but (R) is true",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is correct explanation of (A)"),
  ["D"],
  p("Fact."))

q(3, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(3, 2, (170, 990, 810, 1100), "3,3-dimethylcyclopentanone reacts with CH3CHO and NaOH to give the major product P, which on (i) I2/NaOH, filter and (ii) filtrate + HCl gives X", level=215),
    "Consider the given reaction, the product 'X' is :"),
  opts(img(3, 2, (202, 1148, 372, 1258), "option 1: 3,3-dimethylcyclopentanone ring with an OH and a CH2-CHO group on the carbon next to the carbonyl", level=215),
       img(3, 2, (422, 1148, 600, 1262), "option 2: 3,3-dimethylcyclopentanone ring with an acetyl group (COCH3) on the carbon next to the carbonyl", level=215),
       img(3, 2, (632, 1148, 812, 1262), "option 3: 3,3-dimethylcyclopentanone ring with a COOH group on the carbon next to the carbonyl", level=215),
       img(3, 2, (845, 1148, 1035, 1262), "option 4: 3,3-dimethylcyclopentanone ring with a CH(OH)2 group on the carbon next to the carbonyl", level=215)),
  ["D"],
  p(img(3, 2, (170, 1300, 1000, 1400), "3,3-dimethylcyclopentanone with CH3CHO and NaOH gives the aldol product with a CH(OH)-CH3 group next to the carbonyl; then I2/NaOH with filtration and HCl gives the product with a CH(OH)2 group next to the carbonyl", level=215)))

at(3)

q(4, "Classification of Elements and Periodicity in Properties",
  p(r"The ionic radii of \(\mathrm{K^+}\), \(\mathrm{Na^+}\), \(\mathrm{Al^{3+}}\) and \(\mathrm{Mg^{2+}}\) are in the order :"),
  opts(r"\(\mathrm{Al^{3+} \lt Mg^{2+} \lt Na^+ \lt K^+}\)", r"\(\mathrm{Al^{3+} \lt Mg^{2+} \lt K^+ \lt Na^+}\)",
       r"\(\mathrm{K^+ \lt Al^{3+} \lt Mg^{2+} \lt Na^+}\)", r"\(\mathrm{Na^+ \lt K^+ \lt Mg^{2+} \lt Al^{3+}}\)"),
  ["A"],
  p(r"\(\mathrm{K^+ \gt Na^+}\) (moving down the group size increases)",
    r"\(\mathrm{Na^+ \gt Mg^{2+} \gt Al^{3+}}\) (isoelectronic species)",
    "Z: 11, 12, 13 for Na, Mg, Al; number of electrons (E): 10, 10, 10."))

q(5, "Chemical Kinetics",
  p("For the following graphs,",
    img(5, 3, (170, 480, 860, 1000), "five graphs: (a) rate against time, a horizontal line; (b) half-life t1/2 against initial concentration, a straight line rising from the origin; (c) concentration against time, a decaying curve; (d) concentration against time, a horizontal line; (e) rate against concentration, a straight line rising from the origin", level=215),
    "Choose from the options given below, the correct one regarding order of reaction is :"),
  opts("(b) Zero order (c) and (e) First order", "(b) and (d) Zero order (e) First order",
       "(a) and (b) Zero order (e) First order", "(a) and (b) Zero order (c) and (e) First order"),
  ["D"],
  p(r"\(A_t = (A)_0 - Kt\) : zero order.",
    r"\(t_{1/2} = \left(\frac{A_0}{2K}\right)\)",
    r"\(A = A_0 e^{-Kt}\) ; first order.",
    r"\(t_{1/2} = \frac{\ln 2}{K}\)",
    r"(a) constant rate with time and (b) \(t_{1/2} \propto [A]_0\): zero order; (c) exponential decay of concentration and (e) rate \(\propto\) concentration: first order; (d) constant concentration is neither."),
  key="Verified on review (Resonance: option 1)",
  note="Resonance keys option 1, which leaves out graph (a). A constant rate with time (a) is zero order as well as (b), and (c) and (e) are first order, so option 4 is the complete, correct classification; a line was added to the working.")

at(4)

q(6, "The s-Block Elements",
  p("Given below are two statements :",
    "<strong>Assertion I :</strong> None of the alkaline earth metal hydroxides dissolve in alkali.",
    "<strong>Reason II :</strong> Solubility of alkaline earth metal hydroxide in water increases down the group.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is incorrect but Statement II is correct.", "Statement I is correct but Statement II is incorrect.",
       "Statement I and Statement II both are incorrect.", "Statement I and Statement II both are correct."),
  ["A"],
  p("Solubility of alkaline earth metal hydroxide in water increases down the group."))

q(7, "The p-Block Elements",
  p("Which one of the following compounds of Group-14 elements is not known ?"),
  opts(r"\(\mathrm{[SiF_6]^{2-}}\)", r"\(\mathrm{[GeCl_6]^{2-}}\)", r"\(\mathrm{[SiCl_6]^{2-}}\)", r"\(\mathrm{[Sn(OH)_6]^{2-}}\)"),
  ["C"],
  p("The main reasons are :",
    r"(i) six large chloride ions cannot be accommodated around \(\mathrm{Si^{4+}}\) due to limitation of its size.",
    r"(ii) interaction between lone pair of chloride ion and \(\mathrm{Si^{4+}}\) is not very strong.",
    r"The species like, \(\mathrm{SiF_6^{2-}}\), \(\mathrm{[GeCl_6]^{2-}}\), \(\mathrm{[Sn(OH)_6]^{2-}}\) exist where the hybridisation of the central atom is \(\mathrm{sp^3d^2}\)."))

q(8, "Biomolecules",
  p("The water soluble protein is :"),
  opts("Myosin", "Collagen", "Fibrin", "Albumin"),
  ["D"],
  p("NCERT (Globular proteins are water soluble)"))

q(9, "The d- and f-Block Elements",
  p("The correct order of following 3d metal oxides, according to their oxidation number is :",
    r"(a) \(\mathrm{CrO_3}\)  (b) \(\mathrm{Fe_2O_3}\)  (c) \(\mathrm{MnO_2}\)  (d) \(\mathrm{V_2O_5}\)  (e) \(\mathrm{Cu_2O}\)"),
  opts("(c) &gt; (a) &gt; (d) &gt; (e) &gt; (b)", "(a) &gt; (d) &gt; (c) &gt; (b) &gt; (e)",
       "(a) &gt; (c) &gt; (d) &gt; (b) &gt; (e)", "(d) &gt; (a) &gt; (b) &gt; (c) &gt; (e)"),
  ["B"],
  p("Oxidation state of the metal in each compound:",
    r"(a) \(\mathrm{CrO_3}\) : +6",
    r"(b) \(\mathrm{Fe_2O_3}\) : +3",
    r"(c) \(\mathrm{MnO_2}\) : +4",
    r"(d) \(\mathrm{V_2O_5}\) : +5",
    r"(e) \(\mathrm{Cu_2O}\) : +1"))

at(5)

q(10, "Amines",
  p("Which one of the products of the following reactions does not react with Hinsberg reagent to form sulphonamide :"),
  opts(img(10, 5, (202, 205, 478, 340), "option 1: benzonitrile (benzene ring with CN) + SnCl2 + HCl", level=215),
       img(10, 5, (632, 200, 870, 390), "option 2: 4-cyanobenzaldehyde (benzene ring with CN at the top and CHO at the bottom) + LiAlH4, then H3O+", level=215),
       img(10, 5, (202, 398, 478, 532), "option 3: 3-methylbenzonitrile (benzene ring with CN and CH3 in the meta positions) + H2/Ni", level=215),
       img(10, 5, (632, 392, 935, 572), "option 4: 4-nitrobenzonitrile (benzene ring with CN at the top and NO2 at the bottom) + Na/Hg, C2H5OH", level=215)),
  ["A"],
  p(img(10, 5, (170, 612, 880, 745), "benzonitrile with SnCl2 and HCl gives benzaldehyde (does not react with Hinsberg reagent)", level=215)))

q(11, "Hydrocarbons",
  p(r"An organic compound 'A' \(\mathrm{C_4H_8}\) on treatment with \(\mathrm{KMnO_4/H^+}\) yields compound 'B' \(\mathrm{C_3H_6O}\). Compound 'A' also yields compound 'B' on ozonolysis. Compound 'A' is :"),
  opts("But-2-ene", "Cyclobutane", "2-Methylpropene", "1-Methylcyclopropane"),
  ["C"],
  p(img(11, 5, (170, 960, 745, 1045), "2-methylpropene, CH3-C(CH3)=CH2, on O3 then Zn/H2O, or on KMnO4/H+, gives acetone, CH3-CO-CH3", level=215)))

q(12, "General Principles and Processes of Isolation of Elements",
  p("In the leaching of alumina from bauxite, the ore expected to leach out in the process by :"),
  opts(r"\(\mathrm{SiO_2}\)", r"\(\mathrm{TiO_2}\)", r"\(\mathrm{Fe_2O_3}\)", "ZnO"),
  ["A"],
  p(r"Bauxite, usually contains \(\mathrm{SiO_2}\), iron oxide and titanium oxide (\(\mathrm{TiO_2}\)) as impurities. Concentration is carried out by digesting the powdered ore with a concentrated solution of NaOH at 473-523 K and 35-36 bar pressure. This way, \(\mathrm{Al_2O_3}\) is leached out as sodium aluminate (and also \(\mathrm{SiO_2}\) as sodium silicate) leaving behind the impurities, iron oxide and titanium oxide.",
    img(12, 6, (170, 135, 600, 345), "Al2O3.xH2O + NaOH gives NaAlO2; NaAlO2 with H2O gives Al(OH)3 + NaOH; Al(OH)3 on heating at 1200 K gives pure Al2O3", level=215)))

at(6)

q(13, "Polymers",
  p(img(13, 6, (165, 360, 590, 534), "a polymer chain: repeating unit of two benzene rings each with an OH group, joined through CH2 groups at the ortho and the other ortho position (a phenol-formaldehyde linear chain)", level=215)),
  opts("Buna-N", "Acrilan", "Novolac", "Neoprene"),
  ["C"],
  p("Novolac is linear polymer."),
  note="The question text is only the structure; the source does not print a question sentence (the original asks which polymer the structure represents).")

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(14, 6, (170, 675, 730, 775), "methyl vinyl ketone, CH2=CH-CO-CH3, treated with (i) C2H5MgBr in dry ether and (ii) H2O, HCl gives P (major product)", level=215),
    "Consider the above reaction, the major product 'P' is :"),
  opts(img(14, 6, (202, 815, 312, 940), "option 1: a tertiary alcohol carbon bearing OH, a methyl group and a CH(CH3)Cl group (a chlorohydrin)", level=215),
       img(14, 6, (346, 845, 502, 918), "option 2: skeletal structure, a chain with a tertiary carbon bearing OH", level=215),
       img(14, 6, (560, 848, 715, 925), "option 3: skeletal structure, a vinyl group on a tertiary carbon bearing OH and an ethyl group", level=215),
       img(14, 6, (778, 838, 1008, 925), "option 4: skeletal structure, a longer chain with a tertiary carbon bearing OH", level=215)),
  ["C"],
  p(r"The Grignard reagent adds 1,2 to the carbonyl group of methyl vinyl ketone; hydrolysis gives the tertiary allylic alcohol \(\mathrm{CH_2{=}CH{-}C(OH)(CH_3){-}CH_2CH_3}\) (3-methylpent-1-en-3-ol)."),
  key="Verified on review (Resonance: option 1)",
  note="Resonance keys option 1, a chlorohydrin with too few carbons to come from methyl vinyl ketone (4 C) plus an ethyl group. 1,2-addition of C2H5MgBr to the C=O followed by hydrolysis gives 3-methylpent-1-en-3-ol, option 3; a one-line solution was added.")

q(15, "Coordination Compounds",
  p("Which one of the following species responds to an external magnetic field ?"),
  opts(r"\(\mathrm{[Co(CN)_6]^{3-}}\)", r"\(\mathrm{[Fe(H_2O)_6]^{3+}}\)", r"\(\mathrm{[Ni(CO)_4]}\)", r"\(\mathrm{[Ni(CO)_4]^{2-}}\)"),
  ["B"],
  p(r"\(\mathrm{Fe^{3+}}\) ; \(\mathrm{3d^5}\)",
    "It will contain 5 unpaired electrons.",
    "Thus it is paramagnetic and attracted in external magnetic field."))

at(7)

q(16, "Hydrogen",
  p(r"At 298.2 K the relationship between enthalpy of bond dissociation (in \(\mathrm{kJ\ mol^{-1}}\)) for hydrogen (\(\mathrm{E_H}\)) and its isotope, deuterium (\(\mathrm{E_D}\)) is best described by :"),
  opts(r"\(\mathrm{E_H = \frac{1}{2}E_D}\)", r"\(\mathrm{E_H = 2E_D}\)", r"\(\mathrm{E_H = E_D}\)", r"\(\mathrm{E_H \simeq E_D - 7.5}\)"),
  ["D"],
  p(r"H-H bond dissociation energy 435.90 kJ/mol",
    r"D-D bond dissociation energy 443.40 kJ/mol",
    r"\(\mathrm{E_H \simeq E_D - 7.5}\)"))

q(17, "Environmental Chemistry",
  p("Which one of the following chemical agent is not being used for dry-cleaning of clothes ?"),
  opts(r"\(\mathrm{H_2O_2}\)", r"\(\mathrm{CCl_4}\)", r"\(\mathrm{Cl_2C=CCl_2}\)", r"Liquid \(\mathrm{CO_2}\)"),
  ["B"],
  p("NCERT Based."))

q(18, "Amines",
  p(r"Which one of the following compounds will liberate \(\mathrm{CO_2}\), when treated with \(\mathrm{NaHCO_3}\) ?"),
  opts(r"\(\mathrm{(CH_3)_3NH^+Cl^-}\)", r"\(\mathrm{CH_3-CO-NH_2}\)", r"\(\mathrm{CH_3NH_2}\)", r"\(\mathrm{(CH_3)_4N^+OH^-}\)"),
  ["A"],
  p(r"HCl is stronger acid than \(\mathrm{H_2CO_3}\) (\(\mathrm{H_2O + CO_2}\))"))

q(19, "Surface Chemistry",
  p(r"Sodium stearate \(\mathrm{CH_3(CH_2)_{16}COO^-Na^+}\) is an anionic surfactant which forms micelles in oil.",
    "Choose the correct statement for it from the following :"),
  opts(r"It forms non-spherical micelles with \(\mathrm{-COO^-}\) group pointing outwards on the surface.",
       r"It forms non-spherical micelles with \(\mathrm{CH_3(CH_2)_{16}}\) - group pointing towards the centre.",
       r"It forms spherical micelles with \(\mathrm{CH_3(CH_2)_{16}}\) - group pointing towards the centre of sphere.",
       r"It forms spherical micelles with \(\mathrm{CH_3(CH_2)_{16}}\) - group pointing outwards on the surface of sphere."),
  ["C"],
  p(img(19, 7, (180, 1100, 605, 1290), "(a) stearate ions at the surface of water, with the hydrocarbon tails pointing up out of the water; (b) a spherical ionic micelle with the hydrocarbon tails pointing to the centre and the COO(-) groups on the surface", level=250)))

at(8)

q(20, "Alcohols, Phenols and Ethers",
  p(img(20, 8, (170, 135, 500, 320), "phenol is converted to 4-bromophenol (major product)", level=215),
    "The given reaction can occur in the presence of :",
    r"(a) Bromine water  (b) \(\mathrm{Br_2}\) in \(\mathrm{CS_2}\), 273 K  (c) \(\mathrm{Br_2/FeBr_3}\)  (d) \(\mathrm{Br_2}\) in \(\mathrm{CHCl_3}\), 273 K"),
  opts("(a), (b) and (d) only", "(b) and (d) only", "(b), (c) and (d) only", "(a) and (c) only"),
  ["C"],
  p("Phenol with bromine water give 2,4,6-Tribromo phenol while rest are give ortho or para bromophenols."))

q(21, "Redox Reactions",
  p(r"When 10 mL of an aqueous solution of \(\mathrm{Fe^{2+}}\) ions was titrated in the presence of dil \(\mathrm{H_2SO_4}\) using diphenylamine indicator, 15 mL of 0.02 M solution of \(\mathrm{K_2Cr_2O_7}\) was required to get the end point. The molarity of the solution containing \(\mathrm{Fe^{2+}}\) ions is x &times; \(10^{-2}\) M. The value of x is&hellip;&hellip;&hellip;&hellip; (Nearest integer)"),
  [], {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{Cr_2O_7^{2-} + Fe^{2+} \to Fe^{3+} + Cr^{3+}}\)",
    "15 mL (0.02 M) and 10 mL",
    r"\(N_1V_1 = N_2V_2\)",
    r"\(15 \times 0.02 \times 6 = 10 \times M \times 1\)",
    r"\(M = \frac{15 \times 0.02 \times 6}{10} = 0.18 = 18 \times 10^{-2}\) M"),
  note=NUM_NOTE % 1 + " The source's working shows \"0.1 M\" under the dichromate, which is a slip for 0.02 M (the calculation uses 0.02).")

q(22, "Solutions",
  p(r"\(\mathrm{CO_2}\) gas is bubbled through water during a soft drink manufacturing process at 298 K. If \(\mathrm{CO_2}\) exerts a partial pressure of 0.835 bar then x m mol of \(\mathrm{CO_2}\) would dissolve in 0.9 L of water. The value of x is&hellip;&hellip;&hellip;&hellip;&hellip;&hellip; (Nearest integer)",
    r"(Henry's law constant for \(\mathrm{CO_2}\) at 298 K is \(1.67 \times 10^3\) bar)"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(P_{CO_2} = K_H X_{CO_2}\)",
    r"\(X_{CO_2} = \frac{P_{CO_2}}{K_H} = \frac{0.835}{0.835 \times 2 \times 10^3}\)",
    r"\(X_{CO_2} = 0.5 \times 10^{-3}\)",
    r"Number of moles of water = \(\frac{900}{18} = 50\)",
    r"\(\frac{n_{CO_2}}{n_{CO_2} + n_{H_2O}} = 0.5 \times 10^{-3}\)",
    r"(\(n_{CO_2}\) in denominator is neglected as it is \(\ll\) 50)",
    r"\(n_{CO_2} = 0.5 \times 10^{-3} \times 50 = 25 \times 10^{-3}\) moles = 25 millimoles"),
  note=NUM_NOTE % 2)

at(9)

q(23, "Some Basic Concepts of Chemistry",
  p(r"Consider the complete combustion of butane, the amount of butane utilized to produce 72.0 g of water is&hellip;&hellip;&hellip;&hellip;&times;\(10^{-1}\) g. (in nearest integer)"),
  [], {"value": 464, "tolerance": 0},
  p(r"\(\mathrm{C_4H_{10} + \frac{13}{2}O_2 \longrightarrow 4CO_2 + 5H_2O}\)",
    r"\(\mathrm{C_nH_{2n+2} + \left(\frac{3n+1}{2}\right)O_2 \to n\,CO_2 + (n+1)\,H_2O}\)",
    r"\(\because\) 1 mole \(\mathrm{C_4H_{10}}\) produces 5 mole \(\mathrm{H_2O}\).",
    r"5 mole (5 &times; 18) = 90 g.",
    r"90 g \(\to\) 58 g",
    r"72 g \(\to\) \(\left(\frac{58 \times 72}{90}\right) = 46.4\) g",
    r"\(= 464 \times 10^{-1}\) g"),
  note=NUM_NOTE % 3)

q(24, "Structure of Atom",
  p(r"A source of monochromatic radiation of wavelength 400 nm provides 1000 J of energy in 10 seconds. When this radiation falls on the surface of sodium, x &times; \(10^{20}\) electrons are ejected per second. Assume that wavelength 400 nm is sufficient for ejection of electron from the surface of sodium metal. The value of x is&hellip;&hellip;&hellip; (Nearest integer)",
    r"(h = \(6.626 \times 10^{-34}\) Js)"),
  [], {"value": 2, "tolerance": 0},
  p("Energy per second = 100 J",
    r"\(E = E_0 + KE\)  so  \(E = E_0 = \left[\frac{hc}{\lambda}\right] = \left\{\frac{6.62 \times 10^{-34} \times 3 \times 10^8}{400 \times 10^{-9}}\right\}\)",
    r"\(= 0.04965 \times 10^{-17}\) J \(= 4.965 \times 10^{-19}\) J",
    r"Number of electron ejected by 100 J energy = \(\frac{100}{4.965 \times 10^{-19}} = 20.140 \times 10^{19} = 2.01 \times 10^{20}\)"),
  note=NUM_NOTE % 4 + " The source's working has \"10^-32\" in the first expression for h; it is 10^-34 (the following steps use 10^-34).")

at(10)

q(25, "Equilibrium",
  p(r"For the reaction \(\mathrm{A + B \rightleftharpoons 2C}\)",
    "the value of equilibrium constant is 100 at 298 K. If the initial concentration of all the three species is 1 M each, then the equilibrium concentration of C is x &times; \\(10^{-1}\\) M. The value of x is&hellip;&hellip;&hellip;&hellip; (Nearest integer)"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(\mathrm{A + B \rightleftharpoons 2C}\)   \(K_c = 100\)",
    r"At t = 0: 1, 1, 1. At equilibrium: \(1-x\), \(1-x\), \(1+2x\).",
    r"\(K_c = \frac{(1+2x)^2}{(1-x)^2}\)",
    r"\(100 = \frac{(1+2x)^2}{(1-x)^2}\)",
    r"\(10 = \frac{1+2x}{1-x}\)",
    r"\(x = \frac{3}{4}\)",
    r"Concentration of [C] = \(1 + 2\left(\frac{3}{4}\right) = 25 \times 10^{-1}\)"),
  note=NUM_NOTE % 5)

q(26, "Thermodynamics",
  p(r"At 298 K, the enthalpy of a solid (X) is 2.8 \(\mathrm{kJ\ mol^{-1}}\) and the enthalpy of vaporisation of the liquid (X) is 98.2 \(\mathrm{kJ\ mol^{-1}}\). The enthalpy of sublimation of the substance (X) in \(\mathrm{kJ\ mol^{-1}}\) is&hellip;&hellip;&hellip; (in nearest integer)"),
  [], {"value": 101, "tolerance": 0},
  p(r"\(\Delta H_{Sublimation} = \Delta H_{vap} + \Delta H_{fusion}\)",
    r"\(= 98.6 + 2.4\)",
    r"\(= 101\) K.Cal \(\mathrm{mol^{-1}}\)"),
  note=NUM_NOTE % 6 + " The source's working uses 98.6 and 2.4 and the unit K.Cal, which do not match the question's 98.2 and 2.8 kJ/mol; the sum is 101 either way.")

q(27, "Electrochemistry",
  p(r"Consider the cell at \(25^\circ\)C",
    r"\(\mathrm{Zn|Zn^{2+}(aq), (1\ M) \,||\, Fe^{3+}(aq), Fe^{2+}(aq) \,|\, Pt(s)}\)",
    r"The fraction of total iron present as \(\mathrm{Fe^{3+}}\) ion at the cell potential of 1.500 V is x &times; \(10^{-2}\). The value of x is&hellip;&hellip;&hellip;&hellip; (Nearest integer)",
    r"(Given : \(E^0_{Fe^{3+}/Fe^{2+}} = 0.77\) V, \(E^0_{Zn^{2+}/Zn} = -0.76\) V)"),
  [], {"value": 24, "tolerance": 0},
  p(r"Cathode = \(\mathrm{Fe^{3+} + e^- \longrightarrow Fe^{2+}}\)   \(E^0_{Fe^{3+}|Fe^{2+}} = 0.77\) V",
    r"Anode \(\Rightarrow\) \(\mathrm{Zn(s) \longrightarrow Zn^{2+}(aq) + 2e^-}\)   \(E^0_{Zn^{2+}|Zn} = -0.76\) V",
    r"\(E_{cell} = E^0_{cell} - \frac{0.059}{2}\log\frac{[Zn^{2+}][Fe^{2+}]^2}{[Fe^{3+}]^2}\)",
    r"\(1.5 = 1.53 - \frac{0.06}{2}\log\left(\frac{[Fe^{2+}]}{[Fe^{3+}]}\right)^2\)",
    r"\(10 = \left(\frac{[Fe^{2+}]}{[Fe^{3+}]}\right)^2\)",
    r"\(\frac{[Fe^{3+}]}{[Fe^{2+}]} = \frac{1}{\sqrt{10}} = 0.316\)",
    r"Fraction of \(\mathrm{Fe^{3+}}\) = \(\frac{[Fe^{3+}]}{[Fe^{3+}] + [Fe^{2+}]} = \frac{0.316}{1.316} = 0.24 = 24 \times 10^{-2}\)"),
  note=NUM_NOTE % 7)

at(11)

q(28, "Chemical Bonding and Molecular Structure",
  p(r"The number of sigma bonds in \(\mathrm{H_3C-CH=CH-C\equiv C-H}\)"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(10\sigma\), \(3\pi\)"),
  note=NUM_NOTE % 8 + " The structure is printed with the CH hydrogen drawn below the carbon; it is written here in line form.")

q(29, "Coordination Compounds",
  p(r"Three moles of AgCl get precipitated when one mole of an octahedral co-ordination compound with empirical formula \(\mathrm{CrCl_3 \cdot 3NH_3 \cdot 3H_2O}\) reacts with excess of silver nitrate. The number of chloride ions satisfying the secondary valency of the metal ion is _______."),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{[Cr(NH_3)_3(H_2O)_3]Cl_3 + AgNO_3 \longrightarrow 3AgCl\downarrow}\) (white ppt.)",
    "The three chloride ions satisfies only primary valency."),
  note=NUM_NOTE % 9 + r" The source's solution writes the complex as [Cr(NH3)3(H2O)]Cl3; for an octahedral complex it is [Cr(NH3)3(H2O)3]Cl3.")

q(30, "States of Matter",
  p(r"A home owner uses \(4.00 \times 10^3\) \(\mathrm{m^3}\) of methane (\(\mathrm{CH_4}\)) gas, (assume \(\mathrm{CH_4}\) is an ideal gas) in a year to heat his home. Under the pressure of 1.0 atm and 300 K, mass of gas used is x &times; \(10^5\) g. The value of x is&hellip;&hellip;&hellip;. (Nearest integer) (Given R = 0.083 L atm \(\mathrm{K^{-1}\ mol^{-1}}\)).") ,
  [], {"value": 26, "tolerance": 0},
  p(r"Volume of methane gas (V) = \(4 \times 10^3\) \(\mathrm{m^3}\) = \(4 \times 10^6\) L",
    "Pressure of the gas (P) = 1.0 atm",
    "Temperature (T) = 300 K",
    "PV = nRT",
    r"\(W = \frac{PVM}{RT} = \frac{1 \times 4 \times 10^6 \times 16}{0.083 \times 300} = 25.7 \times 10^5\) g \(\approx 26 \times 10^5\) g"),
  note=NUM_NOTE % 10 + " The source's working uses 64 for the molar mass of methane; it is 16 (which the printed result 25.7 x 10^5 g follows).")

paper.save()
