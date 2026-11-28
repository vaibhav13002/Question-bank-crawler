"""10 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-10-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A zener diode of power of rating 1.6 W is to be used as voltage regulator. If the zener diode has a breakdown of 8 V and it has to regulate voltage fluctuating between 3 V and 10 V. The value of resistance \(R_s\) for safe operation of diode will be",
    img(31, 2, (440, 262, 770, 402), "zener diode voltage regulator: series resistance Rs on the top line from the unregulated voltage, a zener diode across the output, and the regulated voltage taken across the diode")),
  opts(r"13 \(\Omega\)", r"10 \(\Omega\)", r"13.3 \(\Omega\)", r"12 \(\Omega\)"),
  ["B"],
  p(img(31, 2, (160, 505, 500, 670), "regulator circuit with points R, P, Q, S: 10 V at R, 8 V at P across the zener diode, and 0 V at Q and S"),
    r"\(V_Q = Q\) volt",
    r"\(V_P - V_q = Q\) volt",
    "Current through zener diode",
    r"\(i = \frac{P}{V} = \frac{1.6\ \mathrm{W}}{8} = 0.2\ \mathrm{A}\)",
    r"\(V_R - V_P = (10 - 8)\) volt",
    r"\(R = \frac{V_C - V_A}{I} = \frac{2\ \mathrm{V}}{0.2\ \mathrm{A}} \Rightarrow 10.00\) Option (2)"))

q(32, "Mechanical Properties of Fluids",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Pressure in a reservoir of water is same at all points at the same level of water.",
    "<strong>Statement II :</strong> The pressure applied to enclosed water is transmitted in all directions equally.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["B"],
  None)

q(33, "Atoms",
  p("The angular momentum for the electron in Bohr's orbit is L. If the electron is assumed to revolve in second orbit of hydrogen atom, then the change in angular momentum will be"),
  opts("2 L", "L", "zero", r"\(\frac{L}{2}\)"),
  ["B"],
  p(r"\(L = mvr\)",
    r"\(\because r \propto n^2\)",
    r"\(\because v \propto 1/n\)",
    r"\(L \propto n\)",
    r"also \(L = \frac{nh}{2\pi}\)",
    r"\(L_1 = \frac{1 \cdot h}{2\pi}\)",
    r"\(L_2 = \frac{2 \cdot h}{2\pi}\)",
    r"\(\therefore\) Change \((L_2 - L_1) = 2L - L = L\)"))

at(3)

q(34, "Kinetic Theory",
  p("Match List I with List II :",
    "<strong>List I</strong>",
    "(A) 3 Translation degrees of freedom",
    "(B) 3 Translation, 2 rotational degrees of freedoms",
    "(C) 3 Translation, 2 rotational and 1 vibrational degrees of freedom",
    "(D) 3 Translation, 3 rotational and more than one vibrational degrees of freedom",
    "<strong>List II</strong>",
    "(I) Monoatomic gases",
    "(II) Polyatomic gases",
    "(III) Rigid diatomic gases",
    "(IV) Nonrigid diatomic gases",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(I), (B)-(IV), (C)-(III), (D)-(II)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)", "(A)-(I), (B)-(III), (C)-(IV), (D)-(II)"),
  ["D"],
  p("Factual"))

q(35, "Electromagnetic Waves",
  p("A carrier wave of amplitude 15 V is modulated by a sinusoidal base band signal of amplitude 3 V. The ratio of maximum amplitude to minimum amplitude in an amplitude modulated wave is"),
  opts("2", "5", "3/2", "1"),
  ["C"],
  p(r"\(\frac{A_{max}}{A_{min}} = \frac{A_C + A_M}{A_C - A_M} = \frac{15 + 3}{15 - 3} = \frac{3}{2}\)"))

q(36, "Electrostatic Potential and Capacitance",
  p("The equivalent capacitance of the combination shown is",
    img(36, 3, (415, 1130, 785, 1250), "a loop with a capacitor C in the top branch, capacitor C in the bottom branch, and two capacitors C hanging as vertical branches in the middle, with the terminals at the left and right")),
  opts(r"\(\frac{C}{2}\)", r"\(\frac{5}{3}C\)", "4C", "2C"),
  ["D"],
  p(img(36, 3 + 1, (170, 145, 540, 345), "the same circuit with a battery connected across the terminals: the left terminals of the top and bottom capacitors at V, the two middle capacitors and the far side at 0 V"),
    "The circuit can be reduced",
    img(36, 3 + 1, (170, 395, 455, 530), "two capacitors in parallel between the terminals"),
    r"\(C_{eq} = C + C = 2C\)"))

at(4)

q(37, "Moving Charges and Magnetism",
  p("Given below are two statements :",
    "Statement I : If the number of turns in the coil of a moving coil galvanometer is doubled then the current sensitivity becomes double.",
    "Statement II : Increasing current sensitivity of a moving coil galvanometer by only increasing the number of turns in the coil will also increase its voltage sensitivity in the same ratio",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["B"],
  p(r"Current sensitivity \(= \frac{BNA}{K}\)",
    r"Voltage sensitivity \(= \frac{BNA}{KR}\,\theta\)",
    "(1) if N is doubled then current sensitivity is doubled",
    "(2) N doubled, R is also doubled, No change in voltage sensitivity"))

q(38, "Oscillations",
  p(r"A particle executes S.H.M. of amplitude A along x-axis. At t = 0, the position of the particle is \(x = \frac{A}{2}\) and it moves along positive x-axis. The displacement of particle in time t is \(x = A\sin(\omega t + \delta)\), then the value of \(\delta\) will be"),
  opts(r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{2}\)"),
  ["A"],
  p(r"At t = 0 the particle is at \(x = A/2\) and moving along the positive x-axis.",
    r"\(x = A\sin(\omega t + \delta)\)",
    r"\(\frac{A}{2} = A\sin(\omega t + \delta)\)",
    r"\(\sin\frac{\pi}{6} = \delta\)",
    r"\(\delta = \frac{\pi}{6}\)"))

at(5)

q(39, "Electromagnetic Waves",
  p("The energy of an electromagnetic wave contained in a small volume oscillates with"),
  opts("the frequency of the wave", "half the frequency of the wave", "double the frequency of the wave", "zero frequency"),
  ["C"],
  p(r"\(E = E_0\sin(\omega t - kx)\)",
    r"Energy density \(\frac{du}{dv} = \varepsilon_0E^2\left(\sin^2(\omega t - kx)\right) = \frac{\varepsilon_0E_0^2}{2}\left[1 - \cos(2\omega t - 2kx)\right]\)"))

q(40, "Thermodynamics",
  p("Consider two containers A and B containing monoatomic gases at the same pressure (P), Volume (V) and Temperature (T). The gas in A is compressed isothermally to 1/8 of its original volume while the gas in B is compressed adiabatically to 1/8 of its original volume. The ratio of final pressure of gas in B to that of gas in A is"),
  opts("8", r"\(8^{\frac{3}{2}}\)", "4", r"\(\frac{1}{8}\)"),
  ["C"],
  p("Isothermal process",
    r"\(PV = P_A\left(\frac{V}{8}\right)\)",
    r"\(P_A = 8P\) ...(i)",
    "Adiabatic process",
    r"\(P_1V_1^{\gamma} = P_2V_2^{\gamma}\)",
    r"\(\frac{P_B}{P} = \left(\frac{V_1}{V_2}\right)^{\gamma}\); \(\frac{P_B}{P} = \left(\frac{V}{V/8}\right)^{5/3}\)",
    r"\(P_B = 32P\)",
    r"\(\frac{P_B}{P_A} = \frac{32P}{8P} = 4\)"))

at(6)

q(41, "Current Electricity",
  p(r"The equivalent resistance of the circuit shown below between points a and b is :",
    img(41, 6, (490, 140, 700, 292), "a triangle of resistors between points alpha and beta: three 4 ohm resistors from the centre to the three corners, 4 ohm resistors along the two upper sides, and a 16 ohm resistor along the base")),
  opts(r"3.2 \(\Omega\)", r"24 \(\Omega\)", r"20 \(\Omega\)", r"16 \(\Omega\)"),
  ["A"],
  p(img(41, 6, (170, 395, 545, 575), "the circuit redrawn: a 16 ohm resistor in parallel with a series branch of 4 ohm resistors"),
    r"\(R_{eq} = \frac{16 \times 4}{16 + 4} = \frac{16}{5} = 3.2\ \Omega\)"))

q(42, "Ray Optics and Optical Instruments",
  p("An object is placed at a distance of 12 cm in front of a plane mirror. The virtual and erect image is formed by the mirror. Now the mirror is moved by 4 cm towards the stationary object. The distance by which the position of image would be shifted, will be"),
  opts("8 cm towards mirror", "2 cm towards mirror", "8 cm away from mirror", "4 cm towards mirror"),
  ["A"],
  p("Initial",
    img(42, 6, (165, 905, 520, 1040), "initial position: object O at x = 12 cm in front of a mirror at x = 0 and its image I at x = 12 cm behind the mirror"),
    "Final",
    img(42, 6, (165, 1085, 520, 1215), "final position: the mirror at x = -4 cm, object O at x = 8 cm from the mirror and the image I at x = 8 cm behind the mirror")))

at(7)

q(43, "Alternating Current",
  p("Given below are two statements :",
    "Statement I : Maximum power is dissipated in a circuit containing an inductor, a capacitor and a resistor connected in series with an AC source, when resonance occurs",
    "Statement II : Maximum power is dissipated in a circuit containing pure resistor due to zero phase difference between current and voltage.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["A"],
  p("Impedance",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2}\) at Resonance \(X_L = X_C\)",
    r"\(Z_{min} = R\) (Pure resistive)"))

q(44, "Gravitation",
  p("Two satellites of masses m and 3m revolve around the earth in circular orbits of radii r &amp; 3r respectively. The ratio of orbital speeds of the satellites respectively is"),
  opts("1 : 1", r"\(\sqrt{3} : 1\)", "3 : 1", "9 : 1"),
  ["B"],
  p(r"\(V = \sqrt{\frac{GM}{r}}\)",
    r"\(V \propto \frac{1}{\sqrt{r}}\)",
    r"\(\frac{V_1}{V_2} = \sqrt{\frac{r_2}{r_1}} = \sqrt{\frac{3}{1}} = \sqrt{3} : 1\)"))

q(45, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelength of a molecule in a gas at room temperature (300 K) is \(\lambda_1\). If the temperature of the gas is increased to 600 K, then the de Broglie wavelength of the same gas molecule becomes :"),
  opts(r"\(\frac{1}{2}\lambda_1\)", r"\(\frac{1}{\sqrt{2}}\lambda_1\)", r"\(\sqrt{2}\lambda_1\)", r"\(2\lambda_1\)"),
  ["B"],
  p(r"\(\lambda = \frac{h}{P} = \frac{h}{mV_{rms}}\)",
    r"From K.T.G. \(V_{rms} \propto \sqrt{T}\)",
    r"\(\lambda \propto \frac{1}{\sqrt{T}}\)",
    r"\(\frac{\lambda_2}{\lambda_1} = \sqrt{\frac{T_1}{T_2}} = \sqrt{\frac{300}{600}} = \frac{1}{\sqrt{2}}\)"))

at(8)

q(46, "System of Particles and Rotational Motion",
  p("A particle of mass m moving with velocity v collides with a stationary particle of mass 2m. After collision, then stick together and continue to move together with velocity"),
  opts(r"\(\frac{v}{2}\)", r"\(\frac{v}{3}\)", r"\(\frac{v}{4}\)", "v"),
  ["B"],
  p(r"Before collision, the particle m moves with velocity \(V_1\) towards the stationary particle 2m. After collision, m and 2m move together with velocity \(V_2\).",
    r"\(P_i = P_f\)",
    r"\(mv_1 + 2m \times 0 = (3m)V_2\)",
    r"\(V_2 = V/3\)"))

q(47, "Units and Measurement",
  p(r"A physical quantity P is given as \(P = \frac{a^2b^3}{c\sqrt{d}}\). The percentage error in the measurement of a, b, c and d are 1%, 2%, 3% and 4% respectively. The percentage error in the measurement of quantity P will be"),
  opts("12%", "14%", "16%", "13%"),
  ["D"],
  p(r"\(\left|\frac{\Delta P}{P}\right| \times 100 = \left(\frac{2\Delta a}{a} + \frac{3\Delta b}{b} + \frac{\Delta c}{c} + \frac{1}{2}\frac{\Delta d}{d}\right) \times 100\)",
    r"\(= \left(2 \times 1 + 3 \times 2 + 3 + \frac{1}{2} \times 4\right) = 13\%\)"),
  note="The printed working writes the factors as 2, 2, 2 and 1/2 on the first line and uses 2, 3, 1 and 1/2 on the second; the exponents in the question are 2 for a, 3 for b, 1 for c and 1/2 for d, so the working has been written with those. The result of 13% is unaffected.")

q(48, "Motion in a Plane",
  p(r"The range of the projectile projected at an angle of \(15^\circ\) with horizontal is 50 m. If the projectile is projected with same velocity at an angle of \(45^\circ\) with horizontal, then its range will be"),
  opts(r"\(100\sqrt{2}\) m", "50 m", "100 m", r"\(50\sqrt{2}\) m"),
  ["C"],
  p(r"\(R \propto \sin 2\theta\)",
    r"\(\frac{R_1}{R_2} = \frac{\sin(2 \times 15^\circ)}{\sin(2 \times 45^\circ)} = \frac{\sin 30^\circ}{\sin 90^\circ} = \frac{1}{2}\)",
    r"\(\frac{50}{R_2} = \frac{1}{2}\)",
    r"\(R_2 = 100\) m"))

q(49, "Gravitation",
  p(r"Assuming the earth to be a sphere of uniform mass density, the weight of a body at a depth \(d = \frac{R}{2}\) from the surface of earth, if its weight on the surface of earth is 200 N, will be : (Given R = radius of earth)"),
  opts("400 N", "500 N", "300 N", "100 N"),
  ["D"],
  p(r"\(M = \frac{w}{g} = \frac{200}{10} = 20\) kg",
    "g due to gravity at a depth",
    r"\(g_d = g\left(1 - \frac{d}{R}\right)\)",
    r"\(g_d = g\left(1 - \frac{R/2}{R}\right) = \frac{g}{2} = 5\ \mathrm{m/s^2}\)",
    r"\(w = mg\) at \(d = R/2\)",
    r"\(\Rightarrow 20 \times 5 = 100\) N"))

at(9)

q(50, "Motion in a Straight Line",
  p("The position-time graphs for two students A and B returning from the school to their home are shown in figure.",
    img(50, 9, (520, 495, 670, 645), "position x against time t: line A rises from the origin O at a gentle slope and line B starts on the t axis at a later time and rises more steeply, crossing A"),
    "(A) A lives closer to the school",
    "(B) B lives closer to the school",
    "(C) A takes lesser time to reach home",
    "(D) A travels faster than B",
    "(E) B travels faster than A",
    "Choose the correct answer from the options given below :"),
  opts("(B) and (E) only", "(A) and (E) only", "(A), (C) and (E) only", "(A), (C) and (D) only"),
  ["B"],
  p(r"Slope of B \(>\) slope of A",
    r"\(\therefore V_B > V_A\)",
    r"and \(T_B \propto T_A\)"))

q(51, "Mechanical Properties of Solids",
  p(r"Two wires each of radius 0.2 cm and negligible mass, one made of steel and the other made of brass are loaded as shown in the figure. The elongation of the steel wire is _______ \(\times 10^{-6}\) m. [Young's modulus for steel = \(2 \times 10^{11}\ \mathrm{Nm^{-2}}\) and g = 10 ms<sup>&minus;2</sup>]",
    img(51, 9, (500, 1100, 700, 1300), "a steel wire 1.6 m long hanging from a ceiling and carrying a 2 kg mass, with a 1 m brass wire below it carrying a 1.14 kg mass")),
  [],
  {"value": 20, "tolerance": 0},
  p(img(51, 10, (170, 140, 420, 350), "free-body diagram: tension T2 in the steel wire upward and weight 2g downward on the 2 kg mass, tension T1 in the brass wire and weight 1.14g on the 1.14 kg mass"),
    r"Steel wire \((T_2) = 2g + T_1\)",
    r"\(T_2 = 20 + 11.4 = 31.4\) N",
    r"\(\Delta L = \frac{T_2L}{Ay} = \frac{31.4 \times 1.6}{\pi(0.2 \times 10^{-2})^2\,2 \times 10^{11}} = 20 \times 10^{-6}\) m"))

at(10)

q(52, "Waves",
  p(r"A transverse harmonic wave on a string is given by \(y(x, t) = 5\sin(6t + 0.003x)\) where x and y are in cm and t in sec. The wave velocity is __________ ms<sup>&minus;1</sup>."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(K = 0.003\ \mathrm{cm^{-1}}\)",
    r"\(\omega = 6\) rad/sec",
    r"\(v = \frac{\omega}{K} = 20\) m/s"))

q(53, "Electrostatic Potential and Capacitance",
  p(r"Three concentric spherical metallic shells X, Y and Z of radius a, b and c respectively [a &lt; b &lt; c] have surface charge densities \(\sigma\), \(-\sigma\) and \(\sigma\), respectively. The shells X and Z are at same potential. If the radii of X &amp; Y are 2 cm and 3 cm, respectively. The radius of shell Z is _________cm."),
  [],
  {"value": 5, "tolerance": 0},
  p(img(53, 10, (170, 917, 385, 1072), "three concentric spherical shells of radii a, b and c, with the innermost shell X, the middle shell Y and the outermost shell Z"),
    r"\(V_X = V_Z\)",
    r"\(\frac{q_X}{4\pi\varepsilon_0a} + \frac{q_Y}{4\pi\varepsilon_0b} + \frac{q_C}{4\pi\varepsilon_0c} = \frac{q_X}{4\pi\varepsilon_0c} + \frac{q_Y}{4\pi\varepsilon_0c} + \frac{q_Z}{4\pi\varepsilon_0c}\)",
    r"\(\frac{\sigma 4\pi a^2}{a} - \frac{\sigma 4\pi b^2}{b} + \frac{\sigma 4\pi c^2}{c} = \frac{4\pi\sigma(a^2 - b^2 + c^2)}{c}\)",
    r"\(c(a - b + c) = a^2 - b^2 + c^2\)",
    r"\(c(a - b) = a^2 - b^2\)",
    r"\(c = a + b\)",
    r"\(c = 5\) cm"))

at(11)

q(54, "Nuclei",
  p(r"The decay constant for a radioactive nuclide is \(1.5 \times 10^{-5}\ \mathrm{s^{-1}}\). Atomic weight of the substance is 60 g mole<sup>&minus;1</sup>, (\(N_A = 6 \times 10^{23}\)). The activity of 1.0 \(\mu\)g of the substance is _________ \(\times 10^{10}\) Bq."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"No of mole \(= \frac{10^{-6} \times 1}{60} = \frac{10^{-7}}{6}\)",
    r"No of atoms = No of mole \(\times N_A = \frac{10^{-7}}{6} \times 6 \times 10^{23} = 10^{16}\)",
    r"\(A = N_0\lambda e^{-\lambda t}\)",
    r"For t = 0, \(A = A_0 = N_0\lambda\)",
    r"\(= 1.5 \times 10^{-5} \times 10^{16} = 15 \times 10^{10}\) Bq"))

q(55, "Current Electricity",
  p(r"10 resistors each of the resistance 10\(\Omega\) can be connected in such as to get maximum and minimum equivalent resistance. The ratio of maximum and minimum equivalent resistance will be ________."),
  [],
  {"value": 100, "tolerance": 0},
  None)

q(56, "Electromagnetic Induction",
  p(r"A 1 m long metal rod XY completes the circuit as shown in figure. The plane of the circuit is perpendicular to the magnetic field of flux density 0.15 T. If the resistance of the circuit is 5\(\Omega\), the force needed to move the rod in direction, as indicated, with a constant speed of 4m/s will be _________ \(10^{-3}\) N.",
    img(56, 11, (465, 670, 730, 830), "a rod XY sliding to the right with velocity v on rails connected through a 5 ohm resistor on the left, in a region of magnetic field directed into the page")),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(F = i\ell B\)",
    r"\(= \left(\frac{E}{R}\right)\ell B = \left(\frac{B\ell v}{R}\right) \times B = \left(\frac{B\ell v}{R}\right) \times \ell B = \frac{vB^2\ell^2}{R} = \frac{4}{5}\left(\frac{15}{100}\right)^2 \times \ell^2 = \frac{4}{5} \times \frac{225}{10^4} = 18 \times 10^{-3}\) N"))

q(57, "Magnetism and Matter",
  p(r"The current required to be passed through a solenoid of 15 cm length and 60 turns in order to demagnetise a bar magnet of magnetic intensity \(2.4 \times 10^3\ \mathrm{Am^{-1}}\) is _________A."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(I = h\)",
    r"Given \(I = 2.4 \times 10^3\) A/m",
    r"\(2.4 \times 10^3 = H = ni\)",
    r"\(n = \frac{N}{\ell} \Rightarrow 2.4 \times 10^3 = \frac{60}{15 \times 10^{-2}}\,i \Rightarrow i = \frac{2.4 \times 15 \times 10}{60} = \frac{36}{6} = 6\) A"))

q(58, "Wave Optics",
  p(r"Unpolarised light of intensity 32 Wm<sup>&minus;2</sup> passes through the combination of three polaroids such that the pass axis of the last polaroid is perpendicular to that of the pass axis of first polaroid. If intensity of emerging light is 3 Wm<sup>&minus;2</sup>, then the angle between pass axes of first two polaroids is _________."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(I_0 = 32\ \mathrm{W/m^2}\)",
    img(58, 12, (165, 135, 700, 350), "three polaroids in order, 1st, 2nd (at angle theta to the first) and 3rd (perpendicular to the first), with transmitted intensities I0/2, (I0/2)cos squared theta and (I0/2)cos squared theta sin cubed theta as printed"),
    r"\(I_{net} = 3 = \frac{32}{2}\cos^2\theta\sin^2\theta\)",
    r"\(\frac{3}{4} = 4\sin^2\theta\cos^2\theta = (\sin 2\theta)^2\)",
    r"\(\frac{\sqrt{3}}{2} = \sin(2\theta)\)",
    r"\(\theta = 30^\circ\)"))

at(12)

q(59, "Work, Energy and Power",
  p(r"A closed circular tube of average radius 15 cm, whose inner walls are rough, is kept in vertical plane, A block of mass 1 kg fit inside the tube. The speed of block is 22 m/s, when it is introduced at the top of tube. After completing five oscillation, the block stops at the bottom region of tube. The work done by the tube on the block is __________J. (Given g = 10 m/s<sup>2</sup>).",
    img(59, 12, (475, 725, 730, 875), "a vertical circular tube of diameter 30 cm with a 1 kg block at the top moving with speed 22 m/s")),
  [],
  {"value": 245, "tolerance": 0},
  p(r"\(W_f + W_g = \frac{1}{2}M\left[v^2 - u^2\right]\)",
    r"\(W_f + 10 \times 0.3 = -\frac{1}{2} \times 484 \Rightarrow W_f = -245\) J"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: -245)",
  note="NTA's key is 245 and Resonance's own answer is -245. The printed working gives W_f = -245 J, which is the work done by the tube on the block (the block loses energy), so the sign differs from NTA's. NTA's 245 is kept as the answer. The printed working reads 10 x 10.3 for the work of gravity; it should be 10 x 0.3 (g x height of 0.3 m), which has been corrected.")

q(60, "System of Particles and Rotational Motion",
  p(r"If the earth suddenly shrinks to \(\frac{1}{64}\)th of its original volume with its mass remaining the same, the period of rotation of earth becomes \(\frac{24}{x}\) h. The value of x is __________."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"By conservation of angular momentum \(\frac{2}{5}MR^2\omega_f = \frac{2}{5}m\left(\frac{R}{4}\right)^2\omega_2\)",
    r"\(\frac{\omega_1}{\omega_2} = \frac{1}{16} \Rightarrow \frac{T_1}{T_2} = \frac{16}{1} = \frac{t_1}{x}\); \(t_1 \Rightarrow 24 = \frac{16}{1} = \frac{24}{t_2}\)",
    r"\(x = 16\)"))

paper.save()
