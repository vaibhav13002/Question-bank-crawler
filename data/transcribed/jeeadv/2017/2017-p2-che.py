"""JEE Advanced 2017 Paper 2, Chemistry (Q.19 - Q.36 as printed), from the official paper (answers printed under each question), with worked solutions from Resonance's whole-paper solutions (Code 8)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(19, "Solutions",
  p(r"Pure water freezes at 273 K and 1 bar. The addition of 34.5 g of ethanol to 500 g of water changes the freezing point of the solution. Use the freezing point depression constant of water as \(2\ \mathrm{K\,kg\,mol^{-1}}\). The figures shown below represent plots of vapour pressure (V.P.) versus temperature (T). [molecular weight of ethanol is \(46\ \mathrm{g\,mol^{-1}}\)]",
    "Among the following, the option representing change in the freezing point is"),
  opts(img(19, 15, (222, 845, 592, 1065), "vapour pressure versus T/K: curves for ice, water and water + ethanol, with the water + ethanol curve meeting the ice curve at 270 K and water at 273 K; both liquid curves fall as T increases"),
       img(19, 15, (668, 845, 1040, 1065), "vapour pressure versus T/K: curves for ice, water and water + ethanol rising with T, the water + ethanol curve meeting the ice curve at 271 K and water at 273 K"),
       img(19, 15, (222, 1125, 592, 1345), "vapour pressure versus T/K: curves for ice, water and water + ethanol rising with T, the water + ethanol curve meeting the ice curve at 270 K and water at 273 K"),
       img(19, 15, (668, 1125, 1040, 1345), "vapour pressure versus T/K: curves for ice, water and water + ethanol, with the water + ethanol curve meeting the ice curve at 271 K and water at 273 K; both liquid curves fall as T increases")),
  ["C"],
  p(r"As T increases, V.P. increases, so the options with falling liquid curves are rejected.",
    r"\(\Delta T_f = K_f \times m\)",
    r"\(273 - T_f' = 2 \times \dfrac{34.5/46}{0.5}\)",
    r"\(\therefore T_f' = 270\ \mathrm{K}\)"))

at(16)

q(20, "Electrochemistry",
  p(r"For the following cell,",
    r"\(\mathrm{Zn(s)\,|\,ZnSO_4(aq)\,\|\,CuSO_4(aq)\,|\,Cu(s)}\)",
    r"when the concentration of \(\mathrm{Zn^{2+}}\) is 10 times the concentration of \(\mathrm{Cu^{2+}}\), the expression for \(\Delta G\) (in \(\mathrm{J\,mol^{-1}}\)) is",
    r"[F is Faraday constant; R is gas constant; T is temperature; \(E^o\)(cell) = 1.1 V]"),
  opts(r"1.1F", r"2.303RT \(-\) 2.2F", r"2.303RT + 1.1F", r"\(-\)2.2F"),
  ["B"],
  p(r"\(\Delta G = \Delta G^\circ + 2.303\,RT \log_{10} Q\); \(Q = \dfrac{[\mathrm{Zn^{2+}}]}{[\mathrm{Cu^{2+}}]}\)",
    r"\(= -2F(1.1) + 2.303\,RT \log_{10} 10\)",
    r"\(= 2.303\,RT - 2.2F\)"))

q(21, "Thermodynamics",
  p(r"The standard state Gibbs free energies of formation of C(graphite) and C(diamond) at T = 298 K are",
    r"\(\Delta_f G^o[\mathrm{C(graphite)}] = 0\ \mathrm{kJ\,mol^{-1}}\)",
    r"\(\Delta_f G^o[\mathrm{C(diamond)}] = 2.9\ \mathrm{kJ\,mol^{-1}}\).",
    r"The standard state means that the pressure should be 1 bar, and substance should be pure at a given temperature. The conversion of graphite [C(graphite)] to diamond [C(diamond)] reduces its volume by \(2\times10^{-6}\ \mathrm{m^3\,mol^{-1}}\). If C(graphite) is converted to C(diamond) isothermally at T = 298 K, the pressure at which C(graphite) is in equilibrium with C(diamond), is",
    r"[Useful information: 1 J = 1 kg m<sup>2</sup> s<sup>&minus;2</sup>; 1 Pa = 1 kg m<sup>&minus;1</sup> s<sup>&minus;2</sup>; 1 bar = 10<sup>5</sup> Pa]"),
  opts("14501 bar", "58001 bar", "1450 bar", "29001 bar"),
  ["A"],
  p(r"\(dG = V\,dP - S\,dT\)",
    r"At constant T = 298 K, \(S\,dT = 0\), so \(dG = V\,dP\)",
    r"\(\displaystyle\int_1^P dG = \int_1^P V\,dP\), so \(G - G^\circ = V(P-1)\) [solids are involved, so V is almost constant]",
    r"\(\Delta_r G = [G^\circ_{\mathrm{diamond}} + V_d(P-1)] - [G^\circ_{\mathrm{graphite}} + V_g(P-1)]\)",
    r"\(0 = 2.9\times10^3 + (P-1)\,10^5\,(-2\times10^{-6})\)",
    r"\(\therefore P = 14501\) bar"))

q(22, "General Principles and Processes of Isolation of Elements",
  p(r"Which of the following combination will produce \(\mathrm{H_2}\) gas?"),
  opts(r"Fe metal and conc. \(\mathrm{HNO_3}\)", r"Cu metal and conc. \(\mathrm{HNO_3}\)",
       r"Zn metal and NaOH(aq)", r"Au metal and NaCN(aq) in the presence of air"),
  ["C"],
  p(r"Fe + conc. \(\mathrm{HNO_3}\) \(\longrightarrow\) passivity",
    r"Cu + conc. \(\mathrm{HNO_3}\) \(\longrightarrow\) \(\mathrm{NO_2}\)",
    r"Au + NaCN + \(\mathrm{O_2}\) \(\longrightarrow\) \(\mathrm{[Au(CN)_2]^-}\)",
    r"Zn + NaOH \(\longrightarrow\) \(\mathrm{Na_2ZnO_2 + H_2}\)"))

at(17)

q(23, "The p-Block Elements",
  p(r"The order of the oxidation state of the phosphorus atom in \(\mathrm{H_3PO_2}\), \(\mathrm{H_3PO_4}\), \(\mathrm{H_3PO_3}\), and \(\mathrm{H_4P_2O_6}\) is"),
  opts(r"\(\mathrm{H_3PO_3 > H_3PO_2 > H_3PO_4 > H_4P_2O_6}\)",
       r"\(\mathrm{H_3PO_4 > H_3PO_2 > H_3PO_3 > H_4P_2O_6}\)",
       r"\(\mathrm{H_3PO_4 > H_4P_2O_6 > H_3PO_3 > H_3PO_2}\)",
       r"\(\mathrm{H_3PO_2 > H_3PO_3 > H_4P_2O_6 > H_3PO_4}\)"),
  ["C"],
  p(r"Correct order: \(\mathrm{H_3PO_4 > H_4P_2O_6 > H_3PO_3 > H_3PO_2}\), with phosphorus in the oxidation states +5, +4, +3 and +1 respectively."))

q(24, "Amines",
  p("The major product of the following reaction is",
    img(24, 17, (400, 430, 850, 570), "2'-amino-biphenyl-3-ol (an aminophenyl ring joined to a hydroxyphenyl ring) treated with (i) NaNO2, HCl, 0 C and (ii) aq. NaOH")),
  opts(img(24, 17, (300, 640, 500, 765), "biphenyl with OH on one ring and Cl on the other ring ortho to the ring junction"),
       img(24, 17, (740, 620, 960, 760), "biphenyl with ONa on one ring and a diazonium chloride group N2Cl on the other ring ortho to the ring junction"),
       img(24, 17, (300, 840, 500, 965), "a fused tricyclic benzo[c]cinnoline-type ring with N=N between two rings and an OH on the outer ring, placed away from the N=N side"),
       img(24, 17, (750, 870, 960, 965), "a fused tricyclic benzo[c]cinnoline-type ring with N=N between two rings and an OH on the outer ring next to the N=N")),
  ["C"],
  p(img(24, 26, (170, 570, 1030, 870), "the amine is diazotised with NaNO2/HCl, then in aq. NaOH the phenoxide attacks the diazonium group intramolecularly, giving the fused cyclic azo compound bearing OH", src="sol")))

q(25, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The order of basicity among the following compounds is",
    img(25, 17, (280, 1040, 960, 1175), "four compounds: I acetamidine (CH3-C(=NH)-NH2), II 2-imidazoline (a five-membered ring with two N atoms, one C=N and one NH, and two CH2), III imidazole, IV guanidine (H2N-C(=NH)-NH2)")),
  opts(r"II > I > IV > III", r"IV > II > III > I", r"IV > I > II > III", r"I > IV > III > II"),
  ["C"],
  p(img(25, 24, (170, 745, 1095, 1250), "the conjugate acid of guanidine is stabilised by resonance with two different NH2 groups; that of acetamidine by resonance with one NH2 group and hyperconjugation of CH3; that of imidazoline by resonance with only one NH2 group", src="sol"),
    r"(III) is least basic, as the lone pair is used in aromaticity."))

at(18)

q(26, "Surface Chemistry",
  p("The correct statement(s) about surface properties is(are)"),
  opts("Adsorption is accompanied by decrease in enthalpy and decrease in entropy of the system",
       "The critical temperatures of ethane and nitrogen are 563 K and 126 K, respectively. The adsorption of ethane will be more than that of nitrogen on same amount of activated charcoal at a given temperature",
       "Cloud is an emulsion type of colloid in which liquid is dispersed phase and gas is dispersion medium",
       "Brownian motion of colloidal particles does not depend on the size of the particles but depends on viscosity of the solution"),
  ["A", "B"],
  p("The higher the critical temperature, the higher will be the extent of adsorption.",
    "Cloud is an aerosol; emulsions are liquid-liquid colloidal systems.",
    r"For adsorption \(\Delta H\) is negative and \(\Delta S\) is negative.",
    "Brownian movement of colloidal particles depends on the size of the particles."),
  multi=True)

at(19)

q(27, "Equilibrium",
  p(r"For a reaction taking place in a container in equilibrium with its surroundings, the effect of temperature on its equilibrium constant \(K\) in terms of change in entropy is described by"),
  opts(r"With increase in temperature, the value of \(K\) for exothermic reaction decreases because the entropy change of the system is positive",
       r"With increase in temperature, the value of \(K\) for endothermic reaction increases because unfavourable change in entropy of the surroundings decreases",
       r"With increase in temperature, the value of \(K\) for endothermic reaction increases because the entropy change of the system is negative",
       r"With increase in temperature, the value of \(K\) for exothermic reaction decreases because favourable change in entropy of the surroundings decreases"),
  ["B", "D"],
  p(r"\(\Delta S_{\mathrm{surr}} = \dfrac{-\Delta H}{T_{\mathrm{surr}}}\)",
    r"For an endothermic reaction, if \(T_{\mathrm{surr}}\) increases, \(\Delta S_{\mathrm{surr}}\) will increase.",
    r"For an exothermic reaction, if \(T_{\mathrm{surr}}\) increases, \(\Delta S_{\mathrm{surr}}\) will decrease."),
  multi=True)

q(28, "Chemical Kinetics",
  p("In a bimolecular reaction, the steric factor P was experimentally determined to be 4.5. The correct option(s) among the following is(are)"),
  opts("The activation energy of the reaction is unaffected by the value of the steric factor",
       "Experimentally determined value of frequency factor is higher than that predicted by Arrhenius equation",
       "Since P = 4.5, the reaction will not proceed unless an effective catalyst is used",
       "The value of frequency factor predicted by Arrhenius equation is higher than that determined experimentally"),
  ["A", "B"],
  p(r"(A) \(E_a\) is independent of the steric factor.",
    r"(B) \(P = \dfrac{k_{\mathrm{actual}}}{k_{\mathrm{theoretical}}}\), so \(A_{\mathrm{actual}} > A_{\mathrm{theoretical}}\)."),
  multi=True)

at(20)

q(29, "Haloalkanes and Haloarenes",
  p("For the following compounds, the correct statement(s) with respect to nucleophilic substitution reactions is(are)",
    img(29, 20, (320, 250, 930, 380), "four bromides: I benzyl bromide, II (bromomethyl)cyclohexane, III tert-butyl bromide, IV (1-bromoethyl)benzene")),
  opts(r"<b>I</b> and <b>III</b> follow \(\mathrm{S_N1}\) mechanism",
       r"<b>I</b> and <b>II</b> follow \(\mathrm{S_N2}\) mechanism",
       r"Compound <b>IV</b> undergoes inversion of configuration",
       r"The order of reactivity for <b>I</b>, <b>III</b> and <b>IV</b> is: <b>IV</b> > <b>I</b> > <b>III</b>"),
  ["A", "B", "C"],
  p(r"IV is a 2&deg; benzylic halide and may follow both \(\mathrm{S_N1}\) and \(\mathrm{S_N2}\) pathways.",
    r"I (1&deg; benzylic halide) and III (3&deg; alkyl halide) follow \(\mathrm{S_N1}\).",
    r"I and II both follow \(\mathrm{S_N2}\), as both are 1&deg; halides."),
  multi=True, status="NEEDS_REVIEW",
  note="The official answer key accepts either {A, B, C} or {A, B, C, D}. GradeGo can hold only one set; {A, B, C} is entered. Decide whether to also accept D.")

q(30, "The p-Block Elements",
  p("Among the following, the correct statement(s) is(are)"),
  opts(r"\(\mathrm{Al(CH_3)_3}\) has the three-centre two-electron bonds in its dimeric structure",
       r"\(\mathrm{BH_3}\) has the three-centre two-electron bonds in its dimeric structure",
       r"\(\mathrm{AlCl_3}\) has the three-centre two-electron bonds in its dimeric structure",
       r"The Lewis acidity of \(\mathrm{BCl_3}\) is greater than that of \(\mathrm{AlCl_3}\)"),
  ["A", "B", "D"],
  p(img(30, 31, (170, 480, 700, 1060), "structures of the dimers Al2(CH3)6 (two bridging CH3 groups forming three-centre two-electron bonds), Al2Cl6 (two bridging Cl atoms) and B2H6 (two bridging H atoms forming three-centre two-electron bonds); BCl3 is the stronger Lewis acid because of the small size of boron", src="sol")),
  multi=True)

q(31, "The p-Block Elements",
  p("The option(s) with only amphoteric oxides is(are)"),
  opts(r"\(\mathrm{Cr_2O_3}\), BeO, SnO, \(\mathrm{SnO_2}\)", r"\(\mathrm{Cr_2O_3}\), CrO, SnO, PbO",
       r"NO, \(\mathrm{B_2O_3}\), PbO, \(\mathrm{SnO_2}\)", r"ZnO, \(\mathrm{Al_2O_3}\), PbO, \(\mathrm{PbO_2}\)"),
  ["A", "D"],
  p(r"NO is neutral, \(\mathrm{B_2O_3}\) is acidic and CrO is basic. All the other oxides are amphoteric."),
  multi=True)

at(21)

q(32, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Compounds <b>P</b> and <b>R</b> upon ozonolysis produce <b>Q</b> and <b>S</b>, respectively. The molecular formula of <b>Q</b> and <b>S</b> is \(\mathrm{C_8H_8O}\). <b>Q</b> undergoes Cannizzaro reaction but not haloform reaction, whereas <b>S</b> undergoes haloform reaction but not Cannizzaro reaction.",
    img(32, 21, (410, 285, 830, 490), "(i) P with O3/CH2Cl2 then Zn/H2O gives Q (C8H8O); (ii) R with O3/CH2Cl2 then Zn/H2O gives S (C8H8O)"),
    "The option(s) with suitable combination of <b>P</b> and <b>R</b>, respectively, is(are)"),
  opts(img(32, 21, (190, 575, 600, 690), "P is 4-methylstyrene and R is alpha-methylstyrene (2-phenylpropene)"),
       img(32, 21, (640, 570, 1060, 690), "P is 1-(3-methylphenyl)propene and R is 2-methyl-1-phenylprop-1-ene (an isobutenyl-benzene)"),
       img(32, 21, (190, 760, 600, 890), "P is 1-(2-methylphenyl)-2-methylprop-1-ene and R is 2-(2-methylphenyl)but-2-ene"),
       img(32, 21, (620, 810, 1060, 890), "P is 4-methylstyrene and R is 4-methyl-alpha-methylstyrene (2-(4-methylphenyl)propene)")),
  ["A", "B"],
  p(img(32, 34, (203, 855, 800, 1075), "ozonolysis of 4-methylstyrene gives 4-methylbenzaldehyde (Q); ozonolysis of alpha-methylstyrene gives acetophenone (S)", src="sol"),
    img(32, 34, (205, 1100, 700, 1225), "ozonolysis of 1-(3-methylphenyl)propene, with the carbonyl product drawn as printed in the source", src="sol"),
    img(32, 34, (170, 1228, 700, 1365), "ozonolysis of the alkene 2-methyl-1-phenylprop-1-ene-type compound gives acetophenone", src="sol")),
  multi=True,
  note="In the source solution the aldehyde product of the option B first alkene is drawn with a stray CH2= (as an aryl vinyl-type structure); ozonolysis gives the m-tolualdehyde-type carbonyl. The answer is unaffected.")

at(22)

q(33, "The p-Block Elements",
  p(r"<b>Paragraph 1</b>",
    r"Upon heating \(\mathrm{KClO_3}\) in the presence of catalytic amount of \(\mathrm{MnO_2}\), a gas <b>W</b> is formed. Excess amount of <b>W</b> reacts with white phosphorus to give <b>X</b>. The reaction of <b>X</b> with pure \(\mathrm{HNO_3}\) gives <b>Y</b> and <b>Z</b>.",
    r"<b>W</b> and <b>X</b> are, respectively"),
  opts(r"\(\mathrm{O_3}\) and \(\mathrm{P_4O_6}\)", r"\(\mathrm{O_2}\) and \(\mathrm{P_4O_6}\)",
       r"\(\mathrm{O_2}\) and \(\mathrm{P_4O_{10}}\)", r"\(\mathrm{O_3}\) and \(\mathrm{P_4O_{10}}\)"),
  ["C"],
  p(r"\(\mathrm{KClO_3 \xrightarrow[MnO_2]{\Delta} KCl + O_2}\) (W)",
    r"\(\mathrm{P_4 + O_2 \longrightarrow P_4O_{10}}\) (X) [white P, excess \(\mathrm{O_2}\)]",
    r"\(\mathrm{P_4O_{10} + HNO_3 \longrightarrow N_2O_5 + HPO_3}\) (Y and Z)"))

q(34, "The p-Block Elements",
  p(r"<b>Paragraph 1</b>",
    r"Upon heating \(\mathrm{KClO_3}\) in the presence of catalytic amount of \(\mathrm{MnO_2}\), a gas <b>W</b> is formed. Excess amount of <b>W</b> reacts with white phosphorus to give <b>X</b>. The reaction of <b>X</b> with pure \(\mathrm{HNO_3}\) gives <b>Y</b> and <b>Z</b>.",
    r"<b>Y</b> and <b>Z</b> are, respectively"),
  opts(r"\(\mathrm{N_2O_3}\) and \(\mathrm{H_3PO_4}\)", r"\(\mathrm{N_2O_5}\) and \(\mathrm{HPO_3}\)",
       r"\(\mathrm{N_2O_4}\) and \(\mathrm{HPO_3}\)", r"\(\mathrm{N_2O_4}\) and \(\mathrm{H_3PO_3}\)"),
  ["B"],
  p(r"\(\mathrm{KClO_3 \xrightarrow[MnO_2]{\Delta} KCl + O_2}\) (W)",
    r"\(\mathrm{P_4 + O_2 \longrightarrow P_4O_{10}}\) (X) [white P, excess \(\mathrm{O_2}\)]",
    r"\(\mathrm{P_4O_{10} + HNO_3 \longrightarrow N_2O_5 + HPO_3}\) (Y and Z)"))

at(23)

def para2(no):
  return p(r"<b>Paragraph 2</b>",
          r"The reaction of compound <b>P</b> with \(\mathrm{CH_3MgBr}\) (excess) in \(\mathrm{(C_2H_5)_2O}\) followed by addition of \(\mathrm{H_2O}\) gives <b>Q</b>. The compound <b>Q</b> on treatment with \(\mathrm{H_2SO_4}\) at 0&deg;C gives <b>R</b>. The reaction of <b>R</b> with \(\mathrm{CH_3COCl}\) in the presence of anhydrous \(\mathrm{AlCl_3}\) in \(\mathrm{CH_2Cl_2}\) followed by treatment with \(\mathrm{H_2O}\) produces compound <b>S</b>. [Et in compound <b>P</b> is ethyl group]",
          img(no, 23, (225, 385, 980, 480), "compound P, a 4-tert-butylphenyl group carrying a CH2CH2CO2Et chain, converted in three steps through Q and R to S"))

q(35, "Hydrocarbons",
  para2(35) + p("The product <b>S</b> is"),
  opts(img(35, 23, (270, 590, 520, 730), "a 1,1-dimethylindane with a tert-butyl group and an acetyl group on the benzene ring"),
       img(35, 23, (710, 620, 980, 750), "an indene with a tert-butyl group, an acetyl group on the benzene ring and a methyl group on the double bond"),
       img(35, 23, (270, 820, 530, 945), "a benzene ring with a tert-butyl group, an acetyl group and a CH2-CH=C(CH3)2 side chain"),
       img(35, 23, (710, 780, 980, 925), "a benzene ring with tert-butyl, an SO3H group, an acetyl group and a CH2CH2COCH3 side chain")),
  ["A"],
  p(img(35, 36, (170, 1050, 1100, 1385), "P reacts with excess CH3MgBr then water to give the tertiary alcohol Q; H2SO4 at 0 C gives R, 1,1-dimethylindane bearing tert-butyl, by intramolecular Friedel-Crafts alkylation; CH3COCl/AlCl3 then gives S, the acetyl derivative of R", src="sol")))

q(36, "Hydrocarbons",
  para2(36) + p(r"The reactions, <b>Q</b> to <b>R</b> and <b>R</b> to <b>S</b>, are"),
  opts("Dehydration and Friedel-Crafts acylation", "Aromatic sulfonation and Friedel-Crafts acylation",
       "Friedel-Crafts alkylation, dehydration and Friedel-Crafts acylation",
       "Friedel-Crafts alkylation and Friedel-Crafts acylation"),
  ["D"],
  p(r"The process involved in the \(Q \longrightarrow R\) reaction is alkylation.",
    r"The process involved in the \(R \longrightarrow S\) reaction is acylation."))

paper.save()
