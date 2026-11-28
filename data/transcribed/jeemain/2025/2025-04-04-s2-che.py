"""4 Apr 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I (Separation of)</th><th colspan='2'>List-II (Separation Technique)</th></tr>"
    r"<tr><td>(A)</td><td>Aniline from aniline-water mixture</td><td>(I)</td><td>Simple distillation</td></tr>"
    r"<tr><td>(B)</td><td>Glycerol from spent-lye in soap industry</td><td>(II)</td><td>Fractional distillation</td></tr>"
    r"<tr><td>(C)</td><td>Different fractions of crude oil in petroleum industry</td><td>(III)</td><td>Distillation at reduced pressure</td></tr>"
    r"<tr><td>(D)</td><td>Chloroform-Aniline mixture</td><td>(IV)</td><td>Steam distillation</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)"),
  ["B"],
  p("(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
    r"<table><tr><td>(A)</td><td>Aniline from aniline-water mixture</td><td>\(\rightarrow\)</td><td>Steam distillation</td></tr>"
    r"<tr><td>(B)</td><td>Glycerol from spent-lye in soap industry</td><td>\(\rightarrow\)</td><td>Distillation at reduced pressure</td></tr>"
    r"<tr><td>(C)</td><td>Different fractions of crude oil in petroleum industry</td><td>\(\rightarrow\)</td><td>Fractional distillation</td></tr>"
    r"<tr><td>(D)</td><td>Chloroform-Aniline mixture</td><td>\(\rightarrow\)</td><td>Simple distillation</td></tr></table>"))

q(52, "Solutions",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> Molal depression constant \(K_f\) is given by \(\frac{M_1 R T_f}{\Delta S_{fus}}\), where symbols have their usual meaning.",
    r"<strong>Statement (II) :</strong> \(K_f\) for benzene is less than the \(K_f\) for water.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement I and Statement II are incorrect", "Both Statement I and Statement II are correct",
       "Statement I is incorrect but Statement II is correct", "Statement I is correct but Statement II is incorrect"),
  ["D"], None)

q(53, "Alcohols, Phenols and Ethers",
  p(r"A toxic compound “A” when reacted with NaCN in aqueous acidic medium yields an edible cooking component and food preservative “B”. “B” is converted to “C” by diborane and can be used as an additive to petrol to reduce emission. “C” upon reaction with oleum at 140ºC yields an inhalable anesthetic “D”. Identify “A”, “B”, “C” &amp; “D”, respectively:"),
  opts("Ethanol; acetonitrile; ethylamine; ethylene", "Acetaldehyde; 2-hydroxypropanoic acid; propanoic acid; dipropyl ether",
       "Methanol; formaldehyde; methyl chloride; chloroform", "Methanol; acetic acid; ethanol; diethyl ether"),
  ["D"],
  p(img(53, 2, (170, 1085, 600, 1235), "methanol (A) with NaCN and H+ gives CH3CN, H+/H2O gives acetic acid (B), B2H6/THF gives ethanol (C), H2SO4 at 140 C gives diethyl ether (D)")))

q(54, "Coordination Compounds",
  p(r"The correct order of \(\mathrm{[FeF_6]^{3-}}\), \(\mathrm{[CoF_6]^{3-}}\), \(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\) complex species based on the number of unpaired electrons present is :"),
  opts(r"\(\mathrm{[Ni(CN)_4]^{2-} \gt [FeF_6]^{3-} \gt [CoF_6]^{3-} \gt [Ni(CO)_4]}\)",
       r"\(\mathrm{[FeF_6]^{3-} \gt [CoF_6]^{3-} \gt [Ni(CN)_4]^{2-} = [Ni(CO)_4]}\)",
       r"\(\mathrm{[CoF_6]^{3-} \gt [FeF_6]^{3-} \gt [Ni(CO)_4] \gt [Ni(CN)_4]^{2-}}\)",
       r"\(\mathrm{[FeF_6]^{3-} \gt [CoF_6]^{3-} \gt [Ni(CN)_4]^{2-} \gt [Ni(CO)_4]}\)"),
  ["B"], None)

at(3)

q(55, "Haloalkanes and Haloarenes",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> Alcohols are formed when alkyl chlorides are treated with aqueous potassium hydroxide by elimination reaction.",
    r"<strong>Statement II :</strong> In alcoholic potassium hydroxide, alkyl chlorides form alkenes by abstracting the hydrogen from the \(\beta\)-carbon.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement I is incorrect but Statement II is correct", "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are incorrect", "Both Statement I and Statement II are correct"),
  ["B"],
  p(r"\(\mathrm{RCl \xrightarrow{aq.KOH} ROH}\) (S<sub>N</sub> reaction)",
    r"\(\mathrm{RCl \xrightarrow{alc.KOH} alkene}\) (elimination)"),
  status="NEEDS_REVIEW",
  note="The printed key is option 2 (Statement I correct, Statement II incorrect), but the printed solution says aq. KOH gives ROH by substitution and alc. KOH gives the alkene by elimination, which makes Statement I incorrect and Statement II correct (option 1).")

q(56, "Structure of Atom",
  p(r"Consider the ground state of chromium atom (Z = 24). How many electrons are with Azimuthal quantum number \(l = 1\) and \(l = 2\) respectively ?"),
  opts("12 and 4", "16 and 4", "16 and 5", "12 and 5"),
  ["D"], None)

q(57, "Thermodynamics",
  p("Consider the given data :",
    r"(a) \(\mathrm{HCl(g) + 10H_2O(l) \rightarrow HCl.10H_2O}\) &nbsp;&nbsp; \(\Delta H = -69.01\) kJ mol<sup>−1</sup>",
    r"(b) \(\mathrm{HCl(g) + 40H_2O(l) \rightarrow HCl.40H_2O}\) &nbsp;&nbsp; \(\Delta H = -72.79\) kJ mol<sup>−1</sup>",
    "Choose the correct statement :"),
  opts("The heat of solution depends on the amount of solvent.",
       r"The heat of solution of HCl (\(\mathrm{HCl.10H_2O}\) to \(\mathrm{HCl.40H_2O}\)) is 3.78 kJ mol<sup>−1</sup>.",
       "Dissolution of gas in water is an endothermic process.",
       "The heat of formation of HCl solution of represented by both (a) and (b)."),
  ["A"], None)

q(58, "Hydrocarbons",
  p("Consider the following molecule (X).",
    "The structure of X is",
    img(58, 3, (350, 835, 505, 992), "molecule X: a tricyclic hydrocarbon with a cyclopentene ring, a six-membered ring carrying a C=C, and a five-membered ring with a C=C at its junction carbon"),
    "The major product formed when the given molecule (X) is treated with HBr (1 eq) is :"),
  opts(img(58, 3, (190, 1015, 380, 1195), "HBr added across the double bond of the cyclopentene ring, Br and H on the carbon of that ring"),
       img(58, 3, (632, 1045, 825, 1195), "Br on the ring-junction carbon next to the lower five-membered ring; both C=C of the other rings kept"),
       img(58, 3, (205, 1200, 430, 1362), "Br and H on a carbon of the six-membered ring"),
       img(58, 3, (635, 1215, 860, 1362), "Br and H on the carbon of the cyclopentane ring next to the ring junction")),
  ["B"],
  p(img(58, 4, (170, 150, 615, 470), "protonation of the trisubstituted C=C of X gives a tertiary carbocation at the ring-junction carbon, and Br- attacks it to give the tertiary bromide")))

at(4)

q(59, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is :",
    img(59, 4, (170, 520, 570, 595), "HC≡C-CH2-CH(OH)-CH2-CH=CH2")),
  opts("Hept-6-en-1-yn-4-ol", "Hept-1-en-6-yn-4-ol", "4-hydroxyhept-1-en-6-yne", "4-hydroxyhept-6-en-1-yne"),
  ["B"],
  p(r"\(\mathrm{\overset{7}{HC}{\equiv}\overset{6}{C}{-}\overset{5}{CH_2}{-}\overset{4}{CH}(OH){-}\overset{3}{CH_2}{-}\overset{2}{CH}{=}\overset{1}{CH_2}}\)",
    "Hept-1-en-6-yn-4-ol"))

q(60, "Chemical Bonding and Molecular Structure",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> For \(\mathrm{ClF_3}\), all three possible structures may be drawn as follows.",
    img(60, 4, (350, 905, 860, 1120), "three possible structures I, II and III of ClF3 (trigonal bipyramid with Cl at the centre) differing in the positions of the two lone pairs: both equatorial in I, one equatorial and one axial in II, both axial in III"),
    r"<strong>Statement II :</strong> Structure III is most stable, as the orbitals having the lone pairs are axial, where the lp − bp repulsion is minimum.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement I is correct but Statement II is incorrect", "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are incorrect", "Both Statement I and Statement II are correct"),
  ["A"], None)

at(5)

q(61, "Biomolecules",
  p(r"A dipeptide, “x” on complete hydrolysis gives “y” and “z”, “y” on treatment with aq. \(\mathrm{HNO_2}\) produces lactic acid. On the other hand “z” on heating gives the following cyclic molecule.",
    img(61, 5, (488, 180, 705, 378), "cyclic diamide (2,5-diketopiperazine): six-membered ring with two C=O groups, two NH groups and two CH2 groups alternating"),
    "Based on the information given, the dipeptide X is :"),
  opts("valine-glycine", "alanine-alanine", "valine-leucine", "alanine-glycine"),
  ["D"],
  p(img(61, 5, (170, 455, 560, 850), "dipeptide X on hydrolysis gives Y and Z; Y with HNO2 gives lactic acid CH3CH(OH)COOH, so Y is alanine; Z heated gives the cyclic diamide, so Z is glycine NH2CH2COOH")))

q(62, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> The first ionisation enthalpy of group 14 elements is higher than the corresponding elements of group 13.",
    r"<strong>Statement II :</strong> Melting points and boiling points of group 13 elements are in general much higher than those of corresponding elements of group 14.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement I is incorrect but Statement II is correct", "Both Statement I and Statement II are incorrect",
       "Both Statement I and Statement II are correct", "Statement I is correct but Statement II is incorrect"),
  ["D"], None)

q(63, "Coordination Compounds",
  p(r"'X' is the number of electrons in \(t_{2g}\) orbitals of the most stable complex ion among \(\mathrm{[Fe(NH_3)_6]^{3+}}\), \(\mathrm{[FeCl_6]^{3-}}\), \(\mathrm{[Fe(C_2O_4)_3]^{3-}}\) and \(\mathrm{[Fe(H_2O)_6]^{3+}}\). The nature of oxide of vanadium of the type \(\mathrm{V_2O_X}\) is :"),
  opts("Neutral", "Basic", "Acidic", "Amphoteric"),
  ["D"], None)

at(6)

q(64, "Chemical Kinetics",
  p(r"Consider the following plots of log of rate constant k (log k) vs \(\frac{1}{T}\) for three different reactions. The correct order of activation energies of these reactions is :",
    img(64, 6, (450, 205, 740, 432), "graph of log k against 1/T with three straight lines: line 1 sloping down moderately, line 2 almost vertical and steepest, line 3 nearly flat")),
  opts(r"\(E_{a_3} \gt E_{a_2} \gt E_{a_1}\)", r"\(E_{a_2} \gt E_{a_1} \gt E_{a_3}\)",
       r"\(E_{a_1} \gt E_{a_3} \gt E_{a_2}\)", r"\(E_{a_1} \gt E_{a_2} \gt E_{a_3}\)"),
  ["B"], None)

q(65, "Chemical Kinetics",
  p(r"Half life of zero order reaction A \(\rightarrow\) product is 1 hour, when initial concentration of reactant is 2.0 mol L<sup>−1</sup>. The time required to decrease concentration of A from 0.50 to 0.25 mol L<sup>−1</sup> is :"),
  opts("4 hour", "60 min", "15 min", "0.5 hour"),
  ["C"], None)

q(66, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In which pairs, the first ion is more stable than the second ?",
    img(66, 6, (170, 640, 1075, 893), "four pairs of ions. (A) cyclohexyl cation bearing OMe versus cyclohexyl cation bearing Me; (B) a carbanion on cyclohexyl attached to 2-nitrophenyl versus a carbocation on cyclohexyl attached to 2-nitrophenyl; (C) cyclohexylmethyl cation versus cyclohex-2-enylmethyl cation; (D) tert-butyl cation versus the cation Me2C+(OMe)")),
  opts("(A) &amp; (C) only", "(A) &amp; (B) only", "(B) &amp; (C) only", "(B) &amp; (D) only"),
  ["B"],
  p(img(66, 6, (170, 945, 500, 1170), "(A) the OMe-substituted cation is stabilised by +M effect and is more stable than the Me-substituted one; (B) the carbanion stabilised by the -M effect of the nitro group is more stable than the carbocation")))

q(67, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct order of basicity for the following molecules is :",
    img(67, 6, (170, 1204, 600, 1355), "three lactams: P is N-methylpiperidin-2-one; Q is N-methyl-5,6-dihydropyridin-2-one with a C=C in the ring next to C=O; R is a bridged bicyclic lactam with N at the bridgehead")),
  opts("Q &gt; P &gt; R", "R &gt; P &gt; Q", "R &gt; Q &gt; P", "P &gt; Q &gt; R"),
  ["C"],
  p(img(67, 7, (170, 130, 540, 262), "P &lt; Q &lt; R in order of basicity")))

at(7)

q(68, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which among the following compounds give yellow solid when reacted with NaOI/NaOH ?",
    r"(A) \(\mathrm{CH_3-CH(OH)-C_2H_5}\)",
    r"(B) \(\mathrm{CH_3-CH_2-CH_2-OH}\)",
    r"(C) \(\mathrm{CH_3-CO-C_2H_5}\)",
    r"(D) \(\mathrm{CH_3-COOH}\)",
    r"(E) \(\mathrm{CH_3-CH_2-CHO}\)"),
  opts("(A), (C) and (D) only", "(A) and (C) only", "(C) and (D) only", "(B), (C) and (E) only"),
  ["B"],
  p(r"\(\mathrm{CH_3-CH(OH)-C_2H_5 \xrightarrow{I_2/OH^-} CHI_3}\)",
    r"\(\mathrm{CH_3-CO-C_2H_5 \xrightarrow{I_2/OH^-} CHI_3}\)"))

q(69, "Classification of Elements and Periodicity in Properties",
  p("The incorrect relationship in the following pairs in relation to ionisation enthalpies is :"),
  opts(r"\(\mathrm{Fe^{2+} \lt Fe^{3+}}\)", r"\(\mathrm{Mn^{2+} \lt Fe^{2+}}\)", r"\(\mathrm{Mn^{+} \lt Mn^{2+}}\)", r"\(\mathrm{Mn^{+} \lt Cr^{+}}\)"),
  ["B"], None)

q(70, "The p-Block Elements",
  p("The elements of Group 13 with highest and lowest first ionisation enthalpies are respectively :"),
  opts("B &amp; Ga", "B &amp; Tl", "Tl &amp; B", "B &amp; In"),
  ["D"], None)

q(71, "Solutions",
  p(r"Sea water, which can be considered as a 6 molar (6 M) solution of NaCl, has a density of 2 g mL<sup>−1</sup>. The concentration of dissolved oxygen (\(\mathrm{O_2}\)) in sea water is 5.8 ppm. Then the concentration of dissolved oxygen (\(\mathrm{O_2}\)) in sea water, is \(x \times 10^{-4}\) m.",
    "x = ______. (Nearest integer)",
    r"Given : Molar mass of NaCl is 58.5 g mol<sup>−1</sup>",
    r"Molar mass of \(\mathrm{O_2}\) is 32 g mol<sup>−1</sup>"),
  [], {"value": 2, "tolerance": 0}, None)

q(72, "Coordination Compounds",
  p(r"A metal complex with a formula \(\mathrm{MCl_4.3NH_3}\) is involved in \(sp^3d^2\) hybridisation. It upon reaction with excess of \(\mathrm{AgNO_3}\) solution gives 'x' moles of AgCl. Consider 'x' is equal to the number of lone pairs of electron present in central atom of \(\mathrm{BrF_5}\). Then the number of geometrical isomers exhibited by the complex is ______."),
  [], {"value": 2, "tolerance": 0}, None)

at(8)

q(73, "Some Basic Concepts of Chemistry",
  p("The amount of calcium oxide produced on heating 150 kg limestone (75% pure) is ______ kg. (Nearest integer)",
    "Given : Molar mass (in g mol<sup>−1</sup>) of Ca-40, O-16, C-12"),
  [], {"value": 63, "tolerance": 0}, None)

q(74, "Electrochemistry",
  p(r"The molar conductance of an infinitely dilute solution of ammonium chloride was found to be 185 S cm<sup>2</sup> mol<sup>−1</sup> and the ionic conductance of hydroxyl and chloride ions are 170 and 70 S cm<sup>2</sup> mol<sup>−1</sup>, respectively. If molar conductance of 0.02 M solution of ammonium hydroxide is 85.5 S cm<sup>2</sup> mol<sup>−1</sup>, its degree of dissociation is given by \(x \times 10^{-1}\). The value of x is ______. (Nearest integer)"),
  [], {"value": 3, "tolerance": 0}, None)

q(75, "Equilibrium",
  p(r"x mg of \(\mathrm{Mg(OH)_2}\) (molar mass = 58) is required to be dissolved in 1.0 L of water to produce a pH of 10.0 at 298 K. The value of x is ______ mg. (Nearest integer)",
    r"(Given : \(\mathrm{Mg(OH)_2}\) is assumed to dissociate completely in \(\mathrm{H_2O}\))"),
  [], {"value": 3, "tolerance": 0}, None)

paper.save()
