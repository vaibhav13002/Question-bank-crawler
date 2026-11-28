"""30 Jan 2023 Shift 2, Chemistry (Q31-Q60), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s2-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Chemical Bonding and Molecular Structure",
  p(r"Boric acid is solid, whereas \(\mathrm{BF_3}\) is gas at room temperature because of :"),
  opts("Strong hydrogen bond in Boric acid", r"Strong van der Waal's interaction in Boric acid",
       r"Strong covalent bond in \(\mathrm{BF_3}\)", "Strong ionic bond in Boric acid"),
  ["A"],
  p(img(31, 2, (165, 330, 480, 690), "layer structure of boric acid: planar B(OH)3 units joined into a sheet by hydrogen bonds"),
    r"Boric acid has strong hydrogen bonding so it is solid at room temperature, while \(\mathrm{BF_3}\) has weak van der Waal's interaction so it is gas at room temperature."))

q(32, "Coordination Compounds",
  p(r"The Cl–Co–Cl bond angle values in a Fac-\(\mathrm{[Co(NH_3)_3Cl_3]}\) complex is/are :"),
  opts(r"\(180^\circ\)", r"\(90^\circ\)", r"\(90^\circ\) and \(180^\circ\)", r"\(90^\circ\) and \(120^\circ\)"),
  ["B"],
  p(r"Fac-\(\mathrm{[Co(NH_3)_3Cl_3]}\)",
    img(32, 2, (245, 905, 425, 1090), "fac-[Co(NH3)3Cl3]: three Cl ligands on one triangular face of the octahedron around Co, three NH3 on the opposite face"),
    r"So, Cl–Co–Cl bond angle = \(90^\circ\)."))

q(33, "The d- and f-Block Elements",
  p(r"\(\mathrm{KMnO_4}\) oxidises \(\mathrm{I^-}\) in acidic and neutral/faintly alkaline solution, respectively, to :"),
  opts(r"\(\mathrm{IO_3^-}\) and \(\mathrm{IO_3^-}\)", r"\(\mathrm{I_2}\) and \(\mathrm{IO_3^-}\)", r"\(\mathrm{I_2}\) and \(\mathrm{I_2}\)", r"\(\mathrm{IO_3^-}\) and \(\mathrm{I_2}\)"),
  ["B"],
  p("In acidic medium",
    r"\(\mathrm{2MnO_4^- + 10I^- + 16H^+ \longrightarrow 2Mn^{2+} + 8H_2O + 5I_2}\)",
    "In neutral or faintly alkaline medium",
    r"\(\mathrm{2MnO_4^- + I^- + H_2O \longrightarrow 2MnO_2 + 2OH^- + IO_3^-}\)"))

at(3)

q(34, "Environmental Chemistry",
  p("The water quality of a pond was analysed and its BOD was found to be 4. The pond has :"),
  opts("Water has high amount of fluoride compounds", "Highly polluted water", "Very clean water", "Slightly polluted water"),
  ["C"],
  p("If BOD value is less than 5 then water is clean water. (Given in NCERT Page No. 415 in class 11)"))

q(35, "Alcohols, Phenols and Ethers",
  p(r"The correct order of \(\mathrm{pK_a}\) values for the following compounds is :",
    img(35, 3, (240, 335, 700, 530), "four phenols: (a) phenol, (b) 4-(dimethylamino)phenol, (c) 4-nitrophenol, (d) 4-isopropylphenol")),
  opts("a &gt; b &gt; c &gt; d", "b &gt; a &gt; d &gt; c", "b &gt; d &gt; a &gt; c", "c &gt; a &gt; d &gt; b"),
  ["C"],
  p(r"\(\mathrm{pK_a} \propto \frac{1}{K_a}\). \(K_a\) increases by an electron withdrawing group.",
    r"\(K_a\): c &gt; a &gt; d &gt; b", r"\(\mathrm{pK_a}\): b &gt; d &gt; a &gt; c"))

q(36, "Chemistry in Everyday Life",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Antihistamines do not affect the secretion of acid in stomach.",
    "<strong>Reason R:</strong> Antiallergic and antacid drugs work on different receptors.",
    "In the light of the above statements, choose the <em>correct</em> answer from the options given below:"),
  opts("A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "A is true but R is false", "Both A and R are true but R is not the correct explanation of A"),
  ["B"],
  p("“Antihistamines do not affect the secretion of acid in stomach”. The reason is that antiallergic and antacid drugs work on different receptors.",
    "NCERT (XII) Vol – II, Page No. 451-452."))

q(37, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R.",
    img(37, 3, (170, 1118, 920, 1218), "Assertion A: 4-hydroxy-4-methylpentan-2-one, (CH3)2C(OH)CH2COCH3, can be easily reduced using Zn-Hg/HCl to 2-methylpentan-2-ol, (CH3)2C(OH)CH2CH2CH3"),
    r"<strong>Reason R:</strong> Zn-Hg/HCl is used to reduce carbonyl group to \(\mathrm{-CH_2-}\) group.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is false but R is true", "Both A and R are true but R is not the correct explanation of A",
       "A is true but R is false", "Both A and R are true and R is the correct explanation of A"),
  ["A"],
  p(r"Zn-Hg/HCl (Clemmensen reduction) reduces the carbonyl group to \(\mathrm{-CH_2}\) but also affects acid sensitive functional groups such as alkene, alcohol, ether and ester."))

at(4)

q(38, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> During Electrolytic refining, the pure metal is made to act as anode and its impure metallic form is used as cathode.",
    r"<strong>Statement II:</strong> During the Hall-Heroult electrolysis process, purified \(\mathrm{Al_2O_3}\) is mixed with \(\mathrm{Na_3AlF_6}\) to lower the melting point of the mixture.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct"),
  ["D"],
  p("During electrolytic refining, the pure metal is made to act as cathode and its impure metallic form is used as anode."))

q(39, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The most stable carbocation for the following is:",
    img(39, 4, (240, 700, 720, 860), "four cyclohexadienyl cations carrying an NH2 group, labelled a, b, c and d")),
  opts("c", "d", "b", "a"),
  ["A"],
  p(r"Because the positive charge is delocalised with the \(2p\) \(\pi\)-bonds and the lone pair of the N atom in the \(\mathrm{NH_2}\) group, in structure c."))

q(40, "Haloalkanes and Haloarenes",
  p(r"Decreasing order towards \(\mathrm{S_N1}\) reaction for the following compounds is :",
    img(40, 4, (240, 1030, 720, 1210), "four benzyl chlorides: (a) 4-nitrobenzyl chloride, (b) 4-methoxybenzyl chloride, (c) 4-chlorobenzyl chloride, (d) benzyl chloride")),
  opts("d &gt; b &gt; c &gt; a", "b &gt; d &gt; c &gt; a", "a &gt; c &gt; d &gt; b", "a &gt; b &gt; c &gt; d"),
  ["B"],
  p(r"Rate of \(\mathrm{S_N1}\) depends upon the stability of the carbocation."))

at(5)

q(41, "The p-Block Elements",
  p("Bond dissociation energy of “E-H” bond of the “\\(\\mathrm{H_2E}\\)” hydrides of group 16 elements (given below), follows order.",
    "A. O", "B. S", "C. Se", "D. Te",
    "Choose the correct from the options given below :"),
  opts("D &gt; C &gt; B &gt; A", "B &gt; A &gt; C &gt; D", "A &gt; B &gt; D &gt; C", "A &gt; B &gt; C &gt; D"),
  ["D"],
  p("In the given compounds the order of bond length is H–Te &gt; H–Se &gt; H–S &gt; H–O",
    "So the bond strength for H–O is maximum."))

q(42, "Structure of Atom",
  p(r"Maximum number of electrons that can be accommodated in shell with \(n = 4\) are:"),
  opts("72", "16", "32", "50"),
  ["C"],
  p(r"Maximum number of electrons in a given shell is given as \(2n^2\), \(n\) = principal quantum number or shell number.",
    r"Here, \(n = 4\), then the maximum number of electrons will be \(= 2 \times (4)^2 = 32\ e^-\)"))

q(43, "Amines",
  p(img(43, 5, (180, 735, 500, 905), "conversion of (X) 4-nitrotoluene into (Y) 3,5-dibromotoluene"),
    "In the above conversion of compound (X) to product (Y), the sequence of reagents to be used will be:"),
  opts(r"(i) Fe, \(\mathrm{H^+}\); (ii) \(\mathrm{Br_2(aq)}\); (iii) \(\mathrm{HNO_2}\); (iv) CuBr",
       r"(i) Fe, \(\mathrm{H^+}\); (ii) \(\mathrm{Br_2(aq)}\); (iii) \(\mathrm{HNO_2}\); (iv) \(\mathrm{H_3PO_2}\)",
       r"(i) \(\mathrm{Br_2}\), Fe; (ii) Fe, \(\mathrm{H^+}\); (iii) \(\mathrm{LiAlH_4}\)",
       r"(i) \(\mathrm{Br_2(aq)}\); (ii) \(\mathrm{LiAlH_4}\); (iii) \(\mathrm{H_3O^+}\)"),
  ["B"],
  p(img(43, 5, (150, 1125, 1100, 1275), "4-nitrotoluene, Fe/H+ gives 4-methylaniline; Br2 aq. brominates the ring at both positions ortho to the amino group; HNO2 gives the diazonium chloride; H3PO2 removes the diazonium group to give 3,5-dibromotoluene")))

at(6)

q(44, "Coordination Compounds",
  p("Match List I with List II:",
    "<strong>List I (Complexes)</strong>",
    r"A. \(\mathrm{[Ni(CO)_4]}\)", r"B. \(\mathrm{[Cu(NH_3)_4]^{2+}}\)", r"C. \(\mathrm{[Fe(NH_3)_6]^{2+}}\)", r"D. \(\mathrm{[Fe(H_2O)_6]^{2+}}\)",
    "<strong>List II (Hybridisation)</strong>",
    r"I. \(sp^3\)", r"II. \(dsp^2\)", r"III. \(sp^3d^2\)", r"IV. \(d^2sp^3\)"),
  opts("A-I, B-II, C-III, D-IV", "A-II, B-I, C-III, D-IV", "A-I, B-II, C-IV, D-III", "A-II, B-I, C-IV, D-III"),
  ["C"],
  p(r"A. \(\mathrm{[Ni(CO)_4]}\): \(sp^3\)", r"B. \(\mathrm{[Cu(NH_3)_4]^{2+}}\): \(dsp^2\)",
    r"C. \(\mathrm{[Fe(NH_3)_6]^{2+}}\): \(d^2sp^3\)", r"D. \(\mathrm{[Fe(H_2O)_6]^{2+}}\): \(sp^3d^2\)"))

q(45, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Match List I with List II:",
    "<strong>List I (Mixture)</strong>",
    r"A. \(\mathrm{CHCl_3 + C_6H_5NH_2}\)", r"B. \(\mathrm{C_6H_{14} + C_5H_{12}}\)", r"C. \(\mathrm{C_6H_5NH_2 + H_2O}\)", r"D. Organic compound in \(\mathrm{H_2O}\)",
    "<strong>List II (Separation Technique)</strong>",
    "I. Steam distillation", "II. Differential extraction", "III. Distillation", "IV. Fractional distillation"),
  opts("A-IV, B-I, C-III, D-II", "A-III, B-IV, C-I, D-II", "A-II, B-I, C-III, D-IV", "A-III, B-I, C-IV, D-II"),
  ["B"],
  p(r"\(\mathrm{CHCl_3 + C_6H_5NH_2}\) \(\rightarrow\) Distillation",
    r"\(\mathrm{C_6H_{14} + C_5H_{12}}\) \(\rightarrow\) Fractional distillation",
    r"\(\mathrm{C_6H_5NH_2 + H_2O}\) \(\rightarrow\) Steam distillation",
    r"Organic compound in \(\mathrm{H_2O}\) \(\rightarrow\) Differential extraction"))

q(46, "Practical Chemistry",
  p("Formulae for Nessler's reagent is :"),
  opts(r"\(\mathrm{KHgI_3}\)", r"\(\mathrm{HgI_2}\)", r"\(\mathrm{K_2HgI_4}\)", r"\(\mathrm{KHg_2I_2}\)"),
  ["C"],
  p(r"Nessler's reagent is a mercury (II) iodide (\(\mathrm{HgI_2}\)) solution in potassium iodide (KI) and potassium hydroxide (KOH).",
    r"Nessler's reagent: \(\mathrm{K_2HgI_4}\) + KOH",
    r"It is used for the confirmation test of \(\mathrm{NH_4^+}\) ion."))

q(47, "Coordination Compounds",
  p(r"1 L, 0.02 M solution of \(\mathrm{[Co(NH_3)_5SO_4]Br}\) is mixed with 1 L, 0.02 M solution of \(\mathrm{[Co(NH_3)_5Br]SO_4}\). The resulting solution is divided into two equal parts (X) and treated with excess of \(\mathrm{AgNO_4}\) solution and \(\mathrm{BaCl_2}\) solution respectively as shown below:",
    r"1 L Solution (X) + \(\mathrm{AgNO_3}\) solution (excess) \(\rightarrow\) Y",
    r"1 L Solution (X) + \(\mathrm{BaCl_2}\) solution (excess) \(\rightarrow\) Z",
    "The number of moles of Y and Z respectively are"),
  opts("0.02, 0.02", "0.02, 0.01", "0.01, 0.01", "0.01, 0.02"),
  ["C"],
  p("On mixing equal volumes, the concentration becomes half: each complex is 0.01 M.",
    r"(i) X: \(\mathrm{[Co(NH_3)_5SO_4]Br + AgNO_3 \rightarrow AgBr\downarrow}\); \(\left(\frac{0.02}{2}\right)\) mole = 0.01 mole of 'Y'",
    r"(ii) X: \(\mathrm{[Co(NH_3)_5Br]SO_4 + BaCl_2 \longrightarrow BaSO_4\downarrow}\); \(\left(\frac{0.02}{2}\right)\) mole = 0.01 mole of 'Z'"))

at(7)

q(48, "Structure of Atom",
  p(r"The wave function (\(\Psi\)) of 2s is given by",
    r"\[\Psi_{2s} = \frac{1}{2\sqrt{2\pi}}\left(\frac{1}{a_0}\right)^{1/2}\left(2 - \frac{r}{a_0}\right)e^{-r/2a_0}\]",
    r"At \(r = r_0\), radial node is formed. Thus, \(r_0\) in terms of \(a_0\)"),
  opts(r"\(r_0 = \frac{a_0}{2}\)", r"\(r_0 = 2a_0\)", r"\(r_0 = 4a_0\)", r"\(r_0 = a_0\)"),
  ["B"],
  p(r"At a node, \(\Psi_{2s}^2 = 0\), so \(\Psi_{2s} = 0\).",
    r"So, \(\left(2 - \frac{r}{a_0}\right) = 0\)",
    r"\(2 - \frac{r_0}{a_0} = 0 \Rightarrow r_0 = 2a_0\)"))

q(49, "The s-Block Elements",
  p("Which of the following reaction is correct?"),
  opts(r"\(\mathrm{2LiNO_3 \xrightarrow{\Delta} 2NaNO_2 + O_2}\)", r"\(\mathrm{4LiNO_3 \xrightarrow{\Delta} 2Li_2O + 2N_2O_4 + O_2}\)",
       r"\(\mathrm{2LiNO_3 \longrightarrow 2Li + 2NO_2 + O_2}\)", r"\(\mathrm{4LiNO_3 \xrightarrow{\Delta} 2Li_2O + 4NO_2 + O_2}\)"),
  ["D"],
  p(r"On heating \(\mathrm{LiNO_3}\) we get \(\mathrm{Li_2O}\), \(\mathrm{NO_2}\) and \(\mathrm{O_2}\)",
    r"\(\mathrm{4LiNO_3 \rightarrow 2Li_2O + 4NO_2 + O_2}\)"))

q(50, "The s-Block Elements",
  p("Chlorides of which metal are soluble in organic solvents:"),
  opts("Mg", "Ca", "K", "Be"),
  ["D"],
  p(r"Due to its smaller size, \(\mathrm{Be^{2+}}\) will show more polarising power, hence \(\mathrm{BeCl_2}\) will have maximum covalent character and is most soluble in organic solvents."))

at(8)

q(51, "Hydrogen",
  p(r"The strength of 50 volume solution of hydrogen peroxide is __________ g/L (Nearest integer).",
    r"Given: Molar mass of \(\mathrm{H_2O_2}\) is 34 g mol\(^{-1}\)",
    "Molar volume of gas at STP = 22.7 L."),
  [], {"value": 150, "tolerance": 0},
  p(r"\(\mathrm{2H_2O_2(l) \longrightarrow 2H_2O(l) + O_2(g)}\)",
    r"Moles: \(\left(2 \times \frac{50}{22.7}\right)\) mole of \(\mathrm{H_2O_2}\) and \(\left(\frac{50}{22.7}\right)\) mole of \(\mathrm{O_2}\).",
    r"\(W_{\mathrm{H_2O_2}} = \left(\frac{2 \times 50}{22.7}\right) \times 34 = 149.78\) gram",
    "Ans. 150"))

q(52, "Solutions",
  p(r"Lead storage battery contains 38% by weight solution of \(\mathrm{H_2SO_4}\). The van't Hoff factor is 2.67 at this concentration. The temperature in Kelvin at which the solution in the battery will freeze is ________ (Nearest integer).",
    r"Given \(K_f = 1.8\) K kg mol\(^{-1}\)"),
  [], {"value": 243, "tolerance": 0},
  p(r"\(\Delta T_f = i_{max} \times K_f \times \text{molality}\)",
    "Consider 100 g solution.",
    r"\(W(\mathrm{H_2SO_4}) = 38\) g, \(W(\text{water}) = 62\) g",
    r"Molality \(= \frac{38 \times 1000}{98 \times 62} = 6.254\)",
    r"\(\Delta T_f = i \times K_f \times \text{molality} = 2.67 \times 1.8 \times 6.254 = 30^\circ\mathrm{C}\)",
    r"Freezing point of liquid in battery is \(-30^\circ\mathrm{C}\).",
    r"The temperature in Kelvin at which the solution in the battery will freeze is \(273 + (-30^\circ\mathrm{C}) = 273 - 30 = 243\) K"))

q(53, "Electrochemistry",
  p(r"The electrode potential of the following half cell at 298 K",
    r"\(\mathrm{X \mid X^{2+}(0.0011\ M) \parallel Y^{2+}(0.01\ M) \mid Y}\) is ________ \(\times 10^{-2}\) V (Nearest integer).",
    r"Given: \(E^{\circ}_{X^{2+}|X} = -2.36\) V", r"\(E^{\circ}_{Y^{2+}|Y} = +0.36\) V",
    r"\(\frac{2.303RT}{F} = 0.06\) V"),
  [], {"value": 275, "tolerance": 0},
  p(r"\(E^{\circ}_{cell} = E^{\circ}_{Y^{2+}|Y} - E^{\circ}_{X^{2+}|X} = 0.36 - (-2.36) = 2.72\)",
    r"\(E_{cell} = E^{\circ}_{cell} - \frac{0.06}{2}\log\frac{[X^{2+}]}{[Y^{2+}]}\)",
    r"\(= 2.72 - 0.03\log\left(\frac{11 \times 10^{-4}}{10^{-2}}\right)\)",
    r"\(= 2.72 - 0.03\log(11 \times 10^{-2})\)",
    r"\(= 2.72 - 0.03[\log 11 - 2]\)",
    r"\(= 2.72 - 0.03[1 - 2]\)",
    r"\(= 2.72 + 0.03 = 2.75\)",
    "Ans. 275"))

at(9)

q(54, "Surface Chemistry",
  p(r"The graph of \(\log\frac{x}{m}\) vs \(\log p\) for an adsorption process is a straight line inclined at an angle of \(45^\circ\) with intercept equal to 0.6020. The mass of gas adsorbed per unit mass of adsorbent at the pressure of 0.4 atm is ______ \(\times 10^{-1}\) (Nearest integer).",
    r"Given: \(\log 2 = 0.3010\)"),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\frac{x}{m} = kP^{1/n}\)",
    r"\(\log\frac{x}{m} = \log k + \frac{1}{n}\log P\)",
    r"The \(\log\frac{x}{m}\) vs \(\log P\) graph will be a straight line with",
    img(54, 9, (490, 870, 705, 1015), "line on log(x/m) against log P axes: slope = 1/n, intercept = log k"),
    r"slope \(= \frac{1}{n} = \tan 45^\circ = 1\)",
    r"Intercept \(= \log k = 0.6020 = \log 4 \Rightarrow k = 4\)",
    r"\(\log\frac{x}{m} = \log 4 + \log 0.4\)",
    r"\(\log\frac{x}{m} = \log 1.6\)",
    r"\(\frac{x}{m} = 1.6 \Rightarrow 16 \times 10^{-1}\)"))

at(10)

q(55, "Chemical Kinetics",
  p(r"An organic compound undergoes first order decomposition. If the time taken for the 60% decomposition is 540 s, then the time required for 90% decomposition will be is ________ s. (Nearest integer).",
    r"Given: \(\ln 10 = 2.3\); \(\log 2 = 0.3\)"),
  [], {"value": 1350, "tolerance": 0},
  p("First order reaction",
    r"\(t = \frac{1}{k}\ln\frac{C_0}{C_t}\)",
    r"\(540 = \frac{1}{k}\ln\frac{100}{40}\) ....(1)",
    r"\(t = \frac{1}{k}\ln\frac{100}{10}\) ....(2)",
    "from (1) and (2)",
    r"\(\frac{540}{t} = \frac{\ln\frac{100}{40}}{\ln\frac{100}{10}} = \frac{\log 100 - \log 40}{\log 100 - \log 10}\)",
    r"\(\frac{540}{t} = \frac{2 - 1.6}{2 - 1} = 0.4\)",
    r"\(t = \frac{540}{0.4} = 1350\)"))

q(56, "Thermodynamics",
  p(r"1 mole of ideal gas is allowed to expand reversibly and adiabatically from a temperature of \(27^\circ\mathrm{C}\). The work done is 3 kJ mol\(^{-1}\). The final temperature of the gas is _______ K (Nearest integer). Given \(C_V = 20\) J mol\(^{-1}\) K\(^{-1}\)"),
  [], {"value": 150, "tolerance": 0},
  p(r"\(W = -q = -nC_V[T_2 - T_1] = 3 \times 10^3\) J",
    r"\(\Rightarrow -1 \times 20\,[T_2 - 300] = 3 \times 10^3\)",
    r"\(\Rightarrow -(T_2 - 300) = \frac{3000}{20}\)",
    r"\(\therefore T_2 = 150\)"))

q(57, "Equilibrium",
  p(r"Consider the following equation:",
    r"\(\mathrm{2SO_2(g) + O_2(g) \rightleftharpoons 2SO_3(g)}\), \(\Delta H = -190\) kJ",
    r"The number of factors which will increase the yield of \(\mathrm{SO_3}\) at equilibrium from the following is ________.",
    "A. Increasing temperature", "B. Increasing pressure", r"C. Adding more \(\mathrm{SO_2}\)", r"D. Adding more \(\mathrm{O_2}\)", "E. Addition of catalyst"),
  [], {"value": 3, "tolerance": 0},
  p("(i) As the reaction is exothermic, on increase in temperature the equilibrium shifts in the backward direction.",
    "(ii) On increasing pressure the equilibrium shifts in the forward direction.",
    "(iii) Addition of catalyst does not affect equilibrium; it only increases the rate of reaction.",
    "(iv) Addition of catalyst does not affect equilibrium; it only increases the rate of reaction."))

at(11)

q(58, "Biomolecules",
  p("A short peptide on complete hydrolysis produces 3 moles of glycine (G), two moles of leucine (L) and two moles of valine (V) per mole of peptide. The number of peptide linkages in it are ………….."),
  [], {"value": 6, "tolerance": 0},
  p("3 moles of glycine (G), two moles of leucine (L) and two moles of valine (V) per mole of peptide show that the peptide chain has 7 amino acids, that is a heptapeptide chain. The number of peptide linkages in it are 6."))

q(59, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Number of compounds from the following which will not dissolve in cold \(\mathrm{NaHCO_3}\) and NaOH solution but will dissolve in hot NaOH solution is",
    img(59, 11, (170, 540, 775, 785), "seven compounds: 4-methylbenzoic acid; methyl benzoate; 4-methylphenyl formate; 2-hydroxyacetophenone; 3-hydroxy-5-methylbenzaldehyde; 3-isopropylanisole (3-methoxy-isopropylbenzene); phenyl acetate")),
  [], {"value": 3, "tolerance": 0},
  p(r"Not dissolving in cold \(\mathrm{NaHCO_3}\) and NaOH solution shows that the compound is not a carboxylic acid and has no phenol group, but dissolving in hot NaOH solution means that it has an ester functional group."))

q(60, "The Solid State",
  p(r"Iron oxide FeO, crystallises in a cubic lattice with a unit cell edge length of 5.0 \(\mathrm{\AA}\). If density of the FeO in the crystal is 4.0 g cm\(^{-3}\), then the number of FeO units present per unit cell is ………. . (Nearest integer)",
    r"(Given: Molar mass of Fe and O is 56 and 16 g mol\(^{-1}\) respectively.",
    r"\(N_A = 6.0 \times 10^{23}\) mol\(^{-1}\))"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(d = \frac{Z \times M}{N_A \times V}\)",
    r"\(4 = \frac{Z \times 72}{6 \times 10^{23} \times [5 \times 10^{-8}]^3}\)",
    r"\(4 = \frac{Z \times 72}{6 \times 125 \times 10^{-1}}\)",
    r"\(Z = \frac{4 \times 6 \times 125}{72 \times 10}\)",
    "Z = 4"))

paper.save()
