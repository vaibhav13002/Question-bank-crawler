"""27 Jan 2024 Shift 2, Chemistry (Q31-Q60), from Career Point's whole-paper PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-27-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(9)

q(31, "Coordination Compounds",
  p(r"Identify from the following species in which d<sup>2</sup>sp<sup>3</sup> hybridization is shown by central atom :"),
  opts(r"\(\mathrm{BrF_5}\)", r"\(\mathrm{SF_6}\)", r"\(\mathrm{[Pt(Cl_4)]^{2-}}\)", r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)"),
  ["D"],
  p(r"\(\mathrm{Co^{3+}}\) : 3d<sup>6</sup>4s<sup>0</sup>",
    "Pairing will take place and hybridization will be d<sup>2</sup>sp<sup>3</sup>."))

q(32, "Biomolecules",
  p("Which structure of protein remains intact after coagulation of egg white on boiling?"),
  opts("Tertiary", "Quaternary", "Secondary", "Primary"),
  ["D"],
  p("Primary structure of protein remains intact (it represents the sequence of amino acids)."))

q(33, "The d- and f-Block Elements",
  p("Choose the correct option having all the elements with d<sup>10</sup> electronic configuration from the following :"),
  opts("<sup>27</sup>Co, <sup>28</sup>Ni, <sup>26</sup>Fe, <sup>24</sup>Cr",
       "<sup>46</sup>Pd, <sup>28</sup>Ni, <sup>26</sup>Fe, <sup>24</sup>Cr",
       "<sup>29</sup>Cu, <sup>30</sup>Zn, <sup>48</sup>Cd, <sup>47</sup>Ag",
       "<sup>28</sup>Ni, <sup>24</sup>Cr, <sup>26</sup>Fe, <sup>29</sup>Cu"),
  ["C"],
  p("Cu : 4s<sup>1</sup> 3d<sup>10</sup>",
    "Zn : 4s<sup>2</sup>3d<sup>10</sup>",
    "Cd : 5s<sup>2</sup>4d<sup>10</sup>",
    "Ag : 5s<sup>1</sup>4d<sup>10</sup>"))

at(10)

q(34, "Alcohols, Phenols and Ethers",
  p("The final product A, formed in the following reaction sequence is",
    r"\[\mathrm{Ph-CH=CH_2}\xrightarrow[\text{(iii) HBr, (iv) Mg, ether, then HCHO/H}_3\text{O}^+]{\text{(i) BH}_3\text{, (ii) H}_2\text{O}_2\text{, }^{\ominus}\text{OH}}\mathrm{A}\]"),
  opts(r"\(\mathrm{Ph-CH_2-CH_2-CH_3}\)",
       r"\(\mathrm{Ph-CH(CH_3)-CH_3}\)",
       r"\(\mathrm{Ph-CH_2-CH_2-CH_2-OH}\)",
       r"\(\mathrm{Ph-CH(CH_2OH)-CH_3}\)"),
  ["C"],
  p(img(34, 10, (185, 470, 650, 775), "styrene with BH3 then H2O2/OH- gives Ph-CH2-CH2-OH; HBr gives Ph-CH2-CH2-Br; Mg, ether then HCHO/H3O+ gives Ph-CH2-CH2-CH2-OH (A)"),
    "Option (3) is correct."))

q(35, "The p-Block Elements",
  p("Given below are two statements :",
    r"<strong>Statement (I) :</strong> Oxygen being the first member of group 16 exhibits only –2 oxidation state.",
    r"<strong>Statement (II) :</strong> Down the group 16 stability of +4 oxidation state decreases and +6 oxidation state increases.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are incorrect",
       "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are correct"),
  ["B"],
  p("Oxygen can show other oxidation states apart from (–2).",
    "Stability of +6 oxidation state decreases down the group due to inert pair effect.",
    "Both Statement I and Statement II are incorrect."))

q(36, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Bond line formula of \(\mathrm{HOCH(CN)_2}\) is :"),
  opts(img(36, 10, (212, 1190, 372, 1243), "HO-CH attached to two C≡N groups"),
       img(36, 10, (646, 1188, 788, 1250), "HO-CH attached to two CN groups"),
       img(36, 10, (212, 1243, 314, 1337), "C bearing H on top, HO line, and two CN groups"),
       img(36, 10, (644, 1253, 728, 1337), "bond-line: carbon with OH up and two CN branches down")),
  ["D"],
  p("Bond line representation does not include representation of H-atoms."))

at(11)

q(37, "Haloalkanes and Haloarenes",
  p(r"Which among the following halide/s will not show \(\mathrm{S_N1}\) reaction ?",
    r"(A) \(\mathrm{H_2C=CH-CH_2Cl}\)",
    r"(B) \(\mathrm{CH_3-CH=CH-Cl}\)",
    "(C) " + img(37, 11, (215, 160, 392, 264), "benzyl chloride, C6H5-CH2-Cl"),
    "(D) " + img(37, 11, (650, 186, 796, 247), "(CH3)2CH-Cl"),
    "Choose the <strong>most appropriate</strong> answer form the options given below :"),
  opts("(B) and (C) only", "(B) only", "(A) and (B) only", "(A), (B) and (D) only"),
  ["B"],
  p(r"Vinyl halide will not show \(\mathrm{S_N1}\) reaction, due to very less stability of carbocation formed and partial double bond character in C – Cl bond."))

q(38, "Surface Chemistry",
  p("Identify the incorrect pair from the following:"),
  opts(r"Polythene preparation – \(\mathrm{TiCl_4, Al(CH_3)_3}\)", "Haber process - Iron",
       r"Wacker process – \(\mathrm{PtCl_2}\)", "Photography - AgBr"),
  ["C"],
  p(r"Wacker process – \(\mathrm{PdCl_2, CuCl_2}\)"))

q(39, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The molecular formula of second homologue in the homologous series of mono carboxylic acids is ____."),
  opts(r"\(\mathrm{CH_2O}\)", r"\(\mathrm{C_2H_4O_2}\)", r"\(\mathrm{C_3H_6O_2}\)", r"\(\mathrm{C_2H_2O_2}\)"),
  ["B"],
  p(r"Second homologue : \(\mathrm{CH_3COOH}\)", r"\(\mathrm{= C_2H_4O_2}\)"))

q(40, "Amines",
  p("Identify B formed in the reaction",
    r"\[\mathrm{Cl-(CH_2)_4-Cl}\xrightarrow{\text{excess NH}_3}\mathrm{A}\xrightarrow{\text{NaOH}}\mathrm{B + H_2O + NaCl}\]"),
  opts(img(40, 11, (215, 836, 296, 1008), "two pyrrolidine rings joined N-N"),
       r"\(\mathrm{\overset{-}{Cl}\overset{+}{N}H_3-(CH_2)_4-\overset{+}{N}H_3Cl^{-}}\)",
       img(40, 11, (215, 1004, 296, 1080), "pyrrolidine (five-membered ring with NH)"),
       r"\(\mathrm{H_2N-(CH_2)_4-NH_2}\)"),
  ["D"],
  p(r"A : \(\mathrm{Cl^{-}\,\overset{+}{N}H_3-(CH_2)_4-\overset{+}{N}H_3\,Cl^{-}}\)",
    r"B : \(\mathrm{H_2N-(CH_2)_4-NH_2}\)"))

q(41, "Hydrocarbons",
  p("The incorrect statement regarding conformations of ethane is:"),
  opts("Ethane has infinite number of conformations", "Eclipsed conformation is the most stable conformation",
       "The conformations of ethane are interconvertible to one-another", "The dihedral angle in staggered conformation is 60°"),
  ["B"],
  p("Staggered conformation is most stable", r"\(\Rightarrow\) Option (2) is incorrect"))

at(12)

q(42, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The technique used for purification of steam volatile water immiscible substances is:"),
  opts("Steam distillation", "Distillation", "Fractional distillation under reduced pressure", "Fractional distillation"),
  ["A"],
  p("Steam distillation is used for purification of steam volatile water immiscible substances."))

q(43, "Solutions",
  p("The quantity which changes with temperature is:"),
  opts("Molarity", "Molality", "Mass percentage", "Mole fraction"),
  ["A"],
  p("Formula of molarity includes volume which depends upon temperature."))

q(44, "Redox Reactions",
  p("Which of the following cannot function as an oxidising agent?"),
  opts(r"\(\mathrm{N^{3-}}\)", r"\(\mathrm{SO_4^{2-}}\)", r"\(\mathrm{MnO_4^{-}}\)", r"\(\mathrm{BrO_3^{-}}\)"),
  ["A"],
  p(r"Nitrogen is present in its lowest oxidation state in \(\mathrm{N^{3-}}\)."))

q(45, "Alcohols, Phenols and Ethers",
  p("Major product formed in the following reaction is a mixture of:",
    img(45, 12, (185, 583, 585, 695), "cyclohexyl tert-butyl ether, C6H11-O-C(CH3)3, reacting with HI to give the major product")),
  opts(img(45, 12, (215, 695, 448, 826), "cyclohexanol and (CH3)3COH"),
       img(45, 12, (645, 690, 862, 826), "cyclohexanol and (CH3)3C-I"),
       img(45, 12, (215, 826, 448, 954), "iodocyclohexane and (CH3)3COH"),
       img(45, 12, (648, 826, 852, 954), "iodocyclohexane and (CH3)3CCl")),
  ["B"],
  p(img(45, 12, (188, 983, 482, 1194), "cyclohexyl tert-butyl ether with HI gives cyclohexanol + (CH3)3C-I")))

q(46, "Practical Chemistry",
  p("Phenolic group can be identified by a positive:"),
  opts("Lucas test", "Carbylamine test", "Tollen’s test", "Phthalein dye test"),
  ["D"],
  p("Phenolic group is identified by phthalein dye test."))

at(13)

q(47, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The order of relative stability of the contributing structure is :",
    img(47, 13, (184, 142, 606, 382), "resonance structures of acrolein: I CH2=CH-CH=O, II CH2(+)-CH=CH-O(-), III CH2(-)-CH=CH-O(+)"),
    "Choose the correct answer from the options given below:"),
  opts("III > II > I", "I > II > III", "II > I > III", "I = II = III"),
  ["B"],
  p("In structure I, octet of every element is complete."))

q(48, "Alcohols, Phenols and Ethers",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I (Reaction)</th><th></th><th>List-II (Reagent (s))</th></tr>"
    "<tr><td>(A)</td><td>" + img(48, 13, (274, 562, 589, 688), "phenol to salicylic acid (o-hydroxybenzoic acid)") + r"</td><td>(I)</td><td>\(\mathrm{Na_2Cr_2O_7, H_2SO_4}\)</td></tr>"
    "<tr><td>(B)</td><td>" + img(48, 13, (274, 690, 589, 818), "phenol to salicylaldehyde (o-hydroxybenzaldehyde)") + r"</td><td>(II)</td><td>(i) NaOH<br>(ii) \(\mathrm{CH_3Cl}\)</td></tr>"
    "<tr><td>(C)</td><td>" + img(48, 13, (274, 820, 589, 988), "phenol to p-benzoquinone") + r"</td><td>(III)</td><td>(i) NaOH, \(\mathrm{CHCl_3}\)<br>(ii) NaOH<br>(iii) HCl</td></tr>"
    "<tr><td>(D)</td><td>" + img(48, 13, (274, 990, 589, 1120), "phenol to anisole (methoxybenzene)") + r"</td><td>(IV)</td><td>(i) NaOH<br>(ii) \(\mathrm{CO_2}\)<br>(iii) HCl</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(IV); (B)-(I); (C)-(III); (D)-(II)", "(A)-(IV); (B)-(III); (C)-(I); (D)-(II)",
       "(A)-(II); (B)-(III); (C)-(I); (D)-(IV)", "(A)-(II); (B)-(I); (C)-(III); (D)-(IV)"),
  ["B"],
  p(r"(A) Kolbe reaction in presence of NaOH; \(\mathrm{CO_2}\) and HCl.",
    "(B) Reimer-Tiemann reaction",
    "(C) Oxidation of phenol",
    "(D) Williamson ether synthesis"))

at(14)

q(49, "The d- and f-Block Elements",
  p("Given below are two statements:",
    r"<strong>Statement (I) :</strong> In the Lanthanoids, the formation \(\mathrm{Ce^{+4}}\) is favoured by its noble gas configuration.",
    r"<strong>Statement (II) :</strong> \(\mathrm{Ce^{+4}}\) is a strong oxidant reverting to the common +3 state.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["D"],
  p(r"\(\mathrm{Ce_{58}}\) = [Xe] 6s<sup>2</sup>5d<sup>1</sup>4f<sup>1</sup>",
    r"\(\mathrm{Ce^{4+}}\) = [Xe] 6s<sup>0</sup>5d<sup>0</sup>4f<sup>0</sup>",
    r"\(E^0_{\mathrm{Ce^{4+}/Ce^{3+}}}\) is very high",
    r"\(E^0_{\mathrm{Ce^{4+}/Ce^{3+}}} = 1.74\) V",
    "Both statement I and statement II are true."))

q(50, "Electrochemistry",
  p("Which of the following statements is not correct about rusting of iron?"),
  opts(r"Dissolved acidic oxides \(\mathrm{SO_2, NO_2}\) in water act as catalyst in the process of rusting.",
       "Rusting of iron is envisaged as setting up of electrochemical cell on the surface of iron object.",
       "When pH lies above 9 or 10, rusting of iron does not take place.",
       "Coating of iron surface by tin prevents rusting, even if the tin coating is peeling off."),
  ["D"],
  p("If Tin coating is peeling off, then rusting of iron will take place as contact of iron with air will take place."))

q(51, "Chemical Kinetics",
  p(r"Time required for completion of 99.9% of a First order reaction is ______ times of half life (\(t_{1/2}\)) of the reaction."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(t_{99.9} = \frac{2.303}{K}\log\left(\frac{100}{0.1}\right)\)",
    r"\(= \frac{2.303}{K}\log 1000\)",
    r"\(t_{50} = \frac{2.303}{K}\log 2\)",
    r"\(\frac{t_{99.9}}{t_{50}} = \frac{3}{0.3} = 10\)"))

q(52, "Amines",
  p(r"9.3 g of aniline is subjected to reaction with excess of acetic anhydride to prepare acetanilide. The mass of acetanilide produced if the reaction is 100% completed is ______ \(\times 10^{-1}\) g.",
    r"(Given molar mass in g mol<sup>–1</sup> N : 14, O : 16, C : 12, H : 1)"),
  [], {"value": 135, "tolerance": 0},
  p(img(52, 14, (185, 1176, 666, 1306), "aniline + acetic anhydride gives acetanilide C6H5-NH-CO-CH3"),
    r"Moles of aniline \(= \frac{9.3}{93} = 0.1\)",
    r"Mass of acetanilide \(= (0.1) \times 135\)",
    r"\(= 13.5 = 135 \times 10^{-1}\) gm"))

at(15)

q(53, "Some Basic Concepts of Chemistry",
  p(r"Volume of 3 M NaOH (formula weight 40 g mol<sup>–1</sup>) which can be prepared from 84 g of NaOH is _____ \(\times 10^{-1}\) dm<sup>3</sup>."),
  [], {"value": 7, "tolerance": 0},
  p(r"Moles of NaOH \(= \frac{84}{40} = 2.1\)",
    r"Volume \(= \frac{\text{Moles}}{\text{Molarity}} = \frac{2.1}{3} = 0.7 = 7 \times 10^{-1}\)"))

q(54, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Total number of compound with Chiral carbon atoms from following is ____.",
    img(54, 15, (185, 310, 412, 414), "2-methylcyclohexanone and cyclopentane-1,3-dione"),
    r"\(\mathrm{CH_3-CH_2-CH(NO_2)-COOH}\)",
    r"\(\mathrm{CH_3-CH_2-CHBr-CH_2-CH_3}\)",
    r"\(\mathrm{CH_3-CH(I)-CH_2-NO_2}\)",
    r"\(\mathrm{CH_3-CH_2-CH(OH)-CH_2OH}\)",
    r"\(\mathrm{CH_3-CH(I)-CH(I)-C_2H_5}\)"),
  [], {"value": 5, "tolerance": 0},
  p("Compounds with chiral carbon are",
    img(54, 15, (185, 643, 372, 1077), "chiral carbons starred in 2-methylcyclohexanone, CH3CH2CH(NO2)COOH, CH3CH(I)CH2NO2, CH3CH2CH(OH)CH2OH and CH3CH(I)CH(I)C2H5")))

q(55, "Chemical Bonding and Molecular Structure",
  p("The number of non-polar molecules from the following is ______.",
    r"\(\mathrm{HF, H_2O, SO_2, H_2, CO_2, CH_4, NH_3, HCl, CHCl_3, BF_3}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{H_2; CO_2; CH_4; BF_3}\)"))

q(56, "Thermodynamics",
  p(r"For a certain thermochemical reaction M \(\rightarrow\) N at T = 400 K, \(\Delta H^\circ = 77.2\) kJ mol<sup>–1</sup>, \(\Delta S = 122\) JK<sup>–1</sup>, log equilibrium constant (log K) is - _________ \(\times 10^{-1}\)."),
  [], {"value": 37, "tolerance": 0},
  p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    r"\(= (77.2 \times 1000) - 400(122)\)",
    r"\(= 77200 - 48800\)",
    r"\(= 28400\)",
    r"\(\Delta G^\circ = -(2.303)(8.314)(400)\log K\)",
    r"\(\log K = -3.708\)",
    r"\(= -37.08 \times 10^{-1}\)",
    r"\(= 37\)"))

at(16)

q(57, "Electrochemistry",
  p(r"The hydrogen electrode is dipped in a solution of pH = 3 at 25°C. The potential of the electrode will be – _______ \(\times 10^{-2}\) V. \(\left(\frac{2.303RT}{F} = 0.059\text{ V}\right)\)"),
  [], {"value": 18, "tolerance": 0},
  p(r"\(\mathrm{2H^+ + 2e^- \longrightarrow H_2}\)",
    r"\(E_{cell} = 0 + \frac{0.059}{2}\log[\mathrm{H^+}]^2\)",
    r"\(= +0.059(\log[\mathrm{H^+}])\)",
    r"\(= -0.059 \times \text{pH}\)",
    r"\(= -0.059 \times 3\)",
    r"\(= -0.177\) V",
    r"\(= -17.7 \times 10^{-2}\) V",
    "Nearest integer = 18"))

q(58, "Structure of Atom",
  p(r"Total number of ions from the following with noble gas configuration is ___________.",
    r"\(\mathrm{Sr^{2+}}\) (z = 38), \(\mathrm{Cs^{+}}\) (z = 55), \(\mathrm{La^{2+}}\) (z = 57), \(\mathrm{Pb^{2+}}\) (z = 82), \(\mathrm{Yb^{2+}}\) (z = 70) and \(\mathrm{Fe^{2+}}\) (z = 26)"),
  [], {"value": 3, "tolerance": 0},
  p("Species with noble gas configuration;",
    r"\(\mathrm{Sr^{2+}; Cs^{+}; Yb^{2+}}\)"),
  status="NEEDS_REVIEW",
  note="Check NTA's final key and set the answer to it. Strictly only Sr2+ ([Kr]) and Cs+ ([Xe]) are isoelectronic with a noble gas, which gives 2; Career Point's 3 also counts Yb2+ ([Xe]4f14, all shells filled with an outer 5s2 5p6 octet). La2+ ([Xe]5d1), Pb2+ ([Xe]4f14 5d10 6s2) and Fe2+ ([Ar]3d6) are not noble-gas-like on either reading. Printed 3 kept until checked.")

q(59, "Coordination Compounds",
  p(r"The Spin only magnetic moment value of square planar complex \(\mathrm{[Pt(NH_3)_2Cl(NH_2CH_3)]Cl}\) is __________ B.M. (Nearest integer)",
    "(Given atomic number for Pt = 78)"),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{Pt^{2+}}\) : 5d<sup>8</sup> 6s<sup>0</sup>",
    "Pairing will take place and hence number of unpaired electrons = 0."))

q(60, "Redox Reactions",
  p(r"1 mole of PbS is oxidised by “X” moles of \(\mathrm{O_3}\) to get “Y” moles of \(\mathrm{O_2}\). X + Y = _________."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\mathrm{PbS + 4O_3 \longrightarrow PbSO_4 + 4O_2}\)",
    "X = 4", "Y = 4", "( X + Y) = 8"))

paper.save()
