"""NEET (UG) 2018, code QQ, Biology: upper half (Q91 - Q135 as printed; Biology is Q46 - Q135), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-cqq-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column I", h2="Column II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(34)

q(91, "Cell Cycle and Cell Division", p("The stage during which separation of the paired homologous chromosomes begins is"),
  opts("Pachytene", "Zygotene", "Diakinesis", "Diplotene"), ["D"], None)

at(35)

q(92, "Cell: The Unit of Life", p("Which of the following is true for nucleolus?"),
  opts("Larger nucleoli are present in dividing cells.", "It is a site for active ribosomal RNA synthesis.",
       "It takes part in spindle formation.", "It is a membrane-bound structure."), ["B"], None)

q(93, "Plant Growth and Development", p("Stomatal movement is <i>not</i> affected by"),
  opts("Temperature", r"\(\mathrm{CO_2}\) concentration", r"\(\mathrm{O_2}\) concentration", "Light"), ["C"], None)

q(94, "Biological Classification", p("Which among the following is <i>not</i> a prokaryote?"),
  opts("<i>Saccharomyces</i>", "<i>Oscillatoria</i>", "<i>Nostoc</i>", "<i>Mycobacterium</i>"), ["A"], None)

q(95, "Photosynthesis in Higher Plants", p("Which of the following is <i>not</i> a product of light reaction of photosynthesis?"),
  opts("ATP", "Oxygen", "NADPH", "NADH"), ["D"], None)

q(96, "Anatomy of Flowering Plants", p("Stomata in grass leaf are"),
  opts("Dumb-bell shaped", "Barrel shaped", "Rectangular", "Kidney shaped"), ["A"], None)

q(97, "Cell: The Unit of Life", p("The Golgi complex participates in"),
  opts("Fatty acid breakdown", "Activation of amino acid", "Respiration in bacteria", "Formation of secretory vesicles"), ["D"], None)

at(36)

q(98, "Biomolecules", p("The two functional groups characteristic of sugars are"),
  opts("hydroxyl and methyl", "carbonyl and hydroxyl", "carbonyl and phosphate", "carbonyl and methyl"), ["B"], None)

q(99, "Biodiversity and Conservation",
  p("A 'new' variety of rice was patented by a foreign company, though such varieties have been present in India for a long time. This is related to"),
  opts("Co-667", "Basmati", "Lerma Rojo", "Sharbati Sonora"), ["B"], None)

q(100, "Molecular Basis of Inheritance", p("Select the <i>correct</i> match :"),
  opts("Ribozyme - Nucleic acid", "G. Mendel - Transformation", "T.H. Morgan - Transduction",
       r"\(\mathrm{F_2}\) x Recessive parent - Dihybrid cross"),
  ["A"], p("Ribozyme is RNA enzyme that is nucleic acid"))

q(101, "Biotechnology: Principles and Processes",
  p("Which of the following is commonly used as a vector for introducing a DNA fragment in human lymphocytes?"),
  opts("Retrovirus", "pBR322", r"\(\lambda\) phage", "Ti plasmid"), ["A"], None)

at(37)

q(102, "Biotechnology and its Applications",
  p("In India, the organisation responsible for assessing the safety of introducing genetically modified organisms for public use is"),
  opts("Indian Council of Medical Research (ICMR)", "Genetic Engineering Appraisal Committee (GEAC)",
       "Research Committee on Genetic Manipulation (RCGM)", "Council for Scientific and Industrial Research (CSIR)"),
  ["B"], None)

q(103, "Biotechnology: Principles and Processes", p("The correct order of steps in Polymerase Chain Reaction (PCR) is"),
  opts("Extension, Denaturation, Annealing", "Denaturation, annealing, extension", "Denaturation, Extension, Annealing",
       "Annealing, Extension, Denaturation"), ["B"], None)

q(104, "Biotechnology and its Applications",
  p("Use of bioresources by multinational companies and organisations without authorisation from the concerned country and its people is called"),
  opts("Bio-infringement", "Bioexploitation", "Biodegradation", "Biopiracy"), ["D"], None)

q(105, "Sexual Reproduction in Flowering Plants", p("Winged pollen grains are present in"),
  opts("Mustard", "<i>Pinus</i>", "Mango", "<i>Cycas</i>"), ["B"],
  p("Yellow coloured winged pollen grains are found in <i>Pinus</i> that is called sulphur shower"))

at(38)

q(106, "Biological Classification", p("After karyogamy followed by meiosis, spores are produced exogenously in"),
  opts("<i>Neurospora</i>", "<i>Saccharomyces</i>", "<i>Agaricus</i>", "<i>Alternaria</i>"), ["C"],
  p("In members of Basidiomycetes like <i>Agaricus</i> basidiospores are exogenously formed on basidia after meiosis"))

q(107, "Plant Kingdom", p("Which one is <b><i>wrongly</i></b> matched ?"),
  opts("Uniflagellate gametes - <i>Polysiphonia</i>", "Unicellular organism - <i>Chlorella</i>",
       "Gemmacups - <i>Marchantia</i>", "Biflagellate zoospores - Brown algae"), ["A"],
  p("In <i>Polysiphonia</i>, motile stage (presence of flagella) is absent in any part of life cycle"))

q(108, "The Living World",
  p("Match the items given in Column I with those in Column II and select the <i>correct</i> option given below :",
    table([("a. Herbarium", "i. It is a place having a collection of preserved plants and animals."),
           ("b. Key", "ii. A list that enumerates methodically all the species found in an area with brief description aiding identification."),
           ("c. Museum", "iii. Is a place where dried and pressed plant specimens mounted on sheets are kept."),
           ("d. Catalogue", "iv. A booklet containing a list of characters and their alternates which are helpful in identification of various taxa")])),
  opts("a-i, b-iv, c-iii, d-ii", "a-iii, b-iv, c-i, d-ii", "a-ii, b-iv, c-iii, d-i", "a-iii, b-ii, c-i, d-iv"), ["B"], None)

at(39)

q(109, "Respiration in Plants", p(r"What is the role of \(\mathrm{NAD^+}\) in cellular respiration ?"),
  opts("It functions as an enzyme.", "It is the final electron acceptor for anaerobic respiration.",
       "It is a nucleotide source for ATP synthesis.", "It functions as an electron carrier."), ["D"], None)

q(110, "Photosynthesis in Higher Plants", p("Oxygen is <b><i>not</i></b> produced during photosynthesis by"),
  opts("Green sulphur bacteria", "<i>Chara</i>", "<i>Cycas</i>", "<i>Nostoc</i>"), ["A"],
  p("In green sulphur bacteria, photolysis of water is absent along with absence of PSII, therefore oxygen will not be released"))

at(40)

q(111, "Sexual Reproduction in Flowering Plants", p("Double fertilization is"),
  opts("Fusion of two male gametes of a pollen tube with two different eggs", "Syngamy and triple fusion",
       "Fusion of two male gametes with one egg", "Fusion of one male gamete with two polar nuclei"), ["B"], None)

q(112, "Plant Growth and Development", p("In which of the following forms is iron absorbed by plants?"),
  opts("Ferric", "Both ferric and ferrous", "Free element", "Ferrous"), ["A"], None)

q(113, "Plant Growth and Development", p("Which of the following elements is responsible for maintaining turgor in cells?"),
  opts("Magnesium", "Calcium", "Potassium", "Sodium"), ["C"], None)

q(114, "Organisms and Populations",
  p("Which one of the following plants shows a very close relationship with a species of moth, where none of the two can complete its life cycle without the other?"),
  opts("<i>Hydrilla</i>", "<i>Viola</i>", "Banana", "<i>Yucca</i>"), ["D"],
  p("In <i>Yucca</i> the pollination is performed by a moth <i>Pronuba yuccasella</i>. It is an example of mutualism."))

q(115, "Sexual Reproduction in Flowering Plants",
  p("Pollen grains can be stored for several years in liquid nitrogen having a temperature of"),
  opts(r"\(-120^\circ\mathrm{C}\)", r"\(-160^\circ\mathrm{C}\)", r"\(-196^\circ\mathrm{C}\)", r"\(-80^\circ\mathrm{C}\)"), ["C"], None)

at(41)

q(116, "Organisms and Populations", p("Niche is"),
  opts("all the biological factors in the organism's environment", "the functional role played by the organism where it lives",
       "the range of temperature that the organism needs to live", "the physical space where an organism lives"), ["B"], None)

q(117, "Biodiversity and Conservation", p("Which of the following is a secondary pollutant?"),
  opts(r"\(\mathrm{CO}\)", r"\(\mathrm{O_3}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{CO_2}\)"), ["B"], None)

q(118, "Biodiversity and Conservation", p("World Ozone Day is celebrated on"),
  opts(r"5<sup>th</sup> June", r"22<sup>nd</sup> April", r"16<sup>th</sup> September", r"21<sup>st</sup> April"), ["C"], None)

q(119, "Biodiversity and Conservation",
  p("In stratosphere, which of the following elements acts as a catalyst in degradation of ozone and release of molecular oxygen ?"),
  opts("Carbon", "Oxygen", "Fe", "Cl"), ["D"], None)

at(42)

q(120, "Ecosystem",
  p("What type of ecological pyramid would be obtained with the following data?",
    "Secondary consumer : 120 g", "Primary consumer : 60 g", "Primary producer : 10 g"),
  opts("Inverted pyramid of biomass", "Upright pyramid of biomass", "Upright pyramid of numbers", "Pyramid of energy"), ["A"],
  p("It is an example of pyramid of biomass in pond ecosystem in which the biomass of primary producers (phytoplanktons) is lower (10 g). "
    "Small fishes 120 g, zooplanktons 60 g, phytoplanktons 10 g."))

q(121, "Organisms and Populations", p("Natality refers to"),
  opts("Death rate", "Number of individuals entering a habitat", "Number of individuals leaving the habitat", "Birth rate"), ["D"], None)

q(122, "Sexual Reproduction in Flowering Plants", p("Which of the following has proved helpful in preserving pollen as fossils?"),
  opts("Pollenkitt", "Sporopollenin", "Oil content", "Cellulosic intine"), ["B"], None)

q(123, "Principles of Inheritance and Variation", p("Which of the following pairs is wrongly matched ?"),
  opts("Starch synthesis in pea : Multiple alleles", "T.H. Morgan : Linkage", "XO type sex Determination : Grasshopper",
       "ABO blood grouping : Co-dominance"), ["A"], None)

at(43)

q(124, "Molecular Basis of Inheritance", p("Select the <b>correct</b> match:"),
  opts("Alec Jeffreys - <i>Streptococcus pneumoniae</i>", "Francois Jacob and Jacques Monod - <i>Lac</i> operon",
       "Matthew Meselson and F. Stahl - <i>Pisum sativum</i>", "Alfred Hershey and Martha Chase - TMV"), ["B"], None)

q(125, "Sexual Reproduction in Flowering Plants", p("Which of the following flowers only once in its life-time?"),
  opts("Bamboo species", "Papaya", "Mango", "Jackfruit"), ["A"], None)

q(126, "Principles of Inheritance and Variation", p("Select the <b>correct</b> statement :"),
  opts('Franklin Stahl coined the term "linkage".', "Transduction was discovered by S. Altman.",
       "Spliceosomes take part in translation.", "Punnett square was developed by a British scientist."), ["D"], None)

q(127, "Sexual Reproduction in Flowering Plants", p("Offsets are produced by"),
  opts("Meiotic divisions", "Parthenogenesis", "Parthenocarpy", "Mitotic division"), ["D"], None)

at(44)

q(128, "Molecular Basis of Inheritance", p("The experimental proof for semiconservative replication of DNA was first shown in a"),
  opts("Fungus", "Virus", "Plant", "Bacterium"), ["D"], None)

q(129, "Biological Classification", p("Select the <b>wrong</b> statement:"),
  opts("Cell wall is present in members of Fungi and Plantae.",
       "Mitochondria are the powerhouse of the cell in all kingdoms except Monera.",
       "Pseudopodia are locomotory and feeding structures in Sporozoans.", "Mushrooms belong to Basidiomycetes."), ["C"],
  p("Pseudopodia are absent in sporozoans"))

q(130, "Anatomy of Flowering Plants", p("Casparian strips occur in"),
  opts("Epidermis", "Endodermis", "Cortex", "Pericycle"), ["B"],
  p("Casparian strips are found at radial and tangential walls of endodermis. They contain suberin."))

q(131, "Plant Kingdom", p("Which of the following statements is <b><i>correct?</i></b>"),
  opts("Ovules are not enclosed by ovary wall in gymnosperms.", "Stems are usually unbranched in both <i>Cycas</i> and <i>Cedrus</i>.",
       "Horsetails are gymnosperms.", "<i>Selaginella</i> is heterosporous, while <i>Salvinia</i> is homosporous"), ["A"],
  p("Gymnosperms are naked because ovules are not enclosed by ovary. <i>Cycas</i> has unbranched stem while <i>Cedrus</i> has branched stem, "
    "horsetail is a pteridophyte, <i>Salvinia</i> is also heterosporous as <i>Selaginella</i>."))

at(45)

q(132, "Morphology of Flowering Plants", p("Pneumatophores occur in"),
  opts("Halophytes", "Submerged hydrophytes", "Carnivorous plants", "Free-floating hydrophytes"), ["A"], None)

q(133, "Morphology of Flowering Plants", p("Sweet potato is a modified"),
  opts("Stem", "Rhizome", "Tap root", "Adventitious root"), ["D"], None)

q(134, "Anatomy of Flowering Plants", p("Secondary xylem and phloem in dicot stem are produced by"),
  opts("Apical meristems", "Axillary meristems", "Phellogen", "Vascular cambium"), ["D"], None)

q(135, "Anatomy of Flowering Plants", p("Plants having little or no secondary growth are"),
  opts("Grasses", "Cycads", "Conifers", "Deciduous angiosperms"), ["A"], None)

paper.save()
