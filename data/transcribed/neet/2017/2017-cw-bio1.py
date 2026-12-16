"""NEET (UG) 2017, 7 May, code W, Biology lower half (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-cw-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1="Column - I", h2="Column - II"):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(3)

q(1, "Biomolecules", p("Which one of the following statements is correct with reference to enzymes?"),
  opts("Apoenzyme = Holoenzyme + Coenzyme", "Holoenzyme = Apoenzyme + Coenzyme",
       "Coenzyme = Apoenzyme + Holoenzyme", "Holoenzyme = Coenzyme + Co-factor"), ["B"], None)

q(2, "Structural Organisation in Animals", p("Which cells of 'Crypts of Lieberkuhn' secrete antibacterial lysozyme?"),
  opts("Argentaffin cells", "Paneth cells", "Zymogen cells", "Kupffer cells"), ["B"], None)

q(3, "Photosynthesis in Higher Plants", p("Phosphoenol pyruvate (PEP) is the primary CO<sub>2</sub> acceptor in:"),
  opts("C<sub>3</sub> plants", "C<sub>4</sub> plants", "C<sub>2</sub> plants", "C<sub>3</sub> and C<sub>4</sub> plants"), ["B"], None)

at(4)

q(4, "Reproductive Health",
  p("Match the following sexually transmitted diseases (Column - I) with their causative agent (Column - II) and select the Correct option.",
    table([("(a) Gonorrhea", "(i) HIV"), ("(b) Syphilis", "(ii) Neisseria"), ("(c) Genital Warts", "(iii) Treponema"),
           ("(d) AIDS", "(iv) Human Papilloma - Virus")])),
  opts("(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)",
       "(a)-(iv), (b)-(ii), (c)-(iii), (d)-(i)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"), ["A"], None)

at(5)

q(5, "Biological Classification",
  p("Which among the following are the smallest living cells, known without a definite cell wall, pathogenic to plants as well as animals and can survive without oxygen ?"),
  opts("Bacillus", "Pseudomonas", "Mycoplasma", "Nostoc"), ["C"], None)

q(6, "Principles of Inheritance and Variation", p("Which one from those given below is the period for Mendel's hybridization experiments?"),
  opts("1856 - 1863", "1840 - 1850", "1857 - 1869", "1870 - 1877"), ["A"], None)

q(7, "Sexual Reproduction in Flowering Plants",
  p("Flowers which have single ovule in the ovary and are packed into inflorescence are usually pollinated by:"),
  opts("Water", "Bee", "Wind", "Bat"), ["C"], None)

q(8, "Organisms and Populations", p("Asymptote in a logistic growth curve is obtained when :"),
  opts("The value of 'r' approaches zero", "K = N", "K &gt; N", "K &lt; N"), ["B"], None)

at(6)

q(9, "Locomotion and Movement",
  p("Out of 'X' pairs of ribs in humans only 'Y' pairs are true ribs. Select the option that correctly represents values of X and Y and provides their explanation :"),
  opts("X = 12, Y = 7. True ribs are attached dorsally to vertebral column and ventrally to the sternum.",
       "X = 12, Y = 5. True ribs are attached dorsally to vertebral column and sternum on the two ends.",
       "X = 24, Y = 7. True ribs are dorsally attached to vertebral column but are free on ventral side.",
       "X = 24, Y = 12. True ribs are dorsally attached to vertebral column but are free on ventral side"),
  ["A"],
  "Human has 12 pairs of ribs, out of which first 7 pairs are called true or vertebrosternal ribs, next 3 pair are called false or vertebrochondral ribs and last 2 pairs are called floating or vertebral ribs.")

q(10, "Human Health and Disease", p("MALT constitutes about __________ percent of the lymphoid tissue in human body."),
  opts("50%", "20%", "70%", "10%"), ["A"], None)

at(7)

q(11, "Biotechnology and its Applications", p("Homozygous purelines in cattle can be obtained by:"),
  opts("mating of related individuals of same breed.", "mating of unrelated individuals of same breed.",
       "mating of individuals of different breed.", "mating of individuals of different species."), ["A"], None)

q(12, "Principles of Inheritance and Variation",
  p("Among the following characters, which one was not considered by Mendel in his experiments on pea ?"),
  opts("Stem - Tall or Dwarf", "Trichomes - Glandular or non-glandular", "Seed - Green or Yellow", "Pod - Inflated or Constricted"),
  ["B"], None)

q(13, "Cell: The Unit of Life", p("Which of the following cell organelles is responsible for extracting energy from carbohydrates to form ATP ?"),
  opts("Lysosome", "Ribosome", "Chloroplast", "Mitochondrion"), ["D"], None)

q(14, "Molecular Basis of Inheritance",
  p("If there are 999 bases in RNA that codes for a protein with 333 amino acids, and the base at position 901 is deleted such that the length of the RNA becomes 998 bases, how many codons will be altered ?"),
  opts("1", "11", "33", "333"), ["C"], None)

at(8)

q(15, "Biological Classification", p("Which of the following are found in extreme saline conditions ?"),
  opts("Archaebacteria", "Eubacteria", "Cyanobacteria", "Mycobacteria"), ["A"], None)

q(16, "Neural Control and Coordination", p("Receptor sites for neurotransmitters are present on:"),
  opts("membranes of synaptic vesicles", "pre-synaptic membrane", "tips of axons", "post-synaptic membrane"), ["D"], None)

q(17, "Evolution", p("Artificial selection to obtain cows yielding higher milk output represents:"),
  opts("stabilizing selection as it stabilizes this character in the population.",
       "directional as it pushes the mean of the character in one direction.",
       "disruptive as it splits the population into two, one yielding higher output and the other lower output.",
       "stabilizing followed by disruptive as it stabilizes the population to produce higher yielding cows."),
  ["B"], "Directional selection leads to change in phenotype of population in one direction, since we wish to achieve high milk yield, so directional selection operates.")

at(9)

q(18, "Body Fluids and Circulation", p("The hepatic portal vein drains blood to liver from"),
  opts("Heart", "Stomach", "Kidneys", "Intestine"), ["D"], None)

q(19, "Plant Growth and Development", p("The water potential of pure water is:"),
  opts("Zero", "Less than zero", "More than zero but less than one", "More than one"), ["A"], None)

q(20, "Animal Kingdom", p("Which of the following represents order of 'Horse'?"),
  opts("Equidae", "Perissodactyla", "Caballus", "Ferus"), ["B"], None)

q(21, "Biodiversity and Conservation", p("Alexander Von Humboldt described for the first time :"),
  opts("Ecological Biodiversity", "Laws of limiting factor", "Species area relationship", "Population Growth equation"), ["C"], None)

at(10)

q(22, "Biotechnology: Principles and Processes", p("DNA fragments are :"),
  opts("Positively charged", "Negatively charged", "Neutral", "Either positively or negatively charged depending on their size"), ["B"], None)

q(23, "Structural Organisation in Animals",
  p("A baby boy aged two years is admitted to play school and passes through a dental check-up. The dentist observed that boy had twenty teeth. Which teeth were absent ?"),
  opts("Incisors", "Canines", "Pre-molars", "Molars"), ["C"], "Dental formula of child is 2102/2102, so premolars are absent.")

q(24, "Cell Cycle and Cell Division",
  p("Anaphase promoting Complex (APC) is a protein degradation machinery necessary for proper mitosis of animal cells. If APC is defective in a human cell, which of the following is expected to occur ?"),
  opts("Chromosomes will not condense", "Chromosomes will be fragmented", "Chromosomes will not segregate",
       "Recombination of chromosome arms will occur"), ["C"], None)

at(11)

q(25, "Animal Kingdom", p("An important characteristic that hemichordates share with Chordates is"),
  opts("Absence of notochord", "Ventral tubular nerve cord", "Pharynx with gill slits", "Pharynx without gill slits"), ["C"], None)

q(26, "Principles of Inheritance and Variation",
  p("The genotypes of a Husband and Wife are I<sup>A</sup>I<sup>B</sup> and I<sup>A</sup>i. Among the blood types of their children how many different genotypes and phenotypes are possible"),
  opts("3 genotypes ; 3 phenotypes", "3 genotypes ; 4 phenotypes", "4 genotypes ; 3 phenotypes", "4 genotypes ; 4 phenotypes"), ["C"], None)

q(27, "Human Health and Disease",
  p("Transplantation of tissues / organs fails often due to non-acceptance by the patient's body. Which type of immune response is responsible for such rejection"),
  opts("Autoimmune response", "Cell- mediated immune response", "Hormonal immune response", "Physiological immune response"), ["B"], None)

q(28, "Body Fluids and Circulation",
  p("Adult human RBCs are enucleate. Which of the following statement(s) is / are not most appropriate explanation for this feature?",
    "(a) They do not need to reproduce", "(b) They are somatic cells", "(c) They do not metabolize",
    "(d) All their internal space is available for oxygen transport"),
  opts("only (d)", "Only (a)", "(a), (c) and (d)", "(b) and (c)"), ["A"],
  "Though, except metabolism rest three options are correct. Yet only statement D is related to their function.")

at(12)

q(29, "Breathing and Exchange of Gases",
  p("Lungs are made up of air-filled sacs, the alveoli. They do not collapse even after forceful expiration because of"),
  opts("Residual Volume", "Inspiratory Reserve Volume", "Tidal Volume", "Expiratory Reserve Volume"), ["A"], None,
  note="Answer: the printed solution gives (4) but Resonance's answer key gives (1); (1) is correct because the residual volume stays in the lungs after a forceful expiration and keeps the alveoli from collapsing.")

q(30, "Plant Kingdom", p("Zygotic meiosis is characteristic of"),
  opts("<i>Marchantia</i>", "<i>Fucus</i>", "<i>Funaria</i>", "<i>Chlamydomonas</i>"), ["D"], None)

q(31, "Structural Organisation in Animals", p("Select the correct route for the passage of sperms in male frogs"),
  opts("Testes → Bidder's canal → Kidney → Vasa efferentia → Urinogenital duct → Cloaca",
       "Testes → Vasa efferentia → Kidney → Seminal vesicle → Urinogenital duct → Cloaca",
       "Testes → Vasa efferentia → Bidder's canal → Ureter → Cloaca",
       "Testes → Vasa efferentia → Kidney → Bidder's canal → Urinogenital duct → Cloaca"), ["D"], None)

at(13)

q(32, "Biodiversity and Conservation", p("Which one of the following statements is not valid for aerosols"),
  opts("They are harmful to human health", "They alter rainfall and monsoon patterns",
       "They cause increased agricultural productivity", "They have negative impact on agricultural land"), ["C"], None)

q(33, "Biological Classification", p("Viroids differ from viruses in having"),
  opts("DNA molecules with protein coat", "DNA molecules without protein coat", "RNA molecules with protein coat",
       "RNA molecules without protein coat"), ["D"], None)

q(34, "Molecular Basis of Inheritance", p("During DNA replication, Okazaki fragments are used to elongate"),
  opts("The leading strand towards replication fork.", "The lagging strand towards replication fork.",
       "The leading strand away from replication fork", "The lagging strand away from the replication fork"), ["D"], None)

at(14)

q(35, "Organisms and Populations", p("Plants which produce characteristic Pneumatophores and show vivipary belong to"),
  opts("Mesophytes", "Halophytes", "Psammophytes", "Hydrophytes"), ["B"], None)

q(36, "Biotechnology: Principles and Processes", p("The process of separation and purification of expressed protein before marketing is called"),
  opts("Upstream processing", "Downstream processing", "Bioprocessing", "Postproduction processing"), ["B"], None)

q(37, "Anatomy of Flowering Plants", p("Identify the wrong statement in context of heartwood"),
  opts("Organic compounds are deposited in it", "It is highly durable", "It conducts water and minerals efficiently",
       "It comprises dead elements with highly lignified walls"), ["C"], None)

q(38, "Molecular Basis of Inheritance", p("Spliceosomes are not found in cells of"),
  opts("Plants", "Fungi", "Animals", "Bacteria"), ["D"], None)

at(15)

q(39, "Excretory Products and their Elimination", p("Which of the following statements is correct"),
  opts("The ascending limb of loop of Henle is impermeable to water", "The descending limb of loop of Henle is impermeable to water",
       "The ascending limb of loop of Henle is permeable to water", "The descending limb of loop of Henle is permeable to electrolytes"),
  ["A"], None)

q(40, "Ecosystem", p("Which ecosystem has the maximum biomass"),
  opts("Forest ecosystem", "Grassland ecosystem", "Pond ecosystem", "Lake ecosystem"), ["A"], None)

q(41, "Molecular Basis of Inheritance", p("The final proof for DNA as the genetic material came from the experiments of"),
  opts("Griffith", "Hershey and Chase", "Avery, Mcleod and McCarty", "Hargobind Khorana"), ["B"], None)

q(42, "Reproductive Health", p("The function of copper ions in copper releasing IUD's is"),
  opts("They suppress sperm motility and fertilizing capacity of sperms", "They inhibit gametogenesis",
       "They make uterus unsuitable for implantation", "They inhibit ovulation"), ["A"], None)

at(16)

q(43, "Plant Kingdom", p("An example of colonial alga is"),
  opts("<i>Chlorella</i>", "<i>Volvox</i>", "<i>Ulothrix</i>", "<i>Spirogyra</i>"), ["B"], None)

q(44, "Morphology of Flowering Plants", p("Root hairs develop from the region of :"),
  opts("Maturation", "Elongation", "Root cap", "Meristematic activity"), ["A"], None)

q(45, "Chemical Coordination and Integration", p("Hypersecretion of Growth Hormone in adults does not cause further increase in height, because :"),
  opts("Growth Hormone becomes inactive in adults.", "Epiphyseal plates close after adolescence.",
       "Bones lose their sensitivity of Growth Hormone in adults.", "Muscle fibres do not grow in size after birth."), ["B"], None)

paper.save()
