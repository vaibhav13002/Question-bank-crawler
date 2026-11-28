"""31 Jan 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s2-phy")
q, img, at = paper.q, paper.img, paper.at


def tt(y):
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{v}</td></tr>" for (a, b), v in zip([(0, 0), (1, 0), (0, 1), (1, 1)], y))
    return f"<table><tr><th>A</th><th>B</th><th>Y</th></tr>{rows}</table>"


at(1)

q(1, "Gravitation",
  p(r"The mass of the moon is \(\frac{1}{144}\) times the mass of a planet and its diameter is \(\frac{1}{16}\) times the diameter of a planet. If the escape velocity on the planet is v, the escape velocity on the moon will be"),
  opts(r"\(\frac{v}{12}\)", r"\(\frac{v}{6}\)", r"\(\frac{v}{4}\)", r"\(\frac{v}{3}\)"),
  ["D"],
  p(r"\(v_e = \sqrt{\frac{2GM}{r}}\)",
    r"\(\Rightarrow \frac{v_1}{v_2} = \sqrt{\frac{M_1R_2}{M_2R_1}}\)",
    r"\(\Rightarrow \frac{v}{v_m} = \sqrt{\frac{M_1}{\frac{1}{144}M_1} \times \frac{\frac{1}{16}R_1}{R_1}} = \sqrt{9} = 3\)"))

q(2, "Moving Charges and Magnetism",
  p(r"A uniform magnetic field of \(2 \times 10^{-3}\) T acts along positive Y-direction. A rectangular loop of sides 20 cm and 10 cm with current of 5 A is in Y–Z plane. The current is in anticlockwise sense with reference to negative X axis. Magnitude and direction of the torque is"),
  opts(r"\(2 \times 10^{-4}\) N-m along positive Z-direction",
       r"\(2 \times 10^{-4}\) N-m along negative Z-direction",
       r"\(2 \times 10^{-4}\) N-m along positive Y-direction",
       r"\(2 \times 10^{-4}\) N-m along positive X-direction"),
  ["B"],
  p(r"m = iA",
    r"\(\tau = iAB\)",
    r"\(\tau = 5 \times 200 \times 10^{-4} \times 2 \times 10^{-3}\)",
    r"\(= 2 \times 10^{-4}\) Nm",
    r"\(\hat{M} = -\hat{i}\) ; \(\hat{B} = \hat{j}\)",
    r"\(\hat{M} \times \hat{B} \parallel -\hat{i} \times \hat{j} \parallel -\hat{k}\)"))

q(3, "Electromagnetic Waves",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> Electromagnetic waves carry energy as they travel through space and this energy is equally shared by the electric and magnetic fields.",
    "<strong>Statement II:</strong> When electromagnetic waves strike a surface, a pressure is exerted on the surface.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below:"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect"),
  ["A"],
  p(r"\(\Rightarrow\) EMW carries energy shared equally in magnetic and electric field.",
    r"\(\Rightarrow\) EMW carrying momentum exerts force."))

at(2)

q(4, "Kinetic Theory",
  p("A gas mixture consists of 8 moles of argon and 6 moles of oxygen at temperature T. Neglecting all vibrational modes, the total internal energy of the system is"),
  opts("27 RT", "20 RT", "21 RT", "29 RT"),
  ["A"],
  p(r"\(U = \sum n_i \frac{f_i}{2} RT\)",
    r"\(= 8 \times \frac{3}{2}R \times T + 6 \times \frac{5}{2}RT\)",
    "= 27 RT"))

q(5, "Dual Nature of Radiation and Matter",
  p("In a photoelectric effect experiment a light of frequency 1.5 times the threshold frequency is made to fall on the surface of photosensitive material. Now if the frequency is halved and intensity is doubled, the number of photo electrons emitted will be"),
  opts("halved", "doubled", "quadrupled", "Zero"),
  ["D"],
  p(r"\(f_i = 1.5 f_o\)",
    r"\(f_{ii} = 0.75 f_o \lt f_o\)",
    r"\(\Rightarrow\) No electrons emitted"))

q(6, "Wave Optics",
  p("When unpolarized light is incident at an angle of 60° on a transparent medium from air, the reflected ray is completely polarized. The angle of refraction in the medium is"),
  opts("30°", "45°", "60°", "90°"),
  ["A"],
  p(img(6, 2, (185, 850, 445, 1065), "incident ray at 60° to the normal, reflected ray r at 30° above the surface, refracted ray t at 30° to the normal, reflected and refracted rays at 90°"),
    r"\(\Rightarrow\) r = 30°"))

q(7, "Nuclei",
  p("The mass number of nucleus having radius equal to half of the radius of nucleus with mass number 192 is"),
  opts("40", "20", "32", "24"),
  ["D"],
  p(r"\(r_2 = \frac{r_1}{2}\), \(N_2 = ?\), \(N_1 = 192\)",
    r"\(\left(\frac{r_1}{r_2}\right)^3 = \frac{N_1}{N_2}\)",
    r"\(8 = \frac{192}{N_2} \Rightarrow N_2 = 24\)"))

at(3)

q(8, "Units and Measurement",
  p(r"Consider two physical quantities A and B related to each other as \(E = \frac{B - x^2}{At}\) where E, x and t have dimensions of energy, length and time respectively. The dimension of AB is"),
  opts(r"\(L^{-2}M^{1}T^{0}\)", r"\(L^{-2}M^{-1}T^{1}\)", r"\(L^{0}M^{-1}T^{1}\)", r"\(L^{2}M^{-1}T^{1}\)"),
  ["D"],
  p(r"\(E = \frac{B - x^2}{At} \Rightarrow B \equiv L^2\)",
    r"and, \(A \equiv \frac{L^2}{[Et]}\)",
    r"\(= \frac{L^2}{ML^2T^{-2}} \cdot T\)",
    r"\(A \equiv M^{-1}T\)",
    r"\(\therefore AB = M^{-1}L^2T\)"))

q(9, "Units and Measurement",
  p("The measured value of the length of a simple pendulum is 20 cm with 2 mm accuracy. The time for 50 oscillations was measured to be 40 seconds with 1 second resolution. From these measurements, the accuracy in the measurement of acceleration due to gravity is N%. The value of N is"),
  opts("5", "8", "4", "6"),
  ["D"],
  p(r"\(T = 2\pi\sqrt{\frac{L}{g}} \Rightarrow g = \frac{4\pi^2L}{T^2}\)",
    r"\(\frac{\Delta g}{g} = \frac{\Delta L}{L} + \frac{2\Delta T}{T}\)",
    r"\(\frac{\Delta g}{g} \times 100 = \left(\frac{2}{200} + \frac{2}{40}\right) \times 100\)",
    "= 1 + 5 = 6%"))

q(10, "Waves",
  p(r"The speed of sound in oxygen at S.T.P. will be approximately (given, R = 8.3 JK<sup>–1</sup>, \(\gamma = 1.4\))"),
  opts("310 m/s", "333 m/s", "325 m/s", "341 m/s"),
  ["A"],
  p(r"\(\therefore v = \sqrt{\frac{\gamma RT}{M_0}} \Rightarrow v = \sqrt{\frac{1.4 \times 8.3 \times 273.15}{32 \times 10^{-3}}} = 314\) m/s"))

q(11, "Laws of Motion",
  p(img(11, 3, (185, 1078, 352, 1242), "5 kg block on a rough incline of angle 30° with μ = 0.1"),
    r"A block of mass 5 kg is placed on a rough inclined surface as shown in the figure. If \(\vec{F}_1\) is the force required to just move the block up the inclined plane and \(\vec{F}_2\) is the force required to just prevent the block from sliding down, then the value of \(|\vec{F}_1| - |\vec{F}_2|\) is [Use g = 10 m/s<sup>2</sup>]"),
  opts("10 N", r"\(\frac{5\sqrt{3}}{2}\) N", r"\(50\sqrt{3}\) N", r"\(25\sqrt{3}\) N"),
  ["A", "B", "C", "D"],
  p(r"\(F_1 = mg\sin\theta + \mu mg\cos\theta\)",
    r"\(F_2 = mg\sin\theta - \mu mg\cos\theta\)",
    r"\(F_1 - F_2 = 2\mu mg\cos\theta\)",
    r"\(= 2 \times 0.1 \times 5 \times 10 \times \frac{\sqrt{3}}{2}\)",
    r"\(= 5\sqrt{3}\) N",
    "No option is correct."),
  status="BONUS",
  key="Career Point: no option is correct",
  note="Bonus: F1 − F2 = 2μmg cos30° = 5√3 N ≈ 8.66 N; none of the options (10, 5√3/2, 50√3, 25√3 N) matches.")

at(4)

q(12, "Alternating Current",
  p(r"An AC voltage V = 20 sin 200πt is applied to a series LCR circuit which drives a current \(I = 10\sin\left(200\pi t + \frac{\pi}{3}\right)\). The average power dissipated in"),
  opts("50 W", "200 W", "173.2 W", "21.6 W"),
  ["A"],
  p(r"\(P = I_{rms}V_{rms}\cos\theta\)",
    r"\(= \frac{20}{\sqrt{2}} \times \frac{10}{\sqrt{2}} \times \cos\frac{\pi}{3}\)",
    r"\(\Rightarrow P = 50\) W"))

q(13, "Current Electricity",
  p(r"The resistance per centimeter of a meter bridge wire is r, with X Ω resistance in left gap. Balancing length from left end is at 40 cm with 25 Ω resistance in right gap. Now the wire is replaced by another wire of 2r resistance per centimeter. The new balancing length for same settings will be at"),
  opts("10 cm", "20 cm", "40 cm", "80 cm"),
  ["C"],
  p(img(13, 4, (190, 825, 495, 950), "meter bridge with X in left gap and R in right gap, balancing lengths l1 and l2"),
    r"\(\frac{X}{R} = \frac{l_1}{l_2}\) is independent of area"))

q(14, "Mechanical Properties of Fluids",
  p("A small spherical ball of radius r, falling through a viscous medium of negligible density has terminal velocity ‘v’. Another ball of the same mass but of radius 2r, falling through the same viscous medium will have terminal velocity"),
  opts("4v", r"\(\frac{v}{2}\)", "2v", r"\(\frac{v}{4}\)"),
  ["B"],
  p(r"\(mg = 6\pi\eta rv\)",
    r"\(\Rightarrow \frac{v_1}{v_2} = \frac{r_2}{r_1} \Rightarrow \frac{v}{v_2} = \frac{2r}{r}\)"))

q(15, "Electric Charges and Fields",
  p(r"Force between two point charges \(q_1\) and \(q_2\) placed in vacuum at ‘r’ cm apart is F. Force between them when placed in a medium having dielectric constant K = 5 at ‘r/5’ cm apart will be"),
  opts("F/25", "25F", "5F", "F/5"),
  ["C"],
  p(r"\(F = \frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{kr^2}\)",
    r"\(\Rightarrow \frac{F_1}{F_2} = \frac{\frac{1}{r^2}}{\frac{1}{k\left(\frac{r}{5}\right)^2}} = 5 \times \frac{1}{25}\)",
    r"\(\Rightarrow F_2 = 5F_1\)"))

at(5)

q(16, "Current Electricity",
  p("By what percentage will the illumination of the lamp decrease if the current drops by 20%?"),
  opts("26%", "56%", "36%", "46%"),
  ["C"],
  p(r"Brightness \(\propto\) Power",
    r"\(\Rightarrow P = i^2R\), \(i \to \frac{4i}{5}\)",
    r"\(\frac{P}{P'} = \frac{i^2R}{\left(\frac{4}{5}i\right)^2R} = \frac{25}{16}\)",
    r"\(\Rightarrow \frac{16}{25}P = P'\)",
    r"\(\Rightarrow \left|\frac{P' - P}{P} \times 100\right| = \frac{9}{25} \times 100 = 36\%\)"))

q(17, "Work, Energy and Power",
  p(r"A body of mass 2 kg begins to move under the action of a time dependent force given by \(\vec{F} = (6t\hat{i} + 6t^2\hat{j})\) N. The power developed by the force at the time t is given by"),
  opts(r"\((9t^3 + 6t^5)\) W", r"\((3t^3 + 6t^5)\) W", r"\((6t^4 + 9t^5)\) W", r"\((9t^5 + 6t^3)\) W"),
  ["A"],
  p(r"\(\vec{a} = 3t\hat{i} + 3t^2\hat{j}\)",
    r"\(\vec{v} = \frac{3t^2}{2}\hat{i} + t^3\hat{j}\)",
    r"\(\vec{F} = 6t\hat{i} + 6t^2\hat{j}\)",
    r"\(P = 9t^3 + 6t^5\)"))

q(18, "Motion in a Plane",
  p(r"If two vectors \(\vec{A}\) and \(\vec{B}\) having equal magnitude R are inclined at an angle \(\theta\), then"),
  opts(r"\(|\vec{A} + \vec{B}| = 2R\sin\left(\frac{\theta}{2}\right)\)",
       r"\(|\vec{A} + \vec{B}| = 2R\cos\left(\frac{\theta}{2}\right)\)",
       r"\(|\vec{A} - \vec{B}| = \sqrt{2}R\sin\left(\frac{\theta}{2}\right)\)",
       r"\(|\vec{A} - \vec{B}| = 2R\cos\left(\frac{\theta}{2}\right)\)"),
  ["B"],
  p(r"\(|\vec{A} + \vec{B}|\) for A = B = R",
    r"\(|\vec{A} + \vec{B}| = 2R\cos\frac{\theta}{2}\)"))

at(6)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(19, 6, (185, 135, 445, 238), "A and NOT B into an OR gate, NOT A and B into a second OR gate, both outputs into a NOR gate giving Y"),
    "The output of the given circuit diagram is"),
  opts(tt([0, 0, 1, 0]), tt([0, 0, 0, 1]), tt([0, 1, 1, 0]), tt([0, 0, 0, 0])),
  ["D"],
  p(r"\(Y = \overline{(A + \overline{B}) + (\overline{A} + B)}\)",
    r"\(= \overline{(A + \overline{B})} \cdot \overline{(\overline{A} + B)}\)",
    r"\(= (\overline{A} \cdot B) \cdot (A \cdot \overline{B}) = 0\)"))

q(20, "Laws of Motion",
  p(r"A light string passing over a smooth light fixed pulley connects two blocks of masses \(m_1\) and \(m_2\). If the acceleration of the system is g/8, then the ratio of masses is",
    img(20, 6, (530, 668, 690, 892), "Atwood machine with m1 on the left higher and m2 on the right lower")),
  opts(r"\(\frac{9}{7}\)", r"\(\frac{8}{1}\)", r"\(\frac{5}{3}\)", r"\(\frac{4}{3}\)"),
  ["A"],
  p(r"\(\frac{(m_2 - m_1)}{m_2 + m_1}g = \frac{g}{8}\)",
    r"\(8m_2 - 8m_1 = m_2 + m_1\)",
    r"\(7m_2 = 9m_1\)",
    r"\(\frac{m_1}{m_2} = \frac{7}{9}\)"))

q(21, "Current Electricity",
  p(r"In the following circuit, the battery has an emf of 2 V and an internal resistance of \(\frac{2}{3}\) Ω. The power consumption in the entire circuit is ______ W.",
    img(21, 7, (480, 108, 745, 405), "square of 2 Ω resistors on top and bottom with four 2 Ω resistors along the diagonals meeting at the centre, left and right sides joined to a 2 V cell with 2/3 Ω internal resistance")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(21, 7, (183, 450, 440, 655), "reduced circuit: three 1 Ω resistors in a triangle across the cell with 2/3 Ω"),
    r"\(R_4 = \frac{4}{3}\)",
    r"\(P = \frac{V^2}{R_4}\)",
    r"\(P = \frac{2 \times 2 \times 3}{4} = 3\) W"))

at(7)

q(22, "Mechanical Properties of Solids",
  p(r"Two blocks of mass 2 kg and 4 kg are connected by a metal wire going over a smooth pulley as shown in figure. The radius of wire is \(4.0 \times 10^{-5}\) m and Young’s modulus of the metal is \(2.0 \times 10^{11}\) N/m<sup>2</sup>. The longitudinal strain developed in the wire is \(\frac{1}{\alpha\pi}\). The value of \(\alpha\) is _______. [Use g = 10 m/s<sup>2</sup>]",
    img(22, 7, (515, 975, 700, 1197), "2 kg and 4 kg blocks hanging over a fixed pulley")),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(T = \frac{2 \times 2 \times 4 \times 10}{6} = \frac{80}{3}\) N",
    r"Strain \(= \frac{F}{AY} = \frac{80}{3 \times 16\pi \times 10^{-10} \times 2 \times 10^{11}} = \frac{1}{12\pi} \Rightarrow \alpha = 12\)"))

at(8)

q(23, "Oscillations",
  p(r"The time period of simple harmonic motion of mass M in the given figure is \(\pi\sqrt{\frac{\alpha M}{5k}}\), where the value of \(\alpha\) is _______.",
    img(23, 8, (545, 192, 675, 370), "mass M hung from a spring k in parallel with a combination of two parallel springs k in series with a spring k")),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(k_{eq} = \frac{2k}{3} + k = \frac{5k}{3}\)",
    r"\(\therefore T = 2\pi\sqrt{\frac{3M}{5k}} = \pi\sqrt{\frac{12M}{5k}}\)"))

q(24, "System of Particles and Rotational Motion",
  p(r"Two identical spheres each of mass 2 kg and radius 50 cm are fixed at the ends of a light rod so that the separation between the centers is 150 cm. Then, moment of inertia of the system about an axis perpendicular to the rod and passing through its middle point is \(\frac{x}{20}\) kg m<sup>2</sup>, where the value of x is _______."),
  [],
  {"value": 53, "tolerance": 0},
  p(img(24, 8, (183, 710, 365, 800), "two spheres 150 cm apart with axis through the middle point m, distance ℓ/2 to each centre"),
    r"\(I = \left\lbrace \frac{2}{5}mr^2 + m\left(\frac{\ell}{2}\right)^2 \right\rbrace \times 2\)",
    r"\(= \frac{4}{5} \times 2 \times \frac{1}{4} + 2 \times 2 \times \frac{3}{4} \times \frac{3}{4}\)",
    r"\(= \frac{2}{5} + \frac{9}{4}\)",
    r"\(= \frac{8 + 45}{20} = \frac{53}{20}\)"))

q(25, "System of Particles and Rotational Motion",
  p(r"A body of mass ‘m’ is projected with a speed ‘u’ making an angle of 45° with the ground. The angular momentum of the body about the point of projection, at the highest point is expressed as \(\frac{\sqrt{2}mu^3}{Xg}\). The value of ‘X’ is _______."),
  [],
  {"value": 8, "tolerance": 0},
  p(img(25, 8, (195, 1225, 410, 1272), "projectile path with height H and velocity u cos45° at the top"),
    r"\(H = \frac{u^2\sin^2 45°}{2g}\)",
    r"\(L = mvr = mu\cos 45° \times u^2\frac{1}{4g} = \frac{mu^3}{4\sqrt{2}g}\)"))

at(9)

q(26, "Electrostatic Potential and Capacitance",
  p(r"The distance between charges +q and –q is \(2\ell\) and between +2q and –2q is \(4\ell\). The electrostatic potential at point P at a distance r from center O is \(-\alpha\left[\frac{q\ell}{r^2}\right] \times 10^9\) V, where the value of \(\alpha\) is _______.",
    r"\(\left(\text{Use } \frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\ \text{Nm}^2\text{C}^{-2}\right)\)",
    img(26, 9, (475, 275, 740, 400), "charges +2q, –q, +q, –2q on a line with centre O between –q and +q; P at distance r from O at 60° to the line towards +q")),
  [],
  {"value": 27, "tolerance": 0},
  p(r"Assuming \(r \gt\gt \ell\)",
    r"\(P = 2q \times 2\ell - q\ell = 3q\ell \times 2\)",
    r"\(V = \frac{KP\cos\theta}{r^2}\)",
    r"\(V = \frac{9 \times 10^9 \times 3q\ell \times \cos 120°}{r^2} \times 2\)",
    r"\(= -13.5\frac{q\ell}{r^2} \times 10^9 \times 2\)",
    r"\(\alpha = 13.5 \times 2 = 27\)"))

q(27, "Electromagnetic Induction",
  p(r"The magnetic flux \(\phi\) (in weber) linked with a closed circuit of resistance 8 Ω varies with time (in seconds) as \(\phi = 5t^2 - 36t + 1\). The induced current in the circuit at t = 2 s is _______ A."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(|\varepsilon| = |10t - 36|\)",
    "= 16 V",
    r"\(\therefore i = \frac{16}{8} = 2\) A"))

q(28, "Moving Charges and Magnetism",
  p(r"Two circular coils P and Q of 100 turns each have same radius of \(\pi\) cm. The currents in P and Q are 1 A and 2 A respectively. P and Q are placed with their planes mutually perpendicular with their centers coincide. The resultant magnetic field induction at the center of the coils is \(\sqrt{x}\) mT, where x = _______. [Use \(\mu_0 = 4\pi \times 10^{-7}\) TmA<sup>–1</sup>]"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(B_1 = \frac{4\pi \times 10^{-7} \times 1}{2 \times \pi \times 10^{-2}} \times 100\)",
    r"\(B_1 = 2\) mT",
    r"\(B_2 = \frac{4\pi \times 10^{-7} \times 2}{2 \times \pi \times 10^{-2}} \times 100 = 4\) mT",
    r"\(B = \sqrt{B_1^2 + B_2^2} = \sqrt{20}\) mT"))

q(29, "Nuclei",
  p(r"A nucleus has mass number \(A_1\) and volume \(V_1\). Another nucleus has mass number \(A_2\) and Volume \(V_2\). If relation between mass number is \(A_2 = 4A_1\), then \(\frac{V_2}{V_1}\) = _______ ."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(V \propto A\)",
    r"\(\frac{V_1}{V_2} = \frac{A_1}{A_2} = \frac{1}{4}\)"))

at(10)

q(30, "Ray Optics and Optical Instruments",
  p("Light from a point source in air falls on a convex curved surface of radius 20 cm and refractive index 1.5. If source is located at 100 cm from the convex surface, the image will be formed at _______ cm from the object."),
  [],
  {"value": 200, "tolerance": 0},
  p(img(30, 10, (183, 340, 430, 495), "point source 100 cm from a convex refracting surface of radius 20 cm into medium of index 1.5"),
    r"\(\frac{1.5}{v} - \frac{1}{-100} = \frac{1.5 - 1}{20}\)",
    r"\(\frac{1.5}{v} = \frac{1}{40} - \frac{1}{100}\)",
    r"\(\frac{1.5}{v} = \frac{5 - 2}{200} = \frac{3}{200}\)",
    "v = 100",
    r"\(\therefore\) 100 + 100 = 200 cm"))

paper.save()
