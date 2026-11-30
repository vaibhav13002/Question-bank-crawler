"""JEE Advanced 2012 Paper 2, Chemistry (Q21 - Q40 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(13)

q(21, "Coordination Compounds",
  p(r"\(\mathrm{NiCl_2\{P(C_2H_5)_2(C_6H_5)\}_2}\) exhibits temperature dependent magnetic behaviour (paramagnetic / diamagnetic). The coordination geometries of \(\mathrm{Ni^{2+}}\) in the paramagnetic and diamagnetic states are respectively"),
  opts("tetrahedral and tetrahedral", "square planar and square planar", "tetrahedral and square planar", "square planar and tetrahedral"),
  ["C"], None)

q(22, "General Principles and Processes of Isolation of Elements",
  p(r"In the cyanide extraction process of silver from argentite ore, the oxidizing and reducing agents used are"),
  opts(r"\(\mathrm{O_2}\) and CO respectively.", r"\(\mathrm{O_2}\) and Zn dust respectively.", r"\(\mathrm{HNO_3}\) and Zn dust respectively.", r"\(\mathrm{HNO_3}\) and CO respectively."),
  ["B"], None)

q(23, "The p-Block Elements",
  p(r"The reaction of white phosphorus with aqueous NaOH gives phosphine along with another phosphorus containing compound. The reaction type; the oxidation states of phosphorus in phosphine and the other product are respectively"),
  opts(r"redox reaction; \(-3\) and \(-5\)", r"redox reaction; \(+3\) and \(+5\)", r"disproportionation reaction; \(-3\) and \(+5\)", r"disproportionation reaction; \(-3\) and \(+3\)"),
  ["A", "B", "C", "D"], None, status="DROPPED",
  note="Official answer: zero marks to all.")

at(14)

q(24, "Chemical Bonding and Molecular Structure",
  p(r"The shape of \(\mathrm{XeO_2F_2}\) molecule is"),
  opts("trigonal bipyramidal", "square planar", "tetrahedral", "see-saw"),
  ["D"], None)

q(25, "Solutions",
  p(r"For a dilute solution containing 2.5 g of a non-volatile non-electrolyte solute in 100 g of water, the elevation in boiling point at 1 atm pressure is 2&deg;C. Assuming concentration of solute is much lower than the concentration of solvent, the vapour pressure (mm of Hg) of the solution is (take \(K_b = 0.76\) K kg mol<sup>&minus;1</sup>)"),
  opts("724", "740", "736", "718"),
  ["A"], None)

q(26, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The compound that undergoes decarboxylation most readily under mild condition is"),
  opts(img(26, 14, (195, 855, 420, 1000), "cyclohexane with COOH and CH2COOH on adjacent carbons"),
       img(26, 14, (480, 855, 625, 1000), "cyclohexanone with COOH on the carbon next to the C=O"),
       img(26, 14, (685, 855, 870, 1000), "cyclohexane with COOH on two adjacent carbons"),
       img(26, 14, (930, 855, 1095, 1000), "cyclohexanone with CH2COOH on the carbon next to the C=O")),
  ["B"], None)

at(15)

q(27, "Thermodynamics",
  p(r"Using the data provided, calculate the multiple bond energy (kJ mol<sup>&minus;1</sup>) of a \(\mathrm{C{\equiv}C}\) bond in \(\mathrm{C_2H_2}\). That energy is (take the bond energy of a C&ndash;H bond as 350 kJ mol<sup>&minus;1</sup>.)",
    r"\[ 2\mathrm{C(s)} + \mathrm{H_2(g)} \longrightarrow \mathrm{C_2H_2(g)} \qquad \Delta H = 225 \text{ kJ mol}^{-1} \]",
    r"\[ 2\mathrm{C(s)} \longrightarrow 2\mathrm{C(g)} \qquad \Delta H = 1410 \text{ kJ mol}^{-1} \]",
    r"\[ \mathrm{H_2(g)} \longrightarrow 2\mathrm{H(g)} \qquad \Delta H = 330 \text{ kJ mol}^{-1} \]"),
  opts("1165", "837", "865", "815"),
  ["D"], None)

q(28, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product H of the given reaction sequence is",
    r"\[ \mathrm{CH_3-CH_2-CO-CH_3} \xrightarrow{\ \ominus\mathrm{CN}\ } \mathrm{G} \xrightarrow[\text{Heat}]{95\%\ \mathrm{H_2SO_4}} \mathrm{H} \]"),
  opts(r"\(\mathrm{CH_3-CH=C(CH_3)-COOH}\)",
       r"\(\mathrm{CH_3-CH=C(CH_3)-CN}\)",
       r"\(\mathrm{CH_3-CH_2-C(OH)(CH_3)-COOH}\)",
       r"\(\mathrm{CH_3-CH=C(CH_3)-CO-NH_2}\)"),
  ["A"], None)

at(16)

q(29, "The p-Block Elements",
  p(r"Paragraph: Bleaching powder and bleach solution are produced on a large scale and used in several household products. The effectiveness of bleach solution is often measured by iodometry.",
    "Bleaching powder contains a salt of an oxoacid as one of its components. The anhydride of that oxoacid is"),
  opts(r"\(\mathrm{Cl_2O}\)", r"\(\mathrm{Cl_2O_7}\)", r"\(\mathrm{ClO_2}\)", r"\(\mathrm{Cl_2O_6}\)"),
  ["A"], None)

q(30, "Redox Reactions",
  p(r"Paragraph: Bleaching powder and bleach solution are produced on a large scale and used in several household products. The effectiveness of bleach solution is often measured by iodometry.",
    r"25 mL of household bleach solution was mixed with 30 mL of 0.50 M KI and 10 mL of 4 N acetic acid. In the titration of the liberated iodine, 48 mL of 0.25 N \(\mathrm{Na_2S_2O_3}\) was used to reach the end point. The molarity of the household bleach solution is"),
  opts("0.48 M", "0.96 M", "0.24 M", "0.024 M"),
  ["C"], None)

at(17)

q(31, "Electrochemistry",
  p(r"Paragraph: The electrochemical cell shown below is a concentration cell.",
    r"\(\mathrm{M \mid M^{2+}}\) (saturated solution of a sparingly soluble salt, \(\mathrm{MX_2}\)) \(\mathrm{\|\ M^{2+}}\) (0.001 mol dm<sup>&minus;3</sup>) \(\mathrm{\mid M}\)",
    r"The emf of the cell depends on the difference in concentrations of \(\mathrm{M^{2+}}\) ions at the two electrodes. The emf of the cell at 298 K is 0.059 V.",
    r"The solubility product (\(K_{sp}\); \(\mathrm{mol^3\,dm^{-9}}\)) of \(\mathrm{MX_2}\) at 298 K based on the information available for the given concentration cell is (take \(2.303 \times R \times 298/F = 0.059\) V)"),
  opts(r"\(1\times10^{-15}\)", r"\(4\times10^{-15}\)", r"\(1\times10^{-12}\)", r"\(4\times10^{-12}\)"),
  ["B"], None)

q(32, "Electrochemistry",
  p(r"Paragraph: The electrochemical cell shown below is a concentration cell.",
    r"\(\mathrm{M \mid M^{2+}}\) (saturated solution of a sparingly soluble salt, \(\mathrm{MX_2}\)) \(\mathrm{\|\ M^{2+}}\) (0.001 mol dm<sup>&minus;3</sup>) \(\mathrm{\mid M}\)",
    r"The emf of the cell depends on the difference in concentrations of \(\mathrm{M^{2+}}\) ions at the two electrodes. The emf of the cell at 298 K is 0.059 V.",
    r"The value of \(\Delta G\) (kJ mol<sup>&minus;1</sup>) for the given cell is (take 1F = 96500 C mol<sup>&minus;1</sup>)"),
  opts(r"\(-5.7\)", r"\(5.7\)", r"\(11.4\)", r"\(-11.4\)"),
  ["D"], None)

at(18)

q(33, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Paragraph: In the following reaction sequence, the compound J is an intermediate.",
    r"\[ \mathrm{I} \xrightarrow[\mathrm{CH_3COONa}]{(\mathrm{CH_3CO})_2\mathrm{O}} \mathrm{J} \xrightarrow[\text{(iii) anhyd. }\mathrm{AlCl_3}]{\text{(i) }\mathrm{H_2,Pd/C}\ \text{(ii) }\mathrm{SOCl_2}} \mathrm{K} \]",
    r"J (\(\mathrm{C_9H_8O_2}\)) gives effervescence on treatment with \(\mathrm{NaHCO_3}\) and a positive Baeyer's test.",
    "The compound I is"),
  opts(img(33, 18, (210, 550, 335, 720), "benzaldehyde"),
       img(33, 18, (405, 550, 525, 720), "benzyl alcohol"),
       img(33, 18, (595, 550, 750, 720), "acetophenone"),
       img(33, 18, (810, 545, 958, 740), "styrene")),
  ["A"], None)

q(34, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Paragraph: In the following reaction sequence, the compound J is an intermediate.",
    r"\[ \mathrm{I} \xrightarrow[\mathrm{CH_3COONa}]{(\mathrm{CH_3CO})_2\mathrm{O}} \mathrm{J} \xrightarrow[\text{(iii) anhyd. }\mathrm{AlCl_3}]{\text{(i) }\mathrm{H_2,Pd/C}\ \text{(ii) }\mathrm{SOCl_2}} \mathrm{K} \]",
    r"J (\(\mathrm{C_9H_8O_2}\)) gives effervescence on treatment with \(\mathrm{NaHCO_3}\) and a positive Baeyer's test.",
    "The compound K is"),
  opts(img(34, 18, (207, 905, 355, 1015), "indane"),
       img(34, 18, (425, 905, 615, 1020), "3,4-dihydrocoumarin (benzo-fused six-membered lactone)"),
       img(34, 18, (670, 905, 835, 1050), "1-indanone"),
       img(34, 18, (885, 905, 1090, 1015), "2-indanone")),
  ["C"], None)

at(19)

q(35, "Thermodynamics",
  p(r"The reversible expansion of an ideal gas under adiabatic and isothermal conditions is shown in the figure. Which of the following statement(s) is (are) correct?",
    img(35, 19, (140, 455, 600, 780), "P-V graph: from (P1, V1, T1) an isothermal curve ends at (P2, V2, T2) and a lower adiabatic curve ends at (P3, V2, T3)")),
  opts(r"\(T_1 = T_2\)", r"\(T_3 \gt T_1\)", r"\(w_{\text{isothermal}} \gt w_{\text{adiabatic}}\)", r"\(\Delta U_{\text{isothermal}} \gt \Delta U_{\text{adiabatic}}\)"),
  ["A", "C", "D"], None, multi=True, status="NEEDS_REVIEW",
  note="The printed official answer is 'ACD or AD'; the fuller set ACD is stored. Check which one to keep.")

at(20)

q(36, "Surface Chemistry",
  p(r"The given graphs / data I, II, III and IV represent general trends observed for different physisorption and chemisorption processes under mild conditions of temperature and pressure. Which of the following choice(s) about I, II, III and IV is (are) correct?",
    img(36, 20, (180, 315, 955, 915), "four panels: I amount adsorbed falls with T at constant P; II amount adsorbed rises with T at constant P; III amount adsorbed against P at 200 K and 250 K; IV potential energy against distance from the surface with E_ads and delta H_ads = 150 kJ per mol")),
  opts("I is physisorption and II is chemisorption", "I is physisorption and III is chemisorption", "IV is chemisorption and II is chemisorption", "IV is chemisorption and III is chemisorption"),
  ["A", "C"], None, multi=True)

at(21)

q(37, "Coordination Compounds",
  p(r"For the given aqueous reactions, which of the statement(s) is (are) true ?",
    img(37, 21, (160, 265, 935, 575), "excess KI + K3[Fe(CN)6] with dilute H2SO4 gives a brownish-yellow solution; adding ZnSO4 gives a white precipitate and a brownish-yellow filtrate; the filtrate with Na2S2O3 gives a colourless solution")),
  opts("The first reaction is a redox reaction.", r"White precipitate is \(\mathrm{Zn_3[Fe(CN)_6]_2}\).", "Addition of filtrate to starch solution gives blue colour.", "White precipitate is soluble in NaOH solution."),
  ["A", "C", "D"], None, multi=True)

at(22)

q(38, "The p-Block Elements",
  p(r"With respect to graphite and diamond, which of the statement(s) given below is (are) correct ?"),
  opts("Graphite is harder than diamond.", "Graphite has higher electrical conductivity than diamond.", "Graphite has higher thermal conductivity than diamond.", "Graphite has higher C-C bond order than diamond."),
  ["B", "D"], None, multi=True)

q(39, "Alcohols, Phenols and Ethers",
  p(r"With reference to the scheme given, which of the given statement(s) about T, U, V and W is (are) correct ?",
    img(39, 22, (170, 630, 600, 975), "T is a six-membered lactone (delta-lactone) with a methyl group; T with LiAlH4 gives U; U with CrO3/H+ gives V; U with excess (CH3CO)2O gives W")),
  opts("T is soluble in hot aqueous NaOH", "U is optically active", r"Molecular formula of W is \(\mathrm{C_{10}H_{18}O_4}\)", r"V gives effervescence on treatment with aqueous \(\mathrm{NaHCO_3}\)"),
  ["A", "C", "D"], None, multi=True)

at(23)

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Which of the given statement(s) about N, O, P and Q with respect to M is (are) correct ?",
    img(40, 23, (120, 205, 1085, 430, ), "five structures M, N, O (Fischer-type zigzag projections with HO, H, CH3, Cl) and P, Q (Newman projections)")),
  opts("M and N are non-mirror image stereoisomers", "M and O are identical", "M and P are enantiomers", "M and Q are identical"),
  ["A", "B", "C"], None, multi=True)

paper.save()
