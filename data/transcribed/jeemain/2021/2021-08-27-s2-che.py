"""27 Aug 2021 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-27-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Hydrogen",
  p(r"The oxide that gives \(\mathrm{H_2O_2}\) most readily on treatment with \(\mathrm{H_2O}\) is :"),
  opts(r"\(\mathrm{Na_2O_2}\)", r"\(\mathrm{BaO_2.8H_2O}\)", r"\(\mathrm{SnO_2}\)", r"\(\mathrm{PbO_2}\)"),
  ["A"],
  p(r"(i) \(\mathrm{Na_2O_2 + H_2O \rightarrow NaOH + H_2O_2}\)",
    r"(ii) \(\mathrm{Li_2O + H_2O \rightarrow 2LiOH}\)",
    r"(iii) \(\mathrm{MgO + H_2O \rightarrow Mg(OH)_2}\)",
    r"(iv) \(\mathrm{KO_3 + H_2O \rightarrow KOH + O_2}\)"))

q(2, "The d- and f-Block Elements",
  p(r"The addition of dilute NaOH to \(\mathrm{Cr^{3+}}\) salt solution will give :"),
  opts(r"a solution of \(\mathrm{[Cr(OH)_4]^-}\)", r"precipitate of \(\mathrm{[Cr(OH)_6]^{3-}}\)",
       r"precipitate of \(\mathrm{Cr_2O_3(H_2O)_n}\)", r"precipitate of \(\mathrm{Cr(OH)_3}\)"),
  ["C"],
  p(r"\(\mathrm{Cr^{3+} \xrightarrow{NaOH} Cr(OH)_3 \downarrow}\) (Green ppt.)"))

q(3, "Classification of Elements and Periodicity in Properties",
  p(r"The correct order of ionic radii for the ions, \(\mathrm{P^{3-}}\), \(\mathrm{S^{2-}}\), \(\mathrm{Ca^{2+}}\), \(\mathrm{K^+}\), \(\mathrm{Cl^-}\) is :"),
  opts(r"\(\mathrm{P^{3-} \gt S^{2-} \gt Cl^- \gt K^+ \gt Ca^{2+}}\)", r"\(\mathrm{P^{3-} \gt S^{2-} \gt Cl^- \gt Ca^{2+} \gt K^+}\)",
       r"\(\mathrm{Cl^- \gt S^{2-} \gt P^{3-} \gt Ca^{2+} \gt K^+}\)", r"\(\mathrm{K^+ \gt Ca^{2+} \gt P^{3-} \gt S^{2-} \gt Cl^-}\)"),
  ["A"],
  p(r"<table><tr><td></td><td>\(\mathrm{P^{3-}}\)</td><td>\(\mathrm{S^{2-}}\)</td><td>\(\mathrm{Cl^-}\)</td><td>\(\mathrm{K^+}\)</td><td>\(\mathrm{Ca^{2+}}\)</td></tr>"
    r"<tr><td>Z</td><td>15</td><td>16</td><td>17</td><td>19</td><td>20</td></tr>"
    r"<tr><td>No. of \(e^-\)</td><td>18</td><td>18</td><td>18</td><td>18</td><td>18</td></tr></table>",
    "For isoelectronic species greater is Z, smaller is radius. So correct order",
    r"\(\mathrm{P^{3-} \gt S^{2-} \gt Cl^- \gt K^+ \gt Ca^{2+}}\)"))

q(4, "The s-Block Elements",
  p("Choose the <strong>correct</strong> statement from the following :"),
  opts("LiF has least negative standard enthalpy of formation among alkali metal fluorides.",
       "The standard enthalpy of formation for alkali metal bromides becomes less negative on descending the group.",
       "The low solubility of CsI in water is due to its high lattice enthalpy.",
       "Among the alkali metal halides, LiF is least soluble in water."),
  ["D"],
  p("(3) CsI has less lattice enthalpy. But due to less hydration enthalpy of \\(\\mathrm{Cs^+}\\) ion it is less soluble.",
    "(4) LiF is least soluble in water."))

at(3)

q(5, "Chemical Bonding and Molecular Structure",
  p("The compound/s which will show significant intermolecular H-bonding is/are :",
    img(5, 3, (165, 155, 660, 318), "three phenols: (a) 2-nitrophenol, with NO2 and OH on adjacent ring carbons; (b) 4-hydroxyacetanilide, a benzene ring with OH on one side and NH-CO-CH3 on the opposite (para) carbon; (c) 2,6-di-tert-butyl-4-methylphenol, a ring with OH flanked by two tert-butyl groups and a CH3 opposite the OH", level=215)),
  opts("(a), (b) and (c)", "(b) only", "(c) only", "(a) and (b) only"),
  ["B"],
  p("(a) Shows intra molecular H-bonding.",
    "(b) Shows significant intermolecular H-bonding.",
    "(c) It do not show intermolecular H-bonding due to steric hindrance."))

q(6, "Environmental Chemistry",
  p("In stratosphere most of the ozone formation is assisted by :"),
  opts(r"\(\gamma\)-rays", "cosmic rays", "visible radiations", "ultraviolet radiation"),
  ["D"],
  p(r"Ozone in the stratosphere is a product of UV radiations acting on dioxygen (\(\mathrm{O_2}\)) molecules.",
    r"\(\mathrm{O_2(g) \xrightarrow{UV} O(g) + O(g)}\)",
    r"\(\mathrm{O(g) + O_2(g) \overset{UV}{\rightleftharpoons} O_3(g)}\)"))

q(7, "Amines",
  p("The correct structures of A and B formed in the following reactions are :",
    img(7, 3, (170, 1022, 650, 1165), "4-nitrophenol (benzene ring with OH at the top and NO2 at the bottom) treated with H2/Pd in C2H5OH gives A; A treated with acetic anhydride (1.0 eq.) gives B, the major product", level=215)),
  opts(img(7, 4, (232, 170, 505, 320), "option 1: A is 4-aminophenol; B is a ring bearing OH, a COCH3 (acetyl) group next to it and NO2, that is, a ring-acetylated nitrophenol", level=215),
       img(7, 4, (662, 120, 940, 320), "option 2: A is 4-aminophenol; B is 4-aminophenyl acetate (the OH acetylated to O-CO-CH3, NH2 unchanged)", level=215),
       img(7, 4, (232, 322, 570, 548), "option 3: A is 4-aminophenyl acetate (O-CO-CH3 at the top, NH2 at the bottom); B is the compound with both groups acetylated, O-CO-CH3 at the top and NH-CO-CH3 at the bottom", level=215),
       img(7, 4, (662, 368, 950, 545), "option 4: A is 4-aminophenol; B is 4-hydroxyacetanilide (OH unchanged, NH-CO-CH3 at the para position)", level=215)),
  ["D"],
  p(img(7, 4, (170, 580, 760, 768), "4-nitrophenol with H2/Pd in C2H5OH gives 4-aminophenol; with acetic anhydride (CH3-CO-O-CO-CH3) this gives 4-hydroxyacetanilide (OH retained, NH2 converted to NH-CO-CH3)", level=215)))

at(4)

q(8, "Surface Chemistry",
  p("Lyophilic sols are more stable than lyophobic sols because,"),
  opts("the colloidal particles have no charge.", "the colloidal particles have positive charge.",
       "the colloidal particles are solvated.",
       "there is a strong electrostatic repulsion between the negatively charged colloidal particles."),
  ["C"],
  p("Lyophilic sols are quite stable and cannot be easily coagulated. Lyophobic sols need stabilising agents for their preservation.",
    "<table><tr><td><strong>Property</strong></td><td><strong>Lyophilic colloids</strong></td><td><strong>Lyophobic colloids</strong></td></tr>"
    "<tr><td>Stability</td><td>These are very stable</td><td>These are unstable and require traces of stabilizers</td></tr></table>"))

at(5)

q(9, "Haloalkanes and Haloarenes",
  p(r"The major product of the following reaction, if it occurs by \(\mathrm{S_N2}\) mechanism is :",
    img(9, 5, (170, 180, 500, 285), "phenol plus 1-bromo-3-methylbut-2-ene, (CH3)2C=CH-CH2-Br, with K2CO3 in acetone", level=215)),
  opts(img(9, 5, (200, 285, 415, 370), "option 1: phenyl ether Ph-O-CH2-CH=C(CH3)2", level=215),
       img(9, 5, (630, 285, 845, 365), "option 2: (CH3)2C=CH-CH2-O-Ph, drawn from the other side", level=215),
       img(9, 5, (200, 430, 390, 515), "option 3: Ph-O-C(CH3)2-CH=CH2, a phenyl ether of a tertiary allylic carbon", level=215),
       img(9, 5, (630, 372, 845, 510), "option 4: a molecule with two phenoxy groups: Ph-O-CH2-CH2-C(CH3)2-O-Ph", level=215)),
  ["A"],
  p(img(9, 5, (170, 538, 810, 640), "Ph-OH attacks the CH2-Br carbon of (CH3)2C=CH-CH2-Br in an SN2 step, giving (CH3)2C=CH-CH2-O-Ph", level=215)))

q(10, "Biomolecules",
  p("Which one of the following tests used for the identification of functional groups in organic compounds does <strong>not</strong> use copper reagent ?"),
  opts("Seliwanoff's test", "Biuret test for peptide bond", "Barfoed's Test", "Benedict's test"),
  ["A"],
  p("<strong>Seliwanoff Test :</strong> This test is used to detect the presence of ketohexose rather than aldohexose.",
    "<strong>Reagent :</strong> Resorcinol + conc. HCl.",
    r"<strong>Barfoed Test :</strong> It is used to detect monosaccharide by reduction of Cu(II) into Copper (I).",
    "Fehling Solution : It is used to detect aldehyde rather than ketone by reduction of Cu(II) into Cu(I).",
    "<strong>Biuret Test :</strong> Used to detect presence of peptide bond. Protein by reduction of Cu(II) into Cu(I)."))

q(11, "Haloalkanes and Haloarenes",
  p("The major product (A) formed in the reaction given below is :",
    img(11, 5, (170, 1045, 700, 1150), "2-phenylbutyl bromide, CH3-CH2-CH(C6H5)-CH2-Br (phenyl ring on the middle carbon), plus CH3O- in CH3OH gives A, the major product", level=215)),
  opts(img(11, 6, (200, 135, 380, 235), "option 1: CH3-CH2-C(=CH2)-C6H5, 2-phenylbut-1-ene", level=215),
       img(11, 6, (635, 130, 850, 275), "option 2: CH3-CH2-CH(CH2-Br) attached to a benzene ring bearing OCH3 at the para position", level=215),
       img(11, 6, (200, 280, 450, 380), "option 3: CH3-CH2-CH(CH2-OCH3)-C6H5, the methyl ether", level=215),
       img(11, 6, (635, 280, 860, 380), "option 4: CH3-CH2-CH(CH2-OH)-C6H5, the alcohol", level=215)),
  ["A"],
  p(img(11, 6, (170, 400, 745, 535), "CH3-CH2-CH(C6H5)-CH2-Br with CH3O- in CH3OH gives, as the major product, the alkene CH3-CH2-C(C6H5)=CH2", level=215)))

at(6)

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following is the major product of the given reaction ?",
    img(12, 6, (170, 605, 780, 735), "a tetralone: a benzene ring bearing NC (cyano) fused to a six-membered ring that has a C=O with a CH3 on the carbon next to it and a CH3 on the carbon on the other side of the carbonyl; reagents (i) 2 CH3MgBr, (ii) H3O+, (iii) H2SO4, heat", level=215)),
  opts(img(12, 6, (200, 735, 460, 856), "option 1: the cyano-substituted ring system with C=C between the top carbon (bearing CH3) and the next carbon (bearing CH3), and a CH(CH3) at the bottom right; NC unchanged", level=215),
       img(12, 6, (640, 735, 870, 856), "option 2: the cyano-substituted ring system with a CH(CH3) at the top, C=C between the two right-hand carbons each bearing a CH3 (CH3 and CH3), and CH2 at the bottom; NC unchanged", level=215),
       img(12, 6, (200, 857, 462, 985), "option 3: the ring system with a CH3-CO (acetyl) group in place of the NC group and a tetrasubstituted C=C in the second ring bearing three CH3 groups", level=215),
       img(12, 6, (630, 857, 880, 985), "option 4: the acetyl-substituted ring system as in option 3 with the double bond drawn in the other position", level=215)),
  ["C"],
  p(img(12, 6, (170, 1004, 1070, 1110), "the cyano ketone with 2 CH3MgBr then H3O+ gives the methyl ketone (CN converted to COCH3) and a tertiary alcohol with CH3 at the former C=O carbon; H2SO4 with heat dehydrates this to the alkene, giving the acetyl-substituted ring system with three CH3 groups on the double bond", level=215)))

q(13, "General Principles and Processes of Isolation of Elements",
  p("Match List-I with List-II :",
    "<strong>List-I (Name of ore/mineral)</strong>", "(a) Calamine", "(b) Malachite", "(c) Siderite", "(d) Sphalerite",
    "<strong>List-II (Chemical formula)</strong>", r"(i) \(\mathrm{ZnS}\)", r"(ii) \(\mathrm{FeCO_3}\)", r"(iii) \(\mathrm{ZnCO_3}\)", r"(iv) \(\mathrm{CuCO_3.Cu(OH)_2}\)",
    "Choose the most <strong>appropriate</strong> answer from the options given below :"),
  opts("(a) - (iv), (b) - (iii), (c) - (i), (d) - (ii)", "(a) - (iii), (b) - (ii), (c) - (iv), (d) - (i)",
       "(a) - (iii), (b) - (iv), (c) - (i), (d) - (ii)", "(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)"),
  ["D"],
  p(r"(i) Calamine : \(\mathrm{ZnCO_3}\)", r"(ii) Siderite : \(\mathrm{FeCO_3}\)",
    r"(iii) Malachite : \(\mathrm{CuCO_3.Cu(OH)_2}\)", r"(iv) Sphalerite : \(\mathrm{ZnS}\)"),
  note="The source prints \"List-I\" as the heading of both columns; the second is List-II.")

at(7)

q(14, "Chemistry in Everyday Life",
  p("Which one of the following chemicals is responsible for the production of HCl in the stomach leading to irritation and pain ?"),
  opts(img(14, 7, (200, 640, 380, 740), "option 1: 2-phenylethylamine, a benzene ring joined to a CH2-CH2-NH2 chain (the amino group is printed as NN2 in the source)", level=215),
       img(14, 7, (630, 672, 835, 740), "option 2: histamine, an imidazole ring (with NH and N) joined to a CH2-CH2-NH2 chain (the amino group is printed as NN2 in the source)", level=215),
       img(14, 7, (200, 745, 460, 860), "option 3: serotonin, a 5-hydroxyindoline ring system with a CH2-CH2-NH2 chain (the amino group is printed as NN2 in the source)", level=215),
       img(14, 7, (630, 780, 810, 870), "option 4: saccharin, a benzene ring fused to a five-membered ring containing CO-NH-SO2", level=215)),
  ["B"],
  p(img(14, 7, (265, 895, 465, 960), "histamine, an imidazole ring joined to a CH2-CH2-NH2 chain", level=215),
    "Histamine is responsible for acidity in stomach and stomach disorder."),
  note="The amino group of options 1 to 3 and of the solution's structure is printed as NN2 in the source's figure; it is NH2.")

q(15, "The p-Block Elements",
  p("Which one of the following is formed (mainly) when red phosphorus is heated in a sealed tube at 803 K?"),
  opts(r"\(\alpha\)-Black phosphorus", "White phosphorus", "Yellow phosphorus", r"\(\beta\)-Black phosphorus"),
  ["A"],
  p(r"When red phosphorous is heated in a sealed tube at 800 K, then \(\alpha\)-black phosphorous is formed."))

q(16, "Biomolecules",
  p("Hydrolysis of sucrose gives :"),
  opts(r"\(\alpha\)-D-(+)-Glucose and \(\alpha\)-D-(\(-\))-Fructose", r"\(\alpha\)-D-(+)-Glucose and \(\beta\)-D-(\(-\))-Fructose",
       r"\(\alpha\)-D-(\(-\))-Glucose and \(\beta\)-D-(\(-\))-Fructose", r"\(\alpha\)-D-(\(-\))-Glucose and \(\alpha\)-D-(+)-Fructose"),
  ["B"],
  p(r"Sucrose is a disaccharide of \(\alpha\)-Glucose and \(\beta\)-Fructose. So on hydrolysis we obtain \(\alpha\)-Glucose and \(\beta\)-Fructose."))

at(8)

q(17, "The d- and f-Block Elements",
  p("Potassium permanganate on heating at 513 K gives a product which is :"),
  opts("paramagnetic and colourless", "diamagnetic and colourless", "diamagnetic and green", "paramagnetic and green"),
  ["D"],
  p(r"\(\mathrm{2KMnO_4 \longrightarrow K_2\overset{+6}{Mn}O_4 + \overset{+4}{Mn}O_2(s) + O_2}\)",
    r"\(\mathrm{KMnO_4}\) is purple (diamagnetic); \(\mathrm{K_2MnO_4}\) is green (paramagnetic)."))

q(18, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following reactions will <strong>not</strong> yield propionic acid ?"),
  opts(r"\(\mathrm{CH_3CH_2CH_2Br + Mg, CO_2}\) dry ether/\(\mathrm{H_3O^+}\)",
       r"\(\mathrm{CH_3CH_2CH_3 + KMnO_4}\)(Heat), \(\mathrm{OH^-}\) / \(\mathrm{H_3O^+}\)",
       r"\(\mathrm{CH_3CH_2COCH_3 + OH^-}\)/ \(\mathrm{H_3O^+}\)",
       r"\(\mathrm{CH_3CH_2COOH + OI^-}\)/ \(\mathrm{H_3O^+}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3CH_2CH_2Br \xrightarrow{Mg} CH_3CH_2CH_2MgBr \xrightarrow{CO_2/H_3O^+} CH_3CH_2CH_2COOH}\) (Butanoic acid)"))

q(19, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> Ethyl pent-4-yn-oate on reaction with \(\mathrm{CH_3MgBr}\) gives a \(3^\circ\)-alcohol.",
    r"<strong>Statement II :</strong> In this reaction one mole of ethyl pent-4-yn-oate utilizes two moles of \(\mathrm{CH_3MgBr}\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true"),
  ["B"],
  p(r"\(\mathrm{HC{\equiv}C-CH_2-CH_2-COOEt}\) utilizes 3 moles of \(\mathrm{CH_3MgBr}\). One mole for acidic H of alkyne and 2 moles for ester group."))

q(20, "The p-Block Elements",
  p("Which one of the following is used to remove most of plutonium from spent nuclear fuel ?"),
  opts(r"\(\mathrm{BrO_3}\)", r"\(\mathrm{I_2O_5}\)", r"\(\mathrm{ClF_3}\)", r"\(\mathrm{O_2F_2}\)"),
  ["D"],
  p(r"\(\mathrm{O_2F_2}\) oxidise plutonium to \(\mathrm{PuF_6}\) and the reaction is used to removing plutonium as \(\mathrm{PuF_6}\) from spent nuclear fuel."))

at(9)

N = "Section B. The source numbers Section B questions 1 to 10 again (its Section A also has 1 to 20); they are numbered 21 to 30 here."

q(21, "Structure of Atom",
  p(r"The number of photons emitted by a monochromatic (single frequency) infrared range finder of power 1 mW and wavelength of 1000 nm, in 0.1 second is \(x \times 10^{13}\). The value of x is __________. (Nearest integer) (\(h = 6.63 \times 10^{-34}\) Js, \(c = 3.00 \times 10^8\) ms\(^{-1}\))"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"Energy emitted in 0.1 sec \(= 0.1\ \text{sec} \times 10^{-3}\ \dfrac{\text{J}}{\text{s}} = 10^{-4}\) J",
    r"If \(n\) photons of \(\lambda = 1000\) nm are emitted, then \(10^{-4} = n\dfrac{hc}{\lambda}\)",
    r"\(\Rightarrow 10^{-4} = \dfrac{n \times 6.63 \times 10^{-34} \times 3 \times 10^8}{1000 \times 10^{-9}}\)",
    r"\(\Rightarrow n = 5.02 \times 10^{14} = 50.2 \times 10^{13}\)",
    r"\(\Rightarrow\) 50 (nearest integer)"),
  note=N)

q(22, "States of Matter",
  p(r"Two flasks I and II shown below are connected by a valve of negligible volume.",
    img(22, 9, (170, 640, 380, 735), "two flasks joined by a valve: flask I holds 2.8 g of N2 (printed M2) at 300 K in 1 L, flask II holds 0.2 g N2 at 60 K in 2 L", level=215),
    r"When the valve is opened, the final pressure of the system in bar is \(x \times 10^{-2}\). The value of x is ________. (Integer answer)",
    r"[Assume : Ideal gas; 1 bar = \(10^5\) Pa; Molar mass of \(\mathrm{N_2}\) = 28.0 g mol\(^{-1}\); R = 8.31 J mol\(^{-1}\) K\(^{-1}\)]"),
  [],
  {"value": 84, "tolerance": 0},
  p(r"Applying \((n_I + n_{II})_{\text{initial}} = (n_I + n_{II})_{\text{final}}\)",
    r"\(\Rightarrow\) Assuming the system attains a final temperature of T (such that \(60 \lt T \lt 300\))",
    r"\(\Rightarrow\) {|Heat lost by \(\mathrm{N_2}\) of container (I)| = |Heat gained by \(\mathrm{N_2}\) of container II|}",
    r"\(\Rightarrow n_I C_m(300 - T) = n_{II} C_m(T - 60)\)",
    r"\(\Rightarrow \left(\dfrac{2.8}{28}\right)(300 - T) = \dfrac{0.2}{28}(T - 60)\)",
    r"\(\Rightarrow 14(300 - T) = T - 60\)",
    r"\(\Rightarrow \dfrac{(14 \times 300 + 60)}{15} = T\)",
    r"\(\Rightarrow T = 284\) K (final temperature)",
    r"\(\Rightarrow\) If the final pressure = P",
    r"\(\Rightarrow (n_I + n_{II})_{\text{final}} = \dfrac{3.0}{28}\)",
    r"\(\Rightarrow \dfrac{P}{RT}(V_I + V_{II}) = \dfrac{3.0\ \text{gm}}{28\ \text{gm/mol}}\)",
    r"\(P = \dfrac{3}{28}\text{mol} \times 8.31\dfrac{\text{J}}{\text{mol-K}} \times \dfrac{284\ \text{K}}{3 \times 10^{-3}\ \text{m}^3} \times 10^5\dfrac{\text{bar}}{\text{Pa}}\)",
    r"\(\Rightarrow 0.84287\) bar \(\Rightarrow 84.28 \times 10^{-2}\) bar \(\Rightarrow 84\)"),
  note=N + " The question prints \"connected by a value\" and \"When the value, the final pressure\" (valve; the Hindi text says \"on opening the valve\"), and the figure labels flask I as \"2.8g M2\" (N2). The solution prints \"(30 - T)\" where 300 - T is meant. Typed corrected.")

at(10)

q(23, "Chemical Bonding and Molecular Structure",
  p(r"The number of species having non-pyramidal shape among the following is ________.",
    r"(A) \(\mathrm{SO_3}\) &nbsp; (B) \(\mathrm{NO_3^-}\) &nbsp; (C) \(\mathrm{PCl_3}\) &nbsp; (D) \(\mathrm{CO_3^{2-}}\)"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(23, 10, (170, 455, 700, 565), "structures with their shapes: SO3 trigonal planar, NO3- trigonal planar, CO3 2- trigonal planar, and PCl3 pyramidal (phosphorus with a lone pair and three Cl atoms)", level=215),
    r"Hence non-pyramidal species are \(\mathrm{SO_3}\), \(\mathrm{NO_3^-}\) and \(\mathrm{CO_3^{2-}}\)."),
  note=N)

q(24, "Chemical Kinetics",
  p(r"The first order rate constant for the decomposition of \(\mathrm{CaCO_3}\) at 700 K is \(6.36 \times 10^{-3}\ \mathrm{s^{-1}}\) and activation energy is 209 kJ mol\(^{-1}\). Its rate constant (in \(\mathrm{s^{-1}}\)) at 600 K is \(x \times 10^{-6}\). The value of x is _____. (Nearest integer)",
    r"[Given R = 8.31 J K\(^{-1}\) mol\(^{-1}\); \(\log 6.36 \times 10^{-3} = -2.19\), \(10^{-4.79} = 1.62 \times 10^{-5}\)]"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(K_{700} = 6.36 \times 10^{-3}\ \mathrm{s^{-1}}\); \(K_{600} = x \times 10^{-6}\ \mathrm{s^{-1}}\); \(E_a = 209\) kJ/mol",
    "Applying",
    r"\(\log\left(\dfrac{K_{T_2}}{K_{T_1}}\right) = \dfrac{-E_a}{2.303R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)\)",
    r"\(\log\left(\dfrac{K_{700}}{K_{600}}\right) = \dfrac{-E_a}{2.303R}\left(\dfrac{1}{700} - \dfrac{1}{600}\right)\)",
    r"\(\log\left(\dfrac{6.36 \times 10^{-3}}{K_{600}}\right) = \dfrac{+209 \times 1000}{2.303 \times 8.31}\left(\dfrac{100}{700 \times 600}\right)\)",
    r"\(\log(6.36 \times 10^{-3}) - \log K_{600} = 2.6\)",
    r"\(\Rightarrow \log K_{600} = -2.19 - 2.6 = -4.79\)",
    r"\(\Rightarrow K_{600} = 10^{-4.79} = 1.62 \times 10^{-5} = 16.2 \times 10^{-6} = x \times 10^{-6}\)",
    r"\(\Rightarrow x = 16\)"),
  note=N + " The question prints \"composition\" for decomposition; typed corrected.")

at(11)

q(25, "Some Basic Concepts of Chemistry",
  p(r"100 g of propane is completely reacted with 1000 g of oxygen. The mole fraction of carbon dioxide in the resulting mixture is \(x \times 10^{-2}\). The value of x is _____. (Integer answer)"),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(\mathrm{C_3H_{8(g)} + 5O_{2(g)} \longrightarrow 3CO_{2(g)} + 4H_2O_{(\ell)}}\)",
    r"t = 0: 2.27 mole, 31.25 mol",
    r"t = \(\infty\): 0, 19.9 mol, 6.81 mol, 9.08 mol",
    "mole fraction of \\(\\mathrm{CO_2}\\) in the final reaction mixture (heterogenous)",
    r"\(X_{CO_2} = \dfrac{6.81}{19.9 + 6.81 - 9.08} = 0.1902 = 19.02 \times 10^{-2} \Rightarrow 19\)"),
  note=N + " In the solution the denominator is printed as 19.9 + 6.81 - 9.08, which does not give 0.1902; the value 0.1902 corresponds to 19.9 + 6.81 + 9.08 (water counted as gas). The answer 19 is unchanged.")

q(26, "Electrochemistry",
  p(r"The resistance of conductivity cell with cell constant 1.14 cm\(^{-1}\), containing 0.001 M KCl at 298 K is 1500 \(\Omega\). The molar conductivity of 0.001 M KCl solution at 298 K in S cm\(^2\) mol\(^{-1}\) is ________. (Integer answer)"),
  [],
  {"value": 760, "tolerance": 0},
  p(r"\(K = \dfrac{1}{R} \times \dfrac{\ell}{A} = \left(\dfrac{1}{1500}\right) \times 1.14\ \mathrm{S\,cm^{-1}}\)",
    r"\(\Rightarrow \wedge_m = 1000 \times \dfrac{\left(\dfrac{1.14}{1500}\right)}{0.001}\ \mathrm{S\,cm^2\,mol^{-1}} = 760\ \mathrm{S\,cm^2\,mol^{-1}} \Rightarrow 760\)"),
  note=N)

q(27, "Equilibrium",
  p(r"When 5.1 g of solid \(\mathrm{NH_4HS}\) is introduced into a two litre evacuated flask at \(27^\circ\)C, 20% of the solid decomposes into gaseous ammonia and hydrogen sulphide. The \(K_p\) for the reaction at \(27^\circ\)C is \(x \times 10^{-2}\). The value of x is _______. (Integer answer)",
    r"[Given R = 0.082 L atm K\(^{-1}\) mol\(^{-1}\)]"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Moles of \(\mathrm{NH_4HS}\) initially taken \(= \dfrac{5.1\ \text{g}}{51\ \text{g/mol}} = 0.1\) mol",
    r"volume of vessel = 2 \(\ell\)",
    r"\(\mathrm{NH_4HS_{(s)} \rightleftharpoons NH_{3(g)} + H_2S_{(g)}}\)",
    r"t = 0: 0.1 mol",
    r"t = \(\infty\): 0.1 (1 \(-\) 0.2), \(0.1 \times 0.2\), \(0.1 \times 0.2\)",
    r"\(\Rightarrow\) partial pressure of each component",
    r"\(P = \dfrac{nRT}{V} = \dfrac{0.1 \times 0.2 \times 0.082 \times 300}{2} = 0.246\) atm",
    r"\(\Rightarrow k_P = P_{NH_3} \times P_{H_2S} = (0.246)^2 = 0.060516 = 6.05 \times 10^{-2} \Rightarrow 6\)"),
  note=N)

at(12)

q(28, "Coordination Compounds",
  p(r"The number of optical isomers possible for \(\mathrm{[Cr(C_2O_4)_3]^{3-}}\) is _______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"The number of optical isomers for \(\mathrm{[Cr(C_2O_4)_3]^{3-}}\) is two.",
    img(28, 12, (240, 225, 640, 425), "the two optical isomers of [Cr(ox)3]3-, drawn as mirror images separated by a dotted mirror line, each with Cr3+ at the centre and three oxalate (ox) ligands", level=215)),
  note=N)

q(29, "Solutions",
  p(r"40 g of glucose (Molar mass = 180) is mixed with 200 mL of water. The freezing point of solution is ____ K. (Nearest integer)",
    r"[Given : \(K_f = 1.86\) K kg mol\(^{-1}\); Density of water = 1.00 g cm\(^{-3}\); Freezing point of water = 273.15 K]"),
  [],
  {"value": 271, "tolerance": 0},
  p(r"Molality \(= \dfrac{\left(\dfrac{40}{180}\right)\text{mol}}{0.2\ \text{Kg}} = \left(\dfrac{10}{9}\right)\) molal",
    r"\(\Rightarrow \Delta T_f = T_f - T_f' = 1.86 \times \dfrac{10}{9}\)",
    r"\(\Rightarrow T_f' = 273.15 - 1.86 \times \dfrac{10}{9} = 271.08\) K \(\approx 271\) K (nearest-integer)"),
  note=N)

q(30, "Thermodynamics",
  p(r"Data given for the following reaction is as follows :",
    r"\(\mathrm{FeO_{(s)} + C_{(graphite)} \longrightarrow Fe_{(s)} + CO_{(g)}}\)",
    r"<table><tr><td>Substance</td><td>\(\Delta_f H^\circ\) (kJ mol\(^{-1}\))</td><td>\(\Delta S^\circ\) (J mol\(^{-1}\) K\(^{-1}\))</td></tr>"
    r"<tr><td>\(\mathrm{FeO_{(s)}}\)</td><td>\(-266.3\)</td><td>57.49</td></tr>"
    r"<tr><td>\(\mathrm{C_{(graphite)}}\)</td><td>0</td><td>5.74</td></tr>"
    r"<tr><td>\(\mathrm{Fe_{(s)}}\)</td><td>0</td><td>27.28</td></tr>"
    r"<tr><td>\(\mathrm{CO_{(g)}}\)</td><td>\(-110.5\)</td><td>197.6</td></tr></table>",
    "The minimum temperature in K at which the reaction becomes spontaneous is _______. (Integer answer)"),
  [],
  {"value": 964, "tolerance": 0},
  p(r"\(T_{min} = \left(\dfrac{\Delta^\circ H}{\Delta^\circ S}\right)\)",
    r"\(\Delta^\circ H_{rxn} = [\Delta_f^0 H(Fe) + \Delta_f^0 H(CO)] - [\Delta_f^0 H(FeO) + \Delta_f^0 H(C_{(graphite)})] = [0 - 110.5] - [-266.3 + 0] = 155.8\) kJ/mol",
    r"\(\Delta^\circ S_{rxn} = [\Delta^\circ S(Fe) + \Delta^\circ S(CO)] - [\Delta^\circ S(FeO) + \Delta^\circ S(C_{(graphite)})] = [27.28 + 197.6] - [57.49 + 5.74] = 161.65\) J/mol-K",
    r"\(T_{min} = \dfrac{155.8 \times 10^3\ \text{J/mol}}{161.65\ \text{J/mol-K}} = 963.8\) K \(\approx 964\) K (nearest integer)"),
  note=N + " The source's first line for the enthalpy change stops at a trailing minus sign (the FeO and C terms are missing); written out in full.")

paper.save()
