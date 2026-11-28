"""23 Jan 2025 Shift 2, Chemistry (Q51-Q75), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(51, "Coordination Compounds",
  p(r"Identify the coordination complexes in which the central metal ion has \(d^4\) configuration.",
    r"(A) \(\mathrm{[FeO_4]^{2-}}\)", r"(B) \(\mathrm{[Mn(CN)_6]^{3-}}\)", r"(C) \(\mathrm{[Fe(CN)_6]^{3-}}\)",
    r"(D) \(\mathrm{Cr_2(O{-}CO{-}Me)_4(H_2O)_2}\)", r"(E) \(\mathrm{[NiF_6]^{2-}}\)",
    "Choose the correct answer from the options given below:"),
  opts("(C) and (E) Only", "(B) and (D) Only", "(A), (B) and (E) Only", "(B), (C) and (D) Only"),
  ["B"],
  p(r"\(\mathrm{[FeO_4]^{2-}}\) : \(\mathrm{Fe^{6+}}\) : [Ar] \(4s^0 3d^2\)",
    r"\(\mathrm{[Mn(CN)_6]^{3-}}\) : \(\mathrm{Mn^{3+}}\) : [Ar] \(4s^0 3d^4\)",
    r"\(\mathrm{[Fe(CN)_6]^{3-}}\) : \(\mathrm{Fe^{3+}}\) : [Ar] \(4s^0 3d^5\)",
    r"\(\mathrm{Cr_2(O{-}CO{-}Me)_4(H_2O)_2}\) : \(\mathrm{Cr^{2+}}\) : [Ar] \(4s^0 3d^4\)",
    r"\(\mathrm{[NiF_6]^{2-}}\) : \(\mathrm{Ni^{4+}}\) : [Ar] \(4s^0 3d^6\)",
    r"\(\therefore\) Answer is (B) & (D) only"))

q(52, "Biomolecules",
  p(r"The \(\alpha\)-Helix and \(\beta\)-Pleated sheet structures of protein are associated with its :"),
  opts("quaternary structure", "primary structure", "tertiary structure", "secondary structure"),
  ["D"],
  None)

q(53, "Structure of Atom",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> For a given shell, the total number of allowed orbitals is given by \(n^2\).",
    r"<strong>Statement II :</strong> For any subshell, the spatial orientation of the orbitals is given by \(-\ell\) to \(+\ell\) values including zero.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is true but Statement II is false"),
  ["C"],
  p(r"Number of orbitals in \(n^{th}\) shell \(= n^2\); value of m for each orbital \(= -\ell\) to \(+\ell\) including zero."))

q(54, "Solutions",
  p("When a non-volatile solute is added to the solvent, the vapour pressure of the solvent decreases by 10 mm of Hg. The mole fraction of the solute in the solution is 0.2. What would be the mole fraction of the solvent if decrease in vapour pressure is 20 mm of Hg ?"),
  opts("0.4", "0.6", "0.2", "0.8"),
  ["B"],
  p(r"\(\because \frac{\Delta P}{P} = X_{\text{solute}}\)",
    r"\(\frac{P - P_s}{P} = X_{\text{solute}}\); \(\frac{10}{P} = 0.2\)",
    r"\(P = 50\) mm of Hg",
    "Further",
    r"\(\because \frac{\Delta P}{P} = X_{\text{solute}}\); \(\frac{20}{P} = X_{\text{solute}}\)",
    r"\(X_{\text{solute}} = \frac{20}{50} = \frac{2}{5} = 0.4\)",
    r"\(X_{\text{solvent}} = 1 - X_{\text{solute}} = 1 - 0.4 = 0.6\)"))

at(4)

q(55, "Equilibrium",
  p("Consider the reaction",
    r"\[\mathrm{X_2Y(g) \rightleftharpoons X_2(g) + \tfrac{1}{2}Y_2(g)}\]",
    r"The equation representing correct relationship between the degree of dissociation (x) of \(\mathrm{X_2Y(g)}\) with its equilibrium constant \(K_p\) is ______.",
    "Assume x to be very very small."),
  opts(r"\(x = \sqrt[3]{\frac{K_p}{2p}}\)", r"\(x = \sqrt[3]{\frac{2K_p^2}{p}}\)",
       r"\(x = \sqrt[3]{\frac{K_p}{p}}\)", r"\(x = \sqrt[3]{\frac{2K_p}{p}}\)"),
  ["B"],
  p(r"<table><tr><td></td><td>\(\mathrm{X_2Y(g)}\)</td><td>\(\rightleftharpoons\)</td><td>\(\mathrm{X_2(g)}\)</td><td>+</td><td>\(\mathrm{\tfrac{1}{2}Y_2(g)}\)</td></tr>"
    r"<tr><td>t = 0</td><td>\(P_0\)</td><td></td><td>0</td><td></td><td>0</td></tr>"
    r"<tr><td></td><td>\(P_0 - x\)</td><td></td><td>\(x\)</td><td></td><td>\(\frac{x}{2}\)</td></tr>"
    r"<tr><td></td><td>\(P_0 - P_0\alpha\)</td><td></td><td>\(P_0\alpha\)</td><td></td><td>\(P_0\frac{\alpha}{2}\)</td></tr></table>",
    r"\(P_T = P_0 + P_0\frac{\alpha}{2} = P_0\left(1 + \frac{\alpha}{2}\right)\)",
    r"\(K_P = \frac{P_0\alpha \cdot (P_0\alpha)^{1/2}}{\sqrt{2} \times P_0(1 - \alpha)} = \frac{P_0^{1/2}\alpha^{3/2}}{\sqrt{2}}\); \(\alpha = \sqrt[3]{\frac{2K_p^2}{P_0}}\)"))

q(56, "Haloalkanes and Haloarenes",
  p("The ascending order of relative rate of solvolysis of following compounds is :",
    img(56, 4, (165, 760, 885, 915), "(A) 1-bromo-1,4,4-trimethylcyclohexane, (B) 1-bromo-4-methyltetralin, (C) bromodiphenylmethane, (D) 3-bromo-2-methylpentane")),
  opts("(C) < (D) < (B) < (A)", "(D) < (A) < (B) < (C)", "(D) < (B) < (A) < (C)", "(C) < (B) < (A) < (D)"),
  ["B"],
  p("Rate of solvolysis of alkyl halides is determined by stability of carbocations; order of stability of carbocation is",
    img(56, 4, (165, 1040, 720, 1137), "diphenylmethyl cation > benzylic tetralin cation > tertiary cyclohexyl cation > secondary alkyl cation")))

q(57, "Electrochemistry",
  p("Standard electrode potentials for a few half cells are mentioned below :",
    r"\(E^\circ_{\mathrm{Cu^{2+}/Cu}} = 0.34\) V, \(E^\circ_{\mathrm{Zn^{2+}/Zn}} = -0.76\) V",
    r"\(E^\circ_{\mathrm{Ag^+/Ag}} = 0.80\) V, \(E^\circ_{\mathrm{Mg^{2+}/Mg}} = -2.37\) V",
    r"Which one of the following cells gives the most negative value of \(\Delta G^\circ\) ?"),
  opts(r"\(\mathrm{Zn|Zn^{2+}(1\,M)||Mg^{2+}(1\,M)|Mg}\)", r"\(\mathrm{Zn|Zn^{2+}(1\,M)||Ag^+(1\,M)|Ag}\)",
       r"\(\mathrm{Ag|Ag^+(1\,M)||Mg^{2+}(1\,M)|Mg}\)", r"\(\mathrm{Cu|Cu^{2+}(1\,M)||Ag^+(1\,M)|Ag}\)"),
  ["B"],
  p(r"\(\because \Delta G^\circ = -nFE^0_{\text{cell}}\)",
    r"\(\Rightarrow\) In all reactions n = 2 is same, so when \(E^0_{\text{cell}}\) is more +ve then \(\Delta G^\circ\) is more \(-\)ve",
    r"For a cell to be spontaneous \(E_{\text{cell}}\) should be +ve.",
    r"\(E^0_{\text{cell}} = E^\circ_{\mathrm{Ag^+/Ag}} - E^\circ_{\mathrm{Zn^{2+}/Zn}} = 0.80 - (-0.76) = 1.56\) V"))

at(5)

q(58, "Thermodynamics",
  p("The effect of temperature on spontaneity of reactions are represented as :",
    r"<table><tr><th></th><th>\(\Delta H\)</th><th>\(\Delta S\)</th><th>Temperature</th><th>Spontaneity</th></tr>"
    r"<tr><td>(A)</td><td>+</td><td>\(-\)</td><td>any T</td><td>Non Spontaneous</td></tr>"
    r"<tr><td>(B)</td><td>+</td><td>+</td><td>low T</td><td>Spontaneous</td></tr>"
    r"<tr><td>(C)</td><td>\(-\)</td><td>\(-\)</td><td>low T</td><td>Non Spontaneous</td></tr>"
    r"<tr><td>(D)</td><td>\(-\)</td><td>+</td><td>any T</td><td>Spontaneous</td></tr></table>",
    "The incorrect combinations are:"),
  opts("(B) and (D) only", "(A) and (C) only", "(B) and (C) only", "(A) and (D) only"),
  ["C"],
  p(r"<table><tr><th></th><th>\(\Delta H\)</th><th>\(\Delta S\)</th><th>Temperature</th><th>Spontaneity</th></tr>"
    r"<tr><td>(A)</td><td>+</td><td>\(-\)</td><td>any T</td><td>\(\Delta G\) = +ve, No; non spontaneous</td></tr>"
    r"<tr><td>(B)</td><td>+</td><td>+</td><td>Low T</td><td>\(\Delta G\) = \(-\)ve, Yes; spontaneous</td></tr>"
    r"<tr><td>(C)</td><td>\(-\)</td><td>\(-\)</td><td>Low T</td><td>\(\Delta G\) = \(-\)ve, Yes; spontaneous</td></tr>"
    r"<tr><td>(D)</td><td>\(-\)</td><td>+</td><td>any T</td><td>\(\Delta G\) = \(-\)ve, Yes; spontaneous</td></tr></table>",
    "(B) & (C) are incorrect"),
  note="The source's solution table prints row (B) as 'ΔG = −ve, Yes; spontaneous', which contradicts its own conclusion that (B) is incorrect; for ΔH > 0, ΔS > 0 at low T, ΔG > 0 (non-spontaneous). The answer (B) and (C) is right.")

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    "Consider the following reaction",
    img(59, 5, (170, 883, 500, 950), "ketone R2C=O plus water in equilibrium (constant K) with the gem-diol R2C(OH)2"),
    r"<strong>Statement (I) :</strong> In the case of formaldehyde (\(\mathrm{HCHO}\)), K is about 2280, due to small substituents, hydration is faster.",
    r"<strong>Statement (II) :</strong> In the case of trichloro acetaldehyde (\(\mathrm{CCl_3CHO}\)), K is about 2000 due to \(-\)I effect of \(-\)Cl.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["B"],
  p("In the HCHO there is least steric crowding that makes HCHO more reactive for Nucleophilic addition reaction.",
    r"In case of \(\mathrm{CCl_3CH{=}O}\), \(-\)I of Cl increases \(-\delta\) on \(\mathrm{{>}C{=}O}\) of \(\mathrm{CCl_3CH{=}O}\)"))

at(6)

q(60, "Hydrocarbons",
  p(r"Match List \(-\) I with List \(-\) II.",
    img(60, 6, (172, 150, 760, 528), "List-I: four C10H14 isomers (A)-(D) of methyl-substituted hexahydroindenes; List-II: ozonolysis products (I)-(IV), open-chain di- and tri-carbonyl compounds"),
    "Choose the <strong>correct</strong> answer from the given below:"),
  opts(r"(A) \(\to\) (II), (B) \(\to\) (III), (C) \(\to\) (I), (D) \(\to\) (IV)",
       r"(A) \(\to\) (I), (B) \(\to\) (IV), (C) \(\to\) (III), (D) \(\to\) (II)",
       r"(A) \(\to\) (III), (B) \(\to\) (II), (C) \(\to\) (I), (D) \(\to\) (IV)",
       r"(A) \(\to\) (III), (B) \(\to\) (IV), (C) \(\to\) (I), (D) \(\to\) (II)"),
  ["D"],
  p(img(60, 6, (170, 628, 700, 975), "ozonolysis (O3/H2O, Zn) of each isomer (A)-(D) and the carbonyl products formed")))

q(61, "Solutions",
  p(r"Consider a binary solution of two volatile liquid components 1 and 2. \(x_1\) and \(y_1\) are the mole fractions of component 1 in liquid and vapour phase, respectively. The slope and intercept of the linear plot of \(\frac{1}{x_1}\) vs \(\frac{1}{y_1}\) are given respectively as :"),
  opts(r"\(\frac{P_2^0}{P_1^0}, \frac{P_1^0 - P_2^0}{P_2^0}\)", r"\(\frac{P_1^0}{P_2^0}, \frac{P_1^0 - P_2^0}{P_2^0}\)",
       r"\(\frac{P_1^0}{P_2^0}, \frac{P_2^0 - P_1^0}{P_2^0}\)", r"\(\frac{P_2^0}{P_1^0}, \frac{P_2^0 - P_1^0}{P_2^0}\)"),
  ["C"],
  p(r"\(P_T = X_1P_1^0 + X_2P_2^0 = X_1P_1^0 + (1 - X_1)P_2^0\)",
    r"\(P_T = (P_1^0 - P_2^0)X_1 + P_2^0\) ............ (1)",
    r"\(P_1 = X_1P_1^0 = Y_1 \cdot P_T\); \(P_T = \frac{X_1P_1^0}{Y_1}\) ............ (2)",
    "from (1) & (2)",
    r"\(\frac{X_1P_1^0}{Y_1} = (P_1^0 - P_2^0)X_1 + P_2^0\)",
    r"\(\frac{1}{Y_1} = \frac{P_1^0 - P_2^0}{P_1^0} + \left(\frac{P_2^0}{P_1^0}\right)\frac{1}{X_1}\)",
    r"\(\left(\frac{P_1^0}{P_2^0}\right)\frac{1}{Y_1} = \frac{P_1^0 - P_2^0}{P_2^0} + \frac{1}{X_1}\)",
    r"\(\frac{1}{X_1} = \left(\frac{P_1^0}{P_2^0}\right)\frac{1}{Y_1} + \frac{P_2^0 - P_1^0}{P_2^0}\)",
    r"Slope \(= \frac{P_1^0}{P_2^0}\) & intercept \(= \frac{P_2^0 - P_1^0}{P_2^0}\)"))

at(7)

q(62, "The p-Block Elements",
  p("Identify A, B and C in the given below reaction sequence",
    img(62, 7, (172, 555, 778, 630), "A with HNO3 gives Pb(NO3)2; with H2SO4 gives B; with (1) ammonium acetate (2) acetic acid (3) K2CrO4 gives C, a yellow ppt")),
  opts(r"\(\mathrm{PbCl_2, PbSO_4, PbCrO_4}\)", r"\(\mathrm{PbS, PbSO_4, PbCrO_4}\)",
       r"\(\mathrm{PbS, PbSO_4, Pb(CH_3COO)_2}\)", r"\(\mathrm{PbCl_2, Pb(SO_4)_2, PbCrO_4}\)"),
  ["B"],
  p(img(62, 7, (170, 712, 925, 785), "PbS (A) with HNO3 gives Pb(NO3)2, with H2SO4 gives PbSO4 (B), then ammonium acetate, acetic acid and K2CrO4 give yellow PbCrO4")))

q(63, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    "<strong>Statement (I) :</strong> The boiling points of alcohols and phenols increase with increase in the number of C-atoms.",
    "<strong>Statement (II) :</strong> The boiling points of alcohols and phenols are higher in comparison to other class of compounds such as ethers, haloalkanes.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["D"],
  p(r"Boiling point \(\propto\) Molecular mass",
    "Boiling points of alcohols & phenols are higher due to intermolecular hydrogen bonding."))

q(64, "The d- and f-Block Elements",
  p(r"Match List \(-\) I with List \(-\) II.",
    r"<table><tr><th colspan='2'>List - I</th><th colspan='2'>List - II</th></tr>"
    r"<tr><td>(A)</td><td>Bronze</td><td>(I)</td><td>Cu, Ni</td></tr>"
    r"<tr><td>(B)</td><td>Brass</td><td>(II)</td><td>Fe, Cr, Ni, C</td></tr>"
    r"<tr><td>(C)</td><td>UK silver coin</td><td>(III)</td><td>Cu, Zn</td></tr>"
    r"<tr><td>(D)</td><td>Stainless steel</td><td>(IV)</td><td>Cu, Sn</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts(r"(A) \(\to\) (III), (B) \(\to\) (IV), (C) \(\to\) (II), (D) \(\to\) (I)",
       r"(A) \(\to\) (IV), (B) \(\to\) (III), (C) \(\to\) (I), (D) \(\to\) (II)",
       r"(A) \(\to\) (IV), (B) \(\to\) (II), (C) \(\to\) (III), (D) \(\to\) (I)",
       r"(A) \(\to\) (III), (B) \(\to\) (I), (C) \(\to\) (IV), (D) \(\to\) (II)"),
  ["B"],
  p(r"Bronze \(\equiv\) Cu (75–90%) + Sn (10–25%)",
    r"Brass \(\equiv\) Cu (60–80%) + Zn (20–40%)",
    "UK silver coin = Cu (75%) + Ni (25%)",
    "Stainless steel = Cr (12 – 14%) + Ni (2 – 4%)"))

at(8)

q(65, "Classification of Elements and Periodicity in Properties",
  p("Given below are two statements about X-ray spectra of elements :",
    r"<strong>Statement (I) :</strong> A plot of \(\sqrt{\nu}\) (\(\nu\) = frequency of X-rays emitted) vs atomic mass is a straight line.",
    r"<strong>Statement (II) :</strong> A plot of \(\nu\) (\(\nu\) = frequency of X-rays emitted) vs atomic number is a straight line.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["D"],
  p(r"\(\sqrt{\nu} \propto Z_{\text{eff}}\)",
    r"\(\sqrt{\nu} = a(Z - b)\)",
    r"\(\therefore\) where a & b are constant, Z = Atomic number",
    r"\(\because \sqrt{\nu}\) vs Z is a straight line",
    r"\(\therefore\) Both statements are false."))

q(66, "The d- and f-Block Elements",
  p("Consider the following reactions",
    r"\[\mathrm{K_2Cr_2O_7 \xrightarrow[-H_2O]{KOH} [A] \xrightarrow[-H_2O]{H_2SO_4} [B] + K_2SO_4}\]",
    "The products [A] and [B], respectively are :"),
  opts(r"\(\mathrm{K_2Cr_2O_7}\) and \(\mathrm{Cr_2O_3}\)", r"\(\mathrm{K_2Cr(OH)_6}\) and \(\mathrm{Cr_2O_3}\)",
       r"\(\mathrm{K_2CrO_4}\) and \(\mathrm{K_2Cr_2O_7}\)", r"\(\mathrm{K_2CrO_4}\) and \(\mathrm{CrO}\)"),
  ["C"],
  p(r"\(\mathrm{K_2Cr_2O_7 \xrightarrow[-H_2O]{KOH} \underset{(A)}{K_2CrO_4} \xrightarrow[-H_2O]{H_2SO_4} \underset{(B)}{K_2Cr_2O_7} + K_2SO_4}\)",
    "The chromates and dichromate are inter convertible in aq. solution depending upon pH of solution.",
    r"\(\mathrm{Cr_2O_7^{2-} + 2OH^- \longrightarrow 2CrO_4^{2-} + H_2O}\)",
    r"\(\mathrm{2CrO_4^{2-} + 2H^+ \longrightarrow Cr_2O_7^{2-} + H_2O}\)"),
  note="Option 3 is printed as 'K2Cr2O4 and K2Cr2O7'; corrected to K2CrO4 (chromate), as in the source's own solution.")

q(67, "Chemical Kinetics",
  p("Which of the following graphs most appropriately represents a zero order reaction ?"),
  opts(img(67, 8, (195, 1022, 402, 1182), "reactant concentration decreasing linearly with time"),
       img(67, 8, (630, 1018, 840, 1180), "reactant concentration constant with time"),
       img(67, 8, (195, 1185, 388, 1342), "rate decreasing linearly with time"),
       img(67, 8, (630, 1185, 840, 1344), "concentration decaying exponentially with time")),
  ["A"],
  p("Zero order :",
    r"Rate \(= K \cdot [A]^0\)",
    r"Rate \(= K\) = constant",
    r"\(\because C_t = C_0 - Kt\), \(C_t\) (reactant concentration)",
    img(67, 9, (240, 240, 385, 357), "graph decreasing linearly with time")),
  note="The working ends with a 'Rate vs Time' falling straight line, although it states that rate is constant; option 1 (concentration falling linearly) is the zero-order graph.")

at(9)

q(68, "The p-Block Elements",
  p("Given below are the atomic numbers of some group 14 elements. The atomic number of the element with lowest melting point is :"),
  opts("50", "14", "6", "82"),
  ["A"],
  p("<table><tr><th>Group-14</th><th>Atomic No.</th><th>Melting point</th></tr>"
    "<tr><td>C</td><td>6</td><td>4373 K</td></tr>"
    "<tr><td>Si</td><td>14</td><td>1693 K</td></tr>"
    "<tr><td>Sn</td><td>50</td><td>505 K</td></tr>"
    "<tr><td>Pb</td><td>82</td><td>600 K</td></tr></table>"))

q(69, "Equilibrium",
  p(r"pH of water is 7 at \(25^\circ\)C. If water is heated to \(80^\circ\)C, it's pH will :"),
  opts("Decrease", r"\(\mathrm{H^+}\) concentration increases, \(\mathrm{OH^-}\) concentration decrease", "Increase", "Remains the same"),
  ["A"],
  p(r"pH of water at \(25^\circ\) = 7",
    r"\(\mathrm{pH = pOH} = \frac{\mathrm{p}K_w}{2} = \frac{14}{2} = 7\); at \(80^\circ\)C, \(K_w \uparrow\), \(\mathrm{p}K_w \downarrow\)",
    r"\(\therefore \mathrm{pH = pOH} = \frac{\mathrm{p}K_w}{2} \downarrow\)",
    "Ans. (1) decrease"))

q(70, "Alcohols, Phenols and Ethers",
  p("Identify the products [A] and [B], respectively in the following reaction :",
    img(70, 9, (170, 905, 645, 1002), "chlorobenzene with (i) NaOH, 623 K, 300 atm (ii) H+ gives [A]; [A] with Na2Cr2O7/H2SO4 gives [B]")),
  opts(img(70, 9, (200, 1000, 445, 1130), "[A] phenol, [B] sodium phenoxide"),
       img(70, 9, (630, 1000, 840, 1132), "[A] phenol, [B] p-benzoquinone"),
       img(70, 9, (200, 1130, 410, 1232), "[A] benzene, [B] phenol"),
       img(70, 9, (630, 1134, 840, 1234), "[A] benzene, [B] cyclohexa-2,4-dienone")),
  ["B"],
  p(img(70, 9, (170, 1256, 610, 1390), "chlorobenzene with NaOH at 300 atm gives phenol, which Na2Cr2O7/H+ oxidises to p-benzoquinone")))

at(10)

q(71, "Some Basic Concepts of Chemistry",
  p("When 81.0 g of aluminium is allowed to react with 128.0 g of oxygen gas, the mass of aluminium oxide produced in grams is ______. (Nearest integer)",
    "Given :", r"Molar mass of Al is 27.0 g mol\(^{-1}\)", r"Molar mass of O is 16.0 g mol\(^{-1}\)"),
  [], {"value": 153, "tolerance": 0},
  p(r"\(\mathrm{4Al(s) + 3O_2(g) \longrightarrow 2Al_2O_3(s)}\)",
    r"81 g Al: \(\frac{81}{27} = 3\) mol; 128 g \(\mathrm{O_2}\): \(\frac{128}{32} = 4\) mol",
    r"Mole coeff. \(\frac{3}{4} = 0.75\), \(\frac{4}{3} = 1.33\)",
    r"Al is L.R. & \(\mathrm{O_2}\) is E.R.",
    r"\(\frac{n_{\mathrm{Al}}}{4} = \frac{n_{\mathrm{O_2}}}{3} = \frac{n_{\mathrm{Al_2O_3}}}{2}\)",
    r"\(\frac{3\ \text{mol}}{4} = \frac{n_{\mathrm{Al_2O_3}}}{2}\)",
    r"\(n_{\mathrm{Al_2O_3}} = 1.5\) mol",
    r"\(w_{\mathrm{Al_2O_3}} = 1.5 \times 102 = 153\) g"))

q(72, "Some Basic Concepts of Chemistry",
  p(r"0.01 mole of an organic compound (X) containing 10% hydrogen, on complete combustion produced 0.9 g \(\mathrm{H_2O}\). Molar mass of (X) is ______ g mol\(^{-1}\)."),
  [], {"value": 100, "tolerance": 0},
  p(r"\(\%\mathrm{H} = \frac{2 \times m_1}{18 \times n \times M} \times 100\); \(10 = \frac{2 \times 0.9 \times 100}{18 \times 0.01 \times M}\), so \(M = 100\)",
    "OR",
    r"Compound + \(\mathrm{O_2} \longrightarrow\) ... + \(\mathrm{H_2O}\): 0.01 mol compound, 0.9 g \(\mathrm{H_2O}\), 10% Hydrogen",
    r"\(n_{\mathrm{H}} = n_{\mathrm{H_2O}} \times 2 = \frac{0.9}{18} \times 2 = 0.1\) mol",
    r"\(w_{\mathrm{H}} = 0.1 \times 1\) g \(= 0.1\) g",
    r"% of H \(= \frac{0.1}{0.01 \times M} \times 100\)",
    r"\(10 = \frac{10}{0.01 \times M}\)",
    r"M = 100 g/mol"))

q(73, "Hydrocarbons",
  p(r"A compound 'X' absorbs 2 moles of hydrogen and 'X' upon oxidation with \(\mathrm{KMnO_4 | H^+}\) gives \(\mathrm{CH_3COCH_3}\), \(\mathrm{CH_3COOH}\) and \(\mathrm{CH_3COCH_2CH_2COOH}\).",
    r"The total number of \(\sigma\) bonds present in the compound 'X' is ______."),
  [], {"value": 27, "tolerance": 0},
  p(img(73, 11, (170, 120, 680, 278), "X, (CH3)2C=C(CH3)CH2CH2CH=CHCH3, takes up 2 H2 over Ni and on oxidative cleavage gives acetone, levulinic acid and acetic acid")))

at(11)

q(74, "Thermodynamics",
  p(r"The bond dissociation enthalpy of \(\mathrm{X_2}\) \(\Delta H^0_{\text{bond}}\) calculated from the given data is ______ kJ mol\(^{-1}\). (Nearest integer)",
    r"\(\mathrm{M^+X^-(s) \rightarrow M^+(g) + X^-(g)}\) \(\Delta H^0_{\text{lattice}} = 800\) kJ mol\(^{-1}\)",
    r"\(\mathrm{M(s) \rightarrow M(g)}\) \(\Delta H^0_{\text{sub}} = 100\) kJ mol\(^{-1}\)",
    r"\(\mathrm{M(g) \rightarrow M^+(g) + e^-(g)}\) \(\Delta H^0_i = 500\) kJ mol\(^{-1}\)",
    r"\(\mathrm{X(g) + e^-(g) \rightarrow X^-(g)}\) \(\Delta H^0_{eg} = -300\) kJ mol\(^{-1}\)",
    r"\(\mathrm{M(s) + \tfrac{1}{2}X_2(g) \rightarrow M^+X^-(s)}\) \(\Delta H^0_f = -400\) kJ mol\(^{-1}\)",
    r"[Given : \(\mathrm{M^+X^-}\) is a pure ionic compound and X forms a diatomic molecule \(\mathrm{X_2}\) in gaseous state]"),
  [], {"value": 200, "tolerance": 0},
  p(img(74, 11, (170, 630, 480, 812), "Born-Haber cycle for M+X- from M(s) and half X2(g)"),
    "According to Hess's law",
    r"\(\Delta H_f = \Delta H_{\text{sub}} + \Delta H_{\text{I.E}_1} + \frac{1}{2}\Delta H_{\text{BDE}} + \Delta H_{eg} + \Delta H_{\text{Lattice}}\)",
    r"\(-400 = 100 + 500 + \frac{1}{2}\Delta H_{\text{BDE}} + (-300) - 800\)",
    r"\(+100 = \frac{1}{2}\Delta H_{\text{BDE}}\); \(\Delta H_{\text{BDE}} = 200\) kJ/mol"))

q(75, "Amines",
  p("Consider the following sequence of reactions.",
    img(75, 11, (175, 1080, 1068, 1342), "4-ethoxyaniline with (i) NaNO2, HCl at 0-5 °C gives (A); (A) with (i) phenol, NaOH (ii) dil. HCl gives (B), C14H14N2O2; (B) with (i) NaOH (ii) CH3CH2Br gives (C), C16H18N2O2"),
    r"Total number of \(sp^3\) hybridised carbon atoms in the major product C formed is ______."),
  [], {"value": 4, "tolerance": 0},
  p(img(75, 12, (95, 150, 970, 455), "diazotisation of 4-ethoxyaniline, coupling with phenol to 4-ethoxy-4'-hydroxyazobenzene (B), then ethylation to 4,4'-diethoxyazobenzene (C) with four sp3 carbons")))


paper.save()
