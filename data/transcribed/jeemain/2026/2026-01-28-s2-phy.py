"""28 Jan 2026 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 15-24)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(26, "Nuclei",
  p(r"A nucleus has mass number \(\alpha\) and radius \(R_\alpha\). Another nucleus has mass number \(\beta\) and radius \(R_\beta\). If \(\beta = 8\alpha\) then \(R_\alpha / R_\beta\) is :"),
  opts("2", "8", "1", "0.5"),
  ["D"],
  p(r"\(R_\alpha = R_0\alpha^{1/3}\)",
    r"\(R_\beta = R_0\beta^{1/3}\)",
    r"\(\frac{R_\alpha}{R_\beta} = \left(\frac{\alpha}{\beta}\right)^{1/3} = \frac{1}{2}\)"))

q(27, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave is moving in free space with velocity c = 3 × 10<sup>8</sup> m/s and its electric field is given as \(\vec{E} = 54\sin(kz - \omega t)\hat{j}\) V/m , where \(\hat{j}\) is the unit vector along y-axis. The magnetic field vector \(\vec{B}\) of the wave is :"),
  opts(r"\(-1.8 \times 10^{-7}\sin(kz - \omega t)\hat{i}\) T", r"\(1.4 \times 10^{-7}\sin(kz - \omega t)\hat{k}\) T",
       r"\(1.4 \times 10^{-7}\sin(kz - \omega t)\hat{i}\) T", r"\(+1.8 \times 10^{-7}\sin(kz - \omega t)\hat{i}\) T"),
  ["A"],
  p(r"\(\hat{B} = \hat{C} \times \hat{E} = \hat{k} \times \hat{j} = -\hat{i}\)",
    r"\(\therefore \vec{B} = \frac{54}{3 \times 10^{8}}\sin(kz - \omega t)\left(-\hat{i}\right)\)",
    r"\(= -1.8 \times 10^{-7}\sin(kz - \omega t)\hat{i}\)"))

q(28, "Ray Optics and Optical Instruments",
  p(r"A biconvex lens is formed by using two thin planoconvex lenses, as shown in the figure. The refractive index and radius of curved surfaces are also mentioned in figure. When an object is placed on the left side of lens at a distance of 30 cm from the biconvex lens, the magnification of the image will be :",
    img(28, 15, (528, 1195, 702, 1347), "biconvex lens made of two planoconvex halves: left half μ = 1.5 with curved surface radius 15 cm, right half μ = 1.2 with radius 12 cm")),
  opts("−2", "+2", "+2.5", "-2.5"),
  ["A"],
  p(r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f_{net}} = \frac{1}{f_1} + \frac{1}{f_2}\)",
    r"\(\frac{1}{v} + \frac{1}{30} = (1.5 - 1)\left(\frac{1}{15} - \frac{1}{\infty}\right) + (1.2 - 1)\left(\frac{1}{\infty} + \frac{1}{12}\right)\)",
    r"\(\frac{1}{v} + \frac{1}{30} = \frac{1}{30} + \frac{1}{60}\)",
    "v = 60",
    r"\(m = \frac{v}{u} = \frac{60}{-30} = -2\)"))

at(16)

q(29, "Kinetic Theory",
  p(r"The mean free path of a molecule of diameter \(5 \times 10^{-10}\) m at the temperature \(41^\circ\)C and pressure \(1.38 \times 10^{5}\) Pa , is given as m. (Given \(k_B = 1.38 \times 10^{-23}\) J/K )."),
  opts(r"\(2\sqrt{2} \times 10^{-10}\)", r"\(10\sqrt{2} \times 10^{-8}\)", r"\(2\sqrt{2} \times 10^{-8}\)", r"\(2 \times 10^{-8}\)"),
  ["C"],
  p(r"\(\lambda = \frac{k_B T}{\sqrt{2}\pi\sigma^2 P}\)",
    r"\(= \frac{1.38 \times 10^{-23} \times (273 + 41)}{\sqrt{2} \times 3.14 \times \left(5 \times 10^{-10}\right)^2 \times 1.38 \times 10^{5}} = 2\sqrt{2} \times 10^{-8}\)"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Two p-n junction diodes D<sub>1</sub> and D<sub>2</sub> are connected as shown in figure. A and B are input signals and C is the output. The given circuit will function as a ____ .",
    img(30, 16, (490, 780, 738, 950), "Vdc = 5 V through R to the output C; inputs A and B each connect to the output node through diodes D1 and D2 pointing towards the inputs")),
  opts("OR Gate", "NOR Gate", "NAND Gate", "AND Gate"),
  ["D"],
  p(r"If either A or B is zero, in that case current flow and \(v_c = 0\).",
    "Hence the Gate will be AND Gate"))

q(31, "Current Electricity",
  p(r"A wheatstone bridge is initially at room temperature and all arms of the bridge have same value of resistances (R<sub>1</sub> = R<sub>2</sub> = R<sub>3</sub> = R<sub>4</sub>). When R<sub>3</sub> resistance is heated to some temperature, its resistance value has gone up by 10%. The potential difference V<sub>a</sub> − V<sub>b</sub> (after R<sub>3</sub> is heated) is ____ V.",
    img(31, 16, (480, 1200, 748, 1297), "bridge with R1 and R2 meeting at Va, R3 and R4 meeting at Vb, across a 40 V cell")),
  opts("1.05", "0", "0.95", "2"),
  ["C"],
  p(img(31, 17, (185, 105, 462, 297), "the bridge with C at 40 V and D at 0: R from C to B and R from B to D; 1.1R from C to A and R from A to D"),
    r"\(V_A = \frac{V}{2}\)",
    r"\(V_B = \frac{V}{2.1R} \times R = \frac{V}{2.1}\)",
    r"\(\therefore V_A - V_B = V\left[\frac{1}{2} - \frac{1}{2.1}\right]\)",
    r"\(V_A - V_B = \frac{0.1}{2 \times 2.1} \times 40\)",
    r"\(V_A - V_B = \frac{4}{4.2} = 0.95\)"))

at(17)

q(32, "Units and Measurement",
  p("In an experiment, a set of reading are obtained 1.24 mm, 1.25 mm, 1.23 mm, 1.21 mm. The expected least count of the instrument used in recording these readings is ____ mm."),
  opts("0.01", "0.001", "0.1", "0.05"),
  ["A"],
  p("Least count will be 0.01 mm ."))

q(33, "Motion in a Straight Line",
  p(r"A particle starts moving from time t = 0 and its coordinate is given as x(t) = 4t<sup>3</sup> − 3t.",
    "A. The particle returns to its original position (origin) 0.866 units later",
    "B. The particle is 1 unit away from origin at its turning point.",
    "C. Acceleration of the particle is non-negative.",
    "D. The particle is 0.5 units away from origin at its turning point.",
    "E. Particle never turns back as acceleration is non-negative.",
    "Choose the correct answer from the options given below:"),
  opts("A,C,D only", "A,B,C only", "C,E only", "A,C only"),
  ["B"],
  p(r"\(x = 0 \Rightarrow t = 0, \frac{\sqrt{3}}{2}\)",
    r"\(v = 12t^2 - 3\)",
    r"At turning point, \(v = 0\)",
    r"\(t = \frac{1}{2} \Rightarrow x = \frac{4}{8} - \frac{3}{2} = -1\)",
    r"\(a = 24t\) (always positive)"))

q(34, "Waves",
  p(r"The speed of a longitudinal wave in a metallic bar is 400 m/s. If the density and Young's modulus of the bar material are increased by 0.5% and 1% respectively then the speed of the wave is changed approximately to ____ m/s."),
  opts("399", "398", "402", "401"),
  ["D"],
  p(r"\(V_{sound} = \sqrt{\frac{Y}{\rho}}\)",
    r"\(\frac{\Delta V}{V} \times 100 = \frac{1}{2}\left(\frac{\Delta Y}{Y} \times 100\right) - \frac{1}{2}\left(\frac{\Delta\rho}{\rho} \times 100\right)\)",
    r"\(= \frac{1}{2} \times 1 - \frac{1}{2} \times 0.5\)",
    r"\(\frac{\Delta V}{V} \times 100 = \frac{1}{4}\)",
    r"\(\Delta V = \frac{1}{4} \times \frac{V}{100}\)",
    r"\(\Delta V = 1\) m/s",
    r"\(V_{final} = 400 + 1 = 401\) m/s"))

at(18)

q(35, "Electrostatic Potential and Capacitance",
  p("Identify the correct statements :",
    "A. Effective capacitance of a series combination of capacitors is always smaller than the smallest capacitance of the capacitor in the combination.",
    "B. When a dielectric medium is placed between the charged plates of a capacitor, displacement of charges cannot occur due to insulation property of dielectric.",
    "C. Increasing of area of capacitor plate or decreasing of thickness of dielectric is an alternate method to increase the capacitance.",
    "D. For a point charge, concentric spherical shells centered at the location of the charge are equipotential surfaces.",
    "Choose the correct answer from the options given below."),
  opts("A, B and C only", "C and D only", "A, C and D only", "B and D only"),
  ["C"],
  p("For series combination",
    r"\(\frac{1}{C_{eq}} = \frac{1}{C_1} + \frac{1}{C_2}\)",
    r"\(\therefore C_{eq}\) is less than \(C_1\) &amp; \(C_2\).",
    "Note : In statement C, capacitor is assumed to be completely filled with dielectric then on decreasing thickness of dielectric capacitance will increase."))

q(36, "Dual Nature of Radiation and Matter",
  p(r"Number of photons of equal energy emitted per second by a 6 mW laser source operating at 663 nm is ____ .(Given : \(h = 6.63 \times 10^{-34}\) J.s and \(c = 3 \times 10^{8}\) m/s )"),
  opts(r"\(5 \times 10^{16}\)", r"\(5 \times 10^{15}\)", r"\(10 \times 10^{15}\)", r"\(2 \times 10^{16}\)"),
  ["D"],
  p(r"\(P = \frac{nhC}{\lambda}\)",
    r"\(6 \times 10^{-3} = \frac{n \times 6.63 \times 10^{-34} \times 3 \times 10^{8}}{663 \times 10^{-9}}\)",
    r"\(n = 2 \times 10^{16}\) photons"))

at(19)

q(37, "System of Particles and Rotational Motion",
  p(r"When the position vector \(\vec{r} = x\hat{i} + y\hat{j} + z\hat{k}\) changes sign as \(-\vec{r}\), which one of the following vector will not flip under sign change ?"),
  opts("Linear momentum", "Velocity", "Acceleration", "Angular momentum"),
  ["D"],
  p(r"\(\vec{r} = x\hat{i} + y\hat{j} + z\hat{k}\)",
    r"\(\vec{v} = \frac{d\vec{r}}{dt} = v_x\hat{i} + v_y\hat{j} + v_z\hat{k}\)",
    r"\(\vec{p} = m\vec{v}\)",
    r"\(\vec{L} = m\left(\vec{r} \times \vec{v}\right)\)",
    r"\(= \left(x\hat{i} + y\hat{j} + z\hat{k}\right) \times m\left(v_x\hat{i} + v_y\hat{j} + v_z\hat{k}\right)\)",
    r"When sign of \(\vec{r}\) changes, \(\vec{L}\) remains same."))

q(38, "Electrostatic Potential and Capacitance",
  p("Which one of the following is not a measurable quantity?"),
  opts("Voltage difference", "Resistance", "Voltage", "Displacement current"),
  ["C"],
  p("Here from voltage, question refers to potential. We can measure potential difference between two points but not potential at any point.",
    "Note : If the potential of reference point is known then we can measure potential as well."))

q(39, "Moving Charges and Magnetism",
  p("A long cylindrical conductor with large cross section carries an electric current distributed uniformly over its cross-section. Magnetic field due to this current is :",
    "A. maximum at either ends of the conductor and minimum at the midpoint",
    "B. maximum at the axis of the conductor",
    "C. minimum at the surface of the conductor",
    "D. minimum at the axis of the conductor",
    "E. same at all points in the cross-section of the conductor",
    "Choose the correct answer from the options given below:"),
  opts("D Only", "A, D Only", "B, C Only", "E Only"),
  ["A"],
  p("Solid cylinder",
    img(39, 19, (185, 1085, 372, 1237), "B against r: rises linearly from zero to B_max at the surface, then falls off outside"),
    r"\(B_{max}\) at surface",
    r"\(B_{min}\) at Axis"))

at(20)

q(40, "Laws of Motion",
  p(r"A small block of mass m slides down from the top of a frictionless inclined surface, while the inclined plane is moving towards left with constant acceleration \(a_0\). The angle between the inclined plane and ground is \(\theta\) and its base length is L . Assuming that initially the small block is at the top of the inclined plane, the time it takes to reach the lowest point of the inclined plane is ____ .",
    img(40, 20, (515, 262, 712, 478), "wedge with angle θ at the left and base L, moving left with acceleration a0; block m at the top right of the incline")),
  opts(r"\(\sqrt{\frac{2L}{g\sin 2\theta - a_0(1 + \cos 2\theta)}}\)", r"\(\sqrt{\frac{4L}{g\sin 2\theta - a_0(1 + \cos 2\theta)}}\)",
       r"\(\sqrt{\frac{4L}{g\cos^2\theta - a_0\sin\theta\cos\theta}}\)", r"\(\sqrt{\frac{2L}{g\sin\theta - a_0\cos\theta}}\)"),
  ["B"],
  p(img(40, 20, (185, 755, 428, 965), "forces on the block in the wedge frame: N, mg cos θ, mg sin θ down the slope, and pseudo force components ma0 cos θ up the slope and ma0 sin θ into the slope"),
    r"\(mg\sin\theta - ma_0\cos\theta = ma\)",
    r"\(a = g\sin\theta - a_0\cos\theta\)",
    "Now using,",
    r"\(S = ut + \frac{1}{2}a_{down}t^2\)",
    r"\(\frac{L}{\cos\theta} = \frac{1}{2}\left(g\sin\theta - a_0\cos\theta\right)t^2\)",
    r"\(t = \sqrt{\frac{2L}{g\sin\theta\cos\theta - a_0\cos^2\theta}}\)",
    r"\(t = \sqrt{\frac{4L}{g\sin 2\theta - a_0(1 + \cos 2\theta)}}\)"))

at(21)

q(41, "Electric Charges and Fields",
  p("Identify the correct statements :",
    "A. Electrostatic field lines form closed loops.",
    "B. The electric field lines point radially outward when charge is greater than zero.",
    "C. The Gauss-Law is valid only for inverse-square force.",
    "D. The workdone in moving a charged particle in a static electric field around a closed path is zero.",
    "E. The motion of a particle under Coulomb's force must take place in a plane.",
    "Choose the correct answer from the options given below:"),
  opts("A, B, D, E Only", "A, B, C, D Only", "B, C, D, E Only", "A, C, E Only"),
  ["C"],
  p("Theoretical"))

q(42, "Oscillations",
  p("As shown in the figure, a spring is kept in a stretched position with some extension by holding the masses 1 kg and 0.2 kg with a separation more than spring natural length and are released. Assuming the horizontal surface to be frictionless, the angular frequency (in SI unit) of the system is :",
    img(42, 21, (478, 478, 770, 545), "1 kg block and 200 g block joined by a spring of k = 150 N/m on a horizontal surface")),
  opts("30", "27", "20", "5"),
  ["A"],
  p(r"\(\mu = \frac{m_1 m_2}{m_1 + m_2} = \frac{1 \times 0.2}{1.2}\)",
    r"\(\mu = \frac{1}{6}\)",
    r"\(\omega = \sqrt{\frac{k}{\mu}} = \sqrt{\frac{150}{1/6}} = 30\)"))

q(43, "Ray Optics and Optical Instruments",
  p("For a transparent prism, if the angle of minimum deviation is equal to its refracting angle, the refractive index ‘n’ of the prism satisfies."),
  opts(r"\(\sqrt{2} \lt n \lt 2\sqrt{2}\)", r"\(1 \lt n \lt 2\)", r"\(n \geq 2\)", r"\(\sqrt{2} \lt n \lt 2\)"),
  ["D"],
  p(r"\(\delta_{min} = 2i - A \Rightarrow i = \delta_{min} = A\)",
    r"Also, \(\mu = \frac{\sin\left(\frac{\delta_{min} + A}{2}\right)}{\sin\left(\frac{A}{2}\right)}\)",
    r"\(\Rightarrow \mu = \frac{\sin A}{\sin\frac{A}{2}} = 2\cos\left(\frac{A}{2}\right)\)",
    r"\(1 \lt \mu \lt 2\) ...(1)",
    r"\(\delta_{min} = 2i - A\)",
    r"\(A = 2i - A \Rightarrow i = A\)",
    r"\(i \lt 90^\circ\) (grazing incidence)",
    r"\(A \lt 90^\circ\)",
    r"\(\mu = 2\cos(A/2)\)",
    r"&amp; \(A \lt 90^\circ\)",
    r"\(\mu > \sqrt{2}\) ...(2)",
    "From (1) &amp; (2)",
    r"\(\sqrt{2} \lt \mu \lt 2\)"))

at(22)

q(44, "Units and Measurement",
  p(r"The time period of a simple harmonic oscillator is \(T = 2\pi\sqrt{\frac{k}{m}}\). The measured value of mass (m) of the object is 10 g with an accuracy of 10 mg , and time for 50 oscillations of the spring is found to be 60 s using a watch of 2 s resolution. Percentage error in determination of spring constant(k) is ____ %."),
  opts("3.43", "3.35", "7.60", "6.76"),
  ["D"],
  p(r"\(\frac{\Delta K}{K} = \frac{2\Delta T}{T} + \frac{\Delta m}{m}\)",
    r"\(T = \frac{60}{50} = 1.2\) sec",
    r"\(\Delta T = \frac{2}{50}\)",
    r"\(\therefore \frac{\Delta K}{K} = \frac{2 \times 2}{50 \times 1.2} + \frac{10 \times 10^{-3}}{10} = 0.0676\)",
    r"\(\therefore\) % Error = 6.76%"),
  note=r"The question prints T = 2π√(k/m), which is inverted (it should be 2π√(m/k)); the error formula used is the same either way, so the answer is unchanged.")

q(45, "Units and Measurement",
  p("Match List-I with List-II.",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>A.</td><td>Coefficient of viscosity</td><td>I.</td><td>\([ML^{-1}T^{-2}]\)</td></tr>"
    r"<tr><td>B.</td><td>Surface tension</td><td>II.</td><td>\([ML^{2}T^{-2}]\)</td></tr>"
    r"<tr><td>C.</td><td>Pressure</td><td>III.</td><td>\([ML^{0}T^{-2}]\)</td></tr>"
    r"<tr><td>D.</td><td>Surface energy</td><td>IV.</td><td>\([ML^{-1}T^{-1}]\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-II, C-IV, D-III", "A-IV, B-III, C-I, D-II", "A-I, B-III, C-II, D-IV", "A-IV, B-I, C-II, D-III"),
  ["B"],
  p(r"(A) \(\eta = \frac{Fdr}{Adv} = \frac{[MLT^{-2}][L]}{[L^2][LT^{-1}]} = [ML^{-1}T^{-1}]\)",
    r"(B) \(S = \frac{F}{L} = \frac{[MLT^{-2}]}{[L]} = [MT^{-2}]\)",
    r"(C) \(P = \frac{F}{A} = \frac{[MLT^{-2}]}{[L^2]} = [ML^{-1}T^{-2}]\)",
    r"(D) \(E = S \times A = [MT^{-2}][L^2] = [ML^{2}T^{-2}]\)"))

at(23)

q(46, "Waves",
  p("Two tuning forks A and B are sounded together giving rise to 8 beats in 2 s . When fork A is loaded with wax, the beat frequency is reduced to 4 beats in 2 s . If the original frequency of tuning fork B is 380 Hz , then the original frequency of tuning fork A is ____ Hz."),
  [],
  {"value": 384, "tolerance": 0},
  p(r"\(\left|f_A - f_B\right| = 4\)",
    r"\(\left|f_A - 380\right| = 4\)",
    r"So, \(f_A = 384\) Hz or 376 Hz",
    r"on loading with wax \(f_A\) decreases",
    r"So, \(f_A = 384\) Hz"))

q(47, "Thermodynamics",
  p("A thermodynamic system is taken through the cyclic process ABC as shown in the figure. The total work done by the system during the cycle ABC is ____ J.",
    img(47, 23, (465, 518, 762, 717), "P (Pa) against V (m³): A at (2, 100), B at (5, 300), C at (5, 100); the cycle runs A to B to C and back to A")),
  [],
  {"value": 300, "tolerance": 0},
  p("Work done = Area bounded by cycle",
    r"\(= \frac{1}{2} \times 3 \times 200 = 300\) J"))

q(48, "Alternating Current",
  p(r"An inductor stores 16 J of magnetic field energy and dissipates 32 W of thermal energy due to its resistance when an a.c. current of 2 A (rms) and frequency 50 Hz flows through it. The ratio of inductive reactance to its resistance is ____ . ( \(\pi = 3.14\) )"),
  [],
  {"value": 314, "tolerance": 0},
  p(r"\(\frac{1}{2}Li_{rms}^2 = 16 \Rightarrow L = 8\)",
    r"\(i^2R = 32 \Rightarrow R = 8\)",
    r"\(x_L = \omega L \Rightarrow 2 \times 3.14 \times 50 \times 8\)",
    r"\(\Rightarrow 800 \times 3.14\)",
    "R = 8",
    r"\(\frac{x_L}{R} = 314\)"))

q(49, "Wave Optics",
  p(r"A beam of light consisting of wavelengths 650 nm and 550 nm illuminates the Young's double slits with separation of 2 mm such that the interference fringes are formed on a screen, placed at a distance of 1.2 m from the slits. The least distance of a point from the central maximum, where the bright fringes due to both the wavelengths coincide, is ____ \(\times 10^{-5}\) m ."),
  [],
  {"value": 429, "tolerance": 0},
  p(r"\(y = n\frac{\lambda D}{d}\)",
    r"\(y_1 = y_2\)",
    r"\(n_1\lambda_1\frac{D}{d} = n_2\lambda_2\frac{D}{d}\)",
    r"\(\frac{n_1}{n_2} = \frac{\lambda_2}{\lambda_1} = \frac{550}{650} = \frac{11}{13}\)",
    r"\(y = 11 \times \frac{\lambda_1 D}{d} = \frac{11 \times 650 \times 10^{-9} \times 1.2}{2 \times 10^{-3}}\)",
    r"\(y = 429 \times 10^{-5}\)"))

at(24)

q(50, "System of Particles and Rotational Motion",
  p(r"A fly wheel having mass 3 kg and radius 5 m is free to rotate about a horizontal axis. A string having negligible mass is wound around the wheel and the loose end of the string is connected to a 3 kg mass. The mass is kept at rest initially and released. Kinetic energy of the wheel when the mass descends by 3 m is ____ J. \(\left(g = 10\text{ m/s}^2\right)\)"),
  [],
  {"value": 30, "tolerance": 0},
  p(img(50, 24, (185, 628, 332, 797), "flywheel of mass 3 kg and radius 5 m with a 3 kg block hanging from the string, descending 3 m"),
    r"\(mg \times 3 = \frac{1}{2} \cdot \frac{mR^2}{2}\omega^2 + \frac{1}{2}mv^2\) ...(i)",
    r"\(v = \omega R\) ...(ii)",
    "From equation (i) &amp; (ii)",
    r"\(g \times 3 = \frac{3}{4} \cdot v^2\)",
    r"K.E. of flywheel \(= \frac{1}{2} \times \frac{mR^2}{2} \times \omega^2 = \frac{1}{4}mv^2\)",
    r"\(= \frac{1}{4} \times 3 \times 40 = 30\) Joule"))

paper.save()
