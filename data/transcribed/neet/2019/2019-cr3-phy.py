"""NEET (UG) 2019 (5 May), code R3, Physics (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-cr3-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Oscillations",
  p(r"The displacement of a particle executing simple harmonic motion is given by \(y = A_0 + A\sin\omega t + B\cos\omega t\). Then the amplitude of its oscillation is given by"),
  opts(r"\(A + B\)", r"\(A_0 + \sqrt{A^2 + B^2}\)", r"\(\sqrt{A^2 + B^2}\)", r"\(\sqrt{A_0^2 + (A + B)^2}\)"),
  ["C"],
  p(r"\(y = A_0 + A\sin\omega t + B\cos\omega t\)",
    r"Hence 2 SHM's are super imposed with phase difference of \(\frac{\pi}{2}\)",
    r"Amplitude = \(\sqrt{A^2 + B^2 + 2AB\cos\Delta\phi}\)",
    r"\(\Delta\phi = \frac{\pi}{2}\), amplitude \(= \sqrt{A^2 + B^2}\)"))

q(2, "Electromagnetic Induction",
  p("In which of the following devices, the eddy current effect is not used?"),
  opts("electric heater", "induction furnace", "magnetic braking in train", "electromagnet"),
  ["A"],
  p("Electric heater"))

q(3, "Oscillations",
  p("Average velocity of a particle executing SHM in one complete vibration is :"),
  opts("zero", r"\(\frac{A\omega}{2}\)", r"\(A\omega\)", r"\(\frac{A\omega^2}{2}\)"),
  ["A"],
  p("As displacement in one complete vibration is zero, therefore average velocity is zero"))

q(4, "Motion in a Plane",
  p("The speed of a swimmer in still water is 20 m/s. The speed of river water is 10 m/s and due east. If he is standing on the south bank and wishes to cross the river along the shortest path the angle at which he should make his stroke w.r.t. north is given by :-"),
  opts(r"\(45^\circ\) west", r"\(30^\circ\) west", r"\(0^\circ\)", r"\(60^\circ\) west"),
  ["B"],
  p(img(4, 3, (170, 100, 700, 270), "a swimmer's velocity of 20 m/s directed at angle theta west of north, with the river flowing east at 10 m/s and 20 sin theta directed west; compass N, S, E, W"),
    "For shortest path, velocity along river flow is zero.",
    r"\(20\sin\theta = 10 \Rightarrow \sin\theta = \frac{10}{20} = \frac{1}{2}\)",
    r"\(\theta = 30^\circ\) West"))

at(3)

q(5, "Current Electricity",
  p("In the circuits shown below, the readings of the voltmeters and the ammeters will be:",
    img(5, 3, (170, 495, 800, 760), "circuit 1: a 10 ohm resistor with a voltmeter V1 across it, an ammeter A1 and a 10 V cell in series; circuit 2: a 10 ohm resistor in parallel with another 10 ohm resistor in series with voltmeter V2, an ammeter A2 and a 10 V cell")),
  opts(r"\(V_2 > V_1\) and \(i_1 > i_2\)", r"\(V_2 > V_1\) and \(i_1 = i_2\)", r"\(V_1 = V_2\) and \(i_1 > i_2\)", r"\(V_1 = V_2\) and \(i_1 = i_2\)"),
  ["D"],
  p(r"Resistance for ideal voltmeter = \(\infty\)",
    "Resistance for ideal ammeter = 0",
    "For 1st circuit",
    r"\(\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} = \frac{1}{10} + \frac{1}{\infty} = \frac{1}{10} + 0\)",
    r"\(R_{eq} = 10\ \Omega\)",
    r"\(i_1 = \frac{V}{R} = \frac{10}{10} = 1\) A",
    r"\(V_1 = 10\) V",
    "In 2nd circuit",
    r"\(\frac{1}{R_{eq}} = \frac{1}{10} + \frac{1}{10 + \infty} = \frac{1}{10} + 0\)",
    r"\(R_{eq} = 10\ \Omega\)",
    r"\(i_2 = \frac{10}{10} = 1\) A",
    r"\(V_2 = 10\) V"))

at(4)

q(6, "Thermal Properties of Matter",
  p(r"A copper rod of 88 cm and an aluminium rod of unknown length have their increase in length independent of increase in temperature. The length of aluminium rod is (\(\alpha_{Cu} = 1.7 \times 10^{-5}\ \mathrm{K^{-1}}\) and \(\alpha_{Al} = 2.2 \times 10^{-5}\ \mathrm{K^{-1}}\))"),
  opts("68 cm", "6.8 cm", "113.9 cm", "88 cm"),
  ["A"],
  p(r"\(\ell^1_{Cu} = \ell_{Cu}(1 + \alpha_{Cu}\Delta T)\) ....(i)",
    r"\(\ell^1_{Al} = \ell_{Al}(1 + \alpha_{Al}\Delta T)\) .....(ii)",
    "Equation (2) – equation (1)",
    r"\(\ell^1_{Al} - \ell^1_{Cu} = \ell_{Al} + \ell_{Al}\alpha_{Al}\Delta T - (\ell_{Cu} + \ell_{Cu}\alpha_{Cu}\Delta T)\)",
    r"\(\ell^1_{Al} - \ell^1_{Cu} = \ell_{Al} - \ell_{Cu} + (\ell_{Al}\alpha_{Al} - \ell_{Cu}\alpha_{Cu})\Delta T\)",
    "When increase in length does not depend on temperature,",
    r"\(\alpha_{Cu}\ell_{Cu} = \alpha_{Al}\ell_{Al}\)",
    r"\(1.7 \times 10^{-5} \times 88 = 2.2 \times 10^{-5} \times \ell_{Al}\)",
    r"\(\ell_{Al} = 68\) cm"))

at(5)

q(7, "Thermal Properties of Matter",
  p("The unit of thermal conductivity is :"),
  opts(r"\(\mathrm{W\,m^{-1}\,K^{-1}}\)", r"\(\mathrm{J\,m\,K^{-1}}\)", r"\(\mathrm{J\,m^{-1}\,K^{-1}}\)", r"\(\mathrm{W\,m\,K^{-1}}\)"),
  ["A"],
  p(r"\(H = \frac{(k)A(T_2 - T_1)}{\ell}\)",
    r"\((k) = (H)\left(\frac{\ell}{A}\right)\frac{1}{[T_2 - T_1]}\)",
    r"\(k = \mathrm{W}\,\frac{1}{m}\,\frac{1}{K}\)",
    r"\(K = \mathrm{W\,m^{-1}\,K^{-1}}\)"))

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For a p-type semiconductor, which of the following statements is true?"),
  opts("Electrons are the majority carriers and pentavalent atoms are the dopants.",
       "Electrons are the majority carriers and trivalent atoms are the dopants.",
       "Holes are the majority carriers and trivalent atoms are the dopants.",
       "Holes are the majority carriers and pentavalent atoms are the dopants."),
  ["C"],
  p("In a p-type semiconductor holes are the majority carriers; to create holes, trivalent impurities (Al, Ga, B) are added."))

q(9, "Moving Charges and Magnetism",
  p("A cylindrical conductor of radius R is carrying constant current. The plot of the magnitude of the magnetic field, B with the distance, d from the centre of the conductor, is correctly represented by the figure :"),
  opts(img(9, 5, (205, 1095, 420, 1285), "option 1: B rises linearly from zero up to d = R and then stays constant"),
       img(9, 5, (640, 1095, 840, 1285), "option 2: B constant from d = 0 to d = R and then falls off as 1/d"),
       img(9, 5, (205, 1290, 420, 1490), "option 3: B zero up to d = R, then jumps to a maximum and falls off as 1/d"),
       img(9, 5, (640, 1290, 840, 1490), "option 4: B rises linearly from zero up to d = R and then falls off as 1/d")),
  ["D"],
  p("From Ampere's circuital law",
    r"\(\oint \vec{B}\cdot d\vec{\ell} = \mu_0 I'\ \Rightarrow\ I' = \frac{I}{\pi R^2} \times \pi r^2\)",
    r"\(B\,2\pi r = \mu_0 \frac{I}{\pi R^2} \times \pi r^2\)",
    r"\(B = \frac{\mu_0 I}{2\pi R^2}\,r\)",
    r"\(B_{inside} \propto r\)",
    r"\(B_{outside}:\ \oint \vec{B}\cdot d\vec{\ell} = \mu_0 I\)",
    r"\(B\,2\pi r = \mu_0 I\)",
    r"\(B = \frac{\mu_0 I}{2\pi r}\)",
    r"\(B \propto \frac{1}{r}\)"))

q(10, "Work, Energy and Power",
  p("Body A of mass 4 m moving with speed u collides with another body B of mass 2 m at rest the collision is head on and elastic in nature. After the collision the fraction of energy lost by colliding body A is :"),
  opts(r"\(\frac{5}{9}\)", r"\(\frac{1}{9}\)", r"\(\frac{8}{9}\)", r"\(\frac{4}{9}\)"),
  ["C"],
  p("Energy transferred to B = fraction of energy lost by A (initial energy of B = zero)",
    "Final velocity of B",
    r"\(V_B = \left(\frac{M_2 - M_1}{M_1 + M_2}\right)u_2 + \frac{2M_1u_1}{M_1 + M_2}\)",
    r"\(M_1 = 4M,\ u_1 = u,\ M_2 = 2M,\ u_2 = 0\)",
    r"\(V_B = \frac{2(4M)u}{6M} = \frac{4}{3}u\)",
    r"\(\frac{\frac{1}{2}M_2V_B^2}{\frac{1}{2}M_1u_1^2} = \frac{\frac{1}{2}2M\left(\frac{4}{3}\right)^2u^2}{\frac{1}{2}4Mu^2}\)",
    r"Fraction of energy lost \(= \frac{8}{9}\)"))

at(7)

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The correct Boolean operation represented by the circuit diagram drawn is :",
    img(11, 7, (440, 160, 760, 405), "a 6 V supply through a resistor R to a node, from which an LED (Y) in series with a resistor R goes to earth, and switches A and B each with positions 0 and 1 connected in series between the node and earth")),
  opts("NOR", "AND", "OR", "NAND"),
  ["D"],
  p("When switch A is on, the LED lights up, so (A, B) = (1, 0) gives output 1.",
    "When switch B is on and A is off, the LED lights up, so (A, B) = (0, 1) gives output 1.",
    "When both switches A and B are on, the current flows through the switches (short circuit) and the LED is off, so (A, B) = (1, 1) gives output 0."))

q(12, "Laws of Motion",
  p("When an object is shot from the bottom of a long smooth inclined plane kept at an angle \\(60^\\circ\\) with horizontal, it can travel a distance \\(x_1\\) along the plane. But when the inclination is decreased to \\(30^\\circ\\) and the same object is shot with the same velocity, it can travel \\(x_2\\) distance. Then \\(x_1 : x_2\\) will be :"),
  opts(r"\(1 : 2\sqrt{3}\)", r"\(1 : \sqrt{2}\)", r"\(\sqrt{2} : 1\)", r"\(1 : \sqrt{3}\)"),
  ["D"],
  p(img(12, 7, (170, 1190, 590, 1445), "an object projected with speed u up a smooth incline, coming to rest (v final approximately 0) at the top of its travel"),
    r"\(v_{final}^2 = u^2 - 2(g\sin\theta)x\)",
    r"\(x_1 = \frac{u^2}{2g\sin\theta_1}\)",
    r"\(x_2 = \frac{u^2}{2g\sin\theta_2}\)",
    r"\(\frac{x_1}{x_2} = \frac{\sin\theta_2}{\sin\theta_1} = \frac{\sin 30^\circ}{\sin 60^\circ} = \frac{1}{\sqrt{3}}\)"))

at(8)

q(13, "Gravitation",
  p("The work done to raise a mass m from the surface of the earth to a height h, which is equal to the radius of the earth, is :"),
  opts(r"\(\frac{3}{2}mgR\)", r"\(mgR\)", r"\(2\,mgR\)", r"\(\frac{1}{2}mgR\)"),
  ["D"],
  p(r"Work done = \(U_f - U_i\)",
    r"\(\Rightarrow \frac{-GmM}{(R + h)} - \frac{-GmM}{R}\)",
    "Now h = R",
    r"\(W = \frac{-GmM}{2R} + \frac{GmM}{R} = \frac{GmM}{2R}\)",
    r"Now \(g = \frac{GM}{R^2}\)",
    r"So \(W = \frac{mgR^2}{2R} = \frac{mgR}{2}\)"))

q(14, "Atoms",
  p("The total energy of an electron in an atom in an orbit is −3.4 eV. Its kinetic and potential energies are, respectively :"),
  opts("3.4 eV, 3.4 eV", "−3.4 eV, −3.4 eV", "−3.4 eV, −6.8 eV", "3.4 eV, −6.8 eV"),
  ["D"],
  p("Total energy = −3.4 eV",
    "K.E. = −(T.E.) = 3.4 eV",
    r"P.E. = 2(T.E.) = 2 \(\times\) (−3.4 eV) = −6.8 eV"))

at(9)

q(15, "Thermodynamics",
  p("In which of the following processes, heat is neither absorbed nor released by a system?"),
  opts("isochoric", "isothermal", "adiabatic", "isobaric"),
  ["C"],
  p(r"In adiabatic process \(\Delta Q = 0\)"))

q(16, "Electric Charges and Fields",
  p("A hallow metal sphere of radius R is uniformly charged. The electric field due to the sphere at a distance r from the centre:"),
  opts(r"decreases as r increases for \(r &lt; R\) and \(r &gt; R\)",
       r"increases as r increases for \(r &lt; R\) and \(r &gt; R\)",
       r"zero as r increases for \(r &lt; R\), decreases as r increases for \(r &gt; R\)",
       r"zero as r increases for \(r &lt; R\), increases as r increases for \(r &gt; R\)"),
  ["C"],
  p("For hollow conducting sphere",
    r"For \(r &lt; R\), \(E = 0\)",
    r"For \(r &gt; R\): \(E = \frac{Kq}{r^2}\) so E decreases"))

q(17, "Ray Optics and Optical Instruments",
  p("Pick the wrong answer in the context with rainbow."),
  opts("Rainbow is combined effect of dispersion, refraction and reflection of sunlight.",
       "When the light rays undergo two internal reflections in a water drop, a secondary rainbow is formed.",
       "The order of colours is reversed in the secondary rainbow.",
       "An observer can see a rainbow when his front is towards the sun."),
  ["D"],
  p("To see the rainbow the sun should be at his back."))

at(10)

q(18, "Mechanical Properties of Fluids",
  p(r"A small hole of area of cross-section 2 mm<sup>2</sup> present near the bottom of a fully filled open tank of height 2 m. Taking g = 10 m/s<sup>2</sup>, the rate of flow of water through the open hole would be nearly"),
  opts(r"\(6.4 \times 10^{-6}\ \mathrm{m^3/s}\)", r"\(12.6 \times 10^{-6}\ \mathrm{m^3/s}\)", r"\(8.9 \times 10^{-6}\ \mathrm{m^3/s}\)", r"\(2.23 \times 10^{-6}\ \mathrm{m^3/s}\)"),
  ["B"],
  p(r"\(V = \sqrt{2gh} = \sqrt{2 \times 10 \times 2} = 2 \times 3.14 = 6.25\) m/sec",
    r"\(\frac{d(vol)}{dt} = AV = (2 \times 10^{-6}) \times 6.25 = 12.6 \times 10^{-6}\)"))

q(19, "Current Electricity",
  p("Which of the following acts as a circuit protection device?"),
  opts("fuse", "conductor", "inductor", "switch"),
  ["A"],
  p("Fuse is used as a circuit protector"))

q(20, "Electric Charges and Fields",
  p("Two point charges A and B, having charges +Q and –Q respectively, are placed at certain distance apart and force acting between them is F. If 25% charge of A is transferred to B, then force between the charges becomes:"),
  opts(r"\(\frac{4F}{3}\)", r"\(F\)", r"\(\frac{9F}{16}\)", r"\(\frac{16F}{9}\)"),
  ["C"],
  p(r"\(Q_1 = Q - \frac{Q}{4},\ Q_2 = -Q + \frac{Q}{4}\)",
    r"\(F_1 = \frac{kQ^2}{r^2},\ F_2 = \frac{k\left(\frac{3}{4}Q\right)\left(\frac{3}{4}Q\right)}{r^2}\)",
    r"\(\frac{F_2}{F_1} = \frac{9}{16}\)"))

q(21, "Wave Optics",
  p("Which colour of the light has the longest wavelength?"),
  opts("violet", "red", "blue", "green"),
  ["B"],
  p("Wavelength is maximum for red"))

at(11)

q(22, "Oscillations",
  p("The radius of circle, the period of revolution, initial position and sense of revolution are indicated in the figure.",
    img(22, 11, (480, 145, 700, 345), "a circle of radius 3 m centred at the origin with the particle P at the top of the y axis at t = 0, revolving clockwise with period T = 4 s"),
    "y-projection of the radius vector of rotating particle P is:"),
  opts(r"\(y(t) = 3\cos\left(\frac{\pi t}{2}\right)\), where y in m",
       r"\(y(t) = -3\cos 2\pi t\), where y in m",
       r"\(y(t) = 4\sin\left(\frac{\pi t}{2}\right)\), where y in m",
       r"\(y(t) = 3\cos\left(\frac{3\pi t}{2}\right)\), where y in m"),
  ["A"],
  p(r"\(T = \frac{2\pi}{\omega} = 4,\ \omega = \frac{\pi}{2}\)",
    "Y co-ordinate starts from maximum",
    r"So \(y = A\cos(\omega t)\)",
    r"\(y = 3\cos\left(\frac{\pi}{2}t\right)\)"))

q(23, "Nuclei",
  p(r"\(\alpha\)-particle consists of:"),
  opts("2 protons only", "2 protons and 2 neutrons only", "2 electrons, 2 protons and 2 neutrons", "2 electrons and 4 protons only"),
  ["B"],
  p(r"\(\alpha\) particle is nucleus of He, so it contains 2 protons and 2 neutrons"))

at(12)

q(24, "System of Particles and Rotational Motion",
  p(r"A solid cylinder of mass 2 kg and radius 4 cm rotating about its axis at the rate of 3 rpm. The torque required to stop after \(2\pi\) revolutions is:"),
  opts(r"\(2 \times 10^{6}\) Nm", r"\(2 \times 10^{-6}\) Nm", r"\(2 \times 10^{-3}\) Nm", r"\(12 \times 10^{-4}\) Nm"),
  ["B"],
  p(r"\(\omega_0 = 3\) rpm \(= 3 \times \frac{2\pi}{60}\) rad/sec \(= \frac{\pi}{10}\)",
    r"\(\omega^2 = \omega_0^2 + 2\alpha\theta\)",
    r"\(0^2 = \left(\frac{\pi}{10}\right)^2 + 2(\alpha)(2\pi \times 2\pi)\)",
    r"\(\alpha = -\frac{1}{800}\) rad/sec<sup>2</sup>",
    r"\(I = \frac{mR^2}{2} = \frac{(2)\left(\frac{4}{100}\right)^2}{2} = \frac{16}{10^4}\)",
    r"\(\tau = I\alpha = \left(\frac{16}{10^4}\right) \times \left(-\frac{1}{800}\right) = -2 \times 10^{-6}\) N.m"))

q(25, "Wave Optics",
  p(r"In a double slit experiment, when light of wavelength 400 nm was used, the angular width of the first minima formed on a screen placed 1 m away, was found to be \(0.2^\circ\). What will be the angular width of the first minima, if the entire experimental apparatus is immersed in water? (\(\mu_{water} = 4/3\))"),
  opts(r"\(0.1^\circ\)", r"\(0.266^\circ\)", r"\(0.15^\circ\)", r"\(0.05^\circ\)"),
  ["C"],
  p("For double slit experiment",
    r"Angular width for first minima \(= \frac{\lambda}{2d} \propto \lambda\)",
    r"\(\frac{\theta}{\theta'} = \frac{\lambda}{\lambda'} = \frac{\lambda}{\left(\frac{\lambda}{\mu}\right)} = \mu\)",
    r"\(\theta' = \frac{\theta}{\mu} = \frac{0.2^\circ}{\left(\frac{4}{3}\right)} = 0.15^\circ\)"))

at(13)

q(26, "Magnetism and Matter",
  p(r"At a point A on the earth's surface of angle of dip, \(\delta = +25^\circ\). At a point B on the earth's surface the angle of dip, \(\delta = -25^\circ\). We can interpret that:"),
  opts("A and B are both located in the southern hemisphere.",
       "A and B are both located in the northern hemisphere.",
       "A is located in the southern hemisphere and B is located in the northern hemisphere.",
       "A is located in the northern hemisphere and B is located in the southern hemisphere."),
  ["D"],
  p("At point A, angle of dip is positive and earth's magnetic north pole is in southern hemisphere so angle of dip is positive in southern hemisphere",
    "A is located in southern hemisphere",
    "B is located in northern hemisphere"),
  note="Answer: Resonance gives (3); (4) is used: dip is positive in the northern hemisphere and negative in the southern (standard convention, as in the solved paper by IIT Kanpur's SATHEE).")

q(27, "Work, Energy and Power",
  p("A force F = 20 + 10y acts on a particle in y-direction where F is in Newton and y in meter. Work done by this force to move the particle from y = 0 to y = 1 m is:"),
  opts("20 J", "30 J", "5 J", "25 J"),
  ["D"],
  p(r"Work done by variable force \(= \int F\,dy\)",
    r"Work done \(= \int_{y=0}^{y=1} F\,dy = \int_0^1 (20 + 10y)\,dy = \left[20y + \frac{10}{2}y^2\right]_0^1 = 20 + \frac{10}{2} = 25\) J"))

q(28, "Mechanical Properties of Solids",
  p(r"When a block of mass M is suspended by a long wire of length L, the length of the wire becomes (L + \(\ell\)). The elastic potential energy stored in the extended wire is:"),
  opts(r"\(\frac{1}{2}MgL\)", r"\(Mg\ell\)", r"\(MgL\)", r"\(\frac{1}{2}Mg\ell\)"),
  ["D"],
  p(r"Strain = \(\frac{\ell}{L}\), stress = \(\frac{Mg}{A}\)",
    r"Energy = \(\frac{1}{2} \times\) stress \(\times\) strain \(\times\) volume",
    r"\(= \frac{1}{2} \times \frac{Mg}{A} \times \frac{\ell}{L} \times A \times L\)",
    r"\(= \frac{1}{2}Mg\ell\)"))

at(14)

q(29, "Electromagnetic Waves",
  p(r"A parallel plate capacitor of capacitance 20 \(\mu\)F is being charged by a voltage source whose potential is changing at the rate of 3 V/s. The conduction current through the connecting wires, and the displacement current through the plates of the capacitor, would be, respectively:"),
  opts("zero, zero", r"zero, 60 \(\mu\)A", r"60 \(\mu\)A, 60 \(\mu\)A", r"60 \(\mu\)A, zero"),
  ["C"],
  p(r"\(Q = CV\)",
    r"\(\frac{dQ}{dt} = i = C\frac{dV}{dt} = 20\ \mu\mathrm{F} \times \frac{3\ \mathrm{V}}{\mathrm{s}} = 60\ \mu\mathrm{A}\)",
    "For the circuit to be completed displacement current should be equal to conduction current."))

q(30, "Laws of Motion",
  p("A mass m is attached to a thin wire and whirled in a vertical circle. The wire is most likely to break when:"),
  opts(r"inclined at an angle of \(60^\circ\) from vertical", "the mass is at the highest point", "the wire is horizontal", "the mass is at the lowest point"),
  ["D"],
  p("In vertical circular motion, tension in wire will be maximum at lower most point, so the wire is most likely to break at lower most point."))

at(15)

q(31, "Current Electricity",
  p("Six similar bulbs are connected as shown in the figure with a DC source of emf E, and zero internal resistance.",
    "The ratio of power consumption by the bulbs when (i) all are glowing and (ii) in the situation when two from section A and one from section B are glowing, will be:",
    img(31, 15, (480, 395, 700, 690), "six identical bulbs in two sections A and B, three bulbs in parallel in each section, the two sections in series across a cell of emf E")),
  opts("2 : 1", "4 : 9", "9 : 4", "1 : 2"),
  ["C"],
  None,
  note="Answer: both Resonance's paper and its key give (3) 9:4, which is correct (bulbs of resistance R on a fixed emf E: all glowing, resistance 2R/3 and power 3E^2/2R; two in A and one in B, resistance 3R/2 and power 2E^2/3R; ratio 9:4). The printed solution treats the current as fixed and ends at 4/9, so it was dropped.")

at(16)

q(32, "Ray Optics and Optical Instruments",
  p("In total internal reflection when the angle of incidence is equal to the critical angle for the pair of medium in contact, what will be angle of refraction?"),
  opts(r"\(90^\circ\)", r"\(180^\circ\)", r"\(0^\circ\)", "equal to angle of incidence"),
  ["A"],
  p(img(32, 16, (170, 355, 450, 480), "a ray in medium 2 meeting the boundary with medium 1 at the critical angle c to the normal and the refracted ray r grazing along the boundary"),
    r"Angle of refraction \(90^\circ\)"))

q(33, "Ray Optics and Optical Instruments",
  p(r"Two similar thin equi-convex lenses, of focal length f each, are kept coaxially in contact with each other such that the focal length of the combination is \(F_1\). When the space between the two lens is filled with glycerin (which has the same refractive index (\(\mu = 1.5\)) as that of glass) then the equivalent focal length is \(F_2\). The ratio \(F_1 : F_2\) will be"),
  opts("3 : 4", "2 : 1", "1 : 2", "2 : 3"),
  ["C"],
  p(r"\(f_{eq} = f_1\), \(\frac{1}{f_1} = \frac{1}{f} + \frac{1}{f} = \frac{2}{f}\), \(f_1 = \frac{f}{2} = \frac{R}{2}\)",
    r"\(\frac{1}{f} = (1.5 - 1)\frac{2}{R} = \frac{1}{2} \times \frac{2}{R} = \frac{1}{R}\), so \(f = R\)",
    "With glycerin: a concave lens of glycerin is formed between the two lenses",
    r"\(\frac{1}{f'} = (\mu - 1)\left(-\frac{1}{R} - \frac{1}{R}\right) = \frac{1}{2}\left(-\frac{2}{R}\right) = \frac{-1}{R}\)",
    r"\(\frac{1}{f_2} = \frac{1}{R} - \frac{1}{R} + \frac{1}{R} = \frac{1}{R}\), \(f_2 = R\)",
    r"\(\frac{f_1}{f_2} = \frac{R/2}{R} = \frac{1}{2}\)"))

at(17)

q(34, "Moving Charges and Magnetism",
  p(r"Ionized hydrogen atoms and \(\alpha\)-particle with same momenta enters perpendicular to a constant magnetic field, B. The ratio of their radii of their paths \(r_H : r_\alpha\) will be :"),
  opts("1 : 4", "2 : 1", "1 : 2", "4 : 1"),
  ["B"],
  p(r"\(r = \frac{mv}{qB} = \frac{p}{qB} \Rightarrow r \propto \frac{1}{q}\)",
    r"\(\frac{r_H}{r_\alpha} = \frac{q_\alpha}{q_H} = \frac{2}{1} = 2 : 1\)"))

q(35, "Units and Measurement",
  p(r"In an experiment, the percentage of error occurred in the measurement of physical quantities A, B, C and D are 1%, 2%, 3% and 4% respectively. Then the maximum percentage of error in the measurement X, where \(X = \frac{A^2B^{1/2}}{C^{1/3}D^3}\), will be"),
  opts(r"10 %", r"\(\left(\frac{3}{13}\right)\%\)", "16%", r"\(-10\%\)"),
  ["C"],
  p(r"\(x = \frac{A^2B^{1/2}}{C^{1/3}D^3}\)",
    r"\(\ln x = 2\ln A + \frac{1}{2}\ln B - \frac{1}{3}\ln C - 3\ln D\)",
    "Differentiating",
    r"\(\left(\frac{dx}{x}\right)_{max} = 2\frac{dA}{A} + \frac{1}{2}\frac{dB}{B} + \frac{1}{3}\frac{dC}{C} + 3\frac{dD}{D}\)",
    r"error \(x_{max} = 2 \times 1 + \frac{2}{2} + \frac{1}{3} \times 3 + 3 \times 4 = +16\%\)"))

q(36, "Laws of Motion",
  p(r"A block of mass 10 kg in contact against the inner wall of a hollow cylindrical drum of radius 1 m. The coefficient of friction between the block and the inner wall of the cylinder is 0.1. The minimum angular velocity needed for the cylinder to keep the block stationary when the cylinder is vertical and rotating about its axis, will be (g = 10 m/s<sup>2</sup>)"),
  opts(r"\(10\pi\) rad/s", r"\(\sqrt{10}\) rad/s", r"\(\frac{10}{2\pi}\) rad/s", "10 rad/s"),
  ["D"],
  p(img(36, 18, (170, 95, 360, 335), "a vertical cylindrical drum rotating about its axis with a block on the inner wall acted on by the normal force N and friction, coefficient of friction 0.1"),
    "To keep the block stationary",
    r"\(\mu N = mg\)",
    r"\(N = \frac{mg}{\mu} = \frac{10 \times 10}{0.1} = 1000\)",
    "Block is rotating about the axis of the drum",
    r"\(\therefore\ N = m\omega^2R \Rightarrow \omega = \sqrt{\frac{N}{mR}} = \sqrt{\frac{1000}{10 \times 1}} = 10\) rad/sec"))

at(18)

q(37, "Electromagnetic Induction",
  p(r"A 800 turn coil of effective area 0.05 m<sup>2</sup> is kept perpendicular to a magnetic field \(5 \times 10^{-5}\) T. When the plane of the coil is rotated by \(90^\circ\) around any of its coplanar axis in 0.1 s, the emf induced in the coil will be :"),
  opts("0.02 V", "2 V", "0.2 V", r"\(2 \times 10^{-3}\) V"),
  ["A"],
  p(r"\(e_{induced} = \frac{-d\phi}{dt} = \frac{-\Delta\phi}{dt}\)",
    r"\(\phi_i = N(\vec{B}\cdot\vec{A}) = 800 \times 5 \times 10^{-5} \times 5 \times 10^{-2},\ \phi_f = 0\)",
    r"\(\Delta t = 0.1\) s",
    r"\(e_{induced} = -\frac{(0 - 800 \times 5 \times 10^{-5} \times 5 \times 10^{-2})}{0.1}\)",
    r"\(e_{induced} = 0.02\) V"))

q(38, "Motion in a Plane",
  p(r"Two particles A and B are moving in uniform circular motion in concentric circles of radii \(r_A\) and \(r_B\) with speed \(\upsilon_A\) and \(\upsilon_B\) respectively. Their time period of rotation is the same. The ratio of angular speed of A to that of B will be :"),
  opts("1 : 1", r"\(r_A : r_B\)", r"\(\upsilon_A : \upsilon_B\)", r"\(r_B : r_A\)"),
  ["A"],
  p(r"Time period \(T = \frac{2\pi}{\omega}\), \(\omega\) = angular speed",
    r"\(T_1 = T_2\) (given)",
    r"\(\frac{2\pi}{\omega_1} = \frac{2\pi}{\omega_2}\)",
    r"\(\omega_1 = \omega_2\)",
    r"\(\omega_1 : \omega_2 = 1 : 1\)"))

at(19)

q(39, "Mechanical Properties of Fluids",
  p(r"A soap bubble, having radius of 1 mm, is blown from a detergent solution having a surface tension of \(2.5 \times 10^{-2}\) N/m. The pressure inside the bubble equals at a point \(Z_0\) below the free surface of water in a container. Taking g = 10 m/s<sup>2</sup>, density of water = \(10^3\) kg/m<sup>3</sup>, the value of \(Z_0\) is :"),
  opts("0.5 cm", "100 cm", "10 cm", "1 cm"),
  ["D"],
  p(r"Pressure inside soap bubble \(= P_0 + \frac{4T}{R}\)",
    r"pressure at a point \(Z_0\) below surface of water \(= P_0 + \rho gZ_0\)",
    r"\(P_0\) = atmospheric pressure",
    r"\(P_0 + \frac{4T}{R} = P_0 + \rho gZ_0\)",
    r"\(\frac{4T}{R} = \rho gZ_0\)",
    r"\(Z_0 = \frac{4T}{\rho gR} = \frac{4 \times 2.5 \times 10^{-2}}{10^3 \times 10 \times 1 \times 10^{-3}}\)",
    r"\(Z_0 = 1\) cm"))

q(40, "Gravitation",
  p("A body weighs 200 N on the surface of the earth. How much will it weigh half way down to the centre of the earth ?"),
  opts("100 N", "150 N", "200 N", "250 N"),
  ["A"],
  p(r"g at a depth d \(= g\left(1 - \frac{d}{R}\right)\)",
    r"\(d = \frac{R}{2}\)",
    r"\(g' = \frac{g}{2}\)",
    r"\(w' = \frac{w}{2}\)",
    r"\(w' = 100\) N"))

at(20)

q(41, "Dual Nature of Radiation and Matter",
  p(r"An electron is accelerated through a potential difference of 10,000 V. Its de Broglie wavelength is, (nearly) : (\(m_e = 9 \times 10^{-31}\) kg)"),
  opts("12.2 nm", r"\(12.2 \times 10^{-13}\) m", r"\(12.2 \times 10^{-12}\) m", r"\(12.2 \times 10^{-14}\) m"),
  ["C"],
  p(r"de Broglie wave length of electron \((\lambda_e) = \frac{12.27}{\sqrt{V}}\) \(\mathrm{\AA}\)",
    "V = accelerating voltage",
    r"\(\lambda_e = \frac{12.27}{\sqrt{10000}} \times 10^{-10}\) m",
    r"\(\lambda_e = 12.2 \times 10^{-12}\) m"))

q(42, "Electric Charges and Fields",
  p(r"Two parallel infinite line charges with linear charge densities \(+\lambda\) C/m and \(-\lambda\) C/m are placed at a distance of 2R in free space. What is the electric field mid-way between the two line charges ?"),
  opts(r"\(\frac{\lambda}{2\pi\varepsilon_0R}\) N/C", "zero", r"\(\frac{2\lambda}{\pi\varepsilon_0R}\) N/C", r"\(\frac{\lambda}{\pi\varepsilon_0R}\) N/C"),
  ["D"],
  p(r"\(\vec{E}\) due to infinite line charge \(= \frac{2k\lambda}{R}\)",
    img(42, 20, (170, 1090, 360, 1390), "two parallel infinite line charges, +lambda on the left and -lambda on the right, a distance 2R apart, with the mid-point R from each"),
    r"\(\lambda\) = charge density",
    r"\(\vec{E} = \vec{E}_1 + \vec{E}_2 = \frac{2k\lambda}{R} + \frac{2k\lambda}{R} = \frac{\lambda}{\pi\varepsilon_0R}\) N/C"))

at(21)

q(43, "Kinetic Theory",
  p("Increase in temperature of a gas filled in a container would lead to :"),
  opts("decrease in intermolecular distance", "increase in its mass", "increase in its kinetic energy", "decrease in its pressure"),
  ["C"],
  p(r"KE \(\propto\) Temp",
    "i.e. increasing temperature, increases KE of gas filled in container"))

q(44, "Laws of Motion",
  p(r"A particle moving with velocity \(\vec{V}\) is acted by the three forces shown by the vector triangle PQR. The velocity of the particle will :",
    img(44, 21, (470, 420, 720, 655), "a vector triangle PQR with a right angle at R: the vector from R to P, the vector from P to Q and the vector from Q to R")),
  opts(r"change according to the smallest force \(\overrightarrow{QR}\)", "increase", "decrease", "remain constant"),
  ["D"],
  p("Net force on the particle is zero",
    r"\(\therefore\ \vec{a} = 0\)",
    r"\(\vec{v}\) = remains constant"))

q(45, "System of Particles and Rotational Motion",
  p("A disc of radius 2 m and mass 100 kg rolls on a horizontal floor. Its centre of mass has speed of 20 cm/s. How much work is needed to stop it ?"),
  opts("1 J", "3 J", "30 kJ", "2 J"),
  ["B"],
  p(r"work done = \(\Delta\)KE",
    r"\((KE)_i = \frac{1}{2}I\omega^2 + \frac{1}{2}mv^2 = \frac{3}{4}mv^2\)",
    r"\(= \frac{3}{4} \times 100 \times (20 \times 10^{-2})^2 = \frac{3}{4} \times 100 \times 400 \times 10^{-4} = 3\) J"))

paper.save()
