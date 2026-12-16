"""AIPMT (CBSE PMT) 2005 Preliminary, Biology Q151 - Q200 (second half of the Biology block, Q101-200), from the easybiologyclass copy with printed answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2005-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at

EVO = "Evolution"
INH = "Principles of Inheritance and Variation"
BDC = "Biodiversity and Conservation"
HHD = "Human Health and Disease"
SEX = "Sexual Reproduction in Flowering Plants"
GRO = "Plant Growth and Development"
BAP = "Biotechnology and its Applications"
BIO = "Biomolecules"
SOA = "Structural Organisation in Animals"

at(29)
q(151, EVO, p("Which one of the following experiments suggests that simplest living organisms could not have originated spontaneously from non-living matter ?"),
  opts("Microbes did not appear in stored meat", "Larvae could appear in decaying organic matter", "Microbes appeared from unsterilized organic matter", "Meat was not spoiled, when heated and kept sealed in a vessel"), ["D"], None)
q(152, BDC, p("Biodiversity act of India was passed by the Parliament in the year :"),
  opts("1996", "1992", "2002", "2000"), ["C"], None)

at(30)
q(153, "Respiration in Plants", p("During which stage in the complete oxidation of glucose are the greatest number of ATP molecules formed from ADP ?"),
  opts("Conversion of pyruvic acid to acetyl Co-A", "Electron transport chain", "Glycolysis", "Krebs cycle"), ["B"], None)
q(154, INH, p("A woman with normal vision, but whose father was colour blind, marries a colourblind man. Suppose that the fourth child of this couple was a boy. This boy :"),
  opts("must have normal colour vision", "will be partially colourblind since he is heterozygous for the colourblind mutant allele", "must be colourblind", "may be colourblind or may be of normal vision"), ["D"], None)
q(155, "Anatomy of Flowering Plants", p("Ectophloic siphonostele is found in :"),
  opts("<i>Adiantum</i> and Cucurbitaceae", "<i>Osmunda</i> and <i>Equisetum</i>", "<i>Marsilea</i> and <i>Botrychium</i>", "<i>Dicksonia</i> and maiden hair fern"), ["B"], None)
q(156, "Morphology of Flowering Plants", p("Which of the following represents the edible part of the fruit of litchi ?"),
  opts("Pericarp", "Mesocarp", "Juicy aril", "Endocarp"), ["C"], None)
q(157, "Photosynthesis in Higher Plants", p("Carbohydrates, the most abundant biomolecules on earth, are produced by :"),
  opts("all bacteria, fungi and algae", "fungi, algae and green plant cells", "some bacteria, algae and green plant cells", "viruses, fungi and bacteria"), ["C"], None)
q(158, BDC, p("Identify the correctly matched pair :"),
  opts("Montreal protocol - Global warming", "Kyoto protocol - Climatic change", "Ramsar convention - Ground water pollution", "Basal convention - Biodiversity conservation"), ["B"], None)
q(159, HHD, p("Which of the following is not a hereditary disease ?"),
  opts("Cretinism", "Cystic fibrosis", "Thalassaemia", "Haemophilia"), ["A"], None)

at(31)
q(160, GRO, p("The deficiencies of micro-nutrients, not only affects growth of plants but also vital functions such as photosynthetic and mitochondrial electron flow. Among the list given below, which group of three elements shall affect most, both photosynthetic and mitochondrial electron transport ?"),
  opts("Cu, Mn, Fe", "Co, Ni, Mo", "Mn, Co, Ca", "Ca, K, Na"), ["A"], None)
q(161, EVO, p("de Vries gave his mutation theory on organic evolution while working on :"),
  opts("<i>Althea rosea</i>", "<i>Drosophila melanogaster</i>", "<i>Oenothera lamarckiana</i>", "<i>Pisum sativum</i>"), ["C"], None)
q(162, "Neural Control and Coordination", p("One of the examples of the action of the autonomous nervous system is :"),
  opts("knee-jerk response", "pupillary reflex", "swallowing of food", "peristalsis of the intestines"), ["D"], None)
q(163, "Microbes in Human Welfare", p("Which of the following is not used for disinfection of drinking water ?"),
  opts("Phenyl", "Chloramine", "Chlorine", "Ozone"), ["A"], None)
q(164, "Photosynthesis in Higher Plants", p("Chemiosmotic theory of ATP synthesis in the chloroplasts and mitochondria is based on :"),
  opts("proton gradient", "accumulation of K ions", "accumulation of Na ions", "membrane potential"), ["A"], None)
q(165, "Neural Control and Coordination", p("Parkinson's disease (characterized by tremors and progressive rigidity of limbs) is caused by degeneration of brain neurons that are involved in movement control and make use of neurotransmitter :"),
  opts("acetylcholine", "norepinephrine", "dopamine", "GABA"), ["C"], None)

at(32)
q(166, GRO, p("All of the following statements concerning the actinomycetous filamentous soil bacterium <i>Frankia</i> are correct except that <i>Frankia</i> :"),
  opts("can induce root nodules on many plant species", "can fix nitrogen in the free-living state",
       "like <i>Rhizobium</i>, it usually infects its host plant through root hair deformation and stimulates cell proliferation in the host's cortex",
       "forms specialized vesicles in which the nitrogenase is protected from oxygen by a chemical barrier involving triterpene hopanoids"), ["B"], None)
q(167, "Locomotion and Movement", p("An acromian process is characteristically found in the :"),
  opts("pelvic girdle of mammals", "skull of frog", "pectoral girdle of mammals", "sperm of mammals"), ["C"], None)
q(168, SEX, p("In a type of apomixis known as adventive embryony, embryos develop directly from the :"),
  opts("nucellus or integuments", "synergids or antipodals in an embryo sac", "accessory embryo sacs in the ovule", "zygote"), ["A"], None)
q(169, SEX, p("Through which cell of the embryo sac, does the pollen tube enter the embryo sac ?"),
  opts("Egg cell", "Central cell", "Persistant synergid", "Degenerated synergid"), ["D"], None)
q(170, SOA, p("Epithelial cells of the intestine involved in food absorption have on their surface :"),
  opts("pinocytic vesicles", "phagocytic vesicles", "zymogen granules", "micro-villi"), ["D"], None)
q(171, HHD, p("A patient is generally advised to specially, consume more meat, lentils, milk and eggs in diet only when he suffers from :"),
  opts("kwashiorkor", "rickets", "anaemia", "scurvy"), ["A"], None)

at(33)
q(172, "Organisms and Populations", p("Which one of the following pairs is mismatched ?"),
  opts("Savanna — <i>Acacia</i> trees", "Prairie — epiphytes", "Tundra — permafrost", "Coniferous forest — evergreen trees"), ["B"], None)
q(173, EVO, p("Which of the following is the relatively most accurate method for dating of fossils ?"),
  opts("Potassium - argon method", "Uranium- lead method", "Electron - spin resonance method", "Radio - carbon method"), ["C"], None)
q(174, "Morphology of Flowering Plants", p("Which one of the following represents an ovule, where the embryo sac becomes horse-shoe shaped and the funiculus and micropyle are close to each other ?"),
  opts("Circinotropous", "Anatropous", "Amphitropous", "Atropous"), ["C"], None)
q(175, GRO, p("Potometer works on the principle of :"),
  opts("amount of water absorbed equals the amount transpired", "osmotic pressure", "root pressure", "potential difference between the tip of the tube and that of the plant"), ["A"], None)
q(176, "Anatomy of Flowering Plants", p("In a woody dicotyledonous tree, which of the following parts will mainly consist of primary tissues ?"),
  opts("Stem and root", "All parts", "Shoot tips and root tips", "Flowers, fruits and leaves"), ["C"], None)
q(177, "Molecular Basis of Inheritance", p("Which one of the following makes use of RNA as a template to synthesize DNA ?"),
  opts("Reverse transcriptase", "DNA dependant RNA polymerase", "DNA polymerase", "RNA polymerase"), ["A"], None)
q(178, "Animal Kingdom", p("In contrast to annelids the platyhelminths show :"),
  opts("radial symmetry", "presence of pseudocoel", "bilateral symmetry", "absence of body cavity"), ["D"], None)

at(34)
q(179, BIO, p("Which of the following statements regarding enzyme inhibition is correct ?"),
  opts("Non-competitive inhibition of an enzyme can be overcome by adding large amount of substrate",
       "Competitive inhibition is seen when a substrate competes with an enzyme for binding to an inhibitor protein",
       "Competitive inhibition is seen when the substrate and the inhibitor compete",
       "Non-competitive inhibitors often bind to the enzyme irreversibly"), ["C"], None)
q(180, "Locomotion and Movement", p("Which of the following pairs is correctly matched ?"),
  opts("Cartilaginous joint — skull bones", "Hinge joint — between vertebrae", "Fibrous joint — between phalanges", "Gliding joint — between zygapophyses of the successive vertebrae"), ["D"], None)
q(181, BIO, p("The catalytic efficiency of two different enzymes can be compared by the :"),
  opts("the Km value", "the pH optimum value", "formation of the product", "molecular size of the enzyme"), ["A"], None)
q(182, INH, p("Using imprints from a plate with complete medium and carrying bacterial colonies, you can select streptomycin resistant mutants and prove that such mutations do not originate as adaptation. These imprints need to be used :"),
  opts("only on plates with streptomycin", "on plates with minimal medium", "only on plates without streptomycin", "on plates with and without streptomycin"), ["A"], None)
q(183, BAP, p("Which of the following is generally used for induced mutagenesis in crop plants ?"),
  opts("Alpha particles", "X-rays", "UV (260 nm)", "Gamma rays (from cobalt 60)"), ["D"], None)
q(184, INH, p("Haemophilia is more commonly seen in human males than in human females because :"),
  opts("this disease is due to an X-linked dominant mutation", "a greater proportion of girls die in infancy", "this disease is due to an X-linked recessive mutation", "this disease is due to a Y-linked recessive mutation"), ["C"], None)

at(35)
q(185, INH, p("A woman with 47 chromosomes due to three copies of chromosome 21 is characterized by :"),
  opts("Down syndrome", "triploidy", "Turner syndrome", "super femaleness"), ["A"], None)
q(186, INH, p("In order to find out the different types of gametes produced by a pea plant having the genotype AaBb, it should be crossed to a plant with the genotype"),
  opts("aaBB", "AaBB", "AABB", "aabb"), ["D"], None)
q(187, SOA, p("Four healthy people in their twenties got involved in injuries resulting in damage and death of a few cells of the following. Which of the cells are least likely to be replaced by new cells ?"),
  opts("Osteocytes", "Malpighian layer of the skin", "Liver cells", "Neurons"), ["D"], None)
q(188, "Chemical Coordination and Integration", p("Secretin and cholecystokinin are digestive hormones. They are secreted in :"),
  opts("oesophagus", "ileum", "duodenum", "pyloric stomach"), ["C"], None)
q(189, "Animal Kingdom", p("Which of the following unicellular organism has a macro-nucleus for trophic function and one or more micro-nuclei for reproduction ?"),
  opts("<i>Euglena</i>", "<i>Amoeba</i>", "<i>Paramecium</i>", "<i>Trypanosoma</i>"), ["C"], None)
q(190, HHD, p("AIDS is caused by HIV that principally infects :"),
  opts("all lymphocytes", "activator B cells", "T<sub>4</sub> lymphocytes", "cytotoxic T cells"), ["C"], None)
q(191, "Cell: The Unit of Life", p("According to widely accepted \"fluid mosaic model\" cell membranes are semi-fluid, where lipids and integral proteins can diffuse randomly. In recent years, this model has been modified in several respects. In this regard, which of the following statements is incorrect?"),
  opts("Proteins in cell membranes can travel within the lipid bilayer", "Proteins can remain confined within certain domains of the membrane",
       "Proteins can also undergo flip-flop movements in the lipid bilayer", "Many proteins remain completely embedded within the lipid bilayer"), ["C"], None)

at(36)
q(192, "Human Reproduction", p("If mammalian ovum fails to get fertilized, which one of the following is unlikely ?"),
  opts("Corpus luteum will disintegrate", "Estrogen secretion further decreases", "Primary follicle starts developing", "Progesterone secretion rapidly declines"), ["B"], None)
q(193, "Excretory Products and their Elimination", p("A person is undergoing prolonged fasting. His urine will be found to contain abnormal quantities of :"),
  opts("fats", "ketones", "amino acids", "glucose"), ["B"], None)
q(194, GRO, p("Why is vivipary an undesirable character for annual crop plants ?"),
  opts("It reduces the vigour of plant", "The seeds cannot be stored under normal conditions for the next season", "The seeds exhibit long dormancy", "It adversely affects the fertility of the plant"), ["B"], None)
q(195, BAP, p("<i>Bacillus thuringiensis</i> (Bt) strains have been used for designing novel :"),
  opts("bio-metallurgical technique", "bio-mineralization processes", "bio-insecticidal plants", "bio-fertilizers"), ["C"], None)
q(196, INH, p("The salivary gland chromosomes in the dipteran larvae, are useful in gene mapping because :"),
  opts("these are much longer in size", "these are easy to stain", "these are fused", "they have endoreduplicated chromosomes"), ["D"], None)
q(197, HHD, p("Which group of three of the following five statements (A-E) contain all three correct statements regarding beri-beri ?",
    "A. A crippling disease prevalent among the native population of sub-Sahara Africa.",
    "B. A deficiency disease caused by lack of thiamine (vitamin B<sub>1</sub>).",
    "C. A nutritional disorder in infants and young children when the diet is persistently deficient in essential protein.",
    "D. Occurs in those countries where the staple diet is polished rice.",
    "E. The symptoms are pain from neuritis, paralysis, muscle wasting, progressive oedema, mental deterioration and finally heart failure."),
  opts("A, B and D", "B, C and E", "A, C and E", "B, D and E"), ["D"], None)

at(37)
q(198, "Photosynthesis in Higher Plants", p("Photosynthetic Active Radiation (PAR) has the following range of wavelengths :"),
  opts("400 - 700 nm", "450 - 950 nm", "340 - 450 nm", "500 - 600 nm"), ["A"], None)
q(199, BAP, p("Golden rice is a transgenic crop of the future with the following improved trait :"),
  opts("high lysine (essential amino acid) content", "insect resistance", "high protein content", "high vitamin A content"), ["D"], None)
q(200, HHD, p("Which one of the following depresses brain activity and produces feelings of calmness, relaxation and drowsiness."),
  opts("Valium", "Morphine", "Hashish", "Amphetamines"), ["A"], None)

paper.save()
