"""AIPMT 2012 (Mains), 13 May 2012, code A, Biology Q91 - Q120 as printed, from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cmain-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(head, rows):
    out = "<table><thead><tr>" + "".join("<th>%s</th>" % h for h in head) + "</tr></thead><tbody>"
    for r in rows:
        out += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return out + "</tbody></table>"


at(25)

q(91, "Animal Kingdom", p("Which one of the following pairs of animals are similar to each other pertaining to the feature stated against them ?"),
  opts("<i>Pteropus</i> and <i>Ornithorhyncus</i> - Viviparity", "Garden lizard and Crocodile - Three chambered heart",
       "<i>Ascaris</i> and <i>Ancylostoma</i> - Metameric segmentation", "Sea horse and Flying fish - Cold blooded (poikilothermal)"),
  ["D"], "Sea horse and flying fish are cold blooded animals.")

q(92, "Animal Kingdom", p("Which one of the following categories of animals, is correctly described with no single exception in it ?"),
  opts("All reptiles possess scales, have a three chambered heart and are cold blooded (poikilothermal)",
       "All bony fishes have four pairs of gills and an operculum on each side.",
       "All sponges are marine and have collared cells.",
       "All mammals are viviparous and possess diaphragm for breathing"),
  ["C"], "All sponges are marine and have collared cells without any exception.")

q(93, "The Living World",
  p("Which one of the following organisms is scientifically correctly named, correctly printed according to the International Rules of Nomenclature and correctly described ?"),
  opts("<i>Musca domestica</i> - The common house lizard, a reptile",
       "<i>Plasmodium falciparum</i> - A protozoan pathogen causing the most serious type of malaria",
       "<i>Felis tigris</i> - The Indian tiger, well protected in Gir forests.",
       "<i>E.coli</i> - Full name <i>Entamoeba coli</i>, a commonly occurring bacterium in human intestine"),
  ["B"], "<i>Plasmodium falciparum</i> - A protozoan pathogen causes the most serious type of malaria that is falciparum malaria.",
  note="Answer: the printed answer in the solutions is (3) but the answer key (code A) gives (2); (2) is correct because Plasmodium falciparum is the protozoan causing the most serious malaria, as the printed solution itself says, while Musca domestica is the housefly, Felis tigris is not the scientific name of the tiger and E. coli is Escherichia coli.")

q(94, "Cell: The Unit of Life", p("Which one of the following cellular parts is correctly described ?"),
  opts("Thylakoids - flattened membranous sacs forming the grana of chloroplasts",
       "Centrioles - sites for active RNA synthesis",
       "Ribosomes - those on chloroplasts are larger (80s) while those in the cytoplasm are smaller (70s)",
       "Lysosomes - optimally active at a pH of about 8.5"),
  ["A"], "Thylakoids are bag like structure which stacked as coins one above the other and formed grana.")

at(26)

q(95, "Cell Cycle and Cell Division",
  p("Identify the meiotic stage in which the homologous chromosomes separate while the sister chromatids remain associated at their centromeres :"),
  opts("Metaphase I", "Metaphase II", "Anaphase I", "Anaphase II"), ["C"], None)

q(96, "Biomolecules", p("Which one of the following biomolecules is correctly characterised ?"),
  opts("Lecithin - a phosphorylated glyceride found in cell membrane", "Palmitic acid - an unsaturated fatty acid with 18 carbon atoms",
       "Adenylic acid - adenosine with a glucose phosphate molecule",
       "Alanine amino acid - Contains an amino group and an acidic group anywhere in the molecule"),
  ["A"], None)

q(97, "Evolution", p("The idea of mutations was brought forth by :"),
  opts("<b>Hugo do Vries,</b> who worked on evening primrose", "<b>Gregor Mendel,</b> who worked on Pisum <i>sativum</i>",
       "<b>Hardy Weinberg,</b> who worked on allele frequencies in a population",
       "<b>Charles Darwin,</b> who observed a wide variety of organisms during sea voyage"),
  ["A"], "The idea of mutations was brought forth by Hugo do Vries, who worked on evening primrose")

q(98, "Molecular Basis of Inheritance", p("What is it that forms the basis of DNA Fingerprinting ?"),
  opts("The relative proportions of purines and pyrimidines in DNA", "The relative difference in the DNA occurrence in blood, skin and saliva",
       "The relative amount of DNA in the ridges and grooves of the fingerprints.",
       "Satellite DNA occurring as highly repeated short DNA segments"),
  ["D"], "VNTR (Variable Number of Tandom Repeats - Type of satellite DNA) is basis of DNA finger printer.")

q(99, "Principles of Inheritance and Variation",
  p(img(99, 26, (170, 1005, 345, 1190), "a circle showing the inheritance pattern: mother (female) passes the trait to the son and father (male) passes it to the daughter, crossing over"),
    "Represented below is the inheritance pattern of a certain type of traits in humans. Which one of the following conditions could be an example of this pattern ?"),
  opts("Phenylketonuria", "Sickle cell anaemia", "Haemophilia", "Thalassemia"), ["C"], None)

q(100, "Structural Organisation in Animals",
  p(img(100, 27, (170, 135, 570, 340), "a diagrammatic sketch of a connective tissue with cells and fibres labelled A, B, C and D"),
    "Given below is the diagrammatic sketch of a certain type of connective tissue. Identify the parts labelled A, B, C and D, and select the right option about them."),
  opts(*[table(["Part-A", "Part-B", "Part-C", "Part-D"], [r]) for r in (
      ("Macro-phage", "Fibroblast", "Collagen fibres", "Mast cells"),
      ("Mast cell", "Macro-phage", "Fibroblast", "Collagen, fibres"),
      ("Macro-phage", "Collagen fibres", "Fibroblast", "Mast cell"),
      ("Mast cell", "Collagen fibres", "Fibroblast", "Macro-phage"))]),
  ["A"], None)

at(27)

q(101, "Excretory Products and their Elimination",
  p("Which one of the following options gives the correct categorisation of six animals according to the type of nitrogenous wastes (A, B, C), they give out ?"),
  opts(*["A - AMMONOTELIC: %s<br>B - UREOTELIC: %s<br>C - URICOTELIC: %s" % r for r in (
      ("Pigeon, Humans", "Aquatic Amphibia, Lizards", "Cockroach, Frog"),
      ("Frog, Lizards", "Aquatic Amphibia, Humans", "Cockroach, Pigeon"),
      ("Aquatic Amphibia", "Frog, Humans", "Pigeon, Lizards, Cockroach"),
      ("Aquatic Amphibia", "Cockroach, Humans", "Frog, Pigeon, Lizards"))]),
  ["C"], "Those animals who excrete Ammonia are called as Ammonotelic. Eg. Aquatic Amphibia<br>Those animals who excrete Urea are called as Ureotelic. Eg. Frog, Humans<br>Those animals who excrete Uric Acid are called as Uricotelic. Eg. Pigeon, Lizards, Cockroach")

at(28)

q(102, "Structural Organisation in Animals", p("Where do certain symbiotic microorganisms normally occur in human body ?"),
  opts("Caecum", "Oral lining and tongue surface", "Vermiform appendix and rectum", "Duodenum"),
  ["A"], "Caecum is small blind sac which host some symbiotic micro-organism.")

q(103, "Biomolecules", p("Which one of the following pairs of, chemical substances, is correctly categorised ?"),
  opts("Calcitonin and thymosin - Thyroid hormones", "Pepsin and prolactin - Two digestive enzymes secreted in stomach",
       "Troponin and myosin - Complex proteins in striated muscles", "Secretin and rhodopsin - Polypeptide hormones"),
  ["C"], "Troponin is a protein which is found on Actin filament and myosin protein is found in myosin filament. Both Actin and Myosin are complex proteins in striated muscles.")

q(104, "Structural Organisation in Animals", p("The supportive skeletal structures in the human external ears and in the nose tip are examples of :"),
  opts("ligament", "areolar tissue", "bone", "cartilage"), ["D"],
  "Cartilage is a type of connective tissue which is present in human external ears and in the nose tip.")

q(105, "Structural Organisation in Animals",
  p(img(105, 28, (165, 620, 850, 1200), "four sketches of animal tissues: A cuboidal-columnar epithelium block, B glandular epithelium with goblet cells, C connective tissue with fibres and cells, D branched striated cardiac muscle fibres"),
    "The four sketches (A, B, C and D) given below, represent four different types of animal tissues. Which one of these is correctly identified in the options given, along with its correct location and function ?"),
  opts(*[table(["Tissue", "Location", "Function"], [r]) for r in (
      ("(B) Glandular epithelium", "Intestine", "Secretion"),
      ("(C) Collagen fibres", "Cartilage", "Attach skeletal muscles to bones"),
      ("(D) Smooth muscle tissue", "Heart", "Heart contraction"),
      ("(A) Columnar epithelium", "Nephron", "Secretion and absorption"))]),
  ["A"], "The diagramme is given in Biology NCERT book class XII (page-102). Intestinal epithelium is glandular in nature and secretory in function.")

at(29)

q(106, "Excretory Products and their Elimination", p("A fall in glomerular filtration rate (GFR) activates :"),
  opts("juxta glomerular cells to release renin", "adrenal cortex to release aldosterone",
       "adrenal medulla to release adrenaline", "posterior pituitary to release vasopressin"),
  ["A"], "A fall in glomerular blood flow/glomerular blood pressure/GFR can activate the JG cells to release renin which converts Angiotensinogen in blood to Angiotensin I and further angiotensin II. Angiotensin II being powerful vasoconstrictor increases the Glomerular Blood pressure and thereby GFR.")

q(107, "Animal Kingdom", p("Which one of the following characteristics is common both in humans and adult frogs ?"),
  opts("Four - chambered heart", "Internal fertilisation", "Nucleated RBCs", "Ureotelic mode of excretion"),
  ["D"], "Adult frog and human exhibit ureotelism because there excretory waste product is urea.")

q(108, "Human Reproduction",
  p(img(108, 29, (170, 570, 370, 760), "a hollow ball of cells with an inner cell mass at one side, a human embryonic stage"),
    "Identify the human developmental stage shown below as well as the related right place of its occurrence in a normal pregnant woman, and select the right option for the two together."),
  opts(*[table(["Developmental stage", "Site of occurrence"], [r]) for r in (
      ("Late morula", "Middle Part of Fallopian tube"), ("Blastula", "End part of Fallopian tube"),
      ("Blastocyst", "Uterine wall"), ("8 - celled morula", "Starting point of Fallopian tube"))]),
  ["C"], "The diagramme is from Biology NCERT XII (Page - 52). Blastocyst embeds itself in endometrium of uterus and this is called Implantation.")

q(109, "Body Fluids and Circulation", p("Which one of the following human organs is often called the \"graveyard\" of RBCs ?"),
  opts("Gall bladder", "Kidney", "Spleen", "Liver"), ["C"], "Spleen is called graveyard of RBC because it removes dead RBC from the blood.")

q(110, "Human Reproduction", p("The secretory phase in the human menstrual cycle is also called :"),
  opts("luteal phase lasting for about 6 days", "follicular phase lasting for about 6 days",
       "luteal phase and lasts for about 13 days", "follicular phase and lasts for about 13 days"),
  ["C"], "The first phase of human menstrual cycle is called Proliferative phase (Follicular phase), why Second phase of human menstrual cycle is called as secretory phase or luteal phase and it lasts for about 13 days.")

q(111, "Biodiversity and Conservation", p("Select the correct statement about biodiversity :"),
  opts("The desert areas of Rajasthan and Gujarat have a very high level of desert animal species as well as numerous rare animals.",
       "Large scale planting of Bt cotton has no adverse effect on biodiversity.",
       "Western Ghats have a very high degree of species richness and endemism.",
       "Conservation of biodiversity is just a fad pursued by the developed countries."),
  ["C"], "Western ghat is biodiversity rich zone alongth with endemism.")

at(30)

q(112, "Microbes in Human Welfare", p("The domestic sewage in large cities :"),
  opts("has a high BOD as it contains both aerobic and anaerobic bacteria",
       "is processed by aerobic and then anaerobic bacteria in the secondary treatment in Sewage Treatment Plants (STPs)",
       "When treated in STPs does not really require the aeration step as the sewage contains adequate oxygen.",
       "has very high amounts of suspended solids and dissolved salts"),
  ["B"], None)

q(113, "The Living World", p("Which one of the following sets of items in the options 1 - 4 are correctly categorised with one exception in it ?"),
  opts(*[table(["ITEMS", "CATEGORY", "EXCEPTION"], [r]) for r in (
      ("UAA, UAG, UGA", "Stop codons", "UAG"), ("Kangaroo, Koala, Wombat", "Australian marsupials", "Wombat"),
      ("Plasmodium, Cuscuta, Trypanosoma", "Protozoan parasites", "Cuscuta"),
      ("Typhoid, Pneumonia, Diphtheria", "Bacterial diseases", "Diphtheria"))]),
  ["C"], None)

q(114, "Ecosystem",
  p(img(114, 30, (200, 760, 720, 1060), "a food web with lion, owls, foxes, snakes, hawks, garden lizard, mice, grass hopper, sparrow and vegetation/seeds, and unlabelled organisms (a), (b), (c) and (d)"),
    "Identify the likely organisms (a), (b), (c) and (d) in the food web shown below :"),
  opts(*[table(["(a)", "(b)", "(c)", "(d)"], [r]) for r in (
      ("deer", "rabbit", "frog", "rat"), ("dog", "squirrel", "bat", "deer"),
      ("rat", "dog", "tortoise", "crow"), ("squirrel", "cat", "rat", "pigeon"))]),
  ["A"], None)

at(30)

q(115, "Biotechnology and its Applications",
  p("Consider the following four statements (a-d) and select the option which includes all the correct ones only.",
    "(a) Single cell Spirulina can produce large quantities of food rich in protein, minerals, vitamins etc.",
    "(b) Body weight-wise the microorganism <i>Methylophilus methylotrophus</i> may be able to produce several times more proteins than the cows per day",
    "(c) Common button mushrooms are a very rich source of vitamin C",
    "(d) A rice variety has been developed which is <i>very</i> rich in calcium."),
  opts("Statements (c), (d)", "Statements (a), (c) and (d)", "Statements (b), (c) and (d)", "Statements (a), (b)"),
  ["D"], "Spirulina is SCP rich in protein, vitamins &amp; minerals &amp; rice variety rich in iron content.<br>250 grambiomass of Methylophilus methylotrophus produce 25 tonn protein/day while cow of 250 Kg. produces only 200 gm. protein/day.")

at(31)

q(116, "Human Health and Disease",
  p(img(116, 31, (165, 370, 1000, 570), "structural formulae of two molecules: (a) a bicyclic ring with N-CH3, an ester and a benzoate group; (b) a phenol ring with OH groups, a pentyl chain and an unsaturated side chain"),
    "Identify the molecules (a) and (b) shown below and select the right option giving their source and use."),
  opts(*[table(["Molecule", "Source", "Use"], [r]) for r in (
      ("(a) Cocaine", "Erythroxylum coca", "Accelerates the transport of dopamine"),
      ("(b) Heroin", "Cannabis Sativa", "Depressant and slows down body functions"),
      ("(b) Cannabinoid", "Atropa belladona", "Produces hallucinations"),
      ("(a) Morphine", "Papaver somniferum", "Sedative and pain killer"))]),
  ["D"], "The diagramme is given on biology NCERT XII (page - 158-159). Option (a) represents morphine which is obtained from Papaver somnferum. Morphine is used as Sedative and pain killer.")

q(117, "Human Health and Disease", p("Which one of the following statements is correct with respect to immunity ?"),
  opts("Preformed antibodies need to be injected to treat the bite by a viper snake",
       "The antibodies against small pox pathogen are produced by T - lymphocytes",
       "Antibodies are protein molecules, each of which has four light chains",
       "Rejection of a kidney graft is the function of B-lymphocytes"),
  ["A"], "Preformed antibodies need to be injected to treat the bite by a viper snake. It is also a type of Immunisation which is called as passive immunisation.")

at(32)

q(118, "Biotechnology: Principles and Processes",
  p(img(118, 32, (190, 170, 630, 490), "three steps A, B and C of polymerase chain reaction: A double stranded DNA with the region to be amplified, B separated strands with primers bound, C extended new strands"),
    "The figure below shows three steps (A,B,C) of Polymerase Chain Reaction (PCR). Select the option giving correct identification together with what it represents ?"),
  opts("B - Denaturation at a temperature of about 98°C separating the two DNA strands.", "A - Denaturation at a temperature of about 50°C",
       "C - Extension in the presence of heat stable DNA polymerase", "A - Annealing with two sets of primers"),
  ["C"], "Expansion proceeds at 72ºC in the presence of Taq DNA polymerase in PCR")

q(119, "Biotechnology and its Applications", p("The first clinical gene therapy was given for treating :"),
  opts("Diabetes mellitus", "Chicken pox", "Rheumatoid arthritis", "Adenosine deaminase deficiency"), ["D"], None)

q(120, "Biotechnology: Principles and Processes", p("Which one of the following represents a palindromic sequence in DNA ?"),
  opts("5' - GAATTC - 3'<br>3' - CTTAAG - 5'", "5' - CCAATG - 3'<br>3' - GAATCC - 5'",
       "5' - CATTAG - 3'<br>3' - GATAAC - 5'", "5' - GATACC - 3'<br>3' - CCTAAG - 5'"),
  ["A"], "5' - GAATTC - 3'<br>3' - CTTAAG - 5'<br>It is a palindromic sequence of DNA cut by restriction enzyme ECORI.")

paper.save()
