"""NEET (UG) 2021, code N2, Biology: Zoology (Q151 - Q200 as printed, Section A and B), from Resonance's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-cn2-zoo")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def match(rows, codes):
    return p("Match List-I with List-II.", table(rows), "Choose the correct answer from the options given below:"), opts(*codes)


def codes(*sets):
    return ["(a)-(%s), (b)-(%s), (c)-(%s), (d)-(%s)" % s for s in sets]


at(66)

q(151, "Biotechnology and its Applications", p("Which of the following is not an objective of Biofortification in crops?"),
  opts("Improve resistance to diseases", "Improve vitamin content", "Improve micronutrient and mineral content",
       "Improve protein content"), ["A"], None)

at(67)

q(152, "Animal Kingdom",
  p("Read the following statements.",
    "(a) Metagenesis is observed in Helminths",
    "(b) Echinoderms are triploblastic and coelomate animals.",
    "(c) Round worms have organ-system level of body organization.",
    "(d) Comb plates present in ctenophores help in digestion",
    "(e) Water vascular system is characteristic of Echinoderms.",
    "Choose the correct answer from the options given below."),
  opts("(a), (b) and (c) are correct", "(a), (d) and (e) are correct", "(b), (c) and (e) are correct",
       "(c), (d) and (e) are correct"), ["C"], None)

q(153, "Structural Organisation in Animals", p("Sphincter of Oddi is present at"),
  opts("Junction of hepato-pancreatic duct and duodenum", "Gastro-oesophageal junction",
       "Junction of jejunum and duodenum", "Ileo-caecal junction"), ["A"], None)

q(154, "Cell Cycle and Cell Division",
  p("Which stage of meiotic prophase shows terminalisation of chiasmata as its distinctive feature?"),
  opts("Zygotene", "Diakinesis", "Pachytene", "Leptotene"), ["B"], None)

at(68)

q(155, "Cell Cycle and Cell Division",
  p("The fruit fly has 8 chromosomes (2n) in each cell. During interphase of Mitosis if the number of chromosomes at G<sub>1</sub> phase is 8, what would be the number of chromosomes after S phase?"),
  opts("16", "4", "32", "8"), ["D"], None)

q(156, "Biotechnology and its Applications",
  p("For effective treatment of the disease, early diagnosis and understanding its pathophysiology is very important. Which of the following molecular diagnostic techniques is very useful for early detection?"),
  opts("Southern Blotting Technique", "ELISA Technique", "Hybridization Technique", "Western Blotting Technique"), ["B"], None)

q(157, "Biotechnology and its Applications",
  p("With regard to insulin choose correct options.",
    "(a) C-peptide is not present in mature insulin",
    "(b) The insulin produced by rDNA technology has C-peptide",
    "(c) The pro-insulin has C-peptide",
    "(d) A peptide and B-peptide of insulin are interconnected by disulphide bridges",
    "Choose the correct answer from the options given below."),
  opts("(b) and (c) only", "(a), (c) and (d) only", "(a) and (d) only", "(b) and (d) only"), ["B"], None)

at(69)

q(158, "Microbes in Human Welfare",
  p("Match List-I with List-II.",
    table([("(a) <i>Aspergillus niger</i>", "(i) Acetic acid"), ("(b) <i>Acetobacter aceti</i>", "(ii) Lactic acid"),
           ("(c) <i>Clostridium butylicum</i>", "(iii) Citric acid"), ("(d) <i>Lactobacillus</i>", "(iv) Butyric acid")]),
    "Choose the correct answer from the options given below:"),
  opts(*codes(("i", "ii", "iii", "iv"), ("ii", "iii", "i", "iv"), ("iv", "ii", "i", "iii"), ("iii", "i", "iv", "ii"))),
  ["D"], None)

q(159, "Animal Kingdom",
  p("Match List-I with List-II.",
    table([("(a) Metamerism", "(i) Coelenterata"), ("(b) Canal system", "(ii) Ctenophora"),
           ("(c) Comb plates", "(iii) Annelida"), ("(d) Cnidoblasts", "(iv) Porifera")]),
    "Choose the correct answer from the options given below:"),
  opts(*codes(("iii", "iv", "i", "ii"), ("iii", "iv", "ii", "i"), ("iv", "i", "ii", "iii"), ("iv", "iii", "i", "ii"))),
  ["B"], None)

at(70)

q(160, "Molecular Basis of Inheritance",
  p("If Adenine makes 30% of the DNA molecule, what will be the percentage of Thymine, Guanine and Cytosine in it?"),
  opts("T : 20 ; G : 20 ; C : 30", "T : 30 ; G : 20 ; C : 20", "T : 20 ; G : 25 ; C : 25", "T : 20 ; G : 30 ; C : 20"),
  ["B"], None)

q(161, "Breathing and Exchange of Gases", p("Select the favourable conditions required for the formation of oxyhaemoglobin at the alveoli"),
  opts("Low pO<sub>2</sub>, high pCO<sub>2</sub>, more H<sup>+</sup>, higher temperature",
       "High pO<sub>2</sub>, high pCO<sub>2</sub>, less H<sup>+</sup>, higher temperature",
       "Low pO<sub>2</sub>, low pCO<sub>2</sub>, more H<sup>+</sup>, higher temperature",
       "High pO<sub>2</sub>, low pCO<sub>2</sub>, less H<sup>+</sup>, lower temperature"), ["D"], None)

q(162, "Cell: The Unit of Life", p("The organelles that are included in the endomembrane system are"),
  opts("Endoplasmic reticulum, Golgi complex, Lysosomes and Vacuoles", "Golgi complex, Mitochondria, Ribosomes and Lysosomes",
       "Golgi complex, Endoplasmic reticulum, Mitochondria and Lysosomes",
       "Endoplasmic reticulum, Mitochondria, Ribosomes and Lysosomes"), ["A"], None)

at(71)

q(163, "Animal Kingdom",
  p("Match the following.",
    table([("(a) <i>Physalia</i>", "(i) Pearl oyster"), ("(b) <i>Limulus</i>", "(ii) Portuguese Man of War"),
           ("(c) <i>Ancylostoma</i>", "(iii) Living fossil"), ("(d) <i>Pinctada</i>", "(iv) Hookworm")]),
    "Choose the correct answer from the options given below:"),
  opts(*codes(("iv", "i", "iii", "ii"), ("ii", "iii", "iv", "i"), ("i", "iv", "iii", "ii"), ("ii", "iii", "i", "iv"))),
  ["B"], None)

q(164, "Breathing and Exchange of Gases",
  p("The partial pressures (in mm Hg) of oxygen (O<sub>2</sub>) and carbon dioxide (CO<sub>2</sub>) at alveoli (the site of diffusion) are:"),
  opts("pO<sub>2</sub> = 40 and pCO<sub>2</sub> = 45", "pO<sub>2</sub> = 95 and pCO<sub>2</sub> = 40",
       "pO<sub>2</sub> = 159 and pCO<sub>2</sub> = 0.3", "pO<sub>2</sub> = 104 and pCO<sub>2</sub> = 40"), ["D"], None)

q(165, "Reproductive Health",
  p("Match List-I with List-II.",
    table([("(a) Vaults", "(i) Entry of sperm through Cervix is blocked"), ("(b) IUDs", "(ii) Removal of Vas deferens"),
           ("(c) Vasectomy", "(iii) Phagocytosis of sperms within the Uterus"), ("(d) Tubectomy", "(iv) Removal of fallopian tube")]),
    "Choose the correct answer from the options given below:"),
  opts(*codes(("i", "iii", "ii", "iv"), ("ii", "iv", "iii", "i"), ("iii", "i", "iv", "ii"), ("iv", "ii", "i", "iii"))),
  ["A"], None)

at(72)

q(166, "Biotechnology: Principles and Processes",
  p("During the process of gene amplification using PCR, if very high temperature is not maintained in the beginning, then which of the following steps of PCR will be affected first?"),
  opts("Extension", "Denaturation", "Ligation", "Annealing"), ["B"], None)

q(167, "Biomolecules", p("Identify the incorrect pair."),
  opts("Toxin – Abrin", "Lectins – Concanavalin A", "Drugs – Ricin", "Alkaloids – Codeine"), ["C"], None)

q(168, "Locomotion and Movement",
  p("Chronic auto immune disorder affecting neuro muscular junction leading to fatigue, weakening and paralysis of skeletal muscle is called as:"),
  opts("Muscular dystrophy", "Myasthenia gravis", "Gout", "Arthritis"), ["B"], None)

q(169, "Body Fluids and Circulation", p("Which enzyme is responsible for the conversion of inactive fibrinogens to fibrins?"),
  opts("Renin", "Epinephrine", "Thrombokinase", "Thrombin"), ["D"], None)

q(170, "Cell Cycle and Cell Division", p("The centriole undergoes duplication during"),
  opts("Prophase", "Metaphase", "G<sub>2</sub> phase", "S-phase"), ["D"], None)

at(73)

q(171, "Animal Kingdom", p("Which one of the following organisms bears hollow and pneumatic long bones?"),
  opts("<i>Hemidactylus</i>", "<i>Macropus</i>", "<i>Ornithorhynchus</i>", "<i>Neophron</i>"), ["D"], None)

q(172, "Human Reproduction", p("Receptors for sperm binding in mammals are present on:"),
  opts("Vitelline membrane", "Perivitelline space", "Zona pellucida", "Corona radiata"), ["C"], None)

q(173, "Biotechnology: Principles and Processes",
  p("A specific recognition sequence identified by endonucleases to make cuts at specific positions within the DNA is:"),
  opts("Okazaki sequences", "Palindromic Nucleotide sequences", "Poly (A) tail sequences", "Degenerate primer sequence"), ["B"], None)

q(174, "Principles of Inheritance and Variation",
  p("In a cross between a male and female, both heterozygous for sickle cell anaemia gene, what percentage of the progeny will be diseased?"),
  opts("75%", "25%", "100%", "50%"), ["B"], None)

q(175, "Molecular Basis of Inheritance",
  p("Which is the \"Only enzyme\" that has \"Capability\" to catalyse initiation, Elongation and Termination in the process of transcription in prokaryotes"),
  opts("DNA dependent RNA polymerase", "DNA ligase", "DNase", "DNA dependent DNA polymerase"), ["A"], None)

at(74)

q(176, "Structural Organisation in Animals", p("<i>Succus entericus</i> is referred to as:"),
  opts("Intestinal juice", "Gastric juice", "Chyme", "Pancreatic juice"), ["A"], None)

q(177, "Reproductive Health", p("Which one of the following is an example of Hormone releasing IUD?"),
  opts("LNG 20", "Cu 7", "Multiload 375", "CuT"), ["A"], None)

q(178, "Reproductive Health",
  p("Venereal diseases can spread through:",
    "(a) Using sterile needles",
    "(b) Transfusion of blood from infected person",
    "(c) Infected mother to foetus",
    "(d) Kissing",
    "(e) Inheritance",
    "Choose the correct answer from the options given below."),
  opts("(b), (c) and (d) only", "(b) and (c) only", "(a) and (c) only", "(a), (b) and (c) only"), ["B"], None)

q(179, "Biodiversity and Conservation", p("Dobson units are used to measure thickness of:"),
  opts("Stratosphere", "Ozone", "Troposphere", "CFCs"), ["B"], None)

at(75)

q(180, "Body Fluids and Circulation", p("Persons with 'AB' blood group are called as \"Universal recipients\". This is due to:"),
  opts("Absence of antigen A and B in plasma", "Presence of antibodies, anti-A and anti-B on RBCs",
       "Absence of antibodies, anti-A and anti-B, in plasma", "Absence of antigens A and B on the surface of RBCs"), ["C"], None)

q(181, "Molecular Basis of Inheritance", p("Which of the following RNAs is not required for the synthesis of protein?"),
  opts("tRNA", "rRNA", "siRNA", "mRNA"), ["C"], None)

q(182, "Structural Organisation in Animals", p("Which of the following statements wrongly represents the nature of smooth muscle?"),
  opts("They are involuntary muscles", "Communication among the cells is performed by intercalated discs",
       "These muscles are present in the wall of blood vessels", "The muscle have no striations"), ["B"], None)

q(183, "Structural Organisation in Animals", p("Which of the following characteristics is incorrect with respect to cockroach?"),
  opts("Hypopharynx lies within the cavity enclosed by the mouth parts", "In females, 7th-9th sterna together form a genital pouch.",
       "10th abdominal segment in both sexes, bears a pair of anal cerci.",
       "A ring of gastric caeca is present at the junction of midgut and hind gut"), ["D"], None)

at(76)

q(184, "Animal Kingdom", p("Which one of the following belongs to the family Muscidae?"),
  opts("Grasshopper", "Cockroach", "Housefly", "Fire fly"), ["C"], None)

q(185, "Chemical Coordination and Integration", p("Erythropoietin hormone which stimulates R.B.C. formation is produced by:"),
  opts("The cells of rostral adenohypophysis", "The cells of bone marrow", "Juxtaglomerular cells of the kidney",
       "Alpha cells of pancreas"), ["C"], None)

q(186, "Human Health and Disease",
  p("Match List-I with List-II",
    table([("(a) Filariasis", "(i) <i>Haemophilus influenzae</i>"), ("(b) Amoebiasis", "(ii) <i>Trichophyton</i>"),
           ("(c) Pneumonia", "(iii) <i>Wuchereria bancrofti</i>"), ("(d) Ringworm", "(iv) <i>Entamoeba histolytica</i>")]),
    "Choose the correct answer from the options given below."),
  opts(*codes(("iii", "iv", "i", "ii"), ("i", "ii", "iv", "iii"), ("ii", "iii", "i", "iv"), ("iv", "i", "iii", "ii"))),
  ["A"], None)

at(77)

q(187, "Animal Kingdom",
  p("Following are the statements about prostomium of earthworm.",
    "(a) It serves as a covering for mouth.",
    "(b) It helps to open cracks in the soil into which it can crawl.",
    "(c) It is one of the sensory structures.",
    "(d) It is the first body segment.",
    "Choose the correct answer from the options given below."),
  opts("(a), (b) and (d) are correct", "(a), (b), (c) and (d) are correct", "(b) and (c) are correct",
       "(a), (b) and (c) are correct"), ["B"], None,
  note="Syllabus: Morphology and Anatomy of Earthworm (not in the NEET 2026 syllabus)")

q(188, "Evolution",
  p("Match List-I with List-II",
    table([("(a) Adaptive radiation", "(i) Selection of resistant varieties due to excessive use of herbicides and pesticides"),
           ("(b) Convergent evolution", "(ii) Bones of forelimbs in Man and Whale"),
           ("(c) Divergent evolution", "(iii) Wings of butterfly and Bird"),
           ("(d) Evolution by anthropogenic action", "(iv) Darwin Finches")]),
    "Choose the correct answer from the options given below."),
  opts(*codes(("iii", "ii", "i", "iv"), ("ii", "i", "iv", "iii"), ("i", "iv", "iii", "ii"), ("iv", "iii", "ii", "i"))),
  ["D"], None)

at(78)

q(189, "Biomolecules",
  p("Following are the statements with reference to 'lipids'.",
    "(a) Lipids having only single bonds are called unsaturated fatty acids.",
    "(b) Lecithin is a phospholipid.",
    "(c) Trihydroxy propane is glycerol.",
    "(d) Palmitic acid has 20 carbon atoms including carboxyl carbon.",
    "(e) Arachidonic acid has 16 carbon atoms.",
    "Choose the correct answer from the options given below."),
  opts("(c) and (d) only", "(b) and (c) only", "(b) and (e) only", "(a) and (b) only"), ["B"], None)

q(190, "Breathing and Exchange of Gases",
  p("<b>Assertion (A):</b> A person goes to high altitude and experiences 'altitude sickness' with symptoms like breathing difficulty and heart palpitations.",
    "<b>Reason (R):</b> Due to low atmospheric pressure at high altitude, the body does not get sufficient oxygen.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both (A) and (R) are true but (R) is not the correct explanation of (A)", "(A) is true but (R) is false",
       "(A) is false but (R) is true", "Both (A) and (R) are true and (R) is the correct explanation of (A)"), ["D"], None)

at(79)

q(191, "Organisms and Populations",
  p("Match List-I with List-II",
    table([("(a) Allen's Rule", "(i) Kangaroo rat"), ("(b) Physiological adaptation", "(ii) Desert lizard"),
           ("(c) Behavioural adaptation", "(iii) Marine fish at depth"), ("(d) Biochemical adaptation", "(iv) Polar seal")]),
    "Choose the correct answer from the options given below."),
  opts(*codes(("iv", "i", "iii", "ii"), ("iv", "i", "ii", "iii"), ("iv", "iii", "ii", "i"), ("iv", "ii", "iii", "i"))),
  ["B"], None)

q(192, "Molecular Basis of Inheritance", p("Which one of the following statements about Histones is wrong?"),
  opts("The pH of histones is slightly acidic.", "Histones are rich in amino acids – Lysine and Arginine.",
       "Histones carry positive charge in the side chain.", "Histones are organized to form a unit of 8 molecules."), ["A"], None)

at(80)

q(193, "Molecular Basis of Inheritance",
  p("<b>Statement I:</b> The codon 'AUG' codes for methionine and phenylalanine.",
    "<b>Statement II:</b> 'AAA' and 'AAG' both codons code for the amino acid lysine.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both Statement I and Statement II are false", "Statement I is correct but Statement II is false",
       "Statement I is incorrect but Statement II is true", "Both Statement I and Statement II are true"), ["C"], None,
  note="Answer: Resonance (paper and key) gives (2), but (3) is correct because AUG codes only for methionine (Statement I is incorrect) and AAA/AAG both code for lysine (Statement II is true); (2) would need Statement II to be false, which it is not. The printed Statement I is garbled ('methionine phenylalanin'); the Hindi text reads 'methionine and phenylalanine'.")

q(194, "Locomotion and Movement",
  p("Match List-I with List-II.",
    table([("(a) Scapula", "(i) Cartilaginous joints"), ("(b) Cranium", "(ii) Flat bone"),
           ("(c) Sternum", "(iii) Fibrous joints"), ("(d) Vertebral column", "(iv) Triangular flat bone")]),
    "Choose the correct answer from the options given below."),
  opts(*codes(("ii", "iii", "iv", "i"), ("iv", "ii", "iii", "i"), ("iv", "iii", "ii", "i"), ("i", "iii", "ii", "iv"))),
  ["C"], None)

at(81)

q(195, "Human Reproduction", p("Which of the following secretes the hormone, relaxin, during the later phase of pregnancy?"),
  opts("Corpus luteum", "Foetus", "Uterus", "Graafian follicle"), ["A"], None)

q(196, "Structural Organisation in Animals",
  p("Identify the types of cell junctions that help to stop the leakage of the substances across a tissue and facilitation of communication with neighbouring cells via rapid transfer of ions and molecules."),
  opts("Tight junctions and Gap junctions, respectively.", "Adhering junctions and Tight junctions, respectively",
       "Adhering junctions and Gap junctions, respectively.", "Gap junctions and Adhering junctions, respectively"), ["A"], None)

q(197, "Human Reproduction", p("Which of these is not an important component of initiation of parturition in humans?"),
  opts("Synthesis of prostaglandins", "Release of Oxytocin", "Release of Prolactin",
       "Increase in estrogen and progesterone ratio"), ["C"], None)

q(198, "Biotechnology and its Applications",
  p("Which of the following is not a step in Multiple Ovulation Embryo Transfer Technology (MOET)?"),
  opts("Cow yields about 6-8 eggs at a time", "Cow is fertilized by artificial insemination",
       "Fertilized eggs are transferred to surrogate mothers at 8-32 cell stage",
       "Cow is administered hormone having LH like activity for super ovulation"), ["D"], None)

at(82)

q(199, "Locomotion and Movement", p("During muscular contraction which of the following events occur?",
    "(a) 'H' zone disappears", "(b) 'A' band widens", "(c) 'I' band reduces in width",
    "(d) Myosin hydrolyzes ATP, releasing the ADP and Pi", "(e) Z-lines attached to actins are pulled inwards",
    "Choose the correct answer from the options given below."),
  opts("(a), (b), (c), (d) only", "(b), (c), (d), (e) only", "(b), (d), (e), (a) only", "(a), (c), (d), (e) only"), ["D"], None)

q(200, "Biotechnology and its Applications", p("The Adenosine deaminase deficiency results into:"),
  opts("Parkinson's disease", "Digestive disorder", "Addison's disease", "Dysfunction of Immune system"), ["D"], None)

paper.save()
