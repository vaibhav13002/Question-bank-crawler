"""AIPMT 2011 Preliminary, Code A, Biology (Q101 - Q200 as printed): Q151 - Q200, the upper half, from Easy Biology Class's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cpre-bio2")
q, img, at = paper.q, paper.img, paper.at


def table(head, rows):
    out = "<table><thead><tr>" + "".join("<th>%s</th>" % h for h in head) + "</tr></thead><tbody>"
    for r in rows:
        out += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return out + "</tbody></table>"


at(33)

q(151, "Biological Classification", p("Which one of the following organisms is not an example of eukaryotic cells"),
  opts("<i>Amoeba proteus</i>", "<i>Paramecium caudatum</i>", "<i>Escherichia coli</i>", "<i>Euglena viridis</i>"),
  ["C"], p("<i>E. coli</i> is a prokaryotic bacterium."))

q(152, "The Living World", p("Which one of the following animals is correctly matched with its particular named taxonomic category?"),
  opts("Housefly - <i>Musca</i>, an order", "Tiger - <i>Tigris</i>, the species", "Cuttlefish - Mollusca, a class",
       "Humans - Primata, the family"),
  ["B"], p("The zoological name of tiger is <i>Panthera tigris</i> in which <i>Panthera</i> is genus and <i>tigris</i> is species."))

q(153, "Animal Kingdom", p("In which one of the following the genus name, its two characters and its class/phylum are correctly matched?",
  table(["Genus name", "Two characters", "Class/Phylum"], [
      ["(1) <i>Aurelia</i>", "(a) cnidoblasts<br>(b) Organ level of organization", "Coelenterata"],
      ["(2) <i>Ascaris</i>", "(a) Body segmented<br>(b) Males and females distinct", "Annelida"],
      ["(3) <i>Salamandra</i>", "(a) A tympanum represents ear<br>(b) Fertilization is external", "Amphibia"],
      ["(4) <i>Pteropus</i>", "(a) Skin possesses hair<br>(b) Oviparous", "Mammalia"]])),
  opts("<i>Aurelia</i>: (a) cnidoblasts, (b) Organ level of organization; Coelenterata",
       "<i>Ascaris</i>: (a) Body segmented, (b) Males and females distinct; Annelida",
       "<i>Salamandra</i>: (a) A tympanum represents ear, (b) Fertilization is external; Amphibia",
       "<i>Pteropus</i>: (a) Skin possesses hair, (b) Oviparous; Mammalia"),
  ["C"], p("<i>Salamandra</i> is a tailed amphibian, has tympanum which represents ear."))

at(34)

q(154, "Animal Kingdom", p("Which one of the following groups of animals is correctly matched with its one characteristic feature without even a single exception?"),
  opts("<i>Mammalia</i> : give birth to young ones", "<i>Reptilia</i> : possess 3-chambered heart with one incompletely divided ventricle",
       "<i>Chordata</i> : possess a mouth provided with an upper and a lower jaw", "<i>Chondrichthyes</i> : possess cartilaginous endoskeleton"),
  ["D"], p("All chondrichthyes possess cartilaginous endoskeleton without exception."))

q(155, "Animal Kingdom", p("What will you look for to identify the sex of the following?"),
  opts("Male shark - Claspers borne on pelvic fins", "Female <i>Ascaris</i> - Sharply curved posterior end",
       "Male frog - A copulatory pad on the first digit of the hind limb", "Female cockroach - Anal cerci"),
  ["A"], p("In class chondrichthyes males possess claspers on the pelvic fins."))

q(156, "Biomolecules",
  p("The curve given below show enzymatic activity with relation to three conditions (pH, temperature and substrate concentration)",
    img(156, 34, (500, 705, 690, 880), "a bell-shaped curve with y-axis and x-axis unlabelled, rising to a peak and falling"),
    "What do the two axises(x and y) represent?"),
  opts("x-axis: Enzymatic activity; y-axis: Temperature", "x-axis: Enzymatic activity; y-axis: pH",
       "x-axis: Temperature; y-axis: Enzyme Activity", "x-axis: Substrate concentration; y-axis: Enzymatic Activity"),
  ["C"], p("X-axis represent temperature and Y-axis represent enzyme activity. All enzymes act at an optimum temperature, above and below this temperature the enzyme activity declines."))

q(157, "Structural Organisation in Animals", p("The ciliated columnar epithelial cells in humans are known to occur in"),
  opts("Fallopian tubes and urethra", "Eustachian tube and stomach lining", "Bronchioles and Fallopian tubes", "Bile duct and oesophagus"),
  ["C"], p("Ciliated columnar epithelium lines bronchioles and fallopian tubes."))

at(35)

q(158, "Cell Cycle and Cell Division", p("Select the correct option with respect to mitosis"),
  opts("Chromosomes move to the spindle equator and get alingned along equatorial plate in metaphase",
       "Chromatids separate but remain in the centre of the cell in anaphase",
       "Chromatids start moving towards opposite poles in telophase",
       "Golgi complex and endoplasmic reticulum are still visible at the end of prophase"),
  ["A"], p("Chromatids show poleward movement in anaphase; golgi and ER disappears in late prophase."))

q(159, "Biomolecules",
  p("Which one of the following structural formulae of two organic compounds is <b>correctly</b> identified along with its related function?",
    img(159, 35, (300, 390, 880, 625), "structural formula A, a glycerol with two fatty acyl groups and a phosphate linked to choline, and structural formula B, a bicyclic nitrogenous ring with an amino group")),
  opts("A : Lecithin - a component of cell membrane", "B : Adenine - a nucleotide that makes up nucleic acids",
       "A : Triglyceride - major source of energy", "B : Uracil - a component of DNA"),
  ["A"], p("A is the formula of Lecithin. Lecithin is a phospholipid and is the component of the cell membranes. B is the formula of adenine which is a nitrogenous base not a nucleotide."))

q(160, "Evolution", p("What was the most significant trend in the evolution of modern man (<i>Homo sapiens</i>) from his ancestors?"),
  opts("Increasing brain capacity", "Upright posture", "Shortening of jaws", "Binocular vision"),
  ["A"], p("The most significant trend in the evolution of modern man (<i>Homo sapiens</i>) from the ancestors is increasing brain capacity."))

q(161, "Principles of Inheritance and Variation", p("Which one of the following conditions correctly describes the manner of determining the sex in the given example?"),
  opts("Homozygous sex chromosomes (XX) produce male in <i>Drosophila</i>", "Homozygous sex chromosomes (ZZ) determine female sex in birds",
       "XO type of sex chromosomes determine male sex in grasshopper", "XO condition in humans as found in Turner Syndrome, determines female sex"),
  ["C"], p("X/A ratio determines sex in <i>Drosophila</i>; female is heterogametic (ZW) in birds. In 'XO type' the 'O' determines maleness."))

at(36)

q(162, "Body Fluids and Circulation",
  p("A person with unknown blood group under ABO system, has suffered much blood loss in an accident and needs immediate blood transfusion. His one friend who has a valid certificate of his own blood type, offers for blood donation without delay. What would have been the type of blood group of the donor friend?"),
  opts("Type A", "Type B", "Type AB", "Type O"), ["D"],
  p("The person with blood group O is said to universal donor, because in this, there are no antigens on the surface of RBC."))

q(163, "Molecular Basis of Inheritance", p("What are those structures that appear as 'beads-on-string' in the chromosomes when viewed under electron microscope?"),
  opts("Base pairs", "Genes", "Nucleotides", "Nucleosomes"), ["D"], p("Nucleosome consist of octameric histone core wrapped by dsDNA."))

q(164, "Chemical Coordination and Integration",
  p("Match the source gland with its respective hormone as well as the function",
    table(["", "Source gland", "Hormone", "Function"], [
        ["(1)", "Thyroid", "Thyroxine", "Regulates blood calcium level"],
        ["(2)", "Anterior pituitary", "Oxytocin", "Contraction of uterus muscles during child birth"],
        ["(3)", "Posterior pituitary", "Vasopressin", "Stimulates resorption of water in the distal tubules in the nephron"],
        ["(4)", "Corpus luteum", "Estrogen", "Supports pregnancy"]])),
  opts("Thyroid; Thyroxine; Regulates blood calcium level",
       "Anterior pituitary; Oxytocin; Contraction of uterus muscles during child birth",
       "Posterior pituitary; Vasopressin; Stimulates resorption of water in the distal tubules in the nephron",
       "Corpus luteum; Estrogen; Supports pregnancy"),
  ["C"], p("Vasopressin (ADH) is synthesised in hypothalamus but released into the blood from posterior lobe of pituitary, so it is called as a hormone of posterior lobe. It stimulates reabsorption of water in distal tubules in the nephron."))

q(165, "Structural Organisation in Animals", p("Which of the following is <b>correctly</b> stated as happens in the common cockroach?"),
  opts("The food is ground by mandibles an gizzard", "Malpighian tubules are excretory organ projecting out from the colon",
       "Oxygen is transported by haemoglobin blood", "Nitrogenous excretory product is urea"),
  ["A"], p("In cockroach the food is grinded by mandibles and gizzard. In insects there is no oxygen transporting pigment and nitrogenous excretory product is uric acid."))

q(166, "Breathing and Exchange of Gases", p(r"A large proportion of oxygen is left unused the human blood even after its uptake by the body tissues. This \(\mathrm{O_2}\)"),
  opts(r"Helps in releasing more \(\mathrm{O_2}\) to the epithelium tissues", "Acts as a reserve during muscular exercise",
       r"Raises the \(\mathrm{pCO_2}\) of blood to 75 mm of Hg", "Is enough to keep oxyhaemoglobin saturation at 96%"),
  ["B"], p(r"Our tissues are able to utilise only 25% of \(\mathrm{O_2}\) carried by arterial blood. Our venous blood is still 75% saturated with \(\mathrm{O_2}\). This \(\mathrm{O_2}\) acts as a reserve during muscular exercise."))

at(37)

q(167, "Structural Organisation in Animals", p("Which one of the following enzymes carries on the initial step in the digestion of milk in humans?"),
  opts("Trypsin", "Pepsin", "Rennin", "Lipase"), ["B"],
  p("In humans milk protein digesting enzyme in stomach is pepsin. In calves it is rennin. Rennin is also present in small amounts in human infants but not adults. Pepsin acts on water soluble caseinogen (milk protein) to form solubles 'casein'. This combines with calcium salts to form insoluble calcium paracaseinate, which gets readily digested enzymatically."))

q(168, "Excretory Products and their Elimination", p("Which one of the following is not a part of a renal pyramid?"),
  opts("Loops of Henle", "Peritubular capillaries", "Convoluted tubules", "Collecting ducts"), ["C"],
  p("In Bowman's capsule PCT and DCT are in renal cortex, whereas, loops of Henle are in medullary pyramids."))

q(169, "Animal Kingdom", p("One very special feature in the earthworm <i>Pheretima</i> is that"),
  opts("It has a long dorsal tubular heart", "Fertilisation of eggs occurs inside the body",
       "The typhlosole greatly increases the effective absorption area of the digested food in the intestine",
       "The S-shaped setae embedded in the integument are the defensive weapons used against the enemies"),
  ["C"], p("In earthworm, mid dorsal villi typhlosole greatly increases the effective absorption area of the digested food in the intestine."))

q(170, "Structural Organisation in Animals", p("Two friends are eating together on a dining table. One of them suddenly starts coughing while swallowing some food. This coughing would have been due to improper movement of"),
  opts("Tongue", "Epiglottis", "Diaphragm", "Neck"), ["B"],
  p("If a person suddenly starts coughing while swallowing food, it is due to improper movement of epiglottis. If the glottis is not properly closed some food can enter respiratory tract."))

q(171, "Body Fluids and Circulation", p("Arteries are best defined as the vessels which"),
  opts("Carry blood from one visceral organ to another visceral organ", "Supply oxygenated blood to the different organs",
       "Carry blood away from the heart to different organs", "Break up into capillaries which reunite to form a vein"),
  ["C"], p("Arteries are best defined as vessels which carry blood away from the heart to different organs."))

q(172, "Body Fluids and Circulation", p("'Bundle of His' is a part of which one of the following organs in humans?"),
  opts("Pancreas", "Brain", "Heart", "Kidney"), ["C"], p("'Bundle of His' is a part of conducting system of human heart."))

q(173, "Neural Control and Coordination", p("The purplish red pigment rhodopsin contained in the rods type of photoreceptor cells of the human eye, is a derivative of"),
  opts("Vitamin A", "Vitamin B<sub>1</sub>", "Vitamin C", "Vitamin D"), ["A"],
  p("Vitamin A is the precursor of the purplish red pigment rhodopsin contained in the rods (photoreceptor) cells of human eye."))

at(38)

q(174, "Body Fluids and Circulation", p("Which one of the following plasma proteins is involved in the coagulation of blood?"),
  opts("Fibrinogen", "An albumin", "Serum amylase", "A globulin"), ["A"], p("Fibrinogen is a plasma protein involved in clotting of blood."))

q(175, "Neural Control and Coordination", p("When a neuron is in resting state i.e. not conducting any impulse, the axonal membrane is"),
  opts(r"Comparatively more permeable to \(\mathrm{K^+}\) ions and nearly impermeable to \(\mathrm{Na^+}\) ions",
       r"Comparatively more permeable to \(\mathrm{Na^+}\) ions and nearly impermeable to \(\mathrm{K^+}\) ions",
       r"Equally permeable to both \(\mathrm{Na^+}\) and \(\mathrm{K^+}\) ions", r"Impermeable to both \(\mathrm{Na^+}\) and \(\mathrm{K^+}\) ions"),
  ["A"], p(r"When a neuron is in resting state i.e., not conducting any impulse, the axonal membrane is comparatively more permeable to \(\mathrm{K^+}\) ions and nearly impermeable to \(\mathrm{Na^+}\) ions."))

q(176, "Excretory Products and their Elimination", p("Which one of following <b>correctly</b> explains the function of a specific part of a human nephron?"),
  opts("Afferent arteriole : Carries the blood away from the glomerulus towards renal vein",
       "Podocytes : Create minute spaces (slit pores) for the filtration of blood into the Bowman's capsule",
       "Henle's loop : Most reabsorption of the major substances from the glomerular filtrate",
       r"Distal convoluted tubule: Reabsorption of \(\mathrm{K^+}\) ions into the surrounding blood capillaries"),
  ["B"], p("Podocytes are specialised squamous epithelial cells in the inner wall of Bowman's capsule. They give rise to foot like processes which form filtration slits for the filtration of blood into the Bowman's capsule."))

q(177, "Chemical Coordination and Integration",
  p("Given below is an incomplete table about certain hormones, their source glands and one major effect of each on the body in humans. Identify the correct option for the three blanks A, B and C",
    table(["GLANDS", "SECRETION", "EFFECT ON BODY"], [
        ["A", "Oestrogen", "Maintenance of secondary sexual characters"],
        ["Alpha cells of Islets of Langerhans", "B", "Raises blood sugar level"],
        ["Anterior pituitary", "C", "Over secretion leads to gigantism"]])),
  opts("A: Placenta; B: Glucagon; C: Calcitonin", "A: Ovary; B: Glucagon; C: Growth hormone",
       "A: Placenta; B: Insulin; C: Vasopressin", "A: Ovary; B: Insulin; C: Calcitonin"),
  ["B"], p("A. Ovary secretes oestrogen for maintenance of secondary sexual characters.",
           "B. Alpha cells of Islets of Langerhans secrete glucagon which raises blood sugar level.",
           "C. Anterior lobe of pituitary secretes growth hormone. Its over secretion leads to gigantism."))

at(39)

q(178, "Excretory Products and their Elimination", p("Uricotelic mode of passing out nitrogenous wastes in found in"),
  opts("Insects and Amphibians", "Reptiles and Birds", "Birds and Annelids", "Amphibians and Reptiles"), ["B"], p("Reptiles and birds are uricotelic."))

q(179, "Breathing and Exchange of Gases",
  p("The figure given below shows a small part of human lung where exchange of gases takes place. In which one of the options given below, the one part A, B, C or D is <b>correctly</b> identified along with its function?",
    img(179, 39, (450, 335, 740, 515), "a small part of human lung: an alveolus labelled A with a capillary wall around it, parts B, C and D labelled")),
  opts(r"B : Red blood cell - transport of \(\mathrm{CO_2}\) mainly", "C : Arterial capillary - passes oxygen to tissues",
       "A : alveolar cavity - main site of exchange of respiratory gases", r"D : Capillary wall - exchange of \(\mathrm{O_2}\) and \(\mathrm{CO_2}\) takes place here"),
  ["C"], p("A is the alveolar cavity which is the main site of exchange of respiratory gases."))

q(180, "Body Fluids and Circulation", p("Which one of the following statements is correct regarding blood pressure?"),
  opts("190/110 mmHg may harm vital organs like brain and kidney", "130/90 mmHg is considered high and requires treatment",
       "100/55 mmHg is considered an ideal blood pressure", "105/50 mmHg makes one very active"),
  ["A"], p("Hypertension occurs if the blood pressure is 190/110. This can harm the vital organs like brain and kidneys."))

q(181, "Excretory Products and their Elimination", p("Which one of the following statements is <b>correct</b> with respect to kidney function regulation?"),
  opts("During summer when body loses lot of water by evaporation, the release of ADH is suppressed", "When someone drinks lot of water, ADH release is suppressed",
       "Exposure to cold temperature stimulates ADH release", "An increase in glomerular blood flow stimulates formation of Angiotensin II"),
  ["B"], p("When someone drinks lot of water which is not required by his body, the osmolarity of the blood will decrease. The decrease in osmolarity will inhibit the release of ADH. ADH not released DCT becomes less permeable to water, and excess of water is eliminated."))

at(40)

q(182, "Human Reproduction",
  p("The figure given below depicts a diagrammatic sectional view of the female reproductive system of humans. Which one set of three parts out of I - VI have been <b>correctly</b> identified?",
    img(182, 40, (430, 125, 760, 355), "diagrammatic sectional view of the human female reproductive system with parts labelled I to VI")),
  opts("(I) Perimetrium, (II) Myometrium, (III) Fallopian tube", "(II) Endometrium, (III) Infundibulum, (IV) Fimbriae",
       "(III) Infundibulum, (IV) Fimbriae, (V) Cervix", "(IV) Oviducal funnel, (V) Uterus, (VI) Cervix"),
  ["C"], p("III is infundibulum", "IV is fimbriae", "V is cervix"))

q(183, "Human Reproduction", p("The testes in humans are situated outside the abdominal cavity inside a pouch called scrotum. The purpose served is for"),
  opts("Providing a secondary sexual feature for exhibiting the male sex", "Maintaining the scrotal temperature lower than the internal body temperature",
       "Escaping any possible compression by the visceral organs", "Providing more space for the growth of epididymis"),
  ["B"], p(r"The tests in humans are situated outside the abdominal cavity in scrotal sacs. This is because the temperature of scrotal sacs is 2.5\(^\circ\)C lesser than internal body temperature."))

q(184, "Reproductive Health", p("Which one of the following is the most widely accepted method of contraception in India, as at present?"),
  opts("IUDs' (Intra uterine devices)", "Cervical caps", "Tubectomy", "Diaphragms"), ["A"], p("The most widely accepted method of contraception in India is IUDs."))

q(185, "Human Reproduction", p("If for some reason, the vasa efferentia in the human reproductive system get blocked, the gametes will not be transported from"),
  opts("Vagina to uterus", "Testes to epididymis", "Epididymis to vas deferens", "Ovary to uterus"), ["B"],
  p(r"The path of transport of gametes is Seminiferous tubules \(\to\) rete testis \(\to\) vasa efferentia \(\to\) epididymis. So, if vasa efferentia are blocked the gametes from testes will not enter epididymis."))

at(41)

q(186, "Reproductive Health", p("Medical Termination of Pregnancy (MTP) is considered safe up to how many weeks of pregnancy?"),
  opts("Six weeks", "Eight weeks", "Twelve weeks", "Eighteen weeks"), ["C"], p("MTPs are considered safe upto twelve weeks of pregnancy."))

q(187, "Organisms and Populations", p("Which one of the following is categorised as a parasite in <b>true sense</b>?"),
  opts("The cuckoo (koel) lays its egg in crow's nest", "The female <i>Anopheles</i> bites and sucks blood from humans",
       "Human foetus developing inside the uterus draws nourishment from the mother", "Head louse living on the human scalp as well as laying eggs on human hair"),
  ["D"], p("Head louse living on the human scalp as well as laying eggs on human hair is a parasite in true sense. Female mosquito is not considered as a parasite, though it needs human blood for reproduction. Koel that lays in crow's nest is just a brood parasite."))

q(188, "Organisms and Populations",
  p("What type of human population is represented by the following pyramid?",
    img(188, 41, (390, 610, 830, 840), "an age pyramid with pre-reproductive, reproductive and post-reproductive bands, the pre-reproductive base being the narrowest", level=235)),
  opts("Expanding population", "Vanishing population", "Stable population", "Declining population"), ["D"],
  p("It is an Urn shaped pyramid with least number of pre-reproductive individuals."))

q(189, "Ecosystem", p("Which one of the following statements for pyramid of energy is <b>incorrect</b>, whereas the remaining three are correct?"),
  opts("It is upright in shape", "Its base is broad", "It shows energy content of different trophic level organisms", "It is inverted in shape"),
  ["D"], p("It is never inverted."))

q(190, "Microbes in Human Welfare", p("Ethanol is commercially produced through a particular species of"),
  opts("<i>Aspergillus</i>", "<i>Saccharomyces</i>", "<i>Clostridium</i>", "<i>Trichoderma</i>"), ["B"], p("Yeast species."))

at(42)

q(191, "Organisms and Populations",
  p("Consider the following four conditions (a - d) and select the correct pair of them as adaptation to environment in desert lizards.",
    "The conditions", "(a) Burrowing in soil to escape high temperature", "(b) Losing heat rapidly from the body during high temperature",
    "(c) Bask in sun when temperature is low", "(d) Insulating body due to thick fatty dermis"),
  opts("(a), (b)", "(c), (d)", "(a), (c)", "(b), (d)"), ["C"],
  p("The adaptations in desert lizard are", "(i) burrowing in soil to escape high temperature", "(ii) bask in sun when temperature is low"))

q(192, "Biodiversity and Conservation", p("Which one of the following pairs of gases are the major cause of \"Greenhouse Effect\"?"),
  opts(r"\(\mathrm{CO_2}\) and \(\mathrm{N_2O}\)", r"\(\mathrm{CO_2}\) and \(\mathrm{O_3}\)", r"\(\mathrm{CO_2}\) and CO", r"CFCs and \(\mathrm{SO_2}\)"), ["A"],
  p(r"\(\mathrm{CO_2}\), \(\mathrm{CH_4}\), \(\mathrm{N_2O}\) and CFC are common green house gases."),
  note="Syllabus: Environmental issues (not a chapter of the NEET 2026 syllabus)")

q(193, "Human Health and Disease", p("Where will you look for the sporozoites of the malarial parasite?"),
  opts("Salivary glands of freshly moulted female <i>Anopheles</i> mosquito", "Saliva of infected female <i>Anopheles</i> mosquito",
       "Red blood corpuscles of humans suffering from malaria", "Spleen of infected humans"),
  ["B"], p("Sporozoites are the infective stage of malarial parasite. They present in the saliva of infected female <i>Anopheles</i> mosquito."))

q(194, "Biotechnology and its Applications", p("When two unrelated individuals or lines are corssed, the performance of F<sub>1</sub> hybrid is often superior to both its parents. This phenomenon is called"),
  opts("Metamorphosis", "Heterosis", "Transformation", "Splicing"), ["B"], p("Heterosis is equivalent to hybrid vigour."))

q(195, "Human Health and Disease", p("A certain patient is suspected to be suffering from Acquired Immuno Deficiency Syndrome. Which diagnostic technique will you recommend for its detection?"),
  opts("WIDAL", "ELISA", "MRI", "Ultra sound"), ["B"], p("ELISA is a diagnostic test for AIDS."))

at(43)

q(196, "Human Health and Disease", p("At which stage of HIV infection does one usually show symptoms of AIDS?"),
  opts("Within 15 days of sexual contact with an infected person", "When the infecting retrovirus enters host cells",
       "When viral DNA is produced by reverse transcriptase", "When HIV replicates rapidly in helper T-lymphocytes and damages large number of these"),
  ["D"], p("Symptoms of AIDs appear when there is depletion of helper T-cells."))

q(197, "Biotechnology: Principles and Processes",
  p("Given below is a sample of a portion of DNA strand giving the base sequence on the opposite strands. What is so special shown in it?",
    r"5' ______ GAATTC ______ 3'", r"3' ______ CTTAAG ______ 5'"),
  opts("Palindromic sequence of base pairs", "Replication completed", "Deletion mutation", "Start codon at the 5' end"), ["A"],
  p(r"5' - GAATTC - 3'", r"3' - CTTAAG - 5'", "is the palindromic sequence, recognised by EcoRI."))

q(198, "Microbes in Human Welfare", p("The most common substrate used in distilleries for the production of ethanol is"),
  opts("Molasses", "Corn meal", "Soya meal", "Ground gram"), ["A"], p("Molasses are used commonly in distilleries for ethanol production"))

q(199, "Microbes in Human Welfare", p("An organism used as biofertilizer for raising soyabean crop is"),
  opts("<i>Nostoc</i>", "<i>Azotobacter</i>", "<i>Azospirillum</i>", "<i>Rhizobium</i>"), ["D"], p("Soyabean is a legume associated symbiotically with <i>Rhizobium</i>."))

q(200, "Biotechnology: Principles and Processes", p("There is a restriction endonuclease called EcoRI. What does \"co\" part in it stand for?"),
  opts("coli", "colon", "coelom", "coenzyme"), ["A"], p("In EcoRI, 'co' stands for coli (species of bacteria, from where it is obtained)"))

paper.save()
