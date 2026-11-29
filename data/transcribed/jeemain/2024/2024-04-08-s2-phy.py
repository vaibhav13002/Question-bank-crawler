"""8 Apr 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-08-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Work, Energy and Power",
  p(img(1, 1, (360, 480, 880, 700), "a 5 kg block at the top of a smooth (mu = 0) incline of 30 degrees, 10 m along the incline; at the bottom a 2 m rough horizontal stretch (mu = 0.5) leading to a spring of constant k = 100 N/m fixed to a wall"),
    r"A block is simply released from the top of an inclined plane as shown in the figure above. The maximum compression in the spring when the block hits the spring is :"),
  opts(r"\(\sqrt{6}\) m", "2 m", "1 m", r"\(\sqrt{5}\) m"),
  ["B"],
  p(r"\(w_g + w_{Fr} + w_s = \Delta KE\)",
    r"\(5 \times 10 \times 5 - 0.5 \times 5 \times 10 \times x - \frac{1}{2}Kx^2 = 0 - 0\)",
    r"\(250 = 25x + 50x^2\)",
    r"\(2x^2 + x - 10 = 0\)",
    r"\(x = 2\)"))

q(2, "Nuclei",
  p(r"In a hypothetical fission reaction",
    r"\({}_{92}X^{236} \rightarrow {}_{56}Y^{141} + {}_{36}Z^{92} + 3R\)",
    "The identity of emitted particles (R) is :"),
  opts("Proton", "Electron", "Neutron", r"\(\gamma\)-radiations"),
  ["C"],
  p("Z in LHS = 92",
    "Z in RHS = 56 + 36 = 92",
    "A in LHS = 236",
    "A in RHS = 141 + 92 = 233",
    "So 3 neutrons are released."))

at(1)

q(3, "Electric Charges and Fields",
  p(r"If \(\epsilon_0\) is the permittivity of free space and E is the electric field, then \(\epsilon_0 E^2\) has the dimensions :"),
  opts(r"\([M^0 L^{-2} T A]\)", r"\([M L^{-1} T^{-2}]\)", r"\([M^{-1} L^{-3} T^4 A^2]\)", r"\([M L^2 T^{-2}]\)"),
  ["B"],
  p(r"\(E = \frac{KQ}{R^2}\)",
    r"\(E = \frac{Q}{4\pi\varepsilon_0 R^2}\)",
    r"\(\varepsilon_0 = \frac{Q}{4\pi R^2 E}\)",
    r"Now, \(\varepsilon_0 E^2 = \frac{Q}{4\pi R^2 E} \cdot E^2 = \frac{Q}{4\pi R^2} E\)",
    r"\([\varepsilon_0 E^2] = \left[\frac{QE}{R^2}\right] = \frac{[Q][E]}{[R^2]} = \frac{[Q][W]}{[R^2][Q][R]}\)",
    r"\(= \frac{[W]}{[R^3]} = \frac{ML^2T^{-2}}{L^3} = ML^{-1}T^{-2}\)"))

at(2)

q(4, "Ray Optics and Optical Instruments",
  p("The position of the image formed by the combination of lenses is :",
    img(4, 2, (410, 555, 820, 740), "an object on the axis 30 cm to the left of a convex lens f1 = 10 cm, followed 5 cm later by a concave lens f2 = -10 cm, followed 10 cm later by a convex lens f3 = 30 cm")),
  opts("30 cm (right of third lens)", "15 cm (left of second lens)", "30 cm (left of third lens)", "15 cm (right of second lens)"),
  ["A"],
  p(r"For lens 1 : \(f_1 = 10,\ u = -30,\ v = ?\)",
    r"\(v = \frac{uf}{u+f} = \frac{-30 \times 10}{-30 + 10} = 15\)",
    r"For lens 2 : \(f_1 = -10,\ u = 10,\ v = ?\)",
    r"\(v = \frac{uf}{u+f} = \frac{10 \times -10}{10 - 10} = \infty\)",
    r"For lens 3 : \(f = 30,\ u = -\infty,\ v = ?\)",
    r"So \(v\) will be 30."))

q(5, "Waves",
  p(r"A plane progressive wave is given by \(y = 2\cos 2\pi(330t - x)\) m. The frequency of the wave is :"),
  opts("165 Hz", "330 Hz", "660 Hz", "340 Hz"),
  ["B"],
  p(r"\(y = 2\cos 2\pi(330t - x)\) m",
    r"\(y = A\cos(\omega t - kx)\)",
    r"by comparing \(\omega = 2\pi \times 330\)",
    r"\(2\pi f = 2\pi \times 330\)",
    r"\(f = 330\)"))

at(3)

q(6, "System of Particles and Rotational Motion",
  p(r"A thin circular disc of mass M and radius R is rotating in a horizontal plane about an axis passing through its centre and perpendicular to its plane with angular velocity \(\omega\). If another disc of same dimensions but of mass \(\frac{M}{2}\) is placed gently on the first disc co-axially, then the new angular velocity of the system is :"),
  opts(r"\(\frac{4}{5}\omega\)", r"\(\frac{5}{4}\omega\)", r"\(\frac{2}{3}\omega\)", r"\(\frac{3}{2}\omega\)"),
  ["C"],
  p(r"\(I_1\omega = I_2\omega_2\)",
    r"\(\frac{MR^2}{2}\omega = \frac{3}{2}\left(\frac{MR^2}{2}\right)\omega_2\)",
    r"\(\omega_2 = \frac{2}{3}\omega\)"))

q(7, "Mechanical Properties of Fluids",
  p("A cube of ice floats partly in water and partly in kerosene oil. The ratio of volume of ice immersed in water to that in kerosene oil (specific gravity of Kerosene oil = 0.8, specific gravity of ice = 0.9)",
    img(7, 3, (485, 535, 790, 670), "a cube of ice floating at the interface, partly in water below and partly in kerosene oil above")),
  opts("8 : 9", "5 : 4", "9 : 10", "1 : 1"),
  ["D"],
  p(r"\(v_1\) = volume immersed in water.",
    r"\(v_2\) = volume immersed in oil.",
    r"\(v_1\rho_w g + v_2\rho_o g = (v_1 + v_2)\rho_c g\)",
    r"\(v_1 + \frac{v_2\rho_o}{\rho_w} = (v_1 + v_2)\frac{\rho_c}{\rho_w}\)",
    r"\(= v_1 + 0.8v_2 = 0.9v_1 + 0.9v_2\)",
    r"\(= 0.1v_1 = 0.1v_2\)",
    r"\(v_1 : v_2 = 1 : 1\)"))

q(8, "Kinetic Theory",
  p("Given below are two statements :",
    "<b>Statement (I) :</b> The mean free path of gas molecules is inversely proportional to square of molecular diameter.",
    "<b>Statement (II) :</b> Average kinetic energy of gas molecules is directly proportional to absolute temperature of gas.",
    "In the light of the above statements, choose the correct answer from the option given below:"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["D"],
  p(r"\(\lambda = \frac{RT}{\sqrt{2}\pi d^2 N_A P}\)",
    r"\(KE = \frac{f}{2}nRT\)"))

at(4)

q(9, "Gravitation",
  p("Two satellite A and B go round a planet in circular orbits having radii 4 R and R respectively. If the speed of A is 3v, the speed of B will be :"),
  opts(r"\(\frac{4}{3}v\)", "3v", "6v", "12v"),
  ["C"],
  p(r"\(v = \sqrt{\frac{GM}{R}}\)",
    r"\(\frac{v_A}{v_B} = \sqrt{\frac{R_B}{R_A}} = \sqrt{\frac{R}{4R}} = \frac{1}{2}\)",
    r"\(v_B = 2v_A = 6v\)"))

q(10, "Moving Charges and Magnetism",
  p(r"A long straight wire of radius a carries a steady current I. The current is uniformly distributed across its cross section. The ratio of the magnetic field at \(\frac{a}{2}\) and 2a from axis of the wire is :"),
  opts("1 : 4", "4 : 1", "1 : 1", "3 : 4"),
  ["C"],
  p(r"\(B_1 \cdot 2\pi\frac{a}{2} = \mu_0\frac{1}{4}\)",
    r"\(B_1 = \frac{\mu_0 I}{4\pi a}\)",
    r"\(B_2 \cdot 2\pi \cdot 2a = \mu_0 I\)",
    r"\(B_2 = \frac{\mu_0 I}{4\pi a}\)"))

q(11, "Motion in a Plane",
  p("The angle of projection for a projectile to have same horizontal range and maximum height is :"),
  opts(r"\(\tan^{-1}(2)\)", r"\(\tan^{-1}(4)\)", r"\(\tan^{-1}\left(\frac{1}{4}\right)\)", r"\(\tan^{-1}\left(\frac{1}{2}\right)\)"),
  ["B"],
  p(r"\(\frac{u^2\sin 2\theta}{g} = \frac{u^2\sin^2\theta}{2g}\)",
    r"\(4\sin\theta\cos\theta = \sin^2\theta\)",
    r"\(4 = \tan\theta\)"))

q(12, "Current Electricity",
  p(r"Water boils in an electric kettle in 20 minutes after being switched on. Using the same main supply, the length of the heating element should be ………….. to …………. times of its initial length if the water is to be boiled in 15 minutes."),
  opts(r"increased, \(\frac{3}{4}\)", r"increased, \(\frac{4}{3}\)", r"decreased, \(\frac{3}{4}\)", r"decreased, \(\frac{4}{3}\)"),
  ["C"],
  p(r"\(P = \frac{V^2}{R},\ R = \frac{\rho\ell}{A}\)",
    r"\(P \propto \frac{1}{\ell}\)",
    r"\(\frac{P_1}{P_2} = \frac{t_2}{t_1} = \frac{15}{20} = \frac{\ell_2}{\ell_1}\)",
    r"\(\ell_2 = \frac{3}{4}\ell_1\)"))

at(5)

q(13, "Electrostatic Potential and Capacitance",
  p(r"A capacitor has air as dielectric medium and two conducting plates of area 12 cm<sup>2</sup> and they are 0.6 cm apart. When a slab of dielectric having area 12 cm<sup>2</sup> and 0.6 cm thickness is inserted between the plates, one of the conducting plates has to be moved by 0.2 cm to keep the capacitance same as in previous case. The dielectric constant of the slab is : (Given \(\epsilon_0 = 8.834 \times 10^{-12}\) F/m)"),
  opts("1.50", "1.33", "0.66", "1"),
  ["A"],
  p(r"\(\frac{A\varepsilon_0}{d} = \frac{A\varepsilon_0}{\left(0.2 + \frac{d}{k}\right)}\)",
    r"\(0.6 = 0.2 + \frac{0.6}{k}\)",
    r"\(k = \frac{3}{2}\)"))

q(14, "Laws of Motion",
  p(r"A given object takes n times the time to slide down 45° rough inclined plane as it takes the time to slide down an identical perfectly smooth 45° inclined plane. The coefficient of kinetic friction between the object and the surface of inclined plane is :"),
  opts(r"\(1 - \frac{1}{n^2}\)", r"\(1 - n^2\)", r"\(\sqrt{1 - \frac{1}{n^2}}\)", r"\(\sqrt{1 - n^2}\)"),
  ["A"],
  p(img(14, 5, (510, 695, 730, 890), "an inclined plane of angle 45 degrees with the length of the incline marked l along the slope"),
    r"Case-1 : No friction",
    r"\(a = g\sin\theta\)",
    r"\(\ell = \frac{1}{2}(g\sin\theta)t_1^2\)",
    r"\(t_1 = \sqrt{\frac{2\ell}{g\sin\theta}}\)",
    r"Case-2 : With friction",
    r"\(a = g\sin\theta - \mu g\cos\theta\)",
    r"\(\ell = \frac{1}{2}(g\sin\theta - \mu g\cos\theta)t_2^2\)",
    r"\(\sqrt{\frac{2\ell}{g\sin\theta - \mu g\cos\theta}} = n\sqrt{\frac{2\ell}{g\sin\theta}}\)",
    r"\(\mu = 1 - \frac{1}{n^2}\)"))

q(15, "Alternating Current",
  p(r"A coil of negligible resistance is connected in series with 90 \(\Omega\) resistor across 120 V, 60 Hz supply. A voltmeter reads 36 V across resistance. Inductance of the coil is :"),
  opts("0.76 H", "2.86 H", "0.286 H", "0.91 H"),
  ["A"],
  p(img(15, 6, (470, 155, 750, 355), "a series circuit of an inductor L and a resistor R connected across a 120 V, 60 Hz source, with a voltmeter reading 36 V across R"),
    r"\(36 = I_{rms}R\)",
    r"\(36 = \frac{120}{\sqrt{X_L^2 + R^2}} \times R\)",
    r"\(R = 90\ \Omega \Rightarrow 36 = \frac{120 \times 90}{\sqrt{X_L^2 + 90^2}}\)",
    r"\(\sqrt{X_L^2 + 90^2} = 300\)",
    r"\(X_L^2 = 81900\)",
    r"\(X_L = 286.18\)",
    r"\(\omega L = 286.18\)",
    r"\(L = \frac{286.18}{376.8}\)",
    r"\(L = 0.76\) H"))

at(6)

q(16, "Experimental Skills",
  p("There are 100 divisions on the circular scale of a screw gauge of pitch 1 mm. With no measuring quantity in between the jaws, the zero of the circular scale lies 5 divisions below the reference line. The diameter of a wire is then measured using this screw gauge. It is found the 4 linear scale divisions are clearly visible while 60 divisions on circular scale coincide with the reference line. The diameter of the wire is :"),
  opts("4.65 mm", "4.55 mm", "4.60 mm", "3.35 mm"),
  ["B"],
  p(r"Least count \(= \frac{1}{100}\) mm \(= 0.01\) mm",
    r"zero error \(= +0.05\) mm",
    r"Reading \(= 4 \times 1\) mm \(+ 60 \times 0.01\) mm \(- 0.05\) mm",
    r"\(= 4.55\) mm"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"A proton and an electron have the same de Broglie wavelength. If \(K_p\) and \(K_e\) be the kinetic energies of proton and electron respectively. Then choose the correct relation :"),
  opts(r"\(K_p > K_e\)", r"\(K_p = K_e\)", r"\(K_p = K_e^2\)", r"\(K_p \lt K_e\)"),
  ["D"],
  p(r"De Broglie wavelength of proton and electron \(= \lambda\)",
    r"\(\because \lambda = \frac{h}{p}\)",
    r"\(\therefore p_{proton} = p_{electron}\)",
    r"\(\because KE = \frac{p^2}{2m}\)",
    r"\(\therefore KE_{proton} \lt KE_{electron}\)",
    r"\([K_p \lt K_e]\)"))

at(7)

q(18, "Experimental Skills",
  p(r"Least count of a vernier caliper is \(\frac{1}{20N}\) cm. The value of one division on the main scale is 1 mm. Then the number of divisions of main scale that coincide with N divisions of vernier scale is :"),
  opts(r"\(\left(\frac{2N-1}{20N}\right)\)", r"\(\left(\frac{2N-1}{2}\right)\)", r"\((2N - 1)\)", r"\(\left(\frac{2N-1}{2N}\right)\)"),
  ["B"],
  p(r"Least count of vernier calipers \(= \frac{1}{20N}\) cm",
    r"\(\because\) Least count = 1 MSD \(-\) 1 VSD",
    r"let \(x\) no. of divisions of main scale coincides with N division of vernier scale, then",
    r"\(1\ \mathrm{VSD} = \frac{x \times 1\,\mathrm{mm}}{N}\)",
    r"\(\therefore \frac{1}{20N}\) cm \(= 1\) mm \(- \frac{x \times 1\,\mathrm{mm}}{N}\)",
    r"\(\frac{1}{2N}\) mm \(= 1\) mm \(- \frac{x}{N}\) mm",
    r"\(x = \left(1 - \frac{1}{2N}\right)N\)",
    r"\(x = \frac{2N-1}{2}\)"))

q(19, "Nuclei",
  p(r"If \(M_o\) is the mass of isotope \({}_5^{12}B\), \(M_p\) and \(M_n\) are the masses of proton and neutron, then nuclear binding energy of isotope is :"),
  opts(r"\((5M_p + 7M_n - M_o)C^2\)", r"\((M_o - 5M_p)C^2\)", r"\((M_o - 12M_n)C^2\)", r"\((M_o - 5M_p - 7M_n)C^2\)"),
  ["A"],
  p(r"B.E. \(= \Delta mC^2\)",
    r"\((5M_p + 7M_n - M_o)C^2\)"))

q(20, "Thermodynamics",
  p(r"A diatomic gas (\(\gamma = 1.4\)) does 100 J of work in an isobaric expansion. The heat given to the gas is :"),
  opts("350 J", "490 J", "150 J", "250 J"),
  ["A"],
  p("For Isobaric process",
    r"\(W = P\Delta v = nR\Delta T = 100\) J",
    r"\(Q = \Delta U + W\)",
    r"\(\Delta Q = \frac{f}{2}nR\Delta T + nR\Delta T\)",
    r"\(= \left(\frac{f}{2} + 1\right)nR\Delta T\)",
    r"\(= \left(\frac{5}{2} + 1\right)100 = 350\) J"))

at(8)

q(21, "Magnetism and Matter",
  p(r"The coercivity of a magnet is \(5 \times 10^3\) A/m. The amount of current required to be passed in a solenoid of length 30 cm and the number of turns 150, so that the magnet gets demagnetised when inside the solenoid is …………A."),
  [],
  {"value": 10, "tolerance": 0},
  p(img(21, 8, (525, 320, 705, 495), "a hysteresis loop of B against H with the coercivity H_c marked on the H axis"),
    r"\(H_c = \frac{\mu_o ni}{\mu_o}\)",
    r"\(5 \times 10^3 = \frac{150}{30} \times 100 \times i\)",
    r"\(\frac{50}{5} = i\)",
    r"\(i = 10\)"))

q(22, "Mechanical Properties of Fluids",
  p("Small water droplets of radius 0.01 mm are formed in the upper atmosphere and falling with a terminal velocity of 10 cm/s. Due to condensation, if 8 such droplets are coalesced and formed a larger drop, the new terminal velocity will be ………..cm/s."),
  [],
  {"value": 40, "tolerance": 0},
  p("m = mass of small drop",
    "M = mass of bigger drop",
    r"\(V_t = \frac{2}{9}\frac{R^2(\rho - \sigma)g}{\eta}\)",
    r"\(8 \times m = M\)",
    r"\(8r^3 = R^3 \Rightarrow R = 2r\)",
    r"as \(V_t \propto R^2\ \because\) Radius double so \(V_t\) becomes 4 time",
    r"\(\therefore 4 \times 10 = 40\) cm/s"))

q(23, "Electric Charges and Fields",
  p(r"If the net electric field at point P along Y axis is zero, then the ratio of \(\left|\frac{q_2}{q_3}\right|\) is \(\frac{8}{5\sqrt{x}}\), where x = ……………",
    img(23, 8, (500, 1190, 770, 1390), "point P at height 4 cm above the foot of a perpendicular on a horizontal line; charge +q2 is 2 cm to the left of the foot and charge -q3 is 3 cm to the right")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(23, 9, (480, 140, 740, 340), "the same arrangement with the distances from P to the charges marked as the square root of 20 and the square root of 25, and the angles beta and theta between the 4 cm perpendicular and these lines"),
    r"\(\frac{Kq_2}{20}\cos\beta = \frac{Kq_3}{25}\cos\theta\)",
    r"\(\frac{Kq_2}{20}\cdot\frac{4}{\sqrt{20}} = \frac{Kq_3}{25}\cdot\frac{4}{\sqrt{25}}\)",
    r"\(\frac{q_2}{q_3} = \frac{20}{25}\sqrt{\frac{20}{25}} = \frac{8}{5\sqrt{x}}\)",
    r"\(\Rightarrow \sqrt{x} = \frac{8 \times 25\sqrt{25}}{5 \times 20\sqrt{20}}\)",
    r"\(x = 5\)"))

at(9)

q(24, "Current Electricity",
  p(r"A heater is designed to operate with a power of 1000 W in a 100 V line. It is connected in combination with a resistance of 10 \(\Omega\) and a resistance R, to a 100 V mains as shown in figure. For the heater to operate at 62.5 W, the value of R should be ……………. \(\Omega\).",
    img(24, 9, (465, 703, 765, 845), "a 10 ohm resistor in series with a parallel combination of the heater and a resistor R, connected across a 100 V supply")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(24, 9, (445, 885, 780, 1075), "the same circuit with currents i1 through the 10 ohm resistor, i_H through the heater and i_R through R, and voltages 75 V across the 10 ohm resistor and 25 V across the heater and R"),
    r"\(R_{heater} = \frac{V^2}{P} = \frac{(100)^2}{1000} = 10\ \Omega\)",
    r"For heater \(P = \frac{V^2}{R} \Rightarrow V = \sqrt{PR}\)",
    r"\(V = \sqrt{62.5 \times 10}\)",
    r"\(V = 25\) V",
    r"\(i_1 = \frac{75}{10} = 7.5\) A, \(i_H = \frac{25}{10} = 2.5\) A.",
    r"\(i_R = i_1 - i_H = 5\)",
    r"\(V = IR\)",
    r"\(R = \frac{25}{5} = 5\ \Omega\)"))

at(10)

q(25, "Alternating Current",
  p(r"An alternating emf \(E = 110\sqrt{2}\sin 100t\) volt is applied to a capacitor of 2\(\mu\)F, the rms value of current in the circuit is ………. mA."),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(C = 2\mu f\); \(E = 110\sqrt{2}\sin(100t)\)",
    r"\(X_C = \frac{1}{\omega c} = \frac{1}{100 \times 2 \times 10^{-6}} = \frac{10000}{2} = 5000\ \Omega\)",
    r"\(i_o = \frac{110\sqrt{2}}{5000}\)",
    r"\(i_{rms} = \frac{110\sqrt{2}}{5000\sqrt{2}} = \frac{110}{5}\) mA \(= 22\) mA"))

q(26, "Wave Optics",
  p(r"Two slits are 1 mm apart and the screen is located 1 m away from the slits. A light wavelength 500 nm is used. The width of each slit to obtain 10 maxima of the double slit pattern within the central maximum of the single slit pattern is ……….. \(\times 10^{-4}\) m."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(d = 1\) mm, \(D = 1\) m, \(\lambda = 500\) nm",
    r"\(10\left(\frac{\lambda D}{d}\right) = \frac{2\lambda D}{a}\)",
    r"\(a = \frac{d}{5} = \frac{10 \times 10^{-4}\ \mathrm{m}}{5} = 2 \times 10^{-4}\)"))

q(27, "Oscillations",
  p(r"An object of mass 0.2 kg executes simple harmonic motion along x axis with frequency of \(\left(\frac{25}{\pi}\right)\) Hz. At the position x = 0.04 m the object has kinetic energy 0.5 J and potential energy 0.4 J. The amplitude of oscillation is …………. cm."),
  [],
  {"value": 6, "tolerance": 0},
  p("Total energy = K.E. + P.E.",
    r"at \(x = 0.04\) m, T.E. \(= 0.5 + 0.4 = 0.9\) J",
    r"T.E. \(= \frac{1}{2}m\omega^2A^2 = 0.9\)",
    r"\(= \frac{1}{2} \times 0.2\left(2\pi \times \frac{25}{\pi}\right)^2 \times A^2 = 0.9\)",
    r"\(\Rightarrow A = 0.06\) m",
    r"\(A = 6\) cm"))

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A potential divider circuit is connected with a dc source of 20 V, a light emitting diode of glow in voltage 1.8 V and a zener diode of breakdown voltage of 3.2 V. The length (PR) of the resistive wire is 20 cm. The minimum length of PQ to just glow the LED is …………. cm.",
    img(28, 10, (525, 1155, 740, 1380), "a 20 V source across a resistive wire PR; an LED from P in series with a zener diode connected to a sliding contact Q on the wire")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(28, 11, (465, 130, 760, 400), "the same circuit with the LED marked 1.8 and the zener diode marked 3.2"),
    r"PR = 20 cm",
    r"\(V_{PQ} = \frac{1}{4} \times R_{PR}\)",
    r"\(\ell_{min}(PQ) = \frac{1}{4} \times 20 = 5\) cm"))

at(11)

q(29, "Motion in a Plane",
  p(r"A body of mass M thrown horizontally with velocity v from the top of the tower of height H touches the ground at a distance of 100m from the foot of the tower. A body of mass 2M thrown at a velocity \(\frac{v}{2}\) from the top of the tower of height 4H will touch the ground at a distance of ……….m."),
  [],
  {"value": 100, "tolerance": 0},
  p(img(29, 11, (405, 705, 825, 940), "two projectiles launched horizontally: mass M with speed v from a tower of height H landing 100 m away, and mass 2M with speed v/2 from a tower of height 4H landing a distance x away"),
    r"\(100 = v\sqrt{\frac{2H}{g}}\); \(x = \frac{v}{2}\sqrt{\frac{2(4H)}{g}} = v\sqrt{\frac{2H}{g}}\)",
    r"\(\Rightarrow x = 100\)"))

q(30, "System of Particles and Rotational Motion",
  p(r"A circular table is rotating with an angular velocity of \(\omega\) rad/s about its axis (see figure). There is a smooth groove along a radial direction on the table. A steel ball is gently placed at a distance of 1m on the groove. All the surface are smooth. If the radius of the table is 3 m, the radial velocity of the ball w.r.t. the table at the time ball leaves the table is \(x\sqrt{2}\,\omega\) m/s, where the value of x is………..",
    img(30, 11, (505, 1170, 765, 1375), "a circular table rotating with angular velocity omega about its central axis, with a radial groove in which a ball sits 1 m from the axis; the table radius is 3 m")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(a_c = \omega^2 x\)",
    r"\(\frac{vdv}{dx} = \omega^2 x\)",
    r"\(\int_0^v v\,dv = \int_1^3 \omega^2 x\,dx\)",
    r"\(\frac{v^2}{2} = \omega^2\left[\frac{x^2}{2}\right]\)",
    r"\(\frac{v^2}{2} = \frac{\omega^2}{2}[3^2 - 1^2]\)",
    r"\(v = 2\sqrt{2}\,\omega\)",
    r"\(x = 2\)"))

paper.save()
