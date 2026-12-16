"""NEET (UG) 2018, code QQ, Biology (Q46 - Q90 as printed, lower half of the Biology block Q46 - Q135), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-cqq-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column I", h2="Column II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


MATCH = "Match the items given in Column I with those in Column II and select the correct option given below:"

at(21)

q(46, "Breathing and Exchange of Gases", p("Which of the following is an occupational respiratory disorder?"),
  opts("Anthracis", "Emphysema", "Botulism", "Silicosis"), ["D"],
  "Silicosis is an occupational respiratory disease caused by crystalline silica dust. Long exposers can give rise to inflammation leading to fibrosis &amp; serious lung damage.")

q(47, "Locomotion and Movement", p("Calcium is important in skeletal muscle contraction because it"),
  opts("binds to troponin to remove the masking of active sites on actin for myosin.",
       "prevents the formation of bonds between the myosin cross bridges and the actin filament.",
       "detaches the myosin head from the actin filament.", "activates the myosin ATPase by binding to it."),
  ["A"], None)

q(48, "Structural Organisation in Animals", p("Which of the following gastric cells indirectly help in erythropoiesis?"),
  opts("Chief cells", "Parietal cells", "Goblet cells", "Mucous cells"), ["B"],
  "The parietal cells secrete HCl and Castle's intrinsic factor. This factor is required for absorption of Vitamin B12. Vitamin B12 is essential for maturation of RBC. So indirectly parietal cells help in erythropoiesis.")

q(49, "Body Fluids and Circulation",
  p(MATCH, table([("a. Fibrinogen", "i. Osmotic balance"), ("b. Globulin", "ii. Blood clotting"),
                  ("c. Albumin", "iii. Defence mechanism")])),
  opts("a-iii, b-ii, c-i", "a-ii, b-iii, c-i", "a-i, b-iii, c-ii", "a-i, b-ii, c-iii"), ["B"], None)

at(22)

q(50, "Locomotion and Movement", p("Which of the following hormones can play a significant role in osteoporosis?"),
  opts("Aldosterone and Prolactin", "Parathyroid hormone and Prolactin", "Estrogen and Parathyroid hormone",
       "Progesterone and Aldosterone"), ["C"],
  "Estrogen is a female sex hormone that promotes the activity of osteoblasts, the bone producing cells. During menopause estrogen level decreases, so that osteoblasts are not able to produce bone effectively. Parathormone maintains calcium level in blood. It causes the bones to release their calcium into the blood. High level of parathormone increases bone dissolution hence causes osteoporosis.")

q(51, "Chemical Coordination and Integration", p("Which of the following is an amino acid derived hormone?"),
  opts("Epinephrine", "Estriol", "Estradiol", "Ecdysone"), ["A"], None)

at(23)

q(52, "Neural Control and Coordination",
  p("Which of the following structures or regions is incorrectly paired with its function?"),
  opts("Medulla oblongata: controls respiration and cardiovascular reflexes.",
       "Corpus callosum: band of fibers connecting left and right cerebral hemispheres.",
       "Hypothalamus: production of releasing hormones and regulation of temperature, hunger and thirst.",
       "Limbic system: consists of fibre tracts that interconnect different regions of brain; controls movement."),
  ["D"],
  "The limbic system lies on both sides of the thalamus. It includes the Hippocampus and the amygdala along with Hypothalamus. Primarily it is related with emotions, motivation, learning &amp; memory.")

q(53, "Neural Control and Coordination", p("The transparent lens in the human eye is held in its place by"),
  opts("ligaments attached to the ciliary body", "smooth muscles attached to the ciliary body",
       "smooth muscles attached to the iris", "ligaments attached to the iris"), ["A"], None)

at(24)

q(54, "Evolution", p("Among the following sets of examples for divergent evolution, select the incorrect option:"),
  opts("Forelimbs of man, bat and cheetah", "Eye of octopus, bat and man", "Brain of bat, man and cheetah",
       "Heart of bat, man and cheetah"), ["B"], None)

q(55, "Human Health and Disease",
  p("In which disease does mosquito transmitted pathogen cause chronic inflammation of lymphatic vessels?"),
  opts("Elephantiasis", "Amoebiasis", "Ringworm disease", "Ascariasis"), ["A"], None)

q(56, "Human Health and Disease", p("Which of the following is not an autoimmune disease?"),
  opts("Psoriasis", "Vitiligo", "Alzheimer's disease", "Rheumatoid arthritis"), ["C"], None)

q(57, "Microbes in Human Welfare", p("Conversion of milk to curd improves its nutritional value by increasing the amount of"),
  opts("Vitamin D", "Vitamin E", "Vitamin B<sub>12</sub>", "Vitamin A"), ["C"], None)

q(58, "Principles of Inheritance and Variation",
  p("Which of the following characteristics represent 'Inheritance of blood groups' in humans?",
    "a. Dominance", "b. Co-dominance", "c. Multiple allele", "d. Incomplete dominance", "e. Polygenic inheritance"),
  opts("b, c and e", "a, c and e", "b, d and e", "a, b and c"), ["D"],
  "Human blood group is an example of (a) dominance: I<sup>A</sup> and I<sup>B</sup> are dominant over I<sup>0</sup>; (b) Codominance: I<sup>A</sup> and I<sup>B</sup> are codominant in respect to each other therefore the blood group is AB; (c) Multiple allele: inheritance of human blood group is controlled by more than two alleles I<sup>A</sup>, I<sup>B</sup>, I<sup>0</sup>.")

at(25)

q(59, "Evolution", p("The similarity of bone structure in the forelimbs of many vertebrates is an example of"),
  opts("Homology", "Adaptive radiation", "Convergent evolution", "Analogy"), ["A"], None)

q(60, "Animal Kingdom", p("Which of the following animals does not undergo metamorphosis?"),
  opts("Earthworm", "Starfish", "Moth", "Tunicate"), ["A"], None)

q(61, "Animal Kingdom", p("Which one of these animals is not a homeotherm?"),
  opts("<i>Macropus</i>", "<i>Psittacula</i>", "<i>Camelus</i>", "<i>Chelone</i>"), ["D"],
  "In this question <i>Psittacula</i> belongs to class Aves. <i>Macropus</i> &amp; <i>Camelus</i> are mammals. Members of class Aves &amp; Mammalia are Homeothermal (warm blooded). <i>Chelone</i> is a reptile &amp; all reptiles are Poikilothermal (Cold blooded).")

q(62, "Structural Organisation in Animals",
  p("Which of the following features is used to identify a male cockroach from a female cockroach?"),
  opts("Presence of a boat shaped sternum on the 9th abdominal segment", "Presence of anal cerci",
       "Forewings with darker tegmina", "Presence of caudal styles"), ["D"], None)

q(63, "Biological Classification", p("Which of the following organisms are known as chief producers in the oceans?"),
  opts("Dinoflagellates", "Euglenoids", "Cyanobacteria", "Diatoms"), ["D"],
  "Chief producers of oceans are diatoms that perform about 50% photosynthesis.")

at(26)

q(64, "Biological Classification", p("Ciliates differ from all other protozoans in"),
  opts("using flagella for locomotion", "having two types of nuclei", "using pseudopodia for capturing prey",
       "having a contractile vacuole for removing excess water"), ["B"], None)

q(65, "Animal Kingdom",
  p("Identify the vertebrate group of animals characterized by crop and gizzard in its digestive system."),
  opts("Amphibia", "Osteichthyes", "Aves", "Reptilia"), ["C"], None)

q(66, "Human Reproduction", p("The amnion of mammalian embryo is derived from"),
  opts("ectoderm and mesoderm", "ectoderm and endoderm", "mesoderm and trophoblast", "endoderm and mesoderm"), ["A"], None)

q(67, "Human Reproduction", p("Hormones secreted by the placenta to maintain pregnancy are"),
  opts("hCG, hPL, progestogens, prolactin", "hCG, progestogens, estrogens, glucocorticoids",
       "hCG, hPL, progestogens, estrogens", "hCG, hPL, estrogens, relaxin, oxytocin"), ["C"], None)

at(27)

q(68, "Reproductive Health", p("The contraceptive 'SAHELI'"),
  opts("blocks estrogen receptors in the uterus, preventing eggs from getting implanted.",
       "is a post-coital contraceptive.", "is an IUD.",
       "increases the concentration of estrogen and prevents ovulation in females."), ["A"], None)

q(69, "Human Reproduction", p("The difference between spermiogenesis and spermiation is."),
  opts("In spermiogenesis spermatids are formed, while in spermiation spermatozoa are formed.",
       "In spermiogenesis spermatozoa are formed, while in spermiation spermatozoa are released from sertoli cells into the cavity of seminiferous tubules.",
       "In spermiogenesis spermatozoa from sertoli cells are released into the cavity of seminiferous tubules, while in spermiation spermatozoa are formed.",
       "In spermiogenesis spermatozoa are formed, while in spermiation spermatids are formed."), ["B"], None)

q(70, "Organisms and Populations", p("In a growing population of a country,"),
  opts("pre-reproductive individuals are more than the reproductive individuals",
       "pre-reproductive individuals are less, than the reproductive individuals.",
       "reproductive and pre-reproductive individuals are equal in number.",
       "reproductive individuals are less than the post-reproductive individuals."), ["A"], None)

at(28)

q(71, "Biodiversity and Conservation",
  p(MATCH, table([("a. Eutrophication", "i. UV-B radiation"), ("b. Sanitary landfill", "ii. Deforestation"),
                  ("c. Snow blindness", "iii. Nutrient enrichment"), ("d. Jhum cultivation", "iv. Waste disposal")])),
  opts("a-ii, b-i, c-iii, d-iv", "a-i, b-ii, c-iv, d-iii", "a-iii, b-iv, c-i, d-ii", "a-i, b-iii, c-iv, d-ii"), ["C"],
  "(a) Nutrient enrichment causes eutrophication in aquatic water body. (b) Sanitary landfill is related with waste disposal. (c) Snow blindness is due to UV-B radiations. (d) Jhum cultivation causes deforestation in north east India.")

q(72, "Human Health and Disease", p("Which part of poppy plant is used to obtain the drug \"Smack\"?"),
  opts("Flowers", "Leaves", "Roots", "Latex"), ["D"], None)

at(29)

q(73, "Organisms and Populations",
  p("Which one of the following population interactions is widely used in medical science for the production of antibiotics?"),
  opts("Commensalism", "Amensalism", "Parasitism", "Mutualism"), ["B"], None)

q(74, "Biodiversity and Conservation", p("All of the following are included in 'Ex-situ conservation' except"),
  opts("Wildlife safari parks", "Seed banks", "Botanical gardens", "Sacred groves"), ["D"], None)

q(75, "Excretory Products and their Elimination",
  p(MATCH, table([("a. Glycosuria", "i. Accumulation of uric acid in joints"),
                  ("b. Gout", "ii. Mass of crystallised salts within the kidney"),
                  ("c. Renal calculi", "iii. Inflammation in glomeruli"),
                  ("d. Glomerular nephritis", "iv. Presence of glucose in urine")])),
  opts("a-iii, b-ii, c-iv, d-i", "a-iv, b-i, c-ii, d-iii", "a-ii, b-iii, c-i, d-iv", "a-i, b-ii, c-iii, d-iv"), ["B"], None)

at(30)

q(76, "Excretory Products and their Elimination",
  p(MATCH, table([("(Function):", "(Part of Excretory System)"), ("a. Ultrafiltration", "i. Henle's loop"),
                  ("b. Concentration of urine", "ii. Ureter"), ("c. Transport of urine", "iii. Urinary bladder"),
                  ("d. Storage of urine", "iv. Malpighian corpuscle"), ("", "v. Proximal convoluted tubule")])),
  opts("a-iv, b-v, c-ii, d-ii", "a-v, b-iv, c-i, d-iii", "a-v, b-iv, c-i, d-ii", "a-iv, b-i, c-ii, d-iii"), ["D"], None)

q(77, "Principles of Inheritance and Variation",
  p("A woman has an X-linked condition on one of her X chromosomes. This chromosome can be inherited by"),
  opts("Only daughters", "Both sons and daughters", "Only grandchildren", "Only sons"), ["B"],
  "X-chromosome of mother can be inherited in both sons and daughters.")

at(31)

q(78, "Molecular Basis of Inheritance",
  p("AGGTATCGCAT is a sequence from the coding strand of a gene. What will be the corresponding sequence of the transcribed mRNA ?"),
  opts("AGGUAUCGCAU", "UCCAUAGCGUA", "ACCUAUGCGAU", "UGGTUTCGCAT"), ["A"],
  "If the coding strand of a gene is AGGTATCGCAT then the sequence of m-RNA is AGGUAUCGCAU in which we can write U instead of T directly.")

q(79, "Human Reproduction",
  p(MATCH, table([("a. Proliferative Phase", "i. Breakdown of endometrial lining"), ("b. Secretory Phase", "ii. Follicular Phase"),
                  ("c. Menstruation", "iii. Luteal Phase")])),
  opts("a-iii, b-ii, c-i", "a-iii, b-i, c-ii", "a-ii, b-iii, c-i", "a-i, b-iii, c-ii"), ["C"], None)

q(80, "Evolution", p("According to Hugo de Vries, the mechanism of evolution is"),
  opts("Multiple step mutations", "Minor mutations", "Phenotypic variations", "Saltation"), ["D"], None)

q(81, "Molecular Basis of Inheritance", p("All of the following are part of an operon except"),
  opts("an operator", "a promoter", "an enhancer", "structural genes"), ["C"], None)

at(32)

q(82, "Cell: The Unit of Life", p("Which of the following events does not occur in rough endoplasmic reticulum?"),
  opts("Protein folding", "Phospholipid synthesis", "Cleavage of signal peptide", "Protein glycosylation"), ["B"], None)

q(83, "Respiration in Plants", p("Which of these statements is incorrect?"),
  opts("Enzymes of TCA cycle are present in mitochondrial matrix.",
       "Oxidative phosphorylation takes place in outer mitochondrial membrane.",
       "Glycolysis operates as long as it is supplied with NAD<sup>+</sup> that can pick up hydrogen atoms.",
       "Glycolysis occurs in cytosol."), ["B"],
  "Oxidative phosphorylation takes place in oxysome that present at inner membrane of mitochondria.")

q(84, "Cell: The Unit of Life", p("Select the incorrect match:"),
  opts("Lampbrush Chromosome - Diplotene bivalents", "Polytene chromosomes - Oocytes of amphibians",
       "Submetacentric chromosomes - L-shaped chromosomes", "Allosomes - Sex chromosomes"), ["B"],
  "Polytene chromosomes are not found in Oocytes of amphibians; actually lampbrush chromosomes are found in Oocytes of amphibians.")

q(85, "Structural Organisation in Animals", p("Which of the following terms describe human dentition"),
  opts("Thecodont, Diphyodont, Homodont", "Pleurodont, Diphyodont, Heterodont", "Pleurodont, Monophyodont, Homodont",
       "Thecodont, Diphyodont, Heterodont"), ["D"], None)

at(33)

q(86, "Neural Control and Coordination", p("Nissl bodies are mainly composed of"),
  opts("Proteins and lipids", "Free ribosomes and RER", "Nucleic acids and SER", "DNA and RNA"), ["B"], None)

q(87, "Cell: The Unit of Life",
  p("Many ribosomes may associate with a single mRNA to form multiple copies of a polypeptide simultaneously. Such strings of ribosomes are termed as"),
  opts("Polysome", "Nucleosome", "Plastidome", "Polyhedral bodies"), ["A"], None)

q(88, "Body Fluids and Circulation",
  p(MATCH, table([("a. Tricuspid valve", "i. Between left atrium and left ventricle"),
                  ("b. Bicuspid valve", "ii. Between right ventricle and pulmonary artery"),
                  ("c. Semilunar valve", "iii. Between right atrium and right ventricle")])),
  opts("a-iii, b-i, c-ii", "a-ii, b-i, c-iii", "a-i, b-ii, c-iii", "a-i, b-iii, c-ii"), ["A"], None)

at(34)

q(89, "Breathing and Exchange of Gases",
  p(MATCH, table([("a. Tidal volume", "i. 2500 - 3000 mL"), ("b. Inspiratory Reserve volume", "ii. 1100 - 1200 mL"),
                  ("c. Expiratory Reserve volume", "iii. 500 - 550 mL"), ("d. Residual volume", "iv. 1000 - 1100 mL")])),
  opts("a-ii, b-ii, c-i, d-iv", "a-iv, b-iii, c-ii, d-i", "a-i, b-iv, c-ii, d-iii", "a-iii, b-i, c-iv, d-ii"), ["D"], None)

q(90, "Breathing and Exchange of Gases",
  p("Which of the following options correctly represents the lung conditions in asthma and emphysema, respectively?"),
  opts("Inflammation of bronchioles; Decreased respiratory surface", "Decreased respiratory surface; Inflammation of bronchioles",
       "Increased respiratory surface; Inflammation of bronchioles", "Increased number of bronchioles; Increased respiratory surface"),
  ["A"], None)

paper.save()
