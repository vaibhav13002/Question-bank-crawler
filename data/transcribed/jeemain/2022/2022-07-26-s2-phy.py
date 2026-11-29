"""26 Jul 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-26-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Plane",
  p(r"Two projectiles are thrown with same initial velocity making an angle of \(45^\circ\) and \(30^\circ\) with the horizontal respectively. The ratio of their respective ranges will be :"),
  opts(r"\(1 : \sqrt{2}\)", r"\(\sqrt{2} : 1\)", r"\(2 : \sqrt{3}\)", r"\(\sqrt{3} : 2\)"),
  ["C"],
  p(r"\(R = \frac{u^2 \sin 2\theta}{g}\)",
    r"\(\frac{R_1}{R_2} = \frac{\sin 90^\circ}{\sin 60^\circ} = \frac{2}{\sqrt{3}}\)"))

q(2, "Units and Measurement",
  p(r"In a Vernier Calipers, 10 divisions of Vernier scale is equal to the 9 divisions of main scale. When both jaws of Vernier calipers touch each other, the zero of the Vernier scale is shifted to the left of zero of the main scale and 4<sup>th</sup> Vernier scale division exactly coincides with the main scale reading. One main scale division is equal to 1 mm. While measuring diameter of a spherical body, the body is held between two jaws. It is now observed that zero of the Vernier scale lies between 30 and 31 divisions of main scale reading and 6<sup>th</sup> Vernier scale division exactly coincides with the main scale reading. The diameter of the spherical body will be :"),
  opts("3.02 cm", "3.06 cm", "3.10 cm", "3.20 cm"),
  ["C"],
  p(r"10 VSD = 9 MSD = 9 mm",
    r"1 VSD \(= \frac{9}{10}\) mm = 0.9 mm",
    r"L.C. = 1 MSD &minus; 1 VSD = 1 mm &minus; 0.9 mm = 0.1 mm",
    r"Zero error = &minus;0.4 mm",
    r"Measured diameter = main scale reading + (Vernier scale reading)(Least count)",
    r"= 30 mm + (6)(0.1 mm) = 30.6 mm",
    r"Actual diameter = (measured diameter) &minus; Zero error",
    r"= (30.6 mm) &minus; (&minus;0.4 mm) = 31.0 mm = 3.10 cm"))

at(3)

q(3, "Laws of Motion",
  p(r"A ball of mass 0.15 kg hits the wall with its initial speed of 12 ms<sup>&minus;1</sup> and bounces back without changing its initial speed. If the force applied by the wall on the ball during the contact is 100 N, calculate the time duration of the contact of ball with the wall."),
  opts("0.018 s", "0.036 s", "0.009 s", "0.072 s"),
  ["B"],
  p(r"\(F = \frac{\Delta p}{\Delta t} = \frac{2mv}{\Delta t}\)",
    r"\(\Delta t = \frac{2mv}{F} = \frac{2 \times 0.15 \times 12}{100} = 0.036\) sec"))

q(4, "Work, Energy and Power",
  p(r"A body of mass 8 kg and another of mass 2 kg are moving with equal kinetic energy. The ratio of their respective momenta will be :"),
  opts("1 : 1", "2 : 1", "1 : 4", "4 : 1"),
  ["B"],
  p(r"\(\frac{P_1}{P_2} = \frac{\sqrt{2m_1E}}{\sqrt{2m_2E}} = \sqrt{\frac{m_1}{m_2}} = \sqrt{\frac{8}{2}} = \frac{2}{1}\)"))

at(4)

q(5, "Electrostatic Potential and Capacitance",
  p(r"Two uniformly charged spherical conductors \(A\) and \(B\) of radii 5 mm and 10 mm are separated by a distance of 2 cm. If the spheres are connected by a conducting wire, then in equilibrium condition, the ratio of the magnitudes of the electric fields at the surface of the sphere \(A\) and \(B\) will be :"),
  opts("1 : 2", "2 : 1", "1 : 1", "1 : 4"),
  ["B"],
  p(img(5, 4, (240, 480, 590, 555), "two circles representing the spheres, joined by a curved conducting wire"),
    r"Potential \(\frac{KQ}{R}\) = same",
    r"\(E = \frac{KQ}{R^2} = \frac{KQ/R}{R} = \frac{\text{constant}}{R}\)",
    r"\(\frac{E_1}{E_2} = \frac{R_2}{R_1} = \frac{10}{5} = 2\)."))

q(6, "Electromagnetic Waves",
  p(r"The oscillating magnetic field in a plane electromagnetic wave is given by \(B_y = 5 \times 10^{-6} \sin 1000\pi(5x - 4 \times 10^8 t)\) T.",
    r"The amplitude of electric field will be :"),
  opts(r"\(15 \times 10^{2}\ Vm^{-1}\)", r"\(5 \times 10^{-6}\ Vm^{-1}\)", r"\(16 \times 10^{12}\ Vm^{-1}\)", r"\(4 \times 10^{2}\ Vm^{-1}\)"),
  ["D"],
  p(r"\(E_0 = B_0 v\)",
    r"\(= B_0 \frac{\omega}{k}\)",
    r"\(= 5 \times 10^{-6} \times \frac{4 \times 10^8}{5} = 4 \times 10^{2}\ \frac{\mathrm{V}}{\mathrm{m}}\)"))

at(5)

q(7, "Ray Optics and Optical Instruments",
  p(r"Light travels in two media \(M_1\) and \(M_2\) with speeds \(1.5 \times 10^{8}\ ms^{-1}\) and \(2.0 \times 10^{8}\ ms^{-1}\) respectively. The critical angle between them is :"),
  opts(r"\(\tan^{-1}\left(\frac{3}{\sqrt{7}}\right)\)", r"\(\tan^{-1}\left(\frac{2}{3}\right)\)", r"\(\cos^{-1}\left(\frac{3}{4}\right)\)", r"\(\sin^{-1}\left(\frac{2}{3}\right)\)"),
  ["A"],
  p(r"\(\sin c = \frac{n_r}{n_D} = \frac{v_d}{v_r} = \frac{1.5 \times 10^{8}}{2 \times 10^{8}} = \frac{1.5}{2} = \frac{3}{4}\)",
    r"\(\tan c = \frac{3}{\sqrt{16 - 9}} = \frac{3}{\sqrt{7}}\)",
    r"\(C = \tan^{-1} \frac{3}{\sqrt{7}}\)"))

q(8, "Gravitation",
  p(r"A body is projected vertically upwards from the surface of earth with a velocity equal to one third of escape velocity. The maximum height attained by the body will be :",
    r"(Take radius of earth = 6400 km and \(g = 10\ ms^{-2}\))"),
  opts("800 km", "1600 km", "2133 km", "4800 km"),
  ["A"],
  p(img(8, 6, (205, 108, 450, 292), "the earth as a circle with a body projected upwards from its surface with speed Ve/3, reaching V = 0 at the top"),
    r"\(V_e = \sqrt{\frac{2GM}{R}}\)",
    r"Applying mechanical energy conservation :",
    r"\(\frac{-GMm}{R} + \frac{1}{2}\frac{mV_e^2}{9} = \frac{-GMm}{R + h} + 0\)",
    r"\(\frac{-GMm}{R} + \frac{1}{18} m \times \frac{2GM}{R} = -\frac{GMm}{R + h}\ ;\ -\frac{1}{R} + \frac{1}{9R} = -\frac{1}{R + h}\ ;\ -\frac{8}{9R} = -\frac{1}{R + h}\)",
    r"\(8R + 8h = 9R\)",
    r"\(h = R/8 = 6400/8 = 800\) km"))

at(6)

q(9, "Electromagnetic Waves",
  p(r"The maximum and minimum voltage of an amplitude modulated signal are 60 V and 20 V respectively. The percentage modulation index will be :"),
  opts("0.5%", "50%", "2%", "30%"),
  ["B"],
  p(r"\(A_c + A_m = 60\)",
    r"\(A_c - A_m = 20\)",
    r"Solving \(A_c = 40\) volt and \(A_m = 20\) volt",
    r"\(= \frac{A_m}{A_c} = \frac{20}{40} = \frac{1}{2} = 50\%\)"))

at(7)

q(10, "Dual Nature of Radiation and Matter",
  p(r"A nucleus of mass M at rest splits into two parts having masses \(\frac{M'}{3}\) and \(\frac{2M'}{3}\) \((M' \lt M)\). The ratio of de Broglie wavelength of two parts will be :"),
  opts("1 : 2", "2 : 1", "1 : 1", "2 : 3"),
  ["C"],
  p(r"Since their momentum will be same, so \(\lambda_{db}\) = same"))

q(11, "Thermal Properties of Matter",
  p(r"An ice cube of dimensions 60 cm &times; 50 cm &times; 20 cm is placed in an insulation box of wall thickness 1 cm. The box keeping the ice cube at \(0^\circ\)C of temperature is brought to a room of temperature \(40^\circ\)C. The rate of melting of ice is approximately :",
    r"(Latent heat of fusion of ice is \(3.4 \times 10^{5}\ \mathrm{J\ kg^{-1}}\) and thermal conducting of insulation wall is \(0.05\ \mathrm{Wm^{-1}\,^\circ C^{-1}}\))"),
  opts(r"\(61 \times 10^{-3}\ \mathrm{kg\ s^{-1}}\)", r"\(61 \times 10^{-5}\ \mathrm{kg\ s^{-1}}\)", r"\(208\ \mathrm{kg\ s^{-1}}\)", r"\(30 \times 10^{-5}\ \mathrm{kg\ s^{-1}}\)"),
  ["B"],
  p(img(11, 7, (210, 1030, 660, 1305), "a box containing the ice cube, with arrows pointing outwards from each face showing the heat flowing in"),
    r"Area = 2{(0.6 &times; 0.5) + (0.5 &times; 0.2) + (0.2 &times; 0.6)}",
    r"Area = 1.04 m<sup>2</sup>",
    r"Thermal resistance of Cu layer \(= \frac{\ell}{k A} = \frac{10^{-2}}{1.04 \times 0.05}\)",
    r"\(i_{th} = \frac{\Delta T}{R_{th}} = \frac{dQ}{dt} = \frac{(40 - 0) \times 1.04 \times 0.05}{10^{-2}} = 208\)",
    r"\(\frac{dQ}{dt} = \left(\frac{dm}{dt}\right) L_f \Rightarrow \frac{dm}{dt} = \left(\frac{dQ/dt}{L_f}\right) = \frac{208}{3.4 \times 10^{5}} = 61.18 \times 10^{-5}\)"))

at(8)

q(12, "Kinetic Theory",
  p(r"A gas has \(n\) degrees of freedom. The ratio of specific heat of gas at constant volume to the specific heat of gas at constant pressure will be :"),
  opts(r"\(\frac{n}{n + 2}\)", r"\(\frac{n + 2}{n}\)", r"\(\frac{n}{2n + 2}\)", r"\(\frac{n}{n - 2}\)"),
  ["A"],
  p(r"\(\gamma = \frac{C_P}{C_V} = 1 + \frac{2}{f}\)",
    r"\(\frac{C_P}{C_V} = 1 + \frac{2}{n} = \frac{n + 2}{n}\)",
    r"\(\frac{C_V}{C_P} = \frac{n}{n + 2}\)"))

q(13, "Waves",
  p(r"A transverse wave is represented by \(y = 2\sin(\omega t - kx)\) cm. The value of wavelength (in cm) for which the wave velocity becomes equal to the maximum particle velocity, will be :"),
  opts(r"\(4\pi\)", r"\(2\pi\)", r"\(\pi\)", "2"),
  ["A"],
  p(r"According to questions",
    r"\(V_{max} = V_\omega \Rightarrow A\omega = \omega/k\)",
    r"\(\Rightarrow 2 = 1/k \Rightarrow k = 1/2\)",
    r"\(\Rightarrow 2\pi/\lambda = 1/2\)",
    r"\(\Rightarrow \lambda = 4\pi\)"))

at(9)

q(14, "Current Electricity",
  p(r"A battery of \(6V\) is connected to the circuit as shown below. The current I drawn from the battery is :",
    img(14, 9, (535, 240, 775, 470), "a bridge circuit: 3 ohm and 3 ohm resistors in the top arms, 6 ohm and 6 ohm resistors in the bottom arms, a 5 ohm resistor joining the middle points, and a 6 V battery in series with a 2 ohm resistor at the bottom; the current I leaves the battery")),
  opts(r"\(1A\)", r"\(2A\)", r"\(\frac{6}{11}A\)", r"\(\frac{4}{3}A\)"),
  ["A"],
  p(r"Circuit is balanced Wheatstone bridge",
    img(14, 9, (200, 775, 690, 1192), "the bridge reduced step by step: first 6 ohm and 12 ohm in parallel in series with the 2 ohm resistor and 6 V battery, then a single 4 ohm resistor in series with 2 ohm and 6 V"),
    r"\(R_4 = 2 + 4 = 6\)",
    r"\(I = \frac{6}{R_4} = \frac{6}{6} = 1\) Amp."))

at(10)

q(15, "Electrostatic Potential and Capacitance",
  p(r"A source of potential difference \(V\) is connected to the combination of two identical capacitors as shown in the figure. When key \(\text{'}K\text{'}\) is closed, the total energy stored across the combination is \(E_1\). Now key \(\text{'}K\text{'}\) is opened and dielectric of dielectric constant 5 is introduced between the plates of the capacitors. The total energy stored across the combination is now \(E_2\). The ratio \(E_1/E_2\) will be :",
    img(15, 10, (480, 282, 805, 495), "a battery V connected across two identical capacitors C in parallel, with a key K in the branch of the right-hand capacitor")),
  opts(r"\(\frac{1}{10}\)", r"\(\frac{2}{5}\)", r"\(\frac{5}{13}\)", r"\(\frac{5}{26}\)"),
  ["C"],
  p(r"<b>Case-1:</b> Switch has closed \(C_{eq} = C_1 + C_2 = 2C\)",
    r"Energy \(= E_1 = \frac{1}{2}C_{eq}V^2 = \frac{1}{2} \times 2CV^2 \Rightarrow CV^2\)",
    img(15, 10, (370, 965, 560, 1245), "two capacitors C1 and the other in parallel with the battery V, the first with charges Q1 and &minus;Q1 on its plates, the switch closed"),
    r"<b>Case-2:</b> Now switch is opened and dielectric of \(K = 5\) is filled in both capacitor.",
    r"Charge on \(C_1\) before closing of switch \(= CV\); on opening of switch \(C_1\) become isolated so charge on \(C_1\) remain same i.e. \(CV\)",
    img(15, 11, (385, 225, 570, 495), "the isolated capacitor 5C carrying charge CV and the other capacitor 5C connected to the battery V, with the switch open"),
    r"\(E_2 = \frac{(CV)^2}{2 \times 5C} + \frac{1}{2} 5C \times V^2 \Rightarrow CV^2\left[\frac{1}{10} + \frac{5}{2}\right] \Rightarrow CV^2\left[\frac{1 + 25}{10}\right]\)",
    r"\(CV^2\left[\frac{26}{10}\right] = \frac{13}{5}CV^2\)",
    r"Ratio \(E_1 : E_2 = \frac{CV^2}{13\frac{CV^2}{5}} = \frac{5}{13}\)."))

at(11)

q(16, "Moving Charges and Magnetism",
  p(r"Two concentric circular loops of radii \(r_1 = 30\) cm and \(r_2 = 50\) cm are placed in X-Y plane as shown in the figure. A current \(I = 7A\) is flowing through them in the direction as shown in figure. The net magnetic moment of this system of two circular loops is approximately :",
    img(16, 11, (540, 865, 765, 1043), "two concentric circular loops of radii r1 (inner) and r2 (outer) with the current I flowing in the opposite sense in the two loops: anticlockwise in the inner loop and clockwise in the outer loop")),
  opts(r"\(\frac{7}{2}\hat{k}\ Am^2\)", r"\(-\frac{7}{2}\hat{k}\ Am^2\)", r"\(7\hat{k}\ Am^2\)", r"\(-7\hat{k}\ Am^2\)"),
  ["B"],
  p(r"Net magnetic moment",
    r"\(M = I\pi(.5)^2 - I\pi(.3)^2\)",
    r"\(= \frac{4I\pi}{25} = 4 \times 7 \times \frac{22}{7} \times \frac{1}{25} = -\frac{7}{2}\hat{k}\)"))

at(12)

q(17, "Moving Charges and Magnetism",
  p(r"A velocity selector consists of electric field \(\vec{E} = E\hat{k}\) and magnetic field \(\vec{B} = B\hat{j}\) with \(B = 12\ mT\). The value of \(E\) required for an electron of energy 728 eV moving along the positive \(x\)-axis to pass undeflected is :",
    r"(Given, mass of electron = \(9.1 \times 10^{-31}\) kg)"),
  opts(r"\(192\ \mathrm{kVm^{-1}}\)", r"\(192\ \mathrm{mVm^{-1}}\)", r"\(9600\ \mathrm{kVm^{-1}}\)", r"\(16\ \mathrm{kVm^{-1}}\)"),
  ["A"],
  p(r"\(eE = eVB\)",
    r"\(E = VB\)",
    r"\(E = B\sqrt{\frac{2E}{m}} = \sqrt{\frac{2eV_{ac}B^2}{m}}\)",
    r"\(= \sqrt{\frac{2 \times 1.6 \times 10^{-19} \times 728 \times 144 \times 10^{-6}}{9.1 \times 10^{-31}}} = 192\ \mathrm{kVm^{-1}}\)"))

at(13)

q(18, "Laws of Motion",
  p(r"Two masses \(M_1\) and \(M_2\) are tied together at the two ends of a light inextensible string that passes over a frictionless pulley. When the mass \(M_2\) is twice that of \(M_1\), the acceleration of the system is \(a_1\). When the mass \(M_2\) is thrice that of \(M_1\), the acceleration of the system is \(a_2\). The ratio \(\frac{a_1}{a_2}\) will be :",
    img(18, 13, (565, 295, 745, 520), "a pulley hanging from a support with a string over it, mass M1 hanging on the left side and mass M2 on the right side")),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(img(18, 13, (205, 925, 545, 1165), "free-body diagram of the two masses over the pulley: tension T upwards on each, weights m1g and m2g downwards, acceleration a1 upwards for m1 and a1 downwards for m2"),
    r"\(m_2 g - T = m_2 a_1\) &hellip;(1)",
    r"\(T - m_1 g = m_1 a_1\) &hellip;(2)",
    r"from (1) &amp; (2)",
    r"\(a_1 = \frac{(m_2 - m_1)g}{m_2 + m_1}\)",
    r"for case &minus;2 \(\quad a_2 = \left(\frac{3m_1 - m_1}{3m_1 + m_1}\right)g = \left(\frac{2m_1}{4m_1}\right)g = \frac{g}{2}\)",
    r"for case 1 \(\quad a_1 = \left(\frac{2m_1 - m_1}{2m_1 + m_1}\right)g = \left(\frac{m_1}{3m_1}\right)g = \frac{g}{3}\)",
    r"\(\frac{a_1}{a_2} = \frac{g/3}{g/2}\)",
    r"\(\frac{a_1}{a_2} = \frac{2}{3}\)"))

at(14)

q(19, "Nuclei",
  p(r"Mass numbers of two nuclei are in the ratio of 4 : 3. Their nuclear densities will be in the ratio of"),
  opts(r"4 : 3", r"\(\left(\frac{3}{4}\right)^{\frac{1}{3}}\)", "1 : 1", r"\(\left(\frac{4}{3}\right)^{\frac{1}{3}}\)"),
  ["C"],
  p(r"Nucleus density does not depend on mass number"))

q(20, "Mechanical Properties of Solids",
  p(r"The area of cross section of the rope used to lift a load by a crane is \(2.5 \times 10^{-4} m^2\). The maximum lifting capacity of the crane is 10 metric tons. To increase the lifting capacity of the crane to 25 metric tons, the required area of cross section of the rope should be :",
    r"(take \(g = 10\ ms^{-2}\))"),
  opts(r"\(6.25 \times 10^{-4}\mathrm{m^2}\)", r"\(10 \times 10^{-4}\mathrm{m^2}\)", r"\(1 \times 10^{-4}\mathrm{m^2}\)", r"\(1.67 \times 10^{-4}\mathrm{m^2}\)"),
  ["A"],
  p(r"\(\frac{T}{A} = \frac{y\Delta\ell}{\ell}\)",
    r"\(T = \frac{yA\Delta\ell}{\ell}\)",
    r"\(T \propto A\)",
    r"\(\frac{10}{25} = \frac{2.5 \times 10^{-4}}{A}\)",
    r"\(A = \frac{25}{10} \times 2.5 \times 10^{-4}\)",
    r"\(= 6.25 \times 10^{-4}\)"))

at(15)

q(21, "Motion in a Plane",
  p(r"If \(\vec{A} = (2\hat{i} + 3\hat{j} - \hat{k})\) m and \(\vec{B} = (\hat{i} + 2\hat{j} + 2\hat{k})\) m. The magnitude of component of vector \(\vec{A}\) along vector \(\vec{B}\) will be ____________ m."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(21, 15, (285, 685, 565, 880), "vectors A and B drawn from a common point at angle theta, with the component A cos theta of A marked along B"),
    r"Component = \(A\cos\theta\)",
    r"where \(\cos\theta = \frac{\vec{A}\cdot\vec{B}}{AB}\)",
    r"component = \(A\left(\frac{\vec{A}\cdot\vec{B}}{AB}\right)\)",
    r"\(\Rightarrow \frac{\vec{A}\cdot\vec{B}}{B}\)",
    r"\(\vec{A}\cdot\vec{B} = 2 + 6 - 2 = 6\)",
    r"\(|\vec{B}| = \sqrt{1 + 4 + 4} \Rightarrow 3\)",
    r"Component = 6/3 = 2"))

at(16)

q(22, "System of Particles and Rotational Motion",
  p(r"The radius of gyration of a cylindrical rod about an axis of rotation perpendicular to its length and passing through the center will be ____________ \(m\).",
    r"Given, the length of the rod is \(10\sqrt{3}\ m\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(I = \frac{m\ell^2}{12} = mk^2\)",
    r"\(\Rightarrow k^2 = \frac{\ell^2}{12} \Rightarrow k = \frac{\ell}{\sqrt{12}} = \frac{10\sqrt{3}}{\sqrt{12}} = \frac{10\sqrt{3}}{2\sqrt{3}} = 5\)"))

q(23, "Ray Optics and Optical Instruments",
  p(r"In the given figure, the face \(AC\) of the equilateral prism is immersed in a liquid of refractive index \(\text{'}n\text{'}\). For incident angle \(60^\circ\) at the side \(AC\), the refracteel light beam just grazes along face \(AC\). The refractive index of the liquid \(n = \frac{\sqrt{x}}{4}\).",
    r"The value of \(x\) is ____________.",
    r"(Given refractive index of glass = 1.5)",
    img(23, 16, (482, 705, 815, 942), "an equilateral glass prism ABC of refractive index 1.5 with face AC on the left immersed in a liquid of refractive index n; a ray enters through face AB at the upper right and meets face AC at an incident angle of 60 degrees, with the emergent ray leaving at the bottom")),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(\sin c = \frac{n_r}{n_d}\)",
    r"\(\Rightarrow \sin 60^\circ = \frac{n}{3/2} = \frac{2n}{3}\)",
    r"\(\Rightarrow \frac{2n}{3} = \frac{\sqrt{3}}{2}\)",
    r"\(\Rightarrow n = \frac{\sqrt{27}}{4}\)"))

at(17)

q(24, "Nuclei",
  p(r"Two lighter nuclei combine to form a comparatively heavier nucleus by the relation given below :",
    r"\({}_{1}^{2}X + {}_{1}^{2}X = {}_{2}^{4}Y\)",
    r"The binding energies per nucleon for \({}_{1}^{2}X\) and \({}_{2}^{4}Y\) are 1.1 MeV and 7.6 MeV respectively. The energy released in this process is ____________ MeV."),
  [],
  {"value": 26, "tolerance": 0},
  p(r"\(BE_1 = (1.1\ \mathrm{MeV}) \times 2 \times 2 = 4.4\ \mathrm{MeV}\)",
    r"\(BE_F = (7.6\ \mathrm{MeV}) \times 4 = 30.4\ \mathrm{MeV}\)",
    r"Energy released = (&minus;4.4 MeV) &minus; (&minus;30.4 MeV)",
    r"= 26 MeV"))

q(25, "Mechanical Properties of Solids",
  p(r"A uniform heavy rod of mass 20 kg, cross sectional area 0.4 m<sup>2</sup> and length 20 m is hanging from a fixed support. Neglecting the lateral contraction, the elongation in the rod due to its own weight is \(x \times 10^{-9}\) m. The value of x is ____________.",
    r"(Given, young modulus \(Y = 2 \times 10^{11}\ Nm^{-2}\) and \(g = 10\ ms^{-2}\))"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\Delta\ell = \frac{Mg\ell}{2AY} = \frac{20 \times 10 \times 20}{2 \times 0.4 \times 2 \times 10^{11}}\)",
    r"\(= \frac{4 \times 10^{4}}{2 \times 4 \times 2} \times 10^{-11}\)",
    r"\(= 0.25 \times 10^{-7}\)",
    r"\(= 25 \times 10^{-9}\) m"))

at(18)

q(26, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The typical transfer characteristics of a transistor in CE configuration is shown in figure. A load resistor of 2 k\(\Omega\) is connected in the collector branch of the circuit used. The input resistance of the transistor is 0.50 k\(\Omega\). The voltage gain of the transistor is ____________.",
    img(26, 18, (465, 235, 840, 600), "a graph of collector current I_C in mA (vertical axis, marks at 5, 10, 15, 20) against base current I_B in microamperes (horizontal axis, marks at 100, 200, 300, 400): a straight line through the origin passing through the points (100, 5), (200, 10), (300, 15) and (400, 20), with dashed guide lines")),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(\beta_{ac} = \frac{\Delta i_c}{\Delta i_B} = \frac{(10 - 5) \times 10^{-3}}{(200 - 100) \times 10^{-6}} = 50\)",
    r"\(A_v = \frac{R_{out}}{R_{in}} \beta = 50 \times \frac{2}{0.5} = 200\)."))

q(27, "Electric Charges and Fields",
  p(r"Three point charges of magnitude \(5\mu C\), \(0.16\mu C\) and \(0.3\mu C\) are located at the vertices \(A, B, C\) of a right angled triangle whose sides are \(AB = 3\) cm, \(BC = 3\sqrt{2}\) cm and \(CA = 3\) cm and point \(A\) is the right angle corner. Charge at point A experiences ____________ N of electrostatic force due to the other two charges."),
  [],
  {"value": 17, "tolerance": 0},
  p(img(27, 19, (350, 150, 690, 375), "a right-angled triangle with the right angle at A: charge 0.3 microcoulomb at C directly above A, charge 0.16 microcoulomb at B, 3 cm to the right of A, charge 5 microcoulomb at A with its two force components drawn as arrows, one to the left and one downwards; both sides marked 3 cm"),
    r"\(F_1 = \frac{k(5)(.16) \times 10^{-12}}{(.03)^2}\), \(F_2 = \frac{k(5)(.3) \times 10^{-12}}{(.03)^2}\)",
    r"\(F_{net} = \sqrt{F_1^2 + F_2^2}\)",
    r"\(= \frac{k(5) \times 10^{-12}}{(.03)^2}\sqrt{(.16)^2 + (.3)^2}\)",
    r"\(= \frac{9 \times 10^{9} \times 5 \times 10^{-12}}{9 \times 10^{-4}}\sqrt{(256 + 900) \times 10^{-4}}\)",
    r"\(= 5 \times 10\sqrt{256 + 900} \times 10^{-2}\)",
    r"\(= .5\sqrt{1156}\)",
    r"\(= .5 \times 34 = 17\)"),
  note="The printed working is partly overprinted in the PDF (the F_1 and F_2 lines overlap the F_net line); the first two lines of the working are reconstructed from the legible parts. The answer 17 N agrees with F_1 = 8 N and F_2 = 15 N.")

at(19)

q(28, "Electromagnetic Induction",
  p(r"In a coil of resistance 8 \(\Omega\), the magnetic flux due to an external magnetic field varies with time as \(\phi = \frac{2}{3}(9 - t^2)\). The value of total heat produced in the coil, till the flux becomes zero, will be ____________ J."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\phi = \frac{2}{3}(9 - t^2) = 0 \Rightarrow t = 3\) sec.",
    r"Induced EMF in coil is \(\varepsilon = -\frac{d\phi}{dt}\)",
    r"\(\Rightarrow \varepsilon = -\frac{2}{3}(0 - 2t)\)",
    r"\(\Rightarrow \varepsilon = \frac{4t}{3}\)",
    r"Now Heat produced \(H = \int \frac{\varepsilon^2}{R} dt\)",
    r"\(\Rightarrow H = \frac{16}{9 \times 8}\int_0^3 t^2 dt = \frac{16}{9 \times 8} \times \frac{1}{3} \times 27 = 2\) Joule"))

at(20)

q(29, "Current Electricity",
  p(r"A potentiometer wire of length 300 cm is connected in series with a resistance 780 \(\Omega\) and a standard cell of emf 4V. A constant current flows through potentiometer wire. The length of the null point for cell of emf 20 mV is found to be 60 cm. The resistance of the potentiometer wire is ____________ \(\Omega\)."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\frac{4}{780 + R} \times \frac{R}{300} \times 60 = 20 \times 10^{-3}\)",
    r"\(R = 20\)"))

q(30, "Oscillations",
  p(r"As per given figures, two springs of spring constants \(k\) and \(2k\) are connected to mass \(m\). If the period of oscillation in figure (a) is 3s, then the period of oscillation in figure (b) will be \(\sqrt{x}\ s\). The value of \(x\) is ____________.",
    img(30, 20, (470, 510, 825, 770, ), "figure (a): mass m hanging from the ceiling through two springs k and 2k in series; figure (b): mass m hanging from the ceiling through the same two springs k and 2k side by side in parallel")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"In case-I \(\quad k_{eq} = \frac{2k \cdot k}{2k + k} = \frac{2k}{3}\)",
    r"In case-II \(\quad k_{eq} = k + 2k = 3k\)",
    r"In case-I \(\quad T = 3 = 2\pi\sqrt{\frac{m}{2k/3}} = 2\pi\sqrt{\frac{3m}{2k}}\)",
    r"In case-II \(\quad T = 2\pi\sqrt{\frac{m}{3k}}\)",
    r"So, dividing the equations",
    r"\(\frac{T}{3} = \frac{1}{\sqrt{3}} \times \frac{\sqrt{2}}{\sqrt{3}} \Rightarrow T = \sqrt{2}\)",
    r"So, \(x = 2\)"))

paper.save()
