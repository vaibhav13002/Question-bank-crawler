"""5 Sep 2020 Shift 1, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Thermal Properties of Matter",
  p(r"A bullet of mass 5 g, travelling with a speed of 210 m/s, strikes a fixed wooden target. One half of its kinetic energy is converted into heat in the wood. The rise of temperature of the bullet if the specific heat of its material is 0.030 cal (g &ndash;&deg;C) (1 cal = 4.2 &times; 10<sup>7</sup> ergs) close to :"),
  opts(r"38.4&deg;C", r"83.3&deg;C", r"87.5&deg;C", r"119.2&deg;C"),
  ["C"],
  p("As per given condition",
    r"\(\frac{1}{2} \times \frac{1}{2} mv^2 = (ms\Delta T)_{\text{bullet}}\)",
    r"\(\Delta t = \frac{v^2}{4s}\)",
    r"\(= \frac{210 \times 210}{4 \times 4.2 \times 0.3 \times 1000} = 87.5^\circ\mathrm{C}\)"))

q(2, "Current Electricity",
  p(r"A galvanometer of resistance G is converted into a voltameter of range 0 &ndash; 1V by connecting a resistance \(R_1\) in series with it. The additional resistance that should be connected in series with \(R_1\) to increase the range of the voltmeter to 0 &ndash; 2V will be :"),
  opts(r"\(R_1 + G\)", r"\(R_1\)", r"\(R_1 - G\)", r"G"),
  ["A"],
  p(r"\(i_g(R_1 + G) = 1\)",
    r"\(i_g(R_1 + G + R_2) = 2\)",
    r"\(\frac{1}{R_1 + G}(R_1 + G + R_2) = 2\)",
    r"\(R_1 + G + R_2 = 2R_1 + 2G\)",
    r"\(R_2 = R_1 + G\)."))

q(3, "Motion in a Straight Line",
  p(r"A helicopter rises from rest on the ground vertically upwards with a constant acceleration g. A food packed is dropped from the helicopter when it is at a height h. The time taken by the packet to reach the ground is close to [g is the acceleration due to gravity] :"),
  opts(r"\(t = \frac{2}{3}\sqrt{\frac{h}{g}}\)", r"\(t = \sqrt{\frac{2h}{3g}}\)", r"\(t = 3.4\sqrt{\frac{h}{g}}\)", r"\(t = 1.8\sqrt{\frac{h}{g}}\)"),
  ["C"],
  p(img(3, 4, (180, 145, 430, 508), "a helicopter shown at t = 0 at height h above the ground with upward velocity V, and the dropped packet's path curving up and then down to the ground at time t = t"),
    r"\(\Rightarrow\) For upward motion of helicopter",
    r"\(v^2 = u^2 + 2as\)",
    r"\(v^2 = 0 + 2gh\)",
    r"\(v = \sqrt{2gh}\)",
    r"\(\Rightarrow\) Now particle will start moving under gravity.",
    r"\(s = ut + \frac{1}{2}at^2\)",
    r"\(-h = \sqrt{2gh}\,t - \frac{1}{2}gt^2\)",
    r"\(\frac{1}{2}gt^2 - \sqrt{2gh}\,t - h = 0\)",
    r"than \(t = \frac{\sqrt{2gh} \pm \sqrt{2gh + 4 \times \frac{g}{2} \times h}}{2 \times \frac{g}{2}}\)",
    r"\(t = \sqrt{\frac{2gh}{g}}\,(1 + \sqrt{2})\); \(t = \sqrt{\frac{2h}{g}}\,(1 + \sqrt{2})\)"))

at(4)

q(4, "Current Electricity",
  p(r"An electrical power line, having a total resistance of 2&Omega;, delivers 1 kW at 220 V. The efficiency of the transmission line is approximately :"),
  opts("85%", "91%", "96%", "72%"),
  ["C"],
  p(r"\(i = \frac{P}{V} = \frac{1000}{220}\)",
    r"\(P_R = (i^2)R\)",
    r"\(\eta = \frac{1000 \times 100}{1000 + 41.32} = 96\%\)."))

at(5)

q(5, "Moving Charges and Magnetism",
  p(r"A square loop of side 2a, and carrying current I, is kept in XZ plane with its centre at origin. A long wire carrying the same current I is placed parallel to the z-axis and passing through the point (0, b, 0), (b \(\gg\) a). The magnitude of the torque on the loop about z-axis is given by:"),
  opts(r"\(\frac{2\mu_0 I^2 a^2}{\pi b}\)", r"\(\frac{\mu_0 I^2 a^2}{2\pi b}\)", r"\(\frac{2\mu_0 I^2 a^3}{\pi b^2}\)", r"\(\frac{\mu_0 I^2 a^3}{2\pi b^2}\)"),
  ["A"],
  p(r"\(B = \frac{\mu_0 I}{2\pi d}\)",
    r"torque \(= \tau = MB\sin\theta\)",
    r"\(= \left[I_1(2a)^2\right]\left[\frac{\mu_0 I_2}{2\pi d}\right]\sin 90^\circ = \frac{2\mu_0 I_1 I_2}{\pi d} \times a^2\)",
    r"\(= \frac{2\mu_0 i^2 a^2}{\pi d}\)."))

q(6, "Gravitation",
  p(r"The value of the acceleration due to gravity is \(g_1\) at a height \(h = \frac{R}{2}\) (R = radius of the earth) from the surface of the earth. It is again equal to \(g_1\) at a depth d below the surface the earth. The ratio \(\left(\frac{d}{R}\right)\) equals:"),
  opts(r"\(\frac{4}{9}\)", r"\(\frac{1}{3}\)", r"\(\frac{5}{9}\)", r"\(\frac{7}{9}\)"),
  ["C"],
  p("Given that",
    r"\(g_h = g_d\)",
    r"\(\frac{GM}{(R+h)^2} = \frac{GM}{R^3}(R - d)\)",
    r"\(\frac{GM}{(R + R/2)^2} = \frac{GM}{R^3}(R - d)\)",
    r"\(\frac{4GM}{9R^2} = \frac{GM}{R^2}\left(1 - \frac{d}{R}\right)\)",
    r"\(\frac{4}{9} = 1 - \frac{d}{R}\)",
    r"\(\frac{d}{R} = 1 - \frac{4}{9} = \frac{5}{9}\)",
    r"\(d = \frac{5}{9}R\)."))

at(6)

q(7, "Units and Measurement",
  p(r"Assume that the displacement (s) of air is proportional to the pressure difference (\(\Delta p\)) created by a sound wave. Displacement (s) further depends on the speed of sound (v), density of air (\(\rho\)) and the frequency (f). If \(\Delta p\) ~ 10Pa, v~300 m/s, \(\rho\)~1 kg/m<sup>3</sup> and f~1000 Hz, then s will be of the order of (take the multiplicative constant to be 1)"),
  opts("1 mm", r"\(\frac{3}{100}\) mm", "10 mm", r"\(\frac{1}{10}\) mm"),
  ["B"],
  p(r"\(s = \frac{P_0}{BK}\)",
    r"\(= \frac{P_0}{\rho v^2 \frac{\omega}{v}}\)",
    r"\(= \frac{P_0}{\rho v \omega}\)",
    r"\(= \frac{10}{1 \times 1000 \times 300}\) m",
    r"\(\simeq \frac{3}{100}\) mm."))

q(8, "System of Particles and Rotational Motion",
  p(r"A wheel is rotating freely with an angular speed \(\omega\) on a shaft. The moment of inertia of the wheel is I and the moment of inertia of the shaft is negligible. Another wheel of moment of inertia 3I initially at rest is suddenly coupled to the same shaft. The resultant fractional loss in the kinetic energy of the system is:"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{1}{4}\)", "0", r"\(\frac{5}{6}\)"),
  ["A"],
  p("From angular momentum conservation",
    r"\(I\omega + 0 = I\omega_C + 3I\omega_C\)",
    r"\(\omega_C = \frac{\omega}{4}\)",
    r"Loss of kinetic energy \(= \frac{1}{2}I\omega^2 - \frac{1}{2}(I + 3I)\left(\frac{\omega}{4}\right)^2\)",
    r"\(= \frac{1}{2}I\omega^2 - \frac{1}{2}I\frac{\omega^2}{4}\)",
    r"\(= \frac{3}{8}I\omega^2\)",
    r"Fractional loss \(= \frac{3}{4}\)."))

at(7)

q(9, "Electrostatic Potential and Capacitance",
  p(r"A solid sphere of radius R carries a charge Q + q distributed uniformly over its volume. A very small point like piece of it of mass m gets detached from the bottom of the sphere and falls down vertically under gravity. This piece carries charge q. If it acquires a speed v when it has fallen through a vertical height y (see figure), then (assume the remaining portion to be spherical)",
    img(9, 7, (525, 240, 670, 472), "a sphere of radius R with charge Q, and a small piece of charge q at its bottom point which falls down a vertical distance y with speed v", level=225)),
  opts(r"\(v^2 = 2y\left[\frac{QqR}{4\pi\varepsilon_0(R+y)^3 m} + g\right]\)",
       r"\(v^2 = y\left[\frac{qQ}{4\pi\varepsilon_0 R^2 y m} + g\right]\)",
       r"\(v^2 = y\left[\frac{qQ}{4\pi\varepsilon_0 R(R+y)m} + g\right]\)",
       r"\(v^2 = 2y\left[\frac{qQ}{4\pi\varepsilon_0 R(R+y)m} + g\right]\)"),
  ["D"],
  p("By using total energy conservation",
    r"\(\Delta KE + (\Delta PE)_{\text{electro}} + (\Delta PE)_{\text{gravitational}} = 0\)",
    r"\(\frac{1}{2}mv^2 + \left(k\frac{Qq}{R+y} - k\frac{Qq}{R}\right) + (-mgy) = 0\)",
    r"\(\frac{1}{2}mv^2 = mgy + kQq\left(\frac{1}{R} - \frac{1}{R+y}\right)\); \(v^2 = 2gy + \frac{2kQq}{m}\,\frac{y}{R(R+y)}\)",
    r"\(v^2 = 2y\left[\frac{qQ}{4\pi\varepsilon_0 R(R+y)m} + g\right]\)"))

q(10, "Units and Measurement",
  p(r"A physical quantity z depends on four observables a, b, c and d, as \(z = \frac{a^2 b^{2/3}}{\sqrt{c}\,d^3}\). The percentage of error in the measurement of a,b,c and d are 2%, 1.5%, 4% and 2.5% respectively. The percentage of error in z is :"),
  opts("13.5%", "16.5%", "14.5%", "12.25%"),
  ["C"],
  p(r"\(\frac{\Delta z}{z} = 2\frac{\Delta a}{a} + \frac{2}{3}\frac{\Delta b}{b} + \frac{1}{2}\frac{\Delta c}{c} + 3\frac{\Delta d}{d}\)",
    r"\(= 2 \times 2 + \frac{2}{3} \times 1.5 + \frac{1}{2} \times 4 + 3 \times 2.5\)",
    r"\(= 4 + 1 + 2 + 7.5\)",
    r"\(= 14.5\%\)."))

at(8)

q(11, "Kinetic Theory",
  p(r"Number of molecules in a volume of 4 cm<sup>3</sup> of a perfect monoatomic gas at some temperature T and at a pressure of 2 cm of mercury is close to ? (Given, mean kinetic energy of a molecule (at T) is \(4 \times 10^{-14}\) erg, g = 980 cm/s<sup>2</sup>, density of mercury = 13.6 g/cm<sup>3</sup>)."),
  opts(r"\(5.8 \times 10^{16}\)", r"\(4.0 \times 10^{16}\)", r"\(4.0 \times 10^{18}\)", r"\(5.8 \times 10^{18}\)"),
  ["C"],
  p(r"\(N = \frac{PV}{KT}\)",
    r"\(U = \frac{3}{2}KT\) \(\therefore\) \(N = \frac{3PV}{2U} = 3.99 \times 10^{18}\)."))

q(12, "Thermodynamics",
  p(r"Three different processes that can occur in an ideal monoatomic gas are shown in the P vs V diagram. The paths are labelled as A \(\rightarrow\) B, A \(\rightarrow\) C and A \(\rightarrow\) D. The change in internal energies during these process are taken as \(E_{AB}\), \(E_{AC}\) and \(E_{AD}\) and the work done as \(W_{AB}\), \(W_{AC}\) and \(W_{AD}\). The correct relation between these parameters are:",
    img(12, 8, (505, 550, 690, 697), "a P versus V diagram with two isotherms, T1 above T2 (T1 greater than T2); from point A on the lower isotherm T2, three paths go to B (along a path to the right), C (vertically up) and D (curving up to the higher isotherm T1)")),
  opts(r"\(E_{AB} > E_{AC} > E_{AD}\), \(W_{AB} \lt W_{AC} \lt W_{AD}\)",
       r"\(E_{AB} = E_{AC} = E_{AD}\), \(W_{AB} > 0\), \(W_{AC} = 0\), \(W_{AD} > 0\)",
       r"\(E_{AB} \lt E_{AC} \lt E_{AD}\), \(W_{AB} > 0\), \(W_{AC} > W_{AD}\)",
       r"\(E_{AB} = E_{AC} \lt E_{AD}\), \(W_{AB} > 0\), \(W_{AC} = 0\), \(W_{AD} \lt 0\)"),
  ["A", "B", "C", "D"],
  p(r"\(\Delta T\) is same for \(E_{AB} = E_{AC} = E_{AD}\)",
    r"Note : In second option \(W_{AD} \lt 0\) but it is correct option is NTA."),
  status="BONUS",
  key="Bonus on review (NTA key: option 2)",
  note="B, C and D all lie on the isotherm T1 and A on T2, so E_AB = E_AC = E_AD, W_AB > 0 (expansion), W_AC = 0 (isochoric) and W_AD < 0 (D is at smaller volume). Option (2) says W_AD > 0 and option (4) says E_AC < E_AD, so no option is fully correct; Resonance's own note says the same about option (2).")

q(13, "Nuclei",
  p(r"Activities of three radioactive substances A, B and C are represented by the curves A, B and C, in the figure. Then their half-lives \(T_{1/2}(A) : T_{1/2}(B) : T_{1/2}(C)\) are in the ratio :",
    img(13, 8, (485, 972, 708, 1125), "a graph of ln R (axis marks 0, 2, 4, 6) against t in years (marks 5 and 10): three straight decreasing lines all start at ln R = 6; line A reaches zero at t = 10 years, line B at t = 5 years, and line C starts at ln R = 2 and reaches zero at t = 5 years", level=225)),
  opts("2 : 1 : 3", "3 : 2 : 1", "4 : 3 : 1", "2 : 1 : 1"),
  ["A"],
  p(r"\(R = R_0 e^{-\lambda t}\)",
    r"\(\ln R = -\lambda t + \ln R_0\)",
    r"Slope \(= \frac{\ln 2}{t_{1/2}} = \lambda\)",
    r"\(T_{1/2}(A) : T_{1/2}(B) : T_{1/2}(C) = 2 : 1 : 3\)."))

at(9)

q(14, "Waves",
  p(r"In a resonance tube experiment when the tube is filled with water up to a height of 17.0 cm from bottom, it resonates with a given tuning fork. When the water level is raised the next resonance with the same tuning fork occurs at a height of 24.5 cm. If the velocity of sound in air is 330 m/s, the running fork frequency is :"),
  opts("2200 Hz", "1100 Hz", "3300 Hz", "550 Hz"),
  ["A"],
  p(r"\(\frac{\lambda}{2} = 24.5 - 17 = 7.5\) cm",
    r"\(f = \frac{v}{\lambda}\)",
    r"\(= \frac{330 \times 100}{15} = 2200\) Hz."))

q(15, "Ray Optics and Optical Instruments",
  p(r"For a concave lens of focal length f, the relation between object and image distance u and v, respectively, from its pole can best the represented by (u = v is the reference line) :"),
  opts(img(15, 9, (200, 574, 378, 710), "graph of v against u: a straight reference line u = v, and a curve that rises steeply above it to a peak, then falls back and crosses the line u = v near u = f, with a dashed horizontal line at v = f", level=225),
       img(15, 9, (415, 574, 595, 710), "graph of v against u: the reference line u = v and a curve that rises steeply from the origin above the line, then flattens and approaches the dashed horizontal line v = f from below", level=225),
       img(15, 9, (632, 574, 805, 710), "graph of v against u: the reference line u = v and a curve that stays below the line, rising gradually from the origin and approaching the dashed horizontal line v = f asymptotically", level=225),
       img(15, 9, (848, 574, 1020, 710), "graph of v against u: the reference line u = v and a curve that rises from the origin, initially close to the line, then bends and approaches the dashed horizontal line v = f", level=225)),
  ["C"],
  p(img(15, 9, (190, 730, 400, 955), "v against u for a concave lens: a branch in the third quadrant rising to the vertical dashed asymptote at u = -f, and a branch in the first quadrant increasing from the origin and approaching the dashed horizontal line v = f")))

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("With increasing biasing voltage of a photodiode, the photocurrent magnitude :"),
  opts("remains constant", "increases initially and saturates finally", "increases linearly", "increases initially and after attaining certain value, it decreases"),
  ["B"],
  p("Theory based",
    img(16, 9, (170, 1190, 410, 1395), "a graph of voltage v (vertical axis) against current i (horizontal axis): for negative v the curve is a nearly flat line at a small negative current-side value that rises to cross the origin and then climbs steeply for positive i")))

at(10)

q(17, "Motion in a Straight Line",
  p(r"A balloon is moving up in air vertically above a point A on the ground. When it is a height \(h_1\), a girl standing at a distance d (point B) from A (see figure) sees it at an angle 45&deg; with respect to the vertical. When the balloon climbs up a further height \(h_2\), it is seen at an angle 60&deg; with respect to the vertical if the girl moves further by a distance 2.464 d (point C). Then the height \(h_2\) is (given \(\tan 30^\circ\) = 0.5774):",
    img(17, 10, (490, 255, 700, 425), "a vertical line above point A with heights h1 and then h2 marked on it; on the ground, A, B and C are separated by d and 2.464 d; the line of sight from B to the balloon at height h1 makes 45 degrees with the vertical, and from C to the balloon at height h1 + h2 makes 60 degrees")),
  opts("0.732 d", "0.464 d", "1.464 d", "d"),
  ["D"],
  p(r"\(t_{45} = \frac{h_1}{d}\)",
    r"\(h_1 = d\) ............(i)",
    r"\(\frac{h_1 + h_2}{d + 2.464d} = \tan 30^\circ = \frac{1}{\sqrt{3}} = 0.5774\)",
    r"\(h_1 + h_2 = (3.464)d \times 0.5774\)",
    r"\(h_1 + h_2 = 2d\) ............(ii)",
    r"\(\therefore\) \(h_2 = d\)."))

q(18, "Mechanical Properties of Fluids",
  p(r"A hollow spherical shell at outer radius R floats just submerged under the water surface. The inner radius of the shell is r. If the specific gravity of the shell material is \(\frac{27}{8}\) with respect to water, the value of r is :"),
  opts(r"\(\frac{1}{3}R\)", r"\(\frac{4}{9}R\)", r"\(\frac{2}{3}R\)", r"\(\frac{8}{9}R\)"),
  ["D"],
  p("In equilibrium",
    r"\(mg = F_B\)",
    r"\(\frac{4}{3}\pi(R^3 - r^3)\rho_0 g = \frac{4}{3}\pi R^3 \rho_w g\)",
    r"\(\left[1 - \left(\frac{r}{R}\right)^3\right]\frac{27}{8}\rho_w = \rho_w\)",
    r"\(1 - \frac{r^3}{R^3} = \frac{8}{27}\)",
    r"\(\frac{r^3}{R^3} = 1 - \frac{8}{27} = \frac{19}{27}\)",
    r"\(r = 0.89\)."))

at(11)

q(19, "Electromagnetic Waves",
  p(r"An electron is constrained to move along the y-axis with a speed of 0.1c (c is the speed of light) in the presence of electromagnetic wave, whose electric field is \(\vec{E} = 30\hat{j}\sin(1.5 \times 10^7 t - 5 \times 10^{-2}x)\) V/m. The maximum magnetic force experience by the electron will be:",
    r"(given c = 3 &times; 10<sup>8</sup> ms<sup>&minus;1</sup> and electron charge = 1.6 &times; 10<sup>&minus;19</sup>C)"),
  opts(r"\(2.4 \times 10^{-18}\) N", r"\(1.6 \times 10^{-19}\) N", r"\(4.8 \times 10^{-19}\) N", r"\(3.2 \times 10^{-18}\) N"),
  ["C"],
  p(r"In electromagnetic wave is \(\frac{E_0}{B_0} = C\)",
    "so maximum value of magnetic field is",
    r"\(B_0 = \frac{E_0}{C}\)",
    r"\(F_{max} = qVB_{max}\sin 90^\circ\)",
    r"\(= \frac{qV_0E_0}{C}\)",
    r"\(= \frac{1.6 \times 10^{-19} \times 0.1 \times 3 \times 10^8 \times 30}{3 \times 10^8} = 4.8 \times 10^{-19}\) N."))

q(20, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors of capacitances C and 2C are charged to potential differences V and 2V, respectively. These are then connected in parallel in such a manner that the positive terminal of one is connected to the negative terminal of the other. The final energy of this configuration is :"),
  opts(r"\(\frac{25}{6}CV^2\)", r"\(\frac{9}{2}CV^2\)", "zero", r"\(\frac{3}{2}CV^2\)"),
  ["D"],
  p(img(20, 11, (175, 1120, 425, 1400), "circuit before connecting: capacitor C charged to V (top, minus plate on the left, plus on the right) and capacitor 2C charged to V (bottom, plus plate on the left, minus on the right), joined by wires with open switches at the bottom corners"),
    "Charge on C = CV",
    "Charge on 2C = (2C)(2V)",
    img(20, 12, (175, 175, 425, 475), "circuit after connecting: capacitors C with potential V' and 2C with potential V' joined in parallel, both with the plus plate on the left and minus on the right"),
    r"From charge conservation, \(2C(2V) - CV = (C + 2C)V'\)",
    r"Common potential \(V' = V\)",
    r"\(U_f = \left(\frac{1}{2}CV^2 + \frac{1}{2} \times 2CV^2\right) = \frac{3}{2}CV^2\)",
    r"\(\Delta U = 3CV^2\)"))

at(12)

q(21, "System of Particles and Rotational Motion",
  p(r"A force \(\vec{F} = (\hat{i} + 2\hat{j} + 3\hat{k})\) N acts at a point \((4\hat{i} + 3\hat{j} - \hat{k})\) m. Then the magnitude of torque about the point \((\hat{i} + 2\hat{j} + \hat{k})\) m will be \(\sqrt{x}\) N-m. The value of x is.........."),
  [],
  {"value": 195, "tolerance": 0},
  p(r"\(\vec{r} = (4 - 1)\hat{i} + (3 - 2)\hat{j} + (-1 - 1)\hat{k}\)",
    r"\(= 3\hat{i} + \hat{j} - 2\hat{k}\)",
    r"\(\tau = \vec{r} \times \vec{F} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 1 & -2 \\ 1 & 2 & 3 \end{vmatrix}\)",
    r"\(= \hat{i}(7) - \hat{j}(11) + \hat{k}(5) = 7\hat{i} - 11\hat{j} + 5\hat{k} = \sqrt{49 + 121 + 25} = \sqrt{195}\)."))

q(22, "Atoms",
  p(r"A particle of mass 200 MeV/c<sup>2</sup> collides with a hydrogen atom at rest. Soon after the collision the particle comes to rest, and the atom recoils and goes to its first excited state. The initial kinetic energy of the particle (in eV) is \(\frac{N}{4}\). The value of N is: (Given the mass of the hydrogen atom to be 1 GeV/c<sup>2</sup>)&hellip;&hellip;."),
  [],
  {"value": 51, "tolerance": 0},
  p(img(22, 13, (180, 155, 752, 350), "before: a particle of mass m moving with speed v towards a hydrogen atom of mass 5m at rest; after: the particle of mass m at rest and the hydrogen atom of mass 5m moving with speed V'"),
    "For linear momentum conservation",
    r"\(mV + 0 = 0 + 5mV'\)",
    r"\(V' = \frac{v}{5}\)",
    r"loss of KE \(= \frac{1}{2}mv^2 - \frac{1}{2}(5m)\left(\frac{v}{5}\right)^2 = \frac{1}{2}mv^2\left(1 - \frac{1}{5}\right)\)",
    r"\(= \frac{4}{5}\left(\frac{mv^2}{2}\right) = \frac{4}{5}k = 10.2\) eV",
    r"\(k = 12.75\) eV \(= \frac{N}{4}\)",
    r"\(N = 51\)."))

at(13)

q(23, "Electromagnetic Induction",
  p(r"Two concentric circular coils, \(C_1\) and \(C_2\), are placed in the XY plane. \(C_1\) has 500 turns, and a radius of 1 cm. \(C_2\) has 200 turns and radius of 20 cm. \(C_2\) carries a time dependent current \(I(t) = (5t^2 - 2t + 3)\) A where t is in s. The emf induced in \(C_1\) (in mV), at the instant t = 1s is \(\frac{4}{x}\). The value of x is &hellip;&hellip;."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(I = (5t^2 - 2t + 3)\)",
    r"\(\frac{di}{dt} = (10t - 2)\)",
    r"\(\phi_{small} = BA = \left(\frac{\mu_0 I N_2}{2R}\right)(\pi r^2)\)",
    "induced emf in small coil",
    r"\(e = \frac{d\phi}{dt} = \left(\frac{\mu_0 N_2}{2R}\right)\pi r^2 N_1 \frac{di}{dt} = \left(\frac{\mu_0 N_1 N_2 \pi r^2}{2R}\right)(10t - 2)\)",
    "at t = 1",
    r"\(e = \left(\frac{\mu_0 N_1 N_2 \pi r^2}{2R}\right)8 = 4\frac{\mu_0 N_1 N_2 \pi r^2}{R} = \frac{4(4\pi)10^{-7} \times 200}{20} \times 500 \times \frac{10^{-4}}{10^{-2}}\pi\)",
    r"\(= 80 \times \pi^2 \times 10^{-7} \times 10 \times 10^2 \times 10^{-2} = 8 \times 10^{-4}\) volt \(= 0.8\) mV \(= \frac{4}{x}\)",
    r"\(x = 5\)."),
  note="The source writes the current as (5t^2 - 2t + 3) in the question but 5t^2 + 2t + C in the working; the working's derivative (10t - 2) and the answer 5 follow the question, so the working is typed with the question's signs.")

at(14)

q(24, "Dual Nature of Radiation and Matter",
  p(r"A beam of electrons of energy E scatters from a target having atomic spacing of 1&Aring;. The first maximum intensity occurs at \(\theta = 60^\circ\). Then E (in eV) is&hellip;&hellip;..",
    r"(Planck constant h = 6.64 &times; 10<sup>&minus;34</sup> Js, 1 eV = 1.6 &times; 10<sup>&minus;19</sup> J, electron mass m = 9.1 &times; 10<sup>&minus;31</sup> kg)."),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(2d\sin\theta = n\lambda\)",
    r"\(2d\frac{\sqrt{3}}{2} = (1)\lambda\)",
    r"\(d = 1\,\text{\AA}\)",
    r"\(\lambda = \sqrt{3}\,\text{\AA}\)",
    r"\(\sqrt{3} = \sqrt{\frac{150}{V}}\)",
    r"\(V = 50\) volt",
    r"\(E = 50\) eV."))

q(25, "Ray Optics and Optical Instruments",
  p(r"A compound microscope consists of an objective lens of focal length 1 cm and an eye piece of focal length 5 cm with a separation of 10 cm. The distance between an object and the objective lens, at which the strain on the eye is minimum is \(\frac{n}{40}\) cm. The value of n is&hellip;&hellip;&hellip;&hellip;"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(L = 10\)",
    r"\(v_e = \infty\)",
    r"\(u_e = f_e = 5\)",
    r"\(v_0 = 10 - 5 = 5\)",
    r"\(\frac{1}{v_0} - \frac{1}{u_0} = \frac{1}{f_0}\)",
    r"\(\frac{1}{5} - \frac{1}{u_0} = \frac{1}{1}\)",
    r"\(u_0 = -\frac{5}{4}\) cm",
    r"\(\frac{5}{4} = \frac{n}{40}\)",
    r"\(n = 50\)."))

paper.save()
