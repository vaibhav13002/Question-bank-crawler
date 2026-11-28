"""8 Apr 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-08-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Electrostatic Potential and Capacitance",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> Work done in moving a test charge between two points inside a uniformly charged spherical shell is zero, no matter which path is chosen.",
    "<strong>Reason R:</strong> Electrostatic potential inside a uniformly charged spherical shell is constant and is same as that on the surface of the shell.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both A and R are true but R is NOT the correct explanation of A",
       "A is false but R is true",
       "A is true but R is false",
       "Both A and R are true and R is the correct explanation of A"),
  ["D"],
  p(r"\(W = q \cdot \Delta V\)",
    r"and potential inside shell is \(V = \frac{kQ}{R}\) = constant"))

q(27, "Oscillations",
  p(r"A block of mass 2 kg is attached to one end of a massless spring whose other end is fixed at a wall. The spring-mass system moves on a frictionless horizontal table. The spring's natural length is 2 m and spring constant is 200 N/m. The block is pushed such that the length of the spring becomes 1 m and then released. At distance x m (x &lt; 2) from the wall, the speed of the block will be."),
  opts(r"\(10\left[1 - (2-x)^2\right]^2\) m/s", r"\(10\left[1 - (2-x)^2\right]^{\frac{1}{2}}\) m/s",
       r"\(10\left[1 - (2-x)^2\right]\) m/s", r"\(10\left[1 - (2-x)^2\right]^{\frac{3}{2}}\) m/s"),
  ["B"],
  p(r"Amplitude \(A = 1\) m; the block is at distance \(x\) from the wall and \(y\) from the mean position (M.P.)",
    r"\(\omega = \sqrt{\frac{k}{m}} = \sqrt{\frac{200}{2}} = 10\)",
    r"\(v = \omega\sqrt{A^2 - y^2} = 10\sqrt{1 - y^2}\ \ \ldots(1)\)",
    r"Now \(y = 2 - x\)",
    r"\(\therefore\ v = 10\sqrt{1 - (2-x)^2}\)"))

q(28, "Laws of Motion",
  p(r"A body of mass 2 kg moving with velocity of \(\vec{v}_{in} = 3\hat{i} + 4\hat{j}\ \mathrm{ms^{-1}}\) enters into a constant force in field of 6N directed along positive z-axis. If the body remains in the field for a period of \(\frac{5}{3}\) seconds, then velocity of the body when it emerges from force field is."),
  opts(r"\(3\hat{i} + 4\hat{j} + 5\hat{k}\)", r"\(3\hat{i} + 4\hat{j} + \sqrt{5}\hat{k}\)",
       r"\(4\hat{i} + 3\hat{j} + 5\hat{k}\)", r"\(3\hat{i} + 4\hat{j} - 5\hat{k}\)"),
  ["A"],
  p(r"\(\vec{v} = \vec{u} + \vec{a}t\)",
    r"\(= (3\hat{i} + 4\hat{j}) + \left(\frac{6}{2}\hat{k}\right) \times \frac{5}{3}\)",
    r"\(= 3\hat{i} + 4\hat{j} + 5\hat{k}\)"))

at(3)

q(29, "Thermal Properties of Matter",
  p("Water falls from a height of 200 m into a pool. Calculate the rise in temperature of the water assuming no heat dissipation from the water in the pool.",
    r"(Take g = 10 m/s<sup>2</sup>, specific heat of water = 4200 J/(kg K))"),
  opts("0.48 K", "0.14 K", "0.23 K", "0.36 K"),
  ["A"],
  p(r"\(mgh = ms\Delta T\)",
    r"\(\frac{gh}{s} = \frac{10 \times 200}{4200}\)",
    r"\(\frac{gh}{s} = \frac{10}{21}\ {}^\circ\mathrm{C} = 0.48\ \mathrm{K}\)"))

q(30, "Ray Optics and Optical Instruments",
  p("A concave-convex lens of refractive index 1.5 and the radii of curvature of its surfaces are 30 cm and 20 cm, respectively. The concave surface is upwards and is filled with a liquid of refractive index 1.3. The focal length of the liquid-glass combination will be"),
  opts(r"\(\frac{500}{11}\) cm", r"\(\frac{600}{11}\) cm", r"\(\frac{800}{11}\) cm", r"\(\frac{700}{11}\) cm"),
  ["B"],
  p(r"\(\frac{1}{f_1} = (1.5 - 1) \times \left(\frac{1}{-30} - \frac{1}{-20}\right) = \frac{1}{120}\ \ \ldots\ldots(1)\)",
    r"\(\frac{1}{f_2} = (1.3 - 1) \times \left(\frac{1}{\infty} - \frac{1}{-30}\right) = \frac{3}{300}\)",
    r"Now \(\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2}\)",
    r"\(\frac{1}{f} = \frac{1}{120} + \frac{3}{300}\)",
    r"\(\frac{1}{f} = \frac{11}{600} \Rightarrow f = \frac{600}{11}\) cm"))

q(31, "Thermodynamics",
  p(r"A monoatomic gas having \(\gamma = \frac{5}{3}\) is stored in a thermally insulated container and the gas is suddenly compressed to \(\left(\frac{1}{8}\right)^{\text{th}}\) of its initial volume. The ratio of final pressure and initial pressure is:",
    r"(\(\gamma\) is the ratio of specific heats of the gas at constant pressure and at constant volume)"),
  opts("32", "28", "40", "16"),
  ["A"],
  p(r"\(P_f v_f^{\gamma} = P_i v_i^{\gamma}\)",
    r"\(\frac{P_f}{P_i} = \left(\frac{v_i}{\frac{v_i}{8}}\right)^{\gamma} = (8)^{5/3} = 2^5 = 32\)"))

at(4)

q(32, "Moving Charges and Magnetism",
  p("Figure shows a current carrying square loop ABCD of edge length is 'a' lying in a plane. If the resistance of the ABC part is r and that of ADC part is 2r, then the magnitude of the resultant magnetic field at centre of the square loop is",
    img(32, 4, (330, 180, 870, 512), "square loop ABCD with corners A (left), B (top), C (right), D (bottom); current I enters at A and leaves at C, splitting into i1 through ABC and i2 through ADC, with the centre marked")),
  opts(r"\(\frac{\sqrt{2}\mu_0 I}{3\pi a}\)", r"\(\frac{\mu_0 I}{2\pi a}\)", r"\(\frac{2\mu_0 I}{3\pi a}\)", r"\(\frac{3\pi\mu_0 I}{\sqrt{2}a}\)"),
  ["A"],
  p(r"\(i_1 \times r = i_2 \times 2r\)",
    r"\(i_1 = 2i_2\ \ \ldots\ldots(1)\)",
    r"\(i_1 + i_2 = I\ \ \ldots\ldots(2)\)",
    r"\(\therefore\ i_1 = \frac{2I}{3}\)",
    r"\(i_2 = \frac{I}{3}\)",
    r"\(B_1 = 2 \times \frac{\mu_0 \cdot i_1}{4\pi \cdot \frac{a}{2}} \times (\sin 45^\circ + \sin 45^\circ) = \frac{2\sqrt{2}\mu_0 I}{3\pi a}\)",
    r"\(B_2 = 2 \times \frac{\mu_0 \cdot i_2}{4\pi \cdot \frac{a}{2}} \times (\sin 45^\circ + \sin 45^\circ) = \frac{\sqrt{2}\mu_0 I}{3\pi a}\)",
    r"\(\therefore\ B_{net} = B_1 - B_2 = \frac{\sqrt{2}\mu_0 I}{3\pi a}\)"))

at(5)

q(33, "Mechanical Properties of Solids",
  p(r"A 3 m long wire of radius 3 mm shows an extension of 0.1 mm when loaded vertically by a mass of 50 kg in an experiment to determine Young's modulus. The value of Young's modulus of the wire as per this experiment is P \(\times\) 10<sup>11</sup> Nm<sup>-2</sup> where the value of P is: (Take g = \(3\pi\) m/s<sup>2</sup>)"),
  opts("5", "25", "10", "2.5"),
  ["A"],
  p(r"\(\frac{mg}{A} = Y \times \frac{x}{L}\)",
    r"\(Y = \frac{mgL}{A \times x} = \frac{50 \times 3\pi \times 3}{\pi \times 9 \times 10^{-6} \times 10^{-4}} = 5 \times 10^{11}\ \mathrm{N/m^2}\)"))

q(34, "Nuclei",
  p("For a nucleus of mass number A and radius R, the mass density of nucleus can be represented as"),
  opts(r"\(A^{\frac{1}{3}}\)", "Independent of A", r"\(A^{\frac{2}{3}}\)", r"\(A^{3}\)"),
  ["B"],
  p("Conceptual"))

q(35, "Wave Optics",
  p("In a Young's double slit experiment, the source is white light. One of the slits is covered by red filter and another by a green filter. In this case"),
  opts("there shall be no interference fringes.",
       "there shall be an interference pattern, where each fringe's pattern center is green and outer edges is red.",
       "there shall be alternate interference fringes of red and green.",
       "there shall be an interference pattern for red distinct from that for green."),
  ["A"],
  p("For Interference sources must be coherent."))

q(36, "Waves",
  p(r"The amplitude and phase of a wave that is formed by the superposition of two harmonic travelling waves, \(y_1(x, t) = 4\sin(kx - \omega t)\) and \(y_2(x, t) = 2\sin\left(kx - \omega t + \frac{2\pi}{3}\right)\), are:",
    r"(Take the angular frequency of initial waves same as \(\omega\))"),
  opts(r"\(\left[2\sqrt{3}, \frac{\pi}{6}\right]\)", r"\(\left[6, \frac{2\pi}{3}\right]\)", r"\(\left[6, \frac{\pi}{3}\right]\)", r"\(\left[\sqrt{3}, \frac{\pi}{6}\right]\)"),
  ["A"],
  p("Phasor diagram: a phasor of length 4 along the reference direction, followed by a phasor of length 2 at angle \\(\\theta\\) (\\(120^\\circ\\) between them); the resultant \\(A_r\\) makes angle \\(\\alpha\\) with the first.",
    r"\(A_r = \sqrt{4^2 + 2^2 + 2 \times 4 \times 2\left(-\frac{1}{2}\right)}\)",
    r"\(A_r = \sqrt{16 + 4 - 8}\)",
    r"\(A_r = \sqrt{12}\)",
    r"\(A_r = 2\sqrt{3}\)",
    r"\(\tan\alpha = \frac{2\sin 120^\circ}{4 + 2\cos 120^\circ} \Rightarrow \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow \frac{\pi}{6}\)"))

at(6)

q(37, "Electric Charges and Fields",
  p(r"Electric charge is transferred to an irregular metallic disk as shown in figure. If \(\sigma_1, \sigma_2, \sigma_3\) and \(\sigma_4\) are charge densities at given points then, choose the correct answer from the options given below:",
    img(37, 6, (500, 170, 720, 420), "pear-shaped metallic disk with a sharp tip at the top (sigma1), points sigma2 and sigma4 at the right and left of the round part, and sigma3 at the bottom; a dashed circle shows the round part"),
    r"A. \(\sigma_1 \gt \sigma_3\); \(\sigma_2 = \sigma_4\)",
    r"B. \(\sigma_1 \gt \sigma_2\); \(\sigma_3 = \sigma_4\)",
    r"C. \(\sigma_1 \gt \sigma_3 \gt \sigma_2 = \sigma_4\)",
    r"D. \(\sigma_1 \lt \sigma_3 \lt \sigma_2 = \sigma_4\)",
    r"E. \(\sigma_1 = \sigma_2 = \sigma_3 = \sigma_4\)"),
  opts("A, B and C Only", "B and C Only", "A and C Only", "D and E Only"),
  ["A"],
  p(r"as \(\sigma \propto \frac{1}{r}\) and \(r_1 \lt r_3 \lt r_2 = r_4\)"),
  status="NEEDS_REVIEW",
  note="Resonance's key is (1) A, B and C only, but its own working (sigma1 > sigma3 > sigma2 = sigma4) makes B (sigma3 = sigma4) false, which points to (3) A and C only. Key kept as printed.")

q(38, "Waves",
  p(r"Two strings with circular cross section and made of same material, are stretched to have same amount of tension. A transverse wave is then made to pass through both the strings. The velocity of the wave in the first string having the radius of cross section R is \(v_1\), and that in the other string having radius of cross section R/2 is \(v_2\). Then \(\frac{v_2}{v_1} =\)"),
  opts("4", r"\(\sqrt{2}\)", "2", "8"),
  ["C"],
  p(r"\(v = \sqrt{\frac{T}{\mu}} = \sqrt{\frac{T}{\rho \cdot s}}\)",
    r"\(\therefore\ v \propto \frac{1}{\sqrt{s}}\)",
    r"Hence \(\frac{v_2}{v_1} = \sqrt{\frac{s_1}{s_2}} = \sqrt{\frac{\pi R^2}{\frac{\pi R^2}{4}}} = 2\)"))

q(39, "Units and Measurement",
  p(r"A quantity Q is formulated as \(X^{-2}Y^{+\frac{3}{2}}Z^{-\frac{2}{5}}\). X, Y and Z are independent parameters which have fractional errors of 0.1, 0.2 and 0.5, respectively in measurement. The maximum fractional error of Q is"),
  opts("0.6", "0.1", "0.8", "0.7"),
  ["D"],
  p(r"\(\pm\left[\frac{2\Delta x}{x} + \frac{3}{2}\frac{\Delta y}{y} + \frac{2}{5}\frac{\Delta z}{z}\right]\)",
    r"\(\pm\left[2 \times 0.1 + \frac{3}{2} \times 0.2 + \frac{2}{5} \times 0.5\right]\)",
    r"\(= 0.2 + 0.3 + 0.2 = 0.7\)"))

at(7)

q(40, "Electrostatic Potential and Capacitance",
  p(r"Two metal spheres of radius R and 3R have same surface charge density \(\sigma\). If they are brought in contact and then separated, the surface charge density on smaller and bigger sphere becomes \(\sigma_1\) and \(\sigma_2\), respectively. The ratio \(\frac{\sigma_1}{\sigma_2}\) is"),
  opts(r"\(\frac{1}{9}\)", r"\(\frac{1}{3}\)", "9", "3"),
  ["D"],
  p("Charge transferred until potential of the both sphere will became same.",
    r"\(V = \frac{kQ}{R} = \frac{Q}{4\pi\epsilon_0 R} = \frac{\sigma R}{\epsilon_0}\)",
    r"\(V_1 = V_2\)",
    r"\(\sigma_1 R = \sigma_2 3R\)",
    r"\(\frac{\sigma_1}{\sigma_2} = 3\)"))

q(41, "Electric Charges and Fields",
  p(r"An infinitely long wire has uniform linear charge density \(\lambda = 2\) nC / m. The net flux through a Gaussian cube of side length \(\sqrt{3}\) cm, if the wire passes through any two corners of the cube, that are maximally displaced from each other, would be x Nm<sup>2</sup>C<sup>-1</sup>, where x is:",
    r"[Neglect any edge effects and use \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\) SI units]"),
  opts(r"\(1.44\,\pi\)", r"\(2.16\,\pi\)", r"\(6.48\,\pi\)", r"\(0.72\,\pi\)"),
  ["B"],
  p(r"\(\phi = \frac{q_{in}}{\epsilon_0}\)",
    r"\(= \frac{\lambda\sqrt{3}a}{\epsilon_0}\)",
    r"\(= 4\pi k\lambda\sqrt{3}a\)",
    r"\(= 4\pi \times 9 \times 10^9 \times 2 \times 10^{-9}\ \sqrt{3} \times \sqrt{3} \times 10^{-2}\)",
    r"\(= 72\pi \times 3 \times 10^{-2} = 2.16\pi\) SI unit"))

q(42, "Motion in a Plane",
  p("Two balls with same mass and initial velocity, are projected at different angles in such a way that maximum height reached by first ball is 8 times higher than that of the second ball. \\(T_1\\) and \\(T_2\\) are the total flying times of first and second ball, respectively, then the ratio of \\(T_1\\) and \\(T_2\\) is"),
  opts(r"\(2\sqrt{2} : 1\)", r"\(2 : 1\)", r"\(4 : 1\)", r"\(\sqrt{2} : 1\)"),
  ["A"],
  p(r"Given \(H_1 = 8H_2\)",
    r"\(\therefore\ H = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(T = \frac{2u\sin\theta}{g}\)",
    r"\(H = \frac{g}{2}\left(\frac{T}{2}\right)^2\)",
    r"\(H = \frac{gT^2}{8}\)",
    r"\(H \propto T^2\)",
    r"\(\frac{H_1}{H_2} = \frac{T_1^2}{T_2^2}\)",
    r"\(\frac{T_1}{T_2} = \sqrt{\frac{H_1}{H_2}} \Rightarrow \sqrt{\frac{H_1}{H_1/8}} \Rightarrow \sqrt{8} = 2\sqrt{2}\)",
    r"\(T_1 : T_2 = 2\sqrt{2} : 1\)"))

at(8)

q(43, "Ray Optics and Optical Instruments",
  p("A convex lens of focal length 30 cm is placed in contact with a concave lens of focal length 20 cm. An object is placed at 20 cm to the left of this lens system. The distance of the image from the lens in cm is ________."),
  opts("15", "45", "30", r"\(\frac{60}{7}\)"),
  ["A"],
  p(r"\(\frac{1}{f_{eq}} = \frac{1}{f_1} + \frac{1}{f_2}\)",
    r"\(= \frac{1}{30} + \frac{1}{-20}\)",
    r"\(= \frac{2 - 3}{60}\)",
    r"\(\frac{1}{f_{eq}} = -\frac{1}{60}\)",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{v} - \frac{1}{(-20)} = \frac{1}{-60}\)",
    r"\(\frac{1}{v} = -\frac{4}{60}\)",
    r"\(v = -15\) cm"))

q(44, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output voltage in the following circuit is (Consider ideal diode case)",
    img(44, 8, (440, 930, 800, 1230), "+5 V supply through a resistor to the output node V_out; diode D1 connects the output node to a +5 V terminal and diode D2 connects it to ground")),
  opts("0 V", "-5 V", "+5 V", "10 V"),
  ["A"],
  p(r"As diode \(D_2\) is forward biased"))

at(9)

q(45, "System of Particles and Rotational Motion",
  p("A rod of linear mass density 'λ' and length 'L' is bent to form a ring of radius 'R'. Moment of inertia of ring about any of its diameter is."),
  opts(r"\(\frac{\lambda L^3}{8\pi^2}\)", r"\(\frac{\lambda L^3}{16\pi^2}\)", r"\(\frac{\lambda L^3}{12}\)", r"\(\frac{\lambda L^3}{4\pi^2}\)"),
  ["A"],
  p(r"\(I = \frac{MR^2}{2} = \frac{(\lambda L)\left(\frac{L}{2\pi}\right)^2}{2} = \frac{\lambda L^3}{8\pi^2}\)"))

q(46, "System of Particles and Rotational Motion",
  p(r"A thin solid disk of 1 kg is rotating along its diameter axis at the speed of 1800 rpm. By applying an external torque of \(25\pi\) Nm for 40s, the speed increases to 2100 rpm. The diameter of the disk is ____ m."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(\tau = I\alpha\)",
    r"\(25\pi = I\left[\frac{2100 - 1800}{60 \times 40} \times 2\pi\right]\)",
    r"\(25\pi = I\left[\frac{300}{60 \times 40} \times 2\pi\right]\)",
    r"\(I = 100\)",
    r"\(\frac{MR^2}{4} = 100\)",
    r"\(R^2 = \frac{4 \times 100}{1} = 400\)",
    r"\(R = 20\) m",
    r"\(\therefore\ D = 2R = 40\) m"))

q(47, "Mechanical Properties of Solids",
  p(r"A sample of a liquid is kept at 1 atm. It is compressed to 5 atm which leads to change of volume of 0.8 cm<sup>3</sup>. If the bulk modulus of the liquid is 2 GPa, the initial volume of the liquid was ________ litre. (Take 1 atm = \(10^5\) Pa)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(B = -\frac{\Delta P}{\frac{\Delta v}{v}}\)",
    r"\(v = \frac{B\Delta v}{\Delta P} = \frac{2 \times 10^9 \times 0.8 \times 10^{-6}}{4 \times 10^5} \times 10^6\)",
    r"\(= 4 \times 10^3\ \mathrm{cm^3} = 4\) L"))

q(48, "Mechanical Properties of Fluids",
  p(r"A cube having a side of 10 cm with unknown mass and 200 gm mass were hung at two ends of an uniform rigid rod of 27 cm long. The rod along with masses was placed on a wedge keeping the distance between wedge point and 200 gm weight as 25 cm. Initially the masses were not at balance. A beaker is placed beneath the unknown mass and water is added slowly to it. At given point the masses were in balance and half volume of the unknown mass was inside the water. (Take the density of unknown mass is more than that of the water, the mass did not absorb water and water density is 1 gm/cm<sup>3</sup>.) The unknown mass is ____ kg."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(48, 10, (170, 119, 500, 235), "rod on a wedge: the 0.2 g weight 25 cm to the left of the wedge and the unknown mass, acting as mg - F_b, 2 cm to the right"),
    r"At equilibrium \(\tau_{net} = 0\)",
    r"\(0.2\,g \times 25 = (mg - F_b)2\)",
    r"\(\frac{2 \times 25}{2} = mg - F_b\)",
    r"\(mg - F_b = 25\)",
    r"\(mg = 25 + F_b\)",
    r"\(mg = 25 + \frac{\rho_w V}{2}g\)",
    r"\(= 25 + \frac{1000}{2} \times 10^{-6} \times 1000 \times 10\)",
    r"\(= 25 + 5\)",
    r"\(mg = 30\)",
    r"\(m = 3\) kg"))

at(10)

q(49, "Dual Nature of Radiation and Matter",
  p(r"An electron is released from rest near an infinite non-conducting sheet of uniform charge density '\(-\sigma\)'. The rate of change of de-Broglie wave length associated with the electron varies inversely as n<sup>th</sup> power of time. The numerical value of n is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Electron e released from rest (\(u = 0\)) near the sheet of charge density \(-\sigma\); it moves away with speed \(v\).",
    r"\(v = at = \frac{\sigma e}{2\epsilon_0 m}t\)",
    r"\(v \propto t\ \ \ldots\ldots(1)\)",
    r"\(\lambda_d = \frac{h}{mv}\)",
    r"\(\therefore\ \lambda_d \propto \frac{1}{t}\)",
    r"\(\frac{d\lambda_d}{dt} \propto \frac{1}{t^2}\ \ \therefore\ n = 2\)"))

at(11)

q(50, "Electrostatic Potential and Capacitance",
  p(r"Space between the plates of a parallel plate capacitor of plate area 4 cm<sup>2</sup> and separation of (d) 1.77 mm, is filled with uniform dielectric materials with dielectric constants (3 and 5) as shown in figure. Another capacitor of capacitance 7.5 pF is connected in parallel with it. The effective capacitance of this combination is ________ pF. (Given \(\epsilon_0 = 8.85 \times 10^{-12}\) F/m)",
    img(50, 11, (170, 120, 500, 310), "parallel plate capacitor of plate separation d filled with two layers of equal thickness d/2, dielectric constant k = 5 above k = 3")),
  [],
  {"value": 15, "tolerance": 0},
  p(r"Given: \(d = 1.77\) mm, \(A = 4\ \mathrm{cm^2}\); the two dielectric layers (each of thickness \(\frac{d}{2}\), \(k = 3\) and \(k = 5\)) are in series with each other, and the 7.5 pF capacitor is in parallel with the combination.",
    r"\(C = \frac{\epsilon_0 A}{\frac{d}{2(3)} + \frac{d}{2(5)}} = \frac{2 \times 15\epsilon_0 A}{8d}\)",
    r"\(= \frac{2 \times 15 \times 8.85 \times 10^{-12} \times 4 \times 10^{-4}}{8 \times 1.77 \times 10^{-3}}\)",
    r"\(= \frac{15 \times 5}{2} \times 10^{-1}\ \mathrm{pF} = 7.5\ \mathrm{pF}\)",
    r"Now, \(C_{eff.} = (7.5 + 7.5)\) pF \(= 15\) pF"))

paper.save()
