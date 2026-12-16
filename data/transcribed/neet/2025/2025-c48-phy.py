"""NEET (UG) 2025, code 48, Physics (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-c48-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Electromagnetic Waves",
  p(r"A parallel plate capacitor made of circular plates is being charged such that the surface charge density on its plates is increasing at a constant rate with time. The magnetic field arising due to displacement current is:"),
  opts("non-zero every where with maximum at the imaginary cylindrical surface connecting peripheries of the plates",
       "zero between the plates and non-zero outside",
       "zero at all places",
       "constant between the plates and zero outside the plates"),
  ["A"],
  p(img(1, 2, (170, 425, 560, 600), "a parallel plate capacitor with plates carrying +sigma and -sigma, the conduction current i_C = dq/dt in the wires and the displacement current i_D between the plates"),
    r"\(i_D = i_C = \frac{dq}{dt}\) = constant",
    "The induced magnetic field is maximum at the surface (at r = R)",
    img(1, 2, (170, 680, 440, 965), "graph of B against r: B rises linearly inside the plate radius to a maximum of mu0 i_D / (2 pi R) at r = R and then falls off outside")))

q(2, "Electric Charges and Fields",
  p(r"An electric dipole with dipole moment \(5 \times 10^{-6}\) Cm is aligned with the direction of a uniform electric field of magnitude \(4 \times 10^5\) N/C. The dipole is then rotated through an angle of \(60^\circ\) with respect to the electric field. The change in the potential energy of the dipole is :"),
  opts("1.2 J", "1.5 J", "0.8 J", "1.0 J"),
  ["D"],
  p(r"\(\Delta U = U_f - U_i = (-pE\cos 60^\circ) - (-pE\cos 0^\circ)\)",
    r"\(\Delta U = \frac{PE}{2} = \frac{(5 \times 10^{-6})(4 \times 10^5)}{2} = 1\) J"))

at(3)

q(3, "Laws of Motion",
  p(r"A ball of mass 0.5 kg is dropped from a height of 40 m. The ball hits the ground and rises to a height of 10 m. The impulse imparted to the ball during its collision with the ground is (Take g = 9.8 m/s<sup>2</sup>)"),
  opts("0", "84 NS", "21 NS", "7 NS"),
  ["C"],
  p(img(3, 3, (170, 245, 375, 350), "a ball of momentum mV1 directed down just before hitting the ground and mV2 directed up just after"),
    r"\(V_1 = \sqrt{2gh_1} = \sqrt{2 \times 9.8 \times 40} = 28\) m/sec",
    r"\(V_2 = \sqrt{2gh_2} = \sqrt{2 \times 9.8 \times 10} = 14\) m/sec",
    r"\(J = \Delta p = \vec{p}_f - \vec{p}_i\)",
    r"\(J = \Delta p = (+mV_2) - (-mV_1) = m(V_1 + V_2) = (0.5)(28 + 14)\)",
    "J = 21 N.sec."))

q(4, "Wave Optics",
  p(r"The intensity of transmitted light when a polaroid sheet, placed between two crossed polaroid's at \(22.5^\circ\) from the polarization axis of one of the polaroid, is (\(I_0\) is the intensity of polarised light after passing through the first polaroid):"),
  opts(r"\(\frac{I_0}{8}\)", r"\(\frac{I_0}{16}\)", r"\(\frac{I_0}{2}\)", r"\(\frac{I_0}{4}\)"),
  ["A"],
  p(img(4, 3, (170, 755, 700, 905), "unpolarised light passing through three polaroids, the middle one at angle theta to the first and 90 degrees minus theta to the third"),
    r"\(I_0 \rightarrow I_0\cos^2\theta \rightarrow I_0\cos^2\theta\cos^2(90 - \theta)\)",
    r"\(I_f = I_0\cos^2\theta\sin^2\theta = I_0(\sin\theta\cos\theta)^2 = I_0\left(\frac{\sin 2\theta}{2}\right)^2\)",
    r"\(I_f = \frac{I_0}{4}\sin^2(2 \times 22.5^\circ) = \frac{I_0}{4}\sin^2 45^\circ = \frac{I_0}{8}\)"))

q(5, "Work, Energy and Power",
  p(r"The kinetic energies of two similar cars A and B are 100 J and 225 J respectively. On applying breaks, car A stops after 1000 m and car B stops after 1500 m. If \(F_A\) and \(F_B\) are the forces applied by the breaks on cars A and B, respectively, then the ratio \(F_A/F_B\) is"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(\frac{2}{3}\)"),
  ["D"],
  p("According to work energy theorem",
    r"\(W_{all} = KE_f - KE_i\)",
    r"\(-(F)(x) = 0 - KE \Rightarrow F = \frac{KE}{x}\)",
    r"\(F_A = \frac{KE_1}{x_1}, F_B = \frac{KE_2}{x_2}\)",
    r"\(\frac{F_A}{F_B} = \left(\frac{KE_1}{KE_2}\right)\left(\frac{x_2}{x_1}\right) = \left(\frac{100}{225}\right)\left(\frac{1500}{1000}\right) = \frac{2}{3}\)"))

at(4)

q(6, "Current Electricity",
  p("The current passing through the battery in the given circuit, is :",
    img(6, 4, (435, 450, 770, 725), "a circuit with a 5 ohm resistor from A to B' and 2.5 ohm resistor from B' to C, a 6 ohm diagonal, 3 ohm and 1.5 ohm resistors along the bottom, a 1.5 ohm and a 5.5 ohm resistor in the outer loop and a 5 V battery in series with a 1/3 ohm resistor")),
  opts("2.5 A", "15 A", "2.0 A", "0.5 A"),
  ["D"],
  p(img(6, 4, (200, 815, 730, 1140), "the redrawn circuit: a Wheatstone-type block of 5, 2.5, 6, 3 and 1.5 ohm resistors in series with the 1.5 ohm resistor, the 5.5 ohm resistor and the 5 V battery with its 1/3 ohm resistor"),
    r"\(\frac{1}{R_{eq}} = \frac{1}{8} + \frac{1}{4} \Rightarrow R_{eq} = \frac{8}{3}\ \Omega\)",
    r"\(R_{net} = \frac{1}{3} + \frac{8}{3} + 1.5 + 5.5 = 10\ \Omega\)",
    r"\(i = \frac{emf}{R_{net}} = \frac{5}{10} = 0.5\) A"))

at(5)

q(7, "Thermal Properties of Matter",
  p(r"Three identical heat conducting rods are connected in series as shown in the figure. The rods on the sides have thermal conductivity 2K while that in the middle has thermal conductivity K. The left end of the combination is maintained at temperature 3T and the right end at T. In steady state, temperature at the left junction is \(T_1\) and that at the right junction is \(T_2\). The ratio \(T_1/T_2\) is",
    img(7, 5, (440, 250, 745, 360), "three rods in series between walls at 3T on the left and T on the right, with conductivities 2K, K and 2K, and junction temperatures T1 and T2")),
  opts(r"\(\frac{5}{3}\)", r"\(\frac{5}{4}\)", r"\(\frac{3}{2}\)", r"\(\frac{4}{3}\)"),
  ["A"],
  None,
  note="Answer corrected to option 1 (5/3), as in Resonance's answer key; the paper printed (4) 4/3 with working that equates the heat currents with the wrong resistances (rods R, 2R, R carry T/2R, so T1 = 5T/2, T2 = 3T/2). Source solution dropped.")

at(6)

q(8, "Oscillations",
  p(r"In an oscillating spring mass system, a spring is connected to a box filled with sand. As the box oscillates, sand leaks slowly out of the box vertically so that the average frequency \(\omega(t)\) and average amplitude A(t) of the system change with time t. Which one of the following options schematically depicts these changes correctly ?"),
  opts(img(8, 6, (170, 240, 455, 388), "option 1: omega(t) rising and levelling off, and A(t) rising and levelling off, both against t"),
       img(8, 6, (600, 235, 885, 388), "option 2: omega(t) falling and levelling off, and A(t) falling and levelling off, both against t"),
       img(8, 6, (170, 395, 455, 540), "option 3: omega(t) rising and levelling off, and A(t) constant, both against t"),
       img(8, 6, (600, 395, 885, 540), "option 4: omega(t) rising and levelling off, and A(t) falling and levelling off, both against t")),
  ["D"],
  p(r"\(\omega_n = \sqrt{\frac{k}{m}}\), Since m is decreasing, its frequency will increase",
    r"Since the sand will take away some energy so the total energy \(TE = \frac{1}{2}KA^2\) of the system will decrease, so the amplitude will also decrease. so Answer should be (4)"))

q(9, "Electromagnetic Induction",
  p(r"AB is a part of an electric circuit (see figure). The potential difference \(V_A - V_B\), at the instant when current I = 2A and is increasing at a rate of 1 amp/second is :",
    img(9, 6, (395, 815, 800, 890), "a part of a circuit from A to B: an inductor, then a 5 V battery, then a 2 ohm resistor, with current i flowing from A towards B")),
  opts("9 volt", "10 volt", "5 volt", "6 volt"),
  ["B"],
  p(img(9, 6, (190, 990, 830, 1120), "the same circuit with the inductor marked L = 1 Henry, emf = L di/dt, the 5 volt battery and the 2 ohm resistor, between A and B"),
    r"\(V_A - V_B = +L\frac{di}{dt} + 5 + iR\)",
    r"\(V_A - V_B = +(1)(+1) + 5 + (2)(2) = 10\) volt"))

q(10, "Atoms",
  p(r"A particle of mass m is moving around the origin with a constant force F pulling it towards the origin. If Bohr model is used to describe its motion, the radius r of the n<sup>th</sup> orbit and the particle's speed v in the orbit depend on n as"),
  opts(r"\(r \propto n^{2/3}\); \(v \propto n^{1/3}\)", r"\(r \propto n^{4/3}\); \(v \propto n^{-1/3}\)",
       r"\(r \propto n^{1/3}\); \(v \propto n^{1/3}\)", r"\(r \propto n^{2/3}\); \(v \propto n^{2/3}\)"),
  ["A"],
  p(r"\(\frac{mv^2}{r} = F\) and \(mvr = \frac{nh}{2\pi}\)",
    r"multiplying, \(V^3 \propto n \Rightarrow V \propto n^{1/3}\)",
    r"\(m(n^{1/3})r \propto n \Rightarrow r \propto n^{2/3}\)"))

at(7)

q(11, "Motion in a Straight Line",
  p(r"In some appropriate units, time (t) and position (x) relation of a moving particle is given \(t = x^2 + x\). The acceleration of the particle"),
  opts(r"\(+\frac{2}{(x+1)^3}\)", r"\(+\frac{2}{2x+1}\)", r"\(-\frac{2}{(x+2)^3}\)", r"\(-\frac{2}{(2x+1)^3}\)"),
  ["D"],
  p(r"\(t = x^2 + x\)",
    r"\(\frac{dt}{dx} = (2x+1) \Rightarrow \frac{dx}{dt} = \frac{1}{(2x+1)}\)",
    r"\(a = v\frac{dv}{dx} = -\left(\frac{1}{(2x+1)}\right)\left(\frac{1}{(2x+1)^2}\right) \times 2\)",
    r"\(a = -\frac{2}{(2x+1)^3}\)"))

q(12, "Moving Charges and Magnetism",
  p(r"A model for quantized motion of an e in a uniform magnetic field B sates that the flux passing through the orbit of the electron is n(h/e) where n is an integer, h is Planck's constant and e is the magnitude of electron's charge. According to the model, the magnetic moment of an electron in its lowest energy state will be (m is the mass of the electron)"),
  opts(r"\(\frac{heB}{\pi m}\)", r"\(\frac{heB}{2\pi m}\)", r"\(\frac{he}{\pi m}\)", r"\(\frac{he}{2\pi m}\)"),
  ["D"],
  p(r"\(B(\pi r^2) = \frac{nh}{e} \Rightarrow \left(r^2 = \frac{nh}{eB\pi}\right)\) where \(r = \frac{mv}{qB} \Rightarrow v = \frac{qBr}{m}\)",
    r"\(M = Ni_a\ (i)\left(\frac{q}{T}\right)\pi r^2 = \frac{e}{2\pi r/v} \times \pi r^2 = \frac{evr}{2}\)",
    r"\(M = \frac{(e)\left(\frac{qBr}{m}\right)r}{2} = \frac{e^2B}{2m}r^2 = \left(\frac{e^2B}{2m}\right)\left(\frac{nh}{eB\pi}\right)\)",
    r"\(M = \frac{n(he)}{2\pi m}\), \(M_1 = \frac{(1)eh}{2\pi m}\)"))

q(13, "Ray Optics and Optical Instruments",
  p("A microscope has an objective of focal length 2 cm, eyepiece of focal length 4 cm and the tube length of 40 cm. If the distance of distinct vision of eye is 25 cm, the magnification in the microscope is"),
  opts("150", "250", "100", "125"),
  ["D"],
  p(r"\(M = -\frac{L}{f_0}\frac{D}{f_e}\)",
    r"\(= \frac{40}{2} \times \frac{25}{4} = 125\)"))

at(8)

q(14, "Laws of Motion",
  p(r"There are two inclined surfaces of equal length (L) and same angle of inclination \(45^\circ\) with the horizontal. One of them is rough and the other is perfectly smooth. A given body takes 2 times as much time to slide down on rough surface than on the smooth surface. The coefficient of kinetic friction (\(\mu_k\)) between the object and the rough surface is close to"),
  opts("0.5", "0.75", "0.25", "0.40"),
  ["B"],
  p(r"\(2t_{smooth} = t_{Rough}\)",
    r"\(2\sqrt{\frac{2L}{g\sin\theta}} = \sqrt{\frac{2L}{g\sin\theta - \mu g\cos\theta}}\)",
    "square both side",
    r"\(4\sin\theta - 4\mu\cos\theta = \sin\theta\)",
    r"\(\sin\theta = \cos\theta = \frac{1}{\sqrt{2}}\), \(\theta = 45^\circ\)",
    r"\(4 - 4\mu = 1\)",
    r"\(3 = 4\mu\)",
    r"\(\mu = \frac{3}{4} = 0.75\)"))

q(15, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A full wave rectifier circuit with diodes (\(D_1\)) and (\(D_2\)) is shown in the figure. If input supply voltage \(V_{in} = 220\sin(100\,\pi t)\) volt, then at t = 15 m/sec",
    img(15, 8, (300, 625, 880, 880), "a full wave rectifier: an AC source V_in on the primary of a centre-tapped transformer, diode D1 on the upper end of the secondary and D2 on the lower half, with load resistance R_L across the output")),
  opts(r"\(D_1\) and \(D_2\) both are forward biased", r"\(D_1\) and \(D_2\) both are reverse biased",
       r"\(D_1\) is forward biased, \(D_2\) is reverse biased", r"\(D_1\) is reverse biased, \(D_2\) is forward"),
  ["D"],
  p(r"\(\omega = 100\pi\)",
    "f = 50",
    r"\(T = \frac{1}{50} = \frac{1000}{50}\) ms = 20 ms",
    "t = 15 m/s",
    img(15, 8, (170, 1130, 440, 1295), "one cycle of a sine wave marked in ms: positive from 0 to 10 ms with a peak at 5, negative from 10 to 20 ms with a trough at 15"),
    r"\(D_1\) \(R_B\) (reverse biased)",
    r"\(D_2\) \(F_B\) (forward biased)"))

at(9)

q(16, "System of Particles and Rotational Motion",
  p(r"A uniform rod of mass 20 kg and length 5m leans against a smooth vertical all making an angle of \(60^\circ\) with it. The other end rests on a rough horizontal floor. The friction force that the floor exerts on the rod is (take g = 10 m/s<sup>2</sup>)"),
  opts("200 N", r"\(200\sqrt{3}\) N", "100 N", r"\(100\sqrt{3}\) N"),
  ["D"],
  p(img(16, 9, (165, 260, 480, 490), "a uniform rod leaning on a smooth vertical wall at 60 degrees to the wall, with the wall's normal force N2, its weight 20g, the floor's normal force N1 and friction f, and point P at the intersection of the lines of N1 and N2"),
    r"\(\tau_P = 0\)",
    r"\(f(5\cos 60^\circ) = \frac{20g(5\sin 60^\circ)}{2}\)",
    r"\(f = 10g\tan 60^\circ\)",
    r"\(= 100\sqrt{3}\)"))

q(17, "Electric Charges and Fields",
  p("Two identical charged conducting spheres A and B have their centres separated by a certain distance. Charge on each sphere is q and the force of repulsion between them is F. A third identical uncharged conducting sphere is brought in contact with sphere A first and then with B and finally removed from both. New force of repulsion between spheres A and B (Radii of A and B are negligible compared to the distance of separation so that for calculating force between them they can be considered as point charge s) is best given as:"),
  opts(r"\(\frac{F}{2}\)", r"\(\frac{3F}{8}\)", r"\(\frac{3F}{5}\)", r"\(\frac{2F}{3}\)"),
  ["B"],
  p(r"Initially \(F = \frac{kq^2}{r^2}\). After contact with the third sphere, A has charge \(\frac{q}{2}\) and B has charge \(\frac{3q}{4}\).",
    r"\(F' = \frac{K\frac{q}{2}\frac{3q}{4}}{r^2} = \frac{3}{8}\frac{kq^2}{r^2} = \frac{3}{8}F\)"))

at(10)

q(18, "Motion in a Straight Line",
  p(r"Two cities X and Y are connected by a regular bus services with a bus leaving in either direction every T min. A girl is driving scooty with a speed of 60 km/h in the direction X to Y notices that a bus goes past her every 30 minutes in the direction of her motion, and every 10 minutes in the opposite direction. Choose the correct option for the period T of the bus service and the speed (assumed constant) of the buses."),
  opts("10 min, 90 km/h", "15 min, 120 km/h", "9 min, 40 km/h", "25 min, 100 km/h"),
  ["B"],
  p(img(18, 10, (170, 335, 530, 430), "buses spaced a distance d = VT apart, with the girl moving at 60 km/h; relative speeds V - 60 for buses in her direction and V + 60 for buses in the opposite direction"),
    r"\((V - 60)30 = (V + 60)10\)",
    r"\(3V - 180 = V + 60\)",
    r"\(2V = 240\)",
    r"\(V = 120\) km/h",
    r"\(d = (120 - 60)\frac{1}{2} = 30\) km",
    r"\(t = \frac{d}{V} = \frac{30\ \text{km}}{120\ \text{km/h}} = \frac{1}{4}\) h \(= \frac{60}{4} = 15\) min"))

q(19, "Kinetic Theory",
  p(r"A container has two chambers of volumes \(V_1\) = 2 litres \(V_2\) = 3 litres separated by a partition made of a thermal insulator. The chambers contains \(n_1\) = 5 and \(n_2\) = 4 moles of ideal gas at pressures \(P_1\) = 1 atm and \(P_2\) = 2 atm. respectively. When the partition is removed, the mixture attains an equilibrium pressure of :"),
  opts("1.4 atm", "1.8 atm", "1.3 atm", "1.6 atm"),
  ["D"],
  p(r"\(\frac{P_1V_1 + P_2V_2}{V_1 + V_2}\)",
    r"\(= \frac{1 \times 2 + 2 \times 3}{3 + 2}\)",
    r"\(= \frac{8}{5} = 1.6\) atm"))

q(20, "Dual Nature of Radiation and Matter",
  p("De-Broglie wavelength of an electron orbiting in the n= 2 state of hydrogen atom is close to (Given Bohr radius = 0.052 nm)"),
  opts("1.67 nm", "2.67 nm", "0.067 nm", "0.67 nm"),
  ["D"],
  p(r"\(2\pi r = n\lambda_D\)",
    r"\(\lambda_D = \frac{2\pi r}{n}\)",
    "n = 2",
    r"\(= \pi r_2\)",
    r"\(= \pi\left(\frac{n^2}{1}\right) r_0\)",
    r"\(= \pi\left(\frac{4}{1}\right)(0.52)\)",
    r"\(= 3.14 \times 2\)",
    r"\(= 6.28\ \text{\AA}\)",
    "= 0.628 nm"),
  note="Source working has several typos (g for n, h for n) and its arithmetic gives 0.628 nm, not exactly an option; the printed answer (4) 0.67 nm is the closest option and agrees with the key.")

at(11)

q(21, "Alternating Current",
  p(r"To an ac power supply of 220 V at 50 Hz, a resistor of \(20\Omega\), a capacitor of reactance \(25\ \Omega\) and an inductor of reactance \(45\ \Omega\) are connected in series. The corresponding current in the circuit and the phase angle between the current and the voltage is, respectively"),
  opts(r"15.6 A and \(30^\circ\)", r"15.6 A and \(45^\circ\)", r"7.8 A and \(30^\circ\)", r"7.8 A and \(45^\circ\)"),
  ["D"],
  p(r"\(X_C = 25\)",
    r"\(X_L = 45\)",
    "R = 20",
    r"\(\tan\phi = \frac{X_L - X_C}{R} = \frac{45 - 25}{20} = \frac{20}{20} = 1\)",
    r"\(\phi = 45^\circ\)",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2}\)",
    r"\(Z = 20\sqrt{2}\)",
    r"\(I = \frac{V_{rms}}{Z} = \frac{220}{20\sqrt{2}} = \frac{11}{\sqrt{2}} = 11 \times 0.7 \approx 7.8\)"))

q(22, "Dual Nature of Radiation and Matter",
  p("Which of the following options represent the variation of photoelectric current with property of light shown on the axis?",
    img(22, 11, (170, 920, 950, 1285), "four graphs of photoelectric current: (A) a straight line rising from the origin against intensity of light; (B) a horizontal line against intensity of light; (C) a straight line rising from the origin against frequency of light; (D) a straight line rising from a point on the frequency axis (threshold) against frequency of light")),
  opts("A and D", "B and D", "A only", "A and C"),
  ["C"],
  None,
  note="Answer corrected to option 3 (A only), as in Resonance's answer key; the paper printed (1) A and D. Photoelectric current rises with intensity but does not depend on frequency above the threshold.")

at(12)

q(23, "Waves",
  p("A pipe open at both ends has fundamental frequency f in air. The pipe is now dipped vertically in a water drum to half of its length. The fundamental frequency of the air column is now equal to :"),
  opts(r"\(\frac{3f}{2}\)", "2f", r"\(\frac{f}{2}\)", "f"),
  ["D"],
  None,
  note="Answer corrected to option 4 (f), as in Resonance's answer key; the paper printed (2) 2f, treating the dipped pipe as open at both ends. Closed at the water end with length l/2: f' = v/(4 x l/2) = f. Source solution dropped.")

q(24, "Oscillations",
  p(r"Two identical point masses P and Q, suspended from two separate massless springs of spring constants \(k_1\) and \(k_2\). respectively, oscillate vertically. If their maximum speed are the same, the ratio (\(A_Q/A_P\)) of the amplitude \(A_Q\) of mass Q to the amplitude \(A_P\) of mass P is :"),
  opts(r"\(\sqrt{\frac{k_2}{k_1}}\)", r"\(\sqrt{\frac{k_1}{k_2}}\)", r"\(\frac{k_2}{k_1}\)", r"\(\frac{k_1}{k_2}\)"),
  ["B"],
  p(r"\(A_P\sqrt{\frac{k_1}{m}} = A_Q\sqrt{\frac{k_2}{m}}\)",
    r"\(\frac{A_Q}{A_P} = \sqrt{\frac{k_1}{k_2}}\)"),
  note="Answer corrected to option 2, as in Resonance's answer key; the paper printed (1) and inverted the last line of its working (corrected here).")

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The output (Y) of the given logic implementation is similar to the output of an/a_______ gate.",
    img(25, 12, (350, 775, 830, 925), "logic circuit: inputs A and B feed a NOR gate, inputs B and A feed a NAND gate, and the outputs of the two gates feed an AND gate with output Y")),
  opts("OR", "NOR", "AND", "NAND"),
  ["B"],
  p(r"\(\overline{(A + B)} \cdot \overline{(A \cdot B)} = \) NOR",
    img(25, 12, (170, 1015, 560, 1175, ), "truth table with columns A, B, NOR(A+B), NAND(A.B) and the final output: the output is 1 only for A = B = 0")))

q(26, "Kinetic Theory",
  p(r"An oxygen cylinder of volume 30 litre has 18.20 moles of oxygen. After some oxygen is withdrawn form the cylinder, its gauge pressure drops to 11 atmospheric pressure at temperature \(27^\circ\)C. The mass of the oxygen withdrawn from the cylinder is nearly equal to :",
    r"[Given, \(R = \frac{100}{12}\) J mol<sup>&minus;1</sup>K<sup>&minus;1</sup>, and molecular mass of \(\mathrm{O_2}\) = 32, 1 atm pressure = \(1.01 \times 10^5\) N/m]"),
  opts("0.116 kg", "0.156 kg", "0.125 kg", "0.144 kg"),
  ["A"],
  None,
  note="Answer corrected to option 1 (0.116 kg), as in Resonance's answer key; the paper printed (2) using 11 atm as the absolute pressure. Gauge 11 atm is 12 atm absolute: n' = 14.54 mol, 3.66 mol withdrawn = 0.117 kg. Source solution dropped.")

at(13)

q(27, "Ray Optics and Optical Instruments",
  p("In a certain camera, a combination of four similar thin convex lenses are arranged axially in contact, Then the power of the combination and the total magnification in comparison to the power (p) and magnification (m) for each lens will be, respectively-"),
  opts(r"4P and \(m^4\)", r"\(P^4\) and \(m^4\)", "4P and 4m", r"\(P^4\) and 4m"),
  ["A"],
  p("Four lenses each of power P are in contact.",
    "Combination P + P + P + P = 4P",
    r"\(m = m_1 m_2 m_3 m_4 = m^4\)",
    r"\(m_1 = m_2 = m_3 = m_4 = m\)",
    r"\(\Rightarrow 4P\) and \(m^4\)"))

q(28, "Thermodynamics",
  p(r"Two gases A and B are filled at the same pressure in separate cylinders with movable piston of radius \(r_A\) and \(r_B\), respectively, On supplying and equal amount of heat to both the systems reversibly under constant pressure, the pistons of gas A and B are displaced by 16 cm and 9 cm respectively. If the change in their internal energy is the same, then the ratio \(\frac{r_A}{r_B}\) is equal to"),
  opts(r"\(\frac{2}{\sqrt{3}}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{4}{3}\)", r"\(\frac{3}{4}\)"),
  ["D"],
  p(r"\(\Delta U_1 = \Delta U_2\)",
    r"\(n_1R\Delta T_1 = n_2R\Delta T_2\)",
    r"\(P\Delta V_1 = P\Delta V_2\)",
    r"\(A_1\Delta X_1 = A_2\Delta X_2\)",
    r"\(\pi r_A^2 (16) = \pi r_B^2 (9)\)",
    r"\(\frac{r_A}{r_B} = \sqrt{\frac{9}{16}} = \frac{3}{4}\)"))

at(14)

q(29, "Mechanical Properties of Fluids",
  p(r"A balloon is made of a material of surface tension S and its inflation outlet (from where gas is filled in it) has small area A. It is filled with a gas of density \(\rho\) and takes a spherical shape of radius R, When the gas is allowed to flow freely out of it, its radius r changes form R to 0 (zero) in time T, If the speed v(r) of gas coming out of the balloon depends on r as \(r^a\) and \(T \propto S^\alpha A^\beta \rho^\gamma R^\delta\) then"),
  opts(r"\(a = -\frac{1}{2}, \alpha = -\frac{1}{2}, \beta = -1, \gamma = \frac{1}{2}, \delta = \frac{7}{2}\)",
       r"\(a = \frac{1}{2}, \alpha = \frac{1}{2}, \beta = -\frac{1}{2}, \gamma = -\frac{1}{2}, \delta = \frac{7}{2}\)",
       r"\(a = \frac{1}{2}, \alpha = \frac{1}{2}, \beta = -1, \gamma = +1, \delta = \frac{3}{2}\)",
       r"\(a = -\frac{1}{2}, \alpha = -\frac{1}{2}, \beta = -1, \gamma = -\frac{1}{2}, \delta = \frac{5}{2}\)"),
  ["A"],
  p("(i)",
    img(29, 14, (185, 517, 420, 608), "a spherical balloon at pressure P0 + 2T/r with gas flowing out through a small outlet at speed v into pressure P0"),
    "Applying Bernoulli's equation between just inside and just outside:-",
    r"\(P_1 + \frac{1}{2}\rho V_1^2 = P_2 + \frac{1}{2}\rho V_2^2\)",
    r"\(\left(P_0 + \frac{2T}{r}\right) + 0 = P_0 + \frac{1}{2}\rho V^2\)",
    r"\(\frac{1}{2}\rho V^2 = \frac{2T}{r} \Rightarrow V \propto r^{-\frac{1}{2}} \Rightarrow a = -\frac{1}{2}\)",
    r"(ii) \(T = \) (some number) \(S^\alpha A^\beta \rho^\gamma R^\delta\)",
    r"\(M^0L^0T^1 = (M^1T^{-2})^\alpha (L^2)^\beta \left(\frac{M}{L^3}\right)^\gamma (L)^\delta\)",
    r"\(\alpha + \gamma = 0,\ 2\beta - 3\gamma + \delta = 0,\ -2\alpha = 1\)",
    r"\(\Rightarrow \alpha = -\frac{1}{2},\ \gamma = \frac{1}{2},\ 2\beta + \delta = \frac{3}{2}\)",
    r"In option (2), \(\beta = -1,\ \delta = \frac{7}{2}\) satisfy this equation, so the correct answer will be (2)"),
  note="The printed answer is (1) and matches the key. The last line of the printed working says option (2), but the values it quotes (beta = -1, delta = 7/2) are those of option (1), so that line is a typo.")

q(30, "Work, Energy and Power",
  p(r"A bob of heavy mass m is suspended by a light string of length l, the bob is given a horizontal velocity \(v_0\) as shown in figure. If the string gets slack at some point P making an angel q from the horizontal the ratio of the speed v of the bob at point P to its initial speed \(v_0\) is ;",
    img(30, 14, (510, 1115, 700, 1295), "a bob of mass m at the bottom of a circle of radius l centred at O, given horizontal velocity v0, and a point P on the circle where the radius makes angle theta with the horizontal")),
  opts(r"\(\left(\frac{\cos\theta}{2 + 3\sin\theta}\right)^{\frac{1}{2}}\)", r"\(\left(\frac{\sin\theta}{2 + 3\sin\theta}\right)^{\frac{1}{2}}\)",
       r"\((\sin\theta)^{\frac{1}{2}}\)", r"\(\left(\frac{1}{2 + 3\sin\theta}\right)^{\frac{1}{2}}\)"),
  ["B"],
  p(r"\(\frac{mv^2}{l} = mg\sin\theta\)",
    r"\(V^2 = V_0^2 - 2g(l + l\sin\theta)\)",
    r"\(V^2 = V_0^2 - 2gl(1 + \sin\theta)\) ______ (i)",
    r"\(gl\sin\theta = V_0^2 - 2gl(1 + \sin\theta)\)",
    r"\(V_0^2 = gl(2 + 3\sin\theta)\)",
    r"\(V^2 = gl\sin\theta\)",
    r"\(\frac{V}{V_0} = \left(\frac{\sin\theta}{2 + 3\sin\theta}\right)^{\frac{1}{2}}\)"))

at(15)

q(31, "Units and Measurement",
  p(r"A physical quantity P is related to four observation a, b, c and d as follows:",
    r"\(P = a^3b^2 / c\sqrt{d}\)",
    "The percentage errors of measurement in a, b, c and d are 1%, 3%, 2% and 4% respectively. The percentage error in the quantity P is"),
  opts("13 %", "15%", "10%", "2%"),
  ["A"],
  p(r"\(p = \frac{a^3b^2}{c\sqrt{d}} \Rightarrow \frac{\Delta P}{P} \times 100 = \frac{3\Delta a}{a} \times 100 + \frac{2\Delta b}{b} \times 100 + \frac{\Delta c}{c} \times 100 + \frac{1}{2}\frac{\Delta d}{d} \times 100\)",
    r"\(\frac{\Delta P}{P}\% = 3 \times 1 + 2 \times 3 + 2 + \frac{1}{2} \times 4\)",
    r"\(\Rightarrow 3 + 6 + 2 + 2 \Rightarrow 13\%\)"))

q(32, "System of Particles and Rotational Motion",
  p("The sun rotates around its centre once in 27 day. What will be the period of revolution if the Sun were to expand to twice its present radius without any external influence? Assume the sun to be a sphere of uniform density."),
  opts("115 days", "108 days", "100 days", "105 days"),
  ["B"],
  p(r"\(I_1\omega_1 = I_2\omega_2\)",
    r"\(I_1\omega_1 = 4I_1\omega_2\)",
    r"\(\frac{\omega_1}{\omega_2} = 4\)",
    r"\(\frac{T_1}{T_2} = \frac{1}{4}\)",
    r"\(T_2 = 4T_1\)",
    r"\(= 27 \times 4\)",
    "= 108 day"))

at(16)

q(33, "Gravitation",
  p("The radius of Martian orbit around the Sun is about 4 times the radius of the orbit of Mercury. The Martian year is 687 Earth days. Then which of the following is the length of"),
  opts("172 earth days", "124 earth days", "88 earth days", "225 earth days"),
  ["C"],
  p(r"\(T^2 \propto r^3\)",
    r"\(\frac{T_{MC}}{T_{Mr}} = \left(\frac{1}{4}\right)^{3/2}\)",
    r"\(\frac{T_{MC}}{T_{Mr}} = \frac{1}{8},\ T_{MC} = \frac{T_{Mr}}{8}\)",
    r"\(= \frac{687}{8}\) earth days = 86 earth days (approximate)"),
  status="NEEDS_REVIEW",
  note="The question is cut off in the source (\"... is the length of\" with no object); from the working it asks for the length of Mercury's year. The working gives about 86 days and the answer (3) 88 days is the nearest option; the printed answer matches the key.")

q(34, "Current Electricity",
  p("A wire of resistance R is cut into 8 equal pieces. From these pieces two equivalent resistance are made by adding four of these together in parallel. Then these two sets are added in series. The net effective resistance of the combination is"),
  opts(r"\(\frac{R}{16}\)", r"\(\frac{R}{8}\)", r"\(\frac{R}{64}\)", r"\(\frac{R}{32}\)"),
  ["A"],
  p(r"Each piece has resistance \(R/8\).",
    img(34, 16, (170, 810, 600, 975), "two groups of four R/8 resistors, the four in each group connected in parallel and the two groups connected in series"),
    r"\(\frac{R}{32} + \frac{R}{32} = \frac{R}{16}\)"))

q(35, "Dual Nature of Radiation and Matter",
  p(r"A photon and an electron (mass m) have the same energy E. The ratio of (\(\lambda_{photon} / \lambda_{electron}\)) their de Broglie wavelength is (c is the speed of light)"),
  opts(r"\(c\sqrt{\frac{2m}{E}}\)", r"\(\frac{1}{c}\sqrt{\frac{E}{2m}}\)", r"\(\sqrt{\frac{E}{2m}}\)", r"\(c\sqrt{2mE}\)"),
  ["A"],
  p(r"\(\frac{\lambda_{photon}}{\lambda_{electron}}\)",
    r"\(E = \frac{P^2}{2m} = \frac{h^2}{\lambda_e^2 2m} = \frac{hc}{\lambda_p}\)",
    r"\(\lambda_e = \sqrt{\frac{h^2}{2mE}} = \frac{h}{\sqrt{2mE}}\)",
    r"\(\lambda_p = \frac{hc}{E}\)",
    r"\(\frac{\lambda_p}{\lambda_e} = \frac{hc}{E} \times \frac{\sqrt{2mE}}{h}\)",
    r"\(= c\sqrt{\frac{2m}{E}}\)"))

at(17)

q(36, "System of Particles and Rotational Motion",
  p("A sphere of radius R is cut from a larger solid sphere of radius 2R as shown in the figure. The ratio of the moment of inertia of the smaller sphere to that of the rest part of the sphere about the Y-axis is :",
    img(36, 17, (470, 340, 730, 560), "a large solid sphere of radius 2R centred on the origin of X and Y axes with a sphere of radius R cut out of it, touching the Y axis, with the width 2R marked")),
  opts(r"\(\frac{7}{57}\)", r"\(\frac{7}{64}\)", r"\(\frac{7}{8}\)", r"\(\frac{7}{40}\)"),
  ["A"],
  p(img(36, 17, (170, 680, 500, 930), "the large sphere of mass 8M and radius 2R with the small sphere of mass M and radius R cut from it, its centre a distance R from the Y axis"),
    r"\(I_{small} = \frac{2M(R^2)}{5} + MR^2 = \frac{7}{5}MR^2\)",
    r"\(\frac{2}{5}\left[8M(2R)^2\right] - \frac{7}{5}MR^2 = I_{rest\ part}\)",
    r"\(\frac{2}{5} \times 8 \times 4MR^2 - \frac{7}{5}MR^2 = I_{rest\ part}\)",
    r"\(\frac{57}{5}MR^2 = I_{rest\ part}\)",
    r"\(\frac{I_{small}}{I_{rest}} = \frac{7/5}{57/5} = \frac{7}{57}\)"))

at(18)

q(37, "Moving Charges and Magnetism",
  p(r"An electron (mass \(9 \times 10^{-31}\) kg and charge \(1.6 \times 10^{-19}\)C) moving with speed c/100 (c = speed of light) is injected into a magnetic field \(\vec{B}\) of magnitude \(9 \times 10^{-4}\) T perpendicular to its direction of motion. We wish to apply an uniform electric field \(\vec{E}\) together with the magnetic field so that the electron does not defect from its path. Then (speed of light \(c = 3 \times 10^8\) ms<sup>&minus;1</sup>)"),
  opts(r"\(\vec{E}\) is parallel to \(\vec{B}\) and its magnitude is \(27 \times 10^2\) V m<sup>&minus;1</sup>",
       r"\(\vec{E}\) is parallel to \(\vec{B}\) and its magnitude is \(27 \times 10^4\) V m<sup>&minus;1</sup>",
       r"\(\vec{E}\) is perpendicular to \(\vec{B}\) and its magnitude is \(27 \times 10^4\) V m<sup>&minus;1</sup>",
       r"\(\vec{E}\) is perpendicular to \(\vec{B}\) and its magnitude is \(27 \times 10^2\) V m<sup>&minus;1</sup>"),
  ["D"],
  p(r"\(eVB = eE\)",
    r"\(VB = E\)",
    r"\(V = \frac{E}{B}\)",
    r"\(E = BV\)",
    r"\(= \frac{c}{100} \times 9 \times 10^{-4}\)",
    r"\(= \frac{3 \times 10^8}{100} \times 9 \times 10^{-4}\)",
    r"\(= 27 \times 10^2\)"))

q(38, "Electromagnetic Waves",
  p(r"The electric field in a plane electromagnetic wave is given by \(E_z = 60\cos(5x + 1.5 \times 10^9 t)\) v/m.",
    "Then expression for the corresponding magnetic field is (here subscripts denote the direction of the field)"),
  opts(r"\(B_z = 60\cos(5x + 1.5 \times 10^9 t)\) T", r"\(B_y = 60\sin(5x + 1.5 \times 10^9 t)\) T",
       r"\(B_y = 2 \times 10^{-7}\cos(5x + 1.5 \times 10^9 t)\) T", r"\(B_x = 2 \times 10^{-7}\cos(5x + 1.5 \times 10^9 t)\) T"),
  ["C"],
  p(r"\(E_z = 60\cos(5x + 1.5 \times 10^9 t)\) v/m",
    img(38, 18, (240, 960, 430, 1145), "axes with the unit vectors: B along +j, E along +k and the direction of propagation v along -i"),
    r"\(\hat{B} \Rightarrow \hat{j}\)",
    r"\(V = \frac{\omega}{k} = \frac{1.5 \times 10^9}{5} = 3 \times 10^8\)",
    r"\(B_0 = \frac{E_0}{V} = \frac{60}{3 \times 10^8}\)",
    r"\(= 20 \times 10^{-8}\)",
    r"\(= 2.0 \times 10^{-7}\) units",
    r"\(B_y = 2 \times 10^{-7}\cos(5x + 1.5 \times 10^9 t)\) T"))

at(19)

q(39, "Gravitation",
  p("A body weighs 48N on the surface of the earth. The gravitational force experienced by the body due to the earth at a height equal to one -third the radius of the earth from its surface is :"),
  opts("32 N", "36 N", "16 N", "27 N"),
  ["D"],
  p("mg = 48 N",
    r"\(g_n = \frac{GM}{\left(R + \frac{R}{3}\right)^2} = \frac{9GM}{4 \times 4R^2} = \frac{9}{16}g\)",
    r"\(W_n = mg_n = \frac{9}{16}mg = \frac{9}{16} \times 48\)",
    "= 27 N"),
  note="Answer corrected to option 4 (27 N), as in Resonance's answer key; the paper printed (2) 36 N from an arithmetic slip in the last step (corrected here).")

q(40, "Wave Optics",
  p(r"An unpolarized light beam travelling in air is incident on a medium of refractive index at Brewster's angle. Then -"),
  opts(r"both reflected an transmitted light are perfectly polarized with angles of reflection and refraction close to \(60^\circ\) and \(30^\circ\) respectively",
       r"transmitted light is completely polarized with angle of refraction close to \(30^\circ\)",
       r"reflected light is completely polarized and the angle of reflection is close to \(60^\circ\)",
       r"reflected light is partially polarized and the angle of reflection is close to \(30^\circ\)"),
  ["C"],
  p(r"\(\mu = \tan i_p\)",
    r"\(\sqrt{3} = \tan i_p\)",
    r"\(i_p = 60^\circ\)"),
  status="NEEDS_REVIEW",
  note="The question omits the value of the refractive index (\"a medium of refractive index at Brewster's angle\"); the working uses mu = sqrt(3). The printed answer (3) matches the key.")

q(41, "Current Electricity",
  p("A constant voltage of 50 V is maintained between the points A and B of the circuit shown in the figure. The current through the branch CD of the circuit is",
    img(41, 19, (440, 1040, 740, 1290), "a bridge circuit between A and B: 1 ohm and 2 ohm resistors along the top with junction C, 3 ohm and 4 ohm resistors along the bottom with junction D, CD joined by a wire, and a 50 V battery connected across A and B")),
  opts("2.5 A", "3.0 A", "1.5 A", "2.0 A"),
  ["D"],
  p(r"\(R_{eq} = \frac{3}{4} + \frac{8}{6}\)",
    r"\(= \frac{3}{4} + \frac{4}{3}\)",
    r"\(= \frac{9 + 16}{12} = \frac{25}{12}\)",
    r"\(i = \frac{50}{25} \times 12 = 24\) A",
    r"\(i_{1\Omega} = \frac{1}{4} \times 24 = 6\) A",
    r"\(i_{2\Omega} = \frac{2}{6} \times 24 = 8\) A",
    r"\(i_{CD} = i_2 - i_1 = 8 - 6 = 2\) A"))

at(20)

q(42, "Electrostatic Potential and Capacitance",
  p(r"The plates of a parallel plate capacitor are separated by d. two slabs of different dielectric constant \(K_1\) and \(K_2\) with thickness \(\frac{3}{8}d\) and \(\frac{d}{2}\), respectively are inserted in the capacitor. Due to this, the capacitance becomes two times larger than when there is nothing between the plates. If \(K_1 = 1.25\,K_2\), the value of \(K_1\) is :"),
  opts("1.60", "1.33", "2.66", "2.33"),
  ["C"],
  p(r"\(\frac{\varepsilon_0 A}{\left[\frac{3d}{8k_1} + \frac{d}{2k_2} + \frac{d}{8(1)}\right]} = \frac{2\varepsilon_0 A}{d}\)",
    r"\(\frac{d}{2} = \frac{3d}{8(1.25)k_2} + \frac{d}{2k_2} + \frac{d}{8}\)",
    r"\(\frac{d}{2} = \frac{3d}{10k_2} + \frac{d}{2k_2} + \frac{d}{8}\)",
    r"\(\frac{d}{2} - \frac{d}{8} = \frac{3d}{10k_2} + \frac{d}{2k_2}\)",
    r"\(\frac{3}{8} = \frac{8}{10k_2}\)",
    r"\(10k_2 = \frac{64}{3}\)",
    r"\(k_2 = \frac{64}{30}\)",
    r"\(k_1 = 2.66\)"))

at(21)

q(43, "Experimental Skills",
  p("Consider the diameter of a spherical object being measured with the help of a Vernier callipers. Suppose its 10 Vernier Scale Divisions (V.S.D) are equal to its 9 Main Scale Division (M.S.D). The least division in the M.S. is 0.1 cm and the zero of V.S. is at x = 0.1 cm when the jaws of vernier callipers are closed If the main scale reading for the diameter is M = 5 cm and the number of coinciding veriner division is 8, the measured diameter after zero error correction is"),
  opts("4.98 cm", "5.00 cm", "5.18 cm", "5.08 cm"),
  ["A"],
  p("1 MSD = 0.1 cm",
    "9 MSD = 10 VSD",
    r"\(1\ VSD = \frac{9}{10}\) MSD",
    r"\(LC = 1\ MSD - 1\ VSD = 1\ MSD - \frac{9}{10}MSD = \frac{1}{10}MSD = 0.01\) cm",
    "zero error = +0.1 cm",
    "MV = 5 + 8(0.01) = 5.08",
    "AV = 5.08 - 0.10 = 4.98 cm"))

q(44, "Moving Charges and Magnetism",
  p("A 2 amp current is flowing through two different small circular copper coils having radii ratio 1 : 2. The ratio of their respective magnetic moments will be"),
  opts("2 : 1", "4 : 1", "1 : 4", "1 : 2"),
  ["C"],
  p(r"\(m = iA\)",
    r"\(m \propto \pi r^2\)",
    r"\(m \propto r^2\)",
    r"\(\frac{M_1}{M_2} = \frac{r_1^2}{r_2^2} = \frac{1}{4}\)"))

q(45, "Mechanical Properties of Fluids",
  p(r"Consider a water tank shown in the figure. It has one wall at x = L and can be taken to be very wide in the z direction. When filled with a liquid of surface tension S and density \(\rho\), the liquid surface makes angle \(\theta_0\) (\(\theta_0\) &lt;&lt;1) with the x-axis at x = L. If y(x) i/s the height of the surface then the equation of y(x) is :",
    img(45, 21, (480, 980, 740, 1185), "a liquid surface y(x) curving upward with x, meeting the wall at x = L at angle theta0 to the horizontal"),
    r"(take \(\theta(x) = \sin\theta(x) = \tan\theta(x) = \frac{dy}{dx}\), g is the acceleration due to gravity)"),
  opts(r"\(\frac{d^2y}{dx^2} = \sqrt{\frac{\rho g}{S}}\)", r"\(\frac{dy}{dx} = \sqrt{\frac{\rho g}{S}}x\)",
       r"\(\frac{d^2y}{dx^2} = \frac{\rho g}{S}x\)", r"\(\frac{d^2y}{dx^2} = \frac{\rho g}{S}y\)"),
  ["D"],
  p(img(45, 22, (180, 150, 510, 425), "a small element of the liquid surface of width dx at distance x, with the tension Tz acting along the surface at angle theta on one side and theta + d theta on the other, and the weight (dm)g acting downwards"),
    r"\(Tz\sin(\theta + d\theta) - Tz\sin\theta = (dm)g\), since \(\theta\) = very small \(\sin\theta \approx \tan\theta\)",
    r"\(Tz\left(\tan(\theta + d\theta) - \tan\theta\right) = (\rho)(yz\,dx)g\)",
    r"\(\frac{\tan(\theta + d\theta) - \tan\theta}{dx} = \frac{\rho g}{T}y\)",
    r"\(\frac{d(\tan\theta)}{dx} = \frac{\rho g}{T}y\) where \(\tan\theta\) = slope = \(\frac{dy}{dx}\)",
    r"\(\frac{d}{dx}\left(\frac{dy}{dx}\right) = \frac{\rho g}{T}y\)",
    r"\(\frac{d^2y}{dx^2} = \frac{\rho g}{T}y\), answer will be (4)"))

paper.save()
