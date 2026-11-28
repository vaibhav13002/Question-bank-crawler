"""27 Jan 2024 Shift 1, Physics (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-27-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Mechanical Properties of Fluids",
  p("Given below are two statements:",
    "<strong>Statement-I :</strong> Viscosity of gases is greater than that of liquids.",
    "<strong>Statement-II :</strong> Surface tension of a liquid decreases due to the presence of insoluble impurities.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Statement-I is incorrect but statement-II is correct",
       "Statement-I is correct but statement-II is incorrect",
       "Both Statement-I and Statement-II are incorrect",
       "Both Statement-I and Statement-II are correct"),
  ["A"],
  p("Viscosity of liquids is greater than gas.",
    "Surface tension decreases due to the presence of impurities."))

q(2, "Thermodynamics",
  p("0.08 kg air is heated at constant volume through 5°C. The specific heat of air at constant volume is 0.17 kcal/kg°C and J = 4.18 joule/cal. The change in its internal energy is approximately."),
  opts("284 J", "298 J", "318 J", "142 J"),
  ["A"],
  p(r"\(\Delta U = mC\Delta T\)",
    r"\(= 0.08 \times 0.17 \times 4.18 \times 10^3 \times 5\)",
    "= 284 J"))

q(3, "Experimental Skills",
  p("Identify the physical quantity that cannot be measured using spherometer :"),
  opts("Radius of curvature of convex surface", "Radius of curvature of concave surface",
       "Specific rotation of liquids", "Thickness of thin plates"),
  ["C"],
  p("Spherometer cannot measure specific rotation of liquids."))

q(4, "Motion in a Plane",
  p(r"Position of an ant (S in metres) moving in Y-Z plane is given by \(S = 2t^2\hat{j} + 5\hat{k}\) (where t is in second). The magnitude and direction of velocity of the ant at t = 1 s will be :"),
  opts("4 m/s in y-direction", "9 m/s in z-direction", "16 m/s in y-direction", "4 m/s in x-direction"),
  ["A"],
  p(r"\(\vec{v} = \frac{d\vec{s}}{dt}\)",
    r"\(\vec{v} = 4t\hat{j}\)",
    "At t = 1 s",
    r"\(\vec{v} = 4\hat{j}\)"))

at(2)

q(5, "Electrostatic Potential and Capacitance",
  p(r"An electric charge \(10^{-6}\) μC is placed at origin (0, 0) m of X – Y co-ordinate system. Two points P and Q are situated at \(\left(\sqrt{3}, \sqrt{3}\right)\) m and \(\left(\sqrt{6}, 0\right)\) m respectively. The potential difference between the points P and Q will be :"),
  opts(r"\(\sqrt{6}\) V", "0 V", "3 V", r"\(\sqrt{3}\) V"),
  ["B"],
  p(r"\(V = \frac{KQ}{r}\)",
    r"at P : \(r_1 = \sqrt{6}\)",
    r"at Q : \(r_2 = \sqrt{6}\)",
    r"\(\therefore V_P = V_Q\)",
    r"\(\Rightarrow \Delta V = 0\)"))

q(6, "Moving Charges and Magnetism",
  p(r"A proton moving with a constant velocity passes through a region of space without any change in its velocity. If \(\vec{E}\) and \(\vec{B}\) represent the electric and magnetic fields respectively, then the region of space may have :",
    r"(A) E = 0, B = 0",
    r"(B) E = 0, B \(\ne\) 0",
    r"(C) E \(\ne\) 0, B = 0",
    r"(D) E \(\ne\) 0, B \(\ne\) 0",
    "Choose the most appropriate answer from the options given below :"),
  opts("(A), (C) and (D) only", "(A), (B) and (C) only", "(A), (B) and (D) only", "(B), (C) and (D) only"),
  ["C"],
  p("For constant velocity, net force on charge particle should be zero.",
    "That is possible for A, B and D."))

q(7, "Atoms",
  p("The radius of third stationary orbit of electron for Bohr’s atom is R. The radius of fourth stationary orbit will be :"),
  opts(r"\(\frac{16}{9}R\)", r"\(\frac{9}{16}R\)", r"\(\frac{4}{3}R\)", r"\(\frac{3}{4}R\)"),
  ["A"],
  p("For 3<sup>rd</sup> orbit",
    r"\(R = r_0\frac{(3)^2}{Z}\)",
    r"\(R' = r_0\frac{(4)^2}{Z}\)",
    r"\(\therefore R' = \left(\frac{16}{9}\right)R\)"))

q(8, "Kinetic Theory",
  p(r"The average kinetic energy of a monoatomic molecule is 0.414 eV at temperature : (Use \(K_B = 1.38 \times 10^{-23}\) J/mol-K)"),
  opts("3000 K", "3200 K", "1500 K", "1600 K"),
  ["B"],
  p(r"\(E = \frac{3}{2}K_BT\)",
    r"\(0.414 \times 1.6 \times 10^{-19} = \frac{3}{2} \times 1.38 \times 10^{-23}\ T\)",
    "T = 3200 K"))

q(9, "Current Electricity",
  p("A wire of resistance R and length L is cut into 5 equal parts. If these parts are joined parallely, then resultant resistance will be :"),
  opts(r"\(\frac{1}{5}R\)", r"\(\frac{1}{25}R\)", "5R", "25R"),
  ["B"],
  p(r"Resistance of each part \(= \frac{R}{5}\)",
    r"\(\therefore R_{eq} = \left(\frac{1}{5}\right)\left(\frac{R}{5}\right) = \frac{R}{25}\)"))

at(3)

q(10, "Electromagnetic Induction",
  p("A rectangular loop of length 2.5 m and width 2 m is placed at 60° to a magnetic field of 4T. The loop is removed from the field in 10 s. The average emf induced in the loop during this time is :"),
  opts("+2 V", "–2 V", "–1 V", "+1 V"),
  ["D"],
  p(r"\(E_{avg} = -\frac{\Delta\phi}{\Delta t}\)",
    r"\(\Delta\phi = -BA\cos 60^\circ\)",
    r"\(= -4 \times 2.5 \times 2 \times \frac{1}{2}\)",
    "= –10",
    r"\(E_{avg} = \frac{+10}{10} = 1\) V"))

q(11, "Laws of Motion",
  p(r"A train is moving with a speed of 12 m/s on rails which are 1.5 m apart. To negotiate a curve of radius 400 m, the height by which the outer rail should be raised with respect to the inner rail is (Given g = 10 m/s<sup>2</sup>)"),
  opts("4.8 cm", "4.2 cm", "6.0 cm", "5.4 cm"),
  ["D"],
  p(r"\(\tan\theta = \frac{v^2}{rg} = \frac{h}{w}\)",
    r"\(\therefore h = \frac{v^2}{rg}w\)",
    r"\(= \frac{(12)^2 \times 1.5}{400 \times 10}\)",
    "= 0.054 m",
    "= 5.4 cm"))

q(12, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following circuits is reverse-biased?"),
  opts(img(12, 3, (216, 1010, 385, 1078), "+2 V terminal, resistor, then diode pointing towards ground"),
       img(12, 3, (730, 985, 962, 1182), "+2 V connected to the anode of a diode whose cathode goes through resistor R to –10 V"),
       img(12, 3, (215, 1172, 400, 1372), "ground connected to the anode of a diode whose cathode goes through a resistor to –5 V"),
       img(12, 3, (730, 1238, 1005, 1302), "+2 V connected to the anode of a diode whose cathode goes through a resistor to +4 V")),
  ["D"],
  p(r"For reverse bias \(V_P \lt V_N\), that is true for option (4)"))

at(4)

q(13, "Ray Optics and Optical Instruments",
  p(r"If the refractive index of the material of a prism is \(\cot\left(\frac{A}{2}\right)\), where A is the angle of prism then angle of minimum deviation will be -"),
  opts(r"\(\frac{\pi}{2} - 2A\)", r"\(\pi - 2A\)", r"\(\frac{\pi}{2} - A\)", r"\(\pi - A\)"),
  ["B"],
  p("For minimum deviation",
    r"\(\mu = \frac{\sin\frac{(\delta + A)}{2}}{\sin\left(\frac{A}{2}\right)} = \cot\left(\frac{A}{2}\right)\)",
    r"\(\delta = \pi - 2A\)"))

q(14, "Work, Energy and Power",
  p("Two bodies of mass 4 g and 25 g are moving with equal kinetic energies. The ratio of magnitude of their linear momentum is"),
  opts("5 : 4", "2 : 5", "3 : 5", "4 : 5"),
  ["B"],
  p(r"\(K = \frac{P^2}{2m}\)",
    r"\(\frac{P_1^2}{2m_1} = \frac{P_2^2}{2m_2}\)",
    r"\(\frac{P_1}{P_2} = \sqrt{\frac{m_1}{m_2}} = \frac{2}{5}\)"))

q(15, "Current Electricity",
  p(r"A wire of length 10 cm and radius \(\sqrt{7} \times 10^{-4}\) m is connected across the right gap of a meter bridge. When a resistance of 4.5 Ω is connected on the left gap by using a resistance box, the balance length is found to be at 60 cm from the left end. If the resistivity of the wire is R × 10<sup>–7</sup> Ω m, then value of R is"),
  opts("35", "63", "70", "66"),
  ["D"],
  p(r"\(\frac{4.5}{60} = \frac{S}{40}\)",
    r"\(\therefore S = 3\ \Omega = \frac{\rho\ell}{A}\)",
    r"\(\rho = \frac{SA}{\ell} = 66 \times 10^{-7}\)",
    r"\(\therefore R = 66\)"))

q(16, "Gravitation",
  p("The acceleration due to gravity on the surface of earth is g. If the diameter of earth reduces to half of its original value and mass remains constant, then acceleration due to gravity on the surface of earth would be :"),
  opts("4g", r"\(\frac{g}{4}\)", "2g", r"\(\frac{g}{2}\)"),
  ["A"],
  p(r"\(\because g = \frac{GM}{R^2}\)",
    r"If \(R' = \frac{R}{2}\)",
    r"\(\Rightarrow g' = 4g\)"))

at(5)

q(17, "Laws of Motion",
  p("A body of mass 1000 kg is moving horizontally with a velocity 6 m/s. If 200 kg extra mass is added, the final velocity (in m/s) is:"),
  opts("3", "2", "5", "6"),
  ["C"],
  p("By conservation of momentum",
    r"\(1000 \times 6 = 1200 \times V\)",
    r"\(\Rightarrow V = 5\) m/s"))

q(18, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave propagating in x-direction is described by \(E_y = (200\ \text{Vm}^{-1})\sin[1.5 \times 10^7 t - 0.05x]\); The intensity of the wave is: (Use \(\varepsilon_0 = 8.85 \times 10^{-12}\ \text{C}^2\text{N}^{-1}\text{m}^{-2}\))"),
  opts(r"26.6 Wm<sup>–2</sup>", r"35.4 Wm<sup>–2</sup>", r"53.1 Wm<sup>–2</sup>", r"106.2 Wm<sup>–2</sup>"),
  ["C"],
  p(r"\(I = \frac{1}{2}\varepsilon_0 E_0^2 C\)",
    r"\(= \frac{1}{2} \times 8.85 \times 10^{-12} \times (200)^2 \times (3 \times 10^8)\)",
    r"\(= 53.1\ \text{W m}^{-2}\)"))

q(19, "Units and Measurement",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> Planck’s constant and angular momentum have same dimensions.",
    "<strong>Statement (II):</strong> Linear momentum and moment of force have same dimensions.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["A"],
  p(r"\([h] = [ML^2T^{-1}]\)",
    r"\([L] = [ML^2T^{-1}]\)",
    r"\([P] = [MLT^{-1}]\)",
    r"\([FL] = [MLT^{-2}] \times [L] = [ML^2T^{-2}]\)"))

q(20, "Dual Nature of Radiation and Matter",
  p("A convex lens of focal length 40 cm forms an image of an extended source of light on a photoelectric cell. A current I is produced. The lens is replaced by another convex lens having the same diameter but focal length 20 cm. The photoelectric current now is:"),
  opts("4I", "I", r"\(\frac{I}{2}\)", "2I"),
  ["B"],
  p("As the diameter is same, amount of incident energy on cell is same, number of photons will be same.",
    r"\(\therefore I' = I\)"))

q(21, "Motion in a Plane",
  p(r"A particle starts from origin at t = 0 with a velocity \(5\hat{i}\) m/s and moves in x-y plane under action of a force which produces a constant acceleration of \((3\hat{i} + 2\hat{j})\) m/s<sup>2</sup>. If the x-coordinate of the particle at that instant is 84 m, then the speed of the particle at this time is \(\sqrt{\alpha}\) m/s. The value of α is _______."),
  [],
  {"value": 673, "tolerance": 0},
  p(r"\(x = 5t + \frac{1}{2} \times 3t^2 = 84\)",
    r"\(\therefore t = 6\) s",
    r"\(\vec{v} = 5\hat{i} + 6(3\hat{i} + 2\hat{j})\)",
    r"\(\vec{v} = 23\hat{i} + 12\hat{j}\)",
    r"\(v = \sqrt{673}\)"))

at(6)

q(22, "Moving Charges and Magnetism",
  p(r"Two long, straight wires carry equal currents in opposite directions as shown in figure. The separation between the wires is 5.0 cm. The magnitude of the magnetic field at a point P midway between the wires is ______ μT. (Given: \(\mu_0 = 4\pi \times 10^{-7}\ \text{TmA}^{-1}\))",
    img(22, 6, (505, 410, 715, 578), "two vertical wires, left carrying 10 A upward, right carrying 10 A downward, point P midway between them")),
  [],
  {"value": 160, "tolerance": 0},
  p(r"\(B = 2 \times \frac{\mu_0 i}{2\pi\left(\frac{d}{2}\right)} = 160 \times 10^{-6}\) T"))

q(23, "Mechanical Properties of Solids",
  p(r"If average depth of an ocean is 4000 m and the bulk modulus of water is \(2 \times 10^9\ \text{Nm}^{-2}\), then fractional compression \(\frac{\Delta V}{V}\) of water at the bottom of ocean is \(\alpha \times 10^{-2}\). The value of α is __________. (Given, g = 10 ms<sup>–2</sup>, ρ = 1000 kg m<sup>–3</sup>)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(B = -\frac{\Delta P}{\left(\frac{\Delta V}{V}\right)}\)",
    r"\(\therefore -\frac{\Delta V}{V} = \frac{1000 \times 10 \times 4000}{2 \times 10^9} = 2 \times 10^{-2}\)"))

q(24, "System of Particles and Rotational Motion",
  p("Four particles each of mass 1 kg are placed at four corners of a square of side 2 m. Moment of inertia of system about an axis perpendicular to its plane and passing through one of its vertex is _______ kgm<sup>2</sup>."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(I = 2(Ma^2) + M(\sqrt{2}a)^2\)",
    r"\(I = 4Ma^2\)",
    r"\(= 4 \times 1 \times 4 = 16\)"))

q(25, "Electric Charges and Fields",
  p(r"A thin metallic wire having cross sectional area of 10<sup>–4</sup> m<sup>2</sup> is used to make a ring of radius 30 cm. A positive charge of 2π C is uniformly distributed over the ring, while another positive charge of 30 pC is kept at the centre of the ring. The tension in the ring is _______ N; provided that the ring does not get deformed (neglect the influence of gravity).",
    r"(given, \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\) SI units)"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(25, 7, (470, 155, 760, 392), "element of ring subtending angle dθ at charge Q1 at the centre, with tensions T at both ends and electric force Fe outward"),
    r"\(2T\sin\frac{d\theta}{2} = \frac{kQ_1}{r^2} \times \lambda r\,d\theta\)",
    r"\(\because \left(\lambda = \frac{Q_2}{2\pi r}\right)\)",
    r"\(T = \frac{kQ_1Q_2}{r^2\,2\pi} = 3\) N"),
  note="Solution corrected: the source's force on the element omitted the charge density λ.")

at(7)

q(26, "Oscillations",
  p(r"A particle executes simple harmonic motion with an amplitude of 4 cm. At the mean position, velocity of the particle is 10 cm/s. The distance of the particle from the mean position when its speed becomes 5 cm/s is \(\sqrt{\alpha}\) cm, where α = __________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(\Rightarrow v = \omega A\sqrt{1 - \frac{x^2}{A^2}}\)",
    r"\(\Rightarrow 5 = 10\sqrt{1 - \frac{x^2}{4^2}}\)",
    r"\(\Rightarrow \frac{1}{4} = 1 - \frac{x^2}{4^2}\)",
    r"\(\Rightarrow x = \sqrt{\frac{3}{4} \times 4^2} = \sqrt{12}\) cm"))

q(27, "Ray Optics and Optical Instruments",
  p(r"Two immiscible liquids of refractive indices \(\frac{8}{5}\) and \(\frac{3}{2}\) respectively are put in a beaker as shown in the figure. The height of each column is 6 cm. A coin is placed at the bottom of the beaker. For near normal vision, the apparent depth of the coin is \(\frac{\alpha}{4}\) cm. The value of α is __________.",
    img(27, 7, (430, 1150, 800, 1405), "beaker with an upper 6 cm layer of refractive index 3/2 over a lower 6 cm layer of refractive index 8/5, coin at the bottom")),
  [],
  {"value": 31, "tolerance": 0},
  p(r"Apparent depth \(= \frac{d_1}{\mu_1} + \frac{d_2}{\mu_2}\)",
    r"\(= \frac{6}{\left(\frac{3}{2}\right)} + \frac{6}{\left(\frac{8}{5}\right)} = \frac{31}{4}\)"))

at(8)

q(28, "Nuclei",
  p("In a nuclear fission process, a high mass nuclide (A = 236) with binding energy 7.6 MeV/Nucleon dissociated into middle mass nuclides (A = 118), having binding energy of 8.6 MeV/Nucleon. The energy released in the process would be ________ MeV."),
  [],
  {"value": 236, "tolerance": 0},
  p(r"\(A \rightarrow 2B\)",
    r"\(\Delta E = 2 \times 118 \times 8.6 - 236 \times 7.6\)",
    r"\(\Delta E = 236\) MeV"))

q(29, "Electromagnetic Induction",
  p(r"Two coils have mutual inductance 0.002 H. The current changes in the first coil according to the relation \(i = i_0\sin\omega t\), where \(i_0\) = 5A and ω = 50π rad/s. The maximum value of emf in the second coil is \(\frac{\pi}{\alpha}\) V. The value of α is _________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\phi_2 = Mi_1\)",
    r"\(|E| = \left|\frac{d\phi_2}{dt}\right| = Mi_0\omega\cos\omega t\)",
    r"\(E_{max} = Mi_0\omega\)",
    r"\(= 0.002 \times 5 \times 50\pi\)",
    r"\(= 0.5\pi\)"))

q(30, "Current Electricity",
  p("The charge accumulated on the capacitor connected in the following circuit is _________ μC.",
    "(Given C = 150 μF)",
    img(30, 8, (410, 868, 815, 1052), "10 V battery across a bridge: from the top node R1 = 1 Ω to A and R3 = 6 Ω to B; from the bottom node R2 = 2 Ω to A and R4 = 4 Ω to B; capacitor C between A and B")),
  [],
  {"value": 400, "tolerance": 0},
  p(r"\(V_A = 10 - \frac{10}{3} = \frac{20}{3}\) V",
    r"\(V_B = 10 - 6 = 4\) V",
    r"\(V_A - V_B = \frac{8}{3}\) V",
    r"\(Q = CV_{AB} = 150 \times 10^{-6} \times \frac{8}{3} = 400\) μC"))

paper.save()
