"""AIPMT (CBSE PMT) 2005 Preliminary, Biology, Q101 - Q150 as printed, from the Easy Biology Class paper with answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2005-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column-I", h2="Column-II"):
    out = "<table><thead><tr><th></th><th>%s</th><th></th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr>%s%s</tr>" % (a, b)
    return out + "</tbody></table>"


at(21)

q(101, "Cell: The Unit of Life", p("The main organelle involved in modification and routing of newly synthesized proteins to their destinations is :"),
  opts("mitochondria", "endoplasmic reticulum", "lysosome", "chloroplast"), ["B"], None)

q(102, "Evolution",
  p("There are two opposing views about origin of Modern man. According to one view Homo erectus in Asia were the ancestors of modern man. A study of variations of DNA however suggested African origin of Modern man. What kind of observation on DNA variation could suggest this ?"),
  opts("Greater variation in Africa than in Asia", "Variation only in Asia and no variation in Africa", "Greater variation in Asia than in Africa",
       "Similar variation in Africa and Asia"), ["A"], None,
  note="Answer: the source key gives (3), but (1) is correct: a population that has existed longest (Africa, the proposed origin) has accumulated the greater DNA variation, so greater variation in Africa than in Asia suggests African origin.")

q(103, "Biotechnology and its Applications", p("The world's highly prized wool yielding 'Pashmina' breed is :"),
  opts("sheep", "goat", "goat-sheep cross", "Kashmir sheep-Afghan sheep cross"), ["B"], None,
  note="Syllabus: Animal husbandry (covered under Biotechnology and its Applications).")

q(104, "Human Reproduction", p("Grey crescent is the area :"),
  opts("at the point of entry of sperm into ovum", "just opposite to the site of entry of sperm into ovum", "at the animal pole", "at the vegetal pole"),
  ["B"], None)

q(105, "Photosynthesis in Higher Plants", p("Photosynthesis in C<sub>4</sub> plants is relatively less limited by atmospheric CO<sub>2</sub> levels because :"),
  opts("four carbon acids are the primary initial CO<sub>2</sub> fixation products", "the primary fixation of CO<sub>2</sub> is mediated via PEP carboxylase",
       "effective pumping of CO<sub>2</sub> into bundle sheath cells", "RUBISCO in C<sub>4</sub> plants has higher affinity for CO<sub>2</sub>"),
  ["B"], None)

q(106, "Cell Cycle and Cell Division", p("At what stage of the cell cycle are histone proteins synthesized in a eukaryotic cell ?"),
  opts("During entire prophase", "During telophase", "During S-phase", "During G<sub>2</sub> stage of prophase"), ["C"], None)

at(23)

q(107, "Biological Classification", p("There exists a close association between the alga and the fungus within a lichen. The fungus :"),
  opts("fixes the atmospheric nitrogen for the alga", "provides protection, anchorage and absorption for the alga", "provides food for the alga",
       "releases oxygen for the alga"), ["B"], None)

q(108, "Microbes in Human Welfare", p("For retting of jute the fermenting microbe used is :"),
  opts("<i>Helicobactor pylori</i>", "Methophilic bacteria", "<i>Streptococcus lactin</i>", "Butyric acid bacteria"), ["D"], None)

q(109, "Cell: The Unit of Life",
  p("A student wishes to study the cell structure under a light microscope having 10X eyepiece and 45X objective. He should illuminate the object by which one of the following colours of light so as to get the best possible resolution ?"),
  opts("Yellow", "Green", "Blue", "Red"), ["C"], None)

q(110, "Excretory Products and their Elimination", p("The net pressure gradient that causes the fluid to filter out of the glomeruli into the capsule is :"),
  opts("20 mm Hg", "75 mm Hg", "30 mm Hg", "50 mm Hg"), ["A"], None)

q(111, "Organisms and Populations", p("At which latitude, heat gain through insolation approximately equals heat loss through terrestrial radiation ?"),
  opts(r"66° North and South", r"\(22\frac{1}{2}\)° North and South", r"40° North and South", r"\(42\frac{1}{2}\)° North and South"), ["C"], None)

q(112, "Principles of Inheritance and Variation",
  p("A man and a woman, who do not show any apparent signs of a certain inherited disease, have seven children (2 daughters and 5 sons). Three of the sons suffer from the given disease but none of the daughters are affected. Which of the following mode of inheritance do you suggest for this disease ?"),
  opts("Autosomal dominant", "Sex-linked dominant", "Sex-limited recessive", "Sex-linked recessive"), ["D"], None)

at(24)

q(113, "Excretory Products and their Elimination", p("In Ornithine cycle, which of the following wastes are removed from the blood ?"),
  opts("Urea and urine", "Ammonia and urea", r"CO<sub>2</sub> and ammonia", r"CO<sub>2</sub> and urea"), ["C"], None)

q(114, "Molecular Basis of Inheritance", p("Telomerase is an enzyme which is a :"),
  opts("repetitive DNA", "RNA", "simple protein", "ribonucleoprotein"), ["D"], None)

q(115, "Molecular Basis of Inheritance",
  p("During transcription holoenzyme RNA polymerase binds to a DNA sequence and the DNA assumes a saddle like structure at that point. What is that sequence called ?"),
  opts("CAAT box", "GGTT box", "AAAT box", "TATA box"), ["D"], None)

q(116, "Cell Cycle and Cell Division", p("Centromere is required for :"),
  opts("transcription", "crossing over", "cytoplasmic cleavage", "movement of chromosomes towards poles"), ["D"], None)

q(117, "Human Health and Disease", p("Damage to thymus in a child may lead to :"),
  opts("a reduction in haemoglobin content of blood", "a reduction in stem cell production", "loss of antibody mediated immunity",
       "loss of cell mediated immunity"), ["D"], None)

q(118, "Biodiversity and Conservation", p("Prolonged liberal irrigation of agricultural fields is likely to create the problem of :"),
  opts("acidity", "aridity", "metal toxicity", "salinity"), ["D"], None)

q(119, "Photosynthesis in Higher Plants", p("Chlorophyll in chloroplasts is located in :"),
  opts("grana", "pyrenoid", "stroma", "both (1) and (3)"), ["A"], None)

at(25)

q(120, "Biotechnology and its Applications", p("Three crops that contribute maximum to global food grain production are :"),
  opts("wheat, rice and maize", "wheat, maize and sorghum", "rice, maize and sorghum", "wheat, rice and barley"), ["A"], None)

q(121, "Biotechnology and its Applications", p("Genes for cytoplasmic male sterility in plants are generally located in :"),
  opts("mitochondrial genome", "cytosol", "chloroplast genome", "nuclear genome"), ["A"], None)

q(122, "Biotechnology: Principles and Processes", p("Which one of the following hydrolyses internal phosphodiester bonds in a polynucleotide chain ?"),
  opts("Lipase", "Exonuclease", "Endonuclease", "Protease"), ["C"], None)

q(123, "Plant Kingdom",
  p("Match items in column-I with those in column-II.",
    table([("<td>A</td><td>Peritrichous flagellation</td>", "<td>1</td><td><i>Ginkgo</i></td>"),
           ("<td>B</td><td>Living fossil</td>", "<td>2</td><td><i>Macrocystes</i></td>"),
           ("<td>C</td><td>Rhizophore</td>", "<td>3</td><td><i>Escherichia coli</i></td>"),
           ("<td>D</td><td>Smallest flowering plant</td>", "<td>4</td><td><i>Selaginella</i></td>"),
           ("<td>E</td><td>Largest perennial alga</td>", "<td>5</td><td><i>Wolffia</i></td>")]),
    "Select the correct answer from the following :"),
  opts("A-2, B-1, C-3, D-4, E-5", "A-5, B-3, C-2, D-5, E-1", "A-1, B-2, C-5, D-3, E-2", "A-3, B-1, C-4, D-5, E-2"), ["D"], None,
  note="Mixed topics (bacteria, gymnosperm, pteridophyte, angiosperm, alga); placed under Plant Kingdom.")

q(124, "Biotechnology and its Applications", p("The name of Norman Borlaug is associated with :"),
  opts("Green revolution", "Yellow revolution", "White revolution", "Blue revolution"), ["A"], None)

q(125, "Body Fluids and Circulation", p("G-6-P dehydrogenase deficiency is associated with haemolysis of :"),
  opts("lymphocytes", "RBCs", "platelets", "leucocytes"), ["B"], None)

at(26)

q(126, "Sexual Reproduction in Flowering Plants", p("In which one pair both the plants can be vegetatively propagated by leaf pieces ?"),
  opts("<i>Bryophyllum</i> and <i>Kalanchoe</i>", "<i>Chrysanthemum</i> and <i>Agave</i>", "<i>Agave</i> and <i>Kalanchoe</i>",
       "<i>Asparagus</i> and <i>Bryophyllum</i>"), ["A"], None)

q(127, "Biodiversity and Conservation", p("According to IUCN red list what is the status of red Panda (<i>Athurus fulgens</i>) ?"),
  opts("Vulnerable species", "Critically endangered species", "Extinct species", "Endangered species"), ["D"], None)

q(128, "Body Fluids and Circulation",
  p("Which of the following substances, if introduce in the blood stream, would cause coagulation, at the site of its introduction ?"),
  opts("Fibrinogen", "Prothrombin", "Heparin", "Thromboplastin"), ["D"], None)

q(129, "Molecular Basis of Inheritance",
  p("<i>E. coli</i> cells with a mutated Z gene of the lac operon cannot grow in medium containing only lactose as the source of energy because :"),
  opts("in the presence of glucose, <i>E. coli</i> cells do not utilize lactose", "they cannot transport lactose from the medium into the cell",
       "the lac operon is constitutively active in these cells", r"they cannot synthesize functional \(\beta\)-galactosidase"), ["D"], None)

q(130, "Plant Kingdom", p("Top-shaped multiciliate male gametes and the mature seed which bears only one embryo with two cotyledons, are characteristic features of :"),
  opts("polypetalous angiosperms", "gamopetalous angiosperms", "conifers", "cycads"), ["D"], None)

q(131, "Biotechnology: Principles and Processes", p("Production of a human protein in bacteria by genetic engineering is possible because :"),
  opts("bacterial cell can carry out the RNA splicing reactions", "the human chromosome can replicate in bacterial cell",
       "the mechanism of gene regulation is identical in humans and bacteria", "the genetic code is universal"), ["D"], None)

at(27)

q(132, "Animal Kingdom", p("From the following statements select the wrong one :"),
  opts("millepedes have two pairs of appendages in each segment of the body", "prawn has two pairs of antennae",
       "animals belonging to phylum-Porifera are exclusively marine", "nematocysts are characteristic of the phylum - Cnidaria"),
  ["C"], None,
  note="Answer: the source key gives (2), but (3) is correct: prawns do have two pairs of antennae (statement 2 is true), while sponges are not exclusively marine (<i>Spongilla</i> is a freshwater sponge).")

q(133, "Biomolecules", p("Nucleotide are building blocks of nucleic acids, nucleotide is a composite molecule formed by :"),
  opts("(base-sugar-phosphate)<sub>n</sub>", "base-sugar-OH", "base-sugar-phosphate", "sugar-phosphate"), ["C"], None)

q(134, "Biodiversity and Conservation", p("More than 70% of world's freshwater is contained in :"),
  opts("Antarctica", "Glaciers and Mountains", "Greenland", "Polar ice"), ["D"], None)

q(135, "Biodiversity and Conservation", p("Which one of the following pairs is mismatched ?"),
  opts(r"Biomass burning — release of CO<sub>2</sub>", r"Fossil fuel burning — release of CO<sub>2</sub>", "Nuclear power — radioactive wastes",
       "Solar energy — green house effect"), ["D"], None)

q(136, "Animal Kingdom", p("Which one of the following characters is not typical of the class-mammalia ?"),
  opts("Seven cervical vertebrae", "Thecodont dentition", "Ten pairs of cranial nerves", "Alveolar lungs"), ["C"], None)

q(137, "Biomolecules", p("Which of the following is the simplest amino acid ?"),
  opts("Tyrosine", "Asparagine", "Glycine", "Alanine"), ["C"], None)

q(138, "Biological Classification", p("Barophilic prokaryotes :"),
  opts("grow slowly in highly alkaline frozen lakes at high altitudes", "occur in water containing high concentrations of barium hydroxide",
       "grow and multiply in very deep marine sediments", "readily grown and divides in sea water enriched in any soluble salt of barium"),
  ["C"], None)

at(28)

q(139, "Biological Classification", p("Auxospores and hormocysts are formed, respectively, by :"),
  opts("several diatoms and a few cyanobacteria", "several cyanobacteria and several diatoms", "some diatoms and several cyanobacteria",
       "some cyanobacteria and many diatoms"), ["A"], None)

q(140, "Biomolecules", p("Enzymes, vitamins and hormones can be classified into a single category of biological chemicals, because all of these :"),
  opts("enhance oxidative metabolism", "are conjugated proteins", "are exclusively synthesized in the body of a living organism as at present",
       "help in regulating metabolism"), ["D"], None)

q(141, "Evolution", p("Which one of the following phenomena supports Darwin's concept of natural selection in organic evolution ?"),
  opts("Development of transgenic animals", "Production of 'Dolly' the sheep by cloning", "Prevalence of pesticide resistant insects",
       "Development of organs from 'stem cells' for organ transplantation"), ["C"], None)

q(142, "Photosynthesis in Higher Plants", p("As compared to a C<sub>3</sub> plant, how many additional molecules of ATP are needed for net production of one molecule of hexose sugar by C<sub>4</sub> plants :"),
  opts("2", "6", "0", "12"), ["D"], None)

q(143, "Neural Control and Coordination", p("In a man, abducens nerve is injured. Which one of the following functions will be affected ?"),
  opts("Movement of the eye ball", "Swallowing", "Movement of the tongue", "Movement of the neck"), ["A"], None)

q(144, "Anatomy of Flowering Plants", p("An important step in the manufacture of pulp for paper industry from the woody tissues of plants is the :"),
  opts("preparation of pure cellulose by removing lignin", "removal of oils present in the wood by treatment with suitable chemicals",
       r"removal of water from the wood by prolonged heating at approximately 50°C", "treatment of wood with chemical that breakdown cellulose"),
  ["A"], None)

q(145, "Cell: The Unit of Life", p("Protein synthesis in an animal cell occurs :"),
  opts("only on the ribosomes present in cytosol", "on ribosomes present in cytoplasm as well as in mitochondria",
       "only on ribosomes attached to the nuclear envelope and endoplasmic reticulum", "on ribosomes present in the nucleolus as well as in cytoplasm"),
  ["B"], None)

at(29)

q(146, "Evolution", p("Which of the following is not true for a species ?"),
  opts("Members of a species can interbreed", "Variations occurs among members of a species", "Each species is reproductively isolated from every other species",
       "Gene flow does not occur between the populations of a species"), ["D"], None)

q(147, "Biodiversity and Conservation", p("One of the most important functions of botanical gardens is that :"),
  opts("one can observe tropical plants there", "they allow ex situ conservation of germplasm", "they provide the natural habitat for wild life",
       "they provide a beautiful area for recreation"), ["B"], None)

q(148, "Plant Growth and Development", p("The ability of the venus flytrap to capture insects is due to :"),
  opts("chemical stimulation by the prey", "a passive process requiring no special ability on the part of the plant", 'specialized "muscle-like" cells',
       "rapid turgor pressure changes"), ["D"], None)

q(149, "Organisms and Populations",
  p("Animals have the innate ability to escape from predation. Examples for the same are given below. Select the incorrect example :"),
  opts("enlargement of body size by swallowing air in puffer fish", "melanism in moths", "poison fangs in snakes", "colour change in chameleon"),
  ["C"], None)

q(150, "Evolution", p("At a particular locus, frequency of 'A' allele is 0.6 and that of 'a' is 0.4. What would be the frequency of heterozygotes in a random mating population at equilibrium ?"),
  opts("0.16", "0.48", "0.36", "0.24"), ["B"], None)

paper.save()
