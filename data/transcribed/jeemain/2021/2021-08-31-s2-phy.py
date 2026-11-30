"""31 Aug 2021 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-31-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF numbers the numerical-value questions 1 to 10 again after the single-choice questions 1 to 20; they are numbered 21 to 30 here."

at(2)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"If \(V_A\) and \(V_B\) are the input voltages (either 5V or 0 V) and \(V_0\) is the output voltage then the two gates represented in the following circuits (A) and (B) are :",
    img(1, 2, (335, 375, 860, 615), "circuit (A): inputs V_A and V_B each through a diode (D1, D2) to a common output V_o with a 1 kilo-ohm resistor to ground; circuit (B): an npn transistor with beta = 150, base resistor R_B = 100 kilo-ohm from input V_B, collector resistor R_C = 1 kilo-ohm to V = 5 V, and the output V_o taken at the collector")),
  opts("AND and NOT Gate", "OR and NOT Gate", "AND and OR Gate", "NAND and NOR Gate"),
  ["B"],
  p("OR and NOT"))

q(2, "Thermal Properties of Matter",
  p(r"Two thin metallic spherical shells of radii \(r_1\) and \(r_2\) (\(r_1 \lt r_2\)) are placed their centres coinciding. A material of thermal conductivity K is filled in the space between the shells. The inner shell is maintained at temperature \(\theta_1\) and the outer shell at temperature \(\theta_2\) (\(\theta_1 \lt \theta_2\)). The rate at which heat flows radially through the material is :"),
  opts(r"\(\frac{K(\theta_2 - \theta_1)(r_2 - r_1)}{4\pi r_1 r_2}\)", r"\(\frac{\pi r_1 r_2(\theta_2 - \theta_1)}{r_2 - r_1}\)",
       r"\(\frac{K(\theta_2 - \theta_1)}{r_2 - r_1}\)", r"\(\frac{4\pi K r_1 r_2(\theta_2 - \theta_1)}{r_2 - r_1}\)"),
  ["D"],
  p(img(2, 2, (170, 1048, 410, 1300), "two concentric spheres of radii r1 (inner) and r2 (outer) with the space between them filled with material of conductivity K, the radii drawn from the common centre"),
    r"Equivalent resistance \((R) = \frac{r_2 - r_1}{K 4\pi r_2 r_1}\)",
    r"Thus, Heat flow \(= \frac{4\pi K(r_1 r_2)(\theta_2 - \theta_1)}{(r_2 - r_1)}\)"))

at(3)

q(3, "Laws of Motion",
  p(r"<b>Statement-I :</b> If three forces \(\vec{F}_1, \vec{F}_2\) and \(\vec{F}_3\) are represented by three sides of triangle and \(\vec{F}_1 + \vec{F}_2 = -\vec{F}_3\), then three forces are concurrent forces and satisfy the condition for equilibrium :",
    r"<b>Statement-II :</b> A triangle made up of three forces \(\vec{F}_1, \vec{F}_2\) and \(\vec{F}_3\) as its sides taken in the same order, satisfy the condition for translatory equilibrium. In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement-I and Statement-II are false.", "Both Statement-I and Statement-II are true.",
       "Statement-I is false but Statement-II is true.", "Statement-I is true but Statement-II is false."),
  ["B"],
  None)

q(4, "Kinetic Theory",
  p(r"A mixture of hydrogen and oxygen has volume 500 cm<sup>3</sup>, temperature 300 K, pressure 400 kPa and mass 0.76 g. The ratio of masses of oxygen to hydrogen will be :"),
  opts("3 : 8", "16 : 3", "3 : 16", "8 : 3"),
  ["B"],
  p(r"Number of moles of \(\mathrm{O_2} = \frac{m_1}{32}\)",
    r"Number of moles of \(\mathrm{H_2} = \frac{m_2}{2}\)",
    r"Using ideal gas equation \(PV = \left[\frac{m_1}{32} + \frac{m_2}{2}\right]\frac{25}{3} \times 300\)",
    r"\(400 \times 10^3 \times 500 \times 10^{-6} = \left[\frac{m_1}{32} + \frac{m_2}{2}\right]25 \times 100 \Rightarrow 2 \times 10^2 = \left[\frac{m_1}{m_2} \times \frac{1}{32} + \frac{1}{2}\right]m_2 \times 25 \times 100\)",
    r"\(\frac{2}{25} = \left[\frac{m_1}{m_2} \times \frac{1}{32} + \frac{1}{2}\right]m_2\) .........(1)",
    r"\(m_1 + m_2 = 0.76\)",
    r"\(m_2\left[1 + \frac{m_1}{m_2}\right] = \frac{76}{100}\) .........(2)",
    r"(1) divided by (2) ; \(\frac{\frac{m_1}{m_2} \times \frac{1}{32} + \frac{1}{2}}{\frac{m_1}{m_2} + 1} = \frac{2}{25} \times \frac{100}{76}\)",
    r"Let assume \(\frac{m_1}{m_2} = x\) ; \(\frac{x + 16}{32[x + 1]} = \frac{8}{76}\) ; \(76x + 76 \times 16 = 8 \times 32x + 8 \times 32\) ; \(76x + 1216 = 256x + 256\)",
    r"\(960 = 180x \Rightarrow x = \frac{96}{18} = \frac{16}{3}\)"))

at(4)

q(5, "System of Particles and Rotational Motion",
  p(r"A system consists of two identical spheres each of mass 1.5 kg and radius 50 cm at the ends of a light rod. The distance between the centres of the two spheres is 5 m. What will be the moment of inertia of the system about an axis perpendicular to the passing through its midpoint ?"),
  opts(r"\(1.905 \times 10^5\) kgm<sup>2</sup>", "19.05 kgm<sup>2</sup>", "18.75 kgm<sup>2</sup>", r"\(18.75 \times 10^5\) kgm<sup>2</sup>"),
  ["B"],
  p(img(5, 4, (170, 380, 610, 600), "two spheres of mass 1.5 kg and radius 0.5 m with centres 5 m apart, joined by a dashed line, and a vertical axis of rotation through the midpoint"),
    r"\(I = \left(\frac{2}{5}MR^2 + Mx^2\right) \times 2 = \left[\frac{2}{5} \times 1.5 \times (0.5)^2 + 1.5 \times (2.5)^2\right] \times 2 = [0.15 + 9.375] \times 2 = 19.05\) kgm<sup>2</sup>"))

q(6, "Dual Nature of Radiation and Matter",
  p(r"Consider two separate ideal gases of electrons and protons having same number of particles. The temperature of both the gases are same. The ratio of the uncertainty in determining the position of an electron to that of a proton is proportional to :"),
  opts(r"\(\sqrt{\frac{m_p}{m_e}}\)", r"\(\sqrt{\frac{m_e}{m_p}}\)", r"\(\frac{m_p}{m_e}\)", r"\(\left(\frac{m_p}{m_e}\right)^{3/2}\)"),
  ["A"],
  p(r"K.E. \(= \frac{3}{2}kT\)",
    r"\(\Rightarrow \frac{P^2}{2m} = \frac{3}{2}kT\)",
    r"\(\Rightarrow P = \sqrt{3kTm}\)",
    "From Heisenberg uncertainty principle",
    r"\(\therefore\ \Delta x \cdot \Delta P = \frac{h}{4\pi}\)",
    r"\(\Delta x = \frac{h}{4\pi \Delta P} = \frac{h}{4\pi\sqrt{3kTm}}\)",
    r"\(\therefore\ \Delta x \propto \frac{1}{\sqrt{m}}\)",
    r"\(\therefore\ \frac{\Delta x_e}{\Delta x_p} = \sqrt{\frac{m_p}{m_e}}\)"))

at(5)

q(7, "Electric Charges and Fields",
  p("Choose the incorrect statement :",
    "(a) The electric lines of force entering into a Gaussian surface provide negative flux.",
    "(b) A charge 'q' is placed at the centre of a cube. The flux through all the faces will be the same.",
    "(c) In a uniform electric field net flux through a closed Gaussian surface containing no net charge, is zero.",
    "(d) When electric field is parallel to a Gaussian surface, it provides a finite non-zero flux.",
    "Choose the most appropriate answer from the options given below :"),
  opts("(b) and (d) only", "(a) and (c) Only", "(d) Only", "(c) and (d) Only"),
  ["C"],
  None)

q(8, "Oscillations",
  p(r"A bob of mass 'm' suspended by a thread of length \(\ell\) undergoes simple harmonic oscillations with time period T. If the bob is immersed in a liquid that has density \(\frac{1}{4}\) times that of the bob and the length of the thread is increased by 1/3<sup>rd</sup> of the original length, then the time period of the simple harmonic oscillations will be :"),
  opts("T", r"\(\frac{4}{3}\)T", r"\(\frac{3}{2}\)T", r"\(\frac{3}{4}\)T"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(g_{eff} = g - \frac{g}{4} = \frac{3g}{4}\)",
    r"\(\therefore\ T' = 2\pi\sqrt{\frac{4\ell/3}{3g/4}} = 2\pi\sqrt{\frac{16\ell}{9g}}\)",
    r"\(T' = \frac{4}{3}T\)"))

at(6)

q(9, "Electromagnetic Waves",
  p(r"The magnetic field vector of an electromagnetic wave is given by \(B = B_0\frac{\hat{i} + \hat{j}}{\sqrt{2}}\cos(kz - \omega t)\) where \(\hat{i}, \hat{j}\) represents unit vector x and y-axis respectively. At t = 0 s, two electric changes \(q_1\) of \(4\pi\) coulomb and \(q_2\) of \(2\pi\) coulomb located at \(\left(0, 0, \frac{\pi}{k}\right)\) and \(\left(0, 0, \frac{3\pi}{k}\right)\), respectively, have the same velocity of \(0.5\,c\,\hat{i}\), (where c is the velocity of light). The ratio of the force acting on charge \(q_1\) to \(q_2\) is :"),
  opts(r"\(1 : \sqrt{2}\)", r"\(\sqrt{2} : 1\)", r"\(2\sqrt{2} : 1\)", "2 : 1"),
  ["D"],
  p("At t = 0",
    r"B at \(\left(0, 0, \frac{\pi}{k}\right) = B_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cos(\pi)\)",
    r"B at \(\left(0, 0, \frac{3\pi}{k}\right) = B_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cos(3\pi)\)",
    r"Force on charged particle \(q_1\)",
    r"\(F_1 = q_1\,\vec{v}_1 \times \vec{B}_1\)",
    r"\(= 4\pi(0.5c\,\hat{i}) \times \left[-B_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\right] = \frac{4\pi B_0 c}{2\sqrt{2}}(-\hat{k})\)",
    r"Force on charged particle \(q_2\)",
    r"\(F_2 = q_2\,\vec{v}_2 \times \vec{B}_2\)",
    r"\(= 2\pi(0.5c\,\hat{i}) \times \left[-B_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\right] = \frac{2\pi B_0 c}{2\sqrt{2}}(-\hat{k}) \Rightarrow \frac{F_1}{F_2} = 2\)"))

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"<b>Statement-I :</b> To get a steady dc output from the pulsating voltage received from a full wave rectifier we can connect a capacitor across the output parallel to the load \(R_L\).",
    r"<b>Statement-II :</b> To get a steady dc output from the pulsating voltage received from a full wave rectifier we can connect an inductor in series with \(R_L\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both Statement-I and Statement-II are false.", "Statement-I is false but Statement-II is true.",
       "Both Statement-I and Statement-II are true.", "Statement-I is true but Statement-II is false."),
  ["C"],
  None)

at(7)

q(11, "Mechanical Properties of Solids",
  p(r"Four identical hollow cylindrical columns of mild steel support a big structure of mass \(50 \times 10^3\) kg. The inner and outer radii of each column are 50 cm and 100 cm respectively. Assuming uniform local distribution, calculate the compression strain of each column. (use \(Y = 2.0 \times 10^{11}\) Pa, \(g = 9.8\) m/s<sup>2</sup>)"),
  opts(r"\(1.87 \times 10^{-3}\)", r"\(60 \times 10^{-8}\)", r"\(7.07 \times 10^{-4}\)", r"\(2.60 \times 10^{-7}\)"),
  ["D"],
  p(r"\(\frac{\Delta L}{L} = \frac{mg}{4AY}\)",
    r"\(= \frac{50 \times 10^3 \times 9.8}{4\pi(100^2 - 50^2) \times 10^{-4} \times 2 \times 10^{11}} = \frac{5 \times 10^5}{4 \times \pi \times 150 \times 50 \times 10^{-4} \times 2 \times 10^{11}}\)",
    r"\(\frac{\Delta L}{L} = \frac{1}{12\pi} \times 10^{-5} = 2.60 \times 10^{-7}\)"))

q(12, "Units and Measurement",
  p(r"If velocity [V] time [T] and force [F] are chosen as the base quantities, the dimensions of the mass will be :"),
  opts(r"[FVT<sup>&minus;1</sup>]", r"[FT<sup>&minus;1</sup> V<sup>&minus;1</sup>]", r"[FT<sup>2</sup> V]", r"[FTV<sup>&minus;1</sup>]"),
  ["D"],
  p(r"\([M]^1 = [V]^a[T]^b[F]^c\)",
    r"\([M]^1 = [LT^{-1}]^a[T]^b[MLT^{-2}]^c\)",
    r"\([M]^1 = [M]^c[L]^{a+c}[T]^{-a+b-2c}\)",
    r"Thus \(c = 1,\ a + c = 0,\ b - a - 2c = 0\)",
    r"\(a = -1,\ b = -1 + 2 = 1\)",
    r"Thus \([M] = [V]^{-1}[T]^1[F]^1\)"))

at(8)

q(13, "Moving Charges and Magnetism",
  p(r"A current of 1.5 A is flowing through a triangle, of side 9 cm each. The magnetic field at the centroid of the triangle is : (Assume that the current is flowing in the clockwise direction)"),
  opts(r"\(2\sqrt{3} \times 10^{-7}\) T, outside the plane of triangle", r"\(3 \times 10^{-7}\) T, outside the plane of triangle",
       r"\(2\sqrt{3} \times 10^{-5}\) T, inside the plane of triangle", r"\(3 \times 10^{-5}\) T, inside the plane of triangle"),
  ["D"],
  p(img(13, 8, (170, 400, 485, 660), "an equilateral triangle of side 9 cm carrying a current of 1.5 A clockwise, with a dashed line from the lower left corner to the centroid and the perpendicular distance from the centroid to the base marked 3 root 3 over 2"),
    r"\(B_1 = \frac{\mu_0 I}{4\pi R}(2\sin 60) = \frac{4\pi \times 10^{-7} \times 1.5}{4\pi\left(\frac{3\sqrt{3}}{2}\right) \times 10^{-2}} \times 2 \times \frac{\sqrt{3}}{2} = 1 \times 10^{-5}\)",
    r"\(B_{net} = 3B_1 = 3 \times 10^{-5}\) T \(\otimes\)"))

q(14, "Electromagnetic Induction",
  p(r"A coil is placed in a magnetic field \(\vec{B}\) as shown below :",
    img(14, 8, (462, 815, 730, 940), "a circular coil with the magnetic field B shown inside it as a symbol, and an arrow on the circle marking the induced current"),
    r"A current is induced in the coil because \(\vec{B}\) is :"),
  opts("parallel to the plane of coil and decreasing with time", "outward and increasing with time",
       "parallel to the plane of coil and increasing with time", "outward and decreasing with time."),
  ["D"],
  p(img(14, 9, (185, 119, 360, 295), "a circular coil with the magnetic field B pointing out of the page (dot symbol) at the centre and the induced current i drawn anticlockwise on the circle")))


at(9)

q(15, "Current Electricity",
  p(r"The equivalent resistance of the given circuit between the terminals A and B is :",
    img(15, 9, (403, 410, 790, 532), "a ladder network: a 2 ohm resistor in the top wire, then another 2 ohm resistor in the top wire towards terminal A, with parallel branches to the bottom wire of 5 ohm, 2 ohm, 3 ohm and 3 ohm resistors from left to right, terminal B at the bottom right")),
  opts(r"\(1\ \Omega\)", r"\(3\ \Omega\)", r"\(0\ \Omega\)", r"\(\frac{9}{2}\ \Omega\)"),
  ["A"],
  p(img(15, 9, (180, 690, 510, 1105), "three stages of the reduced circuit between A and B: first a 2 ohm series resistor with 2 ohm, 2 ohm and 3/2 ohm in parallel, then 3 ohm in parallel with 3/2 ohm, then a single 1 ohm resistor"),
    r"\(R_{AB} = \frac{3 \times \frac{3}{2}}{3 + \frac{3}{2}} = 1\ \Omega\)"))

q(16, "Oscillations",
  p("For a body executing S.H.M. :",
    "(a) potential energy is always equal to its K.E.",
    "(b) Average potential and kinetic energy over any given time interval are always equal.",
    "(c) Sum of the kinetic and potential energy at any point of time is constant.",
    "(d) Average K.E. in one time period is equal to average potential energy in one time period.",
    "Choose the most appropriate option from the options given below :"),
  opts("(c) and (d)", "only (b)", "only (c)", "(b) and (c)"),
  ["A"],
  None)

at(10)

q(17, "Gravitation",
  p(r"If \(R_E\) be the radius of Earth, then the ratio between the acceleration due to gravity at a depth 'r' below and a height 'r' above the earth surface is : (Given : r \lt \(R_E\))"),
  opts(r"\(1 + \frac{r}{R_E} - \frac{r^2}{R_E^2} - \frac{r^3}{R_E^3}\)", r"\(1 + \frac{r}{R_E} - \frac{r^2}{R_E^2} + \frac{r^3}{R_E^3}\)",
       r"\(1 - \frac{r}{R_E} - \frac{r^2}{R_E^2} - \frac{r^3}{R_E^3}\)", r"\(1 + \frac{r}{R_E} + \frac{r^2}{R_E^2} + \frac{r^3}{R_E^3}\)"),
  ["A"],
  p(img(17, 10, (170, 868, 420, 1150), "the Earth as a circle of radius R_E with a point at depth r below the surface inside it and a point at height r above the surface outside it, both on the same line from the centre"),
    r"\(\frac{g_h}{g_d} = \frac{\frac{GM}{(R_E + r)^2}}{\frac{GM}{R_E^3}(R_E - r)} = \frac{R_E^3}{(R_E + r)^2(R_E - r)}\)",
    r"\(\frac{g_d}{g_h} = \frac{(R_E + r)^2(R_E - r)}{R_E^3} = \frac{R_E^3 - R_E r^2 + rR_E^2 - r^3}{R_E^3} = 1 - \frac{r^2}{R_E^2} + \frac{r}{R_E} - \left(\frac{r}{R_E}\right)^3\)"))

at(11)

q(18, "Atoms",
  p(r"A free electron of 2.6 eV energy collides with a \(\mathrm{H^+}\) ion. This results in the formation of a hydrogen atoms in the first excites state and a photon is released. Find the frequency of the emitted photon. (h = \(6.6 \times 10^{-34}\) J s)"),
  opts(r"\(1.45 \times 10^{16}\) MHz", r"\(1.45 \times 10^{9}\) MHz", r"\(9.0 \times 10^{27}\) MHz", r"\(0.19 \times 10^{15}\) MHz"),
  ["B"],
  p("By Energy conservation",
    r"K.E.e = T.E.<sub>H-atom</sub> + E<sub>Photon</sub>",
    r"\(2.6 = \frac{-13.6}{4} + h\nu\)",
    r"\(h\nu = 6\) eV",
    r"\(\nu = \frac{6 \times 1.6 \times 10^{-19}}{6.626 \times 10^{-34}}\)",
    r"\(\nu = 1.45 \times 10^{15}\) Hz \(= 1.45 \times 10^{9}\) MHz"))

q(19, "Work, Energy and Power",
  p(r"A block moving horizontally on a smooth surface with a speed of 40 m/s splits into tow parts with masses in the ratio of 1 : 2. If the smaller part moves at 60 m/s in the same direction, then the fractional change in kinetic energy is :"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)"),
  ["A"],
  p(img(19, 11, (170, 865, 840, 925), "a block of mass m moving at 40 m/s, which splits into a part of mass 2m/3 moving at speed v and a part of mass m/3 moving at 60 m/s, both in the same direction"),
    r"\(m \times 40 = \frac{2}{3}mv + \frac{m}{3} \times 60\)",
    r"\(120 = 2v + 60\)",
    r"\(v = 30\) m/s",
    r"Now \(K_i = \frac{1}{2} \times m \times 40^2 = 800m\)",
    r"\(K_f = \frac{1}{2} \times \frac{2m}{3}(30)^2 + \frac{1}{2} \times \frac{m}{3} \times (60)^2\)",
    r"\(= \frac{1}{6}\{m(1800 + 3600)\} = \frac{m(5400)}{6} = 900m\)",
    r"\(\frac{\Delta KE}{K_i} = \frac{900m - 800m}{800m} = \frac{1}{8}\)"))

at(12)

q(20, "Motion in a Plane",
  p(r"<b>Statement-I :</b> Two forces \((\vec{P} + \vec{Q})\) and \((\vec{P} - \vec{Q})\) where \(\vec{P} \perp \vec{Q}\), when act at an angle \(\theta_1\) each other, the magnitude of their resultant is \(\sqrt{3(P^2 + Q^2)}\), when they act at an angle \(\theta_2\), then magnitude of their resultant becomes \(\sqrt{2(P^2 + Q^2)}\). This is possible only when \(\theta_1 \lt \theta_2\).",
    r"<b>Statement-II :</b> In the situation given above.",
    r"\(\theta_1 = 60^\circ\) and \(\theta_2 = 90^\circ\)",
    "In the light of the above statement, choose the most appropriate answer from the options given below :"),
  opts("Statement-I is true but Statement-II is false.", "Both Statement-I and Statement-II are true.",
       "Statement-I is false but Statement-II is true.", "Both Statement-I and Statement-II are false."),
  ["B"],
  p(r"\(\vec{F}_1\) and \(\vec{F}_2\) at \(\theta_1\)",
    img(20, 12, (715, 905, 1020, 1125), "vector diagram with P along the horizontal axis and Q along the vertical axis from a common origin, and the forces F1 = square root of (P squared plus Q squared) above the P axis and F2 = square root of (P squared plus Q squared) below it"),
    r"\(F_{net\,1} = \sqrt{P^2 + Q^2 + P^2 + Q^2 + 2(P^2 + Q^2)\cos\theta_1}\)",
    r"\(F_{net\,2} = \sqrt{P^2 + Q^2 + P^2 + Q^2 + 2(P^2 + Q^2)\cos\theta_2}\)",
    r"If \(F_{net\,1} = \sqrt{3(P^2 + Q^2)} = \sqrt{2(P^2 + Q^2) + 2(P^2 + Q^2)\cos\theta_1}\)",
    r"\(\Rightarrow \cos\theta_1 = \frac{P^2 + Q^2}{2(P^2 + Q^2)}\)",
    r"\(\Rightarrow \theta_1 = 60^\circ\)",
    r"\(F_{net\,2} = \sqrt{2(P^2 + Q^2)} = \sqrt{2(P^2 + Q^2) + 2(P^2 + Q^2)\cos\theta_2}\)",
    r"\(\Rightarrow \cos\theta_2 = 0 \Rightarrow \theta_2 = 90^\circ\)"))

at(13)

q(21, "Wave Optics",
  p(r"In a Young's double slit experiment, the slits are separated by 0.3 mm and the screen is 1.5 m away from the plane of slits. Distance between fourth bright fringes on both sides of central bright fringe is 2.4 cm. The frequency of light used is _______ \(\times 10^{14}\) Hz."),
  [],
  {"value": 5, "tolerance": 0},
  p("The distance between n<sup>th</sup> bright fridge on both side of central maxima is 2.4 cm. The f = ?",
    r"\(\Delta y = \frac{D\lambda}{d} \times 8\)",
    r"\(\lambda = \frac{d\Delta y}{8D} = \frac{0.3 \times 10^{-3} \times 2.4 \times 10^{-2}}{8 \times 1.5} = \frac{0.12 \times 10^{-5}}{2} = 0.06 \times 10^{-5}\)",
    r"\(\lambda = 6 \times 10^{-7}\) m",
    r"\(f = \frac{C}{6 \times 10^{-7}} = 0.5 \times 10^{+15}\)",
    r"\(f = 5 \times 10^{14}\) Hz",
    "So, x = 5"),
  note=NUM_NOTE)

q(22, "Alternating Current",
  p(r"At very high frequencies, the effective impedance of the given circuit will be _______ \(\Omega\).",
    img(22, 13, (408, 745, 783, 948), "an AC circuit with a 220 V source: the upper branch has 1 ohm, 0.5 F capacitor, 2 ohm and 0.5 F capacitor in series; the lower branch has 1 ohm, a 20 H inductor, 2 ohm and a 0.5 F capacitor in series; a further 0.5 F capacitor connects the middle of the upper branch to the middle of the lower branch")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"For \(\omega \to \infty\)",
    r"\(\frac{1}{\omega C} \to 0 \Rightarrow\) capacitance acts as short circuit",
    r"&amp; \(\omega L \to \infty\) Inductance acts as open circuit",
    img(22, 13, (170, 1084, 535, 1335), "the high-frequency equivalent circuit: capacitors replaced by wires and the inductor by a break, leaving a 1 ohm resistor in series with two 2 ohm resistors in parallel across the 220 V source"),
    r"\(Z = 1 + \frac{2 \times 2}{2 + 2} = 2\ \Omega\)"),
  note=NUM_NOTE)

at(14)

q(23, "Experimental Skills",
  p(r"The diameter of a spherical bob is measured using a vernier callipers 9 divisions of the main scale, in the vernier callipers, are equal to 10 divisions of vernier scale. One main scale division is 1 mm. The main scale reading is 10 mm and 8<sup>th</sup> division of vernier scale was found to coincide exactly with one of the main scale division. If the given vernier callipers has positive zero error of 0.004 cm, then the radius of the bob is _______ \(\times 10^{-2}\) cm."),
  [],
  {"value": 52, "tolerance": 0},
  p("9MSD = 10 VSD",
    "1 VSD = 0.9 mm",
    "1 MSD = 1mm",
    r"\(\therefore\) L.C. \(= \frac{MSD - VSD}{MSD} = \frac{1 - 0.9}{1} = 0.1\)",
    r"Reading = Main scale reading + L.C. \(\times\) vernier scale reading",
    r"\(= 10 + 0.1 \times 8\)",
    "= 10.8",
    "Reading of diameter = 10.8 mm &minus; 0.04 cm",
    "= 10.8 mm &minus; 0.4 mm",
    "= 10.4 mm",
    "radius of the bob = 5.2 mm",
    r"\(= 0.52\) cm \(= 52 \times 10^{-2}\) cm"),
  note=NUM_NOTE)

q(24, "Thermodynamics",
  p(r"A sample of gas with \(\gamma = 1.5\) is taken through an adiabatic process in which the volume is compressed from 1200 cm<sup>3</sup> to 300 cm<sup>3</sup>. If the initial pressure is 200 kPa. The absolute value of the work done by the gas in the process = _______ J."),
  [],
  {"value": 480, "tolerance": 0},
  p(r"\(V_i = 1200 \times 10^{-6}\) cm<sup>3</sup>, \(P_i = 200\) KPa",
    r"\(V_f = 300 \times 10^{-6}\) cm<sup>3</sup>, \(P_f = ?\)",
    r"\(\gamma = 1.5\)",
    r"\(P_iV_i^\gamma = P_fV_f^\gamma\)",
    r"\(200 \times 10^3\left(\frac{1200 \times 10^{-6}}{300 \times 10^{-6}}\right)^\gamma = P_f\)",
    r"\(P_f = 200 \times 10^3 \times 4^{3/2}\)",
    r"\(= 200 \times 10^3 \times 8\)",
    r"\(= 1600 \times 10^3 = 16 \times 10^5\) Pa",
    r"\(W = \frac{P_iV_i - P_fV_f}{\gamma - 1}\)",
    r"\(W = \frac{2 \times 10^5 \times 1200 \times 10^{-6} - 16 \times 10^5 \times 300 \times 10^{-6}}{1.5 - 1} = \frac{240 - 480}{0.5} = -240 \times 2 = -480\) J",
    r"\(|W| = 480\) J"),
  note=NUM_NOTE)

at(15)

q(25, "Motion in a Straight Line",
  p(r"A particle is moving with constant acceleration 'a'. Following graph shows \(v^2\) versus x (displacement) plot. The acceleration of the particle is _________ m/s<sup>2</sup>.",
    img(25, 15, (495, 215, 700, 430), "graph of v squared (m/s)^2 against x (m): a straight line starting at 20 on the v-squared axis through A (10, 40), B (20, 60) and C (30, 80), with its dashed extension below the axis")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(v^2 = 2x + 20\)",
    r"\(\Rightarrow 2v\frac{dv}{dx} = 2 \Rightarrow a = \frac{2}{2} = 1\) m/s<sup>2</sup>"),
  note=NUM_NOTE)

q(26, "Ray Optics and Optical Instruments",
  p(r"Cross-section view of a prism is the equilateral triangle ABC shown in the figure. The minimum deviation is observed using this prism when the angle of incidence is equal to the prism angle. The time taken by light to travel from P (mid point of BC) to A is _______ \(\times 10^{-10}\) s. (Given, speed of light in vacuum = \(3 \times 10^8\) m/s and \(\cos 30^\circ = \frac{\sqrt{3}}{2}\))",
    img(26, 15, (508, 822, 682, 968), "an equilateral triangle ABC with apex A at the top, base BC at the bottom with P the midpoint of BC, and the sides AB and AC each marked 10 cm")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\delta_{min} = 2i - A\)",
    r"\(A = 2i - A\)",
    r"\(A = i\)",
    r"\(\mu = \frac{\sin\left(\frac{\delta_{min} + A}{2}\right)}{\sin\left(\frac{A}{2}\right)} = \frac{\sin(A)}{\sin\left(\frac{A}{2}\right)} = \frac{\sin 60^\circ}{\sin 30^\circ}\)",
    r"\(\mu = \sqrt{3}\)",
    r"\(v = \frac{c}{\mu} = \frac{3 \times 10^8}{\sqrt{3}}\) m/s",
    r"\(t = \frac{AP}{v} = \frac{5\sqrt{3} \times 10^{-2}}{\left(\frac{3 \times 10^8}{\sqrt{3}}\right)} = 5 \times 10^{-10}\) sec",
    "So, x = 5"),
  note=NUM_NOTE)

at(16)

q(27, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor of capacitance 200 \(\mu\)F is connected to a battery of 200 V. A dielectric slab of dielectric constant 2 is now inserted into the space between plates of capacitor while the battery remain connected. The change in the electrostatic energy in the capacitor will be _______ ?"),
  [],
  {"value": 4, "tolerance": 0},
  p("Initially",
    r"\(C = 200\ \mu\)F",
    r"\(E_i = \frac{1}{2}CV^2 = \frac{1}{2} \times 200 \times 10^{-6} \times (200)^2\)",
    "Finally",
    r"\(C' = KC = 400\ \mu\)F",
    r"\(E_f = \frac{1}{2}C'V^2 = \frac{1}{2} \times 400 \times 10^{-6} \times (200)^2\)",
    r"\(\Delta E = \frac{1}{2} \times (400 - 200) \times 10^{-6} \times 4 \times 10^4 = 4\) J"),
  note=NUM_NOTE)

q(28, "Magnetism and Matter",
  p(r"A long solenoid with 1000 turns/m has a core material with relative permeability 500 and volume \(10^3\) cm<sup>3</sup>. If the core material is replaced by another material having relative permeability of 750 with same volume maintain same current of 0.75 A in the solenoid. The fractional change in the magnetic moment of the core would be approximately \(\left(\frac{x}{499}\right)\). Find the value of x."),
  [],
  {"value": 250, "tolerance": 0},
  p(r"\(\vec{M} = \frac{\text{magnetic moment } (\vec{m})}{V}\)",
    r"\(\Rightarrow \chi\vec{H} = \frac{\vec{m}}{V}\)",
    r"\(\Rightarrow \vec{m} = (\mu_r - 1)\,\mathrm{Niv}\)",
    r"\(\therefore\ \frac{\Delta m}{m} = \frac{[(750 - 1) - (500 - 1)]\,\mathrm{Niv}}{(500 - 1)\,\mathrm{Niv}} = 250\)"),
  note=NUM_NOTE)

at(17)

q(29, "Current Electricity",
  p(r"A resistor dissipated 192 J of energy in 1 s when a current of 4 A is passed through it. Now, when the current is doubled, the amount of thermal energy dissipated in 5 s is _______ J."),
  [],
  {"value": 3840, "tolerance": 0},
  p(r"\(P = i^2Rt\)",
    r"\(192 = 4 \times 4 \times R \times 1\)",
    r"\(R = 12\ \Omega\)",
    r"\(P' = i'^2Rt'\)",
    r"\(= 8 \times 8 \times 12 \times 5 = 3840\) J"),
  note=NUM_NOTE)

q(30, "Electromagnetic Waves",
  p(r"A bandwidth of 6 MHz is available for A.M. transmission. If the maximum audio signal frequency used for modulating the carrier wave is not to exceed 6 kHz. The number of stations that can be broadcasted within this ban simultaneously without interfering with each other will be _______."),
  [],
  {"value": 500, "tolerance": 0},
  p("Band width = 2 &times; n &times; highest modulating frequency.",
    r"6 MHz = 2 \(\times\) n \(\times\) 6 KHz",
    r"\(\Rightarrow n = \frac{6 \times 10^6}{2 \times 6 \times 10^3} = 500\)"),
  note=NUM_NOTE)

paper.save()
