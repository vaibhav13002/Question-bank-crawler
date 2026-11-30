"""JEE Advanced 2012 Paper 1, Chemistry (Q21 - Q40 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(21, "Chemical Bonding and Molecular Structure",
  p(r"In allene (\(\mathrm{C_3H_4}\)), the type(s) of hybridisation of the carbon atoms is (are)"),
  opts(r"\(sp\) and \(sp^3\)", r"\(sp\) and \(sp^2\)", r"only \(sp^2\)", r"\(sp^2\) and \(sp^3\)"),
  ["B"], None)

q(22, "States of Matter",
  p(r"For one mole of a van der Waals gas when \(b = 0\) and \(T = 300\) K, the \(PV\) vs. \(1/V\) plot is shown below. The value of the van der Waals constant \(a\) (atm.liter<sup>2</sup> mol<sup>&minus;2</sup>) is",
    img(22, 12, (165, 790, 650, 1225), "graph of PV (liter-atm mol^-1) against 1/V (mol liter^-1), a straight line falling from 24.6 at 1/V = 0; PV = 21.6 at 1/V = 2.0 and PV = 20.1 at 1/V = 3.0; graph not to scale")),
  opts("1.0", "4.5", "1.5", "3.0"),
  ["C"], None)

at(13)

q(23, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of optically active products obtained from the <b>complete</b> ozonolysis of the given compound is",
    img(23, 13, (120, 270, 745, 395), "the compound CH3-CH=CH-C*(CH3)(H)-CH=CH-C*(H)(CH3)-CH=CH-CH3 with two stereocentres drawn with wedge and dashed bonds")),
  opts("0", "1", "2", "4"),
  ["A"], None)

q(24, "The Solid State",
  p(r"A compound \(\mathrm{M_pX_q}\) has cubic close packing (ccp) arrangement of X. Its unit cell structure is shown below. The empirical formula of the compound is",
    img(24, 13, (120, 670, 610, 1040), "cubic unit cell with X (circles) at the corners and face centres and M (squares) at the body centre and on the body diagonals near four alternate corners; key: M = square, X = circle")),
  opts("MX", r"\(\mathrm{MX_2}\)", r"\(\mathrm{M_2X}\)", r"\(\mathrm{M_5X_{14}}\)"),
  ["B"], None)

q(25, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The number of aldol reaction(s) that occurs in the given transformation is",
    img(25, 13, (120, 1250, 710, 1365), "CH3CHO + 4 HCHO with conc. aq. NaOH gives pentaerythritol, C(CH2OH)4")),
  opts("1", "2", "3", "4"),
  ["C"], None)

at(14)

q(26, "The d- and f-Block Elements",
  p(r"The colour of light absorbed by an aqueous solution of \(\mathrm{CuSO_4}\) is"),
  opts("orange-red", "blue-green", "yellow", "violet"),
  ["A"], None)

q(27, "Chemistry in Everyday Life",
  p(r"The carboxyl functional group (&minus;COOH) is present in"),
  opts("picric acid", "barbituric acid", "ascorbic acid", "aspirin"),
  ["D"], None)

q(28, "Structure of Atom",
  p(r"The kinetic energy of an electron in the second Bohr orbit of a hydrogen atom is [\(a_0\) is Bohr radius]"),
  opts(r"\(\frac{h^2}{4\pi^2 m a_0^2}\)", r"\(\frac{h^2}{16\pi^2 m a_0^2}\)", r"\(\frac{h^2}{32\pi^2 m a_0^2}\)", r"\(\frac{h^2}{64\pi^2 m a_0^2}\)"),
  ["C"], None)

q(29, "Redox Reactions",
  p(r"Which ordering of compounds is according to the decreasing order of the oxidation state of nitrogen?"),
  opts(r"\(\mathrm{HNO_3, NO, NH_4Cl, N_2}\)", r"\(\mathrm{HNO_3, NO, N_2, NH_4Cl}\)", r"\(\mathrm{HNO_3, NH_4Cl, NO, N_2}\)", r"\(\mathrm{NO, HNO_3, NH_4Cl, N_2}\)"),
  ["B"], None)

q(30, "Coordination Compounds",
  p(r"As per IUPAC nomenclature, the name of the complex \(\mathrm{[Co(H_2O)_4(NH_3)_2]Cl_3}\) is"),
  opts("Tetraaquadiaminecobalt (III) chloride", "Tetraaquadiamminecobalt (III) chloride", "Diaminetetraaquacobalt (III) chloride", "Diamminetetraaquacobalt (III) chloride"),
  ["D"], None)

at(15)

q(31, "Alcohols, Phenols and Ethers",
  p(r"Identify the binary mixture(s) that can be separated into individual compounds, by differential extraction, as shown in the given scheme.",
    img(31, 15, (130, 475, 985, 640), "scheme: a binary mixture containing Compound 1 and Compound 2 is treated with NaOH (aq) to give Compound 1 + Compound 2, and with NaHCO3 (aq) to give Compound 1 + Compound 2")),
  opts(r"\(\mathrm{C_6H_5OH}\) and \(\mathrm{C_6H_5COOH}\)", r"\(\mathrm{C_6H_5COOH}\) and \(\mathrm{C_6H_5CH_2OH}\)", r"\(\mathrm{C_6H_5CH_2OH}\) and \(\mathrm{C_6H_5OH}\)", r"\(\mathrm{C_6H_5CH_2OH}\) and \(\mathrm{C_6H_5CH_2COOH}\)"),
  ["B", "D"], None, multi=True)

q(32, "Surface Chemistry",
  p(r"Choose the correct reason(s) for the stability of the <b>lyophobic</b> colloidal particles."),
  opts("Preferential adsorption of ions on their surface from the solution",
       "Preferential adsorption of solvent on their surface from the solution",
       "Attraction between different particles having opposite charges on their surface",
       "Potential difference between the fixed layer and the diffused layer of opposite charges around the colloidal particles"),
  ["A", "D"], None, multi=True)

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Which of the following molecules, in pure form, is (are) <b>unstable</b> at room temperature ?"),
  opts(img(33, 15, (184, 1232, 262, 1322), "cyclohexa-1,3-diene"),
       img(33, 15, (430, 1232, 500, 1322), "cyclobutadiene"),
       img(33, 15, (672, 1232, 770, 1352), "cyclopentadienone"),
       img(33, 15, (915, 1232, 1030, 1392), "cycloheptatrienone (tropone)")),
  ["B", "C"], None, multi=True)

at(16)

q(34, "The p-Block Elements",
  p(r"Which of the following hydrogen halides react(s) with \(\mathrm{AgNO_3}\)(aq) to give a precipitate that dissolves in \(\mathrm{Na_2S_2O_3}\)(aq) ?"),
  opts("HCl", "HF", "HBr", "HI"),
  ["A", "C", "D"], None, multi=True)

q(35, "Thermodynamics",
  p(r"For an ideal gas, consider only \(P\)-\(V\) work in going from an initial state \(X\) to the final state \(Z\). The final state \(Z\) can be reached by either of the two paths shown in the figure. Which of the following choice(s) is (are) correct ? [take \(\Delta S\) as change in entropy and \(w\) as work done]",
    img(35, 16, (160, 575, 590, 925), "P (atmosphere) against V (liter): X to Y at constant pressure (horizontal), then Y to Z at constant volume (vertical down); a dashed direct path from X to Z")),
  opts(r"\(\Delta S_{x \to z} = \Delta S_{x \to y} + \Delta S_{y \to z}\)",
       r"\(w_{x \to z} = w_{x \to y} + w_{y \to z}\)",
       r"\(w_{x \to y \to z} = w_{x \to y}\)",
       r"\(\Delta S_{x \to y \to z} = \Delta S_{x \to y}\)"),
  ["A", "C"], None, multi=True)

at(17)

q(36, "Biomolecules",
  p(r"The substituents \(\mathbf{R_1}\) and \(\mathbf{R_2}\) for nine peptides are listed in the table given below. How many of these peptides are positively charged at pH = 7.0 ?",
    img(36, 17, (115, 440, 850, 1030), "a tetrapeptide H3N+-CH(H)-CO-NH-CH(R1)-CO-NH-CH(R2)-CO-NH-CH(H)-COO-, and a table of R1 and R2 for peptides I to IX: I H, H; II H, CH3; III CH2COOH, H; IV CH2CONH2, (CH2)4NH2; V CH2CONH2, CH2CONH2; VI (CH2)4NH2, (CH2)4NH2; VII CH2COOH, CH2CONH2; VIII CH2OH, (CH2)4NH2; IX (CH2)4NH2, CH3")),
  [], {"value": 4, "tolerance": 0}, None)

q(37, "Classification of Elements and Periodicity in Properties",
  p(r"The periodic table consists of 18 groups. An isotope of copper, on bombardment with protons, undergoes a nuclear reaction yielding element <b>X</b> as shown below. To which group, element <b>X</b> belongs in the periodic table ?",
    r"\(^{63}_{29}\mathrm{Cu} + {}^{1}_{1}\mathrm{H} \to 6\,{}^{1}_{0}\mathrm{n} + \alpha + 2\,{}^{1}_{1}\mathrm{H} + \mathbf{X}\)"),
  [], {"value": 8, "tolerance": 0}, None)

at(18)

q(38, "Biomolecules",
  p(r"When the following aldohexose exists in its <b>D</b>-configuration, the total number of stereoisomers in its pyranose form is",
    img(38, 18, (170, 280, 275, 490), "aldohexose chain: CHO, CH2, CHOH, CHOH, CHOH, CH2OH")),
  [], {"value": 8, "tolerance": 0}, None)

q(39, "Solutions",
  p(r"29.2% (w/w) HCl stock solution has a density of 1.25 g mL<sup>&minus;1</sup>. The molecular weight of HCl is 36.5 g mol<sup>&minus;1</sup>. The volume (mL) of stock solution required to prepare a 200 mL solution of 0.4 M HCl is"),
  [], {"value": 8, "tolerance": 0}, None)

q(40, "Chemical Kinetics",
  p(r"An organic compound undergoes first-order decomposition. The time taken for its decomposition to 1/8 and 1/10 of its initial concentration are \(t_{1/8}\) and \(t_{1/10}\) respectively. What is the value of \(\frac{[t_{1/8}]}{[t_{1/10}]} \times 10\)? (take \(\log_{10}2 = 0.3\))"),
  [], {"value": 9, "tolerance": 0}, None)

paper.save()
