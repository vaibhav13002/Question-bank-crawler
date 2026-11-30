"""31 Jan 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Mechanical Properties of Fluids",
  p(r"If 1000 droplets of water of surface tension 0.07 N/m, having same radius 1 mm each, combine to from a single drop. In the process the released surface energy is : (Take \(\pi = \frac{22}{7}\))"),
  opts(r"\(8.8 \times 10^{-5}\) J", r"\(7.92 \times 10^{-4}\) J", r"\(7.92 \times 10^{-6}\) J", r"\(9.68 \times 10^{-4}\) J"),
  ["B"],
  p("1000 drops combine to form a single drop of radius R.",
    "Using volume conservation",
    r"\(1000 \times \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3\)",
    r"\(R = 10r\)",
    r"\(R = 10 \times 1\ \mathrm{mm} = 10\ \mathrm{mm}\)",
    r"as surface energy \(U = S(4\pi r^2)\), where S is surface tension and r is radius",
    r"\(U_1 = 0.07\,(4\pi \times (1 \times 10^{-3})^2) \times 1000\)  \(U_2 = 0.07\,(4\pi\,(10 \times 10^{-3})^2)\)",
    r"\(U_1 - U_2 = 0.07 \times 4\pi\,[\,10^{-6} \times 10^3 - 10^{-4}\,]\)",
    r"\(0.07 \times 4\pi\,[10^{-3} - 10^{-4}] = 0.01 \times 4 \times \frac{22}{7} \times 10^{-3}\left[1 - \frac{1}{10}\right]\)",
    r"\(= 0.01 \times 4 \times 22 \times 10^{-3} \times \frac{9}{10} = 792 \times 10^{-6}\ \mathrm{J} = 7.92 \times 10^{-4}\) J"))

q(2, "Gravitation",
  p(r"At a certain depth &quot;d&quot; below surface of earth, value of acceleration due to gravity becomes four times that of its value at a height 3R above earth surface. Where R is Radius of earth (Take R = 6400 km). The depth d is equal to"),
  opts("4800 km", "640 km", "2560 km", "5260 km"),
  ["A"],
  p(r"\(g_d = 4\,g_{3R}\)",
    r"\(g\left(1 - \frac{d}{R}\right) = 4 \times \frac{GM_e}{(R + 3R)^2}\)",
    r"\(g\left(1 - \frac{d}{R}\right) = \frac{GM_e}{4R^2}\)  \(\because\ \frac{GM_e}{R^2} = g\)",
    r"\(1 - \frac{d}{R} = \frac{1}{4}\)",
    r"\(d = \frac{3R}{4} = 4800\) km"))

q(3, "Magnetism and Matter",
  p(r"A rod with circular cross-section area 2 cm<sup>2</sup> and length 40 cm is wound uniformly with 400 turns of an insulated wire. If a current of 0.4 A flows in the wire windings, the total magnetic flux produced inside windings is \(4\pi \times 10^{-6}\) Wb. The relative permeability of the rod is",
    r"(Given: Permeability of vacuum \(\mu_o = 4\pi \times 10^{-7}\ \mathrm{NA^{-2}}\))"),
  opts("125", "12.5", r"\(\frac{5}{16}\)", r"\(\frac{32}{5}\)"),
  ["A"],
  p(r"\(\phi = BA\cos 0^\circ\)",
    r"\(\phi = \mu_r \mu_0\, n\, i\, A\)",
    r"\(4\pi \times 10^{-6} = \mu_r \times 4\pi \times 10^{-7} \times \frac{400}{40 \times 10^{-2}} \times 0.4 \times 2 \times 10^{-4} \times 1\)",
    r"\(\mu_r = 125\)"))

at(3)

q(4, "Wave Optics",
  p(r"Two polaroide A and B are placed in such a way that the pass-axis of polaroids are perpendicular to each other. Now, another polaroid C is placed between A and B bisecting angle between them. If intensity of unpolarized light is \(I_o\) then intensity of transmitted light after passing through polaroid B will be:"),
  opts(r"\(\frac{I_0}{8}\)", "Zero", r"\(\frac{I_0}{2}\)", r"\(\frac{I_0}{4}\)"),
  ["A"],
  p(img(4, 3, (200, 445, 540, 700), "polaroids A, C and B in a row; the pass-axis of A is vertical, that of C is at 45 degrees to it and that of B is horizontal"),
    r"\(I = I_0\cos^2\theta\)",
    r"\(I_A = I_0/2\)",
    r"\(I_C = I_A\cos^2 45^\circ = I_0/4\)",
    r"\(I_B = I_C\cos^2 45^\circ = I_0/8\)"))

q(5, "Dual Nature of Radiation and Matter",
  p("Given below are two statements: One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> The beam of electrons show wave nature and exhibit interference and diffraction.",
    "<strong>Reason R</strong> : Davisson Germer Experimentally verified the wave nature of electrons.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("A is correct but R is not correct",
       "Both A and R are correct but R is Not the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A",
       "A is not correct but R is correct"),
  ["C"],
  p("interference and diffraction show wave nature and wave nature Experimentally verified by Davisson Germer"))

q(6, "Laws of Motion",
  p(r"100 balls each of mass m moving with speed v simultaneously strike a wall normally and reflected back with same speed, in time t s. The total force exerted by the balls on the wall is"),
  opts(r"\(\frac{100\,mv}{t}\)", r"\(200\,mvt\)", r"\(\frac{200\,mv}{t}\)", r"\(\frac{mv}{100\,t}\)"),
  ["C"],
  p(r"For each ball \(F = \frac{\Delta P}{\Delta t}\)",
    r"\(F = \frac{mv - (-mv)}{t} = \frac{2mv}{t}\)",
    r"For 100 balls \(F_{net} = 100 \times \frac{2mv}{t} = \frac{200\,mv}{t}\)"))

at(4)

q(7, "Thermodynamics",
  p("The pressure of a gas changes linearly with volume from A to B as shown in figure. If no heat is supplied to or extracted from the gas then change in the internal energy of the gas will be",
    img(7, 4, (400, 168, 790, 420), "P-V graph, P in kPa against V in cc: a straight line from A (V = 200 cc, P = 20 kPa) to B (V = 50 cc, P = 50 kPa), arrow pointing from A towards B")),
  opts("4.5 J", "-4.5 J", "zero", "6 J"),
  ["A"],
  p(r"\(\Delta Q = 0\)",
    r"\(\Delta Q = \Delta U + W\)",
    r"\(\Delta U = -W\)",
    "volume decreases hence work done by system will be negative",
    r"\(W\) = Area under P - V curve",
    r"\(W = -\left(\frac{1}{2} \times (10 + 50) \times 150\right) \times 10^{3} \times 10^{-6} = -4.5\) J",
    r"\(\Delta U = 4.5\) J"))

q(8, "Kinetic Theory",
  p(r"The correct relation between \(\gamma = \frac{c_p}{c_v}\) and temperature T is :"),
  opts(r"\(\gamma \propto T^{0}\)", r"\(\gamma \propto \frac{1}{T}\)", r"\(\gamma \propto T\)", r"\(\gamma \propto \frac{1}{\sqrt{T}}\)"),
  ["A"],
  p(r"\(\gamma\) is dimensionless quantity it is ratio are specific heats hence it will not depend on temperature",
    r"\(\gamma\) for given gas remains constant"))

q(9, "Nuclei",
  p("A free neutron decays into a proton but a free proton does not decay into neutron. This is because"),
  opts("neutron is an uncharged particle", "neutron has larger rest mass than proton",
       "neutron is a composite particle made of a proton and an electron", "proton is a charged particle"),
  ["B"],
  p(r"In itself decay mass decreases, for mass increase decay energy required \(E = (\Delta m)\,C^2\)",
    "neutron has larger rest mass than proton"))

q(10, "Current Electricity",
  p(r"The drift velocity of electrons for a conductor connected in an electrical circuit is \(V_d\). The conductor in now replaced by another conductor with same material and same length but double the area of cross section. The applied voltage remains same. The new drift velocity of electrons will be"),
  opts(r"\(\frac{V_d}{4}\)", r"\(\frac{V_d}{2}\)", r"\(2V_d\)", r"\(V_d\)"),
  ["D"],
  p(r"\(V_d = -\frac{eE\tau}{m} = -\frac{eV\tau}{ml}\)",
    "drift velocity of electron not depends on area."))

at(5)

q(11, "Electrostatic Potential and Capacitance",
  p("Which of the following correctly represents the variation of electric potential (V) of a charged spherical conductor of radius (R) with radial distance (r) from the center?"),
  opts(img(11, 5, (200, 165, 440, 330), "V against r: V rises linearly from zero at the centre to a peak at r = R, then falls off as 1/r"),
       img(11, 5, (635, 175, 835, 335), "V against r: V is largest at r = 0 and falls off steadily, with no kink at r = R"),
       img(11, 5, (205, 345, 430, 515), "V against r: V is zero inside the sphere (r less than R), jumps to a high value at r = R and then falls off as 1/r"),
       img(11, 5, (635, 360, 880, 515), "V against r: V is constant for r up to R, then falls off as 1/r beyond R")),
  ["D"],
  p(r"\(V = \begin{cases} V_{in} = V_{surface} = \frac{KQ}{R} = \text{Constant for } r \le R \\ V_{out} = \frac{KQ}{r}\ \ r \ge R \end{cases}\)"))

q(12, "Electromagnetic Induction",
  p("Spherical insulating ball and a spherical metallic ball of same size and mass are dropped from the same height. Choose the correct statement out of the following {Assume negligible air friction}"),
  opts("Both will reach the earth's surface simultaneously.",
       "Insulating ball will reach the earth's surface earlier than the metal ball",
       "Metal ball will reach the earth's surface earlier than the insulating ball",
       "Time taken by them to reach the earth's surface will be independent of the properties of their materials"),
  ["B"],
  p("Magnetic field lines of earth cut in the case of conductor and develop eddy current which oppose the motion of condoctor"))

q(13, "Alternating Current",
  p(r"If R, \(X_L\), and \(X_C\) represent resistance, inductive reactance and capacitive reactance. Then which of the following is dimensionless :"),
  opts(r"\(R X_L X_C\)", r"\(\frac{R}{\sqrt{X_L X_C}}\)", r"\(\frac{R}{\sqrt{X_L X_C}}\)", r"\(\nu R \frac{X_L}{X_C}\)"),
  ["B", "C"],
  p("resistance, inductive reactance and capacitive reactance have same units ohm. inductive reactance and capacitive reactance are equivalent to resistance"),
  key='Verified on review (printed key: option 2)',
  note='Options 2 and 3 are printed identically in the source, both R/sqrt(X_L X_C), which is dimensionless (R, X_L and X_C are all in ohm), so both are accepted. Options 1 (ohm^3) and 4 (frequency x ohm) are not dimensionless.')

q(14, "Electromagnetic Waves",
  p(r"The amplitude of \(15\sin(1000\,\pi\, t)\) is modulated by \(10\sin(4\pi\, t)\) signal. The amplitude modulated signal contains frequency (ies) of",
    "A. 500 Hz",
    "B. 2 Hz",
    "C. 250 Hz",
    "D. 498 Hz",
    "E. 502 Hz",
    "Choose the correct answer from the options given below:"),
  opts("B Only", "A and B Only", "A, D and E Only", "A Only"),
  ["C"],
  p(r"\(f_c = 500\)",
    r"\(f_m = 2\)",
    r"amplitude modulated signal contains frequencies \(f_c + f_m\), \(f_c - f_m\), \(f_c\) : 502, 498, 500 respectively"))

at(6)

q(15, "Magnetism and Matter",
  p(r"A bar magnet with a magnetic moment 5.0 Am<sup>2</sup> is placed in parallel position relative to a magnetic field of 0.4 T. The amount of required work done in turning the magnet from parallel to antiparallel position relative to the field direction is______."),
  opts("4 J", "1 J", "2 J", "zero"),
  ["A"],
  p(r"\(W = \int \tau \cdot d\theta\)",
    r"\(W = \int_0^{\pi} MB\sin\theta\, d\theta\)",
    r"\(W = MB \times [-\cos\theta]_0^{\pi}\)",
    r"\(W = 2MB = 5 \times 0.4 \times 2 = 4\) J"))

q(16, "Electromagnetic Waves",
  p(r"If a source of electromagnetic radiation having power 15 kW produces \(10^{16}\) photons per second, the radiation belongs to a part of spectrum is. (Take Planck constant h = \(6 \times 10^{-34}\) Js)"),
  opts("Micro waves", "Gamma rays", "Radio waves", "Ultraviolet rays"),
  ["B"],
  p(r"\(P = \frac{E}{t} = \frac{nhc}{\lambda}\)",
    r"\(15 \times 10^3 = \frac{10^{16} \times 6.63 \times 10^{-34} \times 3 \times 10^8}{\lambda}\)",
    r"\(\lambda = 1.32 \times 10^{-13}\) m",
    r"\(\lambda \lt 10^{-12}\) comes in range of gamma rays"),
  note="The working uses h = 6.63e-34 Js while the question gives h = 6e-34 Js; the conclusion (gamma rays) is the same either way.")

q(17, "Oscillations",
  p(r"The maximum potential energy of a block executing simple harmonic motion is 25 J. A is amplitude of oscillation. At A/ 2, the kinetic energy of the block is"),
  opts("18.75 J", "37.5 J", "9.75 J", "12.5 J"),
  ["A"],
  p(r"\(U_{max} = \frac{1}{2}KA^2\)",
    r"\(KE = \frac{1}{2}K(A^2 - x^2)\)",
    r"At \(x = A/2\)  \(KE = \frac{1}{2}K\left(A^2 - \frac{A^2}{4}\right) = \frac{3}{4} \times \frac{1}{2}KA^2 = \frac{3}{4} \times 25 = 18.75\) J"))

at(7)

q(18, "Laws of Motion",
  p(r"As shown in figure, a 70 kg garden roller is pushed with a force of \(\vec{F}\) = 200 N at an angle of 30° with horizontal. The normal reaction on the roller is (Given g = 10 ms<sup>-2</sup>)",
    img(18, 7, (500, 190, 770, 332), "garden roller (a circle) on horizontal ground, pushed by a force F directed downward and to the right along a handle that makes 30 degrees with the horizontal")),
  opts("800 N", "600 N", r"\(200\sqrt{3}\) N", r"\(800\sqrt{2}\) N"),
  ["A"],
  p(r"\(N = 200\sin 30^\circ + 700\)",
    r"\(N = 800\) Newton"))

q(19, "Motion in a Plane",
  p(r"The initial speed of a projectile fired from ground is u. At the highest point during its motion, the speed of projectile is \(\frac{\sqrt{3}}{2}u\). The time of flight of the projectile is :"),
  opts(r"\(\frac{2u}{g}\)", r"\(\frac{u}{2g}\)", r"\(\frac{u}{g}\)", r"\(\frac{\sqrt{3}u}{g}\)"),
  ["C"],
  p(r"Velocity of particle at the highest point",
    r"\(u\cos\theta = \frac{\sqrt{3}}{2}u\)",
    r"\(\cos\theta = \frac{\sqrt{3}}{2}\)",
    r"\(\theta = 30^\circ\)",
    r"\(T = \frac{2u\sin\theta}{g} \Rightarrow T = \frac{2u\sin 30^\circ}{g} \Rightarrow T = \frac{u}{g}\)"))

at(8)

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The effect of increase in temperature on the number of electrons in conduction band (\(n_e\)) and resistance of a semiconductor will be as:"),
  opts(r"\(n_e\) decreases, resistance increases", r"Both \(n_e\) and resistance increase",
       r"\(n_e\) increases, resistance decreases", r"Both \(n_e\) and resistance decrease"),
  ["C"],
  p(r"Thermal coefficient of resistance \(\alpha\) for semiconductor negative hence on increasing temperature resistance decreases.",
    "On increasing temperature electrons of valance band get energy and jumps into conduction band"))

q(21, "Oscillations",
  p(r"In the figure given below, a block of mass M = 490 g placed on a frictionless table is connected with two springs having same spring constant (K = 2 Nm<sup>-1</sup>). If the block is horizontally displaced through 'X' m then the number of complete oscillations it will make in \(14\pi\) seconds will be",
    img(21, 8, (385, 403, 765, 500), "block of mass m on a frictionless table between two springs, each of constant K = 2 N/m, attached to walls on either side")),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{M}{K_{eq}}}\)",
    r"\(= 2\pi\sqrt{\frac{0.49}{4}} = \frac{22}{7} \times 0.7 = 0.7\pi\)",
    r"No. of oscillations \(= \frac{14\pi}{0.7\pi} = 20\)"))

q(22, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass 1 kg rolls without slipping on a plane surface. Its kinetic energy is \(7 \times 10^{-3}\) J. The speed of the centre of mass of the sphere is________ cm s<sup>-1</sup>"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(K.E. = \frac{1}{2}I\omega^2 + \frac{1}{2}mv^2 = \frac{1}{2}\left(\frac{2}{5}\right)MR^2\omega^2 + \frac{1}{2}mv^2\)",
    r"\(K.E. = \frac{1}{5}mv^2 + \frac{1}{2}mv^2\)  (\(\because v = R\omega\))",
    r"\(\frac{(2+5)mv^2}{10} = KE \Rightarrow \frac{7}{10} \times 1 \times v^2 = 7 \times 10^{-3} \Rightarrow v^2 = 10^{-2} \Rightarrow v = \frac{1}{10}\ \mathrm{m/s} \Rightarrow v = 10\ \mathrm{cm/s}\)"))

q(23, "Electric Charges and Fields",
  p(r"Expression for an electric field is given by \(\vec{E} = 4000\,x^2\,\hat{i}\ \frac{V}{m}\). The electric flux through the cube of side 20 cm when placed in electric field (as shown in the figure) is_________ V cm.",
    img(23, 8, (500, 1180, 720, 1370), "cube of side 20 cm with one corner at the origin (0,0,0) and edges along the x, y and z axes")),
  [],
  {"value": 640, "tolerance": 0},
  p(img(23, 9, (170, 128, 600, 300), "the same cube with the faces perpendicular to the x-axis marked: Surface 1 at x = 0 and Surface 2 at x = 20 cm"),
    "Flux through all surfaces except surface 1 &amp; 2 will be 0 hence net flux will be due to only surface 1&amp; 2",
    r"\(\phi = \phi_1 + \phi_2\)",
    r"\(\phi_1 = EA\cos 0^\circ = 0 \times A \times 1 = 0\)  \(\{\because x = 0 \Rightarrow E = 0\}\)",
    r"\(\phi_2 = EA\cos 0^\circ = 4000 \times (0.2)^2 \times (0.2)^2 \times 1 = 6.4\) Vm",
    r"\(\phi = \phi_1 + \phi_2 = 0 + 6.4\ \mathrm{Vm} = 640\) Vcm"))

at(9)

q(24, "Electromagnetic Waves",
  p(r"In a medium the speed of light wave decreases to 0.2 times to its speed in free space The ratio of relative permittivity to the refractive index of the medium is x:1. The value of x is______. (Given speed of light in free space = \(3 \times 10^8\ \mathrm{ms^{-1}}\) and for the given medium \(\mu_r = 1\))"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(c = \frac{1}{\sqrt{\mu_0\varepsilon_0}},\ v = \frac{1}{\sqrt{\mu\varepsilon}}\)",
    r"\(n = \frac{c}{v} = \frac{c}{0.2c} = 5 \Rightarrow n = \frac{c}{v} = \sqrt{\frac{\mu\varepsilon}{\mu_0\varepsilon_0}} = \sqrt{\mu_r\varepsilon_r}\)",
    r"\(n = \sqrt{\mu_r \cdot \varepsilon_r} \Rightarrow 5 = \sqrt{1 \cdot \varepsilon_r}\)  (\(\mu_r = 1\))",
    r"\(\varepsilon_r = 25 \Rightarrow \frac{\varepsilon_r}{n} = \frac{25}{5} = 5 \Rightarrow X = 5\)"))

q(25, "Motion in a Plane",
  p(r"The speed of a swimmer is 4 km h<sup>-1</sup> in still water. If the swimmer makes his strokes normal to the flow of river of width 1 km, he reaches a point 750 m down the stream on the opposite bank. The speed of the river water is _______km h<sup>-1</sup>"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(25, 9, (170, 905, 450, 1050), "river of width 1000 m: the swimmer heads straight across with velocity V_m, the river flows along the bank with velocity V_r, and the resultant V_MR lands him 750 m downstream"),
    r"\(\tan\theta = \frac{V_r}{V_m} = \frac{750}{1000} \Rightarrow V_r = \frac{75}{100} \times 4 \Rightarrow V_r = 3\) km/hr"))

q(26, "Work, Energy and Power",
  p(r"A lift of mass M = 500 kg is descending with speed of 2 ms<sup>-1</sup>. Its supporting cable begins to slip thus allowing it to fall with a constant acceleration of 2 ms<sup>-2</sup>. The kinetic energy of the lift at the end of fall through to a distance of 6 m will be_______ kJ."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(V = 2\) m/s  \(a = 2\ \mathrm{m/s^2}\)",
    r"at \(d = 6\)",
    "Velocity  \\(V^2 = u^2 + 2as\\)",
    r"\(V = \sqrt{4 + 2 \times 2 \times 6}\)",
    r"\(V = \sqrt{28}\)",
    r"Then \(KE = \frac{1}{2}mv^2 = \frac{1}{2} \times 500 \times (\sqrt{28})^2 = \frac{1}{2} \times 500 \times 28 = 500 \times 14 = 7000\) J ; \(K.E. = 7\) kJ"),
  key='Verified on review (printed key: 10)',
  note='The printed key 10 is wrong; its own working gives 7. v^2 = 2^2 + 2 x 2 x 6 = 28, so K.E. = 1/2 x 500 x 28 = 7000 J = 7 kJ.')

at(10)

q(27, "Atoms",
  p(r"For hydrogen atom, \(\lambda_1\) and \(\lambda_2\) are the wavelengths corresponding to the transitions 1 and 2 respectively as shown in figure. The ratio of \(\lambda_1\) and \(\lambda_2\) is \(\frac{x}{32}\). The value of x is________",
    img(27, 10, (400, 220, 840, 395), "energy levels n = 1 (ground state), n = 2 and n = 3 (excited states); transition 1 is from n = 3 to n = 1 and transition 2 is from n = 2 to n = 1")),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(\frac{1}{\lambda} = R\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\frac{1}{\lambda_1} = R\left[1 - \frac{1}{9}\right] = \frac{8}{9}R\)",
    r"\(\frac{1}{\lambda_2} = R\left[1 - \frac{1}{4}\right] = \frac{3}{4}R\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{\frac{3}{4}}{\frac{8}{9}} = \frac{27}{32}\)",
    r"\(X = 27\)"))

q(28, "Alternating Current",
  p(r"An inductor of 0.5 mH, a capacitor of 20 \(\mu\)F and resistance of \(20\,\Omega\) are connected in series with a 220 V ac source. If the current is in phase with the emf, the amplitude of current of the circuit is \(\sqrt{x}\) A. The value of x is"),
  [],
  {"value": 242, "tolerance": 0},
  p("Current and emf are in same phase",
    "It will be either pure resistive circuit or case of resonance",
    r"\(x_L = x_c \Rightarrow z = \sqrt{R^2 + (x_L - X_c)^2} = R\)",
    r"\(I_0 = \frac{V_0}{z} = \frac{V_{rms}\sqrt{2}}{z}\)",
    r"\(I_0 = \frac{220 \times \sqrt{2}}{20}\)",
    r"\(I_0 = \sqrt{242} = \sqrt{x}\)",
    r"\(X = 242\)"))

at(11)

q(29, "Mechanical Properties of Solids",
  p(r"A thin rod having a length of 1 m and area of cross-section \(3 \times 10^{-6}\ \mathrm{m^2}\) is suspended vertically from one end. The rod is cooled from 210°C to 160°C. After cooling, a mass M is attached at the lower end of the rod such that the length of rod again becomes 1 m. Young's modulus and coefficient of linear expansion of the rod are \(2 \times 10^{11}\ \mathrm{N\,m^2}\) and \(2 \times 10^{-5}\ \mathrm{K^{-1}}\) respectively. The value of M is_____kg. (Take g = 10 ms<sup>-2</sup>)"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"As \(\frac{\Delta\ell}{\ell} = \alpha\Delta T \Rightarrow \frac{\Delta\ell}{\ell} = 2 \times 10^{-5} \times (210 - 160)\)",
    r"\(\frac{\Delta\ell}{\ell} = 2 \times 10^{-5} \times 50 = 10^{-3}\)",
    r"As young modulus \(y = \frac{F}{A} \times \frac{\ell}{\Delta\ell}\)",
    r"So, \(2 \times 10^{11} = \frac{mg}{3 \times 10^{-6}} \times 10^3 \Rightarrow \frac{2 \times 10^{11} \times 3 \times 10^{-6} \times 10^{-3}}{10} = m \Rightarrow m = 60\) kg"))

q(30, "Current Electricity",
  p(r"Two identical cells, when connected either in parallel or in series gives same current in an external resistance \(5\,\Omega\). The internal resistance of each cell will be_________\(\Omega\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(img(30, 11, (170, 820, 680, 1000), "left: two identical cells (emf, internal resistance r) in parallel connected to the external resistance R, current i1; right: the same two cells in series with R, current i2"),
    "In case of parallel connection",
    r"\(\varepsilon_{net} = \frac{\varepsilon r + \varepsilon r}{r + r} = \varepsilon\)",
    r"\(r_{net} = \frac{r}{2}\)",
    r"\(i_1 = \frac{\varepsilon}{R + \frac{r}{2}} = \frac{2\varepsilon}{2R + r}\)",
    "In case of series connection",
    r"\(\varepsilon_{net} = 2\varepsilon\)  \(r_{net} = 2r\)",
    r"\(i_2 = \frac{2\varepsilon}{R + 2r}\)",
    r"\(i_1 = i_2 \Rightarrow \frac{2\varepsilon}{2R + r} = \frac{2\varepsilon}{R + 2r}\)",
    r"\(2R + r = R + 2r\)",
    r"\(R = r = 5\,\Omega\)"))

paper.save()
