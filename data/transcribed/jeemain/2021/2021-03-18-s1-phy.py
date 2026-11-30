"""18 Mar 2021 Shift 1, Physics (Q1-Q20 single choice, then the numerical-value section as Q21-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Straight Line",
  p("The position, velocity and acceleration of a particle moving with a constant acceleration can be represented by :"),
  opts(img(1, 2, (195, 278, 725, 400), "option 1: position x(t) is a curve rising upward (convex), velocity v(t) is a straight line sloping downward, acceleration a(t) is a horizontal line"),
       img(1, 2, (195, 412, 725, 535), "option 2: position x(t) is a rising straight line, velocity v(t) is a curve rising upward, acceleration a(t) is a horizontal line"),
       img(1, 2, (195, 545, 725, 662), "option 3: position x(t) is a rising straight line, velocity v(t) is a rising straight line, acceleration a(t) is a horizontal line"),
       img(1, 2, (195, 672, 725, 792), "option 4: position x(t) is a curve rising upward (convex), velocity v(t) is a rising straight line, acceleration a(t) is a horizontal line")),
  ["D"],
  p(r"\(a = \text{constant}\)",
    r"\(\frac{dv}{dt} = \text{constant} = a\), so \(v = u + at\), a straight line in the \(v\)-\(t\) graph",
    r"\(\frac{dx}{dt} = v = u + at\), so \(x = ut + \frac{1}{2}at^2\), a parabola in the \(x\)-\(t\) graph"))

at(3)

q(2, "Dual Nature of Radiation and Matter",
  p("A particle is travelling 4 times as fast as an electron. Assuming the ratio of de-Broglie wavelength of a particle to that of electron is 2 : 1, the mass of the particle is :"),
  opts(r"16 times the mass of e<sup>&minus;</sup>", r"8 times the mass of e<sup>&minus;</sup>",
       r"\(\frac{1}{16}\) times the mass of e<sup>&minus;</sup>", r"\(\frac{1}{8}\) times the mass of e<sup>&minus;</sup>"),
  ["D"],
  p(r"\(\lambda_e = \frac{h}{m_e v_e}\)",
    r"\(\lambda_p = \frac{h}{m_p \times 4v_e}\)",
    r"\(\frac{\lambda_p}{\lambda_e} = \frac{m_e}{4m_p} = 2\)",
    r"\(\frac{m_p}{m_e} = \frac{1}{8}\)"))

at(4)

q(3, "Units and Measurement",
  p(r"The time period of a simple pendulum is given by \(T = 2\pi\sqrt{\frac{l}{g}}\). The measured value of the length of pendulum is 10 cm known to a 1 mm accuracy. The time for 200 oscillations of the pendulum is found to be 100 second using a clock of 1 s resolution. The percentage accuracy in the determination of 'g' using this pendulum is 'x'. The value of 'x' to the nearest integer."),
  opts("4%", "5%", "2%", "3%"),
  ["D"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(\frac{1}{2}\frac{\Delta g}{g} = \frac{\Delta T}{T} + \frac{1}{2}\frac{\Delta \ell}{\ell}\); \(\frac{\Delta g}{g} = \frac{2 \times 1}{100} + \frac{1 \times 10^{-3}}{10 \times 10^{-2}}\); \(\frac{\Delta g}{g} = 0.02 + 0.01\)",
    r"\(\frac{\Delta g}{g} = 0.03\); error \(= \frac{\Delta g}{g} \times 100 = 3\%\)"),
  note="The first relation in the working is mis-written (the factor 1/2 is misplaced); the numbers used (0.02 + 0.01) are the correct ones and give the printed answer 3%.")

q(4, "Wave Optics",
  p(r"In Young's double slit arrangement, slits are separated by a gap of 0.5 mm, and the screen is placed at a distance of 0.5 m from them. The distance between the first and the third bright fringe formed when the slits are illuminated by a monochromatic light of 5890 &Aring; is :"),
  opts(r"\(1178 \times 10^{-9}\) m", r"\(1178 \times 10^{-12}\) m", r"\(1178 \times 10^{-6}\) m", r"\(5890 \times 10^{-7}\) m"),
  ["C"],
  p(r"\(d = 0.5\) mm, \(D = 0.5\) m",
    r"\(\lambda = 5890\) &Aring;",
    r"distance between I<sup>st</sup> &amp; III<sup>rd</sup> bright fringe \(= 2\beta = \frac{2\lambda D}{d}\)",
    r"\(= \frac{2 \times 5890 \times 10^{-10} \times 0.5}{0.5 \times 10^{-3}}\)",
    r"\(= 1178 \times 10^{-6}\) m"))

at(5)

q(5, "Kinetic Theory",
  p(r"What will be the average value of energy along one degree of freedom for an ideal gas in thermal equilibrium at a temperature T ? (\(k_B\) is Boltzmann constant)"),
  opts(r"\(\frac{3}{2}k_BT\)", r"\(k_BT\)", r"\(\frac{2}{3}k_BT\)", r"\(\frac{1}{2}k_BT\)"),
  ["D"],
  p("According to Maxwell law of equipartition of energy",
    r"Energy associated with along degree of freedom is \(\frac{1}{2}k_BT\)"))

q(6, "Ray Optics and Optical Instruments",
  p("Your friend is having eye sight problem. She is not able to see clearly a distant uniform window mesh and it appears to her as non-uniform and distorted. The doctor diagnosed the problem as :"),
  opts("Myopia and hypermetropia", "Myopia and Astigmatism", "Presbyopia with Astigmatism", "Astigmatism"),
  ["B"],
  None)

q(7, "Alternating Current",
  p("In a series LCR resonance circuit, if we change the resistance only, from a lower to higher value :"),
  opts("The quality factor will increase", "The resonance frequency will increase",
       "The bandwidth of resonance circuit will increase", "The quality factor and the resonance frequency will remain constant"),
  ["C"],
  p("Resonance frequency given by",
    r"\(\omega_r = \frac{1}{\sqrt{LC}}\)",
    "Resonance frequency will not change as it depends only on L &amp; C.",
    r"\(Q = \frac{\omega_r L}{R}\) as R increase Q will decrease",
    r"\(Q = \frac{\omega_r L}{R} = \frac{\omega_r}{\Delta\beta}\); \(\Delta\beta = \frac{R}{L}\) \(\Rightarrow\) Band width will increase"))

at(6)

q(8, "Gravitation",
  p("The time period of a satellite in a circular orbit of radius R is T. The period of another satellite in a circular orbit of radius 9R is :"),
  opts("12 T", "3 T", "27 T", "9 T"),
  ["C"],
  p(r"\(T \propto R^{3/2}\)",
    r"\(\frac{T_2}{T_1} = \left(\frac{R_2}{R_1}\right)^{3/2} = (9)^{3/2}\)",
    r"\(T_2 = 27\,T\)"))

q(9, "Alternating Current",
  p("An AC source rated 220 V, 50 Hz is connected to a resistor. The time taken by the current to change from its maximum to the rms value is :"),
  opts("25 ms", "2.5 ms", "0.25 ms", "2.5 s"),
  ["B"],
  p(img(9, 6, (200, 1095, 660, 1352), "a sine wave of voltage with the peak value V_peak and the rms value V_rms marked by dashed lines; t_1 is the time of the peak, t_2 the time when the voltage falls to V_rms, and the interval between them is Delta t"),
    r"\(V = V_0 \sin\omega t\)",
    r"\(V = 220\sqrt{2}\,\sin(100\pi t)\)",
    r"\(220\sqrt{2} = 220\sqrt{2}\sin(100\pi t_1)\)",
    r"\(100\pi t_1 = \frac{\pi}{2}\)",
    r"\(t_1 = \frac{1}{200}\)",
    r"\(220 = 220\sqrt{2}\sin(\omega t_2)\)",
    r"\(\frac{\pi}{4} = 100\pi t_2\)",
    r"\(\Delta t = \frac{1}{200} - \frac{1}{400}\)",
    r"\(\Delta t = \frac{1}{400}\) sec \(= 2.5\) ms"),
  note="The printed working writes 200 in place of 220 in two lines (a typo that does not change the answer); corrected here.")

at(7)

q(10, "Experimental Skills",
  p("In the experiment of Ohm's law, a potential difference of 5.0 V is applied across the end of a conductor of length 10.0 cm and diameter of 5.00 mm. The measured current in the conductor is 2.00 A. The maximum permissible percentage error in the resistivity of the conductor is :"),
  opts("3.9", "8.4", "7.5", "3.0"),
  ["A"],
  p(r"\(V = IR\)",
    r"\(V = I\frac{\rho \ell}{A}\)",
    r"\(\rho = \frac{VA}{I\ell}\)",
    r"\(\frac{\Delta\rho}{\rho} \times 100 = \left(2\frac{\Delta d}{d} + \frac{\Delta V}{V} + \frac{\Delta I}{I} + \frac{\Delta \ell}{\ell}\right) \times 100\)",
    r"\(= \left(2 \times \frac{0.01}{5} + \frac{0.1}{5} + \frac{0.01}{2} + \frac{0.1}{10}\right) \times 100\)",
    r"\(= 0.4 + 2 + 1 + 0.5 = 3.9\%\)"),
  note="The working's terms are listed as 0.4 + 2 + 1 + 0.5, but the terms of the line above give 0.4, 2, 0.5, 1; the total 3.9% is unchanged.")

at(8)

q(11, "Moving Charges and Magnetism",
  p("A loop of flexible wire of irregular shape carrying current is placed in an external magnetic field. Identify the effect of the field on the wire."),
  opts("loop assumes circular shape with its plane parallel to the field", "wire gets stretched to become straight",
       "shape of the loop remains unchanged", "loop assumes circular shape with its plane normal to the field."),
  ["D"],
  p(img(11, 8, (170, 560, 450, 815), "an irregular closed loop with two small elements d-l marked, the magnetic force dF on each shown as an arrow perpendicular to the element and pointing outward from the loop"),
    "Force on each will be along radially outward &amp; equal so, it will take the shape of circle."))

q(12, "Atoms",
  p(r"Imagine that the electron in a hydrogen atom is replaced by a muon (\(\mu\)). The mass of muon particle is 207 times that of an electron and charge is equal to the charge of an electron. The ionization potential of this hydrogen atom will be :"),
  opts("2815.2 eV", "331.2 eV", "27.2 eV", "13.6 eV"),
  ["A"],
  p(r"\(E_n = -\frac{m z^2 e^4}{8\varepsilon_0^2 n^2 h^2}\)",
    r"(for hydrogen atom \(E_1 = 13.6\) eV)",
    r"\(E_1 \propto m\)",
    r"Ionization potential \(= 207E_1\)",
    r"\(= 13.6 \times 207 = 2815.2\) eV"))

at(9)

q(13, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 100 MHz travelling in vacuum along the x-direction. At a particular point in space and time, \(\vec{B} = 2.0 \times 10^{-8}\,\hat{k}\) T. (where \(\hat{k}\) is unit vector along z-direction) What is \(\vec{E}\) at this point ? (speed of light \(c = 3 \times 10^8\) m/s)"),
  opts(r"\(0.6\,\hat{j}\) V/m", r"\(0.6\,\hat{k}\) V/m", r"\(6.0\,\hat{k}\) V/m", r"\(6.0\,\hat{j}\) V/m"),
  ["D"],
  p(r"\(\vec{E} = \vec{B} \times \vec{v}\)",
    r"\(\vec{E} = (2 \times 10^{-8}\,\hat{k}) \times (3 \times 10^8\,\hat{i})\)",
    r"\(\vec{E} = 6\,\hat{j}\)"))

q(14, "Electric Charges and Fields",
  p(r"An oil drop of radius 2 mm with a density 3 g cm<sup>&minus;3</sup> is held stationary under a constant electric field \(3.55 \times 10^5\) V m<sup>&minus;1</sup> in the Millikan's oil drop experiment. What is the number of excess electrons that the oil drop will posses ? Consider \(g = 9.81\) m/s<sup>2</sup>."),
  opts(r"\(17.3 \times 10^{10}\)", r"\(48.8 \times 10^{11}\)", r"\(1.73 \times 10^{12}\)", r"\(1.73 \times 10^{10}\)"),
  ["D"],
  p(img(14, 9, (170, 980, 340, 1185), "the oil drop as a circle with the electric force F_e = qE drawn upward and its weight mg drawn downward"),
    r"\(mg = qE \Rightarrow mg = neE \Rightarrow n = \frac{mg}{eE}\)",
    r"\(= \frac{\rho \times \frac{4}{3}\pi R^3 \times g}{eE} \Rightarrow n = \frac{3000 \times \frac{4}{3} \times 3.14 \times 8 \times 10^{-9} \times 9.8}{1.6 \times 10^{-19} \times 3.55 \times 10^5} = 1.73 \times 10^{10}\)"))

at(10)

q(15, "Thermodynamics",
  p(r"The P-V diagram of a diatomic ideal gas system going under cyclic process as shown in figure. The work done during an adiabatic process CD is (use \(\gamma = 1.4\)) :",
    img(15, 10, (425, 290, 760, 570), "a P-V diagram with pressure on the vertical axis and volume V (m^3) on the horizontal axis. Point A is at 200 N/m^2 and volume 1, B is at 100 N/m^2 and volume 1 (A to B is a downward arrow). B to C is a horizontal line at 100 N/m^2 ending at C at volume 4. C to D is a curved adiabatic arrow up to D at 200 N/m^2 and volume 3. D to A is a horizontal line at 200 N/m^2 back to A")),
  opts(r"\(-500\) J", r"\(-400\) J", "400 J", "200 J"),
  ["A"],
  p(r"\(w = \frac{p_1V_1 - p_2V_2}{\gamma - 1} = \frac{100 \times 4 - 200 \times 3}{0.4} = -\frac{2000}{4} = -500\) J"))

q(16, "Moving Charges and Magnetism",
  p("Four identical long solenoids A, B, C and D are connected to each other as shown in the figure. If the magnetic field at the center of A is 3T, the field at the center of C would be : (Assume that the magnetic field is confined with in the volume of respective solenoid).",
    img(16, 10, (385, 990, 805, 1145), "solenoid A carrying current i in series with three solenoids B, C and D joined in parallel with each other")),
  opts("9 T", "6 T", "1 T", "12 T"),
  ["C"],
  p(r"\(B = \mu_0 n i\)",
    r"\(B \propto i\)",
    r"Current through inductor C is \(i/3\)",
    r"\(\frac{B_A}{B_C} = \frac{i}{i/3}\); \(B_C = 1\) T"))

at(11)

q(17, "System of Particles and Rotational Motion",
  p(r"A thin circular ring of mass M and radius r is rotating about its axis with an angular speed \(\omega\). Two particles having mass m each are now attached at diametrically opposite points. The angular speed of the ring will become :"),
  opts(r"\(\omega\frac{M}{M+m}\)", r"\(\omega\frac{M}{M+2m}\)", r"\(\omega\frac{M-2m}{M+2m}\)", r"\(\omega\frac{M+2m}{M}\)"),
  ["B"],
  p("As there is no external torque",
    "so, angular momentum remain conserved",
    r"\(I_1\omega_1 = I_2\omega_2\)",
    r"\((MR^2)\,\omega = (MR^2 + 2mR^2)\,\omega'\)",
    r"\(\omega' = \frac{M\omega}{M + 2m}\)"))

q(18, "Electromagnetic Waves",
  p("Match List-I with List-II",
    "List-I",
    "(a) 10 km height over earth's surface",
    "(b) 70 km height over earth's surface",
    "(c) 180 km height over earth's surface",
    "(d) 270 km height over earth's surface",
    "List-II",
    "(i) Thermosphere",
    "(ii) Mesosphere",
    "(iii) Stratosphere",
    "(iv) Troposphere"),
  opts("(a)-(iii), (b)-(ii), (c)-(i), (d)-(iv)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(i)",
       "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(i), (b)-(iv), (c)-(iii), (d)-(ii)"),
  ["C"],
  None,
  note="Answer as printed (option 3). By the usual layers, 70 km is mesosphere and 180 km thermosphere, so option 3 does not match textbook values exactly; kept as the source's key.")

q(19, "Nuclei",
  p(r"A radioactive sample disintegrates via two independent decay processes having half lives \(T_{1/2}^{(1)}\) and \(T_{1/2}^{(2)}\) respectively. The effective half-life, \(T_{1/2}\) of the nuclei is :"),
  opts(r"\(T_{1/2} = \frac{T_{1/2}^{(1)}\,T_{1/2}^{(2)}}{T_{1/2}^{(1)} + T_{1/2}^{(2)}}\)",
       r"\(T_{1/2} = \frac{T_{1/2}^{(1)}\,T_{1/2}^{(2)}}{T_{1/2}^{(1)} - T_{1/2}^{(2)}}\)",
       r"\(T_{1/2} = T_{1/2}^{(1)} + T_{1/2}^{(2)}\)",
       "None of the above"),
  ["A"],
  p(r"The decay constant for the first process \(\lambda_1 = \frac{\ln 2}{T_{1/2}^{(1)}}\) and for second process is \(\lambda_2 = \frac{\ln 2}{T_{1/2}^{(2)}}\). The probability that an active nucleus decay by first process in a time interval dt is \(\lambda_1\,dt\) similarly, the probability that it decays by the second process is \(\lambda_2\,dt\). The probability that it either decays by the first process or by second process is \(\lambda_1\,dt + \lambda_2\,dt\)",
    "So, effective half life",
    r"\(\lambda\,dt = \lambda_1\,dt + \lambda_2\,dt\)",
    r"\(\frac{1}{T_{1/2}} = \frac{1}{T_{1/2}^{(1)}} + \frac{1}{T_{1/2}^{(2)}}\)",
    r"\(T_{1/2} = \frac{T_{1/2}^{(1)}\,T_{1/2}^{(2)}}{T_{1/2}^{(1)} + T_{1/2}^{(2)}}\)"))

at(12)

q(20, "Work, Energy and Power",
  p("A constant power delivering machine has towed a box, which was initially at rest, along a horizontal straight line. The distance moved by the box in time 't' is proportional to :"),
  opts(r"\(t\)", r"\(t^{2/3}\)", r"\(t^{3/2}\)", r"\(t^{1/2}\)"),
  ["C"],
  p(r"\(P = (ma)V\)",
    r"\(= mV\frac{dV}{dx} \times \frac{dx}{dt}\)",
    r"\(\int \frac{P}{m}\,dt = \int V\,dV\)",
    r"\(\frac{V^2}{2} = \frac{P}{m}t\)",
    r"\(\left(\frac{dx}{dt}\right) = \sqrt{\frac{2P}{m}t}\)",
    r"\(\int dx = \int \sqrt{\frac{2P}{m}}\,t^{1/2}\,dt\)",
    r"\(x = \frac{2}{3}\sqrt{\frac{2P}{m}}\,t^{3/2}\); \(x \propto t^{3/2}\)"))

at(13)

q(21, "Laws of Motion",
  p(r"A bullet of mass 0.1 kg is fired on a wooden block to pierce through it, but it stops after moving a distance of 50 cm into it. If the velocity of bullet before hitting the wood is 10 m/s and it slows down with uniform deceleration, then the magnitude of effective retarding force on the bullet is 'x' N.",
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(v^2 = u^2 + 2as\)",
    r"\(0 = 100 - 2 \times a \times 0.5\)",
    r"\(a = 100\) m/s<sup>2</sup>",
    "Retarding force = ma",
    r"\(= 0.1 \times 100 = 10\) N"),
  note="Printed as question 1 of the numerical-value section (which restarts at 1); numbered 21 here so it does not clash with single-choice Q1.")

q(22, "Electrostatic Potential and Capacitance",
  p(img(22, 13, (175, 810, 425, 950), "a circuit loop with a charged capacitor C = 3 microfarad carrying charge q = 30 microcoulomb, a 5 megaohm resistor and an open key (switch) in series"),
    r"The circuit shown in the figure consists of a charged capacitor of capacity 3\(\mu\)F and a charge of 30 \(\mu\)C. At time t = 0, when the key is closed, the value of current flowing through the 5 M\(\Omega\) resistor is 'x' \(\mu\)A.",
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 2, "tolerance": 0},
  p(r"Potential difference across the capacitor \(= \frac{30\,\mu C}{3\,\mu F} = 10\) V",
    r"\(i = \frac{E}{r} = \frac{10}{5 \times 10^6} = 2\,\mu\)A"),
  note="Printed as question 2 of the numerical-value section; numbered 22 here (see Q21).")

at(14)

q(23, "Mechanical Properties of Solids",
  p("Two separate wire A and B are stretched by 2 mm and 4 mm respectively, when they are subjected to a force of 2N. Assume that both the wires are made up of same material and the radius of wire B is 4 times that of the radius of wire A. The length of the wire A and B are in the ratio of a : b. Then a/b can be expressed as 1/x where x is ______."),
  [], {"value": 32, "tolerance": 0},
  p(r"\(Y = \frac{F/A}{\Delta\ell/\ell}\)",
    r"\(\ell = \frac{YA(\Delta l)}{F}\)",
    r"\(\frac{\ell_1}{\ell_2} = \frac{A_1}{A_2}\cdot\frac{\Delta\ell_1}{\Delta\ell_2} = \frac{r_1^2}{r_2^2} \times \frac{\Delta\ell_1}{\Delta\ell_2} = \frac{1}{16} \times \frac{2}{4} = \frac{1}{32}\); \(x = 32\)"),
  note="Printed as question 3 of the numerical-value section; numbered 23 here (see Q21).")

q(24, "Motion in a Plane",
  p(r"A person is swimming with a speed of 10 m/s at an angle of 120&deg; with the flow and reaches to a point directly opposite on the other side the river. The speed of the flow is 'x' m/s.",
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 5, "tolerance": 0},
  p(img(24, 14, (170, 805, 470, 1055), "river-crossing diagram: the banks are the horizontal lines A (top) and B (bottom); the swimmer goes straight from B to A with velocity V_m, the river velocity V_r points horizontally, and the swimmer's velocity relative to water V_m,r points up and to the left, making 30 degrees with the line B to A"),
    r"\(\sin 30^\circ = \frac{v_r}{V_{m,r}}\); \(v_r = \frac{1}{2} \times 10\)",
    r"\(v_r = 5\) m/s"),
  note="Printed as question 4 of the numerical-value section; numbered 24 here (see Q21).")

q(25, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has plate area 100 m<sup>2</sup> and plate separation of 10 m. The space between the plates is filled up to a thickness 5 m with a material of dielectric constant of 10. The resultant capacitance of the system is 'x' pF. The value of \(\varepsilon_0 = 8.85 \times 10^{-12}\) F.m<sup>&minus;1</sup>",
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 161, "tolerance": 0},
  p(img(25, 15, (180, 345, 380, 635), "a capacitor with three parallel plates: the left gap contains a dielectric of k = 10 and forms C_1, the right gap is empty and forms C_2; each gap is 5 cm wide"),
    r"\(C_1 = \frac{kA\varepsilon_0}{d}\), \(C_2 = \frac{A\varepsilon_0}{d}\)",
    r"\(C_{eq} = \frac{C_1C_2}{C_1 + C_2} = \frac{\frac{kA\varepsilon_0}{d} \times \frac{A\varepsilon_0}{d}}{\frac{kA\varepsilon_0}{d} + \frac{A\varepsilon}{d}}\)",
    r"\(= \frac{kA\varepsilon_0}{d(1+k)} = \frac{10 \times 100 \times 8.85 \times 10^{-12}}{5(1 + 10)} = 161\) pF"),
  note="Printed as question 5 of the numerical-value section; numbered 25 here (see Q21).")

at(15)

q(26, "System of Particles and Rotational Motion",
  p("A ball of mass 10 kg moving with a velocity \\(10\\sqrt{3}\\) m/s along the x-axis, hits another ball of mass 20 kg which is at rest. After the collision, first ball comes to rest while the second ball disintegrates into two equal pieces. One piece starts moving along y-axis with a speed of 10 m/s. The second piece starts moving at an angle of 30&deg; with respect to the x-axis. The velocity of the ball moving at 30&deg; with x-axis is x m/s. The configuration of pieces after collision is shown in the figure below.",
    img(26, 15, (400, 1185, 800, 1390), "axes with piece 1 moving along the positive y-axis with v_1 = 10 m/s and the other piece moving with speed v_2 below the x-axis at 30 degrees to it"),
    "The value of x to the nearest integer is ______."),
  [], {"value": 20, "tolerance": 0},
  p(img(26, 16, (165, 160, 760, 462), "before the collision, the 10 kg ball M_1 moves right with speed 10 root 3 toward the 20 kg ball M_2 at rest; after it, two pieces of 10 kg each move off, one up the y-axis with v_1' and one at 30 degrees below the x-axis with v_2'"),
    "Applied conservation of momentum along horizontal axis",
    r"\(M_1v_1 = mv_2'\cos 30^\circ\)",
    r"\(v_2' = \frac{10 \times 10\sqrt{3}}{10\cos 30^\circ}\)",
    r"\(v_2' = 20\) m/s"),
  note="Printed as question 6 of the numerical-value section; numbered 26 here (see Q21).")

at(16)

q(27, "Work, Energy and Power",
  p(img(27, 16, (180, 640, 535, 835), "a smooth curved track: point A on a horizontal surface line is 10 m above the base level, the track dips to its lowest point B which is 5 m above the base level, and then rises to point C"),
    "As shown in the figure, a particle of mass 10kg is placed at a point A. When the particle is slightly displaced to its right, it starts moving and reaches the point B. The speed of the particle at B is x m/s. (Take g = 10 m/s<sup>2</sup>)",
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 10, "tolerance": 0},
  p("Apply conservation of energy",
    r"\((K.E.)_A + (P.E.)_A = (K.E.)_B + (P.E.)_B\)",
    r"\(0 + mg(10) = \frac{1}{2}mv^2 + mg(5)\)",
    r"\(V^2 = 2 \times 10 \times 5\)",
    r"\(V = 10\) m/s"),
  note="Printed as question 7 of the numerical-value section; numbered 27 here (see Q21).")

at(17)

q(28, "Oscillations",
  p(r"A particle performs simple harmonic motion with a period of 2 second. The time taken by the particle to cover a displacement equal to half of its amplitude from the mean position is \(\frac{1}{a}\) s.",
    "The value of 'a' to the nearest integer is ______."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(X = A\sin\omega t\)",
    r"\(\frac{A}{2} = A\sin\frac{2\pi}{T} \times t\)",
    r"\(\frac{\pi}{6} = \frac{2\pi}{2} \times t\)",
    r"\(t = \frac{1}{6}\) sec"),
  note="Printed as question 8 of the numerical-value section; numbered 28 here (see Q21).")

q(29, "Current Electricity",
  p(r"The voltage across the 10 \(\Omega\) resistor in the given circuit is x volt.",
    img(29, 17, (420, 800, 770, 1030), "a series-parallel circuit: a 170 V battery drives current through a 10 ohm resistor in series with a parallel pair of a 50 ohm resistor and a 20 ohm resistor"),
    "The value of 'x' to the nearest integer is ______."),
  [], {"value": 70, "tolerance": 0},
  p(r"\(R_{eq} = \left(\frac{50 \times 20}{70} + 10\right) = \frac{100}{7} + 10\ \Omega = \frac{170}{7}\ \Omega\)",
    r"\(i = \frac{170}{\left(\frac{170}{7}\right)} = 7\) A",
    r"\(V_{10} = i \times 10 = 70\) V"),
  note="Printed as question 9 of the numerical-value section; numbered 29 here (see Q21).")

at(18)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"An npn transistor operates as a common emitter amplifier with power gain of \(10^6\). The input circuit resistance is 100 \(\Omega\) and the output load resistance is 10 k\(\Omega\). The common emitter current gain '\(\beta\)' will be ______. (Round off to the Nearest Integer)."),
  [], {"value": 100, "tolerance": 0},
  p(r"Power gain \(= \beta^2 \times \frac{R}{r}\)",
    r"\(10^6 = \beta^2 \times \frac{10 \times 10^3}{100}\)",
    r"\(\beta^2 = 100 \times 100\)",
    r"\(\beta = 100\)"),
  note="Printed as question 10 of the numerical-value section; numbered 30 here (see Q21).")

paper.save()
