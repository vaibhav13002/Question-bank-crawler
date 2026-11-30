"""9 Apr 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electromagnetic Waves",
  p(r"\(50\ \text{W/m}^2\) energy density of sunlight is normally incident on the surface of a solar panel. Some part of incident energy (25%) is reflected from the surface and the rest is absorbed. The force exerted on \(1\ \text{m}^2\) surface area will be close to (c = \(3 \times 10^8\) m/s) :"),
  opts(r"\(20 \times 10^{-8}\ \text{N}\)", r"\(35 \times 10^{-8}\ \text{N}\)", r"\(10 \times 10^{-8}\ \text{N}\)", r"\(15 \times 10^{-8}\ \text{N}\)"),
  ["A"],
  p(r"\(F = \frac{25}{100}\left(\frac{2I}{c}\right) + \frac{75}{100}\left(\frac{I}{c}\right)\)",
    r"\(= \frac{125}{100}\left(\frac{I}{c}\right)\)",
    r"\(= \frac{125}{100} \times \frac{50}{3 \times 10^8}\)",
    r"\(= 20.8 \times 10^{-8}\ \text{N}\)"))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The physical sizes of the transmitter and receiver antenna in a communication system are :"),
  opts("inversely proportional to modulation frequency", "proportional to carrier frequency",
       "inversely proportional to carrier frequency", "independent of both carrier and modulation frequency"),
  ["C"],
  p("By theory size of antenna of receiver and transmitter both inverse to carrier frequency"))

q(3, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer has a coil with 175 turns and area \(1\ \text{cm}^2\). It uses a torsion band of torsion constant \(10^{-6}\) N-m/rad. The coil is placed in a magnetic field B parallel to its plane. The coil deflects by \(1^\circ\) for a current of 1 mA. The value of B (in Tesla) is approximately :"),
  opts(r"\(10^{-3}\)", r"\(10^{-1}\)", r"\(10^{-4}\)", r"\(10^{-2}\)"),
  ["A"],
  p(r"\(\tau = \vec{M} \times \vec{B}\)",
    r"\(C\theta = NIAB\)",
    r"\(10^{-6} \times \frac{\pi}{180} = 10^{-3} \times 10^{-4} \times 175\,B\)",
    r"\(B = 10^{-3}\ \text{T}\)"))

at(2)

q(4, "Electromagnetic Induction",
  p("Two coil 'P' and 'Q' are separated by some distance. When a current of 3 A flows through coil 'P' a magnetic flux of \\(10^{-3}\\) Wb passes through 'Q'. No current is passed through 'Q'. When no current passes through 'P' and a current of 2 A passes through 'Q', the flux through 'P' is :"),
  opts(r"\(6.67 \times 10^{-3}\ \text{Wb}\)", r"\(3.67 \times 10^{-4}\ \text{Wb}\)", r"\(6.67 \times 10^{-4}\ \text{Wb}\)", r"\(3.67 \times 10^{-3}\ \text{Wb}\)"),
  ["C"],
  p(r"\(\phi = BA\)",
    r"\(\phi_P = \frac{\mu_0 i_1 R^2}{2(R^2 + x^2)^{3/2}}\,\pi r^2 = 10^{-3}\)",
    r"\(\phi_Q = \frac{\mu_0 i_2 r^2}{2(r^2 + x^2)^{3/2}}\,\pi R^2\)",
    r"\(\frac{\phi_P}{\phi_q} = \frac{i_2}{i_1}\left(\frac{R^2 + x^2}{r^2 + x^2}\right)^{3/2}\)",
    r"\(\phi_P = \frac{2 \times 10^{-3}}{3} = 6.67 \times 10^{-4}\)"))

q(5, "Work, Energy and Power",
  p("A particle of mass 'm' is moving with speed '2v' and collides with a mass '2m' moving with speed 'v' in the same direction. After collision, the first mass is stopped completely while the second one splits into two particles each of mass 'm', which move at angle \\(45^\\circ\\) with respect to the original direction.",
    "The speed of each of the moving particle will be :"),
  opts(r"\(\sqrt{2}\,v\)", r"\(v/(2\sqrt{2})\)", r"\(v/\sqrt{2}\)", r"\(2\sqrt{2}\,v\)"),
  ["D"],
  p(img(5, 2, (185, 800, 590, 975), "before collision: mass m moving with speed 2v and mass 2m moving with speed v in the same direction; after collision: the first mass m is at rest (v = 0) and two masses m move off at 45 degrees above and below the original direction"),
    "Momentum conservation in x direction",
    r"\(2mv + 2mv = mv'\cos 45^\circ + mv'\cos 45^\circ\)",
    r"\(4v = \sqrt{2}\,v'\)",
    r"\(v' = 2\sqrt{2}\,v\)"))

q(6, "Mechanical Properties of Fluids",
  p(r"A wooden block floating in a bucket of water has \(\frac{4}{5}\) of its volume submerged. When certain amount of an oil is poured into the bucket, it is found that the block is just under the oil surface with half of its volume under water and half in oil. The density of oil relative to that of water is :"),
  opts("0.7", "0.5", "0.8", "0.6"),
  ["D"],
  p("For case 1",
    r"\(mg = F_B\)",
    r"\(mg = m'g\)",
    r"\(m = \frac{4}{5}Vd_w\)",
    "For case 2",
    r"\(mg = F_{bw} + F_{bo}\)",
    r"\(m = \frac{V}{2}d_w + \frac{V}{2}d_o\)",
    "By equation 1 &amp; 2",
    r"\(\frac{4}{5}Vd_w = \frac{V}{2}d_w + \frac{V}{2}d_o\)",
    r"\(\frac{d_o}{d_w} = \frac{6}{10} = 0.6\)"))

at(3)

q(7, "Motion in a Straight Line",
  p("The position of a particle as a function of time t, is given by", r"\(x(t) = at + bt^2 - ct^3\)",
    "where a, b and c are constants. When the particle attains zero acceleration, then its velocity will be :"),
  opts(r"\(a + \frac{b^2}{4c}\)", r"\(a + \frac{b^2}{c}\)", r"\(a + \frac{b^2}{3c}\)", r"\(a + \frac{b^2}{2c}\)"),
  ["C"],
  p(r"\(x = at + bt^2 - ct^3\)",
    r"\(v = a + 2bt - 3ct^2\)",
    r"acceleration \(= 2b - 6ct = 0\)",
    r"\(t = \frac{2b}{6c} = \frac{b}{3c}\)",
    r"so velocity at \(t = \frac{b}{3c}\)",
    r"\(v = a + 2b\,\frac{b}{3c} - 3c\,\frac{b^2}{9c^2}\)",
    r"\(= a + \frac{b^2}{3c}\)"))

q(8, "System of Particles and Rotational Motion",
  p(r"A thin smooth rod of length L and mass M is rotating freely with angular speed \(\omega_0\) about an axis perpendicular to the rod and passing through its center. Two beads of mass m and negligible size are at the center of the rod initially. The beads are free to slide along the rod. The angular speed of the system, when the beads reach the opposite ends of the rod, will be :"),
  opts(r"\(\frac{M\omega_0}{M + 3m}\)", r"\(\frac{M\omega_0}{M + 2m}\)", r"\(\frac{M\omega_0}{M + m}\)", r"\(\frac{M\omega_0}{M + 6m}\)"),
  ["D"],
  p(img(8, 3, (185, 1130, 470, 1235), "a horizontal rod rotating about a vertical axis through its centre: initially the two beads sit at the centre; finally the beads are at the two ends of the rod"),
    r"\(J_1 = J_2\) (Angular momentum conservation)",
    r"\(\frac{M\ell^2}{12}\omega_0 = \left(\frac{M\ell^2}{12} + \frac{2m\ell^2}{4}\right)\omega\)",
    r"\(\omega = \frac{M\omega_0}{M + 6m}\)"))

at(4)

q(9, "Electromagnetic Induction",
  p(r"A very long solenoid of radius R is carrying current \(I(t) = kte^{-\alpha t}\) (\(k \gt 0\)), as a function of time (\(t \ge 0\)). Counter clockwise current is taken to be positive. A circular conducting coil of radius 2R is placed in the equatorial plane of the solenoid and concentric with the solenoid. The current induced in the outer coil is correctly depicted, as a function of time, by :"),
  opts(img(9, 4, (214, 206, 375, 318), "graph of I against t: starts at zero at t = 0, rises to a positive peak and then decays back towards zero"),
       img(9, 4, (430, 206, 590, 318), "graph of I against t: starts below zero at t = 0, crosses the axis, rises to a positive peak and then decays back towards zero"),
       img(9, 4, (645, 206, 805, 318), "graph of I against t: starts at zero at t = 0, dips to a negative minimum and then returns towards zero"),
       img(9, 4, (860, 206, 1030, 318), "graph of I against t: starts above zero at t = 0, crosses the axis, dips to a negative minimum and then returns towards zero")),
  ["B"],
  p(r"\(\phi = (\mu_0 nKte^{-\alpha t})\,4\pi R^2\)",
    r"\(e = \frac{-d\phi}{dt} = -ce^{-\alpha t}(1 - \alpha t)\)",
    r"\(i_{induced} = \frac{-ce^{-\alpha t}(1 - \alpha t)}{R}\)",
    r"at \(t = 0\)",
    r"\(i_{ind} \Rightarrow +V_c\)"),
  note="The solution's last line reads '+Vc' as printed; by its own formula the current at t = 0 is negative, which matches option (2).")

q(10, "System of Particles and Rotational Motion",
  p(r"Moment of inertia of a body about a given axis is \(1.5\ \text{kg m}^2\). Initially the body is at rest. In order to produce a rotational kinetic energy of 1200 J, the angular acceleration of \(20\ \text{rad/s}^2\) must be applied about the axis for a duration of :"),
  opts("5 s", "3 s", "2.5 s", "2 s"),
  ["D"],
  p(r"\(\omega_1 = 0,\ \alpha = 20\)",
    r"\(\omega_2 = \omega_1 + \alpha t\)",
    r"\(\omega_2 = 20t\)",
    r"\(\frac{1}{2}I\omega^2 = 1200\)",
    r"\(\frac{1}{2} \times 1.5 \times 400\,t^2 = 1200\)",
    r"\(t = 2\) sec"))

q(11, "Electrostatic Potential and Capacitance",
  p("The parallel combination of two air filled parallel plate capacitors of capacitance C and nC is connected to a battery of voltage, V. When the capacitors are fully charged, the battery is removed and after that a dielectric material of dielectric constant K is placed between the two plates of the first capacitor. The new potential difference of the combined system is :"),
  opts(r"\(\frac{V}{K + n}\)", r"\(\frac{nV}{K + n}\)", r"\(\frac{(n + 1)V}{(K + n)}\)", r"\(V\)"),
  ["C"],
  p("After full charging.",
    img(11, 4, (180, 1130, 430, 1180), "two capacitors joined in parallel, the first carrying charge q1 = C1 V and the second carrying charge q2 = nC1 V"),
    r"\(q = CV + nCV = (n + 1)CV\)",
    "Due to insertion of dielectric",
    r"\(q_1 = KCV_C\)",
    r"\(q_2 = nCV_C\)",
    r"\(V_C = \frac{q_{total}}{C_{eff}} = \frac{(n + 1)CV}{KC + nC} = \frac{(n + 1)}{K + n}V\)"))

at(5)

q(12, "Moving Charges and Magnetism",
  p("The resistance of a galvanometer is 50 ohm and the maximum current which can be passed though it is 0.002 A. What resistance must be connected to it in order to convert it into an ammeter of range 0&ndash;0.5 A ?"),
  opts("0.2 ohm", "0.002 ohm", "0.02 ohm", "0.5 ohm"),
  ["A"],
  p(img(12, 5, (180, 205, 355, 340), "a galvanometer of resistance G = 50 ohm carrying current Ig, connected in parallel with a shunt resistance S"),
    r"\(I_g = 0.002\ \text{A}\)",
    r"\(S(0.5 - 0.002) = 50 \times 0.002\)",
    r"\(S = \frac{0.1}{0.498} = 0.2\)"))

q(13, "Motion in a Plane",
  p(r"The position vector of a particle changes with time according to the relation \(\vec{r}(t) = 15t^2\,\hat{i} + (4 - 20t^2)\,\hat{j}\). What is the magnitude of the acceleration at t = 1 ?"),
  opts("100", "40", "50", "25"),
  ["C"],
  p(r"\(\vec{r}(t) = 15t^2\,\hat{i} + (4 - 20t^2)\,\hat{j}\)",
    r"\(\vec{v} = 30t\,\hat{i} - 40t\,\hat{j}\)",
    r"acceleration \(= 30\,\hat{i} - 40\,\hat{j}\)",
    r"\(a = \sqrt{30^2 + (-40)^2}\)",
    r"\(= 50\)"))

q(14, "Thermal Properties of Matter",
  p("A massless spring (k = 800 N/m) attached with mass (500 g) is completely immersed in 1 kg of water. The spring is stretched by 2 cm and released so that it starts vibrating. What would be the order of magnitude of the change in the temperature of water when the vibrations stop completely? (Assume that the water container and spring receive negligible heat and specific heat of mass = 400 J/kg K, specific heat of water = 4184 J/kg K)"),
  opts(r"\(10^{-3}\ \text{K}\)", r"\(10^{-4}\ \text{K}\)", r"\(10^{-5}\ \text{K}\)", r"\(10^{-1}\ \text{K}\)"),
  ["C"],
  p(r"\(\frac{1}{2}Kx^2 = (mS\,dT)_0 + (mS\,dT)_w\)",
    r"\(\frac{1}{2} \times 800\left(\frac{2}{100}\right)^2 = (0.5 \times 400 + 1 \times 4184)\,dT\)",
    r"\(\frac{1600}{4264 \times 10^4} = dT\)",
    r"\(dT = 3 \times 10^{-5}\)",
    r"Order \(10^{-5}\ \text{K}\)"),
  note="The solution prints 4264 where 200 + 4184 = 4384; the order of magnitude, and so the answer, is unchanged.")

q(15, "Thermal Properties of Matter",
  p(r"Two materials having coefficients of thermal conductivity '3K' and 'K' and thickness d and '3d' respectively, are joined to form a slab as shown in the figure. The temperatures of the outer surfaces are '\(\theta_2\)' and '\(\theta_1\)' respectivlely, (\(\theta_2 \gt \theta_1\)). The temperature at the interface is :",
    img(15, 5, (183, 1292, 350, 1350), "a slab made of two layers side by side: a layer of thickness d with conductivity 3K on the left, at temperature theta 2, and a layer of thickness 3d with conductivity K on the right, at temperature theta 1")),
  opts(r"\(\frac{\theta_2 + \theta_1}{2}\)", r"\(\frac{\theta_1}{3} + \frac{2\theta_2}{3}\)", r"\(\frac{\theta_1}{10} + \frac{9\theta_2}{10}\)", r"\(\frac{\theta_1}{6} + \frac{5\theta_2}{6}\)"),
  ["C"],
  p(img(15, 6, (183, 133, 318, 192), "the same two-layer slab with the interface temperature marked theta: thickness d with conductivity 3K between theta 2 and theta, thickness 3d with conductivity K between theta and theta 1"),
    "Heat current will be same in both",
    r"\(H_1 = H_2\)",
    r"\(\frac{3KA}{d}(\theta_2 - \theta) = \frac{KA}{3d}(\theta - \theta_1)\)",
    r"\(9\theta_2 - 9\theta = \theta - \theta_1\)",
    r"\(\theta = \frac{\theta_1 + 9\theta_2}{10}\)",
    r"\(= \frac{\theta_1}{10} + \frac{9\theta_2}{10}\)"))

at(6)

q(16, "Waves",
  p(r"Two cars A and B are moving away from each other in opposite directions. Both the cars are moving with a speed of \(20\ \text{ms}^{-1}\) with respect to the ground. If an observer in car A detects a frequency 2000 Hz of the sound coming from car B, what is the natural frequency of the sound source in car B?",
    r"(speed of sound in air = \(340\ \text{ms}^{-1}\))"),
  opts("2060 Hz", "2150 Hz", "2300 Hz", "2250 Hz"),
  ["D"],
  p(img(16, 6, (190, 598, 440, 672), "car B on the left moving left (the source) and car A on the right moving right (the observer), moving away from each other"),
    r"\(V_B = 20\ \text{m/sec}\), \(V_A = 20\ \text{m/sec}\)",
    r"\(n' = n\left(\frac{v - v_0}{v + v_s}\right)\)",
    r"\(2000 = n\left(\frac{340 - 20}{340 + 20}\right)\)",
    r"\(2000 = n\left(\frac{320}{360}\right)\)",
    r"\(n = 2000 \times \frac{9}{8} = 2250\ \text{Hz}\)"))

q(17, "Wave Optics",
  p("Diameter of the objective lens of a telescope is 250 cm. For light of wavelength 600 nm. coming from a distant object, the limit of resolution of the telescope is close to :"),
  opts(r"\(2.0 \times 10^{-7}\ \text{rad}\)", r"\(4.5 \times 10^{-7}\ \text{rad}\)", r"\(1.5 \times 10^{-7}\ \text{rad}\)", r"\(3.0 \times 10^{-7}\ \text{rad}\)"),
  ["D"],
  p(r"resolution limit \(= \frac{1.22\lambda}{d}\)",
    r"\(= \frac{1.22 \times 600 \times 10^{-9}}{250 \times 10^{-2}}\)",
    r"\(= 2.9 \times 10^{-7}\ \text{rad}\)",
    r"\(= 3.0 \times 10^{-7}\)"))

q(18, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The logic gate equivalent to the given logic circuit is :",
    img(18, 6, (183, 1285, 415, 1370), "logic circuit: input A passes through a NOT gate and input B passes through a NOT gate, and the two outputs feed the two inputs of a NAND gate whose output is Y")),
  opts("AND", "OR", "NOR", "NAND"),
  ["B"],
  p("<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
    "So it is OR gate"))

at(7)

q(19, "Ray Optics and Optical Instruments",
  p(r"A thin convex lens L (refractive index = 1.5) is placed on a plane mirror M. When a pin is placed at A, such that OA = 18 cm, its real inverted image is formed at A itself, as shown in figure. When a liquid of refractive index \(\mu_\ell\) is put between the lens and the mirror, the pin has to be moved to A', such that OA' = 27 cm, to get its inverted real image at A' itself. The value of \(\mu_\ell\) will be :",
    img(19, 7, (525, 445, 700, 595), "a thin convex lens L resting on a plane mirror M with O at the point of contact on the mirror; the pin position A is on the vertical axis above the lens and a second position A' is a little higher, each with an arrow pointing at the axis and dashed lines to the right")),
  opts(r"\(\sqrt{3}\)", r"\(\frac{4}{3}\)", r"\(\frac{3}{2}\)", r"\(\sqrt{2}\)"),
  ["B"],
  p(r"\(\frac{1}{f_1} = \frac{1}{2} \times \frac{2}{18} = \frac{1}{18}\)",
    r"\(\frac{1}{f_1} = \frac{\mu_\ell - 1}{-18}\)",
    r"\(P = \frac{2}{18} - \frac{2}{18}(\mu_\ell - 1)\)",
    r"\(F_m = -\left(\frac{18}{2 - \mu_\ell}\right)\)",
    r"\(2 = 6 - 3\mu_\ell\)",
    r"\(\mu_\ell = \frac{4}{3}\)"))

q(20, "Work, Energy and Power",
  p(r"A wedge of mass M = 4 m lies on a frictionless plane. A particle of mass m approaches the wedge with speed v. There is no friction between the particle and the plane or between the particle and the wedge. The maximum height climbed by the particle on the wedge is given by :"),
  opts(r"\(\frac{2v^2}{7g}\)", r"\(\frac{v^2}{2g}\)", r"\(\frac{2v^2}{5g}\)", r"\(\frac{v^2}{g}\)"),
  ["C"],
  p(img(20, 7, (185, 1196, 635, 1300), "left: a block of mass m moving with speed v towards a wedge of mass 4m on a horizontal plane; right: the block has climbed to height h on the wedge and the wedge moves with speed v'"),
    "conservation of momentum",
    r"\(mv = 5mv'\)",
    r"\(v' = \frac{v}{5}\)",
    "energy conservation",
    r"\(\frac{1}{2}mv^2 = \frac{1}{2}5mv'^2 + mgh\)",
    r"\(\frac{1}{2}v^2 = \frac{5}{2}\left(\frac{v}{5}\right)^2 + gh\)",
    r"\(\frac{v^2}{2} - \frac{v^2}{10} = gh\)",
    r"\(h = \frac{2v^2}{5g}\)"))

at(8)

q(21, "Units and Measurement",
  p(r"The area of a square is \(5.29\ \text{cm}^2\). The area of 7 such squares taking into account the significant figures is :"),
  opts(r"\(37.03\ \text{cm}^2\)", r"\(37.0\ \text{cm}^2\)", r"\(37\ \text{cm}^2\)", r"\(37.030\ \text{cm}^2\)"),
  ["D"],
  p(r"Total area \(= 7 \times 5.29\)",
    r"\(= 37.03\ \text{cm}^2\)",
    "<b>special comment :</b>",
    "Answer should be in two digit after decimal so answer should be (1), NTA give (4)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 1)",
  note="Option 4 (37.030 cm^2, NTA as quoted) is wrong under any rule: it has more digits than the data. Decide between option 2 (37.0 cm^2: 5.29 has 3 significant figures and 7 is an exact count, so the product keeps 3 significant figures; the usual textbook answer) and option 1 (37.03 cm^2: adding seven 5.29s keeps two decimal places, Career Point's view). Best answer: option 2; check NTA's final key.")

q(22, "Kinetic Theory",
  p(r"The specific heats, \(C_P\) and \(C_V\) of a gas of diatomic molecules, A, are given (in units of \(\text{J mol}^{-1}\ \text{K}^{-1}\)) by 29 and 22, respectively. Another gas of diatomic molecules, B, has the corresponding values 30 and 21. If they are treated as ideal gases, then :"),
  opts("Both A and B have a vibrational mode each", "A is rigid but B has a vibrational mode.",
       "A has a vibrational mode but B has none.", "A has one vibrational mode and B has two."),
  ["C"],
  p("For A :",
    r"\(\frac{C_p}{C_V} = \frac{29}{22}\)",
    r"\(1 + \frac{2}{f} = \frac{29}{22}\)",
    r"\(\frac{2}{f} = \frac{7}{22}\)",
    r"\(f = \frac{44}{7} = 6.3\)",
    "3 translation, 2 rotation, remaining vibration",
    "For B :",
    r"\(1 + \frac{2}{f} = \frac{30}{21}\)",
    r"\(\frac{2}{f} = \frac{9}{21}\)",
    r"\(f = \frac{42}{9}\)",
    "No vibrational"))

at(9)

q(23, "Current Electricity",
  p(r"In a conductor, if the number of conduction electrons per unit volume is \(8.5 \times 10^{28}\ \text{m}^{-3}\) and mean free time is 25 fs (femto second), it's approximate resistivity is :",
    r"(\(m_e = 9.1 \times 10^{-31}\) kg)"),
  opts(r"\(10^{-5}\ \Omega\text{m}\)", r"\(10^{-7}\ \Omega\text{m}\)", r"\(10^{-8}\ \Omega\text{m}\)", r"\(10^{-6}\ \Omega\text{m}\)"),
  ["C"],
  p(r"\(m = ne^2\tau\rho\)",
    r"\(\rho = \frac{m}{\tau e^2 n}\)",
    r"\(= \frac{9.1 \times 10^{-31}}{25 \times 10^{-15} \times (1.6 \times 10^{-19})^2 \times 8.5 \times 10^{28}}\)",
    r"\(= 1.67 \times 10^{-8}\ \Omega\,\text{m}\)"))

q(24, "Atoms",
  p(r"A \(\mathrm{He^+}\) ion is in its first excited state. Its ionization energy is :"),
  opts("48.36 eV", "13.60 eV", "54.40 eV", "6.04 eV"),
  ["B"],
  p(r"\(E = -13.6\,\frac{z^2}{n^2}\ \text{eV}\)",
    r"\(Z = 2,\ n = 2\)",
    r"\(E = -13.6\ \text{eV}\)",
    "ionisation energy is",
    r"\(= +13.6\ \text{eV}\)"))

q(25, "Current Electricity",
  p(r"A metal wire of resistance \(3\,\Omega\) is elongated to make a uniform wire of double its previous length. This new wire is now bent and the ends joined to make a circle. If two points on this circle make an angle \(60^\circ\) at the centre, the equivalent resistance between these two points will be :"),
  opts(r"\(\frac{5}{2}\,\Omega\)", r"\(\frac{5}{3}\,\Omega\)", r"\(\frac{7}{2}\,\Omega\)", r"\(\frac{12}{5}\,\Omega\)"),
  ["B"],
  p(r"\(R = 3\)",
    "When length become double",
    r"\(R = 12\,\Omega\), \(\left(R = \frac{\rho\ell}{A} = \frac{\rho\ell^2}{V}\right)\)",
    img(25, 9, (395, 1020, 490, 1125), "a circle with an angle of 60 degrees marked at the centre between two radii, and the label 10 ohm on the larger arc"),
    r"\(R \propto \ell\)",
    r"\(R_{Eff} = \frac{10}{6}\)",
    r"\(= \frac{5}{3}\)"))

q(26, "Electric Charges and Fields",
  p(r"Four point charges \(-q\), \(+q\), \(+q\) and \(-q\) are placed on y-axis at \(y = -2d\), \(y = -d\), \(y = +d\), \(y = +2d\), respectively. The magnitude of the electric field E at a point a the x-axis at \(x = D\), with \(D \gg d\), will behave as :"),
  opts(r"\(E \propto \frac{1}{D}\)", r"\(E \propto \frac{1}{D^3}\)", r"\(E \propto \frac{1}{D^4}\)", r"\(E \propto \frac{1}{D^2}\)"),
  ["C"],
  p(r"\(E_P = 2E_1\cos\theta_1 - 2E_1\cos\theta_2\)",
    r"\(= \frac{2Kq}{d^2 + D^2} \times \frac{D}{(d^2 + D^2)^{1/2}} - \frac{2Kq}{(2d)^2 + D^2} \times \frac{D}{[(2d)^2 + D^2]^{1/2}}\)",
    r"\(= 2KqD\left[(d^2 + D^2)^{-3/2} - (4d^2 + D^2)^{-3/2}\right]\), \(d \ll D\)",
    r"\(= \frac{2KqD}{D^3}\left(1 - \frac{3}{2}\frac{d^2}{D^2} - 1 - \frac{3 \times 4d^2}{2D^2}\right)\)",
    r"\(= \frac{9Kqd^2}{D^4}\)"),
  note="The printed working has a few slips in the exponents and signs of the expansion; the final result 9Kqd^2/D^4 and the answer (3) are consistent.")

at(10)

q(27, "Dual Nature of Radiation and Matter",
  p("A particle 'P' is formed due to a completely inelastic collision of particles 'x' and 'y' having de-Broglie wavelengths '\\(\\lambda_x\\)' and '\\(\\lambda_y\\)' respectively. If x and y were moving in oppoiste directions, then the de-Broglie wavelength of 'P' is :"),
  opts(r"\(\lambda_x - \lambda_y\)", r"\(\frac{\lambda_x\lambda_y}{|\lambda_x - \lambda_y|}\)", r"\(\lambda_x + \lambda_y\)", r"\(\frac{\lambda_x\lambda_y}{\lambda_x + \lambda_y}\)"),
  ["B"],
  p("Momentum conservation",
    r"\(P_1 + P_2 = P\)",
    r"\(\frac{h}{\lambda_1} - \frac{h}{\lambda_2} = \frac{h}{\lambda} \Rightarrow \lambda = \frac{\lambda_1\lambda_2}{|\lambda_2 - \lambda_1|}\)"))

q(28, "Waves",
  p("A string 2.0 m long and fixed at its ends is driven by a 240 Hz vibrator. The string vibrates in its third harmonic mode. The speed of the wave and its fundamental frequency is :"),
  opts("320 m/s, 80 Hz", "180 m/s, 120 Hz", "320 m/s, 120 Hz", "180 m/s, 80 Hz"),
  ["A"],
  p(img(28, 10, (183, 795, 370, 885), "a string of length 2 m fixed at both ends vibrating in three loops (third harmonic)"),
    r"\(\frac{3V}{2\ell} = 240\)",
    r"\(\frac{V}{2\ell} = 80\) (fundamental frequency)",
    r"\(\frac{V}{2 \times 2} = 80\)",
    r"\(V = 320\ \text{m/sec}\) (velocity)"))

q(29, "Ray Optics and Optical Instruments",
  p(r"A convex lens of focal length 20 cm produces images of the same magnification 2 when an object is kept at two distance \(x_1\) and \(x_2\) (\(x_1 \gt x_2\)) from the lens. The ratio of \(x_1\) and \(x_2\) is :"),
  opts("4 : 3", "3 : 1", "2 : 1", "5 : 3"),
  ["B"],
  p("Magnification = 2",
    r"for \(x_1 = 3\,\frac{f}{2}\)",
    r"\(x_2 = \frac{f}{2}\)",
    r"\(\frac{x_1}{x_2} = 3 : 1\)"))

at(11)

q(30, "Gravitation",
  p(r"A test particle is moving in a circular orbit in the gravitational field produced by a mass density \(\rho(r) = \frac{K}{r^2}\).",
    "Identify the correct relation between the radius R of the particle's orbit and its period T :"),
  opts(r"\(T/R^2\) is a constant", r"\(T/R\) is a constant", r"\(T^2/R^3\) is a constant", r"\(TR\) is a constant"),
  ["B"],
  p(img(30, 11, (180, 262, 292, 371), "a test particle on a circular orbit around a central mass M, shown as a small circle"),
    r"\(\frac{mv^2}{r} = \frac{GMm}{r^2}\)",
    r"\(v = \sqrt{\frac{GM}{r}}\)",
    r"\(dm = (4\pi r^2 dr)\rho\)",
    r"\(\int dm = \int 4\pi r^2 dr \cdot \frac{K}{r^2}\)",
    r"\(m = 4\pi Kr\)",
    r"\(V = \sqrt{\frac{G\,4\pi Kr}{r}}\)",
    r"\(V = \sqrt{4\pi KG}\)",
    r"\(T = \frac{2\pi R}{V}\)",
    r"\(\frac{T}{R} \to\) const."))

paper.save()
