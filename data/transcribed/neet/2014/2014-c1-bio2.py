"""AIPMT 2014 (4 May 2014), booklet code Q, Biology: upper half, Q91 - Q135 as printed, from the easybiology scan with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-c1-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(12)

q(91, "Biodiversity and Conservation", p("The organization which publishes the Red List of species is :"),
  opts("IUCN", "UNEP", "WWF", "ICFRE"), ["A"], None)

q(92, "Principles of Inheritance and Variation", p("A human female with Turner's syndrome :"),
  opts("has one additional X chromosome.", "exhibits male characters.",
       "is able to produce children with normal husband.", "has 45 chromosomes with XO."), ["D"], None)

q(93, "Cell: The Unit of Life",
  p("Match the following and select the <b>correct</b> answer :",
    table([("(a) Centriole", "(i) Infoldings in mitochondria"), ("(b) Chlorophyll", "(ii) Thylakoids"),
           ("(c) Cristae", "(iii) Nucleic acids"), ("(d) Ribozymes", "(iv) Basal body cilia or flagella")],
          "", "")),
  opts("(a)-(i), (b)-(ii), (c)-(iv), (d)-(iii)", "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)",
       "(a)-(iv), (b)-(iii), (c)-(i), (d)-(ii)", "(a)-(iv), (b)-(ii), (c)-(i), (d)-(iii)"), ["D"], None)

q(94, "Breathing and Exchange of Gases",
  p("Approximately seventy percent of carbon-dioxide absorbed by the blood will be transported to the lungs :"),
  opts("in the form of dissolved gas molecules", "by binding to R.B.C", "as carbamino-haemoglobin",
       "as bicarbonate ions"), ["D"], None)

q(95, "Biotechnology: Principles and Processes", p("Which vector can clone only a small fragment of DNA ?"),
  opts("Yeast artificial chromosome", "Plasmid", "Cosmid", "Bacterial artificial chromosome"), ["B"], None)

q(96, "Biodiversity and Conservation", p("The zone of atmosphere in which the ozone layer is present is called :"),
  opts("Mesosphere", "Stratosphere", "Troposphere", "Ionosphere"), ["B"], None)

q(97, "Biological Classification", p("Which one of the following fungi contains hallucinogens ?"),
  opts("<i>Amanita muscaria</i>", "<i>Neurospora</i> sp.", "<i>Ustilago</i> sp.", "<i>Morchella esculenta</i>"),
  ["A"], None)

q(98, "Biodiversity and Conservation", p("A scrubber in the exhaust of a chemical industrial plant removes :"),
  opts("particulate matter of the size 5 micrometer or above", "gases like ozone and methane",
       "particulate matter of the size 2.5 micrometer or less", "gases like sulphur dioxide"), ["D"], None)

q(99, "Animal Kingdom", p("Select the Taxon mentioned that represents both marine and fresh water species :"),
  opts("Ctenophora", "Cephalochordata", "Cnidaria", "Echinoderms"), ["C"], None)

q(100, "Morphology of Flowering Plants",
  p("When the margins of sepals or petals overlap one another without any particular direction, the condition is termed as :"),
  opts("Imbricate", "Twisted", "Valvate", "Vexillary"), ["A"], None)

q(101, "Morphology of Flowering Plants", p("An aggregate fruit is one which develops from :"),
  opts("Multicarpellary apocarpus gynoecium", "Complete inflorescence", "Multicarpellary superior ovary",
       "Multicarpellary syncarpous gynoecium"), ["A"], None)

q(102, "Molecular Basis of Inheritance", p("Commonly used vectors for human genome sequencing are :"),
  opts("BAC and YAC", "Expression Vectors", "T/A Cloning Vectors", "T-DNA"), ["A"], None)

at(13)

q(103, "Biotechnology and its Applications",
  p("To obtain virus-free healthy plants from a diseased one by tissue culture technique, which part/parts of the diseased plant will be taken ?"),
  opts("Palisade parenchyma", "Both apical and axillary meristems", "Epidermis only", "Apical meristem only"), ["B"], None)

q(104, "Chemical Coordination and Integration", p("Fight-or-flight reactions cause activation of :"),
  opts("the kidney, leading to suppression of renin-angiotensin-aldosterone pathway.",
       "the adrenal medulla, leading to increased secretion of epinephrine and norepinephrine.",
       "the pancreas leading to a reduction in the blood sugar levels.",
       "the parathyroid glands, leading to increased metabolic rate."), ["B"], None)

q(105, "Neural Control and Coordination", p("Stimulation of a muscle fiber by a motor neuron occurs at :"),
  opts("the transverse tubules", "the myofibril", "the sacroplasmic reticulum", "the neuromuscular junction"),
  ["D"], None)

q(106, "Animal Kingdom", p("<i>Planaria</i> possess high capacity of :"),
  opts("regeneration", "alternation of generation", "bioluminescence", "metamorphosis"), ["A"], None)

q(107, "Morphology of Flowering Plants", p("Placenta and pericarp are both edible portions in :"),
  opts("Banana", "Tomato", "Potato", "Apple"), ["B"], None)

q(108, "Plant Growth and Development", p("Deficiency symptoms of nitrogen and potassium are visible first in :"),
  opts("Young leaves", "Roots", "Buds", "Senescent leaves"), ["D"], None)

q(109, "Sexual Reproduction in Flowering Plants", p("Geitonogamy involves :"),
  opts("fertilization of a flower by the pollen from the same flower.",
       "fertilization of a flower by the pollen from another flower of another plant in the same population.",
       "fertilization of a flower by the pollen from another flower of another plant belonging to a distant population.",
       "fertilization of a flower by the pollen from another flower of the same plant."), ["D"], None)

q(110, "Biological Classification", p("Viruses have :"),
  opts("Prokaryotic nucleus", "Single chromosome", "Both DNA and RNA", "DNA enclosed in a protein coat"), ["D"], None)

q(111, "Body Fluids and Circulation", p("How do parasympathetic neural signals affect the working of the heart ?"),
  opts("Heart rate is increased without affecting the cardiac output.", "Both heart rate and cardiac output increase.",
       "Heart rate decreases but cardiac output increases.", "Reduce both heart rate and cardiac output."), ["D"], None)

q(112, "Animal Kingdom", p("A marine cartilaginous fish that can produce electric current is :"),
  opts("<i>Torpedo</i>", "<i>Trygon</i>", "<i>Scoliodon</i>", "<i>Pristis</i>"), ["A"], None)

q(113, "Biotechnology: Principles and Processes",
  p("An analysis of chromosomal DNA using the Southern hybridization technique <b>does not</b> use :"),
  opts("Blotting", "Autoradiography", "PCR", "Electrophoresis"), ["C"], None)

q(114, "Biological Classification", p("Archaebacteria differ from eubacteria in :"),
  opts("Mode of nutrition", "Cell shape", "Mode of reproduction", "Cell membrane structure"), ["D"], None)

q(115, "Ecosystem",
  p("If 20 J of energy is trapped at producer level, then how much energy will be available to peacock as food in the following chain ?",
    "plant → mice → snake → peacock"),
  opts("0.002 J", "0.2 J", "0.0002 J", "0.02 J"), ["D"], None)

q(116, "Evolution", p("Which one of the following are analogous structures?"),
  opts("Gills of Prawn and Lungs of Man.", "Thorns of <i>Bougainvillea</i> and Tendrils of <i>Cucurbita</i>.",
       "Flippers of Dolphin and Legs of Horse.", "Wings of Bat and Wings of Pigeon."), ["A"], None)

q(117, "Plant Growth and Development",
  p("Dr. F. Went noted that if coleoptile tips were removed and placed on agar for one hour, the agar would produce a bending when placed on one side of freshly-cut coleoptile stumps. Of what significance is this experiment?"),
  opts("It is the basis for quantitative determination of small amounts of growth-promoting substances.",
       "It supports the hypothesis that IAA is auxin.", "It demonstrated polar movement of auxins.",
       "It made possible the isolation and exact identification of auxin."), ["A"], None)

at(14)

q(118, "Morphology of Flowering Plants", p("Non-albuminous seed is produced in :"),
  opts("Castor", "Wheat", "Pea", "Maize"), ["C"], None)

q(119, "Cell Cycle and Cell Division",
  p("During which phase(s) of cell cycle, amount of DNA in a cell remains at 4C level if the initial amount is denoted as 2C ?"),
  opts(r"\(\mathrm{G_1}\) and S", r"Only \(\mathrm{G_2}\)", r"\(\mathrm{G_2}\) and M", r"\(\mathrm{G_0}\) and \(\mathrm{G_1}\)"),
  ["C"], None)

q(120, "Molecular Basis of Inheritance", p("Transformation was discovered by :"),
  opts("Hershey and Chase", "Griffith", "Watson and Crick", "Meselson and Stahl"), ["B"], None)

q(121, "Ecosystem",
  p("Given below is a simplified model of phosphorus cycling in a terrestrial ecosystem with four blanks (A-D). Identify the blanks.",
    img(121, 14, (185, 745, 505, 975), "flow diagram of phosphorus cycling: consumers, boxes A and C, soil solution, box B, with arrows for uptake, run off and D")),
  opts("A: Litter fall; B: Producers; C: Rock minerals; D: Detritus",
       "A: Detritus; B: Rock minerals; C: Producer; D: Litter fall",
       "A: Producers; B: Litter fall; C: Rock minerals; D: Detritus",
       "A: Rock minerals; B: Detritus; C: Litter fall; D: Producers"), ["B"], None)

q(122, "Evolution",
  p("In a population of 1000 individuals 360 belong to genotype AA, 480 to Aa and the remaining 160 to aa. Based on this data, the frequency of allele A in the population is :"),
  opts("0.5", "0.6", "0.7", "0.4"), ["B"], None)

q(123, "Reproductive Health", p("Tubectomy is a method of sterilization in which :"),
  opts("ovaries are removed surgically.", "small part of vas deferens is removed or tied up.",
       "uterus is removed surgically.", "small part of the fallopian tube is removed or tied up."), ["D"], None)

q(124, "Plant Kingdom", p("Which of the following is responsible for peat formation?"),
  opts("<i>Riccia</i>", "<i>Funaria</i>", "<i>Sphagnum</i>", "<i>Marchantia</i>"), ["C"], None)

q(125, "Plant Kingdom", p("Which one of the following shows isogamy with non-flagellated gametes ?"),
  opts("<i>Ectocarpus</i>", "<i>Ulothrix</i>", "<i>Spirogyra</i>", "<i>Sargassum</i>"), ["C"], None)

q(126, "Molecular Basis of Inheritance", p("Which one of the following is <b>wrongly</b> matched ?"),
  opts("Translation - Using information in m-RNA to make protein.",
       "Repressor protein - Binds to operator to stop enzyme synthesis.",
       "Operon - Structural genes, operator and promoter.",
       "Transcription - Writing information from DNA to t-RNA."), ["D"], None)

q(127, "Reproductive Health", p("Which of the following is a hormone releasing Intra Uterine Device (IUD) ?"),
  opts("LNG-20", "Cervical cap", "Vault", "Multiload 375"), ["A"], None)

at(15)

q(128, "Biodiversity and Conservation",
  p("Given below is the representation of the extent of global diversity of <i>invertebrates</i>. What groups the four portions (A-D) represent respectively ?",
    img(128, 15, (135, 240, 300, 392), "pie chart divided into portions A (largest), B, C and D")),
  opts("A: Crustaceans; B: Insects; C: Molluscs; D: Other animal groups",
       "A: Molluscs; B: Other animal groups; C: Crustaceans; D: Insects",
       "A: Insects; B: Molluscs; C: Crustaceans; D: Other animal groups",
       "A: Insects; B: Crustaceans; C: Other animal groups; D: Molluscs"), ["C"], None)

q(129, "Plant Kingdom", p("Male gametophyte with least number of cells is present in :"),
  opts("<i>Funaria</i>", "<i>Lilium</i>", "<i>Pinus</i>", "<i>Pteris</i>"), ["B"], None)

q(130, "Human Reproduction", p("The shared terminal duct of the reproductive and urinary system in the human male is :"),
  opts("Ureter", "Vas deferens", "Vasa efferentia", "Urethra"), ["D"], None)

q(131, "Neural Control and Coordination", p("Injury localized to the hypothalamus would most likely disrupt :"),
  opts("co-ordination during locomotion.", "executive functions, such as decision making.",
       "regulation of body temperature.", "short-term memory."), ["C"], None)

q(132, "Human Reproduction", p("Select the correct option describing gonadotropin activity in a normal pregnant female :"),
  opts("High level of FSH and LH facilitate implantation of the embryo.",
       "High level of hCG stimulates the synthesis of estrogen and progesterone.",
       "High level of hCG stimulates the thickening of endometrium.",
       "High level of FSH and LH stimulates the thickening of endometrium."), ["B"], None)

q(133, "Structural Organisation in Animals", p("The initial step in the digestion of milk in humans is carried out by ?"),
  opts("Trypsin", "Rennin", "Pepsin", "Lipase"), ["B"], None)

q(134, "Cell: The Unit of Life", p("The motile bacteria are able to move by :"),
  opts("flagella", "cilia", "pili", "fimbriae"), ["A"], None)

q(135, "Body Fluids and Circulation", p("Person with blood group AB is considered as universal recipient because he has :"),
  opts("both A and B antibodies in the plasma.", "no antigen on RBC and no antibody in the plasma.",
       "both A and B antigens in the plasma but no antibodies.", "both A and B antigens on RBC but no antibodies in the plasma."),
  ["D"], None)

paper.save()
