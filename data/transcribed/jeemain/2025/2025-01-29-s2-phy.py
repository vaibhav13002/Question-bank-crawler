"""29 Jan 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Units and Measurement",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<table><tr><th>List-I</th><th>List-II</th></tr>"
    "<tr><td>(A) Young's Modulus</td><td>(I) ML<sup>−1</sup>T<sup>−1</sup></td></tr>"
    "<tr><td>(B) Torque</td><td>(II) ML<sup>−1</sup>T<sup>−2</sup></td></tr>"
    "<tr><td>(C) Coefficient of Viscosity</td><td>(III) M<sup>−1</sup>L<sup>3</sup>T<sup>−2</sup></td></tr>"
    "<tr><td>(D) Gravitational Constant</td><td>(IV) ML<sup>2</sup>T<sup>−2</sup></td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)",
       "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(I), (B)-(III), (C)-(II), (D)-(IV)"),
  ["B"],
  p(r"(A) \(\frac{F}{A} = (Y)\left(\frac{\Delta \ell}{\ell}\right) \Rightarrow \frac{M^1L^1T^{-2}}{L^2} = (Y)\left(\frac{L}{L}\right) \Rightarrow [Y] = M^1L^{-1}T^{-2}\)",
    r"(B) \(\tau = (F)(r) = (M^1L^1T^{-2})(L) = M^1L^2T^{-2}\)",
    r"(C) \(F = 6\pi\eta rv \Rightarrow M^1L^1T^{-2} = [\eta][L]\left(\frac{L}{T}\right)\)",
    r"\([\eta] = M^1L^{-1}T^{-1}\)",
    r"(D) \(F = \frac{Gm_1m_2}{r^2} \Rightarrow M^1L^2T^{-2} = \frac{[G](M)(M)}{L^2}\)",
    r"\([G] = M^{-1}L^3T^{-2}\)"))

q(27, "Thermodynamics",
  p("Given below are two statements one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> With the increase in the pressure of an ideal gas, the volume falls off more rapidly in an isothermal process in comparison to the adiabatic process.",
    r"<strong>Reason (R):</strong> In isothermal process, PV = constant, while in adiabatic process PV<sup>γ</sup> = constant. Here γ is the ratio of specific heats, P is the pressure and V is the volume of the ideal gas.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is <strong>NOT</strong> the correct explanation of <strong>(A)</strong>",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the <strong>correct</strong> explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false"),
  ["C"],
  p(r"For isothermal process PV = constant \(\Rightarrow V \propto \frac{1}{P} \Rightarrow\) decrease more rapidly.",
    r"For adiabatic process PV<sup>γ</sup> = constant \(\Rightarrow V \propto \frac{1}{P^{1/\gamma}} \propto \frac{1}{P^{5/7}} \Rightarrow\) decrease slowly",
    img(27, 2, (165, 1140, 520, 1345), "V versus P graph: the isothermal curve V ∝ 1/P falls below the adiabatic curve V ∝ 1/P^(5/7)"),
    "In isothermal process, the volume will fall more rapidly as compared to an adiabatic process.",
    "Answer should be (2)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 2)",
  note="Own working: |dV/dP| = V/P (isothermal) > V/(γP) (adiabatic), so A true and R explains it, giving option 2, not NTA's option 3.")

at(3)

q(28, "Atoms",
  p("The number of spectral lines emitted by atomic hydrogen that is in the 4<sup>th</sup> energy level, is"),
  opts("0", "3", "1", "6"),
  ["D"],
  p(r"Types of spectral lines = \(\frac{n(n-1)}{2} = \frac{4(4-1)}{2} = 6\) emitted by a sample",
    "If it were a single H-atom, then maximum number of spectral lines would be = 3"))

q(29, "Oscillations",
  p(r"Two bodies A and B of equal mass are suspended from two massless springs of spring constant k<sub>1</sub> and k<sub>2</sub>, respectively. If the bodies oscillate vertically such that their amplitudes are equal, the ratio of the maximum velocity of A to the maximum velocity of B is"),
  opts(r"\(\sqrt{\frac{k_2}{k_1}}\)", r"\(\frac{k_2}{k_1}\)", r"\(\sqrt{\frac{k_1}{k_2}}\)", r"\(\frac{k_1}{k_2}\)"),
  ["C"],
  p(r"\(\omega_1 = \sqrt{\frac{k_1}{m}}\), \(\omega_2 = \sqrt{\frac{k_2}{m}} \Rightarrow \frac{\omega_1}{\omega_2} = \sqrt{\frac{k_1}{k_2}}\)",
    r"\(\frac{(V_{max})_A}{(V_{max})_B} = \frac{\omega_1 A}{\omega_2 A} = \frac{\omega_1}{\omega_2} = \sqrt{\frac{k_1}{k_2}}\)"))

q(30, "Dual Nature of Radiation and Matter",
  p("In an experiment with photoelectric effect, the stopping potential,"),
  opts("Decreases with increase in the intensity of the incident light",
       r"Is \(\left(\frac{1}{e}\right)\) times the maximum kinetic energy of the emitted photoelectrons.",
       "Increases with increase in the wavelength of the incident light",
       "Increases with increase in the intensity of the incident light"),
  ["B"],
  p(r"\(KE_{max} = eV_{st} \Rightarrow V_{st} = \frac{KE_{max}}{e}\)"))

q(31, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave propagates along the +x direction in free space. The components of the electric field, \(\vec{E}\) and magnetic field, \(\vec{B}\) vectors associated with the wave in cartesian frame are"),
  opts("E<sub>y</sub>, B<sub>x</sub>", "E<sub>y</sub>, B<sub>z</sub>", "E<sub>x</sub>, B<sub>y</sub>", "E<sub>z</sub>, B<sub>y</sub>"),
  ["B"],
  p(img(31, 3, (185, 1125, 330, 1270), "cyclic order E to B to C around a circle"),
    r"\(\hat{E} \times \hat{B} = \hat{C}\)",
    r"\(E \to y,\ B \to z,\ C \to x\)",
    r"\(\hat{E} \times \hat{B} = \hat{j} \times \hat{k} = \hat{i} = \hat{C}\)"))

at(4)

q(32, "Ray Optics and Optical Instruments",
  p(r"Two identical symmetric double convex lenses of focal length f are cut into two equal parts L<sub>1</sub>, L<sub>2</sub> by AB plane and L<sub>3</sub>, L<sub>4</sub> by XY plane as shown in figure respectively. The ratio of focal length of lenses L<sub>1</sub> and L<sub>3</sub> is",
    img(32, 4, (385, 195, 800, 490), "a double convex lens cut by horizontal plane AB along the axis into L1 and L2, or cut by vertical plane XY into plano-convex halves L3 and L4")),
  opts("2 : 1", "1 : 2", "1 : 4", "1 : 1"),
  ["B"],
  p(img(32, 4, (245, 600, 560, 840), "lens cut along axis has focal length f1 = f; plano-convex half has f3 = 2f"),
    r"\(\frac{f_1}{f_3} = \frac{f}{2f} = \frac{1}{2}\)"))

q(33, "Electric Charges and Fields",
  p(r"An electric dipole is placed at a distance of 2 cm from an infinite plane sheet having positive charge density \(\sigma_0\). Choose the correct option from the following.",
    img(33, 4, (530, 1015, 660, 1250), "positively charged plane sheet with a dipole −q to +q pointing away from the sheet, perpendicular to it")),
  opts("Torque on dipole is zero and net force acts towards the sheet.",
       "Torque on dipole is zero and net force is directed away from the sheet.",
       "Potential energy of dipole is minimum and torque is zero.",
       "Potential energy and torque both are maximum."),
  ["C"],
  p(img(33, 5, (170, 150, 620, 385), "plate with dipole; forces qE on each charge in opposite directions along the field"),
    r"Since \(\theta = 0 \Rightarrow \tau = 0\) and since it is a stable equilibrium, the potential energy will be minimum."))

at(5)

TT = lambda rows: "<table><tr><th>A</th><th>B</th><th>Y</th></tr>" + "".join(
    "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"

q(34, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table for the circuit given below is:",
    img(34, 5, (370, 500, 830, 650), "A and NOT B into an AND gate, NOT A and B into a second AND gate, both outputs into an OR gate giving Y")),
  opts(TT(["000", "111", "101", "011"]), TT(["000", "100", "110", "011"]),
       TT(["000", "101", "010", "110"]), TT(["000", "011", "101", "110"])),
  ["D"],
  p(img(34, 5, (185, 850, 810, 995), "same circuit labelled with A·B̄ and Ā·B at the AND outputs"),
    r"output = \(A\cdot\bar{B} + \bar{A}\cdot B\) = XOR gate"))

q(35, "Electric Charges and Fields",
  p(r"A point charge causes an electric flux of \(-2 \times 10^4\) Nm<sup>2</sup>C<sup>−1</sup> to pass through a spherical Gaussian surface of 8.0 cm radius, centred on the charge. The value of the point charge is: (Given: \(\epsilon_0 = 8.85 \times 10^{-12}\) C<sup>2</sup>N<sup>−1</sup>m<sup>−2</sup>)"),
  opts(r"\(-15.7 \times 10^{-8}\) C", r"\(17.7 \times 10^{-8}\) C", r"\(-17.7 \times 10^{-8}\) C", r"\(15.7 \times 10^{-8}\) C"),
  ["C"],
  p(r"\(\phi_{net} = \frac{q_{in}}{\varepsilon_0}\)",
    r"\(q_{in} = (\phi_{net})(\varepsilon_0) = (-2 \times 10^4)(8.85 \times 10^{-12}) = -17.7 \times 10^{-8}\) C"))

at(6)

q(36, "Thermodynamics",
  p(img(36, 6, (180, 155, 620, 367), "P-V diagram: adiabatic A to B from the 500 K isotherm to the 450 K isotherm, then isothermal B to C along 450 K; volumes VA, VB, VC marked"),
    r"A poly-atomic molecule (C<sub>V</sub> = 3R, C<sub>P</sub> = 4R, where R is gas constant) goes from phase space point A(P<sub>A</sub> = 10<sup>5</sup> Pa, V<sub>A</sub> = \(4 \times 10^{-6}\) m<sup>3</sup>) to point B (P<sub>B</sub> = \(5 \times 10^4\) Pa, V<sub>B</sub> = \(6 \times 10^{-6}\) m<sup>3</sup>) to point C(P<sub>C</sub> = 10<sup>4</sup> Pa, V<sub>C</sub> = \(8 \times 10^{-6}\) m<sup>3</sup>). A to B is an adiabatic path and B to C is an isothermal path.",
    "The net heat absorbed per unit mole by the system is:"),
  opts(r"400R ln4", r"450R (ln4 − ln3)", r"500R (ln3 + ln4)", r"500R ln2"),
  ["B"],
  p(r"\(Q_{A\to B} = 0\)",
    r"\(Q_{B\to C} = W + \Delta U = nRT\ \ell n\left(\frac{V_f}{V_i}\right) + 0\)",
    r"\(Q_{B\to C} = nR(450)\ \ell n\left(\frac{8 \times 10^{-6}}{6 \times 10^{-6}}\right) = nR(450)\ \ell n\left(\frac{4}{3}\right)\)",
    r"\(Q_{net} = 0 + nR(450)\ \ell n\left(\frac{4}{3}\right)\)",
    r"\(\frac{Q_{net}}{n} = 450R\ \ell n\left(\frac{4}{3}\right)\)",
    "In the isothermal process from B to C, the product of PV is not same, so data of P and V at point B and C are not proper."),
  note="Checked: P, V data at B and C are inconsistent with an isotherm, but using T = 450 K from the figure and V_C/V_B = 4/3 gives 450R ln(4/3), option 2.")

q(37, "Current Electricity",
  p("The difference of temperature in a material can convert heat energy into electrical energy. To harvest the heat energy, the material should have"),
  opts("high thermal conductivity and low electrical conductivity",
       "low thermal conductivity and low electrical conductivity",
       "low thermal conductivity and high electrical conductivity",
       "high thermal conductivity and high electrical conductivity"),
  ["C"],
  p("If thermal conductivity of the material is low, the temperature difference will be maintained and if electrical conductivity is large, the current will also be large."))

q(38, "Magnetism and Matter",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    "<table><tr><th>List-I</th><th>List-II</th></tr>"
    "<tr><td>(A) Magnetic Induction</td><td>(i) Ampere meter<sup>2</sup></td></tr>"
    "<tr><td>(B) Magnetic intensity</td><td>(ii) Weber</td></tr>"
    "<tr><td>(C) Magnetic flux</td><td>(iii) Gauss</td></tr>"
    "<tr><td>(D) Magnetic moment</td><td>(iv) Ampere meter</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(III), (B)-(II), (C)-(I), (D)-(IV)",
       "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)",
       "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)"),
  ["C"],
  p(r"(A) Magnetic field induction (B) \(\to\) Tesla or gauss",
    r"(B) Magnetic intensity \(H = \frac{B}{\mu_0}\) = ni = Ampere per meter",
    r"(C) Magnetic flux \(\phi = BA\) = (Tesla)(m<sup>2</sup>) = weber",
    r"(D) Magnetic moment (M) = NiA = Ampere·m<sup>2</sup>",
    "Answer should be (3), but the unit of magnetic intensity is incorrect in this question."),
  note="Checked: H is in A/m, so List-II (iv) 'Ampere meter' is a misprint; the only consistent match is option 3.")

at(7)

q(39, "Work, Energy and Power",
  p("Given below are two statements. One is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong>",
    img(39, 7, (325, 390, 610, 500), "spheres A, B, C in a line moving right with vA = 5, vB = 2, vC = 4"),
    r"Three identical spheres of same mass undergo one dimensional motion as shown in figure with initial velocities v<sub>A</sub> = 5 m/s, v<sub>B</sub> = 2 m/s, v<sub>C</sub> = 4 m/s. If we wait sufficiently long for elastic collision to happen, then v<sub>A</sub> = 4 m/s, v<sub>B</sub> = 2 m/s, v<sub>C</sub> = 5 m/s will be the final velocities.",
    "<strong>Reason (R):</strong> In an elastic collision between identical masses, two objects exchange their velocities.",
    "In the light of the above statements choose the correct answer from the options given below:"),
  opts("<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is <strong>NOT</strong> the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false"),
  ["A"],
  p(img(39, 7, (190, 820, 460, 1135), "initially vA = 5, vB = 2, vC = 4; finally vA = 2, vB = 4, vC = 5"),
    "So assertion is false but reason is true."))

q(40, "Ray Optics and Optical Instruments",
  p("A convex lens made of glass (refractive index = 1.5) has focal length 24 cm in air. When it is totally immersed in water (refractive index = 1.33), its focal length changes to"),
  opts("48 cm", "96 cm", "24 cm", "72 cm"),
  ["B"],
  p(r"\(\frac{1}{f} = \left(\frac{n_l}{n_m} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{24} = \left(\frac{3/2}{1} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \frac{1}{2}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{f_2} = \left(\frac{3/2}{4/3} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \left(\frac{1}{8}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{f_2}{24} = \frac{8}{2} \Rightarrow f_2 = 96\) cm"))

at(8)

q(41, "Electrostatic Potential and Capacitance",
  p(r"A capacitor, C<sub>1</sub> = 6 μF is charged to a potential difference of V<sub>0</sub> = 5 V using a 5 V battery. The battery is removed and another capacitor, C<sub>2</sub> = 12 μF is inserted in place of battery. When the switch 'S' is closed, the charge flows between the capacitors for some time until equilibrium condition is reached. What are the charges (q<sub>1</sub> and q<sub>2</sub>) on the capacitors C<sub>1</sub> and C<sub>2</sub> when equilibrium condition is reached.",
    img(41, 8, (465, 520, 715, 685), "C1 and C2 connected in a loop through switch S")),
  opts("q<sub>1</sub> = 15 μC, q<sub>2</sub> = 30 μC", "q<sub>1</sub> = 30 μC, q<sub>2</sub> = 15 μC",
       "q<sub>1</sub> = 20 μC, q<sub>2</sub> = 10 μC", "q<sub>1</sub> = 10 μC, q<sub>2</sub> = 20 μC"),
  ["D"],
  p(img(41, 8, (170, 770, 535, 935), "C1 = 6 μF at 5 volt and uncharged C2 = 12 μF joined through switch S"),
    r"\(V_C = \frac{C_1V_1 + C_2V_2}{C_1 + C_2} = \frac{(6\mu)(5) + (12\mu)(0)}{6\mu + 12\mu} = \frac{5}{3}\) volt",
    r"\(q_1 = C_1V_C = (6\mu)\left(\frac{5}{3}\right) = 10\ \mu C\)",
    r"\(q_2 = C_2V_C = (12\mu)\left(\frac{5}{3}\right) = 20\ \mu C\)"))

at(9)

q(42, "Gravitation",
  p(img(42, 9, (170, 150, 400, 355), "equilateral triangle ABC of side a"),
    r"Three equal masses m are kept at vertices (A, B, C) of an equilateral triangle of side a in free space. At t = 0, they are given initial velocity \(\vec{V}_A = V_0\overrightarrow{AC}\), \(\vec{V}_B = V_0\overrightarrow{BA}\) and \(\vec{V}_C = V_0\overrightarrow{CB}\). Here, \(\overrightarrow{AC}\), \(\overrightarrow{CB}\) and \(\overrightarrow{BA}\) are unit vectors along the edges of the triangle. If the three masses interact gravitationally, then the magnitude of the net angular momentum of the system at the point of collision is:"),
  opts(r"\(\frac{1}{2}amV_0\)", r"\(\frac{3}{2}amV_0\)", r"\(3amV_0\)", r"\(\frac{\sqrt{3}}{2}amV_0\)"),
  ["D"],
  p(img(42, 9, (170, 580, 400, 780), "triangle with masses m at the vertices, each moving with speed v along a side, centroid O with perpendicular to a side"),
    r"\(L_1 = mvr_1 = (m)(v)\left(\frac{a}{2}\tan 30^\circ\right) = \frac{mva}{2\sqrt{3}}\) anticlockwise",
    r"\(L_{net} = 3L_1 = \frac{\sqrt{3}}{2}mva\)"))

q(43, "Ray Optics and Optical Instruments",
  p(img(43, 9, (175, 990, 535, 1160), "two glass blocks with concave surfaces A and B facing each other across air; P is midway, AP = R, object O midway between P and B, at R/2 from B"),
    "Two concave refracting surfaces of equal radii of curvature and refractive index 1.5 face each other in air as shown in figure. A point object O is placed midway, between P and B. The separation between the images of O, formed by each refracting surface is:"),
  opts("0.214 R", "0.411 R", "0.114 R", "0.124 R"),
  ["C"],
  p(img(43, 10, (175, 150, 535, 280), "object between the surfaces, 3R/2 from A and R/2 from B, rays refracting at each surface"),
    r"Surface A: \(\frac{n_2}{v} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\); \(\frac{3/2}{v} - \frac{1}{-3R/2} = \frac{3/2 - 1}{-R}\); \(v = -\frac{9R}{7} = -1.2857R\)",
    r"Surface B: \(\frac{n_2}{v_1} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\); \(\frac{3/2}{v_1} - \frac{1}{-R/2} = \frac{3/2 - 1}{-R}\); \(v_1 = -0.6R\)",
    r"Distance between the images = 2R − (1.2857R + 0.6R) = 0.114R"))

at(10)

q(44, "Laws of Motion",
  p(r"A sand dropper drops sand of mass m(t) on a conveyer belt at a rate proportional to the square root of speed (v) of the belt, i.e. \(\frac{dm}{dt} \propto \sqrt{v}\). If P is the power delivered to run the belt at constant speed then which of the following relationship is true?"),
  opts(r"\(P^2 \propto v^5\)", r"\(P^2 \propto v^3\)", r"\(P \propto \sqrt{v}\)", r"\(P \propto v\)"),
  ["A"],
  p(r"\(F_{ext} = m\frac{dv}{dt} - v_{rel}\frac{dm}{dt}\)",
    r"\(F = (m(t))(0) - (-v)(k\sqrt{v}) \propto v^{3/2}\)",
    r"Power = \(Fv \propto v^{5/2}\)",
    r"\(P^2 \propto v^5\)"))

q(45, "Thermal Properties of Matter",
  p("A cup of coffee cools from 90°C to 80°C in t minutes when the room temperature is 20°C. The time taken by the similar cup of coffee to cool from 80°C to 60°C at the same room temperature is:"),
  opts(r"\(\frac{13}{10}t\)", r"\(\frac{10}{13}t\)", r"\(\frac{5}{13}t\)", r"\(\frac{13}{5}t\)"),
  ["D"],
  p(r"\(-ms\frac{dT}{dt} = \frac{dQ_{loss}}{dt} = KA(T - 20)\)",
    r"\(ms\frac{90 - 80}{t} = KA\left(\frac{90 + 80}{2} - 20\right)\)",
    r"\(ms\left(\frac{80 - 60}{t_2}\right) = KA\left(\frac{80 + 60}{2} - 20\right)\)",
    r"\(t_2 = \frac{13}{5}t\)"))

at(11)

q(46, "Gravitation",
  p(r"Two planets, A and B are orbiting a common star in circular orbits of radii R<sub>A</sub> and R<sub>B</sub>, respectively, with R<sub>B</sub> = 2R<sub>A</sub>. The planet B is \(4\sqrt{2}\) times more massive than planet A. The ratio \(\left(\frac{L_B}{L_A}\right)\) of angular momentum (L<sub>B</sub>) of planet B to that of planet A (L<sub>A</sub>) is closest to integer ______."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(V_0 = \sqrt{\frac{GM_s}{r}} \propto \frac{1}{\sqrt{r}} \propto \frac{1}{\sqrt{2}}\) times",
    r"\(L = mvr = (4\sqrt{2})\left(\frac{1}{\sqrt{2}}\right)(2) = 8\) times"))

q(47, "Motion in a Straight Line",
  p("Two cars P and Q are moving on a road in the same direction. Acceleration of car P increases linearly with time whereas car Q moves with a constant acceleration. Both cars cross each other at time t = 0 for the first time. The maximum possible number of crossing(s) (including the crossing at t = 0) is"),
  [], {"value": 3, "tolerance": 0},
  p(img(47, 11, (170, 570, 630, 842), "car P with initial velocity u1 and acceleration a1 = kt; car Q with initial velocity u2 and constant acceleration a2"),
    r"\(a_{rel} = kt - a_2\), \(u_{rel} = u_1 - u_2\)",
    r"\(a_{rel} = \frac{dv_{rel}}{dt} = kt - a_2\)",
    r"\(\int_{u_{rel}}^{v_{rel}} dv_{rel} = \int_0^t (kt - a_2)\,dt\)",
    r"\(v_{rel} = \frac{kt^2}{2} - a_2t + u_{rel}\)",
    r"\(S_{rel} = \frac{kt^3}{6} - \frac{a_2t^2}{2} + u_{rel}t = 0\)",
    r"\(t\left(kt^2 - 3a_2t + 6u_{rel}\right) = 0\)",
    r"t = 0 and \(t = \frac{-(-3a_2) \pm \sqrt{9a_2^2 - 4(k)(6u_{rel})}}{2k}\)",
    r"If \(9a_2^2 \gt 4(k)(6u_{rel})\) then this equation will have two real positive roots except t = 0. So total real non-negative roots will be three. Therefore they will cross each other maximum three times."))

at(12)

q(48, "Electromagnetic Waves",
  p(r"A parallel plate capacitor consisting of two circular plates of radius 10 cm is being charged by a constant current of 0.15 A. If the rate of change of potential difference between the plates is \(7 \times 10^8\) V/s then the integer value of the distance between the parallel plates is ______ μm. (Take, \(\epsilon_0 = 9 \times 10^{-12}\) F/m, \(\pi = \frac{22}{7}\))"),
  [], {"value": 1320, "tolerance": 0},
  p(r"\(q = CV = \left(\frac{\varepsilon_0 A}{d}\right)V\)",
    r"\(\frac{dq}{dt} = \frac{\varepsilon_0 A}{d}\frac{dV}{dt}\)",
    r"\(0.15 = \frac{(9 \times 10^{-12})\frac{22}{7} \times (0.1)^2}{d} \times (7 \times 10^8)\)",
    r"d = 60 × 22 μm = 1320 μm"))

q(49, "Moving Charges and Magnetism",
  p(r"The magnetic field inside a 200 turns solenoid of radius 10 cm is \(2.9 \times 10^{-4}\) Tesla. If the solenoid carries a current of 0.29 A, then the length of the solenoid is ______ π cm."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(B = \mu_0 ni\)",
    r"\(2.9 \times 10^{-4} = (4\pi \times 10^{-7})\left(\frac{200}{\ell}\right)(0.29)\)",
    r"\(\ell = 8\pi\) cm",
    "In this case, the radius of the solenoid should be very small."))

q(50, "Units and Measurement",
  p("A physical quantity Q is related to four observables a, b, c, d as follows:",
    r"\[Q = \frac{ab^4}{cd}\]",
    r"where, a = (60 ± 3) Pa; b = (20 ± 0.1) m; c = (40 ± 0.2) Nsm<sup>−2</sup> and d = (50 ± 0.1) m, then percentage error in Q is \(\frac{x}{1000}\), where x = ______."),
  [], {"value": 77, "tolerance": 0},
  p(r"\(\frac{da}{a} = \frac{3}{60} \times 100\% = 5\%\)",
    r"\(\frac{db}{b} = \frac{0.1}{20} \times 100\% = 0.5\%\)",
    r"\(\frac{dc}{c} = \frac{0.2}{40} \times 100\% = 0.5\%\)",
    r"\(\frac{d(d)}{d} = \frac{0.1}{50} \times 100\% = 0.2\%\)",
    r"\(Q = \frac{ab^4}{cd} \Rightarrow \left(\frac{\Delta Q}{Q}\right)_{max} = \frac{\Delta a}{a} + 4\frac{\Delta b}{b} + \frac{\Delta c}{c} + \frac{\Delta d}{d}\)",
    r"= 5% + 4(0.5%) + 0.5% + 0.2%",
    r"\(= 7.7\% = \frac{x}{1000} \Rightarrow x = 7700\)",
    "Answer should be 7700 rather than 77."),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 7700)",
  note="Own working: percentage error = 5 + 2 + 0.5 + 0.2 = 7.7%, so x/1000 = 7.7 gives x = 7700; NTA's 77 matches only the fractional error 0.077 = x/1000.")

paper.save()
