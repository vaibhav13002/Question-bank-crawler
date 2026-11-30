"""JEE Advanced 2011 Paper 1, Chemistry (Q1 - Q23 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "The p-Block Elements",
  p(r"Extra pure \(\mathrm{N_2}\) can be obtained by heating"),
  opts(r"\(\mathrm{NH_3}\) with CuO", r"\(\mathrm{NH_4NO_3}\)", r"\(\mathrm{(NH_4)_2Cr_2O_7}\)", r"\(\mathrm{Ba(N_3)_2}\)"),
  ["D"], None)

q(2, "Coordination Compounds",
  p(r"Geometrical shapes of the complexes formed by the reaction of \(\mathrm{Ni^{2+}}\) with \(\mathrm{Cl^-}\), \(\mathrm{CN^-}\) and \(\mathrm{H_2O}\), respectively, are"),
  opts("octahedral, tetrahedral and square planar", "tetrahedral, square planar and octahedral",
       "square planar, tetrahedral and octahedral", "octahedral, square planar and octahedral"),
  ["B"], None)

q(3, "Some Basic Concepts of Chemistry",
  p(r"Bombardment of aluminum by \(\alpha\)-particle leads to its artificial disintegration in two ways, (i) and (ii) as shown. Products <b>X</b>, <b>Y</b> and <b>Z</b> respectively are,",
    img(3, 1, (400, 975, 900, 1225), "Al-27 (Z = 13) goes by route (i) to Si-30 (Z = 14) plus X; by route (ii) to P-30 (Z = 15) plus Y; and P-30 then gives Si-30 (Z = 14) plus Z")),
  opts("proton, neutron, positron", "neutron, positron, proton", "proton, positron, neutron", "positron, proton, neutron"),
  ["A"], None)

at(2)

q(4, "Solutions",
  p(r"Dissolving 120 g of urea (mol. wt. 60) in 1000 g of water gave a solution of density 1.15 g/mL. The molarity of the solution is"),
  opts("1.78 M", "2.00 M", "2.05 M", "2.22 M"),
  ["C"], None)

q(5, "Electrochemistry",
  p(r"\(\mathrm{AgNO_3}\) (aq.) was added to an aqueous KCl solution gradually and the conductivity of the solution was measured. The plot of conductance (\(\Lambda\)) <i>versus</i> the volume of \(\mathrm{AgNO_3}\) is",
    img(5, 2, (160, 395, 1085, 640), "four plots of conductance against volume: (P) falls steeply to a minimum then rises gently; (Q) dips slightly then rises steeply; (R) rises slightly to a maximum then falls; (S) stays flat then rises steeply")),
  opts("(P)", "(Q)", "(R)", "(S)"),
  ["D"], None)

q(6, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Among the following compounds, the most acidic is"),
  opts(r"<i>p</i>-nitrophenol", r"<i>p</i>-hydroxybenzoic acid", r"<i>o</i>-hydroxybenzoic acid", r"<i>p</i>-toluic acid"),
  ["C"], None)

at(3)

q(7, "Haloalkanes and Haloarenes",
  p("The major product of the following reaction is",
    img(7, 3, (350, 190, 900, 380), "phthalimide treated with (i) KOH and (ii) Br-C6H4-CH2Cl (4-bromobenzyl chloride)")),
  opts(img(7, 3, (200, 410, 570, 580), "N-(4-bromobenzyl)phthalimide: phthalimide nitrogen bonded to CH2 of a benzene ring carrying Br at the para position"),
       img(7, 3, (650, 410, 1000, 580), "N-aryl phthalimide: phthalimide nitrogen bonded directly to the benzene ring that carries CH2Cl at the para position"),
       img(7, 3, (205, 615, 570, 800), "isoindolone imidate with O-CH2-C6H4-Br (para): the oxygen of the lactim form bonded to CH2 of the 4-bromophenyl ring"),
       img(7, 3, (650, 615, 1000, 800), "isoindolone imidate with O-C6H4-CH2Cl (para): the oxygen of the lactim form bonded directly to the ring")),
  ["A"], None)

at(4)

q(8, "General Principles and Processes of Isolation of Elements",
  p(r"Extraction of metal from the ore <b>cassiterite</b> involves"),
  opts("carbon reduction of an oxide ore", "self-reduction of a sulphide ore", "removal of copper impurity", "removal of iron impurity"),
  ["A", "D"], None, multi=True)

q(9, "Surface Chemistry",
  p("The correct statement(s) pertaining to the adsorption of a gas on a solid surface is (are)"),
  opts("Adsorption is always exothermic.",
       "Physisorption may transform into chemisorption at high temperature.",
       "Physisorption increases with increasing temperature but chemisorption decreases with increasing temperature.",
       "Chemisorption is more exothermic than physisorption, however it is very slow due to higher energy of activation."),
  ["A", "B", "D"], None, multi=True)

at(5)

q(10, "States of Matter",
  p("According to kinetic theory of gases"),
  opts("collisions are always elastic.", "heavier molecules transfer more momentum to the wall of the container.",
       "only a small number of molecules have very high velocity.",
       "between collisions, the molecules move in straight lines with constant velocities."),
  ["A", "C", "D"], None, multi=True)

q(11, "Chemical Bonding and Molecular Structure",
  p("Amongst the given options, the compound(s) in which all the atoms are in one plane in all the possible conformations (if any), is (are)"),
  opts(img(11, 5, (200, 485, 380, 590), "buta-1,3-diene, H2C=CH-CH=CH2, drawn with a C-C single bond between the two CH= units"),
       img(11, 5, (645, 485, 860, 590), "but-1-en-3-yne, H-C&equiv;C-CH=CH2"),
       r"\(\mathrm{H_2C{=}C{=}O}\)",
       r"\(\mathrm{H_2C{=}C{=}CH_2}\)"),
  ["B", "C"], None, multi=True)

at(6)

q(12, "The d- and f-Block Elements",
  p(r"When a metal rod <b>M</b> is dipped into an aqueous colourless concentrated solution of compound <b>N</b>, the solution turns light blue. Addition of aqueous NaCl to the blue solution gives a white precipitate <b>O</b>. Addition of aqueous \(\mathrm{NH_3}\) dissolves <b>O</b> and gives an intense blue solution.",
    "The metal rod <b>M</b> is"),
  opts("Fe", "Cu", "Ni", "Co"),
  ["B"], None)

q(13, "The d- and f-Block Elements",
  p(r"When a metal rod <b>M</b> is dipped into an aqueous colourless concentrated solution of compound <b>N</b>, the solution turns light blue. Addition of aqueous NaCl to the blue solution gives a white precipitate <b>O</b>. Addition of aqueous \(\mathrm{NH_3}\) dissolves <b>O</b> and gives an intense blue solution.",
    "The compound <b>N</b> is"),
  opts(r"\(\mathrm{AgNO_3}\)", r"\(\mathrm{Zn(NO_3)_2}\)", r"\(\mathrm{Al(NO_3)_3}\)", r"\(\mathrm{Pb(NO_3)_2}\)"),
  ["A"], None)

q(14, "Coordination Compounds",
  p(r"When a metal rod <b>M</b> is dipped into an aqueous colourless concentrated solution of compound <b>N</b>, the solution turns light blue. Addition of aqueous NaCl to the blue solution gives a white precipitate <b>O</b>. Addition of aqueous \(\mathrm{NH_3}\) dissolves <b>O</b> and gives an intense blue solution.",
    "The final solution contains"),
  opts(r"\(\mathrm{[Pb(NH_3)_4]^{2+}}\) and \(\mathrm{[CoCl_4]^{2-}}\)", r"\(\mathrm{[Al(NH_3)_4]^{3+}}\) and \(\mathrm{[Cu(NH_3)_4]^{2+}}\)",
       r"\(\mathrm{[Ag(NH_3)_2]^{+}}\) and \(\mathrm{[Cu(NH_3)_4]^{2+}}\)", r"\(\mathrm{[Ag(NH_3)_2]^{+}}\) and \(\mathrm{[Ni(NH_3)_6]^{2+}}\)"),
  ["C"], None)

at(7)

_para = (r"An acyclic hydrocarbon <b>P</b>, having molecular formula \(\mathrm{C_6H_{10}}\), gave acetone as the only organic product through the following sequence of reactions, in which <b>Q</b> is an intermediate organic compound.",
         img(15, 7, (150, 360, 1090, 560), "P (C6H10) with (i) dil. H2SO4/HgSO4, (ii) NaBH4/ethanol, (iii) dil. acid gives Q; Q with (i) conc. H2SO4 (catalytic amount, -H2O), (ii) O3, (iii) Zn/H2O gives 2 acetone, (CH3)2C=O"))

q(15, "Hydrocarbons",
  p(_para[0], _para[1], "The structure of compound <b>P</b> is"),
  opts(r"\(\mathrm{CH_3CH_2CH_2CH_2{-}C{\equiv}C{-}H}\)", r"\(\mathrm{H_3CH_2C{-}C{\equiv}C{-}CH_2CH_3}\)",
       img(15, 7, (205, 740, 430, 840), "(CH3)2CH-C&equiv;C-CH3"),
       img(15, 7, (645, 740, 870, 840), "(CH3)3C-C&equiv;C-H")),
  ["D"], None)

q(16, "Alcohols, Phenols and Ethers",
  p(_para[0], img(16, 7, (150, 360, 1090, 560), "P (C6H10) with (i) dil. H2SO4/HgSO4, (ii) NaBH4/ethanol, (iii) dil. acid gives Q; Q with (i) conc. H2SO4 (catalytic amount, -H2O), (ii) O3, (iii) Zn/H2O gives 2 acetone, (CH3)2C=O"),
    "The structure of the compound <b>Q</b> is"),
  opts(img(16, 7, (205, 960, 440, 1075), "(CH3)2CH-CH(OH)-CH2CH3"),
       img(16, 7, (645, 960, 860, 1075), "(CH3)3C-CH(OH)-CH3"),
       img(16, 7, (200, 1115, 430, 1220), "(CH3)2CH-CH2-CH(OH)-CH3"),
       img(16, 7, (645, 1125, 915, 1200), "CH3CH2CH2-CH(OH)-CH2CH3")),
  ["B"], None)

at(8)

q(17, "Redox Reactions",
  p(r"The difference in the oxidation numbers of the two types of sulphur atoms in \(\mathrm{Na_2S_4O_6}\) is"),
  [], {"value": 5, "tolerance": 0}, None)

q(18, "Redox Reactions",
  p(r"Reaction of \(\mathrm{Br_2}\) with \(\mathrm{Na_2CO_3}\) in aqueous solution gives sodium bromide and sodium bromate with evolution of \(\mathrm{CO_2}\) gas. The number of sodium bromide molecules involved in the balanced chemical equation is"),
  [], {"value": 5, "tolerance": 0}, None)

q(19, "Structure of Atom",
  p(r"The maximum number of electrons that can have principal quantum number, \(n = 3\), and spin quantum number, \(m_s = -1/2\), is"),
  [], {"value": 9, "tolerance": 0}, None)

at(9)

q(20, "Structure of Atom",
  p(r"The work function (\(\phi\)) of some metals is listed below. The number of metals which will show photoelectric effect when light of 300 nm wavelength falls on the metal is",
    img(20, 9, (265, 240, 915, 360), "table of work function (eV): Li 2.4, Na 2.3, K 2.2, Mg 3.7, Cu 4.8, Ag 4.3, Fe 4.7, Pt 6.3, W 4.75")),
  [], {"value": 4, "tolerance": 0}, None)

q(21, "States of Matter",
  p(r"To an evacuated vessel with movable piston under external pressure of 1 atm., 0.1 mol of He and 1.0 mol of an unknown compound (vapour pressure 0.68 atm. at 0&deg;C) are introduced. Considering the ideal gas behaviour, the total volume (in litre) of the gases at 0&deg;C is close to"),
  [], {"value": 7, "tolerance": 0}, None)

q(22, "Hydrocarbons",
  p("The total number of alkenes possible by dehydrobromination of 3-bromo-3-cyclopentylhexane using alcoholic KOH is"),
  [], {"value": 5, "tolerance": 0}, None)

q(23, "Biomolecules",
  p(r"A decapeptide (Mol. Wt. 796) on complete hydrolysis gives glycine (Mol. Wt. 75), alanine and phenylalanine. Glycine contributes 47.0 % to the total weight of the hydrolysed products. The number of glycine units present in the decapeptide is"),
  [], {"value": 6, "tolerance": 0}, None)

paper.save()
