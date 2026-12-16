"""NEET (UG) 2016 Phase 2 (24 Jul 2016), code BB, Biology upper half (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cbb-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column-I", h2="Column-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def codes(*rows):
    return opts(*["a-%s, b-%s, c-%s, d-%s" % r for r in rows])


at(41)

q(91, "Molecular Basis of Inheritance",
  p("A molecule that can act as a genetic material must fulfill the traits given, except"),
  opts("it should provide the scope for slow changes that are required for evolution",
       "it should be able to express itself in the form of 'Mendelian characters'",
       "it should be able to generate its replica",
       "it should be unstable structurally and chemically"),
  ["D"], "Genetic material should be stable (chemically) otherwise its expression will change leading to loss in several metabolic functions or inconsistency in expression.")

q(92, "Molecular Basis of Inheritance",
  p("DNA-dependent RNA polymerase catalyzes transcription on the strand of the DNA which is called the"),
  opts("antistrand", "template strand", "coding strand", "alpha strand"), ["B"],
  "The strand of DNA on which RNA Polymerase binds to perform transcription is called template strand.")

at(42)

q(93, "Biotechnology and its Applications",
  p("Interspecific hybridization is the mating of"),
  opts("more closely related individuals within same breed for 4-6 generations",
       "animals within same breed without having common ancestors",
       "two different related species",
       "superior males and females of different breeds"),
  ["C"], None)

q(94, "Human Health and Disease",
  p("Which of the following is correct regarding AIDS causative HIV?"),
  opts("HIV does not escape but attacks the acquired immune response.",
       "HIV is enveloped virus containing one molecule of single-stranded RNA and one molecule of reverse transcriptase.",
       "HIV is enveloped virus that contains two identical molecules of single-stranded RNA and two molecules of reverse transcriptase.",
       "HIV is unenveloped retrovirus."),
  ["A", "C"], "HIV attacks helper T cells and not try to hide from them.",
  note="Answer: Resonance paper and key accept both (1) and (3).")

at(43)

q(95, "Biotechnology and its Applications",
  p("Among the following edible fishes, which one is a marine fish having rich source of omega-3 fatty acids?"),
  opts("Mackerel", "Mystus", "Mangur", "Mrigala"), ["A"], None)

q(96, "Microbes in Human Welfare",
  p("Match Column-I with Column-II and select the correct option using the codes given below:",
    table([("a. Citric acid", "(i) Trichoderma"), ("b. Cyclosporin A", "(ii) Clostridium"),
           ("c. Statins", "(iii) Aspergillus"), ("d. Butyric", "(iv) Monascus")])),
  codes(("(iii)", "(iv)", "(i)", "(ii)"), ("(iii)", "(i)", "(ii)", "(iv)"),
        ("(iii)", "(i)", "(iv)", "(ii)"), ("(i)", "(iv)", "(ii)", "(iii)")),
  ["C"], None)

at(44)

q(97, "Biodiversity and Conservation",
  p("Biochemical Oxygen Demand (BOD) may not be good index for pollution for water bodies receiving effluents from"),
  opts("sugar industry", "domestic sewage", "dairy industry", "petroleum industry"), ["D"],
  "BOD is measure of Oxygen required by microbes to remove biodegradable chemicals")

q(98, "Organisms and Populations",
  p("The principle of competitive exclusion was stated by"),
  opts("Verhulst and Pearl", "C. Darwin", "G. F. Gause", "MacArthur"), ["C"], None)

q(99, "Biodiversity and Conservation",
  p("Which of the following National Parks is home to the famous musk deer or hangul?"),
  opts("Dachigam National Park, Jammu &amp; Kashmir", "Keibul Lamjao National Park, Manipur",
       "Bandhavgarh National Park, Madhya Pradesh", "Eaglenest Wildlife Sanctuary, Arunachal Pradesh"),
  ["A"], None)

at(45)

q(100, "Biodiversity and Conservation",
  p("A lake which is rich in organic waste may result in"),
  opts("mortality of fish due to lack of oxygen", "increased population of aquatic organisms due to minerals",
       "drying of the lake due to algal bloom", "increased population of fish due to lots of nutrients"),
  ["A"],
  "Lake with large amount of organic waste will increase BOD of water since microbes will use more Dissolved Oxygen to degrade organic matter")

q(101, "Biodiversity and Conservation",
  p("The highest DDT concentration in aquatic food chain shall occur in"),
  opts("eel", "phytoplankton", "seagull", "crab"), ["C"],
  "Bioamplification of nondegradable chemicals is seen as we move upwards in trophic level and thus in Sea gull (bird) level of DDT will be maximum.")

at(46)

q(102, "Human Health and Disease",
  p("Which of the following sets of diseases is caused by bacteria?"),
  opts("Herpes and influenza", "Cholera and tetanus", "Typhoid and smallpox", "Tetanus and mumps"), ["B"], None)

q(103, "The Living World",
  p("Match Column-I with Column-II for housefly classification and select the correct option using the codes given below:",
    table([("a. Family", "(i) Diptera"), ("b. Order", "(ii) Arthropoda"),
           ("c. Class", "(iii) Muscidae"), ("d. Phylum", "(iv) Insecta")])),
  codes(("(iv)", "(ii)", "(i)", "(iii)"), ("(iii)", "(i)", "(iv)", "(ii)"),
        ("(iii)", "(ii)", "(iv)", "(i)"), ("(iv)", "(iii)", "(ii)", "(i)")),
  ["B"], None)

at(47)

q(104, "Animal Kingdom",
  p("Choose the correct statement."),
  opts("All Pisces have gills covered by an operculum.", "All mammals are viviparous.",
       "All cyclostomes do not possess jaws and paired fins.", "All reptiles have a three-chambered heart."),
  ["C"], None)

q(105, "The Living World",
  p("Study the four statements (A - D) given below and select the two correct ones out of them :",
    "A. Definition of biological species was given by Ernst Mayr.",
    "B. Photoperiod does not affect reproduction in plants.",
    "C. Binomial nomenclature system was given by R. H. Whittaker.",
    "D. In unicellular organisms, reproduction is synonymous with growth.",
    "The two correct statements are"),
  opts("A and B", "B and C", "C and D", "A and D"), ["D"], None)

at(48)

q(106, "Structural Organisation in Animals",
  p("In male cockroaches, sperms are stored in which part of the reproductive system?"),
  opts("Vas deferens", "Seminal vesicles", "Mushroom glands", "Testes"), ["B"], None)

q(107, "Structural Organisation in Animals",
  p("Smooth muscles are"),
  opts("voluntary, spindle-shaped, uninucleate", "involuntary, fusiform, non-striated",
       "voluntary, multinucleate, cylindrical", "involuntary, cylindrical, striated"),
  ["B"], None)

q(108, "Respiration in Plants",
  p("Oxidative phosphorylation is"),
  opts("formation of ATP energy released from electrons removed during substrate oxidation",
       "formation of ATP by transfer of phosphate group from a substrate to ADP.",
       "oxidation of phosphate group in ATP", "addition of phosphate group to ATP"),
  ["A"],
  r"Oxidative phosphorylation occurs when \(\mathrm{NADH + H^+}\) or \(\mathrm{FADH_2}\) are oxidized and their electron enters in ETC creating proton gradient which finally produce ATP in F<sub>0</sub>-F<sub>1</sub> particle.")

at(49)

q(109, "Biomolecules",
  p("Which of the following is the least likely to be involved in stabilizing the three-dimensional folding of most proteins?"),
  opts("Ester bonds", "Hydrogen bonds", "Electrostatic interaction", "Hydrophobic interaction"), ["A"],
  "Ester bonds are formed in nucleic acids and lipids, but not proteins.")

q(110, "Biomolecules",
  p("Which of the following describes the given graph correctly?",
    img(110, 49, (320, 725, 820, 1065),
        "potential energy against reaction graph from substrate to product with two curves, a lower hump A and a higher hump B")),
  opts("Exothermic reaction with energy A in absence of enzyme and B in presence of enzyme",
       "Endothermic reaction with energy A in presence of enzyme and B in absence of enzyme",
       "Exothermic reaction with energy A in presence of enzyme and B in absence of enzyme",
       "Endothermic reaction with energy A in absence of enzyme and B in presence of enzyme."),
  ["C"], None)

at(50)

q(111, "Cell Cycle and Cell Division",
  p("When cell has stalled DNA replication fork, which checkpoint should be predominantly activated?"),
  opts("Both G<sub>2</sub>/M and M", "G<sub>1</sub>/S", "G<sub>2</sub>/M", "M"), ["C"],
  "G2/M check point ensures that DNA Replication is complete and no error is left.")

at(51)

q(112, "Cell Cycle and Cell Division",
  p("Match the stages of meiosis in Column-I to their characteristic features in Column-II and select the correct option using the codes given below :",
    table([("a. Pachytene", "(i) Pairing of homologous chromosomes"),
           ("b. Metaphase I", "(ii) Terminalization of chiasmata"),
           ("c. Diakinesis", "(iii) Crossing-over takes place"),
           ("d. Zygotene", "(iv) Chromosomes align at equatorial plate")])),
  codes(("(iv)", "(iii)", "(ii)", "(i)"), ("(iii)", "(iv)", "(ii)", "(i)"),
        ("(i)", "(iv)", "(ii)", "(iii)"), ("(ii)", "(iv)", "(iii)", "(i)")),
  ["B"], None)

q(113, "Structural Organisation in Animals",
  p("Which hormones do stimulate the production of pancreatic juice and bicarbonate?"),
  opts("Insulin and glucagon", "Angiotensin and epinephrine", "Gastrin and insulin", "Cholecystokinin and secretin"),
  ["D"],
  "Pancreatic juice rich in enzymes is secreted under influence of cholecystokinin, while pancreatic juice rich in bicarbonates is secreted under influence of secretin.")

at(52)

q(114, "Breathing and Exchange of Gases",
  p("The partial pressure of oxygen in the alveoli of the lungs is"),
  opts("less than that of carbon dioxide", "equal to that in the blood", "more than that in the blood",
       "less than that in the blood"),
  ["C"], "pO2 in Alveoli is 104, while in oxygenated blood, it is 95.")

q(115, "Neural Control and Coordination",
  p("Choose the correct statement."),
  opts("Receptors do not produce graded potentials.", "Nociceptors respond to changes in pressure.",
       "Meissner's corpuscles are thermoreceptors.",
       "Photoreceptors in the human eye are depolarized during darkness and become hyperpolarized in response to the light stimulus."),
  ["D"],
  "Photoreceptors in the human eye are depolarized during darkness and become hyperpolarized in response to the light stimulus.")

at(53)

q(116, "Chemical Coordination and Integration",
  p("Graves' disease is caused due to"),
  opts("hypersecretion of adrenal gland", "hyposecretion of thyroid gland", "hypersecretion of thyroid gland",
       "hyposecretion of adrenal gland"),
  ["C"], "Graves' disease is caused due to hypersecretion of thyroid gland")

q(117, "Locomotion and Movement",
  p("Name the ion responsible for unmasking of active sites for myosin for cross-bridge activity during muscle contraction."),
  opts("Potassium", "Calcium", "Magnesium", "Sodium"), ["B"],
  "Calcium ion is responsible for unmasking of active sites for myosin for cross-bridge activity during muscle contraction")

at(54)

q(118, "Body Fluids and Circulation",
  p("Name the blood cells, whose reduction in number can cause clotting disorder, leading to excessive loss of blood from the body."),
  opts("Thrombocytes", "Erythrocytes", "Leucocytes", "Neutrophils"), ["A"], "Thrombocytes")

q(119, "Chemical Coordination and Integration",
  p("Name a peptide hormone which acts mainly on hepatocytes, adipocytes and enhances cellular glucose uptake and utilization."),
  opts("Gastrin", "Insulin", "Glucagon", "Secretin"), ["B"],
  "Insulin is a peptide hormone which acts mainly on hepatocytes, adipocytes and enhances cellular glucose uptake and utilization.")

at(55)

q(120, "Locomotion and Movement",
  p("Osteoporosis, an age related disease of skeletal system, may occur due to"),
  opts("accumulation of uric acid leading to inflammation of joints",
       "immune disorder affecting neuromuscular junction leading to fatigue",
       r"high concentration of \(\mathrm{Ca^{++}}\) and \(\mathrm{Na^+}\)",
       "decreased level of estrogen"),
  ["D"], "Osteoporosis, an age related disease of skeletal system, may occur due to decreased level of estrogen")

q(121, "Body Fluids and Circulation",
  p("Serum differs from blood in"),
  opts("lacking antibodies", "lacking globulins", "lacking albumins", "lacking clotting factors"), ["D"],
  "Blood Plasma - clotting factors = Serum")

at(56)

q(122, "Breathing and Exchange of Gases",
  p("Lungs do not collapse between breaths and some air always remains in the lungs which can never be expelled because"),
  opts("pressure in the lungs is higher than the atmospheric pressure", "there is a negative pressure in the lungs",
       "there is a negative intrapleural pressure pulling at the lung walls",
       "there is a positive intrapleural pressure"),
  ["C"],
  "Lungs do not collapse between breaths and some air always remains in the lungs which can never be expelled because there is a negative intrapleural pressure pulling at the lung walls")

q(123, "Chemical Coordination and Integration",
  p("The posterior pituitary gland is not a 'true' endocrine gland because"),
  opts("it secretes enzymes", "it is provided with a duct", "it only stores and releases hormones",
       "it is under the regulation of hypothalamus"),
  ["C"], "The posterior pituitary gland is not a 'true' endocrine gland because it only stores and releases hormones")

at(57)

q(124, "Excretory Products and their Elimination",
  p("The part of nephron involved in active reabsorption of sodium is"),
  opts("descending limb of Henle's loop", "distal convoluted tubule", "proximal convoluted tubule", "Bowman's capsule"),
  ["C"], "The part of nephron involved in active reabsorption of sodium is proximal convoluted tubule")

q(125, "Reproductive Health",
  p("Which of the following is hormone releasing IUD?"),
  opts("Cu7", "LNG-20", "Multiload 375", "Lippes loop"), ["B"], "LNG-20 is hormone releasing IUD")

q(126, "Reproductive Health",
  p("Which of the following is incorrect regarding vasectomy?"),
  opts("Irreversible sterility", "No sperm occurs in seminal fluid", "No sperm occurs in epididymis",
       "Vasa deferentia is cut and tied"),
  ["C"], "No sperm occurs in epididymis")

at(58)

q(127, "Reproductive Health",
  p("Embryo with more than 16 blastomeres formed due to in vitro fertilization is transferred into"),
  opts("cervix", "uterus", "fallopian tube", "fimbriae"), ["B"],
  "Embryo with more than 16 blastomeres formed due to in vitro fertilization is transferred into uterus")

q(128, "Human Reproduction",
  p("Which of the following depicts the correct pathway of transport of sperms?"),
  opts("Efferent ductules &rarr; Rete testis &rarr; Vas deferens &rarr; Epididymis",
       "Rete testis &rarr; Efferent ductules &rarr; Epididymis &rarr; Vas deferens",
       "Rete testis &rarr; Epididymis &rarr; Efferent ductules &rarr; Vas deferens",
       "Rete testis &rarr; Vas deferens &rarr; Efferent ductules &rarr; Epididymis"),
  ["B"],
  "The correct pathway of transport of sperms is Rete testis &rarr; Efferent ductules &rarr; Epididymis &rarr; Vas deferens")

at(59)

q(129, "Human Reproduction",
  p("Match Column-I with Column-II and select the correct option using the codes given below :",
    table([("a. Mons pubis", "(i) Embryo formation"), ("b. Antrum", "(ii) Sperm"),
           ("c. Trophectoderm", "(iii) Female external genitalia"), ("d. Nebenkern", "(iv) Graafian follicle")])),
  codes(("(i)", "(iv)", "(iii)", "(ii)"), ("(iii)", "(iv)", "(ii)", "(i)"),
        ("(iii)", "(iv)", "(i)", "(ii)"), ("(iii)", "(i)", "(iv)", "(ii)")),
  ["C"],
  table([("a. Mons pubis", "Female external genitalia"), ("b. Antrum", "Graafian follicle"),
         ("c. Trophectoderm", "Embryo formation"), ("d. Nebenkern", "Sperm")]))

at(60)

q(130, "Human Reproduction",
  p("Several hormones like hCG, hPL, estrogen, progesterone are produced by"),
  opts("pituitary", "ovary", "placenta", "fallopian tube"), ["C"], None)

q(131, "Principles of Inheritance and Variation",
  p("If a colour-blind man marries a woman who is homozygous for normal colour vision, the probability of their son being colour-blind is"),
  opts("1", "0", "0.5", "0.75"), ["B"],
  r"Colour blind man \(X^cY\), normal homozygous woman \(XX\). Genotype of son: XY, normal vision. Son receives Y chromosome from father and X chromosome from mother.")

at(61)

q(132, "Evolution",
  p("Genetic drift operates in"),
  opts("slow reproductive population", "small isolated population", "large isolated population",
       "non-reproductive population"),
  ["B"], "Genetic drift operates in small isolated population")

q(133, "Evolution",
  p("In Hardy-Weinberg equation, the frequency of heterozygous individual is represented by"),
  opts(r"\(q^2\)", r"\(p^2\)", r"\(2pq\)", r"\(pq\)"), ["C"],
  r"In Hardy-Weinberg equation, the frequency of heterozygous individual is represented by \(2pq\)")

q(134, "Evolution",
  p("The chronological order of human evolution from early to the recent is"),
  opts("<i>Australopithecus</i> &rarr; <i>Homo habilis</i> &rarr; <i>Ramapithecus</i> &rarr; <i>Homo erectus</i>",
       "<i>Australopithecus</i> &rarr; <i>Ramapithecus</i> &rarr; <i>Homo habilis</i> &rarr; <i>Homo erectus</i>",
       "<i>Ramapithecus</i> &rarr; <i>Australopithecus</i> &rarr; <i>Homo habilis</i> &rarr; <i>Homo erectus</i>",
       "<i>Ramapithecus</i> &rarr; <i>Homo habilis</i> &rarr; <i>Australopithecus</i> &rarr; <i>Homo erectus</i>"),
  ["C"],
  "The chronological order of human evolution from early to the recent is <i>Ramapithecus</i> &rarr; <i>Australopithecus</i> &rarr; <i>Homo habilis</i> &rarr; <i>Homo erectus</i>")

at(62)

q(135, "Evolution",
  p("Which of the following is the correct sequence of events in the origin of life?",
    "I. Formation of protobionts", "II. Synthesis of organic monomers", "III. Synthesis of organic polymers",
    "IV. Formation of DNA-based genetic systems"),
  opts("II, III, IV, I", "II, III, IV", "I, III, II, IV", "II, III, I, IV"), ["D"],
  "The correct sequence of events in the origin of life is Synthesis of organic monomers &rarr; Synthesis of organic polymers &rarr; Formation of protobionts &rarr; Formation of DNA-based genetic systems")

paper.save()
