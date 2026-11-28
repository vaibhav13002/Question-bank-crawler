"""23 Jan 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Thermodynamics",
  p("Using the given P-V diagram, the work done by an ideal gas along the path ABCD is :",
    img(26, 2, (405, 205, 785, 468), "P-V diagram: A(2V0, P0) to B(3V0, P0) to C(3V0, 2P0) to D(V0, 2P0)")),
  opts(r"\(4P_0V_0\)", r"\(3P_0V_0\)", r"\(-4P_0V_0\)", r"\(-3P_0V_0\)"),
  ["D"],
  p(r"\(W = W_{AB} + W_{BC} + W_{CD}\)",
    r"\(= P_0V_0 + 0 + 2V_0(-P_0) \times 2\)",
    r"\(= -3P_0V_0\)"))

q(27, "System of Particles and Rotational Motion",
  p(r"A circular disk of radius R meter and mass M kg is rotating around the axis perpendicular to the disk. An external torque is applied to the disk such that \(\theta(t) = 5t^2 - 8t\), where \(\theta(t)\) is the angular position of the rotating disc as a function to time t.",
    "How much power is delivered by the applied torque, when t = 2 s ?"),
  opts(r"\(60MR^2\)", r"\(72MR^2\)", r"\(108MR^2\)", r"\(8MR^2\)"),
  ["A"],
  p(r"\(\theta = 5t^2 - 8t\)",
    r"\(\omega = \frac{d\theta}{dt} = 10t - 8\)",
    r"\(\alpha = 10\)",
    r"Power \((P) = \tau \times \omega\)",
    r"\(\tau = I\alpha = \frac{1}{2}mR^2 \times 10\)",
    r"at \(t = 2\), \(\omega = 10 \times 2 - 8 = 12\)",
    r"\(P = 5mR^2 \times 12 = 60mR^2\)"))

q(28, "Electric Charges and Fields",
  p(r"Two point charges \(-4\ \mu\text{C}\) and \(4\ \mu\text{C}\), constituting an electric dipole, are placed at \((-9, 0, 0)\) cm and \((9, 0, 0)\) cm in a uniform electric field of strength \(10^4\) N C\(^{-1}\). The work done on the dipole in rotating it from the equilibrium through \(180^\circ\) is :"),
  opts("12.4 mJ", "16.4 mJ", "18.4 mJ", "14.4 mJ"),
  ["D"],
  p(r"\(W = U_2 - U_1\)",
    r"\(\theta_1 = 0^\circ\), \(\theta_2 = 180^\circ\)",
    r"\(U = -pE\cos\theta\)",
    r"so \(W = 2pE = 2(q \times \ell) \times E\)",
    r"\(= 2 \times 4 \times 10^{-6} \times 18 \times 10^{-2} \times 10^4\) J",
    r"\(W = 14.4\) mJ"))

at(3)

q(29, "Motion in a Plane",
  p(r"A ball having kinetic energy KE, is projected at an angle of \(60^\circ\) from the horizontal. What will be the kinetic energy of ball at the highest point of its flight ?"),
  opts(r"\(\frac{(KE)}{16}\)", r"\(\frac{(KE)}{4}\)", r"\(\frac{(KE)}{8}\)", r"\(\frac{(KE)}{2}\)"),
  ["B"],
  p(r"Velocity at maximum height \(= u\cos 60^\circ = u \times \frac{1}{2}\)",
    r"\(KE \propto u^2\)",
    r"\(KE_2 = \frac{KE}{4}\)"))

q(30, "Ray Optics and Optical Instruments",
  p(r"The refractive index of the material of a glass prism is \(\sqrt{3}\). The angle of minimum deviation is equal to the angle of the prism. What is the angle of the prism ?"),
  opts(r"\(50^\circ\)", r"\(60^\circ\)", r"\(58^\circ\)", r"\(48^\circ\)"),
  ["B"],
  p(r"\(\mu = \sqrt{3}\), \(\delta_{\min} = A\)",
    r"At \(\delta_{\min}\): \(\mu = \frac{\sin\frac{A + \delta_{\min}}{2}}{\sin\frac{A}{2}}\)",
    r"\(\sqrt{3} = \frac{\sin\frac{2A}{2}}{\sin\frac{A}{2}} = 2\cos\frac{A}{2}\)",
    r"\(\cos\frac{A}{2} = \frac{\sqrt{3}}{2} = \cos 30^\circ\)",
    r"\(A = 60^\circ\)"))

q(31, "Units and Measurement",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    r"<tr><td>(A)</td><td>Permeability of free space</td><td>(I)</td><td>\([ML^2T^{-2}]\)</td></tr>"
    r"<tr><td>(B)</td><td>Magnetic field</td><td>(II)</td><td>\([MT^{-2}A^{-1}]\)</td></tr>"
    r"<tr><td>(C)</td><td>Magnetic moment</td><td>(III)</td><td>\([MLT^{-2}A^{-2}]\)</td></tr>"
    r"<tr><td>(D)</td><td>Torsional constant</td><td>(IV)</td><td>\([L^2A]\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(IV), (B)-(III), (C)-(I), (D)-(II)", "(A)-(III), (B)-(II), (C)-(IV), (D)-(I)",
       "(A)-(II), (B)-(I), (C)-(III), (D)-(IV)", "(A)-(I), (B)-(IV), (C)-(II), (D)-(III)"),
  ["B"],
  p(r"\(F = qVB\)",
    r"\(B = \frac{F}{qV} = \frac{MLT^{-2}}{AT \times LT^{-1}}\)",
    r"\(B = MT^{-2}A^{-1}\)",
    r"\(B = \frac{\mu_0 i}{2r}\)",
    r"\(\mu_0 = \frac{B \times 2r}{i} = \frac{MT^{-2}A^{-1} \times L}{A}\)",
    r"\(\mu_0 = MLT^{-2}A^{-2}\)",
    r"\(M = iNA = A \times 1 \times L^2\)",
    r"\(M = AL^2\)",
    r"\(\tau = C\theta\)",
    r"\(ML^2T^{-2} = C \times 1\)",
    r"\(C = ML^2T^{-2}\)"))

at(4)

q(32, "Mechanical Properties of Fluids",
  p(r"Water flows in a horizontal pipe whose one end is closed with a valve. The reading of the pressure gauge attached to the pipe is \(P_1\). The reading of the pressure gauge falls to \(P_2\) when the valve is opened. The speed of water flowing in the pipe is proportional to :"),
  opts(r"\((P_1 - P_2)^4\)", r"\((P_1 - P_2)^2\)", r"\(P_1 - P_2\)", r"\(\sqrt{P_1 - P_2}\)"),
  ["D"],
  p(r"When valve close speed \((v_1 = 0)\)",
    "by Bernoulli's equation",
    r"\(P_1 + 0 = P_2 + \frac{1}{2}\rho V_2^2\)",
    r"\(V_2 = \sqrt{\frac{2(P_1 - P_2)}{\rho}}\)",
    r"\(V_2 \propto \sqrt{(P_1 - P_2)}\)"))

q(33, "Dual Nature of Radiation and Matter",
  p("In photoelectric effect an em-wave is incident on a metal surface and electrons are ejected from the surface. If the work function of the metal is 2.14 eV and stopping potential is 2V, what is the wavelength of the em-wave ?",
    "(Given hc = 1242 eVnm where h is the Planck's constant and c is the speed of light in vacuum.)"),
  opts("400 nm", "600 nm", "200 nm", "300 nm"),
  ["D"],
  p(r"\(\phi = 2.14\) eV, \(V_s = 2\) V",
    "By Einstein equation",
    r"\(eV_s = E - \phi\)",
    r"\(2 = E - 2.14\)",
    r"\(E = 4.14\) eV",
    r"\(\lambda = \frac{12400}{E(\text{in eV})}\) Å \(= \frac{12400}{4.14}\) Å",
    r"\(= 3000\) Å \(= 300\) nm"))

at(5)

q(34, "Ray Optics and Optical Instruments",
  p(r"A concave mirror of focal length f in air is dipped in a liquid of refractive index \(\mu\). Its focal length in the liquid will be :"),
  opts(r"\(\frac{f}{(\mu - 1)}\)", r"\(\frac{f}{\mu}\)", "f", r"\(\mu f\)"),
  ["C"],
  p("Focal length of mirror does not depend on medium, so no change in focal length."))

q(35, "Waves",
  p("The equation of a transverse wave travelling along a string is",
    r"\(y(x, t) = 4.0\sin[20 \times 10^{-3}x + 600t]\) mm, where x is in mm and t is in second. The velocity of the wave is:"),
  opts(r"\(-30\) m/s", r"\(+30\) m/s", r"\(-60\) m/s", r"\(+60\) m/s"),
  ["A"],
  p(r"\(K = 20 \times 10^{-3}\ (\text{mm})^{-1} = 20 \times 10^{-3}\ (10^{-3}\ \text{m})^{-1}\)",
    r"\(\frac{\omega}{v} = 20\ (\text{m}^{-1})\)",
    r"\(\omega = 600\)",
    "wave travels in negative direction",
    r"so velocity of wave is \(-30\) m/s"),
  note="The source's working prints ω/v = 200 m⁻¹; k = 20 × 10⁻³ mm⁻¹ = 20 m⁻¹ (corrected above), which gives v = 600/20 = 30 m/s as the answer states.")

q(36, "Moving Charges and Magnetism",
  p(r"A galvanometer having a coil of resistance \(30\ \Omega\) need 20 mA of current for full-scale deflection. If a maximum current of 3 A is to be measured using this galvanometer, the resistance of the shunt to be added to the galvanometer should be \(\frac{30}{X}\ \Omega\), where X is :"),
  opts("447", "149", "596", "298"),
  ["B"],
  p(r"\(i_g R_g = (I - I_g) \times s\)",
    r"\(s = \frac{i_g R_g}{I - I_g}\)",
    r"\(i_g = 20\) mA \(= 20 \times 10^{-3}\) A, \(R_g = 30\), \(I = 3\) A",
    r"\(s = \frac{20 \times 10^{-3} \times 30}{3 - 20 \times 10^{-3}}\)",
    r"\(s \approx 150\)",
    r"\(s = 149\)"),
  note="The working's last lines (s ≈ 150, s = 149) are wrong as written: s = 0.6/2.98 = 30/149 Ω, so X = 149 (the answer is right).")

q(37, "Electrostatic Potential and Capacitance",
  p(r"Two charges \(7\ \mu\text{C}\) and \(-4\ \mu\text{C}\) are placed at \((-7\ \text{cm}, 0, 0)\) and \((7\ \text{cm}, 0, 0)\) respectively. Given, \(\epsilon_0 = 8.85 \times 10^{-12}\) C\(^2\) N\(^{-1}\) m\(^{-2}\), the electrostatic potential energy of the charge configuration is :"),
  opts(r"\(-2.0\) J", r"\(-1.8\) J", r"\(-1.2\) J", r"\(-1.5\) J"),
  ["B"],
  p(r"\(U = \frac{Kq_1q_2}{r}\)",
    r"\(= \frac{9 \times 10^9 \times 7 \times 10^{-6} \times (-4 \times 10^{-6})}{(7 + 7) \times 10^{-2}} = -1.8\) J"))

q(38, "Thermodynamics",
  p(r"Water of mass m gram is slowly heated to increase the temperature from \(T_1\) to \(T_2\). The change in entropy of the water, given specific heat of water is 1 Jkg\(^{-1}\) K\(^{-1}\), is :"),
  opts(r"\(m(T_2 - T_1)\)", r"\(m\ln\left(\frac{T_2}{T_1}\right)\)", "zero", r"\(m\ln\left(\frac{T_1}{T_2}\right)\)"),
  ["B"],
  p(r"\(\Delta S = \int\frac{dQ}{T}\)",
    r"\(\int\frac{ms\,dT}{T} = m \times s\ln\frac{T_2}{T_1}\)",
    r"\(s = 1\) (given)",
    r"\(\Delta S = m\ln\frac{T_2}{T_1}\)"))

at(6)

q(39, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("What is the current through the battery in the circuit shown below ?",
    img(39, 6, (430, 362, 770, 625), "5 V battery connected across two parallel branches, each an ideal diode in series with a 20 Ω resistor")),
  opts("0.5 A", "0.25 A", "1.5 A", "1.0 A"),
  ["A"],
  p("Both ideal diodes are in forward biasing.",
    "So resistance of diode is zero",
    r"\(R_{eq} = \frac{20}{2} = 10\)",
    r"\(i = \frac{V}{R_{eq}} = \frac{5}{10} = 0.5\) A"))

q(40, "Wave Optics",
  p("The width of one of the two slits in Young's double slit experiment is d while that of the other slit is xd. If the ratio of the maximum to the minimum intensity in the interference pattern on the screen is 9 : 4 then what is the value of x ?",
    "(Assume that the field strength varies according to the slit width.)"),
  opts("4", "5", "2", "3"),
  ["B"],
  p("<strong>Case-I</strong>",
    "we assume width change and height change is same proportion.",
    r"so intensity \((I) \propto w^2\)",
    r"\(\frac{I_2}{I_1} = \left(\frac{xd}{d}\right)^2 = x^2\)",
    r"\(\frac{I_{\max}}{I_{\min}} = \left(\frac{\sqrt{I_1} + \sqrt{I_2}}{\sqrt{I_1} - \sqrt{I_2}}\right)^2 = \frac{9}{4}\)",
    r"\(\Rightarrow \frac{x + 1}{x - 1} = \frac{3}{2}\)",
    r"\(\Rightarrow 2x + 2 = 3x - 3\)",
    r"\(x = 5\)",
    "<strong>Case-II</strong>",
    "We assume no change in height (or length) of slit",
    r"\(I \propto w\)",
    r"\(\frac{I_2}{I_1} = \frac{dx}{d} = x\)",
    r"\(x = \sqrt{5}\)"))

at(7)

q(41, "Gravitation",
  p("If a satellite orbiting the Earth is 9 times closer to the Earth than the Moon, what is the time period of rotation of the satellite? Given rotational time period of Moon = 27 days and gravitational attraction between the satellite and the moon is neglected."),
  opts("3 days", "1 day", "81 days", "27 days"),
  ["B"],
  p(r"\(T_1 = 27\), \(T_2 = ?\)",
    r"\(r_2 = \frac{r_1}{9}\)",
    "By Kepler's Law",
    r"\(T \propto r^{3/2}\)",
    r"\(\frac{T_2}{T_1} = \left(\frac{r_2}{r_1}\right)^{3/2}\), \(\frac{T_2}{27} = \left(\frac{1}{9}\right)^{3/2} = \frac{1}{27}\)",
    r"\(T_2 = 1\) day"))

q(42, "Mechanical Properties of Solids",
  p(r"A massless spring gets elongated by amount \(x_1\) under a tension of 5N. Its elongation is \(x_2\) under the tension of 7N. For the elongation of \((5x_1 - 2x_2)\), the tension in the spring will be :"),
  opts("39 N", "15 N", "11 N", "20 N"),
  ["C"],
  p(r"\(F = Kx\)",
    r"\(5 = Kx_1\)",
    r"\(7 = Kx_2\)",
    r"\(F = K(5x_1 - 2x_2) = 5 \times 5 - 2 \times 7 = 25 - 14\)",
    r"\(F = 11\) N"))

q(43, "Units and Measurement",
  p(r"The energy of a system is given as \(E(t) = \alpha^3 e^{-\beta t}\), where t is the time and \(\beta = 0.3\ \text{s}^{-1}\). The errors in the measurement of \(\alpha\) and t are 1.2% and 1.6%, respectively. At t = 5 s, maximum percentage error in the energy is :"),
  opts("11.6%", "6%", "4%", "8.4%"),
  ["B"],
  p(r"\(E = \alpha^3 e^{-\beta t}\)",
    r"\(\ln E = 3\ln\alpha - \beta t\)",
    r"\(\frac{\Delta E}{E} \times 100 = 3\frac{\Delta\alpha}{\alpha} \times 100 - \beta \times \Delta t \times 100\)",
    r"\(\%E = 3(\%\alpha) + |-\beta\Delta t \times 100|\)",
    r"\(\%\alpha = 1.2\), \(\beta = 0.3\)",
    r"\(\%t = 1.6 = \frac{\Delta t}{t} \times 100\), \(t = 5\)",
    r"\(\Delta t \times 100 = 1.6 \times 5\)",
    r"\(\%E = 3 \times 1.2 + 1.6 \times 5 \times 0.3 = 3.6 + 2.4\)",
    r"\(\%E = 6\%\)"))

at(8)

q(44, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 20 MHz travels in free space along the +x direction. At a particular point in space and time, the electric field vector of the wave is \(E_y = 9.3\) Vm\(^{-1}\). Then, the magnetic field vector of the wave at that point is :"),
  opts(r"\(B_z = 6.2 \times 10^{-8}\) T", r"\(B_z = 9.3 \times 10^{-8}\) T",
       r"\(B_z = 3.1 \times 10^{-8}\) T", r"\(B_z = 1.55 \times 10^{-8}\) T"),
  ["C"],
  p(r"\(E = vB\)",
    r"\(9.3 = 3 \times 10^8 \times B\)",
    r"\(B = 3.1 \times 10^{-8}\)"))

q(45, "Nuclei",
  p("Given below are two statements. One is labelled as Assertion (A) and other is labelled as Reason (R).",
    "<strong>Assertion (A) :</strong> The binding energy per nucleon is found to be practically independent of the atomic number A, for nuclei with mass numbers between 30 and 170.",
    "<strong>Reason (R) :</strong> Nuclear force is along range.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("(A) is false but (R) is true", "both (A) and (R) are true but (R) is NOT the correct explanation of (A)",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is true but (R) is false"),
  ["D"],
  p(img(45, 8, (180, 610, 530, 825), "binding energy per nucleon versus mass number A, nearly flat between A = 30 and A = 170"),
    r"\(\frac{BE}{A}\) are almost same in A = 30 to A = 170",
    "So Assertion true.",
    r"Nuclear forces are short range \((10^{-15}\ \text{m})\) forces so Reason false."),
  status="NEEDS_REVIEW",
  note="The Reason is printed as 'Nuclear force is along range' (i.e. long range), which makes (R) false and gives option 4. If the original paper's Reason reads 'Nuclear force is short range', (R) would be true and the answer would change; check against NTA's paper and key.")

q(46, "Alternating Current",
  p(r"In a series LCR circuit, a resistor of \(300\ \Omega\), a capacitor of 25 nF and an inductor of 100 mH are used. For maximum current in the circuit, the angular frequency of the ac source is ______ \(\times 10^4\) radians s\(^{-1}\)."),
  [], {"value": 2, "tolerance": 0},
  p(r"Current maximum at resonant frequency \((\omega_0)\)",
    r"\(\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{25 \times 10^{-9} \times 100 \times 10^{-3}}}\)",
    r"\(\omega_0 = 2 \times 10^4\)"))

q(47, "Mechanical Properties of Fluids",
  p(r"An air bubble of radius 1.0 mm is observed at a depth of 20 cm below the free surface of a liquid having surface tension 0.095 J/m\(^2\) and density \(10^3\) kg/m\(^3\). The difference between pressure inside the bubble and atmospheric pressure is ______ N/m\(^2\). (Take g = 10 m/s\(^2\))"),
  [], {"value": 2190, "tolerance": 0},
  p(r"\(\Delta P = h\rho g + \frac{2S}{r}\)",
    r"\(= 0.2 \times 10^3 \times 10 + \frac{2 \times 0.095}{10^{-3}}\)",
    r"\(\Delta P = 2190\)"))

at(9)

q(48, "Electromagnetic Waves",
  p(r"A time varying potential difference is applied between the plates of a parallel plate capacitor of capacitance \(2.5\ \mu\text{F}\). The dielectric constant of the medium between the capacitor plates is 1. It produces an instantaneous displacement current of 0.25 mA in the intervening space between the capacitor plates, the magnitude of the rate of change of the potential difference will be ______ Vs\(^{-1}\)."),
  [], {"value": 100, "tolerance": 0},
  p(r"\(V = \frac{q}{C}\)",
    r"\(\frac{dV}{dt} = \frac{1}{C} \times \frac{dq}{dt} = \frac{i}{C}\)",
    r"\(= \frac{0.25 \times 10^{-3}}{2.5 \times 10^{-6}} = 100\)"))

q(49, "Gravitation",
  p(r"A satellite of mass \(\frac{M}{2}\) is revolving around earth in a circular orbit at a height of \(\frac{R}{3}\) from earth surface. The angular momentum of the satellite is \(M\sqrt{\frac{GMR}{x}}\). The value of x is ______, where M and R are the mass and radius of earth, respectively.",
    "(G is the gravitational constant)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(L = mV_0r\)",
    r"\(m = \frac{M}{2}\)",
    r"\(V_0 = \sqrt{\frac{GM}{r}}\)",
    r"\(r = R + \frac{R}{3} = \frac{4R}{3}\)",
    r"\(L = \frac{M}{2} \times \sqrt{\frac{GM \times 3}{4R}} \times \frac{4R}{3} = M\sqrt{\frac{GMR}{x}}\)",
    r"\(x = 3\)"))

at(10)

q(50, "Current Electricity",
  p(r"At steady state the charge on the capacitor, as shown in the circuit below, is ______ \(\mu\text{C}\).",
    img(50, 10, (435, 148, 755, 410), "8 μF capacitor across the 10 Ω resistor, in series with 15 Ω, connected to a 5 V battery")),
  [], {"value": 16, "tolerance": 0},
  p("In steady state capacitor behaves as open circuit",
    r"\(R_{eq} = 10 + 15 = 25\ \Omega\)",
    r"\(i = \frac{V}{R_{eq}} = \frac{5}{25} = \frac{1}{5}\) A",
    r"\(V_C = i \times R = \frac{1}{5} \times 10 = 2\)",
    r"\(q = CV = 8 \times 2 = 16\ \mu\text{C}\)"))


paper.save()
