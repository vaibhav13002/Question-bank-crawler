"""10 Apr 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p(r"In the formula \(X = 5YZ^2\), X and Z have dimensions of capacitance and magnetic field, respectively. What are the dimensions of Y in SI units?"),
  opts(r"\([M^{-3}L^{-2}T^{8}A^{4}]\)", r"\([M^{-2}L^{-2}T^{6}A^{3}]\)", r"\([M^{-1}L^{-2}T^{4}A^{2}]\)", r"\([M^{-2}L^{0}T^{-4}A^{-2}]\)"),
  ["A"],
  p(r"\(X = 5YZ^2\)",
    r"\(X = \text{capacitance} = \frac{Q}{V}\)",
    r"\(= \frac{Q^2}{\omega} = \frac{Q^2}{F.L}\)",
    r"\(= \frac{A^2T^2}{M^1L^1T^{-2} \times L}\)",
    r"\(= A^2M^{-1}L^{-2}T^4\)",
    r"\(= M^{-1}L^{-2}T^4A^2\)",
    r"\(Z = B = \frac{F}{i\ell} = \frac{M^1L^1T^{-2}}{A^1L^1} = M^1L^0T^{-2}A^{-1}\)",
    r"\(Z^2 = M^2T^{-4}A^{-2}\)",
    r"\(Y = \frac{X}{Z^2} = \frac{M^{-1}L^{-2}T^4A^2}{M^2T^{-4}A^{-2}}\)",
    r"\(= M^{-3}L^{-2}T^8A^4\)"))

q(2, "Electrostatic Potential and Capacitance",
  p(r"In free space, a particle A of charge \(1\ \mu\text{C}\) is held fixed at a point P. Another particle B of the same charge and mass \(4\ \mu\text{g}\) is kept at a distance of 1 mm from P. If B is released, then its velocity at a distance of 9 mm from P is :",
    r"[Take \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \text{Nm}^2\text{C}^{-2}\)]"),
  opts(r"1.0 m/s", r"\(3.0 \times 10^4\) m/s", r"\(2.0 \times 10^3\) m/s", r"\(1.5 \times 10^2\) m/s"),
  ["C"],
  p("By conservation of energy",
    r"\(\frac{1}{2}mv^2 = kq_1q_2\left[\frac{1}{d_1} - \frac{1}{d_2}\right]\)",
    r"\(= k \times 10^{-12}\left[1 - \frac{1}{9}\right] \times 10^3\)",
    r"\(= 9 \times 10^9 \times 10^{-9}\left[\frac{8}{9}\right] = 8\)",
    r"\(\frac{1}{2}mv^2 = 8\)",
    r"\(v = \sqrt{\frac{16}{m}} = \sqrt{\frac{16}{4 \times 10^{-9}}}\)",
    r"\(= 2 \times 10^4 \times \sqrt{10}\)",
    r"\(\simeq 6 \times 10^4\) m/s",
    r"If mass is considered as \(m = 4 \times 10^{-6}\) kg then \(v = 2 \times 10^3\) m/s"),
  status="NEEDS_REVIEW",
  note="The question gives the mass as 4 micro-gram (4e-9 kg), for which the source's own working gives about 6e4 m/s (not an option). The source's answer, option 3 (2.0e3 m/s), holds only if the mass is 4e-6 kg, as its last line says. Answer kept as printed.")

q(3, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The figure represents a voltage regulator circuit using a Zener diode. The breakdown voltage of the Zener diode is 6 V and the load resistance is, \(R_L = 4\,\text{k}\Omega\). The series resistance of the circuit is \(R_i = 1\,\text{k}\Omega\). If the battery voltage \(V_B\) varies from 8 V to 16 V, what are the minimum and maximum values of the current through Zener diode?",
    img(3, 2, (440, 490, 790, 680), "circuit: battery V_B in series with resistor R_i, then a Zener diode and the load resistor R_L connected in parallel across the battery")),
  opts("0.5 mA; 8.5 mA", "1.5 mA; 8.5 mA", "1 mA; 8.5 mA", "0.5 mA; 6 mA"),
  ["A"],
  p(img(3, 2, (170, 765, 610, 955), "the same circuit with values: battery 8 V to 16 V, series resistor 1000 ohm, Zener diode 6 V, load 4000 ohm"),
    "When Battery = 8 V",
    "total current = 2 mA",
    r"\(I_z = 2 - 1.5 = 0.5\) mA",
    "Battery = 16 V",
    "total current = 10 mA",
    r"\(I_z = 10 - 1.5 = 8.5\) mA",
    r"\(\therefore\) 0.5 mA, 8.5 mA"))

q(4, "Work, Energy and Power",
  p(r"A bullet of mass 20 g has an initial speed of \(1\ \text{ms}^{-1}\), just before it starts penetrating a mud wall of thickness 20 cm. If the wall offers a mean resistance of \(2.5 \times 10^{-2}\) N, the speed of the bullet after emerging from the other side of the wall is close to :"),
  opts(r"\(0.3\ \text{ms}^{-1}\)", r"\(0.1\ \text{ms}^{-1}\)", r"\(0.7\ \text{ms}^{-1}\)", r"\(0.4\ \text{ms}^{-1}\)"),
  ["C"],
  p(r"\(M = 20\) g &emsp; \(u = 1\) m/s &emsp; \(v = ?\)",
    r"\(v^2 = u^2 + 2as\)",
    r"\(s = 20 \times 10^{-2}\) m",
    r"\(a = -\frac{2.5 \times 10^{-2}}{2 \times 10^{-2}} = -1.25\ \text{m/s}^2\)",
    r"\(v^2 = 1 - 2 \times 1.25 \times 0.2\)",
    r"\(v^2 = 0.5 = \frac{1}{2}\)",
    r"\(v = \frac{1}{\sqrt{2}} = 0.7\) m/s"))

at(3)

q(5, "Electromagnetic Induction",
  p(r"A coil of self inductance 10 mH and resistance \(0.1\ \Omega\) is connected through a switch to a battery of internal resistance \(0.9\ \Omega\). After the switch is closed, the time taken for the current to attain 80% of the saturation value is: [take \(\ln 5 = 1.6\)]"),
  opts("0.324 s", "0.002 s", "0.103 s", "0.016 s"),
  ["D"],
  p(img(5, 3, (180, 515, 410, 650), "circuit: a coil with R = 0.1 ohm and L = 10 mH in series with a battery of internal resistance r = 0.9 ohm and a switch"),
    r"\(i = i_0\left[1 - e^{-\frac{Rt}{L}}\right]\)",
    r"\(0.8i_0 = i_0\left[1 - e^{-\frac{Rt}{L}}\right]\)",
    r"\(e^{-\frac{Rt}{L}} = 0.2 = \frac{1}{5}\)",
    r"\(-\frac{Rt}{L} = -\ln(5)\)",
    r"\(t = \frac{L}{R}\ln(5)\)",
    r"\(= 0.016\) sec"),
  note="The source's working prints '-Rt/L - ln(5)' where it means '-Rt/L = -ln(5)'; typed as the intended equation.")

q(6, "System of Particles and Rotational Motion",
  p(r"A metal coin of mass 5 g and radius 1 cm is fixed to a thin stick AB of negligible mass as shown in the figure. The system is initially at rest. The constant torque, that will make the system rotate about AB at 25 rotations per second in 5s, is close to :",
    img(6, 3, (500, 1125, 700, 1390), "a circular coin of radius 1 cm touching a vertical stick AB (A at the top, B at the bottom) at its left edge; a curved arrow at B shows rotation about AB")),
  opts(r"\(7.9 \times 10^{-6}\) Nm", r"\(4.0 \times 10^{-6}\) Nm", r"\(2.0 \times 10^{-5}\) Nm", r"\(1.6 \times 10^{-5}\) Nm"),
  ["C"],
  p(r"\(\alpha = \frac{d\omega}{dt} = 10\pi\)",
    r"\(\tau = I\alpha\)",
    r"\(= \frac{5}{4}(MR^2)\alpha\)",
    r"\(= 2 \times 10^{-5}\) N-m"))

at(4)

q(7, "Current Electricity",
  p(r"Space between two concentric conducting spheres of radii a and b (\(b \gt a\)) is filled with a medium of resistivity \(\rho\). The resistance between the two spheres will be :"),
  opts(r"\(\frac{\rho}{2\pi}\left(\frac{1}{a} + \frac{1}{b}\right)\)", r"\(\frac{\rho}{4\pi}\left(\frac{1}{a} + \frac{1}{b}\right)\)",
       r"\(\frac{\rho}{2\pi}\left(\frac{1}{a} - \frac{1}{b}\right)\)", r"\(\frac{\rho}{4\pi}\left(\frac{1}{a} - \frac{1}{b}\right)\)"),
  ["D"],
  p(r"Resistance of spherical shell is \(R = \frac{\rho}{4\pi}\left[\frac{b - a}{ab}\right]\)"))

q(8, "Thermodynamics",
  p(r"One mole of ideal gas passes through a process where pressure and volume obey the relation \(P = P_0\left[1 - \frac{1}{2}\left(\frac{V_0}{V}\right)^2\right]\). Here \(P_0\) and \(V_0\) are constants. Calculate the change in the temperature of the gas if its volume changes form \(V_0\) to \(2V_0\)"),
  opts(r"\(\frac{3}{4}\frac{P_0V_0}{R}\)", r"\(\frac{1}{2}\frac{P_0V_0}{R}\)", r"\(\frac{5}{4}\frac{P_0V_0}{R}\)", r"\(\frac{1}{4}\frac{P_0V_0}{R}\)"),
  ["C"],
  p(r"\(P = P_0\left[1 - 2\left(\frac{V_0}{V}\right)^2\right]\)",
    r"When \(V_1 = V_0\) &emsp; \(P_1 = \frac{P_0}{2}\)",
    r"\(V_2 = 2V_0\) &emsp; \(P_2 = \frac{7}{8}P_0\)",
    r"\(\Delta T = T_2 - T_1 = (P_2V_2 - V_1P_1)\frac{1}{nR}\)",
    r"\(= \left(\frac{7}{4} - \frac{1}{2}\right)\frac{P_0V_0}{R}\)",
    r"\(= \frac{5}{4}\frac{P_0V_0}{R}\)"),
  note="The first line of the source's working prints the relation with a factor 2 instead of 1/2; its values P1 = P0/2 and P2 = 7P0/8 follow the question's 1/2, and the answer is unaffected.")

q(9, "Mechanical Properties of Fluids",
  p(r"Water from a tap emerges vertically downwards with an initial speed of \(1.0\ \text{ms}^{-1}\). The cross-sectional area of the tap is \(10^{-4}\ \text{m}^2\). Assume that the pressure is constant throughout the stream of water and that the flow is streamlined. The cross-sectional area of the stream, 0.15 m below the tap would be : (Take \(g = 10\ \text{ms}^{-2}\))"),
  opts(r"\(5 \times 10^{-4}\ \text{m}^2\)", r"\(2 \times 10^{-5}\ \text{m}^2\)", r"\(5 \times 10^{-5}\ \text{m}^2\)", r"\(1 \times 10^{-5}\ \text{m}^2\)"),
  ["C"],
  p(img(9, 5, (180, 130, 420, 430), "water stream leaving a tap and narrowing as it falls; the height 0.15 m below the tap is marked"),
    r"\(A_1V_1 = A_2V_2\)",
    r"\(10^{-4} \times 1 = A_2V_2\)",
    r"\(A_2V_2 = 10^{-4}\)",
    "Bernoulli's theorem",
    r"\(\frac{1}{2}\rho\left(V_2^2 - V_1^2\right) = \rho gh\)",
    r"\(V_2^2 = V_1^2 + 2gh\)",
    r"\(V_2 = 2\)",
    r"\(\therefore A_2 = \frac{10^{-4}}{2} = 5 \times 10^{-5}\ \text{m}^2\)"),
  note="The source's working prints 'A1V2 = A2V2' and 'rho(V1^2 - V2^2)/2 = rho g h'; typed with the evident intended subscripts and sign order (the answer is unaffected).")

at(5)

q(10, "Moving Charges and Magnetism",
  p(r"A square loop is carrying a steady current I and the magnitude of its magnetic dipole moment is m. if this square loop is changed to a circular loop and it carries the same current, the magnitude of the magnetic dipole moment of circular loop will be:"),
  opts(r"\(\frac{4m}{\pi}\)", r"\(\frac{3m}{\pi}\)", r"\(\frac{2m}{\pi}\)", r"\(\frac{m}{\pi}\)"),
  ["A"],
  p(r"\(m = nIA = 1 \times I \times \pi a^2\)",
    r"a = side of square",
    r"\(\because 4a = 2\pi r\)",
    r"\(r = \frac{4a}{2\pi} = \frac{2a}{\pi}\)",
    r"\(\therefore m' = I\,\pi\left[\frac{2a}{\pi}\right]^2\). For circular loop",
    r"\(m' = \frac{4m}{\pi}\)"),
  note="The source's working writes the square loop's moment as I x pi a^2 (the area of a circle) where it means I a^2; the final answer 4m/pi is correct.")

q(11, "Mechanical Properties of Fluids",
  p(r"A submarine experiences a pressure of \(5.05 \times 10^6\) Pa at a depth of \(d_1\) in a sea. When it goes further to a depth of \(d_2\), it experiences a pressure of \(8.08 \times 10^6\) Pa. Then \(d_2 - d_1\) is approximately (density of water = \(10^3\ \text{kg/m}^3\) and acceleration due to gravity = \(10\ \text{ms}^{-2}\)) :"),
  opts("600 m", "400 m", "300 m", "500 m"),
  ["C"],
  p(r"\(P_1 = P_0 + \rho g d_1\)",
    r"\(P_2 = P_0 + \rho g d_2\)",
    r"\(\therefore \Delta P = \rho g[d_2 - d_1] = 3.03 \times 10^6\)",
    r"\(d_2 - d_1 = 303\) m",
    r"\(= 300\) m"))

at(6)

q(12, "Nuclei",
  p(r"Two radioactive substances A and B have decay constants \(5\lambda\) and \(\lambda\) respectively. At \(t = 0\), a sample has the same number of the two nuclei. The time taken for the ratio of the number of nuclei to become \(\left(\frac{1}{e}\right)^2\) will be :"),
  opts(r"\(\frac{2}{\lambda}\)", r"\(\frac{1}{4\lambda}\)", r"\(\frac{1}{2\lambda}\)", r"\(\frac{1}{\lambda}\)"),
  ["C"],
  p(r"\(\frac{N_1}{N_2} = \frac{e^{-5\lambda t}}{e^{-\lambda t}} = e^{-4\lambda t} = e^{-2}\)",
    r"\(\therefore t = \frac{1}{2\lambda}\)"))

q(13, "Waves",
  p(r"The correct figure that shows, schematically, the wave pattern produced by superposition of two waves of frequencies 9 Hz and 11 Hz, is :"),
  opts(img(13, 6, (213, 715, 540, 865), "y against t graph with axes marked at t = 1 s and 2 s; the beat envelope (dotted) has five nodes, about 4 beat loops across the 2 s shown, with the wave inside"),
       img(13, 6, (645, 715, 980, 865), "y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has two nodes, so about 2 beat loops across the time shown"),
       img(13, 6, (213, 868, 540, 1018), "y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has a single node near t = 1 s and ends before 2 s"),
       img(13, 6, (645, 868, 980, 1018), "y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has three nodes, so about 2 beat loops across the time shown")),
  ["A"],
  p(r"Beat frequency = 2 Beats/sec"))

q(14, "Wave Optics",
  p(r"In a Young's double slit experiment, the ratio of the slit's width is 4 : 1. The ratio of the intensity of maxima to minima, close to the central fringe on the screen, will be :"),
  opts("25 : 9", "4 : 1", r"\((\sqrt{3} + 1)^4 : 16\)", "9 : 1"),
  ["D"],
  p(r"\(I_1 = 4I_0\) &emsp; \(I_2 = I_0\)",
    r"\(I_{max} = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = 9I_0\)",
    r"\(I_{min} = \left(\sqrt{I_1} - \sqrt{I_2}\right)^2 = I_0\)",
    r"\(\therefore \frac{I_{max}}{I_{min}} = \frac{9}{1}\)"))

at(7)

q(15, "Gravitation",
  p(r"A spaceship orbits around a planet at a height of 20 km from its surface. Assuming that only gravitational field of the planet acts on the spaceship, what will be the number of complete revolutions made by the spaceship in 24 hours around the planet?",
    r"[Given ; Mass of planet = \(8 \times 10^{22}\) kg, Radius of planet = \(2 \times 10^6\) m, Gravitational constant \(G = 6.67 \times 10^{-11}\ \text{Nm}^2/\text{kg}^2\)]"),
  opts("13", "9", "17", "11"),
  ["D"],
  p(r"\(F_g = \frac{mv^2}{r} = \frac{GMm}{r^2}\)",
    r"\(v = \sqrt{\frac{GM}{r}} = \sqrt{\frac{6.67 \times 10^{-11} \times 8 \times 10^{22}}{2.02 \times 10^6}}\)",
    r"\(v = 1.62 \times 10^3\)",
    r"\(T = \frac{2\pi r}{v}\)",
    r"\(n(T) = 24 \times 60 \times 60\)",
    r"\(n = \frac{24 \times 60 \times 60}{T}\)",
    "Put the value of T",
    r"\(n = 11\)"),
  note="The source's working prints the centripetal force as mv^2/2; it means mv^2/r. The answer is unaffected.")

q(16, "Waves",
  p(r"A source of sound S is moving with a velocity of 50 m/s towards a stationary observer. The observer measures the frequency of the source as 1000 Hz. What will be the apparent frequency of the source when it is moving away from the observer after crossing him? (Take velocity of sound in air is 350 m/s)"),
  opts("750 Hz", "857 Hz", "807 Hz", "1143 Hz"),
  ["A"],
  p(img(16, 7, (180, 890, 560, 955), "a stationary observer (dot) on the left and the source S moving towards the observer at 50 m/s, shown by an arrow pointing left"),
    r"\(F' = \left(\frac{V - 0}{V - 50}\right)F_{source}\)",
    r"\(\therefore F_{source} = \frac{1000 \times 300}{350}\)",
    r"Now if source moves away from observer \(f'' = \left(\frac{V}{V + 50}\right) \cdot F_{source}\)",
    r"\(= \frac{300}{350} \times \frac{350}{400} \times 1000\)",
    r"\(= 750\) Hz"))

q(17, "Atoms",
  p(r"In \(\text{Li}^{++}\), electron in first Bohr orbit is excited to a level by a radiation of wavelength \(\lambda\). When the ion gets deexcited to the ground state in all possible ways (including intermediate emissions), a total of six spectral lines are observed. What is the value of \(\lambda\) ?",
    r"(Given : \(H = 6.63 \times 10^{-34}\) Js; \(c = 3 \times 10^8\ \text{ms}^{-1}\))"),
  opts("12.3 nm", "10.8 nm", "9.4 nm", "11.4 nm"),
  ["B"],
  p(r"\(\Delta E = \frac{hc}{\lambda} = 13.6 \times 9 - 0.85 \times 9\)",
    r"\(\lambda = \frac{1237}{9 \times 12.75}\) nm",
    r"\(\simeq 10.8\) nm"))

at(8)

q(18, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass M and radius R is divided into two unequal parts. The first part has a mass of \(\frac{7M}{8}\) and is converted into a uniform disc of radius 2R. The second part is converted into a uniform solid sphere. Let \(I_1\) be the moment of inertia of the disc about its axis and \(I_2\) be the moment of inertia of the new sphere about its axis. The ratio \(I_1/I_2\) is given by:"),
  opts("65", "140", "185", "285"),
  ["B"],
  p(r"\(I_1 = \frac{\left(\frac{7M}{8}\right)(2R)^2}{2} = \frac{7}{4}MR^2\)",
    r"\(I_2 = \frac{2}{5}\left(\frac{M}{8}\right)R_1^2 = \frac{MR_1^2}{80}\)",
    r"\(R = 2R_1\)",
    r"\(\frac{I_1}{I_2} = \frac{7}{4} \times 80 = 140\)"),
  note="The source's working prints I2 = (2/5)(M/8)R_1^2 = MR_1^2/80; the constant is really 1/20, and the 80 only comes out if R_1 is the radius of the new sphere in terms of R (R_1 = R/2, so I2 = MR^2/80). The final ratio 140 is correct.")

q(19, "Laws of Motion",
  p(r"Two blocks A and B of masses \(m_A = 1\) kg and \(m_B = 3\) kg are kept on the table as shown in figure. the coefficient of friction between A and B is 0.2 and between B and the surface of the table is also 0.2. The maximum force F that can be applied on B horizontally, so that the block A does not slide over the block B is : [Take \(g = 10\ \text{m/s}^2\)]",
    img(19, 8, (510, 890, 720, 995), "block A resting on block B on a table; a horizontal force F acts on B towards the right")),
  opts("8 N", "40 N", "16 N", "12 N"),
  ["C"],
  p(img(19, 8, (180, 1055, 545, 1140), "free-body sketch: block 1 kg on block 3 kg, both friction coefficients 0.2, force F on the 3 kg block towards the right"),
    r"\(a_{max} = \mu g = 2\)",
    r"\(F - 8 = 4 \times 2\)",
    r"\(F = 16\) N"))

q(20, "Electromagnetic Waves",
  p(r"Light is incident normally on a completely absorbing surface with an energy flux of \(25\ \text{W cm}^{-2}\). If the surface has an area of \(25\ \text{cm}^2\), the momentum transferred to the surface in 40 min time duration will be :"),
  opts(r"\(6.3 \times 10^{-4}\) Ns", r"\(5.0 \times 10^{-3}\) Ns", r"\(1.4 \times 10^{-6}\) Ns", r"\(3.5 \times 10^{-6}\) Ns"),
  ["B"],
  p(r"Pressure = \(\frac{I}{C}\) where I = Intensity",
    r"\(\therefore \frac{F}{A} = \frac{I}{C}\)",
    r"\(F = \frac{IA}{C} = \frac{\Delta P}{\Delta t}\)",
    r"\(\Delta P = \frac{I}{C}A\,\Delta t\)",
    r"\(= \frac{25 \times 10^4}{3 \times 10^8} \times 25 \times 10^{-4} \times 40 \times 60\)",
    r"\(= 5 \times 10^{-3}\) Ns"))

at(9)

q(21, "Moving Charges and Magnetism",
  p(r"The magnitude of the magnetic field at the centre of an equilateral triangular loop of side 1 m which is carrying a current of 10 A is : [Take \(\mu_0 = 4\pi \times 10^{-7}\ \text{NA}^{-2}\)]"),
  opts(r"\(3\ \mu\text{T}\)", r"\(18\ \mu\text{T}\)", r"\(9\ \mu\text{T}\)", r"\(1\ \mu\text{T}\)"),
  ["B"],
  p(r"\(B = \frac{3\mu_0 i}{\pi a}\sin\frac{\pi}{3}\tan\frac{\pi}{3}\)",
    r"\(= \frac{9\mu_0 i}{2\pi a}\)",
    r"\(= \frac{9 \times 4\pi \times 10^{-7} \times 10}{2\pi \times 1}\)",
    r"\(= 18 \times 10^{-6}\) T"))

q(22, "System of Particles and Rotational Motion",
  p(r"The time dependence of the position of a particle of mass \(m = 2\) is given by \(\vec{r}(t) = 2t\hat{i} - 3t^2\hat{j}\). Its angular momentum, with respect to the origin, at time \(t = 2\) is"),
  opts(r"\(36\ \hat{k}\)", r"\(-48\ \hat{k}\)", r"\(-34(\hat{k} - \hat{i})\)", r"\(48(\hat{i} + \hat{j})\)"),
  ["B"],
  p(r"\(\vec{L} = mvr\sin\theta\ \hat{n} = m(\vec{r} \times \vec{v})\)",
    r"\(\vec{v} = \frac{d\vec{r}}{dt} = 2\hat{i} - 12\hat{j}\)",
    r"\(\vec{r} \times \vec{v} = -24\ \hat{k}\)",
    r"\(\therefore \vec{L} = -48\,\hat{k}\)"))

q(23, "Motion in a Plane",
  p(r"A plane is inclined at an angle \(\alpha = 30°\) with respect to the horizontal. A particle is projected with a speed \(u = 2\ \text{ms}^{-1}\), from the base of the plane, making an angle \(\theta = 15°\) with respect to the plane as shown in the figure. the distance from the base, at which the particle hits the plane is close to : (Take \(g = 10\ \text{ms}^{-2}\))",
    img(23, 9, (480, 1220, 750, 1392), "a plane inclined at alpha = 30 degrees to the horizontal; a particle is projected from its base with speed u along a dashed line at theta = 15 degrees above the plane")),
  opts("14 cm", "18 cm", "20 cm", "26 cm"),
  ["C"],
  p(r"\(T = \frac{u\sin 15°}{g\cos 30°}\)",
    r"\(S = t(2\cos 15°) - \frac{g\sin 30°\,t^2}{2}\)",
    r"\(S = 20\) cm"),
  note="The source's time of flight omits the factor 2 (it is 2u sin15 / (g cos30)); its final answer of 20 cm is right.")

at(10)

q(24, "Mechanical Properties of Solids",
  p(r"In an experiment, brass and steel wires of length 1 m each with areas of cross section \(1\ \text{mm}^2\) are used. The wires are connected in series and one end of the combined wire is connected to a rigid support and other end is subjected to elongation. The stress required to produce a net elongation of 0.2 mm is,",
    r"[Given, the Young's Modulus for steel and brass are, respectively, \(120 \times 10^9\ \text{N/m}^2\) and \(60 \times 10^9\ \text{N/m}^2\)]"),
  opts(r"\(4.0 \times 10^6\ \text{N/m}^2\)", r"\(1.2 \times 10^6\ \text{N/m}^2\)", r"\(1.8 \times 10^6\ \text{N/m}^2\)", r"\(0.2 \times 10^6\ \text{N/m}^2\)"),
  ["A", "B", "C", "D"],
  p(img(24, 10, (180, 525, 425, 635), "a brass wire and a steel wire joined end to end, the steel end fixed to a rigid wall on the right"),
    r"\(k_1 = \frac{Y_1A_1}{\ell_1} = \frac{120 \times 10^9 A}{\ell}\)",
    r"\(k_2 = 60 \times 10^9\,\frac{A}{\ell}\)",
    r"\(k_{eq} = \frac{k_1k_2}{k_1 + k_2}\)",
    r"\(F = k_{eq}(x)\)",
    r"\(\frac{F}{A} = \frac{k_{eq}}{A}(x) = 8 \times 10^6\)",
    "Solution gives this answer which is not matching with any option"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets 8e6 N/m^2, which is not among the options)",
  note="The source marks the answer as Bonus; its solution gets 8e6 N/m^2, which matches none of the options. Recorded as BONUS with all four options accepted.")

q(25, "Oscillations",
  p(r"A simple pendulum of length L is placed between the plates of a parallel plate capacitor having electric field E, as shown in figure. Its bob has mass m and charge q. The time period of the pendulum is given by :",
    img(25, 10, (520, 1040, 700, 1275), "a pendulum of length L with bob of mass m and charge q hanging between the plates of a parallel plate capacitor: positive plate on the left, negative plate on the right, which is earthed; the electric field E points from left to right")),
  opts(r"\(2\pi\sqrt{\frac{L}{\sqrt{g^2 - \frac{q^2E^2}{m^2}}}}\)", r"\(2\pi\sqrt{\frac{L}{\left(g + \frac{qE}{m}\right)}}\)",
       r"\(2\pi\sqrt{\frac{L}{\left(g - \frac{qE}{m}\right)}}\)", r"\(2\pi\sqrt{\frac{L}{\sqrt{g^2 + \left(\frac{qE}{m}\right)^2}}}\)"),
  ["D"],
  p(img(25, 11, (185, 130, 410, 308), "pendulum bob with the weight mg acting downwards and the electric force qE acting horizontally along the field E"),
    r"\(T = 2\pi\sqrt{\frac{L}{a_{eff}}}\)",
    r"\(a_{eff} = \frac{\sqrt{(mg)^2 + (qE)^2}}{m}\)",
    r"\(\therefore T = 2\pi\sqrt{\frac{L}{\sqrt{g^2 + \left(\frac{qE}{m}\right)^2}}}\)"))

at(11)

q(26, "Ray Optics and Optical Instruments",
  p(r"The graph shows how the magnification m produced by a thin lens varies with image distance v. What is the focal length of the lens used?",
    img(26, 11, (515, 660, 710, 855), "graph of magnification m against image distance v: a straight line rising from a point at v = a to a point at v = a + b, the rise in m being c")),
  opts(r"\(\frac{b^2c}{a}\)", r"\(\frac{b}{c}\)", r"\(\frac{b^2}{ac}\)", r"\(\frac{a}{c}\)"),
  ["B"],
  p(r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(1 - m = \frac{v}{f}\)",
    r"\(m = 1 - \frac{v}{f}\)",
    r"\(v = a,\ m = 1 - \frac{a}{f}\)",
    r"at \(v = a + b,\ m = 1 - \frac{a + b}{f}\)",
    r"\(m_2 - m_1 = c = \frac{b}{f}\)",
    r"\(\therefore f = \frac{b}{c}\)"))

at(12)

q(27, "Mechanical Properties of Fluids",
  p(r"A cubical block of side 0.5 m floats on water with 30% of its volume under water. What is the maximum weight that can be put on the block without fully submerging it under water? [Take, density of water = \(10^3\ \text{kg/m}^3\)]"),
  opts("30.1 kg", "87.5 kg", "65.4 kg", "46.3 kg"),
  ["B"],
  p(img(27, 12, (180, 280, 380, 485), "a cubical block of side 0.5 m floating in water with a mass M placed on top of it"),
    r"\(M = \rho_w[0.5 \times 0.5 \times 0.35]\)",
    r"\(M = 87.5\) kg"))

q(28, "Dual Nature of Radiation and Matter",
  p(r"A 2 mW laser operates at wavelength of 500 nm. The number of photons that will be emitted per second is : [Given Planck's constant \(h = 6.6 \times 10^{-34}\) Js, speed of light \(c = 3.0 \times 10^8\) m/s]"),
  opts(r"\(5 \times 10^{15}\)", r"\(1.5 \times 10^{16}\)", r"\(1 \times 10^{16}\)", r"\(2 \times 10^{16}\)"),
  ["A"],
  p(r"\(p = \frac{nhc}{\lambda}\)",
    r"\(n = \frac{p\lambda}{hc} = \frac{2 \times 10^{-3} \times 5 \times 10^{-7}}{2 \times 10^{-25}}\)",
    r"\(\approx 5 \times 10^{15}\)"))

q(29, "Thermodynamics",
  p(r"When heat Q is supplied to a diatomic gas of rigid molecules, at constant volume its temperature increases by \(\Delta T\). the heat required to produce the same change in temperature, at a constant pressure is :"),
  opts(r"\(\frac{7}{5}Q\)", r"\(\frac{3}{2}Q\)", r"\(\frac{2}{3}Q\)", r"\(\frac{5}{3}Q\)"),
  ["A"],
  p(r"\(Q = mC_v\,dT\)",
    r"\(Q^1 = nC_p\,dT\)",
    r"\(\frac{Q^1}{Q} = \frac{C_p}{C_v} = \gamma = \frac{7}{5}\)"))

q(30, "Mechanical Properties of Solids",
  p(r"The elastic limit of brass is 379 MPa. What should be the minimum diameter of a brass rod if it is to support a 400 N load without exceeding its elastic limit?"),
  opts("1.16 mm", "1.36 mm", "1.00 mm", "0.90 mm"),
  ["A"],
  p(r"Stress = \(\frac{F}{A} = \frac{400 \times 4}{\pi d^2} = 379 \times 10^6\)",
    r"\(d = \sqrt{1.34} \times 10^{-3}\)",
    r"\(\approx 1.1 \times 10^{-3}\)"))

paper.save()
