"""3 Apr 2025 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(8)

q(26, "Nuclei",
  p("Match the <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>A.</td><td>\({}^{1}_{0}\mathrm{n} + {}^{235}_{92}\mathrm{U} \rightarrow {}^{140}_{54}\mathrm{Xe} + {}^{94}_{38}\mathrm{Sr} + 2\,{}^{1}_{0}\mathrm{n}\)</td><td>I.</td><td>Chemical reaction</td></tr>"
    r"<tr><td>B.</td><td>\(2\mathrm{H_2} + \mathrm{O_2} \rightarrow 2\mathrm{H_2O}\)</td><td>II.</td><td>Fusion with +ve Q value</td></tr>"
    r"<tr><td>C.</td><td>\({}^{2}_{1}\mathrm{H} + {}^{2}_{1}\mathrm{H} \rightarrow {}^{3}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\)</td><td>III.</td><td>Fission</td></tr>"
    r"<tr><td>D.</td><td>\({}^{1}_{1}\mathrm{H} + {}^{3}_{1}\mathrm{H} \rightarrow {}^{2}_{1}\mathrm{H} + {}^{2}_{1}\mathrm{H}\)</td><td>IV.</td><td>Fusion with –ve Q value</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-III, B-I, C-IV, D-II", "A-II, B-I, C-IV, D-III", "A-III, B-I, C-II, D-IV", "A-II, B-I, C-III, D-IV"),
  ["C"],
  p("(A) is fission reaction",
    "(B) is a chemical reaction",
    r"(C) deuteron + deuteron \(\rightarrow\) helium 3 is exothermic process",
    r"(D) H + 3He \(\rightarrow\) 2deuteron is endothermic process"))

at(9)

q(27, "Gravitation",
  p("A particle is released from height S above the surface of the earth. At certain height its kinetic energy is three times its potential energy. The height from the surface of the earth and the speed of the particle at that instant are respectively."),
  opts(r"\(\frac{S}{2}, \sqrt{\frac{3gS}{2}}\)", r"\(\frac{S}{4}, \sqrt{\frac{3gS}{2}}\)",
       r"\(\frac{S}{4}, \frac{3gS}{2}\)", r"\(\frac{S}{2}, \frac{3gS}{2}\)"),
  ["B"],
  p("PE = mgh",
    "KE = mg (S – h)",
    "given mg(S – h) = 3mgh",
    "S = 4h",
    r"\(h = \frac{S}{4}\)",
    r"\(u = \sqrt{\frac{2g(3S)}{4}} = \sqrt{\frac{3gS}{2}}\)"))

q(28, "Ray Optics and Optical Instruments",
  p("Consider following statements for refraction of light through prism, when angle of deviation is minimum.",
    "A. The refracted ray inside prism becomes parallel to the base.",
    "B. Larger angle prisms provide smaller angle of minimum deviation.",
    "C. Angle of incidence and angle of emergence becomes equal.",
    "D. There are always two sets of angle of incidence for which deviation will be same except at minimum deviation setting.",
    "E. Angle of refraction becomes double of prism angle.",
    "Choose the correct answer from the options given below:"),
  opts("A, B and E only", "B, D and E only", "B, C and D only", "A, C and D only"),
  ["D"],
  p(r"Because of symmetry where i = r, and \(r = \frac{A}{2}\)",
    r"\(\delta = (\mu - 1)A\)",
    img(28, 9, (185, 1125, 418, 1280), "ray passing symmetrically through a prism, parallel to the base inside"),
    "(A) is correct",
    "(B) is incorrect",
    "(C) is correct",
    r"(D) is correct as \(\delta = i + e - A\)",
    "(E) is incorrect"))

q(29, "Electromagnetic Waves",
  p("The radiation pressure exerted by a 450 W light source on a perfectly reflecting surface placed at 2 m away from it, is"),
  opts(r"\(1.5 \times 10^{-8}\) Pascals", "0", r"\(3 \times 10^{-8}\) Pascals", r"\(6 \times 10^{-8}\) Pascals"),
  ["D"],
  p(r"\(P = \frac{2I}{C}\)",
    r"\(I = \frac{P}{A} = \frac{450}{4\pi \times 2^2}\)",
    r"Pressure \(= \frac{2 \times 450}{16\pi \times 3 \times 10^{8}} \approx 6 \times 10^{-8}\)"))

q(30, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is filled equally (half) with two dielectrics of dielectric constants \(\varepsilon_1\) and \(\varepsilon_2\), as shown in figures. The distance between the plates is d and area of each plate is A. If capacitance in first configuration and second configuration are \(C_1\) and \(C_2\) respectively, then \(\frac{C_1}{C_2}\) is",
    img(30, 9, (705, 595, 1005, 962), "first configuration: dielectrics ε2 (top) and ε1 (bottom) stacked between the plates; second configuration: ε2 (left) and ε1 (right) side by side")),
  opts(r"\(\frac{4\varepsilon_1\varepsilon_2}{(\varepsilon_1 + \varepsilon_2)^2}\)",
       r"\(\frac{\varepsilon_0(\varepsilon_1 + \varepsilon_2)}{2}\)",
       r"\(\frac{\varepsilon_1\varepsilon_2}{\varepsilon_1 + \varepsilon_2}\)",
       r"\(\frac{\varepsilon_1\varepsilon_2^2}{(\varepsilon_1 + \varepsilon_2)^2}\)"),
  ["A"],
  p(r"\(C = \frac{k\varepsilon_0 A}{d}\)",
    r"\(C_1 = \frac{\varepsilon_0 A}{\frac{d}{2\varepsilon_1} + \frac{d}{2\varepsilon_2}} = \frac{\varepsilon_0 A}{d}\left\lbrace \frac{1}{\frac{\varepsilon_2 + \varepsilon_1}{2\varepsilon_1\varepsilon_2}} \right\rbrace\)",
    r"\(C_2 = \frac{\varepsilon_0}{d}\left(\varepsilon_1\frac{A}{2} + \varepsilon_2\frac{A}{2}\right) = \frac{\varepsilon_0 A}{d}\left\lbrace \frac{\varepsilon_1}{2} + \frac{\varepsilon_2}{2} \right\rbrace\)",
    r"\(\frac{C_1}{C_2} = \frac{2\varepsilon_1\varepsilon_2}{(\varepsilon_2 + \varepsilon_1)\frac{(\varepsilon_1 + \varepsilon_2)}{2}} = \frac{4\varepsilon_1\varepsilon_2}{(\varepsilon_1 + \varepsilon_2)^2}\)"))

at(10)

q(31, "Thermodynamics",
  p(r"A piston of mass M is hung from a massless spring whose restoring force law goes as \(F = -kx^3\), where k is the spring constant of appropriate dimension. The piston separates the vertical chamber into two parts, where the bottom part is filled with 'n' moles of an ideal gas. An external work is done on the gas isothermally (at a constant temperature T) with the help of a heating filament (with negligible volume) mounted in lower part of the chamber, so that the piston goes up from a height \(L_0\) to \(L_1\), the total energy delivered by the filament is: (Assume spring to be in its natural length before heating)",
    img(31, 10, (220, 488, 492, 694), "vertical chamber with a piston hung from a spring at the top; gas below; piston rises from height L0 to L1")),
  opts(r"\(nRT\ln\left(\frac{L_1}{L_0}\right) + Mg(L_1 - L_0) + \frac{k}{4}(L_1^4 - L_0^4)\)",
       r"\(3nRT\ln\left(\frac{L_1}{L_0}\right) + 2Mg(L_1 - L_0) + \frac{k}{3}(L_1^3 - L_0^3)\)",
       r"\(nRT\ln\left(\frac{L_1^2}{L_0^2}\right) + \frac{Mg}{2}(L_1 - L_0) + \frac{k}{4}(L_1^4 - L_0^4)\)",
       r"\(nRT\ln\left(\frac{L_1}{L_0}\right) + Mg(L_1 - L_0) + \frac{3k}{4}(L_1^4 - L_0^4)\)"),
  ["A"],
  p("From energy conservation",
    r"heat given = (\(\Delta U + \Delta W\)) for gas + change in G.P.E. of piston + energy stored in spring",
    r"\(= 0 + \mu RT\ln\frac{V_2}{V_1} + Mg(h_2 - h_1) + \frac{1}{4}k(x_2^4 - x_1^4)\)",
    r"\(= nRT\ln\frac{L_1}{L_0} + Mg(L_1 - L_0) + \frac{k}{4}(L_1 - L_0)^4\)",
    "None option matches."),
  status="NEEDS_REVIEW",
  note="Career Point: 'None option matches'. Checked: spring compressed by L1 − L0 from natural length, so spring energy is k(L1 − L0)^4/4, not k(L1^4 − L0^4)/4; no option is exactly right. Option (1) is the evidently intended one and is stored; confirm against NTA's final key.")

q(32, "Motion in a Plane",
  p(r"The angle of projection of a particle is measured from the vertical axis as \(\phi\) and the maximum height reached by the particle is \(h_m\). Here \(h_m\) as function of \(\phi\) can be presented as"),
  opts(img(32, 10, (735, 105, 897, 266), "h_m falling steeply from a maximum at φ = 0 and flattening towards 90°, concave up"),
       img(32, 10, (930, 105, 1092, 266), "h_m rising from zero to a maximum and falling to zero at 90°"),
       img(32, 10, (735, 270, 897, 428), "h_m rising from a small value and increasing steeply towards 90°"),
       img(32, 10, (930, 270, 1092, 428), "h_m flat near its maximum at φ = 0 and falling to zero at 90°, concave down")),
  ["D"],
  p(r"\(h = \frac{u^2\sin^2\theta}{2g}\), \(\theta = 90^\circ - \phi\)",
    r"\(\Rightarrow h = \frac{u^2\cos^2\phi}{2g}\)",
    r"From \(\phi = 0\) to \(\phi = 90^\circ\)",
    r"h decreases with cos<sup>2</sup> function."))

q(33, "Units and Measurement",
  p("A person measures mass of 3 different particles as 435.42 g, 226.3 g and 0.125 g. According to the rules for arithmetic operations with significant figures, the addition of the masses of 3 particles will be"),
  opts("661.8 g", "661.84 g", "662 g", "661.845 g"),
  ["A"],
  p("435.42 + 226.3 + 0.125 = 661.85",
    "For addition, minimum decimal number is considered for reporting the measured value",
    r"\(\Rightarrow\) 661.8"))

q(34, "Thermodynamics",
  p("During the melting of a slab of ice at 273 K at atmospheric pressure:"),
  opts("Internal energy of ice-water system remains unchanged",
       "Internal energy of the ice-water system decreases",
       "Positive work is done by the ice-water system on the atmosphere",
       "Positive work is done on the ice-water system by the atmosphere"),
  ["D"],
  p("Melting of ice requires heat therefore internal energy increases.",
    "But because of decrease in volume the work done on atmosphere is negative or atmosphere does positive work on ice-water system."))

at(11)

q(35, "Dual Nature of Radiation and Matter",
  p("The work function of a metal is 3 eV. The color of the visible light that is required to cause emission of photoelectrons is"),
  opts("Red", "Yellow", "Green", "Blue"),
  ["D"],
  p(r"\(\lambda = \frac{12400}{3}\) Å = 4133 Å",
    r"and \(\lambda_{visible} \in\) (3800 – 7600) Å (VIBGYOR)",
    "Therefore, most appropriate response is blue."))

q(36, "Gravitation",
  p("Match the <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>A.</td><td>Gravitational constant</td><td>I.</td><td>[LT<sup>–2</sup>]</td></tr>"
    r"<tr><td>B.</td><td>Gravitational potential energy</td><td>II.</td><td>[L<sup>2</sup>T<sup>–2</sup>]</td></tr>"
    r"<tr><td>C.</td><td>Gravitational potential</td><td>III.</td><td>[ML<sup>2</sup>T<sup>–2</sup>]</td></tr>"
    r"<tr><td>D.</td><td>Acceleration due to gravity</td><td>IV.</td><td>[M<sup>–1</sup>L<sup>3</sup>T<sup>–2</sup>]</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-III, C-IV, D-II", "A-III, B-II, C-I, D-IV"),
  ["B"],
  p(r"(A) \(F = \frac{Gm^2}{r^2} \Rightarrow G = \frac{Fr^2}{m^2} = \frac{MLT^{-2}L^2}{M^2} = M^{-1}L^3T^{-2}\)",
    r"A \(\rightarrow\) IV",
    r"(B) G.P.E \(\equiv\) Energy \(\equiv ML^2T^{-2}\)",
    r"B \(\rightarrow\) III",
    r"(C) G.P \(= \frac{mgh}{m} = gh \equiv V^2 \equiv L^2T^{-2}\)",
    r"C \(\rightarrow\) II",
    r"(D) \(g \equiv LT^{-2}\)",
    r"D \(\rightarrow\) I"))

q(37, "System of Particles and Rotational Motion",
  p("A force of 49 N acts tangentially at the highest point of a sphere (solid) of mass 20 kg, kept on a rough horizontal plane. If the sphere rolls without slipping, then the acceleration of the center of the sphere is",
    img(37, 11, (225, 1177, 492, 1342), "solid sphere of radius r on a rough floor with a horizontal force F = 49 N at its top")),
  opts(r"2.5 m/s<sup>2</sup>", r"0.25 m/s<sup>2</sup>", r"3.5 m/s<sup>2</sup>", r"0.35 m/s<sup>2</sup>"),
  ["C"],
  p(r"\(\tau = I\alpha \Rightarrow 49 \times 2r = \frac{7}{5}mr^2\alpha\)",
    r"\(49 \times 2r = \frac{7}{5}mra\)",
    r"\(\frac{49 \times 2 \times 5}{7 \times 20} = a\)",
    r"a = 3.5 m/s<sup>2</sup>"))

q(38, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Choose the correct logic circuit for the given truth table having inputs A and B.",
    "<table><tr><th colspan=\"2\">Inputs</th><th>Output</th></tr>"
    "<tr><td>A</td><td>B</td><td>Y</td></tr>"
    "<tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>0</td></tr>"
    "<tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>"),
  opts(img(38, 11, (740, 588, 1102, 658), "A and B into an OR gate, followed by a NOT gate, then ANDed with A to give Y"),
       img(38, 11, (740, 664, 1102, 741), "A and B into an OR gate, output ANDed with A to give Y"),
       img(38, 11, (740, 744, 1102, 821), "A and B into an OR gate, output ANDed with NOT A to give Y"),
       img(38, 11, (740, 826, 1102, 902), "A and B into an OR gate, output ANDed with B to give Y")),
  ["B"],
  p(r"Option (1) \(= (\overline{A + B}) \cdot A = (\bar{A} \cdot \bar{B}) \cdot A = 0\)",
    r"Option (2) \(= (A + B) \cdot A = A \cdot A + A \cdot B = A\)",
    r"Option (3) \((A + B) \cdot \bar{A} = A \cdot \bar{A} + \bar{A} \cdot B = \bar{A}B\)",
    r"Option (4) \((A + B) \cdot B = A \cdot B + B \cdot B = B\)",
    r"\(\Rightarrow\) option (2) matches the truth table"))

q(39, "Electrostatic Potential and Capacitance",
  p("The electrostatic potential on the surface of uniformly charged spherical shell of radius R = 10 cm is 120 V. The potential at the centre of shell, at a distance r = 5 cm from centre, and at a distance r = 15 cm from the centre of the shell respectively, are:"),
  opts("120V, 120V, 80V", "40V, 40V, 80V", "0V, 120V, 40V", "0V, 0V, 80V"),
  ["A"],
  p(r"For \(r \le R\): \(V = \frac{kQ}{R}\)",
    r"For \(r \gt R\): \(V = \frac{kQ}{r}\)",
    "(i) For r = 0 and r = 5 cm (&lt; R = 10 cm) V = 120 V",
    r"(ii) For r = 15 cm \(V = \frac{kQ}{R}\cdot\frac{R}{r} = 120 \times \frac{10}{15} = 80\) V"))

at(12)

q(40, "Mechanical Properties of Fluids",
  p(r"Consider a completely full cylindrical water tank of height 1.6 m and of cross-sectional area 0.5 m<sup>2</sup>. It has a small hole in its side at a height 90 cm from the bottom. Assume, the cross-sectional area of the hole to be negligibly small as compared to that of the water tank. If a load 50 kg is applied at the top surface of the water in the tank then the velocity of the water coming out at the instant when the hole is opened is: (g = 10 m/s<sup>2</sup>)"),
  opts("3 m/s", "2 m/s", "5 m/s", "4 m/s"),
  ["D"],
  p(img(40, 12, (180, 760, 527, 968), "tank of height 1.6 m and area 0.5 m² with a 50 kg load on the water surface and a hole 0.9 m above the bottom"),
    r"\(\Delta P = \frac{1}{2}\rho v^2\)",
    r"\(\frac{mg}{A} + \rho g\Delta h = \frac{1}{2}\rho v^2\)",
    r"\(\frac{500}{0.5} + 10^3 \times 10 \times 0.7 = \frac{1}{2} \times 10^3 v^2\)",
    r"\(1 + 7 = \frac{1}{2}v^2\)",
    "v = 4 m/s"))

q(41, "Thermodynamics",
  p(r"A gas is kept in a container having walls which are thermally non-conducting. Initially the gas has a volume of 800 cm<sup>3</sup> and temperature 27°C. The change in temperature when the gas is adiabatically compressed to 200 cm<sup>3</sup> is: (Take \(\gamma = 1.5\); \(\gamma\) is the ratio of specific heats at constant pressure and at constant volume)"),
  opts("300 K", "522 K", "327 K", "600 K"),
  ["A"],
  p(r"Being adiabatic process \(PV^\gamma\) = constant, where \(\gamma = 1.5\) and also \(TV^{\gamma - 1}\) = constant",
    r"\(300\left\lbrace 800 \right\rbrace^{0.5} = T\left\lbrace 200 \right\rbrace^{0.5}\)",
    r"T = 300 × 2 = 600 K",
    r"\(\Delta T\) = 600 – 300 = 300 K"))

q(42, "Oscillations",
  p(r"Two blocks of masses m and M, (M &gt; m) are placed on a frictionless table as shown in figure. A massless spring with spring constant k is attached with the lower block. If the system is slightly displaced and released, then (\(\mu\) = coefficient of friction between the two blocks)",
    img(42, 12, (705, 410, 1042, 537), "block M on a frictionless floor attached by spring k to a wall, block m on top of M with friction μ between them"),
    r"A. The time period of small oscillation of the two blocks is \(T = 2\pi\sqrt{\frac{(m + M)}{k}}\)",
    r"B. The acceleration of the blocks is \(a = -\frac{kx}{M + m}\) (x = displacement of the blocks from the mean position)",
    r"C. The magnitude of the frictional force on the upper block is \(\frac{m\mu|x|}{M + m}\)",
    r"D. The maximum amplitude of the upper block, if it does not slip, is \(\frac{\mu(M + m)g}{k}\)",
    r"E. Maximum frictional force can be \(\mu(M + m)g\)",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("B, C, D only", "A, B, C only", "A, B, D only", "C, D, E only"),
  ["C"],
  p(r"A. Assuming no slipping, \(T = 2\pi\sqrt{\frac{m_{total}}{k}}\). A is correct.",
    r"B. Assuming no slipping, \(a = -\frac{kx}{M + m}\). B is correct.",
    r"C. \(f = ma = \frac{m \times k|x|}{m + M}\), which is not \(\frac{m\mu|x|}{M + m}\). C is incorrect.",
    r"D. For no slipping \(\frac{kx_0}{m + M} \le \mu g\). D is correct.",
    r"E. \(f_{max} = \mu mg\). E is incorrect."),
  note="Solution corrected: Career Point's working calls C correct (f = mkx/(m+M)), which contradicts its own answer (3); the statement has μ in place of k, so C is incorrect. Also fixed B's working (a = kx/(M+m), source printed |F|/m).")

at(13)

q(43, "Ray Optics and Optical Instruments",
  p("The radii of curvature for a thin convex lens are 10 cm and 15 cm respectively. The focal length of the lens is 12 cm. The refractive index of the lens material is"),
  opts("1.5", "1.2", "1.4", "1.8"),
  ["A"],
  p("For biconvex R<sub>1</sub> = 10, R<sub>2</sub> = 15",
    r"\(\frac{1}{f} = (\mu - 1)\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{12} = (\mu - 1)\left(\frac{1}{10} + \frac{1}{15}\right) = (\mu - 1)\left(\frac{1}{6}\right)\)",
    r"\(\mu - 1 = \frac{1}{2} \Rightarrow \mu = 1.5\)"))

q(44, "Oscillations",
  p("Which of the following curves possibly represent one-dimensional motion of a particle?",
    "A.", img(44, 13, (210, 578, 422, 777), "phase increasing linearly with time, with a negative intercept"),
    "B.", img(44, 13, (210, 785, 487, 992), "velocity versus displacement: a circle centred at the origin traversed clockwise"),
    "C.", img(44, 13, (210, 1005, 422, 1207), "velocity versus time: a circle centred at the origin"),
    "D.", img(44, 13, (210, 1215, 442, 1415), "total distance versus time: a non-decreasing broken line starting at the origin"),
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A and B only", "A, C and D only", "A, B and C only", "A, B and D only"),
  ["D"],
  p(r"A. Phase increase with time in SHM \(\Rightarrow\) Correct",
    r"B. Velocity and displacement are related in elliptical/circular relation i.e. \(\frac{v^2}{v_0^2} + \frac{x^2}{x_0^2} = 1\) \(\Rightarrow\) Correct",
    r"C. At same time particle can't have two velocities \(\Rightarrow\) Incorrect",
    r"D. Distance always increases \(\Rightarrow\) Correct"))

q(45, "Current Electricity",
  p(r"A wire of length 25 m and cross-sectional area 5 mm<sup>2</sup> having resistivity \(2 \times 10^{-6}\ \Omega\) m is bent into a complete circle. The resistance between diametrically opposite points will be"),
  opts(r"100 Ω", r"50 Ω", r"12.5 Ω", r"25 Ω"),
  [],
  p(img(45, 13, (700, 680, 952, 862), "circle with two halves each of resistance R/2 between diametrically opposite terminals"),
    "Let R be total resistance across ends of wire, then",
    r"\(R_{eq} = \frac{R}{4} = \frac{\rho\ell}{4A} = \frac{2 \times 10^{-6} \times 25}{4 \times 5 \times 10^{-6}} = 2.5\ \Omega\)",
    "None matches the options."),
  status="NEEDS_REVIEW",
  note="Career Point: 'None matches the options'. Checked: R = ρL/A = 10 Ω, two halves of 5 Ω in parallel give 2.5 Ω, which is not an option; no answer stored. Likely dropped/bonus by NTA; confirm against NTA's final key.")

q(46, "Moving Charges and Magnetism",
  p(r"A loop ABCDA, carrying current I = 12 A, is placed in a plane, consists of two semi-circular segments of radius \(R_1 = 6\pi\) m and \(R_2 = 4\pi\) m. The magnitude of the resultant magnetic field at center O is \(k \times 10^{-7}\) T. The value of k is ______. (Given \(\mu_0 = 4\pi \times 10^{-7}\) Tm A<sup>–1</sup>)",
    img(46, 13, (725, 1250, 1022, 1412), "loop A to B straight, B to C along a semicircle of radius R2 about O, C to D straight, D back to A along a semicircle of radius R1 about O")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(B = \frac{\mu_0 I}{2r}\frac{\theta}{2\pi}\) for an arc",
    r"For semicircle \(B = \frac{\mu_0 I}{4r}\)",
    r"\(B_{net} = \frac{\mu_0 I}{4\left\lbrace 4\pi \right\rbrace} - \frac{\mu_0 I}{4(6\pi)} = \frac{\mu_0 I}{4\pi}\left[\frac{1}{4} - \frac{1}{6}\right]\)",
    r"\(= 10^{-7} \times 12 \times \frac{2}{24} = 10^{-7}\) T \(\Rightarrow k = 1\)"))

at(14)

q(47, "Current Electricity",
  p(r"In the figure shown below, a resistance of 150.4 Ω is connected in series to an ammeter A of resistance 240 Ω. A shunt resistance of 10 Ω is connected in parallel with the ammeter. The reading of the ammeter is ______ mA.",
    img(47, 14, (200, 512, 577, 752), "20 V cell in series with 150.4 Ω and an ammeter A that has a 10 Ω shunt across it")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(i_0 = \frac{20}{150.4 + \frac{240 \times 10}{250}} = \frac{20}{150.4 + 9.6} = \frac{20}{160} = \frac{1}{8}\) A",
    r"\(i_A = \frac{1}{8} \times \frac{10}{250} \times 1000\) mA",
    "= 5 mA"))

q(48, "Gravitation",
  p("Three identical spheres of mass m, are placed at the vertices of an equilateral triangle of length a. When released, they interact only through gravitational force and collide after a time T = 4 seconds. If the sides of the triangle are increased to length 2a and also the masses of the spheres are made 2m, then they will collide after ______ seconds."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"As limiting case of elliptical path is straight line therefore proportionality \(T^2 \propto \frac{a^3}{M}\) will holds from \(\left(T^2 = \frac{4\pi^2}{GM}r^3\right)\)",
    r"\(\frac{4^2}{T^2} = \frac{a^3}{m}\cdot\frac{2m}{(2a)^3} = \frac{2}{8} = \frac{1}{4}\)",
    r"\(\frac{4}{T} = \frac{1}{2}\)",
    "T = 8 seconds"))

q(49, "Wave Optics",
  p("Two coherent monochromatic light beams of intensities 4I and 9I are superimposed. The difference between the maximum and minimum intensities in the resulting interference pattern is xI. The value of x is ______."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(I_{max} = \left(\sqrt{4I} + \sqrt{9I}\right)^2 = 25I\)",
    r"\(I_{min} = \left(\sqrt{4I} - \sqrt{9I}\right)^2 = I\)",
    r"\(\Delta I = 24I\)"))

q(50, "Moving Charges and Magnetism",
  p("A 4.0 cm long straight wire carrying a current of 8 A is placed perpendicular to a uniform magnetic field of strength 0.15 T. The magnetic force on the wire is ______ mN."),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(F = i\ell B\)",
    r"\(= 8 \times 4 \times 10^{-2} \times 0.15\) newton",
    r"\(= 8 \times 4 \times 10^{-2} \times 0.15 \times 10^{3}\) mN",
    r"\(= 32 \times 1.5\) mN",
    "= 48 mN"))

paper.save()
