"""6 Apr 2023 Shift 2, Physics (Q31-Q60 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-06-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(31, "Current Electricity",
  p(r"A student is provided with a variable voltage source V, a test resistor \(R_T = 100\ \Omega\), two identical galvanometers \(G_1\) and \(G_2\) and two additional; resistors, \(R_1 = 10\ \mathrm{M\Omega}\) and \(R_2 = 0.001\ \Omega\). For conducting an experiment to verify ohm's law, the most suitable circuit is :"),
  opts(img(31, 2, (225, 265, 705, 470), "circuit 1: the test resistor R_T has a branch in parallel with it made of galvanometer G1 with R2 across it; in series with this, in the main loop with the variable source V, is galvanometer G2 with R1 across it"),
       img(31, 2, (225, 485, 705, 695), "circuit 2: the test resistor R_T has a branch in parallel with it made of galvanometer G1 in series with R1; in series with this, in the main loop with the variable source V, is galvanometer G2 with R2 across it"),
       img(31, 2, (225, 710, 705, 915), "circuit 3: the test resistor R_T has a branch in parallel with it made of galvanometer G1 with R2 across it; in series with this, in the main loop with the variable source V, are galvanometer G2 and R1 in series"),
       img(31, 2, (225, 945, 705, 1145), "circuit 4: the test resistor R_T has a branch in parallel with it made of galvanometer G1 with R1 across it; in series with this, in the main loop with the variable source V, are galvanometer G2 and R2 in series")),
  ["B"],
  p("Voltmeter required high resistance in series to galvanometer and connected parallel with test resistance",
    "Ammeter required small resistance in parallel to galvanometer and connected series with test resistance"))

at(3)

q(32, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R",
    "Assertion A : Diffusion current in a p-n junction is greater than the drift current in magnitude if the junction is forward biased.",
    "Reason R : Diffusion current in a p-n junction is from the n-side to the p-side if the junction is forward biased.",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Both A and R are correct but R is NOT the correct explanation of A", "A is correct but R is not correct",
       "Both A and R are correct and R is the correct explanation of A", "A is not correct but R is correct"),
  ["B"],
  p("Diffusion current through diode is from P side to N side"))

q(33, "Electromagnetic Waves",
  p(r"The energy density associated with electric field \(\vec{E}\) and magnetic field \(\vec{B}\) of an electromagnetic wave in free space is given by (\(\epsilon_0\) – permittivity of free space, \(\mu_0\) – permeability of free space)"),
  opts(r"\(U_E = \frac{\epsilon_0E^2}{2},\ U_B = \frac{\mu_0B^2}{2}\)", r"\(U_E = \frac{\epsilon_0E^2}{2},\ U_B = \frac{B^2}{2\mu_0}\)",
       r"\(U_E = \frac{E^2}{2\epsilon_0},\ U_B = \frac{B^2}{2\mu_0}\)", r"\(U_E = \frac{E^2}{2\epsilon_0},\ U_B = \frac{\mu_0B^2}{2}\)"),
  ["B"],
  None)

q(34, "Motion in a Plane",
  p(r"As shown in the figure, a particle is moving with constant speed \(\pi\) m/s. Considering its motion from A to B, the magnitude of the average velocity is :",
    img(34, 3, (475, 762, 700, 925), "circle with centre O; the particle starts at A on the right with velocity v upward, and reaches B on the upper left after an angle of 120 degrees, where its velocity v points down and to the left")),
  opts(r"\(\sqrt{3}\) m/s", r"\(1.5\sqrt{3}\) m/s", r"\(\pi\) m/s", r"\(2\sqrt{3}\) m/s"),
  ["B"],
  p(img(34, 3, (170, 1033, 460, 1222), "circle with the particle at A on the right moving upward with v = π and at B on the upper left, 120 degrees from A, with the dotted chord AB"),
    r"\(V_{av} = \frac{s}{t} = \frac{\text{displacement}}{\text{time}} = \frac{2R\sin\theta/2}{\left(\frac{R\theta}{v}\right)} = \frac{2R\sin\frac{2\pi/3}{2}}{\left[\frac{R\left(\frac{2\pi}{3}\right)}{v}\right]} = 2R\frac{\sqrt{3}}{2}\frac{v}{R\left(\frac{2\pi}{3}\right)} = \frac{3\sqrt{3}v}{2\pi} = 1.5\sqrt{3}\)"))

at(4)

q(35, "Alternating Current",
  p(r"A capacitor of capacitance \(150.0\ \mu\mathrm{F}\) is connected to an alternating source of emf given by \(E = 36\sin(120\pi t)\) V. The maximum value of current in the circuit"),
  opts(r"\(\frac{1}{\sqrt{2}}\) A", r"\(\sqrt{2}\) A", r"\(2\sqrt{2}\) A", "2A"),
  ["D"],
  p(r"\(x_C = \frac{1}{\omega C} = \frac{1}{150 \times 10^{-6} \times 120\pi} = \frac{1}{18000 \times 10^{-6}\pi} = \frac{10^3}{18\pi}\)",
    r"\(I_{max} = \frac{V_{max}}{x_C} = \frac{36 \times 18\pi}{10^3} = 2.03 \approx 2\)"))

q(36, "Wave Optics",
  p("Given below are two statement : one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A</strong> : The phase difference of two light waves change if they travel through different media having same thickness, but different indices of refraction.",
    "<strong>Reason R</strong> : The wavelengths of waves are different in different media. In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both A and R are correct but R is NOT the correct explanation of A", "A is correct but R is not correct",
       "A is not correct but R is correct", "Both A and R are correct and R is the correct explanation of A"),
  ["D"],
  p(r"\(\frac{\lambda_1}{\lambda_2} = \frac{n_2}{n_1}\)"))

q(37, "Current Electricity",
  p("Figure shows a part of an electric circuit. The potentials at points a, b and c are 30 V, 12 V and 2 V respectively. The current through the 20Ω resistor will be",
    img(37, 4, (410, 780, 770, 926), "from point a a 10 ohm resistor leads to a junction, which splits into a 20 ohm resistor leading to point b and a 30 ohm resistor leading to point c")),
  opts("0.4 A", "1.0A", "0.6 A", "0.2 A"),
  ["A"],
  p(img(37, 4, (170, 1030, 580, 1185), "point a at 30 V connected through 10 ohm to a junction x, which connects through 20 ohm to 12 V and through 30 ohm to 2 V"),
    "Using KCL",
    r"\(\frac{30 - x}{10} + \frac{12 - x}{20} + \frac{2 - x}{30} = 0\)",
    r"\(\Rightarrow 6(30 - x) + 3(12 - x) + 2(2 - x) = 0 \Rightarrow 180 - 6x + 36 - 3x + 4 - 2x = 0 \Rightarrow x = \frac{220}{11} \Rightarrow x = 20\) Volt",
    r"so current in \(20\ \Omega\) resistance is",
    r"\(i = \frac{20 - 12}{20} = \frac{8}{20} = 0.4\) A"))

at(5)

q(38, "Electromagnetic Waves",
  p(r"For an amplitude modulated wave the minimum amplitude is 3 V, while the modulation index is 60%. The maximum amplitude of the modulated wave is :"),
  opts("10V", "5 V", "12 V", "15V"),
  ["C"],
  p(r"\(\mu = \frac{A_m}{A_c} = 0.6 \Rightarrow A_m = 0.6A_C\)",
    r"\((A_{eq})_{min} = A_C - A_m = A_C - 0.6A_C = 0.4A_C\)",
    r"\(A_m = 1.5\) Volt",
    r"\((A_{eq})_{max.} = A_C + A_m = 0.6A_C + A_C = 1.6A_C\)",
    r"\(\frac{A_{max}}{A_{min}} = \frac{1.6A_C}{0.4A_C} = 4\)",
    r"\(A_{max} = 12\)"),
  note="The printed question repeats its sentence ('The maximum amplitude is 3V, while the modulation index is 60%'); the duplicate is left out. The printed working line 'A_m = 1.5 Volt' does not follow from the data (A_c = 7.5 V gives A_m = 4.5 V), but the answer 12 V is unaffected.")

q(39, "Gravitation",
  p("The weight of a body on the surface of the earth is 100 N. The gravitational force on it when taken at a height, from the surface of earth equal to one-fourth the radius of the earth is :"),
  opts("64 N", "25 N", "50 N", "100 N"),
  ["A"],
  p(r"\(g' = \frac{g}{\left(1 + \frac{h}{R}\right)^2}\)",
    r"\(g' = \frac{g}{\left(1 + \frac{R/4}{R}\right)^2} \Rightarrow g' = \frac{16}{25}g \Rightarrow mg' = \frac{16}{25}mg \Rightarrow mg' = \frac{16}{25} \times 100 = 64\) N"))

q(40, "Dual Nature of Radiation and Matter",
  p("The work function of Aluminium and Gold are 4.1 eV and 5.1 eV respectively. The ratio of the stopping potential versus frequency plot for Gold to that of Aluminium is"),
  opts("2", "1.5", "1.24", "1"),
  ["D"],
  p(r"\(KE_{max} = h\nu - W\)",
    r"\(eV_{st} = h\left(\nu - \frac{W}{h}\right);\ V_{st} = \frac{h}{e}\left(\nu - \frac{W}{h}\right)\)",
    r"slope \(= h/e\) = same for each material",
    img(40, 5, (400, 1120, 790, 1390), "graph of stopping potential V_st against frequency ν: a straight line starting from the threshold frequency V_th = W/h on the ν axis, with slope = tan θ = h/e")))

at(6)

q(41, "Motion in a Straight Line",
  p(r"A particle start with an initial velocity of \(10.0\ \mathrm{ms^{-1}}\) along x-direction and accelerates uniformly at the rate of \(2.0\ \mathrm{ms^{-2}}\). The time taken by the particle to reach the velocity of \(60.0\ \mathrm{ms^{-1}}\) is______."),
  opts("3s", "30s", "25 s", "6s"),
  ["C"],
  p(r"\(V = 10 + at\)",
    r"\(60 = 10 + (2)(t)\)",
    r"\(t = \frac{50}{2} = 25\) s"))

q(42, "Waves",
  p("The ratio of speed of sound in hydrogen gas to the speed of sound in oxygen gas at the same temperature is"),
  opts("1 : 4", "4 : 1", "1 : 1", "1 : 2"),
  ["B"],
  p(r"\(T_1 = T_2\) and \(\gamma_1 = \gamma_2\) (Both diatomic)",
    r"\(\frac{V_{H_2}}{V_{O_2}} = \sqrt{\frac{M_{O_2}}{M_{H_2}}} = \sqrt{\frac{32}{2}} = \frac{4}{1}\)"))

q(43, "Gravitation",
  p("Choose the incorrect statement from the following"),
  opts("The speed of satellite in a given circular orbit remains constant.",
       "When a body falls towards earth, the displacement of earth towards the body is negligible.",
       "The linear speed of a planet revolving around the sun remains constant.",
       "For a planet revolving around the sun in an elliptical orbit, the total energy of the planet remains constant."),
  ["C"],
  p("Theory based"))

q(44, "Mechanical Properties of Fluids",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A:</strong> When you squeeze one end of a tube to get toothpaste out from the other end, Pascal's principle is observed.",
    "<strong>Reason R :</strong> A change in the pressure applied to an enclosed incompressible fluid is transmitted undiminished to every portion of the fluid and to the walls of its container.",
    "In the light of the above statements, choose the most appropriate answer from the options given below"),
  opts("Both A and R are correct but R is NOT the correct explanation of A", "Both A and R are correct and R is the correct explanation of A",
       "A is not correct but R is correct", "A is correct but R is not correct"),
  ["B"],
  p("Theory based"))

at(7)

q(45, "Atoms",
  p(r"A small particle of mass m moves in such a way that its potential energy \(U = \frac{1}{2}m\omega^2r^2\) where \(\omega\) is constant and r is the distance of the particle from origin. Assuming Bohr's quantization of momentum and circular orbit, the radius of \(n_{th}\) orbit will be proportional to."),
  opts(r"\(n^2\)", r"\(\sqrt{n}\)", r"\(\frac{1}{n}\)", "n"),
  ["B"],
  p(r"\(mvr = \frac{nh}{2\pi}\)",
    r"\(m\omega r^2 = \frac{nh}{2\pi}\)",
    r"\(r \propto \sqrt{n}\)"))

q(46, "Laws of Motion",
  p("A child of mass 5 kg is going round a merry -go round that makes 1 rotation in 3.14 s. The radius of the merry-go-round in 2m. The centrifugal force on the child will be"),
  opts("100 N", "80 N", "40 N", "50 N"),
  ["C"],
  p(r"\(F_c = m\omega^2R = m\left(\frac{2\pi}{T}\right)^2R\)",
    r"Here \(T = 3.14 = \pi\)",
    r"\(= 5\left(\frac{2\pi}{\pi}\right)^2(2) = 40\) N"))

q(47, "Electric Charges and Fields",
  p(r"A dipole comprises of two charged particles of identical magnitude q and opposite in nature. The mass 'm' of the positive charged particle is half of the mass of the negative charged particle. The two charges are separated by a distance '\(\ell\)'. If the dipole is placed in a uniform electric field '\(\vec{E}\)' in such a way that dipole axis makes a very small angle with the electric field '\(\vec{E}\)'. The angular frequency of the oscillations of the dipole when released is given by :"),
  opts(r"\(\sqrt{\frac{8qE}{m\ell}}\)", r"\(\sqrt{\frac{4qE}{m\ell}}\)", r"\(\sqrt{\frac{4qE}{3m\ell}}\)", r"\(\sqrt{\frac{8qE}{3m\ell}}\)"),
  ["A", "B", "C", "D"],
  p(r"\(I_{cm} = \mu\ell^2\)",
    r"\(= \frac{m(2m)}{m + 2m}\ell^2 = \frac{2m\ell^2}{3}\)",
    r"\(-PE\sin\theta = I\alpha\)",
    r"\(\therefore\ \alpha = \frac{PE\theta}{I}\)",
    r"\(\therefore\ \omega = \sqrt{\frac{PE}{I}} = \sqrt{\frac{q\ell E}{\frac{2}{3}m\ell^2}} = \sqrt{\frac{3qE}{2m\ell}} = \sqrt{\frac{1.5qE}{m\ell}}\)",
    r"This matches none of the options; option (3) \(\sqrt{\frac{4qE}{3m\ell}}\) would need the dipole to rotate about the midpoint of the charges instead of its centre of mass."),
  status="BONUS",
  key="Bonus on review (NTA key: option 3, Resonance: Bonus)",
  note="In a uniform field the centre of mass stays at rest, so the dipole turns about it with I = (2/3)mℓ² and ω = √(3qE/2mℓ), which is none of the options. NTA's option (3) comes from taking the axis at the midpoint (I = 3mℓ²/4), which is wrong.")

at(8)

q(48, "Thermal Properties of Matter",
  p(r"A body cools in 7 minutes from \(60^\circ\mathrm{C}\) to \(40^\circ\mathrm{C}\). The temperature of the surrounding is \(10^\circ\mathrm{C}\). The temperature of the body after the next 7 minutes"),
  opts(r"\(34^\circ\mathrm{C}\)", r"\(32^\circ\mathrm{C}\)", r"\(28^\circ\mathrm{C}\)", r"\(30^\circ\mathrm{C}\)"),
  ["C"],
  p(r"\(\frac{dQ_{loss}}{dt} = -ms\frac{dT}{dt} = KA(T - T_0)\)",
    r"\(ms\frac{(60 - 40)}{7\,\mathrm{min}} = KA\left[\left(\frac{60 + 40}{2}\right) - 10\right]\)  .....(i)",
    r"\(ms\frac{40 - T_f}{7\,\mathrm{min}} = KA\left[\frac{40 + T_f}{2} - 10\right]\)  ...(ii)",
    r"Dividing: \(T_f = 28^\circ\mathrm{C}\)"))

q(49, "Experimental Skills",
  p("A 2 meter long scale with least count of 0.2 cm is used to measure the locations of objects on an optical bench. While measuring the focal length of a convex lens, the object pin and the convex lens are placed at 80 cm mark and 1m mark, respectively. The image of the object pin on the other side of lens coincides with image pin that is kept at 180 cm mark. The % error in the estimation of focal length is"),
  opts("0.85", "1.02", "0.51", "1.70"),
  ["D"],
  p(r"\(\frac{1}{f} = \frac{1}{v} - \frac{1}{u}\)",
    r"\(\frac{1}{f} = \frac{1}{80} - \frac{1}{-20} = \frac{1}{16}\)",
    r"\(f = 16\)",
    "error in f",
    r"\(\frac{df}{f^2} = \pm\left[\frac{du}{u^2} + \frac{dv}{v^2}\right]\)",
    r"\(\frac{df}{f} = \pm\left[\frac{0.4}{20^2} + \frac{0.4}{80^2}\right] \times 16\)",
    r"\(\frac{df}{f} \times 100 = \pm 16 \times 0.4\left[\frac{6400 + 400}{6400 \times 400}\right] \times 100\%\)",
    r"\(= \pm 16 \times 0.4 \times \frac{68}{64} \times \frac{1}{4}\%\)",
    r"\(\pm\frac{6.8}{4} \times \frac{1}{4}\% = \pm 1.7\%\)"))

at(9)

q(50, "Kinetic Theory",
  p(r"The temperature of an ideal gas is increased from 200 K to 800 K. If r.m.s. speed of gas at 200 K is \(v_0\). Then, r.m.s. speed of the gas at 800 K will be"),
  opts(r"\(\frac{v_0}{4}\)", r"\(v_0\)", r"\(2v_0\)", r"\(4v_0\)"),
  ["C"],
  p(r"\(C_{rms} = \sqrt{\frac{3RT}{m_0}} \Rightarrow C_{rms} \propto \sqrt{T}\)",
    r"\(C_{rms} \propto \sqrt{4}\) times = 2 times"))

q(51, "Wave Optics",
  p(r"A beam of light consisting of two wavelengths 7000 and 5500 Å is used to obtain interference pattern in Young's double slit experiment. The distance between the slits is 2.5 mm and the distance between the plane of slits and the screen is 150 cm. The least distance from the central fringe, where the bright fringes due to both the wavelengths coincide, is \(n \times 10^{-5}\) m. The value of n is_______."),
  [],
  {"value": 462, "tolerance": 0},
  p(r"\(n_1\lambda_1 = n_2\lambda_2\)",
    r"\(n_1 \times 70 = n_2 \times 55\)",
    r"So \(n_1 = 11\) and \(n_2 = 14\)",
    r"\(x = n_1 \times \frac{\lambda_1D}{d} = \frac{11 \times 7 \times 10^{-7} \times 15}{0.25} = 462 \times 10^{-5}\) m"))

q(52, "Atoms",
  p(r"Experimentally it is found that 12.8 eV energy is required to separate a hydrogen atom into a proton and an electron. So the orbital radius of the electron in a hydrogen atom is \(9/x \times 10^{-10}\) m. The value of the x is :_______ (\(1\,\mathrm{eV} = 1.6 \times 10^{-19}\) J, \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \mathrm{Nm^2/C^2}\) and electronic charge \(= 1.6 \times 10^{-19}\) C)"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\frac{Ke^2}{2r} = 12.8\) eV",
    r"\(\frac{Ke}{2r} = 12.8\)",
    r"\(r = \frac{9 \times 10^9 \times 1.6 \times 10^{-19}}{2 \times 12.8} = \frac{9 \times 10^{-10}}{16}\) m",
    r"\(x = 16\)"))

at(10)

q(53, "Current Electricity",
  p(r"As shown in the figure, the voltmeter reads 2V across \(5\ \Omega\) resistor. The resistance of the voltmeter is_____\(\Omega\).",
    img(53, 10, (400, 185, 780, 410), "a 3 V battery in a loop with a 2 ohm resistor; a 5 ohm resistor and a voltmeter V are connected in parallel across the other side of the loop")),
  [],
  {"value": 20, "tolerance": 0},
  p(img(53, 10, (180, 535, 590, 745), "the same circuit with node potentials marked: 3 V at the battery side, 2 V at the junction after the 2 ohm resistor and 0 at the other end; currents 0.5 through the 2 ohm resistor, 0.4 through the 5 ohm resistor and 0.1 through the voltmeter"),
    r"Current in \(2\Omega\) resistance is \(= \frac{3 - 2}{2} = \frac{1}{2} = 0.5\)",
    r"Current in \(5\Omega\) resistance is \(= \frac{2 - 0}{5} = \frac{2}{5} = 0.4\)",
    "So current in voltmeter = 0.5 – 0.4 = 0.1 A",
    "So for voltmeter V = iR",
    r"\(2 = 0.1 \times R \Rightarrow R = 20\ \Omega\)"))

q(54, "Mechanical Properties of Solids",
  p(r"A metal block of mass m is suspended from a rigid support through a metal wire of diameter 14 mm. The tensile stress developed in the wire under equilibrium state is \(7 \times 10^5\ \mathrm{Nm^{-2}}\). The value of mass m is_____kg. (Take, \(g = 9.8\ \mathrm{ms^{-2}}\) and \(\pi = 22/7\))"),
  [],
  {"value": 11, "tolerance": 0},
  p(r"tensile stress \(\sigma = \frac{mg}{\pi r^2} = \frac{4mg}{\pi d^2}\);",
    r"\(m = \frac{\sigma\pi d^2}{4g} = 11\) kg"))

at(11)

q(55, "Work, Energy and Power",
  p(r"A body is dropped on ground from a height '\(h_1\)' and after hitting the ground, it rebounds to a height '\(h_2\)'. If the ratio of velocities of the body just before and after hitting ground is 4, then percentage loss in kinetic energy of the body is \(\frac{x}{4}\). The value of x is _____"),
  [],
  {"value": 375, "tolerance": 0},
  p(r"\(\frac{\sqrt{2gh_1}}{\sqrt{2gh_2}} = 4\)",
    r"\(h_1 = 16h_2\)",
    r"percentage loss in kinetic energy \(= \frac{mg(h_1 - h_2)}{mgh_1} \times 100 = \frac{x}{4}\)",
    r"\(x = 375\)"))

q(56, "System of Particles and Rotational Motion",
  p(r"A ring and a solid sphere rotating about an axis passing through their centres have same radii of gyration. The axis of rotation is perpendicular to plane of ring. The ratio of radius of ring to that of sphere is \(\sqrt{\frac{2}{x}}\). The value of x is _____"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(MR_1^2 = MK^2\)",
    r"\(\frac{2}{5}MR_2^2 = MK^2\)",
    r"\(\therefore\ R_1^2 = \frac{2}{5}R_2^2\)",
    r"\(\frac{R_1}{R_2} = \sqrt{\frac{2}{5}}\)"))

q(57, "Moving Charges and Magnetism",
  p(r"A proton with a kinetic energy of 2.0 eV moves into a region of uniform magnetic field of magnitude \(\frac{\pi}{2} \times 10^{-3}\) T. The angle between the direction of magnetic field and velocity of proton is \(60^\circ\). The pitch of the helical path taken by the proton is _____ cm. (Take, mass of proton = \(1.6 \times 10^{-27}\) kg and Charge on proton = \(1.6 \times 10^{-19}\) C)."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Pitch \(= V\cos\theta\,(T)\)",
    r"\(= V\cos\theta\,\frac{2\pi m}{qB}\)",
    r"\(= \sqrt{\frac{2E_k}{m}}\cos\theta\,\frac{2\pi m}{qB} = 0.4\) m = 40 cm"))

at(12)

q(58, "Electrostatic Potential and Capacitance",
  p(r"As shown in the figure, two parallel plate capacitors having equal plate area of \(200\ \mathrm{cm^2}\) are joined in such a way that \(a \neq b\). The equivalent capacitance of the combination is \(x\,\epsilon_0\) F. The value of x is _____",
    img(58, 12, (440, 200, 835, 405), "four parallel plates in a stack: the upper two plates are a distance a apart, the lower two a distance b apart, the middle two plates are c = 1 mm apart, and the total distance from the top to the bottom plate is d = 5 mm; a vertical line runs through the centres of the plates")),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(C = \frac{C_1C_2}{C_1 + C_2}\)",
    r"\(= \frac{\frac{\epsilon_0A}{a} \times \frac{\epsilon_0A}{b}}{\epsilon_0A\left[\frac{1}{a} + \frac{1}{b}\right]} = \frac{\epsilon_0A}{a + b} = \frac{\epsilon_0 \times 200 \times 10^{-4}}{4 \times 10^{-3}} = 5\epsilon_0\) F"))

q(59, "Electromagnetic Induction",
  p(r"Two concentric circular coils with radii 1 cm and 1000 cm, and number of turns 10 and 200 respectively are placed coaxially with centres coinciding. The mutual inductance of this arrangement will be _____ \(\times 10^{-8}\) H."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\phi = MI\)",
    r"\(IM = (N_1)\frac{\mu_0N_2I}{2R_2}(\pi R_1^2)\)",
    r"\(M = \frac{\mu_0N_1N_2\pi R_1^2}{2R_2} = \frac{4\pi \times 10^{-7} \times 10 \times 200 \times \pi \times (.01)^2}{2 \times 10} = 4 \times 10^{-4} \times 10^{-4} = 4 \times 10^{-8}\) H"),
  note="The printed working takes the outer radius as 10 m (1000 cm) in the formula and gives 4 × 10⁻⁸ H.")

q(60, "Oscillations",
  p(r"A simple pendulum with length 100 cm and bob of mass 250 g is executing S.H.M. of amplitude 10 cm. The maximum tension in the string is found to be \(\frac{x}{40}\) N. The value of x is _____"),
  [],
  {"value": 99, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}} = \frac{2\pi}{\omega_n} \Rightarrow \omega_n = \sqrt{\frac{g}{\ell}} = \sqrt{\frac{10}{1}} = \sqrt{10}\) rad/sec.",
    r"\(V_{max} = \omega A = \sqrt{\frac{g}{\ell}}A\)",
    r"\(T_{max} = mg + \frac{mV_{max}^2}{\ell} = m\left(g + \frac{V_{max}^2}{\ell}\right) = mg\left(1 + \frac{A^2}{\ell^2}\right)\)",
    r"\(T_{max} = 0.25 \times 9.8\left(1 + \frac{0.01}{1}\right) = 98.98\ \mathrm{N} \approx 99\)"),
  note="The printed working ends '= 98.98 N ≈ 99'; the value of T_max is 2.4745 N, which is 98.98/40 N, so x = 99.")

paper.save()
