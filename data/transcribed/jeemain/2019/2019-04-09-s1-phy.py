"""9 Apr 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s1-phy")
q, img, at = paper.q, paper.img, paper.at

ALL = ["A", "B", "C", "D"]

at(1)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"An NPN transistor is used in common emitter configuration as an amplifier with \(1\ \text{k}\Omega\) load resistance. Signal voltage of 10 mV is applied across the base-emitter. This produces a 3 mA change in the collector current and 15 \(\mu\)A change in the base current of the amplifier. The input resistance and voltage gain are -"),
  opts(r"\(0.67\ \text{k}\Omega\), 300", r"\(0.67\ \text{k}\Omega\), 200", r"\(0.33\ \text{k}\Omega\), 1.5", r"\(0.33\ \text{k}\Omega\), 300"),
  ["A"],
  p(r"Current input \(= 15 \times 10^{-6}\)",
    r"Current output \(= 3 \times 10^{-3}\)",
    r"\(R_0 = 1000\)",
    r"\(V_{in} = 10 \times 10^{-3}\)",
    r"\(V_{in} = r_{in} \times I_{in}\)",
    r"\(r_{in} = \frac{2000}{3} = .67\ \text{k}\Omega\)",
    r"Voltage gain \(= \frac{V_0}{V_i} = \frac{1000 \times 3 \times 10^{-3}}{10 \times 10^{-3}} = 300\)"))

q(2, "Kinetic Theory",
  p(r"For a given gas at 1 atm pressure, rms speed of the molecules is 200 m/s at \(127^\circ\)C. At 2 atm pressure and at \(227^\circ\)C, the rms speed of the molecules will be -"),
  opts("100 m/s", r"\(80\sqrt{5}\) m/s", r"\(100\sqrt{5}\) m/s", "80 m/s"),
  ["C"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M_w}}\)",
    r"\(\frac{V_2}{V_1} = \sqrt{\frac{T_2}{T_1}}\)",
    r"\(\frac{V_2}{200} = \sqrt{\frac{500}{400}}\)",
    r"\(V_2 = 100\sqrt{5}\)"))

at(2)

q(3, "System of Particles and Rotational Motion",
  p(r"A stationary horizontal disc is free to rotate about its axis. When a torque is applied on it, its kinetic energy as a function of \(\theta\), where \(\theta\) is the angle by which it has rotated, is given as \(k\theta^2\). If its moment of inertia is I then the angular acceleration of the disc is -"),
  opts(r"\(\frac{k}{I}\theta\)", r"\(\frac{k}{2I}\theta\)", r"\(\frac{k}{4I}\theta\)", r"\(\frac{2k}{I}\theta\)"),
  ["D"],
  p(r"Given that energy \(\Rightarrow \frac{1}{2}I\omega^2 = k\theta^2\)",
    r"\(\frac{1}{2}I\omega^2 = k\theta^2\)",
    "By differentiate",
    r"\(\frac{1}{2}I \times 2\omega\frac{d\omega}{dt} = 2k\theta\frac{d\theta}{dt}\)",
    r"\(I\omega\frac{d\omega}{d\theta} = 2k\theta\)",
    r"\(\alpha = \frac{2k\theta}{I}\)"))

q(4, "Waves",
  p(r"The pressure wave, \(P = 0.01\sin[1000t - 3x]\ \text{Nm}^{-2}\), corresponds to the sound produced by vibrating blade on a day when atmospheric temperature is \(0^\circ\)C. On some other day when temperature is T, the speed of sound produced by the same blade and at the same frequency is found to be \(336\ \text{ms}^{-1}\). Approximate value of T is -"),
  opts(r"\(4^\circ\)C", r"\(12^\circ\)C", r"\(11^\circ\)C", r"\(15^\circ\)C"),
  ["A"],
  p(r"Speed of sound \(= \frac{\omega}{k} = \frac{1000}{3}\)",
    r"\(v \propto \sqrt{T}\)",
    r"\(\frac{V_2}{V_1} = \sqrt{\frac{T_2}{T_1}}\)",
    r"\(\frac{336}{1000/3} = \sqrt{\frac{T}{273}}\)",
    r"\(T = 277\) K (appr.)",
    r"\(T = 4^\circ\)C"))

q(5, "Kinetic Theory",
  p(r"An HCl molecule has rotational, translational and vibrational motions. If the rms velocity of HCl molecules in its gaseous phase is \(\bar{v}\), m is its mass and \(k_B\) is Boltzmann constant, then its temperature will be -"),
  opts(r"\(\frac{m\bar{v}^2}{7k_B}\)", r"\(\frac{m\bar{v}^2}{6k_B}\)", r"\(\frac{m\bar{v}^2}{5k_B}\)", r"\(\frac{m\bar{v}^2}{3k_B}\)"),
  ALL,
  p(r"Energy of molecules \(= \frac{f}{2}kT\)",
    r"For translational \(\frac{1}{2}mV^2 = \frac{3}{2}kT\)",
    r"\(T = \frac{mV^2}{3k}\)",
    "According to Translational equation",
    r"Ans should be (4) \(\frac{mV^2}{3K}\)",
    r"NTA has given \(\frac{mV^2}{6K}\) (2)",
    "So NTA should bonus this question and give full mark's to students."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gives option 4, NTA gave option 2)",
  note="The source marks the answer as Bonus. Its solution says the answer should be option (4) while NTA gave option (2), so NTA should give the marks to all. Recorded as BONUS with all four options accepted.")

at(3)

q(6, "Motion in a Plane",
  p("The stream of a river is flowing with a speed of 2 km/h. A swimmer can swim at a speed of 4 km/h. What should be the direction of the swimmer with respect to the flow of the river to cross the river straight ?"),
  opts(r"\(60^\circ\)", r"\(90^\circ\)", r"\(150^\circ\)", r"\(120^\circ\)"),
  ["D"],
  p(img(6, 3, (180, 395, 470, 545), "a river between two parallel banks with the stream velocity V_r drawn to the right along the top bank; the swimmer's velocity V_m points up and to the left, making angle theta with the straight line across the river, which is the resultant path"),
    r"\(V_m\sin\theta = V_r\)",
    r"\(4\sin\theta = 2\)",
    r"\(\sin\theta = \frac{1}{2}\)",
    r"\(\theta = 30^\circ\)",
    r"Angle from river flow \(= 30^\circ + 90^\circ = 120^\circ\)"))

q(7, "System of Particles and Rotational Motion",
  p(r"The following bodies are made to roll up (without slipping) the same inclined plane from a horizontal plane : (i) a ring of radius R, (ii) a solid cylinder of radius \(\frac{R}{2}\) and (iii) a solid sphere of radius \(\frac{R}{4}\). If, in each case, the speed of the center of mass at the bottom of the incline is same, the ratio of the maximum heights they climb is -"),
  opts("14 : 15 : 20", "10 : 15 : 7", "2 : 3 : 4", "4 : 3 : 2"),
  ALL,
  p("By energy conservation",
    r"\(\frac{1}{2}mv^2\left(1 + \frac{k^2}{r^2}\right) = mgh\)",
    r"\(h \propto \left(1 + \frac{k^2}{r^2}\right)\)",
    r"\(h_1 : h_2 : h_3 \rightarrow (1 + 1) : \left(1 + \frac{1}{2}\right) : \left(1 + \frac{2}{5}\right)\)",
    r"\(\Rightarrow 2 : \frac{3}{2} : \frac{7}{5}\)",
    r"\(\Rightarrow 20 : 15 : 14\)",
    "Ans. Should be 20 : 15 : 14",
    "NTA has give 10 : 15 : 7",
    "So (Q) should bonus by NTA"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets 20 : 15 : 14, which is not among the options; NTA gave option 2)",
  note="The source marks the answer as Bonus. Its solution gets 20 : 15 : 14, which matches none of the options (NTA gave 10 : 15 : 7). Recorded as BONUS with all four options accepted.")

at(4)

q(8, "Electromagnetic Waves",
  p("The magnetic field of a plane electromagnetic wave is given by :",
    r"\(\vec{B} = B_0\,\hat{i}\,[\cos(kz - \omega t)] + B_1\,\hat{j}\cos(kz + \omega t)\)",
    r"Where \(B_0 = 3 \times 10^{-5}\) T and \(B_1 = 2 \times 10^{-6}\) T. The rms value of the force experienced by a stationary charge \(Q = 10^{-4}\) C at z = 0 is closest to -"),
  opts("0.6 N", r"\(3 \times 10^{-2}\) N", "0.9 N", "0.1 N"),
  ["A"],
  p("Maximum Electric Field = BC",
    r"\(F_{net} = q\,\vec{E}_{net}\)",
    r"\(= qC(-3 \times 10^{-5}\,\hat{j} - 2 \times 10^{-6}\,\hat{i})\)",
    r"\(= 10^{-4} \times 3 \times 10^8\sqrt{(3 \times 10^{-5})^2 + (2 \times 10^{-6})^2}\)",
    r"\(= .9\) N",
    r"\(F_{rms} = \frac{F_0}{\sqrt{2}} = .6\) N"))

q(9, "Gravitation",
  p(r"A solid sphere of mass 'M' and radius 'a' is surrounded by a uniform concentric spherical shell of thickness 2a and mass 2M. The gravitational field at distance '3a' from the centre will be -"),
  opts(r"\(\frac{GM}{9a^2}\)", r"\(\frac{2GM}{9a^2}\)", r"\(\frac{2GM}{3a^2}\)", r"\(\frac{GM}{3a^2}\)"),
  ["D"],
  p("According to gauss theorem",
    r"\(g\,4\pi(3a)^2 = 3M\,4\pi G\)",
    r"\(g = \frac{GM}{3a^2}\)"))

q(10, "Work, Energy and Power",
  p(r"A uniform cable of mass 'M' and length 'L' is placed on a horizontal surface such that its \(\left(\frac{1}{n}\right)^{th}\) part is hanging below the edge of the surface. To lift the hanging part of the cable upto the surface, the work done should be -"),
  opts(r"\(nMgL\)", r"\(\frac{MgL}{2n^2}\)", r"\(\frac{2MgL}{n^2}\)", r"\(\frac{MgL}{n^2}\)"),
  ["B"],
  p(img(10, 4, (195, 1090, 395, 1226), "a cable lying along a horizontal surface with its end hanging over the edge; the hanging part, of length l/n, is marked on the right"),
    "Work done against gravity",
    r"\(= mgh\)",
    r"\(= \frac{m}{n}\,g\,\frac{\ell}{2n}\)",
    r"\(= \frac{mg\ell}{2n^2}\)"))

at(5)

q(11, "Moving Charges and Magnetism",
  p(r"A rectangular coil (Dimension 5 cm \(\times\) 2.5 cm) with 100 turns, carrying a current of 3 A in the clock-wise direction, is kept centered at the origin and in the X-Z plane. A magnetic field of 1 T is applied along X-axis. If the coil is tilted through \(45^\circ\) about Z-axis, then the torque on the coil is -"),
  opts("0.55 Nm", "0.38 Nm", "0.42 Nm", "0.27 Nm"),
  ["D"],
  p(r"\(\vec{\tau} = \vec{M} \times \vec{B}\)",
    r"\(= NIAB\sin\theta\)",
    r"\(= 100 \times 3 \times 5 \times 2.5 \times 10^{-4} \times 1 \times \sin 45^\circ\)",
    r"\(= .27\) Nm"))

q(12, "Dual Nature of Radiation and Matter",
  p(r"The electric field of light wave is given as \(\vec{E} = 10^{-3}\cos\left(\frac{2\pi x}{5 \times 10^{-7}} - 2\pi \times 6 \times 10^{14}t\right)\hat{x}\ \frac{N}{C}\). This light falls on a metal plate of work function 2 eV. The stopping potential of the photo-electrons is : Given, E (in eV) \(= \frac{12375}{\lambda\,(\text{in Å})}\)."),
  opts("0.72 V", "2.0 V", "0.48 V", "2.48 V"),
  ["C"],
  p(r"\(\omega = 2\pi n = 2\pi \times 6 \times 10^{14}\)",
    r"\(n = 6 \times 10^{14}\)",
    r"\(V = n\lambda\)",
    r"\(\lambda = \frac{3 \times 10^8}{6 \times 10^{14}} = 5000\) Å",
    r"\(E_n = \frac{12375}{5000} = 2.475\)",
    r"\(KE_{max} = E - \phi\)",
    r"\(eV_s = (2.475 - 2)\) eV",
    r"\(V_s = .475\) V \(= .48\) V"))

q(13, "Moving Charges and Magnetism",
  p(r"A rigid square loop of side 'a' and carrying current \(I_2\) is lying on a horizontal surface near a long current \(I_1\) carrying wire in the same plane as shown in figure. The net force on the loop due to the wire will be -",
    img(13, 5, (500, 950, 720, 1130), "a long vertical wire carrying current I1 upward at the left; to its right a square loop PQRS of side a, with P and S at the top and Q and R at the bottom, the nearest side PQ at distance a from the wire; the current I2 flows from S to P along the top, down along PQ, from Q to R along the bottom and up along RS")),
  opts("zero", r"Repulsive and equal to \(\frac{\mu_0 I_1 I_2}{4\pi}\)", r"Repulsive and equal to \(\frac{\mu_0 I_1 I_2}{2\pi}\)", r"Attractive and equal to \(\frac{\mu_0 I_1 I_2}{3\pi}\)"),
  ["B"],
  p("Force of PQ",
    r"\(F_1 = I_2B_1A\)",
    r"\(= I_2\frac{\mu_0 I_1}{2\pi a}a\)",
    "Force of RS",
    r"\(F_2 = I_2B_2a\)",
    r"\(= I_2\frac{\mu_0 I_1}{2\pi(2a)}a\)",
    r"Net force \(F_1 - F_2\)",
    r"\(= \frac{\mu_0 I_1 I_2}{4\pi}\) (Repulsive)"))

at(6)

q(14, "Units and Measurement",
  p(r"In the density measurement of a cube, the mass and edge length are measured as \((10.00 \pm 0.10)\) kg and \((0.10 \pm 0.01)\) m, respectively. The error in the measurement of density is -"),
  opts(r"\(0.31\ \text{kg/m}^3\)", r"\(0.10\ \text{kg/m}^3\)", r"\(0.01\ \text{kg/m}^3\)", r"\(0.07\ \text{kg/m}^3\)"),
  ALL,
  p(r"\(M = 10 \pm .10\)",
    r"\(\ell = .10 \pm .01\)",
    r"\(\rho = \frac{M}{\ell^3} = \frac{10}{(.1)^3} = 10^4\)",
    r"\(\frac{\Delta\rho}{\rho} = \frac{\Delta M}{M} + \frac{3\Delta\ell}{\ell}\)",
    r"\(= \frac{.10}{10} + \frac{3 \times .01}{.10}\)",
    r"\(= \frac{1}{100} + \frac{3}{10}\)",
    r"\(\frac{\Delta\rho}{\rho} = \frac{31}{100}\)",
    r"\(\frac{\Delta\rho}{\rho} = .31\) This Ans. is not for error in density it is relative error. So (Q) should be Bonus."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets the relative error 0.31, not an error in density)",
  note="The source marks the answer as Bonus. Its solution gets 0.31 as the relative error in density, not the error in density itself, so no option is right. Recorded as BONUS with all four options accepted.")

q(15, "Wave Optics",
  p(r"The figure shows a Young's double slit experimental setup. It is observed that when a thin transparent sheet of thickness t and refractive index \(\mu\) is put in front of one of the slits, the central maximum gets shifted by a distance equal to n fringe widths. If the wavelength of light used is \(\lambda\), t will be :",
    img(15, 6, (510, 925, 720, 1030), "double slit setup: two slits separated by a distance a on the left, a screen on the right at distance D from the slits")),
  opts(r"\(\frac{2nD\lambda}{a(\mu - 1)}\)", r"\(\frac{nD\lambda}{a(\mu - 1)}\)", r"\(\frac{D\lambda}{a(\mu - 1)}\)", r"\(\frac{2D\lambda}{a(\mu - 1)}\)"),
  ALL,
  p(r"Path difference \(\Delta = (\mu - 1)t\)",
    r"\((\mu - 1)t\frac{D}{d} = \frac{n\lambda D}{d}\)",
    r"\(t = \frac{n\lambda}{\mu - 1}\)",
    r"correct ans. Should be \(\frac{n\lambda}{\mu - 1}\)",
    r"NTA has given \(\frac{nD\lambda}{a(\mu - 1)}\), So it should be bonus"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets nλ/(μ−1), which is not among the options; NTA gave option 2)",
  note="The source marks the answer as Bonus. Its solution gets t = nλ/(μ−1), which matches none of the options (NTA gave nDλ/(a(μ−1))). Recorded as BONUS with all four options accepted.")

at(7)

q(16, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer has resistance \(50\ \Omega\) and it indicates full deflection at 4 mA current. A voltmeter is made using this galvanometer and a \(5\ \text{k}\Omega\) resistance. The maximum voltage, that can be measured using this voltmeter, will be close to :"),
  opts("40 V", "10 V", "15 V", "20 V"),
  ["D"],
  p(r"\(V = I_g(G + S)\)",
    r"\(V = 4 \times 10^{-3}(50 + 5000)\)",
    r"\(= 4 \times 10^{-3} \times 5050\)",
    r"\(= 20\) V (approximate)"))

q(17, "Atoms",
  p(r"Taking the wavelength of first Balmer line in hydrogen spectrum (n = 3 to n = 2) as 660 nm, the wavelength of the \(2^{nd}\) Balmer line (n = 4 to n = 2) will be :"),
  opts("889.2 nm", "388.9 nm", "488.9 nm", "642.7 nm"),
  ["C"],
  p(r"\(\frac{1}{\lambda} = R\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\frac{1}{660} = R\left(\frac{1}{2^2} - \frac{1}{3^2}\right) = \frac{5R}{36}\)",
    r"\(\frac{1}{\lambda} = R\left(\frac{1}{2^2} - \frac{1}{4^2}\right) = \frac{3R}{16}\)",
    r"\(\frac{\lambda}{660} = \frac{5/36}{3/16}\)",
    r"\(\lambda = 488.88\)"))

q(18, "Thermodynamics",
  p(r"Following figure shows two processes A and B for a gas. If \(\Delta Q_A\) and \(\Delta Q_B\) are the amount of heat absorbed by the system in two cases, and \(\Delta U_A\) and \(\Delta U_B\) are changes in internal energies, respectively, then :",
    img(18, 7, (550, 810, 680, 915), "P-V diagram with P vertical and V horizontal: two curves A (upper) and B (lower) both go from the initial state i to the final state f, enclosing a lens-shaped region")),
  opts(r"\(\Delta Q_A \gt \Delta Q_B,\ \Delta U_A \gt \Delta U_B\)", r"\(\Delta Q_A \lt \Delta Q_B,\ \Delta U_A \lt \Delta U_B\)",
       r"\(\Delta Q_A \gt \Delta Q_B,\ \Delta U_A = \Delta U_B\)", r"\(\Delta Q_A = \Delta Q_B;\ \Delta U_A = \Delta U_B\)"),
  ["C"],
  p(img(18, 7, (180, 1003, 330, 1115), "the same P-V diagram: curves A (upper) and B (lower) both join the initial state i to the final state f"),
    "Initial & final point are same",
    r"So, \(dU_A = dU_B\)",
    r"\(dW_A \gt dW_B\) (Area)",
    r"So, \(dQ_A \gt dQ_B\) (\(dQ = dU + dW\))"))

q(19, "Mechanical Properties of Fluids",
  p(r"If 'M' is the mass of water that rises in a capillary tube of radius 'r', then mass of water which will rise in a capillary tube of radius '2r' is :"),
  opts("M", "4 M", r"\(\frac{M}{2}\)", "2 M"),
  ["A"],
  p("Height will change with change in radius mass remain same"))

at(8)

q(20, "Current Electricity",
  p("Determine the charge on the capacitor in the following circuit :",
    img(20, 8, (420, 130, 810, 245), "circuit: a 72 V battery on the left; along the top a 6 ohm resistor then a 2 ohm resistor in series; below the junction after the 6 ohm resistor a 4 ohm resistor, and after the 2 ohm resistor a 10 ohm resistor in parallel with a 10 microfarad capacitor on the right")),
  opts(r"\(200\ \mu\text{C}\)", r"\(10\ \mu\text{C}\)", r"\(60\ \mu\text{C}\)", r"\(2\ \mu\text{C}\)"),
  ["A"],
  p(r"Total Resistance \(= 9\)",
    "Total current 8 A",
    img(20, 8, (180, 335, 480, 460), "the same circuit redrawn with currents marked: 8 A from the source, 6 A through the vertical resistor and 2 A through the horizontal resistor to the 10 microfarad capacitor"),
    r"Voltage at \(10\ \Omega = 20\) V",
    r"\(q = CV\)",
    r"\(= 10\ \mu\text{F} \times 20 = 200\ \mu\text{C}\)"))

q(21, "Electromagnetic Induction",
  p(r"The total number of turns and cross-section area in a solenoid is fixed. However, its length L is varied by adjusting the separation between windings. The inductance of solenoid will be proportional to :"),
  opts("L", r"\(L^2\)", r"\(1/L^2\)", r"\(1/L\)"),
  ["D"],
  p(r"\(\phi = NBA = LI\)",
    r"\(N\mu_0 nI\pi r^2 = LI\)",
    r"\(N\mu_0\frac{N}{\ell}\pi r^2 I = LI\)",
    r"\(L \propto \frac{1}{\ell}\)"))

q(22, "Ray Optics and Optical Instruments",
  p("A concave mirror for face viewing has focal length of 0.4 m. The distance at which you hold the mirror from your face in order to see your image upright with a magnification of 5 is :"),
  opts("1.60 m", "0.16 m", "0.32 m", "0.24 m"),
  ["C"],
  p(r"\(m = \frac{f}{f - u} = \frac{-40}{-40 - u}\)",
    r"\(u = -32\) cm"))

q(23, "Electrostatic Potential and Capacitance",
  p(r"A capacitor with capacitance \(5\ \mu\text{F}\) is charged to \(5\ \mu\text{C}\). If the plates are pulled apart to reduce the capacitance to \(2\ \mu\text{F}\), how much work is done?"),
  opts(r"\(3.75 \times 10^{-6}\) J", r"\(6.25 \times 10^{-6}\) J", r"\(2.55 \times 10^{-6}\) J", r"\(2.16 \times 10^{-6}\) J"),
  ["A"],
  p(r"Work \(= U_f - U_i\)",
    r"\(= \frac{q^2}{2C_2} - \frac{q^2}{2C_1}\)",
    r"\(= \frac{(5 \times 10^{-6})^2}{2}\left(\frac{1}{2 \times 10^{-6}} - \frac{1}{5 \times 10^{-6}}\right)\)",
    r"\(= \frac{15}{4} \times 10^{-6}\)",
    r"\(= 3.75 \times 10^{-6}\)"))

at(9)

q(24, "Electrostatic Potential and Capacitance",
  p(r"A system of three charges are placed as shown in the figure :",
    img(24, 9, (180, 140, 478, 230), "a horizontal line with charge +q at the left and charge -q a distance d to its right, and a third charge Q far to the right; the distance D is marked from the midpoint of the +q, -q pair to Q"),
    r"If \(D \gg d\), the potential energy of the system is best given by :"),
  opts(r"\(\frac{1}{4\pi\epsilon_0}\left[+\frac{q^2}{d} + \frac{qQd}{D^2}\right]\)", r"\(\frac{1}{4\pi\epsilon_0}\left[-\frac{q^2}{d} - \frac{qQd}{D^2}\right]\)",
       r"\(\frac{1}{4\pi\epsilon_0}\left[-\frac{q^2}{d} + \frac{2qQd}{D^2}\right]\)", r"\(\frac{1}{4\pi\epsilon_0}\left[-\frac{q^2}{d} - \frac{qQd}{2D^2}\right]\)"),
  ["B"],
  p(img(24, 9, (180, 355, 530, 420), "a horizontal line with +q at the left, -q at distance d from it, and +Q at the right; the distance D is marked from the midpoint of the pair to Q"),
    r"\(u = -\frac{kq^2}{d} - \frac{kQ(qd)}{D^2}\)",
    r"\(= -k\left[\frac{q^2}{d} + \frac{qQd}{D^2}\right]\)"))

q(25, "Current Electricity",
  p("A wire of resistance R is bent to form a square ABCD as shown in the figure. The effective resistance between E and C is : (E is mid-point of arm CD)",
    img(25, 9, (540, 665, 690, 805), "a square wire loop with corners A top left, B top right, C bottom right and D bottom left; E is the midpoint of the bottom side DC")),
  opts(r"\(\frac{3}{4}R\)", r"\(\frac{1}{16}R\)", r"\(\frac{7}{64}R\)", "R"),
  ["C"],
  p(img(25, 9, (185, 905, 375, 1095), "the square loop with each side AB, BC and AD labelled R/4 and each half of the bottom side, DE and EC, labelled R/8; the whole wire is R"),
    r"\(R_{EDABC} = \frac{R}{4} + \frac{R}{4} + \frac{R}{4} + \frac{R}{8} = \frac{7R}{8}\)",
    r"\(R_{EC} = \frac{R}{8}\)",
    r"Effective resistance \(= \frac{\frac{R}{8} \times \frac{7R}{8}}{\frac{R}{8} + \frac{7R}{8}} = \frac{7R}{64}\)"))

at(10)

q(26, "Oscillations",
  p(r"A simple pendulum oscillating in air has period T. The bob of the pendulum is completely immersed in a non-viscous liquid. The density of the liquid is \(\frac{1}{16}\)th of the material of the bob. If the bob is inside liquid all the time, its period of oscillation in this liquid is :"),
  opts(r"\(2T\sqrt{\frac{1}{14}}\)", r"\(2T\sqrt{\frac{1}{10}}\)", r"\(4T\sqrt{\frac{1}{15}}\)", r"\(4T\sqrt{\frac{1}{14}}\)"),
  ["C"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    "When immersed in liquid",
    r"Tension \(\Rightarrow T' = mg - m'g\)",
    r"\(T' = mg\left(1 - \frac{m'}{m}\right)\)",
    r"\(T' = T\left(1 - \frac{Vd_\ell}{Vd_0}\right)\)",
    r"\(T' = T\left(1 - \frac{1}{16}\right)\)",
    r"\(T' = \frac{15T}{16}\)",
    r"\(g' = \frac{15}{16}g\)",
    r"\(\frac{T'}{T} = \sqrt{\frac{16}{15}}\)",
    r"\(T' = \frac{4T}{\sqrt{15}}\)"))

q(27, "Work, Energy and Power",
  p("A body of mass 2 kg makes an elastic collision with a second body at rest and continues to move in the original direction but with one fourth of its original speed. What is the mass of the second body?"),
  opts("1.5 kg", "1.2 kg", "1.0 kg", "1.8 kg"),
  ["B"],
  p(img(27, 10, (180, 1085, 500, 1165), "before: a 2 kg body moving right with speed u towards a body of mass m at rest (u2 = 0); after: the 2 kg body moves right with speed u/4"),
    r"\(V_1 = \frac{2m_2u_2 + u_1(m_1 - m_2)}{m_1 + m_2}\)",
    r"\(\frac{u}{4} = \frac{0 + u(2 - m)}{2 + m}\)",
    r"\(2 + m = 8 - 4m\)",
    r"\(5m = 6\)",
    r"\(m = 1.2\) kg"))

at(11)

q(28, "Electromagnetic Waves",
  p(r"A signal \(A\cos\omega t\) is transmitted using \(v_0\sin\omega_0 t\) as carrier wave. The correct amplitude modulated (AM) signal is :"),
  opts(r"\(v_0\sin[\omega_0(1 + 0.01A\sin\omega t)t]\)", r"\(v_0\sin\omega_0 t + A\cos\omega t\)",
       r"\(v_0\sin\omega_0 t + \frac{A}{2}\sin(\omega_0 - \omega)t + \frac{A}{2}\sin(\omega_0 + \omega)t\)", r"\((v_0 + A)\cos\omega t\sin\omega_0 t\)"),
  ["C"],
  p("According to standard result is should be",
    r"\(= A_C\sin\omega_C t + \frac{\mu A_C}{2}\sin(\omega_0 - \omega)t + \frac{\mu A}{2}\sin(\omega_0 + \omega)t\)",
    img(28, 11, (185, 390, 500, 547), "frequency spectrum: amplitude on the vertical axis with the carrier amplitude A_C marked, and on the horizontal axis a tall dashed line at the carrier frequency omega_0 with two short lines of height mu A_c/2 on either side, at omega_C minus omega_n and omega_C plus omega_n"),
    "So, Ans. [3]"))

q(29, "Motion in a Straight Line",
  p("A ball is thrown vertically up (taken as + z-axis) from the ground. The correct momentum-height (p-h) diagram is :"),
  opts(img(29, 11, (215, 638, 325, 740), "p-h axes with a triangle-like path of two straight lines meeting at a point on the positive h-axis, one from positive p on the p-axis and one from negative p; the arrow on the upper line points back up toward the p-axis and the arrow on the lower line points away from the p-axis toward the h-axis"),
       img(29, 11, (470, 638, 580, 740), "p-h axes with a triangle-like path of two straight lines meeting at a point on the positive h-axis, one from positive p on the p-axis and one from negative p; the arrow on the upper line points down toward the h-axis and the arrow on the lower line points back toward the p-axis"),
       img(29, 11, (730, 638, 840, 740), "p-h axes with a semi-elliptical curve from positive p on the p-axis, bulging right to a point on the h-axis and back to negative p; the arrow on the upper arc points up toward the p-axis and the arrow on the lower arc points away from the p-axis"),
       img(29, 11, (980, 638, 1090, 740), "p-h axes with a semi-elliptical curve from positive p on the p-axis, bulging right to a point on the h-axis and back to negative p; the arrow on the upper arc points down toward the h-axis and the arrow on the lower arc points back toward the p-axis")),
  ["D"],
  p(r"When thrown upward, (h = 0) \(V \rightarrow\) max",
    r"\(V^2 = u^2 + 2as\)",
    r"\(V^2 = u^2 - 2gh\) (Parabola)",
    r"When downward (\(h \rightarrow\) max, \(V \rightarrow 0\))",
    img(29, 11, (180, 855, 290, 940), "p-h axes with a semi-elliptical curve from positive p on the p-axis, bulging right to a point on the h-axis and back to negative p; the arrows point down along the upper arc and back toward the p-axis along the lower arc")))

q(30, "Waves",
  p(r"A string is clamped at both the ends and it is vibrating in its \(4^{th}\) harmonic. The equation of the stationary wave is \(Y = 0.3\sin(0.157x)\cos(200\pi t)\). The length of the string is : (All quantities are in SI units.)"),
  opts("40 m", "80 m", "20 m", "60 m"),
  ["B"],
  p(r"\(y = a\sin(.157x)\cos(200\pi t)\)",
    r"\(\frac{2\pi}{\lambda} = .157\)",
    r"\(\lambda = 40\)",
    r"\(4^{th}\) harmonic real",
    r"\(\ell = 4\frac{\lambda}{2}\)",
    r"\(\ell = 2\lambda\)",
    r"\(= 80\) m"))

paper.save()
