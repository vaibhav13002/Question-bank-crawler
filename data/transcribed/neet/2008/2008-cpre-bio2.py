"""AIPMT 2008 Preliminary, Biology upper half (Q151 - Q200 as printed; Biology is Q101-Q200), from the easybiologyclass
copy of the paper with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(151, "Chemical Coordination and Integration",
  p("The blood calcium level is lowered by the deficiency of:"),
  opts("both calcitonin and parathormone", "calcitonin", "parathormone", "thyroxine"), ["C"], None)

q(152, "Photosynthesis in Higher Plants",
  p(r"The C<sub>4</sub> plants are photosynthetically more efficient than C<sub>3</sub> plants because:"),
  opts(r"the CO<sub>2</sub> efflux is not prevented", "they have more chloroplasts",
       r"the CO<sub>2</sub> compensation point is more",
       r"CO<sub>2</sub> generated during photorespiration is trapped and recycled through PEP carboxylase"),
  ["D"], None,
  note="Answer: the source prints (2), which is wrong; (4) is correct because C4 plants have no net photorespiratory loss "
       "(the CO2 released is re-fixed by PEP carboxylase) and they do not simply have more chloroplasts.")

q(153, "Animal Kingdom", p("Which one of the following phyla is correctly matched with its two general characteristics?"),
  opts("Echinodermata — Pentamerous radial symmetry and mostly internal fertilization",
       "Mollusca — Normally oviparous and development through a trochophore or veliger larva",
       "Arthropoda — Body divided into head, thorax and abdomen and respiration by tracheae",
       "Chordata — Notochord at some stage and separate anal and urinary openings to the outside"),
  ["B"], None)

q(154, "Cell: The Unit of Life", p("In germinating seeds fatty acids are degraded exclusively in the:"),
  opts("peroxisomes", "mitochondria", "proplastids", "glyoxysomes"), ["D"], None)

q(155, "Neural Control and Coordination", p("Which one of the following is the correct difference between <b>Rod cells</b> and <b>Cone cells</b> of our retina?"),
  opts("Overall function: Rod cells — vision in poor light; Cone cells — colour vision and detailed vision in bright light",
       "Distribution: Rod cells — more concentrated in centre of retina; Cone cells — evenly distributed all over retina",
       "Visual acuity: Rod cells — high; Cone cells — low",
       "Visual pigment contained: Rod cells — Iodopsin; Cone cells — Rhodopsin"),
  ["A"], None)

q(156, "Biological Classification",
  p("In the light of recent classification of living organisms into three domains of life (bacteria, archaea and eukarya), which one of the following statements is true about archaea?"),
  opts("Archaea completely differ from both prokaryotes and eukaryotes", "Archaea completely differ from prokaryotes",
       "Archaea resemble eukarya in all respects", "Archaea have some novel features that are absent in other prokaryotes and eukaryotes"),
  ["D"], None)

q(157, "Microbes in Human Welfare", p("Which one of the following proved effective for biological control of nematodal disease in plants?"),
  opts("<i>Gliocladium virens</i>", "<i>Paecilomyces lilacinus</i>", "<i>Pisolithus tinctorius</i>", "<i>Pseudomonas cepacia</i>"),
  ["B"], None)

q(158, "Biodiversity and Conservation",
  p("A lake near a village suffered heavy mortality of fishes within a few days. Consider the following reasons for this?",
    "(i) Lots of urea and phosphate fertilizer were used in the crops in the vicinity",
    "(ii) the area was sprayed with DDT by an aircraft",
    "(iii) The lake water turned green and stinky",
    "(iv) Phytoplankton populations in the lake declined initially thereby greatly reducing photosynthesis",
    "Which two of the above were the main causes of fish mortality in the lake?"),
  opts("(i), (iii)", "(i), (ii)", "(ii), (iii)", "(iii), (iv)"), ["A"], None)

TABLE = ("<table><thead><tr><th>Area and Number of Habitats</th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th><th>F</th>"
         "<th>G</th><th>H</th><th>I</th><th>J</th></tr></thead><tbody>"
         "<tr><td>a (11)</td><td>2.3</td><td>1.2</td><td>0.52</td><td>6.0</td><td>-</td><td>3.1</td><td>1.1</td><td>9.0</td><td>-</td><td>10.3</td></tr>"
         "<tr><td>b (11)</td><td>10.2</td><td>-</td><td>0.62</td><td>-</td><td>1.5</td><td>3.0</td><td>-</td><td>8.2</td><td>1.1</td><td>11.2</td></tr>"
         "<tr><td>c (13)</td><td>11.3</td><td>0.9</td><td>0.48</td><td>2.4</td><td>1.4</td><td>4.2</td><td>0.8</td><td>8.4</td><td>2.2</td><td>4.1</td></tr>"
         "<tr><td>d (12)</td><td>3.2</td><td>10.2</td><td>11.1</td><td>4.8</td><td>0.4</td><td>3.3</td><td>0.8</td><td>7.3</td><td>11.3</td><td>2.1</td></tr>"
         "</tbody></table>")
q(159, "Biodiversity and Conservation",
  p("The table below gives the populations (in thousands) of ten species (A-J) in four areas (a-d) consisting of the number of habitats given within brackets against each. Study the table and answer the question which follows:",
    "Species, and their populations (in thousands) in the areas" + TABLE,
    "Which area out of a to d shows maximum species diversity?"),
  opts("d", "a", "b", "c"), ["A"], None)

at(17)

q(160, "Neural Control and Coordination", p("During the propagation of a nerve impulse, the action potential results from the movement of:"),
  opts(r"K<sup>+</sup> ions from intracellular fluid to extracellular fluid", r"Na<sup>+</sup> ions from extracellular fluid to intracellular fluid",
       r"K<sup>+</sup> ions from extracellular fluid to intracellular fluid", r"Na<sup>+</sup> ions from intracellular fluid to extracellular fluid"),
  ["B"], None)

q(161, "Ecosystem",
  p("Consider the following statements concerning food chains:",
    "(i) Removal of 80% tigers from an area resulted in greatly increased growth of vegetation",
    "(ii) Removal of most of the carnivores resulted in an increased population of deers",
    "(iii) The length of food chains is generally limited to 3-4 trophic levels due to energy loss",
    "(iv) The length of food chains may vary from 2 to 8 trophic levels"),
  opts("(i), (iv)", "(i), (ii)", "(ii), (iii)", "(iii), (iv)"), ["C"], None)

q(162, "Microbes in Human Welfare", p("Modern detergents contain enzyme preparations of:"),
  opts("thermoacidophiles", "thermophiles", "acidophiles", "alkaliphiles"), ["D"], None)

q(163, "Biotechnology and its Applications", p("What is antisense technology?"),
  opts("When a piece of RNA that is complementary in sequence is used to stop expression of a specific gene",
       "RNA polymerase producing DNA", "A cell displaying a foreign antigen used for synthesis of antigens",
       "Production of somaclonal variants in tissue cultures"),
  ["A"], None)

q(164, "Human Health and Disease", p("Cornea transplant in humans is almost never rejected. This is because:"),
  opts("It is composed of enucleated cells", "It is a non-living layer", "Its cells are least penetrable by bacteria", "It has no blood supply"),
  ["D"], None)

q(165, "Evolution",
  p("Which one of the following is incorrect about the characteristics of protobionts (coacervates and microspheres) as envisaged in the abiogenic origin of life?"),
  opts("They were partially isolated from the surrounding", "They could maintain an internal environment",
       "They were able to reproduce", "They could separate combinations of molecules from the surroundings"),
  ["C"], None)

q(166, "Body Fluids and Circulation", p("In humans, blood passes from the post caval to the diastolic right atrium of heart due to:"),
  opts("stimulation of the sino auricular node", "pressure difference between the post caval and atrium",
       "pushing open of the venous valves", "suction pull"),
  ["B"], None)

q(167, "Anatomy of Flowering Plants", p("Which one of the following is resistant to enzyme action?"),
  opts("Pollen exine", "Leaf cuticle", "Cork", "Wood fibre"), ["A"], None)

q(168, "Biodiversity and Conservation",
  p("According to Central Pollution Control Board (CPCB), which particulate size in diameter (in micrometers) of the air pollutants is responsible for greatest harm to human health?"),
  opts("1.0 or less", "5.2-2.5", "2.5 or less", "1.5 or less"), ["C"], None)

q(169, "Biological Classification", p("Cellulose is the major component of cell walls of:"),
  opts("<i>Pseudomonas</i>", "<i>Saccharomyces</i>", "<i>Pythium</i>", "<i>Xanthomonas</i>"), ["C"], None)

q(170, "Sexual Reproduction in Flowering Plants", p("What does the filiform apparatus do at the entrance into ovule?"),
  opts("It brings about opening of the pollen tube", "It guides pollen tube from a synergid to egg",
       "It helps in the entry of pollen tube into a synergid", "It prevents entry of more than one pollen tube into the embryo sac"),
  ["C"], None)

at(18)

q(171, "Human Health and Disease",
  p("Match the disease in Column I with the appropriate items (pathogen/ prevention/ treatment) in Column II.",
    "<table><thead><tr><th>Column I</th><th>Column II</th></tr></thead><tbody>"
    "<tr><td>(A) Amoebiasis</td><td>(i) <i>Treponema pallidum</i></td></tr>"
    "<tr><td>(B) Diphtheria</td><td>(ii) Use only sterilized food and water</td></tr>"
    "<tr><td>(C) Cholera</td><td>(iii) DPT Vaccine</td></tr>"
    "<tr><td>(D) Syphilis</td><td>(iv) Use oval rehydration therapy</td></tr></tbody></table>"),
  opts("A = (ii), B = (i), C = (iii), D = (iv)", "A = (ii), B = (iii), C = (iv), D = (i)",
       "A = (i), B = (ii), C = (iii), D = (iv)", "A = (ii), B = (iv), C = (i), D = (iii)"),
  ["B"], None)

q(172, "Biomolecules",
  p("Carbohydrates are commonly found as starch in plant storage organs. Which of the following five (1-5) properties of starch make it useful as a storage material?",
    "(1) Easily translocated", "(2) Chemically non-reactive", "(3) Easily digested by animals",
    "(4) Osmotically inactive", "(5) Synthesized during photosynthesis"),
  opts("(1), (3) and (5)", "(1) and (5)", "(2) and (3)", "(2) and (4)"), ["D"], None)

q(173, "Ecosystem", p("The slow rate of decomposition of fallen logs in nature is due to their:"),
  opts("anaerobic environment around them", "low cellulose content", "low moisture content", "poor nitrogen content"),
  ["D"], None,
  note="Answer: the source prints (3), which is wrong; (4) is correct because logs have a high lignin and carbon-to-nitrogen "
       "ratio (poor nitrogen content) and are not low in moisture or cellulose.")

q(174, "Biotechnology and its Applications", p("Cry1 endotoxins obtained from <i>Bacillus thuringiensis</i> are effective against:"),
  opts("Nematodes", "Boll worms", "Mosquitoes", "Flies"), ["B"], None)

q(175, "Reproductive Health",
  p("Consider the statements given below regarding contraception and answer as directed thereafter:",
    "(i) Medical Termination of Pregnancy (MTP) during first trimester is generally safe",
    "(ii) Generally chances of conception are nil until mother breast-feeds the infant upto two years",
    "(iii) Intrauterine devices like copper-T are effective contraceptives",
    "(iv) Contraception pills may be taken upto one week after coitus to prevent conception",
    "Which two of the above statement are correct?"),
  opts("(i), (iii)", "(i), (ii)", "(ii), (iv)", "(iii), (iv)"), ["A"], None)

q(176, "Biological Classification", p("Bacterial leaf blight of rice is caused by a species of:"),
  opts("<i>Alternaria</i>", "<i>Erwinia</i>", "<i>Xanthomonas</i>", "<i>Pseudomonas</i>"), ["C"], None)

q(177, "Microbes in Human Welfare", p("<i>Trichoderma harzianum</i> has proved a useful microorganism for:"),
  opts("gene transfer in higher plants", "biological control of soil-borne plant pathogens",
       "bioremediation of contaminated soils", "reclamation of wastelands"),
  ["B"], None)

q(178, "Evolution", p("Which one of the following pairs of items correctly belongs to the category of organs mentioned against it?"),
  opts("Nephridia of earthworm and malpighian tubules of cockroach — Excretory organs",
       "Wings of honeybee and wings of crow — Homologous organs",
       "Thorn of <i>Bougainvillea</i> and tendrils of <i>Cucurbita</i> — Analogous organs",
       "Nictitating membrane and blind spot in human eye — Vestigial organs"),
  ["A"], None)

q(179, "Human Health and Disease", p("To which type of barriers under innate immunity, do the saliva in the mouth and the tears from the eyes, belong?"),
  opts("Physiological barriers", "physical barriers", "Cytokine barriers", "Cellular barriers"), ["A"], None)

q(180, "Animal Kingdom",
  p("Which one of the following groups of three animals each is correctly matched with their one characteristic morphological feature?"),
  opts("Scorpion, Spider, Cockroach — Ventral solid central nervous system",
       "Cockroach, Locust, <i>Taenia</i> — Metameric segmentation",
       "Liver fluke, Sea anemone, Sea cucumber — Bilateral symmetry",
       "Centipede, Prawn, Sea urchin — Jointed appendages"),
  ["A"], None)

at(19)

q(181, "Biotechnology and its Applications", p("A transgenic food crop which may help in solving the problem of night-blindness in developing countries is:"),
  opts("<i>Bt</i>. Soybean", "Golden rice", "Flavr Savr tomatoes", "Starlink maize"), ["B"], None)

q(182, "Structural Organisation in Animals",
  p("Which one of the following is the correct matching of the site of action on the given substrate, the enzyme acting upon it and the end product?"),
  opts("Small intestine — Proteins → (Pepsin) Amino acids", "Stomach — Fats → (Lipase) Micelles",
       "Duodenum — Triglycerides → (Trypsin) Monoglycerides",
       "Small intestine — Starch → (α-amylase) Disaccharide (Maltose)"),
  ["D"], None)

q(183, "Structural Organisation in Animals", p("What will happen if the secretion of parietal cells of gastric glands is blocked with an inhibitor?"),
  opts("In the absence of HCl secretion, inactive pepsinogen is not converted into the active enzyme pepsin",
       "Enterokinase will not be released from the duodenal mucosa and so trypsinogen is not converted to trypsin",
       "Gastric juice will be deficient in chymosin", "Gastric juice will be deficient in pepsinogen"),
  ["A"], None)

q(184, "Plant Growth and Development", p("Nitrogen fixation in root nodules of <i>Alnus</i> is brought about by:"),
  opts("<i>Frankia</i>", "<i>Azorhizobium</i>", "<i>Bradyrhizobium</i>", "<i>Clostridium</i>"), ["A"], None)

q(185, "Human Health and Disease", p("Which one of the following is the correct statement regarding the particular psychotropic drug specified?"),
  opts("Morphine leads to delusions and disturbed emotions", "Barbiturates cause relaxation and temporary euphoria",
       "Hashish causes after thought perceptions and hallucinations", "Opium stimulates nervous system and causes hallucinations"),
  ["B"], None)

q(186, "Respiration in Plants", p("The energy-releasing process in which the substrate is oxidized without an external electron acceptor is called:"),
  opts("aerobic respiration", "glycolysis", "fermentation", "photorespiration"), ["C"], None)

q(187, "Breathing and Exchange of Gases", p("The haemoglobin of a human foetus:"),
  opts("has only 2 protein subunits instead of 4", "has a higher affinity for oxygen than that of an adult",
       "has a lower affinity for oxygen than that of an adult", "its affinity for oxygen is the same as that of an adult"),
  ["B"], None)

q(188, "Sexual Reproduction in Flowering Plants", p("Which one of the following pairs of plant structures has haploid number of chromosomes?"),
  opts("Nucellus and antipodal cells", "Egg nucleus and secondary nucleus", "Megaspore mother cell and antipodal cells", "Egg cell and antipodal cells"),
  ["D"], None)

q(189, "Locomotion and Movement", p("Which one of the following items gives its correct total number?"),
  opts("Types of diabetes — 3", "Cervical vertebrae in humans — 8", "Floating ribs in humans — 4", "Amino acids found in proteins — 16"),
  ["C"], None)

q(190, "Cell: The Unit of Life",
  p("Keeping in view the \"fluid mosaic model\" for the structure of cell membrane, which one of the following statements is correct with respect to the movement of lipids and proteins from one lipid monolayer to the other (described as flip-flop movement)?"),
  opts("While proteins can flip-flop, lipids cannot", "neither lipids, nor proteins can flip-flop", "Both lipids and proteins can flip-flop",
       "While lipids can rarely flip-flop proteins cannot"),
  ["D"], None)

q(191, "Biological Classification", p("Which one of the following is linked to the discovery of Bordeaux mixture as a popular fungicide?"),
  opts("Loose smut of wheat", "Black rust of wheat", "Bacterial leaf blight of rice", "Downy mildew of grapes"), ["D"], None)

at(20)

q(192, "Biotechnology and its Applications", p("Main objective of production/use of herbicide resistant GM crops is to:"),
  opts("encourage eco-friendly herbicides", "reduce herbicide accumulation in food articles for health safety",
       "eliminate weeds from the field without the use of manual labour", "eliminate weeds from the field without the use of herbicides"),
  ["C"], None)

q(193, "Animal Kingdom", p("Which one of the following in birds, indicates their reptilian ancestry?"),
  opts("Two special chambers crop and gizzard in their digestive tract", "Eggs with a calcareous shell",
       "Scales on their hind limbs", "Four-chambered heart"),
  ["C"], None)

q(194, "Human Health and Disease",
  p("Consider the following statements about biomedical technologies,",
    "(i) During open heart surgery blood is circulated in the heart-lung machine",
    "(ii) Blockage in coronary arteries is removed by angiography",
    "(iii) Computerised Axial Tomography (CAT) shows detailed internal structure as seen in a section of body.",
    "(iv) X-ray provides clear and detailed images of organs like prostate glands and lungs",
    "Which two of the above statements are correct?"),
  opts("(i) and (iii)", "(i) and (ii)", "(ii) and (iv)", "(iii) and (iv)"), ["A"], None)

q(195, "Animal Kingdom", p("<i>Ascaris</i> is characterized by :"),
  opts("presence of true coelom but absence of metamerism", "presence of true coelom and metamerism (metamerisation)",
       "absence of true coelom but presence of metamerism", "presence of neither true coelom nor metamerism"),
  ["D"], None)

q(196, "Human Reproduction", p("In humans, at the end of the first meiotic division, the male germ cells differentiate into the:"),
  opts("spermatids", "spermatogonia", "primary spermatocytes", "secondary spermatocytes"), ["D"], None)

q(197, "Photosynthesis in Higher Plants", p("Electrons from excited chlorophyll molecule of photosystem II are accepted first by:"),
  opts("Quinone", "Ferredoxin", "Cytochrome-b", "Cytochrome-f"), ["A"], None)

q(198, "Plant Growth and Development", p("Importance of day length in flowering of plants was first shown in:"),
  opts("Cotton", "<i>Petunia</i>", "<i>Lemna</i>", "Tobacco"), ["D"], None)

q(199, "Morphology of Flowering Plants", p("The fleshy receptacle of syconus of fig encloses a number of:"),
  opts("berries", "mericarps", "achenes", "samaras"), ["C"], None)

q(200, "Evolution", p("Which one of the following scientist's name is correctly matched with the theory put fourth by him?"),
  opts("deVries — Natural selection", "Mendel — Theory of pangenesis", "Weismann — Theory of continuity of germplasm",
       "Pasteur — Inheritance of acquired characters"),
  ["C"], None)

paper.save()
