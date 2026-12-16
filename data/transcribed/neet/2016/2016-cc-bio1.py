"""NEET (AIPMT) 2016 Phase 1, code C, Biology (Q1 - Q45 as printed, lower half), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cc-bio1")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Principles of Inheritance and Variation",
  p("In a testcross involving F<sub>1</sub> dihybrid flies, more parental-type offspring were produced than the recombinant-type offspring. This indicates :"),
  opts("Both of the characters are controlled by more than one gene.",
       "The two genes are located on two different chromosomes.",
       "Chromosomes failed to separate during meiosis.",
       "The two genes are linked and present on the same chromosome."),
  ["D"],
  p("If a plant with genotype Aa Bb is crossed with aabb then Independent Assortment would result in production of 4 type of offsprings in equal proportion.",
    "Aa Bb gametes: AB, Ab, aB, ab; aa bb gametes: ab",
    "Offspring according to independent assortment: AaBb : Aabb : aaBb : aabb = 1 : 1 : 1 : 1 (parental : recombinant : recombinant : parental)",
    "Since parental percentage is more than recombinants it is due to linkage between genes A and B."))

q(2, "Cell: The Unit of Life",
  p("Water soluble pigments found in plant cell vacuoles are:"),
  opts("Anthocyanins", "Xanthophylls", "Chlorophylls", "Carotenoids"),
  ["A"], p("Anthocyanin is stored in vacuole."))

at(4)

q(3, "Chemical Coordination and Integration",
  p("Which of the following pairs of hormones are <b>not</b> antagonistic (having opposite effects) to each other ?"),
  opts("Relaxin - Inhibin", "Parathormone - Calcitonin", "Insulin - Glucagon", "Aldosterone - Atrial Natriuretic Factor"),
  ["A"],
  p("Parathormone increases blood Ca<sup>2+</sup> level; calcitonin decreases blood Ca<sup>2+</sup> level.",
    "Insulin decreases blood glucose level; glucagon increases blood glucose level.",
    "Aldosterone increases B.P.; ANF decreases B.P.",
    "Relaxin causes pelvic musculature relaxation; inhibin inhibits FSH. So, relaxin and inhibin are not antagonistic."))

q(4, "Cell: The Unit of Life",
  p("Mitochondria and chloroplast are :",
    "(a) semi-autonomous organelles",
    "(b) formed by division of pre-existing organelles and they contain DNA but lack protein synthesizing machinery.",
    "Which one of the following options is correct ?"),
  opts("Both (a) and (b) are false.", "Both (a) and (b) are correct.", "(b) is true but (a) is false.", "(a) is true but (b) is false."),
  ["D"],
  p("Mitochondria and chloroplast have their own ribosomes with help of which they can synthesize protein."))

at(5)

q(5, "Biotechnology: Principles and Processes",
  p("Which of the following is <b>not</b> a feature of the plasmids ?"),
  opts("Single - stranded", "Independent replication", "Circular structure", "Transferable"),
  ["A"], p("Plasmids are double stranded DNA."))

q(6, "Photosynthesis in Higher Plants",
  p("A plant in your garden avoids photorespiratory losses, has improved water use efficiency, shows high rates of photosynthesis at high temperatures and has improved efficiency of nitrogen utilisation. In which of the following physiological groups would you assign this plant ?"),
  opts("Nitrogen fixer", r"\(\mathrm{C_3}\)", r"\(\mathrm{C_4}\)", "CAM"),
  ["C"], p(r"\(\mathrm{C_4}\) plants have high rate of photosynthesis at higher temperature."))

at(6)

q(7, "Photosynthesis in Higher Plants",
  p("Emerson's enhancement effect and Red drop have been instrumental in the discovery of:"),
  opts("Oxidative phosphorylation", "Photophosphorylation and non-cyclic electron transport",
       "Two photosystems operating simultaneously", "Photophosphorylation and cyclic electron transport"),
  ["C"],
  p("Red drop occur due decreased functioning of ps-II beyond 680 nm and when both ps I and ps II are functioning together their is enhancement in quantum yield."))

q(8, "Structural Organisation in Animals",
  p("Which type of tissue correctly matches with its location ?",
    "<table><thead><tr><th></th><th>Tissue</th><th>Location</th></tr></thead><tbody>"
    "<tr><td>(1)</td><td>Cuboidal epithelium</td><td>Lining of stomach</td></tr>"
    "<tr><td>(2)</td><td>Smooth muscle</td><td>Wall of intestine</td></tr>"
    "<tr><td>(3)</td><td>Areolar tissue</td><td>Tendons</td></tr>"
    "<tr><td>(4)</td><td>Transitional epithelium</td><td>Tip of nose</td></tr></tbody></table>"),
  opts("Cuboidal epithelium - Lining of stomach", "Smooth muscle - Wall of intestine",
       "Areolar tissue - Tendons", "Transitional epithelium - Tip of nose"),
  ["B"], None)

q(9, "Organisms and Populations",
  p("When does the growth rate of a population following the logistic model equal zero ? The logistic model is given as dN/dt = rN(1-N/K) :"),
  opts("when death rate is greater than birth rate.", "when N/K is exactly one.",
       "when N nears the carrying capacity of the habitat.", "when N/K equals zero."),
  ["B"],
  p(r"\[\frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right)\]",
    r"\[\frac{dN}{dt} = rN(1 - 1) = 0\]"))

at(7)

q(10, "Sexual Reproduction in Flowering Plants",
  p("Which one of the following statements is <b>not</b> true ?"),
  opts("Stored pollen in liquid nitrogen can be used in the crop breeding programmes",
       "Tapetum helps in the dehiscence of anther",
       "Exine of pollen grains is made up of sporopollenin",
       "Pollen grains of many species cause severe allergies"),
  ["B"], p("Dehiscence of anther occur due to stomium cells of endothecium."))

q(11, "Biological Classification",
  p("Which one of the following statements is <b>wrong</b> ?"),
  opts("Phycomycetes are also called algal fungi.", "Cyanobacteria are also called blue-green algae.",
       "Golden algae are also called desmids.", "Eubacteria are also called false bacteria."),
  ["D"], p("Eubacteria are called true bacteria."))

at(8)

q(12, "Plant Growth and Development",
  p("The <i>Avena</i> curvature is used for bioassay of:"),
  opts("Ethylene", "ABA", r"\(\mathrm{GA_3}\)", "IAA"),
  ["D"], p("<i>Avena</i> curvature bioassay is done to test function of IAA."))

q(13, "Evolution",
  p("Which of the following structures is homologus to the wing of a bird ?"),
  opts("Flipper of Whale", "Dorsal fin of the Shark", "Wing of a Moth", "Hind limb of Rabbit"),
  ["A"], None)

q(14, "Body Fluids and Circulation",
  p("Blood pressure in the pulmonary artery is :"),
  opts("less than that in the venae cavae", "same as that in the aorta",
       "more than that in the carotid", "more than that in the pulmonary vein"),
  ["D"],
  p("Higher blood pressure in pulmonary vein than pulmonary artery is an abnormal condition leading to pulmonary hypertension and pulmonary oedema."))

at(9)

q(15, "Human Reproduction",
  p("Fertilization in humans is practically feasible only if:"),
  opts("the sperms are transported into cervix within 48 hrs of release of ovum in uterus.",
       "the sperms are transported into vagina just after the release of ovum in fallopian tube.",
       "the ovum and sperms are transported simultaneously to ampullary - isthmic junction of the fallopian tube.",
       "the ovum and sperms are transported simultaneously to ampullary - isthmic junction of the cervix."),
  ["B", "C"], None)

q(16, "Cell Cycle and Cell Division",
  p("In meiosis crossing over is initiated at :"),
  opts("Diplotene", "Pachytene", "Leptotene", "Zygotene"),
  ["B"], p("In pachytene recombination nodule is formed after which crossing over occur."))

q(17, "Biological Classification",
  p("Chrysophytes, Euglenoids, Dinoflagellates and slime moulds are included in the kingdom:"),
  opts("Animalia", "Monera", "Protista", "Fungi"),
  ["C"], None)

q(18, "Locomotion and Movement",
  p("Lack of relaxation between successive stimuli in sustained muscle contraction is known as :"),
  opts("Tonus", "Spasm", "Fatigue", "Tetanus"),
  ["D"],
  p("Tonus: low level activity of muscles at rest to maintain posture.",
    "Spasm: sudden involuntary muscle contraction.",
    "Fatigue: decline in muscle activity.",
    "Tetanus: sustained muscle contraction in response to successive stimuli."))

q(19, "Human Reproduction",
  p("Identify the correct statement on 'inhibin' :"),
  opts("Is produced by nurse cells in testes and inhibits the secretion of LH.",
       "Inhibits the secretion of LH, FSH and Prolactin.",
       "Is produced by granulosa cells in ovary and inhibits the secretion of FSH.",
       "Is produced by granulosa cells in ovary and inhibits the secretion of LH."),
  ["C"], None)

at(10)

q(20, "Breathing and Exchange of Gases",
  p("Name the chronic respiratory disorder caused mainly by cigarette smoking:"),
  opts("Respiratory alkalosis", "Emphysema", "Asthma", "Respiratory acidosis"),
  ["B"], None)

q(21, "Principles of Inheritance and Variation",
  p("Which of the following most appropriately describes haemophilia ?"),
  opts("Dominant gene disorder", "Recessive gene disorder", "X-linked recessive gene disorder", "Chromosomal disorder"),
  ["C"],
  p("Gene related with haemophilia is always present on X chromosome and it is recessive gene disorder as it express itself in females when comes an homozygous condition."))

q(22, "Plant Kingdom",
  p("Select the <b>correct</b> statement:"),
  opts("The leaves of gymnosperms are not well adapted to extremes of climate",
       "Gymnosperms are both homosporous and heterosporous",
       "<i>Salvinia, Ginkgo</i> and <i>Pinus</i> all are gymnosperms",
       "<i>Sequoia</i> is one of the tallest trees"),
  ["D"], None)

at(11)

q(23, "Molecular Basis of Inheritance",
  p("Which of the following is required as inducer(s) for the expression of Lac operon?"),
  opts("lactose and galactose", "glucose", "galactose", "lactose"),
  ["D"], p("As lac operon becomes active after inducing lactose but glucose and galactose can't do so."))

q(24, "Principles of Inheritance and Variation",
  p("A tall true breeding garden pea plant is crossed with a dwarf true breeding garden pea plant. When the F<sub>1</sub> plants were selfed the resulting genotypes were in the ratio of :"),
  opts("3 : 1 : : Dwarf : Tall", "1 : 2 : 1 : : Tall homozygous : Tall heterozygous : Dwarf",
       "1 : 2 : 1 : : Tall heterozygous : Tall homozygous : Dwarf", "3 : 1 : : Tall : Dwarf"),
  ["B"], None)

at(12)

q(25, "Biotechnology and its Applications",
  p("Which part of the tobacco plant is infected by <i>Meloidogyne incognita</i> ?"),
  opts("Root", "Flower", "Leaf", "Stem"),
  ["A"], None)

q(26, "Cell Cycle and Cell Division",
  p("Which of the following is not a characteristic feature during mitosis in somatic cells?"),
  opts("Synapsis", "Spindle fibres", "Disappearance of nucleolus", "Chromosome movement"),
  ["A"], p("Synapsis is pairing of homologous chromosomes which occurs during meiosis but it is absent in mitosis."))

q(27, "Human Health and Disease",
  p("Which of the following statements is not true for cancer cells in relation to mutations?"),
  opts("Mutations inhibit production of telomeres.", "Mutations in proto-oncogenes acceleration the cell cycle.",
       "Mutations destroy telomerase inhibitor.", "Mutations inactivate the cell control."),
  ["A"],
  p("Cancer will be caused by increased telomerase activity making the cancerous cells immortal and not by inhibition of telomerase production."))

q(28, "Biological Classification",
  p("One of the major components of cell wall of most fungi is :"),
  opts("Hemicelluloses", "Chitin", "Peptidoglycan", "Cellulose"),
  ["B"], None)

q(29, "Morphology of Flowering Plants",
  p("Cotyledon of maize grain is called :"),
  opts("scutellum", "Plumule", "coleorhiza", "coleoptile"),
  ["A"], p("In maize grains single large shield shaped cotyledon is called scutellum."))

at(13)

q(30, "Ecosystem",
  p("Which of the following would appear as the pioneer organisms on bare rocks ?"),
  opts("Green algae", "Lichens", "Liverworts", "Mosses"),
  ["B"], p("Lichens are pioneer organisms on bare rocks as they corrode the rocks by secreting enzyme and converted into soil."))

q(31, "Human Reproduction",
  p("Changes in GnRH pulse frequency in females is controlled by circulating levels of :"),
  opts("progesterone and inhibin", "estrogen and progesterone", "estrogen and inhibin", "progesterone only"),
  ["B"], p("GnRH pulse frequency is controlled by estrogen and progesterone both after puberty."))

q(32, "Human Health and Disease",
  p("Antivenom injection contains preformed antibodies while polio drops that are administered into the body contain :"),
  opts("Attenuated pathogens", "Activated pathogens", "Harvested antibodies", "Gamma globulin"),
  ["A"], p("OPV is of 2 types: OPV Sabin - live attenuated vaccine; OPV Salk - killed vaccine."))

q(33, "Neural Control and Coordination",
  p("Photosensitive compound in human eye is made up of:"),
  opts("Transducin and Retinene", "Guanosine and Retinol", "Opsin and Retinal", "Opsin and Retinol"),
  ["C"], p("Rhodopsin is made of opsin and retinal."))

q(34, "Anatomy of Flowering Plants",
  p("Specialised epidermal cells surrounding the guard cells are called :"),
  opts("Lenticels", "Complementary cells", "Subsidiary cells", "Bulliform cells"),
  ["C"],
  p("As subsidiary cells and guard cells both are modification of epidermal cells in which guard cells have chloroplasts which is absent in surroundings subsidiary cells."))

at(14)

q(35, "Animal Kingdom",
  p("Which of the following features is not present in the Phylum - Arthropoda?"),
  opts("Jointed appendages", "Chitinous exoskeleton", "Metameric segmentation", "Parapodia"),
  ["D"], p("Parapodia is a characteristic of Annelida."))

q(36, "Breathing and Exchange of Gases",
  p("Reduction in pH of blood will :"),
  opts("release bicarbonate ions by the liver.", "reduce the rate of heart beat.",
       "reduce the blood supply to the brain", "decrease the affinity of hemoglobin with oxygen."),
  ["D"], None)

q(37, "Animal Kingdom",
  p("Which of the following characteristic features always holds true for the corresponding group of animals?",
    "<table><thead><tr><th></th><th>Characteristic feature</th><th>Group of animals</th></tr></thead><tbody>"
    "<tr><td>(1)</td><td>3 - chambered heart with one incompletely divided ventricle</td><td>Reptilia</td></tr>"
    "<tr><td>(2)</td><td>Cartilaginous endoskeleton</td><td>Chondrichthyes</td></tr>"
    "<tr><td>(3)</td><td>Viviparous</td><td>Mammalia</td></tr>"
    "<tr><td>(4)</td><td>Possess a mouth with an upper and a lower jaw</td><td>Chordata</td></tr></tbody></table>"),
  opts("3 - chambered heart with one incompletely divided ventricle - Reptilia",
       "Cartilaginous endoskeleton - Chondrichthyes",
       "Viviparous - Mammalia",
       "Possess a mouth with an upper and a lower jaw - Chordata"),
  ["B"],
  p("Reptilia has an order crocodilia which shows 4 chambered heart. In mammals, prototheria group shows oviparity while metatheria and eutheria show viviparity. Chordates can be gnathostomata and agnatha (without jaws). Only cartilaginous fishes (chondrichthyes) show cartilaginous endoskeleton without exception."))

at(15)

q(38, "Principles of Inheritance and Variation",
  p("Match the terms in Column I with their description in Column II and choose the correct option:",
    "<table><thead><tr><th>Column I</th><th>Column II</th></tr></thead><tbody>"
    "<tr><td>(a) Dominance</td><td>(i) Many genes govern a single character</td></tr>"
    "<tr><td>(b) Codominance</td><td>(ii) In a heterozygous organism only one allele expresses itself</td></tr>"
    "<tr><td>(c) Pleiotropy</td><td>(iii) In a heterozygous organism both alleles express themselves fully</td></tr>"
    "<tr><td>(d) Polygenic inheritance</td><td>(iv) A single gene influences many characters</td></tr></tbody></table>",
    "Code:"),
  opts("(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)",
       "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)"),
  ["C"], None)

q(39, "Biomolecules",
  p("A typical fat molecule is made up of :"),
  opts("Three glycerol and three fatty acid molecules", "Three glycerol molecules and one fatty acid molecule",
       "One glycerol and three fatty acid molecules", "One glycerol and one fatty acid molecule"),
  ["C"], p("Fat is a triglyceride which is made up of 3 molecules of fatty acids and one molecule of glycerol."))

q(40, "Morphology of Flowering Plants",
  p("Proximal end of the filament of stamen is attached to the :"),
  opts("Thalamus or petal", "Anther", "Connective", "Placenta"),
  ["A"], None)

at(16)

q(41, "Biomolecules",
  p("Which one of the following statements is wrong ?"),
  opts("Glycine is a sulphur containing amino acid.", "Sucrose is a disaccharide.",
       "Cellulose is a polysaccharide.", "Uracil is a pyrimidine."),
  ["A"], p("Glycine is the simplest amino acid which is devoid of sulphur content."))

q(42, "Plant Growth and Development",
  p("Water vapour comes out from the plant leaf through the stomatal opening. Through the same stomatal opening carbon dioxide diffuses into the plant during photosynthesis. Reason out the above statements using one of following options :"),
  opts("One process occurs during day time, and the other at night.", "Both processes cannot happen simultaneously.",
       r"Both processes can happen together because the diffusion coefficient of water and \(\mathrm{CO_2}\) is different.",
       "The above processes happen only during nighttime."),
  ["C"], None)

q(43, "Molecular Basis of Inheritance",
  p("A complex of ribosomes attached to a single strand of RNA is known as :"),
  opts("Okazaki fragment", "Polysome", "Polymer", "Polypeptide"),
  ["B"], None)

q(44, "Ecosystem",
  p("Which one of the following is a characteristic feature of cropland ecosystem?"),
  opts("Ecological succession", "Absence of soil organisms", "Least genetic diversity", "Absence of weeds"),
  ["C"], None)

q(45, "Biodiversity and Conservation",
  p("Which of the following is the most important cause of animals and plants being driven to extinction?"),
  opts("Co - extinctions", "Over - exploitation", "Alien species invasion", "Habitat loss and fragmentation"),
  ["D"], None)

paper.save()
