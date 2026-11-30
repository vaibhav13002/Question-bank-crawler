"""JEE Advanced 2025 Paper 2, Chemistry (Q1 - Q16 as printed), from Resonance's question paper with answer key and text solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "Coordination Compounds",
  p(r"During sodium nitroprusside test of sulphide ion in an aqueous solution, one of the ligands coordinated to the metal ion is converted to"),
  opts(r"\(\mathrm{NOS^-}\)", r"\(\mathrm{SCN^-}\)", r"\(\mathrm{SNO^-}\)", r"\(\mathrm{NCS^-}\)"),
  ["A"],
  p(r"\(\mathrm{S^{2-} + [Fe(CN)_5(NO^+)]^{2-} \longrightarrow [Fe(CN)_5(NOS)]^{4-}}\) (purple)"))

q(2, "The p-Block Elements",
  p(r"The complete hydrolysis of \(\mathrm{ICl}\), \(\mathrm{ClF_3}\) and \(\mathrm{BrF_5}\), respectively, gives"),
  opts(r"\(\mathrm{IO^-}\), \(\mathrm{ClO_2^-}\) and \(\mathrm{BrO_3^-}\)",
       r"\(\mathrm{IO_3^-}\), \(\mathrm{ClO_2^-}\) and \(\mathrm{BrO_3^-}\)",
       r"\(\mathrm{IO^-}\), \(\mathrm{ClO^-}\) and \(\mathrm{BrO_2^-}\)",
       r"\(\mathrm{IO_3^-}\), \(\mathrm{ClO_4^-}\) and \(\mathrm{BrO_2^-}\)"),
  ["A"],
  p(r"\(\mathrm{ICl + H_2O \longrightarrow H^+ + OI^- + HCl}\)",
    r"\(\mathrm{BrF_5 + 3H_2O \longrightarrow H^+ + BrO_3^- + 5HF}\)",
    r"\(\mathrm{ClF_3 + 2H_2O \longrightarrow H^+ + ClO_2^- + 3HF}\)"))

q(3, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Monocyclic compounds P, Q, R and S are the major products formed in the reaction sequences given below.",
    img(3, 17, (195, 175, 700, 740), "four reaction sequences: 3-phenylpropanoic acid with Br2/red phosphorus then H2O gives P; benzaldehyde with acetaldehyde in aq. NaOH at 293 K gives Q; phenylacetylene with NaNH2 and allyl bromide, then Hg2+/H3O+ gives R; indene derivative with O3/Zn-H2O, CH3MgBr (2 equiv.) and H+/heat gives S", src="key"),
    r"The product having the highest number of unsaturated carbon atom(s) is"),
  opts("P", "Q", "R", "S"),
  ["D"],
  p(img(3, 5, (95, 95, 880, 810), "worked structures of P, Q, R and S with the number of unsaturated carbon atoms: P 6, Q 8, R 8, S 10"),
    r"Unsaturated carbon atoms: P = 6, Q = 8, R = 8, S = 10, so S has the most."))

at(5)

q(4, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The correct reaction/reaction sequence that would produce a dicarboxylic acid as the major product is"),
  [{"label": "A", "body": img(4, 17, (255, 1065, 560, 1190), "2-chloroethanol treated with (i) NaCN, (ii) HO-, H2O, (iii) H3O+", src="key")},
   {"label": "B", "body": img(4, 17, (255, 1195, 520, 1300), "an aldohexose, CHO-(CHOH)4-CH2OH, treated with Br2, H2O", src="key")},
   {"label": "C", "body": img(4, 17, (255, 1310, 570, 1385), "bromocyclohexane treated with (i) KOH, EtOH, (ii) KMnO4, H2SO4, heat", src="key")},
   {"label": "D", "body": img(4, 17, (255, 1395, 560, 1485), "a hydroxy ketone treated with H2CrO4", src="key")}],
  ["C"],
  p(img(4, 5, (165, 1064, 720, 1250), "2-chloroethanol with NaCN gives the nitrile, which on hydrolysis with HO-, H2O then H3O+ gives 3-hydroxypropanoic acid"),
    img(4, 6, (160, 95, 730, 470), "(B) the aldose with Br2/H2O gives the aldonic acid; (C) bromocyclohexane with KOH/EtOH gives cyclohexene, which with KMnO4/H2SO4 gives adipic acid, a dicarboxylic acid; (D) the hydroxy ketone with H2CrO4 gives a keto acid"),
    r"Only (C) gives a dicarboxylic acid (adipic acid)."))

at(6)

q(5, "States of Matter",
  p(r"The correct statement(s) about intermolecular forces is(are)"),
  opts(r"The potential energy between two point charges approaches zero more rapidly than the potential energy between a point dipole and a point charge as the distance between them approaches infinity.",
       r"The average potential energy of two rotating polar molecules that are separated by a distance r has \(1/r^3\) dependence.",
       r"The dipole-induced dipole average interaction energy is independent of temperature.",
       r"Nonpolar molecules attract one another even though neither has a permanent dipole moment."),
  ["C", "D"],
  p(r"(A) Separation energy of point charge and dipole becomes zero faster.",
    r"(B) The average potential energy of two rotating polar molecules that are separated by a distance r has \(1/r^6\) dependence.",
    r"(C) The dipole-induced dipole average interaction energy is independent of temperature.",
    r"(D) Nonpolar molecules also have force of attraction that is London force."),
  multi=True)

at(7)

q(6, "The p-Block Elements",
  p(r"The compound(s) with P&ndash;H bond(s) is(are)"),
  opts(r"\(\mathrm{H_3PO_4}\)", r"\(\mathrm{H_3PO_3}\)", r"\(\mathrm{H_4P_2O_7}\)", r"\(\mathrm{H_3PO_2}\)"),
  ["B", "D"],
  p(img(6, 7, (170, 445, 640, 900), "structures of H3PO4 (phosphoric acid), H3PO3 (phosphorous acid, one P-H bond), H4P2O7 (pyrophosphoric acid) and H3PO2 (hypophosphorous acid, two P-H bonds)")),
  multi=True)

q(7, "Amines",
  p(r"For the reaction sequence given below, the correct statement(s) is(are)",
    img(7, 19, (195, 195, 1085, 300), "tetralin treated with (i) KMnO4, H+, heat, (ii) NH3, heat, -2H2O gives X; X with (i) strong heating, (ii) ethanolic KOH, (iii) R-Br gives Y; Y with NaOH gives an aromatic compound and Z", src="key")),
  opts(r"Both X and Y are oxygen containing compounds.",
       r"Y on heating with \(\mathrm{CHCl_3/KOH}\) forms isocyanide.",
       r"Z reacts with Hinsberg's reagent.",
       r"Z is an aromatic primary amine."),
  ["A", "C"],
  p(img(7, 8, (90, 95, 1090, 710), "tetralin oxidised to phthalic acid, then phthalamide (X), then phthalimide, its potassium salt and N-alkylphthalimide (Y); NaOH gives sodium phthalate and the aliphatic primary amine R-NH2 (Z), which reacts with PhSO2Cl (Hinsberg reagent)")),
  multi=True)

at(8)

q(8, "Alcohols, Phenols and Ethers",
  p(r"For the reaction sequence given below, the correct statement(s) is(are)",
    img(8, 19, (185, 620, 930, 830), "a substituted delta-lactone with a phenyl group on a wedge bond treated with LiAlH4 gives P; P with CrO3-H2SO4 gives Q, and Q with NaOH and CaO, heat gives R; P with H2SO4 at 443 K gives S", src="key")),
  opts(r"P is optically active.",
       r"S gives Bayer's test.",
       r"Q gives effervescence with aq. \(\mathrm{NaHCO_3}\).",
       r"R is an alkyne."),
  ["B", "C"],
  p(img(8, 9, (90, 95, 900, 620), "the lactone is reduced to the diol P (optically inactive); oxidation gives the diacid Q; decarboxylation with NaOH/CaO gives R; dehydration of P with H2SO4 gives the dienes S, which decolourise Bayer's reagent; Q with aq. NaHCO3 gives CO2 effervescence")),
  multi=True)

at(9)

q(9, "The Solid State",
  p(r"The density (in g cm<sup>&minus;3</sup>) of the metal which forms a cubic close packed (ccp) lattice with an axial distance (edge length) equal to 400 pm is ______.",
    r"<b>Use:</b> Atomic mass of metal = 105.6 amu and Avogadro's constant = \(6 \times 10^{23}\) mol<sup>&minus;1</sup>"),
  [],
  {"value": 10.975, "tolerance": 0.125},
  p(r"\(d = \frac{Z \times M}{N_A \times a^3} = \frac{4 \times 105.6}{6 \times 10^{23} \times (4 \times 10^{-8})^3} = \frac{4 \times 105.6}{6 \times 10^{23} \times 64 \times 10^{-24}} = \frac{1 \times 105.6 \times 10}{6 \times 16} = 11\) g/cm<sup>3</sup>"))

q(10, "Equilibrium",
  p(r"The solubility of barium iodate in an aqueous solution prepared by mixing 200 mL of 0.010 M barium nitrate with 100 mL of 0.10 M sodium iodate is \(X \times 10^{-6}\) mol dm<sup>&minus;3</sup>. The value of X is ______.",
    r"<b>Use:</b> Solubility product constant (\(K_{sp}\)) of barium iodate = \(1.58 \times 10^{-9}\)"),
  [],
  {"value": 4.0, "tolerance": 0.15},
  p(r"After mixing: \([\mathrm{Ba^{2+}}] = \frac{0.02}{3}\) M and \([\mathrm{IO_3^-}] = \frac{0.1}{3}\) M",
    r"\(\mathrm{Ba^{2+} + 2IO_3^- \longrightarrow Ba(IO_3)_2}\); \(\mathrm{Ba^{2+}}\) is the limiting species, so excess \(\mathrm{IO_3^-} = \frac{0.1}{3} - \frac{2 \times 0.02}{3} = \frac{0.06}{3} = 2 \times 10^{-2}\) M",
    r"\(K_{sp}(\mathrm{Ba(IO_3)_2}) = [\mathrm{Ba^{2+}}][\mathrm{IO_3^-}]^2 = 1.58 \times 10^{-9}\)",
    r"\(s \times (2 \times 10^{-2})^2 = 1.58 \times 10^{-9}\)",
    r"\(s = \frac{1.58 \times 10^{-5}}{4} = 3.95 \times 10^{-6}\)"))

at(10)

q(11, "Surface Chemistry",
  p(r"Adsorption of phenol from its aqueous solution on to fly ash obeys Freundlich isotherm. At a given temperature, from 10 mg g<sup>&minus;1</sup> and 16 mg g<sup>&minus;1</sup> aqueous phenol solutions, the concentrations of adsorbed phenol are measured to be 4 mg g<sup>&minus;1</sup> and 10 mg g<sup>&minus;1</sup>, respectively. At this temperature, the concentration (in mg g<sup>&minus;1</sup>) of adsorbed phenol from 20 mg g<sup>&minus;1</sup> aqueous solution of phenol will be ______.",
    r"<b>Use:</b> \(\log_{10} 2 = 0.3\)"),
  [],
  {"value": 16.0, "tolerance": 0.5},
  p(r"From Freundlich isotherm, \(\frac{x}{m} = K(C)^{1/n}\)",
    r"\(\frac{4}{m} = K(10)^{1/n}\) ...... (i)",
    r"\(\frac{10}{m} = K(16)^{1/n}\) ...... (ii)",
    r"On doing (ii)/(i): \(\frac{10}{4} = \left(\frac{16}{10}\right)^{1/n} \Rightarrow \frac{5}{2} = \left(\frac{8}{5}\right)^{1/n}\)",
    r"\(\log 5 - \log 2 = [\log 8 - \log 5]\frac{1}{n}\), so \(0.4 = [3 \times 0.3 - 0.7]\frac{1}{n}\), giving \(n = \frac{1}{2}\)",
    r"\(\left(\frac{y}{m}\right) = K(20)^2\) ...... (iii)",
    r"From equations (iii) and (ii): \(\frac{y}{10} = \left(\frac{20}{16}\right)^2 = \left(\frac{5}{4}\right)^2 = \frac{25}{16}\)",
    r"\(y = 15.625\) mg g<sup>&minus;1</sup>"))

at(11)

q(12, "Chemical Kinetics",
  p(r"Consider a reaction \(A + R \longrightarrow\) Product. The rate of this reaction is measured to be \(k[A][R]\). At the start of the reaction, the concentration of R, \([R]_0\), is 10-times the concentration of A, \([A]_0\). The reaction can be considered to be a pseudo first order reaction with assumption that \(k[R] = k'\) is constant. Due to this assumption, the relative error (in %) in the rate when this reaction is 40 % complete, is ______.",
    r"[k and k' represent corresponding rate constants]"),
  [],
  {"value": 4.125, "tolerance": 0.125},
  p(r"Rate = \(k[A][R]\)",
    r"At start: \(R_1 = k[A]_0(10[A]_0) = 10k[A]_0^2\)",
    r"When the reaction is 40% complete: \(R_2 = k[0.6A]_0(9.6[A]_0) = k(0.6 \times 9.6)[A]_0^2\)",
    r"For pseudo 1st order reaction: \(R'_1 = k'[A]_0\) and \(R'_2 = k' \times 0.6[A]_0 = k \times 10[A]_0 \times 0.6[A]_0 = k \times 6[A]_0^2\)",
    r"% error \(= \left[\frac{6 - 0.6 \times 9.6}{0.6 \times 9.6}\right] \times 100 = \left[\frac{1 - 0.96}{0.96}\right] \times 100 = 4.17\)"))

q(13, "Solutions",
  p(r"At 300 K, an ideal dilute solution of a macromolecule exerts osmotic pressure that is expressed in terms of the height (h) of the solution (density = 1.00 g cm<sup>&minus;3</sup>) where h is equal to 2.00 cm. If the concentration of the dilute solution of the macromolecule is 2.00 g dm<sup>&minus;3</sup>, the molar mass of the macromolecule is calculated to be \(X \times 10^4\) g mol<sup>&minus;1</sup>. The value of X is ______.",
    r"<b>Use:</b> Universal gas constant (R) = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup> and acceleration due to gravity (g) = 10 m s<sup>&minus;2</sup>"),
  [],
  {"value": 2.475, "tolerance": 0.075},
  p(r"\(\pi = hdg = CRT\)",
    r"\(2 \times 1 \times 10 = \left[\frac{2}{M \times 1}\right] \times 0.083 \times 300\)",
    r"\(M = \frac{2 \times 0.083 \times 300}{20} = 2.49\)"))

at(12)

q(14, "Electrochemistry",
  p(r"An electrochemical cell is fueled by the combustion of butane at 1 bar and 298 K. Its cell potential is \(\frac{X}{F} \times 10^3\) volts, where F is the Faraday constant. The value of X is ______.",
    r"<b>Use:</b> Standard Gibbs energies of formation at 298 K are: \(\Delta_f G^\circ_{\mathrm{CO_2}} = -394\) kJ mol<sup>&minus;1</sup>; \(\Delta_f G^\circ_{\mathrm{water}} = -237\) kJ mol<sup>&minus;1</sup>; \(\Delta_f G^\circ_{\mathrm{butane}} = -18\) kJ mol<sup>&minus;1</sup>"),
  [],
  {"value": 105.5, "tolerance": 0.1},
  p(r"\(\mathrm{C_4H_{10} + \frac{13}{2}O_2 \longrightarrow 4CO_2 + 5H_2O}\)",
    r"\(\Delta_r G^\circ = 4\Delta G^\circ_f(\mathrm{CO_2}) + 5\Delta G^\circ_f(\mathrm{H_2O}) - \Delta G^\circ_f(\mathrm{C_4H_{10}})\)",
    r"\(-26 \times F \times E^\circ_{cell} = [4 \times (-394) + 5 \times (-237) - (-18)] \times 10^3\)",
    r"\(\therefore E^\circ_{cell} = \frac{2743 \times 10^3}{26F} = 105.5 \times \frac{10^3}{F}\)"))

q(15, "Coordination Compounds",
  p(r"The sum of the spin only magnetic moment values (in B.M.) of \(\mathrm{[Mn(Br)_6]^{3-}}\) and \(\mathrm{[Mn(CN)_6]^{3-}}\) is ______."),
  [],
  {"value": 7.65, "tolerance": 0.15},
  p(r"\(\mathrm{[Mn(CN)_6]^{3-}}\): \(\mathrm{Mn^{3+}}\) (3d<sup>4</sup>) with CN is a strong field ligand, \(t_{2g}^{2,1,1}\) \(e_g^{0,0}\), so \(\mu = 2.83\)",
    r"\(\mathrm{[MnBr_6]^{3-}}\): \(\mathrm{Mn^{3+}}\) (3d<sup>4</sup>) with Br is a weak field ligand, \(t_{2g}^{1,1,1}\) \(e_g^{1,0}\), so \(\mu = 4.90\)"))

q(16, "Biomolecules",
  p(r"A linear octasaccharide (molar mass = 1024 g mol<sup>&minus;1</sup>) on complete hydrolysis produces three monosaccharides: ribose, 2-deoxyribose and glucose. The amount of 2-deoxyribose formed is 58.26 % (w/w) of the total amount of the monosaccharides produced in the hydrolyzed products. The number of ribose unit(s) present in one molecule of octasaccharide is ______.",
    r"<b>Use:</b> Molar mass (in g mol<sup>&minus;1</sup>): ribose = 150, 2-deoxyribose = 134, glucose = 180;",
    "Atomic mass (in amu): H = 1, O = 16"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Octasaccharide (molar mass = 1024) + 7 \(\mathrm{H_2O}\) \(\xrightarrow{\text{Hydrolysis}}\) products (mass of hydrolysed product = 1150)",
    r"Number of units of 2-deoxyribose in octasaccharide \(= \frac{1150 \times 0.5826}{134} = 5\) units",
    r"Total units of ribose and glucose = 3; according to the molar mass, the ribose units should be 2 and the glucose unit should be 1."))

paper.save()
