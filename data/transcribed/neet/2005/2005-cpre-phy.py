"""AIPMT (CBSE PMT) 2005 Preliminary, Physics (Q1 - Q50 as printed), from the easybiologyclass solved paper (answer key on its page 36)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2005-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

def K(printed, right, why):
    return f"Answer: the printed key gives ({printed}), ({right}) is correct because {why}."

at(2)

q(1, "Moving Charges and Magnetism",
  p(r"A coil in the shape of an equilateral triangle of side \(l\) is suspended between the pole pieces of a permanent magnet such that \(\vec{B}\) is in plane of the coil. If due to a current \(i\) in the triangle a torque \(\tau\) acts on it, the side \(l\) of the triangle is :"),
  opts(r"\(\frac{2}{\sqrt{3}}\left(\frac{\tau}{Bi}\right)^{1/2}\)",
       r"\(\frac{2}{\sqrt{3}}\left(\frac{\tau}{Bi}\right)\)",
       r"\(2\left(\frac{\tau}{\sqrt{3}\,Bi}\right)^{1/2}\)",
       r"\(\frac{1}{\sqrt{3}}\left(\frac{\tau}{Bi}\right)\)"),
  ["C"], None,
  note=K(1, 3, r"\(\tau = iBA = iB\frac{\sqrt{3}}{4}l^2\), so \(l = 2\left(\frac{\tau}{\sqrt{3}Bi}\right)^{1/2}\)"))

q(2, "Current Electricity",
  p(r"Two batteries, one of emf 18 V and internal resistance 2 \(\Omega\) and the other of emf 12 V and internal resistance 1 \(\Omega\), are connected as shown. The voltmeter V will record a reading of :",
    img(2, 2, (490, 695, 740, 885), "a voltmeter across two parallel branches: an 18 V battery with 2 ohm internal resistance and a 12 V battery with 1 ohm internal resistance, positive plates on the same side")),
  opts("7 V", "21 V", "14 V", "28 V"),
  ["C"], None,
  note=K(4, 3, r"the batteries are in parallel with like terminals joined, \(i = \frac{18-12}{2+1} = 2\) A and \(V = 18 - 2 \times 2 = 14\) V"))

q(3, "Waves",
  p("A point source emits sound equally in all directions in a non-absorbing medium. Two points P and Q are at distance of 2 m and 3 m respectively from the source. The ratio of the intensities of the waves at P and Q is :"),
  opts("9 : 4", "2 : 9", "9 : 2", "4 : 9"),
  ["A"], None,
  note=K(2, 1, r"\(I \propto 1/r^2\), so \(I_P : I_Q = 3^2 : 2^2 = 9 : 4\)"))

q(4, "Laws of Motion",
  p(r"A bomb of mass 30 kg at rest explodes into two pieces of masses 18 kg and 12 kg. The velocity of 18 kg mass is 6 ms<sup>-1</sup>. The kinetic energy of the other mass is :"),
  opts("243 J", "486 J", "564 J", "388 J"),
  ["B"], None,
  note=K(3, 2, r"momentum conservation gives \(12v = 18 \times 6\), \(v = 9\) m/s and \(K = \frac{1}{2}(12)(81) = 486\) J"))

at(3)

q(5, "System of Particles and Rotational Motion",
  p(r"A drum of radius R and mass M, rolls down without slipping along an inclined plane of angle \(\theta\). The frictional force :"),
  opts("converts translational energy to rotational energy",
       "dissipates energy as heat",
       "decreases the rotational motion",
       "decreases the rotational and translational motion"),
  ["A"], None,
  note=K(3, 1, "in rolling without slipping, static friction does no work and dissipates no heat; its torque increases the rotation while reducing the translational acceleration, so it converts translational energy into rotational energy"))

q(6, "Gravitation",
  p(r"Imagine a new planet having the same density as that of earth but it is 3 times bigger than the earth in size. If the acceleration due to gravity on the surface of earth is g and that on the surface of the new planet is g', then :"),
  opts("g' = 3g", "g' = g/9", "g' = 9g", "g' = g/3"),
  ["A"], None)

q(7, "Electrostatic Potential and Capacitance",
  p(r"A network of four capacitors of capacity equal to \(C_1 = C\), \(C_2 = 2C\), \(C_3 = 3C\) and \(C_4 = 4C\) are connected to a battery as shown in the figure. The ratio of the charges on \(C_2\) and \(C_4\) is :",
    img(7, 3, (525, 695, 700, 895), "capacitors C2 at the top, C3 on the left and C1 on the right in series, with C4 across the battery V at the bottom")),
  opts("22/3", "3/22", "7/22", "22/7"),
  ["B"], None,
  note=K(4, 2, r"C4 is directly across the battery, \(Q_4 = 4CV\); C1, C2, C3 are in series with \(C_{eq} = \frac{6C}{11}\), so \(Q_2 = \frac{6CV}{11}\) and \(Q_2/Q_4 = \frac{3}{22}\)"))

q(8, "Thermal Properties of Matter",
  p(r"Which of the following circular rods, (given radius r and length l) each made of the same material and whose ends are maintained at the same temperature will conduct most heat ?"),
  opts(r"\(r = 2r_0;\ l = 2l_0\)", r"\(r = 2r_0;\ l = l_0\)", r"\(r = r_0;\ l = l_0\)", r"\(r = r_0;\ l = 2l_0\)"),
  ["B"], None)

q(9, "Nuclei",
  p(r"In the reaction \({}^{2}_{1}\mathrm{H} + {}^{3}_{1}\mathrm{H} \to {}^{4}_{2}\mathrm{He} + {}^{1}_{0}\mathrm{n}\), if the binding energies of \({}^{2}_{1}\mathrm{H}\), \({}^{3}_{1}\mathrm{H}\) and \({}^{4}_{2}\mathrm{He}\) are respectively a, b and c (in MeV), then the energy (in MeV) released in this reaction is :"),
  opts("c + a - b", "c - a - b", "a + b + c", "a + b - c"),
  ["B"], None,
  note=K(3, 2, "energy released = binding energy of products minus that of reactants = c - (a + b); the neutron has no binding energy"))

at(4)

q(10, "Moving Charges and Magnetism",
  p(r"A very long straight wire carries a current I. At the instant when a charge +Q at point P has velocity \(\vec{v}\), as shown, the force on the charge is :",
    img(10, 4, (440, 235, 790, 490), "a long vertical wire carrying current I upward, with charge Q at point P to its right moving along +x, and x and y axes at the right")),
  opts("opposite to ox", "along ox", "opposite to oy", "along oy"),
  ["D"], None,
  note=K(2, 4, r"the field of the upward current at P points into the page, and \(\vec{F} = Q\vec{v} \times \vec{B}\) with \(\vec{v}\) along +x gives a force along +y (the force is always perpendicular to \(\vec{v}\), so it cannot be along ox)"))

q(11, "Atoms",
  p(r"Energy levels A, B and C of a certain atom correspond to increasing values of energy i.e., \(E_A \lt E_B \lt E_C\). If \(\lambda_1\), \(\lambda_2\) and \(\lambda_3\) are wavelengths of radiations corresponding to transitions C to B, B to A and C to A respectively, which of the following relations is correct ?"),
  opts(r"\(\lambda_3 = \lambda_1 + \lambda_2\)",
       r"\(\lambda_3 = \frac{\lambda_1\lambda_2}{\lambda_1 + \lambda_2}\)",
       r"\(\lambda_1 + \lambda_2 + \lambda_3 = 0\)",
       r"\(\lambda_3^2 = \lambda_1^2 + \lambda_2^2\)"),
  ["B"], None,
  note=K(1, 2, r"\(E_C - E_A = (E_C - E_B) + (E_B - E_A)\) gives \(\frac{1}{\lambda_3} = \frac{1}{\lambda_1} + \frac{1}{\lambda_2}\)"))

q(12, "Dual Nature of Radiation and Matter",
  p(r"The work functions for metals A, B and C are respectively 1.92 eV, 2.0 eV and 5 eV. According to Einstein's equation, the metals which will emit photoelectrons for a radiation of wavelength 4100 \(\mathrm{\AA}\) is/are :"),
  opts("none", "A only", "A and B only", "all the three metals"),
  ["C"], None,
  note=K(2, 3, r"photon energy = 12400/4100 = 3.02 eV, which exceeds the work functions of A (1.92 eV) and B (2.0 eV) but not C (5 eV)"))

q(13, "Nuclei",
  p("The nuclei of which one of the following pairs of nuclei are isotones ?"),
  opts(r"\({}_{34}\mathrm{Se}^{74}\), \({}_{31}\mathrm{Ga}^{71}\)",
       r"\({}_{42}\mathrm{Mo}^{92}\), \({}_{40}\mathrm{Zr}^{92}\)",
       r"\({}_{38}\mathrm{Sr}^{84}\), \({}_{38}\mathrm{Sr}^{86}\)",
       r"\({}_{20}\mathrm{Ca}^{40}\), \({}_{16}\mathrm{S}^{32}\)"),
  ["A"], None,
  note=K(3, 1, "isotones have equal neutron number: Se-74 has 74 - 34 = 40 and Ga-71 has 71 - 31 = 40 neutrons; the pair in (3) are isotopes"))

q(14, "Electrostatic Potential and Capacitance",
  p(r"As per this diagram a point charge +q is placed at the origin O. Work done in taking another point charge -Q from the point A [co-ordinates (0, a)] to another point B [co-ordinates (a, 0)] along the straight path AB is :",
    img(14, 5, (490, 105, 740, 290), "x and y axes with origin O, point A on the y axis and point B on the x axis joined by a straight line")),
  opts("zero",
       r"\(\left(\frac{-qQ}{4\pi\varepsilon_0}\right)\left(\frac{1}{a^2}\right)\sqrt{2}a\)",
       r"\(\left(\frac{qQ}{4\pi\varepsilon_0}\right)\left(\frac{1}{a^2}\right)\frac{a}{\sqrt{2}}\)",
       r"\(\left(\frac{qQ}{4\pi\varepsilon_0}\right)\left(\frac{1}{a^2}\right)\sqrt{2}a\)"),
  ["A"], None)

at(5)

q(15, "Electromagnetic Induction",
  p(r"As a result of change in the magnetic flux linked to the closed loop shown in the figure, an emf V volt is induced in the loop. The work done (joules) in taking a charge Q coulomb once along the loop is :",
    img(15, 5, (530, 560, 700, 705), "a closed loop of irregular shape")),
  opts("QV", "zero", "2QV", "QV/2"),
  ["A"], None,
  note=K(3, 1, r"work done = charge \(\times\) emf = QV"))

q(16, "Current Electricity",
  p(r"For the network shown in the figure, the value of the current i is :",
    img(16, 5, (440, 795, 780, 1030), "a network with 4 ohm, 2 ohm, 4 ohm, 3 ohm and 6 ohm resistors connected to a battery V carrying current i")),
  opts("9V/7", "5V/18", "9V/7", "18V/5"),
  ["B"], None,
  note=K(3, 2, r"the bridge (4 : 2 = 6 : 3) is balanced, so the middle 4 ohm carries no current; the two paths of 6 ohm and 9 ohm in parallel give \(18/5\ \Omega\) and \(i = 5V/18\). Options (1) and (3) are printed identically in the source"))

q(17, "Oscillations",
  p("The circular motion of a particle with constant speed is :"),
  opts("simple harmonic but not periodic", "periodic and simple harmonic", "neither periodic nor simple harmonic", "periodic but not simple harmonic"),
  ["D"], None,
  note=K(1, 4, "uniform circular motion repeats after one period but the displacement is not a sinusoidal function of time along a line, so it is periodic but not simple harmonic"))

q(18, "Oscillations",
  p("A particle executing simple harmonic motion of amplitude 5 cm has maximum speed of 31.4 cm/s. The frequency of its oscillation is :"),
  opts("2 Hz", "1.5 Hz", "0.5 Hz", "1 Hz"),
  ["D"], None,
  note=K(1, 4, r"\(v_{max} = A\omega\) gives \(\omega = 31.4/5 = 6.28\) rad/s, so \(f = \omega/2\pi = 1\) Hz"))

at(6)

q(19, "Units and Measurement",
  p("The ratio of the dimensions of Planck's constant and that of the moment of inertia is the dimension of :"),
  opts("frequency", "velocity", "angular momentum", "time"),
  ["A"], None,
  note=K(2, 1, r"\([h] = ML^2T^{-1}\) and \([I] = ML^2\), so the ratio is \(T^{-1}\), the dimension of frequency"))

q(20, "Thermodynamics",
  p("Which of the following processes is reversible ?"),
  opts("Transfer of heat by radiation", "Electrical heating of a nichrome wire", "Transfer of heat by conduction", "Isothermal compression"),
  ["D"], None,
  note=K(3, 4, "heat conduction, radiation and Joule heating are irreversible, whereas a slow isothermal compression can be reversible"))

q(21, "Current Electricity",
  p(r"The temperature of inversion of a thermocouple is 620\(^\circ\)C and the neutral temperature is 300\(^\circ\)C. what is the temperature of cold junction ?"),
  opts(r"20\(^\circ\)C", r"120\(^\circ\)C", r"-20\(^\circ\)C", r"-120\(^\circ\)C"),
  ["C"], None,
  note=K(4, 3, r"\(\theta_n = \frac{\theta_i + \theta_c}{2}\) gives \(300 = \frac{620 + \theta_c}{2}\), \(\theta_c = -20^\circ\)C") + " Syllabus: Thermoelectric effects (not in the NEET 2026 syllabus).")

q(22, "Dual Nature of Radiation and Matter",
  p(r"A photosensitive metallic surface has work function, \(h\nu_0\). If photons of energy \(2h\nu_0\) fall on this surface, the electrons come out with a maximum velocity of \(4 \times 10^6\) m/s. When the photon energy is increased to \(5h\nu_0\), then maximum velocity of photoelectrons will be :"),
  opts(r"\(16 \times 10^6\) m/s", r"\(8 \times 10^7\) m/s", r"\(4 \times 10^5\) m/s", r"\(8 \times 10^6\) m/s"),
  ["D"], None,
  note=K(2, 4, r"\(K_{max} = h\nu_0\) for \(2h\nu_0\) and \(4h\nu_0\) for \(5h\nu_0\); \(v \propto \sqrt{K}\), so \(v = 2 \times 4 \times 10^6 = 8 \times 10^6\) m/s"))

q(23, "Nuclei",
  p("Fission of nuclei is possible because the binding energy per nucleon in them :"),
  opts("increases with mass number at high mass numbers", "decreases with mass number at high mass numbers",
       "increases with mass number at low mass numbers", "decreases with mass number at low mass numbers"),
  ["B"], None,
  note=K(1, 2, "beyond the peak near A = 56 the binding energy per nucleon falls with mass number, so splitting a heavy nucleus releases energy"))

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Application of a forward bias to a p-n junction :"),
  opts("increases the number of donors on the n-side", "increases the electric field in the depletion zone",
       "increases the potential difference across the depletion zone", "widens the depletion zone"),
  ["C"], None,
  status="NEEDS_REVIEW",
  note="Printed key gives (3), kept. As printed, all four options are physically false (forward bias narrows the depletion zone and lowers the barrier potential difference and field); the source option (3) is probably a misprint of 'decreases the potential difference across the depletion zone'. Cannot decide from the source.")

at(7)

q(25, "Motion in a Straight Line",
  p(r"The displacement x of a particle varies with time t as \(x = ae^{-\alpha t} + be^{\beta t}\), where a, b, \(\alpha\) and \(\beta\) are positive constants. The velocity of the particle will :"),
  opts("go on decreasing with time", r"be independent of \(\alpha\) and \(\beta\)", r"drop to zero when \(\alpha = \beta\)", "go on increasing with time"),
  ["D"], None,
  note=K(2, 4, r"\(v = -a\alpha e^{-\alpha t} + b\beta e^{\beta t}\) depends on \(\alpha\) and \(\beta\), and \(\frac{dv}{dt} = a\alpha^2 e^{-\alpha t} + b\beta^2 e^{\beta t} > 0\), so the velocity keeps increasing"))

q(26, "Electrostatic Potential and Capacitance",
  p(r"Two charges \(q_1\) and \(q_2\) are placed 30 cm apart, as shown in the figure. A third charge \(q_3\) is moved along the arc of a circle of radius 40 cm from C to D. The change in the potential energy of the system is \(\frac{q_3}{4\pi\varepsilon_0}k\), where k is :",
    img(26, 7, (450, 500, 780, 775), "q1 at A with q3 at C, 40 cm above A, q2 at B, 30 cm to the right of A, and D on the x axis beyond B; q3 moves along a dotted arc from C to D")),
  opts(r"\(8q_2\)", r"\(8q_1\)", r"\(4q_2\)", r"\(4q_1\)"),
  ["A"], None,
  note=K(4, 1, r"the distance from \(q_1\) is 40 cm at both C and D, so only \(q_2\) matters: \(k = q_2\left(\frac{1}{0.1} - \frac{1}{0.5}\right) = 8q_2\)"))

q(27, "Nuclei",
  p("In any fission process the ratio (mass of fission products/mass of parent nucleus) is :"),
  opts("less than 1", "greater than 1", "equal to 1", "depends on the mass of parent nucleus"),
  ["A"], None)

q(28, "Thermodynamics",
  p(r"An ideal gas heat engine operates in Carnot cycle between 227\(^\circ\)C and 127\(^\circ\)C. It absorbs \(6 \times 10^4\) cal of heat at higher temperature. Amount of heat converted to work is :"),
  opts(r"\(2.4 \times 10^4\) cal", r"\(3.6 \times 10^4\) cal", r"\(1.2 \times 10^4\) cal", r"\(6.4 \times 10^4\) cal"),
  ["C"], None)

q(29, "Motion in a Plane",
  p(r"If a vector \(2\hat{i} + 3\hat{j} + 8\hat{k}\) is perpendicular to the vector \(4\hat{j} - 4\hat{i} + \alpha\hat{k}\), then the value of \(\alpha\) is :"),
  opts("-2", "1/2", "-1/2", "2"),
  ["C"], None,
  note=K(2, 3, r"the dot product \(-8 + 12 + 8\alpha = 0\) gives \(\alpha = -\frac{1}{2}\)"))

at(8)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Zener diode is used for :"),
  opts("producing oscillations in an oscillator", "amplification", "stabilisation", "rectification"),
  ["C"], None)

q(31, "Work, Energy and Power",
  p(r"A force F acting on an object varies with distance x as shown here. The force is in N and x is in m. The work done by the force in moving the object from x = 0 to x = 6 m is :",
    img(31, 8, (410, 475, 820, 725), "graph of F in newtons against x in metres: F is constant at 3 N from x = 0 to 3 m, then falls linearly to zero at x = 6 m")),
  opts("10.5 J", "13.5 J", "8.5 J", "6.5 J"),
  ["B"], None,
  note=K(4, 2, r"work = area under the graph = \(3 \times 3 + \frac{1}{2} \times 3 \times 3 = 13.5\) J"))

q(32, "Motion in a Plane",
  p(r"A stone tied to the end of a string of 1 m long is whirled in a horizontal circle with a constant speed. If the stone makes 22 revolutions in 44 s, what is the magnitude and direction of acceleration of the stone ?"),
  opts(r"\(\frac{\pi^2}{4}\) ms<sup>-2</sup> and direction along the radius towards the centre",
       r"\(2\pi^2\) ms<sup>-2</sup> and direction along the radius away from centre",
       r"\(\pi^2\) ms<sup>-2</sup> and direction along the radius towards the centre",
       r"\(4\pi^2\) ms<sup>-2</sup> and direction along the tangent to the circle"),
  ["C"], None,
  note=K(4, 3, r"\(\omega = 2\pi \times 0.5 = \pi\) rad/s and \(a = \omega^2 r = \pi^2\) m/s\(^2\) directed towards the centre"))

q(33, "Magnetism and Matter",
  p(r"If the magnetic dipole moment of an atom of diamagnetic material, paramagnetic material and ferromagnetic material are denoted by \(\mu_d\), \(\mu_p\) and \(\mu_f\) respectively, then :"),
  opts(r"\(\mu_d \neq 0\) and \(\mu_f \neq 0\)", r"\(\mu_p = 0\) and \(\mu_f \neq 0\)", r"\(\mu_d = 0\) and \(\mu_p \neq 0\)", r"\(\mu_d \neq 0\) and \(\mu_p = 0\)"),
  ["C"], None,
  note=K(1, 3, "atoms of a diamagnetic material have no net dipole moment, while atoms of paramagnetic and ferromagnetic materials have a permanent one"))

q(34, "Alternating Current",
  p(r"In a circuit, L, C and R are connected in series with an alternating voltage source of frequency f. The current leads the voltage by \(45^\circ\). The value of C is :"),
  opts(r"\(\frac{1}{2\pi f(2\pi fL + R)}\)", r"\(\frac{1}{\pi f(2\pi fL + R)}\)", r"\(\frac{1}{2\pi f(2\pi fL - R)}\)", r"\(\frac{1}{\pi f(2\pi fL - R)}\)"),
  ["A"], None,
  note=K(2, 1, r"\(\tan 45^\circ = \frac{1/\omega C - \omega L}{R} = 1\) gives \(C = \frac{1}{\omega(R + \omega L)} = \frac{1}{2\pi f(2\pi fL + R)}\)"))

at(9)

q(35, "Wave Optics",
  p(r"The angular resolution of a 10 cm diameter telescope at a wavelength of 5000 \(\mathrm{\AA}\) is of the order of :"),
  opts(r"\(10^6\) rad", r"\(10^{-4}\) rad", r"\(10^4\) rad", r"\(10^{-6}\) rad"),
  ["D"], None)

q(36, "Waves",
  p(r"Two vibrating tuning forks produce progressive waves given by \(y_1 = 4\sin 500\pi t\) and \(y_2 = 2\sin 506\pi t\). Number of beats produced per minute is :"),
  opts("360", "180", "120", "30"),
  ["B"], None,
  note=K(4, 2, r"\(f_1 = 250\) Hz and \(f_2 = 253\) Hz, so the beat frequency is 3 Hz = 180 beats per minute"))

q(37, "Current Electricity",
  p(r"When a wire of uniform cross-section a, length l and resistance R is bent into a complete circle, resistance between two of diametrically opposite points will be :"),
  opts("R/4", "2R", "4R", "R/2"),
  ["A"], None,
  note=K(2, 1, "the two semicircular halves of resistance R/2 each are in parallel, giving R/4"))

q(38, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Carbon, silicon and germanium atoms have four valence electrons each. Their valence and conduction bands are separated by energy band gaps represented by \\((E_g)_C\\), \\((E_g)_{Si}\\) and \\((E_g)_{Ge}\\) respectively. Which one of the following relationships is true in their case ?"),
  opts(r"\((E_g)_C > (E_g)_{Si}\)", r"\((E_g)_C = (E_g)_{Si}\)", r"\((E_g)_C \lt (E_g)_{Ge}\)", r"\((E_g)_C \lt (E_g)_{Si}\)"),
  ["A"], None,
  note=K(4, 1, "the band gaps are about 5.4 eV for carbon (diamond), 1.1 eV for silicon and 0.7 eV for germanium, so (Eg)C > (Eg)Si"))

q(39, "Electromagnetic Waves",
  p(r"If \(\lambda_v\), \(\lambda_x\) and \(\lambda_m\) represent the wavelengths of visible light, X-rays and microwaves respectively, then :"),
  opts(r"\(\lambda_m > \lambda_x > \lambda_v\)", r"\(\lambda_v > \lambda_m > \lambda_x\)", r"\(\lambda_m > \lambda_v > \lambda_x\)", r"\(\lambda_v > \lambda_x > \lambda_m\)"),
  ["C"], None,
  note=K(1, 3, "microwaves have the longest wavelength, then visible light, then X-rays"))

q(40, "Motion in a Plane",
  p(r"Two boys are standing at the ends A and B of a ground, where AB = a. The boy at B starts running in a direction perpendicular to AB with velocity \(v_1\). The boy at A starts running simultaneously with velocity v and catches the other boy in a time t, where t is :"),
  opts(r"\(\frac{a}{\sqrt{v^2 + v_1^2}}\)", r"\(\frac{a}{\sqrt{v^2 - v_1^2}}\)", r"\(\frac{a}{v - v_1}\)", r"\(\frac{a}{v + v_1}\)"),
  ["B"], None)

at(10)

q(41, "Current Electricity",
  p(r"A 5-A fuse wire can withstand a maximum power of 1 W in circuit. The resistance of the fuse wire is :"),
  opts(r"0.02 \(\Omega\)", r"0.2 \(\Omega\)", r"0.4 \(\Omega\)", r"0.04 \(\Omega\)"),
  ["D"], None,
  note=K(1, 4, r"\(P = i^2R\) gives \(R = 1/25 = 0.04\ \Omega\)"))

q(42, "System of Particles and Rotational Motion",
  p("Two bodies have their moments of inertia I and 2I respectively about their axis of rotation. If their kinetic energies of rotation are equal, their angular momenta will be in the ratio :"),
  opts("1 : 4", r"\(\sqrt{2} : 1\)", "4 : 1", r"\(1 : \sqrt{2}\)"),
  ["D"], None)

q(43, "Moving Charges and Magnetism",
  p("An electron moves in a circular orbit with a uniform speed v. It produces a magnetic field B at the centre of the circle. The radius of the circle is proportional to :"),
  opts(r"\(\frac{B}{v}\)", r"\(\frac{v}{B}\)", r"\(\sqrt{\frac{v}{B}}\)", r"\(\sqrt{\frac{B}{v}}\)"),
  ["C"], None,
  note=K(4, 3, r"\(B = \frac{\mu_0 i}{2r}\) with \(i = \frac{ev}{2\pi r}\) gives \(B = \frac{\mu_0 ev}{4\pi r^2}\), so \(r \propto \sqrt{v/B}\)"))

q(44, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Choose the only false statement from the following :"),
  opts("Substances with energy gap of the order of 10 eV are insulators",
       "The conductivity of a semiconductor increases with increases in temperature",
       "In conductors the valence and conduction bands may overlap",
       "The resistivity of a semiconductor increases with increase in temperature"),
  ["D"], None)

q(45, "Motion in a Plane",
  p(r"If the angle between the vectors \(\vec{A}\) and \(\vec{B}\) is \(\theta\), the value of the product \((\vec{B} \times \vec{A}) \cdot \vec{A}\) is equal to :"),
  opts(r"\(BA^2\cos\theta\)", r"\(BA^2\sin^2\theta\)", r"\(BA^2\sin\theta\cos\theta\)", "zero"),
  ["D"], None,
  note=K(2, 4, r"\(\vec{B} \times \vec{A}\) is perpendicular to \(\vec{A}\), so its dot product with \(\vec{A}\) is zero") + r" Source option 1 is printed as BA<sup>2</sup> cos 2 theta (an exponent mislaid); read as cos theta, which does not affect the answer.")

q(46, "System of Particles and Rotational Motion",
  p("The moment of inertia of a uniform circular disc of radius R and mass M about an axis passing from the edge of the disc and normal to the disc is :"),
  opts(r"\(\frac{5}{2}MR^2\)", r"\(MR^2\)", r"\(\frac{7}{2}MR^2\)", r"\(\frac{3}{2}MR^2\)"),
  ["D"], None,
  note=K(3, 4, r"parallel axis theorem: \(\frac{1}{2}MR^2 + MR^2 = \frac{3}{2}MR^2\)"))

at(11)

q(47, "Mechanical Properties of Solids",
  p(r"Copper has face-centered cubic (fcc) lattice with interatomic spacing equal to 2.54 \(\mathrm{\AA}\). The value of lattice constant for this lattice is :"),
  opts(r"2.29 \(\mathrm{\AA}\)", r"3.29 \(\mathrm{\AA}\)", r"2.59 \(\mathrm{\AA}\)", r"3.59 \(\mathrm{\AA}\)"),
  ["D"], None,
  note=K(1, 4, r"in fcc the nearest-neighbour distance is \(a/\sqrt{2}\), so \(a = 2.54 \times \sqrt{2} = 3.59\ \mathrm{\AA}\)") + " Syllabus: Crystal structure / Solid State (not in the NEET 2026 syllabus).")

q(48, "Atoms",
  p("The total energy of an electron in the first excited state of hydrogen is about -3.4 eV. Its kinetic energy in this state is :"),
  opts("-3.4 eV", "-1.7 eV", "1.7 eV", "3.4 eV"),
  ["D"], None,
  note=K(1, 4, "kinetic energy = -(total energy) = +3.4 eV; kinetic energy cannot be negative"))

q(49, "Gravitation",
  p("For a satellite moving in an orbit around the earth, the ratio of kinetic energy to potential energy is :"),
  opts("4", "1/2", r"\(1/\sqrt{2}\)", "1/4"),
  ["B"], None,
  note=K(1, 2, r"\(K = \frac{GMm}{2r}\) and \(U = -\frac{GMm}{r}\), so the magnitude of the ratio is 1/2 (the sign is not shown in the options)"))

q(50, "Motion in a Straight Line",
  p(r"A ball is thrown vertically upward. It has a speed of 10 m/s when it has reached one half of its maximum height. How high does the ball rise ? (Taking g = 10 m/s<sup>2</sup>)"),
  opts("6 m", "10 m", "14 m", "18 m"),
  ["B"], None,
  note=K(4, 2, r"\(u^2 = 2gH\) and \(u^2 = 10^2 + 2g\frac{H}{2}\) give \(gH = 100\), \(H = 10\) m"))

paper.save()
