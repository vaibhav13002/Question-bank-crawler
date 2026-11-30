"""27 Aug 2021 Shift 2, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-27-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Moving Charges and Magnetism",
  p(r"For full scale deflection of total 50 divisions, 50 mV voltage is required in galvanometer. The resistance of galvanometer if its current sensitivity is 2 div/mA will be:"),
  opts(r"1 \(\Omega\)", r"2 \(\Omega\)", r"5 \(\Omega\)", r"4 \(\Omega\)"),
  ["B"],
  p(r"\(\text{C.S.} = \frac{\theta}{I_g}\)",
    r"\(I_g = \frac{\theta}{\text{C.S.}} = \frac{50\ \text{div}}{2\ \text{div/mA}} = 25\) mA",
    r"Potential difference = 50 mV",
    r"Resistance \(= \frac{V}{I} = \frac{50\ \text{mV}}{25\ \text{mA}} = 2\,\Omega\)"))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For a transistor \(\alpha\) and \(\beta\) are given as \(\alpha = \frac{I_C}{I_E}\) and \(\beta = \frac{I_C}{I_B}\). Then the correct relation between \(\alpha\) and \(\beta\) will be:"),
  opts(r"\(\alpha = \frac{1-\beta}{\beta}\)", r"\(\alpha\beta = 1\)", r"\(\beta = \frac{\alpha}{1-\alpha}\)", r"\(\alpha = \frac{\beta}{1-\beta}\)"),
  ["C"],
  p(r"\(i_e = i_b + i_c\)",
    r"\(\frac{i_e}{i_c} = \frac{i_b}{i_c} + 1\)",
    r"\(\frac{1}{\alpha} = \frac{1}{\beta} + 1\)",
    r"\(\Rightarrow \beta = \frac{\alpha}{1-\alpha}\)"))

at(3)

q(3, "Kinetic Theory",
  p(r"If the rms speed of oxygen molecules at 0&deg;C is 160 m/s. Find the rms speed of hydrogen molecules at 0&deg;C."),
  opts("40 m/s", "80 m/s", "640 m/s", "332 m/s"),
  ["C"],
  p(r"\(V_{rms} \propto \frac{1}{\sqrt{M}}\)",
    r"\(\frac{(V_{rms})_{\mathrm{O_2}}}{(V_{rms})_{\mathrm{H_2}}} = \sqrt{\frac{m_{\mathrm{H_2}}}{m_{\mathrm{O_2}}}} = \sqrt{\frac{2}{32}} = \frac{1}{4}\)",
    r"\((V_{RMS})_{\mathrm{H_2}} = 4(V_{RMS})_{\mathrm{O_2}} = 4 \times 160 = 640\) m/s"))

q(4, "Electromagnetic Induction",
  p(r"A constant magnetic field of 1 T is applied in the \(x > 0\) region. A metallic circular ring of radius 1 m is moving with a constant velocity of 1 m/s along the x-axis. At t = 0 s, the centre O of the ring is at x = &minus; 1m. What will be the value of the induced emf in the ring at t = 1 s? (Assume the velocity of the ring does not change.)",
    img(4, 3, (480, 775, 712, 928), "a circular ring with centre O moving with velocity v to the right towards the region x greater than 0, which is hatched as the magnetic field region with its boundary at x = 0")),
  opts("0 V", "2 V", r"\(2\pi\) V", "1 V"),
  ["B"],
  p(r"\(E = B\,V\,2R\) when half ring enters",
    r"\(E = 1 \times 1 \times 2 \times 1 = 2\) V"))

q(5, "Dual Nature of Radiation and Matter",
  p(r"A monochromatic neon lamp with wavelength of 670.5 nm illuminates a photo-sensitive material which has a stopping voltage of 0.48 V. What will be the stopping voltage if the source light is changed with another source of wavelength of 476.6 nm?"),
  opts("0.24 V", "1.5 V", "1.25 V", "0.96 V"),
  ["C"],
  p(r"\(eV_s = \frac{hc}{\lambda} - \phi\)",
    r"\(e(V' - V) = hc\left(\frac{1}{\lambda'} - \frac{1}{\lambda}\right)\)",
    r"\(V' = \frac{hc}{e}\left(\frac{1}{\lambda'} - \frac{1}{\lambda}\right) + V\)",
    r"\(= 1240\left(\frac{1}{474} - \frac{1}{670}\right) + 0.48 = 1.25\) eV"))

at(4)

q(6, "Current Electricity",
  p(r"The colour coding on a carbon resistor is shown in the given figure. The resistance value of the given resistor is:",
    img(6, 4, (480, 525, 712, 668), "a carbon resistor with four coloured bands near one end, labelled from the innermost band outwards: Violet, Green, Red, Gold")),
  opts(r"\((7500 \pm 375)\ \Omega\)", r"\((5700 \pm 285)\ \Omega\)", r"\((7500 \pm 755)\ \Omega\)", r"\((5700 \pm 375)\ \Omega\)"),
  ["A"],
  p("A colour code is used to indicate the resistance value of a carbon resistor and its percentage accuracy.",
    img(6, 4, (355, 762, 838, 1040), "table of resistor colour codes: colour, letter as an aid to memory, number and multiplier for black (0, 10^0) through white (9, 10^9), and tolerance for gold 5%, silver 10%, no fourth band 20%"),
    "A set of coloured co-axial rings or bands is printed on the resistor which reveals the following facts :",
    "1. The first band indicates the first significant figure.",
    "2. The second band indicates the second significant figure.",
    "3. The third band indicates the power of ten with which the above two significant figures must be multiplied to get the resistance value in ohms.",
    r"4. The fourth band indicates the tolerance or possible variation in percent of the indicated value. If the fourth band is absent, it implies a tolerance of \(\pm 20\%\)",
    img(6, 4, (405, 1219, 782, 1380), "a resistor with four bands marked first significant figure, second significant figure, decimal multiplier and tolerance"),
    img(6, 5, (170, 125, 580, 345), "the resistor between terminals a and b with its bands: green (5), violet (7), yellow (4) and gold (plus or minus 5)"),
    r"\(R = (7500 \pm 375)\ \Omega\)"))

q(7, "Motion in a Plane",
  p(r"A player kicks a football with an initial speed of 25 ms<sup>&minus;1</sup> at an angle of 45&deg; from the ground. What are the maximum height and the time taken by the football to reach at the highest point during motion? (Take g = 10 ms<sup>&minus;2</sup>)"),
  opts(r"\(h_{max}\) = 15.625 m  T = 1.77 s", r"\(h_{max}\) = 3.54 m  T = 0.125 s", r"\(h_{max}\) = 10 m  T = 2.5 s", r"\(h_{max}\) = 15.625 m  T = 3.54 s"),
  ["A"],
  p(r"\(\theta = 45^\circ\)",
    r"\(H = \frac{u^2\sin^2\theta}{2g} = \frac{(25)^2 \times \left(\frac{1}{2}\right)}{2 \times 10} = \frac{125}{8}\) m",
    r"and time \(t = \frac{T}{2}\)",
    r"\(= \frac{u\sin\theta}{g} = \frac{25\left(\frac{1}{\sqrt{2}}\right)}{10} = \frac{25}{10\sqrt{2}} = \frac{5}{2\sqrt{2}}\) s"))

q(8, "Wave Optics",
  p(r"The light waves from two coherent sources have same intensity \(I_1 = I_2 = I_0\). In interference pattern the intensity of light at minima is zero. What will be the intensity of light at maxima?"),
  opts(r"\(I_0\)", r"\(2\,I_0\)", r"\(4\,I_0\)", r"\(5\,I_0\)"),
  ["C"],
  p(r"\(I_{minimum} = 0\)",
    r"\(\left(\sqrt{I_1} - \sqrt{I_2}\right)^2 = 0\)",
    r"\(\Rightarrow I_1 = I_2\)",
    r"\(I_{max} = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = 4I_1\)"))

at(6)

q(9, "Motion in a Straight Line",
  p("Water drops are falling from a nozzle of a shower onto the floor from a height of 9.8 m. The drops fall at a regular interval of time. When the first drop strikes the floor, at that instant, the third drop begins to fall. Locate the position of second drop from the floor when the first drop strikes the floor."),
  opts("2.94 m", "4.18 m", "2.45 m", "7.35 m"),
  ["D"],
  p(img(9, 6, (170, 380, 445, 575), "three drops at one instant: drop (3) at the top, drop (2) at height H above the floor and drop (1) on the floor, with h = 9.8 m the height of the nozzle and h' the distance fallen by the second drop"),
    "For first drop.",
    r"\(h = \frac{1}{2}g(2n)^2\)",
    "For 2<sup>nd</sup> drop",
    r"\(h' = \frac{1}{2}g(n)^2\)",
    r"\(\frac{h}{h'} = \frac{4}{1}\)",
    r"\(h' = \frac{h}{4} = \frac{9.8}{4}\)",
    "so height of 2<sup>nd</sup> drop",
    r"\(H = h - h' = 9.8 - \frac{9.8}{4} = \frac{3}{4} \times 9.8 = 7.35\) m"))

q(10, "Electric Charges and Fields",
  p(r"Figure shows a rod AB, which is bent in a 120&deg; circular arc of radius R. A charge (&minus;Q) is uniformly distributed over rod AB. What is the electric field \(\vec{E}\) at the centre of curvature O?",
    img(10, 6, (520, 1115, 700, 1265), "a circular arc AB of radius R centred at O, subtending 120 degrees and lying to the right of O, symmetric about the x-axis (60 degrees above and 60 degrees below it); A is the upper end, B the lower end")),
  opts(r"\(\frac{3\sqrt{3}Q}{8\pi^2\varepsilon_0 R^2}(\hat{i})\)", r"\(\frac{3\sqrt{3}Q}{8\pi\varepsilon_0 R^2}(\hat{i})\)", r"\(\frac{3\sqrt{3}Q}{8\pi^2\varepsilon_0 R^2}(-\hat{i})\)", r"\(\frac{3\sqrt{3}Q}{16\pi^2\varepsilon_0 R^2}(\hat{i})\)"),
  ["A"],
  p(r"\(E = \frac{2k\lambda}{R}\sin\frac{\theta}{2}\,\hat{i}\)",
    r"\(= \frac{2k}{R}\left(\frac{Q}{2R\frac{\pi}{3}}\right)\sin 60^\circ\,\hat{i}\)",
    r"\(= \frac{3kQ}{\pi R^2}\frac{\sqrt{3}}{2}\,\hat{i}\)",
    r"\(= \frac{3\sqrt{3}}{2\pi}\frac{kQ}{R^2}\,\hat{i}\)"))

q(11, "Electromagnetic Waves",
  p("An antenna is mounted on a 400 m tall building. What will be the wavelength of signal that can be radiated effectively by the transmission tower upto a range of 44 km?"),
  opts("605 m", "302 m", "37.8 m", "75.6 m"),
  ["A"],
  p("h : height of antenna",
    r"\(\lambda\) = wavelength of signal",
    r"\(\lambda > h\)",
    r"\(\lambda > 400\) m"))

q(12, "Units and Measurement",
  p("Match List-I with List-II.",
    r"List - I: (a) \(R_H\) (Rydberg constant); (b) h (Planck's constant); (c) \(\mu_B\) (Magnetic field energy density); (d) \(\eta\) (coefficient of viscosity)",
    r"List - II: (i) kg m<sup>&minus;1</sup> s<sup>&minus;1</sup>; (ii) kg m<sup>2</sup> s<sup>&minus;1</sup>; (iii) m<sup>&minus;1</sup>; (iv) kg m<sup>&minus;1</sup> s<sup>&minus;2</sup>",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a) &ndash; (iv), (b) &ndash; (ii), (c) &ndash; (i), (d) &ndash; (iii)",
       "(a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (i)",
       "(a) &ndash; (iii), (b) &ndash; (ii), (c) &ndash; (iv), (d) &ndash; (i)",
       "(a) &ndash; (iii), (b) &ndash; (ii), (c) &ndash; (i), (d) &ndash; (iv)"),
  ["C"],
  None)

at(8)

q(13, "Electrostatic Potential and Capacitance",
  p(r"Three capacitors \(C_1 = 2\ \mu\)F, \(C_2 = 6\ \mu\)F and \(C_3 = 12\ \mu\)F are connected as shown in figure. Find the ratio of the charges on capacitors \(C_1\), \(C_2\) and \(C_3\) respectively",
    img(13, 8, (484, 268, 710, 425), "a battery V connected across points A and B; between A and B, capacitor C1 is in one branch and, in a parallel branch, capacitors C2 and C3 are in series with a junction D between them")),
  opts("3 : 4 : 4", "2 : 3 : 3", "2 : 1 : 1", "1 : 2 : 2"),
  ["D"],
  p(r"\(C_{eq} = C_1 + \frac{C_2C_3}{C_2 + C_3}\)",
    r"\(C_{eq} = 2 + \frac{6 \times 12}{6 + 12} = 6\) F",
    "then",
    r"\(\frac{Q_{C_1}}{Q_{C_2}} = \frac{C_1V}{\frac{C_2C_3}{C_2 + C_3}V} = \frac{2 \times (6 + 12)}{6 \times 12} = \frac{1}{2}\)",
    r"\(Q_{C_2} = Q_{C_3}\)"))

q(14, "Units and Measurement",
  p("If force (F), length (L) and time (T) are taken as the fundamental quantities. Then what will be the dimension of density:"),
  opts(r"[FL<sup>&minus;4</sup> T<sup>2</sup>]", r"[FL<sup>&minus;3</sup> T<sup>3</sup>]", r"[FL<sup>&minus;3</sup> T<sup>2</sup>]", r"[FL<sup>&minus;5</sup> T<sup>2</sup>]"),
  ["A"],
  p(r"\(d \propto F^a L^b T^c\)",
    r"\([M L^{-3}] = [M L T^{-2}]^a [L^b] [T^c]\)",
    r"\(= [M^a L^{a+b} T^{-2a+c}]\)",
    "comparing :",
    r"\(a = 1\) &hellip;..(i)",
    r"\(a + b = -3\) &hellip;..(ii)",
    r"\(-2a + c = 0\) &hellip;..(iii)",
    r"\(c = 2\); \(b = -4\); \(\therefore\) \([d] = [F L^{-4} T^2]\) Ans."))

at(9)

q(15, "Gravitation",
  p("A mass of 50 kg is placed at the centre of a uniform spherical shell of mass 100 kg and radius 50 m. If the gravitational potential at a point, 25 m from the centre is V kg/m. The value of V is:"),
  opts("+ 2 G", "&minus; 20 G", "&minus; 4 G", "&minus; 60 G"),
  ["C"],
  p(img(15, 9, (170, 365, 490, 665), "a spherical shell of mass 100 kg and radius 50 m with a 50 kg mass at its centre and a point P at 25 m from the centre, inside the shell"),
    r"\(V_P = -\frac{G(100)}{50} - \frac{G(50)}{25}\)",
    r"\(= -4G\)"))

q(16, "Moving Charges and Magnetism",
  p(r"A coaxial cable consists of an inner wire of radius 'a' surrounded by an outer shell of inner and outer radii 'b' and 'c' respectively. The inner wire carries an electric current \(i_0\), which is distributed uniformly across cross-sectional area. The outer shell carries an equal current in opposite direction and distributed uniformly. What will be the ratio of the magnetic field at a distance x from the axis when (i) x &lt; a and (ii) a &lt; x &lt; b?"),
  opts(r"\(\frac{a^2}{x^2}\)", r"\(\frac{b^2 - a^2}{x^2}\)", r"\(\frac{x^2}{b^2 - a^2}\)", r"\(\frac{x^2}{a^2}\)"),
  ["D"],
  p(r"\(B_1 \times 2\pi(x) = \frac{\mu_0 I_0 (x)^2}{a^2}\)",
    r"\(B_2 \times 2\pi(x) = \mu_0 I_0\)",
    r"\(\frac{B_1}{B_2} = \frac{x^2}{a^2}\)"))

at(10)

q(17, "Laws of Motion",
  p(r"The boxes of masses 2 kg and 8 kg are connected by a massless string passing over smooth pulleys. Calculate the time taken by box of mass 8 kg to strike the ground starting from rest. (use g = 10 m/s<sup>2</sup>):",
    img(17, 10, (505, 270, 690, 495), "an 8 kg box hanging from a movable pulley and a 2 kg box on the ground, joined by a string over a fixed pulley at the ceiling; the 8 kg box is 20 cm above the ground")),
  opts("0.25 s", "0.34 s", "0.2 s", "0.4 s"),
  ["D"],
  p(img(17, 10, (168, 592, 335, 842), "free-body diagram: the 8 kg box hangs from a movable pulley with tension 2T upward and accelerates down with a; the 2 kg box has tension T upward and accelerates up with 2a; the 8 kg box is 20 m above the ground"),
    r"\(8g - 2T = 8a\)",
    r"\(T - 2g = 4a\)",
    r"\(4g = 16a \Rightarrow a = \frac{5}{2}\) m/s<sup>2</sup>",
    r"Thus, \(s = ut + \frac{1}{2}at^2\)",
    r"\(0.2 = 0 + \frac{1}{2} \times \frac{5}{2} \times t^2\)",
    r"\(t = 0.4\) s"),
  note="The question gives the height as 20 cm, and the working uses 0.2 m, but the working's diagram labels it 20 m; typed as printed. The answer is not affected.")

q(18, "Thermal Properties of Matter",
  p(r"The height of victoria falls is 63 m. What is the difference in temperature of water at the top and at the bottom of fall? [Given 1 cal = 4.2J and specific heat of water = 1 cal g<sup>&minus;1</sup> &deg;C<sup>&minus;1</sup>]"),
  opts(r"14.76 &deg;C", r"1.476 &deg;C", r"0.147 &deg;C", r"0.014&deg;C"),
  ["C"],
  p(r"\(mgh = ms\Delta\theta\)",
    r"\(g \times 63 = \Delta\theta \times 4.2 \times 10^3\)",
    r"\(\Delta\theta = 0.147^\circ\mathrm{C}\)"))

at(11)

q(19, "System of Particles and Rotational Motion",
  p(r"Two discs have moments of inertia \(I_1\) and \(I_2\) about their respective axes perpendicular to the plane and passing through the centre. They are rotating with angular speeds, \(\omega_1\) and \(\omega_2\) respectively and are brought into contact face to face with their axes of rotation coaxial. The loss in kinetic energy of the system in the process is given by:"),
  opts(r"\(\frac{I_1I_2}{(I_1 + I_2)}(\omega_1 - \omega_2)^2\)", r"\(\frac{(\omega_1 - \omega_2)^2}{2(I_1 + I_2)}\)", r"\(\frac{I_1I_2}{2(I_1 + I_2)}(\omega_1 - \omega_2)^2\)", r"\(\frac{(I_1 - I_2)^2\omega_1\omega_2}{2(I_1 + I_2)}\)"),
  ["C"],
  p("Angular momentum conservation",
    r"\(I_1\omega_1 - I_2\omega_2 = (I_1 + I_2)\omega\)",
    r"\(\omega = \frac{I_1\omega_1 - I_2\omega_2}{I_1 + I_2}\)",
    r"\(\text{Loss} = \frac{1}{2}I_1\omega_1^2 + \frac{1}{2}I_2\omega_2^2 - \frac{1}{2}(I_1 + I_2)\omega^2\)",
    r"\(= \frac{1}{2}I_1\omega_1^2 + \frac{1}{2}I_2\omega_2^2 - \frac{1}{2}(I_1 + I_2)\left(\frac{I_1\omega_1 - I_2\omega_2}{I_1 + I_2}\right)^2\)",
    r"\(= \frac{1}{2}\frac{I_1I_2}{(I_1 + I_2)}(\omega_1 - \omega_2)^2\)",
    r"\(E_i - E_f = \frac{I_1I_2(\omega_1 - \omega_2)^2}{2(I_1 + I_2)}\)"))

q(20, "Ray Optics and Optical Instruments",
  p(r"Curved surfaces of a plano-convex lens of refractive index \(\mu_1\) and a plano-concave lens of refractive index \(\mu_2\) have equal radius of curvature as shown in figure. Find the ratio of radius of curvature to the focal length of the combined lenses",
    img(20, 11, (553, 940, 640, 1080), "a plano-convex lens of index mu1 (curved surface on the left) in contact with a plano-concave lens of index mu2, their curved surfaces fitting together, forming a rectangle with flat outer faces")),
  opts(r"\(\frac{1}{\mu_2 - \mu_1}\)", r"\(\frac{1}{\mu_1 - \mu_2}\)", r"\(\mu_2 - \mu_1\)", r"\(\mu_1 - \mu_2\)"),
  ["D"],
  p(r"\(\frac{1}{f_1} = (\mu_1 - 1)\left[\frac{1}{R}\right]\)",
    r"\(\frac{1}{f_2} = (\mu_2 - 1)\left[\frac{1}{-R}\right] \Rightarrow \frac{1}{f_{eq}} = \frac{1}{f_1} + \frac{1}{f_2} = \frac{(\mu_1 - 1)}{R} - \frac{(\mu_2 - 1)}{R}\)",
    r"\(\frac{1}{f_{eq}} = \frac{(\mu_1 - \mu_2)}{R} \Rightarrow \frac{R}{f_{eq}} = \mu_1 - \mu_2\) Ans."))

at(12)

q(21, "Thermodynamics",
  p(r"A heat engine operates between a cold reservoir at temperature \(T_2 = 400\) K and a hot reservoir at temperature \(T_1\). It takes 300 J of heat from the hot reservoir and delivers 240 J of heat to the cold reservoir in a cycle. The minimum temperature of the hot reservoir has to be&hellip;&hellip;&hellip;&hellip;K."),
  [], {"value": 500, "tolerance": 0},
  p(r"\(\eta = \frac{W}{Q_H} = 1 - \frac{T_L}{T_H}\)",
    r"\(\frac{60}{300} = 1 - \frac{400}{T_H}\)",
    r"\(T_H = 500\) K"),
  note=NUM)

q(22, "Mechanical Properties of Solids",
  p(r"Wires \(W_1\) and \(W_2\) are made of same material having the breaking stress of \(1.25 \times 10^9\) N/m<sup>2</sup>. \(W_1\) and \(W_2\) have cross-sectional area of \(8 \times 10^{-7}\) m<sup>2</sup> and \(4 \times 10^{-7}\) m<sup>2</sup>, respectively. Masses of 20 kg and 10 kg hang from them as shown in the figure. The maximum mass that can be placed in the pan without breaming the wires is___________kg (Use g = 10 m/s<sup>2</sup>)",
    img(22, 12, (520, 962, 672, 1165), "wire W1 hangs from the ceiling and carries a 20 kg mass; wire W2 hangs below that mass and carries a 10 kg mass, below which hangs a pan")),
  [], {"value": 40, "tolerance": 0},
  p(r"\(F_{1max} = \text{stress} \times \text{area}\)",
    r"\(= 1.25 \times 8 \times 10^2 = 1000\) N",
    r"\(F_{2max} = 500\) N",
    r"\(F_{2max} = (10 + M)g = 500\) N",
    r"\(M = 40\) kg"),
  note=NUM)

at(13)

q(23, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A zener diode of power rating 2 W is to be used as a voltage regulator. If the zener diode has a breakdown of 10 V and it has to regulate voltage fluctuated between 6 V and 14 V, the value of \(R_S\) for safe operation should be_________\(\Omega\).",
    img(23, 13, (480, 322, 710, 440), "a zener diode regulator: a series resistor R_S on the top line from the unregulated voltage input, and a zener diode connected across the lines at the regulated voltage output")),
  [], {"value": 20, "tolerance": 0},
  p(r"For diode \(P = Vi\)",
    r"\(i = \frac{P}{V} = \frac{2}{10} = 0.2\) mA",
    r"Now for \(V_S = 14\) V",
    r"Voltage drop across \(R_L = 14 - 10 = 4\) V",
    r"Thus, \(V = iR_s\)",
    r"\(R_L = \frac{4}{0.2 \times 10^{-3}} = 20\) m\(\Omega\)"),
  note=NUM + " The working prints the current as 0.2 mA (it is 0.2 A) and the resistance as 20 m\\(\\Omega\\) (it is 20 \\(\\Omega\\)); typed as printed. The printed answer 20 is correct for 4 V / 0.2 A.")

q(24, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave with frequency of 30 MHz travels in free space. At particular point in space and time, electric field is 6 V/m. The magnetic field at this point will be \(x \times 10^{-8}\) T. The value of x is______."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(B = \frac{E}{C} = \frac{6}{3 \times 10^8} = 2 \times 10^{-8}\) T"),
  note=NUM)

q(25, "Oscillations",
  p(r"Two simple harmonic motion, are represented by the equations",
    r"\(y_1 = 10\sin\left(3\pi t + \frac{\pi}{3}\right)\);  \(y_2 = 5\left(\sin 3\pi t + \sqrt{3}\cos 3\pi t\right)\)",
    r"Ratio of amplitude of \(y_1\) to \(y_2\) = x : 1. The value of x is____________"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(y_1 = 10\sin\left(3\pi t + \frac{\pi}{3}\right)\)",
    r"\(y_2 = 5\left[\sin 3\pi t + \sqrt{3}\cos \pi t\right]\)",
    r"\(y_2 = 10\sin\left(3\pi t + \frac{\pi}{3}\right) \Rightarrow \frac{A_2}{A_1} = \frac{10}{10} = 1\)"),
  note=NUM + " The working prints \\(\\cos\\pi t\\) where the question has \\(\\cos 3\\pi t\\); typed as printed. The answer is not affected.")

at(14)

q(26, "Work, Energy and Power",
  p(r"A bullet of 10 g, moving with velocity v, collides head-on with the stationary bob of a pendulum and recoils with velocity 100 m/s. The length of the pendulum is 0.5 m and mass of the bob is 1 kg. The minimum value of v = ________m/s so that the pendulum describes a circle. (Assume the string to be inextensible and g = 10 m/s<sup>2</sup>)",
    img(26, 14, (480, 345, 710, 480), "a 10 g bullet moving with velocity v towards a 1 kg pendulum bob hanging on a string of length 0.5 m")),
  [], {"value": 400, "tolerance": 0},
  p(r"Final velocity of system (bullet + mass) should be \(= \sqrt{5gR}\)",
    r"Now \(M\sqrt{5gR} = m(v + 100)\)",
    r"thus \(v = \frac{M}{m}\sqrt{5gr} - 100 = 500 - 100 = 400\) m/s",
    r"\(v = 400\) m/s"),
  note=NUM)

q(27, "Waves",
  p(r"A tuning fork is vibrating at 250 Hz. The length of the shortest closed organ pipe that will resonate with the tuning fork will be______cm. (Take speed of sound in air as 340 ms<sup>&minus;1</sup>)"),
  [], {"value": 34, "tolerance": 0},
  p("For closed organ pipe",
    r"\(F_{n=0} = (2n + 1)\frac{v}{4\ell}\)",
    r"for minimum length, \(n = 0\)",
    r"\(f_0 = \frac{v}{4\ell}\)",
    r"\(\Rightarrow \ell = \frac{v}{4f_0}\)",
    r"\(= \frac{340}{4 \times 250} = 34\) cm"),
  note=NUM + "")

q(28, "Alternating Current",
  p(r"An ac circuit has an inductor and a resistor of resistance R in series, such that \(X_L = 3R\). Now, a capacitor is added in series such that \(X_C = 2R\). the ratio of new power factor with the old power factor of the circuit is \(\sqrt{5}\) : x. The value of x is____"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(PF_{initial} = \frac{R}{\sqrt{9R^2 + R^2}} = \frac{1}{\sqrt{10}}\)",
    r"\(PF_{final} = \frac{R}{\sqrt{(3-2)^2R^2 + R^2}} = \frac{1}{\sqrt{2}}\)",
    r"\(\frac{PF_{final}}{PF_{initial}} = \sqrt{5}\)"),
  note=NUM)

at(15)

q(29, "Current Electricity",
  p(r"The ratio of the equivalent resistance of the network (shown in figure) between the points a and b when switch is open and switch is closed is x : 8. The value of x is______",
    img(29, 15, (405, 528, 790, 652), "a network between points a and b: the top branch has resistors R and 2R in series, the bottom branch has 2R and R in series, and a switch S joins the midpoints of the two branches")),
  [], {"value": 9, "tolerance": 0},
  p("When switch is closed",
    r"\(R_1 = \frac{2R}{3} + \frac{2R}{3} = \frac{4R}{3}\)",
    r"When open \(R_2 = \frac{3R \cdot 3R}{3R + 3R} = \frac{3R}{2}\)",
    r"\(\frac{R_1}{R_2} = \frac{4R}{3} \times \frac{2}{3R} = \frac{8}{9} = \frac{8}{x}\)"),
  note=NUM)

q(30, "Atoms",
  p(r"X different wavelength may be observed in the spectrum from a hydrogen sample if the atoms are excited to states with principal quantum number n = 6 ? The value of X is ________"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(^6C_2 = 15\)"),
  note=NUM)

paper.save()
