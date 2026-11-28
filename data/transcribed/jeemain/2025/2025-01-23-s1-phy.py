"""23 Jan 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Refer to the circuit diagram given the figure, which of the following observations are correct?",
    r"(A) Total resistance of circuit is 6 Ω",
    "(B) Current in Ammeter is 1A",
    "(C) Potential across AB is 4 Volts",
    "(D) Potential across CD is 4 Volts",
    r"(E) Total resistance of the circuit is 8 Ω",
    "Choose the correct answer from the options given below:",
    img(26, 2, (470, 345, 735, 650), "6 V cell with an ammeter, 4 Ω between C and D, then from D a 4 Ω resistor to B in parallel with a diode D to A in series with a 4 Ω resistor A to B")),
  opts("A, C and D only", "B, C and E only", "A, B and D only", "A, B and C only"),
  ["C"],
  p(r"\(R_{eq} = 4 + \frac{4 \times 4}{4 + 4} = 6\ \Omega\)",
    r"\(V = iR\)",
    r"\(6 = i \times 6 \Rightarrow i = 1\) A",
    r"\(V_{AB} = iR = 1 \times 2 = 2\) volt",
    r"\(V_{CD} = 1 \times 4 = 4\) volt"))

q(27, "Units and Measurement",
  p(r"The electric flux is \(\phi = \alpha\sigma + \beta\lambda\) where \(\lambda\) and \(\sigma\) are linear and surface charge density, respectively. \(\left(\frac{\alpha}{\beta}\right)\) represents"),
  opts("electric field", "displacement", "area", "charge"),
  ["B"],
  p(r"\(\phi = \alpha\sigma\)",
    r"\(EA = \alpha \times \frac{q}{A}\)",
    r"\(\alpha = \frac{EA^2}{q}\)",
    r"\(\phi = \beta\lambda\)",
    r"\(EA = \beta \times \frac{q}{\ell}\)",
    r"\(\beta = \frac{EA\ell}{q}\), \(\frac{\alpha}{\beta} = \frac{EA^2}{q} \times \frac{q}{EA\ell} = \ell\)",
    "= displacement"))

at(3)

q(28, "System of Particles and Rotational Motion",
  p("Consider a circular disc of radius 20 cm with centre located at the origin. A circular hole of radius 5 cm is cut from this disc in such a way that the edge of the hole touches the edge of the disc. The distance of centre of mass of residual or remaining disc from the origin will be:"),
  opts("2.0 cm", "1.5 cm", "0.5 cm", "1.0 cm"),
  ["D"],
  p(r"\(x_{cm} = \frac{A_1x_1 - A_2x_2}{A_1 - A_2}\)",
    img(28, 3, (175, 295, 470, 530), "disc of radius 20 with a hole of radius 5 cm touching its edge"),
    r"\(A_1 = \pi \times 20^2\), \(x_1 = 0\)",
    r"\(A_2 = \pi \times 5^2\), \(x_2 = +15\)",
    r"\(x_{cm} = \frac{0 - \pi \times 5^2 \times 15}{\pi \times 20^2 - \pi \times 5^2} = -1\)",
    r"\(|x_{cm}| = 1\) cm"))

q(29, "Ray Optics and Optical Instruments",
  p(r"Given a thin convex lens (refractive index \(\mu_2\)), kept in a liquid (refractive index \(\mu_1\), \(\mu_1 \lt \mu_2\)) having radii of curvatures \(|R_1|\) and \(|R_2|\). Its second surface is silver polished. Where should an object be placed on the optic axis so that a real and inverted image is formed at the same place?"),
  opts(r"\(\frac{\mu_1 |R_1| \cdot |R_2|}{\mu_2(|R_1| + |R_2|) - \mu_1 |R_2|}\)",
       r"\(\frac{\mu_1 |R_1| \cdot |R_2|}{\mu_2(|R_1| + |R_2|) - \mu_1 |R_1|}\)",
       r"\(\frac{(\mu_2 + \mu_1)|R_1|}{(\mu_2 - \mu_1)}\)",
       r"\(\frac{\mu_1 |R_1| \cdot |R_2|}{\mu_2(2|R_1| + |R_2|) - \mu_1\sqrt{|R_1| \cdot |R_2|}}\)"),
  ["A"],
  p(r"\(\frac{1}{f_L} = \left(\frac{\mu_2}{\mu_1} - 1\right)\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\)",
    r"\(f_m = -\frac{R_2}{2}\)",
    r"\(\frac{1}{F_m} = \frac{1}{f_m} - \frac{2}{f_L}\)",
    r"\(x = -2F_m\)",
    r"\(x = \frac{\mu_1 R_1 R_2}{\mu_2(R_1 + R_2) - \mu_1 R_2}\)"))

at(4)

q(30, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass 'm' and radius 'r' is allowed to roll without slipping from the highest point of an inclined plane of length 'L' and makes an angle \(30^\circ\) with the horizontal. The speed of the particle at the bottom of the plane is \(v_1\). If the angle of inclination is increased to \(45^\circ\) while keeping L constant. Then the new speed of the sphere at the bottom of the plane is \(v_2\). The ratio \(v_1^2 : v_2^2\) is:"),
  opts(r"\(1 : \sqrt{3}\)", "1 : 2", "1 : 3", r"\(1 : \sqrt{2}\)"),
  ["D"],
  p(r"\(a = \frac{g\sin\theta}{1 + \frac{I}{mR^2}}\)",
    r"\(a_1 = \frac{g \times \sin 30^\circ}{1 + \frac{2/3\, mR^2}{mR^2}} = \frac{g/2}{5/3} = \frac{3g}{10}\)",
    r"\(a_2 = \frac{g\sin 45^\circ}{1 + \frac{2/3\, mR^2}{mR^2}} = \frac{g/\sqrt{2}}{5/3} = \frac{3g}{5\sqrt{2}}\)",
    r"\(\frac{v_1^2}{v_2^2} = \frac{2 \times a_1 \times L}{2a_2 \times L} = \frac{3g/10}{3g/5\sqrt{2}} = \frac{5\sqrt{2}}{10} = \frac{1}{\sqrt{2}}\)"),
  note="The source's working uses I = (2/3)mR² (a hollow sphere); for the solid sphere I = (2/5)mR². The factor cancels in the ratio, so v₁² : v₂² = sin 30° : sin 45° = 1 : √2 either way.")

q(31, "Electrostatic Potential and Capacitance",
  p("Identify the valid statements relevant to the given circuit at the instant when the key is closed.",
    img(31, 4, (170, 655, 595, 800), "air capacitor with plates A and B in series with resistor R, a key and a 5 V cell"),
    "(A) There will be no current through resistor R.",
    "(B) There will be maximum current in the connecting wires.",
    "(C) Potential difference between the capacitor plates A and B is minimum",
    "(D) Charge on the capacitor plates is minimum",
    "Choose the correct answer from the options given below:"),
  opts("A, B, D Only", "B, C, D Only", "A, C Only", "C, D Only"),
  ["B"],
  p(r"Just after t = 0, capacitor behaves as zero resistance wire, so \(V_c = 0\), \(q = 0\)",
    img(31, 4, (175, 1060, 450, 1220), "equivalent circuit: resistor directly across the 5 V cell"),
    r"\(i = \frac{E}{R} =\) maximum"))

at(5)

q(32, "Electric Charges and Fields",
  p("A point particle of charge Q is located at P along the axis of an electric dipole 1 at a distance r as shown in the figure. The point P is also on the equatorial plane of a second electric dipole 2 at a distance r. The dipoles are made of opposite charge q separated by a distance 2a. For the charge particle at P not to experience any net force, which of the following correctly describes the situation?",
    img(32, 5, (490, 214, 700, 430), "dipole 1 (+q, −q, separation 2a) with its centre at distance r from P along its axis; dipole 2 (+q, −q, separation 2a) with its centre at distance r below P on its perpendicular bisector")),
  opts(r"\(\frac{a}{r} \sim 20\)", r"\(\frac{a}{r} \sim 3\)", r"\(\frac{a}{r} \sim 0.5\)", r"\(\frac{a}{r} \sim 10\)"),
  ["B"],
  p(r"\(E_1 = \frac{Kq}{(r-a)^2} - \frac{Kq}{(r+a)^2} = \frac{Kq}{r^2\left(1 - \frac{a}{r}\right)^2} - \frac{Kq}{r^2\left(1 + \frac{a}{r}\right)^2}\)",
    r"\(E_0 = \frac{Kq}{r^2}\) (Let)",
    r"\(E_1 = \frac{E_0}{\left(1 - \frac{a}{r}\right)^2} - \frac{E_0}{\left(1 + \frac{a}{r}\right)^2} =\) Electric field on axis",
    r"\(= \frac{E_0\left\lbrace\frac{2a}{r} \times 2\right\rbrace}{\left(1 - \frac{a^2}{r^2}\right)^2} = \frac{4\frac{a}{r}E_0}{\left(1 - \frac{a^2}{r^2}\right)^2}\)",
    r"\(E_2 = \frac{2Kqa}{r^3\left(1 + \frac{a^2}{r^2}\right)^{3/2}} = \frac{2E_0\frac{a}{r}}{\left(1 + \frac{a^2}{r^2}\right)^{3/2}}\)",
    r"For any value of \(\frac{a}{r}\), \(E_1 > E_2\), so resultant electric field cannot be zero.",
    "Bonus"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance's working uses the far-axis formula for dipole 1, valid only for a < r. For a > r, P lies between the charges of dipole 1, its field is Kq[1/(a−r)² + 1/(a+r)²], and equating it to dipole 2's field gives (x² − 1)² = 2(1 + x²)^(3/2), x = a/r ≈ 3, which supports NTA's option 2.")

at(6)

q(33, "Electromagnetic Waves",
  p(r"The electric field of an electromagnetic wave in free space is:",
    r"\(\vec{E} = 57\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\,(4\hat{i} - 3\hat{j})\) N/C.",
    "The associated magnetic field in Tesla is:"),
  opts(r"\(\vec{B} = -\frac{57}{3 \times 10^8}\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\,(5\hat{k})\)",
       r"\(\vec{B} = \frac{57}{3 \times 10^8}\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\,(\hat{k})\)",
       r"\(\vec{B} = \frac{57}{3 \times 10^8}\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\,(5\hat{k})\)",
       r"\(\vec{B} = -\frac{57}{3 \times 10^8}\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\,(\hat{k})\)"),
  ["A"],
  p(r"\(\hat{v} = \frac{3\hat{i} + 4\hat{j}}{5}\)",
    r"\(\hat{E} = \frac{4\hat{i} - 3\hat{j}}{5}\)",
    img(33, 6, (175, 575, 410, 790), "x-y axes with v along (3, 4) and E along (4, −3), at right angles"),
    r"\(\hat{E} \perp \hat{v}\)",
    r"\(\hat{v} \parallel \vec{E} \times \vec{B}\)",
    r"so \(\vec{B}\) is in negative z-direction",
    r"\(E_0 = 57 \times 5\)",
    r"\(c = 3 \times 10^8\) m/s",
    r"\(E_0 = cB_0\)",
    r"\(B_0 = \frac{57 \times 5}{3 \times 10^8}\)",
    r"So \(\vec{B} = (-\hat{k})\,B_0\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\)",
    r"\(= (-\hat{k}) \times \frac{57 \times 5}{3 \times 10^8}\cos[7.5 \times 10^6 t - 5 \times 10^{-3}(3x + 4y)]\)"))

q(34, "Moving Charges and Magnetism",
  p("Consider a moving coil galvanometer (MCG):",
    r"(A) The torsional constant in moving coil galvanometer has dimensions \([\mathrm{ML^2T^{-2}}]\)",
    "(B) Increasing the current sensitivity may not necessarily increase the voltage sensitivity.",
    "(C) If we increase number of turns (N) to its double (2N), then the voltage sensitivity doubles.",
    "(D) MCG can be converted into an ammeter by introducing a shunt resistance of large value in parallel with galvanometer.",
    "(E) Current sensitivity of MCG depends inversely on number of turns of coil.",
    "Choose the correct answer from the options given below:"),
  opts("A, D only", "A, B only", "B, D, E only", "A, B, E only"),
  ["B"],
  p("(A)",
    r"\(\tau = c\theta\)",
    r"\(\theta = 1\)",
    r"\(\tau = \mathrm{ML^2T^{-2}} = c\)",
    "(B)",
    r"\(\text{CS} = \frac{\text{No. of div.}}{i_g}\)",
    r"\(\text{VS} = \frac{\text{No. of div.}}{i_g \times R_g}\)",
    r"\(\text{VS} = \frac{\text{CS}}{R_g}\)",
    r"\(R_g\) may change, so option B true.",
    "(C)",
    r"N to 2N then \(R_g\) will also double, so VS remains constant."))

at(7)

q(35, "Ray Optics and Optical Instruments",
  p("What is the lateral shift of a ray refracted through a parallel-sided glass slab of thickness 'h' in terms of the angle of incidence 'i' and angle of refraction 'r', if the glass slab is placed in air medium?"),
  opts(r"\(\frac{h\sin(i - r)}{\cos r}\)", r"\(\frac{h\cos(i - r)}{\sin r}\)", "h", r"\(\frac{h\tan(i - r)}{\tan r}\)"),
  ["A"],
  p(r"\(\Delta x = \frac{t\sin(i - r)}{\cos r}\)",
    "Refer theory notes. Standard result"))

q(36, "Units and Measurement",
  p(r"The position of a particle moving on x-axis is given by \(x(t) = A\sin t + B\cos^2 t + Ct^2 + D\), where t is time. The dimension of \(\frac{ABC}{D}\) is:"),
  opts(r"\(\mathrm{L^3T^{-2}}\)", r"\(\mathrm{L^2T^{-2}}\)", r"\(\mathrm{L^2}\)", "L"),
  ["B"],
  p(r"Dimension \(\rightarrow\) A \(\rightarrow\) [L]",
    r"Dimension \(\rightarrow\) B \(\rightarrow\) [L]",
    r"\(C[\mathrm{T^2}] = [\mathrm{L}]\)",
    r"Dimension \(\rightarrow\) C \(\rightarrow\) \([\mathrm{LT^{-2}}]\)",
    r"Dimension \(\rightarrow\) D \(\rightarrow\) [L]",
    r"So, \(\frac{ABC}{D} \Rightarrow \frac{[\mathrm{L}][\mathrm{L}][\mathrm{LT^{-2}}]}{[\mathrm{L}]}\)",
    r"Dimension \(= [\mathrm{L^2T^{-2}}]\)"))

at(8)

q(37, "Mechanical Properties of Fluids",
  p("Given below are two statements:",
    "<strong>Statement-I:</strong> The hot water flows faster than cold water.",
    "<strong>Statement-II:</strong> Soap water has higher surface tension as compared to fresh water.",
    "In the light of above statements, choose the correct answer from the options given below"),
  opts("Statement-I is false but Statement-II is true", "Statement-I is true but Statement-II is false",
       "Both Statement-I and Statement-II are false", "Both Statement-I and Statement-II are true"),
  ["B"],
  p("(1) Hot water viscosity is less so it can flow easily (True)",
    "(2) Soap is less soluble in water so surface tension decreases. (False)"))

q(38, "Thermal Properties of Matter",
  p(r"A gun fires a lead bullet of temperature 300 K into a wooden block. The bullet having melting temperature of 600 K penetrates into the block and melts down. If the total heat required for the process is 625 J, then the mass of the bullet is ______ grams.",
    r"(Latent heat of fusion of lead \(= 2.5 \times 10^4\) J kg\(^{-1}\) and specific heat capacity of lead \(= 125\) J kg\(^{-1}\) K\(^{-1}\))"),
  opts("15", "10", "5", "20"),
  ["B"],
  p("Loss in kinetic energy of bullet = heat energy",
    r"\(\Delta Q = ms\Delta\theta + mL\)",
    r"\(m = \frac{\Delta Q}{L + s\Delta\theta} = \frac{625}{2.5 \times 10^4 + 125 \times 300}\) kg",
    r"\(= 10 \times 10^{-3}\) kg \(= 10\) g"))

q(39, "Dual Nature of Radiation and Matter",
  p(r"A sub-atomic particle of mass \(10^{-30}\) kg is moving with a velocity \(2.21 \times 10^6\) m/s. Under the matter wave consideration, the particle will behave closely like ______. (\(h = 6.63 \times 10^{-34}\) J.s)"),
  opts("Gamma rays", "Visible radiation", "Infra-red radiation", "X-rays"),
  ["D"],
  p(r"\(\lambda = \frac{h}{mv} = \frac{6.63 \times 10^{-34}}{2.21 \times 10^6 \times 10^{-30}}\)",
    r"\(\lambda = 3 \times 10^{-10}\) m \(= 3\) Å",
    r"Range of X-rays \(\lambda = 0.1\) Å to 10 Å"))

q(40, "Ray Optics and Optical Instruments",
  p("A spherical surface of radius of curvature R, separates air from glass (refractive index = 1.5). The centre of curvature is in the glass medium. A point object 'O' placed in air on the optic axis of the surface, so that its real image is formed at 'I' inside glass. The line OI intersects the spherical surface at P and PO = PI. The distance PO equals to"),
  opts("3 R", "1.5 R", "5 R", "2 R"),
  ["C"],
  p(r"\(\frac{\mu_2}{v} - \frac{\mu_1}{u} = \frac{\mu_2 - \mu_1}{R}\)",
    r"\(\frac{1.5}{v} + \frac{1}{v} = \frac{0.5}{R}\)",
    r"\(\frac{2.5}{v} = \frac{0.5}{R}\)",
    r"\(v = 5R\)"))

at(9)

q(41, "Thermodynamics",
  p("Match the List-I with List-II",
    r"<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    r"<tr><td>(A)</td><td>Pressure varies inversely with volume of an ideal gas.</td><td>(I)</td><td>Adiabatic process</td></tr>"
    r"<tr><td>(B)</td><td>Heat absorbed goes partly to increase internal energy and partly to do work.</td><td>(II)</td><td>Isochoric process</td></tr>"
    r"<tr><td>(C)</td><td>Heat is neither absorbed nor released by a system.</td><td>(III)</td><td>Isothermal process</td></tr>"
    r"<tr><td>(D)</td><td>No work is done on or by gas.</td><td>(IV)</td><td>Isobaric process</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-II, D-IV", "A-I, B-IV, C-II, D-III", "A-III, B-IV, C-I, D-II", "A-III, B-I, C-IV, D-II"),
  ["C"],
  p(r"A \(\Rightarrow P \propto \frac{1}{V} \Rightarrow T =\) constant \(\Rightarrow\) isothermal",
    r"B \(\Rightarrow \Delta U \neq 0\), \(\Delta W \neq 0\): isobaric only in given list",
    r"C \(\Rightarrow \Delta Q = 0 \Rightarrow\) adiabatic",
    r"D \(\Rightarrow W = 0 \Rightarrow\) isochoric"))

q(42, "Electromagnetic Induction",
  p("Regarding self-inductance:",
    "(A) The self-inductance of the coil depends on its geometry.",
    "(B) Self-inductance does not depend on the permeability of the medium.",
    "(C) Self-induced e.m.f. opposes any change in the current in a circuit.",
    "(D) Self-inductance is electromagnetic analogue of mass in mechanics.",
    "(E) Work needs to be done against self-induced e.m.f. in establishing the current.",
    "Choose the correct answer from the options given below:"),
  opts("A, C, D, E only", "B, C, D, E only", "A, B, C, D only", "A, B, C, E only"),
  ["A"],
  p(r"Self-inductance \(= \mu_r\mu_0 n^2 A\ell\): \(\mu_r\mu_0\) depends on the medium and \(n^2A\ell\) on the geometry.",
    "So, it depends on geometry and medium."))

q(43, "Nuclei",
  p(r"A radioactive nucleus \(n_2\) has 3 times the decay constant as compared to the decay constant of another radioactive nucleus \(n_1\). If initial number of both nuclei are the same, what is the ratio of number of nuclei of \(n_2\) to the number of nuclei of \(n_1\), after one half-life of \(n_1\)?"),
  opts("1/4", "4", "8", "1/8"),
  ["A"],
  p(r"\(\lambda_2 = 3\lambda_1\), \(t = T_1\)",
    r"\(N = N_0e^{-\lambda t}\)",
    r"\(\frac{N_2}{N_1} = \frac{N_0e^{-\lambda_2 t}}{N_0e^{-\lambda_1 t}} = e^{-2\lambda_1 t} = e^{-2\frac{\ln 2}{T_1} \times T_1} = \frac{1}{4}\)"))

at(10)

q(44, "Motion in a Straight Line",
  p("The motion of an airplane is represented by velocity-time graph as shown below. The distance covered by airplane in the first 30.5 second is ______ km.",
    img(44, 10, (340, 170, 850, 450), "v-t graph: velocity rises linearly from 200 m/s at t = 0 to 400 m/s at t = 2 s, then stays at 400 m/s")),
  opts("12", "6", "9", "3"),
  ["A"],
  p(r"Distance \(= \int_0^{30.5} |\vec{v}|\,dt =\) Area under v-t graph with +ve sign.",
    img(44, 10, (420, 580, 780, 860), "the same graph with trapezium ABEF from t = 0 to 2 s and rectangle BCDE from t = 2 s to 30.5 s"),
    r"\(\Rightarrow\) Area (ABEF) + Area (BCDE)",
    r"\(\Rightarrow \frac{1}{2} \times (200 + 400) \times 2 + 400(30.5 - 2)\)",
    r"\(= 600 + \frac{400 \times 285}{10}\)",
    r"\(= 600 + 11400 = 12000\) m \(= 12\) km"))

q(45, "Oscillations",
  p(r"A light hollow cube of side length 10 cm and mass 10 g, is floating in water. It is pushed down and released to execute simple harmonic oscillations. The time period of oscillations is \(y\pi \times 10^{-2}\) s, where the value of y is:",
    r"(Acceleration due to gravity, \(g = 10\) m/s\(^2\), density of water \(= 10^3\) kg/m\(^3\))"),
  opts("6", "1", "2", "4"),
  ["C"],
  p(img(45, 11, (165, 140, 470, 385), "cube floating in water pushed down by x, restoring force upward"),
    r"\(F_{res} = -(V_{in})\rho_w g = -(Ax)\rho_w g\)",
    r"\(-(Ax)\rho_w g = ma = -m\omega^2 x\)",
    r"\(\omega^2 = \frac{A\rho_w g}{m}\)",
    r"\(\Rightarrow \omega = \frac{2\pi}{T} = \sqrt{\frac{A\rho_w g}{m}}\)",
    r"\(\Rightarrow T = 2\pi\sqrt{\frac{m}{A\rho_w g}}\)",
    r"\(\Rightarrow T = 2\pi\sqrt{\frac{10 \times 10^{-3}}{10 \times 10 \times 10^{-4} \times 10^3 \times 10}}\)",
    r"\(T = 2\pi\sqrt{\frac{10^{-3}}{10}} = 2\pi\sqrt{10^{-4}}\)",
    r"\(= 2\pi \times 10^{-2}\)"))

at(11)

q(46, "Work, Energy and Power",
  p(r"A force \(f = x^2y\hat{i} + y^2\hat{j}\) acts on a particle in a plane \(x + y = 10\). The work done by this force during a displacement from (0, 0) to (4 m, 2 m) is ______ Joule (round off to the nearest integer)"),
  [], {"value": 152, "tolerance": 0},
  p(r"\(W = \int F_x\,dx + F_y\,dy\)",
    r"\(= \int x^2y\,dx + y^2\,dy\)",
    r"\(= \int x^2(10 - x)\,dx + y^2\,dy\)",
    r"\(= \left(10\frac{x^3}{3} - \frac{x^4}{4} + \frac{y^3}{3}\right)_{(0,0)}^{(4,2)}\)",
    r"\(= 152\)"),
  status="NEEDS_REVIEW",
  note="Ill-posed as printed: neither (0, 0) nor (4, 2) lies on the line x + y = 10, and the force is not conservative, so the work depends on the path. The key 152 comes from substituting y = 10 − x in the x-integral only.")

at(12)

q(47, "Electromagnetic Induction",
  p(r"In the given circuit the sliding contact is pulled outwards such that electric current in the circuit changes at the rate of 8 A/s. At an instant when R is 12 Ω, the value of the current in the circuit will be ______ A.",
    img(47, 12, (440, 165, 750, 325), "12 V cell in series with a 3 H inductor and a rheostat R")),
  [], {"value": 3, "tolerance": 0},
  p("By KVL",
    r"\(E = V_L + V_R\)",
    r"\(E = L\frac{di}{dt} + iR\)",
    "Sliding contact pulled outward means resistance increases so current decreases.",
    r"\(\frac{di}{dt} = -8\) A/s",
    r"\(12 = 3 \times (-8) + i \times 12\)",
    r"\(i = 3\) A"))

q(48, "Thermodynamics",
  p(r"An ideal gas initially at \(0^\circ\)C temperature, is compressed suddenly to one fourth of its volume. If the ratio of specific heat at constant pressure to that at constant volume is 3/2, the change in temperature due to the thermodynamic process is ______ K."),
  [], {"value": 273, "tolerance": 0},
  p("Sudden process means adiabatic",
    r"\(TV^{\gamma - 1} =\) constant",
    r"\(T_2 = T_1\left(\frac{V_1}{V_2}\right)^{\gamma - 1} = 273 \times (4)^{\frac{3}{2} - 1} = 273 \times 2\) K",
    r"\(\Delta T = T_2 - T_1 = 273\) K"))

q(49, "Motion in a Plane",
  p(r"Two particles are located at equal distance from origin. The position vectors of those are represented by \(\vec{A} = 2\hat{i} + 3n\hat{j} + 2\hat{k}\) and \(\vec{B} = 2\hat{i} - 2\hat{j} + 4p\hat{k}\), respectively. If both the vectors are at right angle to each other, the value of \(n^{-1}\) is"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(|\vec{A}| = |\vec{B}|\)",
    r"\(2^2 + (3n)^2 + 2^2 = 2^2 + (-2)^2 + (4p)^2\)",
    r"\(\Rightarrow (3n)^2 = (4p)^2\)",
    r"\(\Rightarrow 3n = \pm 4p\) ......(1)",
    r"\(\vec{A} \cdot \vec{B} = 0\)",
    r"\(2 \times 2 + 3n(-2) + 2 \times 4p = 0\)",
    r"\(4 - 6n + 8p = 0\) ......(2)",
    "By solving (1) &amp; (2)",
    r"\(\Rightarrow n = \frac{1}{3}\)"))

at(13)

q(50, "Electric Charges and Fields",
  p(r"A positive ion A and a negative ion B has charges \(6.67 \times 10^{-19}\) C and \(9.6 \times 10^{-10}\) C, and masses \(19.2 \times 10^{-27}\) kg and \(9 \times 10^{-27}\) kg respectively. At an instant, the ions are separated by a certain distance r. At that instant the ratio of the magnitudes of electrostatic force to gravitational force is \(P \times 10^{-13}\), where the value of P is ______.",
    r"(Take \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\) Nm\(^2\)C\(^{-2}\) and universal gravitational constant as \(6.67 \times 10^{-11}\) Nm\(^2\) kg\(^{-2}\))"),
  [], {"value": 5e57, "tolerance": 0},
  p(r"\(\frac{F_e}{F_g} = \frac{Kq_1q_2}{G\frac{m_1m_2}{r^2}} \times \frac{1}{r^2} = \frac{Kq_1q_2}{Gm_1m_2}\)",
    r"\(= \frac{1}{2} \times 10^{55}\)"),
  status="DROPPED", key="NTA: bonus (marks to all), as quoted by Resonance",
  note="Bonus by NTA; not imported, because the misprinted data make the answer meaningless (and too large for GradeGo's numeric answer). With the data as printed F_e/F_g = 5 × 10^44, so P = 5 × 10^57 (the value stored); Resonance's working prints 1/2 × 10^55. The charge of B (9.6 × 10^-10 C) is presumably a misprint.")

paper.save()
