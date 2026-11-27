"""22 Jan 2026 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 16-26)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(26, "Units and Measurement",
  p(r"If \(\varepsilon\), E and t represent the free space permittivity, electric field and time respectively, then the unit of \(\frac{\varepsilon E}{t}\) will be :"),
  opts("Am", r"\(\text{Am}^2\)", r"\(\text{A/m}^2\)", "A/m"),
  ["C"],
  p(r"\(\frac{\varepsilon E}{t} = \frac{\varepsilon}{t}\frac{1}{4\pi\varepsilon}\frac{q}{r^2}\)",
    r"\(\Rightarrow \frac{AT}{TL^2} = \left(AL^{-2}\right)\)",
    r"\(\Rightarrow \text{A/m}^2\)"))

q(27, "Experimental Skills",
  p("Using a simple pendulum experiment g is determined by measuring its time period T. Which of the following plots represent the correct relation between the pendulum length L and time period T?"),
  [{"label": "A", "body": img(27, 16, (215, 805, 360, 917), "1/T^2 against L: concave-down falling curve")},
   {"label": "B", "body": img(27, 16, (428, 805, 572, 917), "1/T^2 against L: falling hyperbola-like curve")},
   {"label": "C", "body": img(27, 16, (643, 805, 785, 917), "1/T^2 against L: rising curve")},
   {"label": "D", "body": img(27, 16, (858, 805, 1000, 917), "1/T^2 against L: falling straight line")}],
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\), \(T^2 = \frac{4\pi^2\ell}{g}\)",
    r"\(\frac{1}{T^2} = \frac{g}{4\pi^2\ell}\)"))

q(28, "Kinetic Theory",
  p(r"Consider two boxes containing ideal gases A and B such that their temperatures, pressures and number densities are same. The molecular size of A is half of that of B and mass of molecule A is four times that of B. If the collision frequency in gas B is \(32 \times 10^{18}\) per sec then collision frequency in gas A is ______ /s."),
  opts(r"\(32 \times 10^{8}\)", r"\(4 \times 10^{8}\)", r"\(2 \times 10^{8}\)", r"\(8 \times 10^{8}\)"),
  [],
  p(r"The data given \(Z = 32 \times 10^{18}\) is incorrect. If \(Z = 32 \times 10^{8}\) then question will be correct.",
    r"Collision frequency \((z) = \sqrt{2}\pi d^2N\sqrt{\frac{8RT}{\pi M}}\)",
    "Temp, N are same",
    r"\(Z \propto \frac{d^2}{\sqrt{M}}\), \(d_A = \frac{d_B}{2}\), \(M_A = 4M_B\)",
    r"\(\frac{Z_A}{Z_B} = \frac{d_A^2}{\sqrt{M_A}} \times \frac{\sqrt{M_B}}{d_B^2} = \left(\sqrt{\frac{M_B}{M_A}}\right)\left(\frac{d_A}{d_B}\right)^2 = \left(\sqrt{\frac{1}{4}}\right)\left(\frac{1}{2}\right)^2 = \frac{1}{8}\)",
    r"\(\Rightarrow Z_A = \frac{32 \times 10^{8}}{8} = 4 \times 10^{8}\) /s"),
  status="DROPPED",
  note="Dropped by JEE: with Z = 32 × 10^18 no option fits; with 32 × 10^8 the answer would be 4 × 10^8.")

at(17)

q(29, "System of Particles and Rotational Motion",
  p(r"A uniform bar of length 12 cm and mass 20m lies on a smooth horizontal table. Two point masses m and 2m are moving in opposite directions with same speed of v and in the same plane as the bar, as shown in figure. These masses strike the bar simultaneously and get stuck to it. After collision the entire system is rotating with angular frequency \(\omega\). The ratio of v and \(\omega\) is :",
    img(29, 17, (440, 680, 785, 888), "bar 12 cm long; 2m strikes 2 cm left of the centre from above, m strikes 4 cm right of the centre from below")),
  opts("33", r"\(2\sqrt{88}\)", "66", "32"),
  ["A"],
  p(img(29, 17, (185, 978, 350, 1125), "2m moving down 2 cm left of the centre, m moving up 4 cm right of the centre"),
    "Using angular momentum conservation about COM of rod :",
    r"\(L_i = L_f\)",
    r"\(m \times V \times 4 + 2m \times V \times 2 = \left(\frac{20m(12)^2}{12} + m \times 4^2 + 2m \times 2^2\right)\omega\)",
    r"\(8mV = (240m + 24m)\omega\)",
    r"\(8V = 264\omega\)",
    r"\(\frac{V}{\omega} = 33\)"))

at(18)

q(30, "Electrostatic Potential and Capacitance",
  p("Three small identical bubbles of water having same charge on each coalesce to form a bigger bubble. Then the ratio of the potentials on one initial bubble and that on the resultant bigger bubble is :"),
  opts(r"\(1 : 3^{1/3}\)", r"\(1 : 2^{2/3}\)", r"\(3^{2/3} : 1\)", r"\(1 : 3^{2/3}\)"),
  ["D"],
  p("Using volume conservation",
    r"\(3\left(\frac{4}{3}\pi r^3\right) = \left(\frac{4}{3}\pi R^3\right)\) \(\Rightarrow R = 3^{1/3}r\)",
    r"\(\frac{V_i}{V_f} = \frac{\frac{kq}{r}}{\frac{k3q}{R}} = \frac{R}{3r} = \frac{3^{1/3}r}{3r} = \frac{1}{3^{2/3}}\)"))

q(31, "Experimental Skills",
  p("In parallax method for the determination of focal length of a concave mirror, the object should always be placed :"),
  opts("between the focus (F) and the centre of curvature (C) of the mirror ONLY", "at any point beyond the focus (F) of the mirror",
       "beyond the centre of the curvature ( C ) of the mirror ONLY", "between the pole ( P ) and the focus ( F ) of the concave mirror ONLY"),
  ["B"],
  p("Image should be real. So object should be placed beyond focus."))

q(32, "Atoms",
  p("The smallest wavelength of Lyman series is 91 nm. The difference between the largest wavelengths of Paschen and Balmer series is nearly ______ nm."),
  opts("1875", "1550", "1217", "1784"),
  ["C"],
  p(r"Smallest wavelength of Lyman: \(\frac{1}{\lambda} = R\left(\frac{1}{1^2} - \frac{1}{\infty^2}\right)\) \(\Rightarrow R = \frac{1}{\lambda} = \frac{1}{91}\ \text{nm}^{-1}\)",
    r"\(\lambda_{max}\) for Balmer series (\(n_1 = 2 \rightarrow n_2 = 3\)): \(\frac{1}{\lambda_B} = R\left(\frac{1}{4} - \frac{1}{9}\right) = \frac{1}{91}\left(\frac{5}{36}\right)\) \(\Rightarrow \lambda_B = \frac{91 \times 36}{5} = 655.2\) nm",
    r"\(\lambda_{max}\) Paschen (\(n_1 = 3 \rightarrow n_2 = 4\)): \(\frac{1}{\lambda_p} = \frac{1}{91}\left(\frac{1}{3^2} - \frac{1}{4^2}\right) = \frac{1}{91} \times \frac{7}{144}\) \(\Rightarrow \lambda_p = \frac{91 \times 144}{7} = 1872\) nm",
    r"\(\Delta\lambda = \lambda_P - \lambda_B = 1872 - 655.2 = 1216.8 \approx 1217\)"),
  note="The source's energy-level sketch (n = 1 to 4, Lyman, Balmer, Paschen) is left out.")

at(19)

q(33, "Waves",
  p(r"In an open organ pipe \(v_3\) and \(v_6\) are \(3^{\text{rd}}\) and \(6^{\text{th}}\) harmonic frequencies, respectively. If \(v_6 - v_3 = 2200\) Hz then length of the pipe is ______ mm. (Take velocity of sound in air is 330 m/s.)"),
  opts("275", "225", "200", "250"),
  ["B"],
  p(r"\(f = n\left(\frac{V_0}{2L}\right)\)",
    r"\(\frac{6V_0}{2L} - \frac{3V_0}{2L} = 2200 \Rightarrow \frac{3V_0}{2L} = 2200\)",
    r"\(\frac{3 \times 330}{2 \times L} = 2200 \Rightarrow L = \frac{3 \times 330}{2 \times 2200} = 0.225\) m = 225 mm"))

q(34, "Mechanical Properties of Fluids",
  p("When a part of a straight capillary tube is placed vertically in a liquid, the liquid raises upto certain height h. If the inner radius of the capillary tube, density of the liquid and surface tension of the liquid decrease by 1% each, then the height of the liquid in the tube will change by ______ %."),
  opts("&ndash;1", "+3", "&ndash;3", "+1"),
  ["D"],
  p(r"\(h = \frac{2T\cos\theta}{\rho gr}\)",
    r"\(\frac{\Delta h}{h}\% = \frac{\Delta T}{T}\% - \frac{\Delta\rho}{\rho}\% - \frac{\Delta r}{r}\%\)",
    r"\(\frac{\Delta h}{h}\% = -1 + 1 + 1\)",
    r"\(\frac{\Delta h}{h} = +1\%\)"),
  note="Corrected source slip in the working: it writes 1 + 1 + 1 (which would be 3); with T, ρ and r each falling by 1% it is −1 + 1 + 1 = +1.")

at(20)

q(35, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The correct truth table for the given input data of the following logic gate is :",
    img(35, 20, (435, 156, 792, 284), "A and B into an AND gate then a NOT gate; C and D into an OR gate; both into an AND gate followed by a NOT gate giving Y")),
  [{"label": "A", "body": img(35, 20, (225, 316, 457, 491), "truth table 1: 1101 gives 1, 0011 gives 0, 1010 gives 1, 1111 gives 0")},
   {"label": "B", "body": img(35, 20, (652, 308, 884, 484), "truth table 2: 1101 gives 1, 0011 gives 0, 1010 gives 0, 1111 gives 1")},
   {"label": "C", "body": img(35, 20, (220, 498, 452, 673), "truth table 3: 1101 gives 0, 0011 gives 0, 1010 gives 1, 1111 gives 1")},
   {"label": "D", "body": img(35, 20, (652, 498, 884, 673), "truth table 4: 1101 gives 0, 0011 gives 1, 1010 gives 1, 1111 gives 1")}],
  ["B"],
  p(img(35, 20, (185, 728, 582, 864), "the circuit with A·B, its complement, C + D, and the output"),
    r"\(Y = \overline{\left(\overline{A \cdot B}\right) \cdot (C + D)} = \overline{\overline{A \cdot B}} + \overline{(C + D)}\)",
    r"\(Y = (A \cdot B) + \overline{(C + D)}\)"))

q(36, "Current Electricity",
  p(r"An electric power line having total resistance of \(2\ \Omega\), delivers 1 kW of power of 250 V. The percentage efficiency of transmission line is ______."),
  opts("96.9", "86.5", "100", "92.5"),
  ["A"],
  p(r"\(P_{out} = 1000\) W",
    r"\(P = VI \Rightarrow 1000 = 250 \times I \Rightarrow I = 4\) A",
    r"\(P_{loss} = I^2R = (4)^2 \times 2 = 32\)",
    r"\(P_{net} = 1000 + 32 = 1032\)",
    r"\(\eta = \left(\frac{P_{out}}{P_{net}}\right) \times 100 = \frac{1000}{1032} \times 100 = 96.9\%\)"),
  note="The source labels these options (A) to (D) and gives the answer as [1].")

at(21)

q(37, "Ray Optics and Optical Instruments",
  p("The wavelength of light, while it is passing through water is 540 nm. The refractive index of water is 4/3. The wavelength of the same light when it is passing through a transparent medium having refractive index of 3/2 is ______ nm."),
  opts("380", "840", "480", "540"),
  ["C"],
  p(r"\(\frac{\mu_1}{\mu_2} = \frac{v_2}{v_1} = \frac{\lambda_2}{\lambda_1}\) (v = f\(\lambda\))",
    r"\(\frac{\mu_1}{\mu_2} = \frac{\lambda_2}{\lambda_1}\)",
    r"\(\frac{4/3}{3/2} = \frac{\lambda}{540}\)",
    r"\(\lambda = \left(\frac{4 \times 2}{3 \times 3} \times 540\right) = 480\) nm"),
  note="Corrected source typo in the working: the ratio is printed as μ_B/(3/2) with μ_B for 4/3.")

q(38, "Electromagnetic Induction",
  p(r"Figure shows the circuit that contains three resistances (\(9\ \Omega\) each) and two inductors (4 mH each). The reading of ammeter at the moment switch K is turned ON, is ______ A.",
    img(38, 21, (490, 616, 742, 774), "9 V cell, ammeter and switch K across three branches: 4 mH with 9 ohm, 9 ohm alone, 9 ohm with 4 mH")),
  opts("1", "zero", "3", "2"),
  ["A"],
  p("Just after closing the switch, inductor will behave as open circuit,",
    r"\(I = \frac{9}{9} = 1\) A",
    img(38, 21, (400, 903, 732, 1067), "circuit at the instant of closing: inductor branches open, only the middle 9 ohm conducts")))

q(39, "Gravitation",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> A satellite is moving around earth in the orbit very close to the earth surface. The time period of revolution of satellite depends upon the density of earth.",
    r"<strong>Statement II :</strong> The time period of revolution of the satellite is \(T = 2\pi\sqrt{\frac{R_e}{g}}\) (for satellite very close to the earth surface), where \(R_e\) radius of earth and g acceleration due to gravity.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{R^3}{GM}}\)",
    r"\(\because M = \rho \cdot \frac{4}{3}\pi R^3\)",
    r"\(\therefore T = 2\pi\sqrt{\frac{1}{G\rho\frac{4}{3}\pi}}\)",
    "Statement I is correct.",
    r"And \(\because \frac{GM}{R^2} = g\) \(\therefore T = 2\pi\sqrt{\frac{R}{g}}\)",
    "Statement II is correct"),
  note="Corrected source typo in the working: 'T = 2gp' is T = 2π.")

at(22)

q(40, "Wave Optics",
  p("Which of the following are true for a single slit diffraction?",
    "(A) Width of central maxima increases with increase in wavelength keeping slit width constant.",
    "(B) Width of central maxima increases with decrease in wavelength keeping slit width constant.",
    "(C) Width of central maxima increases with decrease in slit width at constant wavelength.",
    "(D) Width of central maxima increases with increase in slit width at constant wavelength.",
    "(E) Brightness of central maxima increases for decrease in wavelength at constant slit width.",
    "Options :"),
  opts("A, D, E only", "A, D only", "B, D only", "B, C only"),
  [],
  p(r"\(\beta_{cm} = \frac{2\lambda D}{a}\)",
    r"(A) Correct \(\beta \propto \lambda\)",
    "(B) Incorrect",
    r"(C) Correct \(\beta \propto \frac{1}{d}\)",
    "(D) Incorrect",
    "(E) Correct",
    "Statement A, C &amp; E are correct.",
    "No option matching"),
  status="DROPPED",
  note="Dropped by JEE: the correct set A, C, E is not among the options.")

q(41, "Work, Energy and Power",
  p("Given below are two statements :",
    r"<strong>Statement I:</strong> An object moves from position \(r_1\) to position \(r_2\) under a conservative force field \(\vec{F}\). The work done by the force is \(W = -\int_{r_1}^{r_2}\vec{F} \cdot \overrightarrow{dr}\).",
    "<strong>Statement II :</strong> Any object moving from one location to another location can follow infinite number of paths. Therefore, the amount of work done by the object changes with the path it follows for a conservative force.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are false"),
  ["D"],
  p("Statement-I : Incorrect",
    r"Correct equation is \(W = \int_{r_1}^{r_2}\vec{F} \cdot d\vec{r}\)",
    "Statement-II : Incorrect"))

at(23)

q(42, "Electrostatic Potential and Capacitance",
  p(r"Five positive charges each having charge q are placed at the vertices of a pentagon as shown in the figure. The electric potential (V) and the electric field (\(\vec{E}\)) at the center O of the pentagon due to these five positive charges are :",
    img(42, 23, (510, 333, 717, 514), "regular pentagon with +q at each vertex, centre O at distance r")),
  opts(r"\(V = \frac{5q}{4\pi\varepsilon_0r}\) and \(\vec{E} = 0\)", r"\(V = \frac{5q}{4\pi\varepsilon_0r}\) and \(\vec{E} = \frac{5\sqrt{3}q}{8\pi\varepsilon_0r^2}\hat{r}\)",
       r"\(V = \frac{5q}{4\pi\varepsilon_0r}\) and \(\vec{E} = \frac{5q}{4\pi\varepsilon_0r^2}\hat{r}\)", r"\(V = 0\) and \(\vec{E} = 0\)"),
  ["A"],
  p(r"Electric potential \(\rightarrow V = \frac{5kq}{R}\)",
    r"As regular polygon \(\rightarrow \vec{E} = 0\)"))

q(43, "Electromagnetic Waves",
  p(r"A laser beam has intensity of \(4.0 \times 10^{14}\ \text{W/m}^2\). The amplitude of magnetic field associated with beam is ______ T. ( Take \(\varepsilon_0 = 8.85 \times 10^{-12}\ \text{C}^2/\text{Nm}^2\) and \(c = 3 \times 10^{8}\) m/s )"),
  opts("2.0", "18.3", "5.5", "1.83"),
  ["D"],
  p(r"\(I = \frac{1}{2}\varepsilon_0E_0^2 \cdot C\)",
    r"\(\therefore E_0 = \sqrt{\frac{2I}{\varepsilon_0C}}\) &amp; \(\frac{E_0}{B_0} = C\)",
    r"\(\therefore B_0 = \frac{E_0}{C} = \frac{1}{C}\sqrt{\frac{2I}{\varepsilon_0C}} = \frac{1}{3 \times 10^{8}}\sqrt{\frac{2 \times 4 \times 10^{14}}{8.85 \times 10^{-12} \times 3 \times 10^{8}}}\)",
    r"\(B_0 = \frac{10}{3}\sqrt{\frac{8}{8.85 \times 3}}\)",
    r"\(B_0 = 1.83\) T"))

at(24)

q(44, "Dual Nature of Radiation and Matter",
  p(r"Light is incident on a metallic plate having work function \(110 \times 10^{-20}\) J. If the produced photoelectrons have zero kinetic energy then the angular frequency of the incident light is ______ rad/s. \(\left(h = 6.63 \times 10^{-34}\ \text{J.s}\right)\)"),
  opts(r"\(1.04 \times 10^{16}\)", r"\(1.04 \times 10^{13}\)", r"\(1.66 \times 10^{16}\)", r"\(1.66 \times 10^{15}\)"),
  ["A"],
  p(r"\(\phi = h\nu \Rightarrow \nu = \frac{\phi}{h}\)",
    r"\(\omega = 2\pi\nu = \frac{2\pi\phi}{h} = \frac{2 \times 3.14 \times 110 \times 10^{-20}}{6.63 \times 10^{-34}}\)",
    r"\(\omega = 1.04 \times 10^{16}\) rad/sec"))

q(45, "System of Particles and Rotational Motion",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> For a mechanical system of many particles total kinetic energy is the sum of kinetic energies of all the particles.",
    "<strong>Statement II :</strong> The total kinetic energy can be the sum of kinetic energy of the center of mass w.r.t. to the origin and the kinetic energy of all the particles w.r.t. the center of mass as the reference.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true", "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are false"),
  ["A"],
  p(r"\(KE = \frac{1}{2}m_1v_1^2 + \frac{1}{2}m_2v_2^2\)",
    r"\(KE = \frac{1}{2}(m_1 + m_2)v_{cm}^2 + \frac{1}{2}\frac{m_1m_2}{m_1 + m_2}|\vec{v}_1 - \vec{v}_2|^2\)"))

q(46, "Electromagnetic Induction",
  p(r"A conducting circular loop is rotated about its diameter at a constant angular speed of 100 rad/s in a magnetic field of 0.5 T perpendicular to the axis of rotation. When the loop is rotated by \(30^\circ\) from the horizontal position, the induced EMF is 15.4 mV. The radius of the loop is ______ mm. (Take \(\pi = \frac{22}{7}\))"),
  [], {"value": 14, "tolerance": 0},
  p(r"\(E = B\omega A\sin\omega t\)",
    r"\(15.4 \times 10^{-3} = \frac{1}{2} \times 100 \times \frac{22}{7}r^2 \times \frac{1}{2}\)",
    r"\(r = \sqrt{\frac{15.4 \times 28 \times 10^{-5}}{22}}\)",
    r"R = 14 mm"))

at(25)

q(47, "System of Particles and Rotational Motion",
  p(r"Two masses m and 2m are connected by a light string going over a pulley (disc) of mass 30m with radius r = 0.1 m. The pulley is mounted in a vertical plane and it is free to rotate about its axis. The 2m mass is released from rest and its speed when it has descended through a height of 3.6 m is ______ m/s. (Assume string does not slip and \(g = 10\ \text{m/s}^2\))"),
  [], {"value": 2, "tolerance": 0},
  p(img(47, 25, (185, 293, 382, 537), "pulley with m rising and 2m descending 3.6 m"),
    "Using energy conservation",
    r"\(\frac{1}{2}mv^2 + \frac{1}{2}2mv^2 + \frac{1}{2}\frac{30mR^2}{2} \times \frac{v^2}{R^2} = mgh\)",
    r"\(9mv^2 = mgh\)",
    r"\(v = \sqrt{\frac{gh}{9}} = \sqrt{\frac{10 \times 3.6}{9}} = \sqrt{4} = 2\) m/s"))

q(48, "Electrostatic Potential and Capacitance",
  p(r"A capacitor P with capacitance \(10 \times 10^{-6}\) F is fully charged with a potential difference of 6.0 V and disconnected from the battery. The charged capacitor P is connected across another capacitor Q with capacitance \(20 \times 10^{-6}\) F. The charge on capacitor Q when equilibrium is established will be \(\alpha \times 10^{-5}\) C (assume capacitor Q does not have any charge initially), the value of \(\alpha\) is ______."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(C_1 = 10^{-5}\) F, \(V_1 = 6\) V; \(C_2 = 2 \times 10^{-5}\) F, \(V_2 = 0\)",
    r"\(V = \frac{C_1V_1 + C_2V_2}{C_1 + C_2} = \frac{10^{-5} \times 6 + 0}{3 \times 10^{-5}} = 2\) volt",
    r"\(Q_2 = C_2V = 2 \times 10^{-5} \times 2 = 4 \times 10^{-5}\) C"),
  note="The source's sketch of the two capacitors is written as the first line.")

at(26)

q(49, "Current Electricity",
  p(r"A cylindrical conductor of length 2 m and area of cross-section \(0.2\ \text{mm}^2\) carries an electric current of 1.6 A when its ends are connected to a 2 V battery. Mobility of electrons in the conductor is \(\alpha \times 10^{-3}\ \text{m}^2/\text{V.s}\). The value of \(\alpha\) is : (electron concentration \(= 5 \times 10^{28}/\text{m}^3\) and electron charge \(= 1.6 \times 10^{-19}\) C )"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(V_d = \mu E = \mu \times \frac{V}{\ell}\)",
    r"\(I = neAV_d \Rightarrow V_d = \frac{I}{neA}\)",
    r"\(\mu = \frac{I\ell}{VneA} = \frac{1.6 \times 2}{2 \times 5 \times 10^{28} \times 1.6 \times 10^{-19} \times 2 \times 10^{-7}}\)",
    r"\(\mu = 1 \times 10^{-3}\ \text{m}^2/\text{V.s}\)",
    r"\(\alpha = 1\)"),
  note="Corrected source typos in the working: the drift speed is written V_ℓ and V_d where the battery voltage V is meant in μ = Iℓ/(VneA), and n is printed as 5 × 10^20 for 5 × 10^28.")

q(50, "Kinetic Theory",
  p(r"An insulated cylinder of volume \(60\ \text{cm}^3\) is filled with a gas at \(27^\circ\)C and 2 atmospheric pressure. Then the gas is compressed making the final volume as \(20\ \text{cm}^3\) while allowing the temperature to rise to \(77^\circ\)C. The final pressure is ______ atmospheric pressure."),
  [], {"value": 7, "tolerance": 0},
  p(r"\(PV = nRT\)",
    r"\(\frac{P_1V_1}{RT_1} = \frac{P_2V_2}{RT_2}\)",
    r"\(\frac{2 \times 10^5 \times 60}{300} = \frac{P_2 \times 20}{350}\)",
    r"\(P_2 = \frac{2 \times 10^5 \times 7 \times 3}{6} = 7 \times 10^5 = 7\) atm"))


paper.save()
