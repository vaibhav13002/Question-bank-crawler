"""AIPMT 2010 Mains, code C, Biology (lower half): Q1 - Q30 as printed (Biology is Q1-60), from the Easy Biology Class paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cmain-bio1")
q, img, at = paper.q, paper.img, paper.at


at(2)

q(1, "Locomotion and Movement", p("Which one of the following pairs of structures is correctly matched with their correct description?"),
  opts("Tibia and fibula - Both form parts of knee joint",
       "Cartilage and cornea - No blood supply but do require oxygen for respiratory need",
       "Shoulder joint and elbow joint - Ball and socket type of joint",
       "Premolars and molars - 20 in all and 3-rooted"),
  ["B"], p("Cartilage is avascular, as the blood vessels innervate only perichondrium. In the formation of knee joint, tibia is involved with femur."))

q(2, "Cell: The Unit of Life",
  p("Identify the components labelled A, B, C and D in the diagram below from the list (i) to (viii) given along with",
    img(2, 2, (198, 1105, 470, 1470), "cell diagram showing a nucleus (C), mitochondria and endoplasmic reticulum with parts labelled A, B, C and D"),
    "Components:",
    "(i) Cristae of mitochondria", "(ii) Inner membrane of mitochondria", "(iii) Cytoplasm", "(iv) Smooth endoplasmic reticulum",
    "(v) Rough endoplasmic reticulum", "(vi) Mitochondrial matrix", "(vii) Cell vacuole", "(viii) Nucleus",
    "The correct components are :"),
  opts("A - (v), B - (iv), C - (viii), D - (iii)", "A - (i), B - (iv), C - (viii), D - (vi)",
       "A - (vi), B - (v), C - (iv), D - (vii)", "A - (v), B - (i), C - (iii), D - (ii)"),
  ["A"], p("Golgi and ER are often found associated to nuclear membrane."))

q(3, "Body Fluids and Circulation", p("Fastest distribution of some injectible material/medicine and with no risk of any kind can be achieved by injecting it into the"),
  opts("Muscles", "Arteries", "Veins", "Lymph vessels"), ["C"],
  p("Intravenous injection is given for rapid distribution of drugs/substance. Intramuscular injection is given for producing local effect."))

at(3)

q(4, "Molecular Basis of Inheritance", p("Which one of the following statements about the particular entity is true?"),
  opts("<i>Centromere</i> is found in animal cells, which produces aster during cell division",
       "The <i>gene for producing insulin</i> is present in every body cell",
       "<i>Nucleosome</i> is formed of nucleotides", "<i>DNA</i> consists of a core of eight histones"),
  ["B"], p("'Centromere' is found in chromosomes where two chromatids are attached.",
           "'Insulin' gene is found in every body cell but is not expressed in all cells."))

q(5, "Principles of Inheritance and Variation",
  p("Study the pedigree chart of a certain family given below and select the correct conclusion which can be drawn for the character",
    img(5, 3, (250, 525, 520, 660), "pedigree chart: affected father and unaffected mother with two affected daughters, one unaffected son and one affected son")),
  opts("The female parent is heterozygous", "The parents could not have had a normal daughter for this character",
       "The trait under study could not be colour-blindness", "The male parent is homozygous dominant"),
  ["A"], p("Male parent: aa; female parent: Aa."))

q(6, "Plant Growth and Development",
  p("Leguminous plants are able to fix atmospheric nitrogen through the process of symbiotic nitrogen fixation. Which one of the following statements is <b>not</b> correct during this process of nitrogen fixation?"),
  opts("Leghaemoglobin scavenges oxygen and is pinkish in colour", "Nodules act as sites for nitrogen fixation",
       r"The enzyme nitrogenase catalyses the conversion of atmospheric \(\mathrm{N_2}\) to \(\mathrm{NH_3}\)",
       "Nitrogenase is insensitive to oxygen"),
  ["D"], p(r"Nitrogenase is sensitive against \(\mathrm{O_2}\)."))

q(7, "Morphology of Flowering Plants",
  p("Which one of the following is a xerophytic plant in which the stem is modified into the flat green and succulent structure?"),
  opts("<i>Opuntia</i>", "<i>Casuarina</i>", "<i>Hydrilla</i>", "<i>Acacia</i>"), ["A"], p("<i>Opuntia</i> - Phylloclade"))

q(8, "Biomolecules",
  p("The figure given below shows the conversion of a substrate into product by an enzyme. In which one of the four options (1-4) the components of reaction labelled as A, B, C and D are identified correctly?",
    img(8, 3, (695, 175, 1030, 395), "energy profile of a reaction with and without enzyme: curve peak labelled A, vertical axis B at the substrate level, C and D marking the two activation energy arrows")),
  opts("A - Potential energy, B - Transition state, C - Activation energy with enzyme, D - Activation energy without enzyme",
       "A - Transition state, B - Potential energy, C - Activation energy without enzyme, D - Activation energy with enzyme",
       "A - Potential energy, B - Transition state, C - Activation energy with enzyme, D - Activation energy without enzyme",
       "A - Activation energy with enzyme, B - Transition state, C - Activation energy without enzyme, D - Potential energy"),
  ["B"], p("Activation energy is required for overcoming the energy barrier which gets reduced in the presence of enzyme."))

q(9, "Biotechnology: Principles and Processes", p("Which of the following are used in gene cloning?"),
  opts("Nucleoids", "Lomasomes", "Mesosomes", "Plasmids"), ["D"], p("Plasmids are used as the vector in gene cloning."))

q(10, "Microbes in Human Welfare", p("When domestic sewage mixes with river water"),
  opts("Small animals like rats will die after drinking river water",
       "The increased microbial activity releases micro-nutrients such as iron",
       "The increased microbial activity uses up dissolved oxygen",
       "The river water is still suitable for drinking as impurities are only about 0.1%"),
  ["C"], p("Any mixing of sewage will increase BOD and decrease of DO due to decomposing activity of microbes."))

at(4)

q(11, "Evolution",
  p("Given below are four statements (A-D) each with one or two blanks. Select the option which correctly fills up the blanks in two statements",
    "Statements:",
    "(A) Wings of butterfly and birds look alike and are the results of ___(i)___ evolution.",
    r"(B) Miller showed that \(\mathrm{CH_4}\), \(\mathrm{H_2}\), \(\mathrm{NH_3}\) and ___(i)___, when exposed to electric discharge in a flask resulted in formation of ___(ii)___.",
    "(C) Vermiform appendix is a ___(i)___ organ and an ___(ii)___ evidence of evolution.",
    "(D) According to Darwin evolution took place due to ___(i)___ and ___(ii)___ of the fittest.",
    "Options:"),
  opts("(D) - (i) Small variations, (ii) Survival<br>(A) - (i) Convergent",
       "(A) - (i) Convergent<br>(B) - (i) Oxygen, (ii) nucleosides",
       "(B) - (i) Water vapour, (ii) Amino acids<br>(C) - (i) Rudimentary, (ii) Anatomical",
       "(C) - (i) Vestigial, (ii) Anatomical<br>(D) - (i) Mutations, (ii) Multiplication"),
  ["A"], p("According to Darwin, evolution took place due to small variations &amp; survival of the fittest. Wings of butterfly &amp; birds are analogous or convergent. Vermiform appendix is vestigial organ."))

q(12, "Morphology of Flowering Plants", p("Aestivation of petals in the flower of cotton is correctly shown in"),
  opts(img(12, 4, (155, 855, 255, 955), "aestivation diagram option 1"),
       img(12, 4, (380, 865, 485, 960), "aestivation diagram option 2"),
       img(12, 4, (155, 955, 265, 1050), "aestivation diagram option 3"),
       img(12, 4, (380, 955, 485, 1050), "aestivation diagram option 4")),
  ["D"], p("Lady's finger, cotton and china rose, all shows twisted aestivation."))

q(13, "Excretory Products and their Elimination", p("In which one of the following organisms its <i>excretory organs</i> are <b>correctly</b> stated?"),
  opts("Humans - Kidneys, sebaceous glands and tear glands", "Earthworm - Pharyngeal, integumentary and septal nephridia",
       "Cockroach - Malpighian tubules and enteric caeca", "Frog - Kidneys, skin and buccal epithelium"),
  ["B"], p("Earthworm has 3 types of nephridia."))

q(14, "Plant Kingdom",
  p("Examine the figures A, B, C and D. In which one of the four options all the items A, B, C and D are correct?",
    img(14, 4, (680, 140, 1060, 710), "four plant figures: A a branched creeping plant with small leaves, B a horsetail-like plant with whorled branches and a terminal cone, C a floating fern-like plant with paired leaves, D a plant with fan-shaped leaves"),
    "Options:"),
  opts("A - <i>Chara</i>, B - <i>Marchantia</i>, C - <i>Fucus</i>, D - <i>Pinus</i>",
       "A - <i>Equisetum</i>, B - <i>Ginkgo</i>, C - <i>Selaginella</i>, D - <i>Lycopodium</i>",
       "A - <i>Selaginella</i>, B - <i>Equisetum</i>, C - <i>Salvinia</i>, D - <i>Ginkgo</i>",
       "A - <i>Funaria</i>, B - <i>Adiantum</i>, C - <i>Salvinia</i>, D - <i>Riccia</i>"),
  ["C"], p("A - <i>Selaginella</i>, B - <i>Equisetum</i>, C - <i>Salvinia</i>, D - <i>Ginkgo</i>"))

q(15, "Evolution", p("The most apparent change during the evolutionary history of <i>Homo sapiens</i> is traced in"),
  opts("Loss of body hair", "Walking upright", "Shortening of the jaws", "Remarkable increase in the brain size"), ["D"],
  p("Brain size or cranial capacity shows gradual increases in history of <i>Homo sapiens</i>."))

q(16, "Biotechnology and its Applications", p("Which one of the following is now being commercially produced by biotechnological procedures?"),
  opts("Nicotine", "Morphine", "Quinine", "Insulin"), ["D"],
  p("Insulin is produced by synthesizing the polypeptide A and polypeptide B separately and then linking them."))

at(5)

q(17, "Morphology of Flowering Plants", p("The correct floral formula of soybean is"),
  opts(r"%⚥ \(\mathrm{K_{(5)}\,C_{1+(2)+2}\,A_{(9)+1}\,G_{\underline{1}}}\)",
       r"%⚥ \(\mathrm{K_{5}\,C_{1+(2)+2}\,A_{(9)+1}\,G_{\underline{1}}}\)",
       r"%⚥ \(\mathrm{K_{(5)}\,C_{1+2+(2)}\,A_{(9)+1}\,G_{\underline{1}}}\)",
       r"%⚥ \(\mathrm{K_{(5)}\,C_{1+2+(2)}\,A_{1+(9)}\,G_{\underline{1}}}\)"),
  ["C"], p(r"%⚥ \(\mathrm{K_{(5)}\,C_{1+2+(2)}\,A_{(9)+1}\,G_{\underline{1}}}\) (w.r.t. NCERT)"))

q(18, "Structural Organisation in Animals", p("If for some reason the parietal cells of the gut epithelium become partially non-functional, what is likely to happen?"),
  opts("The pancreatic enzymes and specially the trypsin and lipase will not work efficiently", "The pH of stomach will fall abruptly",
       "Steapsin will be more effective", "Proteins will not be adequately hydrolysed by pepsin into proteoses and peptones"),
  ["D"], p("Parietal or oxyntic cells release HCl required for the activation of pepsin."))

q(19, "Organisms and Populations", p("Which one of the following is <i>most appropriately</i> defined?"),
  opts("Host is an organism which provides food to another organism",
       "<i>Amensalism</i> is a relationship in which one species is benefited whereas the other is unaffected",
       "<i>Predator</i> is an organism that catches and kills other organism for food",
       "<i>Parasite</i> is an organism which always lives inside the body of other organism and may kill it"),
  ["C"], p("Term 'Host' is specific to parasitic relation only."))

q(20, "Photosynthesis in Higher Plants",
  p("Read the following four statements, A, B, C and D and select the right option having both correct statements.",
    "STATEMENTS :",
    "(A) Z scheme of light reaction takes place in presence of PSI only.",
    "(B) Only PS I is functional in cyclic photophosphorylation.",
    r"(C) Cyclic photophosphorylation results into synthesis of ATP and \(\mathrm{NADPH_2}\)",
    "(D) Stroma lamellae lack PS II as well as NADP.",
    "Options :"),
  opts("B and D", "A and B", "B and C", "C and D"), ["A"],
  p("It requires both PS-II and PS-I, where PS-II is more important. Stroma lamella contains PS-I only."))

q(21, "Human Health and Disease", p("Which one of the following techniques is safest for the detection of cancers?"),
  opts("Magnetic resonance imaging (MRI)", "Radiography (X-ray)", "Computed tomography (CT)", "Histopathological studies"), ["A"],
  p("Histopathological study is the invasive technique. Radiography and CT involves X-rays which are harmful."))

q(22, "Human Reproduction", p("Signals from fully developed foetus and placenta ultimately lead to parturition which requires the release of"),
  opts("Estrogen from placenta", "Oxytocin from maternal pituitary", "Oxytocin from foetal pituitary", "Relaxin from placenta"), ["B"],
  p("Oxytocin or Pitocin released from maternal pituitary causes contractions in the uterine muscles to help in parturition."))

q(23, "Chemical Coordination and Integration", p("Select the <i>correct</i> matching of a hormone, its source and function."),
  opts("Vasopressin - Posterior pituitary - Increases loss of water through urine",
       "Norepinephrine - Adrenal medulla - Increases heart beat, rate of respiration and alertness",
       "Glucagon - Beta-cells of Islets of langerhans - Stimulates glycogenolysis",
       "Prolactin - Posterior Pituitary - Regulates growth of mammary glands and milk formation in females"),
  ["B"], p("Vasopressin decreases loss of water through urine. Glucagon is released from &alpha;-cells. Prolactin is released from anterior pituitary."))

q(24, "Molecular Basis of Inheritance", p("In eukaryotic cell transcription, RNA splicing and RNA capping take place inside the"),
  opts("Ribosomes", "Nucleus", "Dictyosomes", "ER"), ["B"],
  p("Mature mRNA comes out in cytoplasm only after completion of splicing, capping and tailing."))

at(6)

q(25, "Body Fluids and Circulation",
  p("Given below are four statements (a-d) regarding human blood circulatory system",
    "(a) Arteries are thick-walled and have narrow lumen as compared to veins",
    "(b) Angina is acute chest pain when the blood circulation to the brain is reduced",
    "(c) Persons with blood group AB can donate blood to any person with any blood group under ABO system",
    "(d) Calcium ions play a very important role in blood clotting",
    "Which two of the above statements are correct?"),
  opts("(a) &amp; (d)", "(a) &amp; (b)", "(b) &amp; (c)", "(c) &amp; (d)"), ["A"],
  p("Angina is due to reduced blood supply to heart wall. Person with blood group AB is universal recepient."))

q(26, "Human Reproduction", p("In human female the <i>blastocyst</i>"),
  opts("Forms placenta even before implantation", "Gets implanted into uterus 3 days after ovulation",
       "Gets nutrition from uterine endometrial secretion only after implantation", "Gets implanted in endometrium by the trophoblast cells"),
  ["D"], p("Blastocyst starts getting nutrition before implantation."))

q(27, "Body Fluids and Circulation", p("The haemoglobin content per 100 ml of blood of a normal healthy human adult is"),
  opts("5 - 11 g", "25 - 30 g", "17 - 20 g", "12 - 16 g"), ["D"], None)

q(28, "Biological Classification", p("An example of endomycorrhiza is"),
  opts("<i>Nostoc</i>", "<i>Glomus</i>", "<i>Agaricus</i>", "<i>Rhizobium</i>"), ["B"],
  p("<i>Nostoc</i> - BGA, <i>Agaricus</i> - Basidiomycetes, <i>Rhizobium</i> - Eubacteria"))

q(29, "Plant Growth and Development", p("One of the commonly used plant growth hormone in tea plantations is"),
  opts("Ethylene", "Abscisic acid", "Zeatin", "Indole - 3 - acetic acid"), ["D"], p("Auxins are commonly used in stem cutting."))

q(30, "Ecosystem",
  p("Study the cycle shown below and select the option which gives correct words for all the four blanks A, B, C and D.",
    img(30, 6, (655, 165, 1040, 610), "nitrogen cycle: atmospheric N2, biological, industrial and electrical N2 fixation into soil N pool (NH3, NO2, NO3), with blanks A, B, C and D, uptake, decaying biomass"),
    "Options:"),
  opts("A - Nitrification, B - Ammonification, C - Animals, D - Plants",
       "A - Denitrification, B - Ammonification, C - Plants, D - Animals",
       "A - Nitrification, B - Denitrification, C - Animals, D - Plants",
       "A - Denitrification, B - Nitrification, C - Plants, D - Animals"),
  ["B"], p("A - Denitrification, B - Ammonification, C - Plants, D - Animals"))

paper.save()
