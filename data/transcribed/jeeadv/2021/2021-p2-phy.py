"""JEE Advanced 2021 Paper 2, Physics (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "System of Particles and Rotational Motion",
  p(r"One end of a horizontal uniform beam of weight W and length L is hinged on a vertical wall at point O and its other end is supported by a light inextensible rope. The other end of the rope is fixed at point Q, at a height L above the hinge at point O. A block of weight \(\alpha W\) is attached at the point P of the beam, as shown in the figure (not to scale). The rope can sustain a maximum tension of \((2\sqrt{2})W\). Which of the following statement(s) is(are) correct?",
    img(1, 4, (440, 1010, 790, 1290), "a horizontal beam OP of length L hinged at O on a vertical wall, with a rope from the far end P to a point Q on the wall a height L above O, and a block of weight alpha W hanging at P")),
  opts(r"The vertical component of reaction force at O does <b>not</b> depend on \(\alpha\)",
       r"The horizontal component of reaction force at O is equal to W for \(\alpha = 0.5\)",
       r"The tension in the rope is 2W for \(\alpha = 0.5\)",
       r"The rope breaks if \(\alpha \gt 1.5\)"),
  ["A", "B", "D"],
  p(img(1, 5, (170, 140, 430, 270), "free-body diagram of the beam: tension T at 45 degrees at the free end, weight W at the middle, weight alpha W at the end, reaction components Nx and Ny at the hinge"),
    r"\(T\sin 45^\circ \times \ell = \left(W \times \frac{\ell}{2}\right) + (\alpha W \times \ell)\)",
    r"\(T \times \frac{\ell}{\sqrt{2}} = \left(\frac{W}{2} + \alpha W\right)\ell\)",
    r"\(T = W\left(\frac{1}{\sqrt{2}} + \sqrt{2}\alpha\right)\)",
    r"(D) To break the string \(T \gt 2\sqrt{2}W \Rightarrow W\left(\frac{1}{\sqrt{2}} + \sqrt{2}\alpha\right) \gt 2\sqrt{2}W \Rightarrow \alpha \gt \frac{3}{2}\)",
    r"(C) \(\alpha = 0.5 = 1/2\), \(T = W\left(\frac{1}{\sqrt{2}} + \sqrt{2} \times \frac{1}{2}\right) = \sqrt{2}W\)",
    r"(B) \(N_x = T\cos 45^\circ = \sqrt{2}W \times \frac{1}{\sqrt{2}} \Rightarrow N_x = W\)",
    r"(A) \(N_y + T\sin 45^\circ = W + \alpha W\), \(N_y + \frac{W}{2} + \alpha W = W + \alpha W\), \(N_y = \frac{W}{2}\). It does not depend on \(\alpha\)."))

q(2, "Waves",
  p(r"A source, approaching with speed u towards the open end of a stationary pipe of length L, is emitting a sound of frequency \(f_s\). The farther end of the pipe is closed. The speed of sound in air is v and \(f_0\) is the fundamental frequency of the pipe. For which of the following combination(s) of u and \(f_s\), will the sound reaching the pipe lead to a resonance?"),
  opts(r"\(u = 0.8v\) and \(f_s = f_0\)",
       r"\(u = 0.8v\) and \(f_s = 2f_0\)",
       r"\(u = 0.8v\) and \(f_s = 0.5f_0\)",
       r"\(u = 0.5v\) and \(f_s = 1.5f_0\)"),
  ["A", "D"],
  p(img(2, 5, (170, 920, 700, 1090), "a moving source emitting frequency fs with speed u towards the open end of a pipe closed at the far end"),
    r"The appeared frequency of the sound will be \(f' = f_s\left(\frac{v - 0}{v - u}\right)\), and for resonance, it should match with any of the natural frequencies of the closed organ pipe. The fundamental frequency of the closed organ pipe is \(f_0\), then its natural frequencies will be \(f_0, 3f_0, 5f_0, \ldots, (2n-1)f_0\).",
    "For resonance",
    r"\(f_s\left(\frac{v}{v-u}\right) = (2n-1)f_0\)",
    r"\(f_s = \left(1 - \frac{u}{v}\right)(2n-1)f_0\)",
    r"(A, B, C) \(u = 0.8v \Rightarrow f_s = (1 - 0.8)(2n-1)f_0\)",
    r"\(f_s = \frac{2n-1}{5}f_0\)",
    r"\(n=1,\ f_s = \frac{f_0}{5}\); \(n=2,\ f_s = \frac{3f_0}{5}\); \(n=3,\ f_s = \frac{5f_0}{5} = f_0\); \(n=4,\ f_s = \frac{7f_0}{5}\); \(n=5,\ f_s = \frac{9f_0}{5}\); \(n=6,\ f_s = \frac{11f_0}{5}\)",
    "So option (A) is correct, (B) and (C) are incorrect.",
    r"(D) \(u = 0.5v\)",
    r"\(f_s = (1 - 0.5)(2n-1)f_0 = \left(\frac{2n-1}{2}\right)f_0\)",
    r"\(n=1,\ f_s = \frac{f_0}{2}\); \(n=2,\ f_s = \frac{3f_0}{2} = 1.5f_0\); \(n=3,\ f_s = \frac{5f_0}{2}\)"),
  multi=True)

at(6)

q(3, "Ray Optics and Optical Instruments",
  p(r"For a prism of prism angle \(\theta = 60^\circ\), the refractive indices of the left half and the right half are, respectively, \(n_1\) and \(n_2\) (\(n_2 \ge n_1\)) as shown in the figure. The angle of incidence i is chosen such that the incident light rays will have minimum deviation if \(n_1 = n_2 = n = 1.5\). For the case of unequal refractive indices, \(n_1 = n\) and \(n_2 = n + \Delta n\) (where \(\Delta n \ll n_1\)), the angle of emergence \(e = i + \Delta e\). Which of the following statement(s) is(are) correct?",
    img(3, 6, (440, 1005, 745, 1225), "a prism of apex angle theta split by a vertical dotted line into a left half of index n1 and a right half of index n2, with a ray incident from the left at angle i")),
  opts(r"The value of \(\Delta e\) (in radians) is greater than that of \(\Delta n\)",
       r"\(\Delta e\) is proportional to \(\Delta n\)",
       r"\(\Delta e\) lies between 2.0 and 3.0 milliradians, if \(\Delta n = 2.8 \times 10^{-3}\)",
       r"\(\Delta e\) lies between 1.0 and 1.6 milliradians, if \(\Delta n = 2.8 \times 10^{-3}\)"),
  ["B", "C"],
  p(img(3, 7, (170, 115, 460, 330), "ray through the prism at minimum deviation: angle of incidence i, refraction angles r_m = 30 degrees in both halves, emergence angle e"),
    r"\(n_1 = n_2 = n = \frac{3}{2}\) for minimum deviation",
    r"\(r_m = \frac{A}{2} = \frac{60}{2} = 30^\circ\) and \(i = e = \theta\)",
    r"\(n = \frac{\sin\left(\frac{\delta_{min} + A}{2}\right)}{\sin\left(\frac{A}{2}\right)} \Rightarrow \frac{3}{2} = \frac{\sin(\theta)}{\sin\left(\frac{60}{2}\right)} \Rightarrow \sin(\theta) = \frac{3}{4},\ \cos(\theta) = \frac{\sqrt{7}}{4}\)",
    r"If \(n_1 = n = \frac{3}{2}\) and \(n_2 = n + \Delta n\), \(e = \theta + \Delta\theta\)",
    r"(1) \(\sin\theta = n\sin 30^\circ\)",
    r"\((n + \Delta n)\sin 30^\circ = (1)\sin(\theta + \Delta\theta)\)",
    r"Solving \(\frac{1}{2}(\Delta n) = \sin(\theta + \Delta\theta) - \sin\theta\)",
    r"\(\frac{\Delta n}{2} = \frac{\sin(\theta + \Delta\theta) - \sin\theta}{\Delta\theta} \times \Delta\theta\), \(\frac{d(\sin\theta)}{d\theta} = \cos\theta\)",
    r"\(\frac{\Delta n}{2} = \cos\theta\,\Delta\theta \Rightarrow \frac{\Delta n}{2} = \frac{\sqrt{7}}{4}\Delta\theta \Rightarrow \frac{\Delta n}{\Delta\theta} = \frac{\sqrt{7}}{2} = \frac{2.64}{2}\)",
    r"\(\frac{\Delta n}{\Delta\theta} = 1.34 \gt 1 \Rightarrow \Delta n \gt \Delta\theta\), so option (A) is incorrect",
    r"\(\Delta n = (1.34)\Delta\theta \Rightarrow \Delta\theta \propto \Delta n \Rightarrow\) option (B) is correct",
    r"\(\frac{\Delta n}{\Delta\theta} = \frac{\sqrt{7}}{2} \Rightarrow \frac{2.8 \times 10^{-3}}{\Delta\theta} = \frac{\sqrt{7}}{2}\)",
    r"\(\Delta\theta = \frac{5.6 \times 10^{-3}}{\sqrt{7}} = \sqrt{7} \times 0.8 \times 10^{-3}\)",
    r"\(\Delta\theta = (2.64 \times 0.8) \times 10^{-3} = 2.11 \times 10^{-3}\) rad \(\Rightarrow\) option (C) is correct"),
  multi=True)

at(8)

q(4, "Units and Measurement",
  p(r"A physical quantity \(\vec{S}\) is defined as \(\vec{S} = \frac{\vec{E} \times \vec{B}}{\mu_0}\), where \(\vec{E}\) is electric field, \(\vec{B}\) is magnetic field and \(\mu_0\) is the permeability of free space. The dimensions of \(\vec{S}\) are the same as the dimensions of which of the following quantity(ies)?"),
  opts(r"\(\frac{\text{Energy}}{\text{Charge} \times \text{Current}}\)",
       r"\(\frac{\text{Force}}{\text{Length} \times \text{Time}}\)",
       r"\(\frac{\text{Energy}}{\text{volume}}\)",
       r"\(\frac{\text{Power}}{\text{Area}}\)"),
  ["B", "D"],
  p(r"\(\vec{S} = \frac{\vec{E} \times \vec{B}}{\mu_0}\)",
    r"\(\Rightarrow \frac{\vec{E} \times \vec{B}}{\mu_0}\) is the Poynting vector and its dimension is the same as that of intensity (\(\mathrm{W/m^2}\))",
    r"Dimension \(= \frac{ML^2T^{-2}}{TL^2} \Rightarrow MT^{-3}\)",
    "<b>Alternate Solutions</b>",
    r"Dimension of electric field (E): \([E] = MA^{-1}LT^{-3}\)",
    r"Dimensions of magnetic field (B): \([B] = MA^{-1}T^{-2}\)",
    r"Dimensions of magnetic permeability (\(\mu_0\)): \([\mu_0] = MA^{-2}T^{-2}L\)",
    r"\([S] = \frac{EB}{\mu_0} = \frac{(MA^{-1}LT^{-3})(MA^{-1}T^{-2})}{MA^{-2}T^{-2}L} = MT^{-3}\)"),
  multi=True)

q(5, "Nuclei",
  p(r"A heavy nucleus N, at rest, undergoes fission \(N \to P + Q\), where P and Q are two lighter nuclei. Let \(\delta = M_N - M_P - M_Q\), where \(M_P\), \(M_Q\) and \(M_N\) are the masses of P, Q and N, respectively. \(E_P\) and \(E_Q\) are the kinetic energies of P and Q, respectively. The speeds of P and Q are \(v_P\) and \(v_Q\), respectively. If c is the speed of light, which of the following statement(s) is(are) correct?"),
  opts(r"\(E_P + E_Q = c^2\delta\)",
       r"\(E_P = \left(\frac{M_P}{M_P + M_Q}\right)c^2\delta\)",
       r"\(\frac{v_P}{v_Q} = \frac{M_Q}{M_P}\)",
       r"The magnitude of momentum for P as well as Q is \(c\sqrt{2\mu\delta}\), where \(\mu = \frac{M_P M_Q}{(M_P + M_Q)}\)"),
  ["A", "C", "D"],
  p(r"\((P_{total})_i = 0 \Rightarrow (P_{total})_f = 0\)",
    "So if the momentum of one nucleus is P in the forward direction then the momentum of the other nucleus will be P in the backward direction.",
    r"Energy released \(= (\Delta m)c^2 = \delta c^2 = KE_P + KE_Q\)",
    r"\(KE_P = \frac{P^2}{2m_P}\), \(KE_Q = \frac{P^2}{2m_Q} \Rightarrow KE_P : KE_Q = \frac{1}{m_P} : \frac{1}{m_Q} = m_Q : m_P\)",
    r"\(KE_P = \left(\frac{m_Q}{m_P + m_Q}\right)\delta c^2\)",
    r"\(KE_Q = \left(\frac{m_P}{m_P + m_Q}\right)\delta c^2\)",
    r"\(KE_P + KE_Q = \delta c^2\)",
    r"\(\frac{P^2}{2m_P} + \frac{P^2}{2m_Q} = \delta c^2\)",
    r"\(P = c\sqrt{2\left(\frac{m_P m_Q}{m_P + m_Q}\right)\delta}\)"),
  multi=True)

at(9)

q(6, "Moving Charges and Magnetism",
  p(r"Two concentric circular loops, one of radius R and the other of radius 2R, lie in the xy-plane with the origin as their common center, as shown in the figure. The smaller loop carries current \(I_1\) in the anti-clockwise direction and the larger loop carries current \(I_2\) in the clockwise direction, with \(I_2 \gt 2I_1\). \(\vec{B}(x, y)\) denotes the magnetic field at a point (x, y) in the xy-plane. Which of the following statement(s) is(are) correct?",
    img(6, 9, (470, 635, 720, 870), "two concentric circular loops in the xy-plane about the origin O, the inner of radius R carrying current I1 anticlockwise and the outer of radius 2R carrying current I2 clockwise")),
  opts(r"\(\vec{B}(x, y)\) is perpendicular to the xy-plane at any point in the plane",
       r"\(|\vec{B}(x, y)|\) depends on x and y only through the radial distance \(r = \sqrt{x^2 + y^2}\)",
       r"\(|\vec{B}(x, y)|\) is non-zero at all points for \(r \lt R\)",
       r"\(\vec{B}(x, y)\) points normally outward from the xy-plane for all the points between the two loops"),
  ["A", "B"],
  p(img(6, 9, (190, 1060, 600, 1390), "the two loops: radius R carrying i1 anticlockwise and radius 2R carrying i2 clockwise"),
    "(A) Magnetic field at the plane of the ring is perpendicular to the plane. However they bend as they move forward.",
    img(6, 10, (390, 180, 550, 365), "magnetic field lines of a current loop, perpendicular to the plane of the ring at the axis and bending outward away from it"),
    r"(B) By symmetry, we can say that \(\vec{B}\) will be the same at all the points having the same radial distance. So \(\vec{B}(x, y)\) will depend only on the radial distance \(r = \sqrt{x^2 + y^2}\).",
    img(6, 10, (320, 480, 520, 680), "two concentric circular loops showing the symmetry of the field about the centre"),
    r"(C) \((B_{net})_{centre} = \frac{\mu_0 i_2}{2(2R)} - \frac{\mu_0 i_1}{2R} = \frac{\mu_0}{4R}(i_2 - 2i_1)\). Since \(i_2 \gt 2i_1\), \(B_{net}\) at the centre will be non-zero in the \(\otimes\) direction. But at some other point, \(B_{net}\) may be zero. From the graph, it is clear that \(B_{net} = 0\) for some \(r \in (0, R)\). So option (C) is incorrect.",
    img(6, 10, (250, 845, 700, 1380), "the two loops with the direction of the field marked inside, between and outside them (dot positive, cross negative), and a graph of B against r with zero crossings for r between 0 and R"),
    r"(D) From the graph, it is clear that \(B = -\text{ve} \Rightarrow\) in \(\otimes\) direction for \(r \in (R, 2R)\). So option (D) is also incorrect."),
  multi=True)

at(11)

q(7, "Mechanical Properties of Fluids",
  p(r"A soft plastic bottle, filled with water of density 1 gm/cc, carries an inverted glass test-tube with some air (ideal gas) trapped as shown in the figure. The test-tube has a mass of 5 gm, and it is made of a thick glass of density 2.5 gm/cc. Initially the bottle is sealed at atmospheric pressure \(p_0 = 10^5\) Pa so that the volume of the trapped air is \(v_0 = 3.3\) cc. When the bottle is squeezed from outside at constant temperature, the pressure inside rises and the volume of the trapped air reduces. It is found that the test tube begins to sink at pressure \(p_0 + \Delta p\) without changing its orientation. At this pressure, the volume of the trapped air is \(v_0 - \Delta v\).",
    r"Let \(\Delta v = X\) cc and \(\Delta p = Y \times 10^3\) Pa.",
    img(7, 11, (555, 885, 705, 1235), "a plastic bottle full of water with a cap, with a small inverted glass test-tube floating near the neck"),
    "The value of X is ______."),
  opts(),
  {"value": 0.3, "tolerance": 0.01},
  p(r"As soon as the upward and downward forces on the tube are balanced, the tube will just start sinking.",
    r"\((\rho_w)(V_{tube} + V_{air})g = (m_{tube})g\)",
    r"\((2\,\mathrm{cm^3} + V_{air})g = (5\,\mathrm{gm})g\)",
    img(7, 12, (490, 225, 690, 500), "the test-tube in water with buoyant force B = rho_w (V_tube + V_air) g upward and weight mg downward"),
    r"\(V_{air} = 3\,\mathrm{cm^3}\), while the initial volume of the air was 3.3 \(\mathrm{cm^3}\) so the decrease in the volume \(\Delta V = 3.3 - 3 = 0.3\,\mathrm{cm^3}\)",
    r"\(V_{tube} = \frac{m_{tube}}{\rho_{tube}} = \frac{5\,\mathrm{gm}}{2.5\,\mathrm{gm/cm^3}} = 2\,\mathrm{cm^3}\)"))

q(8, "Mechanical Properties of Fluids",
  p(r"A soft plastic bottle, filled with water of density 1 gm/cc, carries an inverted glass test-tube with some air (ideal gas) trapped as shown in the figure. The test-tube has a mass of 5 gm, and it is made of a thick glass of density 2.5 gm/cc. Initially the bottle is sealed at atmospheric pressure \(p_0 = 10^5\) Pa so that the volume of the trapped air is \(v_0 = 3.3\) cc. When the bottle is squeezed from outside at constant temperature, the pressure inside rises and the volume of the trapped air reduces. It is found that the test tube begins to sink at pressure \(p_0 + \Delta p\) without changing its orientation. At this pressure, the volume of the trapped air is \(v_0 - \Delta v\).",
    r"Let \(\Delta v = X\) cc and \(\Delta p = Y \times 10^3\) Pa.",
    img(8, 11, (555, 885, 705, 1235), "a plastic bottle full of water with a cap, with a small inverted glass test-tube floating near the neck"),
    "The value of Y is ______."),
  opts(),
  {"value": 10, "tolerance": 0},
  p(r"As soon as the upward and downward forces on the tube are balanced, the tube will just start sinking.",
    r"\((\rho_w)(V_{tube} + V_{air})g = (m_{tube})g\)",
    r"\((2\,\mathrm{cm^3} + V_{air})g = (5\,\mathrm{gm})g\)",
    img(8, 12, (490, 225, 690, 500), "the test-tube in water with buoyant force B = rho_w (V_tube + V_air) g upward and weight mg downward"),
    r"\(V_{air} = 3\,\mathrm{cm^3}\), while the initial volume of the air was 3.3 \(\mathrm{cm^3}\) so the decrease in the volume \(\Delta V = 3.3 - 3 = 0.3\,\mathrm{cm^3}\)",
    r"\(V_{tube} = \frac{m_{tube}}{\rho_{tube}} = \frac{5\,\mathrm{gm}}{2.5\,\mathrm{gm/cm^3}} = 2\,\mathrm{cm^3}\)",
    "Since the temperature of the trapped air remains constant, PV = constant",
    r"\(\Rightarrow (P + \Delta P)(V - \Delta V) = PV\)",
    r"\(\Rightarrow \Delta P = 10 \times 10^3 = Y \times 10^3\)",
    "Y = 10"))

at(12)

q(9, "System of Particles and Rotational Motion",
  p(r"A pendulum consists of a bob of mass m = 0.1 kg and a massless inextensible string of length L = 1.0 m. It is suspended from a fixed point at height H = 0.9 m above a frictionless horizontal floor. Initially, the bob of the pendulum is lying on the floor at rest vertically below the point of suspension. A horizontal impulse P = 0.2 kg-m/s is imparted to the bob at some instant. After the bob slides for some distance, the string becomes taut and the bob lifts off the floor. The magnitude of the angular momentum of the pendulum about the point of suspension just before the bob lifts off is J kg-m<sup>2</sup>/s. The kinetic energy of the pendulum just after the lift-off is K Joules.",
    "The value of J is ______."),
  opts(),
  {"value": 0.18, "tolerance": 0.01},
  p(img(9, 13, (170, 140, 440, 290), "pendulum string of length 1 m just taut with its suspension point 0.9 m above the floor, the bob moving along the floor at V = 2 m/s"),
    r"Angular momentum about top point \(= mv \times 0.9 = 0.2 \times 0.9 \Rightarrow 0.18\ \mathrm{kg\,m^2/s}\)"))

q(10, "System of Particles and Rotational Motion",
  p(r"A pendulum consists of a bob of mass m = 0.1 kg and a massless inextensible string of length L = 1.0 m. It is suspended from a fixed point at height H = 0.9 m above a frictionless horizontal floor. Initially, the bob of the pendulum is lying on the floor at rest vertically below the point of suspension. A horizontal impulse P = 0.2 kg-m/s is imparted to the bob at some instant. After the bob slides for some distance, the string becomes taut and the bob lifts off the floor. The magnitude of the angular momentum of the pendulum about the point of suspension just before the bob lifts off is J kg-m<sup>2</sup>/s. The kinetic energy of the pendulum just after the lift-off is K Joules.",
    "The value of K is ______."),
  opts(),
  {"value": 0.16, "tolerance": 0.01},
  p(img(10, 13, (170, 140, 440, 290), "pendulum string of length 1 m just taut with its suspension point 0.9 m above the floor, the bob moving along the floor at V = 2 m/s"),
    r"Angular momentum about top point \(= mv \times 0.9 = 0.2 \times 0.9 \Rightarrow 0.18\ \mathrm{kg\,m^2/s}\)",
    "When the string gets taut an impulse is exerted by the string on the particle.",
    img(10, 13, (170, 450, 440, 630), "the taut string at angle theta to the vertical with an impulse J along it, and the velocity V resolved into V cos theta along the string and V sin theta perpendicular to it"),
    "Due to the impulse, the component of V along the string changes but the component perpendicular to it remains the same.",
    img(10, 13, (170, 680, 440, 870), "after the jerk the velocity along the string is zero (string constraint) and only the component V cos theta remains"),
    r"New velocity \(= V\cos\theta = V \times 0.9\)",
    r"So new momentum \(= 0.9 \times P_{initial} = 0.9 \times 0.2 = 0.18\)",
    r"\(KE = \frac{P^2}{2m} = \frac{(0.18)^2}{2 \times 0.1} = 0.162\) Joule"),
  note="Resonance prints the working as 0.162 J and the answer as 0.16.")

at(14)

q(11, "Alternating Current",
  p(r"In a circuit, a metal filament lamp is connected in series with a capacitor of capacitance C \(\mu\)F across a 200 V, 50 Hz supply. The power consumed by the lamp is 500 W while the voltage drop across it is 100 V. Assume that there is no inductive load in the circuit. Take rms values of the voltages. The magnitude of the phase-angle (in degrees) between the current and the supply voltage is \(\phi\). Assume, \(\pi\sqrt{3} \approx 5\).",
    "The value of C is ______."),
  opts(),
  {"value": 100, "tolerance": 0},
  p("For lamp",
    r"\(P = \frac{V^2}{R}\), \(R = \frac{100 \times 100}{500} = 20\,\Omega\)",
    r"\(i = \frac{V}{R} = \frac{100}{20} = 5\) A",
    r"\(i = \frac{V}{\sqrt{R^2 + x_c^2}}\)",
    r"\(\Rightarrow 5 = \frac{200}{\sqrt{(20)^2 + \left(\frac{1}{2\pi \times 50 \times C}\right)^2}} \Rightarrow 400 + \left(\frac{1}{100\pi C}\right)^2 = 1600 \Rightarrow \left(\frac{1}{100\pi C}\right)^2 = 1200\)",
    r"\(\Rightarrow \frac{1}{\pi^2 C^2} = 1200 \times 10^4 \Rightarrow (\pi C)^2 = \frac{1}{12} \times 10^{-6} \Rightarrow C = \frac{1}{\sqrt{12}\,\pi} \times 10^{-3}\)",
    r"\(V = \sqrt{V_c^2 + V_R^2}\), \(200 = \sqrt{V_C^2 + 100^2} \Rightarrow V_C = 100\sqrt{3}\)",
    r"\(\tan\phi = \frac{X_C}{R} = \frac{V_C}{V_R} = \frac{100\sqrt{3}}{100} = \sqrt{3}\)",
    r"\(\phi = 60^\circ\)"))

q(12, "Alternating Current",
  p(r"In a circuit, a metal filament lamp is connected in series with a capacitor of capacitance C \(\mu\)F across a 200 V, 50 Hz supply. The power consumed by the lamp is 500 W while the voltage drop across it is 100 V. Assume that there is no inductive load in the circuit. Take rms values of the voltages. The magnitude of the phase-angle (in degrees) between the current and the supply voltage is \(\phi\). Assume, \(\pi\sqrt{3} \approx 5\).",
    r"The value of \(\phi\) is ______."),
  opts(),
  {"value": 60, "tolerance": 0},
  p("For lamp",
    r"\(P = \frac{V^2}{R}\), \(R = \frac{100 \times 100}{500} = 20\,\Omega\)",
    r"\(i = \frac{V}{R} = \frac{100}{20} = 5\) A",
    r"\(i = \frac{V}{\sqrt{R^2 + x_c^2}}\)",
    r"\(\Rightarrow 5 = \frac{200}{\sqrt{(20)^2 + \left(\frac{1}{2\pi \times 50 \times C}\right)^2}} \Rightarrow 400 + \left(\frac{1}{100\pi C}\right)^2 = 1600 \Rightarrow \left(\frac{1}{100\pi C}\right)^2 = 1200\)",
    r"\(\Rightarrow \frac{1}{\pi^2 C^2} = 1200 \times 10^4 \Rightarrow (\pi C)^2 = \frac{1}{12} \times 10^{-6} \Rightarrow C = \frac{1}{\sqrt{12}\,\pi} \times 10^{-3}\)",
    r"\(V = \sqrt{V_c^2 + V_R^2}\), \(200 = \sqrt{V_C^2 + 100^2} \Rightarrow V_C = 100\sqrt{3}\)",
    r"\(\tan\phi = \frac{X_C}{R} = \frac{V_C}{V_R} = \frac{100\sqrt{3}}{100} = \sqrt{3}\)",
    r"\(\phi = 60^\circ\)"))

at(15)

PARA_13 = (r"A special metal S conducts electricity without any resistance. A closed wire loop, made of S, does not allow any change in flux through itself by inducing a suitable current to generate a compensating flux. The induced current in the loop cannot decay due to its zero resistance. This current gives rise to a magnetic moment which in turn repels the source of magnetic field or flux. Consider such a loop, of radius \(a\), with its center at the origin. A magnetic dipole of moment m is brought along the axis of this loop from infinity to a point at distance r (\(\gg\) a) from the center of the loop with its north pole always facing the loop, as shown in the figure below.",
           r"The magnitude of magnetic field of a dipole m, at a point on its axis at distance r, is \(\frac{\mu_0}{2\pi}\frac{m}{r^3}\), where \(\mu\) is the permeability of free space. The magnitude of the force between two magnetic dipoles with moments, \(m_1\) and \(m_2\), separated by a distance r on the common axis, with their north poles facing each other, is \(\frac{km_1m_2}{r^4}\), where k is a constant of appropriate dimensions. The direction of this force is along the line joining the two dipoles.")

FIG_13 = "a circular superconducting loop of radius a on the left and a magnetic dipole m on the common axis at distance r to the right, its north pole facing the loop"

q(13, "Electromagnetic Induction",
  p(*PARA_13,
    img(13, 15, (330, 265, 810, 395), FIG_13),
    r"When the dipole m is placed at a distance r from the center of the loop (as shown in the figure), the current induced in the loop will be proportional to"),
  opts(r"\(\frac{m}{r^3}\)", r"\(\frac{m^2}{r^2}\)", r"\(\frac{m}{r^2}\)", r"\(\frac{m^2}{r}\)"),
  ["A"],
  p(img(13, 15, (170, 765, 380, 830), "a superconducting loop at distance r from a bar magnet of moment m"),
    "Since it is a super conducting loop, the net flux (self flux + external flux) passing through it will remain constant.",
    r"\((\phi_{total})_i = (\phi_{total})_f\)",
    r"\(L(0) + (0)(\pi a^2) = Li - \left(\frac{\mu_0}{2\pi}\frac{m}{r^3}\right)\), here L = self inductance of the superconducting loop.",
    r"\(\Rightarrow i = \frac{\mu_0}{2\pi L}\left(\frac{m}{r^3}\right) \Rightarrow i \propto \frac{m}{r^3}\)"))

q(14, "Electromagnetic Induction",
  p(*PARA_13,
    img(14, 15, (330, 265, 810, 395), FIG_13),
    r"The work done in bringing the dipole from infinity to a distance r from the center of the loop by the given process is proportional to :"),
  opts(r"\(\frac{m}{r^5}\)", r"\(\frac{m^2}{r^5}\)", r"\(\frac{m^2}{r^6}\)", r"\(\frac{m^2}{r^7}\)"),
  ["C"],
  p(img(14, 15, (170, 765, 380, 830), "a superconducting loop at distance r from a bar magnet of moment m"),
    "Since it is a super conducting loop, the net flux (self flux + external flux) passing through it will remain constant.",
    r"\((\phi_{total})_i = (\phi_{total})_f\)",
    r"\(L(0) + (0)(\pi a^2) = Li - \left(\frac{\mu_0}{2\pi}\frac{m}{r^3}\right)\), here L = self inductance of the superconducting loop.",
    r"\(\Rightarrow i = \frac{\mu_0}{2\pi L}\left(\frac{m}{r^3}\right) \Rightarrow i \propto \frac{m}{r^3}\)",
    r"(ii) The current carrying superconducting loop will also behave like a magnet, whose magnetic dipole moment \(m_1 = NiA = (1)\left(\frac{\mu_0}{2\pi L}\frac{m}{r^3}\right) \times \pi a^2\)",
    r"\(\Rightarrow m_1 \propto \frac{m}{r^3}\)",
    "The repulsive force felt by the magnet will be",
    r"\(F = \frac{Km_1m_2}{r^4} = \frac{(K)\left(\frac{m}{r^3}\right)(m)}{r^4} \propto \frac{m^2}{r^7}\)",
    r"\(W_{ext} = -\int F\,dr = -\int \frac{m^2}{r^7}dr\)",
    r"\(W_{ext} \propto \frac{m^2}{r^6}\)"))

PARA_15 = r"A thermally insulating cylinder has a thermally insulating and frictionless movable partition in the middle, as shown in the figure below. On each side of the partition, there is one mole of an ideal gas, with specific heat at constant volume, \(C_V = 2R\). Here, R is the gas constant. Initially, each side has a volume \(V_0\) and temperature \(T_0\). The left side has an electric heater, which is turned on at very low power to transfer heat Q to the gas on the left side. As a result the partition moves slowly towards the right reducing the right side volume to \(\frac{V_0}{2}\). Consequently, the gas temperatures on the left and the right sides become \(T_L\) and \(T_R\), respectively. Ignore the changes in the temperatures of the cylinder, heater and the partition."
FIG_15 = "an insulated cylinder with a movable partition in the middle, each side at T0, V0, with an electric heater coil on the left side"

at(16)

q(15, "Thermodynamics",
  p(PARA_15,
    img(15, 16, (420, 420, 775, 585), FIG_15),
    r"The value of \(\frac{T_R}{T_0}\) is"),
  opts(r"\(\sqrt{2}\)", r"\(\sqrt{3}\)", "2", "3"),
  ["A"],
  p(img(15, 16, (215, 915, 530, 1115), "the cylinder before heating: both sides P0, T0, V0, n = 1, with the heater on the left"),
    img(15, 16, (215, 1185, 530, 1385), "the cylinder after heating: left side T_L, 3V0/2, Pf and right side V0/2, T_R, Pf"),
    r"\(C_V = \frac{f}{2}R = 2R \Rightarrow f = 4\), \(\gamma = 1 + \frac{2}{8} = 1 + \frac{2}{4} = \frac{3}{2}\)",
    "The gas of the right portion undergoes an adiabatic process so",
    r"\(T_iV_i^{\gamma-1} = T_fV_f^{\gamma-1} \Rightarrow T_0V_0^{\frac{3}{2}-1} = T_R\left(\frac{V_0}{2}\right)^{\frac{3}{2}-1}\)",
    r"\(\Rightarrow T_R = \sqrt{2}T_0 \Rightarrow \frac{T_R}{T_0} = \sqrt{2}\)"))

q(16, "Thermodynamics",
  p(PARA_15,
    img(16, 16, (420, 420, 775, 585), FIG_15),
    r"The value of \(\frac{Q}{RT_0}\) is"),
  opts(r"\(4\left(2\sqrt{2} + 1\right)\)", r"\(4\left(2\sqrt{2} - 1\right)\)", r"\(\left(5\sqrt{2} + 1\right)\)", r"\(\left(5\sqrt{2} - 1\right)\)"),
  ["B"],
  p(img(16, 16, (215, 915, 530, 1115), "the cylinder before heating: both sides P0, T0, V0, n = 1, with the heater on the left"),
    img(16, 16, (215, 1185, 530, 1385), "the cylinder after heating: left side T_L, 3V0/2, Pf and right side V0/2, T_R, Pf"),
    r"\(C_V = \frac{f}{2}R = 2R \Rightarrow f = 4\), \(\gamma = 1 + \frac{2}{8} = 1 + \frac{2}{4} = \frac{3}{2}\)",
    "The gas of the right portion undergoes an adiabatic process so",
    r"\(T_iV_i^{\gamma-1} = T_fV_f^{\gamma-1} \Rightarrow T_0V_0^{\frac{3}{2}-1} = T_R\left(\frac{V_0}{2}\right)^{\frac{3}{2}-1}\)",
    r"\(\Rightarrow T_R = \sqrt{2}T_0 \Rightarrow \frac{T_R}{T_0} = \sqrt{2}\)",
    r"Work done by the gas (2) \(= -\Delta U = -nC_V(T_f - T_i) = -(1)(2R)\left(\sqrt{2}T_0 - T_0\right) = -\left(2\sqrt{2} - 2\right)RT_0\)",
    r"So work done by the gas (1) \(= +\left(2\sqrt{2} - 2\right)RT_0\)",
    r"\(PV = nRT \Rightarrow P \propto \frac{T}{V}\)",
    r"For gas (2), T \(\to \sqrt{2}\) times, volume \(\to \frac{1}{2}\) times, so \(P \propto \frac{\sqrt{2}}{1/2} = 2\sqrt{2}\) times \(\Rightarrow P_f = 2\sqrt{2}P_0\)",
    r"So the pressure of gas (1) will also be \(2\sqrt{2}\) times and the volume of gas (1) becomes \(\frac{3}{2}\) times",
    r"\(T \propto PV \Rightarrow T \propto \left(2\sqrt{2}\left(\frac{3}{2}\right)\right) = 3\sqrt{2}\) times",
    r"\(T_L = 3\sqrt{2}\,T_0\)",
    r"\(\Delta U\) for the left gas \(= nC_V(T_f - T_i) = (1)(2R)\left(3\sqrt{2}T_0 - T_0\right) = \left(6\sqrt{2} - 2\right)RT_0\)",
    r"Heat given to gas (1) \(= W + \Delta U = \left(2\sqrt{2} - 2\right)RT_0 + \left(6\sqrt{2} - 2\right)RT_0 = 4RT_0\left(2\sqrt{2} - 1\right)\)"))

at(18)

q(17, "Current Electricity",
  p(r"In order to measure the internal resistance \(r_1\) of a cell of emf E, a meter bridge of wire resistance \(R_0 = 50\,\Omega\), a resistance \(R_0/2\), another cell of emf E/2 (internal resistance r) and a galvanometer G are used in a circuit, as shown in the figure. If the null point is found at \(\ell = 72\) cm, then the value of \(r_1\) = ___ \(\Omega\).",
    img(17, 18, (385, 225, 735, 395), "a potentiometer-type circuit: cell E with internal resistance r1 in series with a resistance R0/2 across the meter-bridge wire of length l, and a cell E/2 with internal resistance r and a galvanometer G connected from the junction to the sliding contact")),
  opts(),
  {"value": 3, "tolerance": 0},
  p(img(17, 18, (180, 480, 560, 800), "the circuit at the null point: current I through r1, R0/2 = 25 ohm and the 72 cm (36 ohm) and 28 cm (14 ohm) parts of the wire, with zero galvanometer current"),
    r"Resistance of potential wire is \(R_0 = 50\,\Omega\)",
    r"Resistance of 100 m wire \(= 50\,\Omega\)",
    r"So resistance of 72 cm wire \(= \frac{50}{100} \times 72 = 36\,\Omega\)",
    "Current",
    r"\(I = \frac{\varepsilon/2}{14\,\Omega + 25\,\Omega} = \frac{\varepsilon/2}{r_1 + 36\,\Omega}\)",
    r"\(\Rightarrow r_1 = 39 - 36 = 3\,\Omega\)"))

q(18, "Gravitation",
  p(r"The distance between two stars of masses \(3M_S\) and \(6M_S\) is 9R. Here R is the mean distance between the centers of the Earth and the Sun, and \(M_S\) is the mass of the Sun. The two stars orbit around their common center of mass in circular orbits with period nT, where T is the period of Earth's revolution around the Sun. The value of n is ___"),
  opts(),
  {"value": 9, "tolerance": 0},
  p(r"\(T = \frac{2\pi R^{3/2}}{\sqrt{GM_S}}\)",
    "For the binary star",
    r"\(T' = \frac{2\pi r^{3/2}}{\sqrt{G(M_1 + M_2)}}\)",
    r"Put \(M_1 = 3M_S\), \(M_2 = 6M_S\), \(r = 9R\)",
    r"\(T' = \frac{2\pi\, 9^{3/2}R^{3/2}}{\sqrt{G(3M_S + 6M_S)}} = \frac{2\pi\, 9^{3/2}R^{3/2}}{\sqrt{GM_S}\,9^{1/2}} = \frac{2\pi R^{3/2}\,9}{\sqrt{GM_S}}\)",
    r"\(\therefore T' = 9T\)",
    "value of n = 9"))

at(19)

q(19, "Dual Nature of Radiation and Matter",
  p(r"In a photoemission experiment, the maximum kinetic energies of photoelectrons from metals P, Q, and R are \(E_P\), \(E_Q\) and \(E_R\), respectively, and they are related by \(E_P = 2E_Q = 2E_R\). In this experiment, the same source of monochromatic light is used for metals P and Q while a different source of monochromatic light is used for the metal R. The work functions for metals P, Q and R are 4.0 eV, 4.5 eV and 5.5 eV, respectively. The energy of the incident photon used for metal R, in eV, is :"),
  opts(),
  {"value": 6, "tolerance": 0},
  p(r"\(E_0 = \phi_p + k_p = 4 + k_p\) ........(1)",
    r"\(E_0 = \phi_q + k_q = 4.5 + k_q\) ........(2)",
    r"\(E' = \phi_r + k_r\)",
    "from (1) and (2)",
    r"\(4 + k_p = 4.5 + k_q\)",
    r"\(k_p = 2k_r = 2k_q\)",
    r"\(4 + 2k_q = 4.5 + k_q\)",
    r"\(k_q = 0.5\) eV",
    r"\(k_p = 2 \times 0.5 = 1\) eV",
    r"\(k_r = \frac{k_p}{2} = \frac{1}{2} = 0.5\)",
    r"\(E = \phi_r + k_r = 5.5 + 0.5 = 6.0\) eV"))

paper.save()
