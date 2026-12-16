"""NEET-UG 2013 (5 May 2013), code W, Biology upper half (Q136 - Q180 as printed), from the Easy Biology Class solved paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-c1-bio2")
q, img, at = paper.q, paper.img, paper.at

at(42)

q(136, "Animal Kingdom",
  p("Match the name of the animal (Column I), with one characteristics (Column II), and the phylum/class (column III) to which it belongs :"),
  opts("<i>Petromyzon</i> - ectoparasite - Cyclostomata", "<i>Ichthyophis</i> - terrestrial - Reptilia",
       "<i>Limulus</i> - body covered by chitinous exoskeleton - Pisces", "<i>Adamsia</i> - radially symmetrical - Porifera"),
  ["A"], "<i>Petromyzon</i> is a vertebrate belonging to Cyclostomata (cyclo = rounded, stoma = mouth). It remains as an ectoparasite on marine fishes and turtles.")

at(43)

q(137, "Animal Kingdom", p("Which of the following are correctly matched with respect of their taxonomic classification ?"),
  opts("Flying fish, cuttlefish, silverfish - Pisces", "Centipede, millipede, spider, scorpion - Insecta",
       "House fly, butterfly, tsetsefly, silverfish - Insecta", "Spiny anteater, sea urchin, sea cucumber - Echinodermata"),
  ["C"], "House fly, butterfly, tsetse fly and silverfish are all insects.")

q(138, "Animal Kingdom", p("Which group of animals belong to the same phylum ?"),
  opts("Malarial parasite, <i>Amoeba</i>, Mosquito", "Earthworm, Pinworm, Tapeworm", "Prawn, Scorpion, <i>Locusta</i>",
       "Sponge, Sea anemone, Starfish"),
  ["C"], "Prawn, scorpion and <i>Locusta</i> all belong to phylum Arthropoda.")

q(139, "Animal Kingdom", p("One of the representatives of Phylum Arthropoda is :"),
  opts("cuttlefish", "silverfish", "pufferfish", "flying fish"), ["B"], "Silverfish belongs to phylum Arthropoda.")

q(140, "Locomotion and Movement", p("The H-zone in the skeletal muscle fibre is due to -"),
  opts("the absence of myofibrils in the central portion of A-band", "the central gap between myosin filaments in the A-band",
       "the central gap between actin filaments extending through myosin filaments in the A-band",
       "extension of myosin filaments in the central portion of the A-band."),
  ["C"], "The free ends of the thin filaments (actin) on either side of the thick filaments (myosin) partially overlap the thick filaments, leaving the central part of the thick filaments not overlapped by actin. This central part is called the H-zone.")

q(141, "Structural Organisation in Animals", p("What external changes are visible after the last moult of a cockroach nymph ?"),
  opts("Mandibles become harder", "Anal cerci develop", "Both fore wings and hind wings develop", "Labium develops"),
  ["C"], "The last nymphal stage has only wing pads; only the adult cockroach has wings.")

at(44)

q(142, "Cell: The Unit of Life", p("The Golgi complex plays a major role :"),
  opts("in trapping the light and transforming it into chemical energy", "in digesting proteins and carbohydrates",
       "as energy transferring organelles", "in post translational modification of proteins and glycosidation of lipids"),
  ["D"], "The Golgi complex is involved in glycosidation of proteins and lipids and in the formation of glycolipids and glycoproteins.")

q(143, "Cell: The Unit of Life",
  p("Which one of the following organelle in the figure correctly matches with its function ?",
    img(143, 44, (500, 470, 710, 720), "electron micrograph-style drawing of an organelle: stacked membrane sacs studded with ribosomes beside a nucleus", level=225)),
  opts("Rough endopolasmic reticulum, formation of glycoproteins", "Golgi apparatus, protein synthesis",
       "Golgi apparatus, formation of glycolipids", "Rough endoplasmic reticulum, protein synthesis"),
  ["D"], "The given figure is rough endoplasmic reticulum, which is involved in protein synthesis.")

q(144, "Biomolecules", p("Macro molecule chitin is :"),
  opts("nitrogen containing polysaccharide", "phosphorus containing polysaccharide", "sulphur containing polysaccharide",
       "simple polysaccharide"),
  ["A"], "Chitin is a polymer of N-acetyl glucosamine, so it is a nitrogen containing polysaccharide.")

q(145, "Biomolecules", p("The essential chemical components of many coenzymes are :"),
  opts("Proteins", "Nucleic acids", "Carbohydrates", "Vitamins"), ["D"],
  "Coenzymes are loosely attached organic parts of conjugated enzymes which are generally derivatives of vitamins.")

at(45)

q(146, "Cell Cycle and Cell Division",
  p("A stage in cell division is shown in the figure. Select the answer which gives correct identification of the stage with its characteristics.",
    img(146, 45, (525, 235, 665, 425), "a dividing cell in which two dark chromosome masses lie at opposite poles of an elongated cell")),
  opts("Telophase - nuclear envelop reforms, golgi complex reforms",
       "Late anaphase - chromosomes move away from equatorial plate, golgi complex not present",
       "Cytokinesis - cell plate formed, mitochondria distributed between two daughter cells",
       "Telophase - endoplasmic reticulum and nucleolus not reformed yet"),
  ["A"], "The given figure is the telophase stage, in which the nuclear envelope and Golgi complex are reformed.")

q(147, "Structural Organisation in Animals",
  p("Select the correct match of the digested products in humans given in column I with their absorption site and mechanism in column II."),
  opts("Glycine, glucose - small intestine, active", "Fructose, Na<sup>+</sup> - small intestine, passive absorption",
       "Glycerol, fatty acids - duodenum, move as chilomicrons", "Cholesterol, maltose - large intestine, active absorption"),
  ["A"], "Nutrients like amino acids, glucose and electrolytes like Na<sup>+</sup> are absorbed into the blood by active transport.")

q(148, "Chemical Coordination and Integration",
  p("A pregnant female delivers a baby who suffers from stunted growth, mental retardation, low intelligence quotient and abnormal skin.",
    "This is the result of :"),
  opts("Deficiency of iodine in diet", "Low secretion of growth hormone", "Cancer of the thyroid gland", "Over secretion of pars distalis"),
  ["A"], "Hypothyroidism during pregnancy causes defective development and maturation of the growing baby, leading to stunted growth, mental retardation, low intelligence quotient and abnormal skin.")

at(46)

q(149, "Breathing and Exchange of Gases",
  p("The figure shows a diagrammatic view of human respiratory system with labels A, B, C and D. Select the option which gives correct identification and main function and / or characteristic.",
    img(149, 46, (390, 255, 800, 540), "diagram of the human respiratory system showing trachea, bronchus, cut end of rib, lung and labels A, B, C, D", level=225)),
  opts("A-trachea long tube supported by complete cartilaginous rings for conducting inspired air",
       "B-pleural membrane - surround ribs on both sides to provide cushion against rubbing.",
       "C-Alveoli - thin walled vascular bag like structures for exchange of gases.",
       "D-Lower end of lungs - diaphragm pulls it down during inspiration."),
  ["C"], "Alveoli in the lungs are thin walled air sacs where gaseous exchange takes place.")

q(150, "Body Fluids and Circulation",
  p("Figure shows schematic plan of blood circulation in humans with labels A to D. Identify the label and give its function/s.",
    img(150, 46, (480, 845, 700, 1080), "schematic plan of human blood circulation with the heart and two loops, labelled A, B, C and D", level=225)),
  opts("A-Pulmonary vein-takes impure blood from body parts, PO<sub>2</sub> = 60 mm Hg",
       "B-Pulmonary artery - takes blood from heart to lungs, PO<sub>2</sub> = 90 mm Hg",
       "C-Vena Cava-takes blood from body parts to right auricle, PCO<sub>2</sub> = 45 mm Hg",
       "D-Dorsal aorta - takes blood from heart to body parts, PO<sub>2</sub> = 95 mm Hg"),
  ["C"], "The vena cava takes blood from body parts to the right auricle. The partial pressure of CO<sub>2</sub> is 45 mm Hg, under which CO<sub>2</sub> is taken from the tissues.")

at(47)

q(151, "Body Fluids and Circulation",
  p("The diagram given here is the standard ECG of a normal person. The P-wave represents the :",
    img(151, 47, (430, 200, 710, 320), "standard ECG trace with the waves labelled P, Q, R, S and T")),
  opts("Contraction of both the atria", "Initiation of the ventricular contraction", "Beginning of the systole", "End of systole"),
  ["A"], "The P wave in an ECG shows contraction (depolarisation) of both the atria.")

q(152, "Excretory Products and their Elimination",
  p("Figure shows human urinary system with structures labeled A to D. Select option which correctly identifies them and gives their characteristics and/or functions.",
    img(152, 47, (370, 565, 780, 870), "human urinary system showing the kidney and urinary bladder, with structures labelled A to D", level=225)),
  opts("A-Adrenal gland-located at the anterior part of Kidney. Secrete Catecholamines which stimulate glycogen breakdown",
       "B-Pelvis-broad funnel shaped space inner to hilum, directly connected to loops of Henle.",
       "C-Medulla-inner zone of kidney and contains complete nephrons.",
       "D-Cortex-outer part of kidney and do not contain any part of nephrons."),
  ["A"], "The adrenal gland releases adrenaline and noradrenaline (collectively catecholamines), which stimulate glycogen breakdown during emergencies.")

q(153, "Locomotion and Movement", p("Select the correct statement with respect to locomotion in humans :"),
  opts("A decreased level of progesterone causes osteoporosis in old people.",
       "Accumulation of uric acid crystals in joints causes their inflammation.",
       "The vertebral column has 10 thoracic vertebrae.", "The joint between adjacent vertebrae is a fibrous joint."),
  ["B"], "Gouty arthritis is caused by excessive formation of uric acid, which gets deposited in joints as monosodium salts.")

at(48)

q(154, "Locomotion and Movement", p("The characteristics and an example of a synovial joint in humans is :"),
  opts("Fluid cartilage between two bones, limited movements - Knee joint",
       "Fluid filled between two joints, provides cushion - Skull bones",
       "Fluid filled synovial cavity between two bones - Joint between atlas and axis",
       "Lymph filled between two bones, limited movement - Gliding joint between carpals"),
  ["C"], "A space called the synovial cavity is found between the two bones; this fluid-filled space provides free movement to the bones.")

q(155, "Neural Control and Coordination",
  p("A diagram showing axon terminal and synapse is given. Identify correctly at least two of A-D.",
    img(155, 48, (440, 525, 700, 780), "diagram of an axon terminal and synapse with parts labelled A, B and C", level=225)),
  opts("A-Receptor ; C-Synaptic vesicles", "B-Synaptic connection ; D-K<sup>+</sup>", "A-Neurotransmitter ; B- Synaptic cleft",
       "C-Neurotransmitter ; D-Ca<sup>++</sup>"),
  ["A"], "In this diagram the label A is the receptor for the neurotransmitter and C represents synaptic vesicles.")

q(156, "Neural Control and Coordination",
  p("Parts A, B, C and D of the human eye are shown in the diagram. Select the option which gives correct identification along with its functions/characteristics :",
    img(156, 48, (440, 1070, 720, 1285), "section of the human eye showing lens and iris with parts labelled A, B, C and D", level=225)),
  opts("A-Retina-contains photo receptors-rods and cones.", "B-Blind spot-has only a few rods and cones",
       "C-Aqueous chamber- reflects the light which does not pass through the lens",
       "D-choroid - its anterior part forms ciliary body"),
  ["A"], "In this diagram the label A is the retina, which contains the photosensory receptors, rods and cones.")

at(49)

q(157, "Chemical Coordination and Integration", p("Which of the following statements is correct in relation to the endocrine system ?"),
  opts("Adenohypophysis is under direct neural regulation of the hypothalamus",
       "Organs in the body like gastrointestinal tract, heart, kidney and liver do not produce any hormones",
       "Non-nutrient chemicals produced by the body in trace amount that act as intercellular messenger are known as hormones",
       "Releasing and inhibitory hormones are produced by the pituitary gland"),
  ["C"], "Hormones are non-nutritional chemical substances which are produced by the body or glands in trace amounts.")

q(158, "Chemical Coordination and Integration",
  p("Select the answer which correctly matches the endocrine gland with the hormone it secretes and its function/deficiency symptom :"),
  opts("Anterior pituitary - Oxytocin - Stimulates uterus contraction during child birth",
       "Posterior pituitary - Growth Hormone (GH) - Oversecretion stimulates abnormal growth",
       "Thyroid gland - Thyroxine - Lack of iodine in diet results in goitre",
       "Corpus luteum - Testosterone - stimulates spermatogenesis"),
  ["C"], "The thyroid gland synthesises thyroxine with the help of iodine, and lack of iodine in the diet results in goitre.")

q(159, "Human Reproduction", p("What is the correct sequence of sperm formation ?"),
  opts("Spermatid, spermatocyte, spermatogonia, spermatozoa", "Spermatogonia, spermatocyte, spermatozoa, spermatid",
       "Spermatogonia, spermatozoa, spermatocyte, spermatid", "Spermatogonia, spermatocyte, spermatid, spermatozoa"),
  ["D"], "The correct sequence of spermatogenesis is spermatogonia, spermatocyte, spermatid and spermatozoa.")

q(160, "Human Reproduction", p("Menstrual flow occurs due to lack of :"),
  opts("Progesterone", "FSH", "Oxytocin", "Vasopressin"), ["A"],
  "A fall in the level of progesterone results in menstrual flow due to breaking of the blood vessels of the uterine wall.")

at(50)

q(161, "Human Reproduction", p("Which one of the following is not the function of placenta ? it :"),
  opts("facilitates supply of oxygen and nutrients to embryo", "secretes estrogen",
       "Facilitates removal of carbon dioxide and waste material from embryo", "Secretes oxytocin during parturition"),
  ["D"], "Oxytocin is released from the neurohypophysis of the pituitary gland at the time of child birth, not by the placenta.")

q(162, "Reproductive Health", p("One of the legal methods of birth control is :"),
  opts("abortion by taking an appropriate medicine", "by abstaining from coitus from day 10 to 17 of the menstrual cycle",
       "by having coitus at the time of day break", "by a premature ejaculation during coitus"),
  ["A"], "MTP can be performed non-surgically on prescription of mifepristone + prostaglandins by a registered medical practitioner; this is a legal method of termination of pregnancy. The duration of the menstrual cycle is not fixed in all females, so ovulation can occur anytime between day 8 and 19 and periodic abstinence is not practically reliable for birth control.")

q(163, "Reproductive Health", p("Which of the following cannot be detected in a developing foetus by amniocentesis ?"),
  opts("Klinefelter syndrome", "Sex of the foetus", "Down syndrome", "jaundice"), ["D"], "Jaundice cannot be detected by amniocentesis.")

q(164, "Reproductive Health", p("Artificial insemination means :"),
  opts("transfer of sperms of a healthy donor to a test tube containing ova", "transfer of sperms of husband to a test tube containing ova",
       "artificial introduction of sperms of a healthy donor into the vagina", "introduction of sperms of a healthy donor directly into the ovary"),
  ["C"], "Artificial insemination means artificial introduction of sperms of a healthy donor into the vagina.")

q(165, "Principles of Inheritance and Variation",
  p("Which mendelian idea is depicted by a cross in which the F<sub>1</sub> generation resembles both the parents ?"),
  opts("incomplete dominance", "law of dominance", "inheritance of one gene", "co-dominance"), ["D"],
  None,
  note="Answer: the source prints (2) law of dominance, but an F1 resembling both parents is co-dominance (4), as its own solution says.")

q(166, "Principles of Inheritance and Variation", p("The incorrect statement with regard to Haemophilia is :"),
  opts("It is a sex-linked disease", "It is a recessive disease", "It is a dominant disease",
       "A single protein involved in the clotting of blood is affected"),
  ["C"], "Haemophilia is a sex-linked recessive disease.")

at(51)

q(167, "Principles of Inheritance and Variation",
  p("If both parents are carriers for thalessemia, which is an autosomal recessive disorder, what are the chances of pregnancy resulting in an affected child ?"),
  opts("no chance", "50%", "25%", "100%"), ["C"],
  "Thalassemia is an autosomal recessive disease. A cross between two carriers (Aa x Aa) gives AA (normal), Aa (carrier), Aa (carrier) and aa (thalassemic) in the ratio 1 : 2 : 1, so the probability of an affected child is 1/4 or 25%.")

q(168, "Molecular Basis of Inheritance",
  p("The diagram shows an important concept in the genetic implication of DNA. Fill in the blanks A to C.",
    img(168, 51, (175, 755, 620, 805), "flow diagram: DNA (with a replication loop) to mRNA by step A, mRNA to protein by step B, proposed by C")),
  opts("A-transcription B-replication C-James Watson", "A-translation B-transcription C-Erevin Chargaff",
       "A-transcription B-translation C-Francis Crick", "A-translation B-extension C-Rosalind Franklin"),
  ["C"], "This is the central dogma in molecular biology, proposed by Francis Crick.")

q(169, "Molecular Basis of Inheritance",
  p("Which enzyme/s will be produced in a cell in which there is a non-sense mutation in the <i>lac</i> Y gene ?"),
  opts("b-galactosidase", "Lactose permease", "Transacetylase", "Lactose permease and transacetylase"), ["A"],
  "A non-sense mutation is a point mutation which results in a premature stop codon, so transcription stops there. The genes order is z, y, a; if the mutation occurs in the y gene, the y and a genes will not be expressed and only β-galactosidase (z gene product) will be produced.")

at(52)

q(170, "Evolution", p("According to Darwin, the organic evolution is due to -"),
  opts("Intraspecific competition", "Interspecific competition", "Competition within closely related species",
       "Reduced feeding efficiency in one species due to the presence of interfering species."),
  ["B"], "According to Darwinism, competition between two different species is the key factor for organic evolution, since it results in divergent evolution.")

q(171, "Evolution",
  p("The eye of octopus and eye of cat show different patterns of structure, yet they perform similar function. This is an example of :"),
  opts("Homologous organs that have evolved due to convergent evolution", "Homologous organs that have evolved due to divergent evolution",
       "Analogous organs that have evolved due to convergent evolution", "Analogous organs that have evolved due to divergent evolution"),
  ["C"], "The eyes of octopus and cat are analogous organs, since they differ in structure but perform the same function.")

q(172, "Human Health and Disease", p("Infection of <i>Ascaris</i> usually occurs by :"),
  opts("drinking water containing eggs of <i>Ascaris</i>", "eating imperfectly cooked pork", "Tse-tse fly", "mosquito bite"),
  ["A"], "Contaminated water and soil (with eggs of <i>Ascaris</i>) is the source of infection with ascariasis.")

q(173, "Human Health and Disease", p("The cell-mediated immunity inside the human body is carried out by :"),
  opts("T- lymphocytes", "B-lymphocytes", "Thrombocytes", "Erythrocytes"), ["A"], "T-lymphocytes mediate cell-mediated immunity.")

q(174, "Biotechnology and its Applications",
  p("In plant breeding programmes, the entire collection (of plants/seeds) having all the diverse alleles for all genes in a given crop is called :"),
  opts("selection of superior recombinants", "cross-hybridisation among the selected parents",
       "evaluation and selection of parents", "germplasm collection"),
  ["D"], "The entire collection of plants/seeds having all diverse alleles for all genes in a given crop is called the germplasm collection.")

at(53)

q(175, "Microbes in Human Welfare", p("During sewage treatment, biogases are produced which include :"),
  opts("methane, hydrogensulphide, carbon dioxide", "methane, oxygen, hydrogensulphide",
       "hydrogensulphide, methane, sulphur dioxide", "hydrogensulphide, nitrogen, methane"),
  ["A"], "During secondary treatment of sewage, the anaerobic sludge digester contains anaerobic bacteria which produce gases like CO<sub>2</sub>, H<sub>2</sub>S and CH<sub>4</sub>.")

q(176, "Organisms and Populations",
  p("A biologist studied the population of rats in a barn. He found that the average natality was 250, average mortality 240, immigration 20 and emigration 30. The net increase in population is :"),
  opts("10", "15", "05", "zero"), ["D"],
  "Change in population size = (natality + immigration) - (mortality + emigration) = (250 + 20) - (240 + 30) = 0.")

q(177, "Ecosystem", p("Which one of the following processes during decomposition is correctly described ?"),
  opts("Fragmentation - Carried out by organisms such as earthworm",
       "Humification - Leads to the accumulation of a dark coloured substance humus which undergoes microbial action at a very fast rate",
       "Catabolism - Last step in the decomposition under fully anaerobic condition",
       "Leaching - Water soluble inorganic nutrients rise to the top layers of soil"),
  ["A"], "Fragmentation is the breaking down of detritus into small fragments by detritivores like earthworms.")

q(178, "Organisms and Populations", p("A sedentary sea anemone gets attached to the shell lining of hermit crab. The association is :"),
  opts("Ectoparasitism", "Symbiosis", "Commensalism", "Amensalism"), ["B"],
  "The association between sea anemone and hermit crab is symbiosis, as both live together for a very long duration.")

q(179, "Biodiversity and Conservation", p("Global warming can be controlled by :"),
  opts("Reducing deforestation, cutting down use of fossil fuel", "Reducing reforestation, increasing the use of fossil fuel",
       "Increasing deforestation, slowing down the growth of human population",
       "Increasing deforestation, reducing efficiency of energy usage"),
  ["A"], "Global warming can be controlled by reducing the concentration of green house gases, which can be achieved by decreasing deforestation and reducing the use of fossil fuels.")

q(180, "Biodiversity and Conservation", p("The Air Prevention and control of pollution Act came into force in :"),
  opts("1975", "1981", "1985", "1990"), ["B"], "The Air (Prevention and Control of Pollution) Act came into existence in 1981.")

paper.save()
