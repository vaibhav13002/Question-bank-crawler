"""AIPMT 2011 Preliminary, Code A, Biology: lower half (Q101 - Q150 as printed; Biology is Q101 - Q200), from Easy Biology Class's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(101, "Morphology of Flowering Plants", p('The "Eyes" of the potato tuber are'),
  opts("Axillary buds", "Root buds", "Flower buds", "Shoot buds"), ["A"],
  p("Axillary buds developing at nodes/notch/eyes."))

q(102, "Biological Classification", p("Organisms called Methanogens are most abundant in a"),
  opts("Hot spring", "Sulphur rock", "Cattle yard", "Polluted stream"), ["C"],
  p("Methanogens are archaebacteria abundant in cattle yard, and paddy fields."))

q(103, "The Living World", p("Which one of the following have the highest number of species in nature?"),
  opts("Angiosperms", "Fungi", "Insects", "Birds"), ["C"],
  p("The largest phylum in animal kingdom is arthropoda, and the largest class is insecta with 7,50,000 species."))

q(104, "Plant Kingdom", p("Archegoniophore is present in"),
  opts("<i>Funaria</i>", "<i>Marchantia</i>", "<i>Chara</i>", "<i>Adiantum</i>"), ["B"],
  p("Stalk bearing archegonial cluster at tip in <i>Marchantia</i> thallus."))

q(105, "Plant Kingdom",
  p("Compared with the gametophytes of the bryophytes the gametophytes of vascular plants tend to be"),
  opts("Smaller and to have smaller sex organs", "Smaller but to have larger sex organs",
       "Larger but to have smaller sex organs", "Larger and to have larger sex organs"), ["A"],
  p("Gametophytes are reduced and few celled in all vascular plants."))

q(106, "Plant Kingdom", p("The gametophyte is not an independent, free-living generation in"),
  opts("<i>Pinus</i>", "<i>Polytrichum</i>", "<i>Adiantum</i>", "<i>Marchantia</i>"), ["A"],
  p("In gymnosperms and angiosperms gametophytes are dependent on sporophyte."))

q(107, "Cell: The Unit of Life", p("Important site for formation of glycoproteins and glycolipids is"),
  opts("Lysosome", "Vacuole", "Golgi apparatus", "Plastid"), ["C"],
  p("Golgi complex performs glycosyl transferase activity for addition of glycans on lipids and proteins."))

at(27)

q(108, "Cell: The Unit of Life", p("Peptide synthesis inside a cell takes place in"),
  opts("Ribosomes", "Chloroplast", "Mitochondria", "Chromoplast"), ["A"],
  p("Ribosomes are site of peptide bond formation."))

q(109, "Cell: The Unit of Life", p("In eubacteria, a cellular component that resembles eukaryotic cell is"),
  opts("Cell wall", "Plasma membrane", "Nucleus", "Ribosomes"), ["B"],
  p("Lipoprotein cell membrane is found in both but ribosomes are of different kinds."))

q(110, "Principles of Inheritance and Variation", p("Mutations can be induced with"),
  opts("Gamma radiations", "Infra Red radiations", "IAA", "Ethylene"), ["A"],
  p("Mutation can be induced with high energy radiations like UV rays, gamma rays, which cause change in the structure of DNA."))

q(111, "Biodiversity and Conservation",
  p("A collection of plants and seeds having diverse alleles of all the genes of a crop is called"),
  opts("Genome", "Herbarium", "Germplasm", "Gene library"), ["C"],
  p("Germplasm can be selected as seed or plantlets for their superior traits."))

q(112, "Molecular Basis of Inheritance", p("Which one of the following also acts as a catalyst in a bacterial cell?"),
  opts("23 S rRNA", "5 S rRNA", "sn RNA", "hn RNA"), ["A"],
  p("23 S rRNA is catalytic RNA."))

q(113, "Morphology of Flowering Plants", p("Which one of the following statements is correct?"),
  opts("Flower of tulip is a modified shoot", "In tomato, fruit is a capsule",
       "Seeds of orchids have oil-rich endosperms", "Placentation in primrose is basal"), ["A"],
  p("Tomato - Berry, Orchid seed - no endosperm formation, Primrose - Free central placentation"))

at(28)

q(114, "Morphology of Flowering Plants", p("The correct floral formula of chilli is"),
  [{"label": "A", "body": img(114, 28, (170, 86, 335, 138), "floral formula: actinomorphic bisexual, K5 C5 A(5) G2, with arrow joining C and A")},
   {"label": "B", "body": img(114, 28, (636, 86, 800, 138), "floral formula: actinomorphic bisexual, K(5) C5 A5 G(2)")},
   {"label": "C", "body": img(114, 28, (170, 144, 335, 198), "floral formula: actinomorphic bisexual, K(5) C(5) A5 G(2), with arrow joining C and A")},
   {"label": "D", "body": img(114, 28, (636, 144, 800, 198), "floral formula: actinomorphic bisexual, K(5) C(5) A(5) G2")}],
  ["C"], p("Chilli belongs to Solanaceae."))

q(115, "Plant Growth and Development", p("Nitrifying bacteria"),
  opts("Reduce nitrates to free nitrogen", "Oxidize ammonia to nitrates",
       "Convert free nitrogen to nitrogen compounds", "Convert proteins into ammonia"), ["B"],
  p(r"\(\mathrm{NH_3 \xrightarrow{Step\ (1)} NO_2^- \xrightarrow{Step\ (2)} NO_3^-}\)",
    "Step (1) - Nitrification by <i>Nitrosomonas</i>", "Step (2) - Nitratification by <i>Nitrocystis</i>"))

q(116, "Plant Growth and Development",
  p("The function of leghaemoglobin in the root nodules of legumes is"),
  opts("Expression of <i>nif</i> gene", "Inhibition of nitrogenase activity", "Oxygen removal", "Nodule differentiation"), ["C"],
  p(r"LHB is \(\mathrm{O_2}\) scavenger."))

q(117, "Plant Growth and Development", p("Which one of the following elements in plants is not remobilised?"),
  opts("Sulphur", "Phosphorus", "Calcium", "Potassium"), ["C"],
  p("Calcium is not remobilised, as it is a structural component in cell."))

q(118, "Morphology of Flowering Plants", p("A drupe develops in"),
  opts("Tomato", "Mango", "Wheat", "Pea"), ["B"],
  p("Tomato - Berry, Wheat - Caryopsis, Pea - Legume"))

q(119, "Anatomy of Flowering Plants", p("Ground tissue includes"),
  opts("All tissues internal to endodermis", "All tissues external to endodermis",
       "All tissues except epidermis and vascular bundles", "Epidermis and cortex"), ["C"],
  p("Ground tissue system includes - cortex, endodermis, pericycle and pith."))

q(120, "Anatomy of Flowering Plants",
  p("In land plants the guard cells differ from other epidermal cells in having"),
  opts("Chloroplasts", "Cytoskeleton", "Mitochondria", "Endoplasmic reticulum"), ["A"],
  p("Guard cells are specialised chlorophyllous epidermal cells."))

at(29)

q(121, "Morphology of Flowering Plants", p("The ovary is half inferior in flowers of"),
  opts("Guava", "Peach", "Cucumber", "Cotton"), ["B"],
  p("Ovary is half inferior in perigynous flowers."))

q(122, "Anatomy of Flowering Plants", p("The cork cambium, cork and secondary cortex are collectively called"),
  opts("Phellem", "Phelloderm", "Phellogen", "Periderm"), ["D"],
  p("Phellem, phellogen and phelloderm are collectively called periderm."))

q(123, "Morphology of Flowering Plants", p("Which one of the following is wrongly matched?"),
  opts("<i>Cassia</i> - Imbricate aestivation", "Root pressure - Guttation", "<i>Puccinia</i> - Smut",
       "Root - Exarch protoxylem"), ["C"],
  p("<i>Puccinia</i> - rust fungi."))

q(124, "Morphology of Flowering Plants", p("Flowers are Zygomorphic in"),
  opts("<i>Datura</i>", "Mustard", "Gulmohur", "Tomato"), ["C"],
  p("<i>Datura</i>, mustard and tomato have actinomorphic flowers."))

q(125, "Photosynthesis in Higher Plants", p("CAM helps the plants in"),
  opts("Reproduction", "Conserving water", "Secondary growth", "Disease resistance"), ["B"],
  p("These are succulent plants with water storing cells."))

q(126, "Photosynthesis in Higher Plants", p("Of the total incident solar radiation the proportion of PAR is"),
  opts("More than 80%", "About 70%", "About 60%", "Less than 50%"), ["D"],
  p("Plants capture 2-10% of PAR."))

q(127, "Plant Kingdom", p("A prokaryotic autotrophic nitrogen fixing symbiont is found in"),
  opts("<i>Pisum</i>", "<i>Alnus</i>", "<i>Cycas</i>", "<i>Cicer</i>"), ["C"],
  p("<i>Anabaena cycadae</i> is a BGA found in coralloid roots of <i>Cycas</i>."))

q(128, "Sexual Reproduction in Flowering Plants", p("Nucellar polyembryony is reported in species of"),
  opts("<i>Brassica</i>", "<i>Citrus</i>", "<i>Gossypium</i>", "<i>Triticum</i>"), ["B"],
  p("Nucellus polyembryony is common in <i>Citrus</i>, mango and <i>Opuntia</i>."))

at(30)

q(129, "Sexual Reproduction in Flowering Plants", p("Filiform apparatus is a characteristic feature of"),
  opts("Zygote", "Suspensor", "Egg", "Synergid"), ["D"],
  p("These are finger like projections at micropylar end of synergids."))

q(130, "Sexual Reproduction in Flowering Plants",
  p("What would be the number of chromosomes of the aleurone cells of a plant with 42 chromosomes in its root tip cells?"),
  opts("21", "42", "63", "84"), ["C"],
  p("Aleurone is triploid and root tip is diploid."))

q(131, "Sexual Reproduction in Flowering Plants", p("Wind pollination is common in"),
  opts("Orchids", "Legumes", "Lilies", "Grasses"), ["D"],
  p("Wind pollination is common in grasses and gymnosperms."))

q(132, "Sexual Reproduction in Flowering Plants", p("In which one of the following pollination is autogamous?"),
  opts("Cleistogamy", "Geitonogamy", "Xenogamy", "Chasmogamy"), ["A"],
  p("Self pollination is favoured by cleistogamy."))

q(133, "Ecosystem", p("Mass of living matter at a trophic level in an area at any time is called"),
  opts("Standing state", "Standing crop", "Detritus", "Humus"), ["B"],
  p("Standing state represent all non-living matter in an area at a given time."))

q(134, "Biodiversity and Conservation", p("Which one of the following statements is wrong in case of Bhopal tragedy?"),
  opts("It took place in the night of December 2/3/1984", "Methyl Isocyanate gas leakage took place",
       "Thousands of human beings died", "Radioactive fall out engulfed Bhopal"), ["D"],
  p("It was not a tragedy related to radioactivity."))

q(135, "Microbes in Human Welfare", p("Secondary sewage treatment is mainly a"),
  opts("Biological process", "Physical process", "Mechanical process", "Chemical process"), ["A"],
  p("Secondary sewage treatment involves aerobic and anaerobic microbes."))

at(31)

q(136, "Biodiversity and Conservation", p("Eutrophication is often seen in"),
  opts("Mountains", "Deserts", "Fresh water lakes", "Ocean"), ["C"],
  p("It is process of enrichment of lakes by phosphates, nitrates etc."))

q(137, "Biodiversity and Conservation", p("Large woody vines are more commonly found in"),
  opts("Alpine forests", "Temperate forests", "Mangroves", "Tropical rainforests"), ["D"],
  p("Lianas and epiphytes are more common in tropical rain forest."))

q(138, "Biodiversity and Conservation",
  p("Which one of the following expanded forms of the following acronyms is correct?"),
  opts("IUCN = International Union for Conservation of Nature and Natural Resources",
       "IPCC = International Panel for Climate Change", "UNEP = United Nations Environmental Policy",
       "EPA = Environmental Pollution Agency"), ["A"],
  p("IPCC - Intergovernmental Panel for Climate Change."))

q(139, "Ecosystem", p("Which one of the following statements is correct for secondary succession?"),
  opts("It is similar to primary succession except that it has a relatively fast pace", "It begins on a bare rock",
       "It occurs on a deforested site", "It follows primary succession"), ["C"],
  p("Secondary biotic succession occurs in abandoned farm lands, burned or cut forests and lands that have been flooded."))

q(140, "Biodiversity and Conservation", p("Which one of the following shows maximum genetic diversity in India?"),
  opts("Mango", "Groundnut", "Rice", "Maize"), ["C"],
  p("Rice has more than 50,000 genetically different strains, while mango has 1000 varieties in India."))

q(141, "Microbes in Human Welfare", p("Which one of the following is not a biofertilizer?"),
  opts("Mycorrhiza", "<i>Agrobacterium</i>", "<i>Rhizobium</i>", "<i>Nostoc</i>"), ["B"],
  p("<i>Agrobacterium</i> is a gene transfer agent."))

at(32)

q(142, "Human Health and Disease",
  p("Which one of the following acts as a physiological barrier to the entry of microorganisms in human body?"),
  opts("Skin", "Epithelium of urogenital tract", "Tears", "Monocytes"), ["C"],
  p("Physiological barriers to the entry of micro-organisms in human body are tears in eyes, saliva in mouth and HCl in stomach."))

q(143, "Microbes in Human Welfare", p("Which one of the following helps in absorption of phosphorus from soil by plants?"),
  opts("<i>Anabaena</i>", "<i>Glomus</i>", "<i>Rhizobium</i>", "<i>Frankia</i>"), ["B"],
  p("<i>Glomus</i> is an endomycorrhiza for phosphorus absorption."))

q(144, "Biotechnology and its Applications",
  p("'Himgiri' developed by hybridisation and selection for disease resistance against rust pathogens is a variety of"),
  opts("Wheat", "Chilli", "Maize", "Sugarcane"), ["A"],
  p("This variety is resistant against leaf and stripe rust, hill bunt."))

q(145, "Microbes in Human Welfare",
  p("Which of the following is mainly produced by the activity of anaerobic bacteria on sewage?"),
  opts("Marsh gas", "Laughing gas", "Propane", "Mustard gas"), ["A"],
  p("It is by the activity of methanogens."))

q(146, "Biotechnology: Principles and Processes", p("Agarose extracted from sea weeds finds use in"),
  opts("Gel electrophoresis", "Spectrophotometry", "Tissue culture", "PCR"), ["A"],
  p("Agarose extracted from sea weeds finds use in gel electrophoresis."))

q(147, "Biotechnology and its Applications", p("Maximum number of existing transgenic animals is of"),
  opts("Pig", "Fish", "Mice", "Cow"), ["C"],
  p("95% of the existing transgenic animals are mice."))

q(148, "Biotechnology: Principles and Processes",
  p("Continuous addition of sugars in 'fed batch' fermentation is done to"),
  opts("Degrade sewage", "Produce methane", "Obtain antibiotics", "Purify enzymes"), ["C"], None,
  note="Answer: the printed answer is (4) Purify enzymes; (3) Obtain antibiotics is correct because fed-batch fermentation feeds sugar continuously to prolong the production phase of antibiotics such as penicillin. Printed solution dropped.")

at(33)

q(149, "Biotechnology and its Applications",
  p("The process of RNA interference has been used in the development of plants resistant to"),
  opts("Insects", "Nematodes", "Fungi", "Viruses"), ["B"],
  p("RNAi i.e., RNA interference is used in the development of plants resistant to nematode like <i>Meloidogyne incognita</i>."))

q(150, "Biotechnology and its Applications",
  p('"Jaya" and "Ratna" developed for green revolution in India are the varieties of'),
  opts("Bajra", "Maize", "Rice", "Wheat"), ["C"],
  p("Jaya and Ratna are released throughout the rice growing belts of India."))

paper.save()
