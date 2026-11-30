"""JEE Advanced 2018 Paper 1, Chemistry (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "The p-Block Elements",
  p(r"The compound(s) which generate(s) \(\mathrm{N_2}\) gas upon thermal decomposition below \(300^\circ\mathrm{C}\) is (are)"),
  opts(r"\(\mathrm{NH_4NO_3}\)", r"\(\mathrm{(NH_4)_2Cr_2O_7}\)", r"\(\mathrm{Ba(N_3)_2}\)", r"\(\mathrm{Mg_3N_2}\)"),
  ["B", "C"],
  p(r"(A) \(\mathrm{NH_4NO_3}\) (decompose below \(300^\circ\mathrm{C}\) to produce \(\mathrm{N_2O}\) &amp; \(\mathrm{H_2O}\), but to produce \(\mathrm{N_2}\), it should be heated above \(300^\circ\mathrm{C}\)).",
    r"(B) \(\mathrm{(NH_4)_2Cr_2O_7} \xrightarrow{\Delta} \mathrm{N_2} + \mathrm{Cr_2O_3} + \mathrm{H_2O}\)",
    r"(C) \(\mathrm{Ba(N_3)_2} \xrightarrow{\Delta} \mathrm{Ba} + \mathrm{N_2}\)",
    r"(D) \(\mathrm{Mg_3N_2}\) (an ionic compound; will not decompose below \(300^\circ\mathrm{C}\))"),
  multi=True)

q(2, "Coordination Compounds",
  p(r"The correct statement(s) regarding the binary transition metal carbonyl compounds is (are)",
    "(Atomic numbers: Fe = 26, Ni = 28)"),
  opts(r"Total number of valence shell electrons at metal centre in \(\mathrm{Fe(CO)_5}\) or \(\mathrm{Ni(CO)_4}\) is 16",
       "These are predominantly low spin in nature",
       "Metal&ndash;carbon bond strengthens when the oxidation state of the metal is lowered",
       r"The carbonyl C&minus;O bond weakens when the oxidation state of the metal is increased"),
  ["B", "C"],
  p(r"\(\Rightarrow\) \(\mathrm{Fe(CO)_5}\): Total number of valence electrons is 18; low spin complex.",
    r"\(\Rightarrow\) \(\mathrm{Ni(CO)_4}\): Total number of valence electrons is 18; low spin complex.",
    r"\(\Rightarrow\) Metal-carbonyl bond strengthens when the oxidation state of metal is lowered.",
    r"\(\Rightarrow\) The carbonyl C&ndash;O bond is stronger in case of increased oxidation state of metal."),
  multi=True)

q(3, "The p-Block Elements",
  p("Based on the compounds of group 15 elements, the correct statement(s) is (are)"),
  opts(r"\(\mathrm{Bi_2O_5}\) is more basic than \(\mathrm{N_2O_5}\)",
       r"\(\mathrm{NF_3}\) is more covalent than \(\mathrm{BiF_3}\)",
       r"\(\mathrm{PH_3}\) boils at lower temperature than \(\mathrm{NH_3}\)",
       r"The N&ndash;N single bond is stronger than the P&ndash;P single bond"),
  ["A", "B", "C"],
  p(r"\(\Rightarrow\) \(\mathrm{Bi_2O_5}\) is more basic than \(\mathrm{N_2O_5}\)",
    r"\(\Rightarrow\) \(\mathrm{NF_3}\) is more covalent than \(\mathrm{BiF_3}\)",
    r"\(\Rightarrow\) \(\mathrm{NH_3}\) boiling point is higher than \(\mathrm{PH_3}\)",
    r"\(\Rightarrow\) P&ndash;P single bond is stronger than N&ndash;N single bond."),
  multi=True)

at(4)

q(4, "Haloalkanes and Haloarenes",
  p(r"In the following reaction sequence, the correct structure(s) of <b>X</b> is (are)",
    img(4, 4, (165, 258, 620, 372), "X reacts with 1) PBr3, Et2O; 2) NaI, Me2CO; 3) NaN3, HCONMe2 to give enantiomerically pure 3-methylcyclopentyl azide")),
  opts(img(4, 4, (200, 372, 385, 450), "Option A: 3-methylcyclopentanol structure"),
       img(4, 4, (415, 372, 600, 450), "Option B: 3-methylcyclopentanol structure"),
       img(4, 4, (640, 372, 815, 450), "Option C: 3-methylcyclopentanol structure"),
       img(4, 4, (850, 372, 1030, 450), "Option D: 3-methylcyclopentanol structure")),
  ["B"],
  p(img(4, 4, (165, 510, 980, 745), "Reaction scheme: alcohol with PBr3 (SN2) gives bromide, NaI/acetone (SN2) gives iodide, NaN3/DMF (SN2) gives the azide")),
  multi=True)

q(5, "Hydrocarbons",
  p("The reaction(s) leading to the formation of 1,3,5-trimethylbenzene is (are)"),
  opts(img(5, 4, (200, 822, 425, 892), "Acetone with conc. H2SO4, heat"),
       img(5, 4, (635, 835, 935, 892), "Propyne through heated iron tube at 873 K"),
       img(5, 4, (205, 895, 530, 1050), "1,3,5-triacetylbenzene with 1) Br2, NaOH 2) H3O+ 3) soda lime, heat"),
       img(5, 4, (635, 898, 960, 1012), "Benzene-1,3,5-tricarbaldehyde with Zn/Hg, HCl")),
  ["A", "B", "D"],
  p(img(5, 5, (165, 165, 900, 600), "Acetone, propyne and benzene-1,3,5-tricarbaldehyde each giving mesitylene")),
  multi=True)

at(5)

q(6, "Thermodynamics",
  p(r"A reversible cyclic process for an ideal gas is shown below. Here, P, V, and T are pressure, volume and temperature, respectively. The thermodynamic parameters q, w, H and U are heat, work, enthalpy and internal energy, respectively.",
    img(6, 5, (240, 700, 500, 880), "Volume versus temperature plot of a triangular cycle A(P1,V1,T1), C(P2,V1,T2), B(P2,V2,T1)"),
    "The correct option(s) is (are)"),
  opts(r"\(q_{AC} = \Delta U_{BC}\) and \(w_{AB} = P_2(V_2 - V_1)\)",
       r"\(W_{BC} = P_2(V_2 - V_1)\) and \(q_{BC} = \Delta H_{AC}\)",
       r"\(\Delta H_{CA} \lt \Delta U_{CA}\) and \(q_{AC} = \Delta U_{BC}\)",
       r"\(q_{BC} = \Delta H_{AC}\) and \(\Delta H_{CA} \gt \Delta U_{CA}\)"),
  ["B", "C"],
  p(r"AC \(\Rightarrow\) isochoric process",
    r"AB \(\Rightarrow\) isothermal process",
    r"BC \(\Rightarrow\) isobaric process",
    r"\(\Rightarrow q_{AC} = \Delta U_{AC} = nC_{v,m}(T_2 - T_1) = \Delta U_{BC}\)",
    r"\(\Rightarrow W_{AB} = -nRT_1 \ln\left(\frac{V_2}{V_1}\right)\)",
    r"\(\Rightarrow W_{BC} = -P_2(V_1 - V_2) = P_2(V_2 - V_1)\)",
    r"\(\Rightarrow q_{BC} = \Delta H_{BC} = nC_{P,m}(T_2 - T_1) = \Delta H_{AC}\)",
    r"\(\Rightarrow \Delta H_{CA} = nC_{P,m}(T_1 - T_2)\)",
    r"\(\Rightarrow \Delta U_{CA} = nC_{V,m}(T_1 - T_2)\)",
    r"\(\Delta H_{CA} \lt \Delta U_{CA}\) since both are negative (\(T_1 \lt T_2\))"),
  multi=True)

at(6)

q(7, "Chemical Bonding and Molecular Structure",
  p(r"Among the species given below, the total number of diamagnetic species is ____.",
    r"H atom, \(\mathrm{NO_2}\) monomer, \(\mathrm{O_2^-}\) (superoxide), dimeric sulphur in vapour phase,",
    r"\(\mathrm{Mn_3O_4}\), \(\mathrm{(NH_4)_2[FeCl_4]}\), \(\mathrm{(NH_4)_2[NiCl_4]}\), \(\mathrm{K_2MnO_4}\), \(\mathrm{K_2CrO_4}\)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Paramagnetic: \(\mathrm{Mn_3O_4}\), \(\mathrm{(NH_4)_2[FeCl_4]}\), \(\mathrm{(NH_4)_2[NiCl_4]}\), \(\mathrm{K_2MnO_4}\)",
    r"Diamagnetic: \(\mathrm{K_2CrO_4}\)"))

q(8, "Some Basic Concepts of Chemistry",
  p(r"The ammonia prepared by treating ammonium sulphate with calcium hydroxide is completely used by \(\mathrm{NiCl_2{\cdot}6H_2O}\) to form a stable coordination compound. Assume that both the reactions are 100% complete. If 1584 g of ammonium sulphate and 952 g of \(\mathrm{NiCl_2{\cdot}6H_2O}\) are used in the preparation, the combined weight (in grams) of gypsum and the nickel-ammonia coordination compound thus produced is ____.",
    r"(Atomic weights in g mol<sup>&minus;1</sup>: H = 1, N = 14, O = 16, S = 32, Cl = 35.5, Ca = 40, Ni = 59)"),
  [],
  {"value": 2992, "tolerance": 0},
  p(r"\(\mathrm{Ca(OH)_2 + (NH_4)_2SO_4 \longrightarrow 2NH_3 + CaSO_4{\cdot}2H_2O}\) (1584 g of \(\mathrm{(NH_4)_2SO_4}\)); the \(\mathrm{NH_3}\) with \(\mathrm{[Ni(H_2O)_6]Cl_2}\) gives the complex compound.",
    r"Number of moles of \(\mathrm{(NH_4)_2SO_4} = \frac{1584}{132} = 12\) moles",
    r"Moles of \(\mathrm{NH_3}\) released = 24 moles",
    r"Moles of \(\mathrm{NiCl_2{\cdot}6H_2O} = \frac{952}{238} = 4\) moles",
    r"Number of moles of gypsum (\(\mathrm{CaSO_4{\cdot}2H_2O}\)) formed = 12 moles",
    r"Mass of gypsum formed = \(12 \times 172 = 2064\)",
    r"Number of moles of complex formed \(\mathrm{[Ni(NH_3)_6]Cl_2} = \frac{24}{6} = 4\) moles",
    r"Mass of complex formed = \(4 \times 232 = 928\) g",
    r"Total mass = \(2064 + 928 = 2992\) g"))

q(9, "The Solid State",
  p(r"Consider an ionic solid <b>MX</b> with NaCl structure. Construct a new structure (<b>Z</b>) whose unit cell is constructed from the unit cell of <b>MX</b> following the sequential instructions given below. Neglect the charge balance.",
    r"(i) Remove all the anions (<b>X</b>) except the central one",
    r"(ii) Replace all the face centered cations (<b>M</b>) by anions (<b>X</b>)",
    r"(iii) Remove all the corner cations (M)",
    r"(iv) Replace the central anion (<b>X</b>) with cation (<b>M</b>)",
    r"The value of \(\left(\frac{\text{number of anions}}{\text{number of cations}}\right)\) in Z is ____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"As per given information cation form FCC lattice and anion occupy all the octahedral void. So the formula is MX.",
    r"Initially: \(\mathrm{M^+}\): 4 ions, \(\mathrm{X^-}\): 4 ions. After step I: 4 ions, 1 ion. After step II: 1 ion, 4 ions. After step III: 0 ion, 4 ions. After step IV: 1 ion, 3 ions.",
    r"So ratio of \(\frac{\text{No. of anion}}{\text{No. of cation}} = \frac{3}{1}\)"))

at(7)

q(10, "Electrochemistry",
  p(r"For the electrochemical cell,",
    r"\(\mathrm{Mg(s) \mid Mg^{2+}(aq, 1\ M) \parallel Cu^{2+}(aq, 1\ M) \mid Cu(s)}\)",
    r"the standard emf of the cell is 2.70 V at 300 K. When the concentration of \(\mathrm{Mg^{2+}}\) is changed to \(x\) M, the cell potential changes to 2.67 V at 300 K. The value of \(x\) is ____.",
    r"(given, \(\frac{F}{R} = 11500\ \mathrm{K\,V^{-1}}\), where F is the Faraday constant and R is the gas constant, \(\ln(10) = 2.30\))"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\mathrm{Mg \longrightarrow Mg^{2+} + 2e^-}\)",
    r"\(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu}\)",
    r"\(\mathrm{Mg + Cu^{2+} \longrightarrow Mg^{2+} + Cu}\)",
    r"\(E = 2.67 = 2.7 - \frac{RT}{nF}\ln\frac{x}{1}\)",
    r"\(0.03 = \frac{300}{2 \times 11500}\ln x\)",
    r"\(2.3 = \ln x\)",
    r"\(x = 10\)"))

q(11, "States of Matter",
  p(r"A closed tank has two compartments <b>A</b> and <b>B</b>, both filled with oxygen (assumed to be ideal gas). The partition separating the two compartments is fixed and is a perfect heat insulator (Figure 1). If the old partition is replaced by a new partition which can slide and conduct heat but does <b>NOT</b> allow the gas to leak across (Figure 2), the volume (in \(\mathrm{m^3}\)) of the compartment <b>A</b> after the system attains equilibrium is ____.",
    img(11, 7, (170, 995, 665, 1300), "Figure 1: compartment A (1 m3, 5 bar, 400 K) and compartment B (3 m3, 1 bar, 300 K) with a fixed insulating partition. Figure 2: the partition is movable and conducts heat")),
  [],
  {"value": 2.22, "tolerance": 0.01},
  p(r"Finally, \(P_A = P_B\), also \(T_A = T_B\)",
    r"So \(\frac{n_A}{n_B} = \frac{V_A}{V_B}\)",
    r"\(\frac{5/400R}{3/300R} = \frac{V_A}{V_B} \Rightarrow \frac{V_A}{V_B} = \frac{5}{4} \Rightarrow V_A = \frac{5}{9} \times 4 = \frac{20}{9} = 2.22\)"))

at(8)

q(12, "Solutions",
  p(r"Liquids <b>A</b> and <b>B</b> form ideal solution over the entire range of composition. At temperature T, equimolar binary solution of liquids <b>A</b> and <b>B</b> has vapour pressure 45 Torr. At the same temperature, a new solution of <b>A</b> and <b>B</b> having mole fractions \(x_A\) and \(x_B\), respectively, has vapour pressure of 22.5 Torr. The value of \(x_A / x_B\) in the new solution is ____.",
    "(given that the vapour pressure of pure liquid A is 20 Torr at temperature T)"),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(p_T = p^\circ_A x_A + p^\circ_B x_B\)",
    r"\(45 = 20(0.5) + p^\circ_B(0.5)\)",
    r"\(p^\circ_B = 70\)",
    r"\(22.5 = 20x_A + 70(1 - x_A)\)",
    r"\(50x_A = 47.5\)",
    r"\(x_A = \frac{4.75}{5} = 0.95\)",
    r"\(x_B = 0.05\)",
    r"\(\frac{x_A}{x_B} = 19\)"))

q(13, "Equilibrium",
  p(r"The solubility of a salt of weak acid (<b>AB</b>) at pH 3 is <b>Y</b>&times;10<sup>&minus;3</sup> mol L<sup>&minus;1</sup>. The value of Y is ____.",
    r"(Given that the value of solubility product of <b>AB</b> (\(K_{sp}\)) = \(2 \times 10^{-10}\) and the value of ionization constant of HB (\(K_a\)) = \(1 \times 10^{-8}\))"),
  [],
  {"value": 4.47, "tolerance": 0.01},
  p(r"Solubility: \(\mathrm{AB \rightleftharpoons A^+ + B^-}\) with concentrations \(x\), \(x\), \(x - y\).",
    r"\(2 \times 10^{-10} = x(x - y)\) &hellip;(1)",
    r"\(\mathrm{B^- + H^+ \rightleftharpoons HB}\) with concentrations \(x - y\), \(10^{-3}\), \(y\).",
    r"\(10^8 = \frac{y}{(x - y)10^{-3}}\)",
    r"\(\frac{y}{x - y} = 10^5\)",
    r"\(x - y = 10^{-5}y\) &hellip;(2)",
    r"From (1) &amp; (2): \(2 \times 10^{-10} = x^2 - 2 \times 10^{-5}\)",
    r"\(x^2 = 2 \times 10^{-5}\)",
    r"\(x = \sqrt{20} \times 10^{-3} = 4.47 \times 10^{-3}\)"))

at(9)

q(14, "Solutions",
  p(r"The plot given below shows P&ndash;T curves (where P is the pressure and T is the temperature) for two solvents X and Y and isomolal solutions of NaCl in these solvents. NaCl completely dissociates in both the solvents.",
    img(14, 9, (165, 210, 760, 600), "Pressure versus temperature curves: 1 solvent X (boils at 360 K at 760 mmHg), 2 NaCl in X (362 K), 3 solvent Y (367 K), 4 NaCl in Y (368 K)"),
    r"On addition of equal number of moles of a non-volatile solute <b>S</b> in equal amount (in kg) of these solvents, the elevation of boiling point of solvent <b>X</b> is three times that of solvent <b>Y</b>. Solute <b>S</b> is known to undergo dimerization in these solvents. If the degree of dimerization is 0.7 in solvent <b>Y</b>, the degree of dimerization in solvent <b>X</b> is ____."),
  [],
  {"value": 0.05, "tolerance": 0.01},
  p(r"\(2 = 2(K_b)_x m\)",
    r"\(1 = 2(K_b)_y m\)",
    r"\(\frac{(K_b)_x}{(K_b)_y} = 2\)",
    r"\(\Delta(T_b)_x = \left(1 - \frac{\beta}{2}\right)(K_b)_x m\) &hellip;(1)",
    r"\(\Delta(T_b)_y = \left(1 - \frac{0.7}{2}\right)(K_b)_y m\) &hellip;(2)",
    r"On taking the ratio of eq. no. (1) &amp; (2)",
    r"\(\Rightarrow 3 = \frac{1 - \frac{\beta}{2}}{0.65} \times 2\)",
    r"\(1 - \frac{\beta}{2} = 1.5 \times 0.65\)",
    r"\(\beta = 0.05\)"))

at(10)

PARA_X = (r"<b>PARAGRAPH &ldquo;X&rdquo;</b>",
          r"Treatment of benzene with CO/HCl in the presence of anhydrous \(\mathrm{AlCl_3}\)/CuCl followed by reaction with \(\mathrm{Ac_2O}\)/NaOAc gives compound <b>X</b> as the major product. Compound <b>X</b> upon reaction with \(\mathrm{Br_2/Na_2CO_3}\), followed by heating at 473 K with moist KOH furnishes <b>Y</b> as the major product. Reaction of <b>X</b> with \(\mathrm{H_2}\)/Pd-C, followed by \(\mathrm{H_3PO_4}\) treatment gives <b>Z</b> as the major product.",
          r"<i>(There are two questions based on PARAGRAPH &ldquo;X&rdquo;, the question given below is one of them)</i>")

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p(*PARA_X, "The compound <b>Y</b> is"),
  opts(img(15, 10, (203, 380, 400, 458), "Option A: styryl acyl bromide, PhCH=CH-COBr"),
       img(15, 10, (490, 345, 650, 455), "Option B: 3-hydroxy-2-bromo-3-phenylpropanoic acid"),
       img(15, 10, (203, 478, 312, 555), "Option C: phenylacetylene"),
       img(15, 10, (493, 458, 670, 552), "Option D: 2,3-dibromo-3-phenylpropanoyl bromide")),
  ["C"],
  p(img(15, 10, (190, 575, 1090, 950), "Benzene to benzaldehyde (CO/HCl, AlCl3/CuCl), to cinnamic acid X (Ac2O, CH3COONa), to the bromohydrin acid (Br2/Na2CO3), to phenylacetylene (moist KOH, 473 K)")))

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(*PARA_X, "The compound <b>Z</b> is"),
  opts(img(16, 10, (205, 1205, 320, 1292), "Option A: 1-indanone"),
       img(16, 10, (420, 1200, 535, 1292), "Option B: 1-indenone"),
       img(16, 10, (637, 1180, 750, 1292), "Option C: 3-hydroxy-1-indanone"),
       img(16, 10, (860, 1220, 965, 1292), "Option D: indane")),
  ["A"],
  p(img(16, 11, (165, 117, 970, 400), "Benzaldehyde to cinnamic acid (CH3COONa, (CH3CO)2O), to 3-phenylpropanoic acid (H2/Pd), to 1-indanone (H3PO4, heat)")))

at(11)

def para_a(no, page, box):
    return (r"<b>PARAGRAPH &ldquo;A&rdquo;</b>",
            r"An organic acid <b>P</b> (\(\mathrm{C_{11}H_{12}O_2}\)) can easily be oxidized to a dibasic acid which reacts with ethyleneglycol to produce a polymer dacron. Upon ozonolysis, <b>P</b> gives an aliphatic ketone as one of the products. <b>P</b> undergoes the following reaction sequences to furnish <b>R</b> <i>via</i> <b>Q</b>. The compound <b>P</b> also undergoes another set of reactions to produce <b>S</b>.",
            img(no, page, box, "Reaction sequences: P with 1) H2/Pd-C 2) NH3/heat 3) Br2/NaOH 4) CHCl3, KOH, heat 5) H2/Pd-C gives S; P with 1) H2/Pd-C 2) SOCl2 3) MeMgBr, CdCl2 4) NaBH4 gives Q; Q with 1) HCl 2) Mg/Et2O 3) CO2 (dry ice) 4) H3O+ gives R"),
            r"<i>(There are two questions based on PARAGRAPH &ldquo;A&rdquo;, the question given below is one of them)</i>")


q(17, "Aldehydes, Ketones and Carboxylic Acids",
  p(*para_a(17, 11, (170, 553, 830, 700)), "The compound <b>R</b> is"),
  opts(img(17, 11, (203, 818, 445, 930), "Option A: 2-[4-(2-methylpropyl)phenyl]propanoic acid"),
       img(17, 11, (633, 812, 790, 930), "Option B: ortho-substituted phenylpropanoic acid with isobutyl group"),
       img(17, 11, (203, 933, 420, 1060), "Option C: para-substituted with sec-butyl group"),
       img(17, 11, (637, 932, 800, 1060), "Option D: ortho isomer of ibuprofen")),
  ["A"],
  p(img(17, 11, (170, 1085, 1090, 1345), "P is converted via Q (secondary alcohol) to R, the carboxylic acid")))

q(18, "Amines",
  p(*para_a(18, 12, (170, 262, 830, 388)), "The compound <b>S</b> is"),
  opts(img(18, 12, (203, 460, 300, 625), "Option A: 4-(sec-butyl)benzylamine"),
       img(18, 12, (490, 458, 590, 618), "Option B: N-methyl-4-isobutylaniline"),
       img(18, 12, (210, 618, 395, 750), "Option C: 2-(sec-butyl)benzylamine"),
       img(18, 12, (493, 622, 640, 750), "Option D: N-methyl-2-isobutylaniline")),
  ["B"],
  p(img(18, 12, (165, 765, 880, 1245), "P to the acid, amide, amine (Hoffmann bromamide), isocyanide (carbylamine), N-methylamine S")))

paper.save()
