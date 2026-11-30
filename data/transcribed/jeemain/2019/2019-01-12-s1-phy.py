"""12 Jan 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"As shown in the figure, two infinitely long, identical wires are bent by \(90^\circ\) and placed in such a way that the segments LP and QM are along the x-axis, while segments PS and QN are parallel to the y-axis. If OP = OQ = 4 cm, and the magnitude of the magnetic field at O is \(10^{-4}\) T, and the two wires carry equal currents (see figure), the magnitude of the current in each wire and the direction of the magnetic field at O will be (\(\mu_0 = 4\pi \times 10^{-7}\ \text{NA}^{-2}\)) :",
    img(1, 1, (440, 560, 780, 745), "two bent wires: wire L-P-S with L to P along the x-axis and then P to S upward (parallel to y); wire N-Q-M with M to Q along the x-axis toward the left and then Q to N downward; O lies on the x-axis midway between P and Q")),
  opts("40 A, perpendicular into the page", "40 A, perpendicular out of the page",
       "20 A, perpendicular into the page", "40 A, perpendicular out of the page"),
  ["C"],
  p(img(1, 1, (430, 930, 790, 1110), "the same wires with currents i marked, P and Q each a distance d from O"),
    r"\(\vec{B}\) due to LP and MQ are zero.",
    r"\(d = 4 \times 10^{-2}\) m.",
    r"\(B = 2B'\)",
    r"\(10^{-4} = 2 \times \frac{\mu_0 i}{4\pi d}\)",
    r"\(10^{-4} = 2 \times 10^{-7} \times \frac{i}{4 \times 10^{-2}}\)",
    r"\(\Rightarrow i = 20\) A",
    "into the page"))

at(2)

q(2, "Waves",
  p(r"A person standing on an open ground hears the sound of a jet aeroplane, coming from north at an angle \(60^\circ\) with ground level. But he finds the aeroplane right vertically above his position. If v is the speed of sound, speed of the plane is :"),
  opts(r"\(\frac{\sqrt{3}}{2}\)v", r"\(\frac{2v}{\sqrt{3}}\)", "v", r"\(\frac{v}{2}\)"),
  ["D"],
  p(img(2, 2, (330, 340, 880, 650), "the aeroplane moves left along a horizontal line from B to A, with A directly above the person at O at height h; sound travels from B to O along a line at 60 degrees to the ground (30 degrees to the vertical OA); AB = x, OB = 2h over root 3 with x = h over root 3"),
    r"Let it take time from B to A",
    r"\(\therefore AB = x = v_{plane}t\) &nbsp; and &nbsp; \(OB = v_{sound} \cdot t\)",
    r"\(\Rightarrow t = \frac{x}{v_{plane}} = \frac{OB}{v_{sound}}\)",
    r"\(\Rightarrow v_{plane} = v_{sound} \cdot \frac{x}{OB}\)",
    r"\(= v \cdot \frac{h/\sqrt{3}}{2h/\sqrt{3}}\)",
    r"\(v_{plane} = \frac{v}{2}\)"))

q(3, "Kinetic Theory",
  p(r"An ideal gas occupies a volume of \(2\ \text{m}^3\) at a pressure of \(3 \times 10^6\) Pa. The energy of the gas is :"),
  opts(r"\(6 \times 10^4\) J", r"\(9 \times 10^6\) J", r"\(3 \times 10^2\) J", r"\(10^8\) J"),
  ["B"],
  p(r"\(V = 2\ \text{m}^3,\ P = 3 \times 10^6\) Pa",
    r"\(E = \frac{3}{2}PV\)",
    r"\(= \frac{3}{2} \times 3 \times 10^6 \times 2\)",
    r"\(E = 9 \times 10^6\) joule",
    "Gas is monatomic"))

at(3)

q(4, "Thermal Properties of Matter",
  p(r"A cylinder of radius R is surrounded by a cylindrical shell of inner radius R and outer radius 2R. The thermal conductivity of the material of the inner cylinder is \(K_1\) and the of the outer cylinder is \(K_2\). Assuming no loss of heat, the effective thermal conductivity of the system for heat flowing along the length of the cylinder is :"),
  opts(r"\(K_1 + K_2\)", r"\(\frac{K_1 + 3K_2}{4}\)", r"\(\frac{K_1 + K_2}{2}\)", r"\(\frac{2K_1 + 3K_2}{5}\)"),
  ["B"],
  p(img(4, 3, (180, 322, 850, 495), "a solid inner cylinder of radius R and conductivity K1 inside a cylindrical shell of outer radius 2R and conductivity K2, length l, equal to two thermal resistances R2 and R1 in parallel"),
    r"\(\frac{1}{R_{th}} = \frac{1}{R_1} + \frac{1}{R_2}\)",
    r"\(\frac{K_{eq}4\pi R^2}{\ell} = \frac{K_1\pi R^2}{\ell} + \frac{K_2 \times 3\pi R^2}{\ell}\)",
    r"\(4K_{eq} = K_1 + 3K_2\)",
    r"\(K_{eq} = \frac{K_1 + 3K_2}{4}\)"))

q(5, "Dual Nature of Radiation and Matter",
  p(r"A particle A of mass 'm' and charge 'q' is accelerated by a potential difference of 50 V. Another particle B of mass '4m' and charge 'q' is accelerated by a potential difference of 2500 V. The ratio of de-Broglie wavelengths \(\frac{\lambda_A}{\lambda_B}\) is close to :"),
  opts("4.47", "10.00", "14.14", "0.07"),
  ["C"],
  p(r"\(\lambda = \frac{h}{P} = \frac{h}{\sqrt{2mk}}\)",
    r"de Broglie wave length \(\lambda = \frac{h}{\sqrt{2mq\Delta V}}\)",
    r"\(\therefore \frac{\lambda_A}{\lambda_B} = \sqrt{\frac{m_B\Delta v_B}{m_A\Delta v_A}} = \sqrt{\frac{4m \times 2500}{m \times 50}} = \sqrt{200} = 10\sqrt{2}\)",
    r"\(\frac{\lambda_A}{\lambda_B} = 14.14\)"))

q(6, "Electromagnetic Waves",
  p(r"A light wave is incident normally on a glass slab of refractive index 1.5. If 4 % of light gets reflected and the amplitude of the electric field of the incident light is 30 V/m, then the amplitude of the electric field for the wave propagating in the glass medium will be :"),
  opts("6 V/m", "10 V/m", "30 V/m", "24 V/m"),
  ["D"],
  p(r"\(I_r = 0.96\ I_i\)",
    r"\(\frac{1}{2}\varepsilon_r\varepsilon_0 E_r^2 v = 0.96 \times \frac{1}{2}\varepsilon_0 E_i^2 c\).",
    r"\(\Rightarrow \varepsilon_r E_r^2 \frac{c}{n} = 0.96\ E_i^2 \times c\)",
    r"\(\varepsilon_r \frac{E_r^2}{\sqrt{\mu_r\varepsilon_r}} = 0.96\ E_i^2\) &nbsp; \([\because \mu_r = 1]\)",
    r"\(\Rightarrow E_r = \sqrt{\frac{0.96}{\sqrt{\varepsilon_r}}}\ E_i\) &nbsp; \(n = \sqrt{\mu_r\varepsilon_r}\)",
    r"\(E_r = \sqrt{\frac{0.96}{1.5}} \times 30\) &nbsp; \(n = \sqrt{\varepsilon_r} = 1.5\)",
    r"\(E_r = 24\) V/m."))

at(4)

q(7, "Electric Charges and Fields",
  p(r"Determine the electric dipole moment of the system of the three charges, placed on the vertices of an equilateral triangle, as shown in the figure :",
    img(7, 4, (490, 655, 740, 835), "equilateral triangle of side l with +q at the origin, +q on the x-axis and -2q at the top vertex")),
  opts(r"\(2q\ell\ \hat{j}\)", r"\((q\ell)\frac{\hat{i} + \hat{j}}{\sqrt{2}}\)", r"\(\sqrt{3}\ q\ell\ \frac{\hat{j} - \hat{i}}{\sqrt{2}}\)", r"\(-\sqrt{3}\ q\ell\ \hat{j}\)"),
  ["D"],
  p(img(7, 4, (490, 995, 740, 1170), "the -2q at the top split into two -q charges, giving two dipole moments p each pointing from a +q down toward the apex pair, at 30 degrees to the vertical axis"),
    r"\(\vec{P}_{net} = -2p\cos 30^\circ\ \hat{j}\)",
    r"\(= -2q \times \ell \times \frac{\sqrt{3}}{2}\ \hat{j}\)",
    r"\(\vec{P}_{net} = -q\ell\sqrt{3}\ \hat{j}\)"))

at(5)

q(8, "System of Particles and Rotational Motion",
  p(r"Let the moment of inertia of a hollow cylinder of length 30 cm (inner radius 10 cm and outer radius 20 cm), about its axis be I. The radius of a thin cylinder of the same mass such that its moment of inertia about its axis is also I, is :"),
  opts("16 cm", "12 cm", "14 cm", "18 cm"),
  ["A"],
  p(img(8, 5, (340, 295, 850, 570), "a hollow cylinder of length 30 cm with inner radius 10 cm and outer radius 20 cm, and a thin cylinder of mass m and radius R with moment of inertia I2 = 1/2 MR squared about its axis"),
    r"Let density of material is \(\rho\).",
    r"\(I_1 = \frac{1}{2}[\rho\pi(0.2)^2(0.3)](0.2)^2 - \frac{1}{2}[\rho\ \pi(0.1)^2\,0.3](0.1)^2\)",
    r"\(\because I_1 = I_2 \Rightarrow \frac{1}{2}\rho\pi\left[(0.2)^4 0.3 - (0.1)^4 \cdot 0.3\right] = \rho(\pi\,0.2^2 - \pi\,0.1^2)\,0.3\,R^2\)",
    r"\(\Rightarrow \left[(0.2)^2 - (0.1)^2\right]\left[0.2^2 + 0.1^2\right] = \left[0.2^2 - 0.1^2\right]2R^2\)",
    r"\(\Rightarrow 2R^2 = 0.04 + 0.01\)",
    r"\(R^2 = \frac{5}{200}\)",
    r"\(R = \frac{100}{\sqrt{10}}\) cm",
    r"\(R \approx 16\) cm"))

q(9, "Ray Optics and Optical Instruments",
  p(r"A point source of light, S is placed at distance L in front of the centre of plane mirror of width d which is hanging vertically on a wall. A man walks in front of the mirror along a line parallel to the mirror, at a distance 2L as shown below. The distance over which the man can see the image of the light source in the mirror is",
    img(9, 5, (480, 1130, 760, 1380), "a vertical plane mirror of width d on the left, a point source S at distance L from the mirror, and a vertical line at distance 2L from the mirror along which the man walks")),
  opts("d", "d/2", "3d", "2d"),
  ["C"],
  p(img(9, 6, (170, 165, 480, 400), "rays from S reflecting off the two ends of the mirror, spreading to the line at distance 2L: the visible stretch is d in the middle plus a length x above and below"),
    r"\(\tan\theta = \frac{d}{2L}\)",
    r"\(\tan\theta = \frac{d}{2L} = \frac{x}{2L}\)",
    r"\(x = d\)",
    r"The distance = \(x + d + x\)",
    r"\(= 3d\)"))

at(6)

q(10, "System of Particles and Rotational Motion",
  p(r"The position vector of the centre of mass \(\vec{r}_{cm}\) of an asymmetric uniform bar of negligible area of cross-section as shown in figure is :",
    img(10, 6, (470, 685, 750, 840), "a bent uniform bar: a horizontal segment at height L from the y-axis to x = 2L, then a vertical segment down from (2L, L) to the x-axis, then a horizontal segment along the x-axis from 2L to 3L; marks L, 2L, 3L on the x-axis")),
  opts(r"\(\vec{r}_{cm} = \frac{11}{8}L\ \hat{x} + \frac{3}{8}L\ \hat{y}\)", r"\(\vec{r}_{cm} = \frac{5}{8}L\ \hat{x} + \frac{13}{8}L\ \hat{y}\)",
       r"\(\vec{r}_{cm} = \frac{13}{8}L\ \hat{x} + \frac{5}{8}L\ \hat{y}\)", r"\(\vec{r}_{cm} = \frac{3}{8}L\ \hat{x} + \frac{11}{8}L\ \hat{y}\)"),
  ["C"],
  p(img(10, 6, (480, 990, 745, 1160), "the bar replaced by point masses: 2m at (L, L), m at (2L, L/2) and m at (2.5L, 0)"),
    r"\(\therefore \vec{r}_{cm} = x_{cm}\hat{i} + y_{cm}\hat{j}\)",
    r"\(x_{cm} = \frac{2m \times L + m \times 2L + m \times 2.5L}{4m} = \frac{6.5L}{4} = \frac{13L}{8}\)",
    r"\(y_{cm} = \frac{2m \cdot L + m\frac{L}{2} + m \cdot 0}{4m} = \frac{2.5}{4}L = \frac{5}{8}L\)",
    r"\(\therefore \vec{r}_{cm} = \frac{13}{8}L\hat{i} + \frac{5}{8}L\hat{j}\)"))

at(7)

q(11, "Current Electricity",
  p(r"The galvanometer deflection, when key \(K_1\) is closed but \(K_2\) is open, equals \(\theta_0\) (see figure). On closing \(K_2\) also and adjusting \(R_2\) to 5\(\Omega\), the deflection in galvanometer becomes \(\frac{\theta_0}{5}\). The resistance of the galvanometer is, then, given by [Neglect the internal resistance of battery] :",
    img(11, 7, (440, 235, 785, 465), "circuit: a battery with key K1 in the bottom wire, resistor R1 = 220 ohm in the left wire, and a parallel section made of the galvanometer G on one branch and key K2 in series with variable resistor R2 on the other")),
  opts(r"5 \(\Omega\)", r"25 \(\Omega\)", r"12 \(\Omega\)", r"22 \(\Omega\)"),
  ["D"],
  p(r"Let Resistance of Galvanometer is \(R_g\)",
    r"When \(K_1\) is closed",
    r"\(I_1 \propto \theta_0\)",
    r"\(\Rightarrow \frac{v}{220 + R_g} \propto \theta_0\) &nbsp;&nbsp; ......(1)",
    r"When \(K_1\) &amp; \(K_2\) both are closed \(I_2 \propto \frac{\theta_0}{5}\)",
    r"\(\frac{R_2}{R_2 + R_g} \times \frac{v}{220 + \frac{R_2R_g}{R_2 + R_g}} \propto \frac{\theta_0}{5}\) &nbsp;&nbsp; .....(2)",
    r"equation 1/2",
    r"\(\frac{\frac{v}{(220 + R_g) \times \frac{R_2 v}{220(R_2 + R_g) + R_2R_g}}}{} = \frac{\theta_0}{\frac{\theta_0}{5}} = 5\)",
    r"\(\frac{220(5 + R_g) + 5R_g}{5(220 + R_g)} = 5\)",
    r"\(\Rightarrow 220 + 45R_g = 1100 + 5R_g\)",
    r"\(40R_g = 880\)",
    r"\(R_g = 22\ \Omega\)"),
  note="The printed working has typos in its last steps (the equation for the ratio is garbled and '220 + 45 R_g = 1100 + 5 R_g' does not follow from the line above); the answer 22 ohm is correct.")

q(12, "Waves",
  p(r"A travelling harmonic wave is represented by the equation \(y(x,t) = 10^{-3}\sin(50t + 2x)\), where, x and y are in meter and t is in seconds. Which of the following is a correct statement about the wave ?"),
  opts(r"The wave is propagating along the positive x-axis with speed 100 ms\(^{-1}\)",
       r"The wave is propagating along the positive x-axis with speed 25 ms\(^{-1}\)",
       r"The wave is propagating along the negative x-axis with speed 25 ms\(^{-1}\)",
       r"The wave is propagating along the negative x-axis with speed 100 ms\(^{-1}\)"),
  ["C"],
  p(r"\(y(x,t) = 10^{-3}\sin(50t + 2x)\)",
    r"wave is propagating in \(-\)ve x axis",
    r"compare with \(\omega t + kx\)",
    r"\(\omega = 50\) &amp; \(k = 2\)",
    r"\(v = \frac{\omega}{k} = \frac{50}{2} = 25\) m/s"))

at(8)

q(13, "Work, Energy and Power",
  p(r"A simple pendulum, made of a string of length \(\ell\) and a bob of mass m, is released from a small angle \(\theta_0\). It strikes a block of mass M, kept on a horizontal surface at its lowest point of oscillations, elastically. It bounces back and goes up to an angle \(\theta_1\). Then M is given by :"),
  opts(r"\(\frac{m}{2}\left(\frac{\theta_0 + \theta_1}{\theta_0 - \theta_1}\right)\)", r"\(\frac{m}{2}\left(\frac{\theta_0 - \theta_1}{\theta_0 + \theta_1}\right)\)",
       r"\(m\left(\frac{\theta_0 + \theta_1}{\theta_0 - \theta_1}\right)\)", r"\(m\left(\frac{\theta_0 - \theta_1}{\theta_0 + \theta_1}\right)\)"),
  ["C"],
  p(img(13, 8, (170, 520, 560, 725), "a pendulum bob m released from angle theta0 swings down to strike a block M at the lowest point with speed v_i; the height of release is l0(1 - cos theta0)"),
    r"\(v_1 = \frac{m_1 - m_2}{m_1 + m_2}u_1 + \frac{2m_2}{m_1 + m_2}u_2\) &nbsp;&nbsp;&nbsp; conservation of energy \(mgh = \frac{1}{2}mv^2 \Rightarrow v = \sqrt{2gh}\)",
    r"\(v_f = \frac{m - M}{m + M}v_i\)",
    r"\(\sqrt{2g\ell(1 - \cos\theta_1)} = \left|\frac{m - M}{m + M}\right|\sqrt{2g\ell(1 - \cos\theta_0)}\)",
    r"\(-\sin\frac{\theta_1}{2} = \frac{m - M}{m + M}\sin\frac{\theta_0}{2}\)",
    r"\(-\frac{\theta_1}{\theta_0} = \frac{m - M}{m + M} \Rightarrow \frac{\theta_1}{\theta_0} = \frac{M - m}{M + m}\)",
    r"\(\frac{\theta_1 + \theta_0}{\theta_1 - \theta_0} = \frac{M}{-m}\)",
    r"\(\Rightarrow M = m\left[\frac{\theta_0 + \theta_1}{\theta_0 - \theta_1}\right]\)"))

q(14, "Experimental Skills",
  p(r"The least count of the main scale of a screw gauge is 1 mm. The minimum number of divisions on its circular scale required to measure 5 \(\mu\)m diameter of a wire is :"),
  opts("500", "100", "200", "50"),
  ["C"],
  p(r"Number of division = \(\frac{1\ \text{mm}}{5\ \mu\text{m}} = 200\)."))

at(9)

q(15, "Electromagnetic Induction",
  p(r"In the figure shown, a circuit contains two identical resistors with resistance R = 5\(\Omega\) and an inductance with L = 2mH. An ideal battery of 15 V is connected in the circuit. What will be the current through the battery long after the switch is closed ?",
    img(15, 9, (462, 200, 750, 395), "a 15 V battery with switch S in the left wire, connected across two parallel branches: an inductor L in series with a resistor R, and a single resistor R")),
  opts("6 A", "7.5 A", "3 A", "5.5 A"),
  ["A"],
  p(r"After long time inductor is short circuited.",
    img(15, 9, (180, 500, 470, 645), "the circuit with the inductor replaced by a wire: a 15 V battery across two parallel 5 ohm resistors"),
    r"Current through battery \(I = \frac{15}{5/2} = 6\) A"))

q(16, "Current Electricity",
  p(r"An ideal battery of 4 V and resistance R are connected in series in the primary circuit of a potentiometer of length 1 m and resistance 5 \(\Omega\). The value of R, to give a potential difference of 5 mV across 10 cm of potentiometer wire, is :"),
  opts(r"480 \(\Omega\)", r"495 \(\Omega\)", r"490 \(\Omega\)", r"395 \(\Omega\)"),
  ["D"],
  p(img(16, 9, (180, 975, 490, 1125), "a 4 V battery in series with resistor R and the potentiometer wire of length L = 1 m and resistance r = 5 ohm"),
    r"Voltage across potentiometer wire = 5 \(\times\) 10 mV = 50 mV",
    r"\(50 \times 10^{-3} = \frac{5}{5 + R} \times 4\)",
    r"\(400 = 5 + R\)",
    r"\(R = 395\ \Omega\)"))

at(10)

q(17, "Gravitation",
  p(r"A satellite of mass M is in a circular orbit of radius R about the centre of the earth. A meteorite of the same mass, falling towards the earth, collides with the satellite completely inelastically. The speeds of the satellite and the meteorite are the same, just before the collision. The subsequent motion of the combined body will be :"),
  opts("in the same circular orbit of radius R", "such that it escapes to infinity", "in a circular orbit of a different radius", "in an elliptical orbit"),
  ["D"],
  p(img(17, 10, (180, 370, 360, 625), "a satellite M moving to the left on a circular orbit around the earth, with a meteorite M falling vertically down at speed V onto it"),
    r"Momentum after collision = \(\sqrt{2}\,MV\)",
    r"If speed of combined mass is x",
    r"\(2Mx = \sqrt{2}\,MV\)",
    r"\(x = \frac{V}{\sqrt{2}}\)",
    r"Combined mass will move in elliptical orbit."))

q(18, "Electrostatic Potential and Capacitance",
  p(r"In the figure shown, after the switch 'S' is turned from position 'A' to position 'B', the energy dissipated in the circuit in terms of capacitance 'C' and total charge 'Q' is :",
    img(18, 10, (470, 957, 760, 1120), "a cell of emf epsilon, a capacitor C and a capacitor 3C; switch S, joined to capacitor C, can touch contact A (connecting to the cell) or contact B (connecting to the capacitor 3C)")),
  opts(r"\(\frac{1}{8}\frac{Q^2}{C}\)", r"\(\frac{5}{8}\frac{Q^2}{C}\)", r"\(\frac{3}{4}\frac{Q^2}{C}\)", r"\(\frac{3}{8}\frac{Q^2}{C}\)"),
  ["D"],
  p(img(18, 10, (180, 1245, 370, 1395), "capacitor of charge q connected to capacitor C"),
    r"Charge on capacitance",
    r"\(Q = C\varepsilon\)",
    r"Initially energy = \(\frac{Q^2}{2C}\)",
    r"When switch is changed to position B",
    img(18, 11, (180, 285, 375, 435), "capacitor C connected in a loop with capacitor 3C"),
    r"Total energy \(E_2 = \frac{Q^2}{2(4C)} = \frac{Q^2}{8C}\)",
    r"Change in energy = \(E_1 - E_2\)",
    r"\(\frac{Q^2}{2C} - \frac{Q^2}{8C} = \frac{3Q^2}{8C}\)"))

at(11)

q(19, "Thermodynamics",
  p(r"For the given cyclic process CAB as shown for a gas, the work done is :",
    img(19, 11, (450, 690, 780, 985, ), "P-V diagram, P in Pa (1 to 6) against V in m^3 (1 to 5): C at (1, 6) to A at (5, 6) horizontally, A down to B at (5, 1) vertically, and B back to C along a straight line")),
  opts("1 J", "10 J", "5 J", "30 J"),
  ["B"],
  p(r"Work done = Area of loop",
    r"\(= \frac{1}{2} \times 4 \times 5 = 10\) J"))

q(20, "Gravitation",
  p(r"A straight rod of length L extends from x = a to x = L + a. The gravitational force it exerts on a point mass 'm' at x = 0, if the mass per unit length of the rod is \(A + Bx^2\), is given by :"),
  opts(r"\(Gm\left[A\left(\frac{1}{a} - \frac{1}{a + L}\right) - BL\right]\)", r"\(Gm\left[A\left(\frac{1}{a} - \frac{1}{a + L}\right) + BL\right]\)",
       r"\(Gm\left[A\left(\frac{1}{a + L} - \frac{1}{a}\right) + BL\right]\)", r"\(Gm\left[A\left(\frac{1}{a + L} - \frac{1}{a}\right) - BL\right]\)"),
  ["B"],
  p(img(20, 12, (180, 170, 460, 270), "a rod from x = a to x = L + a with mass per unit length lambda = A + Bx^2, a small element dx at distance x from the point mass at the origin"),
    r"Force on m due to mass of small element dx is",
    r"\(df = \frac{Gm\lambda\,dx}{x^2}\)",
    r"total force = \(f = \int\frac{Gm(A + Bx^2)}{x^2}dx\)",
    r"\(f = Gm\int_a^{L+a}\frac{(A + Bx^2)}{x^2}dx\)",
    r"\(f = Gm\left[-\frac{A}{x} + Bx\right]_a^{L+a}\)",
    r"\(f = Gm\left[\frac{A}{a} - \frac{A}{(L + a)} + B(L + a - a)\right]\)",
    r"\(= Gm\left[A\left(\frac{1}{a} - \frac{1}{(L + a)}\right) + BL\right]\)"))

at(12)

q(21, "Ray Optics and Optical Instruments",
  p(r"What is the position and nature of image formed by lens combination shown in figure ? (\(f_1\), \(f_2\) are focal lengths)",
    img(21, 12, (440, 870, 770, 1040), "object O on the axis 20 cm to the left of a convex lens A of focal length +5 cm; a concave lens B of focal length -5 cm is 2 cm to the right of A")),
  opts(r"\(\frac{20}{3}\) cm from point B at right, real", "70 cm from point B at right ; real", "40 cm from point B at right ; real", "70 cm from point B at left ; virtual"),
  ["B"],
  p(img(21, 12, (180, 1165, 560, 1330), "object O 20 cm from the convex lens (f = +5 cm), with the concave lens (f = -5 cm) after it; the separation of the lenses is marked 20 cm"),
    r"Image formed by convex lens",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{v} + \frac{1}{20} = \frac{1}{5}\)",
    r"\(\frac{1}{v} = \frac{1}{5} - \frac{1}{20} = \frac{4 - 1}{20} = \frac{3}{20}\)",
    r"Image formed by A is object for lens B",
    r"\(u = +\left[\frac{20}{3} - 2\right] = +\left[\frac{14}{3}\right]\)",
    r"\(\frac{1}{v} - \frac{3}{14} = -\frac{1}{5}\)",
    r"\(\frac{1}{v} = -\frac{1}{5} + \frac{3}{14} = \frac{-14 + 15}{14 \times 5}\)",
    r"\(v = 70\) cm",
    r"70 cm from B at right and real."))

at(13)

q(22, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The output of the given logic circuit is :",
    img(22, 13, (440, 570, 790, 715), "logic circuit with inputs A and B: a NAND gate takes A and B; a second NAND gate takes A and the first gate's output; an OR gate takes B and the first gate's output; a final NAND gate takes the outputs of the second NAND and the OR gate to give Y")),
  opts(r"\(\overline{A}B\)", r"\(AB + \overline{AB}\)", r"\(A\overline{B} + \overline{A}B\)", r"\(A\overline{B}\)"),
  ["D"],
  p(img(22, 13, (180, 870, 540, 1030), "the same circuit with intermediate outputs labelled: the first NAND gives the complement of A times B, the second NAND gives x, the OR gate gives y, and the final NAND gives Z"),
    r"\(y = B + \overline{A} + \overline{B} = \overline{A} + 1 = 1\)",
    r"\(x = \overline{A} + \overline{\left(\overline{A \times B}\right)} = \overline{A} + (A \times B)\)",
    r"\(z = \overline{\left(\overline{A} + (A \times B) \times 1\right)} = A \times \overline{(A \times B)}\)",
    r"\(= A \times (\overline{A} + \overline{B})\)",
    r"\(z = A \times \overline{A} + A \times \overline{B} = A\overline{B}\)"))

at(14)

q(23, "Electrostatic Potential and Capacitance",
  p(r"There is a uniform spherically symmetric surface charge density at a distance \(R_0\) from the origin. The charge distribution is initially at rest and starts expanding because of mutual repulsion. The figure that represents best the speed V (R(t)) of the distribution as a function of its instantaneous radius R (t) is :"),
  [{"label": "A", "body": img(23, 14, (214, 181, 465, 395), "graph of V(R(t)) against R(t) starting at R0: rises from zero to a peak and then falls back toward zero")},
   {"label": "B", "body": img(23, 14, (725, 181, 970, 395), "graph of V(R(t)) against R(t) starting at R0: rises steeply from zero and flattens toward a limiting value V0")},
   {"label": "C", "body": img(23, 14, (214, 400, 465, 615), "graph of V(R(t)) against R(t) starting at R0: rises slowly at first and then ever more steeply")},
   {"label": "D", "body": img(23, 14, (725, 400, 970, 615), "graph of V(R(t)) against R(t) starting at R0: S-shaped, slow rise, then steep rise, then flattening")}],
  ["B"],
  p(img(23, 14, (180, 660, 360, 835), "a sphere of radius r carrying uniform positive surface charge Q"),
    r"\(U = \frac{kq}{2r}\)",
    r"\(\therefore\) W.F.T.",
    r"Work done by field = \(\Delta K = K_f - K_i\)",
    r"\(-(U_f - U_i) = \frac{1}{2}mV^2\)",
    r"\(\frac{1}{2}mV^2 = U_i - U_f = \frac{kq}{2R_0} - \frac{kq}{2r}\)",
    r"\(\Rightarrow V = \sqrt{\frac{k_{eq}}{m}\left(\frac{1}{R_0} - \frac{1}{r}\right)}\)",
    r"At \(t = R_0\) \(V(R_0) = 0\) ; At \(t = \infty\) \(V(\infty) = \sqrt{\frac{kq}{mR_0}}\)",
    img(23, 14, (180, 1210, 395, 1410), "graph of V against R: starts at zero at R0, rises steeply and flattens toward a dashed horizontal line (the limiting speed)")),
  note="The printed working has small typos in the symbols (V_1, V_f, '1v', 'ka'); the answer is unaffected.")

at(15)

q(24, "Current Electricity",
  p(r"In a meter bridge, the wire of length 1 m has a non-uniform cross-section such that, the variation \(\frac{dR}{d\ell}\) of its resistance R with length \(\ell\) is \(\frac{dR}{d\ell} \propto \frac{1}{\sqrt{\ell}}\). Two equal resistances are connected as shown in the figure. The galvanometer has zero deflection when the jockey is at point P. What is the length AP ?",
    img(24, 15, (470, 245, 750, 480), "meter bridge with a cell across the top, equal resistances R' in the two outer gaps, the wire AB below with jockey at point P connected through a galvanometer G to the middle of the top; AP = l and PB = 1 - l")),
  opts("0.3 m", "0.25 m", "0.35 m", "0.2 m"),
  ["B"],
  p(r"\(\frac{dR}{d\ell} = \frac{k}{\sqrt{\ell}}\)",
    r"\(R = k2\sqrt{\ell}\)",
    r"\(R = 2k\sqrt{\ell}\)",
    r"\(\therefore R_{AP} = 2k\sqrt{\ell}\)",
    r"\(\therefore R_{AB} = 2k\sqrt{\ell} = 2k\)",
    r"\(\therefore R_{PB} = 2k\sqrt{\ell} - 2\sqrt{\ell}\)",
    r"\(= 2k(1 - \sqrt{\ell})\)",
    r"\(\therefore \frac{R'}{R_{AP}} = \frac{R'}{R_{PB}}\)",
    r"\(\Rightarrow 2K(1 - \sqrt{2}) = 2k\sqrt{\ell}\)",
    r"\(1 = 2\sqrt{\ell}\)",
    r"\(\Rightarrow l = \frac{1}{4} = 0.025\) m"),
  note="The printed working has slips: R_PB should be 2k - 2k sqrt(l), the next line should read 2k(1 - sqrt(l)) = 2k sqrt(l), and 1/4 is 0.25 m, not 0.025 m. The answer 0.25 m (option 2) is correct.")

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A 100 V carrier wave is made to vary between 160 V and 40 V by a modulating signal. What is the modulation index ?"),
  opts("0.5", "0.6", "0.4", "0.3"),
  ["B"],
  p(r"\(A_C = 100\) V",
    r"\(A_C - A_m = 40\) V",
    r"\(A_m = 60\) V",
    r"\(\mu = \frac{A_m}{A_C} = \frac{60}{100} = 0.6\)"))

at(16)

q(26, "Moving Charges and Magnetism",
  p(r"A proton and an \(\alpha\)-particle (with their masses in the ratio of 1 : 4 and charges in the ratio of 1 : 2) are accelerated from rest through a potential difference V. If a uniform magnetic field (B) is set up perpendicular to their velocities, the ratio of the radii \(r_p : r_\alpha\) of the circular paths described by them will be ;"),
  opts(r"1 : \(\sqrt{3}\)", "1 : 3", r"1 : \(\sqrt{2}\)", "1 : 2"),
  ["C"],
  p(r"Radius of curvature \(R = \frac{mV}{qB} = \frac{\sqrt{2mqV}}{qB}\)",
    r"\(R \propto \sqrt{\frac{m}{q}}\)",
    r"\(\frac{R_P}{R_\alpha} = \sqrt{\frac{m(2q)}{q(4m)}} = 1 : \sqrt{2}\)"))

q(27, "Motion in a Straight Line",
  p(r"A passenger train of length 60 m travels at a speed of 80 km/hr. Another freight train of length 120 m travels at a speed of 30 km/hr. The ratio of times taken by the passenger train to completely cross the freight train when : (i) they are moving in the same direction , and (ii) in the opposite direction is :"),
  opts(r"\(\frac{25}{11}\)", r"\(\frac{3}{2}\)", r"\(\frac{11}{5}\)", r"\(\frac{5}{2}\)"),
  ["C"],
  p("Trains are moving in same direction",
    r"(passenger train of length 60 m at 80 km/h, freight train of length 120 m at 30 km/h, both in the same direction)",
    r"relative speed of passenger train = 50 km/h",
    r"\(T_1 = \frac{180}{50}\)",
    "Train are moving in opposite direction",
    r"Relative speed of train = 110 km/h",
    r"\(T_2 = \frac{180}{110}\)",
    r"\(\Rightarrow \frac{T_1}{T_2} = \frac{110}{50} = \frac{11}{5}\)"))

at(17)

q(28, "Oscillations",
  p(r"Two light identical springs of spring constant k are attached horizontally at the two ends of a uniform horizontal rod AB of length \(\ell\) and mass m. The rod is pivoted at its centre 'O' and can rotate freely in horizontal plane. The other ends of the two springs are fixed to rigid supports as shown in figure. The rod is gently pushed through a small angle and released. The frequency of resulting oscillation is :",
    img(28, 17, (420, 245, 800, 490), "a vertical rod AB pivoted at its centre O between two vertical walls; a spring joins the top end A to the right wall and a second spring joins the bottom end B to the left wall; x and y axes shown beside")),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{3k}{m}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{6k}{m}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{k}{m}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{2k}{m}}\)"),
  ["B"],
  p(img(28, 17, (180, 635, 365, 1035), "two views of the rod and springs: first at rest with pivot O and spring constant K marked, then turned through a small angle theta with half-length l/2 marked"),
    r"Compression | Expansion in spring = \(x = \frac{\ell}{2}\theta\)",
    r"Torque on rod = \((2kx) \times \frac{\ell}{2}\)",
    r"\(\tau = 2k\left(\frac{\ell}{2}\theta\right) \times \frac{\ell}{2} = \frac{k\ell^2}{2}\theta\)",
    r"\(\frac{k\ell^2}{2} = I\omega^2\)",
    r"\(\frac{k\ell^2}{2} = \frac{1}{12}m\ell^2\omega^2\)",
    r"\(\omega = \sqrt{\frac{6k}{m}}\)",
    r"\(2\pi f = \sqrt{\frac{6k}{m}}\)",
    r"\(f = \frac{1}{2\pi}\sqrt{\frac{6k}{m}}\)"))

at(18)

q(29, "Current Electricity",
  p(r"Two electric bulbs, rated at (25 W, 220 V) and (100 W, 220 V), are connected in series across a 220 V voltage source. If the 25 W and 100 W bulbs draw powers \(P_1\) and \(P_2\) respectively, then :"),
  opts(r"\(P_1 = 4\) W, \(P_2 = 16\) W", r"\(P_1 = 16\) W, \(P_2 = 4\) W", r"\(P_1 = 9\) W, \(P_2 = 16\) W", r"\(P_1 = 16\) W, \(P_2 = 9\) W"),
  ["B"],
  p(img(29, 18, (410, 555, 810, 845), "series circuit: a 220 V battery connected to a 25 W, 220 V bulb and a 100 W, 220 V bulb in series"),
    "Voltage across 25 W bulb",
    r"\(V = \frac{100}{125} \times 220 = 176\) volt",
    "voltage across 100 W bulb",
    r"\(V = \frac{25}{125} \times 220 = 44\) volt",
    "Power dissipation in 25 W bulb",
    r"\(P_1 = \frac{(176)^2}{(220)^2} \times 25 = 16\) W",
    "Power dissipation in 100 W bulb",
    r"\(P_2 = \left(\frac{44}{220}\right)^2 \times 100 = 4\) W"))

at(19)

q(30, "Atoms",
  p(r"A particle of mass m moves in a circular orbit in a central potential field \(U(r) = \frac{1}{2}kr^2\). If Bohr's quantization conditions are applied, radii of possible orbits and energy levels vary with quantum number n as :"),
  opts(r"\(r_n \propto \sqrt{n}\), \(E_n \propto n\)", r"\(r_n \propto \sqrt{n}\), \(E_n \propto \frac{1}{n}\)", r"\(r_n \propto n\), \(E_n \propto n\)", r"\(r_n \propto n^2\), \(E_n \propto \frac{1}{n^2}\)"),
  ["A"],
  p(r"\(U = \frac{1}{2}kr^2\)",
    r"Centripetal force \(F = -\frac{dU}{dr} = -\frac{1}{2}k(2r) = -kr\)",
    r"\(F = kr = \frac{mV^2}{r}\)",
    r"\(mV^2 = kr^2\)",
    r"\(mVr = \frac{nh}{2\pi} \Rightarrow V = \frac{nh}{2\pi(mr)}\)",
    r"\(\frac{m(n^2h^2)}{4\pi^2m^2r^2} = kr^2\)",
    r"\(r^4 \propto n^2 \Rightarrow r \propto \sqrt{n}\)",
    r"Energy \(\propto r^2\)",
    r"\(E \propto r^2\)",
    r"\(E \propto n\)"))

paper.save()
