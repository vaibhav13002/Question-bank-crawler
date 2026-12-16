"""AIPMT 2011 Mains (15 May 2011), code C, Biology: Q31 - Q60 (upper half of Biology Q1-Q60), from easybiologyclass's solved paper (printed answers)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cmain-bio2")
q, img, at = paper.q, paper.img, paper.at

at(6)

q(31, "Cell Cycle and Cell Division", p("At metaphase, chromosomes are attached to the spindle fibres by their"),
  opts("Kinetochores", "Centromere", "Satellites", "Secondary constrictions"), ["A"],
  p("Kinetochore-site of attachment of spindles."))

q(32, "Microbes in Human Welfare",
  p("Which one of the following is a wrong matching of a microbe and its industrial product, while the remaining three are correct?"),
  opts("<i>Clostridium butylicum</i> - lactic acid", "<i>Aspergillus niger</i> - citric acid", "Yeast - statins",
       "<i>Acetobacter aceti</i> - acetic acid"), ["A"],
  p("<i>Clostridium butylicum</i>- Butyric acid."))

q(33, "Biotechnology and its Applications", p("Silencing of mRNA has been used in producing tranrgenic plants resistant to"),
  opts("White rusts", "Bacterial blights", "Bollworms", "Nematodes"), ["D"],
  p("Silencing of m-RNA has been used in producing transgenic plants resistant to nematoda, <i>Meloidegyne incognita</i>."))

q(34, "Animal Kingdom",
  p("Which one of the following statements is <b>totally wrong</b> about the occurrence of notochord while the other three are correct"),
  opts("It is absent throughtout life in humans from the very beginning", "It is present througout life in <i>Amphioxus</i>",
       "It is present only in larval tail in <i>Ascidians</i>", "It is replaced by a vertebral column in adult frog"), ["A"],
  p("Notochord is present in the embryonic development of all chordates but in vertebrates it is replaced by vertebral column."))

q(35, "Reproductive Health",
  p("The technique called gamete intrafallopian transfer (GIFT) is recommended for those females"),
  opts("Whose cervical canal is too narrow to allow passage for the sperms", "Who cannot provide suitable environment for fertilisation",
       "Who cannot produce an ovum", "Who cannot retain the foetus inside uterus"), ["C"],
  p("GIFT is gamete intrafallopian transfer. In this gametes are transferred into the fallopian tube of females."))

at(7)

q(36, "Human Health and Disease", p("Common cold is not cured by antibiotics because it is"),
  opts("Caused by a Gram-negative bacterium", "Not an infectious disease", "Caused by a virus", "Caused by a Gram-positive bacterium"),
  ["C"], p("Common cold is not cured by antibiotics because it is caused by virus. Viral diseases cannot be treated by antibiotics as they lack cell wall."))

q(37, "Human Health and Disease",
  p("Which one of the following options gives the <b>correct</b> matching of a disease with its causative organism and mode of infection"),
  opts("Disease: Elephantiasis; Causative organism: <i>Wuchereria bancrofti</i>; Mode of infection: With infected water and food",
       "Disease: Malaria; Causative organism: <i>Plasmodium vivax</i>; Mode of infection: Bite of male <i>Anopheles</i> mosquito",
       "Disease: Typhoid; Causative organism: <i>Salmonella typhi</i>; Mode of infection: With inspired air",
       "Disease: Pneumonia; Causative organism: <i>Streptococcus Pneumoniae</i>; Mode of infection: Droplet infection"),
  ["D"], None)

q(38, "Structural Organisation in Animals", p("Frogs differ from humans in possessing"),
  opts("Nucleated red blood cells", "Thyroid as well as parathyroid", "Paired cerebral hemispheres", "Hepatic portal system"), ["A"], None)

q(39, "Principles of Inheritance and Variation", p("Test cross in plants or in <i>Drosophila</i> involves crossing"),
  opts(r"The \(\mathrm{F_1}\) hybrid with a double recessive genotype", "Between two genotypes with dominant trait",
       "Between two genotypes with recessive trait", r"Between two \(\mathrm{F_1}\) hybrids"), ["A"],
  p(r"\(\mathrm{F_1}\) crossed with pure recessive parent, like Tt \(\times\) tt / TtRr \(\times\) ttrr"))

q(40, "Organisms and Populations", p("The logistic population growth is expressed by the equation"),
  opts(r"\(dN/dt = rN\)", r"\(dN/dt = rN\left(\frac{N-K}{N}\right)\)", r"\(dt/dN = Nr\left(\frac{K-N}{K}\right)\)",
       r"\(dN/dt = rN\left(\frac{K-N}{K}\right)\)"), ["D"],
  p(r"\(\frac{dN}{dt} = rN\) explains exponential growth."))

q(41, "Plant Kingdom",
  p(img(41, 7, (690, 540, 1010, 870), "a liverwort thallus (Marchantia) with an upright stalk bearing a disc at the top, labelled a, b, c and d"),
    "Examine the figure given below and select the right option giving all the four parts (a, b, c, d) correctly identified"),
  opts("A: Seta; B: Sporophyte; C: Protonema; D: Rhizoids", "A: Antheridiophore; B: Male thallus; C: Globule; D: Roots",
       "A: Archegoniophore; B: Female thallus; C: Gemma-cup; D: Rhizoids", "A: Archegoniophore; B: Female thallus; C: Bud; D: Foot"),
  ["C"], p("Female plant of <i>Marchantia</i> is given."))

q(42, "Human Reproduction",
  p("About which day in a normal human menstrual cycle does rapid secretion of LH (Popularly called LH-surge) normally occurs"),
  opts("5<sup>th</sup> day", "11<sup>th</sup> day", "14<sup>th</sup> day", "20<sup>th</sup> day"), ["C"], None)

q(43, "Molecular Basis of Inheritance", p("In history of bilogy, human genome project led to the development of?"),
  opts("Bioinformatics", "Biosystematics", "Biotechnology", "Biomonitoring"), ["A"],
  p("HGP was closely associated with the rapid development of a new area in biology called as bioinformatics."))

at(8)

q(44, "Structural Organisation in Animals", p("Which one of the following correctly represents the normal adult human dental formula?"),
  opts(r"\(\frac{2}{2},\frac{1}{1},\frac{2}{2},\frac{3}{3}\)", r"\(\frac{3}{3},\frac{1}{1},\frac{3}{3},\frac{3}{3}\)",
       r"\(\frac{3}{3},\frac{1}{1},\frac{3}{2},\frac{1}{1}\)", r"\(\frac{2}{2},\frac{1}{1},\frac{3}{2},\frac{3}{3}\)"), ["A"],
  p(r"Dental formula of adult human is \(\frac{2123}{2123}\)."))

q(45, "Locomotion and Movement", p("The type of muscles present in our"),
  opts("<i>Thigh</i> are striated and voluntary", "<i>Upper arm</i> are smooth muscle fibres fusiform in shape",
       "<i>Heart</i> are involuntary and unstriated smooth muscles", "<i>Intestine</i> are striated and involuntary"), ["A"],
  p("The type of muscles present in our thigh are striated/voluntary/skeletal."))

q(46, "Plant Growth and Development",
  p("Which one of the following is not an essential mineral element for plants while the remaining three are?"),
  opts("Cadmium", "Phosphorus", "Iron", "Manganese"), ["A"],
  p("Cadmium- non essential element, heavy metal causing itai-itai disease."))

q(47, "Plant Kingdom",
  p("Consider the following four statements whether they are correct or wrong?",
    "(A) The sporophyte in liverworts is more elaborate than that in mosses",
    "(B) <i>Salvinia</i> is heterosporous",
    "(C) The life-cycle in all seed bearing plants is diplontic",
    "(D) In <i>Pinus</i> male and female cones are borne on different trees",
    "The two <i>wrong</i> statements together are"),
  opts("Statements (B) and (C)", "Statements (A) and (B)", "Statements (A) and (C)", "Statements (A) and (D)"), ["D"],
  p("Sporophyte is more elaborate in mosses as compared to liverworts."))

q(48, "Structural Organisation in Animals",
  p("Consider the following four statements (A-D) related to the common from <i>Rana tigrina</i>, and select the correct option stating which ones are true (T) and which ones are false (F).",
    "<i>Statements:</i>",
    "(A) One dry land it would die due to lack of \\(\\mathrm{O_2}\\) if its mouth is forcibly kept closed for a few days.",
    "(B) It has four chambered heart.",
    "(C) On dry land it turns uricotelic from ureotelic.",
    "(D) Its life history is carried out in pond water.",
    "Options :"),
  opts("A: F; B: F; C: T; D: T", "A: F; B: T; C: T; D: F", "A: T; B: F; C: F; D: T", "A: T; B: T; C: F; D: F"), ["A"], None)

q(49, "Animal Kingdom",
  p(img(49, 8, (650, 670, 1110, 1115), "four animals: (a) a tapeworm, (b) a jellyfish, (c) an octopus, (d) a scorpion"),
    "The figure shows four animals (a), (b), (c) and (d). Select the correct answer with respect to a common characteristics of two of these animals."),
  opts("(a) and (d) have cnidoblasts for self-defence", "(c) and (d) have a true coelom",
       "(a) and (d) respire mainly through body wall", "(b) and (c) show radial symmetry"), ["B"], None)

q(50, "Sexual Reproduction in Flowering Plants", p("In angiosperms, functional megaspore develops into"),
  opts("Endosperm", "Pollen sac", "Embryo sac", "Ovule"), ["C"],
  p("Megaspore develops into female gametophyte (embryo sac) in angiosperms."))

at(9)

q(51, "The Living World", p("Which one of the following aspects is an exclusive characteristic of living things?"),
  opts("Perception of events happening in the environment and their memory", "Increase in mass by accumulation of material both on surface as well as internally",
       "Isolated metabolic reactions occur <i>in vitro</i>", "Increase in mass from inside only"), ["A"],
  p("Consciousness/irritability is most obvious complicated and technical character of living beings."))

q(52, "Anatomy of Flowering Plants", p("Some vascular bundles are described as open because these"),
  opts("Possess conjunctive tissue between xylem and phloem", "Are not surrounded by pericycle",
       "Are surrounded by pericycle but no endodermis", "Are capable of producing secondary xylem and phloem"), ["D"],
  p("Intrafascicular cambium is present between xylem and phloem in dicot stem bundles."))

q(53, "Biotechnology and its Applications",
  p("<i>Bacillus thuringiensis</i> forms protein crystals which contain insecticidal protein.", "This protein :"),
  opts("Is activated by acid pH of the foregut of the insect pest", "Does not kill the carrier bacterium which is itself resistant to this toxin",
       "Binds with epithelial cells of midgut of the insect pest ultimately killing it", "Is coded by several genes including the gene <i>cry</i>"),
  ["C"], p("Bt toxins can bind with the mid gut epithelium of the insect pest and create pores killing it."))

q(54, "Structural Organisation in Animals",
  p("One of the constituents of the pancreatic juice while poured into the duodenum in humans is"),
  opts("Trypsin", "Enterokinase", "Trypsinogen", "Chymotrypsin"), ["C"], None)

q(55, "Structural Organisation in Animals", p("Which one of the following structures in <i>Pheretima</i> is <i>correctly</i> matched with its function?"),
  opts("Setae-defence against predators", "Typhlosole - storage of extra nutrients", "Clitellum - secretes cocoon",
       "Gizzard - absorbs digested food"), ["C"], None)

q(56, "Ecosystem", p("Both, hydrarch and xerarch successions lead to"),
  opts("Highly dry conditions", "Excessive wet conditions", "Medium water conditions", "Xeric conditions"), ["C"],
  p("Both successional events leads to mesic climate."))

q(57, "Ecosystem", p("The breakdown of detritus into smaller particles by earthworm is a process called"),
  opts("Mineralisation", "Catabolism", "Humification", "Fragmentation"), ["D"],
  p("Others are performed by heterotrophic microbes."))

q(58, "Morphology of Flowering Plants", p("Which one of the following diagrams represnts the placentation in <i>Dianthus</i>?"),
  opts(img(58, 9, (690, 770, 770, 950), "a longitudinal section of an ovary with ovules along the margin"),
       img(58, 9, (915, 820, 1040, 935), "a transverse section of an ovary with ovules on the inner wall at the margins of several partitions"),
       img(58, 9, (690, 990, 800, 1080), "a transverse section of an ovary with many petal-shaped white areas around a centre"),
       img(58, 9, (915, 975, 1030, 1085), "a transverse section of an ovary with a ring of small round white ovules around a centre")),
  ["D"], p("Free central placentation."))

q(59, "Cell: The Unit of Life",
  p(img(59, 9, (680, 1262, 1050, 1445), "a mitochondrion cut open, with four parts labelled A, B, C and D", level=225),
    "The figure below shows the structure of a mitochondrion with its four parts labelled (A), (B), (C) and (D). Select the part correctly matched with its function."),
  opts("Part (C) : Cristae - possess single circular DNA molecule and ribosomes", "Part (A) : Matrix - major site for respiratory chain enzymes",
       "Part (D) : Outer membrane - gives rise to inner membrane by splitting", "Part (B) : Inner membrane - forms infoldings called cristae"),
  ["D"], p("Circular DNA and 70 S ribosomes are present in matrix."))

at(11)

q(60, "Organisms and Populations",
  p("Consider the following statement (A)-(D) each with one or two blanks.",
    "(A) Bears go into <u>&nbsp;(1)&nbsp;</u> during winter to <u>&nbsp;(2)&nbsp;</u> cold weather",
    "(B) A conical age pyramid with a broad base represents <u>&nbsp;(3)&nbsp;</u> human population",
    "(C) A wasp pollinating a fig flower is an example of <u>&nbsp;(4)&nbsp;</u>",
    "(D) An area with high levels of species richness is known as <u>&nbsp;(5)&nbsp;</u>",
    "Which one of the following options, gives the correct fill ups for the respective <b>blank numbers</b> from (1) to (5) in the statements?"),
  opts("(3) - expanding, (4) - commensalism, (5) - biodiversity park", "(1) - hibernation, (2) - escape, (3) - expanding, (5) - hot spot",
       "(3) - stable, (4) - commensalism, (5) - marsh", "(1) - aestivation, (2) - escape, (3) - stable, (4) - mutualism"), ["B"],
  p("Hibernation - winter sleep; triangular pyramid shows positive growth."))

paper.save()
