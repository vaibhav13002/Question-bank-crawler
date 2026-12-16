"""AIPMT 2011 Mains (15 May 2011), code C, Chemistry (Q91 - Q120 as printed), from the easybiologyclass paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cmain-che")
q, img, at = paper.q, paper.img, paper.at

SB = "Syllabus: s-Block Elements (not in the NEET 2026 syllabus)"

at(15)

q(91, "The p-Block Elements",
  p("Match list-I with List-II for the composition of substances and select the correct answer using the code given below the lists",
    r"""<table><thead><tr><th></th><th>List-I Substances</th><th></th><th>List-II Composition</th></tr></thead><tbody>
<tr><td>(A)</td><td>Plaster of paris</td><td>(i)</td><td>\(\mathrm{CaSO_4\cdot 2H_2O}\)</td></tr>
<tr><td>(B)</td><td>Epsomite</td><td>(ii)</td><td>\(\mathrm{CaSO_4\cdot \frac{1}{2}H_2O}\)</td></tr>
<tr><td>(C)</td><td>Kieserite</td><td>(iii)</td><td>\(\mathrm{MgSO_4\cdot 7H_2O}\)</td></tr>
<tr><td>(D)</td><td>Gypsum</td><td>(iv)</td><td>\(\mathrm{MgSO_4\cdot H_2O}\)</td></tr>
<tr><td></td><td></td><td>(v)</td><td>\(\mathrm{CaSO_4}\)</td></tr></tbody></table>"""),
  opts("(A) (i), (B) (ii), (C) (iii), (D) (iv)",
       "(A) (iv), (B) (iii), (C) (ii), (D) (i)",
       "(A) (iii), (B) (iv), (C) (i), (D) (ii)",
       "(A) (ii), (B) (iii), (C) (iv), (D) (i)"),
  ["D"], None, note=SB)

at(16)

q(92, "The p-Block Elements",
  p("Which of the following statements is incorrect?"),
  opts(r"Aluminium reacts with excess NaOH to give \(\mathrm{Al(OH)_3}\)",
       r"\(\mathrm{NaHCO_3}\) on heating gives \(\mathrm{Na_2CO_3}\)",
       "Pure sodium metal dissolves in liquid ammonia to give blue solution",
       "NaOH reacts with glass to give sodium silicate"),
  ["A"], None, note=SB)

q(93, "Biomolecules",
  p("Which of the statements about \"Denaturation\" given below are correct?",
    "Statements :",
    "(a) Denaturation of proteins causes loss of secondary and tertiary structures of the protein",
    "(b) Denaturation leads to the conversion of double strand of DNA into single strand",
    "(c) Denaturation affects primary structure which gets distorted",
    "Options"),
  opts("(a) and (b)", "(a), (b) and (c)", "(b) and (c)", "(a) and (c)"),
  ["A"], None)

q(94, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is",
    img(94, 16, (210, 890, 450, 995), "a double bond carbon bearing Cl and CH3 on the left, the other carbon bearing CH2CH3 and I; Cl and I on opposite sides")),
  opts("trans-3-iodo-4-chloro-3-pentene", "cis-3-chloro-3-iodo-2-pentene",
       "trans-2-chloro-3-iodo-2-pentene", "cis-3-iodo-4-chloro-3-pentene"),
  ["C"],
  p(img(94, 16, (115, 1180, 400, 1280), "structure with C1 carrying Cl and H3C (position 2) and the other carbon carrying CH2CH3 and I, named trans-2-chloro-3-iodo-2-pentene")))

q(95, "The p-Block Elements",
  p("Which of the following oxide is amphoteric?"),
  opts(r"\(\mathrm{SiO_2}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{SnO_2}\)", "CaO"),
  ["C"], p("Oxides of Sn is amphoteric."))

q(96, "Haloalkanes and Haloarenes",
  p("Which of the following compounds undergoes nucleophilic substitution reaction most easily?"),
  [dict(label="A", body=img(96, 16, (690, 120, 800, 275), "chlorobenzene with OCH3 para to Cl")),
   dict(label="B", body=img(96, 16, (915, 165, 1030, 255), "chlorobenzene")),
   dict(label="C", body=img(96, 16, (693, 310, 860, 400), "chlorobenzene with NO2 para to Cl")),
   dict(label="D", body=img(96, 16, (915, 270, 1030, 420), "chlorobenzene with CH3 para to Cl"))],
  ["C"],
  p(img(96, 16, (650, 465, 725, 610), "chlorobenzene with NO2 para to Cl"),
    r"has electron withdrawing group \(\mathrm{NO_2}\) which reduces the double bond character between carbon of benzene ring and chlorine."))

q(97, "Some Basic Concepts of Chemistry",
  p("A bubble of air is underwater at temperature 15°C and the pressure 1.5 bar. If the bubble rises to the surface where the temperature is 25°C and the pressure is 1.0 bar what will happen to the volume of the bubble?"),
  opts("Volume will become smaller by a factor of 0.70", "Volume will become greater by a factor of 2.5",
       "Volume will become greater by a factor of 1.6", "Volume will become greater by a factor of 1.1"),
  ["C"],
  p(r"\(\because \frac{P_1V_1}{T_1} = \frac{P_2V_2}{T_2}\)",
    r"\(\Rightarrow \frac{1.5 \times V_1}{288} = \frac{1 \times V_2}{298}\)",
    r"\(\therefore V_2 = \frac{1.5 \times 298 \times V_1}{288} = 1.55\,V_1 \approx 1.6\,V_1\)"),
  note="Syllabus: States of Matter (gas laws) (not in the NEET 2026 syllabus)")

q(98, "Amines",
  p(r"An organic compound 'A' on treatment with \(\mathrm{NH_3}\) gives 'B' which on heating gives 'C' when treated with \(\mathrm{Br_2}\) in presence of KOH produces ethylamine. Compound 'A' is"),
  opts(img(98, 16, (690, 1315, 880, 1405), "propanoic-type acid CH3-CH(CH3)-COOH drawn as CH3-CHCOOH with CH3 below"),
       r"\(\mathrm{CH_3CH_2COOH}\)", r"\(\mathrm{CH_3COOH}\)", r"\(\mathrm{CH_3CH_2CH_2COOH}\)"),
  ["B"],
  p(img(98, 17, (118, 76, 560, 450), "scheme: CH3CH2COOH (A) with NH3 gives CH3CH2COONH4 (B), heating gives CH3CH2CONH2 (C), KOH + Br2 gives CH3CH2NH2 ethylamine")),
  note="The printed answer line for Q98 falls at the page break; option 2 (propanoic acid) follows from the printed solution.")

at(17)

q(99, "Thermodynamics",
  p("Consider the following process",
    r"""<table><thead><tr><th></th><th>\(\Delta H\) (kJ/mol)</th></tr></thead><tbody>
<tr><td>\(\frac{1}{2}\mathrm{A} \rightarrow \mathrm{B}\)</td><td>+ 150</td></tr>
<tr><td>\(3\mathrm{B} \rightarrow 2\mathrm{C} + \mathrm{D}\)</td><td>− 125</td></tr>
<tr><td>\(\mathrm{E} + \mathrm{A} \rightarrow 2\mathrm{D}\)</td><td>+ 350</td></tr></tbody></table>""",
    r"For \(\mathrm{B} + \mathrm{D} \rightarrow \mathrm{E} + 2\mathrm{C}\), \(\Delta H\) will be"),
  opts("− 325 kJ/mol", "325 kJ/mol", "525 kJ/mol", "− 175 kJ/mol"),
  ["D"],
  p("We have,",
    r"\(\frac{1}{2}\mathrm{A} \longrightarrow \mathrm{B}\); \(\Delta H = +150\) ...(i)",
    r"\(3\mathrm{B} \longrightarrow 2\mathrm{C} + \mathrm{D}\); \(\Delta H = -125\) ...(ii)",
    r"\(\mathrm{E} + \mathrm{A} \longrightarrow 2\mathrm{D}\); \(\Delta H = +350\) ...(iii)",
    "By [2 × (i) + (ii)] − (iii), we have",
    r"\(\mathrm{B} + \mathrm{D} \longrightarrow \mathrm{E} + 2\mathrm{C}\)",
    r"\(\Delta H = 150 \times 2 + (-125) - 350 = -175\) kJ"))

q(100, "Solutions",
  p("A 0.1 molal aqueous solution of a weak acid is 30% ionized. If K<sub>f</sub> for water is 1.86°C/m, the freezing point of the solution will be"),
  opts("− 0.36°C", "− 0.24°C", "− 0.18°C", "− 0.54°C"),
  ["B"],
  p("For 30% dissociation, i = 1.3",
    r"\(\therefore \Delta T_f = 1.3 \times 1.86 \times 0.1 = 0.2418\)",
    "∴ Freezing point of solution is − 0.24°C."))

q(101, "The d- and f-Block Elements",
  p("The following reactions take place in the blast furnace in the preparation of impure iron. Identify the reaction pertaining to the formation of the slag."),
  opts(r"\(\mathrm{CaO(s) + SiO_2(s) \rightarrow CaSiO_3(s)}\)",
       r"\(\mathrm{2C(s) + O_2(g) \rightarrow 2CO(g)}\)",
       r"\(\mathrm{Fe_2O_3(s) + 3CO(g) \rightarrow 2Fe(l) + 3CO_2(g)}\)",
       r"\(\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}\)"),
  ["A"],
  p(r"\(\mathrm{CaO + SiO_2 \longrightarrow CaSiO_3}\) (slag, calcium silicate)"),
  note="Syllabus: General Principles and Processes of Isolation of Elements (not in the NEET 2026 syllabus)")

q(102, "Equilibrium",
  p(r"In qualitative analysis, the metals of group I can be separated from other ions by precipitating them as chloride salts. A solution initially contains \(\mathrm{Ag^+}\) and \(\mathrm{Pb^{2+}}\) at a concentration is 0.10 M. Aqueous HCl is added to this solution until the \(\mathrm{Cl^-}\) concentration is 0.10 M. What will the concentration of \(\mathrm{Ag^+}\) and \(\mathrm{Pb^{2+}}\) be at equilibrium?",
    r"(\(K_{sp}\) for AgCl = \(1.8 \times 10^{-10}\), \(K_{sp}\) for \(\mathrm{PbCl_2} = 1.7 \times 10^{-5}\))"),
  opts(r"\([\mathrm{Ag^+}] = 1.8 \times 10^{-9}\) M, \([\mathrm{Pb^{2+}}] = 1.7 \times 10^{-3}\) M",
       r"\([\mathrm{Ag^+}] = 1.8 \times 10^{-11}\) M, \([\mathrm{Pb^{2+}}] = 1.7 \times 10^{-4}\) M",
       r"\([\mathrm{Ag^+}] = 1.8 \times 10^{-7}\) M, \([\mathrm{Pb^{2+}}] = 1.7 \times 10^{-6}\) M",
       r"\([\mathrm{Ag^+}] = 1.8 \times 10^{-11}\) M, \([\mathrm{Pb^{2+}}] = 8.5 \times 10^{-5}\) M"),
  ["A"],
  p(r"\(K_{sp(AgCl)} = [\mathrm{Ag^+}][\mathrm{Cl^-}]\)",
    r"\(\therefore [\mathrm{Ag^+}] = \frac{1.8 \times 10^{-10}}{10^{-1}} = 1.8 \times 10^{-9}\) M",
    r"and \(K_{sp(PbCl_2)} = [\mathrm{Pb^{++}}][\mathrm{Cl^-}]^2\)",
    r"\(\therefore [\mathrm{Pb^{++}}] = \frac{1.7 \times 10^{-5}}{10^{-1} \times 10^{-1}} = 1.7 \times 10^{-3}\) M"))

q(103, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following structures is the most preferred and hence of lowest energy for \(\mathrm{SO_3}\)?"),
  [dict(label="A", body=img(103, 17, (690, 1230, 800, 1345), "sulfur bonded by single bonds to four oxygen atoms with lone pairs")),
   dict(label="B", body=img(103, 17, (910, 1235, 1030, 1340), "SO3 drawn with three S=O double bonds")),
   dict(label="C", body=img(103, 17, (690, 1340, 800, 1435), "sulfur with one double-bonded oxygen on top and two single-bonded oxygens")),
   dict(label="D", body=img(103, 17, (910, 1352, 1030, 1435), "sulfur with two oxygens attached by double bonds"))],
  ["B"],
  p(img(103, 18, (115, 72, 220, 205), "SO3 with three S=O double bonds"),
    "has maximum no. of covalent bonds."))

at(18)

q(104, "Chemical Kinetics",
  p("The unit of rate constant for a zero order reaction is"),
  opts(r"\(\mathrm{L^2\ mol^{-2}\ s^{-1}}\)", r"\(\mathrm{s^{-1}}\)", r"\(\mathrm{mol\ L^{-1}\ s^{-1}}\)", r"\(\mathrm{L\ mol^{-1}\ s^{-1}}\)"),
  ["C"],
  p("For zero order reaction,", r"Rate = K \(\cdot\) [Reactant]<sup>0</sup>", r"\(\therefore\) Rate = K",
    r"\(\therefore\) Unit of K is \(\mathrm{mol\ L^{-1}\ s^{-1}}\)"))

q(105, "Electrochemistry",
  p(r"A solution contains \(\mathrm{Fe^{2+}}\), \(\mathrm{Fe^{3+}}\) and \(\mathrm{I^-}\) ions. This solution was treated with iodine at 35°C. E° for \(\mathrm{Fe^{3+}/Fe^{2+}}\) is +0.77 V and E° for \(\mathrm{I_2/2I^-}\) = 0.536 V. The favourable redox reaction is"),
  opts(r"\(\mathrm{I^-}\) will be oxidised to \(\mathrm{I_2}\)", r"\(\mathrm{Fe^{2+}}\) will be oxidised to \(\mathrm{Fe^{3+}}\)",
       r"\(\mathrm{I_2}\) will be reduced to \(\mathrm{I^-}\)", "There will be no redox reaction"),
  ["A"],
  p(r"For \(\mathrm{I^-} \rightarrow \mathrm{I_2}\); the value of E° is +ve.", "So, it is favourable redox reaction."))

q(106, "Solutions",
  p(r"200 mL of an aqueous solution of a protein contains its 1.26 g. The Osmotic pressure of this solution at 300 K is found to be \(2.57 \times 10^{-3}\) bar. The molar mass of protein will be (R = 0.083 L bar mol\(^{-1}\) K\(^{-1}\))"),
  opts(r"31011 g mol\(^{-1}\)", r"61038 g mol\(^{-1}\)", r"51022 g mol\(^{-1}\)", r"122044 g mol\(^{-1}\)"),
  ["B"],
  p(r"\(\because \pi = \frac{w \times 1000}{M \times V} \times R \times T\)",
    r"\(\therefore M = \frac{w \times 1000}{\pi \times V} \times R \times T\)",
    r"\(= \frac{1.26 \times 1000 \times 0.083 \times 300}{2.57 \times 10^{-3} \times 200} = 61038\) g mol\(^{-1}\)"))

q(107, "Chemical Kinetics",
  p(r"The rate of the reaction", r"\[2\mathrm{N_2O_5} \longrightarrow 4\mathrm{NO_2} + \mathrm{O_2}\]",
    "can be written in three ways :",
    r"\[\frac{-d[\mathrm{N_2O_5}]}{dt} = k[\mathrm{N_2O_5}]\]",
    r"\[\frac{d[\mathrm{NO_2}]}{dt} = k'[\mathrm{N_2O_5}]\]",
    r"\[\frac{d[\mathrm{O_2}]}{dt} = k''[\mathrm{N_2O_5}]\]",
    "The relationship between k and k′ and between k and k″ are"),
  opts(r"\(k' = 2k;\ k'' = 2k\)", r"\(k' = k;\ k'' = k\)", r"\(k' = 2k;\ k'' = k\)", r"\(k' = 2k;\ k'' = k/2\)"),
  ["D"],
  p(r"Rate \(= -\frac{1}{2}\frac{d[\mathrm{N_2O_5}]}{dt} = \frac{1}{4}\frac{d[\mathrm{NO_2}]}{dt} = \frac{d[\mathrm{O_2}]}{dt}\)",
    r"\(\therefore 2k = k' = 4k''\)"),
  note="The printed working '2k = k′ = 4k″' defines k with the rate as written; with -d[N2O5]/dt = k[N2O5] this gives k′ = 2k and k″ = k/2, matching the printed answer (4).")

q(108, "Chemical Kinetics",
  p("The half life of a substance in a certain enzyme - catalysed reaction is 138 s. The time required for the concentration of the substance to fall from 1.28 mg L<sup>−1</sup> to 0.04 mg L<sup>−1</sup> is"),
  opts("690 s", "276 s", "414 s", "552 s"),
  ["A"],
  p("∵ Fall from 1.28 mg L<sup>−1</sup> to 0.04 mg L<sup>−1</sup> involves five half-lives.",
    r"\(\therefore\) Time required = 5 \(\times\) t<sub>1/2</sub> = 5 \(\times\) 138 s = 690 s"))

q(109, "Coordination Compounds",
  p("Which of the following complex compounds will exhibit highest paramagnetic behaviour?",
    "(At. No. Ti = 22, Cr = 24, Co = 27, Zn = 30)"),
  opts(r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Zn(NH_3)_6]^{2+}}\)",
       r"\(\mathrm{[Ti(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\)"),
  ["D"],
  p(r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\) has 3 unpaired e<sup>−</sup>"))

q(110, "Chemical Bonding and Molecular Structure",
  p("A solid compound XY has NaCl structure. If the radius of the cation is 100 pm, the radius of the anion (Y<sup>−</sup>) will be"),
  opts("241.5 pm", "165.7 pm", "275.1 pm", "322.5 pm"),
  ["A"],
  p("For NaCl structure,", r"\(\frac{X^+}{Y^-} = 0.414\)",
    r"\(\therefore Y^- = \frac{100}{0.414} = 241.5\) pm"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

at(19)

q(111, "Biomolecules",
  p("Which of the following is <b>not</b> a fat soluble vitamin?"),
  opts("Vitamin E", "Vitamin A", "Vitamin B complex", "Vitamin D"),
  ["C"], None)

q(112, "Amines",
  p("Which of the following compounds is most basic?"),
  [dict(label="A", body=img(112, 19, (155, 495, 350, 575), "acetanilide, benzene ring attached to NH-COCH3")),
   dict(label="B", body=img(112, 19, (155, 580, 290, 645), "aniline, benzene ring attached to NH2")),
   dict(label="C", body=img(112, 19, (155, 645, 340, 710), "4-nitroaniline, O2N-C6H4-NH2")),
   dict(label="D", body=img(112, 19, (155, 715, 320, 785), "benzylamine, benzene ring attached to CH2NH2"))],
  ["D"],
  p("Lone pair of N does not involve in resonance with benzene ring."))

q(113, "Some Basic Concepts of Chemistry",
  p("Which has the maximum number of molecules among the following?"),
  opts(r"8 g \(\mathrm{H_2}\)", r"64 g \(\mathrm{SO_2}\)", r"44 g \(\mathrm{CO_2}\)", r"48 g \(\mathrm{O_3}\)"),
  ["A"],
  p(r"64 g \(\mathrm{SO_2}\) \(\Rightarrow\) 1 mole \(\mathrm{SO_2}\) \(\Rightarrow\) \(N_A\) molecules",
    r"44 g \(\mathrm{CO_2}\) \(\Rightarrow\) 1 mole \(\mathrm{CO_2}\) \(\Rightarrow\) \(N_A\) molecules",
    r"48 g \(\mathrm{O_3}\) \(\Rightarrow\) 1 mole \(\mathrm{O_3}\) \(\Rightarrow\) \(N_A\) molecules",
    r"8 g \(\mathrm{H_2}\) \(\Rightarrow\) 4 mole \(\mathrm{H_2}\) \(\Rightarrow\) \(4 \times N_A\) molecules"))

q(114, "Aldehydes, Ketones and Carboxylic Acids",
  p("Match the compounds given in List-I with List-II and select the suitable option using the code given below.",
    """<table><thead><tr><th>List-I</th><th>List-II</th></tr></thead><tbody>
<tr><td>a. Benzaldehyde</td><td>(i) Phenolphthalein</td></tr>
<tr><td>b. Phthalic anhydride</td><td>(ii) Benzoin condensation</td></tr>
<tr><td>c. Phenyl benzoate</td><td>(iii) Oil of wintergreen</td></tr>
<tr><td>d. Methyl salicylate</td><td>(iv) Fries rearrangement</td></tr></tbody></table>"""),
  opts("a(ii), b(iii), c(iv), d(i)", "a(ii), b(i), c(iv), d(iii)", "a(iv), b(i), c(iii), d(ii)", "a(iv), b(ii), c(iii), d(i)"),
  ["B"], None)

q(115, "Classification of Elements and Periodicity in Properties",
  p(r"What is the value of electron gain enthalpy of \(\mathrm{Na^+}\) if \(\mathrm{IE_1}\) of Na = 5.1 eV?"),
  opts("+2.55 eV", "+10.2 eV", "–5.1 eV", "–10.2 eV"),
  ["C"], p("Electron gain enthalpy is reverse of ionisation energy."))

q(116, "Coordination Compounds",
  p("Which of the following carbonyls will have the strongest C – O bond?"),
  opts(r"\(\mathrm{V(CO)_6^-}\)", r"\(\mathrm{Fe(CO)_5}\)", r"\(\mathrm{Mn(CO)_6^+}\)", r"\(\mathrm{Cr(CO)_6}\)"),
  ["C"], None)

q(117, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The order of reactivity of phenyl magnesium bromide (PhMgBr) with the following compounds :",
    img(117, 19, (690, 880, 1080, 950), "three carbonyl compounds: I acetaldehyde CH3-CHO, II acetone (CH3)2C=O, III benzophenone Ph2C=O")),
  opts("I > III > II", "I > II > III", "III > II > I", "II > I > III"),
  ["B"], p("Electron density increases from I to III on carbonyl carbon."))

q(118, "Chemical Bonding and Molecular Structure",
  p("The pairs of species of oxygen and their magnetic behaviours are noted below. Which of the following presents the correct description?"),
  opts(r"\(\mathrm{O_2^+, O_2}\) – Both paramagnetic", r"\(\mathrm{O, O_2^{2-}}\) – Both paramagnetic",
       r"\(\mathrm{O_2^-, O_2^{2-}}\) – Both diamagnetic", r"\(\mathrm{O^+, O_2^{2-}}\) – Both paramagnetic"),
  ["A"],
  p(r"The molecular orbital configurations of \(\mathrm{O_2^+}\), \(\mathrm{O_2^-}\), \(\mathrm{O_2^{2-}}\) and \(\mathrm{O_2}\) are",
    r"\(\mathrm{O_2^+}\) : \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, \pi 2p_x^2 = \pi 2p_y^2, \pi^* 2p_x^1 = \pi^* 2p_y^0\)",
    r"\(\mathrm{O_2^-}\) : \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, \pi 2p_x^2 = \pi 2p_y^2, \pi^* 2p_x^2 = \pi^* 2p_y^1\)",
    r"\(\mathrm{O_2^{2-}}\) : \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, \pi 2p_x^2 = \pi 2p_y^2, \pi^* 2p_x^2 = \pi^* 2p_y^2\)",
    r"\(\mathrm{O_2}\) : \(\sigma 1s^2, \sigma^* 1s^2, \sigma 2s^2, \sigma^* 2s^2, \sigma 2p_z^2, \pi 2p_x^2 = \pi 2p_y^2, \pi^* 2p_x^1 = \pi^* 2p_y^1\)",
    "And the electronic configurations of O and O<sup>+</sup> are",
    r"O : \(1s^2\, 2s^2\, 2p_x^2\, 2p_y^1\, 2p_z^1\)",
    r"O<sup>+</sup> : \(1s^2\, 2s^2\, 2p_x^1\, 2p_y^1\, 2p_z^1\)"))

at(20)

q(119, "Structure of Atom",
  p("According to the Bohr Theory, which of the following transitions in the hydrogen atom will give rise to the <b>least energetic</b> photon?"),
  opts("n = 6 to n = 5", "n = 5 to n = 3", "n = 6 to n = 1", "n = 5 to n = 4"),
  ["A"],
  p(r"\(\Delta E \propto \left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\), where \(n_2 > n_1\)",
    r"\(\therefore\) n = 6 to n = 5 will give least energetic photon."))

q(120, "Haloalkanes and Haloarenes",
  p("Consider the reactions :",
    r"(i) \((\mathrm{CH_3})_2\mathrm{CH-CH_2Br} \xrightarrow{\mathrm{C_2H_5OH}} (\mathrm{CH_3})_2\mathrm{CH-CH_2OC_2H_5} + \mathrm{HBr}\)",
    r"(ii) \((\mathrm{CH_3})_2\mathrm{CH-CH_2Br} \xrightarrow{\mathrm{C_2H_5O^-}} (\mathrm{CH_3})_2\mathrm{CH-CH_2OC_2H_5} + \mathrm{Br^-}\)",
    "The mechanisms of reactions (i) and (ii) are respectively"),
  opts(r"S<sub>N</sub>2 and S<sub>N</sub>2", r"S<sub>N</sub>2 and S<sub>N</sub>1", r"S<sub>N</sub>1 and S<sub>N</sub>2", r"S<sub>N</sub>1 and S<sub>N</sub>1"),
  ["A"],
  p(r"The product formed according to S<sub>N</sub>2 mechanism in both the reactions."))

paper.save()
