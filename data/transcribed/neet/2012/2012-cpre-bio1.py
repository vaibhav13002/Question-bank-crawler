"""AIPMT 2012 Preliminary (1 Apr 2012), code D, Biology Q51 - Q100 as printed, from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(51, "Human Health and Disease", p("Motile zygote of <i>Plasmodium</i> occurs in :"),
  opts("Gut of female <i>Anopheles</i>", "Salivary glands of <i>Anopheles</i>", "Human RBCs", "Human liver"), ["A"],
  p("Fertilisation and development take place in the female mosquito's intestine."))

q(52, "Neural Control and Coordination", p("The human hind brain comprises three parts, one of which is :"),
  opts("Spinal cord", "Corpus callosum", "Cerebellum", "Hypothalamus"), ["C"],
  p("The hindbrain comprises pons, cerebellum and medulla (also called the medulla oblongata)."))

q(53, "Neural Control and Coordination",
  p("Which part of the human ear plays no role in hearing as such but is otherwise very much required ?"),
  opts("Eustachian tube", "Organ of corti", "Vestibular apparatus", "Ear ossicles"), ["C"],
  p("The crista and macula are the specific receptors of the vestibular apparatus responsible for maintenance of balance of the body and posture. These play no role in hearing."))

q(54, "Microbes in Human Welfare",
  p("The most abundant prokaryotes helpful to humans in making curd from milk and in production of antibiotics are the ones categorised as :"),
  opts("Cyanobacteria", "Archaebacteria", "Chemosynthetic autotrophs", "Heterotrophic bacteria"), ["D"], None)

q(55, "Human Reproduction", p("Which one of the following statements is false in respect of viability of mammalian sperm ?"),
  opts("Sperm is viable for only up to 24 hours.",
       "Survival of sperm depends on the pH of the medium and is more active in alkaline medium.",
       "Viability of sperm is determined by its motility.", "Sperms must be concentrated in a thick suspension"),
  ["D"], None)

q(56, "Evolution",
  p("Evolution of different species in a given area starting from a point and spreading to other geographical areas is known as :"),
  opts("Adaptive radiation", "Natural selection", "Migration", "Divergent evolution"), ["A"],
  p("Process of evolution of different species in a given area starting from a point and radiating to other area of geography (habitats) is called adaptive radiations.",
    "Example : Darwin's finches, Australian marsupials."))

at(25)

q(57, "Reproductive Health",
  p(img(57, 25, (440, 135, 820, 340), "diagram of the female reproductive tract with both fallopian tubes ligated and cut"),
    "What is the figure given below showing in particular ?"),
  opts("Ovarian cancer", "Uterine cancer", "Tubectomy", "Vasectomy"), ["C"],
  p("This procedure of ligating and cutting fallopian tubes is called tubectomy."))

q(58, "Ecosystem",
  p("In an area where DDT had been used extensively, the population of birds declined significantly because:"),
  opts("birds stopped laying eggs", "earthworms in the area got eradicated", "cobras were feeding exclusively on birds",
       "many of the birds laid, did not hatch"), ["D"],
  p("High concentration of DDT disturbs calcium metabolism in birds which caused thinning of eggshell and their premature breaking."))

q(59, "Biotechnology: Principles and Processes",
  p("The figure below is the diagrammatic representation of the <i>E.coli</i> vector pBR 322. Which one of the given options correctly identifies its certain component (s) ?",
    img(59, 25, (460, 790, 820, 1090), "circular map of plasmid pBR322 with EcoR I, Cla I, Hind III, BamH I, Sal I, Pvu II, Pvu I, Pst I sites and the amp R, tet R, ori and rop regions marked", level=200)),
  opts("ori - original restriction enzyme", "rop - reduced osmotic pressure", "Hind III, EcoRI - selectable markers",
       r"amp<sup>R</sup>, tet<sup>R</sup> - antibiotic resistance genes"), ["D"],
  p("In pBR 322, ori represents the site of origin of replication; rop represents those proteins that take part in replication of the plasmid; Hind III and EcoRI are recognition sites of restriction endonucleases; amp<sup>R</sup> and tet<sup>R</sup> are the antibiotic resistance gene parts."))

q(60, "Anatomy of Flowering Plants", p("The common bottle cork is a product of :"),
  opts("Dermatogen", "Phellogen", "Xylem", "Vascular Cambium"), ["B"],
  p("Common bottle cork (<i>Quercus suber</i>, oak tree) contains suberin. Phellogen forms cork towards the outside and phelloderm towards the inner side."))

at(26)

q(61, "Human Health and Disease", p("Widal Test is carried out to test :"),
  opts("Malaria", "Diabetes mellitus", "HIV/ AIDS", "Typhoid fever"), ["D"], p("Widal test is used to diagnose typhoid fever."))

q(62, "Biotechnology and its Applications", p("Which part would be most suitable for raising virus-free plants for micropropagation ?"),
  opts("Bark", "Vascular tissue", "Meristem", "Node"), ["C"], p("Meristem has higher concentration of auxin and is free from virus."))

q(63, "Biodiversity and Conservation", p("Which one of the following is a wrong statement ?"),
  opts("Most of the forests have been lost in tropical areas.", "Ozone in upper part of atmosphere is harmful to animals.",
       "Greenhouse effect is a natural phenomenon.", "Eutrophication is a natural phenomenon in freshwater bodies."), ["B"],
  p("Upper part of atmosphere (stratosphere) produces good ozone."))

q(64, "Anatomy of Flowering Plants", p("Companion cells are closely associated with :"),
  opts("Sieve elements", "Vessel elements", "Trichomes", "Guard cells"), ["A"],
  p("Companion cells are connected with sieve elements by complex plasmodesmata."))

q(65, "Human Health and Disease", p("Common cold differs from pneumonia in, that :"),
  opts("Pneumonia is a communicable disease whereas the common cold is a nutritional deficiency disease.",
       "Pneumonia can be prevented by a live attenuated bacterial vaccine whereas the common cold has no effective vaccine.",
       "Pneumonia is caused by a virus while the common cold is caused by the bacterium <i>Haemophilus influenzae</i>.",
       "Pneumonia pathogen infects alveoli whereas the common cold affects nose and respiratory passage but not the lungs."),
  ["D"], None)

q(66, "Animal Kingdom", p("<i>Pheretima</i> and its close relatives derive nourishment from :"),
  opts("sugarcane roots", "decaying fallen leaves and soil organic matter.", "soil insects",
       "small pieces of fresh fallen leaves of maize, etc."), ["B"],
  p("Earthworm derives its nutrition from decaying fallen leaves and soil organic matter."))

at(27)

q(67, "Molecular Basis of Inheritance", p("Removal of RNA polymerase III from nucleoplasm will affect the synthesis of :"),
  opts("t RNA", "hn RNA", "m RNA", "r RNA"), ["A"], p("RNA polymerase-III forms t-RNA in eukaryotes."))

q(68, "Photosynthesis in Higher Plants", p(r"A process that makes important difference between C<sub>3</sub> and C<sub>4</sub> plants is :"),
  opts("Transpiration", "Glycolysis", "Photosynthesis", "Photorespiration"), ["D"],
  p(r"Photorespiration is absent in C<sub>4</sub> plants."))

q(69, "Biotechnology: Principles and Processes", p("PCR and Restriction Fragment Length Polymorphism are the methods for :"),
  opts("Study of enzymes", "Genetic transformation", "DNA sequencing", "Genetic Fingerprinting"), ["D"],
  p("PCR is used in amplification of DNA segment and in genetic fingerprinting."))

q(70, "Plant Growth and Development", p("Best defined function of Manganese in green plants is :"),
  opts("Photolysis of water", "Calvin cycle", "Nitrogen fixation", "Water absorption"), ["A"],
  p("Mn<sup>++</sup> and Cl<sup>-</sup> are important inorganic elements for photolysis of water in the light reaction of photosynthesis."))

q(71, "Microbes in Human Welfare", p("Measuring Biochemical Oxygen Demand (BOD) is a method used for :"),
  opts("estimating the amount of organic matter in sewage water.", "working out the efficiency of oil driven automobile engines.",
       r"measuring the activity of <i>Saccharomyces cerevisiae</i> in producing curd on a commercial scale.",
       "working out the efficiency of R.B.Cs. about their capacity to carry oxygen."), ["A"],
  p(r"BOD is a measure of organic matter present in water. It refers to the amount of O<sub>2</sub> consumed by microbes to decompose all the organic matter in 1 L of water at 20 °C for 5 days."))

at(28)

q(72, "Molecular Basis of Inheritance", p("Which one of the following is not a part of a transcription unit in DNA ?"),
  opts("The inducer", "A terminator", "A promoter", "The structural gene"), ["A"],
  p("Transcription unit consists of promoter, structural gene and terminator."))

q(73, "Body Fluids and Circulation",
  p("A certain road accident patient with unknown blood group needs immediate blood transfusion. His one doctor friend at once offers his blood. What was the blood group of the donor ?"),
  opts("Blood group B", "Blood group AB", "Blood group O", "Blood group A"), ["C"], p("Blood group O acts as universal donor."))

q(74, "Biotechnology and its Applications",
  p("Consumption of which one of the following foods can prevent the kind of blindness associated with vitamin 'A' deficiency ?"),
  opts("'Flavr Savr' tomato", "Canola", "Golden rice", "Bt-Brinjal"), ["C"],
  p("Golden rice is a vitamin A rich variety developed by recombinant DNA technology and used in the treatment of vitamin A deficiency."))

q(75, "Excretory Products and their Elimination",
  p("The maximum amount of electrolytes and water (70 - 80 percent) from the glomerular filtrate is reabsorbed in which part of the nephron ?"),
  opts("Ascending limb of loop of Henle", "Distal convoluted tubule", "Proximal convoluted tubule", "Descending limb of loop of Henle"), ["C"],
  p(r"Nearly all the essential nutrients, and 70-80 percent of electrolytes and H<sub>2</sub>O are reabsorbed by proximal convoluted tubules."))

q(76, "Sexual Reproduction in Flowering Plants", p("Both, autogamy and geitonogamy are prevented in -"),
  opts("Papaya", "Cucumber", "Castor", "Maize"), ["A"],
  p("Papaya is dioecious so it prevents both autogamy and geitonogamy (methods of self pollination)."))

q(77, "Morphology of Flowering Plants", p("Placentation in tomato and lemon is"),
  opts("Parietal", "Free central", "Marginal", "Axile"), ["D"],
  p("Parietal: Ex. Mustard. Free central: Ex. Primula and Dianthus. Marginal: Ex. Pea. Axile: Ex. Tomato, lemon, China rose."))

at(29)

q(78, "Chemical Coordination and Integration",
  p("A person entering an empty room suddenly finds a snake right in front on opening the door. Which one of the following is likely to happen in his neuro-hormonal control system ?"),
  opts("Sympathetic nervous system is activated releasing epinephrine and norepinephrine from adrenal medulla.",
       "Neurotransmitters diffuse rapidly across the cleft and transmit a nerve impulse.",
       "Hypothalamus activates the parasympathetic division of brain.",
       "Sympathetic nervous system is activated releasing epinephrine and norepinephrine from adrenal cortex."), ["A"],
  p("Epinephrine and norepinephrine are secreted by adrenal medulla in response to stress of any kind and during emergency situations and are called emergency hormones or hormones of fight or flight."))

q(79, "Ecosystem", p("Which one of the following is not a gaseous biogeochemical cycle in ecosystem ?"),
  opts("Sulphur cycle", "Phosphorus cycle", "Nitrogen cycle", "Carbon cycle"), ["B"], p("Phosphorus cycle - purely sedimentary cycle."))

q(80, "Biotechnology: Principles and Processes", p("A single strand of nucleic acid tagged with a radioactive molecule is called :"),
  opts("Vector", "Selectable marker", "Plasmid", "Probe"), ["D"],
  p("Probe - a 15-30 long radioactive/non-radioactive segment of DNA/RNA that is used in hybridization with a DNA segment."))

q(81, "Evolution",
  p("Which one of the following options gives one correct example each of convergent evolution and divergent evolution?"),
  opts("Convergent evolution: Eyes of octopus and mammals; Divergent evolution: Bones of forelimbs of vertebrates",
       "Convergent evolution: Thorns of Bougainvillia and tendrils of <i>Cucurbita</i>; Divergent evolution: Wings of butterflies and birds",
       "Convergent evolution: Bones of forelimbs of vertebrates; Divergent evolution: Wings of butterfly and birds",
       "Convergent evolution: Thorns of Bougainvillia and tendrils of <i>Cucurbita</i>; Divergent evolution: Eyes of Octopus and mammals"),
  ["A"],
  p("Divergent evolution : Bones of forelimbs of vertebrates.", "Convergent evolution : Eyes of octopus and mammals."))

at(30)

q(82, "Sexual Reproduction in Flowering Plants",
  p("An organic substance that can withstand environmental extremes and cannot be degraded by any enzyme is :"),
  opts("Cuticle", "Sporopollenin", "Lignin", "Cellulose"), ["B"],
  p("Sporopollenin is a fatty substance present in pollen wall and provides resistance against extreme conditions like high temperature, acid, bases."))

q(83, "Plant Kingdom", p("<i>Cycas</i> and <i>Adiantum</i> resemble each other in having:"),
  opts("Seeds", "Motile Sperms", "Cambium", "Vessels"), ["B"],
  p("Motile sperms are found in both <i>Cycas</i> and <i>Adiantum</i>. Seeds and cambium are quite common in gymnosperms but absent in pteridophytes."))

q(84, "Evolution", p("What was the most significant trend in the evolution of modern man (<i>Homo sapiens</i>) from his ancestors ?"),
  opts("Shortening of jaws", "Binocular vision", "Increasing cranial capacity", "Upright posture"), ["D"], None)

q(85, "Morphology of Flowering Plants", p("Cymose inflorescence is present in :"),
  opts("<i>Solanum</i>", "<i>Sesbania</i>", "<i>Trifolium</i>", "<i>Brassica</i>"), ["A"], None)

q(86, "Cell: The Unit of Life", p("Ribosomal RNA is actively synthesized in"),
  opts("Lysosomes", "Nucleolus", "Nucleoplasm", "Ribosomes"), ["B"], None)

q(87, "Cell Cycle and Cell Division", p("During gamete formation, the enzyme recombinase participates during"),
  opts("Metaphase - I", "Anaphase - II", "Prophase - I", "Prophase - II"), ["C"], None)

q(88, "Ecosystem", p("Identify the possible link \"A\" in the following food chain :", "Plant \u2192 insect - frog \u2192 \"A\" \u2192 Eagle"),
  opts("Rabbit", "Wolf", "Cobra", "Parrot"), ["C"], None)

q(89, "Morphology of Flowering Plants", p("Phyllode is present in :"),
  opts("<i>Asparagus</i>", "<i>Euphorbia</i>", "Australian <i>Acacia</i>", "<i>Opuntia</i>"), ["C"], None)

at(31)

q(90, "Ecosystem",
  p("Given below is an imaginary pyramid of numbers. What could be one of the possibilities about certain organisms at some of the different levels ?",
    img(90, 31, (310, 200, 690, 400), "pyramid of numbers with levels PP (1), PC (500), SC (50) and TC (10)")),
  opts('Level PC is "insects" and level SC is "small insectivorous birds".',
       'Level PP is "phytoplanktons" in sea and "Whale" on top level TC',
       'Level one PP is "pipal trees" and the level SC is "sheep".',
       'Level PC is "rats" and level SC is "cats".'), ["A"], None)

q(91, "Microbes in Human Welfare", p("<i>Monascus purpureus</i> is a yeast used commercially in the production of :"),
  opts("ethanol", "streptokinase for removing clots from the blood vessels.", "Citric acid", "blood cholesterol lowering statins"), ["D"],
  p("<i>Monascus purpureus</i> is a yeast used in the production of statins which are blood cholesterol lowering agents."))

q(92, "Photosynthesis in Higher Plants", p("The correct sequence of cell organelles during photorespiration is :"),
  opts("Chloroplast, Golgibodies, mitochondria", "Chloroplast, Rough Endoplasmic reticulum, Dictyosomes",
       "Chloroplast, mitochondria, peroxisome", "Chloroplast, vacuole, peroxisome"), ["C"], None)

q(93, "Plant Growth and Development", p("Which one of the following is correctly matched ?"),
  opts("Passive transport of nutrients - ATP", "Apoplast - Plasmodesmata", "Potassium - Readily immobilisation",
       "Bakane of rice seedlings - F. Skoog"), ["C"], None)

at(32)

q(94, "Principles of Inheritance and Variation",
  p("A normal visioned man whose father was colour blind, marries a woman whose father was also colour blind. They have their first child as a daughter. What are the chance that this child would be colour blind ?"),
  opts("100%", "zero percent", "25%", "50 %"), ["B"], None)

q(95, "Human Reproduction", p("Signals for parturition originate from :"),
  opts("Both placenta as well as fully developed foetus", "Oxytocin released from maternal pituitary", "Placenta only",
       "Fully developed foetus only"), ["A"],
  p("Signals for parturition originate from both placenta and foetus (foetal ejection reflex)."))

q(96, "Microbes in Human Welfare", p("A patient brought to a hospital with myocardial infarction is normally immediately given :"),
  opts("Penicillin", "Streptokinase", "Cyclosporin-A", "Statins"), ["B"],
  p("Streptokinase is immediately given to dissolve the thrombus causing myocardial infarction."))

q(97, "Human Health and Disease", p("Which one of the following is not a property of cancerous cells whereas the remaining three are ?"),
  opts("They compete with normal cells for vital nutrients.", "They do not remain confined in the area of formation.",
       "They divide in an uncontrolled manner", "They show contact inhibition."), ["D"],
  p("Contact inhibition is a property of normal cells, not of cancer cells."))

q(98, "Morphology of Flowering Plants", p("The gynoecium consists of many free pistils in flowers of"),
  opts("<i>Aloe</i>", "Tomato", "<i>Papaver</i>", "<i>Michelia</i>"), ["D"], None)

q(99, "Ecosystem", p("Which one of the following is not a functional unit of an ecosystem"),
  opts("Energy flow", "Decomposition", "Productivity", "Stratification"), ["D"], None)

q(100, "Human Reproduction",
  p("In a normal pregnant woman, the amount of total gonadotropin activity was assessed. The result expected was"),
  opts("High level of circulating FSH and LH in the uterus to stimulate implantation of the embryo",
       "High level of circulating HCG to stimulate endometrial thickening",
       "High level of FSH and LH in uterus to stimulate endometrical thickening",
       "High level of circulating HCG to stimulate estrogen and progesterone synthesis"), ["D"], None)

paper.save()
