"""27 Jul 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s1-che")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

at(2)

q(1, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Staggered and eclipsed conformers of ethane are:"),
  opts("Rotamers", "Mirror images", "Polymers", "Enantiomers"),
  ["A"],
  p(r"Rotamers or conformers are three dimensional orientation which arise due to free rotation along \(\sigma\)-covalent bond."))

q(2, "General Principles and Processes of Isolation of Elements",
  p("The statement that is <strong>INCORRECT</strong> about Ellingham diagram is:"),
  opts("Provides idea about changes in the phases during the reaction.",
       "Provides idea about free energy change.",
       "Provides idea about the reaction rate.",
       "Provides idea about reduction of metal oxide."),
  ["C"],
  p("Ellingham diagram does not give any idea about rate of reaction, rest all statements are correct."))

q(3, "Biomolecules",
  p("Which one among the following chemical tests is used to distinguish monosaccharide from disaccharide?"),
  opts("Iodine test", r"Tollen's test", r"Seliwanoff's test", r"Barfoed test"),
  ["D"],
  p("Carbohydrates are polyhydroxy aldehydes and ketones. Carbohydrates may have an aldehyde group (aldoses) or ketose group. Barfoed's test distinguishes monosaccharides from disaccharides. In this test, copper acetate in dilute acid is reduced in 30 seconds by monosaccharides whereas disaccharides take several minutes."))

q(4, "Chemistry in Everyday Life",
  p("Match List-I with List-II",
    "<strong>List-I (Drug)</strong>", "(a) Furacin", "(b) Arsphenamine", "(c) Dimetone", "(d) Valium",
    "<strong>List-II (Class of drug)</strong>", "(i) Antibiotic", "(ii) Tranquilizers", "(iii) Antiseptic", "(iv) Synthetic antihistamines",
    "Choose the most appropriate match."),
  opts("(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)", "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)",
       "(a)-(i), (b)-(iii), (c)-(iv), (d)-(ii)", "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)"),
  ["D"],
  p("(The source's solution lists List-II in a different order from the question.)",
    "(a) Furacin - Antiseptic", "(b) Arsphenamine - Antibiotic", "(c) Dimetone - Synthetic antihistamines", "(d) Valium - Tranquilizers"))

at(3)

q(5, "Coordination Compounds",
  p(r"The number of geometrical isomers found in the metal complexes \(\mathrm{[PtCl_2(NH_3)_2]}\), \(\mathrm{[Ni(CO)_4]}\), \(\mathrm{[Ru(H_2O)_3Cl_3]}\) and \(\mathrm{[CoCl_2(NH_3)_4]^+}\), respectively are:"),
  opts("1, 1, 1, 1", "2, 0, 2, 2", "2, 1, 2, 1", "2, 1, 2, 2"),
  ["D"],
  p(r"<strong>Complex: number of geometrical isomers</strong>",
    r"(1) \(\mathrm{[PtCl_2(NH_3)_2]}\): 2",
    img(5, 3, (240, 545, 760, 655), "square planar [PtCl2(NH3)2]: in the cis isomer the two Cl are on adjacent corners and the two NH3 on adjacent corners; in the trans isomer the two Cl are on opposite corners", level=215),
    r"Geometrical isomers (cis and trans) of \(\mathrm{Pt(NH_3)_2Cl_2}\)",
    r"(2) \(\mathrm{[Ni(CO)_4]}\): 1",
    r"(3) \(\mathrm{[RuCl_3(H_2O)_3]}\): 2",
    img(5, 3, (245, 765, 770, 1065), "fac isomer of Ru(H2O)3Cl3 with the three Cl on one triangular face of the octahedron, and mer isomer with the three Cl in a meridional plane, two of them trans to each other", level=215),
    r"The facial (fac) and meridional (mer) isomers of \(\mathrm{[Ru(H_2O)_3(Cl)_3]}\)",
    r"(4) \(\mathrm{[CoCl_2(NH_3)_4]^+}\): 2",
    img(5, 3, (240, 1110, 700, 1280), "octahedral Co with four NH3 in a plane: in the trans isomer the two Cl are on opposite sides (axial), in the cis isomer the two Cl are adjacent", level=215)))

at(4)

q(6, "The s-Block Elements",
  p("Match List-I with List-II",
    "<strong>List-I</strong>", r"(a) \(\mathrm{NaOH}\)", r"(b) \(\mathrm{Be(OH)_2}\)", r"(c) \(\mathrm{Ca(OH)_2}\)", r"(d) \(\mathrm{B(OH)_3}\)", r"(e) \(\mathrm{Al(OH)_3}\)",
    "<strong>List-II</strong>", "(i) Acidic", "(ii) Basic", "(iii) Amphoteric",
    "Choose the most appropriate answer from the option given below:"),
  opts("(a)-(ii), (b)-(ii), (c)-(iii), (d)-(ii), (e)-(iii)", "(a)-(ii), (b)-(i), (c)-(ii), (d)-(iii), (e)-(iii)",
       "(a)-(ii), (b)-(ii), (c)-(iii), (d)-(i), (e)-(iii)", "(a)-(ii), (b)-(iii), (c)-(ii), (d)-(i), (e)-(iii)"),
  ["D"],
  p(r"NaOH: Base; \(\mathrm{Be(OH)_2}\): Amphoteric; \(\mathrm{Ca(OH)_2}\): Base; \(\mathrm{B(OH)_3}\): Acidic; \(\mathrm{Al(OH)_3}\): Amphoteric."))

q(7, "Biomolecules",
  p(img(7, 4, (170, 765, 350, 930), "compound A, thymine: a six-membered ring with C=O, NH, C=O and N-H, and a CH3 group on the carbon next to the first C=O", level=215),
    "The compound 'A' is a complementary base of ________ in DNA strands."),
  opts("Uracil", "Cytosine", "Guanine", "Adenine"),
  ["D"],
  p("In DNA thymine bind with adenine by hydrogen bonding."))

q(8, "The p-Block Elements",
  p(r"The oxidation states of 'P' in \(\mathrm{H_4P_2O_7}\), \(\mathrm{H_4P_2O_5}\) and \(\mathrm{H_4P_2O_6}\) respectively, are"),
  opts("5, 4 and 3", "6, 4 and 5", "5, 3 and 4", "7, 5 and 6"),
  ["C"],
  p(r"<strong>Compound: oxidation number of P</strong>",
    r"(i) \(\mathrm{H_4P_2O_7}\): 5", r"(ii) \(\mathrm{H_4P_2O_5}\): 3", r"(iii) \(\mathrm{H_4P_2O_6}\): 4"))

at(5)

q(9, "Environmental Chemistry",
  p(r"Which one of the following statements is <strong>NOT</strong> correct?"),
  opts("Eutrophication indicates that water body is polluted",
       "Eutrophication leads to anaerobic conditions",
       "Eutrophication leads to increase in the oxygen level in water",
       "The dissolved oxygen concentration below 6 ppm inhibits fish growth."),
  ["C"],
  p("This process in which nutrient enriched water bodies support a dense plant population, which kills animal life by depriving it of oxygen and results in subsequent loss of biodiversity is known as Eutrophication."))

q(10, "Organic Chemistry: Some Basic Principles and Techniques",
  p(img(10, 5, (170, 485, 670, 640), "four carbocations: (A) benzyl cation, a benzene ring bearing CH2+; (B) vinyl cation CH2=CH+; (C) ethyl cation CH3-CH2+; (D) ethynyl cation HC≡C+", level=215),
    "The correct order of stability of given carbocations is:"),
  opts("D > B > A > C", "C > A > D > B", "D > B > C > A", "A > C > B > D"),
  ["D"],
  p("Resonance stabilized carbocation are more stable than localized carbocations and stability decreases as we increase unsaturation on cationic carbon."))

q(11, "Amines",
  p("Given below are two statements:",
    "<strong>Statements-I</strong>: Aniline is less basic than acetamide.",
    "<strong>Statements-II</strong>: In aniline, the lone pair of electrons on nitrogen atom is delocalised over benzene ring due to resonance and hence less available to a proton.",
    "Choose the most appropriate option."),
  opts("Statement I is true but statement II is false", "Statement I is false but statement II is true",
       "Both statements I and statement II are false", "Both statements I and statement II are true"),
  ["B"],
  p("In aniline lone pair is delocalized on less electronegative carbon atom while in acetamide it is delocalized on more electronegative oxygen atom. Hence aniline is more basic than acetamide."))

q(12, "The Solid State",
  p(r"The parameters of the unit cell of a substance are a = 2.5, b = 3.0, c = 4.0, \(\alpha = 90^\circ\), \(\beta = 120^\circ\), \(\gamma = 90^\circ\). The crystal system of the substance is:"),
  opts("Orthorhombic", "Hexagonal", "Triclinic", "Monoclinic"),
  ["D"],
  p(r"<strong>Unit cell: lattice parameter</strong>",
    r"(i) Monoclinic: \(a \neq b \neq c\) and \(\alpha = 90^\circ\), \(\gamma = 90^\circ\) and \(\beta = 120^\circ\)",
    "Seven Crystal System",
    img(12, 6, (200, 243, 992, 695), "table of the seven crystal systems with edge lengths and angles: cubic a=b=c, all 90; tetragonal a=b≠c, all 90; orthorhombic a≠b≠c, all 90; monoclinic a≠b≠c, alpha=gamma=90, beta not 120, not 90, not 60; hexagonal a=b≠c, alpha=beta=90, gamma not 120; rhombohedral or trigonal a=b=c, alpha=beta=gamma not 90; triclinic a≠b≠c, alpha≠beta≠gamma≠90", level=215)),
  note="The source's table prints the angle conditions for monoclinic and hexagonal as \"not 120\" (and similar), which looks like a slip for the standard conditions (monoclinic: beta not 90; hexagonal: gamma = 120). The answer, monoclinic, is unaffected.")

at(6)

q(13, "Alcohols, Phenols and Ethers",
  p(img(13, 6, (170, 730, 830, 870), "cyclohexylmethanol (a cyclohexane ring bearing CH2-OH) is heated with H3PO4 at 120 degrees C to give A (major product), which is treated with (BH3)2 then H2O2/OH-, H2O to give P (major product)", level=215),
    "Consider the above reaction and identify the product P:"),
  opts(img(13, 6, (197, 935, 310, 1055), "option 1: cyclohexane ring bearing CH2-OH", level=215),
       img(13, 6, (418, 935, 545, 1055), "option 2: cyclohexane ring with CH3 and OH on the same carbon", level=215),
       img(13, 6, (630, 935, 770, 1055), "option 3: cyclohexane ring with CH3 on one carbon and OH on the adjacent carbon", level=215),
       img(13, 6, (850, 935, 990, 1055), "option 4: cyclohexane ring bearing CH2-OH on one carbon and OH on the adjacent carbon", level=215)),
  ["C"],
  p(img(13, 6, (170, 1095, 830, 1200), "cyclohexylmethanol with H3PO4 at 120 degrees C gives 1-methylcyclohexene (dehydration with rearrangement to the more substituted alkene), which with (BH3)2 then H2O2/OH-, H2O gives 2-methylcyclohexanol (CH3 and OH on adjacent carbons)", level=215)))

q(14, "Chemical Kinetics",
  p("For a reaction of order n the, unit of the rate constant is :"),
  opts(r"\(\mathrm{mol^{1-n}\,L^{1-n}\,s}\)", r"\(\mathrm{mol^{1-n}\,L^{2n}\,s^{-1}}\)",
       r"\(\mathrm{mol^{1-n}\,L^{1-n}\,s^{-1}}\)", r"\(\mathrm{mol^{1-n}\,L^{n-1}\,s^{-1}}\)"),
  ["D"],
  p(r"\(\text{Rate} = k[A]^n\)",
    r"\[\frac{\text{mole}}{\text{Lit} \times \text{Sec}} = k\left[\frac{\text{mole}}{\text{Lit}}\right]^n \Rightarrow \text{Unit of } k = (\text{mole})^{1-n}\,\mathrm{L}^{n-1}\,\mathrm{s}^{-1}\]"))

at(7)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Which one of the following compounds will give orange precipitate when treated with 2, 4-dinitrophenyl hydrazine?"),
  opts(img(15, 7, (204, 370, 360, 485), "option 1: acetophenone, a benzene ring bearing C(=O)CH3", level=215),
       img(15, 7, (418, 370, 619, 485), "option 2: ethyl benzoate, a benzene ring bearing C(=O)OCH2CH3", level=215),
       img(15, 7, (652, 360, 852, 510), "option 3: ethyl salicylate, a benzene ring bearing OH and, on the adjacent carbon, C(=O)OCH2CH3", level=215),
       img(15, 7, (890, 360, 1050, 490), "option 4: salicylic acid, a benzene ring bearing OH and, on the adjacent carbon, C(=O)OH", level=215)),
  ["A"],
  p("All carbonyl compounds (Aldehydes &amp; Ketones) give orange precipitate when treated with 2, 4-dinitrophenyl hydrazine (Brady's reagent)."))

q(16, "The s-Block Elements",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R:",
    "<strong>Assertion A</strong>: Lithium halides are some what covalent in nature.",
    "<strong>Reason R</strong>: Lithium possess high polarization capability.",
    "In the light of the above statements, choose most appropriate answer from the options given below:"),
  opts("A is true but R is false", "Both A and R are true and R is the correct explanation of A",
       "A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A"),
  ["B"],
  p("Due to small size of Li have high polarising power so most of the compound of Li are covalent"))

q(17, "The p-Block Elements",
  p("The product obtained from the electrolytic oxidation acidified sulphate solution is :"),
  opts(r"\(\mathrm{HO_3SOSO_3H}\)", r"\(\mathrm{HO_3SOOSO_3H}\)", r"\(\mathrm{HSO_4^-}\)", r"\(\mathrm{HO_2SOSO_2H}\)"),
  ["B"],
  p(r"Main product of electrolysis of conc. \(\mathrm{H_2SO_4}\) is \(\mathrm{H_2S_2O_8}\) that is \(\mathrm{HO_3SO{-}OSO_3H}\)"))

q(18, "Hydrocarbons",
  p("Presence of which reagent will affect the reversibility of the following reaction, and change, it to a irreversible reaction.",
    r"\(\mathrm{CH_4 + I_2 \underset{}{\overset{h\nu}{\rightleftharpoons}} CH_3 - I + HI}\)"),
  opts(r"dilute \(\mathrm{HNO_2}\)", "HOCl", r"Concentrated \(\mathrm{HIO_3}\)", r"Liquid \(\mathrm{NH_3}\)"),
  ["C"],
  p(r"\(\mathrm{CH_4 + I_2 \underset{}{\overset{h\nu}{\rightleftharpoons}} CH_3I + HI}\)",
    r"Reaction is reversible due to reducing nature of HI. Oxidising agent like \(\mathrm{HINO_3}\), \(\mathrm{HIO_3}\) should be added to make it irreversible (one direction) which oxidize HI to \(\mathrm{I_2}\)."))

at(8)

q(19, "Structure of Atom",
  p("Given below are two statements:",
    r"<strong>Statement - I</strong>: Rutherford's gold foil experiment cannot explain the line spectrum of hydrogen atom.",
    r"<strong>Statement - II</strong>: Bohr's model of hydrogen atom contradicts Heisenberg's uncertainty principle.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both statement I and statement II are true.", "Statement I is false but statement II is true.",
       "Statement I is true but statement II is false.", "Both statement I and statement II are false."),
  ["A"],
  p("Theory Based"))

q(20, "Coordination Compounds",
  p(r"The type of hybridisation and magnetic property of the complex \(\mathrm{[MnCl_6]^{3-}}\), respectively"),
  opts(r"\(\mathrm{sp^3d^2}\) and paramagnetic", r"\(\mathrm{d^2sp^3}\) and diamagnetic",
       r"\(\mathrm{sp^3d^2}\) and diamagnetic", r"\(\mathrm{d^2sp^3}\) and paramagnetic"),
  ["A"],
  p(r"\(\mathrm{[MnCl_6]^{3-}}\)",
    r"\(\Rightarrow \mathrm{Mn^{3+}} \Rightarrow 3d^4 \Rightarrow t_{2g}^{1,1,1}, e_g^{1,0} \Rightarrow sp^3d^2\) hybridisation \(\Rightarrow\) Paramagnetic"))

q(21, "Surface Chemistry",
  p(r"\(\mathrm{CO_2}\) gas adsorbs on charcoal following Freundlich adsorption isotherm. For a given amount of charcoal, the mass of \(\mathrm{CO_2}\) adsorbed becomes 64 times when the pressure of \(\mathrm{CO_2}\) is doubled. The value of n in the freundlich isotherm equation is &hellip;&hellip;&hellip;&hellip;&hellip; &times; \(10^{-2}\) (Round off to the nearest integer)"),
  [], {"value": 17, "tolerance": 0},
  p(r"\[\left(\frac{x}{m}\right) = k(P)^{\frac{1}{n}} \quad \cdots (i)\]",
    r"\[64\left(\frac{x}{m}\right) = k(2P)^{\frac{1}{n}} \quad \cdots (ii)\]",
    "From equation (i) to (ii)",
    r"So \(\dfrac{1}{n} = 6\)",
    r"So \(n = 0.167 = 16.7 \times 10^{-2}\)"),
  note=NUM_NOTE % 1)

at(9)

q(22, "Chemical Bonding and Molecular Structure",
  p(r"The difference between bond orders of CO and \(\mathrm{NO^+}\) is \(\dfrac{x}{2}\) where x = ______ (Round off to nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p(r"<strong>Species: bond order</strong>", r"(i) CO: 3", r"(ii) \(\mathrm{NO^+}\): 3",
    "So difference in bond order = 0", "So value of x = 0"),
  note=NUM_NOTE % 2)

q(23, "Solutions",
  p(r"The density of NaOH solution is 1.2 g \(\mathrm{cm^{-3}}\). The molality of this solution is _______ m. (Round off to the nearest integer)",
    r"[Use : Atomic masses : Na 23 u ; O : 16.0u ; H : 1.0 u]",
    r"Density of \(\mathrm{H_2O}\) : 1.0 g \(\mathrm{cm^{-3}}\)]"),
  [], {"value": 5, "tolerance": 0},
  p("Let volume of solution is x ml", "So mass of solution = 1.2 x", "&amp; mass of water (solvent) = x gram", "So mass of solute = 0.2 x gram",
    r"\[\text{Molality} = \frac{W_{solute} \times 1000}{GMM_{solute} \times W_{solvent}} = \frac{0.2x \times 1000}{40 \times x} = \frac{200}{40} = 5\ m\]",
    "Ans = 5m"),
  note=NUM_NOTE % 3 + " The question text has a stray \"]\" after the density of water.")

q(24, "Chemical Bonding and Molecular Structure",
  p("In gaseous triethyl amine the &ldquo;&ndash;C&ndash;N&ndash;C&ndash;&rdquo; bond angle is ________ degree."),
  [], {"value": 108, "tolerance": 0},
  p(r"In triethyl amine nitrogen is \(sp^3\) hybridized hence bond angle is approximately \(109.5^\circ\) but since lone pair bond pair repulsion is greater than bond-pair bond-pair repulsion. Hence the exact angle is found to be \(108^\circ\)."),
  note=NUM_NOTE % 4)

q(25, "Coordination Compounds",
  p("The number of geometrical isomers possible in triamminetrinitrocobalt (III) is X and in trioxalatochromate (III) is Y. Then the value of X + Y is ______."),
  [], {"value": 2, "tolerance": 0},
  p(r"(i) Triamminetrinitrocobalt (III) \(\Rightarrow \mathrm{[Co(NH_3)_3(NO_2)_3]}\)",
    r"Number of geometrical isomers (X) \(\Rightarrow\) 2 [Facial + Meridonal]",
    r"(ii) Trioxalatochromate (III) \(\Rightarrow \mathrm{[Cr(C_2O_4)_3]^{3-}}\)",
    r"Number of geometrical isomers (Y) = 0",
    r"[X + Y] = 2"),
  note=NUM_NOTE % 5)

at(10)

q(26, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"An organic compound is subjected to chlorination to get compound A using 5.0 g of chlorine. When 0.5 g of compound A is reached with \(\mathrm{AgNO_3}\) [Carius method], the percentage of chlorine in compound A is ______________ when it forms 0.3849 g of AgCl. (Round off to the nearest integer)",
    "(Atomic masses of Ag and Cl are 107.87 and 35.5 respectively)"),
  [], {"value": 19, "tolerance": 0},
  p(r"Organic compound \(+ \mathrm{Cl_2} \longrightarrow\) A (containing Cl)",
    "5 gram",
    r"A (Containing chlorine) \(+ \mathrm{AgNO_3} \longrightarrow\) AgCl",
    "0.5 gram &emsp;&emsp;&emsp;&emsp;&emsp;&emsp; 0.3849 gram",
    r"Mole of AgCl \(= \left(\dfrac{0.3849}{143.37}\right)\)",
    r"Mole of \(\mathrm{Cl^-} = \dfrac{0.3849}{143.87}\)",
    r"Mass of chlorine \(= \left[\dfrac{0.3849}{143.87}\right] \times 35.5 = 0.095\)",
    r"% of chlorine in A \(= \left[\dfrac{0.095}{0.5}\right] \times 100 = 19\%\)"),
  note=NUM_NOTE % 6 + " The source's working uses 143.37 and then 143.87 for the molar mass of AgCl (107.87 + 35.5 = 143.37); the result, 19%, is the same.")

q(27, "Equilibrium",
  p(r"\(\mathrm{PCl_5 \longrightarrow PCl_3 + Cl_2}\) &nbsp; \(K_c = 1.844\)",
    r"3.0 moles of \(\mathrm{PCl_5}\) is introduced in a 1 L closed reaction vessel at 380 K. The number of moles of \(\mathrm{PCl_5}\) at equilibrium is _________ &times; \(10^{-3}\) (Round off to the nearest integer)"),
  [], {"value": 1400, "tolerance": 0},
  p(r"\(\mathrm{PCl_5(g) \rightleftharpoons PCl_3(g) + Cl_2(g)}\) &nbsp; \(K_c = 1.844\)",
    r"Initially: 3, 0, 0",
    r"At equilibrium: \((3 - x)\), x, x",
    r"\[K_c = \frac{x^2}{3 - x} = 1.844\]",
    r"\(x^2 = 1.844\,(3 - x)\)",
    r"\(x^2 = 5.532 - 1.844x\)",
    r"\(x^2 + 1.844x - 5.532 = 0\)",
    r"\[x = \frac{-1.844 \pm \sqrt{(1.844)^2 - 4(1)(-5.532)}}{2}\]",
    r"On solving \(x = 1.60\)",
    r"So at equilibrium number moles of \(\mathrm{PCl_5} = (3 - 1.60) = 1.4 = 1400 \times 10^{-3}\)"),
  note=NUM_NOTE % 7)

at(11)

q(28, "Thermodynamics",
  p(r"For water at \(100^\circ\mathrm{C}\) and 1 bar",
    r"\(\Delta_{vap}H - \Delta_{vap}U\) = __________ &times; \(10^2\) J \(\mathrm{mol^{-1}}\). (Round off the nearest integer)",
    r"[Use : R : 8.31 J \(\mathrm{mol^{-1}\,K^{-1}}\)]",
    r"[Assume volume of \(\mathrm{H_2O(l)}\) is much smaller than volume \(\mathrm{H_2O(g)}\). Assume \(\mathrm{H_2O(g)}\) can be treated as an ideal gas]"),
  [], {"value": 31, "tolerance": 0},
  p(r"\(\mathrm{H_2O}(\ell) \longrightarrow \mathrm{H_2O(g)}\)",
    r"\(\Delta H^\circ = \Delta U^\circ + \Delta n_g RT\)",
    r"\(\Delta H^\circ - \Delta U^\circ = \Delta n_g RT\)",
    r"\(= 1 \times 8.3 \times 373\)",
    r"\(= 3099.63\ \mathrm{J/Mole}\)",
    r"\(= 30.9963 \times 10^2\ \mathrm{J/Mole}\)",
    r"\(= 31 \times 10^2\ \mathrm{J/Mole}\)"),
  note=NUM_NOTE % 8 + " The source's working writes R = 8.3 although the question gives 8.31 (3099.63 = 8.31 x 373); the answer, 31, is the same.")

q(29, "Electrochemistry",
  p(r"The conducitivity of a weak acid HA of concentration 0.001 mol \(\mathrm{L^{-1}}\) is \(2.0 \times 10^{-5}\ \mathrm{S\,cm^{-1}}\). If \(\lambda^0_m\)(HA) = 190 S \(\mathrm{cm^2\,mol^{-1}}\), the ionization constant (\(K_a\)) of HA is equal to ___________ &times; \(10^{-6}\). (Round off to the nearest integer)"),
  [], {"value": 12, "tolerance": 0},
  p(r"\[\lambda^C_M = \frac{K \times 1000}{M} = \frac{2 \times 10^{-5} \times 10^3}{10^{-3}} = 20\ \mathrm{S\,cm^3\,mole^{-1}}\]",
    r"\[\text{For weak acid } (\alpha) = \frac{\lambda^C_M}{\lambda^\infty_M} = \frac{20}{190} = \frac{2}{19}\]",
    r"\[K_a = \frac{C\alpha^2}{1 - \alpha} = \frac{10^{-3} \times \left(\frac{2}{19}\right)^2}{1 - \frac{2}{19}} = 0.01238 \times 10^{-3} = 12.38 \times 10^{-6}\]",
    "So, x = 12"),
  note=NUM_NOTE % 9 + " The question prints \"conducitivity\" (conductivity).")

q(30, "Solutions",
  p(r"1.46 g of a biopolymer dissolved in a 100 mL water at 300 K exerted an osmotic pressure of \(2.42 \times 10^{-3}\) bar. (The molar mass of the biopolymers is ________ &times; \(10^4\) g \(\mathrm{mol^{-1}}\)) (Round off to the nearest integer)",
    r"(Use R = 0.083 L bar \(\mathrm{mol^{-1}K^{-1}}\))"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\pi = CRT\)",
    r"\[2.43 \times 10^{-3} = \left[\frac{1.46 \times 1000}{M_{polymer} \times 100}\right] \times 0.083 \times 300\]",
    r"\[M_{polymer} = \frac{1.46 \times 1000 \times 0.083 \times 300}{2.43 \times 10^{-3} \times 100} = 14.96 \times 10^4\ \mathrm{g} \approx 15 \times 10^4\ \mathrm{g}\]"),
  note=NUM_NOTE % 10 + " The question gives the osmotic pressure as 2.42 x 10^-3 bar but the working uses 2.43 x 10^-3; either gives 15 x 10^4 g/mol.")

paper.save()
