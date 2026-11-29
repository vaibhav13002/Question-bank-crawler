"""25 Jul 2022 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electromagnetic Waves",
  p("In AM modulation, a signal is modulated on a carrier wave such that maximum and minimum amplitudes are found to be 6 V and 2 V respectively. The modulation index is"),
  opts("100%", "80%", "60%", "50%"),
  ["D"],
  p(r"\(A_{max} = 6\) V",
    r"\(A_{min} = 2\) V",
    r"\(\mu = \frac{A_{max} - A_{min}}{A_{max} + A_{min}} = \frac{6 - 2}{6 + 2} = 0.5\)",
    r"\(\mu = 50\ \%\)"))

q(2, "Moving Charges and Magnetism",
  p(r"The electric current in a circular coil of 2 turns produces a magnetic induction \(B_1\) at its centre. The coil is unwound and is rewound into a circular coil of 5 turns and the same current produces a magnetic induction \(B_2\) at its centre. The ratio of \(\frac{B_2}{B_1}\) is-"),
  opts(r"\(\frac{5}{2}\)", r"\(\frac{25}{4}\)", r"\(\frac{5}{4}\)", r"\(\frac{25}{2}\)"),
  ["B"],
  p(r"\(B = \frac{n\mu_0 I}{2R}\)",
    r"\(B_1 = \frac{2\mu_0 I}{2R_1}\)",
    r"\(B_2 = \frac{5\mu_0 I}{2R_2}\)",
    r"\(R_2 = \frac{2R_1}{5}\)",
    r"\(\Rightarrow \frac{B_2}{B_1} = \frac{5}{2} \times \frac{R_1}{R_2} = \frac{25}{4}\)"))

q(3, "Mechanical Properties of Fluids",
  p(r"A drop of liquid of density \(\rho\) is floating half immersed in a liquid of density \(\sigma\) and surface tension \(7.5 \times 10^{-4}\ \text{N cm}^{-1}\). The radius of drop in cm will be \((g = 10\ \text{ms}^{-2})\)"),
  opts(r"\(\frac{15}{\sqrt{(2\rho - \sigma)}}\)", r"\(\frac{15}{\sqrt{(\rho - \sigma)}}\)",
       r"\(\frac{3}{2\sqrt{(\rho - \sigma)}}\)", r"\(\frac{3}{20\sqrt{(2\rho - \sigma)}}\)"),
  ["A"],
  p("Balancing the forces on drop",
    r"\(2\pi RT + \frac{4}{3}\pi R^3\rho g = \frac{2}{3}\pi R^3\sigma g\)",
    img(3, 2, (180, 192, 410, 330), "a circle representing the drop with a horizontal dashed line through its centre marking the liquid surface"),
    r"\(\Rightarrow 2T = \frac{2R^2}{3}(\sigma - 2\rho) \times 10 \Rightarrow \frac{15 \times 10^{-2} \times 3}{10(\sigma - 2\rho)2} = R^2\)",
    r"\(R = \frac{3}{2 \times 10}\sqrt{\frac{1}{(\sigma - 2\rho)}}\)",
    r"\(= \frac{3}{20}\sqrt{\frac{1}{\sigma - 2\rho}}\) (in m)",
    r"(R) in cm \(= \frac{3 \times 100}{20}\sqrt{\frac{1}{\sigma - 2\rho}} = 15 \times \frac{1}{\sqrt{(\sigma - 2\rho)}}\)",
    r"Now if \(2\rho \gt \sigma\), \(R_{\text{in cm}} = \frac{15}{\sqrt{2\rho - \sigma}}\)"))

at(2)

q(4, "Laws of Motion",
  p(r"Two billiard balls of mass 0.05 kg each moving in opposite directions with 10 ms<sup>-1</sup> collide and rebound with the same speed. If the time duration of contact is t = 0.005 s, then what is the force exerted on the ball due to each other ?"),
  opts("100 N", "200 N", "300 N", "400 N"),
  ["B"],
  p("Change in momentum of one ball",
    r"\(= 2 \times (0.05)(10)\) kg m/s",
    r"\(= 1\) kg m/s",
    r"\(\Rightarrow F_{avg} = \frac{1}{\Delta t} = \frac{1}{0.005}\) N = 200 N"))

q(5, "Laws of Motion",
  p("For a free body diagram shown in the figure, the four forces are applied in the 'x' and 'y' directions. What additional force must be applied and at what angle with positive x-axis so that net acceleration of body is zero?",
    img(5, 2, (410, 1030, 730, 1300), "a circular body with four forces in the x-y plane: 7 N along +y, 8 N along -y, 5 N along +x and 6 N along -x")),
  opts(r"\(\sqrt{2}\) N, 45°", r"\(\sqrt{2}\) N, 135°", r"\(\frac{2}{\sqrt{3}}\) N, 30°", "2N, 45°"),
  ["A"],
  p(r"Resultant of already applied forces \(= -\hat{i} - \hat{j}\)",
    r"\(\Rightarrow\) Force required to balance \(= \hat{i} + \hat{j}\)",
    r"\(\Rightarrow\) Force required \(= \sqrt{2}\) N in magnitude at angle 45° with +ve x-axis"))

at(3)

q(6, "Electrostatic Potential and Capacitance",
  p(r"Capacitance of an isolated conducting sphere of radius \(R_1\) becomes n times when it is enclosed by a concentric conducting sphere of radius \(R_2\) connected to earth. The ratio of their radii \(\left(\frac{R_2}{R_1}\right)\) is-"),
  opts(r"\(\frac{n}{n - 1}\)", r"\(\frac{2n}{2n + 1}\)", r"\(\frac{n + 1}{n}\)", r"\(\frac{2n + 1}{n}\)"),
  ["A"],
  p(r"Initially \(= C_0 = 4\pi\varepsilon_0 R_1\)",
    r"finally \(\frac{4\pi\varepsilon_0 R_1 R_2}{R_2 - R_1} = nC_0 = 4\pi\varepsilon_0 nR_1\)",
    r"\(\frac{R_2}{R_2 - R_1} = n\)",
    r"\(1 - \frac{R_1}{R_2} = \frac{1}{n}\)",
    r"\(\frac{R_1}{R_2} = \frac{n - 1}{n}\)",
    r"\(\frac{R_2}{R_1} = \frac{n}{n - 1}\)"))

q(7, "Dual Nature of Radiation and Matter",
  p(r"The ratio of wavelengths of proton and deuteron accelerated by potential \(V_p\) and \(V_d\) is 1 : \(\sqrt{2}\). Then, the ratio of \(V_p\) to \(V_d\) will be:"),
  opts("1 : 1", r"\(\sqrt{2}\) : 1", "2 : 1", "4 : 1"),
  ["D"],
  p(r"\(\lambda = \frac{h}{mv} = \frac{h}{\sqrt{2meV}}\)",
    r"so \(\frac{\lambda_p}{\lambda_d} = \frac{\sqrt{m_d V_d}}{\sqrt{m_p V_p}} = \frac{1}{\sqrt{2}}\)",
    r"\(\frac{2V_d}{V_p} = \frac{1}{2}\)",
    r"\(\frac{V_p}{V_d} = \frac{4}{1}\)"))

q(8, "Ray Optics and Optical Instruments",
  p("For an object placed at a distance 2.4 m from a lens, a sharp focused image is observed on a screen placed at a distance 12 cm form the lens. A glass plate of refractive index 1.5 and thickness 1 cm is introduced between lens and screen such that the glass plate plane faces parallel to the screen. By what distance should the object be shifted so that a sharp focused image is observed again on the screen?"),
  opts("0.8 m", "3.2 m", "1.2 m", "5.6 m"),
  ["B"],
  p("The shift produced by the glass plate is",
    r"\(d = t\left(1 - \frac{1}{\mu}\right) = 1 \times \left(1 - \frac{1}{1.5}\right) = \frac{1}{3}\) cm",
    r"So final image must be produced at \(\left(12 - \frac{1}{3}\right)\) cm \(= \frac{35}{3}\) cm from lens so that glass plate must shift it to produce image at screen so",
    r"\(\frac{1}{12} - \frac{1}{-240} = \frac{1}{f} = \frac{1}{35/3} - \frac{1}{u}\)",
    r"\(\frac{1}{u} = \frac{3}{35} - \frac{1}{12} - \frac{1}{240}\)",
    r"or \(u = -560\) cm",
    "so shift = 5.6 - 2.4 = 3.2 m"))

at(4)

q(9, "Electromagnetic Waves",
  p(r"Light wave traveling in air along x-direction is given by \(E_y = 540\sin\pi \times 10^4\,(x - ct)\ \text{Vm}^{-1}\). Then, the peak value of magnetic field of wave will be (Given \(c = 3 \times 10^8\ \text{ms}^{-1}\))"),
  opts(r"\(18 \times 10^{-7}\) T", r"\(54 \times 10^{-7}\) T", r"\(54 \times 10^{-8}\) T", r"\(18 \times 10^{-8}\) T"),
  ["A"],
  p(r"\(c = 3 \times 10^8\) m/sec",
    r"\(B = \frac{E}{c} = \frac{540}{3 \times 10^8} = 18 \times 10^{-7}\) T"))

q(10, "Alternating Current",
  p("When you walk through a metal detector carrying a metal object in your pocket, it raises an alarm. This phenomenon works on:"),
  opts("Electromagnetic induction", "Resonance in ac circuits", "Mutual induction in ac circuits", "Interference of electromagnetic waves"),
  ["B"],
  p("Metal detector works on the principle of resonance in ac circuits."))

q(11, "Moving Charges and Magnetism",
  p(r"An electron with energy 0.1 keV moves at right angle to the earth's magnetic field of \(1 \times 10^{-4}\ \text{Wbm}^{-2}\). The frequency of revolution of the electron will be (Take mass of electron = \(9.0 \times 10^{-31}\) kg)"),
  opts(r"\(1.6 \times 10^5\) Hz", r"\(5.6 \times 10^5\) Hz", r"\(2.8 \times 10^6\) Hz", r"\(1.8 \times 10^6\) Hz"),
  ["C"],
  p(r"\(T = \frac{2\pi m}{Bq}\)",
    r"\(\Rightarrow\) Frequency \(f = \frac{Bq}{2\pi m}\)",
    r"\(= \frac{10^{-4} \times 1.6 \times 10^{-19}}{2\pi \times 9 \times 10^{-31}}\)",
    r"\(= 2.8 \times 10^6\) Hz"))

q(12, "Current Electricity",
  p("A current of 15 mA flows in the circuit as shown in figure. The value of potential difference between the points A and B will be",
    img(12, 4, (470, 1110, 745, 1380), r"a circuit with a 10 k\(\Omega\) and a 5 k\(\Omega\) resistor in parallel, in series with a 5 k\(\Omega\) resistor and another 10 k\(\Omega\) resistor, between terminals A and B, carrying a current of 15 mA")),
  opts("50 V", "75 V", "150 V", "275 V"),
  ["D"],
  p(r"Effective \(R = \left[5 + \frac{5 \times 10}{5 + 10} + 10\right]\) k\(\Omega\)",
    r"\(= \frac{275}{15}\) k\(\Omega\)",
    r"\(\Rightarrow \Delta V_{AB} = 15\) mA \(\times \frac{275}{15}\) k\(\Omega\)",
    r"\(= 275\) V"))

at(5)

q(13, "Gravitation",
  p(r"The length of a seconds pendulum at a height h = 2R from earth surface will be (Given R = Radius of earth and acceleration due to gravity at the surface of earth, \(g = \pi^2\ \text{ms}^{-2}\))"),
  opts(r"\(\frac{2}{9}\) m", r"\(\frac{4}{9}\) m", r"\(\frac{8}{9}\) m", r"\(\frac{1}{9}\) m"),
  ["D"],
  p(r"\(g = \frac{GM}{(R + h)^2} = \frac{GM}{9R^2} = \frac{g_0}{9}\)",
    r"\(\Rightarrow T = 2\pi\sqrt{\frac{\ell}{g}} = 2\pi\sqrt{\frac{\ell}{g_0/9}}\)",
    r"\(\Rightarrow 2 = 2\pi\sqrt{\frac{9\ell}{g_0}}\)",
    r"\(\Rightarrow \ell = \frac{g_0}{9\pi^2} = \frac{1}{9}\) m"))

q(14, "Kinetic Theory",
  p(r"Sound travels in a mixture of two moles of helium and n moles of hydrogen. If rms speed of gas molecules in the mixture is \(\sqrt{2}\) times the speed of sound, then the value of n will be"),
  opts("1", "2", "3", "4"),
  ["B"],
  p(r"Molar mass \(M = \frac{2 \times 4 + n \times 1}{2 + n}\) ...(i)",
    r"Also, \(\gamma = \frac{n_1 C_{P_1} + n_2 C_{P_2}}{n_1 C_{V_1} + n_2 C_{V_2}} = \frac{2 \times 5R + n \times 7R}{2 \times 3R + n \times 5R}\)",
    r"\(\Rightarrow \gamma = \frac{10 + 7n}{6 + 5n}\) ...(ii)",
    r"Given that \(V_{rms} = \sqrt{2}\,V_{sound}\)",
    r"\(\Rightarrow \sqrt{\frac{3RT}{M}} = \sqrt{2}\sqrt{\frac{\gamma RT}{M}}\)",
    r"\(\Rightarrow \gamma = \frac{3}{2}\)",
    r"\(\Rightarrow n = 2\)"))

q(15, "Thermodynamics",
  p(r"Let \(\eta_1\) is the efficiency of an engine at \(T_1 = 447°C\) and \(T_2 = 147°C\) while \(\eta_2\) is the efficiency at \(T_1 = 947°C\) and \(T_2 = 47°C\). The ratio \(\frac{\eta_1}{\eta_2}\) will be"),
  opts("0.41", "0.56", "0.73", "0.70"),
  ["B"],
  p(r"\(\eta_1 = 1 - \frac{420}{720} = \frac{300}{720}\)",
    r"and \(\eta_2 = 1 - \frac{320}{1220} = \frac{900}{1220}\)",
    r"\(\Rightarrow \frac{\eta_1}{\eta_2} = \frac{300}{720} \times \frac{1220}{900} \simeq 0.56\)"))

at(6)

q(16, "Gravitation",
  p(r"An object is taken to a height above the surface of earth at a distance \(\frac{5}{4}\) R from the centre of the earth. Where radius of earth, R = 6400 km. The percentage decrease in the weight of the object will be"),
  opts("36%", "50%", "64%", "25%"),
  ["A"],
  p(r"\(w = mg\)",
    r"\(w' = \frac{mg}{\left(1 + \frac{h}{R}\right)^2} = \frac{mg}{\left(\frac{5}{4}\right)^2} = \frac{16}{25}mg\)",
    r"\(\therefore\) % decrease in weight",
    r"\(= \left(1 - \frac{16}{25}\right) \times 100\%\)",
    r"= 36%"))

q(17, "Work, Energy and Power",
  p(r"A bag of sand of mass 9.8 kg is suspended by a rope. A bullet of 200 g travelling with speed 10 ms<sup>-1</sup> gets embedded in it, then loss of kinetic energy will be"),
  opts("4.9 J", "9.8 J", "14.7 J", "19.6 J"),
  ["B"],
  p(r"Loss in KE \(= \frac{1}{2} \times \frac{m_1 m_2}{m_1 + m_2} \times v^2\)",
    r"\(= \frac{1}{2} \times \frac{9.8 \times 0.2}{10} \times (10)^2\)",
    r"= 9.8 J"))

q(18, "Motion in a Plane",
  p(r"A ball is projected from the ground with a speed 15 ms<sup>-1</sup> at an angle \(\theta\) with horizontal so that its range and maximum height are equal, then '\(\tan\theta\)' will be equal to"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)", "2", "4"),
  ["D"],
  p(r"\(\because \tan\theta = \frac{4H}{R}\)",
    r"\(\Rightarrow \tan\theta = 4 \times 1\)",
    r"\(\Rightarrow \tan\theta = 4\)"))

q(19, "Units and Measurement",
  p("The maximum error in the measurement of resistance, current and time for which current flows in an electrical circuit are 1%, 2% and 3% respectively. The maximum percentage error in the detection of the dissipated heat will be"),
  opts("2", "4", "6", "8"),
  ["D"],
  p(r"\(\because H = i^2 Rt\)",
    r"\(\because\) % error in H \(= 2 \times 2\% + 1\% + 3\% = 8\%\)"))

at(7)

q(20, "Atoms",
  p(r"Hydrogen atom from excited state comes to the ground state by emitting a photon of wavelength \(\lambda\). The value of principal quantum number 'n' of the excited state will be, (R: Rydberg constant)"),
  opts(r"\(\sqrt{\frac{\lambda R}{\lambda - 1}}\)", r"\(\sqrt{\frac{\lambda R}{\lambda R - 1}}\)",
       r"\(\sqrt{\frac{\lambda}{\lambda R - 1}}\)", r"\(\sqrt{\frac{\lambda R^2}{\lambda R - 1}}\)"),
  ["B"],
  p(r"\(\because \frac{1}{\lambda} = R\left(\frac{1}{1^2} - \frac{1}{n^2}\right)\)",
    r"\(\Rightarrow \frac{1}{\lambda R} = 1 - \frac{1}{n^2}\)",
    r"\(\Rightarrow \frac{1}{n^2} = 1 - \frac{1}{\lambda R} = \frac{\lambda R - 1}{\lambda R} \Rightarrow n = \sqrt{\frac{\lambda R}{\lambda R - 1}}\)"))

q(21, "Motion in a Straight Line",
  p(r"A particle is moving in a straight line such that its velocity is increasing at 5 ms<sup>-1</sup> per meter. The acceleration of the particle is ________ ms<sup>-2</sup> at a point where its velocity is 20 ms<sup>-1</sup>."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\frac{dv}{dx} = 5\) ms<sup>-1</sup>/m",
    "Acceleration of particle",
    "when v = 20 m/s",
    r"\(a = v\frac{dv}{dx} = 20(5)\) m/s<sup>2</sup> = 100 m/s<sup>2</sup>"))

q(22, "System of Particles and Rotational Motion",
  p(r"Three identical spheres each of mass M are placed at the corners of a right angled triangle with mutually perpendicular sides equal to 3 m each. Taking point of intersection of mutually perpendicular sides as origin, the magnitude of position vector of centre of mass of the system will be \(\sqrt{x}\) m. The value of x is ________"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(22, 7, (545, 940, 870, 1245), "a right-angled isosceles triangle with a mass M at each corner, the perpendicular sides of 3 m each and a 45 degree angle at the right-hand corner; the centre of mass is marked at distance d from the right-angle corner along the line towards the hypotenuse, which is of length l"),
    r"\(d_{cm} = 3\sin 45° = \frac{3}{\sqrt{2}}\)",
    r"\(d_{cm} = \frac{2}{3} \times \frac{3}{\sqrt{2}} = \sqrt{2} = \sqrt{x}\)",
    "x = 2"))

at(8)

q(23, "Thermal Properties of Matter",
  p(r"A block of ice of mass 120 g at temperature 0°C is put in 300 g of water at 25°C. The x g of ice melts as the temperature of the water reaches 0°C. The value of x is ________. [Use specific heat capacity of water = 4200 Jkg<sup>-1</sup>K<sup>-1</sup>, Latent heat of ice = \(3.5 \times 10^5\) Jkg<sup>-1</sup>]"),
  [],
  {"value": 90, "tolerance": 0},
  p("Heat lost by water = Heat gained by ice",
    r"\(0.3 \times 4200 \times 25 = x \times 3.5 \times 10^5\)",
    r"\(x = \frac{0.3 \times 4200 \times 25}{3.5 \times 10^5}\)",
    r"\(= 90 \times 100 \times 10^5 \times 10^3\) gram = 90 gm"))

q(24, "Atoms",
  p(r"\(\frac{x}{x + 4}\) is the ratio of energies of photons produced due to transition of an electron of hydrogen atom from its",
    "(i) Third permitted energy level to the second level and",
    "(ii) The highest permitted energy level to the second permitted level.",
    "The value of x will be ________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(E_n = -\frac{13.6}{n^2}\) eV",
    r"\(\frac{\frac{1}{2^2} - \frac{1}{3^2}}{\frac{1}{2^2}} = \frac{x}{x + 4}\)",
    r"\(\Rightarrow \frac{9 - 4}{9 \times 4 \times \frac{1}{4}} = \frac{x}{x + 4} = \frac{5}{9}\)",
    "x = 5"))

q(25, "Current Electricity",
  p("In a potentiometer arrangement, a cell of emf 1.20 V gives a balance point at 36 cm length of wire. This cell is now replaced by another cell of emf 1.80 V. The difference in balancing length of potentiometer wire in above conditions will be ________ cm."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(E \propto \ell\)",
    r"\(\frac{1.2}{1.8} = \frac{36}{\ell'}\)",
    r"\(\ell' = \frac{3}{2} \times 36 = 54\) cm",
    r"\(\Delta\ell = \ell' - \ell = 54 - 36 = 18\) cm"))

q(26, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Two ideal diodes are connected in the network as shown is figure. The equivalent resistance between A and B is ___ \(\Omega\).",
    img(26, 8, (280, 1150, 570, 1345), r"a diamond-shaped network between A (+) and B (-): two diodes on the upper arms, a 20 \(\Omega\) resistor on the lower left arm, a 15 \(\Omega\) resistor on the lower right arm and a 20 \(\Omega\) resistor joining the top and bottom corners")),
  [],
  {"value": 25, "tolerance": 0},
  p(img(26, 9, (185, 155, 545, 390), r"the equivalent circuit with the conducting diode between C and D, a 20 \(\Omega\) resistor from D to the bottom, a 20 \(\Omega\) resistor from C to the bottom and a 15 \(\Omega\) resistor from the bottom to B"),
    r"\(R = \frac{20 \times 20}{40} + 15 = 25\ \Omega\)"))

at(9)

q(27, "Waves",
  p(r"Two waves executing simple harmonic motions travelling in the same direction with same amplitude and frequency are superimposed. The resultant amplitude is equal to the \(\sqrt{3}\) times of amplitude of individual motions. The phase difference between the two motions is ____ (degree)."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(A_{net} = \sqrt{A_1^2 + A_2^2 + 2A_1 A_2\cos\phi}\)",
    r"\(\sqrt{3}A = \sqrt{A^2 + A^2 + 2A^2\cos\phi}\)",
    r"\(3A^2 = 2A^2 + 2A^2\cos\phi\)",
    r"\(\cos\phi = \frac{1}{2}\)",
    r"\(\phi = 60°\)"))

q(28, "Electrostatic Potential and Capacitance",
  p("Two parallel plate capacitors of capacity C and 3C are connected in parallel combination and charged to a potential difference 18 V. The battery is then disconnected and the space between the plates of the capacitor of capacity C is completely filled with a material of dielectric constant 9. The final potential difference across the combination of capacitors will be ____ V."),
  [],
  {"value": 6, "tolerance": 0},
  p(img(28, 9, (405, 890, 875, 1135), "left, capacitors C and 3C in parallel across an 18 V battery, with charges 18CV and 54CV; right, the capacitors after the battery is removed, C filled with dielectric K = 9 to give 9C in parallel with 3C"),
    r"\(V_{common} = \frac{18CV + 54CV}{3C + 9C} = 6\) V"))

q(29, "Ray Optics and Optical Instruments",
  p("A convex lens of focal length 20 cm is placed in front of a convex mirror with principal axis coinciding each other. The distance between the lens and mirror is 10 cm. A point object is placed on principal axis at a distance of 60 cm from the convex lens. The image formed by combination coincides the object itself. The focal length of the convex mirror is________cm."),
  [],
  {"value": 10, "tolerance": 0},
  p(img(29, 10, (200, 160, 560, 405), "a point object O on the axis 60 cm from a convex lens of focal length 20 cm, with a convex mirror 10 cm beyond the lens"),
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{v} - \frac{1}{-60} = \frac{1}{20}\)",
    r"\(\frac{1}{v} = -\frac{1}{60} + \frac{1}{20} = \frac{-1 + 3}{60} = \frac{2}{60}\)",
    r"\(\Rightarrow v = +30\) cm",
    r"\(\therefore\) Radius of curvature of mirror = 30 - 10 = 20 cm",
    r"\(\Rightarrow f_{mirror} = \frac{20}{2} = 10\) cm"))

at(10)

q(30, "Electromagnetic Induction",
  p(r"Magnetic flux (in weber) in a closed circuit of resistance 20 \(\Omega\) varies with time t(s) as \(\varphi = 8t^2 - 9t + 5\). The magnitude of the induced current at t = 0.25 s will be _____ mA."),
  [],
  {"value": 250, "tolerance": 0},
  p(r"\(R = 20\ \Omega\)",
    r"\(\phi = 8t^2 - 9t + 5\)",
    r"\(\varepsilon = \left|-\frac{d\phi}{dt}\right| = |16t - 9| = 5\)",
    r"\(i = \frac{\varepsilon}{R} = \frac{5}{20} = 0.25\) A \(= \frac{0.25}{10^3} \times 10^3\) A = 250 mA"))

paper.save()
