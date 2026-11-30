"""10 Apr 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Kinetic Theory",
  p(r"A \(25 \times 10^{-3}\ \text{m}^3\) volume cylinder is filled with 1 mol of \(\mathrm{O_2}\) gas at room temperature (300 K). The molecular diameter of \(\mathrm{O_2}\), and its root mean square speed, are found to be 0.3 nm and 200 m/s, respectively. What is the average collision rate (per second) for an \(\mathrm{O_2}\) molecule ?"),
  opts(r"\(\sim 10^{12}\)", r"\(\sim 10^{10}\)", r"\(\sim 10^{13}\)", r"\(\sim 10^{11}\)"),
  ["B"],
  p(r"collision frequency \(= \frac{v_{av}}{\lambda}\)",
    r"\(v_{av} = \sqrt{\frac{8}{3\pi}}\, v_{rms}\)",
    r"\(v_{av} = \sqrt{\frac{8}{3\pi}} \times 200\)",
    r"\(\lambda = \frac{RT}{\sqrt{2}\pi d^2 NP}\) \(\because P = \frac{RT}{V}\)",
    r"\(\lambda = \frac{V}{\sqrt{2}\pi d^2 N_A} = \frac{25 \times 10^{-3}}{1.4 \times \pi \times 9 \times 10^{-20} \times 6 \times 10^{23}} \approx 1 \times 10^{-7}\) m",
    r"put values frequency \(\simeq 0.2 \times 10^{10}\)/sec",
    r"Answer by NTA is given as \(10^{12}\) per sec.",
    r"The rate is about \(2 \times 10^{9}\) per second, so of the options it is \(\sim 10^{10}\)."),
  key="Verified on review (NTA answer as quoted by Career Point: option 1)",
  note="n = N_A/V = 2.4 × 10^25 m^-3, mean free path 1/(√2 π d^2 n) ≈ 1.0 × 10^-7 m and mean speed ≈ 184 m/s, so the collision rate is about 2 × 10^9 per second, nearest option 2 (~10^10); NTA's 10^12 (option 1) is far off. The working's mean-free-path line, which dropped N_A, is corrected.")

q(2, "System of Particles and Rotational Motion",
  p(r"A thin disc of mass M and radius R has mass per unit area \(\sigma(r) = kr^2\) where r is the distance from its centre. Its moment of inertia about an axis going through its centre of mass and perpendicular to its plane is :"),
  opts(r"\(\frac{2MR^2}{3}\)", r"\(\frac{MR^2}{6}\)", r"\(\frac{MR^2}{3}\)", r"\(\frac{MR^2}{2}\)"),
  ["A"],
  p(img(2, 1, (180, 1160, 360, 1340), "a disc with centre O; a thin ring of radius r and width dr is shaded"),
    r"assume a ring of radius r and with dr",
    r"\(dI = (dm)r^2\)",
    r"\(I = \int_0^R dm\, r^2 = \int_0^R \sigma(2\pi r)dr\, r^2\)",
    r"\(= 2\pi k \int_0^R r^5 dr\)",
    r"\(= 2\pi k \left(\frac{R^6}{6}\right) = \frac{\pi k R^6}{3}\)",
    r"mass of disc \(M = k\int_0^R 2\pi r^3\, dr\)",
    r"\(M = k2\pi\left(\frac{R^4}{4}\right)\)",
    r"\(k = \frac{4M}{2\pi R^4}\) put the value",
    r"\(I = \frac{\pi}{3}\left(\frac{4M}{2\pi R^4}\right)R^6\)",
    r"\(= \frac{2MR^2}{3}\)"))

at(2)

q(3, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer allows a full scale current of \(10^{-4}\) A. A series resistance of 2 M\(\Omega\) is required to convert the above galvanometer into a voltmeter of range 0-5 V. Therefore the value of shunt resistance required to convert the above galvanometer into an ammeter of range 0-10 mA is :"),
  opts(r"\(10\ \Omega\)", r"\(500\ \Omega\)", r"\(100\ \Omega\)", r"\(200\ \Omega\)"),
  ["A"],
  p(r"\(i_g = 0.1\) mA, \(V = 5\) V, \(R = 2 \times 10^6\)",
    r"\(V = i_g(G + R)\)",
    r"\(5 = 0.1 \times 10^{-3}(G + R)\)",
    r"\(G + R = 5 \times 10^4\)",
    r"\(G = 5 \times 10^4 - 2 \times 10^6\)",
    "= Negative",
    "Not possible"),
  status="DROPPED", key="Career Point: question dropped by NTA",
  note="The source marks this question as dropped by NTA (the data give a negative galvanometer resistance). It has no valid answer; option A is a placeholder.")

q(4, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"An npn transistor operates as a common emitter amplifier, with a power gain of 60 dB. The input circuit resistance is \(100\ \Omega\) and the output load resistance is \(10\ \text{k}\Omega\). The common emitter current gain \(\beta\) is ."),
  opts(r"\(10^2\)", r"\(10^4\)", "60", r"\(6 \times 10^2\)"),
  ["A"],
  p(r"\(R_i = 100,\ R_o = 10^4\)",
    r"Power gain \(\Rightarrow 60 = 10\log\left(\frac{P_o}{P_i}\right)\)",
    r"\(\frac{P_o}{P_i} = 10^6 = \beta^2\frac{R_o}{R_i}\)",
    r"\(\beta^2 = 10^6 \times \frac{R_i}{R_o}\)",
    r"\(= 10^6 \times \frac{100}{10^4}\)",
    r"\(\beta^2 = 10^4\)",
    r"\(\beta = 100\)"))

at(3)

q(5, "Current Electricity",
  p(r"A current of 5 A passes through a copper conductor (resistivity = \(1.7 \times 10^{-8}\ \Omega\text{m}\)) of radius of cross-section 5 mm. Find the mobility of the charges if their drift velocity is \(1.1 \times 10^{-3}\) m/s."),
  opts(r"\(1.0\ \text{m}^2/\text{Vs}\)", r"\(1.8\ \text{m}^2/\text{Vs}\)", r"\(1.5\ \text{m}^2/\text{Vs}\)", r"\(1.3\ \text{m}^2/\text{Vs}\)"),
  ["A"],
  p(r"\(\rho = \frac{m}{ne^2\tau} = \frac{1}{ne\mu}\)",
    r"\(i = neAv_d\)",
    r"\(n = \frac{i}{eAv_d}\)",
    r"\(\mu = \frac{Av_d}{i\rho} = \frac{1.1 \times 10^{-3} \times \pi \times 25 \times 10^{-6}}{5 \times 1.7 \times 10^{-8}}\)",
    r"\(= \frac{17.27 \times 10^{-1}}{1.7} \approx 1.0\ \text{m}^2/\text{Vs}\)"))

q(6, "Current Electricity",
  p(r"In the given circuit, an ideal voltmeter connected across the \(10\ \Omega\) resistance reads 2V. The internal resistance r, of each cell is :",
    img(6, 3, (460, 790, 770, 1000), "circuit: a parallel combination of 15 ohm and 10 ohm resistors in series with a 2 ohm resistor and two 1.5 V cells in series, each of internal resistance r ohm")),
  opts(r"\(1\ \Omega\)", r"\(0.5\ \Omega\)", r"\(1.5\ \Omega\)", r"\(0\ \Omega\)"),
  ["B"],
  p(img(6, 3, (460, 1065, 770, 1230), "equivalent circuit: 6 ohm and 2 ohm resistors in series with a 3 V cell and a 2r resistance, current i"),
    r"current \(i = \frac{2}{6} = \frac{1}{3}\)",
    r"\(\frac{1}{3}(8 + 2r) = 3\)",
    r"\(2r = 1\)",
    r"\(r = 0.5\ \Omega\)"))

at(4)

q(7, "Current Electricity",
  p("In a meter bridge experiment, the circuit diagram and the corresponding observation table are shown in figure.",
    img(7, 4, (440, 160, 790, 395), "meter bridge: a resistance box R and an unknown resistance X in the two gaps, a galvanometer G connected to the jockey at length l from the left end of the wire, and a cell E with key K"),
    img(7, 4, (183, 410, 520, 578), "observation table with columns Sl. No., R in ohm, and l in cm: (1) 1000, 60; (2) 100, 13; (3) 10, 1.5; (4) 1, 1.0"),
    "Which of the reading is inconsistent ?"),
  opts("3", "4", "2", "1"),
  ["B"],
  p(r"By using \(\frac{X}{R} = \frac{100 - \ell}{\ell}\)",
    r"\(X = R\left(\frac{100 - \ell}{\ell}\right)\)",
    "The value of X for reading 4 is totally different"))

q(8, "Moving Charges and Magnetism",
  p("Two wires A & B are carrying currents \\(I_1\\) & \\(I_2\\) as shown in the figure. The separation between them is d. A third wire C carrying a current I is to be kept parallel to them at a distance x from A such that the net force acting on it is zero. The possible values of x are :",
    img(8, 4, (180, 930, 365, 1110), "two parallel wires A and B a distance d apart, A carrying I1 upward and B carrying I2 downward; a dotted wire C between them at distance x from A carrying current upward")),
  opts(r"\(x = \left(\frac{I_1}{I_1 - I_2}\right)d\) and \(x = \frac{I_2}{(I_1 + I_2)}d\)",
       r"\(x = \pm\frac{I_1 d}{(I_1 - I_2)}\)",
       r"\(x = \left(\frac{I_1}{I_1 + I_2}\right)d\) and \(x = \frac{I_2}{(I_1 - I_2)}d\)",
       r"\(x = \left(\frac{I_2}{I_1 + I_2}\right)d\) and \(x = \left(\frac{I_2}{(I_1 - I_2)}\right)d\)"),
  ["B"],
  p(img(8, 5, (180, 160, 365, 335), "wires A and B a distance d apart with C between them at distance x from A and d minus x from B"),
    r"\(F_{net}\) on C \(= 0\)",
    r"\(\frac{\mu_0 I_1 I}{2\pi x} + \frac{\mu_0 I_2 I}{2\pi(d - x)} = 0\)",
    r"\(\frac{I_1}{x} = \frac{I_2}{x - d}\)",
    r"\(x = \frac{I_1 d}{I_1 - I_2}\)",
    r"Here, \(x > d\), hence the wire C should be placed outside of A and B."))

at(5)

q(9, "Ray Optics and Optical Instruments",
  p(r"One plano-convex and one plano-concave lens of same radius of curvature 'R' but of different materials are joined side by side as shown in the figure. If the refractive index of the material of 1 is \(\mu_1\) and that of 2 is \(\mu_2\), then the focal length of the combination is :",
    img(9, 5, (553, 708, 672, 830), "a plano-convex lens 1 of refractive index mu1 on the left joined to a plano-concave lens 2 of refractive index mu2 on the right, with a common curved surface")),
  opts(r"\(\frac{R}{2 - (\mu_1 - \mu_2)}\)", r"\(\frac{R}{2(\mu_1 - \mu_2)}\)", r"\(\frac{R}{\mu_1 - \mu_2}\)", r"\(\frac{2R}{\mu_1 - \mu_2}\)"),
  ["C"],
  p(r"\(\frac{1}{r_1} = (\mu_1 - 1)\left(\frac{1}{\infty} - \frac{1}{-R}\right) = \frac{\mu_1 - 1}{R}\)",
    r"\(\frac{1}{r_2} = \frac{\mu_2 - 1}{-R}\)",
    r"Therefore \(\frac{1}{r_{eq}} = \frac{\mu_1 - \mu_2}{R}\)"))

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A message signal of frequency 100 MHz and peak voltage 100 V is used to execute amplitude modulation on a carrier wave of frequency 300 GHz and peak voltage 400 V. The modulation index and difference between the two side band frequencies are :"),
  opts(r"0.25 ; \(2 \times 10^8\) Hz", r"4 ; \(1 \times 10^8\) Hz", r"4 ; \(2 \times 10^8\) Hz", r"0.25 ; \(1 \times 10^8\) Hz"),
  ["A"],
  p(r"\(\omega_s = 2\pi f_s,\quad f_s = 100 \times 10^6,\quad E_s = 100\) V",
    r"\(\omega_c = 2\pi f_c,\quad f_c = 300 \times 10^9\) Hz, \(\quad E_c = 400\) V",
    r"modulation index \(m = \frac{E_s}{E_c} = \frac{100}{400} = 0.25\)",
    r"side band \(\Delta f = f_{max} - f_{min}\)",
    r"\(= (f_s + f_c) - (f_c - f_s)\)",
    r"\(= 10^8[(3000 + 1) - (3000 - 1)]\)",
    r"\(= 10^8(2) = 2 \times 10^8\)"))

at(6)

q(11, "Thermodynamics",
  p(r"A cylinder with fixed capacity of 67.2 lit contains helium gas at STP. The amount of heat needed to raise the temperature of the gas by \(20^\circ\)C is : [Given that \(R = 8.31\ \text{J mol}^{-1}\text{K}^{-1}\)]"),
  opts("748 J", "350 J", "374 J", "700 J"),
  ["A"],
  p(r"\(Q = nC_v dT\)",
    "= 748 Joule"))

q(12, "Waves",
  p(r"A stationary source emits sound waves of frequency 500 Hz. Two observers moving along a line passing through the source detect sound to be of frequencies 480 Hz and 530 Hz. Their respective speeds are, in \(\text{ms}^{-1}\), (Given speed of sound = 300 m/s)"),
  opts("12, 16", "12, 18", "16, 14", "8, 18"),
  ["B"],
  p(r"\(n_A = \frac{n}{v}(v - v_A) = \frac{500}{300}[300 - V_A] = 480\)",
    r"\(300 - V_A = \frac{480 \times 3}{5} = 288\)",
    r"\(V_A = 300 - 288 = 12\) m/s",
    r"similarly \(n_B = \frac{n}{v}(v + v_B)\)",
    r"\(V_B = 18\) m/s"))

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below in the left column are different modes of communication using the kinds of waves given in the right column.",
    img(13, 6, (180, 1038, 596, 1190), "two-column table. Left column: A. Optical Fibre communication, B. Radar, C. Sonar, D. Mobile Phones. Right column: P. Ultrasound, Q. Infrared Light, R. Microwaves, S. Radio Waves"),
    "From the options given below, find the most appropriate match between entries in the left and the right column."),
  opts("A-R, B-P, C-S, D-Q", "A-S, B-Q, C-R, D-P", "A-Q, B-S, C-R, D-P", "A-Q, B-S, C-P, D-R"),
  ["D"],
  p("According to frequency",
    r"\(A \to Q;\ B \to S;\ C \to P;\ D \to R\)"))

at(7)

q(14, "Electromagnetic Waves",
  p(r"The electric field of a plane electromagnetic wave is given by",
    r"\(\vec{E} = E_0\hat{i}\cos(kz)\cos(\omega t)\)",
    r"The corresponding magnetic field \(\vec{B}\) is then given by :"),
  opts(r"\(\vec{B} = \frac{E_0}{C}\hat{k}\sin(kz)\cos(\omega t)\)", r"\(\vec{B} = \frac{E_0}{C}\hat{j}\sin(kz)\sin(\omega t)\)",
       r"\(\vec{B} = \frac{E_0}{C}\hat{j}\sin(kz)\cos(\omega t)\)", r"\(\vec{B} = \frac{E_0}{C}\hat{j}\cos(kz)\sin(\omega t)\)"),
  ["B"],
  p(r"\(\vec{E} = E_0\cos kz\cos\omega t\ \hat{i}\)",
    r"vibration of B = perpendicular to \(\vec{E}\) and propagation of electro magnetic wave is in z direction. Hence the direction of vibration of \(\vec{B}\) should be along \(\hat{j}\).",
    r"\(\frac{E_0}{B_0} = C\)",
    r"\(\vec{B} = \frac{E_0}{C}\sin\omega t\sin kz\ \hat{j}\)"))

q(15, "Current Electricity",
  p("In an experiment, the resistance of a material is plotted as a function of temperature (in some range). As shown in the figure, it is a straight line.",
    img(15, 7, (468, 668, 748, 828), "graph of ln R(T) on the vertical axis against 1/T squared on the horizontal axis: a straight line with negative slope"),
    "One may conclude that :"),
  opts(r"\(R(T) = R_0 e^{T^2/T_0^2}\)", r"\(R(T) = \frac{R_0}{T^2}\)", r"\(R(T) = R_0 e^{-T^2/T_0^2}\)", r"\(R(T) = R_0 e^{-T_0^2/T^2}\)"),
  ["D"],
  p(r"\(y = -mx + c\)",
    r"\(\ln(R) = -\frac{m}{T^2} + c\)",
    r"If \(R = R_0 e^{\frac{-T_0^2}{T^2}}\)",
    r"\(\ln R = -\frac{T_0^2}{T^2} + \ln(R_0)\)",
    "satisfies the equation"))

q(16, "Alternating Current",
  p("A transformer consisting of 300 turns in the primary and 150 turns in the secondary gives output power of 2.2 kW. If the current in the secondary coil is 10 A, then the input voltage and current in the primary coil are ;"),
  opts("440 V and 20 A", "440 V and 5 A", "220 V and 20 A", "220 V and 10 A"),
  ["B"],
  p(r"\(n_p = 300,\ n_s = 150\)",
    r"\(\frac{i_s}{i_p} = \frac{n_p}{n_s}\)",
    r"\(\Rightarrow i_p = i_s\frac{n_s}{n_p} = 5\) A",
    r"\(P_s = V_s i_s \Rightarrow V_s = \frac{2.2 \times 10^3}{10} = 220\)",
    r"\(V_P = V_s\frac{n_P}{n_s} = 220 \times \frac{300}{150}\)",
    "= 440 V"))

at(8)

q(17, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric effect experiment the threshold wavelength of light is 380 nm. If the wavelength of incident light is 260 nm, the maximum kinetic energy of emitted electrons will be :",
    r"Given E (in eV) \(= \frac{1237}{\lambda\ (\text{in nm})}\)"),
  opts("3.0 eV", "1.5 eV", "4.5 eV", "15.1 eV"),
  ["B"],
  p(r"\(\phi_0 = \frac{1237}{380},\quad E = \frac{1237}{260}\) of photon",
    r"K.E of electron \(kE = E - \phi_0 = 1.5\) eV"))

q(18, "Mechanical Properties of Fluids",
  p(r"The ratio of surface tensions of mercury and water is given to be 7.5 while the ratio of their densities is 13.6. Their contact angles, with glass, are close to \(135^\circ\) and \(0^\circ\), respectively. It is observed that mercury gets depressed by an amount h in a capillary tube of radius \(r_1\), while water rises by the same amount h in a capillary tube of radius \(r_2\). The ratio, \((r_1/r_2)\), is then close to :"),
  opts("2/3", "4/5", "2/5", "3/5"),
  ["C"],
  p(r"\(h_{Hg} = h_{water}\)",
    r"\(h = \frac{2T\cos\theta}{R\rho g}\)",
    r"\(R \propto \frac{T\cos\theta}{\rho}\)",
    r"\(\frac{R_{Hg}}{R_w} = \frac{2}{5} = 0.4\)"))

q(19, "Moving Charges and Magnetism",
  p("A proton, an electron, and a helium nucleus, have the same energy. They are in circular orbits in a plane due to magnetic field perpendicular to the plane. Let \\(r_p\\), \\(r_e\\) and \\(r_{He}\\) be their respective radii, then,"),
  opts(r"\(r_e \lt r_p \lt r_{He}\)", r"\(r_e \gt r_p = r_{He}\)", r"\(r_e \lt r_p = r_{He}\)", r"\(r_e \gt r_p \gt r_{He}\)"),
  ["C"],
  p(r"\(r = \frac{\sqrt{2mE}}{Bq}\) E = same",
    r"\(r \propto \frac{\sqrt{m}}{q}\)",
    r"proton \(\frac{\sqrt{m_p}}{q_p} = \frac{\sqrt{m_\alpha}}{q_\alpha}\), \(\mathrm{He^{+2}}\)",
    r"\(\therefore r_p = r_{He}\)",
    r"For electron \(\frac{\sqrt{m_e}}{q_e} \lt \frac{\sqrt{m_p}}{q_p}\) proton",
    r"\(\therefore r_e \lt r_p = r_{He}\)"))

at(9)

q(20, "System of Particles and Rotational Motion",
  p("A particle of mass m is moving along a trajectory given by",
    r"\(x = x_0 + a\cos\omega_1 t\)",
    r"\(y = y_0 + b\sin\omega_2 t\)",
    "The torque, acting on the particle about the origin , at t = 0 is :"),
  opts(r"\(-m(x_0 b\omega_2^2 - y_0 a\omega_1^2)\hat{k}\)", "Zero", r"\(+my_0 a\omega_1^2\hat{k}\)", r"\(m(-x_0 b + y_0 a)\omega_1^2\hat{k}\)"),
  ["C"],
  p(r"\(x = x_0 + a\cos\omega_1 t\)",
    r"\(y = y_0 + b\sin\omega_2 t\)",
    r"\(\vec{r} = x\hat{i} + y\hat{j}\)",
    r"acceleration \(\vec{a} = \frac{d^2\vec{r}}{dt^2}\)",
    r"\(\vec{\tau} = \vec{r} \times \vec{F} = (\vec{r} \times \vec{a})m = (my_0 a\omega_1^2)\hat{k}\)"))

q(21, "Gravitation",
  p(r"The value of acceleration due to gravity at Earth's surface is \(9.8\ \text{ms}^{-2}\). The altitude above its surface at which the acceleration due to gravity decreases to \(4.9\ \text{ms}^{-2}\), is close to : (Radius of earth \(= 6.4 \times 10^6\) m)"),
  opts(r"\(6.4 \times 10^6\) m", r"\(2.6 \times 10^6\) m", r"\(1.6 \times 10^6\) m", r"\(9.0 \times 10^6\) m"),
  ["B"],
  p(r"\(g_h = \frac{g}{\left(1 + \frac{h}{R}\right)^2},\quad g_h = \frac{g}{2}\)",
    r"\(\left(1 + \frac{h}{R}\right)^2 = 2\)",
    r"\(1 + \frac{h}{R} = \sqrt{2}\)",
    r"\(h = R(\sqrt{2} - 1)\)",
    r"\(= (1.4 - 1) \times 64 \times 10^5\) m",
    r"\(= 2.6 \times 10^6\) m"))

at(10)

q(22, "Work, Energy and Power",
  p(r"Two particles, of masses M and 2M, moving, as shown, with speeds of 10 m/s and 5 m/s, collide elastically at the origin. After the collision, they move along the indicated directions with speeds \(v_1\) and \(v_2\), respectively. The values of \(v_1\) and \(v_2\) are nearly :",
    img(22, 10, (470, 200, 750, 405), "particle M moving at 10 m/s at 30 degrees below the horizontal toward the origin from the upper left, and particle 2M moving at 5 m/s at 45 degrees above the horizontal toward the origin from the lower left; after collision 2M leaves with speed v1 at 30 degrees above the horizontal to the upper right and M leaves with speed v2 at 45 degrees below the horizontal to the lower right")),
  opts("3.2 m/s and 12.6 m/s", "3.2 m/s and 6.3 m/s", "6.5 m/s and 6.3 m/s", "6.5 m/s and 3.2 m/s"),
  ["C"],
  p("using momentum conservation in x direction",
    r"\(m \times 10\cos 30^\circ + 2m\cos 45^\circ = mv_2\cos 45^\circ + 2mv_1\cos 30^\circ\)",
    "in y direction",
    r"\(2m(5)\sin 45^\circ - m \times 10\sin 30^\circ = 2mv_1\sin 30^\circ - mv_2\sin 45^\circ\)",
    r"solving equation \(v_1 = 6.5\) m/s, \(v_2 = 6.3\) m/s"))

q(23, "Ray Optics and Optical Instruments",
  p(r"A ray of light AO in vacuum is incident on a glass slab at angle \(60^\circ\) and refracted at angle \(30^\circ\) along OB as shown in the figure. The optical path length of light ray from A to B is :",
    img(23, 10, (500, 775, 725, 915), "a ray AO from point A, at height a above the surface, meets the vacuum-glass boundary at O at 60 degrees to the normal and is refracted at 30 degrees to the normal along OB to a point B at depth b below the surface")),
  opts(r"\(2a + 2b\)", r"\(\frac{2\sqrt{3}}{a} + 2b\)", r"\(2a + \frac{2b}{3}\)", r"\(2a + \frac{2b}{\sqrt{3}}\)"),
  ["A"],
  p(img(23, 10, (185, 1040, 410, 1225), "glass slab drawn as a rectangle; ray from A at height a above the surface meets the surface at C at 60 degrees to the normal and travels to B at depth b inside the glass at 30 degrees to the normal"),
    r"\(AC = \frac{a}{\cos 60^\circ},\quad BC = \frac{b}{\cos 30^\circ},\quad \mu = \frac{\sin 60^\circ}{\sin 30^\circ}\)",
    r"path \(= AC + \mu BC\)",
    r"\(= 2a + 2b\)"))

at(11)

q(24, "Electrostatic Potential and Capacitance",
  p("Figure shows charge (q) versus voltage (V) graph for series and parallel combination of two given capacitors. The capacitance are :",
    img(24, 11, (480, 190, 735, 392), "graph of charge q in microcoulombs against voltage V in volts: two dashed straight lines A and B through the origin; at V = 10 V line A reaches q = 500 and line B reaches q = 80")),
  opts(r"\(50\ \mu\text{F}\) and \(30\ \mu\text{F}\)", r"\(40\ \mu\text{F}\) and \(10\ \mu\text{F}\)", r"\(20\ \mu\text{F}\) and \(30\ \mu\text{F}\)", r"\(60\ \mu\text{F}\) and \(40\ \mu\text{F}\)"),
  ["B"],
  p(r"In series \(\frac{C_1 C_2}{C_1 + C_2} = \frac{q}{V} = \frac{80}{10} = 8 \times 10^{-6}\)",
    r"In parallel \(C_1 + C_2 = \frac{q}{V} = \frac{500}{10} = 50 \times 10^{-6}\)",
    r"\(C_1 C_2 = 400 \times 10^{-6}\)",
    r"\(C_1 + C_2 = 50 \times 10^{-6}\)",
    r"\(C_1 = 10\ \mu\text{F},\ C_2 = 40\ \mu\text{F}\)"))

q(25, "Laws of Motion",
  p(r"A ball is thrown upward with an initial velocity \(V_0\) from the surface of the earth. The motion of the ball is affected by a drag force equal to \(m\gamma v^2\) (where m is mass of the ball, v is its instantaneous velocity and \(\gamma\) is a constant). Time taken by the ball to rise to its zenith is :"),
  opts(r"\(\frac{1}{\sqrt{\gamma g}}\tan^{-1}\left(\sqrt{\frac{\gamma}{g}}V_0\right)\)",
       r"\(\frac{1}{\sqrt{2\gamma g}}\tan^{-1}\left(\sqrt{\frac{2\gamma}{g}}V_0\right)\)",
       r"\(\frac{1}{\sqrt{\gamma g}}\sin^{-1}\left(\sqrt{\frac{\gamma}{g}}V_0\right)\)",
       r"\(\frac{1}{\sqrt{\gamma g}}\ln\left(1 + \sqrt{\frac{\gamma}{g}}V_0\right)\)"),
  ["A"],
  p(r"\(a = -(g + \rho v^2) = \frac{dv}{dt}\)",
    r"\(\int_{V_0}^{V}\frac{dv}{g + \rho v^2} = -\int_0^t dt\)",
    "By integrating",
    r"\(t = \frac{1}{\sqrt{g\gamma}}\tan^{-1}\left[\sqrt{\frac{\gamma}{g}}V_0\right]\)"))

at(12)

q(26, "Electrostatic Potential and Capacitance",
  p(r"A uniformly charged ring of radius 3a and total charge q is placed in xy-plane centred at origin. A point charge q is moving towards the ring along the z-axis and has speed v at z = 4a. The minimum value of v such that it crosses the origin is :"),
  opts(r"\(\sqrt{\frac{2}{m}\left(\frac{1}{5}\frac{q^2}{4\pi\varepsilon_0 a}\right)}\)", r"\(\sqrt{\frac{2}{m}\left(\frac{2}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}\)",
       r"\(\sqrt{\frac{2}{m}\left(\frac{1}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}\)", r"\(\sqrt{\frac{2}{m}\left(\frac{4}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}\)"),
  ["B"],
  p(img(26, 12, (470, 320, 745, 500), "a ring of radius 3a carrying positive charge q centred at the origin in a plane perpendicular to the axis, and a point charge q at distance 4a from the centre moving towards it with speed v"),
    r"\(\Delta\frac{1}{2}mv^2 = \Delta PE\)",
    r"\(= \frac{2kq^2}{15a}\)",
    r"\(v = \sqrt{\frac{4}{15m}\frac{kq^2}{a}}\)"))

q(27, "System of Particles and Rotational Motion",
  p(r"Two coaxial discs, having moments of inertia \(I_1\) and \(\frac{I_1}{2}\), are rotating with respective angular velocities \(\omega_1\) and \(\frac{\omega_1}{2}\), about their common axis. They are brought in contact with each other and thereafter they rotate with a common angular velocity. If \(E_f\) and \(E_i\) are the final and initial total energies, then \((E_f - E_i)\) is :"),
  opts(r"\(\frac{I_1\omega_1^2}{6}\)", r"\(\frac{3}{8}I_1\omega_1^2\)", r"\(-\frac{I_1\omega_1^2}{12}\)", r"\(-\frac{I_1\omega_1^2}{24}\)"),
  ["D"],
  p("conservation of angular momentum",
    r"\(L_i = L_F\)",
    r"and kinetic energy \(= \frac{1}{2}I\omega^2\)",
    r"put the value \(KE = -\frac{I_1\omega_1^2}{24}\)"))

q(28, "Thermodynamics",
  p(r"n moles of an ideal gas with constant volume heat capacity \(C_V\) undergo an isobaric expansion by certain volume. The ratio of the work done in the process, to the heat supplied is :"),
  opts(r"\(\frac{nR}{C_V + nR}\)", r"\(\frac{nR}{C_V - nR}\)", r"\(\frac{4nR}{C_V + nR}\)", r"\(\frac{4nR}{C_V - nR}\)"),
  ["A"],
  p(r"In isobaric process \(w = nRdT\)",
    r"\(w = Q - \Delta U\)",
    r"\(Q = nC_p dT\)",
    r"\(\frac{w}{Q} = \frac{nRdT}{nC_p dT} = \frac{R}{C_p} = \frac{R}{C_V + R}\)",
    r"\(= \frac{nR}{nC_V + nR}\)",
    r"\(= \frac{nR}{C_V + nR}\)"))

at(13)

q(29, "Nuclei",
  p(r"Two radioactive materials A and B have decay constants \(10\lambda\) and \(\lambda\), respectively. If initially they have the same number of nuclei, then the ratio of the number of nuclei of A to that of B will be 1/e after a time"),
  opts(r"\(\frac{1}{10\lambda}\)", r"\(\frac{11}{10\lambda}\)", r"\(\frac{1}{9\lambda}\)", r"\(\frac{1}{11\lambda}\)"),
  ["C"],
  p(r"\(\lambda_1 = 10\lambda,\quad \lambda_2 = \lambda\)",
    r"\(\frac{N_1}{N_2} = \frac{e^{-10\lambda t}}{e^{-\lambda t}} = e^{-9\lambda t} = e^{-1}\)",
    r"\(t = \frac{1}{9\lambda}\)"))

q(30, "Oscillations",
  p(r"The displacement of a damped harmonic oscillator is given by",
    r"\(x(t) = e^{-0.1t}\cos(10\pi t + \varphi)\). Here t is in seconds.",
    "The time taken for its amplitude of vibration to drop to half of its initial value is close to :"),
  opts("4 s", "13 s", "7 s", "27 s"),
  ["C"],
  p(r"\(\frac{A_0}{2} = A_0 e^{-0.1t}\)",
    r"\(t = 10\ln(2)\)",
    "= 7 sec"))

paper.save()
