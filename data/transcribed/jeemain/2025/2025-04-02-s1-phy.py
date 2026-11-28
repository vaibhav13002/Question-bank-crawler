"""2 Apr 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "System of Particles and Rotational Motion",
  p("A square Lamina OABC of length 10 cm is privoted at 'O'. Forces act at Lamina as shown in figure. If Lamina remains stationary, then the magnitude of F is :",
    img(26, 2, (470, 238, 715, 412), "square lamina OABC of side 10 cm pivoted at O; at C a force F to the left and 10 N upward; at B 10 N upward and 10 N to the right; at A 10 N to the right and 10 N downward")),
  opts(r"\(10\sqrt{2}\) N", "0 (zero)", "20 N", "10 N"),
  ["D"],
  p(r"\(\tau_0 = 0\) at equilibrium",
    "F(10) − 10(10) + 10(10) − 10(10) = 0",
    r"\(\therefore\) F = 10"))

q(27, "Motion in a Plane",
  p(r"A river is flowing from west to east direction with speed of 9 km h<sup>−1</sup>. If a boat capable of moving at a maximum speed of 27 km h<sup>−1</sup> in still water, crosses the river in half a minute, while moving with maximum speed at an angle of 150° to direction of river flow then the width of the river is :"),
  opts(r"\(112.5 \times \sqrt{3}\) m", "112.5 m", "300 m", "75 m"),
  ["B"],
  p(r"\(\frac{d}{27\cos 60^\circ} = \frac{1}{120}\)",
    "d = 112.5 m"))

q(28, "Electric Charges and Fields",
  p("A point charge + q is placed at the origin. A second point charge +9q is placed at (d, 0, 0) in Cartesian coordinate system. The point in between them where the electric field vanishes is :"),
  opts("(d/3, 0, 0)", "(3d/4, 0, 0)", "(d/4, 0, 0)", "(4d/3, 0, 0)"),
  ["C"],
  p(img(28, 2, (165, 915, 535, 985), "charge q at (0,0,0) and 9q at (d,0,0); point at distance a from q, fields E1 and E2 opposite, distance d − a from 9q"),
    r"\(|E_1| = |E_2|\)",
    r"\(\frac{kq}{a^2} = \frac{k9q}{(d-a)^2}\), \(\frac{1}{a} = \frac{3}{(d-a)}\)",
    "d − a = 3a",
    r"\(a = \frac{d}{4}\)",
    r"Distance \(\frac{d}{4}\) from charge q."))

at(3)

q(29, "Wave Optics",
  p("A light wave is propagating with plane wave fronts of the type x + y + z = constant. The angle made by the direction of wave propagation with the x-axis is:"),
  opts(r"\(\cos^{-1}\left(\sqrt{\frac{2}{3}}\right)\)", r"\(\cos^{-1}\left(\frac{1}{\sqrt{3}}\right)\)",
       r"\(\cos^{-1}\left(\frac{1}{3}\right)\)", r"\(\cos^{-1}\left(\frac{2}{3}\right)\)"),
  ["B"],
  p("The equation of the wavefront is",
    "x + y + z = constant",
    r"The directional ratios of its normal (i.e. the direction of wave propagation) will be (1, 1, 1) so the directional cosines of its normal = \(\left(\frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}, \frac{1}{\sqrt{3}}\right)\)",
    "unit vector of the direction of light propagation",
    r"\(\hat{A} = \frac{1}{\sqrt{3}}\hat{i} + \frac{1}{\sqrt{3}}\hat{j} + \frac{1}{\sqrt{3}}\hat{k}\)",
    "for angle with x-axis",
    r"\(\cos\theta = \frac{\hat{A}\cdot\hat{i}}{|\hat{A}||\hat{i}|} = \frac{\left(\frac{1}{\sqrt{3}}\right)(1)}{1} = \frac{1}{\sqrt{3}}\)",
    r"\(\theta = \cos^{-1}\left(\frac{1}{\sqrt{3}}\right)\)"))

q(30, "Magnetism and Matter",
  p(r"The relationship between the magnetic susceptibility (\(\chi\)) and the magnetic permeability (\(\mu\)) is given by: (\(\mu_0\)) is the permeability of free space and \(\mu_r\) is relative permeability"),
  opts(r"\(\chi = 1 - \frac{\mu}{\mu_0}\)", r"\(\chi = \frac{\mu}{\mu_0} - 1\)",
       r"\(\chi = \frac{\mu_r}{\mu_0} + 1\)", r"\(\chi = \mu_r + 1\)"),
  ["B"],
  p(r"\(\mu_r = 1 + \chi\)"))

q(31, "Atoms",
  p("Considering Bohr's atomic model for hydrogen atom:",
    r"(A) The energy of H atom in ground state is same as energy of He<sup>+</sup> ion in its first excited state.",
    r"(B) The energy of H atom in ground state is same as that for Li<sup>++</sup> ion in its second excited state.",
    r"(C) The energy of H atom in its ground state is same as that of He<sup>+</sup> ion for its ground state.",
    r"(D) The energy of He<sup>+</sup> ion in its first excited state is same as that for Li<sup>++</sup> ion in its ground state.",
    "Choose the correct answer from the options given below:"),
  opts("(B), (D) only", "(A), (D) only", "(A), (B) only", "(A), (C) only"),
  ["C"],
  p(r"\(E_1 = E_2\)",
    r"\(\therefore \frac{z_1^2}{n_1^2} = \frac{z_2^2}{n_2^2}\)"))

q(32, "Moving Charges and Magnetism",
  p(r"Let B<sub>1</sub> be the magnitude of magnetic field at center of a circular coil of radius R carrying current I. Let B<sub>2</sub> be the magnitude of magnetic field at an axial distance 'x' from the center. For x : R = 3 : 4, \(\frac{B_2}{B_1}\) is :"),
  opts("4 : 5", "25 : 16", "64 : 125", "16 : 25"),
  ["C"],
  p(r"Magnetic field at center of circular coil \(B_1 = \frac{\mu_0 I}{2R}\) .........(1)",
    r"magnetic field at distance x from the centre of circular coil is \(B_2 = \frac{\mu_0 I R^2}{2(R^2 + x^2)^{3/2}}\) .........(2)",
    "Ratio",
    r"\(\frac{B_1}{B_2} = \frac{\frac{\mu_0 I}{2R}}{\frac{\mu_0 I R^2}{2(R^2 + x^2)^{3/2}}} = \frac{2(R^2 + x^2)^{3/2}}{2R^3}\)",
    r"\(\Rightarrow \frac{R^3\left(1 + \frac{x^2}{R^2}\right)^{3/2}}{R^3} = \left(1 + \frac{9}{16}\right)^{3/2}\)",
    r"\(\left(\frac{25}{16}\right)^{3/2} \Rightarrow \left(\frac{5}{4}\right)^3 \Rightarrow \frac{125}{64}\)"))

at(4)

q(33, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A zener diode with 5 V zener voltage is used to regulate an unregulated dc voltage input of 25 V. For a 400 Ω resistor connected in series, the zener current is found to be 4 times load current. The load current (I<sub>L</sub>) and load resistance (R<sub>L</sub>) are :"),
  opts(r"I<sub>L</sub> = 10 A ; R<sub>L</sub> = 0.5 Ω", r"I<sub>L</sub> = 0.02 mA ; R<sub>L</sub> = 250 Ω",
       r"I<sub>L</sub> = 10 mA ; R<sub>L</sub> = 500 Ω", r"I<sub>L</sub> = 20 mA ; R<sub>L</sub> = 250 Ω"),
  ["C"],
  p("Let the load current be i; then the zener current is 4i and the current through the series resistor is 5i.",
    "We have to assume that the zener breakdown is occurring. So the voltage across the zener diode as well as the load should be 5 volt. So the voltage across the series resistance will be 25 − 5 = 20 volt.",
    r"\(i_1 = \frac{25 - 5}{400} = 50\) mA",
    r"5i = 50 mA \(\Rightarrow\) i = 10 mA",
    r"Resistance of the load should be \(= \frac{\Delta V}{i} = \frac{5}{10 \times 10^{-3}} = 500\ \Omega\)"),
  note="Solution corrected: source solution and figure used 10 V and 100 Ω instead of the given 25 V and 400 Ω; recomputed with the given values (same result).")

at(5)

q(34, "Ray Optics and Optical Instruments",
  p("A slanted object AB is placed on one side of convex lens as shown in the diagram. The image is formed on the opposite side. Angle made by the image with principal axis is :",
    img(34, 5, (480, 168, 720, 330), "slanted object AB with A on the principal axis 30 cm from a convex lens of f = 20 cm; B is 2 cm above the axis and 1 cm horizontally from A; AB makes angle α with the axis")),
  opts(r"+ 45°", r"\(-\alpha\)", r"\(-\frac{\alpha}{2}\)", r"− 45°"),
  ["D"],
  p(r"\(\frac{1}{v} - \frac{1}{-30} = \frac{1}{20}\)",
    "v = 60",
    r"\(h_i = \frac{v}{u} h_0 = \frac{60}{-30} \times 2 = -4\)",
    r"\(dv = \frac{v^2}{u^2} h_0 = \frac{60^2}{(-30)^2}(1) = 4\)",
    r"\(\tan\alpha = -\frac{4}{4} = -1\)",
    r"\(\alpha = -45^\circ\)"))

q(35, "Oscillations",
  p(r"A particle is subjected to two simple harmonic motions as :",
    r"\(x_1 = \sqrt{7}\sin 5t\) cm and \(x_2 = 2\sqrt{7}\sin\left(5t + \frac{\pi}{3}\right)\) cm",
    r"where x is displacement and t is time in second.",
    r"The maximum acceleration of the particle is x × 10<sup>−2</sup> ms<sup>−2</sup>. The value of x is :"),
  opts("125", r"\(25\sqrt{7}\)", "175", r"\(5\sqrt{7}\)"),
  ["C"],
  p(r"\(R = \sqrt{4(7) + 7 + 2(\sqrt{7})(2\sqrt{7})\frac{1}{2}}\)",
    r"\(= \sqrt{35 + 14} = \sqrt{49} = 7\) cm",
    "Resultant SHM will be",
    r"\(x = 7\sin(5t + \phi)\)",
    r"\(\therefore\) Maximum acceleration \(= a\omega^2 = 7 \times 25 = 175\) cm/s<sup>2</sup> = 175 × 10<sup>−2</sup> m/s<sup>2</sup>"),
  note="Solution corrected: source wrote 2√2 for 2√7 and m/s² for cm/s².")

q(36, "Current Electricity",
  p("The battery of a mobile phone is rated as 4.2 V, 5800 mAh. How much energy is stored in it when fully charged ?"),
  opts("43.8 kJ", "24.4 kJ", "87.7 kJ", "48.7 kJ"),
  ["C"],
  p("E = V i t",
    r"\(= 4.2 \times \frac{5800}{1000} \times 3600\)",
    r"\(= 4.2 \times 58 \times 360 = 42 \times 58 \times 36\)",
    "= 87696 J",
    "= 87.7 kJ"))

at(6)

q(37, "Thermodynamics",
  p("In an adiabatic process, which of the following statements is true ?"),
  opts("The molar heat capacity is infinite",
       "The internal energy of the gas decreases as the temperature increases",
       "The molar heat capacity is zero",
       "Work done by the gas equals the increase in internal energy."),
  ["C"],
  p("Q = 0",
    r"\(\therefore C = \frac{Q}{m\Delta T} = 0\)"))

q(38, "Electric Charges and Fields",
  p(r"A small bob of mass 100 mg and charge + 10 μC is connected to an insulating string of length 1 m. It is brought near to an infinitely long non-conducting sheet of charge density '\(\sigma\)' as shown in figure. If string subtends an angle of 45° with the sheet at equilibrium the charge density of sheet will be.",
    r"(Given, \(\epsilon_0 = 8.85 \times 10^{-12}\ \frac{\text{F}}{\text{m}}\) and acceleration due to gravity, \(g = 10\ \frac{\text{m}}{\text{s}^2}\))",
    img(38, 6, (495, 695, 715, 945), "vertical sheet with charge density +σ; string of length 1 m from point A on the sheet making 45° with the sheet, holding a bob with charge +10 μC")),
  opts("0.085 nC/m<sup>2</sup>", "17.7 nC/m<sup>2</sup>", "885 nC/m<sup>2</sup>", "1.77 nC/m<sup>2</sup>"),
  ["D"],
  p(img(38, 6, (185, 1030, 465, 1285), "free-body diagram of the bob: tension along the string at 45° to vertical with components T sin45° and T cos45°, electric force away from the sheet, weight mg downward"),
    r"T sin45° = Eq, T cos 45° = mg",
    r"\(\frac{T}{\sqrt{2}} = Eq\) ......(i), \(\frac{T}{\sqrt{2}} = mg\) .......(ii)",
    "Eq = mg",
    r"\(\frac{\sigma q}{2\epsilon_0} = mg\)",
    r"\(\sigma = \frac{2\epsilon_0 mg}{q}\)",
    r"\(\sigma = \frac{2 \times 8.85 \times 10^{-12} \times 100 \times 10^{-6} \times 10}{10 \times 10^{-6}}\)",
    r"\(\sigma = 1.77 \times 10^{-9}\) C/m<sup>2</sup>",
    r"\(\sigma = 1.77\) nC/m<sup>2</sup>"))

at(7)

q(39, "System of Particles and Rotational Motion",
  p(r"Moment of inertia of a rod of mass 'M' and length 'L' about an axis passing through its center and normal to its length is '\(\alpha\)'. Now the rod is cut into two equal parts and these parts are joined symmetrically to form a cross shape. Moment of inertia of cross about an axis passing through its center and normal to plane containing cross is :"),
  opts(r"\(\alpha/2\)", r"\(\alpha/8\)", r"\(\alpha/4\)", r"\(\alpha\)"),
  ["C"],
  p(img(39, 7, (176, 530, 600, 770), "rod of mass m, length l rotating about its centre; two halves of length l/2 joined at their centres in a cross, rotating about an axis through the centre"),
    r"\(I = \frac{ml^2}{12}\), \(\alpha = \frac{ml^2}{12}\)",
    r"\(I = I_1 + I_2\)",
    r"\(= \frac{\left(\frac{m}{2}\right)\left(\frac{l}{2}\right)^2}{12} + \frac{\left(\frac{m}{2}\right)\left(\frac{l}{2}\right)^2}{12}\)",
    r"\(= \frac{1}{8}\frac{ml^2}{12} + \frac{1}{8}\frac{ml^2}{12} = \frac{1}{4}\frac{ml^2}{12}\)",
    r"\(I = \frac{1}{4}\alpha\)",
    r"\(I = \frac{\alpha}{4}\)"))

at(8)

q(40, "System of Particles and Rotational Motion",
  p("A cord of negligible mass is wound around the rim of a wheel supported by spokes with negligible mass. The mass of wheel is 10 kg and radius is 10 cm and it can freely rotate without any friction. Initially the wheel is at rest. If a steady pull of 20 N is applied on the cord, the angular velocity of the wheel, after the cord is unwound by 1 m, would be.",
    img(40, 8, (505, 225, 650, 415), "wheel of radius R with a cord hanging from its rim pulled down with F = 20 N")),
  opts("10 rad/s", "0 rad/s", "20 rad/s", "30 rad/s"),
  ["C"],
  p(r"\(W = \Delta K\)",
    r"\(20 = \frac{1}{2}(mr^2)\omega^2\)",
    r"\(20 = \frac{1}{2}(10)(0.01)\omega^2\)",
    r"\(\omega^2 = 400\), \(\omega = 20\) rad/s"))

q(41, "Electric Charges and Fields",
  p(r"Consider two infinitely large plane parallel conducting plates as shown below. The plates are uniformly charged with a surface charge density \(+\sigma\) and \(-2\sigma\). The force experienced by a point charge +q placed at the mid point between two plates will be.",
    img(41, 8, (440, 728, 745, 870), "two parallel plates with charge densities +σ and −2σ; point charge +q midway, d/2 from each plate")),
  opts(r"\(\frac{\sigma q}{4\epsilon_0}\)", r"\(\frac{3\sigma q}{4\epsilon_0}\)",
       r"\(\frac{\sigma q}{2\epsilon_0}\)", r"\(\frac{3\sigma q}{2\epsilon_0}\)"),
  ["D"],
  p("F = qE",
    r"\(= q\left\lbrace \frac{\sigma}{2\epsilon_0} + \frac{2\sigma}{2\epsilon_0} \right\rbrace\)",
    r"\(= \frac{q\sigma}{2\epsilon_0} \times 3\)"))

q(42, "Units and Measurement",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>(A)</td><td>Coefficient of viscosity</td><td>(I)</td><td>[ML<sup>0</sup>T<sup>−3</sup>]</td></tr>"
    "<tr><td>(B)</td><td>Intensity of wave</td><td>(II)</td><td>[ML<sup>−2</sup>T<sup>−2</sup>]</td></tr>"
    "<tr><td>(C)</td><td>Pressure gradient</td><td>(III)</td><td>[M<sup>−1</sup>LT<sup>2</sup>]</td></tr>"
    "<tr><td>(D)</td><td>Compressibility</td><td>(IV)</td><td>[ML<sup>−1</sup>T<sup>−1</sup>]</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(I), (B)-(IV), (C)-(III), (D)-(II)",
       "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)", "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"),
  ["C"],
  p(r"\(\eta = \frac{F}{rv}\)",
    r"\(I = \frac{E}{At}\)",
    r"Pressure gradient \(= \frac{P}{d}\)",
    r"Compressibility \(= k = \frac{1}{B}\)"))

at(9)

q(43, "Dual Nature of Radiation and Matter",
  p(r"A monochromatic light is incident on a metallic plate having work function \(\phi\). An electron, emitted normally to the plate from a point A with maximum kinetic energy enters a constant magnetic field, perpendicular to the initial velocity of electron. The electron passes through a curve and hits back the plate at a point B. The distance between A and B is :",
    "(Given : The magnitude of charge of an electron is e and mass is m, h is Planck's constant and c is velocity of light. Take the magnetic field exists throughout the path of electron)"),
  opts(r"\(2\sqrt{m(hc/\lambda - \phi)}/eB\)", r"\(\sqrt{8m(hc/\lambda - \phi)}/eB\)",
       r"\(\sqrt{m(hc/\lambda - \phi)}/eB\)", r"\(\sqrt{2m(hc/\lambda - \phi)}/eB\)"),
  ["B"],
  p(r"\(k = \frac{hc}{\lambda} - \phi\), \(R = \frac{\sqrt{2mk}}{eB}\)",
    r"\(d = 2R = \frac{2\sqrt{2mk}}{eB} = \sqrt{8m(hc/\lambda - \phi)}/eB\)"),
  note="Solution corrected: source wrote k = hc/λ = d; kinetic energy is hc/λ − φ.")

q(44, "Ray Optics and Optical Instruments",
  p(img(44, 9, (165, 760, 420, 895), "object O in medium 1 (n1 = 1) 0.2 m to the left of a spherical surface; medium 2 (n2 = 1.5) on the right with centre of curvature C, R = 0.4 m"),
    "A spherical surface separates two media of refractive indices 1 and 1.5 as shown in figure. Distance of the image of an object 'O' is :",
    "(C is the center of curvature of the spherical surface and R is the radius of curvature)"),
  opts("0.4 m left to the spherical surface", "0.4 m right to the spherical surface",
       "0.24 m left to the spherical surface", "0.24 m right to the spherical surface"),
  ["A"],
  p(r"\(\frac{n_2}{v} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\)",
    r"\(\frac{1.5}{v} - \frac{1}{-0.2} = \frac{1.5 - 1}{0.4}\)",
    r"\(\frac{1.5}{v} = \frac{0.5}{0.4} - \frac{1}{0.2} = 1.25 - 5 = -3.75\)",
    r"\(v = -\frac{1.5}{3.75} = -0.4\) m",
    "i.e. 0.4 m to the left of the spherical surface."),
  note="Solution corrected: source substituted u = −0.16 and R = 0.2 and wrote cm; recomputed with u = −0.2 m, R = 0.4 m.")

at(10)

q(45, "Units and Measurement",
  p(r"The equation for real gas is given by \(\left(P + \frac{a}{V^2}\right)(V - b) = RT\), where P, V, T and R are the pressure, volume, temperature and gas constant, respectively. The dimension of ab<sup>−2</sup> is equivalent to that of :"),
  opts("Planck's constant", "Energy density", "Compressibility", "Strain"),
  ["B"],
  p(r"\(\frac{a}{V^2} = P\)",
    r"\(a = PV^2\)",
    r"\(b = V\)",
    r"\(\frac{a}{b^2} = \frac{PV^2}{V^2} = P\)",
    r"\(P = \frac{[MLT^{-2}]}{[L^2]} = [ML^{-1}T^{-2}]\)"))

q(46, "Mechanical Properties of Solids",
  p(r"A steel wire of length 2 m and Young's modulus 2.0 × 10<sup>11</sup> N m<sup>−2</sup> is stretched by a force. If Poisson ratio and transverse strain for the wire are 0.2 and 10<sup>−3</sup> respectively, then the elastic potential energy density of the wire is ________ × 10<sup>5</sup> (in SI units)."),
  [], {"value": 25, "tolerance": 0},
  p(r"Poisson ratio \((\sigma) = \frac{\text{Transverse strain}}{\text{Longitudinal strain}}\)",
    r"Energy density \(= \frac{1}{2}Y(\text{longitudinal strain})^2\)"))

q(47, "Wave Optics",
  p("If the measured angular separation between the second minimum to the left of the central maximum and the third minimum to the right of the central maximum is 30° in a single slit diffraction pattern recorded using 628 nm light, then the width of the slit is ______ μm."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\frac{5\beta}{D} = \frac{\pi}{6}\)",
    r"\(\frac{5\lambda D}{Dd} = \frac{\pi}{6}\)",
    r"\(d = 5\lambda \times \frac{6}{\pi}\)",
    r"\(= 5 \times 628 \times 10^{-9} \times \frac{6}{3.14}\)",
    r"\(= 6000 \times 10^{-9}\) m \(= 6 \times 10^{-6}\) m = 6 μm"))

q(48, "Mechanical Properties of Fluids",
  p(r"A vessel with square cross-section and height of 6 m is vertically partitioned. A small window of 100 cm<sup>2</sup> with hinged door is fitted at a depth of 3 m in the partition wall. One part of the vessel is filled completely with water and the other side is filled with the liquid having density 1.5 × 10<sup>3</sup> kg/m<sup>3</sup>. What force one needs to apply on the hinged door so that it does not get opened?",
    r"(Acceleration due to gravity = 10 m/s<sup>2</sup>)"),
  [], {"value": 150, "tolerance": 0},
  p(r"\(p_w = \rho_w gh = 1000 \times 10 \times 3 = 3 \times 10^4\) Pa",
    r"\(p_l = \rho_l gh = 1.5 \times 10^3 \times 10 \times 3 = 4.5 \times 10^4\) Pa",
    r"\(\Delta P = p_l - p_w = 4.5 \times 10^4 - 3 \times 10^4 = 1.5 \times 10^4\) Pa",
    "Force on the door is",
    r"\(F = \Delta P \times A = 1.5 \times 10^4 \times 10^{-2}\)",
    "F = 150 N"))

at(11)

q(49, "Kinetic Theory",
  p(r"\(\gamma_A\) is the specific heat ratio of monoatomic gas A having 3 translational degrees of freedom. \(\gamma_B\) is the specific heat ratio of polyatomic gas B having 3 translational, 3 rotational degrees of freedom and 1 vibrational mode. If \(\frac{\gamma_A}{\gamma_B} = \left(1 + \frac{1}{n}\right)\), then the value of n is ______"),
  [], {"value": 3, "tolerance": 0},
  p("For the gas A, f = 3",
    r"\(\Rightarrow \gamma_A = 1 + \frac{2}{f} = 1 + \frac{2}{3} = \frac{5}{3}\)",
    "For the gas B, f = 3 + 3 + 2 = 8 (1 vibrational mode = 2 vibrational degrees of freedom)",
    r"\(\gamma_B = 1 + \frac{2}{f} = 1 + \frac{2}{8} = \frac{5}{4}\)",
    r"\(\Rightarrow \frac{\gamma_A}{\gamma_B} = \frac{5/3}{5/4} = \frac{4}{3} = 1 + \frac{1}{n} \Rightarrow n = 3\)"))

q(50, "Motion in a Straight Line",
  p(r"A person travelling on a straight line moves with a uniform velocity v<sub>1</sub> for a distance x and with a uniform velocity v<sub>2</sub> for the next \(\frac{3}{2}x\) distance. The average velocity in this motion is \(\frac{50}{7}\) m/s. If v<sub>1</sub> is 5 m/s then v<sub>2</sub> = ______ m/s"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\langle |v| \rangle = \frac{x + \frac{3}{2}x}{\frac{x}{v_1} + \frac{\frac{3}{2}x}{v_2}}\)",
    r"\(\frac{50}{7} = \frac{\frac{5x}{2}}{x\left(\frac{1}{5} + \frac{3}{2v_2}\right)} \Rightarrow v_2 = 10\) m/s"))

paper.save()
