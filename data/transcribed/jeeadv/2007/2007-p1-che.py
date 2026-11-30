"""JEE Advanced 2007 Paper 1, Chemistry (Q23 - Q44 as printed), from the official archived paper.
Skipped (matrix-match grid, no options): Q42, Q43, Q44."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(23, "Chemical Bonding and Molecular Structure",
  p("The species having bond order different from that in CO is"),
  opts(r"\(\mathrm{NO^-}\)", r"\(\mathrm{NO^+}\)", r"\(\mathrm{CN^-}\)", r"\(\mathrm{N_2}\)"),
  ["A"], None)

q(24, "Chemical Bonding and Molecular Structure",
  p("Among the following, the paramagnetic compound is"),
  opts(r"\(\mathrm{Na_2O_2}\)", r"\(\mathrm{O_3}\)", r"\(\mathrm{N_2O}\)", r"\(\mathrm{KO_2}\)"),
  ["D"], None)

at(11)

q(25, "General Principles and Processes of Isolation of Elements",
  p("Extraction of zinc from zinc blende is achieved by"),
  opts("electrolytic reduction", "roasting followed by reduction with carbon",
       "roasting followed by reduction with another metal", "roasting followed by self-reduction"),
  ["B"], None)

q(26, "Amines",
  p("In the following reaction,",
    img(26, 11, (150, 520, 730, 700), "Benzanilide, C6H5-NH-CO-C6H5, treated with conc. HNO3 / conc. H2SO4 to give X"),
    "the structure of the major product 'X' is"),
  opts(img(26, 11, (160, 840, 560, 1000), "Option A: benzanilide with NO2 at the meta position of the benzoyl ring"),
       img(26, 11, (570, 835, 985, 1005), "Option B: benzanilide with NO2 at the para position of the N-phenyl ring"),
       img(26, 11, (160, 1020, 560, 1200), "Option C: benzanilide with NO2 at the para position of the benzoyl ring"),
       img(26, 11, (570, 1005, 985, 1185), "Option D: benzanilide with NO2 at the meta position of the N-phenyl ring")),
  ["B"], None)

at(12)

q(27, "Hydrocarbons",
  p("The reagent(s) for the following conversion,",
    img(27, 12, (190, 210, 1040, 300), "1,2-Dibromoethane converted to ethyne (HC≡CH) by an unknown reagent"),
    "is/are"),
  opts("alcoholic KOH", r"alcoholic KOH followed by \(\mathrm{NaNH_2}\)",
       r"aqueous KOH followed by \(\mathrm{NaNH_2}\)", r"\(\mathrm{Zn/CH_3OH}\)"),
  ["B"], None)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of structural isomers for \(\mathrm{C_6H_{14}}\) is"),
  opts("3", "4", "5", "6"),
  ["C"], None)

at(13)

q(29, "Chemical Bonding and Molecular Structure",
  p(r"The percentage of p-character in the orbitals forming P&ndash;P bonds in \(\mathrm{P_4}\) is"),
  opts("25", "33", "50", "75"),
  ["D"], None)

q(30, "Solutions",
  p(r"When 20 g of naphthoic acid (\(\mathrm{C_{11}H_8O_2}\)) is dissolved in 50 g of benzene (\(K_f = 1.72\) K kg mol<sup>&minus;1</sup>), a freezing point depression of 2 K is observed. The van't Hoff factor (\(i\)) is"),
  opts("0.5", "1", "2", "3"),
  ["A"], None)

q(31, "Thermodynamics",
  p(r"The value of \(\log_{10}K\) for a reaction \(\mathrm{A \rightleftharpoons B}\) is",
    r"(Given: \(\Delta_rH^\circ_{298\,K} = -54.07\) kJ mol<sup>&minus;1</sup>, \(\Delta_rS^\circ_{298\,K} = 10\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup> and \(R = 8.314\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>; \(2.303 \times 8.314 \times 298 = 5705\))"),
  opts("5", "10", "95", "100"),
  ["B"], None)

at(14)

STMT_OPTS = opts("Statement-1 is True, Statement-2 is True; Statement-2 is a correct explanation for Statement-1",
                 "Statement-1 is True, Statement-2 is True; Statement-2 is NOT a correct explanation for Statement-1",
                 "Statement-1 is True, Statement-2 is False",
                 "Statement-1 is False, Statement-2 is True")

q(32, "The p-Block Elements",
  p("STATEMENT-1: Boron always forms covalent bond.", "because",
    r"STATEMENT-2: The small size of \(\mathrm{B^{3+}}\) favours formation of covalent bond."),
  STMT_OPTS, ["A"], None)

q(33, "The p-Block Elements",
  p("STATEMENT-1: In water, orthoboric acid behaves as a weak monobasic acid.", "because",
    "STATEMENT-2: In water, orthoboric acid acts as a proton donor."),
  STMT_OPTS, ["C"], None)

at(15)

q(34, "Alcohols, Phenols and Ethers",
  p("STATEMENT-1: <i>p</i>-Hydroxybenzoic acid has a lower boiling point than <i>o</i>-hydroxybenzoic acid.", "because",
    "STATEMENT-2: <i>o</i>-Hydroxybenzoic acid has intramolecular hydrogen bonding."),
  STMT_OPTS, ["D"], None)

q(35, "Surface Chemistry",
  p("STATEMENT-1: Micelles are formed by surfactant molecules above the critical micellar concentration (CMC).", "because",
    "STATEMENT-2: The conductivity of a solution having surfactant molecules decreases sharply at the CMC."),
  STMT_OPTS, ["B"], None)

at(16)

q(36, "The p-Block Elements",
  p("Argon is used in arc welding because of its"),
  opts("low reactivity with metal", "ability to lower the melting point of metal", "flammability", "high calorific value"),
  ["A"], None)

q(37, "The p-Block Elements",
  p(r"The structure of \(\mathrm{XeO_3}\) is"),
  opts("linear", "planar", "pyramidal", "T-shaped"),
  ["C"], None)

q(38, "The p-Block Elements",
  p(r"\(\mathrm{XeF_4}\) and \(\mathrm{XeF_6}\) are expected to be"),
  opts("oxidizing", "reducing", "unreactive", "strongly basic"),
  ["A", "B"], None,
  note="The official paper prints two accepted answers for this question: (A) OR (B).")

PARA = ("Chemical reactions involve interaction of atoms and molecules. A large number of atoms/molecules (approximately 6.023 &times; 10<sup>23</sup>) are present in a few grams of any chemical compound varying with their atomic/molecular masses. To handle such large numbers conveniently, the mole concept was introduced. This concept has implications in diverse areas such as analytical chemistry, biochemistry, electrochemistry and radiochemistry. The following example illustrates a typical case, involving chemical/electrochemical reaction, which requires a clear understanding of the mole concept.",
        "A 4.0 molar aqueous solution of NaCl is prepared and 500 mL of this solution is electrolysed. This leads to the evolution of chlorine gas at one of the electrodes (atomic mass: Na = 23, Hg = 200; 1 Faraday = 96500 coulombs).")

at(17)

q(39, "Electrochemistry",
  p(*PARA, "The total number of moles of chlorine gas evolved is"),
  opts("0.5", "1.0", "2.0", "3.0"),
  ["B"], None)

at(18)

q(40, "Electrochemistry",
  p(*PARA, "If the cathode is a Hg electrode, the maximum weight (g) of amalgam formed from this solution is"),
  opts("200", "225", "400", "446"),
  ["D"], None)

at(19)

q(41, "Electrochemistry",
  p(*PARA, "The total charge (coulombs) required for complete electrolysis is"),
  opts("24125", "48250", "96500", "193000"),
  ["D"], None)

paper.save()
