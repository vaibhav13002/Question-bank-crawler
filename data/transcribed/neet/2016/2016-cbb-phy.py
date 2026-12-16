"""NEET (UG) 2016 Phase 2 (24 Jul 2016), code BB, Physics (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cbb-phy")
q, img, at = paper.q, paper.img, paper.at

at(71)

q(136, "Ray Optics and Optical Instruments",
  p("A person can see clearly object only when they lie between 50 cm and 400 cm from his eyes. In order to increase the maximum distance of distinct vision to infinity, the type and power of the correcting lens, the person has to use, will be :"),
  opts("convex, +0.15 diopter", "convex, +2.25 diopter", "concave, −0.25 diopter", "concave, −0.2 diopter"),
  ["C"],
  p(r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{-4\,\mathrm{m}} - \frac{1}{\infty} = \frac{1}{f}\)",
    r"\(\Rightarrow f = -4\) m \(\Rightarrow\) power \(= \frac{1}{f} = \frac{1}{-4} = -0.25\) D"),
  note="Source prints 'conves' in all four options; read as convex for (1), (2) and concave for (3), (4), as in the Hindi text.")

q(137, "Wave Optics",
  p(r"A linear aperture whose width is 0.02 cm is placed immediately in front of a lens of focal length 60 cm. The aperture is illuminated normally by a parallel beam of wavelength \(5 \times 10^{-5}\) cm. The distance of the first dark band of the diffraction pattern from the centre of the screen is :"),
  opts("0.15 cm", "0.10 cm", "0.25 cm", "0.20 cm"),
  ["A"],
  p(r"Position of I<sup>st</sup> minima",
    r"\(y = \frac{\lambda D}{a} = \frac{(5 \times 10^{-5})(0.6)}{0.02 \times 10^{-2}}\)",
    "y = 0.15 cm"))

q(138, "Dual Nature of Radiation and Matter",
  p(r"Electrons of mass m with de-Broglie wavelength \(\lambda\) fall on the target in an X-ray tube. The cutoff wavelength (\(\lambda_0\)) of the emitted X-ray is :"),
  opts(r"\(\lambda_0 = \lambda\)", r"\(\lambda_0 = \frac{2mc\lambda^2}{h}\)", r"\(\lambda_0 = \frac{2h}{mc}\)", r"\(\lambda_0 = \frac{2m^2c^2\lambda^3}{h^2}\)"),
  ["B"],
  p(r"K.E. of electrons \(= \frac{P^2}{2m} = \frac{\left(\frac{h}{\lambda}\right)^2}{2m} = \frac{h^2}{2m\lambda^2}\)",
    "So maximum energy of photon will also be this much.",
    r"\(\frac{hc}{\lambda_0} = \frac{h^2}{2m\lambda^2} \Rightarrow \lambda_0 = \frac{2mc\lambda^2}{h}\)"))

at(72)

q(139, "Dual Nature of Radiation and Matter",
  p("Photons with energy 5 eV are incident on a cathode C in a photoelectric cell. The maximum energy of emitted photoelectrons is 2 eV. When photons of energy 6eV are incident on C, no photoelectrons will reach the anode A, if the stopping potential of A relative to C is :"),
  opts("−3 V", "+3 V", "+4 V", "−1 V"),
  ["A"],
  p(r"\(k_{max} = h\nu - \phi\)",
    r"\(2\,\mathrm{eV} = 5\,\mathrm{eV} - \phi \Rightarrow \phi = 3\,\mathrm{eV}\)",
    r"So \(V_{st}\) = 3 volt",
    r"\(V_{cathode} - V_{anode}\) = 3 volt",
    r"\(V_{anode} - V_{cathode}\) = – 3 volt".replace(r"–", "–")))

q(140, "Atoms",
  p(r"If an electron in a hydrogen atom jumps from the 3rd orbit to the 2nd orbit, it emits a photon of wavelength \(\lambda\). When it jumps from the 4th orbit to the 3rd orbit, the corresponding wavelength of the photon will be :"),
  opts(r"\(\frac{20}{13}\lambda\)", r"\(\frac{16}{25}\lambda\)", r"\(\frac{9}{16}\lambda\)", r"\(\frac{20}{7}\lambda\)"),
  ["D"],
  p(r"\(\frac{1}{\lambda} = Re\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\)",
    r"\(\frac{1}{\lambda'} = Re\left(\frac{1}{3^2} - \frac{1}{4^2}\right)\)",
    r"dividing \(\lambda' = \frac{20}{7}\lambda\)"))

at(73)

q(141, "Nuclei",
  p("The half-life of a radioactive substance is 30 minutes. The time (in minutes) taken between 40% decay and 85% decay of the same radioactive substance is :"),
  opts("60", "15", "30", "45"),
  ["A"],
  p(r"\(N_1 = 0.6\,N_0\)", r"\(N_2 = 0.15\,N_0\)",
    r"\(\frac{N_2}{N_1} = \left(\frac{1}{2}\right)^2\) so two half life period has passed",
    r"so time taken = \(2t_{1/2} = 2 \times 30 = 60\) minutes"))

q(142, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For CE transistor amplifier, the audio signal voltage across the collector resistance of 2 k\(\Omega\) is 4V. If the current amplification factor of the transistor is 100 and the base resistance is 1 k\(\Omega\), then the input signal voltage is :"),
  opts("15 mV", "10 mV", "20 mV", "30 mV"),
  ["C"],
  p(r"\(A_V = \beta\frac{R_{out}}{R_{in}}\)",
    r"\(A_V = 100 \times \frac{2\,\mathrm{k}\Omega}{1\,\mathrm{k}\Omega} \Rightarrow A_V = 200\)",
    r"\(A_V = \frac{(V_{out})_{AC}}{(V_{in})_{AC}} = 200 \Rightarrow (V_{in})_{AC} = \frac{4}{200} = 20\) mV"),
  note="Source solution ends '= 200 mV' for 4/200 V; corrected to 20 mV (0.02 V), which matches option 3 and the key.")

q(143, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The given circuit has two ideal diodes connected as shown in the figure below. The current flowing through the resistance \(R_1\) will be :",
    img(143, 73, (395, 1090, 810, 1265), "a 10 V battery in series with R1 = 2 ohm; two parallel branches, D1 with R2 = 3 ohm and D2 with R3 = 2 ohm, with D1 and D2 connected in opposite directions")),
  opts("3.13 A", "2.5 A", "10.0 A", "1.43 A"),
  ["B"],
  p(r"The diode \(D_1\) will be in reverse bias, so it will block the current and diode \(D_2\) will be in forward bias, so it will pass the current",
    r"\(i = \frac{10}{2+2} = 2.5\) A"))

at(74)

q(144, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("What is the output Y in the following circuit, when all the three inputs A, B, C are first 0 and then 1 ?",
    img(144, 74, (350, 395, 860, 480), "inputs A, B and C feed gate P; the output of P and input C feed gate Q, whose output is Y")),
  opts("1, 1", "0, 1", "0, 0", "1, 0"),
  ["D"],
  p(img(144, 74, (170, 545, 830, 660), "the circuit redrawn with the gate outputs worked out for inputs 0, 0, 0 (output 1) and 1, 1, 1 (output 0)")))

q(145, "Units and Measurement",
  p("Planck's constant (h), speed of light in vacuum (c) and Newton's gravitational constant (G) are three fundamental constants. Which of the following combinations of these has dimension of length?"),
  opts(r"\(\sqrt{\frac{Gc}{h^{3/2}}}\)", r"\(\sqrt{\frac{hG}{c^{3/2}}}\)", r"\(\sqrt{\frac{hG}{c^{5/2}}}\)", r"\(\sqrt{\frac{hc}{G}}\)"),
  ["B"],
  p(r"\(L = (h)^a (c)^b (G)^c\)",
    r"\(m^0L^1T^0 = (m^1L^2T^{-1})^a (L^1T^{-1})^b (m^{-1}L^3T^{-2})^c\)",
    r"\(a - c = 0,\quad 2a + b + 3c = 1,\quad -a - b - 2c = 0\)",
    r"solving \(b = -3/2,\ a = 1/2,\ c = 1/2\)",
    r"\(L = \sqrt{\frac{hG}{c^{3/2}}}\)"))

at(75)

q(146, "Motion in a Straight Line",
  p(r"Two cars P and Q start from a point at the same time in a straight line and their positions are represented by \(x_p(t) = at + bt^2\) and \(x_Q(t) = ft - t^2\). At what time do the cars have the same velocity"),
  opts(r"\(\frac{f-a}{2(1+b)}\)", r"\(\frac{a-f}{1+b}\)", r"\(\frac{a+f}{2(b-1)}\)", r"\(\frac{a+f}{2(1+b)}\)"),
  ["A"],
  p(r"\(V_P = V_Q\)", r"\(a + 2bt = f - 2t \Rightarrow t = \frac{f-a}{2(b+1)}\)"))

q(147, "Motion in a Plane",
  p(r"In the given figure, \(a = 15\ \mathrm{m/s^2}\) represents the total acceleration of a particle moving in the clockwise direction in a circle of radius R = 2.5 m at a given instant of time. The speed of the particle is",
    img(147, 75, (510, 598, 670, 743), "a particle on a circle of radius R about centre O moving clockwise, with the total acceleration a drawn at 30 degrees to the radius")),
  opts("6.2 m/s", "4.5 m/s", "5.0 m/s", "5.7 m/s"),
  ["D"],
  p(img(147, 75, (170, 1010, 300, 1142), "the total acceleration of 15 m/s2 at 30 degrees to the radius at a point on the circle"),
    r"\(a_c = \frac{V^2}{r}\)",
    r"\(15\cos 30^\circ = \frac{V^2}{2.5}\)",
    r"\(V^2 = 32.73\)",
    "V = 5.7 m/sec"))

at(76)

q(148, "Laws of Motion",
  p("A rigid ball of mass m strikes a rigid wall at 60° and gets reflected without loss of speed as shown in the figure below. The value of impulse imparted by the wall in the ball will be",
    img(148, 76, (545, 180, 665, 395), "a ball of mass m with speed V striking a vertical wall with its path at 60 degrees to the horizontal dashed line, and rebounding at 60 degrees with the same speed V")),
  opts(r"\(\frac{mV}{3}\)", "mV", "2mV", r"\(\frac{mV}{2}\)"),
  ["B"],
  p(r"\(J = 2mV\cos 60^\circ = mV\)"))

q(149, "Work, Energy and Power",
  p(r"A bullet of mass 10 g moving horizontally with a velocity of 400 ms<sup>−1</sup> strikes a wooden block of mass 2 kg which is suspended by a light inextensible string of length 5 m. As a result the centre of gravity of the block is found to rise a vertical distance of 10 cm. The speed of the bullet after it emerges out horizontally from the block will be".replace(r"−1", "−1")),
  opts("160 ms<sup>−1</sup>", "100 ms<sup>−1</sup>", "80 ms<sup>−1</sup>", "120 ms<sup>−1</sup>"),
  ["D"],
  p("During the collision, apply momentum conservation",
    r"\((0.01)(400) + 0 = (2)V + (0.01)V'\)",
    r"where \(V = \sqrt{2gh}\)",
    r"\(V = \sqrt{2 \times 10 \times 0.1}\)",
    r"\(V = \sqrt{2}\)",
    "solving V' = 120 m/sec."))

at(77)

q(150, "Work, Energy and Power",
  p("Two identical balls A and B having velocities of 0.5 m/s and −0.3 m/s respectively collide elastically in one dimension. The velocities of B and A after the collision respectively will be"),
  opts("0.3 m/s and 0.5 m/s", "− 0.5 m/s and 0.3 m/s", "0.5 m/s and − 0.3 m/s", "− 0.3 m/s and 0.5 m/s"),
  ["C"],
  p("Mass of balls are same and the collision is perfectly elastic, so their velocity will be interchanged.",
    r"So, \(V_A = -0.3\) m/s, \(V_B = 0.5\) m/s"))

q(151, "Work, Energy and Power",
  p(r"A particle moves from a point \((-2\hat{i} + 5\hat{j})\) to \((4\hat{j} + 3\hat{k})\) when a force of \((4\hat{i} + 3\hat{j})\) N is applied. How much work has been done by the force?"),
  opts("2J", "8 J", "11 J", "5 J"),
  ["D"],
  p(r"\(\vec{S} = \vec{r}_f - \vec{r}_i = (4\hat{j} + 3\hat{k}) - (-2\hat{i} + 5\hat{j})\)",
    r"\(= 2\hat{i} - \hat{j} + 3\hat{k}\)",
    r"\(\vec{F} = 4\hat{i} + 3\hat{j}\)",
    r"\(\omega = \vec{F}\cdot\vec{S} = (4\hat{i} + 3\hat{j})\cdot(2\hat{i} - \hat{j} + 3\hat{k})\)",
    "= 8 – 3 = 5J"))

at(78)

q(152, "System of Particles and Rotational Motion",
  p(r"Two rotating bodies A and B of masses m and 2m with moments of inertia \(I_A\) and \(I_B\) (\(I_B > I_A\)) have equal kinetic energy of rotation. If \(L_A\) and \(L_B\) be their angular momenta respectively, then"),
  opts(r"\(L_A > L_B\)", r"\(L_A = \frac{L_B}{2}\)", r"\(L_A = 2L_B\)", r"\(L_B > L_A\)"),
  ["D"],
  p(r"\(KE_A = KE_B\)",
    r"\(\frac{1}{2}I_A\omega_A^2 = \frac{1}{2}I_B\omega_B^2\)  \(\Rightarrow\)  since \(I_B > I_A\) so \(\omega_B < \omega_A\)",
    r"\(\frac{1}{2}L_A\omega_A = \frac{1}{2}L_B\omega_B\)  \(\Rightarrow\)  \(L_B > L_A\)"))

q(153, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass m and radius R is rotating about its diameter. A solid cylinder of the same mass and same radius is also rotating about its geometrical axis with an angular speed twice that of the sphere. The ratio of their kinetic energies of rotation (\(E_{sphere}\) / \(E_{cylinder}\)) will be :"),
  opts("3 : 1", "2 : 3", "1 : 5", "1 : 4"),
  ["C"],
  p(r"KE of sphere \(= \frac{1}{2}\left(\frac{2}{5}mR^2\right)\omega^2 = \frac{1}{5}mR^2\omega^2\)",
    r"KE of cylinder \(= \frac{1}{2}\left(\frac{mR^2}{2}\right)(2\omega)^2 = mR^2\omega^2\)",
    r"So \(\frac{KE_{sphere}}{KE_{cylinder}} = \frac{1}{5}\)"))

q(154, "System of Particles and Rotational Motion",
  p(r"A light rod of length \(\ell\) has two masses \(m_1\) and \(m_2\) attached to its two ends. The moment of inertia of the system about an axis perpendicular to the rod and passing through the centre of mass is :"),
  opts(r"\(\sqrt{m_1 m_2}\,\ell^2\)", r"\(\frac{m_1 m_2}{m_1 + m_2}\ell^2\)", r"\(\frac{m_1 m_2}{m_1 + m_2}\ell^2\)", r"\((m_1 + m_2)\ell^2\)"),
  ["B"],
  p(img(154, 79, (170, 140, 430, 345), "a rod of length l with masses m1 and m2 at its ends and the axis through the centre of mass at distances r1 and r2 from them"),
    r"\(I = m_1 r_1^2 + m_2 r_2^2\)",
    r"\(= m_1\left(\frac{m_2}{m_1 + m_2}\ell\right)^2 + m_2\left(\frac{m_1}{m_1 + m_2}\ell\right)^2\)",
    r"\(= \frac{m_1 m_2 (m_1 + m_2)\ell^2}{(m_1 + m_2)^2}\)",
    r"\(= \frac{m_1 m_2 \ell^2}{(m_1 + m_2)}\)"),
  alt=[["C"]],
  note="Options 2 and 3 are printed identically in the source; both equal the correct value. Resonance's key gives (2); (3) is accepted as an alternative.")

at(79)

q(155, "Gravitation",
  p(r"Starting from the centre of the earth having radius r, the variation of g (acceleration due to gravity) is shown by"),
  [{"label": "A", "body": img(155, 79, (235, 865, 430, 1030), "g against r: constant up to R, then decreasing as a curve beyond R")},
   {"label": "B", "body": img(155, 79, (740, 865, 935, 1030), "g against r: rising linearly to a peak at R, then falling linearly")},
   {"label": "C", "body": img(155, 79, (235, 1045, 430, 1210), "g against r: rising linearly from zero to a peak at R, then decreasing as a curve beyond R")},
   {"label": "D", "body": img(155, 79, (740, 1045, 935, 1210), "g against r: rising as a curve to a peak at R, then decreasing as a curve beyond R")}],
  ["C"],
  p(img(155, 80, (170, 145, 310, 275), "graph of g against r rising linearly to a maximum at the earth's radius R (dashed vertical line) and falling off beyond it"),
    r"\(g_{in} = g_o\frac{r}{R}\)",
    r"\(g_{out} = g_o\left(\frac{R^2}{r^2}\right)\)",
    r"\(g_o\) is 'g' at surface"))

at(80)

q(156, "Gravitation",
  p(r"A satellite of mass m is orbiting the earth (of radius R) at a height h from its surface. The total energy of the satellite in terms of \(g_0\), the value of acceleration due to gravity at the earth's surface, is"),
  opts(r"\(-\frac{2mg_0R^2}{R+h}\)", r"\(\frac{mg_0R^2}{2(R+h)}\)", r"\(-\frac{mg_0R^2}{2(R+h)}\)", r"\(\frac{Rmg_0R^2}{R+h}\)"),
  ["C"],
  p(r"\(TE = -\frac{GMm}{2(R+h)} = -\frac{GMm}{2(R+h)}\cdot\frac{R^2}{R^2} = -\frac{g_0 mR^2}{2(R+h)}\)"))

q(157, "Mechanical Properties of Fluids",
  p(r"A rectangular film of liquid is extended from (4 cm \(\times\) 2cm) to (5 cm \(\times\) 4 cm). If the work done is \(3 \times 10^{-4}\) J, the value of the surface tension of the liquid is"),
  opts(r"8.0 Nm<sup>−1</sup>".replace(r"−1", "−1"), "0.250 N m<sup>−1</sup>", "0.125 Nm<sup>−1</sup>", "0.2 Nm<sup>−1</sup>"),
  ["C"],
  p(r"Increase in surface area = (20 cm<sup>2</sup> – 8 cm<sup>2</sup>) \(\times\) 2".replace(r"–", "–"),
    r"= 12 \(\times\) 2 cm<sup>2</sup>",
    "= 24 cm<sup>2</sup> (film has two surfaces)",
    r"So work done = \(T\cdot\Delta S = T \times 24 \times 10^{-4} = 3 \times 10^{-4}\)",
    r"so \(T = \frac{3}{24}\) N/m \(= \frac{1}{8}\) Nm<sup>−1</sup> = 0.125 N/m".replace(r"−1", "−1")))

at(81)

q(158, "Mechanical Properties of Fluids",
  p(r"Three liquids of densities \(\rho_1, \rho_2\) and \(\rho_3\) (with \(\rho_1 > \rho_2 > \rho_3\)), having the same value of surface tension T, rise to the same height in three identical capillaries. The angles of contact \(\theta_1, \theta_2\) and \(\theta_3\) obey"),
  opts(r"\(\pi > \theta_1 > \theta_2 > \theta_3 < \frac{\pi}{2}\)", r"\(\frac{\pi}{2} > \theta_1 > \theta_2 > \theta_3 \geq 0\)", r"\(0 \leq \theta_1 < \theta_2 < \theta_3 < \frac{\pi}{2}\)", r"\(\frac{\pi}{2} < \theta_1 > \theta_2 > \theta_3 < \pi\)"),
  ["C"],
  p(r"\(h = \frac{2T\cos\theta}{\rho g r}\)",
    r"\(\frac{\cos\theta_1}{\rho_1} = \frac{\cos\theta_2}{\rho_2} = \frac{\cos\theta_3}{\rho_3}\)",
    r"\(\cos\theta_1 > \cos\theta_2 > \cos\theta_3\) as \(\rho_1 > \rho_2 > \rho_3\)",
    r"\(0 \leq \theta_1 < \theta_2 < \theta_3 < \pi/2\)"))

q(159, "Thermal Properties of Matter",
  p("Two identical bodies are made of a material for which the heat capacity increases with temperature. One of these is at 100ºC, while the other one is at 0ºC. If the two bodies are brought into contact, then assuming no heat loss, the final common temperature is"),
  opts("0º C", "50º C", "more then 50º C", "less than 50º C but greater than 0º C"),
  ["C"],
  p(r"Body at 100°C temperature has greater heat capacity than body at 0°C so final temperature will be closer to 100°C. So \(T_c > 50^\circ\mathrm{C}\)".replace(r"°", "°")),
  note="Option 3 printed 'more then 50 C'; read as 'more than'.")

at(82)

q(160, "Thermal Properties of Matter",
  p("A body cools from a temperature 3T to 2T in 10 minutes. The room temperature is T. Assume that Newton's law of cooling is applicable. The temperature of the body at the end of next 10 minutes will be"),
  opts("T", r"\(\frac{7}{4}T\)", r"\(\frac{3}{2}T\)", r"\(\frac{4}{3}T\)"),
  ["C"],
  p(r"\(\Delta T = \Delta T_0 e^{-\lambda t}\)",
    r"\(T = 2Te^{-\lambda(10\ \mathrm{min})}\)",
    r"\(\Delta T' = 2Te^{-\lambda(20\ \mathrm{min})} = 2T\left(\frac{1}{2}\right)^2 = \frac{T}{2}\)",
    r"So \(T_f = T + \frac{T}{2} = \frac{3T}{2}\)"))

q(161, "Thermodynamics",
  p(r"One mole of an ideal monatomic gas undergoes a process described by the equation \(PV^3\) = constant. The heat capacity of the gas during this process is :"),
  opts("R", r"\(\frac{3}{2}R\)", r"\(\frac{5}{2}R\)", "2R"),
  ["A"],
  p(r"\(PV^3\) = constant",
    r"for a polytropic process, \(PV^\alpha\) = constant",
    r"\(C = C_v + \frac{R}{1-\alpha} = \frac{3}{2}R + \frac{R}{1-3} = \frac{3R}{2} - \frac{R}{2} = R\)"))

q(162, "Thermodynamics",
  p(r"The temperature inside a refrigerator is \(t_2\) ºC and the room temperature is \(t_1\) ºC. The amount of heat delivered to the room for each joule of electrical energy consumed ideally will be".replace(r"º", "º")),
  opts(r"\(\frac{t_1 + t_2}{t_1 + 273}\)", r"\(\frac{t_1}{t_1 - t_2}\)", r"\(\frac{t_1 + 273}{t_1 - t_2}\)", r"\(\frac{t_2 + 273}{t_1 - t_2}\)"),
  ["C"],
  p(r"\(\frac{Q_{more}}{W} = \frac{Q_{more}}{Q_{more} - Q_{less}} = \frac{T_{more}}{T_{more} - T_{less}} = \frac{t_1 + 273}{(t_1 + 273) - (t_2 + 273)} = \frac{t_1 + 273}{t_1 - t_2}\)"))

at(83)

q(163, "Kinetic Theory",
  p("A given sample of an ideal gas occupies a volume V at a pressure P and absolute temperature T. The mass of each molecule of the gas is m. Which of the following gives the density of the gas ?"),
  opts("mkT", "P / (kT)", "Pm / (kT)", "P / (kTV)"),
  ["C"],
  p(r"\(n = \frac{PV}{RT} = \frac{mass}{Molar\ mass} = \frac{PV}{RT}\)",
    r"density \(= \frac{mass}{volume} = \frac{(Molar\ mass)P}{RT} = \frac{(m N_A)P}{RT} = \frac{mP}{kT}\)"))

q(164, "Oscillations",
  p("A body of mass m is attached to the lower end of a spring whose upper end is fixed. The spring has negligible mass. When the mass m is slightly pulled down and released, it oscillates with a time period of 3 s. When the mass m is increased by 1 kg, the time period of oscillations becomes 5 s. The value of m in kg is :"),
  opts(r"\(\frac{9}{16}\)", r"\(\frac{3}{4}\)", r"\(\frac{4}{3}\)", r"\(\frac{16}{9}\)"),
  ["A"],
  p(r"\(T = 2\pi\sqrt{\frac{m}{k}} = 3\) sec",
    r"\(T' = 2\pi\sqrt{\frac{m+1}{k}} = 5\) sec",
    r"dividing & squaring \(\left(\frac{m}{m+1}\right) = \left(\frac{3}{5}\right)^2 = \frac{9}{25}\)",
    r"25m = 9m + 9, so \(m = \frac{9}{16}\) kg"))

at(84)

q(165, "Waves",
  p("The second overtone of an open organ pipe has the same frequency as the first overtone of a closed pipe L meter long. The length of the open pipe will be"),
  opts("4L", "L", "2L", r"\(\frac{L}{2}\)"),
  ["C"],
  p(img(165, 84, (170, 335, 640, 535), "an open pipe in its fundamental, first overtone and second overtone modes, with the second overtone showing three loops"),
    r"\(\frac{3\lambda}{2} = \ell_0 \Rightarrow \lambda = \frac{3\ell_0}{3}\)".replace(r"\frac{3\ell_0}{3}", r"\frac{2\ell_0}{3}"),
    r"\(f = \frac{3V}{2\ell_0}\)",
    img(165, 84, (170, 715, 380, 882), "a closed pipe in its fundamental and first overtone modes"),
    r"\(\frac{3\lambda}{4} = L_c \Rightarrow \lambda = \frac{4L_c}{3}\)",
    r"\(f = \frac{3V}{4L_c} = \frac{3V}{4L} = \frac{3V}{2\ell_0}\)",
    r"\(\ell_0 = 2L\)"),
  note="Source solution prints lambda = 3 l0/3 (a slip); written here as 2 l0/3, which follows from 3 lambda/2 = l0.")

q(166, "Waves",
  p(r"Three sound waves of equal amplitudes have frequencies (n −1), n, (n + 1). They superimpose to give beats. The number of beats produced per second will be".replace(r"−1", "−1")),
  opts("2", "1", "4", "3"),
  ["B"],
  p("no. of beats = 1", "(HCF of beat frequencies )"))

at(85)

q(167, "Electric Charges and Fields",
  p(r"An electric dipole is placed at an angle of 30º with an electric field intensity \(2 \times 10^5\) N/C. It experiences a torque equal to 4 N m. The charge on the dipole, if the dipole length is 2cm, is".replace(r"º", "º")),
  opts(r"7 \(\mu\)C", "8 mC", "2 mC", "5 mC"),
  ["C"],
  p(r"\(\tau = PE\sin\theta\)",
    r"\(4 = P \times 2 \times 10^5 \times \frac{1}{2}\)",
    r"\(\Rightarrow P = 4 \times 10^{-5}\) cm \(= q \times 2 \times 10^{-2}\)",
    r"So \(q = \frac{4 \times 10^{-5}}{2 \times 10^{-2}} = 2 \times 10^{-3}\) coulomb"))

q(168, "Electrostatic Potential and Capacitance",
  p(r"A parallel- plate capacitor of area A, plate separation d and capacitance C is filled with four dielectric materials having dielectric constant \(k_1, k_2, k_3\) and \(k_4\) as shown in the figure below. If a single dielectric material is to be used to have the same capacitance C in this capacitor, then its dielectric constant k is given by",
    img(168, 85, (485, 1025, 715, 1150), "a parallel-plate capacitor of area A and separation d: the upper half (thickness d/2) split into three equal areas A/3 filled with k1, k2 and k3, the lower half filled with k4 across the whole area")),
  opts(r"\(\frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2} + \frac{1}{k_3} + \frac{3}{2k_4}\)",
       r"\(k = k_1 + k_2 + k_3 + 3k_4\)",
       r"\(k = \frac{2}{3}(k_1 + k_2 + k_3) + 2k_4\)",
       r"\(\frac{2}{k} = \frac{3}{k_1 + k_2 + k_3} + \frac{1}{k_4}\)"),
  ["D"],
  None,
  note="Resonance's key gives (4) 'or bonus'; the official final key treated it as a bonus. Checked: the upper layer (k1, k2, k3 in parallel, thickness d/2) is in series with the k4 layer (thickness d/2), which gives 2/k = 3/(k1+k2+k3) + 1/k4, option (4). Resonance's main working treats the figure as a 2 x 3 grid and its alternative working has a slip, so the source solution is dropped.")

at(87)

q(169, "Current Electricity",
  p(r"The potential difference (\(V_A - V_B\)) between the points A and B in the given figure is :",
    img(169, 87, (360, 225, 830, 290), "points A and B joined through a 2 ohm resistor, a cell with its positive plate on the left and a 1 ohm resistor, with a current I = 2 A flowing from A to B")),
  opts("+ 9 V", "− 3V", "+ 3 V", "+ 6 V"),
  ["A"],
  p(img(169, 87, (170, 365, 760, 455), "the circuit with potentials marked: 9 V at A, 5 V after the 2 ohm resistor, 2 V after the 3 V cell, and V_B after the 1 ohm resistor"),
    r"\(V_A - V_B\) = 9 volt"))

q(170, "Current Electricity",
  p(r"A filament bulb (500 W, 100 V) is to be used in a 230 V main suply. When a resistance R is connected in series, it works perfectly and the bulb consumes 500 W. The value of R is :"),
  opts(r"13 \(\Omega\)", r"230 \(\Omega\)", r"46 \(\Omega\)", r"26 \(\Omega\)"),
  ["D"],
  p(img(170, 87, (170, 745, 510, 940), "a series circuit of the 500 W bulb and the resistor R across a 230 V source, with 100 V across the bulb and 130 V across R"),
    r"\(i = \frac{500}{100} = 5\) A  so  \(130 = 5R\)",
    r"\(R = 26\ \Omega\)"))

q(171, "Moving Charges and Magnetism",
  p("A long wire carrying a steady current is bent into a circular loop of one turn. The magnetic field at the centre of the loop is B. It is then bent into a circular coil of n turns. The magnetic field at the centre of this coil of n turns will be :"),
  opts(r"\(2n^2\) B", "nB", r"\(n^2\)B", "2nB"),
  ["C"],
  p(img(171, 88, (170, 135, 310, 262), "a circular loop of one turn, of radius R, carrying current i"),
    r"\(B = \frac{\mu_0 i}{2R} = \frac{\mu_0 i(2\pi)}{2(\ell)} = \frac{\mu_0 \pi i}{2\ell}\)",
    img(171, 88, (170, 320, 290, 425), "a circular coil of n turns, each of radius r, carrying current i"),
    r"\(B' = \frac{\mu_0 n i}{2r} = \frac{\mu_0 n i}{2\left(\frac{\ell}{2n\pi}\right)} = \frac{n^2\mu_0\pi i}{2\ell} = n^2 B\)"))

at(88)

q(172, "Magnetism and Matter",
  p("A bar magnet is hung by a thin cotton thread in a uniform horizontal magnetic field and is in equilibrium state. The energy required to rotate it by 60º is W. Now the torque required to keep the magnet in this new position is :"),
  opts(r"\(\frac{2W}{\sqrt{3}}\)", r"\(\frac{W}{\sqrt{3}}\)", r"\(\sqrt{3}\) W", r"\(\frac{\sqrt{3}}{2}\) W"),
  ["C"],
  p(r"\(W_{ext} = U_f - U_i\)",
    r"\(= -MB\cos 60^\circ - (-MB)\)",
    r"\(= MB(1 - \cos 60^\circ) = MB/2 = W\)",
    r"\(\tau = MB\sin 60^\circ = MB\frac{\sqrt{3}}{2} = \sqrt{3}W\)"))

q(173, "Moving Charges and Magnetism",
  p(r"An electron is moving in a circular path under the influence of a transverse magnetic field of \(3.57 \times 10^{-2}\) T. If the value of e/m is \(1.76 \times 10^{11}\) C/kg, the frequency of revolution of the electron is :"),
  opts("6.82 MHz", "1 GHz", "100 MHz", "62.8 MHz"),
  ["B"],
  p(r"\(R = \frac{mV}{qB}\)",
    r"\(\omega = \frac{V}{R} = \frac{qB}{m}\)",
    r"\(f = \frac{\omega}{2\pi} = \frac{1}{2\pi}\cdot\frac{qB}{m} = \frac{1.76 \times 10^{11} \times 3.57 \times 10^{-2}}{(2 \times 3.14)} = 10^9\) Hz"))

at(89)

q(174, "Alternating Current",
  p("Which of the following combinations should be selected for better tuning of an L-C-R circuit used for communication?"),
  opts(r"R = 25 \(\Omega\), L = 1.5 H, C = 45 \(\mu\)F", r"R = 20 \(\Omega\), L = 1.5 H, C = 35 \(\mu\)F",
       r"R = 25 \(\Omega\), L = 2.5 H, C = 45 \(\mu\)F", r"R = 15 \(\Omega\), L = 3.5 H, C = 30 \(\mu\)F"),
  ["D"],
  p("Option with highest quality factor sould be chosen as most appropriate answer.".replace("sould", "should"),
    r"\(Q = \frac{1}{R}\sqrt{\frac{L}{C}}\)"))

q(175, "Electromagnetic Induction",
  p(r"A uniform magnetic field is restricted within a region of radius r. The magnetic field changes with time at a rate \(\frac{d\vec{B}}{dt}\). Loop 1 of radius R > r encloses the region r and loop 2 of radius R is outside the region of magnetic field as shown in the figure below. Then the e.m.f. generated is :",
    img(175, 89, (310, 725, 950, 962), "loop 1 of radius R enclosing a shaded circular region of magnetic field of radius r, and loop 2 of radius R lying outside the field region")),
  opts(r"\(-\frac{d\vec{B}}{dt}\pi r^2\) in loop 1 and zero in loop 2", "zero in loop 1 and zero in loop 2",
       r"\(-\frac{d\vec{B}}{dt}\pi r^2\) in loop 1 and \(-\frac{d\vec{B}}{dt}\pi r^2\) in loop 2",
       r"\(-\frac{d\vec{B}}{dt}\pi R^2\) in loop 1 and zero in loop 2"),
  ["A"],
  p(r"\(e = -\frac{d\phi}{dt} = -\frac{d}{dt}\{\pi r^2 B\} = -\pi r^2\frac{dB}{dt}\) in loop 1 & zero in loop 2."))

at(90)

q(176, "Alternating Current",
  p("The potential differences across the resistance, capacitance and inductance are 80 V, 40 V and 100 V respectively in an L-C-R circuit. The power factor of this circuit is"),
  opts("1.0", "0.4", "0.5", "0.8"),
  ["D"],
  p(r"Power factor \(= \frac{R}{z} = \frac{iR}{iz} = \frac{80}{\sqrt{(80)^2 + (60)^2}} = \frac{80}{100} = 0.8\)"))

q(177, "Alternating Current",
  p(r"A 100 \(\Omega\) resistance and a capacitor of 100 \(\Omega\) reactance are connected in series across a 220 V source. When the capacitor is 50% charged, the peak value of the displacement current is"),
  opts(r"\(11\sqrt{2}\) A", "2.2 A", "11 A", "4.4 A"),
  ["B"],
  p(r"\(z = \sqrt{R^2 + X_c^2} = \sqrt{(100)^2 + (100)^2} = 100\sqrt{2}\)",
    r"\(i_{max} = \frac{v_{max}}{z} = \frac{220\sqrt{2}}{100\sqrt{2}} = 2.2\)"))

q(178, "Ray Optics and Optical Instruments",
  p(r"Two identical glass (\(\mu_g\) = 3/2) equiconvex lenses of focal length f each are kept in contact. The space between that two lenses in filled with water (\(\mu_w\) = 4/3). The focal length of the combination is"),
  opts(r"\(\frac{3f}{4}\)", r"\(\frac{f}{3}\)", "f", r"\(\frac{4f}{3}\)"),
  ["A"],
  p(img(178, 90, (170, 870, 350, 1086), "two identical equiconvex glass lenses of refractive index 3/2 in contact, with the water-filled space between them, each surface of radius R"),
    r"\(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\frac{2}{R} = \frac{1}{R}\)",
    r"\(\frac{1}{f'} = \left(\frac{4}{3} - 1\right)\left\{-\frac{2}{R}\right\} = -\frac{2}{3R}\)",
    r"So \(\frac{1}{f_{eq}} = \frac{1}{f} - \frac{2}{3f} + \frac{1}{f} = \frac{3 - 2 + 3}{3f} = \frac{4}{3f}\)",
    r"\(f_{eq} = \frac{3f}{4}\)"))

at(91)

q(179, "Ray Optics and Optical Instruments",
  p("An air bubble in a glass slab with refractive index 1.5 (near normal incidence) is 5 cm deep when viewed from one surface and 3 cm deep when viewed from the opposite face. The thickness (in cm) of the slab is"),
  opts("16", "8", "10", "12"),
  ["D"],
  p(img(179, 91, (170, 380, 365, 642), "a glass slab of thickness l with an air bubble at distance x from one face"),
    r"\(\frac{x}{\mu} + \frac{(\ell - x)}{\mu} = 3 + 5\)",
    r"\(\frac{\ell}{\mu} = 8\)",
    r"\(\ell = 8 \times \frac{3}{2} = 12\) cm"))

q(180, "Wave Optics",
  p(r"The interference pattern is obtained with two coherent light sources of intensity ratio n. In the interference pattern, the ratio \(\frac{I_{max} - I_{min}}{I_{max} + I_{min}}\) will be"),
  opts(r"\(\frac{2\sqrt{n}}{(n+1)^2}\)", r"\(\frac{\sqrt{n}}{n+1}\)", r"\(\frac{2\sqrt{n}}{n+1}\)", r"\(\frac{\sqrt{n}}{(n+1)^2}\)"),
  ["C"],
  p(r"\(I_{max} = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = \left(\sqrt{nI_1} + \sqrt{I}\right)^2 = \left(\sqrt{n} + 1\right)^2 I\)".replace(r"nI_1", "nI"),
    r"\(I_{min} = \left(\sqrt{n} - 1\right)^2 I\)",
    r"\(\frac{I_{max} - I_{min}}{I_{max} + I_{min}} = \frac{n + 1 + 2\sqrt{n} - n - 1 + 2\sqrt{n}}{(n + 1 + 2\sqrt{n}) + (n + 1 - 2\sqrt{n})} = \frac{4\sqrt{n}}{2(n + 1)} \Rightarrow \frac{2\sqrt{n}}{n + 1}\)"))

paper.save()
