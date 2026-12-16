"""AIPMT (CBSE PMT) 2007 Screening (Preliminary), Biology Q101 - Q150 as printed, from the paper with hints and solutions (easybiologyclass)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at


def Q(no, ch, text, options, ans, **kw):
    q(no, ch, p(text), opts(*options), [ans], None, **kw)


at(11)
Q(101, "The Living World", "ICBN stands for",
  ["International Code of Botanical Nomenclature", "International congress of Biological Names",
   "Indian Code of Botanical Nomenclature", "Indian Congress of Biological Names."], "A")
Q(102, "Biological Classification", "Which pair of the following belongs to Basidiomycetes",
  ["puffballs and Claviceps", "peziza and stink borns", "Morchella and mushrooms", "birds nest fungi and puffballs."], "D")
Q(103, "The Living World", "Biological organisation starts with",
  ["cellular level", "organismic level", "atomic level", "submicroscopic molecular level"], "D")
Q(104, "Biodiversity and Conservation", "Identify the odd combination of the habitat and the particular animal concerned.",
  ["sunderbans - Bengal Tiger", "periyar - Elephant", "Rann of kutch - wild Ass", "Dachigam National park - Snow Leopard."], "D")
Q(105, "Body Fluids and Circulation",
  "If you suspect major deficiency of antibodies in a person to which of the following would you look for confirmatory evidence?",
  ["serum globulins", "fibrinogen in the plasma", "haemocytes", "serum albumins"], "A")
Q(106, "Principles of Inheritance and Variation", "A common test to find the genotype of a hybrid is by",
  [r"crossing of one F<sub>2</sub> progeny with female parent", r"studying the sexual behaviour of F<sub>1</sub> progenies",
   r"crossing of one F<sub>1</sub> progeny with male parent", r"crossing of one F<sub>2</sub> progeny with male parent."], "C")
Q(107, "Molecular Basis of Inheritance", "The okazaki fragments in DNA chain growth",
  ["polymerize in the 3' - to - 5' direction and forms replication fork",
   "prove semi-conservative nature of DNA replication",
   "polymerize in the 5' - to - 3' direction and explain 3' - to - 5' DNA replication", "result in transcription."], "C")
Q(108, "Evolution", "Which one of the following statement is correct?",
  ["there is no evidence of the existence of gills during embryogenesis of mammals",
   "all plant and animal cells are totipotent", "ontogeny repeats phylogeny", "stem cells are specialize cells."], "C")
Q(109, "Microbes in Human Welfare",
  "In which one of the following the BOD (Biochemical Oxygen Demand) of sewage (s), distillery effluent (DE), paper mill effluent (PE) and sugar mill effluent (SE) have been arranged in ascending order?",
  ["SE &lt; PE &lt; S &lt; DE", "PE &lt; S &lt; SE &lt; DE", "S &lt; DE &lt; PE &lt; SE", "SE &lt; S &lt; PE &lt; DE."], "B")
Q(110, "Evolution", "The concept of chemical evolution is based on",
  ["interaction of water, air and clay under intense heat", "effect of solar radiation on chemicals",
   "possible orgin of life by combination of chemicals under suitable environmental conditions",
   "crystallization of chemicals."], "C")
Q(111, "Sexual Reproduction in Flowering Plants", "Which one of the following is surrounded by a callose wall?",
  ["male gamete", "egg", "pollen grain", "microspore mother cell"], "D")
Q(112, "Microbes in Human Welfare", "Probiotics are",
  ["cancer inducing microbes", "new kind of food allergens", "live microbial food supplement", "safe antibiotics."], "C")
Q(113, "Biodiversity and Conservation", "One of endangered species of Indian medicinal plants is that of",
  ["ocimum", "garlic", "nepenthes", "podophyllum"], "D")
Q(114, "Animal Kingdom", "What is true about Nereis, scorpion, cockroach and silver fish ?",
  ["they all posses dorsal heart", "none of them is aquatic", "they all belong to the same phylum",
   "they all have jointed paired appendages"], "A")
Q(115, "The Living World", "The living organisms can be unexceptionally distinguished from the non-living things on the basis of their ability for",
  ["interaction with the environment and progressive evolution", "reproduction", "growth and movement",
   "responsiveness to touch."], "B")

at(12)
Q(116, "Excretory Products and their Elimination", "A person who is one along hunger strike and is surviving only on water, will have",
  ["less amino acids in his urine", "more glucose in his blood", "less urea in his urine", "more sodium in his urine ."], "C")
Q(117, "Molecular Basis of Inheritance", "The length of DNA molecule greatly exceeds the dimensions of the nucleus in eukaryotic cells. How is this DNA accommodated?",
  ["super-coiling in nucleosomes", "DNase digestion", "through elemination of repititive DNA", "deletion of non-essential genes."], "A")
Q(118, "Molecular Basis of Inheritance", "A sequential expression of a set of human genes",
  ["messenger RNA", "DNA sequence", "ribosome", "transfer RNA."], "B")
Q(119, "Ecosystem", "In a coal fired power plant electrostatic precipitators are installed to control emission of",
  [r"NO<sub>x</sub>", "SPM", "CO", r"SO<sub>2</sub>"], "B",
  note="Syllabus: Environmental Issues (not in the NEET 2026 syllabus)")
Q(120, "Cell: The Unit of Life", "Select the wrong statement fom the following.",
  ["Both chloroplasts and mitochondria have an internal compartment, the thylakoid space bounded by teh thylakoid membrane",
   "Both chloroplasts and mitochondria contain DNA", "The chloroplasts are generally much large than mitochondria",
   "Both chloroplasts and mitochondria contain an inner and an outer membrane."], "A")
Q(121, "Organisms and Populations", "Geometric representation of age structure is a characteristic of",
  ["population", "landscape", "ecosystem", "biotic community."], "A")
Q(122, "Molecular Basis of Inheritance",
  "During transcription, RNA polymerase holoenzyme binds to a gene promoter and assumes a saddle-like structure, what is it's DNA-binding sequence?",
  ["AATT", "CACC", "TATA", "TTAA"], "C",
  note="Answer: the printed solution gives (a), but the DNA-binding sequence of the promoter is the TATA box, which is option (c) (the solution itself says 'TATA box'); (c) is correct.")
Q(123, "Plant Growth and Development", "A plant requires magnesium for",
  ["protein synthesis", "chlorophyll synthesis", "cell wall development", "holding cells together."], "B")
Q(124, "Plant Kingdom", "In the prothallus of a vascular cryptogam, the antherozoids and eggs mature a different times. As a result",
  ["there is high degree of sterility", "one can conclude that the plant is apomictic", "self-fertilization is prevented",
   "there is no change in success rate of fertilization"], "C")
Q(125, "Biological Classification", "Ergot of rye is caused by a species of",
  ["uncimula", "ustilago", "claviceps", "phytophthora."], "C")
Q(126, "Evolution", "The finches of Galapagos islands provide an evidence in favour of",
  ["evolution due to mutation", "retrogressive evolution", "biogeographical evolution", "special creation ."], "C")
Q(127, "Biological Classification", "Which one of the following is a slime mould?",
  ["physarum", "Thiobacillus", "Anabaena", "Rhizopus."], "A")
Q(128, "Organisms and Populations",
  "The population of an insect species shows an explosive increase in numbers during rainy season followed by its disappearance at the end of the season. What does this show?",
  ["the food plants mature and die at the end of the rainy season", "its population growth curve is of J-type",
   "the population of its predators increases enormously", "S-shaped or sigmoid growth of this insect."], "B")
Q(129, "Plant Growth and Development", "Which of the following is a flowering plant with nodules containing filamentous nitrogen-fixing micro-organism",
  ["crotalaria juncea", "cycas revoluta", "cicer arietinum", "casuarina equisetifolia"], "D")
Q(130, "Biodiversity and Conservation", "Which one of the following is being utilized as a source of biodiesel in the Indian countryside?",
  ["betroot", "sugarcane", "pongamia", "euphorbia"], "C")
Q(131, "Anatomy of Flowering Plants", "For a critical study of secondary growth in plants. which one of the folowing pairs is suitable?",
  ["teak and pine", "deodar and fern", "wheat and maiden hair fern", "sugarcane and sunflower."], "A")
Q(132, "Structural Organisation in Animals", "Which one of the following is a fat-soluble vitamin and its related deficiency disease?",
  ["Retinol - Xerophtahalmia", "Cobalamine - Beri-beri", "Calciferol - Pellagra", "A scorbic acid - Scurvy."], "A")

at(13)
Q(133, "Plant Growth and Development",
  "Two cells A and B are contiguous. Cell A has osmotic pressure 10 atm, turgor pressure 7 atm and diffusion pressure deficit 3 atm. Cell B has osmotic pressure 8 atm, turgor pressure 3 atm and diffusion pressure deficit 5 atm. The result will.",
  ["no movement of water", "equilibrium between the two", "movement of water from cell A to B.", "movement of water from cell B to A."], "C")
Q(134, "Structural Organisation in Animals", "In which one of the following preparations are your likely to come across cell junctions most frequently ?",
  ["thrombocytes", "tendon", "hyaline cartilage", "ciliated epithelium."], "D")
Q(135, "Plant Kingdom", "If you are asked to classify the various algae into distnct groups, which of the following characters you should choose?",
  ["nature of stored food materials in the cell", "structural organization of thallus",
   "chemical comppsition of the cell wall", "types of pigments present in the cell."], "D")
Q(136, "Biomolecules", "About 98 percent of the mass of every living organism is composed of just six element including carbon, hydrogen, nitrogen, oxygen and",
  ["sulphur and magnesium", "magnesium and sodium", "calcium and phosphorus", "phosphorus and sulphur."], "C")
Q(137, "Plant Growth and Development", "Which one of the following statements is correct?",
  ["Both Azotobacter and Rhizobium fix atmospheric nitrogen in root nodules of plants.",
   "Cyanobacteria such as Anabaena and Nostoc are important mobilizers of phosphates and for plant nutrition in soil",
   "At present it is not possible to grow maize without chemical fertilizers",
   "Extensive use of chemical fertilizers may lead to eutrophication of nearby water bodies."], "D")
Q(138, "Principles of Inheritance and Variation", "In the hexaploid wheat, the haploid (n) and basic (x) numbers of chromosomes are",
  ["n = 21 and x = 21", "n = 21 and x = 14", "n = 21 and x = 7", "n = 7 and x = 21."], "C")
Q(139, "Anatomy of Flowering Plants", "Passage cells are thin walled cells found in",
  ["phloem elements that serve as entry points for substance for transport ot other plant parts",
   "testa of seeds to enable emergence of growing embryonic axis during seed germination",
   "central region of style through which the pollen tube grows towards the ovary",
   "endodermis of roots facilitating rapid transport of water from cortex to pericycle."], "D")
Q(140, "Animal Kingdom", "What is common between parrot, platypus and kangaroo?",
  ["toothless jaws", "functional post-end tail", "ovoparity", "homoiothermy"], "D")
Q(141, "Neural Control and Coordination", "Bowman's glands are located in the",
  ["anterior pituitary", "female reproductive system of cockroach", "olfactory epithelium of our nose",
   "proximal end of uriniferous tubles."], "C")
Q(142, "Microbes in Human Welfare", "Which one of the following pairs is wrongly matched ?",
  ["yeast - ethanol", "streptomycetes - antibiotic", "coliforms - vinegar", "methanogens - gobar gas."], "C")
Q(143, "Human Reproduction", "Which part of ovary in mammals acts as an endocrine gland after ovulation ?",
  ["stroma", "germinal epithelium", "vetelline membrane", "Graafian follicle."], "D")
Q(144, "Plant Growth and Development", "Opening of floral buds into flowers, is a type of",
  ["autonomic movement of variation", "paratonic movement of growth", "autonomic movement of growth", "autonomic movement of locomotion."], "C")
Q(145, "Animal Kingdom", "Which one of the following is a matching pair of a body feature and the animal possessing it ?",
  ["ventral central nervous system - Leech", "Pharyngeal gill slits absent in embryo - Chamaeleon",
   "ventral heart - Scorpion", "post-end tail - Octopus."], "A")
Q(146, "Respiration in Plants",
  "All enzymes of TCA cycle are located in the mitochondrial matrix except one which is located in inner mitochondrial membranes in eukaryotes and in cytosol in prokaryotes. This enzyme is",
  ["isocitrate dehydrogenase", "malate dehydrogenase", "succinate dehydrogenase", "lactate dehydrogenase."], "C")

at(14)
Q(147, "Photosynthesis in Higher Plants", "The first acceptor of electrons from an excited chlorophyll molecule of photosystem II is",
  ["iron-sulphur protein", "ferredoxin", "quinone", "cytochrome"], "C")
Q(148, "Plant Growth and Development", "Differentiation of organs and tissues in a developing organism, is associated with",
  ["differential expression of genes", "lethal mutations", "deletion of genes", "developmental mutations."], "A")
Q(149, "Biological Classification", "Which one of the following statements about mycoplasma is wrong ?",
  ["They are pleomorphic", "They are sensitive to penicillin", "They cause diseases in plants", "They are also called PPLO."], "B")
Q(150, "Animal Kingdom", "Which one of the following pairs is mismatched?",
  ["Apis indica - honey", "kenia lacca - lac", "Bombyx mori - silk", "Pila globosa - pearl"], "D")

paper.save()
