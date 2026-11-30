"""JEE Advanced 2023 Paper 1, Physics (Q1 - Q17 as printed), from Resonance's questions-and-solutions PDF; answers from the official final key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Motion in a Plane",
  p(r"A slide with a frictionless curved surface, which becomes horizontal at its lower end, is fixed on the terrace of a building of height \(3h\) from the ground, as shown in the figure. A spherical ball of mass \(m\) is released on the slide from rest at a height \(h\) from the top of the terrace. The ball leaves the slide with a velocity \(\vec{u}_0 = u_0\hat{x}\) and falls on the ground at a distance \(d\) from the building making an angle \(\theta\) with the horizontal. It bounces off with a velocity \(\vec{v}\) and reaches a maximum height \(h_1\). The acceleration due to gravity is \(g\) and the coefficient of restitution of the ground is \(1/\sqrt{3}\). Which of the following statement(s) is(are) correct?",
    img(1, 12, (285, 305, 970, 705), "a slide on the terrace of a building of height 3h; the ball starts at height h on the curved slide, leaves it with horizontal velocity u0, lands at distance d at angle theta, and bounces to a maximum height h1 with velocity v; x and z axes are marked", src="key")),
  opts(r"\(\vec{u}_0 = \sqrt{2gh}\,\hat{x}\)", r"\(\vec{v} = \sqrt{2gh}\,(\hat{x} - \hat{z})\)", r"\(\theta = 60^\circ\)", r"\(d/h_1 = 2\sqrt{3}\)"),
  ["A", "C", "D"],
  p(r"From energy conservation: \(\frac{1}{2}mu_0^2 = mgh \Rightarrow u_0 = \sqrt{2gh}\). Option (A) is correct.",
    r"\(v_0\) is the velocity of the ball at the ground before collision.",
    r"\(\vec{v}_0 = \sqrt{2gh}\,\hat{i} - \sqrt{2g(3h)}\,\hat{k} = \sqrt{2gh}\,(\hat{i} - \sqrt{3}\,\hat{k})\)",
    r"\(\tan\theta = \frac{v_z}{v_x} = \frac{\sqrt{2g(3h)}}{\sqrt{2gh}} = \sqrt{3}\), so \(\theta = 60^\circ\). Option (C) is correct.",
    r"\(\frac{v_z}{(v_0)_z} = \frac{\sqrt{2gh_1}}{\sqrt{2g(3h)}} = \sqrt{\frac{h_1}{3h}} = e = \frac{1}{\sqrt{3}} \Rightarrow h_1 = h\)",
    r"\(d = u_0\sqrt{\frac{2(3h)}{g}} = \sqrt{2gh}\,\sqrt{\frac{2\times 3h}{g}}\), so \(d = 2h\sqrt{3}\)",
    r"\(\frac{d}{h_1} = 2\sqrt{3}\). Option (D) is correct."),
  multi=True)

at(4)

q(2, "Ray Optics and Optical Instruments",
  p(r"A plane polarized blue light ray is incident on a prism such that there is no reflection from the surface of the prism. The angle of deviation of the emergent ray is \(\delta = 60^\circ\) (see Figure-1). The angle of minimum deviation for red light from the same prism is \(\delta_{min} = 30^\circ\) (see Figure-2). The refractive index of the prism material for blue light is \(\sqrt{3}\). Which of the following statement(s) is(are) correct?",
    img(2, 13, (185, 260, 1070, 520), "Figure-1: plane polarized blue light passes through a prism and is deviated by delta = 60 degrees. Figure-2: plane polarized red light passes through the same prism with minimum deviation delta_min = 30 degrees, with a faint reflected ray shown", src="key")),
  opts("The blue light is polarized in the plane of incidence.", r"The angle of the prism is \(45^\circ\).", r"The refractive index of the material of the prism for red light is \(\sqrt{2}\).", r"The angle of refraction for blue light in air at the exit plane of the prism is \(60^\circ\)."),
  ["A", "C", "D"],
  p(r"For blue light, \(\mu = \tan i_p\), so \(\sqrt{3} = \tan i_p\) and \(i_p = 60^\circ\).",
    r"\(\delta = i + e - A\), so \(60 = 60 + e - A\), giving \(e = A\).",
    r"\(\sin 60^\circ = \sqrt{3}\sin r_1\), so \(r_1 = 30^\circ\) and \(r_2 = A - 30^\circ\).",
    r"\(\sqrt{3}\sin(A - 30^\circ) = \sin A\)",
    r"\(\sqrt{3}\left[\sin A\,\frac{\sqrt{3}}{2} - \cos A\,\frac{1}{2}\right] = \sin A\)",
    r"\(\frac{3}{2}\sin A - \frac{\sqrt{3}}{2}\cos A = \sin A\), so \(-\frac{\sqrt{3}}{2}\cos A = -\frac{\sin A}{2}\)",
    r"\(\tan A = \sqrt{3}\), so \(A = 60^\circ\) and \(e = 60^\circ\).",
    r"For red light: \(\frac{\sin\left(\frac{A + \delta_{min}}{2}\right)}{\sin\frac{A}{2}} = n_R = \frac{\sin\left(\frac{90}{2}\right)}{\sin 30^\circ}\), so \(n_R = \sqrt{2}\)."),
  multi=True)

at(6)

q(3, "Current Electricity",
  p(r"In a circuit shown in the figure, the capacitor \(C\) is initially uncharged and the key \(K\) is open. In this condition, a current of 1 A flows through the 1 \(\Omega\) resistor. The key is closed at time \(t = t_0\). Which of the following statement(s) is(are) correct? [Given: \(e^{-1} = 0.36\)]",
    img(3, 13, (440, 1040, 830, 1385), "four parallel branches between two common wires: a 15 V battery with resistor R; a 5 V battery with a 1 ohm resistor; a branch with current I1 and a 3 ohm resistor; and, through key K, a 2 microfarad capacitor in series with a 3 ohm resistor", src="key")),
  opts(r"The value of the resistance \(R\) is \(3\ \Omega\).", r"For \(t \lt t_0\), the value of current \(I_1\) is 2 A.", r"At \(t = t_0 + 7.2\ \mu\)s, the current in the capacitor is 0.6 A.", r"For \(t \to \infty\), the charge on the capacitor is 12 \(\mu\)C."),
  ["A", "B", "C", "D"],
  p(img(3, 6, (150, 520, 560, 820), "the circuit before the key is closed, with the common node at +6 volt: R carries 3 A, the 1 ohm resistor 1 A and the 3 ohm resistor i1 = 2 A"),
    r"\(\frac{x - 5}{1} = 1 \Rightarrow x = +6\) volt,",
    r"\(R = \frac{15 - 6}{3} = 3\ \Omega\)",
    r"\(i_1 = \frac{6 - 0}{3} = 2\) A",
    "After switching on:",
    img(3, 6, (150, 1020, 830, 1369), "the circuit after the key is closed, reduced to an equivalent source of 6 volt with 3/5 ohm in series with the 2 microfarad capacitor and its 3 ohm resistor"),
    r"\(\varepsilon_{eq} = \frac{\frac{15}{3} + \frac{5}{1} + \frac{0}{3}}{\frac{1}{3} + \frac{1}{1} + \frac{1}{3}} = 6\) volt",
    r"\(\frac{1}{r_{eq}} = \frac{1}{3} + \frac{1}{1} + \frac{1}{3} \Rightarrow r_{eq} = \frac{3}{5}\ \Omega\)",
    r"(D) Steady state charge on the capacitor: \(q = CV = (2\ \mu)(6) = 12\ \mu\)C",
    r"(C) \(R_{eq} = \frac{3}{5} + 3 = \frac{18}{5}\ \Omega\), \(i_{max} = \frac{\varepsilon_{eq}}{R_{eq}} = \frac{6}{18/5} = \frac{5}{3}\) A",
    r"\(R_{eq}C = \frac{18}{5}\times 2\ \Omega\,\mu\mathrm{F} = \frac{36}{5}\ \mu\)s",
    r"\(\frac{t}{R_{eq}C} = \frac{7.2}{36/5} = 1\)",
    r"\(i(t) = \frac{\varepsilon_{eq}}{R_{eq}}\,e^{-t/R_{eq}C} = \frac{5}{3}e^{-1} = \frac{5}{3}\times 0.36\), so \(i = 0.6\) A"),
  multi=True)

at(7)

q(4, "System of Particles and Rotational Motion",
  p(r"A bar of mass \(M = 1.00\) kg and length \(L = 0.20\) m is lying on a horizontal frictionless surface. One end of the bar is pivoted at a point about which it is free to rotate. A small mass \(m = 0.10\) kg is moving on the same horizontal surface with 5.00 ms<sup>&minus;1</sup> speed on a path perpendicular to the bar. It hits the bar at a distance \(L/2\) from the pivoted end and returns back on the same path with speed \(v\). After this elastic collision, the bar rotates with an angular velocity \(\omega\). Which of the following statement is correct?"),
  opts(r"\(\omega = 6.98\) rad s<sup>&minus;1</sup> and \(v = 4.30\) ms<sup>&minus;1</sup>", r"\(\omega = 3.75\) rad s<sup>&minus;1</sup> and \(v = 4.30\) ms<sup>&minus;1</sup>", r"\(\omega = 3.75\) rad s<sup>&minus;1</sup> and \(v = 10.0\) ms<sup>&minus;1</sup>", r"\(\omega = 6.80\) rad s<sup>&minus;1</sup> and \(v = 4.10\) ms<sup>&minus;1</sup>"),
  ["A"],
  p(img(4, 7, (150, 980, 950, 1216), "the bar hinged at H with the small mass m = 0.1 kg moving at 5 m/s before the collision, and the bar rotating with angular velocity omega and the mass returning with speed V after it"),
    "For the (rod + ball) system:",
    "(i) The angular momentum will remain conserved only about the hinge axis. About the hinge axis: \\(L_i = L_f\\)",
    r"\(0 + (0.1)(5)(0.1) = \left(\frac{(1)(0.2)^2}{3}\right)\omega - (0.1)(v)(0.1)\)",
    r"\(\frac{4\omega}{3} - v = 5\) ...(1)",
    r"(ii) \(e = \frac{\omega(0.1) + v}{5}\) where \(e = 1\)",
    r"\(\frac{\omega}{10} + v = 5\) ...(2)",
    r"Solving, \(\omega = \frac{300}{43} = 6.98\) rad/sec and \(v = 4.30\) m/sec."))

at(8)

q(5, "Electrostatic Potential and Capacitance",
  p(r"A container has a base of 50 cm \(\times\) 5 cm and height 50 cm, as shown in the figure. It has two parallel electrically conducting walls each of area 50 cm \(\times\) 50 cm. The remaining walls of the container are thin and non-conducting. The container is being filled with a liquid of dielectric constant 3 at a uniform rate of 250 cm<sup>3</sup> s<sup>&minus;1</sup>. What is the value of the capacitance of the container after 10 seconds?",
    r"[Given: Permittivity of free space \(\epsilon_0 = 9\times 10^{-12}\) C<sup>2</sup>N<sup>&minus;1</sup>m<sup>&minus;2</sup>, the effects of the non-conducting walls on the capacitance are negligible]",
    img(5, 14, (470, 1110, 790, 1400), "a container 5 cm thick with two parallel conducting walls of 50 cm by 50 cm, partly filled with liquid at the bottom", src="key")),
  opts("27 pF", "63 pF", "81 pF", "135 pF"),
  ["B"],
  p("Height of water filled at \\(t = 10\\) sec:",
    r"\(h = \frac{250\times 10}{50\times 5} = 10\) cm",
    r"\(C = \frac{\epsilon_0}{d}\left[A_1K_1 + A_2K_2\right] = \frac{9\times 10^{-12}}{0.05}\left[0.5\times 0.1\times 3 + 0.5\times 0.4\times 1\right] = 63\times 10^{-12}\) F"))

q(6, "Thermodynamics",
  p(r"One mole of an ideal gas expands adiabatically from an initial state (\(T_A\), \(V_0\)) to final state (\(T_f\), \(5V_0\)). Another mole of the same gas expands isothermally from a different initial state (\(T_B\), \(V_0\)) to the same final state (\(T_f\), \(5V_0\)). The ratio of the specific heats at constant pressure and constant volume of this ideal gas is \(\gamma\). What is the ratio \(T_A/T_B\)?"),
  opts(r"\(5^{\gamma - 1}\)", r"\(5^{1 - \gamma}\)", r"\(5^{\gamma}\)", r"\(5^{1 + \gamma}\)"),
  ["A"],
  p(img(6, 9, (150, 150, 430, 400), "a temperature against volume graph: the adiabatic curve falls from TA at V0 to the final state at 5V0, and the isothermal at TB runs horizontally to the same final state"),
    r"\(T_A V_0^{\gamma - 1} = T_B (5V_0)^{\gamma - 1}\)",
    r"\(T_A = 5^{\gamma - 1}\,T_B\)",
    r"\(T_A/T_B = 5^{\gamma - 1}\)"))

at(9)

q(7, "Gravitation",
  p(r"Two satellites P and Q are moving in different circular orbits around the Earth (radius \(R\)). The heights of P and Q from the Earth surface are \(h_P\) and \(h_Q\), respectively, where \(h_P = R/3\). The accelerations of P and Q due to Earth's gravity are \(g_P\) and \(g_Q\), respectively. If \(g_P/g_Q = 36/25\), what is the value of \(h_Q\)?"),
  opts(r"\(3R/5\)", r"\(R/6\)", r"\(6R/5\)", r"\(5R/6\)"),
  ["A"],
  p(r"\(\frac{g_P}{g_Q} = \frac{GM/r_P^2}{GM/r_Q^2} = \frac{36}{25}\)",
    r"\(\frac{r_Q}{r_P} = \frac{6}{5} \Rightarrow r_Q = \left(\frac{6}{5}\right)\left(\frac{4R}{3}\right) = \frac{8R}{5}\)  \(\left(r_P = h_P + R = \frac{4R}{3}\right)\)",
    r"\(h_Q = \frac{8R}{5} - R = \frac{3R}{5}\)"))

q(8, "Atoms",
  p(r"A Hydrogen-like atom has atomic number \(Z\). Photons emitted in the electronic transitions from level \(n = 4\) to level \(n = 3\) in these atoms are used to perform photoelectric effect experiment on a target metal. The maximum kinetic energy of the photoelectrons generated is 1.95 eV. If the photoelectric threshold wavelength for the target metal is 310 nm, the value of \(Z\) is ____.",
    r"[Given: \(hc = 1240\) eV-nm and \(Rhc = 13.6\) eV, where \(R\) is the Rydberg constant, \(h\) is the Planck's constant and \(c\) is the speed of light in vacuum]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\Psi = \frac{hc}{\lambda_{th}} = \frac{1240}{310} = 4\) eV",
    r"\(KE_{max} = h\upsilon - \Psi\)",
    r"\(1.95 = h\upsilon - 4 \Rightarrow h\upsilon = 5.95\) eV",
    r"Energy of photon emitted due to electron transition: \(\Delta E = 13.6\,\mathrm{eV}\,Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(5.95\,\mathrm{eV} = 13.6\,\mathrm{eV}\,(Z)^2\left(\frac{1}{(3)^2} - \frac{1}{(4)^2}\right)\)",
    r"\(Z = 3\)"))

at(10)

q(9, "Ray Optics and Optical Instruments",
  p(r"An optical arrangement consists of two concave mirrors \(M_1\) and \(M_2\), and a convex lens \(L\) with a common principal axis, as shown in the figure. The focal length of \(L\) is 10 cm. The radii of curvature of \(M_1\) and \(M_2\) are 20 cm and 24 cm, respectively. The distance between \(L\) and \(M_2\) is 20 cm. A point object S is placed at the mid-point between \(L\) and \(M_2\) on the axis. When the distance between \(L\) and \(M_1\) is \(n/7\) cm, one of the images coincides with S. The value of \(n\) is ____.",
    img(9, 16, (240, 855, 1010, 1195), "concave mirror M1, convex lens L and concave mirror M2 on a common axis; the point object S lies on the axis midway between L and M2, which are 20 cm apart", src="key")),
  [],
  {"value": 150, "tolerance": 0},
  p("Case-I",
    img(9, 10, (170, 940, 730, 1215), "the lens L and the mirrors M1 and M2 with the images I1 to I5 marked on the axis; M2 has focal length 12 cm and the lens 10 cm"),
    "1st image. Consider refraction on \\(M_1\\):",
    r"\(\frac{1}{V} + \frac{1}{-10} = \frac{1}{-12} \Rightarrow V = 60\)",
    "2nd image. Consider refraction from L:",
    r"\(\frac{1}{V} - \frac{1}{-80} = \frac{1}{10} \Rightarrow V = \frac{80}{7}\)",
    r"It is at the focus of \(M_2\), so \(\frac{80}{7} + 10 = \frac{n}{7}\)",
    r"\(n = 150\). Another possible cases, 80 and 220, are also correct."),
  status="NEEDS_REVIEW",
  note="The official final key accepts three values (80, 150 or 220). GradeGo's numeric type holds one value, so 150 (Resonance's first case) is stored. Decide how to handle the alternatives: keep 150, or mark the question bonus-like / drop it.")

at(11)

q(10, "Experimental Skills",
  p(r"In an experiment for determination of the focal length of a thin convex lens, the distance of the object from the lens is \(10 \pm 0.1\) cm and the distance of its real image from the lens is \(20 \pm 0.2\) cm. The error in the determination of focal length of the lens is \(n\) %. The value of \(n\) is ____."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\frac{1}{V} - \frac{1}{U} = \frac{1}{f}\)",
    r"\(\frac{1}{20} - \frac{1}{-10} = \frac{1}{f} \Rightarrow f = \frac{20}{3}\)",
    r"\(\frac{df}{f^2} = \pm\left[\frac{dv}{V^2} + \frac{du}{U^2}\right] \Rightarrow \frac{df}{f} = \pm f\left[\frac{0.2}{20^2} + \frac{0.1}{10^2}\right]\)",
    r"\(\frac{df}{f} = \pm\frac{20}{3}\left[\frac{0.2 + 0.4}{400}\right] \Rightarrow \frac{df}{f} = \pm\frac{20}{3}\left[\frac{0.6}{400}\right]\)",
    r"\(\frac{df}{f}\times 100 = \pm\frac{20}{3}\left[\frac{0.6}{400}\right]\times 100\% = 1\%\)"))

q(11, "Thermodynamics",
  p(r"A closed container contains a homogeneous mixture of two moles of an ideal monatomic gas (\(\gamma = 5/3\)) and one mole of an ideal diatomic gas (\(\gamma = 7/5\)). Here, \(\gamma\) is the ratio of the specific heats at constant pressure and constant volume of an ideal gas. The gas mixture does a work of 66 Joule when heated at constant pressure. The change in its internal energy is ____ Joule."),
  [],
  {"value": 121, "tolerance": 0},
  p(r"\(n_1 = 2\), \(n_2 = 1\)",
    r"\(C_{P_1} = \frac{5}{2}R\), \(C_{P_2} = \frac{7}{2}R\), \(C_{V_1} = \frac{3}{2}R\), \(C_{V_2} = \frac{5}{2}R\)",
    "For the mixture of gases:",
    r"\(\gamma = \frac{n_1 C_{P_1} + n_2 C_{P_2}}{n_1 C_{V_1} + n_2 C_{V_2}} = \frac{2\times\frac{5}{2}R + 1\times\frac{7}{2}R}{2\times\frac{3}{2}R + 1\times\frac{5}{2}R} = \frac{17}{11}\)",
    r"As the gas is heated at constant pressure: \(W = nR\Delta T\), \(\Delta U = nC_V\Delta T\), \(Q = nC_P\Delta T\)",
    r"Now, \(\frac{\Delta U}{W} = \frac{\Delta U}{Q - \Delta U} = \frac{1}{\frac{Q}{\Delta U} - 1}\) as \(Q = \Delta U + W\)",
    r"\(\frac{\Delta U}{W} = \frac{1}{\frac{C_P}{C_V} - 1} = \frac{1}{\gamma - 1}\); \(\frac{\Delta U}{W} = \frac{1}{\frac{17}{11} - 1}\); \(\frac{\Delta U}{66} = \frac{11}{6}\); \(\Delta U = 121\) J"))

at(12)

q(12, "Motion in a Straight Line",
  p(r"A person of height 1.6 m is walking away from a lamp post of height 4 m along a straight path on the flat ground. The lamp post and the person are always perpendicular to the ground. If the speed of the person is 60 cm s<sup>&minus;1</sup>, the speed of the tip of the person's shadow on the ground with respect to the person is ____ cm s<sup>&minus;1</sup>."),
  [],
  {"value": 40, "tolerance": 0},
  p(img(12, 12, (180, 560, 600, 830), "a lamp post of height 4 m and a person of height 1.6 m walking away at 60 cm/s; x1 is the distance from the post to the person and x2 the distance from the person to the tip of the shadow"),
    r"\(\frac{x_1 + x_2}{x_2} = \frac{4}{1.6} = \frac{5}{2} \Rightarrow x_2 = \frac{2}{3}x_1\)",
    r"\(\frac{dx_2}{dt} = \frac{2}{3}\frac{dx_1}{dt}\) where \(\frac{dx_1}{dt} = 60\) cm/sec",
    r"\(\frac{dx_2}{dt} = \left(\frac{2}{3}\right)(60) = 40\) cm/sec"))

q(13, "Oscillations",
  p(r"Two point-like objects of masses 20 gm and 30 gm are fixed at the two ends of a rigid massless rod of length 10 cm. This system is suspended vertically from a rigid ceiling using a thin wire attached to its center of mass, as shown in the figure. The resulting torsional pendulum undergoes small oscillations. The torsional constant of the wire is \(1.2\times 10^{-8}\) N m rad<sup>&minus;1</sup>. The angular frequency of the oscillations in \(n\times 10^{-3}\) rad s<sup>&minus;1</sup>. The value of \(n\) is ____.",
    img(13, 17, (440, 575, 830, 980), "a horizontal rod with a 30 gm mass at the left end and a 20 gm mass at the right end, hung from the ceiling by a vertical wire at its centre of mass; a double arrow shows the twisting oscillation and g points down", src="key")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(m_{eq} = \frac{m_1 m_2}{m_1 + m_2} = \frac{(20)(30)}{20 + 30} = 12\) gm \(= 12\times 10^{-3}\) kg",
    r"\(I_{cm} = m_{eq}r^2 = (12\times 10^{-3})(0.1)^2 = 12\times 10^{-5}\) kg.m<sup>2</sup>",
    r"\(T = 2\pi\sqrt{\frac{I_{cm}}{C}} = \frac{2\pi}{\omega_n} \Rightarrow \omega_n = \sqrt{\frac{C}{I_{cm}}} = \sqrt{\frac{1.2\times 10^{-8}}{12\times 10^{-5}}}\)",
    r"\(\omega_n = 10\times 10^{-3}\) rad/sec \(= n\times 10^{-3}\) rad/sec \(\Rightarrow n = 10\)"))

at(13)

q(14, "Nuclei",
  p(r"List-I shows different radioactive decay processes and List-II provides possible emitted particles. Match each entry in List-I with an appropriate entry from List-II, and choose the correct option.",
    r"<b>List-I</b>",
    r"(P) \({}^{238}_{92}U \to {}^{234}_{91}Pa\)",
    r"(Q) \({}^{214}_{82}Pb \to {}^{210}_{82}Pb\)",
    r"(R) \({}^{210}_{81}Tl \to {}^{206}_{82}Pb\)",
    r"(S) \({}^{228}_{91}Pa \to {}^{224}_{88}Ra\)",
    r"<b>List-II</b>",
    r"(1) one \(\alpha\) particle and one \(\beta^+\) particle",
    r"(2) three \(\beta^-\) particles and one \(\alpha\) particle",
    r"(3) two \(\beta^-\) particles and one \(\alpha\) particle",
    r"(4) one \(\alpha\) particle and one \(\beta^-\) particle",
    r"(5) one \(\alpha\) particle and two \(\beta^+\) particles"),
  opts(r"\(P \to 4, Q \to 3, R \to 2, S \to 1\)", r"\(P \to 4, Q \to 1, R \to 2, S \to 5\)", r"\(P \to 5, Q \to 3, R \to 1, S \to 4\)", r"\(P \to 5, Q \to 1, R \to 3, S \to 2\)"),
  ["A"],
  p(r"(P) \({}^{238}_{92}U \to {}^{234}_{91}Pa + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e\)",
    r"\(238 = 234 + 4n_1 \Rightarrow n_1 = 1\); \(92 = 91 + 2n_1 - n_2 \Rightarrow n_2 = 1\)",
    r"(Q) \({}^{214}_{82}Pb \to {}^{210}_{82}Pb + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e\)",
    r"\(214 = 210 + 4n_1 \Rightarrow n_1 = 1\); \(82 = 82 + 2n_1 - n_2 \Rightarrow n_2 = 2\)",
    r"(R) \({}^{210}_{81}Tl \to {}^{206}_{82}Pb + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e\)",
    r"\(210 = 206 + 4n_1 \Rightarrow n_1 = 1\); \(81 = 82 + 2n_1 - n_2 \Rightarrow n_2 = 3\)",
    r"(S) \({}^{228}_{91}Pa \to {}^{224}_{88}Ra + n_1\,{}^{4}_{2}He + n_2\,{}^{0}_{-1}e\)",
    r"\(228 = 224 + 4n_1 \Rightarrow n_1 = 1\); \(91 = 88 + 2n_1 - n_2 \Rightarrow n_2 = -1\)"))

at(14)

q(15, "Thermal Properties of Matter",
  p(r"Match the temperature of a black body given in List-I with an appropriate statement in List-II, and choose the correct option. [Given: Wien's constant as \(2.9\times 10^{-3}\) m-K and \(\frac{hc}{e} = 1.24\times 10^{-6}\) V-m]",
    r"<b>List-I</b>",
    "(P) 2000 K",
    "(Q) 3000 K",
    "(R) 5000 K",
    "(S) 10000 K",
    r"<b>List-II</b>",
    "(1) The radiation at peak wavelength can lead to emission of photoelectrons from a metal of work function 4 eV.",
    "(2) The radiation at peak wavelength is visible to human eye.",
    "(3) The radiation at peak emission wavelength will result in the widest central maximum of a single slit diffraction.",
    "(4) The power emitted per unit area is 1/16 of that emitted by a blackbody at temperature 6000 K.",
    "(5) The radiation at peak emission wavelength can be used to image human bones."),
  opts(r"\(P \to 3, Q \to 5, R \to 2, S \to 3\)", r"\(P \to 3, Q \to 2, R \to 4, S \to 1\)", r"\(P \to 3, Q \to 4, R \to 2, S \to 1\)", r"\(P \to 1, Q \to 2, R \to 5, S \to 3\)"),
  ["C"],
  p(r"\(\lambda T = b\), so \(\lambda = \frac{b}{T}\)",
    r"\(E = \frac{hc}{\lambda} = \frac{hcT}{b}\)",
    r"\(E = \left(\frac{hc}{eb}\right)\times T\) eV",
    r"\(E = \frac{1.24\times 10^{-6}}{2.9\times 10^{-3}}\times T\) eV",
    r"\(E = (0.428\times 10^{-3}\times T)\) eV",
    r"(P) \(T = 2000\) K \(\Rightarrow E = 0.856\) eV",
    r"(Q) \(T = 3000\) K \(\Rightarrow E = 1.284\) eV",
    r"(R) \(T = 5000\) K \(\Rightarrow E = 2.14\) eV",
    r"(S) \(T = 10000\) K \(\Rightarrow E = 4.28\) eV"))

at(15)

q(16, "Alternating Current",
  p(r"A series LCR circuit is connected to a \(45\sin(\omega t)\) Volt source. The resonant angular frequency of the circuit is \(10^5\) rad s<sup>&minus;1</sup> and current amplitude at resonance is \(I_0\). When the angular frequency of the source is \(\omega = 8\times 10^4\) rad s<sup>&minus;1</sup>, the current amplitude in the circuit is \(0.05I_0\). If \(L = 50\) mH, match each entry in List-I with an appropriate value from List-II and choose the correct option.",
    r"<b>List-I</b>",
    r"(P) \(I_0\) in mA",
    "(Q) The quality factor of the circuit",
    r"(R) The bandwidth of the circuit in rad s<sup>&minus;1</sup>",
    "(S) The peak power dissipated at resonance in Watt",
    r"<b>List-II</b>",
    "(1) 44.4", "(2) 18", "(3) 400", "(4) 2250", "(5) 500"),
  opts(r"\(P \to 2, Q \to 3, R \to 5, S \to 1\)", r"\(P \to 3, Q \to 1, R \to 4, S \to 2\)", r"\(P \to 4, Q \to 5, R \to 3, S \to 1\)", r"\(P \to 4, Q \to 2, R \to 1, S \to 5\)"),
  ["B"],
  p(r"\(E = 45\sin(\omega t)\)",
    r"\(\omega_r L = \frac{1}{\omega_r C}\), so \(\omega_r^2 = \frac{1}{LC}\)",
    r"\((10^5)^2 = \frac{1}{50\times 10^{-3}\times C}\), so \(10^{10} = \frac{1}{5\times 10^{-2}C} \Rightarrow C = 2\times 10^{-9}\) F",
    r"At \(\omega = 8\times 10^4\) rad/s: \(X_L = \omega L = 8\times 10^4\times 50\times 10^{-3} = 4000\ \Omega\)",
    r"\(X_C = \frac{1}{\omega C} = \frac{1}{8\times 10^4\times 2\times 10^{-9}} = 6250\ \Omega\)",
    r"\(X = X_C - X_L = 2250\ \Omega\)",
    r"Also \(0.05I_0 = \frac{45}{Z}\), so \(0.05\times\frac{45}{R} = \frac{45}{Z}\), giving \(Z = \frac{R}{0.05}\)",
    r"\(\sqrt{R^2 + X^2} = 20R\), so \(R^2 + X^2 = 400R^2 \Rightarrow R = 112.6\ \Omega\) (as \(X = 2250\ \Omega\))",
    r"(P) \(I_0 = \frac{45}{112.6}\) A \(= \frac{45\times 1000}{112.6}\) mA \(\approx 400\) mA",
    r"(Q) \(Q_{factor} = \frac{\omega_r\times L}{R} = \frac{10^5\times 50\times 10^{-3}}{112.6} = 44.4\)",
    r"(R) Bandwidth \(= R/L = 2250\) rad/s",
    r"(S) Peak power at resonance \(= \frac{(45)^2}{R} = \frac{(45)^2}{112.6} \approx 18\) W"))

at(16)

q(17, "Electromagnetic Induction",
  p(r"A thin conducting rod MN of mass 20 gm, length 25 cm and resistance 10 \(\Omega\) is held on frictionless, long, perfectly conducting vertical rails as shown in the figure. There is a uniform magnetic field \(B_0 = 4\) T directed perpendicular to the plane of the rod-rail arrangement. The rod is released from rest at time \(t = 0\) and it moves down along the rails. Assume air drag is negligible. Match each quantity in List-I with an appropriate value from List-II, and choose the correct option.",
    r"[Given: The acceleration due to gravity \(g = 10\) m s<sup>&minus;2</sup> and \(e^{-1} = 0.4\)]",
    img(17, 19, (470, 820, 730, 1180), "a horizontal rod MN of length 25 cm resting on two vertical rails, in a uniform magnetic field B0 pointing out of the page; g points down", src="key"),
    r"<b>List-I</b>",
    r"(P) At \(t = 0.2\) s, the magnitude of the induced emf in Volt",
    r"(Q) At \(t = 0.2\) s, the magnitude of the magnetic force in Newton",
    r"(R) At \(t = 0.2\) s, the power dissipated as heat in Watt",
    r"(S) The magnitude of terminal velocity of the rod in m s<sup>&minus;1</sup>",
    r"<b>List-II</b>",
    "(1) 0.07", "(2) 0.14", "(3) 1.20", "(4) 0.12", "(5) 2.00"),
  opts(r"\(P \to 5, Q \to 2, R \to 3, S \to 1\)", r"\(P \to 3, Q \to 1, R \to 4, S \to 5\)", r"\(P \to 4, Q \to 3, R \to 1, S \to 2\)", r"\(P \to 3, Q \to 4, R \to 2, S \to 5\)"),
  ["D"],
  p(img(17, 16, (180, 890, 880, 1340), "the rod on the rails at t = 0 with u = 0, the rod moving down with induced current i, the forces on the rod (i l B up, mg down) and the equivalent circuit with emf E = Bvl and resistance R"),
    r"\(B = 4\) T, \(m = 20\) gm, \(R = 10\ \Omega\), \(\ell = 25\) cm",
    r"\(mg - i\ell B = m\frac{dv}{dt}\) and \(Bv\ell = iR\)",
    r"\(mg - \left(\frac{Bv\ell}{R}\right)B\ell = m\frac{dv}{dt}\)",
    r"\(\frac{mgR}{B^2\ell^2} - v = \frac{mR}{B^2\ell^2}\frac{dv}{dt}\)",
    r"\(\frac{B^2\ell^2}{mR} = \frac{1}{20\times 10^{-3}\times 10} = 5\); \(\frac{mgR}{B^2\ell^2} = \frac{20\times 10^{-3}\times 10\times 10}{4\times 4\times\frac{1}{4}\times\frac{1}{4}} = 2\)",
    r"\(\frac{B^2\ell^2}{mR}\int_0^t dt = \int_0^v \frac{dv}{\frac{mgR}{B^2\ell^2} - v}\)",
    r"\(5t = -\ln\left[\frac{2 - v}{2}\right]\), so \(v = 2\left[1 - e^{-5t}\right]\)",
    r"For \(t = 0.2\) s: \(v = 2(1 - e^{-1}) = 2(1 - 0.4) = 1.2\) m s<sup>&minus;1</sup>",
    r"\(E = Bv\ell = 4\times 1.2\times\frac{1}{4} = 1.2\) V",
    r"\(i = \frac{Bv\ell}{R} = \frac{1.2}{10} = 0.12\) A",
    r"\(F = i\ell B = 0.12\times\frac{1}{4}\times 4 = 0.12\) N (the net force is \(mg - i\ell B = 20\times 10^{-3}\times 10 - 0.12 = 0.08\) N)",
    r"\(P = i^2R = 0.12\times 0.12\times 10 = 0.144\) W",
    r"Terminal velocity \(v = 2\) m s<sup>&minus;1</sup> for \(t = \infty\)."))

paper.save()
