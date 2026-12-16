"""NEET (UG) 2019, code R3, Biology: lower half (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-cr3-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column I", h2="Column II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def m(*combos):
    """Match options from tuples of four roman numerals."""
    return opts(*[", ".join("(%s)-(%s)" % (a, r) for a, r in zip("abcd", c)) for c in combos])


at(39)

q(91, "Anatomy of Flowering Plants",
  p("Grass leaves curl inwards during very dry weather. Select the most appropriate reason from the following:"),
  opts("Tyloses in vessels", "Closure of stomata", "Flaccidity of bulliform cells",
       "Shrinkage of air spaces in spongy mesophyll"), ["C"], None)

q(92, "Biotechnology and its Applications",
  p("What triggers activation of protoxin to active toxin of <i>Bacillus thuringiensis</i> in boll worm?"),
  opts("Acidic pH of stomach", "Body temperature", "Moist surface of midgut", "Alkaline pH of gut"), ["D"], None)

q(93, "The Living World",
  p("Select the correctly written scientific name of Mango which was first described by Carolus Linnaeus:"),
  opts("<i>Mangifera</i> Indica", "<i>Mangifera indica</i> Car. Linn.", "<i>Mangifera indica</i> Linn.",
       "<i>Mangifera indica</i>"), ["C"], None)

q(94, "Cell Cycle and Cell Division", p("Cells in G<sub>0</sub> phase:"),
  opts("terminate the cell cycle", "exit the cell cycle", "enter the cell cycle", "suspend the cell cycle"), ["B"], None)

at(40)

q(95, "Anatomy of Flowering Plants", p("Phloem in gymnosperms lacks:"),
  opts("Both sieve tubes and companion cells", "Albuminous cells and sieve cells", "Sieve tubes only",
       "Companion cells only"), ["A"], None)

q(96, "Reproductive Health", p("Which of the following contraceptive methods involve a role of hormone?"),
  opts("Pills, Emergency contraceptives, Barrier methods", "Lactational amenorrhea, Pills, Emergency contraceptives",
       "Barrier method, Lactational amenorrhoea, Pills", "CuT, Pills, Emergency contraceptives"), ["B"], None)

q(97, "Biological Classification", p("Which of the following statements is incorrect?"),
  opts("Yeasts have filamentous bodies with long thread-like hyphae.", "Morels and truffles are edible delicacies.",
       "<i>Claviceps</i> is a source of many alkaloids and LSD.",
       "Conidia are produced exogenously and ascospores endogenously."), ["A"], None)

q(98, "Plant Growth and Development",
  p("It takes very long time for pineapple plants to produce flowers. Which combination of hormones can be applied to "
    "artificially induce flowering in pineapple plants throughout the year to increase yield?"),
  opts("Cytokinin and Abscisic acid", "Auxin and Ethylene", "Gibberellin and Cytokinin", "Gibberellin and Abscisic acid"),
  ["B"], p("Auxin is required for flowering in Pineapple while ethylene is required for production of synchronised fruit set in pineapple."))

at(41)

q(99, "Respiration in Plants",
  p("Conversion of glucose to glucose-6-phosphate, the first irreversible reaction of glycolysis, is catalyzed by:"),
  opts("Phosphofructokinase", "Aldolase", "Hexokinase", "Enolase"), ["C"], None)

q(100, "Animal Kingdom",
  p("Consider following features:", "(a) Organ system level of organisation", "(b) Bilateral symmetry",
    "(c) True coelomates with segmentation of body",
    "Select the correct option of animal groups which possess all the above characteristics."),
  opts("Annelida, Mollusca and Chordata", "Annelida, Arthropoda and Chordata", "Annelida, Arthropoda and Mollusca",
       "Arthropoda, Mollusca and Chordata"), ["B"], None)

q(101, "Locomotion and Movement", p("Which of the following muscular disorders is inherited?"),
  opts("Botulism", "Tetany", "Muscular dystrophy", "Myasthenia gravis"), ["C"], None)

at(42)

q(102, "Biodiversity and Conservation", p("The Earth Summit held in Rio de Janeiro in 1992 was called:"),
  opts("for immediate steps to discontinue use of CFCs that were damaging the ozone layer.",
       "to reduce CO<sub>2</sub> emissions and global warming.",
       "for conservation of biodiversity and sustainable utilization of its benefits.",
       "to assess threat posed to native species by invasive weed species."), ["C"], None)

q(103, "Microbes in Human Welfare",
  p("Which of the following can be used as a bio control agent in the treatment of plant disease?"),
  opts("<i>Lactobacillus</i>", "<i>Trichoderma</i>", "<i>Chlorella</i>", "<i>Anabaena</i>"), ["B"], None)

q(104, "Human Reproduction", p("Extrusion of second polar body from egg occurs:"),
  opts("simultaneously with first cleavage", "after entry of sperm but before fertilization", "after fertilization",
       "before entry of sperm into ovum"), ["B"], None)

q(105, "Plant Growth and Development", p("Xylem translocates:"),
  opts("Water, mineral salts, some organic nitrogen and hormones", "Water only", "Water and mineral salts only",
       "Water, mineral salts and some organic nitrogen only"), ["A"], None)

at(43)

q(106, "Cell: The Unit of Life",
  p("The concept of \"Omnis cellula-e cellula\" regarding cell division was first proposed by:"),
  opts("Aristotle", "Rudolf Virchow", "Theodore Schwann", "Schleiden"), ["B"], None)

q(107, "Chemical Coordination and Integration", p("Which of the following glucose transporters is insulin-dependent?"),
  opts("GLUT IV", "GLUT I", "GLUT II", "GLUT III"), ["A"],
  p("GLUT stands for glucose transport protein channel. There are different types of GLUT channels. "
    "GLUT IV is insulin dependent glucose transporter channel."))

q(108, "Neural Control and Coordination", p("Which of the following statements is correct?"),
  opts("Cornea consists of dense matrix of collagen and is the most sensitive portion of the eye.",
       "Cornea is an external, transparent and protective proteinacious covering of the eye-ball.",
       "Cornea consists of dense connective tissue of elastin and can repair itself.",
       "Cornea is convex, transparent layer which is highly vascularised."), ["A"], None)

q(109, "Molecular Basis of Inheritance",
  p("Match the following genes of the Lac operon with their respective products.",
    table([("(a) i gene", "(i) &beta;-galactosidase"), ("(b) z gene", "(ii) Permease"), ("(c) a gene", "(iii) Repressor"),
           ("(d) y gene", "(iv) Transacetylase")], "Gene", "Product"),
    "Select the correct option."),
  m(("iii", "iv", "i", "ii"), ("i", "iii", "ii", "iv"), ("iii", "i", "ii", "iv"), ("iii", "i", "iv", "ii")), ["D"], None)

at(44)

q(110, "Respiration in Plants", p("Respiratory Quotient (RQ) value of tripalmitin is:"),
  opts("0.09", "0.9", "0.7", "0.07"), ["C"], None)

q(111, "Cell: The Unit of Life", p("Which of the following statements regarding mitochondria is incorrect?"),
  opts("Mitochondrial matrix contains single circular DNA molecule and ribosomes.",
       "Outer membrane is permeable to monomers of carbohydrates, fats and proteins.",
       "Enzymes of electron transport are embedded in outer membrane.",
       "Inner membrane is convoluted with infoldings."), ["C"], None)

q(112, "Cell: The Unit of Life", p("The shorter and longer arms of a submetacentric chromosome are referred to as:"),
  opts("m-arm and n-arm respectively", "s-arm and l-arm respectively", "p-arm and q-arm respectively",
       "q-arm and p-arm respectively"), ["C"], None)

at(45)

q(113, "Molecular Basis of Inheritance", p("Purines found both in DNA and RNA are:"),
  opts("Cytosine and thymine", "Adenine and thymine", "Adenine and guanine", "Guanine and cytosine"), ["C"], None)

q(114, "Biodiversity and Conservation", p("Which of these following methods is the suitable for disposal of nuclear waste?"),
  opts("Bury the waste within rocks deep below Earth's surface", "Shoot the waste into space",
       "Bury the waste under Antarctic ice-cover", "Dump the waste within rocks under ocean"), ["A"], None)

q(115, "Structural Organisation in Animals",
  p("The ciliated epithelial cells are required to move particles or mucus in a specific direction. In humans, these cells "
    "are mainly present in:"),
  opts("Bronchioles and Fallopian tubes", "Bile duct and Bronchioles", "Fallopian tubes and Pancreatic duct",
       "Eustachian tube and Salivary duct"), ["A"], None)

q(116, "Evolution", p("Variations caused by mutation, as proposed by Hugo de Vries, are:"),
  opts("small and directionless", "random and directional", "random and directionless", "small and directional"), ["C"],
  p("Evolution according to Hugo de Vries is random and directionless but according to Darwin evolution is slow and directional process."))

at(46)

q(117, "Chemical Coordination and Integration", p("How does steroid hormone influence the cellular activities?"),
  opts("Using aquaporin channels as second messenger.", "Changing the permeability of the cell membrane.",
       "Binding to DNA and forming a gene-hormone complex.", "Activating cyclic AMP located on the cell membrane."), ["C"],
  p("Steroid hormones can cross plasma membrane so its receptors are present inside the cell, mainly on DNA; they bind with DNA and change gene expression."))

q(118, "Principles of Inheritance and Variation",
  p("In <i>Antirrhinum</i> (Snapdragon), a red flower was crossed with a white flower and in F<sub>1</sub> generation pink "
    "flowers were obtained. When pink flower were selfed, the F<sub>2</sub> generation showed white, red and pink flowers. "
    "Choose the incorrect statement from the following:"),
  opts("Law of Segregation does not apply in this experiment.", "This experiment does not follow the Principle of Dominance.",
       "Pink colour in F<sub>1</sub> is due to incomplete dominance.",
       r"Ratio of F<sub>2</sub> is \(\frac{1}{4}\) (Red) : \(\frac{2}{4}\) (Pink) : \(\frac{1}{4}\) (White)"), ["A"],
  p("This concept is of incomplete dominance on which law of segregation applies so the first statement is wrong."))

at(47)

q(119, "Morphology of Flowering Plants",
  p("Placentation, in which ovules develop on the inner wall of the ovary or in peripheral part, is:"),
  opts("Free central", "Basal", "Axile", "Parietal"), ["D"], None)

q(120, "Microbes in Human Welfare", p("Select the correct group of biocontrol agents."),
  opts("<i>Nostoc</i>, <i>Azospirillum</i>, Nucleopolyhedrovirus",
       "<i>Bacillus thuringiensis</i>, Tobacco mosaic virus, Aphids",
       "<i>Trichoderma</i>, Baculovirus, <i>Bacillus thuringiensis</i>",
       "<i>Oscillatoria</i>, <i>Rhizobium</i>, <i>Trichoderma</i>"), ["C"], None)

q(121, "Cell Cycle and Cell Division", p("The correct sequence of phases of cell cycle is:"),
  opts(r"G<sub>1</sub> \(\rightarrow\) S \(\rightarrow\) G<sub>2</sub> \(\rightarrow\) M",
       r"M \(\rightarrow\) G<sub>1</sub> \(\rightarrow\) G<sub>2</sub> \(\rightarrow\) S",
       r"G<sub>1</sub> \(\rightarrow\) G<sub>2</sub> \(\rightarrow\) S \(\rightarrow\) M",
       r"S \(\rightarrow\) G<sub>1</sub> \(\rightarrow\) G<sub>2</sub> \(\rightarrow\) M"), ["A"], None)

q(122, "Neural Control and Coordination", p("Which part of the brain is responsible for thermoregulation?"),
  opts("Medulla oblongata", "Cerebrum", "Hypothalamus", "Corpus callosum"), ["C"], None)

q(123, "Biodiversity and Conservation",
  p("Which one of the following is not a method of in situ conservation of biodiversity?"),
  opts("Sacred Grove", "Biosphere Reserve", "Wildlife Sanctuary", "Botanical Garden"), ["D"], None)

at(48)

q(124, "Biodiversity and Conservation", p("Which of the following pairs of gases is mainly responsible for green house effect?"),
  opts("Carbon dioxide and Methane", "Ozone and Ammonia", "Oxygen and Nitrogen", "Nitrogen and Sulphur dioxide"), ["A"], None)

q(125, "Sexual Reproduction in Flowering Plants", p("Persistent nucellus in the seed is known as:"),
  opts("Tegmen", "Chalaza", "Perisperm", "Hilum"), ["C"], None)

q(126, "Body Fluids and Circulation",
  p("Match the Column - I with Column - II.",
    table([("(a) P - wave", "(i) Depolarisation of ventricles"), ("(b) QRS complex", "(ii) Repolarisation of ventricles"),
           ("(c) T - wave", "(iii) Coronary ischemia"), ("(d) Reduction in the size of T - wave", "(iv) Depolarisation of atria"),
           ("", "(v) Repolarisation of atria")], "Column - I", "Column - II"),
    "Select the correct option:"),
  m(("ii", "iii", "v", "iv"), ("iv", "i", "ii", "iii"), ("iv", "i", "ii", "v"), ("ii", "i", "v", "iii")), ["B"], None)

at(49)

q(127, "Biotechnology: Principles and Processes",
  p("Following statements describe the characteristics of the enzyme Restriction Endonuclease. Identify the incorrect statement."),
  opts("The enzyme recognizes a specific palindromic nucleotide sequence in the DNA.",
       "The enzyme cuts DNA molecule at identical position within the DNA.",
       "The enzyme binds DNA at specific sites and cuts only one of the two strands.",
       "The enzyme cuts the sugar-phosphate backbone at specific sites on each strand."), ["C"], None)

q(128, "Biotechnology and its Applications", p("Which of the following is true for Golden rice?"),
  opts("It has yellow grains, because of a gene introduced from a primitive variety of rice",
       "It is Vitamin A enriched, with a gene from daffodil",
       "It is pest resistant, with a gene from <i>Bacillus thuringiensis</i>",
       "It is drought tolerant, developed using <i>Agrobacterium</i> vector"), ["B"],
  p("Gene for carotene is taken from daffodil plant and inserted in normal rice plant to make golden rice."))

q(129, "Biological Classification",
  p("Match Column - I with Column - II.",
    table([("(a) Saprophyte", "(i) Symbiotic association of fungi with plant roots"),
           ("(b) Parasite", "(ii) Decomposition of dead organic materials"),
           ("(c) Lichens", "(iii) Living on living plants or animals"),
           ("(d) Mycorrhiza", "(iv) Symbiotic association of algae and fungi")], "Column - I", "Column - II"),
    "Choose the correct answer from the options given below:"),
  m(("ii", "iii", "iv", "i"), ("i", "ii", "iii", "iv"), ("iii", "ii", "i", "iv"), ("ii", "i", "iii", "iv")), ["A"], None,
  note="Resonance's solution file prints no answer for this question; taken from Resonance's answer key (1), which is correct.")

at(50)

q(130, "Body Fluids and Circulation",
  p("What would be the heart rate of a person if the cardiac output is 5 L, blood volume in the ventricles at the end of "
    "diastole is 100 mL and at the end of ventricular systole is 50 mL?"),
  opts("125 beats per minute", "50 beats per minute", "75 beats per minute", "100 beats per minute"), ["D"],
  p("Stroke volume = End diastolic volume - End systolic volume = 100 - 50 = 50 mL",
    "Heart beat = Cardiac output / Stroke volume = 5000 / 50 = 100 per minute"))

q(131, "Biological Classification", p("Which of the following statements is incorrect?"),
  opts("Prions consist of abnormally folded proteins.", "Viroids lack a protein coat.", "Viruses are obligate parasites.",
       "Infective constituent in viruses is the protein coat."), ["D"], None)

at(51)

q(132, "Structural Organisation in Animals",
  p("Match the following structures with the their respective location in organs:",
    table([("(a) Crypts of Lieberkuhn", "(i) Pancreas"), ("(b) Glisson's Capsule", "(ii) Duodenum"),
           ("(c) Islets of Langerhans", "(iii) Small intestine"), ("(d) Brunner's Glands", "(iv) Liver")], "Structure", "Organ"),
    "Select the correct option from the following:"),
  m(("iii", "ii", "i", "iv"), ("iii", "i", "ii", "iv"), ("ii", "iv", "i", "iii"), ("iii", "iv", "i", "ii")), ["D"], None)

q(133, "Human Health and Disease", p("Which of the following immune responses is responsible for rejection of kidney graft?"),
  opts("Cell-mediated immune response", "Auto-immune response", "Humoral immune response",
       "Inflammatory immune response"), ["A"], None)

q(134, "Structural Organisation in Animals",
  p("Identify the cells whose secretion protects the lining of gastro-intestinal tract from various enzymes."),
  opts("Duodenal Cells", "Chief Cells", "Goblet Cells", "Oxyntic Cells"), ["C"], None)

at(52)

q(135, "Molecular Basis of Inheritance",
  p("Under which of the following conditions there will be no change in the reading frame of following mRNA?",
    "5' AACAGCGGUGCUAUU 3'"),
  opts("Deletion of GGU from 7th, 8th and 9th positions", "Insertion of G at 5th position",
       "Deletion of G from 5th position", "Insertion of A and G at 4th and 5th position respectively"), ["A"], None)

paper.save()
