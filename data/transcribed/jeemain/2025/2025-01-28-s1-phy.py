"""28 Jan 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Work, Energy and Power",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> In a central force field, the work done is independent of the path chosen.",
    "<strong>Reason R:</strong> Every force encountered in mechanics does not have an associated potential energy.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both A and R are true but R is NOT the correct explanation of A",
       "Both A and R are true and R is the correct explanation of A",
       "A is true but R is false", "A is false but R is true"),
  ["A"],
  None)

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following circuits has the same output as that of the given circuit?",
    img(27, 2, (368, 445, 812, 600), "A and NOT B feed one AND gate, A and B feed another AND gate, both outputs go to a NOR gate giving Y")),
  opts(img(27, 2, (205, 628, 500, 692), "AND gate with inputs A and B followed by a NOT gate"),
       img(27, 2, (638, 628, 892, 692), "NAND gate with both inputs joined to B"),
       img(27, 2, (200, 705, 462, 772), "NAND gate with both inputs joined to A"),
       img(27, 2, (632, 708, 832, 772), "AND gate with inputs A and B")),
  ["C"],
  p(img(27, 2, (170, 835, 722, 1095), "the given circuit with the AND outputs A·B̄ and A·B, and a NAND gate with joined inputs giving output Ā"),
    r"Output \(= \overline{A\cdot\bar{B} + A\cdot B} = \overline{A(B + \bar{B})} = \bar{A}\)",
    r"NAND gate with both inputs joined to A: output \(= \bar{A}\)"))

q(28, "Current Electricity",
  p("Find the equivalent resistance between two ends of the following circuit",
    img(28, 2, (405, 1178, 792, 1310), "three resistors r/3 in series with wires connecting across them")),
  opts(r"\(\frac{r}{6}\)", "r", r"\(\frac{r}{9}\)", r"\(\frac{r}{3}\)"),
  ["C"],
  p("All three resistance in parallel",
    r"\(\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}\)",
    img(28, 3, (170, 200, 605, 340), "the circuit with nodes labelled A, B, A, B"),
    img(28, 3, (310, 345, 485, 505), "the three R/3 resistors redrawn in parallel between A and B"),
    r"\(\frac{1}{R_{eq}} = \frac{1}{R/3} + \frac{1}{R/3} + \frac{1}{R/3}\)",
    r"\(\frac{1}{R_{eq}} = \frac{3}{R} + \frac{3}{R} + \frac{3}{R}\)",
    r"\(\frac{1}{R_{eq}} = \frac{9}{R}\)",
    r"\(R_{eq} = \frac{R}{9}\,\Omega\)"))

at(3)

q(29, "Dual Nature of Radiation and Matter",
  p(r"A proton of mass '\(m_p\)' has same energy as that of a photon of wavelength '\(\lambda\)'. If the proton is moving at non-relativistic speed, then ratio of its de Broglie wavelength to the wavelength of photon is."),
  opts(r"\(\frac{1}{c}\sqrt{\frac{E}{m_p}}\)", r"\(\frac{1}{2c}\sqrt{\frac{E}{m_p}}\)",
       r"\(\frac{1}{c}\sqrt{\frac{2E}{m_p}}\)", r"\(\frac{1}{c}\sqrt{\frac{E}{2m_p}}\)"),
  ["D"],
  p(r"For proton \(E = \frac{p^2}{2m_p} \Rightarrow p = \sqrt{2m_pE}\)",
    r"\(\lambda_{proton} = \frac{h}{p} = \frac{h}{\sqrt{2m_pE}}\)",
    r"\(\lambda_{photon} = \frac{hc}{E}\)",
    r"\(\frac{\lambda_{proton}}{\lambda_{photon}} = \frac{h}{\sqrt{2m_pE}} \times \frac{E}{hc} = \frac{1}{c}\sqrt{\frac{E}{2m_p}}\)"))

q(30, "Ray Optics and Optical Instruments",
  p(r"A thin prism \(P_1\) with angle \(4^\circ\) made of glass having refractive index 1.54, is combined with another thin prism \(P_2\) made of glass having refractive index 1.72 to get dispersion without deviation. The angle of the prism \(P_2\) in degrees is"),
  opts("1.5", r"\(16/3\)", "4", "3"),
  ["D"],
  p(r"\(\delta = (\mu_1 - 1)A_1 - (\mu_2 - 1)A_2 = 0\)",
    r"\(\Rightarrow 4(1.54 - 1) - (1.72 - 1)A_2 = 0\)",
    r"\(\Rightarrow \frac{4 \times 0.54}{0.72} = A_2 = 3^\circ\)"))

at(4)

q(31, "Current Electricity",
  p("A wire of resistance R is bent into an equilateral triangle and an identical wire is bent into a square. The ratio of resistance between the two end points of an edge of the triangle to that of the square is"),
  opts(r"\(27/32\)", r"\(32/27\)", r"\(9/8\)", r"\(8/9\)"),
  ["B"],
  p(r"Resistance per unit length \(= \lambda\)",
    r"\(R_{square} = \frac{\left(\frac{3a}{4}\lambda\right)\left(\frac{a\lambda}{4}\right)}{a\lambda}\)",
    r"\(R_{square} = \frac{3}{16}a\lambda\) .......(1)",
    r"\(R_{triangle} = \frac{\left(\frac{2a}{3}\lambda\right)\left(\frac{\lambda a}{3}\right)}{a\lambda}\)",
    r"\(R_{triangle} = \frac{2}{9}a\lambda\) ....(2)",
    r"\(\frac{R_{square}}{R_{triangle}} = \frac{\left(\frac{3}{16}\right)a\lambda}{\left(\frac{2}{9}\right)a\lambda} = \frac{27}{32}\)",
    r"\(\frac{R_{triangle}}{R_{square}} = \frac{32}{27}\)"))

q(32, "Kinetic Theory",
  p("For a particular ideal gas which of the following graphs represents the variation of mean squared velocity of the gas molecules with temperature?"),
  opts(img(32, 4, (205, 908, 512, 1105), "mean squared velocity rising to a peak and then falling with temperature"),
       img(32, 4, (640, 905, 928, 1105), "mean squared velocity increasing with temperature, concave down"),
       img(32, 4, (205, 1133, 478, 1332), "mean squared velocity increasing linearly from the origin with temperature"),
       img(32, 4, (640, 1128, 935, 1332), "mean squared velocity increasing with temperature, concave up")),
  ["C"],
  p(r"\(\langle v^2 \rangle = \frac{3RT}{M}\)",
    r"\(\langle v^2 \rangle \propto T\)"))

at(5)

q(33, "Thermodynamics",
  p(r"A Carnot engine (E) is working between two temperatures 473K and 273K. In a new system two engines - engine \(E_1\) works between 473K to 373K and engine \(E_2\) works between 373K to 273K. If \(\eta_{12}\), \(\eta_1\) and \(\eta_2\) are the efficiencies of the engines E, \(E_1\) and \(E_2\), respectively, then"),
  opts(r"\(\eta_{12} \ge \eta_1 + \eta_2\)", r"\(\eta_{12} = \eta_1 + \eta_2\)",
       r"\(\eta_{12} \lt \eta_1 + \eta_2\)", r"\(\eta_{12} = \eta_1 \eta_2\)"),
  ["C"],
  p(r"\(\eta_{12} = 1 - \frac{273}{473} = 0.423\)",
    r"\(\eta_1 = 1 - \frac{373}{473} = 0.211\)",
    r"\(\eta_2 = 1 - \frac{273}{373} = 0.268\)",
    r"\(\eta_{12} \lt \eta_1 + \eta_2\)"))

q(34, "Work, Energy and Power",
  p("A bead of mass 'm' slides without friction on the wall of a vertical circular hoop of radius 'R' as shown in figure. The bead moves under the combined action of gravity and a massless spring (k) attached to the bottom of the hoop. The equilibrium length of the spring is 'R'. If the bead is released from top of the hoop with (negligible) zero initial speed, velocity of bead, when the length of spring becomes 'R', would be (spring constant is 'k', g is acceleration due to gravity)",
    img(34, 5, (475, 668, 722, 892), "vertical hoop with the bead m at the top joined by a spring of length 2R to the bottom of the hoop")),
  opts(r"\(\sqrt{2Rg + \frac{kR^2}{m}}\)", r"\(2\sqrt{gR + \frac{kR^2}{m}}\)",
       r"\(\sqrt{2Rg + \frac{4kR^2}{m}}\)", r"\(\sqrt{3Rg + \frac{kR^2}{m}}\)"),
  ["D"],
  p(img(34, 5, (170, 1015, 362, 1182), "bead on the hoop with the spring of length R making 60° at the centre"),
    "Initial elongation = R", "Final elongation = 0", "from energy conservation",
    r"\(\Delta U = \Delta KE\)",
    r"\(\frac{1}{2}k\left[R^2 - (0)^2\right] + mgR = \frac{1}{2}mv^2 - mgR\cos 60^\circ\)",
    r"\(v = \sqrt{3Rg + \frac{kR^2}{m}}\)"))

at(6)

q(35, "Mechanical Properties of Fluids",
  p("Consider following statements:",
    "A. Surface tension arises due to extra energy of the molecules at the interior as compared to the molecules at the surface, of a liquid.",
    "B. As the temperature of liquid rises, the coefficient of viscosity increases.",
    "C. As the temperature of gas increases, the coefficient of viscosity increases.",
    "D. The onset of turbulence is determined by Reynold's number.",
    "E. In a steady flow two stream lines never intersect.",
    "Choose the correct answer from the options given below:"),
  opts("A, D, E Only", "B, C, D Only", "C, D, E Only", "A, B, C Only"),
  ["C"],
  None)

q(36, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors \(C_1\) and \(C_2\) are connected in parallel to a battery. Charge-time graph is shown below for the two capacitors. The energy stored with them are \(U_1\) and \(U_2\), respectively. Which of the given statements is true?",
    img(36, 6, (468, 478, 702, 692), "charge-time charging curves of C1 and C2, crossing each other")),
  opts(r"\(C_2 > C_1, U_2 > U_1\)", r"\(C_2 > C_1, U_2 \lt U_1\)", r"\(C_1 > C_2, U_1 > U_2\)", r"\(C_1 > C_2, U_1 \lt U_2\)"),
  ["A"],
  p(r"\(q_{max} = CV\)", r"\(q_{max} \propto C\)",
    r"So \(\Rightarrow \frac{q_2}{q_1} = \frac{C_2}{C_1}\)",
    r"\(C_2 > C_1\)",
    r"\(U = \frac{1}{2}CV^2\)",
    r"\(U_2 > U_1\)"))

q(37, "Waves",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> A sound wave has higher speed in solids than gases.",
    "<strong>Reason R:</strong> Gases have higher value of Bulk modulus than solids.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is true but R is false", "Both A and R are true but R is NOT the correct explanation of A",
       "A is false but R is true", "Both A and R are true and R is the correct explanation of A"),
  ["A"],
  None)

q(38, "Nuclei",
  p("Choose the correct nuclear process from the below options",
    r"[p: proton, n: neutron, \(e^-\): electron, \(e^+\): positron, \(\nu\) neutrino, \(\bar{\nu}\) antineutrino]"),
  opts(r"\(n \to p + e^+ + \nu\)", r"\(n \to p + e^- + \bar{\nu}\)", r"\(n \to p + e^- + \nu\)", r"\(n \to p + e^- + \bar{\nu}\)"),
  ["D"],
  p(r"\({}_0n^1 \to {}_1p^1 + {}_{-1}\beta^0 + \bar{\nu}\)",
    "neutron decays into proton and electron and antineutrino also emits along with electron"),
  status="NEEDS_REVIEW",
  note="Options (2) and (4) are printed identically (n → p + e⁻ + ν̄), here and in Career Point's copy; the source's key is (4), but (2) is the same process.")

at(7)

q(39, "System of Particles and Rotational Motion",
  p(r"The centre of mass of a thin rectangular plate (fig - x) with sides of length a and b, whose mass per unit area \((\sigma)\) varies as \(\sigma = \frac{\sigma_0 x}{ab}\) (where \(\sigma_0\) is a constant), would be ______.",
    img(39, 7, (488, 205, 712, 422), "Fig-x: rectangular plate of sides a along x and b along y with a corner at the origin O")),
  opts(r"\(\left(\frac{2}{3}a, \frac{2}{3}b\right)\)", r"\(\left(\frac{1}{3}a, \frac{b}{2}\right)\)",
       r"\(\left(\frac{a}{2}, \frac{b}{2}\right)\)", r"\(\left(\frac{2}{3}a, \frac{b}{2}\right)\)"),
  ["D"],
  p(img(39, 7, (170, 545, 422, 772), "vertical strip of width dx at distance x in the plate of sides a and b"),
    r"\(X_{cm} = \frac{\int_0^a x\,\sigma\,b\,dx}{\int_0^a \sigma\,b\,dx} = \frac{2a}{3}\)",
    r"\(y_{cm} = \frac{b}{2}\)"))

q(40, "Moving Charges and Magnetism",
  p(r"Consider a long thin conducting wire carrying a uniform current I. A particle having mass \(M\) and charge \(q\) is released at a distance \(a\) from the wire with a speed \(v_0\) along the direction of current in the wire. The particle gets attracted to the wire due to magnetic force. The particle turns round when it is at distance x from the wire. The value of x is [\(\mu_0\) is vacuum permeability]"),
  opts(r"\(a\left[1 - \frac{mv_0}{q\mu_0 I}\right]\)", r"\(\frac{a}{2}\)",
       r"\(a\left[1 - \frac{mv_0}{2q\mu_0 I}\right]\)", r"\(ae^{-\frac{4\pi mv_0}{q\mu_0 I}}\)"),
  ["D"],
  p("Let the particle be initially at P (figure). Take the wire as the Y-axis and the foot of perpendicular from P to the wire as the origin. Take the line OP as the X-axis. We have, \\(OP = x_0\\). The magnetic field B at any point to the right of the wire is along the positive Z-axis. The magnetic force on the particle is, therefore, in the X-Y plane. As there is no initial velocity along the Z-axis, the motion will be in the X-Y plane. Also, its speed remains unchanged. As the magnetic field is not uniform, the particle does not go along a circle.",
    img(40, 8, (900, 295, 1095, 462), "path of the particle near the wire, turning round at P at distance x0, with B out of the page"),
    r"The force at time t is \(\vec{F} = q\vec{v} \times \vec{B}\)",
    r"\(= q(v_x\hat{i} + v_y\hat{j}) \times \left(\frac{\mu_0 i}{2\pi x}\hat{k}\right)\)",
    r"\(= -\hat{j}\,qv_x\frac{\mu_0 i}{2\pi x} + \hat{i}\,qv_y\frac{\mu_0 i}{2\pi x}\)",
    r"Thus \(a_x = \frac{F_x}{m} = \frac{\mu_0 qi}{2\pi m}\frac{v_y}{x} = \lambda\frac{v_y}{x}\) .....(i)",
    r"where \(\lambda = \frac{\mu_0 qi}{2\pi m}\).",
    r"Also, \(a_x = \frac{dv_x}{dt} = \frac{dv_x}{dx}\frac{dx}{dt} = \frac{v_x dv_x}{dx}\) .....(ii)",
    r"As, \(v_x^2 + v_y^2 = v^2\), giving \(v_x dv_x = -v_y dv_y\). .....(iii)",
    r"From (i), (ii) and (iii), \(\frac{v_y dv_y}{dx} = \frac{-\lambda v_y}{x}\) or, \(\frac{dx}{x} = \frac{-dv_y}{\lambda}\)",
    r"Initially \(x = x_0\) and \(v_y = 0\). At minimum separation from the wire, \(v_x = 0\) so that \(v_y = v\).",
    r"Thus \(\int_{x_0}^{x}\frac{dx}{x} = \int_0^v \frac{dv_y}{-\lambda}\) or, \(\ln\frac{x}{x_0} = -\frac{v}{\lambda}\) or, \(x = x_0 e^{-v/\lambda} = x_0 e^{-\frac{2\pi mv}{\mu_0 qi}}\)",
    r"Similarly \(x_0 = ae^{-\frac{2\pi mv}{\mu_0 qi}}\)",
    r"\(\therefore x = ae^{-\frac{4\pi mv}{\mu_0 qi}}\)"))

at(8)

q(41, "Electrostatic Potential and Capacitance",
  p(r"Three infinitely long wires with linear charge density \(\lambda\) are placed along the x-axis, y-axis and z-axis respectively. Which of the following denotes an equipotential surface?"),
  opts(r"\(xy + yz + zx =\) constant", r"\(xyz =\) constant",
       r"\((x^2 + y^2)(y^2 + z^2)(z^2 + x^2) =\) constant", r"\((x + y)(y + x)(z + x) =\) constant"),
  ["C"],
  p(r"\(E_1 = \frac{2k\lambda}{r}\)",
    r"\(V_1 = -\int \vec{E}\cdot d\vec{r} = -2k\lambda\ln r + C\)",
    r"\(V_1 = -2k\lambda\ln\sqrt{x^2 + y^2} + C\)",
    r"\(V_2 = -2k\lambda\ln\sqrt{x^2 + z^2} + C\)",
    r"\(V_3 = -2k\lambda\ln\sqrt{z^2 + y^2} + C\)",
    r"\(V = V_1 + V_2 + V_3\)",
    r"\(V = -2k\lambda\ln\left(\sqrt{(x^2 + y^2)(x^2 + z^2)(z^2 + y^2)}\right) + 3C\)",
    r"\((x^2 + y^2)(x^2 + z^2)(z^2 + y^2) =\) constant"))

at(9)

q(42, "Electromagnetic Waves",
  p(r"Due to presence of an em-wave whose electric component is given by \(E = 100\sin(\omega t - kx)\) \(\mathrm{NC^{-1}}\), a cylinder of length 200 cm holds certain amount of em-energy inside it. If another cylinder of same length but half diameter than previous one holds same amount of em-energy, the magnitude of the electric field of the corresponding em-wave should be modified as"),
  opts(r"\(200\sin(\omega t - kx)\) \(\mathrm{NC^{-1}}\)", r"\(50\sin(\omega t - kx)\) \(\mathrm{NC^{-1}}\)",
       r"\(400\sin(\omega t - kx)\) \(\mathrm{NC^{-1}}\)", r"\(25\sin(\omega t - kx)\) \(\mathrm{NC^{-1}}\)"),
  ["A"],
  p(r"\(\frac{1}{2}\epsilon_0 E_0^2 \times A \times \ell = \frac{1}{2}\epsilon_0 E_0'^2 \times \frac{A}{4} \times \ell\)",
    r"\(E_0' = 2E_0 = 200\)"))

q(43, "Electric Charges and Fields",
  p("A particle of mass 'm' and charge 'q' is fastened to one end 'A' of a massless string having equilibrium length l, whose other end is fixed at point 'O'. The whole system is placed on a frictionless horizontal plane and is initially at rest. If uniform electric field is switched on along the direction as shown in figure, then the speed of the particle when it crosses the x-axis is",
    img(43, 9, (405, 503, 790, 672), "string OA at 60° to the x-axis with the electric field E along the x-axis")),
  opts(r"\(\sqrt{\frac{2qEl}{m}}\)", r"\(\sqrt{\frac{qEl}{2m}}\)", r"\(\sqrt{\frac{qEl}{m}}\)", r"\(\sqrt{\frac{qEl}{4m}}\)"),
  ["C"],
  p(r"\(V_{max} = ?\)",
    r"\(W = \Delta KE\)",
    r"\(qE\ell(1 - \cos 60^\circ) = \frac{1}{2}mV^2\)",
    r"\(\frac{qE\ell}{2} = \frac{mV^2}{2}\)",
    r"\(V = \sqrt{\frac{qE\ell}{m}}\)"))

q(44, "Ray Optics and Optical Instruments",
  p(r"A hemispherical vessel is completely filled with a liquid of refractive index \(\mu\). A small coin is kept at the lowest point (O) of the vessel as shown in figure. The minimum value of the refractive index of the liquid so that a person can see the coin from point E (at the level of the vessel) is ______.",
    img(44, 9, (470, 1086, 735, 1226), "hemispherical vessel with rim AB, centre C, coin at the lowest point O and the observer E at rim level")),
  opts(r"\(\sqrt{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\sqrt{2}\)"),
  ["D"],
  p(img(44, 10, (170, 145, 362, 265), "ray from the coin to the rim refracting along the surface towards E"),
    r"\(\mu\sin\theta = 1 \times \sin 90^\circ\)",
    r"\(\mu = \frac{1}{\sin\theta} = \frac{1}{\sin 45^\circ} = \sqrt{2}\)"))

at(10)

q(45, "Mechanical Properties of Fluids",
  p(r"In the experiment for measurement of viscosity '\(\eta\)' of given liquid with a ball having radius R, consider following statements.",
    "A. Graph between terminal velocity V and R will be a parabola.",
    "B. The terminal velocities of different diameter balls are constant for a given liquid.",
    "C. Measurement of terminal velocity is dependent on the temperature.",
    "D. This experiment can be utilized to assess the density of a given liquid.",
    r"E. If balls are dropped with some initial speed, the value of \(\eta\) will change.",
    "Choose the correct answer from the options given below:"),
  opts("B, D and E only", "A, C and D only", "C, D and E only", "A, B and E only"),
  ["B"],
  p(r"\(v_t = \frac{2}{9}\frac{r^2(\rho - \sigma)g}{\eta}\)"),
  note="Resonance prints no options for this question; the options are taken from Career Point's copy of the paper, whose key (2) A, C and D only matches Resonance's answer (2).")

q(46, "Wave Optics",
  p("A double slit interference experiment performed with a light of wavelength 600 nm forms an interference fringe pattern on a screen with 10th bright fringe having its centre at a distance of 10 mm from the central maximum. Distance of the centre of the same 10th bright fringe from the central maximum when the source of light is replaced by another source of wavelength 660 nm would be ______ mm."),
  [], {"value": 11, "tolerance": 0},
  p(r"\(y = \frac{mD\lambda}{d}\), \(\frac{y_2}{y_1} = \frac{\lambda_2}{\lambda_1}\)",
    r"\(y_2 = \frac{660}{600} \times 10 = 11\)"))

q(47, "Units and Measurement",
  p(r"A tiny metallic rectangular sheet has length and breadth of 5 mm and 2.5 mm, respectively. Using a specially designed screw gauge which has pitch of 0.75 mm and 15 divisions in the circular scale, you are asked to find the area of the sheet. In this measurement, the maximum fractional error will be \(\frac{x}{100}\) where x is ______."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(LC = \frac{P}{N} = \frac{0.75}{15} = 0.05\) mm",
    r"\(A = \ell \times b\)",
    r"\(\frac{\Delta A}{A} = \frac{\Delta\ell}{\ell} + \frac{\Delta b}{b}\)",
    r"\(= \frac{0.05}{5} + \frac{0.05}{2.5}\)",
    r"\(= \frac{1}{100}\left(1 + \frac{5}{2.5}\right) = \left(\frac{3}{100}\right)\)"))

at(11)

q(48, "System of Particles and Rotational Motion",
  p("The moment of inertia of a solid disc rotating along its diameter is 2.5 times higher than the moment of inertia of a ring rotating in similar way. The moment of inertia of a solid sphere which has same radius as the disc and rotating in similar way, is n times higher than the moment of inertia of the given ring. Here, n = ______.",
    "Consider all the bodies have equal masses."),
  [], {"value": 4, "tolerance": 0},
  p(r"For disc \(I_1 = \frac{1}{4}mR_1^2\)",
    r"For ring \(I_2 = \frac{1}{2}mR_2^2\)",
    r"For solid sphere \(I_3 = \frac{2}{5}mR_1^2\)",
    r"\(I_1 = 2.5 I_2\)",
    r"\(\frac{1}{4}mR_1^2 = 2.5 \times \frac{1}{2}mR_2^2\)",
    r"\(\frac{R_1^2}{R_2^2} = 5\)",
    r"\(\frac{I_3}{I_2} = \frac{2/5}{1/2} \times \frac{R_1^2}{R_2^2} = \frac{4}{5} \times 5 = 4\)"))

q(49, "Units and Measurement",
  p(r"In a measurement, it is asked to find modulus of elasticity per unit torque applied on the system. The measured quantity has dimension of \([M^a L^b T^c]\). If b = 3 the value of c is ______."),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\frac{E}{\tau} = k[M^aL^bT^c]\)",
    r"\(\frac{[ML^{-1}T^{-2}]}{[ML^2T^{-2}]} = k[M^aL^bT^c]\)",
    r"\([M^0L^{-3}T^0] = [M^aL^bT^c]\)",
    r"\(c = 0\)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 0)",
  note="Modulus of elasticity per unit torque has dimension [L⁻³] (b = −3, not 3), so c = 0 as in Resonance's and Career Point's working; NTA's quoted key 4 does not follow from the question.")

q(50, "System of Particles and Rotational Motion",
  p(r"Two iron solid discs of negligible thickness have radii \(R_1\) and \(R_2\) and moment of inertia \(I_1\) and \(I_2\), respectively. For \(R_2 = 2R_1\) the ratio of \(I_1\) and \(I_2\) would be \(1/x\), where x = ______."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\frac{I_1}{I_2} = \frac{\frac{1}{2}m_1 \times R_1^2}{\frac{1}{2}m_2 \times R_2^2}\)",
    r"\(= \frac{(\pi R_1^2\rho t)\cdot R_1^2}{(\pi R_2^2\rho t)\cdot R_2^2} = \frac{R_1^4}{R_2^4} = \frac{1}{16}\)"))


paper.save()
