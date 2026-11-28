"""4 Apr 2025 Shift 1, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(51, "Electrochemistry",
  p(r"On charging the lead storage battery, the oxidation state of lead changes from \(x_1\) to \(y_1\) at the anode and from \(x_2\) to \(y_2\) at the cathode. The values of \(x_1, y_1, x_2, y_2\) are respectively:"),
  opts("+2, 0, 0, +4", "+4, +2, 0, +2", "0, +2, 4, +2", "+2, 0, +2, +4"),
  ["D"], None,
  note="Checked: on charging, PbSO4 (+2) is reduced to Pb (0) at the lead electrode (the anode of the cell) and oxidised to PbO2 (+4) at the PbO2 electrode (the cathode of the cell).")

q(52, "The d- and f-Block Elements",
  p("Pair of transition metal ions having the same number of unpaired electrons is"),
  opts(r"\(\mathrm{Fe^{3+}, Cr^{2+}}\)", r"\(\mathrm{Ti^{3+}, Mn^{2+}}\)",
       r"\(\mathrm{Ti^{3+}, Co^{2+}}\)", r"\(\mathrm{V^{2+}, Co^{2+}}\)"),
  ["D"], None)

q(53, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Aldol condensation is a popular and classical method to prepare \(\alpha, \beta\)-unsaturated carbonyl compounds. This reaction can be both intermolecular and intramolecular. Predict which one of the following is not a product of intramolecular aldol condensation?"),
  opts(img(53, 2, (200, 478, 382, 592), "2-methylene-1-tetralone: benzene ring fused to a cyclohexanone carrying an exocyclic =CH2 next to C=O"),
       img(53, 2, (414, 462, 494, 592), "cyclohex-2-en-1-one"),
       img(53, 2, (632, 476, 762, 592), "bicyclic enone: cyclohexanone fused to a cyclohexene ring with the C=C at the ring junction"),
       img(53, 2, (849, 476, 992, 592), "inden-1-one: benzene ring fused to a cyclopentenone")),
  ["A"], None)

q(54, "The p-Block Elements",
  p("Given below are the pairs of group 13 elements showing their relation in terms of atomic radius.",
    r"(B \(\lt\) Al), (Al \(\lt\) Ga), (Ga \(\lt\) In) and (In \(\lt\) Tl)",
    r"Identify the elements present in the incorrect pair and in that pair find out the element (X) that has higher ionic radius (M<sup>3+</sup>) than the other one. The atomic number of the element (X) is"),
  opts("31", "13", "81", "49"),
  ["A"], None)

q(55, "Coordination Compounds",
  p(r"Number of stereoisomers possible for the complexes \(\mathrm{[CrCl_3(py)_3]}\) and \(\mathrm{[CrCl_2(ox)_2]^{3-}}\) are respectively",
    "(py = pyridine, ox = oxalate)"),
  opts("3 &amp; 3", "1 &amp; 2", "2 &amp; 2", "2 &amp; 3"),
  ["D"], None,
  note=r"Checked: source prints [CrCl(ox)2]3- (charge impossible); read as [CrCl2(ox)2]3-: fac/mer = 2, trans + cis pair of enantiomers = 3.")

q(56, "Solutions",
  p(r"XY is the membrane partition between two chambers 1 and 2 containing sugar solutions of concentration \(c_1\) and \(c_2\) \((c_1 \gt c_2)\) mol L<sup>−1</sup>. For the reverse osmosis to take place identify the correct condition.",
    r"(Here \(p_1\) and \(p_2\) are pressures applied on chamber 1 and 2).",
    img(56, 2, (512, 984, 676, 1152), "chambers 1 and 2 separated by membrane XY; chamber 1 holds solution c1 and chamber 2 holds solution c2"),
    r"A. Membrane/Partition : Cellophane, \(p_1 \gt \pi\)",
    r"B. Membrane/Partition : Porous, \(p_2 \gt \pi\)",
    r"C. Membrane/Partition : Parchment paper, \(p_1 \gt \pi\)",
    r"D. Membrane/Partition : Cellophane, \(p_2 \gt \pi\)",
    "Choose the correct answer from the options given below:"),
  opts("C only", "A and C only", "A and D only", "B and D only"),
  ["B"], None)

at(3)

q(57, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements,",
    r"<strong>Statement I:</strong> The dipole moment of \(\overset{4}{\mathrm{CH_3}}-\overset{3}{\mathrm{CH}}=\overset{2}{\mathrm{CH}}-\overset{1}{\mathrm{CH}}=\mathrm{O}\) is greater than \(\overset{4}{\mathrm{CH_3}}-\overset{3}{\mathrm{CH_2}}-\overset{2}{\mathrm{CH_2}}-\overset{1}{\mathrm{CH}}=\mathrm{O}\)",
    r"<strong>Statement II:</strong> \(\mathrm{C_1-C_2}\) bond length of \(\overset{4}{\mathrm{CH_3}}-\overset{3}{\mathrm{CH}}=\overset{2}{\mathrm{CH}}-\overset{1}{\mathrm{CH}}=\mathrm{O}\) is greater than \(\mathrm{C_1-C_2}\) bond length of \(\overset{4}{\mathrm{CH_3}}-\overset{3}{\mathrm{CH_2}}-\overset{2}{\mathrm{CH_2}}-\overset{1}{\mathrm{CH}}=\mathrm{O}\)",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["C"],
  p(img(57, 3, (170, 418, 522, 478), "but-2-enal with resonance arrow to its charge-separated form: positive charge on C3 and negative charge on oxygen"),
    "Due to conjugation dipole moment and bond length get changed."))

q(58, "Haloalkanes and Haloarenes",
  p("Predict the major product of the following reaction sequence:-",
    img(58, 3, (168, 550, 526, 728), "methylcyclohexane treated with (1) Br2/hv, (2) alcoholic KOH, heat, (3) H-Br / R-O-O-R, hv gives ?")),
  opts(img(58, 3, (206, 738, 297, 884), "1-bromo-1-methylcyclohexane"),
       img(58, 3, (415, 798, 555, 884), "bromocycloheptane"),
       img(58, 3, (703, 720, 802, 884), "(bromomethyl)cyclohexane"),
       img(58, 3, (918, 756, 1042, 884), "1-bromo-2-methylcyclohexane")),
  ["D"],
  p(img(58, 3, (168, 905, 872, 1038), "methylcyclohexane, Br2/hv gives 1-bromo-1-methylcyclohexane, alc. KOH gives 1-methylcyclohexene, HBr/R2O2 gives 1-bromo-2-methylcyclohexane (anti Markovnikov rule)")))

q(59, "Thermodynamics",
  p(r"Let us consider a reversible reaction at temperature, T. In this reaction, both \(\Delta H\) and \(\Delta S\) were observed to have positive values. If the equilibrium temperature is \(T_e\), then the reaction becomes spontaneous at:"),
  opts(r"\(T_e \gt T\)", r"\(T_e \gt 5T\)", r"\(T = T_e\)", r"\(T \gt T_e\)"),
  ["D"], None)

q(60, "Chemical Bonding and Molecular Structure",
  p("Which of the following molecule(s) show/s paramagnetic behavior?",
    r"A. \(\mathrm{O_2}\)", r"B. \(\mathrm{N_2}\)", r"C. \(\mathrm{F_2}\)", r"D. \(\mathrm{S_2}\)", r"E. \(\mathrm{Cl_2}\)",
    "Choose the correct answer from the options given below:"),
  opts("A &amp; E Only", "A &amp; D Only", "B Only", "A &amp; C only"),
  ["B"], None)

at(4)

q(61, "Chemical Kinetics",
  p(r"For \(\mathrm{A_2 + B_2 \rightleftharpoons 2AB}\)",
    r"\(E_a\) for forward and backward reaction are 180 and 200 kJ mol<sup>−1</sup> respectively",
    r"If catalyst lowers \(E_a\) for both reaction by 100 kJ mol<sup>−1</sup>.",
    "Which of the following statement is correct?"),
  opts("The enthalpy change for the catalysed reaction is different from that of uncatalysed reaction.",
       "The enthalpy change for the reaction is +20 kJ mol<sup>−1</sup>.",
       "Catalyst can cause non-spontaneous reactions to occur.",
       "Catalyst does not alter the Gibbs energy change of a reaction."),
  ["D"], None)

q(62, "The p-Block Elements",
  p(r"Given below are two statements:",
    r"<strong>Statement I:</strong> Nitrogen forms oxides with +1 to +5 oxidation states due to the formation of \(p\pi-p\pi\) bond with oxygen.",
    r"<strong>Statement II:</strong> Nitrogen does not form halides with +5 oxidation state due to the absence of d-orbital in it.",
    "In the light of given statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are False"),
  ["C"], None)

q(63, "Alcohols, Phenols and Ethers",
  p("Benzene is treated with oleum to produce compound (X) which when further heated with molten sodium hydroxide followed by acidification produces compound (Y). The compound Y is treated with zinc metal to produce compound (Z). Identify the structure of compound (Z) from the following option."),
  opts(img(63, 4, (198, 664, 287, 800), "phenol"),
       img(63, 4, (414, 660, 497, 842), "hydroquinone (benzene-1,4-diol)"),
       img(63, 4, (630, 666, 767, 802), "catechol (benzene-1,2-diol)"),
       img(63, 4, (848, 710, 932, 800), "benzene")),
  ["D"],
  p(img(63, 4, (168, 858, 722, 998), "benzene with oleum gives benzenesulphonic acid, molten NaOH gives phenol (Y), Zn gives benzene")))

q(64, "Thermodynamics",
  p(r"One mole of an ideal gas expands isothermally and reversibly from 10 dm<sup>3</sup> to 20 dm<sup>3</sup> at 300 K. \(\Delta U\), q and work done in the process respectively are",
    r"Given: R = 8.3 J K<sup>−1</sup> mol<sup>−1</sup>",
    r"ln 10 = 2.3", r"log 2 = 0.30", r"log 3 = 0.48"),
  opts("0, 21.84 kJ, 21.84 kJ", "0, −17.18 kJ, 1.718 J", "0, 21.84 kJ, −1.726 J", "0, 1.718 kJ, −1.718 kJ"),
  ["D"], None)

q(65, "Coordination Compounds",
  p(r"Which one of the following complexes will have \(\Delta_0 = 0\) and \(\mu = 5.96\) B.M?"),
  opts(r"\(\mathrm{[Mn(SCN)_6]^{4-}}\)", r"\(\mathrm{[FeF_6]^{4-}}\)",
       r"\(\mathrm{[Fe(CN)_6]^{4-}}\)", r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)"),
  ["A"], None,
  note="Checked: Mn2+ is high-spin d5 with weak-field SCN-, so CFSE = 0 and 5 unpaired electrons (about 5.9 B.M.).")

at(5)

q(66, "Chemical Kinetics",
  p(r"Rate law for a reaction between A and B is given by",
    r"\(r = k[A]^n[B]^m\)",
    r"If concentration of A is doubled and concentration of B is halved from their initial value, the ratio of new rate of reaction to the initial rate of reaction \(\left(\frac{r_2}{r_1}\right)\) is"),
  opts(r"\((n - m)\)", r"\(2^{(n - m)}\)", r"\((m + n)\)", r"\(\frac{1}{2^{m+n}}\)"),
  ["B"], None)

q(67, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"An organic compound (X) with molecular formula \(\mathrm{C_3H_6O}\) is not readily oxidised. On reduction it gives \(\mathrm{C_3H_8O}\) (Y) which reacts with HBr to give a bromide (Z) which is converted to Grignard reagent. This Grignard reagent on reaction with (X) followed by hydrolysis give 2,3-dimethylbutan-2-ol. Compounds (X), (Y) and (Z) respectively are:"),
  opts(r"\(\mathrm{CH_3CH_2CHO, CH_3CH{=}CH_2, CH_3CH(Br)CH_3}\)",
       r"\(\mathrm{CH_3COCH_3, CH_3CH_2CH_2OH, CH_3CH(Br)CH_3}\)",
       r"\(\mathrm{CH_3CH_2CHO, CH_3CH_2CH_2OH, CH_3CH_2CH_2Br}\)",
       r"\(\mathrm{CH_3COCH_3, CH_3CH(OH)CH_3, CH_3CH(Br)CH_3}\)"),
  ["D"],
  p(img(67, 5, (168, 570, 782, 668), "acetone reduced to propan-2-ol, HBr gives 2-bromopropane, Mg gives isopropylmagnesium bromide, which adds to acetone to give the 2,3-dimethylbutan-2-oxide")))

q(68, "Structure of Atom",
  p(r"Which one of the following about an electron occupying the 1s orbital in a hydrogen atom is incorrect? (Bohr's radius is represented by \(a_0\))"),
  opts(r"The electron can be found at a distance \(2a_0\) from the nucleus",
       r"The total energy of the electron is maximum when it is at a distance \(a_0\) from the nucleus",
       "The 1s orbital is spherically symmetrical",
       "The probability density of finding the electron is maximum at the nucleus"),
  ["B"], None)

q(69, "Biomolecules",
  p("Identify the pair of reactants that upon reaction, with elimination of HCl will give rise to the dipeptide Gly-Ala."),
  opts(r"\(\mathrm{NH_2{-}CH_2{-}COCl}\) and \(\mathrm{\overset{+}{N}H_3{-}CH(CH_3){-}COCl}\)",
       r"\(\mathrm{NH_2{-}CH_2{-}COOH}\) and \(\mathrm{NH_2{-}CH(CH_3){-}COCl}\)",
       r"\(\mathrm{NH_2{-}CH_2{-}COCl}\) and \(\mathrm{NH_2{-}CH(CH_3){-}COOH}\)",
       r"\(\mathrm{NH_2{-}CH_2{-}COOH}\) and \(\mathrm{NH_2{-}CH(CH_3){-}COOH}\)"),
  ["C"],
  p(img(69, 6, (168, 134, 502, 322), "NH2 of alanine attacks the C=O of glycyl chloride, eliminating HCl to give H2N-CH2-CO-NH-CH(CH3)-COOH (Gly-Ala)")))

at(6)

q(70, "Amines",
  p("The major product (A) formed in the following reaction sequence is",
    img(70, 6, (240, 366, 694, 526), "nitrobenzene treated with (i) Sn, HCl (ii) Ac2O, pyridine (iii) Br2, AcOH (iv) NaOH (aq) gives A")),
  opts(img(70, 6, (198, 534, 337, 702), "3-bromoaniline"),
       img(70, 6, (415, 522, 520, 738), "4-bromoaniline"),
       img(70, 6, (633, 540, 808, 738), "2,4,6-tribromoaniline"),
       img(70, 6, (918, 540, 1062, 738), "2,4-dibromoaniline")),
  ["B"],
  p(img(70, 6, (168, 752, 1078, 932), "nitrobenzene to aniline, Ac2O gives acetanilide, Br2 gives 4-bromoacetanilide, NaOH hydrolysis gives 4-bromoaniline")))

q(71, "Practical Chemistry",
  p(r"\(\mathrm{KMnO_4}\) acts as an oxidising agent in acidic medium. 'X' is the difference between the oxidation states of Mn in reactant and product. 'Y' is the number of d electrons present in the brown red precipitate formed at the end of the acetate ion test with neutral ferric chloride. The value of X + Y is ______"),
  [], {"value": 10, "tolerance": 0}, None)

q(72, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In Dumas' method for estimation of nitrogen 1 g of an organic compound gave 150 mL of nitrogen collected at 300 K temperature and 900 mm Hg pressure. The percentage composition of nitrogen in the compound is ______% (nearest integer)",
    "(Aqueous tension at 300 K = 15 mm Hg)"),
  [], {"value": 20, "tolerance": 0},
  p(r"\(\%\mathrm{N} = \frac{28 \times 273 \times 885 \times 150}{760 \times 300 \times 22400} \times 100 = 20\)"))

q(73, "Some Basic Concepts of Chemistry",
  p(r"Fortification of food with iron is done using \(\mathrm{FeSO_4.7H_2O}\). The mass in grams of the \(\mathrm{FeSO_4.7H_2O}\) required to achieve 12 ppm of iron in 150 kg of wheat is ______ (Nearest integer)",
    r"[Given: Molar mass of Fe, S and O respectively are 56, 32 and 16 g mol<sup>−1</sup>]"),
  [], {"value": 9, "tolerance": 0}, None)

at(7)

q(74, "Biomolecules",
  p("The total number of hydrogen bonds of a DNA-double Helix strand whose one strand has the following sequence of bases is ______",
    "5'-G-G-C-A-A-A-T-C-G-G-C-T-A-3'"),
  [], {"value": 33, "tolerance": 0},
  p("A = T (2 H-bond)", r"G \(\equiv\) C (3 H-bond)", r"\(7 \times 3 + 6 \times 2 = 33\) bonds"))

q(75, "Equilibrium",
  p(r"The pH of a 0.01 M weak acid HX \((K_a = 4 \times 10^{-10})\) is found to be 5. Now the acid solution is diluted with excess of water so that the pH of the solution changes to 6. The new concentration of the diluted weak acid is given as \(x \times 10^{-4}\) M. The value of x is ______ (nearest integer)"),
  [], {"value": 25, "tolerance": 0}, None,
  note=r"Checked: at pH 6, C = [H+]^2/Ka = 10^-12/(4 x 10^-10) = 2.5 x 10^-3 M = 25 x 10^-4 M.")

paper.save()
