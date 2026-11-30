"""JEE Advanced 2008 Paper 1, Chemistry (Q47 - Q69 as printed), from the official archived question paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-p1-che")
q, img, at = paper.q, paper.img, paper.at

SA = ["STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
      "STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
      "STATEMENT-1 is True, STATEMENT-2 is False",
      "STATEMENT-1 is False, STATEMENT-2 is True"]

at(16)

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Hyperconjugation involves overlap of the following orbitals"),
  opts(r"\(\sigma - \sigma\)", r"\(\sigma - p\)", r"\(p - p\)", r"\(\pi - \pi\)"),
  ["B"], None)

at(17)

q(48, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is",
    img(48, 17, (250, 120, 760, 275), "A chiral secondary benzylic bromide, Me and Br on the stereocentre, with F and NO2 on the ring, treated with PhS-Na+ in dimethylformamide")),
  opts(img(48, 17, (275, 320, 425, 470), "Product with SPh on the stereocentre (inverted), F and NO2 retained"),
       img(48, 17, (695, 315, 845, 470), "Product with SPh on the stereocentre (retained configuration), F and NO2 retained"),
       img(48, 17, (280, 495, 445, 640), "Product with Br retained on the stereocentre and SPh replacing F on the ring"),
       img(48, 17, (695, 495, 855, 645), "Product with SPh on the stereocentre and SPh replacing F on the ring")),
  ["A"], None)

q(49, "The p-Block Elements",
  p(r"Aqueous solution of \(\mathrm{Na_2S_2O_3}\) on reaction with \(\mathrm{Cl_2}\) gives"),
  opts(r"\(\mathrm{Na_2S_4O_6}\)", r"\(\mathrm{NaHSO_4}\)", "NaCl", "NaOH"),
  ["B"], None)

q(50, "General Principles and Processes of Isolation of Elements",
  p("Native silver metal forms a water soluble complex with a dilute aqueous solution of NaCN in the presence of"),
  opts("nitrogen", "oxygen", "carbon dioxide", "argon"),
  ["B"], None)

q(51, "Chemical Kinetics",
  p(r"Under the same reaction conditions, initial concentration of 1.386 mol dm<sup>&minus;3</sup> of a substance becomes half in 40 seconds and 20 seconds through first order and zero order kinetics, respectively. Ratio \(\left(\frac{k_1}{k_0}\right)\) of the rate constants for first order (\(k_1\)) and zero order (\(k_0\)) of the reactions is"),
  opts(r"0.5 mol<sup>&minus;1</sup> dm<sup>3</sup>", r"1.0 mol dm<sup>&minus;3</sup>", r"1.5 mol dm<sup>&minus;3</sup>", r"2.0 mol<sup>&minus;1</sup> dm<sup>3</sup>"),
  ["A"], None)

at(18)

q(52, "Equilibrium",
  p(r"2.5 mL of \(\frac{2}{5}\) M weak monoacidic base (\(K_b = 1 \times 10^{-12}\) at 25 &deg;C) is titrated with \(\frac{2}{15}\) M HCl in water at 25 &deg;C. The concentration of \(\mathrm{H^+}\) at equivalence point is (\(K_w = 1 \times 10^{-14}\) at 25 &deg;C)"),
  opts(r"\(3.7 \times 10^{-13}\) M", r"\(3.2 \times 10^{-7}\) M", r"\(3.2 \times 10^{-2}\) M", r"\(2.7 \times 10^{-2}\) M"),
  ["D"], None)

q(53, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct statement(s) about the compound given below is (are)",
    img(53, 18, (520, 525, 710, 645), "A Fischer-like wedge structure of a compound with two CH3, two Cl and two H groups on adjacent carbons")),
  opts("The compound is optically active", "The compound possesses centre of symmetry",
       "The compound possesses plane of symmetry", "The compound possesses axis of symmetry"),
  ["A", "D"], None, multi=True)

q(54, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct statement(s) concerning the structures E, F and G is (are)",
    img(54, 18, (215, 1010, 780, 1175), "Structures E (a ketone), F and G (the two geometrical isomers of the corresponding enol)")),
  opts("E, F and G are resonance structures", "E, F and E, G are tautomers",
       "F and G are geometrical isomers", "F and G are diastereomers"),
  ["B", "C", "D"], None, multi=True)

at(19)

q(55, "The p-Block Elements",
  p(r"A solution of colourless salt <b>H</b> on boiling with excess NaOH produces a non-flammable gas. The gas evolution ceases after sometime. Upon addition of Zn dust to the same solution, the gas evolution restarts. The colourless salt(s) <b>H</b> is (are)"),
  opts(r"\(\mathrm{NH_4NO_3}\)", r"\(\mathrm{NH_4NO_2}\)", r"\(\mathrm{NH_4Cl}\)", r"\(\mathrm{(NH_4)_2SO_4}\)"),
  ["A", "B"], None, multi=True)

q(56, "States of Matter",
  p("A gas described by van der Waals equation"),
  opts("behaves similar to an ideal gas in the limit of large molar volumes",
       "behaves similar to an ideal gas in the limit of large pressures",
       "is characterised by van der Waals coefficients that are dependent on the identity of the gas but are independent of the temperature",
       "has the pressure that is lower than the pressure exerted by the same gas behaving ideally"),
  ["A", "C", "D"], None, multi=True, status="NEEDS_REVIEW",
  note="The paper prints two alternative answers: (A) and (C), OR (A), (C) and (D). The fuller set is stored; decide which to accept.")

q(57, "Haloalkanes and Haloarenes",
  p(r"STATEMENT-1 : Bromobenzene upon reaction with \(\mathrm{Br_2}\)/Fe gives 1,4-dibromobenzene as the major product.",
    "and",
    "STATEMENT-2 : In bromobenzene, the inductive effect of the bromo group is more dominant than the mesomeric effect in directing the incoming electrophile."),
  opts(*SA), ["C"], None)

at(20)

q(58, "The p-Block Elements",
  p(r"STATEMENT-1 : \(\mathrm{Pb^{4+}}\) compounds are stronger oxidizing agents than \(\mathrm{Sn^{4+}}\) compounds.",
    "and",
    "STATEMENT-2 : The higher oxidation states for the group 14 elements are more stable for the heavier members of the group due to &lsquo;inert pair effect&rsquo;."),
  opts(*SA), ["C"], None)

q(59, "Structure of Atom",
  p("STATEMENT-1 : The plot of atomic number (y-axis) versus number of neutrons (x-axis) for stable nuclei shows a curvature towards x-axis from the line of 45&deg; slope as the atomic number is increased.",
    "and",
    "STATEMENT-2 : Proton-proton electrostatic repulsions begin to overcome attractive forces involving protons and neutrons in heavier nuclides."),
  opts(*SA), ["A"], None)

q(60, "Thermodynamics",
  p("STATEMENT-1 : For every chemical reaction at equilibrium, standard Gibbs energy of reaction is zero.",
    "and",
    "STATEMENT-2 : At constant temperature and pressure, chemical reactions are spontaneous in the direction of decreasing Gibbs energy."),
  opts(*SA), ["D"], None)

at(21)

SEQ = "In the following reaction sequence, products <b>I</b>, <b>J</b> and <b>L</b> are formed. <b>K</b> represents a reagent."
SEQ_ALT = "Reaction sequence: Hex-3-ynal, 1. NaBH4, 2. PBr3 gives I; I with 1. Mg/ether, 2. CO2, 3. H3O+ gives J; J with reagent K gives the acid chloride Me-C&equiv;C-CH2CH2-COCl; this with H2, Pd/BaSO4, quinoline gives L"

q(61, "Hydrocarbons",
  p(SEQ, img(61, 21, (215, 175, 1095, 310), SEQ_ALT), r"The structure of the product <b>I</b> is"),
  opts(img(61, 21, (270, 425, 475, 475), "Me-CH2-CH=CH-CH2-CH2-Br, trans alkene"),
       img(61, 21, (270, 505, 445, 575), "cis alkene bromide"),
       img(61, 21, (270, 590, 475, 640), "trans alkene bromide, Me-CH=CH-CH2CH2CH2-Br"),
       img(61, 21, (270, 670, 455, 725), "Me-CH2-C&equiv;C-CH2-CH2-Br, alkyne bromide")),
  ["D"], None)

q(62, "Hydrocarbons",
  p(SEQ, img(62, 21, (215, 175, 1095, 310), SEQ_ALT), r"The structures of compounds <b>J</b> and <b>K</b>, respectively, are"),
  opts(img(62, 21, (270, 915, 690, 970), "Alkyne carboxylic acid, Me-CH2-C&equiv;C-CH2-CH2-COOH, and SOCl2"),
       img(62, 21, (270, 1005, 700, 1090), "trans alkene carboxylic acid and SO2Cl2"),
       img(62, 21, (270, 1115, 690, 1185), "cis alkene carboxylic acid and SOCl2"),
       img(62, 21, (270, 1215, 740, 1270), "Alkyne carboxylic acid and CH3SO2Cl")),
  ["A"], None)

at(22)

q(63, "Hydrocarbons",
  p(SEQ, img(63, 21, (215, 175, 1095, 310), SEQ_ALT), r"The structure of product <b>L</b> is"),
  opts(img(63, 22, (225, 165, 540, 230), "Alkyne aldehyde, Me-CH2-C&equiv;C-CH2-CH2-CHO"),
       img(63, 22, (225, 255, 545, 310), "Saturated aldehyde, hexanal-type chain with CHO"),
       img(63, 22, (225, 335, 540, 400), "cis alkene aldehyde"),
       img(63, 22, (225, 440, 545, 495), "trans alkene aldehyde")),
  ["C"], None)

PARA = ("There are some deposits of nitrates and phosphates in earth&rsquo;s crust. Nitrates are more soluble in water. "
        "Nitrates are difficult to reduce under the laboratory conditions but microbes do it easily. Ammonia forms large number "
        r"of complexes with transition metal ions. Hybridization easily explains the ease of sigma donation capability of "
        r"\(\mathrm{NH_3}\) and \(\mathrm{PH_3}\). Phosphine is a flammable gas and is prepared from white phosphorous.")

q(64, "The p-Block Elements",
  p(PARA, "Among the following, the correct statement is"),
  opts("Phosphates have no biological significance in humans",
       "Between nitrates and phosphates, phosphates are less abundant in earth&rsquo;s crust",
       "Between nitrates and phosphates, nitrates are less abundant in earth&rsquo;s crust",
       "Oxidation of nitrates is possible in soil"),
  ["C"], None)

q(65, "Chemical Bonding and Molecular Structure",
  p(PARA, "Among the following, the correct statement is"),
  opts(r"Between \(\mathrm{NH_3}\) and \(\mathrm{PH_3}\), \(\mathrm{NH_3}\) is a better electron donor because the lone pair of electrons occupies spherical &lsquo;s&rsquo; orbital and is less directional",
       r"Between \(\mathrm{NH_3}\) and \(\mathrm{PH_3}\), \(\mathrm{PH_3}\) is a better electron donor because the lone pair of electrons occupies \(sp^3\) orbital and is more directional",
       r"Between \(\mathrm{NH_3}\) and \(\mathrm{PH_3}\), \(\mathrm{NH_3}\) is a better electron donor because the lone pair of electrons occupies \(sp^3\) orbital and is more directional",
       r"Between \(\mathrm{NH_3}\) and \(\mathrm{PH_3}\), \(\mathrm{PH_3}\) is a better electron donor because the lone pair of electrons occupies spherical &lsquo;s&rsquo; orbital and is less directional"),
  ["C"], None)

at(23)

q(66, "The p-Block Elements",
  p(PARA, r"White phosphorus on reaction with NaOH gives \(\mathrm{PH_3}\) as one of the products. This is a"),
  opts("dimerization reaction", "disproportionation reaction", "condensation reaction", "precipitation reaction"),
  ["B"], None)

COL = ("Properties such as boiling point, freezing point and vapour pressure of a pure solvent change when solute molecules are added to get homogeneous solution. "
       "These are called colligative properties. Applications of colligative properties are very useful in day-to-day life. One of its examples is the use of ethylene glycol and water mixture as anti-freezing liquid in the radiator of automobiles")
COL2 = "A solution <b>M</b> is prepared by mixing ethanol and water. The mole fraction of ethanol in the mixture is 0.9"
GIVEN = ["Given :",
         r"Freezing point depression constant of water \(\left(K_f^{\text{water}}\right)\) = 1.86 K kg mol<sup>&minus;1</sup>",
         r"Freezing point depression constant of ethanol \(\left(K_f^{\text{ethanol}}\right)\) = 2.0 K kg mol<sup>&minus;1</sup>",
         r"Boiling point elevation constant of water \(\left(K_b^{\text{water}}\right)\) = 0.52 K kg mol<sup>&minus;1</sup>",
         r"Boiling point elevation constant of ethanol \(\left(K_b^{\text{ethanol}}\right)\) = 1.2 K kg mol<sup>&minus;1</sup>",
         "Standard freezing point of water = 273 K",
         "Standard freezing point of ethanol = 155.7 K",
         "Standard boiling point of water = 373 K",
         "Standard boiling point of ethanol = 351.5 K",
         "Vapour pressure of pure water = 32.8 mm Hg",
         "Vapour pressure of pure ethanol = 40 mm Hg",
         r"Molecular weight of water = 18 g mol<sup>&minus;1</sup>",
         r"Molecular weight of ethanol = 46 g mol<sup>&minus;1</sup>"]
COL3 = "In answering the following questions, consider the solutions to be ideal dilute solutions and solutes to be non-volatile and non-dissociative."
PAR2 = (COL, COL2, *GIVEN, COL3)

q(67, "Solutions",
  p(*PAR2, r"The freezing point of the solution <b>M</b> is"),
  opts("268.7 K", "268.5 K", "234.2 K", "150.9 K"),
  ["D"], None)

at(24)

q(68, "Solutions",
  p(*PAR2, r"The vapour pressure of the solution <b>M</b> is"),
  opts("39.3 mm Hg", "36.0 mm Hg", "29.5 mm Hg", "28.8 mm Hg"),
  ["B"], None)

q(69, "Solutions",
  p(*PAR2, r"Water is added to the solution <b>M</b> such that the mole fraction of water in the solution becomes 0.9. The boiling point of this solution is"),
  opts("380.4 K", "376.2 K", "375.5 K", "354.7 K"),
  ["B"], None)

paper.save()
