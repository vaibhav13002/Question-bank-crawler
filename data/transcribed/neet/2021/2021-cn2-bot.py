"""NEET (UG) 2021, code N2, Biology: Botany (Q101 - Q150 as printed, Section A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-cn2-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def m(*x):
    return ", ".join("(%s)-(%s)" % (l, v) for l, v in zip("abcd", x))


at(51)

q(101, "Organisms and Populations", p("Amensalism can be represented as :"),
  opts("Species A (+) ; Species B (+)", "Species A ( - ) ; Species B ( - )", "Species A (+) ; Species B (0)",
       "Species A ( - ) ; Species B (0)"), ["D"], None)

q(102, "Ecosystem", p("In the equation GPP - R = NPP, R represents:"),
  opts("Retardation factor", "Environment factor", "Respiration losses", "Radiant energy"), ["C"], None)

q(103, "Plant Growth and Development", p("The plant hormone used to destroy weeds in a field is:"),
  opts("NAA", "2,4-D", "IBA", "IAA"), ["B"], None)

at(52)

q(104, "Cell: The Unit of Life", p("Which of the following is an incorrect statement?"),
  opts("Microbodies are present both in plant and animal cells.",
       "The perinuclear space forms a barrier between the materials present inside the nucleus and that of the cytoplasm.",
       "Nuclear pores act as passages for proteins and RNA molecules in both directions between nucleus and cytoplasm.",
       "Mature sieve tube elements possess a conspicuous nucleus and usual cytoplasmic organelles."), ["D"], None)

q(105, "Biotechnology: Principles and Processes",
  p("Which of the following is not an application of PCR (polymerase Chain Reaction) ?"),
  opts("Gene amplification", "Purification of isolated protein", "Detection of gene mutation", "Molecular diagnosis"), ["B"], None)

q(106, "Biomolecules", p("Which of the following are not secondary metabolite in plants?"),
  opts("Amino acids, glucose", "Vinblastin, curcumin", "Rubber, gums", "Morphine, codeine"), ["A"], None)

at(53)

q(107, "Cell: The Unit of Life",
  p("Match List - I with List - II.",
    table([("(a) Cristae", "(i) Primary constriction in chromosome"),
           ("(b) Thylakoids", "(ii) Disc-shaped sacs in Golgi apparatus"),
           ("(c) Centromere", "(iii) Infoldings in mitochondria"),
           ("(d) Cisternae", "(iv) Flattened membranous sacs in stroma of plastids")]),
    "Choose the correct answer from the options given below."),
  opts(m("i", "iv", "iii", "ii"), m("iii", "iv", "i", "ii"), m("ii", "iii", "iv", "i"), m("iv", "iii", "ii", "i")), ["B"], None)

q(108, "Biotechnology: Principles and Processes",
  p("DNA strands on a gel stained with ethidium bromide when viewed under UV radiation, appear"),
  opts("Bright orange bands", "Dark red bands", "Bright blue bands", "Yellow bands"), ["A"], None)

q(109, "Principles of Inheritance and Variation",
  p("The production of gametes by the parents, formation of zygotes, the F<sub>1</sub> and F<sub>2</sub> plants, can be understood from a diagram called:"),
  opts("Punch square", "Punnett square", "Net square", "Bullet square"), ["B"], None)

at(54)

q(110, "Photosynthesis in Higher Plants", p(r"The first stable product of \(\mathrm{CO_2}\) fixation in sorghum is"),
  opts("Oxaloacetic acid", "Succinic acid", "Phosphoglyceric acid", "Pyruvic acid"), ["A"], None)

q(111, "Organisms and Populations",
  p("Inspite of interspecific competition in nature, which mechanism the competing species might have evolved for their survival?"),
  opts("Competitive release", "Mutualism", "Predation", "Resource partitioning"), ["D"], None)

q(112, "Ecosystem", p("Which of the following statements is not correct?"),
  opts("Pyramid of biomass in sea is generally upright.", "Pyramid of energy is always upright.",
       "Pyramid of numbers in a grassland ecosystem is upright.", "Pyramid of biomass in sea is generally inverted."), ["A"], None)

q(113, "Plant Growth and Development", p("The site of perception of light in plants during photoperiodism is :"),
  opts("Stem", "Axillary bud", "Leaf", "Shoot apex"), ["C"], None)

at(55)

q(114, "Anatomy of Flowering Plants",
  p("Match List - I with List - II.",
    table([("(a) Lenticels", "(i) Phellogen"), ("(b) Cork cambium", "(ii) Suberin deposition"),
           ("(c) Secondary cortex", "(iii) Exchange of gases"), ("(d) Cork", "(iv) Phelloderm")]),
    "Choose the correct answer from the options given below."),
  opts(m("iii", "i", "iv", "ii"), m("ii", "iii", "iv", "i"), m("iv", "ii", "i", "iii"), m("iv", "i", "iii", "ii")), ["A"], None)

q(115, "Biotechnology and its Applications",
  p("Match List - I with List - II.",
    table([("(a) Protoplast fusion", "(i) Totipotency"), ("(b) Plant tissue culture", "(ii) Pomato"),
           ("(c) Meristem culture", "(iii) Somaclones"), ("(d) Micropropagation", "(iv) Virus free plants")]),
    "Choose the correct answer from the options given below."),
  opts(m("ii", "i", "iv", "iii"), m("iii", "iv", "i", "ii"), m("iv", "iii", "ii", "i"), m("iii", "iv", "ii", "i")), ["A"], None)

at(56)

q(116, "Plant Growth and Development",
  p("Match List - I with List - II.",
    table([("(a) Cohesion", "(i) More attraction in liquid phase"),
           ("(b) Adhesion", "(ii) Mutual attraction among water molecules"),
           ("(c) Surface tension", "(iii) Water loss in liquid phase"),
           ("(d) Guttation", "(iv) Attraction towards polar surfaces")]),
    "Choose the correct answer from the options given below."),
  opts(m("iv", "iii", "ii", "i"), m("iii", "i", "iv", "ii"), m("ii", "i", "iv", "iii"), m("ii", "iv", "i", "iii")), ["D"], None)

q(117, "Biotechnology and its Applications",
  p("When gene targetting involving gene amplification is attempted in an individual's tissue to treat disease, it is known as:"),
  opts("Gene therapy", "Molecular diagnosis", "Safety testing", "Biopiracy"), ["A"], None)

q(118, "Morphology of Flowering Plants", p("Diadelphous stamens are found in :"),
  opts("Citrus", "Pea", "China rose and citrus", "China rose"), ["B"], None)

q(119, "Sexual Reproduction in Flowering Plants", p("A typical angiosperm embryo sac at maturity is:"),
  opts("7-nucleate and 8-celled", "7-nucleate and 7-celled", "8-nucleate and 8-celled", "8-nucleate and 7-celled"), ["D"], None)

at(57)

q(120, "Anatomy of Flowering Plants",
  p("Match List - I with List - II",
    table([("(a) Cells with active division capacity", "(i) Vascular tissues"),
           ("(b) Tissue having all cells similar and structure and function", "(ii) Meristematic tissue"),
           ("(c) Tissue having different types of cells", "(iii) Sclereids"),
           ("(d) Dead cells with highly thickened walls and narrow lumen", "(iv) Simple tissue")]),
    "Select the correct answer from the option given below."),
  opts(m("iv", "iii", "ii", "i"), m("i", "ii", "iii", "iv"), m("iii", "ii", "iv", "i"), m("ii", "iv", "i", "iii")), ["D"], None)

q(121, "Sexual Reproduction in Flowering Plants",
  p("The term used for transfer of pollen grains from anthers of one plant to stigma of a different plant which, during pollination, brings genetically different types of pollen grains to stigma, is :"),
  opts("Geitonogamy", "Chasmogamy", "Cleistogamy", "Xenogamy"), ["D"], None)

q(122, "Plant Growth and Development",
  p("Plants follow different pathways in response to environment or phases of life to form different kinds of structures. This ability is called:"),
  opts("Flexibility", "Plasticity", "Maturity", "Elasticity"), ["B"], None,
  note="Answer: Resonance's paper and key give (4), but (2) is correct because the ability of plants to follow different developmental pathways in response to environment or phase of life is plasticity (elasticity is a physical property).")

q(123, "Plant Kingdom", p("Which of the following algae contains mannitol as reserve food material?"),
  opts("Gracillaria", "volvox", "Ulothrix", "Ectocarpus"), ["D"], None)

at(58)

q(124, "Molecular Basis of Inheritance",
  p("Complete the flow chart on central dogma.",
    img(124, 58, (240, 165, 570, 235), "flow chart: DNA with a curved arrow (a) back to itself, arrow (b) from DNA to mRNA, arrow (c) from mRNA to (d)")),
  opts("(a)-Translation; (b)-Replication; (c)-Transcription; (d)-Transduction",
       "(a)-Replication; (b)-Transcription; (c)-Translation; (d)-Protein",
       "(a)-Transduction; (b)-Translation; (c)-Replication; (d)-Protein",
       "(a)-Replication; (b)-Transcription; (c)-Transduction; (d)-Protein"), ["B"], None)

q(125, "Plant Kingdom", p("Which the following plants is monoecious ?"),
  opts("Chara", "<i>Marchantia polymorpha</i>", "<i>Cycas circinalis</i>", "<i>Carica papaya</i>"), ["A"], None)

q(126, "Biotechnology and its Applications", p("Mutation in plant cells can be induced by:"),
  opts("Infrared rays", "Gamma rays", "Zeatin", "Kinetin"), ["B"], None)

at(59)

q(127, "Biotechnology: Principles and Processes",
  p("Which of the following is a correct sequence of steps in a PCR (Polymerase Chain Reaction) ?"),
  opts("Denaturation, Extension, Annealing", "Extension, Denaturation, Annealing", "Annealing, Denaturation, Extension",
       "Denaturation, Annealing, Extension"), ["D"], None)

q(128, "Plant Kingdom",
  p("Genera like <i>Selaginella</i> and <i>Salvinia</i> produce two kinds of spores. Such plants are known as :"),
  opts("Heterosorus", "Homosporous", "Heterosporous", "Homosorus"), ["C"], None)

q(129, "Cell Cycle and Cell Division", p("Which of the following stages of meiosis involves division of centromere?"),
  opts("Metaphase II", "Anaphase II", "Telophase II", "Metaphase I"), ["B"], None)

q(130, "Biotechnology: Principles and Processes",
  p("During the purification process for recombinant DNA technology, addition of chilled ethanol precipitates out"),
  opts("DNA", "Histones", "Polysaccharides", "RNA"), ["A"], None)

q(131, "Evolution", p("The factor that leads to Founder effect in a population is :-"),
  opts("Genetic recombination", "Mutation", "Genetic drift", "Natural selection"), ["C"], None)

q(132, "Plant Kingdom", p("Which of the following algae produce Carrageen?"),
  opts("Brown algae.", "Red algae", "Blue-green algae", "Green algae"), ["B"], None)

at(60)

q(133, "Plant Kingdom", p("Gemmae are present in:"),
  opts("Pteridophytes", "Some Gymnosperms", "Some Liverworts", "Mosses"), ["C"], None)

q(134, "Ecosystem",
  p("The amount of nutrients, such as carbon, nitrogen, phosphorus and calcium present in the soil at any given time, is referred as :"),
  opts("Climax community", "Standing state", "Standing crop", "Climax"), ["B"], None)

q(135, "Cell: The Unit of Life",
  p("When the centromere is situated in the middle of two equal arms of chromosomes, the chromosome is referred as :"),
  opts("Telocentric", "Sub-metacentric", "Acrocentric", "Metacentric"), ["D"], None)

q(136, "Molecular Basis of Inheritance",
  p("DNA fingerprinting involves identifying differences in some specific regions in DNA sequence, called as:"),
  opts("Repetitive DNA", "Single nucleotides", "Polymorphic DNA", "Satellite DNA"), ["A"], None)

at(61)

q(137, "Biotechnology: Principles and Processes",
  p(r"Plasmid pBR322 has PstI restriction enzyme site within gene \(\mathrm{amp^R}\) that confers ampicillin resistance. If this enzyme is used for inserting a gene for \(\beta\)-galactoside production and the recombinant plasmid is inserted in an E.coli strain"),
  opts(r"the transformed cells will have the ability to resist ampicillin as well as produce \(\beta\)-galactoside.",
       "it will lead to lysis of host cell.", "it will be able to produce a novel protein with dual ability.",
       "it will not be able to confer ampicillin resistance to the host cell"), ["D"], None)

q(138, "Plant Growth and Development",
  p("Match Column - I with Column - II.",
    table([("(a) <i>Nitrococcus</i>", "(i) Denitrification"), ("(b) <i>Rhizobium</i>", "(ii) Conversion of ammonia to nitrite"),
           ("(c) <i>Thiobacillus</i>", "(iii) Conversion of nitrite to nitrate"),
           ("(d) <i>Nitrobacter</i>", "(iv) Conversion of atmospheric nitrogen to ammonia")], "Column-I", "Column-II"),
    "Choose the correct answer from options given below."),
  opts(m("i", "ii", "iii", "iv"), m("iii", "i", "iv", "ii"), m("iv", "iii", "ii", "i"), m("ii", "iv", "i", "iii")), ["D"], None)

at(62)

q(139, "Biomolecules",
  p("Match List - I with List - II.",
    table([("(a) Protein", "(i) C=C double bonds"), ("(b) Unsaturated fatty acid", "(ii) Phosphodiester bonds"),
           ("(c) Nucleic acid", "(iii) Glycosidic bonds"), ("(d) Polysaccharide", "(iv) Peptide bonds")]),
    "Choose the correct answer from the options given below."),
  opts(m("i", "iv", "iii", "ii"), m("ii", "i", "iv", "iii"), m("iv", "iii", "i", "ii"), m("iv", "i", "ii", "iii")), ["D"], None)

q(140, "Cell Cycle and Cell Division",
  p("Match List - I with List - II.",
    table([("(a) S phase", "(i) Proteins are synthesized"), ("(b) G<sub>2</sub> phase", "(ii) Inactive phase"),
           ("(c) Quiescent stage", "(iii) Interval between mitosis and initiation of DNA replication"),
           ("(d) G<sub>1</sub> phase", "(iv) DNA replication")]),
    "Choose the correct answer from the options given below."),
  opts(m("iv", "ii", "iii", "i"), m("iv", "i", "ii", "iii"), m("ii", "iv", "iii", "i"), m("iii", "ii", "i", "iv")), ["B"], None)

at(63)

q(141, "Biological Classification", p("Which of the following statements is correct ?"),
  opts("Fusion of protoplasms between two motile or non-motile gametes is called plasmogamy.",
       "Organisms that depend on living plants are called saprophytes.",
       "Some of the organisms can fix atmospheric nitrogen in specialized cells called sheath cells.",
       "Fusion of two cells is called Karyogamy"), ["A"], None)

q(142, "Photosynthesis in Higher Plants", p("Which of the following statements is incorrect?"),
  opts("Stroma lamellae have PS I only and lack NADP reductase.", "Grana lamellae have both PS I and PS II",
       "Cyclic photophosphorylation involves both PS I and PS II.",
       r"Both ATP and \(\mathrm{NADPH + H^+}\) are synthesized during non-cyclic photophosphorylation."), ["C"], None)

q(143, "Molecular Basis of Inheritance", p("Identify correct statement."),
  opts("RNA polymerase binds with Rho factor to terminate the process of transcription in bacteria.",
       "The coding strand in a transcription unit is copied to an mRNA.",
       "Split gene arrangement is characteristic of prokaryotes.",
       "In capping, methyl guanosine triphosphate is added to the 3' end of hnRNA."), ["A"], None)

at(64)

q(144, "Organisms and Populations",
  p(r"In the exponential growth equation \(N_t = N_0 e^{rt}\), e represents:"),
  opts("The base of exponential logarithms", "The base of natural logarithms", "The base of geometric logarithms",
       "The base of number logarithms"), ["B"], None)

q(145, "Biotechnology and its Applications",
  p("Now a days it is possible to detect the mutated gene causing cancer by allowing radioactive probe to hybridise its complimentary DNA in a clone of cells, followed by its detection using autoradiography because:"),
  opts("mutated gene completely and clearly appears on a photographic film.",
       "mutated gene does not appear on a photographic film as the probe has no complementarity with it.",
       "mutated gene does not appear on photographic film as the probe has complementarity with it.",
       "mutated gene partially appears on a photographic film."), ["B"], None)

q(146, "Morphology of Flowering Plants",
  p("Match Column - I with Column - II.",
    img(146, 64, (172, 755, 755, 940), "table: Column-I floral formulae (a) K(5) C1+2+(2) A(9)+1 G1 zygomorphic, (b) K(5) C(5) A5 G2 actinomorphic, (c) P(3+3) A3+3 G(3), (d) K2+2 C4 A2-4 G(2); Column-II (i) Brassicaceae, (ii) Liliaceae, (iii) Fabaceae, (iv) Solanaceae"),
    "Select the correct answer from the options given below."),
  opts(m("i", "ii", "iii", "iv"), m("ii", "iii", "iv", "i"), m("iv", "ii", "i", "iii"), m("iii", "iv", "ii", "i")), ["D"], None)

at(65)

q(147, "Respiration in Plants", p("Which of the following statements is incorrect?"),
  opts(r"In ETC (Electron Transport Chain), one molecule of \(\mathrm{NADH + H^+}\) gives rise to 2 ATP molecules, and one \(\mathrm{FADH_2}\) gives rise to 3 ATP molecules.",
       "ATP is synthesized through complex V.", "Oxidation-reduction reactions produce proton gradient in respiration.",
       "During aerobic respiration, role of oxygen is limited to the terminal stage."), ["A"], None)

q(148, "Molecular Basis of Inheritance", p("What is the role of RNA polymerase III in the process of transcription in eukaryotes ?"),
  opts("Transcribes tRNA, 5s rRNA and snRNA", "Transcribes precursor of mRNA", "Transcribes only snRNAs",
       "Transcribes rRNAs (28S, 18S and 5.8S)"), ["A"], None)

q(149, "Sexual Reproduction in Flowering Plants",
  p("In some members of which of the following pairs of families, pollen grains retain their viability for months after release?"),
  opts("Poaceae ; Leguminosae", "Poaceae ; Solanaceae", "Rosaceae ; Leguminosae", "Poaceae ; Rosaceae"), ["C"], None)

at(66)

q(150, "Anatomy of Flowering Plants", p("Select the correct pair."),
  opts("In dicot leaves, vascular bundles are surrounded by large thick-walled cells - Conjunctive tissue",
       "Cells of medullary rays that form part of cambial ring - Interfascicular cambium",
       "Loose parenchyma cells rupturing the epidermis and forming a lens shaped opening in bark - Spongy parenchyma",
       "Large colorless empty cells in the epidermis of grass leaves - Subsidiary cells"), ["C"], None)

paper.save()
