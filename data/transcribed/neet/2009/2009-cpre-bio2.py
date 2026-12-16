"""AIPMT 2009 Preliminary, Biology (Q101 - Q150 as printed), from easybiologyclass's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at

at(30)

q(101, "Human Health and Disease", p("Which of the following is a pair of viral diseases ?"),
  opts("Common Cold, AIDS", "Dysentery, Common Cold", "Typhoid, Tuberculosis", "Ringworm, AIDS"), ["A"], None)

q(102, "Respiration in Plants", p("Aerobic respiratory pathway is <b>appropriately</b> termed:"),
  opts("Parabolic", "Amphibolic", "Anabolic", "Catabolic"), ["B"], None)

at(31)

q(103, "Organisms and Populations",
  p("A country with a high rate of population growth took measures to reduce it. The <b>Figure</b> below shows age-sex pyramids of populations A and B twenty years apart. Select the <b>correct</b> interpretation about them:",
    img(103, 31, (262, 315, 1020, 612), "two age-sex pyramids, A and B, with males and females by age group from 0-9 to 70+ and population in each group on the horizontal axis; B has a much broader base than A"),
    "Interpretations:"),
  opts("“B” is earlier pyramid and shows stabilised growth rate.",
       "“B” is more recent showing that population is very young.",
       "“A” is the earlier pyramid and no change has occurred in the growth rate.",
       "“A” is more recent and shows slight reduction in the growth rate."),
  ["D"], None)

q(104, "Cell: The Unit of Life", p("Cytoskeleton is made up of:"),
  opts("Callose deposits", "Cellulosic microfibrils", "Proteinaceous filaments", "Calcium carbonate granules"), ["C"],
  p("Cytoskeleton is made up of microfilaments and microtubules whose major constituents are actin and tubulin respectively."))

q(105, "Morphology of Flowering Plants", p("An example of axile placentation is:"),
  opts("<i>Dianthus</i>", "Lemon", "Marigold", "<i>Argemone</i>"), ["B"], None)

q(106, "Plant Kingdom", p("Which one of the following has haplontic life cycle ?"),
  opts("<i>Polytrichum</i>", "<i>Ustilago</i>", "Wheat", "<i>Funaria</i>"), ["B"], None)

at(32)

q(107, "Biodiversity and Conservation", p("Steps taken by the Government of India to control air pollution include:"),
  opts("compulsory PUC (Pollution Under Control) certification of petrol driven vehicles which tests for carbon monoxide and hydrocarbons.",
       "permission to use only pure diesel with a maximum of 500 ppm sulphur as fuel for vehicles.",
       "use of non-polluting Compressed Natural Gas (CNG) only as fuel by all buses and trucks.",
       "compulsory mixing of 20% ethyl alcohol with petrol and 20% biodiesel with diesel."), ["A"], None)

q(108, "Plant Kingdom", p("Which one of the following is considered important in the development of seed habit?"),
  opts("Heterospory", "Haplontic life cycle", "Free-living gametophyte", "Dependent sporophyte"), ["A"], None)

q(109, "Anatomy of Flowering Plants",
  p("The annular and spirally thickened conducting elements generally develop in the protoxylem when the root or stem is:"),
  opts("elongating", "widening", "differentiating", "maturing"), ["A"], None,
  note="Answer: the source key gives (4), but (1) is correct because annular and spiral thickenings allow protoxylem elements to stretch while the organ is still elongating (NCERT).")

q(110, "Ecosystem", p("The <b>correct</b> sequence of plants in a hydrosere is:"),
  opts("<i>Volvox</i> → <i>Hydrilla</i> → <i>Pistia</i> → <i>Scirpus</i> → <i>Lantana</i> → Oak",
       "<i>Pistia</i> → <i>Volvox</i> → <i>Scirpus</i> → <i>Hydrilla</i> → Oak → <i>Lantana</i>",
       "Oak → <i>Lantana</i> → <i>Volvox</i> → <i>Hydrilla</i> → <i>Pistia</i> → <i>Scirpus</i>",
       "Oak → <i>Lantana</i> → <i>Scirpus</i> → <i>Pistia</i> → <i>Hydrilla</i> → <i>Volvox</i>"), ["A"], None)

q(111, "Photosynthesis in Higher Plants", p("Stroma in the chloroplasts of higher plant contains:"),
  opts("Light-dependent reaction enzymes", "Ribosomes", "Chlorophyll", "Light-independent reaction enzymes"), ["D"], None)

at(33)

q(112, "Chemical Coordination and Integration",
  p("A health disorder that results from the deficiency of thyroxine in adults and characterised by (i) a low metabolic rate, (ii) increase in body weight and (iii) tendency to retain water in tissues is:"),
  opts("simple goitre", "myxoedema", "cretinism", "hypothyroidism"), ["B"],
  p("Deficiency of thyroxine in <b>adults</b> is specifically called <b>Myxoedema</b> characterised by low metabolic rate, increase in body weight and tendency to retain water in tissues."))

q(113, "Plant Kingdom", p("Mannitol is the stored food in:"),
  opts("<i>Porphyra</i>", "<i>Fucus</i>", "<i>Gracillaria</i>", "<i>Chara</i>"), ["B"], None)

q(114, "Microbes in Human Welfare", p("Which one of the following pairs is <b>wrongly</b> matched ?"),
  opts("Alcohol – nitrogenase", "Fruit juice – pectinase", "Textile – amylase", "Detergents – lipase"), ["A"], None)

q(115, "Microbes in Human Welfare", p("Which of the following is <b>not</b> used as a biopesticide ?"),
  opts("<i>Trichoderma harzianum</i>", "Nuclear Polyhedrosis Virus (NPV)", "<i>Xanthomonas campestris</i>", "<i>Bacillus thuringiensis</i>"), ["C"], None)

q(116, "Plant Kingdom", p("Which one of the following is a vascular cryptogam?"),
  opts("<i>Ginkgo</i>", "<i>Marchantia</i>", "<i>Cedrus</i>", "<i>Equisetum</i>"), ["D"], None)

q(117, "Body Fluids and Circulation",
  p("In a standard ECG which one of the following alphabets is the <b>correct</b> representation of the respective activity of the human heart?"),
  opts("S – start of systole", "T – end of diastole", "P – depolarisation of the atria", "R – repolarisation of ventricles"), ["C"], None)

q(118, "Excretory Products and their Elimination", p("Uric acid is the chief nitrogenous component of the excretory products of:"),
  opts("Earthworm", "Cockroach", "Frog", "Man"), ["B"], None)

q(119, "Plant Growth and Development", p("Guard cells help in:"),
  opts("Transpiration", "Guttation", "Fighting against infection", "Protection against grazing"), ["A"], None)

at(34)

q(120, "Biodiversity and Conservation", p("Montreal Protocol aims at:"),
  opts("Biodiversity conservation", "Control of water pollution", r"Control of \(\mathrm{CO_2}\) emission", "Reduction of ozone depleting substances"), ["D"], None)

q(121, "Biodiversity and Conservation",
  p("DDT residues are rapidly passed through food chain causing biomagnification because DDT is:"),
  opts("moderately toxic", "non-toxic to aquatic animals", "water soluble", "lipo soluble"), ["D"], None)

q(122, "Sexual Reproduction in Flowering Plants", p("Vegetative propagation in mint occurs by:"),
  opts("Offset", "Rhizome", "Sucker", "Runner"), ["C"], None)

q(123, "Principles of Inheritance and Variation", p("Select the <b>incorrect</b> statement from the following:"),
  opts("Galactosemia is an inborn error of metabolism",
       "Small population size results in random genetic drift in a population",
       "Baldness is a sex-limited trait",
       "Linkage is an exception to the principle of independent assortment in heredity"), ["C"], None)

q(124, "Morphology of Flowering Plants", p("Cotyledons and testa respectively are edible parts in:"),
  opts("walnut and tamarind", "french bean and coconut", "cashew nut and litchi", "groundnut and pomegranate"), ["D"], None)

q(125, "Human Health and Disease", p("Which one of the following statements is <b>correct</b> ?"),
  opts("Benign tumours show the property of metastasis.", "Heroin accelerates body functions.",
       "Malignant tumours may exhibit metastasis.",
       "Patients who have undergone surgery are given cannabinoids to relieve pain."), ["C"], None)

at(35)

q(126, "Human Reproduction",
  p("The <b>correct</b> sequence of spermatogenetic stages leading to the formation of sperms in a mature human testis is:"),
  opts("spermatogonia – spermatocyte – spermatid – sperms", "spermatid – spermatocyte – spermatogonia – sperms",
       "spermatogonia – spermatid – spermatocyte – sperms", "spermatocyte – spermatogonia – spermatid – sperms"), ["A"], None)

q(127, "Human Health and Disease", p("Use of anti-histamines and steroids give a quick relief from:"),
  opts("Nausea", "Cough", "Headache", "Allergy"), ["D"], None)

q(128, "Biodiversity and Conservation", p("Chipko movement was launched for the protection of:"),
  opts("Forests", "Livestock", "Wet lands", "Grasslands"), ["A"], None)

q(129, "Human Reproduction",
  p("Which one of the following is the most likely root cause why menstruation is not taking place in regularly cycling human female ?"),
  opts("maintenance of the hypertrophical endometrial lining", "maintenance of high concentration of sex hormones in the blood stream",
       "retention of well-developed corpus luteum", "fertilisation of the ovum"), ["D"], None)

q(130, "Body Fluids and Circulation", p("Globulins contained in human blood plasma are primarily involved in:"),
  opts("osmotic balance of body fluids", "oxygen transport in the blood", "clotting of blood", "defence mechanisms of body"), ["D"], None)

q(131, "Anatomy of Flowering Plants", p("Palisade parenchyma is <b>absent</b> in leaves of :"),
  opts("Mustard", "Soybean", "Gram", "Sorghum"), ["D"], None)

q(132, "Anatomy of Flowering Plants", p("In barley stem vascular bundles are:"),
  opts("closed and scattered", "open and in a ring", "closed and radial", "open and scattered"), ["A"], None)

at(36)

q(133, "Locomotion and Movement",
  p("Which one of the following is the <b>correct</b> matching of three items and their grouping category ?"),
  opts("ilium, ischium, pubis \u2013 coxal bones of pelvic girdle", "actin, myosin, rhodopsin \u2013 muscle proteins",
       "cytosine, uracil, thiamine \u2013 pyrimidines", "malleus, incus, cochlea \u2013 ear ossicles"), ["A"], None)

q(134, "Biotechnology and its Applications", p("Somaclones are obtained by"),
  opts("Plant breeding", "Irradiation", "Genetic engineering", "Tissue culture"), ["D"], None)

q(135, "Evolution",
  p("In the case of peppered moth (<i>Biston betularia</i>) the black-coloured form became dominant over the light-coloured form in England during industrial revolution. This is an example of :"),
  opts("appearance of the darker coloured individuals due to very poor sunlight", "protective mimicry",
       "inheritance of darker colour character acquired due to the darker environment",
       "natural selection whereby the darker forms were selected"), ["D"], None,
  note="Answer: the source gives (2), but (4) is correct because industrial melanism in the peppered moth is the standard example of natural selection favouring the darker (camouflaged) form; the printed solution is dropped.")

q(136, "Biotechnology and its Applications", p("Transgenic plants are the ones:"),
  opts("generated by introducing foreign DNA into a cell and regenerating a plant from that cell.",
       "produced after protoplast fusion in artificial medium.",
       "grown in artificial medium after hybridization in the field.",
       "produced by a somatic embryo in artificial medium."), ["A"], None)

at(37)

q(137, "Structural Organisation in Animals",
  p("Which one of the following pairs of food components in humans reaches the stomach totally undigested?"),
  opts("Starch and fat", "Fat and cellulose", "Starch and cellulose", "Protein and starch"), ["B"], None)

q(138, "Human Reproduction", p("A change in the amount of yolk and its distribution in the egg will affect:"),
  opts("Pattern of cleavage", "Number of blastomeres produced", "Fertilization", "Formation of zygote"), ["A"], None)

q(139, "Cell: The Unit of Life", p("Middle lamella is composed mainly of:"),
  opts("Muramic acid", "Calcium pectate", "Phosphoglycerides", "Hemicellulose"), ["B"], None)

q(140, "Locomotion and Movement", p("Elbow joint is an example of:"),
  opts("hinge joint", "gliding joint", "ball and socket joint", "pivot joint"), ["A"], None)

q(141, "Plant Growth and Development", p("Which of the following is a symbiotic nitrogen fixer ?"),
  opts("<i>Azotobacter</i>", "<i>Frankia</i>", "<i>Azolla</i>", "<i>Glomus</i>"), ["B"], None)

q(142, "Molecular Basis of Inheritance",
  p("Whose experiments cracked the DNA and discovered unequivocally that a genetic code is a “triplet”?"),
  opts("Hershey and Chase", "Morgan and Sturtevant", "Beadle and Tatum", "Nirenberg and Mathaei"), ["D"], None)

q(143, "Ecosystem", p("Which one of the following types of organisms occupy more than one trophic level in a pond ecosystem ?"),
  opts("Fish", "Zooplankton", "Frog", "Phytoplankton"), ["A"], p("Fish could be primary consumer as well as secondary consumer."))

at(38)

q(144, "Plant Growth and Development", p("Which one of the following acids is a derivative of carotenoids ?"),
  opts("Indole-3-acetic acid", "Gibberellic acid", "Abscisic acid", "Indole butyric acid"), ["C"], None)

q(145, "Microbes in Human Welfare",
  p("The bacterium <i>Bacillus thuringiensis</i> is widely used in contemporary biology as:"),
  opts("Insecticide", "Agent for production of dairy products", "Source of industrial enzyme", "Indicator of water pollution"), ["A"], None)

q(146, "Morphology of Flowering Plants", p("An example of a seed with endosperm, perisperm, and caruncle is:"),
  opts("coffee", "lily", "castor", "cotton"), ["C"], None)

q(147, "Organisms and Populations", p("Reduction in vascular tissue, mechanical tissue and cuticle is characteristic of :"),
  opts("Mesophytes", "Epiphytes", "Hydrophytes", "Xerophytes"), ["C"], None)

q(148, "Principles of Inheritance and Variation", p("Point mutation involves:"),
  opts("Change in single base pair", "Duplication", "Deletion", "Insertion"), ["A"], None)

q(149, "Structural Organisation in Animals",
  p("Which one of the following <b>correctly</b> describes the location of some body parts in the earthworm <i>Pheretima</i> ?"),
  opts("Four pairs of spermathecae in 4 – 7 segments.", "One pair of ovaries attached at intersegmental septum of 14<sup>th</sup> and 15<sup>th</sup> segments.",
       "Two pairs of testes in 10<sup>th</sup> and 11<sup>th</sup> segments.", "Two pairs of accessory glands in 16 – 18 segments."), ["C"], None)

q(150, "Structural Organisation in Animals",
  p("The kind of tissue that forms the supportive structure in our pinna (external ears) is also found in:"),
  opts("nails", "ear ossicles", "tip of the nose", "vertebrae"), ["C"], None)

paper.save()
