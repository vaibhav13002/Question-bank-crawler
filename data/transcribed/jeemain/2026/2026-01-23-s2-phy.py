"""23 Jan 2026 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 14-25)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(26, "Thermodynamics",
  p(r"The internal energy of a monoatomic gas is 3 nRT. One mole of helium is kept in a cylinder having internal cross section area of 17 cm<sup>2</sup> and fitted with a light movable frictionless piston. The gas is heated slowly by supplying 126 J heat. If the temperature rises by \(4^\circ\)C, then the piston will move ____ cm.",
    r"(atmospheric pressure \(= 10^5\) Pa )"),
  opts("14.5", "1.55", "15.5", "1.45"),
  ["C"],
  p(r"\(\Delta U = 3nR\Delta T\)",
    r"\(\Delta U = 3 \times 1 \times \frac{25}{3} \times 4 = 100\) Joule",
    r"\(\Delta Q = 126\)",
    r"\(W = 26 = P\Delta V\)",
    r"\(26 = 10^5 \times 17 \times 10^{-4}\Delta x\)",
    r"\(\Delta x = \frac{26}{170} = 0.153\) m = 15.3 cm"),
  note="The working gives 15.3 cm (15.4 cm with R = 8.314); option (3), 15.5 cm, is the nearest.")

q(27, "System of Particles and Rotational Motion",
  p(r"A body of mass 14 kg initially at rest explodes and breaks into three fragments of masses in the ratio 2 : 2 : 3. The two pieces of equal masses fly off perpendicular to each other with a speed of 18 m/s each. The velocity of the heavier fragment is ____ m/s."),
  opts(r"\(10\sqrt{2}\)", r"\(12\sqrt{2}\)", "12", r"\(24\sqrt{2}\)"),
  ["B"],
  p(img(27, 14, (185, 1025, 395, 1215), "fragments (1) moving left and (2) moving down, fragment (3) moving up and to the right"),
    "Apply C.O.M",
    r"\(M_1V_1 + M_2V_2 + M_3V_3 = 0\)",
    r"\(2(-18\hat{i}) + 2(-18\hat{j}) + 3V_3 = 0\)",
    r"\(V_3 = 12\hat{i} + 12\hat{j}\)",
    r"\(|V_3| = 12\sqrt{2}\) m/s"))

at(15)

q(28, "Laws of Motion",
  p(r"A block is sliding down on an inclined plane of slope \(\theta\) and at an instant t = 0 this block is given an upward momentum so that it starts moving up on the inclined surface with velocity u. The distance (S) travelled by the block before its velocity become zero, is ____ .",
    r"( g = gravitational acceleration)"),
  opts(r"\(\frac{u^2}{4g\sin\theta}\)", r"\(\frac{2u^2}{g\cos\theta}\)", r"\(\frac{u^2}{\sqrt{2}g\cos\theta}\)", r"\(\frac{u^2}{2g\cos\theta}\)"),
  [],
  p(img(28, 15, (185, 345, 365, 492), "block moving up a smooth incline of angle θ with speed u, coming to rest (V = 0)"),
    r"\(a = -g\sin\theta\)",
    r"\(V^2 = U^2 + 2as\)",
    r"\(0 = u^2 - 2g\sin\theta \cdot s\)",
    r"\(s = \frac{u^2}{2g\sin\theta}\)",
    "No options Matching."),
  status="DROPPED",
  note="Dropped by JEE: the distance on a smooth incline is u²/(2g sin θ), which is not among the options.")

q(29, "Moving Charges and Magnetism",
  p(r"The current passing through a conducting loop in the form of equilateral triangle of side \(4\sqrt{3}\) cm is 2A. The magnetic field at its centroid is \(\alpha \times 10^{-5}\) T. The value of \(\alpha\) is ____ .",
    r"(Given : \(\mu_0 = 4\pi \times 10^{-7}\) SI units)"),
  opts(r"\(2\sqrt{3}\)", r"\(\sqrt{3}\)", r"\(3\sqrt{3}\)", r"\(\frac{\sqrt{3}}{2}\)"),
  ["C"],
  p(img(29, 15, (225, 893, 500, 1117), "equilateral triangle of side 4√3 cm, centroid 2 cm from each side, each side subtending 60° on either side of the perpendicular"),
    r"\(B = \frac{\mu_0}{4\pi} \times \frac{I}{d}\left[\sin 60^\circ + \sin 60^\circ\right] \times 3\)",
    r"\(B = 10^{-7} \times \frac{2}{2 \times 10^{-2}}\left(\frac{\sqrt{3}}{2} + \frac{\sqrt{3}}{2}\right) \times 3\)",
    r"\(= \sqrt{3} \times 10^{-5} \times 3 = 3\sqrt{3} \times 10^{-5}\)"))

q(30, "Motion in a Straight Line",
  p(r"A paratrooper jumps from an aeroplane and opens a parachute after 2 s of free fall and starts deaccelerating with 3 m/s<sup>2</sup>. At 10 m height from ground, while descending with the help of parachute, the speed of paratrooper is 5 m/s. The initial height of the aeroplane is ____ m. \(\left(g = 10 \text{ m/s}^2\right)\)"),
  opts("62.5", "92.5", "20", "82.5"),
  ["B"],
  p(img(30, 16, (185, 190, 410, 562), "A (u = 0), 20 m down to B (20 m/s), then to C (5 m/s), then 10 m down to the ground D"),
    "A to B",
    r"\(x_1 = \frac{1}{2} \times 10 \times 2^2 = 20\) m",
    r"\(V = 0 + 10 \times 2\)",
    "B to C",
    r"\(5^2 = 20^2 - 2(3)x_2\)",
    r"\(x_2 = \frac{375}{6}\)",
    r"\(x_2 = 62.5\)",
    "C to D",
    r"\(x_3 = 10\) m",
    r"\(H = x_1 + x_2 + x_3 = 92.5\)"))

at(16)

q(31, "Electric Charges and Fields",
  p(r"Two short dipoles (A, B), A having charges \(\pm 2\mu\text{C}\) and length 1 cm and B having charges \(\pm 4\mu\text{C}\) and length 1 cm are placed with their centres 80 cm apart as shown in the figure. The electric field at a point P, equi-distant from the centres of both dipoles is ____ N/C.",
    img(31, 16, (480, 1065, 752, 1247), "dipole B vertical (+ at top); dipole A horizontal (- left, + right) 80 cm to the right along the same line; P midway between them")),
  opts(r"\(\frac{9}{16}\sqrt{2} \times 10^5\)", r"\(4.5\sqrt{2} \times 10^4\)", r"\(9\sqrt{2} \times 10^4\)", r"\(\frac{9}{16}\sqrt{2} \times 10^4\)"),
  ["D"],
  p(img(31, 17, (185, 110, 520, 272), "P midway, 40 cm from each dipole: E1 along the axis of A, E2 downward from B"),
    r"\(\vec{E}_2 = -\frac{KP_2}{r^3}; \vec{E}_1 = -\frac{2KP_1}{r^3}\)",
    r"\(P_1 = 2 \times 10^{-6} \times 10^{-2} = 2 \times 10^{-8}\)",
    r"\(P_2 = 4 \times 10^{-6} \times 10^{-2} = 4 \times 10^{-8}\)",
    r"\(\vec{E}_{net} = \frac{2 \times 9 \times 10^9 \times 2 \times 10^{-8}}{(0.4)^3}\hat{i} - \frac{9 \times 10^9 \times 4 \times 10^{-8}}{(0.4)^3}\hat{j}\)",
    r"\(\vec{E}_{net} = \frac{9 \times 10^9 \times 4 \times 10^{-8}}{(0.4)^3}\left[\hat{i} - \hat{j}\right]\)",
    r"\(\left|\vec{E}_{net}\right| = \frac{9 \times 10^4}{16}\left(\sqrt{2}\right)\)"))

at(17)

q(32, "Electrostatic Potential and Capacitance",
  p(r"Two charges \(7\mu\text{C}\) and \(-2\mu\text{C}\) are placed at (&minus;9, 0, 0) cm and (9, 0, 0) cm respectively in an external field \(E = \frac{A}{r^2}\hat{r}\), where \(A = 9 \times 10^5\) N/C.m<sup>2</sup>. Considering the potential at infinity is 0, the electrostatic energy of the configuration is ____ J."),
  opts("1.4", "&minus;90.7", "49.3", "24.3"),
  ["C"],
  p(r"\(q_1 = 7\mu\text{C}\) at (&minus;9, 0, 0) and \(q_2 = -2\mu\text{C}\) at (9, 0, 0), each at distance r from the origin (0, 0, 0)",
    r"\(dV = -\vec{E} \cdot \vec{dr}\)",
    r"\(\int_0^V dV = -\int_\infty^r \frac{A}{r^2}dr\)",
    r"\(V = -\left[\frac{-A}{r}\right]_\infty^r \Rightarrow V = \frac{A}{r}\)",
    r"\(U = U_{self} + U_{interaction}\)",
    r"\(= q_1V_1 + q_2V_2 + \frac{kq_1q_2}{2r}\)",
    r"\(= 7 \times 10^{-6}\frac{A}{9 \times 10^{-2}} - 2 \times 10^{-6}\frac{A}{9 \times 10^{-2}} - \frac{9 \times 10^9 \times 14 \times 10^{-12}}{2 \times 9 \times 10^{-2}}\)",
    r"\(= \frac{5 \times 10^{-6} \times 9 \times 10^5}{9 \times 10^{-2}} - 7 \times 10^{-1}\)",
    r"\(= 50 - 0.7\)",
    "= 49.3 J"))

at(18)

q(33, "Motion in a Plane",
  p(r"A bead P sliding on a frictionless semi-circular string ( ACB ) and it is at point S at t = 0 and at this instant the horizontal component of its velocity is v. Another bead Q of the same mass as P is ejected from point A at t = 0 along the horizontal string AB, with the speed v, friction between the beads and the respective strings may be neglected in both cases. Let \(t_P\) and \(t_Q\) be the respective times taken by beads P and Q to reach the point B, then the relation between \(t_P\) and \(t_Q\) is",
    img(33, 18, (535, 262, 702, 367), "semicircular string ACB below the straight string AB; bead Q at A, bead P at S on the arc, 45° from AB at the centre")),
  opts(r"\(t_P \gt t_Q\)", r"\(t_P \lt t_Q\)", r"\(t_P \gt 1.25t_Q\)", r"\(t_P = t_Q\)"),
  ["B"],
  p("Horizontal displacement of Q is more then P.",
    r"\(X_Q \gt X_P\)",
    "Horizontal component of velocity is same",
    r"So \(t_P = \frac{x_P}{v}\)",
    r"\(t_Q = \frac{x_Q}{v}\)",
    r"\(t_Q \gt t_P\)"))

q(34, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with plate separation 5 mm is charged by a battery. On introducing a mica sheet of 2 mm and maintaining the connections of the plates with the terminals of the battery, it is found that it draws 25% more charge from the battery. The dielectric constant of mica is ____ ."),
  opts("2.5", "2.0", "1.5", "1.0"),
  ["B"],
  p(img(34, 18, (185, 840, 352, 978), "capacitor with plate separation d = 5 mm connected to a battery V"),
    r"\(C = \frac{\epsilon_0A}{d}\)",
    r"\(Q_1 = CV\)",
    img(34, 18, (185, 1072, 372, 1217), "the same capacitor with a mica sheet inserted, connected to the battery V"),
    r"\(Q_2 = \left(c_{eq}\right)V\)",
    r"\(Q_2 = 1.25CV\)",
    img(34, 18, (185, 1293, 337, 1407), "mica sheet 2 mm thick leaving an air gap of 3 mm"),
    r"\(c_{eq} = \frac{C_1C_2}{C_1 + C_2} = \frac{\frac{\epsilon_0A}{3} \times \frac{K\epsilon_0A}{2}}{\frac{\epsilon_0A}{3} + \frac{K\epsilon_0A}{2}}\)",
    r"\(c_{eq} = \frac{\left(\epsilon_0A\right)^2\left(\frac{K}{6}\right)}{\epsilon_0A\left(\frac{2 + 3K}{6}\right)} \Rightarrow C_{eq} = \frac{K\epsilon_0A}{2 + 3K}\)",
    r"\(1.25 \times \frac{\epsilon_0A}{5} = \frac{K\epsilon_0A}{2 + 3K} \Rightarrow 0.25(2 + 3K) = K\)",
    r"\(2 + 3K = 4K \Rightarrow K = 2\)"))

at(19)

q(35, "Experimental Skills",
  p(r"To compare EMF of two cells using potentiometer the balancing lengths obtained are 200 cm and 150 cm. The least count of scale is 1 cm. The percentage error in the ratio of EMFs is ____"),
  opts("1.45", "1.65", "1.75", "1.55"),
  [],
  p(r"\(\epsilon = \lambda\ell\)",
    "Potential gradient",
    r"\(\epsilon_1 = \lambda\ell_1\)",
    r"\(\epsilon_2 = \lambda\ell_2\)",
    r"\(y = \frac{\epsilon_1}{\epsilon_2} = \frac{\ell_1}{\ell_2}\)",
    r"\(\frac{\Delta y}{y} = \frac{\Delta\ell_1}{\ell_1} + \frac{\Delta\ell_2}{\ell_2}\)",
    r"\(\frac{\Delta y}{y} = \frac{1}{200} + \frac{1}{150}\)",
    r"\(\frac{\Delta y}{y} \times 100 = \left(\frac{1}{200} + \frac{1}{150}\right) \times 100\)",
    r"\(= \left(\frac{3 + 4}{600}\right) \times 100 \Rightarrow \frac{7}{6} = 1.16\%\)",
    "No options matching"),
  status="DROPPED",
  note="Dropped by JEE: the error works out to 7/6 ≈ 1.17%, which is not among the options.")

q(36, "Kinetic Theory",
  p(r"An air bubble of volume 2.9 cm<sup>3</sup> rises from the bottom of a swimming pool of 5 m deep. At the bottom of the pool water temperature is \(17^\circ\)C. The volume of the bubble when it reaches the surface, where the water temperature is \(27^\circ\)C, is ____ cm<sup>3</sup>. ( g = 10 m/s<sup>2</sup>, density of water \(= 10^3\) kg/m<sup>3</sup>, and 1 atm pressure is \(10^5\) Pa )"),
  opts("4.2", "2.0", "3.0", "4.5"),
  ["D"],
  p("For an air bubble rising in water, the no. of moles remain constant",
    r"\(\frac{P_1V_1}{T_1} = \frac{P_2V_2}{T_2}\)",
    r"\(\frac{\left(P_{atm} + \rho gh\right)2.9 \text{ cm}^3}{290 \text{ K}} = \frac{\left(P_{atm}\right)V_2}{300}\)",
    r"\(V_2 = 4.5\) cm<sup>3</sup>"))

at(20)

q(37, "Nuclei",
  p("Which of the following pair of nuclei are isobars of the element?"),
  opts(r"\({}_1^2\text{H}\) and \({}_1^3\text{H}\)", r"\({}_{92}^{236}\text{U}\) and \({}_{92}^{238}\text{U}\)",
       r"\({}_{80}^{198}\text{Hg}\) and \({}_{79}^{197}\text{Au}\)", r"\({}_1^3\text{H}\) and \({}_2^3\text{He}\)"),
  ["D"],
  p(r"Isobars are nuclei that have the same mass number \({}_1^3\text{H}\) &amp; \({}_2^3\text{He}\) have same mass number."))

q(38, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the given logic gate circuit, which of the following is the correct truth table?",
    img(38, 20, (470, 345, 757, 452), "inputs n and m feed an OR gate; n and the OR output feed a NAND gate with output z")),
  opts("<table><tr><th>n</th><th>m</th><th>z</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr></table>",
       "<table><tr><th>n</th><th>m</th><th>z</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>1</td></tr></table>",
       "<table><tr><th>n</th><th>m</th><th>z</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>0</td></tr></table>",
       "<table><tr><th>n</th><th>m</th><th>z</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr></table>"),
  ["D"],
  p("<b>Gate 1</b>: At bottom there is an OR gate with inputs n &amp; m",
    "out put = n + m",
    "<b>Gate 2 :</b> A NAND gate, its Input are direct n &amp; the output of OR gate ( n + m )",
    r"out put \(z = \overline{n \cdot (n + m)}\)",
    r"since \(n \cdot (n + m) = (n \cdot n) + (n \cdot m)\)",
    r"\(= n + n \cdot m = n(1 + m) = n\)",
    r"\(\therefore\) output \(z = \overline{n \cdot (n + m)} = \bar{n}\)",
    r"<table><tr><th>n</th><th>m</th><th>\(z = \bar{n}\)</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr></table>"))

q(39, "Thermodynamics",
  p(r"One mole of an ideal diatomic gas expands from volume V to 2V isothermally at a temperature \(27^\circ\)C and does W joule of work. If the gas undergoes same magnitude of expansion adiabatically from \(27^\circ\)C doing the same amount of work W, then its final temperature will be (close to) ____ \(^\circ\)C."),
  opts("&minus;189", "&minus;56", "&minus;30", "&minus;117"),
  ["B"],
  p("For Isothermal process",
    r"\(W_{isothermal} = nRT\ln\left(\frac{V_2}{V_1}\right)\)",
    r"\(= 1 \cdot R \cdot 300 \cdot \ln(2)\)",
    r"\(= 300R(0.693)\) .... (1)",
    "Now for adiabatic process,",
    "It is given work done in Isothermal = work done in adiabatic",
    r"\(W_{adiabatic} = \frac{nR\left(T_1 - T_2\right)}{\gamma - 1}\) .........(2)",
    "(1) = (2)",
    r"\(\frac{nR\left(300 - T_{final}\right)}{1.4 - 1} = 300R(0.693)\)",
    r"\(T_{Final} = 216.84\) K",
    r"\(= -56.3^\circ\)C"))

at(21)

q(40, "Ray Optics and Optical Instruments",
  p(r"A prism of angle \(75^\circ\) and refractive index \(\sqrt{3}\) is coated with thin film of refractive index 1.5 only at the back exit surface. To have total internal reflection at the back exit surface the incident angle must be ____ .",
    r"( \(\sin 15^\circ = 0.25\) and \(\sin 25^\circ = 0.43\) )"),
  opts(r"between \(15^\circ\) and \(20^\circ\)", r"\(15^\circ\)", r"\(\gt 25^\circ\)", r"\(\lt 15^\circ\)"),
  ["A", "B", "D"],
  p(img(40, 21, (190, 730, 437, 942), "prism of angle 75° and index √3 with a film of μ = 1.5 on the exit face; ray incident at i, refracted at r1, meets the exit face at r2"),
    r"\(r_1 + r_2 = 75^\circ\)",
    "For TIR at back surface",
    r"\(\sqrt{3}\sin r_2 = \frac{3}{2}\sin 90^\circ\)",
    r"\(r_2 \ge 60^\circ\)",
    r"\(r_1 \le 15^\circ\)",
    r"\(\sin i = \sqrt{3}\sin 15^\circ\)",
    r"\(\sin i = 1.73 \times 0.25\)",
    r"\(\sin i = 0.433\)",
    r"\(i = 25^\circ \Rightarrow i \lt 25^\circ\)"),
  status="NEEDS_REVIEW",
  key="Career Point answer key (printed as [1, 2, 4])",
  note="Career Point accepts options (1), (2) and (4): every angle below 25° gives TIR, so all three fit. Check NTA's final key for which options were accepted.")

q(41, "Electromagnetic Induction",
  p("A circular loop of radius 7 cm is placed in uniform magnetic field of 0.2 T directed perpendicular to plane of loop. The loop is converted into a square loop in 0.5 s. The EMF induced in the loop is ____ mV."),
  opts("6.6", "13.2", "8.25", "1.32"),
  ["D"],
  p(r"induced EMF \(= \frac{d\phi}{dt}\)",
    r"circumference \(\simeq 14\pi\)",
    r"side length of square loop \(= \frac{14\pi}{4} = \frac{7\pi}{2}\)",
    r"\(\Delta\phi = B\left(A_1 - A_2\right)\)",
    r"\(= (.2)\left(\left(\frac{7\pi}{2}\right) \times \frac{7\pi}{2} - 49\pi\right) \times 10^{-4}\)",
    r"\(= .2\left(\frac{49\pi^2}{4} - 49\pi\right) \times 10^{-4}\)",
    r"\(\Delta\phi = .2 \times 33.07 \times 10^{-4}\)",
    r"\(\Delta\phi = 6.614 \times 10^{-4}\)",
    r"\(\text{EMF} = \frac{6.614 \times 10^{-4}}{\frac{1}{2}}\) V \(= 13.23 \times 10^{-4}\) V",
    "EMF = 1.32mV"))

at(22)

q(42, "Electromagnetic Induction",
  p(r"Suppose a long solenoid of 100 cm length, radius 2 cm having 500 turns per unit length, carries a current \(I = 10\sin(\omega t)\) A, where \(\omega = 1000\) rad./s. A circular conducting loop (B) of radius 1 cm coaxially slided through the solenoid at a speed v = 1 cm/s. The r.m.s. current through the loop when the coil B is inserted 10 cm inside the solenoid is \(\alpha/\sqrt{2}\ \mu\)A. The value of \(\alpha\) is ____ .",
    r"[Resistance of the loop \(= 10\Omega\) ]"),
  opts("197", "80", "280", "100"),
  ["A"],
  p(r"Emf Induced \(\varepsilon = A\frac{dB}{dt} = A\mu_0n\frac{di}{dt}\)",
    r"\(\varepsilon = A\mu_0ni_0\omega\cos\omega t\)",
    r"current induced \(i = \frac{\varepsilon}{R} = \frac{\pi r^2\mu_0ni_0\omega}{R}\cos\omega t\)",
    r"So \(i = \frac{\pi r^2\mu_0ni_0\omega}{\sqrt{2}R}\)",
    r"\(= \frac{\pi \times 10^{-4} \times 4\pi \times 10^{-7} \times 500 \times 10 \times 10^3}{\sqrt{2} \times 10}\)",
    r"\(= \frac{20\pi^2}{\sqrt{2}} \times 10^{-6}\)",
    r"\(\simeq \frac{197}{\sqrt{2}}\mu\)A"))

q(43, "Electromagnetic Waves",
  p(r"The ratio of speeds of electromagnetic waves in vacuum and a medium, having dielectric constant k = 3 and permeability of \(\mu = 2\mu_0\), is ( \(\mu_0\) = permeability of vacuum)"),
  opts("36 : 1", "3 : 2", "6 : 1", r"\(\sqrt{6} : 1\)"),
  ["D"],
  p(r"\(\frac{C}{V} = \mu = \sqrt{\varepsilon_r\mu_r}\)",
    r"\(\frac{C}{V} = \sqrt{\frac{3 \times 2}{1}} = \frac{\sqrt{6}}{1}\)"))

at(23)

q(44, "Wave Optics",
  p(r"When an unpolarized light falls at a particular angle on a glass plate (placed in air), it is observed that the reflected beam is linearly polarized. The angle of refracted beam with respect to the normal is ____ .",
    r"\(\left(\tan^{-1}(1.52) = 57.7^\circ\right.\), refractive indices of air and glass are 1.00 and 1.52, respectively)"),
  opts(r"\(39.6^\circ\)", r"\(32.3^\circ\)", r"\(42.6^\circ\)", r"\(36.3^\circ\)"),
  ["B"],
  p(img(44, 23, (190, 430, 412, 602), "light incident from air at angle i on glass, refracted at angle r"),
    r"\(\tan i = \frac{\mu_2}{\mu_1} = \frac{\mu_g}{\mu_a}\)",
    r"\(\tan i = 1.52\)",
    r"\(i = 57.7^\circ\)",
    r"\(r = 90^\circ - i\)",
    r"\(r = 32.3^\circ\)"))

q(45, "Mechanical Properties of Fluids",
  p(r"A small metallic sphere of diameter 2 mm and density 10.5 g/cm<sup>3</sup> is dropped in glycerine having viscosity 10 Poise and density 1.5 g/cm<sup>3</sup> respectively. The terminal velocity attained by the sphere is ____ cm/s.",
    r"( \(\pi = \frac{22}{7}\) and g = 10 m/s<sup>2</sup> )"),
  opts("2.0", "1.0", "3.0", "1.5"),
  ["A"],
  p(r"\(V_T = \frac{2r^2g}{9\eta}\left(\rho_b - \rho_\ell\right)\)",
    r"\(V_T = \frac{2}{9}\frac{(.1)^2 \times 1000}{(10)}(10.5 - 1.5)\)",
    r"\(V_T = 2\) cm/sec."))

q(46, "Nuclei",
  p(r"The average energy released per fission for the nucleus of \({}_{92}^{235}\text{U}\) is 190 MeV. When all the atoms of 47 g pure \({}_{92}^{235}\text{U}\) undergo fission process, the energy released is \(\alpha \times 10^{23}\) MeV. The value of \(\alpha\) is ____ .",
    r"(Avogadro Number \(= 6 \times 10^{23}\) per mole)"),
  [],
  {"value": 228, "tolerance": 0},
  p("Total numbers of U-235 atom is",
    r"\(47 \text{ g} = \frac{47}{235}\) moles \(= \frac{1}{5}\) moles",
    r"\(\therefore\) Total energy released \(= \frac{1}{5} \times 6 \times 10^{23} \times 190\) MeV",
    r"\(= 228 \times 10^{23}\) MeV"))

at(24)

q(47, "Ray Optics and Optical Instruments",
  p("The size of the images of an object, formed by a thin lens are equal when the object is placed at two different positions 8 cm and 24 cm from the lens. The focal length of the lens is ____ cm."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(m = \frac{f}{f + u}\)",
    r"\(m_1 = -m_2\)",
    r"\(\frac{f}{f - 8} = -\frac{f}{f - 24}\)",
    r"\(f - 8 = 24 - f\)",
    r"\(2f = 32\)",
    "f = 16 cm"))

q(48, "Units and Measurement",
  p(r"A ball of radius r and density \(\rho\) dropped through a viscous liquid of density \(\sigma\) and viscosity \(\eta\) attains its terminal velocity at time t, given by \(t = A\rho^ar^b\eta^c\sigma^d\), where A is a constant and a, b, c and d are integers. The value of \(\frac{b + c}{a + d}\) is ____ ."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(T = \left(ML^{-3}\right)^aL^b\left(ML^{-1}T^{-1}\right)^c\left(ML^{-3}\right)^d\)",
    r"\(T = M^{a+c+d}L^{-3a-c-3d+b}T^{-c}\)",
    "on comparing",
    r"\(c = -1; a + c + d = 0; -3a - c - 3d + b = 0\)",
    r"\(b = 2; a + d = 1\)",
    r"\(b + c = 1\)"))

q(49, "System of Particles and Rotational Motion",
  p(r"Suppose there is a uniform circular disc of mass M kg and radius r m shown in figure. The shaded regions are cut out from the disc. The moment of inertia of the remainder about the axis A of the disc is given by \(\frac{X}{256}Mr^2\). The value of X is ____ .",
    img(49, 24, (185, 1135, 427, 1387), "disc with two holes of radius r/4, their centres 3r/4 from the centre and 135° apart; axis A through the centre")),
  [],
  {"value": 109, "tolerance": 0},
  p(r"\(M = \sigma\pi R^2\)",
    r"\(\sigma\pi R^2 = 16m\)",
    r"\(m = \frac{\sigma\pi R^2}{16}\)",
    r"\(I_{system} = \frac{MR^2}{2} - 2\left(\frac{mR^2}{2 \times 16} + \frac{9mR^2}{16}\right)\)",
    r"\(= \frac{MR^2}{2} - 2 \times \frac{19mR^2}{32}\)",
    r"\(= \frac{MR^2}{2} - \frac{19}{16}mR^2\)",
    r"\(= \frac{MR^2}{2} - \frac{19}{256}MR^2\) becoz \(m = \frac{M}{16}\)",
    r"\(= \frac{(128 - 19)\left(MR^2\right)}{256}\)",
    r"\(= \frac{109MR^2}{256}\)"))

at(25)

q(50, "Waves",
  p(r"The velocity of sound in air is doubled when the temperature is raised from \(0^\circ\)C to \(\alpha^\circ\)C. The value of \(\alpha\) is ____ ."),
  [],
  {"value": 819, "tolerance": 0},
  p(r"\(V = \sqrt{\frac{\gamma RT}{M}}\)",
    r"\(\frac{V_1}{V_2} = \frac{\sqrt{T_1}}{\sqrt{T_2}}\)",
    r"\(\frac{V_0}{2V_0} = \sqrt{\frac{273}{T_2}}\)",
    r"\(\frac{1}{4} = \frac{273}{T_2}\)",
    r"\(T_2 = 4 \times 273 = \alpha + 273\)",
    r"\(\alpha = 3 \times 273\)",
    r"\(\alpha = 819^\circ\)C"))

paper.save()
