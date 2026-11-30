"""13 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-13-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Work, Energy and Power",
  p(r"The ratio of powers of two motors is \(\frac{3\sqrt{x}}{\sqrt{x}+1}\), that are capable of raising 300 kg water in 5 minutes and 50 kg water in 2 minutes respectively from a well of 100 m deep. The value of x will be"),
  opts("4", "2", "16", "2.4"),
  ["C"],
  p(r"\(P = \frac{\text{Work}}{\text{Time (in sec)}}\)",
    r"\(\frac{P_1}{P_2} = \frac{\frac{300 \times 10 \times 100}{5 \times 60}}{\frac{50 \times 10 \times 100}{2 \times 60}} = \frac{80}{25} = \frac{12}{5} = \frac{3\sqrt{16}}{\sqrt{16}+1}\)",
    r"\(x = 16\)"))

q(32, "Ray Optics and Optical Instruments",
  p(r"A vessel of depth 'd' is half filled with oil of refractive index \(n_1\) and the other half is filled with water of refractive index \(n_2\). The apparent depth of this vessel when viewed from above will be-"),
  opts(r"\(\frac{d(n_1 + n_2)}{2n_1 n_2}\)", r"\(\frac{d n_1 n_2}{2(n_1 + n_2)}\)", r"\(\frac{2d(n_1 + n_2)}{n_1 n_2}\)", r"\(\frac{d n_1 n_2}{(n_1 + n_2)}\)"),
  ["A"],
  p(img(32, 2, (165, 920, 520, 1104), "vessel of depth d with the lower half d/2 holding liquid n1 and the upper half d/2 holding liquid n2; the object at the bottom has first image I1 and then I2 at the interface, and a ray from it bends away from the normal at the top surface, with the final image I below the top point A"),
    r"\(AI_1 = \frac{d/2}{n_1} + \frac{d/2}{n_2} = \frac{d}{2}\left(\frac{1}{n_1} + \frac{1}{n_2}\right)\)"))

q(33, "Electromagnetic Waves",
  p(r"Which of the following Maxwell's equation is valid for time varying conditions but not valid for static condition :"),
  opts(r"\(\oint \vec{B} \cdot \vec{d\ell} = -\frac{\partial \phi_B}{\partial t}\)", r"\(\oint \vec{E} \cdot \vec{d\ell} = -\frac{\partial \phi_B}{\partial t}\)",
       r"\(\oint \vec{E} \cdot \vec{dI} = 0\)", r"\(\oint \vec{D} \cdot \vec{dA} = Q\)"),
  ["B"],
  p(r"It is theoretical based on Ampere's circuit law."))

at(3)

q(34, "Mechanical Properties of Fluids",
  p(img(34, 3, (170, 140, 520, 285), "a liquid flowing steadily through a horizontal tube that narrows from a wide left end to a thin right end, with points A in the wide part and B in the narrow part, both on the axis"),
    r"The figure shows a liquid of given density flowing steadily in horizontal tube of varying cross-section. Cross sectional areas at A is 1.5 cm<sup>2</sup>, and B is 25 mm<sup>2</sup>, if the speed of liquid at B is 60 cm/s then (\(P_A - P_B\)) is:",
    r"(Given \(P_A\) and \(P_B\) are liquid pressures at A and B points, density \(\rho = 1000\) kg m<sup>&minus;3</sup>)",
    "A and B are on the axis of tube"),
  opts("175 Pa", "135 Pa", "27 Pa", "36 Pa"),
  ["A"],
  p("We have Bernoulli's equation",
    r"\(P + \frac{1}{2}\rho v^2 + \rho g h = \text{constant}\)",
    r"\(P_A - P_B = \frac{\rho}{2}\left(v_B^2 - v_A^2\right)\) .....(1)",
    r"We have \(A_A v_A = A_B v_B\)",
    r"\(v_A = \frac{A_B v_B}{A_A} = \frac{(25\ \text{mm}^2)(60\ \text{cm/s})}{1.5\ \text{cm}^2} = \frac{(25\ \text{mm}^2)(60\ \text{cm/s})}{(150)\ \text{mm}^2} = \frac{60\ \text{cm/s}}{6} = 10\ \text{cm/s} = \frac{10}{100}\ \text{m/s} = \frac{1}{10}\ \text{m/s}\)",
    r"\(v_B = 60\ \text{cm/s} = \frac{60}{100}\ \text{m/s} = \frac{6}{10}\ \text{m/s}\)",
    "putting in equation (1)",
    r"\(P_A - P_B = \left(\frac{1000}{2}\right)\left(\frac{36}{100} - \frac{1}{100}\right) = \frac{1000}{2} \times \frac{35}{100} = 175\) Pa"))

q(35, "Work, Energy and Power",
  p(r"Two bodies are having kinetic energies in the ratio 16 : 9. If they are same linear momentum, the ratio of their masses respectively is :"),
  opts("16 : 9", "4 : 3", "3 : 4", "9 : 16"),
  ["D"],
  p(r"\(k = \frac{p^2}{2m}\)",
    r"\(\frac{k_2}{k_1} = \frac{m_1}{m_2}\)",
    r"\(\frac{9}{16} = \frac{m_1}{m_2} \Rightarrow \frac{m_1}{m_2} = \frac{9}{16}\)"))

at(4)

q(36, "Electromagnetic Waves",
  p("The source of time varying magnetic field may be",
    "(A) a permanent magnet",
    "(B) an electric field changing linearly with time",
    "(C) direct current",
    "(D) a decelerating charge particle",
    "(E) an antenna fed with a digital signal",
    "Choose the correct answer from the options given below:"),
  opts("(A) only", "(B) and (D) only", "(D) only", "(C) and (E) only"),
  ["C"],
  p("A decelerating charge has variable velocity (i.e. time varying velocity) hence its magnetic field is also dependent on time."))

q(37, "Dual Nature of Radiation and Matter",
  p(r"The difference between threshold wavelengths for two metal surfaces A and B having work function \(\phi_A = 9\) eV and \(\phi_B = 4.5\) eV in nm is: {Given, hc = 1242 eV nm}"),
  opts("540", "276", "264", "138"),
  ["D"],
  p(r"\(\phi = \frac{hc}{\lambda_{th}}\)",
    r"\(\Rightarrow \lambda_{th} = \frac{hc}{\phi}\)",
    r"So difference of \(\lambda_{th}\) is",
    r"\(= \frac{1242}{4.5} - \frac{1242}{9} = 1242\left[\frac{1}{4.5} - \frac{1}{9}\right]\)",
    r"\(= 1242\left[\frac{2}{9} - \frac{1}{9}\right] = \frac{1242}{9} = 138\)"))

at(5)

q(38, "Gravitation",
  p(r"A planet having mass 9 \(M_e\) and radius 4\(R_e\) where \(M_e\) and \(R_e\) are mass and radius of earth respectively, has escape velocity in km/s given by: (Given escape velocity on earth \(V_e = 11.2 \times 10^3\) m/s)"),
  opts("16.8", "33.6", "11.2", "67.2"),
  ["A"],
  p(r"\(v_e = \sqrt{\frac{2GM}{R}}\)",
    r"\(v'_e = \sqrt{\frac{2G \times 9M}{4R}} = \frac{3}{2} v_e\)"))

q(39, "Units and Measurement",
  p(r"A body of mass (5 \(\pm\) 0.5) kg is moving with a velocity of (20 \(\pm\) 0.4) m/s. Its kinetic energy will be"),
  opts(r"(1000 \(\pm\) 0.14) J", r"(500 \(\pm\) 140) J", r"(1000 \(\pm\) 140) J", r"(500 \(\pm\) 0.14) J"),
  ["C"],
  p(r"\(K = \frac{1}{2}mv^2 = \frac{1}{2}(5)(20)^2 = 1000\)",
    r"again \(K = \frac{1}{2}mv^2\)",
    r"\(\frac{dK}{K} = \frac{dm}{m} + \frac{2dv}{v}\)",
    r"\(= \frac{0.5}{5} + \frac{2(0.4)}{20} = \frac{1}{10} + \frac{4}{100} = \frac{14}{100}\)",
    r"\(dK = K\left(\frac{14}{100}\right) = (1000)\left(\frac{14}{100}\right) = 140\)"))

q(40, "System of Particles and Rotational Motion",
  p(r"A disc is rolling without slipping on a surface. The radius of the disc is R. At t = 0, the top most point on the disc is A as shown in figure. When the disc completes half of its rotation, the displacement of point A from its initial position is",
    img(40, 5, (400, 1085, 810, 1275), "a disc of radius R on a horizontal surface with point A at its top, a curved arrow showing it rotating anticlockwise, and a radius R drawn horizontally from the centre")),
  opts(r"\(R\sqrt{(\pi^2 + 1)}\)", r"\(R\sqrt{(\pi^2 + 4)}\)", r"\(2R\sqrt{(1 + 4\pi^2)}\)", "2R"),
  ["B"],
  p(img(40, 6, (165, 150, 570, 345), "the disc at its start with A at the top, height 2R, and after half a rotation with A on the ground; the centre has moved a distance πR along the surface and the straight line from the initial to the final position of A has length the square root of (2R) squared plus (πR) squared"),
    r"Displacement = \(R\sqrt{\pi^2 + 4}\)"))

at(6)

q(41, "Motion in a Straight Line",
  p(r"Two trains 'A' and 'B' of length '\(\ell\)' and '4\(\ell\)' are travelling into a tunnel of length 'L' in parallel tracks from opposite directions with velocities 108 km/h and 72 km/h, respectively. If train 'A' takes 35s less time than train 'B' to cross the tunnel then, length 'L' of tunnel is : (Given \(L = 60\ \ell\))"),
  opts("1800 m", "900 m", "2700 m", "1200 m"),
  ["A"],
  p("According to question",
    r"\(\frac{64\ell}{20} - \frac{61\ell}{30} = 35\)",
    r"\(\Rightarrow \ell = 30\) m",
    r"So, \(L = 60\ell = 60 \times 30 = 1800\) m"))

q(42, "Mechanical Properties of Solids",
  p(r"Under isothermal condition, the pressure of a gas is given by \(P = aV^{-3}\), where a is a constant and V is the volume of the gas. The bulk modulus at constant temperature is equal to"),
  opts(r"\(\frac{P}{2}\)", "2P", "3P", "P"),
  ["C"],
  p(r"\(PV^3 = \text{Constant} \Rightarrow \frac{dP}{P} + 3\frac{dV}{V} = 0 \Rightarrow \frac{dP}{dV} = -3\frac{P}{V}\)",
    r"\(B = -V\frac{dP}{dV} = -(V)\left(-3\frac{P}{V}\right)\)",
    r"\(B = 3P\)"))

at(7)

q(43, "Electromagnetic Waves",
  "<table><tr><th colspan=\"2\">List&ndash;I<br>(Layer of atmosphere)</th><th colspan=\"2\">List&ndash;II<br>(Approximate height over earth's surface)</th></tr>"
  "<tr><td>(A)</td><td>F<sub>1</sub> &ndash; Layer</td><td>(I)</td><td>10 km</td></tr>"
  "<tr><td>(B)</td><td>D&ndash;Layer</td><td>(II)</td><td>170 &ndash; 190 km</td></tr>"
  "<tr><td>(C)</td><td>Troposphere</td><td>(III)</td><td>100 km</td></tr>"
  "<tr><td>(D)</td><td>E &ndash; Layer</td><td>(IV)</td><td>65 &ndash; 75 km</td></tr></table>"
  + p("Choose the correct answer from the options given below :"),
  opts("A&ndash;III, B&ndash;IV, C&ndash;I, D&ndash;II", "A&ndash;II, B&ndash;IV, C&ndash;III, D&ndash;I",
       "A&ndash;II, B&ndash;I, C&ndash;IV, D&ndash;III", "A&ndash;II, B&ndash;IV, C&ndash;I, D&ndash;III"),
  ["D"],
  p("Purely theoretical direct theory based"))

q(44, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the following circuit and given inputs A and B, choose the correct option for output 'Y'",
    img(44, 7, (210, 585, 1000, 770), "left: input A goes into an OR gate with a bubble (NOR) and input B into an OR gate, and both outputs feed a NAND gate with output Y; right: time graphs of inputs A and B against t1 to t6, each switching between 0 and 1")),
  opts(img(44, 7, (199, 785, 720, 925), "graph of Y against t1 to t6: Y is 0, rises to 1 at t1, falls back to 0 at t2 and stays 0"),
       img(44, 7, (199, 935, 670, 1075), "graph of Y against t1 to t6: Y is 1, falls to 0 at t1, rises back to 1 at t2 and stays 1"),
       img(44, 7, (199, 1085, 690, 1225), "graph of Y against t1 to t6: Y is 0, rises to 1 at t2, stays 1 until t6 and then falls to 0"),
       img(44, 7, (199, 1230, 690, 1375), "graph of Y against t1 to t6: Y is 0, rises to 1 at t1, stays 1 until t6 and then falls to 0")),
  ["B"],
  p(img(44, 8, (170, 200, 790, 840), "the circuit with A through a NOR-type OR gate and B through an OR gate into a NAND gate, giving output (A bar . B) bar = A + B bar, with the input graphs of A and B against t and the resulting output graph A + B bar, which is high, then low while A is low, then high again")))

at(8)

q(45, "Oscillations",
  p("Which graph represents the difference between total energy and potential energy of a particle executing SHM vs it's distance from mean position ?"),
  opts(img(45, 8, (200, 950, 430, 1115), "graph of Energy against x from −A to +A: a downward-opening arch, maximum at x = 0 and falling to zero at both −A and +A", level=215),
       img(45, 8, (630, 950, 860, 1105), "graph of Energy against x from −A to +A: a triangular peak, maximum at x = 0 and falling linearly to zero at both −A and +A", level=215),
       img(45, 8, (195, 1120, 430, 1285), "graph of Energy against x from −A to +A: an upward-opening curve, zero at x = 0 and rising steeply towards −A and +A", level=215),
       img(45, 8, (630, 1120, 860, 1285), "graph of Energy against x: a curve rising from zero at −A to a maximum at x = 0, then dropping and decaying to zero at +A, asymmetric about x = 0", level=215)),
  ["A"],
  p(r"\(TE - P.E = K.E\)",
    r"\(K.E = K = \frac{1}{2}mv^2 = \frac{1}{2}m.\omega^2(A^2 - x^2)\)",
    img(45, 9, (180, 200, 520, 410), "graph of K.E against x: a downward-opening arch with maximum at x = 0 (dashed line) and zero at −A and +A")))

at(9)

q(46, "Kinetic Theory",
  p(r"The rms speed of oxygen molecule in a vessel at particular temperature is \(\left(1 + \frac{5}{x}\right)^{1/2} v\), where v is the average speed of the molecule. The value of x will be : (Take \(\pi = \frac{22}{7}\))"),
  opts("27", "8", "4", "28"),
  ["D"],
  p(r"\(v_{RMS} = \left(1 + \frac{5}{x}\right)^{\frac{1}{2}} v_{av}\)",
    r"\(\sqrt{\frac{3RT}{M}} = \sqrt{\left(1 + \frac{5}{x}\right)}\sqrt{\frac{8RT}{\pi M}}\)",
    r"\(\sqrt{3} = \sqrt{\left(1 + \frac{5}{x}\right)\left(\frac{8}{\pi}\right)}\)",
    r"\(\Rightarrow \frac{5}{x} = \frac{3\pi}{8} - 1 = \frac{3\pi - 8}{8}\)",
    r"\(x = \frac{40}{3\pi - 8} \approx 28\)"))

q(47, "Electric Charges and Fields",
  p(r"Two charges each of magnitude 0.01 C and separated by a distance of 0.4 mm constitute an electric dipole. If the dipole is placed in an uniform electric field \(\vec{E}\) of 10 dyne/C making 30\(^\circ\) angle with \(\vec{E}\), the magnitude of torque acting on dipole is :"),
  opts(r"\(4.0 \times 10^{-10}\) Nm", r"\(1.0 \times 10^{-8}\) Nm", r"\(2.0 \times 10^{-10}\) Nm", r"\(1.5 \times 10^{-9}\) Nm"),
  ["C"],
  p(r"\(\tau = PE\sin\theta\) &nbsp;&nbsp; \(P = 0.01 \times 0.4 \times 10^{-3}\)",
    r"\(= 0.4 \times 10^{-5}\)",
    r"\(\tau = 0.4 \times 10^{-5} \times 10 \times 10^{-5} \times \frac{1}{2}\) &nbsp; \(\Rightarrow \tau = 2 \times 10^{-10}\) N&ndash;m"))

at(10)

q(48, "Current Electricity",
  p(r"Different combination of 3 resistors of equal resistance R are shown in the figures. The increasing order for power dissipation is :",
    img(48, 10, (170, 180, 900, 360), "four arrangements of three equal resistors R carrying current I: (A) two resistors in parallel in series with the third; (B) two resistors in series, in parallel with the third; (C) all three in parallel; (D) all three in series")),
  opts(r"\(P_B \lt P_C \lt P_D \lt P_A\)", r"\(P_A \lt P_B \lt P_C \lt P_D\)", r"\(P_C \lt P_D \lt P_A \lt P_B\)", r"\(P_C \lt P_B \lt P_A \lt P_D\)"),
  ["D"],
  p(r"For fixed value of current \(P \propto R\)",
    "more is equivalent resistance more is the power",
    r"\(R_D \gt R_A \gt R_B \gt R_C\)",
    r"\(P_D \gt P_A \gt P_B \gt P_C\)"))

q(49, "Laws of Motion",
  p("A bullet of 10g leaves the barrel of gun with a velocity of 600 m/s. If the barrel of gun is 50 cm long and mass of gun is 3 kg, then value of impulse supplied to the gun will be :"),
  opts("12 Ns", "6 Ns", "3 Ns", "36 Ns"),
  ["B"],
  p("By momentum conservation",
    r"\(0 = 3(-v) + (0.01)(600 - v)\)",
    r"\(v = 2\) m/s",
    "Impulse supplied to gun = (3 kg) (2 m/s) = 6 Ns"))

q(50, "Nuclei",
  p(r"\(^{238}_{92}\mathrm{A} \rightarrow\ ^{234}_{90}\mathrm{B} + ^{4}_{2}\mathrm{D} + Q\)",
    "In the given nuclear reaction, the approximate amount of energy released will be :",
    r"[Given, mass of \(^{238}_{92}\mathrm{A} = 238.05079 \times 931.5\) MeV/\(c^2\), mass of \(^{234}_{90}\mathrm{B} = 234.04363 \times 931.5\) MeV/\(c^2\), Mass of \(^{4}_{2}\mathrm{D} = 4.00260 \times 931.5\) MeV/\(c^2\)]"),
  opts("3.82 MeV", "2.12 MeV", "4.25 MeV", "5.9 MeV"),
  ["C"],
  p(r"\(\Delta m_{loss} = (238.029) - (234.021 + 4.003)\)",
    r"\(\Delta m_{loss} = 0.005\) amu",
    r"Energy released = \((931 \times \Delta m)\) MeV",
    r"\(= 931 \times 0.005 = 4.65\) MeV"),
  note="The printed working rounds the masses and gets 4.65 MeV, which is not an option. With the masses as given (238.05079 - 234.04363 - 4.00260 = 0.00456 u, times 931.5) the energy is 4.25 MeV, which matches the printed answer (3).")

at(11)

q(51, "Moving Charges and Magnetism",
  p(r"When a resistance of 5\(\Omega\) is shunted with a moving coil galvanometer, it shows a full scale deflection for a current of 250 mA, however when 1050 \(\Omega\) resistance is connected with it in series, it gives full scale deflection for 25 volt. The resistance of galvanometer is :"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(R \rightarrow\) Resistance of galvanometer",
    r"\(r_s \rightarrow\) Resistance of series connected",
    "Full scale deflection is 25 V",
    r"\(i_g(R + r_s) = 25\)",
    r"\(i_g = \frac{25}{R + 1050}\) .....(1)",
    "We also have another relation for current in galvanometer which is",
    r"\(i_g R + i_g r_p = 250 \times 10^{-3} r_p\) &nbsp; {\(r_p\) = shunt resistance}",
    r"\(i_g = \frac{(0.25) r_p}{R + r_p}\) .....(2)",
    "From (1) and (2)",
    r"\(\frac{25}{R + 1050} = \frac{(0.25)(5)}{R + 5}\)",
    r"\(100R + 500 = 5R + 5250\)",
    r"\(95R = 4750\)",
    r"\(R = \frac{4750}{95} = 50\ \Omega\)"))

q(52, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"From the given transfer characteristic of a transistor in CE configuration, the value of power gain of this configuration is \(10^x\), for \(R_B = 10\) k\(\Omega\), and \(R_C = 1\) k\(\Omega\). The value of x is _______",
    img(52, 11, (320, 925, 720, 1150), "graph of I_C in mA (10 to 50) against I_B in microamps (100 to 500): a straight line through the points (100, 10), (200, 20), (300, 30), (400, 40) and (500, 50)")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(V_{gain} = \left(\frac{\Delta i_c}{\Delta i_b}\right)\frac{R_{out}}{R_{in}} = \left(\frac{40 \times 10^{-3}\ \text{A}}{400 \times 10^{-6}\ \text{A}}\right)\frac{R_{out}}{R_{in}} = (100)\frac{R_{out}}{R_{in}}\)",
    r"\(P_{gain} = \left(\frac{\Delta i_c}{\Delta i_b}\right)V_{gain} = \left(\frac{40 \times 10^{-3}}{400 \times 10^{-6}}\right)(100)\frac{R_{out}}{R_{in}}\)",
    r"\((100)(100)\frac{R_{out}}{R_{in}} = \left(10^4\right)\left(\frac{1}{10}\right) = 10^3 \Rightarrow x = 3\) &nbsp; [Note : \(R_{out} = R_C\), \(R_{in} = R_B\)]"))

at(12)

q(53, "Electric Charges and Fields",
  p(r"A thin infinite sheet charge and an infinite line charge of respective charge densities \(+\sigma\) and \(+\lambda\) are placed parallel at 5 m distance from each other. Points 'P' and 'Q' are at \(\frac{3}{\pi}\) m and \(\frac{4}{\pi}\) m perpendicular distances from line charge towards sheet charge, respectively. '\(E_P\)' and '\(E_Q\)' are the magnitudes of resultant electric field intensities at point 'P' and 'Q', respectively. If \(\frac{E_P}{E_Q} = \frac{4}{a}\) for \(|2\sigma| = |\lambda|\), then the value of a is"),
  [],
  {"value": 6, "tolerance": 0},
  None)

q(54, "Atoms",
  p(r"The radius of 2<sup>nd</sup> orbit of He<sup>+</sup> of Bohr's model is \(r_1\) and that of fourth orbit of Be<sup>3+</sup> is represented as \(r_2\). Now the ratio \(\frac{r_2}{r_1}\) is x : 1. The value of x is _____"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"We have \(r = a_0 \frac{n^2}{Z}\)",
    r"\(\frac{r_2}{r_1} = \frac{4^2}{2^2} \times \frac{2}{4} = \frac{4}{2} = 2\)"))

q(55, "Electromagnetic Induction",
  p(r"In the given figure, an inductor and a resistor are connected in series with a battery of emf E volt. \(\frac{E^a}{2b}\) J/s represents the maximum rate at which the energy is stored in the magnetic field (inductor). The numerical value of \(\frac{b}{a}\) will be _____",
    img(55, 12, (435, 1000, 725, 1190), "series circuit of a battery of emf E, an inductor L = 4 H and a resistor R = 25 ohm")),
  [],
  {"value": 25, "tolerance": 0},
  p(img(55, 13, (165, 150, 430, 305), "series circuit of a battery, an inductor and a resistor"),
    r"\(i = i_0(1 - e^{-t/2})\)",
    r"\(\frac{di}{dt} = \frac{i_0}{2}e^{-t/2}\)",
    r"\(P = Li\frac{di}{dt} = Li_0(1 - e^{-t/2})\frac{i_0}{2}e^{-t/2}\) &nbsp; \(\left(\tau = \frac{L}{R}\right)\)",
    r"\(P = i_0^2 R(1 - e^{-t/2})(e^{-t/2})\)",
    "from maxima and minima",
    r"\(P_{max}\) obtained when \(e^{-t/2} = \frac{1}{2}\)",
    r"So, \(P_{max} = i_0^2 R\left(1 - \frac{1}{2}\right)\left(\frac{1}{2}\right) = \frac{i_0^2 R}{4} = \frac{E^2}{4R} = \frac{E^a}{2b}\)",
    r"\(a = 2\)",
    r"\(2b = 4R \Rightarrow b = 2R = 50\)",
    r"\(\frac{b}{a} = \frac{50}{2} = 25\)"),
  note="The printed working uses the time-constant factor loosely (e^(-t/2)); only the factor e^(-t/tau) = 1/2 at the maximum matters, and the result is unaffected. The exponent in the question prints as a (a = 2 in the working).")

at(13)

q(56, "Current Electricity",
  p(r"A potential \(V_0\) is applied across a uniform wire of resistance R. The power dissipation is \(P_1\). The wire is then cut into two equal halves and a potential of \(V_0\) is applied across the length of each half. The total power dissipation across two wires is \(P_2 : P_1\) is \(\sqrt{x} : 1\). The value of x is _______"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"One wire of resistance R across \(V_0\); two halves, each of resistance R/2, each across \(V_0\).",
    r"\(P_1 = \frac{V_0^2}{R}\)",
    r"\(P_2 = \frac{2V_0^2}{R} + \frac{2V_0^2}{R} = \frac{4V_0^2}{R}\)",
    r"\(\frac{P_2}{P_1} = \frac{4}{1} = \frac{\sqrt{16}}{1} = \frac{\sqrt{x}}{1}\)",
    r"\(x = 16\)"))

at(14)

q(57, "Ray Optics and Optical Instruments",
  p(r"A fish rising vertically upward with a uniform velocity of 8 ms<sup>&minus;1</sup>, observes that a bird is diving vertically downward towards the fish with the velocity of 12 ms<sup>&minus;1</sup>. If the refractive index of water is \(\frac{4}{3}\), then the actual velocity of the diving bird to pick the fish, will be __________ms<sup>&minus;1</sup>"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(v = v_{Fish} + \frac{(v_{Bird})\mu_{water}}{\mu_{air}}\)",
    r"\(12 = 8 + (v_{Bird})\frac{4}{3}\)",
    r"\(4 = (v_{Bird})\frac{4}{3}\)",
    r"\(v_{Bird} = 3\) m/s"),
  key='Verified on review (NTA key: 3, Resonance: 3)',
  note='The source drops the refractive index of water from the question (it reads "refractive index of water is, then"); it has been restored as 4/3, the value the printed working uses. With it, 8 + (4/3)v = 12 gives v = 3 m/s.')

q(58, "System of Particles and Rotational Motion",
  p(r"A solid sphere is rolling on a horizontal plane without slipping. If the ratio of angular momentum about axis of rotation of the sphere to the total energy of moving sphere is \(\pi : 22\), then, the value of its angular speed will be _______rad/s."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{\text{Angular momentum}}{\text{Total energy}} = \frac{\text{Angular momentum}}{\text{Total kinetic energy}}\)",
    r"\(\frac{I\omega}{\frac{1}{2}mv^2 + \frac{1}{2}I\omega^2} = \frac{\pi}{22}\)",
    r"\(\frac{\frac{2}{5}mR^2\omega}{\frac{1}{2}\left(m\omega^2R^2 + \frac{2}{5}mR^2\omega^2\right)} = \frac{\pi}{22}\)",
    r"\(\frac{\frac{4}{5}mR^2\omega}{\frac{7}{5}\left(mR^2\omega^2\right)} = \frac{\pi}{22}\)",
    r"\(\frac{4}{7\omega} = \frac{\pi}{22} = \frac{22}{7 \times 22} = \frac{1}{7}\)",
    r"\(\omega = 4\) rad/s."))

at(15)

q(59, "Mechanical Properties of Solids",
  p(r"The elastic potential energy stored in a steel wire of length 20 m stretched through 2 cm is 80 J. The cross sectional area of the wire is _______mm<sup>2</sup>. (Given, \(y = 2.0 \times 10^{11}\) Nm<sup>&minus;2</sup>)"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"P.E. per unit volume in stretched wire = \(\mu\)",
    r"\(= \frac{1}{2}\)(stress)(strain)",
    r"Total P.E. = \(\mu\)(volume)",
    r"\(80\text{ J} = \frac{1}{2}\)(stress)(strain)(volume)",
    r"\(80\text{ J} = \frac{1}{2}(Y)\)(strain)<sup>2</sup> (volume)",
    r"\(80\text{ J} = \frac{1}{2}\left(2 \times 10^{11}\frac{N}{m^2}\right)\left(\frac{\Delta\ell}{\ell}\right)^2 A\ell\)",
    r"\(80\text{ J} = \left(10^{11}\frac{N}{m^2}\right)\frac{(2 \times 10^{-2})^2}{20\text{ m}}A\)",
    r"\(80 = 10^{11} \times \frac{10^{-4}}{5}A\)",
    r"\(A = \frac{400}{10^7}\) m<sup>2</sup>",
    r"\(A = 40 \times 10^{-6}\) m<sup>2</sup>",
    r"\(A = (40)(10^{-6})(10^6)\) mm<sup>2</sup>",
    r"\(A = 40\) mm<sup>2</sup>"))

q(60, "Oscillations",
  p(r"At a given point of time the value of displacement of a simple harmonic oscillator is given as \(y = A\cos(30^\circ)\). If amplitude is 40 cm and kinetic energy at that time is 200 J, the value of force constant is \(1.0 \times 10^x\) Nm<sup>&minus;1</sup>. The value of x is _______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(y = \frac{A\sqrt{3}}{2}\)",
    r"\(A = 0.4\) m",
    r"\(E_K = 200\text{ J} = \frac{1}{2}m\omega^2(A^2 - y^2)\)",
    r"\(400\text{ J} = m\omega^2\left(A^2 - \frac{3A^2}{4}\right)\)",
    r"\(400\text{ J} = m\omega^2\left(\frac{A^2}{4}\right)\)",
    r"\(m\omega^2 = 10^4\)",
    r"\(K = 10^4\)",
    r"\(x = 4\)"))

paper.save()
