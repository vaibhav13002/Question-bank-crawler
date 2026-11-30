"""JEE Advanced 2016 Paper 1, Chemistry (Q19 - Q36 as printed), from the official archived paper.
Skipped (matrix-match grid, no options): none."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(19, "Structure of Atom",
  p(r"\(P\) is the probability of finding the 1s electron of hydrogen atom in a spherical shell of infinitesimal thickness, \(dr\), at a distance \(r\) from the nucleus. The volume of this shell is \(4\pi r^2 dr\). The qualitative sketch of the dependence of \(P\) on \(r\) is"),
  opts(img(19, 14, (200, 600, 470, 845), "Graph of P against r: a curve falling steeply from a high value at r = 0 and flattening towards zero"),
       img(19, 14, (640, 600, 900, 845), "Graph of P against r: a semicircular arch starting at the origin and returning to the r axis"),
       img(19, 14, (200, 840, 470, 1085), "Graph of P against r: starts high at r = 0, dips to a minimum, rises to a peak and then decays"),
       img(19, 14, (640, 840, 900, 1085), "Graph of P against r: rises from zero at the origin to a single peak and then decays towards zero")),
  ["D"], None)

at(15)

q(20, "Thermodynamics",
  p(r"One mole of an ideal gas at 300 K in thermal contact with surroundings expands isothermally from 1.0 L to 2.0 L against a constant pressure of 3.0 atm. In this process, the change in entropy of surroundings (\(\Delta S_{surr}\)) in J K<sup>&minus;1</sup> is",
    r"(1 L atm = 101.3 J)"),
  opts("5.763", "1.013", r"\(-1.013\)", r"\(-5.763\)"),
  ["C"], None)

q(21, "Classification of Elements and Periodicity in Properties",
  p(r"The increasing order of atomic radii of the following Group 13 elements is"),
  opts(r"Al \(\lt\) Ga \(\lt\) In \(\lt\) Tl", r"Ga \(\lt\) Al \(\lt\) In \(\lt\) Tl", r"Al \(\lt\) In \(\lt\) Ga \(\lt\) Tl", r"Al \(\lt\) Ga \(\lt\) Tl \(\lt\) In"),
  ["B"], None)

q(22, "Coordination Compounds",
  p(r"Among \([\mathrm{Ni(CO)_4}]\), \([\mathrm{NiCl_4}]^{2-}\), \([\mathrm{Co(NH_3)_4Cl_2}]\mathrm{Cl}\), \(\mathrm{Na_3[CoF_6]}\), \(\mathrm{Na_2O_2}\) and \(\mathrm{CsO_2}\), the total number of paramagnetic compounds is"),
  opts("2", "3", "4", "5"),
  ["B"], None)

q(23, "Polymers",
  p(r"On complete hydrogenation, natural rubber produces"),
  opts("ethylene-propylene copolymer", "vulcanised rubber", "polypropylene", "polybutylene"),
  ["A"], None)

at(16)

q(24, "Chemical Kinetics",
  p(r"According to the Arrhenius equation,"),
  opts(r"a high activation energy usually implies a fast reaction.",
       r"rate constant increases with increase in temperature. This is due to a greater number of collisions whose energy exceeds the activation energy.",
       r"higher the magnitude of activation energy, stronger is the temperature dependence of the rate constant.",
       r"the pre-exponential factor is a measure of the rate at which collisions occur, irrespective of their energy."),
  ["B", "C", "D"], None, multi=True)

q(25, "Structure of Atom",
  p(r"A plot of the number of neutrons (\(N\)) against the number of protons (\(P\)) of stable nuclei exhibits upward deviation from linearity for atomic number, \(Z \gt 20\). For an unstable nucleus having \(N/P\) ratio less than 1, the possible mode(s) of decay is(are)"),
  opts(r"\(\beta^-\)-decay (\(\beta\) emission)", r"orbital or \(K\)-electron capture", r"neutron emission", r"\(\beta^+\)-decay (positron emission)"),
  ["B", "D"], None, multi=True)

at(17)

q(26, "The p-Block Elements",
  p(r"The crystalline form of borax has"),
  opts(r"tetranuclear \([\mathrm{B_4O_5(OH)_4}]^{2-}\) unit",
       r"all boron atoms in the same plane",
       r"equal number of \(sp^2\) and \(sp^3\) hybridized boron atoms",
       r"one terminal hydroxide per boron atom"),
  ["A", "C", "D"], None, multi=True)

q(27, "Chemical Bonding and Molecular Structure",
  p(r"The compound(s) with TWO lone pairs of electrons on the central atom is(are)"),
  opts(r"\(\mathrm{BrF_5}\)", r"\(\mathrm{ClF_3}\)", r"\(\mathrm{XeF_4}\)", r"\(\mathrm{SF_4}\)"),
  ["B", "C"], None, multi=True)

q(28, "Practical Chemistry",
  p(r"The reagent(s) that can selectively precipitate \(\mathrm{S^{2-}}\) from a mixture of \(\mathrm{S^{2-}}\) and \(\mathrm{SO_4^{2-}}\) in aqueous solution is(are)"),
  opts(r"\(\mathrm{CuCl_2}\)", r"\(\mathrm{BaCl_2}\)", r"\(\mathrm{Pb(OOCCH_3)_2}\)", r"\(\mathrm{Na_2[Fe(CN)_5NO]}\)"),
  ["A", "C"], None, multi=True,
  note="The official answer is printed as '(A) OR (A) and (C)', so both (A) alone and (A) and (C) were accepted; (A) and (C) is stored; a student answering (A) alone would be marked wrong, so decide which to keep.", status="NEEDS_REVIEW")

q(29, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Positive Tollen's test is observed for"),
  opts(img(29, 17, (225, 605, 345, 720), "Structure of acrolein, H2C=CH-CHO"),
       img(29, 17, (660, 635, 800, 715), "Structure of benzaldehyde"),
       img(29, 17, (220, 720, 360, 825), "Structure of benzoin, PhCH(OH)-C(=O)Ph"),
       img(29, 17, (655, 750, 820, 825), "Structure of chalcone, PhCH=CH-C(=O)Ph")),
  ["A", "B", "C"], None, multi=True)

at(18)

q(30, "Amines",
  p(r"The product(s) of the following reaction sequence is(are)",
    img(30, 18, (430, 145, 850, 300), "Aniline treated successively with i) acetic anhydride/pyridine, ii) KBrO3/HBr, iii) H3O+ and heat, iv) NaNO2/HCl at 273-278 K, v) Cu/HBr")),
  opts(img(30, 18, (230, 360, 350, 480), "1,3-Dibromobenzene"),
       img(30, 18, (670, 340, 750, 480), "1,4-Dibromobenzene"),
       img(30, 18, (230, 515, 390, 625), "1,2,3-Tribromobenzene"),
       img(30, 18, (670, 485, 820, 625), "1,3,5-Tribromobenzene")),
  ["B"], None, multi=True)

at(19)

q(31, "Alcohols, Phenols and Ethers",
  p(r"The correct statement(s) about the following reaction sequence is(are)",
    r"Cumene (\(\mathrm{C_9H_{12}}\)) \(\xrightarrow[\text{ii) } \mathrm{H_3O^+}]{\text{i) } \mathrm{O_2}}\) <b>P</b> \(\xrightarrow{\mathrm{CHCl_3/NaOH}}\) <b>Q</b> (major) + <b>R</b> (minor)",
    r"<b>Q</b> \(\xrightarrow[\mathrm{PhCH_2Br}]{\mathrm{NaOH}}\) <b>S</b>"),
  opts(r"<b>R</b> is steam volatile",
       r"<b>Q</b> gives dark violet coloration with 1% aqueous \(\mathrm{FeCl_3}\) solution",
       r"<b>S</b> gives yellow precipitate with 2, 4-dinitrophenylhydrazine",
       r"<b>S</b> gives dark violet coloration with 1% aqueous \(\mathrm{FeCl_3}\) solution"),
  ["B", "C"], None, multi=True)

at(20)

q(32, "Solutions",
  p(r"The mole fraction of a solute in a solution is 0.1. At 298 K, molarity of this solution is the same as its molality. Density of this solution at 298 K is 2.0 g cm<sup>&minus;3</sup>. The ratio of the molecular weights of the solute and solvent, \(\left(\frac{MW_{solute}}{MW_{solvent}}\right)\), is"),
  [], {"value": 9, "tolerance": 0}, None)

q(33, "States of Matter",
  p(r"The diffusion coefficient of an ideal gas is proportional to its mean free path and mean speed. The absolute temperature of an ideal gas is increased 4 times and its pressure is increased 2 times. As a result, the diffusion coefficient of this gas increases \(x\) times. The value of \(x\) is"),
  [], {"value": 4, "tolerance": 0}, None)

at(21)

q(34, "Redox Reactions",
  p(r"In neutral or faintly alkaline solution, 8 moles of permanganate anion quantitatively oxidize thiosulphate anions to produce <b>X</b> moles of a sulphur containing product. The magnitude of <b>X</b> is"),
  [], {"value": 6, "tolerance": 0}, None)

q(35, "Coordination Compounds",
  p(r"The number of geometric isomers possible for the complex \([\mathrm{CoL_2Cl_2}]^-\) (\(\mathrm{L = H_2NCH_2CH_2O^-}\)) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(36, "Hydrocarbons",
  p(r"In the following monobromination reaction, the number of possible chiral products is",
    img(36, 21, (400, 335, 820, 490), "(R/S)-2-bromopentane drawn as a Fischer projection with CH2CH2CH3 on top, H and Br on the sides and CH3 at the bottom, 1.0 mole, enantiomerically pure, treated with Br2 (1.0 mole) at 300 C")),
  [], {"value": 5, "tolerance": 0}, None)

paper.save()
