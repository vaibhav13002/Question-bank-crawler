"""22 Jan 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Electric Charges and Fields",
  p(r"An electron is made to enter symmetrically between two parallel and equally but oppositely charged metal plates, each of 10 cm length. The electron emerges out of the electric field region with a horizontal component of velocity 10 m/s. If the magnitude of the electric field between the plates is 9.1 V/cm, then the vertical component of velocity of electron is (mass of electron \(= 9.1 \times 10^{-31}\) kg and charge of electron \(= 1.6 \times 10^{-19}\) C)"),
  opts(r"\(16 \times 10^{4}\) m/s", r"\(1 \times 10^{6}\) m/s", "0", r"\(16 \times 10^{6}\) m/s"),
  ["D"],
  p(img(26, 2, (170, 380, 510, 630), "path of the electron between the plates"),
    r"\(\Rightarrow t = \frac{\ell}{V_x} = \frac{10 \times 10^{-2}}{10^{6}} = 10^{-7}\)",
    r"\(\Rightarrow V_y = u_y + a_y t\)",
    r"\(\Rightarrow V_y = 0 + \frac{eE}{m} \times 10^{-7}\)",
    r"\(\Rightarrow V_y = \frac{1.6 \times 10^{-19}}{9.1 \times 10^{-31}} \times 9.1 \times 10^{-2} \times 10^{-7}\)",
    r"\(\Rightarrow V_y = 16 \times 10^{6}\)"),
  status="NEEDS_REVIEW",
  note="Source error: the question says 10 m/s but the solution uses 10^6 m/s; the solution writes E as 9.1 × 10^-2 where 9.1 × 10^2 V/m is needed for 16 × 10^6.")

q(27, "Thermal Properties of Matter",
  p(r"An amount of ice of mass \(10^{-3}\) kg and temperature \(-10^\circ\)C is transformed to vapour of temperature \(110^\circ\)C by applying heat. The total amount of work required for this conversion is, (Take, specific heat of ice \(= 2100\ \text{J kg}^{-1}\text{K}^{-1}\), specific heat of water \(= 4180\ \text{J kg}^{-1}\text{K}^{-1}\), specific heat of steam \(= 1920\ \text{J kg}^{-1}\text{K}^{-1}\), latent heat of ice \(= 3.35 \times 10^{5}\ \text{J kg}^{-1}\) and latent heat of steam \(= 2.25 \times 10^{6}\ \text{J kg}^{-1}\))"),
  opts("3043 J", "3003 J", "3024 J", "3022 J"),
  ["A"],
  p(r"Steps: (1) ice \(-10^\circ\)C to \(0^\circ\)C, (2) melting at \(0^\circ\)C, (3) water \(0^\circ\)C to \(100^\circ\)C, (4) boiling at \(100^\circ\)C, (5) steam \(100^\circ\)C to \(110^\circ\)C.",
    r"\(\Delta Q_1 = m \times S_I \times \Delta T = 10^{-3} \times 2100 \times 10 = 21\ \text{J}\)",
    r"\(\Delta Q_2 = m \times L_f = 10^{-3} \times 3.35 \times 10^{5} = 335\ \text{J}\)",
    r"\(\Delta Q_3 = m \times S_w \times \Delta T = 10^{-3} \times 4180 \times 100 = 418\ \text{J}\)",
    r"\(\Delta Q_4 = m \times L_v = 10^{-3} \times 2.25 \times 10^{6} = 2250\ \text{J}\)",
    r"\(\Delta Q_5 = m \times S_v \times \Delta T = 10^{-3} \times 1920 \times 10 = 19.2\ \text{J}\)",
    r"\(\Delta Q_{net} = 3043.2\ \text{J}\)"),
  note="The source shows the five steps as a number-line figure; written out as text here.")

at(3)

q(28, "Ray Optics and Optical Instruments",
  p(r"Given is a thin convex lens of glass (refractive index \(\mu\)) and each side having radius of curvature \(R\). One side is polished for complete reflection. At what distance from the lens, an object be placed on the optic axis so that the image gets formed on the object itself?"),
  opts(r"\(\mu R\)", r"\(R/(2\mu - 1)\)", r"\(R/(2\mu - 3)\)", r"\(R/\mu\)"),
  ["B"],
  p(r"\(P_{eq} = 2P_\ell + P_m\)",
    r"\(-\frac{1}{f_{eq}} = \frac{2}{f_\ell} - \frac{1}{f_m} = \frac{4(\mu - 1)}{R} - \frac{2}{-R} = \frac{1}{R}(4\mu - 4 + 2)\)",
    r"\(-\frac{1}{f_{eq}} = \frac{1}{R}(4\mu - 2) \Rightarrow \frac{1}{f_{eq}} = \frac{-1}{R}(4\mu - 2)\)",
    r"\(R_{object} = 2f_{eq} = -2\left(\frac{R}{4\mu - 2}\right) = \frac{-R}{2\mu - 1}\)"),
  note="The source has an intermediate line 'f_eq = R/2' that contradicts the next line; left out.")

q(29, "Units and Measurement",
  p(r"If \(B\) is magnetic field and \(\mu_0\) is permeability of free space, then the dimensions of \((B/\mu_0)\) is"),
  opts(r"\(\mathrm{MT^{-2}A^{-1}}\)", r"\(\mathrm{LT^{-2}A^{-1}}\)", r"\(\mathrm{ML^{2}T^{-2}A^{-1}}\)", r"\(\mathrm{L^{-1}A}\)"),
  ["D"],
  p(r"\(B = \mu_0 n i\)", r"\(\left[\frac{B}{\mu_0}\right] = [ni] = \mathrm{L^{-1}A^{1}}\)"))

q(30, "Current Electricity",
  p("Given below are two statements:",
    "<strong>Statement-I:</strong> The equivalent emf of two non-ideal batteries connected in parallel is smaller than either of the two emfs.",
    "<strong>Statement-II:</strong> The equivalent internal resistance of two non-ideal batteries connected in parallel is smaller than the internal resistance of either of the two batteries.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both Statement-I and Statement-II are false", "Both Statement-I and Statement-II are true",
       "Statement-I is false but Statement-II is true", "Statement-I is true but Statement-II is false"),
  ["C"],
  p(r"\[\varepsilon = \frac{\frac{\varepsilon_1}{r_1} + \frac{\varepsilon_2}{r_2}}{\frac{1}{r_1} + \frac{1}{r_2}}\]"))

at(4)

q(31, "Electric Charges and Fields",
  p(r"A line charge of length \(\frac{a}{2}\) is kept at the centre of an edge BC of a cube ABCDEFGH having edge length \(a\) as shown in the figure. If the density of line charge is \(\lambda\) C per unit length, then the total electric flux through all the faces of the cube will be ______. (Take \(\varepsilon_0\) as the free space permittivity)",
    img(31, 4, (400, 230, 680, 490), "cube ABCDEFGH with a line charge on edge BC")),
  opts(r"\(\frac{\lambda a}{4\varepsilon_0}\)", r"\(\frac{\lambda a}{8\varepsilon_0}\)", r"\(\frac{\lambda a}{16\varepsilon_0}\)", r"\(\frac{\lambda a}{2\varepsilon_0}\)"),
  ["B"],
  p(r"Total charge inside the cube \(= \frac{\lambda \frac{a}{2}}{4} = \frac{\lambda a}{8}\)",
    r"\(\therefore \phi = \frac{q_{in}}{\varepsilon_0} = \frac{\lambda a}{8\varepsilon_0}\)"))

q(32, "Dual Nature of Radiation and Matter",
  p("The work functions of cesium (Cs) and lithium (Li) metals are 1.9 eV and 2.5 eV, respectively. If we incident a light of wavelength 550 nm on these two metal surfaces, then photo-electric effect is possible for the case of"),
  opts("Li only", "Neither Cs nor Li", "Both Cs and Li", "Cs only"),
  ["D"],
  p(r"\(E = \frac{1240}{\lambda} = \frac{1240}{550} \approx 2.25\ \text{eV}\)"))

q(33, "Wave Optics",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<strong>Assertion-(A):</strong> If Young's double slit experiment is performed in an optically denser medium than air, then the consecutive fringes come closer.",
    "<strong>Reason-(R):</strong> The speed of light reduces in an optically denser medium than air while its frequency does not change.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is true but (R) is false",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)", "(A) is false but (R) is true"),
  ["A"],
  p(r"\(\beta\) (fringe width) \(= \frac{\lambda D}{d}\)",
    r"In denser medium, \(\lambda \downarrow \Rightarrow \beta \downarrow \Rightarrow\) fringes come closer",
    r"Also, \(\mu = \frac{c}{v} \Rightarrow v = \frac{c}{\mu}\)",
    r"Frequency remains same, \(\Rightarrow \mu = \frac{\lambda_{vac} f}{\lambda_{med} f} \Rightarrow \lambda_{med} = \frac{\lambda_{vac}}{\mu}\)"))

at(5)

q(34, "Current Electricity",
  p(img(34, 5, (175, 470, 475, 685), "potentiometer circuit with 0.9 V cell"),
    r"Sliding contact of a potentiometer is in the middle of the potentiometer wire having resistance \(R_p = 1\,\Omega\) as shown in the figure. An external resistance of \(R_e = 2\,\Omega\) is connected via the sliding contact. The electric current in the circuit is:"),
  opts("0.3 A", "0.9 A", "1.0 A", "1.35 A"),
  ["C"],
  p("The circuit can be considered as",
    img(34, 5, (245, 880, 550, 1085), "equivalent circuit"),
    r"\(\therefore R_{eq} = 0.5 + \frac{0.5 \times 2}{2 + 0.5} = \left(\frac{5}{10} + \frac{10}{25}\right)\Omega = \frac{45}{50} = \frac{9}{10} = 0.9\)",
    r"\(\therefore i = \frac{0.9}{0.9} = 1\ \text{A}\)"))

at(6)

q(35, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following circuits represents a forward biased diode",
    img(35, 6, (165, 150, 1000, 545), "five diode circuits (A) to (E)"),
    "Choose the correct answer from the options given below"),
  opts("(C) and (E) only", "(B), (C) and (E) only", "(A) and (D) only", "(B), (D) and (E) only"),
  ["B"], None,
  note="No solution in the source.")

q(36, "Waves",
  p(r"A closed organ and an open organ tube are filled by two different gases having same bulk modulus but different densities \(\rho_1\) and \(\rho_2\) respectively. The frequency of 9<sup>th</sup> harmonic of closed tube is identical with 4<sup>th</sup> harmonic of open tube. If the length of the closed tube is 10 cm and the density ratio of the gases is \(\rho_1 : \rho_2 = 1 : 16\), then the length of the open tube is:"),
  opts(r"\(\frac{20}{7}\) cm", r"\(\frac{15}{7}\) cm", r"\(\frac{15}{9}\)", r"\(\frac{20}{9}\)"),
  ["D"],
  p(r"9<sup>th</sup> harmonic of closed pipe \(= \frac{9V_1}{4\ell_1}\)",
    r"4<sup>th</sup> harmonic of open pipe \(= \frac{2V_2}{\ell_2}\)",
    r"\(\therefore \frac{9V_1}{4\ell_1} = \frac{2V_2}{\ell_2}\)",
    r"\(\therefore \frac{9}{4\ell_1}\sqrt{\frac{B}{\rho_1}} = \frac{2}{\ell_2}\sqrt{\frac{B}{\rho_2}} \Rightarrow \frac{\ell_2}{\ell_1} = \frac{8}{9}\sqrt{\frac{\rho_1}{\rho_2}}\)",
    r"\(\ell_2 = \ell_1 \times \frac{8}{9} \times \frac{1}{4} = \frac{20}{9}\) cm"))

at(7)

q(37, "Work, Energy and Power",
  p(r"A bob of mass \(m\) is suspended at a point O by a light string of length \(\ell\) and left to perform vertical motion (circular) as shown in figure. Initially, by applying horizontal velocity \(v_0\) at the point 'A', the string becomes slack when, the bob reaches at the point 'D'. The ratio of the kinetic energy of the bob at the points B and C is ____",
    img(37, 7, (455, 215, 700, 470), "vertical circle with points A, B, C, D")),
  opts("3", "4", "1", "2"),
  ["D"],
  p(r"\(\frac{1}{2}mv_A^2 = \frac{1}{2}mv_B^2 + mgh\)",
    r"\(\Rightarrow \frac{1}{2}m(5g\ell) = \frac{1}{2}mv_B^2 + mg\frac{\ell}{2}\)",
    r"\(\Rightarrow \frac{5mg\ell}{2} - \frac{mg\ell}{2} = KE_B \Rightarrow KE_B = 2mg\ell\)",
    r"\(\frac{1}{2}mv_C^2 = \frac{1}{2}mv_D^2 + mg\frac{\ell}{2}\)",
    r"\(\Rightarrow KE_C = \frac{1}{2}mg\ell + mg\frac{\ell}{2} = mg\ell\)",
    r"\(\Rightarrow \frac{KE_B}{KE_C} = \frac{2mg\ell}{mg\ell} = 2\)"))

q(38, "Ray Optics and Optical Instruments",
  p(r"In the diagram given below, there are three lenses formed. Considering negligible thickness of each of them as compared to \(|R_1|\) and \(|R_2|\) i.e., the radii of curvature for upper and lower surfaces of the glass lens, the power of the combination is _____",
    img(38, 7, (400, 1095, 770, 1285), "container with water, glass and water layers")),
  opts(r"\(-\frac{1}{6}\left(\frac{1}{|R_1|} - \frac{1}{|R_2|}\right)\)", r"\(\frac{1}{6}\left(\frac{1}{|R_1|} + \frac{1}{|R_2|}\right)\)",
       r"\(\frac{1}{6}\left(\frac{1}{|R_1|} - \frac{1}{|R_2|}\right)\)", r"\(-\frac{1}{6}\left(\frac{1}{|R_1|} + \frac{1}{|R_2|}\right)\)"),
  ["A"],
  p(img(38, 8, (170, 140, 520, 390), "the three lenses p1, p2, p3"),
    r"\(\Rightarrow p_{eq} = p_1 + p_2 + p_3\)",
    r"\(\Rightarrow p_1 = \left(\frac{4}{3} - 1\right)\left(\frac{1}{\infty} - \frac{1}{-|R_1|}\right) = \frac{1}{3|R_1|}\)",
    r"\(\Rightarrow p_2 = \left(\frac{1}{2}\right)\left(\frac{1}{-|R_1|} - \frac{1}{-|R_2|}\right)\)",
    r"\(\Rightarrow p_3 = \left(\frac{1}{3}\right)\left(\frac{1}{-|R_2|} - \frac{1}{\infty}\right) = -\frac{1}{3|R_2|}\)",
    r"\(\Rightarrow p_{eq} = \frac{1}{3}\left(\frac{1}{|R_1|} - \frac{1}{|R_2|}\right) - \frac{1}{2}\left(\frac{1}{|R_1|} - \frac{1}{|R_2|}\right) = -\frac{1}{6}\left(\frac{1}{|R_1|} - \frac{1}{|R_2|}\right)\)"))

at(8)

q(39, "System of Particles and Rotational Motion",
  p("A uniform circular disc of radius 'R' and mass 'M' is rotating about an axis perpendicular to its plane and passing through its centre. A small circular part of radius R/2 is removed from the original disc as shown in the figure. Find the moment of inertia of the remaining part of the original disc about the axis as given above.",
    img(39, 8, (505, 1055, 670, 1222), "disc with a circular part removed")),
  opts(r"\(\frac{7}{32}MR^2\)", r"\(\frac{17}{32}MR^2\)", r"\(\frac{9}{32}MR^2\)", r"\(\frac{13}{32}MR^2\)"),
  ["D"],
  p(r"\(I = \frac{MR^2}{2} - \left[\frac{\frac{M}{4}\left(\frac{R}{2}\right)^2}{2} + \frac{M}{4}\left(\frac{R}{2}\right)^2\right]\)",
    r"\(I = \frac{13}{32}MR^2\)"))

at(9)

q(40, "Electrostatic Potential and Capacitance",
  p(r"A parallel-plate capacitor of capacitance \(40\ \mu\text{F}\) is connected to a 100 V power supply. Now the intermediate space between the plates is filled with a dielectric material of dielectric constant \(K = 2\). Due to the introduction of dielectric material, the extra charge and the change in the electrostatic energy in the capacitor, respectively, are"),
  opts("4 mC and 0.2 J", "2 mC and 0.4 J", "8 mC and 2.0 J", "2 mC and 0.2 J"),
  ["A"],
  p(r"\(\Delta q = (KC - C)V = 40 \times 10^{-6} \times 100 = 4000 \times 10^{-3} = 4\ \text{mC}\)",
    r"\(\Delta U = \frac{1}{2}C'V^2 - \frac{1}{2}CV^2 = \frac{1}{2}(K - 1)CV^2 = \frac{1}{2}CV^2(2 - 1)\)",
    r"\(= \frac{1}{2}CV^2 = \frac{1}{2} \times 40 \times 10^{-6} \times 10000 = 0.2\ \text{J}\)"),
  note="Source writes 4000 × 10^-3 for 4 mC (should be 4 × 10^-3 C); kept as printed.")

q(41, "Current Electricity",
  p(r"Which of the following resistivity (\(\rho\)) v/s temperature (T) curves is most suitable to be used in wire bound standard resistors?"),
  opts(*(img(41, 9, box, f"graph {i} of resistivity against temperature") for i, box in enumerate([
      (175, 875, 505, 1070), (600, 875, 985, 1070), (175, 1075, 505, 1265), (600, 1075, 985, 1265)], 1))),
  ["C"],
  p("Resistivity is independent of temperature for wire bound resistors"))

at(10)

q(42, "Atoms",
  p(r"An electron in the ground state of the hydrogen atom has the orbital radius of \(5.3 \times 10^{-11}\) m while that for the electron in third excited state is \(8.48 \times 10^{-10}\) m. The ratio of the de Broglie wavelengths of electron in the ground state to that in the excited state is"),
  opts("16", "4", "9", "3"),
  ["B"],
  p(r"\(\lambda = \frac{h}{mv}\), \(mvr = \frac{nh}{2\pi} \Rightarrow mv = \frac{nh}{2\pi r}\)",
    r"\(\lambda = \frac{2\pi r h}{nh} \Rightarrow \lambda \propto \frac{r}{n}\)",
    r"\(\frac{\lambda_1}{\lambda_4} = \frac{r_1 n_4}{n_1 r_4} = \frac{5.3 \times 10^{-11} \times 4}{1 \times 84.8 \times 10^{-11}} = \frac{1}{4}\)",
    "Note: Most appropriate answer will be option (2)"),
  status="NEEDS_REVIEW",
  note="The working gives 1/4, which is not an option; Resonance picks option (2) as 'most appropriate'. Check against NTA's final key.")

q(43, "Thermal Properties of Matter",
  p("Two spherical bodies of same materials having radii 0.2 m and 0.8 m are placed in same atmosphere. The temperature of the smaller body is 800 K and temperature of the bigger body is 400 K. If the energy radiated from the smaller body is E, the energy radiated from the bigger body is (assume, effect of the surrounding temperature to be negligible),"),
  opts("256 E", "64 E", "E", "16 E"),
  ["C"],
  p(r"\(\frac{dq}{dt} = \sigma e A T^4 \Rightarrow P \propto AT^4\)",
    r"\(\frac{P_{smaller}}{P_{larger}} = \frac{(0.2)^2 \times 800^4}{(0.8)^2 \times 400^4} = \frac{1}{16} \times 16 = 1\)",
    r"\(\therefore P_{larger} = P_{smaller}\)"))

q(44, "Experimental Skills",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> In a vernier callipers, one vernier scale division is always smaller than one main scale division.",
    "<strong>Statement II:</strong> The vernier constant is given by one main scale division multiplied by the number of vernier scale divisions.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Both Statement I and Statement II are true"),
  ["A"],
  p("In general one vernier scale division is smaller than one main scale division but in some modified cases it may be not correct. Also least count is given by one main scale division/number of vernier scale division for normal vernier calliper"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: option 2)",
  note="NTA's answer is (1); Resonance answers (2) and its solution argues for (2). Answer set to NTA's.")

at(11)

q(45, "Gravitation",
  p(r"A small point of mass m is placed at a distance 2R from the centre 'O' of a big uniform solid sphere of mass M and radius R. The gravitational force on 'm' due to M is \(F_1\). A spherical part of radius R/3 is removed from the big sphere as shown in the figure and the gravitational force on m due to remaining part of M is found to be \(F_2\). The value of ratio \(F_1 : F_2\) is",
    img(45, 11, (460, 215, 760, 420), "sphere with a cavity and a point mass at 2R")),
  opts("16 : 9", "12 : 11", "11 : 10", "12 : 9"),
  ["B"],
  p(r"\(F_1 = \frac{GMm}{(2R)^2}\) ...(i)",
    r"\(F_2 = \frac{GMm}{(2R)^2} - \frac{G\left(\frac{M}{27}\right)m}{\left(\frac{4R}{3}\right)^2}\)",
    r"\(F_2 = \frac{11}{48}\frac{GMm}{R^2}\) ...(ii)",
    r"\(F_1 : F_2 = 12 : 11\)"))

q(46, "Mechanical Properties of Fluids",
  p("Two soap bubbles of radius 2 cm and 4 cm, respectively, are in contact with each other. The radius of curvature of the common surface, in cm, is"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(r = \frac{r_1 \cdot r_2}{r_1 - r_2} = \frac{2 \cdot 4}{4 - 2} = 4\) cm"))

q(47, "System of Particles and Rotational Motion",
  p(r"The position vectors of two 1 kg particles, (A) and (B), are given by \(\vec{r}_A = (\alpha_1 t^2 \hat{i} + \alpha_2 t \hat{j} + \alpha_3 t \hat{k})\) m and \(\vec{r}_B = (\beta_1 t \hat{i} + \beta_2 t^2 \hat{j} + \beta_3 t \hat{k})\) m respectively; (\(\alpha_1 = 1\ \text{m/s}^2\), \(\alpha_2 = 3n\ \text{m/s}\), \(\alpha_3 = 2\ \text{m/s}\), \(\beta_1 = 2\ \text{m/s}\), \(\beta_2 = -1\ \text{m/s}^2\), \(\beta_3 = 4p\ \text{m/s}\)), where t is time, n and p are constants. At t = 1 s, \(|\vec{V}_A| = |\vec{V}_B|\) and velocities \(\vec{V}_A\) and \(\vec{V}_B\) of the particles are orthogonal to each other. At t = 1 s, the magnitude of angular momentum of particle (A) with respect to the position of particle (B) is \(\sqrt{L}\ \text{kg m}^2\text{s}^{-1}\), the value of L is ______"),
  [], {"value": 90, "tolerance": 0},
  p(r"\(\vec{V}_A = (2t\hat{i} + 3n\hat{j} + 2\hat{k})\), \(\vec{V}_B = (2\hat{i} - 2t\hat{j} + 4p\hat{k})\)",
    r"\(\vec{V}_A \cdot \vec{V}_B = 0 \Rightarrow 4 - 6n + 8p = 0 \Rightarrow 2 - 3n + 4p = 0 \Rightarrow 3n = 2 + 4p\)",
    r"\(|\vec{V}_A| = |\vec{V}_B| \Rightarrow 4 + 9n^2 + 4 = 4 + 4 + 16p^2\)",
    r"\(p = \frac{-1}{4} \Rightarrow n = \frac{1}{3}\)",
    r"\(\vec{L} = m_A(\vec{r}_{A/B} \times \vec{V}_A)\)",
    r"\(\vec{r}_{A/B} = (\alpha_1 - \beta_1)\hat{i} + (\alpha_2 - \beta_2)\hat{j} + (\alpha_3 - \beta_3)\hat{k} = (1 - 2)\hat{i} + (1 + 1)\hat{j} + 3\hat{k}\)",
    r"\(\vec{L} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & 2 & 3 \\ 2 & 1 & 2 \end{vmatrix} = \hat{i} + 8\hat{j} - 5\hat{k}\)",
    r"\(|\vec{L}| = \sqrt{1 + 64 + 24} = \sqrt{90}\)"),
  note="Source typo kept: √(1 + 64 + 24) should be √(1 + 64 + 25); the answer 90 is right.")

at(12)

q(48, "Motion in a Plane",
  p(r"A particle is projected at an angle of \(30^\circ\) from horizontal at a speed of 60 m/s. The height traversed by the particle in the first second is \(h_0\) and height traversed in the last second, before it reaches the maximum height, is \(h_1\). The ratio \(h_0 : h_1\) is ______ [Take, \(g = 10\ \text{m/s}^2\)]"),
  [], {"value": 5, "tolerance": 0},
  p(r"Vertical component of velocity \(= 60 \sin 30^\circ = 30\) m/s",
    r"\(S_1 = 30 \times 1 - \frac{1}{2} \times 10 \times 1 = 25\)",
    r"\(S_3 = 30 + \left(\frac{-10}{2}\right) \times (2 \times 3 - 1) = 5\)",
    r"\(\frac{S_1}{S_3} = \frac{25}{5} = 5\)"),
  note="The source's small velocity diagram is written as text; the source labels the last ratio S1/S2.")

at(13)

q(49, "Ray Optics and Optical Instruments",
  p(r"The driver sitting inside a parked car is watching vehicles approaching from behind with the help of his side view mirror, which is a convex mirror with radius of curvature R = 2 m. Another car approaches him from behind with a uniform speed of 90 km/hr. When the car is at a distance of 24 m from him, the magnitude of the acceleration of the image of the car in the side view mirror is 'a'. The value of 100a is ______ m/s<sup>2</sup>."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(v = \frac{uf}{u - f} = \frac{-24 \cdot 1}{-24 - 1} = \frac{24}{25}\)",
    r"\(m = \frac{-v}{u} = -\frac{24}{25(-24)} = \frac{1}{25}\)",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(v_I = -m^2 v_0 = \frac{-1}{(25)^2} \cdot 25 = \frac{-1}{25}\)",
    r"Differentiating: \(\frac{-1}{v^2}\left(\frac{dv}{dt}\right) + \frac{1}{u^2}\left(\frac{du}{dt}\right) = 0 \quad \left[\frac{dv}{dt} = v_I;\ \frac{du}{dt} = v_0\right]\)",
    r"\(\frac{+2}{v^3}(v_I)^2 - \frac{1}{v^2}a_I - \frac{2}{u^3}(v_0)^2 + \frac{1}{u^2}a_0 = 0\)",
    r"\(\frac{a_I}{v^2} = \frac{2}{v^3}v_I^2 - \frac{2}{u^3}v_0^2 \Rightarrow a_I = \frac{2}{v}v_I^2 - \frac{2v^2}{u^3}v_0^2\)",
    r"\(= \frac{2 \cdot 25}{24} \cdot \frac{1}{25} \cdot \frac{1}{25} - \frac{2}{(24)^3} \cdot \frac{24}{25} \cdot \frac{24}{25} \cdot 25 \cdot 25\)",
    r"\(a_I = \frac{2}{24 \cdot 25} - \frac{2}{24} = \frac{2}{24} \cdot \frac{-24}{25} = \frac{-2}{25}\)",
    r"\(100\,a_I = \frac{2}{25} \times 100 = 8\)"))

at(14)

q(50, "Thermal Properties of Matter",
  p(r"Three conductors of same length having thermal conductivity \(k_1\), \(k_2\) and \(k_3\) are connected as shown in figure.",
    img(50, 14, (465, 170, 735, 325), "three conductors between 100 °C and 0 °C"),
    r"Area of cross sections of 1st and 2nd conductor are same and for 3rd conductor it is double of the 1st conductor. The temperatures are given in the figure. In steady state condition, the value of \(\theta\) is ______ °C. (Given: \(k_1 = 60\ \text{J s}^{-1}\text{m}^{-1}\text{K}^{-1}\), \(k_2 = 120\ \text{J s}^{-1}\text{m}^{-1}\text{K}^{-1}\), \(k_2 = 135\ \text{J s}^{-1}\text{m}^{-1}\text{K}^{-1}\))"),
  [], {"value": 40, "tolerance": 0},
  p(img(50, 14, (170, 455, 600, 610), "equivalent thermal resistances"),
    r"\(R_1 = \frac{2L}{K_1 A}\), \(R_2 = \frac{2L}{K_2 A}\), \(R_3 = \frac{L}{K_3 A}\)",
    r"\(\frac{\theta - 100}{\frac{R_1 R_2}{R_1 + R_2}} + \frac{\theta - 0}{R_3} = 0\)",
    r"\(\theta = 40\)"),
  note="Source typo kept: the third conductivity is printed as k2 = 135; it is k3.")


paper.save()
