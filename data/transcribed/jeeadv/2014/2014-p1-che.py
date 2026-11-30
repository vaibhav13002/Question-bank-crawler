"""JEE Advanced 2014 Paper 1, Chemistry (Q21 - Q40 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(21, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The correct combination of names for isomeric alcohols with molecular formula \(\mathrm{C_4H_{10}O}\) is/are"),
  opts(r"<i>tert</i>-butanol and 2-methylpropan-2-ol", r"<i>tert</i>-butanol and 1, 1-dimethylethan-1-ol",
       r"<i>n</i>-butanol and butan-1-ol", "isobutyl alcohol and 2-methylpropan-1-ol"),
  ["A", "C", "D"], None, multi=True)

q(22, "Alcohols, Phenols and Ethers",
  p(r"The reactivity of compound <b>Z</b> with different halogens under appropriate conditions is given below:",
    img(22, 11, (140, 740, 1000, 1020), "compound Z, 3-tert-butylphenol, reacting with X2 to give a mono halo substituted derivative when X2 = I2, a di halo substituted derivative when X2 = Br2 and a tri halo substituted derivative when X2 = Cl2"),
    "The observed pattern of electrophilic substitution can be explained by"),
  opts("the steric effect of the halogen", r"the steric effect of the <i>tert</i>-butyl group",
       "the electronic effect of the phenolic group", r"the electronic effect of the <i>tert</i>-butyl group"),
  ["A", "B", "C"], None, multi=True)

at(12)

q(23, "Amines",
  p("In the reaction shown below, the major product(s) formed is/are",
    img(23, 12, (370, 250, 860, 420), "3-(aminomethyl)benzamide treated with acetic anhydride in CH2Cl2 to give product(s)")),
  opts(img(23, 12, (172, 435, 500, 615), "the N-acetylated aminomethyl compound with the benzamide NH2 unchanged, plus CH3COOH"),
       img(23, 12, (172, 635, 500, 795), "the compound with free CH2NH2 and the benzamide nitrogen acetylated, plus CH3COOH"),
       img(23, 12, (172, 810, 430, 985), "the compound with both nitrogens acetylated, plus H2O"),
       img(23, 12, (172, 990, 420, 1195), "the ammonium acetate salt of the aminomethyl group with the benzamide nitrogen acetylated")),
  ["A"], None, multi=True)

at(13)

q(24, "Thermodynamics",
  p(r"An ideal gas in a thermally insulated vessel at internal pressure = \(P_1\), volume = \(V_1\) and absolute temperature = \(T_1\) expands irreversibly against zero external pressure, as shown in the diagram. The final internal pressure, volume and absolute temperature of the gas are \(P_2\), \(V_2\) and \(T_2\), respectively. For this expansion,",
    img(24, 13, (255, 300, 975, 745), "a thermally insulated vessel in which a gas at P1, V1, T1 expands irreversibly against Pext = 0 to P2, V2, T2")),
  opts(r"\(q = 0\)", r"\(T_2 = T_1\)", r"\(P_2V_2 = P_1V_1\)", r"\(P_2V_2^{\gamma} = P_1V_1^{\gamma}\)"),
  ["A", "B", "C"], None, multi=True)

at(14)

q(25, "Chemical Bonding and Molecular Structure",
  p("Hydrogen bonding plays a central role in the following phenomena:"),
  opts("Ice floats in water.", "Higher Lewis basicity of primary amines than tertiary amines in aqueous solutions.",
       "Formic acid is more acidic than acetic acid.", "Dimerisation of acetic acid in benzene."),
  ["A", "B", "D"], None, multi=True)

q(26, "Electrochemistry",
  p("In a galvanic cell, the salt bridge"),
  opts("does not participate chemically in the cell reaction.", "stops the diffusion of ions from one electrode to another.",
       "is necessary for the occurrence of the cell reaction.", "ensures mixing of the two electrolytic solutions."),
  ["A", "C"], None, multi=True, status="NEEDS_REVIEW",
  note="The official answer is printed as '(A) and (C) or only (A)'; the fuller set (A) and (C) is stored.")

q(27, "General Principles and Processes of Isolation of Elements",
  p(r"Upon heating with \(\mathrm{Cu_2S}\), the reagent(s) that give copper metal is/are"),
  opts(r"\(\mathrm{CuFeS_2}\)", r"\(\mathrm{CuO}\)", r"\(\mathrm{Cu_2O}\)", r"\(\mathrm{CuSO_4}\)"),
  ["B", "C", "D"], None, multi=True)

at(15)

q(28, "The p-Block Elements",
  p("The correct statement(s) for orthoboric acid is/are"),
  opts("It behaves as a weak acid in water due to self ionization.",
       "Acidity of its aqueous solution increases upon addition of ethylene glycol.",
       "It has a three dimensional structure due to hydrogen bonding.", "It is a weak electrolyte in water."),
  ["B", "D"], None, multi=True)

q(29, "Redox Reactions",
  p(r"For the reaction:",
    r"\[\mathrm{I^- + ClO_3^- + H_2SO_4 \rightarrow Cl^- + HSO_4^- + I_2}\]",
    "The correct statement(s) in the balanced equation is/are:"),
  opts(r"Stoichiometric coefficient of \(\mathrm{HSO_4^-}\) is 6.", "Iodide is oxidized.", "Sulphur is reduced.",
       r"\(\mathrm{H_2O}\) is one of the products."),
  ["A", "B", "D"], None, multi=True, status="NEEDS_REVIEW",
  note="The official answer is printed as '(A), (B) and (D) OR (A) and (D)', the second set accepted because of a minor error in option (B) of the Hindi version; the fuller set (A), (B) and (D) is stored.")

q(30, "The d- and f-Block Elements",
  p("The pair(s) of reagents that yield paramagnetic species is/are"),
  opts(r"Na and excess of \(\mathrm{NH_3}\)", r"K and excess of \(\mathrm{O_2}\)", r"Cu and dilute \(\mathrm{HNO_3}\)",
       r"\(\mathrm{O_2}\) and 2-ethylanthraquinol"),
  ["A", "B", "C"], None, multi=True)

at(16)

q(31, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Consider all possible isomeric ketones, including stereoisomers, of MW = 100. All these isomers are independently reacted with \(\mathrm{NaBH_4}\) (<b>NOTE</b>: stereoisomers are also reacted separately). The total number of ketones that give a racemic product(s) is/are"),
  [], {"value": 5, "tolerance": 0}, None)

q(32, "Coordination Compounds",
  p(r"A list of species having the formula \(\mathrm{XZ_4}\) is given below.",
    r"\(\mathrm{XeF_4}\), \(\mathrm{SF_4}\), \(\mathrm{SiF_4}\), \(\mathrm{BF_4^-}\), \(\mathrm{BrF_4^-}\), \(\mathrm{[Cu(NH_3)_4]^{2+}}\), \(\mathrm{[FeCl_4]^{2-}}\), \(\mathrm{[CoCl_4]^{2-}}\) and \(\mathrm{[PtCl_4]^{2-}}\).",
    "Defining shape on the basis of the location of X and Z atoms, the total number of species having a square planar shape is"),
  [], {"value": 4, "tolerance": 0}, None)

q(33, "The p-Block Elements",
  p(r"Among PbS, CuS, HgS, MnS, \(\mathrm{Ag_2S}\), NiS, CoS, \(\mathrm{Bi_2S_3}\) and \(\mathrm{SnS_2}\), the total number of <b>BLACK</b> coloured sulfides is"),
  [], {"value": 6.5, "tolerance": 0.5}, None)

q(34, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The total number(s) of <u>stable</u> conformers with <b>non-zero</b> dipole moment for the following compound is (are)",
    img(34, 16, (540, 1130, 700, 1255), "Fischer projection of a compound with Cl on top, Br and CH3 on the first carbon, Br and Cl on the second carbon and CH3 at the bottom")),
  [], {"value": 3, "tolerance": 0}, None)

at(17)

q(35, "Redox Reactions",
  p(r"Consider the following list of reagents:",
    r"Acidified \(\mathrm{K_2Cr_2O_7}\), alkaline \(\mathrm{KMnO_4}\), \(\mathrm{CuSO_4}\), \(\mathrm{H_2O_2}\), \(\mathrm{Cl_2}\), \(\mathrm{O_3}\), \(\mathrm{FeCl_3}\), \(\mathrm{HNO_3}\) and \(\mathrm{Na_2S_2O_3}\).",
    "The total number of reagents that can oxidise aqueous iodide to iodine is"),
  [], {"value": 7, "tolerance": 0}, None)

q(36, "Biomolecules",
  p(r"The total number of <b><u>distinct naturally occurring amino acids</u></b> obtained by complete acidic hydrolysis of the peptide shown below is",
    img(36, 17, (130, 640, 1090, 980), "a cyclic-ended peptide chain with residues bearing cyclopropylmethyl, tert-butyl and cyclopropylmethyl side groups")),
  [], {"value": 1, "tolerance": 0}, None)

q(37, "Structure of Atom",
  p(r"In an atom, the total number of electrons having quantum numbers \(n = 4\), \(|m_l| = 1\) and \(m_s = -\frac{1}{2}\) is"),
  [], {"value": 6, "tolerance": 0}, None)

q(38, "Some Basic Concepts of Chemistry",
  p(r"If the value of Avogadro number is \(6.023 \times 10^{23}\ \mathrm{mol^{-1}}\) and the value of Boltzmann constant is \(1.380 \times 10^{-23}\ \mathrm{J\ K^{-1}}\), then the number of significant digits in the calculated value of the universal gas constant is"),
  [], {"value": 4, "tolerance": 0}, None)

at(18)

q(39, "Solutions",
  p(r"A compound \(\mathrm{H_2X}\) with molar weight of 80 g is dissolved in a solvent having density of 0.4 g ml<sup>&minus;1</sup>. Assuming no change in volume upon dissolution, the <b>molality</b> of a 3.2 molar solution is"),
  [], {"value": 8, "tolerance": 0}, None)

q(40, "Solutions",
  p(r"\(\mathrm{MX_2}\) dissociates into \(\mathrm{M^{2+}}\) and \(\mathrm{X^-}\) ions in an aqueous solution, with a degree of dissociation (\(\alpha\)) of 0.5. The ratio of the observed depression of freezing point of the aqueous solution to the value of the depression of freezing point in the absence of ionic dissociation is"),
  [], {"value": 2, "tolerance": 0}, None)

paper.save()
