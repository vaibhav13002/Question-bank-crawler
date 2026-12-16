"""NEET (UG) 2020, booklet code E1, Chemistry (Q91 - Q135 as printed), from the NTA test booklet with the NTA answer key (PDF page 24)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-ce1-che")
q, img, at = paper.q, paper.img, paper.at

OLD = "Syllabus: %s (not in the NEET 2026 syllabus)"


def table(rows, h1, h2):
    out = "<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>" % (h1, h2)
    for a, b in rows:
        out += "<tr><td>%s</td><td>%s</td></tr>" % (a, b)
    return out + "</tbody></table>"


at(13)

q(91, "Chemical Bonding and Molecular Structure", p("Identify a molecule which does <b>not</b> exist."),
  opts(r"\(\mathrm{He_2}\)", r"\(\mathrm{Li_2}\)", r"\(\mathrm{C_2}\)", r"\(\mathrm{O_2}\)"), ["A"], None)

q(92, "Equilibrium", p(r"Find out the solubility of \(\mathrm{Ni(OH)_2}\) in 0.1 M NaOH. Given that the ionic product of \(\mathrm{Ni(OH)_2}\) is \(2 \times 10^{-15}\)."),
  opts(r"\(2 \times 10^{-13}\) M", r"\(2 \times 10^{-8}\) M", r"\(1 \times 10^{-13}\) M", r"\(1 \times 10^{8}\) M"), ["A"], None)

q(93, "The p-Block Elements", p("Identify the <b>correct</b> statements from the following :",
  r"(a) \(\mathrm{CO_2(g)}\) is used as refrigerant for ice-cream and frozen food.",
  r"(b) The structure of \(\mathrm{C_{60}}\) contains twelve six carbon rings and twenty five carbon rings.",
  "(c) ZSM-5, a type of zeolite, is used to convert alcohols into gasoline.",
  "(d) CO is colorless and odourless gas."),
  opts("(a), (b) and (c) only", "(a) and (c) only", "(b) and (c) only", "(c) and (d) only"), ["D"], None)

at(14)

q(94, "Thermodynamics", p(r"Hydrolysis of sucrose is given by the following reaction.", r"Sucrose + \(\mathrm{H_2O}\) \(\rightleftharpoons\) Glucose + Fructose",
  r"If the equilibrium constant (\(K_c\)) is \(2 \times 10^{13}\) at 300 K, the value of \(\Delta_rG^{\ominus}\) at the same temperature will be :"),
  opts(r"\(-8.314\ \mathrm{J\ mol^{-1}K^{-1}} \times 300\ \mathrm{K} \times \ln(2 \times 10^{13})\)",
       r"\(8.314\ \mathrm{J\ mol^{-1}K^{-1}} \times 300\ \mathrm{K} \times \ln(2 \times 10^{13})\)",
       r"\(8.314\ \mathrm{J\ mol^{-1}K^{-1}} \times 300\ \mathrm{K} \times \ln(3 \times 10^{13})\)",
       r"\(-8.314\ \mathrm{J\ mol^{-1}K^{-1}} \times 300\ \mathrm{K} \times \ln(4 \times 10^{13})\)"), ["A"], None)

q(95, "Haloalkanes and Haloarenes", p("Identify compound X in the following sequence of reactions :",
  img(95, 14, (130, 600, 520, 770), r"toluene reacts with Cl2/hv to give X, which with H2O at 373 K gives benzaldehyde")),
  opts(img(95, 14, (190, 795, 310, 955), "option 1: chlorobenzene"),
       img(95, 14, (190, 985, 340, 1160), "option 2: benzyl chloride, C6H5CH2Cl"),
       img(95, 14, (190, 1180, 310, 1335), "option 3: benzal chloride, C6H5CHCl2"),
       img(95, 14, (190, 1375, 310, 1530), "option 4: benzotrichloride, C6H5CCl3")), ["C"], None)

q(96, "Classification of Elements and Periodicity in Properties", p("Identify the <b>incorrect</b> match.",
  table([("(a) Unnilunium", "(i) Mendelevium"), ("(b) Unniltrium", "(ii) Lawrencium"),
         ("(c) Unnilhexium", "(iii) Seaborgium"), ("(d) Unununnium", "(iv) Darmstadtium")], "Name", "IUPAC Official Name")),
  opts("(a), (i)", "(b), (ii)", "(c), (iii)", "(d), (iv)"), ["D"], None)

q(97, "Chemical Bonding and Molecular Structure", p("An element has a body centered cubic (bcc) structure with a cell edge of 288 pm. The atomic radius is :"),
  opts(r"\(\frac{\sqrt{3}}{4} \times 288\) pm", r"\(\frac{\sqrt{2}}{4} \times 288\) pm", r"\(\frac{4}{\sqrt{3}} \times 288\) pm", r"\(\frac{4}{\sqrt{2}} \times 288\) pm"),
  ["A"], None, note=OLD % "Solid State")

q(98, "Chemical Bonding and Molecular Structure", p("Which of the following set of molecules will have zero dipole moment ?"),
  opts("Ammonia, beryllium difluoride, water, 1,4-dichlorobenzene",
       "Boron trifluoride, hydrogen fluoride, carbon dioxide, 1,3-dichlorobenzene",
       "Nitrogen trifluoride, beryllium difluoride, water, 1,3-dichlorobenzene",
       "Boron trifluoride, beryllium difluoride, carbon dioxide, 1,4-dichlorobenzene"), ["D"], None)

q(99, "Electrochemistry", p("On electrolysis of dil.sulphuric acid using Platinum (Pt) electrode, the product obtained at anode will be :"),
  opts("Hydrogen gas", "Oxygen gas", r"\(\mathrm{H_2S}\) gas", r"\(\mathrm{SO_2}\) gas"), ["B"], None)

at(15)

q(100, "Aldehydes, Ketones and Carboxylic Acids", p("Reaction between acetone and methylmagnesium chloride followed by hydrolysis will give :"),
  opts("Isopropyl alcohol", "Sec. butyl alcohol", "Tert. butyl alcohol", "Isobutyl alcohol"), ["C"], None)

q(101, "The p-Block Elements", p(r"Which of the following oxoacid of sulphur has \(-\mathrm{O}-\mathrm{O}-\) linkage ?"),
  opts(r"\(\mathrm{H_2SO_3}\), sulphurous acid", r"\(\mathrm{H_2SO_4}\), sulphuric acid", r"\(\mathrm{H_2S_2O_8}\), peroxodisulphuric acid", r"\(\mathrm{H_2S_2O_7}\), pyrosulphuric acid"), ["C"], None)

q(102, "Amines", p("Which of the following amine will give the carbylamine test ?"),
  opts(img(102, 15, (190, 765, 340, 915), "option 1: aniline, benzene ring with NH2"),
       img(102, 15, (190, 960, 340, 1110), "option 2: N-methylaniline, benzene ring with NHCH3"),
       img(102, 15, (190, 1155, 340, 1310), "option 3: N,N-dimethylaniline, benzene ring with N(CH3)2"),
       img(102, 15, (190, 1370, 340, 1520), "option 4: N-ethylaniline, benzene ring with NHC2H5")), ["A"], None)

q(103, "The d- and f-Block Elements", p(r"The calculated spin only magnetic moment of \(\mathrm{Cr^{2+}}\) ion is :"),
  opts("3.87 BM", "4.90 BM", "5.92 BM", "2.84 BM"), ["B"], None)

q(104, "Thermodynamics", p("The correct option for free expansion of an ideal gas under adiabatic condition is :"),
  opts(r"\(q = 0, \Delta T = 0\) and \(w = 0\)", r"\(q = 0, \Delta T < 0\) and \(w > 0\)", r"\(q < 0, \Delta T = 0\) and \(w = 0\)", r"\(q > 0, \Delta T > 0\) and \(w > 0\)"), ["A"], None)

q(105, "Solutions", p(r"The freezing point depression constant (\(K_f\)) of benzene is 5.12 K kg \(\mathrm{mol^{-1}}\). The freezing point depression for the solution of molality 0.078 m containing a non-electrolyte solute in benzene is (rounded off upto two decimal places) :"),
  opts("0.20 K", "0.80 K", "0.40 K", "0.60 K"), ["C"], None)

q(106, "Electrochemistry", p(r"The number of Faradays(F) required to produce 20 g of calcium from molten \(\mathrm{CaCl_2}\) (Atomic mass of Ca = 40 g \(\mathrm{mol^{-1}}\)) is :"),
  opts("1", "2", "3", "4"), ["A"], None)

q(107, "Aldehydes, Ketones and Carboxylic Acids", p("Reaction between benzaldehyde and acetophenone in presence of dilute NaOH is known as :"),
  opts("Aldol condensation", "Cannizzaro's reaction", "Cross Cannizzaro's reaction", "Cross Aldol condensation"), ["D"], None)

q(108, "Organic Chemistry: Some Basic Principles and Techniques", p("Paper chromatography is an example of :"),
  opts("Adsorption chromatography", "Partition chromatography", "Thin layer chromatography", "Column chromatography"), ["B"], None)

at(16)

q(109, "Chemical Kinetics", p("An increase in the concentration of the reactants of a reaction leads to change in :"),
  opts("activation energy", "heat of reaction", "threshold energy", "collision frequency"), ["D"], None)

q(110, "Some Basic Concepts of Chemistry", p(r"A mixture of \(\mathrm{N_2}\) and Ar gases in a cylinder contains 7 g of \(\mathrm{N_2}\) and 8 g of Ar. If the total pressure of the mixture of the gases in the cylinder is 27 bar, the partial pressure of \(\mathrm{N_2}\) is :",
  r"[Use atomic masses (in g \(\mathrm{mol^{-1}}\)) : N = 14, Ar = 40]"),
  opts("9 bar", "12 bar", "15 bar", "18 bar"), ["C"], None, note=OLD % "States of Matter (partial pressure)")

q(111, "The d- and f-Block Elements", p("Identify the <b>correct</b> statement from the following :"),
  opts("Wrought iron is impure iron with 4% carbon.", r"Blister copper has blistered appearance due to evolution of \(\mathrm{CO_2}\).",
       "Vapour phase refining is carried out for Nickel by Van Arkel method.", "Pig iron can be moulded into a variety of shapes."), ["D"], None,
  note=OLD % "General Principles and Processes of Isolation of Elements (metallurgy)")

q(112, "Organic Chemistry: Some Basic Principles and Techniques", p("A tertiary butyl carbocation is more stable than a secondary butyl carbocation because of which of the following ?"),
  opts(r"\(-\)I effect of \(-\mathrm{CH_3}\) groups", r"+R effect of \(-\mathrm{CH_3}\) groups", r"\(-\)R effect of \(-\mathrm{CH_3}\) groups", "Hyperconjugation"), ["D"], None)

q(113, "Alcohols, Phenols and Ethers", p("Which of the following is a cationic detergent ?"),
  opts("Sodium lauryl sulphate", "Sodium stearate", "Cetyltrimethyl ammonium bromide", "Sodium dodecylbenzene sulphonate"), ["C"], None,
  note=OLD % "Chemistry in Everyday Life")

q(114, "Haloalkanes and Haloarenes", p("Elimination reaction of 2-Bromo-pentane to form pent-2-ene is :",
  r"(a) \(\beta\)-Elimination reaction", "(b) Follows Zaitsev rule", "(c) Dehydrohalogenation reaction", "(d) Dehydration reaction"),
  opts("(a), (b), (c)", "(a), (c), (d)", "(b), (c), (d)", "(a), (b), (d)"), ["A"], None)

q(115, "Solutions", p(r"The mixture which shows positive deviation from Raoult's law is :"),
  opts("Ethanol + Acetone", "Benzene + Toluene", "Acetone + Chloroform", "Chloroethane + Bromoethane"), ["A"], None)

q(116, "Coordination Compounds", p("Which of the following is the <b>correct</b> order of increasing field strength of ligands to form coordination compounds ?"),
  opts(r"\(\mathrm{SCN^-} < \mathrm{F^-} < \mathrm{C_2O_4^{2-}} < \mathrm{CN^-}\)", r"\(\mathrm{SCN^-} < \mathrm{F^-} < \mathrm{CN^-} < \mathrm{C_2O_4^{2-}}\)",
       r"\(\mathrm{F^-} < \mathrm{SCN^-} < \mathrm{C_2O_4^{2-}} < \mathrm{CN^-}\)", r"\(\mathrm{CN^-} < \mathrm{C_2O_4^{2-}} < \mathrm{SCN^-} < \mathrm{F^-}\)"), ["A"], None)

q(117, "Biomolecules", p("Which of the following is a basic amino acid ?"),
  opts("Serine", "Alanine", "Tyrosine", "Lysine"), ["D"], None)

q(118, "Equilibrium", p(r"HCl was passed through a solution of \(\mathrm{CaCl_2}\), \(\mathrm{MgCl_2}\) and NaCl. Which of the following compound(s) crystallise(s) ?"),
  opts(r"Both \(\mathrm{MgCl_2}\) and \(\mathrm{CaCl_2}\)", "Only NaCl", r"Only \(\mathrm{MgCl_2}\)", r"NaCl, \(\mathrm{MgCl_2}\) and \(\mathrm{CaCl_2}\)"), ["B"], None,
  note=OLD % "s-Block Elements (common ion effect)")

q(119, "Biomolecules", p("Which of the following is a natural polymer ?"),
  opts(r"<i>cis</i>-1,4-polyisoprene", "poly (Butadiene-styrene)", "polybutadiene", "poly (Butadiene-acrylonitrile)"), ["A"], None,
  note=OLD % "Polymers")

at(17)

q(120, "The p-Block Elements", p("Which of the following is <b>not</b> correct about carbon monoxide ?"),
  opts("It forms carboxyhaemoglobin.", "It reduces oxygen carrying ability of blood.",
       "The carboxyhaemoglobin (haemoglobin bound to CO) is less stable than oxyhaemoglobin.", "It is produced due to incomplete combustion."), ["C"], None)

q(121, "Biomolecules", p("Sucrose on hydrolysis gives :"),
  opts(r"\(\beta\)-D-Glucose + \(\alpha\)-D-Fructose", r"\(\alpha\)-D-Glucose + \(\beta\)-D-Glucose", r"\(\alpha\)-D-Glucose + \(\beta\)-D-Fructose", r"\(\alpha\)-D-Fructose + \(\beta\)-D-Fructose"), ["C"], None)

q(122, "Classification of Elements and Periodicity in Properties", p("The following metal ion activates many enzymes, participates in the oxidation of glucose to produce ATP and with Na, is responsible for the transmission of nerve signals."),
  opts("Iron", "Copper", "Calcium", "Potassium"), ["D"], None, note=OLD % "s-Block Elements (biological importance)")

q(123, "Some Basic Concepts of Chemistry", p("Which one of the followings has maximum number of atoms ?"),
  opts(r"1 g of Ag(s) [Atomic mass of Ag = 108]", r"1 g of Mg(s) [Atomic mass of Mg = 24]", r"1 g of \(\mathrm{O_2}\)(g) [Atomic mass of O = 16]", r"1 g of Li(s) [Atomic mass of Li = 7]"), ["D"], None)

q(124, "Structure of Atom", p(r"The number of protons, neutrons and electrons in \(^{175}_{71}\mathrm{Lu}\), respectively, are :"),
  opts("71, 104 and 71", "104, 71 and 71", "71, 71 and 104", "175, 104 and 71"), ["A"], None)

q(125, "Redox Reactions", p("What is the change in oxidation number of carbon in the following reaction ?",
  r"\(\mathrm{CH_4(g) + 4Cl_2(g) \rightarrow CCl_4(l) + 4HCl(g)}\)"),
  opts(r"\(+4\) to \(+4\)", r"0 to \(+4\)", r"\(-4\) to \(+4\)", r"0 to \(-4\)"), ["C"], None)

q(126, "The d- and f-Block Elements", p("Identify the <b>incorrect</b> statement."),
  opts(r"\(\mathrm{Cr^{2+}}\) (d<sup>4</sup>) is a stronger reducing agent than \(\mathrm{Fe^{2+}}\) (d<sup>6</sup>) in water.",
       "The transition metals and their compounds are known for their catalytic activity due to their ability to adopt multiple oxidation states and to form complexes.",
       "Interstitial compounds are those that are formed when small atoms like H, C or N are trapped inside the crystal lattices of metals.",
       r"The oxidation states of chromium in \(\mathrm{CrO_4^{2-}}\) and \(\mathrm{Cr_2O_7^{2-}}\) are not the same."), ["D"], None)

q(127, "Thermodynamics", p(r"For the reaction, \(\mathrm{2Cl(g) \rightarrow Cl_2(g)}\), the <b>correct</b> option is :"),
  opts(r"\(\Delta_rH > 0\) and \(\Delta_rS > 0\)", r"\(\Delta_rH > 0\) and \(\Delta_rS < 0\)", r"\(\Delta_rH < 0\) and \(\Delta_rS > 0\)", r"\(\Delta_rH < 0\) and \(\Delta_rS < 0\)"), ["D"], None)

q(128, "Solutions", p("Measuring Zeta potential is useful in determining which property of colloidal solution ?"),
  opts("Viscosity", "Solubility", "Stability of the colloidal particles", "Size of the colloidal particles"), ["C"], None,
  note=OLD % "Surface Chemistry")

at(18)

q(129, "Coordination Compounds", p(r"Urea reacts with water to form A which will decompose to form B. B when passed through \(\mathrm{Cu^{2+}}\) (aq), deep blue colour solution C is formed. What is the formula of C from the following ?"),
  opts(r"\(\mathrm{CuSO_4}\)", r"\(\mathrm{[Cu(NH_3)_4]^{2+}}\)", r"\(\mathrm{Cu(OH)_2}\)", r"\(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)"), ["B"], None)

q(130, "Classification of Elements and Periodicity in Properties", p("Match the following and identify the <b>correct</b> option.",
  table([(r"(a) \(\mathrm{CO(g) + H_2(g)}\)", r"(i) \(\mathrm{Mg(HCO_3)_2 + Ca(HCO_3)_2}\)"),
         ("(b) Temporary hardness of water", "(ii) An electron deficient hydride"),
         (r"(c) \(\mathrm{B_2H_6}\)", "(iii) Synthesis gas"),
         (r"(d) \(\mathrm{H_2O_2}\)", "(iv) Non-planar structure")], "List-I", "List-II")),
  opts("(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)", "(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(i), (b)-(iii), (c)-(ii), (d)-(iv)"), ["A"], None,
  note=OLD % "Hydrogen")

q(131, "Classification of Elements and Periodicity in Properties", p("Match the following :",
  table([("(a) CO", "(i) Basic"), ("(b) BaO", "(ii) Neutral"), (r"(c) \(\mathrm{Al_2O_3}\)", "(iii) Acidic"), (r"(d) \(\mathrm{Cl_2O_7}\)", "(iv) Amphoteric")], "Oxide", "Nature"),
  "Which of the following is <b>correct</b> option ?"),
  opts("(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"), ["B"], None)

q(132, "Chemical Kinetics", p(r"The rate constant for a first order reaction is \(4.606 \times 10^{-3}\ \mathrm{s^{-1}}\). The time required to reduce 2.0 g of the reactant to 0.2 g is :"),
  opts("100 s", "200 s", "500 s", "1000 s"), ["C"], None)

q(133, "Hydrocarbons", p("An alkene on ozonolysis gives methanal as one of the product. Its structure is :"),
  opts(img(133, 18, (715, 300, 925, 450), "option 1: cyclohexane ring bearing a CH=CH-CH3 group"),
       img(133, 18, (715, 520, 925, 680), "option 2: cyclohexene ring bearing a CH2-CH2-CH3 group"),
       img(133, 18, (715, 755, 925, 905), "option 3: cyclohexane ring bearing a CH2-CH=CH2 group"),
       img(133, 18, (715, 980, 925, 1135), "option 4: cyclohexene ring bearing a CH2CH2CH3 group")), ["C"], None)

q(134, "Hydrocarbons", p("Which of the following alkane cannot be made in good yield by Wurtz reaction ?"),
  opts("n-Hexane", "2,3-Dimethylbutane", "n-Heptane", "n-Butane"), ["C"], None)

at(19)

q(135, "Alcohols, Phenols and Ethers", p("Anisole on cleavage with HI gives :"),
  opts(img(135, 19, (195, 225, 420, 385), "option 1: phenol plus CH3I"),
       img(135, 19, (195, 415, 420, 570), "option 2: iodobenzene plus CH3OH"),
       img(135, 19, (195, 605, 420, 760), "option 3: phenol plus C2H5I"),
       img(135, 19, (195, 795, 420, 950), "option 4: iodobenzene plus C2H5OH")), ["A"], None)

paper.save()
