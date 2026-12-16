"""AIPMT (CBSE PMT) 2006 Preliminary, Biology: Q151 - Q200 as printed, from the easybiologyclass solved paper (answer key on the last page)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2006-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(151, "Animal Kingdom", p("Which one of the following is a matching set of a phylum and its three examples ?"),
  opts("Cnidaria — <i>Bonellia, Physalia, Aurelia</i>", "Platyhelminthes — <i>Planaria, Schistosoma, Enterobius</i>",
       "Mollusca — <i>Loligo, Teredo, Octopus</i>", "Porifera — <i>Spongilla, Euplectella, Pennatula</i>"), ["C"], None)

q(152, "Animal Kingdom", p("Metameric segmentation is the characteristic of :"),
  opts("Platyhelminthes and Arthropoda", "Echinodermata and Annelida", "Annelida and Arthropoda", "Mollusca and Chordata"), ["C"], None)

q(153, "Biodiversity and Conservation", p("Which of the following pairs of an animal and a plant represents endangered organisms in India ?"),
  opts("<i>Bentinckia nicobarica</i> and red panda", "Tamarind and rhesus monkey", "<i>Cinchona</i> and leopard", "Banyan and black buck"), ["A"], None)

q(154, "Evolution", p("Jurassic period of the Mesozoic era is characterised by :"),
  opts("gymnosperms are dominant plants and first birds appear", "radiation of reptiles and origin of mammal like reptiles",
       "dinosaurs become extinct and angiosperms appear", "flowering plants and first dinosaurs appear"), ["A"], None)

q(155, "Biological Classification", p("What is common about <i>Trypanosoma, Noctiluca, Monocystis</i> and <i>Giardia</i> ?"),
  opts("These are all unicellular protists", "They have flagella", "They produce spores", "These are all parasites"), ["A"], None)

q(156, "Cell: The Unit of Life", p("Which of the following statements regarding cilia is not correct ?"),
  opts("The organized beating of cilia is controlled by fluxes of Ca<sup>2+</sup> across the membrane", "Cilia are hair-like cellular appendages",
       "Microtubules of cilia are composed of tubulin", "Cilia contain an outer ring of nine doublet microtubules surrounding two single microtubules"),
  ["C"], None, status="NEEDS_REVIEW",
  note="Printed key gives (3), but 'microtubules of cilia are composed of tubulin' is a true statement, so (3) cannot be the 'not correct' one; "
       "every option looks factually true (the 9+2 arrangement, hair-like appendage, tubulin, Ca2+-regulated beating). Intended answer unclear; printed key kept.")

q(157, "Biotechnology: Principles and Processes", p("Microbes found to be very useful in genetic engineering are :"),
  opts("<i>Escherichia coli</i> and <i>Agrobacterium tumefaciens</i>", "<i>Vibrio cholerae</i> and a tailed bacteriophage",
       "<i>Diplococcus</i> sp. and <i>Pseudomonas</i> sp.", "Crown gall bacterium and <i>Caenorhabditis elegans</i>"), ["A"], None)

at(29)

q(158, "Biological Classification",
  p("Which of the following environmental conditions are essential for optimum growth of <i>Mucor</i> on a piece of bread ?",
    "A. Temperature of about 25°C", "B. Temperature of about 5°C", "C. Relative humidity of about 5%",
    "D. Relative humidity of about 95%", "E. A shady place", "F. A brightly illuminated place",
    "Choose the answer from the following options :"),
  opts("A, C and E only", "A, D and E only", "B, D and E only", "B, C and F only"), ["B"], None)

q(159, "Evolution", p("Evolutionary history of an organism is known as :"),
  opts("Phylogeny", "Ancestry", "Paleontology", "Ontogeny"), ["A"], None)

q(160, "Biodiversity and Conservation", p("Which of the following is considered a hot-spot of biodiversity in India ?"),
  opts("Western ghats", "Indo-Gangetic plain", "Eastern ghats", "Aravalli hills"), ["A"], None)

q(161, "Photosynthesis in Higher Plants", p("During photorespiration, the oxygen consuming reaction(s) occur in :"),
  opts("stroma of chloroplasts and mitochondria", "stroma of chloroplasts and peroxisomes", "grana of chloroplasts and peroxisomes",
       "stroma of chloroplasts"), ["B"], None)

q(162, "Principles of Inheritance and Variation", p("Which one of the following is an example of polygenic inheritance ?"),
  opts("Flower colour in <i>Mirabilis jalapa</i>", "Production of male honey bee", "Pod shape in garden pea", "Skin colour in humans"), ["D"], None)

at(30)

q(163, "Neural Control and Coordination", p("Which one of the following does not act as a neurotransmitter ?"),
  opts("Acetylcholine", "Epinephrine", "Nor epinephrine", "Cortisone"), ["D"], None)

q(164, "Chemical Coordination and Integration", p("Sertoli cells are regulated by the pituitary hormone known as :"),
  opts("FSH", "GH", "Prolactin", "LH"), ["A"], None)

q(165, "Chemical Coordination and Integration", p("A steroid hormone which regulates glucose metabolism is :"),
  opts("cortisol", "corticosterone", "11-deoxycorticosterone", "cortisone"), ["A"], None)

q(166, "Locomotion and Movement", p("The contractile protein of skeletal muscle involving ATPase activity is :"),
  opts("tropomyosin", "myosin", "α-actinin", "troponin"), ["B"], None)

q(167, "Chemical Coordination and Integration", p("Which one of the following is not a second messenger in hormone action ?"),
  opts("cGMP", "Calcium", "Sodium", "cAMP"), ["C"], None)

q(168, "Principles of Inheritance and Variation",
  p("In Mendel's experiments with garden pea, round seed shape (RR) was dominant over wrinkled seeds (rr), yellow cotyledon (YY) was dominant over green cotyledon (yy). What are the expected phenotypes in the F<sub>2</sub> generation of the cross RRYY × rryy ?"),
  opts("Only round seeds with green cotyledons", "Only wrinkled seeds with yellow cotyledons", "Only wrinkled seeds with green cotyledons",
       "Round seeds with yellow cotyledons and wrinkled seeds with yellow cotyledons"), ["D"], None)

q(169, "Molecular Basis of Inheritance", p("One gene – one enzyme hypothesis was postulated by :"),
  opts("R. Franklin", "Hershey and Chase", "A. Garrod", "Beadle and Tatum"), ["D"], None)

q(170, "Molecular Basis of Inheritance", p("One turn of the helix in a B-form DNA is approximately :"),
  opts("20 nm", "0.34 nm", "3.4 nm", "2 nm"), ["C"], None)

at(31)

q(171, "Principles of Inheritance and Variation", p("Test cross involves :"),
  opts("crossing between two genotypes with recessive trait", "crossing between two F<sub>1</sub> hybrids",
       "crossing the F<sub>1</sub> hybrid with a double recessive genotype", "crossing between two genotypes with dominant trait"), ["C"], None)

q(172, "Molecular Basis of Inheritance", p("Antiparallel strands of a DNA molecule means that :"),
  opts("one strand turns anti-clockwise", "the phosphate groups of two DNA strands, at their ends, share the same position",
       "the phosphate groups at the start of two DNA strands are in opposite position (pole)", "one strand turns clockwise"), ["C"], None)

q(173, "Structural Organisation in Animals", p("Areolar connective tissue joins :"),
  opts("fat body with muscles", "integument with muscles", "bones with muscles", "bones with bones"), ["B"], None)

q(174, "Structural Organisation in Animals", p("Mast cells secrete :"),
  opts("hippurin", "myoglobin", "histamine", "haemoglobin"), ["C"], None)

q(175, "Principles of Inheritance and Variation", p("If a colourblind woman marries a normal visioned man, their sons will be :"),
  opts("all normal visioned", "one-half colourblind and one-half normal", "three-fourths colourblind and one-fourth normal", "all colourblind"), ["D"], None)

q(176, "Principles of Inheritance and Variation", p("Cri-du-chat syndrome in humans is caused by the :"),
  opts("fertilization of an XX egg by a normal Y-bearing sperm", "loss of half of the short arm of chromosome 5",
       "loss of half of the long arm of chromosome 5", "trisomy of 21st chromosome"), ["B"], None)

q(177, "Biotechnology: Principles and Processes", p("Restriction endonuclease :"),
  opts("cuts the DNA molecule randomly", "cuts the DNA molecule at specific sites", "restricts the synthesis of DNA inside the nucleus",
       "synthesizes DNA"), ["B"], None)

at(32)

q(178, "Human Health and Disease", p("Antibodies in our body are complex :"),
  opts("lipoproteins", "steroids", "prostaglandins", "glycoproteins"), ["D"], None)

q(179, "Microbes in Human Welfare",
  p("Limit of BOD prescribed by Central Pollution Control Board for the discharge of industrial and municipal waste water into natural surface water, is :"),
  opts("&lt; 3.0 ppm", "&lt; 10 ppm", "&lt; 100 ppm", "&lt; 30 ppm"), ["D"], None,
  note="Answer: the source key gives (2), but the CPCB limit for discharge into inland surface water is BOD < 30 mg/L (30 ppm), so (4) is correct.")

q(180, "Excretory Products and their Elimination", p("Earthworms are :"),
  opts("ureotelic when plenty of water is available", "uricotelic when plenty of water is available",
       "uricotelic under conditions of water scarcity", "ammonotelic when plenty of water is available"), ["D"], None)

q(181, "Chemical Coordination and Integration", p("Which of the following is an accumulation and release centre of neurohormones ?"),
  opts("Posterior pituitary lobe", "Intermediate lobe of the pituitary", "Hypothalamus", "Anterior pituitary lobe"), ["A"], None,
  note="Answer: the source key gives (3), but the hypothalamus only synthesises the neurohormones (oxytocin, ADH); the posterior pituitary (neurohypophysis) stores and releases them, so (1) is correct.")

q(182, "Human Reproduction", p("Withdrawal of which of the following hormones is the immediate cause of menstruation ?"),
  opts("Estrogens", "FSH", "FSH-RH", "Progesterone"), ["D"], None)

q(183, "Breathing and Exchange of Gases", p("Which one of the following statements is incorrect ?"),
  opts("The residual air in lungs slightly decreases the efficiency of respiration in mammals",
       "The presence of non-respiratory air sacs, increases the efficiency of respiration in birds",
       "In insects, circulating body fluids serve to distribute oxygen to tissues",
       "The principle of countercurrent flow facilitates efficient respiration in gills of fishes"), ["C"], None,
  note="Answer: the source key gives (1), but (1) is a true statement (residual air slightly lowers efficiency); (3) is incorrect because in insects oxygen is carried to tissues directly by tracheae, not by body fluids, so (3) is correct.")

at(33)

q(184, "Body Fluids and Circulation", p("Which one of the following has an open circulatory system ?"),
  opts("<i>Pheretima</i>", "<i>Periplaneta</i>", "<i>Hirudinaria</i>", "<i>Octopus</i>"), ["B"], None)

q(185, "Chemical Coordination and Integration", p("Which hormone causes dilation of blood vessels, increased oxygen consumption and glycogenolysis ?"),
  opts("ACTH", "Insulin", "Adrenalin", "Glucagon"), ["C"], None)

q(186, "Biological Classification", p("The causative agent of mad-cow disease is a :"),
  opts("bacterium", "prion", "worm", "virus"), ["B"], None)

q(187, "Plant Growth and Development", p("The translocation of organic solutes in sieve tube members is supported by :"),
  opts("root pressure and transpiration pull", "P-proteins", "mass flow involving a carrier and ATP", "cytoplasmic streaming"), ["C"], None)

q(188, "Animal Kingdom", p("Biradial symmetry and lack of cnidoblasts are the characteristics of :"),
  opts("Starfish and sea anemone", "<i>Ctenoplana</i> and <i>Beroe</i>", "<i>Aurelia</i> and <i>Paramecium</i>", "<i>Hydra</i> and starfish"), ["B"], None)

q(189, "Sexual Reproduction in Flowering Plants", p("The arrangement of the nuclei in a normal embryo sac in the dicot plants is :"),
  opts("2 + 4 + 2", "3 + 2 + 3", "2 + 3 + 3", "3 + 3 + 2"), ["B"], None)

q(190, "Plant Growth and Development", p("An enzyme that can stimulate germination of barley seeds is :"),
  opts("α-amylase", "lipase", "protease", "invertase"), ["A"], None)

at(34)

q(191, "Morphology of Flowering Plants", p("In a cereal grain the single cotyledon of embryo is represented by :"),
  opts("coleorhiza", "scutellum", "prophyll", "coleoptile"), ["B"], None)

q(192, "Breathing and Exchange of Gases", p("The majority of carbon dioxide produced by our body cells is transported to the lungs :"),
  opts("dissolved in the blood", "as bicarbonates", "as carbonates", "attached to haemoglobin"), ["B"], None)

q(193, "Biotechnology and its Applications", p("Triticale, the first man-made cereal crop, has been obtained by crossing wheat with :"),
  opts("rye", "pearl millet", "sugarcane", "barley"), ["A"], None)

q(194, "Biotechnology and its Applications", p("In order to obtain virus-free plants through tissue culture the best method is :"),
  opts("protoplast culture", "embryo rescue", "anther culture", "meristem culture"), ["D"], None)

q(195, "Human Health and Disease", p("HIV that causes AIDS, first starts destroying :"),
  opts("B-lymphocytes", "leucocytes", "thrombocytes", "helper T-lymphocytes"), ["D"], None)

q(196, "Animal Kingdom", p("In which one of the following sets of animals do all the four give birth to young ones ?"),
  opts("Lion, bat, whale, ostrich", "Platypus, penguin, bat, hippopotamus", "Shrew, bat, cat, kiwi", "Kangaroo, hedgehog, dolphin, loris"), ["D"], None)

q(197, "Principles of Inheritance and Variation", p("Sickle cell anaemia has not been eliminated from the African population because :"),
  opts("it is controlled by recessive genes", "it is not a fatal disease", "it provides immunity against malaria", "it is controlled by dominant genes"), ["C"], None)

at(35)

q(198, "Animal Kingdom", p("Two common characters found in centipede, cockroach and crab are :"),
  opts("compound eyes and anal cerci", "jointed legs and chitinous exoskeleton", "green gland and tracheae", "book lungs and antennae"), ["B"], None)

q(199, "Principles of Inheritance and Variation", p("Both sickle cell anaemia and Huntington's chorea are :"),
  opts("bacteria-related diseases", "congenital disorders", "pollutant-induced disorders", "virus-related diseases"), ["B"], None)

q(200, "Excretory Products and their Elimination", p("Angiotensinogen is a protein produced and secreted by :"),
  opts("macula densa cells", "endothelial cells (cells lining the blood vessels)", "liver cells", "juxtaglomerular (JG) cells"), ["C"], None)

paper.save()
