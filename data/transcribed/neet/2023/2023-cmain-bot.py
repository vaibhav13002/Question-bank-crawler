"""NEET (UG) 2023, Biology: Botany (Q101 - Q150 as printed, Section A and B), from Resonance's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmain-bot")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


AR = ["Both A and R are true but R is NOT the correct explanation of A.", "A is true but R is false.",
      "A is false but R is true.", "Both A and R are true and R is the correct explanation of A."]
ST = ["Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect.",
      "Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are correct."]

at(2)

q(101, "Plant Growth and Development",
  p("Movement and accumulation of ions across a membrane against their concentration gradient can be explained by"),
  opts("Facilitated diffusion", "Passive transport", "Active transport", "Osmosis"), ["C"], None)

q(102, "Biodiversity and Conservation",
  p("Among 'The Evil Quartet', which one is considered the most important cause driving extinction species ?"),
  opts("Over exploitation for economic gain", "Alien species invasions", "Co-extinctions", "Habitat loss and fragmentation"),
  ["D"], None)

q(103, "Plant Kingdom", p("Identify the pair of heterosporous pteridophytes among the following :"),
  opts("<i>Selaginella</i> and <i>Salvinia</i>", "<i>Psilotum</i> and <i>Salvinia</i>",
       "<i>Equisetum</i> and <i>Salvinia</i>", "<i>Lycopodium</i> and <i>Selaginella</i>"), ["A"], None)

q(104, "Principles of Inheritance and Variation",
  p("Frequency of recombination between gene pairs on same chromosome as a measure of the distance between genes to map their position on chromosome, was used for the first time by"),
  opts("Sutton and Boveri", "Alfred sturtevant", "Henking", "Thomas Hunt Morgan"), ["B"], None)

q(105, "Sexual Reproduction in Flowering Plants", p("What is the function of tassels in the corn cob ?"),
  opts("To trap pollen grains", "To disperse pollen grains", "To protect seeds", "To attract insects"), ["A"], None)

q(106, "Ecosystem",
  p("Identify the <b>correct</b> statements :",
    "A. Detritivores perform fragmentation.",
    "B. The humus is further degraded by some microbes during mineralization.",
    "C. Water soluble inorganic nutrients go down into the soil and get precipitated by a process called leaching.",
    "D. The detritus food chain begins with living organisms.",
    "E. Earthworms break down detritus into smaller particles by a process called catabolism.",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("B, C, D only", "C, D, E only", "D, E, A only", "A,B,C only"), ["D"], None)

q(107, "Anatomy of Flowering Plants",
  p("Given below are two statements : One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R:</b>",
    "<b>Assertion A :</b> Late wood has fewer xylary elements with narrow vessels.",
    "<b>Reason R :</b> Cambium is less active in winters.",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below :"),
  opts(*AR), ["D"], None)

at(3)

q(108, "Cell Cycle and Cell Division",
  p("The process of appearance of recombination nodules occurs at which sub stage of prophase I in meiosis?"),
  opts("Pachytene", "Diplotene", "Diakinesis", "Zygotene"), ["A"], None)

q(109, "Cell Cycle and Cell Division", p("Which of the following stages of meiosis involves division of centromere ?"),
  opts("Metaphase II", "Anaphase II", "Telophase", "Metaphase I"), ["B"], None)

q(110, "Biotechnology: Principles and Processes",
  p("During the purification process for recombinant DNA technology, addition of chilled ethanol precipitates out"),
  opts("DNA", "Histones", "Polysaccharides", "RNA"), ["A"], None)

q(111, "Morphology of Flowering Plants",
  p("Family fabaceae differs from Solanaceae and Liliaceae. With respect to the stamens, pick out the characteristics specific to family Fabaceae but not found in Solanaceae or Liliaceae."),
  opts("Polydelphous and epipetalous stamens", "Monoadelphous and Monothecous anthers",
       "Epiphyllous and Dithecous anthers", "Diadelphous and Dithecous anthers"), ["D"], None)

q(112, "Sexual Reproduction in Flowering Plants", p("Large, colourful, fragrant flowers with nectar are seen in :"),
  opts("bird pollinated plants", "bat pollinated plants", "wind pollinated plants", "insect pollinated plants"), ["D"], None)

q(113, "Plant Growth and Development",
  p("Spraying of which of the following phytohormone on juvenile conifers helps in hastening the maturity period that leads to early seed production ?"),
  opts("Gibberellic Acid", "Zeatin", "Abscisic Acid", "Indole-3-butyric Acid"), ["A"], None)

q(114, "Morphology of Flowering Plants", p("Axile placentation is observed in"),
  opts("China rose, Beans and Lupin", "Tomato, Dianthus and Pea", "China rose, Petunia and Lemon",
       "Mustard, Cucumber and Primrose"), ["C"], None)

q(115, "Cell Cycle and Cell Division", p("Among eukaryotes, replication of DNA takes place in :"),
  opts("S phase", r"\(\mathrm{G_1}\) phase", r"\(\mathrm{G_2}\) phase", "M phase"), ["A"], None)

q(116, "Photosynthesis in Higher Plants",
  p(r"How many ATP and \(\mathrm{NADPH_2}\) are required for the synthesis of one molecule of Glucose during Calvin cycle?"),
  opts(r"18 ATP and 12 \(\mathrm{NADPH_2}\)", r"12 ATP and 16 \(\mathrm{NADPH_2}\)",
       r"18 ATP and 16 \(\mathrm{NADPH_2}\)", r"12 ATP and 12 \(\mathrm{NADPH_2}\)"), ["A"], None)

at(4)

q(117, "Biotechnology: Principles and Processes",
  p("In gene gun method used to introduce alien DNA into host cells microparticles of ________ metal are used."),
  opts("Zinc", "Tungsten or gold", "Silver", "Copper"), ["B"], None)

q(118, "Biodiversity and Conservation",
  p("The thickness of ozone in a column of air in the atmosphere in measured in terms of :"),
  opts("Decibels", "Decameter", "Kilobase", "Dobson units"), ["D"], None)

q(119, "Molecular Basis of Inheritance", p("Unequivocal proof that DNA is the genetic material was first proposed by :"),
  opts("Alfred Hershey and Martha Chase", "Avery, Macleoid and McCarthy", "Wilkins and Franklin", "Frederick Griffith"),
  ["A"], None)

q(120, "Ecosystem",
  p("In the equation", "GPP − R = NPP", "GPP is Gross Primary Productivity", "NPP is Net Primary Productivity",
    "R here is __________."),
  opts("Respiratory quotient", "Respiratory loss", "Reproductive allocation", "Photosynthetically active radiation"),
  ["B"], None)

q(121, "Molecular Basis of Inheritance",
  p("What is the role of RNA polymerase III in the process of transcription of Eukaryotes ?"),
  opts("Transcription of tRNA, 5srRNA and snRNA", "Transcription of precursor of mRNA", "Transcription of only snRNAs",
       "Transcription of rRNAs (28S, 18S and 5.8S)"), ["A"], None)

q(122, "Plant Growth and Development",
  p("Which micronutrient is required for splitting of water molecule during photosynthesis?"),
  opts("molybdenum", "magnesium", "copper", "manganese"), ["D"], None)

q(123, "Sexual Reproduction in Flowering Plants",
  p("In angiosperm, the haploid, diploid and triploid structures of a fertilized embryo sac sequentially are :"),
  opts("Antipodal, synergids, and primary endosperm nucleus", "Synergids, Zygote and primary endosperm nucleus",
       "Synergids, antipodal and Polar nuclei", "Synergids, Primary endopsperm nucleus and zygote"), ["B"], None)

q(124, "Principles of Inheritance and Variation", p("The phenomenon of pleiotropism refers to"),
  opts("presence of two alleles, each of the two genes controlling a single trait",
       "a single gene affecting multiple phenotypic expression.", "more than two genes affecting a single character",
       "presence of several alleles of a single gene controlling a single crossover."), ["B"], None)

at(5)

q(125, "Respiration in Plants",
  p("Given below are two statements. One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R:</b>",
    "<b>Assertion A :</b> ATP is used at two steps in glycolysis.",
    "<b>Reason R :</b> First ATP is used in converting glucose into glucose-6-phosphate and second ATP is used in conversion of fructose-6- phosphate into fructose -1-6-diphosphate.",
    "In the light of the above statement, choose the <b>correct</b> answer from the options give below:"),
  opts(*AR), ["D"], None)

q(126, "Biomolecules", p("Cellulose does not form blue colour with Iodine because"),
  opts("It is a helical molecule.", "It does not contain complex helices and hence cannot hold iodine molecules.",
       "It breakes down when iodine reacts with it.", "It is a disaccharide."), ["B"], None)

q(127, "Plant Growth and Development", p("Which hormone promotes internode/petiole elongation in deep water rice?"),
  opts("Kinetin", "Ethylene", "2,4-D", r"\(\mathrm{GA_3}\)"), ["B"], None)

q(128, "Molecular Basis of Inheritance", p("Expressed Sequence Tags (ESTs) refers to"),
  opts("All genes that are expressed as proteins.", "All genes whether expressed or unexpressed.",
       "Certain important expressed genes.", "All genes that are expressed as RNA."), ["D"], None)

q(129, "Plant Growth and Development",
  p("Given below are two statements:",
    "Statement I: The forces generated by transpiration can lift a xylem-sized column of water over 130 meters height.",
    "Statement II: Transpiration cools leaf surfaces sometimes 10 to 15 degrees, by evaporative cooling.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts(*[s.replace("Both Statement I and Statement II are incorrect.", "Both Statement I and Statement II are incorrect.")
         for s in ST]), ["D"], None)

q(130, "Biotechnology: Principles and Processes",
  p("Upon exposure to UV radiation, DNA stained with ethidium bromide will show"),
  opts("Bright blue colour", "Bright yellow colour", "Bright orange colour", "Bright red colour"), ["C"], None)

at(6)

q(131, "Biodiversity and Conservation",
  p("The historic Convention on Biological Diversity, 'The Earth Summit' was held in Rio de Janeiro in the year:"),
  opts("1992", "1986", "2002", "1985"), ["A"], None)

q(132, "Photosynthesis in Higher Plants", p("The reaction centre in PS II has an absorption maxima at"),
  opts("700 nm", "660 nm", "780 nm", "680 nm"), ["D"], None)

q(133, "Plant Kingdom",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R:",
    "Assertion A: The first stage of gametophyte in the life cycle of moss is protonema stage.",
    "Reason R: Protonema develops directly from spores produced in capsule.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both A and R are correct but R is NOT the correct explanation of A.", "A is correct but R is not correct.",
       "A is not correct but R is correct.", "Both A and R are correct and R is the correct explanation of A."),
  ["D"], None)

q(134, "Plant Growth and Development",
  p("In tissue culture experiments, leaf mesophyll cells are put in a culture medium to form callus. This phenomenon may be called as :"),
  opts("Dedifferentiation", "Development", "Senescence", "Differentiation"), ["A"], None)

q(135, "Anatomy of Flowering Plants",
  p("Given below are two statements:",
    "Statement I: End arch and exarch are the terms often used for describing the position of secondary xylem in the plant body.",
    "Statement II: Exarch condition is the most common feature of the root system.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are false.", "Statement I is correct but Statement II is false.",
       "Statement I is incorrect but Statement II is true.", "Both Statement I and Statement II are true."),
  ["C"], None)

q(136, "Anatomy of Flowering Plants",
  p("Identify the correct statements:",
    "A. Lenticels are the lens-shaped openings permitting the exchange of gases.",
    "B. Bark formed early in the season is called hard bark.",
    "C. Bark is a technical term that refers to all tissues exterior to vascular cambium.",
    "D. Bark refers to periderm and secondary phloem.",
    "E. Phellogen is single-layered in thickness.",
    "Choose the correct answer from the options given below:"),
  opts("A and D only", "A, B and D only", "B and C only", "B, C and E only"), ["A"], None)

at(7)

q(137, "Plant Growth and Development",
  p("Match List I with List II:",
    table([("A. Cohesion", "I. More attraction in liquid phase"),
           ("B. Adhesion", "II. Mutual attraction among water molecules"),
           ("C. Surface tension", "III. Water loss in liquid phase"),
           ("D. Guttation", "IV. Attraction towards polar surfaces")], "List I", "List II"),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-II, D-I", "A-III, B-I, C-IV, D-II", "A-II, B-I, C-IV, D-III", "A-II, B-IV, C-I, D-III"),
  ["D"], None)

q(138, "Cell Cycle and Cell Division",
  p("Match List I with List II",
    table([("A. M Phase", "I. Proteins are synthesized"),
           ("B. G<sub>2</sub> Phase", "II. Inactive phase"),
           ("C. Quiescent stage", "III. Interval between mitosis and initiation of DNA replication"),
           ("D. G<sub>1</sub> Phase:", "IV. Equational division")], "List I", "List II"),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-II, C-I, D-III", "A-IV, B-I, C-II, D-III", "A-II, B-IV, C-I, D-III", "A-III, B-II, C-IV, D-I"),
  ["B"], None)

q(139, "Principles of Inheritance and Variation",
  p("Which of the following statements are correct about Klinefelter's Syndrome?",
    "A. This disorder was first described by Langdon Down (1866).",
    "B. Such an individual has overall masculine development. However, the feminine development is also expressed.",
    "C. The affected individual is short statured.",
    "D. Physical, psychomotor and mental development is retarded.",
    "E. Such individuals are sterile.",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "B and E only", "A and E only", "A and B only"), ["B"], None)

q(140, "Organisms and Populations",
  p("Given below are two statements:",
    "<b>Statement I:</b> Gause's 'Competitive Exclusion Principle' states that two closely related species competing for the same resources cannot co-exist indefinitely and competitively inferior one will be eliminated eventually.",
    "<b>Statement II:</b> In general, carnivores are more adversely affected by competition than herbivores.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are false.", "Statement I is correct but Statement II is false.",
       "Statement I is incorrect but Statement II is true.", "Both Statement I and Statement II are true."),
  ["B"], None)

at(8)

q(141, "Cell: The Unit of Life", p("How many different proteins does the ribosome consist of?"),
  opts("60", "40", "20", "80"), ["D"], None)

q(142, "Photosynthesis in Higher Plants", p("Which of the following combinations is required for chemiosmosis?"),
  opts("membrane, proton pump, proton gradient, NADP synthase", "proton pump, electron gradient, ATP synthase",
       "proton pump, electron gradient, NADP synthase", "membrane, proton pump, proton gradient, ATP synthase"),
  ["D"], None)

q(143, "Biodiversity and Conservation", p("Which one of the following statements is NOT correct?"),
  opts("Algal blooms caused by excess of organic matter in water improve water quality and promote fisheries.",
       "Water hyacinth grows abundantly in eutrophic water bodies and leads to an imbalance in the ecosystem dynamics of the water body.",
       "The amount of some toxic substances of industrial waste water increases in the organisms at successive trophic levels.",
       "The micro-organisms involved in biodegradation of organic matter in a sewage polluted water body consume a lot of oxygen causing the death of aquatic organisms."),
  ["A"], None)

q(144, "Organisms and Populations",
  p("Match List I with List II:",
    table([("A. Mutualism", "I. +(A), O(B)"),
           ("B. Commensalism", "II. −(A), O(B)"),
           ("C. Amensalism", "III. +(A), −(B)"),
           ("D. Parasitism", "IV. +(A), +(B)")], "List I (Interaction)", "List II (Species A and B)"),
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-I, C-II, D-III", "A-IV, B-III, C-I, D-II", "A-III, B-I, C-IV, D-II", "A-IV, B-II, C-I, D-I"),
  ["A"], None,
  note="Minus signs in List II are missing in the source print (II and III); restored from the standard interactions, which match the printed answer.")

q(145, "Biotechnology: Principles and Processes",
  p("Main steps in the formation of Recombinant DNA are given below. Arrange these steps in a correct sequence.",
    "A. Insertion of recombinant DNA into the host cell.",
    "B. Cutting of DNA at specific location by restriction enzyme.",
    "C. Isolation of desired DNA fragment.",
    "D. Amplification of gene of interest using PCR.",
    "Choose the correct answer from the options given below:"),
  opts("C, A, B, D", "C, B, D, A", "B, D, A, C", "B, C, D, A"), ["B"], None)

at(9)

q(146, "Plant Growth and Development",
  p("Match List I with List II:",
    table([("A. Iron", "I. Synthesis of auxin"),
           ("B. Zinc", "II. Component of nitrate reductase"),
           ("C. Boron", "III. Activator of catalase"),
           ("D. Molybdenum", "IV. Cell elongation and differentiation")], "List I", "List II"),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-III, C-IV, D-I", "A-III, B-I, C-IV, D-II", "A-II, B-IV, C-I, D-III", "A-III, B-II, C-I, D-IV"),
  ["B"], None)

q(147, "Respiration in Plants",
  p("Match List I with List II:",
    table([("A. Oxidative decarboxylation", "I. Citrate synthase"),
           ("B. Glycolysis", "II. Pyruvate dehydrogenase"),
           ("C. Oxidative phosphorylation", "III. Electron transport system"),
           ("D. Tricarboxylic acid cycle", "IV. EMP pathway")], "List I", "List II"),
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-I, D-III", "A-III, B-I, C-II, D-IV", "A-II, B-IV, C-III, D-I", "A-III, B-IV, C-II, D-I"),
  ["C"], None)

q(148, "Plant Kingdom",
  p("Given below are two statements: One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R:</b>",
    "<b>Assertion A:</b> In gymnosperms the pollen grains are released from the microsporangium and carried by air currents.",
    "<b>Reason R:</b> Air currents carry the pollen grains to the mouth of the archegonia where the male gametes are discharged and pollen tube is not formed.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["B"], None)

q(149, "Morphology of Flowering Plants",
  p("Given below are two statements: One is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>",
    "<b>Assertion A:</b> A flower is defined as modified shoot wherein the shoot apical meristem changes to floral meristem.",
    "<b>Reason R:</b> Internode of the shoot gets condensed to produce different floral appendages laterally at successive nodes instead of leaves.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts(*AR), ["D"], None)

at(10)

q(150, "Biomolecules", p("Melonate inhibits the growth of pathogenic bacteria by inhibiting the activity of"),
  opts("Amylase", "Lipase", "Dinitrogenase", "Succinic dehydrogenase"), ["D"], None)

paper.save()
