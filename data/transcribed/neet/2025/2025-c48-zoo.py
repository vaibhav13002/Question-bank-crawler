"""NEET (UG) 2025, code 48, Biology: Zoology (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-c48-zoo")
q, img, at = paper.q, paper.img, paper.at


def lists(rows, h1="List I", h2="List II"):
    body = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f"<table><tr><th>{h1}</th><th>{h2}</th></tr>{body}</table>"


at(51)

q(136, "The Living World",
  p("Which one of the following statements refers to Reductionist Biology?"),
  opts("Chemical approach to study and understand living organisms.",
       "Behavioural approach to study and understand living organisms.",
       "Physico-chemical approach to study and understand living organisms.",
       "Physiological approach to study and understand living organisms."),
  ["C"], None)

q(137, "Human Health and Disease",
  p("After maturation, in primary lymphoid organs, the lymphocytes migrate for interaction with antigens to secondary lymphoid organ(s) /tissue(s) like:",
    "A. thymus", "B. bone marrow", "C. spleen", "D. lymph nodes", "E. Peyer's patches",
    "Choose the correct answer from the options given below:"),
  opts("E, A, B only", "C, D, E only", "B, C, D only", "A, B, C only"),
  ["B"], None)

at(52)

q(138, "Biodiversity and Conservation",
  p("Match List I with List II:") + lists([("A. The Evil Quartet", "I. Cryopreservation"),
                                           ("B. Ex situ conservation", "II. Alien species invasion"),
                                           ("C. <i>Lantana camara</i>", "III. Causes of biodiversity losses"),
                                           ("D. Dodo", "IV. Extinction")])
  + p("Choose the option with all correct matches."),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-III, B-II, C-I, D-IV", "A-III, B-I, C-II, D-IV"),
  ["D"], None)

q(139, "Sexual Reproduction in Flowering Plants",
  p("How many meiotic and mitotic divisions need to occur for the development of a mature female gametophyte from the megaspore mother cell in an angiosperm plant?"),
  opts("1 Meiosis and 3 Mitosis", "No Meiosis and 2 Mitosis", "2 Meiosis and 3 Mitosis", "1 Meiosis and 2 Mitosis"),
  ["A"], None)

q(140, "Human Health and Disease",
  p("Which of the following type of immunity is present at the time of birth and is a non-specific type of defence in the human body?"),
  opts("Cell-mediated Immunity", "Humoral Immunity", "Acquired Immunity", "Innate Immunity"),
  ["D"], None)

q(141, "Organisms and Populations",
  p("Given below are two statements:",
    "<b>Statement I:</b> Fig fruit is a non-vegetarian fruit as it has enclosed fig wasps in it",
    "<b>Statement II:</b> Fig wasp and fig tree exhibit mutual relationship as fig wasp completes its life cycle in fig fruit and fig fruit gets pollinated by fig wasp.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct",
       "Both statement I and statement II are correct", "Both statement I and statement II are incorrect"),
  ["B"], None)

at(53)

q(142, "Sexual Reproduction in Flowering Plants",
  p("Given below are two statements: One is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<b>Assertion (A):</b> Cells of the tapetum possess dense cytoplasm and generally have more than one nucleus.",
    "<b>Reason (R):</b> Presence of more than one nucleus in the tapetum increases the efficiency of nourishing the developing microspore mother cells.",
    "In light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A"),
  ["C"], None)

q(143, "Cell: The Unit of Life",
  p("From the statements given below choose the correct option:",
    "A. The eukaryotic ribosomes are 80S and prokaryotic ribosomes are 70S.",
    "B. Each ribosome has two sub-units.",
    "C. The two sub-units of 80S ribosome are 60S and 40S while that of 70S are 50S and 30S",
    "D. The two sub-units of 80S ribosome are 60S and 20S and that of 70S are 50S and 20S.",
    "E. The two sub-units of 80S are 60S and 30S and that of 70S are 50S and 30S."),
  opts("A, B, E are true", "B, D, E are true", "A, B, C are true", "A, B, D are true"),
  ["C"], None)

q(144, "Biomolecules",
  p("Which one of the following enzymes contains 'Haem' as the prosthetic group?"),
  opts("Succinate dehydrogenase", "Catalase", "RuBisCo", "Carbonic anhydrase"),
  ["B"], None)

q(145, "Structural Organisation in Animals",
  p("What is the name of the blood vessel that carries deoxygenated blood from the body to the heart in a frog?"),
  opts("Pulmonary vein", "Vena cava", "Aorta", "Pulmonary artery."),
  ["B"], None)

at(54)

q(146, "Plant Kingdom",
  p("Given below are the stages in the life cycle of pteridophytes. Arrange the following stages in the correct sequence.",
    "A. Prothallus stage", "B. Meiosis in spore mother cells", "C. Fertilisation",
    "D. Formation of archegonia and antheridia in gametophyte.",
    "E. Transfer of antherozoids to the archegonia in presence of water.",
    "Choose the correct answer from the options given below:"),
  opts("D, E, C, A, B", "E, D, C, B, A", "B, A, D, E, C", "B, A, E, C, D"),
  ["C"], None)

q(147, "Biotechnology: Principles and Processes",
  p("The blue and white selectable markers have been developed which differentiate recombinant colonies from non-recombinant colonies on the basis of their ability to produce colour in the presence of a chromogenic substrate.",
    "Given below are two statements about this method:",
    "<b>Statement I:</b> The blue coloured colonies have DNA insert in the plasmid and they are identified as recombinant colonies.",
    "<b>Statement II:</b> The colonies without blue colour have DNA insert in the plasmid and are identified as recombinant colonies.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["B"], None)

q(148, "Microbes in Human Welfare",
  p("Which of the following microbes is NOT involved in the preparation of household products?",
    "A. <i>Aspergillus niger</i>", "B. <i>Lactobacillus</i>", "C. <i>Trichoderma polysporum</i>",
    "D. <i>Saccharomyces cerevisiae</i>", "E. <i>Propionibacterium sharmanii</i>",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "C and E only", "A and B only", "A and C only"),
  ["D"], None)

at(55)

q(149, "Biotechnology and its Applications",
  p("Silencing of specific mRNA is possible via RNAi because of -"),
  opts("Complementary tRNA", "Non-complementary ssRNA", "Complementary dsRNA", "Inhibitory ssRNA"),
  ["C"], None)

q(150, "Respiration in Plants",
  p("The complex II of mitochondrial electron transport chain is also known as"),
  opts("Cytochrome c oxidase", "NADH dehydrogenase", "Cytochrome bc<sub>1</sub>", "Succinate dehydrogenase"),
  ["D"], None)

q(151, "Animal Kingdom",
  p("While trying to find out the characteristic of a newly found animal, a researcher did the histology of adult animal and observed a cavity with presence of mesodermal tissue towards the body wall but no mesodermal tissue was observed towards the alimentary canal. What could be the possible coelome of that animal?"),
  opts("Schizocoelomate", "Spongocoelomate", "Acoelomate", "Pseudocoelomate"),
  ["D"], None)

q(152, "Morphology of Flowering Plants",
  p("Given below are two statements:",
    "Statement I: In a floral formula ⊕ stands for zygomorphic nature of the flower, <u>G</u> and stands for inferior ovary.",
    "Statement II: In a floral formula ⊕ stands for actinomorphic nature of the flower and <u>G</u> stands for superior ovary",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["B"], None)

at(56)

q(153, "Ecosystem",
  p("Given below are two statements:",
    "Statement I: In ecosystem, there is unidirectional flow of energy of sun from producers to consumers.",
    "Statement II: Ecosystems are exempted from 2<sup>nd</sup> law of thermodynamics.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct",
       "Both statement I and statement II are correct", "Both statement I and statement II are incorrect"),
  ["A"], None)

q(154, "Ecosystem",
  p("Which of the following is the unit of productivity of an Ecosystem?"),
  opts(r"KCal m<sup>&minus;3</sup>", r"(KCal m<sup>&minus;2</sup>)yr<sup>&minus;1</sup>", r"gm<sup>&minus;2</sup>", r"KCal m<sup>&minus;2</sup>"),
  ["B"], None)

q(155, "Principles of Inheritance and Variation",
  p("With the help of given pedigree, find out the probability for the birth of a child having no disease and being a carrier (has the disease mutation in one allele of the gene) in F<sub>3</sub> generation. &ndash;",
    img(155, 56, (200, 805, 745, 1185), "pedigree over generations F0 to F3: an unaffected male and an affected female in F0; carrier daughters married to unaffected males in F1; two carrier daughters, an affected son and an unaffected female in F2; four unknown children in F3. Key: unaffected male, carrier female, affected female, affected male, unaffected female")),
  opts("1/8", "Zero", "1/4", "1/2"),
  ["C"], None)

at(57)

q(156, "Morphology of Flowering Plants",
  p("In the seeds of cereals, the outer covering of endosperm separates the embryo by a protein rich layer called :"),
  opts("Integument", "Aleurone layer", "Coleoptile", "Coleorhiza"),
  ["B"], None)

q(157, "Photosynthesis in Higher Plants",
  p("Match List I with List II:") + lists([("A. Chlorophyll a", "I. Yellow-green"), ("B. Chlorophyll b", "II. Yellow"),
                                           ("C. Xanthophylls", "III. Blue-green"), ("D. Carotenoids", "IV. Yellow to Yellow-orange")])
  + p("Choose the option with all correct matches."),
  opts("A-I, B-II, C-IV, D-III", "A-I, B-IV, C-III, D-II", "A-III, B-IV, C-II, D-I", "A-III, B-I, C-II, D-IV"),
  ["D"], None)

q(158, "Molecular Basis of Inheritance",
  p("Who proposed that the genetic code for amino acids should be made up of three nucleotides?"),
  opts("Jacque Monod", "Franklin Stahl", "George Gamow", "Francis Crick"),
  ["C"], None)

q(159, "Molecular Basis of Inheritance",
  p("Histones are enriched with -"),
  opts("Phenylalanine & Leucine", "Phenylalanine & Arginine", "Lysine & Arginine", "Leucine & Lysine"),
  ["C"], None)

at(58)

q(160, "Biotechnology: Principles and Processes",
  p("Which of the following enzyme(s) are <b>NOT</b> essential for gene cloning?",
    "A. Restriction enzymes", "B. DNA ligase", "C. DNA mutase", "D. DNA recombinase", "E. DNA polymerase",
    "Choose the correct answer from the option given below:"),
  opts("D and E only", "B and C only", "C and D only", "A and B only"),
  ["C"], None)

q(161, "Cell: The Unit of Life",
  p("A specialised membranous structure prokaryotic cell which helps in cell formation, DNA replication and respiration is :"),
  opts("Cristae", "Endoplasmic Reticulum", "Mesosome", "Chromatophores"),
  ["C"], None)

q(162, "Molecular Basis of Inheritance",
  p("Which factor is important for termination of transcription?"),
  opts("ρ (rho)", "γ (gamma)", "α (alpha)", "σ (sigma)"),
  ["A"], None)

q(163, "Structural Organisation in Animals",
  p("Which of the following statement is correct about location of the male frog copulatory pad?"),
  opts("Second digit of fore limb", "First digit of the fore limb", "First and Second digit of fore limb", "First digit of hind limb"),
  ["B"], None)

at(59)

q(164, "Excretory Products and their Elimination",
  p("Which of the following diagrams is correct with regard to the proximal (P) and distal tubule of the Nephron."),
  opts(img(164, 59, (205, 216, 560, 425), "option 1: proximal tubule P with HCO3-, NaCl and H2O moving out and H+ and NH3 moving in; distal tubule D with H2O and HCO3- moving out and NaCl and H+ moving in"),
       img(164, 59, (240, 440, 585, 655), "option 2: proximal tubule P with NaCl and HCO3- moving out and H+ and H2O moving in; distal tubule D with NaCl and NH3 moving out and K+ and H2O moving in"),
       img(164, 59, (245, 670, 620, 885), "option 3: proximal tubule P with HCO3- and NaCl moving out and H+ and H2O moving in; distal tubule D with NaCl, H2O and HCO3- moving out and K+ and H+ moving in"),
       img(164, 59, (245, 905, 640, 1105), "option 4: proximal tubule P with HCO3-, NaCl and H2O moving out and H+ and NH3 moving in; distal tubule D with NaCl, H2O and HCO3- moving out and K+ and H+ moving in")),
  ["D"], None)

q(165, "Human Health and Disease",
  p("Identify the statement that is NOT correct."),
  opts("Antigen binding site is located at C-terminal region of antibody molecules.",
       "Constant region of heavy and light chains are located at C-terminus of antibody molecules",
       "Each antibody has two light and two heavy chains.",
       "The heavy and light chains are held together by disulfide bonds."),
  ["A"], None)

at(60)

q(166, "Morphology of Flowering Plants",
  p("Match List I with List II:") + lists([("A. Scutellum", "I. Persistent nucellus"), ("B. Non-albuminous seed", "II. Cotyledon of Monocot seed"),
                                           ("C. Epiblast", "III. Groundnut"), ("D. Perisperm", "IV. Rudimentary cotyledon")])
  + p("Choose the option with all correct matches."),
  opts("A-IV, B-III, C-I, D-II", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-IV, B-III, C-II, D-I"),
  ["C"], None)

q(167, "Anatomy of Flowering Plants",
  p("Find the statement that is NOT correct with regard to the structure of monocot stem."),
  opts("Vascular bundles are conjoint and closed.", "Phloem parenchyma is absent.", "Hypodermis is parenchymatous.", "Vascular bundles are scattered."),
  ["C"], None)

q(168, "Human Reproduction",
  p("Twins are born to a family that lives next door to you. The twins are a boy and a girl. Which of the following must be true?"),
  opts("They were conceived through in vitro fertilization.", "They have 75% identical genetic content.",
       "They are monozygotic twins.", "They are fraternal twins."),
  ["D"], None)

q(169, "Evolution",
  p("Sweet potato and potato represent a certain type of evolution. Select the correct combination of terms to explain the evolution."),
  opts("Homology, convergent", "Analogy, divergent", "Analogy, convergent-", "Homology, divergent"),
  ["C"], None)

at(61)

q(170, "Plant Growth and Development",
  p("Which one of the following phytohormones promotes nutrient mobilization which helps in the delay of leaf senescence in plants?"),
  opts("Gibberellin", "Cytokinin", "Ethylene", "Abscisic acid"),
  ["B"], None)

q(171, "Biotechnology and its Applications",
  p("Why can't insulin be given orally to diabetic patients?"),
  opts("Because of structural variation", "Its bioavailability will be increased", "Human body will elicit strong immune response",
       "It will be digested in Gastro-Intestinal (GI) tract"),
  ["D"], None)

q(172, "Biomolecules",
  p("Name the class of enzyme that usually catalyze the following reaction:",
    r"\(\mathrm{S - G + S^{\#} \rightarrow S + S^{\#} - G}\)",
    r"Where, \(\mathrm{G}\) \(\rightarrow\) a group other than hydrogen",
    r"\(\mathrm{S}\) \(\rightarrow\) a substrate",
    r"\(\mathrm{S^{\#}}\) another substrate"),
  opts("Transferase", "Ligase", "Hydrolase", "Lyase"),
  ["A"], None)

q(173, "Biotechnology: Principles and Processes",
  p("Given below are two statements:",
    "<b>Statement I:</b> The DNA fragments extracted from gel electrophoresis can be used in construction of recombinant DNA.",
    "<b>Statement II:</b> Smaller size DNA fragments are observed near anode while larger fragments are found near the wells in an agarose gel.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct",
       "Both statement and statement II are correct", "Both statement I and statement II are incorrect"),
  ["C"], None)

at(62)

q(174, "Plant Kingdom",
  p("The correct sequence of events in the life cycle of bryophytes, is",
    "A. Fusion of antherozoid with egg.", "B. Attachment of gametophyte to substratum.",
    "C. Reduction division to produce haploid spores.", "D. Formation of sporophyte.",
    "E. Release of antherozoids into water.",
    "Choose the correct answer from the options given below:"),
  opts("B. E, A, D, C", "D, E, A, B, C", "D, E, A, C, B", "B, E, A, C, D"),
  ["A"], None)

q(175, "Principles of Inheritance and Variation",
  p("Genes R and Y follow independent assortment. If RRYY produce round yellow seeds and rryy produce wrinkled green seeds, what will be the phenotypic ratio of the F<sub>2</sub> generation?"),
  opts("Phenotypic ratio-9:3:3:1", "Phenotypic ratio-9:7", "Phenotypic ratio 1:2:1", "Phenotypic ratio 3:1"),
  ["A"], None)

q(176, "Biological Classification",
  p("Each of the following characteristics represent a Kingdom proposed by Whittaker. Arrange the following in increasing order of complexity of body organization.",
    "A. Multicellular heterotrophs with cell wall made of chitin.",
    "B. Heterotrophs with tissue/organ/organ system level of body organization",
    "C. Prokaryotes with cell wall made of polysaccharides and amino acids.",
    "D. Eukaryotic autotrophs with tissue/organ level of body organization.",
    "E. Eukaryotes with cellular body organization.",
    "Choose the correct answer from the options given below:"),
  opts("A, C, E, D, B", "C, E, A, B, D", "A, C, E, B, D", "C, E, A, D, B"),
  ["D"], None)

at(63)

q(177, "Cell: The Unit of Life",
  p("Match List I with List - II") + lists([("A. Centromere", "I. Mitochondrion"), ("B. Cilium", "II. Cell division"),
                                            ("C. Cristae", "III. Cell movement"), ("D. Cell membrane", "IV. Phospholipid Bilayer")])
  + p("Choose the correct answer from the options given below:"),
  opts("A-IV, B-II, C-III, D-I", "A-II, B-III, C-I, D-IV", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-IV, D-III"),
  ["B"], None)

q(178, "Organisms and Populations",
  p("Which one of the following equations represents the Verhulst-Pearl Logistic Growth of population?"),
  opts(r"\(\dfrac{dN}{dt} = rN\left(\dfrac{N-K}{N}\right)\)", r"\(\dfrac{dN}{dt} = N\left(\dfrac{r-K}{N}\right)\)",
       r"\(\dfrac{dN}{dt} = r\left(\dfrac{K-N}{K}\right)\)", r"\(\dfrac{dN}{dt} = rN\left(\dfrac{K-N}{K}\right)\)"),
  ["D"], None)

q(179, "Excretory Products and their Elimination",
  p("Match List I with List II.") + lists([("A. Emphysema", "I. Rapid spasms in muscle due to low Ca<sup>++</sup> in body fluid"),
                                           ("B. Angina. Pectoris", "II. Damaged alveolar walls and decreased respiratory surface"),
                                           ("C. Glomerulo-nephritis", "III. Acute chest pain when not enough oxygen is reaching to heart muscle"),
                                           ("D. Tetany", "IV. Inflammation of glomeruli of kidney")])
  + p("Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV"),
  ["B"], None)

at(64)

q(180, "Body Fluids and Circulation",
  p("Cardiac activities of the heart are regulated by:",
    "A. Nodal tissue", "B. A special neural centre in the medulla oblongata", "C. Adrenal medullary hormones", "D. Adrenal cortical hormones",
    "Choose the correct answer from the options given below:"),
  opts("A, C and D Only", "A, B and D Only", "A, B and C Only", "A, B, C and D"),
  ["C"], None)

paper.save()
