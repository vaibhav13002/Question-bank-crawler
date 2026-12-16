"""NEET (UG) 2023 Manipur re-exam (6 Jun 2023), code C4, Biology: Zoology (Q151 - Q200 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmanipur-zoo")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


ST = ["Statement I is correct but Statement II is false", "Statement I is incorrect but Statement II is true",
      "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"]
AR = ["(A) is true but (R) is false", "(A) is false but (R) is true",
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)"]
CH = "Choose the correct answer from the options given below:"


def two(s1, s2, intro="Given below are two statements:"):
    return p(intro, "<b>Statement I:</b> " + s1, "<b>Statement II:</b> " + s2,
             "In the light of the above statements, choose the correct answer from the options given below:")


at(11)

q(151, "Reproductive Health", p("Which of the following sexually transmitted infections are completely curable?"),
  opts("HIV infection and Trichomoniasis", "Syphilis and Trichomoniasis", "Hepatitis-B and Genital herpes",
       "Genital herpes and Genital warts"), ["B"], None)

q(152, "Human Health and Disease",
  p("Match List-I with List-II.",
    table([("(A) Typhoid", "(I) Protozoan"), ("(B) Elephantiasis", "(II) Salmonella"),
           ("(C) Ringworm", "(III) Aschelminthes"), ("(D) Malaria", "(IV) Microsporum")]), CH),
  opts("(A)-(I), (B)-(IV), (C)-(III), (D)-(II)", "(A)-(I), (B)-(III), (C)-(IV), (D)-(II)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)"), ["C"], None)

at(12)

q(153, "Biomolecules", p("Which of the following is not a secondary metabolite?"),
  opts("Curcumin", "Morphine", "Anthocyanin", "Lecithin"), ["D"], None)

q(154, "Human Reproduction",
  p("Arrange the sequence of different hormones for their role during gametogenesis.",
    "(A) Gonadotropin LH stimulates synthesis and secretion of Androgen",
    "(B) Gonadotropin releasing hormone from hypothalamus",
    "(C) Androgen stimulates spermatogenesis",
    "(D) Gonadotropin FSH helps in the process of spermiogenesis",
    "(E) Gonadotropins from anterior pituitary gland", CH),
  opts("(E), (A), (D), (B), (C)", "(C), (A), (D), (E), (B)", "(B), (E), (A), (C), (D)", "(D), (B), (A), (C), (E)"),
  ["C"], None)

q(155, "Animal Kingdom", p("House fly belongs to ____ family."),
  opts("Cyprinidae", "Hominidae", "Calliphoridae", "Muscidae"), ["D"], None)

q(156, "Chemical Coordination and Integration",
  p("Select incorrect statement, regarding chemical structure of insulin."),
  opts("Mature insulin molecule consists of three polypeptide chains - A, B and C.",
       "Insulin is synthesized as prohormone which contains extra stretch of C-peptide.",
       "C-peptide is not present in mature insulin molecule.",
       "Polypeptide chains A and B are linked by disulphide bridges."), ["A"], None)

q(157, "Cell Cycle and Cell Division", p("Which one of the following is the quiescent stage cell cycle?"),
  opts("M", "G<sub>2</sub>", "G<sub>1</sub>", "G<sub>0</sub>"), ["D"], None)

q(158, "Molecular Basis of Inheritance",
  two("RNA being unstable, mutate at a faster rate.",
      "RNA can directly code for synthesis of proteins hence can easily express the characters."),
  opts(*ST), ["C"], None)

at(13)

q(159, "Excretory Products and their Elimination",
  p("Given below are two statements: one is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A):</b> Ascending limb of loop of Henle is impermeable to water and allows transport of electrolytes actively or passively.",
    "<b>Reason (R):</b> Dilution of filtrate takes place due to efflux of electrolytes in the medullary fluid.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["C"], None)

q(160, "Excretory Products and their Elimination", p("The Cockroach is:"),
  opts("Ammonotelic only", "Uricotelic only", "Ureotelic only", "Ureotelic and Uricotelic"), ["B"], None)

q(161, "Chemical Coordination and Integration",
  p("Which of the following statements are correct with respect to the hormone and its function?",
    "(A) Thyrocalcitonin (TCT) regulates the blood calcium level.",
    "(B) In males, FSH and androgens regulate spermatogenesis.",
    "(C) Hyperthyroidism can lead to goitre.",
    "(D) Glucocorticoids are secreted in Adrenal Medulla.",
    "(E) Parathyroid hormone is regulated by circulating levels of sodium ions.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(C) and (E) only", "(A) and (B) only", "(B) and (C) only", "(A) and (D) only"), ["B"], None)

q(162, "Breathing and Exchange of Gases",
  p("Select the sequence of steps in Respiration",
    "(A) Diffusion of gases (O<sub>2</sub> and CO<sub>2</sub>) across alveolar membrane.",
    "(B) Diffusion of O<sub>2</sub> and CO<sub>2</sub>, between blood and tissues.",
    "(C) Transport of gases by the blood.",
    "(D) Pulmonary ventilation by which atmospheric air is drawn in and CO<sub>2</sub> rich alveolar air is released out.",
    "(E) Utilisation of O<sub>2</sub> by the cells for catabolic reactions and resultant release of CO<sub>2</sub>", CH),
  opts("(D), (A), (C), (B), (E)", "(C), (B), (A), (E), (D)", "(B), (C), (E), (D), (A)", "(A), (C), (B), (E), (D)"),
  ["A"], None)

q(163, "Biodiversity and Conservation", p("Which of the following is/are cause(s) of biodiversity losses?"),
  opts("Over-exploitation, habitat loss and fragmentation", "Climate change only", "Over-exploitation only",
       "Habitat loss and fragmentation only"), ["A"], None)

at(14)

q(164, "Animal Kingdom",
  p("Match List-I with List-II.",
    table([("(A) Contractile vacuole", "(I) Asterias"), ("(B) Water vascular system", "(II) Amoeba"),
           ("(C) Canal system", "(III) Spongilla"), ("(D) Flame cells", "(IV) Taenia")]), CH),
  opts("(A)-(IV), (B)-(II), (C)-(I), (D)-(III)", "(A)-(I), (B)-(III), (C)-(II), (D)-(IV)",
       "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)", "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)"), ["D"], None)

q(165, "Locomotion and Movement",
  p("Match List - I with List - II.",
    table([("(A) Palm bones", "(I) Phalanges"), ("(B) Wrist bones", "(II) Metacarpals"),
           ("(C) Ankle bones", "(III) Carpals"), ("(D) Digit bones", "(IV) Tarsals")]), CH),
  opts("(A)-(I), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(IV), (B)-(I), (C)-(II), (D)-(II)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)"), ["D"], None)

q(166, "Reproductive Health",
  p("Match List-I with List-II.",
    table([("(A) Non-medicated IUDs", "(I) Multiload 375"), ("(B) Copper releasing IUDs", "(II) Rubber barrier"),
           ("(C) Hormone releasing", "(III) Lippes loop"), ("(D) Vaults", "(IV) LNG-20")]), CH),
  opts("(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)",
       "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)"), ["C"], None)

q(167, "Biotechnology: Principles and Processes", p("Which of the following can act as molecular scissors?"),
  opts("Restriction enzymes", "DNA ligase", "RNA polymerase", "DNA polymerase"), ["A"], None)

at(15)

q(168, "Principles of Inheritance and Variation",
  p("Select the correct statements about sickle cell anaemia.",
    "(A) There is a change in gene for beta globin.",
    "(B) In the beta globin, there is valine in the place of Lysine.",
    "(C) It is an example of point mutation.",
    "(D) In the normal gene U is replaced by A.", CH),
  opts("(B), (C) and (D) only", "(B) and (D) only", "(A), (B) and (D) only", "(A) and (C) only"), ["D"], None)

q(169, "Reproductive Health",
  two("Intra Cytoplasmic Sperm Injection (ICSI) is another specialised procedure of in-vivo fertilisation.",
      "Infertility cases due to inability of the male partner to inseminate the female can be corrected by artificial insemination (AI)."),
  opts(*ST), ["B"], None)

q(170, "Body Fluids and Circulation",
  p("Match List-I with List-II.",
    table([("(A) P-wave", "(I) Depolarisation of ventricles"), ("(B) QRS complex", "(II) End of systole"),
           ("(C) T-wave", "(III) Depolarisation of atria"), ("(D) End of T wave", "(IV) Repolarisation of ventricles")],
          "List-I (ECG)", "List-II (Electrical activity of heart)"), CH),
  opts("(A)-(IV), (B)-(I), (C)-(III), (D)-(II)", "(A)-(I), (B)-(IV), (C)-(III), (D)-(II)",
       "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)"), ["D"], None)

q(171, "Body Fluids and Circulation",
  p("Match List-I with List - II.",
    table([("(A) Eosinophils", "(I) 6-8%"), ("(B) Lymphocytes", "(II) 2-3%"),
           ("(C) Neutrophils", "(III) 20-25%"), ("(D) Monocytes", "(IV) 60-65%")]), CH),
  opts("(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)"), ["C"], None)

at(16)

q(172, "Structural Organisation in Animals",
  two("Goblet cells are unicellular glands.", "Earwax is the secretion of exocrine gland."),
  opts(*ST), ["C"], None)

q(173, "Human Reproduction",
  two("The primary follicles get surrounded by more layers of granulosa cells, a theca and shows fluid filled cavity antrum. Now it is called secondary follicle.",
      "Graafian follicle ruptures to release the secondary oocyte from the ovary by the process called ovulation.",
      "Given below are two statements regarding oogenesis"),
  opts(*ST), ["B"], None)

q(174, "Organisms and Populations",
  p("If there are 250 snails in a pond, and within a year their number increases to 2500 by reproduction. What should be their birth rate per snail per year?"),
  opts("10", "9", "25", "15"), ["B"], None)

q(175, "Neural Control and Coordination",
  two("The nose contains mucus-coated receptors which are specialised for receiving the sense of smell and are called olfactory receptors.",
      "Wall of the eye ball has three layers. The external layer is called choroid (dense connective tissue), middle layer is sclera (thin pigmented layer) and internal layer is retina (ganglion cells, bipolar cells and photoreceptor cells)."),
  opts(*ST), ["A"], None)

q(176, "Molecular Basis of Inheritance", p("Which one of the following acts as an inducer for lac operon?"),
  opts("Sucrose", "Lactose", "Glucose", "Galactose"), ["B"], None)

at(17)

q(177, "Biodiversity and Conservation",
  p("Match List-I with List - II.",
    table([("(A) Deforestation", "(I) Responsible for heating of Earth's surface and atmosphere"),
           ("(B) Reforestation", "(II) Conversion of forested areas to non-forested areas"),
           ("(C) Green-house effect", "(III) Natural ageing of lake by nutrient enrichment of its water"),
           ("(D) Eutrophication", "(IV) Process of restoring a forest that once existed but was removed")]), CH),
  opts("(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)", "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)"), ["D"], None)

q(178, "Human Health and Disease", p("Diacetyl morphine is also called as:"),
  opts("Amphetamine", "Barbiturate", "Crack", "Smack"), ["D"], None)

q(179, "The Living World",
  p("'X' and 'Y' are the components of Binomial nomenclature. This naming system was proposed by 'Z':"),
  opts("X-Generic name, Y-Specific epithet, Z-Carolus Linnaeus", "X-Specific epithet, Y-Generic name, Z-R Whittaker",
       "X-Specific epithet, Y-Generic name, Z-Carolus Linnaeus", "X-Generic name, Y-Specific epithet, Z-R.H Whittaker"),
  ["A"], None)

q(180, "Reproductive Health",
  p("Which of the following statements are correct?",
    "(A) Reproductive health refers to total well-being in all aspects of reproduction.",
    "(B) Amniocentesis is legally banned for sex determination in India.",
    "(C) \"Saheli\" - a new oral contraceptive for females was developed in collaboration with ICMR (New Delhi).",
    "(D) Amniocentesis is used to determine genetic disorders and survivability of foetus.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(B) and (C) only", "(D) and (C) only", "(A), (B) and (D) only", "(A) and (C) only"), ["C"], None)

at(18)

q(181, "Biomolecules",
  p("Match List-I with List-II",
    table([("(A) Terpenoides", "(I) Codeine"), ("(B) Lectins", "(II) Diterpenes"),
           ("(C) Alkaloids", "(III) Ricin"), ("(D) Toxins", "(IV) Concanavalin A")]),
    "Choose the correct answer from the options below:"),
  opts("(A)-(II), (B)-(IV), (C)-(III), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)"), ["D"], None)

q(182, "Biological Classification",
  two("In bacteria, the mesosomes are formed by the extensions of plasma membrane",
      "The mesosomes, in bacteria, help in DNA replication and cell wall formation.").replace(
      "choose the correct answer", "choose the most appropriate answer"),
  opts("Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"),
  ["C"], None)

q(183, "Cell Cycle and Cell Division",
  p("Select correct sequence of substages of Prophase-I of Meiotic division:",
    "(A) Zygotene", "(B) Pachytene", "(C) Diakinesis", "(D) Leptotene", "(E) Diplotene", CH),
  opts("(D), (B), (A), (E), (C)", "(A), (B), (D), (E), (C)", "(D), (A), (B), (E), (C)", "(A), (D), (B), (C), (E)"),
  ["C"], None)

q(184, "Neural Control and Coordination", p("Brainstem of human brain consists of:"),
  opts("Mid-brain, Pons and Medulla Oblongata", "Forebrain, Cerebellum and Pons",
       "Thalamus, Hypothalamus and Corpora quadrigemina", "Amygdala, Hippocampus and Corpus Callosum"), ["A"], None)

q(185, "Evolution",
  p("Identify the fossil of man who showed the following characteristics.",
    "(A) Brain capacity of 1400 cc", "(B) Used hides to protect their body", "(C) Buried their dead bodies",
    "In the light of above statements, choose the correct answer from the options given below:"),
  opts("<i>Homo erectus</i>", "Neanderthal man", "<i>Homo habilis</i>", "<i>Australopithecus</i>"), ["B"], None)

at(19)

q(186, "Molecular Basis of Inheritance",
  p("With reference to Hershey and Chase experiments. Select the correct statements.",
    "(A) Viruses grown in the presence of radioactive phosphorus contained radioactive DNA.",
    "(B) Viruses grown on radioactive sulphur contained radioactive proteins.",
    "(C) Viruses grown on radioactive phosphorus contained radioactive protein.",
    "(D) Viruses grown on radioactive sulphur contained radioactive DNA.",
    "(E) Viruses grown on radioactive protein contained radioactive DNA.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(D) and (E) only", "(A) and (B) only", "(A) and (C) only", "(B) and (D) only"), ["B"], None)

q(187, "Structural Organisation in Animals",
  p("Select the correct sequential steps regarding absorption of fatty acids and glycerol, in intestine.",
    "(A) Micelles are reformed into small protein coated fat globules called chylomicrons.",
    "(B) Micelles move into intestinal mucosa.",
    "(C) Fatty acids and glycerol are incorporated into small droplets called micelles.",
    "(D) Lacteals release the absorbed substances into blood stream",
    "(E) Chylomicrons are transported into lacteals", CH),
  opts("(A), (E), (B), (D), (C)", "(D), (E), (B), (C), (A)", "(C), (B), (A), (E), (D)", "(B), (C), (E), (A), (D)"),
  ["C"], None)

q(188, "Breathing and Exchange of Gases",
  p("Given below are two statements: one is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A):</b> A person goes to high altitude and experiences \"Altitude Sickness\" with symptoms like breathing difficulty and heart palpitations.",
    "<b>Reason (R):</b> Due to low atmospheric pressure at high altitude, the body does not get sufficient oxygen.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["C"], None)

q(189, "Molecular Basis of Inheritance",
  p("The salient features of genetic code are:",
    "(A) The code is palindromic", "(B) UGA act as initiator codon",
    "(C) The code is unambiguous and specific", "(D) The code is nearly universal",
    "Choose the most appropriate answer from the options given below:"),
  opts("(A) and (D) only", "(B) and (C) only", "(A) and (B) only", "(C) and (D) only"), ["D"], None)

at(20)

q(190, "Excretory Products and their Elimination",
  p("Arrange the events of Renin - Angiotensin mechanism in correct sequence.",
    "(A) Activation of JG cells and release of renin.",
    "(B) Angiotensin II activates release of aldosterone",
    "(C) Fall in glomerular blood pressure.",
    "(D) Reabsorption of Na<sup>+</sup> and water from distal convoluted tubule.",
    "(E) Angiotensinogen is converted to Angiotensin I and then to Angiotensin II.", CH),
  opts("(C), (A), (E), (B), (D)", "(A), (D), (E), (C), (B)", "(A), (D), (C), (B), (E)", "(B), (A), (E), (D), (C)"),
  ["A"], None)

q(191, "Biodiversity and Conservation",
  p("Select the correct statements regarding dissolved Oxygen and Biochemical Oxygen Demand.",
    "(A) BOD is inversely related to dissolved oxygen.",
    "(B) Low dissolved oxygen and high BOD lead to loss of aquatic life.",
    "(C) High BOD leads to high dissolved oxygen.",
    "(D) Both BOD and dissolved oxygen are indicators of health of a water body",
    "(E) Both BOD and dissolved oxygen are affected by amount of organic matter in the water body.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(A), (B), (C), (E) only", "(A), (B), (D), (E) only", "(A), (B), (C), (D) only", "(B), (C), (D), (E) only"),
  ["B"], None)

q(192, "Chemical Coordination and Integration",
  two("Parathyroid hormone acts on bones and stimulates the process of bone resorption.",
      "Parathyroid hormone along with Thyrocalcitonin plays a significant role in carbohydrate metabolism."),
  opts(*ST), ["A"], None)

q(193, "Animal Kingdom",
  p("Select the correct statements:",
    "(A) Platyhelminthes are triploblastic, pseudocoelomate and bilaterally symmetrical organisms.",
    "(B) Ctenophores reproduce only sexually and fertilization is external",
    "(C) In tapeworm, fertilization is internal but sexes are not separate.",
    "(D) Ctenophores are exclusively marine diploblastic and bioluminescent organisms",
    "(E) In sponges, fertilization is external and development is direct.",
    "Choose the correct answer from the options given below:"),
  opts("(A), (C) and (D) only", "(B), (C) and (D) only", "(A) and (E) only", "(B) and (D) only"), ["B"], None)

at(21)

q(194, "Biotechnology and its Applications",
  p("Match List-I with List-II.",
    table([("(A) Gene therapy", "(I) Separation of DNA fragments"), ("(B) RNA interference", "(II) Diagnostic test for AIDS"),
           ("(C) ELISA", "(III) Cellular defence"), ("(D) Gel Electrophoresis", "(IV) Allows correction of a gene defect")]), CH),
  opts("(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"), ["C"], None)

q(195, "Cell: The Unit of Life",
  p("Which of the following statements are correct with respect of Golgi apparatus?",
    "(A) It is the important site of formation of glycoprotein and glycolipids.",
    "(B) It produces cellular energy in the form of ATP",
    "(C) It modifies the protein synthesized by ribosomes on ER.",
    "(D) It facilitates the transport of ions.",
    "(E) It provides mechanical support.",
    "Choose the most appropriate answer from the options given below:"),
  opts("(B) and (C) only", "(A) and (C) only", "(A) and (D) only", "(D) and (E) only"), ["B"], None)

q(196, "Biotechnology and its Applications",
  p("Select the incorrect statement with respect to Multiple Ovulation Embryo Transfer (MOET) Technology."),
  opts("Fertilised eggs at 4 to 6 cells stages are recovered non-surgically from super-ovulating cow and transferred to surrogate mother.",
       "It is used to increase herd size in a short time.",
       "Cow is administered with hormones to induce super-ovulation.",
       "Super-ovulating cow is either mated with elite bull or is artificially inseminated."), ["A"], None)

q(197, "Animal Kingdom",
  two("In cockroach, the forewings are transparent and prothoracic in origin.",
      "In cockroach, the hind wings are opaque, leathery and mesothoracic in origin."),
  opts(*ST), ["D"], None)

at(22)

q(198, "Structural Organisation in Animals",
  p("Match List-I with List-II.",
    table([("(A) Columnar epithelium", "(I) Ducts of glands"), ("(B) Ciliated epithelium", "(II) Inner lining of stomach and intestine"),
           ("(C) Squamous epithelium", "(III) Inner lining of bronchioles"), ("(D) Cuboidal epithelium", "(IV) Endothelium")]), CH),
  opts("(A)-(III), (B)-(II), (C)-(I), (D)-(IV)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)"), ["D"], None)

q(199, "Human Health and Disease",
  p("Match List-I with List-II.",
    table([("(A) Cytokine barriers", "(I) Mucus coating of respiratory tract"), ("(B) Cellular barriers", "(II) Interferons"),
           ("(C) Physiological barriers", "(III) Neutrophils and Macrophages"), ("(D) Physical barriers", "(IV) Tears and Saliva")]), CH),
  opts("(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)", "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)"), ["A"], None)

q(200, "Principles of Inheritance and Variation",
  p("Select the correct statement/s with respect to mechanism of sex determination in Grasshopper.",
    "(A) It is an example of female heterogamety.",
    "(B) Male produces two different types of gametes either with or without X chromosome.",
    "(C) Total number of chromosomes (autosomes and sex chromosomes) is same in both males and females.",
    "(D) All eggs bear an additional X chromosome besides the autosomes.", CH),
  opts("(B) and (D) only", "(A), (C) and (D) only", "(A) only", "(A) and (C) only"), ["A"], None)

paper.save()
