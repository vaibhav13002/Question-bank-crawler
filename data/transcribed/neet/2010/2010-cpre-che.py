"""AIPMT (NEET) 2010 Preliminary, code A, Chemistry (Q51 - Q100 as printed), from Aakash's paper with hints and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cpre-che")
q, img, at = paper.q, paper.img, paper.at

SB = "Syllabus: s-Block Elements (not in the NEET 2026 syllabus)"

at(15)

q(51, "Electrochemistry",
  p("An increase in equivalent conductance of a strong electrolyte with dilution is mainly due to"),
  opts("Increase in number of ions", "Increase in ionic mobility of ions",
       "100% ionisation of electrolyte at normal dilution",
       "Increase in both i.e. number of ions and ionic mobility of ions"),
  ["B"],
  p("In strong electrolyte, number of ions remains constant so equivalent conductance increases due to increase in ionic mobility"))

q(52, "Some Basic Concepts of Chemistry",
  p(r"25.3 g of sodium carbonate, \(\mathrm{Na_2CO_3}\) is dissolved in enough water to make 250 mL of solution. If sodium carbonate dissociates completely, molar concentration of sodium ion, \(\mathrm{Na^+}\) and carbonate ions, \(\mathrm{CO_3^{2-}}\) are respectively (Molar mass of \(\mathrm{Na_2CO_3}\) = 106 g mol<sup>-1</sup>)"),
  opts("0.477 M and 0.477 M", "0.955 M and 1.910 M", "1.910 M and 0.955 M", "1.90 M and 1.910 M"),
  ["C"],
  p(r"Molarity = \(\frac{25.3}{106} \times \frac{1000}{250} = 0.955\) M",
    r"\(\mathrm{Na_2CO_3 \rightarrow 2Na^+ + CO_3^{2-}}\)",
    r"\(\mathrm{[Na^+]} = 2 \times 0.955 = 1.910\) M, \(\mathrm{[CO_3^{2-}]} = 0.955\) M"))

at(16)

q(53, "Classification of Elements and Periodicity in Properties",
  p("Property of the alkaline earth metals that increase with their atomic number"),
  opts("Electronegativity", "Solubility of their hydroxides in water", "Solubility of their sulphates in water", "Ionization energy"),
  ["B"],
  p("Solubility of alkaline earth metals increases with increase in atomic number"),
  note=SB)

q(54, "The d- and f-Block Elements",
  p("Which of the following pairs has the same size?"),
  opts(r"\(\mathrm{Zn^{2+}, Hf^{4+}}\)", r"\(\mathrm{Fe^{2+}, Ni^{2+}}\)", r"\(\mathrm{Zr^{4+}, Ti^{4+}}\)", r"\(\mathrm{Zr^{4+}, Hf^{4+}}\)"),
  ["D"],
  p(r"\(\mathrm{Zr^{4+}}\) and \(\mathrm{Hf^{4+}}\) have similar ionic radii due to lanthanoid contraction"))

q(55, "Equilibrium",
  p(r"In a buffer solution containing equal concentration of \(\mathrm{B^-}\) and HB, the \(K_b\) for \(\mathrm{B^-}\) is \(10^{-10}\). The pH of buffer solution is"),
  opts("4", "10", "7", "6"),
  ["A"],
  p(r"\(\mathrm{pOH = pK_b + \log\frac{[HB]}{[B^-]}}\)",
    r"pOH = 10 (since concentration of \(\mathrm{[B^-]}\) = [HB])",
    r"\(\therefore\) pH = 14 - 10 = 4"))

q(56, "Solutions",
  p("An aqueous solution is 1.00 molal in KI. Which change will cause the vapour pressure of the solution to increase?"),
  opts("Addition of water", "Addition of NaCl", r"Addition of \(\mathrm{Na_2SO_4}\)", "Addition of 1.00 molal KI"),
  ["A"],
  p("With addition of water, concentration decreases thus vapour pressure increases"))

q(57, "Equilibrium",
  p(r"What is \(\mathrm{[H^+]}\) in mol/L of a solution that is 0.20 M in \(\mathrm{CH_3COONa}\) and 0.10 M in \(\mathrm{CH_3COOH}\)? \(K_a\) for \(\mathrm{CH_3COOH}\) = \(1.8 \times 10^{-5}\)."),
  opts(r"\(9.0 \times 10^{-6}\)", r"\(3.5 \times 10^{-4}\)", r"\(1.1 \times 10^{-5}\)", r"\(1.8 \times 10^{-5}\)"),
  ["A"],
  p(r"\(\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}\)",
    r"\(\mathrm{CH_3COONa \rightarrow CH_3COO^- + Na^+}\)",
    r"\(K_a = \frac{[\mathrm{CH_3COO^-}][\mathrm{H^+}]}{[\mathrm{CH_3COOH}]}\)",
    r"\([\mathrm{CH_3COOH}] = C - x \approx C = 0.1\) M, \([\mathrm{CH_3COO^-}] = 0.2 + x \approx 0.2\) M",
    r"\(\therefore [\mathrm{H^+}] = \frac{K_a[\mathrm{CH_3COOH}]}{[\mathrm{CH_3COO^-}]} = 1.8 \times 10^{-5} \times \frac{0.1}{0.2}\)",
    r"\([\mathrm{H^+}] = 9 \times 10^{-6}\)"))

at(17)

q(58, "Chemical Kinetics",
  p(r"For the reaction \(\mathrm{N_2O_5(g) \rightarrow 2NO_2(g) + \frac{1}{2}O_2(g)}\) the value of rate of disappearance of \(\mathrm{N_2O_5}\) is given as \(6.25 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>. The rate of formation of \(\mathrm{NO_2}\) and \(\mathrm{O_2}\) is given respectively as:"),
  opts(r"\(1.25 \times 10^{-2}\) mol L<sup>-1</sup>s<sup>-1</sup> and \(6.25 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>",
       r"\(6.25 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup> and \(6.25 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>",
       r"\(1.25 \times 10^{-2}\) mol L<sup>-1</sup>s<sup>-1</sup> and \(3.125 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>",
       r"\(6.25 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup> and \(3.125 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>"),
  ["C"],
  p(r"\(-\frac{d[\mathrm{N_2O_5}]}{dt} = \frac{1}{2}\frac{d[\mathrm{NO_2}]}{dt} = \frac{2\,d[\mathrm{O_2}]}{dt}\)",
    r"\(\frac{d[\mathrm{NO_2}]}{dt} = -2\frac{d[\mathrm{N_2O_5}]}{dt} = 2 \times 6.25 \times 10^{-3} = 1.25 \times 10^{-2}\) mol L<sup>-1</sup>s<sup>-1</sup>",
    r"\(\frac{d[\mathrm{O_2}]}{dt} = -\frac{1}{2}\frac{d[\mathrm{N_2O_5}]}{dt} = \frac{1}{2} \times 6.25 \times 10^{-3} = 3.125 \times 10^{-3}\) mol L<sup>-1</sup>s<sup>-1</sup>"))

q(59, "Thermodynamics",
  p(r"Standard entropies of \(\mathrm{X_2}\), \(\mathrm{Y_2}\) and \(\mathrm{XY_3}\) are 60, 40 and 50 JK<sup>-1</sup>mol<sup>-1</sup> respectively. For the reaction \(\frac{1}{2}\mathrm{X_2} + \frac{3}{2}\mathrm{Y_2} \rightleftharpoons \mathrm{XY_3}\), \(\Delta H = -30\) kJ to be at equilibrium, the temperature should be"),
  opts("500 K", "750 K", "1000 K", "1250 K"),
  ["B"],
  p(r"\(\Delta S^\circ = \sum S^\circ_P - \sum S^\circ_R = 50 - (30 + 60) = -40\) JK<sup>-1</sup>mol<sup>-1</sup>",
    r"\(T = \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{-30 \times 10^3}{-40} = 750\) K"))

at(18)

q(60, "Chemical Kinetics",
  p(r"During the kinetic study of the reaction 2A + B \(\rightarrow\) C + D, following results were obtained",
    "<table><tr><th>Run</th><th>[A] / mol L<sup>-1</sup></th><th>[B] / mol L<sup>-1</sup></th><th>Initial rate of formation of D / mol L<sup>-1</sup>min<sup>-1</sup></th></tr>"
    "<tr><td>I</td><td>0.1</td><td>0.1</td><td>6.0 × 10<sup>-3</sup></td></tr>"
    "<tr><td>II</td><td>0.3</td><td>0.2</td><td>7.2 × 10<sup>-2</sup></td></tr>"
    "<tr><td>III</td><td>0.3</td><td>0.4</td><td>2.88 × 10<sup>-1</sup></td></tr>"
    "<tr><td>IV</td><td>0.4</td><td>0.1</td><td>2.40 × 10<sup>-2</sup></td></tr></table>",
    "Based on the above data which one of the following is correct?"),
  opts(r"rate = k[A][B]<sup>2</sup>", r"rate = k[A]<sup>2</sup>[B]", "rate = k[A][B]", r"rate = k[A]<sup>2</sup>[B]<sup>2</sup>"),
  ["A"],
  p(r"\(\frac{7.2 \times 10^{-2}}{2.88 \times 10^{-1}} = \frac{[0.2]^b[0.3]^a}{[0.4]^b[0.3]^a}\)",
    r"\(\therefore \frac{1}{4} = \frac{1}{2^b}\), \(2^2 = 2^b\), b = 2",
    r"\(\frac{6 \times 10^{-3}}{2.4 \times 10^{-2}} = \frac{[0.1]^a[0.1]^b}{[0.4]^a[0.1]^b}\)",
    r"\(\frac{1}{4} = \frac{1}{4^a}\), \(4^1 = 4^a\), a = 1"))

q(61, "Electrochemistry",
  p(r"For the reduction of silver ions with copper metal, the standard cell potential was found to be +0.46 V at 25\(^\circ\)C. The value of standard Gibbs energy, \(\Delta G^0\) will be (F = 96500 C mol<sup>-1</sup>)"),
  opts("-98.0 kJ", "-89.0 kJ", "-89.0 J", "-44.5 kJ"),
  ["B"],
  p(r"\(\mathrm{Cu + 2Ag^+ \rightarrow Cu^{2+} + 2Ag}\)",
    r"\(\Delta G^\circ = -nFE^\circ = -2 \times 96500 \times 0.46 = -88780\) J \(\approx -89\) kJ"))

at(19)

q(62, "Chemical Bonding and Molecular Structure",
  p("Which one of the following species does not exist under normal conditions?"),
  opts(r"\(\mathrm{Li_2}\)", r"\(\mathrm{Be_2^+}\)", r"\(\mathrm{Be_2}\)", r"\(\mathrm{B_2}\)"),
  ["C"],
  p(r"Bond order of \(\mathrm{Be_2}\) is zero so, does not exist."))

q(63, "Chemical Bonding and Molecular Structure",
  p("AB crystallizes in a body centred cubic lattice with edge length 'a' equal to 387 pm. The distance between two oppositively charged ions in the lattice is"),
  opts("300 pm", "335 pm", "250 pm", "200 pm"),
  ["B"],
  p(r"\(2(r_+ + r_-) = \sqrt{3}\,a\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(64, "Chemical Kinetics",
  p(r"For an endothermic reaction, energy of activation is \(E_a\) and enthalpy of reaction is \(\Delta H\) (both of these in kJ/mol). Minimum value of \(E_a\) will be"),
  opts("Equal to zero", r"Less than \(\Delta H\)", r"Equal to \(\Delta H\)", r"More than \(\Delta H\)"),
  ["D"],
  p(img(64, 19, (115, 925, 335, 1120), "potential energy against progress of reaction for an endothermic reaction: products P lie above reactants R by delta H, and the activation energy Ea is measured from R to the top of the barrier")))

q(65, "The d- and f-Block Elements",
  p(r"Which one of the following ions has electronic configuration \(\mathrm{[Ar]3d^6}\)?",
    "(At. nos. Mn = 25, Fe = 26, Co = 27, Ni = 28)"),
  opts(r"\(\mathrm{Co^{3+}}\)", r"\(\mathrm{Ni^{3+}}\)", r"\(\mathrm{Mn^{3+}}\)", r"\(\mathrm{Fe^{3+}}\)"),
  ["A"],
  p(r"\(\mathrm{Co = [Ar]3d^7 4s^2}\)", r"\(\therefore \mathrm{Co^{3+} = [Ar]3d^6}\)"))

at(20)

q(66, "Equilibrium",
  p(r"In which of the following equilibrium \(K_C\) and \(K_P\) are not equal?"),
  opts(r"\(\mathrm{2C(s) + O_2(g) \rightleftharpoons 2CO(g)}\)",
       r"\(\mathrm{2NO(g) \rightleftharpoons N_2(g) + O_2(g)}\)",
       r"\(\mathrm{SO_2(g) + NO_2(g) \rightleftharpoons SO_3(g) + NO(g)}\)",
       r"\(\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}\)"),
  ["A"],
  None,
  note="Answer: printed (1) is correct; the printed solution writes the reaction as 2C(g) + O2(g) = 2CO2(g) with delta n = 0, which does not match option (1) (2C(s) + O2(g) = 2CO(g), delta n(g) = 1, so Kp = Kc(RT) and Kp differs from Kc); solution dropped.")

q(67, "Equilibrium",
  p(r"If pH of a saturated solution of \(\mathrm{Ba(OH)_2}\) is 12, the value of its \(K_{(SP)}\) is"),
  opts(r"\(5.00 \times 10^{-7}\) M<sup>3</sup>", r"\(4.00 \times 10^{-6}\) M<sup>3</sup>", r"\(4.00 \times 10^{-7}\) M<sup>3</sup>", r"\(5.00 \times 10^{-6}\) M<sup>3</sup>"),
  ["A"],
  p(r"pH = 12, so pOH = 2, \(\therefore [\mathrm{OH^-}] = 10^{-2}\)",
    r"\(\mathrm{Ba(OH)_2 \rightleftharpoons Ba^{2+} + 2OH^-}\) (S and 2S)",
    r"\(2S = 10^{-2}\), \(S = \frac{10^{-2}}{2} = 5 \times 10^{-3}\) M",
    r"\(K_{SP} = [\mathrm{Ba^{2+}}][\mathrm{OH^-}]^2 = [5 \times 10^{-3}][10^{-2}]^2 = 5 \times 10^{-7}\) M<sup>3</sup>"))

q(68, "The d- and f-Block Elements",
  p("Which of the following ions will exhibit colour in aqueous solutions?"),
  opts(r"\(\mathrm{Sc^{3+}}\) (z = 21)", r"\(\mathrm{La^{3+}}\) (z = 57)", r"\(\mathrm{Ti^{3+}}\) (z = 22)", r"\(\mathrm{Lu^{3+}}\) (z = 71)"),
  ["C"],
  p(r"\(\mathrm{Ti^{3+} = 3d^1}\), \(\mathrm{Ti^{3+}}\) contains an unpaired electron so will exhibit colour in aqueous solution"))

q(69, "Chemical Bonding and Molecular Structure",
  p("The correct order of increasing bond angles in the following species is"),
  opts(r"\(\mathrm{ClO_2^- \lt Cl_2O \lt ClO_2}\)", r"\(\mathrm{Cl_2O \lt ClO_2 \lt ClO_2^-}\)",
       r"\(\mathrm{ClO_2 \lt Cl_2O \lt ClO_2^-}\)", r"\(\mathrm{Cl_2O \lt ClO_2^- \lt ClO_2}\)"),
  ["A"],
  None)

q(70, "Classification of Elements and Periodicity in Properties",
  p("Which one of the following compounds is a peroxide?"),
  opts(r"\(\mathrm{NO_2}\)", r"\(\mathrm{KO_2}\)", r"\(\mathrm{BaO_2}\)", r"\(\mathrm{MnO_2}\)"),
  ["C"],
  p(r"\(\mathrm{BaO_2}\) has peroxide linkage"),
  note=SB)

at(21)

q(71, "Chemical Bonding and Molecular Structure",
  p(r"In which of the following pairs of molecules/ions, the central atoms have \(sp^2\) hybridization?"),
  opts(r"\(\mathrm{BF_3}\) and \(\mathrm{NH_2^-}\)", r"\(\mathrm{NO_2^-}\) and \(\mathrm{NH_3}\)", r"\(\mathrm{BF_3}\) and \(\mathrm{NO_2^-}\)", r"\(\mathrm{NH_2^-}\) and \(\mathrm{H_2O}\)"),
  ["C"],
  p(r"\(\mathrm{BF_3}\) and \(\mathrm{NO_2^-}\) are \(sp^2\) while \(\mathrm{NH_2^-}\), \(\mathrm{NH_3}\) and \(\mathrm{H_2O}\) are \(sp^3\) hybridised"))

q(72, "Classification of Elements and Periodicity in Properties",
  p("The correct order of the decreasing ionic radii among the following isoelectronic species is"),
  opts(r"\(\mathrm{K^+ > Ca^{2+} > Cl^- > S^{2-}}\)", r"\(\mathrm{Ca^{2+} > K^+ > S^{2-} > Cl^-}\)",
       r"\(\mathrm{Cl^- > S^{2-} > Ca^{2+} > K^+}\)", r"\(\mathrm{S^{2-} > Cl^- > K^+ > Ca^{2+}}\)"),
  ["D"],
  p(r"Among isoelectronic species, ionic radii increases with increase in negative charge as \(Z_{eff}\) decreases and ionic radii decreases with increase in positive charge as \(Z_{eff}\) increases."))

q(73, "Some Basic Concepts of Chemistry",
  p(r"The number of atoms in 0.1 mol of a triatomic gas is (\(N_A = 6.02 \times 10^{23}\) mol<sup>-1</sup>)"),
  opts(r"\(1.800 \times 10^{22}\)", r"\(6.026 \times 10^{22}\)", r"\(1.806 \times 10^{23}\)", r"\(3.600 \times 10^{23}\)"),
  ["C"],
  p(r"Number of atoms = \(N_A \times\) mole \(\times 3\)",
    r"= \(6.023 \times 10^{23} \times 0.1 \times 3 = 1.806 \times 10^{23}\)"))

q(74, "Coordination Compounds",
  p("Which of the following complex ion is not expected to absorb visible light?"),
  opts(r"\(\mathrm{[Ni(H_2O)_6]^{2+}}\)", r"\(\mathrm{[Ni(CN)_4]^{2-}}\)", r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Fe(H_2O)_6]^{2+}}\)"),
  ["B"],
  p(r"\(\mathrm{[Ni(CN)_4]^{2-}}\) do not contain unpaired electrons so cannot absorb visible light."))

q(75, "Classification of Elements and Periodicity in Properties",
  p("Which of the following alkaline earth metal sulphates has hydration enthalpy higher than the lattice enthalpy?"),
  opts(r"\(\mathrm{SrSO_4}\)", r"\(\mathrm{CaSO_4}\)", r"\(\mathrm{BeSO_4}\)", r"\(\mathrm{BaSO_4}\)"),
  ["C"],
  p("Hydration energy decreases down the group, whereas lattice energy remains almost constant."),
  note=SB)

q(76, "Coordination Compounds",
  p(r"The existence of two different coloured complexes with the composition of \(\mathrm{[Co(NH_3)_4Cl_2]^+}\) is due to"),
  opts("Ionization isomerism", "Linkage isomerism", "Geometrical isomerism", "Coordination isomerism"),
  ["C"],
  p("As cis and trans forms present"))

at(22)

q(77, "The p-Block Elements",
  p(r"Oxidation states of P in \(\mathrm{H_4P_2O_5}\), \(\mathrm{H_4P_2O_6}\), \(\mathrm{H_4P_2O_7}\), are respectively"),
  opts("+3, +4, +5", "+3, +5, +4", "+5, +3, +4", "+5, +4, +3"),
  ["A"],
  p(r"\(\mathrm{H_4P_2O_5}\): 2x = 6, x = 3",
    r"\(\mathrm{H_4P_2O_6}\): 2x = 8, x = 4",
    r"\(\mathrm{H_4P_2O_7}\): 2x = 10, x = 5"))

q(78, "The p-Block Elements",
  p(r"The tendency of \(\mathrm{BF_3}\), \(\mathrm{BCl_3}\) and \(\mathrm{BBr_3}\) to behave as Lewis acid decreases in the sequence"),
  opts(r"\(\mathrm{BF_3 > BCl_3 > BBr_3}\)", r"\(\mathrm{BCl_3 > BF_3 > BBr_3}\)", r"\(\mathrm{BBr_3 > BCl_3 > BF_3}\)", r"\(\mathrm{BBr_3 > BF_3 > BCl_3}\)"),
  ["C"],
  p(r"p\(\pi\) back bonding decreases in the order \(\mathrm{BBr_3 > BCl_3 > BF_3}\)"))

q(79, "Classification of Elements and Periodicity in Properties",
  p("Which of the following represents the correct order of increasing electron gain enthalpy with negative sign for the elements O, S, F and Cl?"),
  opts(r"\(\mathrm{S \lt O \lt Cl \lt F}\)", r"\(\mathrm{Cl \lt F \lt O \lt S}\)", r"\(\mathrm{O \lt S \lt F \lt Cl}\)", r"\(\mathrm{F \lt S \lt O \lt Cl}\)"),
  ["C"],
  p("Group 17 > Group 16",
    "Group 17: Cl > F > Br > I",
    "Group 16: S > Se > Te > Po > O"))

q(80, "Coordination Compounds",
  p(r"Crystal field stabilization energy for high spin \(d^4\) octahedral complex is"),
  opts(r"\(-0.6\Delta_0\)", r"\(-1.8\Delta_0\)", r"\(-1.6\Delta_0 + P\)", r"\(-1.2\Delta_0\)"),
  ["A"],
  p(r"\(3(-0.4) + 1(0.6) = -0.6\Delta_0\)"))

q(81, "Chemical Bonding and Molecular Structure",
  p("In which one of the following species the central atom has the type of hybridisation which is not the same as that present in the other three?"),
  opts(r"\(\mathrm{PCl_5}\)", r"\(\mathrm{SF_4}\)", r"\(\mathrm{I_3^-}\)", r"\(\mathrm{SbCl_5^{2-}}\)"),
  ["D"],
  p(r"\(\mathrm{SbCl_5^{2-}}\): \(sp^3d^2\)"))

at(23)

q(82, "The p-Block Elements",
  p("Which one of the following molecular hydrides acts as a Lewis acid?"),
  opts(r"\(\mathrm{CH_4}\)", r"\(\mathrm{NH_3}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{B_2H_6}\)"),
  ["D"],
  p(r"\(\mathrm{B_2H_6}\) is electron deficient"))

q(83, "Amines",
  p("Aniline in a set of the following reactions yielded a coloured product Y",
    img(83, 23, (130, 305, 530, 395), "aniline treated with NaNO2/HCl at 273 to 278 K gives X, which with N,N-dimethylaniline gives Y"),
    "The structure of Y would be"),
  opts(img(83, 23, (170, 450, 460, 525), "an azo compound: two benzene rings joined by N=N, each ring carrying an NH-CH3 group in the para position"),
       img(83, 23, (630, 455, 900, 550), "an azo compound: benzene joined through N=N to a benzene ring carrying an N(CH3)2 group in the para position"),
       img(83, 23, (170, 555, 460, 630), "two benzene rings joined by an NH linkage, each ring carrying an NH-CH3 group in the para position"),
       img(83, 23, (630, 580, 920, 635), "an azo compound: a para-tolyl ring joined through N=N to a benzene ring carrying an NH2 group in the para position")),
  ["B"],
  p(img(83, 23, (130, 705, 450, 850), "X is benzenediazonium chloride; Y is the azo dye C6H5-N=N-C6H4-N(CH3)2 (para)")))

q(84, "Hydrocarbons",
  p(r"The reaction of toluene with \(\mathrm{Cl_2}\) in presence of \(\mathrm{FeCl_3}\) gives X and reaction in presence of light gives Y. Thus, X and Y are"),
  opts("X = Benzyl chloride, Y = m-chlorotoluene", "X = Benzal chloride, Y = o-chlorotoluene",
       "X = m-chlorotoluene, Y = p-chlorotoluene", "X = o- and p-chlorotoluene, Y = Trichloromethyl benzene"),
  ["D"],
  p(r"\(\mathrm{Cl_2}\) in presence of \(\mathrm{FeCl_3}\) \(\rightarrow\) Ring substitution.",
    r"\(\mathrm{Cl_2}\) in presence of light \(\rightarrow\) Side chain substitution."))

q(85, "Hydrocarbons",
  p("Liquid hydrocarbons can be converted to a mixture gaseous hydrocarbons by"),
  opts("Hydrolysis", "Oxidation", "Cracking", "Distillation under reduced pressure"),
  ["C"],
  p("Due to cracking."))

at(24)

q(86, "Biomolecules",
  p("Which one of the following is employed as a Tranquilizer drug?"),
  opts("Mifepristone", "Promethazine", "Valium", "Naproxen"),
  ["C"],
  None,
  note="Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)")

q(87, "Biomolecules",
  p("Which one of the following does <i>not</i> exhibit the phenomenon of mutarotation?"),
  opts("(-) Fructose", "(+) Sucrose", "(+) Lactose", "(+) Maltose"),
  ["B"],
  p("Due to absence of hemiacetal linkage."))

q(88, "Biomolecules",
  p("Which of the following structures represents Neoprene polymer?"),
  opts(img(88, 24, (170, 505, 290, 570), "polymer repeat unit -(CH-CH2)n- with a C6H5 group on the CH"),
       img(88, 24, (635, 505, 830, 570), "polymer repeat unit -(CH2-C(Cl)=CH-CH2)n- with Cl on the second carbon"),
       img(88, 24, (170, 585, 290, 650), "polymer repeat unit -(CH2-CH)n- with a CN group on the CH"),
       img(88, 24, (635, 585, 750, 650), "polymer repeat unit -(CH2-CH)n- with a Cl on the CH")),
  ["B"],
  p("Polymer is neoprene.",
    img(88, 24, (130, 745, 570, 805), "chloroprene unit -(CH2-C(Cl)=CH-CH2)n-")),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(89, "Aldehydes, Ketones and Carboxylic Acids",
  p("In a set of reactions, ethyl benzene yielded a product D.",
    img(89, 24, (130, 860, 540, 925), "ethylbenzene treated with KMnO4/KOH gives B, then Br2/FeCl3 gives C, then C2H5OH/H+ gives D"),
    "'D' would be"),
  opts(img(89, 24, (170, 975, 300, 1080), "benzene ring with COOC2H5 and Br in the meta positions"),
       img(89, 24, (635, 1005, 890, 1080), "benzene ring carrying CH2-CHBr-COOC2H5"),
       img(89, 24, (170, 1095, 330, 1230), "benzene ring with two Br atoms and a CH2COOC2H5 group"),
       img(89, 24, (635, 1095, 800, 1200), "benzene ring with COOH and OCH2CH3 in the meta positions")),
  ["A"],
  p(r"B is benzoic acid; \(\mathrm{Br_2/FeCl_3}\) gives C, m-bromobenzoic acid; \(\mathrm{C_2H_5OH/H^+}\) gives D, ethyl m-bromobenzoate."))

at(25)

q(90, "Haloalkanes and Haloarenes",
  p(r"Which one is most reactive towards \(S_N1\) reaction?"),
  opts(r"\(\mathrm{C_6H_5CH_2Br}\)", r"\(\mathrm{C_6H_5CH(C_6H_5)Br}\)", r"\(\mathrm{C_6H_5CH(CH_3)Br}\)", r"\(\mathrm{C_6H_5C(CH_3)(C_6H_5)Br}\)"),
  ["D"],
  p(r"As \(\mathrm{C_6H_5{-}C^+(CH_3)(C_6H_5)}\) carbocation is most stable."))

q(91, "Hydrocarbons",
  p("Which one is most reactive towards electrophilic reagent?"),
  opts(img(91, 25, (170, 390, 300, 490), "benzene ring with CH3 and OCH3 on adjacent carbons"),
       img(91, 25, (635, 390, 760, 490), "benzene ring with CH3 and OH on adjacent carbons"),
       img(91, 25, (170, 510, 320, 610), "benzene ring with CH3 and CH2OH on adjacent carbons"),
       img(91, 25, (635, 510, 820, 610), "benzene ring with CH3 and NHCOCH3 on adjacent carbons")),
  ["B"],
  p(r"Due to greater \(e^-\) releasing effect."))

q(92, "Alcohols, Phenols and Ethers",
  p("Which one of the following compounds has the most acidic nature?"),
  opts(img(92, 25, (170, 760, 340, 855), "dicyclohexylmethanol: a CH(OH) group joining two cyclohexane rings"),
       img(92, 25, (635, 790, 780, 850), "benzyl alcohol: benzene ring with CH2OH"),
       img(92, 25, (170, 875, 280, 940), "phenol: benzene ring with OH"),
       img(92, 25, (635, 875, 750, 940), "cyclohexanol: cyclohexane ring with OH")),
  ["C"],
  p("Phenoxide ions more resonance stabilized, therefore more acidic."))

q(93, "Alcohols, Phenols and Ethers",
  p("Given are cyclohexanol (I), acetic acid (II), 2, 4, 6-trinitrophenol (III) and phenol (IV). In these the order of decreasing acidic character will be"),
  opts("III > IV > II > I", "III > II > IV > I", "II > III > I > IV", "II > III > IV > I"),
  ["B"],
  p(img(93, 25, (130, 1235, 300, 1370), "2,4,6-trinitrophenoxide ion: a benzene ring with O-, and NO2 groups at the two ortho positions and the para position"),
    r"Maximum resonance stabilized and maximum \(-I\) and \(-M\) effect due to three \(\mathrm{-NO_2}\) groups, therefore more acidic than \(\mathrm{CH_3COOH}\)."))

at(27)

q(94, "Amines",
  p("Which of the following statements about primary amines is 'False'?"),
  opts("Alkyl amines are stronger bases than ammonia", "Alkyl amines are stronger bases than aryl amines",
       "Alkyl amines react with nitrous acid to produce alcohols", "Aryl amines react with nitrous acid to produce phenols"),
  ["D"],
  p("Aryl amines react with nitrous acid to form diazonium salt."))

q(95, "Amines",
  p("Acetamide is treated with the following reagents separately. Which one of these would yield methyl amine?"),
  opts(r"\(\mathrm{PCl_5}\)", r"\(\mathrm{NaOH{-}Br_2}\)", "Sodalime", r"Hot conc. \(\mathrm{H_2SO_4}\)"),
  ["B"],
  p("Hofmann-Bromamide reaction."))

q(96, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which of the following reactions will <i>not</i> result in the formation of carbon-carbon bonds?"),
  opts("Friedel-Crafts acylation", "Reimer-Tiemann reaction", "Cannizzaro reaction", "Wurtz reaction"),
  ["C"],
  p("Cannizzaro reaction involves disproportionation."))

q(97, "Hydrocarbons",
  p("In the following the most stable conformation of <i>n</i>-butane is"),
  opts(img(97, 27, (170, 780, 300, 910), "Newman projection of n-butane with the two CH3 groups close together (gauche)"),
       img(97, 27, (635, 765, 790, 915), "Newman projection of n-butane in a staggered form with the two CH3 groups 60 degrees apart (gauche)"),
       img(97, 27, (170, 920, 300, 1070), "Newman projection of n-butane in the staggered anti form with the two CH3 groups 180 degrees apart"),
       img(97, 27, (635, 930, 790, 1065), "Newman projection of n-butane in the eclipsed form with the two CH3 groups on top of each other")),
  ["C"],
  p("Anti-staggered conformation is most stable."))

q(98, "Haloalkanes and Haloarenes",
  p("The correct order of increasing reactivity of C-X bond towards nucleophile in the following compound is",
    img(98, 27, (380, 1205, 820, 1345), "four compounds: (I) halobenzene C6H5-X, (II) 2,4-dinitrohalobenzene, (III) (CH3)3C-X, (IV) (CH3)2CH-X")),
  opts(r"\(III \lt II \lt I \lt IV\)", r"\(I \lt II \lt IV \lt III\)", r"\(II \lt III \lt I \lt IV\)", r"\(IV \lt III \lt I \lt II\)"),
  ["B"],
  p("Based on carbocation stability.",
    "Alkyl halides (3° > 2°) are more reactive than aryl halides towards nucleophilic substitution."))

at(28)

q(99, "Aldehydes, Ketones and Carboxylic Acids",
  p("Among the given compounds, the most susceptible to nucleophilic attack at the carbonyl group is"),
  opts(r"\(\mathrm{CH_3COCl}\)", r"\(\mathrm{CH_3COOCH_3}\)", r"\(\mathrm{CH_3CONH_2}\)", r"\(\mathrm{CH_3COOCOCH_3}\)"),
  ["A"],
  p(r"\(\mathrm{Cl^-}\) is a weakest base, therefore good leaving group."))

q(100, "Solutions",
  p(r"A solution of sucrose (molar mass = 342 g mol<sup>-1</sup>) has been prepared by dissolving 68.5 g of sucrose in 1000 g of water. The freezing point of the solution obtained will be (\(K_f\) for water = 1.86 K kg mol<sup>-1</sup>)"),
  opts(r"\(-0.570^\circ\)C", r"\(-0.372^\circ\)C", r"\(-0.520^\circ\)C", r"\(+0.372^\circ\)C"),
  ["B"],
  p(r"\(\Delta T_f = K_f m\)", r"\(\Delta T_f = T_o - T_s\)"))

paper.save()
