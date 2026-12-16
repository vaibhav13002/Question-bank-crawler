"""AIPMT (CBSE PMT) 2006 Preliminary, Biology Q101 - Q150 (first half of the Biology block), from the EasyBiologyClass
copy of the paper. The source prints no per-question answers: answers come from its end-of-paper Answer Key (page 36),
checked question by question."""
from transcribe.kit import Paper, opts, p

paper = Paper("2006-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at


def Q(no, ch, stem, options, ans, note=None, status=None):
    kw = {}
    if note:
        kw["note"] = note
    if status:
        kw["status"] = status
    q(no, ch, p(stem), opts(*options), [ans], None, **kw)


at(19)
Q(101, "Sexual Reproduction in Flowering Plants",
  "What would be the number of chromosomes in the cells of the aleurone layer in a plant species with 8 chromosomes in its synergids?",
  ["16", "24", "32", "8"], "B")
Q(102, "Morphology of Flowering Plants", "Pineapple (annanas) fruit develops from:",
  ["a unilocular polycarpillary flower", "a multipistillate syncarpous flower",
   "a cluster of compactly borne flowers on a common axis", "a multilocular monocarpillary flower"], "C")
Q(103, "Biotechnology and its Applications",
  "Golden rice is a promising transgenic crop. When released for cultivation, it will help in:",
  ["alleviation of vitamin-A deficiency", "pest resistance", "herbicide tolerance",
   "producing a petrol-like fuel from rice"], "A")
Q(104, "Plant Growth and Development", "Parthenocarpic tomato fruits can be produced by:",
  ["removing androecium of flowers before pollen grains are released",
   "treating the plants with low concentrations of gibberellic acid and auxins",
   "raising the plants from vernalized seeds", "treating the plants with phenylmercuric acetate"], "B")

at(20)
Q(105, "Plant Growth and Development", "How does pruning help in making the hedge dense?",
  ["It induces the differentiation of new shoots from the rootstock", "It frees axillary buds from apical dominance",
   "The apical shoot grows faster after pruning", "It releases wound hormones"], "B")
Q(106, "Biodiversity and Conservation", "The 'blue baby' syndrome results from:",
  ["excess of chloride", "methaemoglobin", "excess of dissolved oxygen", "excess of TDS (Total Dissolved Solids)"], "B")
Q(107, "Organisms and Populations", "Praying mentis is a good example of:",
  ["mullerian mimicry", "warning colouration", "social insects", "camouflage"], "D",
  note="Answer: the source key gives (3) social insects, but (4) is correct: the praying mantis resembles a leaf or twig and blends with its background, which is camouflage (cryptic colouration), not a social insect.")
Q(108, "Chemical Coordination and Integration", "Which one of the following statements is correct?",
  ["Neurons regulate endocrine activity, but not vice versa",
   "Endocrine glands regulate neural activity and nervous system regulates endocrine glands",
   "Neither hormones control neural activity nor the neurons control endocrine activity",
   "Endocrine glands regulate neural activity, but not vice versa"], "B",
  note="Answer: the source key gives (1), but (2) is correct: the nervous and endocrine systems regulate each other (e.g. the hypothalamus controls the pituitary, while thyroid hormones and adrenaline influence neural activity).")
Q(109, "Body Fluids and Circulation",
  "Examination of blood of a person suspected of having anaemia, shows large, immature, nucleated erythrocytes without haemoglobin. Supplementing his diet with which of the following, is likely to alleviate his symptoms?",
  ["Thiamine", "Folic acid and cobalamine", "Riboflavin", "Iron compounds"], "B",
  note="Answer: the source key gives (4), but (2) is correct: large immature nucleated erythrocytes indicate megaloblastic (pernicious) anaemia, caused by deficiency of folic acid and vitamin B12 (cobalamine), not iron.")
Q(110, "Plant Growth and Development",
  "Farmers in a particular region were concerned that pre-mature yellowing of leaves of a pulse crop might cause decrease in the yield. Which treatment could be most beneficial to obtain maximum seed yield?",
  ["Frequent irrigation of the crop", "Treatment of the plants with cytokinins along with a small dose of nitrogenous fertilizer",
   "Removal of all yellow leaves and spraying the remaining green leaves with 2, 4, 5-trichlorophenoxy acetic acid",
   "Application of iron and magnesium to promote synthesis of chlorophyll"], "B",
  note="Answer: the source key gives (4), but (2) is correct: premature yellowing is senescence, which cytokinins delay (with some nitrogen to support the leaves).")

at(21)
Q(111, "Morphology of Flowering Plants", "In which of the following fruits is the edible part the aril?",
  ["Custard apple", "Pomegranate", "Orange", "Litchi"], "D")
Q(112, "Evolution", "Which one of the following aminoacids was not found to be synthesized in Miller's experiment?",
  ["Glycine", "Aspartic acid", "Glutamic acid", "Alanine"], "C")
Q(113, "Organisms and Populations", "Crop plants grown in monoculture are:",
  ["low in yield", "free from intraspecific competition", "characterised by poor root system", "highly prone to pests"], "D")
Q(114, "Biodiversity and Conservation",
  "Montreal protocol which calls for appropriate action to protect the ozone layer from human activities was passed in the year:",
  ["1986", "1987", "1988", "1985"], "B")
Q(115, "Organisms and Populations", "The formula for exponential population growth is:",
  [r"\(\mathrm{dt/dN = rN}\)", r"\(\mathrm{dN/rN = dt}\)", r"\(\mathrm{rN/dN = dt}\)", r"\(\mathrm{dN/dt = rN}\)"], "D")
Q(116, "Ecosystem", "Which one of the following is not used for construction of ecological pyramids?",
  ["Dry weight", "Number of individuals", "Rate of energy flow", "Fresh weight"], "D")
Q(117, "Organisms and Populations", "Niche overlap indicates:",
  ["active co-operation between two species", "two different parasites on the same host",
   "sharing of one or more resources between the two species", "mutualism between two species"], "C",
  note="Answer: the source key gives (2), but (3) is correct: niche overlap means two species share one or more resources, which leads to competition.")
Q(118, "Photosynthesis in Higher Plants", "In photosystem-I, the first electron acceptor is:",
  ["ferredoxin", "cytochrome", "plastocyanin", "an iron-sulphur protein"], "D")

at(23)
Q(119, "Plant Growth and Development",
  "Treatment of seed at low temperature under moist conditions to break its dormancy is called:",
  ["scarification", "vernalization", "chelation", "stratification"], "D")
Q(120, "Principles of Inheritance and Variation",
  "Which one of the following is the most suitable medium for culture of <i>Drosophila melanogaster</i>?",
  ["Moist bread", "Agar agar", "Ripe banana", "Cow dung"], "C")
Q(121, "Biodiversity and Conservation", "Which one of the following is not included under in situ conservation?",
  ["Sanctuary", "Botanical garden", "Biosphere reserve", "National park"], "B")
Q(122, "Molecular Basis of Inheritance",
  "Which antibiotic inhibits interaction between t-RNA and m-RNA during bacterial protein synthesis?",
  ["Erythromycin", "Neomycin", "Streptomycin", "Tetracycline"], "D")
Q(123, "Principles of Inheritance and Variation", "Phenotype of an organism is the result of:",
  ["mutations and linkages", "cytoplasmic effects and nutrition", "environmental changes and sexual dimorphism",
   "genotype and environment interactions"], "D")

at(23)
Q(124, "Biodiversity and Conservation", "Photochemical smog pollution does not contain:",
  ["ozone", "nitrogen dioxide", "carbon dioxide", "PAN (Peroxy Acyl Nitrate)"], "C")

at(24)
Q(125, "Plant Kingdom", "Moss peat is used as a packing material for sending flowers and live plants to distant places because:",
  ["it is easily available", "it is hygroscopic", "it reduces transpiration", "it serves as a disinfectant"], "B")
Q(126, "Anatomy of Flowering Plants", "A common structural feature of vessel elements and sieve tube elements is:",
  ["thick secondary walls", "pores on lateral walls", "presence of P-protein", "enucleate condition"], "D",
  note="Answer: the source key gives (2), but (4) is correct: both mature vessel elements and sieve tube elements lack a nucleus; thick secondary walls belong only to vessels and P-protein only to sieve tubes.")
Q(127, "Biological Classification", "The thalloid body of a slime mould (Myxomycetes) is known as:",
  ["protonema", "<i>Plasmodium</i>", "fruiting body", "mycelium"], "B")
Q(128, "Principles of Inheritance and Variation", "In which mode of inheritance do you expect more maternal influence among the off spring?",
  ["Autosomal", "Cytoplasmic", "Y-linked", "X-linked"], "B")
Q(129, "Morphology of Flowering Plants", "What type of placentation is seen in sweet pea?",
  ["Basal", "Axile", "Free central", "Marginal"], "D")
Q(130, "Morphology of Flowering Plants", "Long filamentous threads protruding at the end of a young cob of maize are:",
  ["anthers", "styles", "ovaries", "hairs"], "B")
Q(131, "Plant Kingdom", "Conifers differ from grasses in the:",
  ["production of seeds from ovules", "lack of xylem tracheids", "absence of pollen tubes",
   "formation of endosperm before fertilization"], "D")

at(25)
Q(132, "Principles of Inheritance and Variation",
  "How many different kinds of gametes will be produced by a plant having the genotype AABbCC?",
  ["Three", "Four", "Nine", "Two"], "D")
Q(133, "Biotechnology and its Applications", "In maize, hybrid vigour is exploited by:",
  ["bombarding the protoplast with DNA", "crossing of two inbreed parental lines",
   "harvesting seeds from the most productive plants", "inducing mutations"], "B")
Q(134, "Cell: The Unit of Life", "Which of the following statements regarding mitochondrial membrane is not correct?",
  ["The outer membrane is permeable to all kinds of molecules",
   "The enzymes of the electron transfer chain are embedded in the outer membrane",
   "The inner membrane is highly convoluted forming a series of infoldings", "The outer membrane resembles a sieve"], "B")
Q(135, "Molecular Basis of Inheritance", "Amino acid sequence, in protein synthesis is decided by the sequence of:",
  ["t-RNA", "m-RNA", "c-DNA", "r-RNA"], "B")
Q(136, "Respiration in Plants",
  "How many ATP molecules could maximally be generated from one molecule of glucose, if the complete oxidation of one mole of glucose to \\(\\mathrm{CO_2}\\) and \\(\\mathrm{H_2O}\\) yields 686 kcal and the useful chemical energy available in the high energy phosphate bond of one mole of ATP is 12 kcal?",
  ["Two", "Thirty", "Fifty seven", "One"], "C",
  note="Answer: the source key gives (2), but (3) is correct: 686 / 12 = 57.2, so a maximum of 57 ATP.")
Q(137, "Biomolecules", "An organic substance bound to an enzyme and essential for its activity is called:",
  ["coenzyme", "holoenzyme", "apoenzyme", "isoenzyme"], "A")
Q(138, "Neural Control and Coordination", "Bowman's glands are found in:",
  ["olfactory epithelium", "external auditory canal", "cortical nephrons only", "juxtamedullary nephrons"], "A")

at(26)
Q(139, "Biological Classification", "The bacterium (<i>Clostridium botulinum</i>) that causes botulism is:",
  ["a facultative anaerobe", "an obligate anaerobe", "a facultative aerobe", "an obligate aerobe"], "B")
Q(140, "Biodiversity and Conservation",
  "Which one of the following is the correctly matched pair of an endangered animal and a National Park?",
  ["Lion — Corbett National Park", "Rhinoceros — Kaziranga National Park", "Wild ass — Dudhwa National Park",
   "Great Indian bustard — Keoladeo National Park"], "B")
Q(141, "Human Health and Disease",
  "A person showing unpredictable moods, outbursts of emotion, quarrelsome behaviour and conflicts with others is suffering from:",
  ["schizophrenia", "borderline personality disorder (BPD)", "mood disorders", "addictive disorders"], "B",
  note="Answer: the source key gives (1), but (2) is correct: unstable moods, emotional outbursts and conflicts with others describe borderline personality disorder; schizophrenia is marked by hallucinations, delusions and disorganised thought.")
Q(142, "Plant Growth and Development", "Sulphur is an important nutrient for optimum growth and productivity in:",
  ["pulse crops", "cereals", "fibre crops", "oilseed crops"], "A", status="NEEDS_REVIEW",
  note="Answer: the source key gives (1) pulse crops; oilseed crops (4) are the usual textbook answer for sulphur demand, and both are defensible, so the printed key is kept and flagged for review.")
Q(143, "Morphology of Flowering Plants",
  "Pentamerous, actinomorphic flowers, bicarpillary ovary with oblique septa, and fruit a capsule or berry, are characteristic features of:",
  ["Asteraceae", "Brassicaceae", "Solanaceae", "Liliaceae"], "C")
Q(144, "Plant Kingdom", "In a moss the sporophyte:",
  ["is partially parasitic on the gametophyte", "produces gametes that give rise to the gametophyte",
   "arises from a spore produced from the gametophyte", "manufactures food for itself, as well as for the gametophyte"], "A")

at(27)
Q(145, "Microbes in Human Welfare", "Curing of tea leaves is brought about by the activity of:",
  ["bacteria", "mycorrhiza", "viruses", "fungi"], "A")
Q(146, "Breathing and Exchange of Gases",
  "People living at sea level have around 5 million RBC per cubic millimeter of their blood whereas those living at an altitude of 5400 metres have around 8 million. This is because at high altitude:",
  ["people get pollution-free air to breathe and more oxygen is available",
   "atmospheric \\(\\mathrm{O_2}\\) level is less and hence more RBCs are needed to absorb the required amount of \\(\\mathrm{O_2}\\) to survive",
   "there is more UV radiation which enhances RBC production", "people eat more nutritive food, therefore more RBCs are formed"], "B")
Q(147, "Evolution", "An important evidence in favour of organic evolution is the occurrence of:",
  ["homologous and vestigial organs", "analogous and vestigial organs", "homologous organs only",
   "homologous and analogous organs"], "A")
Q(148, "Evolution", "Which one of the following is not a living fossil?",
  ["King crab", "<i>Sphenodon</i>", "<i>Archaeopteryx</i>", "<i>Peripatus</i>"], "C")
Q(149, "Organisms and Populations", "Annual migration does not occur in the case of:",
  ["salmon", "Siberian crane", "salamander", "arctic tern"], "C")
Q(150, "Cell: The Unit of Life",
  "A major breakthrough in the studies of cells came with the development of electron microscope. This is because:",
  ["the resolution power of the electron microscope is much higher than that of the light microscope",
   "the resolving power of the electron microscope is 200 – 350 nm as compared to 0.1 – 0.2 nm for the light microscope",
   "electron beam can pass through thick materials, whereas light microscopy requires thin sections",
   "the electron microscope is more powerful than the light microscope as it uses a beam of electrons which has wavelength much longer than that of photons"],
  "A")

paper.save()
