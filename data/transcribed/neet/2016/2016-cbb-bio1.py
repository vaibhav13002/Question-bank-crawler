"""NEET (UG) 2016 Phase 2 (24 Jul 2016), code BB, Biology lower half (Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cbb-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column-I", h2="Column-II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


def codes(*rows):
    return opts(*["a-%s, b-%s, c-%s, d-%s" % r for r in rows])


at(25)

q(46, "Biotechnology: Principles and Processes",
  p("A foreign DNA and plasmid cut by the same restriction endonuclease can be joined to form a recombinant plasmid using"),
  opts("ligase", "<i>Eco</i> RI", "<i>Taq</i> polymerase", "polymerase II"), ["A"],
  "Ligase are the enzymes used to join substrates. Here in case of DNA T<sub>4</sub> DNA ligase is used.")

q(47, "Biotechnology: Principles and Processes",
  p("Which of the following is not a component of downstream processing?"),
  opts("Expression", "Separation", "Purification", "Preservation"), ["A"],
  "Expression of recombinant DNA is parts of upstream processing.")

q(48, "Biotechnology: Principles and Processes",
  p("Which of the following restriction enzymes produces blunt ends?"),
  opts("<i>Hind</i> III", "<i>Sal</i> I", "<i>Eco</i> RV", "<i>Xho</i> I"), ["C"],
  p("Eco RV has restriction sequence –", "5′ – GAT ATC – 3′", "3′ – CTA TAG – 5′"))

at(26)

q(49, "Biotechnology and its Applications",
  p("Which kind of therapy was given in 1990 to a four-year-old girl with adenosine deaminase (ADA) deficiency?"),
  opts("Radiation therapy", "Gene therapy", "Chemotherapy", "Immunotherapy"), ["B"], None)

q(50, "Biodiversity and Conservation",
  p("How many hot spots of biodiversity in the world have been identified till date by Norman Myers?"),
  opts("43", "17", "25", "34"), ["D"], None)

q(51, "Ecosystem",
  p("The primary producers of the deep-sea hydrothermal vent ecosystem are"),
  opts("coral reefs", "green algae", "chemosynthetic bacteria", "blue-green-algae"), ["C"], None)

q(52, "Organisms and Populations",
  p("Which of the following is correct for <i>r</i>-selected species?"),
  opts("Small number of progeny with large size", "Large number of progeny with small size",
       "Large number of progeny with large size", "Small number of progeny with small size"), ["B"], None)

at(27)

q(53, "Organisms and Populations",
  p("If '+' sign is assigned to beneficial interaction, '–' sign to detrimental and '0' sign to neutral interaction, then the population interaction represented by '+' '–' refers to"),
  opts("parasitism", "mutualism", "amensalism", "commensalism"), ["A"],
  p("Parasitism +, –", "Mutualism +, +", "Amensalism 0, –", "Commensalism +, 0"))

q(54, "Biodiversity and Conservation",
  p("Which of the following is correctly matched?"),
  opts("Stratification-Population", "Aerenchyma-<i>Opuntia</i>", "Age pyramid-Biome",
       "<i>Parthenium hysterophorus</i>-Threat to biodiversity"), ["D"],
  p("(1) Stratification :- Structural component of ecosystem",
    "(2) Aerenchyma :- Feature of hydrophytes",
    "(3) Age pyramid :- Food chain",
    "(4) <i>Parthenium hysterophorus</i> :- Exotic species do not that allow the growth of other plants near it."))

at(28)

q(55, "Biodiversity and Conservation",
  p("Red List contains data or information on"),
  opts("marine vertebrates only", "all economically important plants",
       "plants whose products are in international trade", "threatened species"), ["D"],
  "Red list of Red Data Book IUCN involves threatened species of plants & animals.")

q(56, "Biological Classification",
  p("Which one of the following is wrong for fungi?"),
  opts("They are both unicellular and multicellular.", "They are eukaryotic.",
       "All fungi possess a purely cellulosic cell wall.", "They are heterotrophic."), ["C"],
  "In fungi, cell wall is usually composed of Chitin. Cellulosic cell wall is found in oomycetes of phycomycetes in fungi.")

q(57, "Biological Classification",
  p("Methanogens belong to"),
  opts("Slime moulds", "Eubacteria", "Archaebacteria", "Dinoflagellates"), ["C"],
  "Biogas producing, obligate anaerobe, methanogens are type of Archaebacteria.")

at(29)

q(58, "Biological Classification",
  p("Select the wrong statement."),
  opts("Diatoms are microscopic and float passively in water.", "The walls of diatoms are easily destructible.",
       "'Diatomaceous earth' is formed by the cell walls of diatoms.", "Diatoms are chief producers in the oceans."), ["B"],
  "The wall of diatoms contain cellulose & Silica. It is called frustule. It is non-degradable. After death it is deposited at the bottom in water & form diatomous earth.")

q(59, "The Living World",
  p("The label of a herbarium sheet does not carry information on"),
  opts("height of the plant", "date of collection", "name of collector", "local names"), ["A"], None)

q(60, "Plant Kingdom",
  p("Conifers are adapted to tolerate extreme environmental conditions because of"),
  opts("presence of vessels", "broad hardy leaves", "superficial stomata", "thick cuticle"), ["D"],
  "Presence of thick cuticle, presence of sunken stomata and needle like leaves are xerophytic adaptations of conifers for tolerating extreme environmental conditions.")

at(30)

q(61, "Plant Kingdom",
  p("Which one of the following statements is wrong?"),
  opts("<i>Laminaria</i> and <i>Sargassum</i> are used as food.",
       "Algae increase the level of dissolved oxygen in the immediate environment.",
       "Algin is obtained from red algae, and carrageenan from brown algae.",
       "Agar-agar is obtained from <i>Gelidium</i> and <i>Gracilaria</i>."), ["C"],
  "Algin is obtained from <i>Laminaria</i> & <i>Fucus</i> – Brown algae while Carrageenan from <i>Chondrus crispus</i> – Red algae.")

q(62, "Morphology of Flowering Plants",
  p("The term 'polyadelphous' is related to"),
  opts("calyx", "gynoecium", "androecium", "corolla"), ["C"],
  "If filaments of Androecium are joined to form more than two groups but their Anthers separate, it is called polyadelphous Eg :- <i>Citrus</i>.")

q(63, "Morphology of Flowering Plants",
  p("How many plants among <i>Indigofera, Sesbania, Salvia, Allium, Aloe</i>, mustard, groundnut, radish, gram and turnip have stamens with different lengths in their flowers?"),
  opts("Six", "Three", "Four", "Five"), ["C"],
  "<i>Salvia</i>, Mustard, Radish and turnip have stamens with different lengths in their flowers.")

at(31)

q(64, "Morphology of Flowering Plants",
  p("Radial symmetry is found in the flowers of"),
  opts("<i>Cassia</i>", "<i>Brassica</i>", "<i>Trifolium</i>", "<i>Pisum</i>"), ["B"],
  "<i>Cassia, Trifolium</i> & <i>Pisum</i> have zygomorphic flowers while <i>Brassica</i> has Actinomorphic flowers (Radial symmetry).")

q(65, "Morphology of Flowering Plants",
  p("Free-central placentation is found in"),
  opts("Citrus", "<i>Dianthus</i>", "<i>Argemone</i>", "<i>Brassica</i>"), ["B"],
  "Free central placentation is found in <i>Dianthus</i>.")

q(66, "Anatomy of Flowering Plants",
  p("Cortex is the region found between"),
  opts("endodermis and vascular bundle", "epidermis and stele", "pericycle and endodermis", "endodermis and pith"), ["B"],
  "Sequence from outside to inside in T.S. of stem is epidermis, hypodermis, cortex, endodermis, stele (pericycle + vascular tissues + pith) hence cortex is present between epidermis & stele.")

at(32)

q(67, "Anatomy of Flowering Plants",
  p("The balloon-shaped structures called tyloses"),
  opts("are linked to the ascent of sap through xylem vessels", "originate in the lumen of vessels",
       "characterize the sapwood", "are extensions of xylem parenchyma cells into vessels"), ["D"],
  "Balloon like parenchymatous ingrowth in vessels called tyloses which inhibits transportation of water & minerals in xylem.")

q(68, "Biomolecules",
  p("A non-proteinaceous enzyme is"),
  opts("deoxyribonuclease", "lysozyme", "Ribozyme", "ligase"), ["C"],
  "Ribozyme is non proteinaceous enzyme as it is 23 rRNA acts as a catalyst during protein synthesis.")

q(69, "Cell: The Unit of Life",
  p("Select the <b>mismatch</b>."),
  opts("Methanogens-Prokaryotes", "Gas vacuoles-Green bacteria", "Large central vacuoles-Animal cells", "Protists-Eukaryotes"), ["C"],
  "Animal cells do not contain large central vacuole, their vacuole is poorly developed or absent.")

at(33)

q(70, "Biological Classification",
  p("Select the <b>wrong</b> statement."),
  opts("<i>Mycoplasma</i> is a wall-less microorganism.", "Bacterial cell wall is made up of peptidoglycan.",
       "Pili and fimbriae are mainly involved in motility of bacterial cells.", "Cyanobacteria lack flagellated cells."), ["C"],
  "Motility is performed by flagella only in bacterial cells while fimbriae provide attachment to base and pili forms conjugation tube during conjugation.")

q(71, "Cell: The Unit of Life",
  p("A cell organelle containing hydrolytic enzymes is"),
  opts("mesosome", "lysosome", "microsome", "ribosome"), ["B"],
  "Hydrolytic enzyme containing vesicle is called lysosome.")

q(72, "Cell Cycle and Cell Division",
  p("During cell growth, DNA synthesis takes place in"),
  opts("M phase", "S Phase", "G<sub>1</sub> phase", "G<sub>2</sub> phase"), ["B"],
  "DNA Polymerase enzyme is synthesized in G<sub>1</sub> phase but activates in 'S' phase hence DNA replication takes place in 'S' phase in the presence of DNA polymerase.")

at(34)

q(73, "Respiration in Plants",
  p("Which of the following biomolecules is common to respiration-mediated breakdown of fats, carbohydrates and proteins?"),
  opts("Acetyl CoA", "Glucose-6-phosphate", "Fructose 1,6-bisphosphate", "Pyruvic acid"), ["A"],
  "Acetyl CoA is common intermediate of fats, carbohydrates & proteins during aerobic respiration.")

q(74, "Plant Growth and Development",
  p("A few drops of sap were collected by cutting across a plant stem by a suitable method. The sap was tested chemically. Which one of the following test results indicates that it is phloem sap?"),
  opts("Absence of sugar", "Acidic", "Alkaline", "Low refractive index"), ["C"],
  "Phloem sap is alkaline due to actively pumping of protons from companion cells to the outer cells.")

q(75, "Plant Growth and Development",
  p("You are given a tissue with its potential for differentiation in an artificial culture. Which of the following pairs of hormones would you add to the medium to secure shoots as well as roots?"),
  opts("Gibberellin and abscisic acid", "IAA and gibberellin", "Auxin and cytokinin", "Auxin and abscisic acid"), ["C"],
  "Auxin and cytokinin ratio regulates the growth of root & shoot as low concentration of Auxin and cytokinin promotes shoot growth while higher ratio promotes root growth.")

at(35)

q(76, "Plant Growth and Development",
  p("Phytochrome is a"),
  opts("chromoprotein", "flavoprotein", "glycoprotein", "lipoprotein"), ["A"],
  "Phytochromes are chromoproteins.")

q(77, "Plant Growth and Development",
  p("Which is essential for the growth of root tip?"),
  opts("Mn", "Zn", "Fe", "Ca"), ["D"],
  "Ca promotes the growth of root tip.",
  note="Answer: Resonance paper prints (1), Resonance key gives (4); (4) Ca is correct because calcium is required for cell division and growth of root tips, as the printed solution itself states.")

at(36)

q(78, "Photosynthesis in Higher Plants",
  p("The process which makes major difference between C<sub>3</sub> and C<sub>4</sub> plants is"),
  opts("respiration", "glycolysis", "Calvin cycle", "photorespiration"), ["D"],
  "Photorespiration differentiates C<sub>3</sub> plants from C<sub>4</sub> plants due to having high CO<sub>2</sub> concentration around RuBP in bundle sheath cells.")

q(79, "Sexual Reproduction in Flowering Plants",
  p("Which one of the following statements is <b>not</b> correct?"),
  opts("Water hyacinth, growing in the standing water, drains oxygen from water that leads to the death of fishes.",
       "Offspring produced by the asexual reproduction are called clone.",
       "Microscopic, motile asexual reproductive structures are called zoospores.",
       "In potato, banana and ginger, the plantlets arise from the internodes present in the modified stem."), ["D"],
  "Plantlet always arise from nodes of stem or modified stem.")

at(37)

q(80, "Sexual Reproduction in Flowering Plants",
  p("Which one of the following generates new genetic combinations leading to variation?"),
  opts("Nucellar polyembryony", "Vegetative reproduction", "Parthenogenesis", "Sexual reproduction"), ["D"],
  p("New genetic combination develops after sexual reproduction due to following reasons",
    "(1) Crossing over during gamete formation",
    "(2) Chance combination of gametic fusion"))

q(81, "Sexual Reproduction in Flowering Plants",
  p("Match <b>Column-I</b> with <b>Column-II</b> and select the correct option using the codes given below:",
    table([("a. Pistils fused together", "(i) Gametogenesis"), ("b. Formation of gametes", "(ii) Pistillate"),
           ("c. Hyphae of higher Ascomycetes", "(iii) Syncarpous"), ("d. Unisexual female flower", "(iv) Dikaryotic")])),
  codes(("(iii)", "(i)", "(iv)", "(ii)"), ("(iv)", "(iii)", "(i)", "(ii)"),
        ("(ii)", "(i)", "(iv)", "(iii)"), ("(i)", "(ii)", "(iv)", "(iii)")),
  ["A"], None)

at(38)

q(82, "Sexual Reproduction in Flowering Plants",
  p("In majority of angiosperms"),
  opts("a small central cell is present in the embryo sac", "egg has a filiform apparatus",
       "there are numerous antipodal cells", "reduction division occurs in the megaspore mother cells"), ["D"], None)

q(83, "Sexual Reproduction in Flowering Plants",
  p("Pollination in water hyacinth and water lily is brought about by the agency of"),
  opts("bats", "water", "insects or wind", "birds"), ["C"], None)

q(84, "Sexual Reproduction in Flowering Plants",
  p("The ovule of an angiosperm is technically equivalent to"),
  opts("megaspore", "megasporangium", "megasporophyll", "megaspore mother cell"), ["B"], None)

at(39)

q(85, "Molecular Basis of Inheritance",
  p("Taylor conducted the experiments to prove semiconservative mode of chromosome replication on"),
  opts("<i>E. coli</i>", "<i>Vinca rosea</i>", "<i>Vicia faba</i>", "<i>Drosophila melanogaster</i>"), ["C"], None)

q(86, "Principles of Inheritance and Variation",
  p("The mechanism that causes a gene to move from one linkage group to another is called"),
  opts("crossing-over", "inversion", "duplication", "translocation"), ["D"], None)

q(87, "Molecular Basis of Inheritance",
  p("The equivalent of a structural gene is"),
  opts("recon", "muton", "cistron", "operon"), ["C"], None)

at(40)

q(88, "Principles of Inheritance and Variation",
  p("A true breeding plant is"),
  opts("Always homozygous recessive in its genetic constitution", "One that is able to bred on its own",
       "Produced due to cross pollination among unrelated plants", "near homozygous and produces offsspiring of its kind"),
  ["D"], None)

q(89, "Molecular Basis of Inheritance",
  p("Which of the following rRNAs acts as structural RNA as well as ribozyme in bacteria?"),
  opts("5.8S rRNA", "5S rRNA", "18S rRNA", "23S rRNA"), ["D"], None)

q(90, "Biotechnology: Principles and Processes",
  p("Stirred-tank bioreactors have been designed for"),
  opts("ensuring anaerobic conditions in the culture vessel", "purification of product",
       "addition of preservatives to the product", "availability of oxygen throughout the process"), ["D"], None)

paper.save()
