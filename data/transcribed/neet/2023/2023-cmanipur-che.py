"""NEET (UG) 2023 Manipur re-exam (6 Jun 2023), code C4, Chemistry (Q51 - Q100 as printed, Sections A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmanipur-che")
img, at = paper.img, paper.at


def q(no, chapter, *args):
    """Joins the question paragraphs given before the options list."""
    i = next(k for k, a in enumerate(args) if isinstance(a, list) and a and isinstance(a[0], dict))
    paper.q(no, chapter, "".join(args[:i]), *args[i:])

at(2)

q(51, "Structure of Atom",
  p("Incorrect set of quantum numbers from the following is:"),
  opts(r"\(n = 4, l = 3, m_l = -3,-2,-1,0,+1,+2,+3, m_s = -1/2\)",
       r"\(n = 5, l = 2, m_l = -2,-1,+1,+2, m_s = +1/2\)",
       r"\(n = 4, l = 2, m_l = -2,-1,0,+1,+2, m_s = -1/2\)",
       r"\(n = 5, l = 3, m_l = -3,-2,-1,0,+1,+2,+3, m_s = +1/2\)"),
  ["B"],
  p(r"\(n = 5, l = 2, m_l = -2\) to \(+2\)",
    r"\(m_l = -2,-1,0,+1,+2\)",
    r"\(m_s = +1/2\) or \(-1/2\)"))

q(52, "The d- and f-Block Elements",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R)."),
  p("Assertion (A): Ionisation enthalpy increases along each series of the transition elements from left to right. However, small variations occur."),
  p("Reason (R): There is corresponding increase in nuclear charge which accompanies the filling of electrons in the inner d-orbitals."),
  p("In the light of the above statements, choose the most appropriate answer form the options given below:"),
  opts("(A) is correct but (R) is not correct.",
       "(A) is not correct but (R) is correct.",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A).",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)."),
  ["C"],
  p("Both (A) and (R) correct and R is the correct explanation of (A)",
    "NCERT BASED: Chapter d & f-block, page no. 221"))

q(53, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R)."),
  p("Assertion (A): Lithium and beryllium unlike their other respective group members form compounds with pronounced ionic character."),
  p("Reason (R): Lithium and Magnesium have similar properties due to diagonal relationship."),
  p("In the light of the above statements, choose the correct answer from the options given below:"),
  opts("(A) is true but (R) is false.",
       "(A) is false but (R) is true.",
       "Both (A) and (R) are true and (R) is the correct explanation of (A).",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)."),
  ["B"],
  p("NCERT BASED: anomalous properties of Li and Be",
    "Similarities between Li and Mg due to diagonal relationship, page no. 304 [NCERT]"))

q(54, "Equilibrium",
  p(r"For a weak acid HA, the percentage of dissociation is nearly 1% at equilibrium. If the concentration of acid is 0.1 mol L<sup>-1</sup>, then the correct option for its \(K_a\) at the same temperature is:"),
  opts(r"\(1 \times 10^{-4}\)", r"\(1 \times 10^{-6}\)", r"\(1 \times 10^{-5}\)", r"\(1 \times 10^{-3}\)"),
  ["C"],
  p(r"\(HA \rightleftharpoons H^+ + A^-\)",
    r"Initial: \(C, 0, 0\); at equilibrium: \(C - C\alpha, C\alpha, C\alpha\)",
    r"\(K_a = \frac{C^2\alpha^2}{C - C\alpha} = \frac{C\alpha^2}{1 - \alpha}\)",
    r"\(1 \gg \alpha\), so \(1 - \alpha = 1\) and \(K_a = C\alpha^2\)",
    r"\(K_a = 0.1 \times (10^{-2})^2\), given that \(C = 0.1\) M, \(\alpha = 1\% = \frac{1}{100} = 10^{-2}\)",
    r"\(K_a = 1 \times 10^{-5}\)"))

at(3)

q(55, "Solutions",
  p(r"The density of 1M solution of a compound 'X' is 1.25 g mL<sup>-1</sup>. The correct option for the molality of solution is (Molar mass of compound X = 85 g):"),
  opts("0.705 m", "1.208 m", "1.165 m", "0.858 m"),
  ["D"],
  p("Relation between molarity (M) and molality (m):",
    r"\(\frac{1}{m} = \frac{d}{M} - \frac{m_B}{1000}\)",
    r"m = molality, M = molarity, d = density, \(m_B\) = molar mass of solute (g)",
    r"\(\frac{1}{m} = \frac{1.25}{1} - \frac{85}{1000} \Rightarrow \frac{1}{m} = \frac{1250 - 85}{1000} = \frac{1165}{1000}\)",
    r"\(m = \frac{1000}{1165} \Rightarrow m = 0.858\) m"))

q(56, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Consider the given reaction:"),
  p(r"\(\mathrm{CH_3COCH_3} \xrightarrow{\text{dil Ba(OH)}_2} \text{\"X\"}\)"),
  p(r"The functional groups present in compound \"X\" are:"),
  opts("ketone and double bond", "double bond and aldehyde", "alcohol and aldehyde", "alcohol and ketone"),
  ["D"],
  p("Alcohol and ketone (aldol condensation of acetone gives diacetone alcohol).",
    img(56, 3, (100, 930, 860, 1350), "aldol reaction of acetone with dilute Ba(OH)2: the enolate attacks a second acetone molecule and protonation gives CH3-CO-CH2-C(OH)(CH3)2")))

at(4)

q(57, "The p-Block Elements",
  p(r"The E° values for"),
  p(r"\(Al^+/Al = +0.55\) V and \(Tl^+/Tl = -0.34\) V", r"\(Al^{3+}/Al = -1.66\) V and \(Tl^{3+}/Tl = +1.26\) V"),
  p("Identify the incorrect statement."),
  opts("Al is more electropositive than Tl.",
       r"\(Tl^{3+}\) is a good reducing agent than \(Tl^+\).",
       r"\(Al^+\) is unstable in solution.",
       r"Tl can be easily oxidised to \(Tl^+\) than \(Tl^{3+}\)."),
  ["B"],
  p(r"\(Tl^{3+}\) is a good oxidising agent than \(Tl^+\). (Correct statement)"))

q(58, "Chemical Bonding and Molecular Structure",
  p(r"The correct order of dipole moments for molecules \(\mathrm{NH_3, H_2S, CH_4}\) and HF is :"),
  opts(r"\(\mathrm{CH_4 > H_2S > NH_3 > HF}\)",
       r"\(\mathrm{H_2S > NH_3 > HF > CH_4}\)",
       r"\(\mathrm{NH_3 > HF > CH_4 > H_2S}\)",
       r"\(\mathrm{HF > NH_3 > H_2S > CH_4}\)"),
  ["D"],
  p(img(58, 4, (160, 480, 720, 630), "bond dipoles in NH3, H2S, CH4 (net dipole zero) and HF"),
    r"\(\mathrm{CH_4 \lt H_2S \lt NH_3 \lt HF}\)"))

q(59, "Electrochemistry",
  p(r"Molar conductance of an electrolyte increases with dilution according to the equation: \(\Lambda_m = \Lambda_m^0 - A\sqrt{c}\)"),
  p("Which of the following statements are true?"),
  p("(A) This equation applies to both strong and weak electrolytes."),
  p(r"(B) Value of the constant A depends upon the nature of the solvent."),
  p(r"(C) Value of constant A is same for both \(\mathrm{BaCl_2}\) and \(\mathrm{MgSO_4}\)."),
  p(r"(D) Value of constant A is same for both \(\mathrm{BaCl_2}\) and \(\mathrm{Mg(OH)_2}\)."),
  p("Choose the most appropriate answer from the options given below:"),
  opts("(A) and (B) only", "(A), (B) and (C) only", "(B) and (C) only", "(B) and (D) only"),
  ["D"],
  p(r"\(\Lambda_m = \Lambda_m^0 - A\sqrt{c}\)",
    r"\(\Rightarrow\) only for strong electrolytes",
    r"\(\Rightarrow\) value of A depends upon the nature of the solvent",
    r"\(\Rightarrow\) value of constant A is same for both \(\mathrm{BaCl_2}\) and \(\mathrm{Mg(OH)_2}\)"))

q(60, "Biomolecules",
  p("Cheilosis occurs due to deficiency of ______."),
  opts("thiamine", "nicotinamide", "pyridoxamine", "riboflavin"),
  ["D"],
  p("Cheilosis (fissuring at corners of mouth and lips) is due to deficiency of riboflavin (vitamin B<sub>2</sub>)."))

q(61, "Electrochemistry",
  p("The correct value of cell potential in volt for the reaction that occurs when the following two half cells are connected, is"),
  p(r"\(\mathrm{Fe^{2+}_{(aq)} + 2e^- \rightarrow Fe(s)}, E^\circ = -0.44\) V",
    r"\(\mathrm{Cr_2O_7^{2-}{}_{(aq)} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O}, E^\circ = +1.33\) V"),
  opts("+1.77 V", "+2.65 V", "+0.01 V", "+0.89 V"),
  ["A"],
  p(r"\(\mathrm{Fe^{2+} + 2e^- \rightarrow Fe}\), \(E_{RP} = -0.44\) V",
    r"\(\mathrm{Cr_2O_7^{2-} + 14H^+ + 6e^- \rightarrow 2Cr^{3+} + 7H_2O}\), \(E_{RP} = +1.33\) V",
    r"\(E^\circ_{cell} = E_{RP}\)(cathode) \(- E_{RP}\)(anode) \(= 1.33 - (-0.44) = 1.77\) V"))

at(5)

q(62, "Alcohols, Phenols and Ethers",
  p(r"\(\mathrm{R-COOH} \xrightarrow[\text{(ii) H_2O/HCl}]{\text{(i) \"X\"}} \mathrm{R-CH_2OH}\)"),
  p(r"\(\mathrm{R-CH=CH_2} \xrightarrow[\text{(ii) H_2O, NaOH, H_2O_2}]{\text{(i) \"X\"}} \mathrm{R-CH_2-CH_2-OH}\)"),
  p("Identify 'X' in above reactions."),
  opts(r"\(\mathrm{B_2H_6}\)", r"\(\mathrm{LiAlH_4}\)", r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{H_2/Pd}\)"),
  ["A"],
  p(r"\(\mathrm{LiAlH_4}\) does not reduce alkene.",
    r"\(\mathrm{NaBH_4}\) does not reduce alkene.",
    r"\(\mathrm{H_2/Pd}\) reduces alkene to alkane."))

q(63, "Chemical Kinetics",
  p(r"For a reaction \(3A \rightarrow 2B\)"),
  p(r"The average rate of appearance of B is given by \(\frac{\Delta[B]}{\Delta t}\)."),
  p("The correct relation between the average rate of appearance of B with the average rate of disappearance of A is given in option:"),
  opts(r"\(\frac{-\Delta[A]}{\Delta t}\)", r"\(\frac{-3\Delta[A]}{2\Delta t}\)", r"\(\frac{-2\Delta[A]}{3\Delta t}\)", r"\(\frac{\Delta[A]}{\Delta t}\)"),
  ["C"],
  p(r"\(3A \rightarrow 2B\)",
    r"\(-\frac{1}{3}\frac{\Delta[A]}{\Delta t} = +\frac{1}{2}\frac{\Delta[B]}{\Delta t}\)",
    r"\(\frac{\Delta[B]}{\Delta t} = \frac{-2}{3}\frac{\Delta[A]}{\Delta t}\)"))

q(64, "Aldehydes, Ketones and Carboxylic Acids",
  p("The following conversion is known as:",
    img(64, 5, (160, 1205, 830, 1372), "benzoyl chloride converted to benzaldehyde by H2 over Pd-BaSO4")),
  opts("Stephen reaction", "Gattermann-Koch reaction", "Etard reaction", "Rosenmund reaction"),
  ["D"],
  p("Reduction of an acyl chloride to the aldehyde with H<sub>2</sub> over Pd-BaSO<sub>4</sub> is the Rosenmund reaction."))

at(6)

q(65, "Biomolecules",
  p("Which amongst the following is used in controlling depression and hypertension?"),
  opts("Seldane", "Valium", "Equanil", "Prontosil"),
  ["C"],
  p("Depression and hypertension are controlled by Equanil."))

q(66, "Structure of Atom",
  p("Which one of the following represents all isoelectronic species ?"),
  opts(r"\(\mathrm{Na^+, Cl^-, O^-, NO^+}\)", r"\(\mathrm{N_2O, N_2O_4, NO^+, NO}\)", r"\(\mathrm{Na^+, Mg^{2+}, O^-, F^-}\)", r"\(\mathrm{Ca^{2+}, Ar, K^+, Cl^-}\)"),
  ["D"],
  p(r"Isoelectronic species: \(\mathrm{Ca^{2+}}\) = 18 e<sup>-</sup>, Ar = 18 e<sup>-</sup>, \(\mathrm{K^+}\) = 18 e<sup>-</sup>, \(\mathrm{Cl^-}\) = 18 e<sup>-</sup>"))

q(67, "Structure of Atom",
  p("Given below are two statements:"),
  p(r"Statement I: The value of wave function, \(\psi\) depends upon the coordinates of the electron in the atom."),
  p("Statement II: The probability of finding an electron at a point within an atom is proportional to the orbital wave function."),
  p("In the light of the above statements, choose the correct answer from the options given below"),
  opts("Statements I is true but Statement II is false", "Statements I is false but Statement II is true",
       "Both Statements I and Statement II are true", "Both Statements I and Statement II are false"),
  ["A"],
  p("Statement I is true, Statement II is false."))

q(68, "Some Basic Concepts of Chemistry",
  p("The correct van der Walls equation for 1 mole of a real gas is:"),
  opts(r"\(\left(P + \frac{a}{V^2}\right)(V - b) = RT\)",
       r"\(\left(P + \frac{V^2}{a}\right)(V - b) = RT\)",
       r"\(\left(P + \frac{an^2}{V^2}\right)(V^2 - nb) = RT\)",
       r"\(\left(P + \frac{an^2}{V}\right)(V - nb) = nRT\)"),
  ["A"],
  p(r"\(\left(P + \frac{n^2a}{V^2}\right)(V - nb) = nRT\)",
    r"For \(n = 1\): \(\left(P + \frac{a}{V^2}\right)(V - b) = RT\)"))

at(7)

q(69, "Some Basic Concepts of Chemistry",
  p("The correct option in which the density of argon (Atomic mass = 40) is highest:"),
  opts("STP", r"0°C, 2 atm", r"0°C, 4 atm", r"273°C, 4 atm"),
  ["C"],
  p(r"Density \(= \frac{PM}{RT}\) is maximum at high pressure and low temperature."))

q(70, "Classification of Elements and Periodicity in Properties",
  p("Which of the following is correctly matched:"),
  opts(r"Basic oxides \(\Rightarrow \mathrm{In_2O_3, K_2O, SnO_2}\)",
       r"Natural oxides \(\Rightarrow \mathrm{CO, NO_2, N_2O}\)",
       r"Acidic oxides \(\Rightarrow \mathrm{Mn_2O_7, SO_2, TeO_3}\)",
       r"Amphoteric oxides \(\Rightarrow \mathrm{BeO, Ga_2O_3, GeO}\)"),
  ["C"],
  p(r"Basic oxide: \(\mathrm{In_2O_3, K_2O}\); \(\mathrm{SnO_2}\) is amphoteric.",
    r"Neutral oxide: CO, \(\mathrm{N_2O}\); \(\mathrm{NO_2}\) is acidic.",
    r"Acidic oxides: \(\mathrm{Mn_2O_7, SO_2, TeO_3}\) (all are acidic).",
    r"Amphoteric oxide: \(\mathrm{BeO, Ga_2O_3}\); GeO is acidic."))

q(71, "Chemical Kinetics",
  p("Which of the following is a positively charged sol?"),
  opts("Methylene blue sol", "Congo red sol", "Silver sol", r"\(\mathrm{Sb_2S_3}\) sol"),
  ["A"],
  p("Positively charged sol: methylene blue sol.",
    r"Negatively charged sol: Congo red sol, silver sol, \(\mathrm{Sb_2S_3}\) sol."))

q(72, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List - I with List - II"),
  p('<table><tr><th>List - I (Mixtures / Sample)</th><th>List - II (Technique used for purification)</th></tr>'
    '<tr><td>(A) Glycerol from spent lye</td><td>(i) Steam Distillation</td></tr>'
    '<tr><td>(B) Chloroform + Aniline</td><td>(ii) Fractional distillation</td></tr>'
    '<tr><td>(C) Fractions of crude oil</td><td>(iii) distillation under reduced pressure</td></tr>'
    '<tr><td>(D) Aniline + Water</td><td>(iv) Distillation</td></tr></table>'),
  p("Choose the correct answer from the options given below:"),
  opts("(A) - (iii), (B) - (iv), (C) - (ii), (D) - (i)",
       "(A) - (iv), (B) - (ii), (C) - (i), (D) - (iii)",
       "(A) - (i), (B) - (ii), (C) - (iii), (D) - (iv)",
       "(A) - (i), (B) - (iii), (C) - (ii), (D) - (iv)"),
  ["A"],
  p("Glycerol from spent lye: distillation under reduced pressure",
    "Chloroform + Aniline: distillation",
    "Fractions of crude oil: fractional distillation",
    "Aniline + water: steam distillation"))

q(73, "Haloalkanes and Haloarenes",
  p("Which amongst the following reactions of alkyl halides produces isonitrile as a major product?"),
  p(r"(A) R - X + HCN \(\rightarrow\)", r"(B) R - X + AgCN \(\rightarrow\)", r"(C) R - X + KCN \(\rightarrow\)",
    r"(D) R - X + NaCN \(\xrightarrow[\mathrm{C_2H_5OH}]{\mathrm{H_2O}}\)"),
  p("Choose the most appropriate answer from the options given below:"),
  opts("(D) Only", "(C) and (D) Only", "(B) Only", "(A) and (B) Only"),
  ["C"],
  p(r"(a) R - X + HCN \(\longrightarrow\) RCN + HX",
    r"(b) R - X + AgCN \(\longrightarrow\) R - NC + AgX",
    r"(c) R - X + KCN \(\longrightarrow\) R - CN + KX",
    r"(d) R - X + NaCN (\(\mathrm{H_2O/C_2H_5OH}\)) \(\longrightarrow\) R - CN + NaX",
    "Since in AgCN a covalent bond is present between Ag and CN, only (b) produces isonitrile as the major product."))

at(8)

q(74, "Classification of Elements and Periodicity in Properties",
  p("Match List - I with List - II"),
  p('<table><tr><th>List - I (Hydride)</th><th>List - II (Type of Hydride)</th></tr>'
    r'<tr><td>(A) NaH</td><td>(i) Electron precise</td></tr>'
    r'<tr><td>(B) \(\mathrm{PH_3}\)</td><td>(ii) Saline</td></tr>'
    r'<tr><td>(C) \(\mathrm{GeH_4}\)</td><td>(iii) Metallic</td></tr>'
    r'<tr><td>(D) \(\mathrm{LaH_{2.87}}\)</td><td>(iv) Electron rich</td></tr></table>'),
  p("Choose the correct answer from the options given below:"),
  opts("(A) - (iii), (B) - (iv), (C) - (ii), (D) - (i)",
       "(A) - (ii), (B) - (iii), (C) - (iv), (D) - (i)",
       "(A) - (i), (B) - (iii), (C) - (ii), (D) - (iv)",
       "(A) - (ii), (B) - (iv), (C) - (i), (D) - (iii)"),
  ["D"],
  p("NaH: saline", r"\(\mathrm{PH_3}\): electron rich", r"\(\mathrm{GeH_4}\): electron precise", r"\(\mathrm{LaH_{2.87}}\): metallic"))

q(75, "Chemical Bonding and Molecular Structure",
  p("Which one of the following statements is incorrect related to Molecular Orbital Theory?"),
  opts(r"The \(\pi^*\) antibonding molecular orbital has a node between the nuclei",
       "In the formation of bonding molecular orbital, the two electron waves of the bonding atoms reinforce each other.",
       r"Molecular orbital obtained from \(2p_x\) and \(2p_y\) orbitals are symmetrical around the bond axis.",
       r"A \(\pi\) - bonding molecular orbital has larger electron density above and below the internuclear axis."),
  ["C"],
  p(r"Molecular orbitals obtained from \(2p_x\) and \(2p_y\) orbitals are unsymmetrical around the bond axis."))

q(76, "Equilibrium",
  p("An acidic buffer is prepared by mixing:"),
  opts("weak acid and it's salt with strong base.",
       "equal volumes of equimolar solutions of weak acid and weak base.",
       "strong acid and it's salt with strong base.",
       r"strong acid and it's salt with weak base. (The \(pK_a\) of acid = \(pK_b\) of the base)"),
  ["A"],
  p("An acidic buffer is prepared by weak acid and its salt with strong base."))

q(77, "Alcohols, Phenols and Ethers",
  p("Reagents which can be used to convert alcohols to carboxylic acids, are:"),
  p(r"(A) \(\mathrm{CrO_3}\)-\(\mathrm{H_2SO_4}\)", r"(B) \(\mathrm{K_2Cr_2O_7 + H_2SO_4}\)", r"(C) \(\mathrm{KMnO_4 + KOH/H_3O^+}\)",
    "(D) Cu, 573 K", r"(E) \(\mathrm{CrO_3, (CH_3CO)_2O}\)"),
  p("Choose the most appropriate answer from the options given below:"),
  opts("(B), (C) and (D) only", "(B), (D) and (E) only", "(A), (B) and (C) only", "(A), (B) and (E) only"),
  ["C"],
  p("Reagents which can be used to convert alcohols to carboxylic acid are:",
    r"\(\mathrm{CrO_3 - H_2SO_4}\) (Jones reagent)",
    r"\(\mathrm{K_2Cr_2O_7 + H_2SO_4}\)",
    r"\(\mathrm{KMnO_4 + KOH/H_3O^+}\)",
    r"Cu (573 K) and \(\mathrm{CrO_3, (CH_3CO)_2O}\) do not oxidise alcohol to carboxylic acid."))

at(9)

q(78, "The p-Block Elements",
  p(r"Select the element (M) whose trihalides cannot be hydrolysed to produce an ion of the form \(\mathrm{[M(H_2O)_6]^{3+}}\)."),
  opts("Ga", "In", "Al", "B"),
  ["D"],
  p(r"As B does not have d-orbitals, its trihalides cannot be hydrolysed to produce an ion of the form \(\mathrm{[M(H_2O)_6]^{3+}}\)."))

q(79, "Chemical Kinetics",
  p("The correct option for the rate law that corresponds to overall first order reaction is:"),
  opts(r"Rate = k \([A]^0 [B]^2\)", r"Rate = k [A] [B]", r"Rate = k \([A]^{1/2} [B]^2\)", r"Rate = k \([A]^{-1/2} [B]^{3/2}\)"),
  ["D"],
  p(r"(1) Rate = k \([A]^0[B]^2\), order = 2",
    r"(2) Rate = k [A][B], order = 2",
    r"(3) Rate = k \([A]^{1/2}[B]^2\), order = \(\frac{1}{2} + 2 = \frac{5}{2}\)",
    r"(4) Rate = k \([A]^{-1/2}[B]^{3/2}\), order = \(\frac{-1}{2} + \frac{3}{2} = \frac{2}{2} = 1\)"))

q(80, "Amines",
  p("Which amongst the following compounds/species is least basic?"),
  opts(img(80, 9, (200, 815, 420, 905), "urea, H2N-CO-NH2"),
       img(80, 9, (635, 815, 900, 905), "protonated urea, H2N-C(+)(OH)-NH2"),
       img(80, 9, (200, 912, 420, 1000), "guanidine, (H2N)2C=NH"),
       img(80, 9, (635, 912, 900, 1000), "protonated guanidine, (H2N)2C=NH2(+)")),
  ["B"],
  p("The protonated urea (option 2) is least basic as the lone pair present on O is involved in delocalization, hence least available for donation."))

q(81, "Coordination Compounds",
  p("Which of the following forms a set of a complex and a double salt, respectively?"),
  opts(r"\(\mathrm{CuSO_4 \cdot 5H_2O}\) and \(\mathrm{CuCl_2 \cdot 4NH_3}\)",
       r"\(\mathrm{PtCl_2 \cdot 2NH_3}\) and \(\mathrm{PtCl_4 \cdot 2HCl}\)",
       r"\(\mathrm{K_2PtCl_2 \cdot 2NH_3}\) and \(\mathrm{KAl(SO_4)_2 \cdot 12H_2O}\)",
       r"\(\mathrm{NiCl_2 \cdot 6H_2O}\) and \(\mathrm{NiCl_2(H_2O)_4}\)"),
  ["C"],
  p(r"\(\mathrm{K_2PtCl_2 \cdot 2NH_3}\) is a complex salt as it contains a coordination entity (central metal ion Pt<sup>2+</sup> with 2 ligands of Cl<sup>-</sup> and 2 ligands of NH<sub>3</sub>).",
    r"\(\mathrm{KAl(SO_4)_2 \cdot 12H_2O}\) is a double salt as it dissociates completely into simple ions when dissolved in water."))

at(10)

q(82, "Biomolecules",
  p("Given below are two statements:"),
  p("Statement I: High density polythene is formed in the presence of catalyst triethylaluminium and titanium tetrachloride."),
  p("Statement II: High density polymers are chemically inert."),
  p("In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is correct but Statement II is false.", "Statement I is incorrect but Statement II is true.",
       "Both Statement I and Statement II are true.", "Both Statement I and Statement II are false."),
  ["C"],
  p("Both statements I and II are true.",
    "High density polythene is formed in the presence of catalyst triethylaluminium and titanium tetrachloride (Ziegler-Natta catalyst)."))

q(83, "Hydrocarbons",
  p("Which amongst the following compounds will show geometrical isomerism?"),
  opts("Pent-1-ene", "2,3-Dimethylbut-2-ene", "2-Methylprop-1-ene", "3,4-Dimethylhex-3-ene"),
  ["D"],
  p(r"\(\mathrm{H_3C{-}CH_2{-}C(CH_3){=}C(CH_3){-}CH_2{-}CH_3}\)",
    "3,4-Dimethylhex-3-ene shows geometrical isomerism."))

q(84, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements:"),
  p("Statement I: Hydrated chlorides and bromides of Ca, Sr and Ba on heating undergo hydrolysis."),
  p("Statement II: Hydrated chlorides and bromides of Be and Mg on heating undergo dehydration."),
  p("In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is correct but Statement II is false.", "Statement I is incorrect but Statement II is true.",
       "Both Statement I and Statement II are true.", "Both Statement I and Statement II are false."),
  ["D"],
  p("Statement I: Hydrated chlorides and bromides of Ca, Sr, Ba on heating undergo dehydration.",
    "Statement II: Hydrated chlorides and bromides of Be and Mg on heating undergo hydrolysis.",
    "Both statements are false."))

q(85, "Haloalkanes and Haloarenes",
  p(r"The correct order for the rate of \(\alpha,\beta\)-dehydrohalogenation for the following compounds is ____.",
    img(85, 10, (170, 1120, 1100, 1322), "three iodides: (i) CH2=CH-CH2-CH2-I, (ii) CH3CH2CH2CH2-I (1-iodobutane), (iii) 2-iodobutane")),
  opts("(i) &lt; (ii) &lt; (iii)", "(ii) &lt; (i) &lt; (iii)", "(iii) &lt; (ii) &lt; (i)", "(ii) &lt; (iii) &lt; (i)"),
  ["D"],
  p(img(85, 11, (100, 110, 700, 610), "E2 elimination of the three iodides through their transition states, giving 1,3-butadiene, 1-butene and 2-butene"),
    "As the transition state and product stability are comparable, the order of dehydrohalogenation is the order of stability of the alkene formed."))

at(11)

q(86, "Chemical Bonding and Molecular Structure",
  p("How many number of tetrahedral voids are formed in 5 mol of a compound having cubic close packed structure? (Choose the correct option)."),
  opts(r"\(1.550 \times 10^{24}\)", r"\(3.011 \times 10^{25}\)", r"\(3.011 \times 10^{24}\)", r"\(6.022 \times 10^{24}\)"),
  ["D"],
  p("Number of tetrahedral voids in CCP = 2 x number of atoms in CCP",
    "Z = 4 for CCP: 4 atoms give 8 tetrahedral voids; 1 atom gives 2 tetrahedral voids.",
    r"For 5 mol: number of tetrahedral voids = \(5 \times 2 N_A = 10 \times 6.022 \times 10^{23} = 6.022 \times 10^{24}\)"))

q(87, "Coordination Compounds",
  p(r"Type of isomerism exhibited by compounds \(\mathrm{[Cr(H_2O)_6]Cl_3}\), \(\mathrm{[Cr(H_2O)_5Cl]Cl_2 \cdot H_2O}\), \(\mathrm{[Cr(H_2O)_4Cl_2]Cl \cdot 2H_2O}\) and the value of coordination number (CN) of central metal ion in all these compounds, respectively is:"),
  opts("Geometrical isomerism, CN = 2", "Optical isomerism, CN = 4", "Ionisation isomerism, CN = 4", "Solvate isomerism, CN = 6"),
  ["D"],
  p("Solvate isomerism, coordination number = 6.",
    "The number of water molecules present in the coordination sphere and in the ionisation sphere is different.",
    "Coordination number = 6"))

q(88, "Classification of Elements and Periodicity in Properties",
  p("The correct sequence given below containing neutral, acidic, basic and amphoteric oxide each, respectively, is:"),
  opts(r"NO, ZnO, \(\mathrm{CO_2}\), CaO", r"ZnO, NO, CaO, \(\mathrm{CO_2}\)", r"NO, \(\mathrm{CO_2}\), ZnO, CaO", r"NO, \(\mathrm{CO_2}\), CaO, ZnO"),
  ["D"],
  p("NO is a neutral oxide.",
    r"\(\mathrm{CO_2}\) is an acidic oxide: \(\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3}\) (carbonic acid).",
    "CaO is a basic oxide (Ca is an alkaline earth metal).",
    "ZnO is amphoteric (exhibits both acidic and basic character)."))

at(12)

q(89, "The d- and f-Block Elements",
  p("Read the following statements and choose the set of correct statements:"),
  p("(A) Chrome steel is used for cutting tools and crushing machines.",
    "(B) The fine dust of aluminium is used in paints and lacquers.",
    "(C) Copper is used for reduction of alcohol.",
    "(D) Zinc dust is used as a reducing agent in the manufacture of paints.",
    "(E) Iron is used for galvanising zinc."),
  p("Choose the most appropriate answer from the options given below:"),
  opts("(D) and (E) only", "(A) and (D) only", "(A), (B) and (D) only", "(B), (C) and (D) only"),
  ["C"],
  p("A - Correct", "B - Correct", "C - False (Cu is used for oxidation of alcohol)", "D - Correct", "E - False (Zn is used for galvanising iron)"))

q(90, "Amines",
  p("Choose the correct sequence of reagents in the conversion of 4-nitrotoluene to 2-bromotoluene."),
  opts(r"\(\mathrm{NaNO_2/HCl}\); Sn/HCl; \(\mathrm{Br_2}\); \(\mathrm{H_2O/H_3PO_2}\)",
       r"Sn/HCl; \(\mathrm{NaNO_2/HCl}\); \(\mathrm{Br_2}\); \(\mathrm{H_2O/H_3PO_2}\)",
       r"\(\mathrm{Br_2}\); Sn/HCl; \(\mathrm{NaNO_2/HCl}\); \(\mathrm{H_2O/H_3PO_2}\)",
       r"Sn/HCl; \(\mathrm{Br_2}\); \(\mathrm{NaNO_2/HCl}\); \(\mathrm{H_2O/H_3PO_2}\)"),
  ["C"],
  p(img(90, 12, (170, 760, 1130, 1130), "4-nitrotoluene brominated ortho to the methyl group, nitro reduced with Sn/HCl, diazotised with NaNO2/HCl, then H2O/H3PO2 gives 2-bromotoluene")))

q(91, "Chemical Bonding and Molecular Structure",
  p("How are edge length 'a' of the unit cell and radius 'r' of the sphere related to each other in ccp structure? (Choose correct option for your answer)."),
  opts(r"\(a = 2r\)", r"\(a = \frac{r}{2\sqrt{2}}\)", r"\(a = \frac{4r}{\sqrt{3}}\)", r"\(a = 2\sqrt{2}\, r\)"),
  ["D"],
  p("The given structure is face centred cubic (FCC) or cubic close packed (CCP).",
    img(91, 13, (230, 115, 650, 310), "face centred cubic unit cell and one face with atoms A, B, C touching along the face diagonal AC"),
    r"Face diagonal \(AC = \sqrt{2}\,a = 4r\)",
    r"\(a = \frac{4r}{\sqrt{2}} = 2\sqrt{2}\, r\)"))

at(13)

q(92, "Aldehydes, Ketones and Carboxylic Acids",
  p("Identify the product in the following reaction.",
    img(92, 13, (170, 600, 780, 712), "chlorocyclobutane treated with (i) KCN, (ii) H2O/HCl heat, (iii) Br2/red phosphorus, (iv) H2O gives the product")),
  opts(img(92, 13, (200, 715, 350, 830), "cyclobutane carbonyl bromide, cyclobutane ring bearing COBr"),
       img(92, 13, (562, 715, 740, 830), "1-bromocyclobutane-1-carboxylic acid"),
       img(92, 13, (200, 858, 350, 970), "1-bromo-1-chlorocyclobutane"),
       img(92, 13, (562, 858, 740, 970), "bromocyclobutane")),
  ["B"],
  p(img(92, 14, (200, 150, 1130, 532), "chlorocyclobutane to cyclobutyl cyanide with KCN, acid hydrolysis to cyclobutanecarboxylic acid, then Hell-Volhard-Zelinsky bromination with Br2/red phosphorus to 1-bromocyclobutane-1-carboxylic acid")))

at(14)

q(93, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Given below are two statements:"),
  p("Statement I: In an organic compound, when inductive and electromeric effects operate in opposite directions, the inductive effect predominates."),
  p("Statement II: Hyperconjugation is observed in o-xylene."),
  p("In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false.", "Statement I is false but Statement II is true.",
       "Both Statement I and Statement II are true.", "Both Statement I and Statement II are false."),
  ["B"],
  p("Statement I is false. The inductive effect is the weakest and a permanent effect, but the electromeric effect is the strongest and a temporary effect; it operates when a reagent approaches the substrate and dominates due to shifting of \\(\\pi\\) electrons during the reaction.",
    r"Statement II is true: the \(\alpha\) carbon of each methyl group (sp<sup>3</sup>) attached to the ring (sp<sup>2</sup>) has 3 \(\alpha\) hydrogens which show hyperconjugation."))

q(94, "Redox Reactions",
  p("The correct option for a redox couple is:"),
  opts("Both are oxidised forms involving same element.", "Both are reduced forms involving same element.",
       "Both the reduced and oxidized forms involve same element.", "Cathode and anode together."),
  ["C"],
  None)

at(15)

q(95, "The d- and f-Block Elements",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R)."),
  p("Assertion (A): Ionisation enthalpies of early actinoids are lower than for early lanthanoids."),
  p("Reason (R): Electrons are entering 5f orbitals in actinoids which experience greater shielding from nuclear charge."),
  p("In the light of the above statements, choose the correct answer from the options given below:"),
  opts("(A) is true but (R) is false.", "(A) is false but (R) is true.",
       "Both (A) and (R) are true and (R) is the correct explanation of (A).",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)."),
  ["C"],
  p("Both (A) and (R) are true and (R) is the correct explanation of (A): the ionisation enthalpies of the actinoids are lower than those of the lanthanoids, especially in the case of early metals, due to the more effective shielding of 5f electrons than 4f electrons."))

q(96, "Thermodynamics",
  p(r"Consider the following reaction: \(\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(g)}\), \(\Delta_rH^\circ = -483.64\) kJ. What is the enthalpy change for decomposition of one mole of water? (Choose the right option)."),
  opts("120.9 kJ", "241.82 kJ", "18 kJ", "100 kJ"),
  ["B"],
  p(r"(1) \(\mathrm{2H_2(g) + O_2(g) \rightarrow 2H_2O(g)}\), \(\Delta_rH^\circ = -483.64\) kJ",
    r"(2) \(\mathrm{2H_2O(g) \rightarrow 2H_2(g) + O_2(g)}\), \(\Delta_dH = -\Delta_rH^\circ\) (decomposition of two moles of water)",
    r"(3) \(\mathrm{H_2O(g) \rightarrow H_2(g) + \frac{1}{2}O_2(g)}\), \(\Delta_dH = ?\) (1 mole of water)",
    r"Eq (3) = Eq (2)/2, so \(\Delta_dH = \frac{-\Delta_rH^\circ}{2} = +\frac{483.64}{2}\) kJ",
    r"\(\Delta_dH = 241.82\) kJ/mol"))

q(97, "The p-Block Elements",
  p("Which statement is not true about photochemical smog?"),
  opts("Photochemical smog is harmful to humans but has no effect on plants.",
       "Plants like Pinus, Juniparus can help in reducing the photochemical smog.",
       "Photochemical smog occurs in warm, dry and sunny climate",
       "Common components of photochemical smog are ozone, nitric oxide, acrolein, formaldehyde and peroxyacetyl nitrate."),
  ["A"],
  p("Photochemical smog is harmful to humans as well as plants, especially as ozone is most toxic in photochemical smog."))

at(16)

q(98, "Solutions",
  p("Which amongst the following aqueous solutions electrolytes will have minimum elevation in boiling point? Choose the correct option."),
  opts("0.05 M NaCl", "0.1M KCl", r"0.1M \(\mathrm{MgSO_4}\)", "1M NaCl"),
  ["A"],
  p(r"Minimum elevation in boiling point is for 0.05 M NaCl: it becomes \(0.05 \times 2 = 0.1\) M in particles, the minimum number of solute particles."))

q(99, "Haloalkanes and Haloarenes",
  p("Identify 'X' in the following reaction.",
    img(99, 16, (170, 320, 700, 420), "1-bromo-4-chlorobenzene (1.0 mol) with Mg (1.0 mol) in dry ether gives an intermediate, then D2O gives X")),
  opts(img(99, 16, (205, 430, 365, 495), "1-chloro-4-deuterobenzene"),
       img(99, 16, (490, 430, 670, 495), "1,4-di(OD)benzene"),
       img(99, 16, (200, 498, 345, 578), "1,4-dideuterobenzene"),
       img(99, 16, (490, 498, 640, 578), "1-bromo-4-deuterobenzene")),
  ["A"],
  p("Br is the better leaving group, so Mg inserts at the C-Br bond to give the Grignard intermediate 4-chlorophenylmagnesium bromide (1.0 mol). Reaction with D<sub>2</sub>O replaces MgBr by D, giving 4-chloro-1-deuterobenzene (X)."))

q(100, "Alcohols, Phenols and Ethers",
  p("The major product formed in the following conversion is ____.",
    img(100, 16, (170, 975, 820, 1080), "2-(2-oxopropyl)cyclopentanone treated with (i) NaBH4, (ii) H2SO4 heat gives the major product")),
  opts(img(100, 16, (205, 1090, 400, 1165), "cyclopentene ring with the double bond to the substituted carbon, carrying a CH=CH-CH3 group"),
       img(100, 16, (570, 1090, 750, 1165), "cyclopentene ring carrying a CH2-CH=CH2 group"),
       img(100, 16, (205, 1190, 400, 1285), "2-(prop-1-enyl)cyclopent-2-enone"),
       img(100, 16, (565, 1170, 750, 1250), "cyclopent-2-ene ring with a CH=CH-CH3 group on C4")),
  ["A"],
  p(img(100, 17, (210, 130, 960, 450), "NaBH4 reduces both carbonyls to a diol; H2SO4/heat dehydration (E1) gives the conjugated diene, a cyclopentene carrying a propenyl group")))

paper.save()
