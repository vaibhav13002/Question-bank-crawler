"""NEET (UG) 2023 Manipur re-exam (6 Jun 2023), code C4, Biology: Botany (Q101 - Q150 as printed), from Resonance's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmanipur-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


ST = ["Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
      "Both Statement I and Statement II are correct", "Both Statement I and Statement II are incorrect"]
CH = "Choose the correct answer from the options given below:"

at(3)

q(101, "Biomolecules",
  p("Match List-I with List-II.",
    table([("(A) Protein", "(I) C = C double bonds"), ("(B) Unsaturated fatty acid", "(II) Phosphodiester bond"),
           ("(C) Nucleic acid", "(III) Glycosidic bonds"), ("(D) Polysaccharide", "(IV) Peptide bonds")]), CH),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(I), (B)-(IV), (C)-(III), (D)-(II)"),
  ["C"], None,
  note="Printed option (3) reads (B)-(III), which cannot be right; the matching is A-IV, B-I, C-II, D-III, so (B)-(I) is a typo in the source and option (3) is the intended answer.")

q(102, "Ecosystem",
  p("Match List-I with List-II.",
    table([("(A) Hydrarch succession", "(I) Gradual change in the species composition"),
           ("(B) Xerarch succession", "(II) Faster and climax reached quickly"),
           ("(C) Ecological succession", "(III) Lichens to mesic conditions"),
           ("(D) Secondary succession", "(IV) Phytoplankton to mesic conditions")]), CH),
  opts("(A)-(IV), (B)-(II), (C)-(III), (D)-(I)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(I), (B)-(IV), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"),
  ["D"], None)

q(103, "Morphology of Flowering Plants", p("In calotropis, aestivation is :"),
  opts("Valvate", "Vexillary", "Imbricate", "Twisted"), ["A"], None)

q(104, "Photosynthesis in Higher Plants",
  p("Match List-I with List-II.",
    table([("(A) Chlorophyll a", "(I) Yellow to yellow orange"), ("(B) Chlorophyll b", "(II) Yellow green"),
           ("(C) Xanthophyll", "(III) Blue green"), ("(D) Carotenoid", "(IV) Yellow")]),
    "Choose the correct answer from the options given below:"),
  opts("(A)-III, (B)-II, (C)-IV, (D)-I", "(A)-III, (B)-I, (C)-IV, (D)-II",
       "(A)-II, (B)-III, (C)-I, (D)-IV", "(A)-IV, (B)-III, (C)-II, (D)-I"), ["A"], None)

at(4)

q(105, "Biodiversity and Conservation",
  p("Nitrates and phosphates flowing from agricultural farms into water bodies are a significant cause of:"),
  opts("Eutrophication", "Humification", "Mineralisation", "Stratification"), ["A"], None)

q(106, "Principles of Inheritance and Variation",
  p("Match List-I with List-II.",
    table([("(A) Monohybrid Cross", "(I) 1 : 1"), ("(B) Dihybrid Cross", "(II) 1 : 2 : 1"),
           ("(C) Incomplete dominance", "(III) 3 : 1"), ("(D) Test Cross", "(IV) 9 : 3 : 3 : 1")],
          "List-I (Type of cross)", "List-II (Phenotypic ratio)"), CH),
  opts("(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(II), (B)-(IV), (C)-(III), (D)-(I)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"), ["A"], None)

q(107, "Respiration in Plants", p("How many times decarboxylation occurs during each TCA cycle?"),
  opts("Thrice", "Many", "Once", "Twice"), ["D"], None)

q(108, "Cell Cycle and Cell Division", p("The dissolution of synaptonemal complex occurs during"),
  opts("Pachytene", "Diplotene", "Diakinesis", "Leptotene"), ["B"], None)

q(109, "Plant Growth and Development",
  p("Identify the correct statements regarding Mass flow hypothesis.",
    "(A) Mass flow is faster than diffusion.",
    "(B) Mass flow is the result of pressure difference between the end points.",
    "(C) Different substances involved in mass flow move at different paces.",
    "(D) Mass flow can result through either a positive or a negative hydrostatic pressure gradient.",
    "Choose the correct answer from the options given below:"),
  opts("(A), (C), (D) only", "(B), (C), (D) only", "(A), (B), (C) only", "(A), (B), (D) only"), ["D"], None)

q(110, "Cell Cycle and Cell Division",
  p("Doubling of the number of chromosomes can be achieved by disrupting mitotic cell division soon after"),
  opts("Anaphase", "Telophase", "Prophase", "Metaphase"), ["A"], None)

at(5)

q(111, "Photosynthesis in Higher Plants",
  p("<b>Statement I:</b> RuBisCO is the most abundant enzyme in the world.",
    "<b>Statement II:</b> Photorespiration does not occur in C<sub>4</sub> plants.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(*ST), ["C"], None)

q(112, "Biodiversity and Conservation",
  p("In 'rivet popper hypothesis', Paul Ehrlich compared the rivets in an airplane to"),
  opts("species within a genus", "genetic diversity", "ecosystem", "genera within a family"), ["A"], None)

q(113, "Morphology of Flowering Plants",
  p("In a pea flower, five petals are arranged in a specialized manner with one posterior, two lateral and two anterior. "
    "These are named as ____ and ____ respectively."),
  opts("Keel, Wings and Standard", "Vexillum, Keel and Standard", "Keel, Standard and Carina", "Standard, Wings and Keel"),
  ["D"], None)

q(114, "Sexual Reproduction in Flowering Plants",
  p("In which of the following sets of families, the pollen grains are viable for months?"),
  opts("Solanaceae, Poaceae and Liliaceae", "Brassicaceae, Liliaceae and Poaceae", "Rosaceae, Liliaceae and Poaceae",
       "Leguminosae, Solanaceae and Rosaceae"), ["D"], None)

q(115, "Sexual Reproduction in Flowering Plants",
  p("Transfer of pollen grains from anther to stigma of another flower of same plant is known as:"),
  opts("Geitonogamy", "Xenogamy", "Autogamy", "Cleistogamy"), ["A"], None)

q(116, "Plant Growth and Development",
  p("The phenomenon which is influenced by auxin and also played a major role in its discovery:"),
  opts("Phototropism", "Root initiation", "Gravitropism", "Apical Dominance"), ["A"], None)

q(117, "Anatomy of Flowering Plants",
  p("A transverse section of a plant part showed polyarch, radial and exarch xylem, with endodermis and pericycle. "
    "The plant part is identified as :"),
  opts("Monocot root", "Dicot root", "Dicot stem", "Monocot stem"), ["A"], None)

at(6)

q(118, "Biodiversity and Conservation",
  p("What will happen if fresh water lake gets contaminated by addition of polluted water with high BOD?"),
  opts("Amount of dissolved oxygen in the lake will decrease", "The lake will remain unaffected",
       "Number of submerged aquatic plants in the lake will increase",
       "Number of aquatic animals in the lake will increase"), ["A"], None)

q(119, "Molecular Basis of Inheritance", p("The last chromosome sequenced in Human Genome Project was:"),
  opts("Chromosome 6", "Chromosome 1", "Chromosome 22", "Chromosome 14"), ["B"], None)

q(120, "Ecosystem",
  p("The amount of nutrients such as carbon, nitrogen, potassium and calcium present in the soil at any given time is referred to as:"),
  opts("Standing state", "Standing crop", "Humus", "Detritus"), ["A"], None)

q(121, "Organisms and Populations",
  p("Plants offer rewards to animals in the form of pollen and nectar and the animals facilitate the pollination process. This is an example of:"),
  opts("Amensalism", "Competition", "Commensalism", "Mutualism"), ["D"], None)

q(122, "Organisms and Populations",
  p("The species of plants that plays a vital role in controlling the relative abundance of other species in a community is called ________."),
  opts("alien species", "endemic species", "exotic species", "keystone species"), ["D"], None)

q(123, "Plant Kingdom",
  p("Match List-I with List-II.",
    table([("(A) Pteropsida", "(I) Psilotum"), ("(B) Lycopsida", "(II) Equisetum"),
           ("(C) Psilopsida", "(III) Adiantum"), ("(D) Sphenopsida", "(IV) Selaginella")]), CH),
  opts("(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(I), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"), ["D"], None)

at(7)

q(124, "Biomolecules", p("Inulin is a polymer of:"),
  opts("Fructose", "Galactose", "Amino Acids", "Glucose"), ["A"], None)

q(125, "Biotechnology: Principles and Processes", p("Thermostable DNA polymerase used in PCR was isolated from:"),
  opts("<i>Thermus aquaticus</i>", "<i>Escherichia coli</i>", "<i>Agrobacterium tumifaciens</i>", "<i>Bacillus thuringiensis</i>"),
  ["A"], None)

q(126, "Molecular Basis of Inheritance",
  p("Name the component that binds to the operator region of an operon and prevents RNA polymerase from transcribing the operon."),
  opts("Promotor", "Regulator protein", "Repressor protein", "Inducer"), ["C"], None)

q(127, "Principles of Inheritance and Variation",
  p("A heterozygous pea plant with violet flowers was crossed with a homozygous pea plant with white flowers. Violet is dominant over white. "
    "Which one of the following represents the expected combinations among 40 progenies formed?"),
  opts("30 produced violet and 10 produced white flowers", "20 produced violet and 20 produced white flowers",
       "All 40 produced violet flowers", "All 40 produced white flowers"), ["B"], None)

q(128, "Respiration in Plants", p("Fatty acids are connected with the respiratory pathway through:"),
  opts("Acetyl CoA", "α-Ketoglutaric acid", "Dihydroxy acetone phosphate", "Pyruvic acid"), ["A"], None)

q(129, "Biotechnology: Principles and Processes",
  p("Ligation of foreign DNA at which of the following site will result in loss of tetracyclin resistance of PBR322?"),
  opts("Pst I", "Pvu I", "EcoR I", "BamH I"), ["D"], None)

q(130, "Plant Growth and Development",
  p("Match List-I with List-II.",
    table([("(A) Auxin", "(I) Promotes female flower formation in cucumber"), ("(B) Gibberellin", "(II) Overcoming apical dominance"),
           ("(C) Cytokinin", "(III) Increase in the length of grape stalks"), ("(D) Ethylene", "(IV) Promotes flowering in pineapple")]),
    "Choose the correct answer from the options given below:"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(I), (B)-(III), (C)-(IV), (D)-(II)", "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)"), ["B"], None)

at(8)

q(131, "Plant Growth and Development", p("During symport two different molecules move across the membrane"),
  opts("in same direction with the help of different carriers located at a common site",
       "in same direction with the help of different carriers located at different sites in the same cell",
       "in same direction with the help of same carrier", "in opposite direction with the help of same carrier"),
  ["C"], None)

q(132, "Plant Kingdom",
  p("Which classes of algae possess pigment fucoxanthin and pigment phycoerythrin, respectively?"),
  opts("Phaeophyceae and Chlorophyceae", "Phaeophyceae and Rhodophyceae", "Chlorophyceae and Rhodophyceae",
       "Rhodophyceae and Phaeophyceae"), ["B"], None)

q(133, "Principles of Inheritance and Variation",
  p("In which disorder change of single base pair in the gene for beta globin chain results in change of glutamic acid to valine?"),
  opts("Thalassemia", "Sickle cell anemia", "Haemophilia", "Phenylketonuria"), ["B"], None)

q(134, "Organisms and Populations", p("For chemical defence against herbivores, <i>Calotropis</i> has"),
  opts("cardiac glycosides", "strychnine", "toxic ricin", "distasteful quinine"), ["A"], None)

q(135, "Anatomy of Flowering Plants",
  p("Consider the following tissues of a stem showing secondary growth.",
    "(A) Primary xylem", "(B) Secondary xylem", "(C) Primary phloem", "(D) Secondary phloem",
    "Arrange these in the <b>correct</b> sequence of their position from pith towards cortex."),
  opts("(A), (B), (D), (C)", "(B), (A), (C), (D)", "(A), (B), (C), (D)", "(B), (A), (D), (C)"), ["A"], None)

q(136, "Plant Growth and Development", p("Which of the following mineral ion is not remobilized in plants?"),
  opts("Potassium", "Calcium", "Nitrogen", "Phosphorus"), ["B"], None)

at(9)

q(137, "Photosynthesis in Higher Plants", p("Which out of the following statements is incorrect?"),
  opts("Grana lamellae have both PSI and PSII", "Cyclic photophosphorylation involves both PSI and PS II",
       "Both ATP and NADPH+H<sup>+</sup> are synthesised during non-cyclic photophosphorylation.",
       "Stroma lamellae lack PS II and NADP reductase"), ["B"], None)

q(138, "Plant Growth and Development",
  p("Match Column-I with Column-II.",
    table([("(A) Nitrococcus", "(I) Denitrification."), ("(B) Rhizobium", "(II) Conversion of ammonia to nitrite"),
           ("(C) Thiobacillus", "(III) Conversion of nitrite to nitrate"),
           ("(D) Nitrobacter", "(IV) Conversion of atmospheric nitrogen to ammonia")], "Column-I", "Column-II"),
    "Choose the correct option."),
  opts("(A)-(III) (B)-(I) (C)-(IV), (D)-(II)", "(A)-(IV) (B)-(III) (C)-(II), (D)-(I)",
       "(A)-(II) (B)-(IV) (C)-(I), (D)-(III)", "(A)-(I) (B)-(II) (C)-(III), (D)-(IV)"), ["C"], None)

q(139, "Sexual Reproduction in Flowering Plants",
  p("In angiosperms the correct sequence of formation of female gametophyte in the ovule is:",
    "(A) 3 successive free nuclear division functional megaspore.",
    "(B) Degeneration of 3 megaspores",
    "(C) Meiotic division in megaspore mother cell",
    "(D) Migration of 3 nuclei towards each pole.",
    "(E) Formation of wall resulting in seven celled embryo sac.",
    "Choose the correct answer from the options below:"),
  opts("(A), (B), (C), (D), (E)", "(C), (E), (A), (D), (B)", "(B), (C), (A), (D), (E)", "(C), (B), (A), (D), (E)"),
  ["D"], None)

q(140, "Plant Kingdom", p("Which of the following statements is true?"),
  opts("All pteridophytes exhibit haplo-diplont pattern", "Seed bearing plants follow haplontic pattern",
       "Most algal genera are diplontic", "Most bryophytes do not have haplo-diplo life cycle"), ["A"], None)

q(141, "Biotechnology: Principles and Processes",
  p("Which of the following statement is incorrect about <i>Agrobacterium tumifaciens</i>?"),
  opts("It is used to deliver gene of interest in a prokaryotic as well as eukaryotic host cells",
       "'Ti' plasmid from <i>Agrobacterium tumifaciens</i> used for gene transfer is not pathogenic to plant cells.",
       "It transforms normal plant cells into tumors cells.", "It delivers 'T-DNA' into plant cell."), ["A"], None)

at(10)

q(142, "Anatomy of Flowering Plants",
  p("Consider the following plant tissues:",
    "(A) Axillary buds", "(B) Fascicular vascular cambium", "(C) Interfascicular cambium", "(D) Cork cambium",
    "(E) Intercalary meristem", "Identify the lateral meristems among the above."),
  opts("(A), (C) and (D) only", "(B), (C) and (D) only", "(A), (B), (C) and (E) only", "(A), (B), (D) and (E) only"),
  ["B"], None)

q(143, "Biotechnology: Principles and Processes",
  p("Match List-I with List-II.",
    table([("(A) Kanamycin", "(I) Delivers genes into animal cells"), ("(B) ClaI", "(II) Selectable marker"),
           ("(C) Disarmed retroviruses", "(III) Restriction site."), ("(D) Kanamycin gene", "(IV) Antibiotic resistance")]), CH),
  opts("(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)",
       "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)"), ["C"], None)

q(144, "Molecular Basis of Inheritance",
  p("Given below are two statements:",
    "<b>Statement I:</b> The process of copying genetic information from one strand of the DNA into RNA is termed as transcription.",
    "<b>Statement II:</b> A transcription unit in DNA is defined primarily by the three regions in the DNA i.e. a promotor, the structural gene and a terminator.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"), ["C"], None)

q(145, "Molecular Basis of Inheritance",
  p("Which scientist conducted an experiment with <sup>32</sup>P and <sup>35</sup>S labelled phages for demonstrating that DNA is the genetic material?"),
  opts("James D. Watson and F.H.C. Crick", "A.D. Hershey and M.J. Chase", "F. Griffith",
       "O.T. Avery, C.M. MacLeod and M. McCarty"), ["B"], None)

q(146, "Principles of Inheritance and Variation",
  p("A certain plant homozygous for yellow seeds and red flowers was crossed with a plant homozygous for green seeds and white flowers. "
    "The F<sub>1</sub> plants had yellow seeds and pink flowers. The F<sub>1</sub> plants were selfed to get F<sub>2</sub> progeny. "
    "Assuming independent assortment of the two characters, how many phenotypic categories are expected for these characters in the F<sub>2</sub> generation?"),
  opts("9", "16", "4", "6"), ["D"], None)

at(11)

q(147, "Cell Cycle and Cell Division",
  p("During which stages of mitosis and meiosis, respectively does the centromere of each chromosome split?"),
  opts("Metaphase, Metaphase II", "Prophase, Telophase I", "Telophase, Anaphase I", "Anaphase, Anaphase II"), ["D"], None)

q(148, "Plant Growth and Development", p("Which of the following statements is not correct?"),
  opts("Phase of cell elongation of plant cells is characterized by increased vacuolation.",
       "Cells in the meristematic phase of growth exhibit abundant plasmodesmatal connections.",
       "Plant growth is generally determinate.", "Plant growth is measurable."), ["C"], None)

q(149, "Morphology of Flowering Plants",
  p("Match the following:",
    table([("(A) Zygomorphic", "(I) Mustard"), ("(B) Hypogynous", "(II) Plum"), ("(C) Perigynous", "(III) Cassia"),
           ("(D) Epigynous", "(IV) Cucumber")], "Type of flower", "Example"),
    "Select the correct option:"),
  opts("(A)-(I), (B)-(II), (C)-(IV), (D)-(III)", "(A)-(I), (B)-(I), (C)-(III), (D)-(IV)",
       "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)", "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)"), ["D"], None)

q(150, "Plant Growth and Development",
  p("Given below are two statements:",
    "<b>Statement 1:</b> The process of translocation through phloem is unidirectional but through xylem, it is bidirectional.",
    "<b>Statement II:</b> The most readily mobilized elements are phosphorus, sulphur, nitrogen and potassium.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(*ST), ["B"], None)

paper.save()
