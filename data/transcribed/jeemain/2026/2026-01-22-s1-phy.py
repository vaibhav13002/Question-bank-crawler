"""22 Jan 2026 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 12-25)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(26, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass 5 kg and radius 10 cm is kept in contact with another solid sphere of mass 10 kg and radius 20 cm. The moment of inertia of this pair of spheres about the tangent passing through the point of contact is ______ \(\text{kg.m}^2\)."),
  opts("0.36", "0.72", "0.18", "0.63"),
  ["D"],
  p(r"\(I = \frac{7}{5}\left[m_1R_1^2 + m_2R_2^2\right] = \frac{7}{5}\left[5(10)^2 + 10 \times (20)^2\right] \times 10^{-4}\)",
    r"\(I = 63 \times 10^{-2}\ \text{kg m}^2 = 0.63\ \text{kg m}^2\)"))

q(27, "Atoms",
  p(r"7.9 MeV \(\alpha\)-particle scatters from a target material of atomic number 79. From the given data the estimated diameter of nuclei of the target material is (approximately) ______ m.",
    r"\(\left[\frac{1}{4\pi\varepsilon_0} = 9 \times 10^{9}\ \text{N m}^2/\text{C}^2\ \text{and electron charge} = 1.6 \times 10^{-19}\ \text{C}\right]\)"),
  opts(r"\(5.76 \times 10^{-14}\)", r"\(1.44 \times 10^{-13}\)", r"\(2.88 \times 10^{-14}\)", r"\(1.69 \times 10^{-12}\)"),
  ["A"],
  p("By mechanical energy conservation",
    img(27, 12, (185, 1013, 562, 1142), "alpha particle of charge 2e approaching the target nucleus of charge Ze"),
    r"\((ME)_i = (ME)_f\)",
    r"\(PE_i + KE_i = PE_f + KE_f\)",
    r"\(0 + 7.9 \times 10^{6} \times 1.6 \times 10^{-19} = \frac{k(2e)(Ze)}{r} + 0\)",
    r"\(r = \frac{9 \times 10^{9} \times 2 \times \left(1.6 \times 10^{-19}\right)^2 \times 79}{7.9 \times 10^{6} \times 1.6 \times 10^{-19}} = 2.88 \times 10^{-14}\ \text{m}\)",
    r"For diameter \(\Rightarrow D = 2r = 5.76 \times 10^{-14}\) m"))

at(13)

q(28, "Electric Charges and Fields",
  p(r"Six point charges are kept \(60^\circ\) apart from each other on the circumference of a circle of radius R as shown in figure. The net electric field at the centre of the circle is ______. (\(\varepsilon_0\) is permittivity of free space)",
    img(28, 13, (490, 178, 732, 382), "six charges on a circle of radius R: +Q at the top and bottom, +Q at 30 and -30 degrees, +Q at 210 degrees and -Q at 150 degrees")),
  opts(r"\(-\frac{5Q}{8\pi\varepsilon_0R^2}\left(\hat{i} + \sqrt{3}\hat{j}\right)\)", r"\(-\frac{Q}{4\pi\varepsilon_0R^2}\left(\sqrt{3}\hat{i} - \hat{j}\right)\)",
       r"\(-\left(\frac{5Q}{8\pi\varepsilon_0R^2}\right)\left(\hat{i} - 3\hat{j}\right)\)", r"\(\frac{Q}{4\pi\varepsilon_0R^2}\left(\sqrt{3}\hat{i} - \hat{j}\right)\)"),
  ["B"],
  p(r"Let \(\frac{KQ}{r^2} = E_0\)",
    img(28, 13, (185, 543, 392, 862), "fields at the centre: opposite pairs cancel, leaving 2E0 at 30 degrees above the negative x-axis"),
    r"\(\vec{E}_{net} = 2E_0\cos 30^\circ\left(-\hat{i}\right) + 2E_0\sin 30^\circ\left(\hat{j}\right)\)",
    r"\(= \frac{2kQ}{r^2}\left[\frac{\sqrt{3}}{2}\left(-\hat{i}\right) + \frac{1}{2}\hat{j}\right] = \frac{-Q}{4\pi\varepsilon_0r^2}\left(\sqrt{3}\hat{i} - \hat{j}\right)\)"))

q(29, "Electromagnetic Induction",
  p(r"XPQY is a vertical smooth long loop having a total resistance R where PX is parallel to QY and separation between them is \(l\). A constant magnetic field B perpendicular to the plane of the loop exists in the entire space. A rod CD of length L (\(L > l\)) and mass m is made to slide down from rest under the gravity as shown in figure. The terminal speed acquired by the rod is ______ m/s. (g = acceleration due to gravity)",
    img(29, 13, (530, 1140, 692, 1307), "vertical rails PX and QY a distance l apart joined by resistance R at the top, rod CD of length L sliding down")),
  opts(r"\(\frac{2mgR}{B^2\ell^2}\)", r"\(\frac{8mgR}{B^2\ell^2}\)", r"\(\frac{2mgR}{B^2L^2}\)", r"\(\frac{mgR}{B^2\ell^2}\)"),
  ["D"],
  p(img(29, 14, (185, 133, 467, 442), "rod on the rails in field B, and its equivalent circuit with emf e = B v l"),
    "at equilibrium (Or for terminal velocity)",
    r"\(mg = iB\ell \Rightarrow mg = \left(\frac{Bv\ell}{R}\right)B\ell\)",
    r"\(V = \frac{mgR}{B^2\ell^2}\)"))

at(14)

q(30, "Gravitation",
  p("The escape velocity from a spherical planet A is 10 km/s. The escape velocity from another planet B whose density and radius are 10% of those of planet A, is ______ m/s."),
  opts("1000", r"\(200\sqrt{5}\)", r"\(100\sqrt{10}\)", r"\(1000\sqrt{2}\)"),
  ["C"],
  p(r"\(V_e = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2G \times \rho \times \frac{4\pi R^3}{3}}{R}} \Rightarrow V_e \propto \sqrt{\rho} \times R\)",
    r"\(\frac{(V_e)_B}{(V_e)_A} = \sqrt{\frac{\rho_B}{\rho_A}} \times \frac{R_B}{R_A} = \sqrt{\frac{0.1\rho_A}{\rho_A}} \times \left(\frac{0.1R_A}{R_A}\right)\)",
    r"\(\frac{(V_e)_B}{(V_e)_A} = \frac{1}{10} \times \frac{1}{\sqrt{10}}\)",
    r"\((V_e)_B = \frac{10 \times 1000}{10\sqrt{10}} = 100\sqrt{10}\) m/sec"))

q(31, "Current Electricity",
  p(r"A meter bridge with two resistances \(R_1\) and \(R_2\) as shown in figure was balanced (null point) at 40 cm from the point P. The null point changed to 50 cm from the point P, when \(16\ \Omega\) resistance is connected in parallel to \(R_2\). The values of resistances \(R_1\) and \(R_2\) are ______.",
    img(31, 14, (500, 1128, 747, 1307), "meter bridge: R1 and R2 in the gaps, jockey S to point Q on wire PR, cell V")),
  opts(r"\(R_2 = 16\ \Omega, R_1 = \frac{16}{3}\ \Omega\)", r"\(R_2 = 4\ \Omega, R_1 = \frac{4}{3}\ \Omega\)",
       r"\(R_2 = 8\ \Omega, R_1 = \frac{16}{3}\ \Omega\)", r"\(R_2 = 12\ \Omega, R_1 = \frac{12}{3}\ \Omega\)"),
  ["C"],
  p(img(31, 15, (185, 158, 457, 572), "balance at 40 : 60, then at 50 : 50 with 16 ohm across R2"),
    r"\(\frac{R_1}{R_2} = \frac{40}{60} = \frac{2}{3}\) ...(1)",
    r"\(\frac{R_1}{\left(\frac{R_2 \times 16}{R_2 + 16}\right)} = \frac{50}{50} \Rightarrow R_1 = \frac{16R_2}{16 + R_2}\) ...(2)",
    r"\(\frac{2}{3}R_2 = \frac{16R_2}{16 + R_2}\)",
    r"\(\frac{32}{3} + \frac{2R_2}{3} = 16\)",
    r"\(\frac{2R_2}{3} = 16 - \frac{32}{3} = \frac{16}{3}\)",
    r"\(R_2 = 8\ \Omega\)",
    r"By equation (1) \(R_1 = \frac{2}{3}R_2 = \frac{16}{3}\ \Omega\)"))

at(15)

q(32, "Motion in a Plane",
  p(r"A projectile is thrown upward at an angle \(60^\circ\) with the horizontal. The speed of the projectile is 20 m/s when its direction of motion is \(45^\circ\) with the horizontal. The initial speed of the projectile is ______ m/s."),
  opts(r"\(40\sqrt{2}\)", "40", r"\(20\sqrt{3}\)", r"\(20\sqrt{2}\)"),
  ["D"],
  p(img(32, 15, (185, 1218, 442, 1370), "projectile launched at 60 degrees, velocity 20 at 45 degrees with horizontal component 20/root 2"),
    r"\(u\cos 60^\circ = \frac{20}{\sqrt{2}}\)",
    r"\(\frac{u}{2} = \frac{20}{\sqrt{2}} \Rightarrow u = \frac{40}{\sqrt{2}} = 20\sqrt{2}\) m/s"))

at(16)

q(33, "Mechanical Properties of Fluids",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Pressure of fluid is exerted only on a solid surface in contact as the fluid-pressure does not exist everywhere in a still fluid.",
    "<strong>Statement II:</strong> Excess potential energy of the molecules on the surface of a liquid, when compared to interior, results in surface tension.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true", "Statement I is false but Statement II is true"),
  ["D"],
  p("According to pascal's law pressure at any point in liquid at rest is same in all direction.",
    "It exist at every point in the liquid not just at boundaries. So statement (1) is false.",
    "For interior molecule net cohesive forces are zero statement (2) is correct."))

q(34, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Find the correct combination of A, B, C and D inputs which can cause the LED to glow.",
    img(34, 16, (475, 783, 752, 972), "A and B each through a NOR gate with tied inputs into a NAND gate; C and D into a NOR gate; LED with resistor between the two outputs")),
  opts("0100", "0011", "1000", "1101"),
  ["D"],
  p(img(34, 16, (185, 1078, 462, 1297), "the circuit with the NAND output P and the NOR output Q on either side of the LED"),
    "LED will glow in forward biasing :",
    "P higher potential - 1",
    "Q lower potential - 0",
    r"\(P = \overline{\overline{A} \cdot \overline{B}} = A + B\), \(Q = \overline{C + D}\)",
    "For 1101: P = 1 + 1 = 1 and Q = NOR(0, 1) = 0, so the LED glows."),
  note="The source solution stops at 'Q lower potential - 0'; the last two lines are added to complete it.")

at(17)

q(35, "Gravitation",
  p(r"Net gravitational force at the centre of a square is found to be \(F_1\) when four particles having mass M, 2M, 3M and 4M are placed at the four corners of the square as shown in figure and it is \(F_2\) when the positions of 3M and 4M are interchanged. The ratio \(\frac{F_1}{F_2}\) is \(\frac{\alpha}{\sqrt{5}}\). The value of \(\alpha\) is ______.",
    img(35, 17, (510, 236, 712, 374), "square with 4M top-left, 3M top-right, M bottom-left, 2M bottom-right")),
  opts("2", "3", "1", r"\(2\sqrt{5}\)"),
  ["A"],
  p("Initial configuration",
    img(35, 17, (185, 463, 412, 702), "forces on m0 at the centre in the first arrangement, and their resultant along the two diagonals"),
    r"\(F = 2\sqrt{2}\frac{Gmm_0}{r^2}\)",
    "New configuration",
    img(35, 17, (185, 783, 412, 1017), "forces on m0 at the centre after interchanging 3M and 4M"),
    r"\(F' = \sqrt{10}\frac{Gmm_0}{r^2} \Rightarrow \frac{F}{F'} = 2\sqrt{2} \cdot \frac{1}{\sqrt{10}} = \frac{2}{\sqrt{5}}\)",
    r"\(\therefore \alpha = 2\)"))

q(36, "Nuclei",
  p(r"The minimum frequency of photon required to break a particle of mass 15.348 amu into \(4\alpha\) particles is ______ kHz.",
    r"[mass of He nucleus = 4.002 amu, 1 amu \(= 1.66 \times 10^{-27}\) kg, \(h = 6.6 \times 10^{-34}\) J.s and \(c = 3 \times 10^{8}\) m/s ]"),
  opts(r"\(9 \times 10^{19}\)", r"\(9 \times 10^{20}\)", r"\(14.94 \times 10^{20}\)", r"\(14.94 \times 10^{19}\)"),
  ["D"],
  p(r"\(h\nu = (4 \times 4.002 - 15.348) \times 1.66 \times 10^{-27} \times \left(3 \times 10^{8}\right)^2\)",
    r"\(\nu = 14.94 \times 10^{19}\) kHz"))

at(18)

q(37, "Kinetic Theory",
  p(r"A cylindrical tube AB of length \(\ell\), closed at both ends contains an ideal gas of 1 mol having molecular weight M. The tube is rotated in a horizontal plane with constant angular velocity \(\omega\) about an axis perpendicular to AB and passing through the edge at end A, as shown in the figure. If \(P_A\) and \(P_B\) are the pressures at A and B respectively, then (Consider the temperature is same at all points in the tube)",
    img(37, 18, (480, 219, 747, 332), "tube AB of length l rotating with angular velocity omega about an axis through A")),
  opts(r"\(P_B = P_A\exp\left(M\omega^2\ell^2/2RT\right)\)", r"\(P_B = P_A\)",
       r"\(P_B = P_A\exp\left(M\omega^2\ell^2/3RT\right)\)", r"\(P_B = P_A\exp\left(M\omega^2\ell^2/RT\right)\)"),
  ["A"],
  p(img(37, 18, (185, 438, 457, 577), "element dx of gas at distance x with pressures P and P + dP on its faces, centripetal acceleration omega^2 x"),
    r"\(A\left[(P + dP) - P\right] = (dm)\left(\omega^2x\right)\)",
    r"\(dP = \frac{(dm)}{A}\omega^2x = \frac{(\rho)(A)(dx)\omega^2x}{A}\)",
    r"also \([PM = \rho RT]\) \(\Rightarrow \rho = \frac{PM}{RT}\)",
    r"\(dP = \left(\frac{PM}{RT}\right)\omega^2x\,dx\)",
    r"\(\int_{P_A}^{P_B}\frac{dP}{P} = \frac{\omega^2M}{RT}\int_0^{\ell}x\,dx\)",
    r"\(\ln\left(\frac{P_B}{P_A}\right) = \frac{\omega^2\ell^2M}{2RT}\)",
    r"\(P_B = P_Ae^{\frac{M\omega^2\ell^2}{2RT}}\)"))

q(38, "Thermal Properties of Matter",
  p(r"Rods x and y of equal dimensions but of different materials are joined as shown in figure. Temperatures of end points A and F are maintained at \(100^\circ\)C and \(40^\circ\)C respectively. Given the thermal conductivity of rod x is three times of that of rod y, the temperature at junction points B and E are (close to) :",
    img(38, 18, (470, 1207, 762, 1347), "A-B rod x, B-C-E rods y, B-D-E rods x, E-F rod y")),
  opts(r"\(89^\circ\)C and \(73^\circ\)C respectively", r"\(80^\circ\)C and \(60^\circ\)C respectively",
       r"\(80^\circ\)C and \(70^\circ\)C respectively", r"\(60^\circ\)C and \(45^\circ\)C respectively"),
  ["A"],
  p(r"Let \(\left[R = \frac{\ell}{3KA}\right]\)",
    img(38, 19, (185, 203, 642, 387), "thermal resistances: R from A to B, 3R and 3R in parallel with R and R between B and E, 3R from E to F; total 11R/2"),
    r"\(H = \frac{100 - 40}{\frac{11R}{2}}\) ...(1)",
    r"\(H = \frac{100 - T_B}{R}\) ...(2)",
    r"\(H = \frac{T_E - 40}{3R}\) ...(3)",
    r"using (1) and (2): \(120 = 1100 - 11T_B\)",
    r"\(T_B = 89^\circ\)C",
    r"using (1) and (3): \(T_E = 73^\circ\)C"),
  note="Corrected source typo in the working: '120 = 1100 − 11 T_A' is 11 T_B.")

at(19)

q(39, "Ray Optics and Optical Instruments",
  p(r"A thin convex lens of focal length 5 cm and a thin concave lens of focal length 4 cm are combined together (without any gap) and this combination has magnification \(m_1\) when an object is placed 10 cm before the convex lens. Keeping the positions of convex lens and object undisturbed a gap of 1 cm is introduced between the lenses by moving the concave lens away, which lead to a change in magnification of total lens system to \(m_2\). The value of \(\left|\frac{m_1}{m_2}\right|\) is ______."),
  opts(r"\(\frac{5}{9}\)", r"\(\frac{5}{27}\)", r"\(\frac{3}{2}\)", r"\(\frac{25}{27}\)"),
  [],
  p("None of the given options are correct.",
    "Initial configuration :",
    img(39, 19, (185, 1141, 387, 1252), "object 10 cm from the convex (+5 cm) lens in contact with the concave (-4 cm) lens"),
    r"\(\frac{1}{f} = \frac{1}{5} - \frac{1}{4} = -\frac{1}{20}\), \(f = -20\) cm, \(u = -10\) cm",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f} \Rightarrow v = \frac{uf}{u + f}\)",
    r"\(m_1 = \frac{v}{u} = \frac{f}{u + f} = \frac{-20}{-10 - 20} = +\frac{2}{3}\)",
    "New configuration :",
    img(39, 20, (185, 243, 412, 407), "the concave lens moved 1 cm away from the convex lens"),
    r"I<sup>st</sup> refraction: \(u = -10\) cm, \(f = 5\) cm, \(v = \frac{uf}{u + f} = +10\) cm, \(m = -1\)",
    r"2<sup>nd</sup> refraction: \(u = +9\) cm, \(f = -4\) cm, \(m' = \frac{f}{u + f} = \frac{-4}{5}\)",
    r"\(m_2 = mm' = (-1)\left(\frac{-4}{5}\right) = \frac{4}{5}\)",
    r"\(\frac{m_1}{m_2} = \frac{2}{3} \times \frac{5}{4} = \frac{5}{6}\)"),
  status="DROPPED",
  note="Dropped by JEE: the answer 5/6 is not among the options.")

at(20)

q(40, "Ray Optics and Optical Instruments",
  p(r"Consider an equilateral prism (refractive index \(\sqrt{2}\)). A ray of light is incident on its one surface at a certain angle i. If the emergent ray is found to graze along the other surface then the angle of refraction at the incident surface is close to ______."),
  opts(r"\(15^\circ\)", r"\(20^\circ\)", r"\(40^\circ\)", r"\(30^\circ\)"),
  ["A"],
  p(r"Equilateral prism. \(A = 60^\circ\)",
    img(40, 20, (185, 1050, 467, 1240), "ray through an equilateral prism with r1 at the first face and grazing emergence e = pi/2 at the second"),
    r"\(\mu\sin r_2 = 1 \cdot \sin e = 1\)",
    r"\(\sin r_2 = \frac{1}{\mu} = \frac{1}{\sqrt{2}}\)",
    r"\(r_2 = 45^\circ\)",
    r"\(\therefore r_1 = A - r_2 = 15^\circ\)"))

at(21)

q(41, "Thermodynamics",
  p(r"The volume of an ideal gas increases 8 times and temperature becomes \((1/4)^{\text{th}}\) of initial temperature during a reversible change. If there is no exchange of heat in this process (\(\Delta Q = 0\)) then identify the gas from the following options (Assuming the gases given in the options are ideal gases) :"),
  opts(r"\(\mathrm{CO_2}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{NH_3}\)", "He"),
  ["D"],
  p(r"\(PV^\gamma =\) constant",
    r"\(TV^{\gamma - 1} =\) constant",
    r"\(TV^{\gamma - 1} = \left(\frac{T}{4}\right)(8V)^{(\gamma - 1)}\)",
    r"\(4 = 8^{(\gamma - 1)}\)",
    r"\(2^2 = 2^{3\gamma - 3}\)",
    r"\(2 = 3(\gamma - 1)\)",
    r"\(\gamma = \frac{5}{3}\)",
    "Gas is a monoatomic gas. Answer is He."))

q(42, "Electrostatic Potential and Capacitance",
  p(r"Electric field in a region is given by \(\vec{E} = Ax\hat{i} + By\hat{j}\), where \(A = 10\ \text{V/m}^2\) and \(B = 5\ \text{V/m}^2\). If the electric potential at a point (10, 20) is 500 V, then the electric potential at origin is ______ V."),
  opts("1000", "500", "2000", "0"),
  ["C"],
  p(r"\(\vec{E} = 10x\hat{i} + 5y\hat{j}\)",
    r"\(V_{at(10,20)} = 500\) V",
    r"\(\Delta V = -\int\vec{E} \cdot d\vec{r}\)",
    r"\(500 - V_0 = -\int_{(0,0)}^{(10,20)}\left(10x\hat{i} + 5y\hat{j}\right) \cdot \left(dx\hat{i} + dy\hat{j}\right)\)",
    r"\(500 - V_0 = -\left[5x^2 + \frac{5y^2}{2}\right]_{(0,0)}^{(10,20)}\)",
    r"\(V_0 - 500 = \left(500 + 5 \times \frac{400}{2}\right) - (0 - 0)\)",
    r"\(V_0 - 500 = 500 + 1000\)",
    r"\(V_0 = 2000\) V"))

q(43, "Electric Charges and Fields",
  p(r"A simple pendulum has a bob with mass m and charge q. The pendulum string has negligible mass. When a uniform and horizontal electric field \(\vec{E}\) is applied, the tension in the string changes. The final tension in the string, when pendulum attains an equilibrium position is ______. (g : acceleration due to gravity)"),
  opts(r"\(mg - qE\)", r"\(mg + qE\)", r"\(\sqrt{m^2g^2 + q^2E^2}\)", r"\(\sqrt{m^2g^2 - q^2E^2}\)"),
  ["C"],
  p(img(43, 22, (185, 158, 397, 312), "bob in equilibrium at angle theta with tension T, weight mg and electric force qE"),
    r"\(T = \sqrt{(qE)^2 + (mg)^2}\)"))

at(22)

q(44, "Units and Measurement",
  p("Match the LIST-I with LIST-II",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>A.</td><td>Spring constant</td><td>I.</td><td>\(\mathrm{ML^2T^{-2}K^{-1}}\)</td></tr>"
    r"<tr><td>B.</td><td>Thermal conductivity</td><td>II.</td><td>\(\mathrm{ML^0T^{-2}}\)</td></tr>"
    r"<tr><td>C.</td><td>Boltzmann constant</td><td>III.</td><td>\(\mathrm{ML^2T^{-3}A^{-2}}\)</td></tr>"
    r"<tr><td>D.</td><td>Inductive reactance</td><td>IV.</td><td>\(\mathrm{MLT^{-3}K^{-1}}\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-I, C-IV, D-III", "A-I, B-IV, C-II, D-III", "A-III, B-II, C-IV, D-I", "A-II, B-IV, C-I, D-III"),
  ["D"],
  p(r"(A) \(F = Kx\): \(\left[\mathrm{MLT^{-2}}\right] = [K][L]\) \(\Rightarrow [K] = \mathrm{ML^0T^{-2}}\)",
    r"(B) Thermal conductivity: \(\frac{dQ}{dt} = \frac{kA}{\ell}\Delta T\) \(\Rightarrow \mathrm{ML^2T^{-3}} = \frac{[k]\mathrm{L^2K}}{\mathrm{L}}\) \(\Rightarrow [k] = \mathrm{MLT^{-3}K^{-1}}\)",
    r"(C) Boltzmann constant: \([K] = \mathrm{ML^2T^{-2}K^{-1}}\)",
    r"(D) Inductive reactance: \(\frac{[V]}{[I]} = \frac{\mathrm{ML^2T^{-3}A^{-1}}}{\mathrm{A}} = \mathrm{ML^2T^{-3}A^{-2}}\)"))

q(45, "Electromagnetic Induction",
  p(r"Three identical coils \(C_1\), \(C_2\) and \(C_3\) are closely placed such that they share a common axis. \(C_2\) is exactly midway. \(C_1\) carries current I in anti-clockwise direction while \(C_3\) carries current I in clockwise direction. An induced current flows through \(C_2\) will be in clockwise direction when"),
  opts(r"\(C_1\) and \(C_3\) move with equal speeds away from \(C_2\)", r"\(C_1\) moves towards \(C_2\) and \(C_3\) moves away from \(C_2\)",
       r"\(C_1\) moves away from \(C_2\) and \(C_3\) moves towards \(C_2\)", r"\(C_1\) and \(C_3\) move with equal speeds towards \(C_2\)"),
  ["B"],
  p(img(45, 23, (225, 150, 442, 307), "coaxial coils C1, C2, C3 with currents I in opposite senses in C1 and C3"),
    "Magnetic field through the coil is",
    r"\(\vec{B} = \left(B_{C_3} - B_{C_1}\right)\hat{i}\)",
    r"\(\phi = \left(B_{C_3} - B_{C_1}\right)A\)",
    r"\(\varepsilon = \frac{-d\phi}{dt}\)",
    "Find the direction according to Lenz's law",
    "If coil move away then magnetic field decreases &amp; vice versa"),
  note="Corrected source typo: the solution writes B_C2 − B_C1 for the field through C2, which is B_C3 − B_C1.")

at(23)

q(46, "Waves",
  p(r"Two loudspeakers (\(L_1\) and \(L_2\)) are placed with a separation of 10 m, as shown in figure. Both speakers are fed with an audio input signal of same frequency with constant volume. A voice recorder, initially at point A, at equidistance to both loud speakers, is moved by 25 m along the line AB while monitoring the audio signal. The measured signal was found to undergo 10 cycles of minima and maxima during the movement. The frequency of the input signal is ______ Hz",
    r"(Speed of sound in air is 324 m/s and \(\sqrt{5} = 2.23\) )",
    img(46, 23, (465, 768, 757, 977), "speakers L1 and L2 10 m apart, line AB 40 m away, A level with their midpoint, B 25 m from A")),
  [], {"value": 600, "tolerance": 0},
  p(img(46, 23, (185, 1038, 482, 1270), "paths L1B and L2B: L1 is 20 m below B and L2 30 m below B, both 40 m away horizontally"),
    r"Point B will \(10^{\text{th}}\) maxima",
    r"\(\Delta x = L_2B - L_1B\)",
    r"\(L_1B = \sqrt{20^2 + 40^2} = 20\sqrt{5}\ \text{m} = 44.6\ \text{m}\)",
    r"\(L_2B = \sqrt{40^2 + 30^2} = 50\) m",
    r"\(\Delta x = 50 - 44.6 = 5.4\) m",
    r"\(\Delta x = n\lambda \Rightarrow 5.4 = 10 \times \lambda \Rightarrow \lambda = 0.54\) m",
    r"\(V = f\lambda \Rightarrow f = \frac{324}{0.54} = 600\) Hz"))

at(24)

q(47, "Electromagnetic Waves",
  p(r"The electric field of a plane electromagnetic wave, travelling in an unknown non-magnetic medium is given by, \(E_y = 20\sin\left(3 \times 10^{6}x - 4.5 \times 10^{14}t\right)\) V/m (where x, t and other values have S.I. units). The dielectric constant of the medium is ______. (speed of light in free space is \(3 \times 10^{8}\) m/s )"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(n = \frac{C}{V}\)",
    r"\(V = \frac{\omega}{k} = \frac{4.5 \times 10^{14}}{3 \times 10^{6}} = \frac{3}{2} \times 10^{8}\)",
    r"\(n = 2\)",
    r"\(n = \sqrt{\mu_r\varepsilon_r}\) (\(\mu_r = 1\))",
    r"\(2 = \sqrt{\varepsilon_r} \Rightarrow \varepsilon_r = 4\)"))

q(48, "Ray Optics and Optical Instruments",
  p("A parallel beam of light travelling in air (refractive index 1.0) is incident on a convex spherical glass surface of radius of curvature 50 cm. Refractive index of glass is 1.5. The rays converge to a point at a distance x cm from the centre of the curvature of the spherical surface. The value of x is ______ cm."),
  [], {"value": 100, "tolerance": 0},
  p(img(48, 24, (225, 1030, 552, 1190), "parallel rays from air refracted at a convex glass surface of radius 50 cm, converging at distance v"),
    r"\(\frac{\mu_2}{v} - \frac{\mu_1}{u} = \frac{\mu_2 - \mu_1}{R} \Rightarrow \frac{1.5}{v} - \frac{1}{\infty} = \frac{1.5 - 1}{50}\)",
    r"\(V = 150\) cm",
    r"x \(\rightarrow\) measure from center",
    r"\(x = V - R = 150 - 50 = 100\) cm"))

at(25)

q(49, "System of Particles and Rotational Motion",
  p(r"A circular disc has radius \(R_1\) and thickness \(T_1\). Another circular disc made of the same material has radius \(R_2\) and thickness \(T_2\). If the moment of inertia of both discs are same and \(\frac{R_1}{R_2} = 2\) then \(\frac{T_1}{T_2} = \frac{1}{\alpha}\). The value of \(\alpha\) is ______."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(m_1 = \pi R_1^2T_1\rho\), \(m_2 = \pi R_2^2T_2\rho\)",
    r"\(I_1 = \frac{m_1R_1^2}{2}\), \(I_2 = \frac{m_2R_2^2}{2}\)",
    r"\(I_1 = I_2\)",
    r"\(\frac{\pi R_1^2T_1\rho R_1^2}{2} = \frac{\pi R_2^2T_2\rho R_2^2}{2} \Rightarrow \frac{T_1}{T_2} = \frac{1}{16}\)"),
  note="The source's sketch of the two discs is left out.")

q(50, "Electromagnetic Induction",
  p(r"Inductance of a coil with \(10^4\) turns is 10 mH and it is connected to a dc source of 10 V with internal resistance of \(10\ \Omega\). The energy density in the inductor when the current reaches \(\left(\frac{1}{e}\right)\) of its maximum value is \(\alpha\pi \times \frac{1}{e^2}\ \text{J/m}^3\). The value of \(\alpha\) is ______. \(\left(\mu_0 = 4\pi \times 10^{-7}\ \text{Tm/A}\right)\)."),
  [], {"value": 20, "tolerance": 0},
  p(r"\(L = 10 \times 10^{-3}\) H, \(N = 10^4\); the coil L in series with the 10 V source and \(10\ \Omega\)",
    r"\(I_0 = \frac{10}{10} = 1\) A (max current)",
    r"\(I = \frac{1}{e}\)",
    r"\(E_d = \frac{B^2}{2\mu_0}\)",
    r"\(B = \mu_0nI\)",
    r"\(L = \mu_0n^2\pi R^2\ell\)",
    r"\(E_d = \frac{\mu_0n^2I^2}{2} = \frac{4\pi \times 10^{-7} \times 10^{8} \times \frac{1}{e^2}}{2} = \frac{20\pi}{e^2}\)"),
  status="NEEDS_REVIEW",
  note="The coil's length (or turns per metre) is not given; the solution takes n = 10^4 turns per metre, which needs a coil 1 m long. The circuit sketch is written as text.")


paper.save()
