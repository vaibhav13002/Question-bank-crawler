"""NEET (UG) 2018, code QQ, Chemistry (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-cqq-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "The p-Block Elements",
  p("Which of the following statements is not true for halogens ?"),
  opts("All form monobasic oxyacids", "Chlorine has the highest electron gain enthalpy",
       "All but fluorine show positive oxidation states", "All are oxidizing agents"),
  ["A"],
  p(r"However HOF is the only known oxyacid of fluorine but it is unstable at room temperature forming HF and \(\mathrm{O_2}\). So we can say that all halogens except fluorine form monobasic oxyacids."))

q(2, "Classification of Elements and Periodicity in Properties",
  p("The correct order of atomic radii in group 13 elements is"),
  opts(r"\(\mathrm{B \lt Al \lt In \lt Ga \lt Tl}\)", r"\(\mathrm{B \lt Ga \lt Al \lt In \lt Tl}\)", r"\(\mathrm{B \lt Ga \lt Al \lt Tl \lt In}\)", r"\(\mathrm{B \lt Al \lt Ga \lt In \lt Tl}\)"),
  ["B"],
  p(r"The correct order of atomic radii in group 13 elements is : \(\mathrm{B \lt Ga \lt Al \lt In \lt Tl}\)"))

q(3, "Chemical Bonding and Molecular Structure",
  p(r"In the structure of \(\mathrm{ClF_3}\), the number of lone pairs of electrons on central atom 'Cl' is :"),
  opts("one", "Three", "four", "two"),
  ["D"],
  p(img(3, 2, (170, 1070, 510, 1215), "structure of ClF3, type AB3L2, with chlorine at the centre bonded to three fluorines and carrying two lone pairs"),
    "The number of lone pairs of electrons on central atom 'Cl' is 2."))

at(3)

q(4, "Redox Reactions",
  p("The correct order of N-compounds in its decreasing order of oxidation states is"),
  opts(r"\(\mathrm{HNO_3, NO, N_2, NH_4Cl}\)", r"\(\mathrm{NH_4Cl, N_2, NO, HNO_3}\)",
       r"\(\mathrm{HNO_3, NH_4Cl, NO, N_2}\)", r"\(\mathrm{HNO_3, NO, NH_4Cl, N_2}\)"),
  ["A"],
  p(r"Decreasing order of oxidation states is : \(\mathrm{HNO_3, NO, N_2, NH_4Cl}\)",
    "Oxidation number of N:",
    r"\(\mathrm{HNO_3}\) : +5", "NO : +2", r"\(\mathrm{N_2}\) : 0", r"\(\mathrm{NH_4Cl}\) : \(-3\)"))

q(5, "The p-Block Elements",
  p(r"Which one of the following elements is unable to form \(\mathrm{MF_6^{3-}}\) ion ?"),
  opts("Ga", "In", "B", "Al"),
  ["C"],
  p("Boron does not show expansion of its octet."))

q(6, "The d- and f-Block Elements",
  p("Considering Ellingham diagram, which of the following metals can be used to reduce alumina ?"),
  opts("Fe", "Cu", "Mg", "Zn"),
  ["C"],
  p("Mg"))

q(7, "Alcohols, Phenols and Ethers",
  p(r"The compound A on treatment with Na gives B, and with \(\mathrm{PCl_5}\) gives C, B and C react together to give diethyl ether. A, B and C are in the order"),
  opts(r"\(\mathrm{C_2H_5OH, C_2H_6, C_2H_5Cl}\)", r"\(\mathrm{C_2H_5OH, C_2H_5ONa, C_2H_5Cl}\)",
       r"\(\mathrm{C_2H_5Cl, C_2H_6, C_2H_5OH}\)", r"\(\mathrm{C_2H_5OH, C_2H_5Cl, C_2H_5ONa}\)"),
  ["B"],
  p(r"A is an alcohol : \(\mathrm{R{-}OH \xrightarrow{Na} RO^-Na^+}\) and \(\mathrm{R{-}OH \xrightarrow{PCl_5} R{-}Cl}\) (\(S_N2\)).",
    r"\(\mathrm{RO^- + R{-}Cl \longrightarrow R{-}O{-}R}\)",
    r"A = \(\mathrm{CH_3CH_2OH}\)", r"B = \(\mathrm{CH_3CH_2O^-Na^+}\)", r"C = \(\mathrm{CH_3CH_2Cl}\)"))

at(4)

q(8, "Hydrocarbons",
  p("Hydrocarbon (A) reacts with bromine by substitution to form an alkyl bromide which by Wurtz reaction is converted to gaseous hydrocarbon containing less than four carbon atoms. (A) is"),
  opts(r"\(\mathrm{CH{\equiv}CH}\)", r"\(\mathrm{CH_4}\)", r"\(\mathrm{CH_3{-}CH_3}\)", r"\(\mathrm{CH_2{=}CH_2}\)"),
  ["B"],
  p(r"\(\mathrm{CH_4 \xrightarrow{Br_2} CH_3{-}Br \xrightarrow{Na/ether} CH_3{-}CH_3}\) (carbon number less than 4)",
    r"A is \(\mathrm{CH_4}\)"))

q(9, "Hydrocarbons",
  p(r"The compound \(\mathrm{C_7H_8}\) undergoes the following reaction",
    r"\(\mathrm{C_7H_8 \xrightarrow{3Cl_2/\Delta} A \xrightarrow{Br_2/Fe} B \xrightarrow{Zn/HCl} C}\)",
    "The product 'C' is"),
  opts("m-bromotoluene", "p-bromotoluene", "3-bromo-2,4,6-trichlorotoluene", "o-bromotoluene"),
  ["A"],
  p(img(9, 5, (170, 120, 1070, 315), "toluene with 3Cl2 and heat gives benzotrichloride A, which with Br2/Fe gives the meta bromo compound B, which with Zn/HCl gives m-bromotoluene"),
    r"\(\mathrm{-CCl_3}\) is a meta directing group."))

at(5)

q(10, "The p-Block Elements",
  p("Which oxide of nitrogen is not a common pollutant introduced into the atmosphere both due to natural and human activity ?"),
  opts(r"\(\mathrm{N_2O_5}\)", "NO", r"\(\mathrm{N_2O}\)", r"\(\mathrm{NO_2}\)"),
  ["A"],
  p(r"Oxide of nitrogen \(\mathrm{N_2O_5}\) is not a common pollutant introduced into the atmosphere both due to natural and human activity."))

q(11, "Equilibrium",
  p("Following solutions were prepared by mixing different volume of NaOH and HCl of different concentration. pH of which one of them will be equal to 1 ?"),
  opts(r"55 mL \(\frac{M}{10}\) HCl + 45 mL \(\frac{M}{10}\) NaOH",
       r"75 mL \(\frac{M}{5}\) HCl + 25 mL \(\frac{M}{5}\) NaOH",
       r"100 mL \(\frac{M}{10}\) HCl + 100 mL \(\frac{M}{10}\) NaOH",
       r"60 mL \(\frac{M}{10}\) HCl + 40 mL \(\frac{M}{10}\) NaOH"),
  ["B"],
  p(r"60 mL M/10 HCl + 40 mL M/10 NaOH: \([\mathrm{H^+}] = \frac{6-4}{100} = \frac{2}{100}\), pH \(\neq\) 1",
    r"55 mL M/10 HCl + 45 mL M/10 NaOH: \([\mathrm{H^+}] = \frac{5.5-4.5}{100} = \frac{1}{100} = 10^{-2}\), pH = 2",
    r"75 mL M/5 HCl + 25 mL M/5 NaOH: \([\mathrm{H^+}] = \frac{15-5}{100} = \frac{10}{100} = 10^{-1}\), pH = 1",
    r"100 mL M/10 HCl + 100 mL M/10 NaOH: \([\mathrm{H^+}] = \frac{10-10}{200} = 0\), neutral"))

at(6)

q(12, "Chemical Kinetics",
  p("On which of the following properties does the coagulating power of an ion depend"),
  opts("The magnitude of the charge on the ion alone", "The sign of charge on the ion alone",
       "both magnitude and sign of the charge on the ion", "Size of the ion alone"),
  ["C"],
  p("both magnitude and sign of the charge on the ion"),
  note="Syllabus: Surface Chemistry (colloids), listed under Chemical Kinetics in the NEET 2026 syllabus.")

q(13, "Equilibrium",
  p(r"The solubility of \(\mathrm{BaSO_4}\) in water is \(2.42 \times 10^{-3}\ \mathrm{g\,L^{-1}}\) at 298 K. The value of its solubility product (\(K_{sp}\)) will be : (Given molar mass of \(\mathrm{BaSO_4}\) = 233 g mol<sup>-1</sup>)"),
  opts(r"\(1.08 \times 10^{-10}\ \mathrm{mol^2\,L^{-2}}\)", r"\(1.08 \times 10^{-8}\ \mathrm{mol^2\,L^{-2}}\)",
       r"\(1.08 \times 10^{-14}\ \mathrm{mol^2\,L^{-2}}\)", r"\(1.08 \times 10^{-12}\ \mathrm{mol^2\,L^{-2}}\)"),
  ["A"],
  p(r"Solubility (S) = \(\frac{2.42 \times 10^{-3}}{233} = \frac{242}{233} \times 10^{-5} = 1.039 \times 10^{-5}\)",
    r"\(K_{sp}(\mathrm{BaSO_4}) = S^2 = (1.039 \times 10^{-5})^2 = 1.0787 \times 10^{-10} = 1.08 \times 10^{-10}\) M"))

q(14, "Some Basic Concepts of Chemistry",
  p(r"Given vander Waals constant for \(\mathrm{NH_3, H_2, O_2}\) and \(\mathrm{CO_2}\) are respectively 4.17, 0.244, 1.36 and 3.59, which one of the following gases is most easily liquefied ?"),
  opts(r"\(\mathrm{NH_3}\)", r"\(\mathrm{CO_2}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{H_2}\)"),
  ["A"],
  p(r"For \(\mathrm{NH_3}\) a is high so it is most easily liquefied."))

at(7)

q(15, "The d- and f-Block Elements",
  p("Match the metal ions given in Column I with the spin magnetic moments of the ions given in Column II and assign the correct code :",
    "<table><thead><tr><th>Column I</th><th>Column II</th></tr></thead><tbody>"
    r"<tr><td>(a) \(\mathrm{Co^{3+}}\)</td><td>(i) \(\sqrt{8}\) B.M.</td></tr>"
    r"<tr><td>(b) \(\mathrm{Cr^{3+}}\)</td><td>(ii) \(\sqrt{35}\) B.M.</td></tr>"
    r"<tr><td>(c) \(\mathrm{Fe^{3+}}\)</td><td>(iii) \(\sqrt{3}\) B.M.</td></tr>"
    r"<tr><td>(d) \(\mathrm{Ni^{2+}}\)</td><td>(iv) \(\sqrt{24}\) B.M.</td></tr>"
    r"<tr><td></td><td>(v) \(\sqrt{15}\) B.M.</td></tr></tbody></table>"),
  opts("(a)-(iv), (b)-(v), (c)-(ii), (d)-(i)", "(a)-(iii), (b)-(v), (c)-(i), (d)-(ii)",
       "(a)-(iv), (b)-(i), (c)-(ii), (d)-(iii)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)"),
  ["A"],
  p(r"\(\mathrm{Co^{3+} = 3d^6}\), n = 4, \(\mu = \sqrt{24}\) B.M.",
    r"\(\mathrm{Cr^{3+} = 3d^3}\), n = 3, \(\mu = \sqrt{15}\) B.M.",
    r"\(\mathrm{Fe^{3+} = 3d^5}\), n = 5, \(\mu = \sqrt{35}\) B.M.",
    r"\(\mathrm{Ni^{2+} = 3d^8}\), n = 2, \(\mu = \sqrt{8}\) B.M."))

q(16, "Coordination Compounds",
  p(r"Iron carbonyl, \(\mathrm{Fe(CO)_5}\) is :"),
  opts("tetranuclear", "dinuclear", "trinuclear", "mononuclear"),
  ["D"],
  p(r"\(\mathrm{Fe(CO)_5}\) is mononuclear"))

q(17, "Coordination Compounds",
  p(r"The geometry and magnetic behaviour of the complex \(\mathrm{[Ni(CO)_4]}\) are :"),
  opts("square planar geometry and diamagnetic", "tetrahedral geometry and paramagnetic",
       "Square planar geometry and paramagnetic", "tetrahedral geometry and diamagnetic"),
  ["D"],
  p(r"\(\mathrm{[Ni(CO)_4]}\)",
    r"Ni = \(3d^8 4s^2 = 3d^{10} 4s^0\) : C.N. = 4",
    r"= \(sp^3\) tetrahedral geometry and diamagnetic"))

at(8)

q(18, "The d- and f-Block Elements",
  p("Which one of the following ions exhibits d-d transition and paramagnetism as well ?"),
  opts(r"\(\mathrm{CrO_4^{2-}}\)", r"\(\mathrm{MnO_4^{2-}}\)", r"\(\mathrm{MnO_4^{-}}\)", r"\(\mathrm{Cr_2O_7^{2-}}\)"),
  ["B"],
  p(r"d-d transition and paramagnetism is shown by \(\mathrm{MnO_4^{2-}}\) : \(\mathrm{Mn^{+6} = 3d^1}\)"))

q(19, "Coordination Compounds",
  p(r"The type of isomerism shown by the complex \(\mathrm{[CoCl_2(en)_2]}\) is :"),
  opts("Geometrical isomerism", "Linkage isomerism", "Ionization isomerism", "Coordination isomerism"),
  ["A"],
  p("It shows Geometrical isomerism and Optical isomerism."))

q(20, "Hydrocarbons",
  p("Identify the major products P, Q and R in the following sequence of reactions :",
    img(20, 9, (170, 148, 830, 215), "benzene reacts with CH3CH2CH2Cl and anhydrous AlCl3 to give P; P with (i) O2 and (ii) H3O+/heat gives Q + R")),
  opts(img(20, 9, (170, 215, 900, 330), "option 1: P is n-propylbenzene, Q is benzaldehyde, R is ethanol CH3CH2OH"),
       img(20, 9, (170, 330, 900, 445), "option 2: P is isopropylbenzene (cumene), Q is phenol, R is acetone CH3COCH3"),
       img(20, 9, (170, 445, 900, 540), "option 3: P is isopropylbenzene (cumene), Q is phenol, R is CH3CH(OH)CH3"),
       img(20, 9, (170, 540, 900, 655), "option 4: P is n-propylbenzene, Q is benzaldehyde, R is benzoic acid")),
  ["B"],
  p(img(20, 9, (170, 700, 900, 1100), "Friedel-Crafts alkylation gives isopropylbenzene (P) via rearrangement of the propyl cation to the isopropyl cation; oxidation with O2 gives cumene hydroperoxide, which with H3O+ gives phenol and acetone"),
    "This is a Friedel-Crafts alkylation."))

at(9)

q(21, "Biomolecules",
  p("Which of the following compounds can form a zwitterions?"),
  opts("Aniline", "Glycine", "Benzoic acid", "Acetanilide"),
  ["B"],
  p(r"\(\mathrm{HOOC{-}CH_2{-}NH_2 \longrightarrow {}^-OOC{-}CH_2{-}N^+H_3}\)", "Glycine gives the zwitter ion."))

at(10)

q(22, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following molecules represents the order of hybridization \(sp^2, sp^2, sp, sp\) from left to right atoms?"),
  opts(r"\(\mathrm{HC{\equiv}C{-}C{\equiv}CH}\)", r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_3}\)",
       r"\(\mathrm{CH_2{=}CH{-}CH{=}CH_2}\)", r"\(\mathrm{CH_2{=}CH{-}C{\equiv}CH}\)"),
  ["D"],
  p(r"\(\mathrm{CH_2{=}CH{-}C{\equiv}CH}\) : \(sp^2, sp^2, sp, sp\)",
    r"\(\mathrm{CH_3{-}CH{=}CH{-}CH_3}\) : \(sp^3, sp^2, sp^2, sp^3\)",
    r"\(\mathrm{CH{\equiv}C{-}C{\equiv}CH}\) : \(sp, sp, sp, sp\)"))

q(23, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following carbocations is expected to be most stable?"),
  opts(img(23, 10, (170, 490, 320, 625), "option 1: cyclohexadienyl cation with NO2 on a ring carbon that is part of a double bond, the positive charge on the ring carbon next to the carbon carrying Y and H"),
       img(23, 10, (380, 490, 560, 625), "option 2: cyclohexadienyl cation with the positive charge on the carbon adjacent to the C(H)(Y) carbon, NO2 on the carbon next to the charge"),
       img(23, 10, (600, 490, 760, 625), "option 3: cyclohexadienyl cation with NO2 on a double-bonded carbon, the positive charge on the carbon para to NO2 side, away from the NO2 group"),
       img(23, 10, (800, 490, 930, 625), "option 4: cyclohexadienyl cation with the positive charge on the carbon bearing NO2")),
  ["C"],
  p(img(23, 10, (165, 650, 275, 773), "the most stable carbocation, option 3")))

q(24, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Which of the following is correct with respect to \(-I\) effect of the substituents? (R = alkyl)"),
  opts(r"\(-\mathrm{NH_2} \lt -\mathrm{OR} \lt -\mathrm{F}\)", r"\(-\mathrm{NR_2} \gt -\mathrm{OR} \gt -\mathrm{F}\)",
       r"\(-\mathrm{NH_2} \gt -\mathrm{OR} \gt -\mathrm{F}\)", r"\(-\mathrm{NR_2} \lt -\mathrm{OR} \lt -\mathrm{F}\)"),
  ["A", "D"],
  p(r"Both are correct order of \(-I\) effect",
    r"\(-\mathrm{NH_2} \lt -\mathrm{OR} \lt -\mathrm{F}\)", r"\(-\mathrm{NR_2} \lt -\mathrm{OR} \lt -\mathrm{F}\)"),
  note="Resonance's key accepts both (1) and (4).")

q(25, "Chemical Bonding and Molecular Structure",
  p(r"Magnesium reacts with an element (X) to form an ionic compound. If the ground state electronic configuration of (X) is \(1s^2\,2s^2\,2p^3\), the simplest formula for this compound is :"),
  opts(r"\(\mathrm{Mg_2X_3}\)", r"\(\mathrm{Mg_3X_2}\)", r"\(\mathrm{Mg_2X}\)", r"\(\mathrm{MgX_2}\)"),
  ["B"],
  p(r"X = \(1s^2\,2s^2\,2p^3\) so it is nitrogen.", r"\(\mathrm{3Mg + N_2 \longrightarrow Mg_3N_2}\)"))

at(11)

q(26, "Chemical Bonding and Molecular Structure",
  p("Iron exhibits bcc structure at room temperature. Above 900°C, it transforms to fcc structure. The ratio of density of iron at room temperature to that at 900°C (assuming molar mass and atomic radii of iron remains constant with temperature) is :"),
  opts(r"\(\frac{\sqrt{3}}{\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{3\sqrt{3}}{4\sqrt{2}}\)", r"\(\frac{4\sqrt{3}}{3\sqrt{2}}\)"),
  ["C"],
  p(r"\(d = \frac{Z \times M}{N_A \times \text{Volume of unit cell}}\) so \(\frac{d_{bcc}}{d_{fcc}} = \left[\frac{Z_{bcc}}{Z_{fcc}} \times \left[\frac{a_{fcc}}{a_{bcc}}\right]^3\right]\)",
    r"\(\frac{d_{bcc}}{d_{fcc}} = \left[\frac{2}{4} \times \left[\frac{4R}{\sqrt{2}}\right]^3 \times \left[\frac{\sqrt{3}}{4R}\right]^3\right]\)",
    r"\(\frac{d_{bcc}}{d_{fcc}} = \frac{3\sqrt{3}}{4\sqrt{2}}\)"))

q(27, "Structure of Atom",
  p("Which one is a wrong statement?"),
  opts(r"Total orbital angular momentum of electron in 's' orbital is equal to zero.",
       r"The value of m for \(d_{z^2}\) is zero.",
       "The electronic configuration of N atom is- " + img(27, 11, (600, 615, 870, 690), "orbital box diagram of N: 1s2 and 2s2 each as paired arrows, 2px, 2py up and 2pz down"),
       "An orbital is designated by three quantum numbers while an electron in an atomis designated by four quantum numbers."),
  ["C"],
  p("According to Hund's rule."))

q(28, "Chemical Bonding and Molecular Structure",
  p(r"Consider the following species : \(\mathrm{CN^+, CN^-}\), NO and CN",
    "Which one of these will have the highest bond order?"),
  opts("NO", "CN", r"\(\mathrm{CN^+}\)", r"\(\mathrm{CN^-}\)"),
  ["D"],
  p("Species : Bond order",
    r"\(\mathrm{CN^+}\) : 2", r"\(\mathrm{CN^-}\) : 3", "NO : 2.5", "CN : 2.5"))

at(12)

q(29, "Alcohols, Phenols and Ethers",
  p("In the reaction :",
    img(29, 12, (170, 112, 600, 210), "phenol reacts with CHCl3 and NaOH to give sodium salicylaldehyde (ortho -CHO, O-Na+)"),
    "the electrophile involved is :"),
  opts(r"dichloromethyl cation \(\mathrm{\overset{\oplus}{C}HCl_2}\)", r"dichlorocarbene \(\mathrm{:CCl_2}\)",
       r"dichloromethyl anion \(\mathrm{\overset{\ominus}{C}HCl_2}\)", r"formyl cation \(\mathrm{\overset{\oplus}{C}HO}\)"),
  ["B"],
  p("This is a Reimer-Tiemann reaction. This is an electrophilic substitution reaction of phenol.",
    r"I : \(\mathrm{CHCl_3 + NaOH \longrightarrow \overset{\ominus}{C}Cl_3 + H_2O}\), then \(\mathrm{-Cl^-}\) gives \(\mathrm{:CCl_2}\) (dichlorocarbene).",
    r"Dichlorocarbene has an incomplete octate (6 electrons) and acts as an electrophile.",
    img(29, 12, (170, 860, 900, 1370), "step II: sodium phenoxide attacks :CCl2 at the ortho position to give the intermediate carrying CCl2 anion"),
    img(29, 13, (170, 85, 800, 470), "step III: the intermediate gives the o-CHCl2 phenol with water, which on hydrolysis loses water to give salicylaldehyde")))

at(13)

q(30, "Aldehydes, Ketones and Carboxylic Acids",
  p("Carboxylic acids have higher boiling points than aldehydes, ketones and even alcohols of comparable molecularmass. It is due to their :"),
  opts("Formation of intramolecular H-bonding", "Formation of intermolecular H-bonding",
       "more extensive association of carboxylic acid via vander Waals force of attraction", "formation of carboxylate ion"),
  ["B"],
  p("Carboxylic acid have higher boiling point and than aldehyde, ketones, alcohol due to formation of inter molecular H-bonding",
    img(30, 13, (170, 1018, 600, 1100), "a carboxylic acid forming a hydrogen-bonded dimer through two O-H...O bonds")))

q(31, "Alcohols, Phenols and Ethers",
  p(r"Compound A, \(\mathrm{C_8H_{10}O}\), is found to react with NaOI (produced by reacting Y with NaOH) and yields a yellow precipitate with characteristic smell.",
    "A and Y are respectively :"),
  opts(img(31, 13, (170, 1245, 520, 1315), "option 1: 4-methylbenzyl alcohol (p-CH3-C6H4-CH2-OH) and I2"),
       img(31, 13, (600, 1212, 900, 1312), "option 2: 2,4-dimethylphenol-like ring bearing CH3 groups and OH, and I2"),
       img(31, 13, (170, 1316, 520, 1405), "option 3: 1-(4-methylphenyl)ethanol, p-CH3-C6H4-CH(OH)-CH3, and I2"),
       img(31, 13, (600, 1306, 940, 1412), "option 4: 2-phenylethanol, C6H5-CH2-CH2-OH, and I2")),
  ["C"],
  p(r"Compound A \(\longrightarrow\) \(\mathrm{C_8H_{10}O + NaOI \longrightarrow}\) yellow ppt (\(\mathrm{CHI_3}\)). This is an iodoform test.",
    img(31, 14, (170, 485, 900, 700), "p-methylphenyl-CH(OH)-CH3 reacts with I2 and NaOH to give the benzoate ion and yellow CHI3; A is p-CH3-C6H4-CH(OH)CH3 and Y is I2")))

at(14)

q(32, "Chemical Kinetics",
  p("The correct difference between first and second-order reactions is that"),
  opts(r"The rate of a first-order reaction does not depend on reactant concentrations ; the rate of a second-order reaction does depend on reactant concentrations",
       r"The rate of a first-order reaction does depend on reactant concentrations ; the rate of a second-order reaction does not depend on reactant concentrations",
       "A first-order reaction can be catalyzed ; a second –order reaction cannot be catalyzed",
       r"The half-life of a first-order reaction does not depend on \([\mathrm{A}]_0\) ; the half-life of a second-order reaction does depend on \([\mathrm{A}]_0\)"),
  ["D"],
  p(r"1st order : rate = \(K[A]^1\), half life \(T_{1/2} = \frac{\ell n 2}{K}\)",
    r"2nd order : rate = \(K[A]^2\), half life \(T_{1/2} = \frac{1}{KC_0}\)",
    r"As \(T_{1/2}\) of 1st order reaction does not depends on \(C_0\) while \(T_{1/2}\) of 2nd order reaction depends on \(C_0\)."))

at(15)

q(33, "Classification of Elements and Periodicity in Properties",
  p(r"Among \(\mathrm{CaH_2, BeH_2, BaH_2}\), the order of ionic character is"),
  opts(r"\(\mathrm{BeH_2 \lt CaH_2 \lt BaH_2}\)", r"\(\mathrm{BaH_2 \lt BeH_2 \lt CaH_2}\)",
       r"\(\mathrm{BeH_2 \lt BaH_2 \lt CaH_2}\)", r"\(\mathrm{CaH_2 \lt BeH_2 \lt BaH_2}\)"),
  ["A"],
  p(r"Correct order of ionic character is : \(\mathrm{BeH_2 \lt CaH_2 \lt BaH_2}\)"),
  note="Syllabus: s-Block Elements (hydrides), listed under Classification of Elements and Periodicity in Properties in the NEET 2026 syllabus.")

q(34, "Electrochemistry",
  p("Consider the change in oxidation state of Bromine corresponding to different emf values as shown in the diagram below",
    r"\(\mathrm{BrO_4^- \xrightarrow{1.82\,V} BrO_3^- \xrightarrow{1.5\,V} HBrO \xrightarrow{1.595\,V} Br_2 \xrightarrow{1.0652\,V} Br^-}\)",
    "Then the species undergoing disproportionation is"),
  opts(r"\(\mathrm{BrO_3^-}\)", r"\(\mathrm{HBrO}\)", r"\(\mathrm{Br_2}\)", r"\(\mathrm{BrO_4^-}\)"),
  ["B"],
  p(r"For HBrO : \(\mathrm{HBrO \longrightarrow BrO_3^- + Br_2}\) (+1, +5, 0)",
    r"\(E^0_{cell} = (\mathrm{SRP})_c - (\mathrm{SRP})_A = E^0_{\mathrm{HBrO/Br_2}} - E^0_{\mathrm{BrO_3^-/HBrO}} = 1.595 - 1.5 > 0\) (positive)",
    "So reaction is spontaneous."))

at(16)

q(35, "Some Basic Concepts of Chemistry",
  p("In which case is the number of molecules of water maximum ?"),
  opts("18 mL of water", r"\(10^{-3}\) mol of water", "0.00224 L of water vapours at 1 atm and 273 K", "0.18 g of water"),
  ["A"],
  p(r"(i) \(10^{-3}\) mole water = \(6.02 \times 10^{20}\) molecule \(\mathrm{H_2O}\)",
    r"(ii) 18 ml \(\mathrm{H_2O}\) = 18 gram = 1 mole = \(6.02 \times 10^{23}\) molecule",
    r"(iii) At 1 atm & 273 K, no. of mole of \(\mathrm{H_2O} = \frac{0.00224}{22.4} = 10^{-4}\) mole = \(6.02 \times 10^{19}\) molecule.",
    r"(iv) 0.18 gram \(\mathrm{H_2O}\) = 0.01 mole = \(6.02 \times 10^{21}\) molecule."),
  note="The source's solution states 0.18 g as 0.1 mol (6.02 x 10^22 molecules); 0.18 g / 18 g per mol is 0.01 mol (6.02 x 10^21 molecules), corrected. The answer is unchanged.")

q(36, "Biomolecules",
  p("Regarding cross-linked or network polymers, which of the following statements is incorrect ?"),
  opts("They contain covalent bonds between various linear polymer chains", "They contain strong covalent bonds in their polymer chains.",
       "Examples are bakelite and melamine.", "They are formed from bi-and tri-functional monomers."),
  ["B"],
  p("Cross linked : polymer formed from bifunctional, tri functional monomer and contain strong covalent bonds between various linear polymer chain eg. Bakelite, melamine"),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus as a separate chapter; listed under Biomolecules).")

at(17)

q(37, "Amines",
  p("Nitration of aniline in strong acidic medium also given m-nitroaniline because"),
  opts("In spite of substituents nitro group always goes to only m-position.",
       "In acidic (strong) medium aniline is present as anilinium ion.",
       "In absence of substituents nitro group always goes to m-position.",
       "In electrophilic substitution reactions amino group is meta directive."),
  ["B"],
  p(img(37, 17, (170, 420, 700, 580), "aniline with HNO3 and H+ gives the anilinium ion, which with NO2+ gives m-nitroanilinium (m-nitroaniline)"),
    "Aniline is basic in nature and in strong acidic medium after acid-base reaction aniline convert into anilium ion which deactivate ring and known as meta director"))

q(38, "Classification of Elements and Periodicity in Properties",
  p("Which of the following oxides is most acidic in nature ?"),
  opts("MgO", "CaO", "BaO", "BeO"),
  ["D"],
  p("BeO", r"Order of basic nature is \(\mathrm{BeO \lt MgO \lt CaO \lt BaO}\)"),
  note="Syllabus: s-Block Elements (oxides), listed under Classification of Elements and Periodicity in Properties in the NEET 2026 syllabus.")

q(39, "Biomolecules",
  p("The difference between amylose and amylopectin is"),
  opts(r"Amylopectin have 1 \(\rightarrow\) 4 \(\alpha\)-linkage and 1 \(\rightarrow\) 6 \(\alpha\) linkage",
       "Amylose is made up of glucose and galactose",
       r"Amylopectin have 1 \(\rightarrow\) 4 \(\alpha\)-linkage and 1 \(\rightarrow\) 6 \(\beta\) linkage",
       r"Amylose have 1 \(\rightarrow\) 4 \(\alpha\)-linkage and 1 \(\rightarrow\) 6 \(\beta\) linkage"),
  ["A"],
  p(r"Amylose and amylopectin are part of starch. Amylose is water insoluble and long unbranched chain with only \(\alpha(\mathrm{C_1{-}C_4})\) glycosidic bond. Amylopectin is water insoluble and long branched chain with \(\alpha(\mathrm{C_1{-}C_4})\) and \(\alpha(\mathrm{C_1{-}C_6})\) glycosidic bond."))

at(18)

q(40, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"A mixture of 2.3 g formic acid and 4.5 g oxalic acid is treated with conc. \(\mathrm{H_2SO_4}\). The evolved gaseous mixture is passed through KOH pellets. Weight (in g) of the remaining product at STP will be"),
  opts("1.4", "4.4", "2.8", "3.0"),
  ["C"],
  p(r"\(\mathrm{HCOOH + H_2SO_4}\) (conc.) \(\longrightarrow \mathrm{CO(g) + H_2O(\ell)}\)",
    r"2.3/46 = 1/20 mole; mass of CO = 1/20 \(\times\) 28 = 1.4 gram",
    r"\(\mathrm{H_2C_2O_4 + H_2SO_4}\) (conc.) \(\longrightarrow \mathrm{CO(g) + H_2O(\ell) + CO_2(g)}\)",
    r"4.5/90 = 1/20 mole; mass of CO = 1/20 \(\times\) 28 = 1.4 gram",
    r"KOH absorb \(\mathrm{CO_2}\) so remaining gas is only CO so total mass of remaining gas is (1.4 + 1.4) = 2.8 gram."))

q(41, "Redox Reactions",
  p("For the redox reaction",
    r"\(\mathrm{MnO_4^- + C_2O_4^{2-} + H^+ \longrightarrow Mn^{2+} + CO_2 + H_2O}\)",
    r"the correct coefficients of the reactants for the balanced equation are (\(\mathrm{MnO_4^-}\), \(\mathrm{C_2O_4^{2-}}\), \(\mathrm{H^+}\)) :"),
  opts(r"16, 5, 2",
       r"5, 16, 2",
       r"2, 16, 5",
       r"2, 5, 16"),
  ["D"],
  p(r"Reduction half = \([\mathrm{MnO_4^- + 8H^+ + 5e^- \longrightarrow Mn^{2+} + 4H_2O}] \times 2\)",
    r"Oxidation half = \([\mathrm{C_2O_4^{2-} \longrightarrow 2CO_2 + 2e^-}] \times 5\)",
    r"\(\mathrm{2MnO_4^- + 5C_2O_4^{2-} + 16H^+ \longrightarrow 2Mn^{2+} + 10CO_2 + 8H_2O}\)"),
  note="Answer: the printed answer is (2) but Resonance's key gives (4); (4) is correct, the balanced equation (shown in the solution) needs 2 MnO4-, 5 C2O4(2-) and 16 H+.")

at(19)

q(42, "Some Basic Concepts of Chemistry",
  p("The correction factor 'a' to the ideal gas equation corresponds to"),
  opts("Density of the gas molecules", "forces of attraction between the gas molecules",
       "electric field present between the gas molecules", "volume of the gas molecules"),
  ["B"],
  p("Correction factor is corresponding to force of attraction between the gas molecule."))

q(43, "Equilibrium",
  p("Which of the following conditions will favour maximum formation of the product in the reaction",
    r"\(\mathrm{A_2(g) + B_2(g) \rightleftharpoons X_2(g)}\)  \(\Delta_rH = -X\) kJ ?"),
  opts("Low temperature and high pressure", "High temperature and low pressure",
       "High temperature and high pressure", "Low temperature and low pressure"),
  ["A"],
  p(r"\(\Delta n_g = -\)ve and \(\Delta H = -\)ve (exothermic reaction) so ideal condition for formation of product is high pressure and low temperature."))

q(44, "Thermodynamics",
  p(r"The bond dissociation energies of \(\mathrm{X_2, Y_2}\) and XY are in the ratio of 1 : 0.5 : 1. \(\Delta H\) for the formation of XY is \(-200\ \mathrm{kJ\,mol^{-1}}\). The bond dissociation energy of \(\mathrm{X_2}\) will be :"),
  opts(r"\(200\ \mathrm{kJ\,mol^{-1}}\)", r"\(400\ \mathrm{kJ\,mol^{-1}}\)", r"\(800\ \mathrm{kJ\,mol^{-1}}\)", r"\(100\ \mathrm{kJ\,mol^{-1}}\)"),
  ["C"],
  p(r"\(\frac{1}{2}\mathrm{X_2} + \frac{1}{2}\mathrm{Y_2} \longrightarrow \mathrm{XY}\), \(\Delta H = -200\) kJ/mole",
    r"\(\Delta H = \frac{1}{2}E_{X-X} + \frac{1}{2}E_{Y-Y} - E_{XY}\)",
    r"\(-200 = \frac{1}{2}[a] + \frac{1}{2}[0.5a] - a\)",
    r"\(-200 = \frac{a}{2} + \frac{a}{4} - a = -\frac{a}{4}\) so a = 800 kJ mol<sup>-1</sup>",
    r"\(\Delta H_{\mathrm{X_2}} = 800\ \mathrm{kJ\,mol^{-1}}\)"))

at(20)

q(45, "Chemical Kinetics",
  p("When initial concentration of the reactant is doubled, the half-life period of a zero order reaction"),
  opts("in halved", "remains unchanged", "is tripled", "is doubled"),
  ["D"],
  p(r"For zero order reaction \(T_{1/2} = \frac{C_0}{2K}\) so \(T_{1/2} \propto C_0\)",
    r"On doubling initial concentration \(T_{1/2}\) is double"))

paper.save()
