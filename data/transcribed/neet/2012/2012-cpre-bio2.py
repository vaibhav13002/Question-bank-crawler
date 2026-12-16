"""AIPMT 2012 Preliminary (1 Apr 2012, code D), Biology Q101 - Q150 as printed, from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cpre-bio2")
_q, img, at = paper.q, paper.img, paper.at

KEY_D = {101: "3", 102: "1", 103: "4", 104: "1", 105: "1", 106: "4", 107: "4", 108: "2", 109: "3", 110: "3", 111: "4",
         112: "2", 113: "4", 114: "3", 115: "2", 116: "1", 117: "4", 118: "3", 119: "2", 120: "1", 121: "3", 122: "4",
         123: "4", 124: "4", 125: "4", 126: "2", 127: "4", 128: "2", 129: "1", 130: "1", 131: "1", 132: "2", 133: "1",
         134: "1", 135: "4", 136: "2", 137: "2", 138: "1", 139: "1", 140: "3 or 4", 141: "3", 142: "2", 143: "1",
         144: "2", 145: "1", 146: "4", 147: "1", 148: "1", 149: "4", 150: "3"}


def q(no, chapter, question, options, answer, solution, **kw):
    got = "ABCD".index(answer[0]) + 1
    k = KEY_D[no]
    if k != str(got):
        kw["note"] = ("Answer: the printed solution gives (%d), the Resonance code D key gives (%s); (%d) is correct on the content of "
                      "this booklet's question (the key's positions do not match the questions as printed here)." % (got, k, got))
        if no == 140:
            kw["note"] = ("Answer: the printed solution gives (4), the key gives (3 or 4); (4) gold or tungsten is the standard "
                          "gene-gun micro-carrier pair, so (4) is kept.")
    _q(no, chapter, question, options, answer, solution, **kw)


def table(rows, h1, h2):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(33)

q(101, "Biodiversity and Conservation", p("Which one of the following areas in India, is a hotspot of biodiversity"),
  opts("Eastern Ghats", "Gangetic Plain", "Sunderbans", "Western Ghats"), ["D"],
  "Three hotspots in India: Western Ghats and Sri Lanka, Indo-Burma, Himalayan regions.")

q(102, "Plant Kingdom", p("Which one of the following is a correct statement"),
  opts("Pteridophyte gametophyte has a protonemal and leafy stage", "In gymnosperms female gametophyte is free-living",
       "Antheridiophores and archegoniophores are present in pteridophytes.",
       "Origin of seed habit can be traced in pteridophytes"), ["D"],
  p("(1) Moss of Bryophytes bears protonemal and leafy stage", "(2) Gymnosperm female gametophyte is not free living",
    "(3) They are present in Marchantia of Bryophyte", "(4) Origin of seed habit started in Selaginella"))

q(103, "Cell: The Unit of Life", p("Which one of the following does not differ in <i>E. coli</i> and <i>Chlamydomonas</i>"),
  opts("Ribosomes", "Chromosomal Organization", "Cell wall", "Cell membrane"), ["D"], None)

q(104, "Biological Classification", p("The cyanobacteria are also referred to as"),
  opts("protists", "golden algae", "slime moulds", "blue green algae"), ["D"], None)

q(105, "Reproductive Health", p("The test-tube Baby Programme employs which one of the following techniques"),
  opts("Intra cytoplasmic sperm injection (ICSI)", "Intra uterine insemination (IUI)", "Gamete intra fallopian transfer (GIFT)",
       "Zygote intra fallopian transfer (ZIFT)"), ["D"], None)

q(106, "Biotechnology and its Applications", p("Which one of the following is a case of wrong matching"),
  opts("Somatic hybridization - Fusion of two diverse cells", "Vector DNA - Site for t-RNA synthesis.",
       "Micropropagation - In vitro production of plants in large numbers.",
       "Callus - Unorganised mass of cell produced in tissue culture"), ["B"], None)

q(107, "The Living World", p("The highest number of species in the world is represented by"),
  opts("Fungi", "Mosses", "Algae", "Lichens"), ["A"], None)

at(34)

q(108, "Human Health and Disease",
  p("In which one of the following options the two examples are <b>correctly</b> matched with their particular type of immunity"),
  opts("Polymorphonuclear leukocytes and monocytes - Cellular barriers",
       "Anti-tetanus and anti-snake bite injection - Active immunity",
       "Saliva in mouth and Tears in eyes - Physical barriers",
       "Mucus coating of epithelium lining the urinogenital tract and the HCl in stomach - Physiological barriers"), ["A"],
  "Neutrophils and monocytes are example of cellular barrier providing innate immunity.")

q(109, "Plant Growth and Development", p("Which one of the following is <b>wrong</b> statement"),
  opts("<i>Anabaena</i> and <i>Nostoc</i> are capable of fixing nitrogen in free living state also.",
       "Root nodule forming nitrogen fixers live as aerobes under free-living conditions.",
       "Phosphorus is a constituent of cell membranes, certain nucleic acids and cell proteins.",
       "<i>Nitrosomonas</i> and <i>Nitrobacter</i> are chemoautotrophs."), ["C"], None)

q(110, "Structural Organisation in Animals", p("Anxiety and eating spicy food together in an otherwise normal human, may lead to"),
  opts("Indigestion", "Jaundice", "Diarrhoea", "Vomiting"), ["A"],
  "Anxiety and eating spicy food together in a normal healthy man can lead to indigestion which is difficulty in digestion.")

q(111, "Human Reproduction", p("The Leydig cells found in the human body are the secretory source of"),
  opts("Progesterone", "intestinal mucus", "glucagon", "androgens"), ["D"], None)

q(112, "Body Fluids and Circulation", p("Compared to those of humans, the erythrocytes in frog are"),
  opts("Without nucleus but with haemoglobin", "nucleated and with haemoglobin", "very much smaller and fewer",
       "nucleated and without haemoglobin."), ["B"], None)

at(35)

q(113, "Animal Kingdom",
  p("In which one of the following the genus name, its two characters and its phylum are not correctly matched, whereas the remaining three are correct"),
  opts("<i>Pila</i> - (a) Body Segmented, (b) Mouth with Radula - Mollusca",
       "<i>Asterias</i> - (a) Spiny Skinned, (b) Water vascular system - Echinodermata",
       "<i>Sycon</i> - (a) Pore bearing, (b) Canal system - Porifera",
       "<i>Periplaneta</i> - (a) Jointed appendages, (b) Chitinous exoskeleton - Arthropoda"), ["A"], None)

q(114, "Cell: The Unit of Life", p("What is true about ribosomes"),
  opts("The prokaryotic ribosomes are 80S, where \"S\" stands for sedimentation coefficient",
       "These are composed of ribonucleic acid and proteins", "These are found only in eukaryotic cells",
       "These are self-splicing introns of some RNAs."), ["B"], "Ribosomes are composed of r-RNA and proteins.")

q(115, "Human Health and Disease", p("Cirrhosis of liver is caused by the chronic intake of"),
  opts("Opium", "Alcohol", "Tobacco (Chewing)", "Cocaine"), ["B"],
  "Long term intake of alcohol causes damage to liver which is known as cirrhosis of liver.")

q(116, "Biotechnology: Principles and Processes", p("Which one is a <b>true</b> statement regarding DNA polymerase used in PCR"),
  opts("It is used to ligate introduced DNA in recipient cell", "It serves as a selectable marker",
       "It is isolated from a virus", "It remains active at high temperature"), ["D"], None)

q(117, "Biological Classification", p("Which statement is <b>wrong</b> for viruses"),
  opts("All are parasites", "All of them have helical symmetry", "They have ability to synthesize nucleic acids and proteins",
       "Antibiotics have no effect on them"), ["B"], None)

at(36)

q(118, "Morphology of Flowering Plants", p("Which one of the following is <b>correctly</b> matched"),
  opts("Onion - Bulb", "Ginger - Sucker", "<i>Chlamydomonas</i> - Conidia", "Yeast - Zoospores"), ["A"],
  "Onion - bulb (underground stem), Ginger - rhizome, <i>Chlamydomonas</i> - zoospore.")

q(119, "Morphology of Flowering Plants",
  p("How many plants in the list given below have composite fruits that develop from an inflorescence",
    "Walnut, poppy, radish, fig, pineapple, apple, tomato, mulberry"),
  opts("Four", "Five", "Two", "Three"), ["D"],
  "Fig - developed by hypanthodium inflorescence; pineapple - developed by spike inflorescence; mulberry - developed by catkin inflorescence.")

q(120, "Biomolecules",
  p(img(120, 36, (230, 635, 470, 810), "pentose sugar ring with HOCH2, two OH groups and a blank component X attached to carbon 1"),
    "Given above is the diagrammatic representation of one of the categories of small molecular weight organic compounds in the living tissues. "
    "Identify the <b>category</b> shown and the one blank component \"X\" in it.")
  + table([("Cholesterol", "Guanin"), ("Amino acid", "NH<sub>2</sub>"), ("Nucleotide", "Adenine"), ("Nucleoside", "Uracil")],
          "Category", "Component"),
  opts("Cholesterol, Guanin", "Amino acid, NH<sub>2</sub>", "Nucleotide, Adenine", "Nucleoside, Uracil"), ["D"], None)

q(121, "Microbes in Human Welfare",
  p("Which one of the following microbes forms symbiotic association with plants and helps them in their nutrition"),
  opts("<i>Azotobacter</i>", "<i>Aspergillus</i>", "<i>Glomus</i>", "<i>Trichoderma</i>"), ["C"],
  "Glomus is endomycorrhiza that helps in absorption of nutrition specially phosphorus from soil.")

q(122, "Evolution",
  p("The extinct human who lived 1,00,000 to 40,000 years ago, in Europe, Asia and parts of Africa, with short stature, heavy eyebrows, "
    "retreating fore heads, large jaws with heavy teeth, stocky bodies, a lumbering gait and stooped posture was"),
  opts("<i>Homo habilis</i>", "Neanderthal human", "Cro-magnan humans", "<i>Ramapithecus</i>"), ["B"], None)

at(37)

q(123, "Molecular Basis of Inheritance",
  p("If one strand of DNA has the nitrogenous base sequence at ATCTG, what would be the complementary RNA strand sequence"),
  opts("TTAGU", "UAGAC", "AACTG", "ATCGU"), ["B"], "Sequence of DNA is ATCTG while sequence of m-RNA will be UAGAC.")

q(124, "Chemical Coordination and Integration",
  p("Which one of the following pairs of hormones are the examples of those that can easily pass through the cell membrane of the "
    "target cell and bind to a receptor inside it (Mostly in the nucleus)"),
  opts("Insulin, glucagon", "Thyroxin, insulin", "Somatostatin, oxytocin", "Cortisol, testosterone"), ["D"],
  "Cortisol and testosterone are steroid group of hormones which bind to intracellular receptor.")

q(125, "Biological Classification", p("Nuclear membrane is absent in"),
  opts("<i>Penicillium</i>", "<i>Agaricus</i>", "<i>Volvox</i>", "<i>Nostoc</i>"), ["D"],
  "<i>Nostoc</i> is a prokaryote while the others are eukaryotes.")

q(126, "Biomolecules", p("Which one is the most abundant protein in the animal world"),
  opts("Trypsin", "Hemoglobin", "Collagen", "Insulin"), ["C"], None)

q(127, "Plant Kingdom", p("Which one of the following is common to multicellular fungi, filamentous algae and protonema of mosses"),
  opts("Diplontic life cycle", "Members of kingdom plantae", "Mode of Nutrition", "Multiplication by fragmentation"), ["D"], None)

q(128, "Biological Classification",
  p("Which one single organism or the pair of organisms is <b>correctly</b> assigned to its or their named taxonomic group"),
  opts("<i>Paramecium</i> and <i>Plasmodium</i> belong to the same kingdom as that of <i>Penicillium</i>",
       "Lichen is a composite organism formed from the symbiotic association of an algae and a protozoan",
       "yeast used in making bread and beer is a fungus", "<i>Nostoc</i> and <i>Anabaena</i> are examples of protista"), ["C"],
  "<i>Saccharomyces cerevisiae</i> is a yeast used in making bread (Baker's yeast) and commercial production of ethanol.")

q(129, "Sexual Reproduction in Flowering Plants", p("Even in absence of pollinating agents seed setting is assured in"),
  opts("<i>Commelina</i>", "<i>Zostera</i>", "<i>Salvia</i>", "Fig"), ["A"], None)

at(38)

q(130, "Microbes in Human Welfare", p("Yeast is used in the production of"),
  opts("Citric acid and lactic acid", "Lipase and pectinase", "Bread and beer", "Cheese and butter"), ["C"], None)

q(131, "Biomolecules",
  p("Which one out of A-D given below correctly represents the structural formula of the basic amino acid"),
  opts(img(131, 38, (478, 354, 600, 650), "amino alcohol: CH2OH-CH2-CH2-CH2-NH2 chain with no carboxyl group"),
       img(131, 38, (604, 354, 753, 650), "amino acid with a four-carbon side chain ending in NH2"),
       img(131, 38, (174, 354, 314, 650), "amino acid with a side chain ending in COOH"),
       img(131, 38, (319, 354, 475, 650), "amino acid with a CH2OH side chain")), ["B"], None)

q(132, "Ecosystem", p("The upright pyramid of number is absent in"),
  opts("Pond", "Forest", "Lake", "Grassland"), ["B"], None)

q(133, "Chemical Coordination and Integration", p("What is correct to say about the hormone action in humans"),
  opts("Glucagon is secreted by \\(\\beta\\)-cells of Islets of Langerhans and stimulates glycogenolysis",
       "Secretion of thymosins is stimulated with aging",
       "In females FSH first binds with specific receptors on ovarian cell membrane",
       "FSH stimulates the secretion of estrogen and progesterone"), ["C"], None)

q(134, "Anatomy of Flowering Plants", p("Closed vascular bundles lack"),
  opts("Ground tissue", "conjunctive tissue", "Cambium", "Pith"), ["C"],
  "In closed vascular bundle cambium is absent between xylem and phloem.")

at(39)

q(135, "Breathing and Exchange of Gases", p("Which one of the following is the correct statement for respiration in human"),
  opts("Cigarette smoking may lead of inflammation of bronchi",
       "Neural signals from pneumotaxic centre in pons region of brain can increase the duration of inspiration",
       "Workers in grinding and stone-breaking industries may suffer from lung fibrosis",
       "About 90% of carbon dioxide (CO<sub>2</sub>) is carried by haemoglobin as carbamino haemoglobin"), ["C"], None)

q(136, "Molecular Basis of Inheritance", p("Removal of introns and joining of exons in a defined order during transcription is called :"),
  opts("Looping", "Inducing", "Slicing", "Splicing"), ["D"],
  "Spliceosomes cut introns from hn-RNA and exons are joined by RNA ligase. It is called splicing.")

q(137, "Principles of Inheritance and Variation",
  p("F<sub>2</sub> generation in a Mendelian cross showed that both genotypic and phenotypic ratios are same as 1 : 2 : 1. It represents a case of :"),
  opts("Co-dominance", "Dihybrid cross", "Monohybrid cross with complete dominance", "Monohybrid cross with incomplete dominance"),
  ["D"], None)

q(138, "Cell Cycle and Cell Division",
  p("Given below is the representation of a certain event at a particular stage of a type of cell division. Which is this stage ?",
    img(138, 39, (240, 812, 440, 1008), "two chromosomes with crossing over between non-sister chromatids, followed by the exchanged chromosomes")),
  opts("Prophase I during meiosis", "Prophase II during meiosis", "Prophase of Mitosis", "Both prophase and metaphase of mitosis"),
  ["A"], "Diagram first represents crossing over that takes place in pachytene stage of prophase I during meiosis.")

q(139, "Breathing and Exchange of Gases", p("People who have migrated from the planes to an area adjoining Rohtang Pass about six months back :"),
  opts("have more RBCs and their haemoglobin has a lower binding affinity to O<sub>2</sub>.",
       "are not physically fit to play games like football.",
       "suffer from altitude sickness with symptoms like nausea, fatigue, etc.",
       "have the usual RBC count but their haemoglobin has very high binding affinity to O<sub>2</sub>."), ["A"],
  "People going to hilly areas will have polycythemia (more number of RBC in blood) after six months and their Hb has a lower binding affinity to O<sub>2</sub>.")

at(40)

q(140, "Biotechnology: Principles and Processes",
  p("For transformation, micro-particles coated with DNA to be bombarded with gene gun are made up of :"),
  opts("Silver or Platinum", "Platinum or Zinc", "Silicon or Platinum", "Gold or Tungsten"), ["D"], None)

q(141, "Microbes in Human Welfare", p("A nitrogen-fixing microbe associated with <i>Azolla</i> in rice fields is :"),
  opts("<i>Spirulina</i>", "<i>Anabaena</i>", "<i>Frankia</i>", "<i>Tolypothrix</i>"), ["B"],
  "<i>Anabaena azollae</i> is found in symbiotic association in leaves of <i>Azolla</i>.")

q(142, "Locomotion and Movement", p("Select the correct statement regarding the specific disorder of muscular or skeletal system :-"),
  opts("Muscular dystrophy - age related shortening of muscles.",
       "Osteoporosis - decrease in bone mass and higher chance of fractures with advancing age.",
       "Myasthenia gravis - Auto immune disorder which inhibits sliding of myosin filaments",
       "Gout - inflammation of joints due to extra deposition of calcium."), ["B"],
  "Osteoporosis is decrease in bone mass and a common cause of fracture in old people.")

q(143, "Anatomy of Flowering Plants", p("Water containing cavities in vascular bundles are found in :"),
  opts("Sunflower", "Maize", "<i>Cycas</i>", "<i>Pinus</i>"), ["B"], "Stem of maize has water containing cavities in vascular bundles.")

q(144, "Cell: The Unit of Life", p("Select the correct statement from the following regarding cell membrane."),
  opts("Na<sup>+</sup> and K<sup>+</sup> ions move across cell membrane by passive transport",
       "Proteins make up 60 to 70% of the cell membrane.",
       "Lipids are arranged in a bilayer with polar heads towards the inner part.",
       "Fluid mosaic model of cell membrane was proposed by Singer and Nicolson"), ["D"],
  "Fluid mosaic membrane model was proposed by Singer and Nicolson in 1972.")

q(145, "Plant Kingdom", p("Gymnosperms are also called soft wood spermatophytes because they lack :"),
  opts("Cambium", "Phloem fibres", "Thick-walled tracheids", "Xylem fibres"), ["D"], None)

q(146, "Morphology of Flowering Plants", p("The coconut water and the edible part of coconut are equivalent to :"),
  opts("Endosperm", "Endocarp", "Mesocarp", "Embryo"), ["A"], "Liquid endosperm is edible part of coconut.")

q(147, "Morphology of Flowering Plants", p("Vexillary aestivation is characteristic of the family"),
  opts("Fabaceae", "Asteraceae", "Solanaceae", "Brassicaceae"), ["A"], None)

at(41)

q(148, "Microbes in Human Welfare", p("Which one of the following is an example of carrying out biological control of pests/diseases using microbes ?"),
  opts("<i>Trichoderma</i> sp. against certain plant pathogens", "Nucleopolyhedrovirus against white rust in <i>Brassica</i>",
       "Bt-cotton to increase cotton yield", "Lady bird beetle against aphids in mustard"), ["A"], None)

q(149, "Structural Organisation in Animals", p("Select the correct statement from the ones given below with respect to <i>Periplaneta americana</i>."),
  opts("Nervous system located dorsally, consists of segmentally arranged ganglia joined by a pair of longitudinal connectives.",
       "Males bear a pair of short thread like anal styles.",
       "There are 16 very long Malpighian tubules present at the junctions of midgut and hindgut.",
       "Grinding of food is carried out only by the mouth parts."), ["B"], None)

q(150, "Biological Classification", p("Maximum nutritional diversity is found in the group."),
  opts("Fungi", "Animalia", "Monera", "Plantae"), ["C"], None)

paper.save()
