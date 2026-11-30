"""1 Feb 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-02-01-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("If the velocity of light c, universal gravitational constant G and Planck's constant h are chosen as fundamental quantities. The dimensions of mass in the new system is :"),
  opts(r"\([h^1c^1G^{-1}]\)", r"\([h^{-1/2}c^{1/2}G^{1/2}]\)", r"\([h^{1/2}c^{1/2}G^{-1/2}]\)", r"\([h^{1/2}c^{-1/2}G^{1}]\)"),
  ["C"],
  p(r"\([M] = [G]^a [h]^b [C]^c\)",
    r"\([G] = [M^{-1}L^3T^{-2}]\);  \([h] = [ML^2T^{-1}]\)",
    r"\([C] = [LT^{-1}]\)",
    r"\([M] = [M^{-1}L^3T^{-2}]^a [ML^2T^{-1}]^b [LT^{-1}]^c\)",
    r"\(= M^{-a+b}\, L^{3a+2b+c}\, T^{-2a-b-c}\)",
    r"\(-a + b = 1\)",
    r"\(3a + 2b + c = 0\)",
    r"\(-2a - b - c = 0\)",
    r"\(a = \frac{-1}{2}\)",
    r"\(b = 1/2\)",
    r"\(c = 1/2 \Rightarrow [M] = [h^{1/2}c^{1/2}G^{-1/2}]\)"))

q(2, "Current Electricity",
  p("Equivalent resistance between the adjacent corners of a regular n–sided polygon of uniform wire of resistance R would be :"),
  opts(r"\(\frac{(n-1)R}{(2n-1)}\)", r"\(\frac{(n-1)R}{n}\)", r"\(\frac{n^2R}{n-1}\)", r"\(\frac{(n-1)R}{n^2}\)"),
  ["D"],
  p("Total resistance = R",
    r"Resistance of each edge \(= \frac{R}{n}\)",
    img(2, 3, (170, 205, 440, 375), "two paths between adjacent corners A and B: one edge of resistance R/n directly, and the other n-1 edges in series of resistance R/n (n-1)"),
    r"\((R_{eq})_{AB} = \frac{\frac{R}{n}(n-1) \times \frac{R}{n}}{\frac{R}{n}(n-1) + \frac{R}{n}} = \frac{\frac{(n-1)}{n^2} \times R^2}{R} = \frac{(n-1)R}{n^2}\)",
    r"\(R_{eq} = \frac{(n-1)R}{n^2}\)"))

at(3)

q(3, "Gravitation",
  p("The escape velocities of two planets A and B are in the ratio 1 : 2. If the ratio of their radii respectively is 1 : 3, then the ratio of acceleration due to gravity of planet A to the acceleration of gravity of planet B will be :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{4}\)", r"\(\frac{4}{3}\)"),
  ["C"],
  p(r"\(v_e = \sqrt{2gR_e}\)",
    r"\(\frac{v_{e_1}}{v_{e_2}} = \sqrt{\frac{g_1R_1}{g_2R_2}}\)",
    r"\(\frac{1}{2} = \sqrt{\frac{g_1}{g_2}\left(\frac{1}{3}\right)}\)",
    r"\(\frac{1}{4} = \frac{g_1}{g_2} \times \frac{1}{3}\)",
    r"\(\frac{g_1}{g_2} = \frac{3}{4}\)"))

at(4)

q(4, "Electrostatic Potential and Capacitance",
  p("Given below are two statements : One is labelled as Assertion A and the other is labelled as Reason R.",
    "<strong>Assertion A :</strong> Two metallic spheres are charged to the same potential. One of them is hollow and another is solid, and both have the same radii. Solid sphere will have lower charge than the hollow one.",
    "<strong>Reason R :</strong> Capacitance of metallic spheres depend on the radii of spheres.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both A and R are true and R is the correct explanation of A", "Both A and R are true but R is not the correct explanation of A",
       "A is true but R is false", "A is false but R is true"),
  ["D"],
  None)

q(5, "Dual Nature of Radiation and Matter",
  p(r"The threshold frequency of a metal is \(f_0\). When the light of frequency \(2f_0\) is incident on the metal plate, the maximum velocity of photoelectrons is \(v_1\). When the frequency of incident radiation is increased to \(5f_0\), the maximum velocity of photoelectrons emitted is \(v_2\). The ratio of \(v_1\) to \(v_2\) is :"),
  opts(r"\(\frac{v_1}{v_2} = \frac{1}{8}\)", r"\(\frac{v_1}{v_2} = \frac{1}{4}\)", r"\(\frac{v_1}{v_2} = \frac{1}{16}\)", r"\(\frac{v_1}{v_2} = \frac{1}{2}\)"),
  ["D"],
  p(r"When h is the plank's constant and f is the incident frequency, \(f_0\) threshold frequency of metal and KE is the kinetic energy of photoelectron",
    r"For \(2f_0\)",
    r"\(h(2f_0) = hf_0 + KE_1 \Rightarrow KE_1 = hf_0\)  \(\ldots\)(I)",
    r"For \(5f_0\)",
    r"\(h(5f_0) = hf_0 + KE_2 \Rightarrow KE_2 = 4hf_0\)  \(\ldots\)(II)",
    "divide (I) by (II)",
    r"\(\frac{KE_1}{KE_2} = \frac{\frac{1}{2}mv_1^2}{\frac{1}{2}mv_2^2} = \frac{hf_0}{4hf_0} \Rightarrow \frac{v_1^2}{v_2^2} = \frac{1}{4} \Rightarrow \frac{v_1}{v_2} = \frac{1}{2}\)"))

at(5)

q(6, "Laws of Motion",
  p("Figures (a), (b), (c) and (d) show variation of force with time.",
    img(6, 5, (170, 585, 830, 1085), "four force-time graphs. Fig (a): F rises linearly from 0 to 0.5 N at the middle and falls back to 0 at 1.0 s (triangle). Fig (b): constant F = 0.5 N from 0 to 2.0 s. Fig (c): F falls linearly from 0.75 N at t = 0 to 0 at 1.0 s. Fig (d): F rises linearly from 0 to 0.5 N at 2.0 s, then drops to 0"),
    "The impulse is highest in figure."),
  opts("Figure (b)", "Figure (c)", "Figure (a)", "Figure (d)"),
  ["A"],
  p(r"Impulse \((I) = \int F\,dt\)",
    "So impulse is area under curve between F &amp; t",
    r"Figure (a): Area \(= \frac{1}{2} \times 1.0 \times 0.5 = 0.25\) N.s",
    r"Figure (b): Area \(= 0.5 \times 2.0 = 1.0\) N.s",
    r"Figure (c): Area \(= \frac{1}{2} \times 1.0 \times 0.75 = 0.375\) N.s",
    r"Figure (d): Area \(= \frac{1}{2} \times 2.0 \times 0.5 = 0.5\) N.s",
    "So the impulse is highest in figure (b)."),
  key='Verified on review (printed key: option 1)',
  note="The printed working used time values (0.1, 0.2) that do not match the figure; it was redone with the figure's values: areas (a) 0.25, (b) 1.0, (c) 0.375, (d) 0.5 N s, so figure (b), option 1.")

at(6)

q(7, "Thermodynamics",
  p(r"A Carnot engine operating between two reservoirs has efficiency \(\frac{1}{3}\). When the temperature of cold reservoir raised by x, its efficiency decreases to \(\frac{1}{6}\). The value of x, if the temperature of hot reservoir is 99°C, will be"),
  opts("62 K", "16.5 K", "33 K", "66 K"),
  ["A"],
  p(img(7, 6, (165, 1070, 310, 1275), "Carnot engine: heat flows from the source at temperature T1 into the engine C, which does work W and rejects heat to the sink at temperature T2"),
    r"Let \(T_2\) is the temperature of sink then",
    r"\(\eta_1 = 1 - \frac{T_2}{T_1} = 1 - \frac{T_2}{(372)} = 1 - \frac{T_2}{372}\)",
    r"given \(\eta_1 = \frac{1}{3}\)",
    r"So \(\frac{1}{3} = 1 - \frac{T_2}{372} \Rightarrow \frac{T_2}{372} = 1 - \frac{1}{3} = \frac{2}{3}\)",
    r"\(T_2 = 248\)",
    r"Now this sink temperature \(T_2 = 248\) K is increased by x and efficiency becomes \(\frac{1}{6}\)",
    r"\(\eta_2 = 1 - \frac{T_2 + x}{T_1} \Rightarrow \frac{1}{6} = 1 - \frac{248 + x}{372}\)",
    r"\(\frac{248 + x}{372} = 1 - \frac{1}{6} = \frac{5}{6}\)",
    r"\(248 + x = 310 \Rightarrow x = 62\) K"))

at(7)

q(8, "Electromagnetic Induction",
  p("A coil is placed in magnetic field such that plane of coil is perpendicular to the direction of magnetic field. The magnetic flux through a coil can be changed :",
    "(A) By changing the magnitude of the magnetic field within the coil.",
    "(B) By changing the area of coil within the magnetic field.",
    "(C) By changing the angle between the direction of magnetic field and the plane of the coil.",
    "(D) By reversing the magnetic field direction abruptly without changing its magnitude.",
    "Choose the most appropriate answer from the options given below :"),
  opts("A and C only", "A, B and C only", "A, B and D only", "A and B only"),
  ["B"],
  None)

at(8)

q(9, "Electromagnetic Waves",
  p("In an amplitude modulation, a modulating signal having amplitude of X V is superimposed with a carrier signal of amplitude Y V in first case. Then, in second case the same modulating signal is superimposed with different carrier signal of amplitude 2Y V. The ratio of modulation index in the two cases respectively will be :"),
  opts("2 : 1", "1 : 2", "1 : 1", "4 : 1"),
  ["A"],
  p(r"\(\mu = \frac{A_m}{A_c}\)",
    r"\(\frac{\mu_1}{\mu_2} = \frac{x/y}{x/2y} = \frac{2}{1}\)"))

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Choose the correct statement about Zener diode :"),
  opts("It works as a voltage regulator in reverse bias and behaves like simple pn junction diode in forward bias.",
       "It works as a voltage regulator in both forward and reverse bias.",
       "It works as a voltage regulator only in forward bias.",
       "It works as a voltage regulator in forward bias and behaves like simple pn junction diode in reverse bias."),
  ["A"],
  None)

at(9)

q(11, "Moving Charges and Magnetism",
  p(r"As shown in the figure, a long straight conductor with semicircular arc of radius \(\frac{\pi}{10}\) m is carrying current I = 3A. The magnitude of the magnetic field at the center O of the arc is :",
    r"(The permeability of the vacuum \(= 4\pi \times 10^{-7}\ \mathrm{NA^{-2}}\))",
    img(11, 9, (300, 360, 650, 480), "a straight wire carrying I = 3 A along a line, with a semicircular arc bump above it whose centre is O on the line; the radius from O to the arc is marked by an arrow")),
  opts(r"\(6\ \mu\mathrm{T}\)", r"\(4\ \mu\mathrm{T}\)", r"\(3\ \mu\mathrm{T}\)", r"\(1\ \mu\mathrm{T}\)"),
  ["C"],
  p(img(11, 9, (170, 565, 470, 690), "semicircular arc of radius R = pi/10 with centre C on the straight wire; the current flows along the wire and around the arc"),
    r"\(B = \frac{\mu_0}{4}\frac{i}{R}\)",
    r"\(= \frac{\mu_0}{4} \times \frac{3 \times 10}{\pi}\)",
    r"\(B = 30 \times 10^{-7}\) T",
    r"\(B = 3 \times 10^{-6}\) T \(= 3\ \mu\)T"))

q(12, "Kinetic Theory",
  p("For three low density gases A, B, C pressure versus temperature graphs are plotted while keeping them at constant volume, as shown in the figure.",
    img(12, 9, (300, 1105, 750, 1260), "pressure P (atm) against temperature (degrees C) for gases A, B and C at constant volume: three straight lines of different slopes that all meet at one point K on the temperature axis to the left of the P axis"),
    "The temperature corresponding to the point K is :"),
  opts(r"\(-373^\circ\)C", r"\(-40^\circ\)C", r"\(-100^\circ\)C", r"\(-273^\circ\)C"),
  ["D"],
  p(r"When temperature goes to \(-273^\circ\)C, all constituent particles get freeze and pressure goes to zero irrespective of the density of gas."))

at(10)

q(13, "Electromagnetic Waves",
  p("The ratio of average electric energy density and total average energy density of electromagnetic wave is:"),
  opts("2", "3", r"\(\frac{1}{2}\)", "1"),
  ["C"],
  p(r"Average electric energy density \(= \frac{1}{2}\varepsilon_0E^2\)",
    r"Total average energy density \(= \frac{1}{2}\varepsilon_0E^2 + \frac{1}{2}\frac{B^2}{\mu_0}\)",
    r"\(\Rightarrow \frac{1}{2}\varepsilon_0E^2 = \frac{1}{2}\frac{B^2}{\mu_0}\)",
    r"Total average energy density \(= \varepsilon_0E^2\)",
    r"\(\Rightarrow \frac{\text{Average electric energy density}}{\text{Total average energy density}}\)",
    r"\(\Rightarrow \frac{\frac{1}{2}\varepsilon_0E^2}{\varepsilon_0E^2} = \frac{1}{2}\)"))

q(14, "Ray Optics and Optical Instruments",
  p("Two objects A and B are placed at 15 cm and 25 cm from the pole in front of a concave mirror having radius of curvature 40 cm. The distance between images formed by the mirror is :"),
  opts("40 cm", "160 cm", "60 cm", "100 cm"),
  ["B"],
  p(r"\(\frac{1}{V} + \frac{1}{u} = \frac{1}{f}\)",
    r"From \(O_1\)",
    r"\(u = -15\) cm, \(f = -20\) cm",
    r"\(\frac{1}{V_1} - \frac{1}{15} = -\frac{1}{20} \Rightarrow \frac{1}{V_1} = \frac{1}{15} - \frac{1}{20} = \frac{4-3}{60} = \frac{1}{60}\)",
    r"\(V_1 = 60\) cm (virtual image)",
    r"For \(O_2\)",
    r"\(u = -25\) cm, \(f = -20\) cm",
    r"\(\frac{1}{V_2} - \frac{1}{25} = -\frac{1}{20} \Rightarrow \frac{1}{V_2} = \frac{1}{25} - \frac{1}{20} = \frac{4-5}{100} = \frac{-1}{100}\)",
    r"\(V_2 = -100\) cm (real image)",
    img(14, 11, (170, 255, 600, 500), "concave mirror with its axis: the virtual image I1 lies 60 cm behind the mirror and the real image I2 lies 100 cm in front of it"),
    "Separation = 160"))

at(11)

q(15, "Oscillations",
  p("Choose the correct length (L) versus square of time period (T²) graph for a simple pendulum executing simple harmonic motion."),
  opts(img(15, 11, (195, 705, 400, 880), "graph of T squared (vertical) against L (horizontal): a curve falling steeply from the vertical axis and flattening out towards the L axis"),
       img(15, 11, (630, 705, 850, 878), "graph of T squared against L: a curve rising steeply from the origin and flattening out, concave downward"),
       img(15, 11, (195, 925, 420, 1100), "graph of T squared against L: a straight line rising from the origin"),
       img(15, 11, (635, 915, 870, 1100), "graph of T squared against L: a straight line falling with increasing L")),
  ["C"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(T^2 = 4\pi^2\frac{\ell}{g} \Rightarrow T^2 \propto \ell\)",
    r"\(\Rightarrow T^2 = k\ell\)"))

at(12)

q(16, "Atoms",
  p(r"An electron of a hydrogen like atom, having Z= 4, jumps from \(4^{th}\) energy state to \(2^{nd}\) energy state. The energy released in this process, will be (Given Rch = 13.6 eV)",
    "Where R = Rydberg constant, c = speed of light in vacuum, h = Planck's constant."),
  opts("40.8 eV", "3.4 eV", "10.5 eV", "13.6 eV"),
  ["A"],
  p("Given :",
    r"\(Z = 4,\ n_1 = 4,\ n_2 = 2\)",
    "Rch = 13.6 eV",
    r"\(E = -13.6\frac{z^2}{n^2}\)",
    r"\(E_1 = -13.6\frac{(4)^2}{(4)^2} = -13.6 \times 1\) eV",
    r"\(E_2 = -13.6\frac{(4)^2}{(2)^2} = -13.6 \times 4\) eV",
    r"\(\Rightarrow \Delta E = E_1 - E_2 = [-13.6 - (-13.6 \times 4)]\)",
    r"\(\Delta E = 40.8\) eV"))

q(17, "Laws of Motion",
  p(r"As shown in the figure a block of mass 10 kg lying on a horizontal surface is pulled by a force F acting at an angle \(30^\circ\), with horizontal. For \(\mu_s = 0.25\), the block will just start to move for the value of F : [Given \(g = 10\ \mathrm{ms^{-2}}\)]",
    img(17, 12, (240, 1090, 460, 1225), "a block on a horizontal surface pulled by a force F directed up and to the right at 30 degrees above the horizontal")),
  opts("20 N", "35.7 N", "33.3 N", "25.2 N"),
  ["D"],
  p("FBD of the block",
    img(17, 13, (240, 150, 470, 400), "free-body diagram of the block: normal force N upward, weight mg downward, friction mu N to the left, and F at 30 degrees with components F/2 upward and F root 3 over 2 to the right"),
    r"\(N = mg - F/2\)",
    r"\(f = \mu N = 0.25\left[100 - \frac{F}{2}\right]\)",
    "Condition so that block can slide",
    r"\(F\cos 30^\circ \geq f\)",
    r"\(\frac{\sqrt{3}F}{2} \geq 0.25\left[100 - \frac{F}{2}\right]\)",
    r"\(F = \frac{200}{4\sqrt{3} + 1}\)",
    r"\(F = 25.2\) N"))

at(13)

q(18, "Mechanical Properties of Solids",
  p(r"The Young's modulus of a steel wire of length 6m and cross–sectional area \(3\ \mathrm{mm^2}\), is \(2 \times 10^{11}\ \mathrm{N/m^2}\). The wire is suspended from its support on a given planet. A block of mass 4 kg is attached to the free end of the wire. The acceleration due to gravity on the planet is \(\frac{1}{4}\) of its value on the earth. The elongation of wire is (Take g on the earth = 10 m/s²) :"),
  opts("0.1 cm", "1 mm", "1 cm", "0.1 mm"),
  ["D"],
  p(img(18, 14, (590, 165, 840, 450), "steel wire of length 6 m and cross-section A = 3 mm squared hanging from a support with a 4 kg block at its lower end; an arrow beside the block shows the downward acceleration due to gravity on that planet"),
    r"Stress \(= \frac{F}{A} = \frac{4 \times \frac{10}{4}}{3 \times 10^{-6}} = \frac{10}{3} \times 10^6\ \mathrm{N/m^2}\)",
    r"\(\frac{\text{Stress}}{\text{strain}} = y\)",
    r"\(\frac{\text{stress}}{y} = \frac{\Delta\ell}{\ell} \Rightarrow \Delta\ell = \frac{\ell \times \sigma}{y}\)",
    r"\(\Delta\ell = \frac{6 \times \frac{10}{3} \times 10^6}{2 \times 10^{11}} = \frac{10^7}{10^{11}}\)",
    r"\(\Delta\ell = 10^{-4}\) m \(\Rightarrow \Delta\ell = 0.1\) mm"))

at(14)

q(19, "Motion in a Plane",
  p("For a body projected at an angle with the horizontal from the ground, choose the correct statement :"),
  opts("The kinetic energy (K.E.) is zero at the highest point of projectile motion.",
       "The horizontal component of velocity is zero at the highest point",
       "The vertical component of momentum is maximum at the highest point.",
       "Gravitational potential energy is maximum at the highest point."),
  ["D"],
  p(img(19, 14, (170, 935, 490, 1135), "projectile launched from the origin with speed u at angle theta to the X axis; at the highest point the velocity is u cos theta horizontally"),
    "At maximum height",
    r"\(V_y = 0\)",
    r"\(V_x = u\cos\theta\)",
    r"potential energy \(= mgH_{max}\)",
    r"\(K.E. = \frac{1}{2}m\,(u\cos\theta)^2\)",
    r"\(K.E. = \frac{1}{2}mu^2\cos^2\theta\)"))

at(15)

q(20, "Current Electricity",
  p("Given below are two statements : One is labelled as Assertion A and the other is labelled as Reason R.",
    r"<strong>Assertion A :</strong> For measuring the potential difference across a resistance of 600 \(\Omega\), the voltmeter with resistance 1000 \(\Omega\). will be preferred over voltmeter with resistance 4000 \(\Omega\).",
    "<strong>Reason R :</strong> Voltmeter with higher resistance will draw smaller current than voltmeter with lower resistance.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Both A and R are correct but R is not the correct explanation of A", "Both A and R are correct and R is the correct explanation of A",
       "A is not correct but R is correct", "A is correct but R is not correct."),
  ["C"],
  p("Voltmeter of higher resistance is preferred so assertion is incorrect"))

q(21, "Oscillations",
  p(r"A block is fastened to a horizontal spring. The block is pulled to a distance x = 10 cm from its equilibrium position (at x = 0) on a frictionless surface from rest. The energy of the block at x = 5cm is 0.25 J. The spring constant of the spring is ____________ \(\mathrm{Nm^{-1}}\)."),
  [],
  {"value": 50, "tolerance": 0},
  p(img(21, 16, (170, 155, 335, 210), "a block of mass m attached to a spring fixed to a wall on a horizontal surface"),
    "As block have kinetic energy at x = 5 cm & block is pulled upto 10 cm and force is removed then mean position will be at x = 0, so that amplitude will be a = 10 cm",
    r"Kinetic energy of block \(= \frac{1}{2}K(A^2 - x^2) = 0.25\)",
    r"\(\Rightarrow \frac{1}{2}K\left(A^2 - \frac{A^2}{4}\right) = 0.25\)",
    r"\(\Rightarrow \frac{1}{2}K\left(\frac{3}{4}A^2\right) = 0.25\)",
    r"\(A = 10\) cm \(= 0.1\) m",
    r"\(k = \frac{0.25 \times 8}{3 \times (0.01)} = \frac{200}{3} = 67\) N/m",
    "<strong>Second solution</strong>",
    img(21, 16, (170, 680, 360, 735), "a block of mass m attached to a spring fixed to a wall, with a force F pulling the block to the right"),
    "If forces not removed F = kx at equilibrium, as velocity is zero at x = 0 and block is pulled upto x = 10 so x = 5 will be mean position and amplitude of motion A = 5 cm.",
    "So at x = 5",
    "Potential energy of spring is zero",
    "Kinetic energy of block = Total energy of SHM",
    r"\(\frac{1}{2}KA^2 = 0.25\)",
    r"\(A = 0.05\) m",
    r"\(\therefore\ K = 200\) N/m"),
  key="NTA answer as quoted by Resonance (Resonance's own answer: 67 or 200)",
  status='NEEDS_REVIEW',
  note="Still open: 'energy of the block at x = 5 cm' is ambiguous. Read as the total energy of the oscillation (amplitude 10 cm), 1/2 k (0.1)^2 = 0.25 gives k = 50 (NTA's key, and the only exact integer); read as the kinetic energy at x = 5 cm, k = 200/3 = 67. Recommend accepting NTA's 50 unless NTA's final key says otherwise.")

at(16)

q(22, "System of Particles and Rotational Motion",
  p(r"Moment of inertia of a disc of mass M and radius 'R' about any of its diameter is \(\frac{MR^2}{4}\). The moment of inertia of this disc about an axis normal to the disc and passing through a point on its edge will be, \(\frac{x}{2}\) \(MR^2\). The value of x is ____________."),
  [],
  {"value": 3, "tolerance": 0},
  p("using parallel axis theorem",
    img(22, 17, (260, 175, 460, 395), "disc of radius R seen at an angle, with a vertical axis through its centre (I com) and a parallel axis AB touching its edge, a distance R away"),
    r"\(I_{AB} = I_{com} + MR^2\)",
    r"\(I_{AB} = \frac{MR^2}{2} + MR^2 = \frac{3}{2}MR^2\)"))

at(17)

q(23, "Electric Charges and Fields",
  p(r"A cubical volume is bounded by the surfaces x = 0, x = a, y = 0, y = a, z = 0, z = a. The electric field in the region is given by \(\vec{E} = E_0x\hat{i}\). Where \(E_0 = 4 \times 10^4\ \mathrm{NC^{-1}m^{-1}}\). If a = 2cm, the charge contained in the cubical volume is Q \(\times 10^{-14}\) C. The value of Q is ____________ (Take \(\epsilon_0 = 9 \times 10^{-12}\ \mathrm{C^2/Nm^2}\))"),
  [],
  {"value": 288, "tolerance": 0},
  p(r"\(E_{at\ x=a} = E_0a\)",
    r"\(\Rightarrow \int \vec{E}\cdot d\vec{A} = \frac{Q}{\varepsilon_0}\)",
    r"\(\Rightarrow E_0a \times a^2 = \frac{Q}{\varepsilon_0}\)",
    r"\(Q = E_0a^3\varepsilon_0\)",
    r"\(Q = 4 \times 10^4\left(\frac{2}{100}\right)^3 \times 9 \times 10^{-12}\)",
    r"\(Q = 288 \times 10^{-14}\) C",
    r"\(x = 288\)"))

at(18)

q(24, "Current Electricity",
  p(r"In the given circuit, the value of \(\left|\frac{I_1 + I_3}{I_2}\right|\) is ____________",
    img(24, 18, (255, 275, 575, 505), "circuit: a 10 V cell and a 20 V cell in the top branch; two 10 ohm resistors in parallel in the middle (currents I1 and I2) connected between the junction of the two cells and the left side; a 10 ohm resistor with current I3 in the bottom branch")),
  [],
  {"value": 2, "tolerance": 0},
  p(img(24, 18, (100, 590, 480, 800), "the same circuit with potentials marked: the junction between the cells at 20 V, the right end at 0 V and the left end at 10 V (20 - 10 = 10 V)"),
    r"\(I_3 = \frac{10\,\mathrm{V}}{10\,\Omega} = 1\) A",
    r"\(I_1 = \frac{(20-10)\,\mathrm{V}}{10\,\Omega} = 1\) A",
    r"\(I_2 = \frac{(20-10)\,\mathrm{V}}{10\,\Omega} = 1\) A",
    r"\(\left|\frac{I_1 + I_3}{I_2}\right| = \frac{1+1}{1} = 2\)"))

q(25, "Mechanical Properties of Fluids",
  p(r"The surface of water in a water tank of cross section area \(750\ \mathrm{cm^2}\) on the top of a house is h m above the tap level. The speed of water coming out through the tap of cross section area \(500\ \mathrm{mm^2}\) is 30 cm/s. At that instant, \(\frac{dh}{dt}\) is x \(\times 10^{-3}\) m/s. the value of x will be ____________"),
  [],
  {"value": 2, "tolerance": 0},
  p("Using continuity equation",
    r"\(A_1V_1 = A_2V_2\)",
    r"\(750\ \mathrm{cm^2} \times \frac{dh}{dt} = 500 \times 10^{-2}\ \mathrm{cm^2} \times 30\ \mathrm{cm/s}\)",
    r"\(\frac{dh}{dt} = \frac{150}{750}\) cm/s \(= \frac{1}{5}\) cm/s \(= 0.2\) cm/s",
    r"\(\frac{dh}{dt} = 2 \times 10^{-3}\) m/s",
    "so x = 2"))

at(19)

q(26, "Wave Optics",
  p(r"As shown in the figure, in Young's double slit experiment, a thin plate of thickness t = 10 \(\mu\)m and refractive index \(\mu\) = 1.2 is inserted infront of slit \(S_1\). The experiment is conducted in air (\(\mu\) = 1) and uses a monochromatic light of wavelength \(\lambda\) = 500 nm. Due to the insertion of the plate, central maxima is shifted by a distance of \(x\beta_0\). \(\beta_0\) is the fringe–width before the insertion of the plate. The value of the x is ____________",
    img(26, 19, (320, 815, 550, 1040), "Young's double slit set-up: slits S1 (upper, with a thin plate of thickness t and refractive index mu placed in front of it) and S2 (lower) on the left, and a screen on the right with point P marked on the central axis")),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\((\mu - 1)t = \frac{dy}{D}\)",
    r"\((\mu - 1)t = \frac{d}{D}(x)\frac{\lambda D}{d}\)",
    r"\((\mu - 1)t = x\lambda\)",
    r"\(x = \frac{(\mu - 1)t}{\lambda}\)",
    r"\(\frac{0.2 \times 10 \times 10^{-6}}{5 \times 10^{-7}} = \frac{2}{5} \times 10 = 4\)"))

at(20)

q(27, "Nuclei",
  p("Nucleus A having Z =17 and equal number of protons and neutrons has 1.2 MeV binding energy per nucleon.",
    "Another nucleus B of Z = 12 has total 26 nucleons and 1.8 MeV binding energy per nucleons. The difference of binding energy of B and A will be ____________ MeV."),
  [],
  {"value": 6, "tolerance": 0},
  p("In A, Z = 17 and have equal no. of protons and Neutrons i.e. nucleons = 2(17) = 34",
    r"Total binding energy of A \(= 34 \times 1.2 = 40.8\) MeV",
    r"Total binding energy of B \(= 26 \times 1.8 = 46.8\) MeV",
    r"\(\Delta\)B.E. \(= 46.8 - 40.8 = 6\) MeV"))

q(28, "Electromagnetic Induction",
  p(r"A square shaped coil of area 70 \(\mathrm{cm^2}\) having 600 turns rotates in a magnetic field of 0.4 \(\mathrm{wbm^{-2}}\), about an axis which is parallel to one of the side of the coil and perpendicular to the direction of field. If the coil completes 500 revolution in a minute, the instantaneous emf when the plane of the coil is inclined at \(60^\circ\) with the field, will be ____________ V. (Take \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 44, "tolerance": 0},
  p(r"\(V = BA\sin\theta\frac{d\theta}{dt} = (BA\sin\theta)\,\omega\)",
    r"\(\omega = \frac{500}{60} \times 2\pi = \frac{50\pi}{3}\) and \(\theta = 30^\circ\) (angle between area and magnetic field)",
    r"\(V = (0.4)(70 \times 10^{-4})(\sin 30^\circ)\frac{50}{3} \times \frac{22}{7} = 44\)"),
  note="The printed working leaves out the 600 turns in the last line, but its result 44 V is correct with N = 600.")

at(21)

q(29, "Motion in a Straight Line",
  p(r"For a train engine moving with speed of 20 \(\mathrm{ms^{-1}}\), the driver must apply brakes at a distance of 500m before the station for the train to come to rest at the station. If the brakes were applied at half of this distance, the train engine would cross the station with speed \(\sqrt{x}\ \mathrm{ms^{-1}}\). The value of x is ____________ . (Assuming same retardation is produced by brakes)"),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(V^2 - u^2 = 2as\)",
    r"\(0 - (20)^2 = 2 \times a \times 500\)",
    r"\(-\frac{400}{1000} = a \Rightarrow a = -0.4\ \mathrm{m/s^2}\)",
    "(–ve sign tells that direction of acceleration is opposite to direction of velocity)",
    "For train -2",
    r"\(V^2 - u^2 = 2as\)",
    r"\(v^2 - (20)^2 = 2 \times (-0.4) \times 250\)",
    r"\(v^2 = 400 - 200 = 200\)",
    r"\(v = \sqrt{200}\) m/s",
    "x = 200"))

q(30, "Work, Energy and Power",
  p(r"A force \(F = (5 + 3y^2)\) acts on a particle in the y–direction, where F is in newton and y is in meter. The work done by the force during a displacement from y = 2m to y = 5m is ____________ J."),
  [],
  {"value": 132, "tolerance": 0},
  p(r"\(\vec{F} = (5 + 3y^2)\)",
    r"\(\int dw = \int_2^5 (5 + 3y^2)\,dy\)",
    r"\(w = [5y + y^3]_2^5 = (5(5) + (5)^3) - (5(2) + (2)^3)\)",
    r"\(w = (25 + 125) - (10 + 8) = 150 - 18 = 132\) J"))

paper.save()
