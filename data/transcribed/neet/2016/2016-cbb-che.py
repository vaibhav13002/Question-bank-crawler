"""NEET (UG) 2016 Phase 2 (24 Jul 2016), code BB, Chemistry (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cbb-che")
q, img, at = paper.q, paper.img, paper.at

OLD_S = "Syllabus: s-Block Elements (not in the NEET 2026 syllabus)"

at(3)

q(1, "Amines",
  p("A given nitrogen-containing aromatic compound A reacts with Sn/HCl, followed by \\(\\mathrm{HNO_2}\\) to give an unstable compound B. B, on treatment with phenol, forms a beautiful coloured compound C with the molecular formula \\(\\mathrm{C_{12}H_{10}N_2O}\\). The structure of compound A is :"),
  opts(img(1, 3, (200, 420, 400, 505), "benzene ring bearing CONH2"),
       img(1, 3, (632, 420, 820, 505), "benzene ring bearing CONH2"),
       img(1, 3, (200, 510, 400, 595), "benzene ring bearing NO2"),
       img(1, 3, (632, 510, 820, 595), "benzene ring bearing CN")),
  ["C"],
  p(img(1, 3, (170, 635, 860, 930), "nitrobenzene A is reduced by Sn/HCl to aniline, which with HNO2 gives benzenediazonium chloride B, which couples with phenol to give 4-hydroxyazobenzene C, C12H10N2O")))

q(2, "Haloalkanes and Haloarenes",
  p("Consider the reaction :", r"\(\mathrm{CH_3CH_2CH_2Br + NaCN \longrightarrow CH_3CH_2CH_2CN + NaBr}\)", "This reaction will be the fastest in :"),
  opts("water", "ethanol", "methanol", "N,N'-dimethylformamide (DMF)"),
  ["D"],
  p(img(2, 4, (190, 140, 326, 240), "structure of N,N-dimethylformamide, H-C(=O)-N(CH3)2, a polar aprotic solvent"),
    r"\(\mathrm{CH_3CH_2CH_2Br + NaCN \longrightarrow CH_3CH_2CH_2CN + NaBr}\)",
    r"This is a \(\mathrm{S_N2}\) Reaction for which polar aprotic medium is suitable for faster rate of reaction."))

at(4)

q(3, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The correct structure of the product A formed in the reaction:",
    img(3, 4, (165, 440, 500, 590), "cyclohex-2-enone reacting with H2 (gas, 1 atmosphere) over Pd/carbon in ethanol to give A"),
    "is :"),
  opts(img(3, 4, (200, 800, 285, 920), "cyclohex-2-en-1-ol cation with a positive charge on the ring double bond carbon"),
       img(3, 4, (415, 800, 485, 920), "cyclohex-2-en-1-ol"),
       img(3, 4, (632, 805, 700, 920), "cyclohexanone"),
       img(3, 4, (850, 800, 915, 920), "cyclohex-2-en-1-ol")),
  ["C"],
  p(img(3, 4, (170, 960, 430, 1070), "cyclohex-2-enone reduced by H2/Pd-C to cyclohexanone"),
    r"During hydrogenation of \(\alpha,\beta\) unsaturated carbonyl compound by Pd catalyst selective reduction of double bond is observed."))

at(5)

q(4, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which among the given molecules can exhibit tautomerism?",
    img(4, 5, (170, 220, 720, 340), "three bicyclic molecules: I a bridged bicycle with a ketone carbonyl at a bridgehead position, II a bicyclo[2.2.1] ketone carrying two phenyl groups on the carbon next to the carbonyl, III a bicyclo[2.2.1]heptan-2-one")),
  opts("Both II and III", "III only", "Both I and III", "Both I and II"),
  ["B"],
  p("Only III", r"\(\alpha\)-H at bridge head carbon never show tautomerism.",
    img(4, 5, (170, 530, 430, 610), "bicyclic ketone converting to its enol form")))

q(5, "Aldehydes, Ketones and Carboxylic Acids",
  p("The correct order of strengths of the carboxylic acids :",
    img(5, 5, (170, 725, 780, 840), "I cyclohexanecarboxylic acid; II tetrahydropyran-2-carboxylic acid with the ring oxygen next to the carbon bearing COOH; III tetrahydropyran-3-carboxylic acid with the ring oxygen one carbon further away")),
  opts("II > I > III", "I > II > III", "II > III > I", "III > II > I"),
  ["C"],
  p("(II > III > I)", r"Acidic strength \(\propto\) \(-I\), \(-M\) effect", r"\(-I\) effect depends upon distance so II has stronger \(-I\) effect than III."))

q(6, "Hydrocarbons",
  p("The compound that will react most readily with gaseous bromine has the formula :"),
  opts(r"\(\mathrm{C_2H_4}\)", r"\(\mathrm{C_3H_6}\)", r"\(\mathrm{C_2H_2}\)", r"\(\mathrm{C_4H_{10}}\)"),
  ["B"],
  p(r"Bromine naturally exist in liquid phase and in question bromine is given in gaseous phase.",
    r"\(\mathrm{Br_2(\ell) \xrightarrow{\Delta} Br_2(g)}\)",
    r"Reaction take place at high temperature so mechanism with \(\mathrm{Br_2(g)}\) should be free radical substitution which can take place in propene and butane.",
    "Rate of free radical substitution reaction depend upon stability of free radical",
    r"\(\mathrm{CH_3{-}CH{=}CH_2 \longrightarrow \dot{C}H_2{-}CH{=}CH_2}\) (stable by conjugation)",
    r"\(\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_3 \longrightarrow CH_3{-}\dot{C}H{-}CH_2{-}CH_3}\)",
    r"Propenyl free radical more stable so answer will be \(\mathrm{C_3H_6}\)."))

at(6)

q(7, "Chemical Bonding and Molecular Structure",
  p("Which one of the following compounds shows the presence of intramolecular hydrogen bond ?"),
  opts("Concentrated acetic acid", r"\(\mathrm{H_2O_2}\)", "HCN", "Cellulose"),
  ["D"],
  p("Cellulose is example of intramolecular H-bonding"))

q(8, "Electrochemistry",
  p(r"The molar conductivity of a 0.5 mol/ \(\mathrm{dm^3}\) solution of \(\mathrm{AgNO_3}\) with electrolytic conductivity of \(5.76 \times 10^{-3}\) S \(\mathrm{cm^{-1}}\) at 298 K is"),
  opts(r"28.8 S \(\mathrm{cm^2}\)/mol", r"2.88 S \(\mathrm{cm^2}\)/mol", r"11.52 S \(\mathrm{cm^2}\)/mol", r"0.086 S \(\mathrm{cm^2}\)/mol"),
  ["C"],
  p(r"\(\lambda^\circ_M = \frac{k \times 1000}{M} = \frac{5.76 \times 10^{-3} \times 1000}{0.5}\)",
    r"= 11.52 S \(\mathrm{cm^2\,mol^{-1}}\)."))

q(9, "Chemical Kinetics",
  p(r"The decomposition of phosphine (\(\mathrm{PH_3}\)) on tungsten at low pressure is a first-order reaction. It is because the"),
  opts("Rate of decomposition is very slow", "Rate is proportional to the surface coverage",
       "Rate is inversely proportional to the surface coverage", "Rate is independent of the surface coverage"),
  ["B"],
  p(r"\(\mathrm{PH_3 \xrightarrow{W} P + \frac{3}{2}H_2}\)", r"Rate = k[\(\mathrm{PH_3}\)].",
    r"It is dependent of surface coverage because at low pressure, surface area covered is proportional to partial pressure of \(\mathrm{PH_3}\) and it is first order w.r.t \(\mathrm{PH_3}\).",
    r"\(\theta = \frac{kP}{1 + kP}\)", r"\(\theta\) = fraction of surface area covered", "at low pressure", r"\(\theta = kP\)"))

at(7)

q(10, "Chemical Kinetics",
  p(r"The coagulation values in millimoles per litre of the electrolytes used for the coagulation of \(\mathrm{As_2S_3}\) are given below :",
    r"I. (NaCl) = 52, II. (\(\mathrm{BaCl_2}\)) = 0.69, III. (\(\mathrm{MgSO_4}\)) = 0.22",
    "The correct order of their coagulating power is"),
  opts("III > I > II", "I > II > III", "II > I > III", "III > II > I"),
  ["D"],
  p(r"Coagulation power \(\propto \frac{1}{\text{Coagulation value}}\)",
    "Higher the coagulation power, lower is coagulation values in millimoles per litre.",
    r"\(\mathrm{MgSO_4 > BaCl_2 > NaCl}\)."))

q(11, "Electrochemistry",
  p("During the electrolysis of molten sodium chloride, the time required to produce 0.10 mol of chlorine gas using a current of 3 amperes is"),
  opts("330 minutes", "55 minutes", "110 minutes", "220 minutes"),
  ["C"],
  p(r"At Cathode : \(\mathrm{2H_2O \xrightarrow{2e^-} H_2 + 2OH^-}\)",
    r"At anode : \(\mathrm{2Cl^- \xrightarrow{2e^-} Cl_2 + 2e^-}\)",
    r"\(\frac{w}{E} = \frac{It}{96500}\)",
    r"\(0.1 \times 2 = \frac{3 \times t(\text{sec})}{96500}\)",
    "t = 6433 sec", "t = 107.2 min", r"\(\simeq\) 110 min"))

at(8)

q(12, "Structure of Atom",
  p(r"How many electrons can fit in the orbital for which n = 3 and \(\ell\) = 1 ?"),
  opts("14", "2", "6", "10"),
  ["B"],
  p(r"n = 3, \(\ell\) = 1", "3p orbital can have only 2 electron."))

q(13, "Thermodynamics",
  p("For a sample of perfect gas when its pressure is changed isothermally from \\(p_i\\) to \\(p_f\\), the entropy change is given by"),
  opts(r"\(\Delta S = RT\ln\left(\frac{p_i}{p_f}\right)\)", r"\(\Delta S = nR\ln\left(\frac{p_f}{p_i}\right)\)",
       r"\(\Delta S = nR\ln\left(\frac{p_i}{p_f}\right)\)", r"\(\Delta S = nRT\ln\left(\frac{p_f}{p_i}\right)\)"),
  ["C"],
  p(r"\(\Delta S_{sys} = nR\,\ln\frac{P_1}{P_2} + nC_p\ln\frac{T_2}{T_1}\)",
    r"In isothermal process \(T_1 = T_2\)",
    r"\(\Delta S_{sys} = nR\,\ln\frac{P_i}{P_f}\)"))

at(9)

q(14, "Solutions",
  p("The van't Hoff factor (i) for a dilute aqueous solution of the strong electrolyte barium hydroxide is"),
  opts("3", "0", "1", "2"),
  ["A"],
  p(r"\(\mathrm{Ba(OH)_2 \longrightarrow Ba^{+2} + 2OH^-}\)", "i = 3."))

q(15, "Equilibrium",
  p(r"The percentage of pyridine (\(\mathrm{C_5H_5N}\)) that forms pyridinium ion (\(\mathrm{C_5H_5N^+H}\)) in a 0.10 M aqueous pyridine solution (\(K_b\) for \(\mathrm{C_5H_5N}\) = \(1.7 \times 10^{-9}\)) is"),
  opts("1.6 %", "0.0060 %", "0.013 %", "0.77 %"),
  ["C"],
  p(r"\(\mathrm{C_5H_5N + H_2O \rightleftharpoons C_5H_5N^+H + OH^-}\)",
    r"\(\alpha = \sqrt{\frac{K_b}{c}} = \sqrt{\frac{1.7 \times 10^{-9}}{0.1}} = \sqrt{1.7 \times 10^{-8}} = 1.3 \times 10^{-4}\)",
    r"\(\% \alpha = 1.3 \times 10^{-4} \times 100 = 1.3 \times 10^{-2} = 0.013\)"))

q(16, "Chemical Bonding and Molecular Structure",
  p(r"In calcium fluoride, having the fluorite structure, the coordination numbers for calcium ion (\(\mathrm{Ca^{2+}}\)) and fluoride ion (\(\mathrm{F^-}\)) are"),
  opts("4 and 8", "4 and 2", "6 and 6", "8 and 4"),
  ["D"],
  p(r"\(\mathrm{Ca^{2+}}\) is surrounded by 8 \(\mathrm{F^-}\)", r"\(\mathrm{F^-}\) is surrounded by 4 \(\mathrm{Ca^{+2}}\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

at(10)

q(17, "Electrochemistry",
  p(r"If the \(E^0_{cell}\) for a given reaction has a negative value, which of the following gives the correct relationships for the values of \(\Delta G^0\) and \(K_{eq}\) ?"),
  opts(r"\(\Delta G^0 < 0\); \(K_{eq} < 1\)", r"\(\Delta G^0 > 0\); \(K_{eq} < 1\)", r"\(\Delta G^0 > 0\); \(K_{eq} > 1\)", r"\(\Delta G^0 < 0\); \(K_{eq} > 1\)"),
  ["B"],
  p(r"\(E^\circ_{cell} < 0\), so it is a non spontaneous process",
    r"\(\Delta G^\circ = -nFE^\circ = +ve\), so \(\Delta G^\circ > 0\)",
    r"\(\Delta G^\circ = -2.303RT \log K\)", "So, K < 1"))

q(18, "Solutions",
  p("Which one of the following is incorrect for ideal solution ?"),
  opts(r"\(\Delta G_{mix} = 0\)", r"\(\Delta H_{mix} = 0\)", r"\(\Delta U_{mix} = 0\)",
       r"\(\Delta P = P_{obs} - P_{calculated\ by\ Raoult's\ law} = 0\)"),
  ["A"],
  p("For ideal solution inter molecular forces are identical so,",
    r"\(\Delta H^\circ_{mix} = 0,\ \Delta V_{mix} = 0,\ \Delta G_{mix} < 0\)", "So 1st option is incorrect."))

q(19, "Equilibrium",
  p(r"The solubility of AgCl(s) with solubility product \(1.6 \times 10^{-10}\) is in 0.1 M NaCl solution would be"),
  opts("Zero", r"\(1.26 \times 10^{-5}\) M", r"\(1.6 \times 10^{-9}\) M", r"\(1.6 \times 10^{-11}\) M"),
  ["C"],
  p(r"\(\mathrm{AgCl \rightleftharpoons Ag^+ + Cl^-}\)", r"Solubility S, with [\(\mathrm{Ag^+}\)] = S and [\(\mathrm{Cl^-}\)] = S + 0.1",
    r"\(K_{sp} = [\mathrm{Ag^+}][\mathrm{Cl^-}]\)",
    r"\(1.6 \times 10^{-10} = S \times (S + 0.1) = S \times 0.1\)",
    r"\(1.6 \times 10^{-9} = S\)"))

at(11)

q(20, "Some Basic Concepts of Chemistry",
  p(r"Suppose the elements X and Y combine to form two compounds \(\mathrm{XY_2}\) and \(\mathrm{X_3Y_2}\). When 0.1 mole of \(\mathrm{XY_2}\) weights 10 g and 0.05 mole of \(\mathrm{X_3Y_2}\) weights 9 g, the atomic weights of X and Y are"),
  opts("30, 20", "40, 30", "60, 40", "20, 30"),
  ["B"],
  p(r"For \(\mathrm{XY_2}\): \(n = \frac{w}{M}\)", r"\(0.1 = \frac{10}{X + 2Y}\)", r"\(X + 2Y = 100\) .......(1)",
    r"For \(\mathrm{X_3Y_2}\): \(n = \frac{w}{M}\)", r"\(0.05 = \frac{9}{3X + 2Y}\)", r"\(3X + 2Y = 180\) .......(2)",
    "From (1) and (2)", "2X = 80", "X = 40 and 2Y = 100 - 40 = 60", "Y = 30"))

q(21, "Electrochemistry",
  p(r"The number of electrons delivered at the cathode during electrolysis by a current of 1 ampere in 60 seconds is (charge on electron = \(1.60 \times 10^{-19}\) C)"),
  opts(r"\(7.48 \times 10^{23}\)", r"\(6 \times 10^{23}\)", r"\(6 \times 10^{20}\)", r"\(3.75 \times 10^{20}\)"),
  ["D"],
  p(r"\(\frac{W}{E} = \frac{1 \times 60}{96500} = \frac{6}{9650}\) = no. of mole \(\mathrm{e^-}\)",
    r"no. of \(\mathrm{e^-}\) = \(\frac{6}{9650} \times 6.02 \times 10^{23}\)",
    r"= \(3.75 \times 10^{20}\)"))

at(13)

q(22, "The p-Block Elements",
  p("Boric acid is an acid because its molecule"),
  opts("Combines with proton from water molecule", r"Contains replaceable \(\mathrm{H^+}\) ion", "Gives up a proton", r"Accepts \(\mathrm{OH^-}\) from water releasing proton"),
  ["D"],
  p(r"\(\mathrm{H_3BO_3 + H_2O \rightleftharpoons B(OH)_4^- + H^+}\)",
    r"\(\mathrm{H_3BO_3}\) is Lewis acid and accept \(\mathrm{OH^-}\) from \(\mathrm{H_2O}\) and releases \(\mathrm{H^+}\)."))

q(23, "The p-Block Elements",
  p(r"\(\mathrm{AlF_3}\) is soluble in HF only in presence of KF. It is due to the formation of"),
  opts(r"\(\mathrm{K[AlF_3H]}\)", r"\(\mathrm{K_3[AlF_3H_3]}\)", r"\(\mathrm{K_3[AlF_6]}\)", r"\(\mathrm{AlH_3}\)"),
  ["C"],
  p(r"\(\mathrm{AlF_3 + KF \xrightarrow{HF} K_3[AlF_6]}\)", r"(maximum C.N. of \(\mathrm{Al^{+3}}\) is six so it form \(\mathrm{AlF_6^{3-}}\))."))

q(24, "Electrochemistry",
  p("Zinc can be coated on iron to produce galvanized iron but the reverse is not possible. It is because"),
  opts("Zinc has higher negative electrode potential than iron", "Zinc is lighter than iron", "Zinc has lower melting point than iron", "Zinc has lower negative electrode potential than iron"),
  ["A"],
  p(r"\(E^\circ_{Zn^{+2}/Zn} = -0.76\) V", r"\(E^\circ_{Fe^{+2}/Fe} = -0.44\) V",
    "Zn has higher negative SRP (Standard reduction potential) so it work as anode and protect iron to make iron as cathode."))

at(14)

q(25, "Classification of Elements and Periodicity in Properties",
  p("The suspension of slaked lime in water is known as"),
  opts("Aqueous solution of slaked lime", "Limewater", "Quicklime", "Milk of lime"),
  ["D"],
  p("Suspension of slaked lime is called milk of lime."),
  note=OLD_S)

q(26, "Chemical Bonding and Molecular Structure",
  p(r"The hybridizations of atomic orbitals of nitrogen in \(\mathrm{NO_2^+}\), \(\mathrm{NO_3^-}\) and \(\mathrm{NH_4^+}\) respectively are"),
  opts(r"\(sp^2\), \(sp\) and \(sp^3\)", r"\(sp\), \(sp^3\) and \(sp^2\)", r"\(sp^2\), \(sp^3\) and \(sp\)", r"\(sp\), \(sp^2\) and \(sp^3\)"),
  ["D"],
  p(img(26, 14, (170, 965, 600, 1160), "Lewis structures of NO2+ (O=N=O, sp), NO3- (sp2) and NH4+ (tetrahedral, sp3)")))

at(15)

q(27, "The p-Block Elements",
  p("Which of the following fluoro-compounds is most likely to behave as a Lewis base ?"),
  opts(r"\(\mathrm{SiF_4}\)", r"\(\mathrm{BF_3}\)", r"\(\mathrm{PF_3}\)", r"\(\mathrm{CF_4}\)"),
  ["C"],
  p(r"Lewis base \(\rightarrow\) \(\ell\).p donar",
    img(27, 15, (170, 370, 300, 440), "PF3 with a lone pair on phosphorus")))

q(28, "Chemical Bonding and Molecular Structure",
  p("Which of the following pairs of ions is isoelectronic and isostructural ?"),
  opts(r"\(\mathrm{ClO_3^-}\), \(\mathrm{SO_3^{2-}}\)", r"\(\mathrm{CO_3^{2-}}\), \(\mathrm{NO_3^-}\)", r"\(\mathrm{ClO_3^-}\), \(\mathrm{CO_3^{2-}}\)", r"\(\mathrm{SO_3^{2-}}\), \(\mathrm{CO_3^{2-}}\)"),
  ["B"],
  p(r"iso electronic \(\rightarrow\) same valence electron.", r"Iso structural \(\rightarrow\) same structure",
    img(28, 15, (170, 760, 660, 950), "ClO3- and SO3 2- are both pyramidal but their valence electrons are not the same; CO3 2- and NO3- are both trigonal planar and isoelectronic")))

q(29, "Classification of Elements and Periodicity in Properties",
  p("In context with beryllium, which one of the following statements is incorrect ?"),
  opts("Its hydride is electron-deficient and polymeric.", "It is rendered passive by nitric acid", r"It forms \(\mathrm{Be_2C}\)", "Its salts rarely hydrolyze."),
  ["D"],
  p(r"\(\mathrm{(BeH_2)_n}\) beryllium hydride, it is electron deficient and polymer of \(\mathrm{BeH_2}\).",
    r"Be, A\(\ell\), Cr are having passive nature with \(\mathrm{HNO_3}\)",
    r"beryllium salts (\(\mathrm{BeCl_2}\)) is easily hydrolyse"),
  note=OLD_S)

at(16)

q(30, "The p-Block Elements",
  p("Hot concentrated sulphuric acid is a moderately strong oxidizing agent. Which of the following reactions does not show oxidizing behaviour ?"),
  opts(r"\(\mathrm{CaF_2 + H_2SO_4 \longrightarrow CaSO_4 + 2HF}\)", r"\(\mathrm{Cu + 2H_2SO_4 \longrightarrow CuSO_4 + SO_2 + 2H_2O}\)",
       r"\(\mathrm{2S + 2H_2SO_4 \longrightarrow 2SO_2 + 2H_2O}\)", r"\(\mathrm{C + 2H_2SO_4 \longrightarrow CO_2 + 2SO_2 + 2H_2O}\)"),
  ["A"],
  p("1st reaction is not a redox reaction as the oxidation number of elements remains unchanged."))

q(31, "Structure of Atom",
  p("Which of the following pairs of d-orbitals will have electron density along the axis ?"),
  opts(r"\(d_{xy}\), \(d_{x^2-y^2}\)", r"\(d_{z^2}\), \(d_{xz}\)", r"\(d_{xz}\), \(d_{yz}\)", r"\(d_{z^2}\), \(d_{x^2-y^2}\)"),
  ["D"],
  p(img(31, 16, (170, 805, 535, 1015), "shapes of the dz2 orbital, with lobes along the z axis and a ring in the xy plane, and the dx2-y2 orbital, with four lobes along the x and y axes")))

q(32, "Chemical Bonding and Molecular Structure",
  p(r"The correct geometry and hybridization for \(\mathrm{XeF_4}\) are -"),
  opts(r"square planar, \(sp^3d^2\)", r"Octahedral, \(sp^3d^2\)", r"trigonal bipyramidal, \(sp^3d\)", r"planar triangle, \(sp^3d^3\)"),
  ["B"],
  p(img(32, 17, (180, 130, 300, 300), "XeF4 with four fluorine atoms in a plane and one lone pair above and one below the xenon atom"),
    r"Geometry \(\rightarrow\) electron pair arrangement", r"space \(\rightarrow\) atomic arrangement",
    r"Geometry \(\rightarrow\) octahedral hybridization \(\rightarrow\) \(sp^3d^2\)"),
  note="Answer: Resonance's printed key (and its solution) gives (2) octahedral, taking 'geometry' as the electron-pair arrangement; (1) describes the molecular shape.")

at(17)

q(33, "Chemical Bonding and Molecular Structure",
  p("Among the following, which one is a wrong statement?"),
  opts(r"\(\mathrm{I_3^+}\) has bent geometry.", r"\(\mathrm{PH_5}\) and \(\mathrm{BiCl_5}\) do not exist.", r"p\(\pi\)-d\(\pi\) bonds are present in \(\mathrm{SO_2}\)", r"\(\mathrm{SeF_4}\) and \(\mathrm{CH_4}\) have same shape."),
  ["D"],
  p(img(33, 17, (170, 670, 680, 845), "I3+ is bent with sp3 hybridised iodine; SO2 has one p-pi p-pi and one p-pi d-pi bond; SeF4 is see saw shaped while CH4 is tetrahedral, so they do not have the same shape")))

q(34, "Coordination Compounds",
  p("The correct increasing order of trans-effect of the following species is"),
  opts(r"\(\mathrm{CN^-} > \mathrm{Br^-} > \mathrm{C_6H_5^-} > \mathrm{NH_3}\)", r"\(\mathrm{NH_3} > \mathrm{CN^-} > \mathrm{Br^-} > \mathrm{C_6H_5^-}\)",
       r"\(\mathrm{CN^-} > \mathrm{C_6H_5^-} > \mathrm{Br^-} > \mathrm{NH_3}\)", r"\(\mathrm{Br^-} > \mathrm{CN^-} > \mathrm{NH_3} > \mathrm{C_6H_5^-}\)"),
  ["C"],
  p("Trans effect : The intensity of trans effect depend on increase in rate of substitution of the trans ligand.",
    r"\(\mathrm{F^- \lt NH_3 \lt Cl^- \lt Br^- \lt Ph^- \lt CH_3^- \lt CN^-}\)"))

at(18)

q(35, "The d- and f-Block Elements",
  p("Which one of the following statements related to lanthanons is incorrect ?"),
  opts(r"Ce (+4) solutions are widely used as oxidizing agent in volumetric analysis.", "Europium shows +2 oxidation state.",
       "The basicity decreases as the ionic radius decreases from Pr to Lu", "All the lanthanous are much more reactive than aluminium"),
  ["A"],
  p(r"\(\mathrm{Ce^{+4}}\) is strong oxidising agent and easily convert into \(\mathrm{Ce^{+3}}\)",
    r"\(\mathrm{Eu^{+2}}\) exist and behave as reducing agent lanthanons are much more reactive than aluminum.",
    r"\(\mathrm{Ln(OH)_3}\) are basic in nature and as ionic radius decrease, basic nature decreases from Ce to Lu."),
  status="BONUS", alt=[["B"], ["C"], ["D"]],
  note="Resonance's printed answer and its answer key both give 'Bonus (Answer is all are correct)': every option is a true statement, so the question has no single correct answer. Recorded as answer A with B, C, D as accepted alternatives (bonus); decide whether to drop the question or keep it as a bonus.")

q(36, "Coordination Compounds",
  p("Jahn-Teller effect is not observed in high spin complexes of"),
  opts(r"\(d^9\)", r"\(d^7\)", r"\(d^8\)", r"\(d^4\)"),
  ["C"],
  p("Jahn teller effect : This is geometric distortion occur in unsymmetrical octahedral complexes for example high spin complexes of (high spin)",
    img(36, 18, (170, 925, 745, 1050), "high spin octahedral d-orbital occupancy for d4, d7, d8 and d9; d4, d7 and d9 are unsymmetrical while d8 is symmetrical")))

q(37, "Hydrocarbons",
  p("Which of the following can be used as the halide component for Friedel-Crafts reaction?"),
  opts("Isopropyl chloride", "Chlorobenzene", "Bromobenzene", "Chloroethene"),
  ["A"],
  p(img(37, 19, (170, 145, 530, 200), "chloroethene CH2=CH-Cl, chlorobenzene and bromobenzene"),
    "Not suitable for friedal-craft Reaction in Benzene. Isopropyl chlrodie is suitable.",
    img(37, 19, (170, 245, 610, 380), "isopropyl chloride reacts with benzene in the presence of AlCl3 to give isopropylbenzene (cumene)")))

at(19)

q(38, "Hydrocarbons",
  p("In which of the following molecules, all atoms are coplanar ?"),
  opts(img(38, 19, (245, 555, 415, 625), "bicyclohexyl, two cyclohexane rings joined by a single bond"),
       img(38, 19, (670, 500, 745, 670), "biphenyl, two benzene rings joined by a single bond"),
       img(38, 19, (240, 670, 310, 745), "cyclohexane"),
       img(38, 19, (670, 670, 820, 790), "2-methylbut-2-enedinitrile type alkene: (CH3)2C=C(CN)2")),
  ["B"],
  p(img(38, 19, (170, 785, 245, 955), "biphenyl"), "Biphenyl",
    r"All carbon atom is \(sp^2\) hybridised and its geometry is trigonal planar."))

q(39, "Biomolecules",
  p("Which one of the following structures represent nylon 6,6 polymer ?"),
  opts(img(39, 19, (200, 1075, 530, 1195), "repeating unit of nylon 6,6: C(=O)-CH2-CH2-CH2-CH2-C(=O)-NH-(CH2)6-NH, repeated n times"),
       img(39, 19, (630, 1075, 825, 1195), "repeating unit with an NH2 branch and a CH3 branch on a carbon chain, repeated 66 times"),
       img(39, 19, (200, 1225, 390, 1345), "repeating unit with two NH2 branches on a carbon chain, repeated 66 times"),
       img(39, 19, (630, 1195, 1030, 1345), "copolymer-like chain with NH2 and Cl branches repeated 6 times joined to a chain with CH3 and COOH branches repeated 6 times")),
  ["A"],
  p(r"Nylon-66 \(\rightarrow\) adipic acid + Hexamethylenediamine",
    r"\(\mathrm{HOOC{-}(CH_2)_4{-}COOH + H_2N{-}(CH_2)_6{-}NH_2}\)",
    img(39, 20, (190, 285, 550, 380), "nylon 6,6 repeat unit: -C(=O)-(CH2-CH2)2-C(=O)-NH-(CH2)6-NH-, repeated n times")),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

at(20)

q(40, "Organic Chemistry: Some Basic Principles and Techniques",
  p("In pyrrole",
    img(40, 20, (170, 470, 330, 650), "pyrrole ring with positions numbered: N is 1, then carbons 2, 3, 4 and 5 around the ring, H on nitrogen"),
    "the electron density is maximum on"),
  opts("2 and 5", "2 and 3", "3 and 4", "2 and 4"),
  ["A"],
  p(img(40, 21, (165, 115, 430, 410), "resonance structures of pyrrole showing the negative charge on carbon 2 and on carbon 5"),
    "Electron density is maximum on 2 & 5th carbon because -ve charge present at carbon 2 and 5 so electrophilic substitution reaction take place at 2nd and 5th carbon."),
  note="Syllabus: Heterocyclic compounds (pyrrole) (not in the NEET 2026 syllabus)")

at(21)

q(41, "Haloalkanes and Haloarenes",
  p("Which of the following compounds shall not produce propene by reaction with HBr followed by elimination or direct only elimination reaction ?"),
  opts(r"\(\mathrm{H_3C{-}CH_2{-}CH_2Br}\)",
       img(41, 21, (415, 690, 520, 775), "cyclopropane"),
       r"\(\mathrm{H_3C{-}CH_2{-}CH_2OH}\)",
       r"\(\mathrm{H_2C{=}C{=}O}\)"),
  ["D"],
  p(r"(i) \(\mathrm{CH_3{-}CH_2{-}CH_2{-}Br \xrightarrow{elimination} CH_3{-}CH{=}CH_2}\)",
    r"(ii) cyclopropane \(\xrightarrow{elimination}\) \(\mathrm{CH_3{-}CH{=}CH_2}\)",
    r"(iii) \(\mathrm{CH_3{-}CH_2{-}CH_2{-}OH \xrightarrow{HBr} CH_3{-}CH_2{-}CH_2{-}Br \xrightarrow{elimination} CH_3{-}CH{=}CH_2}\)",
    r"(iv) \(\mathrm{CH_2{=}C{=}O \xrightarrow{HBr}}\) No reaction."))

q(42, "Amines",
  p("Which one of the following nitro-compounds does not react with nitrous acid"),
  opts(img(42, 21, (205, 1175, 360, 1290), "CH3-C(=O)-CH(CH3)-NO2, a nitro compound with an alpha hydrogen"),
       img(42, 21, (635, 1205, 790, 1290), "CH3-CH2-CH2-NO2, a primary nitro compound"),
       img(42, 22, (200, 115, 370, 205), "(CH3)2CH-CH2-NO2, a primary nitro compound"),
       img(42, 22, (650, 120, 785, 205), "(CH3)3C-NO2, a tertiary nitro compound")),
  ["D"],
  p(r"1\(^\circ\) nitro compound, 2\(^\circ\) nitrocompound react with \(\mathrm{HNO_2}\) acid but 3\(^\circ\) nitro compound does not react with nitrous acid",
    img(42, 22, (170, 320, 670, 725), "1 degree nitro compounds react with nitrous acid, as in CH3-CO-CH(CH3)NO2 giving the nitroso derivative, CH3CH2CH2NO2 giving the nitrolic acid and (CH3)2CHCH2NO2 giving the nitrolic acid"),
    r"3\(^\circ\) nitro \(\xrightarrow{HNO_2}\) No reaction"))

at(22)

q(43, "Biomolecules",
  p("The central dogma of molecular genetics states that the genetic information flows from"),
  opts(r"DNA \(\rightarrow\) RNA \(\rightarrow\) Carbohydrates", r"Amino acids \(\rightarrow\) Proteins \(\rightarrow\) DNA",
       r"DNA \(\rightarrow\) Carbohydrates \(\rightarrow\) Proteins", r"DNA \(\rightarrow\) RNA \(\rightarrow\) Proteins"),
  ["D"],
  p(r"DNA \(\rightarrow\) RNA \(\rightarrow\) Protein"))

q(44, "Biomolecules",
  p("The correct corresponding order of names of four aldoses with configuration given below",
    img(44, 22, (170, 1115, 730, 1256), "four Fischer projections of aldotetroses, all with CHO at the top and CH2OH at the bottom: (a) H-OH over H-OH, (b) HO-H over H-OH, (c) HO-H over HO-H, (d) H-OH over HO-H"),
    "respectively, is"),
  opts("D-erythrose, D-threose, L-erythrose, L-threose", "L-erythrose, L-threose, L-erythrose, D-threose",
       "D-threose, D-erythrose, L-threose, L-erythrose", "L-erythrose, L-threose, D-erythrose, D-threose"),
  ["A"],
  p(img(44, 23, (170, 650, 1010, 845), "the four Fischer projections labelled D-erythrose, D-threose, L-erythrose and L-threose")))

at(23)

q(45, "Hydrocarbons",
  p("In the given reaction",
    img(45, 23, (170, 915, 452, 995), "benzene plus cyclohexene with HF at 0 degrees C giving product P"),
    "the product P is"),
  opts(img(45, 24, (245, 113, 395, 280), "1,2-diphenylcyclohexane"),
       img(45, 24, (675, 155, 830, 280), "2-fluorocyclohexylbenzene"),
       img(45, 24, (240, 290, 395, 415), "1-fluorocyclohexylbenzene"),
       img(45, 24, (675, 290, 830, 415), "cyclohexylbenzene")),
  ["D"],
  p(img(45, 24, (170, 455, 740, 550), "cyclohexene with HF gives the cyclohexyl cation, which attacks benzene to give cyclohexylbenzene"),
    "This is a Freidal - Craft reaction."))

paper.save()
