"""9 Apr 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-09-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Laws of Motion",
  p("A nucleus at rest disintegrates into two smaller nuclei with their masses in the ratio of 2:1. After disintegration they will move :"),
  opts("In opposite directions with speed in the ratio of 1:2 respectively",
       "In opposite directions with speed in the ratio of 2:1 respectively",
       "In the same direction with same speed.",
       "In opposite directions with the same speed."),
  ["A"],
  p("By conservation of momentum",
    r"\(p_i = p_f\)",
    r"\(0 = m_1 u_1 + m_2 u_2\)",
    r"\(\frac{u_1}{u_2} = -\left[\frac{1}{2}\right]\) as \(\frac{m_1}{m_2} = \frac{2}{1}\)",
    "move in opposite direction with speed ratio 1 : 2"))

q(2, "Ray Optics and Optical Instruments",
  p(r"The following figure represents two biconvex lenses \(L_1\) and \(L_2\) having focal length 10 cm and 15 cm respectively. The distance between \(L_1\) &amp; \(L_2\) is :",
    img(2, 1, (485, 870, 745, 1040), "a ray parallel to the axis passes through lens L1, crosses the axis, and then emerges from lens L2 parallel to the axis")),
  opts("10 cm", "15 cm", "25 cm", "35 cm"),
  ["C"],
  p(img(2, 1, (195, 1120, 480, 1295), "ray diagram: a parallel ray refracts through L1 towards its focus, which is also the focus of L2, and leaves L2 parallel; the distances f1 and f2 are marked"),
    r"\(D = f_1 + f_2 = 25\) cm",
    "Paraxial parallel rays pass through focus and ray from focus of convex lens will become parallel"))

at(2)

q(3, "Kinetic Theory",
  p(r"The temperature of a gas is \(-78^\circ\)C and the average translational kinetic energy of its molecules is K. The temperature at which the average translational kinetic energy of the molecules of the same gas becomes 2K is:"),
  opts(r"\(-39^\circ\)C", r"\(117^\circ\)C", r"\(127^\circ\)C", r"\(-78^\circ\)C"),
  ["B"],
  p(r"\(K.E = \frac{nf_1RT}{2}\)",
    r"\(T_i = -78^\circ\mathrm{C} \rightarrow 273 + [-78^\circ\mathrm{C}] = 195\) K",
    r"\(K.E \propto T\)",
    "To double the K.E energy temp also become double",
    r"\(T_f = 390\) K",
    r"\(T_f = 117^\circ\)C"))

q(4, "Atoms",
  p("A hydrogen atom in ground state is given an energy of 10.2 eV. How many spectral lines will be emitted due to transition of electrons ?"),
  opts("6", "3", "10", "1"),
  ["D"],
  p("Hydrogen will be in first excited state therefore it will emit one spectral line corresponding to transition b/w energy level 2 to 1"))

q(5, "Electromagnetic Waves",
  p(r"The magnetic field in a plane electromagnetic wave is \(B_y = (3.5 \times 10^{-7})\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\)T. The corresponding electric field will be"),
  opts(r"\(E_y = 1.17\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\ \mathrm{Vm^{-1}}\)",
       r"\(E_z = 105\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\ \mathrm{Vm^{-1}}\)",
       r"\(E_z = 1.17\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\ \mathrm{Vm^{-1}}\)",
       r"\(E_y = 10.5\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\ \mathrm{Vm^{-1}}\)"),
  ["A", "B", "C", "D"],
  p(r"\(v = \frac{\omega}{k} = \frac{0.5 \times 10^{11}}{1.5 \times 10^3} = \frac{1}{3} \times 10^8\)",
    r"\(\frac{E_0}{B_0} = \frac{1}{3} \times 10^8\)",
    r"\(E_0 = \frac{1}{3} \times 10^8 \times 3.5 \times 10^{-7}\)",
    r"\(E_0 = 11.66\) V/m",
    r"\(E_z = 11.66\sin(1.5 \times 10^3 x + 0.5 \times 10^{11} t)\ \mathrm{Vm^{-1}}\)",
    "None of the options are correct."),
  status="BONUS",
  key="Career Point: answer [None] (no option is correct)",
  note="Bonus: E0 = (1/3 × 10^8) × 3.5 × 10^-7 = 11.66 V/m along z; none of the options (1.17 along y, 105 along z, 1.17 along z, 10.5 along y) matches.")

q(6, "Electromagnetic Induction",
  p("A square loop of side 15 cm being moved towards right at a constant speed of 2 cm/s as shown in figure. The front edge enters the 50 cm wide magnetic field at t = 0. The value of induced emf in the loop at t = 10 s will be :",
    img(6, 2, (460, 1190, 760, 1360), "square loop of side 15 cm moving right at 2 cm/s towards a region of width 50 cm with magnetic field B = 1.0 T pointing into the page")),
  opts("0.3 mV", "4.5 mV", "zero", "3 mV"),
  ["C"],
  p("At t = 10 sec complete loop is in magnetic field therefore no change in flux",
    img(6, 3, (180, 160, 430, 265), "square loop wholly inside the field; the emfs B l v in the two vertical sides are equal and opposite"),
    r"\(e = \frac{d\phi}{dt} = 0\)",
    "e = 0 for complete loop"))

at(3)

q(7, "Motion in a Straight Line",
  p(r"Two cars are travelling towards each other at speed of 20 \(\mathrm{ms^{-1}}\) each. When the cars are 300 m apart, both the drivers apply brakes and the cars retard at the rate of 2 \(\mathrm{ms^{-2}}\). The distance between them when they come to rest is :"),
  opts("200 m", "50 m", "100 m", "25 m"),
  ["C"],
  p(img(7, 3, (195, 520, 465, 585), "cars A and B 300 m apart moving towards each other, each at 20 m/s"),
    r"\(|\vec{u}_{BA}| = 40\) m/s",
    r"\(|\vec{a}_{BA}| = 4\) m/s\(^2\)",
    r"Apply \((v^2 = u^2 + 2as)_{relative}\)",
    r"\(0 = (40)^2 + 2(-4)(S)\)",
    "S = 200 m",
    "Remaining distance = 300 – 200 = 100 m"))

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The I-V characteristics of an electronic device shown in the figure. The device is :",
    img(8, 3, (480, 835, 750, 1050), "I-V graph: a very small current for positive voltage, and for a negative voltage a sharp rise of the reverse current (breakdown) at a particular value; current axis marked 5 microamperes in the negative direction")),
  opts("a solar cell", "a transistor which can be used as an amplifier",
       "a zener diode which can be used as voltage regulator", "a diode which can be used as a rectifier"),
  ["C"],
  p("Theory",
    "Zener diode used as voltage regulator"))

q(9, "Mechanical Properties of Fluids",
  p("The excess pressure inside a soap bubble is thrice the excess pressure inside a second soap bubble. The ratio between the volume of the first and the second bubble is :"),
  opts("1 : 9", "1 : 3", "1 : 81", "1 : 27"),
  ["D"],
  p(img(9, 4, (185, 110, 600, 255), "two soap bubbles P1 of radius r1 and P2 of radius r2"),
    r"\(P_1 - P_0 = \frac{4T}{r_1}\)  \(P_2 - P_0 = \frac{4T}{r_2}\)",
    r"\(P_1 - P_0 = 3(P_2 - P_0)\)",
    r"\(\frac{4T}{r_1} = 3\frac{4T}{r_2}\)",
    r"\(r_2 = 3r_1\)",
    r"\(\frac{V_1}{V_2} = \frac{\frac{4}{3}\pi r_1^3}{\frac{4}{3}\pi r_2^3} = \frac{1}{27}\)"))

at(4)

q(10, "Units and Measurement",
  p(r"The de-Broglie wavelength associated with a particle of mass m and energy E is \(h/\sqrt{2mE}\). The dimensional formula for Planck's constant is :"),
  opts(r"\([ML^{-1}T^{-2}]\)", r"\([ML^2T^{-1}]\)", r"\([MLT^{-2}]\)", r"\([M^2L^2T^{-2}]\)"),
  ["B"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mE}}\) or \(E = h\nu\)",
    r"\([ML^2T^{-1}] = h[T^{-1}]\)",
    r"\(h = [ML^2T^{-1}]\)"))

q(11, "Gravitation",
  p(r"A satellite of \(10^3\) kg mass is revolving in circular orbit of radius 2R. If \(\frac{10^4 R}{6}\) J energy is supplied to the satellite, it would revolve in a new circular orbit of radius : (use g = 10 m/s<sup>2</sup>, R = radius of earth)"),
  opts("2.5 R", "3 R", "4 R", "6 R"),
  ["D"],
  p(img(11, 4, (190, 990, 390, 1165), "satellite of mass m in a circular orbit of radius 2R around the earth of mass M and radius R"),
    r"Total energy \(= \frac{-GMm}{2(2R)}\)",
    r"if energy \(= \frac{10^4 R}{6}\) is added then",
    r"\(\frac{-GMm}{4R} + \frac{10^4 R}{6} = \frac{-GMm}{2r}\)",
    r"where r is new radius of revolving and \(g = \frac{GM}{R^2}\)",
    r"\(-\frac{mgR}{4} + \frac{10^4 R}{6} = -\frac{mgR^2}{2r}\) \((m = 10^3\) kg)",
    r"\(-\frac{10^3 \times 10 \times R}{4} + \frac{10^4 R}{6} = -\frac{10^3 \times 10 \times R^2}{2r}\)",
    r"\(-\frac{1}{4} + \frac{1}{6} = -\frac{R}{2r}\)",
    "r = 6R"))

at(5)

q(12, "Current Electricity",
  p("The effective resistance between A and B, if resistance of each resistor is R, will be",
    img(12, 5, (415, 355, 805, 535), "a bridge network between A and B: a resistor R in series at each end, and between them a diamond of four resistors R with two further resistors R across its horizontal and vertical diagonals (middle cross)")),
  opts(r"\(\frac{2}{3}R\)", r"\(\frac{8R}{3}\)", r"\(\frac{5R}{3}\)", r"\(\frac{4R}{3}\)"),
  ["B"],
  p("From symmetry we can remove two middle resistance.",
    "New circuit is",
    img(12, 5, (185, 675, 620, 865), "circuit after removing the two middle resistors: R in series, then a diamond of four resistors R with one resistor R along the horizontal diagonal, then R in series"),
    img(12, 5, (200, 925, 630, 1100), "reduced circuit: R in series at each end with three parallel branches of 2R, 2R and 2R in between"),
    r"\(R + \frac{2R}{3} + R = \frac{8R}{3}\)"))

at(6)

q(13, "Electric Charges and Fields",
  p(r"Five charges +q, +5q, \(-2q\), +3q and \(-4q\) are situated as shown in the figure. The electric flux due to this configuration through the surface S is :",
    img(13, 6, (185, 156, 580, 300), "closed surface S containing the charges +5q, +q and -2q; the charges -4q and +3q lie outside the surface")),
  opts(r"\(\frac{5q}{\epsilon_0}\)", r"\(\frac{4q}{\epsilon_0}\)", r"\(\frac{3q}{\epsilon_0}\)", r"\(\frac{q}{\epsilon_0}\)"),
  ["B"],
  p("As per gauss theorem,",
    r"\(\phi = \frac{q_{in}}{\epsilon_0} = \frac{q + (-2q) + 5q}{\epsilon_0} = \frac{4q}{\epsilon_0}\)"))

q(14, "Moving Charges and Magnetism",
  p(r"A proton and a deutron (q = +e, m = 2.0u) having same kinetic energies enter a region of uniform magnetic field \(\vec{B}\), moving perpendicular to \(\vec{B}\). The ratio of the radius \(r_d\) of deutron path to the radius \(r_p\) of the proton path is :"),
  opts("1 : 1", r"\(1 : \sqrt{2}\)", r"\(\sqrt{2} : 1\)", "1: 2"),
  ["C"],
  p("In uniform magnetic field,",
    r"\(R = \frac{mv}{qB} = \frac{\sqrt{2m(K.E.)}}{qB}\)",
    "Since same K.E",
    r"\(R \propto \frac{\sqrt{m}}{q}\)",
    r"\(\therefore \frac{R_{deutron}}{R_{proton}} = \sqrt{\frac{m_d}{m_p}} \times \frac{q_p}{q_d}\)",
    r"\(= \sqrt{2} \times 1\)",
    r"\(\therefore r_d : r_p = \sqrt{2} : 1\)"))

q(15, "Dual Nature of Radiation and Matter",
  p("UV light of 4.13 eV is incident on a photosensitive metal surface having work function 3.13 eV. The maximum kinetic energy of ejected photoelectrons will be :"),
  opts("4.13 eV", "1 eV", "3.13 eV", "7.26 eV"),
  ["B"],
  p(r"\(E_{photon} = \) (work function) \(+ K.E_{max}\)",
    r"\(\therefore 4.13 = 3.13 + K.E_{max}\)",
    r"\(\therefore K.E_{max} = 1\) eV"))

q(16, "Nuclei",
  p(r"The energy released in the fusion of 2 kg of hydrogen deep in the sun is \(E_H\) and the energy released in the fission of 2 kg of \(^{235}\mathrm{U}\) is \(E_U\). The ratio \(\frac{E_H}{E_U}\) is approximately :",
    r"(Consider the fusion reaction as \(4\,{}^1_1\mathrm{H} + 2e^- \rightarrow \mathrm{He} + 2\nu + 6\gamma + 26.7\) MeV, energy released in the fission reaction of \(^{235}\mathrm{U}\) is 200 MeV per fission nucleus and \(N_A = 6.023 \times 10^{23}\))"),
  opts("9.13", "15.04", "7.62", "25.6"),
  ["C"],
  p(r"In each fusion reaction, \(4\,{}^1_1\mathrm{H}\) nucleus are used.",
    r"Energy released per Nuclei of \({}^1_1\mathrm{H} = \frac{26.7}{4}\) MeV",
    r"\(\therefore\) Energy released by 2 kg hydrogen \((E_H)\)",
    r"\(= \frac{2000}{1} \times N_A \times \frac{26.7}{4}\) MeV",
    r"&amp; \(\therefore\) Energy released by 2 kg Vranium \((E_V)\)",
    r"\(= \frac{2000}{235} \times N_A \times 200\) MeV",
    r"So, \(\frac{E_H}{E_V} = 235 \times \frac{26.7}{4 \times 200} = 7.84\)",
    r"\(\therefore\) Approximately close to 7.62"))

at(7)

q(17, "Thermodynamics",
  p(r"A real gas within a closed chamber at \(27^\circ\)C undergoes the cyclic process as shown in figure. The gas obeys \(PV^3 = RT\) equation for the path A to B. The net work done in the complete cycle is (assuming R = 8J/mol-K):",
    img(17, 7, (430, 615, 790, 865), "P-V diagram of a cycle: A at (V = 2, P = 20), B at (V = 4, P = 10) joined by a dashed curve from A to B; B to C along the constant pressure line P = 10 back to V = 2; C up to A at constant volume 2; P in N/m^2 and V in m^3")),
  opts("225 J", "205 J", "20 J", "-20 J"),
  ["B"],
  p(r"\(W_{AB} = \int P\,dV\)   (Assuming T to be constant)",
    r"\(= \int \frac{RT\,dV}{V^3}\)",
    r"\(= RT\int_2^4 V^{-3}\,dV\)",
    r"\(= 8 \times 300 \times \left(-\frac{1}{2}\left[\frac{1}{4^2} - \frac{1}{2^2}\right]\right)\)",
    r"\(= 225\) J",
    r"\(W_{BC} = P\int_2^4 dV = 10(2 - 4) = -20\) J",
    r"\(W_{CA} = 0\)",
    r"\(\therefore W_{cycle} = 205\) J",
    "Note : Data is inconsistent in process AB.",
    "So needs to be challenged."),
  key="Verified on review (printed key: option 2)",
  note="The data on AB are inconsistent (PV³ = RT at 300 K does not give the marked points), but the intended working, taking T = 300 K on AB for one mole, gives W_AB = 225 J, W_BC = -20 J, W_CA = 0, net 205 J, and only option (2) fits; the options are built from these numbers.")

at(8)

q(18, "Laws of Motion",
  p("A 1 kg mass is suspended from the ceiling by a rope of length 4m. A horizontal force 'F' is applied at the mid point of the rope so that the rope makes an angle of 45° with respect to the vertical axis as shown in figure. The magnitude of F is :",
    img(18, 8, (470, 180, 760, 480), "a 1 kg mass hangs from the ceiling by a rope; a horizontal force F acts at the mid point of the rope, and the upper half of the rope makes 45 degrees with the vertical; tensions T1 in the upper half and T2 in the lower half are marked")),
  opts(r"\(\frac{10}{\sqrt{2}}\) N", "1 N", r"\(\frac{1}{10 \times \sqrt{2}}\) N", "10 N"),
  ["D"],
  p(r"\(T_1\sin 45^\circ = F\)",
    r"\(T_1\cos 45^\circ = T_2 = 1 \times g\)",
    r"\(\therefore \tan 45^\circ = \frac{F}{g}\)",
    r"\(\therefore F = 10\) N"))

q(19, "Mechanical Properties of Fluids",
  p(r"A spherical ball of radius \(1 \times 10^{-4}\) m and density \(10^5\ \mathrm{kg/m^3}\) falls freely under gravity through a distance h before entering a tank of water, If after entering in water the velocity of the ball does not change, then the value of h is approximately : (The coefficient of viscosity of water is \(9.8 \times 10^{-6}\ \mathrm{Ns/m^2}\))"),
  opts("2296 m", "2249 m", "2518 m", "2396 m"),
  ["C"],
  p(r"\(V_T = \frac{2g}{9}\frac{R^2[\rho_B - \rho_L]}{\eta}\)",
    r"\(\Rightarrow V_T = \frac{2}{9} \times \frac{10 \times (10^{-4})^2}{9.8 \times 10^{-6}}[10^5 - 10^3]\)",
    r"\(\Rightarrow V_T = 224.5\)",
    "when ball fall from height (h)",
    r"\(V = \sqrt{2gh}\)",
    r"\(h = \left(\frac{V^2}{2g}\right) = 2518\) m"))

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(20, 8, (190, 1180, 650, 1345), "logic circuit with inputs A and B: an AND gate on A and B feeds one input of a NOR gate; A and B each pass through a NOT gate into a second AND gate, whose output feeds the other input of the NOR gate; output E; beside it the truth table with rows (A, B, E) = (0,0,0), (0,1,X), (1,0,Y), (1,1,0)"),
    "In the truth table of the above circuit the value of X and Y are :"),
  opts("1, 1", "1, 0", "0, 1", "0, 0"),
  ["A"],
  p("For x",
    img(20, 9, (185, 170, 545, 345), "circuit evaluated for A = 0, B = 1: the first AND gives 0, the second AND gives 0, so the NOR output E = 1"),
    "x = 1",
    "For y",
    img(20, 9, (185, 475, 570, 665), "circuit evaluated for A = 1, B = 0: the first AND gives 0, the second AND gives 0, so the NOR output E = 1"),
    "y = 1"))

at(9)

q(21, "Magnetism and Matter",
  p(r"A straight magnetic strip has a magnetic moment of 44 \(\mathrm{Am^2}\). If the strip is bent in a semicircular shape, its magnetic moment will be ......... \(\mathrm{Am^2}\). (Given \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 28, "tolerance": 0},
  p(r"Magnetic moment of straight wire \(= m \times \ell = 44\)",
    img(21, 9, (195, 955, 395, 1160), "a straight strip of length l bent into a semicircular arc of radius R, with l = pi R"),
    "Magnetic moment of arc",
    r"\(= m \times 2r\)",
    r"\(= m \times \frac{2\ell}{\pi}\)",
    r"\(= \frac{44 \times 2}{\pi} = \frac{88}{\pi} = 28\)"))

at(10)

q(22, "Oscillations",
  p(r"A particle of mass 0.50 kg executes simple harmonic motion under force \(F = -50(\mathrm{Nm^{-1}})x\). The time period of oscillation is \(\frac{x}{35}\) s. The value of x is .................. (Given \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(m = 0.5\) kg",
    r"\(F = -50(x)\)",
    r"\(ma = (-50x)\)",
    r"\(0.5a = -50x\)",
    r"\(a = (-100x)\)",
    r"\(\omega^2 = 100 \Rightarrow (\omega = 10)\)",
    r"\(T = \frac{2\pi}{10} = \left(\frac{\pi}{5}\right) = \frac{22}{7 \times 15} = \left(\frac{22}{35}\right)\)",
    r"\(\frac{\pi}{35} = \frac{22}{35} \Rightarrow x = 22\)"),
  note="The printed question says the time period is x/35 'x' (the unit s is missing); the solution takes the period as x/35 s and gets x = 22.")

q(23, "Alternating Current",
  p(r"A capacitor of reactance \(4\sqrt{3}\ \Omega\) and a resistor of resistance \(4\Omega\) are connected in series with an ac source of peak value \(8\sqrt{2}\) V. The power dissipation in the circuit is ................W."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(23, 10, (195, 695, 485, 895), "series circuit of a capacitor of reactance X_C = 4 root 3 ohm, a resistor R = 4 ohm and an ac source"),
    r"\(Z = \sqrt{R^2 + X_C^2}\)",
    r"\(Z = \sqrt{4^2 + (4\sqrt{3})^2} = 8\ \Omega\)",
    r"\(V_{rms} = \frac{V}{\sqrt{2}} = \frac{8\sqrt{2}}{\sqrt{2}} = (8\mathrm{V})\)",
    r"\(I_{rms} = \frac{V_{rms}}{Z} = \frac{8}{8} = 1\) A",
    r"Power dissipated \(= I_{rms}^2 \times R = 1 \times 4 = (4\mathrm{W})\)"))

q(24, "Electric Charges and Fields",
  p(r"An electric field \(\vec{E} = (2x\hat{i})\ \mathrm{NC^{-1}}\) exists in space. A cube of side 2m is placed in the space as per figure given below. The electric flux through the cube is .................. \(\mathrm{Nm^2/C}\).",
    img(24, 10, (190, 1260, 500, 1415), "a cube of side 2 m with one face at x = 2 m in the XYZ axes; the origin O is 2 m to the left of the cube along the x axis")),
  [],
  {"value": 16, "tolerance": 0},
  p(img(24, 11, (185, 165, 515, 370), "the cube between x = 2 and x = 4; the field is E = 4i at the left face (x = 2) and E = 8i at the right face (x = 4)"),
    r"\(\vec{E} = 2x\hat{i}\)",
    r"\(\phi = \vec{E} \cdot \vec{A}\)",
    r"\(\phi_{in} = -4 \times 4 = 16\ \mathrm{Nm^2/C}\)",
    r"\(\phi_{out} = 8 \times 4 = 32\ \mathrm{Nm^2/C}\)",
    r"\(\phi_{net} = \phi_{in} + \phi_{out} = -16 + 32 = 16\ \mathrm{Nm^2/C}\)"))

at(11)

q(25, "System of Particles and Rotational Motion",
  p(r"A circular disc reaches from top to bottom of an inclined plane of length \(\ell\). When it slips down the plane, if takes t s. When it rolls down the plane then it takes \(\left(\frac{\alpha}{2}\right)^{1/2}\) t s, where \(\alpha\) is ..........."),
  [],
  {"value": 3, "tolerance": 0},
  p("For slipping",
    r"\(a = g\sin\theta\)",
    r"\(\ell = \frac{1}{2}at^2 \Rightarrow t = \sqrt{\frac{2\ell}{g\sin\theta}}\)",
    "For rolling",
    r"\(a' = \frac{g\sin\theta}{1 + \frac{k^2}{R^2}}\) \(\left[k = \frac{R}{\sqrt{2}}\right]\)",
    r"\(\Rightarrow a' = \frac{2g\sin\theta}{3}\)",
    r"\(\ell = \frac{1}{2}a'(t')^2\)",
    r"\(\Rightarrow t' = \sqrt{\frac{6\ell}{2g\sin\theta}} = \sqrt{\frac{\alpha}{2}}\sqrt{\frac{2\ell}{g\sin\theta}}\)",
    r"\(\Rightarrow \alpha = 3\)"))

at(12)

q(26, "Current Electricity",
  p(r"To determine the resistance (R) of a wire, a circuit is designed below, The V-I characteristic curve for this circuit is plotted for the voltmeter and the ammeter readings as shown in figure. The value of R is ......... \(\Omega\).",
    img(26, 12, (185, 160, 445, 380), "circuit: a battery E in series with the wire R and a milliammeter; a voltmeter in parallel with a 10 kilo-ohm resistor is connected across R"),
    img(26, 12, (185, 385, 480, 615), "graph of I (mA) against V (volt): a dashed straight line from the origin through the points (4 V, 2 mA), (6 V, 3 mA) and (8 V, 4 mA)")),
  [],
  {"value": 2500, "tolerance": 0},
  p(r"\(R_{eq} = \frac{10^4 R}{10^4 + R}\)",
    r"\(E = 4\)V, \(I = 2\)mA",
    r"\(I = \frac{E}{R_{eq}} \Rightarrow 2 \times 10^{-3} = \frac{4(10^4 + R)}{10^4 R}\)",
    r"\(\Rightarrow 20R = 40000 + 4R\)",
    r"\(16R = 40000\)",
    r"\(R = 2500\ \Omega\)"))

q(27, "Motion in a Plane",
  p(r"The resultant of two vectors \(\vec{A}\) and \(\vec{B}\) is perpendicular to \(\vec{A}\) and its magnitude is half that of \(\vec{B}\). The angle between vectors \(\vec{A}\) and \(\vec{B}\) is ............."),
  [],
  {"value": 150, "tolerance": 0},
  p(img(27, 12, (185, 1045, 525, 1225), "vector A along the positive x axis, the resultant R = B/2 along the positive y axis, and vector B in the second quadrant making an angle theta with R"),
    r"\(B\cos\theta = \frac{B}{2}\)",
    r"\(\Rightarrow \theta = 60^\circ\)",
    r"So, angle between \(\vec{A}\) &amp; \(\vec{B}\) is \(90^\circ + 60^\circ = 150^\circ\)"))

at(13)

q(28, "Wave Optics",
  p(r"Monochromatic light of wavelength 500 nm is used in Young's double slit experiment. An interference pattern is obtained on a screen When one of the slits is covered with a very thin glass plate (refractive index = 1.5), the central maximum is shifted to a position previously occupied by the 4<sup>th</sup> bright fringe. The thickness of the glass-plate is ...................\(\mu\)m."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\((\mu - 1)t = n\lambda\)",
    r"\((1.5 - 1)t = 4 \times 500 \times 10^{-9}\) m",
    r"\(t = 4000 \times 10^{-9}\) m",
    r"\(t = 4\ \mu\)m"))

q(29, "Work, Energy and Power",
  p(r"A force \((3x^2 + 2x - 5)\) N displaces a body from x = 2 m to x = 4m. Work done by this force is .............J."),
  [],
  {"value": 58, "tolerance": 0},
  p(r"\(W = \int_{x_1}^{x_2} F\,dx\)",
    r"\(W = \int_2^4 (3x^2 + 2x - 5)\,dx\)",
    r"\(W = \left[x^3 + x^2 - 5x\right]_2^4\)",
    r"\(W = [60 - 2]\) J \(= 58\) J"))

q(30, "Thermal Properties of Matter",
  p(r"At room temperature (\(27^\circ\)C), the resistance of a heating element is 50\(\Omega\). The temperature coefficient of the material is \(2.4 \times 10^{-4}\ {}^\circ\mathrm{C}^{-1}\). The temperature of the element, when its resistance is 62 \(\Omega\), is ............. \({}^\circ\)C."),
  [],
  {"value": 1027, "tolerance": 0},
  p(r"\(R = R_0(1 + \alpha\Delta T)\)",
    r"\(62 = 50\left[1 + 2.4 \times 10^{-4}\Delta T\right]\)",
    r"\(\Delta T = 1000^\circ\)C",
    r"\(\Rightarrow T - 27^\circ = 1000^\circ\)C",
    r"\(T = 1027^\circ\)C"))

paper.save()
