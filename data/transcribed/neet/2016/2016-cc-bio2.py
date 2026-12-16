"""NEET 2016 Phase 1 (AIPMT), code C, Biology (Part A, Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cc-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, *heads):
    out = "<table><thead><tr>" + "".join("<th>%s</th>" % h for h in heads) + "</tr></thead><tbody>"
    for r in rows:
        out += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return out + "</tbody></table>"


at(17)

q(46, "Photosynthesis in Higher Plants", p("In a chloroplast the highest number of protons are found in :"),
  opts("Antennae complex", "Stroma", "Lumen of thylakoids", "Inter membrane space"), ["C"], None)

q(47, "Molecular Basis of Inheritance",
  p("Which of the following is not required for any of the techniques of DNA fingerprinting available at present?"),
  opts("DNA -DNA hybridization", "Polymerase chain reaction", "Zinc finger analysis", "Restriction enzymes"), ["C"], None)

q(48, "Microbes in Human Welfare",
  p("The primitive prokaryotes responsible for the production of biogas from the dung of ruminant animals, include the :"),
  opts("Eubacteria", "Halophiles", "Thermoacidophiles", "Methanogens"), ["D"], None)

q(49, "Animal Kingdom", p("Which of the following features is not present in <i>Periplaneta americana</i>?"),
  opts("Metamerically segmented body", "Schizocoelom as body cavity",
       "Indeterminate and radial cleavage during embryonic development",
       "Exoskeleton composed of N-acetylglucosamine"),
  ["C"], "<i>Periplaneta americana</i> shows indeterminate and spiral cleavage")

at(18)

q(50, "Biotechnology and its Applications",
  p("A system of rotating crops with legume or grass pasture to improve soil structure and fertility is called :"),
  opts("Shifting agriculture", "Ley farming", "Contour farming", "Strip farming"), ["B"], None,
  note="Syllabus: crop rotation and ley farming (not in the NEET 2026 syllabus)")

q(51, "Microbes in Human Welfare", p("Which of the following is wrongly matched in the given table?",
  table([("(1)", "<i>Clostridium butylicum</i>", "Lipase", "removal of oil stains"),
         ("(2)", "<i>Trichoderma polysporum</i>", "Cyclosporin A", "immunosuppressive drug"),
         ("(3)", "<i>Monascus purpureus</i>", "Statins", "lowering of blood cholesterol"),
         ("(4)", "<i>Streptococcus</i>", "Streptokinase", "removal of clot from blood vessel")],
        "", "Microbe", "Product", "Application")),
  opts("(1)", "(2)", "(3)", "(4)"), ["A"], None)

at(19)

q(52, "Excretory Products and their Elimination", p("In mammals, which blood vessel would normally carry largest amount of urea?"),
  opts("Hepatic Portal Vein", "Renal Vein", "Dorsal Aorta", "Hepatic Vein"), ["D"],
  "Urea/Ornithine cycle takes place in liver so the vein leaving liver possesses maximum urea which is hepatic vein")

q(53, "Principles of Inheritance and Variation",
  p("Pick out the correct statements :", "(a) Haemophilia is a sex-linked recessive disease.",
    "(b) Down's syndrome is due to aneuploidy.", "(c) Phenylketonuria is an autosomal recessive gene disorder.",
    "(d) Sickle cell anaemia is an X-linked recessive gene disorder."),
  opts("(a), (b) and (c) are correct.", "(a) and (d) are correct.", "(b) and (d) are correct.",
       "(a), (c) and (d) are correct."),
  ["A"], "Sickle cell anemia is an autosomal codominant disorder")

at(20)

q(54, "Structural Organisation in Animals",
  p("Which of the following guards the opening of hepatopancreatic duct into the duodenum?"),
  opts("Sphincter of Oddi", "Semilunar valve", "Ileocaecal valve", "Pyloric sphincter"), ["A"], None)

q(55, "Cell: The Unit of Life", p("Microtubules are the constituents of :"),
  opts("Centrosome, Nucleosome and Centrioles", "Cilia, Flagella and Peroxisomes",
       "Spindle fibres, Centrioles and Cilia", "Centrioles, Spindle fibres and Chromatin"), ["C"], None)

at(21)

q(56, "Sexual Reproduction in Flowering Plants", p("The coconut water from tender coconut represents :"),
  opts("Free nuclear endosperm", "Endocarp", "Fleshy mesocarp", "Free nuclear proembryo"), ["A"],
  "In tender coconut, edible part is liquid endosperm that represents free nuclear endosperm")

q(57, "Morphology of Flowering Plants", p("Tricarpellary, syncarpous gynoecium is found in flowers of :"),
  opts("Poaceae", "Liliaceae", "Solanaceae", "Fabaceae"), ["B"], None)

q(58, "Morphology of Flowering Plants", p("Which of the following is <b>not</b> a stem modification?"),
  opts("Flattened structures of <i>Opuntia</i>", "Pitcher of <i>Nepenthes</i>", "Thorns of citrus", "Tendrils of cucumber"),
  ["B"], "Pitcher of nepenthes is modification of leaf")

at(22)

q(59, "Biotechnology: Principles and Processes", p("The taq polymerase enzyme is obtained from :"),
  opts("<i>Pseudomonas putida</i>", "<i>Thermus aquaticus</i>", "<i>Thiobacillus ferroxidans</i>", "<i>Bacillus subtilis</i>"),
  ["B"], None)

q(60, "Morphology of Flowering Plants",
  p("Stems modified into flat green organs performing the functions of leaves are known as :"),
  opts("Scales", "Cladodes", "Phyllodes", "Phylloclades"), ["D"], None)

q(61, "Human Health and Disease",
  p("In higher vertebrates, the immune system can distinguish self-cells and non-self, If this property is lost due to genetic abnormality and it attacks self-cells, then it leads to :"),
  opts("Active immunity", "Allergic response", "Graft rejection", "Auto-immune disease"), ["D"],
  "If self &amp; non-self recognization power is lost than immune cells can attack our own body cells and cause auto immune disease")

at(23)

q(62, "The Living World",
  p("Nomenclature is governed by certain universal rules. Which one of the following is contrary to the rules of nomenclature."),
  opts("When written by hand, the names are to be underlined", "Biological names can be written in any language",
       "The first word in a biological name represents the genus name, and the second is a specific epithet",
       "The names are written in Latin and are italicised"), ["B"], None)

q(63, "Plant Kingdom", p("In bryophytes and pteridophytes, transport of male gametes requires :"),
  opts("Water", "Wind", "Insects", "Birds"), ["A"], None)

q(64, "Reproductive Health", p("In context of Amniocentesis, which of the following statement is incorrect ?"),
  opts("It can be used for detection of Cleft palate.", "It is usually done when a woman is between 14 -16 weeks pregnant.",
       "It is used for prenatal sex determination.", "It can be used for detection of Down syndrome."), ["A"],
  "Cleft palate is a structural defect and cannot be determined by amniocentesis.")

at(24)

q(65, "Structural Organisation in Animals", p("In the stomach, gastric acid is secreted by the :"),
  opts("acidic cells", "gastrin secreting cells", "parietal cells", "peptic cells"), ["C"],
  "gastric acid is HCl secreted by parietal or oxyntic cells.")

q(66, "Cell Cycle and Cell Division", p("Spindle fibres attach on to :"),
  opts("Kinetosome of the chromosome", "Telomere of the chromosome", "Kinetochore of the chromosome",
       "Centromere of the chromosome"), ["C"],
  "kinetochore of chromosome facilitates the attachment of spindle fibre (chromosomal fibre) and pole")

at(25)

q(67, "Biodiversity and Conservation", p("Which is the National Aquatic Animal of India?"),
  opts("Sea- horse", "Gangetic shark", "River dolphin", "Blue whale"), ["C"], None)

q(68, "Cell: The Unit of Life", p("Which one of the following cell organelles is enclosed by a single membrane?"),
  opts("Nuclei", "Mitochondria", "Chloroplasts", "Lysosomes"), ["D"],
  "Except Lysosome, all three are bounded by double membrane",
  note="Answer: the paper prints (3), the answer key gives (4); (4) is correct because lysosomes are the only single-membrane organelle listed (nuclei, mitochondria and chloroplasts have double membranes), as the printed solution itself says.")

q(69, "Biomolecules", p("The two polypeptides of human insulin are linked together by :"),
  opts("Disulphide bridges", "Hydrogen bonds", "Phosphodiester bond", "Covalent bond"), ["A"], None)

at(26)

q(70, "Plant Growth and Development", p("In which of the following, all three are macronutrients ?"),
  opts("Nitrogen, nickel, phosphorus", "boron, zinc, manganese.", "Iron, copper, molybdepum",
       "Molybdenum, magnesium, manganese"), ["A"], "No answer is correct",
  status="NEEDS_REVIEW",
  note="Source answer is (1) or bonus; its solution says no answer is correct (nickel is a micronutrient, so no option is wholly macronutrients). Printed answer (1) kept; the question likely needs to be a bonus.")

q(71, "Biological Classification", p("Which of the following statements is wrong for viroids?"),
  opts("Their RNA is of high molecular weight", "They lack a protein coat", "They are smaller than viruses",
       "They cause infections"), ["A"], "In viroid, RNA is of low molecular weight")

q(72, "Evolution", p("Analogous structures are a result of :"),
  opts("Stabilizing selection", "Divergent evolution", "Convergent evolution", "Shared ancestry"), ["C"], None)

at(27)

q(73, "Human Reproduction", p("Select the incorrect statement :"),
  opts("LH triggers secretion of androgens from the Leydig cells",
       "FSH stimulates the sertoli cells which help in spermiogenesis", "LH triggers ovulation in ovary.",
       "LH and FSH decrease gradually during the follicular phase"), ["D"],
  "LH and FSH both increase during follicular phase.")

q(74, "Animal Kingdom", p("Which one of the following characteristics is not shared by birds and mammals ?"),
  opts("Warm blooded nature", "Ossified endoskeleton", "Breathing using lungs", "Viviparity"), ["D"],
  "birds are oviparous while mammals are oviparous(prototherians) and viviparous(metatherians and eutherians).")

q(75, "Sexual Reproduction in Flowering Plants", p("Which of the following statements is not correct?"),
  opts("Some reptiles have also been reported as pollinators in some plant species.",
       "Pollen grains of many species can germinate on the stigma of a flower, but only one pollen tube of the same species grows into the style.",
       "Insects that consume pollen or nectar without bringing about pollination are called pollen/ nectar robbers.",
       "Pollen germination and pollen tube growth are regulated by chemical components of pollen interacting with those of the pistil"),
  ["B"], None)

at(28)

q(76, "Sexual Reproduction in Flowering Plants", p("Seed formation without fertilization in flowering plants involves the process of :"),
  opts("Apomixis", "Sporulation", "Budding", "Somatic hybridization"), ["A"], None)

q(77, "Reproductive Health", p("Which of the following approaches does not give the defined action of contraceptive?",
  table([("(1)", "Vasectomy", "prevents spermatogenesis"), ("(2)", "Barrier methods", "prevent fertilization"),
         ("(3)", "Intra uterine devices", "increase phagocytosis of sperms, suppress sperm motility and fertilizing capacity of sperms"),
         ("(4)", "Hormonal Contraceptives", "Prevent/retard entry of sperms, prevent ovulation and fertilization")],
        "", "Approach", "Action")),
  opts("(1)", "(2)", "(3)", "(4)"), ["A"], "vasectomy causes sterilization by preventing transfer of sperms into semen")

at(29)

q(78, "Chemical Coordination and Integration", p("The amino acid Tryptophan is the precursor for the synthesis of :"),
  opts("Cortisol and Cortisone", "Melatonin and Serotonin", "Thyroxine and Triiodothyronine", "Estrogen and Progesterone"),
  ["B"], None)

at(30)

q(79, "Biodiversity and Conservation", p("A river with an inflow of domestic sewage rich in organic waste may result in :"),
  opts("Death of fish due to lack of oxygen.", "Drying of the river very soon due to algal bloom.",
       "Increased population of aquatic food web organisms.", "An increased production of fish due to biodegradable nutrients"),
  ["A"], None)

q(80, "Organisms and Populations", p("Gause's principle of competitive exclusion states that :"),
  opts("Larger organisms exclude smaller ones through competition.",
       "More abundant species will exclude the less abundant species through competition.",
       "Competition for the same resources excludes species having different food preferences.",
       "No two species can occupy the same niche indefinitely for the same limiting resources."), ["D"], None)

q(81, "Breathing and Exchange of Gases", p("Asthma may be attributed to :"),
  opts("accumulation of fluid in the lungs", "bacterial infection of the lungs",
       "allergic reaction of the mast cells in the lungs", "inflammation of the trachea"), ["C", "D"],
  "asthma is an allergic disease caused by allergens and characterized by inflammation of tracheobronchial tree.",
  note="Resonance's key gives 3 or 4; both accepted.")

at(31)

q(82, "Morphology of Flowering Plants", p("The standard petal of a papilionaceous corolla is also called"),
  opts("Corona", "Carina", "Pappus", "Vexillum"), ["D"], None)

q(83, "Biotechnology: Principles and Processes", p("Which of the following is a restriction endonuclease?"),
  opts("RNase", "Hind II", "Protease", "DNase I"), ["B"], None)

at(32)

q(84, "Locomotion and Movement", p("It is much easier for a small animal to run uphill than for a large animal, because :"),
  opts("The efficiency of muscles in large animals is less than in the small animals.",
       "It is easier to carry a small body weight.", "Smaller animals have a higher metabolic rate.",
       "Small animals have a lower O<sub>2</sub> requirement."), ["C"],
  "smaller animals have higher BMR related with sustained energy production and delayed muscle fatigue")

q(85, "Evolution", p("Following are the two statements regarding the origin of life :",
  "(a) The earliest organisms that appeared on the earth were non-green and presumably anaerobes.",
  "(b) The first autotrophic organisms were the chemoautotrophs that never released oxygen.",
  "Of the above statements which one of the following options is correct ?"),
  opts("Both (a) and (b) are false.", "(a) is correct but (b) is false.", "(b) is correct but (a) is false.",
       "Both (a) and (b) are correct."), ["D"],
  "First originated organism was prokaryote chemoheterotroph and oxygen was not available on earth at that time so it must be anaerobic too. Even the first autotroph was dependent on chemicals so oxygen is not released")

at(33)

q(86, "Cell Cycle and Cell Division",
  p("A cell at telophase stage is observed by a student in a plant brought from the field. He tells his teacher that this cell is not like other cells at telophase stage. There is no formation of cell plate and thus the cell is containing more number of chromosomes as compared to other dividing cells. This would result in"),
  opts("Polyteny", "Aneuploidy", "Polyploidy", "Somaclonal variation"), ["C"], None)

at(34)

q(87, "Biodiversity and Conservation", p("Depletion of which gas in the atmosphere can lead to an increased incidence of skin cancers :"),
  opts("Methane", "Nitrous oxide", "Ozone", "Ammonia"), ["C"], None)

q(88, "Biodiversity and Conservation", p("Joint Forest Management Concept was introduced in India during :"),
  opts("1990s", "1960s", "1970s", "1980s"), ["D"], None)

q(89, "Molecular Basis of Inheritance", p("Which one of the following is the starter codon?"),
  opts("UAG", "AUG", "UGA", "UAA"), ["B"], None)

q(90, "Ecosystem", p("The term ecosystem was coined by :"),
  opts("E. Warming", "E.P.Odum", "A.G. Tansley", "E. Haeckel"), ["C"], None)

paper.save()
