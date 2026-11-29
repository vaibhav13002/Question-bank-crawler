"""29 Jul 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-29-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Electric Charges and Fields",
  p(r"Two identical metallic spheres A and B when placed at certain distance in air repel each other with a force of F. Another identical uncharged sphere C is first placed in contact with A and then in contact with B and finally placed at midpoint between spheres A and B. The force experienced by sphere C will be:"),
  opts(r"\(3F/2\)", r"\(3F/4\)", "F", "2F"),
  ["B"],
  p(r"Initially \(F = \frac{kq^2}{r^2}\), q - charge on A &amp; B.",
    r"When A &amp; C are touched, charge on each becomes \(\frac{q}{2}\).",
    r"Now when B &amp; C are touched, each becomes \(\frac{3q}{4}\).",
    img(1, 2, (165, 805, 585, 860), "spheres A, C and B in a line, with C at the midpoint between A and B"),
    r"\(F_C = F_{AC} - F_{BC} = \frac{k\frac{q}{2}\frac{3q}{4}}{\left(\frac{r}{2}\right)^2} - \frac{k\left(\frac{3q}{4}\right)^2}{\left(\frac{r}{2}\right)^2}\)",
    r"\(= \frac{kq^2}{r^2}\left(\frac{3}{2} - \frac{9}{4}\right) = \frac{kq^2}{r^2}\left(-\frac{3}{4}\right)\)",
    r"\((F_C) = \frac{3F}{4}\)"))

at(3)

q(2, "Units and Measurement",
  p("Match List I with List II.",
    "<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>A. Torque</td><td>I. Nms<sup>&minus;1</sup></td></tr>"
    "<tr><td>B. Stress</td><td>II. J kg<sup>&minus;1</sup></td></tr>"
    "<tr><td>C. Latent Heat</td><td>III. Nm</td></tr>"
    "<tr><td>D. Power</td><td>IV. Nm<sup>&minus;2</sup></td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-III, B-II, C-I, D-IV", "A-III, B-IV, C-II, D-I", "A-IV, B-I, C-III, D-II", "A-II, B-III, C-I, D-IV"),
  ["B"],
  None)

q(3, "Electrostatic Potential and Capacitance",
  p(r"Two identical thin metal plates has charge \(q_1\) and \(q_2\) respectively such that \(q_1 > q_2\). The plates were brought close to each other to form a parallel plate capacitor of capacitance C. The potential difference between them is :"),
  opts(r"\(\frac{(q_1 + q_2)}{C}\)", r"\(\frac{(q_1 - q_2)}{C}\)", r"\(\frac{(q_1 - q_2)}{2C}\)", r"\(\frac{2(q_1 - q_2)}{C}\)"),
  ["C"],
  p(img(3, 4, (165, 150, 510, 395), "two close parallel plates: the inner faces carry charges of magnitude (q1 - q2)/2, plus on the left plate and minus on the right, and the outer faces carry (q1 + q2)/2 each"),
    r"\(V = \frac{q}{C} = \frac{q_1 - q_2}{2C}\)"))

at(4)

q(4, "Current Electricity",
  p("Given below are two statements: one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>.",
    "<b>Assertion A:</b> Alloys such as constantan and manganin are used in making standard resistance coils.",
    "<b>Reason R:</b> Constantan and manganin have very small value of temperature coefficient of resistance.",
    "In the light of the above statements, choose the <i>correct</i> answer from the options"),
  opts(r"Both A and R are true and R is the correct explanation of A.",
       r"Both A and R are true but R is NOT the correct explanation of A.",
       "A is true but R is false.", "A is false but R is true."),
  ["A"],
  p("Theory Based"))

q(5, "Current Electricity",
  p("A 1 m long wire is broken into two unequal parts X and Y. The X part of the wire is streched into another wire W. Length of W is twice the length of X and the resistance of W is twice that of Y. Find the ratio of length of X and Y."),
  opts("1:4", "1:2", "4:1", "2:1"),
  ["B"],
  p(r"Now length of x is doubled, its area becomes half.",
    r"\(R_x' = \int \frac{2\ell}{A_1} = 4\int \frac{\ell}{A}\)",
    r"Given \(R_x' = 2R_y\)",
    r"\(4\int \frac{\ell}{A} = 2\int \frac{(1-\ell)}{A}\)",
    r"\(\frac{\ell}{1-\ell} = \frac{1}{2}\)",
    r"\(\frac{x}{y} = \frac{1}{2}\)",
    img(5, 5, (170, 545, 760, 615), "a 1 m wire is cut into two parts, x of length l and y of length 1 - l")))

at(5)

q(6, "Moving Charges and Magnetism",
  p("A wire X of length 50 cm carrying a current of 2 A is placed parallel to a long wire Y of length 5 m. The wire Y carries a current of 3 A. The distance between two wires is 5 cm and currents flow in the same direction. The force acting on the wire Y is",
    img(6, 5, (180, 780, 450, 1120), "two parallel vertical wires: X carrying 2 A upward and a longer wire Y carrying 3 A upward, 5 cm apart")),
  opts(r"\(1.2 \times 10^{-5}\) N directed towards wire X.", r"\(1.2 \times 10^{-4}\) N directed away from wire X.",
       r"\(1.2 \times 10^{-4}\) N directed towards wire X.", r"\(2.4 \times 10^{-5}\) N directed towards wire X."),
  ["A"],
  p(r"\(F = I_1 \ell B_2\)",
    r"\(= 2(0.5)\left[\frac{\mu_0 (I_2)}{2\pi d}\right]\)",
    r"\(= 2(0.5)\left[\frac{2 \times 10^{-7} \times 3}{5 \times 10^{-2}}\right]\)",
    r"\(= \frac{6}{5} \times 10^{-5}\) N",
    r"\(= 1.2 \times 10^{-5}\) N, attraction"))

at(6)

q(7, "Motion in a Straight Line",
  p("A juggler throws balls vertically upwards with same initial velocity in air. When the first ball reaches its highest position, he throws the next ball. Assuming the juggler throws n balls per second, the maximum height the balls can reach is"),
  opts(r"\(g/2n\)", r"\(g/n\)", r"\(2gn\)", r"\(g/2n^2\)"),
  ["D"],
  p("Time taken by each ball to reach maximum height",
    img(7, 6, (170, 855, 320, 1078), "five balls thrown one after another at equal time intervals, n balls per second"),
    r"\(\frac{u}{g} = \frac{1}{n}\)",
    "Maximum height of each ball",
    r"\(H = \frac{u^2}{2g} = \frac{g^2}{2n^2 \times g} = \frac{g}{2n^2}\)"))

at(7)

q(8, "Alternating Current",
  p(r"A circuit element X when connected to an a.c. supply of peak voltage 100 V gives a peak current of 5 A which is in phase with the voltage. A second element Y when connected to the same a.c. supply also gives the same value of peak current which lags behind the voltage by \(\frac{\pi}{2}\). If X and Y are connected in series to the same supply, what will be the rms value of the current in ampere?"),
  opts(r"\(\frac{10}{\sqrt{2}}\)", r"\(\frac{5}{\sqrt{2}}\)", r"\(5\sqrt{2}\)", r"\(\frac{5}{2}\)"),
  ["D"],
  p(r"Element X: \(I_{max} = 5\) A, in phase; \(V_{max} = 100\) V",
    r"\(R = \frac{V}{I} = \frac{100}{5} = 20\ \Omega\)",
    r"Element Y: \(I_{max} = 5\) A, with \(90^\circ\) phase; \(V_{max} = 100\) V",
    r"\(y = \frac{V}{I} = \frac{100}{5} = 20\ \Omega\)",
    "When X and Y are connected in series with source",
    img(8, 7, (165, 1125, 470, 1265), "elements x and y in series with the a.c. source, current i"),
    r"\(i_{max} = \frac{V_{max}}{Z} = \frac{100}{\sqrt{x^2 + y^2}} = \frac{100}{\sqrt{20^2 + 20^2}}\)",
    r"\(i_{max} = \frac{5}{\sqrt{2}}\), \(i_{rms} = \frac{5}{2}\)"))

at(8)

q(9, "Wave Optics",
  p(r"An unpolarised light beam of intensity \(2I_0\) is passed through a polaroid P and then through another polaroid Q which is oriented in such a way that its passing axis makes an angle of \(30^\circ\) relative to that of P. The intensity of the emergent light is"),
  opts(r"\(\frac{I_0}{4}\)", r"\(\frac{I_0}{2}\)", r"\(\frac{3I_0}{4}\)", r"\(\frac{3I_0}{2}\)"),
  ["C"],
  p(img(9, 8, (165, 680, 670, 915), "unpolarised light of intensity 2I falls on polaroid P, which passes intensity I; the passing axis of polaroid Q makes 30 degrees with that of P"),
    "Intensity through second polarizer",
    r"\(= I\cos^2\theta\)",
    r"\(= I\cos^2 30^\circ = \frac{3I}{4}\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"An \(\alpha\) particle and a proton are accelerated from rest through the same potential difference. The ratio of linear momenta acquired by above two particals will be:"),
  opts(r"\(\sqrt{2} : 1\)", r"\(2\sqrt{2} : 1\)", r"\(4\sqrt{2} : 1\)", "8:1"),
  ["B"],
  p("Momentum of acceleration charged particle.",
    r"\(p = \sqrt{2meV}\)",
    r"\(p_p = \sqrt{2meV}\)  \(p_\alpha = \sqrt{2 \times (4m)(2e)V}\)",
    r"\(\frac{p_\alpha}{p_p} = \frac{\sqrt{8}}{1} = 2\sqrt{2} : 1\)"))

at(9)

q(11, "Nuclei",
  p("Read the following statements:",
    "(A) Volume of the nucleus is directly proportional to the mass number.",
    "(B) Volume of the nucleus is independent of mass number.",
    "(C) Density of the nucleus is directly proportional to the mass number.",
    "(D) Density of the nucleus is directly proportional to the cube root of the mass number.",
    "(E) Density of the nucleus is independent of the mass number.",
    "Choose the correct option from the following options."),
  opts("(A) and (D) only.", "(A) and (E) only.", "(B) and (E) only.", "(A) and (C) only"),
  ["B"],
  p(r"\(r = r_0 A^{1/3}\)",
    r"\(r^3 \propto A\)",
    r"\(\rho = M/V = \frac{A m_p}{A \times \frac{4}{3}\pi r_0^3} = \frac{m_p}{\frac{4}{3}\pi r_0^3}\)"))

q(12, "Gravitation",
  p(r"An object of mass 1 kg is taken to a height from the surface of earth which is equal to three times the radius of earth. The gain in potential energy of the object will be [If, \(g = 10\ \mathrm{ms^{-2}}\) and radius of earth = 6400 km]"),
  opts("48 MJ", "24 MJ", "36 MJ", "12 MJ"),
  ["A"],
  p(r"\(u_i = m\left[-\frac{GM}{R}\right]\)",
    r"\(u_f = m\left[-\frac{GM}{4R}\right]\)",
    r"\(\Delta u = u_f - u_i\)",
    r"\(\Delta u = \frac{GMm}{R} - \frac{GMm}{4R}\)",
    r"\(\Delta u = \frac{3}{4}\frac{GMm}{R}\)"))

at(10)

q(13, "Motion in a Straight Line",
  p(r"A ball is released from a height h. If \(t_1\) and \(t_2\) be the time required to complete first half and second half of the distance respectively. Then, choose the correct relation between \(t_1\) and \(t_2\)."),
  opts(r"\(t_1 = (\sqrt{2})t_2\)", r"\(t_1 = (\sqrt{2} - 1)t_2\)", r"\(t_2 = (\sqrt{2} + 1)t_1\)", r"\(t_2 = (\sqrt{2} - 1)t_1\)"),
  ["D"],
  p(img(13, 10, (170, 940, 360, 1140), "a ball falling a height h: the first half h/2 takes time t1 and the second half h/2 takes time t2"),
    r"\(\frac{h}{2} = \frac{1}{2}gt_1^2\)",
    r"\(h = \frac{1}{2}g(t_1 + t_2)^2\)",
    r"\(2\cdot\frac{1}{2}gt_1^2 = \frac{1}{2}g(t_1 + t_2)^2\)",
    r"\(\sqrt{2}t_1 = t_1 + t_2\)   \((\sqrt{2} - 1)t_1 = t_2\)"))

at(11)

q(14, "Laws of Motion",
  p(r"Two bodies of masses \(m_1 = 5\) kg and \(m_2 = 3\) kg are connected by a light string going over a smooth light pulley on a smooth inclined plane as shown in the figure. The system is at rest. The force exerted by the inclined plane on the body of mass \(m_1\) will be :[Take \(g = 10\ \mathrm{ms^{-2}}\)]",
    img(14, 11, (175, 275, 500, 380), "mass m1 on a smooth incline of angle theta, joined by a string over a pulley at the top of the incline to mass m2 hanging beside the incline")),
  opts("30 N", "40 N", "50 N", "60 N"),
  ["B"],
  p(r"\(T = 30\) N",
    r"\(T = 50\sin\theta\)",
    img(14, 11, (170, 715, 450, 905), "free-body diagram: on m1 the tension T up the slope, 50 sin theta down the slope and 50 cos theta into the slope; on m2 the tension T upward and the weight 30 N downward"),
    r"\(30 = 50\sin\theta \Rightarrow \sin\theta = \frac{3}{5}\)   \(\theta = 37^\circ\)",
    r"\(N = 50\cos 37^\circ = 40\) N"),
  note="The answer line prints NTA's answer (B) and leaves Resonance's own answer blank; the working gives 40 N, which is option (B).")

q(15, "Work, Energy and Power",
  p("If momentum of a body is increased by 20%, then its kinetic energy increases by"),
  opts("36%", "40%", "44%", "48%"),
  ["C"],
  p(r"Initially \(K_i = \frac{p^2}{2m}\)",
    "Momentum is increase by 20%",
    r"\(p_f = p + 0.20\,p = 1.20\,p\)",
    r"\(K_f = \frac{(1.20p)^2}{2m} = \frac{1.44p^2}{2m}\)",
    r"\(\frac{\Delta KE}{K_i} = \frac{\frac{1.44p^2}{2m} - \frac{p^2}{2m}}{\frac{p^2}{2m}} = 0.44\)",
    r"\(\frac{\Delta KE}{K_i} \times 100 = 44\%\)"))

at(12)

q(16, "System of Particles and Rotational Motion",
  p(r"The torque of a force \(5\hat{i} + 3\hat{j} - 7\hat{k}\) about the origin is \(\tau\). If the force acts on a particle whose position vector is \(2\hat{i} + 2\hat{j} + \hat{k}\), then the value of \(\tau\) will be"),
  opts(r"\(11\hat{i} + 19\hat{j} - 4\hat{k}\)", r"\(-11\hat{i} + 9\hat{j} - 16\hat{k}\)",
       r"\(-17\hat{i} + 19\hat{j} - 4\hat{k}\)", r"\(17\hat{i} + 9\hat{j} + 16\hat{k}\)"),
  ["C"],
  p(r"\(\vec{\tau} = \vec{r} \times \vec{f} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 2 & 1 \\ 5 & 3 & -7 \end{vmatrix} = -17\hat{i} + 19\hat{j} - 4\hat{k}\)"))

at(13)

q(17, "Thermodynamics",
  p("A thermodynamic system is taken from an original state D to an intermediate state E by the linear process shown in the figure. Its volume is then reduced to the original volume from E to F by an isobaric process. The total work done by the gas from D to E to F will be",
    img(17, 13, (180, 255, 512, 505), "pressure-volume graph: D at 600 N/m2 and 2.0 m3, E at 300 N/m2 and 5.0 m3 joined by a straight line, then F at 300 N/m2 and 2.0 m3 reached by a horizontal line from E, with a vertical arrow from F up to D")),
  opts(r"\(-450\) J", "450 J", "900 J", "1350 J"),
  ["B"],
  p(r"\(\Delta\omega\) = area enclosed in the cycle",
    r"\(= 1/2 \times 3 \times 300 = 450\) J"))

q(18, "Magnetism and Matter",
  p(r"The vertical component of the earth's magnetic field is \(6 \times 10^{-5}\) T at any place where the angle of dip is \(37^\circ\). The earth's resultant magnetic field at that place will be (Given \(\tan 37^\circ = \frac{3}{4}\))"),
  opts(r"\(8 \times 10^{-5}\) T", r"\(6 \times 10^{-5}\) T", r"\(5 \times 10^{-4}\) T", r"\(1 \times 10^{-4}\) T"),
  ["D"],
  p(r"\(\tan\lambda = \frac{B_V}{B_H}\)",
    r"\(\tan 37 = \frac{6 \times 10^{-5}}{B_H} \Rightarrow B_H = 8 \times 10^{-5}\)",
    r"\(B_{Net} = \sqrt{B_H^2 + B_V^2} = 10 \times 10^{-5} = 10^{-4}\) T"))

at(14)

q(19, "Kinetic Theory",
  p(r"The root mean square speed of smoke particles of mass \(5 \times 10^{-17}\) kg in their Brownian motion in air at NTP is approximately. [Given \(k = 1.38 \times 10^{-23}\ \mathrm{JK^{-1}}\)]"),
  opts(r"60 mm s<sup>&minus;1</sup>", r"12 mm s<sup>&minus;1</sup>", r"15 mm s<sup>&minus;1</sup>", r"36 mm s<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(V_{rms} = \sqrt{\frac{3kT}{m}} \approx 15\) mm/s"))

q(20, "Ray Optics and Optical Instruments",
  p(r"Light enters from air into a given medium at an angle of \(45^\circ\) with interface of the air-medium surface. After refraction, the light ray is deviated through an angle of \(15^\circ\) from its original direction. The refractive index of the medium is :"),
  opts("1.732", "1.333", "1.414", "2.732"),
  ["C"],
  p(r"\(i = 45^\circ\)",
    r"\(\Delta = 15^\circ\)",
    r"\(\therefore r = 30^\circ\)",
    r"\(\mu = \frac{\sin i}{\sin r} = \frac{\sin 45}{\sin 30} = \frac{\frac{1}{\sqrt{2}}}{\frac{1}{2}} = \sqrt{2} = 1.414\)",
    img(20, 14, (250, 1115, 505, 1280), "a ray meeting the surface of a rectangular block at 45 degrees, refracting at 30 degrees from the normal and deviated by 15 degrees from its original direction")))

at(15)

q(21, "Laws of Motion",
  p(r"A tube of length 50 cm is filled completely with an incompressible liquid of mass 250 g and closed at both ends. The tube is then rotated in horizontal plane about one of its ends with a uniform angular velocity \(x\sqrt{F}\ \mathrm{rad\ s^{-1}}\). If F be the force exerted by the liquid at the other end then the value of x will be____."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(21, 15, (185, 340, 375, 490), "a horizontal tube rotating about a vertical axis at its left end, with a small liquid element of width dx at distance x from the axis"),
    r"\(F = \int (dm)\omega^2 x\)",
    r"\(= \int_0^L \left(\frac{m}{L}dx\right)\omega^2 x\)",
    r"\(= \frac{m}{L}\omega^2\frac{L^2}{2}\)",
    r"\(= \frac{m\omega^2 L}{2}\)",
    r"\(\omega = \sqrt{\frac{2}{mL}F}\)",
    r"\(= \sqrt{\frac{2}{0.25 \times 0.5}}\sqrt{F}\)",
    r"\(= \sqrt{16}\sqrt{F}\)",
    r"\(= 4\sqrt{F}\)"))

q(22, "Electromagnetic Waves",
  p(r"Nearly 10% of the power of a 110 W light bulb is converted to visible radiation. The change in average intensities of visible radiation, at a distance of 1 m from the bulb to a distance of 5 m is \(a \times 10^{-2}\ \mathrm{W/m^2}\). The value of 'a' will be ______."),
  [],
  {"value": 84, "tolerance": 0},
  p(r"\(P' = 10\%\) of 110 W",
    r"\(= \frac{10}{100} \times 110\text{ W} = 11\) W",
    r"\(I_1 - I_2 = \frac{P'}{4\pi r_1^2} - \frac{P}{4\pi r_2^2} = \frac{11}{4\pi}\left[\frac{1}{1} - \frac{1}{25}\right]\)",
    r"\(= \frac{11}{4\pi} \times \frac{24}{25} = \frac{264}{\pi} \times 10^{-2} = 84 \times 10^{-2}\ \mathrm{W/m^2}\)"))

at(16)

q(23, "Laws of Motion",
  p(r"A metal wire of length 0.5 m and cross-sectional area \(10^{-4}\ \mathrm{m^2}\) has breaking stress \(5 \times 10^8\ \mathrm{Nm^{-2}}\). A block of 10 kg is attached at one end of the string and is rotating in a horizontal circle. The maximum linear velocity of block will be ____ \(\mathrm{ms^{-1}}\)."),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(T = \frac{mv^2}{\ell} = \frac{10 \times v^2}{0.5} = 20v^2\)",
    r"\(T_{max}\) = Breaking stress \(\times\) Area",
    r"\(= 5 \times 10^8 \times 10^{-4} = 5 \times 10^4\)",
    r"\(20v^2 = 5 \times 10^4\)",
    r"\(V = \sqrt{\frac{1}{4} \times 10^4} = 50\) m/s"))

q(24, "Mechanical Properties of Fluids",
  p(r"The velocity of a small ball of mass 0.3 g and density 8 g/cc when dropped in a container filled with glycerine becomes constant after some time. If the density of glycerine is 1.3 g/cc, then the value of viscous force acting on the ball will be \(x \times 10^{-4}\) N. The value of x is ______. [use \(g = 10\ \mathrm{m/s^2}\)]"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(mg - F_b - F_v = 0\)",
    r"\(F_v = mg - F_b\)",
    r"\(F_v = \frac{4}{3}\pi r^3 \rho_b g - \frac{4}{3}\pi r^3 \rho_\ell g\)",
    r"\(= \rho_b\frac{4}{3}\pi r^3 g\left(1 - \frac{\rho_\ell}{\rho_b}\right)\)",
    r"\(= mg\left(1 - \frac{\rho_\ell}{\rho_b}\right)\)",
    r"\(= 0.3 \times 10^{-3} \times 10\left(1 - \frac{1.3}{8}\right)\)",
    r"\(= 2.5 \times 10^{-3}\) N"))

q(25, "Electromagnetic Waves",
  p(r"A modulating signal \(2\sin(6.28 \times 10^6)t\) is added to the carrier signal \(4\sin(12.56 \times 10^9)t\) for amplitude modulation. The combined signal is passed through a non-linear square law device. The output is then passed through a band pass filter. The bandwidth of the output signal of band pass filter will be __ MHz."),
  [],
  {"value": 2, "tolerance": 0},
  p("Frequencies present",
    r"\(2f_c,\ f_c + f_m,\ f_c,\ f_c - f_m,\ 2f_m,\ f_m\)",
    "After passing through band bass filte.",
    r"\(f_c + f_m,\ f_c,\ f_c - f_m\)",
    r"Band width \(= 2f_m = \frac{2\omega_m}{2\pi} = 2\) MHz"))

at(17)

q(26, "Waves",
  p(r"The speed of a transverse wave passing through a string of length 50 cm and mass 10 g is \(60\ \mathrm{ms^{-1}}\). The area of cross-section of the wire is \(2.0\ \mathrm{mm^2}\) and its Young's modulus is \(1.2 \times 10^{11}\ \mathrm{Nm^{-2}}\). The extension of the wire over its natural length due to its tension will be \(x \times 10^{-5}\) m. The value of x is__."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(V_\omega = \sqrt{\frac{T}{\mu}}\)",
    r"\(60 = \sqrt{\frac{T}{10 \times 10^{-3}} \times 0.5}\)",
    r"\(T = \frac{(60)^2 \times 10^{-2}}{0.5} = 72\) N",
    r"\(\Delta\ell = \frac{F\ell}{Ay} = \frac{72 \times 0.5}{2 \times 10^{-6} \times 1.2 \times 10^{11}}\)",
    r"\(= \frac{72 \times 5}{24} \times 10^{-5} = 15 \times 10^{-5}\)"))

q(27, "Oscillations",
  p(r"The metallic bob of simple pendulum has the relative density 5. The time period of this pendulum is 10 s. If the metallic bob is immersed in water, then the new time period becomes \(5\sqrt{x}\) s. The value of x will be __."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\frac{T_\ell}{T} = \sqrt{\frac{g}{g\left(1 - \frac{\rho_\ell}{\rho}\right)}} = \sqrt{\frac{1}{1 - \frac{1}{5}}} = \frac{\sqrt{5}}{2}\)",
    r"\(T_\ell = 5\sqrt{5}\)",
    r"\(x = 5\)"))

at(18)

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A 8 V Zener diode along with a series resistance R is connected across a 20 V supply (as shown in the figure). If the maximum Zener current is 25 mA, then the minimum value of R will be_______ \(\Omega\).",
    img(28, 18, (185, 207, 600, 410), "a 20 V battery in series with a resistor R, with a Zener diode and a load resistor RL connected in parallel across the combination")),
  [],
  {"value": 480, "tolerance": 0},
  p(img(28, 18, (165, 500, 540, 695), "the same circuit with 12 V across R, 8 V across the Zener diode carrying a maximum current of 25 mA, and the 20 V battery current i"),
    r"\(i = \frac{V}{R_{min}}\)",
    r"\(R_{min} = \frac{V}{i} = \frac{12}{25 \times 10^{-3}} = 480\ \Omega\)"))

q(29, "Nuclei",
  p(r"Two radioactive materials A and B have decay constants \(25\lambda\) and \(16\lambda\) respectively. If initially they have the same number of nuclei, then the ratio of the number of nuclei of B to that of A will be \"e\" after a time \(\frac{1}{a\lambda}\). The value of a is ______."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(N_0 \xrightarrow{16\lambda} N_1 = N_0 e^{-16\lambda t}\)   (t = 0 to t = t)",
    r"\(N_0 \xrightarrow{25\lambda} N_2 = N_0 e^{-25\lambda t}\)   (t = 0 to t = t)",
    r"Given \(\frac{N_1}{N_2} = e\)",
    r"\(\frac{N_0 e^{-16\lambda t}}{N_0 e^{-25\lambda t}} = e\)",
    r"\(\Rightarrow e^{9\lambda t} = e\)",
    r"\(\Rightarrow 9\lambda t = 1\)",
    r"\(\Rightarrow t = \frac{1}{9\lambda}\)",
    "Ans. a = 9"))

at(19)

q(30, "Alternating Current",
  p(r"A capacitor of capacitance 500 \(\mu\)F is charged completely using a dc supply of 100 V. It is now connected to an inductor of inductance 50 mH to form an LC circuit. The maximum current in LC circuit will be ___ A."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(q = 500 \times 10^{-6} \times 100 = 5 \times 10^{-2}\) C",
    "If connected to LC",
    r"\(\frac{q^2}{2C} = \frac{1}{2}Li^2\)",
    r"\(i = \frac{q}{\sqrt{LC}} = \frac{5 \times 10^{-2}}{\sqrt{50 \times 10^{-3} \times 500 \times 10^{-6}}} = \frac{5 \times 10^{-2}}{5 \times 10^{-3}} = 10\) A"))

paper.save()
