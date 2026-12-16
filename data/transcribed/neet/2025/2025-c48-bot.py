"""NEET (UG) 2025, code 48, Biology: Botany (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-c48-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


AR = ["A is true but R is false", "A is false but R is true",
      "Both A and R are true and R is the correct explanation of A",
      "Both A and R are true but R is NOT the correct explanation of A"]
ST = ["Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct",
      "Both statement I and statement II are correct", "Both statement I and statement II are incorrect"]

at(39)

q(91, "Biotechnology: Principles and Processes",
  p(img(91, 39, (205, 230, 680, 458), "a plasmid with BamH1, Tet R, EcoRI with the beta-galactosidase gene, amp and Ori marked"),
    "In the above represented plasmid an alien piece of DNA is inserted at EcoRI site. Which of the following strategies will be chosen to select the recombinant colonies?"),
  opts("White color colonies will be selected.", "Blue color colonies grown on ampicillin plates can be selected.",
       "Using ampicillin &amp; tetracyclin containing medium plate.", "Blue color colonies will be selected."),
  ["A"], None)

q(92, "Biomolecules", p("The protein portion of an enzyme is called:"),
  opts("Apoenzyme", "Prosthetic group", "Cofactor", "Coenzyme"), ["A"], None)

q(93, "Ecosystem",
  p("Given below are two statements:",
    "<b>Statement I:</b> The primary source of energy in an ecosystem is solar energy.",
    "<b>Statement II:</b> The rate of production of organic matter during photosynthesis in an ecosystem is called net primary productivity (NPP).",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(*ST), ["A"], None)

at(40)

q(94, "Sexual Reproduction in Flowering Plants",
  p("Given below are two statements: One is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A):</b> A typical unfertilised, angiosperm embryo sac at maturity is 8 nucleate and 7-celled.",
    "Reason (R): The egg apparatus has 2 polar nuclei.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A"),
  ["A"], None)

q(95, "Human Health and Disease",
  p("Neoplastic characteristics of cells refer to :",
    "A. A mass of proliferating cell", "B. Rapid growth of cells", "C. Invasion and damage to the surrounding tissue.",
    "D. Those confined to original location", "Choose the correct answer from the options given below:"),
  opts("A, B, D only", "B, C, D only", "A, B only", "A, B, C only"), ["D"], None)

q(96, "Plant Kingdom", p("Which one of the following is the characteristic feature of gymnosperms?"),
  opts("Seeds are absent.", "Gymnosperms have flowers for reproduction.", "Seeds are enclosed in fruits.", "Seeds are naked."),
  ["D"], None)

at(41)

q(97, "Chemical Coordination and Integration",
  p("Match List - I with List - II",
    table([("A. Progesterone", "I. Pars intermedia"), ("B. Relaxin", "II. Ovary"),
           ("C. Melanocyte stimulating hormone", "III. Adrenal Medulla"), ("D. Catecholamines", "IV. Corpus luteum")],
          "List - I", "List - II"),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-I, D-III", "A-III, B-II, C-IV, D-I", "A-IV, B-II, C-I, D-III", "A-IV, B-II, C-III, D-I"),
  ["C"], None)

q(98, "Molecular Basis of Inheritance", p("Which chromosome in the human genome has the highest number of genes?"),
  opts("Chromosome 1", "Chromosome 10", "Chromosome X", "Chromosome Y"), ["A"], None)

q(99, "Photosynthesis in Higher Plants", p("Which of the following statements about RuBisCO is true?"),
  opts("It is an enzyme involved in the photolysis of water.", "It catalyzes the carboxylation of RuBP.",
       "It is active only in the dark.", "It has higher affinity for oxygen than carbon dioxide."), ["B"], None)

q(100, "Human Reproduction", p("The first menstruation is called:"),
  opts("Diapause", "Ovulation", "Menopause", "Menarche"), ["D"], None)

at(42)

q(101, "Biotechnology and its Applications",
  p("Which of the following genetically engineered organisms was used by Eli Lilly to prepare human insulin?"),
  opts("Virus", "Phage", "Bacterium", "Yeast"), ["C"], None)

q(102, "Animal Kingdom",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<b>Assertion (A):</b> All vertebrates are chordates but all chordates are not vertebrate",
    "<b>Reason (R):</b> The members of subphylum vertebrata possess notochord during the embryonic period, the notochord is replaced by a cartilaginous or bony vertebral column in adults.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is not the correct explanation of A"), ["C"], None)

q(103, "Cell Cycle and Cell Division", p("What is the main function of the spindle fibers during mitosis?"),
  opts("To repair damaged DNA", "To regulate cell growth", "To separate the chromosomes", "To synthesize new DNA"), ["C"], None)

q(104, "Molecular Basis of Inheritance",
  p("Match List I with List II:",
    table([("A. Alfred Hershey and Martha Chase", "I. Streptococcus pneumoniae"), ("B. Euchromatin", "II. Densely packed and dark-stained"),
           ("C. Frederick Griffith", "III. Loosely packed and light-stained"), ("D. Heterochromatin", "IV. DNA as genetic material confirmation")]),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-II, B-IV, C-I, D-III", "A-IV, B-II, C-I, D-III"), ["A"], None)

at(43)

q(105, "Biomolecules",
  p("Match List I with List II.",
    table([("A. Adenosine.", "I. Nitrogen base"), ("B. Adenylic acid", "II. Nucleotide"),
           ("C. Adenine", "III. Nucleoside"), ("D. Alanine", "IV. Amino acid")], "List I", "List II"),
    "Choose the option with all correct matches."),
  opts("A-III, B-II, C-I, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-III, B-II, C-IV, D-I"), ["A"], None)

q(106, "Animal Kingdom", p("In frog, the Renal portal system is a special venous connection that acts to link:"),
  opts("Kidney and intestine", "Kidney and lower part of body", "Liver and intestine", "Liver and kidney"), ["B"], None)

q(107, "Molecular Basis of Inheritance",
  p("Which of the following are the post-transcriptional events in an eukaryotic cell?",
    "A. Transport of pre-mRNA to cytoplasm prior to splicing.", "B. Removal of introns and joining of exons.",
    "C. Addition of methyl group at 5' end of hnRNA.", "D. Addition of adenine residues at 3' end of hnRNA.",
    "E. Base pairing of two complementary RNAs.", "Choose the correct answer from the options given below :"),
  opts("B, C, E only", "C, D, E only", "A, B, C only", "B, C, D only"), ["D"], None)

q(108, "Biotechnology: Principles and Processes",
  p("Polymerase chain reaction (PCR) amplifies DNA following the equation"),
  opts("2n + 1", "2N<sup>2</sup>", "N<sup>2</sup>", "2<sup>n</sup>"), ["D"], None)

at(44)

q(109, "Sexual Reproduction in Flowering Plants",
  p("Given below are two statements: One is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A): Both wind and water pollinated flowers are not very colourful and do not produce nectar.",
    "Reason (R): The flowers produce enormous amount of pollen grains in wind and water pollinated flowers.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A"), ["D"], None)

q(110, "Organisms and Populations", p("Epiphytes that are growing on a mango branch is an example of which of the following?"),
  opts("Predation", "Amensalism", "Commensalism", "Mutualism"), ["C"], None)

q(111, "Human Reproduction",
  p("Find the correct statements:",
    "A. In human pregnancy, the major organ systems are formed at the end of 12 weeks.",
    "B. In human pregnancy the major organ systems are formed at the end of 8 weeks.",
    "C. In human pregnancy heart is formed after one month of gestation.",
    "D. In human pregnancy, limbs and digits develop by the end of second month.",
    "E. In human pregnancy the appearance of hair is usually observed in the fifth month.",
    "Choose the correct answer from the options given below:"),
  opts("B, C, D and E Only", "A, C, D and E Only", "A and E Only", "B and C Only"), ["B"], None)

at(45)

q(112, "Biotechnology: Principles and Processes",
  p("Identify the part of a bio-reactor which is used as a foam braker from the given figure.",
    img(112, 45, (200, 148, 400, 362), "a stirred-tank bioreactor with parts labelled A, B, C and D")),
  opts("D", "C", "A", "B"), ["B"], None)

q(113, "Animal Kingdom",
  p("Frogs respire in water by skin and buccal cavity and on land by skin, buccal cavity and lungs.",
    "Choose the correct answer from the following:"),
  opts("The statement is false for water but true for land", "The statement is false for both the environment",
       "The statement is true for water but false for land", "The statement is true for both the environment"), ["D"], None)

q(114, "Chemical Coordination and Integration",
  p("Consider the following statements regarding function of adrenal medullary hormones:",
    "A. It causes pupilary constriction", "B. It is a hyperglycemic hormone", "C. It causes piloerection",
    "D. It increases strength of heart contraction", "Choose the correct answer from the options given below:"),
  opts("A, C and D Only", "D Only", "C and D Only", "B, C, D Only"), ["D"], None)

at(46)

q(115, "Plant Growth and Development",
  p("Read the following statements on plant growth and development.",
    "A. Parthenocarpy can be induced by auxins.", "B. Plant growth regulators can be involved in promotion as well as inhibition of growth.",
    "C. Dedifferentiation is a pre-requisite for re-differentiation", "D. Abscisic acid is a plant growth promoter.",
    "E. Apical dominance promotes the growth of lateral buds.", "Choose the option with all correct statements."),
  opts("A, D, E only", "B, D, E only", "A, B, C only", "A, C, E only"), ["C"], None)

q(116, "Chemical Coordination and Integration",
  p("Which of the following hormones released from the pituitary is actually synthesized in the hypothalamus ?"),
  opts("Follicle-stimulating hormone (FSH)", "Adenocorticotrophic hormone (ACTH)", "Luteinizing hormone (LH)", "Anti-diuretic hormone (ADH)"),
  ["D"], None)

q(117, "Microbes in Human Welfare", p("Which of the following is an example of non-distilled alcoholic beverage produced by yeast?"),
  opts("Beer", "Rum", "Whisky", "Brandy"), ["A"], None)

q(118, "Principles of Inheritance and Variation", p("What is the pattern of inheritance for polygenic trait?"),
  opts("Autosomal dominant pattern", "X-linked recessive inheritance pattern", "Mendelian inheritance pattern", "Non-mendelian inheritance pattern"),
  ["D"], None)

at(47)

q(119, "Human Reproduction",
  p("Match List - I with List - II.",
    table([("A. Head", "I. Enzymes"), ("B. Middle piece", "II. Sperm motility"), ("C. Acrosome", "III. Energy"), ("D. Tail", "IV. Genetic material")],
          "List - I", "List - II"),
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-I, D-II", "A-IV, B-III, C-II, D-I"), ["C"], None)

q(120, "Morphology of Flowering Plants", p("Which of the following is an example of a zygomorphic flower?"),
  opts("Pea", "Chilli", "Petunia", "Datura"), ["A"], None)

q(121, "Biological Classification",
  p("Which of following organisms cannot fix nitrogen?",
    "A. <i>Azotobacter</i>", "B. <i>Oscillatoria</i>", "C. <i>Anabaena</i>", "D. <i>Volvox</i>", "E. <i>Nostoc</i>",
    "Choose the correct answer from the options given below:"),
  opts("B only", "E only", "A only", "D only"), ["D"], None)

q(122, "Biodiversity and Conservation", p("Which one of the following is an example of ex-situ conservation?"),
  opts("Zoos and botanical gardens", "Protected areas", "National Park", "Wildlife Sanctuary"), ["A"], None)

at(48)

q(123, "Ecosystem", p("Who is known as the father of Ecology in India?"),
  opts("Ram Udar", "Birbal Sahni", "S. R. Kashyap", "Ramdeo Misra"), ["D"], None)

q(124, "Evolution",
  p("Given below are two statements:",
    "<b>Statement I:</b> In the RNA world. RNA is considered the first genetic material evolved to carry out essential life processes. RNA acts as a genetic material and also as a catalyst for some important biochemical reactions in living systems. Being reactive, RNA is unstable.",
    "<b>Statement II:</b> DNA evolved from RNA and is a more stable genetic material. Its double helical strands being complementary, resist changes by evolving repairing mechanism.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct but statement II is incorrect", "Statement 1 is incorrect but statement II is correct",
       "Both statement I and statement II are correct", "Both statement 1 and statement II are incorrect"), ["C"], None)

q(125, "Molecular Basis of Inheritance",
  p("Given below are two statements:",
    "Statement I: Transfer RNAs and ribosomal RNA do not interact with mRNA.",
    "Statement II: RNA interference (RNAi) takes place in all eukaryotic organisms as a method of cellular defence.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement 1 is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"), ["B"], None)

q(126, "Chemical Coordination and Integration",
  p("Match List - 1 with List - II.",
    table([("A. Heart", "I. Erythropoietin"), ("B. Kidney", "II. Aldosterone"),
           ("C. Gastro-intestinal tract", "III. Atrial natriuretic factor"), ("D. Adrenal Cortex", "IV Secretin")],
          "List-I", "List - II"),
    "Choose the correct answer, from the options given below:"),
  opts("A-I, B-III, C-IV, D-II", "A-III, B-I, C-IV, D-II", "A-II, B-I, C-III, D-IV", "A-IV, B-III, C-II, D-I"), ["B"], None)

at(49)

q(127, "Animal Kingdom", p("All living members of the class Cyclostomata are:"),
  opts("Symbiotic", "Ectoparasite", "Free living", "Endoparasite"), ["B"], None)

q(128, "Microbes in Human Welfare", p("Streptokinase produced by bacterium Streptococcus is used for"),
  opts("Liver disease treatment", "Removing clots from blood vessels", "Curd production", "Ethanol production"), ["B"], None)

q(129, "Animal Kingdom",
  p("Role of the water vascular system in Echinoderms is:",
    "A. Respiration and Locomotion", "B. Excretion and Locomotion", "C. Capture and transport of food",
    "D. Digestion and Respiration", "E. Digestion and Excretion", "Choose the correct answer from the options given below:"),
  opts("B and C Only", "B, D and E Only", "A and B Only", "A and C Only"), ["D"], None)

q(130, "Plant Kingdom",
  p("Match List I with List II",
    table([("A. Pteridophyte", "I. Salvia"), ("B. Bryophyte", "II. Ginkgo"), ("C. Angiosperm", "III. Polytrichum"), ("D. Gymnosperm", "IV. Salvinia")],
          "List I", "List II"),
    "Choose the option with all correct matches."),
  opts("A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-III, B-IV, C-II, D-I", "A-IV, B-III, C-I, D-II"), ["D"], None)

at(50)

q(131, "Human Health and Disease",
  p("Which are correct:",
    "A. Computed tomography and magnetic resonance imaging detect cancers of internal organs.",
    "B. Chemotherapeutics drugs are used to kill non-cancerous cells.",
    r"C. \(\alpha\)-interferon activate the cancer patients' immune system and helps in destroying the tumour.",
    "D. Chemotherapeutic drugs are biological response modifiers.",
    "E. In the case of leukaemia blood cell counts are decreased.",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "A and C only", "B and D only", "D and E only"), ["B"], None)

q(132, "Reproductive Health",
  p("What are the potential drawbacks in adoption of the IVF method?",
    "A. High fatality risk to mother", "B. Expensive instruments and reagents", "C. Husband/wife necessary for being donors",
    "D. Less adoption of orphans", "E. Not available in India", "F. Possibility that the early embryo does not survive",
    "Choose the correct answer from the options given below:"),
  opts("A, B, C, D only", "A, B, C, E, F only", "B, D, F only", "A, C, D, F only"), ["C"], None)

q(133, "Human Reproduction",
  p("Consider the following:",
    "A. The reductive division for the human female gametogenesis starts earlier than that of the male gametogenesis.",
    "B. The gap between the first meiotic division and the second meiotic division is much shorter for males compared to females.",
    "C. The first polar body is associated with the formation of the primary oocyte.",
    "D. Luteinizing Hormone (LH) surge leads to disintegration of the endometrium and onset of menstrual bleeding.",
    "Choose the correct answer from the options given below :"),
  opts("B and D are true", "B and C are true", "A and B are true", "A and C are true"), ["C"], None)

at(51)

q(134, "Plant Kingdom", p("In bryophytes, the gemmae help in which one of the following?"),
  opts("Nutrient absorption", "Gaseous exchange", "Sexual reproduction", "Asexual reproduction"), ["D"], None)

q(135, "Cell: The Unit of Life",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<b>Assertion (A):</b> The primary function of the Golgi apparatus is to package the materials made by the endoplasmic reticulum and deliver it to intracellular targets and outside the cell.",
    "<b>Reason (R):</b> Vesicles containing materials made by the endoplasmic reticulum fuse with the cis face of the Golgi apparatus, and they are modified and released from the trans face of the Golgi apparatus.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R true but R is not the correct explanation of A"), ["C"], None)

paper.save()
