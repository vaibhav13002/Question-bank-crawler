"""Re-AIPMT 2015 (25 Jul 2015), code D, Biology Q1 - Q45 as printed, from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-cre-bio1")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Principles of Inheritance and Variation", p("In his classic experiments on pea plants, Mendel did not use"),
  opts("Pod length", "Seed shape", "Flower position", "Seed colour"), ["A"],
  p("Pod length did not use by mendel for ihs experiment."))

q(2, "Molecular Basis of Inheritance", p("Which one of the following is not applicable to RNA?"),
  opts("5&#8217; phosphoryl and 3&#8217; hydroxyl ends", "Heterocyclic nitrogenous bases", "Chargaff&#8217;s rule",
       "Complementary base pairing"), ["C"], None)

q(3, "Sexual Reproduction in Flowering Plants", p("Male gametophyte in angiosperms produces:"),
  opts("Single sperm and a vegetative cell", "Single sperm and two vegetative cells", "Three sperms",
       "Two sperms and a vegetative cell"), ["D"],
  p("Male gametophyte in angiosperm is 3-celled containing 2 male gametes (sperms) an vegetative cell."))

q(4, "Cell: The Unit of Life", p("Which of the following are not membrane-bound?"),
  opts("Ribosomes", "Lysosomes", "Mesosomes", "Vacuoles"), ["A"], p("Ribosome is naked cell organelle."))

at(4)

q(5, "Biomolecules", p("The chitinous exoskeleton of arthropods is formed by the polymerisation of:"),
  opts("D- glucosamine", "N- acetyl glucosamine", "lipoglycans", "keratin sulphate and chondroitin sulphate"), ["B"], None)

q(6, "Morphology of Flowering Plants",
  p("Among china rose, mustard, brinjal, potato, guava, cucumber, onion and tulip, how many plants have superior ovary?"),
  opts("Six", "Three", "Four", "Five"), ["A"],
  p("China rose, mustard, brinjal, potato, onion and tulip&#8211; total six plants have superior ovary."))

q(7, "Structural Organisation in Animals", p("The function of the gap junction is to"),
  opts("facilitate communication between adjoining cells by connecting the cytoplasm for rapid transfer of ions, small molecules and some large molecules.",
       "separate two cells from each other", "stop substance from leaking across a tissue",
       "performing cementing to keep neighbouring cells together."), ["A"], None)

q(8, "Human Health and Disease", p("Which of the following immunoglobulins does constitute the largest percentage in human milk?"),
  opts("Ig M", "Ig A", "Ig G", "Ig D"), ["B"],
  p("Colostrum has high levels of IgA, which provide passive immunity to foetus."))

at(5)

q(9, "Neural Control and Coordination", p("In mammalian eye, the &#8216;fovea&#8217; is the center of the visual field, where:"),
  opts("the optic nerve leaves the eye.", "only rods are present.", "more rods than cones are found.",
       "high density of cones occur, but has no rods."), ["D"],
  p("Fovea is present at centre of macula lutea, whcih is centre of highest resolution has only cones."))

q(10, "Body Fluids and Circulation",
  p("Doctors use stethoscope to hear the sounds produced during each cardiac cycle. The second sound is heard when:"),
  opts("Ventricular walls vibrate due to gushing in of blood from atria",
       "Semilunar valves close down after the blood flows into vessels from ventricles",
       "AV node receives signal from SA node", "AV valves open up"), ["B"], None)

q(11, "Sexual Reproduction in Flowering Plants", p("Coconut water from a tender coconut is:"),
  opts("Free nuclear endosperm", "Innermost layers of the seed coat", "Degenerated nucellus", "Immature embryo"), ["A"], None)

at(6)

q(12, "Biotechnology: Principles and Processes", p("The cutting of DNA at specific locations became possible with the discovery of:"),
  opts("Probes", "Selectable markers", "Ligases", "Restriction enzymes"), ["D"],
  p("Restriction endomiclease enzyme cut the DNA at specific site"))

q(13, "Cell: The Unit of Life", p("Which of the following structures is not found in a prokaryotic cell?"),
  opts("Ribosome", "Mesosome", "Plasma membrane", "Nuclear envelope"), ["D"],
  p("Procaryotic celld does not contain distinct nucleus and nuclear membrane."))

q(14, "Cell Cycle and Cell Division", p("Arrange the following events of meiosis in correct sequence:",
    "(a) Crossing over", "(b) Synapsis", "(c) Terminalisation of chiasmata", "(d) Disappearance of nucleolus"),
  opts("(b), (a), (c), (d)", "(a), (b), (c), (d)", "(b), (c), (d), (a)", "(b), (a), (d), (c)"), ["A"],
  p("In prophase I of meiosis I, The correct sequence of events are",
    "b&#8211; synapsis in zygotene", "c&#8211; corssingover in pachytene in diakensis",
    "d&#8211; Disappearance of nucleolus in diakinesis"))

q(15, "Plant Growth and Development", p("A column of water within xylem vesels of tall trees does not break under its weight because of:"),
  opts("Tensile strength of water", "Lignification of xylem vessels", "Positive root pressure", "Dissolved sugars in water"),
  ["A"], None)

at(7)

q(16, "Biological Classification",
  p("The imperfect fungi which are decomposer of litter and help in minearl cycling belong to:"),
  opts("Basidiomycetes", "Phycomycetes", "Ascomycetes", "Deuteromycetes"), ["D"],
  p("The members of deuteromycetes do not show sexual reproduction therefore they are called fungi infercti."))

q(17, "Biological Classification", p("The structures that help some bacteria to attach to rocks and / or host tissues are:"),
  opts("Fimbriae", "Mesosomes", "Holdfast", "Rhizoids"), ["A"], None)

q(18, "Biotechnology: Principles and Processes", p("The DNA molecule to which the gene of interest is integrated for cloning is called:"),
  opts("Vector", "Template", "Carrier", "Transformer"), ["A"], None)

q(19, "Biological Classification", p("Pick up the wrong statement:"),
  opts("Protista have photosynthetic and heterotrophic modes of nutrition", "Some fungi are edible",
       "Nuclear membrane is present in Monera", "Cell wall is absent in Animalia"), ["C"], None)

q(20, "Animal Kingdom", p("Metagenesis refers to:"),
  opts("Alternation of generation between asexual and sexual phases of an organisms",
       "Occurrence of a drastic change in form during post-embryonic development",
       "Presence of a segmented body and parthenogenetic mode of reproduction", "Presence of different morphic forms"),
  ["A"], p("Metagenesis is alternation of generations found in cnidaria phylum eg. obelia."))

at(8)

q(21, "Human Reproduction", p("Which of the following events is not associated with ovulation in human female?"),
  opts("Full development of Graffian follicle", "Release of secondary oocyte", "LH surge", "Decrease in estradiol"), ["D"],
  p("At ovulation, LH surge occur due to hypersecretion of estrogen, which gives positive feed back to anterior pituitary for secretion of LH."))

q(22, "Locomotion and Movement", p("Which of the following joints would allow no movement?"),
  opts("Cartilaginous joint", "Synovial joint", "Ball and Socket joint", "Fibrous joint"), ["D"], None)

q(23, "Microbes in Human Welfare",
  p("Match the following list of microbes and their importance:",
    "<table><thead><tr><th>Microbe</th><th>Importance</th></tr></thead><tbody>"
    "<tr><td>(a) <i>Saccharomyces cerevisiae</i></td><td>(i) Production of immunosuppressive agents</td></tr>"
    "<tr><td>(b) <i>Monascus purpureus</i></td><td>(ii) Ripening of Swiss cheese</td></tr>"
    "<tr><td>(c) <i>Trichodemra polysporum</i></td><td>(iii) Commerical production of ethanol</td></tr>"
    "<tr><td>(d) <i>Propionibacterium sharmanii</i></td><td>(iv) Production of blood cholesterol lowering agents</td></tr>"
    "</tbody></table>"),
  opts("(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(iv), (b)-(ii), (c)-(i), (d)-(iii)",
       "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)"), ["D"], None)

at(9)

q(24, "Biodiversity and Conservation", p("The UN conference of Parties on climate change in the year 2012 was held at:"),
  opts("Doha", "Lima", "Warsaw", "Durban"), ["A"], None)

q(25, "Body Fluids and Circulation",
  p("If you suspect major deficiency of antibodies in a person, to which of the following would you look for confirmatory evidences?"),
  opts("Serum albumins", "Haemocytes", "Serum globulins", "Fibrinogin in plasma"), ["C"],
  p(r"Antibodies are \(\gamma\)-Globulin."))

q(26, "Biological Classification", p("Chromatophores take part in:"),
  opts("Growth", "Movement", "Respiration", "Photosynthesis"), ["D"],
  p("Chromatophores contain pigments and they are found in blue green algae for photosynthesis."))

q(27, "Biodiversity and Conservation", p("Acid rain is caused by increase in the atmospheric concentration of:"),
  opts(r"\(\mathrm{SO_3}\) and CO", r"\(\mathrm{CO_2}\) and CO", r"\(\mathrm{O_3}\) and dust", r"\(\mathrm{SO_2}\) and \(\mathrm{NO_2}\)"),
  ["D"], p(r"The main contribution in acid rain is 60-70 \(\mathrm{SO_2}\) and 20 &#8211; 30% \(\mathrm{NO_2}\)."))

q(28, "Ecosystem", p("During ecological succession:"),
  opts("the establishment of a new biotic community is very fast in its primary phase.",
       "the numbers and types of animals remain constant.",
       "the changes lead to a community that is in near equilibrium with the environment and is called pioneer community",
       "the gradual and predictable change in species composition occurs in a given area"), ["D"], None)

at(10)

q(29, "Photosynthesis in Higher Plants",
  p("The oxygen evolved during photosynthesis comes from water molecules. Which one of the following pairs of elements is involved in this reaction?"),
  opts("Manganese and Potassium", "Magnesium and Molybdenum", "Magnesium and Chlorine", "Manganese and Chlorine"), ["D"],
  p(r"photolysis of water is initiated by \(\mathrm{Mn^{++}}\) and \(\mathrm{Cl^-}\) ions."))

q(30, "Sexual Reproduction in Flowering Plants", p("Which of the following pairs is <b>not</b> correctly matched?",
    "<table><thead><tr><th></th><th>Mode of reproduction</th><th>Example</th></tr></thead><tbody>"
    "<tr><td>(1)</td><td>Rhizome</td><td>Banana</td></tr>"
    "<tr><td>(2)</td><td>Binary fission</td><td><i>Sargassum</i></td></tr>"
    "<tr><td>(3)</td><td>Conidia</td><td><i>Penicillium</i></td></tr>"
    "<tr><td>(4)</td><td>Offset</td><td>Water hyacinth</td></tr></tbody></table>"),
  opts("Rhizome - Banana", "Binary fission - <i>Sargassum</i>", "Conidia - <i>Penicillium</i>", "Offset - Water hyacinth"),
  ["B"], p("Binary fission is usually found in amoeba, Paramoecium, euglena."))

q(31, "Principles of Inheritance and Variation",
  p("In the following human pedigree, the filled symbols represent the affected individuals. Identify the type of given pedigree.",
    img(31, 10, (320, 955, 830, 1210), "a four-generation human pedigree chart with filled symbols for affected individuals")),
  opts("X- linked recessive", "Autosomal recessive", "X-linked dominant", "Autosomal dominant"), ["B"], None)

at(11)

q(32, "Body Fluids and Circulation", p("Which one of the following animals has two separate circulatory pathways?"),
  opts("Lizard", "Whale", "Shark", "Frog"), ["B"],
  p("Whale is a mammal and has 4 chambered heart with 2 atria &amp; 2 ventricles, oxygenated &amp; deoxygenated blood flow on separate sides."))

q(33, "Morphology of Flowering Plants", p("Flowers are unisexual in:"),
  opts("Cucumber", "China rose", "Onion", "Pea"), ["A"], None)

q(34, "Sexual Reproduction in Flowering Plants", p("Which one of the following fruits is parthenocarpic?"),
  opts("Apple", "Jackfruit", "Banana", "Brinjal"), ["C"], None)

q(35, "Principles of Inheritance and Variation", p("A pleiotropic gene:"),
  opts("is a gene evolved during Pliocene.", "controls a trait only in combination with another gene",
       "controls multiple traits in an individual.", "is expressed only in primitive plants"), ["C"], None)

q(36, "Locomotion and Movement", p("Which of the following is not a function of the skeletal system?"),
  opts("Storage of minerals", "Production of body heat", "Locomotion", "Production of erythrocytes"), ["B"], None)

at(12)

q(37, "Animal Kingdom",
  p("A jawless fish, which lays eggs in fresh water and whose ammocoetes larvae after metamorphosis return to the ocean is:"),
  opts("<i>Myxine</i>", "<i>Neomyxine</i>", "<i>Petromyzon</i>", "<i>Eptatretus</i>"), ["C"], None)

q(38, "Sexual Reproduction in Flowering Plants", p("Filiform apparatus is characteristic feature of:"),
  opts("Nucellar embryo", "Aleurone cell", "Synergids", "Generative cell"), ["C"], None)

q(39, "Anatomy of Flowering Plants",
  p("Read the different components from (a) to (d) in the list given below and tell the correct order of the components with reference to their arrangement from outer side to inner side in a woody dicot stem",
    "(a) Secondary cortex", "(b) Wood", "(c) Secondary phloem", "(d) Phellem", "The correct order is:"),
  opts("(a), (b), (d), (c)", "(d), (a), (c), (b)", "(d), (c), (a), (b)", "(c), (d), (b), (a)"), ["B"],
  p("The correct sequence from outerside towards inner side in a wood dicot stem is",
    "Phelluum &#8594; Secondary cortex &#8594; Secondary phloem &#8594; Wood", "(d) (a) (c) (b)"))

q(40, "Chemical Coordination and Integration", p("Which one of the following hormones is not involved in sugar metabolism?"),
  opts("Aldosterone", "Insulin", "Glucagon", "Cortisone"), ["A"],
  p(r"Aldosterone is secreted by adrenal cortex and is responible for regulation of \(\mathrm{Na^+}\) &amp; \(\mathrm{K^+}\) levels in body"))

at(13)

q(41, "Biotechnology and its Applications",
  p("Golden rice is a genetically modified crop plant where the incorporated gene is meant for biosynthesis of :"),
  opts("Vitamin C", "Omega 3", "Vitamin A", "Vitamin B"), ["C"], None)

q(42, "Biotechnology and its Applications", p("Outbreeding is an important strategy of animal husbandry because it :"),
  opts("is useful in producing purelines of animals.", "is useful in overcoming inbreeding depression.",
       "exposes harmful recessive genes that are eliminated by selection.", "helps in accumulation of superior genes."),
  ["B"], None)

q(43, "Principles of Inheritance and Variation", p("A gene showing codominance has:"),
  opts("alleles tightly linked on the same chromosome", "alleles that are recessive to each other",
       "both alleles independently expressed in the heterozygote", "one allele dominant on the other"), ["C"], None)

q(44, "Chemical Coordination and Integration",
  p("Which one of the following hormones though synthesised elsewhere is stored and released by the master gland ?"),
  opts("Luteinizing hormone", "Prolactin", "Melanocyte stimulating hormone", "Antidiuretic hormone"), ["D"],
  p("ADH and oxytocin are secreted by hypothalamus &amp; stored in posterior pituitary."))

q(45, "Biodiversity and Conservation", p("Increase in concentration of the toxicant at successive trophic levels is known as :"),
  opts("Biodeterioration", "Biotransformation", "Biogeochemical", "Biomagnification"), ["D"], None)

paper.save()
