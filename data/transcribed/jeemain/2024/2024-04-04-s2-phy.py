"""4 Apr 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Kinetic Theory",
  p(r"The translational degrees of freedom (\(f_t\)) and rotational degrees of freedom (\(f_r\)) of \(\mathrm{CH_4}\) molecule are :"),
  opts(r"\(f_t = 2\) and \(f_r = 2\)", r"\(f_t = 3\) and \(f_r = 3\)", r"\(f_t = 3\) and \(f_r = 2\)", r"\(f_t = 2\) and \(f_r = 3\)"),
  ["B"],
  p(r"Since \(\mathrm{CH_4}\) is polyatomic Non-Linear",
    r"D.O.F of \(\mathrm{CH_4}\)",
    "T. DOF = 3",
    "R DOF = 3"))

q(2, "Motion in a Plane",
  p("A cyclist starts from the point P of a circular ground of radius 2 km and travels along its circumference to the point S. The displacement of a cyclist is :",
    img(2, 1, (440, 735, 690, 970), "circle with centre O and points P (top), Q (right), R (bottom), S (left); arrows show the cyclist going from P through Q and R to S")),
  opts("6 km", r"\(\sqrt{8}\) km", "4 km", "8 km"),
  ["B"],
  p(img(2, 1, (180, 1060, 500, 1330), "circle with S at left and P at top; the displacement is the straight line from S to P, the hypotenuse of a right triangle with both sides R"),
    r"\(\therefore\) Displacement = \(R\sqrt{2} = 2\sqrt{2} = \sqrt{8}\) km"))

at(2)

q(3, "Magnetism and Matter",
  p(r"The magnetic moment of a bar magnet is 0.5 \(\mathrm{Am^2}\). It is suspended in a uniform magnetic field of \(8 \times 10^{-2}\) T. The work done in rotating it from its most stable to most unstable position is :"),
  opts(r"\(16 \times 10^{-2}\) J", r"\(8 \times 10^{-2}\) J", r"\(4 \times 10^{-2}\) J", "Zero"),
  ["B"],
  p("At stable equilibrium",
    r"\(U = -mB\cos 0° = -mB\)",
    "At unstable equilibrium",
    r"\(U = -mB\cos 180° = +mB\)",
    r"\(W = \Delta U\)",
    r"\(W.D. = 2mB\)",
    r"\(= 2(0.5)\,8 \times 10^{-2} = 8 \times 10^{-2}\) J"))

q(4, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the diode circuit shows correct biasing used for the measurement of dynamic resistance of p-n junction diode :"),
  opts(img(4, 2, (220, 470, 495, 625), "circuit: diode D4 in series with resistor R, with a battery in the lower branch and an earth connection on the right"),
       img(4, 2, (735, 440, 1005, 624), "circuit: 5 V battery with its lower terminal earthed, connected through resistor R and diode D2 to earth"),
       img(4, 2, (220, 645, 475, 825), "circuit: battery with its lower terminal earthed, connected through diode D3 and resistor R to earth"),
       img(4, 2, (735, 632, 1010, 825), "circuit: 5 V battery with its lower terminal earthed, connected through resistor R and diode D1 to earth")),
  ["B"],
  p("Diode should be in forward biased to calculate dynamic resistance",
    "Hence correct answer would be 2."))

q(5, "Electromagnetic Waves",
  p("Arrange the following in the ascending order of wavelength :",
    r"(A) Gamma rays (\(\lambda_1\))",
    r"(B) x-ray (\(\lambda_2\))",
    r"(C) Infrared waves (\(\lambda_3\))",
    r"(D) Microwaves (\(\lambda_4\))",
    "Choose the most appropriate answer from the options given below :"),
  opts(r"\(\lambda_4 \lt \lambda_3 \lt \lambda_1 \lt \lambda_2\)", r"\(\lambda_4 \lt \lambda_3 \lt \lambda_2 \lt \lambda_1\)",
       r"\(\lambda_1 \lt \lambda_2 \lt \lambda_3 \lt \lambda_4\)", r"\(\lambda_2 \lt \lambda_1 \lt \lambda_4 \lt \lambda_3\)"),
  ["C"],
  p(r"\(\lambda_1 \lt \lambda_2 \lt \lambda_3 \lt \lambda_4\)"))

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the logic gate given in the circuit :",
    img(6, 2, (435, 1230, 790, 1370), "inputs A and B each pass through a NOT gate; the two outputs feed the two inputs of a NAND gate whose output is Y")),
  opts("NAND - gate", "OR – gate", "AND gate", "NOR gate"),
  ["B"],
  p(r"\(Y = \overline{\overline{A}\cdot\overline{B}}\)",
    "By De-Morgan Law",
    r"\(Y = \overline{\overline{A}} + \overline{\overline{B}}\)",
    r"\(Y = A + B\)",
    "Hence OR gate"))

at(3)

q(7, "Wave Optics",
  p("The width of one of the two slits in a Young's double slit experiment is 4 times that of the other slit. The ratio of the maximum to the minimum intensity in the interference pattern is :"),
  opts("9 : 1", "16 : 1", "1 : 1", "4 : 1"),
  ["A"],
  p(r"Since, Intensity \(\propto\) width of slit (\(\omega\))",
    r"so, \(I_1 = I,\ I_2 = 4I\)",
    r"\(I_{min} = \left(\sqrt{I_1} - \sqrt{I_2}\right)^2 = I\)",
    r"\(I_{max} = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = 9I\)",
    r"\(\frac{I_{max}}{I_{min}} = \frac{9I}{I} = \frac{9}{1}\)"),
  )

q(8, "Gravitation",
  p("Correct formula for height of a satellite from earths surface is :"),
  opts(r"\(\left(\frac{T^2R^2g}{4\pi}\right)^{1/2} - R\)", r"\(\left(\frac{T^2R^2g}{4\pi^2}\right)^{1/3} - R\)",
       r"\(\left(\frac{T^2R^2}{4\pi^2 g}\right)^{1/3} - R\)", r"\(\left(\frac{T^2R^2}{4\pi^2}\right)^{-1/3} + R\)"),
  ["B"],
  p(img(8, 3, (240, 760, 480, 915), "earth of mass M and radius R with a satellite of mass m at height h above the surface"),
    r"\(\Rightarrow \frac{GMm}{(R+h)^2} = \frac{mv^2}{(R+h)}\)",
    r"\(\Rightarrow \frac{GM}{(R+h)} = v^2\)  ....(1)",
    r"\(\Rightarrow v = (R+h)\omega\)",
    r"\(\Rightarrow v = (R+h)\frac{2\pi}{T}\)  ....(2)",
    r"\(\Rightarrow \frac{GM}{R^2} = g\)",
    r"\(\Rightarrow GM = gR^2\)  ....(3)",
    "Put value from (2) and (3) in eq. (1)",
    r"\(\Rightarrow \frac{gR^2}{(R+h)} = (R+h)^2\left(\frac{2\pi}{T}\right)^2\)",
    r"\(\Rightarrow \frac{T^2R^2g}{(2\pi)^2} = (R+h)^3 \Rightarrow \left[\frac{T^2R^2g}{(2\pi)^2}\right]^{1/3} - R = h\)"))

at(4)

q(9, "Alternating Current",
  p("Match List I with List II",
    img(9, 4, (188, 135, 605, 645), "table. List-I: A purely capacitive circuit, B purely inductive circuit, C LCR series at resonance, D LCR series circuit. List-II: I phasor diagram with I pointing up and V to the right at 90 degrees; II phasors I and V along the same line (in phase); III phasor V at angle theta above phasor I; IV phasor V pointing up and I to the right at 90 degrees"),
    "Choose the correct answer from the options given below :"),
  opts("A-I, B-IV, C-III, D-II", "A-IV, B-I, C-III, D-II", "A-IV, B-I, C-II, D-III", "A-I, B-IV, C-II, D-III"),
  ["D"],
  p("A – V lags by 90° from I hence option (I) is correct.",
    "B – V lead by 90° from I hence option (IV) is correct",
    r"C – In LCR resonance \(X_L = X_C\). Hence circuit is purely resistive so option (II) is correct",
    "D – In LCR series V is at some angle from I hence (III) is correct",
    "Hence option (4) is correct."))

q(10, "Mechanical Properties of Fluids",
  p("Given below are two statements :",
    "<b>Statement I</b> : The contact angle between a solid and a liquid is a property of the material of the solid and liquid as well.",
    "<b>Statement II</b> : The rise of a liquid in a capillary tube does not depend on the inner radius of the tube.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true.",
       "Statement I is true but Statement II is false.", "Both Statement I and Statement II are true."),
  ["C"],
  p("Statement I is correct as we know contact angle depends on cohesive and adhesive forces.",
    r"Statement II is incorrect because height of liquid is given by \(h = \frac{2T\cos\theta_C}{\rho g r}\) where r is radius of Tube",
    "(assuming length of capillary is sufficient)",
    "Hence option (3) is correct."))

at(5)

q(11, "Work, Energy and Power",
  p("A body of m kg slides from rest along the curve of vertical circle from point A to B in friction less path. The velocity of the body at B is :",
    img(11, 5, (450, 160, 775, 370), "vertical circle with centre O; point A on the circumference at 45 degrees above the horizontal through the centre, point B at the bottom"),
    r"(given, R = 14 m, g = 10 \(\mathrm{m/s^2}\) and \(\sqrt{2}\) = 1.4)"),
  opts("19.8 m/s", "21.9 m/s", "16.7 m/s", "10.6 m/s"),
  ["B"],
  p(img(11, 5, (185, 470, 470, 730), "vertical circle of radius R; point A lies R/sqrt2 above the centre and point B is R below the centre"),
    "Apply W.E.T. from A to B",
    r"\(\Rightarrow W_{mg} = K_B - K_A\)",
    r"\(\Rightarrow mg \times \left(\frac{R}{\sqrt{2}} + R\right) = \frac{1}{2}mv_B^2 - 0\)  {\(v_A = 0\) rest}",
    r"\(\Rightarrow mgR\frac{(\sqrt{2}+1)}{\sqrt{2}} = \frac{1}{2}mv_B^2\)",
    r"\(\Rightarrow v_B = \sqrt{gR\,\frac{2(\sqrt{2}+1)}{\sqrt{2}}}\)",
    r"\(\Rightarrow v_B = \sqrt{\frac{10 \times 14 \times 2(2.4)}{1.4}}\)",
    r"\(\Rightarrow v_B = 21.9\)"))

q(12, "Current Electricity",
  p("An electric bulb rated 50 W – 200 V is connected across a 100 V supply. The power dissipation of the bulb is:"),
  opts("12.5 W", "25 W", "50 W", "100 W"),
  ["A"],
  p("Rated power & voltage gives resistance",
    r"\(R = \frac{V^2}{P} = \frac{(200)^2}{50} = \frac{40000}{50}\)",
    "R = 800",
    r"\(P = \frac{(V_{applied})^2}{R} = \frac{(100)^2}{800}\)",
    "P = 12.5 watt",
    "Hence option 1 is correct."))

at(6)

q(13, "Laws of Motion",
  p("A 2 kg brick begins to slide over a surface which is inclined at an angle of 45° with respect to horizontal axis. The co-efficient of static friction between their surfaces is :"),
  opts("1", r"\(\frac{1}{\sqrt{3}}\)", "0.5", "1.7"),
  ["A"],
  p(img(13, 6, (280, 280, 510, 430), "block on a 45 degree incline with forces: N perpendicular to the incline, limiting friction f_L up the incline, m g sin45 down the incline and m g cos45 into the incline"),
    r"\(mg\sin 45° = f_L\)",
    r"\(mg\cos 45° = N\)",
    r"\(f_L = \mu_s N\)",
    r"\(\mu_s = \tan 45° = 1\)",
    "or",
    r"\(\tan\theta = \mu_s\) (\(\theta\) is angle of repose)",
    r"\(\tan 45° = \mu_s = 1\)",
    "correct option (1)"))

q(14, "Oscillations",
  p("In simple harmonic motion, the total mechanical energy of given system is E. If mass of oscillating particle P is doubled then the new energy of the system for same amplitude is :",
    img(14, 6, (440, 730, 560, 950), "block P of mass m hanging from a fixed ceiling by a vertical spring of constant K")),
  opts(r"\(\frac{E}{\sqrt{2}}\)", "E", r"\(E\sqrt{2}\)", "2E"),
  ["B"],
  p(r"T.E. = \(\frac{1}{2}kA^2\)",
    "since A is same T.E. will be same",
    "correct option (2)"))

q(15, "Dual Nature of Radiation and Matter",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A</b> : Number of photons increases with increase in frequency of light.",
    "<b>Reason R</b> : Maximum kinetic energy of emitted electrons increases with the frequency of incident radiation.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both A and R are correct and R is NOT the correct explanation of A.", "A is correct but R is not correct.",
       "Both A and R are correct and R is the correct explanation of A.", "A is not correct but R is correct."),
  ["D"],
  p(r"Intensity of light \(I = \frac{nh\nu}{A}\)",
    "Here n is no. of photons per unit time.",
    r"\(n = \frac{IA}{h\nu}\) so on increasing frequency \(\nu\), n decreases taking intensity constant.",
    r"\(k_{max} = h\nu - \phi\)",
    r"So on increasing \(\nu\), kinetic energy increases."))

at(7)

q(16, "Atoms",
  p("According to Bohr's theory, the moment of momentum of an electron revolving in 4th orbit of hydrogen atom is :"),
  opts(r"\(8\frac{h}{\pi}\)", r"\(\frac{h}{\pi}\)", r"\(2\frac{h}{\pi}\)", r"\(\frac{h}{2\pi}\)"),
  ["C"],
  p(r"Moment of momentum is \(\vec{r} \times \vec{P}\)",
    r"\(\vec{L} = \vec{r} \times m\vec{v}\)",
    r"\(L = mvr = \frac{nh}{2\pi} = \frac{4h}{2\pi} = \frac{2h}{\pi}\)"))

q(17, "Thermodynamics",
  p(r"A sample of gas at temperature T is adiabatically expanded to double its volume. Adiabatic constant for the gas is \(\gamma = 3/2\). The work done by the gas in the process is : (\(\mu = 1\) mole)"),
  opts(r"\(RT\left[\sqrt{2} - 2\right]\)", r"\(RT\left[1 - 2\sqrt{2}\right]\)", r"\(RT\left[2\sqrt{2} - 1\right]\)", r"\(RT\left[2 - \sqrt{2}\right]\)"),
  ["D"],
  p(r"\(W = \frac{nR\Delta T}{1 - \gamma}\)",
    r"\(TV^{\gamma-1} = \text{constant} = T_f(2V)^{\gamma-1}\)",
    r"\(T_f = T\left(\frac{1}{2}\right)^{1/2} = \frac{T}{\sqrt{2}}\)",
    r"\(W = \frac{R\left(\frac{T}{\sqrt{2}} - T\right)}{1 - \frac{3}{2}} = 2RT\frac{(\sqrt{2} - 1)}{\sqrt{2}}\)",
    r"\(= RT(2 - \sqrt{2})\)"))

q(18, "Electric Charges and Fields",
  p("A charge q is placed at the center of one of the surface of a cube. The flux linked with the cube is :-"),
  opts(r"\(\frac{q}{4\epsilon_0}\)", r"\(\frac{q}{2\epsilon_0}\)", r"\(\frac{q}{8\epsilon_0}\)", "Zero"),
  ["B"],
  p("From",
    img(18, 7, (270, 1220, 420, 1380), "a cube with charge q at the centre of its bottom face; the flux through the cube (below) and through the imaginary cube above are each marked phi"),
    r"\(2\phi = \frac{q}{\epsilon_0}\)",
    r"\(\phi = \frac{q}{2\epsilon_0}\)"))

at(8)

q(19, "Units and Measurement",
  p("Applying the principle of homogeneity of dimensions, determine which one is correct. where T is time period, G is gravitational constant, M is mass, r is radius of orbit."),
  opts(r"\(T^2 = \frac{4\pi^2 r}{GM^2}\)", r"\(T^2 = 4\pi^2 r^3\)", r"\(T^2 = \frac{4\pi^2 r^3}{GM}\)", r"\(T^2 = \frac{4\pi^2 r^2}{GM}\)"),
  ["C"],
  p("According to principle of homogeneity dimension of LHS should be equal to dimensions of RHS so option (3) is correct.",
    r"\(T^2 = \frac{4\pi^2 r^3}{GM}\)",
    r"\([T^2] = \frac{[L^3]}{[M^{-1}L^3T^{-2}][M]}\)",
    r"(Dimension of G is \([M^{-1}L^3T^{-2}]\))",
    r"\([T^2] = \frac{[L^3]}{[L^3T^{-2}]} = [T^2]\)"))

q(20, "Gravitation",
  p(r"A 90 kg body placed at 2R distance from surface of earth experiences gravitational pull of : (R = Radius of earth, g = 10 \(\mathrm{ms^{-2}}\))"),
  opts("300 N", "225 N", "120 N", "100 N"),
  ["D"],
  p(r"Value of \(g = g_s\left(1 + \frac{h}{R}\right)^{-2}\)",
    r"\(= g_s(1+2)^{-2} = \frac{g_s}{9}\)",
    r"Here \(g_s\) = gravitational acceleration at surface",
    r"Force = mg = \(90 \times \frac{g_s}{9} = 100\) N"))

q(21, "Oscillations",
  p(r"The displacement of a particle executing SHM is given by \(x = 10\sin\left(\omega t + \frac{\pi}{3}\right)\) m. The time period of motion is 3.14 s. The velocity of the particle at t = 0 is _______ m/s."),
  [],
  {"value": 10, "tolerance": 0},
  p("Given,",
    r"\(T = 3.14 = \frac{2\pi}{\omega}\)",
    r"\(\omega = 2\) rad/s",
    r"\(x = 10\sin\left(\omega t + \frac{\pi}{3}\right)\)",
    r"\(v = \frac{dx}{dt} = 10\omega\cos\left(\omega t + \frac{\pi}{3}\right)\)",
    "at t = 0",
    r"\(v = 10\omega\cos\left(\frac{\pi}{3}\right) = 10 \times 2 \times \frac{1}{2}\)  [using \(\omega = 2\) rad/s]",
    "v = 10 m/s"))

at(9)

q(22, "Motion in a Straight Line",
  p("A bus moving along a straight highway with speed of 72 km/h is brought to halt within 4s after applying the brakes. The distance travelled by the bus during this time (Assume the retardation is uniform) is _______m."),
  [],
  {"value": 40, "tolerance": 0},
  p("Initial velocity = u = 72 km/h = 20 m/s",
    r"\(v = u + at\)",
    r"\(\Rightarrow 0 = 20 + a \times 4\)",
    r"\(a = -5\ \mathrm{m/s^2}\)",
    r"\(v^2 - u^2 = 2as\)",
    r"\(\Rightarrow 0^2 - 20^2 = 2(-5).s\)",
    "s = 40 m"))

q(23, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor of capacitance 12.5 pF is charged by a battery connected between its plates to potential difference of 12.0 V. The battery is now disconnected and a dielectric slab (\(\epsilon_r = 6\)) is inserted between the plates. The change in its potential energy after inserting the dielectric slab is _______ \(\times 10^{-12}\) J."),
  [],
  {"value": 750, "tolerance": 0},
  p(r"Before inserting dielectric capacitance is given \(C_0 = 12.5\) pF and charge on the capacitor \(Q = C_0V\)",
    r"After inserting dielectric capacitance will become \(\epsilon_r C_0\).",
    r"Change in potential energy of the capacitor = \(E_i - E_f\)",
    r"\(= \frac{Q^2}{2C_i} - \frac{Q^2}{2C_f} = \frac{Q^2}{2C_0}\left[1 - \frac{1}{\epsilon_r}\right]\)",
    r"\(= \frac{(C_0V)^2}{2C_0}\left[1 - \frac{1}{\epsilon_r}\right] = \frac{1}{2}C_0V^2\left[1 - \frac{1}{\epsilon_r}\right]\)",
    r"Using \(C_0 = 12.5\) pF, V = 12 V, \(\epsilon_r = 6\)",
    r"\(= \frac{1}{2}(12.5) \times 12^2\left[1 - \frac{1}{6}\right] = \frac{1}{2}(12.5) \times 12^2 \times \frac{5}{6}\)",
    r"= 750 pJ = \(750 \times 10^{-12}\) J"))

q(24, "System of Particles and Rotational Motion",
  p(r"In a system two particles of masses \(m_1\) = 3kg and \(m_2\) = 2kg are placed at certain distance from each other. The particle of mass \(m_1\) is moved towards the center of mass of the system through a distance 2cm. In order to keep the center of mass of the system at the original position, the particle of mass \(m_2\) should move towards the center of mass by the distance ____ cm."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(m_1 = 3\) kg moves 2 cm towards the centre of mass; \(m_2 = 2\) kg moves a distance x towards it (in the opposite direction).",
    r"\(\Delta X_{C.O.M.} = \frac{m_1\Delta x_1 + m_2\Delta x_2}{m_1 + m_2}\)",
    r"\(\Rightarrow 0 = \frac{3 \times 2 + 2(-x)}{3 + 2}\)",
    r"\(\Rightarrow x = 3\) cm"))

at(10)

q(25, "Nuclei",
  p(r"The disintegration energy Q for the nuclear fission of \(\mathrm{{}^{235}U \rightarrow {}^{140}Ce + {}^{94}Zr + n}\) is ____MeV.",
    r"Given atomic masses of \(\mathrm{{}^{235}U}\) : 235.0439u, \(\mathrm{{}^{140}Ce}\) ; 139.905u.",
    r"\(\mathrm{{}^{94}Zr}\) : 93.9063u; n : 1.0086u ,",
    r"Value of \(c^2\) = 931 MeV/u."),
  [],
  {"value": 208, "tolerance": 0},
  p(r"\(\mathrm{{}^{235}U \rightarrow {}^{140}Ce + {}^{94}Zr + n}\)",
    "<b>Disintegration energy</b>",
    r"\(Q = (m_R - m_P).c^2\)",
    r"\(m_R = 235.0439\) u",
    r"\(m_P = 139.9054\text{u} + 93.9063\text{u} + 1.0086\text{ u} = 234.8203\text{u}\)",
    r"\(Q = (235.0439\text{u} - 234.8203\text{u})c^2\)",
    r"\(= 0.2236\,c^2\)",
    r"\(= 0.2236 \times 931\)",
    "Q = 208.1716"),
  note="The question gives the mass of Ce-140 as 139.905 u, but the solution uses 139.9054 u. The answer 208 follows the solution.")

q(26, "Ray Optics and Optical Instruments",
  p(r"A light ray is incident on a glass slab of thickness \(4\sqrt{3}\) cm and refractive index \(\sqrt{2}\). The angle of incidence is equal to the critical angle for the glass slab with air. The lateral displacement of ray after passing through the glass slab is ______ cm. (Given \(\sin 15° = 0.25\))"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(26, 10, (180, 810, 420, 1010), "ray incident at angle i on a glass slab of thickness t and refractive index mu, refracted at angle r, emerging parallel to the incident direction with lateral displacement"),
    r"\(i = \theta_C\)",
    r"\(\Rightarrow i = \sin^{-1}\left(\frac{1}{\mu}\right)\)",
    r"\(\Rightarrow i = 45°\)",
    "and according to snell's law",
    r"\(1\sin 45° = \sqrt{2}\sin r\)",
    r"\(\Rightarrow r = 30°\)",
    r"Lateral displacement \(\Delta = \frac{t\sin(i - r)}{\cos r}\)",
    r"\(\Rightarrow \Delta = \frac{4\sqrt{3} \times \sin 15°}{\cos 30°}\)",
    r"\(\Rightarrow \Delta = 2\) cm"))

at(11)

q(27, "Electromagnetic Induction",
  p(r"A rod of length 60 cm rotates with a uniform angular velocity 20 \(\mathrm{rad\ s^{-1}}\) about its perpendicular bisector, in a uniform magnetic field 0.5 T. The direction of magnetic field is parallel to the axis of rotation. The potential difference between the two ends of the rod is ____V."),
  [],
  {"value": 0, "tolerance": 0},
  p(img(27, 11, (200, 230, 430, 358), "rod AB with centre O rotating with angular velocity omega about an axis through O; magnetic field B directed into the page"),
    r"\(\because V_0 - V_A = \frac{B\omega\ell^2}{2}\)",
    r"\(V_0 - V_B = \frac{B\omega\ell^2}{2}\)",
    r"\(\therefore V_A = V_B \therefore V_A - V_B = 0\)"))

q(28, "Current Electricity",
  p(r"Two wires A and B are made up of the same material and have the same mass. Wire A has radius of 2.0 mm and wire B has radius of 4.0 mm. The resistance of wire B is 2\(\Omega\). The resistance of wire A is _____\(\Omega\)."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(\because R = \frac{\rho\ell}{A} = \frac{\rho V}{A^2}\)",
    r"\(\therefore \frac{R_A}{R_B} = \frac{A_B^2}{A_A^2} = \frac{r_B^4}{r_A^4}\)",
    r"\(\Rightarrow \frac{R_A}{2} = \left[\frac{4 \times 10^{-3}}{2 \times 10^{-3}}\right]^4\)",
    r"\(\Rightarrow R_A = 32\ \Omega\)."))

q(29, "Moving Charges and Magnetism",
  p(r"Two parallel long current carrying wire separated by a distance 2r are shown in the figure. The ratio of magnetic field at A to the magnetic field produced at C is \(\frac{x}{7}\). The value of x is ___.",
    img(29, 11, (180, 930, 600, 1150), "two long parallel wires 2r apart carrying currents I and 2I upward; O is the midpoint between them; A is a distance r to the left of the wire carrying I and C is a distance r to the right of the wire carrying 2I")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(B_A = \frac{\mu_0 i}{2\pi r} + \frac{\mu_0(2i)}{2\pi(3r)} = \frac{5\mu_0 i}{6\pi r}\)",
    r"\(B_C = \frac{\mu_0(2i)}{2\pi r} + \frac{\mu_0 i}{2\pi(3r)} = \frac{7\mu_0 i}{6\pi r}\)",
    r"\(\because \frac{B_A}{B_C} = \frac{5}{7}\)",
    r"\(\therefore x = 5\)"))

at(12)

q(30, "Mechanical Properties of Fluids",
  p(r"Mercury is filled in a tube of radius 2 cm up to a height of 30 cm. The force exerted by mercury on the bottom of the tube is ___N.",
    r"(Given, atmospheric pressure = \(10^5\ \mathrm{Nm^{-2}}\), density of mercury = \(1.36 \times 10^4\ \mathrm{kg\,m^{-3}}\), g = 10 \(\mathrm{ms^{-2}}\), \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 177, "tolerance": 0},
  p(r"\(F = P_0A + \rho_m ghA\)",
    r"\(= 10^5 \times \frac{22}{7} \times (2 \times 10^{-2})^2 + 1.36 \times 10^4 \times 10 \times (30 \times 10^{-2})\left(\frac{22}{7} \times (2 \times 10^{-2})^2\right)\)",
    "F = 51.29 + 125.71 = 177 N"))

paper.save()
