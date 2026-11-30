"""JEE Advanced 2008 Paper 2, Chemistry (Q45 - Q66 as printed), from the official archived paper, which prints the official answers.

Skipped (matrix-match grid, no options): Q64, Q65, Q66.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2008-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(20)

q(45, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct stability order for the following species is",
    img(45, 20, (180, 120, 790, 250), "Four carbocations: (I) CH3-CH(+)-O-CH2CH3, (II) a secondary carbocation CH3-CH(+)-CH2-CH(CH3)2, (III) CH3-CH(+)-O-CH(CH3)2, (IV) a primary carbocation (+)CH2-CH2-CH2-CH(CH3)2")),
  opts(r"(II) > (IV) > (I) > (III)", r"(I) > (II) > (III) > (IV)", r"(II) > (I) > (IV) > (III)", r"(I) > (III) > (II) > (IV)"),
  ["D"], None)

q(46, "Biomolecules",
  p(r"Cellulose upon acetylation with excess acetic anhydride/\(\mathrm{H_2SO_4}\) (catalytic) gives cellulose triacetate whose structure is"),
  opts(img(46, 20, (225, 555, 660, 700), "option A: cellulose triacetate, glucose units joined by beta-1,4 links, all OH groups acetylated (OAc), alternate units inverted"),
       img(46, 20, (225, 700, 660, 845), "option B: cellulose with free OH groups and only the CH2OH acetylated (AcO)"),
       img(46, 20, (225, 875, 660, 1000), "option C: all OH acetylated, glucose units in the same orientation, with the links drawn differently"),
       img(46, 20, (225, 1020, 660, 1130), "option D: all OH acetylated, glucose units in the same orientation, with different H/OAc positions")),
  ["A"], None)

at(21)

q(47, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the following reaction sequence, the correct structures of E, F and G are",
    img(47, 21, (200, 120, 800, 230), "Reaction: PhC(=O)-*CH2-C(=O)OH (13C-labelled carbon is the CH2) on heating gives [E]; then I2/NaOH gives [F] + [G]"),
    r"(* implies \(^{13}\)C labelled carbon)"),
  opts(img(47, 21, (225, 300, 800, 385), "option A: E = PhC(*)(=O)CH3 with the carbonyl carbon labelled, F = PhC(*)OONa with the labelled carboxylate carbon, G = CHI3"),
       img(47, 21, (225, 420, 800, 505), "option B: E = PhC(=O)-*CH3, F = PhCOONa (unlabelled), G = CHI3"),
       img(47, 21, (225, 545, 800, 630), "option C: E = PhC(=O)-*CH3, F = PhCOONa (unlabelled), G = labelled *CHI3"),
       img(47, 21, (225, 670, 800, 760), "option D: E = PhC(=O)-*CH3, F = PhCOONa (unlabelled), G = labelled *CH3I")),
  ["C"], None)

q(48, "The d- and f-Block Elements",
  p("Among the following, the coloured compound is"),
  opts(r"\(\mathrm{CuCl}\)", r"\(\mathrm{K_3[Cu(CN)_4]}\)", r"\(\mathrm{CuF_2}\)", r"\(\mathrm{[Cu(CH_3CN)_4]BF_4}\)"),
  ["C"], None)

q(49, "Coordination Compounds",
  p(r"Both \(\mathrm{[Ni(CO)_4]}\) and \(\mathrm{[Ni(CN)_4]^{2-}}\) are diamagnetic. The hybridisations of nickel in these complexes, respectively, are"),
  opts(r"\(sp^3, sp^3\)", r"\(sp^3, dsp^2\)", r"\(dsp^2, sp^3\)", r"\(dsp^2, dsp^2\)"),
  ["B"], None)

at(22)

q(50, "Coordination Compounds",
  p(r"The IUPAC name of \(\mathrm{[Ni(NH_3)_4][NiCl_4]}\) is"),
  opts(r"Tetrachloronickel (II) - tetraamminenickel (II)", r"Tetraamminenickel (II) - tetrachloronickel (II)",
       r"Tetraamminenickel (II) - tetrachloronickelate (II)", r"Tetrachloronickel (II) - tetraamminenickelate (0)"),
  ["C"], None)

q(51, "Electrochemistry",
  p(r"Electrolysis of dilute aqueous NaCl solution was carried out by passing 10 milli ampere current. The time required to liberate 0.01 mol of \(\mathrm{H_2}\) gas at the cathode is (1 Faraday = 96500 C mol<sup>&minus;1</sup>)"),
  opts(r"\(9.65 \times 10^4\) sec", r"\(19.3 \times 10^4\) sec", r"\(28.95 \times 10^4\) sec", r"\(38.6 \times 10^4\) sec"),
  ["B"], None)

q(52, "Surface Chemistry",
  p("Among the following, the surfactant that will form micelles in aqueous solution at the lowest molar concentration at ambient conditions is"),
  opts(r"\(\mathrm{CH_3(CH_2)_{15}N^+(CH_3)_3Br^-}\)", r"\(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\)",
       r"\(\mathrm{CH_3(CH_2)_6COO^-Na^+}\)", r"\(\mathrm{CH_3(CH_2)_{11}N^+(CH_3)_3Br^-}\)"),
  ["A"], None)

q(53, "Equilibrium",
  p(r"Solubility product constants (\(K_{sp}\)) of salts of types MX, \(\mathrm{MX_2}\) and \(\mathrm{M_3X}\) at temperature 'T' are \(4.0 \times 10^{-8}\), \(3.2 \times 10^{-14}\) and \(2.7 \times 10^{-15}\), respectively. Solubilities (mol dm<sup>&minus;3</sup>) of the salts at temperature 'T' are in the order"),
  opts(r"\(\mathrm{MX > MX_2 > M_3X}\)", r"\(\mathrm{M_3X > MX_2 > MX}\)", r"\(\mathrm{MX_2 > M_3X > MX}\)", r"\(\mathrm{MX > M_3X > MX_2}\)"),
  ["D"], None)

at(23)

AR = ("STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
      "STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
      "STATEMENT-1 is True, STATEMENT-2 is False",
      "STATEMENT-1 is False, STATEMENT-2 is True")

q(54, "Amines",
  p(r"STATEMENT-1 : Aniline on reaction with \(\mathrm{NaNO_2}\)/HCl at 0 &deg;C followed by coupling with \(\beta\)-naphthol gives a dark blue coloured precipitate.",
    "and",
    r"STATEMENT-2 : The colour of the compound formed in the reaction of aniline with \(\mathrm{NaNO_2}\)/HCl at 0 &deg;C followed by coupling with \(\beta\)-naphthol is due to the extended conjugation."),
  opts(*AR), ["D"], None)

q(55, "Coordination Compounds",
  p(r"STATEMENT-1 : \(\mathrm{[Fe(H_2O)_5NO]SO_4}\) is paramagnetic.",
    "and",
    r"STATEMENT-2 : The Fe in \(\mathrm{[Fe(H_2O)_5NO]SO_4}\) has three unpaired electrons."),
  opts(*AR), ["A"], None)

q(56, "Coordination Compounds",
  p(r"STATEMENT-1 : The geometrical isomers of the complex \(\mathrm{[M(NH_3)_4Cl_2]}\) are optically inactive.",
    "and",
    r"STATEMENT-2 : Both geometrical isomers of the complex \(\mathrm{[M(NH_3)_4Cl_2]}\) possess axis of symmetry."),
  opts(*AR), ["B"], None)

at(24)

q(57, "Thermodynamics",
  p("STATEMENT-1 : There is a natural asymmetry between converting work to heat and converting heat to work.",
    "and",
    "STATEMENT-2 : No process is possible in which the sole result is the absorption of heat from a reservoir and its complete conversion into work."),
  opts(*AR), ["A"], None)

def PARA(n):
  return ("A tertiary alcohol H upon acid catalysed dehydration gives a product I. Ozonolysis of I leads to compounds J and K. Compound J upon reaction with KOH gives benzyl alcohol and a compound L, whereas K on reaction with KOH gives only M.",
        img(n, 24, (415, 800, 645, 915), "M = (Z)-PhC(=O)-CH=C(CH3)Ph: a carbon-carbon double bond with H3C and Ph on one carbon, and H and C(=O)Ph on the other"))

q(58, "Alcohols, Phenols and Ethers",
  p(*PARA(58), "Compound H is formed by the reaction of"),
  opts(img(58, 24, (225, 1000, 540, 1085), "option A: acetophenone PhC(=O)CH3 + PhMgBr"),
       img(58, 24, (225, 1095, 590, 1170), "option B: acetophenone PhC(=O)CH3 + PhCH2MgBr"),
       img(58, 24, (225, 1195, 590, 1280), "option C: benzaldehyde PhCHO + PhCH2MgBr"),
       img(58, 24, (225, 1315, 590, 1400), "option D: benzaldehyde PhCHO + PhCH(CH3)MgBr")),
  ["B"], None)

at(25)

q(59, "Hydrocarbons",
  p(*PARA(59), "The structure of compound I is"),
  opts(img(59, 25, (230, 165, 400, 260), "option A: alkene with Ph and H on one carbon, CH3 and Ph on the other"),
       img(59, 25, (230, 290, 400, 385), "option B: alkene with H3C and H on one carbon, Ph and Ph on the other"),
       img(59, 25, (230, 425, 420, 520), "option C: alkene with Ph and H on one carbon, CH3 and CH2Ph on the other"),
       img(59, 25, (230, 565, 400, 660), "option D: alkene with H3C and Ph on one carbon, CH3 and H on the other")),
  ["A"], None)

q(60, "Aldehydes, Ketones and Carboxylic Acids",
  p(*PARA(60), "The structures of compounds J, K and L, respectively, are"),
  opts(r"\(\mathrm{PhCOCH_3}\), \(\mathrm{PhCH_2COCH_3}\) and \(\mathrm{PhCH_2COO^-K^+}\)",
       r"PhCHO, \(\mathrm{PhCH_2CHO}\) and \(\mathrm{PhCOO^-K^+}\)",
       r"\(\mathrm{PhCOCH_3}\), \(\mathrm{PhCH_2CHO}\) and \(\mathrm{CH_3COO^-K^+}\)",
       r"PhCHO, \(\mathrm{PhCOCH_3}\) and \(\mathrm{PhCOO^-K^+}\)"),
  ["D"], None)

at(26)

HCP = ("In hexagonal systems of crystals, a frequently encountered arrangement of atoms is described as a hexagonal prism. Here, the top and bottom of the cell are regular hexagons and three atoms are sandwiched in between them. A space-filling model of this structure, called hexagonal close-packed (HCP), is constituted of a sphere on a flat surface surrounded in the same plane by six identical spheres as closely as possible. Three spheres are then placed over the first layer so that they touch each other and represent the second layer. Each one of these three spheres touches three spheres of the bottom layer. Finally, the second layer is covered with a third layer that is identical to the bottom layer in relative position. Assume radius of every sphere to be 'r'.",)

q(61, "The Solid State",
  p(*HCP, "The number of atoms in this HCP unit cell is"),
  opts("4", "6", "12", "17"), ["B"], None)

q(62, "The Solid State",
  p(*HCP, "The volume of this HCP unit cell is"),
  opts(r"\(24\sqrt{2}\,r^3\)", r"\(16\sqrt{2}\,r^3\)", r"\(12\sqrt{2}\,r^3\)", r"\(\frac{64}{3\sqrt{3}}r^3\)"), ["A"], None)

q(63, "The Solid State",
  p(*HCP, "The empty space in this HCP unit cell is"),
  opts("74%", "47.6%", "32%", "26%"), ["D"], None)

paper.save()
