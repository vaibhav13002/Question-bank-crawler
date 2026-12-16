"""Re-AIPMT 2015 (25 Jul 2015, code D), Biology (Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-cre-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column-I", h2="Column-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(14)

q(46, "Evolution", p("Industrial melanism is an example of :"),
  opts("Natural selection", "Mutation", "Neo Lamarckism", "Neo Darwinism"), ["A"], None)

q(47, "Structural Organisation in Animals",
  p("The primary dentition in human differs from permanent dentition in not having one of the following type of teeth :"),
  opts("Premolars", "Molars", "Incisors", "Canine"), ["A"],
  r"Dental formula for milk teeth is \(\frac{2102}{2102}\) so premolars are absent.")

q(48, "Morphology of Flowering Plants",
  p("The wheat grain has an embryo with one, large, shield-shaped cotyledon known as:"),
  opts("Coleorrhiza", "Scutellum", "Coleoptile", "Epiblast"), ["B"], None)

q(49, "Structural Organisation in Animals",
  p("The body cells in cockroach discharge their nitrogenous waste in the haemolymph mainly in the form of :"),
  opts("Potassium urate", "Urea", "Calcium carbonate", "Ammonia"), ["A"], None)

q(50, "Biomolecules", p("Which of the following biomolecules does have phosphodiester bond ?"),
  opts("Monosaccharides in a polysaccharide", "Amino acids in a polypeptide", "Nucleic acids in a nucleotide",
       "Fatty acids in a diglyceride"), ["C"], None)

q(51, "Principles of Inheritance and Variation", p("The term “linkage” was coined by :"),
  opts("T. Boveri", "G. Mendel", "W. Sutton", "T.H. Morgan"), ["D"], None)

at(15)

q(52, "Plant Kingdom", p("Which one is wrong statement ?"),
  opts("<i>Mucor</i> has biflagellate zoospores", "Haploid endosperm is typical feature of gymnosperms",
       "Brown algae have chlorophyll a and c and fucoxanthin",
       "Archegonia are found in Bryophyta, Pteridophyta and Gymnosperms."), ["A"], None)

q(53, "Reproductive Health", p("Ectopic pregnancies are referred to as:"),
  opts("Implantation of embryo at site other than uterus.", "Implantation of defective embryo in the uterus",
       "Pregnancies terminated due to hormonal imbalance.", "Pregnancies with genetic abnormality."), ["A"], None)

q(54, "Ecosystem", p("Most animals that live in deep oceanic waters are :"),
  opts("secondary consumers", "tertiary consumers", "detritivores", "primary consumers"), ["C"], None)

q(55, "Human Health and Disease", p("Which of the following diseases is caused by a protozoan ?"),
  opts("Influenza", "Babesiosis", "Blastomycosis", "Syphilis"), ["B"],
  "Babesiosis is caused by sporozoan protozoon-babesia. In this disease haemoglobinuric fever occur.")

q(56, "Organisms and Populations", p("In which of the following interactions both partners are adversely affected ?"),
  opts("Predation", "Parasitism", "Mutualism", "Competition"), ["D"], None)

at(16)

q(57, "Molecular Basis of Inheritance",
  p("Identify the correct order of organisation of genetic material from largest to smallest :"),
  opts("Genome, chromosome, nucleotide, gene", "Genome, chromosome, gene, nucleotide",
       "Chromosome, genome, nucleotide, gene", "Chromosome, gene, genome, nucleotide"), ["B"], None)

q(58, "Principles of Inheritance and Variation",
  p("A colour blind man marries a woman with normal sight who has no history of colour blindness in her family. "
    "What is the probability of their grandson being colour blind ?"),
  opts("1", "Nil", "0.25", "0.5"), ["C"],
  p("Normal woman (XX) × colourblind man (X<sup>c</sup>Y): all daughters are normal-sighted carriers (XX<sup>c</sup>) and all sons are normal (XY).",
    "The daughters of this couple will have normal eye sight and be carriers; if one of the carrier daughters marries a normal-eyed man (XY), "
    "only 25% of the grandsons will be colourblind."))

at(17)

q(59, "Photosynthesis in Higher Plants", p("Photosynthesis the light-independent reactions take place at :"),
  opts("Photosystem-I", "Photosystem-II", "Stromal matrix", "Thylakoid lumen"), ["C"], None)

q(60, "Ecosystem", p("In which of the following both pairs have correct combination ?"),
  opts("Gaseous nutrient cycle: Carbon and sulphur; Sedimentary nutrient cycle: Nitrogen and Phosphorus",
       "Gaseous nutrient cycle: Nitrogen and sulphur; Sedimentary nutrient cycle: Carbon and Phosphorus",
       "Gaseous nutrient cycle: Sulphur and Phosphorus; Sedimentary nutrient cycle: Carbon and Nitrogen",
       "Gaseous nutrient cycle: Carbon and Nitrogen; Sedimentary nutrient cycle: Sulphur and Phosphorus"),
  ["D"], None)

q(61, "Biotechnology: Principles and Processes", p("The introduction of t-DNA into plants involves :"),
  opts("Altering the pH of the soil, then heat shocking the plants", "Exposing the plants to cold for a brief period",
       "Allowing the plant roots to stand in water", "Infection of the plant by <i>Agrobacterium tumefaciens</i>"), ["D"], None)

at(18)

q(62, "Evolution", p("The wings of a bird and the wings of an insect are :"),
  opts("analogous structures and represent convergent evolution", "phylogenetic structures and represent divergent evolution",
       "homologous structures and represent convergent evolution", "homologous structures and represent divergent evolution"),
  ["A"], None)

q(63, "Plant Growth and Development", p("Root pressure develops due to :"),
  opts("Low osmotic potential in soil", "Passive absorption", "Increase in transpiration", "Active absorption"), ["D"], None)

q(64, "Excretory Products and their Elimination", p("Human urine is usually acidic because :"),
  opts("excreted plasma proteins are acidic", "potassium and sodium exchange generates acidity",
       "hydrogen ions are actively secreted into the filtrate.",
       "the sodium transporter exchanges one hydrogen ion for each sodium ion, in peritubular capillaries."), ["C"], None)

q(65, "Cell: The Unit of Life", p("A protoplast is a cell :"),
  opts("without nucleus", "undergoing division", "without cell wall", "without plasma membrane"), ["C"], None)

at(19)

q(66, "Biodiversity and Conservation", p("The species confined to a particular region and not found elsewhere is termed as :"),
  opts("Alien", "Endemic", "Rare", "Keystone"), ["B"], None)

q(67, "Biological Classification", p("Select the wrong statements :"),
  opts("W.M. Stanley showed that viruses could be crystallized",
       "The term <i>'contagium vivum fluidum'</i> was coined by M.W. Bejerinek",
       "Mosaic disease in tobacco and AIDS in human being are caused by viruses",
       "The viroids were dicovered by D.J. Ivanowski"), ["D"], None)

q(68, "Morphology of Flowering Plants", p("Axile placentation is present in"),
  opts("Lemon", "Pea", "Argemaone", "Dianthus"), ["A"], None)

q(69, "Reproductive Health",
  p("A childless couple can be assisted to have a child through a technique called GIFT. The full form of this technique is :"),
  opts("Gamete intra fallopian transfer", "Gamete internal fertillization and transfer",
       "Germ cell internal fallopian transfer", "Gemete inseminated fallopian transfer"), ["A"], None)

q(70, "Neural Control and Coordination", p("Destruction of the anterior horn cell of the spinal cord would result in loss of :"),
  opts("voluntary motor impulses", "commissural impulses", "integrating impulses", "sensory impulses"), ["A"],
  "In poliomyelitis, anterior horn cells of spinal cord are destroyed which result in loss of motor activities of limbs.")

at(20)

q(71, "Plant Growth and Development",
  p("During biological nitrogen fixation, inactivation of nitrogenase by oxygen poisoning is prevented by :"),
  opts("Xanthophyll", "Carotene", "Cytochrome", "Leghemoglobin"), ["D"], None)

q(72, "Organisms and Populations",
  p("An association of individuals of different species living in the same habitat and having functional interactions is:"),
  opts("Biotic community", "Ecosystem", "Population", "Ecological niche"), ["A"], None)

q(73, "Breathing and Exchange of Gases",
  p("Name the pulmonary disease in which alveolar surface area involved in gas exchange is drastically reduced due to damage in the alveolar walls."),
  opts("Emphysema", "Pneumonia", "Asthma", "Pleurisy"), ["A"], None)

q(74, "Cell: The Unit of Life", p("Balbiani rings are sites of :"),
  opts("Nucleotide synthesis", "Polysaccharide synthesis", "RNA and protein synthesis", "Lipid synthesis"), ["C"], None)

q(75, "Cell: The Unit of Life", p("Match the columns and identify the correct option.") +
  table([("(a) Thylakoids", "(i) Disc-shaped sacs in Golgi apparatus"), ("(b) Cristae", "(ii) Condensed structure of DNA"),
         ("(c) Cisternae", "(iii) Flat membranous sacs in stroma"), ("(d) Chromatin", "(iv) Infoldings in mitochondria")]),
  opts("(a) (iii), (b) (iv), (c) (i), (d) (ii)", "(a) (iii), (b) (i), (c) (iv), (d) (ii)",
       "(a) (iii), (b) (iv), (c) (ii), (d) (i)", "(a) (iv), (b) (iii), (c) (i), (d) (ii)"), ["A"], None)

at(21)

q(76, "Cell: The Unit of Life", p("Cellular organelles with membranes are :"),
  opts("chormosomes, ribosomes and endoplasmic reticulum", "endoplasmic reticulum, ribosomes and nuclei",
       "lysosomes, Golgi apparatus and mitochondria", "nuclei, ribosomes and mitochondria"), ["C"], None)

q(77, "Plant Growth and Development", p("Auxin can be bioassayed by :"),
  opts("Hydroponics", "Potometer", "Lettuce hypocotyl elongation", "<i>Avena</i> coleoptile curvature"), ["D"], None)

q(78, "Human Reproduction", p("Which of the following layers in an antral follicle is acellular ?"),
  opts("Theca interna", "Stroma", "Zona pellucida", "Granulosa"), ["C"],
  "Zona pellucida is secreted by secondary oocyte around it self")

q(79, "Molecular Basis of Inheritance", p("Satellite DNA is important because it :"),
  opts("shows high degree of polymorphism in population and also the same degree of polymorphism in an individual, which is heritable from parents to children.",
       "does not code for proteins and is same in all members of the population",
       "codes for enzymes needed for DNA replication", "codes for proteins needed in cell cycle."), ["A"], None)

at(22)

q(80, "Biological Classification", p("Cell wall is absent in :"),
  opts("<i>Funaria</i>", "<i>Mycoplasma</i>", "<i>Nostoc</i>", "<i>Aspergillus</i>"), ["B"], None)

q(81, "Sexual Reproduction in Flowering Plants", p("In angiosperms, microsporogenesis and megasporogenesis :"),
  opts("form gametes without further divisions", "Involve meiosis", "occur in ovule", "occur in anther"), ["B"],
  "Each microspore mother cell of anther undergoes meiosis to form microspore tetrad while megaspore mother cell of ovule undergoes meiosis to form megaspore tetrad.")

q(82, "Plant Growth and Development", p("Roots play insignificant role in absorption of water in :"),
  opts("<i>Pistia</i>", "Pea", "Wheat", "Sunflower"), ["A"],
  "<i>Pistia</i> is hydrophyte where absorption of water by root is insignificant")

q(83, "Biodiversity and Conservation", r"<p>Which of the following are most suitable indicators of \(\mathrm{SO_2}\) pollution in the environment?</p>",
  opts("Conifers", "Algae", "Fungi", "Lichens"), ["D"], None)

q(84, "Human Health and Disease", p("Grafted kidney may be rejected in a patient due to :"),
  opts("Cell-midiated immune response", "Passive immune responce", "Innate immune responce", "Humoral immune responce"),
  ["A"], None)

q(85, "Animal Kingdom",
  p("Body having meshwork of cell, internal cavities lined with food filtering flagellated cells and indirect development are the characteristics of phylum."),
  opts("Porifera", "Mollusca", "Protozoa", "Coelenterate"), ["A"], None)

at(23)

q(86, "Biological Classification",
  p("In which group of organisms the cell walls form two thin overlapping shells which fit together?"),
  opts("Euglenoids", "Dinoflagellates", "Slime moulds", "Chrysopytes"), ["D"],
  "Diatoms (chrysophytes) body is look like soap box and fit together.")

q(87, "Biological Classification", p("Choose the wrong statements:"),
  opts("Neurospora is used in the study of biochemical genetics", "Morels and truffles are poisonoues mushrooms",
       "Yeast is unicellular and useful in fermentation", "Penicillium is multicellular and produces antibiotics"), ["B"],
  "Morel and truffles are edible and members of Ascomycetes in fungi")

q(88, "Human Reproduction", p("In human females, meiosis-II in not complete until?"),
  opts("fertilization", "uterine implantation", "birth", "puberty"), ["A"], None)

q(89, "Biodiversity and Conservation",
  p("Eutrophication of water bodies leading to killing of fishes is mainly due to non-availability of :"),
  opts("light", "essential minerals", "oxygen", "food"), ["C"], None)

q(90, "Structural Organisation in Animals", p("The enzyme that is not present in succus Entericus is :"),
  opts("nucleases", "nucleosidase", "lipase", "maltase"), ["A"], None)

paper.save()
