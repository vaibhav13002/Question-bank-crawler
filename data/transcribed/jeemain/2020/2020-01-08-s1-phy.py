"""8 Jan 2020 Shift 1, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Atoms",
  p(r"The graph which depicts the results of Rutherford gold foil experiment with \(\alpha\)-particles is :",
    r"\(\theta\) : Scattering angle",
    r"Y : Number of scattered \(\alpha\)-particles detected (Plots are schematic and not to scale)"),
  opts(img(1, 1, (217, 520, 375, 690), "bell-shaped hump: Y rises from zero, peaks in the middle and falls back near theta = pi"),
       img(1, 1, (432, 520, 590, 690), "Y starts very high near theta = 0 and falls steeply, then flattens close to zero"),
       img(1, 1, (647, 520, 805, 690), "Y rises steeply from zero then levels off"),
       img(1, 1, (862, 520, 1025, 690), "Y falls along a straight line from the top left to the bottom right")),
  ["B"],
  p(r"\(N \propto \frac{1}{\sin^4\frac{\theta}{2}}\)",
    "Option (2) is the correct answer."))

q(2, "Kinetic Theory",
  p(r"The plot that depicts the behavior of the mean free time \(\tau\) (time between two successive collisions) for the molecules of an ideal gas, as a function of temperature (T), qualitatively, is : (Graphs are schematic and not drawn to scale)"),
  opts(img(2, 1, (217, 970, 370, 1160), "tau falls along a straight line against the square root of T"),
       img(2, 1, (432, 970, 590, 1160), "tau rises along a straight line against 1/T"),
       img(2, 1, (647, 970, 800, 1160), "tau rises along a straight line against 1/square root of T"),
       img(2, 1, (862, 970, 1015, 1160), "tau rises along a straight line against T")),
  ["C"],
  p(r"\(T = \frac{\lambda}{v_{avg}}\)",
    r"\(v_{avg} \propto \sqrt{T}\)",
    r"\(T \propto \frac{1}{\sqrt{T}}\)",
    "Option (3) is the correct answer."))

at(2)

q(3, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Boolean relation at the output stage-Y for the following circuit is :",
    img(3, 2, (180, 140, 700, 320), "circuit in which two switches A and B, each connected to a 5 V source, feed two diodes whose outputs join at a node; the node is connected to ground through a resistor and to the base of a transistor whose collector is at +5 V, with Output-Y taken at the collector")),
  opts(r"\(A + B\)", r"\(A \cdot B\)", r"\(\overline{A} + \overline{B}\)", r"\(\overline{A} \cdot \overline{B}\)"),
  ["D"],
  p("Truth table for the given circuit",
    r"A B Y: 0 0 1; 1 0 0; 0 1 0; 1 1 0",
    r"It is truth table of \(\overline{A + B}\)",
    r"\(\overline{A + B} = \overline{A} \cdot \overline{B}\)"))

q(4, "System of Particles and Rotational Motion",
  p(r"Consider a uniform rod of mass M = 4m and length \(\ell\) pivoted about its centre. A mass m moving with velocity v making angle \(\theta = \frac{\pi}{4}\) to the rod's long axis collides with one end of the rod and sticks to it. The angular speed of the rod-mass system just after the collision is :"),
  opts(r"\(\frac{3}{7\sqrt{2}}\frac{v}{\ell}\)", r"\(\frac{3\sqrt{2}}{7}\frac{v}{\ell}\)", r"\(\frac{3}{7}\frac{v}{\ell}\)", r"\(\frac{4}{7}\frac{v}{\ell}\)"),
  ["B"],
  p(img(4, 2, (185, 930, 445, 1175), "a vertical rod of mass 4m and length L pivoted at its centre; a mass m with velocity v approaches the upper end from the lower left along a dashed line at 45 degrees to the rod"),
    "Conservation of angular momentum",
    r"\(mv\frac{\ell}{2\sqrt{2}} = \left(m\frac{\ell^2}{4} + \frac{4m\ell^2}{12}\right)\omega\)",
    r"\(\Rightarrow \omega = \frac{6v}{7\sqrt{2}\,\ell}\)",
    r"\(\omega = \frac{3\sqrt{2}\,v}{7\ell}\)"))

at(3)

q(5, "Current Electricity",
  p(r"The length of a potentiometer wire is 1200 cm and it carries a current of 60 mA. For a cell of emf 5V and internal resistance of \(20\,\Omega\), the null point on it is found to be at 1000 cm. The resistance of whole wire is :"),
  opts(r"\(60\ \Omega\)", r"\(120\ \Omega\)", r"\(80\ \Omega\)", r"\(100\ \Omega\)"),
  ["D"],
  p(r"Let Resistance per unit length of potentiometer wire \(= \lambda\)",
    r"\(\lambda \times 1000 \times 60 \times 10^{-3} = 5\)",
    r"\(\Rightarrow \lambda = \frac{5}{60}\)",
    r"Resistance of potentiometer wire \(= 1200 \times \frac{5}{60} = 100\ \Omega\)"))

q(6, "Laws of Motion",
  p(r"A particle of mass m is fixed to one end of a light spring having force constant k and unstretched length \(\ell\). The other end is fixed. The system is given an angular speed \(\omega\) about the fixed end of the spring such that it rotates in a circle in gravity free space. Then the stretch in the spring is :"),
  opts(r"\(\frac{m\ell\omega^2}{k + m\omega}\)", r"\(\frac{m\ell\omega^2}{k - \omega m}\)", r"\(\frac{m\ell\omega^2}{k + m\omega^2}\)", r"\(\frac{m\ell\omega^2}{k - m\omega^2}\)"),
  ["D"],
  p(r"\(kx = m\omega^2(\ell + x)\)",
    r"\(\Rightarrow x = \frac{m\omega^2\ell}{k - m\omega^2}\)",
    img(6, 3, (185, 745, 370, 940), "a vertical axis with a spring of constant k attached horizontally to it and a block m at the free end; a curved arrow at the top shows rotation about the vertical axis")))

q(7, "Electric Charges and Fields",
  p(r"Three charged particle A, B and C with charges \(-4q\), \(2q\) and \(-2q\) are present on the circumference of a circle of radius d. The charged particles A, C and centre O of the circle formed an equilateral triangle as shown in figure. Electric field at O along x-direction is :",
    img(7, 3, (475, 1065, 760, 1340), "a circle of radius d centred at O with x and y axes; A (charge -4q) is on the upper right at 30 degrees above the x-axis, C (charge -2q) on the lower right at 30 degrees below the x-axis, and B (charge 2q) on the upper left, with the angle between OB and OA marked 150 degrees")),
  opts(r"\(\frac{\sqrt{3}q}{\pi\varepsilon_0 d^2}\)", r"\(\frac{3\sqrt{3}q}{4\pi\varepsilon_0 d^2}\)", r"\(\frac{\sqrt{3}q}{4\pi\varepsilon_0 d^2}\)", r"\(\frac{2\sqrt{3}q}{\pi\varepsilon_0 d^2}\)"),
  ["A"],
  p(r"Let \(|\vec{E}|\) be the magnitude of electric field due to one 2q charge",
    "Resultant electric field",
    r"\(E_{net} = 2 \times 2E\cos 30^\circ\)",
    r"\(E_{net} = 4 \times \frac{\sqrt{3}}{2}\,\frac{K(2q)}{R^2}\)",
    r"\(= \frac{4\sqrt{3} \times 2q}{2R^2 \times 4\pi\varepsilon_0} = \frac{\sqrt{3}q}{\pi\varepsilon_0 R^2}\)",
    img(7, 4, (185, 390, 770, 645), "left, the circle with charges +2q (upper left), -4q (upper right) and -2q (lower right), with field vectors E from the +2q and -2q positions, and 2E towards the upper right; right, two vectors of magnitude 2E at 30 degrees above and below the horizontal dashed line")))

at(4)

q(8, "Gravitation",
  p(r"Consider two solid spheres of radii \(R_1 = 1\,\text{m}\), \(R_2 = 2\,\text{m}\) and masses \(M_1\) and \(M_2\), respectively. The gravitational field due to sphere \(\textcircled{1}\) and \(\textcircled{2}\) are shown. The value of \(\frac{M_1}{M_2}\) is :",
    img(8, 4, (450, 770, 780, 1020), "graph of gravitational field E (vertical, marks 1 to 4) against radius R (horizontal, marks 0, 1, 2, 3, 4, 5); curve 1 rises linearly to a peak of 2 at R = 1 then decays, curve 2 rises linearly to a peak of 3 at R = 2 then decays more slowly")),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{3}\)"),
  ["C"],
  p("At surface of the two spheres",
    r"\(E_1 = \frac{GM_1}{R_1^2}\)",
    r"\(E_2 = \frac{GM_2}{R_2^2}\)",
    r"\(\frac{E_1}{E_2} = \frac{M_1}{M_2}\frac{R_2^2}{R_1^2}\)",
    r"\(\frac{2}{3} = \frac{M_1}{M_2} \times \frac{4}{1} \Rightarrow \frac{M_1}{M_2} = \frac{1}{6}\)"))

at(5)

q(9, "Units and Measurement",
  p(r"The dimension of stopping potential \(V_0\) in photoelectric effect in units of Planck's constant 'h', speed of light 'c' and Gravitational constant 'G' and ampere A is :"),
  opts(r"\(h^2 G^{3/2} c^{1/3} A^{-1}\)", r"\(h^{-2/3} c^{-1/3} G^{4/3} A^{-1}\)",
       r"\(h^{2/3} c^{5/3} G^{1/3} A^{-1}\)", r"\(h^{1/3} G^{2/3} c^{1/3} A^{-1}\)"),
  ["C"],
  p(r"\(V_0 = h^P c^Q G^R I^S\)",
    r"\([V_0] = [M^1 L^2 T^{-3} A^{-1}]\) &nbsp; \([c] = [L^1 T^{-1}]\)",
    r"\([h] = [M^1 L^2 T^{-1}]\) &nbsp; \([G] = M^{-1} L^3 T^{-2}\)",
    r"\([I] = [A]\)",
    r"\([M^1 L^2 T^{-3} A^{-1}] = [M^{P-R} L^{2P+Q+3R} T^{-P-Q-2R} A^S]\)",
    r"\(P - R = 1\) ; \(2P + Q + 3R = 2\)",
    r"\(-P - Q - 2R = -3\) ; \(S = -1\)",
    r"\(\Rightarrow P = 0, Q = 5, R = -1, S = -1\)",
    r"\(V_0 = h_0\, c^5 G^{-1} A^{-1}\)"),
  status="NEEDS_REVIEW",
  note="The source's answer key says \"Answer not match\" and prints no option: its working gives V0 = h^0 c^5 G^-1 A^-1, which is none of the four options (the working above is dimensionally consistent, and P = 0 is the only solution). Option C is only a placeholder; the correct key needs checking against the official NTA answer.",
  key="Career Point answer key says \"Answer not match\" (no option printed); option C is a placeholder")

q(10, "Ray Optics and Optical Instruments",
  p("The magnifying power of a telescope with tube length 60 cm is 5. What is the focal length of its eye piece ?"),
  opts("40 cm", "30 cm", "20 cm", "10 cm"),
  ["D"],
  p(r"\(\frac{f_e}{f_0} = 5\)",
    r"\(f_0 + f_e = 60\) cm",
    r"\(\Rightarrow f_e = 10\) cm"))

q(11, "Dual Nature of Radiation and Matter",
  p(r"When photon of energy 4.0 eV strikes the surface of a metal A, the ejected photoelectrons have maximum kinetic energy \(T_A\) eV and de-Broglie wavelength \(\lambda_A\). The maximum kinetic energy of photoelectrons liberated from another metal B by photon of energy 4.50 eV is \(T_B = (T_A - 1.5)\)eV. If the de-Broglie wavelength of these photoelectrons \(\lambda_B = 2\lambda_A\), then the work function of metal B is :"),
  opts("2 eV", "4 eV", "1.5 eV", "3 eV"),
  ["B"],
  p(r"Given that \(\lambda_A = \frac{h}{\sqrt{2mT_A}}\) ; \(\lambda_B = \frac{h}{\sqrt{2mT_B}}\)",
    r"\(\frac{\lambda_A}{\lambda_B} = \sqrt{\frac{T_B}{T_A}}\) ; \(\frac{1}{2} = \sqrt{\frac{T_B}{T_A}}\)",
    r"\(T_A = 4T_B\) ; \(T_A = 4(T_A - 1.5)\)",
    r"\(T_A = 2\,\text{eV}\) ; \(T_B = 0.5\,\text{eV}\)",
    r"For metal A &nbsp; \(4 - \phi_A = T_A\)",
    r"For metal B &nbsp; \(4.5 - \phi_B = T_B\)",
    r"\(\phi_B = 4.5 - 0.5\)",
    r"\(\phi_B = 4\,\text{eV}\)"))

at(6)

q(12, "Moving Charges and Magnetism",
  p(r"Proton with kinetic energy of 1 MeV moves from south to north. It gets an acceleration of \(10^{12}\ \text{m/s}^2\) by an applied magnetic field (west to east). The value of magnetic field : (Rest mass of proton is \(1.6 \times 10^{-27}\) kg)"),
  opts("0.71 mT", "7.1 mT", "0.071 mT", "71 mT"),
  ["A"],
  p(img(12, 6, (185, 205, 450, 470), "compass-style axes with N at the top, S at the bottom, W at the left and E at the right; the velocity v points north (upwards) and the magnetic field B points east (to the right)"),
    r"\(F = qvB\sin\theta\)",
    r"\(F = qvB\ (\theta = 90^\circ)\)",
    r"\(\frac{1}{2}mv^2 = 1 \times 10^6 \times 1.6 \times 10^{-19}\)",
    r"\(v^2 = \frac{2 \times 10^6 \times 1.6 \times 10^{-19}}{1.67 \times 10^{-27}}\)",
    r"\(v = \sqrt{2} \times 10^7\) m/s",
    r"\(F = 1.6 \times 10^{-19} \times \sqrt{2} \times 10^7 \times B = ma\)",
    r"\(1.6 \times 10^{-19} \times \sqrt{2} \times 10^7 \times B = 1.67 \times 10^{-27} \times 10^{12}\)",
    r"\(\Rightarrow B = 0.71\) mT"))

q(13, "Electrostatic Potential and Capacitance",
  p(r"Effective capacitance of parallel combination of two capacitors \(C_1\) and \(C_2\) is 10 \(\mu\)F. When these capacitors are individually connected to a voltage source of 1V, the energy stored in the capacitor \(C_2\) is 4 times that of \(C_1\). If these capacitors are connected in series, their effective capacitance will be :"),
  opts(r"1.6 \(\mu\)F", r"4.2 \(\mu\)F", r"8.4 \(\mu\)F", r"3.2 \(\mu\)F"),
  ["A"],
  p(r"\(C_1 + C_2 = 10\ \mu\text{F}\)",
    r"\(4 \times \left(\frac{1}{2}C_1 1^2\right) = \frac{1}{2}C_2 1^2\)",
    r"\(\Rightarrow 4C_1 = C_2\)",
    r"\(\Rightarrow C_1 = 2\mu\text{F}, C_2 = 8\mu\text{F}\)",
    r"in series \(C_{eq} = \frac{C_1 C_2}{C_1 + C_2} = \frac{8 \times 2}{8 + 2} = 1.6\ \mu\text{F}\)"))

q(14, "Electromagnetic Waves",
  p(r"The critical angle of a medium for a specific wavelength, if the medium has relative permittivity 3 and relative permeability \(\frac{4}{3}\) for this wavelength, will be :"),
  opts(r"\(30^\circ\)", r"\(45^\circ\)", r"\(15^\circ\)", r"\(60^\circ\)"),
  ["A"],
  p(r"\(n = \sqrt{\varepsilon_r \mu_r} = \sqrt{3 \times \frac{4}{3}} = 2\)",
    r"\(n\sin c = 1\sin 90^\circ\)",
    r"\(\sin c = \frac{1}{2}\)",
    r"\(c = 30^\circ\)"))

at(7)

q(15, "Electromagnetic Induction",
  p(r"At time t = 0 magnetic field of 1000 Gauss is passing perpendicularly through the area defined by the closed loop shown in the figure. If the magnetic field reduces linearly to 500 Gauss, in the next 5s, then induced EMF in the loop is :",
    img(15, 7, (430, 180, 800, 335), "a loop 16 cm long and 4 cm high whose left and right sides are each pushed inwards in a triangular notch 2 cm deep and 4 cm tall")),
  opts(r"48 \(\mu\)V", r"28 \(\mu\)V", r"36 \(\mu\)V", r"56 \(\mu\)V"),
  ["D"],
  p(r"Area of loop \(= \left[16 \times 4 - \left(\frac{1}{2} \times 2 \times 4\right) \times 2\right] \times 10^{-4} = 56 \times 10^{-4}\ \text{m}^2\)",
    r"\(\varepsilon = -A\frac{dB}{dt} = -56 \times 10^{-4} \times \frac{(500 - 1000) \times 10^{-4}}{5} = 56 \times 10^{-6}\ \text{V} = 56\ \mu\text{V}\)"))

q(16, "Electric Charges and Fields",
  p(r"In finding the electric field using Gauss law the formula \(|\vec{E}| = \frac{q_{enc}}{\varepsilon_0 |A|}\) is applicable. In the formula \(\varepsilon_0\) is permittivity of free space, A is the area of Gaussian surface and \(q_{enc}\) is charge enclosed by the Gaussian surface. This equation can be used in which of the following situation ?"),
  opts("For any choice of Gaussian surface.", "Only when the Gaussian surface is an equipotential surface.",
       r"Only when \(|\vec{E}|\) = constant on the surface.",
       r"Only when the Gaussian surface is an equipotential surface and \(|\vec{E}|\) is constant on the surface."),
  ["D"],
  p(r"\(\oint \vec{E} \cdot d\vec{s} = \frac{Q}{\varepsilon_0}\)",
    r"\(\vec{E} \perp d\vec{s}\) and \(|\vec{E}|\) is constant then",
    r"\(E\int ds = \frac{Q}{\varepsilon_0}\)",
    r"\(EA = \frac{Q}{\varepsilon_0}\)",
    "Option (4) is the correct answer."))

q(17, "Thermodynamics",
  p(r"A thermodynamic cycle <i>xyzx</i> is shown on a V-T diagram.",
    img(17, 7, (190, 1054, 350, 1220), "V-T diagram of the cycle: x to y along an inclined straight line (its extension drawn dashed to the origin), y to z horizontally to the left, z to x vertically downwards"),
    "The P-V diagram that best describes this cycle is : (Diagrams are schematic and not to scale)"),
  opts(img(17, 7, (213, 1244, 370, 1415), "P-V diagram: x to y horizontally to the right, y to z vertically down, z back to x along a curve"),
       img(17, 7, (428, 1244, 590, 1415), "P-V diagram: x to y along a falling straight line, y to z horizontally to the left, z to x vertically up"),
       img(17, 7, (643, 1244, 805, 1415), "P-V diagram: z to x horizontally to the left, x to y along a curve downwards, y to z vertically up"),
       img(17, 7, (860, 1244, 1020, 1415), "P-V diagram: x to y vertically down, y to z horizontally to the right, z to x along a rising straight line")),
  ["A"],
  p("For process x \\(\\rightarrow\\) y: pressure = constant",
    "For process y \\(\\rightarrow\\) z: volume = constant",
    "For process z \\(\\rightarrow\\) x: temp = constant",
    "Option (1) is the correct answer."))

at(8)

q(18, "Mechanical Properties of Fluids",
  p("A leak proof cylinder of length 1m, made of a metal which has very low coefficient of expansion is floating vertically in water at 0°C such that is its height above the water surface is 20 cm. When the temperature of water is increased to 4°C, the height of the cylinder above the water surface becomes 21 cm. The density of water at T = 4°C, relative to the density at T = 0°C is close to :"),
  opts("1.26", "1.03", "1.01", "1.04"),
  ["C"],
  p("In both cases weight of the cylinder is balanced by buoyant force exerted by liquid.",
    r"Case - 1 &nbsp; \(\rho_{\ell,0^\circ C}(100 - 20) \times g = mg\)",
    r"Case - 2 &nbsp; \(\rho_{\ell,4^\circ C}(100 - 21)g = mg\)",
    r"\(\Rightarrow \frac{\rho_{\ell,4^\circ C}}{\rho_{\ell,0^\circ C}} = \frac{80}{79} = 1.01\)"))

q(19, "System of Particles and Rotational Motion",
  p(r"The coordinates of centre of mass of a uniform flag shaped lamina (thin flat plate) of mass 4 kg. (The coordinates of the same are shown in figure) are :",
    img(19, 8, (490, 640, 740, 905), "an inverted L-shaped (flag) plate with corner coordinates (0, 3), (2, 3), (2, 2), (1, 2), (1, 0) and (0, 0)")),
  opts("(1.25 m, 1.50 m)", "(0.75 m, 1.75 m)", "(0.75 m, 0.75 m)", "(1 m, 1.75 m)"),
  ["B"],
  p("Mass of both part are equal as their areas are equal.",
    r"\(x_{cm} = \frac{m \times 0.5 + m \times 1}{2m} = 0.75\)",
    r"\(y_{cm} = \frac{m \times 1 + m \times 2.5}{2m} = 1.75\)",
    img(19, 8, (185, 1085, 410, 1405), "the flag split into Part 2, a wide rectangle on top with its centre marked at (1, 2.5), and Part 1, a narrow rectangle below its left half with its centre marked at (0.5, 1)")))

at(9)

q(20, "Mechanical Properties of Fluids",
  p(r"Consider a solid sphere of radius R and mass density \(\rho(r) = \rho_0\left(1 - \frac{r^2}{R^2}\right)\), \(0 \lt r \le R\). The minimum density of a liquid in which it will float is :"),
  opts(r"\(\frac{2\rho_0}{5}\)", r"\(\frac{2\rho_0}{3}\)", r"\(\frac{\rho_0}{5}\)", r"\(\frac{\rho_0}{3}\)"),
  ["A"],
  p(img(20, 9, (185, 295, 360, 485), "a sphere with a thin concentric shell of radius r and thickness dr marked"),
    "Weight of the sphere = Buoyant force",
    "Mass of sphere",
    r"\(\int dm = \int_0^R \rho_0\left(1 - \frac{r^2}{R^2}\right)4\pi r^2\,dr\)",
    r"\(M = \rho_0\frac{8\pi R^3}{15}\)",
    r"\(\rho_0\frac{8\pi R^3}{15}g = \rho_\ell\frac{4}{3}\pi R^3 g\)",
    r"\(\rho_\ell = \frac{2\rho_0}{5}\)"))

q(21, "Current Electricity",
  p(r"Four resistances of \(15\Omega\), \(12\Omega\), \(4\Omega\) and \(10\Omega\) respectively in cyclic order to form Wheatstone's network. The resistance that is to be connected in parallel with the resistance of \(10\Omega\) to balance the network is _______ \(\Omega\) :"),
  [],
  {"value": 10, "tolerance": 0},
  p(img(21, 9, (185, 905, 520, 1135), "Wheatstone bridge with arms 15 ohm and 12 ohm on top, 10 ohm and 4 ohm at the bottom, a galvanometer G between the middle junctions, and an extra resistance R connected in parallel across the 10 ohm arm"),
    r"Equivalent of \(10\,\Omega\) and \(R\,\Omega\)",
    r"\(R_{eq} = \frac{10R}{10 + R}\)",
    "For Balancing",
    r"\(\frac{15}{\frac{10R}{10 + R}} = \frac{12}{4}\)",
    r"\(\Rightarrow 50 + 5R = 10R\)",
    r"\(\Rightarrow R = 10\,\Omega\)"))

at(10)

q(22, "Ray Optics and Optical Instruments",
  p(r"A point object in air is in front of the curved surface of a plano-convex lens. The radius of curvature of the curved surface is 30 cm and the refractive index of the lens material is 1.5, then the focal length of the lens (in cm) is __________ :"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(\frac{1}{f} = (\mu - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{\infty} - \frac{1}{-30}\right)\)",
    r"\(f = 60\) cm",
    img(22, 10, (185, 360, 330, 590), "a plano-convex lens with its flat face on the left and curved face on the right, with an arrow pointing into the lens labelled mu = 1.5")))

q(23, "Waves",
  p(r"A one metre long (both ends open) organ pipe is kept in a gas that has double the density of air at STP. Assuming the speed of sound in air at STP is 300 m/s, the frequency difference between the fundamental and second harmonic of this pipe is _________ Hz."),
  [],
  {"value": 106, "tolerance": 0},
  p(r"Velocity of sound \(v = \sqrt{\frac{\beta}{\rho}}\)",
    r"\(\frac{v_{air}}{v_{gas}} = \sqrt{\frac{\rho_{gas}}{\rho_{air}}} = \sqrt{2}\)",
    r"\(v_{gas} = \frac{300}{\sqrt{2}}\)",
    r"Diff between \(2^{nd}\) and fundamental freq \(= \frac{v}{2L}\)",
    r"\(V = \frac{300}{2\sqrt{2}} = 106.02\)"))

q(24, "Motion in a Plane",
  p(r"A particle is moving along the x-axis with its coordinate with time 't' given by \(x(t) = 10 + 8t - 3t^2\). Another particle is moving along the y-axis with its coordinate as a function of time given by \(y(t) = 5 - 8t^3\). At t = 1s, the speed of the second particle as measured in the frame of the first particle is given as \(\sqrt{v}\). Then v (in m/s) is ________ ."),
  [],
  {"value": 580, "tolerance": 0},
  p(r"\(x = 10 + 8t - 3t^2\)",
    r"\(y = 5 - 8t^3\)",
    r"\(v_x = 8 - 6t\) ; \(v_y = -24t^2\)",
    r"at t = 1 &nbsp; \(v_x = 2\hat{i}\) m/s ; \(v_y = -24\hat{j}\) m/s",
    r"\(v_{y,x} = -24\hat{j} - 2\hat{i}\)",
    r"\(|\vec{v}| = \sqrt{24^2 + 2^2} = \sqrt{580} = \sqrt{v}\)",
    r"\(v = 580\)"),
  status="NEEDS_REVIEW",
  note="The source's answer key reads \"580, Answer not match\" (its own working gives 580, consistent with the printed answer). The working prints v_y = -2 i at t = 1, a typo for -24 j, corrected here. The official NTA key should be checked.",
  key="Career Point answer key: 580 (marked \"Answer not match\")")

at(11)

q(25, "Work, Energy and Power",
  p(r"A body A, of mass m = 0.1 kg has an initial velocity of \(3\hat{i}\ \text{ms}^{-1}\). It collides elastically with another body, B of the same mass which has an initial velocity of \(5\hat{j}\ \text{ms}^{-1}\). After collision, A moves with a velocity \(\vec{v} = 4(\hat{i} + \hat{j})\). The energy of B after collision is written as \(\frac{x}{10}\) J. The value of x is ________."),
  [],
  {"value": 1, "tolerance": 0},
  p("Collision is elastic thus energy is conserved.",
    r"\(\frac{1}{2} \times 0.1 \times 3^2 + \frac{1}{2} \times 0.1 \times 5^2 = \frac{1}{2} \times 0.1 \times (4\sqrt{2})^2 + KE_B\)",
    r"\(KE_B = \left(\frac{9}{2} + \frac{25}{2} - \frac{32}{2}\right) \times 0.1\)",
    r"\(KE_B = 0.1\) J",
    r"\(\Rightarrow x = 1\)"),
  status="NEEDS_REVIEW",
  note="The source's answer key reads \"1, Answer not match\"; its own working gives 1, consistent with the printed answer. The official NTA key should be checked.",
  key="Career Point answer key: 1 (marked \"Answer not match\")")

paper.save()
