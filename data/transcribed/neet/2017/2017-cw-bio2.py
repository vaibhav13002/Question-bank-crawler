"""NEET (UG) 2017, 7 May, code W, Biology upper half (Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-cw-bio2")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(46, "Microbes in Human Welfare", p("Which of the following in sewage treatment removes suspended solids?"),
  opts("Tertiary treatment", "Secondary treatment", "Primary treatment", "Sludge treatment"), ["C"], None)

at(17)

q(47, "Plant Kingdom", p("Select the mismatch:"),
  opts("<i>Pinus</i> - Dioecious", "<i>Cycas</i> - Dioecious", "<i>Salvinia</i> - Heterosporous", "<i>Equisetum</i> - Homosporous"),
  ["A"], None)

q(48, "Biotechnology: Principles and Processes",
  p("What is the criterion for DNA fragments movement on agarose gel during gel electrophoresis?"),
  opts("The larger the fragment size, the farther it moves", "The smaller the fragment size, the farther it moves",
       "Positive charged fragments move to farther end.", "Negatively charged fragments do not move"),
  ["B"], "During electrophoresis, DNA is filtered through pores, based on size. It moves toward anode.")

q(49, "Morphology of Flowering Plants", p("In <i>Bougainvillea</i> thorns are the modification of:"),
  opts("Stipules", "Adventitious root", "Stem", "Leaf"), ["C"], None)

at(18)

q(50, "Molecular Basis of Inheritance", p("The association of histone H1 with a nucleosome indicates:"),
  opts("Transcription is occurring", "DNA replication is occurring", "The DNA is condensed into a Chromatin Fibre",
       "The DNA double helix is exposed."), ["C"], None)

q(51, "Chemical Coordination and Integration", p("A temporary endocrine gland in the human body is:"),
  opts("Pineal gland", "Corpus cardiacum", "Corpus luteum", "Corpus allatum"), ["C"], None)

q(52, "Plant Growth and Development", p("Select the mismatch:"),
  opts("<i>Frankia</i> - <i>Alnus</i>", "<i>Rhodospirillum</i> - Mycorrhiza", "<i>Anabaena</i> - nitrogen fixer",
       "<i>Rhizobium</i> - Alfalfa"), ["B"], None)

q(53, "Chemical Coordination and Integration", p("GnRH, a hypothalamic hormone, needed in reproduction, acts on:"),
  opts("anterior pituitary gland and stimulates secretion of LH and oxytocin.",
       "anterior pituitary gland and stimulates secretion of LH and FSH.",
       "Posterior pituitary gland and stimulates secretion of oxytocin and FSH.",
       "Posterior pituitary gland and stimulates secretion of LH and relaxin."), ["B"], None)

at(19)

q(54, "Biotechnology: Principles and Processes",
  p("A gene whose expression helps to identify transformed cell is known as:"),
  opts("Selectable marker", "Vector", "Plasmid", "Structural gene"), ["A"],
  "Selectable marker genes help to separate transformant from non transformant and recombinant from non recombinant. "
  "pBR322 has amp<sup>r</sup> and tet<sup>r</sup> as selectable markers.")

q(55, "Ecosystem",
  p("Presence of plants arranged into well defined vertical layers depending on their height can be seen best in"),
  opts("Tropical Savannah", "Tropical Rain Forest", "Grassland", "Temperate Forest"), ["B"], None)

q(56, "Sexual Reproduction in Flowering Plants", p("Functional megaspore in an angiosperm develops into:"),
  opts("Ovule", "Endosperm", "Embryo sac", "Embryo"), ["C"], None)

q(57, "Molecular Basis of Inheritance", p("DNA replication in bacteria occurs:"),
  opts("During S phase", "Within nucleolus", "Prior to fission", "Just before transcription"), ["C"], None)

at(20)

q(58, "Animal Kingdom", p("Which among these is the correct combination of aquatic mammals?"),
  opts("Seals, Dolphins, Sharks", "Dolphins, Seals, Trygon", "Whales, Dolphins, Seals", "Trygon, Whales, Seals"), ["C"], None)

q(59, "Morphology of Flowering Plants", p("Coconut fruit is a"),
  opts("Drupe", "Berry", "Nut", "Capsule"), ["A"], None)

q(60, "Sexual Reproduction in Flowering Plants", p("Double fertilization is exhibited by:"),
  opts("Gymnosperms", "Algae", "Fungi", "Angiosperms"), ["D"], None)

q(61, "Cell: The Unit of Life", p("Which of the following components provides sticky character to the bacterial cell?"),
  opts("Cell wall", "Nuclear membrane", "Plasma membrane", "Glycocalyx"), ["D"], None)

at(21)

q(62, "Plant Kingdom", p("Life cycle of <i>Ectocarpus</i> and <i>Fucus</i> respectively are:"),
  opts("Haplontic, Diplontic", "Diplontic, Haplodiplontic", "Haplodiplontic, Diplontic", "Haplodiplontic, Haplontic"),
  ["C"], None)

q(63, "Biodiversity and Conservation",
  p("Which one of the following is related to Ex-situ conservation of threatened animals and plants?"),
  opts("Wildlife Safari parks", "Biodiversity hot spots", "Amazon rainforest", "Himalayan region"), ["A"], None)

q(64, "Neural Control and Coordination",
  p("Good vision depends on adequate intake of carotene rich food.", "Select the best option from the following statements.",
    "(a) Vitamin A derivatives are formed from carotene",
    "(b) The photopigments are embedded in the membrane discs of the inner segment",
    "(c) Retinal is a derivative of Vitamin A.",
    "(d) Retinal is a light absorbing part of all the visual photopigments", "Options:"),
  opts("(a) and (b)", "(a), (c) and (d)", "(a) and (c)", "(b), (c) and (d)"), ["B"], None)

at(22)

q(65, "Principles of Inheritance and Variation",
  p("Thalassemia and sickle cell anemia are caused due to a problem in globin molecule synthesis. Select the correct statement."),
  opts("Both are due to a qualitative defect in globin chain synthesis.",
       "Both are due to a quantitative defect in globin chain synthesis.",
       "Thalassemia is due to less synthesis of globin molecules.",
       "Sickle cell anemia is due to a quantitative problem of globin molecules"), ["C"], None)

q(66, "Biomolecules", p("Which of the following are not polymeric?"),
  opts("nucleic acids", "proteins", "polysaccharides", "Lipids"), ["D"], None)

q(67, "Principles of Inheritance and Variation", p("A disease caused by an autosomal primary non-disjunction is:"),
  opts("Down's Syndrome", "Klinefelter's Syndrome", "Turner's Syndrome", "Sickle Cell Anemia"), ["A"], None)

at(23)

q(68, "Photosynthesis in Higher Plants",
  p("With reference to factors affecting the rate of photosynthesis, which of the following statements is not correct?"),
  opts("Light saturation for \\(\\mathrm{CO_2}\\) fixation occurs at 10% of full sunlight.",
       "increasing atmospheric \\(\\mathrm{CO_2}\\) concentration up to 0.05% can enhance \\(\\mathrm{CO_2}\\) fixation rate",
       "C<sub>3</sub> plants respond to higher temperatures with enhanced photosynthesis while C<sub>4</sub> plants have much lower temperature optimum.",
       "Tomato is a greenhouse crop which can be grown in \\(\\mathrm{CO_2}\\) enriched atmosphere for higher yield."),
  ["C"], None)

q(69, "Plant Growth and Development", p("Fruit and leaf drop at early stages can be prevented by the application of:"),
  opts("Cytokinins", "Ethylene", "Auxins", "Gibberellic acid"), ["C"], None)

q(70, "Biodiversity and Conservation",
  p("The region of Biosphere Reserve which is legally protected and where no human activity is allowed is known as:"),
  opts("Core zone", "Buffer zone", "Transition zone", "Restoration zone"), ["A"], None)

at(24)

q(71, "Animal Kingdom", p("In case of poriferans, the spongocoel is lined with flagellated cells called:"),
  opts("ostia", "oscula", "choanocytes", "mesenchymal cells"), ["C"], None)

q(72, "Excretory Products and their Elimination", p("A decrease in blood pressure / volume will not cause the release of:"),
  opts("Renin", "Atrial natriuretic Factor", "Aldosterone", "ADH"), ["B"],
  "Except ANF which is released by wall of atrium, rest three increase blood pressure and GFR by various methods. "
  "ANF will further decrease blood pressure.")

q(73, "Sexual Reproduction in Flowering Plants", p("A dioecious flowering plant prevents both:"),
  opts("Autogamy and xenogamy", "Autogamy and geitonogamy", "Geitonogamy and xenogamy", "Cleistogamy and xenogamy"),
  ["B"], None)

q(74, "Plant Growth and Development", p("Which of the following facilitates opening of stomatal aperture?"),
  opts("Contraction of outer wall of guard cells", "Decrease in turgidity of guard cells",
       "Radial orientation of cellulose microfibrils in the cell wall of guard cells",
       "Longitudinal orientation of cellulose microfibrils in the cell wall of guard cells"), ["C"], None)

at(25)

q(75, "Biotechnology: Principles and Processes",
  p("The DNA fragments separated on an agarose gel can be visualised after staining with"),
  opts("Bromophenol blue", "Acetocarmine", "Aniline blue", "Ethidium bromide"), ["D"], None)

q(76, "Respiration in Plants", p("Which statement is wrong for Krebs' cycle?"),
  opts("There are three points in the cycle where \\(\\mathrm{NAD^+}\\) is reduced to \\(\\mathrm{NADH + H^+}\\)",
       "There is one point in the cycle where \\(\\mathrm{FAD^+}\\) is reduced to \\(\\mathrm{FADH_2}\\)",
       "During conversion of succinyl CoA to succinic acid, a molecule of GTP is synthesised",
       "The cycle starts with condensation of acetyl group (acetyl CoA) with pyruvic acid yielding citric acid"),
  ["D"], None)

q(77, "Organisms and Populations", p("Mycorrhizae are the example of"),
  opts("Fungistasis", "Amensalism", "Antibiosis", "Mutualism"), ["D"], None)

q(78, "Locomotion and Movement", p("The pivot joint between atlas and axis is a type of"),
  opts("fibrous joint", "Cartilaginous joint", "Synovial joint", "saddle joint"), ["C"], None)

at(26)

q(79, "Microbes in Human Welfare", p("Which of the following is correctly matched for the product produced by them?"),
  opts("<i>Acetobacter aceti</i> : Antibiotics", "<i>Methanobacterium</i> : lactic acid",
       "<i>Penicillium notatum</i> : Acetic acid", "<i>Saccharomyces cerevisiae</i> : Ethanol"), ["D"], None)

q(80, "Body Fluids and Circulation",
  p("Frog's heart when taken out of the body continues to beat for sometime.", "Select the best option from following statements.",
    "(a) Frog is a poikilotherm.", "(b) Frog does not have any coronary circulation.",
    "(c) Heart is “Myogenic” in nature.", "(d) Heart is autoexcitable."),
  opts("Only (c)", "Only (d)", "(a) and (b)", "(c) and (d)"), ["D"], None)

q(81, "Neural Control and Coordination", p("Myelin sheath is produced by"),
  opts("Schwann cell and Oligodendrocytes", "Astrocytes and Schwann cells", "Oligodendrocytes and Osteoclasts",
       "Osteoclasts and Astrocytes"), ["A"],
  "In CNS, myelin sheath is formed by oligodendrocytes, while in PNS, it is formed by Schwann cells.")

q(82, "Human Reproduction", p("Capacitation occurs in"),
  opts("Rete testis", "Epididymis", "Vas deferens", "Female Reproductive tract"), ["D"], None,
  note="Answer: the printed solution gives (3) Vas deferens, the Resonance answer key gives (4); (4) is correct because "
       "sperm are capacitated (acquire fertilising ability) only after residing in the female reproductive tract.")

q(83, "Sexual Reproduction in Flowering Plants", p("The morphological nature of the edible part of coconut is"),
  opts("Perisperm", "Cotyledon", "Endosperm", "Pericarp"), ["C"], None)

at(27)

q(84, "Anatomy of Flowering Plants", p("Which of the following is made up of dead cells?"),
  opts("Xylem parenchyma", "Collenchyma", "Phellem", "Phloem"), ["C"], None)

q(85, "Reproductive Health",
  p("In case of a couple where the male is having a very low sperm count, which technique will be suitable for fertilisation?"),
  opts("Intrauterine transfer", "Gamete intracytoplasmic fallopian transfer", "Artificial Insemination",
       "Intracytoplasmic sperm injection"), ["C"], None)

q(86, "Molecular Basis of Inheritance", p("Which of the following RNAs should be most abundant in animal cell?"),
  opts("r-RNA", "t-RNA", "m-RNA", "mi-RNA"), ["A"], None)

q(87, "Anatomy of Flowering Plants", p("The vascular cambium normally gives rise to"),
  opts("Phelloderm", "Primary phloem", "Secondary xylem", "Periderm"), ["C"], None)

q(88, "Cell Cycle and Cell Division", p("Which of the following options gives the correct sequences of events during mitosis?"),
  opts("Condensation → nuclear membrane disassembly → crossing over → segregation → telophase",
       "Condensation → nuclear membrane disassembly → arrangement at equator → centromere division → segregation → telophase",
       "Condensation → crossing over → nuclear membrane disassembly → segregation → telophase",
       "Condensation → arrangement at equator → centromere division → segregation → telophase"),
  ["B"], None)

at(28)

q(89, "Structural Organisation in Animals",
  p("Which of the following option best represents the enzyme composition of pancreatic juice?"),
  opts("amylase, peptidase, trypsinogen, rennin", "amylase, pepsin, trypsinogen, maltase",
       "peptidase, amylase, pepsin, rennin", "lipase, amylase, trypsinogen, procarboxypeptidase"), ["D"], None)

q(90, "Sexual Reproduction in Flowering Plants", p("Attractants and rewards are required for:"),
  opts("Anemophily", "Entomophily", "Hydrophily", "Cleistogamy"), ["B"], None)

paper.save()
