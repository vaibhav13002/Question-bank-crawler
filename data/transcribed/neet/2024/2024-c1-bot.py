"""NEET (UG) 2024, code R3, Biology: Botany (Q101 - Q150 as printed), from Vedantu's paper with answers and solutions.
Answers checked against the NTA final key (revised 26.07.2024), booklet code R3."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-c1-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List I", h2="List II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def plain(rows):
    return "<table><tbody>" + "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows) + "</tbody></table>"


ST = ["Both Statement I and Statement II are false", "Statement I is true but Statement II is false",
      "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"]

at(44)

q(101, "Molecular Basis of Inheritance",
  p("A transcription unit in DNA is defined primarily by the three regions in DNA and these are with respect to upstream and down stream end."),
  opts("Structural gene, Transposons, Operator gene", "Inductor, Repressor, Structural gene",
       "Promotor, Structural gene, Terminator", "Repressor, Operator gene, Structural gene"),
  ["C"],
  p("Transcription Unit consists of a promoter, structural gene and terminator. The promoter and terminator flank the structural gene in a transcription unit. The promoter is said to be located towards <b>5' -end (upstream)</b> of the structural gene (the reference is made with respect to the polarity of coding strand). The <b>terminator</b> is located <b>towards 3' -end (downstream)</b> of the coding strand and it usually defines the end of the process of transcription."))

q(102, "Sexual Reproduction in Flowering Plants",
  p("Identify the set of correct statements:",
    "A. The flowers of <i>Vallisneria</i> are colorful and produce nectar.",
    "B. The flowers of waterlily are not pollinated by water.",
    "C. In most of water pollinated species, the pollen grains are protected from wetting.",
    "D. Pollen grains of some hydrophytes are long and ribbon like.",
    "E. In some hydrophytes, the pollen grains are carried passively inside water.",
    "Choose the correct answer from the options given below:"),
  opts("A, B, C and D only", "A, C, D and E only", "B, C, D and E only", "C, D and E only"),
  ["C"],
  p("In Vallisneria, the female flower reach the surface of water by the long stalk and the male flowers or pollen grains are released on to the surface of water.",
    "Both wind and water pollinated flowers are <b>not very colourful and do not produce nectar</b>. In a majority of aquatic plants such as water hyacinth and <b>water lily</b>, the flowers emerge above the level of water and are <b>pollinated by insects or wind</b> as in most of the land plants.",
    "In most of the <b>water-pollinated</b> species, pollen grains are protected from wetting by a <b>mucilaginous covering</b>.",
    "Pollen grains in many such species are <b>long, ribbon like</b> and they are carried passively inside the water; some of them reach the stigma and achieve pollination."))

q(103, "Biomolecules",
  p("Lecithin, a small molecular weight organic compound found in living tissues, is an example of"),
  opts("Phospholipids", "Glycerides", "Carbohydrates", "Amino acids"),
  ["A"],
  p("Some lipids have phosphorus and a phosphorylated organic compound in them. These are phospholipids. They are found in cell membrane. <b>Lecithin</b> is one example.",
    img(103, 45, (140, 285, 525, 500), "structure of the phospholipid lecithin")))

at(45)

q(104, "Biodiversity and Conservation",
  p("These are regarded as major causes of biodiversity loss:",
    "A. Over exploitation", "B. Co-extinction", "C. Mutation", "D. Habitat loss and fragmentation", "E. Migration",
    "Choose the correct option:"),
  opts("A, B, C and D only", "A, B and E only", "A, B and D only", "A, C and D only"),
  ["C"],
  p("Causes of biodiversity losses: The accelerated rates of species extinctions that the world is facing now are largely due to human activities. There are four major causes:",
    "Habitat loss and fragmentation; Over-exploitation; Alien species invasions; Co-extinctions"))

q(105, "Microbes in Human Welfare",
  p("Match List I with List II.",
    table([("A. <i>Clostridium butylicum</i>", "I. Ethanol"), ("B. <i>Saccharomyces cerevisiae</i>", "II. Streptokinase"),
           ("C. <i>Trichoderma polysporum</i>", "III. Butyric acid"), ("D. <i>Streptococcus sp.</i>", "IV. Cyclosporin-A")]),
    "Choose the correct answer from the options given below."),
  opts("A-II, B-IV, C-III, D-I", "A-III, B-I, C-IV, D-II", "A-IV, B-I, C-III, D-II", "A-III, B-I, C-II, D-IV"),
  ["B"],
  p("<b>Clostridium butylicum</b> (a bacterium) of <b>butyric acid</b>. Yeast (Saccharomyces cerevisiae) is used for commercial production of ethanol.",
    "Another bioactive molecule, <b>cyclosporin A</b>, that is used as an immunosuppressive agent in organ-transplant patients, is produced by the fungus <b>Trichoderma polysporum</b>. <b>Streptokinase</b> produced by the bacterium Streptococcus and modified by genetic engineering is used as a 'clot buster' for removing clots from the blood vessels of patients who have undergone myocardial infarction leading to heart attack."))

at(46)

q(106, "Biological Classification",
  p("Match list I with list II.",
    table([("A. <i>Rhizopus</i>", "I. Mushroom"), ("B. <i>Ustilago</i>", "II. Smut fungus"),
           ("C. <i>Puccinia</i>", "III. Bread mould"), ("D. <i>Agaricus</i>", "IV. Rust fungus")]),
    "Choose the correct answer from the options given below."),
  opts("A-I, B-III, C-II, D-IV", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-II, D-I", "A-III, B-II, C-IV, D-I"),
  ["D"],
  p("<b>Rhizopus</b> (the <b>bread mould</b> mentioned earlier) and Albugo (the parasitic fungi on mustard).",
    "Some common members are <b>Agaricus (mushroom), Ustilago (smut) and Puccinia (rust fungus).</b>"))

q(107, "Molecular Basis of Inheritance",
  p("The lactose present in the growth medium of bacteria is transported to the cell by the action of:"),
  opts("Acetylase", "Permease", "Polymerase", "Beta-galactosidase"),
  ["B"],
  p("In the absence of a preferred carbon source such as glucose, if lactose is provided in the growth medium of the bacteria, <b>the lactose is transported into the cells through the action of permease</b>."))

q(108, "Biodiversity and Conservation",
  p("List of endangered species was released by"),
  opts("WWF", "FOAM", "IUCN", "GEAC"),
  ["C"],
  p("The <b>IUCN Red List</b> (2004) documents the extinction of 784 species (including 338 vertebrates, 359 invertebrates and 87 plants) in the last 500 years.",
    "Established in 1964, The International Union for Conservation of Nature's Red List of Threatened Species has evolved to become the world's most comprehensive information source on the global conservation status of animal, fungi and plant species."))

at(47)

q(109, "Photosynthesis in Higher Plants",
  p(r"How many molecules of ATP and NADPH are required for every molecule of \(\mathrm{CO_2}\) fixed in the Calvin cycle"),
  opts("2 molecules of ATP and 2 molecules of NADPH", "3 molecules of ATP and 3 molecules of NADPH",
       "3 molecules of ATP and 2 molecules of NADPH", "2 molecules of ATP and 3 molecules of NADPH"),
  ["C"],
  p(r"For every \(\mathrm{CO_2}\) molecule entering the Calvin cycle, <b>3 molecules of ATP and 2 of NADPH</b> are required."))

q(110, "Organisms and Populations",
  p(r"The equation of Verhulst-Pearl logistic growth is \(\frac{dN}{dt} = rN\left[\frac{K-N}{K}\right]\), From this equation, <i>K</i> indicates."),
  opts("Biotic potential", "Carrying capacity", "Population density", "Intrinsic rate of natural increase"),
  ["B"],
  p("A population growing in a habitat with limited resources show initially a lag phase, followed by phases of acceleration and deceleration and finally an asymptote, when the population density reaches the carrying capacity. A plot of N in relation to time (t) results in a sigmoid curve. This type of population growth is called Verhulst-Pearl Logistic Growth and is described by the following equation:",
    r"\[\frac{dN}{dt} = rN\left(\frac{K-N}{K}\right)\]",
    "Where, N = Population density at time t; r = Intrinsic rate of natural increase; K = Carrying Capacity"))

q(111, "Anatomy of Flowering Plants",
  p("Bulliform cells are responsible for"),
  opts("Protecting the plant from salt stress.", "Increased photosynthesis in monocots.",
       "Providing large spaces for storage of sugars.", "Inward curling of leaves in monocots."),
  ["D"],
  p("In grasses, certain adaxial epidermal cells along the veins modify themselves into large, empty, colourless cells. These are called bulliform cells. When the bulliform cells in the leaves have absorbed water and are turgid, the leaf surface is exposed. When they are flaccid due to water stress, they make the leaves curl inwards to minimise water loss. Bulliform cells are therefore responsible for inward curling of leaves in the monocots."))

q(112, "Biological Classification",
  p("Which one of the following is not a criterion for classification of fungi?"),
  opts("Mode of nutrition", "Mode of spore formation", "Fruiting body", "Morphology of mycelium"),
  ["A"],
  p("The morphology of the mycelium, mode of spore formation and fruiting bodies form the basis for the division of the kingdom into various classes.",
    "Mode of nutrition is not the criterion for classification of fungi."))

at(48)

q(113, "Biodiversity and Conservation",
  p("Tropical regions show greatest level of species richness because",
    "A. Tropical latitudes have remained relatively undisturbed for millions of years, hence more time was available for species diversification.",
    "B. Tropical environments are more seasonal.", "C. More solar energy is available in tropics",
    "D. Constant environments promote niche specialization.", "E. Tropical environments are constant and predictable.",
    "Choose the correct answer from the options given below:"),
  opts("A and B only", "A, B and E only", "A, B and D only", "A, C, D and E only"),
  ["D"],
  p("Tropical environments, unlike temperate ones, are less seasonal, relatively more constant and predictable."))

q(114, "Morphology of Flowering Plants",
  p("Which of the following is an example of actinomorphic flower?"),
  opts("<i>Cassia</i>", "<i>Pisum</i>", "<i>Sesbania</i>", "<i>Datura</i>"),
  ["D"],
  p("When a flower can be divided into two equal radial halves in any radial plane passing through the centre, it is said to be actinomorphic, e.g., mustard, datura, chilli."))

q(115, "Morphology of Flowering Plants",
  p("Identify the type of flowers based on the position of calyx, corolla and androccium with respect to the ovary from the given figures (a) and (b)",
    img(115, 48, (140, 1108, 462, 1310), "two flowers in longitudinal section, (a) and (b), showing the position of calyx, corolla and stamens relative to the ovary")),
  opts("(a) Hypogynous; (b) Epigynous", "(a) Perigynous; (b) Epigynous", "(a) Perigynous; (b) Perigynous",
       "(a) Epigynous; (b) Hypogynous"),
  ["C"],
  p("If gynoecium is situated in the centre and other parts of the flower are located on the rim of the thalamus almost at the same level, it is called perigynous. The ovary here is said to be half inferior, e.g., plum, rose, peach."),
  note="Option (d) is cut off in the source ('(a) Epigynous; (b)'); completed as '(b) Hypogynous'. The answer (c) matches the NTA key.")

at(49)

q(116, "Cell: The Unit of Life",
  p("Match list I with list II.",
    table([("A. Nucleolus", "I. Site of formation of glycolipid"), ("B. Centriole", "II. Organisation like the cartwheel"),
           ("C. Leucoplasts", "III. Site for active ribosomal RNA synthesis"), ("D. Golgi apparatus", "IV. For storing nutrients")]),
    "Choose the correct answer from the options given below."),
  opts("A-II, B-III, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-I, B-II, C-III, D-IV", "A-III, B-II, C-IV, D-I"),
  ["D"],
  p("- nucleolus is a site for active ribosomal RNA synthesis.",
    "- The centrioles in a centrosome lie perpendicular to each other in which each has an organisation like the cartwheel.",
    "- The leucoplasts are the colourless plastids of varied shapes and sizes with stored nutrients",
    "- Golgi apparatus is the important site of formation of glycoproteins and glycolipids."))

q(117, "Biotechnology: Principles and Processes",
  p("What is the fate of a piece of DNA carrying only gene of interest which is transferred into an alien organism?",
    "A. The piece of DNA would be able to multiply itself independently in the progeny cells of the organism.",
    "B. It may get integrated into the genome of the recipient.",
    "C. It may multiply and be inherited along with the host DNA.",
    "D. The alien piece of DNA is not an integral part of chromosome.",
    "E. It shows ability to replicate.",
    "Choose the correct answer from the options given below:"),
  opts("D and E only", "B and C only", "A and E only", "A and B only"),
  ["B"],
  p("It may get integrated into the genome of the recipient.", "It may multiply and be inherited along with the host DNA."))

q(118, "Biotechnology: Principles and Processes",
  p("Hind II always cuts DNA molecules at a particular point called recognition sequence and it consists of"),
  opts("6 bp", "4 bp", "10 bp", "8 bp"),
  ["A"],
  p("Recognition sequence of Hind II consists of 6 bp."))

at(50)

q(119, "Biomolecules",
  p("The cofactor of the enzyme carboxypeptidase is"),
  opts("Niacin", "Flavin", "Haem", "Zinc"),
  ["D"],
  p("Zinc is a cofactor for the proteolytic enzyme carboxypeptidase."))

q(120, "Photosynthesis in Higher Plants",
  p("Which of the following are required for the dark reaction of photosynthesis?",
    "A. Light", "B. Chlorophyll", r"C. \(\mathrm{CO_2}\)", "D. ATP", "E. NADPH",
    "Choose the correct answer from the options given below:"),
  opts("B, C and D only", "C, D and E only", "D and E only", "A, B and C only"),
  ["B"],
  p(r"The dark phase or biosynthetic phase of photosynthesis does not directly depend on the presence of light but is dependent on the products of the light reaction, i.e., ATP and NADPH, besides \(\mathrm{CO_2}\) and \(\mathrm{H_2O}\)."))

q(121, "Biodiversity and Conservation",
  p("The type of conservation in which the threatened species are taken out from their natural habitat and placed in special setting when they can be protected and given special care is called"),
  opts("Biodiversity conservation", "Semi-conservative method", "Sustainable development", "<i>in-situ</i> conservation"),
  ["A"],
  p("<i>Ex situ</i> Conservation &ndash; In this approach, threatened animals and plants are taken out from their natural habitat and placed in special setting where they can be protected and given special care."))

q(122, "Principles of Inheritance and Variation",
  p("Match list I with list II.",
    table([("A. Two or more alternative forms of a gene", "I. Back cross"),
           (r"B. Cross of \(\mathrm{F_1}\) progeny with homozygous recessive parent", "II. Ploidy"),
           (r"C. Cross of \(\mathrm{F_1}\) progeny with any of the parents.", "III. Allele"),
           ("D. Number of chromosome sets in plant.", "IV. Test cross")]),
    "Choose the correct answer from the options given below."),
  opts("A-II, B-I, C-III, D-IV", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV"),
  ["B"],
  p("Genes which code for a pair of contrasting traits are known as alleles, i.e., they are slightly different forms of the same gene.",
    "In a typical test cross an organism (pea plants here) showing a dominant phenotype (and whose genotype is to be determined) is crossed with the recessive parent instead of self-crossing.",
    r"Cross of \(\mathrm{F_1}\) progeny with any of the parents is called Back Cross.",
    "Ploidy is the number of sets of chromosomes in a cell or organism."))

at(51)

q(123, "Plant Growth and Development",
  p("Formation of interfascicular cambium from fully developed parenchyma cells is an example for"),
  opts("Redifferentiation", "Dedifferentiation", "Maturation", "Differentiation"),
  ["B"],
  p("The living differentiated cells, that by now have lost the capacity to divide can regain the capacity of division under certain conditions. This phenomenon is termed as dedifferentiation. For example, formation of meristems &ndash; interfascicular cambium and cork cambium from fully differentiated parenchyma cells."))

q(124, "Cell Cycle and Cell Division",
  p("Spindle fibres attach to kinetochores of chromosomes during"),
  opts("Metaphase", "Anaphase", "Telophase", "Prophase"),
  ["A"],
  p("At metaphase stage, metaphase chromosome is made up of two sister chromatids, which are held together by the centromere. Small disc-shaped structures at the surface of the centromeres are called kinetochores. These structures serve as the sites of attachment of spindle fibres (formed by the spindle fibres) to the chromosomes that are moved into position at the centre of the cell."))

q(125, "Principles of Inheritance and Variation",
  p("In a plant, black seed color (BB/Bb) is dominant, over white seed color (bb). In order to find out the genotype of the black seed plant, which of the following genotype will you cross it?"),
  opts("bb", "Bb", "BB/Bb", "BB"),
  ["A"],
  p(r"By simply looking at the phenotype of a dominant trait (BB/Bb), it is not possible to know the genotypic composition. That is, for example, whether a tall plant from \(\mathrm{F_1}\) or \(\mathrm{F_2}\) has BB or Bb composition, cannot be predicted. Therefore, to determine the genotype of a tall plant at \(\mathrm{F_2}\), Mendel crossed the tall plant from \(\mathrm{F_2}\) with a dwarf (bb) plant. This he called a test cross. In a typical test cross an organism (black seed color plants here) showing a dominant phenotype (and whose genotype is to be determined) is crossed with the recessive parent (bb) instead of self-crossing."))

at(52)

q(126, "Principles of Inheritance and Variation",
  p("A pink flowered Snapdragon plant was crossed with a red flowered Snapdragon plant. What type of phenotype/s is/are expected in the progeny?"),
  opts("Red flowered as well as pink flowered plants", "Only pink flowered plants",
       "Red, Pink as well as white flowered plants", "Only red flowered plants"),
  ["A"],
  p("The inheritance of flower colour in the dog flower (snapdragon or <i>Antirrhinum sp.</i>) is a good example to understand incomplete dominance. In a cross between true-breeding red-flowered (RR) and true breeding white-flowered plants (rr), the F1 (Rr) was pink. When the F1 was self-pollinated the F2 resulted in the following ratio 1 (RR) Red: 2 (Rr) Pink: 1 (rr) White.",
    "So in a cross between red and pink flowers, the phenotypes expected in the progeny will be 1 Red (RR): 1 Pink (Rr), only red and pink flowers will be obtained."))

q(127, "Biomolecules",
  p("Inhibition of Succinic dehydrogenase enzyme by malonate is a classical example of"),
  opts("Feedback inhibition", "Competitive inhibition", "Enzyme activation", "Cofactor inhibition"),
  ["B"],
  p("When the inhibitor closely resembles the substrate in its molecular structure and inhibits the activity of the enzyme, it is known as competitive inhibitor. Due to its close structural similarity with the substrate, the inhibitor competes with the substrate for the substrate binding site of the enzyme. Consequently, the substrate cannot bind and as a result, the enzyme action declines, e.g., inhibition of succinic dehydrogenase by malonate which closely resembles the substrate succinate in structure."))

q(128, "Biotechnology and its Applications",
  p("Given below are two statements:",
    "Statement I: Bt toxins are insect group specific and coded by a gene <i>cry</i> 1Ac.",
    "Statement II: Bt toxin exists as inactive protoxin in <i>B. thuringiensis</i>. However, after ingestion by the insect the inactive protoxin gets converted into active form due to acidic pH of the insect gut.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*ST), ["B"],
  p("Specific Bt toxin genes were isolated from <i>Bacillus thuringiensis</i> and incorporated into the several crop plants such as cotton. The choice of genes depends upon the crop and the targeted pest, as most Bt toxins are insect-group specific. The toxin is coded by a gene cryIAc named cry",
    "<i>Bacillus thuringiensis</i> forms protein crystals during a particular phase of their growth. These crystals contain a toxic insecticidal protein. Why does this toxin not kill the <i>Bacillus</i>? Actually, the Bt toxin protein exist as inactive protoxins but once an insect ingest the inactive toxin, it is converted into an active form of toxin due to the alkaline pH of the gut which solubilise the crystals."))

at(53)

q(129, "Anatomy of Flowering Plants",
  p("In the given figure, which component has thin outer walls and highly thickened inner walls?",
    img(129, 53, (143, 500, 467, 695), "a stoma with guard cells and neighbouring epidermal cells, parts labelled A, B, C and D")),
  opts("D", "A", "B", "C"),
  ["D"],
  p(img(129, 53, (143, 883, 545, 1038), "labelled stoma: epidermal cells, subsidiary cells, chloroplast, guard cells, stomatal aperture"),
    "The outer walls of guard cells (away from the stomatal pore) are thin and the inner walls (towards the stomatal pore) are highly thickened."))

q(130, "Principles of Inheritance and Variation",
  p("Which one of the following can be explained on the basis of Mendal's law of Dominance?",
    "A. Out of one pair of factors one is dominant and the other is recessive.",
    r"B. Alleles do not show any expression and both the character appear as such in \(\mathrm{F_2}\) generation.",
    "C. Factors occur in pairs in normal diploid plants.",
    "D. The discrete unit controlling a particular character is called factor.",
    "E. The expression of only one of the parental characters is found in a monohybrid cross.",
    "Choose the correct answer from the options given below:"),
  opts("A, C, D and E only", "B, C, and D only", "A, B, C, D and E", "A, B and C only"),
  ["A"],
  p("Law of Dominance",
    "(i) Characters are controlled by discrete units called factors.",
    "(ii) Factors occur in pairs.",
    "(iii) In a dissimilar pair of factors one member of the pair dominates (dominant) the other (recessive).",
    r"The law of dominance is used to explain the expression of only one of the parental characters in a monohybrid cross in the \(\mathrm{F_1}\) and the expression of both in the \(\mathrm{F_2}\). It also explains the proportion of 3:1 obtained at the \(\mathrm{F_2}\)"))

at(54)

q(131, "Morphology of Flowering Plants",
  p("Identify the part seed from the given figure which is destined to form root when the seed germinates.",
    img(131, 54, (143, 418, 323, 656), "longitudinal section of a monocot seed with parts labelled A, B, C and D")),
  opts("B", "C", "D", "A"),
  ["B"],
  p("In the labelled diagram of a monocotyledonous seed, A is the coleoptile, B the plumule, C the radicle and D the coleorhiza.",
    "The radicle (C) is destined to form root when the seed germinates"))

q(132, "Plant Growth and Development",
  p("Auxin is used by gardeners to prepare weed-free lawns. But no damage is caused to grass as auxin"),
  opts("promotes abscission of mature leaves only", "does not affect mature monocotyledon plants",
       "can help in cell division in grasses, to produce growth", "promotes apical dominance"),
  ["B"],
  p("Auxins are widely used as herbicides. 2, 4-D, widely used to kill dicotyledonous weeds, does not affect mature monocotyledonous plants. It is used to prepare weed-free lawns by gardeners."))

q(133, "Cell Cycle and Cell Division",
  p("Given below are two statements.",
    "Statement 1: Chromosomes become gradually visible under light microscope during leptotene stage.",
    "Statement 2: The beginning of diplotene stage is recognized by dissolution of synaptonemal complex.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts(*ST), ["D"],
  p("During leptotene stage the chromosomes become gradually visible under the light microscope",
    "The beginning of diplotene is recognised by the dissolution of the synaptonemal complex and the tendency of the recombined homologous chromosomes of the bivalents to separate from each other except at the sites of crossovers."))

at(55)

q(134, "Biotechnology and its Applications",
  p("The capacity to generate a whole plant from any cell of the plant is called"),
  opts("Micropropagation", "Differentiation", "Somatic hybridization", "Totipotency"),
  ["D"],
  p("It was learnt by scientists, during 1950s, that whole plants could be regenerated from explants, i.e., any part of a plant taken out and grown in a test tube, under sterile conditions in special nutrient media. This capacity to generate a whole plant from any cell/explant is called totipotency"))

q(135, "Anatomy of Flowering Plants",
  p("Given below are two statements.",
    "Statement 1: Parenchyma is living but collenchyma is dead tissue",
    "Statement 2: Gymnosperms lack xylem vessels but presence of xylem vessels is the characteristic of angiosperms.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts(*ST), ["C"],
  p("Both Parenchyma and Collenchyma are living simple permanent tissue, while sclerenchyma is a dead tissue.",
    "Phloem in Angiosperms is composed of sieve tube elements, companion cells. Gymnosperms have albuminous cells and sieve cells. They lack sieve tubes and companion cells."))

q(136, "Plant Growth and Development",
  p("Spraying sugarcane crop with which of the following plant growth regulators, increases the length of stem, thus, increasing the yield?"),
  opts("Gibberellin", "Cytokinin", "Abscisic acid", "Auxin"),
  ["A"],
  p("Sugarcane stores carbohydrate as sugar in their stems. Spraying sugarcane crop with gibberellins increases the length of the stem, thus increasing the yield by as much as 20 tonnes per acre"))

at(56)

q(137, "Photosynthesis in Higher Plants",
  p("Given below are two statements.",
    r"Statement 1: in \(\mathrm{C_3}\) plants, some \(\mathrm{O_2}\) binds to RuBisCO, hence \(\mathrm{CO_2}\) fixation is decreased.",
    r"Statement 2: In \(\mathrm{C_4}\) plants, mesophyll cells show very little photorespiration while bundle sheath cells do not show photorespiration.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts(*ST), ["B"],
  p(r"In \(\mathrm{C_3}\) plants some \(\mathrm{O_2}\) does bind to RuBisCO, and hence \(\mathrm{CO_2}\) fixation is decreased. Here the RuBP instead of being converted to 2 molecules of PGA binds with \(\mathrm{O_2}\) to form one molecule of phosphoglycerate and phosphoglycolate (2 Carbon) in a pathway called photorespiration.",
    r"In \(\mathrm{C_4}\) plants photorespiration does not occur. This is because they have a mechanism that increases the concentration of \(\mathrm{CO_2}\) at the enzyme site. This takes place when the \(\mathrm{C_4}\) acid from the mesophyll is broken down in the bundle sheath cells to release \(\mathrm{CO_2}\) &ndash; this results in increasing the intracellular concentration of \(\mathrm{CO_2}\). In turn, this ensures that the RuBisCO functions as a carboxylase minimising the oxygenase activity."))

q(138, "Biomolecules",
  p("Match list I with list II.",
    table([("A. GLUT-4", "I. Hormone"), ("B. Insulin", "II. Enzyme"), ("C. Trypsin", "III. Intercellular ground substance"),
           ("D. Collagen", "IV. Enables glucose transport into cells")]),
    "Choose the correct answer from the options given below."),
  opts("A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-IV, C-I, D-II", "A-IV, B-I, C-II, D-III"),
  ["D"],
  p("Some proteins and their functions:",
    table([("Collagen", "Intercellular ground substance"), ("Trypsin", "Enzyme"), ("Insulin", "Hormone"),
           ("Antibody", "Fights infectious agents"), ("Receptor", "Sensory reception (smell, taste, hormone, etc.)"),
           ("GLUT-4", "Enables glucose transport into cells")], "Protein", "Function")))

at(57)

q(139, "Plant Kingdom",
  p("Read the following statements and choose the set of correct statements:",
    "In the members of Phaeophyceae,",
    "A. Asexual reproduction occurs usually by biflagellate zoospores.",
    "B. Sexual reproduction is in oogamous method only.",
    "C. Stored food is in the form of carbohydrates which is either mannitol or laminarin.",
    "D. The major pigments found are chlorophyll a, c and carotenoids and xanthophyll.",
    "E. Vegetative cells have a cellulosic wall, usually covered on the outside by gelatinous coating of algin.",
    "Choose the correct answer from the options given below:"),
  opts("B, C, D and E only", "A, C, D and E only", "A, B, C and E only", "A, B, C and D only"),
  ["B"],
  p("A. Asexual reproduction in most Phaeophyceae (brown algae) is by biflagellate zoospores that are pear-shaped and have two unequal laterally attached flagella.",
    "B. Sexual reproduction may be isogamous, anisogamous or oogamous.",
    "C. Food is stored as complex carbohydrates, which may be in the form of laminarin or mannitol",
    "D. The members of phaeophyceae possess chlorophyll a, c, carotenoids and xanthophylls.",
    "E. The vegetative cells have a cellulosic wall usually covered on the outside by a gelatinous coating of algin"))

q(140, "Molecular Basis of Inheritance",
  p("Which of the following statements is correct regarding the process of replication in <i>E.coli</i> ?"),
  opts(r"The DNA dependent RNA polymerase catalyses polymerization in one direction, that is \(5' \rightarrow 3'\).",
       r"The DNA dependent DNA polymerase catalyses polymerization in \(5' \rightarrow 3'\) as well as \(3' \rightarrow 5'\) direction.",
       r"The DNA dependent DNA polymerase catalyses polymerization in \(5' \rightarrow 3'\) direction.",
       r"The DNA dependent DNA polymerase catalyses polymerization in one direction that is \(3' \rightarrow 5'\)."),
  ["C"],
  p("In living cells, such as E. coli, the process of replication requires a set of catalysts (enzymes). The main enzyme is referred to as DNA-dependent DNA polymerase, since it uses a DNA template to catalyse the polymerisation of deoxynucleotides.",
    r"The DNA-dependent DNA polymerases catalyse polymerisation only in one direction, that is \(5' \rightarrow 3'\)."))

q(141, "Respiration in Plants",
  p("Identify the step in tricarboxylic acid cycle, which does not involve oxidation of substrate."),
  opts(r"Succinic acid \(\rightarrow\) Malic acid", r"Succinyl-CoA \(\rightarrow\) Succinic acid",
       r"Isocitrate \(\rightarrow\) \(\alpha\)-ketoglutaric acid", r"Malic acid \(\rightarrow\) Oxaloacetic acid"),
  ["B"], None)

at(58)

q(142, "Biodiversity and Conservation",
  p("Match List I with List II.",
    table([("A. Robert May", "I. Species-Area relationship"), ("B. Alexander von Humboldt", "II. Long term ecosystem experiment using out door plots"),
           ("C. Paul Ehrlich", "III. Global species diversity at about 7 million"), ("D. David Tilman", "IV. Rivet popper hypothesis")]),
    "Choose the correct answer from the options given below."),
  opts("A-III, B-I, C-IV, D-II", "A-I, B-III, C-II, D-IV", "A-III, B-IV, C-II, D-I", "A-II, B-III, C-I, D-IV"),
  ["A"],
  p(plain([("Robert May", "Global species diversity at about 7 million"), ("Alexander von Humboldt", "Species-Area relationship"),
           ("Paul Ehrlich", "Rivet popper hypothesis"), ("David Tilman", "Long term ecosystem experiment using out door plots")])))

q(143, "Sexual Reproduction in Flowering Plants",
  p("Identify the correct description about given figure.",
    img(143, 58, (143, 816, 270, 1056), "an inflorescence bearing many flowers with long, well exposed stamens")),
  opts("Water pollinated flowers showing stamens with mucilaginous covering.", "Cleistogamous flowers showing Endogamy.",
       "Compact inflorescence showing complete autogamy", "Wind pollinated plant inflorescence showing flowers with well exposed stamens."),
  ["D"],
  p("Wind pollinated flower inflorescense showing flowers with well exposed stamens."))

q(144, "Ecosystem",
  p(r"In an ecosystem if the Net primary Productivity (NPP) of first trophic level is \(100x\,(\mathrm{kcal\,m^{-2}})\,\mathrm{yr^{-1}}\), what would be the GPP (Gross Primary Productivity) of the third trophic level of the same ecosystem?"),
  opts(r"\(x\,(\mathrm{kcal\,m^{-2}})\,\mathrm{yr^{-1}}\)", r"\(10x\,(\mathrm{kcal\,m^{-2}})\,\mathrm{yr^{-1}}\)",
       r"\(\frac{100x}{3x}\,(\mathrm{kcal\,m^{-2}})\,\mathrm{yr^{-1}}\)", r"\(\frac{x}{10}\,(\mathrm{kcal\,m^{-2}})\,\mathrm{yr^{-1}}\)"),
  ["B"],
  p(r"NPP at first trophic level would be the GPP for second trophic level. NPP at second trophic level would be GPP for third trophic level. Therefore. \(100x\ (\mathrm{kcal/m^2/yr})\) would be GPP at second trophic level and \(100x \times 10\%\ (\mathrm{kcal/m^2/yr})\) i.e., \(10x\ (\mathrm{kcal/m^2/yr})\) energy would be GPP at third trophic level."))

at(59)

q(145, "Morphology of Flowering Plants",
  p("Match List I with List II.",
    table([("A. Rose", "I. Twisted aestivation"), ("B. Pea", "II. Perigynous flower"), ("C. Cotton", "III. Drupe"),
           ("D. Mango", "IV. Marginal placentation")]),
    "Choose the correct answer from the options given below."),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-III, C-II, D-I", "A-II, B-III, C-IV, D-I", "A-II, B-IV, C-I, D-III"),
  ["D"],
  p(plain([("Rose", "Perigynous flower"), ("Pea", "Marginal placentation"), ("Cotton", "Twisted aestivation"), ("Mango", "Drupe")])))

q(146, "Morphology of Flowering Plants",
  p("Match List I with List II.",
    table([("A. Monoadelphous", "I. Citrus"), ("B. Diadelphous", "II. Pea"), ("C. Polyadelphous", "III. Lily"),
           ("D. Epiphyllous", "IV. China-rose")], "List I (Types of Stamens)", "List II (Example)"),
    "Choose the correct answer from the options given below."),
  opts("A-IV, B-I, C-II, D-III", "A-I, B-II, C-IV, D-III", "A-III, B-I, C-IV, D-II", "A-IV, B-II, C-I, D-III"),
  ["D"],
  p(plain([("A. Monoadelphous", "China-rose"), ("B. Diadelphous", "Pea"), ("C. Polyadelphous", "Citrus"),
           ("D. Epiphyllous", "Lily")])))

at(60)

q(147, "Biotechnology and its Applications",
  p("Which of the following are fused in somatic hybridization involving two varieties of plants?"),
  opts("Somatic embryos", "Protoplasts", "Pollens", "Callus"),
  ["B"],
  p("Isolated protoplasts from two different varieties of plants &ndash; each having a desirable character &ndash; can be fused to get hybrid protoplasts, which can be further grown to form a new plant. These hybrids are called somatic hybrids while the process is called somatic hybridisation."))

q(148, "Molecular Basis of Inheritance",
  p("Match List I with List II.",
    table([("A. Frederick Griffith", "I. Genetic code"), ("B. Francois Jacob &amp; Jacque Monod", "II. Semi-conservative mode of DNA replication"),
           ("C. Har Gobind Khorana", "III. Transformation"), ("D. Meselson &amp; Stahl.", "IV. <i>Lac</i> operon")]),
    "Choose the correct answer from the options given below."),
  opts("A-III, B-IV, C-I, D-II", "A-II, B-III, C-IV, D-I", "A-IV, B-I, C-II, D-III", "A-III, B-II, C-I, D-IV"),
  ["A"],
  p("In 1928, Frederick Griffith, in a series of experiments with Streptococcus pneumoniae (bacterium responsible for pneumonia), witnessed a miraculous transformation in the bacteria.",
    "The elucidation of the lac operon was also a result of a close association between a geneticist, Francois Jacob and a biochemist, Jacque Monod.",
    "Har Gobind Khorana - genetic code",
    "DNA replicates semiconservatively - Matthew Meselson and Franklin Stahl."))

q(149, "Cell: The Unit of Life",
  p("The DNA present in chloroplast is"),
  opts("Circular, double, stranded", "Linear, single stranded", "Circular, single stranded", "Linear, double stranded"),
  ["A"],
  p("The stroma of the chloroplast contains small, double stranded circular DNA molecules."))

q(150, "Respiration in Plants",
  p("Match List I with List II.",
    table([("A. Citric acid cycle", "I. Cytoplasm"), ("B. Glycolysis", "II. Mitochondrial matrix"),
           ("C. Electron transport system", "III. Intermembrane space of mitochondria"), ("D. Proton gradient", "IV. Inner mitochondrial membrane")]),
    "Choose the correct answer from the options given below."),
  opts("A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV"),
  ["A"],
  p(plain([("Citric acid cycle", "Mitochondrial matrix"), ("Glycolysis", "Cytoplasm"),
           ("Electron transport system", "Inner mitochondrial membrane"), ("Proton gradient", "Intermembrane space of mitochondria")])))

paper.save()
