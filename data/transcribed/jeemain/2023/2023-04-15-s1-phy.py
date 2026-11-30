"""15 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-15-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Motion in a Straight Line",
  p(r"The position of a particle related to time is given by \(x = (5t^2 - 4t + 5)\) m. The magnitude of velocity of the particle at t = 2s will be:"),
  opts(r"10 ms<sup>&minus;1</sup>", r"06 ms<sup>&minus;1</sup>", r"16 ms<sup>&minus;1</sup>", r"14 ms<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(x(t) = 5t^2 - 4t + 5\)",
    r"\(v = \frac{dx}{dt} = 10t - 4\)",
    r"\(v\big|_{\text{at } t=2} = 10 \times (2) - 4 = 16\) m/sec."))

q(32, "Kinetic Theory",
  p(r"A flask contains Hydrogen and Argon in the ratio 2 : 1 by mass. The temperature of the mixture is 30&deg;C. The ratio of average kinetic energy per molecule of the two gases (K argon/K hydrogen) is :",
    "(Given: Atomic Weight of Ar = 39.9)"),
  opts("1", "39.9", "2", r"\(\frac{39.9}{2}\)"),
  ["A"],
  p(r"\(\langle KE \rangle = \frac{f}{2}KT\)",
    r"\(\langle KE \rangle\) of \(\mathrm{H_2} = \frac{5}{2}KT\)",
    r"\(\langle KE \rangle\) of Ar \(= \frac{3}{2}KT\)",
    r"\(\frac{\langle KE \rangle_{\mathrm{H_2}}}{\langle KE \rangle_{\mathrm{Ar}}} = \frac{5}{3}\)",
    r"Average linear KE of \(\mathrm{H_2} = \frac{3}{2}KT\)",
    r"Average linear KE of Ar \(= \frac{3}{2}KT\)",
    r"\(\frac{\text{linear} \langle KE \rangle_{\mathrm{H_2}}}{\text{linear} \langle KE \rangle_{\mathrm{Ar}}} = \frac{1}{1}\)"),
  key='Verified on review (NTA key: option 1, Resonance: Bonus)',
  note='Resonance marks it Bonus because the question does not say whether translational or total kinetic energy is meant. The total-energy ratio, (3/2)kT/(5/2)kT = 3/5, is not an option, while the average translational kinetic energy per molecule, (3/2)kT, is the same for both gases, so the ratio is 1 (option 1).')

q(33, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelength of an electron having kinetic energy E is \(\lambda\). If the kinetic energy of electron becomes \(\frac{E}{4}\), then its de-Broglie wavelength will be:"),
  opts(r"\(2\lambda\)", r"\(\frac{\lambda}{2}\)", r"\(\frac{\lambda}{\sqrt{2}}\)", r"\(\sqrt{2}\lambda\)"),
  ["A"],
  p(r"\(\lambda_{db} = \frac{h}{\sqrt{2m(KE)}} \propto \frac{1}{\sqrt{KE}}\)",
    r"\(KE \rightarrow \frac{1}{4} \Rightarrow \lambda_{db} \rightarrow 2\) times"))

at(3)

q(34, "Wave Optics",
  p(r"A single slit of width a is illuminated by a monochromatic light of wavelength 600 nm. The value of 'a' for which first minimum appears at \(\theta = 30^\circ\) on the screen will be :"),
  opts(r"1.2 \(\mu\)m", r"3 \(\mu\)m", r"1.8 \(\mu\)m", r"0.6 \(\mu\)m"),
  ["A"],
  p(r"\(\Delta x = d\sin\theta = \lambda\)",
    r"\(d \sin 30^\circ = 600\) nm",
    r"\(d = 1200\) nm \(= 1.2\ \mu\)m"))

q(35, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the given circuit, the current (I) through the battery will be",
    img(35, 3, (478, 365, 745, 570), "a 10 V battery with three branches each of a 10 ohm resistor and a diode (D1, D2, D3) joined between a left node and the right corners, and a further 10 ohm resistor on the right side; the current I leaves the battery")),
  opts("1.5 A", "2A", "1A", "2.5A"),
  ["A"],
  p(img(35, 3, (205, 705, 520, 900), "the equivalent circuit: the forward-biased diode branches replaced by wires and the reverse-biased diode branch by an open switch, with the 10 V battery and current I"),
    r"\(R_{eq} = \frac{20 \times 10}{20 + 10} = \frac{200}{30} = \frac{20}{3}\)",
    r"\(I = \frac{10}{R_{eq}} = \frac{10 \times 3}{20} = 1.5\) A"))

q(36, "Gravitation",
  p(r"Two identical particles each of mass 'm' go round a circle of radius a under the action of their mutual gravitation attraction. The angular speed of each particle will be:"),
  opts(r"\(\sqrt{\frac{Gm}{8a^3}}\)", r"\(\sqrt{\frac{Gm}{4a^3}}\)", r"\(\sqrt{\frac{Gm}{a^3}}\)", r"\(\sqrt{\frac{Gm}{2a^3}}\)"),
  ["B"],
  p(img(36, 4, (215, 112, 425, 265), "a circle of radius a with two particles of mass m at opposite ends of a diameter, each a distance a from the centre"),
    "For circular motion",
    r"\(\frac{Gm^2}{(2a)^2} = m\omega^2 a \Rightarrow \frac{Gm}{4a^3} = \omega^2 \Rightarrow \omega = \sqrt{\frac{Gm}{4a^3}}\)"))

at(4)

q(37, "Electromagnetic Waves",
  p(r"The height of transmitting antenna is 180 m and the height of the receiving antenna is 245 m. The maximum distance between them for satisfactory communication in line of sight will be:",
    "(given R = 6400 km)"),
  opts("96 km", "56 km", "48 km", "104 km"),
  ["D"],
  p(r"\(d_{max} = \sqrt{2Rh_t} + \sqrt{2Rh_r}\)",
    r"\(d_{max} = \sqrt{2 \times 6400 \times 0.18} + \sqrt{2 \times 6400 \times 0.245}\)",
    r"\(d_{max} = 48 + 56 = 104\) km"))

q(38, "Nuclei",
  p(r"The half-life of a radioactive nucleus is 5 years. The fraction of the original sample that would decay in 15 years is:"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{1}{8}\)", r"\(\frac{1}{4}\)", r"\(\frac{7}{8}\)"),
  ["D"],
  p(r"\(N = \frac{N_0}{2^n}\)",
    "for n = 3",
    r"\(N = \frac{1}{8}\)",
    r"fraction left is \(1 - \frac{1}{8} = \frac{7}{8}\)"))

q(39, "Mechanical Properties of Solids",
  p(r"A wire of length 'L' and radius 'r' is clamped rigidly at one end. When the other end of the wire is pulled by a force f, its length increases by '\(\ell\)'. Another wire of same material of length '2L' and radius '2r' is pulled by a force '2f'. The increase in its length will be :"),
  opts(r"\(2\ell\)", r"\(\ell\)", r"\(\ell/2\)", r"\(4\ell\)"),
  ["B"],
  p(r"\(F = \left(\frac{yA}{\ell_0}\right)x\)",
    r"\(x = \frac{F\ell_0}{yA} \Rightarrow x \propto \frac{F\ell_0}{\pi r^2}\)",
    r"\(x = \frac{(2)(2)}{(2)^2}\) = will remain same."))

at(5)

q(40, "Motion in a Plane",
  p(r"The position vector of a particle related to time t is given by",
    r"\(\vec{r} = (10t\,\hat{i} + 15t^2\,\hat{j} + 7\hat{k})\) m",
    "The direction of net force experienced by the particle is :"),
  opts("Positive y - axis", "In x &ndash; y plane", "Positive z -axis", "Positive x &ndash; axis"),
  ["A"],
  p(r"\(\vec{r} = 10t\,\hat{i} + 15t^2\,\hat{j} + 7\hat{k}\)",
    r"\(\vec{v} = \frac{d\vec{r}}{dt} = 10\hat{i} + 30t\hat{j}\)",
    r"\(\vec{a} = \frac{d\vec{v}}{dt} = 30\hat{j}\)",
    r"\(\vec{F} = (m)\vec{a} = (m)(30\hat{j})\) = Along y-direction."))

q(41, "Oscillations",
  p("In a linear Simple Harmonic Motion (SHM)",
    "(A) Restoring force is directly proportional to the displacement.",
    "(B) The acceleration and displacement are opposite in direction.",
    "(C) The velocity is maximum at mean position.",
    "(D) The acceleration is minimum at extreme points.",
    "Choose the correct answer from the options given below:"),
  opts("(A), (B) and (C) only", "(C) and (D) only", "(A), (B) and (D) only", "(A), (C) and (D) only"),
  ["A"],
  p(r"(A) For SHM \(F_{net} \propto -x\)",
    r"(B) \(a \propto -x\)",
    "(C) At mean position, V is maximum",
    r"(D) At the extreme position, \(|F|_{max} \Rightarrow |a|_{max}\)"))

at(6)

q(42, "Electromagnetic Waves",
  "<table><tr><th colspan=\"2\">List I</th><th colspan=\"2\">List II</th></tr>"
  "<tr><td>(A)</td><td>Microwave</td><td>(I)</td><td>400 nm to 1 nm</td></tr>"
  "<tr><td>(B)</td><td>Ultraviolet</td><td>(II)</td><td>1 nm to 10<sup>&minus;3</sup> nm</td></tr>"
  "<tr><td>(C)</td><td>X-Ray</td><td>(III)</td><td>1 mm to 700 nm</td></tr>"
  "<tr><td>(D)</td><td>Infra-red</td><td>(IV)</td><td>0.1 m to 1 mm</td></tr></table>"
  + p("Match List I with List II of Electromagnetic waves with corresponding wavelength range:",
      "Choose the correct answer from the options given below:"),
  opts("(A)-(IV), (B)-(I), (C)-(III), (D)-(II)", "(A)-(I), (B)-(IV), (C)-(II), (D)-(III)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(II), (C)-(II), (D)-(III)"),
  ["C"],
  p(r"(A) Microwave \(\Rightarrow \lambda \in\) (1 mm \(\leftrightarrow\) 0.1 m)",
    r"(B) UV \(\Rightarrow \lambda \in\) (400 nm \(\leftrightarrow\) 1 nm)",
    r"(C) X-ray \(\Rightarrow \lambda \in\) (1 nm \(\leftrightarrow\) 1 pm)",
    r"(D) Infra-red \(\Rightarrow \lambda \in\) (1 mm \(\leftrightarrow\) 700 nm)"))

q(43, "Electric Charges and Fields",
  p("The electric field due to a short electric dipole at a large distance (r) from centre of dipole on the equatorial plane varies with distance as :"),
  opts(r"\(\frac{1}{r}\)", "r", r"\(\frac{1}{r^2}\)", r"\(\frac{1}{r^3}\)"),
  ["D"],
  p(r"\(E_{dipole} \propto \frac{1}{r^3}\)"))

q(44, "Moving Charges and Magnetism",
  p(r"For designing a voltmeter of range 50 V and an ammeter of range 10 mA using a galvanometer which has a coil of resistance 54 \(\Omega\) showing a full scale deflection for 1 mA as in figure.",
    img(44, 6, (478, 845, 745, 1050), "top: a 1 mA galvanometer G of 54 ohm in series with a resistor R across a 50 V source, for the voltmeter; bottom: a 1 mA galvanometer G of 54 ohm in parallel with a resistor r, for the ammeter"),
    r"(A) for voltmeter \(R \approx 50\) k\(\Omega\)",
    r"(B) for ammeter \(r \approx 0.2\Omega\)",
    r"(C) for ammeter \(r = 6\Omega\)",
    r"(D) for voltmeter \(R = 5\)k\(\Omega\)",
    r"(E) for voltmeter \(R = 500\Omega\)",
    "Choose the correct answer from the options given below:"),
  opts("(C) and (D)", "(A) and (B)", "(C) and (E)", "(A) and (C)"),
  ["D"],
  p(r"For voltmeter \((\Delta V)_{max} = (i_g)_{max}(R + R_g)\)",
    r"\(50 = (1 \times 10^{-3})(R + 54) \Rightarrow R = 50\ \mathrm{K}\Omega - 54\)",
    r"\(R \approx 50\ \mathrm{K}\Omega\)",
    r"For Ammeter \(i_g R_g = (i - i_g)(s)\)",
    r"\((i)_{max} = \left(\frac{R_g + s}{s}\right)(i_g)_{max}\)",
    r"\(10 \times 10^{-3} = \frac{54 + (s)}{(s)} \times 1 \times 10^{-3}\)",
    r"\(10s = 54 + s\)",
    r"\(9s = 54\)",
    r"\(s = 6\ \Omega\)"))

at(7)

q(45, "Units and Measurement",
  p(r"The speed of a wave produced in water is given by \(v = \lambda^a g^b \rho^c\). Where \(\lambda\), g and \(\rho\) are wavelength of wave, acceleration due to gravity and density of water respectively. The values of a, b and c respectively, are :"),
  opts(r"1, &minus;1, 0", r"\(\frac{1}{2}, \frac{1}{2}, 0\)", "1, 1, 0", r"\(\frac{1}{2}, 0, \frac{1}{2}\)"),
  ["B"],
  p(r"\(M^0L^1T^{-1} = L^aL^bT^{-2b}M^cL^{-3c}\)",
    r"\(M^0L^1T^{-1} = M^c\,T^{-2b}\,L^{a+b-3c}\)",
    r"\(c = 0\)",
    r"\(b = \pm\frac{1}{2}\)",
    r"\(a + \frac{1}{2} + 0 = 1\)",
    r"\(a = \frac{1}{2}\)",
    r"\(V = \lambda^{1/2}g^{1/2}\rho^0\)"),
  note="The printed working takes b = +1/2 from 'b = ±1/2'; only b = 1/2 satisfies T^-1 = T^-2b.")

q(46, "Gravitation",
  p(r"A body is released from a height equal to the radius (R) of the earth. The velocity of the body when it strikes the surface of the earth will be :",
    "(Given g = acceleration due to gravity on the earth)"),
  opts(r"\(\sqrt{4gR}\)", r"\(\sqrt{\frac{gR}{2}}\)", r"\(\sqrt{2gR}\)", r"\(\sqrt{gR}\)"),
  ["D"],
  p(r"\(-\frac{GMm}{R + h} = \frac{1}{2}mv^2 - \frac{GMm}{R}\)",
    r"\(h = R\)",
    r"\(\frac{1}{2}mv^2 = \frac{GMm}{R} - \frac{GMm}{2R}\)",
    r"\(\frac{1}{2}mv^2 = \frac{GMm}{2R}\)",
    r"\(v = \sqrt{\frac{GM}{R}} = \sqrt{\frac{gR^2}{R}} = \sqrt{gR}\)"))

at(8)

q(47, "Current Electricity",
  p("Given below are two statements:",
    "<b>Statement I :</b> The equivalent resistance of resistors in a series combination is smaller than least resistance used in the combination.",
    "<b>Statement II :</b> The resistivity of the material is independent of temperature.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["B"],
  p(r"\(R_a = R_1 + R_2 + R_3\) = greater than each resistance",
    r"\(\rho = \rho_0(1 + \alpha_R \Delta T)\)"))

q(48, "Motion in a Plane",
  p(r"A vector in x &ndash; y plane makes an angle of \(30^\circ\) with y-axis. The magnitude of y-component of vector is \(2\sqrt{3}\), The magnitude of x-component of the vector will be:"),
  opts("6", "1", r"\(\sqrt{3}\)", "2"),
  ["D"],
  p(img(48, 8, (215, 690, 600, 888), "a vector A in the x-y plane at 30 degrees to the vertical y-axis, with its y-component A cos 30 degrees along the y-axis and its x-component A sin 30 degrees along the x-axis"),
    r"\(A\cos 30^\circ = 2\sqrt{3} \Rightarrow A = 4\)",
    r"x &ndash; Component \(= A\sin 30^\circ = 4 \times \frac{1}{2} = 2\)"))

q(49, "Electromagnetic Induction",
  p(r"A 12 V battery connected to a coil of resistance 6 \(\Omega\) through a switch, drives a constant current in the circuit. The switch is opened in 1 ms. The emf induced across the coil is 20 V. The inductance of the coil is :"),
  opts("8 mH", "10 mH", "5 mH", "12 mH"),
  ["B"],
  p(r"Initially \(i = \frac{\varepsilon}{R} = \frac{12}{6} = 2\) Amp",
    r"Finally \(i = 0\)",
    r"\(\langle\text{emf}\rangle = L\frac{\Delta i}{\Delta t}\)",
    r"\(20 = (L)\frac{2 - 0}{1 \times 10^{-3}} \Rightarrow L = 10\) mH"))

at(9)

q(50, "Thermodynamics",
  p("A thermodynamics system is taken through cyclic process. The total work done in the process is :",
    img(50, 9, (470, 145, 755, 375), "P-V diagram with P in Pa and V in m^3: a triangle C to D to E and back to C, with C at (2, 100), D at (2, 400) and E at (4, 100); the path goes up from C to D, along the slanted line from D to E and left along the horizontal from E to C")),
  opts("300 J", "Zero", "200 J", "100 J"),
  ["A"],
  p(r"W = Area under P-V graph",
    r"\(= \frac{1}{2} \times 2 \times 300 = 300\) J"))

q(51, "Ray Optics and Optical Instruments",
  p(r"The refractive index of a transparent liquid filled in an equilateral hollow prism is \(\sqrt{2}\). The angle of minimum deviation for the liquid will be _____________."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(\mu = \frac{\sin\left(\frac{\delta_{min} + A}{2}\right)}{\sin\left(\frac{A}{2}\right)}\)",
    r"\(\sqrt{2} = \frac{\sin\left(\frac{\delta_{min} + 60}{2}\right)}{\sin\left(\frac{60}{2}\right)} \Rightarrow \delta_{min} = 30^\circ\)"),
  note="The expected answer is in degrees (30).")

q(52, "Electromagnetic Induction",
  p(r"A 20 cm long metallic rod is rotated with 210 rpm about an axis normal to the rod passing through its one end. The other end of the rod is in contact with a circular metallic ring. A constant and uniform magnetic field 0.2T parallel to the axis exists everywhere. The emf developed between the centre and the ring is _______ mV.",
    r"Take \(\pi = \frac{22}{7}\)"),
  [],
  {"value": 88, "tolerance": 0},
  p(r"\(\text{emf} = \frac{B\omega\ell^2}{2} = \frac{(0.2)\left(\frac{210 \times 2\pi}{60}\right)(0.2)^2}{2}\)",
    r"emf = 88 m volt"))

at(10)

q(53, "Moving Charges and Magnetism",
  p(r"An electron in a hydrogen atom revolves around its nucleus with speed of \(6.76 \times 10^6\) ms<sup>&minus;1</sup> in an orbit of radius 0.52 &Aring;. The magnetic field produced at the nucleus of the hydrogen atom is _____________T."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(B = \frac{\mu_0}{4\pi}\frac{qv\sin\theta}{r^2}\)",
    r"\(B = \frac{(10^{-7})(1.6 \times 10^{-19})(6.76 \times 10^6)\sin 90^\circ}{(0.52 \times 10^{-10})^2}\)",
    r"\(B = 40\) T"))

q(54, "Electrostatic Potential and Capacitance",
  p(r"In the given figure the total charge stored in the combination of capacitors is 100 \(\mu\)C. The value of 'x' is _____________.",
    img(54, 10, (540, 430, 685, 640), "three capacitors in parallel across a 10 V source: C1 = 2 microfarad, C2 = x microfarad and C3 = 3 microfarad")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(C_{eq} = 3 + 2 + x = 5 + x\)",
    r"\(Q = C_{eq}V = (5 + x)\,10 = 100\)",
    r"\(\Rightarrow 5 + x = 10\)",
    r"\(\Rightarrow x = 5\)"))

q(55, "System of Particles and Rotational Motion",
  p(r"A solid sphere and a solid cylinder of same mass and radius are rolling on a horizontal surface without slipping. The ratio of their radius of gyrations respectively (\(k_{sph} : k_{cyl}\)) is \(2 : \sqrt{x}\). The value of x is ______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"For solid sphere \(I_{cm} = \frac{2}{5}MR^2 = MR_{eq}^2\)",
    r"\(R_{eq} = \sqrt{\frac{2}{5}}R\)",
    r"For solid cylinder \(I_{cm} = \frac{MR^2}{2} = MR_{eq}^2\)",
    r"\(R_{eq} = \frac{1}{\sqrt{2}}R \Rightarrow \frac{(R_{eq})_{sphere}}{(R_{eq})_{cylinder}} = \frac{\sqrt{\frac{2}{5}}}{\frac{1}{\sqrt{2}}} = \frac{2}{\sqrt{5}}\)"))

at(11)

q(56, "Current Electricity",
  p(r"A network of four resistances is connected to 9V battery, as shown in figure. The magnitude of voltage difference between the points A and B is _____________V.",
    img(56, 11, (490, 185, 735, 500), "a bridge of four resistors: 2 ohm and 4 ohm from the top point A down to the left and right corners, then 4 ohm and 2 ohm from those corners to the bottom point B, with a 9 V battery across the left and right corners")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(56, 11, (205, 605, 530, 848), "the same bridge redrawn with currents: the main current i from the 9 V battery splits into i1 in the upper-left 2 ohm branch and i2 in the lower-left 4 ohm branch"),
    r"\(i = \frac{9}{3} = 3\) A",
    r"\(i_1 = i_2 = \frac{i}{2} = 1.5\) A",
    r"\(V_A - V_B = 4i_2 - 2i_1 = 4 \times 1.5 - 2 \times 1.5 = 6 - 3\)",
    r"\(V_A - V_B = 3\)"))

q(57, "Waves",
  p(r"The fundamental frequency of vibration of a string stretched between two rigid support is 50 Hz. The mass of the string is 18 g and its linear mass density is 20 g/m. The speed of the transverse waves so produced in the string is _____________ ms<sup>&minus;1</sup>."),
  [],
  {"value": 90, "tolerance": 0},
  p(r"\(\mu = \frac{m}{\ell} \Rightarrow 20 = \frac{18}{\ell}\)",
    r"\(\Rightarrow \ell = \frac{18}{20} = \frac{9}{10} = 0.9\) m",
    r"\(f = \frac{v}{2\ell} \Rightarrow v = 2f\ell = 2 \times 50 \times 0.9 = 90\) m/s"))

at(12)

q(58, "Work, Energy and Power",
  p(r"A block of mass 10 kg is moving along x-axis under the action of force F = 5x N. The work done by the force in moving the block from x = 2m to 4m will be _____________J."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(w = \int F\,dx = \int_2^4 5x\,dx = 5\int_2^4 x\,dx\)",
    r"\(w = \frac{5}{2}\left[4^2 - 2^2\right] = \frac{5}{2}[16 - 4] \Rightarrow w = 5/2 \times 12 = 30\) J"))

q(59, "Atoms",
  p(r"As per given figure A, B and C are the first, second and third excited energy levels of hydrogen atom respectively. If the ratio of the two wavelengths \(\left(\text{i.e. }\frac{\lambda_1}{\lambda_2}\right)\) is \(\frac{7}{4n}\), then the value of n will be _____________.",
    img(59, 12, (455, 535, 775, 690), "three horizontal energy levels A (lowest), B and C (highest); a downward arrow of wavelength lambda1 from B to A and a downward arrow of wavelength lambda2 from C to B")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(59, 12, (215, 780, 590, 935), "the same energy levels labelled n = 2 (A), n = 3 (B) and n = 4 (C), with lambda1 the transition from n = 3 to n = 2 and lambda2 the transition from n = 4 to n = 3"),
    r"\(\frac{1}{\lambda_1} = R\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\)",
    r"\(\Rightarrow \frac{1}{\lambda_1} = R\left(\frac{1}{4} - \frac{1}{9}\right) \Rightarrow \frac{1}{\lambda_1} = R\left(\frac{9 - 4}{36}\right) \Rightarrow \lambda_1 = \frac{36}{5R}\)",
    r"\(\&\ \frac{1}{\lambda_2} = R\left(\frac{1}{3^2} - \frac{1}{4^2}\right) = R\left(\frac{1}{9} - \frac{1}{16}\right) \Rightarrow \frac{1}{\lambda_2} = R\left(\frac{16 - 9}{144}\right) \Rightarrow \lambda_2 = \frac{144}{7R}\)",
    r"So \(\frac{\lambda_1}{\lambda_2} = \frac{36}{5R} \times \frac{7R}{144} = \frac{7}{20}\)"))

at(13)

q(60, "Mechanical Properties of Fluids",
  p(r"There is an air bubble of radius 1.0 mm in a liquid of surface tension 0.075 Nm<sup>&minus;1</sup> and density 1000 kg m<sup>&minus;3</sup> at a depth of 10 cm below the free surface. The amount by which the pressure inside the bubble is greater than the atmospheric pressure is _____________ Pa (g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 1150, "tolerance": 0},
  p(img(60, 13, (215, 300, 490, 610), "a tank of liquid of depth h with an air bubble at the bottom; the pressure at the free surface is P0, outside the bubble it is P0 + rho g h, and inside the bubble P0 + rho g h + 2T/r"),
    r"\(P_{in} = P_0 + \rho gh + \frac{2T}{r}\)",
    r"\(\Delta P = \rho gh + \frac{2T}{r}\)",
    r"\(\Delta P = (10^3)(10)(0.1) + \frac{2 \times 0.075}{10^{-3}}\)",
    r"\(\Delta P = 1150\) Pa"),
  key='Verified on review (NTA key: 1150, Resonance: 1150)',
  note='The source prints the surface tension as 0.0075 N/m, but both keys and the working use 0.075 N/m (2T/r = 150 Pa, rho g h = 1000 Pa, total 1150 Pa); the question text has been corrected to 0.075 N/m.')

paper.save()
