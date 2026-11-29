"""28 Jul 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-28-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"The dimensions of \(\left(\frac{B^2}{\mu_0}\right)\) will be :",
    r"(if \(\mu_0\) : permeability of free space and B : magnetic field)"),
  opts(r"\([M\,L^2\,T^{-2}]\)", r"\([M\,L\,T^{-2}]\)", r"\([M\,L^{-1}\,T^{-2}]\)", r"\([M\,L^2\,T^{-2}\,A^{-1}]\)"),
  ["C"],
  p(r"We know that energy density i.e. energy per unit volume is \(\frac{B^2}{2\mu_0}\)",
    r"So dimensions of \(\frac{B^2}{\mu_0}\) is same as that of energy density",
    r"[Energy density] \(= \frac{\text{Energy}}{\text{Volume}} = \frac{ML^2T^{-2}}{L^3} = [ML^{-1}T^{-2}]\)"))

q(2, "Motion in a Plane",
  p(r"A NCC parade is going at a uniform speed of 9 km/h under a mango tree on which a monkey is sitting at a height of 19.6 m. At any particular instant, the monkey drops a mango. A cadet will receive the mango whose distance from the tree at time of drop is :",
    r"(Given \(g = 9.8\) m/s<sup>2</sup>)"),
  opts("5 m", "10 m", "19.8 m", "24.5 m"),
  ["A"],
  p("Time taken by both will be same",
    r"So, \(\sqrt{\frac{2 \times 19.6}{9.8}} = \frac{d}{5/2}\)",
    r"\(\Rightarrow 2 = \frac{2d}{5} \Rightarrow d = 5\) m"))

at(3)

q(3, "Laws of Motion",
  p(r"In two different experiments, an object of mass 5 kg moving with a speed of 25 ms<sup>&minus;1</sup> hits two different walls and comes to rest within (i) 3 second, (ii) 5 seconds, respectively. Choose the <b>correct</b> option out of the following :"),
  opts("Impulse and average force acting on the object will be same for both the cases.",
       "Impulse will be same for both the cases but the average force will be different.",
       "Average force will be same for both the cases but the impulse will be different.",
       "Average force and impulse will be different for both the cases."),
  ["B"],
  p(r"Impulse exerted in both the cases will be \(= P_f - P_i = 0 - (5)(25) = -125\) kg m/sec but average force will be different",
    r"\(\langle F_1 \rangle = \frac{\Delta P}{\Delta t} = \frac{-125}{3}\) N",
    r"\(\langle F_2 \rangle = \frac{\Delta P}{\Delta t} = \frac{-125}{5}\) N"))

q(4, "Laws of Motion",
  p(r"A balloon has mass of 10 g in air. The air escapes from the balloon at a uniform rate with velocity 4.5 cm/s. If the balloon shrinks in 5 s completely. Then, the average force acting on that balloon will be (in dyne)."),
  opts("3", "9", "12", "18"),
  ["B"],
  p(r"\(\langle F \rangle = \frac{\Delta P}{\Delta t} = \frac{10 \times 4.5}{5} = 9\) dyne"))

at(4)

q(5, "Gravitation",
  p(r"If the radius of earth shrinks by 2% while its mass remains same. The acceleration due to gravity on the earth's surface will approximately :"),
  opts("decrease by 2%", "decrease by 4%", "increase by 2%", "increase by 4%"),
  ["D"],
  p(r"\(g = \frac{GM}{R^2}\)",
    r"\(g = GM \cdot R^{-2} \Rightarrow \frac{\Delta g}{g} \times 100 = -2 \times \frac{\Delta R}{R} \times 100\)",
    r"\(= -2 \times (-2) \Rightarrow \frac{\Delta g}{g} \times 100 = 4\%\)"))

q(6, "Mechanical Properties of Solids",
  p(r"The force required to stretch a wire of cross-section 1 cm<sup>2</sup> to double its length will be :",
    r"(Given Yong's modulus of the wire \(= 2 \times 10^{11}\) N/m<sup>2</sup>)"),
  opts(r"\(1 \times 10^7\) N", r"\(1.5 \times 10^7\) N", r"\(2 \times 10^7\) N", r"\(2.5 \times 10^7\) N"),
  ["C"],
  p(r"\(\left(\frac{F}{A}\right) = y\left(\frac{\Delta \ell}{\ell}\right) \Rightarrow F = yA\,\frac{\Delta \ell}{\ell}\)",
    r"\(F = 2 \times 10^{11} \times 1 \times (10^{-4})(1) = 2 \times 10^7\) N"))

at(5)

q(7, "Thermodynamics",
  p(r"A Carnot engine has efficiency of 50%. If the temperature of sink is reduced by 40&deg;C, its efficiency increases by 30%. The temperature of the source will be :"),
  opts("166.7 K", "255.1 K", "266.7 K", "367.7 K"),
  ["C"],
  p(r"\(\eta = 1 - \frac{T_L}{T_M}\)",
    r"\(0.5 = 1 - \frac{T_L}{T_M} \Rightarrow \frac{T_L}{T_M} = 0.5\)",
    r"\(\eta_2 = 30\%\) more than \(50\% = \frac{30}{100} \times 50 = 0.15\) more",
    r"\(\eta_2 = 50 + 15 = 65\% = 0.65\)",
    r"\(0.65 = 1 - \frac{T_L - 40}{T_M}\) Solving we get \(T_M = \frac{8000}{3} = 266.7\) K"))

q(8, "Kinetic Theory",
  p("Given below are two statements :",
    r"<b>Statement I :</b> The average momentum of a molecule in a sample of an ideal gas depends on temperature.",
    r"<b>Statement II :</b> The rms speed of oxygen molecules in a gas is \(v\). If the temperature is doubled and the oxygen molecules dissociate into oxygen atoms, the rms speed will become \(2v\).",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below :"),
  opts("Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false",
       "Statement I is false but Statement II is true"),
  ["D"],
  p(r"<b>Statement I :</b> Average momentum vector \(= 0\)",
    r"<b>Statement II :</b> \(C_{rms} = \sqrt{\frac{3RT}{M_0}} \propto \sqrt{\frac{T}{M_0}}\)",
    r"\(T \rightarrow 2,\ M_0 \rightarrow \frac{1}{2} \Rightarrow C_{rms} \propto \sqrt{\frac{2}{1/2}} = 2\) times"))

at(6)

q(9, "Waves",
  p(r"In the wave equation",
    r"\[y = 0.5 \sin \frac{2\pi}{\lambda}(400\,t - x)\ \text{m}\]",
    "the velocity of the wave will be :"),
  opts("200 m/s", r"\(200\sqrt{2}\) m/s", "400 m/s", r"\(400\sqrt{2}\) m/s"),
  ["C"],
  p(r"\(y(x, t) = 0.5 \sin \frac{2\pi}{\lambda}(vt - x) \Rightarrow v = 400\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors, each having capacitance 40 \(\mu\)F are connected in series. The space between one of the capacitors is filled with dielectric material of dielectric constant K such that the equivalence capacitance of the system became 24 \(\mu\)F. The value of K will be :"),
  opts("1.5", "2.5", "1.2", "3"),
  ["A"],
  p(r"\(\frac{1}{C_{eq}} = \frac{1}{C_1} + \frac{1}{C_2}\)",
    r"\(\frac{1}{24} = \frac{1}{40K} + \frac{1}{40} \Rightarrow K = \frac{3}{2}\)"))

at(7)

q(11, "Current Electricity",
  p(r"A wire of resistance \(R_1\) is drawn out so that its length is increased by twice of its original length. The ratio of new resistance to original resistance is :"),
  opts("9 : 1", "1 : 9", "4 : 1", "3 : 1"),
  ["A"],
  p(r"\(\ell_f = \ell + 2\ell = 3\ell\)",
    r"\(A_f = \frac{A}{3}\)",
    r"\(R = \frac{\rho \ell}{A} \propto \frac{3}{1/3} = 9\) times \(\Rightarrow \frac{R_F}{R_i} = \frac{9}{1}\)"))

q(12, "Moving Charges and Magnetism",
  p(r"The current sensitivity of a galvanometer can be increased by :",
    "(A) decreasing the number of turns",
    "(B) increasing the magnetic field",
    "(C) decreasing the area of the coil",
    "(D) decreasing the torsional constant of the spring",
    r"Choose the <b>most appropriate</b> answer from the options given below :"),
  opts("(B) and (C) only", "(C) and (D) only", "(A) and (C) only", "(B) and (D) only"),
  ["D"],
  p(r"\((NBA)\,i = C\theta\)",
    r"current sensitivity \(= \frac{\theta}{i} = \frac{NBA}{C}\)"))

at(8)

q(13, "Moving Charges and Magnetism",
  p(r"As shown in the figure, a metallic rod of linear density 0.45 kg m<sup>&minus;1</sup> is lying horizontally on a smooth inclined plane which makes an angle of 45&deg; with the horizontal. The minimum current flowing in the rod required to keep it stationary, when 0.15 T magnetic field is acting on it in the vertical upward direction, will be :",
    r"{Use \(g = 10\) m/s<sup>2</sup>}",
    img(13, 8, (205, 250, 410, 385), "a metallic rod lying horizontally across a smooth inclined plane at 45 degrees to the horizontal, with the magnetic field B vertically upward and the current I along the rod")),
  opts("30 A", "15 A", "10 A", "3 A"),
  ["A"],
  p(r"For equal",
    r"\(i\ell B\cos\theta = mg\sin\theta\)",
    r"\(i\ell B\cos\theta = (\lambda\ell)g\sin\theta\)",
    r"\(i = \frac{\lambda g}{B}\tan\theta = \frac{\lambda g}{B}\tan 45^\circ\)",
    img(13, 8, (205, 795, 560, 1000), "force diagram on the rod on the incline at angle theta: i l B cos theta up the slope, mg sin theta down the slope, the magnetic force Fm = i l B horizontal, and mg vertically down")))

at(9)

q(14, "Alternating Current",
  p(r"The equation of current in a purely inductive circuit is \(5\sin(49\pi t - 30^\circ)\). If the inductance is 30 mH then the equation for the voltage across the inductor, will be :",
    r"{Let \(\pi = \frac{22}{7}\)}"),
  opts(r"\(1.47\sin(49\pi t - 30^\circ)\)", r"\(1.47\sin(49\pi t + 60^\circ)\)",
       r"\(23.1\sin(49\pi t - 30^\circ)\)", r"\(23.1\sin(49\pi t + 60^\circ)\)"),
  ["D"],
  p(r"\(X_L = L\omega = (3 \times 10^{-2})(49\pi)\)",
    r"\(V_L = (i_0)(L\omega) = (5)\left(3 \times 10^{-2} \times 49 \times \frac{22}{7}\right) = 23.1\) A",
    r"\(V_L(t) = 23.1\sin(49\pi t - 30^\circ + 90^\circ)\)",
    r"(the voltage leads the current by \(90^\circ\))"))

q(15, "Electromagnetic Waves",
  p(r"As shown in the figure, after passing through the medium 1. The speed of light \(v_2\) in medium 2 will be :",
    r"(Given \(c = 3 \times 10^8\) ms<sup>&minus;1</sup>)",
    img(15, 9, (195, 862, 475, 990), "light travelling from air through medium 1 (relative permeability 1, relative permittivity 4, speed v1) into medium 2 (relative permeability 1, relative permittivity 9, speed v2)")),
  opts(r"\(1.0 \times 10^8\) ms<sup>&minus;1</sup>", r"\(0.5 \times 10^8\) ms<sup>&minus;1</sup>",
       r"\(1.5 \times 10^8\) ms<sup>&minus;1</sup>", r"\(3.0 \times 10^8\) ms<sup>&minus;1</sup>"),
  ["A"],
  p(r"\(n = \sqrt{\mu_r \varepsilon_r} = \sqrt{1 \times 9} = 3\)",
    r"\(C' = \frac{C_0}{n} = \frac{3 \times 10^8}{3} = 1 \times 10^8\) m/sec."))

at(10)

q(16, "Ray Optics and Optical Instruments",
  p(r"In normal adjustment, for a refracting telescope, the distance between objective and eye piece is 30 cm. The focal length of the objective, when the angular magnification of the telescope is 2, will be :"),
  opts("20 cm", "30 cm", "10 cm", "15 cm"),
  ["A"],
  p(r"\(L = f_0 + f_e = 30\) cm, &nbsp; \(\text{M.P.} = \frac{f_0}{f_e} = 2\)",
    r"\(f_e = 10\) cm, \(f_0 = 20\) cm"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"The equation \(\lambda = \frac{1.227}{x}\) nm can be used to find the de-Brogli wavelength of an electron. In this equation \(x\) stands for :",
    "Where",
    "m = mass of electron",
    "P = momentum of electron",
    "K = Kinetic energy of electron",
    "V = Accelerating potential in volts for electron"),
  opts(r"\(\sqrt{mK}\)", r"\(\sqrt{P}\)", r"\(\sqrt{K}\)", r"\(\sqrt{V}\)"),
  ["D"],
  p(r"\((\lambda_e)_{db} = \frac{1.227\ \text{nm}}{\sqrt{v}}\)",
    "where v = the potential difference at which the electron is accelerated."))

at(11)

q(18, "Nuclei",
  p(r"The half life period of a radioactive substance is 60 days. The time taken for \(\frac{7}{8}\)th of its original mass to disintegrate will be :"),
  opts("120 days", "130 days", "180 days", "20 days"),
  ["C"],
  p(r"\(N = N_0\left(\frac{1}{2}\right)^n\)",
    r"\(\frac{1}{8} = \left(\frac{1}{2}\right)^n\)",
    r"\(n = 3\)",
    r"\(t = n \cdot T_{1/2} = 3 \times 60\)",
    r"\(t = 180\) days"))

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the solar cell characteristics from the following options :"),
  opts(img(19, 11, (235, 765, 410, 945), "graph of I against V: current is nearly zero for small V and rises steeply for larger V in the first quadrant"),
       img(19, 11, (568, 760, 745, 945), "graph of I against V with both axes crossing: a curve in the fourth quadrant, starting on the negative current axis and rising to meet the positive V axis"),
       img(19, 11, (235, 965, 385, 1095), "graph of I against V: a straight line through the origin rising to the right"),
       img(19, 11, (578, 945, 755, 1100), "graph of I against V with both axes crossing: current rises steeply for positive V and is almost flat and slightly negative for negative V, dropping sharply at large negative V")),
  ["B"],
  p(r"\(\Delta V = \varepsilon - ir\)"))

at(12)

q(20, "Electromagnetic Waves",
  p(r"In the case of amplitude modulation to avoid distortion the modulation index (\(\mu\)) should be :"),
  opts(r"\(\mu \le 1\)", r"\(\mu \ge 1\)", r"\(\mu = 2\)", r"\(\mu = 0\)"),
  ["A"],
  p(r"To prevent distortion, \(\mu \le 1\)"))

q(21, "Motion in a Plane",
  p(r"If the projection of \(2\hat{i} + 4\hat{j} - 2\hat{k}\) on \(\hat{i} + 2\hat{j} + \alpha\hat{k}\) is zero. Then, the value of \(\alpha\) will be __________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\vec{A} \cdot \vec{B} = (2)(1) + (4)(2) + (-2)(\alpha) = 0 \Rightarrow \alpha = 5\)"))

q(22, "Nuclei",
  p(r"A freshly prepared radioactive source of half life 2 hours 30 minutes emits radiation which is 64 times the permissible safe level. The minimum time, after which it would be possible to work safely with source, will be __________ hours."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(R_f = R_i\left(\frac{1}{64}\right) = R_i\left(\frac{1}{2}\right)^6\)",
    "1 half life period = 2.5 hr",
    r"6 half life period = \(2.5 \times 6 = 15\) hr"))

q(23, "Wave Optics",
  p(r"In a Young's double slit experiment, a laser light of 560 nm produces an interference pattern with consecutive bright fringes' separation of 7.2 mm. Now another light is used to produce an interference pattern with consecutive bright fringes' separation of 8.1 mm. The wavelength of second light is __________ nm."),
  [],
  {"value": 630, "tolerance": 0},
  p(r"\(\beta = \frac{\lambda D}{d} \Rightarrow \beta \propto \lambda\)",
    r"\(\frac{\beta_2}{\beta_1} = \frac{\lambda_2}{\lambda_1} \Rightarrow \frac{8.1}{7.2} = \frac{\lambda_2}{560} \Rightarrow \lambda_2 = 630\) nm"))

at(13)

q(24, "Alternating Current",
  p(r"The frequencies at which the current amplitude in an LCR series circuit becomes \(\frac{1}{\sqrt{2}}\) times its maximum value, are 212 rad s<sup>&minus;1</sup> and 232 rad s<sup>&minus;1</sup>. The value of resistance in the circuit is \(R = 5\ \Omega\). The self inductance in the circuit is __________ mH."),
  [],
  {"value": 250, "tolerance": 0},
  p(r"\(\omega_2 - \omega_1 = \Delta\omega = \frac{R}{L} \Rightarrow 20 = \frac{5}{L} \Rightarrow L = 250\) mH"))

q(25, "Current Electricity",
  p(r"As shown in the figure, a potentiometer wire of resistance 20 \(\Omega\) and length 300 cm is connected with resistance box (R.B.) and a standard cell of emf 4 V. For a resistance 'R' of resistance box introduced into the circuit, the null point for a cell of 20 mV is found to be 60 cm. The value of 'R' is __________ \(\Omega\).",
    img(25, 13, (205, 475, 470, 675), "a potentiometer circuit: a 4 V cell in series with a resistance box R across the wire AB, and a 20 mV cell with a galvanometer G connected between A and the sliding contact")),
  [],
  {"value": 780, "tolerance": 0},
  p("Total potential drop across the potentio-meter wire",
    r"\(\frac{20\ \text{mV}}{60} \times 300 = 100\) mV = 0.1 volt",
    r"\(i = \frac{4}{20 + R} \Rightarrow\) Potential drop across the potentiometer wire \(= \frac{4}{20 + R} \times 20 = 0.1 \Rightarrow R = 780\ \Omega\)"))

q(26, "Electric Charges and Fields",
  p(r"Two electric dipoles of dipole moments \(1.2 \times 10^{-30}\) Cm and \(2.4 \times 10^{-30}\) Cm are placed in two different uniform electric fields of strengths \(5 \times 10^4\) NC<sup>&minus;1</sup> and \(15 \times 10^4\) NC<sup>&minus;1</sup> respectively. The ratio of maximum torque experienced by the electric dipoles will be \(\frac{1}{x}\). The value of \(x\) is __________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\tau_{max} = PE\)",
    r"So \(\frac{\tau_{m_1}}{\tau_{m_2}} = \frac{P_1}{P_2}\cdot\frac{E_1}{E_2} = \frac{1}{2} \times \frac{1}{3} = \frac{1}{6}\)"))

at(14)

q(27, "Waves",
  p(r"The frequency of echo will be __________ Hz if the train blowing a whistle of frequency 320 Hz is moving with a velocity of 36 km/h towards a hill from which an echo is heard by the train driver. Velocity of sound in air is 330 m/s."),
  [],
  {"value": 340, "tolerance": 0},
  p(r"\(f_{eco} = f_0\left(\frac{v + u}{v - u}\right) = 320\left(\frac{330 + 10}{330 - 10}\right) = 340\)"))

q(28, "Mechanical Properties of Fluids",
  p(r"The diameter of an air bubble which was initially 2 mm, rises steadily through a solution of density 1750 kg m<sup>&minus;3</sup> at the rate of 0.35 cms<sup>&minus;1</sup>. The coefficient of viscosity of the solution is __________ poise (in nearest integer). (the density of air is negligible)."),
  [],
  {"value": 11, "tolerance": 0},
  p("For steady state:&minus;",
    r"\(6\pi\eta r v = (\rho - \sigma)\left(\frac{4}{3}\pi r^3\right)g\), here \(\rho \rightarrow 0\)",
    r"\(|v_t| = \frac{2}{9}\frac{\sigma r^2 g}{\eta}\)",
    r"\(0.35 = \frac{2}{9}\,\frac{1750 \times 10^{-3} \times (0.1)^2 \times 1000}{\eta} \Rightarrow \eta = \frac{100}{9} \approx 11\)"))

q(29, "Work, Energy and Power",
  p(r"A block of mass 'm' (as shown in figure) moving with kinetic energy E compresses a spring through a distance 25 cm when, its speed is halved. The value of spring constant of used spring will be nE Nm<sup>&minus;1</sup> for n = __________.",
    img(29, 14, (200, 840, 455, 970), "a block of mass m with kinetic energy E moving to the right along a smooth surface towards a spring fixed to a wall")),
  [],
  {"value": 24, "tolerance": 0},
  p(r"Final kinetic energy of the block is \(\frac{E}{4}\) so according to conservation of mechanical energy loss in kinetic energy of block = gain in potential energy of spring.",
    r"\(\Rightarrow E - \frac{E}{4} = \frac{1}{2}K(0.25)^2 \Rightarrow k = 24E\)"))

at(15)

q(30, "System of Particles and Rotational Motion",
  p(r"Four identical discs each of mass 'M' and diameter 'a' are arranged in a small plane as shown in figure. If the moment of inertia of the system about OO' is \(\frac{x}{4}Ma^2\). Then, the value of \(x\) will be __________.",
    img(30, 15, (235, 255, 475, 650), "four identical discs touching each other: one on top, one at the bottom and one on each side, with the vertical axis OO' passing through the centres of the top and bottom discs and touching the two side discs")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(30, 15, (205, 735, 415, 1075), "the same four discs with the axis OO' through the centres of the top and bottom discs"),
    r"\(I_1 = \frac{MR^2}{4} = \frac{m(a/2)^2}{4} = \frac{ma^2}{16}\)",
    r"\(I_2 = \frac{MR^2}{4} + MR^2 = \frac{5}{4}m\left(\frac{a}{2}\right)^2,\quad I_2 = \frac{5}{16}ma^2\)",
    r"\(I_{total} = \frac{ma^2}{16} \times 2 + \frac{5}{16}ma^2 \times 2 = \frac{6}{8}ma^2 = \frac{3ma^2}{4}\)"))

paper.save()
