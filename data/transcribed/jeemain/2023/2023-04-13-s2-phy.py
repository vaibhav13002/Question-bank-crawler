"""13 Apr 2023 Shift 2, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-13-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Electromagnetic Waves",
  p(r"To radiate EM signal of wavelength \(\lambda\) with high efficiency, the antennas should have minimum size equal to"),
  opts(r"\(\frac{\lambda}{4}\)", r"\(\frac{\lambda}{2}\)", r"\(\lambda\)", r"\(2\lambda\)"),
  ["A"],
  None)

q(32, "Electromagnetic Waves",
  p("In an electromagnetic wave, at an instant and at a particular position, the electric field is along the negative z-axis and magnetic field is along the positive x-axis. Then the direction of propagation of electromagnetic wave is :"),
  opts("positive z-axis", "positive y-axis", "negative y-axis", r"at \(45^\circ\) angle from positive y-axis"),
  ["C"],
  p(r"Direction of propagation of EM wave will be in the direction of \(\vec{E} \times \vec{B}\).",
    r"\(\vec{E} \times \vec{B} \propto (-\hat{k}) \times \hat{i} = -\hat{j}\), so the wave travels along the negative y-axis."),
  key='Verified on review (NTA key and Resonance: option 1)',
  note='Both keys give option (1), positive z-axis, but a wave cannot travel along its own electric field. The direction of propagation is along E x B = (-k) x i = -j, the negative y-axis (option 3); this final step has been added to the working.')

q(33, "Motion in a Straight Line",
  p(r"The distance travelled by an object in time t is given by \(s = (2.5)t^2\). The instantaneous speed of the object at t = 5 s will be :"),
  opts(r"12.5 \(\mathrm{ms^{-1}}\)", r"5 \(\mathrm{ms^{-1}}\)", r"62.5 \(\mathrm{ms^{-1}}\)", r"25 \(\mathrm{ms^{-1}}\)"),
  ["D"],
  p(r"\(V = 5t = 25\) m/s"))

q(34, "Oscillations",
  p("A particle executes SHM of amplitude A. The distance from the mean position when its's kinetic energy becomes equal to its potential energy is"),
  opts(r"\(\sqrt{2}A\)", r"\(\frac{1}{\sqrt{2}}A\)", r"\(\frac{1}{2}A\)", "2A"),
  ["B"],
  p("K.E. = P.E.",
    r"\(\frac{1}{2}m\omega^2(A^2 - x^2) = \frac{1}{2}m\omega^2x^2 \Rightarrow x = \pm\frac{A}{\sqrt{2}}\)"))

q(35, "Units and Measurement",
  p(r"In the equation \(\left[X + \frac{a}{Y^2}\right][Y - b] = RT\), X is pressure, Y is volume, R is universal gas constant and T is temperature. The physical quantity equivalent to the ratio \(\frac{a}{b}\) is :"),
  opts("Energy", "Pressure gradient", "Coefficient of viscosity", "Impulse"),
  ["A"],
  p(r"X and \(a/Y^2\) have same dimensions",
    "Y and b have same dimensions",
    r"\(\therefore\ [a] = [ML^5T^{-2}]\ ;\ [b] = [L^3]\)",
    r"\([a]/[b] = [ML^2T^{-2}]\) which is dimensions of energy."))

at(3)

q(36, "Kinetic Theory",
  p(r"The mean free path of molecules of a certain gas at STP is 1500 d, where d is the diameter of the gas molecules. While maintaining the standard pressure, the mean free path of the molecules at 373 K is approximately :"),
  opts("1098 d", "1500 d", "2049 d", "750d"),
  ["C"],
  p(r"formula of mean free path is \(\lambda = \frac{RT}{\sqrt{2}\pi d^2 N_A P}\)",
    r"\(\lambda \propto T\)",
    r"\(\frac{1500\,d}{\lambda} = \frac{273}{373} \Rightarrow \lambda = 2049\,d\)"))

q(37, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(37, 3, (140, 600, 540, 820), "two input waveforms against a common set of dashed time lines: input A starts at 1, drops to 0, rises to 1, then falls to 0 again; input B starts at 0 and alternates between 0 and 1 several times")),
  opts(img(37, 3, (170, 845, 540, 1060), "waveform (1): low, then high, low, high, low"),
       img(37, 3, (590, 855, 900, 1060), "waveform (2): low, high, low, high, low, high"),
       img(37, 3, (170, 1110, 540, 1310), "waveform (3): high, low, high, low, high"),
       img(37, 3, (590, 1110, 960, 1310), "waveform (4): low, high, low, high")),
  ["A"],
  p("Truth table for NAND gate is",
    r"<table><tr><th>A</th><th>B</th><th>\(Y = \overline{A \cdot B}\)</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>",
    "On the basis of given input A and B the truth table is",
    r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr></table>",
    "correct answer is (1)."),
  status='NEEDS_REVIEW',
  note="The source prints no question statement for Q37, only the input waveforms A and B and four output waveforms, so the gate (or circuit) is unknown and the answer cannot be checked. Copy the full question from the NTA paper (Resonance's working assumes a NAND gate) and check that output (1), the key in both sources, is right for it.")

at(4)

q(38, "Alternating Current",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> An AC circuit undergoes electrical resonance if it contains either a capacitor or an inductor.",
    "<strong>Statement II :</strong> An AC circuit containing a pure capacitor or a pure inductor consumes high power due to its non-zero power factor.",
    "In the light of above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false", "Both Statement I and Statement II are true",
       "Statement I is true but Statement II is false", "Statement I is false but statement II is true"),
  ["A"],
  p(r"At resonance power factor is = 0, therefore net reactance should be zero, therefore inductor &amp; capacitor must be present. Also power factor is zero for pure inductor or pure capacitor hence both the component consume zero average power."))

q(39, "Electric Charges and Fields",
  p(r"A 10\(\mu\)C charge is divided into two parts and placed at 1 cm distance so that the repulsive force between them is maximum. The charges of the two parts are :"),
  opts(r"5\(\mu\)C, 5\(\mu\)C", r"9\(\mu\)C, 1\(\mu\)C", r"8\(\mu\)C, 2\(\mu\)C", r"7\(\mu\)C, 3\(\mu\)C"),
  ["A"],
  p(r"\(F = \frac{Kq(Q - q)}{r^2}\)",
    r"F is max at \(q = Q/2 = 10/2 = 5\,\mu\)C"))

at(5)

q(40, "Gravitation",
  p(r"Two planets A and B of radii R and 1.5 R have densities \(\rho\) and \(\rho/2\) respectively. The ratio of acceleration due to gravity at the surface of B to A is :"),
  opts("2 : 1", "4 : 3", "2 : 3", "3 : 4"),
  ["D"],
  p("acceleration due to gravity",
    r"\(g = \frac{GM}{R^2} = \frac{4}{3}\pi G\rho R\)",
    r"\(\therefore \frac{g_2}{g_1} = \frac{\rho_2}{\rho_1} \times \frac{R_2}{R_1} = \frac{1}{2} \times 1.5 = \frac{3}{4}\)"),
  key='Verified on review (NTA key and Resonance: option 3)',
  note='Both keys give option (3), 2 : 3, but g = (4/3)(pi)G(rho)R gives g_B/g_A = (1/2)(1.5) = 3/4, so the ratio is 3 : 4 (option 4), as the printed working itself shows.')

q(41, "Gravitation",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> For a planet, if the ratio of mass of the planet to its radius increases, the escape velocity from the planet also increase",
    "<strong>Statement II :</strong> Escape velocity is independent of the radius of the planet.",
    "In the light of above statement choose the most appropriate answer from the options given below"),
  opts("Statement I is incorrect but statement II is correct", "Both Statement I and Statement II are correct",
       "Statement I is correct but statement II is incorrect", "Both Statement I and Statement II are incorrect"),
  ["C"],
  p("Statement 1 is correct &amp; Statement 2 is incorrect"))

q(42, "Nuclei",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A :</strong> The binding energy per nucleon is practically independent of the atomic number for nuclei of mass number in the range 30 to 170.",
    "<strong>Reason R :</strong> Nuclear force is short ranged.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both A and R true but R is NOT the correct explanation of A", "Both A and R are true and R is the correct explanation of A",
       "A is false but R is true", "A is true but R is false"),
  ["B"],
  p("Binding energy per nucleon is nearly same for nuclei of mass number ranging 30 to 170."))

at(6)

q(43, "Mechanical Properties of Fluids",
  p("Given below are two statements one is labelled as Assertion A and the other is labelled as Reason R",
    r"<strong>Assertion A :</strong> A spherical body of radius \((5 \pm 0.1)\) mm having a particular density is falling through a liquid of constant density. The percentage error in the calculation of its terminal velocity 4%",
    "<strong>Reason R :</strong> The terminal velocity of the spherical body falling through the liquid is inversely proportional to its radius.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A",
       "A is true but R is false", "Both A and R are true and R is the correct explanation of A"),
  ["C"],
  p("Terminal velocity of a sphere",
    r"\(\Rightarrow V_t \propto r^2\)",
    r"\(\Rightarrow \frac{\Delta V_t}{V_t} = 2 \cdot \frac{\Delta r}{r}\)",
    r"\(\Rightarrow \frac{\Delta V_t}{V_t} \times 100\% = 2\,\frac{(0.1)}{5} \times 100 = 4\%\)",
    r"Also \(V_t \propto r^2\)",
    "Reason R is false Option (3) is correct."))

q(44, "Moving Charges and Magnetism",
  p("An electron is moving along the positive x-axis. If the uniform magnetic field is applied parallel to the negative z-axis, then",
    "(A) The electron will experience magnetic force along positive y-axis",
    "(B) The electron will experience magnetic force along negative y-axis",
    "(C) The electron will continue to move along the positive x-axis",
    "(D) The electron will move along circular path in magnetic field",
    "Choose the correct answer from the options given below :"),
  opts("C and D only", "B and E only", "B and D only", "A and E only"),
  ["C"],
  p(r"Magnetic force \(\vec{F} = -e(\vec{v} \times \vec{B})\)",
    "Force will be along negative y-axis.",
    "Magnetic force &amp; velocity are perpendicular therefore path of electron is circle."),
  key='Verified on review (NTA key and Resonance: option 2)',
  note='The keys give option (2), B and E only, but the question as printed has no statement E. With the printed statements, the force -e(v x B) on the electron is along -y (B true) and it moves on a circle (D true), so the answer is option (3), B and D only, which the printed working supports.')

at(7)

q(45, "Thermodynamics",
  p(r"The initial pressure and volume of an ideal gas are \(P_0\) and \(V_0\). The final pressure of the gas when the gas is suddenly compressed to volume \(\frac{V_0}{4}\) will be :",
    r"(Given) \(\gamma\) = ratio of specific heats at constant pressure and at constant volume"),
  opts(r"\(P_0(4)^{\frac{1}{\gamma}}\)", r"\(P_0(4)^{\gamma}\)", r"\(4P_0\)", r"\(P_0\)"),
  ["B"],
  p("When gas is suddenly compressed, then processes is adiabatic.",
    r"Equation of gas for adiabatic process is \(PV^{\gamma}\) = constant.",
    r"\(\Rightarrow P_1V_1^{\gamma} = P_2V_2^{\gamma} \Rightarrow P_0V_0^{\gamma} = P_2\left(\frac{V_0}{4}\right)^{\gamma} \Rightarrow P_2 = P_0(4)^{\gamma}\)",
    "Option (2) is correct"),
  note="In the PDF, option (1) is printed with a stray extra 'P0 (4)' before the expression; it is read as P0(4)^(1/gamma).")

q(46, "Dual Nature of Radiation and Matter",
  p("Given below are two statement:",
    "<strong>Statement I :</strong> Out of microwaves, infrared rays and ultraviolet rays, ultraviolet rays are the most effective for the emission of electrons from a metallic surface.",
    "<strong>Statement II :</strong> Above the threshold frequency, the maximum kinetic energy of photoelectrons is inversely proportional to the frequency of the incident light.",
    "In the light of above statements, choose the correct answer from the options given below"),
  opts("Statement I is true but statement II is false", "Both statement I and statement II are true",
       "statement I is false but statement II is true", "Both Statement I and Statement II are false"),
  ["A"],
  p("Frequency of UV rays is greater than frequencies of microwave &amp; infrared rays therefore it is more effective for emission of electrons from a metallic surface.",
    r"\((K)_{max.} = h\nu - \phi\)"))

q(47, "Motion in a Straight Line",
  p("A passenger sitting in a train A moving at 90 km/h observes another train B moving in the opposite direction for 8 s. If the velocity of the train B is 54 km/h then length of train B is."),
  opts("200 m", "120 m", "320 m", "80 m"),
  ["C"],
  p(r"\((90 + 54)\,\frac{5}{18} \times 8 = \ell\)",
    r"\(\ell = 320\) m"))

at(8)

q(48, "Electrostatic Potential and Capacitance",
  p("In the network shown below, the charge accumulated in the capacitor in steady state will be",
    img(48, 8, (470, 160, 720, 335), "circuit: a 3 V battery (positive terminal on the left) and a 4 ohm resistor in the top branch, a 4 microfarad capacitor in series with a 6 ohm resistor in the middle branch, and a 6 ohm resistor in the bottom branch, all joined in parallel between the left and right wires")),
  opts(r"7.2\(\mu\)C", r"10.3 \(\mu\)C", r"1.8 \(\mu\)C", r"12 \(\mu\)C"),
  ["A"],
  p(r"\(i = \frac{3}{10}\)",
    r"\(q = 4 \times 6 \times \frac{3}{10} = \frac{36}{5} = 7.2\,\mu\)C"))

q(49, "Laws of Motion",
  p("A vehicle of mass 200 kg is moving along a levelled curved road of radius 70 m with angular velocity of 0.2 rad/s. The centripetal force acting on the vehicle is :"),
  opts("2240 N", "2800 N", "174 N", "560 N"),
  ["D"],
  p(r"Centripetal force \(F = m\omega^2 r = 200 \times (0.2)^2 \times 70 = 560\) N"))

q(50, "Wave Optics",
  p("In a Young's double slits experiment, the ratio of amplitude of light coming from slits is 2 : 1. The ratio of the maximum to minimum intensity in the interference pattern is :"),
  opts("9 : 4", "9 : 1", "2 : 1", "25 : 9"),
  ["B"],
  p(r"Given that \(\frac{A_1}{A_2} = 2\)",
    r"\(\frac{I_{max.}}{I_{min.}} = \left(\frac{A_1 + A_2}{A_1 - A_2}\right)^2 = 9\)"))

q(51, "Electromagnetic Induction",
  p(r"An insulated copper wire of 100 turns is wrapped around a wooden cylindrical core of the cross-sectional area 24 \(\mathrm{cm^2}\). The two ends of the wire are connected to a resistor. The total resistance in the circuit is 12\(\Omega\). If an externally applied uniform magnetic field in the core along its axis changes from 1.5 T in one direction to 1.5 T in the opposite direction, the charge flowing through a point in the circuit during the change of magnetic field will be ____ mC."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"Charge flows \(q = \left(\frac{\phi_1 - \phi_2}{R}\right) = \frac{2NBA}{R} = \frac{2 \times 100 \times 1.5 \times 24 \times 10^{-4}}{12} = 0.06\) C = 60 mC"),
  key='Verified on review (NTA key: 60, Resonance: 60)',
  note='The source asks for the charge in microcoulombs, but q = 2NBA/R = 2 x 100 x 1.5 x 24 x 10^-4 / 12 = 0.06 C = 60 mC, so the key 60 is in millicoulombs; the unit in the question has been corrected to mC and the arithmetic added to the working.')

at(9)

q(52, "System of Particles and Rotational Motion",
  p(r"A light rope is wound around a hollow cylinder of mass 5 kg and radius 70 cm. The rope is pulled with a force of 52.5 N. The angular acceleration of the cylinder will be ____ \(\mathrm{rad\ s^{-2}}\)"),
  [],
  {"value": 15, "tolerance": 0},
  p("Torque",
    r"\(\Rightarrow FR = mR^2\alpha\)",
    r"\(\alpha = \frac{F}{mR} = \frac{52.5}{5 \times 0.7} = 15\ \mathrm{rad/m^2}\)"),
  note="The printed working gives the unit of the answer as rad/m^2; it should be rad/s^2. The value 15 is unaffected.")

q(53, "Moving Charges and Magnetism",
  p(r"A straight wire AB of mass 40 g and length 50 cm is suspended by a pair of flexible leads in uniform magnetic field of magnitude 0.40 T as shown in the figure. The magnitude of the current required in the wire to remove the tension in the supporting leads is ____ A. (Take g = 10 \(\mathrm{ms^{-2}}\))",
    img(53, 9, (470, 500, 760, 745), "a horizontal wire AB hung from a fixed horizontal support by two vertical springs (flexible leads); a uniform magnetic field pointing into the page (crosses) fills the region around the wire")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(Bi\ell = mg\)",
    r"\(i = \frac{mg}{B\ell} = \frac{\frac{40}{1000} \times 10}{0.4 \times 0.5} = 2\)"))

q(54, "Electric Charges and Fields",
  p(r"Three point charges q, \(-2q\) and 2q are placed on x-axis at a distance x = 0, \(x = \frac{3}{4}R\) and x = R respectively from origin as shown. If \(q = 2 \times 10^{-6}\) C and R = 2 cm, the magnitude of net force experienced by the charge \(-2q\) is ____ N.",
    img(54, 9, (380, 1115, 830, 1310), "three point charges on the x-axis: q at x = 0, -2q at a distance 3/4 R from it and 2q at a distance R from it")),
  [],
  {"value": 5440, "tolerance": 0},
  p("Let the charges q, \\(-2q\\) and 2q be at A, B and C, with forces \\(F_{BA}\\) and \\(F_{BC}\\) on B.",
    r"\(F_{BA} = \frac{Kq(2q)}{\left(\frac{3}{4}R\right)^2}\) &amp; \(F_{BC} = \frac{K(2q)(2q)}{\left(\frac{R}{4}\right)^2}\)",
    r"\(F_B = F_{BC} - F_{BA} = \frac{544Kq^2}{9R^2} = 5440\)"))

at(10)

q(55, "Ray Optics and Optical Instruments",
  p(r"A bi convex lens of focal length 10 cm is cut in two identical parts along a plane perpendicular to the principal axis. The power of each lens after cut is ____ D."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(P = \frac{1}{f} = (\mu - 1)\left(\frac{2}{R}\right)\)",
    r"\(P' = \frac{1}{f'} = (\mu - 1)\left(\frac{1}{R}\right)\)",
    r"\(\frac{P'}{P} = \frac{1}{2} \Rightarrow P' = \frac{1}{2} \times \frac{1}{0.1} = 5\,\mathrm{D}\)"))

q(56, "Work, Energy and Power",
  p(r"A car accelerates from rest to u m/s. The energy spent in this process is E J. The energy required to accelerate the car from um m/s to 2u m/s is nE J. The value of n is"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(E_1 = \frac{1}{2}mu^2 - 0 = \frac{1}{2}mu^2 = E\)",
    r"\(E_2 = \frac{1}{2}m(2u)^2 - \frac{1}{2}mu^2 = \frac{3}{2}mu^2 = 3E\)"))

q(57, "Waves",
  p("In an experiment with tonometer when a mass of 180 g is attached to the string, it vibrates with fundamental frequency of 30 Hz. When a mass m is attached, the string vibrates with fundamental frequency of 50 Hz. The value of m is ____ g."),
  [],
  {"value": 500, "tolerance": 0},
  p(r"Fundamental frequency \(f = \frac{1}{2\ell}\sqrt{\frac{T}{\mu}}\)",
    r"\(\frac{f_2}{f_1} = \sqrt{\frac{T_2}{T_1}}\)",
    r"\(\left(\frac{50}{30}\right)^2 = \frac{mg}{180g} \Rightarrow m = 500\) g"))

at(11)

q(58, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown, the energy stored in the capacitor is n \(\mu\)J. The value of n is",
    img(58, 11, (410, 190, 760, 365), "a 12 V battery on the left connected to a bridge: the upper left arm is 3 ohm and the upper right arm is 4 ohm, the lower left arm is 9 ohm and the lower right arm is 2 ohm, and a 6 microfarad capacitor joins the left and right corners of the bridge")),
  [],
  {"value": 75, "tolerance": 0},
  p(r"\(I_1 = \frac{12}{3 + 9} = 1\) A",
    r"\(I_2 = \frac{12}{4 + 2} = 2\) A",
    img(58, 11, (400, 585, 780, 772), "the same bridge with corners labelled A (top), B (bottom), C (left) and D (right); current I1 flows through the 3 ohm and 9 ohm arms and I2 through the 4 ohm and 2 ohm arms; the 6 microfarad capacitor joins C and D; the 12 V battery is across A and B"),
    r"\(V_A - V_C = 3I_1 = 3\) V &emsp; .....(1)",
    r"\(V_A - V_D = 2 \times 4 = 8\) V &emsp; ......(2)",
    "Subtracting equation (1) from equation (2)",
    r"\(V_C - V_D = 5\) V \(\Rightarrow V = 5\) V",
    r"\(U = \frac{1}{2}CV^2 = \frac{1}{2} \times 6 \times 5^2 = 75\,\mu\)J"))

q(59, "Thermal Properties of Matter",
  p(r"Two plates A and B have thermal conductivities 84 \(\mathrm{Wm^{-1}K^{-1}}\) and 126 \(\mathrm{Wm^{-1}K^{-1}}\) respectively. They have same surface area and same thickness. They are placed in contact along their surfaces. If the temperatures of the outer surface of A and B are kept at \(100^\circ\)C and \(0^\circ\)C respectively, then the temperature of the surface of contact in steady state is ____ \(^\circ\)C."),
  [],
  {"value": 40, "tolerance": 0},
  p(img(59, 11, (165, 1125, 375, 1300), "two plates A and B side by side in contact, with the outer face of A at 100 degrees C, the outer face of B at 0 degrees C and the contact surface at temperature T"),
    "Let the temperature of contact surface is T, then",
    r"\(H_A = H_B\)",
    r"\(\frac{K_AA(T_A - T)}{L} = \frac{K_BA(T - T_B)}{L}\)",
    r"\(84(100 - T) = 126\,(T - 0)\)",
    r"\(2(100 - T) = 3T\)",
    r"\(200 - 2T = 3T\)",
    r"\(T = 40^\circ\)C"))

at(12)

q(60, "Atoms",
  p(r"An atom absorbs a photon of wavelength 500 nm and emits another photon of wavelength 600 nm. The net energy absorbed by the atom in this process is n \(\times 10^{-4}\) eV. The value of n is ____",
    r"(Take \(h = 6.6 \times 10^{-34}\) Js) and \(c = 3 \times 10^8\) m/s"),
  [],
  {"value": 4125, "tolerance": 0},
  p(r"\(E = E_1 - E_2 = \frac{hc}{\lambda_1} - \frac{hc}{\lambda_2} = hc\left(\frac{1}{\lambda_1} - \frac{1}{\lambda_2}\right)\)",
    r"\(= 6.6 \times 10^{-34} \times 3 \times 10^8\left(\frac{1}{500 \times 10^{-9}} - \frac{1}{600 \times 10^{-9}}\right)\)",
    r"\(= 6.6 \times 10^{-20}\) J",
    r"\(= \frac{6.6 \times 10^{-20}}{1.6 \times 10^{-19}}\) eV \(= 4.125 \times 10^{-1}\) eV \(= 4125 \times 10^{-4}\) eV"))

paper.save()
