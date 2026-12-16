"""NEET (UG) 2022, code S3, Biology: Botany (Section A Q101 - Q135 and Section B Q136 - Q150 as printed), from Resonance's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-cs3-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


ST = ["Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
      "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"]
AR = ["(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct",
      "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
      "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"]

at(2)

q(101, "Anatomy of Flowering Plants",
  p("In old trees the greater part of secondary xylem is dark brown and resistant to insect attack due to:",
    "(a) Secretion of secondary metabolites and their deposition in the lumen of vessels.",
    "(b) Deposition of organic compounds like tannins and resin in the central layers of stem.",
    "(c) Deposition of suberin and aromatic substance in the outer layer of stem.",
    "(d) Deposition of tannins, gum, resin and aromatic substance in the peripheral layers of stem.",
    "(e) Presence of parenchyma cells, functionally active xylem elements and essential oils.",
    "Choose the correct answer from the options given below."),
  opts("(d) and (e) Only", "(b) and (d) Only", "(a) and (b) Only", "(c) and (d) Only"), ["C"], None)

q(102, "Cell: The Unit of Life",
  p("Read the following statements and choose the set of correct statements:",
    "(a) Euchromatin is loosely packed chromatin",
    "(b) Heterochromatin is transcriptionally active",
    "(c) Histone octamer is wrapped by negatively charged DNA in nucleosome",
    "(d) Histones are rich in lysine and arginine",
    "(e) A typical nucleosome contains 400 bp of DNA helix",
    "Choose the correct answer from the options given below:"),
  opts("(b), (e) Only", "(a), (c), (e) Only", "(b), (d), (e) Only", "(a), (c), (d) Only"), ["D"], None)

q(103, "Biotechnology: Principles and Processes",
  p("Which one of the following statements is not true regarding gel electrophoresis technique?"),
  opts("The presence of chromogenic substrate gives blue coloured DNA bands on the gel.",
       "Bright orange coloured bands of DNA can be observed in the gel when exposed to UV light.",
       "The process of extraction of separated DNA strands from gel is called elution.",
       "The separated DNA fragments are stained by using ethidium bromide."), ["A"], None)

q(104, "Animal Kingdom", p("Exoskeleton of arthropods is composed of"),
  opts("Chitin", "Glucosamine", "Cutin", "Cellulose"), ["A"], None)

q(105, "Plant Growth and Development",
  p("Match List-I with List-II.",
    table([("(a) Manganese", "(i) Activates the enzyme catalase"),
           ("(b) Magnesium", "(ii) Required for pollen germination"),
           ("(c) Boron", "(iii) Activates the enzyme of respiration"),
           ("(d) Iron", "(iv) Functions in splitting of water during photosynthesis")]),
    "Choose the correct answer from the options given below:"),
  opts("(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)",
       "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"), ["D"], None)

at(3)

q(106, "Molecular Basis of Inheritance", p("DNA polymorphism forms the basis of"),
  opts("Both genetic mapping and DNA finger printing", "Translation", "Genetic mapping", "DNA finger printing"), ["A"], None)

q(107, "Plant Growth and Development", p("The gaseous plant growth regulator is used in plants to:"),
  opts("help overcome apical dominance", "kill dicotyledonous weeds in the field.", "speed up the malting process",
       "promote root growth and root hair formation to increase the absorption surface."), ["D"], None)

q(108, "Photosynthesis in Higher Plants",
  p("Given below are two statements:",
    "<b>Statement I:</b> The primary CO<sub>2</sub> acceptor in C<sub>4</sub> plants is phosphoenolpyruvate and is found in the mesophyll cells.",
    "<b>Statement II:</b> Mesophyll cells of C<sub>4</sub> plants lack Rubisco enzyme.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*ST), ["C"], None)

q(109, "Biodiversity and Conservation",
  p("Habitat loss and fragmentation, over exploitation, alien species invasion and co-extinction are causes for"),
  opts("Biodiversity loss", "Natality", "Population", "Competition"), ["A"], None)

q(110, "Plant Growth and Development",
  p("Production of cucumber has increased manifold in recent years. Application of which of the following phytohormones has resulted in this increased yield as the hormone is known to produce female flowers in the plants:"),
  opts("Ethylene", "Cytokinin", "ABA", "Gibberellin"), ["A"], None)

q(111, "Cell Cycle and Cell Division",
  p("The appearance of recombination nodules on homologous chromosomes during meiosis characterizes:"),
  opts("Sites at which crossing over occurs", "Terminalization", "Synaptonemal complex", "Bivalent"), ["A"], None)

q(112, "Biodiversity and Conservation", p("Which of the following is not a method of ex situ conservation?"),
  opts("Micropropagation", "Cryopreservation", "In vitro fertilization", "National park"), ["D"], None)

q(113, "Microbes in Human Welfare",
  p("Which one of the following produces nitrogen fixing nodules on roots of <i>Alnus</i>?"),
  opts("<i>Rhodospirillum</i>", "<i>Beijernickia</i>", "<i>Rhizobium</i>", "<i>Frankia</i>"), ["D"], None)

at(4)

q(114, "Organisms and Populations", p("Which one of the following statements cannot be connected to predation?"),
  opts("Both the interacting species are negatively impacted",
       "It is necessitated by nature to maintain the ecological balance",
       "It helps in maintaining species diversity in a community", "It might lead to extinction of a species"), ["A"], None)

q(115, "Biodiversity and Conservation",
  p("The device which can remove particulate matter present in the exhaust from a thermal power plant is:"),
  opts("Electrostatic precipitator", "Catalytic convertor", "STP", "Incinerator"), ["A"], None)

q(116, "Sexual Reproduction in Flowering Plants", p("Identify the incorrect statement related to pollination"),
  opts("Flowers produce foul odours to attract flies and beetles to get pollinated",
       "Moths and butterflies are the most dominant pollinating agents among insects",
       "Pollination by water is quite rare in flowering plants",
       "Pollination by wind is more common amongst abiotic pollination"), ["B"], None)

q(117, "Plant Growth and Development", p("Which one of the following plants does not show plasticity?"),
  opts("Buttercup", "Maize", "Cotton", "Coriander"), ["B"], None)

q(118, "Respiration in Plants", p("What amount of energy is released from glucose during lactic acid fermentation?"),
  opts("About 10%", "Less than 7%", "Approximately 15%", "More than 18%"), ["B"], None)

q(119, "Plant Growth and Development",
  p("‘‘Girdling Experiment’’ was performed by plant physiologists to identify the plant tissue through which:"),
  opts("both water and food are transported", "osmosis is observed", "water is transported", "food is transported"),
  ["D"], None)

q(120, "Morphology of Flowering Plants",
  p("Which one of the following plants shows vexillary aestivation and diadelphous stamens?"),
  opts("<i>Allium cepa</i>", "<i>Solanum nigrum</i>", "<i>Colchicum autumnale</i>", "<i>Pisum sativum</i>"), ["D"], None)

q(121, "Anatomy of Flowering Plants",
  p("Read the following statements about the vascular bundles:",
    "(a) In roots, xylem and phloem in vascular bundle are arranged in an alternate manner along the different radii",
    "(b) Conjoint closed vascular bundles do not possess cambium",
    "(c) In open vascular bundle cambium is present in between xylem and phloem",
    "(d) The vascular bundle of dicotyledonous stem possesses endarch protoxylem",
    "(e) In monocotyledonous root, usually there are more than six xylem bundles present",
    "Choose the correct answer from the options given below:"),
  opts("(a), (b), (c) and (d) Only", "(a), (c), (d) and (e) Only", "(a), (b) and (c) Only", "(b), (c), (d) and (e) Only"),
  ["A"], None, status="BONUS",
  note="Resonance's printed answer is 'Bonus' (no option is correct): all five statements (a)-(e) are true, so none of the four options (each omits one true statement) is fully correct. Answer A is a placeholder; award as a bonus or confirm against the NTA final key.")

at(5)

q(122, "Cell Cycle and Cell Division", p("Which one of the following never occurs during mitotic cell division?"),
  opts("Pairing of homologous chromosomes", "Coiling and condensation of the chromatids",
       "Spindle fibres attach to kinetochores of chromosomes", "Movement of centrioles towards opposite poles"),
  ["A"], None)

q(123, "Sexual Reproduction in Flowering Plants",
  p("Given below are statements:",
    "<b>Statement I:</b> Cleistogamous flowers are invariably autogamous.",
    "<b>Statement II:</b> Cleistogamy is disadvantageous as there is no chance for cross pollination.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*ST), ["C"], None)

q(124, "Morphology of Flowering Plants",
  p("Identify the correct set of statements.",
    "(a) The leaflets are modified into pointed hard thorns in <i>Citrus</i> and <i>Bougainvillea</i>",
    "(b) Axillary buds form slender and spirally coiled tendrils in cucumber and pumpkin",
    "(c) Stem is flattened and fleshy in <i>Opuntia</i> and modified to perform the function of leaves",
    "(d) <i>Rhizophora</i> shows vertically upward growing roots that help to get oxygen for respiration",
    "(e) Subaerially growing stems in grasses and strawberry help in vegetative propagation",
    "Choose the correct answer from the options given below:"),
  opts("(b), (c), (d) and (e) Only", "(a), (b), (d) and (e) Only", "(b) and (c) Only", "(a) and (d) Only"), ["A"], None)

q(125, "Principles of Inheritance and Variation", p("XO type of sex determination can be found in"),
  opts("Grasshoppers", "Monkeys", "<i>Drosophila</i>", "Birds"), ["A"], None)

q(126, "Plant Kingdom", p("Hydrocolloid carrageen is obtained from:"),
  opts("Rhodophyceae only", "Phaeophyceae only", "Chlorophyceae and Phaeophyceae", "Phaeophyceae and Rhodophyceae"),
  ["A"], None)

q(127, "Plant Growth and Development", p("Which of the following is not observed during apoplastic pathway?"),
  opts("The movement is aided by cytoplasmic streaming",
       "Apoplast is continuous and does not provide any barrier to water movement.",
       "Movement of water occurs through intercellular spaces and wall of the cells",
       "The movement does not involve crossing of cell membrane"), ["A"], None)

at(6)

q(128, "Biotechnology: Principles and Processes",
  p("Given below are two statements: one is labelled as <b>Assertion (A)</b> and the other is labelled <b>Reason (R)</b>",
    "<b>Assertion (A):</b> Polymerase chain reaction is used in DNA amplification",
    "<b>Reason (R):</b> The ampicillin resistant gene is used as a selectable marker to check transformation",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["D"], None)

q(129, "Photosynthesis in Higher Plants",
  p("Which one of the following is not true regarding the release of energy during ATP synthesis through chemiosmosis? It involves:"),
  opts("Movement of protons across the membrane to the stroma",
       "Reduction of NADP to NADPH, on the stroma side of the membrane",
       "Breakdown of proton gradient", "Breakdown of electron gradient"), ["D"], None)

q(130, "Morphology of Flowering Plants",
  p("The flowers are zygomorphic in:", "(a) Mustard", "(b) Gulmohar", "(c) Cassia", "(d) Datura", "(e) Chilly",
    "Choose the correct answer from the options given below:"),
  opts("(d), (e) Only", "(c), (d), (e) Only", "(a), (b), (c) Only", "(b), (c) Only"), ["D"], None)

q(131, "Principles of Inheritance and Variation",
  p("Given below are two statements:",
    "<b>Statement I:</b> Mendel studied seven pairs of contrasting traits in pea plants and proposed the Laws of Inheritance.",
    "<b>Statement II:</b> Seven characters examined by Mendel in his experiment on pea plants were seed shape and colour, flower colour, pod shape and colour, flower position and stem height.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*ST), ["C"], None)

q(132, "Respiration in Plants",
  p("What is the net gain of ATP when each molecule of glucose is converted to two molecules of pyruvic acid?"),
  opts("Two", "Eight", "Four", "Six"), ["B"], None, status="NEEDS_REVIEW",
  note="Answer: Resonance gives (2) Eight (counting 2 NADH as 6 ATP plus 2 net ATP); the standard NCERT figure for net ATP gain in glycolysis is two, option (1). Both are defensible, so confirm against the NTA final key. B is Resonance's printed answer.")

at(7)

q(133, "Ecosystem",
  p("Given below are two statements:",
    "<b>Statement I:</b> Decomposition is a process in which the detritus is degraded into simpler substances by microbes.",
    "<b>Statement II:</b> Decomposition is faster if the detritus is rich in lignin and chitin.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*ST), ["A"], None)

q(134, "Molecular Basis of Inheritance", p("The process of translation of mRNA to proteins begins as soon as"),
  opts("Both the subunits join together to bind with mRNA",
       "The RNA is activated and the larger subunit of ribosome encounters RNA",
       "The small subunit of ribosome encounters mRNA", "The larger subunit of ribosome encounters mRNA"), ["C"], None)

q(135, "Plant Kingdom", p("Which of the following is incorrectly matched?"),
  opts("<i>Porphyra</i> - Floridian Starch", "<i>Volvox</i> - Starch", "<i>Ectocarpus</i> - Fucoxanthin",
       "<i>Ulothrix</i> - Mannitol"), ["D"], None)

q(136, "Principles of Inheritance and Variation",
  p("Given below are two statements: one is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A):</b> Mendel's law of Independent assortment does not hold good for the genes that are located closely on the same chromosome.",
    "<b>Reason (R):</b> Closely located genes assort independently.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["A"], None)

at(8)

q(137, "Morphology of Flowering Plants",
  p("Which part of the fruit, labelled in the given figure makes it a false fruit?",
    img(137, 8, (490, 135, 700, 297), "cross section of a fruit with parts labelled A, B, C and D; C is the outer fleshy region, D a seed")),
  opts("C → Thalamus", "D → Seed", "A → Mesocarp", "B → Endocarp"), ["A"], None)

q(138, "Ecosystem", p("Which one of the following will accelerate phosphorus cycle?"),
  opts("Weathering of rocks", "Rain fall and storms", "Burning of fossil fuels", "Volcanic activity"), ["A"], None)

q(139, "Biodiversity and Conservation",
  p("The entire fleet of buses in Delhi was converted to CNG from diesel. In reference to this, which one of the following statements is false?"),
  opts("It is cheaper than diesel", "It can not be adulterated like diesel", "CNG burns more efficiently than diesel",
       "The same diesel engine is used in CNG buses making the cost of conversion low"), ["D"], None)

q(140, "Photosynthesis in Higher Plants",
  p("What is the role of large bundle sheath cells found around the vascular bundles in C<sub>4</sub> plants?"),
  opts("To enable the plant to tolerate high temperature", "To protect the vascular tissue from high light intensity",
       "To provide the site for photorespiratory pathway", "To increase the number of chloroplast for the operation of Calvin cycle"),
  ["A", "D"], None)

q(141, "Biotechnology and its Applications", p("Transposons can be used during which one of the following?"),
  opts("Autoradiography", "Gene sequencing", "Polymerase Chain Reaction", "Gene silencing"), ["D"], None)

q(142, "Principles of Inheritance and Variation",
  p("Which of the following occurs due to the presence of autosome linked dominant trait?"),
  opts("Haemophilia", "Thalassemia", "Sickle cell anaemia", "Myotonic dystrophy"), ["D"], None)

q(143, "Cell: The Unit of Life",
  p("Match List-I with List-II",
    table([("(a) Metacentric", "(i) Centromere situated close to the end forming one extremely short and one very long arms"),
           ("(b) Acrocentric chromosome", "(ii) Centromere at the terminal end"),
           ("(c) Submetacentric", "(iii) Centromere in the middle forming two equal arms of chromosomes"),
           ("(d) Telocentric chromosome", "(iv) Centromere slightly away from the middle forming one shorter arm and one longer arm")]),
    "Choose the correct answer from the options given below:"),
  opts("(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)",
       "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)"), ["C"], None)

at(9)

q(144, "Biomolecules",
  p("Read the following statements on lipids and find out the correct set of statements",
    "(a) Lecithin found in the plasma membrane is a glycolipid",
    "(b) Saturated fatty acids possess one or more C=C bonds",
    "(c) Gingely oil has lower melting point, hence remains as oil in winter",
    "(d) Lipids are generally insoluble in water but soluble in some organic solvents",
    "(e) When fatty acid is esterified with glycerol, monoglycerides are formed",
    "Choose the correct answer from the options given below:"),
  opts("(c), (d) and (e) only", "(a), (b) and (d) only", "(a), (b) and (c) only", "(a), (d) and (e) only"), ["A"], None)

q(145, "Plant Growth and Development", p("Addition of more solutes in a given solution will:"),
  opts("make its water potential zero", "not affect the water potential at all", "raise its water potential",
       "lower its water potential"), ["D"], None)

q(146, "Plant Kingdom",
  p("Match the plant with the kind of life cycle it exhibits:",
    table([("(a) <i>Spirogyra</i>", "(i) Dominant diploid sporophytic vascular plant, with highly reduced male or female gametophyte"),
           ("(b) Fern", "(ii) Dominant haploid free-living gametophyte"),
           ("(c) <i>Funaria</i>", "(iii) Dominant diploid sporophyte alternating with reduced gametophyte called prothallus"),
           ("(d) <i>Cycas</i>", "(iv) Dominant haploid leafy gametophyte alternating with partially dependent multicellular sporophyte")]),
    "Choose the correct answer from the options given below:"),
  opts("(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)",
       "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)", "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)"), ["D"], None)

q(147, "Organisms and Populations",
  p("While explaining interspecific interaction of population, (+) sign is assigned for beneficial interaction, (-) sign is assigned for detrimental interaction and (0) for neutral interaction. Which of the following interactions can be assigned (+) for one species and (-) for another species involved in the interaction?"),
  opts("Commensalism", "Competition", "Predation", "Amensalism"), ["C"], None)

q(148, "Biotechnology: Principles and Processes",
  p("In the palindromic base sequences of DNA, which one can be cut easily by a particular restriction enzyme?"),
  opts("5′ CTCAGT 3′; 3′ GAGTCA 5′", "5′ GTATTC 3′; 3′ CATAAG 5′",
       "5′ GATACT 3′; 3′ CTATGA 5′", "5′ GAATTC 3′; 3′ CTTAAG 5′"), ["D"], None)

q(149, "Molecular Basis of Inheritance",
  p("If a geneticist uses the blind approach for sequencing the whole genome of an organism, followed by assignment of function to different segments, the methodology adopted by him is called:"),
  opts("Expressed sequence tags", "Bioinformatics", "Sequence annotation", "Gene mapping"), ["C"], None)

at(10)

q(150, "Anatomy of Flowering Plants",
  p("The anatomy of springwood shows some peculiar features. Identify the correct set of statements about springwood.",
    "(a) It is also called the early wood",
    "(b) In spring season cambium produces xylem elements with narrow vessels",
    "(c) It is lighter in colour",
    "(d) The springwood along with autumn wood shows alternate concentric rings forming annual rings",
    "(e) It has lower density",
    "Choose the correct answer from the options given below:"),
  opts("(a), (b) and (d) Only", "(c), (d) and (e) Only", "(a), (b), (d) and (e) Only", "(a), (c), (d) and (e) Only"),
  ["D"], None)

paper.save()
