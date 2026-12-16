"""AIPMT / CBSE PMT 2007 Screening (Preliminary), Physics (Q1 - Q50 as printed), from the easybiologyclass solved paper (printed answers and hints)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

OLD = "Syllabus: {} (not in the NEET 2026 syllabus)"

at(2)

q(1, "Alternating Current",
  p(r"The primary and secondary coil of a transformer have 50 and 1500 turns respectively. If the magnetic flux \(\phi\) linked with the primary coil is given by \(\phi = \phi_0 + 4t\), where \(\phi\) is in webers, t is time in seconds and \(\phi_0\) is a constant, the output voltage across the secondary coil is"),
  opts("120 volts", "220 volts", "30 volts", "90 volts"),
  ["A"],
  p(r"\(\frac{V_s}{V_p} = \frac{N_s}{N_p}\), where \(N_s = 1500\) and \(N_p = 50\)",
    r"\(V_p = \frac{d\phi}{dt} = \frac{d}{dt}(\phi_0 + 4t) = 4\)",
    r"\(\Rightarrow V_s = \frac{1500}{50} \times 4 = 120\) V"))

q(2, "Moving Charges and Magnetism",
  p("A beam of electron passes undeflected through mutually perpendicular electric and magnetic fields. If the electric field is switched off, and the same magnetic field is maintained, the electrons move"),
  opts("in a circular orbit", "along a parabolic path", "along a straight line", "in an elliptical orbit."),
  ["A"],
  p("If the electric field is switched off, and the same magnetic field is maintained, the electrons move in a circular orbit and electron will travel a magnetic field \\(\\perp\\) to its velocity."))

q(3, "Motion in a Straight Line",
  p(r"The position x of a particle with respect to time t along x-axis is given by \(x = 9t^2 - t^3\) where x is in metres and t in second. What will be the position of this particle when it achieves maximum speed along the +ve x direction?"),
  opts("54 m", "81 m", "24 m", "32 m."),
  ["A"],
  p(r"Speed \(v = \frac{dx}{dt} = \frac{d}{dt}(9t^2 - t^3) = 18t - 3t^2\)",
    r"For maximum speed \(\frac{dv}{dt} = 0 \Rightarrow 18 - 6t = 0 \Rightarrow t = 3\)",
    r"\(\Rightarrow x_{max} = 81 - 27 = 54\)"))

q(4, "Motion in a Plane",
  p(r"A particle starting from the origin (0, 0) moves in a straight line in the (x, y) plane. Its coordinates at a later time are \((\sqrt{3}, 3)\). The path of the particle makes with the x-axis an angle of"),
  opts(r"\(45^\circ\)", r"\(60^\circ\)", r"\(0^\circ\)", r"\(30^\circ\)"),
  ["B"],
  p(r"Let \(\theta\) be the angle which the particle makes with x axis.",
    r"\(\tan\theta = \frac{3}{\sqrt{3}} = \sqrt{3}\)",
    r"\(\Rightarrow \theta = \tan^{-1}(\sqrt{3}) = 60^\circ\)"))

q(5, "Motion in a Straight Line",
  p(r"A car moves from X to Y with a uniform speed \(v_u\) and returns to Y with a uniform speed \(v_d\). The average speed for this round trip is"),
  opts(r"\(\sqrt{v_u v_d}\)", r"\(\frac{v_d v_u}{v_d + v_u}\)", r"\(\frac{v_u + v_d}{2}\)", r"\(\frac{2 v_d v_u}{v_d + v_u}\)"),
  ["D"],
  p(r"Average speed \(= \frac{\text{total distance travelled}}{\text{total time taken}}\)",
    r"Let s be the distance from X to Y.",
    r"Average speed \(= \frac{s + s}{t_1 + t_2} = \frac{2s}{\frac{s}{v_u} + \frac{s}{v_d}} = \frac{2 v_u v_d}{v_d + v_u}\)"))

q(6, "Nuclei",
  p(r"Two radioactive substances A and B have decay constants \(5\lambda\) and \(\lambda\) respectively. At t = 0 they have the same number of nuclei. The ratio of number of nuclei of A to those of B will be \((1/e)^2\) after a time interval"),
  opts(r"\(4\lambda\)", r"\(2\lambda\)", r"\(\frac{1}{2\lambda}\)", r"\(\frac{1}{4\lambda}\)"),
  ["C"],
  p(r"\(\lambda_A = 5\lambda\) and \(\lambda_B = \lambda\). At t = 0, \((N_0)_A = (N_0)_B\).",
    r"Given \(\frac{N_A}{N_B} = \left(\frac{1}{e}\right)^2\).",
    r"\(\frac{N}{N_0} = e^{-\lambda t}\), so \(\frac{N_A}{(N_0)_A} = e^{-\lambda_A t}\) and \(\frac{N_B}{(N_0)_B} = e^{-\lambda_B t}\).",
    r"\(\frac{N_A}{N_B} = e^{-(5\lambda - \lambda)t} \Rightarrow \left(\frac{1}{e}\right)^2 = e^{-4\lambda t} = \left(\frac{1}{e}\right)^{4\lambda t}\)",
    r"\(\Rightarrow 4\lambda t = 2 \therefore t = \frac{1}{2\lambda}\)"))

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the following circuit, the output Y for all possible inputs A and B is expressed by the truth table",
    img(7, 2, (625, 430, 1000, 525), "two NOR gates in series: inputs A and B feed the first gate, whose output feeds the second gate (with its two inputs joined), giving output Y")),
  opts(r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>",
       r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>",
       r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
       r"<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>"),
  ["C"],
  p(r"\(Y' = \overline{A + B}\)",
    r"\(Y = \overline{\overline{A + B}} = A + B\)",
    "Therefore the truth table is that of an OR gate: Y = 0 for A = B = 0 and Y = 1 otherwise."))

q(8, "Nuclei",
  p(r"In a radioactive decay process, the negatively charged emitted \(\beta\)-particles are"),
  opts("the electrons produced as a result of the decay of neutrons inside the nucleus",
       "the electrons produced as a result of collisions between atoms",
       "the electrons orbiting around the nucleus",
       "the electrons present inside the nucleus."),
  ["A"],
  p(r"In beta minus decay (\(\beta^-\)), a neutron is transformed into a proton, and an electron is emitted from the nucleus along with antineutrino.",
    r"\(n = p + e^- + \bar{\nu}\)"))

q(9, "Oscillations",
  p("The phase difference between the instantaneous velocity and acceleration of a particle executing simple harmonic motion is"),
  opts(r"\(\pi\)", r"\(0.707\pi\)", "zero", r"\(0.5\pi\)"),
  ["D"],
  p(r"Let \(y = A\sin\omega t\)",
    r"\(v_{inst} = \frac{dy}{dt} = A\omega\cos\omega t = A\omega\sin(\omega t + \pi/2)\)",
    r"Acceleration \(= -A\omega^2\sin\omega t = A\omega^2\sin(\pi + \omega t)\)",
    r"\(\therefore \phi = \frac{\pi}{2} = 0.5\pi\)"))

q(10, "Moving Charges and Magnetism",
  p(r"In a mass spectrometer used for measuring the masses of ions, the ions are initially accelerated by an electric potential V and then made to describe a semicircular path of radius R using a magnetic field B. If V and B are kept constant, the ratio \(\left(\frac{\text{charge on the ion}}{\text{mass of the ion}}\right)\) will be proportional to"),
  opts(r"\(1/R^2\)", r"\(R^2\)", "R", "1/R"),
  ["A"],
  p(r"In mass spectrometer, when ions are accelerated through potential V: \(\frac{1}{2}mv^2 = qV\) ...(i)",
    r"As the magnetic field curves the path of the ions in a semicircular orbit, \(Bqv = \frac{mv^2}{R} \Rightarrow v = \frac{BqR}{m}\) ...(ii)",
    r"Substituting (ii) in (i): \(\frac{1}{2}m\left[\frac{BqR}{m}\right]^2 = qV\) or \(\frac{q}{m} = \frac{2V}{B^2R^2}\)",
    r"Since V and B are constants, \(\therefore \frac{q}{m} \propto \frac{1}{R^2}\)"))

q(11, "System of Particles and Rotational Motion",
  p(r"A wheel has angular acceleration of 3.0 rad/sec<sup>2</sup> and an initial angular speed of 2.00 rad/sec. In a time of 2 sec it has rotated through an angle (in radian) of"),
  opts("10", "12", "4", "6"),
  ["A"],
  p(r"\(\theta = \omega_0 t + \frac{1}{2}\alpha t^2 = 2 \times 2 + \frac{1}{2} \times 3(2)^2 = 4 + 6 = 10\) rad"))

at(3)

q(12, "Electric Charges and Fields",
  p(r"A hollow cylinder has a charge q coulomb within it. If \(\phi\) is the electric flux in units of voltmeter associated with the curved surface B, the flux linked with the plane surface A in units of voltmeter will be",
    img(12, 3, (270, 465, 495, 570), "a hollow closed cylinder with plane end faces A and C and curved surface B")),
  opts(r"\(\frac{q}{2\varepsilon_0}\)", r"\(\frac{\phi}{3}\)", r"\(\frac{q}{\varepsilon_0} - \phi\)", r"\(\frac{1}{2}\left(\frac{q}{\varepsilon_0} - \phi\right)\)"),
  ["D"],
  p(r"\(\phi_{total} = \phi_A + \phi_B + \phi_C = \frac{q}{\varepsilon_0}\), where q is the total charge.",
    r"The flux associated with the curved surface B is \(\phi = \phi_B\). Let the flux linked with the plane surfaces A and C be \(\phi_A = \phi_C = \phi'\).",
    r"Therefore, \(\frac{q}{\varepsilon_0} = 2\phi' + \phi_B = 2\phi' + \phi\)",
    r"\(\Rightarrow \phi' = \frac{1}{2}\left(\frac{q}{\varepsilon_0} - \phi\right)\)"))

q(13, "Ray Optics and Optical Instruments",
  p(r"The frequency of a light wave in a material is \(2 \times 10^{14}\) Hz and wavelength is 5000 \(\mathrm{\AA}\). The refractive index of material will be"),
  opts("1.50", "3.00", "1.33", "1.40"),
  ["B"],
  p(r"By using \(v = n\lambda\), where \(n = 2 \times 10^{14}\) Hz and \(\lambda = 5000\,\mathrm{\AA} = 5000 \times 10^{-10}\) m,",
    r"\(v = 2 \times 10^{14} \times 5000 \times 10^{-10} = 10^8\) m/s",
    r"Refractive index of the material, \(\mu = c/v = \frac{3 \times 10^8}{10^8} = 3\)"))

q(14, "Nuclei",
  p(r"A nucleus \({}^A_Z X\) has mass represented by M(A, Z). If \(M_p\) and \(M_n\) denote the mass of proton and neutron respectively and B.E. the binding energy in MeV, then"),
  opts(r"\(B.E. = [ZM_p + (A - Z)M_n - M(A, Z)]c^2\)",
       r"\(B.E. = [ZM_p + ZM_n - M(A, Z)]c^2\)",
       r"\(B.E. = M(A, Z) - ZM_p - (A - Z)M_n\)",
       r"\(B.E. = [M(A, Z) - ZM_p - (A - Z)M_n]c^2\)"),
  ["A"],
  p(r"The difference in mass of a nucleus and its constituents, \(\Delta m\), is called the mass defect and is given by",
    r"\(\Delta M = [ZM_p + (A - Z)M_n] - M\)",
    r"and binding energy \(= \Delta M c^2 = [\{ZM_p + (A - Z)M_n\} - M]c^2\)"))

q(15, "Current Electricity",
  p("The total power dissipated in watts in the circuit shown here is",
    img(15, 3, (295, 1110, 470, 1245), "circuit with 6 ohm and 3 ohm resistors in parallel, in series with a 4 ohm resistor and an 18 V battery")),
  opts("40", "54", "4", "16"),
  ["B"],
  p(r"Power dissipated \(= P = \frac{V^2}{R} = \frac{(18)^2}{6} = 54\) W"))

q(16, "Nuclei",
  p(r"If the nucleus \({}^{27}_{13}\mathrm{Al}\) has nuclear radius of about 3.6 fm, then \({}^{125}_{32}\mathrm{Te}\) would have its radius approximately as"),
  opts("9.6 fm", "12.0 fm", "4.8 fm", "6.0 fm."),
  ["D"],
  p(r"A nucleus of mass number A has radius \(R = R_0 A^{1/3}\), where \(R_0 = 1.2 \times 10^{-15}\) m.",
    r"For \({}^{27}_{13}\mathrm{Al}\), \(R_1 = R_0(27)^{1/3} = 3R_0\); for \({}^{125}_{32}\mathrm{Te}\), \(R_2 = R_0(125)^{1/3} = 5R_0\).",
    r"\(\frac{R_2}{R_1} = \frac{5R_0}{3R_0} = \frac{5}{3}\), so \(R_2 = \frac{5}{3} \times 3.6 = 6\) fm."))

q(17, "Laws of Motion",
  p(r"A block B is pushed momentarily along a horizontal surface with an initial velocity V. If \(\mu\) is the coefficient of sliding friction between B and the surface, block B will come to rest after a time",
    img(17, 3, (715, 475, 900, 550), "a block B on a horizontal surface moving to the right with velocity V")),
  opts(r"\(g\mu/V\)", "g/V", "V/g", r"\(V/(g\mu)\)."),
  ["D"],
  p(r"Friction is the retarding force for the block: \(F = ma = \mu R = \mu mg\).",
    r"Therefore, from the first equation of motion \(v = u - at\): \(0 = V - \mu g \times t \Rightarrow t = \frac{V}{\mu g}\)"))

q(18, "Motion in a Straight Line",
  p(r"A particle moving along x-axis has acceleration f, at time t, given by \(f = f_0\left(1 - \frac{t}{T}\right)\), where \(f_0\) and T are constants. The particle at t = 0 has zero velocity. In the time interval between t = 0 and the instant when f = 0, the particle's velocity \((v_x)\) is"),
  opts(r"\(\frac{1}{2}f_0T^2\)", r"\(f_0T^2\)", r"\(\frac{1}{2}f_0T\)", r"\(f_0T\)."),
  ["C"],
  p(r"\(f = f_0\left(1 - \frac{t}{T}\right)\) or \(\frac{dv}{dt} = f_0\left(1 - \frac{t}{T}\right)\)",
    r"\(\therefore v = \int f_0\left(1 - \frac{t}{T}\right)dt = f_0\left(t - \frac{t^2}{2T}\right) + C\)",
    r"At t = 0, v = 0, so C = 0 and \(v = f_0\left(t - \frac{t^2}{2T}\right)\).",
    r"If f = 0, then \(0 = f_0\left(1 - \frac{t}{T}\right) \Rightarrow t = T\).",
    r"Hence the particle's velocity in the interval t = 0 to t = T is \(v_x = f_0\left[t - \frac{t^2}{2T}\right]_0^T = f_0\left(T - \frac{T}{2}\right) = \frac{1}{2}f_0T\)."))

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A common emitter amplifier has a voltage gain of 50, an input impedance of 100 \(\Omega\) and an output impedance of 200 \(\Omega\). The power gain of the amplifier is"),
  opts("1000", "1250", "100", "500."),
  ["B"],
  p(r"Voltage gain \(= \beta \times\) Impedance gain",
    r"\(50 = \beta \times \frac{200}{100} = 2\beta \Rightarrow \beta = 25\)",
    r"and power gain \(= \beta^2 \times \frac{200}{100} = 625 \times 2 = 1250\)."))

q(20, "Current Electricity",
  p(r"Three resistances P, Q, R each of 2 \(\Omega\) and an unknown resistance S form the four arms of a Wheatstone bridge circuit. When a resistance of 6 \(\Omega\) is connected in parallel to S the bridge gets balanced. What is the value of S?"),
  opts(r"3 \(\Omega\)", r"6 \(\Omega\)", r"1 \(\Omega\)", r"2 \(\Omega\)"),
  ["A"],
  p(r"A balanced Wheatstone bridge requires \(\frac{P}{Q} = \frac{R}{S}\), i.e. \(\frac{2}{2} = \frac{2}{S}\), so the effective resistance of the S arm should be 2 \(\Omega\).",
    r"A resistance of 6 \(\Omega\) is connected in parallel: \(\frac{1}{2} = \frac{1}{6} + \frac{1}{S} \Rightarrow S = 3\ \Omega\)"))

q(21, "Current Electricity",
  p(r"A steady current of 1.5 amp flows through a copper voltameter for 10 minutes. If the electrochemical equivalent of copper is \(30 \times 10^{-5}\) g coulomb<sup>-1</sup>, the mass of copper deposited on the electrode will be"),
  opts("0.50 g", "0.67 g", "0.27 g", "0.40 g."),
  ["C"],
  p(r"By using \(m = ZIt\), where Z is the electrochemical equivalent of copper:",
    r"\(m = 30 \times 10^{-5} \times 1.5 \times 10 \times 60 = 0.27\) g"))

at(4)

q(22, "Ray Optics and Optical Instruments",
  p("A small coin is resting on the bottom of a beaker filled with a liquid. A ray of light from the coin travels up to the surface of the liquid and moves along its surface. How fast is the light travelling in the liquid?",
    img(22, 4, (240, 465, 530, 670), "a beaker of liquid 4 cm deep with a coin at the bottom; a ray from the coin reaches the surface 3 cm horizontally away and then moves along the surface")),
  opts(r"\(2.4 \times 10^8\) m/s", r"\(3.0 \times 10^8\) m/s", r"\(1.2 \times 10^8\) m/s", r"\(1.8 \times 10^8\) m/s"),
  ["D"],
  p("The hypotenuse comes out to be 5 cm.",
    r"Since \(\frac{1}{\mu} = \frac{\sin i}{\sin 90^\circ}\), \(\mu = \frac{1}{\sin i} = \frac{5}{3}\).",
    r"Speed, \(v = \frac{c}{\mu} = \frac{3 \times 10^8}{5/3} = 1.8 \times 10^8\) m/s"))

q(23, "Alternating Current",
  p(r"A transformer is used to light a 100 W and 110 V lamp from a 220 V mains. If the main current is 0.5 amp, the efficiency of the transformer is approximately"),
  opts("50%", "90%", "10%", "30%."),
  ["B"],
  p(r"Efficiency of the transformer \(\eta = \frac{P_{output}}{P_{input}} \times 100 = \frac{100}{220 \times 0.5} \times 100 = 90.9\%\)"))

q(24, "Units and Measurement",
  p("Dimensions of resistance in an electrical circuit, in terms of dimension of mass M, of length L, of time T and of current I, would be"),
  opts(r"\(ML^2T^{-2}\)", r"\(ML^2T^{-1}I^{-1}\)", r"\(ML^2T^{-3}I^{-2}\)", r"\(ML^2T^{-3}I^{-1}\)"),
  ["C"],
  p(r"Dimensions of resistance, \(R = \frac{[V]}{[I]} = \frac{[ML^2T^{-3}I^{-1}]}{[I]} = [ML^2T^{-3}I^{-2}]\)"))

q(25, "System of Particles and Rotational Motion",
  p(r"A uniform rod AB of length \(\ell\), and mass m is free to rotate about point A. The rod is released from rest in the horizontal position. Given that the moment of inertia of the rod about A is \(\frac{m\ell^2}{3}\), the initial angular acceleration of the rod will be",
    img(25, 4, (285, 1150, 490, 1310), "a uniform rod AB of length l hinged at A on a vertical wall, held horizontally")),
  opts(r"\(\frac{mg\ell}{2}\)", r"\(\frac{3}{2}g\ell\)", r"\(\frac{3g}{2\ell}\)", r"\(\frac{2g}{3\ell}\)."),
  ["C"],
  p(r"The weight of the rod will produce torque, \(\tau = mg \times \frac{\ell}{2}\). Also \(\tau = I\alpha\), where \(I = \frac{m\ell^2}{3}\).",
    r"\(\therefore \frac{m\ell^2}{3}\alpha = mg \times \frac{\ell}{2} \Rightarrow \alpha = \frac{3g}{2\ell}\)"))

q(26, "System of Particles and Rotational Motion",
  p(r"A particle of mass m moves in the XY plane with a velocity v along the straight line AB. If the angular momentum of the particle with respect to origin O is \(L_A\) when it is at A and \(L_B\) when it is at B, then",
    img(26, 4, (705, 460, 915, 640), "a particle moving along a straight line AB in the XY plane, with A and B on the line and O the origin")),
  opts(r"\(L_A = L_B\)", r"the relationship between \(L_A\) and \(L_B\) depends upon the slope of the line AB", r"\(L_A \lt L_B\)", r"\(L_A \gt L_B\)."),
  ["A"],
  p(r"Angular momentum = linear momentum \(\times\) distance of line of action of linear momentum about the origin.",
    r"\(L_A = P_A \times d,\ L_B = P_B \times d\). As linear momenta are equal, therefore \(L_A = L_B\)."))

q(27, "Oscillations",
  p(r"The particle executing simple harmonic motion has a kinetic energy \(K_0\cos^2\omega t\). The maximum values of the potential energy and the total energy are respectively"),
  opts(r"\(K_0/2\) and \(K_0\)", r"\(K_0\) and \(2K_0\)", r"\(K_0\) and \(K_0\)", r"0 and \(2K_0\)."),
  ["C"],
  p(r"We have U + K = E, where U is potential energy, K is kinetic energy and E is total energy.",
    r"In S.H.M., when potential energy is maximum, K.E. is zero and vice-versa. \(\therefore U_{max} + 0 = E \Rightarrow U_{max} = E\).",
    r"K.E. \(= \frac{1}{2}m\omega^2a^2\cos^2\omega t\), but by question K.E. \(= K_0\cos^2\omega t\), \(\therefore K_0 = \frac{1}{2}m\omega^2a^2\).",
    r"Hence total energy \(E = \frac{1}{2}m\omega^2a^2 = K_0\), so \(U_{max} = K_0\) and \(E = K_0\)."))

q(28, "Electrostatic Potential and Capacitance",
  p(r"Charges +q and -q are placed at points A and B respectively which are a distance 2L apart, C is the midpoint between A and B. The work done in moving a charge +Q along the semicircle CRD is",
    img(28, 4, (700, 1060, 925, 1170), "points A, C, B, D on a line with a semicircle CRD drawn from C to D")),
  opts(r"\(\frac{qQ}{2\pi\varepsilon_0 L}\)", r"\(\frac{qQ}{6\pi\varepsilon_0 L}\)", r"\(-\frac{qQ}{6\pi\varepsilon_0 L}\)", r"\(\frac{qQ}{4\pi\varepsilon_0 L}\)"),
  ["C"],
  p(r"Potential at C \(= V_C = 0\).",
    r"Potential at D \(= V_D = K\left(\frac{-q}{L}\right) + \frac{Kq}{3L} = -\frac{2}{3}\frac{Kq}{L}\)",
    r"Potential difference \(V_D - V_C = -\frac{2}{3}\frac{Kq}{L} = \frac{1}{4\pi\varepsilon_0}\left(-\frac{2}{3}\frac{q}{L}\right)\)",
    r"\(\Rightarrow\) Work done \(= Q(V_D - V_C) = -\frac{2}{3} \times \frac{1}{4\pi\varepsilon_0}\frac{qQ}{L} = \frac{-qQ}{6\pi\varepsilon_0 L}\)"))

q(29, "Dual Nature of Radiation and Matter",
  p(r"Monochromatic light of frequency \(6.0 \times 10^{14}\) Hz is produced by a laser. The power emitted is \(2 \times 10^{-3}\) W. The number of photons emitted, on the average, by the sources per second is"),
  opts(r"\(5 \times 10^{16}\)", r"\(5 \times 10^{17}\)", r"\(5 \times 10^{14}\)", r"\(5 \times 10^{15}\)"),
  ["D"],
  p(r"Since \(P = nh\nu\), \(n = \frac{P}{h\nu} = \frac{2 \times 10^{-3}}{6.6 \times 10^{-34} \times 6 \times 10^{14}} = 5 \times 10^{15}\)"))

at(5)

q(30, "Electric Charges and Fields",
  p(r"Three point charges +q, -q and +q are placed at points (x = 0, y = a, z = 0), (x = 0, y = 0, z = 0) and (x = a, y = 0, z = 0) respectively. The magnitude and direction of the electric dipole moment vector of this charge assembly are"),
  opts(r"\(\sqrt{2}\,qa\) along the line joining points (x = 0, y = 0, z = 0) and (x = a, y = a, z = 0)",
       r"qa along the line joining points (x = 0, y = 0, z = 0) and (x = a, y = a, z = 0)",
       r"\(\sqrt{2}\,qa\) along +ve x direction",
       r"\(\sqrt{2}\,qa\) along +ve y direction"),
  ["A"],
  p(r"The system consists of two dipole moment vectors due to (+q and -q) and again due to (+q and -q) charges having equal magnitudes qa units, one along \(\overrightarrow{OA}\) and the other along \(\overrightarrow{OB}\).",
    r"Hence, net dipole moment \(p_{net} = \sqrt{(qa)^2 + (qa)^2} = \sqrt{2}\,qa\) along \(\overrightarrow{OP}\) at an angle \(45^\circ\) with the positive X-axis."))

q(31, "Gravitation",
  p(r"Two satellites of earth, \(S_1\) and \(S_2\) are moving in the same orbit. The mass of \(S_1\) is four times the mass of \(S_2\). Which one of the following statements is true?"),
  opts("The potential energies of earth satellites in the two cases are equal.",
       r"\(S_1\) and \(S_2\) are moving with the same speed.",
       "The kinetic energies of the two satellites are equal.",
       r"The time period of \(S_1\) is four times that of \(S_2\)."),
  ["B"],
  p(r"Since orbital velocity of a satellite is \(v = \sqrt{\frac{GM}{r}}\), it does not depend upon the mass of the satellite. Therefore, both satellites will move with the same speed."))

q(32, "Motion in a Plane",
  p(r"\(\vec{A}\) and \(\vec{B}\) are two vectors and \(\theta\) is the angle between them, if \(|\vec{A} \times \vec{B}| = \sqrt{3}(\vec{A} \cdot \vec{B})\), the value of \(\theta\) is"),
  opts(r"\(45^\circ\)", r"\(30^\circ\)", r"\(90^\circ\)", r"\(60^\circ\)"),
  ["D"],
  p(r"\(|\vec{A} \times \vec{B}| = \sqrt{3}(\vec{A} \cdot \vec{B}) \Rightarrow AB\sin\theta = \sqrt{3}AB\cos\theta\)",
    r"\(\Rightarrow \tan\theta = \sqrt{3} \Rightarrow \theta = 60^\circ\)"))

q(33, "Oscillations",
  p(r"A mass of 2.0 kg is put on a flat pan attached to a vertical spring fixed on the ground as shown in the figure. The mass of the spring and the pan are negligible. When pressed slightly and released the mass executes a simple harmonic motion. The spring constant is 200 N/m. What should be the minimum amplitude of the motion so that the mass gets detached from the pan (take g = 10 m/s<sup>2</sup>)?",
    img(33, 5, (525, 1205, 585, 1330), "a mass m resting on a flat pan attached to a vertical spring fixed to the ground")),
  opts("10.0 cm", "any value less than 12.0 cm", "4.0 cm", "8.0 cm"),
  ["A"],
  p(r"The mass gets detached at the upper extreme position when the pan returns to its mean position.",
    r"At that point, \(R = mg - m\omega^2a = 0\), i.e. \(g = \omega^2a\)",
    r"\(\Rightarrow a = g/\omega^2 = mg/K = \frac{2 \times 10}{200} = \frac{1}{10}\) m \(= 10\) cm   [as \(\omega^2 = K/m\)]"))

q(34, "Magnetism and Matter",
  p(r"A charged particle (charge q) is moving in a circle of radius R with uniform speed v. The associated magnetic moment \(\mu\) is given by"),
  opts(r"\(qvR^2\)", r"\(qvR^2/2\)", "qvR", "qvR/2"),
  ["D"],
  p(r"Magnetic moment, \(m = IA = \frac{qv}{2\pi R}(\pi R^2) = \frac{qvR}{2}\)",
    r"[\(\because I = \frac{q}{T}\) and \(T = \frac{2\pi R}{v}\)]"))

q(35, "Atoms",
  p("The total energy of electron in the ground state of hydrogen atom is -13.6 eV. The kinetic energy of an electron in the first excited state is"),
  opts("6.8 eV", "13.6 eV", "1.7 eV", "3.4 eV."),
  ["D"],
  p(r"Energy in the first excited state \(= \frac{-13.6}{n^2} = \frac{-13.6}{2^2} = -3.4\) eV.",
    "But K.E. = -(Total energy) = +3.4 eV."))

q(36, "Dual Nature of Radiation and Matter",
  p(r"A 5 watt source emits monochromatic light of wavelength 5000 \(\mathrm{\AA}\). When placed 0.5 m away, it liberates photoelectrons from a photosensitive metallic surface. When the source is moved to a distance of 1.0 m, the number of photoelectrons liberated will be reduced by a factor of"),
  opts("8", "16", "2", "4"),
  ["D"],
  p(r"Number of emitted electrons \(N_E \propto\) Intensity \(\propto \frac{1}{(\text{Distance})^2}\).",
    r"Therefore, as the distance is doubled, \(N_E\) decreases by (1/4) times."))

q(37, "Oscillations",
  p("A particle executes simple harmonic oscillation with an amplitude a. The period of oscillation is T. The minimum time taken by the particle to travel half of the amplitude from the equilibrium position is"),
  opts("T/8", "T/12", "T/2", "T/4"),
  ["B"],
  p(r"Displacement from the mean position \(y = a\sin\left(\frac{2\pi}{T}\right)t\). According to the problem \(y = a/2\).",
    r"\(a/2 = a\sin\left(\frac{2\pi}{T}\right)t \Rightarrow \frac{\pi}{6} = \left(\frac{2\pi}{T}\right)t \Rightarrow t = T/12\)",
    "This is the minimum time taken by the particle to travel half of the amplitude from the equilibrium position."))

q(38, "Mechanical Properties of Solids",
  p("For a cubic crystal structure which one of the following relations indicating the cell characteristics is correct?"),
  opts(r"\(a \neq b \neq c\) and \(\alpha = \beta = \gamma = 90^\circ\)",
       r"\(a = b = c\) and \(\alpha \neq \beta \neq \gamma \neq 90^\circ\)",
       r"\(a = b = c\) and \(\alpha = \beta = \gamma = 90^\circ\)",
       r"\(a \neq b \neq c\) and \(\alpha \neq \beta\) and \(\gamma \neq 90^\circ\)"),
  ["C"],
  p(r"For a cubic crystal, \(a = b = c\) and \(\alpha = \beta = \gamma = 90^\circ\)."),
  note=OLD.format("Crystal structure (Solid State)"))

q(39, "Electrostatic Potential and Capacitance",
  p("Two condensers, one of capacity C and other of capacity C/2 are connected to a V-volt battery, as shown.",
    img(39, 5, (700, 940, 920, 1045), "a battery V connected across two parallel capacitors, C and C/2"),
    "The work done in charging fully both the condensers is"),
  opts(r"\(\frac{1}{4}CV^2\)", r"\(\frac{3}{4}CV^2\)", r"\(\frac{1}{2}CV^2\)", r"\(2CV^2\)."),
  ["B"],
  p(r"Work done = change in energy \(= \frac{1}{2}\left(C + \frac{C}{2}\right)V^2 = \frac{1}{2}\left(\frac{3C}{2}\right)V^2 = \frac{3CV^2}{4}\)"))

q(40, "Thermal Properties of Matter",
  p(r"A black body is at \(727^\circ\)C. It emits energy at a rate which is proportional to"),
  opts(r"\((1000)^4\)", r"\((1000)^2\)", r"\((727)^4\)", r"\((727)^2\)"),
  ["A"],
  p(r"According to Stefan's law, \(E \propto T^4 \propto (t + 273)^4\) K \(\propto (727 + 273)^4\) K \(\propto (1000)^4\) K  [\(727^\circ\)C = (727 + 273) K]"))

q(41, "Current Electricity",
  p(r"The resistance of an ammeter is 13 \(\Omega\) and its scale is graduated for a current upto 100 amps. After an additional shunt has been connected to this ammeter it becomes possible to measure currents upto 750 amperes by this meter. The value of shunt-resistance is"),
  opts(r"2 \(\Omega\)", r"0.2 \(\Omega\)", r"2 k\(\Omega\)", r"20 \(\Omega\)"),
  ["A"],
  p(r"We know \(\frac{I}{I_g} = 1 + \frac{G}{S}\), so \(\frac{750}{100} = 1 + \frac{13}{S} \Rightarrow S = 2\ \Omega\)"))

at(6)

q(42, "Thermodynamics",
  p(r"An engine has an efficiency of 1/6. When the temperature of sink is reduced by \(62^\circ\)C, its efficiency is doubled. Temperature of the source is"),
  opts(r"\(37^\circ\)C", r"\(62^\circ\)C", r"\(99^\circ\)C", r"\(124^\circ\)C"),
  ["C"],
  p(r"Efficiency of engine is \(\eta = 1 - \frac{T_2}{T_1}\).",
    r"According to the problem, \(\frac{1}{6} = 1 - \frac{T_2}{T_1}\) ...(1)",
    r"When the temperature of the sink is reduced by \(62^\circ\)C, its efficiency is doubled: \(2\left(\frac{1}{6}\right) = 1 - \frac{T_2 - 62}{T_1}\) ...(2)",
    r"Solving (1) and (2), \(T_2 = 372\) K and \(T_1 = 99^\circ\)C = temperature of source."))

q(43, "Electromagnetic Waves",
  p("The electric and magnetic field of an electromagnetic wave are"),
  opts("in opposite phase and perpendicular to each other",
       "in opposite phase and parallel to each other",
       "in phase and perpendicular to each other",
       "in phase and parallel to each other."),
  ["C"],
  p(r"Variation in magnetic field causes electric field and vice versa. In electromagnetic waves, \(\vec{E} \perp \vec{B}\). Both \(\vec{E}\) and \(\vec{B}\) are in the same phase.",
    r"In electromagnetic waves \(E = E_0\sin(\omega t - kx)\) and \(B = B_0\sin(\omega t - kx)\). The electromagnetic waves travel in the direction of \((\vec{E} \times \vec{B})\)."))

q(44, "Alternating Current",
  p(r"What is the value of inductance L for which the current is maximum in a series LCR circuit with C = 10 \(\mu\)F and \(\omega = 1000\ \mathrm{s}^{-1}\)"),
  opts("1 mH", "cannot be calculated unless R is known", "10 mH", "100 mH"),
  ["D"],
  p(r"The condition for which the current is maximum in a series LCR circuit is \(\omega = \frac{1}{\sqrt{LC}}\).",
    r"\(1000 = \frac{1}{\sqrt{L(10 \times 10^{-6})}} \Rightarrow L = 100\) mH"))

q(45, "Magnetism and Matter",
  p("Nickel shows ferromagnetic property at room temperature. If the temperature is increased beyond Curie temperature, then it will show"),
  opts("anti ferromagnetism", "no magnetic property", "diamagnetism", "paramagnetism"),
  ["D"],
  p("Beyond Curie temperature, ferromagnetic substances behave like a paramagnetic substance."))

q(46, "Work, Energy and Power",
  p("A vertical spring with force constant k is fixed on a table. A ball of mass m at a height h above the free upper end of the spring falls vertically on the spring so that the spring is compressed by a distance d. The net work done in the process is"),
  opts(r"\(mg(h + d) - \frac{1}{2}kd^2\)", r"\(mg(h - d) - \frac{1}{2}kd^2\)", r"\(mg(h - d) + \frac{1}{2}kd^2\)", r"\(mg(h + d) + \frac{1}{2}kd^2\)"),
  ["A"],
  p(r"The gravitational potential energy of the ball gets converted into the elastic potential energy of the spring: \(mg(h + d) = \frac{1}{2}kd^2\).",
    r"Net work done \(= mg(h + d) - \frac{1}{2}kd^2 = 0\)"))

q(47, "Moving Charges and Magnetism",
  p("Under the influence of a uniform magnetic field a charged particle is moving in a circle of radius R with constant speed v. The time period of the motion"),
  opts("depends on both R and v", "is independent of both R and v", "depends on R and not on v", "depends on v and not on R"),
  ["B"],
  p(r"When a test charge \(q_0\) enters a magnetic field \(\vec{B}\) directed along the z-axis, with a velocity \(\vec{v}\) making an angle with the z-axis, the time period of the motion, \(T = \frac{2\pi m}{qB}\), is independent of R and v."))

q(48, "Current Electricity",
  p(r"If the cold junction of a thermo-couple is kept at \(0^\circ\)C and the hot junction is kept at \(T^\circ\)C then the relation between neutral temperature \((T_n)\) and temperature of inversion \((T_i)\) is"),
  opts(r"\(T_n = 2T_i\)", r"\(T_n = T_i - T\)", r"\(T_n = T_i + T\)", r"\(T_n = T_i/2\)"),
  ["D"],
  p(r"Since \(T_n = \frac{T_i + T_c}{2}\) = neutral temperature, \(T_n = \frac{T_i + 0}{2} = \frac{T_i}{2}\)  [\(T_c = 0^\circ\)C = temperature of cold junction]"),
  note=OLD.format("Thermoelectric effects"))

q(49, "Thermal Properties of Matter",
  p(r"Assuming the sun to have a spherical outer surface of radius r, radiating like a black body at temperature \(t^\circ\)C, the power received by a unit surface, (normal to the incident rays) at a distance R from the centre of the sun is",
    r"where \(\sigma\) is the Stefan's constant."),
  opts(r"\(\frac{r^2\sigma(t + 273)^4}{4\pi R^2}\)", r"\(\frac{16\pi^2 r^2\sigma t^4}{R^2}\)", r"\(\frac{r^2\sigma(t + 273)^4}{R^2}\)", r"\(\frac{4\pi r^2\sigma t^4}{R^2}\)"),
  ["C"],
  p(r"Power radiated by the sun at \(t^\circ\)C \(= \sigma(t + 273)^4 \cdot 4\pi r^2\).",
    r"Power received by a unit surface \(= \frac{\sigma(t + 273)^4 \cdot 4\pi r^2}{4\pi R^2} = \frac{r^2\sigma(t + 273)^4}{R^2}\)"))

q(50, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the energy band diagram of a material shown below, the open circles and filled circles denote holes and electrons respectively. The material is",
    img(50, 6, (690, 830, 925, 1080), "energy band diagram with conduction band Ec holding two electrons, a gap Eg, and valence band Ev holding several holes (open circles) and two electrons (filled circles)")),
  opts("an insulator", "a metal", "an n-type semiconductor", "a p-type semiconductor"),
  ["D"],
  p(r"For a p-type semiconductor, the acceptor energy level, as shown in the diagram, is slightly above the top \(E_v\) of the valence band. With a very small supply of energy an electron from the valence band can jump to the level \(E_A\) and ionise the acceptor negatively."))

paper.save()
