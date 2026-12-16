"""AIPMT 2010 Mains, code C, Biology (upper half): Q31 - Q60 as printed (Biology is Q1 - Q60 of the paper), from Easy Biology Class's solved paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cmain-bio2")
q, img, at = paper.q, paper.img, paper.at

at(6)

q(31, "Structural Organisation in Animals", p("Jaundice is a disorder of"),
  opts("Excretory system", "Skin and eyes", "Digestive system", "Circulatoy system"), ["C"],
  "Jaundice can be due to blockage/inflammation of bile duct.")

q(32, "Photosynthesis in Higher Plants", p("Kranz anatomy is one of the characteristics of the leaves of"),
  opts("Potato", "Wheat", "Sugarcane", "Mustard"), ["C"], "Sugarcane - C<sub>4</sub> plant")

at(7)

q(33, "Principles of Inheritance and Variation",
  p("In <i>Antirrhinum</i> two plants with pink flowers were hybridized. The F<sub>1</sub> plants produced red, pink and white flowers in the proportion of 1 red, 2 pink and 1 white. What could be the genotype of the two plants used for hybridization? Red flower colour is determined by <i>RR</i>, and white by <i>rr</i> genes."),
  opts("<i>rrrr</i>", "<i>RR</i>", "<i>Rr</i>", "<i>rr</i>"), ["C"],
  p("Parents (Pink) Rr &times; Rr (Pink). Gametes: R, r and R, r. F<sub>1</sub>: RR, Rr, Rr, rr = 1 Red : 2 Pink : 1 White."))

q(34, "Plant Growth and Development", p("Transport of food material in higher plants takes place through"),
  opts("Companion cells", "Transfusion tissue", "Tracheids", "Sieve elements"), ["D"],
  p("<b>Sieve elements</b> - Major transporting element of food.",
    "<b>Transfusion tissue</b> - In place of lateral veins in gymnosperm leaves."))

q(35, "Plant Kingdom", p("Which one of the following is monoecious?"),
  opts("<i>Marchantia</i>", "<i>Cycas</i>", "<i>Pinus</i>", "Date palm"), ["C"],
  p("Both male and female cones occur on the same plant in <i>Pinus</i>."))

q(36, "Principles of Inheritance and Variation",
  p("A cross in which an organism showing a dominant phenotype is crossed with the recessive parent in order to know its genotype is called :"),
  opts("Monohybrid cross", "Back cross", "Test cross", "Dihybrid cross"), ["C"],
  p("Back cross include cross of F<sub>1</sub> with any of the parents <i>i.e.,</i> (Tt &times; tt) or (Tt &times; TT)."))

q(37, "Biodiversity and Conservation", p("The Indian Rhinoceros is a natural inhabitant of which one of the Indian states?"),
  opts("Uttarakhand", "Uttar Pradesh", "Himachal Pradesh", "Assam"), ["D"],
  "Kaziranga National Park is famous for rhinoceros.")

q(38, "Photosynthesis in Higher Plants",
  p("Study the pathway given below :",
    img(38, 7, (630, 160, 1110, 610), "C4 pathway: atmospheric CO2 enters a mesophyll cell as HCO3-, combines with phosphoenolpyruvate to give C4 acid (A), which is transported to a bundle sheath cell, where reaction B releases CO2 for the Calvin cycle, and the C3 acid returns to the mesophyll cell to be converted by C back to phosphoenolpyruvate"
        ),
    "In which of the following options correct words for all the three blanks A, B and C are indicated?"),
  opts("A: Decarboxylation; B: Reduction; C: Regeneration", "A: Fixation; B: Transamination; C: Regeneration",
       "A: Fixation; B: Decarboxylation; C: Regeneration", "A: Carboxylation; B: Decarboxylation; C: Reduction"),
  ["C"], p("A - Fixation of CO<sub>2</sub> by PEPCO", "B - Decarboxylation", "C - Regeneration"))

q(39, "Biological Classification", p("Black (stem) rust of wheat is caused by :"),
  opts("<i>Alternaria solani</i>", "<i>Ustilago nuda</i>", "<i>Puccinia graminis</i>", "<i>Xanthomonas oryzae</i>"), ["C"],
  p("<i>Puccinia graminis tritici</i> - Black stem rust of wheat."))

q(40, "Human Reproduction", p("Secretions from which one of the following are rich in fructose, calcium and some enzymes?"),
  opts("Male accessory glands", "Liver", "Pancreas", "Salivary glands"), ["A"],
  "Male accessory glands include a pair of seminal vesicles, a prostate gland, and pair of bulbourethral glands. Their secretions is called as seminal plasma, which is rich in fructose, has calcium and some enzymes.")

at(8)

q(41, "Human Health and Disease",
  p("A person suffering from a disease caused by <i>Plasmodium</i>, experiences recurring chill and fever at the time when?"),
  opts("The sporozoites released from RBCs are being rapidly killed and broken down inside spleen",
       "The trophozoites reach maximum growth and give out certain toxins",
       "The parasite after its rapid multiplication inside RBCs ruptures them, releasing the stage to enter fresh RBCs",
       "The microgametocytes and megagametocytes are being destroyed by the WBCs"), ["C"],
  "In malaria chill and fever is due to the release of haemozoin, a toxic substance formed by breakdown of haemoglobin present in RBC. It will be released after the rupture of RBC, in erythrocytic schizogamy.")

q(42, "Principles of Inheritance and Variation",
  p("ABO blood grouping is controlled by gene I which has three alleles and show co-dominance. There are six genotypes. How many phenotypes in all are possible?"),
  opts("Six", "Three", "Four", "Five"), ["C"], "A, B, AB and O.")

q(43, "Biomolecules", p("Three of the following statements about enzymes are correct and one is wrong. Which one is wrong?"),
  opts("Enzymes require optimum pH for maximal activity",
       "Enzymes are denatured at high temperature but in certain exceptional organisms they are effective even at temperatures 80&deg;-90&deg;C",
       "Enzymes are highly specific", "Most enzymes are proteins but some are lipids"), ["D"],
  "Most enzymes are proteins but some are RNA enzymes.")

q(44, "Cell: The Unit of Life",
  p("An elaborate network of filamentous proteinaceous structures present in the cytoplasm which helps in the maintenance of cell shape is called :"),
  opts("Thylakoid", "Endoplasmic Reticulum", "Plasmalemma", "Cytoskeleton"), ["D"],
  "Cytoskeleton - Microtubule, Microfilament and Intermediate filaments.")

q(45, "Plant Kingdom",
  p("Examine the figures (A-D) given below and select the right option out of 1-4, in which all the four structures A, B, C and D are identified correctly",
    "<b>Structures :</b>",
    img(45, 8, (690, 180, 1050, 588), "four figures: A, a floating plant with a runner-like lateral shoot bearing roots; B, a liverwort thallus with a stalked branched structure; C, an embryo sac with labelled cell; D, a Chara branch with an oval structure"),
    "<b>Options :</b>"),
  opts("A: Rhizome; B: Sporangiophore; C: Polar cell; D: Globule",
       "A: Runner; B: Archegoniophore; C: Synergid; D: Antheridium",
       "A: Offset; B: Antheridiophore; C: Antipodals; D: Oogonium",
       "A: Sucker; B: Seta; C: Megaspore mother cell; D: Gemma cup"), ["C"],
  p("A - Offset of <i>Eichhornia</i>", "B - Antheridiophore of <i>Marchantia</i>", "C - Antipodals",
    "D - Oogonium (Nucule) of <i>Chara</i>"))

q(46, "Plant Growth and Development", p("Root development is promoted by"),
  opts("Abscisic acid", "Auxin", "Gibberellin", "Ethylene"), ["D"],
  "Root development and root hair formation C<sub>2</sub>H<sub>4</sub>.",
  status="NEEDS_REVIEW",
  note="Printed answer is (4) Ethylene (per its solution); auxin (2) is also a standard answer for promoting roots, so the key is open to doubt.")

q(47, "Morphology of Flowering Plants",
  p("Consider the following four statements A, B, C and D and select the right option for two <b>correct</b> statements.",
    "<b>Statements</b>",
    "(A) In vexillary aestivation, the large posterior petal is called - <i>standard</i>, two lateral ones are <i>wings</i> and two small anterior petals are termed <i>keel</i>",
    "(B) The floral formula for Liliaceae is<br>&oplus; &#9892; P<sub>3+3</sub> A<sub>3+3</sub> + <u>G</u><sub>3</sub>",
    "(C) In pea flower the stamens are monadelphous",
    "(D) The floral formula for Solanaceae is<br>&oplus; &#9892; K<sub>(3)</sub> C<sub>(3)</sub> A<sub>(4)</sub> + <u>G</u><sub>(2)</sub>",
    "The correct statements are"),
  opts("(A) and (C)", "(A) and (B)", "(B) and (C)", "(C) and (D)"), ["B"], "Pea-Diadelphous.")

at(9)

q(48, "Biological Classification",
  p("Given below is the diagram of a bacteriophage. In which one of the options all the four parts A, B, C and D are correct?",
    img(48, 9, (110, 640, 500, 1070), "bacteriophage with A the polyhedral top part, B the long tubular part, C the structure between them and D the leg-like fibres"),
    "<b>Options :</b>"),
  opts("A: Tail fibres; B: Head; C: Sheath; D: Collar", "A: Sheath; B: Collar; C: Head; D: Tail fibres",
       "A: Head; B: Sheath; C: Collar; D: Tail fibres", "A: Collar; B: Tail fibres; C: Head; D: Sheath"), ["C"],
  p("A - Head", "B - Sheath", "C - Collar", "D - Tail fibre"))

q(49, "Biotechnology: Principles and Processes",
  p("In genetic engineering, a DNA segment (gene) of interest, is transferred to the host cell through a vector. Consider the following four agents (A-D) in this regard and select the correct option about which one or more of these can be used as a vector/ vectors",
    "<b>Statements</b>", "(A) A bacterium", "(B) Plasmid", "(C) Plasmodium", "(D) Bacteriophage", "<b>Options :</b>"),
  opts("(A), (B) and (D) only", "(A) only", "(A) and (C) only", "(B) and (D) only"), ["D"],
  "Plasmids and bacteriophages are used as vectors in genetic engineering.")

q(50, "Human Health and Disease", p("Which one of the following can <b>not</b> be used for preparation of vaccines against plague?"),
  opts("Formalin-inactivated suspensions of virulent bacteria", "Avirulent live bacteria",
       "Synthetic capsular polysaccharide material", "Heat-killed suspensions of virulent bacteria"), ["C"],
  p("Synthetic capsular polysaccharide vaccines are available for treatment of pneumonia caused by <i>Streptococcus pneumoniae</i>, <i>Hemophilus influenza</i> and for meningtidis caused by <i>Neisseria meningitids</i>.",
    "They are not available for plague."))

q(51, "Principles of Inheritance and Variation",
  p("The fruit fly <i>Drosophila melanogaster</i> was found to be very suitable for experimental verification of chromosomal theory of inheritance by Morgan and his colleagues because :"),
  opts("It reproduces parthenogenetically", "A single mating produces two young flies",
       "Smaller female is easily recognisable from larger male", "It completes life cycle in about two weeks"), ["D"],
  "Female is larger. Many offsprings are produced from single mating.")

at(10)

q(52, "Molecular Basis of Inheritance", p("The <i>lac</i> operon consists of"),
  opts("Four regulatory genes only", "One regulatory gene and three structural genes",
       "Two regulatory genes and two structural genes", "Three regulatory genes and three structural genes"), ["B"],
  "Regulatory gene - 'i', structural genes - z, y, a")

q(53, "Animal Kingdom", p("Crocodile and penguin are similar to Whale and Dogfish in which one of the following features?"),
  opts("Possess a solid single stranded central nervous system", "Lay eggs and guard them till they hatch",
       "Possess bony skeleton.", "Have gill slits at some stage"), ["D"],
  "Crocodile, Penguin, Whale and Dogfish all are chordates. So, all have gill slits at some stage of development.")

q(54, "Neural Control and Coordination", p("Select the answer with <i>correct</i> matching of the structure, its location and function"),
  opts("Eustachian tube: Anterior part of internal ear; equalizes air pressure on either sides of tympanic membrane",
       "Cerebellum: Mid brain; controls respiration and gastric secretions",
       "Hypothalamus: Fore brain; controls body temperature, urge for eating and drinking",
       "Blind spot: Near the place where optic nerve leaves the eye; rods and cones are present but inactive here"), ["C"],
  "Hypothalamus is the floor of diencephalon which is the part of fore brain. It has thermoregulatory centre, hunger and thirst centre.")

q(55, "Biological Classification",
  p("Select the correct combination of the statements (<i>a-d</i>) regarding the <i>characteristics</i> of certain organisms",
    "(a) Methanogens are Archaebacteria which produce methane in marshy areas",
    "(b) <i>Nostoc</i> is a filamentous blue-green alga which fixes atmospheric nitrogen",
    "(c) Chemosynthetic autotrophic bacteria synthesize cellulose from glucose",
    "(d) Mycoplasma lack a cell wall and can survive without oxygen",
    "The correct statement are"),
  opts("(b), (c)", "(a), (b), (c)", "(b), (c), (d)", "(a), (b), (d)"), ["D"],
  "Chemosynthetic autotrophs oxidize inorganic substances to produce energy and helps cycling of minerals.")

q(56, "Locomotion and Movement", p("Which one of the following is the <i>correct</i> description of a certain part of a normal human skeleton?"),
  opts("Parietal bone and the temporal bone of the skull are joined by fibrous joint",
       "First vertebra is axis which articulates with the occipital condyles",
       "The 9<sup>th</sup> and 10<sup>th</sup> pairs of ribs are called the floating ribs",
       "Glenoid cavity is a depression to which the thigh bone articulates"), ["A"],
  "Immovable/fixed/fibrous joint are present between the skull bones. So, between parietal bone and the temporal bone of the skull are joined by fibrous joint.")

q(57, "Sexual Reproduction in Flowering Plants", p("Vegetative propagation is <i>Pistia</i> occurs by"),
  opts("Stolen", "Offset", "Runner", "Sucker"), ["B"], p("<i>Lemna, Pistia, Eichhornia</i> - Offset"))

q(58, "Anatomy of Flowering Plants",
  p("Given below is the diagram of a stomatal apparatus. In which of the following all the four parts labelled as A, B, C and D are correctly identified?",
    img(58, 10, (770, 970, 960, 1125), "stomatal apparatus with four labelled parts A (outermost), B, C (inner centre) and D (innermost)")),
  opts("A: Subsidiary cell; B: Epidermal cell; C: Guard cell; D: Stomatal aperture",
       "A: Guard cell; B: Stomatal aperture; C: Subsidiary cell; D: Epidermal cell",
       "A: Epidermal cell; B: Guard cell; C: Stomatal aperture; D: Subsidiary cell",
       "A: Epidermal cell; B: Subsidiary cell; C: Stomatal aperture; D: Guard cell"), ["D"],
  "A-Epidermal cell, B-Subsidiary cell, C-Stomatal aperture, D-Guard cell")

at(12)

q(59, "Ecosystem", p("Which of the following representations shows the pyramid of numbers in a forest ecosystem?",
    img(59, 12, (115, 120, 500, 435), "four pyramid diagrams A, B, C and D: A inverted pyramid, B upright pyramid, C spindle-shaped with upright top and inverted bottom, D mixed")),
  opts("D", "A", "B", "C"), ["C"], "Pyramid of number is inverted in single tree ecosystem only.")

q(60, "Molecular Basis of Inheritance", p("The 3&prime;-5&prime; phosphodiester linkages inside a polynucleotide chain serve to join"),
  opts("One DNA strand with the other DNA strand", "One nucleoside with another nucleoside",
       "One nucleotide with another nucleotide", "One nitrogenous base with pentose sugar"), ["C"],
  "3&prime;-5&prime; phosphodiester bond is formed between carbon 3 of one nucleotide and carbon 5 of the other nucleotide.")

paper.save()
