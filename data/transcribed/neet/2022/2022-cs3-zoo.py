"""NEET (UG) 2022, code S3, Biology: Zoology (Q151 - Q200 as printed, Section A and B), from Resonance's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-cs3-zoo")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


ST = ["Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
      "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"]
AR = ["(A) is correct but (R) is not correct", "(A) is not correct but (R) is correct",
      "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
      "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"]
INTRO = "In the light of the above statements, choose the most appropriate answer from the options given below:"
AR_INTRO = "Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R)"

at(10)

q(151, "Human Reproduction",
  p("Which of the following statements are true for spermatogenesis but do not hold true for Oogenesis ?",
    "(a) It results in the formation of haploid gametes",
    "(b) Differentiation of gamete occurs after the completion of meiosis",
    "(c) Meiosis occurs continuously in a mitotically dividing stem cell population",
    "(d) It is controlled by the Luteinising hormone (LH) and Follicle Stimulating Hormone (FSH) secreted by the anterior pituitary",
    "(e) It is initiated at puberty",
    "Choose the most appropriate answer from the options given below:"),
  opts("(b), (d) and (e) only", "(b), (c) and (e) only", "(c) and (e) only", "(b) and (c) only"), ["B"], None)

q(152, "Structural Organisation in Animals",
  p("Given below are two statements:", "<b>Statement I:</b> Fatty acids and glycerols cannot be absorbed into the blood.",
    "<b>Statement II:</b> Specialized lymphatic capillaries called lacteals carry chylomicrons into lymphatic vessels and ultimately into the blood.",
    INTRO),
  opts(*ST), ["C"], None)

q(153, "Biotechnology and its Applications",
  p("Breeding crops with higher levels of vitamins and minerals or higher proteins and healthier fats is called:"),
  opts("Bio-fortification", "Bio-accumulation", "Bio-magnification", "Bio-remediation"), ["A"], None)

q(154, "Molecular Basis of Inheritance",
  p("In an <i>E.coli</i> strain i gene gets mutated and its product can not bind the inducer molecule. If growth medium is provided with lactose, what will be the outcome?"),
  opts("z, y, a genes will not be translated", "RNA polymerase will bind the promoter region",
       "Only z gene will get transcribed", "z, y, a genes will be transcribed"), ["A"], None)

at(11)

q(155, "Locomotion and Movement", p("Which of the following is present between the adjacent bones of the vertebral column ?"),
  opts("Areolar tissue", "Smooth muscle", "Intercalated discs", "Cartilage"), ["D"], None)

q(156, "Human Health and Disease",
  p("Given below are two statements:",
    "<b>Statement I:</b> Autoimmune disorder is a condition where body defense mechanism recognizes its own cells as foreign bodies.",
    "<b>Statement II:</b> Rheumatoid arthritis is a condition where body does not attack self cells.", INTRO),
  opts(*ST), ["A"], None)

q(157, "Human Reproduction", p("At which stage of life the oogenesis process is initiated?"),
  opts("Birth", "Adult", "Puberty", "Embryonic development stage"), ["D"], None)

q(158, "Cell Cycle and Cell Division", p("Select the incorrect statement with reference to mitosis:"),
  opts("Chromosomes decondense at telophase.", "Splitting of centromere occurs at anaphase.",
       "All the chromosomes lie at the equator at metaphase.", "Spindle fibres attach to centromere of chromosomes."),
  ["D"], None)

q(159, "Biodiversity and Conservation", p("In-situ conservation refers to:"),
  opts("Conserve only endangered species", "Conserve only extinct species",
       "Protect and conserve the whole ecosystem", "Conserve only high risk species"), ["C"], None)

q(160, "Structural Organisation in Animals", p("Which of the following functions is not performed by secretions from salivary glands?"),
  opts("Lubrication of oral cavity", "Digestion of disaccharides", "Control bacterial population in mouth",
       "Digestion of complex carbohydrates"), ["B"], None)

q(161, "Locomotion and Movement",
  p(AR_INTRO,
    "<b>Assertion (A):</b> Osteoporosis is characterised by decreased bone mass and increased chances of fractures.",
    "<b>Reason (R):</b> Common cause of osteoporosis is increased levels of estrogen.", INTRO),
  opts(*AR), ["A"], None)

at(12)

q(162, "Body Fluids and Circulation",
  p("Given below are two statements:", "<b>Statement I:</b> The coagulum is formed of network of threads called thrombins.",
    "<b>Statement II:</b> Spleen is the graveyard of erythrocytes.", INTRO),
  opts(*ST), ["B"], None)

q(163, "Biological Classification",
  p("Given below are two statements:", "<b>Statement I:</b> Mycoplasma can pass through less than 1 micron filter size.",
    "<b>Statement II:</b> Mycoplasma are bacteria with cell wall", INTRO),
  opts(*ST), ["A"], None)

q(164, "Structural Organisation in Animals", p("Tegmina in cockroach, arises from:"),
  opts("Metathorax", "Prothorax and Mesothorax", "Prothorax", "Mesothorax"), ["D"], None)

q(165, "Animal Kingdom",
  p(AR_INTRO, "<b>Assertion (A):</b> All vertebrates are chordates but all chordates are not vertebrates.",
    "<b>Reason (R):</b> Notochord is replaced by vertebral column in the adult vertebrates", INTRO),
  opts(*AR), ["C"], None)

q(166, "Excretory Products and their Elimination", p("Nitrogenous waste is excreted in the form of pellet or paste by:"),
  opts("Hippocampus", "Pavo", "Ornithorhynchus", "Salamandra"), ["B"], None)

q(167, "Biomolecules",
  p(r"A dehydration reaction links two glucose molecules to produce maltose. If the formula for glucose is \(\mathrm{C_6H_{12}O_6}\) then what is the formula for maltose?"),
  opts(r"\(\mathrm{C_{12}H_{22}O_{11}}\)", r"\(\mathrm{C_{12}H_{24}O_{11}}\)", r"\(\mathrm{C_{12}H_{20}O_{10}}\)",
       r"\(\mathrm{C_{12}H_{24}O_{12}}\)"), ["A"], None)

at(13)

q(168, "Cell Cycle and Cell Division", p("Regarding Meiosis, which of the statements is incorrect?"),
  opts("Pairing of homologous chromosomes and recombination occurs in Meiosis-I", "Four haploid cells are formed at the end of Meiosis-II",
       "There are two stages in Meiosis, Meiosis-I and II", "DNA replication occurs in S phase of Meiosis-II"), ["D"], None)

q(169, "Breathing and Exchange of Gases",
  p(r"Under normal physiological conditions in human being every 100 ml of oxygenated blood can deliver ______ ml of \(\mathrm{O_2}\) to the tissues."),
  opts("4 ml", "10 ml", "2 ml", "5 ml"), ["D"], None)

q(170, "Human Reproduction",
  p("Given below are two statements",
    "<b>Statement I:</b> The release of sperms into the seminiferous tubules is called spermiation.",
    "<b>Statement II:</b> Spermiogenesis is the process of formation of sperms from spermatogonia", INTRO),
  opts(*ST), ["A"], None,
  note="Answer: Resonance gives (4), but (1) is correct: spermiation (release of sperms into the lumen of the seminiferous tubules) is correctly "
       "stated in Statement I, while spermiogenesis is the transformation of spermatids (not spermatogonia) into sperms, so Statement II is incorrect.")

q(171, "The Living World",
  p("In the taxonomic categories which hierarchical arrangement in ascending order is correct in case of animals?"),
  opts("Kingdom, Order, Class, Phylum, Family, Genus, Species", "Kingdom, Order, Phylum, Class, Family, Genus, Species",
       "Kingdom, Phylum, Class, Order, Family, Genus, Species", "Kingdom, Class, Phylum, Family, Order, Genus, Species"), ["C"], None)

q(172, "Microbes in Human Welfare",
  p("Identify the microorganism which is responsible for the production of an immunosuppressive molecule cyclosporin A:"),
  opts("<i>Aspergillus niger</i>", "<i>Streptococcus cerevisiae</i>", "<i>Trichoderma polysporum</i>", "<i>Clostridium butylicum</i>"),
  ["C"], None)

q(173, "Reproductive Health", p("Lippe's loop is a type of contraceptive used as:"),
  opts("Non-Medicated IUD", "Copper releasing IUD", "Cervical barrier", "Vault barrier"), ["A"], None)

q(174, "Molecular Basis of Inheritance",
  p("If the length of a DNA molecule is 1.1 metres, what will be the approximate number of base pairs?"),
  opts(r"\(3.3\times10^{6}\) bp", r"\(6.6\times10^{6}\) bp", r"\(3.3\times10^{9}\) bp", r"\(6.6\times10^{9}\) bp"), ["C"], None)

at(14)

q(175, "Ecosystem", p("Detritivores breakdown detritus into smaller particles. This process is called"),
  opts("Humification", "Decomposition", "Catabolism", "Fragmentation"), ["D"], None)

q(176, "Structural Organisation in Animals", p("Which of the following is not a connective tissue?"),
  opts("Cartilage", "Neuroglia", "Blood", "Adipose tissue"), ["B"], None)

q(177, "Locomotion and Movement", p("Which of the following is a correct match for disease and its symptoms?"),
  opts("Myasthenia gravis - Genetic disorder resulting in weakening and paralysis of skeletal muscle",
       "Muscular dystrophy - An auto immune disorder causing progressive degeneration of skeletal muscle",
       "Arthritis - Inflammed joints", r"Tetany - high \(\mathrm{Ca^{2+}}\) level causing rapid spasms."), ["C"], None)

q(178, "Cell: The Unit of Life", p("Which of the following statements with respect to Endoplasmic Reticulum is incorrect?"),
  opts("In prokaryotes only RER are present", "SER are the sites for lipid synthesis", "RER has ribosomes attached to ER",
       "SER is devoid of ribosomes"), ["A"], None)

q(179, "Biotechnology and its Applications",
  p("In gene therapy of Adenosine Deaminase (ADA) deficiency, the patient requires periodic infusion of genetically engineered lymphocytes because:"),
  opts("Lymphocytes from patient's blood are grown in culture, outside the body", "Genetically engineered lymphocytes are not immortal cells",
       "Retroviral vector is introduced into these lymphocytes.",
       "Gene isolated from marrow cells producing ADA is introduced into cells at embryonic stages."), ["B"], None)

q(180, "Evolution", p("Natural selection where more individuals acquire specific character value other than the mean character value, leads to:"),
  opts("Disruptive change", "Random change", "Stabilising change", "Directional change"), ["D"], None)

q(181, "Biotechnology: Principles and Processes",
  p("Given below are two statements:",
    "<b>Statement I:</b> Restriction endonucleases recognise specific sequence to cut DNA known as palindromic nucleotide sequence.",
    "<b>Statement II:</b> Restriction endonucleases cut the DNA strand a little away from the centre of the palindromic site.", INTRO),
  opts(*ST), ["C"], None)

at(15)

q(182, "Organisms and Populations",
  p(r"If '8' <i>Drosophila</i> in a laboratory population of '80' died during a week, the death rate in the population is ______ individuals per <i>Drosophila</i> per week."),
  opts("1.0", "zero", "0.1", "10"), ["C"], None)

q(183, "Animal Kingdom", p("In which of the following animals, digestive tract has additional chambers like crop and gizzard?"),
  opts("<i>Catla, Columba, Crocodilus</i>", "<i>Pavo, Psittacula, Corvus</i>", "<i>Corvus, Columba, Chameleon</i>",
       "<i>Bufo, Balaenoptera, Bangarus</i>"), ["B"], None,
  note="Answer: Resonance gives (3), but (2) is correct: crop and gizzard occur in birds (Pavo, Psittacula, Corvus); option (3) includes Chameleon, a reptile without them.")

q(184, "Biological Classification", p("Identify the asexual reproductive structure associated with <i>Penicillium</i>:"),
  opts("Gemmules", "Buds", "Zoospores", "Conidia"), ["D"], None)

q(185, "Breathing and Exchange of Gases", p("Which of the following is not the function of conducting part of respiratory system?"),
  opts("Temperature of inhaled air is brought to body temperature", r"Provides surface for diffusion of \(\mathrm{O_2}\) and \(\mathrm{CO_2}\)",
       "It clears inhaled air from foreign particles", "Inhaled air is humidified"), ["B"], None)

q(186, "Evolution", p("Which of the following statements is not true?"),
  opts("Homology indicates common ancestry", "Flippers of penguins and dolphins are a pair of homologous organs",
       "Analogous structures are a result of convergent evolution", "Sweet potato and potato is an example of analogy"), ["B"], None)

q(187, "Chemical Coordination and Integration",
  p("Which of the following are not the effects of Parathyroid hormone?",
    "(a) Stimulates the process of bone resorption",
    r"(b) Decreases \(\mathrm{Ca^{2+}}\) level in blood",
    r"(c) Reabsorption of \(\mathrm{Ca^{2+}}\) by renal tubules",
    r"(d) Decreases the absorption of \(\mathrm{Ca^{2+}}\) from digested food",
    "(e) Increases metabolism of carbohydrates",
    "Choose the most appropriate answer from the options given below"),
  opts("(a) and (e) only", "(b) and (c) only", "(a) and (c) only", "(b), (d) and (e) only"), ["D"], None,
  note="The source drops the verb of statement (b); restored as \"Decreases\" from the official question. (b), (d) and (e) are not effects of PTH, so the printed answer (4) holds.")

at(16)

q(188, "Neural Control and Coordination", p("Select the incorrect statement regarding synapses."),
  opts("Chemical synapses use neurotransmitters",
       "Impulse transmission across a chemical synapse is always faster than that across an electrical synapse",
       "The membranes of presynaptic and postsynaptic neurons are in close proximity in an electrical synapse",
       "Electrical current can flow directly from one neuron into the other across the electrical synapse"), ["B"], None)

q(189, "Reproductive Health",
  p("Match List-I with List-II with respect to methods of Contraception and their respective actions",
    table([("(a) Diaphragms", "(i) Inhibit ovulation and Implantation"),
           ("(b) Contraceptive Pills", "(ii) Increase phagocytosis of sperm within Uterus"),
           ("(c) Intra Uterine Devices", "(iii) Absence of Menstrual cycle and ovulation following parturition"),
           ("(d) Lactational Amenorrhea", "(iv) They cover the cervix blocking the entry of sperms.")]),
    "Choose the correct answer from the options given below"),
  opts("(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)",
       "(a)-(iv), (b)-(i), (c)-(iii), (d)-(ii)", "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)"), ["D"], None)

q(190, "Human Health and Disease", p("Select the incorrect statement with respect to acquired immunity"),
  opts("Anamnestic response is due to memory of first encounter",
       "Acquired immunity is non-specific type of defense present at the time of birth",
       "Primary response is produced when our body encounters a pathogen for the first time",
       "Anamnestic response is elicited on subsequent encounters with the same pathogen"), ["B"], None)

q(191, "Biotechnology and its Applications",
  p("Statements related to human Insulin are given below. Which statement(s) is/are correct about genetically engineered Insulin?",
    "(a) Pro-hormone insulin contain extra stretch of C-peptide",
    "(b) A-peptide and B-peptide chains of insulin were produced separately in <i>E.coli,</i> extracted and combined by creating disulphide bond between them.",
    "(c) Insulin used for treating Diabetes was extracted from Cattles and Pigs",
    "(d) Pro-hormone Insulin needs to be processed for converting into a mature and functional hormone",
    "(e) Some patients develop allergic reactions to the foreign insulin.",
    "Choose the most appropriate answer from the options given below"),
  opts("(c) and (d) only", "(c), (d) and (e) only", "(a), (b) and (d) only", "(b) only"), ["D"], None)

at(17)

q(192, "Biomolecules",
  p("Match List-I with List-II",
    table([("(a) Glycogen", "(i) Hormone"), ("(b) Globulin", "(ii) Biocatalyst"), ("(c) Steroids", "(iii) Antibody"),
           ("(d) Thrombin", "(iv) Storage product")], "List-I (Biological Molecules)", "List-II (Biological functions)"),
    "Choose the correct answer from the options given below"),
  opts("(a)-(ii), (b)-(iv), (c)-(iii), (d)-(i)", "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)",
       "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)", "(a)-(iv), (b)-(ii), (c)-(i), (d)-(iii)"), ["B"], None)

q(193, "Biotechnology: Principles and Processes", p("Which of the following is not a desirable feature of a cloning vector?"),
  opts("Presence of single restriction enzyme site", "Presence of two or more recognition sites",
       "Presence of origin of replication", "Presence of a marker gene"), ["B"], None)

q(194, "Molecular Basis of Inheritance",
  p(r"Ten <i>E.coli</i> cells with \(^{15}\mathrm{N}\)-ds DNA are incubated in medium containing \(^{14}\mathrm{N}\) nucleotide. After 60 minutes, how many <i>E.coli</i> cells will have DNA totally free from \(^{15}\mathrm{N}\)?"),
  opts("60 cells", "80 cells", "20 cells", "40 cells"), ["A"], None)

q(195, "Body Fluids and Circulation", p("Which one of the following statements is correct?"),
  opts("Blood moves freely from atrium to the ventricle during joint diastole.", "Increased ventricular pressure causes closing of the semilunar valves.",
       "The atrio-ventricular node (AVN) generates an action potential to stimulate atrial contraction",
       "The tricuspid and the bicuspid valves open due to the pressure exerted by simultaneous contraction of the atria."), ["D"], None)

q(196, "Principles of Inheritance and Variation",
  p("The recombination frequency between the genes a & c is 5%, b & c is 15%, b & d is 9%, a & b is 20%, c & d is 24% and a & d is 29%. What will be the sequence of these genes on a linear chromosome?"),
  opts("a, b, c, d", "a, c, b, d", "a, d, b, c", "d, b, a, c"), ["B"], None)

q(197, "Biological Classification", p("Which of the following is a correct statement?"),
  opts("Slime moulds are saprophytic organisms classified under Kingdom Monera.", "Mycoplasma have DNA, Ribosome and cell wall",
       "Cyanobacteria are a group of autotrophic organisms classified under Kingdom Monera.", "Bacteria are exclusively heterotrophic organisms."),
  ["C"], None)

at(18)

q(198, "Biodiversity and Conservation",
  p("Given below are two statements:",
    "<b>Statement I:</b> In a scrubber the exhaust from the thermal plant is passed through the electric wires to charge the dust particles.",
    "<b>Statement II:</b> Particulate matter (PM 2.5) can not be removed by scrubber but can be removed by an electrostatic precipitator.", INTRO),
  opts(*ST), ["B"], None,
  note="Syllabus: Environmental Issues (air pollution control) (not in the NEET 2026 syllabus)")

q(199, "Principles of Inheritance and Variation",
  p("If a colour blind female marries a man whose mother was also colour blind, what are the chances of her progeny having colour blindness?"),
  opts("75%", "100%", "25%", "50%"), ["B"], None)

q(200, "Structural Organisation in Animals",
  p("Match List-I with List-II",
    table([("(a) Bronchioles", "(i) Dense Regular Connective Tissue"), ("(b) Goblet cell", "(ii) Loose Connective Tissue"),
           ("(c) Tendons", "(iii) Glandular Tissue"), ("(d) Adipose Tissue", "(iv) Ciliated Epithelium")],
          "List-I (Biological Molecules)", "List-II (Biological functions)"),
    "Choose the correct answer from the options given below"),
  opts("(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)",
       "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"), ["C"], None)

paper.save()
