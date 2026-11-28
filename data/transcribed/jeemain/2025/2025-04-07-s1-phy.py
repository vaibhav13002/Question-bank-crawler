"""7 Apr 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Kinetic Theory",
  p("Match the <strong>List-I</strong> with <strong>List-II</strong>",
    "<strong>List-I</strong>",
    "A. Triatomic rigid gas",
    "B. (Diatomic non-rigid gas)",
    "C. Monoatomic gas",
    "D. Diatomic rigid gas",
    "<strong>List-II</strong>",
    r"I. \(\frac{C_P}{C_V} = \frac{5}{3}\)",
    r"II. \(\frac{C_P}{C_V} = \frac{7}{5}\)",
    r"III. \(\frac{C_P}{C_V} = \frac{4}{3}\)",
    r"IV. \(\frac{C_P}{C_V} = \frac{9}{7}\)",
    "Choose the correct answer from the options given below"),
  opts("A-II, B-IV, C-I, D-III", "A-III, B-IV, C-I, D-II", "A-III, B-II, C-IV, D-I", "A-IV, B-II, C-III, D-I"),
  ["B"],
  p(r"\(\gamma = \frac{C_p}{C_v}\)",
    r"\(\because C_v = \frac{f}{2}R\)",
    r"\(\gamma = 1 + \frac{2}{f}\)",
    "for monoatomic dof = 3",
    "for diatomic rigid = 5",
    "diatomic non-rigid = 7",
    "triatomic non-linear rigid = 6"))

q(27, "Alternating Current",
  p(r"An ac current is represented as \(i = 5\sqrt{2} + 10\cos\left(650\pi t + \frac{\pi}{6}\right)\) Amp. The r.m.s. value of the current is"),
  opts("10 Amp", r"\(5\sqrt{2}\) Amp", "50 Amp", "100 Amp"),
  ["A"],
  p(r"\(i = a + b\sin(\omega t)\)",
    r"\(i^2 = a^2 + b^2\sin^2\omega t + 2ab\sin(\omega t)\)",
    r"\(\langle i^2 \rangle = a^2 + \frac{b^2}{2} + 0\)",
    r"\(i_{rms} = \sqrt{a^2 + \frac{b^2}{2}}\)",
    r"\(= \sqrt{(5\sqrt{2})^2 + \frac{(10)^2}{2}}\)",
    r"\(= \sqrt{50 + 50} = \sqrt{100} = 10\)"))

at(3)

q(28, "Magnetism and Matter",
  p(r"The percentage increase in magnetic field (B) when space within a current carrying solenoid is filled with magnesium (magnetic susceptibility \(\chi_{Mg} = 1.2 \times 10^{-5}\)) is:"),
  opts(r"\(\frac{5}{6} \times 10^{-4}\%\)", r"\(\frac{5}{6} \times 10^{-5}\%\)", r"\(\frac{6}{5} \times 10^{-3}\%\)", r"\(\frac{5}{3} \times 10^{-5}\%\)"),
  ["C"],
  p(r"\(B = \mu_0 \cdot n \cdot i\)",
    r"\(B' = \mu_0 \cdot \mu_r \cdot n \cdot i\)",
    r"\(\frac{B' - B}{B} \times 100 = \frac{\mu_r - 1}{1} \times 100\)",
    r"\(= \frac{x}{1} \times 100\)",
    r"\(= 1.2 \times 10^{-3}\)",
    r"\(= \frac{6}{5} \times 10^{-3}\ \%\)"))

q(29, "Electrostatic Potential and Capacitance",
  p(r"Two charges \(q_1\) and \(q_2\) are separated by a distance of 30 cm. A third charge \(q_3\) initially at 'C' as shown in the figure, is moved along the circular path of radius 40 cm from C to D. If the difference in potential energy due to movement of \(q_3\) from C to D is given by \(\frac{q_3 K}{4\pi\epsilon_0}\), the value of K is:",
    img(29, 3, (495, 612, 690, 765), "charge q1 at A, q2 at B 30 cm from A, point C 40 cm above A, point D on the line AB beyond B with AD = 40 cm; q3 moves along the circular arc from C to D")),
  opts(r"\(8q_2\)", r"\(6q_2\)", r"\(8q_1\)", r"\(6q_1\)"),
  ["A"],
  p(r"\(\Delta U = q_3(V_D - V_C)\)",
    r"\(= q_3\left[\frac{kq_2}{BD} - \frac{kq_2}{BC}\right]\)",
    r"\(= q_3 \times \frac{1}{4\pi\epsilon_0} \cdot q_2\left[\frac{1}{0.1} - \frac{1}{0.5}\right]\)",
    r"\(= q_3 \times \frac{q_2}{4\pi\epsilon_0} \times 8\)",
    r"\(= \left(\frac{q_3}{4\pi\epsilon_0}\right) \times (8q_2)\)",
    r"\(= K = 8q_2\)"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the following circuit, the reading of the ammeter will be (Take Zener breakdown voltage = 4V)",
    img(30, 3, (395, 1155, 790, 1340), "12 V battery in series with a 100 ohm resistor, feeding a Zener diode in parallel with a voltmeter and a 400 ohm resistor in series with an ammeter")),
  opts("60 mA", "80 mA", "10 mA", "24 mA"),
  ["C"],
  p(img(30, 4, (170, 140, 580, 350), "12 volt battery, 100 ohm resistor, Zener diode in parallel with a 400 ohm resistor"),
    "Suppose the breakdown is not occurring.",
    r"\(i = \frac{12}{500} = 24\ \mathrm{mA}\)",
    r"\(\Delta V_{400\Omega} = IR = (24 \times 10^{-3})(400) = 9.6\) volt",
    "So the zener breakdown will occur. So the voltage across the zener diode will be 4 volt.",
    r"The current through the ammeter \(= \frac{\Delta V}{R} = \frac{4}{400} = 10\ \mathrm{mA}\)"))

at(4)

q(31, "Atoms",
  p("For a hydrogen atom, the ratio of the largest wavelength of Lyman series to that of the Balmer series is"),
  opts("3 : 4", "27 : 5", "5 : 27", "5 : 36"),
  ["C"],
  p(r"\(\frac{1}{\lambda} = R\left[\frac{1}{n_f^2} - \frac{1}{n_i^2}\right]\)",
    r"\(\frac{1}{\lambda_1} = R\left[\frac{1}{1^2} - \frac{1}{2^2}\right] = \frac{3R}{4}\)",
    r"For Balmer \(\frac{1}{\lambda_2} = R\left[\frac{1}{2^2} - \frac{1}{3^2}\right] = R \times \frac{5}{36}\)",
    r"\(\lambda_2 = \frac{36}{5R}\),  \(\frac{\lambda_1}{\lambda_2} = \frac{4}{3R} \times \frac{5R}{36} = \frac{5}{27}\)"))

q(32, "Mechanical Properties of Solids",
  p(r"Two wires A and B are made of same material having ratio of lengths \(\frac{L_A}{L_B} = \frac{1}{3}\) and their diameters ratio \(\frac{d_A}{d_B} = 2\). If both the wires are stretched using same force, what would be the ratio of their respective elongation?"),
  opts("1 : 3", "3 : 4", "1 : 6", "1 : 12"),
  ["D"],
  p(r"\(\frac{L_A}{L_B} = \frac{1}{3}\)",
    r"\(\therefore \frac{d_A}{d_B} = \frac{2}{1}\)",
    "If same force is used to stretch both compare elongation",
    r"\(\Delta L = \frac{FL}{AY} \Rightarrow \Delta L \propto \frac{L}{d^2}\)",
    r"\(\frac{\Delta L_A}{\Delta L_B} = \frac{L_A/d_A^2}{L_B/d_B^2} = \frac{1/3}{2^2/1^2} = \frac{1}{3} \cdot \frac{1}{4} = \frac{1}{12}\)"))

at(5)

q(33, "Electromagnetic Waves",
  p(r"If \(\epsilon_0\) denotes the permittivity of free space and \(\phi_E\) is the flux of the electric field through the area bounded by the closed surface, then dimensions of \(\left(\epsilon_0 \frac{d\phi_E}{dt}\right)\) are that of:"),
  opts("electric field", "electric charge", "electric current", "electric potential"),
  ["C"],
  p(r"\(\epsilon_0 \frac{d\phi_E}{dt}\) is displacement current"))

q(34, "Waves",
  p(r"Two harmonic waves moving in the same direction superimpose to form a wave \(x = a\cos(1.5t)\cos(50.5t)\) where t is in seconds. Find the period with which they beat. (close to nearest integer)"),
  opts("1 s", "2 s", "6 s", "4 s"),
  ["B"],
  p(r"\(x = a\cos(1.5t)\cos(50.5t)\)",
    r"\(= \frac{a}{2}\left[\cos(52t) + \cos(49t)\right]\)",
    r"\(f_1 = \frac{52}{2\pi}\) Hz",
    r"\(f_2 = \frac{49}{2\pi}\) Hz",
    r"Beat \(= f_1 - f_2 = \frac{3}{2\pi}\) Hz",
    r"Time period \(= \frac{2\pi}{3} = 2\) sec"))

q(35, "Atoms",
  p(r"In a hydrogen like ion, the energy difference between the 2<sup>nd</sup> excitation energy stage and ground is 108.8 eV. The atomic number of the ion is :"),
  opts("4", "2", "1", "3"),
  ["B"],
  p(r"\(\Delta E = -13.6z^2\left(\frac{1}{n_2^2} - \frac{1}{n_1^2}\right)\)",
    r"\(= -13.6z^2\left(\frac{1}{9} - 1\right)\)",
    r"\(= -13.6z^2 \frac{(-8)}{9}\)",
    r"\(108.8 = \frac{13.6 \times (z)^2 \times (8)}{9}\)",
    r"\(z^2 = \frac{108.8 \times 9}{13.6 \times 8} = 9\)",
    r"\(z = 3\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 4)",
  note="NTA's answer is (2), i.e. Z = 2. Own working: 2nd excited state is n = 3, 108.8 = 13.6 Z^2 (1 - 1/9) gives Z^2 = 9, Z = 3, which is option (4), agreeing with Resonance.")

at(6)

q(36, "Laws of Motion",
  p(r"A cubic block of mass m is sliding down on a inclined plane at 60° with an acceleration of \(\frac{g}{2}\), the value of coefficient of kinetic friction is"),
  opts(r"\(1 - \frac{\sqrt{3}}{2}\)", r"\(\sqrt{3} - 1\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{\sqrt{2}}{3}\)"),
  ["B"],
  p(img(36, 6, (180, 275, 460, 405), "block on an incline with N perpendicular to the plane, mg sin theta and friction mu N along the plane, mg cos theta into the plane"),
    r"\(N = mg\cos\theta\)",
    r"\(a = \frac{mg\sin\theta - \mu N}{m}\)",
    r"\(= g\sin\theta - \mu g\cos\theta\)",
    r"\(\frac{g}{2} = g\sin 60^\circ - \mu g\cos 60^\circ\)",
    r"\(\frac{1}{2} = \frac{\sqrt{3}}{2} - \mu \times \frac{1}{2}\)",
    r"\(\mu = \sqrt{3} - 1\)"))

q(37, "Ray Optics and Optical Instruments",
  p("Two thin convex lenses of focal lengths 30 cm and 10 cm are placed coaxially, 10 cm apart. The power of this combinations is:"),
  opts("5 D", "1 D", "20 D", "10 D"),
  ["D"],
  p(r"\(\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} - \frac{d}{f_1 f_2}\)",
    r"\(\frac{1}{f} = \frac{1}{30} + \frac{1}{10} - \frac{10}{300}\)",
    r"\(\frac{1}{f} = \frac{3}{30} = \frac{1}{10}\)",
    r"\(f = 10\) cm",
    r"Power \(= \frac{1}{0.1} = 10\) D"))

q(38, "Moving Charges and Magnetism",
  p("Uniform magnetic fields of different strengths (B<sub>1</sub> and B<sub>2</sub>), both normal to the plane of the paper exist as shown in the figure. A charged particle of mass m and charge q, at the interface at an instant, moves into the region 2 with velocity v and returns to the interface. It continues to move into region 1 and finally reaches the interface. What is the displacement of the particle during this movement along the interface?",
    img(38, 6, (410, 1145, 760, 1263), "interface line with region 1 above (field B1 into the page) and region 2 below (field B2 into the page)"),
    r"(Consider the velocity of the particle to be normal to the magnetic field and \(B_2 \gt B_1\))"),
  opts(r"\(\frac{mv}{qB_1}\left(1 - \frac{B_2}{B_1}\right)\)", r"\(\frac{mv}{qB_1}\left(1 - \frac{B_1}{B_2}\right) \times 2\)",
       r"\(\frac{mv}{qB_1}\left(1 - \frac{B_1}{B_2}\right)\)", r"\(\frac{mv}{qB_1}\left(1 - \frac{B_2}{B_1}\right) \times 2\)"),
  ["B"],
  p(img(38, 7, (150, 140, 490, 262), "particle path: a semicircle in region 1 from E to P and a smaller semicircle in region 2 from P back to A on the interface"),
    r"\(AE = PE - AP = \frac{2mv}{qB_1} - \frac{2mv}{qB_2}\)",
    r"\(= \frac{2mv}{qB_1}\left(1 - \frac{B_1}{B_2}\right)\)"))

at(7)

q(39, "Work, Energy and Power",
  p(r"An object of mass 1000 g experiences a time dependent force \(\vec{F} = (2t\hat{i} + 3t^2\hat{j})\) N. The power generated by the force at time t is :"),
  opts(r"\((2t^2 + 3t^3)\) W", r"\((2t^2 + 18t^3)\) W", r"\((2t^3 + 3t^5)\) W", r"\((3t^3 + 5t^5)\) W"),
  ["C"],
  p(r"Power \(P = \vec{F} \cdot \vec{v}\)    m = 1 kg",
    r"\(\therefore \vec{a} = \frac{\vec{F}}{m} = 2t\,\hat{i} + 3t^2\,\hat{j}\)",
    r"\(\vec{a} = \frac{d\vec{v}}{dt}\)",
    r"\(\vec{v} = \int (2t\hat{i} + 3t^2\hat{j})\,dt\)",
    r"\(\vec{v} = \frac{2t^2}{2}\hat{i} + \frac{3t^3}{3}\hat{j} = t^2\hat{i} + t^3\hat{j}\)",
    r"Power \(P = \vec{F} \cdot \vec{v} \Rightarrow (2t\hat{i} + 3t^2\hat{j}) \cdot (t^2\hat{i} + t^3\hat{j})\)",
    r"\(P = 2t^3 + 3t^5\)"))

q(40, "Wave Optics",
  p(r"Two plane polarized light waves combine at a certain point whose electric field components are \(E_1 = E_0\sin\omega t\), \(E_2 = E_0\sin\left(\omega t + \frac{\pi}{3}\right)\). Find the amplitude of the resultant wave."),
  opts(r"1.7 \(E_0\)", r"\(E_0\)", r"0.9 \(E_0\)", r"3.4 \(E_0\)"),
  ["A"],
  p(r"\(A_{eq} = \sqrt{A_1^2 + A_2^2 + 2A_1A_2\cos\phi}\)",
    r"\(A_{eq} = \sqrt{E_0^2 + E_0^2 + 2(E_0)(E_0)\cos 60^\circ}\)",
    r"\(A_{eq} = \sqrt{3}E_0 = 1.7E_0\)"))

q(41, "Motion in a Plane",
  p(r"Two projectiles are fired from ground with same initial speeds from same point at angles \((45^\circ + \alpha)\) and \((45^\circ - \alpha)\) with horizontal direction. The ratio of their times of flights is"),
  opts(r"\(\frac{1 + \sin 2\alpha}{1 - \sin 2\alpha}\)", r"\(\frac{1 + \tan\alpha}{1 - \tan\alpha}\)", "1", r"\(\frac{1 - \tan\alpha}{1 + \tan\alpha}\)"),
  ["B"],
  p(r"\(T = \frac{2u\sin\theta}{g} \Rightarrow T \propto \sin\theta\)",
    r"\(\frac{T_1}{T_2} = \frac{\sin(45^\circ - \alpha)}{\sin(45^\circ + \alpha)} = \frac{\sin 45^\circ\cos\alpha - \cos 45^\circ\sin\alpha}{\sin 45^\circ\cos\alpha + \cos 45^\circ\sin\alpha}\)",
    r"\(\frac{T_1}{T_2} = \frac{\cos\alpha - \sin\alpha}{\cos\alpha + \sin\alpha} = \frac{1 - \tan\alpha}{1 + \tan\alpha}\)",
    r"\(= \frac{T_2}{T_1} = \frac{1 + \tan\alpha}{1 - \tan\alpha}\)"))

at(8)

q(42, "Current Electricity",
  p(r"A wire of resistance R is bent into a triangular pyramid as shown in figure with each segment having same length. The resistance between points A and B is R/n. The value of n is:",
    img(42, 8, (490, 400, 700, 565), "triangular pyramid made of six equal resistors, with corners A, B, C of the base triangle and a central joint")),
  opts("14", "10", "12", "16"),
  ["C"],
  p(img(42, 8, (170, 635, 625, 795), "the pyramid redrawn with each of the six segments of resistance r; the central joint is balanced so the segment opposite AB carries no current"),
    r"\(r = \frac{R}{6}\)",
    "As balanced wheat stone bridge is formed",
    "Now, Equivalent resistance between A and B can be written as",
    r"\(\frac{1}{R_{AB}} = \frac{1}{2r} + \frac{1}{2r} + \frac{1}{r} = \frac{2}{r} = \frac{12}{R}\)",
    r"\(R_{AB} = \frac{R}{12}\)",
    "n = 12"))

q(43, "Ray Optics and Optical Instruments",
  p("A lens having refractive index 1.6 has focal length of 12 cm, when it is in air. Find the focal length of the lens when it is placed in water. (Take refractive index of water as 1.28)"),
  opts("355 mm", "555 mm", "655 mm", "288 mm"),
  ["D"],
  p("For air",
    r"\(\frac{1}{f} = \frac{1}{12} = (1.6 - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    "For water",
    r"\(\frac{1}{f_w} = \left(\frac{1.6}{1.28} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{f_w}{12} = \frac{0.6}{\frac{1.6}{1.28} - 1}\)",
    r"\(f_w = 28.8\) cm = 288 mm"))

at(9)

q(44, "System of Particles and Rotational Motion",
  p("A rod of length 5 L is bent right angle keeping one side length as 2 L.",
    img(44, 9, (505, 140, 700, 300), "rod bent at a right angle at the origin: 3L along the y axis and 2L along the x axis"),
    "The position of the centre of mass of the system: (Consider L = 10 cm)"),
  opts(r"\(2\hat{i} + 3\hat{j}\)", r"\(4\hat{i} + 9\hat{j}\)", r"\(3\hat{i} + 7\hat{j}\)", r"\(5\hat{i} + 8\hat{j}\)"),
  ["B"],
  p(img(44, 9, (170, 405, 480, 665), "the two arms replaced by point masses: 3m at the middle of the vertical arm (height 3L/2) and 2m at the middle of the horizontal arm (distance L)"),
    r"\(X_{cm} = \frac{2mL}{5m} = \frac{2L}{5} = 4\)",
    r"\(y_{cm} = \frac{3m(3L/2)}{5m} = \frac{9L}{10} = 9\)",
    r"\(\vec{r}_{com} = 4\hat{i} + 9\hat{j}\)"))

q(45, "Moving Charges and Magnetism",
  p("A particle of charge q, mass m and kinetic energy E enters in magnetic field perpendicular to its velocity and undergoes a circular arc of radius (r). Which of the following curves represents the variation of r with E?"),
  opts(img(45, 9, (200, 910, 330, 1045), "graph of r against E: a curve falling from the r axis, decreasing and convex"),
       img(45, 9, (420, 910, 545, 1045), "graph of r against E: a curve rising from the origin, concave downward"),
       img(45, 9, (640, 910, 775, 1045), "graph of r against E: a straight line rising from the origin"),
       img(45, 9, (850, 910, 985, 1045), "graph of r against E: a curve rising from the origin, concave upward")),
  ["B"],
  p(r"\(r = \frac{mv}{qB} = \frac{\sqrt{2mE}}{qB}\)",
    r"\(r \propto \sqrt{E}\)",
    r"\(r^2 \propto E\)",
    img(45, 9, (190, 1200, 420, 1362), "graph of r against E rising from the origin, concave downward (a square-root curve)")))

at(10)

q(46, "Alternating Current",
  p(r"For ac circuit shown in figure, R = 100 k\(\Omega\) and C = 100 pF and the phase difference between \(V_{in}\) and \((V_B - V_A)\) is 90°. The input signal frequency is \(10^x\) rad/sec, where 'x' is ______",
    img(46, 10, (470, 165, 705, 330), "ac source V_in feeding two branches: R in series with C on one side, C in series with R on the other, with points A and B at the mid-points of the two branches")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(46, 10, (285, 375, 500, 520), "circuit with the voltages V_R and V_C marked across each element and points A and B"),
    r"\(V_s = v_0\sin(\omega t)\)",
    r"From KVL, \(V_A - V_B = V_R - V_C = \Delta V\) (let)",
    img(46, 10, (170, 635, 765, 885), "phasor diagrams: V_s lags the current by phi, and the resultant V_R - V_C makes angle 90 degrees minus phi with V_R"),
    r"\(\tan\phi = \frac{X_C}{R}\)",
    r"\(\tan(90^\circ - \phi) = \frac{X_C}{R} \Rightarrow \cot\phi = \frac{X_C}{R}\)",
    "Dividing both the equations",
    r"\(\tan^2\phi = 1 \Rightarrow \tan\phi = 1 \Rightarrow \phi = 45^\circ\)",
    r"\(\tan(45^\circ) = \frac{X_C}{R} \Rightarrow X_C = R \Rightarrow \frac{1}{\omega C} = R\)",
    r"\(\Rightarrow \omega = \frac{1}{RC} = \frac{1}{10^5 \times 100 \times 10^{-12}} = 10^5\) rad/sec"))

q(47, "Ray Optics and Optical Instruments",
  p("A container contains a liquid with refractive index of 1.2 up to a height of 60 cm and another liquid having refractive index 1.6 is added to height H above first liquid. If viewed from above, the apparent shift in the position of bottom of container is 40 cm. The value of H is ______ cm. (Consider liquids are immiscible)"),
  [],
  {"value": 80, "tolerance": 0},
  p(img(47, 11, (170, 125, 420, 240), "container with a 60 cm layer of liquid of index 1.2 below and a layer of height H of liquid of index 1.6 above"),
    r"Apparent shift \(= 60\left(1 - \frac{1}{1.2}\right) + H\left(1 - \frac{1}{1.6}\right)\)",
    r"\(40 = 60\left(1 - \frac{1}{1.2}\right) + H\left(1 - \frac{1}{1.6}\right)\)",
    "H = 80 cm"))

q(48, "System of Particles and Rotational Motion",
  p("A, B and C are disc, solid sphere and spherical shell respectively with same radii and masses. These masses are placed as shown in figure.",
    img(48, 11, (505, 460, 665, 685), "disc A on top with solid sphere B and spherical shell C below it, all touching; the axis PQ passes vertically through the centre of A and the contact point of B and C"),
    r"The moment of inertia of the given system about PQ axis is \(\frac{x}{15}I\), where I is the moment of inertia of the disc about its diameter. The value of x is ______"),
  [],
  {"value": 199, "tolerance": 0},
  p(img(48, 11, (165, 800, 450, 1010), "disc at the top, hollow sphere and solid sphere below it, with the vertical axis through the disc centre and the contact point of the spheres"),
    r"\(I_{net} = \frac{mR^2}{4} + \left(\frac{2}{3}mR^2 + mR^2\right) + \left(\frac{2}{5}mR^2 + mR^2\right)\)",
    r"\(I_{net} = \frac{199}{60}mR^2\)",
    r"\(= \frac{199}{15} \times \left(\frac{1}{4}mR^2\right) \rightarrow x = 199\)"))

q(49, "Thermal Properties of Matter",
  p(r"A wire of length 10 cm and diameter 0.5 mm is used in a bulb. The temperature of the wire is 1727°C and power radiated by the wire is 94.2 W. Its emissivity is \(\frac{x}{8}\) where x = ______",
    r"(Given \(\sigma = 6.0 \times 10^{-8}\ \mathrm{Wm^{-2}K^{-4}}\), \(\pi = 3.14\)) and assume that the emissivity of wire material is same at all wavelength."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"L = 10 cm, d = 0.5 mm, T = 1727°C = 2000 K",
    "Power, P = 94.2 W",
    r"\(P = e\sigma AT^4\)",
    r"\(94.2 = e \times (6 \times 10^{-8})(\pi dL)(2000)^4\)",
    r"\(94.2 = e \times (6 \times 10^{-8})(3.14)(0.5)(10^{-3})(10 \times 10^{-2})(2000)^4\)",
    r"\(e = \frac{94.2}{(94.2)(16)} = \frac{5}{8}\)",
    "x = 5"))

at(12)

q(50, "Thermodynamics",
  p(r"An ideal gas has undergone through the cyclic process as shown in the figure. Work done by the gas in the entire cycle is______ \(\times 10^{-1}\) J. (Take \(\pi = 3.14\))",
    img(50, 12, (380, 390, 695, 632), "P-V diagram: a circle in the plane with P(kPa) horizontal marks 300, 400, 500 and V(cm^3) vertical marks 150, 250, 350, the circle touching 300 and 500 on the P axis and 150 and 350 on the V axis")),
  [],
  {"value": 314, "tolerance": 0},
  p(img(50, 12, (238, 720, 470, 960), "the circle with horizontal diameter a = 200 kPa and vertical diameter b = 200 cm^3 marked"),
    "work done = area of circle",
    r"\(w = \frac{\pi ab}{4}\)",
    r"\(w = \frac{\pi}{4}(500 - 300) \times 10^3 \times (350 - 150) \times 10^{-6}\)",
    "w = 31.4 Joule",
    r"\(w = 314 \times 10^{-1}\) Joule"))

paper.save()
