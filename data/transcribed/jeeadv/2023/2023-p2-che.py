"""JEE Advanced 2023 Paper 2, Chemistry (Q1 - Q17 as printed), from Resonance's questions-and-solutions PDF (answers from the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Chemical Bonding and Molecular Structure",
  p(r"The correct molecular orbital diagram for \(\mathrm{F_2}\) molecule in the ground state is"),
  opts(img(1, 22, (236, 560, 480, 840), "option A: molecular orbital diagram of F2 with 2sigma* left empty and the pi* level holding six electrons, 2sigma below the 1pi level", src="key"),
       img(1, 22, (660, 560, 906, 840), "option B: molecular orbital diagram of F2 with the 1pi* level holding two electrons and 2sigma* holding two", src="key"),
       img(1, 22, (236, 852, 480, 1132), "option C: molecular orbital diagram of F2 with 1pi above 2sigma, 1pi* filled with six electrons and 2sigma* empty", src="key"),
       img(1, 22, (660, 852, 906, 1132), "option D: molecular orbital diagram of F2 with 1pi above 2sigma, 1pi* holding four electrons and 2sigma* holding two", src="key")),
  ["C"],
  p(r"\(\sigma_{1s}^2 \lt \sigma^*_{1s}{}^2 \lt \sigma_{2s}^2 \lt \sigma^*_{2s}{}^2 \lt \sigma_{2p_z}^2 \lt \pi 2p_x^2 \equiv \pi 2p_y^2 \lt \pi^* 2p_x^2 = \pi^* 2p_y^2 \lt \sigma^*_{2p_z}\)"))

at(4)

q(2, "Surface Chemistry",
  p("Consider the following statements related to colloids.",
    "(I) Lyophobic colloids are <b>not</b> formed by simple mixing of dispersed phase and dispersion medium.",
    "(II) For emulsions, both the dispersed phase and the dispersion medium are liquid.",
    "(III) Micelles are produced by dissolving a surfactant in any solvent at any temperature.",
    "(IV) Tyndall effect can be observed from a colloidal solution with dispersed phase having the same refractive index as that of the dispersion medium.",
    "The option with the correct set of statements is"),
  opts("(I) and (II)", "(II) and (III)", "(III) and (IV)", "(II) and (IV)"),
  ["A"],
  p("Lyophobic solutions are prepared by special methods, not just by mixing of the dispersed phase and the dispersion medium.",
    "An emulsion is made from immiscible liquids.",
    "Micelle formation takes place only above a particular temperature, the Kraft temperature.",
    "If the dispersed phase and the dispersion medium have the same refractive index, there will be no scattering of light and no Tyndall effect will be observed."))

q(3, "Haloalkanes and Haloarenes",
  p(r"In the following reactions, <b>P</b>, <b>Q</b>, <b>R</b>, and <b>S</b> are the major products.",
    img(3, 23, (195, 765, 545, 1240), "four reaction sequences starting from 1-chloro-3-methylbutane: (i) Mg, dry ether, (ii) H2O gives P; (i) Mg, dry ether, (ii) CO2 dry ether, (iii) H3O+, (iv) NaOH gives Q; (i) Mg, dry ether, (ii) CH3CHO then H2O, (iii) CrO3 gives R; (i) ethanolic NaCN, (ii) H2/Ni, (iii) CHCl3/KOH heat, (iv) LiAlH4 then H2O gives S", src="key"),
    r"The correct statement about <b>P</b>, <b>Q</b>, <b>R</b>, and <b>S</b> is"),
  opts(r"<b>P</b> is a primary alcohol with four carbons.",
       r"<b>Q</b> undergoes Kolbe's electrolysis to give an eight-carbon product.",
       r"<b>R</b> has six carbons and it undergoes Cannizzaro reaction.",
       r"<b>S</b> is a primary amine with six carbons."),
  ["B"],
  p(img(3, 5, (95, 130, 1090, 1230), "reaction schemes: P is 2-methylpropane; Q is 3-methylbutanoic acid, whose sodium salt gives 2,5-dimethylhexane by Kolbe electrolysis; R is 4-methylpentan-2-one; S is the secondary amine N-methyl-3-methylbutylamine formed from the isocyanide by LiAlH4")))

at(6)

q(4, "Biomolecules",
  p(r"A disaccharide <b>X</b> cannot be oxidised by bromine water. The acid hydrolysis of <b>X</b> leads to a laevorotatory solution. The disaccharide <b>X</b> is"),
  opts(img(4, 24, (235, 235, 665, 388), "option A: a glucopyranose ring joined through an oxygen bridge between the two anomeric carbons to a fructofuranose ring (sucrose)", src="key"),
       img(4, 24, (230, 390, 680, 535), "option B: a fructofuranose ring joined by an oxygen bridge to a glucopyranose ring that has a free anomeric OH", src="key"),
       img(4, 24, (230, 540, 650, 690), "option C: two glucopyranose rings joined by an oxygen bridge, the right ring having a free anomeric OH", src="key"),
       img(4, 24, (230, 695, 650, 850), "option D: a glucopyranose ring joined by an oxygen bridge to a second pyranose ring that has a free anomeric OH", src="key")),
  ["A"],
  p(r"Disaccharide <b>X</b> is sucrose, which is a non-reducing sugar, and on acid hydrolysis it gives a solution of glucose and fructose, which is laevorotatory."))

at(7)

q(5, "Coordination Compounds",
  p(r"The complex(es), which can exhibit the type of isomerism shown by \(\mathrm{[Pt(NH_3)_2Br_2]}\), is(are)",
    r"[en = \(\mathrm{H_2NCH_2CH_2NH_2}\)]"),
  opts(r"\(\mathrm{[Pt(en)(SCN)_2]}\)", r"\(\mathrm{[Zn(NH_3)_2Cl_2]}\)", r"\(\mathrm{[Pt(NH_3)_2Cl_4]}\)", r"\(\mathrm{[Cr(en)_2(H_2O)(SO_4)]^+}\)"),
  ["C", "D"],
  p(r"\(\mathrm{[Pt(NH_3)_2Br_2]}\) exhibits cis-trans isomerism (geometrical isomerism).",
    r"\(\mathrm{[M(AA)_2ab]}\) (option D) and \(\mathrm{[Ma_2b_4]}\) (option C) can exhibit geometrical isomerism."),
  multi=True)

q(6, "The Solid State",
  p(r"Atoms of metals x, y, and z form face-centred cubic (fcc) unit cell of edge length \(\mathrm{L_x}\), body-centred cubic (bcc) unit cell of edge length \(\mathrm{L_y}\), and simple cubic unit cell of edge length \(\mathrm{L_z}\), respectively.",
    r"If \(r_z = \frac{\sqrt{3}}{2} r_y\); \(r_y = \frac{8}{\sqrt{3}} r_x\); \(M_z = \frac{3}{2} M_y\) and \(M_z = 3M_x\), then the correct statement(s) is(are)",
    r"[Given: \(M_x\), \(M_y\), and \(M_z\) are molar masses of metals x, y, and z, respectively. \(r_x\), \(r_y\), and \(r_z\) are atomic radii of metals x, y, and z, respectively.]"),
  opts("Packing efficiency of unit cell of x > Packing efficiency of unit cell of y > Packing efficiency of unit cell of z",
       r"\(\mathrm{L_y > L_z}\)", r"\(\mathrm{L_x > L_y}\)", "Density of x > Density of y"),
  ["A", "B", "D"],
  p("Packing efficiency:",
    r"FCC: \(\mathrm{PE} = \frac{4 \times \frac{4}{3}\pi r_x^3}{L_x^3} = \frac{4 \times \frac{4}{3}\pi r_x^3}{\left(\frac{4r_x}{\sqrt{2}}\right)^3}\)",
    r"BCC: \(\mathrm{PE} = \frac{2 \times \frac{4}{3}\pi r_y^3}{L_y^3} = \frac{2 \times \frac{4}{3}\pi r_y^3}{\left(\frac{4r_y}{\sqrt{3}}\right)^3}\)",
    r"SC: \(\mathrm{PE} = \frac{1 \times \frac{4}{3}\pi r_z^3}{L_z^3} = \frac{1 \times \frac{4}{3}\pi r_z^3}{(2r_z)^3}\)",
    r"\(\mathrm{PE}\) (FCC : BCC : SC) \(= \frac{4 \times (\sqrt{2})^3}{4^3} : \frac{2 \times (\sqrt{3})^3}{4^3} : \frac{1}{2^3}\)",
    r"\(= \frac{2\sqrt{2}}{16} : \frac{2 \times 3 \times \sqrt{3}}{16} : \frac{1}{8}\)",
    r"\(= 8\sqrt{2} : 6\sqrt{3} : 8 = 11.3 : 10.392 : 8\)",
    r"\(L_x = \frac{4r_x}{\sqrt{2}}\), \(L_y = \frac{4r_y}{\sqrt{3}}\), \(L_z = 2r_z\)",
    r"\(\frac{L_x}{L_y} = \frac{r_x}{r_y}\cdot\frac{\sqrt{3}}{\sqrt{2}} = \frac{\sqrt{3}}{8}\times\frac{\sqrt{3}}{\sqrt{2}} = \frac{3}{8\sqrt{2}}\), so \(L_x \lt L_y\)",
    r"\(\frac{L_y}{L_z} = \frac{4r_y}{\sqrt{3}\cdot 2r_z} = \frac{2}{\sqrt{3}}\times\frac{2}{\sqrt{3}} = \frac{4}{3}\), so \(L_y > L_z\)",
    r"\(d_x = \frac{4M_x}{N_A (L_x)^3}\), \(d_y = \frac{2M_y}{N_A (L_y)^3}\)",
    r"\(\frac{d_x}{d_y} = \frac{2M_x}{M_y}\left(\frac{L_y}{L_x}\right)^3 = 2 \times \frac{1}{2} \times \left(\frac{8\sqrt{2}}{3}\right)^3\), so \(d_x > d_y\)"),
  multi=True)

at(9)

q(7, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"In the following reactions, <b>P</b>, <b>Q</b>, <b>R</b>, and <b>S</b> are the major products.",
    img(7, 26, (195, 690, 760, 1190), "four reactions: 4-tert-butyl-ethylbenzene with (i) KOH/KMnO4 heat, (ii) H3O+ gives P; methyl 3-(chlorocarbonyl)benzoate with (i) NaOH, H2O, (ii) H3O+ gives Q; 3-cyanophenyl beta-ketoester with (i) H3O+ heat, (ii) H2CrO4 gives R; 2-(4-bromophenyl)-1,3-dioxolane with (i) Mg dry ether, (ii) CO2 then H3O+, (iii) ammoniacal AgNO3, H3O+ gives S", src="key"),
    r"The correct statement(s) about <b>P</b>, <b>Q</b>, <b>R</b>, and <b>S</b> is(are)"),
  opts(r"<b>P</b> and <b>Q</b> are monomers of polymers dacron and glyptal, respectively.",
       r"<b>P</b>, <b>Q</b>, and <b>R</b> are dicarboxylic acids.",
       r"Compounds <b>Q</b> and <b>R</b> are the same.",
       r"<b>R</b> does <b>not</b> undergo aldol condensation and <b>S</b> does <b>not</b> undergo Cannizzaro reaction."),
  ["C", "D"],
  p(img(7, 9, (95, 960, 1090, 1330), "P is 4-tert-butylbenzoic acid from KMnO4 oxidation of the ethyl side chain; Q is isophthalic acid (benzene-1,3-dicarboxylic acid) from hydrolysis of the ester and acid chloride"),
    img(7, 10, (95, 130, 1090, 480), "R is isophthalic acid from hydrolysis of the nitrile and decarboxylation of the beta-ketoacid followed by oxidation; S is terephthalic acid formed with ethylene glycol after the acetal is removed")),
  multi=True)

at(10)

q(8, "Redox Reactions",
  p(r"\(\mathrm{H_2S}\) (5 moles) reacts completely with acidified aqueous potassium permanganate solution. In this reaction, the number of moles of water produced is <b>x</b>, and the number of moles of electrons involved is <b>y</b>. The value of (<b>x</b> + <b>y</b>) is ____."),
  [], {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{2KMnO_4 + 3H_2SO_4 + 5H_2S \rightarrow K_2SO_4 + 2MnSO_4 + 8H_2O + 5S}\)",
    r"\(x = 8\)",
    r"\(y = 10\)"))

q(9, "Chemical Bonding and Molecular Structure",
  p(r"Among \(\mathrm{[I_3]^+}\), \(\mathrm{[SiO_4]^{4-}}\), \(\mathrm{SO_2Cl_2}\), \(\mathrm{XeF_2}\), \(\mathrm{SF_4}\), \(\mathrm{ClF_3}\), \(\mathrm{Ni(CO)_4}\), \(\mathrm{XeO_2F_2}\), \(\mathrm{[PtCl_4]^{2-}}\), \(\mathrm{XeF_4}\), and \(\mathrm{SOCl_2}\), the total number of species having \(sp^3\) hybridised central atom is ______."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(sp^3\) species: \(\mathrm{[I_3]^+}\), \(\mathrm{[SiO_4]^{4-}}\), \(\mathrm{SO_2Cl_2}\), \(\mathrm{[Ni(CO)_4]}\), \(\mathrm{SOCl_2}\)",
    img(9, 10, (170, 1010, 1090, 1300), "structures of the eleven species with lone pairs shown on the central atoms")))

at(11)

q(10, "Redox Reactions",
  p(r"Consider the following molecules: \(\mathrm{Br_3O_8}\), \(\mathrm{F_2O}\), \(\mathrm{H_2S_4O_6}\), \(\mathrm{H_2S_5O_6}\), and \(\mathrm{C_3O_2}\).",
    "Count the number of atoms existing in their zero oxidation state in each molecule. Their sum is ____."),
  [], {"value": 6, "tolerance": 0},
  p(img(10, 11, (95, 195, 700, 440), "structures: Br3O8 as O=Br(O)2-Br(O)2-Br(O)2=O type chain, F2O, the tetrathionate-type H2S4O6 with two middle sulphur atoms, H2S5O6 with three middle sulphur atoms, and O=C=C=C=O"),
    r"Atoms in zero oxidation state: \(\mathrm{H_2S_5O_6}\) has 3 sulphur atoms, \(\mathrm{H_2S_4O_6}\) has 2 sulphur atoms, and \(\mathrm{C_3O_2}\) has 1 carbon atom; the sum is 6."))

q(11, "Structure of Atom",
  p(r"For \(\mathrm{He^+}\), a transition takes place from the orbit of radius 105.8 pm to the orbit of radius 26.45 pm. The wavelength (in nm) of the emitted photon during the transition is ____.",
    r"[<b>Use:</b>",
    "Bohr radius, a = 52.9 pm",
    r"Rydberg constant, \(R_H = 2.2 \times 10^{-18}\) J",
    r"Planck's constant, h = \(6.6 \times 10^{-34}\) J s",
    r"Speed of light, c = \(3 \times 10^8\) m s<sup>&minus;1</sup>]"),
  [], {"value": 30, "tolerance": 0},
  p(r"\(\frac{1}{\lambda} = \frac{R_H Z^2}{hc}\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\frac{1}{\lambda} = \frac{2.2\times 10^{-18} \times Z^2}{6.6\times 10^{-34} \times 3\times 10^8}\left[\frac{1}{1^2} - \frac{1}{2^2}\right]\)",
    r"\(\Rightarrow \frac{1}{\lambda} = \frac{2.2\times 10^{-18} \times 4}{6.6 \times 3\times 10^{-26}} \times \frac{3}{4}\)",
    r"\(\lambda = \frac{6.6 \times 3\times 10^{-26}}{2.2 \times 3\times 10^{-18}} = 3 \times 10^{-8}\) m \(= 30 \times 10^{-9}\) m = 30 nm"))

q(12, "Solutions",
  p(r"50 mL of 0.2 molal urea solution (density = 1.012 g mL<sup>&minus;1</sup> at 300 K) is mixed with 250 mL of a solution containing 0.06 g of urea. Both the solutions were prepared in the same solvent. The osmotic pressure (in Torr) of the resulting solution at 300 K is ____.",
    r"[Use: Molar mass of urea = 60 g mol<sup>&minus;1</sup>; gas constant, R = 62 L Torr K<sup>&minus;1</sup> mol<sup>&minus;1</sup>; Assume, \(\Delta_{mix}H = 0\), \(\Delta_{mix}V = 0\)]"),
  [], {"value": 682, "tolerance": 0},
  p(r"Mass of solution = 50 mL \(\times\) 1.012 = 50.6 g = x g urea + (50.6 &minus; x) g \(\mathrm{H_2O}\)",
    r"Molality \(= 0.2 = \frac{x/60}{(50.6 - x)/1000}\), so x = 0.6 g urea = 0.01 mol urea",
    r"The other solution has 0.06 g urea = 0.001 mol urea",
    r"\(\pi_{resulting} = \frac{0.01 + 0.001}{0.3} \times 62 \times 300 = 682\) torr"))

at(12)

q(13, "Hydrocarbons",
  p(r"The reaction of 4-methyloct-1-ene (<b>P</b>, 2.52 g) with HBr in the presence of \(\mathrm{(C_6H_5CO)_2O_2}\) gives two isomeric bromides in a 9 : 1 ratio, with a combined yield of 50%. Of these, the entire amount of the primary alkyl bromide was reacted with an appropriate amount of diethylamine followed by treatment with aq. \(\mathrm{K_2CO_3}\) to give a non-ionic product <b>S</b> in 100% yield.",
    "The mass (in mg) of <b>S</b> obtained is ____.",
    r"[Use molar mass (in g mol<sup>&minus;1</sup>): H = 1, C = 12, N = 14, Br = 80]"),
  [], {"value": 1791, "tolerance": 0},
  p(r"4-Methyloct-1-ene \(\xrightarrow{\text{HBr / peroxide, 50\%}}\) 1-bromo-4-methyloctane + 2-bromo-4-methyloctane",
    r"Molar mass of 4-methyloct-1-ene = 126; moles \(= \frac{2.52}{126} = 0.02\) mol",
    r"At 50% yield: 0.01 mol of bromides in the ratio 9 : 1, so the primary bromide is 0.009 mol",
    r"1-Bromo-4-methyloctane \(\xrightarrow{\text{diethylamine, aq. } K_2CO_3}\) \(\mathrm{CH_3(CH_2)_3CH(CH_3)CH_2CH_2CH_2N(C_2H_5)_2}\) (<b>S</b>), \(\mathrm{C_{13}H_{29}N}\)",
    r"Molar mass of <b>S</b> = 199; mass of <b>S</b> in mg \(= 0.009 \times 199 = 1.791\) g = 1791 mg"),
  key="JEE (Advanced) 2023 final answer key",
  note="Resonance's printed answer is 129.6 mg; its own working gives 1791 mg, which is the official answer.")

at(13)

q(14, "Thermodynamics",
  p("The entropy versus temperature plot for phases \\(\\alpha\\) and \\(\\beta\\) at 1 bar pressure is given. \\(S_T\\) and \\(S_0\\) are entropies of the phases at temperatures T and 0 K, respectively.",
    img(14, 29, (355, 805, 830, 1070), "plot of S_T minus S_0 against temperature for phases alpha and beta, the beta curve above the alpha curve; at 600 K, marked by a dashed line, the beta curve is at 6 and the alpha curve at 5 J per mol per K", src="key"),
    r"The transition temperature for \(\alpha\) to \(\beta\) phase change is 600 K and \(C_{p,\beta} - C_{p,\alpha} = 1\) J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>. Assume \((C_{p,\beta} - C_{p,\alpha})\) is independent of temperature in the range of 200 to 700 K. \(C_{p,\alpha}\) and \(C_{p,\beta}\) are heat capacities of \(\alpha\) and \(\beta\) phases, respectively.",
    r"The value of entropy change, \(S_\beta - S_\alpha\) (in J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>), at 300 K is ____.",
    r"[Use: \(\ln 2 = 0.69\)",
    r"Given: \(S_\beta - S_\alpha = 0\) at 0 K]"),
  [], {"value": 0.31, "tolerance": 0.01},
  p(r"For \(\alpha\): \(S_{600,\alpha} - S_{300,\alpha} = \int_{300}^{600}\frac{C_{p,\alpha}\,dT}{T} = C_{p,\alpha}\ln\frac{600}{300}\)",
    r"For \(\beta\): \(S_{600,\beta} - S_{300,\beta} = \int_{300}^{600}\frac{C_{p,\beta}\,dT}{T} = C_{p,\beta}\ln\frac{600}{300}\)",
    r"\((S_{600,\beta} - S_{600,\alpha}) - (S_{300,\beta} - S_{300,\alpha}) = (C_{p,\beta} - C_{p,\alpha})\ln 2\)",
    r"\((6 - 5) - (S_{300,\beta} - S_{300,\alpha}) = 1 \times 0.693\)",
    r"\(S_{300,\beta} - S_{300,\alpha} = 1 - 0.693 = 0.307 \approx 0.31\)"),
  key="JEE (Advanced) 2023 final answer key (accepted range 0.30 to 0.32)",
  note="Resonance's answer: 0.30; the official key accepts 0.30 to 0.32.")

at(14)

q(15, "Thermodynamics",
  p("The entropy versus temperature plot for phases \\(\\alpha\\) and \\(\\beta\\) at 1 bar pressure is given. \\(S_T\\) and \\(S_0\\) are entropies of the phases at temperatures T and 0 K, respectively.",
    img(15, 30, (355, 262, 830, 535), "plot of S_T minus S_0 against temperature for phases alpha and beta, the beta curve above the alpha curve; at 600 K, marked by a dashed line, the beta curve is at 6 and the alpha curve at 5 J per mol per K", src="key"),
    r"The transition temperature for \(\alpha\) to \(\beta\) phase change is 600 K and \(C_{p,\beta} - C_{p,\alpha} = 1\) J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>. Assume \((C_{p,\beta} - C_{p,\alpha})\) is independent of temperature in the range of 200 to 700 K. \(C_{p,\alpha}\) and \(C_{p,\beta}\) are heat capacities of \(\alpha\) and \(\beta\) phases, respectively.",
    r"The value of enthalpy change, \(H_\beta - H_\alpha\) (in J mol<sup>&minus;1</sup>), at 300 K is ____."),
  [], {"value": 300, "tolerance": 0},
  p(r"\(\Delta H_{600} - \Delta H_{300} = (C_{p,\beta} - C_{p,\alpha})(600 - 300) = 300\)",
    r"At the transition temperature, \(T\Delta S_{600} = \Delta H_{600}\), so \(\Delta H_{600} = 600 \times 1 = 600\) J mol<sup>&minus;1</sup>",
    r"\(600 - \Delta H_{300} = 300\), so \(\Delta H_{300} = 300\) J mol<sup>&minus;1</sup>"))

q(16, "Amines",
  p(r"A trinitro compound, 1,3,5-tris-(4-nitrophenyl)benzene, on complete reaction with an excess of Sn/HCl gives a major product, which on treatment with an excess of \(\mathrm{NaNO_2}\)/HCl at 0 &deg;C provides <b>P</b> as the product. <b>P</b>, upon treatment with excess of \(\mathrm{H_2O}\) at room temperature, gives the product <b>Q</b>. Bromination of <b>Q</b> in aqueous medium furnishes the product <b>R</b>. The compound <b>P</b> upon treatment with an excess of phenol under basic conditions gives the product <b>S</b>.",
    r"The molar mass difference between compounds <b>Q</b> and <b>R</b> is 474 g mol<sup>&minus;1</sup> and between compounds <b>P</b> and <b>S</b> is 172.5 g mol<sup>&minus;1</sup>.",
    "The number of heteroatoms present in one molecule of <b>R</b> is ______.",
    "[Use: Molar mass (in g mol<sup>&minus;1</sup>): H = 1, C = 12, N = 14, O = 16, Br = 80, Cl = 35.5",
    "Atoms other than C and H are considered as heteroatoms]"),
  [], {"value": 9, "tolerance": 0},
  p(img(16, 15, (95, 250, 1000, 1290), "reaction scheme: the trinitro compound is reduced by Sn/HCl to the triamine, which gives the tris-diazonium chloride P with NaNO2/HCl; P gives the tris-phenol Q with water; Q with Br2/water gives R, the compound with two bromine atoms ortho to each OH group")))

at(16)

q(17, "Amines",
  p(r"A trinitro compound, 1,3,5-tris-(4-nitrophenyl)benzene, on complete reaction with an excess of Sn/HCl gives a major product, which on treatment with an excess of \(\mathrm{NaNO_2}\)/HCl at 0 &deg;C provides <b>P</b> as the product. <b>P</b>, upon treatment with excess of \(\mathrm{H_2O}\) at room temperature, gives the product <b>Q</b>. Bromination of <b>Q</b> in aqueous medium furnishes the product <b>R</b>. The compound <b>P</b> upon treatment with an excess of phenol under basic conditions gives the product <b>S</b>.",
    r"The molar mass difference between compounds <b>Q</b> and <b>R</b> is 474 g mol<sup>&minus;1</sup> and between compounds <b>P</b> and <b>S</b> is 172.5 g mol<sup>&minus;1</sup>.",
    "The total number of carbon atoms and heteroatoms present in one molecule of <b>S</b> is ______.",
    "[Use: Molar mass (in g mol<sup>&minus;1</sup>): H = 1, C = 12, N = 14, O = 16, Br = 80, Cl = 35.5",
    "Atoms other than C and H are considered as heteroatoms]"),
  [], {"value": 51, "tolerance": 0},
  p(img(17, 17, (170, 185, 1000, 620), "P, the tris-diazonium chloride, reacts with excess phenol in basic medium to give S, the tris-azo dye with a 4-hydroxyphenylazo group on each of the three phenyl rings")))

paper.save()
