"""AIPMT 2010 Preliminary, code A, Biology (Q101 - Q150 as printed, lower half of Q101-200), from Aakash's paper with hints and solutions (EasyBiologyClass copy)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cpre-bio1")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(101, "Biological Classification", p("Virus envelope is known as"),
  opts("Core", "Capsid", "Virion", "Nucleoprotein"), ["B"], p("Proteinaceous coat is capsid."))

q(102, "Biological Classification",
  p("Some hyperthermophilic organisms that grow in highly acidic (pH2) habitats belong to the two groups"),
  opts("Liverworts and yeasts", "Eubacteria and archaea", "Cyanobacteria and diatoms", "Protists and mosses"), ["B"],
  p("Eubacteria like BGA (<i>Synechococcus</i>, <i>Phormidium</i>) and Thermoacidophiles (Archaebacteria)."))

q(103, "Biological Classification", p("Infectious proteins are present in"),
  opts("Satellite viruses", "Gemini viruses", "Prions", "Viroids"), ["C"],
  p("Infectious proteins are present in prions. Prions contain only the protein coat of the virus and are responsible for diseases in human beings. Example, prions cause Kuru's disease, CJD, Scrapie and Bovine spongiform encephalopathy."))

q(104, "Plant Kingdom", p("Male and female gametophytes are independent and free-living in"),
  opts("<i>Sphagnum</i>", "Mustard", "Castor", "<i>Pinus</i>"), ["A"],
  p("Gametophytes are highly reduced in gymnosperms and angiosperms."))

at(29)

q(105, "Biological Classification", p("Single-celled eukaryotes are included in"),
  opts("Monera", "Protista", "Fungi", "Archaea"), ["B"], p("Single celled eukaryotes are included in Protista."))

q(106, "Animal Kingdom",
  p("One example of animals having a single opening to the outside that serves both as mouth as well as anus is"),
  opts("<i>Fasciola</i>", "<i>Octopus</i>", "<i>Asterias</i>", "<i>Ascidia</i>"), ["A"],
  p("<i>Fasciola</i> belongs to phylum platyhelminthes. These worms have incomplete alimentary canal, there is a single opening both for ingestion and egestion. This is also called as blind sac body plan. Whereas, in <i>Octopus</i>, <i>Asterias</i>, the alimentary canal is complete."))

q(107, "Animal Kingdom",
  p("Which one of the following statements about all the four of <i>Spongilla</i>, Leech, Dolphin and Penguin is correct ?"),
  opts("All are bilaterally symmetrical", "Penguin is homoiothermic while the remaining three are poikilothermic",
       "Leech is a fresh water form while all others are marine",
       "<i>Spongilla</i> has special collared cells called choanocytes, not found in the remaining three"), ["D"],
  p("<i>Spongilla</i> belongs to phylum porifera, in which the characteristic cells are choanocytes, these are absent in Leech, Dolphin and Penguin."))

q(108, "Animal Kingdom", p("Which one of the following kinds of animals are triploblastic?"),
  opts("Corals", "Flat worms", "Sponges", "Ctenophores"), ["B"],
  p("Flatworms are triploblastic and acoelomate. Whereas, sponges have cell aggregate type of body plan and ctenophores and corals are diploblastic."))

q(109, "Animal Kingdom", p("Which one of the following statements about certain given animals is correct ?"),
  opts("Flat worms (Platyhelminthes) are coelomates", "Round worms (Aschelminthes) are pseudocoelomates",
       "Molluses are acoelomates", "Insects are pseudocoelomates"), ["B"],
  p("Roundworms are (Aschelminthes) and pseudocoelomate. Whereas, flatworms are acoelomate, molluscs and insects are coelomate."))

at(30)

q(110, "Cell: The Unit of Life", p("The plasma membrane consists mainly of"),
  opts("Proteins embedded in a carbohydrate bilayer", "Phospholipids embedded in a protein bilayer",
       "Proteins embedded in a phospholipid bilayer", "Proteins embedded in a polymer of glucose molecules"), ["C"],
  p("Explained by fluid mosaic model."))

q(111, "Cell: The Unit of Life",
  p("Which one of the following structures between two adjacent cells is an effective transport pathway?"),
  opts("Plasmalemma", "Plasmodesmata", "Plastoquinones", "Endoplasmic reticulum"), ["B"],
  p("Plasmodesmata is a category of gap junction in plants."))

q(112, "Cell: The Unit of Life", p("Which one of the following has its own DNA?"),
  opts("Peroxisome", "Mitochondria", "Dictyosome", "Lysosome"), ["B"],
  p("Semiautonomous organelle due to ds circular DNA and 70 S ribosomes."))

q(113, "Cell: The Unit of Life", p("The main arena of various types of activities of a cell is"),
  opts("Nucleus", "Plasma membrane", "Mitochondrian", "Cytoplasm"), ["D"],
  p("Centre of all vital or metabolic activities."))

q(114, "Cell Cycle and Cell Division", p("During mitosis ER and nucleolus begin to disappear at"),
  opts("Early prophase", "Late prophase", "Early metaphase", "Late metaphase"), ["A"],
  p("Disappearance begins in early prophase and these are not observed in late prophase."))

q(115, "Cell: The Unit of Life", p("Algae have cell wall made up of"),
  opts("Cellulose, hemicellulose and pectins", "Cellulose, galactans and mannans",
       "Hemicellulose, pectins and proteins", "Pectins, cellulose and proteins"), ["B"], None)

at(31)

q(116, "Cell: The Unit of Life", p("Membrane-bound organelles are absent in"),
  opts("<i>Plasmodium</i>", "<i>Saccharomyces</i>", "<i>Streptococcus</i>", "<i>Chlamydomonas</i>"), ["C"],
  p("No membrane bound organelles in prokaryotes."))

q(117, "Structural Organisation in Animals", p("The kind of epithelium which forms the inner walls of blood vessels is"),
  opts("Squamous epithelium", "Cuboidal epithelium", "Columnar epithelium", "Ciliated columnar epithelium"), ["A"],
  p("Blood vessels are lined with simple squamous epithelium. This epithelium is present, where diffusion and filtration takes place."))

q(118, "Cell Cycle and Cell Division",
  p(img(118, 31, (130, 525, 740, 700), "two dividing cells: figure A, a cell with spindle fibres and a centriole aster at each pole; figure B, a round cell with two asters and a coiled chromatin mass"),
    "Which stages of cell division do the following figures A and B represent respectively?"),
  opts("Prophase &mdash; Anaphase", "Metaphase &mdash; Telophase", "Telophase &mdash; Metaphase", "Late Anaphase &mdash; Prophase"),
  ["D"], p("Centrioles separation in prophase and chromatids at both poles in anaphase."))

q(119, "Principles of Inheritance and Variation",
  p("Which one of the following cannot be explained on the basis of Mendel's Law of Dominance?"),
  opts("Factors occur in pairs", "The discrete unit controlling a particular character is called a factor",
       "Out of one pair of factors one is dominant, and the other recessive",
       "Alleles do not show any blending and both the characters recover as such in F<sub>2</sub> generation"), ["D"],
  p("No mixing of alleles."))

q(120, "Principles of Inheritance and Variation",
  p("The genotype of a plant showing the dominant phenotype can be determined by"),
  opts("Back cross", "Test cross", "Dihybrid cross", "Pedigree analysis"), ["B"],
  p("Test cross is preferred to determine genotype of F<sub>1</sub>."))

at(32)

q(121, "Molecular Basis of Inheritance", p("The one aspect which is not a salient feature of genetic code, is its being"),
  opts("Specific", "Degenerate", "Ambiguous", "Universal"), ["C"], p("Codons are nonambiguous except GUG."))

q(122, "Molecular Basis of Inheritance", p("Satellite DNA is useful tool in"),
  opts("Genetic engineering", "Organ transplantation", "Sex determination", "Forensic science"), ["D"],
  p("Satellite DNA regions like VNTR/RFLP are basis of DNA fingerprinting."))

q(123, "Molecular Basis of Inheritance",
  p("Which one of the following does not follow the central dogma of molecular biology?"),
  opts("HIV", "Pea", "<i>Mucor</i>", "<i>Chlamydomonas</i>"), ["A"],
  p("HIV belongs to Retrovirus group which show reverse central dogma or reverse transcription."))

q(124, "Principles of Inheritance and Variation",
  p("ABO blood groups in humans are controlled by the gene I. It has three alleles&ndash;I<sup>A</sup>, I<sup>B</sup> and i. Since there are three different alleles, six different genotypes are possible. How many phenotypes can occur?"),
  opts("Two", "Three", "One", "Four"), ["D"],
  p("ABO blood group system is an example of multiple alleles but we will inherit only two alleles of a genes. So, the total number of phenotypes will be four."))

q(125, "Principles of Inheritance and Variation",
  p("Select the correct statement from the ones given below with respect to dihybrid cross"),
  opts("Tightly linked genes on the same chromosome show very few recombinations",
       "Tightly linked genes on the same chromosome show higher recombinations",
       "Genes far apart on the same chromosome show very few recombinations",
       "Genes loosely linked on the same chromosome show similar recombinations as the tightly linked ones"), ["A"],
  p("About 1.3% recombination in <i>Drosophila</i> w.r.t. body colour and eye colour genes."))

q(126, "Molecular Basis of Inheritance",
  p("Select the two correct statements out of the four (a&ndash;d) given below about lac operon.",
    "(a) Glucose or galactose may bind with the repressor and inactivate it",
    "(b) In the absence of lactose the repressor binds with the operator region",
    "(c) The z-gene codes for permease",
    "(d) This was elucidated by Francois Jacob and Jacque Monod",
    "The correct statement are"),
  opts("(a) and (b)", "(b) and (c)", "(a) and (c)", "(b) and (d)"), ["D"],
  p("Lactose binds repressor protein and exerts negative control."))

at(33)

q(127, "Principles of Inheritance and Variation",
  p("Which one of the following symbols and its representation, used in human pedigree analysis is <i>correct</i>?"),
  opts(img(127, 33, (166, 303, 204, 337), "a filled diamond") + " " + "= male affected",
       img(127, 33, (636, 303, 714, 337), "a square joined by a double line to a circle") + " " + "= mating between relatives",
       img(127, 33, (166, 352, 200, 382), "an open circle") + " " + "= unaffected male",
       img(127, 33, (636, 352, 668, 382), "an open square") + " " + "= unaffected female"),
  ["B"], p("The filled diamond is unspecified sex, the open circle is an unaffected female and the open square is an unaffected male."))

q(128, "Evolution", p("Darwin's finches are a good example of"),
  opts("Convergent evolution", "Industrial melanism", "Connecting link", "Adaptive radiation"), ["D"],
  p("Darwin's finches are good example of adaptive radiation. It is an evolutionary process starting from a point in a geographical area, giving rise to new species depending upon habitat. Main Darwin finch was in South America, some flew to Galapagas islands and some variations got selected and gave rise to new species."))

q(129, "Morphology of Flowering Plants",
  p("The scutellum observed in a grain of wheat or maize is comparable to which part of the seed in other monocotyledons?"),
  opts("Plumule", "Cotyledon", "Endosperm", "Aleurone layer"), ["B"], p("Single shield-shaped cotyledon in monocots."))

q(130, "Plant Growth and Development", p("Which one of the following is <i>not</i> a micronutrient?"),
  opts("Boron", "Molybdenum", "Magnesium", "Zinc"), ["C"], p("Mg is macronutrient."))

q(131, "Plant Growth and Development", p("An element playing important role in nitrogen fixation is"),
  opts("Zinc", "Molybdenum", "Copper", "Manganese"), ["B"], p("Component of nitrogenase enzyme."))

at(34)

q(132, "Anatomy of Flowering Plants", p("Which one of the following is not a lateral meristem?"),
  opts("Intercalary meristem", "Intrafascicular cambium", "Interfascicular cambium", "Phellogen"), ["A"],
  p("Apical and intercalary meristems are primary meristems."))

q(133, "Photosynthesis in Higher Plants", p("C<sub>4</sub> plants are more efficient in photosynthesis than C<sub>3</sub> plants due to"),
  opts("Lower rate of photorespiration", "Higher leaf area",
       "Presence of larger number of chloroplasts in the leaf cells", "Presence of thin cuticle"), ["A"],
  p("Photorespiration does not occur in C<sub>4</sub> plants. Oxygenase activity of Rubisco is nil due to CO<sub>2</sub> conc. effect in bundle sheath cells."),
  note="Answer: the printed key gives (3), but (1) is correct: the higher efficiency of C4 plants is due to their negligible photorespiration (the printed solution itself argues this); more chloroplasts is not the reason.")

q(134, "Morphology of Flowering Plants", p("In unilocular ovary with a single ovule the placentation is"),
  opts("Axile", "Marginal", "Basal", "Free Central"), ["C"],
  p("Advanced type of placentation with single ovule in Asteraceae and Poaceae."))

q(135, "Anatomy of Flowering Plants", p("The chief water conducting elements of xylem in gymnosperms are"),
  opts("Tracheids", "Vessels", "Fibers", "Transfusion tissue"), ["A"], p("Vessels are absent in pteridophytes and gymnosperms."))

q(136, "Morphology of Flowering Plants",
  p("The technical term used for the androecium in a flower of China rose (<i>Hibiscus rosasinensis</i>) is"),
  opts("Polyadelphous", "Monadelphous", "Diadelphous", "Polyandrous"), ["B"],
  p("China rose family shows cohesion of stamens by union of filaments into single bundle, known as monadelphous."))

q(137, "Morphology of Flowering Plants", p("Ovary is half-inferior in the flowers of"),
  opts("Cucumber", "Guava", "Plum", "Brinjal"), ["C"], p("Perigynous flower in rose and plum family."))

at(35)

q(138, "Anatomy of Flowering Plants", p("Heartwood differs from sapwood in"),
  opts("Being susceptible to pests and pathogens", "Presence of rays and fibres", "Absence of vessels and parenchyma",
       "Having dead and non-conducting elements"), ["D"],
  p("Non-functional wood due to tylose formation and deposition of secondary metabolites."))

q(139, "Morphology of Flowering Plants", p("Keel is characteristic of the flowers of"),
  opts("Bean", "Gulmohur", "Cassia", "<i>Calotropis</i>"), ["A"], p("Anterior shortest petal in Fabaceae"))

q(140, "Plant Growth and Development", p("One of the free-living anaerobic nitrogen-fixer is"),
  opts("<i>Azotobacter</i>", "<i>Beijernickia</i>", "<i>Rhodospirillum</i>", "<i>Rhizobium</i>"), ["C"],
  p("Others are aerobic nitrogen fixers."))

q(141, "Photosynthesis in Higher Plants", p("PGA as the first CO<sub>2</sub> fixation product was discovered in photosynthesis of"),
  opts("Alga", "Bryophyte", "Gymnosperm", "Angiosperm"), ["A"], p("<i>Chlorella</i> and <i>Scenedesmus</i>."))

q(142, "Respiration in Plants",
  p("The energy releasing metabolic process in which substrate is oxidised without an external electron acceptor is called"),
  opts("Photorespiration", "Glycolysis", "Fermentation", "Aerobic respiration"), ["C"],
  p("NADH<sub>2</sub> produced during glycolysis in used in reduction of pyruvate in fermentation"))

q(143, "Plant Growth and Development", p("Photoperiodism was first characterised in"),
  opts("Cotton", "Tobacco", "Potato", "Tomato"), ["B"], p("Maryland mammoth variety of tobacco."))

at(36)

q(144, "Breathing and Exchange of Gases",
  p("Listed below are four respiratory capacities (a - d) and four jumbled respiratory volumes of a normal human adult",
    "<table><thead><tr><th>Respiratory capacities</th><th>Respiratory volumes</th></tr></thead><tbody>"
    "<tr><td>(a) Residual volume</td><td>2500 mL</td></tr>"
    "<tr><td>(b) Vital capacity</td><td>3500 mL</td></tr>"
    "<tr><td>(c) Inspiratory reserve volume</td><td>1200 mL</td></tr>"
    "<tr><td>(d) Inspiratory capacity</td><td>4500 mL</td></tr></tbody></table>",
    "Which one of the following is the correct matching of two capacities and volumes?"),
  opts("(a) 4500 mL, (b) 3500 mL", "(b) 2500 mL, (c) 4500 mL", "(c) 1200 mL, (d) 2500 mL", "(d) 3500 mL, (a) 1200 mL"), ["D"],
  p("Inspiratory capacity is TV + IRV = 3500 ml and residual volume is 1200 ml"))

q(145, "Breathing and Exchange of Gases", p("What is true about RBCs in humans?"),
  opts("They do not carry CO<sub>2</sub> at all", "They carry about 20-25 percent of CO<sub>2</sub>",
       "They transport 99.5 percent of O<sub>2</sub>",
       "They transport about 80 percent oxygen only and the rest 20 percent of it is transported in dissolved state in blood plasma"),
  ["B"],
  p("About 97 percent of O<sub>2</sub> is transported by RBCs in the blood. The remaining 3 percent of O<sub>2</sub> is carried in dissolved state through the plasma. Nearly 20-25 percent of CO<sub>2</sub> is transported by RBCs, whereas, 70 percent of it is carried as bicarbonates."))

q(146, "Body Fluids and Circulation",
  p("If due to some injury the chordae tendinae of the tricuspid valve of the human heart is partially non-functional, what will be the immediate effect?"),
  opts("The flow of blood into the pulmonary artery will be reduced", "The flow of blood into the aorta will be slowed down",
       "The pacemaker will stop working", "The blood will tend to flow back into the left atrium"), ["A"],
  p("If due to injury the chordae tendinae of the tricuspid valves of human heart is partially non-functional, the flow of blood into the pulmonary artery is reduced due to backflow of blood into right atrium"))

q(147, "Excretory Products and their Elimination",
  p("Which one of the following statements in regard to the excretion by the human kidneys is correct?"),
  opts("Ascending limb of Loop of Henle is impermeable to electrolytes",
       "Descending limb of Loop of Henle is impermeable to water",
       "Distal convoluted tubule is incapable of reabsorbing HCO<sub>3</sub>",
       "Nearly 99 percent of the glomerular filtrate is reabsorbed by the renal tubules"), ["D"],
  p("A comparison of the volume of filtrate formed per day (180 litre) with urine released (1.5 litre), suggests that nearly 99 percent of the filtrate is reabsorbed by the renal tubules"))

at(37)

q(148, "Locomotion and Movement", p("Low Ca<sup>++</sup> in the body fluid may be the cause of"),
  opts("Gout", "Tetany", "Anaemia", "Angina pectoris"), ["B"],
  p("Tetany is rapid spasms (wild contraction) in muscle due to low Ca<sup>2+</sup> in the body fluid"))

q(149, "Structural Organisation in Animals", p("If for some reason our goblet cells are non-functional this will adversely affect"),
  opts("Smooth movement of food down the intestine", "Production of somatostatin",
       "Secretion of sebum from the sebaceous glands", "Maturation of sperms"), ["A"],
  p("Goblet cells present in intestine secrete mucous. Mucous will help in smooth movement of food down the intestine."))

q(150, "Neural Control and Coordination",
  p("The nerve centres which control the body temperature and the urge for eating are contained in"),
  opts("Thalamus", "Hypothalamus", "Pons", "Cerebellum"), ["B"],
  p("Hypothalamus is the thermoregulatory centre. It also contains hunger and thirst centre."))

paper.save()
