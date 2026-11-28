"""2 Apr 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Moving Charges and Magnetism",
  p("In a moving coil galvanometer, two moving coils M<sub>1</sub> and M<sub>2</sub> have the following particulars:",
    r"\(R_1 = 5\ \Omega\), \(N_1 = 15\), \(A_1 = 3.6 \times 10^{-3}\) m<sup>2</sup>, \(B_1 = 0.25\) T",
    r"\(R_2 = 7\ \Omega\), \(N_2 = 21\), \(A_2 = 1.8 \times 10^{-3}\) m<sup>2</sup>, \(B_2 = 0.50\) T",
    "Assuming that torsional constant of the springs are same for both coils, what will be the ratio of voltage sensitivity of M<sub>1</sub> and M<sub>2</sub>?"),
  opts("1 : 3", "1 : 1", "1 : 4", "1 : 2"),
  ["B"],
  p(r"V.S. \(= \frac{\theta}{IR}\)",
    r"\(C\theta = NIAB\)",
    r"\(\frac{\theta}{IR} = \frac{NAB}{CR}\)"))

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the digital circuit shown in the figure, for the given inputs the P and Q values are:",
    img(27, 2, (385, 510, 789, 668), "inputs A = 1 and B = 1 feed a NAND gate; A and B are also inverted and fed to an OR gate; P is the AND of the NAND output and the OR output; Q is the NOR of the inverted NAND output and the OR output")),
  opts("P = 0, Q = 1", "P = 0, Q = 0", "P = 1, Q = 0", "P = 1, Q = 1"),
  ["B"],
  p(r"\(P = \left(\overline{A \cdot B}\right) \cdot \left(\bar{A} + \bar{B}\right)\)",
    r"\(Q = \overline{\overline{\overline{A \cdot B}} + \left(\bar{A} + \bar{B}\right)} = \left(\overline{A \cdot B}\right) \cdot \overline{\left(\bar{A} + \bar{B}\right)}\)",
    "A = 1",
    "B = 1",
    r"\(\therefore\) P = 0 and Q = 0"),
  note="Solution corrected: source wrote Q as a double-barred A.B times (A-bar + B-bar); Q is the NOR of the inverted NAND output and the OR output.")

q(28, "Waves",
  p("A sinusoidal wave of wavelength 7.5 cm travels a distance of 1.2 cm along the x-direction in 0.3 sec. The crest P is at x = 0 at t = 0 sec and maximum displacement of the wave is 2 cm. Which equation correctly represents this wave?"),
  opts("y = 2cos(0.83x − 3.35t) cm", "y = 2cos(0.13x − 0.5t) cm", "y = 2sin(0.83x − 3.5t) cm", "y = 2cos(3.35x − 0.83t) cm"),
  ["A"],
  p("A = 2 cm",
    r"\(\lambda = 7.5\) cm",
    r"\(V = \frac{S}{t} = \frac{1.2}{0.3} = 4\) cm/s",
    r"\(k = \frac{2\pi}{\lambda} = \frac{2\pi}{7.5} = 0.83\)",
    r"\(\omega = kV = 0.83 \times 4 = 3.35\)"))

q(29, "Electromagnetic Induction",
  p(r"A solenoid having area A and length '\(\ell\)' is filled with a material having relative permeability 2. The magnetic energy stored in the solenoid is :"),
  opts(r"\(\frac{B^2 A\ell}{4\mu_0}\)", r"\(\frac{B^2 A\ell}{\mu_0}\)", r"\(B^2 A\ell\)", r"\(\frac{B^2 A\ell}{2\mu_0}\)"),
  ["A"],
  p(r"\(U = \frac{B^2 A\ell}{2\mu_0\mu_r} = \frac{B^2 A\ell}{4\mu_0}\)"))

at(3)

q(30, "Electrostatic Potential and Capacitance",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<strong>Assertion (A):</strong> Net dipole moment of a polar linear isotropic dielectric substance is not zero even in the absence of an external electric field.",
    "<strong>Reason (R):</strong> In absence of an external electric field, the different permanent dipoles of a polar dielectric substance are oriented in random directions.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("(A) is correct but (R) is not correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "(A) is not correct but (R) is correct"),
  ["D"],
  p("Reason is definition of polar dielectric substance."))

q(31, "System of Particles and Rotational Motion",
  p("The moment of inertia of a circular ring of mass M and diameter r about a tangential axis lying in the plane of the ring is:"),
  opts(r"\(\frac{3}{8}Mr^2\)", r"\(\frac{3}{2}Mr^2\)", r"\(2Mr^2\)", r"\(\frac{1}{2}Mr^2\)"),
  ["A"],
  p(r"\(I = \frac{3}{2}M\left(\frac{r}{2}\right)^2 = \frac{3}{8}Mr^2\)",
    r"Radius \(= \frac{\text{diameter}}{2} = \frac{r}{2}\)"))

q(32, "Units and Measurement",
  p(r"If \(\mu_0\) and \(\epsilon_0\) are the permeability and permittivity of free space, respectively, then the dimension of \(\left(\frac{1}{\mu_0 \epsilon_0}\right)\) is :"),
  opts(r"\(\frac{T^2}{L}\)", r"\(\frac{L}{T^2}\)", r"\(\frac{L^2}{T^2}\)", r"\(\frac{T^2}{L^2}\)"),
  ["C"],
  p(r"\(\frac{1}{\sqrt{\mu_0\varepsilon_0}} = c\)  \(\therefore \frac{1}{\mu_0\varepsilon_0} = c^2 = \frac{L^2}{T^2}\)"))

q(33, "Laws of Motion",
  p(img(33, 3, (170, 1050, 465, 1240), "a block of weight mg hangs from a ceiling by two strings: T1 at 60° to the horizontal on the left and T2 at 30° to the horizontal on the right"),
    "A body of mass 1 kg is suspended with the help of two strings making angles as shown in figure. Magnitudes of tensions T<sub>1</sub> and T<sub>2</sub>, respectively, are (in N):",
    "(Take acceleration due to gravity 10 m/s<sup>2</sup>)"),
  opts(r"\(5, 5\sqrt{3}\)", "5, 5", r"\(5\sqrt{3}, 5\sqrt{3}\)", r"\(5\sqrt{3}, 5\)"),
  ["D"],
  p("m = 1 kg",
    r"\(\frac{T_1}{\sin 120^\circ} = \frac{T_2}{\sin 150^\circ} = \frac{mg}{\sin 90^\circ}\)",
    r"\(T_1 = mg\sin 120^\circ = 5\sqrt{3}\)",
    r"\(T_2 = mg\sin 150^\circ = 5\)"))

at(4)

q(34, "Nuclei",
  p(r"Energy released when two deuterons (<sub>1</sub>H<sup>2</sup>) fuse to form a helium nucleus (<sub>2</sub>He<sup>4</sup>) is :",
    "(Given : Binding energy per nucleon of <sub>1</sub>H<sup>2</sup> = 1.1 MeV and binding energy per nucleon of <sub>2</sub>He<sup>4</sup> = 7.0 MeV)"),
  opts("23.6 MeV", "26.8 MeV", "5.9 MeV", "8.1 MeV"),
  ["A"],
  p(r"\(Q = BE_{\text{product}} - BE_{\text{reactant}} = 4 \times 7 - 4 \times 1.1\) MeV",
    "= 28 − 4.4 = 23.6 MeV"))

q(35, "Electrostatic Potential and Capacitance",
  p("Two large plane parallel conducting plates are kept 10 cm apart as shown in figure. The potential difference between them is V. The potential difference between the points A and B (shown in the figure) is:",
    img(35, 4, (430, 500, 760, 700), "two parallel plates 10 cm apart; point C on the perpendicular line between the plates, A 3 cm above C, B on the line with AB = 5 cm")),
  opts(r"\(\frac{2}{5}V\)", "1V", r"\(\frac{3}{4}V\)", r"\(\frac{1}{4}V\)"),
  ["A"],
  p("E(10) = V",
    "E(4) = V'",
    r"\(\frac{V'}{V} = \frac{4}{10}\)",
    r"\(V' = \frac{2}{5}V\)"))

q(36, "Motion in a Plane",
  p("A sportsman runs around a circular track of radius r such that he traverses the path ABAB. The distance travelled and displacement, respectively, are",
    img(36, 4, (490, 1025, 700, 1165), "circular track of radius r with A and B at the two ends of a diameter")),
  opts(r"\(3\pi r, 2r\)", r"\(2r, 3\pi r\)", r"\(\pi r, 3r\)", r"\(3\pi r, \pi r\)"),
  ["A"],
  p(r"distance = \(3\pi r\)",
    "displacement = 2r"))

at(5)

q(37, "Electric Charges and Fields",
  p(r"Consider a circular loop that is uniformly charged and has a radius \(a\sqrt{2}\). Find the position along the positive z-axis of the Cartesian coordinate system where the electric field is maximum if the ring was assumed to be placed in xy plane at the origin:"),
  opts("a", "a/2", r"\(a/\sqrt{2}\)", "0"),
  ["A"],
  p(r"\(E = \frac{kQx}{(R^2 + x^2)^{3/2}}\)",
    r"\(E_{max}\) at \(x = \frac{R}{\sqrt{2}} = \frac{a\sqrt{2}}{\sqrt{2}} = a\)"))

q(38, "Units and Measurement",
  p(r"Given a charge q, current I and permeability of vacuum \(\mu_0\). Which of the following quantity has the dimension of momentum?"),
  opts(r"\(\frac{q\mu_0}{I}\)", r"\(q^2\mu_0 I\)", r"\(q\mu_0 I\)", r"\(\frac{qI}{\mu_0}\)"),
  ["C"],
  p(r"\(r = \frac{mv}{qB}\)",
    r"\(mv = qBr\)",
    r"\(= q \cdot \frac{\mu_0 I}{2\pi r} r = \frac{\mu_0 qI}{2\pi}\)"))

q(39, "Dual Nature of Radiation and Matter",
  p(r"An electron with mass 'm' with an initial velocity (t = 0) \(\vec{v} = v_0\hat{i}\ (v_0 \gt 0)\) enters a magnetic field \(\vec{B} = B_0\hat{j}\). If the initial de-Broglie wavelength at t = 0 is \(\lambda_0\) then its value after time 't' would be :"),
  opts(r"\(\frac{\lambda_0}{\sqrt{1 + \frac{e^2B_0^2t^2}{m^2}}}\)", r"\(\lambda_0\)",
       r"\(\lambda_0\sqrt{1 + \frac{e^2B_0^2t^2}{m^2}}\)", r"\(\frac{\lambda_0}{\sqrt{1 - \frac{e^2B_0^2t^2}{m^2}}}\)"),
  ["B"],
  p(r"speed does not change due to magnetic field that's why \(\lambda_{\text{debroglie}}\) remains unchanged"))

q(40, "Thermodynamics",
  p("Identify the characteristics of an adiabatic process in a monoatomic gas.",
    "(A) Internal energy is constant.",
    "(B) Work done in the process is equal to the change in internal energy.",
    "(C) The product of temperature and volume is a constant.",
    "(D) The product of pressure and volume is a constant.",
    "(E) The work done to change the temperature from T<sub>1</sub> to T<sub>2</sub> is proportional to (T<sub>2</sub> − T<sub>1</sub>).",
    "Choose the correct answer from the options given below:"),
  opts("(A), (C), (D) only", "(B), (D) only", "(A), (C), (E) only", "(B), (E) only"),
  ["D"],
  p("Q = 0",
    r"\(\Delta U + W = 0\)",
    r"\(\Delta U = -W\)",
    r"\(\Delta U = W_{\text{on the gas}}\)",
    r"\(W = \frac{nR\Delta T}{1 - \gamma}\)"))

at(6)

q(41, "Thermal Properties of Matter",
  p("Match <strong>List – I</strong> with <strong>List – II</strong>",
    "<table><tr><th>List – I</th><th>List – II</th></tr>"
    "<tr><td>(A) Heat capacity of body</td><td>(I) J kg<sup>−1</sup></td></tr>"
    "<tr><td>(B) Specific heat capacity of body</td><td>(II) J K<sup>−1</sup></td></tr>"
    "<tr><td>(C) Latent heat</td><td>(III) J kg<sup>−1</sup> K<sup>−1</sup></td></tr>"
    "<tr><td>(D) Thermal conductivity</td><td>(IV) J m<sup>−1</sup> K<sup>−1</sup> s<sup>−1</sup></td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(III), (B)-(IV), (C)-(I), (D)-(II)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)"),
  ["C"],
  p(r"Heat capacity \(= \frac{Q}{\Delta t} = \frac{\text{J}}{\text{K}}\)",
    r"Specific heat capacity \(= \frac{Q}{m\Delta t} = \frac{\text{J}}{\text{kg K}}\)",
    r"Latent heat \(= \frac{Q}{m} = \frac{\text{J}}{\text{kg}}\)",
    r"Thermal conductivity \(K = \frac{\text{J}}{\text{s m K}}\)"))

q(42, "Ray Optics and Optical Instruments",
  p("Two identical objects are placed in front of convex mirror and concave mirror having same radii of curvature of 12 cm, at same distance of 18 cm from the respective mirrors. The ratio of sizes of the images formed by convex mirror and by concave mirror is:"),
  opts("1/2", "3", "2", "1/3"),
  ["A"],
  p(r"\(m = \frac{f}{f - u}\)",
    r"\(m_1 = \frac{+6}{6 + 18} = +\frac{1}{4}\)",
    r"\(m_2 = \frac{-6}{-6 + 18} = -\frac{1}{2}\)"))

q(43, "Mechanical Properties of Fluids",
  p("Two water drops each of radius 'r' coalesce to form a bigger drop. If 'T' is the surface tension, the surface energy released in this process is:"),
  opts(r"\(4\pi r^2 T\left[1 + \sqrt{2}\right]\)", r"\(4\pi r^2 T\left[2 - 2^{2/3}\right]\)",
       r"\(4\pi r^2 T\left[\sqrt{2} - 1\right]\)", r"\(4\pi r^2 T\left[2 - 2^{1/3}\right]\)"),
  ["B"],
  p(r"\(\because 2 \cdot \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3\)",
    r"\(\therefore R = 2^{1/3} r\)",
    r"\(E = U_i - U_f = 2T \cdot 4\pi r^2 - 4\pi R^2 T\)",
    r"\(= 4\pi r^2 T\left[2 - 2^{2/3}\right]\)"))

at(7)

q(44, "Ray Optics and Optical Instruments",
  p(r"A bi-convex lens has radius of curvature of both the surfaces same as 1/6 cm. If this lens is required to be replaced by another convex lens having different radii of curvatures on both sides (\(R_1 \neq R_2\)), without any change in lens power then possible combination of R<sub>1</sub> and R<sub>2</sub> is:"),
  opts(r"\(\frac{1}{5}\) cm and \(\frac{1}{7}\) cm", r"\(\frac{1}{3}\) cm and \(\frac{1}{7}\) cm",
       r"\(\frac{1}{6}\) cm and \(\frac{1}{9}\) cm", r"\(\frac{1}{3}\) cm and \(\frac{1}{3}\) cm"),
  ["A"],
  p(r"\(\frac{1}{R_1} - \frac{1}{R_2} = 6 - (-6) = 12\)",
    "In option (A)",
    r"\(\frac{1}{R_1} - \frac{1}{R_2} = 5 - (-7) = 12\)"))

q(45, "Atoms",
  p(r"Assuming the validity of Bohr's atomic model for hydrogen like ions the radius of Li<sup>++</sup> ion in its ground state is given by \(\frac{1}{X}a_0\) where X = ______ (Where a<sub>0</sub> is the first Bohr's radius.)"),
  opts("3", "9", "2", "1"),
  ["A"],
  p(r"\(r_n = \frac{n^2}{3}a_0 = \frac{1^2}{3}a_0 = \frac{a_0}{3}\)",
    r"\(\therefore X = 3\)"))

q(46, "Gravitation",
  p(r"A satellite of mass 1000 kg is launched to revolve around the earth in an orbit at a height of 270 km from the earth's surface. Kinetic energy of the satellite in this orbit is ______ \(\times 10^{10}\) J. (Mass of earth = \(6 \times 10^{24}\) kg, Radius of earth = \(6.4 \times 10^6\) m, Gravitational constant = \(6.67 \times 10^{-11}\) N m<sup>2</sup> kg<sup>−2</sup>)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(KE = \frac{1}{2}mv_0^2\)",
    r"\(= \frac{1}{2}m\frac{GM}{r} = \frac{GMm}{2(R + h)}\)",
    r"\(= \frac{6.67 \times 10^{-11} \times 6 \times 10^{24} \times 1000}{2 \times 6.67 \times 10^6} \approx 3 \times 10^{10}\) J"),
  note="Solution corrected: source's last line read approximately 6 × 10^10 J; GMm/(2(R+h)) evaluates to 3 × 10^10 J, matching Ans. 3.")

q(47, "Ray Optics and Optical Instruments",
  p(r"A ray of light suffers minimum deviation when incident on a prism having angle of the prism equal to 60°. The refractive index of the prism material is \(\sqrt{2}\). The angle of incidence (in degrees) is ____"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"For \(\delta_{min}\), \(r = \frac{A}{2} = 30^\circ\)",
    r"\(\therefore 1 \sin i = \sqrt{2}\sin r\)",
    r"\(\sin i = \sqrt{2}\sin 30^\circ = \frac{1}{\sqrt{2}}\)",
    r"\(\therefore i = 45^\circ\)"))

at(8)

q(48, "Kinetic Theory",
  p(r"The internal energy of air in 4 m × 4 m × 3 m sized room at 1 atmospheric pressure will be ____ \(\times 10^6\) J. (Consider air as diatomic molecule)"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(U = \frac{5}{2}nRT = \frac{5}{2}PV\)",
    r"\(= \frac{5}{2} \times 10^5 \times 4 \times 4 \times 3 = 12 \times 10^6\) J"))

q(49, "Mechanical Properties of Solids",
  p("The length of a light string is 1.4 m when the tension on it is 5 N. If the tension increases to 7 N, the length of the string is 1.56 m. The original length of the string is ________ m."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(5 = k(1.4 - \ell)\) ...(1)",
    r"\(7 = k(1.56 - \ell)\) ...(2)",
    r"\(\frac{5}{7} = \frac{1.4 - \ell}{1.56 - \ell}\)",
    r"\(7.8 - 5\ell = 9.8 - 7\ell\)",
    r"\(2\ell = 2\)",
    r"\(\ell = 1\)"),
  note="Solution corrected: source wrote the extensions as (l − 1.4) and (l − 1.56); extension is (stretched length − original length).")

q(50, "System of Particles and Rotational Motion",
  p(img(50, 8, (170, 690, 290, 855), "wheel hung from a ceiling bracket, free to rotate about its centre, with a string over its rim pulled down by a 10 N force"),
    "A wheel of radius 0.2 m rotates freely about its center when a string that is wrapped over its rim is pulled by force of 10 N as shown in figure. The established torque produces an angular acceleration of 2 rad/s<sup>2</sup>. Moment of inertia of the wheel is_____ kg m<sup>2</sup>. (Acceleration due to gravity = 10 m/s<sup>2</sup>)."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\tau = I\alpha\)",
    r"\(10(0.2) = I(2)\)",
    r"\(I = 1\) kg m<sup>2</sup>"))

paper.save()
