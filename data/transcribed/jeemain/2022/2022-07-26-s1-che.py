"""26 Jul 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-26-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Chemical Bonding and Molecular Structure",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I (Compound)</strong>", r"(A) \(\mathrm{BrF_5}\)", r"(B) \(\mathrm{[CrF_6]^{3-}}\)", r"(C) \(\mathrm{O_3}\)", r"(D) \(\mathrm{PCl_5}\)",
    "<strong>List - II (Shape)</strong>", "(I) bent", "(II) square pyramidal", "(III) trigonal bipyramidal", "(IV) octahedral",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (I), (B) - (II), (C) - (III), (D) - (IV)", "(A) - (IV), (B) - (III), (C) - (II), (D) - (I)",
       "(A) - (II), (B) - (IV), (C) - (I), (D) - (III)", "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)"),
  ["C"],
  p(img(1, 2, (412, 835, 560, 1320), "structures with their shapes: BrF5 is square pyramidal (Br with a lone pair and five F), [CrF6]3- is octahedral (Cr with six F), O3 is bent or angular, PCl5 is trigonal bipyramidal (P with five Cl)")))

at(3)

q(2, "Surface Chemistry",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I (Processes/Reactions)</strong>",
    r"(A) \(\mathrm{2SO_2(g) + O_2(g) \rightarrow 2SO_3(g)}\)",
    r"(B) \(\mathrm{4NH_3(g) + 5O_2(g) \rightarrow 4NO(g) + 6H_2O(g)}\)",
    r"(C) \(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)",
    r"(D) Vegetable oil\((l)\) + \(\mathrm{H_2}\) \(\rightarrow\) Vegetable ghee\((s)\)",
    "<strong>List - II (Catalyst)</strong>", "(I) Fe(s)", "(II) Pt(s) - Rh(s)", r"(III) \(\mathrm{V_2O_5}\)", "(IV) Ni(s)",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (III), (B) - (I), (C) - (II), (D) - (IV)", "(A) - (III), (B) - (II), (C) - (I), (D) - (IV)",
       "(A) - (IV), (B) - (III), (C) - (I), (D) - (II)", "(A) - (IV), (B) - (II), (C) - (III), (D) - (I)"),
  ["B"],
  p(r"(A) \(\mathrm{2SO_2 + O_2 \rightarrow 2SO_3}\): catalyst \(\mathrm{V_2O_5}\) (platinised asbestos can also be used; \(\mathrm{As_2S_3}\) is a catalytic poison).",
    r"(B) \(\mathrm{4NH_3 + 5O_2 \rightarrow 4NO + 6H_2O}\): catalyst platinised asbestos (Pt - Rh).",
    r"(C) \(\mathrm{N_2 + 3H_2 \rightarrow 2NH_3}\): catalyst Fe.",
    r"(D) Vegetable oil + \(\mathrm{H_2}\) \(\rightarrow\) Vegetable ghee: catalyst Ni (Cu is a promoter)."))

q(3, "Classification of Elements and Periodicity in Properties",
  p("Given two statements below :",
    r"<strong>Statement I :</strong> In \(\mathrm{Cl_2}\) molecule the covalent radius is double of the atomic radius of chlorine.",
    "<strong>Statement II :</strong> Radius of anionic species is always greater than their parent atomic radius.",
    "Choose the <strong>most appropriate</strong> answer from options given below :"),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["D"],
  p(r"Ionic radius of \(\mathrm{Cl^-}\) = 167 pm", "Covalent radius of Cl = 99 pm"))

at(4)

q(4, "General Principles and Processes of Isolation of Elements",
  p("Refining using liquation method is the most suitable for metals with :"),
  opts("Low melting point", "High boiling point", "High electrical conductivity", "Less tendency to be soluble in melts than impurities"),
  ["A"],
  p("<strong>Liquation process :</strong> This process is used for the purification of the metal, which itself is readily fusible, but the impurities present in it are not, i.e., the impurities are infusible. In other words, we can say that the melting point of the metal to be purified should be lower than that of each of the impurities associated with the metal."))

q(5, "Hydrogen",
  p(r"Which of the following can be used to prevent the decomposition of \(\mathrm{H_2O_2}\) ?"),
  opts("Urea", "Formaldehyde", "Formic acid", "Ethanol"),
  ["A"],
  p(r"\(\mathrm{H_2O_2}\) is not kept in glass container because traces of alkali metal ion from glass can catalyse explosive decomposition of \(\mathrm{H_2O_2}\). So it is stored in plastic or wax lined glass container with some urea or glycerol (which acts as negative catalyst)."))

at(5)

q(6, "The s-Block Elements",
  p(r"Reaction of \(\mathrm{BeCl_2}\) with \(\mathrm{LiAlH_4}\) gives :",
    r"(A) \(\mathrm{AlCl_3}\)", r"(B) \(\mathrm{BeH_2}\)", r"(C) LiH", r"(D) LiCl", r"(E) \(\mathrm{BeAlH_4}\)",
    "Choose the <strong>correct</strong> answer from options given below :"),
  opts("(A), (D) and (E)", "(A), (B) and (D)", "(D) and (E)", "(B), (C) and (D)"),
  ["B"],
  p(r"\(\mathrm{2BeCl_2 + LiAlH_4 \longrightarrow 2BeH_2 + LiCl + AlCl_3}\)"))

q(7, "The p-Block Elements",
  p(r"Borazine, also known as inorganic benzene, can be prepared by the reaction of 3-equivalents of “X” with 6-equivalents of “Y”. “X” and “Y”, respectively are :"),
  opts(r"\(\mathrm{B(OH)_3}\) and \(\mathrm{NH_3}\)", r"\(\mathrm{B_2H_6}\) and \(\mathrm{NH_3}\)", r"\(\mathrm{B_2H_6}\) and \(\mathrm{HN_3}\)", r"\(\mathrm{NH_3}\) and \(\mathrm{B_2O_3}\)"),
  ["B"],
  p(r"\(\mathrm{B_2H_6 + NH_3 \xrightarrow[T = 200\,^\circ C]{\text{High temperature}} B_3N_3H_6}\) [Borazine]", "ratio 1 : 2"))

at(6)

q(8, "Redox Reactions",
  p("Which of the given reactions is not an example of disproportionation reaction ?"),
  opts(r"\(\mathrm{2H_2O_2 \rightarrow 2H_2O + O_2}\)", r"\(\mathrm{2NO_2 + H_2O \rightarrow HNO_3 + HNO_2}\)",
       r"\(\mathrm{MnO_4^- + 4H^+ + 3e^- \rightarrow MnO_2 + 2H_2O}\)", r"\(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)"),
  ["C"],
  p("In disproportionation reaction an element from one particular oxidation state oxidise &amp; reduce."))

q(9, "Redox Reactions",
  p(r"The dark purple colour of \(\mathrm{KMnO_4}\) disappears in the titration with oxalic acid in acidic medium. The overall change in the oxidation number of manganese in the reaction is :"),
  opts("5", "1", "7", "2"),
  ["A"],
  p(r"\(\mathrm{\overset{+7}{Mn}O_4^- + 8H^+ + 5e^- \longrightarrow \overset{+2}{Mn}{}^{2+} + 4H_2O}\)", "difference in oxidation state of Mn = 5"))

q(10, "Hydrocarbons",
  p(r"\(\mathrm{\dot{C}l + CH_4 \rightarrow A + B}\)", "A and B in the above atmospheric reaction step are :"),
  opts(r"\(\mathrm{C_2H_6}\) and \(\mathrm{Cl_2}\)", r"\(\mathrm{\dot{C}HCl_2}\) and \(\mathrm{H_2}\)", r"\(\mathrm{\dot{C}H_3}\) and HCl", r"\(\mathrm{C_2H_6}\) and HCl"),
  ["C"],
  p(r"\(\mathrm{\dot{C}l + CH_4 \longrightarrow \dot{C}H_3 + HCl}\)"))

at(7)

q(11, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Which technique among the following, is most appropriate in separation of a mixture of 100 mg of <em>p</em>-nitrophenol and picric acid ?"),
  opts("Steam distillation", "2-5 ft long column of silica gel", "Sublimation", "Preparative TLC (Thin Layer Chromatography)"),
  ["D"],
  p("Fact"))

q(12, "Alcohols, Phenols and Ethers",
  p("The difference in the reaction of phenol with bromine in chloroform and bromine in water medium is due to :"),
  opts("Hyperconjugation in substrate", "Polarity of solvent", "Free radical formation", "Electromeric effect the substrate"),
  ["B"],
  p(img(12, 7, (170, 805, 570, 1100), "phenol with Br2 in CHCl3 gives 2-bromophenol and 4-bromophenol; phenol with Br2 in water gives 2,4,6-tribromophenol")))

q(13, "Hydrocarbons",
  p("Which of the following compounds is <strong>not</strong> aromatic ?"),
  opts(img(13, 7, (190, 1175, 300, 1295), "cyclopentadienyl anion: a five-membered ring with two C=C double bonds and a negative charge on the fifth carbon"),
       img(13, 7, (408, 1179, 500, 1290), "cyclopropenyl cation: a three-membered ring with one C=C double bond and a positive charge on the third carbon"),
       img(13, 7, (550, 1170, 760, 1300), "cyclodeca-1,3,5,7,9-pentaene with two H atoms pointing into the ring, a ten-membered ring with five C=C double bonds"),
       img(13, 7, (840, 1170, 1040, 1290), "naphthalene, two fused benzene rings")),
  ["C"],
  p(img(13, 8, (180, 140, 885, 345), "cyclopentadienyl anion: aromatic; cyclopropenyl cation: aromatic; the ten-membered ring annulene: non-aromatic; naphthalene: aromatic")))

at(8)

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("The products formed in the following reaction, <strong>A</strong> and <strong>B</strong> are",
    img(14, 8, (200, 410, 890, 655), r"4-formylcyclohexanone (a cyclohexanone ring with a CHO group on carbon 4, opposite the C=O) treated with [Ag(NH3)2]+ OH- to give A, then NaBH4 to give B")),
  opts(img(14, 8, (245, 660, 775, 880), "A = 4-(hydroxymethyl)cyclohexanone (ring C=O kept, CH2OH on carbon 4); B = 4-(hydroxymethyl)cyclohexanol (OH and CH2OH on opposite ring carbons)"),
       img(14, 8, (245, 885, 775, 1105), "A = 4-formylcyclohexanol (OH and CHO on opposite ring carbons); B = 4-(hydroxymethyl)cyclohexanol (OH and CH2OH on opposite ring carbons)"),
       img(14, 8, (245, 1110, 775, 1345), "A = 4-oxocyclohexane-1-carboxylic acid (ring C=O kept, COOH on carbon 4); B = 4-hydroxycyclohexane-1-carboxylic acid (OH and COOH on opposite ring carbons)"),
       img(14, 9, (245, 120, 780, 370), "A = 4-oxocyclohexane-1-carboxylic acid (ring C=O kept, COOH on carbon 4); B = 4-(hydroxymethyl)cyclohexanol (OH and CH2OH on opposite ring carbons)")),
  ["C"],
  p(img(14, 9, (170, 395, 810, 525), r"4-formylcyclohexanone with [Ag(NH3)2]+ OH- gives 4-oxocyclohexane-1-carboxylic acid; its ring C=O is then reduced by NaBH4 to 4-hydroxycyclohexane-1-carboxylic acid")))

at(9)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which reactant will give the following alcohol on reaction with one mole of phenyl magnesium bromide (PhMgBr) followed by acidic hydrolysis ?",
    img(15, 9, (185, 625, 330, 740), "tertiary alcohol drawn as a central carbon with Ph above, Ph and OH to the left and right, and CH3 below")),
  opts(r"\(\mathrm{CH_3-C\equiv N}\)", r"\(\mathrm{Ph-C\equiv N}\)", r"\(\mathrm{CH_3-\overset{O}{\overset{\|}{C}}-O-Ph}\)", r"\(\mathrm{Ph-\overset{O}{\overset{\|}{C}}-CH_3}\)"),
  ["D"],
  p(img(15, 9, (170, 1085, 740, 1215), "PhMgBr attacks the C=O carbon of acetophenone (Ph-CO-CH3) to give the alkoxide Ph2C(CH3)-O-, which on H+ gives the tertiary alcohol Ph2C(CH3)-OH")))

at(10)

q(16, "Hydrocarbons",
  p("The major product of the following reaction is",
    img(16, 10, (200, 170, 670, 365), "1-methoxy-2-nitrobenzene (OCH3 on one ring carbon, NO2 on the adjacent carbon) treated with (i) Na/liq. NH3, (ii) CH3CH2OH")),
  opts(img(16, 10, (245, 370, 460, 555), "option A: 1,4-cyclohexadiene ring with OCH3 on a double-bond carbon and, on the adjacent sp3 carbon, NO2 and H"),
       img(16, 10, (245, 560, 460, 740), "option B: 1,4-cyclohexadiene ring with OCH3 on a double-bond carbon and, on the adjacent sp3 carbon, NH2 and H"),
       img(16, 10, (245, 745, 450, 925), "option C: ring with OH on a double-bond carbon and NO2 on the adjacent carbon, with two further C=C double bonds"),
       img(16, 10, (245, 930, 460, 1115), "option D: ring with H and OCH3 on one sp3 carbon, and NO2 on the adjacent double-bond carbon")),
  ["A"],
  p(r"It is example of Birch reduction. Birch reduction takes place at carbon connected with EWG (\(-\mathrm{NO_2}\))."))

at(11)

q(17, "Amines",
  p("The correct stability order of the following diazonium salt is",
    img(17, 11, (170, 170, 1020, 410), r"four benzenediazonium chlorides: (A) 4-methoxy (OCH3 para to N2+Cl-), (B) 4-nitro (NO2 para), (C) unsubstituted, (D) 4-cyano (CN para)")),
  opts("(A) > (B) > (C) > (D)", "(A) > (C) > (D) > (B)", "(C) > (A) > (D) > (B)", "(C) > (D) > (B) > (A)"),
  ["B"],
  None)

q(18, "Chemistry in Everyday Life",
  p("Stearic acid and polyethylene glycol react to form which one of the following soap/s detergents ?"),
  opts("Cationic detergent", "Soap", "Anionic detergent", "Non-ionic detergent"),
  ["D"],
  p("Fact"))

q(19, "Biomolecules",
  p("Which one of the following is a reducing sugar ?"),
  opts(img(19, 11, (240, 1070, 430, 1370), "option A: open-chain-like drawing of a cyclic hemiacetal sugar, with a ring carbon bearing OH and the ring oxygen, then H-C-OH, HO-C-H, H-C-OH and a terminal CH2 carbon with H"),
       img(19, 12, (240, 130, 480, 320), "option B: furanose ring (O in ring, HOCH2 on top left) with OCH3 on the anomeric carbon, so a methyl glycoside"),
       img(19, 12, (240, 320, 745, 495), "option C: two furanose rings joined through an oxygen between a ring carbon and the CH2 of the other ring"),
       img(19, 12, (245, 500, 490, 820), "option D: open-chain Fischer projection with OCH3 on the top carbon, then H/OCH3, H/OH, HO/H, H/OH, H/OH and CH2OH at the bottom")),
  ["A"],
  p("Reducing sugar must have hemiacetal group, which is present in (A) only."))

at(12)

q(20, "Amines",
  p("Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A) :</strong> Experimental reaction of \(\mathrm{CH_3Cl}\) with aniline and anhydrous \(\mathrm{AlCl_3}\) does <strong>not</strong> give <em>o</em> and <em>p</em>-methylaniline.",
    r"<strong>Reason (R) :</strong> The \(-\mathrm{NH_2}\) group of aniline becomes deactivating because of salt formation with anhydrous \(\mathrm{AlCl_3}\) and hence yields <em>m</em>-methyl aniline as the product.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A).", "Both (A) and (R) are true but (R) is <strong>not</strong> the correct explanation of (A).",
       "(A) is true, but (R) is false.", "(A) is false, but (R) is true."),
  ["A"],
  p(r"The \(-\mathrm{NH_2}\) group of aniline becomes deactivating because of salt formation with anhydrous \(\mathrm{AlCl_3}\) hence it does not give <em>o</em> and <em>p</em>-methylaniline."))

at(13)

q(21, "Some Basic Concepts of Chemistry",
  p(r"Chlorophyll extracted from the crushed green leaves was dissolved in water to make 2 L solution of Mg of concentration 48 ppm. The number of atoms of Mg in this solution is \(x \times 10^{20}\) atoms. The value of \(x\) is __________. (Nearest Integer)",
    r"(Given : Atomic mass of Mg is 24 g mol\(^{-1}\); \(\mathrm{N_A = 6.02 \times 10^{23}\ mol^{-1}}\))"),
  [], {"value": 24, "tolerance": 0},
  p(r"\[\mathrm{ppm}\left(\frac{mass}{volume}\right) = \frac{W_{solute}}{\text{Volume of solution (in mL)}} \times 10^6 = 48\]",
    r"\[\frac{W_{solute}}{2 \times 10^3} \times 10^6 = 48\]",
    r"\(W_{solute} = 48 \times 2 \times 10^{-3}\) gram",
    r"Mole of Mg = \(\dfrac{48 \times 2 \times 10^{-3}}{24} = 4 \times 10^{-3}\) mole",
    r"Atoms of Mg = \(4 \times 10^{-3} \times 6.02 \times 10^{23} = 24.08 \times 10^{20}\)",
    "Ans. (24)"))

q(22, "States of Matter",
  p(r"A mixture of hydrogen and oxygen contains 40% hydrogen by mass when the pressure is 2.2 bar. The partial pressure of hydrogen is __________ bar. (Nearest Integer)"),
  [], {"value": 2, "tolerance": 0},
  p("Let total mass of mixture = 100 gram", "mass of oxygen = 60 gram",
    r"Moles of hydrogen = \(\dfrac{40}{2} = 20\) mole; moles of oxygen = \(\dfrac{60}{32} = \dfrac{15}{8}\)",
    r"\[x_{H_2} = \frac{20}{20 + \frac{15}{8}} = \frac{20}{\frac{160 + 15}{8}} = \frac{20 \times 8}{175} = \frac{160}{175} = 0.914\]",
    r"\[P_{H_2} = P_{Total} \cdot x_{H_2} = 2.2 \times \frac{160}{175} \approx 2\ \text{bar}\]"))

q(23, "Structure of Atom",
  p(r"The wavelength of an electron and a neutron will become equal when the velocity of the electron is \(x\) times the velocity of neutron. The value of \(x\) is __________. (Nearest Integer)",
    r"(Mass of electron is \(9.1 \times 10^{-31}\) kg and mass of neutron is \(1.6 \times 10^{-27}\) kg)"),
  [], {"value": 1758, "tolerance": 0},
  p(r"\(\lambda = \dfrac{h}{mv}\)", r"\(\lambda_e = \lambda_n\)", r"\(M_e V_e = M_n V_n\)",
    r"\(V_e = \dfrac{1.6 \times 10^{-27}}{9.1 \times 10^{-31}} \times V_n = 1758.24\,V_n\)", "Ans. (1758)"))

at(14)

q(24, "Thermodynamics",
  p(r"2.4 g coal is burnt in a bomb calorimeter in excess of oxygen at 298 K and 1 atm pressure. The temperature of the calorimeter rises from 298 K to 300 K. The enthalpy change during the combustion of coal is \(-x\) kJ mol\(^{-1}\). The value of \(x\) is __________. (Nearest Integer)",
    r"(Given : Heat capacity of bomb calorimeter 20.0 kJ K\(^{-1}\). Assume coal to be pure carbon)"),
  [], {"value": 200, "tolerance": 0},
  p(r"\(\mathrm{C(s) + O_2(g) \longrightarrow CO_2(g)}\), \(\Delta H^\circ_C = ?\), \(\Delta n_g = 0\)",
    r"\(q_C = C_T \cdot \Delta T = 20 \times 2 = 40\) kJ = 40,000 J",
    r"Mole of carbon = \(\dfrac{2.4}{12} = 0.2\) mole",
    r"\(\Delta H_C = \dfrac{40 \times 10^3}{0.2} = 200\) kJ", "Ans. (200)"))

q(25, "Solutions",
  p(r"When 800 mL of 0.5 M nitric acid is heated in a beaker, its volume is reduced to half and 11.5 g of nitric acid is evaporated. The molarity of the remaining nitric acid solution is \(x \times 10^{-2}\) M. (Nearest Integer)",
    r"(Molar mass of nitric acid is 63 g mol\(^{-1}\))"),
  [], {"value": 54, "tolerance": 0},
  p(r"Mole of \(\mathrm{HNO_3}\) = \(0.5 \times 0.8 = 0.4\)", r"Mass of \(\mathrm{HNO_3}\) = \(0.4 \times 63 = 25.2\) gram",
    "After heating volume of solution = 400 mL", r"mass of \(\mathrm{HNO_3}\) = 25.2 \(-\) 11.5 = 13.7",
    r"Molarity (M) = \(\dfrac{13.7 \times 1000}{63 \times 400} = 0.54\) M = \(54 \times 10^{-2}\) M"))

at(15)

q(26, "Equilibrium",
  p(r"At 298 K, the equilibrium constant is \(2 \times 10^{15}\) for the reaction :",
    r"\(\mathrm{Cu(s) + 2Ag^+(aq) \rightleftharpoons Cu^{2+}(aq) + 2Ag(s)}\)",
    "The equilibrium constant for the reaction",
    r"\(\mathrm{\frac{1}{2}Cu^{2+}(aq) + Ag(s) \rightleftharpoons \frac{1}{2}Cu(s) + Ag^+(aq)}\)",
    r"is \(x \times 10^{-8}\). The value of \(x\) is __________. (Nearest Integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\mathrm{2Ag^+(aq) + Cu(s) \rightleftharpoons 2Ag(s) + Cu^{2+}(aq)}\), \(K = 2 \times 10^{16}\)",
    r"\(\mathrm{\frac{1}{2}Cu^{2+} + 2Ag(s) \rightleftharpoons Ag^+ + \frac{1}{2}Cu(s)}\), \(K' = \left(\dfrac{1}{K}\right)^{1/2}\)",
    r"\[K' = \left[\frac{1}{2 \times 10^{15}}\right]^{1/2} = \left[\frac{1}{2} \times 10^{-15}\right]^{1/2}\]",
    r"\(K' = \sqrt{5} \times 10^{-8} = 2.24 \times 10^{-8}\)"),
  note="The source's solution first writes K = 2 × 10^16, but the question gives 2 × 10^15 and the working then uses 2 × 10^15; the answer 2 follows from 2 × 10^15.")

q(27, "Electrochemistry",
  p(r"The amount of charge in F (Faraday) required to obtain one mole of iron from \(\mathrm{Fe_3O_4}\) is __________. (Nearest Integer)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\mathrm{Fe_3O_4 \longrightarrow \overset{+2}{Fe}O + \overset{+3}{Fe_2}O_3}\)",
    r"\(\mathrm{Fe_3O_4 + 8H^+ + 8e^- \longrightarrow 3Fe + 4H_2O}\)",
    r"\(\dfrac{8}{3}\) mole of electrons for 1 mole of Fe",
    r"charge = \(\left(\dfrac{8}{3}\right)\) F = 2.67 F"),
  key="Verified on review (NTA key as quoted by Resonance: 8; Resonance: 3)",
  note="NTA's 8 is the charge for one mole of Fe3O4 (which gives 3 mol of Fe). For one mole of iron, as asked, the charge is 8/3 F = 2.67 F, nearest integer 3, which is what the printed working gives.")

q(28, "Chemical Kinetics",
  p(r"For a reaction \(\mathrm{A \rightarrow 2B + C}\) the half lives are 100 s and 50 s when the concentration of reactant A is 0.5 and 1.0 mol L\(^{-1}\) respectively. The order of the reaction is __________. (Nearest Integer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\[\frac{(T_{1/2})_1}{(T_{1/2})_2} = \left(\frac{C_1}{C_2}\right)^{1-n}\]",
    r"\[\frac{100}{50} = \left(\frac{0.5}{1}\right)^{1-n}\]",
    r"\((2) = (2)^{-(1-n)}\)",
    r"\(1 - n = -1\)", r"\(n = 2\)"))

at(16)

q(29, "Coordination Compounds",
  p(r"The difference between spin only magnetic moment values of \(\mathrm{[Co(H_2O)_6]Cl_2}\) and \(\mathrm{[Cr(H_2O)_6]Cl_3}\) is __________."),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\mu\)(spin only) = \(\sqrt{n(n+2)}\) BM, where \(n\) = number of unpaired \(\mathrm{e^-}\)",
    r"\(\mathrm{[Co(H_2O)_6]Cl_2} \Rightarrow \mathrm{Co^{2+}} \Rightarrow 3d^7 \Rightarrow t_{2g}^{2,2,1},\ e_g^{1,1}\); unpaired \(\mathrm{e^-}\) = 3",
    r"\(\mathrm{[Cr(H_2O)_6]Cl_3} \Rightarrow \mathrm{Cr^{3+}} \Rightarrow 3d^3 \Rightarrow t_{2g}^{1,1,1},\ e_g^{0,0}\); unpaired \(\mathrm{e^-}\) = 3",
    "so difference in magnetic moment = 0"))

q(30, "Hydrocarbons",
  p(r"In the presence of sunlight, benzene reacts with \(\mathrm{Cl_2}\) to give product, X. The number of hydrogens in X is __________."),
  [], {"value": 6, "tolerance": 0},
  p(img(30, 16, (170, 895, 600, 1115), r"benzene + 3Cl2 under light (light, hv) gives benzene hexachloride (BHC), a cyclohexane ring with one Cl on each of its six carbons")))

paper.save()
