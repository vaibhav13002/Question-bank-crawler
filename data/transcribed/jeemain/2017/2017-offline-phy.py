"""2 Apr 2017 (offline, Code A), Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-offline-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Mechanical Properties of Solids",
  p(r"A man grows into a giant such that his linear dimensions increase by a factor of 9. Assuming that his density remains same, the stress in the leg will change by a factor of-"),
  opts("9", r"\(\frac{1}{9}\)", "81", r"\(\frac{1}{81}\)"),
  ["A"],
  p("Let volume of man is Lbh",
    r"As all dimension increases by a factor (K = 9) keeping the density constant",
    r"Stress on his legs \(= \frac{\text{weight}}{\text{area}} = \frac{V\rho g}{A}\)",
    r"Initial stress \(= \text{Stress}_1 = \frac{V\rho g}{A}\)",
    r"Final stress \(= \text{Stress}_2 = \frac{K^3 V\rho g}{K^2 A}\)",
    r"\(\text{Stress}_2 = K\ \text{Stress}_1\)",
    "Where (K = 9)",
    "So stress is changed by a factor 9."))

q(2, "Motion in a Straight Line",
  p("A body is thrown vertically upwards. Which one of the following graphs correctly represent the velocity <i>vs</i> time ?"),
  opts(img(2, 1, (215, 1040, 350, 1160), "velocity v against time t: a straight line rising from the origin to a peak and then falling back to the t axis, arrows marked along both parts"),
       img(2, 1, (470, 1040, 610, 1160), "velocity v against time t: lines from a point on the t axis running up-left and down-left, forming a triangle opening to the left, with arrows"),
       img(2, 1, (725, 1040, 870, 1160), "velocity v against time t: a single straight line starting at positive v on the v axis and sloping steadily downward through the t axis into negative v, with arrows"),
       img(2, 1, (965, 1040, 1100, 1160), "velocity v against time t: a line falling from positive v to zero at a point on the t axis, then rising again as a straight line (a V shape), with arrows")),
  ["C"],
  p(r"\(v = u - gt\) (straight line graph)",
    img(2, 1, (185, 1220, 400, 1365), "v against t: a straight line starting at positive v on the v axis and sloping down through the t axis, with arrows along it")))

at(2)

q(3, "Work, Energy and Power",
  p(r"A body of mass \(m = 10^{-2}\) kg is moving in a medium and experiences a frictional force \(F = -kv^2\). Its initial speed is \(v_0 = 10\ \text{ms}^{-1}\). If, after 10 s, its energy is \(\frac{1}{8}mv_0^2\), the value of k will be-"),
  opts(r"\(10^{-3}\ \text{kg m}^{-1}\)", r"\(10^{-3}\ \text{kg s}^{-1}\)", r"\(10^{-4}\ \text{kg m}^{-1}\)", r"\(10^{-1}\ \text{kg m}^{-1}\text{s}^{-1}\)"),
  ["C"],
  p(r"\(a = -\frac{kv^2}{m}\)",
    r"\(\frac{dv}{dt} = -\frac{kv^2}{m}\)",
    r"\(\int_{10}^{v}\frac{dv}{v^2} = -\frac{k}{m}\int_0^{10}dt\)",
    r"\(\left[-\frac{1}{v}\right]_{10}^{v} = -\frac{k}{m}\times 10\)",
    r"\(-\left[\frac{1}{v} - \frac{1}{10}\right] = \frac{k}{10^{-2}}\times 10\)",
    r"\(-\frac{1}{v} + \frac{1}{10} = -k \times 1000\)",
    "According to question",
    r"\(KE = \frac{1}{2}mv^2 = \frac{1}{8}mv_0^2\)",
    r"\(v = \frac{v_0}{2} = \frac{10}{2}\)",
    r"\(-\frac{1}{10}\times 2 + \frac{1}{10} = -k \times 1000\)",
    r"\(\frac{1}{10} = k \times 1000\)",
    r"\(k = 10^{-4}\)"))

q(4, "Work, Energy and Power",
  p(r"A time dependent force \(F = 6t\) acts on a particle of mass 1 kg. If the particle starts from rest, the work done by the force during the first 1 sec. will be-"),
  opts("4.5 J", "22 J", "9 J", "18 J"),
  ["A"],
  p(r"\(a = \frac{6t}{1} = 6t\)",
    r"\(\frac{dv}{dt} = 6t\)",
    r"\(v = \left[\frac{6t^2}{2}\right]_0^1 = 3 \times 1^2 = 3\)",
    r"\(KE = \frac{1}{2}\times 1 \times 3^2 = 4.5\)",
    r"\(W = \Delta KE = 4.5 - 0 = 4.5\) Joule"))

at(3)

q(5, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a uniform cylinder of length \(l\) and radius R about its perpendicular bisector is I. What is the ratio \(l\)/R such that the moment of inertia is minimum ?"),
  opts(r"\(\sqrt{\frac{3}{2}}\)", r"\(\frac{\sqrt{3}}{2}\)", "1", r"\(\frac{3}{\sqrt{2}}\)"),
  ["A"],
  p(img(5, 3, (185, 315, 550, 480), "a uniform cylinder of length l and radius R lying horizontally, with its axis and the perpendicular bisector drawn as lines through it"),
    "Moment of inertia of cylinder about perpendicular bisector is I",
    r"\(I = M\left[\frac{L^2}{12} + \frac{R^2}{4}\right]\)",
    "For given mass and density",
    r"\(M = \pi R^2 L\rho\)",
    r"\(R^2 = \frac{M}{\pi L\rho}\)",
    r"\(I = M\left[\frac{L^2}{12} + \frac{M}{4\pi L\rho}\right]\)",
    "For maxima or minima of I",
    r"\(\frac{dI}{dL} = 0\)",
    r"\(\frac{dI}{dL} = M\left[\frac{2L}{12} - \frac{M}{4\pi L^2\rho}\right] = 0\)",
    r"\(\frac{L}{6} = \frac{M}{4\pi L^2\rho}\)",
    r"\(\frac{L}{6} = \frac{\pi R^2 L\rho}{4\pi L^2\rho}\)",
    r"\(\frac{L^2}{R^2} = \frac{3}{2}\)",
    r"\(\frac{L}{R} = \sqrt{\frac{3}{2}}\)"))

at(4)

q(6, "System of Particles and Rotational Motion",
  p(r"A slender uniform rod of mass M and length \(l\) is pivoted at one end so that is can rotate in vertical plane (see figure). There is negligible friction at the pivot. The free end is held vertically above the pivot and then released. The angular acceleration of the rod when it makes an angle \(\theta\) with the vertical is-",
    img(6, 4, (500, 195, 730, 375), "a rod pivoted at the origin of x and z axes, inclined at angle theta to the vertical z axis, with a curved arrow showing its rotation about the pivot")),
  opts(r"\(\frac{3g}{2l}\sin\theta\)", r"\(\frac{2g}{3l}\sin\theta\)", r"\(\frac{3g}{2l}\cos\theta\)", r"\(\frac{2g}{3l}\cos\theta\)"),
  ["A"],
  p(img(6, 4, (250, 585, 460, 790), "the rod pivoted at the origin making angle theta with the vertical z axis, angular acceleration alpha shown by a curved arrow, weight mg acting down at the centre at distance l/2, and the horizontal distance (l/2) sin theta from the pivot marked"),
    r"\(\tau = mg\frac{l}{2}\sin\theta\)",
    r"\(\tau = I\alpha\)",
    r"\(mg\frac{l}{2}\sin\theta = \frac{ml^2}{3}\alpha\)",
    r"\(\alpha = \frac{3}{2}\frac{g}{l}\sin\theta\)"))

q(7, "Gravitation",
  p("The variation of acceleration due to gravity g with distance d from centre of the earth is best represented by (R = Earth's radius)-"),
  opts(img(7, 4, (214, 1130, 380, 1243), "graph of g against d: a curve rising from the origin O, getting steeper as d increases"),
       img(7, 4, (727, 1130, 890, 1243), "graph of g against d: g rises as a concave-up curve from O to a peak at d = R (dashed vertical line), then falls as a decaying curve"),
       img(7, 4, (214, 1248, 380, 1362), "graph of g against d: g rises as a curve from O to a peak at d = R (dashed vertical line), then falls as a straight line"),
       img(7, 4, (727, 1248, 890, 1362), "graph of g against d: g rises as a straight line from O to a peak at d = R (dashed vertical line), then falls as a decaying curve")),
  ["D"],
  p(img(7, 5, (255, 245, 420, 365), "a circle of radius R with a radius drawn as an arrow from the centre"),
    r"\(g = \frac{GM}{r^2}\) when \(r \gt R\)",
    r"\(g = \frac{GMr}{R^3}\) when \(r \lt R\)",
    img(7, 5, (255, 500, 415, 615), "graph of g against r: g proportional to r as a straight line up to r = R, then g proportional to 1/r squared as a decaying curve")))

at(5)

q(8, "Thermal Properties of Matter",
  p(r"A copper ball of mass 100 gm is at a temperature T. It is dropped in a copper calorimeter of mass 100 gm, filled with 170 gm of water at room temperature. Subsequently, the temperature of the system is found to be 75ºC. T is given by- (Given : room temperature = 30ºC, specific heat of copper = 0.1 cal/gmºC)"),
  opts("800ºC", "885ºC", "1250ºC", "825ºC"),
  ["B"],
  p("Total heat gain = Total heat loss",
    r"\(100 \times 0.1\,(75 - 30) + 170 \times 1 \times (75 - 30) = 100 \times 0.1\,(T - 75)\)",
    r"\(10 \times 45 + 170 \times 45 = 10T - 750\)",
    r"\(1200 + 7650 = 10\,T\)",
    "T = 885ºC"))

q(9, "Thermal Properties of Matter",
  p(r"An external pressure P is applied on a cube at 0ºC so that it is equally compressed from all sides. K is the bulk modulus of the material of the cube and \(\alpha\) is its coefficient of linear expansion. Suppose we want to bring the cube to its original size by heating. The temperature should be raised by-"),
  opts(r"\(\frac{P}{3\alpha K}\)", r"\(\frac{P}{\alpha K}\)", r"\(\frac{3\alpha}{PK}\)", r"\(3PK\alpha\)"),
  ["A"],
  p(r"\(B = \frac{-P}{\frac{dV}{V}}\)",
    r"\(\frac{dV}{V} = \frac{-P}{B}\)",
    r"\(dV = \frac{-PV}{B}\)",
    r"By heating we have to increase the volume by \(\frac{PV}{B}\)",
    r"\(\Delta V = V\gamma\Delta T = V \times 3\alpha\,\Delta T\)",
    r"\(V \times 3\alpha\Delta T = \frac{PV}{B}\)",
    r"\(\Delta T = \frac{P}{3\alpha B}\)",
    "Here B = K",
    r"\(\therefore\ \Delta T = \frac{P}{3\alpha B}\)"))

at(6)

q(10, "Kinetic Theory",
  p(r"\(C_p\) and \(C_v\) are specific heats at constant pressure and constant volume respectively. It is observed that",
    r"\(C_p - C_v = a\) for hydrogen gas",
    r"\(C_p - C_v = b\) for nitrogen gas",
    "The correct relation between a and b is-"),
  opts(r"\(a = \frac{1}{14}b\)", "a = b", "a = 14 b", "a = 28 b"),
  ["C"],
  p(r"\(C_p - C_v = R\)",
    r"If \(C_p\) and \(C_v\) are molar specific heat",
    r"But if \(C_p\) and \(C_v\) are specific heat i.e. gram specific heat then",
    r"\(C = MS_g\) \(\{Q = 1C\Delta T \Rightarrow Q = MS_g\Delta T \Rightarrow C = MS_g\}\)",
    r"\(S_g = \frac{C}{M}\)",
    r"\(MS_{gp} - MS_{gv} = R\)",
    r"\(S_{gp} - S_{gv} = \frac{R}{M}\)",
    r"\(\frac{R}{2} = a\)",
    r"\(\frac{R}{28} = b\)",
    r"\(14 = \frac{a}{b}\)",
    r"\(a = 14\,b\)"))

at(7)

q(11, "Kinetic Theory",
  p(r"The temperature of an open room of volume 30 m<sup>3</sup> increases from 17°C to 27°C due to the sunshine. The atmospheric pressure in the room remains \(1 \times 10^5\) Pa. In \(n_i\) and \(n_f\) are the number of molecules in the room before and after heating, the \(n_f - n_i\) will be :"),
  opts(r"\(-1.61 \times 10^{23}\)", r"\(1.38 \times 10^{23}\)", r"\(2.5 \times 10^{25}\)", r"\(-2.5 \times 10^{25}\)"),
  ["D"],
  p(r"\(PV = nRT\)",
    r"\(n = \frac{PV}{RT}\)",
    r"\(T_i = 273 + 17 = 290\) K",
    r"\(T_f = 273 + 27 = 300\) K",
    r"\(n_f - n_i = \frac{10^5 \times 30}{8.314}\left[\frac{1}{300} - \frac{1}{290}\right] \times 6.023 \times 10^{23}\)",
    r"\(= \frac{3 \times 10^6}{8.314}\left[\frac{-10}{300 \times 290}\right] \times 6.023 \times 10^{23}\)",
    r"\(= -\frac{3 \times 10^{27} \times 6.023}{8.314 \times 3 \times 29}\)",
    r"\(= -\frac{6.023 \times 10^{27}}{8.314 \times 29}\)",
    r"\(= -0.025 \times 10^{27}\)",
    r"\(= -2.5 \times 10^{25}\)"))

q(12, "Oscillations",
  p(r"A particle is executing simple harmonic motion with a time period T. At time t = 0 it is at its position of equilibrium. The kinetic energy - time graph of the particle will look like :"),
  opts(img(12, 7, (220, 1005, 510, 1110), "KE against t: two equal arches on the t axis starting at the origin, the first ending at T and the second at the next mark T, with T/2 marked under the first arch"),
       img(12, 7, (730, 1005, 1020, 1110), "KE against t: an arch from the origin returning to zero at T, then rising again as a curve after T"),
       img(12, 7, (212, 1145, 510, 1255), "KE against t: KE starts at a maximum on the KE axis, falls to zero at T/2, rises to a hump and falls to zero again, with T/2 and T marked on the t axis"),
       img(12, 7, (726, 1145, 1020, 1255), "KE against t: KE starts at a maximum on the KE axis, falls to zero at T/4, rises to a hump, falls to zero again at T/2, with T/4, T/2 and T marked on the t axis")),
  ["D"],
  p(r"\(x = A\sin\omega t\)",
    r"\(v = \frac{dx}{dt} = A\omega\cos\omega t\)",
    r"\(KE = \frac{1}{2}mA^2\omega^2\cos^2\omega t\)",
    r"\(= \frac{1}{2}mA^2\omega^2\cos^2\frac{2\pi}{T}t\)",
    img(12, 8, (176, 320, 480, 435), "KE against t: KE starts at a maximum on the KE axis, falls to zero at T/4, rises to a hump and falls to zero at T/2, and rises again, with T/4, T/2 and T marked on the t axis")))

at(8)

q(13, "Waves",
  p(r"An observer is moving with half the speed of light towards a stationary microwave source emitting waves at frequency 10 GHz. What is the frequency of the microwave measured by the observer ? (speed of light = \(3 \times 10^8\ \text{ms}^{-1}\))"),
  opts("10.1 GHz", "12.1 GHz", "17.3 GHz", "15.3 GHz"),
  ["C"],
  p("According to theory of relativity",
    r"\(f_{app} = \left[\frac{1 + \frac{v}{c}}{\sqrt{1 - \frac{v^2}{c^2}}}\right]f\) (for approach)",
    r"\(= \frac{1 + \frac{c/2}{c}}{\sqrt{1 - \left(\frac{c/2}{c}\right)^2}} \times 10\ \text{GHz}\)",
    r"\(= \frac{\frac{3}{2}}{\sqrt{\frac{3}{4}}} \times 10\ \text{GHz}\)",
    r"\(= \sqrt{3} \times 10\ \text{GHz}\)",
    r"\(f_{app} = 17.32\) GHz"))

q(14, "Electric Charges and Fields",
  p(r"An electric dipole has fixed dipole moment \(\vec{p}\), which makes angle \(\theta\) with respect to x-axis. When subjected to an electric field \(\vec{E}_1 = E\hat{i}\), it experience a torque \(\vec{T}_1 = \tau\hat{k}\). When subjected to another electric field \(\vec{E}_2 = \sqrt{3}\,E_1\hat{j}\) it experiences a torque \(\vec{T}_2 = -\vec{T}_1\). The angle \(\theta\) is."),
  opts(r"30°", r"45°", r"60°", r"90°"),
  ["C"],
  p(img(14, 8, (185, 1305, 400, 1418), "a dipole p drawn at angle theta to the x axis, with the electric field E1 = E drawn as an arrow along +x above it"),
    r"\(\tau = \vec{T}_1 = PE\sin\theta\ \hat{k}\)",
    img(14, 9, (185, 145, 340, 290), "a dipole p at angle theta to the x axis, with the electric field E2 = root 3 E1 drawn as an arrow along +y"),
    r"\(\tau = \vec{T}_2 = P\sqrt{3}E\cos\theta(-\hat{k})\)",
    r"\(PE\sin\theta\,(\hat{k}) = -P\sqrt{3}E\cos\theta(-\hat{k})\)",
    r"\(PE\sin\theta = \sqrt{3}E\cos\theta\)",
    r"\(\tan\theta = \sqrt{3}\)",
    r"\(\theta = 60°\)"))

at(9)

q(15, "Electrostatic Potential and Capacitance",
  p(r"A capacitance of 2 \(\mu\)F is required in an electrical circuit across a potential difference of 1.0 kV. A large number of 1\(\mu\)F capacitors are available which can withstand a potential difference of not more than 300 V. The minimum number of capacitors required to achieve this is :"),
  opts("2", "16", "24", "32"),
  ["D"],
  p(img(15, 9, (440, 735, 820, 940), "m parallel rows of capacitors, each row having n capacitors in series, joined at both ends"),
    r"Potential on each capacitor \(V = \frac{1000}{n}\)",
    r"\(\frac{1000}{n} = 300\)",
    r"\(n = \frac{10}{3} \approx 4\)",
    r"\(C_{eq} = \frac{C}{n}\times m\)",
    r"\(\frac{1}{n}\times m = 2\)",
    r"\(m = n \times 2 = 4 \times 2 = 8\)",
    "Minimum number of capacitor = 8 × 4 = 32"))

at(10)

q(16, "Electrostatic Potential and Capacitance",
  p("In the given circuit diagram when the current reaches steady state in the circuit, the charge on the capacitor of capacitance C will be:",
    img(16, 10, (510, 160, 715, 325), "a circuit with a cell of emf E and resistance r in the top branch, a capacitor C in series with resistance r1 in the middle branch, and a resistance r2 in the bottom branch, all in parallel")),
  opts("CE", r"\(CE\frac{r_1}{(r_2 + r)}\)", r"\(CE\frac{r_2}{(r + r_2)}\)", r"\(CE\frac{r_1}{(r_1 + r)}\)"),
  ["C"],
  p(img(16, 10, (510, 515, 715, 680), "the same circuit with the steady current i drawn through the cell, r and r2 and no current in the capacitor branch"),
    "At steady state current through capacitor branch become zero.",
    r"\(i = \frac{E}{r + r_2}\)",
    r"Potential difference across capacitor \(\Delta V\)",
    r"\(\Delta V = ir_2\)",
    r"\(\Delta V = \left(\frac{E}{r + r_2}\right)r_2\)",
    r"charge on capacitor \(= C\,\Delta V\)",
    r"\(= CE\left(\frac{r_2}{r + r_2}\right)\)"))

q(17, "Current Electricity",
  p(r"In the above circuit the current in each resistance is :",
    img(17, 10, (460, 1100, 775, 1275), "a circuit of six 2 V cells, three in the top wire and three in the bottom wire, with three 1 ohm resistors connected vertically between the top and bottom wires")),
  opts("1 A", "0.25 A", "0.5 A", "0 A"),
  ["D"],
  p(img(17, 11, (460, 140, 780, 305), "the same circuit with potentials marked: 6 on the left wire, 4, 2 and 0 at the tops and bottoms of the three resistors"),
    "Potential difference across each resistor is zero so current in each resistor also zero."))

at(11)

q(18, "Magnetism and Matter",
  p(r"A magnetic needle of magnetic moment \(6.7 \times 10^{-2}\ \text{Am}^2\) and moment of inertia \(7.5 \times 10^{-6}\ \text{kg m}^2\) is performing simple harmonic oscillations in a magnetic field of 0.01 T. Time taken for 10 complete oscillations is :"),
  opts("6.65 s", "8.89 s", "6.98 s", "8.76 s"),
  ["A"],
  p(r"\(|\vec{M}| = 6.7 \times 10^{-2}\ \text{Am}^2\)",
    r"\(I = 7.5 \times 10^{-6}\ \text{kg m}^2,\ B = 0.01\) T",
    r"\(\tau = -MB\sin\theta\)",
    r"\(I\alpha = -MB\theta\) (for small oscillations)",
    r"\(\alpha = \left(\frac{MB}{I}\right)\theta \Rightarrow \omega = \sqrt{\frac{MB}{I}} \Rightarrow T = 2\pi\sqrt{\frac{I}{MB}}\)",
    r"\(T = 2\pi\sqrt{\frac{7.5 \times 10^{-6}}{6.7 \times 10^{-2} \times 0.01}}\)",
    r"\(\Rightarrow T = 0.6644\) sec",
    r"Time for 10 oscillation \(\Delta t = 10\,T \Rightarrow \Delta t = 6.65\) sec"))

q(19, "Moving Charges and Magnetism",
  p(r"When a current of 5 mA is passed through a galvanometer having a coil of resistance 15\(\Omega\), it shows full scale deflection. The value of the resistance to be put in series with the galvanometer to convert it into a voltmeter of range 0 – 10 V is"),
  opts(r"\(1.985 \times 10^3\ \Omega\)", r"\(2.045 \times 10^3\ \Omega\)", r"\(2.535 \times 10^3\ \Omega\)", r"\(4.005 \times 10^3\ \Omega\)"),
  ["A"],
  p(r"\(I_{g\,max} = 5\) mA, \(R_g = 15\ \Omega\)",
    "Range of voltmeter = 10 volt",
    img(19, 11, (190, 1145, 390, 1230), "a galvanometer of resistance Rg in series with a resistance RH, carrying current Ig, with the potential difference delta V marked across the combination"),
    r"\(\Delta V = I_g(R_g + R_H)\)",
    r"Range \(\Delta V_{max} = I_{g\,max}(R_g + R_H)\)",
    r"\(10 = 5 \times 10^{-3}(15 + R_H)\)",
    r"\(R_H = 1985\ \Omega\)",
    r"\(R_H = 1.985 \times 10^3\ \Omega\)"))

at(12)

q(20, "Electromagnetic Induction",
  p(r"In a coil of resistance 100 \(\Omega\), a current is induced by changing the magnetic flux through it as shown in the figure. The magnitude of change in flux through the coil is :",
    img(20, 12, (480, 165, 740, 340), "graph of current (amp.) against time: a straight line falling from 10 A at t = 0 to zero at t = 0.5 s")),
  opts("200 Wb", "225 Wb", "250 Wb", "275 Wb"),
  ["C"],
  p(r"Emf = iR",
    r"\(-\frac{d\phi}{dt} = iR\)",
    r"\(\int(-d\phi) = \int(i\,dt)\,R\)",
    r"\((-\Delta\phi) = R\int_0^{0.5}i\,dt\)",
    r"\(|(-\Delta\phi)| = R\) (area of i – t curve)",
    r"\(\Delta\phi = R\left(\frac{1}{2}\times 0.5 \times 10\right)\)",
    r"\(\Delta\phi = 100\,(2.5)\)",
    r"\(\Delta\phi = 250\) Wb"))

q(21, "Dual Nature of Radiation and Matter",
  p(r"An electron beam is accelerated by a potential difference V to hit a metallic target to produce X-ray. It produces continuous as well as characteristic X-rays. If \(\lambda_{min}\) is the smallest possible wavelength of X-ray in the spectrum, the variation of \(\log\lambda_{min}\) with \(\log V\) is correctly represented in -"),
  opts(img(21, 12, (215, 1192, 500, 1365), "graph of log lambda-min against log V: a straight line with negative slope starting at positive log lambda-min and falling to the log V axis"),
       img(21, 12, (725, 1195, 1010, 1365), "graph of log lambda-min against log V: a straight line with positive slope starting at the origin"),
       img(21, 13, (215, 105, 500, 275), "graph of log lambda-min against log V: a straight line with small positive slope starting at positive log lambda-min"),
       img(21, 13, (725, 105, 1010, 275), "graph of log lambda-min against log V: a horizontal straight line at positive log lambda-min")),
  ["A"],
  p(img(21, 13, (180, 340, 480, 510), "graph of log lambda-min against log V: a straight line with negative slope falling to the log V axis"),
    r"K.E. = eV (K.E. = kinetic energy of electron)",
    r"\(E_{P_{max}} = K.E.\)",
    r"\(\frac{hc}{\lambda_{min}} = eV \Rightarrow \lambda_{min}V = \left(\frac{hc}{e}\right) = \text{constant}\)",
    r"\(\ell n\,\lambda_{min} + \ell n\,V = \ell n\ \text{constant}\)",
    r"\(\ell n\,\lambda_{min} = -\ell n\,V + \ell n\ (\text{constant})\)",
    "Straight line of – ve slope"))

q(22, "Ray Optics and Optical Instruments",
  p(r"A diverging lens with magnitude of focal length 25 cm is placed at a distance of 15 cm from a converging lens of magnitude of focal length 20 cm. A beam of parallel light falls on the diverging lens. The final image formed as -"),
  opts("real and at a distance of 40 cm from convergent lens", "virtual and at a distance of 40 cm from convergent lens",
       "real and at a distance of 40 cm from the divergent lens", "real and at a distance of 6 cm from the convergent lens"),
  ["A"],
  p(img(22, 13, (185, 1010, 670, 1225), "parallel rays falling on a diverging lens of f = 25 cm and then on a converging lens of f = 20 cm placed 15 cm away; the diverging lens makes the rays appear to come from its focus on the incident side"),
    "Image form by diverging is at the focus of diverging lens.",
    "Now image form by diverging act as a source for converging lens.",
    r"For converging lens object real at a distance 40 cm from it which is at (2\(f\)).",
    r"\(u = -2f,\ f = +f,\ v = +2f\) \(\left(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\right)\)",
    r"Final image real at a distance \(2f\) = 40 cm from converging lens."))

at(14)

q(23, "Wave Optics",
  p(r"In a Young's double slit experiment, slits are separated by 0.5 mm, and the screen is placed 150 cm away. A beam of light consisting of two wavelengths, 650 nm and 520 nm, is used to obtain interference fringes on the screen. The least distance from the common central maximum to the point where the bright fringes due to both the wavelengths coincide is -"),
  opts("1.56 mm", "7.8 mm", "9.75 mm", "15.6 mm"),
  ["B"],
  p(r"d = 0.5 mm, D = 1.5 m, \(\lambda_1\) = 650 nm, \(\lambda_2\) = 520 nm",
    r"\(\beta_1 = \frac{\lambda_1 D}{d} = \frac{650 \times 10^{-9} \times 1.5}{0.5 \times 10^{-3}} = 1.95\) mm",
    r"\(\beta_2 = \frac{\lambda_2 D}{d} = \frac{520 \times 10^{-9} \times 1.5}{0.5 \times 10^{-3}} = 1.56\) mm",
    r"Least distance where their maxima again coincides from central maxima is = LCM of \(\beta_1\) & \(\beta_2\) = 7.8 mm"))

q(24, "Dual Nature of Radiation and Matter",
  p(r"A particle A of mass m and initial velocity v collides with a particle B of mass \(\frac{m}{2}\) which is at rest. The collision is head on, and elastic. The ratio of the de-Broglie wavelengths \(\lambda_A\) to \(\lambda_B\) after the collision is -"),
  opts(r"\(\frac{\lambda_A}{\lambda_B} = \frac{1}{3}\)", r"\(\frac{\lambda_A}{\lambda_B} = 2\)", r"\(\frac{\lambda_A}{\lambda_B} = \frac{2}{3}\)", r"\(\frac{\lambda_A}{\lambda_B} = \frac{1}{2}\)"),
  ["B"],
  p(img(24, 14, (185, 790, 800, 865), "particle A of mass m moving with velocity v towards particle B of mass m/2 at rest; after collision A moves with velocity v1 and B with velocity v2, both in the same direction"),
    r"\(v_1 = \frac{m - m/2}{m + m/2}v + 0\)",
    r"\(v_1 = \frac{m/2}{3m/2}v\)",
    r"\(v_1 = \frac{v}{3}\)",
    "Similarly",
    r"\(v_2 = 0 + \frac{2m}{m + m/2}\times v\)",
    r"\(v_2 = \frac{2m}{3m/2}v\)",
    r"\(v_2 = \frac{4}{3}v\)",
    r"\(\because\ \lambda_1 = \frac{h}{m_1 v_1},\ \lambda_2 = \frac{h}{m_2 v_2}\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{m_2 v_2}{m_1 v_1} = \frac{m/2}{m}\cdot\frac{4v/3}{v/3} = 2\)"))

at(15)

q(25, "Atoms",
  p(r"Some energy levels of a molecule are shown in the figure. The ratio of the wavelength \(r = \frac{\lambda_1}{\lambda_2}\), is given by -",
    img(25, 15, (480, 170, 790, 420), "energy level diagram with levels at -E, -4E/3 (dashed), -2E and -3E; transition lambda 2 is a downward arrow from -E to -4E/3 and transition lambda 1 is a downward arrow from -E to -2E")),
  opts(r"\(r = \frac{4}{3}\)", r"\(r = \frac{2}{3}\)", r"\(r = \frac{3}{4}\)", r"\(r = \frac{1}{3}\)"),
  ["D"],
  p(r"\(\frac{hc}{\lambda_1} = (-E) - (-2E)\)",
    r"\(\frac{hc}{\lambda_1} = E\) ....(i)",
    r"\(\frac{hc}{\lambda_2} = (-E) - \left(-\frac{4E}{3}\right) = -E + \frac{4E}{3} = \frac{-3E + 4E}{3} = \frac{E}{3}\) ....(ii)",
    "By (i) & (ii)",
    r"\(r = \frac{\lambda_1}{\lambda_2} = \frac{\frac{hc}{E}}{\frac{hc}{E/3}} = \frac{1}{3}\)"))

q(26, "Nuclei",
  p(r"A radioactive nucleus A with a half life T, decays into a nucleus B. At t = 0, there is no nucleus B. At sometime t, the ratio of the number of B to that of A is 0.3. Then, t is given by -"),
  opts(r"\(t = \frac{T}{2}\frac{\log 2}{\log 1.3}\)", r"\(t = T\frac{\log 1.3}{\log 2}\)", r"\(t = T\log(1.3)\)", r"\(t = \frac{T}{\log(1.3)}\)"),
  ["B"],
  p(r"\(A \longrightarrow B\)",
    r"\(A = A_0 e^{-\lambda t}\); \(B = A_0(1 - e^{-\lambda t})\); \(\frac{B}{A} = \frac{A_0(1 - e^{-\lambda t})}{A_0 e^{-\lambda t}}\)",
    r"\(0.3 = e^{\lambda t} - 1\)",
    r"\(e^{\lambda t} = 1.3\)",
    r"\(\lambda t = \ln(1.3)\)",
    r"\(\frac{\ln(2)}{T}t = \ln(1.3)\)",
    r"\(t = T\frac{\ln(1.3)}{\ln(2)} \Rightarrow t = \frac{T\log(1.3)}{\log(2)}\)"))

at(16)

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a common emitter amplifier circuit using an n-p-n transistor, the phase difference between the input and the output voltages will be -"),
  opts("45º", "90º", "135º", "180º"),
  ["D"],
  p("In C-E amplifier phase difference between input-output voltage is 180º."))

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In amplitude modulation, sinusoidal carrier frequency used is denoted by \(\omega_c\) and the signal frequency is denoted \(\omega_m\). The bandwidth (\(\Delta\omega_m\)) of the signal is such that \(\Delta\omega_m \ll \omega_c\). Which of the following frequencies is not contained in the modulated wave?"),
  opts(r"\(\omega_m\)", r"\(\omega_c\)", r"\(\omega_m + \omega_c\)", r"\(\omega_c - \omega_m\)"),
  ["A"],
  p(img(28, 16, (185, 500, 620, 700), "frequency spectrum of the modulated wave: a lower side band LSB (dashed line) at omega c minus omega m, a solid carrier line at omega c, and an upper side band USB (dashed line) at omega c plus omega m"),
    r"because \(\Delta\omega_m \ll \omega_c\)",
    r"\(\therefore\ \omega_m\) is not present in modulated wave."))

q(29, "Current Electricity",
  p(r"Which of the following statements is <b>false</b> ?"),
  opts("Wheatstone bridge is the most sensitive when all the four resistances are of the same order of magnitude",
       "In a balanced Wheatstone bridge if the cell and the galvanometer are exchanged, the null point is disturbed",
       "A rheostat can be used as a potential divider", "Kirchhoff's second law represents energy conservation"),
  ["B"],
  p("(I)", img(29, 16, (185, 1068, 505, 1350), "Wheatstone bridge with resistances P, Q, R, S, the galvanometer G between the top and bottom junctions, and the cell connected across the junctions A and B"),
    "(II)", img(29, 16, (630, 1095, 960, 1350), "Wheatstone bridge with resistances P, Q, R, S, the galvanometer G now connected across the left and right junctions, and the cell connected across the top and bottom junctions"),
    r"In I<sup>st</sup> case for balance",
    r"\(\frac{P}{R} = \frac{Q}{S}\)",
    r"\(\frac{P}{Q} = \frac{R}{S}\) ....(i)",
    r"In II<sup>nd</sup> case for balance",
    r"\(\frac{P}{Q} = \frac{R}{S}\) ....(ii)",
    "In both case",
    "Null point is same."))

at(17)

q(30, "Experimental Skills",
  p(r"The following observations were taken for determining surface tension T of water by capillary method :",
    r"diameter of capillary, \(D = 1.25 \times 10^{-2}\) m",
    r"rise of water, \(h = 1.45 \times 10^{-2}\) m.",
    r"Using \(g = 9.80\ \text{m/s}^2\) and the simplified relation \(T = \frac{rhg}{2} \times 10^3\) N/m, the possible error in surface tension is closest to -"),
  opts("0.15%", "1.5%", "2.4%", "10%"),
  ["B"],
  p(r"\(D = 1.25 \times 10^{-2}\) m, \(\Delta D = 0.01 \times 10^{-2}\) m, \(h = 1.45 \times 10^{-2}\) m, \(\Delta h = 0.01 \times 10^{-2}\) m",
    r"\(g = 9.80\ \text{m/s}^2\)",
    r"\(T = \frac{rhg}{2} \times 10^3\) N/m",
    r"\(Tr^{-1}h^{-1} = \frac{g}{2} \times 10^3\)",
    r"\(Tr^{-1}h^{-1} = \text{constant}\)",
    r"\(\frac{\Delta T}{T} - \frac{\Delta r}{r} - \frac{\Delta h}{h} = 0\)",
    r"\(\frac{\Delta T}{T} = \left(\frac{\Delta r}{r} + \frac{\Delta h}{h}\right)\)",
    r"\(\frac{\Delta T}{T} = \left(\frac{0.01 \times 10^{-2}}{1.25 \times 10^{-2}}\right) + \left(\frac{0.01 \times 10^{-2}}{1.45 \times 10^{-2}}\right)\)  [\(D = 2r,\ \Delta D = 2\Delta r,\ \frac{\Delta D}{D} = \frac{\Delta r}{r}\)]",
    r"% error \(= \frac{\Delta T}{T} \times 100\)",
    r"\(\approx 1.5\ \%\)"))

paper.save()
