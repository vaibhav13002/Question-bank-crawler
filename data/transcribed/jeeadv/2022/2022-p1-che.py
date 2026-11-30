"""JEE Advanced 2022 Paper 1, Chemistry (Q1 - Q18 as printed), from the official question paper (answers from Resonance's answer key, provisional)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-p1-che")
q, img, at = paper.q, paper.img, paper.at

KEY = "Resonance answer key (provisional, not the official final key)"

at(22)

q(1, "Thermodynamics",
  p(r"2 mol of Hg(<i>g</i>) is combusted in a fixed volume bomb calorimeter with excess of \(\mathrm{O_2}\) at 298 K and 1 atm into HgO(<i>s</i>). During the reaction, temperature increases from 298.0 K to 312.8 K. If heat capacity of the bomb calorimeter and enthalpy of formation of Hg(<i>g</i>) are 20.00 kJ K<sup>&minus;1</sup> and 61.32 kJ mol<sup>&minus;1</sup> at 298 K, respectively, the calculated standard molar enthalpy of formation of HgO(<i>s</i>) at 298 K is X kJ mol<sup>&minus;1</sup>. The value of |X| is ________.",
    r"[Given: Gas constant R = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>]"),
  [], {"value": 90.4, "tolerance": 0.01}, None, key=KEY)

q(2, "Electrochemistry",
  p(r"The reduction potential (\(E^0\), in V) of \(\mathrm{MnO_4^-(aq)/Mn(s)}\) is ______.",
    r"[Given: \(E^0_{(\mathrm{MnO_4^-(aq)/MnO_2(s)})} = 1.68\) V; \(E^0_{(\mathrm{MnO_2(s)/Mn^{2+}(aq)})} = 1.21\) V; \(E^0_{(\mathrm{Mn^{2+}(aq)/Mn(s)})} = -1.03\) V]"),
  [], {"value": 0.77, "tolerance": 0.01}, None, key=KEY)

at(23)

q(3, "Equilibrium",
  p(r"A solution is prepared by mixing 0.01 mol each of \(\mathrm{H_2CO_3}\), \(\mathrm{NaHCO_3}\), \(\mathrm{Na_2CO_3}\), and NaOH in 100 mL of water. <i>p</i>H of the resulting solution is _______.",
    r"[Given: <i>p</i>K<sub>a1</sub> and <i>p</i>K<sub>a2</sub> of \(\mathrm{H_2CO_3}\) are 6.37 and 10.32, respectively; log 2 = 0.30]"),
  [], {"value": 10.02, "tolerance": 0.01}, None, key=KEY)

q(4, "The p-Block Elements",
  p(r"The treatment of an aqueous solution of 3.74 g of \(\mathrm{Cu(NO_3)_2}\) with excess KI results in a brown solution along with the formation of a precipitate. Passing \(\mathrm{H_2S}\) through this brown solution gives another precipitate <b>X</b>. The amount of <b>X</b> (in g) is ________.",
    "[Given: Atomic mass of H = 1, N = 14, O = 16, S = 32, K = 39, Cu = 63, I = 127]"),
  [], {"value": 0.32, "tolerance": 0.01}, None, key=KEY)

q(5, "The p-Block Elements",
  p(r"Dissolving 1.24 g of white phosphorous in boiling NaOH solution in an inert atmosphere gives a gas <b>Q</b>. The amount of \(\mathrm{CuSO_4}\) (in g) required to completely consume the gas <b>Q</b> is _______.",
    "[Given: Atomic mass of H = 1, O = 16, Na = 23, P = 31, S = 32, Cu = 63]"),
  [], {"value": 2.38, "tolerance": 0.01}, None, key=KEY)

at(24)

q(6, "Haloalkanes and Haloarenes",
  p("Consider the following reaction.",
    img(6, 24, (160, 205, 670, 375), "4-bromobenzyl alcohol (benzene ring with a CH2OH group and a para bromine) treated with red phosphorus and Br2 to give R, the major product"),
    r"On estimation of bromine in 1.00 g of <b>R</b> using Carius method, the amount of AgBr formed (in g) is ________.",
    "[Given: Atomic mass of H = 1, C = 12, O = 16, P = 31, Br = 80, Ag = 108]"),
  [], {"value": 1.5, "tolerance": 0.01}, None, key=KEY)

q(7, "Haloalkanes and Haloarenes",
  p(r"The weight percentage of hydrogen in <b>Q</b>, formed in the following reaction sequence, is ________.",
    img(7, 24, (165, 730, 740, 860), "chlorobenzene treated with 1. NaOH, 623 K, 300 atm and 2. conc. H2SO4 and then conc. HNO3 to give Q, the major product"),
    "[Given: Atomic mass of H = 1, C = 12, N = 14, O = 16, S = 32, Cl = 35]"),
  [], {"value": 1.31, "tolerance": 0.01}, None, key=KEY)

q(8, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"If the reaction sequence given below is carried out with 15 moles of acetylene, the amount of the product <b>D</b> formed (in g) is ________.",
    img(8, 24, (165, 1260, 1010, 1370), "acetylene over red hot iron tube gives A (80%); A with 1-chloropropane and AlCl3 gives B (50%); B with 1. O2 and 2. H3O+, losing acetone, gives C (50%); C with CH3COCl and pyridine gives D (100%)"),
    "The yields of <b>A</b>, <b>B</b>, <b>C</b> and <b>D</b> are given in parentheses.",
    "[Given: Atomic mass of H = 1, C = 12, O = 16, Cl = 35]"),
  [], {"value": 136, "tolerance": 0}, None, key=KEY)

at(25)

q(9, "Chemical Bonding and Molecular Structure",
  p(r"For diatomic molecules, the correct statement(s) about the molecular orbitals formed by the overlap of two \(2p_z\) orbitals is(are)"),
  opts(r"\(\sigma\) orbital has a total of two nodal planes.",
       r"\(\sigma^*\) orbital has one node in the <i>xz</i>-plane containing the molecular axis.",
       r"\(\pi\) orbital has one node in the plane which is perpendicular to the molecular axis and goes through the center of the molecule.",
       r"\(\pi^*\) orbital has one node in the <i>xy</i>-plane containing the molecular axis."),
  ["A", "D"], None, multi=True, key=KEY)

q(10, "Surface Chemistry",
  p("The correct option(s) related to adsorption processes is(are)"),
  opts("Chemisorption results in a unimolecular layer.",
       r"The enthalpy change during physisorption is in the range of 100 to 140 kJ mol<sup>&minus;1</sup>.",
       "Chemisorption is an endothermic process.",
       "Lowering the temperature favors physisorption processes."),
  ["A", "D"], None, multi=True, key=KEY)

at(26)

q(11, "General Principles and Processes of Isolation of Elements",
  p("The electrochemical extraction of aluminum from bauxite ore involves"),
  opts(r"the reaction of \(\mathrm{Al_2O_3}\) with coke (C) at a temperature &gt; 2500 &deg;C.",
       r"the neutralization of aluminate solution by passing \(\mathrm{CO_2}\) gas to precipitate hydrated alumina (\(\mathrm{Al_2O_3{\cdot}3H_2O}\)).",
       r"the dissolution of \(\mathrm{Al_2O_3}\) in hot aqueous NaOH.",
       r"the electrolysis of \(\mathrm{Al_2O_3}\) mixed with \(\mathrm{Na_3AlF_6}\) to give Al and \(\mathrm{CO_2}\)."),
  ["B", "C", "D"], None, multi=True, key=KEY)

q(12, "The p-Block Elements",
  p(r"The treatment of galena with \(\mathrm{HNO_3}\) produces a gas that is"),
  opts("paramagnetic", "bent in geometry", "an acidic oxide", "colorless"),
  ["A", "D"], None, multi=True, key=KEY)

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p("Considering the reaction sequence given below, the correct statement(s) is(are)",
    img(13, 26, (180, 905, 1050, 1085), "propanoic acid treated with 1. Br2, red phosphorus and 2. H2O to give P; P treated with 1. potassium phthalimide, 2. NaOH, 3. H3O+ to give Q plus phthalic acid (benzene-1,2-dicarboxylic acid)")),
  opts(r"<b>P</b> can be reduced to a primary alcohol using \(\mathrm{NaBH_4}\).",
       r"Treating <b>P</b> with conc. \(\mathrm{NH_4OH}\) solution followed by acidification gives <b>Q</b>.",
       r"Treating <b>Q</b> with a solution of \(\mathrm{NaNO_2}\) in aq. HCl liberates \(\mathrm{N_2}\).",
       r"<b>P</b> is more acidic than \(\mathrm{CH_3CH_2COOH}\)."),
  ["B", "C", "D"], None, multi=True, key=KEY)

at(27)

q(14, "Amines",
  p("Considering the following reaction sequence,",
    img(14, 27, (170, 215, 800, 462), "4-nitrotoluene converted by reagent P to Q, Q by reagent R to S, S with H2O to T, and S by reagent U to benzoic acid"),
    "the correct option(s) is(are)"),
  opts(r"<b>P</b> = \(\mathrm{H_2}\)/Pd, ethanol; <b>R</b> = \(\mathrm{NaNO_2}\)/HCl; <b>U</b> = 1. \(\mathrm{H_3PO_2}\); 2. \(\mathrm{KMnO_4}\)&ndash;KOH, heat",
       img(14, 27, (250, 660, 1060, 775), "option B: P = Sn/HCl, R = HNO2, S = 4-methylbenzenediazonium chloride"),
       img(14, 27, (250, 810, 1060, 915), "option C: S = 4-methylbenzenediazonium chloride, T = 4-methylphenol (p-cresol), U = 1. CH3CH2OH; 2. KMnO4-KOH, heat"),
       img(14, 27, (255, 960, 1060, 1055), "option D: Q = 4-nitrobenzoic acid, R = H2/Pd, ethanol, T = 4-methylphenol (p-cresol)")),
  ["A", "B", "C"], None, multi=True, key=KEY)

at(29)

q(15, "Chemical Kinetics",
  p(r"Match the rate expressions in LIST-I for the decomposition of X with the corresponding profiles provided in LIST-II. \(X_s\) and k are constants having appropriate units.",
    r"<b>LIST-I</b>",
    r"(I) rate \(= \frac{k[X]}{X_s + [X]}\), under all possible initial concentrations of X",
    r"(II) rate \(= \frac{k[X]}{X_s + [X]}\), where initial concentrations of X are much less than \(X_s\)",
    r"(III) rate \(= \frac{k[X]}{X_s + [X]}\), where initial concentrations of X are much higher than \(X_s\)",
    r"(IV) rate \(= \frac{k[X]^2}{X_s + [X]}\), where initial concentration of X is much higher than \(X_s\)",
    r"<b>LIST-II</b>",
    img(15, 29, (700, 240, 1020, 1300), "LIST-II profiles: (P) half-life against initial concentration of X, a rising straight line with a positive intercept; (Q) half-life against initial concentration, a horizontal line; (R) rate against initial concentration, a curve rising and levelling off; (S) [X] against time, a falling straight line; (T) ln[X] against time, a falling straight line")),
  opts(r"I &rarr; P; II &rarr; Q; III &rarr; S; IV &rarr; T",
       r"I &rarr; R; II &rarr; S; III &rarr; S; IV &rarr; T",
       r"I &rarr; P; II &rarr; Q; III &rarr; Q; IV &rarr; R",
       r"I &rarr; R; II &rarr; S; III &rarr; Q; IV &rarr; R"),
  ["A"], None, key=KEY)

at(30)

q(16, "The s-Block Elements",
  p("LIST-I contains compounds and LIST-II contains reactions",
    r"<b>LIST-I</b>",
    r"(I) \(\mathrm{H_2O_2}\)", r"(II) \(\mathrm{Mg(OH)_2}\)", r"(III) \(\mathrm{BaCl_2}\)", r"(IV) \(\mathrm{CaCO_3}\)",
    r"<b>LIST-II</b>",
    r"(P) \(\mathrm{Mg(HCO_3)_2 + Ca(OH)_2 \rightarrow}\)",
    r"(Q) \(\mathrm{BaO_2 + H_2SO_4 \rightarrow}\)",
    r"(R) \(\mathrm{Ca(OH)_2 + MgCl_2 \rightarrow}\)",
    r"(S) \(\mathrm{BaO_2 + HCl \rightarrow}\)",
    r"(T) \(\mathrm{Ca(HCO_3)_2 + Ca(OH)_2 \rightarrow}\)",
    "Match each compound in LIST-I with its formation reaction(s) in LIST-II, and choose the correct option"),
  opts(r"I &rarr; Q; II &rarr; P; III &rarr; S; IV &rarr; R",
       r"I &rarr; T; II &rarr; P; III &rarr; Q; IV &rarr; R",
       r"I &rarr; T; II &rarr; R; III &rarr; Q; IV &rarr; P",
       r"I &rarr; Q; II &rarr; R; III &rarr; S; IV &rarr; P"),
  ["D"], None, key=KEY)

q(17, "Coordination Compounds",
  p("LIST-I contains metal species and LIST-II contains their properties.",
    r"<b>LIST-I</b>",
    r"(I) \(\mathrm{[Cr(CN)_6]^{4-}}\)", r"(II) \(\mathrm{[RuCl_6]^{2-}}\)", r"(III) \(\mathrm{[Cr(H_2O)_6]^{2+}}\)", r"(IV) \(\mathrm{[Fe(H_2O)_6]^{2+}}\)",
    r"<b>LIST-II</b>",
    r"(P) \(t_{2g}\) orbitals contain 4 electrons",
    r"(Q) &mu;(spin-only) = 4.9 BM",
    "(R) low spin complex ion",
    "(S) metal ion in 4+ oxidation state",
    r"(T) \(d^4\) species",
    "[Given: Atomic number of Cr = 24, Ru = 44, Fe = 26]",
    "Match each metal species in LIST-I with their properties in LIST-II, and choose the correct option"),
  opts(r"I &rarr; R, T; II &rarr; P, S; III &rarr; Q, T; IV &rarr; P, Q",
       r"I &rarr; R, S; II &rarr; P, T; III &rarr; P, Q; IV &rarr; Q, T",
       r"I &rarr; P, R; II &rarr; R, S; III &rarr; R, T; IV &rarr; P, T",
       r"I &rarr; Q, T; II &rarr; S, T; III &rarr; P, T; IV &rarr; Q, R"),
  ["A"], None, key=KEY)

at(31)

q(18, "Practical Chemistry",
  p("Match the compounds in LIST-I with the observations in LIST-II, and choose the correct option.",
    r"<b>LIST-I</b>",
    "(I) Aniline", r"(II) <i>o</i>-Cresol", "(III) Cysteine", "(IV) Caprolactam",
    r"<b>LIST-II</b>",
    r"(P) Sodium fusion extract of the compound on boiling with \(\mathrm{FeSO_4}\), followed by acidification with conc. \(\mathrm{H_2SO_4}\), gives Prussian blue color.",
    "(Q) Sodium fusion extract of the compound on treatment with sodium nitroprusside gives blood red color.",
    r"(R) Addition of the compound to a saturated solution of \(\mathrm{NaHCO_3}\) results in effervescence.",
    "(S) The compound reacts with bromine water to give a white precipitate.",
    r"(T) Treating the compound with neutral \(\mathrm{FeCl_3}\) solution produces violet color."),
  opts(r"I &rarr; P, Q; II &rarr; S; III &rarr; Q, R; IV &rarr; P",
       r"I &rarr; P; II &rarr; R, S; III &rarr; R; IV &rarr; Q, S",
       r"I &rarr; Q, S; II &rarr; P, T; III &rarr; P; IV &rarr; S",
       r"I &rarr; P, S; II &rarr; T; III &rarr; Q, R; IV &rarr; P"),
  ["D"], None, key=KEY)

paper.save()
