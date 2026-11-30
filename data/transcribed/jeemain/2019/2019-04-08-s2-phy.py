"""8 Apr 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p(r"A Solid sphere and solid cylinder of identical radii approach an incline with the same linear velocity (See figure). Both roll without slipping all throughout. The two climb maximum heights \(h_{sph}\) and \(h_{cyl}\) on the incline. The ratio \(\frac{h_{sph}}{h_{cyl}}\) is given by",
    img(1, 1, (480, 565, 740, 700), "a solid disc-shaped body rolling along a horizontal surface towards an incline that rises to the right")),
  opts(r"\(\frac{2}{\sqrt{5}}\)", r"\(\frac{14}{15}\)", r"\(\frac{4}{5}\)", "1"),
  ["B"],
  p(r"\(\frac{1}{2}mv^2(1+\eta) = mgh\)",
    r"\(h \propto 1 + \eta\)",
    r"\(\frac{h_{sp}}{h_{cyl}} = \frac{1+\frac{2}{5}}{1+\frac{1}{2}} = \frac{7/5}{3/2} = \frac{14}{15}\)"))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a line of sight radio communication, a distance of about 50 km is kept between the transmitting and receiving antennas. If the height of the receiving antenna is 70m, then the minimum height of the transmitting antenna should be – (Radius of the Earth = \(6.4 \times 10^6\) m)."),
  opts("32 m", "51 m", "40 m", "20 m"),
  ["A"],
  p(r"\(D = \sqrt{2Rh_T} + \sqrt{2Rh_R}\)",
    r"\(50 \times 10^3 = \sqrt{2Rh_T} + \sqrt{2Rh_R}\)",
    r"\(h_T = \left[5 \times 10^4 - \sqrt{2 \times 6.4 \times 10^6 \times 70}\right]^2\)",
    r"\(h_T \simeq 32\) m"))

at(2)

q(3, "System of Particles and Rotational Motion",
  p(r"A rectangular solid box of length 0.3 m is held horizontally, with one of its sides on the edge of a platform of height 5 m. When released, it slips off the table in a very short time \(\tau = 0.01\) s, remaining essentially horizontal. The angle by which it would rotate when it hits the ground will be (in radians) close to –",
    img(3, 2, (500, 190, 725, 370), "a rectangular box of length l lying horizontally with its end on the edge of a platform of height h above the ground")),
  opts("0.5", "0.02", "0.28", "0.3"),
  ["A"],
  p(r"\(\alpha = \frac{MgL/2}{ML^2/3} = \frac{3g}{2L}\)",
    r"\(\omega = \frac{3g}{2L}\tau = \frac{30(0.01)}{2(0.3)} = 0.5\)",
    r"\(t = \sqrt{\frac{2 \times 5}{10}} = 1\) sec",
    r"\(\Delta\theta = \omega t = (0.5)(1) = 0.5\) Rad"))

q(4, "Mechanical Properties of Solids",
  p(r"Young's moduli of two wires A and B are in the ratio 7 : 4. Wire A is 2 m long and has radius R. Wire B is 1.5 m long and has radius 2 mm. If the two wires stretch by the same length for a given load, then the value of R is close to -"),
  opts("1.9 mm", "1.7 mm", "1.3 mm", "1.5 mm"),
  ["B"],
  p(r"\(\frac{F}{A} = Y\frac{\Delta\ell}{\ell}\)",
    r"\(F \propto \frac{AY}{\ell}\)",
    r"\(\frac{A_1Y_1}{\ell_1} = \frac{A_2Y_2}{\ell_2}\)",
    r"\(\frac{R^2(7)}{2} = \frac{2^2(4)}{1.5}\)",
    r"\(R = 1.74\)"))

q(5, "Motion in a Straight Line",
  p("A particle starts from origin O from rest and moves with a uniform acceleration along the positive x-axis. Identify all figures that correctly represent the motion qualitatively. (a = acceleration, v = velocity, x = displacement, t = time)",
    img(5, 2, (185, 1190, 1040, 1345), "four graphs: (A) acceleration a against time t, a horizontal straight line; (B) velocity v against t, a straight line rising from the origin; (C) displacement x against t, a curve starting above the origin with decreasing slope and levelling off; (D) displacement x against t, a curve from the origin with increasing slope")),
  opts("(A)", "(A), (B), (D)", "(B), (C)", "(A), (B), (C)"),
  ["B"],
  p(r"\(a = \text{constant}\)",
    r"\(v \propto t\)",
    img(5, 3, (400, 160, 590, 300), "graph of velocity v against time t, a straight line rising from the origin"),
    r"\(x \propto t^2\)",
    img(5, 3, (400, 305, 590, 460), "graph of displacement x against time t, a curve from the origin with increasing slope")))

at(3)

q(6, "Electrostatic Potential and Capacitance",
  p(r"The electric field in a region is given by \(\vec{E} = (Ax + B)\hat{i}\), where E is in \(\text{NC}^{-1}\) and x is in metres. The value of constants are A = 20 SI unit and B = 10 SI unit. If the potential at x =1 is \(V_1\) and that at x = –5 is \(V_2\), then \(V_1 - V_2\) is"),
  opts("–520 V", "180 V", "–48 V", "320 V"),
  ["B"],
  p(r"\(\Delta V = \frac{A}{2}\left[x^2\right]_1^{-5} + B\left[x\right]_1^{-5}\)",
    r"\(= 10(24) - 60\)",
    r"\(= 180\)"))

q(7, "Gravitation",
  p("A rocket has to be launched from earth in such a way that it never returns. If E is the minimum energy delivered by the rocket launcher, what should be the minimum energy that the launcher should have if the same rocket is to be launched from the surface of the moon? Assume that the density of the earth and the moon are equal and that of earth's volume is 64 times the volume of the moon."),
  opts(r"\(\frac{E}{4}\)", r"\(\frac{E}{32}\)", r"\(\frac{E}{16}\)", r"\(\frac{E}{64}\)"),
  ["C"],
  p(r"\(E \propto R^2\)",
    r"\(\frac{E'}{E} = \frac{R^2}{16R^2}\)",
    r"\(E' = \frac{E}{16}\)"))

q(8, "Oscillations",
  p(r"A damped harmonic oscillator has a frequency of 5 oscillations per second. The amplitude drops to half its value for every 10 oscillations. The time it will take to \(\frac{1}{1000}\) of the original amplitude is close to -"),
  opts("50 s", "100 s", "10 s", "20 s"),
  ["D"],
  p(r"\(T = 2\) sec",
    r"\((2)^{10} \simeq 1024\)",
    r"So time \(t = 10\,T\)",
    r"\(= 20\) sec"))

at(4)

q(9, "Units and Measurement",
  p("In a simple pendulum experiment for determination of acceleration due to gravity (g), time taken for 20 oscillations is measured by using a watch of 1 second least count. The mean value of time taken comes out to be 30 s. The length of pendulum is measured by using a meter scale of least count 1 mm and the value obtained is 55.0 cm. The percentage error in the determination of g is close to -"),
  opts("0.7 %", "6.8 %", "0.2 %", "3.5 %"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(g = \frac{4\pi^2\ell}{T^2}\)",
    r"\(\left|\frac{\Delta g}{g}\right| = \left|\frac{\Delta\ell}{\ell}\right| + 2\left|\frac{\Delta T}{T}\right|\)",
    r"\(\%\left|\frac{\Delta g}{g}\right| = \frac{0.1}{55} \times 100 + 2\frac{1}{30} \times 100\)",
    r"\(= 6.8\ \%\)"))

q(10, "Dual Nature of Radiation and Matter",
  p(r"A nucleus A, with a finite de-broglie wavelength \(\lambda_A\), undergoes spontaneous fission into two nuclei B and C of equal mass. B flies in the same direction as that of A, while C flies in the opposite direction with a velocity equal to half of that of B. The de-broglie wavelengths \(\lambda_B\) and \(\lambda_C\) of B and C are respectively -"),
  opts(r"\(\lambda_A, \frac{\lambda_A}{2}\)", r"\(\lambda_A, 2\lambda_A\)", r"\(2\lambda_A, \lambda_A\)", r"\(\frac{\lambda_A}{2}, \lambda_A\)"),
  ["D"],
  p(img(10, 4, (180, 800, 460, 895), "momentum arrows: nucleus A with momentum P_A to the right; after fission C moves left with momentum P_B/2 and B moves right with momentum P_B"),
    r"\(\lambda_B = \frac{\lambda_A}{2}\); \(\lambda_C = 2\lambda_B = \lambda_A\)",
    r"\(P_A = P_B - \frac{P_B}{2} \Rightarrow P_B = 2P_A\)"))

q(11, "Electromagnetic Waves",
  p("The magnetic field of an electromagnetic wave is given by –",
    r"\(\vec{B} = 1.6 \times 10^{-6}\cos(2 \times 10^7 z + 6 \times 10^{15}t)(2\hat{i} + \hat{j})\ \frac{\text{Wb}}{\text{m}^2}\)",
    "The associated electric field will be -"),
  opts(r"\(\vec{E} = 4.8 \times 10^2\cos(2 \times 10^7 z + 6 \times 10^{15}t)(-\hat{i} + 2\hat{j})\ \frac{\text{V}}{\text{m}}\)",
       r"\(\vec{E} = 4.8 \times 10^2\cos(2 \times 10^7 z - 6 \times 10^{15}t)(2\hat{i} + \hat{j})\ \frac{\text{V}}{\text{m}}\)",
       r"\(\vec{E} = 4.8 \times 10^2\cos(2 \times 10^7 z + 6 \times 10^{15}t)(\hat{i} - 2\hat{j})\ \frac{\text{V}}{\text{m}}\)",
       r"\(\vec{E} = 4.8 \times 10^2\cos(2 \times 10^7 z - 6 \times 10^{15}t)(-2\hat{j} + \hat{i})\ \frac{\text{V}}{\text{m}}\)"),
  ["C"],
  p(r"\(E_0 = CB_0\)",
    r"\(= 3 \times 10^8 \times 1.6 \times 10^{-6}\)",
    r"\(= 4.8 \times 10^2\)",
    img(11, 5, (180, 235, 365, 340), "the vectors B and E drawn at an angle to each other in the plane perpendicular to the Z-direction, which points out of the page")))

at(5)

q(12, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has 1\(\mu\)F capacitance. One of its two plates is given +2\(\mu\)C charge and the other plate, +4 \(\mu\)C charge. The potential difference developed across the capacitor is -"),
  opts("1V", "2V", "3V", "5V"),
  ["A"],
  p(r"\(q_{cap} = \frac{4-2}{2} = 1\mu\text{C}\)",
    r"\(V = \frac{q}{C} = \frac{10^{-6}}{10^{-6}} = 1\) volt"))

q(13, "System of Particles and Rotational Motion",
  p("A uniform rectangular thin sheet ABCD of mas M has length a and breadth b, as shown in the figure. If the shaded portion HBGO is cut-off, the coordinates of the centre of mass of the remaining portion will be -",
    img(13, 5, (465, 705, 765, 900), "rectangle ABCD with A(0, b), B(a, b), C(a, 0), D(0, 0); H is the midpoint of AB, F the midpoint of DC, E the midpoint of AD and G the midpoint of BC; O(a/2, b/2) is the centre; the upper right quarter HBGO is shaded as cut off")),
  opts(r"\(\left(\frac{5a}{3}, \frac{5b}{3}\right)\)", r"\(\left(\frac{2a}{3}, \frac{2b}{3}\right)\)",
       r"\(\left(\frac{5a}{12}, \frac{5b}{12}\right)\)", r"\(\left(\frac{3a}{4}, \frac{3b}{4}\right)\)"),
  ["C"],
  p(r"\(X_C = \frac{2m\left(\frac{a}{4}\right) + m\left(\frac{3a}{4}\right)}{3m} = \frac{5a}{12}\)",
    r"\(Y_C = \frac{2m\left(\frac{b}{2}\right) + m\left(\frac{b}{4}\right)}{3m} = \frac{5b}{12}\)"))

q(14, "Ray Optics and Optical Instruments",
  p("A convex lens (of focal length 20 cm) and a concave mirror, having their principal axes along the same lines, are kept 80 cm apart from each other. The concave mirror is to the right of the convex lens. When an object is kept at a distance of 30 cm to the left of the convex lens, its image remains at the same position even if the concave mirror is removed. The maximum distance of the object for which this concave mirror, by itself would produce a virtual image would be -"),
  opts("20 cm", "10 cm", "25 cm", "30 cm"),
  ["B"],
  p(img(14, 6, (180, 160, 590, 340), "ray diagram: an object 30 cm to the left of a convex lens, with a concave mirror 80 cm from the object position; rays from the lens converge to an image 60 cm from the lens that lies at the centre of curvature R of the mirror, so the rays retrace their path"),
    r"\(\frac{1}{v} - \frac{1}{-30} = \frac{1}{20} \Rightarrow v = 60\text{cm}\)",
    r"\(R = 2f = 20\) cm",
    r"\(f = 10\) cm",
    "Max distance for virtual image = f = 10 cm"))

at(6)

q(15, "Electric Charges and Fields",
  p("A electric dipole is formed by two equal and opposite charge q with separation d. The charges have same mass m. It is kept in a uniform electric field E. If it is slightly rotated from its equilibrium orientation, then its angular frequency \\(\\omega\\) is -"),
  opts(r"\(\sqrt{\frac{qE}{2md}}\)", r"\(\sqrt{\frac{2qE}{md}}\)", r"\(2\sqrt{\frac{qE}{md}}\)", r"\(\sqrt{\frac{qE}{md}}\)"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{I}{pE}} = 2\pi\sqrt{\frac{md^2/2}{qdE}} = 2\pi\sqrt{\frac{md}{2qE}} \Rightarrow \omega = \sqrt{\frac{2qE}{md}}\)"))

q(16, "Current Electricity",
  p("A cell of internal resistance r drives current through an external resistance R. The power delivered by the cell to the external resistance will be maximum when -"),
  opts("R = 1000r", "R = 0.001r", "R = 2r", "R = r"),
  ["D"],
  p("For maximum power transfer", r"\(R = r\)"))

q(17, "Wave Optics",
  p("Calculate the limit of resolution of a telescope objective having a diameter of 200 cm, if it has to detect light of wavelength 500 nm coming from a star."),
  opts(r"\(152.5 \times 10^{-9}\) radian", r"\(457.5 \times 10^{-9}\) radian", r"\(610 \times 10^{-9}\) radian", r"\(305 \times 10^{-9}\) radian"),
  ["D"],
  p(r"\(\Delta\theta = \frac{1.22\lambda}{d} = \frac{1.22 \times 500 \times 10^{-9}}{200 \times 10^{-2}} = 305 \times 10^{-9}\) rad"))

at(7)

q(18, "Magnetism and Matter",
  p(r"Two magnetic dipoles X and Y are placed at a separation d, with their axes perpendicular to each other. The dipole moment of Y is twice that of X. A particle of charge q is passing through their midpoint P, at angle \(\theta = 45\)° with the horizontal line, as shown in figure. What would be the magnitude of force on the particle at that instant? (d is much larger than the dimensions of the dipole)",
    img(18, 7, (500, 105, 745, 277), "dipole X (moment M) lies horizontally on the left with its S end to the left and N end towards P; dipole Y (moment 2M) stands vertically on the right with S above and N below; the separation between them is d; the charged particle at their midpoint P moves at angle theta to the horizontal line")),
  opts("0", r"\(\left(\frac{\mu_0}{4\pi}\right)\frac{M}{\left(\frac{d}{2}\right)^3} \times qv\)", r"\(\sqrt{2}\left(\frac{\mu_0}{4\pi}\right)\frac{M}{\left(\frac{d}{2}\right)^3} \times qv\)", r"\(\left(\frac{\mu_0}{4\pi}\right)\frac{2M}{\left(\frac{d}{2}\right)^3} \times qv\)"),
  ["A"],
  p(img(18, 7, (180, 400, 300, 510), "vector triangle with B1 horizontal, B2 vertical and their resultant B at 45 degrees to B1"),
    r"\(B_1 = \frac{\mu_0}{4\pi}\frac{2(M)}{(d/2)^3}\)",
    r"\(B_2 = \frac{\mu_0}{4\pi}\frac{(2M)}{(d/2)^3}\)",
    r"\(B_1 = B_2\)",
    r"\(\vec{V}\) is along \(\vec{B}\) thus \(\vec{F}_{net} = \vec{0}\)"))

q(19, "Electrostatic Potential and Capacitance",
  p("A positive point charge is released from rest at a distance \\(r_0\\) from a position line chare with uniform density. The speed (v) of the point charge, as a function of instantaneous distance r from line charge, is proportional to –",
    img(19, 7, (530, 815, 700, 950), "a long vertical line charge with a positive point charge at distance r_0 from it on the right")),
  opts(r"\(v \propto e^{+r/r_0}\)", r"\(v \propto \ell n\left(\frac{r}{r_0}\right)\)", r"\(v \propto \left(\frac{r}{r_0}\right)\)", r"\(v \propto \sqrt{\ell n\left(\frac{r}{r_0}\right)}\)"),
  ["D"],
  p(r"\(E \propto \frac{1}{r}\)",
    r"\(\Delta V \propto \ell n\left(\frac{r}{r_0}\right)\)",
    r"\(\frac{1}{2}mv^2 \propto \ell n\left(\frac{r}{r_0}\right)\)",
    r"\(v \propto \sqrt{\ell n\left(\frac{r}{r_0}\right)}\)"))

at(8)

q(20, "Alternating Current",
  p(r"A circuit connected to an ac source of emf \(e = e_0\sin(100t)\) with t in seconds, gives a phase difference of \(\frac{\pi}{4}\) between the emf e and current i. Which of the following circuits will exhibit this ?"),
  opts(r"RL circuit with R = 1 k\(\Omega\) and L = 10 mH", r"RL circuit with R = 1 k\(\Omega\) and L = 1 mH",
       r"RC circuit with R = 1 k\(\Omega\) and C = 1\(\mu\)F", r"RC circuit with R = 1 k\(\Omega\) and C = 10\(\mu\)F"),
  ["D"],
  p(r"\(X_C = R\)",
    r"\(\frac{1}{\omega C} = R\)",
    r"\(\frac{1}{100} = RC\)",
    r"\(R = 10^3\ \Omega\)",
    r"\(C = 10^{-5}\) F"))

q(21, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A common emitter amplifier circuit, built using an npn transistor, is shown in the figure. Its dc current gain is 250, \(R_C = 1\ \text{k}\Omega\) and \(V_{CC} = 10\)V. What is the minimum base current for \(V_{CE}\) to reach saturation ?",
    img(21, 8, (450, 555, 750, 725), "common emitter circuit with an npn transistor: the base is connected through resistor R_B to battery V_B, the collector through resistor R_C to battery V_CC, and the emitter and both batteries are earthed")),
  opts(r"10 \(\mu\)A", r"100 \(\mu\)A", r"40 \(\mu\)A", r"7 \(\mu\)A"),
  ["C"],
  p(r"\(V_{CC} - I_CR_C = 0\)",
    r"\(10 - I_C \times 10^3 = 0\)",
    r"\(I_C = 10^{-2}\)",
    r"\(I_B = \frac{I_C}{\beta} = \frac{10^{-2}}{250} = 40\mu\text{A}\)"))

q(22, "Current Electricity",
  p(r"In the circuit shown, a four-wire potentiometer is made of a 400 cm long wire, which extends between A and B. The resistance per unit length of the potentiometer wire is r = 0.01\(\Omega\)/cm. If an ideal voltmeter is connected as shown with jockey J at 50 cm from end A, the expected reading of the voltmeter will be –",
    img(22, 8, (440, 1030, 780, 1240), "a four-wire potentiometer between A and B: a battery pair of 1.5 V, 1.5 V with internal resistances 0.5 ohm, 0.5 ohm and a 1 ohm resistor in series with the wire; an ideal voltmeter connected between A and the jockey J, which is 50 cm from A; the wire is folded with segments of 100 cm")),
  opts("0.75 V", "0.25 V", "0.50 V", "0.20 V"),
  ["B"],
  p(r"\(i = \frac{3}{1+1+4} = 0.5\text{A}\)",
    r"\(V = 0.5 \times 0.5 = 0.25\) volt"))

at(9)

q(23, "Kinetic Theory",
  p(r"The temperature, at which the root mean square velocity of hydrogen molecules equals their escape velocity from the earth, is closest to – [Boltzmann Constant \(k_B = 1.38 \times 10^{-23}\) J/K ; Avogadro Number \(N_A = 6.02 \times 10^{26}\)/ kg; Radius of Earth : \(6.4 \times 10^6\) m; Gravitational acceleration on earth = 10 \(\text{ms}^{-2}\)]"),
  opts("650 K", r"\(3 \times 10^5\) K", "800 K", r"\(10^4\) K"),
  ["D"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{2GM_E}{R_E}}\)",
    r"\(\frac{3 \times 8.314 \times T}{2 \times 10^{-3}} = (11.2 \times 10^3)^2\)",
    r"\(T = 10^4\) K"))

q(24, "Moving Charges and Magnetism",
  p("Two very long, straight, and insulated wires are kept at 90° angle from each other in xy- plane as shown in the figure",
    img(24, 9, (450, 440, 780, 670), "two perpendicular long insulated wires in the xy-plane, a vertical one and a horizontal one, each carrying current I (arrows shown along them); the point P lies at distance d to the right of the vertical wire and distance d above the horizontal wire; x and y axes are drawn at the top right"),
    "These wires carry currents of equal magnitude I, whose directions are shown in the figure. The net magnetic field at point P will be -"),
  opts("Zero", r"\(-\frac{\mu_0 I}{2\pi d}(\hat{x} + \hat{y})\)", r"\(\frac{\mu_0 I}{2\pi d}(\hat{x} + \hat{y})\)", r"\(\frac{+\mu_0 I}{\pi d}(\hat{z})\)"),
  ["A"],
  p(r"\(\vec{B} = \frac{\mu_0 i}{2\pi d}\hat{k} - \frac{\mu_0 i}{2\pi d}\hat{k}\)",
    r"\(\vec{B} = \vec{0}\)"))

q(25, "Work, Energy and Power",
  p(r"A body of mass \(m_1\) moving with an unknown velocity of \(v_1\hat{i}\), undergoes a collinear collision with a body of mass \(m_2\) moving with a velocity \(v_2\hat{i}\). After collision, \(m_1\) and \(m_2\) move with velocities of \(v_3\hat{i}\) and \(v_4\hat{i}\), respectively. If \(m_2 = 0.5\ m_1\) and \(v_3 = 0.5\ v_1\), then \(v_1\) is -"),
  opts(r"\(v_4 - \frac{v_2}{4}\)", r"\(v_4 + v_2\)", r"\(v_4 - \frac{v_2}{2}\)", r"\(v_4 - v_2\)"),
  ["D"],
  p(r"\(m_1v_1\hat{i} + m_2v_2\hat{i} = m_1(0.5v_1)\hat{i} + m_2v_4\hat{i}\)",
    r"\(m_1v_1\hat{i} + \frac{m_1v_2}{2}\hat{i} = \frac{m_1v_1}{2}\hat{i} + \frac{m_1v_4}{2}\hat{i}\)",
    r"\(v_1 = v_4 - v_2\)"))

q(26, "Nuclei",
  p(r"The ratio of mass densities of nuclei of \(^{40}\text{Ca}\) and \(^{16}\text{O}\) is close to -"),
  opts("0.1", "2", "5", "1"),
  ["D"],
  p(r"\(\rho_{nucleus} \propto (A)^0\) [independent of mass number]",
    r"\(\frac{\rho_{Ca}}{\rho_O} = \frac{1}{1}\)",
    "1 : 1"))

at(10)

q(27, "Current Electricity",
  p(r"In the figure shown, what is the current (in Ampere) drawn from the battery? You are given – \(R_1 = 15\Omega\), \(R_2 = 10\Omega\), \(R_3 = 20\Omega\), \(R_4 = 5\Omega\), \(R_5 = 25\Omega\), \(R_6 = 30\Omega\), E = 15V",
    img(27, 10, (470, 160, 750, 320), "circuit: battery E with R_1 in the top branch and R_6 in the bottom branch; R_2 as a vertical middle branch; then R_3 on top, R_4 on the right side and R_5 at the bottom forming a loop in parallel with R_2")),
  opts("7/18", "20/3", "9/32", "13/24"),
  ["C"],
  p(img(27, 10, (180, 400, 450, 550), "the same circuit with values: battery 15 V, 15 ohm and 30 ohm in the outer branches, 10 ohm in the middle, 20 ohm, 5 ohm and 25 ohm in the right loop"),
    r"\(i = \frac{15}{45 + \frac{25}{3}} = \frac{3}{9 + \frac{5}{3}} = \frac{9}{32}\)"))

q(28, "Units and Measurement",
  p("If surface tension (S), Moment of Inertia (I) and Plank's constant (h), were to be taken as the fundamental units, the dimensional formula for linear momentum would be-"),
  opts(r"\(S^{3/2}I^{1/2}h^0\)", r"\(S^{1/2}I^{1/2}h^{-1}\)", r"\(S^{1/2}I^{3/2}h^{-1}\)", r"\(S^{1/2}I^{1/2}h^0\)"),
  ["D"],
  p(r"\(p \propto \sqrt{\text{mass} \times \text{Energy}}\)",
    r"\(\propto \sqrt{mR^2S}\)",
    r"\(\propto \sqrt{IS}\)",
    r"\([p] = \left[I^{\frac{1}{2}}S^{\frac{1}{2}}\right]\)"))

q(29, "Motion in a Plane",
  p(r"Let \(|\vec{A_1}| = 3, |\vec{A_2}| = 5\) and \(|\vec{A_1} + \vec{A_2}| = 5\). The value of \((2\vec{A_1} + 3\vec{A_2}) \bullet (3\vec{A_1} - 2\vec{A_2})\) is -"),
  opts("–112.5", "–106.5", "–118.5", "–99.5"),
  ["C"],
  p(r"\((2\vec{A_1} + 3\vec{A_2}) \cdot (3\vec{A_1} - 2\vec{A_2})\)",
    r"\(= 6A_1^2 - 4\vec{A_1} \cdot \vec{A_2} + 9\vec{A_1} \cdot \vec{A_2} - 6A_2^2\)",
    r"\(= 6(A_1^2 - A_2^2) + 5A_1A_2\cos\theta\)",
    r"\(= -96 + 5A_1A_2\cos\theta\)",
    r"\(A^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\theta\)",
    r"\(25 = 9 + 25 + 2A_1A_2\cos\theta\)",
    r"\(A_1A_2\cos\theta = -\frac{9}{2}\)",
    r"\(= -96 - \frac{5 \times 9}{2} = -118.5\)"))

at(11)

q(30, "Thermodynamics",
  p("The given diagram shows four processes i.e., isochoric, isobaric, isothermal and adiabatic. The correct assignment of the processes, in the same order is given by -",
    img(30, 11, (540, 160, 720, 320), "P-V diagram with four processes starting from the same point: a is a horizontal line to the right, b and c are falling curves with c steeper than b, and d is a vertical line straight down")),
  opts("d a b c", "a d c b", "a d b c", "d a c b"),
  ["A"],
  p(r"\(a \rightarrow\) isobaric",
    r"\(d \rightarrow\) isochoric",
    r"\(b \rightarrow\) isothermal",
    r"\(c \rightarrow\) adiabatic",
    "(d a b c)"))

paper.save()
