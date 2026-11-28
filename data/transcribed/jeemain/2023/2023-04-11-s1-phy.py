"""11 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Electromagnetic Waves",
  p(r"A transmitting antenna is kept on the surface of the earth. The minimum height of receiving antenna required to receive the signal in line of sight at 4 km distance from it is \(x \times 10^{-2}\) m. The value of x is _____. (Let, radius of earth R = 6400 km)"),
  opts("12.5", "1250", "125", "1.25"),
  ["C"],
  p(r"\(h = \frac{d^2}{2R} = 125 \times 10^{-2}\) m"))

q(32, "Magnetism and Matter",
  p(r"The free space inside a current carrying toroid is filled with a material of susceptibility \(2 \times 10^{-2}\). The percentage increase in the value of magnetic field inside the toroid will be :"),
  opts("1%", "0.2%", "0.1%", "2%"),
  ["D"],
  p(r"\(\frac{B_{\text{with material}}}{B_{\text{free space}}} = \frac{\mu}{\mu_0}\)",
    r"\(= \frac{\mu_0[1 + X]}{\mu_0}\)",
    r"\(\frac{B_{\text{with material}} - B_{\text{free space}}}{B_{\text{free space}}} \times 100\)",
    r"\(= X \times 100\)",
    r"\(= 2 \times 10^{-2} \times 100\)",
    r"\(= 2\%\)"))

q(33, "Oscillations",
  p("The variation of kinetic energy (KE) of a particle executing simple harmonic motion with the displacement (x) starting from mean position to extreme position (A) is given by :"),
  opts(img(33, 2, (203, 985, 430, 1140), "graph of KE against x from 0 to A: a curve starting at zero and rising increasingly steeply to its maximum at x = A"),
       img(33, 2, (635, 985, 862, 1140), "graph of KE against x from 0 to A: a constant horizontal line of KE up to x = A"),
       img(33, 2, (206, 1150, 440, 1312), "graph of KE against x from 0 to A: a curve starting at its maximum at x = 0 and falling to zero at x = A, with decreasing slope at first then steeply"),
       img(33, 2, (635, 1150, 868, 1312), "graph of KE against x from 0 to A: a straight line rising from zero at x = 0 to its maximum at x = A")),
  ["C"],
  None)

at(3)

q(34, "Nuclei",
  p(r"Two radioactive elements A and B initially have same number of atoms. The half life of A is same as the average life of B. If \(\lambda_A\) and \(\lambda_B\) are decay constants of A and B respectively, then choose the correct relation from the given options :"),
  opts(r"\(\lambda_A \ell n2 = \lambda_B\)", r"\(\lambda_A = \lambda_B\)", r"\(\lambda_A = 2\lambda_B\)", r"\(\lambda_A = \lambda_B \ell n2\)"),
  ["D"],
  p(r"\(\frac{\ell n2}{\lambda_A} = \frac{1}{\lambda_B}\)",
    r"\(\lambda_A = \lambda_B \ell n2\)"))

q(35, "Units and Measurement",
  p("Given below are two statements :",
    "<strong>Statements I :</strong> Astronomical unit (Au), Parsec (Pc) and Light year (ly) are units for measuring astronomical distances.",
    "<strong>Statement II :</strong> Au &lt; Parsec (Pc) &lt; ly",
    "In the light of the above statements choose the most appropriate answer from the options given below :"),
  opts("Both statements I and Statements II are correct", "Statements I is correct but statements II is incorrect",
       "Both Statements I and Statements II are incorrect.", "Statements I is incorrect but Statements II is correct."),
  ["B"],
  p(r"1 Parsec = \(2.06 \times 10^5\) AU = 3.26 light year",
    "AU &lt; Light Year &lt; Parsec"))

q(36, "Laws of Motion",
  p("A coin placed on a rotating table just slips when it is placed at a distance of 1 cm from the centre. If the angular velocity of the table is halved, it will just slip when placed at a distance of ____ from the centre"),
  opts("2 cm", "4 cm", "1 cm", "8 cm"),
  ["B"],
  p(r"\(m\omega^2 r = \mu mg\)",
    r"\(m\left(\frac{\omega}{2}\right)^2 r^1 = \mu mg\)",
    r"\(r = \frac{r^1}{4}\)",
    r"\(r^1 = 4\) cm"))

at(4)

q(37, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor of capacitance 2F is charged to a potential V, the energy stored in the capacitor is \(E_1\). The capacitor is now connected to another uncharged identical capacitor in parallel combination. The energy stored in the combination is \(E_2\). The ratio \(E_2/E_1\) is :"),
  opts("1 : 2", "2 : 1", "1 : 4", "2 : 3"),
  ["A"],
  p(r"\(E_1 = \frac{1}{2}CV^2\)",
    r"\(E_2 = \frac{1}{2} \cdot 2C \cdot \left[\frac{CV + 0}{C + C}\right]^2 = \frac{1}{4}CV^2\)",
    r"\(\therefore \frac{E_2}{E_1} = \frac{1/4}{1/2} = \frac{1}{2}\)"))

q(38, "Kinetic Theory",
  p(r"Three vessels of equal volume contain gases at the same temperature and pressure. The first vessel contains neon (monoatomic), the second contains chlorine (diatomic) and third contains uranium hexafluoride (polyatomic). Arrange these on the basis of their root mean square speed (\(v_{rms}\)) and choose the correct answer from the options given below :"),
  opts(r"\(v_{rms}\)(mono) = \(v_{rms}\)(dia) = \(v_{rms}\)(poly)", r"\(v_{rms}\)(dia) \lt \(v_{rms}\) (poly) \lt \(v_{rms}\)(mono)",
       r"\(v_{rms}\)(mono) \gt \(v_{rms}\)(dia) \gt \(v_{rms}\)(poly)", r"\(v_{rms}\)(mono) \lt \(v_{rms}\)(dia) \lt \(v_{rms}\) (poly)"),
  ["C"],
  p(r"\(\sqrt{\frac{3RT}{M}}\)"))

q(39, "Current Electricity",
  p("Two identical heater filaments are connected first in parallel and then in series. At the same applied voltage, the ratio of heat produced in same time for parallel to series will be :"),
  opts("1 : 2", "1 : 4", "4 : 1", "2 : 1"),
  ["C"],
  p("Suppose resistance of each heater filament is R",
    "In Parallel",
    img(39, 4, (730, 985, 975, 1185), "two identical heater filaments connected in parallel across a battery"),
    r"\(H_1 = \frac{V^2}{R_{eq}} \cdot t = \frac{V^2}{R/2} \cdot t = \frac{2V^2}{R} \cdot t\)",
    "In series",
    img(39, 4, (170, 1160, 400, 1250), "two resistors R in series across a battery of voltage V"),
    r"\(H_2 = \frac{V^2}{R_{eq}}t = \frac{V^2}{2R}t\)",
    r"\(\therefore H_1/H_2 = 4/1\)"))

at(5)

q(40, "Moving Charges and Magnetism",
  p("The current sensitivity of moving coil galvanometer is increased by 25%. This increase is achieved only by changing in the number of turns of coils and area of cross section of the wire while keeping the resistance of galvanometer coil constant. The percentage change in the voltage sensitivity will be :"),
  opts(r"\(-\) 50%", "+25%", "zero", r"\(-\)25%"),
  ["B"],
  p(r"C.S \(= \frac{NBA}{K}\)",
    r"and V.S \(= \frac{NBA}{KR}\)",
    r"\(\because\) R remains constant",
    r"\(\therefore\) % change in V.S. is same as of C.S."))

q(41, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The logic performed by the circuit shown in figure is equivalent to :",
    img(41, 5, (400, 598, 790, 712), "logic circuit: inputs a and b each feed a separate NAND gate, and the outputs of the two NAND gates feed a NOR gate with output Y")),
  opts("NAND", "OR", "NOR", "AND"),
  ["D"],
  p("AND"))

q(42, "Thermal Properties of Matter",
  p(r"On a temperature scale 'X', the boiling point of water is \(65^\circ\)X and the freezing point is \(-15^\circ\)X. Assume that the X scale is linear. The equivalent temperature corresponding to \(-95^\circ\)X on the Fahrenheit scale would be"),
  opts(r"\(-112^\circ\)F", r"\(-148^\circ\)F", r"\(-63^\circ\)F", r"\(-48^\circ\)F"),
  ["B"],
  p(r"\(\frac{C - 0}{100 - 0} = \frac{X - (-15)}{65 - (-15)} = \frac{F - 32}{212 - 32}\)",
    r"If X = \(-95\) \(\Rightarrow\) F = ?",
    r"\(\frac{-95 + 15}{80} = \frac{F - 32}{180}\)",
    r"\(F = -148^\circ\)F"),
  note="The printed working substitutes X = 65 (\"65 + 15 over 80\") where the question has X = -95; with X = -95 the same steps give F = -148 degrees F. The working has been written with -95.")

at(6)

q(43, "Motion in a Straight Line",
  p("From the v-t graph shown, the ratio of distance to displacement in 25s of motion is :",
    img(43, 6, (440, 150, 730, 360), "velocity-time graph, v in m/s against t in s: v rises from 0 to 10 at t = 5 s, stays at 10 until t = 10 s, rises to 20 at t = 15 s, falls through zero at t = 20 s to -20 at t = 25 s")),
  opts("3/5", "1/2", "5/3", "1"),
  ["C"],
  p(r"Distance = 25 + 50 + 75 + 50 + 50 = 250",
    r"Displacement = 25 + 50 + 75 + 50 \(-\) 50 = 150",
    r"\(\Rightarrow \frac{250}{150} = \frac{5}{3}\)"))

q(44, "Alternating Current",
  p(img(44, 6, (170, 660, 495, 832), "graph of impedance against frequency f: Curve A falls steadily from a high value at low frequency towards zero, Curve B is a straight line rising from the origin, and the curves cross"),
    r"As per the given graph, choose the correct representation for curve A and curve B.",
    r"{Where \(X_C\) = reactance of pure capacitive circuit connected with A.C. source",
    r"\(X_L\) = reactance of pure inductive circuit connected with A.C. source.",
    "R = impedance of pure resistive circuit connected with A.C. source.",
    "Z = Impedance of the LCR series circuit}"),
  opts(r"A = \(X_L\), B = Z", r"A = \(X_C\), B = R", r"A = \(X_L\), B = R", r"A = \(X_C\), B = \(X_L\)"),
  ["D"],
  p(r"If \(Z = X_C = \frac{1}{\omega C}\)",
    r"\(= \frac{1}{2\pi fC} = \frac{1}{(2\pi f)C}\)",
    r"\(Z \propto 1/C\)",
    "Curve A represent this relationship.",
    r"If \(Z = X_L = \omega L = 2\pi fL = (2\pi L)f\)",
    "Curve B represent this relationship."))

at(7)

q(45, "Thermodynamics",
  p(r"1 kg of water at \(100^\circ\)C is converted into steam at \(100^\circ\)C by boiling at atmospheric pressure. The volume of water changes from \(1.00 \times 10^{-3}\ \mathrm{m^3}\) as a liquid to \(1.671\ \mathrm{m^3}\) as steam. The change in internal energy of the system during the process will be : (Given latent heat of vaporisation = 2257 kJ/kg. Atmospheric pressure = \(1 \times 10^5\) Pa)"),
  opts(r"\(-\) 2426 kJ", r"\(-\)2090 kJ", "+ 2476 kJ", "+2090 kJ"),
  ["D"],
  p(r"\(W = P\Delta V = 1 \times 10^5\,[1.671 - 0.001]\)",
    r"\(= 1 \times 10^5 \times 1.670\)",
    "= 167 kJ",
    r"\(\Delta Q = mL\)",
    r"\(= 1 \times 2257\) kJ",
    "= 2257 kJ",
    r"\(\therefore \Delta U = \Delta Q - W\)",
    "= 2090 kJ"))

q(46, "Gravitation",
  p(r"The radii of two planets 'A' an 'B' are 'R' and '4R' and their densities are \(\rho\) and \(\rho/3\) respectively. The ratio of acceleration due to gravity at their surface (\(g_A : g_B\)) will be"),
  opts("1 : 16", "3 : 16", "4 : 3", "3 : 4"),
  ["D"],
  p(r"\(g = \frac{4}{3}\pi G\rho R\)",
    r"\(\frac{g_1}{g_2} = \frac{\rho_1}{\rho_2} \times \frac{R_1}{R_2} = 3 \times \frac{1}{4} = \frac{3}{4}\)"))

q(47, "Dual Nature of Radiation and Matter",
  p(r"A metallic surface is illuminated with radiation of wavelength \(\lambda\), the stopping potential is \(V_0\). If the same surface is illuminated with radiation of wavelength \(2\lambda\), the stopping potential becomes \(V_0/4\). The threshold wavelength for this metallic surface will be :"),
  opts(r"\(3\lambda\)", r"\(4\lambda\)", r"\(\frac{3}{2}\lambda\)", r"\(\frac{\lambda}{4}\)"),
  ["A"],
  p(r"Let \(\lambda_0\) is the threshold wavelength",
    r"\(ev = hc\left(\frac{1}{\lambda} - \frac{1}{\lambda_0}\right)\)",
    r"\(eV_0 = hc\left(\frac{1}{\lambda} - \frac{1}{\lambda_0}\right)\) ...(1)",
    r"\(\frac{eV_0}{4} = hc\left(\frac{1}{2\lambda} - \frac{1}{\lambda_0}\right)\) ...(2)",
    "eq (1)/eq (2)",
    r"\(= \frac{hc\left(\frac{1}{\lambda} - \frac{1}{\lambda_0}\right)}{hc\left(\frac{1}{2\lambda} - \frac{1}{\lambda_0}\right)}\)",
    r"\(4\left(\frac{1}{2\lambda} - \frac{1}{\lambda_0}\right) = \left(\frac{1}{\lambda} - \frac{1}{\lambda_0}\right)\)",
    r"\(\frac{2}{\lambda} - \frac{4}{\lambda_0} = \frac{1}{\lambda} - \frac{1}{\lambda_0}\)",
    r"\(\frac{2}{\lambda} - \frac{1}{\lambda} = \frac{4}{\lambda_0} - \frac{1}{\lambda_0}\)",
    r"\(\frac{2 - 1}{\lambda} = \frac{4 - 1}{\lambda_0}\)",
    r"\(\frac{1}{\lambda} = \frac{3}{\lambda_0}\)",
    r"\(\lambda_0 = 3\lambda\)",
    r"threshold wavelength in terms of \(\lambda_0 = 3\lambda\)"))

at(8)

q(48, "Ray Optics and Optical Instruments",
  p(r"The critical angle for a denser-rarer interface is \(45^\circ\). The speed of light in rarer medium is \(3 \times 10^8\) m/s. The speed of light in the denser medium is :"),
  opts(r"\(\sqrt{2} \times 10^8\) m/s", r"\(2.12 \times 10^8\) m/s", r"\(3.12 \times 10^7\) m/s", r"\(5 \times 10^7\) m/s"),
  ["B"],
  p(r"\(\sin C = 1/\mu\)",
    r"\(\sin 45^\circ = 1/\mu \Rightarrow \mu = \sqrt{2}\)",
    r"\(\therefore v = \frac{\text{light speed in vaccum}}{\mu} = \frac{3 \times 10^8}{\sqrt{2}}\) m/s \(= 2.12 \times 10^8\) m/s"))

at(9)

q(49, "Laws of Motion",
  p("An average force of 125 N is applied on a machine gun firing bullets each of mass 10 g at the speed of 250 m/s to keep it in position. The number of bullets fired per second by the machine gun is :"),
  opts("5", "100", "25", "50"),
  ["D"],
  p(r"\(F = \frac{\Delta P}{\Delta t} = \frac{N}{t} \times \frac{10}{1000} \times 250\)",
    r"\(125 = \frac{5}{2} \times \frac{N}{t} \Rightarrow \frac{N}{t} = 50\)"))

q(50, "Electromagnetic Waves",
  p(r"The electric field in an electromagnetic wave is given as \(\vec{E} = 20\sin\omega\left(t - \frac{x}{c}\right)\hat{j}\ \mathrm{NC^{-1}}\) where \(\omega\) and c are angular frequency and velocity of electromagnetic wave respectively. The energy contained in a volume of \(5 \times 10^{-4}\ \mathrm{m^3}\) will be (Given \(\varepsilon_0 = 8.85 \times 10^{-12}\ \mathrm{C^2/Nm^2}\))"),
  opts(r"\(17.7 \times 10^{-13}\) J", r"\(28.5 \times 10^{-13}\) J", r"\(88.5 \times 10^{-13}\) J", r"\(8.85 \times 10^{-13}\) J"),
  ["D"],
  p(r"\(U = \left(\frac{1}{2}\varepsilon_0E^2\right) \times V\)",
    r"where E = 20 N/C",
    r"\(V = 5 \times 10^{-3}\ \mathrm{m^3}\)",
    r"\(\varepsilon_0 = 8.85 \times 10^{-12}\ \mathrm{C^2/N.m^2}\)",
    r"\(U = 8.85 \times 10^{-13}\) J"),
  note="The printed working writes V = 5 x 10^-3 m^3 but the question gives 5 x 10^-4 m^3; with 5 x 10^-4 the result is 8.85 x 10^-13 J, as printed.")

q(51, "Waves",
  p(r"The equation of wave is given by \(Y = 10^{-2}\sin 2\pi\left(160t - 0.5x + \frac{\pi}{4}\right)\) where x and Y are in m and t in s. The speed of the wave is ____ km h<sup>&minus;1</sup>."),
  [],
  {"value": 1152, "tolerance": 0},
  p(r"Comparing with \(y = A\sin 2\pi\left[ft - \frac{x}{\lambda} + \phi\right]\)",
    r"\(f = 160\) /sec",
    r"and \(1/\lambda = 0.5 \Rightarrow \lambda = 2\) m",
    r"\(\therefore u = f\lambda = 320\) m/s",
    r"\(= 1152\) km/h"),
  note="The printed working writes 1/lambda = 0.2; the wave equation has 0.5x, so 1/lambda = 0.5 and lambda = 2 m, which has been written. The result of 1152 km/h is unaffected.")

at(10)

q(52, "Motion in a Plane",
  p(r"A projectile fired at \(30^\circ\) to the ground is observed to be at same height at time 3s and 5s after projection, during its flight. The speed of projection of the projectile is ____ ms<sup>&minus;1</sup>. (Given g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 80, "tolerance": 0},
  p(r"\(8 = \frac{2u\sin 30^\circ}{g}\)",
    r"\(u = 80\) m/s"))

q(53, "Electromagnetic Induction",
  p(r"The magnetic field B crossing normally a square metallic plate of area 4m<sup>2</sup> is changing with time as shown in figure. The magnitude of induced emf in the plate during t = 2s to t = 4s, is __________ mV.",
    img(53, 10, (360, 462, 830, 748), "graph of B in mT against t in s: a straight line through the origin, passing through B = 2 mT at t = 1 s, 4 at 2 s, 6 at 3 s, 8 at 4 s and 10 at 5 s")),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(e = A \cdot \Delta B/\Delta t\)",
    r"\(= 4\,\frac{(8 - 4) \times 10^{-3}}{(4 - 2)}\) volt",
    r"\(= 8 \times 10^{-3}\) volt \(= 8\) mV"))

q(54, "Atoms",
  p(r"A monochromatic light is incident on a hydrogen sample in ground state. Hydrogen atoms absorb a fraction of light and subsequently emit radiation of six different wavelengths. The frequency of incident light is \(x \times 10^{15}\) Hz. The value of x is ________. (Given \(h = 4.25 \times 10^{-15}\) eVs)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"For getting 6 different wavelengths, electron should be in 4<sup>th</sup> orbit.",
    r"\(\therefore\) Energy of incident light \(E = \left[-\left(\frac{13.6}{4^2}\right) - (-13.6)\right]\) eV",
    r"\(h\nu = 12.75\) eV",
    r"After taking \(h = 4.25 \times 10^{-15}\) eV.s",
    r"We get \(\nu = 3 \times 10^{15}\) Hz"))

at(11)

q(55, "Current Electricity",
  p(r"In the circuit diagram shown in figure given below, the current flowing through resistance \(3\Omega\) is \(\frac{x}{3}\) A. The value of x is _______",
    img(55, 11, (457, 210, 735, 430), "a single loop with a 4 V cell of internal resistance 0.5 ohm and an 8 V cell of internal resistance 1 ohm opposing each other, a 4.5 ohm resistor, and a 3 ohm resistor in parallel with a 6 ohm resistor")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(i = \frac{4}{8} = \frac{1}{2}\)",
    r"\(i_1 = \frac{1}{2} \times \frac{2}{3} = \frac{1}{3}\) A"))

q(56, "Electric Charges and Fields",
  p(r"As shown in the figure, a configuration of two equal point charges (\(q_0 = +2\mu\)C) is placed on an inclined plane. Mass of each point charge is 20g. Assume that there is no friction between charge and plane. For the system of two point charges to be in equilibrium (at rest) the height \(h = x \times 10^{-3}\) m. The value of x is _______(Take \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\ \mathrm{Nm^2\,C^{-2}}\), g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 300, "tolerance": 0},
  p(img(56, 11, (185, 900, 535, 1175), "a plane inclined at 30 degrees to the horizontal with a charge q at height h on the slope and another charge q at the bottom; Fe acts up the slope on the upper charge and mg sin 30 degrees down the slope; the separation along the slope is r = h/sin 30 degrees = 2h"),
    r"\(r = \frac{h}{\sin 30^\circ} = 2h\)",
    "For Equilibrium",
    r"\(F_e = mg\)",
    r"\(Kq^2/r^2 = mg\)",
    r"\(9 \times 10^9\,\frac{(2 \times 10^{-6})^2}{(2h)^2} = (20 \times 10^{-3}) \times 10\)",
    r"\(h = 0.3\) m \(= 300 \times 10^{-3}\) m"),
  note="The printed working equates the electric force to mg and uses 20 x 10^-3 x 10 = 0.2 N; the component along the slope is mg sin 30 degrees = 0.1 N, which is what gives h = 0.3 m. Kept as printed; the answer of 300 is unaffected.")

at(12)

q(57, "Ray Optics and Optical Instruments",
  p("The radius of curvature of each surface of a convex lens having refractive index 1.8 is 20 cm. The lens is now immersed in a liquid of refractive index 1.5. The ratio of power of lens in air to its power in the liquid will be x : 1. The value of x is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(P_{air} = \frac{1}{f_{air}} = \left(\frac{1.8}{1} - 1\right)\left[\frac{1}{R_1} - \frac{1}{R_2}\right]\) ......(1)",
    r"\(P_{water} = \frac{1}{f_{water}} = \left(\frac{1.8}{1.5} - 1\right)\left[\frac{1}{R_1} - \frac{1}{R_2}\right]\) ......(2)",
    "(1) / (2)",
    r"\(\frac{P_{air}}{P_{water}} = \frac{4}{1}\)"))

q(58, "Mechanical Properties of Solids",
  p(r"The length of a wire becomes \(\ell_1\) and \(\ell_2\) when 100 N and 120N tensions are applied respectively. If \(10\ell_2 = 11\ell_1\), the natural length of wire will be \(\frac{1}{x}\ell_1\). Here the value of x is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(100 = K(\ell_1 - \ell_0)\)",
    r"\(120 = K(\ell_2 - \ell_0)\)",
    r"\(\frac{6}{5} = \frac{\ell_2 - \ell_0}{\ell_1 - \ell_0}\)",
    r"\(\Rightarrow 6\ell_1 - 6\ell_0 = 5\ell_2 - 5\ell_0\)",
    r"\(\Rightarrow 6\ell_1 - 5\ell_2 = \ell_0\) \(\Rightarrow 6\ell_1 - \frac{11}{2}\ell_1 = \ell_0\) \(\Rightarrow \frac{1}{2}\ell_1 = \ell_0\)"))

q(59, "Work, Energy and Power",
  p(r"A force \(\vec{F} = (2 + 3x)\hat{i}\) acts on a particle in the x-direction where F is in newton and x is in meter. The work done by this force during a displacement from x = 0 to x = 4m, is ____J."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(W = \int_{x=0}^{x=4} F\,dx = 2x + \frac{3x^2}{2}\)",
    r"\(= 2(4) + \frac{3}{2}(16) = 8 + 24 = 32\) J"))

at(13)

q(60, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass 500g and radius 5 cm is rotated about one of its diameter with angular speed of 10 rad/ s<sup>&minus;1</sup>. If the moment of inertia of the sphere about its tangent is \(x \times 10^{-2}\) times its angular momentum about the diameter. Then the value of x will be__________."),
  [],
  {"value": 35, "tolerance": 0},
  p(r"\(I_{tan} = \frac{7}{5}MR^2\) = about tangent",
    r"\(\frac{I_{tan}}{L} = x \times 10^{-2}\) ...(1)",
    r"\(L = I_{dia}\omega = \frac{2}{5}MR^2 \times 10\) ...(2)",
    "From (1) and (2)",
    r"\(\frac{\frac{7}{5}MR^2}{\frac{2}{5}MR^2 \times 10} = x \times 10^{-2}\)",
    r"\(\frac{7}{20 \times 10^{-2}} = x\)",
    r"\(x = \frac{700}{20} = 35\)"))

paper.save()
