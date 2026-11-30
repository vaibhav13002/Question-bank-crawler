"""27 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-27-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"The SI unit of a physical quantity is pascal-second. The dimensional formula of this quantity will be :"),
  opts(r"\([ML^{-1}T^{-1}]\)", r"\([ML^{-1}T^{-2}]\)", r"\([ML^{2}T^{-1}]\)", r"\([M^{-1}L^{3}T^{0}]\)"),
  ["A"],
  p(r"\(Pt = \frac{Ft}{A} = \frac{\text{Change in momentum}}{\text{Area}}\)",
    r"\(\frac{MLT^{-1}}{L^2} = ML^{-1}T^{-1}\)"))

q(2, "Units and Measurement",
  p(r"The distance of the Sun from earth is \(1.5 \times 10^{11}\) m and its angular diameter is (2000) s when observed from the earth. The diameter of the Sun will be :"),
  opts(r"\(2.45 \times 10^{10}\) m", r"\(1.45 \times 10^{10}\) m", r"\(1.45 \times 10^{9}\) m", r"\(0.14 \times 10^{9}\) m"),
  ["C"],
  p(r"1 min = 60 s",
    r"\(1^\circ = 60\) min",
    r"\(1^\circ = 3600\) sec",
    r"\(2000\ \mathrm{s} = \frac{1}{3600} \times 2000\) degree",
    r"\(\frac{20}{36}\) degree \(= \frac{\pi}{180} \times \frac{20}{36}\) rad",
    r"\(D = r\theta = 1.5 \times 10^{11} \times \frac{\pi}{180} \times \frac{20}{36}\)",
    r"\(= \frac{1.5\pi}{18^2} \times 10^{11}\)",
    r"\(= 0.0145 \times 10^{11}\)",
    r"\(= 1.45 \times 10^{9}\)"))

at(3)

q(3, "Motion in a Straight Line",
  p(r"When a ball is dropped into a lake from a height 4.9 m above the water level, it hits the water with a velocity \(v\) and then sinks to the bottom with the constant velocity \(v\). It reaches the bottom of the lake 4.0 s after it is dropped. The approximate depth of the lake is :"),
  opts("19.6 m", "29.4 m", "39.2 m", "73.5 m"),
  ["B"],
  p(r"\(S = ut + \frac{1}{2}at^2\)",
    r"\(-4.9 = 0 + \frac{1}{2}(-9.8)t^2\)",
    r"\(t = 1\) sec",
    "In 1 sec it reach the surface of water",
    r"\(V^2 = u^2 + 2as\)",
    r"\(V^2 = 0 + 2(-9.8)(4.9)\ \therefore v = 9.8\)",
    r"then in water journey \(= 4 - 1 = 3\) sec",
    r"\(h = vt = 9.8 \times 3 = 29.4\) metre"))

q(4, "Laws of Motion",
  p(r"One end of a massless spring of spring constant \(k\) and natural length \(l_0\) is fixed while the other end is connected to a small object of mass \(m\) lying on a frictionless table. The spring remains horizontal on the table. If the object is made to rotate at an angular velocity \(\omega\) about an axis passing trough fixed end, then the elongation of the spring will be :"),
  opts(r"\(\frac{k - m\omega^2 l_0}{m\omega^2}\)", r"\(\frac{m\omega^2 l_0}{k + m\omega^2}\)",
       r"\(\frac{m\omega^2 l_0}{k - m\omega^2}\)", r"\(\frac{k + m\omega^2 l_0}{m\omega^2}\)"),
  ["C"],
  p("For circular motion",
    r"\(Kx = m\omega^2(l_0 + x)\)",
    r"\(\Rightarrow (k - m\omega^2)x = m\omega^2 l_0\)",
    r"\(\Rightarrow x = \frac{m\omega^2 l_0}{k - m\omega^2}\)"))

at(4)

q(5, "Laws of Motion",
  p(r"A stone tied to a string of length L is whirled in a vertical circle with the other end of the string at the centre. At a certain instant of time, the stone is at its lowest position and has a speed \(u\). The magnitude of change in its velocity, as it reaches a position where the string is horizontal, is \(\sqrt{x(u^2 - gL)}\). The value of \(x\) is-"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(5, 4, (185, 500, 440, 700), "a vertical circle with its centre marked; the stone at the lowest point moves to the right with velocity u, and at the level of the centre (string horizontal, dashed) it has velocity v pointing upward"),
    r"\(-mgl = \frac{1}{2}mv^2 - \frac{1}{2}mu^2\)",
    r"\(v = \sqrt{u^2 - 2gl}\)",
    r"\(|\Delta\vec{v}| = \sqrt{u^2 + u^2 - 2gl}\)",
    r"\(= \sqrt{2(u^2 - gL)}\), so \(x = 2\)"),
  status="NEEDS_REVIEW",
  key="Resonance: option B (options not printed)",
  note="Options missing: the PDF prints only 'Ans. B'. The value is verified: at the horizontal position v^2 = u^2 - 2gL and v is perpendicular to u, so |Δv| = sqrt(u^2 + v^2) = sqrt(2(u^2 - gL)), x = 2 (entered as a numeric answer). To finish: copy the four options from the official paper (27 Jun 2022 Shift 2, Physics Q5), make it an MCQ and set the answer to the option equal to 2 (Resonance says option B). The typo 'tide' has been corrected to 'tied'.")

q(6, "Gravitation",
  p(r"Four spheres each of mass \(m\) form a square of side \(d\) (as shown in figure). A fifth sphere of mass \(M\) is situated at the centre of square. The total gravitational potential energy of the system is :",
    img(6, 4, (185, 990, 475, 1315), "a square of side d with a sphere of mass m at each of its four corners and a sphere of mass M at its centre")),
  opts(r"\(-\frac{Gm}{d}\left[(4 + \sqrt{2})m + 4\sqrt{2}M\right]\)",
       r"\(-\frac{Gm}{d}\left[(4 + \sqrt{2})M + 4\sqrt{2}m\right]\)",
       r"\(-\frac{Gm}{d}\left[3m^2 + 4\sqrt{2}M\right]\)",
       r"\(-\frac{Gm}{d}\left[6m^2 + 4\sqrt{2}M\right]\)"),
  ["A"],
  p(r"\(PE = -\left(\frac{4Gm^2}{d} + \frac{2Gm^2}{\sqrt{2}d} + \frac{4GmM}{d/\sqrt{2}}\right) = -\frac{Gm}{d}\left[4\sqrt{2}M + m(4 + \sqrt{2})\right]\)"))

at(5)

q(7, "Kinetic Theory",
  p(r"For a perfect gas, two pressures \(P_1\) and \(P_2\) are shown in figure. The graph shows :",
    img(7, 5, (170, 618, 445, 895), "a graph of volume (V) against temperature (T) with two straight lines rising from near the origin; the line for P2 is steeper than the line for P1")),
  opts(r"\(P_1 > P_2\)", r"\(P_1 < P_2\)", r"\(P_1 = P_2\)", "Insufficient data to draw any conclusion"),
  ["A"],
  p(r"\(PV = nRT\)",
    r"\(V = \left(\frac{nR}{P}\right)T\)"))

at(6)

q(8, "Kinetic Theory",
  p("According to kinetic theory of gases,",
    r"A. The motion of the gas molecules freezes at \(0^\circ\)C.",
    "B. The mean free path of gas molecules decreases if the density of molecules is increased.",
    "C. The mean free path of gas molecules increases if temperature is increased keeping pressure constant.",
    r"D. Average kinetic energy per molecule per degree of freedom is \(\frac{3}{2}k_BT\) (for monoatomic gases).",
    "Choose the most appropriate answer from the options given below:"),
  opts("A and C only", "B and C only", "A and B only", "C and D only"),
  ["B"],
  p(r"Mean free path \(\lambda = \frac{1}{\sqrt{2}\pi d^2 n}\), \(n = \frac{N}{V}\)",
    r"\(\Rightarrow \lambda = \frac{1}{\sqrt{2}\pi d^2 N/V}\), \(PV = NKT\)",
    r"\(\Rightarrow \lambda = \frac{KT}{\sqrt{2}\pi d^2 P}\), \(P = \frac{\rho RT}{M}\)"))

q(9, "Thermal Properties of Matter",
  p(r"A lead bullet penetrates into a solid object and melts. Assuming that 40% of its kinetic energy is used to heat it, the initial speed of bullet is :",
    r"(Given, initial temperature of the bullet = \(127^\circ\)C,",
    r"Melting point of the bullet = \(327^\circ\)C,",
    r"Latent heat of fusion of lead = \(2.5 \times 10^4\) J kg<sup>&minus;1</sup>,",
    "Specific heat capacity of lead = 125 J/kg K)"),
  opts(r"125 ms<sup>&minus;1</sup>", r"500 ms<sup>&minus;1</sup>", r"250 ms<sup>&minus;1</sup>", r"600 ms<sup>&minus;1</sup>"),
  ["B"],
  p(r"\(0.4 \times \frac{1}{2}mv^2 = mS(t_2 - t_1) + mL\)",
    r"\(v = 500\)"))

at(7)

q(10, "Oscillations",
  p(r"The equation of a particle executing simple harmonic motion is given by \(x = \sin\pi\left(t + \frac{1}{3}\right)\) m. At \(t = 1\) s, the speed of particle will be",
    "(Given: \\(\\pi = 3.14\\)) -"),
  opts(r"0 cm s<sup>&minus;1</sup>", r"157 cm s<sup>&minus;1</sup>", r"272 cm s<sup>&minus;1</sup>", r"314 cm s<sup>&minus;1</sup>"),
  ["B"],
  p(r"\(V = \frac{dx}{dt} = \pi\cos\pi\left(t + \frac{1}{3}\right)\)",
    r"\(V\) at \(t = 1\): \(\pi\cos\pi\left(1 + \frac{1}{3}\right)\)",
    r"\(= \pi\cos\left(\pi + \frac{\pi}{3}\right)\)",
    r"\(= -\pi\cos\frac{\pi}{3}\)",
    r"\(= -\frac{\pi}{2}\)"))

q(11, "Electric Charges and Fields",
  p(r"If a charge \(q\) is placed at the centre of a closed hemispherical non-conducting surface, the total flux passing through the flat surface would be :",
    img(11, 7, (180, 975, 475, 1150), "a hemispherical dome with its flat base (hatched) at the bottom and the charge q at the centre of the flat base")),
  [],
  {"value": 0, "tolerance": 0},
  p("Flux should be zero"),
  status="BONUS",
  key="Resonance: Bonus",
  note="The PDF prints no options and gives the answer as 'Bonus' with the remark 'Flux should be zero'. The numeric answer 0 is entered only because an answer is required; the question is a bonus.")

at(8)

q(12, "Electric Charges and Fields",
  p(r"Three identical charged balls each of charge 2 C are suspended from a common point P by silk threads of 2 m each (as shown in figure). They form an equilateral triangle of side 1m.",
    r"The ratio of net force on a charged ball to the force between any two charged balls will be :",
    img(12, 8, (175, 255, 560, 515), "three charged balls B1, B2 and B3 hang from the point P on the ceiling by threads of length 2 m each; the balls form an equilateral triangle with sides of 1 m shown by dashed lines")),
  [],
  {"value": 1.7321, "tolerance": 0.0005},
  p(img(12, 8, (170, 555, 420, 745), "an equilateral triangle of side l with a charge q at each corner; at the top charge two forces F act along the two sides, pointing away from the other two charges"),
    "Net force on one charge",
    r"\(F_q = \sqrt{F^2 + F^2 + 2FF\cos 60^\circ}\)",
    r"\(= \sqrt{3}\,F\)",
    r"Where \(F\) is force b/w any two charges",
    r"So \(\frac{F_q}{F} = \sqrt{3}\)"),
  status="NEEDS_REVIEW",
  key="Resonance: option D (options not printed)",
  note="Options missing: the PDF prints only 'Ans. D'. The value is verified: the two Coulomb forces on a ball are equal (F) and 60° apart, so their resultant is √3 F and the ratio is √3 ≈ 1.732 (entered as a numeric answer). To finish: copy the four options from the official paper (27 Jun 2022 Shift 2, Physics Q12), make it an MCQ and set the answer to the option equal to √3 : 1 (Resonance says option D).")

at(9)

q(13, "Moving Charges and Magnetism",
  p(r"Two long parallel conductors S<sub>1</sub> and S<sub>2</sub> are separated by a distance 10 cm and carrying currents of 4A and 2A respectively. The conductors are placed along x &ndash; axis in X-Y plane. There is a point P located between the conductors (as shown in figure).",
    r"A charge particle of \(3\pi\) coulomb is passing through the point P with velocity \(\vec{v} = (2\hat{i} + 3\hat{j})\) m/s; where \(\hat{i}\) &amp; \(\hat{j}\) represents unit vector along \(x\) &amp; \(y\) axis respectively.",
    r"The force acting on the charge particle is \(4\pi \times 10^{-5}(-x\hat{i} + 2\hat{j})\) N. The value of \(x\) is :",
    img(13, 9, (190, 410, 590, 730), "two long parallel wires S1 (carrying 4 A) and S2 (carrying 2 A), 10 cm apart, both along the x-axis with currents pointing in the positive x direction; the point P lies 4 cm below S1, between the wires; the axes X, Y and Z are drawn at the left")),
  opts("2", "1", "3", "-3"),
  ["C"],
  p(img(13, 9, (220, 950, 495, 1135), "the wire carrying 4 A with the point P (a dot) 4 cm below it, and the wire carrying 2 A a further 6 cm below"),
    r"\(B_{Net} = \frac{\mu_0 4}{2\pi \times \frac{4}{100}} - \frac{\mu_0 2}{2\pi \times \frac{6}{100}}\)",
    r"\(= \frac{\mu_0}{\pi} \times 100\left[\frac{1}{2} - \frac{1}{6}\right]\)",
    r"\(= \frac{\mu_0}{\pi} \times 100\left[\frac{4}{2 \times 6}\right]\)",
    r"\(= \frac{\mu_0 \times 100}{3\pi}(-\hat{k})\)",
    r"\(\vec{F} = q(\vec{V} \times \vec{B}) = 3\pi\left[2\hat{i} + 3\hat{j}\right]\frac{\mu_0 \times 100}{3\pi}(-\hat{k})\)",
    r"\(= 4\pi \times 10^{-7}\left[2\hat{i} + 3\hat{j}\right] \times 100(-\hat{k})\)",
    r"\(= 4\pi \times 10^{-5}\left[2\hat{j} - 3\hat{i}\right]\)",
    r"\(\therefore x = 3\)"))

at(10)

q(14, "Alternating Current",
  p(r"If L, C and R are the self inductance, capacitance and resistance respectively, which of the following does not have the dimension of time?"),
  opts(r"\(RC\)", r"\(\frac{L}{R}\)", r"\(\sqrt{LC}\)", r"\(\frac{L}{C}\)"),
  ["D"],
  p(r"We know that time period is \(T = 2\pi\sqrt{LC}\)",
    r"So \(\sqrt{LC}\) represents dimensions of time const. of L&ndash;R series circuit is \(\frac{L}{R}\) so \(\frac{L}{R}\) represent dimensions of time.",
    r"Time const. of R&ndash;C circuit is \(RC\) so \(RC\) represents dimensions of time but \(\frac{L}{C}\) does not represents dimensions of time"))

q(15, "Electromagnetic Waves",
  p("Given below are two statements :",
    "Statement I: A time varying electric field is a source of changing magnetic field and vice-versa. Thus a disturbance in electric or magnetic field creates EM waves.",
    r"Statement II: In a material medium, the EM wave travels with speed \(v = \frac{1}{\sqrt{\mu_0 \epsilon_0}}\).",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both statement I and statement II are true", "Both statement I and statement II are false",
       "Statement I is correct but statement II is false", "Statement I is incorrect but statement II is true"),
  ["C"],
  None)

at(11)

q(16, "Ray Optics and Optical Instruments",
  p("A convex lens has power P. It is cut into two halves along its principal axis. Further one piece (out of the two halves) is cut into two halves perpendicular to the principal axis (as shown in figures). Choose the incorrect option for the reported pieces.",
    img(16, 11, (565, 245, 792, 418), "a convex lens with a dashed line along its principal axis and a dashed line across it; then the pieces: two thin half-lens strips L2 and L3 side by side above, and the lower piece L1 below them")),
  opts(r"Power of \(L_1 = \frac{P}{2}\)", r"Power of \(L_2 = \frac{P}{2}\)", r"Power of \(L_3 = \frac{P}{2}\)", r"Power of \(L_1 = P\)"),
  ["A"],
  p(r"\(P = \frac{1}{f} = (\mu - 1)\left(\frac{2}{R}\right)\)",
    r"\(L_1\): \(P_1 = \frac{1}{f} = (\mu - 1)\left(\frac{2}{R}\right) = P\)",
    r"\(L_2\): \(P_2 = \frac{1}{f} = (\mu - 1)\left(\frac{1}{R}\right) = \frac{P}{2}\)",
    r"\(L_3\): \(P_3 = \frac{1}{f} = (\mu - 1)\left(\frac{1}{R}\right) = \frac{P}{2}\)"))

at(12)

q(17, "Wave Optics",
  p("If a wave gets refracted into a denser medium, then which of the following is true?"),
  opts("wavelength, speed and frequency decreases.", "wavelength increases, speed decreases and frequency remains constant.",
       "wavelength and speed decreases but frequency remains constant.", "wavelength, speed and frequency increases."),
  ["C"],
  p(r"\(v = f\lambda\)",
    r"\(f\) = constant",
    r"So, \(V \propto \lambda\)",
    "In denser medium v decrease."))

q(18, "Atoms",
  p("Given below are two statements:",
    r"Statement I: In hydrogen atom, the frequency of radiation emitted when an electron jumps from lower energy orbit (\(E_1\)) to higher energy orbit (\(E_2\)), is given as \(hf = E_1 - E_2\)",
    r"Statement II: The jumping of electron from higher energy orbit (\(E_2\)) to lower energy orbit (\(E_1\)) is associated with frequency of radiation given as \(f = (E_2 - E_1)/h\)",
    "This condition is Bohr's frequency condition.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and statement II are true.", "Both statement I and statement II are false.",
       "Statement I is correct but statement II is false.", "Statement I is incorrect but statement II is true."),
  ["D"],
  None)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For a transistor to act as a switch, it must be operated in"),
  opts("Active region.", "Saturation state only.", "Cut-off state only.", "Saturation and cut-off state."),
  ["D"],
  None)

at(13)

q(20, "Electromagnetic Waves",
  p("We do not transmit low frequency signal to long distances because-",
    "(a) The size of the antenna should be comparable to signal wavelength which is unreal solution for a signal of longer wavelength.",
    "(b) Effective power radiated by a long wavelength baseband signal would be high.",
    "(c) We want to avoid mixing up signals transmitted by different transmitter simultaneously.",
    "(d) Low frequency signal can be sent to long distances by superimposing with a high frequency wave as well.",
    "Therefore, the most suitable option will be :"),
  opts("All statements are true", "(a), (b) and (c) are true only", "(a), (c) and (d) are true only", "(b), (c) and (d) are true only"),
  ["C"],
  None)

q(21, "Laws of Motion",
  p(r"A mass of 10 kg is suspended vertically by a rope of length 5 m from the roof. A force of 30 N is applied at the middle point of rope in horizontal direction. The angle made by upper half of the rope with vertical is \(\theta = \tan^{-1}(x \times 10^{-1})\). The value of \(x\) is ________,",
    r"(Given, \(g = 10\) m/s<sup>2</sup>)"),
  [],
  {"value": 3, "tolerance": 0},
  p(img(21, 13, (225, 910, 712, 1212), "left: a 10 kg mass hanging from the roof by a 5 m rope; right: the middle point of the rope with the upper half of the rope at angle theta, tension T with components T sin theta upward and T cos theta to the left balancing the 30 N horizontal force, and T' = 100 N from the 10 kg mass pulling down"),
    r"\(T\cos\theta = 30\) ...(1)",
    r"\(T\sin\theta = 100\) ...(2)",
    "From equation (1) &amp; (2)",
    r"\(\tan\theta = \frac{10}{3}\); \(\theta = \tan^{-1}\left(\frac{10}{3}\right)\)"),
  note="The printed working takes theta as the angle of the rope with the horizontal, which gives tan = 10/3; the question asks for the angle with the vertical, whose tangent is 30/100 = 0.3 = x × 10^-1, so x = 3, matching the printed answer 3.00.")

at(14)

q(22, "System of Particles and Rotational Motion",
  p(r"A rolling wheel of 12 kg is on an inclined plane at position P and connected to a mass of 3 kg through a string of fixed length and pulley as shown in figure. Consider PR as friction free surface.",
    r"The velocity of centre of mass of the wheel when it reaches at the bottom Q of the inclined plane PQ will be \(\frac{1}{2}\sqrt{xgh}\) m/s. The value of \(x\) is ________.",
    img(22, 14, (450, 315, 895, 495), "a triangle QPR with the wheel of 12 kg at the apex P on the incline PQ and a 3 kg block on the frictionless incline PR, joined by a string over a pulley at P; both inclines make angle alpha with the base QR, and h is the height of P above QR")),
  [],
  {"value": 2.6667, "tolerance": 0.0005},
  p("Moment of Inertia not mentioned",
    r"If \(I = m\)",
    r"\(12gh - 3gh = \frac{1}{2}3v^2 + \frac{1}{2}12v^2 + \frac{1}{2}I\frac{v^2}{r^2}\)",
    r"\(9gh = \frac{15v^2}{2} + \frac{1}{2}I\frac{v^2}{r^2}\)",
    r"If \(I = mr^2\), \(9gh = \frac{15}{2}v^2 + \frac{1}{2}12V^2 \Rightarrow v\sqrt{\frac{2}{3}gh}\)"),
  status="BONUS",
  key="Resonance: Bonus (moment of inertia not given)",
  note="Resonance's answer is Bonus because the moment of inertia of the wheel is not given. With I = mr^2 the working gives v = sqrt(2gh/3), i.e. x = 8/3, which is entered (2.6667) only because an answer is required.")

q(23, "Thermodynamics",
  p(r"A diatomic gas (\(\gamma = 1.4\)) does 400J of work when it is expanded isobarically. The heat given to the gas in the process is ________ J."),
  [],
  {"value": 1400, "tolerance": 0},
  p(r"\(\omega = 400\) J \(= nR\Delta T\) (for isobaric process)",
    r"\(\Delta Q = ?\)",
    "For isobaric process",
    r"\(\Delta Q = nC_P\Delta T\)",
    r"\(\Rightarrow \Delta Q = n\left(\frac{\gamma R}{\gamma - 1}\right)\Delta T\)",
    r"\(\Rightarrow \Delta Q = nR\Delta T\left(\frac{\gamma}{\gamma - 1}\right)\)",
    r"\(\Rightarrow \Delta Q = 400 \times \frac{1.4}{1.4 - 1} = 400 \times \frac{1.4}{.4}\)",
    r"\(\Rightarrow \Delta Q = 100 \times 14 = 1400\) J"))

at(15)

q(24, "Oscillations",
  p(r"A particle executes simple harmonic motion. Its amplitude is 8 cm and time period is 6 s. The time it will take to travel from its position of maximum displacement to the point corresponding to half of its amplitude, is ________ s."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Time taken by the particle from \(x = +A\) to \(+\frac{A}{2}\) is \(\frac{T}{6}\)",
    r"So \(\frac{T}{6} = \frac{6}{6} = 1\) sec."))

q(25, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is made up of stair like structure with a plate area A of each stair and that is connected with a wire of length b, as shown in the figure. The capacitance of the arrangement is \(\frac{x}{15}\frac{\epsilon_0 A}{b}\). The value of \(x\) is ________.",
    img(25, 15, (190, 550, 460, 880), "two stair-shaped plates facing each other, the upper one stepping down to the right and the lower one stepping up to the right; each stair has area A and each gap between facing steps is marked b")),
  [],
  {"value": 23, "tolerance": 0},
  p("There will be three Capacitors in parallel combination in given system so Equivalent capacitance",
    r"\(C = C_1 + C_2 + C_3\)",
    r"\(\Rightarrow C = \frac{\epsilon_0 A}{5d} + \frac{\epsilon_0 A}{3d} + \frac{\epsilon_0 A}{d} = \frac{\epsilon_0 A}{d}\left(\frac{1}{5} + \frac{1}{3} + 1\right) \Rightarrow \frac{23}{15}\frac{\epsilon_0 A}{d}\)"))

q(26, "Current Electricity",
  p(r"The current density in a cylindrical wire of radius \(r = 4.0\) mm is \(1.0 \times 10^6\) A/m<sup>2</sup>.",
    r"The current through the outer portion of the wire between radial distances \(\frac{r}{2}\) and \(r\) is \(x\pi\) A; where \(x\) is ________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Current = \(J \times\) Area",
    r"\(= J \times \pi\left[R^2 - \left(\frac{R}{2}\right)^2\right] = J\pi\frac{3R^2}{4} = 10^6 \times \pi \times 3 \times \left(\frac{4 \times 10^{-3}}{4}\right)^2\)",
    r"\(\Rightarrow \pi \times 3 \times \frac{16}{4} = 12\pi\) Amp"))

at(16)

q(27, "Current Electricity",
  p(r"In the given circuit 'a' is an arbitrary constant. The value of \(m\) for which the equivalent circuit resistance is minimum, will be \(\sqrt{\frac{x}{2}}\). The value of \(x\) is ________.",
    img(27, 16, (485, 220, 858, 435), "a battery of voltage V connected to a group of three parallel resistors of ma each in series with a group of two parallel resistors of a/m each")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(R_{eq} = \frac{ma}{3} + \frac{a}{2m}\)",
    r"\(R_{eq}\) is function of \(m\)",
    r"\(\therefore\) for Minima of \(m\)",
    r"\(\frac{dR_{eq}}{dm} = 0\)",
    r"\(\frac{a}{3} + \frac{a}{2}\left(\frac{-1}{m^2}\right) = 0\)",
    r"\(\frac{1}{3} = \frac{1}{2m^2}\)",
    r"\(m^2 = \frac{3}{2}\); \(m = \sqrt{\frac{3}{2}}\)"))

q(28, "Moving Charges and Magnetism",
  p(r"A deuteron and a proton moving with equal kinetic energy enter into to a uniform magnetic field at right angle to the field. If \(r_d\) and \(r_p\) are the radii of their circular paths respectively, then the ratio \(\frac{r_d}{r_p}\) will be \(\sqrt{x} : 1\) where \(x\) is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p("For circular path in magnetic field.",
    r"\(r = \frac{mV}{qB} = \frac{\sqrt{2mE_k}}{qB}\)",
    r"So, proton (p): \(m = 1\), \(q = +e\); deuteron (d): \(m = 2\), \(q = e\)",
    r"\(r_1 : r_2 = \sqrt{2} : 1\)"))

at(17)

q(29, "Electromagnetic Induction",
  p(r"A metallic rod of length 20 cm is placed in North-South direction and is moved at a constant speed of 20 m/s towards East. The horizontal component of the Earth's magnetic field at that place is \(4 \times 10^{-3}\) T and the angle of dip is \(45^\circ\). The emf induced in the rod is ________ mV."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"Vertical component of earths magnetic field is perpendicular to length of the wire so induced emf in wire \(e = B_v\ell v\)",
    r"angle of dip \(\phi = 45^\circ\) so \(B_v = B_H\)",
    r"\(e = B_v\ell v = 4 \times 10^{-3} \times 0.2 \times 20\)",
    r"\(= 16 \times 10^{-3}\) volt"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The cut-off voltage of the diodes (shown in figure) in forward bias is 0.6 V. The current through the resister of 40 \(\Omega\) is ________ mA.",
    img(30, 17, (462, 515, 880, 720), "a 1 V battery in series with a 40 ohm resistor and a parallel pair of branches: a 60 ohm resistor with diode D1 and a 60 ohm resistor with diode D2, the two diodes pointing in opposite directions")),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(D_1\) is forward biased \(D_2\) is reverse biased",
    r"\(i = \frac{1 - 0.6}{100} = 4\) mA"))

paper.save()
