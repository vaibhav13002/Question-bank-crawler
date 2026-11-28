"""4 Apr 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Wave Optics",
  p("In a Young's double slit experiment, the slits are separated by 0.2 mm. If the slits separation is increased to 0.4 mm, the percentage change of the fringe width is"),
  opts("50%", "0%", "100%", "25%"),
  ["A"],
  p(r"\(\frac{\Delta\beta}{\beta} = \frac{\Delta\frac{1}{d}}{\frac{1}{d}} \times 100\)",
    r"\(= \frac{\frac{1}{.04} - \frac{1}{.02}}{\frac{1}{.02}} \times 100\)",
    r"\(= \frac{.02}{.04 \times .02} \times .02 \times 100\)",
    r"\(= \frac{100}{2}\)",
    "= 50%"))

q(27, "Units and Measurement",
  p("In an electromagnetic system the quantity representing the ratio of electric flux and magnetic flux has dimension of M<sup>P</sup>L<sup>Q</sup>T<sup>R</sup>A<sup>S</sup>, where value of 'Q' and 'R'"),
  opts("(-2, 2)", "(3, -5)", "(-2, 1)", "(1, -1)"),
  ["D"],
  p(r"\(\frac{EA}{BA} = LT^{-1}\)",
    "P = 0",
    "Q = 1",
    "R = -1",
    "S = 0"))

q(28, "Ray Optics and Optical Instruments",
  p(r"When an object is placed 40 cm away from a spherical mirror an image of magnification \(\frac{1}{2}\) is produced. To obtain an image with magnification of \(\frac{1}{3}\), the object is to be moved:"),
  opts("20 cm away from the mirror.", "20 cm towards the mirror.", "80 cm away from the mirror.", "40 cm away from the mirror."),
  ["D"],
  p(r"\(u = -40\)",
    r"\(m = \frac{1}{2} = \frac{f}{f - u}\)",
    r"\(\frac{1}{2} = \frac{f}{f + 40}\)",
    r"\(f + 40 = 2f\)",
    r"\(f = 40\)",
    r"\(m = \frac{1}{3} = \frac{40}{40 - u_2}\)",
    r"\(\Rightarrow 120 = 40 - u_2\)",
    r"\(u_2 = -80\)",
    r"\(\Delta u = 40\)"))

at(3)

q(29, "Electric Charges and Fields",
  p(r"Two infinite identical charged sheets and a charged spherical body of charge density '\(\rho\)' are arranged as shown in figure. Then the correct relation between the electrical fields at A, B, C and D points is:",
    img(29, 3, (375, 160, 820, 335), "two parallel sheets of charge density sigma, a sphere of radius R and charge density rho between them; point C 2 cm left of the left sheet, B and A between the left sheet and the sphere, D 2 cm right of the right sheet")),
  opts(r"\(\vec{E}_C \ne \vec{E}_D;\ \vec{E}_A \gt \vec{E}_B\)",
       r"\(\vec{E}_A \gt \vec{E}_B;\ \vec{E}_C = \vec{E}_D\)",
       r"\(\vec{E}_A = \vec{E}_B;\ \vec{E}_C = \vec{E}_D\)",
       r"\(|\vec{E}_A| = |\vec{E}_B|;\ \vec{E}_C \gt \vec{E}_D\)"),
  ["A"],
  p("Due to both sheet total E zero at point A and B",
    "Due to sphere E more at point A than B",
    r"So \(E_A \gt E_B\)",
    "Due to both sheet total E are same at point C and D",
    r"So \(E_D \gt E_C\)"))

q(30, "System of Particles and Rotational Motion",
  p("Which of the following are correct expression for torque acting on a body?",
    r"A. \(\vec{\tau} = \vec{r} \times \vec{L}\)",
    r"B. \(\vec{\tau} = \frac{d}{dt}(\vec{r} \times \vec{p})\)",
    r"C. \(\vec{\tau} = \vec{r} \times \frac{d\vec{p}}{dt}\)",
    r"D. \(\vec{\tau} = I\vec{\alpha}\)",
    r"E. \(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"(\(\vec{r}\) = position vector; \(\vec{p}\) = linear momentum; \(\vec{L}\) = angular momentum; \(\vec{\alpha}\) = angular acceleration; I = moment of inertia; \(\vec{F}\) = force; t = time)",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "A, B, D and E only", "B, C, D and E only", "B, D and E only"),
  ["C"],
  p(r"\(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"\(\vec{F} = \frac{d\vec{P}}{dt}\)",
    r"\(\vec{\tau} = I\vec{\alpha}\)"))

q(31, "Kinetic Theory",
  p(r"The mean free path and the average speed of oxygen molecules at 300K and 1 atm are \(3 \times 10^{-7}\) m and 600 m/s, respectively. Find the frequency of its collisions."),
  opts(r"\(2 \times 10^{10}\)/s", r"\(9 \times 10^{5}\)/s", r"\(2 \times 10^{9}\)/s", r"\(5 \times 10^{8}\)/s"),
  ["C"],
  p(r"\(\lambda\)",
    r"\(v_{av} f = ?\)",
    r"\(\Delta t = \frac{\lambda}{v_{av}} = \frac{1}{f}\)",
    r"\(f = \frac{v_{av}}{\lambda}\)",
    r"\(= \frac{600}{3 \times 10^{-7}}\)",
    r"\(= 200 \times 10^{7}\)"))

at(4)

q(32, "Laws of Motion",
  p(r"If \(\vec{L}\) and \(\vec{P}\) represent the angular momentum and linear momentum respectively of a particle of mass 'm' having position vector as \(\vec{r} = a(\hat{i}\cos\omega t + \hat{j}\sin\omega t)\). The direction of force is"),
  opts(r"Opposite to the direction of \(\vec{r}\)", r"Opposite to the direction of \(\vec{P}\)",
       r"Opposite to the direction of \(\vec{L} \times \vec{P}\)", r"Opposite to the direction of \(\vec{L}\)"),
  ["A"],
  p(r"\(F = m\vec{a}\)",
    r"\(\vec{v} = a\omega\left\lbrace -\sin\omega t\,\hat{i} + \cos\omega t\,\hat{j}\right\rbrace\)",
    r"\(\vec{A} = a\omega^2\left[-\cos\omega t\,\hat{i} - \sin\omega t\,\hat{j}\right]\)",
    r"\(= -\omega^2\vec{r}\)",
    r"\(\vec{L} = \vec{r} \times \vec{p}\)",
    r"\(= ma \times a\omega\hat{k}\)"),
  note="Solution corrected: garbled velocity/acceleration lines rewritten and sign of −ω²r restored")

q(33, "Waves",
  p(r"In an experiment with a closed organ pipe, it is filled with water by \(\left(\frac{1}{5}\right)\)th of its volume. The frequency of the fundamental note will change by"),
  opts("20%", "-20%", "25%", "-25%"),
  ["C"],
  p(img(33, 4, (168, 655, 470, 768), "closed pipe of length l, and the same pipe with water filling l/5 leaving an air column 4l/5"),
    r"\(f = \frac{v}{4\ell} \times \frac{4}{4} \Rightarrow \frac{4v}{16\ell}\)",
    r"\(f' = \frac{v}{4\left(\frac{4\ell}{5}\right)} \Rightarrow \frac{5v}{16\ell}\)",
    r"% change in frequency \(= \frac{f' - f}{f} \times 100\)",
    r"\(\Rightarrow \frac{\frac{5v}{16\ell} - \frac{4v}{16\ell}}{\frac{4v}{16\ell}} \times 100\)",
    r"\(\Rightarrow \frac{1}{4} \times 100\)",
    "= 25%"))

q(34, "Electromagnetic Waves",
  p("A small mirror of mass m is suspended by a massless thread of length l. Then the small angle through which the thread will be deflected when a short pulse of laser of energy E falls normal on the mirror (c = speed of light in vacuum and g = acceleration due to gravity)"),
  opts(r"\(\theta = \frac{2E}{mc\sqrt{gl}}\)", r"\(\theta = \frac{E}{mc\sqrt{gl}}\)",
       r"\(\theta = \frac{E}{2mc\sqrt{gl}}\)", r"\(\theta = \frac{3E}{4mc\sqrt{gl}}\)"),
  ["A"],
  p("m, l, c, g",
    r"\(\theta = ?\)",
    img(34, 5, (180, 178, 335, 335), "mirror on a thread deflected through angle theta from the vertical"),
    r"\(\frac{2E}{c} = p\)",
    r"\(\frac{p^2}{2m} = mgl(1 - \cos\theta)\)",
    r"\(\frac{1}{2m} \times \frac{4E^2}{c^2} = mgl \times 2\sin^2\frac{\theta}{2}\)",
    r"\(\frac{4E^2}{2mc^2} = mgl \times 2 \times \frac{\theta^2}{4}\)",
    r"\(\theta^2 = \frac{4E^2}{m^2c^2g\ell}\)",
    r"\(\theta = \frac{2E}{mc} \times \frac{1}{\sqrt{g\ell}}\)"))

at(5)

q(35, "Oscillations",
  p(r"Two simple pendulums having lengths \(l_1\) and \(l_2\) with negligible string mass undergo angular displacements \(\theta_1\) and \(\theta_2\), from their mean positions, respectively. If the angular accelerations of both pendulums are same, then which expression is correct?"),
  opts(r"\(\theta_1 l_1^2 = \theta_2 l_2^2\)", r"\(\theta_1 l_2^2 = \theta_2 l_1^2\)",
       r"\(\theta_1 l_2 = \theta_2 l_1\)", r"\(\theta_1 l_1 = \theta_2 l_2\)"),
  ["C"],
  p(r"\(\alpha_1 = \alpha_2\)",
    r"\(\tau = I\alpha\)",
    r"\(= mg\sin\theta \times \ell\)",
    r"\(m\ell^2\alpha = mg \times \theta \cdot \ell\)",
    r"\(\alpha = \frac{mg\theta}{m\ell}\)",
    r"\(\alpha = \frac{g\theta}{\ell} \Rightarrow \alpha \propto \frac{\theta}{\ell}\)",
    r"\(\frac{\theta_1}{\ell_1} = \frac{\theta_2}{\ell_2}\)"))

q(36, "Atoms",
  p(r"Considering the Bohr model of hydrogen like atoms, the ratio of the radius of 5<sup>th</sup> orbit of the electron in \(\mathrm{Li^{2+}}\) and \(\mathrm{He^{+}}\) is"),
  opts(r"\(\frac{9}{4}\)", r"\(\frac{3}{2}\)", r"\(\frac{4}{9}\)", r"\(\frac{2}{3}\)"),
  ["D"],
  p(r"\(n_1 = 5\)",
    r"\(z_1 = 3\)",
    r"\(z_2 = 2\)",
    r"\(r \propto \frac{n^2}{z}\)",
    r"\(\frac{r_1}{r_2} = \frac{z_2}{z_1} = \frac{2}{3}\)"))

at(6)

q(37, "Alternating Current",
  p(r"An alternating current is represented by the equation, \(i = 100\sqrt{2}\sin(100\pi t)\) ampere. The RMS value of current and the frequency of the given alternating current are"),
  opts(r"\(\frac{100}{\sqrt{2}}\) A, 100 Hz", "100 A, 50 Hz", r"\(50\sqrt{2}\) A, 50 Hz", r"\(100\sqrt{2}\) A, 100 Hz"),
  ["B"],
  p(r"\(i_0 = 100\sqrt{2}\)",
    r"\(i_{rms} = 100\)",
    r"\(\omega = 100\pi = 2\pi f\)",
    r"\(f = 50\)"))

q(38, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The Boolean expression \(Y = A\overline{B}C + \overline{A}\,\overline{C}\) can be realised with which of the following gate configurations.",
    "A. One 3-input AND gate, 3 NOT gates and one 2-input OR gate, One 2-input AND gate,",
    "B. One 3-input AND gate, 1 NOT gate, One 2-input NOR gate and one 2-input OR gate",
    "C. 3-input OR gate, 3 NOT gates and one 2-input AND gate",
    "Choose the correct answer from the options given below:"),
  opts("A, C Only", "A, B, C Only", "B, C Only", "A, B Only"),
  ["D"],
  p(r"\(y = A\overline{B}C + \overline{A}\,\overline{C}\)",
    img(38, 6, (170, 820, 560, 930), "3-input AND gate with B inverted and a 2-input AND gate with A and C inverted, both feeding an OR gate giving y"),
    r"\(y = A\overline{B}C + \overline{A + C}\)",
    img(38, 6, (170, 990, 560, 1120), "3-input AND gate with B inverted, and A, C into an OR gate followed by a NOT gate, both feeding an OR gate giving y")))

at(7)

q(39, "Gravitation",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A:</strong> The kinetic energy needed to project a body of mass m from earth surface to infinity is \(\frac{1}{2}\)mgR, where R is the radius of earth.",
    "<strong>Reason R:</strong> The maximum potential energy of a body is zero when it is projected to infinity from earth surface.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is true but R is false",
       "Both A and R are true but R is NOT the correct explanation of A",
       "A is false but R is true",
       "Both A and R are true and R is the correct explanation of A"),
  ["C"],
  p(r"A \(\rightarrow\) False",
    r"\(KE = |U| = \frac{GMm}{R}\)",
    r"\(= \frac{gR^2m}{R}\)",
    r"maximum potential energy at \(\infty\).",
    r"R \(\rightarrow\) True"),
  note="Checked: Assertion as printed omits 'infinity is'; escape KE = mgR, so A is false and R true")

q(40, "Laws of Motion",
  p(r"A body of mass m is suspended by two strings making angles \(\theta_1\) and \(\theta_2\) with the horizontal ceiling with tensions \(T_1\) and \(T_2\) simultaneously. \(T_1\) and \(T_2\) are related by \(T_1 = \sqrt{3}T_2\), the angles \(\theta_1\) and \(\theta_2\) are"),
  opts(r"\(\theta_1 = 30^\circ\), \(\theta_2 = 60^\circ\) with \(T_2 = \frac{3mg}{4}\)",
       r"\(\theta_1 = 45^\circ\), \(\theta_2 = 45^\circ\) with \(T_2 = \frac{3mg}{4}\)",
       r"\(\theta_1 = 60^\circ\), \(\theta_2 = 30^\circ\) with \(T_2 = \frac{mg}{2}\)",
       r"\(\theta_1 = 30^\circ\), \(\theta_2 = 60^\circ\) with \(T_2 = \frac{4mg}{5}\)"),
  ["C"],
  p(img(40, 7, (185, 835, 365, 940), "mass m hanging from two strings, T2 at angle theta2 and T1 at angle theta1 with the horizontal"),
    r"\(T_1 = \sqrt{3}T_2\)",
    r"\(T_1\sin\theta_1 + T_2\sin\theta_2 = mg\)",
    r"\(T_1\cos\theta_1 = T_2\cos\theta_2\)",
    r"\(\sqrt{3}\cos\theta_1 = \cos\theta_2\)",
    r"\(\theta_1 = 60^\circ\)",
    r"\(\theta_2 = 30^\circ\)",
    r"\(\sqrt{3}T_2\sin 60^\circ + T_2\sin 30^\circ = mg\)",
    r"\(\left(\sqrt{3} \times \frac{\sqrt{3}}{2} + \frac{1}{2}\right)T_2 = mg\)",
    r"\(T_2 = \frac{mg}{2}\)"))

at(8)

q(41, "Mechanical Properties of Fluids",
  p(r"Two liquids A and B have \(\theta_A\) and \(\theta_B\) as contact angles in a capillary tube. If \(K = \cos\theta_A / \cos\theta_B\) then identify the correct statement;"),
  opts("K is negative, then liquid A has concave meniscus and liquid B has convex meniscus.",
       "K is negative, then liquid A and liquid B have concave meniscus.",
       "K is negative, then liquid A and liquid B have convex meniscus.",
       "K is zero, then liquid A has convex meniscus and liquid B has concave meniscus."),
  ["A"],
  p(r"For convex meniscus \(\cos\theta\) is negative and for concave meniscus \(\cos\theta\) is positive"))

q(42, "Current Electricity",
  p("Current passing through a wire as function of time is given as I(t) = 0.02 t + 0.01 A. The charge that will flow through the wire from t = 1 s to t = 2 s is"),
  opts("0.04 C", "0.02 C", "0.06 C", "0.07 C"),
  ["A"],
  p(r"\(q = \int i\,dt\)",
    r"\(= 0.02\frac{t^2}{2} + 0.01t\)",
    r"\(= 0.01 \times 3 + 0.01 \times 1\)",
    r"\(= 0.04\)"))

q(43, "Dual Nature of Radiation and Matter",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> In photoelectric effect, on increasing the intensity of incident light the stopping potential increases.",
    "<strong>Reason R:</strong> Increase in intensity of light increases the rate of photoelectrons emitted, provided the frequency of incident light is greater than threshold frequency.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("A is false but R is true",
       "Both A and R are true and R is the correct explanation of A",
       "A is true but R is false",
       "Both A and R are true but R is NOT the correct explanation of A"),
  ["A"],
  p(r"\(I \propto \nu \times N\)",
    r"If \(\nu\) is constant \(\Rightarrow I \propto N\)",
    r"\(eV_s = h\nu - \phi\)",
    r"\(\nu\) = frequency",
    "N = number of photon"))

q(44, "Electric Charges and Fields",
  p(r"Two small spherical balls of mass 10g each with charges \(-2\ \mu\)C and \(2\ \mu\)C, are attached to two ends of very light rigid rod of length 20 cm. The arrangement is now placed near an infinite non-conducting charge sheet with uniform charge density of 100 \(\mu\)C/m<sup>2</sup> such that length of rod makes an angle of 30° with electric field generated by charge sheet. Net torque acting on the rod is:",
    r"(Take \(\epsilon_0 = 8.85 \times 10^{-12}\ \mathrm{C^2/Nm^2}\))"),
  opts("2.24 Nm", "112 Nm", "1.12 Nm", "11.2 Nm"),
  ["C"],
  p(img(44, 9, (175, 138, 325, 228), "dipole moment P at 30 degrees to field E"),
    r"\(\tau = PE\sin\theta\)",
    r"\(= q \times \ell \times \frac{\sigma}{2\epsilon_0} \times \frac{1}{2}\)",
    r"\(= 2 \times 10^{-6} \times 0.2 \times \frac{100 \times 10^{-6}}{4\epsilon_0}\)",
    r"\(= \frac{0.4 \times 100}{4 \times 8.85}\)",
    r"\(= \frac{10}{8.85}\)",
    r"\(= 1.12\)"))

q(45, "Waves",
  p(r"Consider the sound wave travelling in ideal gases of He, \(\mathrm{CH_4}\), and \(\mathrm{CO_2}\). All the gases have same ratio \(\frac{P}{\rho}\), where P is the pressure and \(\rho\) is the density. The ratio of the speed of sound through the gases \(v_{He} : v_{CH_4} : v_{CO_2}\) is given by"),
  opts(r"\(\sqrt{\frac{5}{3}} : \sqrt{\frac{4}{3}} : \sqrt{\frac{7}{5}}\)",
       r"\(\sqrt{\frac{7}{5}} : \sqrt{\frac{5}{3}} : \sqrt{\frac{4}{3}}\)",
       r"\(\sqrt{\frac{4}{3}} : \sqrt{\frac{5}{3}} : \sqrt{\frac{7}{5}}\)",
       r"\(\sqrt{\frac{5}{3}} : \sqrt{\frac{4}{3}} : \sqrt{\frac{4}{3}}\)"),
  ["D"],
  p(r"\(v \propto \sqrt{\gamma}\)",
    r"\(\gamma = 1 + \frac{2}{f}\)",
    r"\(\mathrm{He} \Rightarrow f = 3\)",
    r"\(\mathrm{CH_4} \Rightarrow f = 6\)",
    r"\(\mathrm{CO_2} \Rightarrow f = 5\)",
    r"\(\gamma_1 = 1 + \frac{2}{3} = \frac{5}{3}\)",
    r"\(\gamma_2 = 1 + \frac{2}{6} = \frac{4}{3}\)",
    r"\(\gamma_3 = 1 + \frac{2}{5} = \frac{7}{5}\)",
    r"\(v_1 : v_2 : v_3 = \sqrt{\frac{5}{3}} : \sqrt{\frac{4}{3}} : \sqrt{\frac{7}{5}}\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 1)",
  note="NTA's answer is (4), which treats CO2 as a general polyatomic gas (gamma = 4/3). Own working: v = sqrt(gamma P/rho); He 5/3, CH4 (nonlinear) 4/3, CO2 rigid linear f = 5 gives 7/5, i.e. option (1), agreeing with Resonance.")

at(10)

q(46, "Electromagnetic Induction",
  p(r"Conductor wire ABCDE with each arm 10 cm in length is placed in magnetic field of \(\frac{1}{\sqrt{2}}\) Tesla, perpendicular to its plane. When conductor is pulled towards right with constant velocity of 10 cm/s, induced emf between points A and E is ______ mV.",
    img(46, 10, (455, 230, 760, 436), "wire A-B horizontal 10 cm, B-C and C-D each 10 cm with a 90 degree angle at C, D-E horizontal 10 cm, in a field of 1/root2 tesla into the page, velocity v to the right")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(E = Bv\ell\)",
    r"\(= \frac{1}{\sqrt{2}} \times 0.1 \times \frac{0.2}{\sqrt{2}} = \frac{0.02}{2} = 0.01\ \mathrm{V} = 10\ \mathrm{mV}\)"))

q(47, "Ray Optics and Optical Instruments",
  p(r"Distance between object and its image (magnified by \(-\frac{1}{3}\)) is 30 cm. The focal length of the mirror used is \(\left(\frac{x}{4}\right)\) cm, where magnitude of value of x is ______"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\(m = -\frac{1}{3} = -\frac{v}{u}\)",
    img(47, 10, (175, 770, 385, 945), "concave mirror with object O at distance x and image I at distance y from the mirror"),
    r"\(u = -x\)",
    r"\(v = -y\)",
    r"\(-\frac{1}{3} = -\frac{-y}{-x}\)",
    r"\(x = 3y\)",
    r"\(x - y = 30\)",
    r"\(2y = 30\)",
    r"\(y = 15\)",
    r"\(x = 45\)",
    r"\(\frac{1}{f} = \frac{1}{-x} + \frac{1}{-y}\)",
    r"\(= \frac{1}{-45} - \frac{1}{15}\)",
    r"\(= \frac{-4}{45}\)",
    r"\(f = -\frac{45}{4}\)"))

at(11)

q(48, "Electrostatic Potential and Capacitance",
  p(r"Four capacitors each of capacitance 16 \(\mu\)F are connected as shown in the figure. The capacitance between points A and B is: ______ (in \(\mu\)F).",
    img(48, 11, (425, 170, 755, 295), "network of four capacitors C between terminals A and B")),
  [],
  {"value": 64, "tolerance": 0},
  p(r"\(C_{eq} = 4C\)",
    r"\(= 4 \times 16\)",
    r"\(= 64\ \mu\mathrm{F}\)"))

q(49, "Mechanical Properties of Solids",
  p(r"Two slabs with square cross section of different materials (1, 2) with equal sides (l) and thickness \(d_1\) and \(d_2\) such that \(d_2 = 2d_1\) and \(l \gt d_2\). Considering lower edges of these slabs are fixed to the floor, we apply equal shearing force on the narrow faces. The angle of deformation is \(\theta_2 = 2\theta_1\). If the shear moduli of material 1 is \(4 \times 10^9\) N/m<sup>2</sup> then shear moduli of material 2 is \(x \times 10^9\) N/m<sup>2</sup>, where value of x is ______"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\eta = \frac{\text{stress}(\sigma)}{\text{strain}(\theta)}\)",
    r"\(\sigma = \frac{F}{A} = \frac{F}{\ell \times d}\)",
    img(49, 11, (170, 680, 460, 785), "slab of side l fixed to the floor with a shearing force applied at its top edge"),
    r"\(\eta = \frac{F \times \ell}{\ell \times d \times \theta}\)",
    r"\(\eta \propto \frac{1}{d \times \theta}\)",
    r"\(\frac{\eta_2}{\eta_1} = \frac{d_1}{d_2} \times \frac{\theta_1}{\theta_2}\)",
    r"\(\frac{\eta_2}{4 \times 10^9} = \frac{1}{2} \times \frac{1}{2}\)",
    r"\(\eta_2 = 10^9\)",
    r"\(x = 1\)"))

q(50, "System of Particles and Rotational Motion",
  p(r"A circular ring and a solid sphere having same radius roll down on an inclined plane from rest without slipping. The ratio of their velocities when reached at the bottom of the plane is \(\sqrt{\frac{x}{5}}\) where x = ______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{1}{2}mv^2\left(1 + \frac{k^2}{r^2}\right) = mgh\)",
    r"\(v \propto \frac{1}{\sqrt{1 + \frac{k^2}{r^2}}}\)",
    r"\(\frac{v_1}{v_2} = \sqrt{\frac{1 + \frac{2}{5}}{1 + 1}} = \sqrt{\frac{7}{5 \times 2}}\)",
    r"\(\frac{7}{10} = \frac{x}{5}\)",
    r"\(x = \frac{7}{2}\)",
    "= 3.5"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 7/2)",
  note="NTA's answer is 4. Own working: v^2 = 2gh/(1 + k^2/r^2); v_ring/v_sphere = sqrt((7/5)/2) = sqrt(3.5/5), so x = 3.5 (or 50/7 for the inverse ratio); neither gives 4.")

paper.save()
