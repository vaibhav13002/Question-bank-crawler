"""JEE Advanced 2018 Paper 2, Physics (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF; answers are Resonance's (not the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Work, Energy and Power",
  p(r"A particle of mass m is initially at rest at the origin. It is subjected to a force and starts moving along the x-axis. Its kinetic energy K changes with time as \(dK/dt = \gamma t\) where \(\gamma\) is a positive constant of appropriate dimensions. Which of the following statements is (are) true?"),
  opts("The force applied on the particle is constant", "The speed of the particle is proportional to time",
       "The distance of the particle from the origin increases linearly with time", "The force is conservative"),
  ["A", "B", "D"],
  p(r"\(mv\frac{dv}{dt} = \frac{dK}{dt} = \gamma t\)",
    r"\(v\,dv = \frac{\gamma}{m}t\,dt\)",
    r"\(\frac{v^2}{2} = \frac{\gamma}{m}\frac{t^2}{2} \Rightarrow v \propto t\)",
    r"\(\frac{dv}{dt} = \text{constant} \Rightarrow F = \text{constant}\)",
    r"\(\frac{dx}{dt} \propto t \Rightarrow x \propto t^2\)"),
  multi=True)

at(4)

q(2, "Mechanical Properties of Fluids",
  p("Consider a thin square plate floating on a viscous liquid in a large tank. The height h of the liquid in the tank is much less than the width of the tank. The floating plate is pulled horizontally with a constant velocity \\(u_0\\). Which of the following statements is (are) true?"),
  opts("The resistive force of liquid on the plate is inversely proportional to h",
       "The resistive force of liquid on the plate is independent of the area of the plate",
       r"The tangential (shear) stress on the floor of the tank increases with \(u_0\)",
       r"The tangential (shear) stress on the plate varies linearly with the viscosity \(\eta\) of the liquid"),
  ["A", "C", "D"],
  p(img(2, 4, (170, 345, 470, 465), "a plate pulled to the right with force F and velocity u0 over a liquid layer of height h and viscosity eta, resting on the fixed floor of the tank"),
    r"\(f = \eta A\frac{dv}{dy}\)",
    r"\(= \eta A\frac{u_0}{h}\)"),
  multi=True)

q(3, "Electric Charges and Fields",
  p(r"An infinitely long thin non-conducting wire is parallel to the z-axis and carries a uniform line charge density \(\lambda\). It pierces a thin non-conducting spherical shell of radius R in such a way that the arc PQ subtends an angle \(120^\circ\) at the centre O of the spherical shell, as shown in the figure. The permittivity of free space is \(\varepsilon_0\). Which of the following statements is (are) true?",
    img(3, 4, (548, 750, 768, 1080), "a vertical line charge lambda parallel to the z-axis passing through points P and Q of a circle of radius R centred at O, the arc PQ subtending 120 degrees at O")),
  opts(r"The electric flux through the shell is \(\sqrt{3}R\lambda/\varepsilon_0\)",
       "The z-component of the electric field is zero at all the points on the surface of the shell",
       r"The electric flux through the shell is \(\sqrt{2}R\lambda/\varepsilon_0\)",
       "The electric field is normal to the surface of the shell at all points"),
  ["A", "B"],
  p(r"\(Q_{enc} = \lambda\sqrt{3}\,R\)",
    r"\(\phi = \frac{Q_{enc}}{\epsilon_0} = \frac{\sqrt{3}\lambda R}{\epsilon_0}\)"),
  multi=True)

at(5)

q(4, "Ray Optics and Optical Instruments",
  p(r"A wire is bent in the shape of a right angled triangle and is placed in front of a concave mirror of focal length f, as shown in the figure. Which of the figures shown in the four options qualitatively represent(s) the shape of the image of the bent wire? (These figures are not to scale.)",
    img(4, 5, (350, 235, 830, 485), "a right-angled triangular wire with a 45 degree angle placed on the principal axis between f/2 and f in front of a concave mirror")),
  opts(img(4, 5, (205, 485, 510, 665), "a right-angled triangle image with angle alpha greater than 45 degrees at the base"),
       img(4, 5, (640, 485, 1040, 665), "a vertical dashed line then a dashed line sloping up to the left towards infinity"),
       img(4, 5, (205, 680, 585, 800), "a right-angled triangle image with angle alpha between 0 and 45 degrees"),
       img(4, 5, (640, 680, 1040, 810), "a vertical dashed line then a horizontal dashed line to the left towards infinity")),
  ["B"],
  p(img(4, 5, (170, 880, 600, 1085), "ray diagram for the concave mirror forming the image of the point P at P prime"),
    "The angle of the object is 45&deg; the focus will not be defined for all points. For small angle the answer would be 'C' but for 45&deg; best option is B"),
  note="Resonance says option C would be the answer for a small angle but picks B for the 45 degree wire.", multi=True)

q(5, "Nuclei",
  p(r"In a radioactive decay chain, \(^{232}_{90}\mathrm{Th}\) nucleus decays to \(^{212}_{82}\mathrm{Pb}\) nucleus. Let \(N_\alpha\) and \(N_\beta\) be the number of \(\alpha\) and \(\beta^-\) particles, respectively, emitted in this decay process. Which of the following statements is (are) true?"),
  opts(r"\(N_\alpha = 5\)", r"\(N_\alpha = 6\)", r"\(N_\beta = 2\)", r"\(N_\beta = 4\)"),
  ["A", "C"],
  p(r"\(^{232}_{90}\mathrm{Th} \rightarrow {}^{212}_{82}\mathrm{Pb} + x\,{}^{4}_{2}\mathrm{He} + y\,{}^{0}_{-1}\mathrm{e}\)",
    r"\(2x - y = 8\)",
    r"\(4x = 20\)"),
  multi=True)

at(6)

q(6, "Waves",
  p(r"In an experiment to measure the speed of sound by a resonating air column, a tuning fork of frequency 500 Hz is used. The length of the air column is varied by changing the level of water in the resonance tube. Two successive resonances are heard at air columns of length 50.7 cm and 83.9 cm. Which of the following statements is (are) true ?"),
  opts(r"The speed of sound determined from this experiment is 332 ms<sup>&minus;1</sup>",
       "The end correction in this experiment is 0.9 cm",
       "The wavelength of the sound wave is 66.4 cm",
       "The resonance at 50.7 cm corresponds to the fundamental harmonic"),
  ["A", "C"],
  p(r"\((2n + 1)\frac{\lambda}{4} = 50.7\ \text{cm} + e\)",
    r"\((2n + 3)\frac{\lambda}{4} = 83.9\ \text{cm} + e\)",
    r"using \(n = 1\), \(e = -0.9\) cm",
    r"\(\lambda = 66.4\) cm",
    r"\(v = f\lambda = 332\) m/s"),
  multi=True)

q(7, "Laws of Motion",
  p(r"A solid horizontal surface is covered with a thin layer of oil. A rectangular block of mass m = 0.4 kg is at rest on this surface. An impulse of 1.0 N s is applied to the block at time t = 0 so that it starts moving along the x-axis with a velocity \(v(t) = v_0 e^{-t/\tau}\), where \(v_0\) is a constant and \(\tau = 4\) s. The displacement of the block, in metres, at \(t = \tau\) is ____________. Take \(e^{-1} = 0.37\)."),
  [],
  {"value": 6.30, "tolerance": 0.01},
  p(r"\(v_0 = \frac{J}{m} = \frac{1}{0.4} = \frac{5}{2}\) m/s",
    r"\(s = v_0\int_0^{\tau} e^{-t/\tau}\,dt\)",
    r"\(= v_0\tau(1 - e^{-1})\)",
    r"\(= \left(\frac{5}{2}\right)(4)(0.63) = 6.30\) m"))

q(8, "Motion in a Plane",
  p(r"A ball is projected from the ground at an angle of \(45^\circ\) with the horizontal surface. It reaches a maximum height of 120 m and returns to the ground. Upon hitting the ground for the first time, it loses half of its kinetic energy. Immediately after the bounce, the velocity of the ball makes an angle of \(30^\circ\) with the horizontal surface. The maximum height it reaches after the bounce, in metres, is ____________."),
  [],
  {"value": 30, "tolerance": 0},
  p(img(8, 7, (170, 165, 720, 275), "a ball projected at 45 degrees reaching height H = 120 m, then bouncing with velocity v at 30 degrees to the horizontal, with components ux and uy and a new maximum height h"),
    r"\(H = \frac{u^2\sin^2 45^\circ}{2g} = \frac{u^2}{4g} = 120\) m",
    r"\(K_f = \frac{1}{2}K_i\)",
    r"\(\frac{1}{2}m(u_x^2 + u_y^2) = \frac{1}{2}\times\frac{1}{2}mu^2 \Rightarrow u_x^2 + u_y^2 = \frac{u^2}{2}\)",
    r"\(\frac{u_y}{u_x} = \tan 30^\circ = \frac{1}{\sqrt{3}} \Rightarrow u_x = \sqrt{3}\,u_y\)",
    r"\(3u_y^2 + u_y^2 = \frac{u^2}{2} \Rightarrow u_y^2 = \frac{u^2}{8}\)",
    r"\(h = \frac{u_y^2}{2g} = \frac{u^2}{16g} = \frac{1}{4}\left(\frac{u^2}{4g}\right) = \frac{H}{4} = \frac{120}{4} = 30\) m"))

at(7)

q(9, "Electric Charges and Fields",
  p(r"A particle, of mass \(10^{-3}\) kg and charge 1.0 C, is initially at rest. At time t = 0, the particle comes under the influence of an electric field \(\vec{E}(t) = E_0\sin\omega t\,\hat{i}\) where \(E_0 = 1.0\ \mathrm{NC^{-1}}\) and \(\omega = 10^3\ \mathrm{rad\,s^{-1}}\). Consider the effect of only the electrical force on the particle. Then the maximum speed, in \(\mathrm{ms^{-1}}\), attained by the particle at subsequent times is ____________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(qE_0\sin\omega t = m\frac{dv}{dt}\)",
    r"\(\int_0^v dv = \frac{qE_0}{m}\int_0^{\pi/\omega}\sin\omega t\,dt\)",
    r"\(v = \frac{qE_0}{\omega m}\left(-\cos\omega t\right)_0^{\pi/\omega}\)",
    r"\(= -\frac{qE_0}{m\omega}\left((-\cos\pi) - (-\cos 0)\right)\)",
    r"\(= \frac{2qE_0}{m\omega} = 2\) m/s"))

at(8)

q(10, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer has 50 turns and each turn has an area \(2\times10^{-4}\ \mathrm{m^2}\). The magnetic field produced by the magnet inside the galvanometer is 0.02 T. The torsional constant of the suspension wire is \(10^{-4}\ \mathrm{Nm\,rad^{-1}}\). When a current flows through the galvanometer, a full scale deflection occurs if the coil rotates by 0.2 rad. The resistance of the coil of the galvanometer is \(50\ \Omega\). This galvanometer is to be converted into an ammeter capable of measuring current in the range 0 &ndash; 1.0 A. For this purpose, a shunt resistance is to be added in parallel to the galvanometer. The value of this shunt resistance, in ohms, is ____________."),
  [],
  {"value": 5.555, "tolerance": 0.01},
  p(r"\(N = 50\)",
    r"\(A = 2\times10^{-4}\ \mathrm{m^2},\ C = 10^{-4},\ R = 50\ \Omega,\ B = 0.02\) T, \(\theta = 0.2\) rad",
    r"\(Ni\,AB = C\theta\)",
    r"\(i_g = \frac{C\theta}{NAB} = \frac{10^{-4}\times0.2}{50\times2\times10^{-4}\times0.02} = 0.1\) A",
    r"\(i_g\times G = (i - i_g)\times S\)",
    r"\(0.1\times50 = (1 - 0.1)\times S\)",
    r"\(5 = 0.9\times S\)",
    r"\(S = \frac{50}{9}\ \Omega\)"),
  key="Resonance's key prints 5.55 / 5.56 (answer 50/9 = 5.555...)")

q(11, "Mechanical Properties of Solids",
  p(r"A steel wire of diameter 0.5 mm and Young's modulus \(2\times10^{11}\ \mathrm{Nm^{-2}}\) carries a load of mass M. The length of the wire with the load is 1.0 m. A vernier scale with 10 divisions is attached to the end of this wire. Next to the steel wire is a reference wire to which a main scale, of least count 1.0 mm, is attached. The 10 divisions of the vernier scale correspond to 9 divisions of the main scale. Initially, the zero of vernier scale coincides with the zero of main scale. If the load on the steel wire is increased by 1.2 kg, the vernier scale division which coincides with a main scale division is ____________. Take \(g = 10\ \mathrm{ms^{-2}}\) and \(\pi = 3.2\)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\Delta\ell = \frac{F\ell}{Ay} = \frac{1.2\times10\times1}{\pi\left(\frac{5\times10^{-4}}{2}\right)^2\times2\times10^{11}}\)",
    "Solving this we get",
    r"\(\Delta\ell = 0.3\) mm",
    "Since least count of vernier calipers is 0.1 mm. So, third marking of vernier scale will coincide with main scale."))

at(9)

q(12, "Thermodynamics",
  p(r"One mole of a monatomic ideal gas undergoes an adiabatic expansion in which its volume becomes eight times its initial value. If the initial temperature of the gas is 100 K and the universal gas constant \(R = 8.0\ \mathrm{J\,mol^{-1}K^{-1}}\), the decrease in its internal energy, in Joule, is ____________."),
  [],
  {"value": 900, "tolerance": 0},
  p(r"\(TV^{\gamma-1} = T_f(8V)^{\gamma-1}\)",
    r"\(\Rightarrow T_f = \frac{T}{(8)^{\frac{5}{3}-1}} = \frac{T}{4}\)",
    r"\(\Delta U = nC_v\Delta T = \frac{f}{2}nR\Delta T = \frac{f}{2}\cdot1\cdot R\left(\frac{-3T}{4}\right)\)",
    r"\(= -\frac{3}{2}\times8\times\frac{3}{4}\times100 = -900\) J",
    "decrease in internal energy is 900 J."))

q(13, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric experiment a parallel beam of monochromatic light with power of 200 W is incident on a perfectly absorbing cathode of work function 6.25 eV. The frequency of light is just above the threshold frequency so that the photoelectrons are emitted with negligible kinetic energy. Assume that the photoelectron emission efficiency is 100%. A potential difference of 500 V is applied between the cathode and the anode. All the emitted electrons are incident normally on the anode and are absorbed. The anode experiences a force \(F = n\times10^{-4}\) N due to the impact of the electrons. The value of n is ____________. Mass of the electron \(m_e = 9\times10^{-31}\) kg and 1.0 eV = \(1.6\times10^{-19}\) J."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"Number of electrons emitted \(N = \frac{200\ \mathrm{W}}{6.25\ \mathrm{eV}}\)",
    r"rate of change of linear momentum of electrons \(= F = N\sqrt{2mK}\)",
    r"\(F = \frac{200}{1.6\times6.25\times10^{-19}}\times\sqrt{2\times9\times10^{-31}\times1.6\times10^{-19}\times500}\)",
    r"\(= 24.00\)"))

q(14, "Atoms",
  p(r"Consider a hydrogen-like ionized atom with atomic number Z with a single electron. In the emission spectrum of this atom, the photon emitted in the \(n = 2\) to \(n = 1\) transition has energy 74.8 eV higher than the photon emitted in the \(n = 3\) to \(n = 2\) transition. The ionization energy of the hydrogen atom is 13.6 eV. The value of Z is ____________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(13.6Z^2\left(1 - \frac{1}{4}\right) = 74.8\ \mathrm{eV} + 13.6Z^2\left(\frac{1}{4} - \frac{1}{9}\right)\)",
    r"\(\Rightarrow 13.6\times Z^2\left(\frac{11}{18}\right) = 74.8\)",
    r"\(\Rightarrow Z^2 = 9 \Rightarrow Z = 3\)"))

at(10)

LIST15 = ('<table border="1"><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>'
          '<tr><td>P.</td><td>E is independent of d</td><td>1.</td><td>A point charge Q at the origin</td></tr>'
          '<tr><td>Q.</td><td>\\(E \\propto 1/d\\)</td><td>2.</td><td>A small dipole with point charges Q at \\((0, 0, \\ell)\\) and \\(-Q\\) at \\((0, 0, -\\ell)\\). Take \\(2\\ell \\ll d\\)</td></tr>'
          '<tr><td>R.</td><td>\\(E \\propto 1/d^2\\)</td><td>3.</td><td>An infinite line charge coincident with the x-axis, with uniform linear charge density \\(\\lambda\\).</td></tr>'
          '<tr><td>S.</td><td>\\(E \\propto 1/d^3\\)</td><td>4.</td><td>Two infinite wires carrying uniform linear charge density parallel to the x-axis. The one along \\((y = 0, z = \\ell)\\) has a charge density \\(+\\lambda\\) and the one along \\((y = 0, z = -\\ell)\\) has a charge density \\(-\\lambda\\). Take \\(2\\ell \\ll d\\)</td></tr>'
          '<tr><td></td><td></td><td>5.</td><td>Infinite plane charge coincident with the xy-plane with uniform surface charge density.</td></tr></table>')

q(15, "Electric Charges and Fields",
  p(r"The electric field E is measured at a point P(0, 0, d) generated due to various charge distributions and the dependence of E on d is found to be different for different charge distributions. List-I contains different relations between E and d. List-II describes different electric charge distributions, along with their locations. Match the functions in List-I with the related charge distributions in List-II.",
    LIST15),
  opts(r"P &rarr; 5; Q &rarr; 3, 4; R &rarr; 1; S &rarr; 2", r"P &rarr; 5; Q &rarr; 3; R &rarr; 1, 4; S &rarr; 2",
       r"P &rarr; 5; Q &rarr; 3; R &rarr; 1, 2; S &rarr; 4", r"P &rarr; 4; Q &rarr; 2, 3; R &rarr; 1; S &rarr; 5"),
  ["B"],
  p(r"(1) in case of point charge \(E = \frac{KQ}{d^2}\)",
    r"(2) In case of dipole \(E = \frac{Kp}{d^3}\)",
    r"(3) For an infinite long line charge \(E = \frac{2K\lambda}{d}\)",
    "(4)",
    img(15, 11, (170, 125, 680, 440), "two parallel line charges +lambda and -lambda separated by 2l, the field 2k lambda / r of each at a point at height d, with angle theta"),
    r"\(E = \frac{K\lambda}{r}\cos\theta = \frac{k\lambda}{\sqrt{d^2+\ell^2}}\cdot\frac{\ell}{\sqrt{d^2+\ell^2}} = \frac{4k\lambda\ell}{(d^2+\ell^2)} \approx \frac{2k\lambda\ell}{d^2}\)",
    r"(5) \(E = \frac{\sigma}{2\varepsilon_0}\)"))

at(11)

LIST16 = ('<table border="1"><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>'
          '<tr><td>P.</td><td>\\(\\frac{v_1}{v_2}\\)</td><td>1.</td><td>\\(\\frac{1}{8}\\)</td></tr>'
          '<tr><td>Q.</td><td>\\(\\frac{L_1}{L_2}\\)</td><td>2.</td><td>1</td></tr>'
          '<tr><td>R.</td><td>\\(\\frac{K_1}{K_2}\\)</td><td>3.</td><td>2</td></tr>'
          '<tr><td>S.</td><td>\\(\\frac{T_1}{T_2}\\)</td><td>4.</td><td>8</td></tr></table>')

q(16, "Gravitation",
  p(r"A planet of mass M, has two natural satellites with masses \(m_1\) and \(m_2\). The radii of their circular orbits are \(R_1\) and \(R_2\) respectively. Ignore the gravitational force between the satellites. Define \(v_1\), \(L_1\), \(K_1\) and \(T_1\) to be, respectively, the orbital speed, angular momentum, kinetic energy and time period of revolution of satellite 1; and \(v_2\), \(L_2\), \(K_2\) and \(T_2\) to be the corresponding quantities of satellite 2. Given \(m_1/m_2 = 2\) and \(R_1/R_2 = 1/4\), match the ratios in List-I to the numbers in List-II.",
    LIST16),
  opts(r"P &rarr; 4; Q &rarr; 2; R &rarr; 1; S &rarr; 3", r"P &rarr; 3; Q &rarr; 2; R &rarr; 4; S &rarr; 1",
       r"P &rarr; 2; Q &rarr; 3; R &rarr; 1; S &rarr; 4", r"P &rarr; 2; Q &rarr; 3; R &rarr; 4; S &rarr; 1"),
  ["B"],
  p(r"(P) \(v_0 = \sqrt{\frac{GM}{R}}\)",
    r"\(\frac{v_1}{v_2} = \sqrt{\frac{R_2}{R_1}} = \frac{2}{1}\)",
    r"(Q) \(L = mvR\)",
    r"\(\frac{L_1}{L_2} = \frac{m_1}{m_2}\times\frac{v_1}{v_2}\times\frac{R_1}{R_2} = \frac{2}{1}\times\frac{2}{1}\times\frac{1}{4} = 1\)",
    r"(R) \(KE = \frac{GMm}{R}\)",
    r"\(\frac{K_1}{K_2} = \frac{m_1}{m_2}\times\frac{R_2}{R_1} = \frac{2}{1}\times\frac{4}{1} = 8\)",
    r"(S) \(\frac{T_1}{T_2} = \left(\frac{R_1}{R_2}\right)^{3/2} = \frac{1}{8}\)"),
  note="Resonance's working for (R) writes the kinetic energy as GMm/R (it is GMm/2R); the ratio is unaffected.")

at(12)

LIST17 = ('<table border="1"><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>'
          '<tr><td>P.</td><td>In process I</td><td>1.</td><td>Work done by the gas is zero</td></tr>'
          '<tr><td>Q.</td><td>In process II</td><td>2.</td><td>Temperature of the gas remains unchanged</td></tr>'
          '<tr><td>R.</td><td>In process III</td><td>3.</td><td><b>No</b> heat is exchanged between the gas and its surroundings</td></tr>'
          '<tr><td>S.</td><td>In process IV</td><td>4.</td><td>Work done by the gas is \\(6P_0V_0\\)</td></tr></table>')

q(17, "Thermodynamics",
  p(r"One mole of a monatomic ideal gas undergoes four thermodynamic processes as shown schematically in the PV-diagram below. Among these four processes, one is isobaric, one is isochoric, one is isothermal and one is adiabatic. Match the processes mentioned in List-1 with the corresponding statements in List-II.",
    img(17, 12, (390, 648, 800, 972), "PV diagram with four processes from the point (V0, 3P0) region: process II horizontal at 3P0 from V0 to 3V0, process III vertical down at 3V0 from 3P0 to P0, process IV a curve from (3V0, P0) up to (V0, 3P0), and process I a steeper curve from near (V0, P0) up to (V0, 3P0)"),
    LIST17),
  opts(r"P &rarr; 4; Q &rarr; 3; R &rarr; 1; S &rarr; 2", r"P &rarr; 1; Q &rarr; 3; R &rarr; 2; S &rarr; 4",
       r"P &rarr; 3; Q &rarr; 4; R &rarr; 1; S &rarr; 2", r"P &rarr; 3; Q &rarr; 4; R &rarr; 2; S &rarr; 1"),
  ["C"],
  p(r"(P) Process I is adiabatic (\(Q = 0\))",
    "(Q) Process II is isobaric",
    r"\(\Delta W = 6P_0V_0\),",
    "(R) Process III is isochoric",
    r"\(\Delta W = 0\)",
    r"(S) Process IV is isothermal (\(T\) = constant)"))

at(13)

LIST18 = ('<table border="1"><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>'
          '<tr><td>P.</td><td>\\(\\vec{r}(t) = \\alpha t\\hat{i} + \\beta t\\hat{j}\\)</td><td>1.</td><td>\\(\\vec{p}\\)</td></tr>'
          '<tr><td>Q.</td><td>\\(\\vec{r}(t) = \\alpha\\cos\\omega t\\,\\hat{i} + \\beta\\sin\\omega t\\,\\hat{j}\\)</td><td>2.</td><td>\\(\\vec{L}\\)</td></tr>'
          '<tr><td>R.</td><td>\\(\\vec{r}(t) = \\alpha(\\cos\\omega t\\,\\hat{i} + \\sin\\omega t\\,\\hat{j})\\)</td><td>3.</td><td>K</td></tr>'
          '<tr><td>S.</td><td>\\(\\vec{r}(t) = \\alpha t\\hat{i} + \\frac{\\beta}{2}t^2\\hat{j}\\)</td><td>4.</td><td>U</td></tr>'
          '<tr><td></td><td></td><td>5.</td><td>E</td></tr></table>')

q(18, "Laws of Motion",
  p(r"In the List-I below, four different paths of a particle are given as functions of time. In these functions, \(\alpha\) and \(\beta\) are positive constants of appropriate dimensions and \(\alpha \neq \beta\). In each case, the force acting on the particle is either zero or conservative. In List-II, five physical quantities of the particle are mentioned: \(\vec{p}\) is the linear momentum, \(\vec{L}\) is the angular momentum about the origin, K is the kinetic energy, U is the potential energy and E is the total energy. Match each path in List-I with those quantities in List-II, which are <b>conserved for that path</b>.",
    LIST18),
  opts(r"P &rarr; 1, 2, 3, 4, 5; Q &rarr; 2, 5; R &rarr; 2, 3, 4, 5; S &rarr; 5",
       r"P &rarr; 1, 2, 3, 4, 5; Q &rarr; 3, 5; R &rarr; 2, 3, 4, 5; S &rarr; 2, 5",
       r"P &rarr; 2, 3, 4; Q &rarr; 5; R &rarr; 1, 2, 4; S &rarr; 2, 5",
       r"P &rarr; 1, 2, 3, 5; Q &rarr; 2, 5; R &rarr; 2, 3, 4, 5; S &rarr; 2, 5"),
  ["A"],
  p(r"(P) \(\vec{v}\) = constant, \(\vec{a} = 0\); P &rarr; 1, 2, 3, 4, 5",
    r"(Q) \(\vec{a} = -\omega^2\vec{r}\), path of the particle is elliptical; Q &rarr; 2, 5",
    r"(R) \(\vec{a} = -\omega^2\vec{r}\), path of the particle is circular, \(|\vec{v}|\) = constant; R &rarr; 2, 3, 4, 5",
    r"(S) \(\vec{a}\) = constant; S &rarr; 5"))

paper.save()
