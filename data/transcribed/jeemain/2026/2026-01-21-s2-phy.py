"""21 Jan 2026 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 16-25)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(26, "Electrostatic Potential and Capacitance",
  p(r"Consider two identical metallic spheres of radius R each having charge Q and mass m. Their centers have an initial separation of 4R. Both the spheres are given an initial speed of u towards each other. The minimum value of u, so that they can just touch each other is :",
    r"(Take \(k = \frac{1}{4\pi\varepsilon_0}\) and assume \(kQ^2 > Gm^2\) where G is the Gravitational constant)"),
  opts(r"\(\sqrt{\frac{kQ^2}{4mR}\left(1 - \frac{Gm^2}{kQ^2}\right)}\)", r"\(\sqrt{\frac{kQ^2}{4mR}\left(1 + \frac{Gm^2}{kQ^2}\right)}\)",
       r"\(\sqrt{\frac{kQ^2}{2mR}\left(1 - \frac{Gm^2}{kQ^2}\right)}\)", r"\(\sqrt{\frac{kQ^2}{2mR}\left(1 - \frac{Gm^2}{2kQ^2}\right)}\)"),
  ["A"],
  p("Using energy conservation",
    r"\((2)\left(\frac{1}{2}mu^2\right) - \frac{Gm^2}{4R} + \frac{kQ^2}{4R} = -\frac{Gm^2}{2R} + \frac{kQ^2}{2R}\)",
    r"\(u = \sqrt{\frac{1}{4mR}\left(kQ^2 - Gm^2\right)}\)"))

q(27, "Current Electricity",
  p(r"The charge stored by the capacitor C in the given circuit in the steady state is ______ \(\mu\)C.",
    img(27, 16, (550, 903, 672, 1077), "2.5 V cell with 1 ohm, in parallel with branches: C = 5 uF with 2 ohm, a reversed diode with 3 ohm, a forward diode with 4 ohm")),
  opts("12.5", "10", "7.5", "5"),
  ["B"],
  p(img(27, 16, (225, 1168, 350, 1312), "steady-state circuit: 2.5 V, 1 ohm and the 4 ohm diode branch, with V_C across the capacitor branch"),
    "in steady state",
    r"\(i = 2.5/5 = 0.5\) A",
    r"\(V_C = 4 \times 0.5 = 2\) V",
    r"charge \(Q = CV_C = 5 \times 2 = 10\ \mu\text{C}\)"))

at(17)

q(28, "Current Electricity",
  p("The total length of potentiometer wire AB is 50 cm in the arrangement as shown in figure. If P is the point where the galvanometer shows zero reading then the length AP is ______ cm.",
    img(28, 17, (525, 358, 700, 524), "6 ohm and 4 ohm in series across A and B, galvanometer from their junction to P on wire AB, cell V across AB")),
  opts("15", "30", "25", "20"),
  ["B"],
  p(r"\(\frac{6}{R_{AP}} = \frac{4}{R_{PB}}\);",
    r"\(\ell_{AP} + \ell_{PB} = 50\) ......(i)",
    r"\(\frac{R_{AP}}{R_{PB}} = \frac{\ell_{AP}}{\ell_{PB}} = \frac{3}{2}\)",
    r"\(\ell_{AP} = \frac{3}{5} \times 50 = 30\) cm"),
  note="Corrected source typo in the working: '50#(i)' is '50 ......(i)'.")

q(29, "Alternating Current",
  p(r"A capacitor C is first charged fully with potential difference of \(V_0\) and disconnected from the battery. The charged capacitor is connected across an inductor having inductance L. In t s 25% of the initial energy in the capacitor is transferred to the inductor. The value of t is ______ s."),
  opts(r"\(\frac{\pi\sqrt{LC}}{3}\)", r"\(\frac{\pi\sqrt{LC}}{6}\)", r"\(\frac{\pi\sqrt{LC}}{2}\)", r"\(\pi\sqrt{\frac{LC}{2}}\)"),
  ["B"],
  p(r"\(U_{C_f} = 75\%\,U_{C_i}\)",
    r"\(Q_F^2 = \frac{3}{4}Q_I^2\)",
    r"\(Q_i\cos\omega t = \frac{\sqrt{3}}{2}Q_i \Rightarrow t = \frac{T}{12}\)",
    r"\(t = \frac{\pi}{6}\sqrt{LC}\)"))

q(30, "Kinetic Theory",
  p(r"The r.m.s speed of oxygen molecules at \(47^\circ\)C is equal to that of the hydrogen molecules kept at ______ \(^\circ\)C. (Mass of oxygen molecule/mass of hydrogen molecule = 32/2)"),
  opts("&ndash;235", "&ndash;100", "&ndash;253", "&ndash;20"),
  ["C"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(V_{rms\,O_2} = V_{rms\,H_2}\)",
    r"\(T_{O_2} = 273 + 47 = 320\) K",
    r"\(\sqrt{\frac{3RT_{O_2}}{M_{O_2}}} = \sqrt{\frac{3RT_{H_2}}{M_{H_2}}}\)",
    r"\(\frac{T_{O_2}}{M_{O_2}} = \frac{T_{H_2}}{M_{H_2}} \Rightarrow \frac{320}{32} = \frac{T_{H_2}}{2}\)",
    r"\(T_{H_2} = 20\) K \(= -253^\circ\)C"))

at(18)

q(31, "System of Particles and Rotational Motion",
  p(r"Two cars A and B each of mass \(10^3\) kg are moving on parallel tracks separated by a distance of 10 m, in same direction with speeds 72 km/h and 36 km/h. The magnitude of angular momentum of car A with respect to car B is ______ J.s."),
  opts(r"\(3.6 \times 10^{5}\)", r"\(10^{5}\)", r"\(3 \times 10^{5}\)", r"\(2 \times 10^{5}\)"),
  ["B"],
  p(r"\(L = m V_{rel} r_\perp = 1000 \times \left(36 \times \frac{5}{18}\right) \times 10 = 10^{5}\ \text{kg m}^2/\text{s}\)"))

q(32, "System of Particles and Rotational Motion",
  p("The pulley shown in figure is made using a thin rim and two rods of length equal to diameter of the rim. The rim and each rod have a mass of M. Two blocks of mass of M and m are attached to two ends of a light string passing over the pulley, which is hinged to rotate freely in vertical plane about its centre. The magnitudes of the acceleration experienced by the blocks is ______ (assume no slipping of string on pulley.)",
    img(32, 18, (565, 913, 657, 1062), "pulley made of a rim and two crossed rods, blocks m and M hanging on either side")),
  opts(r"\(\frac{(M - m)g}{\left[\left(\frac{13}{6}\right)M + m\right]}\)", r"\(\frac{(M - m)g}{M + m}\)",
       r"\(\frac{(M - m)g}{\left[\left(\frac{8}{3}\right)M + m\right]}\)", r"\(\frac{(M - m)g}{2M + m}\)"),
  ["C"],
  p(img(32, 18, (188, 1203, 302, 1394), "forces on the blocks: T1 and mg on m moving up, T2 and Mg on M moving down"),
    r"\(Mg - T_2 = Ma\) ....(1)",
    r"\(T_1 - mg = ma\) ....(2)",
    r"\((T_2 - T_1)r = I\frac{a}{r}\) ....(3)",
    "(1) + (2) + (3)",
    r"\((M - m)g = \left(M + m + \frac{I}{r^2}\right)a\)",
    r"Here \(I = Mr^2 + \frac{M \times (2r)^2}{12} \times 2 = \left(1 + \frac{2}{3}\right)Mr^2 = \frac{5}{3}Mr^2\)",
    r"\((M - m)g = \left[M + m + \frac{5M}{3}\right]a\)",
    r"\(a = \frac{(M - m)g}{\left[M + m + \frac{5M}{3}\right]}\)"))

at(19)

q(33, "Oscillations",
  p(r"The kinetic energy of a simple harmonic oscillator is oscillating with angular frequency of 176 rad/s. The frequency of this simple harmonic oscillator is ______ Hz. [ take \(\pi = \frac{22}{7}\) ]"),
  opts("14", "88", "28", "176"),
  ["A"],
  p(r"\(\omega = 176\) rad/sec",
    r"\(f_k = \frac{\omega}{2\pi} = \frac{176}{2 \times 22} \times 7 = \frac{176}{44} \times 7 = 4 \times 7 = 28\) Hz",
    r"So frequency of oscillator \(= \frac{f_k}{2} = 14\) Hz"))

q(34, "Wave Optics",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> In a Young's double slit experiment, the angular separation of fringes will increase as the screen is moved away from the plane of the slits",
    "<strong>Statement II</strong> : In a Young's double slit experiment, the angular separation of fringes will increase when monochromatic source is replaced by another monochromatic source of higher wavelength",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is false but Statement II is true", "Statement I is true but Statement II is false"),
  ["C"],
  p(r"Angular fringe width \(= \frac{\lambda}{d}\)",
    "It does not depend on the distance of the screen, and increases with the wavelength."),
  note="The source solution stops after 'Angular fringe width = λ/d'; the last line is added to complete it.")

at(20)

q(35, "Current Electricity",
  p("A battery with EMF E and internal resistance r is connected across a resistance R. The power consumption in R will be maximum when :"),
  opts(r"\(R = 2r\)", r"\(R = \frac{r}{2}\)", r"\(R = \sqrt{2}r\)", r"\(R = r\)"),
  ["D"],
  p(r"For maximum power drawn across load Resistance \(R_{Load} = R_{internal}\)", r"\(R = r\)"))

q(36, "Units and Measurement",
  p("Keeping the significant figures in view, the sum of the physical quantities 52.01 m, 153.2 m and 0.123 m is :"),
  opts("205 m", "205.333 m", "205.33 m", "205.3 m"),
  ["D"],
  p(r"\(L = 52.01 + 153.2 + 0.123 = 205.333 = 205.3\)"))

q(37, "Units and Measurement",
  p(r"A spherical body of radius r and density \(\sigma\) falls freely through a viscous liquid having density \(\rho\) and viscosity \(\eta\) and attains a terminal velocity \(v_0\). Estimated maximum error in the quantity \(\eta\) is : (Ignore errors associated with \(\sigma\), \(\rho\) and g, gravitational acceleration)"),
  opts(r"\(2\frac{\Delta r}{r} - \frac{\Delta v_0}{v_0}\)", r"\(\frac{2\Delta r}{r} + \frac{\Delta v_0}{v_0}\)",
       r"\(2\left[\frac{\Delta r}{r} + \frac{\Delta v_0}{v_0}\right]\)", r"\(2\left[\frac{\Delta r}{r} - \frac{\Delta v_0}{v_0}\right]\)"),
  ["B"],
  p(r"\(v_0 = \frac{2}{9}\frac{r^2g}{\eta}(\rho_B - \rho_L)\)",
    r"\(\eta = \frac{2}{9}\frac{r^2g}{v_0}(\rho_B - \rho_L)\)",
    r"\(\frac{\Delta\eta}{\eta} = \frac{2\Delta r}{r} + \frac{\Delta v_0}{v_0}\)"))

q(38, "Mechanical Properties of Fluids",
  p(r"Surface tension of two liquids (having same densities), \(T_1\) and \(T_2\), are measured using capillary rise method utilizing two tubes with inner radii of \(r_1\) and \(r_2\) where \(r_1 > r_2\). The measured liquid heights in these tubes are \(h_1\) and \(h_2\) respectively. [Ignore the weight of the liquid about the lowest point of miniscus]. The heights \(h_1\) and \(h_2\) and surface tensions \(T_1\) and \(T_2\) satisfy the relation :"),
  opts(r"\(h_1 \lt h_2\) and \(T_1 = T_2\)", r"\(h_1 = h_2\) and \(T_1 = T_2\)",
       r"\(h_1 > h_2\) and \(T_1 = T_2\)", r"\(h_1 > h_2\) and \(T_1 \lt T_2\)"),
  ["A"],
  p(r"\(h = \frac{2T}{\rho g r}\)", r"\(h \propto \frac{1}{r}\)", r"If \(r_1 > r_2 \Rightarrow h_2 > h_1\)"))

at(21)

q(39, "Motion in a Plane",
  p("A river of width 200 m is flowing from west to east with a speed of 18 km/h. A boat, moving with speed of 36 km/h in still water, is made to travel one-round trip (bank to bank of the river). Minimum time taken by the boat for this journey and also the displacement along the river bank are ______ and ______ respectively."),
  opts("20 s and 100 m", "40 s and 0 m", "40 s and 200 m", "40 s and 100 m"),
  ["C"],
  p(img(39, 21, (185, 265, 437, 362), "river 200 m wide, river velocity 5 m/s, boat velocity 10 m/s across"),
    r"Minimum time : \(t_{min} = \frac{200}{10} = 20\) sec",
    "For round trip = 40 sec.",
    r"Displacement along river bank \(= 40 \times 5 = 200\) m"))

q(40, "Current Electricity",
  p(r"Two known resistance of \(R\,\Omega\) and \(2R\,\Omega\) and one unknown resistance \(X\,\Omega\) are connected in a circuit as shown in the figure. If the equivalent resistance between points A and B in the circuit is \(X\,\Omega\), then the value of X is ______ \(\Omega\).",
    img(40, 21, (505, 603, 722, 692), "2R and X in series, in parallel with R, between A and B")),
  opts(r"\(\left(\sqrt{3} - 1\right)R\)", "R", r"\(2\left(\sqrt{3} - 1\right)R\)", r"\(\left(\sqrt{3} + 1\right)R\)"),
  ["A"],
  p(r"\(\frac{(2R + x) \cdot (R)}{3R + x} = x\)",
    r"\(x^2 + 2Rx - 2R^2 = 0\)",
    r"\(x = \left(\sqrt{3} - 1\right)R\)"),
  note="Corrected source wording: 'and and one unknown resistance' is printed with 'and' twice.")

q(41, "Atoms",
  p(r"The energy of an electron in an orbit of the Bohr's atom is \(-0.04E_0\) eV where \(E_0\) is the ground state energy. If L is the angular momentum of the electron in this orbit and h is the Planck's constant, then \(\frac{2\pi L}{h}\) is ______ :"),
  opts("2", "4", "5", "6"),
  ["C"],
  p(r"Angular momentum \(L = \frac{nh}{2\pi}\)",
    r"\(n = \frac{2\pi L}{h}\)",
    r"Energy \(E = -\frac{13.6}{n^2}z^2\)",
    r"\(E \Rightarrow -\frac{E_0}{n^2} = -0.04E_0\)",
    r"\(n^2 = 25, n = 5\)"))

at(22)

q(42, "Moving Charges and Magnetism",
  p("An infinitely long straight wire carrying current I is bent in a planer shape as shown in the diagram. The radius of the circular part is r. The magnetic field at the centre O of the circular loop is :",
    img(42, 22, (440, 168, 787, 352), "straight wire A to B, a circular loop of radius r centred at O above, then straight wire D to E; axes x out of page, y right, z up")),
  opts(r"\(\frac{\mu_0 I}{2\pi r}(\pi + 1)\hat{i}\)", r"\(-\frac{\mu_0 I}{2\pi r}(\pi - 1)\hat{i}\)",
       r"\(\frac{\mu_0 I}{2\pi r}(\pi - 1)\hat{i}\)", r"\(-\frac{\mu_0 I}{2\pi r}(\pi + 1)\hat{i}\)"),
  ["B"],
  p(r"\(\vec{B}_0 = \vec{B}_{AB} + \vec{B}_{DE} + \vec{B}_{BCD}\)",
    r"\(= \frac{\mu_0 i}{4\pi r}\hat{i} + \frac{\mu_0 i}{4\pi r}\hat{i} - \frac{\mu_0 i}{2r}\hat{i}\)",
    r"\(= \frac{\mu_0 i}{2\pi r}\hat{i} - \frac{\mu_0 i}{2r}\hat{i}\)",
    r"\(= \frac{\mu_0 i}{2\pi r}(1 - \pi)\hat{i}\)",
    r"\(= -\frac{\mu_0 i}{2\pi r}(\pi - 1)\hat{i}\)"),
  note="The solution repeats the question's figure; left out.")

q(43, "Laws of Motion",
  p(r"A large drum having radius R is spinning around its axis with angular velocity \(\omega\), as shown in figure. The minimum value of \(\omega\) so that a body of mass M remains stuck to the inner wall of the drum, taking the coefficient of friction between the drum surface and mass M is \(\mu\), is :",
    img(43, 22, (565, 968, 662, 1154), "vertical drum of radius R spinning with angular velocity omega, block M on the inner wall")),
  opts(r"\(\sqrt{\frac{\mu g}{R}}\)", r"\(\sqrt{\frac{2g}{\mu R}}\)", r"\(\sqrt{\frac{g}{2\mu R}}\)", r"\(\sqrt{\frac{g}{\mu R}}\)"),
  ["D"],
  p(r"Forces on the block: normal reaction N towards the axis, friction \(\mu N\) upwards, weight mg downwards.",
    r"\(N = m\omega^2R\), \(mg = \mu N\)",
    r"\(\mu \times m\omega^2R = mg\)",
    r"\(\omega = \sqrt{\frac{g}{\mu R}}\)"),
  note="The source's free-body sketch is written as the first line of the solution.")

at(23)

q(44, "Work, Energy and Power",
  p(r"A body of mass 2 kg is moving along x-direction such that its displacement as function of time is given by \(x(t) = \alpha t^2 + \beta t + \gamma\) m, where \(\alpha = 1\ \text{m/s}^2\), \(\beta = 1\ \text{m/s}\) and \(\gamma = 1\) m. The work done on the body during the time interval t = 2 s to t = 3 s, is ______ J."),
  opts("49", "42", "24", "12"),
  ["C"],
  p(r"\(x(t) = t^2 + t + 1\)",
    r"\(v(t) = 2t + 1\)",
    r"\(a(t) = 2\)",
    r"\(F = 4\) N.",
    r"Displacement \(= x(3) - x(2) = 13 - 7 = 6\) m",
    r"\(W = F \cdot S = 4 \times 6 = 24\) J"))

q(45, "Ray Optics and Optical Instruments",
  p("As shown in the diagram, when the incident ray is parallel to base of the prism, the emergent ray grazes along the second surface.",
    img(45, 23, (485, 698, 747, 832), "prism with base angles 45 degrees and theta, incident ray parallel to the base, emergent ray grazing the second face"),
    r"If refractive index of the material of prism is \(\sqrt{2}\), the angle \(\theta\) of prism is."),
  opts(r"\(60^\circ\)", r"\(75^\circ\)", r"\(90^\circ\)", r"\(45^\circ\)"),
  ["A"],
  p(img(45, 23, (185, 938, 382, 1097), "ray refracted at A and B on the two faces of the prism, with angles i, r1 and r2"),
    "For grazing emergence",
    r"\(\sin r_2 = \frac{1}{\mu}\)",
    "By Snell's Law at incident surface",
    r"\(1 \times \frac{1}{\sqrt{2}} = \sqrt{2}\sin r_1\)",
    r"\(r_1 = 30^\circ\)",
    r"\(r_1 + r_2 = A\)",
    r"\(A = 75^\circ\)",
    r"\(75^\circ + 45^\circ + \theta = 180^\circ\)",
    r"\(\theta = 60^\circ\)"))

at(24)

q(46, "Electromagnetic Waves",
  p(r"An electromagnetic wave of frequency 100 MHz propagates through a medium of conductivity, \(\sigma = 10\) mho/m. The ratio of maximum conducting current density to maximum displacement current density is ______. [ Take \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^{9}\ \text{N m}^2/\text{C}^2\) ]"),
  [], {"value": 1800, "tolerance": 0},
  p(r"\(j_c = \sigma E\)",
    r"\(E \Rightarrow E_0\sin(\omega t - kx)\)",
    r"\(j_c = \sigma E_0\sin(\omega t - kx)\)",
    r"\(\Rightarrow (j_c)_{max} = \sigma E_0\) ...(i)",
    r"\(J_d \Rightarrow \frac{i_d}{A} = \frac{1}{A} \times \varepsilon_0\frac{A\,dE}{dt}\)",
    r"\(\Rightarrow \varepsilon_0 \times E_0\omega\cos(\omega t - kx)\)",
    r"\((j_d)_{max} \Rightarrow \varepsilon_0E_0\omega\) ...(ii)",
    "(i)/(ii)",
    r"\(\frac{(j_c)_{max}}{(j_d)_{max}} = \frac{\sigma E_0}{\varepsilon_0\omega E_0} \Rightarrow \frac{\sigma}{\varepsilon_0\omega}\)",
    r"\(\Rightarrow \frac{10 \times 4\pi \times 9 \times 10^{9}}{2\pi \times 100 \times 10^{6}} \Rightarrow 1800\)"))

q(47, "Mechanical Properties of Fluids",
  p("The terminal velocity of a metallic ball of radius 6 mm in a viscous fluid is 20 cm/s. The terminal velocity of another ball of same material and having radius 3 mm in the same fluid will be ______ cm/s."),
  [], {"value": 5, "tolerance": 0},
  p(r"Terminal velocity \(\propto (\text{radius})^2\)",
    r"\(\frac{(v_T)_1}{(v_T)_2} = \left(\frac{6}{3}\right)^2\)",
    r"\((v_T)_2 = \frac{(v_T)_1}{4} = 5\) cm/sec"))

q(48, "Dual Nature of Radiation and Matter",
  p(r"A particle having electric charge \(3 \times 10^{-19}\) C and mass \(6 \times 10^{-27}\) kg is accelerated by applying an electric potential of 1.21 V. Wavelength of the matter wave associated with the particle is \(\alpha \times 10^{-12}\) m. The value of \(\alpha\) is ______. (Take Planck's constant \(= 6.6 \times 10^{-34}\) J.s)"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\lambda = \frac{h}{\sqrt{2mqV}} = \frac{6.6 \times 10^{-34}}{\sqrt{2 \times 18 \times 10^{-46} \times 1.21}}\)",
    r"\(\lambda = 10^{-11}\ \text{m} = 10 \times 10^{-12}\ \text{m}\)",
    r"\(\alpha = 10\)"))

at(25)

q(49, "Wave Optics",
  p(r"In a Young's double slit experiment set up, the two slits are kept 0.4 mm apart and screen is placed at 1 m from slits. If a thin transparent sheet of thickness 20 \(\mu\)m is introduced in front of one of the slits then central bright fringe shifts by 20 mm on the screen. The refractive index of transparent sheet is given by \(\frac{\alpha}{10}\), where \(\alpha\) is ______."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(y_{shift} = \frac{(\mu - 1)tD}{d}\)",
    r"\(20 \times 10^{-3} = \frac{(\mu - 1) \times 20 \times 10^{-6} \times 1}{0.4 \times 10^{-3}}\)",
    r"\((\mu - 1) \Rightarrow 0.4\)",
    r"\(\mu \Rightarrow 1.4\)",
    r"\(\frac{\alpha}{10} = 1.4, \alpha = 14\)"),
  note="Corrected source typos: the question prints 'centre bring fringe' (central bright fringe), and the working prints '20910^-3' for 20 × 10^-3.")

q(50, "Thermodynamics",
  p(r"A diatomic gas (\(\gamma = 1.4\)) does 100 J of work when it is expanded isobarically. Then the heat given to the gas ______ J."),
  [], {"value": 350, "tolerance": 0},
  p(r"\(w = 100\ \text{J} = nR\Delta T\) for isobaric process.",
    r"\(Q = nC_p\Delta T = \left(\frac{f}{2} + 1\right)nR\Delta T = \frac{7}{2}(100) = 350\) Joule."))


paper.save()
