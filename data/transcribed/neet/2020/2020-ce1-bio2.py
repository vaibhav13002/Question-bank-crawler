"""NEET (UG) 2020, booklet code E1, Biology (Q46 - Q90 as printed), from the NTA test booklet; answers from its answer key (page 24)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-ce1-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column - I", h2="Column - II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(7)

q(46, "Biotechnology and its Applications", p("By which method was a new breed 'Hisardale' of sheep formed by using Bikaneri ewes and Marino rams ?"),
  opts("Out crossing", "Mutational breeding", "Cross breeding", "Inbreeding"), ["C"], None)

q(47, "Structural Organisation in Animals", p("Identify the <b>correct</b> statement with reference to human digestive system."),
  opts("Ileum opens into small intestine.", "Serosa is the innermost layer of the alimentary canal.",
       "Ileum is a highly coiled part.", "Vermiform appendix arises from duodenum."), ["C"], None)

at(8)

q(48, "Microbes in Human Welfare",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) <i>Clostridium butylicum</i>", "(i) Cyclosporin-A"), ("(b) <i>Trichoderma polysporum</i>", "(ii) Butyric Acid"),
           ("(c) <i>Monascus purpureus</i>", "(iii) Citric Acid"), ("(d) <i>Aspergillus niger</i>", "(iv) Blood cholesterol lowering agent")])),
  opts("(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)",
       "(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"), ["B"], None)

q(49, "Excretory Products and their Elimination", p("Presence of which of the following conditions in urine are indicative of Diabetes Mellitus ?"),
  opts("Uremia and Ketonuria", "Uremia and Renal Calculi", "Ketonuria and Glycosuria", "Renal calculi and Hyperglycaemia"), ["C"], None)

q(50, "Plant Kingdom", p("Floridean starch has structure similar to :"),
  opts("Starch and cellulose", "Amylopectin and glycogen", "Mannitol and algin", "Laminarin and cellulose"), ["B"], None)

q(51, "Reproductive Health", p("Select the option including all sexually transmitted diseases."),
  opts("Gonorrhoea, Syphilis, Genital herpes", "Gonorrhoea, Malaria, Genital herpes", "AIDS, Malaria, Filaria", "Cancer, AIDS, Syphilis"), ["A"], None)

q(52, "Cell Cycle and Cell Division",
  p("Match the following with respect to meiosis :",
    table([("(a) Zygotene", "(i) Terminalization"), ("(b) Pachytene", "(ii) Chiasmata"),
           ("(c) Diplotene", "(iii) Crossing over"), ("(d) Diakinesis", "(iv) Synapsis")], "", ""),
    "Select the <b>correct</b> option from the following :"),
  opts("(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)",
       "(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(ii), (b)-(iv), (c)-(iii), (d)-(i)"), ["B"], None)

q(53, "Plant Kingdom", p("Which of the following pairs is of unicellular algae ?"),
  opts("<i>Laminaria</i> and <i>Sargassum</i>", "<i>Gelidium</i> and <i>Gracilaria</i>", "<i>Anabaena</i> and <i>Volvox</i>",
       "<i>Chlorella</i> and <i>Spirulina</i>"), ["D"], None)

q(54, "Human Reproduction", p("Which of the following hormone levels will cause release of ovum (ovulation) from the graffian follicle ?"),
  opts("High concentration of Estrogen", "High concentration of Progesterone", "Low concentration of LH", "Low concentration of FSH"), ["A"], None)

q(55, "Biotechnology and its Applications",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Bt cotton", "(i) Gene therapy"), ("(b) Adenosine deaminase deficiency", "(ii) Cellular defence"),
           ("(c) RNAi", "(iii) Detection of HIV infection"), ("(d) PCR", "(iv) <i>Bacillus thuringiensis</i>")])),
  opts("(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)", "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)",
       "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"), ["A"], None)

at(9)

q(56, "Biodiversity and Conservation", p("Montreal protocol was signed in 1987 for control of :"),
  opts("Transport of Genetically modified organisms from one country to another", "Emission of ozone depleting substances",
       "Release of Green House gases", "Disposal of e-wastes"), ["B"], None)

q(57, "Biological Classification", p("Which of the following is <b>correct</b> about viroids ?"),
  opts("They have RNA with protein coat.", "They have free RNA without protein coat.", "They have DNA with protein coat.",
       "They have free DNA without protein coat."), ["B"], None)

q(58, "Morphology of Flowering Plants", p("The ovary is half inferior in :"),
  opts("Brinjal", "Mustard", "Sunflower", "Plum"), ["D"], None)

q(59, "Structural Organisation in Animals", p("The enzyme enterokinase helps in conversion of :"),
  opts("protein into polypeptides", "trypsinogen into trypsin", "caseinogen into casein", "pepsinogen into pepsin"), ["B"], None)

q(60, "Ecosystem",
  p("Match the trophic levels with their <b>correct</b> species examples in grassland ecosystem.",
    table([("(a) Fourth trophic level", "(i) Crow"), ("(b) Second trophic level", "(ii) Vulture"),
           ("(c) First trophic level", "(iii) Rabbit"), ("(d) Third trophic level", "(iv) Grass")], "", ""),
    "Select the <b>correct</b> option :"),
  opts("(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)",
       "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"), ["A"], None)

q(61, "Principles of Inheritance and Variation",
  p("How many true breeding pea plant varieties did Mendel select as pairs, which were similar except in one character with contrasting traits ?"),
  opts("4", "2", "14", "8"), ["C"], None)

q(62, "Neural Control and Coordination",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Organ of Corti", "(i) Connects middle ear and pharynx"), ("(b) Cochlea", "(ii) Coiled part of the labyrinth"),
           ("(c) Eustachian tube", "(iii) Attached to the oval window"), ("(d) Stapes", "(iv) Located on the basilar membrane")])),
  opts("(a)-(ii), (b)-(iii), (c)-(i), (d)-(iv)", "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)",
       "(a)-(iv), (b)-(ii), (c)-(i), (d)-(iii)", "(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)"), ["C"], None)

q(63, "Sexual Reproduction in Flowering Plants", p("In water hyacinth and water lily, pollination takes place by :"),
  opts("insects or wind", "water currents only", "wind and water", "insects and water"), ["A"], None)

q(64, "Plant Growth and Development",
  p("Name the plant growth regulator which upon spraying on sugarcane crop, increases the length of stem, thus increasing the yield of sugarcane crop."),
  opts("Cytokinin", "Gibberellin", "Ethylene", "Abscisic acid"), ["B"], None)

q(65, "Photosynthesis in Higher Plants", p("In light reaction, plastoquinone facilitates the transfer of electrons from :"),
  opts("PS-II to Cytb<sub>6</sub>f complex", "Cytb<sub>6</sub>f complex to PS-I", "PS-I to NADP<sup>+</sup>", "PS-I to ATP synthase"), ["A"], None)

at(10)

q(66, "Plant Growth and Development", p("Which of the following is <b>not</b> an inhibitory substance governing seed dormancy ?"),
  opts("Gibberellic acid", "Abscisic acid", "Phenolic acid", "Para-ascorbic acid"), ["A"], None)

q(67, "Molecular Basis of Inheritance", p("Name the enzyme that facilitates opening of DNA helix during transcription."),
  opts("DNA ligase", "DNA helicase", "DNA polymerase", "RNA polymerase"), ["D"], None)

q(68, "Excretory Products and their Elimination", p("Which of the following would help in prevention of diuresis ?"),
  opts("More water reabsorption due to undersecretion of ADH", "Reabsorption of Na<sup>+</sup> and water from renal tubules due to aldosterone",
       "Atrial natriuretic factor causes vasoconstriction", "Decrease in secretion of renin by JG cells"), ["B"], None)

q(69, "Ecosystem",
  p("In relation to Gross primary productivity and Net primary productivity of an ecosystem, which one of the following statements is <b>correct</b> ?"),
  opts("Gross primary productivity is always less than net primary productivity.",
       "Gross primary productivity is always more than net primary productivity.",
       "Gross primary productivity and Net primary productivity are one and same.",
       "There is no relationship between Gross primary productivity and Net primary productivity."), ["B"], None)

q(70, "Human Reproduction",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Placenta", "(i) Androgens"), ("(b) Zona pellucida", "(ii) Human Chorionic Gonadotropin (hCG)"),
           ("(c) Bulbo-urethral glands", "(iii) Layer of the ovum"), ("(d) Leydig cells", "(iv) Lubrication of the Penis")])),
  opts("(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(i), (b)-(iv), (c)-(ii), (d)-(iii)",
       "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)"), ["D"], None)

q(71, "Plant Kingdom", p("Strobili or cones are found in :"),
  opts("<i>Salvinia</i>", "<i>Pteris</i>", "<i>Marchantia</i>", "<i>Equisetum</i>"), ["D"], None)

q(72, "Cell Cycle and Cell Division",
  p("Some dividing cells exit the cell cycle and enter vegetative inactive stage. This is called quiescent stage (G<sub>0</sub>). This process occurs at the end of :"),
  opts("M phase", "G<sub>1</sub> phase", "S phase", "G<sub>2</sub> phase"), ["B"], None)

q(73, "Evolution", p("Flippers of Penguins and Dolphins are examples of :"),
  opts("Adaptive radiation", "Convergent evolution", "Industrial melanism", "Natural selection"), ["B"], None)

q(74, "Molecular Basis of Inheritance",
  p("If the distance between two consecutive base pairs is 0.34 nm and the total number of base pairs of a DNA double helix in a typical mammalian cell is 6.6 &times; 10<sup>9</sup> bp, then the length of the DNA is approximately :"),
  opts("2.0 meters", "2.5 meters", "2.2 meters", "2.7 meters"), ["C"], None)

at(11)

q(75, "Body Fluids and Circulation", p("The QRS complex in a standard ECG represents :"),
  opts("Repolarisation of auricles", "Depolarisation of auricles", "Depolarisation of ventricles", "Repolarisation of ventricles"), ["C"], None)

q(76, "Body Fluids and Circulation",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Eosinophils", "(i) Immune response"), ("(b) Basophils", "(ii) Phagocytosis"),
           ("(c) Neutrophils", "(iii) Release histaminase, destructive enzymes"),
           ("(d) Lymphocytes", "(iv) Release granules containing histamine")])),
  opts("(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)",
       "(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)"), ["A"], None)

q(77, "Molecular Basis of Inheritance", p("Which of the following statements is <b>correct</b> ?"),
  opts("Adenine pairs with thymine through two H-bonds.", "Adenine pairs with thymine through one H-bond.",
       "Adenine pairs with thymine through three H-bonds.", "Adenine does not pair with thymine."), ["A"], None)

q(78, "Biotechnology: Principles and Processes", p("The sequence that controls the copy number of the linked DNA in the vector, is termed :"),
  opts("Selectable marker", "Ori site", "Palindromic sequence", "Recognition site"), ["B"], None)

q(79, "Biomolecules", p("Identify the basic amino acid from the following."),
  opts("Tyrosine", "Glutamic Acid", "Lysine", "Valine"), ["C"], None)

q(80, "Chemical Coordination and Integration",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Pituitary gland", "(i) Grave's disease"), ("(b) Thyroid gland", "(ii) Diabetes mellitus"),
           ("(c) Adrenal gland", "(iii) Diabetes insipidus"), ("(d) Pancreas", "(iv) Addison's disease")])),
  opts("(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)",
       "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)"), ["C"], None)

q(81, "Chemical Coordination and Integration", p("Select the <b>correct</b> statement."),
  opts("Glucocorticoids stimulate gluconeogenesis.", "Glucagon is associated with hypoglycemia.",
       "Insulin acts on pancreatic cells and adipocytes.", "Insulin is associated with hyperglycemia."), ["A"], None)

q(82, "Biomolecules", p("Which one of the following is the most abundant protein in the animals ?"),
  opts("Haemoglobin", "Collagen", "Lectin", "Insulin"), ["B"], None)

q(83, "Principles of Inheritance and Variation", p("Experimental verification of the chromosomal theory of inheritance was done by :"),
  opts("Mendel", "Sutton", "Boveri", "Morgan"), ["D"], None)

at(13)

q(84, "Locomotion and Movement",
  p("Match the following columns and select the <b>correct</b> option.",
    table([("(a) Floating Ribs", "(i) Located between second and seventh ribs"), ("(b) Acromion", "(ii) Head of the Humerus"),
           ("(c) Scapula", "(iii) Clavicle"), ("(d) Glenoid cavity", "(iv) Do not connect with the sternum")])),
  opts("(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)",
       "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)"), ["D"], None)

q(85, "Respiration in Plants", p("The number of substrate level phosphorylations in one turn of citric acid cycle is :"),
  opts("Zero", "One", "Two", "Three"), ["B"], None)

q(86, "Cell Cycle and Cell Division", p("Dissolution of the synaptonemal complex occurs during :"),
  opts("Pachytene", "Zygotene", "Diplotene", "Leptotene"), ["C"], None)

q(87, "Animal Kingdom", p("Bilaterally symmetrical and acoelomate animals are exemplified by :"),
  opts("Ctenophora", "Platyhelminthes", "Aschelminthes", "Annelida"), ["B"], None)

q(88, "Sexual Reproduction in Flowering Plants", p("The body of the ovule is fused within the funicle at :"),
  opts("Hilum", "Micropyle", "Nucellus", "Chalaza"), ["A"], None)

q(89, "Structural Organisation in Animals", p("Goblet cells of alimentary canal are modified from :"),
  opts("Squamous epithelial cells", "Columnar epithelial cells", "Chondrocytes", "Compound epithelial cells"), ["B"], None)

q(90, "Biodiversity and Conservation", p("Snow-blindness in Antarctic region is due to :"),
  opts("Freezing of fluids in the eye by low temperature", "Inflammation of cornea due to high dose of UV-B radiation",
       "High reflection of light from snow", "Damage to retina caused by infra-red rays"), ["B"], None)

paper.save()
