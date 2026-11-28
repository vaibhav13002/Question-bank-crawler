"""4 Apr 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Electric Charges and Fields",
  p("A metallic ring is uniformly charged as shown in figure. AC and BD are two mutually perpendicular diameters. Electric field due to arc AB at 'O' is 'E' in magnitude. What would be the magnitude of electric field at 'O' due to arc ABC?",
    img(26, 2, (515, 230, 705, 400), "ring with positive charge, mutually perpendicular diameters AC (vertical) and BD (horizontal) meeting at the centre O")),
  opts(r"\(\sqrt{2}\) E", "E/2", "2E", "Zero"),
  ["A"],
  p(r"\(E = \frac{k\lambda}{R}\sqrt{2}\)",
    r"\(E_{A\&C} = \frac{2k\lambda}{R}\)",
    r"\(= 2\,\frac{E}{\sqrt{2}}\)",
    r"\(= \sqrt{2}\,E\)"))

q(27, "Ray Optics and Optical Instruments",
  p("A finite size object is placed normal to the principal axis at a distance of 30 cm from a convex mirror of focal length 30 cm. A plane mirror is now placed in such a way that the image produced by both the mirrors coincide with each other. The distance between the two mirrors is:"),
  opts("22.5 cm", "7.5 cm", "15 cm", "45 cm"),
  ["B"],
  p(r"\(u = -30,\ x = ?\)",
    r"\(f = +30\)",
    r"\(v = +15\)",
    r"\(30 + x = 15 - x\)",
    img(27, 2, (170, 878, 530, 1030), "object O at 30 cm from convex mirror M1 with image I 15 cm behind it; plane mirror M2 at distance x from O, with image at x behind M2"),
    r"\(2x = 30 + 15\)",
    r"\(x = \frac{45}{2} = 22.5\)",
    r"\(M_1M_2 = 30 - 22.5 = 7.5\)"))

q(28, "Experimental Skills",
  p("For the determination of refractive index of glass slab, a travelling microscope is used whose main scale contains 300 equal divisions equals to 15 cm. The vernier scale attached to the microscope has 25 divisions equals to 24 divisions of main scale. The least count (LC) of the travelling microscope is (in cm):"),
  opts("0.001", "0.002", "0.0005", "0.0025"),
  ["B"],
  p(r"\(15\ \mathrm{cm} = 300 \times MS\)",
    r"\(25\,VS = 24 \times MS\)",
    r"\(LC = ?\)",
    r"\(\Rightarrow MS = \frac{15}{300}\ \mathrm{cm} = \frac{1}{20}\ \mathrm{cm}\)",
    r"\(LC = MS - VS\)",
    r"\(= \frac{1}{20}\left(1 - \frac{24}{25}\right) = \frac{1}{20 \times 25}\ \mathrm{cm}\)",
    r"\(= \frac{1}{500}\ \mathrm{cm}\)",
    r"\(= 0.002\ \mathrm{cm}\)"))

at(3)

q(29, "Atoms",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> The dimensions of Planck's constant and angular momentum are same.",
    "<strong>Statement (II):</strong> In Bohr's model electron revolve around the nucleus only in those orbits for which angular momentum is integral multiple of Planck's constant.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are correct",
       "Statement I is correct but Statement II is incorrect",
       "Both Statement I and Statement II are incorrect",
       "Statement I is incorrect but Statement II is correct"),
  ["B"],
  p(r"\(L = \frac{nh}{2\pi}\)",
    "L = angular momentum"))

q(30, "Wave Optics",
  p("Two polarisers P<sub>1</sub> and P<sub>2</sub> are placed in such a way that the intensity of the transmitted light will be zero. A third polariser P<sub>3</sub> is inserted in between P<sub>1</sub> and P<sub>2</sub>, at particular angle between P<sub>2</sub> and P<sub>3</sub>. The transmitted intensity of the light passing the through all three polarisers is maximum. The angle between the polarisers P<sub>2</sub> and P<sub>3</sub> is:"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{8}\)"),
  ["B"],
  p("T = transmission axis",
    img(30, 3, (170, 1022, 570, 1160), "polarisers P1, P2, P3 in line with transmission axes T1 vertical, T2 at angle theta and the transmission axis of P3 horizontal; intensity after P1 is I0/2"),
    r"\(I_1 = \frac{I_0}{2}\)",
    r"\(I_2 = \frac{I_0}{2}\sin^2\theta\)",
    r"\(I_f = \frac{I_0}{2}\sin^2\theta\cos^2\theta = \frac{I_0}{8}\sin^2 2\theta\)",
    r"\(\theta = 45^\circ\)"))

at(4)

q(31, "Electrostatic Potential and Capacitance",
  p(r"Three parallel plate capacitors C<sub>1</sub>, C<sub>2</sub> and C<sub>3</sub> each of capacitance 5 \(\mu\)F are connected as shown in figure. The effective capacitance between points A and B, when the space between the parallel plates of C<sub>1</sub> capacitor is filled with a dielectric medium having dielectric constant of 4, is:",
    img(31, 4, (485, 186, 700, 318), "C1 and C2 in series between A and B, with C3 connected in parallel with that series pair")),
  opts(r"30 \(\mu\)F", r"7.5 \(\mu\)F", r"9 \(\mu\)F", r"22.5 \(\mu\)F"),
  ["C"],
  p(r"\(C_1 = 5 \times 4 = 20\)",
    r"\(C_2 = 5\)",
    r"\(C_3 = 5\)",
    r"\(C_{eq} = 5 + \frac{20 \times 5}{25}\)",
    r"\(= 9\)"))

q(32, "Mechanical Properties of Solids",
  p(r"A cylindrical rod of length 1 m and radius 4 cm is mounted vertically. It is subjected to a shear force of \(10^5\) N at the top. Considering infinitesimally small displacement in the upper edge, the angular displacement \(\theta\) of the rod axis from its original position would be: (shear moduli, G = \(10^{10}\) N/m<sup>2</sup>)"),
  opts(r"\(\frac{1}{160\pi}\)", r"\(\frac{1}{40\pi}\)", r"\(\frac{1}{4\pi}\)", r"\(\frac{1}{2\pi}\)"),
  ["A"],
  p(r"\(\eta = \frac{F}{\pi r^2 \times \theta}\)",
    r"\(\theta = \frac{F}{\pi r^2 \eta} = \frac{10^5}{\pi \times (4 \times 10^{-2})^2 \times 10^{10}}\)",
    r"\(= \frac{1}{\pi \times 16 \times 10}\)"))

q(33, "Thermodynamics",
  p("Match <strong>List I</strong> with <strong>List - II</strong>.",
    "List - I: (A) Isobaric; (B) Isochoric; (C) Adiabatic; (D) Isothermal",
    r"List - II: (I) \(\Delta Q = \Delta W\); (II) \(\Delta Q = \Delta U\); (III) \(\Delta Q\) = zero; (IV) \(\Delta Q = \Delta U + P\Delta V\)",
    r"\(\Delta Q\) = Heat supplied",
    r"\(\Delta W\) = Work done by the system",
    r"\(\Delta U\) = Change in internal energy",
    "P = Pressure of the system",
    r"\(\Delta V\) = Change in volume of the system",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(II), (B)-(IV), (C)-(III), (D)-(I)",
       "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)",
       "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)"),
  ["B"],
  p(r"(A) P = constant: \(\Delta Q = \Delta U + \Delta W\)",
    r"(B) V = constant: W = 0, \(\Delta Q = \Delta U\)",
    r"(C) \(\Delta Q = 0\)",
    r"(D) T = constant: \(\Delta U = 0 \Rightarrow \Delta Q = \Delta W\)"))

q(34, "Current Electricity",
  p("There are 'n' number of identical electric bulbs, each is designed to draw a power p from the mains supply. They are now joined in series across the mains supply. The total power drawn by the combination is:"),
  opts(r"\(\frac{p}{n}\)", "np", "p", r"\(\frac{p}{n^2}\)"),
  ["A"],
  p(r"\(P = \frac{V^2}{R}\)",
    r"\(R_{eq} = nR\)",
    r"\(P' = \frac{V^2}{nR} = \frac{P}{n}\)"))

at(5)

q(35, "Current Electricity",
  p(r"From the combination of resistors with resistances values \(R_1 = R_2 = R_3 = 5\ \Omega\) and \(R_4 = 10\ \Omega\), which of the following combination is the best circuit of 6\(\Omega\)"),
  opts(img(35, 5, (188, 712, 435, 895), "R1, R2, R3 and R4 all in parallel"),
       img(35, 5, (635, 735, 910, 880), "R1 in the top branch, R2 and R3 in series in the middle branch and R4 in the bottom branch, all in parallel"),
       img(35, 5, (195, 905, 530, 1055), "R1, R2 and R4 in series in parallel with R3"),
       img(35, 5, (630, 895, 945, 1050), "R1 and R2 in series in parallel with R3 and R4 in series")),
  ["D"],
  p(r"\(10 \parallel 15\)",
    r"\(\frac{10 \times 15}{25}\)",
    "In parallel combination equivalent resistance should be less then minimum resistance so option 1, 2 and 3 are wrong"))

at(6)

q(36, "Nuclei",
  p("A radioactive material P first decays into Q and then Q decays to non-radioactive material R. Which of the following figure represents time dependent mass of P, Q and R?"),
  opts(img(36, 6, (215, 160, 425, 320), "mass against time: P decreasing, Q and R both increasing"),
       img(36, 6, (640, 165, 860, 320), "mass against time: P decreasing, Q rising to a peak then falling, R increasing throughout"),
       img(36, 6, (215, 320, 430, 490), "mass against time: P decreasing, R rising to a peak then falling, Q increasing"),
       img(36, 6, (640, 335, 860, 490), "mass against time: P decreasing, Q and R both increasing and levelling off")),
  ["B"],
  p(r"\(P \to Q \to R\)",
    r"at t = 0: \(N_0\), 0, 0",
    "P continuous decreases",
    "R continuously increases",
    "Q first increases and than decreases",
    r"\(m_P \downarrow\)",
    r"\(m_R \uparrow\)"))

q(37, "Motion in a Straight Line",
  p("The displacement x versus time graph is shown below.",
    img(37, 6, (415, 728, 900, 905), "displacement-time graph with points O, A (1 s, -5 m), B (2 s, 0), C (3 s, 5 m), D (5 s, 5 m), E (6 s, 10 m), F (7 s, 0), G (8 s, -5 m), H (9 s, 0)"),
    "(A) The average velocity during 0 to 3 s is 10 m/s",
    "(B) The average velocity during 3 to 5 s is 0 m/s",
    "(C) The instantaneous velocity at t = 2s is 5 m/s",
    "(D) The average velocity during 5 to 7 s and instantaneous velocity at t = 6.5 s are equal",
    "(E) The average velocity from t = 0 to t = 9s is zero",
    "Choose the correct answer from the options given below:"),
  opts("(B), (D), (E) only", "(B), (C), (E) only", "(B), (C), (D) only", "(A), (D), (E) only"),
  ["B"],
  p(r"\(V_{av} = \frac{\Delta r}{\Delta t} = \frac{r_f - r_i}{\Delta t}\)",
    "For option B",
    r"\(V_{av} = \frac{0}{5 - 3} = 0\)",
    "For option A",
    r"\(V_{av} = \frac{5}{3}\)",
    "For option C",
    r"\(v = \tan\theta = \frac{10}{2} = 5\)",
    "For option D",
    r"\(V_{av} = \frac{0 - 5}{7 - 5} = \frac{-5}{2}\)",
    r"\(v = -\frac{10}{1}\)",
    "so not equal",
    "For option E",
    r"\(r_i = r_f \Rightarrow v_{av} = 0\)"))

at(7)

q(38, "Thermal Properties of Matter",
  p(r"Consider a rectangular sheet of solid material of length l = 9 cm and width d = 4 cm. The coefficient of linear expansion is \(\alpha = 3.1 \times 10^{-5}\ \mathrm{K^{-1}}\) at room temperature and one atmospheric pressure. The mass of sheet m = 0.1 kg and the specific heat capacity \(C_v\) = 900 J kg<sup>-1</sup> K<sup>-1</sup>. If the amount of heat supplied to the material is \(8.1 \times 10^2\) J then change in area of the rectangular sheet is:"),
  opts(r"\(2 \times 10^{-6}\ \mathrm{m^2}\)", r"\(6.0 \times 10^{-7}\ \mathrm{m^2}\)", r"\(4.0 \times 10^{-7}\ \mathrm{m^2}\)", r"\(3.0 \times 10^{-7}\ \mathrm{m^2}\)"),
  ["A"],
  p(r"\(\Delta A = ?\)",
    r"\(\Delta A = A \times 2\alpha \times \Delta\theta\)",
    r"\(\Delta Q = ms\,\Delta\theta,\ A = \ell \times w\)",
    r"\(\Delta A = A \times 2\alpha \times \frac{\Delta Q}{ms}\)",
    r"\(= \frac{9 \times 10^{-2} \times 4 \times 10^{-2} \times 2 \times 3.1 \times 10^{-5} \times 8.1 \times 10^{2}}{0.1 \times 900}\)",
    r"\(= \frac{9 \times 4 \times 2 \times 3.1 \times 8.1 \times 10^{-7-2}}{0.1 \times 9}\)",
    r"\(= 8 \times 3.1 \times 8.1 \times 10^{-8}\)",
    r"\(= 2 \times 10^{-6}\ \mathrm{m^2}\)"))

q(39, "System of Particles and Rotational Motion",
  p("A wheel is rolling on a plane surface. The speed of a particle on the highest point of the rim is 8 m/s. The speed of the particle on the rim of the wheel at the same level as the centre of wheel, will be:"),
  opts(r"\(4\sqrt{2}\) m/s", "8 m/s", r"\(8\sqrt{2}\) m/s", "4 m/s"),
  ["A"],
  p(r"\(2v = 8\)",
    r"\(v\sqrt{2} = 4\sqrt{2}\)"))

q(40, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Consider a n-type semiconductor in which \(n_e\) and \(n_h\) are number of electrons and holes, respectively.",
    "(A) Holes are minority carriers",
    "(B) The dopant is a pentavalent atom",
    r"(C) \(n_e n_h \ne n_i^2\)",
    r"(where \(n_i\) is number of electrons or holes in semiconductor when it is intrinsic form)",
    r"(D) \(n_e n_h \ge n_i^2\)",
    "(E) The holes are not generated due to the donors",
    "Choose the correct answer from the options given below:"),
  opts("(A), (B), (E) only", "(A), (C), (D) only", "(A), (C), (E) only", "(A), (B), (C) only"),
  ["A"],
  None)

at(8)

q(41, "Waves",
  p(r"Displacement of a wave is expressed as \(x(t) = 5\cos\left(628t + \frac{\pi}{2}\right)\) m. The wavelength of the wave when its velocity is 300 m/s is: (\(\pi\) = 3.14)"),
  opts("0.5 m", "0.33 m", "5 m", "3 m"),
  ["D"],
  p(r"\(v = 300\)",
    r"\(628 = 2\pi f\)",
    r"\(\lambda = \frac{v}{f}\)",
    r"\(= \frac{300}{100}\)",
    "= 3 m"))

q(42, "Units and Measurement",
  p(r"In an electromagnetic system, a quantity defined as the ratio of electric dipole moment and magnetic dipole moment has dimension of [M<sup>P</sup> L<sup>Q</sup> T<sup>R</sup> A<sup>S</sup>]. The value of P and Q are:"),
  opts("1, -1", "-1, 0", "0, -1", "-1, 1"),
  ["C"],
  p(r"\(p = \) electric dipole moment \(= q \times \ell\)",
    r"\(m = \) magnetic dipole moment \(= iNA\)",
    r"\(A = L^2\)",
    "N = number of turn which have no dimension",
    r"\(\frac{p}{m} = \frac{q \times \ell}{i \times \ell^2}\)",
    r"\(= \frac{i \times T}{i \times \ell}\)",
    r"\(= T L^{-1}\)",
    "P = 0",
    "Q = -1",
    "R = 1"))

q(43, "Gravitation",
  p("An object is kept at rest at a distance of 3R above the earth's surface where R is earth's radius. The minimum speed with which it must be projected so that it does not return to earth is:",
    "(Assume M = mass of earth, G = Universal gravitational constant)"),
  opts(r"\(\sqrt{\frac{GM}{R}}\)", r"\(\sqrt{\frac{GM}{2R}}\)", r"\(\sqrt{\frac{3GM}{R}}\)", r"\(\sqrt{\frac{2GM}{R}}\)"),
  ["B"],
  p(r"\(h = 3R\)",
    r"\(v_e = ?\)",
    r"\(v_e = \sqrt{\frac{2GM}{r}}\)",
    r"\(= \sqrt{\frac{2GM}{4R}}\)",
    r"\(= \sqrt{\frac{GM}{2R}}\)"))

q(44, "Work, Energy and Power",
  p(r"A block of mass 25 kg is pulled along a horizontal surface by a force at an angle 45° with the horizontal. The friction coefficient between the block and the surface is 0.25. The block travels at a uniform velocity. The work done by the applied force during a displacement of 5 m of the block is:"),
  opts("245 J", "970 J", "735 J", "490 J"),
  ["A"],
  p(r"\(m, \mu\)",
    r"\(W = ?\)",
    r"\(x = 5\)",
    img(44, 9, (170, 190, 410, 312), "block pulled by force F at angle theta above the horizontal, friction opposing on the left"),
    r"\(N + F\sin\theta = mg\)",
    r"\(F\cos\theta = \mu N\)",
    r"\(F\cos\theta = \mu(mg - F\sin\theta) \Rightarrow F = \frac{\mu mg}{\cos\theta + \mu\sin\theta}\)",
    r"\(W = F\cos\theta \times x\)",
    r"\(= \frac{\mu mg}{\cos\theta + \mu\sin\theta}\cos\theta \times x\)",
    r"\(= \frac{0.25 \times 25 \times 9.8}{\frac{1}{\sqrt{2}} + 0.25 \times \frac{1}{\sqrt{2}}} \times \frac{1}{\sqrt{2}} \times 5\)",
    r"\(= \frac{245 \times 5}{4 \times 1.25} = 245\)"))

at(9)

q(45, "Kinetic Theory",
  p("There are two vessels filled with an ideal gas where volume of one is double the volume of other. The large vessel contains the gas at 8 kPa at 1000 K while the smaller vessel contains the gas at 7 kPa at 500 K. If the vessels are connected to each other by a thin tube allowing the gas to flow and the temperature of both vessels is maintained at 600 K, at steady state the pressure in the vessels will be (in kPa)."),
  opts("24", "6", "18", "4.4"),
  ["B"],
  p(r"\(v_1 = 2v_2\)",
    r"\(P_1 = 8\) kPa",
    r"\(T_1 = 1000\) K",
    r"\(P_2 = 7\) kPa",
    r"\(T_2 = 500\) K",
    r"\(T = 600\)",
    r"\(P = ?\)",
    r"\(n_1 + n_2 = n_1' + n_2'\)",
    r"\(\frac{p_1v_1}{T_1} + \frac{p_2v_2}{T_2} = \frac{p(v_1 + v_2)}{T}\)",
    r"\(\frac{8 \times 2v_2}{1000} + \frac{7 \times v_2}{500} = \frac{p \times 3v_2}{600}\)",
    r"\(\frac{16 + 14}{1000} = \frac{p \times 3}{600}\)",
    r"\(p = 6\)"))

q(46, "Wave Optics",
  p(r"In a Young's double slit experiment, two slits are located 1.5 mm apart. The distance of screen from slits is 2 m and the wavelength of the source is 400 nm. If the 20 maxima of the double slit pattern are contained within the central maximum of the single slit diffraction pattern, then the width of each slit is x \(\times\) 10<sup>-3</sup> cm, where x-value is________"),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(d = 1.5\) mm",
    r"\(D = 2\) m",
    r"\(\lambda = 400\) nm",
    r"\(y_1 = 20\beta\)",
    r"\(y_2 = W = \frac{2\lambda D}{b}\)",
    r"\(b = ?\)",
    r"\(20 \times \frac{\lambda D}{d} = \frac{2\lambda D}{b}\)",
    r"\(\frac{20}{d} = \frac{2}{b}\)",
    r"\(b = \frac{d}{10} = 0.15\) mm",
    r"\(= 0.015\) cm",
    r"\(= 15 \times 10^{-3}\) cm"))

q(47, "Alternating Current",
  p(r"An inductor of self inductance 1 H is connected in series with a resistor of 100 \(\pi\) ohm and an ac supply of 100 \(\pi\) volt, 50 Hz. Maximum current flowing in the circuit is A__________"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(L = 1\) H",
    r"\(R = 100\pi\)",
    r"\(100\pi\) V, 50 Hz",
    r"\(i_0 = ?\)",
    r"\(X_L = \omega L\)",
    r"\(= 2\pi \times 50 \times 1\)",
    r"\(= 100\pi\)",
    r"\(Z = \sqrt{R^2 + X_L^2}\)",
    r"\(Z = 100\pi\sqrt{2}\)",
    r"\(V_0 = 100\pi\sqrt{2}\)",
    r"\(i_0 = \frac{V_0}{Z}\)",
    "= 1 A"))

q(48, "Moving Charges and Magnetism",
  p(r"A particle of charge 1.6 \(\mu\)C and mass 16 \(\mu\)g is present in a strong magnetic field of 6.28 T. The particle is then fired perpendicular to magnetic field. The time required for the particle to return to original location for the first time is ________s. (\(\pi\) = 3.14)"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(q = 1.6\ \mu\mathrm{C}\)",
    r"\(m = 16\ \mu\mathrm{g}\)",
    r"\(B = 6.28\) T",
    r"\(t = T = ?\)",
    r"\(T = 2\pi\,\frac{m}{qB}\)",
    r"\(= 2\pi \times \frac{16 \times 10^{-9}}{1.6 \times 10^{-6} \times 6.28} = 10^{-2}\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 0, 'actual answer is 0.01 second so nearest integer is zero')",
  note="NTA's answer is 10; Resonance gives 0 (nearest integer to 0.01 s). Own working: T = 2*pi*m/(qB) = 0.01 s, which matches neither as printed in seconds (10 would be milliseconds).")

at(10)

q(49, "System of Particles and Rotational Motion",
  p(r"A solid sphere with uniform density and radius R is rotating initially with constant angular velocity (\(\omega_1\)) about its diameter. After some time during the rotation its starts loosing mass at a uniform rate, with no change in its shape. The angular velocity of the sphere when its radius become R/2 is x\(\omega_1\). The value of x is"),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(\omega_2 = ?\)",
    r"\(\tau = 0\)",
    r"\(L = I\omega = \) constant.",
    r"\(L = \frac{2}{5}mR^2\omega\)",
    r"Constant \(= \frac{2}{5} \times \rho \times \frac{4}{3}\pi R^3 \times R^2\omega\)",
    r"\(\omega \propto \frac{1}{R^5}\)",
    r"\(\frac{\omega_2}{\omega_1} = \left(\frac{R_1}{R_2}\right)^5 = 32\)"))

q(50, "Electromagnetic Waves",
  p(r"If an optical medium possesses a relative permeability of \(\frac{10}{\pi}\) and relative permittivity of \(\frac{1}{0.0885}\), then the velocity of light is greater in vacuum than that in this medium by times.",
    r"(\(\mu_0 = 4\pi \times 10^{-7}\) H/m, \(\epsilon_0 = 8.85 \times 10^{-12}\) F/m, c = \(3 \times 10^8\) m/s)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\mu = \) refractive index",
    r"\(\mu_r = \frac{10}{\pi}\)",
    r"\(\epsilon_r = \frac{1}{0.0885}\)",
    r"\(\mu = \frac{C}{V} = ?\)",
    r"\(\mu = \sqrt{\mu_r\,\epsilon_r}\)",
    r"\(= \sqrt{\frac{10}{\pi} \times \frac{100}{8.85}} = 6\)"))

paper.save()
