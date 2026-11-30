"""6 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-06-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Kinetic Theory",
  p(r"The number of air molecules per cm<sup>3</sup> increased from \(3 \times 10^{19}\) to \(12 \times 10^{19}\). The ratio of collision frequency of air molecule before and after the increase in number respectively is:"),
  opts("0.75", "1.25", "0.25", "0.50"),
  ["C"],
  p(r"\(f \propto N\)",
    r"\(\frac{f_1}{f_2} = \frac{N_1}{N_2} = \frac{3 \times 10^{19}}{12 \times 10^{19}} = \frac{1}{4} = 0.25\)"))

q(32, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The resistivity (\(\rho\)) of semiconductor varies with temperature. Which of the following curve represents the correct behaviour"),
  opts(img(32, 2, (198, 495, 385, 660), "graph of resistivity rho against temperature T: a straight line rising from a point on the T axis"),
       img(32, 2, (415, 500, 595, 660), "graph of resistivity rho against temperature T: a curve falling steeply and flattening towards the T axis"),
       img(32, 2, (635, 500, 810, 660), "graph of resistivity rho against temperature T: a straight line falling from the rho axis to the T axis"),
       img(32, 2, (850, 495, 1015, 660), "graph of resistivity rho against temperature T: a curve rising slowly and then steeply")),
  ["B"],
  None)

q(33, "Electromagnetic Waves",
  p(r"For the plane electromagnetic wave given by \(E = E_o\sin(\omega t - kx)\) and \(B = B_o\sin(\omega t - kx)\), the ratio of average electric energy density to average magnetic energy density is"),
  opts(r"\(\frac{1}{2}\)", "1", "4", "2"),
  ["B"],
  p(r"Average electric energy density \(= \frac{1}{4}\epsilon_0 E_0^2\), average magnetic energy density \(= \frac{B_0^2}{4\mu_0}\)",
    r"With \(B_0 = \frac{E_0}{c}\) and \(c^2 = \frac{1}{\mu_0\epsilon_0}\): \(\frac{B_0^2}{4\mu_0} = \frac{E_0^2\mu_0\epsilon_0}{4\mu_0} = \frac{1}{4}\epsilon_0 E_0^2\)",
    "So the ratio is 1."),
  key='Verified on review (NTA key as quoted by Resonance: option 3; Resonance: option 3)',
  note='Both printed keys give option 3 (= 4), but in an electromagnetic wave the average electric and magnetic energy densities are equal, so the ratio is 1, option 2. No solution is printed; a short one was added.')

q(34, "Atoms",
  p("The energy levels of an hydrogen atom are shown below. The transition corresponding to emission of shortest wavelength is",
    img(34, 2, (450, 998, 742, 1218), "energy levels n = 4, 3, 2, 1 of hydrogen with four downward transitions: A from n = 4 to n = 3, B from n = 4 to n = 2, C from n = 3 to n = 2, D from n = 3 to n = 1")),
  opts("D", "A", "C", "B"),
  ["A"],
  None)

at(3)

q(35, "Units and Measurement",
  p(r"Two resistance are given as \(R_1 = (10 \pm 0.5)\ \Omega\) and \(R_2 = (15 \pm 0.5)\ \Omega\). The percentage error in the measurement of equivalent resistance when they are connected in parallel is :"),
  opts("6.33", "5.33", "2.33", "4.33"),
  ["D"],
  p(r"\(\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}\)",
    r"\(\frac{1}{R} = \frac{1}{15} + \frac{1}{10}\)",
    r"\(R = 6\ \Omega\)",
    r"\(\frac{\Delta R}{R^2} = \left[\frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2}\right]\)",
    r"\(\Delta R = R^2\left[\frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2}\right] = 6^2\left[\frac{0.5}{15^2} + \frac{0.5}{10^2}\right] = 36\,[0.0022 + 0.005] = \frac{975}{225} = 4.33\ \Omega\)"),
  note="The printed working ends with '= 4.33 Ω' although it computes the absolute error \\(\\Delta R\\) (about 0.26 Ω) before dividing by R = 6 Ω; the final 4.33 is the percentage error, as the question asks. The answer is unaffected.")

q(36, "Electromagnetic Waves",
  p("By what percentage will the transmission range of a TV tower be affected when the height of the tower is increased by 21%?"),
  opts("10%", "12%", "15%", "14%"),
  ["A"],
  p(r"\(d = \sqrt{2RH}\)",
    r"\(d' = \sqrt{2R \times 1.21H}\)",
    r"\(\frac{d' - d}{d} \times 100 = 10\%\)"))

q(37, "Mechanical Properties of Fluids",
  p(r"A small ball of mass M and density \(\rho\) is dropped in a viscous liquid of density \(\rho_o\). After some time, the ball falls with a constant velocity. What is the viscous force on the ball?"),
  opts(r"\(F = Mg\left(1 + \frac{\rho_o}{\rho}\right)\)", r"\(F = Mg\left(1 + \frac{\rho}{\rho_o}\right)\)",
       r"\(F = Mg\left(1 - \frac{\rho_o}{\rho}\right)\)", r"\(F = Mg\,(1 \pm \rho\rho_o)\)"),
  ["C"],
  p(r"\(F = mg - B\)",
    r"\(= mg - \frac{m}{\rho} \times \rho_o g = mg\left(1 - \frac{\rho_o}{\rho}\right)\)",
    img(37, 3, (210, 1180, 330, 1385), "free-body diagram of the ball: upward arrows F (viscous force) and B (buoyant force), downward arrows V (velocity) and mg")))

at(4)

q(38, "Laws of Motion",
  p(r"A small block of mass 100 g is tied to a spring of spring constant 7.5 N/m and length 20 cm. The other end of spring is fixed at a particular point A. If the block moves in a circular path on a smooth horizontal surface with constant angular velocity 5 rad/s about point A, then tension in the spring is –"),
  opts("1.5 N", "0.75 N", "0.50 N", "0.25 N"),
  ["B"],
  p(r"\(T = m\omega^2(\ell + x) = kx\)",
    r"\(\frac{m\omega^2\ell}{k - m\omega^2} = x\)",
    r"\(T = kx\)",
    r"\(T = \frac{m\omega^2\ell \times k}{k - m\omega^2}\)",
    r"\(= \frac{0.1(5)^2(0.20) \times 7.5}{7.5 - 0.1(5^2)} = \frac{25 \times 7.5 \times 2 \times 10^{-2}}{5} = 0.75\)"))

q(39, "Thermodynamics",
  p("A source supplies heat to a system at the rate of 1000 W. If the system performs work at a rate of 200 W. The rate at which internal energy of the system increases is."),
  opts("500 W", "1200 W", "800 W", "600 W"),
  ["C"],
  p(r"\(1000 = 200 + \Delta U\)",
    r"\(\Delta U = 800\) W"))

q(40, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Name the logic gate equivalent to the diagram attached",
    img(40, 4, (445, 850, 745, 1087), "circuit with a +5 V supply, two switches A and B, an LED (1 = glow) and a resistor R to earth, used to identify a logic gate")),
  opts("AND", "NAND", "NOR", "OR"),
  ["C"],
  p("NOR",
    "<table><tr><th>A</th><th>B</th><th>Output</th></tr>"
    "<tr><td>1</td><td>0</td><td>0</td></tr>"
    "<tr><td>0</td><td>1</td><td>0</td></tr>"
    "<tr><td>1</td><td>1</td><td>0</td></tr></table>"))

at(5)

q(41, "Electrostatic Potential and Capacitance",
  p(r"For a uniformly charged thin spherical shell, the electric potential (V) radially away from the centre (O) of shell can be graphically represented as–",
    img(41, 5, (530, 170, 665, 281), "spherical shell with centre O, radius R and a point A on its surface")),
  opts(img(41, 5, (200, 280, 440, 412), "graph of V against r: V rises as a curve up to r = R and then falls as a straight line"),
       img(41, 5, (632, 280, 865, 425), "graph of V against r: V is constant up to r = R and then decreases as a curve"),
       img(41, 5, (205, 438, 440, 585), "graph of V against r: V rises as a straight line up to r = R and then decreases as a curve"),
       img(41, 5, (632, 432, 865, 585), "graph of V against r: V is constant up to r = R and then decreases as a straight line")),
  ["B"],
  None)

q(42, "Oscillations",
  p(r"A mass m is attached to two springs as shown in figure. The spring constant of two springs are \(K_1\) and \(K_2\). For the frictionless surface, the time period of oscillation of mass m is.",
    img(42, 5, (465, 726, 715, 795), "block of mass m on a frictionless surface between two springs, K2 on the left and K1 on the right, each fixed to a wall")),
  opts(r"\(2\pi\sqrt{\frac{m}{K_1 - K_2}}\)", r"\(2\pi\sqrt{\frac{m}{K_1 + K_2}}\)",
       r"\(\frac{1}{2\pi}\sqrt{\frac{K_1 - K_2}{m}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{K_1 + K_2}{m}}\)"),
  ["B"],
  None)

q(43, "Motion in a Plane",
  p(r"A particle is moving with constant speed in a circular path. When the particle turns by an angle \(90^\circ\), the ratio of instantaneous velocity to its average velocity is \(\pi : x\sqrt{2}\). The value of x will be–"),
  opts("1", "7", "5", "2"),
  ["D"],
  p(img(43, 5, (165, 1080, 390, 1290), "circle of radius R with centre at the corner of a right angle; point A on the right and point B at the top, 90 degrees apart"),
    r"\(v_{av} = \frac{\text{displacement}}{\text{time}} = \frac{R\sqrt{2} \times 4}{T}\); \(v_{av} = \frac{R\sqrt{2} \times 4}{\frac{2\pi R}{V}}\)",
    r"\(\frac{V}{V_{av}} = \frac{2\pi R}{R\sqrt{2} \times 4} = \frac{\pi}{2\sqrt{2}}\); \(x = 2\)"))

at(6)

q(44, "Dual Nature of Radiation and Matter",
  p(r"The Kinetic energy of an electron, \(\alpha\)-particle and a proton are given as 4 K, 2 K and K respectively. The de-Broglie wavelength associated with electron (\(\lambda_e\)), \(\alpha\)-particle (\(\lambda_\alpha\)) and the proton (\(\lambda_p\)) are as follows:"),
  opts(r"\(\lambda_\alpha = \lambda_p \lt \lambda_e\)", r"\(\lambda_\alpha \gt \lambda_p \gt \lambda_e\)",
       r"\(\lambda_\alpha = \lambda_p \gt \lambda_e\)", r"\(\lambda_\alpha \lt \lambda_p \lt \lambda_e\)"),
  ["D"],
  p(r"\(\lambda_e = \frac{h}{\sqrt{2m_e 4K}}\); \(\lambda_p = \frac{h}{\sqrt{2m_p K}} \lt \lambda_e\); \(\lambda_\alpha = \frac{h}{\sqrt{2(4m_p)2K}} = \frac{\lambda_p}{2\sqrt{2}}\)"))

q(45, "Gravitation",
  p("A planet has double the mass of the earth. Its average density is equal to that of the earth. An object weighing W on earth will weigh on that planet:"),
  opts("W", "2 W", r"\(2^{2/3}\) W", r"\(2^{1/3}\) W"),
  ["D"],
  p(r"Weight \(W_e = mg = \frac{mGM}{R^2}\)",
    r"\(\frac{M}{\frac{4\pi}{3}R_e^3} = \frac{2M}{\frac{4\pi}{3}R_p^3}\)",
    r"\(R_p = R_e\,2^{\frac{1}{3}}\)",
    r"Ratio of weight \(\Rightarrow \frac{W_e}{W_p} = \frac{M_e}{M_p} \times \left(\frac{R_p}{R_e}\right)^2\)",
    r"\(\frac{W}{W_p} = \frac{M}{2M} \times (2^{1/3})^2 \Rightarrow \frac{W}{W_p} = 2^{\frac{2}{3} - 1} \Rightarrow W_p = W \times 2^{\frac{1}{3}}\)"))

q(46, "Gravitation",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    "<strong>Assertion A:</strong> Earth has atmosphere whereas moon doesn't have any atmosphere.",
    "<strong>Reason R:</strong> The escape velocity on moon is very small as compared to that on earth.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both A and R are correct and R is the correct explanation of A", "A is true but R is false",
       "Both A and R are correct but R is NOT the correct explanation of A", "A is false but R is true"),
  ["A"],
  None)

q(47, "Moving Charges and Magnetism",
  p("A long straight wire of circular cross-section (radius a) is carrying steady current I. The current I is uniformly distributed across this cross-section. The magnetic field is"),
  opts(r"directly proportional to r in the region \(r \lt a\) and inversely proportional to r in the region \(r \gt a\)",
       r"inversely proportional to r in the region \(r \lt a\) and uniform throughout in the region \(r \gt a\)",
       r"uniform in the region \(r \lt a\) and inversely proportional to distance r from the axis, in the region \(r \gt a\)",
       r"zero in the region \(r \lt a \lt a\) and inversely proportional to r in the region \(r \gt r \gt a\)"),
  ["A"],
  p(r"For \(r \lt a\)",
    r"\(B = \frac{\mu_0 I r}{2\pi a^2}\)",
    r"\(\therefore B \propto r\) for \(r \gt a\)",
    r"\(B = \frac{\mu_0 I}{2\pi r}\)  \(\therefore B \propto \frac{1}{r}\)"))

at(7)

q(48, "Ray Optics and Optical Instruments",
  p(r"A monochromatic light wave with wavelength \(\lambda_1\) and frequency \(\nu_1\) in air enters another medium. If the angle of incidence and angle of refraction at the interface are \(45^\circ\) and \(30^\circ\) respectively, then the wavelength \(\lambda_2\) and frequency \(\nu_2\) of the refracted wave are:"),
  opts(r"\(\lambda_2 = \sqrt{2}\lambda_1,\ \nu_1 = \nu_1\)", r"\(\lambda_2 = \frac{1}{\sqrt{2}}\lambda_1,\ \nu_2 = \nu_1\)",
       r"\(\lambda_2 = \lambda_1,\ \nu_2 = \nu_1\)", r"\(\lambda_2 = \lambda_1,\ \nu_2 = \sqrt{2}\nu_1\)"),
  ["B"],
  p(r"\(n_1\sin 45^\circ = n_2\sin 30^\circ\)",
    r"\(\frac{C}{V_1} \times \frac{1}{\sqrt{2}} = \frac{C}{V_2} \times \frac{1}{2} \Rightarrow V_1 = \sqrt{2}V_2,\ \lambda_1 = \sqrt{2}\lambda_2\)"),
  note="Printed option (1) reads '\\(\\nu_1 = \\nu_1\\)' where '\\(\\nu_2 = \\nu_1\\)' is evidently meant; it is not the keyed option.")

q(49, "Motion in a Plane",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A:</strong> When a body is projected at an angle \(45^\circ\), it's range is maximum.",
    r"<strong>Reason R :</strong> For maximum range, the value of \(\sin 2\theta\) should be equal to one.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is true but R is false", "Both A and R are correct but R is NOT the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A", "A is false but R is true"),
  ["C"],
  p(r"(A) \(\theta = 45^\circ \Rightarrow R_{max}\)",
    r"(R) \(\sin 2\theta = 1\)",
    r"\(\sin 2\theta = \sin 2(45^\circ) = 1\)"))

q(50, "Electromagnetic Induction",
  p("The induced emf can be produced in a coil by",
    "A. moving the coil with uniform speed inside uniform magnetic field",
    "B. moving the coil with non-uniform speed inside uniform magnetic field",
    "C. rotating the coil inside the uniform magnetic field",
    "D. changing the area of the coil inside the uniform magnetic field",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "A and C only", "C and D only", "B and D only"),
  ["C"],
  None)

at(8)

q(51, "Mechanical Properties of Solids",
  p(r"A steel rod has a radius of 20 mm and a length of 2.0 m. A force of 62.8 kN stretches it along its length. Young's modulus of steel is \(2.0 \times 10^{11}\ \mathrm{N/m^2}\). The longitudinal strain produced in the wire is _____\(\times 10^{-5}\)"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(F = kx\)",
    r"\(\frac{yA}{\ell} \times x\)",
    r"strain \(= \frac{x}{\ell} = \frac{F}{yA} = \frac{F}{y \times \pi r^2} = \frac{62.8 \times 10^3}{2 \times 10^{11} \times \pi \times (20 \times 10^{-3})^2} = 25 \times 10^{-5}\)"))

q(52, "Alternating Current",
  p(r"An ideal transformer with purely resistive load operates at 12 kV on the primary side. It supplies electrical energy to a number of nearby houses at 120 V. The average rate of energy consumption in the houses served by the transformer is 60 kW. The value of resistive load (Rs) required in the secondary circuit will be ____________ m\(\Omega\)."),
  [],
  {"value": 240, "tolerance": 0},
  p(r"\(V_1 = 12\) KV",
    r"\(V_2 = 120\) V",
    r"\(P_2 = 60\) kW",
    r"\(R_2 = ?\)",
    r"\(P = \frac{V^2}{R}\)",
    r"\(R_2 = \frac{V_2^2}{P_2} = \frac{120^2}{60 \times 10^3} = 0.24\ \Omega = 240\ \mathrm{m}\Omega\)"),
  key='Verified on review (NTA and Resonance: 240)',
  note="The source prints the unit as MOhm; restored to milliohm (mOhm), the only reading that gives the keyed 240: R = 120^2 / 60000 = 0.24 ohm = 240 mOhm. The working's 60 W was corrected to 60 kW.")

q(53, "Current Electricity",
  p(r"The length of a metallic wire is increased by 20% and its area of cross section is reduced by 4%. The percentage change in resistance of the metallic wire is _____________."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Suppose initial length of wire \(= l\)",
    r"cross area sectional \(= A\)",
    r"And resistivity of material \(= \rho\)",
    r"\(\therefore\) Initial resistance \(R = \rho \times \ell/A\)",
    r"Now Resistance of change \(R' = \frac{\rho \cdot [1 + 0.20]\ell}{A[1 - 0.04]}\)",
    r"\(R' = 1.25\,\frac{\rho\ell}{A} = 1.25R\)  \(\therefore\) % change \(\frac{\Delta R}{R} \times 100 = 25\ \%\)"))

q(54, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with plate are A and plate separation d is filled with a dielectric material of dielectric constant K = 4. The thickness of the dielectric material is x, where \(x \lt d\).",
    img(54, 8, (365, 1185, 830, 1315), "parallel plate capacitor: Plate 1 at the top, a dielectric slab of thickness x resting on Plate 2 at the bottom, plate separation d marked on the left"),
    r"Let \(C_1\) and \(C_2\) be the capacitance of the system for \(X = \frac{1}{3}d\) and \(X = \frac{2d}{3}\), respectively. If \(C_1 = 2\mu\)F the value of \(C_2\) is ___________ \(\mu\)F."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(C_1 = \frac{\epsilon_0 A}{\frac{d}{3k} + \frac{2d}{3}} = \frac{\epsilon_0 A}{\frac{d}{12} + \frac{2d}{3}} = \frac{\epsilon_0 A}{\frac{d}{12}(1 + 8)} = \frac{12\epsilon_0 A}{9d} = \frac{4\epsilon_0 A}{3d}\)",
    r"\(C_2 = \frac{\epsilon_0 A}{\frac{2d}{3k} + \frac{d}{3}} = \frac{\epsilon_0 A}{\frac{2d}{12} + \frac{d}{3}} = \frac{\epsilon_0 A}{\frac{d}{6}(1 + 2)} = \frac{6\epsilon_0 A}{3d} = \frac{2\epsilon_0 A}{d}\)",
    r"\(\frac{C_1}{C_2} = \frac{4/3}{2/1};\ \frac{C_1}{C_2} = \frac{4}{2 \times 3} = \frac{2}{3};\ C_2 = \frac{3}{2}C_1\)",
    r"\(C_2 = 3\,\mu\)F"))

at(9)

q(55, "Atoms",
  p(r"The radius of fifth orbit of the \(\mathrm{Li^{++}}\) is _____________ \(\times 10^{-12}\) m.",
    r"Take: radius of hydrogen atom = 0.51 Å."),
  [],
  {"value": 425, "tolerance": 0},
  p(r"\(r = \frac{n^2}{Z}a_0 = \frac{5^2}{3} \times 5.3 \times 10^{-11}\) m \(\approx 4.4\) Å"),
  note="The printed working uses a0 = 5.3 × 10^-11 m and gets about 4.4 Å, whereas the question gives 0.51 Å (which gives 4.25 Å = 425 × 10^-12 m, the keyed answer). Answer unaffected.")

q(56, "Ray Optics and Optical Instruments",
  p(r"A pole is vertically submerged in swimming pool, such that it gives a length of shadow 2.15 m within water when sunlight is incident at an angle of \(30^\circ\) with the surface of water. If swimming pool is filled to a height of 1.5 m, then the height of the pole above the water surface in centimetres is (\(n_w = 4/3\))."),
  [],
  {"value": 50, "tolerance": 0},
  p(img(56, 9, (170, 820, 640, 1170), "pole standing in water of depth 1.5 m; sunlight at 30 degrees to the surface (60 degrees to the pole) casts a shadow x1 on the surface-side and the refracted ray at angle r in the water adds x2, so the total shadow is x"),
    r"\(x = 2.15\)",
    r"\(x_1 + x_2 = 2.15\)  .....(1)",
    r"\(\tan 60^\circ = \frac{x_1}{h} = \sqrt{3}\)",
    r"\(x_1 = h\sqrt{3}\)",
    "Snell's law",
    r"\(1 \times \sin 60^\circ = 4/3 \times \sin r\)",
    r"\(\frac{\sqrt{3}}{2} \times \frac{3}{4} = \sin r\)  ......(2)",
    r"\(\tan r = \frac{x_2}{1.5}\)",
    r"\(x_2 = \frac{3\sqrt{3} \times 1.5}{\sqrt{37}}\)  .....(3)",
    "from equation (1) & (3)",
    r"\(h\sqrt{3} + \frac{3\sqrt{3} \times 1.5}{\sqrt{37}} = 2.15\)",
    r"\(h = 0.5\) m \(= 50\) cm"))

at(10)

q(57, "Moving Charges and Magnetism",
  p(r"Two identical circular wires of radius 20 cm and carrying current \(\sqrt{2}\) A are placed in perpendicular planes as shown in figure. The net magnetic field at the centre of the circular wires is _________ \(\times 10^{-8}\) T.",
    img(57, 10, (450, 525, 745, 765), "two identical circular loops with a common centre in perpendicular planes, one lying along the X axis and one along the Y axis, each carrying current I", level=215),
    r"(Take \(\pi = 3.14\))"),
  [],
  {"value": 628, "tolerance": 0},
  p(r"\(B = \frac{\mu_0 Ni}{2R}\)",
    r"\(= \left(\frac{4\pi \times 10^{-7} \times \sqrt{2}}{2 \times 0.2}\right) \times \sqrt{2}\)",
    r"\(= 2\pi \times 10^{-6} = 6.28 \times 10^{-6} = 628 \times 10^{-8}\) T"))

q(58, "System of Particles and Rotational Motion",
  p(r"Two identical solid spheres each of mass 2 kg and radii 10 cm are fixed at the ends of a light rod. The separation between the centres of the spheres is 40 cm. The moment of inertia of the system about an axis perpendicular to the rod passing through its middle point ___________ is \(\times 10^{-3}\ \mathrm{kg\text{-}m^2}\)"),
  [],
  {"value": 176, "tolerance": 0},
  p(r"\(I = 2\left[\frac{2}{5}mR^2 + md^2\right]\)",
    r"\(d = 20\) cm \(= 2R\)",
    r"\(I = 2\left[\frac{2}{5}mR^2 + 4mR^2\right] = \frac{44}{5}MR^2 = 176 \times 10^{-3}\ \mathrm{kg.m^2}\)"))

at(11)

q(59, "Work, Energy and Power",
  p(r"A particle of mass 10 g moves in a straight line with retardation 2x, where x is the displacement in SI units. Its loss of kinetic energy for above displacement is \(\left(\frac{10}{x}\right)^{-n}\) J. The value of n will be _________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(W = \Delta KE\)",
    r"\(W = \int F\,dx = -\int ma\,dx = -\int \frac{10}{1000} \times 2x\,dx\)",
    r"\(\Delta KE = -\frac{1}{100} \times 2 \times \frac{x^2}{2}\)",
    r"\(-\Delta KE = \left(\frac{x}{10}\right)^2 = \left(\frac{10}{x}\right)^{-2} = \left(\frac{10}{x}\right)^{-n}\)",
    r"\(n = 2\)"))

q(60, "Waves",
  p(r"A person driving car at a constant speed of 15 m/s is approaching a vertical wall. The person notices a change of 40Hz in the frequency of his car's horn upon reflection from the wall. The frequency of horn is _________Hz. (Given: Speed of sound : 330 m/s)"),
  [],
  {"value": 420, "tolerance": 0},
  p(img(60, 11, (180, 720, 440, 870), "car moving with speed u towards a vertical wall, with sound waves travelling to the wall and reflecting back"),
    r"\(f_{app.} = f_0 \times \left(\frac{v + u}{v - u}\right)\)",
    r"\(\Delta f = f_{app} - f_0\)",
    r"\(\Delta f = f_0\,\frac{2u}{v - u}\)",
    r"\(40 = f_0\left(\frac{2 \times 15}{330 - 15}\right)\)",
    r"\(f_0 = 420\)"))

paper.save()
