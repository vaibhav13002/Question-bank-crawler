"""27 Jan 2024 Shift 1, Chemistry (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-27-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(31, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    "<strong>Statement (I) :</strong> p-nitrophenol is more acidic than m-nitrophenol and o-nitrophenol.",
    "<strong>Statement (II) :</strong> Ethanol will give immediate turbidity with Lucas reagent.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false"),
  ["B"],
  p("p-Nitrophenol is more acidic than m-nitrophenol and o-nitrophenol.",
    r"The electron withdrawing group \(\mathrm{-NO_2}\) stabilizes phenoxide ion through –R effect at para and ortho position.",
    r"\(\mathrm{-NO_2}\) group in meta position will show –I effect.",
    r"Presence of \(\mathrm{-NO_2}\) group at ortho position it forms hydrogen bonding with –OH group.",
    "Hence, acidity is less than p-nitrophenol. Order of acidic strength:",
    r"p-nitrophenol \(\gt\) o-nitrophenol \(\gt\) m-nitrophenol",
    "Ethanol will not give immediate turbidity with Lucas reagent.",
    "3° alcohol will give white turbidity immediately. Statement I is true but statement II is false."))

q(32, "Biomolecules",
  p("Two nucleotides are joined together by a linkage known as"),
  opts("Peptide linkage", "Disulphide linkage", "Glycosidic linkage", "Phosphodiester linkage"),
  ["D"],
  p("Two nucleotides are joined together by phosphodiester linkage between 5′ and 3′ carbon atoms of pentose sugar.",
    img(32, 9, (185, 862, 485, 1242), "two nucleotides joined through a phosphodiester linkage between the 3' carbon of one sugar and the 5' carbon of the next")))

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Cyclohexene " + img(33, 9, (298, 1260, 370, 1340), "cyclohexene ring") + " is ______ type of an organic compound."),
  opts("Acyclic", "Benzenoid non-aromatic", "Alicyclic", "Benzenoid aromatic"),
  ["C"],
  p(img(33, 10, (183, 103, 257, 182), "cyclohexene ring"),
    "The given compound belongs to alicyclic compounds."))

at(10)

q(34, "The d- and f-Block Elements",
  p("The electronic configuration for Neodymium is [Atomic Number for Neodymium 60]"),
  opts("[Xe]4f<sup>4</sup> 6s<sup>2</sup>", "[Xe]4f<sup>1</sup> 5d<sup>1</sup> 6s<sup>2</sup>",
       "[Xe]5f<sup>7</sup> 7s<sup>2</sup>", "[Xe]4f<sup>6</sup> 6s<sup>2</sup>"),
  ["A"],
  p("The electronic configuration of Neodymium is",
    "<sub>60</sub>Nd : [Xe]4f<sup>4</sup> 6s<sup>2</sup>"))

q(35, "Organic Chemistry: Some Basic Principles and Techniques",
  p("IUPAC name of following compound (P) is",
    img(35, 10, (558, 415, 665, 515), "compound P: cyclohexane ring with two methyl groups on one carbon and an ethyl group on the carbon two positions away")),
  opts("1,1-Dimethyl-3-ethylcyclohexane", "1-Ethyl-3,3-dimethylcyclohexane",
       "3-Ethyl-1,1-dimethylcyclohexane", "1-Ethyl-5,5-dimethylcyclohexane"),
  ["C"],
  p(img(35, 10, (183, 612, 333, 732), "ring numbered 1 at the gem-dimethyl carbon and 3 at the ethyl-bearing carbon"),
    "Numbering is done in such a way that all locants should get lowest possible number.",
    "Name of substituent written according to alphabetical order",
    "3-Ethyl-1,1-dimethylcyclohexane"))

q(36, "The p-Block Elements",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A) :</strong> Melting point of Boron (2453 K) is unusually high in group 13 elements.",
    "<strong>Reason (R) :</strong> Solid Boron has very strong crystalline lattice.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are correct but <strong>(R)</strong> is not the correct explanation of <strong>(A)</strong>",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are correct and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false"),
  ["B"],
  p("Melting point of Boron is unusually high due to very strong crystalline lattice.",
    "Both <strong>(A)</strong> and <strong>(R)</strong> are correct and <strong>(R)</strong> is correct explanation of <strong>(A)</strong>."))

q(37, "Solutions",
  p("A solution of two miscible liquids showing negative deviation from Raoult’s law will have :"),
  opts("increased vapour pressure, decreased boiling point",
       "increased vapour pressure, increased boiling point",
       "decreased vapour pressure, decreased boiling point",
       "decreased vapour pressure, increased boiling point"),
  ["D"],
  p("A solution of two miscible liquids showing negative deviation has decreased vapour pressure and increased boiling point."))

at(11)

q(38, "Coordination Compounds",
  p("Consider the following complex ions",
    r"\(\mathrm{P = [FeF_6]^{3-}}\)",
    r"\(\mathrm{Q = [V(H_2O)_6]^{2+}}\)",
    r"\(\mathrm{R = [Fe(H_2O)_6]^{2+}}\)",
    "The correct order of the complex ions, according to their spin only magnetic moment values (in B.M.) is :"),
  opts(r"\(\mathrm{R \lt Q \lt P}\)", r"\(\mathrm{R \lt P \lt Q}\)", r"\(\mathrm{Q \lt R \lt P}\)", r"\(\mathrm{Q \lt P \lt R}\)"),
  ["C"],
  p(r"\(\mathrm{F^-}\) with \(\mathrm{Fe^{3+}}\), and \(\mathrm{H_2O}\) with \(\mathrm{Fe^{2+}}\) behave as WFL and pairing does not take place.",
    r"\(\mathrm{[FeF_6]^{3-}} = 3d^5 = t_{2g}^3e_g^2\)",
    "Number of unpaired electrons = 5",
    r"\(\mu = \sqrt{n(n+2)}\) BM \(= \sqrt{5(5+2)}\) BM \(= \sqrt{35}\) BM",
    r"\(\mathrm{[V(H_2O)_6]^{2+}} = 3d^3 = t_{2g}^3e_g^0\), n = 3",
    r"\(\mu = \sqrt{15}\) BM",
    r"\(\mathrm{R = [Fe(H_2O)_6]^{2+}} = 3d^6 = t_{2g}^4e_g^2\), n = 4",
    r"\(\mu = \sqrt{24}\) BM",
    r"\(\mathrm{Q \lt R \lt P}\)"))

q(39, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Highest enol content will be shown by :"),
  opts(img(39, 11, (218, 808, 308, 958), "cyclohexane-1,4-dione"),
       img(39, 11, (463, 853, 602, 948), "cyclohexane-1,3-dione"),
       img(39, 11, (728, 830, 860, 955), "cyclohexane-1,3,5-trione"),
       img(39, 11, (963, 830, 1102, 948), "cyclohexane-1,2,3-trione")),
  ["C"],
  p("Highest enol content will be shown by",
    img(39, 11, (185, 998, 552, 1117), "cyclohexane-1,3,5-trione in equilibrium with benzene-1,3,5-triol"),
    "Due to formation of aromatic compound."))

q(40, "Amines",
  p("Which of the following is strongest Bronsted base?"),
  opts(img(40, 11, (218, 1183, 307, 1322), "pyrrole"),
       img(40, 11, (463, 1183, 552, 1322), "pyrrolidine"),
       img(40, 11, (728, 1196, 802, 1320), "aniline"),
       img(40, 11, (883, 1236, 1107, 1307), "diphenylamine")),
  ["B"],
  p(r"Bronsted bases are those which can donate their lone pair to \(\mathrm{H^+}\) ion.",
    r"The more easily the compound can donate its lone pair to \(\mathrm{H^+}\), the stronger will be the basic character.",
    img(40, 12, (183, 103, 274, 237), "pyrrolidine") + " is strongest Bronsted base due to availability of lone pair.",
    "In other options lone pair is delocalised."))

at(12)

q(41, "Chemical Bonding and Molecular Structure",
  p("Choose the polar molecule from the following :"),
  opts(r"\(\mathrm{CHCl_3}\)", r"\(\mathrm{CH_2 = CH_2}\)", r"\(\mathrm{CCl_4}\)", r"\(\mathrm{CO_2}\)"),
  ["A"],
  p("Direction of dipole moment is from electropositive element to electronegative element.",
    r"(I) \(\mathrm{CHCl_3}\): tetrahedral, the C–H and C–Cl bond dipoles do not cancel, \(\mu \neq 0\) (polar).",
    r"(II) \(\mathrm{H_2C = CH_2}\): symmetrical planar, bond dipoles cancel, \(\mu = 0\)",
    r"(III) \(\mathrm{CCl_4}\): symmetrical tetrahedral, bond dipoles cancel, \(\mu = 0\)",
    r"(IV) \(\mathrm{CO_2}\): O=C=O linear, \(\mu = 0\)"),
  note="Solution corrected: source figure wrote mu = 0 for CHCl3 and drew CCl4 with an H; rewritten as text with CHCl3 polar.")

q(42, "The p-Block Elements",
  p("Yellow compound of lead chromate gets dissolved on treatment with hot NaOH solution. The product of lead formed is a :"),
  opts("Neutral complex with coordination number four", "Dianionic complex with coordination number four",
       "Tetraanionic complex with coordination number six", "Dianionic complex with coordination number six"),
  ["B"],
  p(r"\(\underset{\text{yellow}}{\mathrm{PbCrO_4}} \xrightarrow{\text{hot NaOH}} \mathrm{Na_2CrO_4} + \underset{\text{complex}}{\mathrm{[Pb(OH)_4]^{2-}}}\)",
    r"The complex formed is \(\mathrm{[Pb(OH)_4]^{2-}}\) which has coordination number = 4 and complex is dianionic due to presence of (–2) charge."))

at(13)

q(43, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following has highly acidic hydrogen?"),
  opts(img(43, 13, (217, 148, 458, 247), "hexan-3-one"),
       img(43, 13, (728, 126, 1082, 242), "hexane-2,5-dione"),
       img(43, 13, (216, 248, 497, 357), "hexane-2,3-dione"),
       img(43, 13, (728, 266, 1062, 360), "hexane-2,4-dione")),
  ["D"],
  p(r"After removal of \(\mathrm{H^+}\) ion, negative charge is formed; the more stable the negative charge, the more will be the acidic strength.",
    img(43, 13, (183, 428, 607, 658), "hexane-2,4-dione with the active methylene group between the two C=O groups circled; base removes H+ to give the carbanion between two carbonyls"),
    "Due to cross conjugation of negative charge it is most stabilised anion.",
    "So compound is most acidic."))

q(44, "Haloalkanes and Haloarenes",
  p("The correct statement regarding nucleophilic substitution reaction in a chiral alkyl halide is :"),
  opts("Retention occurs in S<sub>N</sub>1 reaction and inversion occurs in S<sub>N</sub>2 reaction",
       "Racemisation occurs in both S<sub>N</sub>1 and S<sub>N</sub>2 reactions",
       "Racemisation occurs in S<sub>N</sub>1 reaction and inversion occurs in S<sub>N</sub>2 reaction",
       "Racemisation occurs in S<sub>N</sub>1 reaction and retention occurs in S<sub>N</sub>2 reaction."),
  ["C"],
  p("In S<sub>N</sub>1 reaction carbocation is formed as intermediate. Hence both side attack is possible, racemic product is formed.",
    "In S<sub>N</sub>2 reaction, nucleophile attack from back side takes place and hence inversion in configuration takes place."))

q(45, "Equilibrium",
  p("Given below are two statements :",
    "<strong>Statement (I) :</strong> Aqueous solution of ammonium carbonate is basic",
    r"<strong>Statement (II) :</strong> Acidic/basic nature of salt solution of a salt of weak acid and weak base depends on \(K_a\) and \(K_b\) value of acid and the base forming it.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both <strong>statement-I</strong> and <strong>Statement-II</strong> are correct",
       "Both <strong>statement-I</strong> and <strong>Statement-II</strong> are incorrect",
       "<strong>Statement-I</strong> is correct but <strong>Statement-II</strong> is incorrect",
       "<strong>Statement-I</strong> is incorrect but <strong>Statement-II</strong> is correct"),
  ["A"],
  p(r"Aq solution of ammonium carbonate is basic. The salt is made from weak acid (\(\mathrm{H_2CO_3}\)) and weak base (\(\mathrm{NH_4OH}\)); acidic or basic nature depends on value of \(K_a\) of weak acid and \(K_b\) of weak base.",
    r"If solution is basic, \(K_b\) (weak base) \(\gt K_a\) (weak acid)",
    r"\(K_a(\mathrm{H_2CO_3}) = 4.3 \times 10^{-7}\)",
    r"\(K_b(\mathrm{NH_4OH}) = 1.8 \times 10^{-5}\)",
    r"\(K_b \gt K_a\) so solution is basic.",
    "Both statements are correct."))

at(14)

q(46, "The d- and f-Block Elements",
  p(r"NaCl reacts with conc. \(\mathrm{H_2SO_4}\) and \(\mathrm{K_2Cr_2O_7}\) to give reddish fumes (B), which react with NaOH to give yellow solution (C). (B) and (C) respectively are :"),
  opts(r"\(\mathrm{CrO_2Cl_2, Na_2CrO_4}\)", r"\(\mathrm{Na_2CrO_4, CrO_2Cl_2}\)",
       r"\(\mathrm{CrO_2Cl_2, Na_2Cr_2O_7}\)", r"\(\mathrm{CrO_2Cl_2, KHSO_4}\)"),
  ["A"],
  p(r"\(\mathrm{4NaCl + K_2Cr_2O_7 + 6H_2SO_4 \longrightarrow \underset{(B)}{2CrO_2Cl_2} + 4NaHSO_4 + 2KHSO_4 + 3H_2O}\)",
    r"\(\mathrm{CrO_2Cl_2 + 4NaOH \longrightarrow \underset{(C)\ Yellow}{Na_2CrO_4} + 2NaCl + 2H_2O}\)"))

q(47, "The d- and f-Block Elements",
  p("Which of the following electronic configuration would be associated with the highest magnetic moment?"),
  opts("[Ar] 3d<sup>8</sup>", "[Ar] 3d<sup>6</sup>", "[Ar] 3d<sup>3</sup>", "[Ar] 3d<sup>7</sup>"),
  ["B"],
  p("[Ar] 3d<sup>6</sup> has 4 unpaired electrons which has highest magnetic moment."))

q(48, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements :",
    "<strong>Statement (I) :</strong> The 4f and 5f - series of elements are placed separately in the Periodic table to preserve the principle of classification.",
    "<strong>Statement (II) :</strong> s-block elements can be found in pure form in nature.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("<strong>Statement I</strong> is false but <strong>Statement II</strong> is true",
       "<strong>Statement I</strong> is true but <strong>Statement II</strong> is false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are false",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are true"),
  ["B"],
  p("s-block elements are highly reactive and hence can't be found in pure form in nature.",
    r"\(\Rightarrow\) Statement II is incorrect."))

q(49, "Alcohols, Phenols and Ethers",
  p("The ascending order of acidity of –OH group in the following compounds is :",
    "(A) Bu–OH",
    "(B) " + img(49, 14, (473, 743, 678, 822), "4-nitrophenol"),
    "(C) " + img(49, 14, (733, 743, 930, 822), "4-methoxyphenol"),
    "(D) " + img(49, 14, (973, 743, 1107, 822), "phenol"),
    "(E) " + img(49, 14, (223, 828, 428, 937), "2,4-dinitrophenol"),
    "Choose the correct answer from the options given below :"),
  opts("(C) < (A) < (D) < (B) < (E)", "(A) < (C) < (D) < (B) < (E)",
       "(A) < (D) < (C) < (B) < (E)", "(C) < (D) < (B) < (A) < (E)"),
  ["B"],
  p(img(49, 14, (183, 1058, 797, 1230), "2,4-dinitrophenol > 4-nitrophenol > phenol > 4-methoxyphenol > Bu-OH, with -M effect of NO2 and +M effect of OMe marked"),
    "Acidic strength order",
    "Bu–OH is aliphatic alcohol."))

q(50, "The p-Block Elements",
  p("Element not showing variable oxidation state is :"),
  opts("Bromine", "Chlorine", "Iodine", "Fluorine"),
  ["D"],
  p("Fluorine does not show variable oxidation state due to absence of vacant d-orbital."))

at(15)

q(51, "Chemical Bonding and Molecular Structure",
  p(r"Sum of bond order of CO and \(\mathrm{NO^+}\) is _______."),
  [], {"value": 6, "tolerance": 0},
  p(r"CO and \(\mathrm{NO^+}\) both are isoelectronic to \(\mathrm{N_2}\) i.e. both have 14 electrons.",
    "Both have bond order equal to 3",
    "Bond order of CO = 3",
    r"Bond order of \(\mathrm{NO^+}\) = 3",
    "Sum = 3 + 3 = 6"))

q(52, "Some Basic Concepts of Chemistry",
  p(r"Mass of methane required to produce 22 g of \(\mathrm{CO_2}\) after complete combustion is _______ g.",
    r"(Given Molar mass in g mol<sup>–1</sup> C = 12.0, H = 1.0, O = 16.0)"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{CH_4 + 2O_2 \longrightarrow CO_2 + 2H_2O}\)",
    r"Moles of \(\mathrm{CO_2} = \frac{22}{44} = \frac{1}{2}\)",
    r"Moles of \(\mathrm{CH_4} = \frac{1}{2}\)",
    r"Mass of \(\mathrm{CH_4} = \frac{1}{2} \times 16 = 8\) g"))

q(53, "Redox Reactions",
  p("From the given list, the number of compounds with +4 oxidation state of Sulphur is _______.",
    r"\(\mathrm{SO_3, H_2SO_3, SOCl_2, SF_4, BaSO_4, H_2S_2O_7}\)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{H_2SO_3, SOCl_2, SF_4}\) have +4 oxidation state of sulphur."))

q(54, "Hydrocarbons",
  p("3-Methylhex-2-ene on reaction with HBr in presence of peroxide forms an addition product (A). The number of possible stereoisomers for ‘A’ is ______."),
  [], {"value": 4, "tolerance": 0},
  p(img(54, 15, (183, 918, 942, 1003), "3-methylhex-2-ene with HBr/peroxide gives CH3-CH(Br)-CH(CH3)-CH2-CH2-CH3 (A) with two chiral carbons starred"),
    "(A) has 2 chiral carbons",
    "Possible stereoisomers = (2)<sup>2</sup> = 4"))

q(55, "Chemical Kinetics",
  p("Consider the following data for the given reaction",
    r"\(\mathrm{2HI(g) \rightarrow H_2(g) + I_2(g)}\)",
    r"<table><tr><th></th><th>1</th><th>2</th><th>3</th></tr>"
    r"<tr><td>HI (mol L<sup>–1</sup>)</td><td>0.005</td><td>0.01</td><td>0.02</td></tr>"
    r"<tr><td>Rate (mol L<sup>–1</sup>s<sup>–1</sup>)</td><td>\(7.5 \times 10^{-4}\)</td><td>\(3.0 \times 10^{-3}\)</td><td>\(1.2 \times 10^{-2}\)</td></tr></table>",
    "The order of the reaction is ________."),
  [], {"value": 2, "tolerance": 0},
  p("Comparing rate values in experiment 2 and 3",
    r"\(\frac{r_3}{r_2} = 4 = \left(\frac{0.02}{0.01}\right)^x\)",
    r"\(x = 2\)",
    "Order of reaction is 2"))

at(16)

q(56, "Thermodynamics",
  p("If three moles of an ideal gas at 300 K expand isothermally from 30 dm<sup>3</sup> to 45 dm<sup>3</sup> against a constant opposing pressure of 80 kPa, then the amount of heat transferred is ________ J."),
  [], {"value": 1200, "tolerance": 0},
  p(r"\(W = -P_{ext}(\Delta V)\)",
    r"\(= -80 \times 10^3\ \text{N m}^{-2} \times (45 - 30) \times 10^{-3}\ \text{m}^3\)",
    r"\(= -80 \times 15\) N m \(= -1200\) J",
    r"\(q + W = \Delta E = 0\)",
    r"\(q = +1200\) J"))

q(57, "Hydrocarbons",
  p("Among the given organic compounds, the total number of aromatic compounds is _______.",
    "(A) " + img(57, 16, (221, 413, 357, 494), "naphthalene"),
    "(B) " + img(57, 16, (413, 413, 612, 494), "benzene ring joined through a CH2 to a cyclohexene ring"),
    "(C) " + img(57, 16, (647, 423, 782, 497), "indenyl anion"),
    "(D) " + img(57, 16, (863, 413, 1057, 512), "fluorenyl anion")),
  [], {"value": 3, "tolerance": 0},
  p(r"Compound (B) is not aromatic due to presence of \(sp^3\) carbon between the rings.",
    "(A), (C) and (D) are aromatic."),
  note="Solution corrected: source said compound (A) is non-aromatic; the sp3-bridged compound is (B), naphthalene (A) is aromatic.")

q(58, "Structure of Atom",
  p(r"The number of electrons present in all the completely filled subshells having n = 4 and \(s = +\frac{1}{2}\) is ________.",
    "(Where n = principal quantum number and s = spin quantum number)"),
  [], {"value": 16, "tolerance": 0},
  p(r"Total \(n^2\) electrons are present with \(s = +\frac{1}{2}\)",
    r"\(\Rightarrow\) Total 16 electrons with n = 4 and \(s = +\frac{1}{2}\)"))

q(59, "Hydrocarbons",
  p("Among the following, total number of meta directing functional groups is _____. (Integer based)",
    r"\(\mathrm{-OCH_3, -NO_2, -CN, -CH_3, -NHCOCH_3, -COR, -OH, -COOH, -Cl}\)"),
  [], {"value": 4, "tolerance": 0},
  p("Meta directing groups:",
    r"\(\mathrm{-NO_2}\), \(\mathrm{-CN}\), \(\mathrm{-COR}\), \(\mathrm{-COOH}\)",
    "Total 4 groups are meta directing groups."))

q(60, "Electrochemistry",
  p(r"The mass of silver (Molar mass of Ag : 108 g mol<sup>–1</sup>) displaced by a quantity of electricity which displaces 5600 mL of \(\mathrm{O_2}\) at S.T.P. will be _______ g."),
  [], {"value": 108, "tolerance": 0},
  p(r"\(\mathrm{H_2O \longrightarrow H^+ + OH^-}\)",
    r"At cathode: \(\mathrm{H^+ + e^- \longrightarrow \frac{1}{2}H_2}\)",
    r"At anode: \(\mathrm{4OH^- \longrightarrow 2H_2O + O_2 + 4e^-}\)",
    r"VF = 2[0 – (–2)] = 4",
    r"milli equivalent of Ag = milli equivalent of \(\mathrm{O_2}\)",
    r"\(\left(\frac{w}{E}\right)_{Ag} = \left(\frac{w}{E}\right)_{O_2}\)",
    r"\(\frac{w}{108/1} = \frac{w}{MM} \times VF = \text{mole} \times VF\)",
    r"\(\frac{w}{108} = \frac{V_{STP}(\text{mL})}{22400} \times VF = \frac{5600}{22400} \times 4\)",
    "w = 108 g"))

paper.save()
