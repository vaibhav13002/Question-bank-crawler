"""AIPMT 2008 Preliminary, Biology (lower half: Q101 - Q150 as printed), from Easy Biology Class's paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at


def mq(no, chap, qt, o, a, note=None):
    q(no, chap, p(qt), opts(*o), [a], None, **({"note": note} if note else {}))


at(11)
mq(101, "Biomolecules", "A competitive inhibitor of succinic dehydrogenase is :",
   ["\\(\\alpha\\)-ketoglutarate", "malate", "malonate", "oxaloacetate"], "C")
mq(102, "Plant Growth and Development",
   "Senescence as an active developmental cellular process in the growth and functioning of a flowering plant, is indicated in:",
   ["Annual plants", "Floral parts", "Vessels and tracheid differentiation", "Leaf abscission"], "D")

at(12)
mq(103, "Human Reproduction", "Which one of the following statements is incorrect about menstruation?",
   ["At menopause in the female, there is especially abrupt increase in gonadotropic hormones",
    "The beginning of the cycle of menstruation is called menarche",
    "During normal menstruation about 40 ml blood is lost", "The menstrual fluid can easily clot"], "D")
mq(104, "Principles of Inheritance and Variation",
   "Which one of the following conditions in humans is correctly matched with its chromosomal abnormality/linkage?",
   ["Erythroblastosis foetalis — X-linked", "Down syndrome — 44 autosomes + XO",
    "Klinefelter's syndrome — 44 autosomes + XXY", "Colour-blindness — Y-linked"], "C")
mq(105, "Photosynthesis in Higher Plants", "In leaves of C-4 plants malic acid synthesis during CO<sub>2</sub> fixation occurs in:",
   ["bundle sheath", "guard cells", "epidermal cells", "mesophyll cells"], "D")
mq(106, "Evolution", "What is true about the isolated small tribal populations?",
   ["Wrestlers who develop strong body muscles in their life time pass their character on to their progeny",
    "There is no change in population size as they have a large gene pool",
    "There is a decline in population as boys marry girls only from their own tribe",
    "Hereditary disease like colour-blindness do not spread in the isolated population"], "C")
mq(107, "Morphology of Flowering Plants", "The Replum is present in the ovary of flower of:",
   ["sunflower", "pea", "lemon", "mustard"], "D")
mq(108, "Sexual Reproduction in Flowering Plants", "Unisexuality of flowers prevents:",
   ["geitonogamy, but not xenogamy", "autogamy and geitonogamy", "autogamy, but not geitonogamy",
    "both geitonogamy and xenogamy"], "C")
mq(109, "Anatomy of Flowering Plants", "The length of different internodes in a culm of sugarcane is variable because of:",
   ["size of leaf lamina at the node below each internode", "intercalary meristem", "shoot apical meristem",
    "position of axillary buds"], "B")
mq(110, "Biodiversity and Conservation", "Which one of the following is not observed in biodiversity hotspots ?",
   ["Lesser inter-specific competition", "Species richness", "Endemism", "Accelerated species loss"], "A")
mq(111, "Biodiversity and Conservation",
   "Which one of the following is the correct percentage of the two (out of the total of 4) greenhouse gases that contribute to the total global warming ?",
   ["N<sub>2</sub>O 6%, CO<sub>2</sub> 86%", "Methane 20%, N<sub>2</sub>O 18%", "CFCs 14%, Methane 20%",
    "CO<sub>2</sub> 40%, CFCs 30%"], "C")
mq(112, "Cell: The Unit of Life", "The two subunits of ribosome remain united at a critical ion level of :",
   ["magnesium", "calcium", "copper", "manganese"], "A")
q(113, "Reproductive Health",
  p("Given below are four methods (A-D) and their modes of action (1-4) in achieving contraception. Select their correct matching from the four options that follow:",
    "<table><thead><tr><th>Method</th><th>Mode of Action</th></tr></thead><tbody>"
    "<tr><td>(1) The pill</td><td>(a) Prevents sperms reaching cervix</td></tr>"
    "<tr><td>(2) Condom</td><td>(b) Prevents implantation</td></tr>"
    "<tr><td>(3) Vasectomy</td><td>(c) Prevents ovulation</td></tr>"
    "<tr><td>(4) Copper-T</td><td>(d) Semen contains no sperms</td></tr></tbody></table>",
    "Answer codes :"),
  opts("1 = (c), 2 = (d), 3 = (a), 4 = (b)", "1 = (b), 2 = (c), 3 = (a), 4 = (d)",
       "1 = (c), 2 = (a), 3 = (d), 4 = (b)", "1 = (d), 2 = (a), 3 = (b), 4 = (c)"), ["C"], None)

at(13)
mq(114, "Respiration in Plants",
   "The chemiosmotic coupling hypothesis of oxidative phosphorylation proposes that Adenosine Tri-Phosphate (ATP) is formed because:",
   ["A proton gradient forms across the inner membrane",
    "There is a change in the permeability of the inner mitochondrial membrane toward Adenosine Di-Phosphate (ADP)",
    "High energy bonds are formed in mitochondrial proteins",
    "ADP is pumped out of the matrix into the intermembrane space"], "A")
mq(115, "Biotechnology: Principles and Processes", "The linking of antibiotic resistance gene with the plasmid vector became possible with:",
   ["DNA polymerase", "Exonucleases", "DNA ligase", "Endonucleases"], "C")
mq(116, "Plant Growth and Development",
   "The rupture and fractionation do not usually occur in the water column in vessel/tracheids during the ascent of sap because of :",
   ["weak gravitational pull", "transpiration pull", "lignified thick walls", "cohesion and adhesion"], "D")
mq(117, "Evolution", "Thorn of <i>Bougainvillea</i> and tendril of <i>Cucurbita</i> are examples of:",
   ["vestigial organs", "retrogressive evolution", "analogous organs", "homologous organs"], "D")
mq(118, "Biotechnology and its Applications",
   "Consider the following four measures (1-4) that could be taken to successfully grow chickpea in an area where bacterial blight disease is common:<br>"
   "(i) Spray with Bordeaux mixture<br>(ii) Control of the insect vector of the disease pathogen<br>"
   "(iii) Use of only disease-free seeds<br>(iv) Use of varieties resistant to the disease<br>"
   "Which two of the above measures can control the disease?",
   ["(iii) and (iv)", "(i) and (iv)", "(ii) and (iii)", "(i) and (ii)"], "A")
mq(119, "Biodiversity and Conservation", "World Summit on Sustainable Development (2002) was held in:",
   ["Argentina", "South Africa", "Brazil", "Sweden"], "B")
mq(120, "Evolution", "Darwin's Finches are an excellent examples of:",
   ["brood parasitism", "connecting links", "adaptive radiation", "seasonal migration"], "C")
mq(121, "Molecular Basis of Inheritance", "Polysome is formed by:",
   ["a ribosome with several subunits", "ribosomes attached to each other in a linear arrangement",
    "several ribosomes attached to a single mRNA", "many ribosomes attached to a strand of endoplasmic reticulum"], "C")
mq(122, "Molecular Basis of Inheritance",
   "Which one of the following pairs of nitrogenous bases of nucleic acids, is wrongly matched with the category mentioned against it?",
   ["Guanine, Adenine — Purines", "Adenine, Thymine — Purines", "Thymine, Uracil — Pyrimidines",
    "Uracil, Cytosine — Pyrimidines"], "B")
mq(123, "Morphology of Flowering Plants",
   "The fruit is chambered, developed from inferior ovary and has seeds with succulent testa in :",
   ["guava", "cucumber", "pomegranate", "orange"], "C")
mq(124, "Sexual Reproduction in Flowering Plants", "Endosperm is consumed by developing embryo in the seed of:",
   ["pea", "maize", "coconut", "castor"], "A")
mq(125, "Molecular Basis of Inheritance", "In the DNA molecule:",
   ["the proportion of adenine in relation to thymine varies with the organism",
    "there are two strands which run antiparallel one in 5'→ 3' direction and other in 3'→ 5'",
    "the total amount of purine nucleotides and pyrimidine nucleotides is not always equal",
    "there are two strands which run parallel in the 5'→ 3' direction"], "B")

at(14)
q(126, "Neural Control and Coordination",
  p("Given below is a diagrammatic cross section of a single loop of human cochlea:",
    img(126, 14, (230, 225, 445, 365), "cross section of a single loop of the human cochlea with parts labelled A (twice), B, C and D"),
    "Which one of the following options correctly represents the names of three different parts?"),
  opts("D:Sensory hair cells, A:Endolymph, B:Tectorial membrane", "A: Perilymph, B: Tectorial membrane, C: Endolymph",
       "B:Tectorial membrane, C:Perilymph, D:Secretory cells", "C:Endolymph, D:Sensory hair cells, A:Serum"), ["B"], None)
mq(127, "Body Fluids and Circulation",
   "Which type of white blood cells are concerned with the release of histamine and the natural anti-coagulant heparin?",
   ["Eosinophils", "Monocytes", "Neutrophils", "Basophils"], "D")
mq(128, "Biological Classification", "<i>Thermococcus, Methanococcus</i> and <i>Methanobacterium</i> exemplify:",
   ["bacteria whose DNA is relaxed or positively supercoiled but which have a cytoskeleton as well as mitochondria",
    "bacteria that contain a cytoskeleton and ribosomes",
    "archaebacteria that contain protein homologous to eukaryotic core histones",
    "archaebacteria that lack any histones resembling those found in eukaryotes but whose DNA is negatively supercoiled."], "C")
mq(129, "Biodiversity and Conservation", "Which one of the following is being tried in India as a biofuel substitute for fossil fuels?",
   ["<i>Musa</i>", "<i>Aegilops</i>", "<i>Jatropa</i>", "<i>Azadirachta</i>"], "C")
mq(130, "Morphology of Flowering Plants",
   "Dry indehiscent single-seeded fruit formed from bicarpellary, syncarpous, inferior ovary is:",
   ["berry", "cremocarp", "caryopsis", "cypsela"], "D")
mq(131, "Molecular Basis of Inheritance",
   "Which one of the following pairs of codons is correctly matched with their function or the signal for the particular amino acid?",
   ["AUG, ACG — Start/Methionine", "UUA, UCA — Leucine", "GUU, GCU — Alanine", "UAG, UGA — Stop"], "D")
mq(132, "Plant Kingdom",
   "Select one of the following pairs of important features distinguishing <i>Gnetum</i> form <i>Cycas</i> and <i>Pinus</i> and showing affinities with angiosperms:",
   ["perianth and two integuments", "embryo development and apical meristem",
    "absensce of resin duct and leaf venation", "presence of vessel elements and absence of archegonia"], "D")
mq(133, "Animal Kingdom",
   "Earthworms have no skeleton but during burrowing the anterior end becomes turgid and acts as a hydraulic skeleton. It is due to:",
   ["gut peristalsis", "setae", "coelomic fluid", "blood"], "C")
mq(134, "Animal Kingdom", "Which one of the following is the true description about an animal concerned?",
   ["Rat — Left kidney is slightly higher in position than the right one",
    "Cockroach — 10 pairs of spiracles (2 pairs on thorax and 8 pairs on abdomen)",
    "Earthworm — The alimentary canal consists of a sequence of pharynx, oesophagus, stomach, gizzard and intestine",
    "Frog — Body divisible into three regions-head, neck and trunk"], "B")
mq(135, "Human Reproduction", "Which extraembryonic membrane in humans prevents desiccation of the embryo inside the uterus?",
   ["Yolk sac", "Amnion", "Chorion", "Allantois"], "B")
mq(136, "Ecosystem", "About 70% of total global carbon is found in:",
   ["Oceans", "Forests", "Grasslands", "Agroecosystems"], "A")

at(15)
mq(137, "Biotechnology and its Applications", "Human insulin is being commercially produced from a transgenic species of:",
   ["<i>Rhizobium</i>", "<i>Saccharomyces</i>", "<i>Escherichia</i>", "<i>Mycobacterium</i>"], "C")
mq(138, "Cell: The Unit of Life", "Vacuole in a plant cell:",
   ["lacks membrane and contains air", "Lacks membrane and contains water and excretory substances",
    "is membrane-bound and contains storage proteins and lipids",
    "is membrane-bound and contains water and excretory substances"], "D")
mq(139, "Biodiversity and Conservation", "<i>Quercus</i> species are the dominant component in:",
   ["Scrub forests", "Tropical rain forests", "Temperate deciduous forests", "Alpine forests"], "C")
mq(140, "Anatomy of Flowering Plants", "Vascular tissues in flowering plants develop from:",
   ["periblem", "dermatogen", "phellogen", "plerome"], "D")
mq(141, "Biotechnology: Principles and Processes", "Gel electrophoresis is used for:",
   ["construction of recombinant DNA by joining with cloning vectors", "isolation of DNA molecule",
    "cutting of DNA into fragments", "separation of DNA fragments according to their size"], "D")
mq(142, "Chemical Coordination and Integration", "Which one of the following pairs of organs includes only the endocrine glands?",
   ["Thymus and testes", "Adrenal and ovary", "Parathyroid and adrenal", "Pancreas and parathyroid"], "C")
mq(143, "Principles of Inheritance and Variation", "Haploids are more suitable for mutation studies than the diploids. This is because:",
   ["haploids are more abundant in nature than diploids",
    "all mutations, whether dominant or recessive are expressed in haploids",
    "haploids are reproductively more stable than diploids",
    "mutagens penetrate in haploids more effectively than in diploids"], "B")
q(144, "Organisms and Populations",
  p("Consider the following four statements (1-4) about certain desert animals such as kangaroo-rat.",
    "(i) They have dark colour and high rate of reproduction and excrete solid urine",
    "(ii) They do not drink water, breathe at a slow rate to conserve water and have their body covered with thick hairs",
    "(iii) They feed on dry seeds and do not required drinking water",
    "(iv) They excrete very concentrated urine and do not use water to regulate body temperature",
    "Out of these four, which two are correct-"),
  opts("(iii) and (i)", "(i) and (ii)", "(iii) and (iv)", "(ii) and (iii)"), ["C"], None,
  note="Answer: the printed key gives (4), but (3) is correct: kangaroo-rats feed on dry seeds, need no drinking water (iii) and excrete very concentrated urine without using water for temperature regulation (iv); (ii) is false (no thick hair, no slow breathing to save water).")
mq(145, "Animal Kingdom", "Which one of the following is NOT a characteristic of phylum Annelida?",
   ["Pseudocoelom", "Ventral nerve cord", "Closed circulatory system", "Segmentation"], "A")
mq(146, "Chemical Coordination and Integration", "In human adult females oxytocin:",
   ["stimulates pituitary to secrete vasopressin", "causes strong uterine contractions during parturition",
    "is secreted by anterior pituitary", "stimulates growth of mammary glands"], "B")
mq(147, "Body Fluids and Circulation", "The most active phagocytic white blood cells are:",
   ["eosinophils and lymphocytes", "neutrophils and monocytes", "neutrophils and eosinophils",
    "lymphocytes and macrophages"], "B")
mq(148, "Plant Kingdom", "In which one of the following, male and female gametophytes do not have free-living independent existence?",
   ["<i>Polytrichum</i>", "<i>Cedrus</i>", "<i>Pteris</i>", "<i>Funaria</i>"], "B")
mq(149, "Breathing and Exchange of Gases", "What is vital capacity of our lungs?",
   ["Inspiratory reserve volume plus expiratory reserve volume", "Total lung capacity minus residual volume",
    "Inspiratory reserve volume plus tidal volume", "Total lung capacity minus expiratory reserve volume"], "B")
mq(150, "Plant Kingdom", "Which one of the following is hetero-sporous?",
   ["<i>Adiantum</i>", "<i>Equisetum</i>", "<i>Dryoptris</i>", "<i>Salvinia</i>"], "D")

paper.save()
