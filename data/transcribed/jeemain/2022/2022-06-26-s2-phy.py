"""26 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-26-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("The dimension of mutual inductance is :"),
  opts(r"\([\mathrm{ML^2T^{-2}A^{-1}}]\)", r"\([\mathrm{ML^2T^{-3}A^{-1}}]\)", r"\([\mathrm{ML^2T^{-2}A^{-2}}]\)", r"\([\mathrm{ML^2T^{-3}A^{-2}}]\)"),
  ["C"],
  p(r"\(M = ?\)",
    r"\(\phi = Mi = BA\), \(F = qvB\)",
    r"\(M = \frac{A \times F}{i \times qV}\)",
    r"\(= \frac{L^2 \times MLT^{-2}}{A \times AT \times LT^{-1}} = ML^2T^{-2}A^{-2}\)."))

q(2, "Laws of Motion",
  p(r"In the arrangement shown in figure \(a_1, a_2, a_3\) and \(a_4\) are the accelerations of masses \(m_1, m_2, m_3\) and \(m_4\) respectively. Which of the following relation is true for this arrangement ?",
    img(2, 2, (180, 845, 370, 1240), "a pulley fixed to the ceiling carries a string with mass m1 on one side; the other side carries a second pulley with m2 hanging on one side, whose string carries a third pulley with m3 on one side and m4 on the other")),
  opts(r"\(4a_1 + 2a_2 + a_3 + a_4 = 0\)", r"\(a_1 + 4a_2 + 3a_3 + a_4 = 0\)", r"\(a_1 + 4a_2 + 3a_3 + 2a_4 = 0\)", r"\(2a_1 + 2a_2 + 3a_3 + a_4 = 0\)"),
  ["A"],
  p(r"\(a_1 = \frac{x - a_2}{z}\)",
    img(2, 3, (180, 205, 340, 500), "the same arrangement with the accelerations a1, a2, a3, a4 drawn upward beside m1, m2, m3, m4 and the string displacement x marked downward below the first pulley"),
    r"\(x = za_1 + a_2\)",
    r"\(x = \frac{-a_3 - a_4}{z} = za_1 + a_2\)",
    r"\(-a_3 - a_4 = 4a_1 + 2a_2\)",
    r"\(4a_1 + 2a_2 + a_3 + a_4\)."))

at(3)

q(3, "Work, Energy and Power",
  p(r"Arrange the four graphs in descending order of total work done; where \(W_1, W_2, W_3\) and \(W_4\) are the work done corresponding to figure a, b, c and d respectively.",
    img(3, 3, (180, 790, 440, 915), "Figure-a: force F against displacement x; a straight line rising from -F at the origin side, crossing zero at x0 and reaching F at x1"),
    img(3, 3, (180, 935, 465, 1060), "Figure-b: F against x; a straight line crossing zero at x0 and rising to F at x1, then constant at F up to x2, then dropping to zero"),
    img(3, 3, (180, 1085, 445, 1210), "Figure-c: F against x; a straight line from -F crossing zero at x0, rising to F at x1, constant at F up to x2, then falling linearly to zero"),
    img(3, 3, (180, 1235, 465, 1360), "Figure-d: F against x; a line falling from F at the axis to zero at x0 and to -F at x1, constant at -F up to x2, then rising steeply back to F at x3")),
  opts(r"\(W_3 > W_2 > W_1 > W_4\)", r"\(W_3 > W_2 > W_4 > W_1\)", r"\(W_2 > W_3 > W_4 > W_1\)", r"\(W_2 > W_3 > W_1 > W_4\)"),
  ["A"],
  p("Positive work greater than negative work",
    r"\(W_3 > W_2 > W_1 > W_4\)."))

at(4)

q(4, "System of Particles and Rotational Motion",
  p("A solid spherical ball is rolling on a frictionless horizontal plane surface about its axis of symmetry. The ratio of rotational kinetic energy of the ball to its total kinetic energy is -"),
  opts(r"\(\frac{2}{5}\)", r"\(\frac{2}{7}\)", r"\(\frac{1}{5}\)", r"\(\frac{7}{10}\)"),
  ["B"],
  p(r"\(\frac{KE_R}{KE} = \frac{\frac{1}{2}mV^2 \times \frac{K^2}{R^2}}{\frac{1}{2}mV^2\left(1 + \frac{K^2}{R^2}\right)} = \frac{\frac{2}{5}}{7/5} = \frac{2}{7}\)",
    r"For solid ball \(\frac{K^2}{R^2} = \frac{2}{5}\)."))

at(5)

q(5, "Gravitation",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R.",
    "Assertion A: If we move from poles to equator, the direction of acceleration due to gravity of earth always points towards the center of earth without any variation in its magnitude.",
    "Reason R: At equator, the direction of acceleration due to the gravity is towards the center of earth.",
    "In the light of above statements, choose the correct answer from the options given below"),
  opts("Both A and R are true and R is the correct explanation of A.", "Both A and R are true but R is NOT the correct explanation of A.", "A is true but R is false", "A is false but R is true"),
  ["D"],
  p("Acceleration always directed toward centre",
    r"\(g_{pole} > g_{equator}\)."))

q(6, "Mechanical Properties of Fluids",
  p(r"If \(\rho\) is the density and \(\eta\) is coefficient of viscosity of fluid which flows with a speed \(v\) in the pipe of diameter d, the correct formula for Reynolds number \(R_e\) is :"),
  opts(r"\(R_e = \frac{\eta d}{\rho v}\)", r"\(R_e = \frac{\rho v}{\eta d}\)", r"\(R_e = \frac{\rho v d}{\eta}\)", r"\(R_e = \frac{\eta}{\rho v d}\)"),
  ["C"],
  p(r"\(R = \frac{\rho Vd}{\eta}\)",
    r"\(\rho = ML^{-3}\)",
    r"\(V = LT^{-1}\)",
    r"\(d = L\)",
    r"\(\eta = \frac{ML^{-3} \times L \times LT^{-1}}{ML^{-1}T^{-1}}\); \(R = [M^0L^0T^0]\)",
    "As we know Reynolds number is dimensionless."))

at(6)

q(7, "Kinetic Theory",
  p(r"A flask contains argon and oxygen in the ratio of 3:2 in mass and the mixture is kept at 27&deg;C. The ratio of their average kinetic energy per molecule respectively"),
  opts("3:2", "9:4", "2:3", "1:1"),
  ["A", "B", "C", "D"],
  p(r"\(\frac{m_1}{m_2} = \frac{3}{2}\) \(\Rightarrow f_1 = 3\); \(f_2 = 5\)",
    r"\(T = 27^\circ\)C; \(KE_{av} = \frac{f}{2}KT\)",
    r"\(\frac{KE_1}{KE_2} = \frac{3}{5}\) Ans.",
    r"Remark: Ratio of average translational kinetic energy per molecule = 1 : 1."),
  status="BONUS",
  key="Resonance: Bonus (none of the options matches)",
  note="Resonance's answer is Bonus: the working gives 3 : 5 for the total average kinetic energy per molecule, which is not an option, and 1 : 1 for the translational part (option D). The question as printed ends at 'respectively' without saying which ratio is asked (argon : oxygen is meant).")

q(8, "Electrostatic Potential and Capacitance",
  p(r"The charge on capacitor of capacitance \(15\ \mu F\) in the figure given below is :",
    img(8, 6, (185, 685, 440, 860), "a series loop of three capacitors 10 microfarad, 15 microfarad and 20 microfarad connected to a 13 V battery with its positive terminal on the left")),
  opts(r"\(60\ \mu C\)", r"\(130\ \mu C\)", r"\(260\ \mu C\)", r"\(585\ \mu C\)"),
  ["A"],
  p(r"\(\frac{1}{C_{eq}} = \frac{1}{10} + \frac{1}{15} + \frac{1}{20}\)",
    r"\(= \frac{6 + 4 + 3}{60}\)",
    r"\(q = C_{eq} \times V\)",
    r"\(\frac{60}{13} \times 13\)",
    r"\(q = 60\ \mu C\)."))

at(7)

q(9, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with plate area A and plate separation d=2 m has a capacitance of \(4\ \mu F\). The new capacitance of the system if half of the space between them is filled with a dielectric material of dielectric constant K=3 (as shown in figure) will be :",
    img(9, 7, (200, 240, 345, 465), "two parallel plates a distance d apart; the right half of the gap, next to the right plate, is filled with a hatched dielectric slab marked K = 3")),
  opts(r"\(2\ \mu F\)", r"\(32\ \mu F\)", r"\(6\ \mu F\)", r"\(8\ \mu F\)"),
  ["C"],
  p(r"\(C_1 = \frac{A\epsilon_0}{d/2} = 2C_0\)  \(C_0 = 4\)",
    r"\(C_2 = \frac{A\epsilon_0}{d/2} \times 3 = 6C_0\)",
    r"\(C_{eq} = \frac{C_1C_2}{C_1 + C_2}\)",
    r"\(= \frac{2C_0 \times 6C_0}{8C_0} = \frac{12}{8}C_0\)",
    r"\(= \frac{3}{2} \times 4 = 6\)."))

q(10, "Electric Charges and Fields",
  p(r"Sixty four conducting drops each of radius 0.02 m and each carrying a charge of \(5\ \mu C\) are combined to form a bigger drop. The ratio of surface density of bigger drop to the smaller drop will be :"),
  opts("1:4", "4:1", "1:8", "8:1"),
  ["B"],
  p(r"\(n = 64\)",
    r"\(r = 0.02\) m",
    r"\(q = 5\ \mu C\)",
    r"\(\frac{\sigma_2}{\sigma_1} = ?\)",
    r"\(nr^3 = R^3\)",
    r"\(R = rn^{1/3}\)",
    r"\(= 4 \times (64)^{1/3}\)",
    r"\(= 4r\)",
    r"\(\sigma = \frac{q}{4\pi r^2}\)",
    r"\(\frac{\sigma_2}{\sigma_1} = \frac{q_2}{q_1} \times \left(\frac{r_1}{r_2}\right)^2 = n \times \left(\frac{1}{4}\right)^2\)",
    r"\(= 64 \times \frac{1}{16} = 4\)."))

at(8)

q(11, "Current Electricity",
  p("The equivalent resistance between points A and B in the given network is :",
    img(11, 8, (185, 700, 460, 905), "a network between A and B: A is joined to B directly through a 10 ohm resistor along the bottom, two more 10 ohm resistors and a 10 ohm chord to the arc, and the outer arc from A to B carries a 5 ohm, 5 ohm, 5 ohm and 5 ohm resistor in series")),
  opts(r"\(65\ \Omega\)", r"\(20\ \Omega\)", r"\(5\ \Omega\)", r"\(2\ \Omega\)"),
  ["C"],
  p(img(11, 8, (180, 1110, 950, 1310), "the network redrawn as a ladder between A (top) and B (bottom): four 10 ohm resistors and one 5 ohm resistor in parallel columns, with 5 ohm resistors along the bottom between the columns"),
    img(11, 9, (500, 150, 960, 330), "the simplified circuits: a loop A to B with 10 ohm on the left and 5 ohm plus 5 ohm on the right, then two 10 ohm resistors in parallel between A and B"),
    r"\(R_{AB} = 5\ \Omega\)."))

at(9)

q(12, "Magnetism and Matter",
  p(r"A bar magnet having a magnetic moment of \(2.0 \times 10^5\ \mathrm{JT^{-1}}\), is placed along the direction of uniform magnetic field of magnitude \(B = 14 \times 10^{-5}\ T\). The work done in rotating the magnet slowly through \(60^\circ\) from the direction of field is :"),
  opts("14 J", "8.4 J", "4 J", "1.4 J"),
  ["A"],
  p(r"\(m = 2 \times 10^5\)",
    r"\(B = 14 \times 10^{-5}\) T",
    r"\(W = U_2 - U_1\)",
    r"\(\theta_1 = 0^\circ\)",
    r"\(\theta_2 = 60^\circ\)",
    r"\(U = -MB\cos\theta\)",
    r"\(= -MB\cos\theta_2 + MB\cos\theta_1\)",
    r"\(MB(\cos\theta_1 - \cos\theta_2)\)",
    r"\(= 2 \times 10^5 \times 14 \times 10^{-5} \times \left(\frac{1}{2} - 1\right)\)",
    r"\(= -14\)."),
  note="The working ends with -14 (it takes cos 60 minus cos 0 with the wrong sign); the magnitude 14 J matches option A, the printed answer.")

at(10)

q(13, "Electromagnetic Induction",
  p(r"Two coils of self inductance \(L_1\) and \(L_2\) are connected in series combination having mutual inductance of the coils as M. The equivalent self inductance of the combination will be :",
    img(13, 10, (175, 230, 560, 330), "two coils joined in series with the current I entering at the left end, flowing through both coils and leaving at the right end")),
  opts(r"\(\frac{1}{L_1} + \frac{1}{L_2} + \frac{1}{M}\)", r"\(L_1 + L_2 + M\)", r"\(L_1 + L_2 + 2M\)", r"\(L_1 + L_2 - 2M\)"),
  ["D"],
  p(r"\(L = L_1 + L_2 + M \times 2\) if current in same direction",
    r"\(L_{eq} = L_1 + L_2 - M \times 2\) Ans."))

q(14, "Electromagnetic Induction",
  p(r"A metallic conductor of length 1m rotates in a vertical plane parallel to east-west direction about one of its end with angular velocity \(5\ \mathrm{rad\ s^{-1}}\). If the horizontal component of earth's magnetic field is \(0.2 \times 10^{-4}\ T\), then emf induced between the two ends of the conductor is :"),
  opts(r"\(5\ \mu V\)", r"\(50\ \mu V\)", r"\(5\ mV\)", r"\(50\ mV\)"),
  ["B"],
  p(r"\(\ell = 1\) m",
    r"\(\omega = 5\)",
    r"\(B_H = 0.2 \times 10^{-4}\ T\)",
    r"\(\varepsilon = ?\)",
    r"\(\epsilon = \frac{1}{2}B\omega\ell^2 = \frac{1}{2} \times 0.2 \times 10^{-4} \times 5 \times 1^2 = 5 \times 10^{-5}\) V \(= 50\ \mu\)V Ans."),
  note="The PDF's working leaves the value of B_H blank; it is filled in here from the question.")

at(11)

q(15, "Electromagnetic Waves",
  p("Which is the correct ascending order of wavelengths ?"),
  opts(r"\(\lambda_{visible} \lt \lambda_{X\text{-}ray} \lt \lambda_{gamma\text{-}ray} \lt \lambda_{microwave}\)",
       r"\(\lambda_{gamma\text{-}ray} \lt \lambda_{X\text{-}ray} \lt \lambda_{visible} \lt \lambda_{microwave}\)",
       r"\(\lambda_{X\text{-}ray} \lt \lambda_{gamma\text{-}ray} \lt \lambda_{visible} \lt \lambda_{microwave}\)",
       r"\(\lambda_{microwave} \lt \lambda_{visible} \lt \lambda_{gamma\text{-}ray} \lt \lambda_{X\text{-}ray}\)"),
  ["B"],
  None)

q(16, "Waves",
  p(r"For a specific wavelength 670 nm of light coming from a galaxy moving with velocity \(v\), the observed wavelength is 670.7 nm. The value of \(v\) is :"),
  opts(r"\(3 \times 10^8\ \mathrm{ms^{-1}}\)", r"\(3 \times 10^{10}\ \mathrm{ms^{-1}}\)", r"\(3.13 \times 10^5\ \mathrm{ms^{-1}}\)", r"\(4.48 \times 10^5\ \mathrm{ms^{-1}}\)"),
  ["C"],
  p(r"\(\lambda = 670\) nm",
    r"\(\Delta\lambda = 0.7\) nm",
    r"\(\frac{\Delta\lambda}{\lambda} = \frac{v}{C}\); \(V = \frac{\Delta\lambda}{\lambda} \times C\)",
    r"\(= \frac{0.7}{670} \times 3 \times 10^8 = 3.13 \times 10^5\) m/s."))

q(17, "Dual Nature of Radiation and Matter",
  p(r"A metal surface is illuminated by a radiation of wavelength 4500 &Aring;. The ejected photo-electron enters a constant magnetic field of 2 mT making an angle of \(90^\circ\) with the magnetic field. If it starts revolving in a circular path of radius 2 mm, the work function of the metal is approximately :"),
  opts("1.36 eV", "1.69 eV", "2.78 eV", "2.23 eV"),
  ["A"],
  p(r"\(\lambda, \beta, \gamma, \phi = ?\)",
    r"\(KE = \frac{hc}{\lambda} - \phi\)",
    r"\(r = \frac{mv}{qB} = \frac{\sqrt{2mKE}}{qB}\)",
    r"\(KE = \frac{r^2q^2B^2}{2m}\)",
    r"\(= \frac{(2 \times 10^{-3})^2 \times 1.6 \times 10^{-19} \times (2 \times 10^{-3})^2}{2 \times 9.1 \times 10^{-31}}\) eV",
    r"\(= \frac{10^{-6-9-6+31} \times 2 \times 1.6 \times 4}{2 \times 9.1}\) eV",
    r"\(= \frac{2 \times 6.4}{9.1}\) eV",
    r"\(E = \frac{hc}{\lambda} = \frac{12400}{4500}\) eV",
    r"\(= \frac{124}{45}\) eV",
    r"\(\phi = E - KE\)",
    r"\(= \frac{124}{45} - \frac{6.4 \times 2}{9.1} = 2.755 - 1.4\)",
    r"\(1.355 = 1.36\) eV."))

at(12)

q(18, "Nuclei",
  p("A radioactive nucleus can decay by two different processes. Half-life for the first process is 3.0 hours while it is 4.5 hours for the second process. The effective half-life of the nucleus will be :"),
  opts("3.75 hours", "0.56 hours", "0.26 hours", "1.80 hours"),
  ["D"],
  p(r"\(T_1 = 3\)",
    r"\(T_2 = 4.5\)",
    r"\(T_{eq} = \frac{T_1 \times T_2}{T_1 + T_2} = \frac{3 \times 4.5}{7.5} = 1.8\) hr."))

at(13)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The positive feedback is required by an amplifier to act an oscillator. The feedback here means :"),
  opts("External input is necessary to sustain ac signal in output.", "A portion of the output power is returned back to the input.", "Feedback can be achieved by LR network.", "The base-collector junction must be forward biased."),
  ["B"],
  None)

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A sinusoidal wave \(y(t) = 40\sin(10 \times 10^6\pi t)\) is amplitude modulated by another sinusoidal wave \(x(t) = 20\sin(1000\pi t)\). The amplitude of minimum frequency component of modulated signal is :"),
  opts("0.5", "0.25", "20", "10"),
  ["D"],
  p(r"\(\mu = \frac{A_m}{A_c} = \frac{20}{40} = \frac{1}{2}\)",
    r"Modulated amplitude \(= \frac{\mu A_c}{2}\)",
    r"\(= \frac{1}{2} \times \frac{40}{2} = 10\)."))

q(21, "Motion in a Straight Line",
  p(r"A ball is projected vertically upward with an initial velocity of \(50\ \mathrm{ms^{-1}}\) at \(t = 0\)s. At \(t = 2\)s, another ball is projected vertically upward with same velocity. At \(t =\) ______ s, second ball will meet the first ball (\(g = 10\ \mathrm{ms^{-2}}\))."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(u = 50\)",
    img(21, 13, (175, 1100, 370, 1295), "a vertical-throw diagram: the first ball starts at t = 0 and returns at t = 10, reaching the top at t = 5, with the positions at t = 4 and t = 6 joined by a dashed line"),
    r"\(T = \frac{2u}{g} = \frac{2 \times 50}{10} = \frac{100}{10} = 10\); \(t_a = t_d = 5\)  Ans. 6"))

at(14)

q(22, "Laws of Motion",
  p(r"A batsman hits back a ball of mass 0.4 kg straight in the direction of the bowler without changing its initial speed of \(15\ \mathrm{ms^{-1}}\). The impulse imparted to the ball is ______ Ns."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\Delta p = I = 2mu\)",
    r"\(= 2 \times 0.4 \times 15\)",
    r"\(= 12\)  Ans."))

q(23, "Laws of Motion",
  p(r"A system to 10 balls each of mass 2 kg are connected via massless and unstretchable string. The system is allowed to slip over the edge of a smooth table as shown in figure. Tension on the string between the 7<sup>th</sup> and 8<sup>th</sup> ball is ______ N when 6<sup>th</sup> ball just leaves the table.",
    img(23, 14, (205, 535, 480, 705), "ten balls on a string: the 10th ball at the left end of a row lying on a smooth table top, the string passing over the right edge and hanging down with the 1st ball at the bottom")),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(F = ma\)",
    r"\(6mg = 10ma\)",
    r"\(a = \frac{6g}{10}\)",
    r"\(T = ma\)",
    r"\(T = 3m \times \frac{6g}{10}\)",
    r"\(= \frac{18}{10} \times 2 \times 10 = 36\)."))

q(24, "Thermal Properties of Matter",
  p(r"A geyser heats water flowing at a rate of 2.0 kg per minute from \(30^\circ\)C to \(70^\circ\)C. If geyser operates on a gas burner, the rate of combustion of fuel will be ______ \(\mathrm{g\ min^{-1}}\)",
    r"[Heat of combustion = \(8 \times 10^3\ \mathrm{Jg^{-1}}\), Specific heat of water = \(4.2\ \mathrm{Jg^{-1}\,^\circ C^{-1}}\)]"),
  [],
  {"value": 42, "tolerance": 0},
  p(r"\(\frac{dm}{dt} = 2\) kg/min",
    r"\(\theta_1 = 30^\circ\)C",
    r"\(\theta_2 = 70^\circ\)C",
    r"\(\frac{\Delta Q}{\Delta t} = \frac{dm}{dt} \times s\Delta\theta\)",
    r"\(\frac{\Delta Q}{\Delta t} = \frac{2}{60} \times 4.2 \times 40 = \frac{m}{t} \times L\)",
    r"\(\frac{\Delta Q}{\Delta t} = \frac{m}{t} \times L\)",
    r"\(L\) = heat of combustion \(= 8 \times 10^3\)",
    r"\(\frac{m}{t} = \frac{2 \times 4.2 \times 40}{60 \times 8 \times 10^3}\)",
    r"\(= \frac{4.2}{6} \times 10^{-3} = 0.7 \times 10^{-3}\) kg/sec. = 0.7 g/min. = 42 gm/min."),
  note="The working's last line says 0.7 g/min; it should read 0.7 g/s, which is 42 g/min (the printed answer).")

at(15)

q(25, "Thermodynamics",
  p(r"A heat engine operates with the cold reservoir at temperature 324 K. The minimum temperature of the hot reservoir, if the heat engine takes 300 J heat from the hot reservoir and delivers 180 J heat to the cold reservoir per cycle, is ______ K."),
  [],
  {"value": 540, "tolerance": 0},
  p(r"\(T_2 = 324\)",
    r"\(Q_1 = 300\) J",
    r"\(Q_2 = 180\) J",
    r"\(\frac{T_1}{T_2} = \frac{Q_1}{Q_2}\)",
    r"\(T_1 = \frac{300}{180} \times 324 = 540\) K."))

q(26, "Waves",
  p("A set of 20 tuning forks is arranged in a series of increasing frequencies. If each fork gives 4 beats with respect to the preceding fork and the frequency of the last fork is twice the frequency of the first, then the frequency of last fork is ______ Hz."),
  [],
  {"value": 152, "tolerance": 0},
  p(r"\(n = 20\)",
    r"\(f_b = 4\)",
    r"\(f_{last} = 2f_1\)",
    r"\(f_{last} = f_1 + f_b \times (n - 1)\)",
    r"\(2f_1 = f_1 + 4 \times 19\)",
    r"\(f_1 = 76\)",
    r"\(f_{last} = 2 \times 76 = 152\)."),
  note="The PDF's working writes f_b = 3 but then uses 4 beats (4 × 19) as the question states; the answer 152 follows from 4.")

at(16)

q(27, "Moving Charges and Magnetism",
  p(r"Two 10 cm long, straight wires, each carrying a current of 5A are kept parallel to each other. If each wire experienced a force of \(10^{-5}\ N\), then separation between the wires is ______ cm."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\ell = 10\) cm",
    r"\(i = 5\)A",
    r"\(F = 10^{-5}\) N",
    r"\(d = ?\)",
    r"\(F = \frac{\mu_0 i_1 i_2}{2\pi d} \times \ell\)",
    r"\(10^{-5} = \frac{4\pi \times 10^{-7} \times 5^2}{2\pi \times d} \times 0.1\)",
    r"\(d = 2 \times \frac{25 \times 0.1 \times 10^{-7}}{10^{-5}}\)",
    r"\(50 \times 10^{-3}\) m = 5 cm."))

q(28, "Ray Optics and Optical Instruments",
  p(r"A small bulb is placed at the bottom of a tank containing water to a depth of \(\sqrt{7}\ m\). The refractive index of water is \(\frac{4}{3}\). The area of the surface of water through which light from the bulb can emerge out is \(x\pi\ m^2\). The value of \(x\) is ______."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(h = d = \sqrt{7}\)",
    r"\(\mu = \frac{4}{3}\)",
    r"\(A = x\pi\ m^2\)",
    r"\(x = ?\)",
    r"\(\sin c = \frac{1}{\mu} = \frac{3}{4}\)",
    r"\(\tan c = \frac{3}{\sqrt{16 - 9}} = \frac{3}{\sqrt{7}}\)",
    r"\(r = h\tan C\)",
    r"\(A = \pi r^2\)",
    r"\(= \pi h^2\tan^2 C\)",
    r"\(= \pi \times 7 \times \frac{9}{7} = 9\pi\)",
    r"\(x = 9\)  Ans."))

at(17)

q(29, "Experimental Skills",
  p(r"A travelling microscope is used to determine the refractive index of a glass slab. If 40 divisions are there in 1 cm on main scale and 50 Vernier scale divisions are equal to 49 main scale divisions, then least count of the travelling microscope is ______ \(\times 10^{-6}\ m\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(ms = \frac{1}{40}\) cm",
    r"\(50 \times vs = 49 \times ms\)",
    r"\(LC = ms - vs\)",
    r"\(= ms - \frac{49}{50}ms\)",
    r"\(= \frac{1}{50} \times ms\)",
    r"\(= \frac{1}{50} \times \frac{1}{40}\) cm \(= \frac{1}{2000} \times 10^{-2}\) m",
    r"\(= 5 \times 10^{-6}\) m."))

q(30, "Dual Nature of Radiation and Matter",
  p(r"The stopping potential for photoelectrons emitted from a surface illuminated by light of wavelength 6630 &Aring; is 0.42 V. If the threshold frequency is \(x \times 10^{13}\ /s\), where \(x\) is ______ (nearest integer).",
    r"(Given, speed light = \(3 \times 10^8\) m/s, Planck's constant = \(6.63 \times 10^{-34}\) Js)"),
  [],
  {"value": 35, "tolerance": 0},
  p(r"\(\lambda_{vs} = v_{th} = ?\)",
    r"\(eV_s = \frac{hc}{\lambda} - hv_{th}\)",
    r"\(\frac{eV_s}{h} = \frac{c}{\lambda} - v_{th}\)",
    r"\(v_{th} = \frac{c}{\lambda} - \frac{eV_s}{h}\)",
    r"\(= \frac{3 \times 10^8}{66330 \times 10^{-10}} - \frac{1.6 \times 10^{-19} \times 0.42}{6.63 \times 10^{-34}}\)",
    r"\(= \frac{3}{6.630} \times 10^{15} - \frac{1.6 \times 0.42}{6.63} \times 10^{15}\)",
    r"\(= 10^{15}\left(\frac{3}{6.630} - \frac{1.6 \times 0.42}{6.63}\right) = 0.4524 - 0.1013\)",
    r"\(v_{th} = 35.11 \times 10^{13}\)."))

paper.save()
