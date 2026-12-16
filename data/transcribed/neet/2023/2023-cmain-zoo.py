"""NEET (UG) 2023, Biology: Zoology (Q151 - Q200 as printed, Section A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmain-zoo")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List I", h2="List II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


AR = ["Both A and R are true but R is NOT the correct explanation of A.", "A is true but R is false.",
      "A is false but R is true.", "Both A and R are true and R is the correct explanation of A."]
ST = ["Both Statement I and Statement II are false.", "Statement I is true but Statement II is false.",
      "Statement I is false but Statement II is true.", "Both Statement I and Statement II are true."]
AI = "In the light of the above statements, choose the correct answer from the options given below:"
CA = "Choose the correct answer from the options given below:"

at(10)

q(151, "Biomolecules",
  p("Given below are two statements:",
    "Statement I: A protein is imagined as a line, the left end represented by first amino acid (C-terminal) and the right end represented by last amino acid (N-terminal)",
    "Statement II: Adult human haemoglobin, consists of 4 subunits (two subunits of \\(\\alpha\\) type and two subunits of \\(\\beta\\) type.)", AI),
  opts(*ST), ["C"], None)

q(152, "Animal Kingdom", p("Radial symmetry is NOT found in adults of phylum"),
  opts("Hemichordata", "Coelenterata", "Echinodermata", "Ctenophora"), ["A"], None)

q(153, "Human Reproduction",
  p("Which of the following statements are correct regarding female reproductive cycle?",
    "A. In non-primate mammals cyclical changes during reproduction are called oestrus cycle.",
    "B. First menstrual cycle begins at puberty and is called menopause.",
    "C. Lack of menstruation may be indicative of pregnancy.",
    "D. Cyclic menstruation extends between menarche and menopause.",
    "Choose the most appropriate answer from the options given below:"),
  opts("A and B only", "A, B and C only", "A, C and D only", "A and D only"), ["C"], None)

q(154, "Excretory Products and their Elimination",
  p("Given below are statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A:</b> Nephrons are of two types: Cortical &amp; Juxta medullary, based on their relative position in cortex and medulla.",
    "<b>Reason R:</b> Juxta medullary nephrons have short loop of Henle whereas, cortical nephrons have longer loop of Henle.", AI),
  opts(*AR), ["B"], None)

at(11)

q(155, "Neural Control and Coordination",
  p("Match List I with List II with respect to human eye.",
    table([("A. Fovea", "I. Visible coloured portion of eye that regulates diameter of pupil."),
           ("B. Iris", "II. External layer of eye formed of dense connective tissue."),
           ("C. Blind spot", "III. Point of greatest visual acuity or resolution."),
           ("D. Sclera", "IV. Point where optic nerve leaves the eyeball and photoreceptor cells are absent.")]),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-I, B-IV, C-III, D-II", "A-II, B-I, C-III, D-IV", "A-III, B-I, C-IV, D-II"), ["D"], None)

q(156, "Cell: The Unit of Life",
  p("Which of the following are NOT considered as the part of endomembrane system?",
    "A. Mitochondria", "B. Endoplasmic Reticulum", "C. Chloroplasts", "D. Golgi complex", "E. Peroxisomes",
    "Choose the most appropriate answer from the options given below:"),
  opts("A, C and E only", "A and D only", "A, D and E only", "B and D only"), ["A"], None)

q(157, "Principles of Inheritance and Variation", p("Broad palm with single palm crease is visible in a person suffering from-"),
  opts("Turner's syndrome", "Klinefelter's syndrome", "Thalassemia", "Down's syndrome"), ["D"], None)

q(158, "Body Fluids and Circulation",
  p("Match List I with List II.",
    table([("A. P-wave", "I. Beginning of systole"), ("B. Q-wave", "II. Repolarisation of ventricles"),
           ("C. QRS complex", "III. Depolarisation of atria"), ("D. T wave", "IV. Depolarisation of ventricles")]),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-II, B-IV, C-I, D-III", "A-I, B-II, C-III, D-IV", "A-III, B-I, C-IV, D-II"), ["D"], None)

q(159, "Reproductive Health",
  p("Which one of the following common sexually transmitted diseases is completely curable when detected early and treated properly?"),
  opts("Gonorrhoea", "Hepatitis-B", "HIV Infection", "Genital herpes"), ["A"], None)

at(12)

q(160, "Structural Organisation in Animals",
  p("Match List I with List II.",
    table([("(Cells)<br>A. Peptic cells", "(Secretion)<br>I. Mucus"), ("B. Goblet cells", "II. Bile juice"),
           ("C. Oxyntic cells", "III. Proenzyme pepsinogen"),
           ("D. Hepatic cells", "IV. HCl and intrinsic factor for absorption of vitamin B<sub>12</sub>")]),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-I, C-III, D-IV", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-IV, B-III, C-II, D-I"), ["B"], None)

q(161, "Human Reproduction",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A:</b> Endometrium is necessary for implantation of blastocyst.",
    "<b>Reason R:</b> In the absence of fertilization, the corpus luteum degenerates that causes disintegration of endometrium.", AI),
  opts(*AR), ["D"], None)

q(162, "Biotechnology: Principles and Processes", p("Which of the following is not a cloning vector?"),
  opts("YAC", "pBR322", "Probe", "BAC"), ["C"], None)

q(163, "Excretory Products and their Elimination",
  p("Match List I with List II.",
    table([("A. Taenia", "I. Nephridia"), ("B. Paramoecium", "II. Contractile vacuole"),
           ("C. Periplaneta", "III. Flame cells"), ("D. Pheretima", "IV. Urecose gland")]),
    "Choose the correct answer from the options give below:"),
  opts("A-I, B-II, C-IV, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV"), ["B"], None)

q(164, "Structural Organisation in Animals",
  p("Given below are two statements:", "Statement I: Ligaments are dense irregular tissue.",
    "Statement II: Cartilage is dense regular tissue.", AI),
  opts(*ST), ["A"], None)

at(13)

q(165, "Cell: The Unit of Life", p("Which of the following functions is carried out by cytoskeleton in a cell?"),
  opts("Protein synthesis", "Motility", "Transportation", "Nuclear division"), ["B"], None)

q(166, "Molecular Basis of Inheritance",
  p("Match List I with List II.",
    table([("A. Gene 'a'", "I. \\(\\beta\\)-galactosidase"), ("B. Gene 'y'", "II. Transacetylase"),
           ("C. Gene 'i'", "III. Permease"), ("D. Gene 'z'", "IV. Repressor protein")]),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-II, B-I, C-IV, D-III"), ["A"], None)

q(167, "Ecosystem", p("Which of the following statements is correct?"),
  opts("Biomagnification refers to increase in concentration of the toxicant at successive trophic levels.",
       "Presence of large amount of nutrients in water restricts 'Algal Bloom'",
       "Algal Bloom decreases fish mortality",
       "Eutrophication refers to increase in domestic sewage and waste water in lakes."), ["A"], None)

q(168, "Principles of Inheritance and Variation",
  p("Which one of the following symbols represents mating between relatives in human pedigree analysis?"),
  opts(img(168, 13, (205, 835, 360, 900), "pedigree symbol: a square and a circle joined by a double line"),
       img(168, 13, (630, 785, 780, 890), "pedigree symbol: a square and a circle joined by a line with a vertical line down to a filled square"),
       img(168, 13, (205, 905, 360, 955), "pedigree symbols: a filled square, a filled circle and a filled diamond"),
       img(168, 13, (630, 900, 780, 965), "pedigree symbol: a square and a circle joined by a single line")),
  ["A"], None)

q(169, "Structural Organisation in Animals",
  p("Once the undigested and unabsorbed substances enter the caecum, their backflow is prevented by-"),
  opts("Ileo caecal valve", "Gastro-oesophageal sphincter", "Pyloric sphincter", "Sphincter of Oddi"), ["A"], None)

q(170, "Biotechnology and its Applications",
  p("Which one of the following techniques does not serve the purpose of early diagnosis of a disease for its early treatment?"),
  opts("Serum and Urine analysis", "Polymerase Chain Reaction (PCR) technique",
       "Enzyme Linked Immuno-Sorbent Assay (ELISA) technique", "Recombinant DNA Technology"), ["A"], None)

at(14)

q(171, "Biomolecules",
  p("Given below are two statements:",
    "<b>Statement I:</b> Low temperature preserves the enzyme in a temporarily inactive state whereas high temperature destroys enzymatic activity because proteins are denatured by heat.",
    "<b>Statement II:</b> When the inhibitor closely resembles the substrate in its molecular structure and inhibits the activity of the enzyme, it is known as competitive inhibitor.", AI),
  opts(*ST), ["D"], None)

q(172, "Locomotion and Movement",
  p("Match List I with List II.",
    table([("(Type of Joint)<br>A. Cartilaginous Joint", "(Found between)<br>I. Between flat skull bones"),
           ("B. Ball and Socket Joint", "II. Between adjacent vertebrae in vertebral column"),
           ("C. Fibrous Joint", "III. Between carpal and metacarpal of thumb"),
           ("D. Saddle Joint", "IV. Between Humerus and Pectoral girdle")]),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-I, D-III", "A-I, B-IV, C-III, D-II", "A-II, B-IV, C-III, D-I", "A-III, B-I, C-II, D-IV"), ["A"], None)

q(173, "Human Reproduction",
  p("Given below are two statements:",
    "Statement I: Vas deferens receives a duct from seminal vesicle and opens into urethra as the ejaculatory duct.",
    "Statement II: The cavity of the cervix is called cervical canal which along with vagina forms birth canal.", AI),
  opts("Both Statement I and Statement II are false.", "Statement I is correct but Statement II is false.",
       "Statement I incorrect but Statement II is true.", "Both Statement I and Statement II are true."), ["D"], None)

q(174, "Human Health and Disease", p("In which blood corpuscles, the HIV undergoes replication and produces progeny viruses?"),
  opts("B-lymphocytes", "Basophils", "Eosinophils", "T<sub>H</sub> cells"), ["D"], None)

q(175, "Human Health and Disease",
  p("Match List I with List II.",
    table([("A. Heroin", "I. Effect on cardiovascular system"), ("B. Marijuana", "II. Slow down body function"),
           ("C. Cocaine", "III. Painkiller"), ("D. Morphine", "IV. Interfere with transport of dopamine")]),
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III"), ["D"], None)

at(15)

q(176, "Breathing and Exchange of Gases", p("Vital capacity of lung is"),
  opts("IRV + ERV + TV + RV", "IRV + ERV + TV + RV", "IRV + ERV + TV", "IRV + ERV"), ["C"], None)

q(177, "Evolution", p("Select the correct group/set of Australian Marsupials exhibiting adaptive radiation."),
  opts("Numbat, Spotted cuscus, Flying Phalanger", "Mole, Flying squirrel, Tasmanian tiger cat",
       "Lemur, Anteater, Wolf", "Tasmanian wolf, Bobcat, Marsupial mole"), ["A"], None)

q(178, "Chemical Coordination and Integration",
  p("Match List I with List II.",
    table([("A. CCK", "I. Kidney"), ("B. GIP", "II. Heart"), ("C. ANF", "III. Gastric gland"), ("D. ADH", "IV. Pancreas")]),
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-II, C-IV, D-I", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-III, D-I", "A-IV, B-III, C-II D-I"), ["D"], None)

q(179, "Reproductive Health",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A:</b> Amniocentesis for sex determination is one of the strategies of Reproductive and Child Health Care Programme.",
    "<b>Reason R:</b> Ban on amniocentesis checks increasing menace of female foeticide.", AI),
  opts(*AR), ["C"], None)

q(180, "Evolution",
  p("Given below are two statements:", "<b>Statement I:</b> RNA mutates at a faster rate.",
    "<b>Statement II:</b> Viruses having RNA genome and shorter life span mutate and evolve faster.", AI),
  opts(*ST), ["D"], None)

at(16)

q(181, "Reproductive Health",
  p("Match <b>List I</b> with <b>List II</b>.",
    table([("A. Vasectomy", "I. Oral method"), ("B. Coitus interruptus", "II. Barrier method"),
           ("C. Cervical caps", "III. Surgical method"), ("D. Saheli", "IV. Natural method")]),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-II, D-I", "A-II, B-III, C-I, D-IV", "A-IV, B-II, C-I, D-III", "A-III, B-I, C-IV, D-II"), ["A"], None)

q(182, "Ecosystem",
  p("Given below are two statements:",
    "<b>Statements I:</b> Electrostatic precipitator is most widely used in thermal power plant.",
    "<b>Statements II:</b> Electrostatic precipitator in thermal power plant removes ionising radiations.",
    "In the light of the above statements, choose the <i>most appropriate</i> answer from the options given below:"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect.",
       "Statement I incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."), ["B"], None)

q(183, "Cell: The Unit of Life",
  p("Given below are two statements:",
    "<b>Statement I:</b> In prokaryotes, the positively charged DNA is held with some negatively charged proteins in a region called nucleoid.",
    "<b>Statement II:</b> In eukaryotes, the negatively charged DNA is wrapped around the positively charged histone octamer to form nucleosome.",
    "In the light of the above statements. Choose the correct answer from the option below:"),
  opts("Both Statement I and Statement II are false.", "Statement I is correct but Statement II is false.",
       "Statement I incorrect but Statement II is true.", "Both Statement I and Statement II are true."), ["C"], None)

q(184, "Human Health and Disease",
  p("Match <b>List I</b> with <b>List II</b>.",
    table([("A. Ringworm", "I. <i>Haemophilus influenzsae</i>"), ("B. Filariasis", "II. <i>Trichophyton</i>"),
           ("C. Malaria", "III. <i>Wuchereria bancrofti</i>"), ("D. Pneumonia", "IV. <i>Plasmodium vivax</i>")]),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-I, D-IV", "A-III, B-II, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-II, B-III, C-IV, D-I"), ["D"], None,
  note="Answer: Resonance prints (1), but option (1) pairs malaria with Haemophilus influenzae and pneumonia with Plasmodium vivax; "
       "(4) A-II, B-III, C-IV, D-I is the correct matching (ringworm-Trichophyton, filariasis-Wuchereria, malaria-Plasmodium, pneumonia-Haemophilus).")

at(17)

q(185, "Organisms and Populations",
  p("Match <b>List I</b> and <b>List II</b>.",
    table([("(Interacting species)<br>A. A Leopard and a Lion in a forest/grassland", "(Name of Interaction)<br>I. Competition"),
           ("B. A Cuckoo laying egg in a Crow's nest", "II. Brood parasitism"),
           ("C. Fungi and root of a higher plant in Mycorrtizae", "III. Mutualism"),
           ("D. A cattle egret and a Cattle in a filed", "IV. Commensalism")]),
    ),
  opts("A-I, B-II, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV"), ["D"], None)

q(186, "Body Fluids and Circulation",
  p("Which of the following statements are correct ?",
    "A. Basophils are most abundant cells of the total WBCs",
    "B. Basophils secrete histamine, serotonin and heparin",
    "C. Basophils are involved in inflammatory response.",
    "D. Basophils have kidney shaped nucleus",
    "E. Basophils are agranulocytes", "Choose the correct answer from the options given below:"),
  opts("C and E only", "B and C only", "A and B only", "D and E only"), ["B"], None)

q(187, "Structural Organisation in Animals",
  p("Match <b>List I</b> with <b>List II</b>.",
    table([("A. Mast cells", "I. Ciliated epithelium"), ("B. Inner surface of bronchiole", "II. Areolar connective tissue"),
           ("C. Blood", "III. Cuboidal epithelium"), ("D. Tubular parts of nephron", "IV. specialised connective tissue")]),
    "Choose the correct answer from the options give below :"),
  opts("A-II, B-III, C-I, D-IV", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-II, D-I", "A-I, B-II, C-IV, D-III"), ["B"], None)

q(188, "Cell Cycle and Cell Division",
  p("Select the correct statements.",
    "A. Tetrad formation is seen during Leptotene.",
    "B. During Anaphase, the centromeres split and chromatids separate.",
    "C. Terminalization takes place during Pachytene.",
    "D. Nucleolus, Golgi complex and ER are reformed during Telophase.",
    "E. Crossing over takes place between sister chromatid of homologous chromosome.",
    "Choose the correct answer from the options given below:"),
  opts("B and D only", "A, C and E only", "B and E only", "A and C only"), ["A"], None)

at(18)

q(189, "Structural Organisation in Animals",
  p("In cockroach, excretion is brought about by-", "A. Phallic gland", "B. Urecose gland", "C. Nephrocytes", "D. Fat body",
    "E. Collaterial glands", "Choose the correct answer from the options given below.:"),
  opts("A, B and E only", "B, C and D only", "B and D only", "A and E only"), ["B"], None)

q(190, "Cell Cycle and Cell Division",
  p("Given below are two statements:", "Statement I: During Go phase of cell cycle, the cell is metabolically inactive.",
    "Statement II: The centrosome undergoes duplication during S phase of interphase. In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."), ["C"], None)

q(191, "Animal Kingdom",
  p("Select the correct statements with reference to chordates.",
    "A. Presence of a mid-dorsal, solid and double nerve cord.", "B. Presence of closed circulatory system.",
    "C. Presence of paired pharyngeal gillslits.", "D. Presence of dorsal heart",
    "E. Triploblastic pseudocoelomate animals.", "Choose the correct answer from the options given below:"),
  opts("B and C only", "B, D and E only", "C, D and E only", "A, C and D only"), ["A"], None)

q(192, "Organisms and Populations",
  p("Match List I with List II.",
    table([("A. Logistic growth", "I. Unlimited resource availability condition"),
           ("B. Exponential growth", "II. Limited resource availability growth"),
           ("C. Expanding age pyramid", "III. The percent individuals of pre-reproductive age is largest followed by reproductive and post reproductive age groups"),
           ("D. Stable age pyramid", "IV. The percent individuals of pre-reproductives and reproductive age group are same")]),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-I, D-IV", "A-II, B-IV, C-I, D-III", "A-II, B-IV, C-III, D-I", "A-II, B-I, C-III, D-IV"), ["D"], None)

at(19)

q(193, "Molecular Basis of Inheritance",
  p("Which one of the following is the sequence on corresponding coding strand, if the sequence on mRNA formed is as follows",
    "5' AUCGAUCGAUCGAUCGAUCG AUCGAUCG 3'?"),
  opts("3' UAGCUAGCUAGCUAGCUA GCUAGCUAGC 5'", "5' ATCGATCGATCGATCGATCG ATCGATCG 3'",
       "3' ATCGATCGATCGATCGATCG ATCGATCG 5'", "5' UAGCUAGCUAGCUAGCUA GCUAGC UAGC 3'"), ["B"], None)

q(194, "Structural Organisation in Animals",
  p("Which of the following is characteristic feature of cockroach regarding sexual dimorphism?"),
  opts("Presence of anal styles", "Presence of sclerites", "Presence of anal cerci", "Dark brown body colour and anal cerci"),
  ["A"], None)

q(195, "Locomotion and Movement",
  p("Which of the following statements are correct regarding skeletal muscle?",
    "A. Muscle bundles are held together by collagenous connective tissue layer called fascicle.",
    "B. Sarcoplasmic reticulum of muscle fibre is a store house of calcium ions.",
    "C. Striated appearance of skeletal muscle fibre is due to distribution pattern of actin and myosin proteins.",
    "D. M line is considered as functional unit of contraction called sarcomere.",
    "Choose the most appropriate answer from the options given below:"),
  opts("B and C only", "A, C and D only", "C and D only", "A, B and C only"), ["A"], None)

q(196, "Animal Kingdom", p("The unique mammalian characteristics are:"),
  opts("hairs, pinna and mammary glands", "hairs, pinna and indirect development",
       "pinna, monocondylic skull and mammary glands", "hairs, tympanic membrane and mammary glands"), ["A"], None)

q(197, "Principles of Inheritance and Variation", p("Which one of the following is NOT an advantage of inbreeding?"),
  opts("It exposes harmful recessive genes that are eliminated by selection.",
       "Elimination of less desirable genes and accumulation of superior genes takes place due to it.",
       "It decreases the productivity of inbred population, after continuous inbreeding.",
       "It decreases homozygosity."), ["C"], None, status="NEEDS_REVIEW",
  note="Resonance gives (3). Both (3) (inbreeding depression, a disadvantage) and (4) (inbreeding increases homozygosity, so 'decreases homozygosity' is wrong and not an advantage) are defensible as 'NOT an advantage'; cannot decide the intended key.")

q(198, "Neural Control and Coordination",
  p("The parts of human brain that helps in regulation of sexual behaviour, expression of excitement, pleasure, rage, fear etc. are:"),
  opts("Corpora quadrigemina &amp; hippocampus", "Brain stem &amp; epithalamus", "Corpus callosum and thalamus",
       "Limbic system &amp; hypothalamus"), ["D"], None)

at(20)

q(199, "Excretory Products and their Elimination",
  p("Which of the following statements are correct?",
    "A. An excessive loss of body fluid from the body switches off osmoreceptors.",
    "B. ADH facilitates water reabsorption to prevent diuresis.", "C. ANF causes vasodilation.",
    "D. ADH causes increase in blood pressure.", "E. ADH is responsible for decrease in GFR.",
    "Choose the correct answer from the options given below:"),
  opts("B, C and D only", "A, B and E only", "C, D and E only", "A and B only"), ["A"], None)

q(200, "Chemical Coordination and Integration",
  p("Which of the following are NOT under the control of thyroid hormone?",
    "A. Maintenance of water and electrolyte balance", "B. Regulation of basal metabolic rate",
    "C. Normal rhythm of sleep-wake cycle", "D. Development of immune system", "E. Support the process of R.B.Cs formation",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "C and D only", "D and E only", "A and D only"), ["B"], None,
  note="Answer: Resonance gives (3), but (2) is correct: thyroid hormone supports RBC formation (E) and water-electrolyte balance (A) and regulates BMR (B), "
       "whereas the sleep-wake rhythm (melatonin) and development of the immune system (thymus) are not thyroid functions, so C and D are NOT under its control.")

paper.save()
