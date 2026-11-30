"""29 Jul 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-29-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("Given below are two statements : One is labelled as Assertion (A) and other is labelled as Reason (R).",
    r"Assertion (A) : Time period of oscillation of a liquid drop depends on surface tension (S), if density of the liquid is \(\rho\) and radius of the drop is r, then \(T = K\sqrt{\rho r^3 / S^{3/2}}\) is dimensionally correct, where K is dimensionless.",
    "Reason (R) : Using dimensional analysis we get R.H.S. having different dimension than that of time period.",
    "In the light of above statements, choose the correct answer from the options given below."),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "(A) is true but (R) is false",
       "(A) is false but (R) is true"),
  ["D"],
  None)

q(2, "Motion in a Straight Line",
  p(r"A ball is thrown up vertically with a certain velocity so that, it reaches a maximum height h. Find the ratio of the times in which it is at height \(\frac{h}{3}\) while going up and coming down respectively."),
  opts(r"\(\frac{\sqrt{2} - 1}{\sqrt{2} + 1}\)", r"\(\frac{\sqrt{3} - \sqrt{2}}{\sqrt{3} + \sqrt{2}}\)",
       r"\(\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\)", r"\(\frac{1}{3}\)"),
  ["B"],
  p(img(2, 3, (165, 210, 450, 490), "a ball thrown up from the ground to height h; the dashed line at height h/3 is crossed once going up and once coming down"),
    r"\(V = \sqrt{2gh}\)",
    r"\(\frac{h}{3} = \sqrt{2gh}\,t - \frac{1}{2}gt^2\)",
    r"\(gt^2 - 2\sqrt{2gh}\,t + \frac{2h}{3} = 0\)",
    r"\(t = \frac{2\sqrt{2gh} \pm \sqrt{8gh - 4g \times \frac{2h}{3}}}{2g} = \frac{2\sqrt{2gh} \pm \sqrt{\frac{16gh}{3}}}{2g} = \frac{2\sqrt{2gh} \pm 4\sqrt{\frac{gh}{3}}}{2g}\)",
    r"\(\frac{t_1}{t_2} = \frac{2\sqrt{2gh} - 4\sqrt{\frac{gh}{3}}}{2\sqrt{2gh} + 4\sqrt{\frac{gh}{3}}} = \frac{2\sqrt{2} - \frac{4}{\sqrt{3}}}{2\sqrt{2} + \frac{4}{\sqrt{3}}} = \frac{\sqrt{3} - \sqrt{2}}{\sqrt{3} + \sqrt{2}}\)"))

at(3)

q(3, "Motion in a Straight Line",
  p(r"If \(t = \sqrt{x} + 4\), then \(\left(\frac{dx}{dt}\right)_{t=4}\) is :"),
  opts("4", "zero", "8", "16"),
  ["B"],
  p(r"\(x = (t - 4)^2\)",
    r"\(v = \frac{dx}{dt} = 2(t - 4)\)",
    r"\(v = 2(4 - 4) = 0\) at \(t = 4\)"))

at(4)

q(4, "Laws of Motion",
  p(r"A smooth circular groove has a smooth vertical wall as shown in figure. A block of mass m moves against the wall with a speed v. Which of the following curve represents the correct relation between the normal reaction on the block by the wall (N) and speed of the block (v) ?",
    img(4, 4, (150, 450, 385, 580), "a circular groove with a smooth vertical wall; a block moving along the wall with speed v")),
  opts(img(4, 4, (165, 590, 415, 765), "graph of N against v: a curve starting at the origin and rising ever more steeply, like a parabola"),
       img(4, 4, (165, 780, 425, 965), "graph of N against v: a straight line rising from the origin"),
       img(4, 4, (165, 985, 425, 1170), "graph of N against v: a horizontal straight line, N constant"),
       img(4, 4, (165, 1190, 425, 1375), "graph of N against v: a curve starting at the origin, rising steeply at first and then flattening")),
  ["A"],
  p(r"\(N = \frac{mv^2}{R}\)",
    r"\(N \propto v^2\)"))

at(5)

q(5, "Motion in a Plane",
  p(r"A ball is projected with kinetic energy E, at an angle of \(60^\circ\) to the horizontal. The kinetic energy of this ball at the highest point of its flight will become :"),
  opts("Zero", r"\(\frac{E}{2}\)", r"\(\frac{E}{4}\)", "E"),
  ["C"],
  p(r"\(En = \frac{1}{2}mu^2\cos^2 60^\circ = \frac{E}{4}\)"))

q(6, "System of Particles and Rotational Motion",
  p(r"Two bodies of mass 1 kg and 3 kg have position vectors \(\hat{i} + 2\hat{j} + \hat{k}\) and \(-3\hat{i} - 2\hat{j} + \hat{k}\) respectively. The magnitude of position vector of centre of mass of this system will be similar to the magnitude of vector :"),
  opts(r"\(\hat{i} + 2\hat{j} + \hat{k}\)", r"\(-3\hat{i} - 2\hat{j} + \hat{k}\)",
       r"\(-2\hat{i} + 2\hat{k}\)", r"\(-2\hat{i} - \hat{j} + 2\hat{k}\)"),
  ["A"],
  p(r"\(\vec{r}_{com} = \frac{m_1\vec{r}_1 + m_2\vec{r}_2}{m_1 + m_2}\)",
    r"\(= \frac{1(\hat{i} + 2\hat{j} + \hat{k}) + 3(-3\hat{i} - 2\hat{j} + \hat{k})}{4} = \frac{-8\hat{i} - 4\hat{j} + 4\hat{k}}{4}\)",
    r"\(\vec{r}_{com} = -2\hat{i} - \hat{j} + \hat{k}\)",
    r"\(|\vec{r}_{com}| = |-2\hat{i} - \hat{j} + \hat{k}| = \sqrt{6}\)",
    r"\(|\hat{i} + 2\hat{j} + \hat{k}| = \sqrt{6}\)"))

at(6)

q(7, "Mechanical Properties of Fluids",
  p("Given below are two statements : One is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A) : Clothes containing oil or grease stains cannot be cleaned by water wash.",
    "Reason (R) : Because the angle of contact between the oil/grease and water is obtuse.",
    "In the light of the above statements, choose the correct answer from the option given below."),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "(A) is true but (R) is false",
       "(A) is false but (R) is true"),
  ["A"],
  None)

q(8, "Mechanical Properties of Solids",
  p("If the length of a wire is made double and radius is halved of its respective values. Then, the Young's modulus of the material of the wire will :"),
  opts("remain same", "become 8 times its initial value", r"become \(\frac{1}{4}^{\text{th}}\) of its initial value",
       "become 4 times its initial value"),
  ["A"],
  p("Young's modulus is the property of material and not the geometry."))

at(7)

q(9, "Oscillations",
  p(r"The time period of oscillation of a simple pendulum of length L suspended from the roof of a vehicle, which moves without friction down an inclined plane of inclination \(\alpha\), is given by :"),
  opts(r"\(2\pi\sqrt{L/(g\cos\alpha)}\)", r"\(2\pi\sqrt{L/(g\sin\alpha)}\)", r"\(2\pi\sqrt{L/g}\)",
       r"\(2\pi\sqrt{L/(g\tan\alpha)}\)"),
  ["A"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g\cos\alpha}}\)"))

q(10, "Electric Charges and Fields",
  p(r"A spherically symmetric charge distribution is considered with charge density varying as",
    r"\(\rho(r) = \begin{cases} \rho_0\left(\frac{3}{4} - \frac{r}{R}\right) & \text{for } r \le R \\ \text{zero} & \text{for } r > R \end{cases}\)",
    r"Where, r(r &lt; R) is the distance from the centre O (as shown in figure). The electric field at point P will be :",
    img(10, 7, (140, 915, 320, 1085), "a circle of radius R labelled with the density rho(r); centre O, and a point P at distance r from O inside the circle")),
  opts(r"\(\frac{\rho_0 r}{4\varepsilon_0}\left(\frac{3}{4} - \frac{r}{R}\right)\)",
       r"\(\frac{\rho_0 r}{3\varepsilon_0}\left(\frac{3}{4} - \frac{r}{R}\right)\)",
       r"\(\frac{\rho_0 r}{4\varepsilon_0}\left(1 - \frac{r}{R}\right)\)",
       r"\(\frac{\rho_0 r}{5\varepsilon_0}\left(1 - \frac{r}{R}\right)\)"),
  ["C"],
  p(r"\(dq = \rho \times 4\pi r^2\,dr\)",
    r"\(= \rho_0\left(\frac{3}{4} - \frac{r}{R}\right) \times 4\pi r^2\,dr\)",
    r"\(q = 4\pi\rho_0 \int_0^r \left(\frac{3}{4}r^2 - \frac{r^3}{R}\right)dr\)",
    r"\(= 4\pi\rho_0\left[\frac{r^3}{4} - \frac{r^4}{4R}\right]\)",
    r"\(\oint \vec{E} \cdot d\vec{s} = \frac{q}{\varepsilon_0}\)",
    r"\(E \times 4\pi r^2 = \frac{4\pi\rho_0}{\varepsilon_0}\left(\frac{r^3}{4} - \frac{r^4}{4R}\right)\); \(E = \frac{\rho_0}{\varepsilon_0}\left(\frac{r}{4} - \frac{r^2}{4R}\right) = \frac{\rho_0 r}{4\varepsilon_0}\left(1 - \frac{r}{R}\right)\)"))

at(8)

q(11, "Electrostatic Potential and Capacitance",
  p("Given below are two statements.",
    "Statement I : Electric potential is constant within and at the surface of each conductor.",
    "Statement II : Electric field just outside a charged conductor is perpendicular to the surface of the conductor at every point.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Both statement I and statement II are correct", "Both statement I and statement II are incorrect",
       "Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct"),
  ["A"],
  None)

at(9)

q(12, "Current Electricity",
  p(r"Two metallic wires of identical dimensions are connected in series. If \(\sigma_1\) and \(\sigma_2\) are the conductivities of the these wires respectively, the effective conductivity of the combination is :"),
  opts(r"\(\frac{\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)", r"\(\frac{2\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)",
       r"\(\frac{\sigma_1 + \sigma_2}{2\sigma_1\sigma_2}\)", r"\(\frac{\sigma_1 + \sigma_2}{\sigma_1\sigma_2}\)"),
  ["B"],
  p(r"Wires \(R_1\) and \(R_2\) in series, each of length \(\ell\) and area A.",
    r"\(\rho_{eq}\frac{2\ell}{A} = R_{eq} = R_1 + R_2 = \frac{\rho_1\ell}{A} + \frac{\rho_2\ell}{A}\)",
    r"\(\frac{2\ell}{\sigma_{eq}A} = \frac{\ell}{\sigma_1 A} + \frac{\ell}{\sigma_2 A}\)",
    r"\(\frac{2}{\sigma_{eq}} = \frac{1}{\sigma_1} + \frac{1}{\sigma_2}\)",
    r"\(\sigma_{eq} = \frac{2\sigma_1\sigma_2}{\sigma_1 + \sigma_2}\)"))

at(10)

q(13, "Alternating Current",
  p(r"An alternating emf \(E = 440\sin 100\pi t\) is applied to a circuit containing an inductance of \(\frac{\sqrt{2}}{\pi}\) H. If an a.c. ammeter is connected in the circuit, its reading will be :"),
  opts("4.4 A", "1.55 A", "2.2 A", "3.11 A"),
  ["C"],
  p(r"\(I_{rms} = \frac{V_{rms}}{Z} = \frac{440}{\sqrt{2} \times (\omega L)}\)",
    r"\(I_{rms} = \frac{440}{\sqrt{2} \times 100\pi \times \frac{\sqrt{2}}{\pi}} = \frac{220}{100} = 2.2\) A"))

q(14, "Electromagnetic Induction",
  p(r"A coil of inductance 1 H and resistance 100 \(\Omega\) is connected to a battery of 6 V. Determine approximately :",
    "(a) The time elapsed before the current acquires half of its steady - state value.",
    r"(b) The energy stored in the magnetic field associated with the coil at an instant 15 ms after the circuit is switched on. (Given \(\ln 2 = 0.693\), \(e^{-3/2} = 0.25\))"),
  opts("t = 10 ms; U = 2 mJ", "t = 10 ms; U = 1 mJ", "t = 7 ms; U = 1 mJ", "t = 7 ms; U = 2 mJ"),
  ["C"],
  p(r"\(I = \frac{\varepsilon}{R}\left(1 - e^{-Rt/L}\right)\), \(I_0 = \frac{\varepsilon}{R}\)",
    r"\(I = \frac{I_0}{2} = \frac{\varepsilon}{2R} = \frac{\varepsilon}{R}\left(1 - e^{-Rt/L}\right)\)",
    r"\(\frac{1}{2} = e^{-Rt/L}\)",
    r"\(\frac{Rt}{L} = \ln 2\)",
    r"\(t = \frac{L}{R}\ln 2 = \frac{1 \times 0.693}{100}\)",
    r"\(t = 7\) ms",
    r"\(U = \frac{1}{2}LI^2\)",
    r"\(\frac{1}{2} \times 1 \times \left[\frac{6}{100}\left(1 - e^{-3/2}\right)\right]^2\)",
    r"\(\frac{1}{2}\left[\frac{6}{100} \times \left(\frac{3}{4}\right)\right]^2 = 1\) mJ"))

at(11)

q(15, "Electromagnetic Waves",
  "<table><tr><th colspan=\"2\">List - I</th><th colspan=\"2\">List - II</th></tr>"
  "<tr><td>(a)</td><td>UV rays</td><td>(i)</td><td>Diagnostic tool in medicine</td></tr>"
  "<tr><td>(b)</td><td>X-rays</td><td>(ii)</td><td>Water purification</td></tr>"
  "<tr><td>(c)</td><td>Microwave</td><td>(iii)</td><td>Communication, Radar</td></tr>"
  "<tr><td>(d)</td><td>Infrared wave</td><td>(iv)</td><td>Improving visibility in foggy days</td></tr></table>"
  + p("Match List - I with List - II :", "Choose the correct answer from the options given below :"),
  opts("(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)", "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)",
       "(a)-(ii), (b)-(iv), (c)-(iii), (d)-(i)", "(a)-(iii), (b)-(i), (c)-(ii), (d)-(iv)"),
  ["B"],
  None)

at(12)

q(16, "Dual Nature of Radiation and Matter",
  p(r"The kinetic energy of emitted electron is E when the light incident on the metal has wavelength \(\lambda\). To double the kinetic energy, the incident light must have wavelength :"),
  opts(r"\(\frac{hc}{E\lambda - hc}\)", r"\(\frac{hc\lambda}{E\lambda + hc}\)", r"\(\frac{h\lambda}{E\lambda + hc}\)",
       r"\(\frac{hc\lambda}{E\lambda - hc}\)"),
  ["B"],
  p(r"\(\frac{hc}{\lambda} = \phi + E\)",
    r"\(\frac{hc}{\lambda_1} = \phi + 2E\)",
    r"\(hc\left(\frac{1}{\lambda_1} - \frac{1}{\lambda}\right) = E\)",
    r"\(\frac{1}{\lambda_1} = \frac{1}{\lambda} + \frac{E}{hc}\)",
    r"\(\lambda' = \frac{\lambda hc}{hc + E\lambda}\)"))

q(17, "Atoms",
  p("Find the ratio of energies of photons produced due to transition of an electron of hydrogen atom from its (i) second permitted energy level to the first level, and (ii) the highest permitted energy level to the first permitted level."),
  opts("3 : 4", "4 : 3", "1 : 4", "4 : 1"),
  ["A"],
  p(r"\(E_P = 13.6\left[1 - \frac{1}{4}\right] = 13.6 \times \left(\frac{3}{4}\right)\)",
    r"\(E_P' = 13.6\left(1 - \frac{1}{\infty}\right) = 13.6\)",
    r"\(\frac{E_P}{E_P'} = \frac{3}{4}\)"))

at(13)

q(18, "Electromagnetic Waves",
  p("Find the modulation index of an AM wave having 8 V variation where maximum amplitude of the AM wave is 9 V."),
  opts("0.8", "0.5", "0.2", "0.1"),
  ["A"],
  p(r"\((A_{eq})_{max} = A_c + A_m = 9\)",
    r"\((A_{eq})_{min} = A_c - A_m = 9 - 8 = 1\)",
    r"Solving \(A_c = 5\), \(A_m = 4\)",
    r"\(\mu = \frac{A_m}{A_c} = \frac{4}{5} = 0.8\)"))

q(19, "Experimental Skills",
  p("A travelling microscope has 20 divisions per cm on the main scale while its vernier scale has total 50 divisions and 25 vernier scale divisions are equal to 24 main scale divisions, what is the least count of the travelling microscope ?"),
  opts("0.001 cm", "0.002 mm", "0.002 cm", "0.005 cm"),
  ["C"],
  p("Least Count = 1MSD &minus; 1VSD",
    "25 VSD = 24 MSD",
    r"1 VSD \(= \frac{24}{25}\) MSD",
    r"LC \(= \left(1 - \frac{24}{25}\right)\) MSD = 0.002 cm"))

at(14)

q(20, "Experimental Skills",
  p("In an experiment to find out the diameter of wire using screw gauge, the following observations were noted :",
    img(20, 14, (160, 265, 450, 470), "a screw gauge: a U-shaped frame with the wire between the jaws, the main scale with marks P and Q on the sleeve, and the circular scale reading 45 at the pitch line"),
    "(A) Screw moves 0.5 mm on main scale in one complete rotation",
    "(B) Total divisions on circular scale = 50",
    "(C) Main scale reading is 2.5 mm",
    r"(D) 45<sup>th</sup> division of circular scale is in the pitch line",
    "(E) Instrument has 0.03 mm negative error",
    "Then the diameter of wire is :"),
  opts("2.92 mm", "2.54 mm", "2.98 mm", "3.45 mm"),
  ["C"],
  p(r"Least count \(= \frac{\text{pitch}}{\text{number of divisions on circular scale}} = \frac{0.5\ \text{mm}}{50} = 0.01\) mm",
    "measured diameter = (main scale reading) + (circular scale reading) (least count)",
    "= 2.5 mm + (45) (0.01 mm) = 2.95 mm",
    "Actual diameter = measured diameter &minus; zero error",
    "= (2.95 mm) &minus; (&minus;0.03 mm)",
    "= 2.98 mm"))

at(15)

q(21, "Motion in a Plane",
  p(r"An object is projected in the air with initial velocity u at an angle \(\theta\). The projectile motion is such that the horizontal range R, is maximum. Another object is projected in the air with a horizontal range half of the range of first object. The initial velocity remains same in both cases. The value of the angle of projection, at which the second object is projected, will be __________ degree."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(R_{max} = \frac{u^2}{g}\)",
    r"\(R_2 = \frac{u^2\sin 2\theta}{g} = \frac{u^2}{2g} \Rightarrow \sin 2\theta = \frac{1}{2} = \sin 30^\circ\)",
    r"\(\theta = 15^\circ\) and \(\theta = 75^\circ\) is also possible, so both \(15^\circ\) and \(75^\circ\) are the correct answer"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 15 and 75 degrees both correct)",
  note="Verified: sin 2θ = 1/2 gives both 15° and 75°, and the question does not pick one, so both are correct; NTA's key is 15. A numeric answer can hold only one value, so a human must decide: keep 15 (NTA) and accept that 75 will be marked wrong, or reword the question to ask for the smaller angle (answer 15), or mark it BONUS.")

q(22, "Gravitation",
  p(r"If the acceleration due to gravity experienced by a point mass at a height h above the surface of earth is same as that of the acceleration due to gravity at a depth \(\alpha h\) (\(h \ll R_e\)) from earth surface. The value of \(\alpha\) will be __________.",
    r"(use \(R_e = 6400\) km)"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(22, 15, (170, 845, 340, 1110), "the earth as a circle; a point at height h above the surface where gravity is g', and a point at depth alpha h below the surface where gravity is g''"),
    r"\(g' = g\left(1 - \frac{2h}{R}\right)\)",
    r"\(g' = g\left(1 - \frac{\alpha h}{R}\right)\)",
    r"\(2h = \alpha h\)",
    r"\(\Rightarrow \alpha = 2\)"))

at(16)

q(23, "Thermodynamics",
  p(r"The pressure \(P_1\) and density \(d_1\) of diatomic gas \(\left(\gamma = \frac{7}{5}\right)\) changes suddenly to \(P_2\) (\(> P_1\)) and \(d_2\) respectively during an adiabatic process. The temperature of the gas increases and becomes __________ times of its initial temperature. (given \(\frac{d_2}{d_1} = 32\))"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(PV^\gamma = \) constant \(\Rightarrow \left(\frac{nRT}{V}\right)(V)^\gamma = \) constant",
    r"\(T \propto \frac{1}{V^{\gamma - 1}} \Rightarrow T \propto \rho^{\gamma - 1}\)",
    r"\(\frac{T_f}{T_i} = \left(\frac{\rho_f}{\rho_i}\right)^{\gamma - 1} = (32)^{\frac{7}{5} - 1} = (2^5)^{\frac{2}{5}} = 4\)"))

q(24, "Kinetic Theory",
  p(r"One mole of a monoatomic gas is mixed with three moles of a diatomic gas. The molecular specific heat of mixture at constant volume is \(\frac{\alpha^2}{4}R\) J/mol K; then the value of \(\alpha\) will be __________. (Assume that the given diatomic gas has no vibrational mode)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\frac{n_1 C_{v_1} + n_2 C_{v_2}}{n_1 + n_2} = \frac{1 \times \frac{3R}{2} + 3 \times \frac{5R}{2}}{1 + 3}\)",
    r"\(= \frac{9R}{4} = \frac{\alpha^2}{4}R\)",
    r"\([\alpha^2 = 9] \Rightarrow \alpha = 3\)"))

at(17)

q(25, "Current Electricity",
  p(r"The current I flowing through the given circuit will be __________ A.",
    img(25, 17, (170, 215, 675, 435), "a circuit of three 9 ohm resistors in a row with a wire from the left end of the first resistor over the top to the right end of the second, and a wire from the left end of the second underneath to the right end of the third, driven by a 6 V battery with current I leaving the battery on the left")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{1}{R_{eq}} = \frac{1}{9} + \frac{1}{9} + \frac{1}{9}\)",
    r"\(R_{eq} = 3\ \Omega\)",
    r"\(I = \frac{V}{R_{eq}}\)",
    r"\(I = \frac{6}{3} = 2\) A"))

q(26, "Moving Charges and Magnetism",
  p(r"A closely wounded circular coil of radius 5 cm produces a magnetic field of \(37.68 \times 10^{-4}\) T at its center. The current through the coil is __________ A.",
    r"[Given, number of turns in the coil is 100 and \(\pi = 3.14\)]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(N \times \frac{\mu_0 I}{2R} = B\)",
    r"\(I = \frac{B \times 2R}{\left(\frac{\mu_0}{4\pi}\right)(4\pi) \times 100} = \frac{37.68 \times 10^{-4} \times 10\ \text{cm}}{10^{-7} \times (4\pi) \times 100}\)",
    r"\(I = \frac{3 \times 10^{-5}}{10^{-5}} = 3\) A"))

q(27, "Wave Optics",
  p(r"Two light beams of intensities 4I and 9I interfere on a screen. The phase difference between these beams on the screen at point A is zero and at point B is \(\pi\). The difference of resultant intensities, at the point A and B, will be __________ I."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(I_0 = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = 25I\)",
    r"\(I_\pi = \left(\sqrt{I_1} - \sqrt{I_2}\right)^2 = I\)",
    r"\(I_0 - I_\pi = 24I\)"))

at(18)

q(28, "Moving Charges and Magnetism",
  p(r"A wire of length 314 cm carrying current of 14 A is bent to form a circle. The magnetic moment of the coil is __________ A-m<sup>2</sup>. [Given \(\pi = 3.14\)]"),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(\ell = 314 \times 10^{-2} = 3.14\) m",
    "I = 14 A",
    r"\(M = IA = 14 \times \pi R^2\)",
    r"\(2\pi R = 3.14\)",
    "R = 0.5 m",
    r"\(M = 14 \times \frac{22}{7} \times \frac{1}{4} = 11\)"))

q(29, "Ray Optics and Optical Instruments",
  p(r"The X-Y plane be taken as the boundary between two transparent media \(M_1\) and \(M_2\). \(M_1\) in \(Z \ge 0\) has a refractive index of \(\sqrt{2}\) and \(M_2\) with \(Z \lt 0\) has a refractive index of \(\sqrt{3}\). A ray of light travelling in \(M_1\) along the direction given by the vector \(\vec{P} = 4\sqrt{3}\hat{i} - 3\sqrt{3}\hat{j} - 5\hat{k}\), is incident on the plane of separation. The value of difference between the angle of incident in \(M_1\) and the angle of refraction in \(M_2\) will be __________ degree."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\vec{P} = 4\sqrt{3}\hat{i} - 3\sqrt{3}\hat{j} - 5\hat{k}\)",
    r"Angle with Z-axis is \(\cos\alpha = \left|\frac{-5}{\sqrt{48 + 27 + 25}}\right|\)",
    r"\(\alpha\) = angle of incidence \(= 60^\circ\) \(= \left|-\frac{1}{2}\right| = \frac{1}{2}\)",
    r"\(\sqrt{2} \times \sin 60^\circ = \sqrt{3}\sin r\)",
    r"\(\sqrt{2} \times \frac{\sqrt{3}}{2} = \sqrt{3}\sin r\)",
    r"\(\sin r = \frac{1}{\sqrt{2}} \Rightarrow r = 45^\circ\)",
    r"\(i - r = 60 - 45 = 15\)"))

at(19)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"If the potential barrier across a p-n junction is 0.6 V. Then the electric field intensity, in the depletion region having the width of \(6 \times 10^{-6}\) m, will be __________ \(\times 10^5\) N/C."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(E = \frac{V}{d} = \frac{0.6\ \text{volt}}{6 \times 10^{-6}} = 10^5\) V/m"))

paper.save()
