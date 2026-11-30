"""JEE Advanced 2015 Paper 2, Chemistry (Q21 - Q40 as printed), from the official paper with its printed answers; solutions from Resonance's whole-paper solutions (Code 5, different question order)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2015-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(21, "Alcohols, Phenols and Ethers",
  p(r"The number of hydroxyl group(s) in <b>Q</b> is",
    img(21, 14, (190, 535, 860, 650), "a bicyclic alcohol with a gem-dimethyl group, treated with H+ and heat to give P, then with aqueous dilute KMnO4 (excess) at 0 degrees C to give Q")),
  [], {"value": 4, "tolerance": 0},
  p(img(21, 28, (130, 1100, 1000, 1410), "dehydration with 1,2-methyl shift to an alkene, then syn dihydroxylation by cold dilute KMnO4 gives Q with four hydroxyl groups", src="sol")))

q(22, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Among the following, the number of reaction(s) that produce(s) benzaldehyde is",
    img(22, 14, (190, 700, 600, 1100), "four reactions: I benzene with CO, HCl, anhydrous AlCl3/CuCl; II benzal chloride (C6H5CHCl2) with H2O at 100 degrees C; III benzoyl chloride with H2, Pd-BaSO4; IV methyl benzoate with DIBAL-H, toluene, -78 degrees C, then H2O")),
  [], {"value": 4, "tolerance": 0},
  p(img(22, 29, (130, 930, 1000, 1400), "reactions I to III giving benzaldehyde (Gattermann-Koch, hydrolysis of benzal chloride, Rosenmund)", src="sol"),
    img(22, 30, (130, 100, 1000, 270), "reaction IV: partial reduction of methyl benzoate by DIBAL-H giving benzaldehyde and methanol", src="sol")))

q(23, "Coordination Compounds",
  p(r"In the complex acetylbromidodicarbonylbis(triethylphosphine)iron(II), the number of Fe&ndash;C bond(s) is"),
  [], {"value": 3, "tolerance": 0},
  p(r"\([\mathrm{Fe(CH_3CO)Br(CO)_2\{P(C_2H_5)_3\}_2}]\)",
    r"\(\mathrm{CH_3CO^-}\) ligand: one Fe&ndash;C bond",
    r"CO ligand: two Fe&ndash;C bonds"))

at(15)

q(24, "Coordination Compounds",
  p(r"Among the complex ions, \([\mathrm{Co(NH_2{-}CH_2{-}CH_2{-}NH_2)_2Cl_2}]^+\), \([\mathrm{CrCl_2(C_2O_4)_2}]^{3-}\), \([\mathrm{Fe(H_2O)_4(OH)_2}]^+\), \([\mathrm{Fe(NH_3)_2(CN)_4}]^-\), \([\mathrm{Co(NH_2{-}CH_2{-}CH_2{-}NH_2)_2(NH_3)Cl}]^{2+}\) and \([\mathrm{Co(NH_3)_4(H_2O)Cl}]^{2+}\), the number of complex ion(s) that show(s) <i>cis-trans</i> isomerism is"),
  [], {"value": 6, "tolerance": 0},
  p("All the complexes given show cis-trans isomerism.",
    img(24, 26, (130, 95, 900, 640), "cis and trans forms of each of the six complex ions", src="sol")))

q(25, "The p-Block Elements",
  p(r"Three moles of \(\mathrm{B_2H_6}\) are completely reacted with methanol. The number of moles of boron containing product formed is"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{B_2H_6 + 6CH_3OH \longrightarrow 2B(OCH_3)_3 + 6H_2}\)",
    r"For 3 moles of \(\mathrm{B_2H_6}\), moles of B containing product formed = 6"))

q(26, "Electrochemistry",
  p(r"The molar conductivity of a solution of a weak acid HX (0.01 M) is 10 times smaller than the molar conductivity of a solution of a weak acid HY (0.10 M). If \(\lambda^0_{\mathrm{X^-}} \approx \lambda^0_{\mathrm{Y^-}}\), the difference in their \(\mathrm{p}K_\mathrm{a}\) values, \(\mathrm{p}K_\mathrm{a}\)(HX) &minus; \(\mathrm{p}K_\mathrm{a}\)(HY), is (consider degree of ionization of both acids to be \(\ll 1\))"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\lambda^0_{\mathrm{X^-}} \approx \lambda^0_{\mathrm{Y^-}} \Rightarrow \lambda^0_{\mathrm{H^+}} + \lambda^0_{\mathrm{X^-}} \approx \lambda^0_{\mathrm{H^+}} + \lambda^0_{\mathrm{Y^-}} \Rightarrow \lambda^0_{\mathrm{HX}} \approx \lambda^0_{\mathrm{HY}}\)  (1)",
    r"Also \(\dfrac{\lambda_m}{\lambda_m^\circ} = \alpha\), so \(\lambda_m(\mathrm{HX}) = \lambda_m^\circ \alpha_1\) and \(\lambda_m(\mathrm{HY}) = \lambda_m^\circ \alpha_2\) (where \(\alpha_1\) and \(\alpha_2\) are the degrees of dissociation of HX and HY respectively).",
    r"Given \(\lambda_m(\mathrm{HY}) = 10\,\lambda_m(\mathrm{HX})\)",
    r"\(\Rightarrow \lambda_m^\circ \alpha_2 = 10 \times \lambda_m^\circ \alpha_1 \Rightarrow \alpha_2 = 10\alpha_1\)  (2)",
    r"\(K_a = \dfrac{C\alpha^2}{1-\alpha}\), but \(\alpha \ll 1\), therefore \(K_a = C\alpha^2\).",
    r"\(\Rightarrow \dfrac{K_a(\mathrm{HX})}{K_a(\mathrm{HY})} = \dfrac{0.01\,\alpha_1^2}{0.1\,\alpha_2^2} = \dfrac{0.01}{0.1} \times \left(\dfrac{1}{10}\right)^2 = \dfrac{1}{1000}\)",
    r"\(\Rightarrow \log K_a(\mathrm{HX}) - \log K_a(\mathrm{HY}) = -3\)",
    r"\(\Rightarrow \mathrm{p}K_a(\mathrm{HX}) - \mathrm{p}K_a(\mathrm{HY}) = 3\)"))

q(27, "Some Basic Concepts of Chemistry",
  p(r"A closed vessel with rigid walls contains 1 mol of \({}^{238}_{92}\mathrm{U}\) and 1 mol of air at 298 K. Considering complete decay of \({}^{238}_{92}\mathrm{U}\) to \({}^{206}_{82}\mathrm{Pb}\), the ratio of the final pressure to the initial pressure of the system at 298 K is"),
  [], {"value": 9, "tolerance": 0},
  p(r"Initial moles of gases = 1",
    r"\({}^{238}_{92}\mathrm{U} \longrightarrow {}^{206}_{82}\mathrm{Pb} + 8\,{}^{4}_{2}\mathrm{He} + 6\,{}^{0}_{-1}e\)",
    r"Initial moles: 1 mole; moles after decomposition: 8 mole",
    r"Total gaseous moles after decomposition = 8 + 1 = 9 moles",
    r"Ratio of pressures \(\dfrac{P_f}{P_i} = \dfrac{n_f}{n_i} = 9\)"))

q(28, "Redox Reactions",
  p(r"In dilute aqueous \(\mathrm{H_2SO_4}\), the complex diaquodioxalatoferrate(II) is oxidized by \(\mathrm{MnO_4^-}\). For this reaction, the ratio of the rate of change of \([\mathrm{H^+}]\) to the rate of change of \([\mathrm{MnO_4^-}]\) is"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{8H^+ + MnO_4^- + [Fe(H_2O)_2(OX)_2]^{2-} \longrightarrow Mn^{2+} + Fe^{3+} + 4CO_2 + 6H_2O}\)",
    r"\(\dfrac{\text{rate of change of }[\mathrm{H^+}]}{\text{rate of change of }[\mathrm{MnO_4^-}]} = 8\)"))

at(16)

q(29, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the following reactions, the product <b>S</b> is",
    img(29, 16, (190, 570, 700, 670), "a methyl-substituted indene treated with i. O3, ii. Zn, H2O to give R, then with NH3 to give S")),
  opts(img(29, 16, (190, 680, 430, 765), "7-methylisoquinoline (methyl at the top left of the benzo ring)"),
       img(29, 16, (630, 680, 870, 765), "7-methylquinoline (methyl at the top left of the benzo ring)"),
       img(29, 16, (190, 765, 430, 845), "6-methylisoquinoline (methyl at the bottom left of the benzo ring)"),
       img(29, 16, (630, 765, 870, 845), "6-methylquinoline (methyl at the bottom left of the benzo ring)")),
  ["A"],
  p(img(29, 33, (130, 470, 950, 740), "ozonolysis of the methylindene gives the dialdehyde R; ammonia gives a cyclic dihydroxy compound which loses two water molecules to give the methylisoquinoline S", src="sol")))

q(30, "Hydrocarbons",
  p("The major product <b>U</b> in the following reactions is",
    img(30, 16, (180, 915, 760, 1010), "benzene with CH2=CH-CH3, H+, high pressure, heat gives T; then radical initiator, O2 gives U")),
  opts(img(30, 16, (190, 1020, 430, 1160), "phenyl ring attached to a carbon bearing OOH and an ethyl group"),
       img(30, 16, (630, 1060, 870, 1160), "phenyl ring attached to a carbon bearing two methyl groups and OOH"),
       img(30, 16, (190, 1160, 430, 1300), "phenyl ring attached to a carbon bearing OOH and a vinyl group"),
       img(30, 16, (630, 1198, 870, 1300), "phenyl ring attached to a C(=CH2) carbon, bonded to CH2-OOH")),
  ["B"],
  p(img(30, 34, (130, 110, 900, 310), "Friedel-Crafts alkylation gives cumene T; radical autoxidation with O2 gives cumene hydroperoxide U", src="sol")))

at(17)

q(31, "Amines",
  p("In the following reactions, the major product <b>W</b> is",
    img(31, 17, (170, 240, 720, 370), "aniline with NaNO2, HCl at 0 degrees C gives V; then 2-naphthol with NaOH gives W")),
  opts(img(31, 17, (170, 370, 440, 550), "azo coupling product with the phenylazo group on the carbon next to the OH-bearing carbon of the same ring (1-phenylazo-2-naphthol)"),
       img(31, 17, (612, 385, 890, 540), "phenylazo group and OH in a 1,3-relationship on the same naphthalene ring"),
       img(31, 17, (170, 590, 450, 720), "phenylazo group on one naphthalene ring and OH on the other ring"),
       img(31, 17, (612, 550, 880, 715), "phenylazo group on one naphthalene ring and OH on the other ring")),
  ["A"],
  p(img(31, 34, (130, 1140, 900, 1300), "diazotisation gives benzenediazonium chloride V; coupling with 2-naphthol gives the azo dye W, 1-(phenylazo)-2-naphthol", src="sol")))

q(32, "The p-Block Elements",
  p(r"The correct statement(s) regarding, (i) HClO, (ii) \(\mathrm{HClO_2}\), (iii) \(\mathrm{HClO_3}\) and (iv) \(\mathrm{HClO_4}\), is(are)"),
  opts(r"The number of Cl=O bonds in (ii) and (iii) together is two",
       r"The number of lone pairs of electrons on Cl in (ii) and (iii) together is three",
       r"The hybridization of Cl in (iv) is \(sp^3\)",
       r"Amongst (i) to (iv), the strongest acid is (i)"),
  ["B", "C"],
  p(img(32, 35, (130, 450, 900, 710), "structures of HClO, HClO2, HClO3 and HClO4 with the lone pairs on chlorine; number of lone pairs on Cl in (ii) and (iii) together is 3, hybridisation of Cl in (iv) is sp3, the strongest acid is HClO4 (iv)", src="sol")),
  multi=True)

q(33, "Practical Chemistry",
  p(r"The pair(s) of ions where BOTH the ions are precipitated upon passing \(\mathrm{H_2S}\) gas in presence of dilute HCl, is(are)"),
  opts(r"\(\mathrm{Ba^{2+}, Zn^{2+}}\)", r"\(\mathrm{Bi^{3+}, Fe^{3+}}\)", r"\(\mathrm{Cu^{2+}, Pb^{2+}}\)", r"\(\mathrm{Hg^{2+}, Bi^{3+}}\)"),
  ["C", "D"],
  p(r"Precipitate is formed on passing \(\mathrm{H_2S}\) in acidic medium i.e. the ion must be of group II.",
    r"\(\mathrm{Cu^{2+}, Pb^{2+}, Hg^{2+}, Bi^{3+}}\)"),
  multi=True)

at(18)

q(34, "The p-Block Elements",
  p("Under hydrolytic conditions, the compounds used for preparation of linear polymer and for chain termination, respectively, are"),
  opts(r"\(\mathrm{CH_3SiCl_3}\) and \(\mathrm{Si(CH_3)_4}\)",
       r"\(\mathrm{(CH_3)_2SiCl_2}\) and \(\mathrm{(CH_3)_3SiCl}\)",
       r"\(\mathrm{(CH_3)_2SiCl_2}\) and \(\mathrm{CH_3SiCl_3}\)",
       r"\(\mathrm{SiCl_4}\) and \(\mathrm{(CH_3)_3SiCl}\)"),
  ["B"],
  p(r"For linear polymer, we need \(\mathrm{R_2SiCl_2}\) and for termination, we need \(\mathrm{R_3SiCl}\)."))

q(35, "Surface Chemistry",
  p(r"When \(\mathrm{O_2}\) is adsorbed on a metallic surface, electron transfer occurs from the metal to \(\mathrm{O_2}\). The <b>TRUE</b> statement(s) regarding this adsorption is(are)"),
  opts(r"\(\mathrm{O_2}\) is physisorbed",
       "heat is released",
       r"occupancy of \(\pi^*_{2p}\) of \(\mathrm{O_2}\) is increased",
       r"bond length of \(\mathrm{O_2}\) is increased"),
  ["B", "C", "D"],
  None,
  multi=True,
  note="Resonance's answer: (A). The official answer is (B), (C) and (D). Resonance prints no usable solution for this question (the working shown under it belongs to a different question).")

q(36, "States of Matter",
  p(r"One mole of a monoatomic real gas satisfies the equation \(p(V - b) = RT\) where \(b\) is a constant. The relationship of interatomic potential \(V(r)\) and interatomic distance \(r\) for the gas is given by"),
  opts(img(36, 18, (190, 630, 500, 830), "V(r) against r: steep repulsive wall, a negative well, then a tail approaching zero from below"),
       img(36, 18, (630, 620, 940, 830), "V(r) against r: a horizontal line at zero"),
       img(36, 18, (190, 850, 520, 1060), "V(r) against r: infinite repulsion at small r, zero beyond a certain distance"),
       img(36, 18, (630, 850, 940, 1060), "V(r) against r: infinite repulsion at small r, a square well below zero, then zero")),
  ["C"],
  p(r"\(p(V-b) = RT \Rightarrow pV - pb = RT \Rightarrow \dfrac{pV}{RT} = \dfrac{pb}{RT} + 1\)",
    r"\(Z = 1 + \dfrac{pb}{RT}\)",
    r"Hence \(Z > 1\) at all pressures.",
    "This means repulsive tendencies will be dominant when interatomic distance is small.",
    "This means interatomic potential is never negative but becomes positive at small interatomic distances.",
    "Hence answer is (C)"))

at(19)

PARA1 = img(37, 19, (105, 570, 1130, 905), "Paragraph 1: C8H6 with H2 over Pd-BaSO4 gives C8H8, which with i. B2H6, ii. H2O2, NaOH, H2O gives X; C8H8 with H2O, HgSO4, H2SO4 gives C8H8O, which with i. EtMgBr, H2O, ii. H+, heat gives Y")
PARA1b = img(38, 19, (105, 570, 1130, 905), "Paragraph 1: C8H6 with H2 over Pd-BaSO4 gives C8H8, which with i. B2H6, ii. H2O2, NaOH, H2O gives X; C8H8 with H2O, HgSO4, H2SO4 gives C8H8O, which with i. EtMgBr, H2O, ii. H+, heat gives Y")
SOL1 = (130, 510, 950, 810)

q(37, "Hydrocarbons",
  p("<b>Paragraph 1.</b> In the following reactions", PARA1, "Compound <b>X</b> is"),
  opts(img(37, 19, (170, 960, 420, 1070), "acetophenone"),
       img(37, 19, (610, 960, 850, 1070), "1-phenylethanol"),
       img(37, 19, (170, 1070, 420, 1150), "2-phenylethanol"),
       img(37, 19, (610, 1070, 850, 1150), "phenylacetaldehyde")),
  ["C"],
  p(img(37, 37, SOL1, "phenylacetylene to styrene by H2/Pd-BaSO4, then hydroboration-oxidation gives 2-phenylethanol X; hydration gives acetophenone, then EtMgBr gives a tertiary alcohol which dehydrates to Y", src="sol")))

q(38, "Hydrocarbons",
  p("<b>Paragraph 1.</b> In the following reactions", PARA1b, "The major compound <b>Y</b> is"),
  opts(img(38, 19, (170, 1205, 430, 1285), "1-phenylbut-2-ene (CH2-CH=CH-CH3 on the phenyl ring)"),
       img(38, 19, (610, 1205, 870, 1275), "1-phenylbut-1-ene (CH=CH-CH2-CH3 on the phenyl ring)"),
       img(38, 19, (170, 1285, 430, 1385), "2-phenylbut-1-ene (C(=CH2)-CH2-CH3 on the phenyl ring)"),
       img(38, 19, (610, 1284, 870, 1385), "2-phenylbut-2-ene (C(CH3)=CH-CH3 on the phenyl ring)")),
  ["D"],
  p(img(38, 37, SOL1, "phenylacetylene to styrene by H2/Pd-BaSO4, then hydroboration-oxidation gives 2-phenylethanol X; hydration gives acetophenone, then EtMgBr gives a tertiary alcohol which dehydrates (E1) to Y, 2-phenylbut-2-ene", src="sol")))

at(20)

PARA2 = p("<b>Paragraph 2.</b> When 100 mL of 1.0 M HCl was mixed with 100 mL of 1.0 M NaOH in an insulated beaker at constant pressure, a temperature increase of 5.7 &deg;C was measured for the beaker and its contents (<b>Expt. 1</b>). Because the enthalpy of neutralization of a strong acid with a strong base is a constant (&minus;57.0 kJ mol<sup>&minus;1</sup>), this experiment could be used to measure the calorimeter constant. In a second experiment (<b>Expt. 2</b>), 100 mL of 2.0 M acetic acid (\\(K_a = 2.0 \\times 10^{-5}\\)) was mixed with 100 mL of 1.0 M NaOH (under identical conditions to <b>Expt. 1</b>) where a temperature rise of 5.6 &deg;C was measured.",
          "(Consider heat capacity of all solutions as 4.2 J g<sup>&minus;1</sup> K<sup>&minus;1</sup> and density of all solutions as 1.0 g mL<sup>&minus;1</sup>)")

q(39, "Thermodynamics",
  p(PARA2, r"Enthalpy of dissociation (in kJ mol<sup>&minus;1</sup>) of acetic acid obtained from the <b>Expt. 2</b> is"),
  opts("1.0", "10.0", "24.5", "51.4"),
  ["A"],
  p("Let the heat capacity of insulated beaker be C.",
    "Mass of aqueous content in expt. 1 = (100 + 100) &times; 1 = 200 g",
    r"\(\Rightarrow\) Total heat capacity = \((C + 200 \times 4.2)\) J/K",
    r"Moles of acid, base neutralised in expt. 1 = \(0.1 \times 1 = 0.1\)",
    r"\(\Rightarrow\) Heat released in expt. 1 = \(0.1 \times 57 = 5.7\) kJ",
    r"\(\Rightarrow 5.7 \times 1000 = (C + 200 \times 4.2) \times \Delta T\)",
    r"\(5.7 \times 1000 = (C + 200 \times 4.2) \times 5.7\)",
    r"\(\Rightarrow (C + 200 \times 4.2) = 1000\)",
    "In second experiment,",
    r"\(n_{\mathrm{CH_3COOH}} = 0.2,\ n_{\mathrm{NaOH}} = 0.1\)",
    "Total mass of aqueous content = 200 g",
    r"\(\Rightarrow\) Total heat capacity = \((C + 200 \times 4.2) = 1000\)",
    r"\(\Rightarrow\) Heat released = \(1000 \times 5.6 = 5600\) J",
    r"Overall, only 0.1 mol of \(\mathrm{CH_3COOH}\) undergo neutralization.",
    r"\(\Rightarrow \Delta H_{\text{neutralization}}\) of \(\mathrm{CH_3COOH} = \dfrac{-5600}{0.1} = -56000\) J/mol \(= -56\) kJ/mol.",
    r"\(\Rightarrow \Delta H_{\text{ionization}}\) of \(\mathrm{CH_3COOH} = 57 - 56 = 1\) kJ/mol"))

q(40, "Equilibrium",
  p(PARA2, r"The pH of the solution after <b>Expt. 2</b> is"),
  opts("2.8", "4.7", "5.0", "7.0"),
  ["B"],
  p(r"Final solution contain 0.1 mole of \(\mathrm{CH_3COOH}\) and \(\mathrm{CH_3COONa}\) each. Hence it is a buffer solution.",
    r"\(\mathrm{pH = p}K_a + \log\dfrac{[\mathrm{CH_3COO^-}]}{[\mathrm{CH_3COOH}]}\)",
    r"\(= 5 - \log 2 + \log\dfrac{0.1}{0.1} = 4.7\)"))

paper.save()
