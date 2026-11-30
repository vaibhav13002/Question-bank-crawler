"""30 Jan 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electrostatic Potential and Capacitance",
  p("The electrostatic potential due to an electric dipole at a distance ‘r’ varies as :"),
  opts(r"\(\frac{1}{r^3}\)", r"\(\frac{1}{r^2}\)", "r", r"\(\frac{1}{r}\)"),
  ["B"],
  p("For dipole",
    r"\(V = \frac{kp}{r^2}\)",
    r"\(\Rightarrow V \propto \frac{1}{r^2}\)"))

q(2, "Dual Nature of Radiation and Matter",
  p("The work function of a substance is 3.0 eV. The longest wavelength of light that can cause the emission of photoelectrons from this substance is approximately;"),
  opts("414 nm", "400 nm", "215 nm", "200 nm"),
  ["A"],
  p(r"\(\lambda_{th} = \frac{hc}{\phi_0} = \frac{1240}{3}\) nm",
    "= 414 nm"))

q(3, "Thermodynamics",
  p(r"Two thermodynamical processes are shown in the figure. The molar heat capacity for process A and B are C<sub>A</sub> and C<sub>B</sub>. The molar heat capacity at constant pressure and constant volume are represented by C<sub>P</sub> and C<sub>V</sub>, respectively. Choose the correct statement.",
    img(3, 1, (505, 952, 712, 1115), "log P versus log V graph: straight line A through O at angle tan^-1 γ and straight line B through O at 45°, both rising")),
  opts(r"\(C_A \gt C_P \gt C_V\)", r"\(C_B = \infty,\ C_A = 0\)", r"\(C_A = 0\) and \(C_B = \infty\)", r"\(C_P \gt C_V \gt C_A = C_B\)"),
  ["A", "B", "C", "D"],
  p(r"Process \(PV^{-x}\) = constant, where x is the slope of the log P - log V line; \(C = C_V + \frac{R}{1 + x}\)",
    r"For A, \(x = \gamma\), \(C_A = C_V + \frac{R}{\gamma + 1}\)",
    r"For B, \(x = 1\), \(C_B = C_V + \frac{R}{2}\)",
    "None of the options are matching."),
  status="BONUS",
  key="Bonus on review (Career Point: no option correct)",
  note="As drawn both lines have positive slope (PV^-γ and PV^-1 = constant), so C_A = C_V + R/(γ+1) and C_B = C_V + R/2 and no option is correct. The intended reading (A adiabatic, C_A = 0; B isothermal, C_B = ∞) is printed twice, as options (2) and (3), so the question is flawed either way.")

at(2)

q(4, "Wave Optics",
  p(r"The diffraction pattern of a light of wavelength 400 nm diffracting from a slit of width 0.2 mm is focused on the focal plane of a convex lens of focal length 100 cm. The width of the 1<sup>st</sup> secondary"),
  opts("0.2 mm", "2 mm", "0.02 mm", "2 cm"),
  ["B"],
  p(r"Angular width \(= \frac{\lambda}{a}\)",
    r"\(\therefore\) Width \(= \frac{\lambda f}{a}\)",
    r"\(= \frac{400 \times 10^{-9} \times 1}{0.2 \times 10^{-3}} = 2\) mm"))

q(5, "Alternating Current",
  p(r"Primary coil of a transformer is connected to 220 V ac. Primary and secondary turns of the transformer are 100 and 10 respectively. Secondary coil of transformer is connected to two series resistances shown in figure. The output voltage (V<sub>0</sub>) is :",
    img(5, 2, (395, 460, 832, 573), "220 V ac source across the primary coil; secondary coil connected to 15 kΩ in series with 7 kΩ, output V0 taken across the 7 kΩ")),
  opts("15 V", "22 V", "44 V", "7 V"),
  ["D"],
  p(r"\(\frac{E_2}{E_1} = \frac{N_2}{N_1}\)",
    r"\(\therefore E_2 = 22\) V",
    r"\(\therefore V_0 = 22 - \left(\frac{15}{22}\right)22 = 7\) V"))

q(6, "Atoms",
  p(r"The ratio of the magnitude of the kinetic energy to the potential energy of an electron in the 5<sup>th</sup> excited state of a hydrogen atom is :"),
  opts("4", "1", r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"\(KE = \frac{1}{2}(-PE)\)",
    r"\(\frac{|KE|}{|PE|} = \frac{1}{2}\)"))

q(7, "System of Particles and Rotational Motion",
  p("A particle of mass m is projected with a velocity ‘u’ making an angle of 30° with the horizontal. The magnitude of angular momentum of the projectile about the point of projection when the particle is at its maximum height h is :"),
  opts("Zero", r"\(\frac{mu^3}{\sqrt{2}g}\)", r"\(\frac{\sqrt{3}}{16}\frac{mu^3}{g}\)", r"\(\frac{\sqrt{3}}{2}\frac{mu^2}{g}\)"),
  ["C"],
  p(r"\(L = (mu\cos\theta)H\)",
    r"\(H = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(L = \frac{mu^3}{2g}\sin^2\theta\cos\theta = \frac{\sqrt{3}}{16}\frac{mu^3}{g}\)"))

at(3)

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A Zener diode of breakdown voltage 10 V is used as a voltage regulator as shown in the figure. The current through the Zener diode is:",
    img(8, 3, (450, 163, 775, 318), "20 V battery in series with a 200 Ω resistor; Zener diode across the load branch of a 500 Ω resistor")),
  opts("30 mA", "20 mA", "50 mA", "0"),
  ["A"],
  p(r"\(i_{500} = \frac{10}{500} = 20\) mA",
    r"\(i_{200} = \frac{10}{200} = 50\) mA",
    r"\(\therefore i_z = 30\) mA"))

q(9, "Units and Measurement",
  p("Match List-I with List-II.",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>(A)</td><td>Coefficient of viscosity</td><td>(I)</td><td>[ML<sup>2</sup>T<sup>–2</sup>]</td></tr>"
    "<tr><td>(B)</td><td>Surface tension</td><td>(II)</td><td>[ML<sup>2</sup>T<sup>–1</sup>]</td></tr>"
    "<tr><td>(C)</td><td>Angular momentum</td><td>(III)</td><td>[ML<sup>–1</sup>T<sup>–1</sup>]</td></tr>"
    "<tr><td>(D)</td><td>Rotational kinetic energy</td><td>(IV)</td><td>[ML<sup>0</sup>T<sup>–2</sup>]</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)",
       "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)"),
  ["B"],
  p(r"\([\eta] = [ML^{-1}T^{-1}]\)",
    r"\([S] = [MT^{-2}]\)",
    r"\([L] = [ML^2T^{-1}]\)",
    r"\([KE] = [ML^2T^{-2}]\)"))

q(10, "Moving Charges and Magnetism",
  p("Two insulated circular loop A and B of radius ‘a’ carrying a current of ‘I’ in the anti clockwise direction as shown in the figure. The magnitude of the magnetic induction at the centre will be:",
    img(10, 3, (530, 1016, 694, 1172), "two mutually perpendicular circular loops A (horizontal) and B (vertical) with common centre O, currents anticlockwise")),
  opts(r"\(\frac{\sqrt{2}\mu_0 I}{a}\)", r"\(\frac{\mu_0 I}{2a}\)", r"\(\frac{\mu_0 I}{\sqrt{2}a}\)", r"\(\frac{2\mu_0 I}{a}\)"),
  ["C"],
  p(r"B<sub>1</sub> & B<sub>2</sub> are perpendicular",
    r"\(\therefore B_{eq} = \frac{\sqrt{2}\mu_0 I}{2a} = \frac{\mu_0 I}{\sqrt{2}a}\)"))

at(4)

q(11, "Alternating Current",
  p(r"A series L.R circuit connected with an ac source E = (25 sin 1000 t) V has a power factor of \(\frac{1}{\sqrt{2}}\). If the source of emf is changed to E = (20 sin 2000 t) V, the new power factor of the circuit will be:"),
  opts(r"\(\frac{1}{\sqrt{7}}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{\sqrt{5}}\)", r"\(\frac{1}{\sqrt{3}}\)"),
  ["C"],
  p("For LR circuit",
    r"\(\cos\phi = \frac{R}{\sqrt{x_L^2 + R^2}} = \frac{1}{\sqrt{2}}\)",
    r"\(R = x_L\)",
    r"When \(\omega' = 2\omega\)",
    r"\(x_L' = 2x_L\)",
    r"\(\therefore \cos\phi' = \frac{R}{\sqrt{4x_L^2 + R^2}} = \frac{1}{\sqrt{5}}\)"))

q(12, "Laws of Motion",
  p(r"A spherical body of mass 100 g is dropped from a height of 10 m from the ground. After hitting the ground, the body rebounds to a height of 5 m. The impulse of force imparted by the ground to the body is given by: (given, g = 9.8 m/s<sup>2</sup>)"),
  opts("43.2 kg ms<sup>–1</sup>", "23.9 kg ms<sup>–1</sup>", "2.39 kg ms<sup>–1</sup>", "4.32 kg ms<sup>–1</sup>"),
  ["C"],
  p(r"\(V_1 = \sqrt{2gh_1}\)",
    r"\(V_2 = \sqrt{2gh_2}\)",
    r"\(\Delta V = (V_1 + V_2)\)",
    r"\(\therefore I = m\Delta V\)",
    r"\(= 0.1 \times \sqrt{2g}\left(\sqrt{h_1} + \sqrt{h_2}\right)\)",
    "= 2.39 kg m/s"))

q(13, "Mechanical Properties of Solids",
  p("Young’s modulus of material of a wire length ‘L’ and cross-sectional area A is Y. If the length of the wire is doubled and cross-sectional area is halved then Young’s modulus will be:"),
  opts("Y", "2Y", r"\(\frac{Y}{4}\)", "4Y"),
  ["A"],
  p("Young's modulus is a property of material, it is independent of dimension."))

q(14, "Work, Energy and Power",
  p(r"A particle is placed at the point A of a frictionless track ABC as shown in figure. It is gently pushed towards right. The speed of the particle when it reaches the point B is: (Take g = 10 m/s<sup>2</sup>)",
    img(14, 4, (445, 1076, 780, 1196), "frictionless track: A at height 1 m, curved bowl down to the ground and up to C at the same level; point B on the descending curve at height 0.5 m")),
  opts(r"\(2\sqrt{10}\) m/s", "10 m/s", r"\(\sqrt{10}\) m/s", "20 m/s"),
  ["C"],
  p("By conservation of mechanical energy",
    r"\(\frac{1}{2}mv^2 = mg(\Delta h)\)",
    r"\(V = \sqrt{20 \times 0.5}\)",
    r"\(= \sqrt{10}\) m/s"))

at(5)

q(15, "Laws of Motion",
  p("All surfaces shown in figure are assumed to be frictionless and all the pulleys and the string are light. The acceleration of the block of mass 2 kg is:",
    img(15, 5, (480, 158, 738, 358), "2 kg block on a 30° incline; string over a pulley at the top of the incline, down around a movable pulley carrying a 4 kg block, and up to the ceiling")),
  opts("g", r"\(\frac{g}{2}\)", r"\(\frac{g}{4}\)", r"\(\frac{g}{3}\)"),
  ["D"],
  p(r"\(4g - 2T = 4\left(\frac{a}{2}\right)\)",
    r"\(\Rightarrow T = (2g - a)\)",
    "Now,",
    r"\(T - 2g\sin 30° = 2a\)",
    r"\(\Rightarrow a = \frac{g}{3}\)"))

q(16, "Kinetic Theory",
  p("At which temperature the r.m.s. velocity of a hydrogen molecule equal to that of an oxygen molecule at 47° C?"),
  opts("80 K", "20 K", "4 K", "–73 K"),
  ["B"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(\therefore \frac{T}{2} = \frac{(273 + 47)}{32}\)",
    r"\(\Rightarrow T = 20\) K"))

q(17, "Gravitation",
  p(r"The gravitational potential at a point above the surface of earth is \(-5.12 \times 10^7\) J/kg and the acceleration due to gravity at that point is 6.4 m/s<sup>2</sup>. Assume that the mean radius of earth to be 6400 km. The height of this point above the earth’s surface is:"),
  opts("540 km", "1200 km", "1600 km", "1000 km"),
  ["C"],
  p(r"\(V = \frac{-GM}{r}\) and \(g = \frac{GM}{r^2}\)",
    r"\(\Rightarrow r = \frac{-V}{g} = \frac{5.12 \times 10^7}{6.4} = 8000\) km",
    r"\(\Rightarrow h = r - 6400 = 1600\) km"))

q(18, "Electromagnetic Waves",
  p(r"The electric field of an electromagnetic wave in free space is represented as \(\vec{E} = E_0\cos(\omega t - kz)\hat{i}\). The corresponding magnetic induction vector will be:"),
  opts(r"\(\vec{B} = E_0C\cos(\omega t + kz)\hat{j}\)", r"\(\vec{B} = E_0C\cos(\omega t - kz)\hat{j}\)",
       r"\(\vec{B} = \frac{E_0}{C}\cos(\omega t - kz)\hat{j}\)", r"\(\vec{B} = \frac{E_0}{C}\cos(\omega t + kz)\hat{j}\)"),
  ["C"],
  p(r"\(\vec{E} \times \vec{B}\) is along + z axis",
    r"and \(B = \frac{E_0}{C}\)",
    r"\(\therefore \vec{B} = \frac{E_0}{C}\cos(\omega t - kz)\hat{j}\)"))

at(6)

q(19, "Current Electricity",
  p(r"An electric toaster has resistance of 60 Ω at room temperature (27°C). The toaster is connected to a 220 V supply. If the current flowing through it reaches 2.75 A, the temperature attained by toaster is around: (if \(\alpha = 2 \times 10^{-4}\)/°C)"),
  opts("1667 °C", "694 °C", "1235 °C", "1694 °C"),
  ["D"],
  p(r"\(R = \frac{V}{I} = \frac{220}{2.75} = 80\ \Omega\)",
    r"and, \(R = R_0(1 + \alpha\Delta T)\)",
    r"\(\Rightarrow 80 = 60(1 + 2 \times 10^{-4}\Delta T)\)",
    r"\(\Rightarrow \Delta T = 1667\)°C",
    r"\(\therefore T = 27 + \Delta T = 1694\)°C"))

q(20, "Current Electricity",
  p("A potential divider circuit is shown in figure. The output voltage V<sub>0</sub> is:",
    img(20, 6, (385, 612, 838, 790), "4 V cell across a chain of 3.3 kΩ and seven 100 Ω resistors in series; V0 taken from a tap after the first two 100 Ω resistors to the right end")),
  opts("2 mV", "0.5 V", "4 V", "12 mV"),
  ["B"],
  p(r"\(V_{out} = \frac{5 \times 100}{4000} \times 4\)",
    "= 0.5 V"))

q(21, "Mechanical Properties of Solids",
  p(r"Each of three blocks P, Q and R shown in figure has a mass of 3 kg. Each of the wires A and B has cross-sectional area 0.005 cm<sup>2</sup> and Young’s modulus \(2 \times 10^{11}\) N m<sup>–2</sup>. Neglecting friction, the longitudinal strain on wire B is _________ \(\times 10^{-4}\) (Take g = 10 m/s<sup>2</sup>)",
    img(21, 6, (528, 1083, 692, 1178), "blocks P and Q on a horizontal table joined by wire A; wire B from Q over a pulley at the edge to hanging block R")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(a = \frac{3g}{9} = \frac{g}{3}\) m/s<sup>2</sup>",
    r"\(T_A = ma = g\)",
    r"\(T_B - T_A = ma\)",
    r"\(T_B = 2g = 20\) N",
    r"\(\left(\frac{\Delta L}{L}\right) = \frac{T_B}{AY} = \frac{20}{0.005 \times 10^{-4} \times 2 \times 10^{11}} = 2 \times 10^{-4}\)"))

at(7)

q(22, "Ray Optics and Optical Instruments",
  p("The distance between object and its two times magnified real image as produced by a convex lens is 45 cm. The focal length of the lens used is _______ cm."),
  [],
  {"value": 10, "tolerance": 0},
  p("m = –2",
    "v = –2u",
    "v – u = 45",
    "u = –15, v = 30",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{f} = \frac{1}{30} - \frac{1}{-15}\)",
    "f = 10 cm"))

q(23, "Electrostatic Potential and Capacitance",
  p(r"A capacitor of capacitance C and potential V has energy E. It is connected to another capacitor of capacitance 2C and potential 2V. Then the loss of energy is \(\frac{x}{3}E\), where x is __________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(V_{eq} = \frac{Q_1 + Q_2}{3C} = \frac{5V}{3}\)",
    r"\(E = \frac{1}{2}CV^2\)",
    r"\(E' = \frac{1}{2} \times 3C \times \frac{25}{9}V^2 = \frac{25}{6}CV^2\)",
    r"\(E_{Loss} = \frac{1}{2}CV^2 + 4CV^2 - \frac{25}{6}CV^2\)",
    r"\(= \frac{1}{3}CV^2\)",
    r"\(\therefore E_{Loss} = \frac{2E}{3}\)"))

q(24, "Waves",
  p("In a closed organ pipe, the frequency of fundamental note is 30 Hz. A certain amount of water is now poured in the organ pipe so that the fundamental frequency is increased to 110 Hz. If the organ pipe has a cross-sectional area of 2 cm<sup>2</sup>, the amount of water poured in the organ tube is ________ g. (Take speed of sound in air is 330 m/s)"),
  [],
  {"value": 400, "tolerance": 0},
  p(r"\(f = \frac{V}{4\ell}\)",
    r"\(\ell_1 = \frac{V}{4f_1} = \frac{11}{4}\) m",
    r"\(\ell_2 = \frac{V}{4f_2} = \frac{3}{4}\) m",
    r"\(\ell_1 - \ell_2 = 2\) m",
    r"\(m = V\rho = 2 \times 2 \times 10^{-4} \times 1000\)",
    "= 0.4 kg"))

at(8)

q(25, "Atoms",
  p("A electron of hydrogen atom on an excited state is having energy E<sub>n</sub> = –0.85 eV. The maximum number of allowed transitions to lower energy level is ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(E_n = \frac{-13.6}{n^2} = -0.85\)",
    "n = 4",
    r"\(\therefore\) No. of transitions \(= \frac{4 \times 3}{2} = 6\)"))

q(26, "System of Particles and Rotational Motion",
  p(img(26, 8, (470, 393, 752, 622), "disc of mass 5 kg and radius 2 m rotating with ω = 10 rad/s about its vertical axis"),
    "Consider a Disc of mass 5 kg, radius 2 m, rotating with angular velocity of 10 rad/s about an axis perpendicular to the plane of rotation. An identical disc is kept gently over the rotating disc along the same axis. The energy dissipated so that both the discs continue to rotate together without slipping is _______ J."),
  [],
  {"value": 250, "tolerance": 0},
  p("By conservation of angular momentum",
    r"\(I\omega = 2I\omega'\)",
    r"\(\omega' = \frac{\omega}{2}\)",
    r"\(E_{loss} = \frac{1}{2}I\omega^2 - \frac{1}{2} \times 2I \times \frac{\omega^2}{4} = \frac{I\omega^2}{4}\)",
    r"\(I = \frac{MR^2}{2} = 10\) kg m<sup>2</sup>",
    r"\(\therefore E_{loss} = \frac{10}{4} \times 100 = 250\) J"))

q(27, "Moving Charges and Magnetism",
  p(r"The horizontal component of earth’s magnetic field at a place is \(3.5 \times 10^{-5}\) T. A very long straight conductor carrying current of \(\sqrt{2}\) A in the direction from South east to North west is placed. The force per unit length experienced by the conductor is _______ \(\times 10^{-6}\) N/m."),
  [],
  {"value": 35, "tolerance": 0},
  p(r"\(F = BI\ell\sin 45°\)",
    r"\(= 3.5 \times 10^{-5} \times \sqrt{2} \times 1 \times \frac{1}{\sqrt{2}}\)",
    r"\(= 35 \times 10^{-6}\) N"))

q(28, "Motion in a Straight Line",
  p(r"The displacement and the increase in the velocity of a moving particle in the time interval of t to (t + 1) s are 125 m and 50 m/s, respectively. The distance travelled by the particle in (t + 2)<sup>th</sup> s is _______m."),
  [],
  {"value": 175, "tolerance": 0},
  p(r"\(S_n = u + a\left(n - \frac{1}{2}\right)\)",
    r"\(S_{t+1} = u + a\left(t + 1 - \frac{1}{2}\right)\)",
    r"a = 50 m/s<sup>2</sup>",
    r"\(125 = u + 50\left(t + \frac{1}{2}\right)\)",
    r"\(S_{t+2} = u + a\left(t + 2 - \frac{1}{2}\right)\)",
    r"\(= u + 50\left(t + \frac{3}{2}\right)\)",
    "= 100 + 75 = 175 m"))

at(9)

q(29, "Current Electricity",
  p(r"Two cells are connected in opposition as shown. Cell E<sub>1</sub> is of 8 V emf and 2 Ω internal resistance ; the cell E<sub>2</sub> is 2 V emf and 4 Ω internal resistance. The terminal potential difference of cell E<sub>2</sub> is __________V.",
    img(29, 9, (490, 575, 728, 730), "cells E1 (between A and B) and E2 (between B and C) in series opposition in a closed loop")),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(i = \frac{E_1 - E_2}{r_1 + r_2} = 1\) A",
    r"\(\therefore V_2 = E_2 + ir_2 = 2 + 4 = 6\) V"))

q(30, "Electromagnetic Induction",
  p(r"A ceiling fan having 3 blades of length 80 cm each is rotating with an angular velocity of 1200 rpm. The magnetic field of earth in that region is 0.5 G and angle of dip is 30°. The emf induced across the blades is \(N\pi \times 10^{-5}\) V. The value of N is ______________."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(B_v = B\sin 30° = \frac{0.5}{2} \times 10^{-4}\) T",
    r"\(E = \frac{(B_v)\omega\ell^2}{2}\)",
    r"\(= \frac{0.5}{4} \times 10^{-4} \times 40\pi \times 0.64 = 32\pi \times 10^{-5}\) V"))

paper.save()
