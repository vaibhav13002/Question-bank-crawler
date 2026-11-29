"""29 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Straight Line",
  p(r"Two balls A and B are placed at the top of 180 m tall tower. Ball A is released from the top at t = 0 s. Ball B is thrown vertically down with an initial velocity 'u' at t = 2 s. After a certain time, both balls meet 100 m above the ground. Find the value of 'u' in ms<sup>&minus;1</sup>. [use g = 10 ms<sup>&minus;2</sup>] :"),
  opts("10", "15", "20", "30"),
  ["D"],
  p(r"For ball A, \(s = ut + \frac{1}{2}at^2\)",
    r"\(80 = 0 + \frac{1}{2}(10)t^2 \Rightarrow t = 4\) sec.",
    r"For ball B, \(S = ut + \frac{1}{2}at^2\)",
    r"\(80 = u(2) + \frac{1}{2}(10)(2)^2 \Rightarrow u = 30\) m/sec"))

q(2, "System of Particles and Rotational Motion",
  p(r"A body of mass M at rest explodes into three pieces, in the ratio of masses 1 : 1 : 2. Two smaller pieces fly off perpendicular to each other with velocities of 30 ms<sup>&minus;1</sup> and 40 ms<sup>&minus;1</sup> respectively. The velocity of the third piece will be :"),
  opts(r"15 ms<sup>&minus;1</sup>", r"25 ms<sup>&minus;1</sup>", r"35 ms<sup>&minus;1</sup>", r"50 ms<sup>&minus;1</sup>"),
  ["B"],
  p(img(2, 2, (190, 1105, 570, 1320), "a body of mass 4M at rest breaks into three pieces: M moving up at 30 m/s, M moving right at 40 m/s, and 2M moving down and to the left with velocity V"),
    r"\((M \times 30)^2 + (M \times 40)^2 = (2M \times V)^2\)",
    r"\(M \times 50 = 2M \times V\)",
    r"\(V = 25\) m/s"))

at(3)

q(3, "Nuclei",
  p(r"The activity of a radioactive material is \(2.56 \times 10^{-3}\) Ci. If the half life of the material is 5 days, after how many days the activity will become \(2 \times 10^{-5}\) Ci ?"),
  opts("30 days", "35 days", "40 days", "25 days"),
  ["B"],
  p(r"\(R = R_0 e^{-\lambda t} = \frac{R_0}{2^{t/t_{1/2}}}\)",
    r"\(2 \times 10^{-5} = \frac{2.56 \times 10^{-3}}{2^{t/t_{1/2}}}\)",
    r"\(\frac{t}{t_{1/2}} = 7\); \(t = 7 \times 5 = 35\) days"))

q(4, "System of Particles and Rotational Motion",
  p(r"A spherical shell of 1 kg mass and radius R is rolling with angular speed \(\omega\) on horizontal plane (as shown in figure). The magnitude of angular momentum of the shell about the origin O is \(\frac{a}{3}\) R<sup>2</sup>\(\omega\). The value of a will be :",
    img(4, 3, (170, 895, 470, 1075), "x-y axes with origin O; a spherical shell of radius R rolling on the x-axis, resting on it, with angular velocity ω shown clockwise")),
  opts("2", "3", "5", "4"),
  ["C"],
  p(r"\(L = mvR + I_{cm}\omega\)",
    r"\(= mR^2\omega + \frac{2}{3}mR^2\omega\)",
    r"\(L = \frac{5}{3}mR^2\omega\)"))

at(4)

q(5, "Thermodynamics",
  p(r"A cylinder of fixed capacity of 44.8 litres contains helium gas at standard temperature and pressure. The amount of heat needed to raise the temperature of gas in the cylinder by 20.0&deg;C will be :",
    r"(Given gas constant R = 8.3 JK<sup>&minus;1</sup>-mol<sup>&minus;1</sup>)"),
  opts("249 J", "415 J", "498 J", "830 J"),
  ["C"],
  p(r"At STP, \(n = \frac{44.8}{22.4} = 2\) moles",
    r"\(Q = nC_v\Delta T = (2)\left(\frac{3}{2}R\right)(20) = 3 \times 8.3 \times 20 = 498\) J"))

q(6, "Mechanical Properties of Solids",
  p(r"A wire of length L is hanging from a fixed support. The length changes to \(L_1\) and \(L_2\) when masses 1 kg and 2 kg are suspended respectively from its free end. Then the value of L is equal to :"),
  opts(r"\(\sqrt{L_1 L_2}\)", r"\(\frac{L_1 + L_2}{2}\)", r"\(2L_1 - L_2\)", r"\(3L_1 - 2L_2\)"),
  ["C"],
  p(r"\(1 = k(L_1 - L)\)",
    r"\(2 = k(L_2 - L)\)",
    r"\(2 = \frac{L_2 - L}{L_1 - L}\)",
    r"\(2L_1 - 2L = L_2 - L\)",
    r"\(L = 2L_1 - L_2\)"))

at(5)

q(7, "Dual Nature of Radiation and Matter",
  p(r"Given below are two statements : one is labelled as <b>Assertion A</b> and the other is labelled as <b>Reason R</b>.",
    r"<b>Assertion A</b> : The photoelectric effect does not takes place, if the energy of the incident radiation is less than the work function of a metal.",
    r"<b>Reason R</b> : Kinetic energy of the photoelectrons is zero, if the energy of the incident radiation is equal to the work function of a metal.",
    r"In the light of the above statements, choose the <b>most appropriate</b> answer from the options given below."),
  opts(r"Both <b>A</b> and <b>R</b> are correct and <b>R</b> is the correct explanation of <b>A</b>",
       r"Both <b>A</b> and <b>R</b> are correct but <b>R</b> is <b>not</b> the correct explanation of <b>A</b>",
       r"<b>A</b> is correct but <b>R</b> is not correct",
       r"<b>A</b> is not correct but <b>R</b> is correct"),
  ["B"],
  p(r"If \(h\nu \lt \Psi\), then the electron will not be able to cross the barrier of work function"))

q(8, "Work, Energy and Power",
  p(r"A particle of mass 500 gm is moving in a straight line with velocity \(v = b\,x^{5/2}\). The work done by the net force during its displacement from x = 0 to x = 4 m is : (Take b = 0.25 m<sup>&minus;3/2</sup> s<sup>&minus;1</sup>)."),
  opts("2 J", "4 J", "8 J", "16 J"),
  ["D"],
  p(r"\(w = \frac{1}{2}mV_f^2 - \frac{1}{2}mV_i^2\)",
    r"\(= \frac{1}{2} \times 0.5 \times \left[0.25 \times 4^5 - 0.25 \times 0^5\right] = 16\) Joule"),
  note="The working as printed does not square b (v squared is b squared times x to the 5, i.e. 0.0625 x 4^5 = 64, giving W = 16 J); the printed answer 16 J is right.")

q(9, "Moving Charges and Magnetism",
  p(r"A charge particle moves along circular path in a uniform magnetic field in a cyclotron. The kinetic energy of the charge particle increases to 4 times its initial value. What will be the ratio of new radius to the original radius of circular path of the charge particle :"),
  opts("1 : 1", "1 : 2", "2 : 1", "1 : 4"),
  ["C"],
  p(r"\(R = \frac{mv}{qB} = \frac{\sqrt{2m(KE)}}{qB} \Rightarrow R \propto \sqrt{KE}\); \(\frac{R_2}{R_1} = \sqrt{\frac{KE_2}{KE_1}} = \frac{2}{1}\)"))

at(6)

q(10, "Alternating Current",
  p(r"For a series LCR circuit, I vs \(\omega\) curve is shown :",
    img(10, 6, (170, 295, 440, 505), "graph of current I against angular frequency ω for a series LCR circuit: a bell-shaped curve rising from a small non-zero value at ω = 0 to a maximum I_max at ω = ω_r (marked by a dashed vertical line) and falling again"),
    r"(a) To the left of \(\omega_r\), the circuit is mainly capacitive.",
    r"(b) To the left of \(\omega_r\), the circuit is mainly inductive.",
    r"(c) At \(\omega_r\), impedance of the circuit is equal to the resistance of the circuit.",
    r"(d) At \(\omega_r\), impedance of the circuit is 0.",
    r"Choose the <b>most appropriate</b> answer from the options given below :"),
  opts("(a) and (d) only", "(b) and (d) only", "(a) and (c) only", "(b) and (c) only"),
  ["C"],
  p(r"If \(\omega \lt \omega_r\), \(\frac{1}{C\omega} \gt L\omega\), so the circuit will be capacitive",
    r"At \(\omega = \omega_r\), \(|Z| = R\), Answer is (C)"))

q(11, "Laws of Motion",
  p(r"A block of metal weighing 2 kg is resting on a frictionless plane (as shown in figure). It is struck by a jet releasing water at a rate of 1 kgs<sup>&minus;1</sup> and at a speed of 10 ms<sup>&minus;1</sup>. Then, the initial acceleration of the block, in ms<sup>&minus;2</sup>, will be :",
    img(11, 6, (180, 985, 490, 1120), "a 2 kg block on a horizontal frictionless plane, with a jet of water from a nozzle on the left striking its left face; an arrow to the right marks the acceleration a = ?")),
  opts("3", "6", "5", "4"),
  ["C"],
  p(r"\(F = \frac{dp}{dt} = v\frac{dm}{dt} = 10 \times 1\)",
    r"Acc. \(= F/M = 10/2 = 5\) m/s<sup>2</sup>"))

at(7)

q(12, "Units and Measurement",
  p(r"In van der Waals equation \(\left[P + \frac{a}{V^2}\right][V - b] = RT\); P is pressure, V is volume, R is universal gas constant and T is temperature. The ratio of constants \(\frac{a}{b}\) is dimensionally equal to :"),
  opts(r"\(\frac{P}{V}\)", r"\(\frac{V}{P}\)", r"\(PV\)", r"\(PV^3\)"),
  ["C"],
  p(r"\([P] = \frac{[a]}{V^2}\) and \([b] = [V]\)",
    r"\(\frac{[a]}{[b]} = \frac{PV^2}{V} = PV\)"))

q(13, "Motion in a Plane",
  p(r"Two vectors \(\vec{A}\) and \(\vec{B}\) have equal magnitudes. If magnitude of \(\vec{A} + \vec{B}\) is equal to two times the magnitude of \(\vec{A} - \vec{B}\), then the angle between \(\vec{A}\) and \(\vec{B}\) will be :"),
  opts(r"\(\sin^{-1}\left(\frac{3}{5}\right)\)", r"\(\sin^{-1}\left(\frac{1}{3}\right)\)", r"\(\cos^{-1}\left(\frac{3}{5}\right)\)", r"\(\cos^{-1}\left(\frac{1}{3}\right)\)"),
  ["C"],
  p(r"\(|\vec{A} + \vec{B}| = 2|\vec{A} - \vec{B}|\)",
    r"\(\sqrt{A^2 + B^2 + 2AB\cos\theta} = 2\sqrt{A^2 + B^2 - 2AB\cos\theta}\)",
    r"\(A^2 + B^2 + 2AB\cos\theta = 4(A^2 + B^2 - 2AB\cos\theta)\)",
    r"\(10AB\cos\theta = 3A^2 + 3B^2\)",
    r"\(\cos\theta = \frac{3(A^2 + B^2)}{10A.B} = \frac{3 + 2A^2}{10 \times A^2} = \frac{6}{10} = \frac{3}{5}\)",
    r"\(\theta = \cos^{-1}(3/5)\)"))

at(8)

q(14, "Gravitation",
  p(r"The escape velocity of a body on a planet 'A' is 12 kms<sup>&minus;1</sup>. The escape velocity of the body on another planet 'B', whose density is four times and radius is half of the planet 'A', is :"),
  opts(r"12 kms<sup>&minus;1</sup>", r"24 kms<sup>&minus;1</sup>", r"36 kms<sup>&minus;1</sup>", r"6 kms<sup>&minus;1</sup>"),
  ["A"],
  p(r"\(V_e = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2G(\rho)\left(\frac{4}{3}\pi R^3\right)}{R}}\)",
    r"\(V_e \propto R\sqrt{\rho} \propto \frac{1}{2}\sqrt{4}\) = same"),
  note="The printed working writes the volume as (4/3)πR^2 instead of (4/3)πR^3; the proportionality and the answer are unaffected.")

q(15, "Magnetism and Matter",
  p(r"At a certain place the angle of dip is 30&deg; and the horizontal component of earth's magnetic field is 0.5 G. The earth's total magnetic field (in G), at that certain place, is :"),
  opts(r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{1}{2}\)", r"\(\sqrt{3}\)", "1"),
  ["A"],
  p(r"\(B_E\cos\delta = B_H\)",
    r"\(B_E\cos 30^\circ = 0.5\) G \(\Rightarrow B_e = \frac{1}{\sqrt{3}}\) G"))

q(16, "Waves",
  p(r"A longitudinal wave is represented by \(x = 10\sin 2\pi\left(nt - \frac{x}{\lambda}\right)\) cm. The maximum particle velocity will be four times the wave velocity if the determined value of wavelength is equal to :"),
  opts(r"\(2\pi\)", r"\(5\pi\)", r"\(\pi\)", r"\(\frac{5\pi}{2}\)"),
  ["B"],
  p(r"\(V_{P\max} = 4\,V_{wave}\)",
    r"\(10 \times \omega = 4 \times f\lambda\)",
    r"\(10 \times 2\pi f = 4 \times f\lambda\); \(\lambda = 5\pi\)"))

at(9)

q(17, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor filled with a medium of dielectric constant 10, is connected across a battery and is charged. The dielectric slab is replaced by another slab of dielectric constant 15. Then the energy of capacitor will :"),
  opts("increase by 50%", "decrease by 15%", "increase by 25%", "increase by 33%"),
  ["A"],
  p(r"\(U_i = \frac{1}{2}(K_1 C)V^2\)",
    r"\(U_f = \frac{1}{2}(K_2 C)V^2\)",
    r"\(\Delta U = U_f - U_i = \frac{1}{2}(K_2 - K_1)CV^2\)",
    r"\(\frac{\Delta U}{U_i} = \frac{\frac{1}{2} \times 5 \times CV^2}{\frac{1}{2} \times 10 \times CV^2} = \frac{1}{2}\); \(\frac{\Delta U}{U_i} \times 100 = 50\%\)"))

q(18, "Electric Charges and Fields",
  p(r"A positive charge particle of 100 mg is thrown in opposite direction to a uniform electric field of strength \(1 \times 10^5\) NC<sup>&minus;1</sup>. If the charge on the particle is 40 \(\mu\)C and the initial velocity is 200 ms<sup>&minus;1</sup>, how much distance it will travel before coming to the rest momentarily :"),
  opts("1 m", "5 m", "10 m", "0.5 m"),
  ["D"],
  p(r"\(a = \frac{qE}{m} = \frac{40 \times 10^{-6} \times 10^5}{100 \times 10^{-6}} = 4 \times 10^4\)",
    r"\(v^2 = u^2 + 2as \Rightarrow 0^2 = (200)^2 + 2(-4 \times 10^4)(s)\)",
    r"\(s = 0.5\) m"))

at(10)

q(19, "Wave Optics",
  p(r"Using Young's double slit experiment, a monochromatic light of wavelength 5000 \(\mathrm{\AA}\) produces fringes of fringe width 0.5 mm. If another monochromatic light of wavelength 6000 \(\mathrm{\AA}\) is used and the separation between the slits is doubled, then the new fringe width will be :"),
  opts("0.5 mm", "1.0 mm", "0.6 mm", "0.3 mm"),
  ["D"],
  p(r"\(\beta = \frac{\lambda D}{d}\)  \(\beta' = \frac{\lambda' D}{2d}\)",
    r"\(\frac{\beta'}{\beta} = \frac{\lambda'}{\lambda \times 2} = \frac{6}{5 \times 2}\)",
    r"\(\beta' = 0.5 \times \frac{6}{10} = 0.3\) mm"))

q(20, "Electromagnetic Waves",
  p(r"Only 2% of the optical source frequency is the available channel bandwidth for an optical communicating system operating at 1000 nm. If an audio signal requires a bandwidth of 8 kHz, how many channels can be accommodated for transmission :"),
  opts(r"\(375 \times 10^7\)", r"\(75 \times 10^7\)", r"\(375 \times 10^8\)", r"\(75 \times 10^9\)"),
  ["B"],
  p(r"\(F = \frac{c}{\lambda} = \frac{3 \times 10^8}{1000 \times 10^{-9}} = 3 \times 10^{14}\) Hz",
    r"Band width used for transmission \(= \frac{2}{100} \times 3 \times 10^{14}\) Hz \(= 6 \times 10^{12}\) Hz",
    r"Number of channels \(= \frac{6 \times 10^{12}}{8 \times 10^3} = \frac{600}{8} \times 10^7 = 75 \times 10^7\)"))

q(21, "Current Electricity",
  p(r"Two coils require 20 minutes and 60 minutes respectively to produce same amount of heat energy when connected separately to the same source. If they are connected in parallel arrangement to the same source; the time required to produce same amount of heat by the combination of coils, will be _________ min."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(t = \frac{t_1 t_2}{t_1 + t_2} = \frac{20 \times 60}{80} = \frac{120}{8} = 15\) min"))

at(11)

q(22, "Electromagnetic Waves",
  p(r"The intensity of the light from a bulb incident on a surface is 0.22 W/m<sup>2</sup>. The amplitude of the magnetic field in this light-wave is _________ \(\times 10^{-9}\) T.",
    r"(Given : Permittivity of vacuum \(\epsilon_0 = 8.85 \times 10^{-12}\) C<sup>2</sup> N<sup>&minus;1</sup>-m<sup>&minus;2</sup>, speed of light in vacuum \(c = 3 \times 10^8\) ms<sup>&minus;1</sup>)"),
  [],
  {"value": 43, "tolerance": 0},
  p(r"\(I = \frac{dE}{A\,dt}\)",
    r"\(u_d = \frac{dE}{A\,dx}\)",
    r"Dividing \(\frac{I}{u_d} = \frac{dx}{dt} = c\)",
    r"\(\Rightarrow u_d = \frac{I}{c} = \frac{0.22}{3 \times 10^8} = 7.2 \times 10^{-10}\) J/m<sup>3</sup>",
    r"Magnetic energy density \(= 3.6 \times 10^{-10}\)",
    r"\(\frac{B_{rms}^2}{2\mu_0} = 3.6 \times 10^{-10}\) where \(B_{rms}^2 = \left(\frac{B_0}{\sqrt{2}}\right)^2 = \frac{B_0^2}{2}\)",
    r"\(\frac{B_0^2}{4\mu_0} = 3.6 \times 10^{-10}\)  \(\Rightarrow B_0 = \sqrt{4 \times (4\pi \times 10^{-7}) \times 3.6 \times 10^{-10}}\)",
    r"\(B_0 = 4 \times 6 \times \sqrt{\pi} \times 10^{-9}\) Tesla",
    r"\(B_0 = 42.54 = 43\)"))

q(23, "Thermal Properties of Matter",
  p(r"As per the given figure, two plates A and B of thermal conductivity K and 2 K are joined together to form a compound plate. The thickness of plates are 4.0 cm and 2.5 cm respectively and the area of cross-section is 120 cm<sup>2</sup> for each plate. The equivalent thermal conductivity of the compound plate is \(\left(1 + \frac{5}{\alpha}\right)\) K, then the value of \(\alpha\) will be _________.",
    img(23, 11, (170, 975, 565, 1050), "compound plate: plate A of conductivity K and thickness 4.0 cm on the left, held at 100 degrees C, joined to plate B of conductivity 2K and thickness 2.5 cm on the right, held at 0 degrees C")),
  [],
  {"value": 21, "tolerance": 0},
  p(r"\(R_{eq} = R_1 + R_2\)",
    r"\(\frac{6.5\text{ cm}}{K_{eq}A} = \frac{4\text{ cm}}{KA} + \frac{2.5\text{ cm}}{(2K)A}\)",
    r"\(K_{eq} = \frac{65}{52.5} = \frac{26}{21} = \frac{5}{\alpha}\)",
    r"\(= \frac{5}{21} = \frac{5}{\alpha} \Rightarrow \alpha = 21\)"),
  note="The printed working drops the 1 from \\(K_{eq} = (1 + 5/\\alpha)K\\) in its last lines (26/21 = 1 + 5/21); the printed answer 21 is right.")

at(12)

q(24, "Oscillations",
  p(r"A body is performing simple harmonic with an amplitude of 10 cm. The velocity of the body was tripled by air Jet when it is at 5 cm from its mean position. The new amplitude of vibration is \(\sqrt{x}\) cm. The value of x is _________."),
  [],
  {"value": 700, "tolerance": 0},
  None)

q(25, "Current Electricity",
  p(r"The variation of applied potential and current flowing through a given wire is shown in figure. The length of wire is 31.4 cm. The diameter of wire is measured as 2.4 cm. The resistivity of the given wire is measured as \(x \times 10^{-3}\ \Omega\) cm. The value of x is _________.",
    r"[Take \(\pi = 3.14\)]",
    img(25, 12, (185, 445, 415, 660), "graph of potential (volt) against current I (A): a straight line from the origin rising at 45 degrees to the current axis")),
  [],
  {"value": 144, "tolerance": 0},
  p(r"\(R = \frac{V}{i} = \tan 45^\circ = 1\ \Omega\)",
    r"\(R = \frac{\rho l}{A} \Rightarrow \rho = \frac{RA}{l} = \frac{1 \times \pi(1.2)^2}{31.4} = 144 \times 10^{-3}\ \Omega\).cm",
    "Ans. is 144"))

q(26, "Thermodynamics",
  p(r"300 cal. of heat is given to a heat engine and it rejects 225 cal. of heat. If source temperature is 227&deg;C, then the temperature of sink will be _________ &deg;C."),
  [],
  {"value": 102, "tolerance": 0},
  p(r"\(\frac{Q_1}{Q_2} = \frac{T_1}{T_2}\)",
    r"\(\frac{300}{225} = \frac{500}{T_2}\)",
    r"\(T_2 = 375\) K \(= 102^\circ\)C"))

q(27, "Atoms",
  p(r"\(\sqrt{d_1}\) and \(\sqrt{d_2}\) are the impact parameters corresponding to scattering angles 60&deg; and 90&deg; respectively, when an \(\alpha\) particle is approaching a gold nucleus. For \(d_1 = x\,d_2\), the value of x will be _________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"The relation between impact parameter and scattering angle is \(b = \frac{kze^2}{E}\cot\left(\frac{\theta}{2}\right)\)",
    r"\(\Rightarrow b \propto \cot\left(\frac{\theta}{2}\right)\)",
    r"\(\sqrt{d_1} \propto \cot\left(\frac{60}{2}\right)\)",
    r"\(\sqrt{d_2} \propto \cot\left(\frac{90}{2}\right)\)",
    r"\(\frac{\sqrt{d_1}}{\sqrt{d_2}} = \sqrt{3} \Rightarrow d_1 = 3d_2 \Rightarrow x = 3\), Ans is 3"))

at(13)

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is used in an amplifier circuit in common emitter mode. If the base current changes by 100 \(\mu\)A, it brings a change of 10 mA in collector current. If the load resistance is 2 k\(\Omega\) and input resistance is 1 k\(\Omega\), the value of power gain is \(x \times 10^4\). The value of x is _________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\beta_{AC} = \frac{\Delta i_c}{\Delta i_B} = \frac{10 \times 10^{-3}}{100 \times 10^{-6}} = 100\)",
    r"\(A_P = \beta_{AC}^2 \frac{R_{out}}{R_{in}} = (100)^2 \times \frac{2 \times 10^3}{1 \times 10^3} = 2 \times 10^4\)",
    r"\(x = 2\)  Ans. is 2"))

q(29, "Ray Optics and Optical Instruments",
  p(r"A parallel beam of light is allowed to fall on a transparent spherical globe of diameter 30 cm and refractive index 1.5. The distance from the centre of the globe at which the beam of light can converge is _________ mm."),
  [],
  {"value": 225, "tolerance": 0},
  p(img(29, 13, (165, 995, 565, 1180), "a transparent sphere with its centre marked on a horizontal axis; three parallel rays travel from the left towards it, one along the axis"),
    r"\(\frac{1.5}{V_1} - \frac{1}{\infty} = \frac{1.5 - 1}{+15}\)",
    r"\(V_1 = 45\)",
    r"\(\frac{1}{V_2} - \frac{1.5}{15} = \frac{1 - 1.5}{-15}\)",
    r"\(V_2 = 7.5\) cm",
    r"From centre \(15 + 7.5 = 22.5\) cm"))

at(14)

q(30, "Current Electricity",
  p(r"For the network shown below, the value of \(V_B - V_A\) is _________ V.",
    img(30, 14, (185, 165, 500, 340), "a circuit loop between terminals A and B: a 15 V battery and a 1 ohm resistor in the upper branch from A to B, and a 2 ohm resistor in the lower branch joining B back to A")),
  [],
  {"value": 10, "tolerance": 0},
  None)

paper.save()
