"""JEE Advanced 2010 Paper 2, Chemistry (Q1 - Q19 as printed), from the official archived paper.

Skipped (matrix-match grid, no options): Q18, Q19.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Coordination Compounds",
  p(r"The complex showing a spin-only magnetic moment of 2.82 B.M. is"),
  opts(r"\(\mathrm{Ni(CO)_4}\)", r"\(\mathrm{[NiCl_4]^{2-}}\)", r"\(\mathrm{Ni(PPh_3)_4}\)", r"\(\mathrm{[Ni(CN)_4]^{2-}}\)"),
  ["B"], None)

q(2, "Chemical Bonding and Molecular Structure",
  p(r"The species having pyramidal shape is"),
  opts(r"\(\mathrm{SO_3}\)", r"\(\mathrm{BrF_3}\)", r"\(\mathrm{SiO_3^{2-}}\)", r"\(\mathrm{OSF_2}\)"),
  ["D"], None)

q(3, "Amines",
  p(r"In the reaction",
    img(3, 1, (300, 675, 770, 835), "4-methylbenzamide treated with (1) NaOH/Br2 and then (2) benzoyl chloride gives product T"),
    r"the structure of the Product T is"),
  opts(img(3, 1, (210, 880, 580, 1040), "4-methylbenzoic benzoic anhydride, CH3-C6H4-CO-O-CO-C6H5"),
       img(3, 1, (610, 850, 1030, 1010), "C6H5-NH-CO-C6H4-CH3 (N-phenyl-4-methylbenzamide)"),
       img(3, 1, (190, 1070, 625, 1205), "4-methylphenyl-NH-CO-C6H5 (N-(4-methylphenyl)benzamide)"),
       img(3, 1, (650, 1030, 990, 1160), "CH3-C6H4-CO-NH-CO-C6H5 (an imide)")),
  ["C"], None)

at(2)

q(4, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The compounds P, Q and S",
    img(4, 2, (350, 100, 990, 230), "P is 4-hydroxybenzoic acid, Q is 4-methylanisole (4-methoxytoluene), S is phenyl benzoate"),
    r"were separately subjected to nitration using \(\mathrm{HNO_3/H_2SO_4}\) mixture. The major product formed in each case respectively, is"),
  opts(img(4, 2, (200, 340, 900, 470), "nitro products: P nitrated ortho to OH; Q nitrated ortho to CH3; S nitrated para on the benzoyl ring"),
       img(4, 2, (200, 495, 900, 625), "nitro products: P nitrated ortho to COOH; Q nitrated ortho to OCH3 side; S nitrated ortho on the benzoyl ring"),
       img(4, 2, (200, 660, 900, 800), "nitro products: P nitrated ortho to OH; Q nitrated ortho to OCH3; S nitrated para on the phenoxy ring"),
       img(4, 2, (200, 810, 900, 940), "nitro products: P nitrated ortho to OH; Q nitrated ortho to OCH3; S nitrated meta on the phenoxy ring")),
  ["C"], None)

q(5, "The Solid State",
  p(r"The packing efficiency of the two-dimensional square unit cell shown below is",
    img(5, 2, (490, 1130, 780, 1340), "a square unit cell of side L with a circle at each corner and one circle at the centre, the central circle touching the four corner circles")),
  opts("39.27%", "68.02%", "74.05%", "78.54%"),
  ["D"], None)

at(3)

q(6, "Chemical Bonding and Molecular Structure",
  p(r"Assuming that Hund's rule is violated, the bond order and magnetic nature of the diatomic molecule \(\mathrm{B_2}\) is"),
  opts("1 and diamagnetic", "0 and diamagnetic", "1 and paramagnetic", "0 and paramagnetic"),
  ["A"], None)

q(7, "The p-Block Elements",
  p(r"The total number of diprotic acids among the following is",
    r"\(\mathrm{H_3PO_4}\), \(\mathrm{H_2SO_4}\), \(\mathrm{H_3PO_3}\), \(\mathrm{H_2CO_3}\), \(\mathrm{H_2S_2O_7}\), \(\mathrm{H_3BO_3}\), \(\mathrm{H_3PO_2}\), \(\mathrm{H_2CrO_4}\), \(\mathrm{H_2SO_3}\)"),
  [], {"value": 6, "tolerance": 0}, None)

q(8, "Coordination Compounds",
  p(r"Total number of geometrical isomers for the complex \(\mathrm{[RhCl(CO)(PPh_3)(NH_3)]}\) is"),
  [], {"value": 3, "tolerance": 0}, None)

q(9, "Classification of Elements and Periodicity in Properties",
  p(r"Among the following, the number of elements showing only one non-zero oxidation state is",
    "O, Cl, F, N, P, Sn, Tl, Na, Ti"),
  [], {"value": 2, "tolerance": 0}, None)

q(10, "Some Basic Concepts of Chemistry",
  p(r"Silver (atomic weight = 108 g \(\mathrm{mol^{-1}}\)) has a density of 10.5 g \(\mathrm{cm^{-3}}\). The number of silver atoms on a surface of area \(10^{-12}\ \mathrm{m^2}\) can be expressed in scientific notation as \(y \times 10^x\). The value of x is"),
  [], {"value": 7, "tolerance": 0}, None)

at(4)

q(11, "Thermodynamics",
  p(r"One mole of an ideal gas is taken from <b>a</b> to <b>b</b> along two paths denoted by the solid and the dashed lines as shown in the graph below. If the work done along the solid line path is \(w_s\) and that along the dotted line path is \(w_d\), then the integer closest to the ratio \(w_d/w_s\) is",
    img(11, 4, (250, 300, 1090, 750), "graph of P (atm) against V (litre): the solid curve falls from a (V = 0.5, P = 4.0) to b (V = 5.5, P about 0.36) through the points (1.0, 2.0), (2.0, 1.0) and (4.0, 0.5); the dashed path goes isobarically from a to V = 2.0, isochorically down to P = 1.0, isobarically to V = 3.0, down to P about 0.67, then isobarically to V = 5.5")),
  [], {"value": 2, "tolerance": 0}, None)

at(5)

def para12(no, page):
    return (r"Two aliphatic aldehydes P and Q react in the presence of aqueous \(\mathrm{K_2CO_3}\) to give compound R, which upon treatment with HCN provides compound S. On acidification and heating, S gives the product shown below :",
            img(no, page, (420, 395, 600, 535), "a five-membered lactone ring (gamma-butyrolactone) with a CH(OH) next to the C=O carbon and two CH3 groups on the adjacent ring carbon"))

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p(*para12(12, 5), r"The compounds P and Q respectively are"),
  opts(img(12, 5, (150, 660, 600, 850), "2-methylpropanal and ethanal (acetaldehyde)"),
       img(12, 5, (680, 680, 1170, 850), "2-methylpropanal and methanal (formaldehyde)"),
       img(12, 5, (150, 890, 665, 1025), "3-methylbutanal and ethanal"),
       img(12, 5, (680, 890, 1170, 1020), "3-methylbutanal and methanal")),
  ["B"], None)

at(6)

q(13, "Aldehydes, Ketones and Carboxylic Acids",
  p(*para12(13, 5), r"The compound R is"),
  opts(img(13, 6, (200, 110, 560, 310), "HOCH2-C(CH3)2-CHO"),
       img(13, 6, (740, 110, 1030, 290), "(CH3)2C(CHO)-CH(OH)-CH3"),
       img(13, 6, (200, 330, 560, 520), "(CH3)2CH-CH(CHO)-CH2OH"),
       img(13, 6, (740, 310, 1030, 490), "(CH3)2CH-CH(CHO)-CH(OH)-CH3")),
  ["A"], None)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p(*para12(14, 5), r"The compound S is"),
  opts(img(14, 6, (230, 800, 560, 980), "(CH3)2CH-CH(CHO)-CH2CN"),
       img(14, 6, (710, 800, 1030, 980), "(CH3)2C(CHO)-CH2CN"),
       img(14, 6, (230, 1030, 560, 1220), "(CH3)2CH-CH(CH2OH)-CH(OH)CN"),
       img(14, 6, (710, 1030, 1050, 1220), "HOCH2-C(CH3)2-CH(OH)CN")),
  ["D"], None)

at(7)

PARA_15 = r"The hydrogen-like species \(\mathrm{Li^{2+}}\) is in a spherically symmetric state \(S_1\) with one radial node. Upon absorbing light the ion undergoes transition to a state \(S_2\). The state \(S_2\) has one radial node and its energy is equal to the ground state energy of the hydrogen atom."

q(15, "Structure of Atom",
  p(PARA_15, r"The state \(S_1\) is"),
  opts("1s", "2s", "2p", "3s"),
  ["B"], None)

q(16, "Structure of Atom",
  p(PARA_15, r"Energy of the state \(S_1\) in units of the hydrogen atom ground state energy is"),
  opts("0.75", "1.50", "2.25", "4.50"),
  ["C"], None)

q(17, "Structure of Atom",
  p(PARA_15, r"The orbital angular momentum quantum number of the state \(S_2\) is"),
  opts("0", "1", "2", "3"),
  ["B"], None)

paper.save()
