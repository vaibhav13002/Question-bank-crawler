"""2 Sep 2020 Shift 2, Chemistry (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "General Principles and Processes of Isolation of Elements",
  p("Cast iron is used for the manufacture of :"),
  opts("wrought iron and steel", "wrought iron, pig iron and steel", "wrought iron and pig iron", "pig iron, scrap iron and steel"),
  ["A"],
  p("Cast iron is made from pig iron which is used for production of wrought iron &amp; steel."))

q(2, "Surface Chemistry",
  p("Amongst the following statements regarding adsorption, those that are valid are:",
    r"(a) \(\Delta H\) becomes less negative as adsorption proceeds.",
    "(b) On a given adsorbent, ammonia is adsorbed more than nitrogen gas.",
    "(c) On adsorption, the residual force acting along the surface of the adsorbent increases.",
    "(d) With increase in temperature, the equilibrium concentration of adsorbate increases."),
  opts("(b) and (c)", "(c) and (d)", "(a) and (b)", "(d) and (a)"),
  ["C"],
  p("(a) When gas is adsorbed on metal surface.",
    r"\(\Delta H\) become less negative with progress of reaction.",
    r"(b) Gas with greater value of critical temperature (\(T_C\)) is absorbed more. As \(T_C(\mathrm{NH_3}) &gt; T_C(\mathrm{N_2})\), so \(\mathrm{NH_3}\) is absorbed more than \(\mathrm{N_2}\)."))

q(3, "Solutions",
  p("The size of a raw mango shrinks to a much smaller size when kept in a concentrated salt solution. Which one of the following process can explain this ?"),
  opts("Dialysis", "Reverse osmosis", "Osmosis", "Diffusion"),
  ["C"],
  p("When mango is kept in concentrated salt solution, the solvent (water) flows from the mango to the concentrated solution; that is why the mango shrinks. This is called &ldquo;Osmosis&rdquo;."))

q(4, "Alcohols, Phenols and Ethers",
  p(r"An organic compound 'A' (\(\mathrm{C_9H_{10}O}\)) when treated with conc. HI undergoes cleavage to yield compound 'B' and 'C'. 'B' gives yellow precipitate with \(\mathrm{AgNO_3}\) where as 'C' tautomerizes to 'D'. 'D' gives positive iodoform test. 'A' could be:"),
  opts(img(4, 3, (205, 1075, 460, 1145), "benzene ring bearing O-CH2-CH=CH2 (allyl phenyl ether)", level=215),
       img(4, 3, (635, 1075, 890, 1145), "benzene ring bearing CH2-O-CH=CH2 (benzyl vinyl ether)", level=215),
       img(4, 3, (200, 1165, 450, 1240), "benzene ring bearing O-CH=CH-CH3 (propenyl phenyl ether)", level=215),
       img(4, 3, (633, 1165, 900, 1240), "4-methylphenyl vinyl ether: a benzene ring with CH3 at one end and O-CH=CH2 at the other", level=215)),
  ["B"],
  p(img(4, 4, (170, 135, 800, 340), "A, benzyl vinyl ether C6H5CH2-O-CH=CH2, with HI gives B, benzyl iodide C6H5CH2-I, and C, CH2=CH-OH, which tautomerises to D, CH3-CH=O; D with I2/OH- gives yellow precipitate of CHI3 and HCOO-", level=215)))

at(4)

q(5, "Structure of Atom",
  p(r"The number of subshells associated with \(n = 4\) and \(m = -2\) quantum numbers is:"),
  opts("16", "8", "4", "2"),
  ["D"],
  p(r"For \(n = 4\) possible values of \(\ell\) are 0, 1, 2, 3; only \(\ell = 2\) and \(\ell = 3\) can have \(m = -2\). So possible subshells are 2."))

q(6, "Alcohols, Phenols and Ethers",
  p(r"Two compounds A and B with same molecular formula (\(\mathrm{C_3H_6O}\)) undergo Grignard reaction with methylmagnesium bromide to give products C and D. Products C and D show following chemical tests.",
    "<table><tr><th>Test</th><th>C</th><th>D</th></tr>"
    "<tr><td>Ceric ammonium nitrate Test</td><td>Positive</td><td>Positive</td></tr>"
    "<tr><td>Lucas Test</td><td>Turbidity obtained after five minutes</td><td>Turbidity obtained immediately</td></tr>"
    "<tr><td>Iodoform Test</td><td>Positive</td><td>Negative</td></tr></table>",
    "C and D respectively are:"),
  opts(img(6, 4, (201, 805, 620, 905), "C is butan-2-ol, CH3-CH2-CH(OH)-CH3; D is 2-methylpropan-2-ol, (CH3)3C-OH", level=215),
       img(6, 4, (201, 905, 635, 1015), "C is butan-1-ol, CH3-CH2-CH2-CH2-OH; D is 2-methylpropan-2-ol, (CH3)3C-OH", level=215),
       img(6, 4, (201, 1015, 590, 1112), "C is 2-methylpropan-2-ol, (CH3)3C-OH; D is butan-2-ol, CH3-CH2-CH(OH)-CH3", level=215),
       img(6, 4, (201, 1112, 700, 1175), "C is butan-1-ol, CH3-CH2-CH2-CH2-OH; D is butan-2-ol, CH3-CH2-CH(OH)-CH3", level=215)),
  ["A"],
  p(img(6, 5, (300, 115, 740, 445), "C3H6O (one degree of unsaturation) is either propanal CH3CH2CHO (A) or acetone CH3COCH3 (B). Propanal with CH3MgBr gives butan-2-ol, CH3-CH2-CH(OH)-CH3 (C); acetone with CH3MgBr gives 2-methylpropan-2-ol, (CH3)3C-OH (D)", level=215),
    "Test results: iodoform test D negative, C positive; Lucas test D immediate, C after 5-10 min; ceric ammonium nitrate positive for both."))

at(5)

q(7, "Chemical Bonding and Molecular Structure",
  p("Match the type of interaction in column A with the distance dependence of their interaction energy in column B :",
    r"<table><tr><th>A</th><th>B</th></tr>"
    r"<tr><td>(i) ion &minus; ion</td><td>(a) \(\frac{1}{r}\)</td></tr>"
    r"<tr><td>(ii) Dipole &minus; dipole</td><td>(b) \(\frac{1}{r^2}\)</td></tr>"
    r"<tr><td>(iii) London dispersion</td><td>(c) \(\frac{1}{r^3}\)</td></tr>"
    r"<tr><td></td><td>(d) \(\frac{1}{r^6}\)</td></tr></table>"),
  opts("(i) &ndash; (a); (ii) &ndash; (b); (iii) &ndash; (c)", "(i) &ndash; (a); (ii) &ndash; (b); (iii) &ndash; (d)",
       "(i) &ndash; (b); (ii) &ndash; (d); (iii) &ndash; (c)", "(i) &ndash; (a); (ii) &ndash; (c); (iii) &ndash; (d)"),
  ["D"],
  p(r"(i) ion-ion interaction energy is inversely proportional to the distance between ions \(\left(\frac{1}{r}\right)\).",
    r"(ii) dipole-dipole interaction energy is inversely proportional to the third power of r \(\left(\frac{1}{r^3}\right)\).",
    r"(iii) The interaction energy of London force is inversely proportional to sixth power of distance between two interaction particles \(\left(\frac{1}{r^6}\right)\)."),
  key="Verified on review (Resonance: option (4); NTA's key as quoted by Resonance: option (2))",
  note="Ion-ion energy varies as 1/r, dipole-dipole (stationary dipoles) as 1/r³ and London dispersion as 1/r⁶, which is option (4), as in Resonance's working; 1/r² (NTA's quoted option (2)) is the ion-dipole dependence.")

at(6)

q(8, "Haloalkanes and Haloarenes",
  p(r"The major product obtained from \(\mathrm{E_2}\)-elimination of 3-bromo-2-fluoropentane is"),
  opts(img(8, 6, (200, 145, 520, 235), "CH3-CH2-C(Br)=CH-CH3", level=215),
       img(8, 6, (635, 145, 960, 235), "CH3CH2-CH(Br)-CH=CH2", level=215),
       img(8, 6, (200, 240, 550, 330), "CH3-CH=CH-CH(F)-CH3", level=215),
       img(8, 6, (635, 290, 870, 380), "CH3CH2CH=C(F)-CH3", level=215)),
  ["D"],
  p(img(8, 6, (170, 432, 580, 550), "3-bromo-2-fluoropentane with alcoholic KOH (E2): the more acidic hydrogen on the carbon bearing F is removed along with Br from the neighbouring carbon, giving CH3CH2CH=C(F)CH3", level=215)))

q(9, "Chemical Bonding and Molecular Structure",
  p(r"The molecular geometry of \(\mathrm{SF_6}\) is octahedral. What is the geometry of \(\mathrm{SF_4}\) (including lone pair(s) of electrons, if (any)?"),
  opts("Square planar", "Trigonal bipyramidal", "Tetrahedral", "Pyramidal"),
  ["B"],
  p(r"\(\mathrm{SF_4} \Rightarrow\) Steric No = 5, so hybridisation is \(sp^3d\).",
    img(9, 6, (170, 740, 280, 850), "SF4: sulfur at the centre with four F atoms and one lone pair, arranged as a trigonal bipyramid with the lone pair in an equatorial position", level=215),
    "Geometry is trigonal bipyramidal but shape is &ldquo;See Saw&rdquo;."))

q(10, "Chemical Kinetics",
  p(r"The results given in the below table were obtained during kinetic studies of the following reaction :",
    r"\(2A + B \to C + D\)",
    r"<table><tr><th>Experiment</th><th>\([A]/\mathrm{mol\,L^{-1}}\)</th><th>\([B]/\mathrm{mol\,L^{-1}}\)</th><th>Initial rate/\(\mathrm{mol\,L^{-1}\,min^{-1}}\)</th></tr>"
    r"<tr><td>I</td><td>0.1</td><td>0.1</td><td>\(6.00 \times 10^{-3}\)</td></tr>"
    r"<tr><td>II</td><td>0.1</td><td>0.2</td><td>\(2.40 \times 10^{-2}\)</td></tr>"
    r"<tr><td>III</td><td>0.2</td><td>0.1</td><td>\(1.20 \times 10^{-2}\)</td></tr>"
    r"<tr><td>IV</td><td>X</td><td>0.2</td><td>\(7.20 \times 10^{-2}\)</td></tr>"
    r"<tr><td>V</td><td>0.3</td><td>Y</td><td>\(2.88 \times 10^{-1}\)</td></tr></table>",
    "X and Y in the given table are respectively :"),
  opts("0.3, 0.4", "0.4, 0.3", "0.4, 0.4", "0.3, 0.3"),
  ["A"],
  p(r"Rate \(= k[A]^a[B]^b\)",
    r"from Exp (1) &amp; (2): \(b = 2\)",
    r"from Exp (1) &amp; (3): \(a = 1\)",
    r"from Exp (2) &amp; (4): \(3 = \left(\frac{x}{0.1}\right)^1\), so \(x = 0.3\)",
    r"from Exp (1) &amp; (5): \(48 = (3)^1\left(\frac{y}{0.1}\right)^2\), \((4)^2 = \left(\frac{y}{0.1}\right)^2\), so \(y = 0.4\)"))

at(7)

q(11, "Hydrocarbons",
  p("The major product of the following reaction is:",
    img(11, 7, (240, 300, 660, 420), "a phenol ring with OH at the top, CH3 at the upper left and NO2 at the lower right, treated with conc. HNO3 + conc. H2SO4", level=215)),
  opts(img(11, 7, (200, 420, 400, 545), "benzene ring with OH at the top, CH3 at the upper left, NO2 at the upper right and NO2 at the lower right", level=215),
       img(11, 7, (560, 430, 760, 555), "benzene ring with OH at the top, CH3 at the upper left, NO2 at the upper right and NO2 at the lower right", level=215),
       img(11, 7, (200, 555, 400, 705), "benzene ring with OH at the top, CH3 at the upper left, NO2 at the lower right and NO2 at the bottom", level=215),
       img(11, 7, (560, 590, 760, 710), "benzene ring with OH at the top, CH3 at the upper left, O2N at the lower left and NO2 at the lower right", level=215)),
  ["C"],
  p("This is an electrophilic substitution reaction which is determined by electronic effect of OH, \\(\\mathrm{CH_3}\\) and \\(\\mathrm{NO_2}\\).",
    img(11, 7, (170, 760, 630, 905), "the starting phenol with HNO3/H2SO4 gives the ring with OH at the top, CH3 at the upper left, NO2 at the lower right and a second NO2 at the bottom", level=215)))

q(12, "Coordination Compounds",
  p("The one that is not expected to show isomerism is:"),
  opts(r"\(\mathrm{[Ni(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Ni(NH_3)_4(H_2O)_2]^{2+}}\)", r"\(\mathrm{[Ni(en)_3]^{2+}}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_2]}\)"),
  ["A"],
  p(r"(1) \(\mathrm{[Ni(NH_3)_2Cl_2]}\): \(\mathrm{Ni^{2+}}\) is \(3d^84s^0\), \(sp^3\) hybridisation, tetrahedral, so \(\mathrm{[Ni(NH_3)_2Cl_2]}\) does not show isomerism.",
    r"(2) \(\mathrm{[Ni(NH_3)_4(H_2O)_2]^{2+}}\) shows geometrical isomerism.",
    r"(3) \(\mathrm{[Ni(en)_3]^{2+}}\) shows optical isomerism.",
    r"(4) \(\mathrm{[Pt(NH_3)_2Cl_2]}\) shows geometrical isomerism."))

q(13, "Chemical Bonding and Molecular Structure",
  p(r"The shape/structure of \(\mathrm{[XeF_5]^-}\) and \(\mathrm{XeO_3F_2}\), respectively are :"),
  opts("octahedral and square pyramidal", "trigonal bipyramidal and trigonal bipyramidal",
       "trigonal bipyramidal and pentagonal", "pentagonal planar and trigonal bipyramidal"),
  ["D"],
  p(r"(i) \(\mathrm{XeF_5^-}\): St. No. = (5 + 2) = 7, so hybridisation is \(sp^3d^3\) and structure is pentagonal planar.",
    r"(ii) \(\mathrm{XeO_3F_2}\): St. No. = 5, so hybridisation is \(sp^3d\) and structure is trigonal bipyramidal."))

at(8)

q(14, "Haloalkanes and Haloarenes",
  p("Consider the reaction sequence given below :",
    img(14, 8, (240, 302, 690, 470), "tert-butyl bromide with OH- in H2O gives tert-butyl alcohol and Br-, reaction (1), rate = k[t-BuBr]; tert-butyl bromide with OH- in C2H5OH gives 2-methylpropene (H2C=C(CH3)2) + HOH + Br-, reaction (2), rate = k[t-BuBr][OH-]", level=215),
    "Which of the following statements is true:"),
  opts("Changing the concentration of base will have no effect on reaction (1)",
       "Doubling the concentration of base will double the rate of both the reactions",
       "Changing the concentration of base will have no effect on reaction (2)",
       r"\(^{\ominus}\mathrm{OR}\) will have no effect on reaction (2)"),
  ["A"],
  p(r"First reaction is \(\mathrm{S_N1}\) in which rate does not depend on conc. of nucleophile. Second reaction is E2 reaction in which rate depends on conc. of base."))

q(15, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Arrange the following labelled hydrogens in decreasing order of acidity:",
    img(15, 8, (310, 765, 640, 915), "a tetralin-type ring system: an aromatic ring bearing NO2, an ethynyl group C&equiv;C-H (labelled a), a COOH group (hydrogen labelled b), an O-H (labelled c) and an O-H (labelled d) on the aromatic ring", level=215)),
  opts("b &gt; c &gt; d &gt; a", "c &gt; b &gt; a &gt; d", "b &gt; a &gt; c &gt; d", "c &gt; b &gt; d &gt; a"),
  ["A"],
  p(r"Acidic strength \(\propto\) Stability of conjugate base.",
    r"General order of acidic strength: \(\mathrm{R{-}COOH &gt; Ph{-}OH &gt; R{-}C{\equiv}CH}\).",
    r"'c' is more acidic due to \(-M\) effect of \(\mathrm{-NO_2}\)."))

q(16, "Chemistry in Everyday Life",
  p("If you spill a chemical toilet cleaning liquid on your hand, your first aid would be:"),
  opts("vinegar", "aqueous NaOH", r"aqueous \(\mathrm{NaHCO_3}\)", r"aqueous \(\mathrm{NH_3}\)"),
  ["C"],
  p(r"In toilet cleaning liquid the main constituent is HCl, which can cause skin burn so it should be treated with \(\mathrm{NaHCO_3}\) which can easily consume the acid."))

q(17, "Biomolecules",
  p("The correct observation in the following reaction is:",
    r"\[\text{Sucrose} \xrightarrow[\text{Cleavage (Hydrolysis)}]{\text{Glycosidic bond}} A + B \xrightarrow[\text{Reagent}]{\text{Seliwanoff}} \;?\]"),
  opts("Formation of blue colour", "Formation of violet colour", "Formation of red colour", "Gives no colour"),
  ["C"],
  p("Seliwanoff reagent &rarr; [Resorcinol + Conc. HCl]",
    "Use of Seliwanoff reagent is to distinguish aldoses and ketoses. Ketoses show red colour with Seliwanoff Reagent."))

at(9)

q(18, "Coordination Compounds",
  p(r"Simplified absorption spectra of three complexes ((i) and (ii) and (iii)) of \(\mathrm{M^{+n}}\) ion are provided below; their \(\lambda_{max}\) values are marked as A, B and C respectively. The correct match between the complexes and their \(\lambda_{max}\) values is:",
    img(18, 9, (400, 330, 780, 585), "absorption spectrum: absorption against wavelength (nm) with three peaks; peak A at the shortest wavelength, peak B at a longer wavelength and peak C, the tallest, at the longest wavelength, each with its lambda max marked", level=215),
    r"(i) \(\mathrm{[M(NCS)_6]^{(-6+n)}}\)", r"(ii) \(\mathrm{[MF_6]^{(-6+n)}}\)", r"(iii) \(\mathrm{[M(NH_3)_6]^{n+}}\)"),
  opts("A-(i), B-(ii), C-(iii)", "A-(ii), B-(iii), C-(i)", "A-(ii), B-(i), C-(iii)", "A-(iii), B-(i), C-(ii)"),
  ["D"],
  p(r"Stronger the ligand greater is splitting of d orbitals and smaller will be wave length of light absorbed.",
    r"The splitting power of ligands is \(\mathrm{NH_3 &gt; NCS^- &gt; F^-}\).",
    r"So order of wave length of light absorbed is \(\lambda_{\mathrm{NH_3}} \lt \lambda_{\mathrm{NCS^-}} \lt \lambda_{\mathrm{F^-}}\)."))

q(19, "The s-Block Elements",
  p("Two elements A and B have similar chemical properties. They don't form solid hydrogencarbonates, but react with nitrogen to form nitrides. A and B, respectively, are :"),
  opts("Li and Mg", "Na and Ca", "Na and Rb", "Cs and Ba"),
  ["A"],
  p(r"Li and Mg do not form solid bicarbonate. But react with \(\mathrm{N_2}\) to give nitrides.",
    r"\[\mathrm{6Li + N_2 \xrightarrow{\Delta} 2Li_3N}\]",
    r"\[\mathrm{3Mg + N_2 \xrightarrow{\Delta} Mg_3N_2}\]"))

q(20, "Classification of Elements and Periodicity in Properties",
  p(r"Three elements X, Y and Z are in the 3\(^{rd}\) period of the periodic table. The oxides of X, Y and Z, respectively, are basic, amphoteric and acidic. The correct order of the atomic numbers of X, Y and Z is:"),
  opts(r"\(X \lt Y \lt Z\)", r"\(Z \lt Y \lt X\)", r"\(X \lt Z \lt Y\)", r"\(Y \lt X \lt Z\)"),
  ["A"],
  p(r"On moving left to right in a period, acidic character of oxides increases.",
    r"3rd period element oxides: \(\mathrm{Na_2O}\), \(\mathrm{MgO}\) (basic); \(\mathrm{Al_2O_3}\) (amphoteric); \(\mathrm{SiO_2}\), \(\mathrm{P_2O_5}\), \(\mathrm{Cl_2O_7}\) (acidic).",
    "(i) Acidic character increases. (ii) Atomic number increases.",
    r"So X has minimum atomic number and Z has maximum atomic number. So correct order is \(X \lt Y \lt Z\)."))

at(10)

q(21, "Structure of Atom",
  p(r"The work function of sodium metal is \(4.41 \times 10^{-19}\) J. If photons of wavelength 300 nm are incident on the metal, the kinetic energy of the ejected electrons will be (\(h = 6.63 \times 10^{-34}\) Js; \(c = 3 \times 10^8\) m/s) _____ \(\times 10^{-21}\) J."),
  [],
  {"value": 222, "tolerance": 0},
  p(r"\(E = E_0 + (KE)_{max}\)",
    r"\(\frac{hc}{\lambda} = 4.41 \times 10^{-19} + KE\)",
    r"\(\frac{6.63 \times 10^{-34} \times 3 \times 10^8}{300 \times 10^{-9}} = 4.41 \times 10^{-19} + KE\)",
    r"So, \((KE)_{max} = 6.63 \times 10^{-19} - 4.41 \times 10^{-19} = 2.22 \times 10^{-19} = 222 \times 10^{-21}\) J"))

q(22, "Some Basic Concepts of Chemistry",
  p(r"The ratio of the mass percentages of 'C &amp; H' and 'C &amp; O' of a saturated acyclic organic compound 'X' are 4 : 1 and 3 : 4 respectively. Then, the moles of oxygen gas required for complete combustion of two moles of organic compound 'X' is _________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Mass ratio of C : H is 4 : 1 \(\Rightarrow\) 12 : 3 and C : O is 3 : 4 \(\Rightarrow\) 12 : 16.",
    "<table><tr><th></th><th>mass</th><th>mole</th><th>mole ratio</th></tr><tr><td>C</td><td>12</td><td>1</td><td>1</td></tr><tr><td>H</td><td>3</td><td>3</td><td>3</td></tr><tr><td>O</td><td>16</td><td>1</td><td>1</td></tr></table>",
    r"Empirical formula \(\Rightarrow \mathrm{CH_3O}\); as compound is saturated acyclic, the molecular formula is \(\mathrm{C_2H_6O_2}\).",
    r"\[\mathrm{C_2H_6O_2 + \tfrac{5}{2}O_2(g) \longrightarrow 2CO_2(g) + 3H_2O(g)}\]",
    "2 mole of the compound needs 5 mole of oxygen, so required moles of \\(\\mathrm{O_2}\\) is 5."))

at(11)

q(23, "Thermodynamics",
  p(r"The heat of combustion of ethanol into carbon dioxide and water is \(-327\) kcal at constant pressure. The heat evolved (in cal) at constant volume at 27\(^\circ\)C (if all gases behave ideally) is (\(R = 2\) cal mol\(^{-1}\) K\(^{-1}\)) _________."),
  [],
  {"value": -326400, "tolerance": 0},
  p(r"\(\mathrm{C_2H_5OH(\ell) + 3O_2(g) \longrightarrow 2CO_2(g) + 3H_2O(\ell)}\); \(\Delta H_C = -327\) kcal",
    r"\(\Delta H_C = \Delta U_C + \Delta n_g RT\)",
    r"\(-327 \times 10^3 = \Delta U_C + (-1) \times 2 \times 300\)",
    r"\(\Delta U_C = -326400\) cal",
    "So heat evolved at constant volume is \\(-326400\\) cal."),
  note="The source's working writes the reaction as C2H5OH + O2 -> 2O2 + 3H2O and uses Delta n_g = +1 (1 x 2 x 300). The reaction is C2H5OH + 3O2 -> 2CO2 + 3H2O, so Delta n_g = -1; the working is written with the corrected values and the answer, -326400, is the same as printed.")

q(24, "Redox Reactions",
  p(r"The oxidation states of transition metal atoms in \(\mathrm{K_2Cr_2O_7}\), \(\mathrm{KMnO_4}\) and \(\mathrm{K_2FeO_4}\), respectively, are x, y and z. The sum of x, y and z is _______."),
  [],
  {"value": 19, "tolerance": 0},
  p("<table><tr><th>Compound</th><th>Oxidation state of transition element</th></tr>"
    r"<tr><td>(i) \(\mathrm{K_2Cr_2O_7}\)</td><td>\(x = +6\)</td></tr>"
    r"<tr><td>(ii) \(\mathrm{KMnO_4}\)</td><td>\(y = +7\)</td></tr>"
    r"<tr><td>(iii) \(\mathrm{K_2FeO_4}\)</td><td>\(z = +6\)</td></tr></table>",
    r"So \((x + y + z) = 19\)"))

q(25, "Electrochemistry",
  p(r"For the disproportionation reaction \(\mathrm{2Cu^+(aq) \rightleftharpoons Cu(s) + Cu^{2+}(aq)}\) at 298 K, \(\ln K\) (where K is the equilibrium constant) is _________ \(\times 10^{-1}\).",
    r"Given : \(E^\circ_{\mathrm{Cu^{2+}/Cu^+}} = 0.16\) V, \(E^\circ_{\mathrm{Cu^+/Cu}} = 0.52\) V, \(\frac{RT}{F} = 0.025\)"),
  [],
  {"value": 144, "tolerance": 0},
  p(r"\(E^\circ_{cell} = E^\circ_{\mathrm{Cu^+/Cu}} - E^\circ_{\mathrm{Cu^{2+}/Cu^+}} = 0.52 - 0.16 = 0.36\) V",
    r"\(E^\circ_{cell} = \frac{RT}{nF}\ln K_{eq}\)",
    r"\(0.36 = \frac{0.025}{1}\ln K\)",
    r"\(\ln K = 14.4 = 144 \times 10^{-1}\)"))

paper.save()
