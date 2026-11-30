"""JEE Advanced 2021 Paper 1, Chemistry (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF; answers from Resonance's answer key (v3)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Hydrocarbons",
  p("The major product formed in the following reaction is",
    img(1, 3, (170, 455, 520, 548), "a molecule with a terminal alkyne and an internal alkyne, treated with NaNH2, Na and liquid NH3")),
  opts(img(1, 3, (202, 548, 475, 582), "a terminal alkene and a trans internal alkene"),
       img(1, 3, (705, 548, 955, 598), "a terminal alkyne and a trans internal alkene"),
       img(1, 3, (202, 597, 455, 640), "a terminal alkyne and a cis internal alkene"),
       img(1, 3, (705, 597, 980, 640), "a terminal alkene and a cis internal alkene")),
  ["B"],
  p("It is a Birch reduction. In Birch reduction only an internal alkyne can be reduced to a trans alkene, while a terminal alkyne cannot be reduced to an alkene."))

q(2, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Among the following, the conformation that corresponds to the most stable conformation of meso-butane-2,3-diol is"),
  opts(img(2, 3, (205, 785, 430, 985), "Newman projection with OH up and OH down, H upper left and Me upper right, Me lower left and H lower right"),
       img(2, 3, (640, 785, 880, 985), "Newman projection with OH up, OH upper right, H upper left, Me down, H lower left and Me lower right"),
       img(2, 3, (205, 985, 430, 1172), "Newman projection with OH up, OH upper right, Me upper left, H down, H lower left and Me lower right"),
       img(2, 3, (640, 985, 880, 1172), "Newman projection with OH up, OH upper right, H upper left, Me lower left, H lower right, Me down")),
  ["B"],
  p(r"C and D are not meso compounds but A and B are meso compounds, and out of A and B, B is more stable due to intramolecular hydrogen bonding."))

at(4)

q(3, "The Solid State",
  p(r"For the given close packed structure of a salt made of cation X and anion Y shown below (ions of only one face are shown for clarity), the packing fraction is approximately (packing fraction = \(\frac{\text{packing efficiency}}{100}\))",
    img(3, 4, (490, 250, 770, 475), "a cubic unit cell face with anions Y at the corners and a cation X in contact with four Y ions")),
  opts("0.74", "0.63", "0.52", "0.48"),
  ["B"],
  p(r"\(2[r_x + r_y] = \sqrt{2}\,a\) &nbsp; &nbsp; \(\{a = 2r_y;\ r_y = 0.59\}\)",
    r"\(2[r_x + r_y] = \sqrt{2}\,(2r_y)\)",
    r"\(2r_x = 2\sqrt{2}\,r_y - 2r_y\)",
    r"\(r_x = r_y[\sqrt{2} - 1]\)",
    r"\(r_x = 0.414\,r_y = 0.207\,a\)",
    r"Packing fraction \(= \frac{3 \times \frac{4}{3}\pi r_x^3 + \frac{4}{3}\pi r_y^3}{a^3} = 0.63\)"))

q(4, "Coordination Compounds",
  p(r"The calculated spin only magnetic moments of \(\mathrm{[Cr(NH_3)_6]^{3+}}\) and \(\mathrm{[CuF_6]^{3-}}\) in BM, respectively, are",
    "(Atomic numbers of Cr and Cu are 24 and 29, respectively)"),
  opts("3.87 and 2.84", "4.90 and 1.73", "3.87 and 1.73", "4.90 and 2.84"),
  ["A"],
  p(r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\): \(\mathrm{Cr^{3+}}\), \(3d^3\), unpaired \(e^-\) = 3, \(\mu = 3.87\) BM",
    r"\(\mathrm{[CuF_6]^{3-}}\): \(\mathrm{Cu^{3+}}\), \(3d^8\), unpaired \(e^-\) = 2, \(\mu = 2.84\) BM"))

at(5)

def SCHEME_56(n): return img(n, 5, (180, 200, 950, 495), "reaction scheme: Mg2C3 with H2O gives P (4.0 g); P with NaNH2 and MeI (75%) gives Q; Q over red hot iron tube at 873 K (40%) gives R (x g); P with Hg2+/H+ at 333 K (100%) gives S; S with Ba(OH)2 and heat (80%) gives T; T with NaOCl (80%) gives U (y g), which decolourises Baeyer's reagent")
def SOL_56(n): return img(n, 5, (95, 715, 800, 1265), "working: Mg2C3 gives propyne (0.1 mol); with NaNH2 and MeI gives 2-butyne (0.1 x 0.75 = 0.075 mol), which over a red hot tube gives hexamethylbenzene, 0.075 x 0.4 x 1/3 = 1.62; propyne with Hg2+/H+ gives acetone, with Ba(OH)2 gives mesityl oxide T (0.05 x 0.08 = 0.04 mol), with NaOCl gives CHCl3 and 3-methylbut-2-enoic acid, 0.04 x 0.8 x 100 = 3.2 g")

q(5, "Hydrocarbons",
  p("<b>Question stem for Question Nos. 5 to 6</b>",
    "For the following reaction scheme, percentage yields are given along the arrow:",
    SCHEME_56(5),
    r"x g and y g are mass of R and U, respectively.",
    "(Use: Molar mass (in g mol<sup>&minus;1</sup>) of H, C and O as 1, 12 and 16, respectively)",
    "The value of x is ______."),
  [], {"value": 1.62, "tolerance": 0.01},
  p(SOL_56(5)))

q(6, "Hydrocarbons",
  p("<b>Question stem for Question Nos. 5 to 6</b>",
    "For the following reaction scheme, percentage yields are given along the arrow:",
    SCHEME_56(6),
    r"x g and y g are mass of R and U, respectively.",
    "(Use: Molar mass (in g mol<sup>&minus;1</sup>) of H, C and O as 1, 12 and 16, respectively)",
    "The value of y is ______."),
  [], {"value": 3.2, "tolerance": 0.01},
  p(SOL_56(6)))

at(6)

def STEM_78(n): return ("<b>Question stem for Question Nos. 7 and 8</b>",
           r"For the reaction, \(\mathrm{X}(s) \rightleftharpoons \mathrm{Y}(s) + \mathrm{Z}(g)\), the plot of \(\ln\frac{p_Z}{p^{\ominus}}\) versus \(\frac{10^4}{T}\) is given below (in solid line), where \(p_Z\) is the pressure (in bar) of the gas Z at temperature T and \(p^{\ominus} = 1\) bar.",
           img(n, 6, (425, 295, 770, 575), "graph of ln(pZ/p) against 10^4/T in K^-1: a straight line falling from left to right, passing through -3 at 10 and -7 at 12"),
           r"(Given, \(\frac{d(\ln K)}{d\left(\frac{1}{T}\right)} = -\frac{\Delta H^{\ominus}}{R}\), where the equilibrium constant, \(K = \frac{p_Z}{p^{\ominus}}\) and the gas constant, \(R = 8.314\ \mathrm{J\,K^{-1}\,mol^{-1}}\))")
SOL_78 = p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
           r"\(-RT\ln K = \Delta H^\circ - T\Delta S^\circ\)",
           r"\(\ln K = \left[\frac{-\Delta H^\circ}{R}\right]\frac{1}{T} + \left[\frac{\Delta S^\circ}{R}\right]\)",
           r"\(y = mx + c\)",
           r"For the given reaction \(K = p_Z\)",
           r"Slope \(= \left[-\frac{\Delta H^\circ}{R} \times 10^{-4}\right] = \left[\frac{-7-(-3)}{12-10}\right] = -2\)",
           r"\(\Delta H^\circ = (2 \times 10^4)R = 16.628 \times 10^4\) J = 166.28 kJ",
           r"(ii) \(y = mx + c\)",
           r"\(-3 = -2\left[\frac{10^4}{T}\right] + c\)",
           r"\(-3 = -2[10] + c\)",
           r"\(c = 17\)",
           r"But \(c = \frac{\Delta S^\circ}{R} = 17\)",
           r"\(\Delta S^\circ = 17 \times 8.314 = 141.338\) J/K")

q(7, "Thermodynamics",
  p(*STEM_78(7), r"The value of standard enthalpy, \(\Delta H^{\ominus}\) (in kJ mol<sup>&minus;1</sup>) for the given reaction is ___."),
  [], {"value": 166.28, "tolerance": 0.01}, SOL_78)

q(8, "Thermodynamics",
  p(*STEM_78(8), r"The value of \(\Delta S^{\ominus}\) (in J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>) for the given reaction, at 1000 K is ___."),
  [], {"value": 141.34, "tolerance": 0.01}, SOL_78)

at(7)

STEM_910 = ("<b>Question stem for Question Nos. 9 and 10</b>",
            r"The boiling point of water in a 0.1 molal silver nitrate solution (solution A) is x &deg;C. To this solution A, an equal volume of 0.1 molal aqueous barium chloride solution is added to make a new solution B. The difference in the boiling points of water in the two solutions A and B is y &times; 10<sup>&minus;2</sup> &deg;C.",
            r"(<b>Assume:</b> Densities of the solutions A and B are the same as that of water and the soluble salts dissociate completely.",
            r"<b>Use:</b> Molal elevation constant (Ebullioscopic Constant), \(K_b = 0.5\ \mathrm{K\,kg\,mol^{-1}}\); Boiling point of pure water as 100 &deg;C.)")
SOL_910 = p(r"Initially for solution A [0.1 m \(\mathrm{AgNO_3}\)]",
            r"\(\Delta T_b = iK_b m\)",
            r"\(\Delta T_b = 2 \times 0.5 \times 0.1\)",
            r"\(T_b' - 100 = 0.1\)",
            r"\(T_b' = 100.1^\circ\)C",
            r"\(x = 100.1^\circ\)C",
            r"(II) \(\mathrm{2AgNO_3 + BaCl_2 \rightarrow Ba(NO_3)_2 + 2AgCl\downarrow}\)",
            r"Initially 0.1V and 0.1V (millimoles). Ions left: \(\mathrm{Ag^+}\) 0.1V, \(\mathrm{NO_3^-}\) 0.1V, \(\mathrm{Ba^{2+}}\) 0.1V, \(\mathrm{Cl^-}\) 0.2V",
            r"\(\Delta T_b = iK_b \times m = 0.5\left[\frac{0.1V + 0.1V + 0.1V}{2V}\right] = 0.5 \times \frac{0.3}{2}\)",
            r"\(T_b' - 100 = 0.075\)",
            r"\(T_b' = 100.075\)",
            r"Difference in \(T_b = 100.1 - 100.075 = 0.025 = 2.5 \times 10^{-2}\)",
            r"\(y = 2.5\)")

q(9, "Solutions", p(*STEM_910, "The value of x is ___."), [], {"value": 100.1, "tolerance": 0.01}, SOL_910)
q(10, "Solutions", p(*STEM_910, "The value of |y| is ___."), [], {"value": 2.5, "tolerance": 0.01}, SOL_910)

at(8)

q(11, "Biomolecules",
  p("Given:",
    img(11, 8, (170, 790, 600, 1015), "D-glucose Fischer projection (CHO, H-OH, HO-H, H-OH, H-OH, CH2OH) reacting with HNO3 to give P, specific rotation +52.7 degrees"),
    r"The compound(s), which on reaction with \(\mathrm{HNO_3}\) will give the product having degree of rotation, \([\alpha]_D = -52.7^\circ\) is (are)"),
  opts(img(11, 8, (200, 1100, 350, 1308), "Fischer projection: CHO, HO-H, HO-H, H-OH, H-OH, CH2OH"),
       img(11, 8, (635, 1100, 790, 1308), "Fischer projection: CHO, HO-H, HO-H, H-OH, HO-H, CH2OH"),
       img(11, 9, (200, 120, 350, 338), "Fischer projection: CHO, HO-H, H-OH, HO-H, HO-H, CH2OH"),
       img(11, 9, (635, 120, 790, 338), "Fischer projection: CHO, H-OH, H-OH, HO-H, H-OH, CH2OH")),
  ["C", "D"], None, multi=True)

at(9)

q(12, "Haloalkanes and Haloarenes",
  p(r"The reaction of Q with PhSNa yields an organic compound (major product) that gives positive Carius test on treatment with \(\mathrm{Na_2O_2}\) followed by addition of \(\mathrm{BaCl_2}\). The correct option(s) for Q is (are)"),
  opts(img(12, 9, (200, 450, 400, 545), "1-fluoro-2,4-dinitrobenzene"),
       img(12, 9, (640, 425, 800, 540), "1-iodo-3,5-dinitrobenzene"),
       img(12, 9, (210, 540, 390, 655), "1-bromo-3-(methylthio)-5-nitrobenzene"),
       img(12, 9, (635, 565, 860, 655), "benzyl chloride derivative bearing a nitro group, an SMe group and a methyl group")),
  ["A", "D"], None, multi=True)

q(13, "Surface Chemistry",
  p(r"The correct statement(s) related to colloids is(are)"),
  opts("The process of precipitating colloidal sol by an electrolyte is called peptization.",
       "Colloidal solution freezes at higher temperature than the true solution at the same concentration.",
       "Surfactants form micelle above critical micelle concentration (CMC). CMC depends on temperature.",
       "Micelles are macromolecular colloids"),
  ["B", "C"], None, multi=True,
  note="Resonance's answer: C (its first version of the solutions); the revised key gives B and C.")

q(14, "Thermodynamics",
  p(r"An ideal gas undergoes a reversible isothermal expansion from state I to state II followed by a reversible adiabatic expansion from state II to state III. The correct plot(s) representing the changes from state I to state III is(are)",
    "(p: pressure, V: volume, T: temperature, H: enthalpy, S: entropy)"),
  opts(img(14, 9, (205, 1020, 400, 1210), "p against V: a falling curve from state I to II to III"),
       img(14, 9, (640, 1040, 830, 1210), "p against T: I down to II at constant T, then a curve to III at lower T"),
       img(14, 9, (205, 1215, 400, 1405), "H against S: I to II horizontal, then II to III vertically upward"),
       img(14, 9, (640, 1215, 830, 1405), "T against S: I to II horizontal, then II to III vertically downward")),
  ["A", "B", "D"], None, multi=True,
  note="Resonance's answer: A, B and D; its solution text says graphs A and D are correct.")

at(10)

q(15, "General Principles and Processes of Isolation of Elements",
  p("The correct statement(s) related to the metal extraction processes is(are)"),
  opts(r"A mixture of PbS and PbO undergoes self-reduction to produce Pb and \(\mathrm{SO_2}\).",
       "In the extraction process of copper from copper pyrites, silica is added to produce copper silicate.",
       "Partial oxidation of sulphide ore of copper by roasting, followed by self-reduction produces blister copper.",
       r"In cyanide process, zinc powder is utilized to precipitate gold from \(\mathrm{Na[Au(CN)_2]}\)."),
  ["A", "C", "D"], None, multi=True)

q(16, "Practical Chemistry",
  p("A mixture of two salts is used to prepare a solution S, which gives the following results:",
    img(16, 10, (180, 805, 1000, 885), "solution S (aqueous solution of the salts) gives white precipitate(s) only with dilute NaOH(aq) at room temperature, and white precipitate(s) only with dilute HCl(aq) at room temperature"),
    "The correct option(s) for the salt mixture is (are)"),
  opts(r"\(\mathrm{Pb(NO_3)_2}\) and \(\mathrm{Zn(NO_3)_2}\)",
       r"\(\mathrm{Pb(NO_3)_2}\) and \(\mathrm{Bi(NO_3)_3}\)",
       r"\(\mathrm{AgNO_3}\) and \(\mathrm{Bi(NO_3)_3}\)",
       r"\(\mathrm{Pb(NO_3)_2}\) and \(\mathrm{Hg(NO_3)_2}\)"),
  ["A", "B"],
  p(img(16, 10, (168, 1055, 620, 1380), "HCl gives white PbCl2 with Pb2+ and white AgCl with Ag+; NaOH gives white Zn(OH)2 with Zn2+, red brown HgO with Hg2+ and white Bi(OH)3 with Bi3+")),
  multi=True,
  note="Resonance's answer: A, B and C (first version); the revised key gives A and B.")

at(11)

q(17, "Hydrocarbons",
  p(r"The maximum number of possible isomers (including stereoisomers) which may be formed on mono-bromination of 1-methylcyclohex-1-ene using \(\mathrm{Br_2}\) and UV light is _____ ."),
  [], {"value": 9, "tolerance": 0}, None,
  note="Resonance's answer: 13 (first version); the revised key gives 9.")

q(18, "Hydrocarbons",
  p(r"In the reaction given below, the total number of atoms having \(sp^2\) hybridization in the major product P is ______.",
    img(18, 11, (170, 820, 590, 915), "a tricyclic compound with two central C=C bonds, each in a five-membered ring fused to a larger ring, treated with (1) excess O3 then Zn/H2O and (2) excess NH2OH to give P")),
  [], {"value": 8, "tolerance": 0}, None,
  note="Resonance's answer: 12 (first version); the revised key gives 8.")

at(12)

q(19, "Coordination Compounds",
  p(r"The total number of possible isomers for \(\mathrm{[Pt(NH_3)_4Cl_2]Br_2}\) is ______ ."),
  [], {"value": 6, "tolerance": 0},
  p(img(19, 12, (170, 195, 800, 1015), "six isomers drawn: cis and trans [Pt(NH3)4Cl2]Br2, cis and trans [Pt(NH3)4BrCl]ClBr, cis and trans [Pt(NH3)4Br2]Cl2")))

paper.save()
