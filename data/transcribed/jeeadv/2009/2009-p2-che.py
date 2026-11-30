"""JEE Advanced 2009 Paper 2, Chemistry (Q1 - Q19 as printed), from the official archived paper, which prints the official answers.

Skipped (matrix-match grid, no options): Q10, Q11.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2009-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Chemical Kinetics",
  p(r"For a first order reaction \(\mathrm{A \rightarrow P}\), the temperature (T) dependent rate constant (\(k\)) was found to follow the equation \(\log k = -(2000)\frac{1}{T} + 6.0\). The pre-exponential factor A and the activation energy \(E_a\), respectively, are"),
  opts(r"\(1.0 \times 10^6\ \mathrm{s^{-1}}\) and \(9.2\ \mathrm{kJ\ mol^{-1}}\)",
       r"\(6.0\ \mathrm{s^{-1}}\) and \(16.6\ \mathrm{kJ\ mol^{-1}}\)",
       r"\(1.0 \times 10^6\ \mathrm{s^{-1}}\) and \(16.6\ \mathrm{kJ\ mol^{-1}}\)",
       r"\(1.0 \times 10^6\ \mathrm{s^{-1}}\) and \(38.3\ \mathrm{kJ\ mol^{-1}}\)"),
  ["D"], None)

q(2, "Coordination Compounds",
  p(r"The spin only magnetic moment value (in Bohr magneton units) of \(\mathrm{Cr(CO)_6}\) is"),
  opts("0", "2.84", "4.90", "5.92"),
  ["A"], None)

q(3, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"In the following carbocation, H/\(\mathrm{CH_3}\) that is most likely to migrate to the positively charged carbon is",
    img(3, 1, (190, 940, 430, 1035), "Carbocation with five numbered carbons: C-1 is CH3, C-2 bears H and OH, C-3 is the positively charged carbon bearing H, C-4 bears H and CH3, C-5 is CH3")),
  opts(r"\(\mathrm{CH_3}\) at C-4", "H at C-4", r"\(\mathrm{CH_3}\) at C-2", "H at C-2"),
  ["D"], None)

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct stability order of the following resonance structures is",
    img(4, 1, (150, 1245, 590, 1335), "Four resonance structures of diazomethane: (I) H2C=N(+)=N(-), (II) H2C(+)-N=N(-), (III) H2C(-)-N(+)≡N, (IV) H2C(-)-N=N(+)")),
  opts(r"(I) > (II) > (IV) > (III)", r"(I) > (III) > (II) > (IV)", r"(II) > (I) > (III) > (IV)", r"(III) > (I) > (IV) > (II)"),
  ["B"], None)

at(2)

q(5, "Electrochemistry",
  p(r"For the reduction of \(\mathrm{NO_3^-}\) ion in an aqueous solution, \(E^0\) is +0.96 V. Values of \(E^0\) for some metal ions are given below",
    r"\(\mathrm{V^{2+}(aq) + 2e^- \rightarrow V}\), \(E^0 = -1.19\) V",
    r"\(\mathrm{Fe^{3+}(aq) + 3e^- \rightarrow Fe}\), \(E^0 = -0.04\) V",
    r"\(\mathrm{Au^{3+}(aq) + 3e^- \rightarrow Au}\), \(E^0 = +1.40\) V",
    r"\(\mathrm{Hg^{2+}(aq) + 2e^- \rightarrow Hg}\), \(E^0 = +0.86\) V",
    r"The pair(s) of metals that is(are) oxidized by \(\mathrm{NO_3^-}\) in aqueous solution is(are)"),
  opts("V and Hg", "Hg and Fe", "Fe and Au", "Fe and V"),
  ["A", "B", "D"], None, multi=True)

q(6, "Thermodynamics",
  p("Among the following, the state function(s) is(are)"),
  opts("Internal energy", "Irreversible expansion work", "Reversible expansion work", "Molar enthalpy"),
  ["A", "D"], None, multi=True)

q(7, "The p-Block Elements",
  p(r"In the reaction",
    r"\[\mathrm{2X + B_2H_6 \rightarrow [BH_2(X)_2]^+ [BH_4]^-}\]",
    r"the amine(s) \(\mathbf{X}\) is(are)"),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{CH_3NH_2}\)", r"\(\mathrm{(CH_3)_2NH}\)", r"\(\mathrm{(CH_3)_3N}\)"),
  ["A", "B", "C"], None, multi=True)

q(8, "The p-Block Elements",
  p(r"The nitrogen oxide(s) that contain(s) N-N bond(s) is(are)"),
  opts(r"\(\mathrm{N_2O}\)", r"\(\mathrm{N_2O_3}\)", r"\(\mathrm{N_2O_4}\)", r"\(\mathrm{N_2O_5}\)"),
  ["A", "B", "C"], None, multi=True)

at(3)

q(9, "Biomolecules",
  p(r"The correct statement(s) about the following sugars \(\mathbf{X}\) and \(\mathbf{Y}\) is(are)",
    img(9, 3, (120, 100, 745, 290), "Sugar X: a disaccharide of a glucopyranose unit and a fructofuranose unit joined through their anomeric carbons; sugar Y: a disaccharide of two glucopyranose units joined by a glycosidic linkage")),
  opts(r"\(\mathbf{X}\) is a reducing sugar and \(\mathbf{Y}\) is a non-reducing sugar",
       r"\(\mathbf{X}\) is a non-reducing sugar and \(\mathbf{Y}\) is a reducing sugar",
       r"The glucosidic linkages in \(\mathbf{X}\) and \(\mathbf{Y}\) are \(\alpha\) and \(\beta\), respectively",
       r"The glucosidic linkages in \(\mathbf{X}\) and \(\mathbf{Y}\) are \(\beta\) and \(\alpha\), respectively"),
  ["B", "C"], None, multi=True)

at(4)

q(12, "Thermodynamics",
  p(r"In a constant volume calorimeter, 3.5 g of a gas with molecular weight 28 was burnt in excess oxygen at 298.0 K. The temperature of the calorimeter was found to increase from 298.0 K to 298.45 K due to the combustion process. Given that the heat capacity of the calorimeter is 2.5 kJ \(\mathrm{K^{-1}}\), the numerical value for the enthalpy of combustion of the gas in kJ \(\mathrm{mol^{-1}}\) is"),
  [], {"value": 9, "tolerance": 0}, None)

at(5)

q(13, "States of Matter",
  p(r"At 400 K, the root mean square (rms) speed of a gas \(\mathbf{X}\) (molecular weight = 40) is equal to the most probable speed of gas \(\mathbf{Y}\) at 60 K. The molecular weight of the gas \(\mathbf{Y}\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(14, "Equilibrium",
  p(r"The dissociation constant of a substituted benzoic acid at 25&deg;C is \(1.0 \times 10^{-4}\). The pH of a 0.01 M solution of its sodium salt is"),
  [], {"value": 8, "tolerance": 0}, None)

q(15, "Structure of Atom",
  p(r"The total number of \(\alpha\) and \(\beta\) particles emitted in the nuclear reaction \(^{238}_{92}\mathrm{U} \rightarrow\ ^{214}_{82}\mathrm{Pb}\) is"),
  [], {"value": 8, "tolerance": 0}, None)

q(16, "The d- and f-Block Elements",
  p(r"The oxidation number of Mn in the product of alkaline oxidative fusion of \(\mathrm{MnO_2}\) is"),
  [], {"value": 6, "tolerance": 0}, None)

q(17, "Coordination Compounds",
  p(r"The number of water molecule(s) directly bonded to the metal centre in \(\mathrm{CuSO_4 \cdot 5H_2O}\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(18, "The p-Block Elements",
  p(r"The coordination number of Al in the crystalline state of \(\mathrm{AlCl_3}\) is"),
  [], {"value": 6, "tolerance": 0}, None)

q(19, "Hydrocarbons",
  p(r"The total number of cyclic structural as well as stereo isomers possible for a compound with the molecular formula \(\mathrm{C_5H_{10}}\) is"),
  [], {"value": 7, "tolerance": 0}, None)

paper.save()
