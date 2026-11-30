"""11 Apr 2023 Shift 2, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Waves",
  p(r"A car P travelling at 20 \(\mathrm{ms^{-1}}\) sounds its horn at a frequency of 400 Hz. Another car Q is travelling behind the first car in the same direction with a velocity 40 \(\mathrm{ms^{-1}}\). The frequency heard by the passenger of the car Q is approximately [Take, velocity of sound = 360 \(\mathrm{ms^{-1}}\)]"),
  opts("485 Hz", "421 Hz", "471 Hz", "514 Hz"),
  ["B"],
  p(r"Car Q moves at 40 m/s and car P at 20 m/s, both in the same direction, with Q behind P.",
    r"\(f' = f\left[\frac{v + 40}{v + 20}\right]\)",
    r"\(f' = 400\left[\frac{360 + 40}{360 + 20}\right]\)",
    r"\(= 421\) Hz"))

q(32, "Electric Charges and Fields",
  p(r"A capacitor of capacitance C is charged to a potential V. The flux of the electric field through a closed surface enclosing the positive plate of the capacitor is :"),
  opts(r"\(\frac{CV}{2\varepsilon_0}\)", r"\(\frac{2CV}{\varepsilon_0}\)", "Zero", r"\(\frac{CV}{\varepsilon_0}\)"),
  ["D"],
  p(img(32, 2, (170, 965, 420, 1170), "labelled 'closed surface': two vertical parallel capacitor plates, the left one carrying charge +CV and the right one carrying charge -CV; a closed surface (an oval) drawn around the left plate only"),
    "Charge on capacitor q = CV",
    "charge on positive plate will be q = +CV",
    r"So flux passing through the closed surface is \(\phi = \frac{q_{in}}{\varepsilon_0}\)",
    r"\(= \frac{CV}{\varepsilon_0}\)"),
  key="Verified on review (printed key: option 1 for both NTA and Resonance)",
  note="The source prints option 1, CV/(2ε0), but by Gauss's law the flux through a closed surface around the positive plate is the enclosed charge CV over ε0, i.e. CV/ε0 (option 4), as its own working shows. CV/(2ε0) would be the flux of the plate's own field through one side only.")

at(3)

q(33, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 20 MHz propagates in free space along x-direction. At a particular space and time, \(\vec{E} = 6.6\hat{j}\ \mathrm{V/m}\). What is \(\vec{B}\) at this point ?"),
  opts(r"\(-2.2 \times 10^{-8}\,\hat{i}\) T", r"\(-2.2 \times 10^{-8}\,\hat{k}\) T", r"\(2.2 \times 10^{-8}\,\hat{i}\) T", r"\(2.2 \times 10^{-8}\,\hat{k}\) T"),
  ["D"],
  p("In EM wave",
    r"\(E = CB\)",
    r"\(\therefore B = \frac{E}{C}\)",
    r"\(B = \frac{6.6}{3 \times 10^8}\)",
    r"\(= 2.2 \times 10^{-8}\) T",
    r"Direction of \(\vec{B}\) is along \(\hat{k}\)",
    r"\(\therefore \vec{B}_Z = 2.22 \times 10^{-8}\,\hat{k}\) T"))

q(34, "Atoms",
  p(r"The energy of \(\mathrm{He^+}\) ion in its first excited state is, (The ground state energy for the Hydrogen atom is \(-13.6\) eV) :"),
  opts(r"\(-13.6\) eV", r"\(-3.4\) eV", r"\(-54.4\) eV", r"\(-27.2\) eV"),
  ["A"],
  p(r"\(E = -\frac{Z^2}{n^2}(13.6)\) eV \(= -\frac{2^2}{2^2}(13.6)\) eV \(= -13.6\) eV."))

q(35, "Units and Measurement",
  p("If force (F), velocity (V) and time (T) are considered as fundamental physical quantity, then dimensional formula of density will be :"),
  opts(r"\(F^2V^{-2}T^6\)", r"\(FV^4T^{-6}\)", r"\(FV^{-2}T^2\)", r"\(FV^{-4}T^{-2}\)"),
  ["D"],
  p(r"\(\rho \propto F^x V^y T^z\)",
    r"\([ML^{-3}] = [MLT^{-2}]^x [LT^{-1}]^y [T]^z\)",
    r"\(= M^x L^{x+y} T^{-2x-y+z}\)",
    r"So, \(x = 1\)",
    r"\(x + y = -3 \Rightarrow 1 + y = -3 \Rightarrow y = -4\)",
    r"\(-2x - y + z = 0 \Rightarrow -2 + 4 + z = 0\)",
    r"\(\Rightarrow z = -2\)."))

at(4)

q(36, "Moving Charges and Magnetism",
  p("An electron is allowed to move with constant velocity along the axis of current carrying straight solenoid.",
    "<strong>A.</strong> The electron will experience magnetic force along the axis of the solenoid.",
    "B. The electron will not experience magnetic force.",
    "C. The electron will continue to move along the axis of the solenoid.",
    "D. The electron will be accelerated along the axis of the solenoid.",
    "E. The electron will follow parabolic path inside the solenoid.",
    "Choose the correct answer from the options given below :"),
  opts("A and D only", "B, C and D only", "B and C only", "B and E only"),
  ["C"],
  p(r"B is along axis of solenoid and velocity of electron is also along axis of solenoid",
    r"\(\therefore\) Magnetic force \(= -e\,(\vec{V} \times \vec{B})\)",
    r"\(= eVB\sin 0\)",
    r"\(= 0\)",
    "acceleration of electron = 0",
    r"So \(\mathrm{e^-}\) do not experience magnetic force and continue to move along axis of solenoid"))

q(37, "Motion in a Plane",
  p(r"A projectile is projected at \(30^\circ\) from horizontal with initial velocity 40 \(\mathrm{ms^{-1}}\). The velocity of the projectile at t = 2s from the start will be : (given g = 10 \(\mathrm{m/s^2}\))"),
  opts(r"\(40\sqrt{3}\ \mathrm{m/s^{-1}}\)", r"\(20\sqrt{3}\ \mathrm{m/s^{-1}}\)", r"\(20\ \mathrm{m/s^{-1}}\)", "zero"),
  ["B"],
  p(img(37, 4, (180, 870, 560, 1060), "projectile launched from the origin at t = 0 with speed u = 40 m/s at 30 degrees above the horizontal, with components u_y = 20 m/s upward and u_x = 20 root 3 m/s along the ground; a dashed parabola shows the path"),
    "After time t = 2 sec",
    r"\(v_x = u_x + a_x t = 20\sqrt{3}\)",
    r"\(v_y = u_y + a_y t = 20 + (-10) \times 2 = 0\)",
    r"\(\therefore \vec{v} = v_x\hat{i} + v_y\hat{j} = 20\sqrt{3}\,\hat{i}\) m/s"))

q(38, "Kinetic Theory",
  p(r"The root mean square speed of molecules of nitrogen gas at \(27^\circ\)C is approximately : (Given mass of a nitrogen molecule = \(4.6 \times 10^{-26}\) kg and take Boltzmann constant \(K_B = 1.4 \times 10^{-23}\ \mathrm{JK^{-1}}\))"),
  opts("1260 m/s", "91 m/s", "27.4 m/s", "523 m/s"),
  ["D"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(= \sqrt{\frac{3RT}{m \times N_A}}\)",
    r"\(= \sqrt{\frac{3 \times 1.4 \times 10^{-23} \times 300}{4.6 \times 10^{-26}}} = 523\) m/s"))

at(5)

q(39, "Thermodynamics",
  p("The Thermodynamics process, in which internal energy of the system remains constant is :"),
  opts("isochoric", "Isobaric", "Adiabatic", "Isothermal"),
  ["D"],
  p(r"\(\Delta U = \frac{f}{2}nR\Delta t\)",
    r"In isothermal process temperature remain constant so \(\Delta U = 0\)",
    r"\(\therefore\) internal energy remain constant"))

q(40, "Current Electricity",
  p("Figure shows a network of resistors connected to an 8 V battery.",
    img(40, 5, (185, 770, 530, 1040), "circuit with an 8 V battery between nodes E and A; resistors R5 = 2 ohm from E to a top node, R4 = 3 ohm from that top node down to C, R7 = 3 ohm from the top node to A, R6 = 4 ohm from E to A, R3 = 6 ohm from A to C, R2 = 4 ohm from C down to B and R1 = 2 ohm from B back to A"),
    r"The current flowing through \(R_2\) is"),
  opts(r"\(\frac{1}{3}\) A", r"\(\frac{1}{2}\) A", r"\(\frac{2}{3}\) A", r"\(\frac{1}{4}\) A"),
  ["A"],
  p(img(40, 6, (160, 165, 940, 640), "the network redrawn step by step: the 2, 3, 3, 4 ohm resistors rearranged into a bridge, then reduced to branches of 2 and 4 ohm carrying i/2 each, then to a 3 ohm resistor carrying 2/3 i in series with a parallel combination of 6 ohm and (4 + 2) ohm, with 1/3 i flowing in the 4 + 2 ohm branch"),
    r"\(i = \frac{8}{R_{eq}} = \frac{8}{2} = 4\)",
    r"\(i_1 = \frac{3}{3 + 6} \times \frac{i}{2} = \frac{3}{9} \times \frac{4}{2} \Rightarrow \frac{2}{3}\)",
    r"current through \(R_2\) is \(\frac{i_1}{2} = \frac{1}{3}\) Amp"))

at(6)

q(41, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In satellite communication, the uplink frequency band used is :"),
  opts("76 – 88 MHz", "3.7 – 4.2 GHz", "5.925 – 6.425 GHz", "420 – 890 MHz"),
  ["C"],
  None)

q(42, "Laws of Motion",
  p(r"A body of mass 500 g moves along x-axis such that its velocity varies with displacements x according to the relation \(v = 10\sqrt{x}\) m/s the force acting on the body is :"),
  opts("25 N", "125 N", "5 N", "166 N"),
  ["A"],
  p(r"\(a = v\frac{dv}{dx}\)",
    r"\(a = 10\sqrt{x} \times 10 \times \frac{1}{2\sqrt{x}}\)",
    r"\(a = 50\)",
    r"\(\Rightarrow f = ma\ \therefore f = \frac{500}{1000} \times 50 \Rightarrow 25\) N"))

at(7)

q(43, "Mechanical Properties of Fluids",
  p("Eight equal drops of water are falling through air with a steady speed of 10 cm/s. If the drops coalesce, the new velocity is :"),
  opts("5 cm/s", "40 cm/s", "16 cm/s", "10 cm/s"),
  ["B"],
  p(r"\(V_{Terminal} \propto r^2\)",
    r"\(\frac{4\pi r^3 \times 8}{3} = \frac{4\pi R^3}{3}\) (Volume conservation)",
    r"\(R = 2r\)",
    r"\(\therefore\) V new become 4 times",
    r"\(\therefore\) new velocity = 40 cm/s"))

q(44, "Gravitation",
  p("If V is the gravitational potential due to sphere of uniform density on its surface, then its value at the center of sphere will be :"),
  opts("V", r"\(3V/2\)", r"\(\frac{4}{3}V\)", r"\(V/2\)"),
  ["B"],
  p(r"\(V_{surface} = \frac{-GM}{R} = V\)",
    r"\(V_{centre} = \frac{-3}{2}\frac{GM}{R}\)",
    r"\(\Rightarrow \frac{3V}{2}\)"))

q(45, "Ray Optics and Optical Instruments",
  p(r"When one light ray is reflected from a plane mirror with \(30^\circ\) angle of reflection, the angle of deviation of the ray after reflection is :"),
  opts(r"\(140^\circ\)", r"\(110^\circ\)", r"\(120^\circ\)", r"\(130^\circ\)"),
  ["C"],
  p(img(45, 8, (180, 165, 420, 369), "a ray striking a horizontal plane mirror at its point of incidence with the normal drawn vertically; the angle of incidence and the angle of reflection are both marked i, and the angle of deviation s is marked between the extension of the incident ray beyond the mirror and the reflected ray"),
    r"\(i = 30^\circ\)",
    r"\(s = 180^\circ - 2i = 180^\circ - 2 \times 30^\circ = 120^\circ\)"))

at(8)

q(46, "Dual Nature of Radiation and Matter",
  p(r"The ratio of the de-Broglie wavelengths of proton and electron having same Kinetic energy : (Assume \(m_p = m_e \times 1849\))"),
  opts("2:43", "1:30", "1:43", "1:62"),
  ["C"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mKE}} \Rightarrow \lambda \propto \frac{1}{\sqrt{m}}\)",
    r"\(\frac{\lambda_p}{\lambda_e} = \sqrt{\frac{m_e}{m_p}} = \sqrt{\frac{1}{1849}} = \frac{1}{43}\)"))

q(47, "Gravitation",
  p(r"A space ship of mass \(2 \times 10^4\) kg is launched into a circular orbit close to the earth surface. The additional velocity to be imparted to the space ship in the orbit to overcome the gravitational pull will be (if g = 10 \(\mathrm{m/s^2}\) and radius of earth = 6400 km)"),
  opts(r"\(11.2\,(\sqrt{2} - 1)\) km/s", r"\(7.9\,(\sqrt{2} - 1)\) km/s", r"\(8\,(\sqrt{2} - 1)\) km/s", r"\(7.4\,(\sqrt{2} - 1)\) km/s"),
  ["C"],
  p(r"Initial velocity \(= \sqrt{\frac{GM}{R}}\)",
    r"escape speed \(= \sqrt{\frac{2GM}{R}} = 11.2\) km/s",
    r"Additional \(= \sqrt{\frac{2GM}{R}} - \sqrt{\frac{GM}{R}}\)",
    r"\(= (\sqrt{2} - 1)\sqrt{\frac{GM}{R}}\)",
    r"\(= (\sqrt{2} - 1)\frac{11.2}{\sqrt{2}} = 7.9\,(\sqrt{2} - 1)\) km/s",
    r"With the given data, \(\sqrt{\frac{GM}{R}} = \sqrt{gR} = \sqrt{10 \times 6.4 \times 10^6} = 8 \times 10^3\) m/s, so the additional velocity is \(8\,(\sqrt{2} - 1)\) km/s."),
  key="Verified on review (NTA key: option 3, Resonance: option 2)",
  note="With the given g = 10 m/s^2 and R = 6400 km the orbital speed is sqrt(gR) = 8 km/s, so the extra speed is (sqrt2 - 1) x 8 km/s (option 3). Resonance used 11.2/sqrt2 = 7.9 km/s from the usual escape speed instead of the data given; a line with the given data has been added to the working.")

at(9)

q(48, "Electromagnetic Induction",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion (A):</strong> A bar magnet dropped through a metallic cylindrical pipe takes more time to come down compared to a non-magnetic bar with same geometry and mass.",
    "<strong>Reason (R) :</strong> For the magnetic bar, Eddy currents are produced in the metallic pipe which oppose the motion of the magnetic bar.",
    "In the light of the above statement, choose the correct answer from the options given below :"),
  opts("Both A and R are true and R is the correct explanation of A", "A is false but R is true",
       "Both A and R are true but R is NOT the correct explanation of A", "A is true but R is false"),
  ["A"],
  None)

q(49, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The logic operations performed by the given digital circuit is equivalent to :",
    img(49, 9, (385, 595, 805, 755), "digital circuit: inputs A and B each go to both an OR gate and an AND gate; the outputs of the OR gate and the AND gate feed a NAND gate, whose output goes through a NOT gate to give Y")),
  opts("NAND", "NOR", "AND", "OR"),
  ["C"],
  p(img(49, 9, (170, 905, 595, 1065), "the same circuit with the OR gate output labelled A+B and the AND gate output labelled A.B"),
    r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
    "AND GATE"))

at(10)

q(50, "Motion in a Plane",
  p(r"When vector \(\vec{B}\) is subtracted from vector \(\vec{A} = 2\hat{i} + 3\hat{j} + 2\hat{k}\), it gives a vector equal to \(2\hat{j}\). Then the magnitude of vector \(\vec{B}\) will be :"),
  opts(r"\(\sqrt{6}\)", r"\(\sqrt{5}\)", "3", r"\(\sqrt{13}\)"),
  ["C"],
  p(r"\(\vec{A} - \vec{B} = 2\hat{j}\)",
    r"\(\vec{B} = \vec{A} - 2\hat{j}\)",
    r"\(\vec{B} = 2\hat{i} + 3\hat{j} + 2\hat{k} - 2\hat{j}\)",
    r"\(\Rightarrow 2\hat{i} + \hat{j} + 2\hat{k}\)",
    r"\(|\vec{B}| = \sqrt{2^2 + 1 + 2^2} = 3\)"),
  key="Verified on review (NTA key: option 3, Resonance: option 3)",
  note="The source says 'A is subtracted from B' (B - A = 2j), which gives |B| = sqrt33, not an option; the key and working use A - B = 2j. The wording has been restored to 'B is subtracted from A', so B = 2i + j + 2k and |B| = 3 (option 3).")

q(51, "Work, Energy and Power",
  p(r"A block of mass 5 kg starting from rest pulled up on a smooth incline plane making an angle of \(30^\circ\) with horizontal with an effective acceleration of 1 \(\mathrm{ms^{-2}}\). The power delivered by the pulling force at t = 10 s from the start is ____ W. [Use g = 10 \(\mathrm{ms^{-2}}\)] (Calculate the nearest integer value)"),
  [],
  {"value": 300, "tolerance": 0},
  p(img(51, 10, (180, 810, 490, 975), "a block on a smooth incline of 30 degrees: the pulling force F acts up the slope, the acceleration a is shown up the slope, and the component mg sin 30 degrees acts down the slope"),
    r"\(\Rightarrow v = u + at\)",
    r"\(\therefore\) V at \(t = 10 \Rightarrow at = 1 \cdot 10 \Rightarrow 10\) m/s",
    r"\(f - 5 \times 10\sin 30^\circ = 5 \times 1\)",
    r"\(f = 30\) N",
    r"\(P = fV\cos 0^\circ\)",
    r"\(= 30 \times 10 = 300\)"))

at(11)

q(52, "Electromagnetic Induction",
  p(r"A coil has an inductance of 2H and resistance of 4 \(\Omega\). A 10V is applied across the coil. The energy stored in the magnetic field after the current has built up to its equilibrium value will be ____ \(\times 10^{-2}\) J."),
  [],
  {"value": 625, "tolerance": 0},
  p(r"\(u = \frac{1}{2}Li^2\)",
    r"At steady state \(i = \frac{E}{R}\)",
    r"\(i = \frac{10}{4} = \frac{5}{2}\)",
    r"\(u = \frac{1}{2} \times 2 \times \frac{25}{4}\)",
    r"\(u = \frac{25}{4} = 6.25\)",
    r"\(= 625 \times 10^{-2}\) J",
    r"\(= 625\) Ans."))

q(53, "Ray Optics and Optical Instruments",
  p(r"As shown in the figure, a plane mirror is fixed at a height of 50 cm from the bottom of tank containing water (\(\mu = 4/3\)). The height of water is the tank is 8 cm. A small bulb is placed at the bottom of the water tank. The distance of image of the bulb formed by mirror from the bottom of the tank is ____ cm.",
    img(53, 11, (445, 785, 745, 955), "a tank with water 8 cm deep at the bottom and a plane mirror fixed horizontally above it, 50 cm above the bottom of the tank; a small bulb sits at the bottom of the water")),
  [],
  {"value": 98, "tolerance": 0},
  p(img(53, 11, (640, 995, 830, 1322), "the tank with water 8 cm deep and the mirror above; the bulb at O on the bottom has its apparent position I_1 at 6 cm below the water surface (point A), the mirror is 42 cm above the water surface, and the final image I_2 forms 48 cm above the mirror"),
    r"\(AI_1 = \frac{A_0}{4/3} = \frac{3}{4} \times 8\)",
    r"\(\Rightarrow 6\) cm",
    r"distance of \(I_2\) from bottom \(= 48 + 42 + 8\)",
    r"\(= 98\) cm"))

at(12)

q(54, "System of Particles and Rotational Motion",
  p(r"A circular plate is rotating in horizontal plane, about an axis passing through its center and perpendicular to the plate, with an angular velocity \(\omega\). A person sits at the center having two dumbbells in his hands. When he stretches out his hands, the moment of inertia of the system becomes triple. If E be the initial Kinetic energy of the system, then final Kinetic energy will be E/x. The value of x is."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(I_1\omega_1 = I_2\omega_2\) (Angular momentum conservation)",
    r"\(I_1\omega_1 = 3I_1\omega_2 \therefore \omega_2 = \frac{\omega_1}{3}\)",
    r"\(E = \frac{1}{2}I_1\omega_1^2\)",
    r"\(E' = \frac{1}{2} \cdot 3I_1 \times \left(\frac{\omega_1}{3}\right)^2 \Rightarrow \frac{1}{2}I_1\frac{\omega_1^2}{3} = \frac{E}{3}\)",
    r"\(= 3\) Ans."))

q(55, "Electromagnetic Induction",
  p(r"A metallic cube of side 15 cm moving along y-axis at a uniform velocity of 2 \(\mathrm{ms^{-1}}\). In a region of uniform magnetic field of magnitude 0.5T directed along z-axis. In equilibrium the potential difference between the faces of higher and lower potential developed because of the motion through the field will be ___ mV.",
    img(55, 12, (430, 685, 760, 1005), "a cube drawn in perspective with x, y and z axes: the cube moves upward along the y-axis with velocity v, and the magnetic field B points along the z-axis (towards the viewer, down-left in the drawing)")),
  [],
  {"value": 150, "tolerance": 0},
  p(img(55, 12, (535, 1000, 870, 1340), "the same cube moving with velocity V upward along y, with the magnetic field B along z"),
    r"\(e = BV\ell\)",
    r"\(= 0.5 \times 2 \times 0.15\)",
    r"\(= 0.15\) V",
    r"\(= 15 \times 10^{-2}\) V",
    r"\(= 150\) mV"))

at(13)

q(56, "Mechanical Properties of Fluids",
  p(r"The surface tension of soap solution is \(3.5 \times 10^{-2}\ \mathrm{Nm^{-1}}\). The amount of work done required to increase the radius of soap bubble from 10 cm to 20 cm is ______ \(\times 10^{-4}\) J. (take \(\pi = 22/7\))"),
  [],
  {"value": 264, "tolerance": 0},
  p("W = change in surface energy",
    r"\(w = 2T(A_f - A_i)\)",
    r"\(= \frac{2 \times 3.5 \times 10^{-2}}{10} \times \frac{22}{7} \times 4\,[0.04 - 0.01]\)",
    r"\(\Rightarrow 26.4 \times 10^{-3}\)",
    r"\(\Rightarrow 264 \times 10^{-4}\)"),
  note="The printed working has a stray division by 10 in the first line of the calculation (2 x 3.5 x 10^-2 / 10 ...); without it the arithmetic gives 26.4 x 10^-3, as printed, so the final answer 264 is unaffected. The page also shows a capacitor diagram here that belongs to Q57's working; it is not included.")

q(57, "Electrostatic Potential and Capacitance",
  p(r"In the given circuit \(C_1 = 2\mu F,\ C_2 = 0.2\mu F,\ C_3 = 2\mu F,\ C_4 = 4\mu F,\ C_5 = 2\mu F,\ C_6 = 2\mu F\). The charge stored on capacitor \(C_4\) is _____ \(\mu\)C.",
    img(57, 13, (440, 765, 762, 985), "a 10 V battery on the left side of a rectangular loop; the top branch has C1 and C3 in series, the right branch has C4, the bottom branch has C6 and C5 in series, and C2 is in a vertical branch in the middle joining the top and bottom wires")),
  [],
  {"value": 4, "tolerance": 0},
  p(img(57, 13, (170, 1100, 430, 1270), "reduced circuit: a charge q = 5 microcoulomb splits into two parallel branches, a 0.2 microfarad capacitor and the equivalent capacitance C' = 0.8 microfarad carrying charge q_1"),
    r"\(\frac{1}{C'} = \frac{1}{C_1} + \frac{1}{C_3} + \frac{1}{C_4} + \frac{1}{C_5} = \frac{1}{2} + \frac{1}{4} + \frac{1}{2} \Rightarrow \frac{2 + 1 + 2}{4}\)",
    r"\(C' = \frac{4}{5}\)",
    r"\(C'' = C_2 + C_1 = 0.2 + \frac{4}{5} \Rightarrow 1\)",
    r"\(C_{eq} = \frac{1}{C_1} + \frac{1}{C_6} + \frac{1}{C''} \Rightarrow \frac{1}{2} + \frac{1}{2} + \frac{1}{1}\ \therefore C_{eq} = \frac{1}{2}\)",
    r"\(q = 10 \times C_{eq} = 10 \times \frac{1}{2} \Rightarrow 5\)",
    r"\(q_1 = \frac{0.8 \times 5}{0.8 + 0.2} \Rightarrow 0.8 \times 5 = 4\)"),
  note="The printed working is loosely written and mixes capacitor labels (e.g. 'C_1' and 'C^6' in the equivalent-capacitance lines); the final answer 4 is unaffected.")

at(14)

q(58, "Waves",
  p(r"A wire of density \(8 \times 10^3\ \mathrm{kg/m^3}\) is stretched between two clamps 0.5 m apart. The extension developed in the wire is \(3.2 \times 10^{-4}\) m. If \(Y = 8 \times 10^{10}\ \mathrm{N/m^2}\), the fundamental frequency of vibration in the wire will be ________ Hz."),
  [],
  {"value": 80, "tolerance": 0},
  p(r"\(f = \sqrt{\frac{T}{A\rho}}\,\frac{1}{2\ell} = \sqrt{\frac{\text{stress}}{\rho}}\,\frac{1}{2\ell}\)",
    r"\(f = \sqrt{\frac{Y \times \text{strain}}{\rho}}\,\frac{1}{2\ell} = \sqrt{\frac{Y \times \Delta\ell}{\ell\rho}}\,\frac{1}{2\ell}\)",
    r"\(= \sqrt{\frac{8 \times 10^{10} \times 3.2 \times 10^{-4}}{0.5 \times 8 \times 10^3}}\,\frac{1}{2 \times 0.5} = 80\)"),
  note="The printed working has typing slips (a square root over '4 x strain' and 'P' written for the density rho); the formula is read as f = (1/2l) sqrt(Y x strain / rho), which gives the printed answer 80.")

q(59, "Nuclei",
  p(r"A nucleus disintegrates into two nuclear parts, in such a way that ratio of their nuclear sizes is \(1 : 2^{1/3}\). Their respective speed have a ratio of n : 1. The value of n is _______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(P_i = P_f\)",
    r"\(0 = m_1v_1 - m_2v_2\)",
    r"\(m_1v_1 = m_2v_2\)",
    r"\(\frac{v_1}{v_2} = \frac{m_2}{m_1} = \left(\frac{R_2}{R_1}\right)^3 = \left(\frac{2^{1/3}}{1}\right)^3 = 2 : 1\)"),
  key="Verified on review (NTA key: 2, Resonance: 2)",
  note="The source printed the size ratio as 1 : 2^(2/3), but both keys and the working use 1 : 2^(1/3); the text has been restored to 2^(1/3). Then m2/m1 = (R2/R1)^3 = 2 and momentum conservation gives v1/v2 = 2, so n = 2 (with 2^(2/3) it would be 4).")

at(15)

q(60, "Current Electricity",
  p(r"Two identical cells each of emf 1.5 V are connected in series across a \(10\ \Omega\) resistance. An ideal voltmeter connected across \(10\ \Omega\) resistance reads 1.5 V. The internal resistance of each cell is ______ \(\Omega\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(img(60, 15, (184, 290, 440, 445), "a 10 ohm resistor connected across two identical cells in series, each cell with its own internal resistance; the current i flows around the loop"),
    r"\(i = \frac{1.5 + 1.5}{r + r + 10} = \frac{3}{10 + 2r}\)",
    r"reading \(= i \times 10\)",
    r"\(\frac{3 \times 10}{10 + 2r} = 1.5\)",
    r"\(10 + 2r = 20\)",
    r"\(r = 5\)"))

paper.save()
