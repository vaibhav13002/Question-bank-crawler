"""26 Jul 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-26-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Laws of Motion",
  p(r"Three masses \(M = 100\) kg, \(m_1 = 10\) kg and \(m_2 = 20\) kg are arranged in a system as shown in figure. All the surfaces are frictionless and strings are inextensible and weightless. The pulleys are also weightless and frictionless. A force F is applied on the system so that the mass \(m_2\) moves upward with an acceleration of 2 ms<sup>&minus;2</sup>. The value of F is :",
    "(Take g = 10 ms<sup>&minus;2</sup>)",
    img(1, 2, (413, 340, 832, 522), "a block M = 100 kg on a frictionless floor pushed by a force F from the left; block m1 = 10 kg rests on top of M and is joined by a string over a pulley at the top right corner of M to block m2 = 20 kg hanging beside the right face of M")),
  opts("3360 N", "3380 N", "3120 N", "3240 N"),
  ["A"],
  p(r"\(F = 100A + 20A + 10(A - 2)\)",
    r"\(T - 200 = 20 \times 2 \Rightarrow T = 240\text{ N} = 10(A - 2)\)",
    r"\(A = 26\)",
    r"\(F = 2600 + 520 + 240 = 3360\)",
    r"(\(m_2\) hangs against the side face of M, as in the figure, so it moves horizontally with M; \(m_1\) slides back on M with \(2\ \mathrm{m\,s^{-2}}\).)"),
  key="Verified on review (NTA key as quoted by Resonance: option 3; Resonance: option 1)",
  note="In the figure m2 hangs against M's right face, so it shares M's horizontal acceleration A. For m2: T - 200 = 20 × 2, T = 240 N; m1 moves back relative to M at 2 m/s², so T = 10(A - 2) gives A = 26 m/s² and F = 100A + 20A + 10(A - 2) = 3360 N, option A. NTA's 3120 N (= 130 × 24) ignores m1's motion relative to M. The working's alternative for m2 not touching M (2840 N) has been replaced by a remark on the figure.")

q(2, "Electromagnetic Waves",
  p(r"A radio can tune to any station in 6 MHz to 10 MHz band. The value of corresponding wavelength bandwidth will be :"),
  opts("4 m", "20 m", "30 m", "50 m"),
  ["B"],
  p(r"\(\lambda_1 = \frac{c}{f_1} = 50\)",
    r"and \(\lambda_2 = \frac{c}{f_2} = 30\)",
    "wavelength bandwidth",
    r"\(= 50 - 30 = 20\)"))

at(3)

q(3, "Nuclei",
  p(r"The disintegration rate of a certain radioactive sample at any instant is 4250 disintegrations per minute. 10 minutes later, the rate becomes 2250 disintegrations per minute. The approximate decay constant is :",
    r"(Take \(\log_{10} 1.88 = 0.274\))"),
  opts(r"0.02 min<sup>&minus;1</sup>", r"2.7 min<sup>&minus;1</sup>", r"0.063 min<sup>&minus;1</sup>", r"6.3 min<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(A = A_0 e^{-\lambda t}\)",
    r"\(2250 = 4250\, e^{-\lambda t}\)",
    r"\(e^{-\lambda t} = \frac{1}{1.88}\)",
    r"\(\lambda t = \ln(1.88)\)",
    r"\(\lambda = \frac{1}{10}\ln(1.88)\ \text{min}^{-1}\)",
    r"\(= \frac{1}{10}\log_e 10 \cdot \log_{10} 1.88\)",
    r"\(= \frac{1}{10} \times 2.3025 \times 0.274 = 0.063\)"))

q(4, "Dual Nature of Radiation and Matter",
  p(r"A parallel beam of light of wavelength 900 nm and intensity 100 Wm<sup>&minus;2</sup> is incident on a surface perpendicular to the beam. The number of photons crossing 1 cm<sup>2</sup> area perpendicular to the beam in one second is :"),
  opts(r"\(3 \times 10^{16}\)", r"\(4.5 \times 10^{16}\)", r"\(4.5 \times 10^{17}\)", r"\(4.5 \times 10^{20}\)"),
  ["B"],
  p(r"\(I = \frac{N}{A}\frac{hc}{\lambda}\)",
    r"\(100 = \frac{N \times 6.6 \times 10^{-34} \times 3 \times 10^{8}}{10^{-4} \times 900 \times 10^{-9}}\)",
    r"\(N = \frac{100 \times 10^{-4} \times 900 \times 10^{-9}}{6.6 \times 10^{-34} \times 3 \times 10^{8}} = \frac{900}{19.8} \times 10^{15}\)",
    r"\(N = 45 \times 10^{15}\)"))

at(4)

q(5, "Wave Optics",
  p(r"In Young's double slit experiment, the fringe width is 12 mm. If the entire arrangement is placed in water of refractive index \(\frac{4}{3}\), then the fringe width becomes (in mm) :"),
  opts("16", "9", "48", "12"),
  ["B"],
  p(r"\(B = \frac{D\lambda}{d}\)",
    r"\(B \propto \lambda \propto \frac{1}{\mu}\)",
    r"\(\frac{B'}{B} = \frac{\mu}{\mu'} = \frac{1}{4/3} = \frac{3}{4}\)",
    r"\(B' = \frac{3}{4}(B) = \frac{3}{4} \times 12 = 9\) mm"))

at(5)

q(6, "Electromagnetic Waves",
  p("The magnetic field of a plane electromagnetic wave is given by :",
    r"\(\vec{B} = 2 \times 10^{-8} \sin(0.5 \times 10^{3}x + 1.5 \times 10^{11}t)\,\hat{j}\) T.",
    "The amplitude of the electric field would be :"),
  opts(r"6 Vm<sup>&minus;1</sup> along <i>x</i>-axis", r"3 Vm<sup>&minus;1</sup> along <i>z</i>-axis",
       r"6 Vm<sup>&minus;1</sup> along <i>z</i>-axis", r"\(2 \times 10^{-8}\) Vm<sup>&minus;1</sup> along <i>z</i>-axis"),
  ["C"],
  p(r"\(\vec{E} = \vec{B} \times \vec{V}\)",
    r"\(= [2 \times 10^{-8}\sin(kx + wt)\,\hat{j}] \times (3 \times 10^{8}\,\hat{i})\)",
    r"\(\vec{E} = -6\ \text{V/m}\,\sin(wt + kx)\,\hat{k}\)"))

q(7, "Alternating Current",
  p(r"In a series LR circuit \(X_L = R\) and power factor of the circuit is \(P_1\). When capacitor with capacitance C such that \(X_L = X_C\) is put in series, the power factor becomes \(P_2\). The ratio \(\frac{P_1}{P_2}\) is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{\sqrt{3}}{\sqrt{2}}\)", "2 : 1"),
  ["B"],
  p(r"\(\cos\phi = \frac{R}{\sqrt{R^2 + (X_L - X_C)^2}}\)",
    r"\(P_1 = \cos\phi = \frac{R}{\sqrt{R^2 + (X_L)^2}} = \frac{1}{\sqrt{2}}\)",
    r"\(P_2 = \cos\phi = 1\)",
    r"\(\frac{P_1}{P_2} = \frac{1}{\sqrt{2}}\)"))

at(6)

q(8, "Moving Charges and Magnetism",
  p(r"A charge particle is moving in a uniform magnetic field \((2\hat{i} + 3\hat{j})\) T. If it has an acceleration of \((\alpha\hat{i} - 4\hat{j})\) m/s<sup>2</sup>, then the value of \(\alpha\) will be :"),
  opts("3", "6", "12", "2"),
  ["B"],
  p(r"\(\vec{B} \cdot \vec{a} = 0\)",
    r"\((2\hat{i} + 3\hat{j}) \cdot (\alpha\hat{i} - 4\hat{j}) = 0\)",
    r"\(2\alpha - 12 = 0\)",
    r"\(\alpha = 6\)"))

q(9, "Moving Charges and Magnetism",
  p(r"\(B_X\) and \(B_Y\) are the magnetic fields at the centre of two coils X and Y respectively each carrying equal current. If coil X has 200 turns and 20 cm radius and coil Y has 400 turns and 20 cm radius, the ratio of \(B_X\) and \(B_Y\) is :"),
  opts("1 : 1", "1 : 2", "2 : 1", "4 : 1"),
  ["B"],
  p(r"\(B_1 = \frac{\mu_0 N_1 i}{2R_1}\)",
    r"\(B_2 = \frac{\mu_0 N_2 i}{2R_2}\)",
    r"\(\frac{B_1}{B_2} = \frac{N_1}{N_2} = \frac{200}{400} = \frac{1}{2}\)"))

at(7)

q(10, "Current Electricity",
  p("The current I in the given circuit will be :",
    img(10, 7, (195, 390, 740, 620), "a 40 V battery in a loop with current I leaving upward on the left; the top path has a 4 ohm resistor on the left, then a 2 ohm and a 4 ohm resistor, with a further 4 ohm resistor on an upper branch above the first two and another 4 ohm resistor on a lower branch below the 2 ohm resistor")),
  opts("10 A", "20 A", "4 A", "40 A"),
  ["A"],
  p(img(10, 7, (175, 925, 440, 1260), "the circuit redrawn as a bridge with nodes A, B, C, D: 4 ohm resistors AB, AC, BD, CD and a 4 ohm resistor BC across the middle, with the 40 V battery connected between A and D"),
    r"\(I = \frac{40}{4} = 10\) A"))

at(8)

q(11, "Electrostatic Potential and Capacitance",
  p(r"The total charge on the system of capacitors \(C_1 = 1\ \mu\)F, \(C_2 = 2\ \mu\)F, \(C_3 = 4\ \mu\)F and \(C_4 = 3\ \mu\)F connected in parallel is :",
    "(Assume a battery of 20 V is connected to the combination)"),
  opts(r"200 \(\mu\)C", "200 C", r"10 \(\mu\)C", "10 C"),
  ["A"],
  p(r"\(C = C_1 + C_2 + C_3 + C_4\)",
    r"\(= 1 + 2 + 3 + 4 = 10\ \mu\text{F}\)",
    r"\(Q = CV = (10)(20) = 200\ \mu\text{C}\)"))

q(12, "Oscillations",
  p("When a particle executes Simple Harmonic Motion, the nature of graph of velocity as a function of displacement will be :"),
  opts("Circular", "Elliptical", "Sinusoidal", "Straight line"),
  ["B"],
  p(r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(\frac{v^2}{\omega^2} = A^2 - x^2\ ;\ \frac{v^2}{\omega^2} + x^2 = A^2\ ;\ \frac{v^2}{(\omega A)^2} + \frac{x^2}{A^2} = 1\)"))

at(9)

q(13, "Thermodynamics",
  p("7 mol of a certain monoatomic ideal gas undergoes a temperature increase of 40K at constant pressure. The increase in the internal energy of the gas in this process is :",
    r"(Given R = 8.3 JK<sup>&minus;1</sup> mol<sup>&minus;1</sup>)"),
  opts("5810 J", "3486 J", "11620 J", "6972 J"),
  ["B"],
  p(r"\(\Delta U = \frac{f}{2} \times R\Delta T\)",
    r"\(\Delta U = \frac{3}{2} \times 7(8.3)(40) = 3486\) J"))

q(14, "Thermodynamics",
  p("A monoatomic gas at pressure P and volume V is suddenly compressed to one eighth of its original volume. The final pressure at constant entropy will be :"),
  opts("P", "8P", "32P", "64P"),
  ["C"],
  p(r"\(PV^{\gamma} = \) constant where \(\gamma = 1 + \frac{2}{f} = 1 + \frac{2}{3} = \frac{5}{3}\)",
    r"Now \(PV^{5/3} = P'\left(\frac{V}{8}\right)^{5/3}\)",
    r"\(P = \frac{P'}{32} \Rightarrow P' = 32P\)"))

at(10)

q(15, "Mechanical Properties of Fluids",
  p("A water drop of radius 1 cm is broken into 729 equal droplets. If surface tension of water is 75 dyne/cm, then the gain in surface energy upto first decimal place will be :",
    r"(Given \(\pi = 3.14\))"),
  opts(r"\(8.5 \times 10^{-4}\) J", r"\(8.2 \times 10^{-4}\) J", r"\(7.5 \times 10^{-4}\) J", r"\(5.3 \times 10^{-4}\) J"),
  ["C"],
  p("Given surface tension",
    "T = 75 dyne/cm",
    r"Here, \(\frac{4}{3}\pi R^3 = \frac{4}{3}\pi r^3 \cdot 729\)",
    r"\(R = 9r\)",
    r"\(\Delta U = 729 \cdot T \cdot 4\pi r^2 - T \cdot 4\pi R^2\)",
    r"\(= T \cdot 4\pi R^2\,(9 - 1)\)",
    r"\(= 8 \cdot T \cdot 4\pi R^2 = 8 \times 75 \times 10^{-3} \times 4\pi \times 10^{-4} = 7536 \times 10^{-7}\)"))

q(16, "Gravitation",
  p("The percentage decrease in the weight of a rocket, when taken to a height of 32 km above the surface of earth will, be :",
    "(Radius of earth = 6400 km)"),
  opts("1%", "3%", "4%", "0.5%"),
  ["A"],
  p(r"\(w_1 = mg = \frac{mGM}{R^2}\)",
    r"\(w_2 = mg' = mg\left(1 - \frac{2h}{R}\right)\)",
    r"\(\frac{w_2 - w_1}{w_1} = \frac{mg' - mg}{mg} = \frac{mg\left[1 - \frac{2h}{R} - 1\right]}{mg}\)",
    r"\(= -\frac{2h}{R} = \frac{-2 \times 32}{6400} = -\frac{1}{100}\)",
    "% loss = 1%"))

at(11)

q(17, "Work, Energy and Power",
  p(r"As per the given figure, two blocks each of mass 250 g are connected to a spring of spring constant 2 Nm<sup>&minus;1</sup>. If both are given velocity \(v\) in opposite directions, then maximum elongation of the spring is :",
    img(17, 11, (443, 530, 832, 635), "two blocks of 250 g each joined by a spring between them")),
  opts(r"\(\frac{v}{2\sqrt{2}}\)", r"\(\frac{v}{2}\)", r"\(\frac{v}{4}\)", r"\(\frac{v}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(2 \times \frac{1}{2}mv^2 = \frac{1}{2}kx^2\)",
    r"\(x = \frac{v}{2}\)"))

at(12)

q(18, "Laws of Motion",
  p("A monkey of mass 50 kg climbs on a rope which can withstand the tension (T) of 350 N. If monkey initially climbs down with an acceleration of 4 m/s<sup>2</sup> and then climbs up with an acceleration of 5 m/s<sup>2</sup>. Choose the correct option (g = 10 m/s<sup>2</sup>)."),
  opts("T = 700 N while climbing upward", "T = 350 N while going downward",
       "Rope will break while climbing upward", "Rope will break while going downward"),
  ["C"],
  p(r"\(T_{up} = m(g + a) = 50\,(10 + 5) = 750\) N",
    r"\(T_{down} = m(g - a) = 50\,(10 - 4) = 300\) N"))

q(19, "Motion in a Plane",
  p("Two projectiles thrown at 30&deg; and 45&deg; with the horizontal respectively, reach the maximum height in same time. The ratio of their initial velocities is :"),
  opts(r"\(1 : \sqrt{2}\)", "2 : 1", r"\(\sqrt{2} : 1\)", "1 : 2"),
  ["C"],
  p(r"\(T_1 = T_2\)",
    r"\(\frac{u_1\sin\theta_1}{g} = \frac{u_2\sin\theta_2}{g}\)",
    r"\(\frac{u_1}{u_2} = \frac{\sin\theta_2}{\sin\theta_1} = \frac{\sin 45^\circ}{\sin 30^\circ} = \frac{1}{\sqrt{2}} \times \frac{2}{1} = \sqrt{2}\)"))

at(13)

q(20, "Experimental Skills",
  p("A screw gauge of pitch 0.5 mm is used to measure the diameter of uniform wire of length 6.8 cm, the main scale reading is 1.5 mm and circular scale reading is 7. The calculated curved surface area of wire to appropriate significant figures is :",
    "[Screw gauge has 50 divisions on its circular scale]"),
  opts(r"6.8 cm<sup>2</sup>", r"3.4 cm<sup>2</sup>", r"3.9 cm<sup>2</sup>", r"2.4 cm<sup>2</sup>"),
  ["B"],
  p(r"Diameter of wire \(= 1.5\text{ mm} + \frac{0.5}{50} \times 7\text{ mm}\)",
    r"\(= 1.5\text{ mm} + \frac{1}{100} \times 7\text{ mm}\)",
    r"\(= 1.57\) mm",
    r"\(A = 2\pi r l = \pi d l\)",
    r"\(= 3.14 \times 1.57 \times 6.8 \times 10^{-1}\ \text{cm}^2\)",
    r"\(= 3.35\ \text{cm}^2\)"))

q(21, "Motion in a Plane",
  p(r"If the initial velocity in horizontal direction of a projectile is unit vector \(\hat{i}\) and the equation of trajectory is \(y = 5x(1 - x)\). The \(y\) component vector of the initial velocity is __________ \(\hat{j}\).",
    "(Take g = 10 m/s<sup>2</sup>)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(y = 5x - 5x^2\)",
    r"\(= \tan\theta \cdot x - \frac{1}{2}g\frac{x^2}{u^2\cos^2\theta}\)",
    r"\(\Rightarrow \tan\theta = 5 = \frac{v_y}{v_x} = v_y\)"))

at(14)

q(22, "System of Particles and Rotational Motion",
  p(r"A disc of mass 1 kg and radius R is free to rotate about a horizontal axis passing through its centre and perpendicular to the plane of disc. A body of same mass as that of disc is fixed at the highest point of the disc. Now the system is released, when the body comes to the lowest position, its angular speed will be \(4\sqrt{\frac{x}{3R}}\) rad s<sup>&minus;1</sup> where \(x =\) __________.",
    "(g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"By energy conservation \(k_i + u_i = k_f + u_f\)",
    r"\(0 + mgR = \frac{1}{2}I\omega^2 - mgR \Rightarrow \frac{1}{2}\left(\frac{mR^2}{2} + mR^2\right)\omega^2 = 2mgR\)",
    r"\(\omega = \sqrt{\frac{8g}{3R}} = 4\sqrt{\frac{5}{3R}}\)"))

q(23, "Experimental Skills",
  p(r"In an experiment to determine the Young's modulus of wire of a length exactly 1 m, the extension in the length of the wire is measured as 0.4 mm with an uncertainty of \(\pm\) 0.02 mm when a load of 1 kg is applied. The diameter of the wire is measured as 0.4 mm with an uncertainty of \(\pm\) 0.01 mm. The error in the measurement of Young's modulus (\(\Delta Y\)) is found to be \(x \times 10^{10}\) Nm<sup>&minus;2</sup>. The value of \(x\) is __________.",
    "(take g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(Y = \frac{F\ell}{\Delta\ell}\cdot\frac{4}{\pi d^2} = 19.89 \times 10^{10}\)",
    r"\(\frac{\delta Y}{Y} = \frac{\delta(\Delta\ell)}{\Delta\ell} + 2\frac{\delta d}{d}\)",
    r"\(= \frac{1}{10}\)",
    r"\(\Rightarrow \delta Y = Y \cdot \frac{1}{10} = 19.89 \times 10^{10} \times \frac{1}{10} = 1.9 \times 10^{10}\)"))

q(24, "Waves",
  p(r"When a car is approaching the observer, the frequency of horn is 100 Hz. After passing the observer, it is 50 Hz. If the observer moves with the car, the frequency will be \(\frac{x}{3}\) Hz where \(x =\) __________."),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(\left(\frac{v}{v - v_s}\right)f = 100\) &hellip;(1)",
    r"\(\left(\frac{v}{v + v_s}\right)f = 50\) &hellip;(2)",
    r"\(\frac{v + v_s}{v - v_s} = 2,\quad v_s = \frac{v}{3}\)",
    r"from (1)",
    r"\(\frac{3f}{2} = 100\)",
    r"\(f = \frac{200}{3}\text{ Hz} = \frac{x}{3}\quad \therefore x = 200\) Hz"))

at(15)

q(25, "Electrostatic Potential and Capacitance",
  p(r"A composite parallel plate capacitor is made up of two different dielectric materials with different thickness (\(t_1\) and \(t_2\)) as shown in figure. The two different dielectric materials are separated by a conducting foil F. The voltage of the conducting foil is __________ V.",
    img(25, 15, (150, 700, 540, 880), "a parallel plate capacitor connected to a 100 V battery, with two dielectric layers between the plates: the upper with relative permittivity 3 and thickness t1 = 0.5 mm, the lower with relative permittivity 4 and thickness t2 = 1 mm")),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(C_1 = \frac{3\varepsilon_0 A}{0.5\text{ mm}}\)",
    r"\(C_2 = \frac{4\varepsilon_0 A}{1\text{ mm}}\)",
    r"\(C_{eq} = \frac{C_1C_2}{C_1 + C_2} \Rightarrow q = \frac{C_1C_2\varepsilon}{C_1 + C_2}\)",
    r"\(V_2 = \frac{C_1\varepsilon}{C_1 + C_2} = \frac{6}{6 + 4} \times 100 = 60\) V",
    r"Taking the lower plate (joined to the negative terminal) as zero, the foil is at 60 V."),
  key="Verified on review (NTA key as quoted by Resonance: 60; Resonance: Bonus)",
  note="Resonance called it bonus because the question does not say from which point the foil's voltage is measured. With the battery's negative terminal (the lower plate) at zero, the usual convention, the layers are capacitors in series with C1 : C2 = 6 : 4, the lower layer takes 60 V and the foil is at 60 V, NTA's answer. The working's last step has been completed.")

at(16)

q(26, "Current Electricity",
  p(r"Resistances are connected in a meter bridge circuit as shown in the figure. The balancing length \(l_1\) is 40 cm. Now an unknown resistance \(x\) is connected in series with P and new balancing length is found to be 80 cm measured from the same end. Then the value of \(x\) will be __________ \(\Omega\).",
    img(26, 16, (170, 260, 530, 470), "a meter bridge: wire AC with jockey J at distance l1 from A; resistance P = 4 ohm in the left gap and Q in the right gap, joined at B through a galvanometer G to the jockey; a cell E and key K connected across AC")),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\frac{P}{Q} = \frac{40}{60} \Rightarrow P = \frac{2}{3}Q\)",
    r"\(\frac{P + x}{Q} = \frac{80}{20}\)",
    r"\(\frac{P + x}{P} = \frac{80}{20} \times \frac{60}{40}\)",
    r"\(\frac{P + x}{P} = 4 \times \frac{3}{2}\)",
    r"\(P + x = 6P\)",
    r"\(x = 5P = 20\ \Omega\)"))

q(27, "Alternating Current",
  p(r"The effective current I in the given circuit at very high frequencies will be __________ A.",
    img(27, 16, (170, 975, 860, 1215), "an AC source of 220 V driving two parallel branches that rejoin through two shunt capacitors of 0.5 microfarad: the top branch has 8 ohm, 20 mH, 6 microfarad, 4 ohm, 50 mH, 8 ohm in series; the bottom branch has 0.5 microfarad with 1 ohm, 0.8 microfarad with 4 ohm, and 0.8 microfarad with 2 ohm in series")),
  [],
  {"value": 44, "tolerance": 0},
  p(r"At very high frequency \(X_C = 0\) and \(X_L = \infty\)",
    img(27, 17, (170, 140, 790, 385), "the same circuit with the inductors marked open and every capacitor marked short"),
    img(27, 17, (170, 410, 545, 575), "the reduced circuit: a 1 ohm resistor, then two 4 ohm resistors in parallel, then a 2 ohm resistor, connected to the 220 V source"),
    r"\(i = 44\) A"))

at(17)

q(28, "Ray Optics and Optical Instruments",
  p(r"The graph between \(\frac{1}{u}\) and \(\frac{1}{v}\) for a thin convex lens in order to determine its focal length is plotted as shown in the figure. The refractive index of lens is 1.5 and its both the surfaces have same radius of curvature R. The value of R will be __________ cm.",
    r"(where \(u\) = object distance, \(v\) = image distance)",
    img(28, 17, (185, 830, 790, 1210), "a straight line graph with 1/u (cm^-1) on the horizontal axis from -0.10 to 0 and 1/v (cm^-1) on the vertical axis from 0 to 0.10; the line runs from B at 1/u = -0.10 on the axis up to A at 1/v = 0.10 on the vertical axis")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"At \(\frac{1}{u} = 0\), \(\frac{1}{v} = 0.10\), so \(\frac{1}{f} = 0.1\)",
    r"\(\frac{1}{f} = (\mu - 1)\left(\frac{2}{R}\right) = 0.10\)",
    r"\(\frac{1}{2} \times \frac{2}{R} = 0.1 \Rightarrow R = 10\) cm"),
  note="The printed working ends 'R = 10 m'; the unit is cm (the question asks for cm and the working gives 1/f = 0.1 cm^-1).")

at(18)

q(29, "Atoms",
  p(r"In the hydrogen spectrum, \(\lambda\) is the wavelength of first transition line of Lyman series. The wavelength difference will be &ldquo;\(a\lambda\)&rdquo; between the wavelength of \(3^{rd}\) transition line of Paschen series and that of \(2^{nd}\) transition line of Balmer series where \(a =\) __________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"In hydrogen atom (\(Z = 1\))",
    r"\(\frac{1}{\lambda} = R_H \times Z^2\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(1^{st}\) line of Lyman series \([n_1 = 1\) and \(n_2 = 2]\)",
    r"\(\frac{1}{\lambda} = R_H\left[\frac{1}{1} - \frac{1}{2^2}\right] = R_H\left[\frac{3}{4}\right]\)",
    r"\(\lambda = \frac{4}{3R_H} \Rightarrow \frac{1}{R_H} = \frac{3\lambda}{4}\)",
    r"\(3^{rd}\) line of Paschen series \([n_1 = 3,\ n_2 = 6]\)",
    r"\(\frac{1}{\lambda_2} = R_H\left[\frac{1}{9} - \frac{1}{36}\right] = R_H\left[\frac{4 - 1}{36}\right] \Rightarrow \frac{R_H}{12}\)",
    r"\(2^{nd}\) line of Balmer series \([n_1 = 2\) and \(n_2 = 4]\)",
    r"\(\frac{1}{\lambda_3} = R_H\left[\frac{1}{4} - \frac{1}{16}\right] \Rightarrow \lambda_3 = \frac{16}{3R_H}\)",
    r"\((\lambda_2 - \lambda_3) = \frac{12}{R_H} - \frac{16}{3R_H} = \left[\frac{36 - 16}{3R_H}\right] = \frac{20}{3R_H}\)",
    r"\((\lambda_2 - \lambda_3) = \left(\frac{20}{3} \times \frac{3}{4}\right)\lambda = 5\lambda\)",
    r"\(a = 5\)"))

at(19)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the circuit shown below, maximum zener diode current will be __________ mA.",
    img(30, 19, (350, 150, 900, 340), "a variable source of 100 to 120 V in series with a 4 kilo-ohm resistor; current I then splits into the zener diode branch (current Iz, Vz = 60 V) and a 10 kilo-ohm load branch (current IL)")),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Voltage across zener diode = 60 volt constant",
    r"\(I(10\ \text{k}\Omega) = 60\)",
    r"Current in 10 k\(\Omega\) \(I = 6\) mA constant",
    r"Maximum voltage across 4 k\(\Omega = 120 - 60 = 60\) volt",
    r"Maximum current in 4 k\(\Omega = \frac{60}{4}\) mA \(= 15\) mA",
    r"Maximum current through zener diode \(= 15 - 6 = 9\) mA"),
  note="The printed working reads 'Voltage across zener diode = 40 volt' and 'I(40 kΩ) = 40'; these are typos for 60 V and 10 kΩ, as the rest of the working uses.")

paper.save()
