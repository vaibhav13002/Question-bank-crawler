"""12 Apr 2023 Shift 1, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-12-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Current Electricity",
  p(r"A wire of resistance \(160\ \Omega\) is melted and drawn in a wire of one-fourth of its length. The new resistance of the wire will be"),
  opts(r"\(10\ \Omega\)", r"\(16\ \Omega\)", r"\(640\ \Omega\)", r"\(40\ \Omega\)"),
  ["A"],
  p(r"\(R = \frac{\rho \ell}{A} = 160\ \Omega\)",
    r"\(R^1 = \frac{\rho \frac{\ell}{4}}{4A} = \frac{\rho \ell}{16A}\) {v = \(\ell\)A = constant}",
    r"\(\Rightarrow R' = \frac{R}{16} = \frac{160}{16} = 10\ \Omega\)"))

q(32, "Motion in a Straight Line",
  p(r"A ball is thrown vertically upward with an initial velocity of 150 m/s. The ratio of velocity after 3 s and 5 s is \(\frac{x+1}{x}\). The value of x is {take, g = 10 m/s<sup>2</sup>}"),
  opts("6", r"\(-5\)", "5", "10"),
  ["C"],
  p(r"\(v = u + at\)",
    r"\(v_1 = 150 - 10 \times 3 = 120\) m/s",
    r"\(v_2 = 150 - 10 \times 5 = 100\) m/s",
    r"\(\frac{v_1}{v_2} = \frac{120}{100} = \frac{12}{10} = \frac{6}{5}\)"))

q(33, "Laws of Motion",
  p(r"Three forces \(F_1 = 10\) N, \(F_2 = 8\) N, \(F_3 = 6\) N are acting on a particle of mass 5 kg. The forces \(F_2\) and \(F_3\) are applied perpendicularly so that particle remains at rest. If the force \(F_1\) is removed, then the acceleration of the particle is:"),
  opts(r"7 ms<sup>&minus;2</sup>", r"4.8 ms<sup>&minus;2</sup>", r"2 ms<sup>&minus;2</sup>", r"0.5 ms<sup>&minus;2</sup>"),
  ["C"],
  p(r"Net force after \(F_1\) is removed",
    r"\(F_{net} = \sqrt{6^2 + 8^2} = 10\)",
    r"so \(a = \frac{10}{5} = 2\) m/s<sup>2</sup>"))

at(3)

q(34, "Dual Nature of Radiation and Matter",
  p(r"A proton and an \(\alpha\)-particle are accelerated from rest by 2 V and 4 V potentials, respectively. The ratio of their de-Broglie wavelength is:"),
  opts("4 : 1", "16 : 1", "2 : 1", "8 : 1"),
  ["A"],
  p(r"\(\lambda = \frac{h}{p} = \frac{h}{\sqrt{2mk}} = \frac{h}{\sqrt{2mqV}}\)",
    r"\(\frac{\lambda_p}{\lambda_\alpha} = \sqrt{\frac{m_\alpha}{m_p} \cdot \frac{q_\alpha}{q_p} \cdot \frac{V_\alpha}{V_p}} = \sqrt{\frac{4}{1} \times \frac{2}{1} \times \frac{4}{2}} = 4\)"))

q(35, "Thermal Properties of Matter",
  p(r"A body cools from \(80^\circ\)C to \(60^\circ\)C in 5 minutes. The temperature of the surrounding is \(20^\circ\)C. The time it takes to cool from \(60^\circ\)C to \(40^\circ\)C is:"),
  opts("500 s", "450 s", r"\(\frac{25}{3}\) s", "420 s"),
  ["A"],
  p(r"\(\frac{dQ_{loss}}{dt} = -ms\frac{dt}{dt} = KA(T - T_0)\)",
    r"\(ms\,\frac{(80 - 60)}{5\ \text{min.}} = KA\left(\frac{80 + 60}{2} - 20\right)\)",
    r"\(ms\,\frac{(60 - 40)}{\Delta t} = KA\left(\frac{60 + 40}{2} - 20\right)\)",
    r"\(\frac{\Delta t}{5} = \frac{50}{30} \Rightarrow \Delta t = \frac{25}{3} = 8.3\) minutes"))

q(36, "Gravitation",
  p("Two satellites A and B move round the earth in the same orbit. The mass of A is twice the mass of B. The quantity which is same for the two satellites will be"),
  opts("Potential energy", "Kinetic energy", "Speed", "Total energy"),
  ["C"],
  p(r"\(V = \sqrt{\frac{GM}{r}}\) (Same for both the satellites)"))

q(37, "Alternating Current",
  p("Given below are two statements :",
    "<strong>Statement I:</strong> When the frequency of an a.c source in a series LCR circuit increases, the current in the circuit first increases, attains a maximum value and then decreases.",
    "<strong>Statement II:</strong> In a series LCR circuit, the value of power factor at resonance is one.",
    "In the light of given statements, choose the most appropriate answer from the options given below."),
  opts("Both Statement I and Statement II are true.", "Statement I is incorrect but Statement II is true.",
       "Both Statement I and Statement II are False.", "Statement I is correct but Statement II is false."),
  ["A"],
  p(img(37, 4, (180, 215, 920, 430), "two graphs against angular frequency: impedance Z falls to a minimum Z_min = R at the resonant frequency and rises again, and current i rises to a maximum i_max at the resonant frequency and falls again"),
    "At resonance",
    r"\(Z = Z_{min} = R\)",
    r"So \(\cos\phi = \frac{R}{Z} = 1\)"),
  key='Verified on review (NTA key: option 2, Resonance: option 1)',
  note="NTA's key gives option (2), but both statements are true: the current in a series LCR circuit rises to a maximum at resonance and then falls as the frequency increases, and the power factor at resonance is R/Z = 1. So the answer is option (1), as Resonance says.")

at(4)

q(38, "Work, Energy and Power",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> A truck and a car moving with same kinetic energy are brought to rest by applying breaks which provide equal retarding forces. Both come to rest in equal distance.",
    "<strong>Statement II:</strong> A car moving towards east takes a turn and moves towards north, the speed remains unchanged. The acceleration of the car is zero.",
    "In the light of given statements, choose the most appropriate answer from the options given below"),
  opts("Statement I is incorrect but Statement II is correct.", "Both Statement I and Statement II are incorrect.",
       "Both Statement I and Statement II are correct.", "Statement I is correct but Statement II is incorrect."),
  ["D"],
  p("Using work power Energy",
    r"\(w = K_f - K_i\)",
    r"\(\Rightarrow -Fx = 0 - K_i\)",
    r"\(\Rightarrow x = \frac{K_i}{F}\)",
    r"Both F &amp; \(K_i\) are same so x will be same",
    "Velocity of car changes so there will be non zero acceleration."))

q(39, "Thermodynamics",
  p("An engine operating between the boiling and freezing points of water will have",
    "(A) efficiency more than 27%.",
    "(B) efficiency less than the efficiency of a Carnot engine operating between the same two temperatures.",
    "(C) efficiency equal to 27%",
    "(D) efficiency less than 27%",
    "Choose the correct answer from the options given below:"),
  opts("B and C only", "A and B only", "B, C and D only", "B and D only"),
  ["D"],
  p("Carnot efficiency",
    r"\(\eta = 1 - \frac{T_{less}}{T_{more}} = 1 - \frac{273}{373} = 26.8\ \%\)",
    r"so for all cycles working between \(100^\circ\)C and \(0^\circ\)C",
    r"\(\eta = \le 26.8\%\)"),
  note="The printed working ends with a stray line, \"Both assertion and reason are true and the reason is the correct explainer of the assertion\", which belongs to another question and has been left out.")

at(5)

q(40, "Gravitation",
  p("The ratio of escape velocity of a planet to the escape velocity of earth will be:",
    "Given: Mass of the planet is 16 times mass of earth and radius of the planet is 4 times the radius of earth."),
  opts("2 : 1", "1 : 4", "4 : 1", r"1 : \(\sqrt{2}\)"),
  ["A"],
  p(r"\(v = \sqrt{\frac{2GM}{R}}\)",
    r"\(\frac{v_p}{v_e} = \sqrt{\frac{M_p}{M_e}\frac{R_e}{R_p}} = \sqrt{16 \times \frac{1}{4}} = 2\)"),
  key='Verified on review (NTA key: option 3, Resonance: option 1)',
  note="NTA's key gives 4 : 1, but v = sqrt(2GM/R) gives v_p/v_e = sqrt(16 x 1/4) = 2, so the ratio is 2 : 1 (option 1), as the printed working shows.")

q(41, "Ray Optics and Optical Instruments",
  p("An ice cube has a bubble inside. When viewed from one side the apparent distance of the bubble is 12 cm. When viewed from the opposite side, the apparent distance of the bubble is observed as 4 cm. If the side of the ice cube is 24 cm, the refractive index of the ice cube is"),
  opts(r"\(\frac{6}{5}\)", r"\(\frac{3}{2}\)", r"\(\frac{4}{3}\)", r"\(\frac{2}{3}\)"),
  ["B"],
  p(img(41, 5, (170, 890, 335, 1055), "a square ice cube of side 24 cm with a bubble inside, at distance x from the left face and 24 minus x from the right face"),
    r"\(d' = \frac{d}{n_{rel}}\)",
    r"\(\Rightarrow 12 = \frac{x}{n}\) ....(1)",
    r"\(4 = \frac{24 - x}{n}\)",
    r"\(\Rightarrow 4 = \frac{24 - 12n}{n} \Rightarrow 4n = 24 - 12n \Rightarrow 16n = 24\)",
    r"\(\Rightarrow n = \frac{24}{16} = \frac{6}{4} = \frac{3}{2}\)"))

at(6)

q(42, "Electromagnetic Waves",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> EM waves used for optical communication have longer wavelengths than that of microwave, employed in Radar technology.",
    "<strong>Reason R:</strong> Infrared EM waves are more energetic than microwaves, (used in Radar)",
    "In the light of given statements, choose the correct answer from the options given below."),
  opts("Both A and R are true but R is NOT the correct explanation of A", "A is true but R is false",
       "Both A and R are true and R is the correct explanation of A", "A is false but R is true"),
  ["A"],
  None,
  note="Printed as question 40 (a second question 40 after Q41); renumbered 42 because the numbering 31-60 otherwise has a repeat and no 42.")

q(43, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In an n-p-n common emitter (CE) transistor the collector current changes from 5 mA to 16 mA for the change in base current from 100 \(\mu\)A and 200 \(\mu\)A, respectively. The current gain of transistor is_____."),
  opts("9", "210", "110", "0.9"),
  ["C"],
  p(r"\(B = \frac{\Delta I_C}{\Delta I_B} = \frac{(16 - 5) \times 10^{-3}}{(200 - 100) \times 10^{-6}} = \frac{11 \times 10^{-3}}{100 \times 10^{-6}} = 110\)"))

q(44, "Electromagnetic Waves",
  p(r"The amplitude of \(15\sin(1000\pi t)\) is modulated by \(10\sin(4\pi t)\) signal. The amplitude modulated signal contains frequencies of",
    "(A) 500 Hz",
    "(B) 2 Hz",
    "(C) 250 Hz",
    "(D) 498 Hz",
    "(E) 502 Hz",
    "Choose the correct answer from the options given below:"),
  opts("A, D and E only", "A and D only", "A and C only", "A and B only"),
  ["A"],
  p(r"\(C(t) = 10\sin(1000\pi t) \Rightarrow \omega_c = 1000\pi = 2\pi f_c\)",
    r"\(f_c = 500\) Hz",
    r"\(m(t) = 5\sin(4\pi t) \Rightarrow \omega_m = 4\pi = 2\pi f_m\)",
    r"\(f_m = 2\) Hz",
    "The frequencies contained in the resultant amplitude modulated wave:-",
    r"\(f_c,\ f_c + f_m,\ f_c - f_m\)",
    "= 500 Hz, 502 Hz, 498 Hz"),
  note="The question gives the amplitudes as 15 and 10; the printed working uses 10 and 5. The frequencies, and so the answer, are unaffected.")

at(7)

q(45, "Units and Measurement",
  p("Match List I with List II",
    "<strong>LIST-I</strong>",
    "(A) Spring constant",
    "(B) Angular speed",
    "(C) Angular momentum",
    "(D) Moment of Inertia",
    "<strong>LIST-II</strong>",
    r"(I) \([T^{-1}]\)",
    r"(II) \([MT^{-2}]\)",
    r"(III) \([ML^2]\)",
    r"(IV) \([ML^2T^{-1}]\)",
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-II, D-IV", "A-II, B-III, C-I, D-IV", "A-IV, B-I, C-III, D-II", "A-II, B-I, C-IV, D-III"),
  ["D"],
  p("Moment of inertia",
    r"\(I = mr^2\)",
    r"\([I] = [M][L^2] = ML^2\)",
    r"Angular speed \(\omega = \frac{d\theta}{dt} = \frac{1}{T} = M^0L^0T^{-1}\)",
    r"Angular momentum \(L = mvr = (M)(L/T)(L) = M^1L^2T^{-1}\)",
    r"spring constant \(K = \frac{F}{x} = \frac{M^1T^1T^{-2}}{L^1} = M^1L^0T^{-2}\)"),
  note="The printed working writes spring constant as M^1 T^1 T^-2 / L^1 where it means M L T^-2 / L; the result M T^-2 is correct.")

q(46, "Kinetic Theory",
  p("If the r. m. s speed of chlorine molecule is 490 m/s at 27°C, the r. m. s speed of argon molecules at the same temperature will be (Atomic mass of argon = 39.9 u, molecular mass of chlorine = 70.9 u)"),
  opts("751.7 m/s", "651.7 m/s", "451.7 m/s", "551.7 m/s"),
  ["B"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(V_{rms} \propto \frac{1}{\sqrt{M}}\)",
    r"\(\frac{V_{Ar}}{V_{Cl}} = \sqrt{\frac{M_{Cl}}{M_{Ar}}} \Rightarrow V_{Ar} = V_{Cl}\sqrt{\frac{M_{Cl}}{M_{Ar}}} = 490\sqrt{\frac{70.9}{39.9}} = 651.7\) m/s"))

q(47, "Magnetism and Matter",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> The diamagnetic property depends on temperature.",
    "<strong>Statement II:</strong> The induced magnetic dipole moment in a diamagnetic sample is always opposite to the magnetizing field.",
    "In the light of given statements, choose the correct answer from the options given below."),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are False.",
       "Statement I is incorrect but Statement II is true.", "Statement I is correct but Statement II is false."),
  ["C"],
  None)

at(8)

q(48, "Oscillations",
  p("A particle is executing simple harmonic motion (SHM). The ratio of potential energy and kinetic energy of the particle when its displacement is half of its amplitude will be"),
  opts("1 : 3", "1 : 1", "1 : 4", "2 : 1"),
  ["A"],
  p(r"\(U = \frac{1}{2}m\omega^2x^2\) &amp; \(K = \frac{1}{2}m\omega^2(A^2 - x^2)\)",
    r"so \(\frac{U}{K} = \frac{x^2}{A^2 - x^2} = \frac{(A/2)^2}{A^2 - (A/2)^2} = \frac{1/4}{1 - 1/4} = \frac{1}{4} \times \frac{4}{3} = \frac{1}{3}\)"))

q(49, "Atoms",
  p("A 12.5 eV electron beam is used to bombard gaseous hydrogen at room temperature. The number of spectral lines emitted will be:"),
  opts("4", "1", "2", "3"),
  ["D"],
  p(r"A hydrogen atom in the ground state can take at most 12.5 eV from an electron of the beam.",
    r"\(E_3 - E_1 = 13.6\left(1 - \frac{1}{9}\right) = 12.09\) eV \(\lt\) 12.5 eV, while \(E_4 - E_1 = 13.6\left(1 - \frac{1}{16}\right) = 12.75\) eV \(\gt\) 12.5 eV",
    r"So the atoms are excited up to n = 3, and the number of spectral lines emitted is \(\frac{n(n - 1)}{2} = \frac{3 \times 2}{2} = 3\)"),
  key='Verified on review (NTA key: option 2, Resonance: Bonus)',
  note="NTA's key gives 1 line and Resonance marks the question Bonus. A 12.5 eV electron can raise a hydrogen atom from n = 1 to n = 3 (12.09 eV) but not to n = 4 (12.75 eV), so 3 lines are emitted (option 4). The source prints no working; a solution has been added.")

q(50, "Electric Charges and Fields",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A:</strong> If an electric dipole of dipole moment \(30 \times 10^{-5}\) Cm is enclosed by a closed surface, the net flux coming out of the surface will be zero.",
    "<strong>Reason R:</strong> Electric dipole consists of two equal and opposite charges.",
    "In the light of above, statements, choose the correct answer from the options given below."),
  opts("A is false but R is true", "Both A and R are true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A", "A is true but R is false"),
  ["B"],
  p("Both the statements are correct."))

q(51, "Work, Energy and Power",
  p("To maintain a speed of 80 km/h by a bus of mass 500 kg on a plane rough road for 4 km distance, the work done by the engine of the bus will be______ KJ. [The coefficient of friction between tyre of bus and road is 0.04.]"),
  [],
  {"value": 784, "tolerance": 0},
  p("The value of rolling friction",
    r"\(F = \mu mg = 0.04 \times 500 \times 10 = 196\) N",
    r"So, \(W = Fs = 196 \times 4 \times 10^3 = 784 \times 10^3\) J"))

at(9)

q(52, "Nuclei",
  p(r"A common example of alpha decay is",
    r"\(^{238}_{92}\mathrm{U} \longrightarrow {}^{234}_{90}\mathrm{Th} + {}^{4}_{2}\mathrm{He} + Q\)",
    "Given:",
    r"\(^{238}_{92}\mathrm{U} = 238.05060\) u",
    r"\(^{234}_{90}\mathrm{Th} = 234.04360\) u",
    r"\(^{4}_{2}\mathrm{He} = 4.00260\) u and \(1\,\mathrm{u} = 931.5\ \frac{\mathrm{MeV}}{c^2}\)",
    r"The energy released (Q) during the alpha decay of \(^{238}_{92}\mathrm{U}\) is_____MeV"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\Delta m = 238.05060 - (234.04360 + 4.00260) = 0.0044\)",
    r"So \(Q = \Delta m \times 931.5 = 0.0044 \times 931.5 = 4.0986\) MeV"))

q(53, "Electromagnetic Induction",
  p(r"A conducting circular loop is placed in a uniform magnetic field of 0.4 T with its plane perpendicular to the field. Somehow, the radius of the loop starts expanding at a constant rate of 1 mm/s. The magnitude of induced emf in the loop at an instant when the radius of the loop is 2 cm will be \(\mu\)V."),
  [],
  {"value": 50, "tolerance": 0},
  p(r"\(\phi = BA = (0.4)\pi r^2\)",
    r"\(\text{emf} = \frac{d\phi}{dt} = (0.4\pi)\left(2r\,\frac{dr}{dt}\right)\)",
    r"\(\text{emf} = 0.8\pi r\left(\frac{dr}{dt}\right)\)",
    r"\(\text{emf} = 0.8 \times 3.14 \times (2 \times 10^{-2})(1 \times 10^{-3})\)",
    r"\(\text{emf} = 50\,\mu\) volt"))

q(54, "Electrostatic Potential and Capacitance",
  p("64 identical drops each charged upto potential of 10 mV are combined to form a bigger drop. The potential of the bigger drop will be ______mV."),
  [],
  {"value": 160, "tolerance": 0},
  p("Charge on the bigger drop = nq",
    r"Radius of the bigger drop = \(n^{1/3}R\)",
    r"\(V \propto \frac{q}{R} = \frac{n}{n^{1/3}} = n^{2/3}\) times \(= (64)^{2/3} = 16\) times",
    r"\(= 16 \times 10\) m volt \(= 160\) m volt"))

at(10)

q(55, "Magnetism and Matter",
  p(r"A compass needle oscillates 20 times per minute at a place where the dip is \(30^\circ\) and 30 times per minute where the dip is \(60^\circ\). The ratio of total magnetic field due to the earth at two places respectively is \(\frac{4}{\sqrt{x}}\). The value of x is"),
  [],
  {"value": 243, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{I}{MB}}\) so \(T \propto \frac{I}{\sqrt{B}}\)",
    r"\(T = \frac{1}{20}\) min &amp; \(T^1 = \frac{1}{30}\) min.",
    r"\(\frac{T}{T'} = \sqrt{\frac{B'\cos 60^\circ}{B\cos 30^\circ}} \Rightarrow \frac{B'}{B} = \sqrt{3}\left(\frac{T}{T'}\right)^2 = \sqrt{3}\left(\frac{3}{2}\right)^2 = \sqrt{3}\,\frac{9}{4}\)",
    r"So \(\frac{B}{B'} = \frac{4}{9\sqrt{3}} = \frac{4}{\sqrt{243}}\)"))

q(56, "System of Particles and Rotational Motion",
  p(r"For a rolling spherical shell, the ratio of rotational kinetic energy and total kinetic energy is \(\frac{x}{5}\). The value of x is__________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{K_R}{K_T} = \frac{\frac{1}{2}I\omega^2}{\frac{1}{2}I\omega^2 + \frac{1}{2}MV^2} = \frac{\frac{1}{2}\frac{2}{3}MR^2\omega^2}{\frac{1}{2}\frac{2}{3}MR^2\omega^2 + \frac{1}{2}MR^2\omega^2} = \frac{\frac{2}{3}}{\frac{2}{3} + 1} = \frac{2}{5}\)"))

q(57, "Mechanical Properties of Fluids",
  p(r"Glycerin of density \(1.25 \times 10^3\) kg m<sup>&minus;3</sup> is flowing through the conical section of pipe. The area of cross-section of the pipe at its ends are 10 cm<sup>2</sup> and 5 cm<sup>2</sup> and pressure drop across its length is 3 Nm<sup>&minus;2</sup>. The rate of flow of glycerin through the pipe is \(x \times 10^{-5}\ \mathrm{m^3s^{-1}}\). The value of x is________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(A_1V_1 = A_2V_2\)",
    r"\(\Rightarrow 10V_1 = 5V_2 \Rightarrow V_2 = 2V_1\)",
    r"and \(P_1 + \frac{1}{2}\rho V_1^2 = P_2 + \frac{1}{2}\rho V_2^2\)",
    r"\(\Rightarrow P_1 - P_2 = \frac{1}{2}\rho(V_2^2 - V_1^2)\)",
    r"\(\Rightarrow 3 = \frac{1}{2} \times 1.25 \times 10^3 \times 3V_1^2\)",
    r"\(\Rightarrow V_1^2 = \frac{200}{125 \times 10^3} = \frac{1}{625}\)",
    r"\(\Rightarrow V_1 = \frac{1}{25}\) m/s",
    r"So rate of flow \(\theta = A_1V_1 = 10 \times 10^{-4} \times \frac{1}{25} = 4 \times 10^{-5}\) m<sup>3</sup>/s"))

at(11)

q(58, "Waves",
  p(r"For a certain organ pipe, the first three resonance frequencies are in the ratio of 1 : 3 : 5 respectively. If the frequency of fifth harmonic is 405 Hz and the speed of sound in air is 324 ms<sup>&minus;1</sup> the length of the organ pipe is ______m."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(405 = 5\,\frac{V}{4\ell} \Rightarrow \ell = \frac{5 \times 324}{4 \times 405} = 1\)"))

q(59, "Ray Optics and Optical Instruments",
  p("Two convex lenses of focal length 20 cm each are placed coaxially with a separation of 60 cm between them. The image of the distant object formed by the combination is at _______cm from the first lens."),
  [],
  {"value": 100, "tolerance": 0},
  p(img(59, 11, (130, 705, 785, 945), "ray diagram: parallel rays through the first lens (f1 = 20 cm) form an image I1 at 20 cm beyond it; I1 is 40 cm from the second lens (f2 = 20 cm), which forms the final image I2 40 cm beyond it, 60 cm + 40 cm = 100 cm from the first lens", level=200),
    r"For \(2^{nd}\) lens",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f};\ \frac{1}{v} - \frac{1}{-40} = \frac{1}{20};\ \frac{1}{v} = \frac{1}{20} - \frac{1}{40};\ v = 40\) cm",
    r"\(\therefore\) Distance of final image from first lens = (60 + 40) cm = 100 cm"))

q(60, "Current Electricity",
  p(r"The current flowing through a conductor connected across a source is 2 A and 1.2 A at \(0^\circ\)C and \(100^\circ\)C respectively. The current flowing through the conductor at \(50^\circ\)C will be______\(\times 10^2\) mA."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(R_2 = R_1(1 + \alpha\Delta T)\)",
    r"let resistance of wire at \(0^\circ\)C is R",
    r"So, \(2R = 1.2R(1 + \alpha\,100)\)",
    r"\(\Rightarrow \alpha = 1/150\)",
    r"and \(2R = iR(1 + \alpha\,50)\)",
    r"\(\Rightarrow 2 = i(1 + 1/150 \times 50) = i(1 + 1/3)\)",
    r"\(\Rightarrow 2 = \frac{4}{3}i \Rightarrow i = 3/2 = 1.5\) A"))

paper.save()
