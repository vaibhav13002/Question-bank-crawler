"""27 Jul 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-27-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"An expression of energy density is given by \(u = \frac{\alpha}{\beta}\sin\left(\frac{\alpha x}{kt}\right)\), where \(\alpha\), \(\beta\) are constants, \(x\) is displacement, \(k\) is Boltzmann constant and t is the temperature. The dimensions of \(\beta\) will be :"),
  opts(r"\([ML^2T^{-2}\theta^{-1}]\)", r"\([M^0L^2T^{-2}]\)", r"\([M^0L^0T^0]\)", r"\([M^0L^2T^0]\)"),
  ["D"],
  p(r"dimensionally \(\alpha x = kT\)",
    r"\(\alpha = kT/x = PV/x = F\)",
    r"\(E/V = F/\beta\)",
    r"\(\beta = \frac{FV}{E} = \frac{FV}{FL} = \frac{L^3}{L} = L^2\)"))

q(2, "Motion in a Plane",
  p(r"A body of mass 10 kg is projected at an angle of \(45^\circ\) with the horizontal. The trajectory of the body is observed to pass through a point (20, 10). If T is the time of flight, then its momentum vector, at time \(t = \frac{T}{\sqrt{2}}\), is ________.",
    r"[Take \(g = 10\ \mathrm{m/s^2}\)]"),
  opts(r"\(100\hat{i} + (100\sqrt{2} - 200)\hat{j}\)", r"\(100\sqrt{2}\,\hat{i} + (100 - 200\sqrt{2})\hat{j}\)",
       r"\(100\hat{i} + (100 - 200\sqrt{2})\hat{j}\)", r"\(100\sqrt{2}\,\hat{i} + (100\sqrt{2} - 200)\hat{j}\)"),
  ["D"],
  p(img(2, 3, (215, 135, 550, 245), "the parabolic path of a projectile launched with speed u at angle theta, passing through the point (20, 10) at its highest point"),
    r"\(y = x\tan\theta - \frac{1}{2}\frac{gx^2}{u^2\cos^2\theta}\)",
    r"\(\Rightarrow 10 = 20\tan 45^\circ - \frac{1 \times 10 \times 20^2}{2u^2(\cos 45^\circ)^2}\)",
    r"\(\Rightarrow u = 20\)",
    r"Time of flight \(T = \frac{2u\sin\theta}{g} = \frac{2 \times 20 \times \sin 45^\circ}{10} = 2\sqrt{2}\)",
    r"Momentum at \(t = \frac{T}{\sqrt{2}} = 2\) sec is",
    r"\(P = m[u\cos\theta\,\hat{i} + (u\sin\theta - gt)\hat{j}]\)",
    r"\(= 10[20\cos 45^\circ\,\hat{i} + (20\sin 45^\circ - 10 \times 2)\hat{j}]\)",
    r"\(= 100\sqrt{2}\,\hat{i} - 100\sqrt{2}(\sqrt{2} - 1)\hat{j}\)"))

at(3)

q(3, "Laws of Motion",
  p(r"A block of mass M slides down on a rough inclined plane with constant velocity. The angle made by the incline plane with horizontal is \(\theta\). The magnitude of the contact force will be :"),
  opts(r"Mg", r"\(Mg\cos\theta\)", r"\(\sqrt{Mg\sin\theta + Mg\cos\theta}\)", r"\(Mg\sin\theta\sqrt{1 + \mu}\)"),
  ["A"],
  p("Block is moving with constant velocity so acceleration of the block is zero.",
    "So, net force on the block is zero",
    r"\(F_{plane} + mg = 0\)",
    r"\(F_{plane} = -mg\)"))

at(4)

q(4, "Laws of Motion",
  p(r"A block 'A' takes 2 s to slide down a frictionless incline of \(30^\circ\) and length '\(l\)', kept inside a lift going up with uniform velocity '\(v\)'. If the incline is changed to \(45^\circ\), the time taken by the block, to slide down the incline, will be approximately :"),
  opts("2.66 s", "0.83 s", "1.68 s", "0.70 s"),
  ["C"],
  p(r"\(\ell = 0 + \frac{1}{2}(g\sin 30^\circ)(2)^2\) ....(1)",
    r"\(\ell = 0 + \frac{1}{2}(g\sin 45^\circ)(t)^2\) ...(2)",
    r"(1) = (2)",
    r"\(\ell = 0 + \frac{1}{2}(g\sin 30^\circ)(2)^2 = \ell = 0 + \frac{1}{2}(g\sin 45^\circ)(t)^2\)",
    r"Solving \(t = (2)^{3/4} = 1.68\)"))

q(5, "Motion in a Straight Line",
  p(r"The velocity of the bullet becomes one third after it penetrates 4 cm in a wooden block. Assuming that bullet is facing a constant resistance during its motion in the block. The bullet stops completely after travelling at \((4 + x)\) cm inside the block. The value of \(x\) is :"),
  opts("2.0", "1.0", "0.5", "1.5"),
  ["C"],
  p(r"Let initial velocity of body at point A is v, AB is 4 cm.",
    img(5, 4, (482, 1072, 730, 1168), "a block with a bullet entering at A with speed v, passing B after 4 cm with speed v/3, and stopping at C a distance x beyond B"),
    r"From \(v^2 = u^2 - 2as\)",
    r"\((v/3)^2 = v^2 - 2a \times 4\)",
    r"\(a = v^2/9\)",
    r"Let on penetrating 4 cm in a wooden block, the body moves x distance from B to C.",
    r"So, for B to C",
    r"\(u = v/3,\ v = 0,\)",
    r"\(x = x,\ a = v^2/9\) (deceleration)",
    r"\(\therefore\ (0)^2 = \left(\frac{v}{3}\right)^2 - 2\cdot\frac{v^2}{9}\cdot x \Rightarrow x = \frac{1}{2}\)"))

at(5)

q(6, "Gravitation",
  p(r"A body of mass m is projected with velocity \(\lambda v_e\) in vertically upward direction from the surface of the earth into space. It is given that \(v_e\) is escape velocity and \(\lambda < 1\). If air resistance is considered to be negligible, then the maximum height from the centre of earth, to which the body can go, will be :",
    "(R : radius of earth)"),
  opts(r"\(\frac{R}{1 + \lambda^2}\)", r"\(\frac{R}{1 - \lambda^2}\)", r"\(\frac{R}{1 - \lambda}\)", r"\(\frac{\lambda^2 R}{1 - \lambda^2}\)"),
  ["B"],
  p(r"\(V_e = \sqrt{\frac{2GM}{R}}\)",
    r"\(V = \lambda V_e = \lambda\sqrt{\frac{2GM}{R}}\)",
    r"Initial total energy \(= \frac{1}{2}mv^2 - \frac{GMm}{R}\)",
    r"\(= \frac{1}{2}m\lambda^2\cdot\frac{2GM}{R} - \frac{GMm}{R}\)",
    r"Final total energy \(= \frac{1}{2}m(0)^2 - \frac{GMm}{x}\)",
    "Applying energy conservation",
    r"\(\frac{1}{2}m\lambda^2\cdot\frac{2GM}{R} - \frac{GMm}{R} = 0 - \frac{GMm}{x}\)",
    r"\(\frac{1}{x} = \frac{1}{R} - \frac{\lambda^2}{R}\)",
    r"\(x = \frac{R}{1 - \lambda^2}\)"))

at(6)

q(7, "Mechanical Properties of Solids",
  p(r"A steel wire of length 3.2 m (\(Y_s = 2.0 \times 10^{11}\ \mathrm{Nm^{-2}}\)) and a copper wire of length 4.4 m (\(Y_c = 1.1 \times 10^{11}\ \mathrm{Nm^{-2}}\)), both of radius 1.4 mm are connected end to end. When stretched by a load, the net elongation is found to be 1.4 mm. The load applied, in Newton, will be :",
    r"(Given \(\pi = \frac{22}{7}\))"),
  opts("360", "180", "1080", "154"),
  ["D"],
  p(r"\(y\frac{\Delta\ell}{\ell} = \frac{F}{A}\)",
    r"\(\Delta\ell = \frac{F\ell}{Ay}\)",
    r"\(\Delta\ell_1 + \Delta\ell_2 = \Delta\ell\)",
    r"\(F\left[\frac{\ell_1}{A_1y_1} + \frac{\ell_2}{A_2y_2}\right] = \Delta\ell\)",
    r"\(F = \frac{\Delta\ell}{\left[\frac{\ell_1}{Ay_1} + \frac{\ell_2}{Ay_2}\right]} = \frac{1.4 \times 10^{-3}}{\frac{1}{\pi \times (1.4 \times 10^{-3})^2}\left[\frac{3.2}{2 \times 10^{11}} + \frac{4.4}{1.1 \times 10^{11}}\right]}\)",
    r"\(= \frac{\pi(1.4)^3 \times 10^{-9} \times 10^{11}}{(1.6 + 4)} = 1.54 \times 10^2 = 154\) N"))

at(7)

q(8, "Thermodynamics",
  p(r"In 1<sup>st</sup> case, Carnot engine operates between temperatures 300 K and 100 K. In 2<sup>nd</sup> case, as shown in the figure, a combination of two engines is used. The efficiency of this combination (in 2<sup>nd</sup> case) will be :",
    img(8, 7, (255, 205, 480, 600), "second case: a 300 K reservoir, engine E1, a 200 K reservoir, engine E1, and a 100 K reservoir, stacked in a column")),
  opts(r"same as the 1<sup>st</sup> case.", r"always greater than the 1<sup>st</sup> case.",
       r"always less than the 1<sup>st</sup> case.", r"may increase or decrease with respect to the 1<sup>st</sup> case."),
  ["C"],
  p(r"I<sup>st</sup> case \(\eta_1 = 1 - \frac{T_2}{T_1} = 1 - \frac{100}{300} = 1 - \frac{1}{3} = \frac{2}{3}\)",
    r"II<sup>nd</sup> case \(\eta_2 = \frac{W_1 + W_2}{Q_1} = \frac{W_1}{Q_1} + \frac{W_2}{Q_1} = \frac{W_1}{Q_1} + \frac{W_2}{(Q_2 + W_1)}\)",
    r"\(= \left(1 - \frac{200}{300}\right) + \frac{Q_2/2}{Q_2 + 2Q_2} = \frac{1}{3} + \frac{1}{4} = \frac{7}{12}\)",
    r"\(\eta_2 < \eta_1\)"),
  note="The working's last step, (Q2/2)/(Q2 + 2Q2), is printed as 1/4 although it evaluates to 1/6; the conclusion that the combination is less efficient than the first case still holds, so the answer is unaffected.")

at(8)

q(9, "Kinetic Theory",
  p("Which statements are correct about degrees of freedom ?",
    r"(A) A molecule with n degrees of freedom has \(n^2\) different ways of storing energy.",
    r"(B) Each degree of freedom is associated with \(\frac{1}{2}RT\) average energy per mole.",
    r"(C) A monatomic gas molecule has 1 rotational degree of freedom where as diatomic molecule has 2 rotational degrees of freedom.",
    r"(D) \(\mathrm{CH_4}\) has a total of 6 degrees of freedom.",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(B) and (C) only", "(B) and (D) only", "(A) and (B) only", "(C) and (D) only"),
  ["B"],
  None)

q(10, "Electric Charges and Fields",
  p(r"A charge of 4 \(\mu\)C is to be divided into two. The distance between the two divided charges is constant. The magnitude of the divided charges so that the force between them is maximum, will be :"),
  opts(r"1 \(\mu\)C and 3 \(\mu\)C", r"2 \(\mu\)C and 2 \(\mu\)C", r"0 and 4 \(\mu\)C", r"1.5 \(\mu\)C and 2.5 \(\mu\)C"),
  ["B"],
  p(r"\(F = \frac{k(x)(4 - x)}{r^2}\)",
    r"\(\frac{dF}{dx} = 0\)",
    r"\(x = 2\)"))

at(9)

q(11, "Current Electricity",
  p(r"(A) The drift velocity of electrons decreases with the increase in the temperature of conductor.",
    r"(B) The drift velocity is inversely proportional to the area of cross-section of given conductor.",
    r"(C) The drift velocity does not depend on the applied potential difference to the conductor.",
    r"(D) The drift velocity of electron is inversely proportional to the length of the conductor.",
    r"(E) The drift velocity increases with the increase in the temperature of conductor.",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(A) and (B) only", "(A) and (D) only", "(B) and (E) only", "(B) and (C) only"),
  ["B"],
  None)

q(12, "Magnetism and Matter",
  p(r"A compass needle of oscillation magnetometer oscillates 20 times per minute at a place P of dip \(30^\circ\). The number of oscillations per minute become 10 at another place Q of \(60^\circ\) dip. The ratio of the total magnetic field at the two places (\(B_Q : B_P\)) is :"),
  opts(r"\(\sqrt{3} : 4\)", r"\(4 : \sqrt{3}\)", r"\(\sqrt{3} : 2\)", r"\(2 : \sqrt{3}\)"),
  ["A"],
  p(r"\(\frac{1}{f} = T = 2\pi\sqrt{\frac{I}{M(B\cos\theta)}}\)",
    r"\(\sqrt{\frac{B_Q\cos 60^\circ}{B_P\cos 30^\circ}} = \frac{f_Q}{f_P} = \frac{10}{20} = \frac{1}{2}\)",
    r"\(\frac{B_Q}{B_P} = \frac{1}{4} \times \sqrt{3} = \frac{\sqrt{3}}{4}\)"))

at(10)

q(13, "Moving Charges and Magnetism",
  p(r"A cyclotron is used to accelerate protons. If the operating magnetic field is 1.0 T and the radius of the cyclotron 'dees' is 60 cm, the kinetic energy of the accelerated protons in MeV will be :",
    r"[use \(m_p = 1.6 \times 10^{-27}\) kg, \(e = 1.6 \times 10^{-19}\) C]"),
  opts("12", "18", "16", "32"),
  ["B"],
  p(r"\(r = \frac{mv}{Bq} = \frac{\sqrt{2mk}}{Bq}\)",
    r"\(\Rightarrow K = \frac{B^2q^2r^2}{2m}\)",
    r"\(= \frac{(1.6 \times 10^{-19})^2 \times 1^2 \times \left(\frac{60}{100}\right)^2}{2 \times 1.6 \times 10^{-27}}\) J \(= \frac{(1.6 \times 10^{-19})^2 \times 1^2 \times \left(\frac{60}{100}\right)^2}{2 \times 1.6 \times 10^{-27} \times 1.6 \times 10^{-19}}\) eV = 18 MeV."))

q(14, "Alternating Current",
  p(r"A series LCR circuit has L = 0.01 H, R = 10 \(\Omega\) and C = 1 \(\mu\)F and it is connected to ac voltage of amplitude (\(V_m\)) 50 V. At frequency 60% lower than resonant frequency, the amplitude of current will be approximately :"),
  opts("466 mA", "312 mA", "238 mA", "196 mA"),
  ["C"],
  p(r"\(\omega_r = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{0.01 \times 10^{-6}}} = 10^4\)",
    r"\(\omega = 0.4 \times 10^4 = 4000\)",
    r"\(X_L = L\omega = 0.01 \times 4000 = 40\)",
    r"\(X_C = \frac{1}{C\omega} = \frac{1}{10^{-6} \times 4000} = \frac{1000}{4} = 250\)",
    r"\(Z = \sqrt{(X_L - X_C)^2 + R^2} = \sqrt{(250 - 40)^2 + 10^2}\)",
    r"\(I_{max} = \frac{V_{max}}{Z} = \frac{50}{210}\) A",
    r"\(= \frac{50}{210} \times 1000\) mA \(= \frac{5000}{21} = 238\) mA"))

at(11)

q(15, "Electromagnetic Waves",
  p("Identify the correct statements from the following descriptions of various properties of electromagnetic waves.",
    "(A) In a plane electromagnetic wave electric field and magnetic field must be perpendicular to each other and direction of propagation of wave should be along electric field or magnetic field.",
    "(B) The energy in electromagnetic wave is divided equally between electric and magnetic fields.",
    "(C) Both electric field and magnetic field are parallel to each other and perpendicular to the direction of propagation of wave.",
    "(D) The electric field, magnetic field and direction of propagation of wave must be perpendicular to each other.",
    "(E) The ratio of amplitude of magnetic field to the amplitude of electric field is equal to speed of light.",
    "Choose the <b>most appropriate</b> answer from the options given below :"),
  opts("(D) only", "(B) and (D) only", "(B), (C) and (E) only", "(A), (B) and (E) only"),
  ["B"],
  None)

q(16, "Wave Optics",
  p(r"Two coherent sources of light interfere. The intensity ratio of two sources is 1 : 4. For this interference pattern if the value of \(\frac{I_{max} + I_{min}}{I_{max} - I_{min}}\) is equal to \(\frac{2\alpha + 1}{\beta + 3}\), then \(\frac{\alpha}{\beta}\) will be :"),
  opts("1.5", "2", "0.5", "1"),
  ["B"],
  p(r"\(I_{max} = (\sqrt{I_1} + \sqrt{I_2})^2 = (1 + 2)^2 = 9\)",
    r"\(I_{min} = (\sqrt{I_1} - \sqrt{I_2})^2 = (1 - 2)^2 = 1\)",
    r"\(\frac{10}{8} = \frac{2\alpha + 1}{\beta + 3}\)",
    r"\(5\beta + 15 = 8\alpha + 4\)",
    r"\(\frac{2(2) + 1}{1 + 3} = \frac{2\alpha + 1}{\beta + 3}\)",
    r"\(\alpha = 2\)",
    r"\(\beta = 1\)",
    r"\(\frac{\alpha}{\beta} = 2\)."))

at(12)

q(17, "Dual Nature of Radiation and Matter",
  p("With reference to the observations in photo-electric effect, identify the correct statements from below :",
    "(A) The square of maximum velocity of photoelectrons varies linearly with frequency of incident light.",
    "(B) The value of saturation current increases on moving the source of light away from the metal surface.",
    "(C) The maximum kinetic energy of photo-electrons decreases on decreasing the power of LED (light emitting diode) source of light.",
    "(D) The immediate emission of photo-electrons out of metal surface can not be explained by particle nature of light/electromagnetic waves.",
    "(E) Existence of threshold wavelength can not be explained by wave nature of light/electromagnetic waves.",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(A) and (B) only", "(A) and (E) only", "(C) and (E) only", "(D) and (E) only"),
  ["B"],
  None)

at(13)

q(18, "Nuclei",
  p(r"The activity of a radioactive material is \(6.4 \times 10^{-4}\) curie. Its half life is 5 days. The activity will become \(5 \times 10^{-6}\) curie after :"),
  opts("7 days", "15 days", "25 days", "35 days"),
  ["D"],
  p(r"\(A = \frac{A_0}{2^n}\)",
    r"\(2^n = \frac{A_0}{A} = \frac{6.4 \times 10^{-4}}{5 \times 10^{-6}} = 128 = 2^7\)",
    r"\(n = 7\)",
    "7 half lifes",
    r"\(7 \times 5 = 35\) days"))

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For a constant collector-emitter voltage of 8 V, the collector current of a transistor reached to the value of 6 mA from 4 mA, whereas base current changed from 20 \(\mu\)A to 25 \(\mu\)A value. If transistor is in active state, small signal current gain (current amplification factor) will be :"),
  opts("240", "400", "0.0025", "200"),
  ["B"],
  p(r"\(\beta = \frac{\Delta I_c}{\Delta I_B} = \frac{2\ \mathrm{mA}}{5\ \mu\mathrm{A}} = 400\)"))

at(14)

q(20, "Electromagnetic Waves",
  p(r"A square wave of the modulating signal is shown in the figure. The carrier wave is given by \(C(t) = 5\sin(8\pi t)\) Volt. The modulation index is :",
    img(20, 14, (225, 175, 590, 345), "graph of the modulating signal m(t) in volts against t: a square wave alternating between +1 V and -1 V, changing sign every 0.5 s, starting at +1 V for t from 0 to 0.5 s")),
  opts("0.2", "0.1", "0.3", "0.4"),
  ["A"],
  p(r"\(A_c = 5\)",
    r"\(A_m = 1\)",
    r"\(\mu = \frac{A_m}{A_C} = \frac{1}{5} = 0.2\)"))

q(21, "Mechanical Properties of Solids",
  p(r"In an experiment to determine the Young's modulus, steel wires of five different lengths (1, 2, 3, 4, and 5 m) but of same cross section (2 mm<sup>2</sup>) were taken and curves between extenstion and load were obtained. The slope (extension/load) of the curves were plotted with the wire length and the following graph is obtained. If the Young's modulus of given steel wires is \(x \times 10^{11}\ \mathrm{Nm^{-2}}\), then the value of \(x\) is ________.",
    img(21, 14, (225, 875, 560, 1180), r"graph of extension/load (in units of 10^-5 N^-1 m^2, labelled x 10^-5 Nm^-2) against wire length (m): a straight line through the origin passing through (1, 0.25), (2, 0.5), (3, 0.75), (4, 1.0) and (5, 1.25)")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{\Delta L}{F} = (m)L\)",
    r"slope \(m = \frac{\Delta L/L}{F} = \frac{1}{Y} \times \frac{1}{A}\)",
    r"\(Y = \frac{1}{0.25 \times 10^{-5} \times 2 \times 10^{-6}} = 2 \times 10^{11}\)"))

at(15)

q(22, "Current Electricity",
  p(r"In the given figure of meter bridge experiment, the balancing length AC corresponding to null deflection of the galvanometer is 40 cm. The balancing length, if the radius of the wire AB is doubled, will be ________ cm.",
    img(22, 15, (225, 415, 620, 640), "a meter bridge: a 5 V cell across the wire AB, with resistances R1 and R2 in the upper gap and a galvanometer G connected from their junction to the jockey point C on the wire")),
  [],
  {"value": 40, "tolerance": 0},
  p("Balancing length does not depend on cross sectional area"))

q(23, "Ray Optics and Optical Instruments",
  p(r"A thin prism of angle \(6^\circ\) and refractive index for yellow light (\(n_Y\)) 1.5 is combined with another prism of angle \(5^\circ\) and \(n_Y = 1.55\). The combination produces no dispersion. The net average deviation (\(\delta\)) produced by the combination is \(\left(\frac{1}{x}\right)^\circ\). The value of \(x\) is ________.",
    img(23, 15, (220, 955, 560, 1235), "two thin prisms placed side by side with opposite orientation: P1 with apex angle A1 = 6 degrees at the top and P2 with apex angle A2 = 5 degrees at the bottom; a ray enters P1 from the left and leaves P2 deviated by an angle delta from its original direction (dotted line)")),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\delta_{net} = \delta_1 - \delta_2\)",
    r"\(\delta_{net} = (1.5 - 1)6^\circ - (1.55 - 1)5^\circ\)",
    r"\(= 3^\circ - (0.55)5^\circ\)",
    r"\(= 3^\circ - 2.75^\circ\)",
    r"\(= 0.25^\circ\)",
    r"\(\frac{1}{x} = \frac{1}{0.25} = 4\)",
    "Ans. 4"))

at(16)

q(24, "Electromagnetic Induction",
  p(r"A conducting circular loop is placed in X - Y plane in presence of magnetic field \(\vec{B} = \left(3t^3\hat{j} + 3t^2\hat{k}\right)\) in SI unit. If the radius of the loop is 1 m, the induced emf in the loop, at time, t = 2 s is \(n\pi\) V. The value of n is ________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\varepsilon = A\frac{dB_z}{dt} = \pi(1)^2(6t) = 12\pi\)"))

q(25, "Current Electricity",
  p(r"As show in the figure, in steady state, the charge stored in the capacitor is ________ \(\times 10^{-6}\) C.",
    img(25, 16, (215, 720, 455, 955), "a circuit with a cell E = 10 V and internal resistance r = 10 ohm in the top branch, a resistor R = 100 ohm in the middle branch, and a capacitor C = 1.1 microfarad in series with R' = 200 ohm in the bottom branch, all in parallel")),
  [],
  {"value": 10, "tolerance": 0},
  p(img(25, 16, (205, 1055, 385, 1190), "the circuit redrawn: cell E in series with r in the top branch, capacitor C in series with r1 in the middle branch, and resistance r2 in the bottom branch, all in parallel"),
    "at steady state",
    img(25, 17, (205, 105, 425, 240), "the steady-state circuit between points A and B: cell E with r in the top branch, the capacitor branch with r1 shown as an open gap (no current), and r2 in the bottom branch"),
    r"current in the circuit \(I = \frac{E}{r + r_2}\)",
    r"Potential difference across AB \(= Ir_2 = \frac{Er_2}{r + r_2}\)",
    r"Charge on capacitor \(= Q = C(\Delta V)_{AB}\)",
    r"\(Q = \frac{CEr_2}{r + r_2} = 10\ \mu\)C"))

at(17)

q(26, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with width 4 cm, length 8 cm and separation between the plates of 4 mm is connected to a battery of 20 V. A dielectric slab of dielectric constant 5 having length 1 cm, width 4 cm and thickness 4 mm is inserted between the plates of parallel plate capacitor. The electrostatic energy of this system will be ________ \(\epsilon_0\) J.",
    r"(Where \(\epsilon_0\) is the permittivity of free space)"),
  [],
  {"value": 240, "tolerance": 0},
  p(r"\(U = \frac{1}{2}C_{eq}V^2 = \frac{1}{2}\left(\frac{K\varepsilon_0A_1}{d} + \frac{\varepsilon_0A_2}{d}\right)V^2\)",
    r"\(= \frac{1}{2}\frac{\varepsilon_0}{d}(KA_1 + A_2)V^2\)",
    r"\(= \frac{1}{2} \times \frac{\varepsilon_0}{4 \times 10^{-3}}\left(5 \times \frac{1 \times 4}{100 \times 100} + \frac{7 \times 4}{100 \times 100}\right)(20)^2\)",
    r"\(= \frac{1}{2} \times \frac{\varepsilon_0}{4 \times 10^{-3}}\frac{48}{100 \times 100} \times 20 \times 20 = 240\varepsilon_0\)"))

q(27, "Waves",
  p(r"A wire of length 30 cm, stretched between rigid supports, has it's \(n^{th}\) and \((n+1)^{th}\) harmonics at 400 Hz and 450 Hz, respectively. If tension in the string is 2700 N, it's linear mass density is ________ kg/m."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(f = \frac{1}{2L}\sqrt{\frac{T}{\mu}} = 450 - 400\)",
    r"\(50 = \frac{1}{2 \times 30 \times 10^{-2}}\sqrt{\frac{2700}{\mu}} \Rightarrow \mu = 3\)"))

at(18)

q(28, "Mechanical Properties of Fluids",
  p(r"A spherical soap bubble of radius 3 cm is formed inside another spherical soap bubble of radius 6 cm. If the internal pressure of the smaller bubble of radius 3 cm in the above system is equal to the internal pressure of the another single soap bubble of radius r cm. The value of r is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\Delta P = P_1 + P_2\)",
    r"\(\frac{4T}{R} = \frac{4T}{r_1} + \frac{4T}{r_2}\)",
    r"\(1/R = 1/r_1 + 1/r_2\)",
    r"\(= 1/3 + 1/6\)",
    r"\(= \frac{2 + 1}{6} = 1/2\)",
    r"\(R = 2\)"))

q(29, "System of Particles and Rotational Motion",
  p(r"A solid cylinder length is suspended symmetrically through two massless strings, as shown in the figure. The distance from the initial rest position, the cylinder should by unbinding the strings to achieve a speed of 4 \(\mathrm{ms^{-1}}\), is ________ cm. (take \(g = 10\ \mathrm{ms^{-2}}\))",
    img(29, 18, (205, 665, 525, 865), "a horizontal solid cylinder hung from the ceiling by two vertical strings wound around it, each string exerting tension T upward")),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\(mgh = \frac{1}{2}mv^2\left[1 + \frac{k^2}{R^2}\right]\)",
    r"\(h = \frac{v^2}{2g}\left(1 + \frac{1}{2}\right)\)",
    r"\(= \frac{(4)^2}{2 \times 10} \times \frac{3}{2} = \frac{48}{40}\)",
    r"\(= 1.2\) m \(= 120\) cm"))

at(19)

q(30, "Laws of Motion",
  p(r"Two inclined planes are placed as shown in figure. A block is projected from the point A of inclined plane AB along its surface with a velocity just sufficient to carry it to the top Point B at a height 10 m. After reaching the Point B the block slides down on inclined plane BC. Time it takes to reach to the point C from point A is \(t(\sqrt{2} + 1)\) s. The value of t is ________.",
    r"(use \(g = 10\ \mathrm{m/s^2}\))",
    img(30, 19, (225, 300, 570, 465), "two inclined planes sharing the top point B at height 10 m above the base: plane AB rising from A at 45 degrees, with a block at A projected up the slope, and plane BC descending to C at 30 degrees")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"In upward motion",
    r"\(\frac{1}{2}g\sin 45^\circ t^2 = 10\sqrt{2}\)",
    r"\(\frac{1}{2}\frac{10}{\sqrt{2}}t^2 = 10\sqrt{2}\)",
    r"\(t^2 = 4\)",
    r"\(t = 2\)",
    "In downward motion",
    r"\(\frac{1}{2}g\sin 30^\circ t^2 = \frac{10}{1/2} = 20\)",
    r"\(\frac{1}{2} \times \frac{10}{2}t^2 = 20\)",
    r"\(t = 2\sqrt{2}\)",
    r"total time \(= 2(1 + \sqrt{2})\)"))

paper.save()
