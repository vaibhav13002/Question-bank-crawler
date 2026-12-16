"""NEET (UG) 2023 Manipur re-exam (6 Jun 2023), code C4, Physics (Q1 - Q50, Sections A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-cmanipur-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Magnetism and Matter",
  p(r"The variation of susceptibility (\(\chi\)) with absolute temperature (T) for a paramagnetic material is represented as :"),
  opts(img(1, 2, (212, 250, 390, 410), "graph of susceptibility against 1/T: a straight line rising from the origin"),
       img(1, 2, (640, 250, 810, 410), "graph of susceptibility against 1/T: a straight line falling from the vertical axis"),
       img(1, 2, (210, 420, 390, 580), "graph of susceptibility against 1/T: a horizontal line"),
       img(1, 2, (640, 420, 810, 580), "graph of susceptibility against 1/T: a curve rising from the origin and getting steeper")),
  ["A"],
  p(r"Magnetic susceptibility \(\chi \propto \frac{1}{T}\)",
    r"\(\chi\) vs \(\frac{1}{T}\) graph will be a straight line."))

q(2, "Work, Energy and Power",
  p("A bullet of mass m hits a block of mass M elastically. The transfer of energy is the maximum, when :"),
  opts("M = m", "M = 2m", "M &lt;&lt; m", "M >> m"),
  ["A"],
  p(r"Initial velocities: \(u_1 = u\), \(u_2 = 0\); final velocities: \(v_1\), \(v_2\).",
    r"Linear momentum conservation: \(mu = mv_1 + Mv_2\) ...(1)",
    r"Elastic collision: \(-\frac{(v_2 - v_1)}{(0 - u)} = 1 \Rightarrow v_1 = v_2 - u\) ...(2)",
    r"From (1) and (2): \(v_2 = \frac{2mu}{M + m}\)",
    r"Kinetic energy of block M: \(K = \frac{1}{2}Mv_2^2 = \frac{1}{2}M\left(\frac{2mu}{M + m}\right)^2\)",
    r"For maximum K, \(\frac{dK}{dM} = 0\). It gives M = m."))

at(3)

q(3, "Atoms",
  p("The ground state energy of hydrogen atom is −13.6 eV. The energy needed to ionized hydrogen atom from its second excited state will be :"),
  opts("13.6 eV", "6.8 eV", "1.51 eV", "3.4 eV"),
  ["C"],
  p("Second excited state means n = 3",
    r"\(E = -13.6 \times \frac{(1)^2}{n^2} = \frac{-13.6}{(3)^2} = \frac{-13.6}{9} = -1.51\) eV"))

q(4, "Gravitation",
  p("The escape velocity of a body on the earth surface is 11.2 km/s. If the same body is projected upward with velocity 22.4 km/s, the velocity of this body at infinite distance from the centre of the earth will be :"),
  opts(r"\(11.2\sqrt{2}\) km/s", "Zero", "11.2 km/s", r"\(11.2\sqrt{3}\) km/s"),
  ["D"],
  p(r"\(-\frac{GMm}{R} + \frac{1}{2}mV^2 = 0 + \frac{1}{2}mv_1^2\)",
    r"V = 22.4 km/s, \(V_e = \sqrt{\frac{2GM}{R}} = 11.2\) km/s, so \(\frac{V_e^2}{2} = \frac{GM}{R}\)",
    r"\(-\frac{V_e^2}{2} + \frac{V^2}{2} = \frac{v_1^2}{2}\)",
    r"\(-11.2^2 + (22.4)^2 = V_1^2\)",
    r"\(V_1 = (11.2)\sqrt{4 - 1} = 11.2\sqrt{3}\) km/s"))

q(5, "Ray Optics and Optical Instruments",
  p("A lens is made up of 3 different transparent media as shown in figure. A point object O is placed on its axis beyond 2f. How many real images will be obtained on the other side ?",
    img(5, 3, (500, 935, 690, 1090), "a biconvex lens made of three differently shaded horizontal layers of different media, with a point object O on the axis to its left")),
  opts("2", "1", "No image will be formed", "3"),
  ["D"],
  p("There are 3 different medium.", "So number of image will be 3."))

q(6, "Units and Measurement",
  p("The diameter of a spherical bob, when measured with vernier callipers yielded the following values 3.33 cm, 3.32 cm, 3.34 cm, 3.33 cm and 3.32 cm.",
    "The mean diameter to appropriate significant figures is :"),
  opts("3.328 cm", "3.3 cm", "3.33 cm", "3.32 cm"),
  ["C"],
  p(r"\(d_{av} = \frac{16.64}{5} = 3.328 = 3.33\)"))

at(4)

q(7, "Current Electricity",
  p("On the basis of electrical conductivity, which one of the following material has the smallest resistivity ?"),
  opts("Germanium", "Silver", "Glass", "Silicon"),
  ["B"],
  p("Silver is good conductor so, its resistivity will be very less."))

q(8, "Units and Measurement",
  p(r"The mechanical quantity, which has dimensions of reciprocal of mass (M<sup>−1</sup>) is :".replace(r"−", "−")),
  opts("angular momentum", "Coefficient of thermal conductivity", "torque", "gravitational constant"),
  ["D"],
  p(r"Gravitational constant \(G = \frac{Fr^2}{m^2} \Rightarrow \frac{\mathrm{kg\,m\,s^{-2}} \times \mathrm{m^2}}{\mathrm{kg^2}} \Rightarrow \mathrm{kg^{-1}\,m^3\,s^{-2}}\)",
    r"\(= [M^{-1}L^3T^{-2}]\)",
    r"G has dimension of reciprocal of mass (\(M^{-1}\))"))

q(9, "Motion in a Plane",
  p(r"The position of a particle is given by \(\vec{r}(t) = 4t\hat{i} + 2t^2\hat{j} + 5\hat{k}\)",
    "where t is in seconds and r in metre. Find the magnitude and direction of velocity v(t), at t = 1 s, with respect to x-axis."),
  opts(r"\(4\sqrt{2}\ \mathrm{ms^{-1}}\), 45°".replace(r"°", "°"),
       "\\(4\\sqrt{2}\\ \\mathrm{ms^{-1}}\\), 60°",
       "\\(3\\sqrt{2}\\ \\mathrm{ms^{-1}}\\), 30°",
       "\\(3\\sqrt{2}\\ \\mathrm{ms^{-1}}\\), 45°"),
  ["A"],
  p(r"\(\vec{r} = 4t\hat{i} + 2t^2\hat{j} + 5\hat{k}\). Differentiate with respect to time:",
    r"\(\vec{V} = 4\hat{i} + 4t\hat{j} + 0\)",
    r"At t = 1: \(\vec{V} = 4\hat{i} + 4\hat{j}\), \(|V| = \sqrt{4^2 + 4^2} = 4\sqrt{2}\)",
    r"\(\tan\theta = \frac{4}{4} = 1\), \(\theta = \tan^{-1}(1) = 45^\circ\)"))

q(10, "Thermodynamics",
  p("For the given cycle, the work done during isobaric process is :",
    img(10, 4, (430, 1100, 780, 1350), "P-V diagram of a cycle A to B to C to A: A at P = 3 x 10^2 N/m^2 and V = 1 m^3, B at 3 x 10^2 and V = 3 m^3, C at 10^2 and V = 1 m^3")),
  opts("200 J", "Zero", "400 J", "600 J"),
  ["D"],
  p("Work done in isobaric process",
    r"AB = \(p \times \Delta V = 3 \times 10^2 (3 - 1) = 600\) J"))

at(5)

q(11, "Electrostatic Potential and Capacitance",
  p("The equivalent capacitance of the arrangement shown in figure is :",
    img(11, 5, (410, 290, 790, 510), "a battery E connected across a 15 microfarad capacitor in parallel with a series chain of three 15 microfarad capacitors")),
  opts(r"30 \(\mu\)F", r"15 \(\mu\)F", r"25 \(\mu\)F", r"20 \(\mu\)F"),
  ["D"],
  p(r"The three capacitors in series: \(C_{eq} = \frac{15}{3} = 5\ \mu\)F",
    r"This is in parallel with the 15 \(\mu\)F capacitor: 5 + 15 = 20 \(\mu\)F"))

q(12, "Alternating Current",
  p(r"An ac source is connected in the given circuit. The value of \(\phi\) will be :",
    img(12, 5, (470, 1100, 730, 1265), "a series circuit of an inductor of (1/pi) henry and a 100 ohm resistor connected to an ac source V = 220 sin(100 pi t + phi) volt")),
  opts(r"60°".replace(r"°", "°"), "90°", "30°", "45°"),
  ["D"],
  p(r"\(\tan\phi = \frac{X_L}{R}\)",
    r"\(X_L = \omega L = 100\pi \times \frac{1}{\pi} = 100\ \Omega\), \(R = 100\ \Omega\)",
    r"\(\tan\phi = \frac{100}{100} = 1\), \(\phi = \tan^{-1}(1) = 45^\circ\)"))

at(6)

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The given circuit is equivalent to :",
    img(13, 6, (170, 605, 530, 690), "inputs A and B each pass through a NOT gate and then into a NOR gate with output Y")),
  opts(img(13, 6, (200, 690, 470, 780), "a NOR gate with inputs A and B and output Y"),
       img(13, 6, (200, 780, 470, 865), "a NAND gate with inputs A and B and output Y"),
       img(13, 6, (200, 865, 470, 945), "an OR gate with inputs A and B and output Y"),
       img(13, 6, (212, 950, 470, 1030), "an AND gate with inputs A and B and output Y")),
  ["D"],
  p(r"\(Y = \overline{\bar{A} + \bar{B}} = \bar{\bar{A}} \cdot \bar{\bar{B}} = A \cdot B\)",
    "This is the AND gate, Y = A·B. Truth table: (A, B, Y) = (0, 0, 0), (0, 1, 0), (1, 1, 1), (1, 0, 0)."))

at(7)

q(14, "Work, Energy and Power",
  p(r"A particle moves with a velocity \((5\hat{i} - 3\hat{j} + 6\hat{k})\,\mathrm{ms^{-1}}\) horizontally under the action of constant force \((10\hat{i} + 10\hat{j} + 20\hat{k})\) N. The instantaneous power supplied to the particle is :"),
  opts("200 W", "Zero", "100 W", "140 W"),
  ["D"],
  p(r"\(\vec{V} = (5\hat{i} - 3\hat{j} + 6\hat{k})\) m/s, \(\vec{F} = (10\hat{i} + 10\hat{j} + 20\hat{k})\) N",
    r"Power = Force \(\times\) Velocity, \(P = \vec{F}\cdot\vec{V}\)",
    r"\(P = 50 - 30 + 120 = 140\) W"))

q(15, "Current Electricity",
  p(r"A certain wire A has resistance 81 \(\Omega\). The resistance of another wire B of same material and equal length but of diameter thrice the diameter of A will be :"),
  opts(r"81 \(\Omega\)", r"9 \(\Omega\)", r"729 \(\Omega\)", r"243 \(\Omega\)"),
  ["B"],
  p(r"\(R = 81\ \Omega\), \(R = \frac{\rho L}{A}\), so \(R \propto \frac{1}{A}\)",
    r"d' = 3d, so area is 9 times (\(A \propto d^2\)), \(R \propto \frac{1}{9}\)",
    r"\(R' = \frac{81}{9} = 9\ \Omega\)"))

q(16, "Electromagnetic Waves",
  p(r"\(\epsilon_0\) and \(\mu_0\) are the electric permittivity and magnetic permeability of free space respectively. If the corresponding quantities of a medium are \(2\epsilon_0\) and \(1.5\mu_0\) respectively, the refractive index of the medium will nearly be :"),
  opts(r"\(\sqrt{2}\)", r"\(\sqrt{3}\)", "3", "2"),
  ["B"],
  p(r"\(\mu = \frac{C}{V}\), C = velocity of light in vacuum, V = velocity of light in medium",
    r"\(\mu = \frac{1/\sqrt{\mu_0\epsilon_0}}{1/\sqrt{(1.5\mu_0)(2\epsilon_0)}} = \frac{1}{\sqrt{\mu_0\epsilon_0}} \times \sqrt{3}\sqrt{\mu_0\epsilon_0}\)",
    r"\(\mu = \sqrt{3}\)"))

at(8)

q(17, "Mechanical Properties of Solids",
  p(r"The amount of elastic potential energy per unit volume (in SI unit) of a steel wire of length 100 cm to stretch it by 1 mm is (if Young's modulus of the wire = \(2.0 \times 10^{11}\ \mathrm{Nm^{-2}}\))"),
  opts(r"\(10^{11}\)", r"\(10^{17}\)", r"\(10^{7}\)", r"\(10^{5}\)"),
  ["D"],
  p(r"\(\frac{\text{EPE}}{\text{Volume}} = \frac{1}{2}(\text{stress}) \times (\text{strain}) = \frac{1}{2}(Y)\left(\frac{\text{Change in length}}{\text{Original length}}\right)^2 = \frac{1}{2}(Y)\left(\frac{\Delta L}{L}\right)^2\)",
    r"\(= \frac{1}{2}(2 \times 10^{11})\left(\frac{1\,\mathrm{mm}}{100\,\mathrm{cm}}\right)^2 = \frac{1}{2}(2 \times 10^{11})\left(\frac{1 \times 10^{-3}}{100 \times 10^{-2}}\right)^2\)",
    r"\(= 10^{11} \times 10^{-6} = 10^5\)"))

q(18, "Waves",
  p(r"The 4<sup>th</sup> overtone of a closed organ pipe is same as that of 3<sup>rd</sup> overtone of an open pipe. The ratio of the length of the closed pipe to the length of the open pipe is :"),
  opts("8 : 9", "9 : 7", "9 : 8", "7 : 9"),
  ["C"],
  p(r"Closed pipe: \(n = (2n + 1)V_0\), \(V_0 = \frac{V}{4L}\)",
    r"\(= (2 \times 4 + 1)\frac{V}{4L} = \frac{9V}{4L_C}\) ...(1)",
    r"Open pipe: \(n = (n + 1)V_0\), \(V_0 = \frac{V}{2L}\)",
    r"\(= (3 + 1)\frac{V}{2L} = \frac{4V}{2L_0} = \frac{2V}{L_0}\) ...(2)",
    r"Equating (1) and (2): \(\frac{9V}{4L_C} = \frac{2V}{L_0}\)",
    r"\(\frac{L_C}{L_0} = \frac{9V}{4 \times 2V} = \frac{9}{8}\)"))

q(19, "Moving Charges and Magnetism",
  p(r"A long straight wire of length 2m and mass 250 g is suspended horizontally in a uniform horizontal magnetic field of 0.7 T. The amount of current flowing through the wire will be (g = 9.8 ms<sup>−2</sup>) :".replace(r"−", "−")),
  opts("2.45 A", "2.25 A", "2.75 A", "1.75 A"),
  ["D"],
  p(r"For suspension, the magnetic force balances the weight: \(mg = i\ell B\)",
    r"m = 250 g = \(250 \times 10^{-3}\) kg, g = 9.8 m/s<sup>2</sup>, \(\ell\) = 2 m, B = 0.7 T",
    r"\(250 \times 10^{-3} \times 9.8 = I \times 2 \times 0.7\)",
    r"\(i = \frac{250 \times 10^{-3} \times 9.8}{2 \times 0.7} = 1.75\) A"))

at(9)

q(20, "Electric Charges and Fields",
  p("According to Gauss law of electrostatics, electric flux through a closed surface depends on :"),
  opts("the area of the surface", "the quantity of charges enclosed by the surface", "the shape of the surface", "the volume enclosed by the surface"),
  ["B"],
  p(r"According to Gauss law, electric flux \(\phi = \frac{q_{inside}}{\epsilon_0}\)",
    "So it depends on the quantity of charges enclosed by the surface."))

q(21, "Motion in a Plane",
  p(r"A ball is projected from point A with velocity 20 ms<sup>−1</sup> at an angle 60° to the horizontal direction. At the highest point B of the path (as shown in figure), the velocity v ms<sup>−1</sup> of the ball will be :".replace(r"−", "−").replace(r"°", "°"),
    img(21, 9, (440, 920, 730, 1055), "a ball projected from A at 60 degrees to the horizontal with speed 20 m/s, following a parabola through its highest point B (velocity v horizontal) to the ground at C")),
  opts("20", r"\(10\sqrt{3}\)", "Zero", "10"),
  ["D"],
  p(r"At the highest point only the horizontal component remains: \(v = u\cos\theta\)",
    r"\(= 20\cos 60^\circ = 20 \times \frac{1}{2} = 10\) m/s"))

q(22, "Motion in a Plane",
  p("Which of the following statement is not true ?"),
  opts("Coefficient of viscosity is a scalar quantity", "Surface tension is a scalar quantity", "Pressure is a vector quantity", "Relative density is a scalar quantity"),
  ["C"],
  p("Pressure is a scalar quantity"))

at(10)

q(23, "Moving Charges and Magnetism",
  p("A uniform electric field and a uniform magnetic field are acting along the same direction in a certain region. If an electron is projected in the region such that its velocity is pointed along the direction of fields, then the electron :"),
  opts("will turn towards right of direction of motion", "will turn towards left of direction of motion", "speed will decrease", "speed will increase"),
  ["C"],
  p(r"The magnetic force is zero as velocity is parallel to \(\vec{B}\). The electric force acts in the direction opposite to \(\vec{E}\) (the charge is negative), so the electron is retarded and its speed will decrease."))

q(24, "Ray Optics and Optical Instruments",
  p("A horizontal ray of light in incident on the right angled prism with prism angle 6°. If the refractive index of the material of the prism is 1.5, then the angle of emergence will be :",
    img(24, 10, (520, 730, 670, 895), "a right-angled prism with prism angle 6 degrees at the top, refractive index 1.5, with a horizontal ray entering the vertical face along the normal and bending towards the base on emerging")),
  opts("9°", "10°", "4°", "6°"),
  ["A"],
  p(r"\(\delta = (\mu - 1)A = (1.5 - 1) \times 6 = 3^\circ\)",
    r"\(\delta = i + e - A\), with i = 0 and A = 6°".replace(r"°", "°"),
    r"\(3 = 0 + e - 6 \Rightarrow e = 9^\circ\)"))

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A p-type extrinsic semiconductor is obtained when Germanium is doped with :"),
  opts("Antimony", "Phosphorous", "Arsenic", "Boron"),
  ["D"],
  p("Boron has 3 valence electrons. For p-type, Boron should be used as dopant."))

at(11)

q(26, "Ray Optics and Optical Instruments",
  p("Which set of colours will come out in air for a situation shown in figure ?",
    img(26, 11, (165, 165, 345, 310), "white light inside glass incident on the glass-air surface, with the green ray emerging along the surface into air")),
  opts("Yellow, Orange and Red", "All", "Orange, Red and Violet", "Blue, Green and Yellow"),
  ["A"],
  p(r"\(\mu \propto \frac{1}{\lambda}\), so \(\mu_R \lt \mu_O \lt \mu_Y \lt \mu_G\)",
    r"\(\mu \sin i = 1 \sin\gamma\), so \(\mu \propto \sin\gamma\)",
    r"\(\gamma_R \lt \gamma_O \lt \gamma_Y \lt \gamma_G = 90^\circ\)",
    "R, O, Y will escape"))

q(27, "Alternating Current",
  p(r"If \(Z_1\) and \(Z_2\) are the impedances of the given circuits (a) and (b) as shown in figures, then choose the correct option :",
    img(27, 11, (350, 960, 850, 1150), "figure (a): a 5 mH inductor and 10 ohm resistor in series with a 6 V battery and key K; figure (b): a (10^3/pi) microfarad capacitor and 10 ohm resistor in series with a 220 V, 50 Hz ac source")),
  opts(r"\(Z_1 \lt Z_2\)", r"\(Z_1 + Z_2 = 20\ \Omega\)", r"\(Z_1 = Z_2\)", r"\(Z_1 > Z_2\)"),
  ["A"],
  p(r"\(Z_1\): for DC, inductor will have zero reactance, so \(Z_1 = \sqrt{R^2 + X_L^2} = \sqrt{R^2} = R = 10\ \Omega\)",
    r"\(Z_2\): \(X_C = \frac{1}{\omega C} = \frac{1}{2\pi f C} = \frac{1}{2\pi \times 50 \times \frac{10^3}{\pi} \times 10^{-6}} = 10\ \Omega\)",
    r"\(Z_2 = \sqrt{R^2 + X_C^2} = \sqrt{10^2 + 10^2} = 10\sqrt{2}\ \Omega\)",
    r"\(\Rightarrow Z_2 > Z_1\)"))

at(12)

q(28, "Atoms",
  p("The wavelength of Lyman series of hydrogen atom appears in :"),
  opts("visible region", "far infrared region", "ultraviolet region", "infrared region"),
  ["C"],
  p("Lyman series falls in uv region."))

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(29, 12, (170, 580, 450, 900), "circuit symbol of a transistor with terminals B (base), C (collector) and E (emitter); the emitter arrow points outwards"),
    "The above figure shows the circuit symbol of a transistor. Select the correct statements given below:",
    "(A) The transistor has two segements of p-type semiconductor separated by a segment of n-type semiconductor.",
    "(B) The emitter is of moderate size and heavily doped.",
    "(C) The central segment is thin and lightly doped.",
    "(D) The emitter base junction is reverse biased in common emitter amplifier circuit."),
  opts("(C) and (D)", "(A) and (D)", "(A) and (B)", "(B) and (C)"),
  ["D"],
  p("Statement B and C are correct."))

q(30, "Dual Nature of Radiation and Matter",
  p("The de Broglie wavelength associated with an electron, accelerated by a potential difference of 81 V is given by :"),
  opts("13.6 nm", "136 nm", "1.36 nm", "0.136 nm"),
  ["D"],
  p(r"\(\frac{h}{\lambda} = \sqrt{2m(qV)}\)",
    r"\(\frac{6.6 \times 10^{-34}}{\lambda} = \sqrt{2 \times 9 \times 10^{-31} \times 1.6 \times 10^{-19} \times 81}\)",
    r"\(\lambda = 0.136\) nm"))

at(13)

q(31, "Alternating Current",
  p("The maximum power is dissipated for an ac in a/an."),
  opts("resistive circuit", "LC circuit", "inductive circuit", "capacitive circuit"),
  ["A"],
  p(r"\(P_{avg} = V_{rms}I_{rms}\cos\theta\)",
    r"(i) Pure resistive: \(\theta = 0\), \(P_{avg} = V_{rms}I_{rms}\) (maximum)",
    r"(ii) LC circuit: \(\theta = 90^\circ\), \(P_{avg} = 0\)",
    r"(iii) Pure inductive: \(\theta = 90^\circ\), \(P_{avg} = 0\)",
    r"(iv) Capacitive circuit: \(\theta = 90^\circ\), \(P_{avg} = 0\)"))

q(32, "Dual Nature of Radiation and Matter",
  p("The maximum kinetic energy of the emitted photoelectrons in photoelectric effect is independent of :"),
  opts("work function of material", "intensity of incident radiation", "frequency of incident radiation", "wavelength of incident radiation"),
  ["B"],
  p(r"\(E_P = \theta_0 + KE_{max}\), so \(E_P - \theta_0 = KE_{max}\)",
    r"\(h\nu - \theta_0 = KE_{max}\) depends on \(\theta_0\), \(\nu\)",
    r"\(\frac{hc}{\lambda} - \theta_0 = KE_{max}\) depends on \(\lambda\)",
    r"Intensity \(\propto\) no. of electrons emitted \(\propto\) photocurrent"))

at(14)

q(33, "System of Particles and Rotational Motion",
  p(r"Two particles A and B initially at rest, move towards each other under mutual force of attraction. At an instance when the speed of A is \(v\) and speed of B is \(3v\), the speed of centre of mass is :"),
  opts(r"\(2v\)", "Zero", r"\(v\)", r"\(4v\)"),
  ["B"],
  p(r"\(F_{net} = 0 \Rightarrow a_{com} = 0\)",
    r"\(V_{com}\) (initial) = \(V_{com}\) (final)",
    r"Rest \(\to 0 = V_{com}\) (final)"))

q(34, "Electric Charges and Fields",
  p(r"A charge Q \(\mu\)C is placed at the centre of a cube. The flux coming out from any one of its faces will be (in SI unit):"),
  opts(r"\(\frac{Q}{\epsilon_0} \times 10^{-6}\)", r"\(\frac{2Q}{3\epsilon_0} \times 10^{-3}\)", r"\(\frac{Q}{6\epsilon_0} \times 10^{-3}\)", r"\(\frac{Q}{6\epsilon_0} \times 10^{-6}\)"),
  ["D"],
  p(r"\(\phi_{close} = \frac{q_{enclosed}}{\epsilon_0}\)",
    r"\(\phi_{6\ faces} = \frac{Q \times 10^{-6}\ \mathrm{C}}{\epsilon_0}\)",
    r"\(\phi_{1\ face} = \frac{Q \times 10^{-6}}{6\epsilon_0}\)"))

q(35, "Mechanical Properties of Fluids",
  p("The viscous drag acting on a metal sphere of diameter 1mm, falling through a fluid of viscosity 0.8 Pa s with a velocity of 2ms<sup>−1</sup> is equal to :".replace(r"−", "−")),
  opts("15 × 10<sup>−3</sup> N", "30 × 10<sup>−3</sup> N", "1.5 × 10<sup>−3</sup> N", "20 × 10<sup>−3</sup> N"),
  ["A"],
  p(r"\(F = 6\pi\eta rv\)",
    r"\(F = 6 \times 3.14 \times 0.8 \times \left(\frac{1}{2} \times 10^{-3}\right) \times 2 = 4.8 \times 3.14 \times 10^{-3}\)",
    r"\(F = 15 \times 10^{-3}\) N"))

at(15)

q(36, "Gravitation",
  p("If R is the radius of the earth and g is the acceleration due to gravity on the surface. Then the mean density of the earth will be :"),
  opts(r"\(\frac{\pi RG}{12g}\)", r"\(\frac{3\pi R}{4gG}\)", r"\(\frac{3g}{4\pi RG}\)", r"\(\frac{4\pi G}{3gR}\)"),
  ["C"],
  p(r"\(S = \frac{M}{\frac{4}{3}\pi R^3}\), so \(M = S \times \frac{4}{3}\pi R^3\)",
    r"\(g = \frac{GM}{R^2} = \frac{G \times S \times \frac{4}{3}\pi R^3}{R^2}\)",
    r"\(S = \frac{3g}{4\pi RG}\)"))

q(37, "Current Electricity",
  p(r"A copper wire of radius 1 mm contains \(10^{22}\) free electrons per cubic metre. The drift velocity for free electrons when 10 A current flows through the wire will be (Given, charge on electron = \(1.6 \times 10^{-19}\) C)"),
  opts(r"\(\frac{6.25 \times 10^4}{\pi}\ \mathrm{ms^{-1}}\)", r"\(\frac{6.25}{\pi} \times 10^3\ \mathrm{ms^{-1}}\)", r"\(\frac{6.25}{\pi}\ \mathrm{ms^{-1}}\)", r"\(\frac{6.25 \times 10^5}{\pi}\ \mathrm{ms^{-1}}\)"),
  ["B"],
  p(r"\(i = \eta eAV_d\)",
    r"\(10 = 10^{22} \times 1.6 \times 10^{-19} \times \pi \times (1 \times 10^{-3})^2 \times V_d\)",
    r"\(10 = 1.6\pi \times 10^{-3} \times V_d\)",
    r"\(V_d = \frac{10}{1.6\pi} \times 10^3 = \frac{100}{16\pi} \times 10^3 = \frac{6.25}{\pi} \times 10^3\) m/s"))

at(16)

q(38, "Ray Optics and Optical Instruments",
  p("An object is mounted on a wall. Its image of equal size is to be obtained on a parallel wall with the help of a convex lens placed between these walls. The lens is kept at distance <i>x</i> in front of the second wall. The required focal length of the lens will be :"),
  opts(r"less than \(\frac{x}{4}\)", r"more than \(\frac{x}{4}\) but less than \(\frac{x}{2}\)", r"\(\frac{x}{2}\)", r"\(\frac{x}{4}\)"),
  ["C"],
  p("For an image of equal size the object and the image are each at 2f from the lens.",
    r"\(x = 2f\), so \(f = \frac{x}{2}\)"))

q(39, "Electric Charges and Fields",
  p("If a conducting sphere of radius R is charged. Then the electric field at a distance r (r > R) from the centre of the sphere would be , (V = potential on the surface of the sphere )"),
  opts(r"\(\frac{rV}{R^2}\)", r"\(\frac{R^2V}{r^3}\)", r"\(\frac{RV}{r^2}\)", r"\(\frac{V}{r}\)"),
  ["C"],
  p(r"\(E_P = \frac{KQ}{r^2}\), \(V_S = V = \frac{KQ}{R}\)",
    r"\(E_P = \frac{VR}{r^2}\)"))

at(17)

q(40, "Laws of Motion",
  p(r"A block of mass 2 kg is placed on a inclined rough surface AC (as shown in figure) of coefficient of friction \(\mu\). If g = 10ms<sup>−2</sup>, the net force (in N) on the block will be :".replace(r"−", "−"),
    img(40, 17, (170, 620, 480, 830), "a block on an inclined rough surface AC of coefficient of friction 1/root 3, the incline making 30 degrees with the horizontal base AB")),
  opts(r"\(10\sqrt{3}\)", "Zero", "10", "20"),
  ["B"],
  p("Angle of repose: " + r"\(\tan\theta_R = \mu_s = \frac{1}{\sqrt{3}}\), so \(\theta_R = 30^\circ\)",
    r"The incline angle equals the angle of repose, so the block does not move: \(F_{net} = 0\)"))

at(18)

q(41, "Kinetic Theory",
  p(r"A container of volume 200 cm<sup>3</sup> contains 0.2 mole of hydrogen gas and 0.3 mole of argon gas. The pressure of the system at temperature 200 K (R =8.3 JK<sup>−1</sup>mol<sup>−1</sup>) will be :".replace(r"−", "−")),
  opts(r"\(6.15 \times 10^5\) Pa", r"\(6.15 \times 10^4\) Pa", r"\(4.15 \times 10^5\) Pa", r"\(4.15 \times 10^6\) Pa"),
  ["D"],
  p("According to Dalton's partial pressure law, the total pressure in a container due to immiscible gases is equal to the sum of partial pressure of individual gases. So,",
    r"\(P_{Total} = P_{Ar} + P_{H_2}\)",
    r"\(P_{Ar} = \frac{nRT}{V} = \frac{(0.3) \times 8.3 \times 200}{200 \times 10^{-6}} = 8.3 \times 0.3 \times 10^6\) Pa",
    r"\(P_{H_2} = \frac{n_2RT}{V} = \frac{(0.2) \times 8.3 \times 200}{200 \times 10^{-6}} = 8.3 \times 0.2 \times 10^6\) Pa",
    r"\(P_{Total} = 8.3 \times 10^6(0.3 + 0.2) = 4.15 \times 10^6\) Pa"))

q(42, "Electromagnetic Waves",
  p(r"To produce an instantaneous displacement current of 2 mA in the space between the parallel plates of a capacitor of capacitance 4 \(\mu\)F, the rate of change of applied variable potential difference \(\left(\frac{dV}{dt}\right)\) must be:"),
  opts("800 V/s", "500 V/s", "200 V/s", "400 V/s"),
  ["B"],
  p(r"Q = CV, \(\frac{dQ}{dt} = C\frac{dV}{dt} \Rightarrow i = C\frac{dV}{dt}\)",
    r"\(2\ \mathrm{mA} = (4\ \mu\mathrm{F})\frac{dV}{dt}\)",
    r"\(\frac{dV}{dt} = \frac{2 \times 10^{-3}}{4 \times 10^{-6}} = \frac{1000}{2} = 500\) V/s"))

q(43, "Electromagnetic Induction",
  p(r"An emf is generate by an ac generator having 100 turn coil, of loop area 1 m<sup>2</sup>. The coil rotates at a speed of one revolution per second and placed in a uniform magnetic field of 0.05 T perpendicular to the axis of rotation of the coil. The maximum value of emf is :"),
  opts("3.14 V", "31.4 V", "62.8 V", "6.28 V"),
  ["B"],
  p(r"Maximum induced emf = NAB\(\omega\)",
    r"Given N = 100, A = 1 m<sup>2</sup>, B = 0.05 T, \(\omega\) = 1 rev/sec = \(2\pi\) rad/sec",
    r"\(\varepsilon_{max} = 100 \times 1 \times 0.05 \times 2\pi = 10\pi = 31.4\) V"))

at(19)

q(44, "Alternating Current",
  p("For very high frequencies, the effective impedance of the circuit (shown in the figure) will be :",
    img(44, 19, (170, 215, 540, 430), "an ac source connected to a network of a 1 ohm resistor, a 1 microfarad capacitor, a 1 mH inductor, a 2 microfarad capacitor, a 2 mH inductor, a 3 ohm resistor and a 2 ohm resistor")),
  opts(r"4 \(\Omega\)", r"6 \(\Omega\)", r"1 \(\Omega\)", r"3 \(\Omega\)"),
  ["D"],
  p(r"Inductive reactance \(X_L = 2\pi fL\); capacitive reactance \(X_C = \frac{1}{2\pi fC}\)",
    "So, at large frequencies inductor acts as open circuit while capacitor acts as short circuit. The circuit then reduces to the 1 Ω and 2 Ω resistors in series with the source.",
    r"\(\therefore\) Effective impedance = 1 \(\Omega\) + 2 \(\Omega\) = 3 \(\Omega\)"))

q(45, "System of Particles and Rotational Motion",
  p("A constant torque of 100 N-m turns a wheel of moment of inertia 300 kgm<sup>2</sup> about an axis passing through its centre. Starting from rest, its angular velocity after 3 s is :"),
  opts("1 rad /s", "5 rad / s", "10 rad /s", "15 rad /s"),
  ["A"],
  p(r"\(\tau = 100\) N-m, I = 300 kg m<sup>2</sup>",
    r"\(\tau = I\alpha \Rightarrow \alpha = \frac{\tau}{I} = \frac{100}{300} = \frac{1}{3}\ \mathrm{rad/s^2}\)",
    r"Starting from rest, so initial angular velocity \(\omega_0 = 0\)",
    r"After 3 sec: \(\omega = \omega_0 + \alpha t = 0 + \frac{1}{3} \times 3 = 1\) rad/sec"))

at(20)

q(46, "Current Electricity",
  p(r"The emf of a cell having internal resistance 1\(\Omega\) is balanced against a length of 330 cm on a potentiometer wire. When an external resistance of 2\(\Omega\) is connected across the cell, the balancing length will be:"),
  opts("220 cm", "330 cm", "116 cm", "332 cm"),
  ["A"],
  p(r"\(V_{AB} = \varepsilon = x\ell_1\) ...(1)",
    r"\(i = \frac{\varepsilon}{R + r} = \frac{\varepsilon}{2 + 1} = \frac{\varepsilon}{3}\)",
    r"\(V_{AC} = iR = \left(\frac{\varepsilon}{3}\right) \times 2 = \frac{2\varepsilon}{3}\)",
    r"\(V_{AC} = x\ell_2\), so \(\frac{2\varepsilon}{3} = x\ell_2\) ...(2)",
    r"Dividing (1) by (2): \(\frac{\varepsilon}{2\varepsilon/3} = \frac{\ell_1}{\ell_2}\)",
    r"\(\ell_2 = \frac{2\ell_1}{3} = \frac{2 \times 330}{3} = 220\) cm"))

q(47, "Laws of Motion",
  p(r"A 1 kg object strikes a wall with velocity 1 ms<sup>−1</sup> at an angle of 60° with the wall and reflects at the same angle. If it remains in contact with wall for 0.1 s, then the force exerted on the wall is :".replace(r"−", "−").replace(r"°", "°")),
  opts(r"\(30\sqrt{3}\) N", "Zero", r"\(10\sqrt{3}\) N", r"\(20\sqrt{3}\) N"),
  ["C"],
  p(r"Take y along the wall and x normal to it. Components of the velocity: along the wall \(1 \cos 60^\circ = \frac{1}{2}\) m/s, normal to the wall \(\frac{\sqrt{3}}{2}\) m/s.",
    r"Change in momentum in y-direction: \(\Delta P_y = \left(1 \times \frac{1}{2}\right) - \left(1 \times \frac{1}{2}\right) = 0\), so there is no force in y-direction.",
    r"Change in momentum in x-direction: \(\Delta P_x = -1 \times \frac{\sqrt{3}}{2} - \frac{\sqrt{3}}{2} = -\sqrt{3}\) m/s",
    r"Force, \(|F| = \frac{|\Delta P|}{\Delta t} = \frac{\sqrt{3}}{0.1} = 10\sqrt{3}\) N"))

at(21)

q(48, "Atoms",
  p(r"The angular momentum of an electron moving in an orbit of hydrogen atom is \(1.5\left(\frac{h}{\pi}\right)\). The energy in the same orbit is nearly :"),
  opts("−1.5 eV", "−1.6 eV", "−1.3 eV", "−1.4 eV"),
  ["A"],
  p(r"Angular momentum, \(L = \frac{nh}{2\pi}\)",
    r"\(1.5\left(\frac{h}{\pi}\right) = \frac{nh}{2\pi} \Rightarrow n = 3\)",
    r"\(E = \frac{-13.6}{n^2} = -13.6 \times \frac{1}{(3)^2} = -1.5\) eV"))

q(49, "Motion in a Plane",
  p(r"A particle is executing uniform circular motion with velocity \(\vec{v}\) and acceleration \(\vec{a}\). Which of the following is true ?"),
  opts(r"\(\vec{v}\) is a constant; \(\vec{a}\) is not a constant", r"\(\vec{v}\) is not a constant; \(\vec{a}\) is not a constant", r"\(\vec{v}\) is a constant; \(\vec{a}\) is a constant", r"\(\vec{v}\) is not a constant; \(\vec{a}\) is a constant"),
  ["B"],
  p(r"In a uniform circular motion speed of the particle remains constant while direction of velocity and acceleration changes at every instant. So, \(\vec{v}\) and \(\vec{a}\) are not constant."))

at(22)

q(50, "Oscillations",
  p(r"A simple pendulum oscillating in air has a period of \(\sqrt{3}\) s. If it is completely immersed in non-viscous liquid, having density \(\left(\frac{1}{4}\right)^{th}\) of the material of the bob, the new period will be :"),
  opts(r"\(2\sqrt{3}\) s", r"\(\frac{2}{\sqrt{3}}\) s", "2 s", r"\(\frac{\sqrt{3}}{2}\) s"),
  ["C"],
  p(r"In air \(g_{eff} = g\), \(\therefore T = 2\pi\sqrt{\frac{\ell}{g}} = \sqrt{3}\) ...(1)",
    r"In non viscous liquid: \(\sigma Vg_{eff} = \sigma Vg - \rho_LVg\)",
    r"\(g_{eff} = \left(1 - \frac{\rho}{\sigma}\right)g = \left(1 - \frac{1}{4}\right)g = \frac{3g}{4}\)",
    r"\(T' = 2\pi\sqrt{\frac{4\ell}{3g}} = \frac{2}{\sqrt{3}}\left(2\pi\sqrt{\frac{\ell}{g}}\right)\)",
    r"From (1): \(T' = \frac{2}{\sqrt{3}} \times \sqrt{3} = 2\) s"))

paper.save()
