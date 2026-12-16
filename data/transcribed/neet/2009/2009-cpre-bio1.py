"""AIPMT 2009 Preliminary, Biology: Q51 - Q100 as printed, from the easybiologyclass paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at

at(20)

q(51, "Structural Organisation in Animals", p("Which one of the following is correct pairing of a body part and the kind of muscle tissue that moves it ?"),
  opts("Biceps of upper arm &ndash; Smooth muscle fibres", "Abdominal wall &ndash; Smooth muscle",
       "Iris &ndash; Involuntary smooth muscle", "Heart wall &ndash; Involuntary unstriated muscle"),
  ["C"], None,
  note="Answer: the printed solution gives (2), but (3) is correct because the iris is moved by involuntary smooth muscle; the abdominal wall is moved by striated skeletal muscle.")

q(52, "Structural Organisation in Animals", p("The epithelial tissue present on the inner surface of bronchioles and fallopian tubes is:"),
  opts("Glandular", "Ciliated", "Squamous", "Cuboidal"), ["B"], None)

q(53, "Principles of Inheritance and Variation",
  p(img(53, 20, (440, 622, 830, 815), "a pedigree chart: two parents with six children, of whom one son and one daughter are affected, and the third son's marriage to an unaffected woman producing one affected son and two unaffected daughters"),
    "Study the pedigree chart given below:", "What does it show ?"),
  opts("Inheritance of a condition like phenylketonuria as an autosomal recessive trait",
       "The pedigree chart is wrong as this is not possible",
       "Inheritance of a recessive sex-linked disease like haemophilia",
       "Inheritance of a sex-linked inborn error of metabolism like phenylketonuria"),
  ["A"],
  p("Parents need to be heterozygous as two of their children are known to be sufferers of the disease. It cannot be recessive sex-linked inheritance because then the male parent would also be a sufferer."))

at(21)

q(54, "Plant Growth and Development", p("Manganese is required in:"),
  opts("Plant cell wall formation", "Photolysis of water during photosynthesis", "Chlorophyll synthesis", "Nucleic acid synthesis"),
  ["B"], None)

q(55, "Biotechnology: Principles and Processes", p("Polyethylene glycol method is used for:"),
  opts("Biodiesel production", "Seedless fruit production", "Energy production from sewage", "Gene transfer without a vector"),
  ["D"], None)

q(56, "Morphology of Flowering Plants",
  p("The floral formula &oplus; &#9893; K<sub>(5)</sub> C<sub>(5)</sub> A<sub>5</sub> <u>G</u><sub>(2)</sub> is that of:"),
  opts("Soybean", "Sunnhemp", "Tobacco", "Tulip"), ["C"],
  p("Soyabean and Sunnhemp have monocarpellary pistil and tulip has trimerous flower and perianth."))

q(57, "Animal Kingdom", p("Which one of the following groups of animals is bilaterally symmetrical and triploblastic ?"),
  opts("Aschelminthes (round worms)", "Ctenophores", "Sponges", "Coelenterates (Cnidarians)"), ["A"], None)

q(58, "Biotechnology: Principles and Processes", p("Which one of the following is commonly used in transfer of foreign DNA into crop plants ?"),
  opts("<i>Meloidogyne incognita</i>", "<i>Agrobacterium tumefaciens</i>", "<i>Penicillium expansum</i>", "<i>Trichoderma harzianum</i>"),
  ["B"], None)

q(59, "Human Reproduction", p("Which one of the following is the correct matching of the events occurring during menstrual cycle ?"),
  opts("Proliferative phase : Rapid regeneration of myometrium and maturation of Graafian follicle.",
       "Development of corpus luteum : Secretory phase and increased secretion of progesterone.",
       "Menstruation : breakdown of myometrium and ovum not fertilised.",
       "Ovulation : LH and FSH attain peak level and sharp fall in the secretion of progesterone."),
  ["B"], None)

at(22)

q(60, "Biological Classification", p("Which one is the wrong pairing for the disease and its causal organism ?"),
  opts("Black rust of wheat &ndash; <i>Puccinia graminis</i>", "Loose smut of wheat &ndash; <i>Ustilago nuda</i>",
       "Root-knot of vegetables &ndash; <i>Meloidogyne</i> sp", "Late blight of potato &ndash; <i>Alternaria solani</i>"),
  ["D"], None)

q(61, "Biodiversity and Conservation", p("Global agreement in specific control strategies to reduce the release of ozone depleting substances, was adopted by:"),
  opts("The Montreal Protocol", "The Koyoto Protocol", "The Vienna Convention", "Rio de Janeiro Conference"), ["A"], None)

q(62, "Biotechnology and its Applications", p("What is true about Bt toxin ?"),
  opts("Bt protein exists as active toxin in the <i>Bacillus</i>.",
       "The activated toxin enters the ovaries of the pest to sterilise it and thus prevent its multiplication.",
       "The concerned <i>Bacillus</i> has antitoxins.",
       "The inactive protoxin gets converted into active form in the insect gut."),
  ["D"], None)

q(63, "Animal Kingdom", p("<i>Peripatus</i> is a connecting link between:"),
  opts("Mollusca and Echinodermata", "Annelida and Arthropoda", "Coelenterata and Porifera", "Ctenophora and Platyhelminthis"),
  ["B"], None)

q(64, "Biological Classification", p("T.O. Diener discovered a:"),
  opts("Free infectious DNA", "Infectious protein", "Bacteriophage", "Free infectious RNA"), ["D"],
  p("T.O. Diener discovered viroid which is free infectious RNA."))

at(23)

q(65, "Human Reproduction", p("Seminal plasma in humans is rich in:"),
  opts("fructose and calcium but has no enzymes", "glucose and certain enzymes but has no calcium",
       "fructose and certain enzymes but poor in calcium", "fructose, calcium and certain enzymes"),
  ["D"], None,
  note="Answer: the printed solution gives (3), but (4) is correct because seminal plasma is rich in fructose, calcium and certain enzymes (NCERT).")

q(66, "Morphology of Flowering Plants", p("A fruit developed from hypanthodium inflorescence is called:"),
  opts("Sorosis", "Syconus", "Caryopsis", "Hesperidium"), ["B"], None)

q(67, "Structural Organisation in Animals", p("The cell junctions called tight, adhering and gap junctions are found in:"),
  opts("Connective tissue", "Epithelial tissue", "Neural tissue", "Muscular tissue"), ["B"], None)

q(68, "Excretory Products and their Elimination", p("What will happen if the stretch receptors of the urinary bladder wall are totally removed ?"),
  opts("Micturition will continue", "Urine will continue to collect normally in the bladder",
       "There will be no micturition", "Urine will not collect in the bladder"),
  ["C"], None)

q(69, "Structural Organisation in Animals", p("If a live earthworm is pricked with a needle on its outer surface without damaging its gut, the fluid that comes out is:"),
  opts("coelomic fluid", "haemolymph", "slimy mucus", "excretory fluid"), ["A"], None)

at(24)

q(70, "Body Fluids and Circulation", p("The most popularly known blood grouping is the ABO grouping. It is named ABO and not ABC, because &ldquo;O&rdquo; in it refers to having:"),
  opts("overdominance of this type on the genes for A and B types", "one antibody only &ndash; either anti-A or anti-B on the RBCs",
       "no antigens A and B on RBCs", "other antigens besides A and B on RBCs"), ["C"], None)

q(71, "Plant Growth and Development", p("One of the synthetic auxin is:"),
  opts("IAA", "GA", "IBA", "NAA"), ["D"], None)

q(72, "Human Health and Disease", p("A person likely to develop tetanus is immunised by administering:"),
  opts("Preformed antibodies", "Wide spectrum antibiotics", "Weakened germs", "Dead germs"),
  ["A"], None,
  note="Answer: the printed solution gives (3), but (1) is correct because a person already exposed (wounded) is given preformed antibodies (antitetanus serum) for immediate passive immunity; the printed toxoid argument is not 'weakened germs'.")

q(73, "Neural Control and Coordination", p("Alzheimer disease in humans is associated with the deficiency of:"),
  opts("glutamic acid", "acetylcholine", "gamma aminobutyric acid (GABA)", "dopamine"), ["B"], None)

q(74, "Microbes in Human Welfare", p("Biochemical Oxygen Demand (BOD) in a river water:"),
  opts("has no relationship with concentration of oxygen in the water.", "gives a measure of <i>salmonella</i> in the water.",
       "increases when sewage gets mixed with river water.", "remains unchanged when algal bloom occurs."),
  ["C"], None)

at(25)

q(75, "Biotechnology and its Applications", p("The genetic defect &ndash; adenosine deaminase (ADA) deficiency may be cured <b>permanently</b> by:"),
  opts("administering adenosine deaminase activators.", "introducing bone marrow cells producing ADA into cells at early embryonic stages.",
       "enzyme replacement therapy.", "periodic infusion of genetically engineered lymphocytes having functional ADA cDNA."),
  ["B"], None)

q(76, "Body Fluids and Circulation", p("Compared to blood our lymph has:"),
  opts("plasma without proteins", "more WBCs and no RBCs", "more RBCs and less WBCs", "no plasma"), ["B"], None)

q(77, "Principles of Inheritance and Variation", p("Sickle cell anemia is:"),
  opts("caused by substitution of valine by glutamic acid in the beta globin chain of haemoglobin",
       "caused by a change in a single base pair of DNA",
       "characterized by elongated sickle like RBCs with a nucleus", "an autosomal linked dominant trait"),
  ["B"], None)

q(78, "Microbes in Human Welfare", p("Which of the following plant species you would select for the production of bioethanol ?"),
  opts("<i>Zea mays</i>", "<i>Pongamia</i>", "<i>Jatropha</i>", "<i>Brassica</i>"),
  ["A"], None,
  note="Answer: the printed solution gives (3), but (1) is correct because maize (sugar/starch crop) is the source of bioethanol; Jatropha, Pongamia and Brassica yield oils for biodiesel.")

q(79, "Human Health and Disease", p("When breast feeding is replaced by less nutritive food low in proteins and calories; the infants below the age of one year are likely to suffer from:"),
  opts("Rickets", "Kwashiorkor", "Pellagra", "Marasmus"),
  ["D"], None,
  note="Answer: the printed solution gives (2), but (4) is correct because marasmus results from deficiency of both proteins and calories in infants below one year; kwashiorkor is protein deficiency alone.")

at(26)

q(80, "Structural Organisation in Animals", p("A young infant may be feeding entirely on mother's milk which is white in colour but the stools which the infant passes out is quite yellowish. What is this yellow colour due to ?"),
  opts("Bile pigments passed through bile juice", "Undigested milk protein casein", "Pancreatic juice poured into duodenum", "Intestinal juice"),
  ["A"], None)

q(81, "Biodiversity and Conservation", p("Which one of the following has maximum genetic diversity in India?"),
  opts("Mango", "Wheat", "Tea", "Teak"),
  ["A"], None,
  note="Answer: the printed solution gives (2), but (1) is correct because India has about 1000 varieties of mango, the standard NCERT example of high genetic diversity.")

q(82, "Biological Classification", p("Oxygenic photosynthesis occurs in:"),
  opts("<i>Oscillatoria</i>", "<i>Rhodospirillum</i>", "<i>Chlorobium</i>", "<i>Chromatium</i>"), ["A"], None)

q(83, "Cell: The Unit of Life", p("There is no DNA in:"),
  opts("Mature RBCs", "A mature spermatozoan", "Hair root", "An enucleated ovum"), ["A"],
  p("An enucleated ovum has DNA in mitochondria."))

q(84, "Cell Cycle and Cell Division",
  p("Given below is a schematic break-up of the phases / stages of cell cycle:",
    img(84, 26, (555, 950, 735, 1178), "a circular cell cycle diagram with Interphase and Mitosis, the mitotic segment divided into parts labelled A, B and C, and the interphase segment labelled D"),
    "Which one of the following is the <b>correct</b> indication of the stage/phase in the cell cycle ?"),
  opts("C-Karyokinesis", "D-Synthetic phase", "A-Cytokinesis", "B-Metaphase"), ["B"], None)

at(27)

q(85, "Biodiversity and Conservation", p("Tiger is <b>not</b> a resident in which one of the following national park ?"),
  opts("Sunderbans", "Gir", "Jim Corbett", "Ranthambhor"), ["B"], None)

q(86, "Structural Organisation in Animals", p("Which one of the following statements is <b>true</b> regarding digestion and absorption of food in humans ?"),
  opts("Fructose and amino acids are absorbed through intestinal mucosa with the help of carrier ions like Na<sup>+</sup>.",
       "Chylomicrons are small lipoprotein particles that are transported from intestine into blood capillaries.",
       "About 60% of starch is hydrolysed by salivary amylase in our mouth.",
       "Oxyntic cells in our stomach secrete the proenzyme pepsinogen."),
  ["A"], None)

q(87, "Cell Cycle and Cell Division", p("Synapsis occurs between:"),
  opts("mRNA and ribosomes", "spindle fibres and centromere", "two homologous chromosomes", "a male and a female gamete"), ["C"], None)

q(88, "Human Reproduction",
  p(img(88, 27, (520, 862, 780, 1040), "a diagrammatic sketch of a portion of the human male reproductive system with parts labelled A, B, C and D"),
    "Given below is a diagrammatic sketch of a portion of human male reproductive system. Select the correct set of the names of the parts labelled A, B, C, D."),
  opts("A: vas deferens; B: seminal vesicle; C: prostate; D: bulbourethral gland",
       "A: vas deferens; B: seminal vesicle; C: bulbourethral gland; D: prostate",
       "A: ureter; B: seminal vesicle; C: prostate; D: bulbourethral gland",
       "A: ureter; B: prostate; C: seminal vesicle; D: bulbourethral gland"),
  ["A"], None)

at(28)

q(89, "Molecular Basis of Inheritance", p("What is <b>not</b> true for genetic code?"),
  opts("It is nearly universal", "It is degenerate", "It is unambiguous", "A codon in mRNA is read in a non-contiguous fashion"), ["D"], None)

q(90, "Plant Kingdom", p("Which one of the following plants is monoecious?"),
  opts("<i>Pinus</i>", "<i>Cycas</i>", "Papaya", "<i>Marchantia</i>"), ["A"], None)

q(91, "Photosynthesis in Higher Plants", p("Cyclic photophosphorylation results in the formation of"),
  opts("ATP and NADPH", "ATP, NADPH and O<sub>2</sub>", "ATP", "NADPH"), ["C"], None)

q(92, "Human Health and Disease", p("The letter T in T-lymphocyte refers to:"),
  opts("Thalamus", "Tonsil", "Thymus", "Thyroid"), ["C"], None)

q(93, "Human Reproduction", p("Foetal ejection reflex in human female is induced by:"),
  opts("release of oxytocin from pituitary", "fully developed foetus and placenta",
       "differentiation of mammary glands", "pressure exerted by amniotic fluid"), ["B"], None)

q(94, "Anatomy of Flowering Plants", p("Anatomically fairly old dicotyledonous root is distinguished from the dicotyledonous stem by"),
  opts("Absence of secondary phloem", "Presence of cortex", "Position of protoxylem", "Absence of secondary xylem"), ["C"], None)

q(95, "Cell: The Unit of Life", p("Plasmodesmata are :"),
  opts("Locomotory structures", "Membranes connecting the nucleus with plasmalemma", "Connections between adjacent cells",
       "Lignified cemented layers between cells"), ["C"], None)

at(30)

q(96, "Molecular Basis of Inheritance", p("Removal of introns and joining the exons in a defined order in a transcription unit is called:"),
  opts("Tailing", "Transformation", "Capping", "Splicing"), ["D"], None)

q(97, "The Living World", p("Phylogenetic system of classification is based on :"),
  opts("Morphological features", "Chemical constituents", "Floral characters", "Evolutionary relationships"), ["D"], None)

q(98, "Neural Control and Coordination", p("Which part of human brain is concerned with the regulation of body temperature?"),
  opts("Cerebellum", "Cerebrum", "Hypothalamus", "Medulla Oblongata"), ["C"], None)

q(99, "Molecular Basis of Inheritance", p("Semiconservative replication of DNA was first demonstrated in:"),
  opts("<i>Escherichia coli</i>", "<i>Streptococcus pneumoniae</i>", "<i>Salmonella typhimurium</i>", "<i>Drosophila melanogaster</i>"), ["A"], None)

q(100, "Animal Kingdom", p("Which one of the following pairs of animals comprises 'jawless fishes'?"),
  opts("Mackerals and Rohu", "Lampreys and hag fishes", "Guppies and hag fishes", "Lampreys and eels"), ["B"], None)

paper.save()
