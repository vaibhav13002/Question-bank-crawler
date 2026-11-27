"""24 Jan 2026 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 15-26)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-24-s2-phy")
q, img, at = paper.q, paper.img, paper.at

TT = r'<table><tr><th>A</th><th>B</th><th>Y</th></tr>'


def truth(*ys):
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{y}</td></tr>" for (a, b), y in zip([(0, 0), (0, 1), (1, 0), (1, 1)], ys))
    return TT + rows + "</table>"


at(15)

q(26, "Current Electricity",
  p(r"The reading of the ammeter (A) in steady state in the following circuit (assuming negligible internal resistance of the ammeter) is ____ A.",
    img(26, 15, (455, 485, 775, 682), "10 V battery with 1 Ω and 4 Ω resistors along the top, 8 Ω resistors and a 10 μF capacitor between the rails, and an ammeter A in the bottom wire")),
  opts("2", "1", "1/2", "0"),
  ["B"],
  p("In steady state",
    img(26, 15, (185, 765, 675, 915), "the circuit with the capacitor branch removed, reduced to a 10 V battery, 1 Ω and two 8 Ω resistors in parallel"),
    "I = 2 A",
    img(26, 15, (185, 948, 410, 1075), "2 A from the battery splits into 1 A through each 8 Ω resistor; 1 A through the ammeter wire"),
    "Ammeter reading is 1A."))

q(27, "Units and Measurement",
  p(r"In a vernier callipers, 50 vernier scale divisions are equal to 48 main scale divisions. If one main scale division = 0.05 mm, then the least count of the vernier callipers is ____ mm ."),
  opts("0.002", "0.05", "0.02", "0.005"),
  ["A"],
  p(r"\(\text{LC} = 1\text{MSD} - 1\text{VSD} = 1\text{MSD} - \frac{48}{50}\text{MSD}\)",
    r"\(= \frac{2}{50}\text{MSD} = \frac{2}{50} \times .05\text{ mm} = 0.002\text{ mm}\)"))

at(16)

q(28, "Ray Optics and Optical Instruments",
  p(r"Five persons P<sub>1</sub>, P<sub>2</sub>, P<sub>3</sub>, P<sub>4</sub> and P<sub>5</sub> recorded object distance (u) and image distance (v) using same convex lens having power +5 D as (25, 96), (30, 62), (35, 37), (45, 35) and (50, 32) respectively. Identify correct statement"),
  opts("Readings recorded by all persons are correct",
       "Reading recorded by P<sub>3</sub> persons are incorrect",
       "Reading recorded by P<sub>3</sub> and P<sub>2</sub> persons are incorrect",
       "Reading recorded by P<sub>4</sub> and P<sub>5</sub> persons are incorrect"),
  ["B"],
  p(r"P = +5D",
    r"\(\frac{1}{f} = 5 \Rightarrow f = 20\) cm",
    r"\(\Rightarrow\) If object is between f &amp; 2f image will be beyond 2f &amp; magnified.",
    r"\(\Rightarrow\) If object is beyond 2f, image will be between f &amp; 2f &amp; diminished.",
    "Hence reading of P<sub>3</sub> are incorrect."))

q(29, "Current Electricity",
  p(r"A regular hexagon is formed by six wires each of resistance r Ω and the corners are joined to centre by wires of same resistance. If the current enters at one corner and leaves at the opposite corner, the equivalent resistance of the hexagon between the two opposite corners will be"),
  opts(r"\(\frac{4}{5}r\)", r"\(\frac{5}{8}r\)", r"\(\frac{3}{4}r\)", r"\(\frac{3}{5}r\)"),
  ["A"],
  p(img(29, 16, (185, 705, 360, 880), "hexagon with all six corners joined to the centre; opposite corners A and B"),
    img(29, 16, (185, 880, 345, 1060), "by symmetry, the network reduced to two triangles between A and B with sides R and R/2"),
    img(29, 16, (185, 1060, 425, 1262), "further reduced: 2R on one side, R/2 + R/3 + R/2 on the other; R in parallel with R/2 gives R/3"),
    r"\(R_{eq} = \frac{2R \times \frac{4R}{3}}{2R + \frac{4R}{3}} = \frac{8R^2}{10R} = \frac{4}{5}R\)"))

at(17)

q(30, "Laws of Motion",
  p(r"In case of vertical circular motion of a particle by a thread of length r if the tension in the thread is zero at an angle \(30^\circ\) shown in figure, the velocity at the bottom point (A) of the circular path is (g = gravitational acceleration)",
    img(30, 17, (530, 190, 695, 365), "vertical circle of radius r with bottom point A; the thread is slack at a point 30° above the horizontal through the centre")),
  opts(r"\(\sqrt{5gr}\)", r"\(\sqrt{\frac{7}{2}gr}\)", r"\(\sqrt{4gr}\)", r"\(\sqrt{\frac{5}{2}gr}\)"),
  ["B"],
  p(img(30, 17, (185, 485, 415, 650), "particle at A, 60° from the upward vertical; mg resolved into mg cos 60° towards the centre and mg sin 60° along the path"),
    r"\(T + mg\cos 60^\circ = \frac{mV^2}{\ell}\)",
    r"\(T = 0\)",
    r"\(V^2 = \frac{g\ell}{2}\) here V is the speed at point A",
    "M.E.C.",
    r"\(\frac{1}{2}mu^2 = mg\left(\ell + \ell\cos 60^\circ\right) + \frac{1}{2}mV^2\)",
    r"\(u^2 = 3g\ell + \frac{g\ell}{2}\)",
    r"\(u = \sqrt{\frac{7g\ell}{2}}\)"))

q(31, "System of Particles and Rotational Motion",
  p(r"A thin uniform rod (X) of mass M and length L is pivoted at a height (L/3) as shown in the figure. The rod is allowed to fall from a vertical position and lie horizontally on the table. The angular velocity of this rod when it hits the table top, is ____ . (g = gravitational acceleration)",
    img(31, 17, (515, 1120, 700, 1260), "vertical rod X beside the edge of a table, pivoted at the table top with L/3 below and 2L/3 above the pivot")),
  opts(r"\(\sqrt{\frac{3}{2}\frac{g}{L}}\)", r"\(\frac{3}{\sqrt{2}}\sqrt{\frac{g}{L}}\)", r"\(\frac{1}{\sqrt{2}}\sqrt{\frac{g}{L}}\)", r"\(\sqrt{\frac{3g}{L}}\)"),
  ["D"],
  p(r"\(mg\frac{\ell}{6} = \frac{1}{2}I\omega^2\)",
    r"Here \(I = \frac{m\ell^2}{12} + \frac{m\ell^2}{36} = \frac{m\ell^2}{9}\)",
    r"\(mg\frac{\ell}{6} = \frac{m\ell^2}{18}\omega^2 \Rightarrow \omega^2 = \frac{3g}{\ell}\)",
    r"\(\omega = \sqrt{\frac{3g}{\ell}}\)"))

at(18)

q(32, "Moving Charges and Magnetism",
  p(img(32, 18, (185, 322, 455, 450), "coaxial loops P and Q of radius r, each at distance r from the point O between them on the common axis"),
    r"Two identical circular loops P and Q each of radius r are lying in parallel planes such that they have common axis. The current through P and Q are I and 4I respectively in clockwise direction as seen from O. The net magnetic field at O is:"),
  opts(r"\(\frac{3\mu_0 I}{4\sqrt{2}r}\) toward P", r"\(\frac{\mu_0 I}{4\sqrt{2}r}\) toward P", r"\(\frac{\mu_0 I}{4\sqrt{2}r}\) towards Q", r"\(\frac{3\mu_0 I}{4\sqrt{2}r}\) towards Q"),
  ["D"],
  p(r"\(B_{net} = B_1 - B_2\)",
    img(32, 18, (185, 655, 500, 727), "axis from Q to P through O; B2 points towards Q and B1 towards P"),
    r"\(= \frac{4\mu_0 iR^2}{2\left(R^2 + R^2\right)^{3/2}} - \frac{\mu_0 iR^2}{2\left(R^2 + R^2\right)^{3/2}}\)",
    r"\(= \frac{3\mu_0 i}{4\sqrt{2}R}\)"))

q(33, "Dual Nature of Radiation and Matter",
  p(r"When a light of a given wavelength falls on a metallic surface the stopping potential for photoelectrons is 3.2 V. If a second light having wavelength twice of first light is used, the stopping potential drops to 0.7 V. The wavelength of first light is ____ m. ( \(h = 6.63 \times 10^{-34}\) J.s, \(e = 1.6 \times 10^{-19}\) C, \(c = 3 \times 10^{8}\) m/s )"),
  opts(r"\(2.9 \times 10^{-8}\)", r"\(2.2 \times 10^{-8}\)", r"\(3.1 \times 10^{-7}\)", r"\(2.5 \times 10^{-7}\)"),
  ["D"],
  p(r"\(q(3.2) = \frac{hc}{\lambda} - \phi\) ........(1)",
    r"\(q(0.7) = \frac{hc}{2\lambda} - \phi\) ........(2)",
    "Eq. (1) - Eq. (2)",
    r"\(q \cdot (2.5) = \frac{hc}{2\lambda}\)",
    r"\(2.5 = \left(\frac{hc}{e}\right)\left(\frac{1}{2\lambda}\right)\)",
    r"\(2.5 = \frac{12400}{2(\lambda)}\)",
    r"\(\lambda = \frac{12400}{5}\) Å",
    r"\(\lambda = 2480\) Å",
    r"\(\lambda = 2.48 \times 10^{-7}\) m"))

at(19)

q(34, "Waves",
  p(r"The fifth harmonic of a closed organ pipe is found to be in unison with the first harmonic of an open pipe. The ratio of lengths of closed pipe to that of the open pipe is 5/x. The value of x is ____ ."),
  opts("4", "2", "1", "3"),
  ["B"],
  p(r"\(f_{5\,\text{closed}} = f_{1\,\text{open}}\)",
    r"\(\frac{5v}{4L_{closed}} = \frac{v}{2L_{open}}\)",
    r"\(\frac{L_{closed}}{L_{open}} = \frac{5}{2}\)",
    r"\(x = 2\)"))

q(35, "Electrostatic Potential and Capacitance",
  p(r"Three parallel plate capacitors each with area A and separation d are filled with two dielectric (k<sub>1</sub> and k<sub>2</sub>) in the following fashion. Which of the following is true? \(\left(k_1 > k_2\right)\)",
    img(35, 19, (370, 735, 858, 908), "(A) k1 across the top half, k1 | k2 side by side in the bottom half; (B) k2 across the top half, k1 | k2 in the bottom half; (C) k1 | k2 on top and k2 | k1 below; each layer d/2 thick, each column L/2 wide")),
  opts(r"\(C_B > C_C > C_A\)", r"\(C_C > C_B > C_A\)", r"\(C_C > C_A > C_B\)", r"\(C_A > C_C > C_B\)"),
  ["D"],
  p(r"For \(C_A\) :",
    img(35, 19, (185, 1025, 410, 1247), "two branches in parallel between A and B: K1C in series with K1C, and K1C in series with K2C"),
    r"Let \(\frac{\varepsilon_0 A}{d} = C\)",
    r"\(\therefore C_A = \frac{K_1C}{2} + \frac{K_1K_2C}{K_1 + K_2} = K_1C\left[\frac{K_1 + 2K_2}{2\left(K_1 + K_2\right)}\right]\)",
    r"For \(C_B\) :",
    img(35, 20, (185, 140, 440, 362), "two branches in parallel between A and B: K2C in series with K1C, and K2C in series with K2C"),
    r"\(C_B = \frac{K_2C}{2} + \frac{K_1K_2C}{K_1 + K_2} = K_2C\left[\frac{K_1 + 2K_2}{2\left(K_1 + K_2\right)}\right]\)",
    r"For \(C_C\) :",
    img(35, 20, (185, 475, 412, 692), "two branches in parallel between A and B: K1C in series with K2C, and K2C in series with K1C"),
    r"\(C_C = \frac{2K_1K_2C}{\left(K_1 + K_2\right)}\)",
    r"\(C_A > C_C > C_B\)"),
  note="In the working, K₁C/2 + K₁K₂C/(K₁+K₂) simplifies to K₁C(K₁+3K₂)/(2(K₁+K₂)), not (K₁+2K₂) (same for C_B), and the series-parallel split of A and B is an approximation; the exact capacitances give the same order, so the answer is unchanged.")

at(20)

q(36, "Nuclei",
  p(r"The binding energy for the following nuclear reactions are expressed in MeV .",
    r"\({}_{2}\mathrm{He}^{3} + {}_{0}\mathrm{n}^{1} \rightarrow {}_{2}\mathrm{He}^{4} + 20\,\text{MeV}\)",
    r"\({}_{2}\mathrm{He}^{4} + {}_{0}\mathrm{n}^{1} \rightarrow {}_{2}\mathrm{He}^{5} - 0.9\,\text{MeV}\)",
    r"If \(X_3, X_4, X_5\) denote the stability of \({}_{2}\mathrm{He}^{3}, {}_{2}\mathrm{He}^{4}\) and \({}_{2}\mathrm{He}^{5}\), respectively, then the correct order is :"),
  opts(r"\(X_4 > X_5 > X_3\)", r"\(X_4 = X_5 = X_3\)", r"\(X_4 > X_5 \lt X_3\)", r"\(X_4 \lt X_5 \lt X_3\)"),
  ["A"],
  p(r"\(BE_{He^4} - BE_{He^3} = 20\) MeV ...(1)",
    r"\(BE_{He^5} - BE_{He^4} = -0.9\) MeV ...(2)",
    "From eq (1) &amp; (2)",
    r"\(BE_{He^4} > BE_{He^5} > BE_{He^3}\)",
    r"\(X_4 > X_5 > X_3\)"))

q(37, "Mechanical Properties of Fluids",
  p(r"A cubical block of density \(\rho_b = 600\text{ kg/m}^3\) floats in a liquid of density \(\rho_e = 900\text{ kg/m}^3\). If the height of block is \(H = 8.0\) cm then height of the submerged part is ____ cm."),
  opts("7.3", "4.3", "6.3", "5.3"),
  ["D"],
  p(r"\(Mg = F_b\)",
    r"\(dAHg = \rho Ahg\)",
    r"\(600 \times 8\text{ cm} = 900 \times h\)",
    r"\(h = \frac{16}{3}\) cm",
    r"\(h = 5.3\) cm"))

at(21)

q(38, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer of resistance 100Ω shows a full scale deflection for a current of 1 mA. The value of resistance required to convert this galvanometer into an ammeter, showing full scale deflection for a current of 5 mA , is ____ Ω"),
  opts("25", "10", "0.5", "2.5"),
  ["A"],
  p(img(38, 21, (185, 390, 445, 530), "5 mA enters; 1 mA through the 100 Ω galvanometer G and 4 mA through the shunt in parallel"),
    r"\(G = 100\Omega\)",
    r"\(i_g = 1\) mA",
    r"\(i = 5\) mA",
    r"\(r_s = \frac{G}{\left(\frac{i}{i_g} - 1\right)} = \frac{100}{\left(\frac{5}{1} - 1\right)} = 25\Omega\)"))

q(39, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the correct truth table of the given logical circuit.",
    img(39, 21, (435, 790, 785, 915), "A feeds both inputs of an AND gate; A and B feed a NAND gate whose output feeds both inputs of a second AND gate; the two AND outputs feed a final AND gate giving Y")),
  opts(truth(0, 1, 1, 0), truth(1, 0, 1, 0), truth(1, 1, 1, 0), truth(0, 0, 1, 0)),
  ["D"],
  p(img(39, 21, (185, 1105, 482, 1240), "the circuit labelled: the first AND gate outputs A, the NAND gate outputs NOT(A.B), the second AND gate passes NOT(A.B), and the last gate gives Y"),
    r"\(y = A.\overline{A.B}\)",
    r"\(= A.(\overline{A} + \overline{B}) = 0 + A\overline{B}\)",
    truth(0, 0, 1, 0)))

at(22)

q(40, "Laws of Motion",
  p(r"A flexible chain of mass m hangs between two fixed points at the same level. The inclination of the chain with the horizontal at the two points of support is \(30^\circ\). Considering the equilibrium of each half of the chain, the tension of the chain at the lowest point is ____ ."),
  opts(r"\(\frac{\sqrt{3}}{2}mg\)", r"\(\frac{1}{2}mg\)", "mg", r"\(\sqrt{3}mg\)"),
  ["A"],
  p(img(40, 22, (185, 565, 490, 727), "F.B.D of half rope: T at 30° at the support (T sin 30° up, T cos 30° horizontal), T0 horizontal at the lowest point, weight m/2 g"),
    r"\(T\sin 30^\circ = \frac{m}{2}g\)",
    r"\(T\cos 30^\circ = T_0\)",
    r"\(\tan 30^\circ = \frac{mg}{2T_0}\)",
    r"\(T_0 = \frac{\sqrt{3}}{2}mg\)"))

q(41, "Wave Optics",
  p("A point source is kept at the center of a spherically enclosed detector. If the volume of the detector increased by 8 times, the intensity will"),
  opts("increase by 8 times", "increase by 64 times", "decrease by 8 times", "decrease by 4 times"),
  ["D"],
  p(r"\(V \rightarrow 8V \Rightarrow R \rightarrow 2R\)",
    r"\(\Rightarrow A \rightarrow 4A\)",
    r"\(\Rightarrow I \rightarrow \frac{I_0}{4}\)"))

q(42, "Wave Optics",
  p(r"In the Young's double slit experiment the intensity produced by each one of the individual slits is \(I_0\). The distance between two slits is 2 mm . The distance of screen from slits is 10 m . The wavelength of light is 6000Å. The intensity of light on the screen in front of one of the slits is ____ ."),
  opts(r"\(2I_0\)", r"\(I_0\)", r"\(\frac{I_0}{2}\)", r"\(4I_0\)"),
  ["B"],
  p(r"\(d = 2\) mm",
    r"\(D = 10\) m",
    r"\(\lambda = 6000\) Å",
    r"\(y = \frac{d}{2}\) ( in front of one slit )",
    r"\(I = 4I_0\cos^2\left(\frac{2\pi}{\lambda} \cdot \frac{y}{D}d\right)\)",
    r"\(\Rightarrow I = I_0\)"),
  note="The working leaves out the factor 1/2 in the phase: I = 4I₀cos²(φ/2) with φ = (2π/λ)(yd/D) = 2π/3 gives I₀.")

at(23)

q(43, "Thermodynamics",
  p(r"10 mole of an ideal gas is undergoing the process shown in the figure. The heat involved in the process from P<sub>1</sub> to P<sub>2</sub> is \(\alpha\) Joule \(\left(P_1 = 21.7\text{ Pa and } P_2 = 30\text{ Pa}, C_v = 21\text{ J/K.mol}, R = 8.3\text{ J/mol.K}\right)\). The value of \(\alpha\) is ____ .",
    img(43, 23, (440, 530, 782, 770), "P–V cycle: vertical rise from P1 to P2 at V = 1 m³, curve down to V = 5 m³, vertical drop, curve back to P1 at V = 1 m³")),
  opts("24", "15", "21", "28"),
  ["C"],
  p(r"\(\Delta Q = nC_v\Delta T\) (isochoric)",
    r"\(= \frac{C_v}{R} \cdot nR\Delta T = \frac{C_v}{R}\left(P_2 - P_1\right)V\)",
    r"\(= \frac{21}{8.3} \times (30 - 21.7) \times 1 = 21\) J"))

q(44, "Motion in a Straight Line",
  p(r"The velocity (v) - Distance (x) graph is shown in figure. Which graph represents acceleration (a) versus distance (x) variation of this system?",
    img(44, 23, (530, 1100, 697, 1232), "v–x graph: a straight line falling from a positive v-intercept to the x-axis")),
  opts(img(44, 23, (220, 1268, 378, 1397), "a constant and positive"),
       img(44, 23, (437, 1282, 595, 1397), "a straight line with positive slope crossing the x-axis, negative at x = 0"),
       img(44, 23, (650, 1268, 812, 1397), "a straight line with positive slope starting from a positive value"),
       img(44, 23, (850, 1245, 1012, 1397), "a straight line with negative slope, below the x-axis")),
  ["B"],
  p(img(44, 24, (185, 160, 372, 292), "v–x graph: a straight line falling to the x-axis"),
    "Eq. of V vs x from graph",
    r"\(V = C_1 - C_2x\)",
    r"\(a = V\frac{dV}{dx}\)",
    r"\(= \left(C_1 - C_2x\right) \times -C_2\)",
    r"\(a = C_2^2x - C_1C_2\)",
    r"\(\therefore\) graph is straight line +ve slope -ve intercept",
    img(44, 24, (185, 522, 345, 705), "a–x graph: a straight line rising from a negative intercept to the x-axis")))

at(24)

q(45, "Ray Optics and Optical Instruments",
  p(r"Distance between an object and three times magnified real image is 40 cm. The focal length of the mirror used is ____ cm."),
  opts(r"\(-15/2\)", r"\(-10\)", r"\(-20\)", r"\(-15\)"),
  ["D"],
  p(r"\(m = -3 = \frac{v}{u}\)",
    r"\(v = -3u\)",
    r"\(|v| - |u| = 40\)",
    r"\(u = 20\) cm",
    r"\(v = 60\) cm",
    r"\(\therefore \frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{-60} + \frac{1}{-20} = \frac{1}{f}\)",
    r"\(f = -15\) cm"))

q(46, "Kinetic Theory",
  p(r"When 300 J of heat given to an ideal gas with \(C_p = \frac{7}{2}R\) its temperature raises from \(20^\circ\)C to \(50^\circ\)C keeping its volume constant. The mass of the gas is (approximately) ____ g. \(\left(R = 8.314\text{ J/mol.K}\right)\)"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(C_v = C_P - R = \frac{5}{2}R\)",
    r"\(\Delta Q = nC_V\Delta T\)",
    r"\(300 = n \times \frac{5}{2} \times 8.314 \times 30\)",
    r"\(n = 0.48\)",
    r"\(\frac{m}{M} = 0.48\)",
    "We cannot find mass (m) because molar mass (M) not given."),
  status="DROPPED",
  note="Dropped by JEE: the molar mass is not given, so the mass cannot be found (n = 0.48 mol). The answer value 0 is only a placeholder.")

at(25)

q(47, "Electric Charges and Fields",
  p(r"A point charge \(q = 1\mu\text{C}\) is located at a distance 2 cm from one end of a thin insulating wire of length 10 cm having a charge \(Q = 24\mu\text{C}\), distributed uniformly along its length, as shown in figure. Force between q and wire is ____ N. (Use \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^{9}\text{ N.m}^2/\text{C}^2\) )",
    img(47, 25, (445, 475, 782, 545), "a 10 cm charged wire with q = 1 μC on its axis, 2 cm beyond one end")),
  [],
  {"value": 90, "tolerance": 0},
  p(img(47, 25, (185, 575, 505, 642), "element dx of the wire at distance x from the 1 μC charge"),
    r"\(F = \int dF = \int_{2\text{ cm}}^{12\text{ cm}} \frac{kq\lambda\,dx}{x^2} = kq\lambda\left(\frac{1}{2 \times 10^{-2}} - \frac{1}{12 \times 10^{-2}}\right)\)",
    r"\(F = \left(9 \times 10^{9}\right)\left(10^{-6}\right)\left(\frac{24 \times 10^{-6}}{10^{-1}}\right)\left(\frac{5}{12}\right) \times 10^{2}\)",
    r"\(= 9 \times 24 \times \frac{5}{12} = 90\) N"))

q(48, "Current Electricity",
  p(r"In a meter bridge experiment to determine the value of unknown resistance, first the resistances 2Ω and 3Ω are connected in the left and right gaps of the bridge and the null point is obtained at a distance \(\ell\) cm from the left. Now when an unknown resistance xΩ is connected in parallel to 3Ω resistance, the null point is shifted by 10 cm to the right of wire. The value of unknown resistance x is ____ Ω ."),
  [],
  {"value": 6, "tolerance": 0},
  p("In case I",
    r"\(\frac{2}{3} = \frac{\ell}{(100 - \ell)}\) .......(1)",
    r"\(\ell = 40\) cm",
    "In case II",
    r"\(\frac{2}{R} = \frac{\ell + 10}{100 - (\ell + 10)}\)",
    r"Put \(\ell = 40\) cm &amp; solve",
    r"\(R = 2\Omega\)",
    r"\(\therefore \frac{3x}{3 + x} = 2\)",
    r"\(x = 6\Omega\)"))

at(26)

q(49, "System of Particles and Rotational Motion",
  p(r"A uniform solid cylinder of length L and radius R has moment of inertia about its axis equal to \(I_1\). A small co-centric cylinder of length L/2 and radius R/3 carved from this cylinder has moment of inertia about its axis equals to \(I_2\). The ratio \(I_1/I_2\) is ____ ."),
  [],
  {"value": 162, "tolerance": 0},
  p(img(49, 26, (185, 235, 335, 445), "cylinder with a coaxial inner cylinder of radius R/3 and length ℓ/2 marked inside"),
    "Original mass (M)",
    "The removed mass (m)",
    r"\(m = \rho \times \pi\left(\frac{R}{3}\right)^2 \times \frac{L}{2}\)",
    r"\(= \frac{\rho \cdot \pi R^2L}{18} = \frac{M}{18}\)",
    r"\(I' = \frac{1}{2} \cdot \frac{M}{18} \cdot \frac{R^2}{9} = \frac{1}{324}MR^2\)",
    r"\(\frac{I}{I'} = \frac{\frac{1}{2}MR^2}{\frac{1}{324}MR^2} = 162\)"))

q(50, "Mechanical Properties of Fluids",
  p(r"A soap bubble of surface tension 0.04 N/m is blown to a diameter of 7 cm . If \((15000 - x)\mu\text{J}\) of work is done in blowing it further to make its diameter 14 cm, then the value of x is ____ . ( \(\pi = 22/7\) )"),
  [],
  {"value": 11304, "tolerance": 0},
  p(r"\(W = \Delta u\)",
    r"\(= S \times \left(8\pi r_2^2 - 8\pi r_1^2\right)\)",
    r"\(= 0.04 \times 2 \times \frac{22}{7}(147) \times 10^{-4}\)",
    r"\(W = 3696 \times 10^{-6}\) J",
    r"\(3696 = 15000 - x\)",
    r"\(x = 11304\mu\text{J}\)"))

paper.save()
