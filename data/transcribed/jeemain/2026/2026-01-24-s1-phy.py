"""24 Jan 2026 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 15-26)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-24-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(26, "Units and Measurement",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan=2>List-I</th><th colspan=2>List-II</th></tr>"
    r"<tr><td>A.</td><td>Magnetic induction</td><td>I.</td><td>\(\mathrm{MLT^{-2}A^{-2}}\)</td></tr>"
    r"<tr><td>B.</td><td>Magnetic flux</td><td>II.</td><td>\(\mathrm{ML^2T^{-2}A^{-2}}\)</td></tr>"
    r"<tr><td>C.</td><td>Magnetic permeability</td><td>III.</td><td>\(\mathrm{ML^0T^{-2}A^{-1}}\)</td></tr>"
    r"<tr><td>D.</td><td>Self inductance</td><td>IV.</td><td>\(\mathrm{ML^2T^{-2}A^{-1}}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-III, C-I, D-II", "A-III, B-IV, C-II, D-I", "A-I, B-III, C-IV, D-II", "A-III, B-IV, C-I, D-II"),
  ["D"],
  p("Magnetic induction",
    r"\(F = qvB\)",
    r"\([B] = \left[\frac{F}{qV}\right]\)",
    r"\([B] = \left[\mathrm{MT^{-2}A^{-1}}\right]\)",
    r"Magnetic Flux \((\phi)\)",
    r"\(\phi = (B) \cdot (\text{Area})\)",
    r"\([\phi] = \left[\mathrm{ML^2T^{-2}A^{-1}}\right]\)",
    "Magnetic Permeability",
    r"\([\mu] = \left[\mathrm{MLT^{-2}A^{-2}}\right]\)",
    "Self inductance",
    r"Using \(U = \frac{1}{2}LI^2\)",
    r"[Self inductance] \(= \left[\mathrm{ML^2T^{-2}A^{-1}}\right]\)",
    "A - III, B - IV, C - I, D - II"),
  note="Self inductance is ML²T⁻²A⁻², which is List-II (II); the source's working writes A⁻¹ but the match is the same.")

q(27, "Electric Charges and Fields",
  p(r"Three charges +2q, +3q and −4q are situated at (0, −3a), (2a, 0) and (−2a, 0) respectively in the xy plane. The resultant dipole moment about origin is ____"),
  opts(r"\(2qa\left(3\hat{j} - \hat{i}\right)\)", r"\(2qa\left(3\hat{i} - 7\hat{j}\right)\)", r"\(2qa\left(7\hat{i} - 3\hat{j}\right)\)", r"\(2qa\left(3\hat{j} - 7\hat{i}\right)\)"),
  ["C"],
  p(img(27, 16, (185, 128, 452, 338), "−4q at (−2a, 0), +3q at (2a, 0) and +2q at (0, −3a) on the xy axes, origin O"),
    r"\(\vec{p} = q_1\vec{r}_1 + q_2\vec{r}_2 + q_3\vec{r}_3\)",
    r"\(\vec{p} = (2q)(-3a)\hat{j} + (3q)(2a)\hat{i} + (-4q)(-2a)\hat{i}\)",
    r"\(\vec{p} = 2qa\left(7\hat{i} - 3\hat{j}\right)\)"))

at(16)

q(28, "Oscillations",
  p(r"A cylindrical block of mass M and area of cross section A is floating in a liquid of density \(\rho\) and with its axis vertical. When depressed a little and released the block starts oscillating. The period of oscillation is ____ ."),
  opts(r"\(2\pi\sqrt{\frac{M}{\rho Ag}}\)", r"\(\pi\sqrt{\frac{2M}{\rho Ag}}\)", r"\(\pi\sqrt{\frac{\rho A}{Mg}}\)", r"\(2\pi\sqrt{\frac{\rho A}{Mg}}\)"),
  ["A"],
  p(img(28, 16, (185, 725, 437, 895), "cylinder floating upright in a liquid with depth h submerged"),
    "At equilibrium",
    r"\(\rho Ahg = Mg\)",
    "After displacing by x,",
    r"\(Ma = -\rho A(h + x)g + Mg\)",
    r"\(Ma = -\rho Ahg - \rho Axg + Mg\)",
    r"\(Ma = -\rho Axg\)",
    r"\(a = \left(\frac{-\rho Ag}{M}\right)x\)",
    "on comparing with,",
    r"\(a = -\omega^2x\)",
    r"\(\omega = \sqrt{\frac{\rho Ag}{M}}\)",
    r"\(T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{M}{\rho Ag}}\)"))

at(17)

q(29, "Thermodynamics",
  p(r"Density of water at \(4^\circ\)C and \(20^\circ\)C are 1000 kg/m<sup>3</sup> and 998 kg/m<sup>3</sup> respectively. The increase in internal energy of 4 kg water when it is heated from \(4^\circ\)C to \(20^\circ\)C is ____ J.",
    r"(Specific heat capacity of water = 4.2 kJ/kg K and 1 atmospheric pressure \(= 10^5\) Pa )"),
  opts("315826.2", "234699.2", "258700.8", "268799.2"),
  ["D"],
  p(r"\(Q = mS\Delta T = 4 \times 4200 \times 16\) J = 268800 J",
    r"\(W = P\Delta V\)",
    r"\(\Delta V = \left(\frac{m}{\rho_f} - \frac{m}{\rho_i}\right) = 4\left[\frac{1}{998} - \frac{1}{1000}\right]\)",
    r"\(P = 10^5\) Pa.",
    r"\(\therefore W = 10^5 \times 4 \times \left[\frac{1}{998} - \frac{1}{1000}\right] = \frac{8 \times 10^5}{10^3 \times 998} \approx 0.8\) J",
    r"\(\Delta U = Q - W = 268799.2\) J"),
  status="NEEDS_REVIEW",
  note="The source omits the density at 20 °C ('1000 kg/m³ and respectively') and prints the specific heat as '4.2 J/kg'. 998 kg/m³ and 4.2 kJ/kg K are taken from the solution; check against the original question.")

q(30, "Current Electricity",
  p(r"Two resistors of 100Ω each are connected in series with a 9 V battery. A voltmeter of 400Ω resistance is connected to measure the voltage drop across one of the resistors. The voltmeter reading is ____ V."),
  opts("3", "4.5", "4", "2"),
  ["C"],
  p(img(30, 17, (480, 700, 745, 1010), "9 V battery in series with R1 = 100 Ω and R2 = 100 Ω; a 400 Ω voltmeter across R2"),
    "Current in circuit.",
    r"\(I = \frac{E}{R_{eq}}\)",
    r"\(R_{eq} = 100 + \frac{400 \times 100}{400 + 100} = 180\Omega\)",
    r"\(\therefore I = \frac{9}{180} = \frac{1}{20}\) A",
    r"Reading of voltmeter \(= V = I \times 80 = \frac{1}{20} \times 80 = 4\) V"))

q(31, "Ray Optics and Optical Instruments",
  p(r"The exit surface of a prism with refractive index n is coated with a material having refractive index n/2. When this prism is set for minimum angle of deviation it exactly meets the condition of critical angle. The prism angle is"),
  opts(r"\(60^\circ\)", r"\(15^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)"),
  ["A"],
  p(r"\(i = e\) & \(r = A/2\) for minimum deviation",
    img(31, 18, (185, 160, 437, 362), "prism of angle A and refractive index n; ray enters at i, refracts at r inside, r at the second face, emerges at i = e"),
    r"For TIR ; \(r = \theta_C\)",
    img(31, 18, (185, 395, 405, 612), "prism with its exit face coated; ray inside meets the coated face at angle r"),
    r"\(\sin r = \sin\theta_C\)",
    r"\(\sin r = \frac{n/2}{n}\)",
    r"\(\sin r = \frac{1}{2}\)",
    r"\(\sin\frac{A}{2} = \sin 30^\circ\)",
    r"\(\frac{A}{2} = 30^\circ \Rightarrow A = 60^\circ\)"))

at(18)

q(32, "Atoms",
  p(r"Two electrons are moving in orbits of two hydrogen like atoms with speeds \(3 \times 10^5\) m/s and \(2.5 \times 10^5\) m/s respectively. If the radii of these orbits are nearly same then the possible order of energy states are ____ respectively."),
  opts("6 and 5", "9 and 8", "8 and 10", "10 and 12"),
  ["A"],
  p(r"\(V \propto \frac{Z}{n}\)",
    r"\(r \propto \frac{n^2}{Z}\)",
    r"Thus ; \(r \propto \frac{n}{V}\)",
    "Radii are same then",
    r"\(\frac{n_1}{V_1} = \frac{n_2}{V_2}\)",
    r"\(\frac{n_1}{n_2} = \frac{3 \times 10^5}{2.5 \times 10^5} = \frac{6}{5}\)",
    "Possible order is 6 and 5"))

at(19)

q(33, "Ray Optics and Optical Instruments",
  p(r"In a microscope of tube length 10 cm two convex lenses are arranged with focal length of 2 cm and 5 cm. Total magnification obtained with this system for normal adjustment is \((5)^k\). The value of k is ____"),
  opts("2", "5", "3.5", "4"),
  ["A"],
  p(r"\(f_0 = 2\) cm, \(f_e = 5\) cm",
    r"\(\ell = 10\) cm, \(D = 25\) cm",
    r"\(M = \frac{\ell}{f_0} \cdot \frac{D}{f_e} = 25\)"))

q(34, "Alternating Current",
  p(r"For the series LCR circuit connected with 220 V, 50 Hz a.c source as shown in the figure, the power factor is \(\frac{\alpha}{10}\). The value of \(\alpha\) is ____",
    img(34, 19, (185, 458, 515, 632), "220 V, 50 Hz source in series with L (XL = 70 Ω), C (XC = 150 Ω) and R = 60 Ω")),
  opts("4", "10", "6", "8"),
  ["C"],
  p(r"Power factor \(= \frac{R}{Z}\)",
    r"\(Z = \sqrt{R^2 + \left(X_L - X_C\right)^2}\)",
    r"\(= \sqrt{60^2 + (150 - 70)^2} = 100\Omega\)",
    r"\(\therefore\) Power factor \(= \frac{60}{100} = \frac{6}{10}\)",
    r"Then \(\alpha = 6\)"))

q(35, "Electromagnetic Waves",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan=2>List-I</th><th colspan=2>List-II</th></tr>"
    r"<tr><td>A</td><td>Radio-wave</td><td>I</td><td>is produced by Magnetron valve</td></tr>"
    r"<tr><td>B</td><td>Micro-wave</td><td>II</td><td>Due to change in the vibrational modes of atoms</td></tr>"
    r"<tr><td>C</td><td>Infrared-wave</td><td>III</td><td>Due to inner shell electrons moving from higher energy level to lower energy level</td></tr>"
    r"<tr><td>D</td><td>X-ray</td><td>IV</td><td>Due to rapid acceleration of electrons</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-IV, B-III, C-I, D-II", "A-IV, B-I, C-II, D-III", "A-IV, B-II, C-I, D-III"),
  ["C"],
  p(r"Radio wave \(\Rightarrow\) Produced by rapid acceleration of electrons",
    r"Micro wave \(\Rightarrow\) By magnetron valve",
    r"Infrared wave \(\Rightarrow\) Change in vibrational modes",
    r"X ray \(\Rightarrow\) Transition of inner shell electrons from high energy level to low energy level.",
    "A - IV, B - I, C - II, D - III"))

at(20)

q(36, "Mechanical Properties of Solids",
  p(r"A spring of force constant 15 N/m is cut into two pieces. If the ratio of their length is 1 : 3, then the force constant of smaller piece is ____ N/m"),
  opts("15", "20", "60", "45"),
  ["C"],
  p(img(36, 20, (185, 222, 548, 307), "spring of length ℓ cut into pieces of lengths 3ℓ/4 and ℓ/4"),
    r"\(K\ell =\) constant",
    r"\(K\ell = K'\left(\frac{\ell}{4}\right)\)",
    r"\(K' = 4K\)",
    r"\(K' = 60\) N/m"))

q(37, "Current Electricity",
  p(r"Two resistors 2Ω and 3 Ω are connected in the gaps of bridge as shown in figure. The null point is obtained with the contact of jockey at some point on wire XY. When an unknown resistor is connected in parallel with 3 Ω resistor, the null point is shifted by 22.5 cm toward Y. The resistance of unknown resistor is ____ Ω.",
    img(37, 20, (430, 568, 800, 738), "metre bridge: 2 Ω and 3 Ω in the gaps, jockey on the wire XY")),
  opts("3", "2", "4", "1"),
  ["B"],
  p(r"Initially, \(\frac{2}{3} = \frac{x}{100 - x}\)",
    r"\(\Rightarrow x = 40\) cm",
    "Now when 'R' connected in parallel",
    r"\(\frac{2}{\frac{3R}{3 + R}} = \frac{40 + 22.5}{60 - 22.5} = \frac{62.5}{37.5}\)",
    r"\(\therefore R = 2\Omega\)"))

q(38, "Nuclei",
  p("Given below are two statements:",
    r"<b>Statement I :</b> For all elements, greater the mass of the nucleus, greater is the binding energy per nucleon.",
    r"<b>Statement II :</b> For all elements, nuclei with less binding energy per nucleon transforms to nuclei with greater binding energy per nucleon.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["D"],
  p("Theoretical"))

at(21)

q(39, "Thermal Properties of Matter",
  p(r"A brass wire of length 2 m and radius 1 mm at \(27^\circ\)C is held taut between two rigid supports. Initially it was cooled to a temperature of \(-43^\circ\)C creating a tension T in the wire. The temperature to which the wire has to be cooled in order to increase the tension in it to 1.4 T, is ____ \(^\circ\)C"),
  opts("−86", "−71", "−65", "−80"),
  ["B"],
  p(r"\(T = \alpha YA(27 - (-43))\)",
    r"\(1.4T = \alpha YA(27 - \theta)\)",
    "using (ii)/(i)",
    r"\(1.4 = \frac{27 - \theta}{70}\)",
    r"\(27 - \theta = 98 \therefore \theta = -71^\circ\)C"))

q(40, "Electric Charges and Fields",
  p(r"The electrostatic potential in a charged spherical region of radius r varies as \(V = ar^3 + b\), where a and b are constants. The total charge in the sphere of unit radius is \(\alpha \times \pi a\varepsilon_0\). The value of \(\alpha\) is ____ .",
    r"(permittivity of vacuum is \(\varepsilon_0\) )"),
  opts("−12", "−6", "−9", "−8"),
  ["A"],
  p(r"\(V = ar^3 + b\)",
    r"\(E = -\frac{dV}{dr} = -3ar^2\)",
    r"\(\phi_{closed} = \frac{q_{enc}}{\varepsilon_0}\)",
    r"\(q_{enc} = \varepsilon_0 \cdot E \cdot A\)",
    r"\(= \varepsilon_0\left(-3a \cdot (1)^2\right)4\pi(1)^2\)",
    r"\(= -12\pi a\varepsilon_0\)",
    r"\(\therefore \alpha = -12\)"))

q(41, "System of Particles and Rotational Motion",
  p(r"Two masses 400 g and 350 g are suspended from the ends of a light string passing over a heavy pulley of radius 2 cm. When released from rest the heavier mass is observed to fall 81 cm in 9 s. The rotational inertia of the pulley is ____ kg.m<sup>2</sup>. \(\left(g = 9.8 \text{ m/s}^2\right)\)"),
  opts(r"\(9.5 \times 10^{-3}\)", r"\(4.75 \times 10^{-3}\)", r"\(1.86 \times 10^{-2}\)", r"\(8.3 \times 10^{-3}\)"),
  ["A"],
  p(img(41, 21, (185, 1150, 412, 1382), "pulley of radius R = 2 cm with m1 = 400 g (tension T1) and m2 = 350 g (tension T2) hanging on either side"),
    r"\(S = ut + \frac{1}{2}at^2\)",
    r"\(a = \frac{2s}{t^2} = \frac{2 \times 0.81}{81} = 0.02\) m/s<sup>2</sup>",
    r"\(m_1g - T_1 = m_1a\)",
    r"\(T_2 - m_2g = m_2a\)",
    r"\(\left(T_1 - T_2\right)R = I \cdot \frac{a}{R}\)",
    r"\(\therefore a = \frac{\left(m_1 - m_2\right)g}{m_1 + m_2 + \frac{I}{R^2}}\)",
    r"\(0.02 = \frac{(400 - 350)\left(10^{-3}\right)g}{(400 + 350)\left(10^{-3}\right) + \frac{I}{R^2}}\)",
    r"\(\frac{I}{R^2} = \frac{50 \times 10^{-3}g}{0.02} - 750 \times 10^{-3} = 23.75\)",
    r"\(I = 23.75 \times 4 \times 10^{-4} = 9.5 \times 10^{-3}\) kg-m<sup>2</sup>"))

at(22)

q(42, "Wave Optics",
  p(r"An unpolarised light is incident at an interface of two dielectric media having refractive indices of 2 (incident medium) and \(2\sqrt{3}\) (medium) respectively. To satisfy the condition that reflected and refracted rays are perpendicular to each other, the angle of incidence is ____ ."),
  opts(r"\(60^\circ\)", r"\(10^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)"),
  ["A"],
  p("Brewster's law",
    r"\(\tan\theta = \mu_{rel} = \sqrt{3}\)",
    r"\(\theta = 60^\circ\)"))

q(43, "Motion in a Plane",
  p(r"A boy thrown a ball into air at 45° from the horizontal to land it on a roof of a building of height H. If the ball attains maximum height in 2 s and lands on the building in 3 s after launch, then value of H is ____ m. \(\left(g = 10 \text{ m/s}^2\right)\)"),
  opts("20", "10", "25", "15"),
  ["D"],
  p(r"\(T = \frac{2u_y}{g} = 4\)",
    img(43, 22, (185, 1095, 442, 1197), "projectile launched at 45° with speed u, at the top at t = 2 s and landing on the roof of height H at t = 3 s"),
    r"\(\Rightarrow u_y = \frac{40}{2} = 20\) m/s",
    r"\(y = u_y\Delta t - \frac{1}{2}g(\Delta t)^2\)",
    r"\(\Rightarrow H = 20 \times 3 - 5 \times 9\)",
    r"\(= 60 - 45\)",
    r"\(= 15\) m"))

at(23)

q(44, "Electrostatic Potential and Capacitance",
  p(r"There are three co-centric conducting spherical shells A, B and C of radii a, b and c respectively. The potential of the spheres A, B and C respectively, are :"),
  opts(r"\(\frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{a}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{b}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{c}\right)\)",
       r"\(\frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{a}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2}{b} + \frac{q_3}{c}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1}{a} + \frac{q_2}{b} + \frac{q_3}{c}\right)\)",
       r"\(\frac{1}{4\pi\varepsilon_0}\left(\frac{q_1}{a} + \frac{q_2}{b} + \frac{q_3}{c}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2}{b} + \frac{q_3}{c}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{c}\right)\)",
       r"\(\frac{1}{4\pi\varepsilon_0}\left(\frac{q_1}{a} + \frac{q_2}{b} + \frac{q_3}{c}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{b}\right), \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{c}\right)\)"),
  ["C"],
  p(img(44, 23, (495, 480, 732, 692), "concentric shells A, B, C of radii a, b, c carrying charges q1, q2, q3"),
    r"\(V_A = \frac{Kq_1}{a} + \frac{Kq_2}{b} + \frac{Kq_3}{c} = \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1}{a} + \frac{q_2}{b} + \frac{q_3}{c}\right)\)",
    r"\(V_B = \frac{Kq_1}{b} + \frac{Kq_2}{b} + \frac{Kq_3}{c} = \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2}{b} + \frac{q_3}{c}\right)\)",
    r"\(V_C = \frac{Kq_1}{c} + \frac{Kq_2}{c} + \frac{Kq_3}{c} = \frac{1}{4\pi\varepsilon_0}\left(\frac{q_1 + q_2 + q_3}{c}\right)\)"),
  note="The question as printed does not say that the shells A, B and C carry charges q1, q2 and q3; only the options and the solution's figure use them.")

q(45, "Gravitation",
  p(r"Three masses 200 kg, 300 kg and 400 kg are placed at the vertices of an equilateral triangle with sides 20 m. They are rearranged on the vertices of a bigger triangle of side 25 m and with the same centre. The work done in this process ____ J. (Gravitational constant \(G = 6.7 \times 10^{-11}\) Nm<sup>2</sup>/kg<sup>2</sup>)"),
  opts(r"\(9.86 \times 10^{-6}\)", r"\(2.85 \times 10^{-7}\)", r"\(1.74 \times 10^{-7}\)", r"\(4.77 \times 10^{-7}\)"),
  ["C"],
  p(img(45, 23, (185, 1120, 668, 1342), "masses m1, m2, m3 on an equilateral triangle of side 20 m, then on one of side 25 m"),
    "Work done by external agent :",
    r"\(W_{ext} = \Delta U\)",
    r"\(U_i = -\frac{Gm_1m_2}{r_i} - \frac{Gm_2m_3}{r_i} - \frac{Gm_1m_3}{r_i}\); \(r_i = 20\) m",
    r"\(U_f = -\frac{Gm_1m_2}{r_f} - \frac{Gm_2m_3}{r_f} - \frac{Gm_1m_3}{r_f}\); \(r_f = 25\) m",
    r"\(U_i = \frac{-6.67 \times 10^{-11}}{20}[200 \times 300 + 300 \times 400 + 200 \times 400]\)",
    r"\(= \frac{-6.67 \times 10^{-11}}{20} \times 26 \times 10^4 = -86.71 \times 10^{-8}\) J",
    r"\(U_f = \frac{-6.67 \times 10^{-11}}{25}[200 \times 300 + 300 \times 400 + 200 \times 400]\)",
    r"\(= \frac{-6.67 \times 10^{-11}}{25} \times 26 \times 10^4 = -693.68 \times 10^{-9}\)",
    r"\(= -69.36 \times 10^{-8}\) J",
    r"\(\Delta U = U_f - U_i = 1.74 \times 10^{-7}\) J"))

at(24)

q(46, "Magnetism and Matter",
  p(r"A short bar magnet placed with its axis at 30° with an external field of 800 Gauss, experiences a torque of 0.016 N.m. The work done in moving it from most stable to most unstable position is \(\alpha \times 10^{-3}\) J. The value of \(\alpha\) is ____ ."),
  [],
  {"value": 64, "tolerance": 0},
  p(r"\(\tau = \mu B\sin\theta \Rightarrow 0.016 = \mu \times B \times \frac{1}{2}\)",
    r"\(\Rightarrow \mu = \frac{0.032}{B}\)",
    r"\(W_{ext} = U_f - U_i = \mu B - (-\mu B) = 2\mu B\)",
    r"\(= 2 \times \frac{0.032}{B} \times B\)",
    r"\(= 0.064\) J"))

q(47, "Kinetic Theory",
  p(r"A gas of certain mass filled in a closed cylinder at a pressure of 3.23 kPa has temperature 50°C. The gas is now heated to double its temperature. The modified pressure is ____ Pa."),
  [],
  {"value": 3730, "tolerance": 0},
  p(r"<b>As per NTA</b>",
    r"\(V =\) constant",
    r"so \(P \propto T\)",
    r"\(T_i = 50^\circ\)C = 323 K",
    r"\(T_f = 100^\circ\)C = 373 K",
    r"\(\Rightarrow \frac{P_f}{P_i} = \frac{T_f}{T_i}\)",
    r"\(\Rightarrow \frac{P_f}{3.23\text{ kPa}} = \frac{373}{323}\)",
    r"\(\Rightarrow P_f = 3730\) Pa"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point",
  note="Career Point gives 3730 Pa 'as per NTA', reading 'double its temperature' as 50 °C → 100 °C. Doubling the absolute temperature (323 K → 646 K) would give 6460 Pa.")

at(25)

q(48, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A voltage regulating circuit consisting of Zener diode, having break-down voltage of 10 V and maximum power dissipation of 0.4 W, is operated at 15 V. The approximate value of protective resistance in this circuit is ____ Ω."),
  [],
  {"value": 125, "tolerance": 0},
  p(img(48, 25, (185, 272, 507, 457), "15 V source, series resistor R and a Zener diode (Vz = 10 V) carrying current i"),
    r"\(P_D = 0.4\) W \(= 10i\)",
    r"\(i = 0.04\) A",
    r"\(R = \frac{15 - 10}{0.04} = \frac{5}{0.04} = 125\Omega\)"))

q(49, "Laws of Motion",
  p(r"In the given figure the blocks A, B and C weigh 4 kg, 6 kg and 8 kg respectively. The co-efficient of sliding friction between any two surfaces is 0.5. The force \(\vec{F}\) required to slide the block C with constant speed is ____ N. (Used \(g = 10\) m/s<sup>2</sup> )",
    img(49, 25, (500, 705, 722, 837), "A on B on C on the floor; B and C joined by a string over a pulley fixed to the wall; F pulls C to the left")),
  [],
  {"value": 210, "tolerance": 0},
  p(r"For 8 kg to move with constant velocity \(F_{net} = 0\).",
    img(49, 25, (185, 935, 527, 1052), "friction forces: 20 N between A and B, 50 N between B and C, 90 N between C and the floor"),
    r"\(\therefore F = 90 + T + 50\) (for 8kg block)",
    r"\(T = 20 + 50\) (for 6kg block)",
    r"\(\therefore F = 210\) N."))

q(50, "Mechanical Properties of Fluids",
  p(r"Sixty four rain drops of radius 1 mm each falling down with a terminal velocity of 10 cm/s coalesce to form a bigger drop. The terminal velocity of bigger drop is ____ cm/s."),
  [],
  {"value": 160, "tolerance": 0},
  p(r"\(V_T = \frac{2r^2g}{9\eta}[\sigma - \rho]\)",
    r"\(V_T \propto r^2\)",
    img(50, 26, (185, 105, 447, 240), "small drops of radius R1 combining into one big drop of radius R2"),
    "64 drop",
    r"\(64\left(\frac{4}{3}\pi R_1^3\right) = \frac{4}{3}\pi R_2^3\)",
    r"\(R_2 = 4R_1\)",
    r"\(\frac{\left(V_T\right)_1}{\left(V_T\right)_2} = \left(\frac{R_1}{R_2}\right)^2 = \left(\frac{1}{4}\right)^2\)",
    r"\(\frac{10}{\left(V_T\right)_2} = \frac{1}{16}\)",
    r"\(\left(V_T\right)_2 = 160\) cm/sec"))

paper.save()
