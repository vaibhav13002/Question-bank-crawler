"""11 Jan 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Ray Optics and Optical Instruments",
  p(r"The variation of refractive index of a crown glass thin prism with wavelength of the incident light is shown. Which of the following graphs is the correct one, if \(D_m\) is the angle of minimum deviation?",
    img(1, 1, (460, 462, 770, 666), "graph of refractive index n2 (from 1.510 to 1.535) against wavelength in nm (400 to 700): a curve falling steadily from about 1.531 at 400 nm to about 1.512 at 700 nm")),
  [{"label": "A", "body": img(1, 1, (215, 662, 490, 882), "graph of D_m against wavelength: a curve falling from a high value at 400 nm to a lower value at 700 nm")},
   {"label": "B", "body": img(1, 1, (646, 664, 920, 882), "graph of D_m against wavelength: a curve rising steeply at first and then flattening as wavelength increases")},
   {"label": "C", "body": img(1, 1, (214, 898, 490, 1112), "graph of D_m against wavelength: a curve rising slowly at first and then steeply as wavelength increases")},
   {"label": "D", "body": img(1, 1, (646, 898, 920, 1112), "graph of D_m against wavelength: a U-shaped curve with a minimum near 550 nm")}],
  ["A"],
  p(r"\(D_m \Rightarrow (\mu - 1)A\)",
    r"as \(\lambda\) increases \(\mu\) decreases and hence deviation (\(D_m\)) also decreases"))

q(2, "Oscillations",
  p(r"A particle undergoing simple harmonic motion has time dependent displacement given by \(x(t) = A\sin\frac{\pi t}{90}\). The ratio of kinetic to potential energy of this particle at t = 210 s will be:"),
  opts(r"\(\frac{1}{9}\)", "3", "2", "1"),
  ["A", "B", "C", "D"],
  p(r"P.E \(\Rightarrow \frac{1}{2}KA^2\sin^2\omega t\)",
    r"K.E \(= \frac{1}{2}mv^2 = \frac{1}{2}m(A\omega\cos\omega t)^2\)",
    r"\(\Rightarrow \frac{1}{2}KA^2\cos^2\omega t\)",
    r"\(\frac{K.E}{P.E} = \cot^2\omega t = \cot^2\left[\frac{\pi}{90} \times 210\right]\)",
    r"\(\Rightarrow \cot^2\left(\frac{7\pi}{3}\right)\)",
    r"\(\Rightarrow \frac{1}{3}\)"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets 1/3, which is not among the options)",
  note="The source marks the answer as Bonus; its solution gets 1/3, which matches none of the options. Recorded as BONUS with all four options accepted.")

at(2)

q(3, "Kinetic Theory",
  p(r"A gas mixture consists of 3 moles of oxygen and 5 moles of argon at temperature T. considering only translational and rotational modes, the total internal energy of the system is :"),
  opts("12 RT", "20 RT", "4 RT", "15 RT"),
  ["D"],
  p(r"\(U_{mix} \Rightarrow U_1 + U_2 = \frac{5}{2} \times 3RT + \frac{3}{2} \times 5RT\)",
    r"\(\Rightarrow 15\ RT\)"))

q(4, "Thermal Properties of Matter",
  p(r"Ice at \(-20^\circ\)C is added to 50 g of water at \(40^\circ\)C. When the temperature of the mixture reaches \(0^\circ\)C, it is found that 20 g of ice is still unmelted. The amount of ice added to the water was close to (Specific heat of water = \(4.2\ \text{J/g/}^\circ\text{C}\) Specific heat of Ice = \(2.1\ \text{J/g/}^\circ\text{C}\) Heat of fusion of water at \(0^\circ\)C = 334 J/g)"),
  opts("100 g", "60 g", "50 g", "40 g"),
  ["D"],
  p("Let m mass ice added to water",
    r"\(m \times (2.1) \times 20 + (m - 20) \times 334 = 50 \times 4.2 \times 40\)",
    r"\(42m + 334m - 6680 = 210 \times 40 = 8400\)",
    r"\(m = 40.1\)"))

q(5, "Wave Optics",
  p(r"In a Young's double slit experiment, the path difference, at a certain point on the screen, between two interfering waves is \(\frac{1}{8}\)th of wavelength. The ratio of the intensity at this point to that at the centre of a bright fringe is close to :"),
  opts("0.94", "0.85", "0.74", "0.80"),
  ["B"],
  p("Let intensity of each waves be I",
    "The intensity at the centre of bright fringe is 4I",
    r"\(\Delta x = \frac{\lambda}{8}\)",
    r"\(\Delta\phi = \frac{\Delta x}{\lambda} \times 2\pi = \frac{\lambda/8}{\lambda} \times 2\pi = \frac{\pi}{4}\)",
    r"\(I^1 \Rightarrow I + I + 2I\cos\left(\frac{\pi}{4}\right)\)",
    r"\(\Rightarrow 2I + \sqrt{2}I \Rightarrow 3.41\ I\)",
    r"Ratio \(\Rightarrow \frac{I'}{4I} = \frac{3.41}{4} = 0.85\)"))

at(3)

q(6, "Electrostatic Potential and Capacitance",
  p(r"In the figure shown below, the charge on the left plate of the 10 \(\mu\)F capacitor is \(-30\ \mu\)C. The charge on the right plate of the 6 \(\mu\)F capacitor is :",
    img(6, 3, (365, 172, 860, 275), "a 10 microfarad capacitor in series with a parallel combination of a 6 microfarad capacitor (upper branch) and a 4 microfarad capacitor (lower branch), which is in series with a 2 microfarad capacitor")),
  opts(r"\(+12\ \mu\)C", r"\(+18\ \mu\)C", r"\(-18\ \mu\)C", r"\(-12\ \mu\)C"),
  ["B"],
  p(img(6, 3, (350, 380, 870, 505), "the same circuit with charges marked: -30 microcoulomb on the left plate of the 10 microfarad capacitor, -q and +q on the plates of the 6 microfarad capacitor, and (30-q) and -(30-q) on the plates of the 4 microfarad capacitor"),
    r"Let charge on right plate of \(6\mu\)F capacitor be q",
    r"\(Q = CV\ ;\ V = \frac{Q}{C}\)",
    r"\(\frac{q}{6} = \frac{(30 - q)}{4}\)",
    r"\(4q = 180 - 6q\)",
    r"\(10\,q = 180\)",
    r"\(q = 18\)",
    "NTA has given answer as option (3) but it should be option (2)"),
  key="Verified on review (NTA answer as quoted by Career Point: option 3; Career Point: option 2)",
  note="The 10 uF capacitor's right plate carries +30 uC, so the left plates of the 6 uF and 4 uF capacitors share -30 uC in the ratio 6 : 4, i.e. -18 uC on the 6 uF left plate and +18 uC on its right plate, option 2 (NTA's -18 uC is the left plate).")

q(7, "Thermodynamics",
  p(r"A rigid diatomic ideal gas undergoes an adiabatic process at room temperature. The relation between temperature and volume for this process is \(TV^x\) = constant, then x is :"),
  opts(r"\(\frac{5}{3}\)", r"\(\frac{2}{5}\)", r"\(\frac{3}{5}\)", r"\(\frac{2}{3}\)"),
  ["B"],
  p(r"\(TV^{\gamma - 1}\) = constant (for adiabatic process)",
    r"\(\gamma - 1 = x\)",
    r"\(\gamma\) for diatomic \(= \frac{7}{5}\)",
    r"so \(\frac{7}{5} - 1 = x = \left(\frac{2}{5}\right)\)"))

q(8, "Gravitation",
  p(r"A satellite is revolving in a circular orbit at a height h from the earth surface, such that \(h \ll R\) where R is the earth. Assuming that the effect of earth's atmosphere can be neglected the minimum increase in the speed required so that the satellite could escape from the gravitational field of earth is :"),
  opts(r"\(\sqrt{gR}(\sqrt{2} - 1)\)", r"\(\sqrt{2gR}\)", r"\(\sqrt{gR}\)", r"\(\frac{\sqrt{gR}}{2}\)"),
  ["A"],
  p(r"\(\frac{mv^2}{R} = \frac{GmM}{R^2}\)",
    r"\(v = \sqrt{\frac{GM}{R}}\)",
    r"\(KE_i = \frac{1}{2}mv^2 = \frac{GmM}{2R}\)",
    r"\(P.E_i \Rightarrow -\frac{GMm}{2R}\)",
    r"To escape \(\frac{1}{2}mv'^2 + \left(\frac{-GMm}{R}\right) = 0\)",
    r"\(v' = \sqrt{\frac{2GM}{R}}\)",
    r"Change in velocity \(\Rightarrow v' - v\)",
    r"\(\Rightarrow \sqrt{\frac{2GM}{R}} - \sqrt{\frac{GM}{R}}\)",
    r"\(\Rightarrow \sqrt{\frac{GM}{R}}\left(\sqrt{2} - 1\right)\)",
    r"\(\Rightarrow \sqrt{gR}\left(\sqrt{2} - 1\right)\)"))

at(4)

q(9, "Moving Charges and Magnetism",
  p(r"In an experiment, electrons are accelerated, from rest, by applying a voltage of 500 V. Calculate the radius of the path if a magnetic field 100 mT is then applied. [Charge of the electron = \(1.6 \times 10^{-19}\) C Mass of the electron = \(9.1 \times 10^{-31}\) kg]"),
  opts(r"\(7.5 \times 10^{-4}\) m", r"\(7.5 \times 10^{-3}\) m", "7.5 m", r"\(7.5 \times 10^{-2}\) m"),
  ["A"],
  p(r"\(r = \frac{mv}{qB} \Rightarrow \frac{\sqrt{2mK}}{qB}\)",
    r"\(\Rightarrow \frac{\sqrt{2mqV}}{qB}\)",
    r"\(\Rightarrow \frac{1}{B}\sqrt{\frac{2mV}{q}}\)",
    r"\(\Rightarrow \frac{1}{100 \times 10^{-3}}\sqrt{\frac{2 \times 9.1 \times 10^{-31} \times 500}{1.6 \times 10^{-19}}}\)",
    r"\(\Rightarrow 7.5 \times 10^{-4}\)"))

q(10, "Atoms",
  p(r"A hydrogen atom, initially in the ground state is excited by absorbing a photon of wavelength 980\(\mathrm{\AA}\). The radius of the atom in the excited state, in terms of Bohr radius \(a_0\) will be : (hc = 12500 eV\(\mathrm{\AA}\))"),
  opts(r"\(4a_0\)", r"\(9a_0\)", r"\(25a_0\)", r"\(16a_0\)"),
  ["D"],
  p(r"\(r = a_0\frac{n^2}{z}\)",
    r"\(\Delta E = \frac{hc}{\lambda} = \frac{12500}{980} = 12.75\)",
    r"\(n_f = 4\)",
    r"so \(r = a_0\frac{n^2}{z} \Rightarrow 16a_0\)"))

at(5)

q(11, "Electromagnetic Waves",
  p(r"An amplitude modulated signal is given by \(V(t) = 10[1 + 0.3\cos(2.2 \times 10^4 t)]\sin(5.5 \times 10^5 t)\). Here t is in seconds. The sideband frequencies (in kHz) are, [Given \(\pi = 22/7\)]"),
  opts("892.5 and 857.5", "89.25 and 85.75", "1785 and 1715", "178.5 and 171.5"),
  ["A", "B", "C", "D"],
  p(r"\(V(t) = 10\,[1 + 0.3\cos(2.2 \times 10^4 t)\sin(5.5 \times 10^5 t)]\)",
    r"\(V(t) = 10 + 1.5[\sin(572 \times 10^3 t) + \sin(528 \times 10^3 t)]\)",
    r"we get, \(\omega_L + \omega_C = 572 \times 10^3 = 2\pi f_1\)",
    r"\(f_1 = \frac{572 \times 10^3}{2\pi} = 91\) KHz",
    r"\(\omega_L - \omega_C = 528 \times 10^3 = 2\pi f_2\)",
    r"\(f_2 = \frac{528 \times 10^3}{2\pi} = 84\) KHz"),
  status="BONUS",
  key="Bonus on review (printed key: option 2)",
  note="Sideband angular frequencies are 5.5 × 10^5 ± 2.2 × 10^4 = 5.72 × 10^5 and 5.28 × 10^5 rad/s, i.e. 91 kHz and 84 kHz with π = 22/7, which match no option (option 2 adds only half the 3.5 kHz modulating frequency to the 87.5 kHz carrier). The working's f2 numerator 572 is corrected to 528; all options accepted.")

q(12, "Ray Optics and Optical Instruments",
  p(r"An object is at a distance of 20 m from a convex lens of focal length 0.3 m. The lens forms an image of the object. If the object moves away from the lens at a speed of 5 m/s, the speed and direction of the image will be :"),
  opts(r"\(1.16 \times 10^{-3}\) m/s towards the lens", r"\(2.26 \times 10^{-3}\) m/s away from the lens",
       r"\(3.22 \times 10^{-3}\) m/s towards the lens", r"\(0.92 \times 10^{-3}\) m/s away from the lens"),
  ["A"],
  p(r"\(m = \frac{f}{f + u} = \frac{0.3}{0.3 - 20} = \frac{0.3}{-19.7}\)",
    r"\(v_I = (m)^2 v_O\)",
    r"\(v_I = \left(\frac{0.3}{-19.7}\right)^2 \times (-5) = 1.15 \times 10^{-3}\) m/s towards the lens"))

q(13, "Dual Nature of Radiation and Matter",
  p(r"If the de Broglie wavelength of an electron is equal to the \(10^{-3}\) times the wavelength of a photon of frequency \(6 \times 10^{14}\) Hz, then the speed of electron is equal to : (Speed of light = \(3 \times 10^8\) m/s, Planck's constant = \(6.63 \times 10^{-34}\) J.s, Mass of electron = \(9.1 \times 10^{-31}\) kg)"),
  opts(r"\(1.7 \times 10^6\) m/s", r"\(1.45 \times 10^6\) m/s", r"\(1.1 \times 10^6\) m/s", r"\(1.8 \times 10^6\) m/s"),
  ["B"],
  p(r"For photon \(\nu = \frac{c}{\lambda}\)",
    r"\(\lambda_p = \frac{c}{\nu} = \frac{3 \times 10^8}{6 \times 10^{14}} = \frac{1}{2} \times 10^{-6}\) m",
    "for electron",
    r"\(\lambda_e = 10^{-3} \times \lambda_p = \frac{10^{-9}}{2}\) m",
    r"\(\lambda = \frac{h}{p} \Rightarrow p = mv\)",
    r"\(v = \frac{h}{\lambda m} = \frac{6.63 \times 10^{-34}}{\frac{1}{2} \times 10^{-9} \times 9.1 \times 10^{-31}}\)",
    r"\(v = 1.45 \times 10^6\) m/s"))

at(6)

q(14, "Motion in a Plane",
  p(r"A particle is moving along a circular path with a constant speed of 10 \(\text{ms}^{-1}\). What is the magnitude of the change in velocity of the particle, when it moves through an angle of \(60^\circ\) around the centre of the circle?"),
  opts("zero", "10 m/s", r"\(10\sqrt{2}\) m/s", r"\(10\sqrt{3}\) m/s"),
  ["B"],
  p(r"\(\Delta v = v_f - v_i\)",
    r"\(\Rightarrow \sqrt{v^2 + v^2 + 2v^2\cos(120)}\)",
    r"\(\Rightarrow \sqrt{v^2 + v^2 + 2v^2\left(-\frac{1}{2}\right)}\)",
    r"\(\Rightarrow v = 10\) m/s"))

q(15, "Electromagnetic Induction",
  p(r"There are two long co-axial solenoids of same length \(l\). The inner and outer coils have radii \(r_1\) and \(r_2\) and number of turns per unit length \(n_1\) and \(n_2\), respectively. The ratio of mutual inductance to the self - inductance of the inner-coil is :"),
  opts(r"\(\frac{n_2}{n_1} \cdot \frac{r_2^2}{r_1^2}\)", r"\(\frac{n_2}{n_1}\)", r"\(\frac{n_1}{n_2}\)", r"\(\frac{n_2}{n_1} \cdot \frac{r_1}{r_2}\)"),
  ["B"],
  p(img(15, 6, (435, 1160, 860, 1375), "two long co-axial solenoids of length l: the inner one of radius r1 with n1 turns per unit length and the outer one of radius r2 with n2 turns per unit length"),
    r"Self inductance 'L'",
    r"\(\phi = Li\)",
    r"\(n_1\ell(\mu_0 n_1 i\,\pi r_1^2) = Li\)",
    r"\(L = \mu_0 n_1^2\,\pi r_1^2\,\ell\)",
    r"Mutual inductance 'M'",
    r"\(\phi_1 = Mi_2\)",
    r"\(n_1\ell(\mu_0 n_2 i_2\,\pi r_1^2) = Mi_2\)",
    r"\(M = \mu_0\, n_1 n_2\,\ell\,\pi r_1^2\)",
    r"\(\frac{M}{L} = \frac{\mu_0 n_1 n_2 \ell\pi r_1^2}{\mu_0 n_1^2 \ell\pi r_1^2} = \frac{n_2}{n_1}\)"))

at(7)

q(16, "Units and Measurement",
  p(r"The force of interaction between two atoms is given by \(F = \alpha\beta\exp\left(-\frac{x^2}{\alpha kT}\right)\); where x is the distance, k is the Boltzmann constant and T is temperature and \(\alpha\) and \(\beta\) are two constants. The dimension of \(\beta\) is :"),
  opts(r"\(M^2L^2T^{-2}\)", r"\(M^2LT^{-4}\)", r"\(MLT^{-2}\)", r"\(M^0L^2T^{-4}\)"),
  ["B"],
  p(r"\(\frac{x^2}{\alpha KT}\) = dimensionless",
    r"So dimension of \(\alpha\) will be",
    r"\(\alpha = \frac{x^2}{KT}\)",
    r"dimension of F = dimension of \(\alpha\beta\)",
    r"dimension of \(\beta\) = dimension of \(\frac{F}{\alpha}\)",
    r"\(= \frac{FKT}{x^2} = \frac{MLT^{-2} \times ML^2T^{-2}}{L^2} = M^2LT^{-4}\)"))

q(17, "Electrostatic Potential and Capacitance",
  p(r"Three charges Q, + q and + q are placed at the vertices of a right-angle isosceles triangle as shown below. The net electrostatic energy of the configuration is zero, if the value of Q is :",
    img(17, 7, (500, 1125, 730, 1290), "a right-angled isosceles triangle with the right angle at the bottom left; charge Q at the top vertex, +q at the bottom-left vertex and +q at the bottom-right vertex")),
  opts(r"\(\frac{-q}{1 + \sqrt{2}}\)", r"\(+q\)", r"\(-2q\)", r"\(\frac{-\sqrt{2}q}{\sqrt{2} + 1}\)"),
  ["D"],
  p(r"\(\frac{1}{4\pi\epsilon_0}\left(\frac{q^2}{a} + \frac{Q^2}{a} + \frac{Qq}{\sqrt{2}a}\right) = 0\)",
    "Qn Solving",
    r"\(Q = \frac{-\sqrt{2}q}{(\sqrt{2} + 1)}\)"),
  note="The printed working has misplaced terms (it should read Qq/a + q^2/a + Qq/(sqrt2 a) = 0 for this triangle), but it ends at the printed answer, which is correct. Typed as printed.")

at(8)

q(18, "Electrostatic Potential and Capacitance",
  p(r"The given graph shows variation (with distance r from centre) of :",
    img(18, 8, (440, 335, 800, 500), "a circle of radius r0 beside a graph against r: a horizontal line up to r = r0, then a curve falling towards zero for larger r")),
  opts("Electric field of a uniformly charged sphere", "Electric field of a uniformly charged spherical shell",
       "Potential of a uniformly charged sphere", "Potential of a uniformly charged spherical shell"),
  ["D"],
  p("Theoretical"))

q(19, "Current Electricity",
  p(r"Two equal resistances when connected in series to a battery, consume electric power of 60 W. If these resistances are now connected in parallel combination to the same battery, the electric power consumed will be :"),
  opts("240 W", "60 W", "30 W", "120 W"),
  ["A"],
  p(r"\(\frac{V^2}{2R} = 60\) power in series",
    r"\(\frac{V^2}{R} = 120\)",
    "Power in parallel",
    r"\(\frac{V^2}{R_{eq}} = \frac{2V^2}{R} = 2\,(120) = 240\) W"))

q(20, "Current Electricity",
  p(r"The resistance of the meter bridge AB in given figure is 4 \(\Omega\). With a cell of emf \(\varepsilon = 0.5\) V and rheostat resistance \(R_h = 2\ \Omega\) the null point is obtained at some point J. When the cell is replaced by another one of emf \(\varepsilon = \varepsilon_2\) the same null point J is found for \(R_h = 6\ \Omega\). The emf \(\varepsilon_2\) is, :",
    img(20, 8, (465, 1140, 770, 1345), "a meter bridge wire AB with a cell of emf epsilon and a galvanometer connected to a jockey at point J on the wire; a 6 V battery in series with a rheostat Rh is connected across the wire AB")),
  opts("0.3 V", "0.6 V", "0.5 V", "0.4 V"),
  ["A"],
  p("Let of length of null point J be x",
    r"\(E_1\left(\frac{6}{4 + 2}\right) \times \frac{4}{L} \times x = \frac{1}{2}\)",
    r"\(\frac{x}{L} = \frac{1}{8}\)",
    r"\(E_2 = \left(\frac{6}{4 + 6}\right) \times \frac{4}{L} \times x = \frac{6}{10} \times \frac{4}{1} \times \frac{1}{8} = 0.3\) V"))

at(9)

q(21, "Electromagnetic Induction",
  p(r"In the circuit shown,",
    img(21, 9, (510, 395, 715, 575), "a circuit with a resistor R in series with an inductor L in the top branch, a switch S2 in the middle branch, and a cell of emf epsilon in series with switch S1 in the bottom branch, all connected in parallel"),
    r"the switch \(S_1\) is closed at time t = 0 and the switch \(S_2\) is kept open. At some later time(\(t_0\)), the switch \(S_1\) is opened and \(S_2\) is closed. The behavior of the current I as a function of time 't' is given by :"),
  [{"label": "A", "body": img(21, 9, (215, 645, 420, 813), "graph of I against t: the current rises in an S-shaped curve (slowly at first) up to t0, then decays in a curve towards zero")},
   {"label": "B", "body": img(21, 9, (728, 645, 925, 813), "graph of I against t: the current starts above zero and rises in a concave curve up to t0, then falls linearly to zero")},
   {"label": "C", "body": img(21, 9, (214, 817, 420, 985), "graph of I against t: the current rises linearly from zero up to t0, then decays in a curve towards zero")},
   {"label": "D", "body": img(21, 9, (720, 817, 925, 985), "graph of I against t: the current rises linearly from zero up to t0, then falls linearly to zero")}],
  ["A", "B", "C", "D"],
  p(r"\(\varepsilon - L\frac{di}{dt} - iR = 0\)",
    r"\(\varepsilon = L\frac{di}{dt} + iR\)",
    r"\(\varepsilon - iR = L\frac{di}{dt}\)",
    r"\(\int\frac{dt}{L} = \int\frac{di}{\varepsilon - iR}\)",
    r"Let \(\varepsilon - iR = P\)",
    r"\(\int\frac{dt}{L} = \frac{-1}{R}\int\frac{dP}{P}\)",
    r"\(\frac{-R}{L}t = \ell n\,P\)",
    r"\(\frac{-R}{L}t = \ell n\left(\frac{\varepsilon - iR}{\varepsilon}\right)\)",
    r"\(e^{-\frac{R}{L}t} = 1 - \frac{iR}{\varepsilon}\)",
    r"\(i = \frac{\varepsilon}{R}\left(1 - e^{-\frac{t}{\tau}}\right)\) during growth",
    r"\(\tau = \left(\frac{L}{R}\right)\)",
    r"\(i = i_{max}\,e^{-\frac{t}{\tau}}\) during decay",
    img(21, 10, (185, 478, 385, 645), "graph of I against t: the current rises in a concave curve from a non-zero starting value up to t0, then decays exponentially towards zero")),
  status="BONUS",
  key="Career Point answer key (Bonus: none of the four graphs matches the source's own working)",
  note="The source marks the answer as Bonus; the working's graph (a concave rise from a non-zero start, then exponential decay) matches none of the four printed graphs. Recorded as BONUS with all four options accepted.")

at(10)

q(22, "System of Particles and Rotational Motion",
  p(r"A slab is subjected to two forces \(\vec{F}_1\) and \(\vec{F}_2\) of same magnitude F as shown in the figure. Force \(\vec{F}_2\) is in XY-plane while force \(\vec{F}_1\) acts along z-axis at the point \((2\vec{i} + 3\vec{j})\). The moment of these forces about point O will be :",
    img(22, 10, (440, 790, 780, 1035), "axes x, y, z with origin O; a rectangular slab in the xy-plane with sides 6 m along x and 4 m along y; force F1 acts along the z-axis on the slab and force F2 acts in the xy-plane at the far corner of the 4 m side, at 30 degrees to the y axis")),
  opts(r"\((3\hat{i} - 2\hat{j} - 3\hat{k})F\)", r"\((3\hat{i} + 2\hat{j} - 3\hat{k})F\)",
       r"\((3\hat{i} + 2\hat{j} + 3\hat{k})F\)", r"\((3\hat{i} - 2\hat{j} + 3\hat{k})F\)"),
  ["D"],
  p(r"\(\vec{\tau} = \vec{r}_1 \times \vec{F}_1 + \vec{r}_2 \times \vec{F}_2\)",
    r"\(\Rightarrow \left(2\vec{i} + 3\vec{j}\right) \times F\hat{k} + 6\hat{j} \times \left(-F\frac{\sqrt{3}}{2}\hat{j} - \frac{F}{2}\hat{i}\right)\)",
    r"\(\Rightarrow 2F(-\hat{j}) + (3F\hat{i}) + (3F\hat{k})\)",
    r"\(\Rightarrow (3\hat{i} - 2\hat{j} + 3\hat{k})F\)"))

at(11)

q(23, "Mechanical Properties of Fluids",
  p(r"A liquid of density \(\rho\) is coming out of a hose pipe of radius a with horizontal speed v and hits a mesh. 50% of the liquid passes through the mesh unaffected. 25% loses all of its momentum and 25% comes back with the same speed. The resultant pressure on the mesh will be:"),
  opts(r"\(\frac{3}{4}\rho v^2\)", r"\(\frac{1}{4}\rho v^2\)", r"\(\frac{1}{2}\rho v^2\)", r"\(\rho v^2\)"),
  ["A"],
  p(r"\(F = \frac{dP}{dt}\)",
    r"Force due to 25%, which loses all its momentum \(\Rightarrow \frac{\rho AV}{4} \times V\)",
    r"Force due to 25%, which comes back with same speed \(\Rightarrow \frac{\rho AV}{4} \times 2V\)",
    r"\(\Rightarrow \frac{\rho AV^2}{2}\)",
    r"Total pressure \(\Rightarrow \frac{3}{4}\frac{\rho AV^2}{A} = \frac{3}{4}\rho V^2\)"))

q(24, "Work, Energy and Power",
  p(r"A body of mass 1 kg falls freely from a height of 100 m, on a platform mass 3 kg which is mounted on a spring having spring constant \(k = 1.25 \times 10^6\) N/m. The body sticks to the platform and the spring's maximum compression is found to be x. Given that \(g = 10\ \text{ms}^{-2}\), the value of x will be close to :"),
  opts("8 cm", "4 cm", "40 cm", "80 cm"),
  ["A", "B", "C", "D"],
  p("initial compression",
    r"\(mg = kx\)",
    r"\(30 = 1.25 \times 10^6\left(\frac{x}{100}\right)\)",
    r"\(3 \Rightarrow 1250\,x\)",
    r"\(x = \frac{3}{1250}\) negligible",
    r"\(P_i = P_f\)",
    r"\(1 \times \sqrt{2 \times 10 \times 100} = 4v\)",
    r"\(20\sqrt{5} = 4v\)",
    r"\(v = 5\sqrt{5}\)",
    r"\(\frac{1}{2}mv^2 = \frac{1}{2}kx^2\)",
    r"\(4 \times 5 \times 5 \times 5 = 1.25 \times 10^6\left(\frac{x}{100}\right)^2\)",
    r"\(x = 2\) cm"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets 2 cm, which is not among the options)",
  note="The source marks the answer as Bonus; its solution gets x = 2 cm, which matches none of the options. Recorded as BONUS with all four options accepted.")

at(12)

q(25, "Current Electricity",
  p(r"In a Wheatstone bridge (see fig.), Resistances P and Q are approximately equal. When R = 400 \(\Omega\), the bridge is balanced. On interchanging P and Q, the value of R, for balance, is 405 \(\Omega\). The value of X is close to :",
    img(25, 12, (495, 170, 725, 460), "a Wheatstone bridge ABCD: P between A and B, Q between B and C, R between A and D, X between D and C, a galvanometer G with key K2 between B and D, and a cell with key K1 across A and C")),
  opts("402.5 ohm", "401.5 ohm", "403.5 ohm", "404.5 ohm"),
  ["A"],
  p(r"\(\frac{P}{Q} = \frac{400}{x}\) \(I^{st}\) condition",
    r"\(\frac{Q}{P} = \frac{405}{x}\) \(II^{nd}\) condition",
    r"\(\frac{x}{400} = \frac{405}{x}\)",
    r"\(x^2 = 400 \times 405\)",
    r"\(x = 20\sqrt{405} = 402.5\)"))

q(26, "Motion in a Plane",
  p(r"A body is projected at t = 0 with a velocity 10 \(\text{ms}^{-1}\) at an angle of \(60^\circ\) with the horizontal. The radius of curvature of its trajectory at t = 1s is R. neglecting air resistance and taking acceleration due to gravity \(g = 10\ \text{ms}^{-2}\), the value of R is :"),
  opts("2.8 m", "5.1 m", "2.5 m", "10.3 m"),
  ["A"],
  p(img(26, 12, (455, 975, 840, 1235), "trajectory of a projectile launched at 60 degrees to the horizontal with speed 10 m/s, components 5 horizontal and 5 root 3 vertical; at the marked point at t = 1 s the horizontal component is 5 and the vertical component is (10 - 5 root 3) downward, the velocity makes angle theta with the horizontal, and the dotted circle of curvature is drawn there"),
    r"at t = 1",
    r"\(V = |5\sqrt{3} - 10 \times 1| = (10 - 5\sqrt{3})\)",
    r"\(\tan\theta = \frac{10 - 5\sqrt{3}}{5}\)",
    r"\(\tan\theta = (2 - \sqrt{3})\)",
    r"\(a_c = g\cos\theta = \frac{V^2}{R}\)",
    r"\(R = \frac{V^2}{g\cos\theta} = \frac{25 + (10 - 5\sqrt{3})^2}{10 \times 1} \times \sqrt{8 - 4\sqrt{3}}\)",
    r"\(\Rightarrow \frac{25 + 100 + 75 - 100\sqrt{3}}{10 \times \frac{1}{\sqrt{8 - 4\sqrt{3}}}}\)",
    r"\(\Rightarrow \frac{200 - 100\sqrt{3}}{10 \times \frac{1}{\sqrt{8 - 4\sqrt{3}}}}\)",
    r"\(\Rightarrow (20 - 10\sqrt{3})\sqrt{8 - 4\sqrt{3}}\)",
    r"\(\Rightarrow 2.679\)"))

at(13)

q(27, "Waves",
  p(r"Equation of travelling wave on a stretched string of linear density 5 g/m is \(y = 0.03\sin(450t - 9x)\) where distance and time are measured in SI units. The tension in the string is :"),
  opts("10 N", "7.5 N", "5 N", "12.5 N"),
  ["D"],
  p(r"\(v = \sqrt{\frac{T}{\mu}}\)",
    r"\(T = v^2\mu\)",
    r"\(v = \frac{\omega}{k} = \left(\frac{450}{9}\right)^2 \times \left(\frac{5 \times 10^{-3}}{1}\right)\)",
    r"\(\Rightarrow 2500 \times 5 \times 10^{-3}\)",
    r"\(\Rightarrow 12.5\) N"))

q(28, "System of Particles and Rotational Motion",
  p(r"An equilateral triangle ABC is cut from a thin solid sheet of wood. (see figure) D, E and F are the mid-points of its sides as shown and G is the centre of the triangle. The moment of inertia of the triangle about an axis passing through G and perpendicular to the plane of the triangle is \(I_0\). If the smaller triangle DEF is removed from ABC, the moment of inertia of the remaining figure about the same axis is I. then :",
    img(28, 13, (500, 1105, 730, 1300), "an equilateral triangle ABC with A at the top; D, E and F are the mid-points of AB, AC and BC, joined by dotted lines to form the smaller triangle DEF, and G marks the centre")),
  opts(r"\(I = \frac{I_0}{4}\)", r"\(I = \frac{15}{16}I_0\)", r"\(I = \frac{9}{16}I_0\)", r"\(I = \frac{3}{4}I_0\)"),
  ["B"],
  p(img(28, 14, (180, 140, 400, 390), "the equilateral triangle divided by its mid-segments into four equal small triangles, with a dashed vertical axis through the centre point"),
    r"\(I = Km\ell^2\), where k any constant",
    r"\(I_{complete} = I_{remaining} + I_{removed}\)",
    r"\(I = I_{remaining} + K\left(\frac{M}{4}\right)\left(\frac{\ell}{2}\right)^2\)",
    r"\(\Rightarrow I_{remain} + \frac{KM\ell^2}{16}\)",
    r"\(I = I_{remaining} + \frac{I}{16}\)",
    r"\(I - \frac{I}{16} = I_{remain}\)",
    r"\(\frac{15I}{16} = I_{remaining}\)"))

at(14)

q(29, "Electromagnetic Waves",
  p(r"An electromagnetic wave of intensity 50 \(\text{Wm}^{-2}\) enters in a medium of refractive index 'n' without any loss. The ratio of the magnitudes of electric, and the ratio of the magnitudes of magnetic fields of the wave before and after entering into the medium are respectively, given by:"),
  opts(r"\(\left(\frac{1}{\sqrt{n}}, \frac{1}{\sqrt{n}}\right)\)", r"\(\left(\sqrt{n}, \sqrt{n}\right)\)",
       r"\(\left(\sqrt{n}, \frac{1}{\sqrt{n}}\right)\)", r"\(\left(\frac{1}{\sqrt{n}}, \sqrt{n}\right)\)"),
  ["C"],
  p(r"\(\left(\frac{E_i}{B_i}\right) = c\)",
    r"\(\left(\frac{E_f}{B_f}\right) = v\)",
    r"\(\left(\frac{E_i}{E_f}\right) \times \frac{1}{\left(\frac{B_i}{B_f}\right)} = \frac{c}{v} = n = \frac{\sqrt{n}}{\frac{1}{\sqrt{n}}}\)",
    r"\(\left(\frac{\varepsilon_i}{\varepsilon_f} = \sqrt{n},\ \frac{B_i}{B_f} = \frac{1}{\sqrt{n}}\right)\)",
    r"\(\left(\sqrt{n}, \frac{1}{\sqrt{n}}\right)\)"))

at(15)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given circuit the current through Zener Diode is close to:",
    img(30, 15, (385, 135, 850, 315), "a 12 V battery in series with a 500 ohm resistor R1; across the output are a 1500 ohm resistor R2, a Zener diode with V = 10 V, and another resistor R2, all in parallel")),
  opts("0.0 mA", "6.7 mA", "4.0 mA", "6.0 mA"),
  ["A"],
  p(r"When potential drop across \(1500\ \Omega\) is 10 V, then electric current flowing through it will be \(-\)",
    r"\(I_2 = \frac{10}{1500} = \frac{20}{3}\) mA = 6.61 mA",
    r"Now, 2V will be the potential difference across \(500\ \Omega\)",
    r"\(\therefore\) Electric current flowing through it",
    r"\(I_1 = \frac{2}{500} = 4\) mA",
    r"\(I_2 \gt I_1\) will not be possible",
    r"\(\therefore\) potential drop across zener diode will be less than 10 V. Hence no current will flow through it."))

paper.save()
