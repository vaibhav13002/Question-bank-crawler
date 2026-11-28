"""5 Apr 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-05-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Wave Optics",
  p(r"Light emerges out of a convex lens when a source of light kept at its focus. The shape of wavefront of the light is :"),
  opts("Both spherical and cylindrical", "Cylindrical", "Spherical", "Plane"),
  ["D"],
  p("Light emerges parallel",
    r"\(\therefore\) planar wavefront",
    img(1, 1, (190, 640, 490, 785), "a point source at the focus F of a convex lens; rays diverge from F to the lens and emerge as parallel horizontal rays")))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Following gates section is connected in a complete suitable circuit.",
    img(2, 1, (400, 860, 910, 1030), "logic circuit: inputs A is fed to an OR-type gate with inverted output, B and C to an AND-type gate with inverted output; the two outputs feed an OR gate whose output goes through resistor R to a DC bulb; input D goes to a separate OR-type gate with inverted output whose output connects to the other end of the bulb"),
    "For which of the following combination, bulb will glow (ON):"),
  opts(r"A = 0, B = 1, C = 1, D = 1", r"A = 1, B = 0, C = 0, D = 0", r"A = 0, B = 0, C = 0, D = 1", r"A = 1, B = 1, C = 1, D = 0"),
  ["B"],
  p("Bulb will glow if bulb have potential drop on it.",
    "One end of bulb must be at high (1) and other must be at low (0).",
    "Option (2) satisfy this condition",
    img(2, 1, (400, 1245, 900, 1395), "the same logic circuit with logic levels marked for A = 1, B = 0, C = 0, D = 0: the A gate output is 0, the D gate output is 1, the final OR gate output is 0, so one end of the bulb is 0 and the other end is 1")))

at(2)

q(3, "Units and Measurement",
  p(r"If G be the gravitational constant and u be the energy density then which of the following quantity have the dimension as that the \(\sqrt{uG}\) :"),
  opts("Pressure gradient per unit mass", "Force per unit mass", "Gravitational potential", "Energy per unit mass"),
  ["B"],
  p(r"\([uG] = [M^1L^{-1}T^{-2}]\,[M^{-1}L^3T^{-2}]\)",
    r"\([uG] = [M^0L^2T^{-4}]\)",
    r"\([\sqrt{uG}] = [L^1T^{-2}]\)",
    "Option (2) is correct"))

q(4, "Mechanical Properties of Fluids",
  p("Given below are two statements",
    r"<b>Statement-I:</b> When a capillary tube is dipped into a liquid, the liquid neither rises nor falls in the capillary. The contact angle may be \(0^\circ\).",
    r"<b>Statement-II:</b> The contact angle between a solid and a liquid is a property of the material of the solid and liquid as well :",
    "In the light of above statement, choose the correct answer from the options given below :"),
  opts("Statement-I is false but Statement-II is true.", "Both Statement-I and Statement-II are true.",
       "Both Statement-I and Statement-II are false.", "Statement-I is true and Statement-II is false."),
  ["A"],
  p("Capillary rise",
    r"\(h = \frac{2T\cos\theta}{\rho g r}\)",
    r"If \(\theta = 0^\circ\) then rise is non-zero",
    r"\(\therefore\) Statement-1 is incorrect.",
    "Option(1) is correct"))

q(5, "Dual Nature of Radiation and Matter",
  p("Given below are two statements:",
    img(5, 2, (540, 880, 770, 1050), "graph of stopping potential V_0 (vertical axis) against frequency v (horizontal axis): two parallel straight lines for materials M_1 and M_2, both rising to the right, M_2 lying to the right of M_1"),
    r"<b>Statement-I:</b> Figure shows the variation of stopping potential with frequency (v) for the two photosensitive materials M<sub>1</sub> and M<sub>2</sub>. The slope gives value of \(\frac{h}{e}\), where h is Planck's constant, e is the charge of electron.",
    r"<b>Statement-II:</b> M<sub>2</sub> will emit photoelectrons of greater kinetic energy for the incident radiation having same frequency.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Statement-I is correct and Statement-II is incorrect.", "Statement-I is incorrect but Statement-II is correct.",
       "Both Statement-I and Statement-II are incorrect.", "Both Statement-I and Statement-II are correct."),
  ["A"],
  p(r"\(eV_0 = h\nu - \phi\)",
    r"\(V_0 = \frac{h}{e}\nu - \frac{\phi}{e}\)",
    r"M<sub>2</sub> material has higher work function, so statement-(II) is incorrect.",
    "Option (1) is correct."))

at(3)

q(6, "Motion in a Plane",
  p(r"The angle between vector \(\vec{Q}\) and the resultant of \((2\vec{Q} + 2\vec{P})\) and \((2\vec{Q} - 2\vec{P})\) is :"),
  opts(r"\(0^\circ\)", r"\(\tan^{-1}\frac{(2\vec{Q} - 2\vec{P})}{2\vec{Q} + 2\vec{P}}\)", r"\(\tan^{-1}\left(\frac{P}{Q}\right)\)", r"\(\tan^{-1}\left(\frac{2Q}{P}\right)\)"),
  ["A"],
  p(r"\(\vec{R} = (2\vec{Q} + 2\vec{P}) + (2\vec{Q} - 2\vec{P})\)",
    r"\(\vec{R} = 4\vec{Q}\)",
    r"Angle between \(\vec{Q}\) and \(\vec{R}\) is zero",
    "Option (1) is correct"))

q(7, "Electric Charges and Fields",
  p("In hydrogen like system the ratio of coulombian force and gravitational force between an electron and a proton is in the order of:"),
  opts(r"\(10^{39}\)", r"\(10^{19}\)", r"\(10^{29}\)", r"\(10^{36}\)"),
  ["A"],
  p(r"\(F_e = \frac{kQ_1Q_2}{r^2} = \frac{9 \times 10^9 \times 1.6 \times 10^{-19} \times 1.6 \times 10^{-19}}{r^2}\)",
    r"\(F_g = \frac{Gm_1m_2}{r^2} = \frac{6.67 \times 10^{-11} \times 9.1 \times 10^{-31} \times 1.6 \times 10^{-27}}{r^2}\)",
    r"\(\frac{F_e}{F_g} \cong 0.23 \times 10^{40} \cong 2.3 \times 10^{39}\)",
    "Option (1)"))

q(8, "Moving Charges and Magnetism",
  p("In a co-axial straight cable, the central conductor and the outer conductor carry equal currents in opposite directions. The magnetic field is zero."),
  opts("inside the outer conductor", "in between the two conductors", "outside the cable", "inside the inner conductor"),
  ["C"],
  p(img(8, 3, (190, 1065, 390, 1245), "co-axial cable drawn as a solid inner cylinder inside a hollow outer cylinder; current I is drawn up in the inner conductor and down in the outer conductor, with a dashed radius r marked outside the cable"),
    r"\(\oint \vec{B} \cdot d\vec{\ell} = \mu_0 i_{enc} = 0\)",
    r"\(\therefore\) B = 0 outside the cable"))

at(4)

q(9, "Atoms",
  p("An electron rotates in a circle around a nucleus having positive charge Ze. Correct relation between total energy (E) of electron to its potential energy (U) is :"),
  opts("E = 2U", "2E = 3U", "E = U", "2E = U"),
  ["D"],
  p(r"\(F = \frac{k(Ze)(e)}{r^2} = \frac{mv^2}{r}\)",
    r"\(KE = \frac{1}{2}mv^2 = \frac{1}{2}\frac{K(Ze)(e)}{r}\)",
    r"\(PE = -\frac{K(Ze)(e)}{r}\)",
    r"\(TE = \frac{K(Ze)(e)}{2r} - \frac{K(Ze)(e)}{r} = \frac{-K(Ze)(e)}{2r}\)",
    r"\(TE = \frac{PE}{2}\)",
    r"\(2TE = PE\)",
    "Option (4)"))

q(10, "Kinetic Theory",
  p(r"If the collision frequency of hydrogen molecules in a closed chamber at 27°C is Z, then the collision frequency of the same system at 127° C is :"),
  opts(r"\(\frac{\sqrt{3}}{2}Z\)", r"\(\frac{4}{3}Z\)", r"\(\frac{2}{\sqrt{3}}Z\)", r"\(\frac{3}{4}Z\)"),
  ["C"],
  p("Assuming mean free path constant.",
    r"\(f \propto v \propto \sqrt{T}\)",
    r"\(\frac{f_1}{f_2} = \sqrt{\frac{T_1}{T_2}} = \sqrt{\frac{300}{400}}\)",
    r"\(f_2 = \sqrt{\frac{4}{3}}\,f_1 = \frac{2}{\sqrt{3}}Z\)"))

q(11, "System of Particles and Rotational Motion",
  p(r"Ratio of radius of gyration of a hollow sphere to that of a solid cylinder of equal mass, for moment of Inertia about their diameter axis AB as shown in figure is \(\sqrt{\frac{8}{x}}\). The value of x is :",
    img(11, 4, (440, 1110, 780, 1305), "a hollow sphere of mass M and radius R, and a solid cylinder of radius R (diameter 2R) and length 4R, each with a vertical axis AB; the sphere's axis passes through its diameter, and the cylinder's axis AB is the vertical diameter of its left circular end face")),
  opts("34", "17", "67", "51"),
  ["C"],
  p(r"\(I_{sphere} = \frac{2}{3}MR^2 = Mk_1^2\)",
    r"\(I_{cylinder} = \frac{1}{12}M(4R)^2 + \frac{1}{4}MR^2 + M(2R)^2\)",
    r"\(= \frac{67}{12}MR^2 = Mk_2^2\)",
    r"\(\frac{k_1}{k_2} = \sqrt{\frac{2}{3} \cdot \frac{12}{67}} = \sqrt{\frac{8}{67}}\)"))

at(5)

q(12, "Electromagnetic Induction",
  p("Two conducting circular loops A and B are placed in the same plane with their centres coinciding as shown in figure. The mutual inductance between them is :",
    img(12, 5, (545, 445, 690, 590), "two concentric circular loops in one plane: the small inner loop A of radius a and the large outer loop B of radius b, with centre O and b much greater than a")),
  opts(r"\(\frac{\mu_0\pi a^2}{2b}\)", r"\(\frac{\mu_0}{2\pi}\cdot\frac{b^2}{a}\)", r"\(\frac{\mu_0\pi b^2}{2a}\)", r"\(\frac{\mu_0}{2\pi}\cdot\frac{a^2}{b}\)"),
  ["A"],
  p(r"\(\phi = Mi = BA\)",
    r"\(\Rightarrow Mi = \frac{\mu_0 i}{2b}\pi a^2\)",
    r"\(\therefore M = \frac{\mu_0\pi a^2}{2b}\)"))

q(13, "Gravitation",
  p("Match List-I with List-II.",
    '<table border="1"><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>'
    r'<tr><td>(A)</td><td>Kinetic energy of planet</td><td>(I)</td><td>\(-\frac{GMm}{a}\)</td></tr>'
    r'<tr><td>(B)</td><td>Gravitation Potential energy of Sun-planet system.</td><td>(II)</td><td>\(\frac{GMm}{2a}\)</td></tr>'
    r'<tr><td>(C)</td><td>Total mechanical energy of planet</td><td>(III)</td><td>\(\frac{Gm}{r}\)</td></tr>'
    r'<tr><td>(D)</td><td>Escape energy at the surface of planet for unit mass object</td><td>(IV)</td><td>\(-\frac{GMm}{2a}\)</td></tr></table>',
    "(Where a = radius of planet orbit, r = radius of planet, M = mass of Sun, m = mass of planet)",
    "Choose the correct answer from the options given below:"),
  opts("(A) – II, (B) – I, (C) – IV, (D) – III", "(A) – III, (B) – IV, (C) – I, (D) – II",
       "(A) – I, (B) – IV, (C) – II, (D) – III", "(A) – I, (B) – II, (C) – III, (D) – IV"),
  ["A"],
  None)

at(6)

q(14, "Laws of Motion",
  p(r"A wooden block of mass 5kg rests on soft horizontal floor. When an iron cylinder of mass 25 kg is placed on the top of the block, the floor yields and the block and the cylinder together go down with an acceleration of \(0.1\ \text{ms}^{-2}\). The action force of the system on the floor is equal to:"),
  opts("297 N", "294 N", "291 N", "196 N"),
  ["C"],
  p(r"Taking \(g = 9.8\ \text{m/s}^2\)",
    img(14, 6, (185, 280, 430, 470), "free-body diagram: a 25 kg cylinder on a 5 kg block moving down with acceleration 0.1 m/s^2; normal force N acts up on the block and the weight 30 × 9.8 = 294 acts down"),
    r"\(294 - N = 30 \times 0.1\)",
    r"\(N = 291\)"))

q(15, "Gravitation",
  p(r"A simple pendulum doing small oscillations at a place R height above earth surface has time period of \(T_1 = 4\text{s}\). \(T_2\) would be it's time period if it is brought to a point which is at a height 2R from earth surface. Choose the correct relation [R = radius of Earth]:"),
  opts(r"\(T_1 = T_2\)", r"\(2T_1 = 3T_2\)", r"\(3T_1 = 2T_2\)", r"\(2T_1 = T_2\)"),
  ["C"],
  p(r"\(T_1 = 2\pi\sqrt{\frac{\ell}{GM}(2R)^2}\)",
    r"\(T_2 = 2\pi\sqrt{\frac{\ell}{GM}(3R)^2}\)",
    r"\(\therefore \frac{T_1}{T_2} = \frac{2}{3}\)"))

q(16, "Work, Energy and Power",
  p("A body of mass 50 kg is lifted to a height of 20 m from the ground in the two different ways as shown in the figures. The ratio of work done against the gravity in both the respective cases, will be:",
    img(16, 6, (455, 965, 790, 1270), "Case 1, pulled straight up: a 50 kg block lifted vertically through h = 20 m beside a 30 degree incline. Case 2, along the ramp: a 50 kg block pulled up a 30 degree incline to the same height h = 20 m")),
  opts("1 : 1", "2 : 1", r"\(\sqrt{3} : 2\)", "1 : 2"),
  ["A"],
  p("Work done by gravity is independent of path. It depends only on vertical displacement so work done in both cases will be same. Option (1) is correct"))

at(7)

q(17, "Experimental Skills",
  p("Time periods of oscillation of the same simple pendulum measured using four different measuring clocks were recorded as 4.62 s, 4.632 s, 4.6 s and 4.64 s. The arithmetic mean of these reading in correct significant figure is."),
  opts("4.623 s", "4.62 s", "4.6 s", "5 s"),
  ["C"],
  p("Sum of number by considering significant digit",
    "sum = 4.6 + 4.6 + 4.6 + 4.6 = 18.4",
    r"Arithmetic Mean \(= \frac{\text{sum}}{4} = \frac{18.4}{4} = 4.6\)"))

q(18, "Thermodynamics",
  p("The heat absorbed by a system in going through the given cyclic process is :",
    img(18, 7, (480, 415, 750, 620), "P-V diagram of a cyclic process drawn as a circle traversed clockwise, with the vertical axis labelled P (in cc) with marks 60 and 340, and the horizontal axis labelled V (in kPa) with marks 60 and 340; dashed lines mark the circle's extreme values")),
  opts("61.6 J", "431.2 J", "616 J", "19.6 J"),
  ["A"],
  p(r"\(\Delta U = 0\) (Cyclic process)",
    r"\(\Delta Q = W =\) area of P-V curve",
    r"\(= \pi \times (140 \times 10^3\ \text{Pa}) \times (140 \times 10^{-6}\ \text{m}^3)\)",
    r"\(\Delta Q = 61.6\ \text{J}\)"))

q(19, "Current Electricity",
  p(r"In the given figure \(R_1 = 10\,\Omega\), \(R_2 = 8\,\Omega\), \(R_3 = 4\,\Omega\) and \(R_4 = 8\,\Omega\). Battery is ideal with emf 12V. Equivalent resistant of the circuit and current supplied by battery are respectively.",
    img(19, 7, (445, 880, 780, 1025), "circuit: a 12 V ideal battery in series with R_1; the other end of R_1 connects to a node, and R_2, R_4 and R_3 are connected in parallel between that node and the bottom wire returning to the battery")),
  opts(r"\(12\ \Omega\) and \(11.4\ \text{A}\)", r"\(10.5\ \Omega\) and \(1.14\ \text{A}\)", r"\(10.5\ \Omega\) and \(1\text{A}\)", r"\(12\ \Omega\) and \(1\ \text{A}\)"),
  ["D"],
  p(r"Here \(R_2, R_3, R_4\) are in parallel",
    r"\(\frac{1}{R_{234}} = \frac{1}{R_2} + \frac{1}{R_3} + \frac{1}{R_4}\)",
    r"\(R_{234} = 2\,\Omega\)",
    r"\(R_{234}\) is in series with \(R_1\) So",
    r"\(R_{eq} = R_{234} + R_1 = 2 + 10 = 12\,\Omega\)",
    r"\(i = \frac{12}{12} = 1\) Amp"))

at(8)

q(20, "Alternating Current",
  p(r"An alternating voltage of amplitude 40 V and frequency 4 kHz is applied directly across the capacitor of 12 μF. The maximum displacement current between the plates of the capacitor is nearly:"),
  opts("13A", "8A", "10A", "12A"),
  ["D"],
  p("Displacement current is same as conduction current in capacitor",
    r"\(X_c = \frac{1}{\omega C} = \frac{1}{2\pi fC}\)",
    r"\(= \frac{1}{2\pi \times 4 \times 10^3 \times 12 \times 10^{-6}} = 3.317\ \Omega\)",
    r"\(I = \frac{V}{X_c} = \frac{40}{3.317} = 12\ \text{A}\)"))

q(21, "Wave Optics",
  p(r"In Young's double slit experiment, carried out with light of wavelength 5000Å, the distance between the slits is 0.3 mm and the screen is at 200 cm from the slits. The central maximum is at x = 0 cm. The value of x for third maxima is ............. mm."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\beta = \frac{\lambda D}{d} = \frac{5 \times 10^{-7} \times 2}{3 \times 10^{-4}} = \frac{10 \times 10^{-3}}{3}\ \text{m}\)",
    r"For 3<sup>rd</sup> maxima \(y_3 = 3\beta = 10 \times 10^{-3}\ \text{m} = 10\ \text{mm}\)"))

q(22, "Moving Charges and Magnetism",
  p(r"A 2A current carrying straight metal wire of resistance 1Ω, resistivity \(2 \times 10^{-6}\ \Omega\text{m}\), area of cross –section 10 mm<sup>2</sup> and mass 500 g is suspended horizontally in mid air by applying a uniform magnetic field \(\vec{B}\). The magnitude of B is……………… \(\times 10^{-1}\) T (given, g = 10 m/s<sup>2</sup>)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(R = \frac{\rho\ell}{A} \Rightarrow \frac{2 \times 10^{-6} \times \ell}{10^{-5}} = 1 \Rightarrow \ell = 5\)",
    r"\(mg = Bi\ell\)",
    r"\(B = \frac{mg}{i\ell} = \frac{5}{2 \times 5} = 0.5 = 5 \times 10^{-1}\ \text{Tesla}\)"))

q(23, "Electrostatic Potential and Capacitance",
  p(r"The electric field between the two parallel plates of a capacitor of 1.5 μF capacitance drops to one third of its initial value in 6.6 μs when the plates are connected by a thin wire. The resistance of this wire is ..............Ω. (Given, log 3 = 1.1)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(E = \frac{E_0}{3} \Rightarrow V = \frac{V_0}{3}\)",
    r"\(\frac{V_0}{3} = V_0 e^{-\frac{t}{\tau}}\)",
    r"\(t = \tau\ln 3\)",
    r"\(6.6 \times 10^{-6} = R\,(1.5 \times 10^{-6})\,(1.1)\)",
    r"\(R = \frac{6}{1.5} = 4\,\Omega\)"))

at(9)

q(24, "Laws of Motion",
  p(r"Three blocks M<sub>1</sub>, M<sub>2</sub>, M<sub>3</sub> having masses 4 kg, 6 kg and 10 kg respectively are hanging from a smooth pully using rope 1, 2 and 3 as shown in figure. The tension in the rope 1, T<sub>1</sub> when they are moving upward with acceleration of \(2\text{ms}^{-2}\) is ............... N (if g = 10 m/s<sup>2</sup>)",
    img(24, 9, (500, 195, 730, 605), "a smooth pulley with rope 1 attached to block M_1 (4 kg), M_1 joined by rope 2 to M_2 (6 kg), and M_2 joined by rope 3 to M_3 (10 kg), hanging in a vertical line; tensions T_1, T_2, T_3 and weights 4g, 6g, 10g are marked, and an acceleration of 2 m/s^2 is shown")),
  [],
  {"value": 240, "tolerance": 0},
  p(r"FBD of \(M_1\) :",
    img(24, 9, (185, 675, 420, 790), "free-body diagram of the whole hanging system of mass 20 kg with tension T_1 upward, weight 200 N downward and acceleration 2 m/s^2 upward"),
    r"\(T_1 - 200 = (4 + 6 + 10) \times 2\)",
    r"\(\therefore T_1 = 240\)"))

q(25, "Mechanical Properties of Solids",
  p(r"The density and breaking stress of a wire are \(6 \times 10^4\ \text{kg/m}^3\) and \(1.2 \times 10^8\ \text{N/m}^2\) respectively. The wire is suspended from a rigid support on a planet where acceleration due to gravity is \(\frac{1}{3}\)rd of the value on the surface of earth. The maximum length of the wire without breaking is .........m (take, g = 10 m/s<sup>2</sup>)"),
  [],
  {"value": 600, "tolerance": 0},
  p(img(25, 9, (195, 1035, 265, 1245), "a vertical wire hanging from a support with tension T upward at its top and its weight mg downward at its bottom"),
    r"\(T = mg\)",
    r"\(\sigma = \frac{T}{A} = \frac{mg}{A} = \frac{(\rho A\ell)g}{A}\)",
    r"\(\Rightarrow \ell = \frac{\sigma}{\rho g} = \frac{1.2 \times 10^8 \times 3}{6 \times 10^4 \times 10} = 600\)"))

at(10)

q(26, "Motion in a Straight Line",
  p(r"A body moves on a frictionless plane starting from rest. If \(S_n\) is distance moved between t = n – 1 and t = n and \(S_{n-1}\) is distance moved between t = n –2 and t = n – 1, then the ratio \(\frac{S_{n-1}}{S_n}\) is \(\left(1 - \frac{2}{x}\right)\) for n = 10. The value of x is……."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(S_n = \frac{1}{2}a(2n - 1) = \frac{19a}{2}\)",
    r"\(S_{n-1} = \frac{1}{2}a(2n - 3) = \frac{17a}{2}\)",
    r"\(\frac{S_{n-1}}{S_n} = \frac{17}{19} = 1 - \frac{2}{x} \Rightarrow x = 19\)"))

q(27, "Nuclei",
  p(r"If three helium nuclei combine to form a carbon nucleus then the energy released in this reaction is ...... \(\times 10^{-2}\) MeV. (Given 1 u = 931 MeV/c<sup>2</sup>, atomic mass of helium = 4.002603 u)"),
  [],
  {"value": 727, "tolerance": 0},
  p("<b>Reaction :</b>",
    r"\(3\,{}^4_2\text{He} \longrightarrow {}^{12}_6\text{C} + \gamma\) rays",
    r"Mass defect \(= \Delta m = (3m_{He} - m_c)\)",
    r"\(= (3 \times 4.002603 - 12) = 0.007809\ \text{u}\)",
    "Energy relaeased",
    r"\(= 931\,\Delta m\ \text{MeV}\)",
    r"\(= 7.27\ \text{MeV} = 727 \times 10^{-2}\ \text{MeV}\)"))

q(28, "Alternating Current",
  p(r"An ac source is connected in given series LCR circuit. The rms potential difference across the capacitor of 20μF is ………V.",
    img(28, 10, (440, 800, 780, 1045), "series LCR circuit with L = 1 H, C = 20 μF and R = 300 Ω in the top wire, connected to an ac source V = 50√2 sin 100t volt at the bottom")),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(X_L = \omega L = 100 \times 1 = 100\ \Omega\)",
    r"\(X_C = \frac{1}{\omega C} = \frac{1}{100 \times 20 \times 10^{-6}} = 500\ \Omega\)",
    r"\(Z = \sqrt{(X_L - X_C)^2 + R^2}\)",
    r"\(= \sqrt{(100 - 500)^2 + 300^2}\)",
    r"\(Z = 500\ \Omega\)",
    r"\(i_{rms} = \frac{V_{rms}}{Z} = \frac{50}{500} = 0.1\text{A}\)",
    "rms voltage across capacitor",
    r"\(V_{rms} = X_C\,i_{rms}\)",
    r"\(= 500 \times 0.1 = 50\ \text{V}\)"))

at(11)

q(29, "Experimental Skills",
  p(r"In the experiment to determine the galvanometer resistance by half-deflection method, the plot of \(\frac{1}{\theta}\) vs the resistance (R) of the resistance box is shown in the figure. The figure of merit of the galvanometer is ……..\(\times 10^{-1}\) A/division. [The source has emf 2V]",
    img(29, 11, (435, 220, 800, 460), "graph of 1/θ (div^-1) on the vertical axis against R (Ω) on the horizontal axis: a straight line with intercept 1/2 on the vertical axis, passing through 1 at R = 2, 3/2 at R = 4 and 2 at R = 6")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(i = K\theta\)",
    r"\(\frac{2}{G + R} = K\theta\)",
    r"\(\Rightarrow \frac{1}{\theta} = \frac{(G + R)K}{2} = R\left(\frac{K}{2}\right) + \frac{KG}{2}\)",
    r"Slope \(= \frac{K}{2} = \frac{1}{4} \Rightarrow K = 0.5 = 5 \times 10^{-1}\ \text{A}\)"))

q(30, "Electrostatic Potential and Capacitance",
  p(r"Three capacitors of capacitances 25 μF, 30 μF and 45 μF are connected in parallel to a supply of 100 V. Energy stored in the above combination is E. When these capacitors are connected in series to the same supply, the stored energy is \(\frac{9}{x}\)E. The value of x is………."),
  [],
  {"value": 86, "tolerance": 0},
  p("In parallel combination : Potential difference is same across all",
    r"Energy \(= \frac{1}{2}(C_1 + C_2 + C_3)V^2\)",
    r"\(= \frac{1}{2}(25 + 30 + 45) \times (100)^2 \times 10^{-6} = 0.5 = E\)",
    "In series combination : Charge is same on all.",
    r"\(\frac{1}{C_{equ}} = \frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3} = \frac{1}{25} + \frac{1}{30} + \frac{1}{45}\)",
    r"\(\frac{1}{C_{equ}} = \frac{(18 + 15 + 10)}{450} = \frac{43}{450} \Rightarrow C_{equ} = \frac{450}{43}\)",
    r"Energy \(= \frac{Q^2}{2C_1} + \frac{Q^2}{2C_2} + \frac{Q^2}{2C_3} = \frac{Q^2}{2}\left[\frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3}\right]\)",
    r"\(\frac{(V \times C_{equ})^2}{2} \times \frac{1}{C_{equ}} = \frac{V^2 C_{equ}}{2}\)",
    r"\(\frac{(100)^2}{2} \times \frac{450}{43} \times 10^{-6}\)",
    r"\(\Rightarrow \frac{4.5}{86} = \frac{9}{x}E = \frac{9}{x} \times 0.5 \Rightarrow x = 86\)"))

paper.save()
