"""AIPMT (CBSE PMT) 2007 Screening (Preliminary), Biology Q151 - Q200 as printed, from easybiologyclass's solved paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(151, "Chemical Coordination and Integration",
  p("A person is having problems with calcium and phosphorus metabolism in his body. Which one of following glands may not be functioning properly ?"),
  opts("parotid", "pancreas", "thyroid", "parathyroid"), ["D"],
  p("Parathyroid disorders cause lowering of blood calcium level. This increases the excitability of nerves and muscles causing cramps and convulsions."))

q(152, "Biotechnology and its Applications",
  p("A genetically engineered micro-organism used successfully in bioremediation of oil spills is a species of"),
  opts("Trichoderma", "Xanthomonas", "Bacillus", "Pseudomonas"), ["D"],
  p("<i>Pseudomonas putida</i> (super bug), developed by genetic engineering by Ananda Mohan Chakrabarty, is used to control oil spills."))

q(153, "Photosynthesis in Higher Plants",
  p("In the leaves of C<sub>4</sub> plants, malic acid formation during CO<sub>2</sub> fixation occurs in the cells of"),
  opts("bundle sheath", "phloem", "epidermis", "mesophyll"), ["D"],
  p("In C<sub>4</sub> plants, the C<sub>4</sub> cycle occurs in mesophyll cells and the C<sub>3</sub> cycle in bundle sheath cells."))

q(154, "Plant Kingdom",
  p("Flagellated male gametes are present in all the three of which one of the following sets ?"),
  opts("<i>Zygnema</i>, <i>Saprolegnia</i> and <i>Hydrilla</i>", "<i>Fucus</i>, <i>Marsilea</i> and <i>Calotropis</i>",
       "<i>Riccia</i>, <i>Dryopteris</i> and <i>Cycas</i>", "<i>Anthoceros</i>, <i>Funaria</i> and <i>Spirogyra</i>"),
  ["C"], None)

q(155, "Principles of Inheritance and Variation",
  p("In the mean and the median pertaining to a certain character of a population are of the same value, which of the following is most likely to occur ?"),
  opts("a bi-modal distribution", "a T-shaped curve", "a skewed curve", "a normal distribution."), ["D"], None,
  note="Syllabus: biostatistics / statistical distribution (not in the NEET 2026 syllabus)")

q(156, "Molecular Basis of Inheritance",
  p("One gene-one enzyme relationship was established for the first time in"),
  opts("<i>Salmonella typhimurium</i>", "<i>Escherichia coli</i>", "<i>Diplococcus pneumoniae</i>", "<i>Neurospora crassa</i>."),
  ["D"],
  p("It was given by the geneticists George W. Beadle and E. L. Tatum (working on <i>Neurospora</i>), which states that each gene in an organism controls the production of a specific enzyme."))

q(157, "Principles of Inheritance and Variation",
  p("Two genes R and Y are located very close on the chromosomal linkage map of maize plant. When RRYY and rryy genotypes are hybridized, the F<sub>2</sub> segregation will show"),
  opts("segregation in the expected 9 : 3 : 3 : 1 ratio", "segregation in 3 : 1 ratio", "higher number of the parental types",
       "higher number of the recombinant types."),
  ["C"],
  p("When linked genes are situated quite close, the chances of crossing over are highly reduced. A large number of parental gametes and only a few recombinant gametes are formed, resulting in a higher number of parental types in the F<sub>2</sub> generation."))

q(158, "Biotechnology and its Applications",
  p("In cloning of cattle, a fertilized egg is taken out of the mother's womb"),
  opts("in the eight cell stage, cells are separated and cultured untill small embryos are formed which are implanted into the womb of other cow",
       "in the eight cell stage the individual cells are separated under electrical field for further development in culture media.",
       "from this upto eight identical twins can be produced",
       "the egg is divided into 4 pairs of cells which are implanted into the womb of other cows"),
  ["A"], None,
  note="Syllabus: animal cloning / embryo transfer (not in the NEET 2026 syllabus)")

q(159, "Reproductive Health",
  p("Ultrasound of how much frequency is beamed into human body for sonography ?"),
  opts("15 - 30 MHZ", "1 - 15 MHZ", "45 - 70 MHZ", "30 - 45 MHZ."), ["B"],
  p("Ultrasound imaging has a frequency range of 1 - 15 MHz."),
  note="Syllabus: sonography (not in the NEET 2026 syllabus)")

q(160, "The Living World",
  p("Two plants can be conclusively said to belong to the same species if they"),
  opts("have more than 90 per cent similar genes", "look similar and possess identical secondary metabolites",
       "have same number of chromosomes", "can reproduce freely with each other and form seeds."),
  ["D"], p("When the members of a species are inter-fertile and produce fertile offspring."))

q(161, "Principles of Inheritance and Variation",
  p("Inheritances of skin colour in humans is an example of"),
  opts("point mutation", "polygenic inheritance", "codominance", "chromosomal aberration."), ["B"],
  p("Inheritance of skin colour in humans is controlled by three genes, A, B and C, which is polygenic inheritance."))

q(162, "Evolution",
  p("When two species of different genealogy come to resemble each other as a result of adaptation, the phenomenon is termed"),
  opts("microevolution", "co-evolution", "convergent evolution", "divergent evolution"), ["C"],
  p("Analogous organs show convergent evolution due to similar adaptations, which do not support organic evolution."))

at(15)

q(163, "Human Health and Disease",
  p("Increased asthmatic attacks in certain seasons are related to"),
  opts("eating fruits preserved in tin containers", "inhalation of seasonal pollen", "low temperature", "hot and humid environment."),
  ["B"], p("Pollen grains of many species are responsible for some of the severe allergies and bronchial affliction in some people, often leading to chronic respiratory disorders such as asthma and bronchitis."))

q(164, "Evolution",
  p("Among the human ancestors the brain size was more that 1000 CC in"),
  opts("<i>Homo erectus</i>", "<i>Ramapithecus</i>", "<i>Homo habilis</i>", "<i>Homo neanderthalensis</i>"), ["D"],
  p("<i>Homo habilis</i> had a cranial capacity in the range of 680 - 720 c.c., <i>Homo erectus erectus</i> 775 - 990 c.c., <i>Homo erectus pekinensis</i> 915 - 1200 c.c. and <i>Homo neanderthalensis</i> 1300 - 1600 c.c."))

q(165, "Evolution",
  p("Industrial melanism as observed in peppered moth proves that"),
  opts("the melanic form of the moth has no selective advantage over lighter form in industrial area",
       "the lighter-form moth has no selective advantage either in polluted industrial area or non-polluted area",
       "melanism is a pollution-generated feature", "the true black melanic forms arise by a recurring random mutation."),
  ["D"], None)

q(166, "Organisms and Populations",
  p("A high density of elephant population in an area can result in"),
  opts("intra specific competition", "inter specific competition", "predation on one another", "mutualism."), ["A"], None)

q(167, "Body Fluids and Circulation",
  p("A drop of each of the following, is placed separately on four slides. Which of them will not coagulate?"),
  opts("blood serum", "sample from the thoracic duct of lymphatic system", "Whole blood from pulmonary vein", "blood plasma."), ["A"],
  p("Blood serum is blood minus clotting elements; it is pale yellow in colour. It does not have fibrinogen and other clotting materials and does not take part in blood clotting."))

q(168, "Ecosystem",
  p("Which one of the following ecosystem types has the highest annual net primary productivity?"),
  opts("tropical deciduous forest", "temperate evergreen forest", "temperate deciduous forest", "tropical rain forest."), ["D"], None)

q(169, "Locomotion and Movement",
  p("In human body, which one of the following is anatomically correct?"),
  opts("Collar bones - 3 pairs", "Salivary glands - 1 pairs", "Cranial nerves - 10 pairs", "Floating ribs - 2 pairs"), ["D"],
  p("Floating ribs are 2 pairs (11th and 12th pair), which are not attached to the sternum."))

q(170, "Molecular Basis of Inheritance",
  p("Telomere repetitive DNA sequences control the function of eukaryotic chromosomes because they"),
  opts("are RNA transcription initiator", "help chromosome pairing", "prevent chromosome loss", "act as replicons."), ["C"],
  p("A highly conserved repetitive DNA sequence, (TTAGGG)n, is found at the ends of chromosomes. Telomerase seals the ends of the chromosomes."))

q(171, "Plant Kingdom",
  p("Spore dissemination in some liverworts is aided by"),
  opts("indusium", "calyptra", "peristome teeth", "elaters."), ["D"],
  p("Elaters are elongated, spirally thickened, water-attracting cells in the capsule of a liverwort, derived from sporogenous tissue and assisting in spore dispersal."))

q(172, "Plant Growth and Development",
  p("Which one of the following elements is not an essential micronutrient for plant growth?"),
  opts("Zn", "Cu", "Ca", "Mn"), ["C"],
  p("Essential micronutrients are Fe, Mn, Zn, B, Cu, Mo (and others); Ca is an essential macronutrient."))

q(173, "Respiration in Plants",
  p("The overall goal of glycolysis, krebs cycle and the electron transport system is the formation of"),
  opts("ATP in one large oxidation reaction", "sugars", "nucleic acids", "ATP in small stepwise units."), ["D"], None)

q(174, "Evolution",
  p("Adaptive radiation refers to"),
  opts("evolution of different species from a common ancestor", "migration of members of a species to different geographical areas",
       "power of adaptation in an individual to a variety of environments", "adaptations due to geographical isolation."),
  ["A"], p("Adaptive radiation refers to the evolution of different species from a common ancestor; it is also known as divergent evolution."))

q(175, "Plant Growth and Development",
  p("Which one of the following pairs, is not correctly matched?"),
  opts("Gibberellic acid - Leaf fall", "Cytokinin - Cell wall elongation", "IAA - Cell wall elongation", "Abscissic acid - Stomatal closure."),
  ["A"], p("Gibberellic acid stimulates cell growth of leaves and stem causing their expansion, elongation respectively; leaf fall is controlled by ABA."))

q(176, "Evolution",
  p("Select the correct statement from the following."),
  opts("Fitness is the end result of the ability to adapt and gets selected by nature",
       "All mammals except whales and camels have seven cervical vertebrae",
       "Mutations are random and directional", "Darwinian variations are small and directionless."),
  ["A"], None)

q(177, "Sexual Reproduction in Flowering Plants",
  p("Male gametes in angiosperms are formed by the division of"),
  opts("generative cell", "vegetative cell", "microspore mother cell", "microspore."), ["A"],
  p("The generative cell of the male gametophyte (pollen grain) divides to give rise directly or indirectly to the sperms."))

q(178, "Principles of Inheritance and Variation",
  p("In pea plants, yellow seeds are dominant to green. If a heterozygous yellow seeded plant is crossed with a green seeded plant, what ratio of yellow and green seeded plants would you expect in F<sub>1</sub> generation ?"),
  opts("9 : 1", "1 : 3", "3 : 1", "50 : 50"), ["D"],
  p("Gg (yellow) &times; gg (green) gives Gg (yellow) and gg (green) in the ratio 50 : 50."))

at(16)

q(179, "Cell: The Unit of Life",
  p("Which one of the follwing mammalian cells is not capable of metabolising glucose to carbon-dioxide aerobically?"),
  opts("unstraited muscle cells", "liver cells", "red blood cells", "white blood"), ["C"],
  p("RBCs do not have mitochondria, so they can respire only anaerobically."))

q(180, "Principles of Inheritance and Variation",
  p("A human male produces sperms with the genotypes AB, Ab, aB, and ab pertaining to two diallelic characters in equal proportions. What is the corresponding genotype of this person?"),
  opts("AaBB", "AABb", "AABB", "AaBb."), ["D"], None)

q(181, "Evolution",
  p("What is common to whale, seal and shark?"),
  opts("thick subcutaneous fat", "convergent evolution", "homoiothermy", "seasonal migration."), ["B"],
  p("Analogous organs show convergent evolution due to similar adaptation."))

q(182, "Evolution",
  p("One of the important consequences of geographical isolation is"),
  opts("preventing speciation", "speciation through reproductive isolation", "random creation of new species", "no change in the isolated fauna."),
  ["B"], None)

q(183, "Human Health and Disease",
  p("Lysozyme that is present in perspiration, saliva and tears, destroys"),
  opts("certain types of bacteria", "all viruses", "most virus-infected cells", "certain fungi"), ["A"],
  p("Lysozyme is an antibacterial agent."))

q(184, "Human Reproduction",
  p("In the human female, menstruation can be deferred by the administration of"),
  opts("combination of FSH and LH", "combination of estrogen and progesterone", "FSH only", "LH only"), ["B"], None)

q(185, "Cell: The Unit of Life",
  p("Which one of the following is not a constituent of cell membrane?"),
  opts("glycolipids", "proline", "phospholipids", "cholesterol."), ["B"],
  p("Proline is an amino acid which is not a constituent part of a cell membrane."))

q(186, "Chemical Coordination and Integration",
  p("Compared to a bull a bullock is docile because of"),
  opts("higher levels of cortisone", "lower levels of blood testosterone", "lower levels of adrenaline/ noradrenaline in its blood",
       "higher levels of thyroxine."),
  ["B"], p("The bullock is castrated and therefore secretion of testosterone is not adequate."))

q(187, "Neural Control and Coordination",
  p("During the transmission of nerve impulse through a nerve fibre, the potential on the inner side of the plasma membrane has which type of electric change?"),
  opts("first positive, then negative and continue to be positive", "first negative, then positive and continue to be positive",
       "first positive, then negative and again back to positive", "first negative, then positive and again back to negative ."),
  ["D"], None)

q(188, "Biodiversity and Conservation",
  p("Which one of the follwoing pairs of organisms are exotic species introduced in India ?"),
  opts("lantana camara, water hyacinth", "water hyacinth, prosopis cinereria", "nile perch, licus religiosa", "ficus religiosa , lantana camara."),
  ["A"],
  p("Exotic species: a species that has been introduced from another geographic region to an area outside its natural range. Examples are water hyacinth and <i>Lantana camara</i>."))

q(189, "Plant Kingdom",
  p("In gymnosperms, the pollen chamber represents"),
  opts("a cavity in the ovule in which pollen grains are stored after pollination",
       "an opening in the megagametophyte through which the pollen tube approaches the egg",
       "the microsporangium in which pollen grains develop", "a cell in the pollen grain in which the sperms are formed."),
  ["A"], None,
  note="Answer: the printed solution gives (c), but (a) is correct because the pollen chamber is a cavity in the nucellus of the ovule in which pollen grains are received and stored after pollination; the microsporangium (pollen sac) is on the microsporophyll.")

q(190, "Molecular Basis of Inheritance",
  p("Molecular basis of organ differentiation dpends on the modulation in transcription by"),
  opts("ribosome", "transcription factor", "anticodon", "RNA polymerase."), ["D"], None,
  status="NEEDS_REVIEW",
  note="Printed answer is (d) RNA polymerase (the printed solution only describes transcription); (b) transcription factor is equally defensible for modulation of transcription in differentiation.")

q(191, "Neural Control and Coordination",
  p("Which one of the follwoing is an example of negative feedback loop in humans?"),
  opts("secretion of tears after falling of sand particles into the eye.", "salivation of mouth at the sight of delicious food",
       "secretion of sweat glands and constriction of skin blood vessels when it is too hot",
       "constriction of skin blood vessels and contraction of skeletal mucles when it is too cold"),
  ["D"], p("When the set point of the hypothalamus is disturbed by high temperature, it stimulates vasodilation and sweating, while in low temperature there is vasoconstriction and shivering."),
  status="NEEDS_REVIEW",
  note="Printed answer is (d). Option (c) says constriction of skin blood vessels when too hot, which is wrong physiology, but both (c) and (d) have been cited as the key; confirm against the official key.")

q(192, "Molecular Basis of Inheritance",
  p("The two polynucleotide chains in DNA are"),
  opts("discontinuous", "antiparallel", "semiconservative", "parallel."), ["B"],
  p("The two chains are antiparallel: one is aligned in the 5' &rarr; 3' direction and the other in the 3' &rarr; 5' direction."))

q(193, "Animal Kingdom",
  p("Which of the following pairs are correctly matched ?",
    "<table><thead><tr><th></th><th>Animals</th><th>Morphological features</th></tr></thead><tbody>"
    "<tr><td>(i)</td><td>Crocodile</td><td>4-chambered heart</td></tr>"
    "<tr><td>(ii)</td><td>Sea urchin</td><td>Parapodia</td></tr>"
    "<tr><td>(iii)</td><td>Obelia</td><td>Metagenesis</td></tr>"
    "<tr><td>(iv)</td><td>Lemur</td><td>Thecodont</td></tr></tbody></table>"),
  opts("(ii), (iii) and (iv)", "only (i) and (iv)", "only (i) and (ii)", "(i), (iii) and (iv)"), ["D"],
  p("Crocodile belongs to class Reptilia and has a four-chambered heart. Lemur teeth are thecodont (embedded in sockets). In <i>Obelia</i>, polyps reproduce medusae asexually and medusae form polyps sexually; this alternation of asexual and sexual phases in the life cycle is called metagenesis."),
  note="Source prints item (iii) as 'Obelia - Thecodont'; corrected to 'Metagenesis' as the printed solution and answer (d) require.")

q(194, "Neural Control and Coordination",
  p("Which one of the following pairs of structures distinguishes a nerve cell from other types of cells?"),
  opts("vacuoles and fibres", "flagellum and modulloary sheath", "nucleus and mitochondria", "perikaryon and dendrites."), ["D"],
  p("The cytoplasm immediately surrounding the nucleus is loaded with protein synthetic machinery and is called perikaryon. Dendrites are usually shorter, tapering and much branched processes. These two are present only in nerve cells."))

q(195, "Biotechnology and its Applications",
  p("In maize, hybrid vigour is exploited by"),
  opts("crossing of two inbred parental lines", "harvesting seeds from the most productive plants", "inducing mutations", "bombarding the seeds with DNA."),
  ["A"], p("Hybrid vigour (heterosis) is exploited by crossing two inbred parental lines."))

q(196, "Human Health and Disease",
  p("Which one of the following is a viral disease of poultry ?"),
  opts("coryza", "new castle disease", "pasteurellosis", "salmonellosis."), ["B"],
  p("Newcastle disease (ND) is a highly contagious, generalised virus disease of domestic poultry and wild birds characterised by gastro-intestinal, respiratory and nervous signs."),
  note="Syllabus: poultry diseases (not in the NEET 2026 syllabus)")

q(197, "Plant Growth and Development",
  p("The wavelength of light absorbed by Pr form of phytochrome is"),
  opts("680 nm", "720 nm", "620 nm", "640 nm"), ["A"],
  p("The Pr form absorbs light between 660 and 680 nm; when it absorbs red light it is converted to the Pfr form."))

q(198, "Biodiversity and Conservation",
  p("Which one of the following is not a bioindicator of water pollution?"),
  opts("blood-worms", "stone flies", "sewage fungus", "sludge-worms."), ["B"], None,
  note="Syllabus: environmental pollution / bioindicators (not in the NEET 2026 syllabus)")

q(199, "Chemical Coordination and Integration",
  p("Feeling the tremors of an earthquake a scared resident of seventh floor of a multistoryed building starts climbing down the stairs rapidly. Which hormone initiated this action ?"),
  opts("adrenaline", "gastrin", "glucagon", "thyroxine"), ["A"],
  p("Adrenaline is commonly called the 'emergency hormone' or the 3F (fear, fight and flight) hormone."))

q(200, "Plant Growth and Development",
  p("“Foolish seedling” disease of rice led to the discovery of"),
  opts("ABA", "2,4-D", "IAA", "GA"), ["D"],
  p("The effect of gibberellins had been known in Japan since early 1800s, where certain rice plants were found to suffer from bakane or foolish seedling disease. Such plants were thin, pale green and longer than healthy plants."))

paper.save()
