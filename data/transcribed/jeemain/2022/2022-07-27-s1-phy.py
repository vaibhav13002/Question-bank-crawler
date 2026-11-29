"""27 Jul 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-27-s1-phy")
q, img, at = paper.q, paper.img, paper.at


at(2)

q(1, "Units and Measurement",
  p("A torque meter is calibrated to reference standards of mass, length and time each with 5% accuracy. After calibration, the measured torque with this torque meter will have net accuracy of :"),
  opts("15%", "25%", "75%", "5%"),
  ["B"],
  p(r"\(\tau = ML^2T^{-2}\)",
    r"\(\frac{\Delta\tau}{\tau} = \frac{\Delta M}{M} + 2\frac{\Delta L}{L} + 2\frac{\Delta T}{T} = 5 + 10 + 10 = 25\%\)"))

q(2, "Motion in a Straight Line",
  p(r"A bullet is shot vertically downwards with an initial velocity of 100 m/s from a certain height. Within 10s, the bullet reaches the ground and instantaneously comes to rest due to the perfectly inelastic collision. The velocity-time curve for total time t = 20s will be:",
    r"(Take \(g = 10\ \mathrm{m/s^2}\))"),
  opts(img(2, 2, (242, 840, 475, 992), "v-t graph: velocity starts at -100 m/s and falls in a straight line to -200 m/s at 10 s, then drops to zero and stays zero up to 20 s", level=215),
       img(2, 2, (649, 840, 895, 985), "v-t graph: velocity starts at +100 m/s and falls in a straight line to zero at 10 s, then stays zero up to 20 s", level=215),
       img(2, 2, (242, 1008, 475, 1155), "v-t graph: velocity starts at zero and falls in a straight line to -100 m/s at 10 s, then jumps to zero and stays zero up to 20 s", level=215),
       img(2, 2, (649, 1012, 895, 1165), "v-t graph: velocity starts at -100 m/s and rises in a straight line to zero at 10 s, then stays zero up to 20 s", level=215)),
  ["A"],
  p(r"\(v = u + at \Rightarrow v = -100 - 10t\)",
    "which is a straight line with negative slope and negative intercept."))


at(3)

q(3, "Work, Energy and Power",
  p(r"Sand is being dropped from a stationary dropper at a rate of 0.5 kgs<sup>&minus;1</sup> on a conveyor belt moving with a velocity of 5 ms<sup>&minus;1</sup>. The power needed to keep the belt moving with the same velocity will be :"),
  opts("1.25 W", "2.5 W", "6.25 W", "12.5 W"),
  ["D"],
  p(r"\(F_{ext} + u_{rel}\frac{dm}{dt} = m\frac{dv}{dt}\)",
    r"\(F_{ext} + (-5) \times 0.5 = m \times 0\)",
    r"\(F_{ext} = 2.5\)",
    r"\(P = F_{ext}v = 2.5 \times 5\)",
    r"\(P = 12.5\)"))

q(4, "Laws of Motion",
  p(r"A bag is gently dropped on a conveyor belt moving at a speed of 2 m/s. The coefficient of friction between the conveyor belt and the bag is 0.4. Initially, the bag slips on the belt before it stops due to friction. The distance travelled by the bag on the belt during slipping motion, is : [Take \(g = 10\ \mathrm{m/s^2}\)]"),
  opts("2 m", "0.5 m", "3.2 m", "0.8 ms"),
  ["B"],
  p(r"The friction force \(\mu mg\) on the bag gives \(a = \mu g\).",
    r"\(v^2 - u^2 = 2as\)",
    r"\(2^2 - 0 = 2 \times 0.4 \times 10 \times S\)",
    r"\(S = 0.5\) m"))


at(4)

q(5, "Mechanical Properties of Fluids",
  p(r"Two cylindrical vessels of equal cross-sectional area 16 cm<sup>2</sup> contain water upto heights 100 cm and 150 cm respectively. The vessels are interconnected so that the water levels in them become equal. The work done by the force of gravity during the process, is [Take, density of water = \(10^3\ \mathrm{kg/m^3}\) and \(g = 10\ \mathrm{ms^{-2}}\)] :"),
  opts("0.25 J", "1 J", "8 J", "12 J"),
  ["B"],
  p("The final level of water in both vessels is 1.25 m.",
    r"\(m_1 = A\rho h_1,\ m_2 = A\rho h_2\)",
    r"\(u_i = m_1 g\frac{1.5}{2} + m_2 g\frac{1}{2}\)",
    r"\(u_f = mg\frac{1.25}{2} + mg\frac{1.25}{2} = mg \times 1.25 = A \times 1.25\rho g(1.25)\)",
    r"\(W_{gravity} = u_i - u_f = A\rho\left[\frac{(1.5)^2}{2} + \frac{1^2}{2} - (1.25)^2\right]g = 1\ \mathrm{J}\)"))

q(6, "Gravitation",
  p("Two satellites A and B, having masses in the ratio 4:3, are revolving in circular orbits of radii 3r and 4r respectively around the earth. The ratio of total mechanical energy of A to B is :"),
  opts("9:16", "16:9", "1:1", "4:3"),
  ["B"],
  p(r"\(E_1 = -\frac{GM}{6 \times r}4m\)",
    r"\(E_2 = -\frac{GM}{8 \times r}3m\)",
    r"\(\frac{E_1}{E_2} = \frac{4/3}{3/4} = \frac{16}{9}\)"))

at(5)

q(7, "Thermal Properties of Matter",
  p(r"If \(K_1\) and \(K_2\) are the thermal conductivities, \(L_1\) and \(L_2\) are the lengths and \(A_1\) and \(A_2\) are the cross sectional areas of steel and copper rods respectively such that \(\frac{K_2}{K_1} = 9\), \(\frac{A_1}{A_2} = 2\), \(\frac{L_1}{L_2} = 2\). Then, for the arrangement as shown in the figure, the value of temperature T of the steel - copper junction in the steady state will be :",
    img(7, 5, (245, 557, 605, 740), "a furnace at 450 degrees C on the left, a steel rod and then a thinner copper rod joined at a junction at temperature T, ending in an ice box at 0 degrees C on the right; the rods are surrounded by insulating material")),
  opts(r"18&deg;C", r"14&deg;C", r"45&deg;C", r"150&deg;C"),
  ["C"],
  p(r"\(\frac{450 - T}{\frac{L_1}{K_1A_1}} = \frac{T - 0}{\frac{L_2}{K_2A_2}}\)",
    r"\(450 - T = 9T\)",
    r"\(T = 45^\circ\)C"))


at(6)

q(8, "Thermal Properties of Matter",
  p("Read the following statements :",
    "A. When small temperature difference between a liquid and its surrounding is doubled, the rate of loss of heat of the liquid becomes twice.",
    "B. Two bodies P and Q having equal surface areas are maintained at temperature 10&deg;C and 20&deg;C. The thermal radiation emitted in a given time by P and Q are in the ratio 1:1.15.",
    "C. A Carnot Engine working between 100K and 400K has an efficiency of 75%.",
    "D. When small temperature difference between a liquid and its surrounding is quadrupled, the rate of loss of heat of the liquid becomes twice.",
    "Choose the correct answer from the options given below :"),
  opts("A, B, C only", "A, B only", "A, C only", "B, C, D only"),
  ["A"],
  p(r"\(\frac{-d\theta}{dt} = k(\theta - \theta_0)\)",
    r"\(\frac{E_1}{E_2} = \left(\frac{273 + 10}{273 + 20}\right)^4 = 1 : 1.15\)",
    r"\(\eta = 1 - \frac{T_2}{T_1} = \frac{3}{4}\)",
    r"\(\eta\) (%) = 75%"))


at(7)

q(9, "Kinetic Theory",
  p("Same gas is filled in two vessels of the same volume at the same temperature. If the ratio of the number of molecules is 1:4, then",
    "A. The r.m.s. velocity of gas molecules in two vessels will be the same.",
    "B. The ratio of pressure in these vessels will be 1:4.",
    "C. The ratio of pressure will be 1:1.",
    "D. The r.m.s. velocity of gas molecules in two vessels will be in the ratio of 1:4.",
    "Choose the correct answer from the options given below :"),
  opts("A and C only", "B and D only", "A and B only", "C and D only"),
  ["C"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\), so \(V_{rms}\) are same",
    r"\(PV = NkT\)",
    r"\(\frac{P_1}{P_2} = \frac{N_1}{N_2} = \frac{1}{4}\)"))

q(10, "Electric Charges and Fields",
  p(r"Two identical positive charges Q each are fixed at a distance of '2a' apart from each other. Another point charge \(q_0\) with mass 'm' is placed at midpoint between two fixed charges. For a small displacement along the line joining the fixed charges, the charge \(q_0\) executes SHM. The time period of oscillation of charge \(q_0\) will be :"),
  opts(r"\(\sqrt{\frac{4\pi^3\varepsilon_0 m a^3}{q_0 Q}}\)",
       r"\(\sqrt{\frac{q_0 Q}{4\pi^3\varepsilon_0 m a^3}}\)",
       r"\(\sqrt{\frac{2\pi^3\varepsilon_0 m a^3}{q_0 Q}}\)",
       r"\(\sqrt{\frac{8\pi^3\varepsilon_0 m a^3}{q_0 Q}}\)"),
  ["A"],
  p("Net force on charge q on displaced position (displaced by x from the midpoint, the fixed charges Q at distances a + x and a - x):",
    r"\(F = \frac{kQq_0}{(a + x)^2} - \frac{kQq_0}{(a - x)^2}\)",
    r"\(= -\frac{Qq_0}{4\pi\varepsilon_0}\frac{4x}{a^3}\ \{x \ll a\}\)",
    r"\(\Rightarrow F = -\left(\frac{Qq_0}{\pi\varepsilon_0 a^3}\right)x\), so \(T = 2\pi\sqrt{\frac{m}{k}}\)",
    r"\(T = 2\pi\sqrt{\frac{m\pi\varepsilon_0 a^3}{Qq_0}}\)",
    r"\(T = \sqrt{\frac{4\pi^3\varepsilon_0 a^3 m}{Qq_0}}\)"))


at(8)

q(11, "Current Electricity",
  p(r"Two sources of equal emfs are connected in series. This combination is connected to an external resistance R. The internal resistances of the two sources are \(r_1\) and \(r_2\) (\(r_1 \gt r_2\)). If the potential difference across the source of internal resistance \(r_1\) is zero, then the value of R will be :"),
  opts(r"\(r_1 - r_2\)", r"\(\frac{r_1 r_2}{r_1 + r_2}\)", r"\(\frac{r_1 + r_2}{2}\)", r"\(r_2 - r_1\)"),
  ["A"],
  p(r"Let current in circuit be i, so according to question \(\varepsilon - ir_1 = 0\)",
    r"\(\Rightarrow i = \varepsilon/r_1\)",
    r"Now for the circuit the current is \(i = \frac{2\varepsilon}{R + r_1 + r_2}\)",
    r"\(\frac{\varepsilon}{r_1} = \frac{2\varepsilon}{R + r_1 + r_2} \Rightarrow 2r_1 = R + r_1 + r_2\)",
    r"\(\Rightarrow R = 2r_1 - r_1 - r_2 \Rightarrow R = r_1 - r_2\)"))


at(9)

q(12, "Magnetism and Matter",
  p("Two bar magnets oscillate in a horizontal plane in earth's magnetic field with time periods of 3s and 4s respectively. If their moments of inertia are in the ratio of 3:2, then the ratio of their magnetic moments will be:"),
  opts("2:1", "8:3", "1:3", "27:16"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{I}{MB}}\)",
    r"\(\Rightarrow T^2 = 4\pi^2\frac{I}{MB} \Rightarrow M = \frac{4\pi^2 I}{T^2 B}\)",
    r"\(M \propto \frac{I}{T^2}\), so \(\frac{M_1}{M_2} = \frac{I_1}{I_2} \times \frac{T_2^2}{T_1^2} = \frac{8}{3}\)"))

q(13, "Magnetism and Matter",
  p(r"A magnet hung at 45&deg; with magnetic meridian makes an angle of 60&deg; with the horizontal. The actual value of the angle of dip is -"),
  opts(r"\(\tan^{-1}\left(\sqrt{\frac{3}{2}}\right)\)", r"\(\tan^{-1}\left(\sqrt{6}\right)\)",
       r"\(\tan^{-1}\left(\sqrt{\frac{2}{3}}\right)\)", r"\(\tan^{-1}\left(\sqrt{\frac{1}{2}}\right)\)"),
  ["A"],
  p(r"\(\tan 60^\circ = \frac{B_v}{B_H\cos 45^\circ}\)",
    r"\(\tan\theta = \frac{B_v}{B_H} = \sqrt{\frac{3}{2}}\)",
    r"\(\theta = \tan^{-1}\sqrt{\frac{3}{2}}\)"))


at(10)

q(14, "Alternating Current",
  p(r"A direct current of 4 A and an alternating current of peak value 4 A flow through resistance of 3 \(\Omega\) and 2 \(\Omega\) respectively. The ratio of heat produced in the two resistances in same interval of time will be :"),
  opts("3:2", "3:1", "3:4", "4:3"),
  ["B"],
  p(r"\(H_1 = i_1^2 R_1 t\)",
    r"\(H_2 = i_{rms}^2 \times R_2 t\)",
    r"\(\frac{H_1}{H_2} = \frac{4^2 \times 3}{\left(\frac{4}{\sqrt{2}}\right)^2 \times 2} = \frac{3}{1}\)"))

q(15, "Electromagnetic Waves",
  p(r"A beam of light travelling along X-axis is described by the electric field \(E_y = 900\sin\omega(t - x/c)\). The ratio of electric force to magnetic force on a charge q moving along Y-axis with a speed of \(3 \times 10^7\ \mathrm{ms^{-1}}\) will be :",
    r"(Given speed of light = \(3 \times 10^8\ \mathrm{ms^{-1}}\))"),
  opts("1:1", "1:10", "10:1", "1:2"),
  ["C"],
  p(r"\(E_0 = cB_0\)",
    r"\(\frac{F_E}{F_m} = \frac{qE_0}{qvB_0} = \frac{c}{v} = \frac{3 \times 10^8}{3 \times 10^7} = 10\)"))


at(11)

q(16, "Ray Optics and Optical Instruments",
  p(r"A microscope was initially placed in air (refractive index 1). It is then immersed in oil (refractive index 2). For a light whose wavelength in air is \(\lambda\), calculate the change of microscope's resolving power due to oil and choose the correct option."),
  opts(r"Resolving power will be \(\frac{1}{4}\) in the oil than it was in the air.",
       "Resolving power will be twice in the oil than it was in the air.",
       "Resolving power will be four times in the oil than it was in the air.",
       r"Resolving power will be \(\frac{1}{2}\) in the oil than it was in the air."),
  ["C"],
  p(r"\(R.P. \propto \frac{\mu}{\lambda}\)",
    r"\(\frac{(R.P.)_{air}}{(R.P.)_{oil}} = \frac{\mu_{air}}{\mu_{oil}} \times \frac{\lambda_{oil}}{\lambda_{air}}\)",
    r"but \(\frac{\lambda_{oil}}{\lambda_{air}} = \frac{\mu_{air}}{\mu_{oil}} = \frac{1}{2}\)",
    r"so \(\frac{(R.P.)_{air}}{(R.P.)_{oil}} = \frac{1}{2} \times \frac{1}{2} = \frac{1}{4} \Rightarrow (R.P.)_{oil} = 4P\)"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"An electron (mass m) with an initial velocity \(\vec{v} = v_0\hat{i}\) (\(v_0 \gt 0\)) is moving in an electric field \(\vec{E} = -E_0\hat{i}\) (\(E_0 \gt 0\)) where \(E_0\) is constant. If at t=0 de Broglie wavelength is \(\lambda_0 = \frac{h}{mv_0}\), then its de Broglie wavelength after time t is given by :"),
  opts(r"\(\lambda_0\)", r"\(\lambda_0\left(1 + \frac{eE_0 t}{mv_0}\right)\)", r"\(\lambda_0 t\)",
       r"\(\frac{\lambda_0}{\left(1 + \frac{eE_0 t}{mv_0}\right)}\)"),
  ["D"],
  p(r"At \(t = 0\) the electron moves along +x with speed \(v_0\) and the force \(eE_0\) on it is also along +x.",
    r"\(\lambda_0 = \frac{h}{mv_0}\)",
    r"At \(t = t\): \(v = v_0 + \frac{eE_0 t}{m}\)",
    r"\(\lambda = \frac{h}{mv} = \frac{h}{mv_0 + eE_0 t} = \frac{\lambda_0 \cdot mv_0}{mv_0 + eE_0 t}\)",
    r"\(\Rightarrow \lambda = \frac{\lambda_0}{1 + \frac{eE_0}{mv_0}t}\)"))


at(12)

q(18, "Nuclei",
  p("What is the half-life period of a radioactive material if its activity drops to 1/16<sup>th</sup> of its initial value in 30 years?"),
  opts("9.5 years", "8.5 years", "7.5 years", "10.5 years"),
  ["C"],
  p(r"\(A = A_0 e^{\frac{-\ln 2}{T_{1/2}}t}\)",
    r"\(\frac{1}{16} = e^{\frac{-\ln 2}{T_{1/2}}t}\)",
    r"\(\ln 16 = \frac{\ln 2}{T_{1/2}}t\)",
    r"\(4 = \frac{1}{T_{1/2}} \times 30\)",
    r"\(T_{1/2} = 7.5\) years"))


at(13)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A logic gate circuit has two inputs A and B and output Y. The voltage waveforms of A, B and Y are shown below.",
    img(19, 13, (225, 172, 625, 415), "three voltage waveforms against time: A is a square wave with three high pulses; B has two high pulses, coinciding with the first and third pulses of A; Y is identical to B, high only when both A and B are high"),
    "The logic gate circuit is:"),
  opts("AND gate", "OR gate", "NOR gate", "NAND gate"),
  ["A"],
  p("Reading the waveforms (A, B, Y): (0, 0, 0), (1, 1, 1), (0, 1, 0), (1, 0, 0).",
    "It is AND GATE"))

q(20, "Electromagnetic Waves",
  p("At a particular station, the TV transmission tower has a height of 100 m. To triple its coverage range, height of the tower should be increased to"),
  opts("200 m", "300 m", "600 m", "900 m"),
  ["D"],
  p(r"\(d = \sqrt{2Rh}\)",
    r"\(d^2 \propto h\)",
    "New height is 900 m"))


at(14)

q(21, "Current Electricity",
  p(r"In a meter bridge experiment, for measuring unknown resistance 'S', the null point is obtained at a distance 30 cm from the left side as shown at point D. If R is 5.6 k\(\Omega\), then the value of unknown resistance 'S' will be ______ \(\Omega\).",
    img(21, 14, (245, 215, 795, 490), "meter bridge circuit: a battery and key in the outer loop, unknown resistance S in the left gap and R in the right gap of the bridge wire scaled 0 to 100, a galvanometer G connected to the jockey at point D, 30 cm from the left end, with the remaining length marked 100 minus l")),
  [],
  {"value": 2400, "tolerance": 0},
  p(r"\(\frac{S}{5.6 \times 10^3} = \frac{30}{70}\)",
    r"\(\Rightarrow S = \frac{3}{7} \times 5.6 \times 10^3\)",
    r"\(S = 2400\ \Omega\)"))

q(22, "Experimental Skills",
  p(r"The one division of main scale of Vernier callipers reads 1mm and 10 divisions of Vernier scale is equal to the 9 divisions on main scale. When the two jaws of the instrument touch each other, the zero of the Vernier lies to the right of zero of the main scale and its fourth division coincides with a main scale division. When a spherical bob is tightly placed between the two jaws, the zero of the Vernier scale lies in between 4.1cm and 4.2cm and 6<sup>th</sup> Vernier division coincides with a main scale division. The diameter of the bob will be ____ \(\times 10^{-2}\) cm."),
  [],
  {"value": 412, "tolerance": 0},
  p(r"Zero error = 0.4 mm = 0.04 cm.",
    r"Observed reading of sphere diameter = 4.1 cm + (6)(0.01 cm) = 4.16 cm",
    r"Actual thickness of sphere = (4.16) &minus; (0.04) = 4.12 cm = \(412 \times 10^{-2}\) cm"))


at(15)

q(23, "Wave Optics",
  p(r"Two beams of light having intensities I and 4I interfere to produce a fringe pattern on a screen. The phase difference between the two beams are \(\pi/2\) and \(\pi/3\) at points A and B respectively. The difference between the resultant intensities at the two points is xI. The value of x will be ___."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(I_A = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\phi\)",
    r"\(I_A = I + 4I + 0 = 5I\)",
    r"\(I_B = I + 4I + 2\sqrt{I \cdot 4I}\cos\frac{\pi}{3} \Rightarrow I_B = 5I + 4I \times \frac{1}{2} = 5I + 2I = 7I\)",
    r"So, \(I_B - I_A = 2I\)"))

q(24, "Alternating Current",
  p(r"To light, a 50 W, 100 V lamp is connected, in series with a capacitor of capacitance \(\frac{50}{\pi\sqrt{x}}\ \mu F\), with 200V, 50Hz AC source. The value of x will be ___."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"The lamp of resistance R is in series with the capacitor (reactance \(X_C\)) and the 200 V source.",
    r"\(P = \frac{V^2}{R}\)",
    r"\(R = \frac{100 \times 100}{50} = 200\ \Omega\)",
    r"\(P = V \cdot i\)",
    r"\(50 = 100 \times i \Rightarrow i = \frac{1}{2}\)",
    r"\(i = \frac{V}{\sqrt{R^2 + X_C^2}}\)",
    r"\(\frac{1}{2} = \frac{200}{\sqrt{(200)^2 + X_C^2}}\)",
    r"\(X_C = 200\sqrt{3}\)",
    r"\(\frac{1}{C\omega} = 200\sqrt{3}\)",
    r"\(C = \frac{1}{200\sqrt{3} \times 100\pi}\)",
    r"\(C = \frac{50}{\pi\sqrt{3}}\ \mu F\)"))


at(16)

q(25, "Current Electricity",
  p(r"A 1 m long copper wire carries a current of 1 A. If the cross section of the wire is 2.0 mm<sup>2</sup> and the resistivity of copper is \(1.7 \times 10^{-8}\ \Omega\mathrm{m}\), the force experienced by moving electron in the wire is ____ \(\times 10^{-23}\) N.",
    r"(charge on electron = \(1.6 \times 10^{-19}\) C)"),
  [],
  {"value": 136, "tolerance": 0},
  p(r"\(F = \frac{eV}{\ell}\)",
    r"\(= e\frac{IR}{\ell} = e\frac{I}{\ell}\frac{\rho\ell}{A}\)",
    r"\(F = \frac{eI\rho}{A} = \frac{1.6 \times 10^{-19} \times 1 \times 1.7 \times 10^{-8}}{2 \times 10^{-6}} = \frac{1.6 \times 1.7}{2} \times 10^{-21}\) N",
    r"\(= 1.36 \times 10^{-21}\) N \(= 136 \times 10^{-23}\) N"))

q(26, "Electric Charges and Fields",
  p(r"A long cylindrical volume contains a uniformly distributed charge of density \(\rho\ \mathrm{Cm^{-3}}\). The electric field inside the cylindrical volume at a distance \(x = \frac{2\varepsilon_0}{\rho}\) m from its axis is ____ \(\mathrm{Vm^{-1}}\).",
    img(26, 16, (240, 950, 410, 1215), "a long vertical cylinder of length L with its axis drawn as a dashed vertical line, and a point at distance x from the axis")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(E = \frac{\rho x}{2\varepsilon_0} = \frac{\rho}{2\varepsilon_0} \times \frac{2\varepsilon_0}{\rho} = 1\)"))


at(17)

q(27, "Oscillations",
  p(r"A mass 0.9 kg, attached to a horizontal spring, executes SHM with an amplitude \(A_1\). When this mass passes through its mean position, then a smaller mass of 124 g is placed over it and both masses move together with amplitude \(A_2\). If the ratio \(\frac{A_1}{A_2}\) is \(\frac{\alpha}{\alpha - 1}\), then the value of \(\alpha\) will be ____."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(m_1 A_1\omega_1 = (m_1 + m_2)A_2\omega_2\)",
    r"\(m_1 A_1\sqrt{\frac{k}{m_1}} = (m_1 + m_2)A_2\sqrt{\frac{k}{m_1 + m_2}}\)",
    r"\(A_1 \times \sqrt{m_1} = A_2 \times \sqrt{m_1 + m_2}\)",
    r"\(\frac{A_1}{A_2} = \sqrt{\frac{m_1 + m_2}{m_1}} = \sqrt{\frac{900 + 124}{900}} = \frac{16}{15}\)",
    r"\(\frac{\alpha}{\alpha - 1} = \frac{16}{15}\)",
    r"\(\alpha = 16\)"))

q(28, "Mechanical Properties of Solids",
  p(r"A square aluminum (shear modulus is \(25 \times 10^9\ \mathrm{Nm^{-2}}\)) slab of side 60 cm and thickness 15 cm is subjected to a shearing force (on its narrow face) of \(18.0 \times 10^4\) N. The lower edge is riveted to the floor. The displacement of the upper edge is ____ \(\mu\)m."),
  [],
  {"value": 48, "tolerance": 0},
  p(img(28, 17, (250, 1005, 425, 1178), "a square slab of side h whose top edge is displaced sideways by a distance x, the shear angle theta marked at the lower corner, and the length l marked along the side"),
    r"\(\eta = \frac{F/A}{x/\ell} \Rightarrow x = \frac{F\ell}{A\eta} \Rightarrow x = \frac{18 \times 10^4 \times 60 \times 10^{-2}}{25 \times 10^9 \times 60 \times 15 \times 10^{-4}} = 48 \times 10^{-6}\) m \(= 48\ \mu\)m"))


at(18)

q(29, "System of Particles and Rotational Motion",
  p(r"A pulley of radius 1.5 m is rotated about its axis by a force \(F = (12t - 3t^2)\) N applied tangentially (while t is measured in seconds). If moment of inertia of the pulley about its axis of rotation is 4.5 kg m<sup>2</sup>, the number of rotations made by the pulley before its direction of motion is reversed, will be \(\frac{K}{\pi}\). The value of K is____."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\tau = F \cdot R\)",
    r"\(I\alpha = (12t - 3t^2) \times 1.5\)",
    r"\(4.5\frac{d\omega}{dt} = 18t - 4.5t^2\)",
    r"\(\frac{d\omega}{dt} = 4t - t^2\)",
    r"\(\int_0^{\omega} d\omega = \int_0^t (4t - t^2)dt\)",
    r"\(\omega = 2t^2 - \frac{t^3}{3}\)",
    r"\(\omega = 0 \Rightarrow t_0 = 6\)",
    r"\(\theta = \int_0^t \omega\, dt = \int_0^t \left(2t^2 - \frac{t^3}{3}\right)dt = \left[\frac{2t^3}{3} - \frac{t^4}{12}\right]_0^6\)",
    r"\(= \frac{2 \times 216}{3} - \frac{36 \times 36}{12} = 144 - 108\)",
    r"\(\theta = 36\)",
    r"No. of revolution \(= \frac{36}{2\pi} = \frac{18}{\pi}\)",
    r"Ans. 18"))

q(30, "Motion in a Plane",
  p(r"A ball of mass m is thrown vertically upward. Another ball of mass 2 m is thrown at an angle \(\theta\) with the vertical. Both the balls stay in air for the same period of time. The ratio of the heights attained by the two balls respectively is \(\frac{1}{x}\). The value of x is ____."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"For first particle \(H_1 = u^2/2g\)",
    r"For second particle \(H_2 = \frac{v^2\cos^2\theta}{2g}\)",
    r"So, \(H_1/H_2 = \frac{u^2}{v^2\cos^2\theta}\)",
    r"Now, \(T_1 = T_2 \Rightarrow \frac{2u}{g} = \frac{2v\cos\theta}{g}\)",
    r"\(\Rightarrow u = v\cos\theta\)",
    r"\(\Rightarrow u/v = \cos\theta\)",
    r"So, \(H_1/H_2 = 1\)"))

paper.save()
