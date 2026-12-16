"""AIPMT 2011 (Main Examination, 15 May 2011), code C, Biology: lower half (Q1 - Q30 as printed; Biology is Q1 - Q60),
from the Easy Biology Class solved paper (answers and solutions printed with the questions)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cmain-bio1")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Structural Organisation in Animals", p("The cells lining the blood vessels belong to the category of"),
  opts("Columnar epithelium", "Connective tissue", "Smooth muscle tissue", "Squamous epithelium"), ["D"],
  p("Simple squamous epithelium is present where diffusion and filtration is required. Cells lining our blood vessels belong to the category of simple squamous epithelium."))

q(2, "Microbes in Human Welfare",
  p("Consider the following statements (A-D) about organic farming",
    "A. Utilizes genetically modified crops like Bt cotton",
    "B. Uses only naturally produced inputs like compost",
    "C. Does not use pesticides and urea",
    "D. Produces vegetables rich in vitamins and minerals",
    "Which of the above statements are correct?"),
  opts("(B) and (C) only", "(A) and (B) only", "(B), (C) and (D)", "(C) and (D) only"), ["A"],
  p("Organic farming is a zero waste cyclical procedure, where waste from one process are cycled in as nutrient for other process."))

q(3, "Human Health and Disease", p("Select the <b>correct</b> statement with respect to diseases and immunisation"),
  opts("Certain protozoans have been used to mass produce hepatitis B vaccine",
       "Injection of snake antivenom against snake bite is an example of active immunisation",
       "If due to some reason B-and T-lymphocytes are damaged, the body will not produce antibodies against a pathogen",
       "Injection of dead / inactivated pathogens causes passive immunity"), ["C"],
  p("Clone of B-cells is called as plasma cells which produce antibodies. Helper T-cells secrete IL-2 (interleukin-2) which stimulate B cells to produce antibodies. Injection of snake antivenom against snake bite is an example of artificially acquired passive immunity."))

q(4, "Plant Kingdom", p("<i>Selaginella</i> and <i>Salvinia</i> are considered to represent a significant step toward evolution of seed habit because"),
  opts("Megaspores possess endosperm and embryo surrounded by seed coat",
       "Embryo develops in female gametophyte which is retained on parent sporophyte",
       "Female gametophyte is free and gets dispersed like seeds", "Female gametophyte lacks archegonia"), ["B"],
  p("Both are heterosporous genera; archegonia are present in both cases."))

at(3)

q(5, "Ecosystem", p("Which one of the following animals may occupy more than one trophic levels in the same ecosystem at the same time?"),
  opts("Goat", "Frog", "Sparrow", "Lion"), ["C"],
  p("Sparrow can be herbivorous (eating seeds and fruits) or carnivorous (eating insects)."))

q(6, "Plant Growth and Development", p("Which one of the following is essential for photolysis of water?"),
  opts("Copper", "Boron", "Manganese", "Zinc"), ["C"],
  p("Manganese is the component of OEC that takes up e<sup>&minus;</sup> from H<sub>2</sub>O."))

q(7, "Human Reproduction", p("What happens during fertilisation in humans after many sperms reach close to the ovum?"),
  opts("Cells of corona radiata trap all the sperms except one",
       "Only two sperms nearest the ovum penetrate zona pellucida",
       "Secretions of acrosome helps one sperm enter cytoplasm of ovum through zona pellucida",
       "All sperms except the one nearest to the ovum lose their tails"), ["C"],
  p("At the time of fertilisation secretions of acrosome helps one sperm to enter the cytoplasm of ovum through zona pellucida."))

q(8, "Breathing and Exchange of Gases", p("Bulk of carbon dioxide (CO<sub>2</sub>) released from body tissues into the blood is present as"),
  opts("70% carbamino-haemoglobin and 30% as bicarbonate", "Carbamino-haemoglobin in RBCs",
       "Bicarbonate in blood plasma and RBCs", "Free CO<sub>2</sub> in blood plasma"), ["C"],
  p("20-25% of CO<sub>2</sub> is transported by RBCs in the form of carbamino hemoglobin. Whereas, 70% is carried as bicarbonate about 7% of CO<sub>2</sub> is carried in a dissolved state in plasma."))

q(9, "Respiration in Plants", p("In mitochondria, protons accumulate in the"),
  opts("Intermembrane space", "Matrix", "Outer membrane", "Inner membrane"), ["A"],
  p("Protons from complex I, III and IV of respiratory e<sup>&minus;</sup> transport moves to PMS, creating proton gradient."))

q(10, "Molecular Basis of Inheritance", p("The unequivocal proof of DNA as the genetic material came from the studies on a"),
  opts("Viroid", "Bacterial virus", "Bacterium", "Fungus"), ["B"],
  p("Hershey and Chase worked with viruses that infect bacteria (<i>i.e.</i>, bacteriophages)."))

q(11, "Morphology of Flowering Plants", p("Whorled simple leaves with reticulate venation are present in"),
  opts("China Rose", "<i>Alstonia</i>", "<i>Calotropis</i>", "Neem"), ["B"],
  p("Neem &ndash; Compound leaf; <i>Calotropis</i> &ndash; opposite phyllotaxy; China rose &ndash; alternate phyllotaxy."))

q(12, "Body Fluids and Circulation",
  p("Given below is the ECG of a normal human. Which one of its components is <b>correctly</b> interpreted below?",
    img(12, 3, (650, 875, 1105, 1040), "an ECG trace with the waves P, Q, R, S and T marked")),
  opts("Peak P and Peak R together &ndash; systolic and diastolic blood pressures",
       "Peak P &ndash; Initiation of left atrial contraction only", "Complex QRS &ndash; One complete pulse",
       "Peak T &ndash; Initiation of total cardiac contraction"), ["C"],
  p("The P-wave represents depolarisation of atria, which leads to the contraction of both atria.",
    "QRS wave represents depolarisation of atria which initiates ventricular contraction. There is one ventricular contraction during one heart beat as heart beat rate is equal to pulse rate, so QRS complex represents one complete pulse."))

at(4)

q(13, "Locomotion and Movement",
  p("Three of the following pairs of the human skeletal parts are correctly matched with their respective inclusive skeletal category and one pair is not matched. Identify the <b>non-matching</b> pair."),
  opts("Humerus and ulna &ndash; Appendicular skeleton", "Malleus and stapes &ndash; Ear ossicles",
       "Sternum and Ribs &ndash; Axial skeleton", "Clavicle and Glenoid cavity &ndash; Pelvic girdle"), ["D"],
  p("Clavicle and glenoid cavity are a part of pectoral girdle."))

q(14, "Sexual Reproduction in Flowering Plants", p("What is common between vegetative reproduction and Apomixis?"),
  opts("Both occur round the year", "Both produces progeny identical to the parent",
       "Both are applicable to only dicot plants", "Both bypass the flowering phase"), ["B"],
  p("Both processes do not involves meiosis and syngamy."))

q(15, "Microbes in Human Welfare",
  p("Read the following statement having two blanks (A and B)",
    "\"A drug used for ____(A)____ patients is obtained from a species of the organism ____(B)____.\"",
    "The one <b>correct</b> option for the two blanks is"),
  opts("(A) Swine flu; (B) <i>Monascus</i>", "(A) AIDS; (B) <i>Pseudomonas</i>", "(A) Heart; (B) <i>Penicillium</i>",
       "(A) Organ-transplant; (B) <i>Trichoderma</i>"), ["D"],
  p("Cyclosporin drug is obtained from the fungus <i>Trichoderma</i> and is used in organ-transplantation."))

q(16, "Principles of Inheritance and Variation",
  p("Which one of the following conditions of the zygotic cell would lead to the birth of a normal human female child?"),
  opts("Only one X chromosome", "One X and one Y chromosome", "Two X chromosome", "Only one Y chromosome"), ["C"],
  p("In human female", "2n = 46", "= 44 + XX"))

q(17, "Chemical Coordination and Integration",
  p("The 24 hour (diurnal) rhythm of our body such as the sleep-wake cycle is regulated by the hormone."),
  opts("Adrenaline", "Melatonin", "Calcitonin", "Prolactin"), ["B"],
  p("The 24 hour (diurnal) rhythm of our body such as the sleep wake cycle is regulated by melatonin"))

q(18, "Sexual Reproduction in Flowering Plants", p("Which one of the following pairs is <b>wrongly</b> matched while the remaining three are correct?"),
  opts("<i>Bryophyllum</i> &ndash; Leaf buds", "<i>Agave</i> &ndash; Bulbils", "<i>Penicillium</i> &ndash; Conidia",
       "Water hyacinth &ndash; Runner"), ["D"],
  p("Water hyacinth &ndash; Offset."))

q(19, "Plant Growth and Development", p("Function of companion cells is"),
  opts("Loading of sucrose into sieve elements by passive transport", "Loading of sucrose into sieve elements",
       "Providing energy to sieve elements for active transport", "Providing water to phloem"), ["B"],
  p("Companion cell maintains pressure gradient in sieves."))

at(5)

q(20, "Cell: The Unit of Life", p("Which one of the following is <b>not</b> considered as a part of the endomembrane system?"),
  opts("Vacuole", "Lysosome", "Golgi complex", "Peroxisome"), ["D"],
  p("Endomembrane system involves &ndash; Golgi, ER, vacuole and lysosome."))

q(21, "Photosynthesis in Higher Plants", p("In Kranz anatomy, the bundle sheath cells have"),
  opts("Thin walls, no intercellular spaces and several chloroplasts",
       "Thick walls, many intercellular spaces and few chloroplasts",
       "Thin walls, many intercellular spaces and no chloroplasts",
       "Thick walls, no intercellular spaces and large number of chloroplasts"), ["D"],
  p("Thin walls with few chloroplast is character of mesophyll cells in C<sub>4</sub> plants."))

q(22, "Morphology of Flowering Plants", p("Sweet potato is homologous to"),
  opts("Ginger", "Turnip", "Potato", "Colocasia"), ["B"],
  p("Turnip &ndash; Modified tap root for food storage.", "Sweet potato &ndash; Modified adventitious root for food storage."))

q(23, "Structural Organisation in Animals", p("Ureters act as urinogenital ducts in"),
  opts("Frog's both males and females", "Frog's males", "Human males", "Human females"), ["B"],
  p("Ureters act as urinogenital duct in male frog. In human beings urethra acts as male urinogenital duct."))

q(24, "Breathing and Exchange of Gases",
  p("Which one of the following is a possibility for most of us in regard to breathing, by making a <i>conscious effort</i>?"),
  opts("One can consciously breathe in and breathe out by moving the diaphragm alone, without moving the ribs at all",
       "The lungs can be made fully empty by forcefully breathing out all air from them",
       "One can breathe out air totally without oxygen",
       "One can breathe out air through eustachian tubes by closing both the nose and the mouth"), ["A"], None)

q(25, "Biotechnology: Principles and Processes",
  p("Read the following four statements (A-D) about certain mistakes in two of them",
    "(A) The first tranrgenic buffalo Rosie produced milk which was human alpha-lactalbumin enriched",
    "(B) Restriction enzymes are used in isolation of DNA from other macro-molecules",
    "(C) Downstream processing is one of the steps of R-DNA technology",
    "(D) Disarmed pathogen vectors are also used in transfer of R-DNA into the host",
    "Which are the two statements having mistakes?"),
  opts("Statements (A) and (C)", "Statements (A) and (B)", "Statements (B) and (C)", "Statements (C) and (D)"), ["B"],
  p("In statement A, the first transgenic cow was named as Rosie. In Statement B, Restriction endonucleases are used for cutting the DNA at specific points."))

q(26, "Biological Classification", p("The pathogen <i>Microsporum</i> responsible for ringworm disease in humans belongs to the same Kingdom of organisms as that of"),
  opts("<i>Rhizopus,</i> a mould", "<i>Ascaris,</i> a round worm", "<i>Taenia,</i> a tapeworm", "<i>Wuchereria,</i> a filarial worm"), ["A"],
  p("<i>Microsporum</i> which causes ringworm disease is a fungus."))

at(6)

q(27, "Biotechnology: Principles and Processes", p("Which one of the following techniques made it possible to genetically engineer living organisms?"),
  opts("Heavier isotope labelling", "Hybridization", "Recombinant DNA techniques", "X-ray diffraction"), ["C"], None)

q(28, "Biodiversity and Conservation", p("\"Good ozone\" is found in the"),
  opts("Stratosphere", "Ionosphere", "Mesorphere", "Troposphere"), ["A"],
  p("Tropospheric ozone is bad ozone."))

q(29, "Plant Growth and Development", p("Guttation is the result of"),
  opts("Osmosis", "Root pressure", "Diffusion", "Transpiration"), ["B"],
  p("Root pressure leads to both guttation and bleeding."))

q(30, "Biodiversity and Conservation", p("Biodiversity of a geographical region represents"),
  opts("Genetic diversity present in the dominant species of the region", "Species endemic to the region",
       "Endangered species found in the region", "The diversity in the organisms living in the region"), ["D"],
  p("Biodiversity represents the sum total of variations in all components of biosphere."))

paper.save()
