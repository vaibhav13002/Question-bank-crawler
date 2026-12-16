"""AIPMT 2010 Mains, code C, Chemistry (Q91 - Q120 as printed), from Easy Biology Class's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cmain-che")
q, img, at = paper.q, paper.img, paper.at

at(17)

q(91, "Classification of Elements and Periodicity in Properties",
  p("Among the elements Ca, Mg, P and Cl, the order of increasing atomic radii is"),
  opts("Mg &lt; Ca &lt; Cl &lt; P", "Cl &lt; P &lt; Mg &lt; Ca", "P &lt; Cl &lt; Ca &lt; Mg", "Ca &lt; Mg &lt; P &lt; Cl"),
  ["B"],
  p("In a period size decreases from left to right."))

q(92, "Equilibrium",
  p(r"The reaction", r"\(\mathrm{2A(g) + B(g) \rightleftharpoons 3C(g) + D(g)}\)",
    "is begun with the concentrations of A and B both at an initial value of 1.00 M. When equilibrium is reached, the concentration of D is measured and found to be 0.25 M. The value for the equilibrium constant for this reaction is given by the expression"),
  opts(r"\([(0.75)^3(0.25)] \div [(1.00)^2(1.00)]\)",
       r"\([(0.75)^3(0.25)] \div [(0.50)^2(0.75)]\)",
       r"\([(0.75)^3(0.25)] \div [(0.50)^2(0.25)]\)",
       r"\([(0.75)^3(0.25)] \div [(0.75)^2(0.25)]\)"),
  ["B"],
  p(r"\(\mathrm{2A + B \rightleftharpoons 3C + D}\)",
    "Initial: 1, 1, 0, 0",
    "At equilibrium: 1 - 0.50, 1 - 0.25, 0.75, 0.25",
    r"\(K = \frac{(0.75)^3(0.25)}{(0.50)^2(0.75)}\)"))

q(93, "Electrochemistry",
  p(r"Which of the following expressions correctly represents the equivalent conductance at infinite dilution of \(\mathrm{Al_2(SO_4)_3}\). Given that \(\Lambda^\circ_{\mathrm{Al^{3+}}}\) and \(\Lambda^\circ_{\mathrm{SO_4^{2-}}}\) are the equivalent conductances at infinite dilution of the respective ions?"),
  opts(r"\(2\Lambda^\circ_{\mathrm{Al^{3+}}} + 3\Lambda^\circ_{\mathrm{SO_4^{2-}}}\)",
       r"\(\Lambda^\circ_{\mathrm{Al^{3+}}} + \Lambda^\circ_{\mathrm{SO_4^{2-}}}\)",
       r"\((\Lambda^\circ_{\mathrm{Al^{3+}}} + \Lambda^\circ_{\mathrm{SO_4^{2-}}}) \times 6\)",
       r"\(\frac{1}{3}\Lambda^\circ_{\mathrm{Al^{3+}}} + \frac{1}{2}\Lambda^\circ_{\mathrm{SO_4^{2-}}}\)"),
  ["B"],
  p("As equivalent conductances are given for ions."))

q(94, "Some Basic Concepts of Chemistry",
  p(r"The pressure exerted by 6.0 g of methane gas in a 0.03 m<sup>3</sup> vessel at 129\(^\circ\)C is (Atomic masses : C = 12.01, H = 1.01 and R = 8.314 JK<sup>-1</sup> mol<sup>-1</sup>)"),
  opts("215216 Pa", "13409 Pa", "41648 Pa", "31684 Pa"),
  ["C"],
  p(r"\(PV = nRT\)", r"\(P = \frac{6}{16.05} \times \frac{8.314 \times 402}{0.03} = 41648\) Pa"))

at(18)

q(95, "Thermodynamics",
  p("Match List-I (Equations) with List-II (Type of process) and select the correct option") +
    "<table><tr><th>List-I (Equations)</th><th>List-II (Type of processes)</th></tr>"
    r"<tr><td>a. \(K_p > Q\)</td><td>(i) Non-spontaneous</td></tr>"
    r"<tr><td>b. \(\Delta G^\circ \lt RT\ln Q\)</td><td>(ii) Equilibrium</td></tr>"
    r"<tr><td>c. \(K_p = Q\)</td><td>(iii) Spontaneous and endothermic</td></tr>"
    r"<tr><td>d. \(T > \frac{\Delta H}{\Delta S}\)</td><td>(iv) Spontaneous</td></tr></table>",
  opts("a(i), b(ii), c(iii), d(iv)", "a(iii), b(iv), c(ii), d(i)", "a(iv), b(i), c(ii), d(iii)", "a(ii), b(i), c(iv), d(iii)"),
  ["C"],
  p(r"\(K_p > Q\) \(\rightarrow\) Reaction moves in forward direction.",
    r"\(\Delta G \lt RT\ln Q\), \(\Delta G\) = +ve = reaction non-spontaneous",
    r"\(K_p = Q\) = Reaction is equilibrium",
    r"\(T > \frac{\Delta H}{\Delta S}\) = \(\Delta H\) = +ve, endothermic",
    r"Thus, \(\Delta H \lt T\Delta S\) spontaneous"))

q(96, "Alcohols, Phenols and Ethers",
  p("Among the following four compounds", "a. Phenol", "b. Methyl phenol", "c. Metanitrophenol", "d. Paranitrophenol",
    "The acidity order is"),
  opts("d > c > a > b", "c > d > a > b", "a > d > c > b", "b > a > c > d"),
  ["A"],
  p("Withdrawing group increasing the acidic character and electron donating group decreases the acidic characters."))

q(97, "Classification of Elements and Periodicity in Properties",
  p("Among the following which one has the highest cation to anion size ratio?"),
  opts("CsI", "CsF", "LiF", "NaF"),
  ["B"],
  p(r"\(\mathrm{Cs^+ > Li^+}\) \(\rightarrow\) atomic radii", r"\(\mathrm{I^- > F^-}\) \(\rightarrow\) atomic radii",
    r"\(\therefore\) CsF has highest cation to anion size ratio"))

q(98, "Thermodynamics",
  p("Three moles of an ideal gas expanded spontaneously into vacuum. The work done will be"),
  opts("Infinite", "3 Joules", "9 Joules", "Zero"),
  ["D"],
  p(r"In vacuum, \(P_{ext} = 0\)", "W = 0"))

q(99, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following species is not electrophilic in nature?"),
  opts(r"\(\mathrm{Cl^+}\)", r"\(\mathrm{BH_3}\)", r"\(\mathrm{H_3O^+}\)", r"\(\mathrm{NO_2^+}\)"),
  ["C"],
  p(r"\(\mathrm{Cl^+}\), \(\mathrm{BH_3}\), \(\mathrm{NO_2^+}\) are electron deficient."))

q(100, "Structure of Atom",
  p(r"A 0.66 kg ball is moving with a speed of 100 m/s. The associated wavelength will be (h = \(6.6 \times 10^{-34}\) Js)"),
  opts(r"\(6.6 \times 10^{-32}\) m", r"\(6.6 \times 10^{-34}\) m", r"\(1.0 \times 10^{-35}\) m", r"\(1.0 \times 10^{-32}\) m"),
  ["C"],
  p(r"\(\lambda = \frac{h}{mv} = \frac{6.6 \times 10^{-34}}{0.66 \times 100} = 10^{-35}\) m"))

q(101, "Electrochemistry",
  p("Consider the following relations for emf of a electrochemical cell",
    "(a) emf of cell = (Oxidation potential of anode) - (Reduction potential of cathode)",
    "(b) emf of cell = (Oxidation potential of anode) + (Reduction potential of cathode)",
    "(c) emf of cell = (Reductional potential of anode) + (Reduction potential of cathode)",
    "(d) emf of cell = (Oxidation potential of anode) - (Oxidation potential of cathode)",
    "Which of the above relations are correct?"),
  opts("(c) and (a)", "(a) and (b)", "(c) and (d)", "(b) and (d)"),
  ["D"],
  p(r"\(E_{cell} = E^\circ_{cathode(Red)} - E^\circ_{Anode(Red)}\)", "or",
    r"\(E_{cell} = E^\circ_{cathode(Red)} - E^\circ_{Anode(oxid)}\)", "or",
    r"\(E_{cell} = E^\circ_{Anode(oxid)} - E^\circ_{cathode(oxid)}\)"))

at(19)

q(102, "Chemical Bonding and Molecular Structure",
  p(r"In which of the following molecules the central atom does not have \(sp^3\) hybridization?"),
  opts(r"\(\mathrm{CH_4}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{BF_4^-}\)", r"\(\mathrm{NH_4^+}\)"),
  ["B"],
  p(r"\(\mathrm{SF_4} = sp^3d\)"))

q(103, "Thermodynamics",
  p(r"For vaporization of water at 1 atmospheric pressure, the values of \(\Delta H\) and \(\Delta S\) are 40.63 kJ mol<sup>-1</sup> and 108.8 JK<sup>-1</sup> mol<sup>-1</sup>, respectively. The temperature when Gibbs energy change (\(\Delta G\)) for this transformation will be zero, is"),
  opts("273.4 K", "393.4 K", "373.4 K", "293.4 K"),
  ["C"],
  p(r"\(\Delta G = \Delta H - T\Delta S\)", r"\(\Delta G = 0\)", r"\(\Delta H = T\Delta S\)",
    r"\(T = \frac{40.63 \times 10^3}{108.8} = 373.4\) K"))

q(104, "The p-Block Elements",
  p("Match List-I (substances) with List-II (process) employed in the manufacture of the substances and select the correct option") +
    "<table><tr><th>List-I (Substances)</th><th>List-II (Processes)</th></tr>"
    "<tr><td>a. Sulphuric acid</td><td>(i) Haber's Process</td></tr>"
    "<tr><td>b. Steel</td><td>(ii) Bessemer's Process</td></tr>"
    "<tr><td>c. Sodium hydroxide</td><td>(iii) Leblanc Process</td></tr>"
    "<tr><td>d. Ammonia</td><td>(iv) Contact Process</td></tr></table>",
  opts("a(i), b(iv), c(ii), d(iii)", "a(i), b(ii), c(iii), d(iv)", "a(iv), b(iii), c(ii), d(i)", "a(iv), b(ii), c(iii), d(i)"),
  ["D"],
  None)

q(105, "Alcohols, Phenols and Ethers",
  p("When glycerol is treated with excess of HI, it produces"),
  opts("2-iodopropane", "Allyl iodide", "Propene", "Glycerol triiodide"),
  ["A"],
  p(r"\(\mathrm{CH_2OH{-}CHOH{-}CH_2OH} \xrightarrow{\text{excess HI}} \mathrm{CH_3{-}CHI{-}CH_3}\)"))

q(106, "Classification of Elements and Periodicity in Properties",
  p("Some statements about heavy water are given below",
    "a. Heavy water is used as a moderator in nuclear reactors",
    "b. Heavy water is more associated than ordinary water",
    "c. Heavy water is more effective solvent than ordinary water",
    "Which of the above statements are correct?"),
  opts("a and b", "a, b and c", "b and c", "a and c"),
  ["A"],
  p(r"Dielectric constant of \(\mathrm{H_2O > D_2O}\). Therefore, \(\mathrm{H_2O}\) is more effective solvent.",
    r"B.P. of \(\mathrm{D_2O}\) > B.P. of \(\mathrm{H_2O}\)."))

q(107, "Classification of Elements and Periodicity in Properties",
  p(r"The compound A on heating gives a colourless gas and a residue that is dissolved in water to obtain B. Excess of \(\mathrm{CO_2}\) is bubbled through aqueous solution of B, C is formed which is recovered in the solid form. Solid C on gentle heating gives back A. The compound is"),
  opts(r"\(\mathrm{CaCO_3}\)", r"\(\mathrm{Na_2CO_3}\)", r"\(\mathrm{K_2CO_3}\)", r"\(\mathrm{CaSO_4{\cdot}2H_2O}\)"),
  ["A"],
  p(r"A \(\rightarrow\) \(\mathrm{CaCO_3}\)", r"B \(\rightarrow\) \(\mathrm{Ca(OH)_2}\)", r"C \(\rightarrow\) \(\mathrm{Ca(HCO_3)_2}\)"))

q(108, "Practical Chemistry",
  p("Match the compounds given in List-I with their characteristic reactions given in List-II. Select the correct option") +
    "<table><tr><th>List-I (Compounds)</th><th>List-II (Reactions)</th></tr>"
    r"<tr><td>a. \(\mathrm{CH_3CH_2CH_2CH_2NH_2}\)</td><td>(i) Alkaline hydrolysis</td></tr>"
    r"<tr><td>b. \(\mathrm{CH_3C{\equiv}CH}\)</td><td>(ii) With KOH (alcohol) and \(\mathrm{CHCl_3}\) produces bad smell</td></tr>"
    r"<tr><td>c. \(\mathrm{CH_3CH_2COOCH_3}\)</td><td>(iii) Gives white ppt. with ammoniacal \(\mathrm{AgNO_3}\)</td></tr>"
    r"<tr><td>d. \(\mathrm{CH_3CH(OH)CH_3}\)</td><td>(iv) With Lucas reagent cloudiness appears after 5 minutes</td></tr></table>",
  opts("a(ii), b(i), c(iv), d(iii)", "a(iii), b(ii), c(i), d(iv)", "a(ii), b(iii), c(i), d(iv)", "a(iv), b(ii), c(iii), d(i)"),
  ["C"],
  None)

at(20)

q(109, "Alcohols, Phenols and Ethers",
  p("Which one of the following compounds will be most readily dehydrated?"),
  opts(img(109, 20, (155, 130, 400, 246), "skeletal structure: CH3-CO-CH(OH)-CH2CH2CH3, a 2-hydroxy ketone"),
       img(109, 20, (155, 244, 400, 356), "skeletal structure: CH3-CO-CH(OH)-CH(CH3)-type 2-hydroxy ketone drawn with the hydroxyl on the carbon next to the carbonyl"),
       img(109, 20, (155, 365, 400, 455), "skeletal structure: CH3-CO-CH2-CH(OH)-CH2CH3, a 3-hydroxy (beta-hydroxy) ketone"),
       img(109, 20, (155, 457, 400, 568), "skeletal structure: CH3CH2CH2-CH(OH)-CO-CH3 drawn from the left with the carbonyl at the right end")),
  ["C"],
  p("As carbocation intermediate, more the stability of carbocation, faster the rate of dehydration."))

q(110, "Chemical Kinetics",
  p(r"The rate of the reaction", r"\(\mathrm{2NO + Cl_2 \rightarrow 2NOCl}\) is given by the rate equation", r"rate = \(k[\mathrm{NO}]^2[\mathrm{Cl_2}]\)",
    "The value of the rate constant can be increased by"),
  opts("Increasing the temperature", "Increasing the concentration of NO", r"Increasing the concentration of the \(\mathrm{Cl_2}\)", "Doing all of these"),
  ["A"],
  p("Concentration do not affect rate constant."))

q(111, "Coordination Compounds",
  p("Which one of the following complexes is not expected to exhibit isomerism?"),
  opts(r"\(\mathrm{[Ni(NH_3)_4(H_2O)_2]^{2+}}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Ni(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Ni(en)_3]^{2+}}\)"),
  ["C"],
  None)

q(112, "Hydrocarbons",
  p("Which of the following conformers for ethylene glycol is most stable?"),
  opts("Newman projection: staggered conformer with the two OH groups anti (one at the top of the front carbon, one at the bottom of the rear carbon), the other four positions H",
       img(112, 20, (685, 80, 870, 245), "Newman projection of ethylene glycol in the eclipsed conformation with the two OH groups on top of each other"),
       img(112, 20, (685, 270, 870, 435), "Newman projection of ethylene glycol with the two OH groups drawn at the top and the lower left"),
       img(112, 20, (685, 455, 890, 625), "Newman projection of ethylene glycol with the two OH groups gauche (top and upper right)")),
  ["D"],
  p("Intramolecular H-bonding."))

q(113, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The IUPAC name of the compound \(\mathrm{CH_3CH{=}CHC{\equiv}CH}\) is"),
  opts("Pent-4-yn-2-ene", "Pent-3-en-1-yne", "Pent-2-en-4-yne", "Pent-1-yn-3-ene"),
  ["B"],
  None)

q(114, "The d- and f-Block Elements",
  p("Which of the following oxidation states is the most common among the lanthanoids?"),
  opts("4", "2", "5", "3"),
  ["D"],
  None)

q(115, "The p-Block Elements",
  p(r"How many bridging oxygen atoms are present in \(\mathrm{P_4O_{10}}\)?"),
  opts("6", "4", "2", "5"),
  ["A"],
  p(r"Each of the four P atoms is bonded to one terminal O (P=O) and to three bridging O atoms; the six P-O-P bridges give 6 bridging oxygen atoms."))

at(21)

q(116, "Chemical Bonding and Molecular Structure",
  p(r"Some of the properties of the two species, \(\mathrm{NO_3^-}\) and \(\mathrm{H_3O^+}\) are described below. Which one of them is correct?"),
  opts("Dissimilar in hybridization for the central atom with different structures",
       "Isostructural with same hybridization for the central atom",
       "Isostructural with different hybridization for the central atom",
       "Similar in hybridization for the central atom with different structures"),
  ["A"],
  p(r"\(\mathrm{NO_3^-} = sp^2\)", r"\(\mathrm{H_3O^+} = sp^3\)"))

q(117, "Thermodynamics",
  p("The following two reactions are known :",
    r"\(\mathrm{Fe_2O_3(s) + 3CO(g) \rightarrow 2Fe(s) + 3CO_2(g)}\); \(\Delta H = -26.8\) kJ",
    r"\(\mathrm{FeO(s) + CO(g) \rightarrow Fe(s) + CO_2(g)}\); \(\Delta H = -16.5\) kJ",
    r"The value of \(\Delta H\) for the following reaction",
    r"\(\mathrm{Fe_2O_3(s) + CO(g) \rightarrow 2FeO(s) + CO_2(g)}\) is"),
  opts("+10.3 kJ", "-43.3 kJ", "-10.3 kJ", "+6.2 kJ"),
  ["D"],
  p("(1) - 2(2)", r"i.e. \(-26.8 - (2)(-16.5) = 6.2\) kJ"))

q(118, "Aldehydes, Ketones and Carboxylic Acids",
  p("Following compounds are given",
    r"a. \(\mathrm{CH_3CH_2OH}\)", r"b. \(\mathrm{CH_3COCH_3}\)", r"c. \(\mathrm{CH_3CH(OH)CH_3}\)", r"d. \(\mathrm{CH_3OH}\)",
    "Which of the above compound(s), on being warmed with iodine solution and NaOH, will give iodoform?"),
  opts("a, c and d", "Only b", "a, b and c", "a and b"),
  ["C"],
  p(r"Terminal \(\mathrm{CH_3{-}C(=O){-}}\) or \(\mathrm{CH_3{-}CH(OH){-}}\) show positive iodoform test."))

q(119, "Biomolecules",
  p("Fructose reduces Tollen's reagent due to"),
  opts("Asymmetric carbons", "Primary alcoholic group", "Secondary alcoholic group",
       "Enolisation of fructose followed by conversion to aldehyde by base"),
  ["D"],
  None)

q(120, "Haloalkanes and Haloarenes",
  p("In the following reaction",
    r"\(\mathrm{C_6H_5CH_2Br} \xrightarrow[\text{2. } H_3O^+]{\text{1. Mg, Ether}} \mathrm{X}\),",
    "the product 'X' is"),
  opts(r"\(\mathrm{C_6H_5CH_2OCH_2C_6H_5}\)", r"\(\mathrm{C_6H_5CH_2OH}\)", r"\(\mathrm{C_6H_5CH_3}\)", r"\(\mathrm{C_6H_5CH_2CH_2C_6H_5}\)"),
  ["C"],
  p(r"\(\mathrm{C_6H_5CH_2Br} \xrightarrow{\text{Mg, ether}} \mathrm{C_6H_5CH_2MgBr} \xrightarrow{H_3O^+} \mathrm{C_6H_5CH_3} + \mathrm{Mg(Br)OH}\)"))

paper.save()
