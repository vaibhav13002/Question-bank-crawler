"""NEET (UG) 2017, code W, Physics (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-cw-phy")
q, img, at = paper.q, paper.img, paper.at

at(29)

q(91, "Laws of Motion",
  p("Two blocks A and B of masses 3m and m respectively are connected by a massless and inextensible string. The whole system is suspended by a massless spring as shown in figure. The magnitudes of acceleration of A and B immediately after the string is cut, are respectively :",
    img(91, 29, (500, 340, 700, 495), "blocks A (mass 3m) and B (mass m) joined by a string and hung from the ceiling by a spring")),
  opts(r"\(g, \frac{g}{3}\)", r"\(\frac{g}{3}, g\)", r"\(g, g\)", r"\(\frac{g}{3}, \frac{g}{3}\)"),
  ["B"],
  p(img(91, 29, (170, 785, 800, 1000), "free-body diagrams: block B with weight mg, and block A with spring force 4mg upward and weight 3mg downward"),
    "Tension in spring initially = 4 mg; tension in string initially = mg. After cutting the string:",
    r"B: \(a = \frac{mg}{m} = g\)",
    r"A: \(a = \frac{4mg - 3mg}{3m} = \frac{g}{3}\)",
    r"\(\frac{g}{3}, g\)"))

q(92, "Gravitation",
  p("The acceleration due to gravity at a height 1 km above the earth is the same as at a depth d below the surface of earth. Then :"),
  opts(r"\(d = \frac{1}{2}\) km", "d = 1 km", r"\(d = \frac{3}{2}\) km", "d = 2 km"),
  ["D"],
  p(r"Gravity at a height of h = \(g\left(1 - \frac{2h}{R}\right)\)",
    r"gravity at a depth of d = \(g\left(1 - \frac{d}{R}\right)\)",
    r"both are equal \(g\left(1 - \frac{d}{R}\right) = g\left(1 - \frac{2h}{R}\right)\)",
    r"d = 2h \(\Rightarrow\) d = 2 km"))

at(30)

q(93, "Oscillations",
  p("A particle executes linear simple harmonic motion with an amplitude of 3 cm. When the particle is at 2 cm from the mean position, the magnitude of its velocity is equal to that of its acceleration. Then its time period in second is :"),
  opts(r"\(\frac{\sqrt{5}}{\pi}\)", r"\(\frac{\sqrt{5}}{2\pi}\)", r"\(\frac{4\pi}{\sqrt{5}}\)", r"\(\frac{2\pi}{\sqrt{3}}\)"),
  ["C"],
  p(r"\(\omega\sqrt{A^2 - x^2} = \omega^2 x\)",
    r"\(\omega = \frac{\sqrt{9 - 4}}{2} = \frac{\sqrt{5}}{2}\)",
    r"\(T = \frac{2\pi}{\omega} = \frac{4\pi}{\sqrt{5}}\) s"))

q(94, "Current Electricity",
  p("The resistance of a wire is 'R' ohm. If it is melted and stretched to 'n' times its original length, its new resistance will be"),
  opts("nR", r"\(\frac{R}{n}\)", r"\(n^2 R\)", r"\(\frac{R}{n^2}\)"),
  ["C"],
  p("On stretching length will be n times.",
    r"Area of cross section will be \(\frac{1}{n}\) time",
    r"so resistance will become \(n^2 R\)."))

q(95, "Electrostatic Potential and Capacitance",
  p("A capacitor is charged by a battery. The battery is removed and another identical uncharged capacitor is connected in parallel. The total electrostatic energy of resulting system :"),
  opts("increases by a factor of 4", "decreases by a factor 2", "remains the same", "increases by a factor of 2"),
  ["B"],
  p(r"Initially \(U_1 = \frac{1}{2}CV^2\)",
    r"On connecting \(V_f = \frac{CV}{C + C} = \frac{V}{2}\)",
    r"Final energy = \(2 \times \frac{1}{2} C \times \left(\frac{V}{2}\right)^2 = \frac{CV^2}{4}\)",
    "So, energy decreases by a factor of 2."))

at(31)

q(96, "Thermal Properties of Matter",
  p("Two rods A and B of different materials are welded together as shown in figure. Their thermal conductivities are \\(K_1\\) and \\(K_2\\). The thermal conductivity of the composite rod will be",
    img(96, 31, (420, 404, 760, 570), "two rods A (conductivity K1, upper) and B (conductivity K2, lower) welded side by side, between temperatures T1 and T2, length d")),
  opts(r"\(\frac{K_1 + K_2}{2}\)", r"\(\frac{3(K_1 + K_2)}{2}\)", r"\(K_1 + K_2\)", r"\(2(K_1 + K_2)\)"),
  ["A"],
  p(r"\(\frac{K_1 A}{d} + \frac{K_2 A}{d} = \frac{K_{eq} \times 2A}{d} \Rightarrow K_{eq} = \frac{K_1 + K_2}{2}\)"))

q(97, "Waves",
  p("The two nearest harmonics of a tube closed at one end and open at other end are 220 Hz and 260 Hz. What is the fundamental frequency of the system?"),
  opts("10 Hz", "20 Hz", "30 Hz", "40 Hz"),
  ["B"],
  p(r"\(\frac{(2n+1)V}{4\ell} = 260\) Hz",
    r"\(\frac{(2n-1)V}{4\ell} = 220\) Hz",
    r"difference = \(\frac{2V}{4\ell} = 40\) Hz",
    r"\(\Rightarrow\) fundamental frequency = \(\frac{V}{4\ell} = 20\) Hz"))

q(98, "Mechanical Properties of Solids",
  p("The bulk modulus of a spherical object is 'B'. If it is subjected to uniform pressure 'p', the fractional decrease in radius is :"),
  opts(r"\(\frac{p}{B}\)", r"\(\frac{B}{3p}\)", r"\(\frac{3p}{B}\)", r"\(\frac{p}{3B}\)"),
  ["D"],
  p(r"\(B = \frac{P}{-\frac{\Delta V}{V}} \Rightarrow \left|\frac{\Delta V}{V}\right| = \frac{P}{B}\)",
    r"\(\frac{\Delta V}{V} = \frac{3\Delta R}{R} = \frac{P}{B} \Rightarrow \frac{\Delta R}{R} = \frac{P}{3B}\)"))

at(32)

q(99, "Units and Measurement",
  p(r"A physical quantity of the dimensions of length that can be formed out of c, G and \(\frac{e^2}{4\pi\epsilon_0}\) is [c is velocity of light, G is universal constant of gravitation and e is charge] :"),
  opts(r"\(\frac{1}{c^2}\left[G\frac{e^2}{4\pi\epsilon_0}\right]^{1/2}\)",
       r"\(c^2\left[G\frac{e^2}{4\pi\epsilon_0}\right]^{1/2}\)",
       r"\(\frac{1}{c^2}\left[\frac{e^2}{G4\pi\epsilon_0}\right]^{1/2}\)",
       r"\(\frac{1}{c}G\frac{e^2}{4\pi\epsilon_0}\)"),
  ["A"],
  p(r"\(\left(\frac{e^2}{4\pi\epsilon_0}\right)\frac{1}{r^2} = F = \frac{GM_1M_2}{r^2} = MLT^{-2}\) dimensionally",
    r"so \(\frac{e^2}{4\pi\epsilon_0} = ML^3T^{-2}\)",
    r"\(G = L^3T^{-2}M^{-1}\), \(C = LT^{-1}\)",
    r"so \(\left[G\frac{e^2}{4\pi\epsilon_0}\right]^{1/2} = L^6T^{-4} = L^3T^{-2}\)",
    r"\(\frac{1}{C^2}\left[G\frac{e^2}{4\pi\epsilon_0}\right]^{1/2} = \frac{L^3T^{-2}}{L^2T^{-2}} = L\)"))

q(100, "Electromagnetic Induction",
  p(r"Figure shows a circuit that contains three identical resistors with resistance R = 9.0 \(\Omega\) each, two identical inductors with inductance L = 2.0 mH each and an ideal battery with emf \(\varepsilon\) = 18 V. The current 'i' through the battery just after the switch closed is.",
    img(100, 32, (430, 1140, 770, 1283), "a battery with a switch feeding three parallel branches: an inductor L in series with a resistor R, a resistor R, and a resistor R in series with an inductor L that has a wire connected across it")),
  opts("2 mA", "0.2 A", "2 A", "0 ampere"),
  ["B"],
  p(img(100, 33, (170, 140, 500, 290), "the equivalent circuit just after closing the switch: the first inductor branch carries no current, two resistors R in parallel across the battery"),
    "Equivalent circuit just after closing the switch is",
    r"\(i = \frac{\varepsilon_1}{R_{eq}} = \frac{\varepsilon_2}{(R/2)} = \frac{2\varepsilon_1}{R} = \frac{2 \times 18}{9} = 4\) A"),
  status="BONUS",
  note="Resonance marks this Bonus (key shows 'B'). The printed working gives 4 A, which is none of the options, so no option is correct; answer B is only a placeholder.")

at(33)

q(101, "Laws of Motion",
  p(r"One end of string of length \(\ell\) is connected to a particle of mass 'm' and the other end is connected to a small peg on a smooth horizontal table. If the particle moves in circle with speed 'v' the net force on the particle (directed towards center) will be (T represents the tension in the string)"),
  opts("T", r"\(T + \frac{mv^2}{\ell}\)", r"\(T - \frac{mv^2}{\ell}\)", "zero"),
  ["A"],
  p(r"Net force T = \(\frac{mv^2}{\ell}\)"))

q(102, "Dual Nature of Radiation and Matter",
  p(r"The photoelectric threshold wavelength of silver is \(3250 \times 10^{-10}\) m. The velocity of the electron ejected from a silver surface by ultraviolet light of wavelength \(2536 \times 10^{-10}\) m is : (Given h = \(4.14 \times 10^{-15}\) eVs and c = \(3 \times 10^8\) ms<sup>-1</sup>)"),
  opts(r"\(\approx 6 \times 10^5\) ms<sup>-1</sup>", r"\(\approx 0.6 \times 10^6\) ms<sup>-1</sup>", r"\(\approx 61 \times 10^3\) ms<sup>-1</sup>", r"\(\approx 0.3 \times 10^6\) ms<sup>-1</sup>"),
  ["A", "B"],
  p(r"\(\frac{hc}{\lambda} - \frac{hc}{\lambda_{th}} = \frac{1}{2} m_e v^2\)",
    r"\(V = \sqrt{\frac{2hc}{m_e}\left(\frac{1}{\lambda} - \frac{1}{\lambda_{th}}\right)}\)",
    r"\(= \sqrt{\frac{2 \times 4.14 \times 10^{-15} \times 1.6 \times 10^{-19} \times 3 \times 10^8}{9.1 \times 10^{-31} \times 10^{-10}}\left[\frac{1}{2536} - \frac{1}{3250}\right]}\)",
    r"Solving this we get \(V = 6 \times 10^5\) ms<sup>-1</sup>"))

at(34)

q(103, "Nuclei",
  p(r"Radioactive material 'A' has decay constant '8\(\lambda\)' and material 'B' has decay constant '\(\lambda\)'. Initially they have same number of nuclei. After what time, the ratio of number of nuclei of material 'B' to that 'A' will be \(\frac{1}{e}\) ?"),
  opts(r"\(\frac{1}{\lambda}\)", r"\(\frac{1}{7\lambda}\)", r"\(\frac{1}{8\lambda}\)", r"\(\frac{1}{9\lambda}\)"),
  ["B"],
  p(r"\(N_A = N_0 e^{-8\lambda t}\), \(N_B = N_0 e^{-\lambda t}\)",
    r"This \(N_B\) will always be greater than \(N_A\)",
    r"Assuming \(\frac{N_A}{N_B} = \frac{1}{e} = e^{-7\lambda t} \Rightarrow 7\lambda t = 1\)",
    r"\(\Rightarrow t = \frac{1}{7\lambda}\)"))

q(104, "System of Particles and Rotational Motion",
  p("A rope is wound around a hollow cylinder of mass 3 kg and radius 40 cm. What is the angular acceleration of the cylinder if the rope is pulled with a force of 30N?"),
  opts("25 m/s<sup>2</sup>", "0.25 rad/s<sup>2</sup>", "25 rad/s<sup>2</sup>", "5 m/s<sup>2</sup>"),
  ["C"],
  p(r"\(\tau = I\alpha\)",
    r"\(\alpha = \frac{30 \times 0.4}{3 \times 0.4 \times 0.4}\)",
    r"\(\alpha = 25\) rad/s<sup>2</sup>"))

q(105, "Waves",
  p("Two cars moving in opposite directions approach each other with speed of 22 m/s and 16.5 m/s respectively. The driver of the first car blows a horn having a frequency 400 Hz. The frequency heard by the driver of the second car is [velocity of sound 340 m/s] :"),
  opts("350 Hz", "361 Hz", "411 Hz", "448 Hz"),
  ["D"],
  p("f = 400 Hz",
    r"\(f' = \frac{340 + 16.5}{340 - 22} \times 400 = 448\) Hz"))

at(35)

q(106, "Moving Charges and Magnetism",
  p(r"A 250-Turn rectangular coil of length 2.1 cm and width 1.25 cm carries a current of 85 \(\mu\)A and subjected to a magnetic field of strength 0.85T. Work done for rotating the coil by 180\(^\circ\) against the torque is :"),
  opts(r"9.1 \(\mu\)J", r"4.55 \(\mu\)J", r"2.3 \(\mu\)J", r"1.15 \(\mu\)J"),
  ["A"],
  p("Work done = 2MB",
    r"\(= 2 \times 250 \times 85 \times 10^{-6} \times 2.1 \times 1.25 \times 10^{-4} \times 0.85\)",
    r"\(= 9.48 \times 10^{-6}\) J",
    r"\(\simeq 9.1\ \mu\)J (Closest)"))

q(107, "Electromagnetic Induction",
  p(r"A long solenoid of diameter 0.1 m has \(2 \times 10^4\) turn per meter. At the centre of the solenoid, a coil of 100 turns and radius 0.01 m is placed with its axis coinciding with the solenoid axis. The current in the solenoid reduces at a constant rate to 0A from 4 A in 0.05 s. If the resistance of the coil is \(10\pi^2\ \Omega\), the total charge flowing through the coil during this time is :"),
  opts(r"32 \(\pi\mu\)C", r"16 \(\mu\)C", r"32 \(\mu\)C", r"16 \(\pi\mu\)C"),
  ["C"],
  p(r"\(q = \frac{\Delta\phi}{R} = \frac{\mu_0 n(i - 0)NA}{R}\)",
    "N = Number of loops in coil",
    "A = Area of coil",
    "n = Number of turns per unit length of solenoid",
    r"\(Q = \frac{4\pi \times 10^{-7} \times 2 \times 10^4 \times 4 \times 100 \times \pi \times 10^{-4}}{10\pi^2}\)",
    r"\(= 32\ \mu\)C"))

at(36)

q(108, "Electric Charges and Fields",
  p(r"Suppose the charge of a proton and an electron differ slightly. One of them is \(-e\), the other is \((e + \Delta e)\). If the net of electrostatic force and gravitational force between two hydrogen atoms placed at a distance d (much greater than atomic size) apart is zero, then \(\Delta e\) is of the order of [Given mass of hydrogen \(m_h = 1.67 \times 10^{-27}\) kg]"),
  opts(r"\(10^{-20}\) C", r"\(10^{-23}\) C", r"\(10^{-37}\) C", r"\(10^{-47}\) C"),
  ["C"],
  p(r"Net Charge on one H-atom = \(-e + (e + \Delta e) = \Delta e\)",
    "Net electrostatic force between two H-atoms",
    r"\(= \frac{k(\Delta e)(\Delta e)}{d^2}\) repulsive",
    "Net gravitational force between two H-atoms",
    r"\(= \frac{G(m)(m)}{d^2}\)",
    "For equal magnitude",
    r"\(\frac{k(\Delta e)^2}{d^2} = \frac{Gm^2}{d^2}\)",
    r"\(\Delta e^2 = \frac{Gm^2}{k} = \frac{(6.67 \times 10^{-11})(1.67 \times 10^{-27})^2}{(9 \times 10^9)}\)",
    r"\(\Delta e^2\) is of the order of \(10^{-74}\)",
    r"\(\Delta e\) is of the order of \(10^{-37}\)"))

q(109, "Gravitation",
  p("Two astronauts are floating in gravitational free space after having lost contact with their spaceship. The two will :"),
  opts("keep floating at the same distance between them", "move towards each other", "move away from each other", "will become stationary"),
  ["B"],
  p("In the space, the external gravity is absent, but there will be a very small gravitational force between the astronauts, due to which both will move toward each other with a very small acceleration. So, the best correct answer should be (2)."),
  note="Resonance's key lists '1 or 2' for this question; the printed solution argues option (2) (mutual gravitational attraction), so only B is kept.")

at(37)

q(110, "Atoms",
  p("The ratio of wavelengths of the last line of Balmer series and the last line of Lyman series is"),
  opts("2", "1", "4", "0.5"),
  ["C"],
  p("Last line of Balmer series :",
    r"\(\frac{1}{\lambda_1} \propto \left(\frac{1}{\infty^2} - \frac{1}{2^2}\right) = \frac{1}{4}\)",
    "Last line of Lyman series",
    r"\(\frac{1}{\lambda_2} \propto \left(\frac{1}{\infty^2} - \frac{1}{1^2}\right) = \frac{1}{1}\)",
    r"\(\Rightarrow \frac{\lambda_1}{\lambda_2} = 4\)"))

q(111, "Dual Nature of Radiation and Matter",
  p("The de-Broglie wavelength of a neutron in thermal equilibrium with heavy water at a temperature T (Kelvin) and mass m, is :"),
  opts(r"\(\frac{h}{\sqrt{mkT}}\)", r"\(\frac{h}{\sqrt{3mkT}}\)", r"\(\frac{2h}{\sqrt{3mkT}}\)", r"\(\frac{2h}{\sqrt{mkT}}\)"),
  ["B"],
  p(r"\(KE = \frac{3}{2}KT = \frac{P^2}{2m} \Rightarrow P = \sqrt{3mkT}\)",
    r"\(\lambda = \frac{h}{p} = \frac{h}{\sqrt{3mkT}}\)"))

q(112, "Ray Optics and Optical Instruments",
  p(r"A thin prism having refracting angle 10\(^\circ\) is made of glass of refractive index 1.42. This prism is combined with another thin prism of glass of refractive index 1.7. This combination produces dispersion without deviation. The refracting angle of second prism should be :"),
  opts(r"4\(^\circ\)", r"6\(^\circ\)", r"8\(^\circ\)", r"10\(^\circ\)"),
  ["B"],
  p(r"\((\mu - 1)A - (\mu' - 1)A' = 0\)",
    "For zero deviation",
    r"\(A' = \frac{(\mu - 1)A}{(\mu' - 1)} = 6^\circ\)"))

at(38)

q(113, "Thermodynamics",
  p("Thermodynamic processes are indicated in the following diagram:",
    img(113, 38, (170, 140, 460, 335), "pressure-volume diagram: from a common initial point i, four processes I to IV go to final points f on the 300 K, 500 K and 700 K isotherms; process IV goes horizontally to the 700 K curve"),
    "Match the following :",
    "<table><tr><th></th><th>Column-1</th><th></th><th>Column-2</th></tr>"
    "<tr><td>P</td><td>Process I</td><td>a.</td><td>Adiabatic</td></tr>"
    "<tr><td>Q</td><td>Process II</td><td>b.</td><td>Isobaric</td></tr>"
    "<tr><td>R</td><td>Process III</td><td>c.</td><td>Isochoric</td></tr>"
    "<tr><td>S</td><td>Process IV</td><td>d.</td><td>Isothermal</td></tr></table>"),
  opts(r"P \(\to\) a, Q \(\to\) c, R \(\to\) d, S \(\to\) b",
       r"P \(\to\) c, Q \(\to\) a, R \(\to\) d, S \(\to\) b",
       r"P \(\to\) c, Q \(\to\) d, R \(\to\) b, S \(\to\) a",
       r"P \(\to\) d, Q \(\to\) b, R \(\to\) a, S \(\to\) c"),
  ["B"],
  p(r"Isochoric \(\to\) parallel to y axis",
    r"Isobaric \(\to\) parallel to x axis",
    "Along the curve isothermal",
    "So, correct option (2)"))

q(114, "Mechanical Properties of Fluids",
  p("A U tube with both ends open to the atmosphere, is partially filled with water. Oil, which is immiscible with water, is poured into one side until it stands at a distance of 10 mm above the water level on the other side. Meanwhile the water rises by 65 mm from its original level (see diagram). The density of the oil is :",
    img(114, 39, (400, 120, 800, 340), "a U tube with oil in the left arm and water below and in the right arm; the water on the right rises 65 mm above its initial level and the oil surface stands 10 mm above the final water level")),
  opts("650 kg m<sup>-3</sup>", "425 kg m<sup>-3</sup>", "800 kg m<sup>-3</sup>", "928 kg m<sup>-3</sup>"),
  ["D"],
  p("Pressure on both sides are equal",
    r"\(P_1 = P_2\)",
    r"\(h_{oil}\, s_{oil}\, g = h_{water}\, s_{water}\, g\)",
    r"\(s_{oil} = \frac{[65 + 65]\,1000}{[65 + 65 + 10]} = 928\)"))

at(39)

q(115, "Oscillations",
  p("A spring of force constant k is cut into lengths of ratio 1 : 2 : 3. They are connected in series and the new force constnt is k'. Then they are connected in parallel and force constant is k\". Then k' : k\" is :"),
  opts("1 : 6", "1 : 9", "1 : 11", "1 : 14"),
  ["C"],
  p("Pieces of spring after cutting the original spring will have new force constant",
    r"\(K_1 = 6K\), \(K_2 = 3K\), \(K_3 = 2K\)",
    r"as \(K \propto \frac{1}{\text{length}}\)",
    r"In parallel \(K_{net} = 6K + 2K + 3K = 11K\)",
    r"In series \(K_{net} = K\)",
    "Hence correct option (3)."))

at(40)

q(116, "System of Particles and Rotational Motion",
  p("Which of the following statements are correct?",
    "(a) Centre of mass of a body always coincides with the centre of gravity of the body.",
    "(b) Centre of mass of a body is the point at which the total gravitational torque on the body is zero.",
    "(c) A couple on a body produce both translational and rotational motion in a body.",
    "(d) Mechanical advantage greater that one means that small effort can be used to lift a large load."),
  opts("(b) and (d)", "(a) and (b)", "(b) and (c)", "(c) and (d)"),
  ["A"],
  p("(a) centre of gravity coinsides with centre of mass for bodies when gravity field is uniform (usually for bodies of small height)",
    "(b) since the gravitational force can be assumed to be centred at the centre of gravity, so torque of gravitational force about the centre of GRAVITY MUST BE ZERO. In the mechanics, usually we deal with the objects of small height for which torque of gravitational force about centre of mass will also be zero."))

q(117, "Ray Optics and Optical Instruments",
  p(r"A beam of light from a souce L is incident normally on a plane mirror fixed at a certain distance x from the source. The beam is reflected back as a spot on a scale placed just above the source L. When the mirror is rotated through a small angle \(\theta\), the spot of the light is found to move through a distance y on the scale. The angle \(\theta\) is given by :"),
  opts(r"\(\frac{y}{2x}\)", r"\(\frac{y}{x}\)", r"\(\frac{x}{2y}\)", r"\(\frac{x}{y}\)"),
  ["A"],
  p(img(117, 41, (170, 165, 430, 370), "a source L at distance x from a plane mirror; after the mirror turns through theta the reflected ray turns through 2 theta"),
    r"\(\tan 2\theta = \frac{y}{x} = 2\theta\)",
    r"so \(\theta = \frac{y}{2x}\)"))

at(41)

q(118, "Kinetic Theory",
  p(r"A gas mixture consists of 2 moles of \(\mathrm{O_2}\) and 4 moles of Ar at temperature T. Neglecting all vibrational modes, the total internal energy of the system is :"),
  opts("4 RT", "15 RT", "9 RT", "11 RT"),
  ["D"],
  p(r"\(U_{total} = \frac{f_1}{2}n_1RT + \frac{f_2}{2}n_2RT\)",
    r"\(= \frac{5}{2} \times 2RT + \frac{3}{2}4RT\)",
    r"\(= 11RT\)"))

q(119, "Work, Energy and Power",
  p("Consider a drop of rain water having mass 1 g falling from a height of 1 km. It hits the ground with a speed of 50 m/s. Take 'g' constant with a value 10 m/s<sup>2</sup>. The work done by the (i) gravitational force and the (ii) resistive force of air is :"),
  opts("(i) \\(-10\\) J, (ii) \\(-8.25\\) J", "(i) 1.25 J, (ii) \\(-8.25\\) J", "(i) 100 J, (ii) 8.75 J", "(i) 10 J, (ii) \\(-8.75\\) J"),
  ["D"],
  p(r"\(w_g = mgh = 10^{-3} \times 10 \times 10^3 = 10\) J",
    r"\(w_{all} = \Delta KE = \frac{1}{2} \times 10^{-3} \times 50 \times 50 = \frac{2.5}{2}\) J = 1.25 J",
    r"\(w_g + w_R = 1.25\)",
    r"\(w_R = -10 + 1.25\) J = \(-8.75\) J"))

at(42)

q(120, "Thermodynamics",
  p(r"A carnot engine having an efficiency of \(\frac{1}{10}\) as heat engine, is used as a refrigerator. If the work done on the system is 10 J, the amont of energy absorbed from the reservoir at lower temperature is :"),
  opts("1 J", "90 J", "99 J", "100 J"),
  ["B"],
  p(img(120, 42, (170, 450, 330, 675), "a refrigerator: heat q2 taken from the cold reservoir, work W done on the system, heat q1 given to the hot reservoir"),
    r"\(\frac{W}{q_1} = \frac{1}{10} = \frac{10}{q_1} \Rightarrow q_1 = 100\) J",
    r"so \(q_2 = 100 - 10 = 90\) J"))

q(121, "Moving Charges and Magnetism",
  p(r"An arrangement of three parallel straight wires placed perpendicular to plane of paper carrying same current 'I' along the same direction is shown in figure. Magnitude of force per unit length on the middle wire 'B' is given by",
    img(121, 42, (460, 1020, 720, 1245), "three parallel wires perpendicular to the page: B in the middle, C a distance d to its right and A a distance d below it, the lines BC and BA at 90 degrees")),
  opts(r"\(\frac{\mu_0 i^2}{2\pi d}\)", r"\(\frac{2\mu_0 i^2}{\pi d}\)", r"\(\frac{\sqrt{2}\mu_0 i^2}{\pi d}\)", r"\(\frac{\mu_0 i^2}{\sqrt{2}\pi d}\)"),
  ["D"],
  p(r"Each of A and C exerts a force \(F = \frac{\mu_0 I^2}{2\pi d}\) on B, at right angles to each other",
    r"so the net force \(= \sqrt{2}F\)",
    r"\(= \frac{\sqrt{2}\mu_0 I^2}{2\pi d} = \frac{\mu_0 i^2}{\sqrt{2}\pi d}\)"))

at(43)

q(122, "Motion in a Plane",
  p(r"The x and y corrdinates of the particle at any time are x = 5t \(-\) 2t<sup>2</sup> and y = 10t respectively, where x and y are in meters and t in seconds. The acceleration of the particle at t = 2s is :"),
  opts("0", "5 m/s<sup>2</sup>", r"\(-4\) m/s<sup>2</sup>", r"\(-8\) m/s<sup>2</sup>"),
  ["C"],
  p(r"\(x = 5t - 2t^2\), \(V_x = \frac{dx}{dt} = 5 - 4t\), \(a_x = -4\)",
    r"\(y = 10t\), \(V_y = 10\), \(a_y = 0\)",
    r"so \(\vec{a} = -4\hat{i}\)"),
  note="The source prints y = 410t; read as y = 10t, as in the printed working (V_y = 10). The answer does not depend on y.")

q(123, "Ray Optics and Optical Instruments",
  p(r"The ratio of resolving powers of an optical microscope for two wavelengths \(\lambda_1\) = 4000 \(\mathrm{\AA}\) and \(\lambda_2\) = 6000 \(\mathrm{\AA}\) is :"),
  opts("8 : 27", "9 : 4", "3 : 2", "16 : 81"),
  ["C"],
  p(r"R.P. \(\propto \frac{1}{\lambda}\)",
    r"so \(\frac{RP_1}{RP_2} = \frac{\lambda_2}{\lambda_1} = \frac{6000}{4000} = \frac{3}{2}\)"))

q(124, "Motion in a Straight Line",
  p("Preeti reached the metro station and found that the escalator was not working. She walked up the stationary escalator in time \\(t_1\\). On other days, if she remains stationary on the moving escalator, then the escalator takes her up in time \\(t_2\\). The time taken by her to walk up on the moving escalator will be :"),
  opts(r"\(\frac{t_1 + t_2}{2}\)", r"\(\frac{t_1 t_2}{t_2 - t_1}\)", r"\(\frac{t_1 t_2}{t_2 + t_1}\)", r"\(t_1 - t_2\)"),
  ["C"],
  p("h is height curved to reach from one floor to other floor",
    r"speed of walking = \(\frac{h}{t_1} = V_1\)",
    r"speed of escalator = \(\frac{h}{t_2} = V_2\)",
    r"so time taken when escalator is walking and she is also walking on it = \(t = \frac{h}{V_1 + V_2}\)",
    r"\(\frac{1}{t} = \frac{V_1 + V_2}{h} = \frac{1}{t_1} + \frac{1}{t_2}\)",
    r"\(t = \frac{t_1 t_2}{t_1 + t_2}\)"))

at(44)

q(125, "Thermal Properties of Matter",
  p("A spherical black body with a radius of 12 cm radiates 450 watt power at 500 K. If the radius were halved and the temperature doubled, the power radiated in watt would be :"),
  opts("225", "450", "1000", "1800"),
  ["D"],
  p(r"\(P = \sigma A T^4\)",
    r"\(P' = \sigma\left(\frac{A}{4}\right)(2T)^4 = 4P = 4 \times 450\) watt",
    "= 1800 watt."))

q(126, "Current Electricity",
  p("A potentiometer is an accurate and versatile device to meke electrical measurements of E.M.F. because the method involves :"),
  opts("cells", "potential gradients", "a condition of no current flow through the galvanometer", "a combination of cells, galvanometer and resistance"),
  ["C"],
  p("Potentiometer is more accure because it doesn't draw any current at the balance point"))

at(45)

q(127, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The given electrical network is equivalent to",
    img(127, 45, (170, 150, 580, 215), "two input terminals joined to a NOR-type gate (OR gate with a bubble), whose output goes to a second OR-type gate with a bubble and then to a NOT gate, with output Y")),
  opts("AND gate", "OR gate", "NOR gate", "NOT gate"),
  ["C"],
  p(img(127, 45, (170, 480, 665, 610), "the same network with the outputs labelled (A+B) complemented after the first gate, A+B after the second, and Y = (A+B) complemented"),
    r"\(Y = \overline{(A + B)}\)",
    "NOR gate"))

q(128, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a common emitter transistor amplifier the audio signal voltage across the collector is 3V. The resistance of collector is 3 k\(\Omega\). If current gain is 100 and the base resistance is 2k\(\Omega\), the voltage and power gain of the amplifier is :"),
  opts("200 and 1000", "15 and 200", "150 and 15000", "20 and 2000"),
  ["C"],
  p(r"\(i_c = \frac{3}{3 \times 10^3} = 10^{-3}\) A",
    r"\(i_b = \frac{i_c}{\beta} = 10^{-5}\) A",
    r"\(R_b = 200\ \Omega\)",
    r"\(V_{in} = R_b i_b = 2 \times 10^{-2}\) volt",
    r"so voltage gain = \(\frac{3}{2 \times 10^{-2}} = 150\)",
    "Power gain = 150 \\(\\times\\) 100 = 15000"))

at(45)

q(129, "System of Particles and Rotational Motion",
  p(r"Two discs of same moment of inertia rotating about their regular axis passing through centre and perpendicular to the plane of disc with angular velocities \(\omega_1\) and \(\omega_2\). They are brought into contact face to face coinciding the axis of rotation. The expression for loss of energy during this process is :"),
  opts(r"\(\frac{I}{2}(\omega_1 + \omega_2)^2\)", r"\(\frac{1}{4}I(\omega_1 - \omega_2)^2\)", r"\(I(\omega_1 - \omega_2)^2\)", r"\(\frac{1}{8}I(\omega_1 - \omega_2)^2\)"),
  ["B"],
  p(r"Applying angular momentum conservation \(I_1\omega_1 + I_2\omega_2 = (I_1 + I_2)\omega_{final}\)",
    r"\(\omega_f = \frac{\omega_1 + \omega_2}{2}\)",
    r"So loss = \(\frac{1}{2}(2I)\left(\frac{\omega_1 + \omega_2}{2}\right)^2 - \frac{1}{2}I(\omega_1^2 + \omega_2^2)\)",
    r"\(= \frac{1}{4}I(\omega_1 - \omega_2)^2\)"))

at(46)

q(130, "Wave Optics",
  p(r"Young's double slit experiment is first performed in air and then in a medium other than air. It is found that 8<sup>th</sup> bright fringe in the medium lies where 5<sup>th</sup> dark fringe lies in air. The refractive index of the medium is nearly :"),
  opts("1.25", "1.59", "1.69", "1.78"),
  ["D"],
  p(r"In air distance of 5<sup>th</sup> dark fringe = \(\frac{9}{2}\beta = \frac{9}{2}\frac{\lambda_0 D}{d}\)",
    r"So \(8\frac{\lambda_0}{n}\frac{D}{d} = \frac{9}{2}\frac{\lambda_0 D}{d}\)",
    r"So \(n = \frac{16}{9} = 1.78\)"))

q(131, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which one of the following represents forward bias diode?",
    img(131, 46, (170, 1125, 950, 1260), "four diodes in series with a resistor R, with end potentials: (1) 0 V and -2 V, (2) -4 V and -3 V, (3) -2 V and +2 V, (4) 3 V and 5 V")),
  opts(r"0 V, diode, R, \(-2\) V", r"\(-4\) V, diode, R, \(-3\) V", r"\(-2\) V, diode, R, \(+2\) V", "3 V, diode, R, 5 V"),
  ["A"],
  p(r"(0 volt) diode, R, \(-2\) volt: the p-side is at the higher potential, so the diode is forward biased."))

at(47)

q(132, "Wave Optics",
  p(r"Two polaroids \(P_1\) and \(P_2\) are placed with their axis perpendicular to each other. Unpolarised light \(I_0\) is incident on \(P_1\). A third Polaroid \(P_3\) is kept in between \(P_1\) and \(P_2\) such that its axis makes an angle 45\(^\circ\) with that of \(P_1\). The intensity of transmitted light though \(P_2\) is :"),
  opts(r"\(\frac{I_0}{2}\)", r"\(\frac{I_0}{4}\)", r"\(\frac{I_0}{8}\)", r"\(\frac{I_0}{16}\)"),
  ["C"],
  p(img(132, 47, (170, 465, 600, 615), "light I0 through polaroid P1 giving I0/2, through P3 at 45 degrees giving I0/4, and through P2 perpendicular to P1"),
    r"\(i_f = \frac{I_0}{4}\left(\frac{1}{\sqrt{2}}\right)^2 = \frac{I_0}{8}\)"))

q(133, "Electromagnetic Waves",
  p(r"In an electromagnetic wave in free space the root mean square value of the electric field is \(E_{rms}\) = 6V/m. The peak value of the magnetic field is :"),
  opts(r"\(1.41 \times 10^{-8}\) T", r"\(2.83 \times 10^{-8}\) T", r"\(0.70 \times 10^{-8}\) T", r"\(4.23 \times 10^{-8}\) T"),
  ["B"],
  p(r"\(E_0 = \sqrt{2}E_{rms} = \sqrt{2} \times 6\) V/m",
    r"\(B_0 = \frac{E_0}{C} = \frac{\sqrt{2} \times 6}{3 \times 10^8} = \sqrt{2} \times 2 \times 10^{-8}\) T",
    r"\(= 2 \times 1.414 \times 10^{-8}\) T",
    r"\(= 2.828 \times 10^{-8}\) T"),
  )

q(134, "Magnetism and Matter",
  p(r"If \(\theta_1\) and \(\theta_2\) be the apparent angles of dip observed in two vertical planes at right angles to each other, then the true angle of dip \(\theta\) is given by"),
  opts(r"\(\cot^2\theta = \cot^2\theta_1 + \cot^2\theta_2\)", r"\(\tan^2\theta = \tan^2\theta_1 + \tan^2\theta_2\)", r"\(\cot^2\theta = \cot^2\theta_1 - \cot^2\theta_2\)", r"\(\tan^2\theta = \tan^2\theta_1 - \tan^2\theta_2\)"),
  ["A"],
  p(r"\(\cot^2\theta = \cot^2\theta_1 + \cot^2\theta_2\) (standard result)"))

q(135, "Electrostatic Potential and Capacitance",
  p("The diagrams below show regions of equipotentials.",
    img(135, 48, (170, 116, 950, 355), "four sets of equipotential lines (a) to (d) with points A and B: (a) 10, 20, 30, 40 V plane lines with A on 10-20 V and B at 40 V side, (b) curved lines 10 to 40 V, (c) lines 10, 20, 30, 40 V, (d) concentric arcs from 10 V to 40 V"),
    "A positive charge is moved from A to B in each diagram"),
  opts("Maximum work is required to move q in figure (c).", "In all the four cases the work done is the same.", "Minimum work is required to move q in figure (a)", "Maximum work is required to move q in figure (b)."),
  ["B"],
  p("In all cases work done will be equal as",
    r"\(W = q(V_f - V_i)\)"))

paper.save()
