"""AIPMT 2010 Mains, code C, Physics (Q61 - Q90 as printed), from Easy Biology Class's paper with answers and short solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cmain-phy")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(61, "Moving Charges and Magnetism",
  p(r"A current loop consists of two identical semicircular parts each of radius \(R\), one lying in the x-y plane and the other in x-z plane. If the current in the loop is \(i\). The resultant magnetic field due to the two semicircular parts at their common centre is"),
  opts(r"\(\frac{\mu_0 i}{2\sqrt{2}R}\)", r"\(\frac{\mu_0 i}{2R}\)", r"\(\frac{\mu_0 i}{4R}\)", r"\(\frac{\mu_0 i}{\sqrt{2}R}\)"),
  ["A"],
  p(r"\(\vec{B} = \vec{B}_1 + \vec{B}_2\)",
    r"\(|\vec{B}_1| = |\vec{B}_2| = \frac{\mu_0 i}{4R}\)",
    r"\(|\vec{B}| = \sqrt{B_1^2 + B_2^2} = \frac{\mu_0 i}{4R}\sqrt{2} = \frac{\mu_0 i}{2\sqrt{2}R}\)"))

q(62, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The following figure shows a logic gate circuit with two inputs A and B and the output Y. The voltage waveforms of A, B and Y are as given",
    img(62, 12, (650, 160, 1020, 505), "a logic gate circuit with inputs A and B and output Y, and the voltage waveforms of A, B and Y (high or low) between times t1 and t6"),
    "The logic gate is"),
  opts("NOR gate", "OR gate", "AND gate", "NAND gate"),
  ["D"],
  p("<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>1</td><td>1</td><td>0</td></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr></table>"))

q(63, "Electrostatic Potential and Capacitance",
  p("Two parallel metal plates having charges +Q and –Q face each other at a certain distance between them. If the plates are now dipped in kerosene oil tank, the electric field between the plates will"),
  opts("Become zero", "Increase", "Decrease", "Remain same"),
  ["C"],
  p(r"Electric field in vacuum \(E_0 = \frac{\sigma}{\varepsilon_0}\)",
    r"In medium \(E = \frac{\sigma}{\varepsilon_0 K}\)",
    r"\(K \gt 1\), so \(E \lt E_0\)"))

at(13)

q(64, "Electric Charges and Fields",
  p(r"The electric field at a distance \(\frac{3R}{2}\) from the centre of a charged conducting spherical shell of radius \(R\) is \(E\). The electric field at a distance \(\frac{R}{2}\) from the centre of the sphere is"),
  opts("Zero", r"\(E\)", r"\(\frac{E}{2}\)", r"\(\frac{E}{3}\)"),
  ["A"],
  p("Electric field inside shell is zero."))

q(65, "Units and Measurement",
  p(r"A student measures the distance traversed in free fall of a body, initially at rest in a given time. He uses this data to estimate \(g\), the acceleration due to gravity. If the maximum percentage errors in measurement of the distance and the time are \(e_1\) and \(e_2\) respectively, the percentage error in the estimation of \(g\) is"),
  opts(r"\(e_2 - e_1\)", r"\(e_1 + 2e_2\)", r"\(e_1 + e_2\)", r"\(e_1 - 2e_2\)"),
  ["B"],
  p(r"\(\ln g = \ln h - 2\ln t\)",
    r"\(\left(\frac{\Delta g}{g} \times 100\right)_{max} = \frac{\Delta h}{h} \times 100 + 2\frac{\Delta t}{t} \times 100 = e_1 + 2e_2\)"))

q(66, "Dual Nature of Radiation and Matter",
  p(r"When monochromatic radiation of intensity \(I\) falls on a metal surface, the number of photoelectron and their maximum kinetic energy are \(N\) and \(T\) respectively. If the intensity of radiation is \(2I\), the number of emitted electrons and their maximum kinetic energy are respectively"),
  opts(r"\(N\) and \(2T\)", r"\(2N\) and \(T\)", r"\(2N\) and \(2T\)", r"\(N\) and \(T\)"),
  ["B"],
  p(r"Number of photoelectrons \(\propto\) Intensity",
    "Maximum kinetic energy is independent of intensity"))

q(67, "Electromagnetic Waves",
  p(r"The electric field of an electromagnetic wave in free space is given by \(\vec{E} = 10\cos(10^7 t + kx)\hat{j}\) V/m, where \(t\) and \(x\) are in seconds and metres respectively. It can be inferred that",
    r"(a) The wavelength \(\lambda\) is 188.4 m",
    "(b) The wave number k is 0.33 rad/m",
    "(c) The wave amplitude is 10 V/m",
    "(d) The wave is propagating along +x direction",
    "Which one of the following pairs of statements is correct?"),
  opts("(c) & (d)", "(a) and (b)", "(b) & (c)", "(a) & (c)"),
  ["D"],
  p(r"Amplitude = 10 V/m",
    r"\(C = \frac{\omega}{k}\)",
    r"\(3 \times 10^8 = \frac{10^7}{k} \Rightarrow k = \frac{1}{30}\)",
    r"\(\frac{2\pi}{\lambda} = \frac{1}{30} \Rightarrow \lambda = 188.4\) m"))

q(68, "Ray Optics and Optical Instruments",
  p(r"The speed of light in media \(M_1\) and \(M_2\) is \(1.5 \times 10^8\) m/s and \(2.0 \times 10^8\) m/s respectively. A ray of light enters from medium \(M_1\) to \(M_2\) at an incidence angle \(i\). If the ray suffers total internal reflection, the value of \(i\) is"),
  opts(r"Equal to \(\sin^{-1}\left(\frac{2}{3}\right)\)", r"Equal to or less than \(\sin^{-1}\left(\frac{3}{5}\right)\)",
       r"Equal to or greater than \(\sin^{-1}\left(\frac{3}{4}\right)\)", r"Less than \(\sin^{-1}\left(\frac{2}{3}\right)\)"),
  ["C"],
  p(r"\(\mu_1 = 2\), \(\mu_2 = \frac{3}{2}\)",
    r"\(2\sin i \geq \frac{3}{2}\sin 90^\circ\)",
    r"\(\sin i \geq \frac{3}{4}\)",
    r"\(i \geq \sin^{-1}\left(\frac{3}{4}\right)\)"))

at(14)

q(69, "Ray Optics and Optical Instruments",
  p(r"A ray of light is incident on a \(60^\circ\) prism at the minimum deviation position. The angle of refraction at the first face (i.e., incident face) of the prism is"),
  opts("Zero", r"\(30^\circ\)", r"\(45^\circ\)", r"\(60^\circ\)"),
  ["B"],
  p("In minimum deviation",
    r"\(r_1 = r_2 = r\)",
    r"\(A = 2r\)",
    r"\(r = \frac{60}{2} = 30^\circ\)"))

q(70, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For transistor action",
    "(a) Base, emitter and collector regions should have similar size and doping concentrations.",
    "(b) The base region must be very thin and lightly doped.",
    "(c) The emitter-base junction is forward biased and base-collector junction is reverse biased.",
    "(d) Both the emitter-base junction as well as the base collector junction are forward biased.",
    "Which one of the following pairs of statements is correct?"),
  opts("(d), (a)", "(a), (b)", "(b), (c)", "(c), (d)"),
  ["C"],
  None)

q(71, "Gravitation",
  p(r"The additional kinetic energy to be provided to a satellite of mass \(m\) revolving around a planet of mass \(M\), to transfer it from a circular orbit of radius \(R_1\) to another of radius \(R_2\) \((R_2 > R_1)\) is"),
  opts(r"\(GmM\left(\frac{1}{R_1^2} - \frac{1}{R_2^2}\right)\)", r"\(GmM\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
       r"\(2GmM\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)", r"\(\frac{1}{2}GmM\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)"),
  ["D"],
  p(r"\(-\frac{GMm}{2R_1} + KE = -\frac{GMm}{2R_2}\)",
    r"\(KE = \frac{GMm}{2}\left[\frac{1}{R_1} - \frac{1}{R_2}\right]\)"))

q(72, "Motion in a Plane",
  p(r"The speed of a projectile at its maximum height is half of its initial speed. The angle of projection is"),
  opts(r"\(60^\circ\)", r"\(15^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)"),
  ["A"],
  p(r"\(v' = v_0\cos\theta\)",
    r"\(\frac{v_0}{2} = v_0\cos\theta\)",
    r"\(\cos\theta = \frac{1}{2}\)",
    r"\(\theta = 60^\circ\)"))

q(73, "System of Particles and Rotational Motion",
  p(r"From a circular disc of radius \(R\) and mass \(9M\), a small disc of mass \(M\) and radius \(\frac{R}{3}\) is removed concentrically. The moment of inertia of the remaining disc about an axis perpendicular to the plane of the disc and passing through its centre is"),
  opts(r"\(\frac{40}{9}MR^2\)", r"\(MR^2\)", r"\(4MR^2\)", r"\(\frac{4}{9}MR^2\)"),
  ["A"],
  p(r"\(I = I_1 - I_2\)",
    r"\(= \frac{9MR^2}{2} - \frac{MR^2}{18}\)",
    r"\(= \frac{81MR^2 - MR^2}{18}\)",
    r"\(= \frac{40}{9}MR^2\)"))

q(74, "Motion in a Plane",
  p(r"A particle moves in x-y plane according to rule \(x = a\sin\omega t\) and \(y = a\cos\omega t\). The particle follows"),
  opts("An elliptical path", "A circular path", "A parabolic path", "A straight line path inclined equally to x and y-axes"),
  ["B"],
  p(r"\(\frac{x}{a} = \sin\omega t\)",
    r"\(\frac{y}{a} = \cos\omega t\)",
    r"\(\frac{y^2}{a^2} + \frac{x^2}{a^2} = 1\)",
    r"\(y^2 + x^2 = a^2\)"))

at(15)

q(75, "Moving Charges and Magnetism",
  p(r"A closely wound solenoid of 2000 turns and area of cross-section \(1.5 \times 10^{-4}\) m<sup>2</sup> carries a current of 2.0 A. It is suspended through its centre and perpendicular to its length, allowing it to turn in a horizontal plane in a uniform magnetic field \(5 \times 10^{-2}\) tesla making an angle of \(30^\circ\) with the axis of the solenoid. The torque on the solenoid will be"),
  opts(r"\(3 \times 10^{-3}\) N.m", r"\(1.5 \times 10^{-3}\) N.m", r"\(1.5 \times 10^{-2}\) N.m", r"\(3 \times 10^{-2}\) N.m"),
  ["C"],
  p(r"\(M = 2000 \times 1.5 \times 10^{-4} \times 2 = 6 \times 10^{-1}\)",
    r"\(\tau = MB\sin 30^\circ = 0.6 \times 5 \times 10^{-2} \times \frac{1}{2}\)",
    r"\(\tau = 1.5 \times 10^{-2}\) Nm"))

q(76, "Nuclei",
  p(r"The decay constant of a radio isotope is \(\lambda\). If \(A_1\) and \(A_2\) are its activities at times \(t_1\) and \(t_2\) respectively, the number of nuclei which have decayed during the time \((t_1 - t_2)\)"),
  opts(r"\(A_1t_1 - A_2t_2\)", r"\(A_1 - A_2\)", r"\((A_1 - A_2)/\lambda\)", r"\(\lambda(A_1 - A_2)\)"),
  ["C"],
  p(r"\(A_1 = \lambda N_1\)",
    r"\(A_2 = \lambda N_2\)",
    r"\(N_1 - N_2 = \frac{A_1 - A_2}{\lambda}\)"))

q(77, "Moving Charges and Magnetism",
  p(r"A particle having a mass of \(10^{-2}\) kg carries a charge of \(5 \times 10^{-8}\) C. The particle is given an initial horizontal velocity of \(10^5\) ms<sup>-1</sup> in the presence of electric field \(\vec{E}\) and magnetic field \(\vec{B}\). To keep the particle moving in a horizontal direction, it is necessary that",
    r"(a) \(\vec{B}\) should be perpendicular to the direction of velocity and \(\vec{E}\) should be along the direction of velocity",
    r"(b) Both \(\vec{B}\) and \(\vec{E}\) should be along the direction of velocity",
    r"(c) Both \(\vec{B}\) and \(\vec{E}\) are mutually perpendicular and perpendicular to the direction of velocity",
    r"(d) \(\vec{B}\) should be along the direction of velocity and \(\vec{E}\) should be perpendicular to the direction of velocity",
    "Which one of the following pairs of statements is possible?"),
  opts("(a) and (c)", "(c) and (d)", "(b) and (c)", "(b) and (d)"),
  ["C"],
  None)

q(78, "Nuclei",
  p("The binding energy per nucleon in deuterium and helium nuclei are 1.1 MeV and 7.0 MeV, respectively. When two deuterium nuclei fuse to form a helium nucleus the energy released in the fusion is"),
  opts("23.6 MeV", "2.2 MeV", "28.0 MeV", "30.2 MeV"),
  ["A"],
  p(r"\(\Delta E = (28 - 4.4)\) MeV",
    r"\(\Delta E = 23.6\) MeV"))

q(79, "Atoms",
  p(r"The electron in the hydrogen atom jumps from excited state (n = 3) to its ground state (n = 1) and the photons thus emitted irradiate a photosensitive material. If the work function of the material is 5.1 eV, the stopping potential is estimated to be (the energy of the electron in n<sup>th</sup> state \(E_n = -\frac{13.6}{n^2}\) eV)"),
  opts("5.1 V", "12.1 V", "17.2 V", "7 V"),
  ["D"],
  p(r"\(V = (12.1 - 5.1)\) volt",
    r"\(V_{stopping} = 7\) V"))

q(80, "Thermodynamics",
  p(r"If \(c_p\) and \(c_v\) denote the specific heats (per unit mass) of an ideal gas of molecular weight \(M\)"),
  opts(r"\(C_p - C_v = R/M^2\)", r"\(C_p - C_v = R\)", r"\(C_p - C_v = R/M\)", r"\(C_p - C_v = MR\)"),
  ["C"],
  p(r"where \(R\) is the molar gas constant",
    r"\(C_p - C_v = R\)",
    r"\(MC_p - MC_v = R\)",
    r"\(c_p - c_v = \frac{R}{M}\)"))

q(81, "Alternating Current",
  p(r"A condenser of capacity \(C\) is charged to a potential difference of \(V_1\). The plates of the condenser are then connected to an ideal inductor of inductance \(L\). The current through the inductor when the potential difference across the condenser reduces to \(V_2\) is"),
  opts(r"\(\left(\frac{C(V_1 - V_2)^2}{L}\right)^{\frac{1}{2}}\)", r"\(\frac{C(V_1^2 - V_2^2)}{L}\)",
       r"\(\frac{C(V_1^2 + V_2^2)}{L}\)", r"\(\left(\frac{C(V_1^2 - V_2^2)}{L}\right)^{\frac{1}{2}}\)"),
  ["D"],
  None)

at(16)

q(82, "Gravitation",
  p(r"The dependence of acceleration due to gravity \(g\) on the distance \(r\) from the centre of the earth, assumed to be a sphere of radius \(R\) of uniform density is as shown in figures below",
    img(82, 16, (120, 185, 340, 345), "figure (a): g falls steadily with r, starting from its maximum at r = 0"),
    img(82, 16, (345, 185, 570, 345), "figure (b): g rises to a sharp peak at r = R, then falls off beyond R"),
    img(82, 16, (120, 375, 340, 535), "figure (c): g constant up to r = R, then falls off beyond R"),
    img(82, 16, (345, 375, 570, 535), "figure (d): g rises linearly from zero up to r = R, then falls off beyond R"),
    "The correct figure is"),
  opts("(d)", "(a)", "(b)", "(c)"),
  ["A"],
  None)

q(83, "System of Particles and Rotational Motion",
  p("A solid cylinder and a hollow cylinder, both of the same mass and same external diameter are released from the same height at the same time on a inclined plane. Both roll down without slipping. Which one will reach the bottom first?"),
  opts(r"Both together only when angle of inclination of plane is \(45^\circ\)", "Both together", "Hollow cylinder", "Solid cylinder"),
  ["D"],
  p(r"\(t = \sqrt{\frac{2\ell\left(1 + \frac{k^2}{R^2}\right)}{g\sin\theta}}\)",
    r"\(\ell\) = length of incline plane"))

q(84, "Current Electricity",
  p(r"The thermo e.m.f. E in volts of a certain thermo-couple is found to vary with temperature difference \(\theta\) in \(^\circ\)C between the two junctions according to the relation \(E = 30\theta - \frac{\theta^2}{15}\)",
    "The neutral temperature for the thermo-couple will be"),
  opts(r"\(450^\circ\)C", r"\(400^\circ\)C", r"\(225^\circ\)C", r"\(30^\circ\)C"),
  ["C"],
  p("At neutral temperature",
    r"\(\frac{dE}{d\theta} = 0\)",
    r"\(30 - \frac{2\theta}{15} = 0\)",
    r"\(\theta = 225^\circ\)C"),
  note="Syllabus: Thermoelectric effect (not in the NEET 2026 syllabus)")

q(85, "System of Particles and Rotational Motion",
  p("(a) Centre of gravity (C.G.) of a body is the point at which the weight of the body acts",
    "(b) Centre of mass coincides with the centre of gravity if the earth is assumed to have infinitely large radius",
    "(c) To evaluate the gravitational field intensity due to any body at an external point, the entire mass of the body can be considered to be concentrated at its C.G.",
    "(d) The radius of gyration of any body rotating about an axis is the length of the perpendicular dropped from the C.G. of the body to the axis",
    "Which one of the following pairs of statements is correct?"),
  opts("(d) and (a)", "(a) and (b)", "(b) and (c)", "(c) and (d)"),
  ["A"],
  None)

q(86, "Magnetism and Matter",
  p("The magnetic moment of a diamagnetic atom is"),
  opts("Much greater than one", "1", "Between zero and one", "Equal to zero"),
  ["D"],
  None)

q(87, "Moving Charges and Magnetism",
  p("Two identical bar magnets are fixed with their centres at a distance d apart. A stationary charge Q is placed at P in between the gap of the two magnets at a distance D from the centre O as shown in the figure",
    img(87, 16, (645, 1148, 1085, 1255), "two identical bar magnets with their north poles facing each other, centres a distance d apart, and a point P at a distance D above the midpoint O"),
    "The force on the charge Q is"),
  opts("Zero", "Directed along OP", "Directed along PO", "Directed perpendicular to the plane of paper"),
  ["A"],
  None)

at(17)

q(88, "Work, Energy and Power",
  p("A particle of mass M starting from rest undergoes uniform acceleration. If the speed acquired in time T is V, the power delivered to the particle is"),
  opts(r"\(\frac{MV^2}{T}\)", r"\(\frac{1}{2}\frac{MV^2}{T^2}\)", r"\(\frac{MV^2}{T^2}\)", r"\(\frac{1}{2}\frac{MV^2}{T}\)"),
  ["D"],
  None)

q(89, "System of Particles and Rotational Motion",
  p(r"A thin circular ring of mass M and radius r is rotating about its axis with constant angular velocity \(\omega\). Two objects each of mass m are attached gently to the opposite ends of a diameter of the ring. The ring now rotates with angular velocity given by"),
  opts(r"\(\frac{(M + 2m)\omega}{2m}\)", r"\(\frac{2M\omega}{M + 2m}\)", r"\(\frac{(M + 2m)\omega}{M}\)", r"\(\frac{M\omega}{M + 2m}\)"),
  ["D"],
  p(r"\(MR^2\omega = (M + 2m)R^2\omega'\)",
    r"\(\omega' = \frac{M\omega}{M + 2m}\)"))

q(90, "Thermodynamics",
  p(r"A monoatomic gas at pressure \(P_1\) and \(V_1\) is compressed adiabatically to \(\frac{1}{8}\)th its original volume. What is the final pressure of the gas?"),
  opts(r"\(64P_1\)", r"\(P_1\)", r"\(16P_1\)", r"\(32P_1\)"),
  ["D"],
  p(r"\(PV^{5/3} = P'\left(\frac{V}{8}\right)^{5/3}\)",
    r"\(P' = P(8)^{5/3} = P \times 2^5\)",
    r"\(P' = 32P\)"))

paper.save()
