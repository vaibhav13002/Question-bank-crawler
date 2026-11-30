"""25 Feb 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-25-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Hydrogen",
  p(r"Which of the following equation depicts the oxidizing nature of \(\mathrm{H_2O_2}\) ?"),
  opts(r"\(\mathrm{I_2 + H_2O_2 + 2OH^- \longrightarrow 2I^- + 2H_2O + O_2}\)",
       r"\(\mathrm{KIO_4 + H_2O_2 \longrightarrow KIO_3 + H_2O + O_2}\)",
       r"\(\mathrm{2I^- + H_2O_2 + 2H^+ \longrightarrow I_2 + 2H_2O}\)",
       r"\(\mathrm{Cl_2 + H_2O_2 \longrightarrow 2HCl + O_2}\)"),
  ["C"],
  p(r"\(\mathrm{2I^- + H_2O_2 + 2H^+ \longrightarrow I_2 + 2H_2O}\) (oxidation state of I: \(-1\) to \(0\))",
    r"Hence, \(\mathrm{H_2O_2}\) acts as an oxidising agent."))

q(2, "Polymers",
  p("Which statement is correct ?"),
  opts("Synthesis of Buna-S nascent oxygen",
       "Neoprene is an addition copolymer used in plastic bucket manufacturing",
       "Buna-N is a natural polymer",
       "Buna-S is a synthetic and linear thermosetting polymer."),
  ["A"],
  p("Theoretical"))

q(3, "Some Basic Concepts of Chemistry",
  p(r"Complete combustion of 1.8 g of an oxygen containing compound (\(\mathrm{C_xH_yO_z}\)) give 2.64 g of \(\mathrm{CO_2}\) and 1.08 g \(\mathrm{H_2O}\). The percentage of oxygen in the organic compound is :"),
  opts("50.33", "51.63", "63.53", "53.33"),
  ["D"],
  p(r"\(\mathrm{C_xH_yO_z + \left[x + \frac{y}{4} - \frac{z}{2}\right]O_2(g) \longrightarrow xCO_2(g) + \frac{y}{2}H_2O}\)",
    r"Moles of compound \(= \frac{1.8}{12x + y + 16z}\); moles of \(\mathrm{CO_2} = x\left[\frac{1.8}{12x + y + 16z}\right]\); moles of \(\mathrm{H_2O} = \frac{y}{2}\left[\frac{1.8}{12x + y + 16z}\right]\)",
    r"\(W_{\mathrm{CO_2}} = x\left[\frac{1.8}{12x + y + 16z}\right] \times 44 = 2.64\) \(\ldots\)(i)",
    r"\(W_{\mathrm{H_2O}} = \frac{y}{2}\left[\frac{1.8}{12x + y + 16z}\right] \times 18 = 1.08\) \(\ldots\)(ii)",
    r"\(\frac{W_{\mathrm{CO_2}}}{W_{\mathrm{H_2O}}} = \frac{2x}{2} = 1\) so \(y = 2x\)",
    "On putting y = 2x in equation (i) we get x = z, so the formula of the compound is \\(\\mathrm{C_xH_{2x}O_x \\Rightarrow CH_2O}\\).",
    r"So mass % of oxygen \(= \left[\frac{16}{12 + 2 + 16} \times 100\right] = 53.33\ \%\)"))

at(3)

q(4, "General Principles and Processes of Isolation of Elements",
  p("Ellingham diagram is a graphical representation of :"),
  opts(r"\(\Delta G\) vs T", r"\(\Delta G\) vs P", r"\(\Delta H\) vs T", r"\((\Delta G - T\Delta S)\) vs T"),
  ["A"],
  p(r"Ellingham diagram is the plot of \(\Delta_f G^\ominus\) vs T for formation of oxides of elements i.e., for the reaction, \(\mathrm{2xM(s) + O_2(g) \to 2M_xO(s)}\)"))

q(5, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The major product of the following chemical reaction is :",
    r"\(\mathrm{CH_3CH_2CN \xrightarrow[\text{3) Pd/BaSO}_4,\ \mathrm{H_2}]{\text{1) H}_3\text{O}^+,\ \Delta \quad \text{2) SOCl}_2} ?}\)"),
  opts(r"\(\mathrm{CH_3CH_2CHO}\)", r"\(\mathrm{(CH_3CH_2CO)_2O}\)", r"\(\mathrm{CH_3CH_2CH_3}\)", r"\(\mathrm{CH_3CH_2CH_2OH}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3{-}CH_2{-}CN \xrightarrow{H_3O^+} CH_3{-}CH_2{-}COOH \xrightarrow{SOCl_2} CH_3{-}CH_2{-}COCl \xrightarrow{H_2,\ Pd,\ BaSO_4} CH_3{-}CH_2{-}CHO}\)"))

q(6, "Coordination Compounds",
  p(r"The hybridization and magnetic nature of \(\mathrm{[Mn(CN)_6]^{4-}}\) and \(\mathrm{[Fe(CN)_6]^{3-}}\), respectively are :"),
  opts(r"\(\mathrm{sp^3d^2}\) and diamagnetic", r"\(\mathrm{sp^3d^2}\) and paramagnetic",
       r"\(\mathrm{d^2sp^3}\) and paramagnetic", r"\(\mathrm{d^2sp^3}\) and diamagnetic"),
  ["C"],
  p(r"In \(\mathrm{[Mn(CN)_6]^{4-}}\), \(\mathrm{{}_{25}Mn^{2+}}\) in presence of SFL, \((\mathrm{CN^-})\) \(=\)",
    img(6, 3, (170, 1075, 730, 1190), "orbital diagram of Mn2+ with strong field ligand: [Ar] 3d5 with the five electrons paired in the first two d orbitals and one electron in the third, the two empty 3d orbitals, the 4s orbital and the three 4p orbitals are marked as the d2sp3 hybrid set", level=215),
    r"In \(\mathrm{[Fe(CN)_6]^{3-}}\), \(\mathrm{Fe^{3+}}\), due to SFL \((\mathrm{CN^-})\) \(= t_{2g}^{2,2,1}\), \(e_g^{0,0}\), paramagnetic nature (1 unpaired \(e^-\))"))

at(4)

q(7, "Biomolecules",
  p("Which of the glycosidic linkage between galactose and glucose is present in lactose ?"),
  opts("C-1 of galactose and C-4 of glucose", "C-1 of galactose and C-6 of glucose",
       "C-1 of glucose and C-4 of galactose", "C-1 of glucose and C-6 of galactose"),
  ["A"],
  p(img(7, 4, (150, 275, 700, 545), "lactose: beta-D-galactose (left ring) joined through its C-1 by an oxygen bridge to C-4 of beta-D-glucose (right ring); ring carbons numbered 1 to 6 with CH2OH at C-6 of each", level=215),
    r"\(\beta\)-D(+) Glucose + \(\beta\)-D(+) galactose (\(\beta\)-1,4-glycosidic linkage)"))

q(8, "Equilibrium",
  p(r"The solubility of AgCN in a buffer solution of pH = 3 is x. The value of x is :",
    r"[Assume : No cyano complex is formed ; \(K_{sp}\)(AgCN) = \(2.2 \times 10^{-16}\) and \(K_a\)(HCN) = \(6.2 \times 10^{-10}\)]"),
  opts(r"\(1.6 \times 10^{-6}\)", r"\(0.625 \times 10^{-6}\)", r"\(2.2 \times 10^{-16}\)", r"\(1.9 \times 10^{-5}\)"),
  ["D"],
  p(r"\(\mathrm{AgCN \rightleftharpoons Ag^+ + CN^-}\), with concentrations S' and \([\mathrm{CN^-}]\)",
    r"\(K_{sp} = 2.2 \times 10^{-16} = S'[\mathrm{CN^-}]\) \(\ldots\)(1)",
    r"\(\mathrm{H^+ + CN^- \rightleftharpoons HCN}\), with concentrations \(10^{-3}\), \([\mathrm{CN^-}]\) and S'",
    r"\(\frac{1}{K_a} = \frac{S'}{10^{-3}[\mathrm{CN^-}]}\) \(\ldots\)(2)",
    r"(1) \(\times\) (2): \(2.2 \times 10^{-16} \times \frac{1}{6.2 \times 10^{-10}} = \frac{(S')^2}{10^{-3}}\)",
    r"\(S' = \sqrt{\frac{2.2 \times 10^{-16} \times 10^{-3}}{6.2 \times 10^{-10}}} = \sqrt{\frac{2.2 \times 10^{-19}}{6.2 \times 10^{-10}}} = \sqrt{\frac{2.2 \times 10^{-9}}{6.2}}\)",
    r"\(= \sqrt{0.035 \times 10^{-8}} = 0.187 \times 10^{-4} \approx 1.9 \times 10^{-5}\) \(= 1.9 \times 10^{-5}\) M"),
  note="The printed working omits the square on S' in the line (S')/10^-3; it is a squared quantity ((S')^2), as the square-root step that follows shows. The answer is unchanged.")

at(5)

q(9, "Structure of Atom",
  p(r"The plots of radial distribution functions for various orbitals of hydrogen atom against 'r' are given below:",
    img(9, 5, (170, 170, 670, 350), "plot (A): 4 pi r^2 R^2 against r in angstrom; a single sharp peak of height about 7.5 at r below 1, falling to zero by about 3", level=215),
    img(9, 5, (170, 365, 670, 550), "plot (B): a small peak near r = 0.5 (height about 0.5), then a large peak of height about 2.5 near r = 3, falling to zero by about 7", level=215),
    img(9, 5, (170, 565, 670, 745), "plot (C): a single peak of height about 2.5 near r = 2, falling to zero by about 7", level=215),
    img(9, 5, (170, 760, 700, 945), "plot (D): three peaks, a very small one near r = 0.5, a second of height about 0.55 near r = 3, and a large one of height about 1.1 near r = 7, falling to zero by about 12", level=215),
    "The correct plot for 3s orbital is :"),
  opts("D", "B", "A", "C"),
  ["A"],
  p("From NCERT"))

q(10, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following reactions will not form acetaldehyde ?"),
  opts(r"\(\mathrm{CH_3CN \xrightarrow[\text{ii) H}_2\text{O}]{\text{i) DIBAL-H}}}\)",
       r"\(\mathrm{CH_2{=}CH_2 + O_2 \xrightarrow[H_2O]{Pd(II)/Cu(II)}}\)",
       r"\(\mathrm{CH_3CH_2OH \xrightarrow[573\ K]{Cu}}\)",
       r"\(\mathrm{CH_3CH_2OH \xrightarrow{CrO_3{-}H_2SO_4}}\)"),
  ["D"],
  p(r"(1) \(\mathrm{CH_3CN + DIBAL{-}H \longrightarrow CH_3CHO}\) (acetaldehyde)",
    r"(2) \(\mathrm{CH_2{=}CH_2 + O_2 \xrightarrow[Pd(II),\ Cu(II)\ in\ water]{Catalyst} CH_3CHO}\) (acetaldehyde)",
    r"(3) \(\mathrm{CH_3CH_2OH + Cu,\ heat \longrightarrow CH_3CHO}\) (acetaldehyde)",
    r"(4) \(\mathrm{CH_3CH_2OH + CrO_3,\ H_2SO_4 \longrightarrow CH_3COOH}\) (acetic acid)"))

at(6)

q(11, "Chemical Bonding and Molecular Structure",
  p("According to molecular orbital theory, the species among the following that does not exist is :"),
  opts(r"\(\mathrm{He_2^-}\)", r"\(\mathrm{Be_2}\)", r"\(\mathrm{O_2^{2-}}\)", r"\(\mathrm{He_2^+}\)"),
  ["B"],
  p(r"(1) \(\mathrm{He_2^-} = \sigma 1s^2, \sigma^* 1s^2, \sigma 2s^1\), BO \(= \frac{1}{2}(3 - 2) = \frac{1}{2}\)",
    r"(2) \(\mathrm{Be_2} = \sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2\), BO \(= \frac{1}{2}(4 - 4) = 0\)",
    r"(3) \(\mathrm{O_2^{2-}} = \sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, (\pi 2p_x^2 = \pi 2p_y^2), (\pi^* 2p_x^2 = \pi^* 2p_y^2)\), BO \(= \frac{1}{2}(10 - 8) = 1\)",
    r"(4) \(\mathrm{He_2^+} = \sigma 1s^2, \sigma^* 1s^1\), BO \(= \frac{1}{2}(2 - 1) = \frac{1}{2}\)"))

q(12, "Hydrocarbons",
  p("Identify A in the given chemical reaction :",
    img(12, 6, (165, 795, 610, 885), "2,5-dimethylhexane drawn as a chain CH2-CH2-CH2-CH-CH3 with a CH3 substituent above the first carbon (CH2) and another above the fourth carbon (CH), heated with Mo2O3 at 773 K and 10-20 atm to give 'A' (major product)", level=215)),
  opts(img(12, 6, (200, 905, 275, 970), "option 1: benzene", level=215),
       img(12, 6, (415, 895, 565, 975), "option 2: toluene (benzene ring with a CH3 group)", level=215),
       img(12, 6, (630, 905, 700, 965), "option 3: cyclohexane", level=215),
       img(12, 6, (850, 895, 985, 970), "option 4: methylcyclohexane (cyclohexane ring with a CH3 group)", level=215)),
  ["B"],
  p(r"n-Alkanes having six or more carbon atoms on heating to 773 K at 10-20 atmospheric pressure in the presence of oxides of vanadium, molybdenum or chromium supported over alumina get dehydrogenated and cyclised to benzene and its homologues."),
  note="The structure of the reactant is drawn with a CH3 above the first carbon and another above the fourth, so it reads as 2,5-dimethylhexane (the printed formula is a skeletal sketch).")

q(13, "The p-Block Elements",
  p(r"The correct statement about \(\mathrm{B_2H_6}\) is :"),
  opts(r"Its fragment, \(\mathrm{BH_3}\), behaves as a Lewis base.",
       r"All B-H-B angles are of \(120^\circ\)",
       "Terminal B-H bonds have less p-character when compared to bridging bonds",
       "The two B-H-B bonds are not of same length"),
  ["C"],
  p(r"\(\mathrm{B_2H_6}\) have 4 2c-2e bonds and 2 3c-2e bonds. Bridging bonds have larger bond length than terminal bonds. Angle between terminal bonds is more than angle between bridging bonds. If all 4 terminal bonds are in one plane then bridging bonds are in perpendicular plane.",
    img(13, 7, (240, 230, 530, 430), "diborane: two B atoms joined by two bridging H atoms (3C-2e bonds, above and below), each B carrying two terminal H atoms; angle theta_1 at B between the bridging bonds and theta_2 between the terminal bonds", level=215),
    r"As terminal \(\mathrm{H{-}\hat{B}{-}H}\) \(>\) bridge \(\mathrm{H{-}\hat{B}{-}H}\); % s-character \(\propto\) bond angle.",
    "As external bond has more % s-character or less % p-character."))

at(7)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("Compound(s) which will liberate carbon dioxide with sodium bicarbonate solution is/are :",
    img(14, 7, (170, 605, 760, 770), "A: 2,4,6-triaminophenol (benzene ring with OH at the bottom and NH2 groups at both positions next to it and at the opposite position at the top); B: benzoic acid (benzene ring with COOH); C: 2,4,6-trinitrophenol (picric acid: OH at the top with NO2 at both ortho positions and one para)", level=215)),
  opts("A and B only", "B only", "B and C only", "C only"),
  ["C"],
  p(r"Compounds which are more acidic than \(\mathrm{H_2CO_3}\) release \(\mathrm{CO_2}\) gas with \(\mathrm{NaHCO_3}\)"))

q(15, "The d- and f-Block Elements",
  p("In which of the following pairs, other outer most electronic configuration will be the same ?"),
  opts(r"\(\mathrm{Cr^+}\) and \(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Ni^{2+}}\) and \(\mathrm{Cu^+}\)",
       r"\(\mathrm{Fe^{2+}}\) and \(\mathrm{Co^+}\)", r"\(\mathrm{V^{2+}}\) and \(\mathrm{Cr^+}\)"),
  ["A"],
  p(r"\(\mathrm{{}_{25}Mn^{+2}} = 3d^5\,4s^0\)", r"\(\mathrm{Cr^{+1}} = 3d^5\,4s^0\)",
    r"\(\mathrm{Cu^{+2}} = 3d^9\,4s^0\)", r"\(\mathrm{Ni^{+2}} = 3d^8\,4s^0\)", r"\(\mathrm{Co^{+2}} = 3d^7\,4s^0\)"),
  note="The solution lists Cu+2 and Co+2 although the options are Cu+ and Co+; the answer (option 1) is unaffected.")

at(8)

q(16, "Environmental Chemistry",
  p("Given below are two statements :",
    "Statement I : An allotrope of oxygen is an important intermediate in the formation of reducing smog.",
    "Statement II : Gases such as oxides of nitrogen and sulphur present in troposphere contribute to the formation of photochemical smog."),
  opts("Both Statement I and Statement II are false", "Statement I is false Statement II are true",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["A"],
  p("From NCERT"))

q(17, "Surface Chemistry",
  p(r"In Freundlich adsorption isotherm at moderate pressure, the extent of adsorption \(\left(\frac{x}{m}\right)\) directly proportional to \(p^x\). The value of x is :"),
  opts("Zero", "1", r"\(\infty\)", r"\(\frac{1}{n}\)"),
  ["D"],
  p(r"Freundlich adsorption isotherm: \(\left(\frac{x}{m}\right) = K(P)^{1/n}\)"))

q(18, "Haloalkanes and Haloarenes",
  p("Identify A and B in the chemical reaction.",
    img(18, 8, (165, 830, 540, 985), "4-nitro-1-methoxycyclohexene (cyclohexene ring with OCH3 at the top carbon, the C=C bond on the right side and NO2 at the bottom carbon) treated with HCl to give [A] (major), then with NaI in dry acetone to give [B] (major)", level=215)),
  opts(img(18, 8, (195, 990, 585, 1145), "option 1: A is the cyclohexane with OCH3 at the top, Cl on the carbon to the upper right and NO2 at the bottom; B has OCH3 at the top, NO2 at the bottom and Cl on the carbon to the lower right", level=215),
       img(18, 8, (630, 990, 1010, 1145), "option 2: A is the cyclohexane with OCH3 at the top, Cl on the carbon to the upper right and NO2 at the bottom; B is the same with I in place of Cl on the upper right carbon", level=215),
       img(18, 8, (195, 1150, 585, 1310), "option 3: A has OCH3 at the top, NO2 at the bottom and Cl on the lower right carbon; B has I at the top in place of OCH3 position, NO2 at the bottom and Cl on the lower right", level=215),
       img(18, 8, (630, 1150, 1010, 1310), "option 4: A has OCH3 at the top, Cl on the upper right carbon and NO2 at the bottom; B has I at the top, Cl on the upper right carbon and NO2 at the bottom", level=215)),
  ["B"],
  p(img(18, 9, (180, 130, 660, 290), "the cyclohexene with OCH3 and NO2 reacts with HCl to give the chloro compound (Cl on the carbon next to the OCH3 carbon on the right), which with NaI in acetone gives the iodo compound (I in place of Cl)", level=215)))

at(9)

q(19, "Amines",
  p("In which of the following reaction/s will not give p-aminoazobenzene ?",
    img(19, 9, (170, 355, 470, 750), "A: nitrobenzene treated with (i) Sn/HCl, (ii) HNO2, (iii) aniline; B: nitrobenzene treated with (i) NaBH4, (ii) NaOH, (iii) aniline; C: aniline treated with (i) HNO2, (ii) aniline, HCl", level=215)),
  opts("A only", "B only", "C only", "A and B"),
  ["B"],
  p(img(19, 9, (100, 850, 1060, 1030), "nitrobenzene with Sn/HCl gives aniline, with NaNO2/HCl gives benzenediazonium ion, which with HCl and aniline gives p-aminoazobenzene (4-aminophenyl-azo-benzene, H2N-C6H4-N=N-C6H5)", level=215)),
  note="The printed solution shows only the sequence that gives p-aminoazobenzene (the working labels the amine step with the nitro group still drawn). It does not discuss B, where NaBH4 does not reduce the nitro group to give a diazotisable amine, so no p-aminoazobenzene forms.")

q(20, "The d- and f-Block Elements",
  p("Given below are two statements :",
    r"Statement I : \(\mathrm{CeO_2}\) can be used oxidation of aldehydes and ketones.",
    r"Statement II : Aqueous solution of \(\mathrm{EuSO_4}\) is a strong reducing agent.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is true Statement II is false"),
  ["C"],
  p("In Ce, Eu +3 is more stable oxidation state."))

at(10)

q(21, "Redox Reactions",
  p(r"In basic medium \(\mathrm{CrO_4^{2-}}\) oxidises \(\mathrm{S_2O_3^{2-}}\) to \(\mathrm{SO_4^{2-}}\) and itself changes into \(\mathrm{Cr(OH)_4^-}\).",
    r"The volume of 0.154 M \(\mathrm{CrO_4^{2-}}\) required to react with 40 mL of 0.25 M \(\mathrm{S_2O_3^{2-}}\) is ........ mL. (Rounded-off to the nearest integer)"),
  [],
  {"value": 173, "tolerance": 0},
  p(r"\(\mathrm{\overset{+6}{Cr}O_4^{2-} + \overset{+2}{S_2}O_3^{2-} \longrightarrow \overset{+3}{Cr}(OH)_4^- + \overset{+6}{S}O_4^{2-}}\)",
    r"n-factor of \(\mathrm{CrO_4^{2-}} = 3\); n-factor of \(\mathrm{S_2O_3^{2-}} = 4 \times 2 = 8\)",
    r"Milli eq. of \(\mathrm{CrO_4^{2-}}\) = Milli eq. of \(\mathrm{S_2O_3^{2-}}\)",
    r"\(3\,[0.154 \times V] = 8\,[0.25 \times 40]\)", r"\(V = 173.16\) mL"))

q(22, "States of Matter",
  p(r"A car tyre is filled with nitrogen gas at 35 psi at \(27^\circ\)C. It will burst if pressure exceeds 40 psi.",
    r"The temperature in \(^\circ\)C at which the car tyre will burst is ........... (Rounded-off to the nearest integer)"),
  [],
  {"value": 70, "tolerance": 0},
  p(r"\(\frac{P_1}{T_1} = \frac{P_2}{T_2}\)", r"\(\frac{35}{300} = \frac{40}{T_2}\)",
    r"\(T_2 = \frac{40 \times 300}{35} = 342.85\) K \(= 69.85^\circ\)C \(\approx 70^\circ\)C"))

q(23, "Practical Chemistry",
  p("Using the provided information in the following paper chromatogram :",
    img(23, 10, (480, 1010, 720, 1230), "paper chromatogram: a strip with the base line at the bottom and the solvent front at the top, the solvent front 5 cm from the base line; spot A is 2 cm above the base line and spot B is a further 2 cm above A (4 cm from the base line); labels Spot, Base line and Solvent front", level=215),
    "Fig : Paper chromatography for compounds A and B.",
    r"the calculated \(R_f\) value of A ............... \(\times 10^{-1}\)."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Retardation factor (\(R_f\)) \(= \frac{\text{Distance moved by the substance from base line}}{\text{Distance moved by the solvent from base line}}\)",
    r"\(= \frac{2}{5} = 0.4 = 4 \times 10^{-1}\)"))

at(11)

q(24, "The p-Block Elements",
  p(r"Among the following, the number of halides(s) which is/are inert to hydrolysis is ............... .",
    r"(1) \(\mathrm{BF_3}\) (2) \(\mathrm{SiCl_4}\) (3) \(\mathrm{PCl_5}\) (4) \(\mathrm{SF_6}\)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{SF_6}\) (steric crowding): \(\mathrm{SF_6 + H_2O \to}\) no reaction",
    r"\(\mathrm{SiCl_4 + 4H_2O \to H_4SiO_4 + 4HCl}\)",
    r"\(\mathrm{PCl_5 + 2H_2O \to POCl_3 + 2HCl}\)",
    r"\(\mathrm{BF_3 + 3H_2O \to H_3BO_3 + 3HF}\)"))

q(25, "Chemical Bonding and Molecular Structure",
  p(r"The ionization enthalpy \(\mathrm{Na^+}\) formation from \(\mathrm{Na_{(g)}}\) is 495.8 kJ mol\(^{-1}\), while the electron gain enthalpy of Br is \(-325.0\) kJ mol\(^{-1}\). Given the lattice enthalpy of NaBr is \(-728.4\) kJ mol\(^{-1}\). The energy for the formation of NaBr ionic solid is (\(-\)) ......... \(\times 10^{-1}\) kJ mol\(^{-1}\)."),
  [],
  {"value": 5576, "tolerance": 0},
  p(img(25, 11, (170, 792, 500, 975), "Born-Haber cycle: Na(g) + Br(g) goes to NaBr(s) directly, or by ionization enthalpy of Na and electron gain enthalpy of Br to Na+(g) + Br-(g), then the lattice enthalpy to NaBr(s)", level=215),
    r"\(\Delta H^\circ_f(\mathrm{NaBr}) = \Delta H_{IE}(\mathrm{Na}) + \Delta H_{eg}(\mathrm{Br}) + \Delta H_{LE}\)",
    r"\(\Delta H^\circ_f(\mathrm{NaBr}) = 495.8 - 325 - 728.4 = -557.6 = -5576 \times 10^{-1}\)",
    r"Note : In question \(\Delta H_{sub}(\mathrm{Na, S})\), \(\Delta H_{vap}(\mathrm{Br_2}, \ell)\) and \(\Delta H_{BDE}(\mathrm{Br_2, g})\) must be given, we solve this question with the help of given information which is not correct."),
  key="Verified on review (printed answer: 5576)",
  note="The source calls the question incomplete because the standard enthalpy of formation would also need the sublimation, vaporisation and bond dissociation enthalpies. But the question asks only for the energy of forming the ionic solid, and the given ionization enthalpy is for Na(g), so it means Na(g) + Br(g) to NaBr(s): 495.8 - 325.0 - 728.4 = -557.6 kJ/mol, i.e. 5576.")

q(26, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{CH \equiv CH \xrightarrow[\text{(2) CO, HCl, AlCl}_3]{\text{(1) Red hot Fe Tube, 873 K}}}\) Product",
    r"The number of \(\mathrm{sp^2}\) hybridized carbon atoms(s) present in the product is ............... ."),
  [],
  {"value": 7, "tolerance": 0},
  p(img(26, 12, (170, 130, 780, 290), "acetylene over a red hot Fe tube gives benzene, which with CO, HCl and anhydrous AlCl3 gives benzaldehyde (benzene ring bearing CHO)", level=215),
    "It is Gattermann Koch reaction. No. of \\(\\mathrm{sp^2}\\) C-atom in benzaldehyde is 7."))

at(12)

q(27, "Thermodynamics",
  p(r"The reaction of cyanamide, \(\mathrm{NH_2CN(s)}\) with oxygen was run in a bomb calorimeter and \(\Delta U\) was found to be \(-742.24\) kJ mol\(^{-1}\). The magnitude of \(\Delta H_{298}\) for the reaction",
    r"\(\mathrm{NH_2CN(s) + \frac{3}{2}O_2(g) \longrightarrow N_2(g) + O_2(g) + H_2O(l)}\) is ________ kJ. (Rounded off to be nearest integer) (Assume ideal) gases and R = 8.314 J mol\(^{-1}\) K\(^{-1}\)]"),
  [],
  {"value": 741, "tolerance": 0},
  p(r"\(\Delta H^\circ_{reaction} = \Delta U^\circ_{reaction} + \Delta n_g RT\)",
    r"\(= -742.14 + \frac{1}{2} \times \left[\frac{8.314}{1000}\right] \times 298\)",
    r"\(= -742 + 1.24\)", r"\(= |-740.9|\) kJ/mole.", r"\(= 740.9 \approx 741\) kJ/mole."),
  note="The solution writes \\(\\Delta U\\) as -742.14, whereas the question gives -742.24; both give 741 after rounding.")

q(28, "Some Basic Concepts of Chemistry",
  p(r"0.4 g mixture of NaOH, \(\mathrm{Na_2CO_3}\) and some inert impurities was first titrated with \(\frac{N}{10}\) HCl using phenolphthalein as an indicator, 17.5 mL of HCl was required at the end point. After this methyl orange was added and titrated. 1.5 mL of same HCl was required for the next end point. The weight percentage of \(\mathrm{Na_2CO_3}\) in the mixture is _______ (Rounded-off to the nearest integer)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"MeOH end point: \(\mathrm{NaHCO_3 + HCl \longrightarrow H_2CO_3 + NaCl}\)",
    r"\(\left[\frac{0.4 - x}{106}\right] 1 = \frac{1}{10} \times 1.5 \times 10^{-3}\)",
    r"\((0.4 - x) = 106 \times 1.5 \times 10^{-4}\)", r"\(0.4 - x = 0.0159\)", r"\(x = 0.3841\) gram",
    r"% of NaOH \(= \frac{0.3841}{0.4} \times 100 = 96.025\)", r"% of \(\mathrm{Na_2CO_3}\) = 4 %"),
  note="The printed working is loosely written (x stands for the mass of NaOH plus impurities, and the Na2CO3 mass is 0.0159 g, i.e. about 4 % of 0.4 g); the answer 4 is correct.")

at(13)

q(29, "Solutions",
  p(r"1 molal aqueous solution of an electrolyte \(\mathrm{A_2B_3}\) is 60% ionised. The boiling point of the solution at 1 atm is ______ K. (Rounded-off to the nearest integer) [Given \(K_b\) for \(\mathrm{(H_2O)} = 0.52\) K kg mol\(^{-1}\)]"),
  [],
  {"value": 375, "tolerance": 0},
  p(r"\(\Delta T_b = i K_b m\)", r"\(i = 1 + (n - 1)\alpha = 1 + [5 - 1]\,0.6 = 3.4\)",
    r"\(\Delta T_b = 3.4 \times 0.52 \times 1 = 1.768\) K \(\approx 1.77\) K",
    r"\(T_b' - 373 = 1.77\)", r"\(T_b' = 374.77\)", "Ans. 375"),
  note="The question prints the unit as \"L\"; it is a typo for K (boiling point). The key is 375 (374.77 rounded).")

q(30, "Chemical Kinetics",
  p(r"For the reaction, \(\mathrm{aA + bB \longrightarrow cC + dD}\), the plot of \(\log k\) vs \(\frac{1}{T}\) is given below :",
    img(30, 13, (170, 470, 440, 690), "graph of log K (vertical axis) against 1/T (horizontal axis): a straight line falling from the upper left to the lower right, labelled slope = -10000 K", level=215),
    r"The temperature at which the rate constant of the reaction is \(10^{-4}\) s\(^{-1}\) is _______ K. (Rounded-off to the nearest integer)",
    r"[Given : The rate constant of the reaction is \(10^{-5}\) s\(^{-1}\) at 500 K]"),
  [],
  {"value": 526, "tolerance": 0},
  p(r"\(k = Ae^{-E_a/RT}\)", r"\(\log k = \log A - \left[\frac{E_a}{2.303\,R}\right]\frac{1}{T}\)",
    r"Slope \(= -\frac{E_a}{2.303\,R} = -10{,}000 = -10^4\)",
    r"At T = 500 K: \(\log 10^{-5} = \log A - \frac{10^4}{500}\), \(-5 = \log A - 20\), \(\log A = +15\)",
    r"At temperature T: \(\log 10^{-4} = 15 - \frac{10^4}{T}\), \(-4 = 15 - \frac{10^4}{T}\), \(\frac{10^4}{T} = 19\)",
    r"So, \(T = \frac{10{,}000}{19} = 526.3\) K"))

paper.save()
