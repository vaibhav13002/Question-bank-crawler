"""AIPMT 2014 (4 May 2014), Biology: lower half, Q46 - Q90 as printed (Biology is Q46 - Q135), from a scanned candidate's copy (booklet code Q) with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-c1-bio1")
q, img, at = paper.q, paper.img, paper.at


def table(rows, h1, h2):
    out = "<table><thead><tr><th></th><th>%s</th><th></th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b, c, d in rows:
        out += "<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (a, b, c, d)
    return out + "</tbody></table>"


at(3)

q(5, "Chemical Coordination and Integration",
  p("Which of the following hormones is produced under the condition of stress which stimulates glycogenolysis in the liver of human beings?"),
  opts("Insulin", "Adrenaline", "Estradiol", "Thyroxin"), ["B"], None,
  note="Printed in this booklet among the Chemistry questions (Q5); a Biology question.")

at(7)

q(46, "Biological Classification", p("Five kingdom system of classification suggested by R.H. Whittaker is <b>not</b> based on :"),
  opts("Mode of reproduction.", "Mode of nutrition.", "Complexity of body organisation.",
       "Presence or absence of a well defined nucleus."), ["D"], None)

q(47, "Human Reproduction", p("The main function of mammalian corpus luteum is to produce :"),
  opts("progesterone", "human chorionic gonadotropin", "relaxin only", "estrogen only"), ["A"], None)

q(48, "Respiration in Plants", p("In which one of the following processes CO<sub>2</sub> is <b>not</b> released ?"),
  opts("Aerobic respiration in animals", "Alcoholic fermentation", "Lactate fermentation", "Aerobic respiration in plants"),
  ["C"], None)

q(49, "Structural Organisation in Animals", p("Choose the correctly matched pair :"),
  opts("Moist surface of buccal cavity - Glandular epithelium", "Tubular parts of nephrons - Cuboidal epithelium",
       "Inner surface of bronchioles - squamous epithelium", "Inner lining of salivary ducts - Ciliated epithelium"),
  ["B"], None)

q(50, "Biological Classification", p("Which of the following shows coiled RNA strand and capsomeres ?"),
  opts("Tobacco mosaic virus", "Measles virus", "Retrovirus", "Polio virus"), ["A"], None)

q(51, "Biodiversity and Conservation",
  p("Just as a person moving from Delhi to Shimla to escape the heat for the duration of hot summer, thousands of migratory birds from Siberia and other extremely cold northern regions move to :"),
  opts("Meghalaya", "Corbett National Park", "Keoladeo National Park", "Western Ghat"), ["C"], None)

q(52, "Anatomy of Flowering Plants",
  p("You are given a fairly old piece of dicot stem and a dicot root. Which of the following anatomical structures will you use to distinguish between the two ?"),
  opts("Secondary phloem", "Protoxylem", "Cortical cells", "Secondary xylem"), ["B"], None)

q(53, "Cell Cycle and Cell Division", p("In 'S' phase of the cell cycle :"),
  opts("amount of DNA remains same in each cell.", "chromosome number is increased.",
       "amount of DNA is reduced to half in each cell.", "amount of DNA doubles in each cell."), ["D"], None)

at(8)

q(54, "Biodiversity and Conservation", p("A species facing extremely high risk of extinction in the immediate future is called :"),
  opts("Endemic", "Critically Endangered", "Extinct", "Vulnerable"), ["B"], None)

q(55, "Principles of Inheritance and Variation", p("Fruit colour in squash is an example of :"),
  opts("Dominant epistasis", "Complementary genes", "Inhibitory genes", "Recessive epistasis"), ["A"], None)

q(56, "Chemical Coordination and Integration", p("Identify the hormone with its <b>correct</b> matching of source and function :"),
  opts("Melatonin - pineal gland, regulates the normal rhythm of sleep-wake cycle.",
       "Progesterone - corpus-luteum, stimulation of growth and activities of female secondary sex organs.",
       "Atrial natriuretic factor - ventricular wall increases the blood pressure.",
       "Oxytocin - posterior pituitary, growth and maintenance of mammary glands."), ["A"], None)

q(57, "Morphology of Flowering Plants", p("An example of edible underground stem is :"),
  opts("Groundnut", "Sweet potato", "Potato", "Carrot"), ["C"], None)

q(58, "Excretory Products and their Elimination",
  p("Which of the following causes an increase in sodium reabsorption in the distal convoluted tubule ?"),
  opts("Increase in antiduretic hormone levels", "Decrease in aldosterone levels",
       "Decrease in antidiuretic hormone levels", "Increase in aldosterone levels"), ["D"], None)

q(59, "Cell: The Unit of Life", p("Which structures perform the function of mitochondria in bacteria ?"),
  opts("Ribosomes", "Cell wall", "Mesosomes", "Nucleoid"), ["C"], None)

q(60, "Biomolecules", p("Select the option which is <b>not correct</b> with respect to enzyme action :"),
  opts("Addition of lot of succinate does not reverse the inhibition of succinic dehydrogenase by malonate.",
       "A non - competitive inhibitor binds the enzyme at a site distinct from that which binds the substrate.",
       "Malonate is a competitive inhibitor of succinic dehydrogenase.",
       "Substrate binds with enzyme at its active site."), ["A"], None)

q(61, "Human Health and Disease",
  p("Which is the particular type of drug that is obtained from the plant whose one flowering branch is shown below ?",
    img(61, 8, (690, 605, 1010, 880), "a flowering branch of a plant with a large trumpet-shaped flower and broad leaves")),
  opts("Depressant", "Stimulant", "Pain - killer", "Hallucinogen"), ["D"], None)

q(62, "Structural Organisation in Animals", p("Fructose is absorbed into the blood through mucosa cells of intestine by the process called :"),
  opts("facilitated transport", "simple diffusion", "co-transport mechanism", "active transport"), ["A"], None)

q(63, "Cell: The Unit of Life",
  p("The solid linear cytoskeletal elements having a diameter of 6 nm and made up of a single type of monomer are known as :"),
  opts("Microfilaments", "Intermediate filaments", "Lamins", "Microtubules"), ["A"], None)

at(9)

q(64, "Biological Classification", p("Which one of the following living organisms completely <i>lacks</i> a cell wall ?"),
  opts("Sea - fan (<i>Gorgonia</i>)", "<i>Saccharomyces</i>", "Blue - green algae", "Cyanobacteria"), ["A"], None)

q(65, "Anatomy of Flowering Plants", p("Tracheids differ from other tracheary elements in :"),
  opts("being imperforate", "lacking nucleus", "being lignified", "having casparian strips"), ["A"], None)

q(66, "Locomotion and Movement",
  p("Select the correct matching of the type of the joint with the example in human skeletal system :",
    "<table><thead><tr><th></th><th>Type of joint</th><th>Example</th></tr></thead><tbody>"
    "<tr><td>(1)</td><td>Pivot joint</td><td>between third and fourth cervical vertebra</td></tr>"
    "<tr><td>(2)</td><td>Hinge joint</td><td>between humerus and pectoral girdle</td></tr>"
    "<tr><td>(3)</td><td>Gliding joint</td><td>between carpals</td></tr>"
    "<tr><td>(4)</td><td>Cartilaginous joint</td><td>between frontal and parietal</td></tr></tbody></table>"),
  opts("Pivot joint - between third and fourth cervical vertebra", "Hinge joint - between humerus and pectoral girdle",
       "Gliding joint - between carpals", "Cartilaginous joint - between frontal and parietal"), ["C"], None,
  note="Answer: the printed key gives (2), but (3) is correct: the humerus joins the pectoral girdle by a ball and socket joint (not hinge), the pivot joint is between atlas and axis, the frontal and parietal bones meet at a fibrous joint, and carpals form gliding joints.")

q(67, "Principles of Inheritance and Variation",
  p("A man whose father was colour blind marries a woman who had a colour blind mother and normal father. What percentage of male children of this couple will be colour blind ?"),
  opts("0%", "50%", "75%", "25%"), ["B"], None)

q(68, "Plant Growth and Development",
  p("A few normal seedlings of tomato were kept in a dark room. After a few days they were found to have become white-coloured like albinos. Which of the following terms will you use to describe them ?"),
  opts("Embolised", "Etiolated", "Defoliated", "Mutated"), ["B"], None)

q(69, "Sexual Reproduction in Flowering Plants", p("Function of filiform apparatus is to :"),
  opts("Stimulate division of generative cell", "Produce nectar", "Guide the entry of pollen tube",
       "Recognize the suitable pollen at stigma"), ["C"], None)

q(70, "Structural Organisation in Animals", p("Choose the correctly matched pair :"),
  opts("Adipose tissue - Dense connective tissue", "Areolar tissue - Loose connective tissue",
       "Cartilage - Loose connective tissue", "Tendon - Specialized connective tissue"), ["B"], None)

q(71, "Evolution",
  p("Forelimbs of cat, lizard used in walking; forelimbs of whale used in swimming and forelimbs of bats used in flying are an example of :"),
  opts("Adaptive radiation", "Homologous organs", "Convergent evolution", "Analogous organs"), ["B"], None)

q(72, "Biomolecules", p("Which one of the following is a non - reducing carbohydrate ?"),
  opts("Sucrose", "Lactose", "Ribose 5 - phosphate", "Maltose"), ["A"], None)

q(73, "Human Health and Disease", p("At which stage of HIV infection does one usually show symptoms of AIDS ?"),
  opts("When the infected retro virus enters host cells.", "When HIV damages large number of helper T - Lymphocytes.",
       "When the viral DNA is produced by reverse transcriptase.", "Within 15 days of sexual contact with an infected person."),
  ["B"], None)

q(74, "Microbes in Human Welfare", p("What gases are produced in anaerobic sludge digesters ?"),
  opts("Methane, Hydrogen Sulphide and CO<sub>2</sub>", "Methane, Hydrogen Sulphide and O<sub>2</sub>",
       "Hydrogen Sulphide and CO<sub>2</sub>", "Methane and CO<sub>2</sub> only"), ["A"], None)

q(75, "Biological Classification", p("Anoxygenic photosynthesis is characteristic of :"),
  opts("<i>Spirogyra</i>", "<i>Chlamydomonas</i>", "<i>Ulva</i>", "<i>Rhodospirillum</i>"), ["D"], None)

at(11)

q(76, "Ecosystem",
  p("Match the following and select the <b>correct</b> option :",
    "<table><thead><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr></thead><tbody>"
    "<tr><td>(a)</td><td>Earthworm</td><td>(i)</td><td>Pioneer species</td></tr>"
    "<tr><td>(b)</td><td>Succession</td><td>(ii)</td><td>Detritivore</td></tr>"
    "<tr><td>(c)</td><td>Ecosystem service</td><td>(iii)</td><td>Natality</td></tr>"
    "<tr><td>(d)</td><td>Population growth</td><td>(iv)</td><td>Pollination</td></tr></tbody></table>"),
  opts("(a)-(iv), (b)-(i), (c)-(iii), (d)-(ii)", "(a)-(iii), (b)-(ii), (c)-(iv), (d)-(i)",
       "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"), ["C"], None)

q(77, "Ecosystem", p("A location with luxuriant growth of lichens on the trees indicates that the :"),
  opts("trees are heavily infested", "location is highly polluted", "location is not polluted", "trees are very healthy"),
  ["C"], None)

q(78, "Biotechnology and its Applications", p("In vitro clonal propagation in plants is characterized by :"),
  opts("Northern blotting", "Electrophoresis and HPLC", "Microscopy", "PCR and RAPD"), ["D"], None)

q(79, "Plant Kingdom", p("An alga which can be employed as food for human being is :"),
  opts("<i>Chlorella</i>", "<i>Spirogyra</i>", "<i>Polysiphonia</i>", "<i>Ulothrix</i>"), ["A"], None)

q(80, "Plant Growth and Development", p("Which one of the following growth regulators is known as 'stress hormone' ?"),
  opts("Ethylene", "GA<sub>3</sub>", "Indole acetic acid", "Abscisic acid"), ["D"], None)

q(81, "Cell Cycle and Cell Division", p("The enzyme recombinase is required at which stage of meiosis :"),
  opts("Zygotene", "Diplotene", "Diakinesis", "Pachytene"), ["D"], None)

q(82, "Reproductive Health", p("Assisted reproductive technology, IVF involves transfer of :"),
  opts("Zygote into the fallopian tube.", "Zygote into the uterus.", "Embryo with 16 blastomeres into the fallopian tube.",
       "Ovum into the fallopian tube."), ["A"], None)

q(83, "Biodiversity and Conservation", p("An example of <i>ex situ</i> conservation is :"),
  opts("Seed Bank", "Wildlife Sanctuary", "Sacred Grove", "National Park"), ["A"], None)

q(84, "Plant Growth and Development", p("The osmotic expansion of a cell kept in water is chiefly regulated by :"),
  opts("Vacuoles", "Plastids", "Ribosomes", "Mitochondria"), ["A"], None)

q(85, "Plant Kingdom", p("Which one of the following is wrong about <i>Chara</i> ?"),
  opts("Globule and nucule present on the same plant.", "Upper antheridium and lower oogonium",
       "Globule is male reproductive structure", "Upper oogonium and lower round antheridium."), ["B"], None)

q(86, "Biotechnology and its Applications", p("The first human hormone produced by recombinant DNA technology is :"),
  opts("Estrogen", "Thyroxin", "Progesterone", "Insulin"), ["D"], None)

q(87, "Neural Control and Coordination", p("Which one of the following statements is <b>not</b> correct ?"),
  opts("In retina the rods have the photopigment rhodopsin while cones have three different photopigments.",
       "Retinal is a derivative of Vitamin C.", "Rhodopsin is the purplish red protein present in rods only.",
       "Retinal is the light absorbing portion of visual photo pigments."), ["B"], None)

at(12)

q(88, "Sexual Reproduction in Flowering Plants", p("Which one of the following statements is <b>correct</b> ?"),
  opts("Mango is a parthenocarpic fruit.", "A proteinaceous aleurone layer is present in maize grain.",
       "A sterile pistil is called a staminode.", "The seed in grasses is not endospermic."), ["B"], None)

q(89, "Sexual Reproduction in Flowering Plants", p("Pollen tablets are available in the market for :"),
  opts("Breeding programmes", "Supplementing food", "<i>Ex situ</i> conservation", "In vitro fertilization"), ["B"], None)

q(90, "Molecular Basis of Inheritance",
  p("Select the correct option :",
    "<table><thead><tr><th></th><th>Direction of RNA synthesis</th><th>Direction of reading of the template DNA strand</th></tr></thead><tbody>"
    "<tr><td>(1)</td><td>3' - 5'</td><td>5' - 3'</td></tr><tr><td>(2)</td><td>5' - 3'</td><td>5' - 3'</td></tr>"
    "<tr><td>(3)</td><td>3' - 5'</td><td>3' - 5'</td></tr><tr><td>(4)</td><td>5' - 3'</td><td>3' - 5'</td></tr></tbody></table>"),
  opts("Direction of RNA synthesis 3' - 5'; direction of reading of the template DNA strand 5' - 3'",
       "Direction of RNA synthesis 5' - 3'; direction of reading of the template DNA strand 5' - 3'",
       "Direction of RNA synthesis 3' - 5'; direction of reading of the template DNA strand 3' - 5'",
       "Direction of RNA synthesis 5' - 3'; direction of reading of the template DNA strand 3' - 5'"), ["D"], None)

paper.save()
