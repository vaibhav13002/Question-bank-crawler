"""NEET (UG) 2024, code R3, Physics (Q1 - Q50 as printed, Section A and B), from Vedantu's paper with answers and solutions; answers checked against NTA's revised final key (26.07.2024)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-c1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Work, Energy and Power",
  p("At any instant of time t, the displacement of any particle is given by 2t - 1 (SI unit) under the influence of force of 5N. The value of instantaneous power is (in SI unit):"),
  opts("5", "7", "6", "10"),
  ["D"],
  p(r"\(x = 2t - 1\)",
    r"\(\frac{dx}{dt} = v = 2\)",
    r"\(P = Fv\cos\theta = 5 \times 2 = 10\) W"))

q(2, "Wave Optics",
  p("If the monochromatic source in Young's double slit experiment is replaced by white light, then"),
  opts("There will be a central dark fringe surrounded by a few coloured fringes",
       "There will be a central bright fringe surrounded by a few coloured fringes.",
       "All bright fringes will be of equal width",
       "Interference pattern will disappear."),
  ["B"],
  p("Central maxima will coincide for all the wavelengths. Hence a central bright white fringe, after that each wavelength will make its own maxima as per its fringe width."))

q(3, "Nuclei",
  p(r"\({}^{290}_{82}X \xrightarrow{\alpha} Y \xrightarrow{e^+} Z \xrightarrow{\beta^-} P \xrightarrow{e^-} Q\)",
    "In the nuclear emission stated above, the mass number and atomic number of the product Q respectively, are:"),
  opts("286, 80", "288, 82", "286, 81", "280, 81"),
  ["C"],
  p(r"\({}^{290}_{82}X \xrightarrow{\alpha} {}^{286}_{80}X \xrightarrow{e^+} {}^{286}_{79}X \xrightarrow{\beta^-} {}^{286}_{80}X \xrightarrow{e^-} {}^{286}_{81}X\)"))

at(2)

q(4, "Magnetism and Matter",
  p("Match List - I with List - II.",
    r"""<table><tr><th>List - I (Material)</th><th>List - II (Susceptibility) \(\chi\)</th></tr>
<tr><td>A. Diamagnetic</td><td>I. \(\chi = 0\)</td></tr>
<tr><td>B. Ferromagnetic</td><td>II. \(0 > \chi \geq -1\)</td></tr>
<tr><td>C. Paramagnetic</td><td>III. \(\chi \gg 1\)</td></tr>
<tr><td>D. Non-magnetic</td><td>IV. \(0 < \chi < \varepsilon\) (a small positive number)</td></tr></table>""",
    "Choose the correct answer from the options given below"),
  opts("A - II, B - I, C - III, D - IV", "A - III, B - II, C - I, D - IV",
       "A - IV, B - III, C - II, D - I", "A - II, B - III, C - IV, D - I"),
  ["D"],
  p(r"Diamagnetic \(\rightarrow 0 > \chi \geq -1\)",
    r"Ferromagnetic \(\rightarrow \chi \gg 1\)",
    r"Paramagnetic \(\rightarrow 0 < \chi <\) small positive number",
    r"Non-magnetic \(\rightarrow \chi = 0\)"))

q(5, "Electrostatic Potential and Capacitance",
  p("In the following circuit, the equivalent capacitance between terminal A and terminal B is:",
    img(5, 2, (144, 618, 476, 766), "a circuit between A and B with four 2 microfarad capacitors, two in the top branch and two in the bottom branch, and a 2 microfarad capacitor connecting the middle points of the two branches", level=230)),
  opts(r"\(1\ \mu F\)", r"\(0.5\ \mu F\)", r"\(4\ \mu F\)", r"\(2\ \mu F\)"),
  ["D"],
  p("Wheatstone bridge is balanced",
    r"\(C_{eq} = \frac{2 \times 2}{2 + 2} + \frac{2 \times 2}{2 + 2} = 1 + 1 = 2\ \mu F\)"))

q(6, "Electrostatic Potential and Capacitance",
  p(r"A thin spherical shell is charged by some source. The potential difference between the two points C and P (in V) shown in the figure is (Take \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\) SI units)",
    img(6, 2, (144, 1190, 300, 1345), "a thin spherical shell of radius R = 3 cm carrying charge q = 1 microcoulomb, with point C at the centre and point P on the shell")),
  opts(r"\(1 \times 10^5\)", r"\(0.5 \times 10^5\)", "Zero", r"\(3 \times 10^5\)"),
  ["C"],
  p(r"The entire charge will be on the spherical surface, so \(E_{inside} = 0\) and \(\Delta V = 0\)"))

at(3)

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output (Y) of the given logic gate is similar to the output of an/a:",
    img(7, 3, (144, 282, 452, 384), "a NAND gate on input A and a NOR gate on input B whose outputs feed a NAND gate giving Y", level=230)),
  opts("NOR gate", "OR gate", "AND gate", "NAND gate"),
  ["C"],
  p(img(7, 3, (144, 582, 596, 736), "the same circuit with the outputs of the first two gates marked as the complements of A and of B", level=255),
    r"\(Y = \overline{\overline{A} + \overline{B}}\)",
    r"\(= \overline{\overline{A}} \cdot \overline{\overline{B}}\)",
    r"\(= A \cdot B\)",
    "= AND GATE"))

q(8, "Wave Optics",
  p("An unpolarized light beam strikes a glass surface at Brewster's angle. Then"),
  opts("The refracted light will be completely polarised",
       "Both the reflected and refracted light will be completely polarised",
       "The reflected light will be completely polarized but the refracted light will be partially polarized",
       "The reflected light will be partially polarized."),
  ["C"],
  None)

q(9, "Moving Charges and Magnetism",
  p(r"A tightly wound 100 turns coil of radius 10 cm carries a current of 7 A. The magnitude of the magnetic field at the centre of the coil is (Take permeability of free space as \(4\pi \times 10^{-7}\) SI units):"),
  opts("4.4 T", "4.4 mT", "44 T", "44 mT"),
  ["B"],
  p(r"\(B = \frac{\mu_0 N i}{2a}\)",
    r"\(= \frac{4\pi \times 10^{-7} \times 100 \times 7}{2 \times 10 \times 10^{-2}}\)",
    r"\(= 140\pi \times 10^{-5} = 439.6 \times 10^{-5}\)",
    r"\(= 4.4 \times 10^{-3}\) T \(= 4.4\) mT"),
  note="The source solution writes 120 for the number of turns in an intermediate line (it should be 100); the final value is unaffected.")

at(4)

q(10, "Electromagnetic Induction",
  p(img(10, 4, (144, 362, 588, 515), "solenoid 1 with ends A and B on the left, a bar magnet with N on the left and S on the right moving right with velocity v, and solenoid 2 with ends C and D on the right", level=230),
    "In the above diagram, 1 strong bar magnet is moving towards solenoid - 2 from solenoid - 1. The direction of induced current in solenoid - 1 and that in solenoid - 2, respectively, are through the directions:"),
  opts("BA and CD", "AB and CD", "BA and DC", "AB and DC"),
  ["D"],
  p("When observed from the magnet:",
    "For Solenoid - 1: magnetic field is inside the plane and decreasing, so the induced current is clockwise.",
    "For Solenoid - 2: magnetic field is outside the plane and increasing, so the induced current is clockwise."))

q(11, "Work, Energy and Power",
  p(r"Two bodies A and B of same mass undergo completely inelastic one-dimensional collision. The body A moves with velocity \(v_1\) while body B is at rest before collision. The velocity of the system after collision is \(v_2\). The ratio \(v_1 : v_2\) is:"),
  opts("2 : 1", "4 : 1", "1 : 4", "1 : 2"),
  ["A"],
  p(r"\(m_1 = m,\ m_2 = m\)",
    "Applying conservation of momentum",
    r"\(mv_1 + m(0) = (m + m)v_2\)",
    r"\(mv_1 = 2mv_2\)",
    r"\(v_2 = \frac{v_1}{2}\)",
    r"\(v_1 : v_2 = v_1 : \frac{v_1}{2} = 1 : \frac{1}{2} = 2 : 1\)"))

at(5)

q(12, "Electrostatic Potential and Capacitance",
  p("Given below are two statements: One is labelled as Assertion A and the other is labelled as Reason R.",
    r"Assertion A: The potential (V) at any axial point, at 2m distance (r) from the centre of the dipole of dipole moment vector \(\vec{P}\) of magnitude, \(4 \times 10^{-6}\) Cm, is \(\pm 9 \times 10^3\) V (Take \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\) SI units)",
    r"Reason R: \(V = \pm\frac{2P}{4\pi\epsilon_0 r^2}\), where r is the distance of any axial point, situated at 2m from the centre of the dipole.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both A and R are true and R is NOT the correct explanation of A.",
       "A is true but R is false",
       "A is false but R is true",
       "Both A and R are true and R is the correct explanation of A."),
  ["B"],
  p(r"Potential due to dipole at axial position is \(= \frac{kP\cos\theta}{r^2}\) (where \(\theta = 0^\circ\) or \(180^\circ\))",
    r"\(V_{axial} = \pm\frac{9 \times 10^9 \times 4 \times 10^{-6}}{(2)^2} = \pm 9 \times 10^3\) V"))

q(13, "Current Electricity",
  p(r"The terminal voltage of the battery, whose emf is 10V and internal resistance \(1\ \Omega\), when connected through an external resistance of \(4\ \Omega\) as shown in the figure is:",
    img(13, 5, (144, 992, 384, 1104), "a 10 V battery with 1 ohm internal resistance connected in a loop to an external 4 ohm resistor")),
  opts("6 V", "8 V", "10 V", "4 V"),
  ["B"],
  p(r"\(i = \frac{10}{4 + 1} = \frac{10}{5} = 2\) A",
    r"\(V = \epsilon - ir\)",
    r"\(= 10 - 2 \times 1 = 10 - 2 = 8\) V"))

q(14, "Motion in a Plane",
  p("A particle moving with uniform speed in a circular path maintains:"),
  opts("Constant acceleration", "Constant velocity but varying acceleration",
       "Varying velocity and varying acceleration", "Constant velocity."),
  ["C"],
  p("Direction of both velocity and acceleration are changing."))

at(6)

q(15, "Dual Nature of Radiation and Matter",
  p(r"The graph which shows the variation of \(\left(\frac{1}{\lambda^2}\right)\) and its kinetic energy, E is (where \(\lambda\) is de Broglie wavelength of a free particle):"),
  opts(img(15, 6, (170, 405, 330, 520), "graph of 1/lambda squared against E: a curve falling from a high value on the vertical axis and flattening towards the E axis", level=225),
       img(15, 6, (170, 530, 330, 640), "graph of 1/lambda squared against E: a curve rising steeply from the origin and bending over (concave down)", level=225),
       img(15, 6, (175, 640, 350, 770), "graph of 1/lambda squared against E: a straight line rising from the origin", level=225),
       img(15, 6, (175, 780, 355, 895), "graph of 1/lambda squared against E: a curve rising from the origin and getting steeper (concave up)", level=225)),
  ["C"],
  p(r"\(\lambda_D = \frac{h}{mv} = \frac{h}{p}\)",
    r"\(K = \frac{p^2}{2m} = \left(\frac{h}{\lambda_D}\right)^2 \frac{1}{2m}\)",
    r"\(K = \frac{h^2}{2m}\frac{1}{\lambda_D^2}\)",
    r"\(\frac{1}{\lambda_D^2} = \frac{2mK}{h^2}\)",
    "Y = Mx: a slant straight line."))

q(16, "Ray Optics and Optical Instruments",
  p(r"A light ray enters through a right angled prism at point P with the angle of incidence \(30^\circ\) as shown in figure. It travels through the prism parallel to its base BC and emerges along the face AC. The refractive index of the prism is:",
    img(16, 7, (144, 144, 639, 422), "a right-angled prism ABC with the right angle at A; a ray enters face AB at P at 30 degrees to the normal, travels parallel to the base BC and emerges along face AC")),
  opts(r"\(\frac{\sqrt{5}}{2}\)", r"\(\frac{\sqrt{3}}{4}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{\sqrt{5}}{4}\)"),
  ["A"],
  p(img(16, 7, (144, 776, 665, 992), "the same prism with the angle of refraction 90 degrees minus theta c at P and the angle of incidence theta c at face AC marked", level=255),
    r"\(\sin 30^\circ = \mu\sin(90 - \theta_c)\)",
    r"\(\frac{1}{2} = \mu\cos\theta_c\)",
    r"Also, \(\sin\theta_c = \frac{1}{\mu}\)",
    r"\(\cos\theta_c = \frac{\sqrt{\mu^2 - 1}}{\mu}\)",
    r"\(\frac{1}{2} = \mu\frac{\sqrt{\mu^2 - 1}}{\mu}\)",
    r"\(\frac{1}{4} = \mu^2 - 1\)",
    r"\(\mu^2 = \frac{5}{4}\)",
    r"\(\mu = \frac{\sqrt{5}}{2}\)"))

at(8)

q(17, "System of Particles and Rotational Motion",
  p("A wheel of a bullock cart is rolling on a level road as shown in the figure below. If its linear speed is v in the direction shown, which one of the following options is correct (P and Q are any highest and lowest points on the wheel, respectively)?",
    img(17, 8, (144, 254, 449, 440), "a spoked wheel rolling to the right with velocity v; P is the highest point and Q the point touching the road")),
  opts("Point P moves faster than point Q", "Both the points P and Q move with equal speed",
       "Point P has zero speed", "Point P moves slower than point Q"),
  ["A"],
  p(r"At P: \(v_P = v + r\omega\)",
    r"At Q: \(v_Q = v - r\omega\)",
    "Point P moves faster than point Q"))

q(18, "Thermodynamics",
  p("A thermodynamic system is taken through the cycle abcda. The work done by the gas along the path bc is:",
    img(18, 8, (144, 795, 388, 994), "P-V diagram of a rectangular cycle: a at 100 kPa and 100 cm3, b at 100 kPa and 400 cm3, c at 300 kPa and 400 cm3, d at 300 kPa and 100 cm3, taken a to b to c to d to a")),
  opts("30 J", "-90 J", "-60 J", "Zero"),
  ["D"],
  p("bc is an isochoric process", "Work done = 0."))

q(19, "Alternating Current",
  p(r"In an ideal transformer, the turns ratio is \(\frac{N_p}{N_s} = \frac{1}{2}\). The ratio \(V_s : V_p\) is equal to (the symbols carry their usual meaning):"),
  opts("2 : 1", "1 : 1", "1 : 4", "1 : 2"),
  ["A"],
  p(r"\(\frac{e_s}{e_p} = \frac{N_s}{N_p} = \frac{2}{1}\)"))

at(9)

q(20, "Mechanical Properties of Fluids",
  p(r"A thin flat circular disc of radius 4.5 cm is placed gently over the surface of water. If surface tension of water is \(0.07\ \mathrm{Nm^{-1}}\), then the excess force required to take it away from the surface is:"),
  opts("198 N", "1.98 mN", "99 N", "19.8 mN"),
  ["D"],
  p(r"Excess force \(= T \cdot 2\pi R\)",
    r"\(= 0.07 \times 2 \times \frac{22}{7} \times \frac{4.5}{100} = 19.8\) mN"))

q(21, "Mechanical Properties of Solids",
  p(r"The maximum elongation of a steel wire of 1m length if the elastic limit of steel and its Young's modulus, respectively, are \(8 \times 10^8\ \mathrm{Nm^{-2}}\) and \(2 \times 10^{11}\ \mathrm{Nm^{-2}}\), is"),
  opts("0.4mm", "40 mm", "8 mm", "4 mm"),
  ["D"],
  p(r"Stress \(= Y \cdot\) strain",
    r"Stress\(_{max} = Y\left(\frac{\Delta L}{L}\right)_{max}\)",
    r"\(8 \times 10^8 = 2 \times 10^{11} \times \frac{(\Delta L)_{max}}{1}\)",
    r"\((\Delta L)_{max} = 4 \times 10^{-3}\) m \(= 4\) mm"))

q(22, "Gravitation",
  p(r"The mass of a planet is \(\frac{1}{10}\)th that of the earth and its diameter is half that of the earth. The acceleration due to gravity on that planet is:"),
  opts(r"\(9.8\ \mathrm{ms^{-2}}\)", r"\(4.9\ \mathrm{ms^{-2}}\)", r"\(3.92\ \mathrm{ms^{-2}}\)", r"\(19.6\ \mathrm{ms^{-2}}\)"),
  ["C"],
  p(r"\(g = \frac{GM}{R^2} \propto \frac{M}{R^2}\)",
    r"\(\frac{g_1}{g_2} = \left(\frac{M}{M/10}\right)\left(\frac{R^2/4}{R^2}\right)\)",
    r"\(g_2 = \frac{4g}{10} = 3.92\ \mathrm{m/s^2}\)"))

q(23, "Experimental Skills",
  p(r"In a vernier calipers, \((N + 1)\) divisions of vernier scale coincide with N divisions of main scale. If 1MSD represents 0.1mm, the vernier constant (in cm) is:"),
  opts(r"\(\frac{1}{100(N + 1)}\)", "100 N", r"\(10(N + 1)\)", "10 N"),
  ["A"],
  p(r"\((N + 1)\) VSD = N div of MSD",
    r"1 VSD \(= \frac{N}{N + 1}\) MSD",
    "L.C. = 1 MSD - 1 VSD",
    r"\(= 1\text{ MSD} - \frac{N}{N + 1}\text{ MSD}\)",
    r"\(= \frac{N + 1 - N}{N + 1}\) MSD \(= \frac{1}{N + 1}\) MSD",
    r"\(= \frac{0.1}{N + 1}\) mm \(= \frac{0.01}{N + 1}\) cm \(= \frac{1}{100(N + 1)}\) cm"),
  note="The printed question says 'n divisions of main scale'; the solution (and the intended question) use N, which is used here.")

q(24, "Atoms",
  p("Given below are two statements:",
    "Statement I: Atoms are electrically neutral as they contain equal number of positive and negative charges.",
    "Statement II: Atoms of each element are stable and emit their characteristic spectrum.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.",
       "Statement I is incorrect but Statement II is correct",
       "Both Statement I and Statement II are correct"),
  ["B"],
  None)

at(11)

q(25, "Laws of Motion",
  p("A horizontal force 10N is applied to a block A as shown in figure. The mass of blocks A and B are 2 kg and 3kg, respectively. The blocks slide over a frictionless surface. The force exerted by block A on block B is:",
    img(25, 11, (144, 282, 552, 413), "a horizontal force F = 10 N pushing block A of 2 kg, which is in contact with block B of 3 kg, on a frictionless surface")),
  opts("4 N", "6 N", "10 N", "Zero"),
  ["B"],
  p(img(25, 11, (144, 607, 546, 783), "free body diagram: F = 10 N on A, the contact force N on A pointing back and on B pointing forward", level=255),
    r"For A: \(10 - N = 2a\) ..... (1)",
    r"For B: \(N = 3a\) ..... (2)",
    "(1) + (2): 10 = 5a",
    r"\(a = 2\ \mathrm{m/s^2}\)",
    r"From (2): \(N = 3 \times 2 = 6\) N"))

q(26, "Units and Measurement",
  p("The quantities which have the same dimensions as those of solid angle are:"),
  opts("Stress and angle", "Strain and arc", "Angular speed and stress", "strain and angle"),
  ["D"],
  p("Solid angle is dimensionless.", "Strain and angle are dimensionless as well."))

q(27, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of an thin rod about an axis passing through its mid point and perpendicular to the rod is \(2400\ \mathrm{g\,cm^2}\). The length of the 400g rod is nearly:"),
  opts("17.5 cm", "20.7 cm", "72.0 cm", "8.5 cm"),
  ["D"],
  p(r"\(I = \frac{ML^2}{12}\)",
    r"\(2400 = \frac{400L^2}{12}\)",
    r"\(L^2 = 72 = 36 \times 2\)",
    r"\(L = 6\sqrt{2} = 6 \times 1.4 = 8.5\) cm"))

at(12)

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Consider the following statements A and B and identify the correct answer:",
    img(28, 12, (144, 426, 254, 516), "a pair of I-V axes divided into four quadrants labelled I (upper right), II (upper left), III (lower left) and IV (lower right)"),
    "A. For a solar cell, the I-V characteristic lies in the IV quadrant of the given graph.",
    r"B. In a reverse biased pn junction diode, the current measured in (\(\mu A\)), is due to majority charge carriers."),
  opts("A is incorrect but B is correct", "Both A and B are correct",
       "Both A and B are incorrect", "A is correct but B is incorrect."),
  ["D"],
  None)

q(29, "Current Electricity",
  p(r"A wire of length 'l' and resistance \(100\ \Omega\) is divided into 10 equal parts. The first 5 parts are connected in series while the next 5 parts are connected in parallel. The two combinations are again connected in series. The resistance of this final combination is:"),
  opts(r"\(52\ \Omega\)", r"\(55\ \Omega\)", r"\(60\ \Omega\)", r"\(26\ \Omega\)"),
  ["A"],
  p(r"Resistance of each part \(= \frac{100}{10} = 10\ \Omega = R_0\)",
    img(29, 12, (144, 1174, 908, 1460), "five resistors R0 in series from A, followed by five resistors R0 in parallel ending at B", level=255),
    r"Equivalent between A and B \(= 5R_0 + \frac{R_0}{5}\)",
    r"\(= 5 \times 10 + \frac{10}{5} = 50 + 2 = 52\ \Omega\)"))

at(13)

q(30, "Oscillations",
  p(r"If \(x = 5\sin\left(\pi t + \frac{\pi}{3}\right)\) m represents the motion of a particle executing simple harmonic motion, the amplitude and time period of motion, respectively, are:"),
  opts("5m, 2s", "5 cm, 1s", "5m, 1s", "5cm, 2s"),
  ["A"],
  p(r"\(x = 5\sin\left(\pi t + \frac{\pi}{3}\right)\) m",
    "Amplitude = 5m",
    r"\(\omega = \frac{2\pi}{T}\)",
    r"\(\pi = \frac{2\pi}{T}\)",
    "T = 2 sec"))

q(31, "Dual Nature of Radiation and Matter",
  p("If c is the velocity of light in free space, the correct statements about photon among the following are;",
    r"A. The energy of a photon is \(E = hv\)",
    "B. The velocity of a photon is c.",
    r"C. The momentum of a photon, \(p = \frac{hv}{c}\)",
    "D. In a photon-electron collision, both total energy and total momentum are conserved.",
    "E. Photon possesses positive charge.",
    "Choose the correct answer from the options given below:"),
  opts("A, B, C and D only", "A, C and D only", "A, B, D and E only", "A and B only"),
  ["A"],
  p("E: photons have no charge"))

q(32, "Atoms",
  p("Match List I with List II:",
    r"""<table><tr><th>List - I (Spectral Lines of Hydrogen for transitions from)</th><th>List II (Wavelengths (nm))</th></tr>
<tr><td>A. \(n_2 = 3\) to \(n_1 = 2\)</td><td>I. 410.2</td></tr>
<tr><td>B. \(n_2 = 4\) to \(n_1 = 2\)</td><td>II. 434.1</td></tr>
<tr><td>C. \(n_2 = 5\) to \(n_1 = 2\)</td><td>III. 656.3</td></tr>
<tr><td>D. \(n_2 = 6\) to \(n_1 = 2\)</td><td>IV. 486.1</td></tr></table>""",
    "Choose the correct answer from the options given below:"),
  opts("A - III, B - IV, C - II, D - I", "A - IV, B - III, C - I, D - II",
       "A - I, B - II, C - III, D - IV", "A - II, B - I, C - IV, D - III"),
  ["A"],
  p(r"\(E \propto \frac{1}{\lambda}\)",
    r"As n increases, E increases, so more n means less \(\lambda\)",
    "A - III, B - IV, C - II, D - I"))

at(14)

q(33, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A logic circuit provides the output Y as per the following truth table:",
    """<table><tr><th>A</th><th>B</th><th>Y</th></tr>
<tr><td>0</td><td>0</td><td>1</td></tr>
<tr><td>0</td><td>1</td><td>0</td></tr>
<tr><td>1</td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>1</td><td>0</td></tr></table>""",
    "The expression for the output Y is:"),
  opts(r"\(A \cdot \overline{B} + \overline{A}\)", r"\(\overline{B}\)", "B", r"\(A \cdot B + \overline{A}\)"),
  ["B"],
  None)

q(34, "Magnetism and Matter",
  p(r"In a uniform magnetic field of 0.049T, a magnetic needle performs 20 complete oscillations in 5 seconds as shown. The moment of inertia of the needle is \(9.8 \times 10^{-6}\ \mathrm{kg\,m^2}\). If the magnitude of the needle is \(x \times 10^{-5}\ \mathrm{Am^2}\); then the value of 'x' is:",
    img(34, 14, (144, 1172, 315, 1316), "a magnetic needle with poles N and S hanging by a thread in a uniform magnetic field B directed to the right")),
  opts(r"\(128\pi^2\)", r"\(50\pi^2\)", r"\(1280\pi^2\)", r"\(5\pi^2\)"),
  ["C"],
  p(r"\(\tau = -BM\sin\theta = I\alpha\)",
    r"For small \(\theta\): \(\alpha = -\frac{BM}{I}\theta\)",
    r"So, \(T = 2\pi\sqrt{\frac{I}{BM}} \Rightarrow M = \frac{4\pi^2 I}{BT^2} = \frac{4\pi^2 \times 9.8 \times 10^{-6}}{0.049 \times \left(\frac{1}{4}\right)^2}\)",
    r"\(= 1280\pi^2 \times 10^{-5}\)"))

at(15)

q(35, "Laws of Motion",
  p(r"A bob is whirled in a horizontal plane by means of a string with an initial speed of \(\omega\) rpm. The tension in the string is T. If speed becomes \(2\omega\) while keeping the same radius, the tension in the string becomes:"),
  opts("4T", r"\(\frac{T}{4}\)", r"\(\sqrt{2}T\)", "T"),
  ["A"],
  p(r"\(T = m\omega^2 r\)",
    r"\(T \propto \omega^2\)",
    r"\(\frac{T'}{T} = \left(\frac{2\omega}{\omega}\right)^2\)",
    "T' = 4T"))

q(36, "Mechanical Properties of Solids",
  p(r"A metallic bar of Young's modulus, \(0.5 \times 10^{11}\ \mathrm{Nm^{-2}}\) and coefficient of linear thermal expansion \(10^{-5}\ {}^\circ\mathrm{C^{-1}}\). Length 1m and area of cross-section \(10^{-3}\ \mathrm{m^2}\) is heated from \(0^\circ\)C to \(100^\circ\)C without expansion or bending. The compressive force developed in it is:"),
  opts(r"\(50 \times 10^3\) N", r"\(100 \times 10^3\) N", r"\(2 \times 10^3\) N", r"\(5 \times 10^3\) N"),
  ["A"],
  p(r"\(F = AY\frac{\Delta L}{L} = AY(\alpha\Delta T)\)",
    r"\(F = 10^{-3} \times 0.5 \times 10^{11} \times 10^{-5} \times (100 - 0)\)",
    r"\(= 0.5 \times 10^{13-5-3} = 0.5 \times 10^5 = 50 \times 10^3\) N"))

at(16)

q(37, "Current Electricity",
  p("Choose the correct circuit which can achieve the bridge balance."),
  opts(img(37, 16, (176, 170, 354, 326), "option a: a Wheatstone bridge with 150 ohm and 150 ohm resistors on the left arms, a 50 ohm resistor on the lower right arm and a 100 ohm resistor on the upper right arm, a galvanometer G across the bridge, and a battery E with key K", level=225),
       img(37, 16, (178, 328, 357, 502), "option b: a Wheatstone bridge with galvanometer G across the bridge, upper arms 150 ohm and 100 ohm, lower arms 150 ohm and 50 ohm, and a second path across the lower right arm, with battery E and key K", level=225),
       img(37, 16, (176, 505, 366, 672), "option c: a Wheatstone bridge with galvanometer G, resistors 150, 100, 150 and 50 ohm in the arms, a D marking beside the lower right arm, and battery E with key K", level=225),
       img(37, 16, (178, 676, 363, 834), "option d: a Wheatstone bridge with galvanometer G, resistors 150, 100, 150 and 50 ohm in the arms, a D marking beside the lower right arm, and battery E with key K", level=225)),
  ["D"],
  None,
  status="NEEDS_REVIEW",
  note="The option figures are low-resolution photographs and the resistor values and wiring cannot be read reliably, so the alt texts are approximate. The printed answer (d) agrees with NTA's key (option 4); check the figures against the original paper.")

q(38, "Ray Optics and Optical Instruments",
  p("A small telescope has an objective of focal length 140 cm and an eye piece of focal length 5.0 cm. The magnifying power of telescope for viewing a distant object is:"),
  opts("28", "17", "32", "34"),
  ["A"],
  p(r"\(m = \frac{f_o}{f_e} = \frac{140}{5} = 28\)"))

q(39, "Magnetism and Matter",
  p("An iron bar of length L has magnetic moment M. It is bent at the middle of its length such that the two arms make angle 60° with each other. The magnetic moment of this new magnet is."),
  opts(r"\(\frac{M}{2}\)", "2M", r"\(\frac{M}{\sqrt{3}}\)", "M"),
  ["A"],
  p(img(39, 17, (160, 235, 410, 490), "a bar bent at its middle into two arms of length L/2 making 60 degrees with each other, with the horizontal projections L/4 and L/4 marked"),
    "M = mL",
    r"\(M' = m\left(\frac{L}{4} + \frac{L}{4}\right) = \frac{mL}{2}\)",
    r"\(M' = \frac{M}{2}\)"))

at(17)

q(40, "Alternating Current",
  p(r"A \(10\ \mu F\) capacitor is connected to a 210 V, 50 Hz source as shown in figure. The peak current in the circuit is nearly (\(\pi = 3.14\)):",
    img(40, 17, (144, 737, 324, 907), "a 10 microfarad capacitor connected in a loop to an AC source of 210 V, 50 Hz")),
  opts("0.93A", "1.20A", "0.35A", "0.58A"),
  ["A"],
  p(r"\(x_c = \frac{1}{\omega C} = \frac{1}{2\pi \times 50 \times 10 \times 10^{-6}}\)",
    r"\(x_c = \frac{1000}{\pi}\)",
    r"\(i_0 = \sqrt{2}\left(\frac{v_{rms}}{x_c}\right) = \frac{\sqrt{2} \times 210}{\left(\frac{1000}{\pi}\right)}\)",
    "= 0.93 A"))

at(18)

q(41, "Current Electricity",
  p("Two heaters A and B have power rating of 1kW and 2kW, respectively. Those two are first connected in series and then in parallel to a fixed power source. The ratio of power outputs for these two cases is:"),
  opts("2 : 9", "1 : 2", "2 : 3", "1 : 1"),
  ["A"],
  p(r"\(R = \frac{V^2}{P}\) so \(R_1 = \frac{V^2}{1},\ R_2 = \frac{V^2}{2}\)",
    r"\(P_s = \frac{V^2}{R_1 + R_2} = \frac{V^2}{V^2 + \frac{V^2}{2}} = \frac{2}{3}\)",
    r"\(\frac{1}{R_P} = \frac{1}{R_1} + \frac{1}{R_2} = \frac{1}{V^2} + \frac{2}{V^2} = \frac{3}{V^2} \Rightarrow R_p = \frac{V^2}{3}\)",
    r"So, \(P_P = \frac{V^2}{V^2/3} = 3\)",
    r"So, \(\frac{P_s}{P_p} = \frac{2}{9}\)"))

q(42, "Oscillations",
  p(r"If the mass of the bob in a simple pendulum is increases to thrice its original mass and its length is made half its original length, then the new time period of oscillation is \(\frac{x}{2}\) times its original time period. Then the value of x is"),
  opts(r"\(\sqrt{2}\)", r"\(2\sqrt{3}\)", "4", r"\(\sqrt{3}\)"),
  ["A"],
  p(r"\(T = 2\pi\sqrt{\frac{L}{g}}\)",
    r"\(\frac{T}{T'} = \sqrt{\frac{L}{L/2}} = \sqrt{2} \Rightarrow T' = \frac{T}{\sqrt{2}}\)",
    r"But \(T' = \frac{x}{2}T\)",
    r"\(\frac{x}{2} = \frac{1}{\sqrt{2}}\)",
    r"\(x = \sqrt{2}\)"))

q(43, "Electromagnetic Waves",
  p("The property which is not of an electromagnetic wave travelling in free space is that:"),
  opts("The energy density in electric field is equal to energy density in magnetic field",
       r"They travel with a speed equal to \(\frac{1}{\sqrt{\mu_0 \epsilon_0}}\)",
       "They originate from charges moving with uniform speed",
       "They are transverse in nature."),
  ["C"],
  p("EM waves need accelerated (changing) charges."))

at(19)

q(44, "Electromagnetic Induction",
  p("A sheet is placed on a horizontal surface in front of a strong magnetic pole. A force is needed to:",
    "A. hold the sheet there if it is magnetic",
    "B. hold the sheet there if it is non-magnetic.",
    "C. Move the sheet away from the pole with uniform velocity if it is conducting.",
    "D. Move the sheet away from the pole with uniform velocity if it is both, non-conducting and non-polar",
    "Choose the correct statement(s) from the options given below"),
  opts("A and C only", "A, C and D only", "C only", "B and D only"),
  ["A"],
  None)

at(20)

q(45, "Motion in a Straight Line",
  p("The velocity (v) - time (t) plot of the motion of a body is shown below:",
    img(45, 20, (144, 150, 440, 290), "velocity-time graph: v rises linearly from zero, stays constant for a while, then falls linearly back to zero"),
    "The acceleration (a) - time (t) graph that best suits this motion is:"),
  opts(img(45, 19, (176, 833, 325, 947), "option a: a-t graph that is zero, then rises linearly and then stays constant at a positive value"),
       img(45, 19, (178, 952, 351, 1078), "option b: a-t graph with a positive constant-acceleration pulse, then zero, then a negative constant-acceleration pulse"),
       img(45, 19, (176, 1084, 331, 1199), "option c: a-t graph with a negative constant pulse followed by a rising straight line"),
       img(45, 19, (178, 1203, 354, 1329), "option d: a-t graph rising to a positive plateau and then falling back to zero")),
  ["B"],
  p(r"\(a = \frac{dv}{dt}\)",
    img(45, 20, (144, 290, 440, 455), "the acceleration-time graph beneath the velocity-time graph: a positive constant pulse while v rises, zero while v is constant, and a negative constant pulse while v falls")))

q(46, "Electromagnetic Waves",
  p("A parallel plate capacitor is charged by connecting it to a battery through a resistor. If I is the current in the circuit, then in the gap between the plates:"),
  opts("Displacement current of magnitude equal to I flows in the same direction as I.",
       "Displacement current of magnitude equal to I flows in a direction opposite to that of I.",
       "Displacement current of magnitude greater then I flows but can be in any direction.",
       "There is no current."),
  ["A"],
  None)

q(47, "Units and Measurement",
  p(r"A force defined by \(F = \alpha t^2 + \beta t\) acts on a particle at a given time t. The factor which is dimensionless, if \(\alpha\) and \(\beta\) are constants, is:"),
  opts(r"\(\frac{\alpha t}{\beta}\)", r"\(\alpha\beta t\)", r"\(\frac{\alpha\beta}{t}\)", r"\(\frac{\beta t}{\alpha}\)"),
  ["A"],
  p(r"\(F = \alpha t^2 = \beta t\)",
    r"\([M^1L^1T^{-2}] = [\alpha][T^2] = [\beta][T]\)",
    r"So, \(\frac{\alpha T^2}{\beta T}\) is dimensionless",
    r"So, \(\frac{\alpha T}{\beta}\)"))

q(48, "Electrostatic Potential and Capacitance",
  p("If the plates of a parallel plate capacitor connected to a battery are moved close to each other, then",
    "A. The charge stored in it, increases.",
    "B. The energy stored in it decreases.",
    "C. Its capacitance increases.",
    "D. The ratio of charge to its potential remains the same.",
    "E. The product of charge and voltage increases.",
    "Choose the most appropriate answer from the options given below:"),
  opts("A, C and E only", "B, D and E only", "A, B and C only", "A, B and E only"),
  ["A"],
  p(r"\(C = \frac{\epsilon_0 A}{d}\): as d decreases, C increases",
    "V = constant",
    r"\(q = CV\) (q increases)",
    r"\(U = \frac{1}{2}CV^2\) (U increases)",
    r"\(\frac{q}{V} = C\), which is not constant",
    r"\(qV = CV \cdot V = CV^2\)"))

at(21)

q(49, "Kinetic Theory",
  p(r"The following graph represents the T-V curves of an ideal gas (where T is the temperature and V the volume) at three pressures \(P_1, P_2\) and \(P_3\) compared with those of Charles's law represented as dotted lines.",
    img(49, 21, (144, 780, 333, 906), "T against V graph with three solid curves labelled P1 (steepest), P2 and P3 (flattest), each near a dotted straight line from Charles's law"),
    "Then the correct relation is:"),
  opts(r"\(P_1 > P_3 > P_2\)", r"\(P_2 > P_1 > P_3\)", r"\(P_1 > P_2 > P_3\)", r"\(P_3 > P_2 > P_1\)"),
  ["C"],
  p(r"\(\frac{T}{V} \propto P\)", "More slope means more P", r"\(P_1 > P_2 > P_3\)"))

q(50, "Gravitation",
  p("The minimum energy required to launch a satellite of mass m from the surface of earth of mass M and radius R in a circular orbit at an altitude of 2R from the surface of the earth is:"),
  opts(r"\(\frac{2GmM}{3R}\)", r"\(\frac{GmM}{2R}\)", r"\(\frac{GmM}{3R}\)", r"\(\frac{5GmM}{6R}\)"),
  ["D"],
  p(r"Orbit radius \(r = R + 2R = 3R\)",
    r"Orbital speed: \(\frac{mv^2}{3R} = \frac{GMm}{(3R)^2} \Rightarrow \frac{1}{2}mv^2 = \frac{GMm}{6R}\)",
    r"Energy in orbit \(E_f = -\frac{GMm}{3R} + \frac{GMm}{6R} = -\frac{GMm}{6R}\)",
    r"Energy on the surface \(E_i = -\frac{GMm}{R}\)",
    r"Minimum energy \(= E_f - E_i = \frac{GMm}{R} - \frac{GMm}{6R} = \frac{5GMm}{6R}\)"),
  note="The source solution works with a potential energy of -GMm/6R at the final orbit (the total energy there) and reaches the same answer (d); the working here is written out in full.")

paper.save()
