"""8 Apr 2023 Shift 2, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-08-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Motion in a Plane",
  p(r"The trajectory of projectile, projected from the ground is given by \(y = x - \frac{x^2}{20}\). Where x and y are measured in meter. The maximum height attained by the projectile will be."),
  opts("5 m", r"\(10\sqrt{2}\) m", "10 m", "200 m"),
  ["A"],
  p(r"\(dy/dx = 1 - x/10 = 0\)",
    r"\(x = 10\)",
    r"\(y_{max} = 10 - 100/20 = 5\) m"))

q(32, "Gravitation",
  p(r"The acceleration due to gravity at height h above the earth if \(h \ll R\) (Radius of earth) is given by"),
  opts(r"\(g' = g\left(1 - \frac{2h}{R}\right)\)", r"\(g' = g\left(1 - \frac{2h^2}{R^2}\right)\)",
       r"\(g' = g\left(1 - \frac{h^2}{2R^2}\right)\)", r"\(g' = g\left(1 - \frac{h}{2R}\right)\)"),
  ["A"],
  p(r"\(g' = \frac{GM}{(R + H)^2} = \frac{g}{\left(1 + \frac{h}{R}\right)^2} = g\left(1 - \frac{2h}{R}\right)\)"))

q(33, "Electrostatic Potential and Capacitance",
  p(r"Electric potential at a point 'P' due to a point charge of \(5 \times 10^{-9}\) C is 50 V. The distance of 'P' from the point charge is: (Assume, \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^{+9}\ \mathrm{Nm^2C^{-2}}\))"),
  opts("90 cm", "0.9 cm", "9 cm", "3 cm"),
  ["A"],
  p(r"\(v = \frac{kq}{r}\)",
    r"\(\Rightarrow 50 = \frac{9 \times 10^9 \times 5 \times 10^{-9}}{r}\ \Rightarrow\ r = \frac{9}{10} = 0.9\) m",
    r"\(r = 0.9 \times 100 = 90\) cm"))

q(34, "Electromagnetic Induction",
  p(r"An emf of 0.08 V is induced in a metal rod of length 10 cm held normal to a uniform magnetic field of 0.4 T, when moves with a velocity of :"),
  opts(r"\(2\ \mathrm{ms^{-1}}\)", r"\(0.5\ \mathrm{ms^{-1}}\)", r"\(20\ \mathrm{ms^{-1}}\)", r"\(3.2\ \mathrm{ms^{-1}}\)"),
  ["A"],
  p(r"\(\varepsilon = BVL\)",
    r"\(0.08 = 0.4\,(V)\,(0.1)\)",
    r"\(V = 2\) m/s."))

at(3)

q(35, "Magnetism and Matter",
  p("Given below are two statement: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A:</strong> Electromagnets are made of soft iron.",
    "<strong>Reason R:</strong> Soft iron has high permeability and low retentivity.",
    "In the light of above, statement, choose the most appropriate answer from the options given below."),
  opts("<strong>A</strong> is not correct but <strong>R</strong> is correct", "<strong>A</strong> is correct but <strong>R</strong> is not correct",
       "Both <strong>A</strong> and <strong>R</strong> are correct but <strong>R</strong> is <strong>NOT</strong> the correct explanation of <strong>A</strong>",
       "Both <strong>A</strong> and <strong>R</strong> are correct and <strong>R</strong> is the correct explanation of <strong>A</strong>"),
  ["D"],
  None)

q(36, "Mechanical Properties of Fluids",
  p(r"A hydraulic automobile lift is designed to vehicles of mass 5000 kg. The area of cross section of the cylinder carrying the load is 250 cm<sup>2</sup>. The maximum pressure the smaller piston would have to bear is [Assume g = 10 m/s<sup>2</sup>]"),
  opts(r"\(2 \times 10^{+5}\) Pa", r"\(20 \times 10^{+6}\) Pa", r"\(2 \times 10^{+6}\) Pa", r"\(200 \times 10^{+6}\) Pa"),
  ["C"],
  p(r"\(P = \frac{F}{A} = \frac{Mg}{A} = \frac{5000 \times 10}{250 \times 10^{-4}} = 2 \times 10^6\ \mathrm{N/m^2}\)"))

q(37, "Current Electricity",
  p(r"The equivalent resistance between A and B as shown in figure is:",
    img(37, 3, (310, 785, 740, 870), "a circuit from A to B: a 20 kilo-ohm resistor from A to point C, a 20 kilo-ohm resistor from C to point D, and a 10 kilo-ohm resistor from D to B; a wire from A runs over the top to D, and a wire from C runs underneath to B")),
  opts(r"\(5\ \mathrm{k\Omega}\)", r"\(20\ \mathrm{k\Omega}\)", r"\(10\ \mathrm{k\Omega}\)", r"\(30\ \mathrm{k\Omega}\)"),
  ["A"],
  p(r"Resistance are in parallel equipment \(= \frac{1}{R} = \frac{1}{20} + \frac{1}{20} + \frac{1}{10} = R = 5\ \mathrm{k\Omega}\)"))

q(38, "Dual Nature of Radiation and Matter",
  p("In photo electric effect",
    "(A) The photocurrent is proportional to the intensity of the incident radiation.",
    "(B) Maximum kinetic energy with which photoelectrons are emitted depends on the intensity of incident light.",
    "(C) Max. K.E with which photoelectron are emitted depends on the frequency of incident light.",
    "(D) The emission of photoelectron require a minimum threshold intensity of incident radiation.",
    "(E) Max K.E of the photoelectrons is independent of the frequency of the incident light.",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "A and B only", "A and C only", "A and E only"),
  ["C"],
  None)

at(4)

q(39, "Kinetic Theory",
  p(r"The temperature at which the kinetic energy of oxygen molecules becomes double than its value at \(27^\circ\mathrm{C}\) is"),
  opts(r"\(1227^\circ\mathrm{C}\)", r"\(627^\circ\mathrm{C}\)", r"\(327^\circ\mathrm{C}\)", r"\(927^\circ\mathrm{C}\)"),
  ["C"],
  p(r"\(K.E. \propto T\)",
    r"\(\frac{K.E._{T_2}}{K.E._{T_1}} = 2 = \frac{T_2}{300}\)",
    r"\(T_2 = 600\,\mathrm{K} = 327^\circ\mathrm{C}\)"))

q(40, "Thermodynamics",
  p(r"Work done by carnot engine operating between temperatures \(127^\circ\mathrm{C}\) and \(27^\circ\mathrm{C}\) is 2 kJ. The amount of heat transferred to the engine by the reservoir is:"),
  opts("2.27 kJ", "2 kJ", "8 kJ", "4 kJ"),
  ["C"],
  p(r"\(\eta = 1 - \frac{T_2}{T_1} = \frac{W}{Q_1}\)",
    r"\(1 - \frac{300}{400} = \frac{2}{Q_1}\)",
    r"\(Q_1 = 8\)."))

q(41, "Wave Optics",
  p(r"The width of fringe is 2 mm on the screen in a double slits experiment for the light of wavelength of 400 nm. The width of the fringe for the light of wavelength 600 nm will be:"),
  opts("3 mm", "4 mm", "1.33 mm", "2 mm"),
  ["A"],
  p(r"\(\beta \propto \lambda\)",
    r"\(\frac{\beta_1}{\beta_2} = \frac{\lambda_1}{\lambda_2}\)",
    r"\(\beta_2 = 3\) mm"))

q(42, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For a given transistor amplifier circuit in CE configuration \(V_{CC} = 1\) V, \(R_C = 1\ \mathrm{k\Omega}\), \(R_b = 100\ \mathrm{k\Omega}\) and \(\beta = 100\). Value of base current \(I_b\) is",
    img(42, 4, (480, 1120, 745, 1300), "common-emitter transistor circuit: the collector C is connected through R_C = 1 kilo-ohm to the supply V_CC = 1 V; the base B is connected through R_b = 100 kilo-ohm to the base battery V_BB; the base current I_b flows into the base, the collector current I_c flows up through R_C and the emitter current I_e flows down from the emitter")),
  opts(r"\(I_b = 1.0\ \mu\mathrm{A}\)", r"\(I_b = 0.1\ \mu\mathrm{A}\)", r"\(I_b = 10\ \mu\mathrm{A}\)", r"\(I_b = 100\ \mu\mathrm{A}\)"),
  ["C"],
  p(r"For saturation region \(V_{CE} \to 0\)",
    r"\(V_{CE} = V_{CC} - i_CR_C = 1 - (i_C)(1000) = 0 \Rightarrow i_C = 1\) mA",
    r"\(i_B = \frac{i_C}{\beta} = \frac{1\,\mathrm{mA}}{100} = 10\ \mu\mathrm{A}\)"))

at(5)

q(43, "Oscillations",
  p(r"For particle P revolving round the centre O with radius of circular path r and angular velocity \(\omega\), as shown in below figure. the projection of OP on the x-axis at time is",
    img(43, 5, (480, 640, 725, 790), "a circle with centre O and the x and y axes; the particle is at P(t = 0), 30 degrees above the x-axis, and later at P(t) further round the circle; r is the radius and T = 6 s is marked")),
  opts(r"\(x(t) = r\cos\left(\omega t - \frac{\pi}{6}\omega\right)\)", r"\(x(t) = r\cos\left(\omega t + \frac{\pi}{6}\right)\)",
       r"\(x(t) = r\sin\left(\omega t + \frac{\pi}{6}\right)\)", r"\(x(t) = r\cos(\omega t)\)"),
  ["B"],
  p(img(43, 5, (170, 1110, 420, 1360), "a circle with the particle at t = 0 at an angle of pi/6 above the x-axis and at time t further round, having turned through angle omega t; R is the radius and x is its projection on the x-axis"),
    r"\(\cos\left[\omega t + \frac{\pi}{6}\right] = \frac{x}{R}\)",
    r"\(x = R\cos\left[\omega t + \frac{\pi}{6}\right]\) where \(\omega = \frac{2\pi}{T} = \frac{2\pi}{6} = \frac{\pi}{3}\)"))

at(6)

q(44, "Dual Nature of Radiation and Matter",
  p("The waves emitted when a metal target is bombarded with high energy electrons are"),
  opts("X-ray", "Microwaves", "Radio Waves", "Infrared rays"),
  ["A"],
  None)

q(45, "Motion in a Straight Line",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> Area under velocity-time graph given the distance travelled by the body in a given time",
    "<strong>Statement II :</strong> Area under acceleration-time graph is equal to the change in velocity in the given time.",
    "In the light of given statement, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are False", "Statement I is incorrect but Statement II is true.",
       "Statement I is correct but Statement II is False.", "Both Statement I and Statement II are true."),
  ["B"],
  None)

q(46, "Nuclei",
  p(r"A radio active material is reduced to 1/8 of its original amount in 3 days. If \(8 \times 10^{-3}\) kg of the material is left after 5 days the initial amount of the material is"),
  opts("40 g", "32 g", "64 g", "256 g"),
  ["D"],
  p(r"\(T_{1/2} = 1\) days",
    r"\(m_0 \times \frac{1}{32} = 8 \times 10^{-3}\)",
    r"\(m_0 = 32 \times 8 \times 10^{-3} = 256\) gm"))

q(47, "Gravitation",
  p("The orbital angular momentum of a satellite is L, when it is revolving in a circular orbit at height h from earth surface. If the distance of satellite from the earth centre is increased by eight times to its initial value, then the new angular momentum will be-"),
  opts("3 L", "4 L", "9 L", "8 L"),
  ["A"],
  p(r"\(L = mvr = m\sqrt{\frac{GM}{r}}\,r = m\sqrt{GM}\sqrt{r}\)",
    r"So \(L \propto \sqrt{r}\)",
    r"\(\frac{L_f}{L_i} = \sqrt{\frac{9r}{r}} \Rightarrow L_f = 3L_i = 3L\)."),
  note="'Increased by eight times' is read as the new distance being 9 times the initial value, as the printed working does (new distance = 8 times the initial value would give a different answer).")

q(48, "Laws of Motion",
  p(r"A bullet of mass 0.1 kg moving horizontally with speed \(400\ \mathrm{ms^{-1}}\) hits a wooden block of mass 3.9 kg kept on a horizontal rough surface. The bullet gets embedded into the block and moves 20 m before coming to rest. The coefficient of friction between the block and the surface is (Given g = 10 m/s<sup>2</sup>)"),
  opts("0.50", "0.90", "0.25", "0.65"),
  ["C"],
  p("By momentum conservation",
    r"\(0.1 \times 400 = (3.9 + 0.1)V\)",
    r"\(V = 10\) m/s",
    r"\(v^2 = u^2 + 2as\)",
    r"\(0 = 10^2 - 2as\)",
    r"\(a = \frac{100}{40} = \frac{100}{400} = 2.5\)",
    r"\(\mu g = 2.5\)",
    r"\(\mu = 0.25\)"),
  note="The printed working has slips ('a = 100/40 = 100/400 = 2.5') but the answer 0.25 is unaffected.")

at(7)

q(49, "Electromagnetic Waves",
  p(r"The power radiated from a linear antenna of length \(\ell\) is proportional to (Given, \(\lambda\) = Wavelength of wave):"),
  opts(r"\(\frac{\ell}{\lambda}\)", r"\(\frac{\ell}{\lambda^2}\)", r"\(\frac{\ell^2}{\lambda}\)", r"\(\left(\frac{\ell}{\lambda}\right)^2\)"),
  ["D"],
  None)

q(50, "Units and Measurement",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    r"<strong>LIST-I</strong>: (A) Torque, (B) Stress, (C) Pressure gradient, (D) Coefficient of viscosity",
    r"<strong>LIST-II</strong>: (I) \(\mathrm{ML^{-2}T^{-2}}\), (II) \(\mathrm{ML^2T^{-2}}\), (III) \(\mathrm{ML^{-1}T^{-1}}\), (IV) \(\mathrm{ML^{-1}T^{-2}}\)",
    "Choose the correct answer from the options given below:"),
  opts("A-IV, B-II, C-III, D-I", "A-II, B-IV, C-I, D-III", "A-II, B-I, C-IV, D-III", "A-III, B-IV, C-I, D-II"),
  ["B"],
  None)

q(51, "Alternating Current",
  p(r"A series combination of resistor of resistance 100 \(\Omega\), inductor of inductance 1 H and capacitor of capacitance 6.25 \(\mu\mathrm{F}\) is connected to an ac source. The quality factor of the circuit will be______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{X_L}{R} = \frac{1}{\sqrt{LC}} \times \frac{L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{100}\sqrt{\frac{1}{6.25 \times 10^{-6}}} = 4\)"))

q(52, "Work, Energy and Power",
  p(r"A body of mass 5 kg is moving with a momentum of \(10\ \mathrm{kg\,ms^{-1}}\). Now a force of 2 N acts on the body in the direction of its motion for 5 s. The increase in the Kinetic energy of the body is________ J."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"New momentum = 20 kg-m/s",
    r"\(K_i = \frac{10^2}{2 \times 5} = 10,\ K_f = \frac{20^2}{2 \times 5} = 40\)",
    r"Change in K.E. = 30 J."))

at(8)

q(53, "Ray Optics and Optical Instruments",
  p(r"Two transparent media having refractive indices 1.0 and 1.5 are separated by a spherical refracting surface of radius of curvature 30 cm. The centre of curvature of surface is towards denser medium and a point object is placed on the principle axis in rarer medium at a distance of 15 cm from the pole of the surface. The distance of image from the pole of the surface is__________cm."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(\frac{1.5}{V} - \frac{1}{-15} = \frac{1.5 - 1}{30}\)",
    r"\(V = -30\)",
    r"\(|V| = 30\)."))

q(54, "Mechanical Properties of Solids",
  p(r"A steel rod of length 1 m and cross sectional area \(10^{-4}\ \mathrm{m^2}\) is heated from \(0^\circ\mathrm{C}\) to \(200^\circ\mathrm{C}\) without being allowed to extend or bend. The compressive tension produced in the rod is_______ \(\times 10^4\) N. (Given Young's modulus of steel \(= 2 \times 10^{11}\ \mathrm{Nm^{-2}}\), coefficient of linear expansion \(= 10^{-5}\mathrm{K^{-1}}\))"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{F}{A} = y\frac{\Delta L}{L} = y\alpha(\Delta\theta)\)",
    r"\(F = Ay\alpha(\Delta\theta) = 10^{-4} \times 2 \times 10^{11} \times 10^{-5} \times 200 = 4 \times 10^4\)."))

q(55, "Atoms",
  p(r"The ratio of wavelength of spectral lines \(\mathrm{H_\alpha}\) and \(\mathrm{H_\beta}\) in the Balmer series is \(\frac{x}{20}\). The value of x is_____."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"For \(\mathrm{H_\alpha}\): \(n = 3 \to n = 2\)",
    r"\(\frac{1}{\lambda_\alpha} = R\left[\frac{1}{4} - \frac{1}{9}\right] = \frac{5R}{36}\)",
    r"for \(\mathrm{H_\beta}\): \(n = 4 \to n = 2\)",
    r"\(\frac{1}{\lambda_\beta} = R\left[\frac{1}{4} - \frac{1}{16}\right] = \frac{12R}{64} = \frac{3R}{16}\)",
    r"\(\frac{\lambda_\beta}{\lambda_\alpha} = \frac{3R}{16} \times \frac{36}{5R} = \frac{3}{5} \times \frac{9}{4} = \frac{27}{20}\)"),
  note="The printed question asks for the ratio of the wavelengths of H_alpha and H_beta, but the printed working and answer (27) give lambda_beta/lambda_alpha = 27/20.")

q(56, "Current Electricity",
  p(r"The number density of free electrons in copper is nearly \(8 \times 10^{28}\ \mathrm{m^{-3}}\). A copper wire has its area of cross section= \(2 \times 10^{-6}\ \mathrm{m^2}\) and is carrying a current of 3.2 A. The drift speed of the electrons is______\(\times 10^{-6}\)"),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(i = neAv_d\)",
    r"\(v_d = \frac{i}{neA} = \frac{3.2}{8 \times 10^{28} \times 1.6 \times 10^{-19} \times 2 \times 10^{-6}} = \frac{1}{8 \times 10^3} = \frac{5}{4} \times 10^{-4} = 125 \times 10^{-6}\)."),
  key="Verified on review (printed key: 25 for both NTA and Resonance)",
  note="The source prints 25, but v_d = I/(neA) = 3.2/(8 x 10^28 x 1.6 x 10^-19 x 2 x 10^-6) = 1.25 x 10^-4 m/s = 125 x 10^-6 m/s, as its own working shows. The answer is 125.")

at(9)

q(57, "Moving Charges and Magnetism",
  p(r"The ratio of magnetic field at the centre of a current carrying coil of radius r to the magnetic field at distance r from the centre of coil on its axis is \(\sqrt{x}\):1. The value of x is_________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{B_C}{B_P} = \frac{\mu_0 I}{2R} \times \frac{2(R^2 + R^2)^{3/2}}{\mu_0 I R^2}\)",
    r"\(= \frac{(2R^2)^{3/2}}{R^3} = \frac{2\sqrt{2}}{1} = \frac{\sqrt{8}}{1}\)"))

q(58, "Waves",
  p(r"A guitar string of length 90 cm vibrates with a fundamental frequency of 120 Hz. The length of the string producing a fundamental frequency of 180 Hz will be______ cm."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(f\ell = f'\ell'\)",
    r"\(120 \times 90 = 180 \times \ell'\)",
    r"\(\ell' = 60\) cm"))

q(59, "Electrostatic Potential and Capacitance",
  p(r"A 600 pF capacitor is charged by 200 V supply. It is then disconnected from the supply and is connected to another uncharged 600 pF capacitor. Electrostatic energy lost in the process is_______\(\mu\)J."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(U_i = \frac{1}{2}(600) \times 10^{-12}(200)^2 = 12\ \mu\mathrm{J}\)",
    r"\(U_f = \frac{1}{2}(1200) \times 10^{-12}(100)^2 = 6\ \mu\mathrm{J}\)",
    r"Loss \(= U_i - U_f = 6\ \mu\mathrm{J}\)."))

q(60, "System of Particles and Rotational Motion",
  p(r"A hollow spherical ball of uniform density rolls up a curved surface with an initial velocity 3 m/s (as shown in figure). Maximum height with respect to the initial position covered by it will be__________cm (take, g = 10 m/s<sup>2</sup>)",
    img(60, 9, (470, 990, 670, 1160), "a ball on a horizontal surface moving right at 3 m/s, about to roll up a curved surface that rises steeply on the right to a vertical wall, with a dashed vertical line through the end of the flat part")),
  [],
  {"value": 75, "tolerance": 0},
  p(r"\(mgh = \frac{1}{2}mV^2\left(1 + \frac{k^2}{R^2}\right)\)",
    r"\(h = \frac{V^2}{2g}\left(1 + \frac{2}{3}\right) \Rightarrow \frac{9}{20} \times \frac{5}{3} = \frac{3}{4}\) m \(= 75\) cm."))

paper.save()
