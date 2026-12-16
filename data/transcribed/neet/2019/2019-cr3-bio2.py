"""NEET (UG) 2019, 5 May, code R3, Biology: upper half (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-cr3-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="List-I", h2="List-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def combo(*rows):
    return opts(*[", ".join("(%s)-(%s)" % (k, v) for k, v in zip("abcd", r)) for r in rows])


at(52)

q(136, "Microbes in Human Welfare", p("Which of the following is a commercial blood cholesterol lowering agent?"),
  opts("Lipases", "Cyclosporin A", "Statin", "Streptokinase"), ["C"], None)

q(137, "Principles of Inheritance and Variation", p("Select the incorrect statement."),
  opts("Human males have one of the sex-chromosome much shorter than other.", "Male fruit fly is heterogametic.",
       "In male grasshoppers, 50% of sperms has no sex-chromosome.",
       "In domesticated fowls sex of progeny depends on the type of sperm rather than egg"),
  ["D"], "Female birds are heterogametic so the progenies depend on the type of egg.")

at(53)

q(138, "Breathing and Exchange of Gases",
  p("Tidal Volume and Expiratory Reserve Volume of an athlete is 500 mL and 1000 mL respectively. What will be his Expiratory Capacity if the Residual Volume is 1200 mL?"),
  opts("2700 mL", "1500 mL", "1700 mL", "2200 mL"), ["B"], None)

q(139, "Human Reproduction", p("Select the correct sequence for transport of sperm cells in male reproductive system."),
  opts("Testis → Epididymis → Vasa efferentia → Vas deferens → Ejaculatory duct → Inguinal canal → Urethra → Urethral meatus",
       "Testis → Epididymis → Vasa efferentia → Rete testis → Inguinal canal → Urethra",
       "Seminiferous tubules → Rete testis → Vasa efferentia → Epididymis → Vas deferens → Ejaculatory duct → Urethra → Urethral meatus",
       "Seminiferous tubules → Vasa efferentia → Epididymis → Inguinal canal → Urethra"),
  ["C"], None)

q(140, "Human Health and Disease",
  p("Colostrum, the yellowish fluid, secreted by mother during the initial days of lactation is very essential to impart immunity to the new born infants because it contains:"),
  opts("Immunoglobulin A", "Natural killer cells", "Monocytes", "Macrophages"), ["A"], None)

q(141, "Sexual Reproduction in Flowering Plants",
  p("In some plants, the female gamete develops into embryo without fertilization. This phenomenon is known as:"),
  opts("Parthenogenesis", "Autogamy", "Parthenocarpy", "Syngamy"), ["A"], None)

at(54)

q(142, "Human Health and Disease",
  p("Identify the correct pair representing the causative agent of typhoid fever and the confirmatory test for typhoid."),
  opts("<i>Salmonella typhi</i> / Widal test", "<i>Plasmodium vivax</i> / UTI test",
       "<i>Streptococcus pneumoniae</i> / Widal test", "<i>Salmonella typhi</i> / Anthrone test"), ["A"], None)

q(143, "Molecular Basis of Inheritance", p("Expressed Sequence Tags (ESTs) refers to:"),
  opts("Novel DNA sequences", "Genes expressed as RNA", "Polypeptide expression", "DNA polymorphism"), ["B"], None)

q(144, "Chemical Coordination and Integration",
  p("Match the following hormones with the respective disease:",
    table([("(a) Insulin", "(i) Addisons disease"), ("(b) Thyroxin", "(ii) Diabetes insipidus"),
           ("(c) Corticoids", "(iii) Acromegaly"), ("(d) Growth Hormone", "(iv) Goitre"),
           ("", "(v) Diabetes mellitus")]),
    "Select the correct option."),
  combo(("ii", "iv", "i", "iii"), ("v", "i", "ii", "iii"), ("ii", "iv", "iii", "i"), ("v", "iv", "i", "iii")), ["D"], None)

at(55)

q(145, "Excretory Products and their Elimination",
  p("Which of the following factors is responsible for the formation of concentrated urine?"),
  opts("Hydrostatic pressure during glomerular filtration.", "Low levels of antidiuretic hormone.",
       "Maintaining hyperosmolarity towards inner medullary interstitium in the kidneys.",
       "Secretion of erythropoietin by Juxtaglomerular complex."), ["C"], None)

q(146, "Reproductive Health", p("Select the hormone-releasing Intra-Uterine Devices."),
  opts("Lippes Loop, Multiload 375", "Vaults, LNG-20", "Multiload 375, Progestasert", "Progestasert, LNG-20"), ["D"], None)

q(147, "Animal Kingdom",
  p("Match the following organisms with respective characteristics:",
    table([("(a) <i>Pila</i>", "(i) Flame cells"), ("(b) <i>Bombyx</i>", "(ii) Comb plates"),
           ("(c) <i>Pleurobrachia</i>", "(iii) Radula"), ("(d) <i>Taenia</i>", "(iv) Malpighian tubules")]),
    "Select the correct option from the following:"),
  combo(("iii", "ii", "iv", "i"), ("iii", "ii", "i", "iv"), ("iii", "iv", "ii", "i"), ("ii", "iv", "iii", "i")), ["C"], None)

at(56)

q(148, "Reproductive Health", p("Which of the following sexually transmitted diseases is not completely curable?"),
  opts("Chlamydiasis", "Gonorrhoea", "Genital warts", "Genital herpes"), ["D"], None)

q(149, "Human Health and Disease", p("Drug called 'Heroin' is synthesized by"),
  opts("nitration of morphine", "methylation of morphine", "acetylation of morphine", "glycosylation of morphine"), ["C"], None)

q(150, "Plant Growth and Development",
  p("What is the site of perception of photoperiod necessary for induction of flowering in plants?"),
  opts("Leaves", "Lateral buds", "Pulvinus", "Shoot apex"), ["A"],
  "Leaves perceive the photoperiod due to which florigen is synthesised in leaves and sent to shoot apical meristem. as a result shoot apical meristem converts into floral meristem.")

q(151, "Evolution",
  p("A gene locus has two alleles A, a. If the frequency of dominant allele A is 0.4, then what will be the frequency of homozygous dominant, heterozygous and homozygous recessive individuals in the population?"),
  opts("0.16 (AA); 0.36 (Aa); 0.48 (aa)", "0.36 (AA); 0.48 (Aa); 0.16 (aa)", "0.16 (AA); 0.24 (Aa); 0.36 (aa)",
       "0.16 (AA); 0.48 (Aa); 0.36 (aa)"), ["D"],
  r"Frequency of dominant allele (p) = 0.4. Applying Hardy-Weinberg equilibrium: p + q = 1, q = 1 - 0.4 = 0.6; "
  r"p<sup>2</sup> + q<sup>2</sup> + 2pq = 1. Frequency of homozygous dominant genotype (p<sup>2</sup> / AA) = (0.4)<sup>2</sup> = 0.16. "
  r"Frequency of heterozygote (2pq / Aa) = 2 &times; 0.4 &times; 0.6 = 0.48. "
  r"Frequency of homozygous recessive genotype (q<sup>2</sup> / aa) = (0.6)<sup>2</sup> = 0.36.")

at(57)

q(152, "Principles of Inheritance and Variation", p("What map unit (Centimorgan) is adopted in the construction of genetic maps?"),
  opts("A unit of distance between genes on chromosomes, representing 50% cross over.",
       "A unit of distance between two expressed genes, representing 10% cross over.",
       "A unit of distance between two expressed genes, representing 100% cross over.",
       "A unit of distance between genes on chromosomes, representing 1% cross over."), ["D"], None)

q(153, "Biomolecules", p("Concanavalin A is:"),
  opts("a pigment", "an alkaloid", "an essential oil", "a lectin"), ["D"], None)

q(154, "Plant Growth and Development", p("<i>Pinus</i> seed cannot germinate and establish without fungal association. This is because"),
  opts("its seeds contain inhibitors that prevent germination.", "its embryo is immature.",
       "it has obligate association with mycorrhizae.", "it has very hard seed coat."), ["C"], None)

q(155, "Principles of Inheritance and Variation",
  p("The frequency of recombination between genes present on the same chromosome as a measure of the distance between genes was explained by:"),
  opts("Sutton Boveri", "T.H. Morgan", "Gregor J. Mendel", "Alfred Sturtevant"), ["D"], None)

at(58)

q(156, "Evolution",
  p("In a species, the weight of newborn ranges from 2 to 5 kg. 97% of the newborn with an average weight between 3 to 3.3 kg survive whereas 99% of the infants born with weights from 2 to 2.5 or 4.5 to 5 kg die. Which type of selection process is taking place?"),
  opts("Cyclical Selection", "Directional Selection", "Stabilizing Selection", "Disruptive Selection"), ["C"], None)

q(157, "Evolution",
  p("Match the hominids with their correct brain size:",
    table([("(a) <i>Homo habilis</i>", "(i) 900cc"), ("(b) <i>Homo neanderthalensis</i>", "(ii) 1350 cc"),
           ("(c) <i>Homo erectus</i>", "(iii) 650-800cc"), ("(d) <i>Homo sapiens</i>", "(iv) 1400cc")]),
    "Select the correct option."),
  combo(("iv", "iii", "i", "ii"), ("iii", "i", "iv", "ii"), ("iii", "ii", "i", "iv"), ("iii", "iv", "i", "ii")), ["D"], None)

q(158, "Locomotion and Movement",
  p("Select the correct option."),
  opts("There are seven pairs of vertebrosternal, three pairs of vertebrochondral and two pairs of vertebral ribs.",
       "8<sup>th</sup>, 9<sup>th</sup> and 10<sup>th</sup> pairs of ribs articulate directly with the sternum.",
       "11<sup>th</sup> and 12<sup>th</sup> pairs of ribs are connected to the sternum with the help of hyaline cartilage.",
       "Each rib is a flat thin bone and all the ribs are connected dorsally to the thoracic vertebrae and ventrally to the sternum."),
  ["A"], None)

at(59)

q(159, "Plant Growth and Development", p("What is the direction of movement of sugars in phloem?"),
  opts("Bi-directional", "Non-multidirectional", "Upward", "Downward"), ["A"], None)

q(160, "Biodiversity and Conservation",
  p("Polyblend, a fine powder of recycled modified plastic, has proved to be a good material for:"),
  opts("making tubes and pipes", "making plastic sacks", "use as a fertilizer", "construction of roads"), ["D"], None)

q(161, "Ecosystem", p("Which of the following ecological pyramids is generally inverted?"),
  opts("Pyramid of biomass in a sea", "Pyramid of numbers in grassland", "Pyramid of energy", "Pyramid of biomass in a forest."),
  ["A"], None)

q(162, "Excretory Products and their Elimination",
  p("Use of an artificial kidney during hemodialysis may result in:",
    "(a) Nitrogenous waste build-up in the body",
    "(b) Non-elimination of excess potassium ions",
    "(c) Reduced absorption of calcium ions from gastro-intestinal tract",
    "(d) Reduced RBC production",
    "Which of the following options is the most appropriate?"),
  opts("(a) and (d) are correct", "(a) and (b) are correct", "(b) and (c) are correct", "(c) and (d) are correct"), ["D"], None)

at(60)

q(163, "Cell: The Unit of Life", p("Which of the following pair of organelles does not contain DNA?"),
  opts("Nuclear envelope and Mitochondria", "Mitochondria and Lysosome", "Chloroplast and Vacuoles", "Lysosomes and Vacuoles"),
  ["D"], None)

q(164, "Biodiversity and Conservation",
  p("Which of the following is the most important cause for animals and plants being driven to extinction?"),
  opts("Alien species invasion", "Habitat loss and fragmentation", "Drought and floods", "Economic exploitation"), ["B"], None)

q(165, "Sexual Reproduction in Flowering Plants", p("What is the fate of the male gametes discharged in the synergid?"),
  opts("One fuses with the egg and other fuses with central cell nuclei.",
       "One fuses with the egg, other(s) degenerate in the synergid.",
       "All fuse with the egg.",
       "One fuses with the egg, other(s) fuse(s) with synergid nucleus."), ["A"], None)

q(166, "Biodiversity and Conservation", p("Which of the following protocols did aim at reducing emission of chlorofluorocarbons into atmosphere?"),
  opts("Geneva Protocol", "Montreal Protocol", "Kyoto Protocol", "Gothenburg Protocol"), ["B"], None)

at(61)

q(167, "Breathing and Exchange of Gases",
  p("Due to increasing air-borne allergens and pollutants, many people in urban areas are suffering from respiratory disorder causing wheezing due to:"),
  opts("reduction in the secretion of surfactant by pneumocytes.", "benign growth on mucous lining of nasal cavity.",
       "inflammation of bronchi and bronchioles.", "proliferation of fibrous tissues and damage of the alveolar walls."),
  ["C"], None)

q(168, "Plant Kingdom",
  p("From evolutionary point of view, retention of the female gametophyte with developing young embryo on the parent sporophyte for some time, is first observed in:"),
  opts("Gymnosperms", "Liverworts", "Mosses", "Pteridophytes"), ["D"], None)

q(169, "Principles of Inheritance and Variation",
  p("What is the genetic disorder in which an individual has an overall masculine development, gynaecomastia, and is sterile?"),
  opts("Down's syndrome", "Turner's syndrome", "Klinefelter's syndrome", "Edward syndrome"), ["C"], None)

q(170, "Molecular Basis of Inheritance",
  p("Which of the following features of genetic code does allow bacteria to produce human insulin by recombinant DNA technology?"),
  opts("Genetic code is specific", "Genetic code is not ambiguous", "Genetic code is redundant", "Genetic code is nearly universal"),
  ["D"],
  "As genetic code is nearly universal means almost all organism will have amino acids coded by same kind of codons as given in checkerboard. So this property is utilised to produce human insulin using bacteria.")

at(62)

q(171, "Microbes in Human Welfare",
  p("Match the following organisms with the products they produce:",
    table([("(a) <i>Lactobacillus</i>", "(i) Cheese"), ("(b) <i>Saccharomyces cerevisiae</i>", "(ii) Curd"),
           ("(c) <i>Aspergillus niger</i>", "(iii) Citric Acid"), ("(d) <i>Acetobacter aceti</i>", "(iv) Bread"),
           ("", "(v) Acetic Acid")]),
    "Select the correct option."),
  combo(("ii", "i", "iii", "v"), ("ii", "iv", "v", "iii"), ("ii", "iv", "iii", "v"), ("iii", "iv", "v", "i")), ["C"], None)

q(172, "Biotechnology: Principles and Processes", p("DNA precipitation out of a mixture of biomolecules can be achieved by treatment with:"),
  opts("Chilled chloroform", "Isopropanol", "Chilled ethanol", "Methanol at room temperature"), ["C"], None)

q(173, "Plant Growth and Development", p("<i>Thiobacillus</i> is a group of bacteria helpful in carrying out:"),
  opts("Denitrification", "Nitrogen fixation", "Chemoautotrophic fixation", "Nitrification"), ["A"], None)

at(63)

q(174, "Cell: The Unit of Life", p("Which of the following statements is not correct?"),
  opts("Lysosomes are formed by the process of packaging in the endoplasmic reticulum.", "Lysosomes have numerous hydrolytic enzymes.",
       "The hydrolytic enzymes of lysosomes are active under acidic pH.", "Lysosomes are membrane bound structures."), ["A"], None)

q(175, "Biotechnology and its Applications", p("Select the incorrect statement."),
  opts("Inbreeding helps in accumulation of superior genes and elimination of undesirable genes.", "Inbreeding increases homozygosity.",
       "Inbreeding is essential to evolve purelines, in any animal.",
       "Inbreeding selects harmful recessive genes that reduce fertility and productivity."), ["D"], None)

q(176, "Structural Organisation in Animals",
  p("Select the correct sequence of organs in the alimentary canal of cockroach starting from mouth:"),
  opts("Pharynx → Oesophagus → Ileum → Crop → Gizzard → Colon → Rectum",
       "Pharynx → Oesophagus → Crop → Gizzard → Ileum → Colon → Rectum",
       "Pharynx → Oesophagus → Gizzard → Crop → Ileum → Colon → Rectum",
       "Pharynx → Oesophagus → Gizzard → Ileum → Crop → Colon → Rectum"), ["B"], None)

at(64)

q(177, "Biomolecules",
  p("Consider the following statements:",
    "(A) Coenzyme or metal ion that is tightly bound to enzyme protein is called prosthetic group.",
    "(B) A complete catalytic active enzyme with its bound prosthetic group is called apoenzyme.",
    "Select the correct option."),
  opts("(A) is false but (B) is true.", "Both (A) and (B) are true.", "(A) is true but (B) is false.", "Both (A) and (B) are false."),
  ["C"], None,
  note="Answer: Resonance's printed answer and key give (4), but (3) is correct: (A) is NCERT's definition of a prosthetic group (true); "
       "(B) is false because the complete catalytically active enzyme with its bound prosthetic group is the holoenzyme, not the apoenzyme. "
       "(In the Hindi text option (3) is a mistranslation duplicating option (4).)")

q(178, "Anatomy of Flowering Plants", p("Which of the statements given below is not true about formation of Annual Rings in trees?"),
  opts("Annual rings are not prominent in trees of temperate region.",
       "Annual ring is a combination of spring wood and autumn wood produced in a year.",
       "Differential activity of cambium causes light and dark bands of tissue - early and late wood respectively.",
       "Activity of cambium depends upon variation in climate."), ["A"], None)

q(179, "Sexual Reproduction in Flowering Plants",
  p("Which one of the following statements regarding post-fertilization development in flowering plants is incorrect?"),
  opts("Ovules develop into embryo sac", "Ovary develops into fruit", "Zygote develops into embryo", "Central cell develops into endosperm"),
  ["A"], None)

q(180, "Biotechnology: Principles and Processes",
  p("Which one of the following equipments is essentially required for growing microbes on a large scale, for industrial production of enzymes?"),
  opts("Bioreactor", "BOD incubator", "Sludge digester", "Industrial oven"), ["A"], None)

paper.save()
