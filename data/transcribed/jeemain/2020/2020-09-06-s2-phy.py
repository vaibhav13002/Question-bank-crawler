"""6 Sep 2020 Shift 2, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Moving Charges and Magnetism",
  p(r"A charged particle going around in a circle can be considered to be a current loop. A particle of mass m carrying charge q is moving in a plane with speed v under the influence of magnetic field \(\vec{B}\). The magnetic moment of this moving particle is :"),
  opts(r"\(\frac{mv^2\vec{B}}{B^2}\)", r"\(\frac{mv^2\vec{B}}{2B^2}\)", r"\(-\frac{mv^2\vec{B}}{2B^2}\)", r"\(\frac{mv^2\vec{B}}{2\pi B^2}\)"),
  ["C"],
  p(img(1, 3, (160, 440, 390, 620), "a circle with the field pointing out of the page at its centre, and a positive charge +q on the right of the circle moving upward with velocity v"),
    r"\(i = \frac{q}{T} = \frac{qv}{2\pi r}\)",
    r"\(M = i \times \pi r^2 = \frac{qv}{2\pi r} \times \pi r^2\)",
    r"\(M = \frac{1}{2}qvr\)",
    r"\(= \frac{1}{2}qv \times \frac{mv}{qB}\)",
    r"\(M = \frac{mv^2}{2B}\)",
    r"Direction of \(\vec{M}\) is opposite of \(\vec{B}\) therefore",
    r"\(\vec{M} = \frac{-mv^2\vec{B}}{2B^2}\)"))

q(2, "Work, Energy and Power",
  p(r"Particle A of mass \(m_1\) moving with velocity \((\sqrt{3}\hat{i} + \hat{j})\) ms<sup>&minus;1</sup> collides with another particle B of mass \(m_2\) which is at rest initially. Let \(\vec{v}_1\) and \(\vec{v}_2\) be the velocities of particles A and B after collision respectively. If \(m_1 = 2m_2\) and after collision \(\vec{v}_1 = (\hat{i} + \sqrt{3}\hat{j})\) ms<sup>&minus;1</sup>, the angle between \(\vec{v}_1\) and \(\vec{v}_2\) is :"),
  opts(r"105&deg;", r"15&deg;", r"&minus;45&deg;", r"60&deg;"),
  ["A"],
  p(r"\(m_1\vec{u}_1 + m_2\vec{u}_2 = m_1\vec{v}_1 + m_2\vec{v}_2\)",
    r"\(2m_2(\sqrt{3}\hat{i} + \hat{j}) + m_2 \times 0 = 2m_2(\hat{i} + \sqrt{3}\hat{j}) + m_2 \times \vec{v}_2\)",
    r"\(2\sqrt{3}\hat{i} + 2\hat{j} = 2\hat{i} + 2\sqrt{3}\hat{j} + \vec{v}_2\)",
    r"\(\vec{v}_2 = (\sqrt{3} - 1)\hat{i} - (\sqrt{3} - 1)\hat{j}\)",
    r"\(\vec{v}_1 = \hat{i} + \sqrt{3}\hat{j}\)",
    r"Angle between \(\vec{v}_1\) and \(\vec{v}_2\) is 105&deg;",
    img(2, 4, (165, 395, 475, 555), "the velocity v1 = i + root 3 j drawn at 60 degrees above the horizontal and the velocity v2 = (root 3 - 1)i - (root 3 - 1)j drawn at 45 degrees below the horizontal, both from the same point")))

at(4)

q(3, "Moving Charges and Magnetism",
  p(r"A square loop of side 2a and carrying current I is kept in xz plane with its centre at origin. A long wire carrying the same current I is placed parallel to z-axis and passing through point (0,b,0), (b &gt;&gt; a). The magnitude of torque on the loop about z-axis will be :"),
  opts(r"\(\frac{2\mu_0 I^2 a^2}{\pi b}\)", r"\(\frac{2\mu_0 I^2 a^2 b}{\pi(a^2 + b^2)}\)", r"\(\frac{\mu_0 I^2 a^2}{2\pi(a^2 + b^2)}\)", r"\(\frac{\mu_0 I^2 a^2 b}{2\pi(a^2 + b^2)}\)"),
  ["B"],
  p(img(3, 4, (165, 880, 590, 1195), "a square loop ABCD of side 2a in the xz plane about the z-axis, with current up along AD and down along BC, and a long wire carrying current i parallel to z at distance b along the y-axis"),
    "Net force acting on wire AB &amp; CD are zero",
    img(3, 5, (170, 115, 490, 385), "top view of the loop wires AD and BC seen as circles near the origin and the long wire as a circle on the right, with the forces F1 and F2 on the two wires at angle theta and the direction making angle theta' to the horizontal"),
    r"\(\tau = F_1\cos\theta \times 2a = \frac{\mu_0}{2\pi}\frac{i^2}{\sqrt{a^2 + b^2}}(2a) \times \frac{b}{\sqrt{a^2 + b^2}} \times 2a\)",
    r"\(\tau = \frac{2\mu_0 i^2 a^2 b}{\pi(a^2 + b^2)}\)"))

at(5)

q(4, "Electric Charges and Fields",
  p(r"Two identical electric point dipoles have dipole moments \(\vec{p}_1 = p\hat{i}\) and \(\vec{p}_2 = -p\hat{i}\) and are held on the x-axis at distance 'a' from each other. When released, they move along the x-axis with the direction of their dipole moments remaining unchanged. If the mass of each dipole is 'm', their speed when they are infinitely far apart is :"),
  opts(r"\(\frac{p}{a}\sqrt{\frac{3}{2\pi\epsilon_0 ma}}\)", r"\(\frac{p}{a}\sqrt{\frac{1}{2\pi\epsilon_0 ma}}\)", r"\(\frac{p}{a}\sqrt{\frac{1}{\pi\epsilon_0 ma}}\)", r"\(\frac{p}{a}\sqrt{\frac{2}{\pi\epsilon_0 ma}}\)"),
  ["B"],
  p(img(4, 5, (170, 855, 680, 910), "two dipole moment arrows on a line: p1 pointing right on the left and p2 pointing left on the right, facing each other"),
    r"\(k_i + u_i = k_f + u_f\)",
    r"\(0 - \frac{2kp_1p_2}{r^3}\cos(180^\circ) = \frac{1}{2}mv^2 + \frac{1}{2}mv^2 + 0\)",
    r"\(mv^2 = \frac{2kp_1p_2}{r^3}\)",
    r"\(\Rightarrow v = \sqrt{\frac{2kp_1p_2}{mr^3}}\)",
    r"\(p_1 = p_2 = p\) &amp; \(r = a\)",
    r"\(v = \frac{p}{a}\sqrt{\frac{1}{2\pi\epsilon_0 ma}}\)"))

at(6)

q(5, "Electromagnetic Waves",
  p(r"For a plane electromagnetic wave, the magnetic field at a point x and time t is \(\vec{B}(x,t) = [1.2 \times 10^{-7}\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{k}]\) T. The instantaneous electric field \(\vec{E}\) corresponding to \(\vec{B}\) is :"),
  opts(r"\(\vec{E}(x,t) = [36\sin(1 \times 10^3 x + 0.5 \times 10^{11}t)\hat{j}]\frac{V}{m}\)",
       r"\(\vec{E}(x,t) = [36\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{k}]\frac{V}{m}\)",
       r"\(\vec{E}(x,t) = [36\sin(1 \times 10^3 x + 1.5 \times 10^{11}t)\hat{i}]\frac{V}{m}\)",
       r"\(\vec{E}(x,t) = [-36\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{j}]\frac{V}{m}\)"),
  ["D"],
  p(r"\(E_0 = B_0 \times C = 1.2 \times 10^{-7} \times 3 \times 10^8 = 36\)",
    "As the light is propagating in x direction",
    r"&amp; \((\hat{E} \times \hat{B}) \parallel \hat{C}\)",
    r"\(\therefore\) \(\vec{E}\) should be in \(\hat{j}\) direction",
    r"So electric field \(\vec{E} = E_0\sin\), \(\vec{E}(x,t) = [-36\sin(0.5 \times 10^3 x + 1.5 \times 10^{11}t)\hat{j}]\frac{V}{m}\)"))

q(6, "Oscillations",
  p(r"When a particle of mass m is attached to a vertical spring of spring constant k and released, its motion is described by \(y(t) = y_0\sin^2\omega t\), where 'y' is measured from the lower end of unstretched spring. Then \(\omega\) is :"),
  opts(r"\(\frac{1}{2}\sqrt{\frac{g}{y_0}}\)", r"\(\sqrt{\frac{g}{y_0}}\)", r"\(\sqrt{\frac{2g}{y_0}}\)", r"\(\sqrt{\frac{g}{2y_0}}\)"),
  ["D"],
  p(r"\(y = y_0\sin^2\omega t\)",
    r"\(y = \frac{y_0}{2}(1 - \cos 2\omega t)\)",
    r"\(y - \frac{y_0}{2} = -\frac{y_0}{2}\cos 2\omega t\)",
    r"\(Y = A\cos 2\omega t\)",
    r"\(2\omega = \sqrt{\frac{k}{m}}\)",
    r"maximum displacement \(= y_0 = \frac{mg}{k}\)",
    r"\(y_0 \times (2\omega)^2 = 2g\)",
    r"\(\omega = \sqrt{\frac{g}{2y_0}}\)"),
  note="The working says the maximum displacement is y0 = mg/k, but its last step (y0 x (2 omega)^2 = 2g) needs y0 = 2mg/k; the answer is not affected.")

at(7)

q(7, "Thermal Properties of Matter",
  p(r"The rods of identical cross-section and lengths are made of three different materials of thermal conductivity \(K_1\), \(K_2\) and \(K_3\), respectively. They are joined together at their ends to make a long rod (see figure). One end of the long rod is maintained at 100&deg;C and the other at 0&deg;C (see figure). If the joints of the rod are at 70&deg;C and 20&deg;C in steady state and there is no loss of energy from the surface of the rod, the correct relationship between \(K_1\), \(K_2\) and \(K_3\) is :",
    img(7, 7, (375, 282, 805, 382), "a long rod of three equal segments of conductivities K1, K2, K3, with the left end at 100 C, the joints at 70 C and 20 C, and the right end at 0 C")),
  opts(r"\(K_1 \lt K_2 \lt K_3\)", r"\(K_1 : K_3 = 2 : 3\)", r"\(K_1 : K_2 = 5 : 2\)", r"\(K_1 \gt K_2 \gt K_3\)"),
  ["B"],
  p(r"\(K_1(100 - 70) = K_2(70 - 20) = K_3(20 - 0)\)",
    r"\(K_1 30 = K_2(50) = K_3(20)\)",
    r"\(\Rightarrow K_1 : K_2 : K_3 = 10 : 6 : 15\)",
    r"\(K_1 : K_3 = 2 : 3\)"))

q(8, "Motion in a Plane",
  p(r"When a car is at rest, its driver sees rain drops falling on it vertically. When driving the car with speed v, he sees that rain drops coming at an angle 60&deg; from the horizontal. On further increasing the speed of the car to \((1 + \beta)v\), this angle changes to 45&deg;. The value of \(\beta\) is close to :"),
  opts("0.41", "0.50", "0.73", "0.37"),
  ["C"],
  p(img(8, 7, (165, 845, 610, 1078), "a car moving right with speed v and rain falling vertically with speed Vrg; two velocity triangles with the vertical side Vrg and horizontal side -Vcar = v making 60 degrees, and -Vcar = (beta + 1)v making 45 degrees"),
    r"\(\tan 60^\circ = \frac{V_{rg}}{v}\) .......(1)",
    r"\(\tan 45^\circ = \frac{V_{rg}}{(\beta + 1)v}\) .......(2)",
    r"\(\sqrt{3}v = (\beta + 1)v\)",
    r"\(\beta = \sqrt{3} - 1 = 0.732\)"))

at(8)

q(9, "Current Electricity",
  p("In the figure shown, the current in the 10 V battery is close to :",
    img(9, 8, (510, 145, 760, 275), "a circuit with a 5 ohm resistor on top, a 10 ohm resistor in the middle branch, a 10 V battery on the right, a 20 V battery with a 2 ohm resistor on the bottom left and a 4 ohm resistor on the bottom right", level=235)),
  opts("0.42 A from positive to negative terminal", "0.71 A from positive to negative terminal",
       "0.36 A from negative to positive terminal", "0.21 A from positive to negative terminal"),
  ["D"],
  p(img(9, 8, (165, 425, 575, 640), "the same circuit with loop currents: i2 through the 5 ohm resistor, i1 + i2 down the 10 ohm resistor, and i1 upward through the 10 V battery"),
    r"\(-5i_2 - 10(i_1 + i_2) - 2i_2 + 20 = 0\)",
    r"\(-10i_1 - 17i_2 + 20 = 0\)",
    r"\(-10 + 4i_1 + 10(i_1 + i_2) = 0\)",
    r"\(14i_1 + 10i_2 + 10 = 0\)",
    r"\(10i_1 + 17i_2 = 20 \rightarrow \times 10\)",
    r"\(14i_1 + 10i_2 = 10 \rightarrow 17\)",
    r"\(-138i_1 = 30\)",
    r"\(i_1 = -\frac{30}{138} = -0.217\)",
    r"\(i_1\) is negative, it means current flows from positive to negative terminal"))

q(10, "Mechanical Properties of Fluids",
  p(r"A fluid is flowing through a horizontal pipe of varying cross-section, with v ms<sup>&minus;1</sup> at a point where the pressure is P Pascal. At another point where pressure \(\frac{P}{2}\) Pascal its speed is V ms<sup>&minus;1</sup>. If the density of the fluid is \(\rho\) kg-m<sup>&minus;3</sup> and the flow is streamline, then V is equal to"),
  opts(r"\(\sqrt{\frac{P}{2\rho} + v^2}\)", r"\(\sqrt{\frac{P}{\rho} + v^2}\)", r"\(\sqrt{\frac{2P}{\rho} + v^2}\)", r"\(\sqrt{\frac{P}{\rho} + v}\)"),
  ["B"],
  p(r"\(P + \frac{1}{2}\rho v^2 = \frac{P}{2} + \frac{1}{2}\rho V^2\)",
    r"\(\frac{P}{2} + \frac{1}{2}\rho v^2 = \frac{1}{2}\rho V^2\); \(V = \sqrt{v^2 + \frac{P}{\rho}}\)"))

at(9)

q(11, "Electric Charges and Fields",
  p(r"Consider the force F on a charge 'q' due to a uniformly charged spherical shell of radius R carrying charge Q distributed uniformly over it. Which one of the following statements is true for F, if 'q' is placed at distance r from the centre of the shell ?"),
  opts(r"\(F = \frac{1}{4\pi\epsilon_0}\frac{Qq}{r^2}\) for all r", r"\(F = \frac{1}{4\pi\epsilon_0}\frac{Qq}{R^2}\) for \(r \lt R\)",
       r"\(\frac{1}{4\pi\epsilon_0}\frac{qQ}{R^2} \gt F \gt 0\) for \(r \lt R\)", r"\(F = \frac{1}{4\pi\epsilon_0}\frac{Qq}{r^2}\) for \(r \gt R\)"),
  ["D"],
  p(img(11, 9, (165, 430, 510, 640), "a uniformly positively charged spherical shell of charge +Q and a point charge q outside it at distance r from the centre"),
    r"\(E = 0,\ r \lt R\)",
    r"\(= \frac{qQ}{r^2},\ r \geq R\)",
    r"Inside \(F = 0\) and outside sphere",
    r"\(F = \frac{2Qq}{4\pi\epsilon_0 r^2}\)"),
  note="The last line of the working has a stray factor 2 (F = 2Qq/(4 pi epsilon0 r^2)); the correct force outside is Qq/(4 pi epsilon0 r^2), which is option (4).")

q(12, "Dual Nature of Radiation and Matter",
  p(r"Assuming the nitrogen molecule is moving with r.m.s. velocity at 400 K, the de-Broglie wavelength of nitrogen molecule is close to : (Given : nitrogen molecule weight : \(4.64 \times 10^{-26}\) kg, Boltzman constant : \(1.38 \times 10^{-23}\) J/K, Planck constant : \(6.63 \times 10^{-34}\) J-s)"),
  opts(r"0.34 &Aring;", r"0.44 &Aring;", r"0.20 &Aring;", r"0.24 &Aring;"),
  ["D"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mK}} = \frac{h}{\sqrt{m \times \frac{3}{2}kT}} = \frac{h}{\sqrt{3mkT}}\)",
    r"\(= \frac{6.63 \times 10^{-34}}{\sqrt{3 \times 4.64 \times 10^{-26} \times 1.38 \times 10^{-23} \times 400}} = 0.24\,\text{&Aring;}\)"))

q(13, "Laws of Motion",
  p(r"A particle moving in the xy-plane experiences a velocity dependent force \(\vec{F} = k(v_y\hat{i} + v_x\hat{j})\), where \(v_x\) and \(v_y\) are the x and y components of its velocity \(\vec{v}\). If \(\vec{a}\) is the acceleration of the particle, then which of the following statements is true for the particle ?"),
  opts(r"quantity \(\vec{v} \cdot \vec{a}\) is constant in time", r"quantity \(\vec{v} \times \vec{a}\) is constant in time",
       r"\(\vec{F}\) arises due to a magnetic field", "kinetic energy of particle is constant in time"),
  ["B"],
  p(r"\(\vec{a} = \frac{k}{m}(v_y\hat{i} + v_x\hat{j})\), so \(\frac{dv_x}{dt} = \frac{k}{m}v_y\) and \(\frac{dv_y}{dt} = \frac{k}{m}v_x\)",
    r"\(\vec{v} \times \vec{a} = (v_x a_y - v_y a_x)\hat{k} = \frac{k}{m}(v_x^2 - v_y^2)\hat{k}\)",
    r"\(\frac{d}{dt}(v_x^2 - v_y^2) = 2v_x\frac{k}{m}v_y - 2v_y\frac{k}{m}v_x = 0\)",
    r"\(\Rightarrow \vec{v} \times \vec{a}\) is constant in time",
    r"(\(\vec{v} \cdot \vec{a} = \frac{2k}{m}v_xv_y\) and the kinetic energy both change, and \(\vec{F}\) is not perpendicular to \(\vec{v}\), so it is not a magnetic force.)"),
  key="Verified on review (printed key: option 2)",
  note="The printed working treated F as k v (parallel to v), which it is not. Correct working: v x a = (k/m)(vx^2 - vy^2) k-hat and d/dt(vx^2 - vy^2) = 0, so v x a is constant, option (2), the printed key; the solution is replaced with this working.")

at(10)

q(14, "Ray Optics and Optical Instruments",
  p(r"A double convex lens has power P and same radii of curvature R of both the surfaces. The radius of curvature of a surface of a plano&ndash;convex lens made of the same material with power 1.5 P is :"),
  opts(r"\(\frac{3R}{2}\)", r"\(\frac{R}{2}\)", r"\(\frac{R}{3}\)", "2R"),
  ["C"],
  p(r"\(\frac{1}{P} = (n - 1)\left(\frac{1}{R} - \frac{1}{-R}\right)\)",
    r"\(\frac{1}{P} = (n - 1)\frac{2}{R}\) &hellip;(i)",
    r"\(\frac{1}{1.5P} = (n - 1)\left(\frac{1}{R'} - \frac{1}{\infty}\right)\) &hellip;(ii)",
    r"\(\frac{2}{3P} = \frac{n - 1}{R'}\)",
    "From (i) and (ii)",
    r"\(\frac{3}{2} = \frac{R'}{2R}\)",
    r"\(\Rightarrow R' = \frac{R}{3}\)"),
  note="The question prints the radius as r but the options and working use R; read as R.")

q(15, "Nuclei",
  p(r"Given the masses of various atomic particles \(m_p = 1.0072\) u, \(m_n = 1.0087\) u, \(m_e = 0.000548\) u, \(m_{\bar{\nu}} = 0\), \(m_d = 2.0141\) u, where p = proton, n = neutron, e = electron, \(\bar{\nu}\) = antineutrino and d = deuteron. Which of the following process is allowed by momentum and energy conservation :"),
  opts(r"\(n + p \rightarrow d + \gamma\)", r"\(p \rightarrow n + e^+ + \bar{\nu}\)",
       r"\(n + n \rightarrow\) deuterium atom (electron bound to the nucleus)", r"\(e^+ + e^- \rightarrow \gamma\)"),
  ["A"],
  None)

at(11)

q(16, "System of Particles and Rotational Motion",
  p(r"The linear mass density of a thin rod AB of length L varies from A to B as \(\lambda(x) = \lambda_0\left(1 + \frac{x}{L}\right)\), where x is the distance from A. If M is the mass of the rod then its moment of inertia about an axis passing through A and perpendicular to the rod is :"),
  opts(r"\(\frac{5}{12}ML^2\)", r"\(\frac{3}{7}ML^2\)", r"\(\frac{7}{18}ML^2\)", r"\(\frac{2}{5}ML^2\)"),
  ["C"],
  p(img(16, 11, (165, 420, 520, 495), "a thin rod from A on the left to B on the right, with x measured from A and a small element of length dx marked"),
    r"\(dm = \lambda\,dx\)",
    r"\(dI = dm \cdot x^2\)",
    r"\(= \lambda_0\left(1 + \frac{x}{L}\right)x^2\,dx\)",
    r"\(I = \lambda_0\int_0^L\left(x^2 + \frac{x^3}{L}\right)dx\)",
    r"\(= \lambda_0\left[\frac{x^3}{3} + \frac{x^4}{4L}\right]_0^L\)",
    r"\(= \lambda_0\left[\frac{L^3}{3} + \frac{L^3}{4}\right]\)",
    r"\(I = \frac{7\lambda_0 L^3}{12}\)",
    r"\(m = \int_0^L \lambda\,dx = \frac{3\lambda_0 L}{2}\)",
    r"\(\frac{I}{m} = \frac{7L^2}{12 \times \frac{3}{2}} = \frac{7L^2}{18}\)",
    r"\(\Rightarrow I = \frac{7}{18}mL^2\)"))

q(17, "Experimental Skills",
  p("A circuit to verify Ohm's law uses ammeter and voltmeter in series or parallel connected correctly to the resistor. In the circuit :"),
  opts("ammeter is always used in parallel and voltmeter is series", "ammeter is always connected in series and voltmeter in parallel",
       "Both ammeter and voltmeter must be connected in parallel", "Both ammeter and voltmeter must be connected in series"),
  ["B"],
  p("Theory Based"))

at(12)

q(18, "Kinetic Theory",
  p("In a dilute gas at pressure P and temperature T, the mean time between successive collision of a molecule varies with T as :"),
  opts(r"T", r"\(\frac{1}{\sqrt{T}}\)", r"\(\sqrt{T}\)", r"\(\frac{1}{T}\)"),
  ["B"],
  p(r"\(\tau = \frac{\lambda}{v_{rms}}\)",
    r"\(\tau \propto \frac{1}{\sqrt{T}}\)"))

q(19, "Gravitation",
  p(r"Two planets have masses M and 16M and their radii are a and 2a, respectively. The separation between the centres of the planets is 10a. A body of mass m is fired from the surface of the larger planet towards the smaller planet along the line joining their centres. For the body to be able to reach at the surface of smaller planet, the minimum firing speed needed is :"),
  opts(r"\(\frac{3}{2}\sqrt{\frac{5GM}{a}}\)", r"\(\sqrt{\frac{GM^2}{ma}}\)", r"\(2\sqrt{\frac{GM}{a}}\)", r"\(4\sqrt{\frac{GM}{a}}\)"),
  ["A"],
  p(img(19, 12, (165, 745, 565, 905), "two circles, a small one on the left and a larger one on the right, with a body on the line joining their centres moving left with speed u"),
    r"\(\frac{1}{2}mu^2 + \left[\frac{-G \times 16Mm}{2a} - \frac{GMm}{8a}\right] = 0 - \frac{G \times 16Mm}{8a} - \frac{GM \times m}{2a}\)",
    r"\(\Rightarrow u = \sqrt{\frac{45GM}{4a}}\)",
    r"\(u = \frac{3}{2}\sqrt{\frac{5GM}{a}}\)"))

q(20, "Experimental Skills",
  p(r"A student measuring the diameter of a pencil of circular cross-section with the help of a vernier scale records the following four readings 5.50 mm, 5.55 mm, 5.34 mm, 5.65 mm. The average of these four readings is 5.5375 mm and the standard deviation of the data is 0.07395 mm. The average diameter of the pencil should therefore be recorded as :"),
  opts(r"\((5.54 \pm 0.07)\) mm", r"\((5.538 \pm 0.074)\) mm", r"\((5.5375 \pm 0.0740)\) mm", r"\((5.5375 \pm 0.0739)\) mm"),
  ["A"],
  p("Least count in 0.01 mm therefore option (1) is possible."))

at(13)

q(21, "Alternating Current",
  p(r"In a series LR circuit, power of 400 W is dissipated from a source of 250 V, 50 Hz. The power factor of the circuit is 0.8. In order to bring the power factor to unity, a capacitor of value C is added in series to the L and R. Taking the value of C as \(\left(\frac{n}{3\pi}\right)\mu\)F, then value of n is ____________"),
  [],
  {"value": 400, "tolerance": 0},
  p(r"\(P = V \cdot i_{rms}\cos\phi\)",
    r"\(400 = 250 \times i_{rms} \times 0.8\)",
    r"\(i_{rms} = 2\) A",
    r"\((i_{rms})^2 \cdot R = P\)",
    r"\(4 \times R = 400 \Rightarrow R = 100\,\Omega\).",
    r"\(\cos\phi = \frac{R}{\sqrt{R^2 + X_L^2}}\)",
    r"\(0.8 = \frac{100}{\sqrt{100^2 + X_L^2}}\)",
    r"\(100^2 + X_L^2 = \left(\frac{100}{0.8}\right)^2\)",
    r"\(X_L = \sqrt{-100^2 + \left(\frac{100}{0.8}\right)^2}\)",
    r"\(X_L = 75\,\Omega\)",
    "Power factor is unity",
    r"\(X_C = X_L = 75\)",
    r"\(\frac{1}{\omega C} = 75\)",
    r"\(\Rightarrow C = \frac{1}{75 \times 2\pi \times 50} = \frac{1}{7500\pi}\) F",
    r"\(3\pi \times 2500\)",
    r"\(= \frac{1}{3\pi} \times 4 \times 10^2\ \mu\)F",
    r"\(= \frac{400}{3\pi}\,\mu\)F",
    r"\(n = 400\)"))

q(22, "Thermodynamics",
  p("An engine operates by taking a monatomic ideal gas through the cycle shown in the figure. The percentage efficiency of the engine is close to _____________",
    img(22, 14, (465, 185, 725, 410), "a rectangular cycle ABCD on a pressure-volume graph with A at (V0, P0), B at (V0, 3P0), C at (2V0, 3P0) and D at (2V0, P0); the arrows go A to B to C to D to A", level=225)),
  [],
  {"value": 19, "tolerance": 0},
  p(img(22, 14, (165, 495, 620, 780), "the pressure-volume rectangle with A at (V0, P0), B at 3P0 above A, C at (2V0, 3P0) and D at (2V0, P0), traversed A to B to C to D"),
    r"\(W = 2P_0V_0\)",
    r"\(Q_+ = W_{AB} + W_{BC}\)",
    r"\(= nC_v\Delta T_{AB} + nC_P\Delta T_{BC}\)",
    r"\(= \frac{3}{2} \times [3P_0V_0 - P_0V_0] + \frac{5}{2}[6P_0V_0 - 3P_0V_0]\)",
    r"\(= 3P_0V_0 + \frac{15}{2}P_0V_0\)",
    r"\(= \frac{21}{2}P_0V_0\)",
    r"\(\eta = \frac{W}{Q_+} = \frac{2P_0V_0}{\frac{21}{2}P_0V_0} = \frac{4}{21}\)",
    r"\(\eta\,\% = \frac{400}{21} \approx 19\)"))

at(15)

q(23, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The output characteristics of a transistor is shown in the figure. When \(V_{CE}\) is 10V and \(I_C = 4.0\) mA, then value of \(\beta_{ac}\) is _________",
    img(23, 15, (365, 185, 825, 465), "output characteristics: collector current I_C in mA (0 to 8) against V_CE in volts (0 to 14), with flat curves for base currents I_B from 10 microamperes to 60 microamperes in steps of 10", level=235)),
  [],
  {"value": 150, "tolerance": 0},
  p(r"\(\beta = \left(\frac{\Delta i_c}{\Delta i_B}\right)_{V_{CE} = 10} = 150\)"))

q(24, "Wave Optics",
  p(r"A Young's double-slit experiment is performed using monochromatic light of wavelength \(\lambda\). The intensity of light at a point on the screen, where the path difference is \(\lambda\), is K units. The intensity of light at a point where the path difference is \(\frac{\lambda}{6}\) is given by \(\frac{nK}{12}\), where n is an integer. The value of n is ___________"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(I = I_0\cos^2\frac{\phi}{2}\)",
    r"\(= k\cos^2\left(\frac{\pi}{\lambda} \times \frac{\lambda}{6}\right)\)",
    r"\(= k\cos^2\left(\frac{\pi}{6}\right)\)",
    r"\(= \frac{3k}{4} = \frac{9k}{12}\)",
    r"\(n = 9\)"))

q(25, "System of Particles and Rotational Motion",
  p(r"The centre of mass of a solid hemisphere of radius 8 cm is x cm from the centre of the flat surface. Then value of x is ___________"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(h_{cm} = \frac{3R}{8} = \frac{3 \times 8}{8} = 3\) cm"))

paper.save()
