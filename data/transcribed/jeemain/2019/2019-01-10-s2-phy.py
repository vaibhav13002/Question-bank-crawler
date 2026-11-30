"""10 Jan 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electrostatic Potential and Capacitance",
  p(r"Four equal point charges Q each are placed in the xy plane at (0, 2), (4, 2), (4, \(-2\)) and (0, \(-2\)). The work required to put a fifth charge Q at the origin of the coordinate system will be -"),
  opts(r"\(\frac{Q^2}{4\pi\varepsilon_0}\)", r"\(\frac{Q^2}{2\sqrt{2}\,\pi\varepsilon_0}\)",
       r"\(\frac{Q^2}{4\pi\varepsilon_0}\left(1 + \frac{1}{\sqrt{3}}\right)\)",
       r"\(\frac{Q^2}{4\pi\varepsilon_0}\left(1 + \frac{1}{\sqrt{5}}\right)\)"),
  ["D"],
  p(r"\(W = q\Delta V = q[V_0 - V_\infty] = qV_0\)",
    r"Potential at origin \(= V_0\)",
    r"\(V_0 = 2\cdot\frac{kQ}{2} + 2\cdot\frac{kQ}{2\sqrt{5}}\)",
    r"\(= kQ\left(1 + \frac{1}{\sqrt{5}}\right)\)",
    r"\(\therefore\) Work done \(= kqQ\left(1 + \frac{1}{\sqrt{5}}\right) = \frac{Q^2}{4\pi\varepsilon_0}\left(1 + \frac{1}{\sqrt{5}}\right)\)"))

q(2, "System of Particles and Rotational Motion",
  p(r"A rigid massless rod of length \(3l\) has two masses attached at each end as shown in the figure. The rod is pivoted at point P on the horizontal axis (see figure). When released from initial horizontal position, its instantaneous angular acceleration will be -",
    img(2, 1, (470, 1005, 800, 1100), "a horizontal rod with a mass 5M0 at its left end and a mass 2M0 at its right end; the pivot P is on the rod at distance l from the 5M0 end and 2l from the 2M0 end")),
  opts(r"\(\frac{g}{13l}\)", r"\(\frac{g}{2l}\)", r"\(\frac{g}{3l}\)", r"\(\frac{7g}{3l}\)"),
  ["A"],
  p(img(2, 1, (180, 1235, 580, 1405), "the rod with pivot P at distance l from the 5M0 end and 2l from the 2M0 end; the weights 5M0g and 2M0g act downwards at the two ends"),
    r"\(\tau\) about P \(= 5M_0g\ell - 2M_0g \times 2\ell\)",
    r"\(= M_0g\ell\)",
    r"\(\tau\) about P \(= I_P\alpha\)",
    r"\(M_0g\ell = [5M_0\ell^2 + 2M_0 \times 4\ell^2]\,\alpha\)",
    r"\(M_0g\ell = 13M_0\ell^2\alpha\)",
    r"\(\alpha = \frac{g}{13\ell}\)"))

at(2)

q(3, "Waves",
  p("A closed organ pipe has a fundamental frequency of 1.5 kHz. The number of overtones that can be distinctly heard by a person with this organ pipe will be (Assume that the highest frequency a person can hear is 20,000 Hz)"),
  opts("4", "7", "6", "5"),
  ["C"],
  p(r"\(f = (2n - 1)\frac{v}{4\ell}\)",
    r"\(\frac{v}{4\ell} = 1500\)",
    r"\(f = (2n - 1) \times 1500\)",
    r"\(f_{max}\) for audible frequency \(= 20{,}000\)",
    r"\((2n - 1) \times 1500 \lt 20{,}000\)",
    r"\(2n - 1 \lt \frac{200}{15}\)",
    r"\(2n - 1 \lt \frac{40}{3}\)",
    r"\(2n - 1 \lt 13.33\)",
    r"\(2n \lt 14.33\)",
    r"\(n \lt 7.16\)",
    r"\(n = 7\)",
    "Number of overtone = n − 1 = 7 − 1 = 6"))

q(4, "Nuclei",
  p("Consider the nuclear fission",
    r"\(\mathrm{Ne^{20}} \rightarrow 2\mathrm{He^4} + \mathrm{C^{12}}\)",
    r"Given that the binding energy/ nucleon of \(\mathrm{Ne^{20}}\), \(\mathrm{He^4}\) and \(\mathrm{C^{12}}\) are, respectively, 8.03 MeV, 7.07 MeV and 7.86 MeV, identify the correct statement -"),
  opts("8.3 MeV energy will be released", "energy of 11.9 MeV has to be supplied",
       "energy of 12.4 MeV will be supplied", "energy of 3.6 MeV will be released"),
  ["B"],
  p(img(4, 2, (180, 1120, 590, 1312), "a shaded blob into which Ne20 enters with energy +E1 and out of which C12 leaves with energy -E2 and 2He4 leaves with energy -E3"),
    r"\(E_{supplied} = E_1 = 20 \times BE_N\) of \(\mathrm{Ne^{20}}\)",
    r"\(E_{released} = 12\,BE_N\) of \(\mathrm{C^{12}} + 2 \times 4 \times BE_N\) of \(\mathrm{He^4}\)",
    r"Supplied energy \(= 20\,BE_N\) of \(\mathrm{Ne^{20}} - 12\,BE_N\) of \(\mathrm{C^{12}} - 2 \times 4 \times BE_N\) of \(\mathrm{He^4}\)",
    r"\(= 11.9\) MeV"))

at(3)

q(5, "Dual Nature of Radiation and Matter",
  p(r"A metal plate of area \(1 \times 10^{-4}\ \text{m}^2\) is illuminated by a radiation of intensity 16 mW/m\(^2\). The work function of the metal is 5 eV. The energy of the incident photons is 10 eV and only 10% of it produces photo electrons. The number of emitted photoelectrons per second and their maximum energy, respectively, will be -"),
  opts(r"\(10^{14}\) and 10 eV", r"\(10^{12}\) and 5 eV", r"\(10^{11}\) and 5 eV", r"\(10^{10}\) and 5 eV"),
  ["D"],
  p(r"Energy incident on plate per second \(= IA\)",
    r"\(= 16 \times 10^{-3} \times 1 \times 10^{-4}\)",
    r"\(= 16 \times 10^{-7}\) watt",
    r"\(KE_{max} = hf - \phi\)",
    r"\(= 10 - 5 = 5\) eV",
    r"\(\frac{\dot{N}hc}{\lambda} = 1.6 \times 10^{-7}\)",
    r"\(\dot{N} \times 10 \times 1.6 \times 10^{-19} = 1.6 \times 10^{-7}\)",
    r"\(\dot{N} \times 10^{-18} = 10^{-7}\)",
    r"\(\dot{N} = 10^{11}\)",
    "10% of incident photon emit electron",
    r"\(\therefore\) No of emitted electrons per second \(= \dot{N} \times \frac{10}{100} = 10^{10}\)."),
  status="NEEDS_REVIEW",
  note=r"The printed working has an arithmetic slip: the incident power is \(16 \times 10^{-3} \times 1 \times 10^{-4} = 1.6 \times 10^{-6}\) W (printed as \(16 \times 10^{-7}\), then used as \(1.6 \times 10^{-7}\)). With \(1.6 \times 10^{-6}\) W and 10 eV photons, \(\dot{N} = 10^{12}\) per second, and 10% of that gives \(10^{11}\) electrons per second, which is option 3, not the printed answer option 4 (\(10^{10}\)).")

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the circuit shown below, the current through the Zener diode is-",
    img(6, 3, (420, 808, 810, 950), "a 120 volt battery in series with a 5 kilo-ohm resistor; a 50 V Zener diode and a 10 kilo-ohm resistor are connected in parallel across the output")),
  opts("5 mA", "zero", "14 mA", "9 mA"),
  ["C"],
  p(img(6, 3, (180, 1020, 570, 1170), "the same circuit with the current I through the 5 kilo-ohm resistor splitting into I2 through the Zener diode (50 V) and I1 through the 10 kilo-ohm resistor"),
    r"\(V_1 = 120 - 50 = 70\)",
    r"\(I \times 5 \times 10^3 = 70\)",
    r"\(I = 14\) mA",
    r"\(V_1 = 50 = I_1 \times 10 \times 10^3\)",
    r"\(I_1 = 5\) mA",
    r"\(I_2 = I - I_1 = 14 - 5 = 9\) mA"),
  status="NEEDS_REVIEW",
  note="The printed answer is option 3 (14 mA), but the working ends with the Zener diode current I2 = 9 mA, which is option 4. 14 mA is the total current I through the 5 kilo-ohm resistor.")

at(4)

q(7, "Motion in a Plane",
  p(r"Two vectors \(\vec{A}\) and \(\vec{B}\) have equal magnitudes. The magnitude of \((\vec{A} + \vec{B})\) is ‘n’ times the magnitude of \((\vec{A} - \vec{B})\). The angle between \(\vec{A}\) and \(\vec{B}\) is -".replace(r"‘", "‘").replace(r"’", "’")),
  opts(r"\(\sin^{-1}\left[\frac{n - 1}{n + 1}\right]\)", r"\(\sin^{-1}\left[\frac{n^2 - 1}{n^2 + 1}\right]\)",
       r"\(\cos^{-1}\left[\frac{n^2 - 1}{n^2 + 1}\right]\)", r"\(\cos^{-1}\left[\frac{n - 1}{n + 1}\right]\)"),
  ["C"],
  p(r"\(|\vec{A} + \vec{B}| = n|\vec{A} - \vec{B}|\)",
    r"\(A^2 + B^2 + 2AB\cos\theta = n^2(A^2 + B^2 - 2AB\cos\theta)\)",
    r"\(2AB\cos\theta\,(1 + n^2) = (A^2 + B^2)(n^2 - 1)\)",
    r"\(\cos\theta = \frac{A^2 + B^2}{2AB}\cdot\frac{(n^2 - 1)}{(n^2 + 1)}\)",
    r"As \(A = B\)",
    r"\(\therefore \cos\theta = \frac{B^2 + B^2}{2B^2}\left(\frac{n^2 - 1}{n^2 + 1}\right)\)",
    r"\(\cos\theta = \frac{n^2 - 1}{n^2 + 1}\)",
    r"\(\theta = \cos^{-1}\left(\frac{n^2 - 1}{n^2 + 1}\right)\)"))

q(8, "Units and Measurement",
  p(r"The diameter and height of a cylinder are measured by a meter scale to be \(12.6 \pm 0.1\) cm and \(34.2 \pm 0.1\) cm, respectively. What will be the value of its volume in appropriate significant figures ?"),
  opts(r"\(4264.4 \pm 81.0\ \text{cm}^3\)", r"\(4264 \pm 81\ \text{cm}^3\)", r"\(4300 \pm 80\ \text{cm}^3\)", r"\(4260 \pm 80\ \text{cm}^3\)"),
  ["D"],
  p(r"\(V = \frac{\pi D^2 h}{4}\)",
    r"\(V = \frac{\pi}{4} \times (12.6)^2 \times 34.2\)",
    r"\(V = 4262.229\)",
    "Answer should be in three significant numbers",
    r"As D &amp; h both have 3 significant figures",
    r"\(\therefore V = 4260\)",
    r"\(\frac{dV}{V} = 2\frac{dD}{D} + \frac{dh}{h}\)",
    r"\(dV = \left[2 \times \frac{0.1}{12.6} + \frac{0.1}{34.2}\right] \times 4260\)",
    r"\(dV = 80\)",
    r"\(\therefore V = 4260 \pm 80\ \text{cm}^3\)"))

at(5)

q(9, "Current Electricity",
  p("A current of 2 mA was passed through an unknown resistor which dissipated a power of 4.4 W. Dissipated power when an ideal power supply of 11 V is connected across it is -"),
  opts(r"\(11 \times 10^{-5}\) W", r"\(11 \times 10^{-3}\) W", r"\(11 \times 10^{5}\) W", r"\(11 \times 10^{-4}\) W"),
  ["A"],
  p(r"\(i^2R = P\)",
    r"\(4 \times 10^{-6} \times R = 4.4\)",
    r"\(R = 1.1 \times 10^6\ \Omega\)",
    r"\(P = \frac{11^2}{R}\)",
    r"\(= \frac{11 \times 11 \times 10}{11 \times 10^6} = 11 \times 10^{-5}\)"))

q(10, "Gravitation",
  p(r"Two stars of masses \(3 \times 10^{31}\) kg each, and at distance \(2 \times 10^{11}\) m rotate in a plane about their common centre of mass O. A meteorite passes through O moving perpendicular to the star’s rotation plane. In order to escape from the gravitational field of this double star, the minimum speed that meteorite should have at O is - (Take Gravitational constant; \(G = 6.67 \times 10^{-11}\ \text{Nm}^2\,\text{kg}^{-2}\))".replace(r"’", "’")),
  opts(r"\(2.4 \times 10^4\) m/s", r"\(1.4 \times 10^5\) m/s", r"\(3.8 \times 10^4\) m/s", r"\(2.8 \times 10^5\) m/s"),
  ["D"],
  p(img(10, 5, (180, 670, 400, 770), "two stars on a horizontal line, each at distance r from the midpoint O; the meteorite at O moves with speed v perpendicular to that line"),
    "When total mechanical energy of meteorite become 0 then meteorite will escape out",
    r"\(\frac{1}{2}mv^2 + m\left[-\frac{GM}{r} - \frac{GM}{r}\right] = 0\)",
    r"\(v^2 = \frac{4GM}{r} = \frac{4 \times 6.67 \times 3 \times 10^{-11} \times 10^{31}}{10^{11}}\)",
    r"\(v = 2.8 \times 10^5\) m/s"))

q(11, "Wave Optics",
  p(r"Consider a Young’s double slit experiment as shown in figure. What should be the slit separation d in terms of wavelength \(\lambda\) such that the first minima occurs directly in front of the slit (\(S_1\)) ?".replace(r"’", "’"),
    img(11, 5, (420, 1085, 810, 1280), "Young's double slit set-up: a source on the axis, slits S1 above and S2 below separated by d, a screen at distance 2d; the first minimum is marked at point P on the screen directly in front of S1")),
  opts(r"\(\frac{\lambda}{2(5 - \sqrt{2})}\)", r"\(\frac{\lambda}{2(\sqrt{5} - 2)}\)", r"\(\frac{\lambda}{(5 - \sqrt{2})}\)", r"\(\frac{\lambda}{(\sqrt{5} - 2)}\)"),
  ["B"],
  p(img(11, 6, (180, 130, 430, 320), "slits S1 and S2 a distance d apart, screen at distance 2d; point P on the screen is level with S1 and S2P is drawn as a slanting line"),
    r"At point P \(\Delta x = \sqrt{5}\,d - 2d\)",
    r"\(\Delta x = d(\sqrt{5} - 2)\)",
    r"For first minima \(\Delta x = \frac{\lambda}{2}\)",
    r"\(d = \frac{\lambda}{2(\sqrt{5} - 2)}\)"))

at(6)

q(12, "Magnetism and Matter",
  p(r"At some location on earth the horizontal component of earth’s magnetic field is \(18 \times 10^{-6}\) T. At this location, magnetic needle of length 0.12 m and pole strength 1.8 Am is suspended from its mid-point using a thread, it makes \(45^\circ\) angle with horizontal in equilibrium. To keep this needle horizontal, the vertical force that should be applied at one of its ends is -".replace(r"’", "’")),
  opts(r"\(3.6 \times 10^{-5}\) N", r"\(1.8 \times 10^{-5}\) N", r"\(1.3 \times 10^{-5}\) N", r"\(6.5 \times 10^{-5}\) N"),
  ["D"],
  p(img(12, 6, (185, 730, 600, 915), "the earth's field B_Earth pointing down at 45 degrees below the horizontal, with its horizontal component B_H = 18 x 10^-6 shown as a dashed arrow"),
    r"\(B_H = B_{Earth}\cos 45^\circ\)",
    r"\(B_{Earth} = B_H\sqrt{2}\)",
    img(12, 6, (185, 976, 540, 1160), "the needle with south pole -m at the left end S and north pole +m at the right end N, centre O, half-length 0.06; B_Earth is at 45 degrees below the horizontal and the applied vertical force F acts upwards at N"),
    r"\(\tau\) about \(O = 0\)",
    r"\(MB_{Earth}\sin 45^\circ - F \times 0.06 = 0\)",
    r"\(1.8 \times 0.12\,B_H\,\frac{1}{\sqrt{2}} \times \sqrt{2} - F \times 0.06 = 0\)",
    r"\(F = 1.8 \times 2 \times B_H\)",
    r"\(= 3.6 \times 18 \times 10^{-6}\)",
    r"\(= 64.8 \times 10^{-6}\)",
    r"\(= 6.5 \times 10^{-5}\) N"))

at(7)

q(13, "Electric Charges and Fields",
  p(r"Charges \(-q\) and \(+q\) located at A and B, respectively, constitute an electric dipole. Distance \(AB = 2a\), O is the mid point of the dipole and OP is perpendicular to AB. A charge Q is placed at P where \(OP = y\) and \(y \gg 2a\). The charge Q experiences an electrostatic force F. If Q is now moved along the equatorial line to P′ such that \(OP′ = \left(\frac{y}{3}\right)\), the force on Q will be close to - \(\left(\frac{y}{3} \gg 2a\right)\)".replace(r"′", "′"),
    img(13, 7, (500, 250, 780, 450), "a dipole with charge -q at A on the left and +q at B on the right of the midpoint O; the point P lies on the perpendicular through O at distance y above it, and the point P' lies on the same line closer to O, with the charge Q marked beside them")),
  opts("9F", "3F", "F/3", "27F"),
  ["A"],
  p(r"Field on the equatorial line \(E = \frac{2Kp}{r^3}\), where \(|\vec{P}| = q \cdot 2a\)",
    r"\(F = QE\)",
    r"\(F = Q \cdot \frac{2Kp}{y^3}\)",
    r"\(\frac{F}{F′} = \frac{Q \cdot \frac{2Kp}{y^3}}{Q \cdot \frac{2Kp}{(y/3)^3}}\)".replace(r"′", "′"),
    r"\(\frac{F}{F′} = \frac{1}{27}\)".replace(r"′", "′"),
    r"\(F′ = 27F\)".replace(r"′", "′")))

q(14, "Electromagnetic Induction",
  p("The self induced emf of a coil is 25 volts. When the current in it is changed at uniform rate from 10 A to 25 A in 1s, the change in the energy of the inductance is -"),
  opts("740 J", "637.5 J", "540 J", "437.5 J"),
  ["D"],
  p(r"Induced emf \(= L\frac{di}{dt}\)",
    r"\(= \frac{L \times (25 - 10)}{1}\)",
    r"\(= L \times 15\)",
    r"\(L \times 15 = 25\)",
    r"\(L = \frac{25}{15}\)",
    r"Change in energy of inductor \(= \frac{1}{2}L\left[25^2 - 10^2\right]\)",
    r"\(= \frac{1}{2} \times \frac{25}{15} \times 15 \times 35\)",
    r"\(= \frac{25 \times 35}{2}\)",
    "= 437.5 Joule"))

at(8)

q(15, "Thermodynamics",
  p(r"Half mole of an ideal monoatomic gas is heated at constant pressure of 1 atm from 20°C to 90°C. Work done by gas is close to – (Gas constant R = 8.31 J/mol.K)".replace(r"°", "°").replace(r"–", "–")),
  opts("581 J", "73 J", "146 J", "291 J"),
  ["D"],
  p(r"\(\mu = 0.5\) mole; \(P = 1\) atm",
    r"\(T_1 = 20^\circ\)C ; \(T_2 = 90^\circ\)C",
    r"\(W = P[V_2 - V_1] = \mu R(T_2 - T_1) = \frac{1}{2} \times 8.31 \times 70 = 291\) J"))

q(16, "Kinetic Theory",
  p(r"Two kg of a monoatomic gas is at a pressure of \(4 \times 10^4\ \text{N/m}^2\). The density of the gas is 8 kg/m\(^3\). What is the order of energy of the gas due to its thermal motion ?"),
  opts(r"\(10^4\) J", r"\(10^3\) J", r"\(10^5\) J", r"\(10^6\) J"),
  ["A"],
  p(r"\(P = \frac{\rho RT}{M}\)",
    r"\(4 \times 10^4 = \frac{8}{4 \times 1.6 \times 10^{-27}} \times 8.314\,T\)",
    r"\(E = \frac{3}{2}PV = \frac{3}{2} \times 4 \times 10^4 \times \frac{2}{8.4} = 1.5 \times 10^4\)"),
  note=r"The printed working is garbled (a mass of \(4 \times 1.6 \times 10^{-27}\) is used for M, and the volume is written as \(\frac{2}{8.4}\) instead of \(\frac{2}{8} = 0.25\ \text{m}^3\)). The answer is unaffected: \(E = \frac{3}{2}PV = \frac{3}{2} \times 4 \times 10^4 \times 0.25 = 1.5 \times 10^4\) J, of order \(10^4\) J.")

q(17, "Electromagnetic Waves",
  p("The modulation frequency of an AM radio station is 250 kHz, which is 10% of the carrier wave. If another AM station approaches you for license what broadcast frequency will you allot ?"),
  opts("2900 kHz", "2750 kHz", "2250 kHz", "2000 kHz"),
  ["A"],
  p(r"Amplitude modulated wave consist of three waves \(f_c\), \(f_c - f_m\), \(f_c + f_m\)",
    r"\(f_c - f_m\) and \(f_c + f_m\) are side band frequency",
    r"\(f_c = 250 \times 10\)",
    "= 250 kHz",
    r"Left Side Band = LSB \(= f_c - f_m = 2500 - 250\)",
    "= 2250 kHz",
    r"Right Side Band = RSB \(= f_c + f_m = 2500 + 250\)",
    "= 2750 kHz",
    "One new signal is of 250 Hz",
    r"For this carrier wave should be taken in such a way that. LSB, RSB, \(f_c\) do not overlap with previous frequencies.",
    r"\(\therefore f_c = 2000\)",
    "as LSB = 1750 kHz, RSB = 2250 kHz",
    "NTA has given answer (1) but answer should be (4)."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 4)",
  note="Career Point prints its own answer as option 4 (2000 kHz) and says that NTA gave option 1 (2900 kHz). NTA's answer is kept. The printed working also says the carrier frequency is 2500 kHz (250 kHz is 10% of it) and that the new station's sidebands must not overlap the old ones, which gives 2000 kHz; the option 1 value is not derived. The option text 'kz' in option 4 is corrected to 'kHz'.")

at(9)

q(18, "Electromagnetic Waves",
  p(r"The electric field of a plane polarized electromagnetic wave in free space at time \(t = 0\) is given by an expression \(\vec{E}(x, y) = 10\hat{j}\cos[(6x + 8z)]\). The magnetic field \(\vec{B}(x, z, t)\) is given by – (c is the velocity of light)".replace(r"–", "–")),
  opts(r"\(\frac{1}{c}(6\hat{k} + 8\hat{i})\cos[(6x + 8z - 10ct)]\)", r"\(\frac{1}{c}(6\hat{k} - 8\hat{i})\cos[(6x + 8z - 10ct)]\)",
       r"\(\frac{1}{c}(6\hat{k} + 8\hat{i})\cos[(6x - 8z + 10ct)]\)", r"\(\frac{1}{c}(6\hat{k} - 8\hat{i})\cos[(6x + 8z + 10ct)]\)"),
  ["B"],
  p(r"\(E = 10\hat{j}\cos(6x + 8z)\)",
    r"Phase angle of E at \(t = 0\) is \(6x + 8z\).",
    r"As E and B oscillate in same phase \(\therefore\) at \(t = 0\)",
    r"Phase angle of B must be \(6x + 8z\)",
    r"Direction of wave propagation \(= \frac{6\hat{i} + 8\hat{k}}{\sqrt{36 + 64}}\)",
    r"\(= \frac{6\hat{i} + 8\hat{k}}{10}\)",
    r"Let \(\vec{B} = a\hat{i} + b\hat{j} + d\hat{k}\) and unit vector in direction of propagation of EM wave is \(\frac{\vec{E} \times \vec{B}}{|E||B|}\)",
    r"\(\frac{\vec{E} \times \vec{B}}{|E||B|} = \frac{6\hat{i} + 8\hat{k}}{10}\)",
    r"\(\frac{10d\hat{i} + \hat{k}(-10a)}{10 \times \sqrt{a^2 + b^2 + a^2}} = \frac{6\hat{i} + 8\hat{k}}{10}\)",
    r"\(|\vec{B}| = \frac{E}{c} = \frac{10}{c}\)",
    r"\(c\,\frac{[10d\hat{i} - 10a\hat{k}]}{10 \times 10} = \frac{6\hat{i} + 8\hat{k}}{10}\)",
    r"\(c|d\hat{i} - a\hat{k}| = 6\hat{i} + 8\hat{k}\)",
    r"\(d = \frac{6}{c}\)",
    r"\(a = -\frac{8}{c}\ \ \therefore\ \vec{B} = -\frac{8}{c}\hat{i} + \frac{6}{c}\hat{k}\)",
    r"\(\therefore B = \frac{6\hat{k} - 8\hat{i}}{c}\cos(6x + 8z - 10ct)\)"))

at(10)

q(19, "Motion in a Straight Line",
  p(r"A particle starts from the origin at time \(t = 0\) and moves along the positive x-axis. The graph of velocity with respect to time is shown in figure. What is the position of the particle at time \(t = 5\) s ?",
    img(19, 10, (180, 165, 650, 405), "velocity-time graph: v rises linearly from 0 at t = 0 to 2 m/s at t = 2 s, stays at 2 m/s until t = 4 s, jumps to 3 m/s from t = 4 s to t = 6 s, drops to 2 m/s from t = 6 s to t = 7 s, then falls linearly to 0 at t = 8 s")),
  opts("3 m", "9 m", "10 m", "6 m"),
  ["B"],
  p("Area under v-t curve gives displacement.",
    r"\(A = 2 + 4 + 3 = 9 = \Delta S\)",
    r"\(\Delta S = x_f - x_i = 9 - 0 = 9\)",
    r"So, final position is \(x = 9\) m."))

q(20, "Motion in a Plane",
  p(r"Two forces P and Q, of magnitude 2F and 3F, respectively, are at an angle \(\theta\) with each other. If the force Q is doubled, then their resultant also gets doubled. Then, the angle \(\theta\) is -"),
  opts(r"\(90^\circ\)", r"\(60^\circ\)", r"\(30^\circ\)", r"\(120^\circ\)"),
  ["D"],
  p(r"\(R_1 = \sqrt{(2F)^2 + (3F)^2 + 2.2F.3F\cos\theta}\)",
    r"\(R_2 = \sqrt{(2F)^2 + (6F)^2 + 2.2F.6F\cos\theta}\)",
    r"If \(R_2 = 2R_1\)",
    r"\(\sqrt{(2F)^2 + (3F)^2 + 2.2F.3F\cos\theta} = 2\sqrt{(2F)^2 + (6F)^2 + 2.2F.6F\cos\theta}\)",
    r"\(\cos\theta = -\frac{1}{2} = \cos 120^\circ\)",
    r"\(\theta = 120^\circ\)"),
  note=r"The printed working has the two square roots the wrong way round: it is \(R_2 = 2R_1\), i.e. the root with 6F equals twice the root with 3F. The printed answer, \(\theta = 120^\circ\), is correct.")

q(21, "Ray Optics and Optical Instruments",
  p("The eye can be regarded as a single refracting surface. The radius of curvature of this surface is equal to that of cornea (7.8 mm). This surface separates two media of refractive indices 1 and 1.34. Calculate the distance from the refracting surface at which a parallel beam of light will come to focus -"),
  opts("2 cm", "3.1 cm", "4.0 cm", "1 cm"),
  ["B"],
  p(r"\(\frac{\mu_r}{v} - \frac{\mu_i}{u} = \frac{\mu_r - \mu_i}{R}\)",
    r"\(u = -\infty\) ; \(v = ?\) ; \(\mu_r = \frac{4}{3}\)",
    r"\(R = +7.8\)",
    r"\(\frac{4}{3v} - 0 = \frac{4/3 - 1}{7.8} = \frac{1}{3 \times 7.8}\)",
    r"\(v = +4 \times 7.8 = 31.2\) mm = 3.1 cm"))

at(11)

q(22, "Mechanical Properties of Fluids",
  p(r"A cylindrical plastic bottle of negligible mass is filled with 310 ml of water and left floating in a pond with still water. If pressed downward slightly and released, it starts performing simple harmonic motion at angular frequency \(\omega\). If the radius of the bottle is 2.5 then \(\omega\) is close to – (density of water = \(10^3\ \text{kg/m}^3\)).".replace(r"–", "–").replace("2.5 then", "2.5 cm then")),
  opts(r"2.50 rad s\(^{-1}\)", r"3.75 rad s\(^{-1}\)", r"5.00 rad s\(^{-1}\)", r"1.25 rad s\(^{-1}\)"),
  ["A", "B", "C", "D"],
  p(img(22, 11, (250, 265, 480, 445), "a cylindrical bottle floating in water in a tank, pressed down by a small distance x below its equilibrium level"),
    r"On depressed slightly restoring force \(A\rho_{water}\,xg\)",
    r"Mass of bottle with water in it \(= V \times \rho_{water}\)",
    r"\(= 310 \times 10^{-6} \times 10^3\)",
    r"\(= 0.31\) kg",
    r"\(0.31\,a = A\rho_{water}\,x \times 10\)",
    r"\(a = \pi\left(\frac{2.5}{100}\right)^2 \times \frac{10 \times 10}{0.31}\,x\)",
    r"\(= \frac{3.1}{0.31} \times \frac{(2.5)^2 \times 10^4}{10^4}\,x\)",
    r"\(a = 10 \times (2.5)^2 x\)",
    r"\(a = 62.5\,x\)",
    r"\(\omega = \sqrt{62.5}\) rad/s",
    r"\(\omega = 8\) rad/s",
    "as no answer is matching."),
  status="BONUS",
  key="Career Point answer: Bonus (marks to all)",
  note="The source gives the answer as Bonus: its working gives a bottle radius of 2.5 cm (the unit is missing in the printed question and is added here) and omega = 8 rad/s, which is not among the options.")

q(23, "Magnetism and Matter",
  p(r"A hope and a solid cylinder of same mass and radius are made of a permanent magnetic material with their magnetic moment parallel to their respective axes. But the magnetic moment of hoop is twice of solid cylinder. They are placed in a uniform magnetic field in such a manner that their magnetic moments make a small angle with the field. If the oscillation periods of hoop and cylinder are \(T_h\) and \(T_c\) respectively, then -"),
  opts(r"\(T_h = 1.5\,T_c\)", r"\(T_h = T_c\)", r"\(T_h = 2T_c\)", r"\(T_h = 0.5\,T_c\)"),
  ["B"],
  p(r"\(M_C = 2M\) &amp; \(M_H = M\)",
    r"Using \(T = 2\pi\sqrt{\frac{I}{MB}}\)",
    r"\(\therefore \frac{T_H}{T_C} = \sqrt{\frac{I_H}{M_H}\cdot\frac{M_C}{I_C}} = \sqrt{\frac{mR^2}{\frac{1}{2}mR^2 \cdot 2M}} = \frac{1}{1}\)",
    r"\(T_H = T_C\)"),
  note=r"The printed working has the magnetic moments the wrong way round (it writes \(M_C = 2M\), \(M_H = M\), but the question says the hoop's moment is twice the cylinder's, \(M_H = 2M\), \(M_C = M\)) and its fraction is unclear as printed; with the correct values \(\frac{T_H}{T_C} = \sqrt{\frac{mR^2}{2M}\cdot\frac{M}{\frac{1}{2}mR^2}} = 1\), which matches the printed answer. The typo 'hope' (hoop) in the question is kept as printed.")

at(12)

q(24, "Current Electricity",
  p(r"The Wheatstone bridge shown in figure, here, gets balanced when the carbon resistor used as \(R_1\) has the colour code (Orange, Red, Brown). The resistors \(R_2\) and \(R_4\) are \(80\,\Omega\) and \(40\,\Omega\), respectively. Assuming that the colour code for the carbon resistors gives their accurate values, the colour code for the carbon resistor, used as \(R_3\), would be -",
    img(24, 12, (510, 240, 750, 520), "a Wheatstone bridge: R1 top left, R2 top right, R3 bottom left, R4 bottom right, a galvanometer G across the middle, and a battery connected across the left and right corners")),
  opts("Brown, Blue, Brown", "Grey, Black, Brown", "Red, Green, Brown", "Brown, Blue, Black"),
  ["B"],
  p(r"Color code for \(R_1\) orange, red, brown",
    r"\(\therefore R_1 = 32 \times 10 = 320\ \Omega\)",
    "Balanced condition",
    r"\(\frac{R_1}{R_3} = \frac{R_2}{R_4}\)",
    r"\(\frac{320}{R_3} = \frac{80}{40}\)",
    r"\(R_3 = 160\ \Omega\)",
    r"Corresponding color code for \(R_3\) = Brown, Blue and Brown"),
  status="NEEDS_REVIEW",
  note=r"The printed answer is option 2 (Grey, Black, Brown), but the working gives \(R_3 = 160\ \Omega\) and ends with 'Brown, Blue and Brown', which is option 1 (160 \(\Omega\) = brown 1, blue 6, times 10).")

at(13)

q(25, "Current Electricity",
  p(r"The actual value of resistance R, shown in the figure is \(30\,\Omega\). This is measuered in an experiment as shown using the standard formula \(R = \frac{V}{I}\), where V and I are the readings of the voltmeter and ammeter, respectively. If the measured value of R is 5% less, then the internal resistance of the voltmeter is -".replace("measuered", "measured"),
    img(25, 13, (470, 214, 760, 400), "a circuit with a battery, an ammeter A in series with the resistor R, and a voltmeter V connected in parallel across R only")),
  opts(r"\(570\ \Omega\)", r"\(600\ \Omega\)", r"\(350\ \Omega\)", r"\(35\ \Omega\)"),
  ["A"],
  p(img(25, 13, (180, 470, 470, 682), "the circuit redrawn with the ammeter resistance R_A in series with the battery, and the voltmeter resistance R_V in parallel with R; the current i and the voltmeter reading V are marked"),
    r"\(i = \frac{\varepsilon}{R_A + \frac{R_VR}{R_V + R}} = \frac{\varepsilon(R_V + R)}{R_AR_V + R_AR + R_VR}\)",
    r"\(V = \frac{R_VR\varepsilon}{(R_V + R)\left[R_A + \frac{R_VR}{R_V + R}\right]}\)",
    r"\(V = \frac{R_VR\varepsilon}{R_AR_V + R_AR + R_VR}\)",
    r"\(R_{res} = \frac{V}{i}\)",
    r"\(R_{res} = 30 - 30 \times \frac{5}{100} = 30\left[1 - \frac{5}{100}\right] = 28.5\)",
    r"\(28.5 = \frac{R_VR}{R_V + R}\)",
    r"\(28.5R_V + 28.5 \times 30 = R_V \times 30\)",
    r"\(30 \times 28.5 = R_V \times 1.5\)",
    r"\(R_V = \frac{28.5}{1.5} \times 30 = 570\ \Omega\)"))

q(26, "Thermal Properties of Matter",
  p(r"An unknown metal of mass 192 g heated to a temperature of \(100^\circ\)C was immersed into a brass calorimeter of mass 128 g containing 240 g of water at a temperature of \(8.4^\circ\)C. Calculate the specific heat of the unknown metal if water temperature stabilizes at \(21.5^\circ\)C. (Specific heat of brass is 394 J kg\(^{-1}\) K\(^{-1}\))"),
  opts(r"458 J kg\(^{-1}\) K\(^{-1}\)", r"1232 J kg\(^{-1}\) K\(^{-1}\)", r"654 J kg\(^{-1}\) K\(^{-1}\)", r"916 J kg\(^{-1}\) K\(^{-1}\)"),
  ["D"],
  p(r"Final temperature \(= 21.5^\circ\)C",
    "Total heat gain = 0",
    r"\(192 \times S(21.5 - 100) + \frac{128}{1000} \times 394(21.5 - 8.4) + 240 \times 4.2\,(21.5 - 8.4) = 0\)",
    r"\(-S \times 15072 + 13865.45 = 0\)",
    r"\(S = 916\ \text{J kg}^{-1}\,\text{K}^{-1}\)"),
  note=r"The printed working writes the specific heat S as '5' (typo, shown as S here) and takes masses in grams for the metal; the answer 916 J kg\(^{-1}\) K\(^{-1}\) is correct (S = 13865.45 / 15072 = 0.92 J g\(^{-1}\) K\(^{-1}\))")

at(14)

q(27, "Work, Energy and Power",
  p(r"A particle which is experiencing a force, given by \(\vec{F} = 3\hat{i} - 12\hat{j}\), undergoes a displacement of \(\vec{d} = 4\hat{i}\). If particle had a kinetic energy of 3 J at the beginning of the displacement, what is its kinetic energy at the end of the displacement ?"),
  opts("9 J", "10 J", "12 J", "15 J"),
  ["D"],
  p(r"\(w = \vec{F}\cdot\vec{d} = (3\hat{i} - 12\hat{j})\cdot(4\hat{i})\)",
    "w = 12 Joule",
    "W.E.T.",
    r"\(w_{Total} = \Delta k = k_f - k_i\)",
    r"\(12 = k_f - 3\) J",
    r"\(\Rightarrow k_f = 15\) J"))

q(28, "Oscillations",
  p("A particle executes simple harmonic motion with an amplitude of 5 cm. When the particle is at 4 cm from the mean position, the magnitude of its velocity in SI units is equal to that of its acceleration. Then, its periodic time in seconds is -"),
  opts(r"\(\frac{4\pi}{3}\)", r"\(\frac{3}{8}\pi\)", r"\(\frac{7}{3}\pi\)", r"\(\frac{8\pi}{3}\)"),
  ["D"],
  p(r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(a = \omega^2x\)",
    r"\(v = a\) (according to question \(|\text{velocity}| = |\text{acceleration}|\)).",
    r"\(\omega\sqrt{A^2 - x^2} = \omega^2x\)",
    r"\(\sqrt{A^2 - x^2} = \omega x\)",
    r"\(A^2 - x^2 = \omega^2x^2\)",
    r"\(25 - 16 = \omega^2 \times 16\)",
    r"\(9 = \omega^2 \times 16\)",
    r"\(\omega = \sqrt{\frac{9}{16}} = \frac{3}{4}\)",
    r"\(T = \frac{2\pi}{\omega} = \frac{2\pi}{3} \times 4 = \frac{8\pi}{3}\) sec"))

at(15)

q(29, "System of Particles and Rotational Motion",
  p(r"Two identical spherical balls of mass M and radius R each are stuck on two ends of a rod of length 2R and mass M (see figure). The moment of inertia of the system about the axis passing perpendicularly through the centre of the rod is :",
    img(29, 15, (465, 190, 760, 320), "a rod of length 2R with a sphere of radius R at each end; a vertical dashed axis passes through the centre of the rod")),
  opts(r"\(\frac{17}{15}MR^2\)", r"\(\frac{137}{15}MR^2\)", r"\(\frac{209}{15}MR^2\)", r"\(\frac{152}{15}MR^2\)"),
  ["A"],
  p(r"\(I = 2I_{sp} + I_{rod}\)",
    r"\(= 2\left[\frac{2}{5}MR^2 + M(2R)^2\right] + \frac{M(2R)^2}{12}\)",
    r"\(= 2\left[\frac{22}{5}MR^2\right] + \frac{MR^2}{3}\)",
    r"\(= \frac{(132 + 5)}{15}MR^2\)",
    r"\(I = \frac{137}{15}MR^2\)"),
  status="NEEDS_REVIEW",
  note=r"The printed answer is option 1 (\(\frac{17}{15}MR^2\)), but the printed working gives \(\frac{137}{15}MR^2\), which is option 2. The working is also what the figure supports (centres of the spheres at distance 2R from the axis, since the rod has length 2R and the spheres have radius R).")

q(30, "Electrostatic Potential and Capacitance",
  p("A parallel plate capacitor having capacitance 12 pF is charged by a battery to a potential difference of 10 V between its plates. The charging battery is now disconnected and a porcelain slab of dielectric constant 6.5 is slipped between the plates. The work done by the capacitor on the slab is :"),
  opts("508 pJ", "692 pJ", "560 pJ", "600 pJ"),
  ["A"],
  p(r"Internal energy \(= u\)",
    r"\(Q = CV = 12 \times 10^{-12} \times 10 = 12 \times 10^{-11}\) J",
    r"\(u_i = \frac{1}{2} \times 12 \times 10^{-12} \times 100 = 600 \times 10^{-12} = 6 \times 10^{-10}\) J",
    "After insertion",
    r"\(C′ = KC = 6.5 \times 12 \times 10^{-12}\)".replace(r"′", "′"),
    r"Final energy \(u_f = \frac{Q^2}{2C′} = \frac{12 \times 12 \times 10^{-11} \times 10^{-11}}{2 \times 6.5 \times 12 \times 10^{-12}}\)".replace(r"′", "′"),
    r"So energy dissipated \(= u_i - u_f \Rightarrow 508\) pJ"))

paper.save()
