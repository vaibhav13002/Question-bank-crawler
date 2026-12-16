"""NEET (UG) 2024, code R3, Biology: Zoology (Q151 - Q200 as printed), from Vedantu's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-c1-zoo")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List I", h2="List II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


MATCH = "Choose the correct answer from the options given below:"

at(61)

q(151, "Reproductive Health", p("Which of the following is not a natural/traditional contraceptive method?"),
  opts("Periodic abstinence", "Lactational amenorrhea", "Vaults", "Coitus interruptus"), ["C"],
  p("Natural methods work on the principle of avoiding chances of ovum and sperms meeting. Periodic abstinence is one such method in which the couples avoid or abstain from coitus from day 10 to 17 of the menstrual cycle when ovulation could be expected. As chances of fertilisation are very high during this period, it is called the fertile period. Therefore, by abstaining from coitus during this period, conception could be prevented. Withdrawal or coitus interruptus is another method in which the male partner withdraws his penis from the vagina just before ejaculation so as to avoid insemination. Lactational amenorrhea (absence of menstruation) method is based on the fact that ovulation and therefore the cycle do not occur during the period of intense lactation following parturition"))

q(152, "Human Health and Disease",
  p("Match List I with List II:",
    table([("A. Common cold", "I. <i>Plasmodium</i>"), ("B. Haemozoin", "II. Typhoid"),
           ("C. Widal test", "III. Rhinoviruses"), ("D. Allergy", "IV. Dust mites")]),
    MATCH),
  opts("A-I, B-III, C-II, D-IV", "A-III, B-I, C-II, D-IV", "A-IV, B-II, C-III, D-I", "A-II, B-IV, C-III, D-I"), ["B"],
  p("(b) A-III, B-I, C-II, D-IV", "Common cold - Rhino virus", "Haemozoin - <i>Plasmodium</i>", "Widal - Typhoid", "Allergy - Dust mites"))

at(62)

q(153, "Biotechnology: Principles and Processes", p("Which of the following statements is incorrect?"),
  opts("Most commonly used bio-reactors are of stirring type.", "Bio-reactors are used to produce small scale bacterial cultures.",
       "Bio-reactors have an agitator system, an oxygen delivery system and foam control system.",
       "A bio-reactor provides optimal growth conditions for achieving the desired product."), ["B"],
  p("After having cloned the gene of interest and having optimised the conditions to induce the expression of the target protein, one has to consider producing it on a large scale. Small volume cultures cannot yield appreciable quantities of products. To produce in large quantities, the development of bioreactors, where large volumes (100-1000 litres) of culture can be processed, was required"))

q(154, "Human Health and Disease",
  p("Which of the following are Autoimmune disorders?", "A. Myasthenia gravis", "B. Rheumatoid arthritis", "C. Gout",
    "D. Muscular dystrophy", "E. Systemic Lupus Erythematosus (SLE)",
    "Choose the most appropriate answer from the options given below"),
  opts("A, B and E only", "B, C and E only", "C, D and E only", "A, B and D only"), ["A"],
  p("Sometimes, due to genetic and other unknown reasons, the body attacks self-cells. This results in damage to the body and is called auto-immune disease. Rheumatoid arthritis, Myasthenia gravis, Systemic lupus Erythematosus which affects many people in our society are auto-immune disease"))

q(155, "Principles of Inheritance and Variation",
  p("Match List I with List II:",
    table([("A. Down’s syndrome", "I. 11<sup>th</sup> chromosome"), ("B. \\(\\alpha\\)-Thalassemia", "II. ‘X’ chromosome"),
           ("C. \\(\\beta\\)-Thalassemia", "III. 21<sup>st</sup> chromosome"),
           ("D. Klinefelter’s syndrome", "IV. 16<sup>th</sup> chromosome")]),
    MATCH),
  opts("A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III", "A-I, B-II, C-III, D-IV"), ["B"],
  p("(b) A-III, B-IV, C-I, D-II", "Down Syndrome - 21st chromosome", "Alpha Thalassemia - 16th Chromosome",
    "Beta Thalassemia - 11th Chromosome", "Klinefelter’s - X Chromosome"))

at(63)

q(156, "Reproductive Health",
  p("Match List I with List II:",
    table([("A. Non-medicated IUD", "I. Multiload 375"), ("B. Copper releasing IUD", "II. Progestogens"),
           ("C. Hormone releasing IUD", "III. Lippes loop"), ("D. Implants", "IV. LNG-20")]),
    MATCH),
  opts("A-I, B-III, C-IV, D-II", "A-IV, B-I, C-II, D-III", "A-III, B-I, C-IV, D-II", "A-III, B-I, C-II, D-IV"), ["C"],
  p("Another effective and popular method is the use of Intra Uterine Devices (IUDs). These devices are inserted by doctors or expert nurses in the uterus through vagina. These Intra Uterine Devices are presently available as the non-medicated IUDs (e.g., Lippes loop), copper releasing IUDs (CuT, Cu7, Multiload 375) and the hormone releasing IUDs (Progestasert, LNG-20)",
    "Progestogens alone or in combination with estrogen can also be used by females as injections or implants under the skin"))

q(157, "Animal Kingdom",
  p("Match List I with List II:",
    table([("A. Pleurobrachia", "I. Mollusca"), ("B. Radula", "II. Ctenophora"), ("C. Stomochord", "III. Osteichthyes"),
           ("D. Air bladder", "IV. Hemichordata")]),
    MATCH),
  opts("A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I"), ["A"],
  p("(a) A-II, B-I, C-IV, D-III", "Pleurobrachia - Ctenophora", "Radula - Mollusca", "Stomochord - Hemichordata", "Air bladder - Osteichthyes"))

q(158, "Breathing and Exchange of Gases", p("Which of the following factors are favourable for the formation of oxyhaemoglobin in alveoli?"),
  opts("High pO<sub>2</sub> and lesser H<sup>+</sup> concentration", "Low pCO<sub>2</sub> and high H<sup>+</sup> concentration",
       "Low pCO<sub>2</sub> and high temperature", "High pO<sub>2</sub> and high pCO<sub>2</sub>"), ["A"],
  p("Binding of oxygen with haemoglobin is primarily related to partial pressure of O<sub>2</sub>. Partial pressure of CO<sub>2</sub>, hydrogen ion concentration and temperature are the other factors which can interfere with this binding. A sigmoid curve is obtained when percentage saturation of haemoglobin with O<sub>2</sub> is plotted against the pO<sub>2</sub>. This curve is called the Oxygen dissociation curve (Figure 17.5) and is highly useful in studying the effect of factors like pCO<sub>2</sub>, H<sup>+</sup> concentration, etc., on binding of O<sub>2</sub> with haemoglobin. In the alveoli, where there is high pO<sub>2</sub>, low pCO<sub>2</sub>, lesser H<sup>+</sup> concentration and lower temperature, the factors are all favourable for the formation of oxyhaemoglobin, whereas in the tissues, where low pO<sub>2</sub>, high pCO<sub>2</sub>, high H<sup>+</sup> concentration and higher temperature exist, the conditions are favourable for dissociation of oxygen from the oxyhaemoglobin. This clearly indicates that O<sub>2</sub> gets bound to haemoglobin in the lung surface and gets dissociated at the tissues."))

at(64)

q(159, "Human Health and Disease",
  p("Match List I with List II:",
    table([("A. Cocaine", "I. Effective sedative in surgery"), ("B. Heroin", "II. <i>Cannabis sativa</i>"),
           ("C. Morphine", "III. <i>Erythroxylum</i>"), ("D. Marijuana", "IV. <i>Papaver somniferum</i>")]),
    MATCH),
  opts("A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II"), ["C"], None)

q(160, "Cell Cycle and Cell Division",
  p("Match List I with List II:",
    table([("A. Diakinesis", "I. Synaptonemal complex formation"), ("B. Pachytene", "II. Completion of terminalisation of chiasmata"),
           ("C. Zygotene", "III. Chromosomes look like thin threads"), ("D. Leptotene", "IV. Appearance of recombination nodules")],
          "List I (Sub Phases of Prophase I)", "List II (Specific characters)"),
    MATCH),
  opts("A-I, B-II, C-IV, D-III", "A-II, B-IV, C-I, D-III", "A-IV, B-III, C-II, D-I", "A-IV, B-II, C-III, D-I"), ["B"],
  p("(b) A-II, B-IV, C-I, D-III", "Diakinesis - Completion of terminalisation", "Pachytene - Appearance of recombination nodule",
    "Zygotene - Synaptonemal complex forms", "Leptotene - Chromosomes look like thin threads"))

at(65)

q(161, "Locomotion and Movement",
  p("Match List I with List II:",
    table([("A. Fibrous joints", "I. Adjacent vertebrae, limited movement"), ("B. Cartilaginous joints", "II. Humerus and Pectoral girdle, rotational movement"),
           ("C. Hinge", "III. Skull, don’t allow any movement"), ("D. Ball and socket joints", "IV. Knee, help in locomotion")]),
    MATCH),
  opts("A-I, B-III, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-III, B-I, C-IV, D-II", "A-IV, B-II, C-III, D-I"), ["C"],
  p("Fibrous joints do not allow any movement. This type of joint is shown by the flat skull bones which fuse end-to-end with the help of dense fibrous connective tissues in the form of sutures, to form the cranium. In cartilaginous joints, the bones involved are joined together with the help of cartilages. The joint between the adjacent vertebrae in the vertebral column is of this pattern and it permits limited movements. Synovial joints are characterised by the presence of a fluid filled synovial cavity between the articulating surfaces of the two bones. Such an arrangement allows considerable movement. These joints help in locomotion and many other movements. Ball and socket joint (between humerus and pectoral girdle), hinge joint (knee joint), pivot joint (between atlas and axis), gliding joint (between the carpals) and saddle joint (between carpal and metacarpal of thumb) are some examples."))

q(162, "Chemical Coordination and Integration", p("Which of the following is not a steroid hormone?"),
  opts("Testosterone", "Progesterone", "Glucagon", "Cortisol"), ["C"],
  p("Glucagon is a peptide hormone secreted from the alpha cells of the pancreatic islets of Langerhans"))

q(163, "Structural Organisation in Animals",
  p("In both sexes of cockroach, a pair of jointed filamentous structures called anal cerci are present on:"),
  opts("10<sup>th</sup> segment", "8<sup>th</sup> and 9<sup>th</sup> segment", "11<sup>th</sup> segment", "5<sup>th</sup> segment"), ["A"],
  p("Males bear a pair of short, threadlike anal styles which are absent in females. In both sexes, the 10<sup>th</sup> segment bears a pair of jointed filamentous structures called anal cerci"))

at(66)

q(164, "Human Reproduction",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R :",
    "Assertion A : FSH acts upon ovarian follicles in female and Leydig cells in male.",
    "Reason R : Growing ovarian follicles secrete estrogen in female while interstitial cells secrete androgen in male human being.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both A and R true but R is NOT the correct explanation of A.", "A is true but R is false", "A is false but R is true",
       "Both A and R are true and R is the correct explanation of A."), ["C"],
  p("LH acts on the Leydig cells in males to produce Androgens (Not FSH)"))

q(165, "Breathing and Exchange of Gases",
  p("Match List I with List II:",
    table([("A. Expiratory capacity", "I. Expiratory reserve volume + Tidal volume + Inspiratory reserve volume"),
           ("B. Functional residual capacity", "II. Tidal volume + Expiratory reserve volume"),
           ("C. Vital capacity", "III. Tidal volume + Inspiratory reserve volume"),
           ("D. Inspiratory capacity", "IV. Expiratory reserve volume + Residual volume")]),
    MATCH),
  opts("A-III, B-II, C-IV, D-I", "A-II, B-I, C-IV, D-III", "A-I, B-III, C-II, D-IV", "A-II, B-IV, C-I, D-III"), ["D"],
  p("Inspiratory Capacity (IC): Total volume of air a person can inspire after a normal expiration. This includes tidal volume and inspiratory reserve volume (TV+IRV).",
    "Expiratory Capacity (EC): Total volume of air a person can expire after a normal inspiration. This includes tidal volume and expiratory reserve volume (TV+ERV).",
    "Functional Residual Capacity (FRC): Volume of air that will remain in the lungs after a normal expiration. This includes ERV+RV.",
    "Vital Capacity (VC): The maximum volume of air a person can breathe in after a forced expiration. This includes ERV, TV and IRV or the maximum volume of air a person can breathe out after a forced inspiration."))

at(67)

q(166, "Locomotion and Movement",
  p(img(166, 67, (144, 144, 527, 367), "three types of muscle fibres labelled (a) striated and branched-free parallel fibres, (b) spindle-shaped fibres with no striations, (c) striated branching fibres with intercalated discs"),
    "Three types of muscles are given as a, b and c. Identify the correct matching pair along with their location in human body.",
    "Name of muscle/location"),
  opts("(a) Skeletal - Triceps, (b) Smooth – Stomach, (c) Cardiac – Heart",
       "(a) Skeletal - Biceps, (b) Involuntary – Intestine, (c) Smooth – Heart",
       "(a) Involuntary – Nose tip, (b) Skeletal – Bone, (c) Cardiac - Heart",
       "(a) Smooth – Toes, (b) Skeletal – Legs, (c) Cardiac - Heart"), ["A"],
  p("Skeletal muscle tissue is closely attached to skeletal bones. In a typical muscle such as the biceps, striated (striped) skeletal muscle fibres are bundled together in a parallel fashion",
    "The smooth muscle fibres taper at both ends (fusiform) and do not show striations. Cell junctions hold them together and they are bundled together in a connective tissue sheath. The wall of internal organs such as the blood vessels, stomach and intestine contains this type of muscle tissue.",
    "Cardiac muscle tissue is a contractile tissue present only in the heart. Cell junctions fuse the plasma membranes of cardiac muscle cells and make them stick together. Communication junctions (intercalated discs) at some fusion points allow the cells to contract as a unit, i.e., when one cell receives a signal to contract, its neighbours are also stimulated to contract."))

q(167, "Biomolecules",
  p("Match List I with List II:",
    table([("A. Lipase", "I. Peptide bond"), ("B. Nuclease", "II. Ester bond"), ("C. Protease", "III. Glycosidic bond"),
           ("D. Amylase", "IV. Phosphodiester bond")]),
    MATCH),
  opts("A-III, B-II, C-I, D-IV", "A-II, B-IV, C-I, D-III", "A-IV, B-I, C-III, D-II", "A-IV, B-II, C-III, D-I"), ["B"],
  p("Lipases are fat digesting enzymes and hence break ester bonds present between fatty acid and glycerol.",
    "Nucleases are nucleic acid digesting enzymes which break phosphoester and phosphodiester bonds.",
    "Protease are protein digesting enzymes which break peptide bonds between amino acids.",
    "Amylase are carbohydrate digesting enzymes which break down the glycosidic bond present between sugars."))

at(68)

q(168, "Evolution", p("The flippers of the Penguins and Dolphins are the example of the"),
  opts("Natural selection", "Convergent evolution", "Divergent evolution", "Adaptive radiation"), ["B"],
  p("Wings of butterfly and of birds look alike. They are not anatomically similar structures though they perform similar functions. Hence, analogous structures are a result of convergent evolution - different structures evolving for the same function and hence having similarity. Other examples of analogy are the eye of the octopus and of mammals or the flippers of Penguins and Dolphins.",
    "One can say that it is the similar habitat that has resulted in selection of similar adaptive features in different groups of organisms but toward the same function:",
    "Sweet potato (root modification) and potato (stem modification) is another example for analogy."))

q(169, "Cell Cycle and Cell Division",
  p("Following are the stages of cell division:", "A. Gap 2 phase", "B. Cytokinesis", "C. Synthesis phase", "D. Karyokinesis",
    "E. Gap 1 phase", "Choose the correct sequence of stages from the options given below:"),
  opts("E-B-D-A-C", "B-D-E-A-C", "E-C-A-D-B", "C-E-D-A-B"), ["C"], None)

q(170, "Evolution", p("Which of the following factors will not affect the Hardy-Weinberg equilibrium?"),
  opts("Genetic drift", "Gene migration", "Constant gene pool", "Genetic recombination"), ["C"],
  p("Five factors are known to affect Hardy-Weinberg equilibrium. These are gene migration or gene flow, genetic drift, mutation, genetic recombination and natural selection."))

at(69)

q(171, "Human Reproduction",
  p("Given below are two statements:", "Statement I: The presence or absence of hymen is not a reliable indicator of virginity.",
    "Statement II: The hymen is torn during the first coitus only.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Statement I is true but statement II is false",
       "Statement I is false but statement II is true", "Both statement I and statement II are true"), ["B"],
  p("The opening of the vagina is often covered partially by a membrane called hymen. The hymen is often torn during the first coitus (intercourse). However, it can also be broken by a sudden fall or jolt, insertion of a vaginal tampon, active participation in some sports like horseback riding, cycling, etc. In some women the hymen persists even after coitus. In fact, the presence or absence of hymen is not a reliable indicator of virginity or sexual experience."))

q(172, "Human Health and Disease",
  p("Match List I with List II:",
    table([("A. Typhoid", "I. Fungus"), ("B. Leishmaniasis", "II. Nematode"), ("C. Ringworm", "III. Protozoa"),
           ("D. Filariasis", "IV. Bacteria")]),
    MATCH),
  opts("A-IV, B-III, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-III, D-I", "A-I, B-III, C-II, D-IV"), ["A"],
  p("Typhoid is caused by <i>Salmonella typhi</i> and <i>Salmonella paratyphi</i> which are bacterium. Leishmaniasis is caused by <i>Leishmania</i> which is a protozoan. Many fungi belonging to the genera <i>Microsporum</i>, <i>Trichophyton</i> and <i>Epidermophyton</i> are responsible for ringworms.",
    "Filariasis is caused by the filarial nematode which is <i>Wuchereria</i>."))

q(173, "Evolution",
  p("Given below are some stages of human evolution. Arrange them in correct sequence. (Past to Recent)",
    "A. <i>Homo habilis</i>", "B. <i>Homo sapiens</i>", "C. <i>Homo neanderthalensis</i>", "D. <i>Homo erectus</i>",
    "Choose the correct sequence of human evolution from the options given below:"),
  opts("B-A-D-C", "C-B-D-A", "A-D-C-B", "D-A-C-B"), ["C"],
  p("Some of the bones among the bones discovered were different. This creature was called the first human-like being the hominid and was called <i>Homo habilis</i>. The brain capacities were between 650-800cc. They probably did not eat meat. Fossils discovered in Java in 1891 revealed the next stage, i.e., <i>Homo erectus</i> about 1.5 mya. <i>Homo erectus</i> had a large brain around 900cc. <i>Homo erectus</i> probably ate meat. The Neanderthal man with a brain size of 1400cc lived in near east and central Asia between 1,00,000-40,000 years back. They used hides to protect their body and buried their dead. <i>Homo sapiens</i> arose in Africa and moved across continents and developed into distinct races."))

at(70)

q(174, "Human Reproduction", p("Which of the following is not a component of Fallopian tube?"),
  opts("Isthmus", "Infundibulum", "Ampulla", "Uterine fundus"), ["D"],
  p("The oviducts (fallopian tubes), uterus and vagina constitute the female accessory ducts. Each fallopian tube is about 10-12 cm long and extends from the periphery of each ovary to the uterus (Figure 3.3b), the part closer to the ovary is the funnel-shaped infundibulum. The edges of the infundibulum possess finger-like projections called fimbriae, which help in collection of the ovum after ovulation. The infundibulum leads to a wider part of the oviduct called ampulla. The last part of the oviduct, isthmus has a narrow lumen and it joins the uterus."))

q(175, "Animal Kingdom",
  p("Consider the following statement:", "A. Annelids are true coelomates", "B. Poriferans are pseudocoelomates",
    "C. Aschelminthes are acoelomates", "D. Platyhelminthes are pseudocoelomates",
    "Choose the correct answer from the options given below:"),
  opts("A only", "C only", "D only", "B only"), ["A"],
  p("Poriferans are Acoelomates", "Aschelminthes are Pseudocoelomate", "Platyhelminthes are Acoelomates"))

q(176, "Cell: The Unit of Life",
  p("Match List I with List II:",
    table([("A. Axoneme", "I. Centriole"), ("B. Cartwheel pattern", "II. Cilia and flagella"), ("C. Crista", "III. Chromosome"),
           ("D. Satellite", "IV. Mitochondria")]),
    MATCH),
  opts("A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-IV, B-III, C-II, D-I"), ["C"],
  p(table([("Axoneme", "Cilia and flagella"), ("Cartwheel pattern", "Centriole"), ("Crista", "Mitochondria"),
           ("Satellite", "Chromosome")], "List I", "List II")))

at(71)

q(177, "Animal Kingdom",
  p("Match List I with List II:",
    table([("A. <i>Pterophyllum</i>", "I. Hag fish"), ("B. <i>Myxine</i>", "II. Saw fish"), ("C. <i>Pristis</i>", "III. Angel fish"),
           ("D. <i>Exocoetus</i>", "IV. Flying fish")]),
    MATCH),
  opts("A-III, B-I, C-II, D-IV", "A-IV, B-I, C-II, D-III", "A-III, B-II, C-I, D-IV", "A-II, B-I, C-III, D-IV"), ["A"],
  p("<i>Pterophyllum</i> - Angel fish", "<i>Myxine</i> - Hag fish", "<i>Pristis</i> - Saw fish", "<i>Exocoetus</i> - Flying fish"))

q(178, "Neural Control and Coordination",
  p("Match List I with List II:",
    table([("A. Pons", "I. Provides additional space for Neurons, regulates posture and balance"),
           ("B. Hypothalamus", "II. Controls respiration and gastric secretions"),
           ("C. Medulla", "III. Connects different regions of the brain"), ("D. Cerebellum", "IV. Neuro secretory cells")]),
    MATCH),
  opts("A-III, B-IV, C-II, D-I", "A-I, B-III, C-II, D-IV", "A-II, B-I, C-III, D-IV", "A-II, B-III, C-I, D-IV"), ["A"],
  p("Pons - connects different regions", "Hypothalamus - Neurosecretory cells", "Medulla - Respiration and gastric secretion",
    "Cerebellum - Regulates Posture and balance"))

at(72)

q(179, "Biotechnology: Principles and Processes",
  p(img(179, 72, (144, 144, 424, 370), "the cloning vector pBR322 as a circle with restriction sites EcoR I, Cla I, Hind III, Pvu I, Pst I, BamH I, Sal I and Pvu II marked, and two genes labelled X and Y"),
    "The following diagram showing restriction sites in <i>E coli</i> cloning vector pBR322. Find the role of ‘X’ and ‘Y’ genes:"),
  opts("The gene ‘X’ is responsible for controlling the copy number of the linked DNA and ‘Y’ for protein involved in the replication of plasmid.",
       "The gene ‘X’ is for protein involved in replication of plasmid and ‘Y’ for resistance to antibiotics.",
       "Gene ‘X’ is responsible for recognition sites and ‘Y’ is responsible for antibiotic resistance.",
       "The gene ‘X’ is responsible for resistance to antibiotics and ‘Y’ for protein involved in the replication of plasmid."), ["A"],
  p("Gene X is responsible for controlling the copy number and Y for replication of Plasmid"))

q(180, "Excretory Products and their Elimination",
  p("Given below are two statements:",
    "Statement I: In the nephron, the descending limb of loop of Henle is impermeable to water and permeable to electrolytes.",
    "Statement II: The proximal convoluted tubule is lined by simple columnar brush border epithelium and increases the surface area for reabsorption.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are false", "Statement I is true but statement II is false",
       "Statement I is false but statement II is true", "Both statement I and statement II are true"), ["A"],
  p("The descending limb of loop of Henle is permeable to water but almost impermeable to electrolytes",
    "PCT is lined by simple cuboidal brush border epithelium which increases the surface area for reabsorption."))

q(181, "Human Reproduction",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    "Assertion A: Breast-feeding during initial period of infant growth is recommended by doctors for bringing a healthy baby.",
    "Reason R: Colostrum Contains several antibodies absolutely essential to develop resistance for the new-born baby.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both A and R are correct, but R is NOT the correct explanation of A.", "A is correct but R is not correct.",
       "A is not correct but R is correct.", "Both A and R are correct, and R is the correct explanation of A."), ["D"],
  p("The mammary glands of the female undergo differentiation during pregnancy and starts producing milk towards the end of pregnancy by the process called lactation. This helps the mother in feeding the newborn. The milk produced during the initial few days of lactation is called colostrum which contains several antibodies absolutely essential to develop resistance for the new-born babies. Breast-feeding during the initial period of infant growth is recommended by doctors for bringing up a healthy baby."))

at(73)

q(182, "Body Fluids and Circulation",
  p("Following are the stages of pathway for conduction of an action potential through the heart", "A. AV bundle",
    "B. Purkinje fibres", "C. AV node", "D. Bundle branches", "E. SA node",
    "Choose the correct sequence of pathway from the options given below"),
  opts("A-E-C-B-D", "B-D-E-C-A", "E-A-D-B-C", "E-C-A-D-B"), ["D"],
  p("A specialised cardiac musculature called the nodal tissue is also distributed in the heart. A patch of this tissue is present in the right upper corner of the right atrium called the sino-atrial node (SAN). Another mass of this tissue is seen in the lower left corner of the right atrium close to the atrio-ventricular septum called the atrio-ventricular node (AVN). A bundle of nodal fibres, atrioventricular bundle (AV bundle) continues from the AVN which passes through the atrio-ventricular septa to emerge on the top of the interventricular septum and immediately divides into a right and left bundle. These branches give rise to minute fibres throughout the ventricular musculature of the respective sides and are called purkinje fibres. These fibres alongwith right and left bundles are known as bundle of His. The nodal musculature has the ability to generate action potentials without any external stimuli, i.e., it is autoexcitable."))

q(183, "Molecular Basis of Inheritance",
  p("Which one is the correct product of DNA dependent RNA polymerase to the given template?", "3’TACATGGCAAATATCCATTCA5’"),
  opts("5’AUGUAAAGUUUAUAGGUAAGU3’", "5’AUGUACCGUUUAUAGGGAAGU3’", "5’ATGTACCCTTTATAGGTAAGT3’",
       "5’AUGUACCGUUUAUAGGUAAGU3’"), ["D"],
  p("The correct answer is Unidirectional 5 to 3. The two strands have opposite polarity and the DNA-dependent RNA polymerase also catalyze the polymerization in only one direction, that is, 5 to 3. The strand that has the polarity 3 to 5 acts as a template, and it is also referred to as a template strand. It makes mRNA strand that has U in place of A. Therefore, solution is d."),
  note="Source options (b) and (d) are printed with garbled letters (\"AUGUAVVG...\"); read as \"AUGUACCG...\", the transcript of the given template.")

at(74)

q(184, "Biotechnology and its Applications",
  p("Match List I with List II.",
    table([("A. \\(\\alpha\\)-1 antitrypsin", "I. Cotton bollworm"), ("B. Cry 1Ab", "II. ADA deficiency"), ("C. Cry 1Ac", "III. Emphysema"),
           ("D. Enzyme replacement therapy", "IV. Corn borer")]),
    MATCH),
  opts("A-III, B-I, C-II, D-IV", "A-III, B-IV, C-I, D-II", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III"), ["B"],
  p("Transgenic animals that produce useful biological products can be created by the introduction of the portion of DNA (or genes) which codes for a particular product such as human protein (\\(\\alpha\\)-1-antitrypsin) used to treat emphysema.",
    "The proteins encoded by the genes cryIAc and cryIIAb control the cotton bollworms, that of cryIAb controls corn borer",
    "In some children ADA deficiency can be cured by bone marrow transplantation; in others it can be treated by enzyme replacement therapy, in which functional ADA is given to the patient by injection."))

q(185, "Biotechnology: Principles and Processes",
  p("The “Ti plasmid” of <i>Agrobacterium tumefaciens</i> stands for"),
  opts("Tumor independent plasmid", "Tumor inducing plasmid", "Temperature independent plasmid", "Tumour inhibiting plasmid"), ["B"],
  p("A better understanding of the art of delivering genes by pathogens in their eukaryotic hosts has generated knowledge to transform these tools of pathogens into useful vectors for delivering genes of interest to humans. The tumor inducing (Ti) plasmid of <i>Agrobacterium tumifaciens</i> has now been modified into a cloning vector which is no more pathogenic to the plants but is still able to use the mechanisms to deliver genes of our interest into a variety of plants."))

q(186, "Body Fluids and Circulation",
  p("Match List I with List II.",
    table([("A. P Wave", "I. Heart muscles are electrically silent."), ("B. QRS complex", "II. Depolarisation of ventricles."),
           ("C. T wave", "III. Depolarisation of atria."), ("D. T-P gap", "IV. Repolarisation of ventricles.")]),
    MATCH),
  opts("A-III, B-II, C-IV, D-I", "A-II, B-III, C-I, D-IV", "A-IV, B-II, C-I, D-III", "A-I, B-III, C-IV, D-II"), ["A"], None)

at(75)

q(187, "Organisms and Populations",
  p("Given below are two statements :",
    "Statement I : Gause’s competitive exclusion principle states that two closely related species competing for different resources cannot exist indefinitely.",
    "Statement II : According to Gause’s principle, during competition, the inferior will be eliminated. This may be true if resources are limiting.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false.", "Statement I is true but Statement II is false.",
       "Statement I is false but Statement II is true.", "Both Statement I and Statement II are true."), ["C"],
  p("Gause’s Competitive Exclusion Principle states that two closely related species competing for the same resources cannot co-exist indefinitely and the competitively inferior one will be eliminated eventually. This may be true if resources are limiting, but not otherwise."))

q(188, "Cell: The Unit of Life",
  p("Given below are two statements :", "Statement I : Mitochondria and chloroplasts are both double membrane bound organelles.",
    "Statement II : Inner membrane of Mitochondria is relatively less permeable, as compared to chloroplast.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."), ["B"],
  p("Like mitochondria, the chloroplasts are also double membrane bound. Of the two, the inner chloroplast membrane is relatively less permeable."))

at(76)

q(189, "Excretory Products and their Elimination", p("Choose the correct statement given below regarding juxta medullary nephron."),
  opts("Renal corpuscle of juxta medullary nephron lies in the outer portion of the renal medulla.",
       "Loop of Henle of juxta medullary nephron runs deep into medulla.",
       "Juxta medullary nephrons outnumber the cortical nephrons.", "Juxta medullary nephrons are located in the columns of Bertini."), ["B"],
  p("In majority of nephrons, the loop of Henle is too short and extends only very little into the medulla. Such nephrons are called cortical nephrons. In some of the nephrons, the loop of Henle is very long and runs deep into the medulla. These nephrons are called juxta medullary nephrons.",
    "The Malpighian corpuscle, PCT and DCT of the nephron are situated in the cortical region of the kidney whereas the loop of Henle dips into the medulla. In majority of nephrons, the loop of Henle is too short and extends only very little into the medulla. Such nephrons are called cortical nephrons."))

q(190, "Chemical Coordination and Integration",
  p("Match List I with List II.",
    table([("A. Exophthalmic goiter", "I. Excess secretion of cortisol, moon face &amp; hyperglycemia"),
           ("B. Acromegaly", "II. Hypo-secretion of thyroid hormone and stunted growth."),
           ("C. Cushing’s syndrome", "III. Hyper secretion of thyroid hormone &amp; protruding eye balls."),
           ("D. Cretinism", "IV. Excessive secretion of growth hormone.")]),
    MATCH),
  opts("A-IV, B-II, C-I, D-III", "A-III, B-IV, C-II, D-I", "A-III, B-IV, C-I, D-II", "A-I, B-III, C-II, D-IV"), ["C"],
  p("Hypothyroidism during pregnancy causes defective development and maturation of the growing baby leading to stunted growth (cretinism), mental retardation, low intelligence quotient, abnormal skin, deaf-mutism, etc.",
    "Excess secretion of growth hormone in adults especially in middle age can result in severe disfigurement (especially of the face) called Acromegaly, which may lead to serious complications, and premature death if unchecked.",
    "Cushing's syndrome: Cushing's syndrome is a disorder caused due to the body's long-term exposure to an excess level of the hormone cortisol.",
    "Exophthalmic goitre, also known as Graves disease, is an autoimmune disease. It is a disease related to the thyroid gland and it is caused due to hyperthyroidism. Thyroid glands generally become enlarged and secrete high levels of thyroid hormones. A combination of genetic and environmental factors are responsible for the disease.",
    "Exophthalmic goitre is characterised by over-secretion of thyroid hormones, protruded eyeballs, weight loss and an increase in Basal Metabolic Rate (BMR)."))

at(77)

q(191, "Structural Organisation in Animals",
  p("Match List I with List II.",
    table([("A. Univellular glandular epithelium", "I. Salivary Glands"), ("B. Compound epithelium", "II. Pancreas"),
           ("C. Multicellular glandular epithelium", "III. Goblet cells of alimentary canal"),
           ("D. Endocrine glandular epithelium", "IV. Moist surface of buccal cavity")]),
    MATCH),
  opts("A-IV, B-III, C-I, D-II", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-IV, D-III", "A-II, B-I, C-III, D-IV"), ["B"],
  p("Some of the columnar or cuboidal cells get specialised for secretion and are called glandular epithelium. They are mainly of two types: unicellular, consisting of isolated glandular cells (goblet cells of the alimentary canal), and multicellular, consisting of cluster of cells (salivary gland). On the basis of the mode of pouring of their secretions, glands are divided into two categories namely exocrine and endocrine glands. Exocrine glands secrete mucus, saliva, earwax, oil, milk, digestive enzymes and other cell products. These products are released through ducts or tubes. In contrast, endocrine glands do not have ducts. Their products called hormones are secreted directly into the fluid bathing the gland. Compound epithelium is made of more than one layer (multi-layered) of cells and thus has a limited role in secretion and absorption. Their main function is to provide protection against chemical and mechanical stresses. They cover the dry surface of the skin, the moist surface of buccal cavity, pharynx, inner lining of ducts of salivary glands and of pancreatic ducts."))

q(192, "Molecular Basis of Inheritance",
  p("Match List I with List II.",
    table([("A. RNA polymerase III", "I. snRNP’s"), ("B. Termination of transcription", "II. Promotor"),
           ("C. Splicing of Exons", "III. Rho factor"), ("D. TATA box", "IV. SnRNAs, tRNA")]),
    MATCH),
  opts("A-III, B-II, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-I, D-II", "A-II, B-IV, C-I, D-III"), ["C"],
  p("The RNA polymerase III is responsible for transcription of tRNA, 5srRNA, and snRNAs (small nuclear RNAs)",
    "The RNA polymerase is only capable of catalysing the process of elongation. It associates transiently with initiation-factor (\\(\\sigma\\)) and termination-factor (\\(\\rho\\)) to initiate and terminate the transcription, respectively. Association with these factors alter the specificity of the RNA polymerase to either initiate or terminate",
    "Promoter lies upstream of and slightly overlaps with the transcriptional start site (+1). It contains a TATA box, which has a sequence (on the coding strand) of 5’-TATAAA-3’."))

at(78)

q(193, "Human Reproduction",
  p(img(193, 78, (144, 144, 460, 339), "flow chart of hormonal control of spermatogenesis: GnRH acts through LH via (B) to androgens and the formation of spermatids, and through (A), (C) and factors to (D)"),
    "Identify the correct option (A), (B), (C), (D) with respect to spermatogenesis."),
  opts("ICSH, Interstitial cells, Leydig cells, spermatogenesis", "FSH, Sertoli cells, Leydig cells, spermatogenesis",
       "ICSH, Leydig cells, Sertoli cells, spermatogenesis", "FSH, Leydig cells, Sertoli cells, spermatogenesis"), ["D"], None)

q(194, "Biomolecules",
  p("Regarding catalytic cycle of an enzyme action, select the correct sequential steps :", "A. Substrate enzyme complex formation.",
    "B. Free enzyme ready to bind with another substrate.", "C. Release of products.", "D. Chemical bonds of the substrate broken.",
    "E. Substrate binding to active site.", "Choose the correct answer from the options given below :"),
  opts("A, E, B, D, C", "B, A, C, D, E", "E, D, C, B, A", "E, A, D, C, B"), ["D"],
  p("The catalytic cycle of an enzyme action can be described in the following steps:",
    "1. First, the substrate binds to the active site of the enzyme, fitting into the active site.",
    "2. The binding of the substrate induces the enzyme to alter its shape, fitting more tightly around the substrate.",
    "3. The active site of the enzyme, now in close proximity of the substrate breaks the chemical bonds of the substrate and the new enzyme- product complex is formed.",
    "4. The enzyme releases the products of the reaction and the free enzyme is ready to bind to another molecule of the substrate and run through the catalytic cycle once again."))

at(79)

q(195, "Animal Kingdom",
  p("The following are the statements about non-chordates :", "A. Pharynx is perforated by gill slits.", "B. Notochord is absent.",
    "C. Central nervous system is dorsal.", "D. Heart is dorsal if present.", "E. Post anal tail is absent.",
    "Choose the most appropriate answer from the options given below :"),
  opts("A, B &amp; D only", "B, D &amp; E only", "B, C &amp; D only", "A &amp; C only"), ["B"],
  p("Non-Chordates", "Notochord is absent.", "Central nervous system is ventral, solid and double.", "Gill slits are absent.",
    "Heart is dorsal (if present).", "Post-anal tail is absent."))

q(196, "Structural Organisation in Animals",
  p("Match List I with List II.",
    table([("A. The structures used for storing of food.", "I. Gizzard"),
           ("B. Ring 6-8 blind tubules at junction of foregut and midgut.", "II. Gastric Caeca"),
           ("C. Ring of 100-150 yellow coloured thin filaments at junction of midgut and hindgut.", "III. Malpighian tubules"),
           ("D. The structures used for grinding the food.", "IV. Crop")]),
    MATCH),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-II, C-IV, D-I", "A-IV, B-II, C-III, D-I"), ["D"],
  p("A sac like structure called crop used for storing of food.",
    "A ring of 6-8 blind tubules called hepatic or gastric caeca is present at the junction of foregut and midgut, which secrete digestive juice.",
    "Gizzard helps in grinding the food particles.",
    "At the junction of midgut and hindgut is present another ring of 100-150 yellow coloured thin filamentous Malpighian tubules."))

q(197, "Neural Control and Coordination",
  p("Given below are two statements :", "Statement I : The cerebral hemispheres are connected by nerve tract known as corpus callosum.",
    "Statement II : The brain stem consists of the medulla oblongata, pons and cerebrum.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is Correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."), ["B"],
  p("Cerebrum forms the major part of the human brain. A deep cleft divides the cerebrum longitudinally into two halves, which are termed as the left and right cerebral hemispheres. The hemispheres are connected by a tract of nerve fibres called corpus callosum.",
    "Three major regions make up the brainstem; midbrain, pons and medulla oblongata."))

at(80)

q(198, "Evolution",
  p("Match List I with List II.",
    table([("A. Mesozoic Era", "I. Lower invertebrates"), ("B. Proterozoic Era", "II. Fish &amp; Amphibia"),
           ("C. Cenozoic Era", "III. Birds &amp; Reptiles"), ("D. Paleozoic Era", "IV. Mammals")]),
    MATCH),
  opts("A-III, B-I, C-II, D-IV", "A-I, B-II, C-IV, D-III", "A-III, B-I, C-IV, D-II", "A-II, B-I, C-III, D-IV"), ["C"],
  p(table([("Mesozoic era", "Birds and reptiles"), ("Proterozoic era", "Lower invertebrates"), ("Cenozoic", "Mammals"),
           ("Palaeozoic", "Fish and amphibia")], "List I", "List II")))

q(199, "Principles of Inheritance and Variation",
  p("As per ABO blood grouping system, the blood group of father is B<sup>+</sup>, mother is A<sup>+</sup> and child is O<sup>+</sup>. Their respective genotype can be",
    "A. I<sup>B</sup>i/I<sup>A</sup>i/ii", "B. I<sup>B</sup>I<sup>B</sup>/I<sup>A</sup>I<sup>A</sup>/ii",
    "C. I<sup>A</sup>I<sup>B</sup>/iI<sup>A</sup>/i<sup>B</sup>i", "D. I<sup>A</sup>i/I<sup>B</sup>i/I<sup>A</sup>i",
    "E. iI<sup>B</sup>/iI<sup>A</sup>/I<sup>A</sup>I<sup>B</sup>",
    "Choose the most appropriate answer from the options given below."),
  opts("B only", "C &amp; B", "D &amp; E only", "A only"), ["D"], None)

at(81)

q(200, "Human Health and Disease",
  p("Given below are two statements :",
    "Statement I : Bone marrow is the main lymphoid organ where all blood cells including lymphocytes are produced.",
    "Statement II : Both Bone marrow and thymus provide micro environments for the development and maturation of T-lymphocytes.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect.", "Statement I is Correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."), ["D"],
  p("The bone marrow is the main lymphoid organ where all blood cells including lymphocytes are produced. The thymus is a lobed organ located near the heart and beneath the breastbone. The thymus is quite large at the time of birth but keeps reducing in size with age and by the time puberty is attained it reduces to a very small size. Both bone-marrow and thymus provide micro-environments for the development and maturation of T-lymphocytes."))

paper.save()
