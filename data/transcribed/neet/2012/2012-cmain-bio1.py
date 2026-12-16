"""AIPMT 2012 Mains (13 May 2012), code A, Biology Q61 - Q90, from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cmain-bio1")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(61, "Biological Classification",
  p("How many organisms in the list given below are autotrophs ?",
    "<i>Lactobacillus, Nostoc, Chara, Nitrosomonas, Nitrobacter, Streptomyces, Sacharomyces, Trypanosoma, Porphyra, Wolfia</i>"),
  opts("Four", "Five", "Six", "Three"), ["C"],
  p("Nostoc, chara, porphyra and wolfia are Photoautotrophs while nitrosomonas and nitrobacter are chemoautotrophs."))

q(62, "Plant Kingdom",
  p("Read the following five statements (A - E) and answer as asked next to them.",
    "(A) In <i>Equisetum</i> the female gametophyte is retained on the parent sporophyte.",
    "(B) In <i>Ginkgo</i> male gametophyte is not independent.",
    "(C) The sporophyte in <i>Riccia is</i> more developed than that in <i>Polytrichum.</i>",
    "(D) Sexual reproduction in <i>Volvox</i> is isogamous.",
    "(E) The spores of slime molds lack cell walls.",
    "How many of the above statements are correct ?"),
  opts("Two", "Three", "Four", "One"), ["D"],
  p("<b>Equisetum -</b> Pteridophytes - Free living gametophyte - Prothallus",
    "<b>Riccia -</b> It is liverwort in which simplest sporophyte consists of capsule only while polytrichum is moss in which sporophyte consists of foot seta &amp; capsule.",
    "<b>Volvox -</b> oogamy is present",
    "<b>Slime moulds -</b> Spores bear cell wall."))

q(63, "Plant Kingdom", p("Which one of the following pairs is wrongly matched ?"),
  opts("Ginkgo - Archegonia", "Salvinia - Prothallus", "Viroids - RNA", "Mustard - Synergids"), ["B"], None)

q(64, "Biological Classification",
  p("In the five-kingdom classification, <i>Chlamydomonas</i> and <i>Chlorella</i> have been included in :"),
  opts("Protista", "Algae", "Plantae", "Monera"), ["A"],
  p("Chlamydomonas &amp; chlorella have been mentioned in algae in kingdom protista"))

q(65, "Biomolecules", p("For its activity, carboxypeptidase requires :"),
  opts("Zinc", "Iron", "Niacin", "Copper"), ["A"], p("Zinc is a cofactor for carboxypeptidases"))

q(66, "Cell: The Unit of Life", p("Which one of the following structures is an organelle within an organelle ?"),
  opts("Ribosome", "Peroxisome", "ER", "Mesosome"), ["A"],
  p("Ribosome is present is some cell organelles like mitochondria"))

q(67, "Molecular Basis of Inheritance", p("Which one of the following is a wrong statement regarding mutations ?"),
  opts("Deletion and insertion of base pairs cause frame-shift mutations", "Cancer cells commonly show chromosomal aberrations",
       "UV and Gamma rays are mutagens", "Change in a single base pair of DNA does not cause mutation"), ["D"],
  p("Change in single base pair of DNA is also a type of mutations called point mutations"))

q(68, "Principles of Inheritance and Variation", p("A test cross is carried out to :"),
  opts(r"determine the genotype of a plant at F\(_2\).", "predict whether two traits are linked.",
       "assess the number of alleles of a gene.", "determine whether two species or varieties will breed successfully."), ["A"],
  p(r"Testcross - It takes place between F\(_1\) - Generation and recessive parent &amp; it is useful to check the homozygous or heterozygous condition."))

at(23)

q(69, "Molecular Basis of Inheritance",
  p("Read the following four statements (A-D):",
    "(A) In transcription, adenosine pairs with uracil.",
    "(B) Regulation of <i>lac</i> operon by repressor is referred to as positive regulation.",
    "(C) The human genome has approximately 50,000 genes.",
    "(D) Haemophilia is a sex-linked recessive disease.",
    "How many of the above statements are right ?"),
  opts("Two", "Three", "Four", "One"), ["A"],
  p("Regulation of lac operon by repressor is referred as negative regulation.", "Human genome has approximately 30000 genes."))

q(70, "Morphology of Flowering Plants",
  p("Which one of the following organisms is correctly matched with its three characteristics ?"),
  opts(r"Pea : C\(_3\) pathway, Endospermic seed, Vexillary aestivation", "Tomato : Twisted aestivation, Axile placentation, Berry",
       "Onion : Bulb, Imbricate aestivation, Axile placentation", r"Maize : C\(_3\) pathway, Closed vascular bundles, Scutellum"), ["C"],
  p("Onion - Bulb - Underground stem -Inbricate aestivation -Axile placentation - Member of Liliaceae."))

q(71, "Morphology of Flowering Plants",
  p("How many plants in the list given below have marginal placentation ?",
    "Mustard, Gram, Tulip, Asparagus, Arhar, Sun hemp, Chilli, Colchicine, Onion, Moong, Pea, Tobacco, Lupin"),
  opts("Four", "Five", "Six", "Three"), ["C"],
  p("Gram, Arhar, Sunhemp, Moong, Pea &amp; Lupin belongs to Fabaceae family that bears marginal placentation."))

q(72, "Photosynthesis in Higher Plants",
  p("Read the following four statements (A-D):",
    "(A) Both, photophosphorylation and oxidative phosphorylation involve uphill transport of protons across the membrane.",
    "(B) In dicot stems, a new cambium originates from cells of pericycle at the time of secondary growth.",
    "(C) Stamens in flowers of Gloriosa and <i>Petunia</i> are polyandrous.",
    "(D) Symbiotic nitrogen-fixers occur in free-living state also in soil.",
    "How many of the above statements are right ?"),
  opts("Two", "Three", "Four", "One"), ["A"], None)

q(73, "Plant Growth and Development",
  p("Through their effect on plant growth regulators, what do the temperature and light control in the plants ?"),
  opts("Apical dominance", "Flowering", "Closure of stomata", "Fruit elongation"), ["B"],
  p("Flowering is induced by light temperature"))

q(74, "Plant Growth and Development", p("Which one of the following generally acts as an antagonist to gibberellins ?"),
  opts("Zeatin", "Ethylene", "ABA", "IAA"), ["C"], p("Gibberellins &amp; ABA are antagonistic with each other."))

q(75, "Anatomy of Flowering Plants", p("As compared to a dicot root, a monocot root has :"),
  opts("More abundant secondary xylem", "Many xylem bundles", "Inconspicuous annual rings", "Relatively thicker periderm"), ["B"],
  p("Monocot root - Xylem is polyarch (more than 6)"))

q(76, "Plant Growth and Development", p("For its action, nitrogenase requires :"),
  opts("High input of energy", "Light", r"Mn\(^{2+}\)", "Super oxygen radicals"), ["A"],
  p("Nitrogenase require high input of energy &amp; anaerobic condition."))

q(77, "Plant Growth and Development", p("Vernalisation stimulates flowering in :"),
  opts("Zamikand", "Turmeric", "Carrot", "Ginger"), ["C"], None)

at(24)

q(78, "Sexual Reproduction in Flowering Plants", p("What is the function of germ pore ?"),
  opts("Emergence of radicle", "Absorption of water for seed germination", "Initiation of pollen tube", "Release of male gametes"), ["C"], None)

q(79, "Sexual Reproduction in Flowering Plants", p("Which one of the following statements is wrong ?"),
  opts("When pollen is shed at two-celled stage, double fertilization does not take place.",
       "Vegetative cell is larger than generative cell.", "Pollen grains in some plants remain viable for months.",
       "Intine is made up of cellulose and pectin."), ["A"],
  p("In more than 60% angiospermic plants. Pollen grains release in 2-celled stage."))

q(80, "Sexual Reproduction in Flowering Plants", p("Plants with ovaries having only one or a few ovules, are generally pollinated by :"),
  opts("Bees", "Butterflies", "Birds", "Wind"), ["D"],
  p("Wind pollinated flowers have generally single ovule in each ovary."))

q(81, "Biodiversity and Conservation", p("Sacred groves are specially useful in :"),
  opts("generating environmental awareness", "preventing soil erosion", "year-round flow of water in rivers",
       "conserving rare and threatened species"), ["D"],
  p("Sacred groves are important to conserve rare and threatened species"))

q(82, "Ecosystem", p("The rate of formation of new organic matter by rabbit in a grassland, is called :"),
  opts("Net productivity", "Secondary productivity", "Net primary productivity", "Gross primary productivity"), ["B"],
  p("The productivity at consumer level is called secondary productivity &amp; Rabbit is consumer."))

q(83, "Organisms and Populations", p("<i>Cuscuta</i> is an example of :"),
  opts("Ectoparasitism", "Brood parasitism", "Predation", "Endoparasitism"), ["A"],
  p("Cuscuta is found on outer side of the host and are total stem parasite."))

q(84, "Ecosystem", p("The second stage of hydrosere is occupied by plants like :"),
  opts("<i>Azolla</i>", "<i>Typha</i>", "<i>Salix</i>", "<i>Vallisneria</i>"), ["D"],
  p("Second stage of Hydrosere is submerged stage that is represented by Vallisnaria."))

q(85, "Biotechnology and its Applications", p("Green revolution in India occurred during :"),
  opts("1960's", "1970's", "1980's", "1950's"), ["A"], p("Green revolution in india occured in 1960's"))

q(86, "Microbes in Human Welfare", p("In gobar gas, the maximum amount is that of :"),
  opts("Butane", "Methane", "Propane", "Carbon dioxide"), ["B"],
  p("In gobar gas the maximum amount of methane is produced by methanogenic bacteria."))

q(87, "Human Health and Disease",
  p("Read the following four statements (A-D):",
    "(A) Colostrum is recommended for the new born because it is rich in antigens.",
    "(B) Chikengunya is caused by a Gram negative bacterium.",
    "(C) Tissue culture has proved useful in obtaining virus-free plants.",
    "(D) Beer is manufactured by distillation of fermented grape juice.",
    "How many of the above statements are wrong ?"),
  opts("Two", "Three", "Four", "One"), ["A"],
  p("Colostrum is recommended for the new born because it is rich in antibodies.", "(B) Chikengunya is caused by a virus."))

at(25)

q(88, "Biotechnology and its Applications",
  p("Tobacco plants resistant to a nematode have been developed by the introduction of DNA that produced (in the host cells)."),
  opts("both sense and anti-sense RNA", "a particular hormone", "an antifeedant", "a toxic protein"), ["A"],
  p("RNA interference technique, sense &amp; Antisense RNA fused to form DS RNA that silent the expression of m-RNA of nematode."))

q(89, "Biotechnology: Principles and Processes", p("Biolistics (gene-gun) is suitable for :"),
  opts("Disarming pathogen vectors", "Transformation of plant cells", "Constructing recombinant DNA by joining with vectors", "DNA finger printing"), ["C"],
  p("Biolistic - it is direct gene transferred method for constructing recombinant DNA."))

q(90, "Biotechnology: Principles and Processes", p("In genetic engineering, the antibiotics are used :"),
  opts("as selectable markers", "to select healthy vectors", "as sequences from where replication starts",
       "to keep the cultures free of infection"), ["A"], None)

paper.save()
