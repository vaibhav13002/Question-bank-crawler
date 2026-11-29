"""26 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-26-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Structure of Atom",
  p("The number of radial and angular nodes in 4d orbital are, respectively"),
  opts("1 and 2", "3 and 2", "1 and 0", "2 and 1"),
  ["A"],
  p("4d orbital", r"Angular nodes = \(\ell\) = 2", r"Radial nodes = \((n - \ell - 1) = 4 - 2 - 1 = 1\)"))

q(2, "Biomolecules",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>.",
    "<strong>List I (Enzyme)</strong>", "A. Invertase", "B. Zymase", "C. Diastase", "D. Maltase",
    "<strong>List II (Conversion of)</strong>", "I. Starch into maltose", "II. Maltose into glucose",
    "III. Glucose into ethanol", "IV. Cane sugar into glucose",
    "Choose the most appropriate answer from the options given below:"),
  opts("A-III, B-IV, C-II, D-I", "A-III, B-II, C-I, D-IV", "A-IV, B-III, C-I, D-II", "A-IV, B-II, C-III, D-I"),
  ["C"],
  None)

q(3, "Classification of Elements and Periodicity in Properties",
  p("Which of the following elements is considered as a metalloid?"),
  opts("Sc", "Pb", "Bi", "Te"),
  ["D"],
  p(r"16th group: O, S are non-metals; Se, Te are metalloids; Po is a metal."))

at(3)

q(4, "General Principles and Processes of Isolation of Elements",
  p("The role of depressants in 'Froth Floation method' is to"),
  opts("selectively prevent one component of the ore from coming to the froth.",
       "reduce the consumption of oil for froth formation.",
       "stabilize the froth.",
       "enhance non-wettability of the mineral particles."),
  ["A"],
  p("In the froth floatation process, the role of the depressants is to separate two sulphide ores by selectively preventing one ore from forming froth.",
    r"For example, to separate two sulphide ores, PbS and ZnS, NaCN is utilised. NaCN forms a combination with zinc on the surface of zinc sulphide, \(\mathrm{Na_2[Zn(CN)_4]}\), preventing ZnS from foaming selectively.",
    r"\(\mathrm{4NaCN + ZnS \Rightarrow Na_2[Zn(CN)_4] + Na_2S}\)"))

q(5, "Hydrogen",
  p("Boiling of hard water is helpful in removing the temporary hardness by converting calcium hydrogen carbonate and magnesium hydrogen carbonate to"),
  opts(r"\(\mathrm{CaCO_3}\) and \(\mathrm{Mg(OH)_2}\)", r"\(\mathrm{CaCO_3}\) and \(\mathrm{MgCO_3}\)",
       r"\(\mathrm{Ca(OH)_2}\) and \(\mathrm{MgCO_3}\)", r"\(\mathrm{Ca(OH)_2}\) and \(\mathrm{Mg(OH)_2}\)"),
  ["A"],
  p(r"\(\mathrm{Mg(HCO_3)_2 \xrightarrow{Boiling} Mg(OH)_2 + 2CO_2\uparrow}\)",
    r"\(\mathrm{Ca(HCO_3)_2 \xrightarrow{Boiling} CaCO_3\downarrow + H_2O + CO_2\uparrow}\)"))

q(6, "The s-Block Elements",
  p(r"s-block element which <strong>cannot</strong> be qualitatively confirmed by the flame test is"),
  opts("Li", "Na", "Rb", "Be"),
  ["D"],
  p("Flame colours: Li crimson red; Na yellow; K violet / lilac; Rb red violet; Cs blue; Be no colour; Mg no colour; Ca brick red; Sr crimson red; Ba apple green."))

at(4)

q(7, "Chemical Bonding and Molecular Structure",
  p("The oxide which contains an odd electron at the nitrogen atom is"),
  opts(r"\(\mathrm{N_2O}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{N_2O_3}\)", r"\(\mathrm{N_2O_5}\)"),
  ["B"],
  p("Total electrons in each species: " + r"\(\mathrm{NO_2}\) 23; \(\mathrm{N_2O}\) 22; \(\mathrm{N_2O_3}\) 38; \(\mathrm{N_2O_5}\) 54."))

q(8, "Redox Reactions",
  p("Which one of the following is an example of disproportionation reaction ?"),
  opts(r"\(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)",
       r"\(\mathrm{MnO_4^- + 4H^+ + 4e^- \rightarrow MnO_2 + 2H_2O}\)",
       r"\(\mathrm{10I^- + 2MnO_4^- + 16H^+ \rightarrow 2Mn^{2+} + 8H_2O + 5I_2}\)",
       r"\(\mathrm{8MnO_4^- + 3S_2O_3^{2-} + H_2O \rightarrow 8MnO_2 + 6SO_4^{2-} + 2OH^-}\)"),
  ["A"],
  p(r"\(\mathrm{\overset{+6}{Mn}O_4^{2-}}\) changes to \(\mathrm{\overset{+7}{Mn}O_4^-}\) and \(\mathrm{\overset{+4}{Mn}O_2}\):",
    r"\(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)"))

q(9, "The d- and f-Block Elements",
  p(r"The most common oxidation state of Lanthanoid elements is +3. Which of the following is likely to deviate easily from +3 oxidation state?"),
  opts("Ce (At. No. 58)", "La (At. No. 57)", "Lu (At. No. 71)", "Gd (At. No. 64)"),
  ["A"],
  p(r"In the lanthanoids, La(III) and Ln(III) compounds the formation of \(\mathrm{Ce^{IV}}\) is favoured by its noble gas configuration."))

at(5)

q(10, "Environmental Chemistry",
  p("The measured BOD values for four different water samples (A-D) are as follows: A = 3 ppm; B = 18 ppm; C = 21 ppm; D = 4 ppm. The water samples which can be called as highly polluted with organic wastes, are"),
  opts("A and B", "A and D", "B and C", "B and D"),
  ["C"],
  p(r"The sample with BOD value \(\lt\) 14 is considered polluted."),
  note="The solution says BOD below 14 is polluted, which is the wrong way round (it should be above 14); the answer, B and C, is unaffected.")

q(11, "Haloalkanes and Haloarenes",
  p("The correct order of nucleophilicity is"),
  opts(r"\(\mathrm{F^- > OH^-}\)", r"\(\mathrm{H_2\ddot{O} > OH^-}\)", r"\(\mathrm{R\ddot{O}H > RO^-}\)", r"\(\mathrm{NH_2^- > NH_3}\)"),
  ["D"],
  p("Stronger the base, greater the nucleophilicity."))

q(12, "Aldehydes, Ketones and Carboxylic Acids",
  p("Oxidation of toluene to benzaldehyde can be easily carried out with which of the following reagents?"),
  opts(r"\(\mathrm{CrO_3}\)/acetic acid, \(\mathrm{H_3O^+}\)", r"\(\mathrm{CrO_3}\)/acetic anhydride, \(\mathrm{H_3O^+}\)",
       r"\(\mathrm{KMnO_4}\)/HCl, \(\mathrm{H_3O^+}\)", r"CO/HCl, anhydrous \(\mathrm{AlCl_3}\)"),
  ["B"],
  p(r"<strong>Use of chromic oxide (\(\mathrm{CrO_3}\)):</strong> Toluene or substituted toluene is converted to benzylidene diacetate on treating with chromic oxide in acetic anhydride. The benzylidene diacetate can be hydrolysed to corresponding benzaldehyde with aqueous acid.",
    img(12, 6, (170, 260, 1070, 380), "toluene with CrO3 and acetic anhydride at 273-283 K gives benzylidene diacetate, C6H5CH(OCOCH3)2, which on heating with H3O+ gives benzaldehyde, C6H5CHO", level=215)))

at(6)

q(13, "Hydrocarbons",
  p(img(13, 6, (250, 480, 600, 562), "3,3-dimethylbut-1-ene, (CH3)3C-CH=CH2, treated with (i) Hg(OAc)2, H2O and (ii) NaBH4 to give ?", level=215),
    "The major product in the following reaction is"),
  opts(img(13, 6, (205, 595, 355, 690), "option A: skeletal structure of 3,3-dimethylbutan-2-ol, a tert-butyl group on a carbon that carries a methyl group and an OH group", level=215),
       img(13, 6, (205, 695, 370, 800), "option B: skeletal structure of 3,3-dimethylbutan-2-one, a tert-butyl group on a C=O carbon that carries a methyl group", level=215),
       img(13, 6, (205, 805, 345, 885), "option C: skeletal structure of a branched alcohol with OH on the left carbon, which carries two methyl groups, joined to a carbon with two methyl branches", level=215),
       img(13, 6, (200, 890, 390, 950), "option D: skeletal structure of 3,3-dimethylbutan-1-ol, a tert-butyl group on a CH2CH2OH chain", level=215)),
  ["A"],
  p("It is example of oximercuration-demercuration reaction which proceeds with markownikov addition of water without rearrangement."))

at(7)

q(14, "Hydrocarbons",
  p("Halogenation of which one of the following will yield m-substituted product with respect to methyl group as a major product?"),
  opts(img(14, 7, (205, 220, 350, 335), "option A: toluene with a CHO group on the ring at the meta position to CH3", level=215),
       img(14, 7, (205, 350, 360, 460), "option B: toluene with an NO2 group on the ring at the ortho position to CH3", level=215),
       img(14, 7, (600, 200, 750, 320), "option C: toluene with an OH group on the ring at the ortho position to CH3", level=215),
       img(14, 7, (600, 335, 750, 460), "option D: toluene with an NO2 group on the ring at the meta position to CH3", level=215)),
  ["C"],
  p(r"\(\mathrm{OH^-}\) is stronger o, p-directing and direct incoming group to meta position with respect to \(\mathrm{CH_3}\) group."))

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p("The reagent, from the following, which converts benzoic acid to benzaldehyde in one step is",
    img(15, 7, (260, 695, 530, 800), "benzoic acid, C6H5COOH, converted by an arrow to benzaldehyde, C6H5CHO", level=215)),
  opts(r"\(\mathrm{LiAlH_4}\)", r"\(\mathrm{KMnO_4}\)", "MnO", r"\(\mathrm{NaBH_4}\)"),
  ["C"],
  p("It is fact."))

at(8)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The final product 'A' in the following reaction sequence",
    r"\(\mathrm{CH_3CH_2COCH_3 \xrightarrow{HCN} ? \xrightarrow[Heat]{95\%\ H_2SO_4} A}\)",
    "is"),
  opts(r"\(\mathrm{CH_3-CH=C(CH_3)-COOH}\)", r"\(\mathrm{CH_3-CH=C(CH_3)-CN}\)",
       r"\(\mathrm{CH_3-CH_2-C(OH)(CH_3)-COOH}\)", r"\(\mathrm{CH_3-CH=C(CH_3)-CONH_2}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3CH_2COCH_3 + HCN \rightarrow CH_3CH_2C(CN)OHCH_3 \xrightarrow{95\%H_2SO_4} CH_3CH=C(CN)COOH}\)"),
  note="The solution's last product is printed as CH3CH=C(CN)COOH, a typo (the nitrile carbon is the C of the COOH and the C=C carries a methyl group); the key, option (1), is unaffected.")

q(17, "Amines",
  p("Which statement is NOT correct for p-toluenesulphonyl chloride?"),
  opts("It is known as Hinsberg's reagent.", "It is used to distinguish primary and secondary amines.",
       "On treatment with secondary amine, it leads to a product, that is soluble in alkali.",
       "It doesn't react with tertiary amines."),
  ["C"],
  p("Secondary amine gives product which is insoluble in KOH."))

at(9)

q(18, "Amines",
  p(img(18, 9, (260, 150, 880, 255), "nitrobenzene treated with Sn/HCl to give A, then NaNO2/HCl to give B, then beta-naphthol/NaOH to give C", level=215),
    "The final product 'C' in the following series of reactions is"),
  opts(img(18, 9, (205, 290, 500, 455), "option A: phenyl-N=N- attached to carbon 1 of naphthalene, with OH on carbon 3 of the same ring", level=215),
       img(18, 9, (205, 465, 430, 660), "option B: naphthalene with OH on carbon 6 and an N=N-phenyl group on carbon 1 of the other ring", level=215),
       img(18, 9, (205, 670, 500, 850), "option C: phenyl-N=N- attached to carbon 1 of naphthalene, with OH on the adjacent carbon 2", level=215),
       img(18, 9, (205, 870, 580, 1010), "option D: phenyl-N=N- attached to carbon 6 of naphthalene, with OH on carbon 1 of the other ring", level=215)),
  ["C"],
  p(img(18, 9, (170, 1060, 1000, 1220), "nitrobenzene reduced by Sn/HCl to aniline, diazotised by HNO2 at 0 degrees C to benzenediazonium chloride, which couples with beta-naphthol at carbon 1 to give 1-(phenylazo)-2-naphthol", level=215)))

at(10)

q(19, "Chemistry in Everyday Life",
  p("Which of the following is NOT an example of synthetic detergent?"),
  opts(r"\(\mathrm{CH_3-(CH_2)_{11}-C_6H_4-SO_3^-Na^+}\) (p-substituted benzene ring)",
       r"\(\mathrm{CH_3-(CH_2)_{16}-COO^-Na^+}\)",
       r"\(\mathrm{[CH_3-(CH_2)_{15}-N^+(CH_3)_3]\,Br^-}\)",
       r"\(\mathrm{CH_3(CH_2)_{16}COO(CH_2CH_2O)_nCH_2CH_2OH}\)"),
  ["B"],
  p("Sulphonates and quaternary ammonium salt of long chain fatty acids are used as synthetic detergent option (2) is just a hydrocarbon chain which is insoluble in water."),
  note="The solution calls option (2) a hydrocarbon chain; option B is actually sodium stearate, a soap. The key B is unaffected.")

q(20, "Biomolecules",
  p("Which one of the following is a water soluble vitamin, that is not excreted easily?"),
  opts(r"Vitamin \(\mathrm{B_2}\)", r"Vitamin \(\mathrm{B_1}\)", r"Vitamin \(\mathrm{B_6}\)", r"Vitamin \(\mathrm{B_{12}}\)"),
  ["D"],
  p(r"Water soluble vitamins are almost not stored in the body except vitamin \(\mathrm{B_{12}}\) (cyanocobalamine)."))

q(21, "Some Basic Concepts of Chemistry",
  p(r"CNG is an important transportation fuel. When 100 g CNG is mixed with 208 g oxygen in vehicles, it leads to the formation of \(\mathrm{CO_2}\) and \(\mathrm{H_2O}\) and produces large quantity of heat during this combustion .then the amount of carbon dioxide, produced in grams is ____. [nearest integer]",
    "[Assume CNG to be methane]"),
  [],
  {"value": 143, "tolerance": 0},
  p(r"\(\mathrm{CH_4 + 2O_2(g) \longrightarrow CO_2(g) + H_2O}\)",
    r"Moles: \(\mathrm{CH_4}\) = \(\frac{100}{16}\) = 6.25; \(\mathrm{O_2}\) = \(\frac{208}{32}\) = 6.5 (limiting reagent).",
    r"Moles of \(\mathrm{CO_2}\) = \(\frac{6.5}{2}\)",
    r"\(W_{\mathrm{CO_2}} = \frac{6.5}{2} \times 44 = 143\) g"))

at(11)

q(22, "The Solid State",
  p(r"In a solid AB, A atoms are in ccp arrangement and B atoms occupy all the octahedral sites. If two atoms from the opposite faces are removed, then the resultant stoichiometry of the compound is \(\mathrm{A_xB_y}\). The value of \(x\) is ____. [nearest integer]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"A = \(8(\text{corner})\frac{1}{8} + 4(\text{face centre})\frac{1}{2} = 1 + 2 = 3\)",
    "B = 4 (in all octahedral voids)",
    r"Formula = \(\mathrm{A_3B_4 = A_xB_y}\)", r"\(x = 3\)"))

q(23, "Chemical Bonding and Molecular Structure",
  p(r"Amongst \(\mathrm{SF_4}\), \(\mathrm{XeF_4}\), \(\mathrm{CF_4}\) and \(\mathrm{H_2O}\), the number of species with two lone pairs of electrons is ____."),
  [],
  {"value": 3, "tolerance": 0},
  p("Compounds:",
    img(23, 11, (240, 600, 600, 1050), "structures with lone pairs: (i) XeF4, square planar with two lone pairs on Xe above and below the plane; (ii) H2O, bent with two lone pairs on O; (iii) SF4, see-saw shape with one lone pair on S; (iv) CF4, tetrahedral with no lone pair", level=215)),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 2)",
  note="Resonance prints \"NTA answer is (3), Reso answer is (2)\". Its working shows two lone pairs on XeF4 and on H2O only (SF4 has one, CF4 none), which gives 2; NTA's key of 3 is used here.")

q(24, "Thermodynamics",
  p(r"A fish swimming in water body when taken out from the water body is covered with a film of water of weight 36 g. When it is subjected to cooking at 100 \(^\circ\)C, then the internal energy for vaporization in kJ \(\mathrm{mol^{-1}}\) is __________. [nearest integer]",
    r"[Assume steam to be an ideal gas. Given \(\Delta_{vap}H^\ominus\) for water at 373 K and 1 bar is 41.1 kJ \(\mathrm{mol^{-1}}\); R = 8.31 J \(\mathrm{K^{-1}mol^{-1}}\)]"),
  [],
  {"value": 38, "tolerance": 0},
  p("Weight of water on fish = 36 gram",
    r"\(\mathrm{H_2O(\ell) \xrightarrow[P = 1\ bar]{T = 100^\circ C} H_2O(g)}\); \(\Delta H_{vap}\) = 41.1 kJ \(\mathrm{mole^{-1}}\)",
    r"\(\frac{36}{18}\) = 2 mole",
    r"\(\Delta H = \Delta U + \Delta n_g RT\)",
    r"\((41.1) \times 2 = \Delta U + \left(\frac{2 \times 8.314}{1000}\right)373\)",
    r"\(\Delta U = 82.2 - 6.2 = 76\) kJ",
    r"so change in internal energy (in kJ/mol) = \(\frac{76}{2}\) = 38 kJ/mole"),
  note="The solution writes \"\\(\\Delta H = \\Delta U = \\Delta n_g RT\\)\" (a typo for \\(\\Delta H = \\Delta U + \\Delta n_g RT\\)) and uses R = 8.314 where the question gives 8.31; the answer is unaffected.")

q(25, "Solutions",
  p(r"The osmotic pressure exerted by a solution prepared by dissolving 2.0 g of protein of molar mass 60 kg \(\mathrm{mol^{-1}}\) in 200 mL of water at 27\(^\circ\)C is __________ Pa.[integer value]",
    r"(use R = 0.083 L bar \(\mathrm{mol^{-1}K^{-1}}\))"),
  [],
  {"value": 415, "tolerance": 0},
  p(r"\(\pi = CRT = \left[\frac{2 \times 10^3}{60 \times 10^3 \times 200}\right] \times 8.31 \times 300 = 0.415\) bar = 415 Pa"),
  )

at(12)

q(26, "Equilibrium",
  p(r"40% of HI undergoes decomposition to \(\mathrm{H_2}\) and \(\mathrm{I_2}\) at 300 K. \(\Delta G^\ominus\) for this decompostion reaction at one atmopsphere pressure is _____ J \(\mathrm{mol^{-1}}\).[nearest integer]",
    r"(Use R = 8.31 J \(\mathrm{K^{-1}mol^{-1}}\); log 2 = 0.3010, ln 10 = 2.3, log 3 = 0.477)"),
  [],
  {"value": 2735, "tolerance": 0},
  p(r"\(\mathrm{HI(g) \rightleftharpoons \frac{1}{2}H_2(g) + \frac{1}{2}I_2(g)}\)",
    "Initial mole: 1, 0, 0", "Mole at eq.: (1 - 0.4) = 0.6, 0.2, 0.2",
    r"\(K_P = \frac{(0.2)^{1/2} \times (0.2)^{1/2}}{(0.6)} = \frac{0.2}{0.6} = \frac{1}{3}\)",
    r"\(\Delta G^\circ = -2.3\,RT \log K_P = -2.3 \times 8.31 \times 300 \log \frac{1}{3} = 2.3 \times 8.31 \times 300 \log 3 = 2735.07\) J/mole"))

at(13)

q(27, "Electrochemistry",
  p(r"\(\mathrm{Cu(s) + Sn^{2+}\,(0.001M) \rightarrow Cu^{2+}\,(0.01M) + Sn(s)}\)",
    r"The Gibbs free energy change for the above reaction at 298 K is \(x \times 10^{-1}\) kJ \(\mathrm{mol^{-1}}\). The value of \(x\) is ____. [nearest integer]",
    r"[Given: \(E^\ominus_{Cu^{2+}/Cu} = 0.34\) V; \(E^\ominus_{Sn^{2+}/Sn} = -0.14\) V; F = 96500 C \(\mathrm{mol^{-1}}\)]"),
  [],
  {"value": 983, "tolerance": 0},
  p(r"\(E^\circ_{cell} = E^\circ_{Sn^{2+}|Sn} - E^\circ_{Cu^{2+}|Cu} = -0.14 - 0.34 = -0.48\)",
    r"\(E_{cell} = E^\circ_{cell} - \frac{0.059}{2}\log\frac{[Cu^{2+}]}{[Sn^{2+}]} = -0.48 - 0.0295\left[\log\frac{10^{-2}}{10^{-3}}\right] = -0.48 - 0.0295 = -0.5095\)",
    r"\(\Delta G = -nFE_{cell} = -2 \times 96500\,(-0.5095) = 98333.5\) J \(= 98.33\) kJ \(= 983.3 \times 10^{-1}\) kJ"))

q(28, "Chemical Kinetics",
  p(r"Catalyst A reduces the activation energy for a reaction by 10 kJ \(\mathrm{mol^{-1}}\) at 300 K. The ratio of rate constants, \(\frac{k_{T,\,Catalysed}}{k_{T,\,Uncatalysed}}\) is \(e^x\). The value of \(x\) is ___. [nearest integer]",
    r"[Assume that the pre-exponential factor is same in both the cases. Given R = 8.31 J \(\mathrm{K^{-1}mol^{-1}}\)]"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(K = Ae^{-E_a/RT}\)", r"\(K_{cat} = Ae^{-E_a'/RT}\)", r"\(K_{absence} = Ae^{-E_a/RT}\)",
    r"\(\frac{K_{catalyst}}{K_{absence}} = e^{(E_a - E_a')/RT} = e^{\frac{10 \times 1000}{8.314 \times 300}} = e^4\)"))

q(29, "Coordination Compounds",
  p(r"Reaction of \(\mathrm{[Co(H_2O)_6]^{2+}}\) with excess ammonia and in the presence of oxygen results into a diamagnetic product. Number of electrons present in \(\mathrm{t_{2g}}\)-orbitals of the product is ________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mathrm{[Co(H_2O)_6]^{3+} + NH_3(excess) \longrightarrow [Co(NH_3)_6]^{3+}(aq) + 6H_2O}\)",
    r"\(\mathrm{[Co(NH_3)_6]^{3+}}\): \(\mathrm{Co^{3+} = 3d^64s^0 \Rightarrow t_{2g}^{2,2,2},\ e_g^{0,0}}\)"),
  note="The solution starts from \\(\\mathrm{[Co(H_2O)_6]^{3+}}\\) where the question has \\(\\mathrm{[Co(H_2O)_6]^{2+}}\\) (oxygen oxidises Co(II) to Co(III)); the answer is unaffected.")

at(14)

q(30, "Some Basic Concepts of Chemistry",
  p(r"The moles of methane required to produce 81 g of water after complete combustion is ________ \(\times 10^{-2}\) mol. [nearest integer]"),
  [],
  {"value": 225, "tolerance": 0},
  p(r"\(\mathrm{CH_4(g) + 2O_2(g) \longrightarrow CO_2(g) + 2H_2O}\)",
    r"Moles of \(\mathrm{CH_4}\) = \(\frac{1}{2}\left[\frac{81}{18}\right]\) = 2.25 mol = 225 \(\times 10^{-2}\) mol."))

paper.save()
