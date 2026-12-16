"""NEET (UG) 2020, code E1, Biology (Q1 - Q45 as printed), from the NTA test booklet with the NTA answer key (page 24)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-ce1-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column - I", h2="Column - II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def m(*quad):
    return "(a)-%s, (b)-%s, (c)-%s, (d)-%s" % quad


at(3)

q(1, "Organisms and Populations", p("Which of the following is not an attribute of a population ?"),
  opts("Sex ratio", "Natality", "Mortality", "Species interaction"), ["D"], None)

q(2, "Plant Growth and Development", p("The process of growth is maximum during :"),
  opts("Log phase", "Lag phase", "Senescence", "Dormancy"), ["A"], None)

q(3, "Morphology of Flowering Plants", p("The roots that originate from the base of the stem are :"),
  opts("Fibrous roots", "Primary roots", "Prop roots", "Lateral roots"), ["A"], None)

q(4, "Human Health and Disease",
  p("Match the following diseases with the causative organism and select the correct option.",
    table([("(a) Typhoid", "(i) <i>Wuchereria</i>"), ("(b) Pneumonia", "(ii) <i>Plasmodium</i>"),
           ("(c) Filariasis", "(iii) <i>Salmonella</i>"), ("(d) Malaria", "(iv) <i>Haemophilus</i>")])),
  opts(m("(i)", "(iii)", "(ii)", "(iv)"), m("(iii)", "(iv)", "(i)", "(ii)"),
       m("(ii)", "(i)", "(iii)", "(iv)"), m("(iv)", "(i)", "(ii)", "(iii)")), ["B"], None)

q(5, "Reproductive Health",
  p("In which of the following techniques, the embryos are transferred to assist those females who cannot conceive ?"),
  opts("ZIFT and IUT", "GIFT and ZIFT", "ICSI and ZIFT", "GIFT and ICSI"), ["A"], None)

q(6, "Principles of Inheritance and Variation",
  p("Identify the wrong statement with reference to the gene ‘I’ that controls ABO blood groups."),
  opts("The gene (I) has three alleles.", "A person will have only two of the three alleles.",
       r"When \(I^A\) and \(I^B\) are present together, they express same type of sugar.",
       "Allele ‘i’ does not produce any sugar."), ["C"], None)

q(7, "Biotechnology: Principles and Processes", p("Choose the correct pair from the following :"),
  opts("Ligases - Join the two DNA molecules", "Polymerases - Break the DNA into fragments",
       "Nucleases - Separate the two strands of DNA", "Exonucleases - Make cuts at specific positions within DNA"),
  ["A"], None)

q(8, "Principles of Inheritance and Variation", p("Select the correct match."),
  opts("Haemophilia - Y linked", "Phenylketonuria - Autosomal dominant trait",
       "Sickle cell anaemia - Autosomal recessive trait, chromosome-11", "Thalassemia - X linked"), ["C"], None)

q(9, "Animal Kingdom",
  p("Match the following columns and select the correct option.",
    table([("(a) Gregarious, polyphagous pest", "(i) <i>Asterias</i>"),
           ("(b) Adult with radial symmetry and larva with bilateral symmetry", "(ii) Scorpion"),
           ("(c) Book lungs", "(iii) <i>Ctenoplana</i>"), ("(d) Bioluminescence", "(iv) <i>Locusta</i>")])),
  opts(m("(i)", "(iii)", "(ii)", "(iv)"), m("(iv)", "(i)", "(ii)", "(iii)"),
       m("(iii)", "(ii)", "(i)", "(iv)"), m("(ii)", "(i)", "(iii)", "(iv)")), ["B"], None)

q(10, "Human Health and Disease", p("The infectious stage of <i>Plasmodium</i> that enters the human body is :"),
  opts("Trophozoites", "Sporozoites", "Female gametocytes", "Male gametocytes"), ["B"], None)

at(4)

q(11, "Biomolecules", p("Identify the substances having glycosidic bond and peptide bond, respectively in their structure :"),
  opts("Chitin, cholesterol", "Glycerol, trypsin", "Cellulose, lecithin", "Inulin, insulin"), ["D"], None)

q(12, "Sexual Reproduction in Flowering Plants",
  p("The plant parts which consist of two generations - one within the other :",
    "(a) Pollen grains inside the anther", "(b) Germinated pollen grain with two male gametes",
    "(c) Seed inside the fruit", "(d) Embryo sac inside the ovule"),
  opts("(a) only", "(a), (b) and (c)", "(c) and (d)", "(a) and (d)"), ["D"], None)

q(13, "Plant Growth and Development",
  p("The product(s) of reaction catalyzed by nitrogenase in root nodules of leguminous plants is/are :"),
  opts("Ammonia alone", "Nitrate alone", "Ammonia and oxygen", "Ammonia and hydrogen"), ["D"], None)

q(14, "Cell Cycle and Cell Division", p("Identify the correct statement with regard to G1 phase (Gap 1) of interphase."),
  opts("DNA synthesis or replication takes place.", "Reorganisation of all cell components takes place.",
       "Cell is metabolically active, grows but does not replicate its DNA.", "Nuclear Division takes place."),
  ["C"], None)

q(15, "Structural Organisation in Animals", p("Cuboidal epithelium with brush border of microvilli is found in :"),
  opts("lining of intestine", "ducts of salivary glands", "proximal convoluted tubule of nephron", "eustachian tube"),
  ["C"], None)

q(16, "Cell: The Unit of Life", p("Which of the following statements about inclusion bodies is incorrect ?"),
  opts("They are not bound by any membrane.", "These are involved in ingestion of food particles.",
       "They lie free in the cytoplasm.", "These represent reserve material in cytoplasm."), ["B"], None)

q(17, "Cell: The Unit of Life",
  p("Which is the important site of formation of glycoproteins and glycolipids in eukaryotic cells ?"),
  opts("Endoplasmic reticulum", "Peroxisomes", "Golgi bodies", "Polysomes"), ["C"], None)

q(18, "Biotechnology: Principles and Processes",
  p("In gel electrophoresis, separated DNA fragments can be visualized with the help of :"),
  opts("Acetocarmine in bright blue light", "Ethidium bromide in UV radiation",
       "Acetocarmine in UV radiation", "Ethidium bromide in infrared radiation"), ["B"], None)

q(19, "Breathing and Exchange of Gases", p("Identify the wrong statement with reference to transport of oxygen."),
  opts(r"Binding of oxygen with haemoglobin is mainly related to partial pressure of \(\mathrm{O_2}\).",
       r"Partial pressure of \(\mathrm{CO_2}\) can interfere with \(\mathrm{O_2}\) binding with haemoglobin.",
       r"Higher \(\mathrm{H^+}\) conc. in alveoli favours the formation of oxyhaemoglobin.",
       r"Low \(\mathrm{pCO_2}\) in alveoli favours the formation of oxyhaemoglobin."), ["C"], None)

q(20, "Morphology of Flowering Plants", p("Ray florets have :"),
  opts("Inferior ovary", "Superior ovary", "Hypogynous ovary", "Half inferior ovary"), ["A"], None)

q(21, "Biotechnology: Principles and Processes",
  p("The specific palindromic sequence which is recognized by <i>Eco</i>RI is :"),
  opts("5' - GAATTC - 3'<br>3' - CTTAAG - 5'", "5' - GGAACC - 3'<br>3' - CCTTGG - 5'",
       "5' - CTTAAG - 3'<br>3' - GAATTC - 5'", "5' - GGATCC - 3'<br>3' - CCTAGG - 5'"), ["A"], None)

at(5)

q(22, "Biotechnology: Principles and Processes", p("Identify the wrong statement with regard to Restriction Enzymes."),
  opts("Each restriction enzyme functions by inspecting the length of a DNA sequence.",
       "They cut the strand of DNA at palindromic sites.", "They are useful in genetic engineering.",
       "Sticky ends can be joined by using DNA ligases."), ["D"], None)

q(23, "Microbes in Human Welfare",
  p("Which of the following is put into Anaerobic sludge digester for further sewage treatment ?"),
  opts("Primary sludge", "Floating debris", "Effluents of primary treatment", "Activated sludge"), ["D"], None)

q(24, "Breathing and Exchange of Gases",
  p("Select the correct events that occur during inspiration.", "(a) Contraction of diaphragm",
    "(b) Contraction of external inter-costal muscles", "(c) Pulmonary volume decreases",
    "(d) Intra pulmonary pressure increases"),
  opts("(a) and (b)", "(c) and (d)", "(a), (b) and (d)", "only (d)"), ["A"], None)

q(25, "Structural Organisation in Animals", p("If the head of cockroach is removed, it may live for few days because :"),
  opts("the supra-oesophageal ganglia of the cockroach are situated in ventral part of abdomen.",
       "the cockroach does not have nervous system.",
       "the head holds a small proportion of a nervous system while the rest is situated along the ventral part of its body.",
       "the head holds a 1/3rd of a nervous system while the rest is situated along the dorsal part of its body."),
  ["C"], None)

q(26, "Animal Kingdom",
  p("Which of the following statements are true for the phylum-Chordata ?",
    "(a) In Urochordata notochord extends from head to tail and it is present throughout their life.",
    "(b) In Vertebrata notochord is present during the embryonic period only.",
    "(c) Central nervous system is dorsal and hollow.",
    "(d) Chordata is divided into 3 subphyla : Hemichordata, Tunicata and Cephalochordata."),
  opts("(d) and (c)", "(c) and (a)", "(a) and (b)", "(b) and (c)"), ["D"], None)

q(27, "Biotechnology: Principles and Processes",
  p("Match the organism with its use in biotechnology.",
    table([("(a) <i>Bacillus thuringiensis</i>", "(i) Cloning vector"),
           ("(b) <i>Thermus aquaticus</i>", "(ii) Construction of first rDNA molecule"),
           ("(c) <i>Agrobacterium tumefaciens</i>", "(iii) DNA polymerase"),
           ("(d) <i>Salmonella typhimurium</i>", "(iv) Cry proteins")], "Organism", "Use"),
    "Select the correct option from the following :"),
  opts(m("(ii)", "(iv)", "(iii)", "(i)"), m("(iv)", "(iii)", "(i)", "(ii)"),
       m("(iii)", "(ii)", "(iv)", "(i)"), m("(iii)", "(iv)", "(i)", "(ii)")), ["B"], None)

q(28, "Plant Growth and Development",
  p("Match the following concerning essential elements and their functions in plants :",
    table([("(a) Iron", "(i) Photolysis of water"), ("(b) Zinc", "(ii) Pollen germination"),
           ("(c) Boron", "(iii) Required for chlorophyll biosynthesis"), ("(d) Manganese", "(iv) IAA biosynthesis")],
          "Element", "Function"),
    "Select the correct option :"),
  opts(m("(ii)", "(i)", "(iv)", "(iii)"), m("(iv)", "(iii)", "(ii)", "(i)"),
       m("(iii)", "(iv)", "(ii)", "(i)"), m("(iv)", "(i)", "(ii)", "(iii)")), ["C"], None)

at(6)

q(29, "Anatomy of Flowering Plants", p("Identify the incorrect statement."),
  opts("Heart wood does not conduct water but gives mechanical support.",
       "Sapwood is involved in conduction of water and minerals from root to leaf.",
       "Sapwood is the innermost secondary xylem and is lighter in colour.",
       "Due to deposition of tannins, resins, oils etc., heart wood is dark in colour."), ["C"], None)

q(30, "Biomolecules",
  p("Match the following :",
    table([("(a) Inhibitor of catalytic activity", "(i) Ricin"), ("(b) Possess peptide bonds", "(ii) Malonate"),
           ("(c) Cell wall material in fungi", "(iii) Chitin"), ("(d) Secondary metabolite", "(iv) Collagen")],
          "Column - I", "Column - II"),
    "Choose the correct option from the following :"),
  opts(m("(ii)", "(iv)", "(iii)", "(i)"), m("(iii)", "(i)", "(iv)", "(ii)"),
       m("(iii)", "(iv)", "(i)", "(ii)"), m("(ii)", "(iii)", "(i)", "(iv)")), ["A"], None)

q(31, "Human Reproduction", p("Meiotic division of the secondary oocyte is completed :"),
  opts("Prior to ovulation", "At the time of copulation", "After zygote formation",
       "At the time of fusion of a sperm with an ovum"), ["D"], None)

q(32, "Biodiversity and Conservation", p("According to Robert May, the global species diversity is about :"),
  opts("1.5 million", "20 million", "50 million", "7 million"), ["D"], None)

q(33, "Molecular Basis of Inheritance", p("The first phase of translation is :"),
  opts("Binding of mRNA to ribosome", "Recognition of DNA molecule", "Aminoacylation of tRNA",
       "Recognition of an anti-codon"), ["C"], None)

q(34, "Biodiversity and Conservation", p("Which of the following regions of the globe exhibits highest species diversity ?"),
  opts("Western Ghats of India", "Madagascar", "Himalayas", "Amazon forests"), ["D"], None)

q(35, "Biotechnology and its Applications", p("Which of the following statements is not correct ?"),
  opts("In man insulin is synthesised as a proinsulin.", "The proinsulin has an extra peptide called C-peptide.",
       "The functional insulin has A and B chains linked together by hydrogen bonds.",
       "Genetically engineered insulin is produced in <i>E-Coli</i>."), ["C"], None)

q(36, "Anatomy of Flowering Plants",
  p("The transverse section of a plant shows following anatomical features :",
    "(a) Large number of scattered vascular bundles surrounded by bundle sheath.",
    "(b) Large conspicuous parenchymatous ground tissue.", "(c) Vascular bundles conjoint and closed.",
    "(d) Phloem parenchyma absent.", "Identify the category of plant and its part :"),
  opts("Monocotyledonous stem", "Monocotyledonous root", "Dicotyledonous stem", "Dicotyledonous root"), ["A"], None)

q(37, "Animal Kingdom",
  p("Match the following columns and select the correct option.",
    table([("(a) 6 - 15 pairs of gill slits", "(i) <i>Trygon</i>"), ("(b) Heterocercal caudal fin", "(ii) Cyclostomes"),
           ("(c) Air Bladder", "(iii) Chondrichthyes"), ("(d) Poison sting", "(iv) Osteichthyes")])),
  opts(m("(ii)", "(iii)", "(iv)", "(i)"), m("(iii)", "(iv)", "(i)", "(ii)"),
       m("(iv)", "(ii)", "(iii)", "(i)"), m("(i)", "(iv)", "(iii)", "(ii)")), ["A"], None)

at(7)

q(38, "Evolution", p("From his experiments, S.L. Miller produced amino acids by mixing the following in a closed flask :"),
  opts(r"\(\mathrm{CH_4, H_2, NH_3}\) and water vapor at \(800^\circ\mathrm{C}\)",
       r"\(\mathrm{CH_3, H_2, NH_4}\) and water vapor at \(800^\circ\mathrm{C}\)",
       r"\(\mathrm{CH_4, H_2, NH_3}\) and water vapor at \(600^\circ\mathrm{C}\)",
       r"\(\mathrm{CH_3, H_2, NH_3}\) and water vapor at \(600^\circ\mathrm{C}\)"), ["A"], None)

q(39, "Evolution", p("Embryological support for evolution was disapproved by :"),
  opts("Karl Ernst von Baer", "Alfred Wallace", "Charles Darwin", "Oparin"), ["A"], None)

q(40, "Plant Growth and Development",
  p("The process responsible for facilitating loss of water in liquid form from the tip of grass blades at night and in early morning is :"),
  opts("Transpiration", "Root pressure", "Imbibition", "Plasmolysis"), ["B"], None)

q(41, "Biomolecules", p("Secondary metabolites such as nicotine, strychnine and caffeine are produced by plants for their :"),
  opts("Nutritive value", "Growth response", "Defence action", "Effect on reproduction"), ["C"], None)

q(42, "Photosynthesis in Higher Plants",
  p("The oxygenation activity of RuBisCo enzyme in photorespiration leads to the formation of :"),
  opts("2 molecules of 3-C compound", "1 molecule of 3-C compound", "1 molecule of 6-C compound",
       "1 molecule of 4-C compound and 1 molecule of 2-C compound"), ["B"], None,
  note="Answer: NTA key gives (2). Oxygenation of RuBP gives one 3-C (PGA) and one 2-C (phosphoglycolate) molecule; no option states this exactly, kept the official key.")

q(43, "Biotechnology and its Applications",
  p("Bt cotton variety that was developed by the introduction of toxin gene of <i>Bacillus thuringiensis</i> (Bt) is resistant to :"),
  opts("Insect pests", "Fungal diseases", "Plant nematodes", "Insect predators"), ["A"], None)

q(44, "Evolution",
  p("Which of the following refer to correct example(s) of organisms which have evolved due to changes in environment brought about by anthropogenic action ?",
    "(a) Darwin’s Finches of Galapagos islands.", "(b) Herbicide resistant weeds.",
    "(c) Drug resistant eukaryotes.", "(d) Man-created breeds of domesticated animals like dogs."),
  opts("only (a)", "(a) and (c)", "(b), (c) and (d)", "only (d)"), ["C"], None)

q(45, "Human Health and Disease", p("Identify the wrong statement with reference to immunity."),
  opts("When exposed to antigen (living or dead) antibodies are produced in the host’s body. It is called “Active immunity”.",
       "When ready-made antibodies are directly given, it is called “Passive immunity”.",
       "Active immunity is quick and gives full response.",
       "Foetus receives some antibodies from mother, it is an example for passive immunity."), ["C"], None)

paper.save()
