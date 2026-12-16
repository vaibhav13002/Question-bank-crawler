"""Re-AIPMT 2015 (25 July 2015, code D), Chemistry (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-cre-che")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(91, "Alcohols, Phenols and Ethers",
  p("Reaction of phenol with chloroform in presence of dilute sodium hydroxide finally introduces which one of the following functional group ?"),
  opts(r"\(\mathrm{-CH_2Cl}\)", r"\(\mathrm{-COOH}\)", r"\(\mathrm{-CHCl_2}\)", r"\(\mathrm{-CHO}\)"),
  ["D"],
  p(r"\(\mathrm{Ph-OH + CHCl_3 \xrightarrow{dil.NaOH}}\) salicylaldehyde (ortho) \(>\) p-hydroxybenzaldehyde (para)",
    img(91, 24, (130, 365, 920, 520), "phenol with chloroform and dilute NaOH gives o-hydroxybenzaldehyde (major) and p-hydroxybenzaldehyde"),
    "It is Reimer - Tiemann reaction"))

q(92, "Equilibrium",
  p(r"If the equilibrium constant for \(\mathrm{N_2(g) + O_2(g) \rightleftharpoons 2NO(g)}\) is K, the equilibrium constant for \(\mathrm{\frac{1}{2}N_2(g) + \frac{1}{2}O_2(g) \rightleftharpoons NO(g)}\) will be :"),
  opts(r"\(K^{1/2}\)", r"\(\frac{1}{2}K\)", r"\(K\)", r"\(K^2\)"),
  ["A"],
  p(r"\(K = \frac{[NO]^2}{[N_2][O_2]}\)",
    r"\(K' = \frac{[NO]}{[N_2]^{1/2}[O_2]^{1/2}}\)",
    r"\(\therefore K' = \sqrt{K}\)"))

at(25)

q(93, "Some Basic Concepts of Chemistry",
  p(r"20.0 g of a magnesium carbonate sample decomposes on heating to give carbon dioxide and 8.0 g magnesium oxide. What will be the percentage purity of magnesium carbonate in the sample ?",
    "(At. Wt.: Mg = 24)"),
  opts("75", "96", "60", "84"),
  ["D"],
  p(r"\(\mathrm{MgCO_3 \longrightarrow MgO + CO_2}\)",
    "84 g &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 40 g",
    r"\(\therefore\) 8 g MgO will be from \(\frac{84}{5}\) g",
    r"\(\therefore\) % Purity = \(\frac{84}{5} \times \frac{100}{20} = 84\%\)"))

q(94, "Some Basic Concepts of Chemistry",
  p("The number of water molecules is maximum in :"),
  opts("18 molecules of water", "1.8 gram of water", "18 gram of water", "18 moles of water"),
  ["D"],
  p(r"1 mole contains \(6.02 \times 10^{23}\) molecules",
    r"\(\therefore\) 18 mole will contain \(18 \times 6.02 \times 10^{23}\)"))

at(26)

q(95, "Chemical Bonding and Molecular Structure",
  p(r"The formation of the oxide ion \(\mathrm{O^{2-}(g)}\), from oxygen atom requires first an exothermic and then an endothermic step as shown below :",
    r"\(\mathrm{O(g) + e^- \rightarrow O^-(g)}\) ; \(\Delta_f H^\ominus = -141\) kJ mol<sup>-1</sup>",
    r"\(\mathrm{O^-(g) + e^- \rightarrow O^{2-}(g)}\) ; \(\Delta_f H^\ominus = +780\) kJ mol<sup>-1</sup>",
    r"Thus process of formation of \(\mathrm{O^{2-}}\) in gas phase is unfavourable even though \(\mathrm{O^{2-}}\) is isoelectronic with neon. It is due to the fact that"),
  opts("Electron repulsion outweighs the stability gained by achieving noble gas configuration",
       r"\(\mathrm{O^-}\) ion has comparatively smaller size than oxygen atom",
       "Oxygen is more electronegative",
       "Addition of electron in oxygen results in larger size of the ion."),
  ["A"], None)

q(96, "Solutions",
  p(r"What is the mole fraction of the solute in a 1.00 m aqueous solution ?"),
  opts("0.177", "1.770", "0.0354", "0.0177"),
  ["D"],
  p(r"Molality \(= \frac{1000 \times n}{N \times M}\) \(\therefore 1 = \frac{1000 \times n}{N \times 18} \Rightarrow \frac{n}{N} = \frac{18}{1000}\)",
    r"\(\therefore \frac{n}{n+N} = \frac{18}{1018} = 0.0177\)"))

q(97, "Chemical Kinetics",
  p(r"The rate constant of the reaction A \(\rightarrow\) B is \(0.6 \times 10^{-3}\) mole per second. If the concentration of A is 5 M then concentration of B after 20 minutes is :"),
  opts("1.08 M", "3.60 M", "0.36 M", "0.72 M"),
  ["D"],
  p(r"It is zero order reaction \(\therefore 6 \times 10^{-4} = \frac{\text{con.}}{20 \times 60}\)",
    r"\(\therefore\) conc. of B \(= 0.72\) M"))

at(27)

q(98, "Chemical Bonding and Molecular Structure",
  p(r"Decreasing order of stability of \(\mathrm{O_2, O_2^-, O_2^+}\) and \(\mathrm{O_2^{2-}}\) is :"),
  opts(r"\(\mathrm{O_2^+ > O_2 > O_2^- > O_2^{2-}}\)",
       r"\(\mathrm{O_2^{2-} > O_2^- > O_2 > O_2^+}\)",
       r"\(\mathrm{O_2 > O_2^+ > O_2^{2-} > O_2^-}\)",
       r"\(\mathrm{O_2^- > O_2^{2-} > O_2^+ > O_2}\)"),
  ["A"],
  p(r"B.O. : \(\mathrm{O_2^+ > O_2 > O_2^- > O_2^{2-}}\)",
    "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2.5 &nbsp;&nbsp;&nbsp;&nbsp; 2 &nbsp;&nbsp;&nbsp;&nbsp; 1.5 &nbsp;&nbsp;&nbsp;&nbsp; 1.0"))

q(99, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following esters gets hydrolysed most easily under alkaline conditions ?"),
  opts(img(99, 27, (175, 565, 420, 665), "phenyl acetate with a nitro group para to the acetate group"),
       img(99, 27, (535, 565, 780, 665), "phenyl acetate with a methoxy group para to the acetate group"),
       img(99, 27, (175, 680, 420, 775), "phenyl acetate"),
       img(99, 27, (535, 675, 780, 775), "phenyl acetate with a chlorine para to the acetate group")),
  ["A"],
  p(r"In basic medium rate of hydrolysis increases with electron withdrawing group (\(-M\) effect predominates)"))

q(100, "Classification of Elements and Periodicity in Properties",
  p(r"On heating which of the following releases \(\mathrm{CO_2}\) most easily ?"),
  opts(r"\(\mathrm{K_2CO_3}\)", r"\(\mathrm{Na_2CO_3}\)", r"\(\mathrm{MgCO_3}\)", r"\(\mathrm{CaCO_3}\)"),
  ["C"],
  p(r"\(\mathrm{BeCO_3}\) to \(\mathrm{BaCO_3}\) stability increases"),
  note="Syllabus: s-Block Elements (not in the NEET 2026 syllabus)")

q(101, "Equilibrium",
  p("Which one of the following pairs of solution is not an acidic buffer ?"),
  opts(r"\(\mathrm{HClO_4}\) and \(\mathrm{NaClO_4}\)", r"\(\mathrm{CH_3COOH}\) and \(\mathrm{CH_3COONa}\)", r"\(\mathrm{H_2CO_3}\) and \(\mathrm{Na_2CO_3}\)", r"\(\mathrm{H_3PO_4}\) and \(\mathrm{Na_3PO_4}\)"),
  ["A"],
  p("Strong acid with its salt can not form buffer solution."))

at(28)

q(102, "Coordination Compounds",
  p(r"The sum of coordination number and oxidation number of the metal M in the complex \(\mathrm{[M(en)_2(C_2O_4)]Cl}\) (where <i>en</i> is ethylenediamine) is :"),
  opts("9", "6", "7", "8"),
  ["A"],
  p("C.No. = 6", "O.No. = +3"))

q(103, "The p-Block Elements",
  p("Which of the statements given below is incorrect ?"),
  opts(r"\(\mathrm{Cl_2O_7}\) is an anhydride of perchloric acid",
       r"\(\mathrm{O_3}\) molecule is bent",
       r"ONF is isoelectronic with \(\mathrm{O_2N^-}\)",
       r"\(\mathrm{OF_2}\) is an oxide of fluorine"),
  ["D"],
  p(r"\(\mathrm{OF_2}\) is oxygen difluoride."))

q(104, "Hydrocarbons",
  p("In the reaction with HCl, an alkene reacts in accordance with the Markovnikov's rule, to give a product 1-chloro-1-methylcyclohexane. The possible alkene is :"),
  opts(img(104, 28, (175, 845, 270, 950), "(A) methylenecyclohexane"),
       img(104, 28, (385, 845, 490, 950), "(B) 1-methylcyclohexene"),
       "(A) and (B)",
       img(104, 28, (865, 845, 960, 950), "3-methylcyclohexene")),
  ["C"],
  p(img(104, 28, (130, 1020, 500, 1260), "both methylenecyclohexane and 1-methylcyclohexene add HCl to give the tertiary 1-methylcyclohexyl carbocation and then 1-chloro-1-methylcyclohexane")))

at(29)

q(105, "Hydrocarbons",
  p("2,3-Dimethyl-2-butene can be prepared by heating which of the following compounds with a strong acid ?"),
  opts(r"\(\mathrm{(CH_3)_2CH-CH(CH_3)-CH=CH_2}\)",
       r"\(\mathrm{(CH_3)_3C-CH=CH_2}\)",
       r"\(\mathrm{(CH_3)_2C=CH-CH_2-CH_3}\)",
       r"\(\mathrm{(CH_3)_2CH-CH_2-CH=CH_2}\)"),
  ["B"],
  p(img(105, 29, (130, 340, 1040, 480), "3,3-dimethyl-1-butene protonates to a secondary carbocation, a 1,2-methyl shift gives a tertiary carbocation, and loss of H+ on heating gives 2,3-dimethyl-2-butene")))

q(106, "Amines",
  p(img(106, 29, (140, 525, 650, 612), "aniline reacts with benzoyl chloride in the presence of NaOH to give N-phenylbenzamide"),
    "is known by the name :"),
  opts("Friedel-Craft's reaction", "Perkin's reaction", "Acetylation reaction", "Schotten-Baumen reaction"),
  ["D"],
  p("Name reaction"))

q(107, "The d- and f-Block Elements",
  p("In the extraction of copper from its sulphide ore, the metal finally obtained by the reduction of cuprous oxide with :"),
  opts("iron (II) sulphide", "carbon monoxide", "copper (I) sulphide", "sulphur dioxide"),
  ["C"], None,
  note="Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)")

at(30)

q(108, "Some Basic Concepts of Chemistry",
  p(r"If Avogadro number \(N_A\), is changed from \(6.022 \times 10^{23}\) mol<sup>-1</sup> to \(6.022 \times 10^{20}\) mol<sup>-1</sup> this would change :"),
  opts("the definition of mass in units of grams",
       "the mass of one mole of carbon",
       "the ration of chemical species to each other in a balanced equation.",
       "the ratio of elements to each other in a compound"),
  ["B"], None)

q(109, "Chemical Bonding and Molecular Structure",
  p("The variation of the boiling point of the hydrogen halides is in the order HF &gt; HI &gt; HBr &gt; HCl.",
    "What explains the higher boiling point of hydrogen fluoride ?"),
  opts("The electronegativity of fluorine is much higher than for other elements in the group.",
       "There is strong hydrogen bonding between HF molecules",
       "The bond energy of HF molecules is greater than in other hydrogen halides.",
       "The effect of nuclear shielding is much reduced in fluorine which polarises the HF molecule."),
  ["B"], None)

q(110, "Haloalkanes and Haloarenes",
  p("Which of the following reaction (s) can be used for the preparation of alkyl halideds ?",
    r"(I) \(\mathrm{CH_3CH_2OH + HCl \xrightarrow{anh.\,ZnCl_2}}\)",
    r"(II) \(\mathrm{CH_3CH_2OH + HCl \longrightarrow}\)",
    r"(III) \(\mathrm{(CH_3)_3COH + HCl \longrightarrow}\)",
    r"(IV) \(\mathrm{(CH_3)_2CHOH + HCl \xrightarrow{anh.\,ZnCl_2}}\)"),
  opts("(I), (III) and (IV) only", "(I) and (II) only", "(IV) only", "(III) and (IV) only"),
  ["A"],
  p(r"Lucas reagent in I & IV while \(S_N1\) in III"))

at(31)

q(111, "Coordination Compounds",
  p(r"The name of complex ion, \(\mathrm{[Fe(CN)_6]^{3-}}\) is :"),
  opts("Hexacyanoiron (III) ion", "Hexacyanitoferrate (III) ion", "Tricyanoferrate (III) ion", "Hexacyanidoferrate (III) ion"),
  ["D"], None)

q(112, "Redox Reactions",
  p(r"Assuming complete ionization, same moles of which of the following compounds will require the least amount of acidified \(\mathrm{KMnO_4}\) for complete oxidation ?"),
  opts(r"\(\mathrm{FeSO_4}\)", r"\(\mathrm{FeSO_3}\)", r"\(\mathrm{FeC_2O_4}\)", r"\(\mathrm{Fe(NO_2)_2}\)"),
  ["A"], None)

q(113, "Chemical Bonding and Molecular Structure",
  p("In which of the following pairs, both the species are not isostructural ?"),
  opts(r"\(\mathrm{SiCl_4, PCl_4^+}\)", "diamond, silicon carbide", r"\(\mathrm{NH_3, PH_3}\)", r"\(\mathrm{XeF_4, XeO_4}\)"),
  ["D"], None)

q(114, "Biomolecules",
  p("Caprolactum is used for the manufacture of :"),
  opts("Nylon - 6", "Teflon", "Terylene", "Nylon - 6,6"),
  ["A"],
  p("Caprolactum is used for the manufacturing of Nylon-6"),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(115, "Coordination Compounds",
  p(r"The hybridization involved in complex \(\mathrm{[Ni(CN)_4]^{2-}}\) is (At. No. Ni = 28)"),
  opts(r"\(dsp^2\)", r"\(sp^3\)", r"\(d^2sp^2\)", r"\(d^2sp_3\)"),
  ["A"], None)

q(116, "Some Basic Concepts of Chemistry",
  p(r"What is the mass of precipitate formed when 50 mL of 16.9% solution of \(\mathrm{AgNO_3}\) is mixed with 50 mL of 5.8% NaCl solution ?",
    "(Ag = 107.8, N = 14, O = 16, Na = 23, Cl = 35.5)"),
  opts("28 g", "3.5 g", "7 g", "14 g"),
  ["C"], None)

q(117, "Structure of Atom",
  p("Gadolinium belongs to 4f series. It's atomic number is 64. Which of the following is the correct electronic configuration of gadolinium ?"),
  opts(r"\([Xe]4f^86d^2\)", r"\([Xe]4f^95s^1\)", r"\([Xe]\,4f^75d^16s^2\)", r"\([Xe]\,4f^65d^26s^2\)"),
  ["C"], None)

at(32)

q(118, "Alcohols, Phenols and Ethers",
  p("Which of the following is not the product of dehydration of",
    img(118, 32, (650, 120, 790, 200), "2-cyclohexylbutan-2-ol: cyclohexane ring bearing a carbon with OH, CH3 and ethyl groups"),
    "?"),
  opts(img(118, 32, (175, 300, 300, 385), "cyclohexyl attached to C(=CH2)-CH2CH3"),
       img(118, 32, (385, 300, 520, 385), "cyclohexene ring (double bond in the ring) carrying a sec-butyl group"),
       img(118, 32, (600, 300, 730, 385), "cyclohexyl attached to C(CH3)=CH-CH3"),
       img(118, 32, (815, 300, 945, 385), "cyclohexylidene: ring carbon double bonded to C(CH3)-CH2CH3 side, i.e. =C(CH3)CH2CH3")),
  ["B"],
  p(img(118, 32, (130, 420, 580, 600), "dehydration of the alcohol on heating (-H2O) gives the cyclohexylidene alkene plus the terminal alkene C(=CH2)CH2CH3 on the ring"),
    img(118, 32, (420, 600, 580, 670), "and the alkene C(CH3)=CH-CH3 attached to the ring")))

q(119, "Some Basic Concepts of Chemistry",
  p("A gas such as carbon monoxide would be most likely to obey the ideal gas law at :"),
  opts("high temperatures and low pressures.", "low temperatures and high pressures.", "high temperatures and high pressures.", "low temperatures and low pressures."),
  ["A"], None)

q(120, "The p-Block Elements",
  p(r"The stability of +1 oxidation state among Al, Ga, In and Tl increases in the sequence :"),
  opts("Ga &lt; In &lt; Al &lt; Tl", "Al &lt; Ga &lt; In &lt; Tl", "Tl &lt; In &lt; Ga &lt; Al", "In &lt; Tl &lt; Ga &lt; Al"),
  ["B"], None)

q(121, "Equilibrium",
  p("What is the pH of the resulting solution when equal volumes of 0.1 M NaOH and 0.01 M HCl are mixed ?"),
  opts("12.65", "2.0", "7.0", "1.04"),
  ["A"], None)

at(33)

q(122, "The p-Block Elements",
  p(r"Strong reducing behaviour of \(\mathrm{H_3PO_2}\) is due to :"),
  opts(r"Presence of one \(\mathrm{-OH}\) group and two P-H bonds",
       "High electron gain enthalpy of phosphorus",
       "High oxidation state of phosphorus",
       r"Presence of two \(\mathrm{-OH}\) groups and one P-H bond."),
  ["A"], None,
  note="Source prints the acid as H3PO4; corrected to H3PO2 (one OH, two P-H bonds), the acid the options and key (1) describe.")

q(123, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of structural isomers possible from the molecular formula \(\mathrm{C_3H_9N}\) is :"),
  opts("4", "5", "2", "3"),
  ["A"],
  p(r"Structure isomers of \(\mathrm{C_3H_9N}\) are",
    r"\(\mathrm{CH_3CH_2CH_2NH_2}\), \(\mathrm{(CH_3)_2CH-NH_2}\), \(\mathrm{CH_3-NH-CH_2CH_3}\), \(\mathrm{(CH_3)_3N}\)",
    "Total = 4"))

q(124, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following statements is not correct for a nucleophile ?"),
  opts("Nucleophile is a Lewis acid", "Ammonia is a nucleophile", r"Nucleophiles attack low \(e^-\) density sites", "Nucleophiles are not electron seeking."),
  ["A"], None)

q(125, "Coordination Compounds",
  p(r"Number of possible isomers for the complex \(\mathrm{[Co(en)_2Cl_2]Cl}\) will be (en = ethylenediamine)"),
  opts("2", "1", "3", "4"),
  ["C"], None)

q(126, "Structure of Atom",
  p("Which is the correct order of increasing energy of the listed orbitals in the atom of titanium ?"),
  opts("3s 4s 3p 3d", "4s 3s 3p 3d", "3s 3p 3d 4s", "3s 3p 4s 3d"),
  ["C"], None)

at(34)

q(127, "Haloalkanes and Haloarenes",
  p(r"In an \(S_N1\) reaction on chiral centres there is :"),
  opts("100 % racemization", "inversion more than retention leading to partial racemization", "100 % retention", "100 % inversion"),
  ["B"],
  p("Inversion product will be more than retention product due to close ion pair formation."))

q(128, "Some Basic Concepts of Chemistry",
  p("The vacant space in bcc lattice cell is :"),
  opts("26 %", "48 %", "23 %", "32 %"),
  ["D"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(129, "Thermodynamics",
  p(r"The heat of combustion of carbon to \(\mathrm{CO_2}\) is -393.5 kJ/mol. The heat released upon formation of 35.2 g of \(\mathrm{CO_2}\) from carbon and oxygen gas is"),
  opts("-315 kJ", "+315 kJ", "-630 kJ", "-3.15 kJ"),
  ["A"], None)

q(130, "Electrochemistry",
  p("Aqueous solution of which of the following compounds is the best conductor of electric current ?"),
  opts(r"Acetic acid, \(\mathrm{C_2H_4O_2}\)", "Hydrochloric acid, HCl", r"Ammonia, \(\mathrm{NH_3}\)", r"Fructose, \(\mathrm{C_6H_{12}O_6}\)"),
  ["B"], None)

q(131, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The oxidation of benzene by \(\mathrm{V_2O_5}\) in presence of air produces :"),
  opts("benzoic anhydride", "maleic anhydride", "benzoic acid", "benzaldehyde"),
  ["B"], None)

at(35)

q(132, "Aldehydes, Ketones and Carboxylic Acids",
  p("Reaction of a carbonyl compound with one of the following reagents involves nucleophilic addition followed by elimination of water. The reagent is :"),
  opts("a Grignard reagent", "hydrazine in presence of feebly acidic solution", "hydrocyanic acid", "sodium hydrogen sulphite"),
  ["B"],
  p("With Ammonia derivation carbonyl compounds give addition followed by elimination reaction. Sligtly acidic medium will generate a nucleophilic centre for weak base like ammonia derivatives."))

q(133, "Amines",
  p("Method by which Aniline cannot be prepared is :"),
  opts("hydrolysis of phenylisocyanide with acidic solution",
       "degradation of benzamide with bromine in alkaline solution",
       r"reduction of nitrobenzene with \(\mathrm{H_2}\)/Pd in ethanol",
       "potassium salt of phthalimide treated with chlorobenzene followed by hydrolysis with aqueous NaOH solution."),
  ["D"],
  p("Chlorine of chlorobenzene is inert towards nucleophile, which is phthalimide ion."))

q(134, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Two possible stereo-structures of \(\mathrm{CH_3CHOH.COOH}\), which are optically active, are called."),
  opts("Diastereomers", "Atropisomers", "Enantiomers", "Mesomers"),
  ["C"], None)

q(135, "Some Basic Concepts of Chemistry",
  p("The correct statement regarding defects in crystalline solid is :"),
  opts("Schottky defects have no effect on the density of crystalline solids",
       "Frenkel defects decrease the density of crystalline solids",
       "Frenkel defect is a dislocation defect.",
       "Frenkel defect is found in halides of alkaline metals."),
  ["C"], None,
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

paper.save()
