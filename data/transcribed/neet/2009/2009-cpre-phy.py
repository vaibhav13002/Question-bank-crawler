"""AIPMT 2009 (Preliminary), Physics (Q1 - Q50 as printed), from EasyBiologyClass's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Nuclei",
  p(r"In the nuclear decay given below: \({}^{A}_{Z}X \rightarrow {}^{\ A}_{Z+1}Y \rightarrow {}^{A-4}_{Z-1}B^* \rightarrow {}^{A-4}_{Z-1}B\), the particles emitted in the sequence are:"),
  opts(r"\(\gamma, \beta, \alpha\)", r"\(\beta, \gamma, \alpha\)", r"\(\alpha, \beta, \gamma\)", r"\(\beta, \alpha, \gamma\)"),
  ["D"],
  p(r"\({}^{A}_{Z}X \rightarrow {}^{\ A}_{Z+1}Y : \beta\); \({}^{A}_{Z+1}Y \rightarrow {}^{A-4}_{Z-1}B^* : \alpha\); \({}^{A-4}_{Z-1}B^* \rightarrow {}^{A-4}_{Z-1}B : \gamma\)",
    r"\((\beta, \alpha, \gamma)\)"))

q(2, "System of Particles and Rotational Motion",
  p(r"A thin circular ring of mass M and radius R is rotating in a horizontal plane about an axis vertical to its plane with a constant angular velocity \(\omega\). If two objects each of mass m be attached gently to the opposite ends of a diameter of the ring, the ring will then rotate with an angular velocity:"),
  opts(r"\(\frac{\omega M}{M + 2m}\)", r"\(\frac{\omega(M + 2m)}{M}\)", r"\(\frac{\omega M}{M + m}\)", r"\(\frac{\omega(M - 2m)}{M + 2m}\)"),
  ["A"],
  p(r"\(I_1\omega_1 = I_2\omega_2\), \(I_1 = MR^2\), \(I_2 = MR^2 + 2mR^2\)",
    r"\(\therefore\ \omega_2 = \frac{I_1}{I_2}\omega = \frac{M}{M + 2m}\omega\)"))

q(3, "Thermodynamics",
  p(r"In thermodynamic processes which of the following statements is <b>not</b> true?"),
  opts("In an isochoric process pressure remains constant",
       "In an isothermal process the temperature remains constant",
       r"In an adiabatic process \(PV^{\gamma}\) = constant",
       "In an adiabatic process the system is insulated from the surroundings"),
  ["A"],
  p("Pressure constant: isobaric, not isochoric"))

at(3)

q(4, "Dual Nature of Radiation and Matter",
  p(r"The number of photo electrons emitted for light of a frequency \(\nu\) (higher than the threshold frequency \(\nu_0\)) is proportional to:"),
  opts(r"Threshold frequency (\(\nu_0\))", "Intensity of light", r"Frequency of light (\(\nu\))", r"\(\nu - \nu_0\)"),
  ["B"],
  p(r"Saturation current \(\propto\) intensity"))

q(5, "Oscillations",
  p(r"A simple pendulum performs simple harmonic motion about x = 0 with an amplitude a and time period T. The speed of the pendulum at \(x = \frac{a}{2}\) will be:"),
  opts(r"\(\frac{\pi a}{T}\)", r"\(\frac{3\pi^2 a}{T}\)", r"\(\frac{\pi a\sqrt{3}}{T}\)", r"\(\frac{\pi a\sqrt{3}}{2T}\)"),
  ["C"],
  p(r"Speed \(v = \omega\sqrt{a^2 - x^2}\), \(x = \frac{a}{2}\)",
    r"\(\therefore\ v = \omega\sqrt{a^2 - \frac{a^2}{4}} = \omega\sqrt{\frac{3a^2}{4}}\)",
    r"\(= \frac{2\pi}{T}\cdot\frac{a\sqrt{3}}{2} = \frac{\pi a\sqrt{3}}{T}\)"))

q(6, "Current Electricity",
  p(r"See the electric circuit shown in this Figure. Which of the following equations is a correct equation for it?",
    img(6, 3, (450, 990, 780, 1265), "a circuit with a resistor R in the top branch, a cell e1 with resistance r1 carrying current i1 in the middle branch, and a cell e2 with resistance r2 carrying current i2 in the bottom branch, all in parallel between the same two junctions")),
  opts(r"\(\varepsilon_2 - i_2 r_2 - \varepsilon_1 - i_1 r_1 = 0\)",
       r"\(-\varepsilon_2 - (i_1 + i_2)R + i_2 r_2 = 0\)",
       r"\(\varepsilon_1 - (i_1 + i_2)R + i_1 r_1 = 0\)",
       r"\(\varepsilon_1 - (i_1 + i_2)R - i_1 r_1 = 0\)"),
  ["D"],
  p(img(6, 4, (250, 225, 660, 490), "the same circuit with the current i1 + i2 marked through R and the currents i1 and i2 in the two cell branches"),
    r"\(\varepsilon_1 - (i_1 + i_2)R - i_1 r_1 = 0\)."))

at(4)

q(7, "Laws of Motion",
  p(r"A body, under the action of a force \(\vec{F} = 6\hat{i} - 8\hat{j} + 10\hat{k}\), acquires an acceleration of 1 m/s<sup>2</sup>. The mass of this body must be:"),
  opts("10 kg", "20 kg", r"\(10\sqrt{2}\) kg", r"\(2\sqrt{10}\) kg"),
  ["C"],
  p(r"\(\vec{F} = 6\hat{i} - 8\hat{j} + 10\hat{k}\)",
    r"\(|F| = \sqrt{36 + 64 + 100} = 10\sqrt{2}\) N",
    r"a = 1 ms<sup>-2</sup>",
    r"\(\therefore\ m = \frac{10\sqrt{2}}{1} = 10\sqrt{2}\) kg"))

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The symbolic representation of four logic gates are given below:",
    img(8, 4, (255, 990, 620, 1220), "four logic gate symbols: (i) a two-input gate with a bubble on the output (NAND), (ii) a triangle with a bubble (NOT), (iii) a two-input AND shape without a bubble, (iv) a two-input OR shape"),
    "The logic symbols for OR, NOT and NAND gates are respectively:"),
  opts("(iv), (i), (iii)", "(iv), (ii), (i)", "(i), (iii), (iv)", "(iii), (iv), (ii)"),
  ["B"],
  None)

at(5)

q(9, "System of Particles and Rotational Motion",
  p(r"If \(\vec{F}\) is the force acting on a particle having position vector \(\vec{r}\) and \(\vec{\tau}\) be the torque of this force about the origin, then:"),
  opts(r"\(\vec{r}\cdot\vec{\tau} > 0\) and \(\vec{F}\cdot\vec{\tau} < 0\)",
       r"\(\vec{r}\cdot\vec{\tau} = 0\) and \(\vec{F}\cdot\vec{\tau} = 0\)",
       r"\(\vec{r}\cdot\vec{\tau} = 0\) and \(\vec{F}\cdot\vec{\tau} \neq 0\)",
       r"\(\vec{r}\cdot\vec{\tau} \neq 0\) and \(\vec{F}\cdot\vec{\tau} = 0\)"),
  ["B"],
  p(r"\(\vec{\tau} = \vec{r}\times\vec{F} \Rightarrow \vec{r}\cdot\vec{\tau} = 0\), \(\vec{F}\cdot\vec{\tau} = 0\)"))

q(10, "Thermal Properties of Matter",
  p(r"The two ends of a rod of length L and a uniform cross-sectional area A are kept at two temperatures \(T_1\) and \(T_2\) (\(T_1 > T_2\)). The rate of heat transfer, \(\frac{dQ}{dt}\), through the rod in a steady state is given by:"),
  opts(r"\(\frac{dQ}{dt} = \frac{k(T_1 - T_2)}{LA}\)", r"\(\frac{dQ}{dt} = kLA(T_1 - T_2)\)",
       r"\(\frac{dQ}{dt} = \frac{kA(T_1 - T_2)}{L}\)", r"\(\frac{dQ}{dt} = \frac{kL(T_1 - T_2)}{A}\)"),
  ["C"],
  p(r"\(\frac{dQ}{dt} = \frac{kA(T_1 - T_2)}{L}\)"))

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A p-n photodiode is fabricated from a semiconductor with a band gap of 2.5 eV. It can detect a signal of wavelength:"),
  opts("4000 nm", "6000 nm", r"4000 \(\mathrm{\AA}\)", r"6000 \(\mathrm{\AA}\)"),
  ["C"],
  p(r"\(\lambda_{max} = \frac{hc}{E} = \frac{6.6\times10^{-34}\times3\times10^8}{2.5\times1.6\times10^{-19}} \simeq 5000\ \mathrm{\AA}\)",
    r"\(\lambda < \lambda_{max}\), so 4000 \(\mathrm{\AA}\) can be detected"))

at(6)

q(12, "Units and Measurement",
  p(r"If the dimensions of a physical quantity are given by \(M^a L^b T^c\), then the physical quantity will be:"),
  opts(r"Velocity if a = 1, b = 0, c = \(-\)1", r"Acceleration if a = 1, b = 1, c = \(-\)2",
       r"Force if a = 0, b = \(-\)1, c = \(-\)2", r"Pressure if a = 1, b = \(-\)1, c = \(-\)2"),
  ["D"],
  p(r"Pressure \(= \frac{MLT^{-2}}{L^2} = ML^{-1}T^{-2}\)", r"\(\Rightarrow a = 1, b = -1, c = -2\)."))

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is operated in common-emitter configuration at \(V_c\) = 2 V such that a change in the base current from 100 \(\mu\)A to 200 \(\mu\)A produces a change in the collector current from 5 mA to 10 mA. The current gain is:"),
  opts("100", "150", "50", "75"),
  ["C"],
  p(r"\(\Delta I_E = \Delta I_B + \Delta I_C\)", r"\(\beta = \frac{\Delta I_C}{\Delta I_B}\)",
    r"\(\Delta I_C = 5\times10^{-3}\) A", r"\(\Delta I_B = 100\times10^{-6}\) A",
    r"\(\beta = \frac{5}{100}\times1000 = 50\)"))

q(14, "Laws of Motion",
  p("The mass of a lift is 2000 kg. When the tension in the supporting cable is 28000 N, then its acceleration is:"),
  opts(r"4 ms<sup>-2</sup> upwards.", r"4 ms<sup>-2</sup> downwards.", r"14 ms<sup>-2</sup> upwards.", r"30 ms<sup>-2</sup> downwards."),
  ["A"],
  p("2000 a = 28000 - 20000 = 8000", r"\(a = \frac{8000}{2000} = 4\) ms<sup>-2</sup> upwards"))

at(7)

q(15, "System of Particles and Rotational Motion",
  p(r"Four identical thin rods each of mass M and length \(\ell\), form a square frame. Moment of inertia of this frame about an axis through the centre of the square and perpendicular to its plane is:"),
  opts(r"\(\frac{2}{3}M\ell^2\)", r"\(\frac{13}{3}M\ell^2\)", r"\(\frac{1}{3}M\ell^2\)", r"\(\frac{4}{3}M\ell^2\)"),
  ["D"],
  p(r"\(\frac{m\ell^2}{12} + \frac{m\ell^2}{4} = \frac{4m\ell^2}{12} = \frac{m\ell^2}{3}\)",
    r"Total M.I. \(= 4\times\frac{m\ell^2}{3}\)"))

q(16, "Waves",
  p("Each of the two strings of length 51.6 cm and 49.1 cm are tensioned separately by 20 N force. Mass per unit length of both the strings is same and equal to 1 g/m. When both the strings vibrate simultaneously the number of beats is:"),
  opts("7", "8", "3", "5"),
  ["A"],
  p(r"\(f_1 = \frac{1}{2\ell_1}\sqrt{\frac{T}{m}}\), \(f_2 = \frac{1}{2\ell_2}\sqrt{\frac{T}{m}}\), \(f_2 - f_1 = \frac{1}{2}\sqrt{\frac{T}{m}}\frac{(\ell_1 - \ell_2)}{\ell_1\ell_2}\)",
    r"\(\sqrt{\frac{T}{m}} = \sqrt{\frac{20}{10^{-3}}} = \sqrt{2}\times10^2 = 1.414\times100 = 141.4\)",
    r"\(\frac{\ell_1 - \ell_2}{\ell_1\ell_2} = \frac{(51.6 - 49.1)\times10^2}{51.6\times49.1} = \frac{2.5\times10^2}{50\times50} = \frac{1}{10}\)",
    r"\(\therefore\ f_2 - f_1 = \frac{1}{2}\times141.4\times\frac{1}{10} = 7\) beats"))

q(17, "Nuclei",
  p("The number of beta particles emitted by a radioactive substance is twice the number of alpha particles emitted by it. The resulting daughter is an:"),
  opts("isomer of parent", "isotone of parent", "isotope of parent", "isobar of parent"),
  ["C"],
  None)

at(8)

q(18, "Dual Nature of Radiation and Matter",
  p(r"The Figure shows a plot of photo current versus anode potential for a photo sensitive surface for three different radiations. Which one of the following is a <b>correct</b> statement?",
    img(18, 8, (450, 290, 800, 535), "graph of photo current against anode potential, with retarding potential to the left of the axis and anode potential to the right, showing three curves a, b and c that start at slightly different retarding potentials")),
  opts("curves (a) and (b) represent incident radiations of same frequency but of different intensities.",
       "curves (b) and (c) represent incident radiations of different frequencies and different intensities.",
       "curves (b) and (c) represent incident radiations of same frequency having same intensity.",
       "curves (a) and (b) represent incident radiations of different frequencies and different intensities."),
  ["A"],
  None)

q(19, "Gravitation",
  p(r"The Figure shows elliptical orbit of a planet m about the sun S. The shaded area SCD is twice the shaded area SAB. If \(t_1\) is the time for the planet to move from C to D and \(t_2\) is the time to move from A to B then:",
    img(19, 8, (430, 890, 830, 1100), "an elliptical orbit of planet m with the sun S at one focus, a small shaded sector SAB near one end of the major axis and a larger shaded sector SCD at the other end")),
  opts(r"\(t_1 = 4t_2\)", r"\(t_1 = 2t_2\)", r"\(t_1 = t_2\)", r"\(t_1 > t_2\)"),
  ["B"],
  p(r"SCD : \(A_1 - t_1\) (areal velocity constant)", r"SAB : \(A_2 - t_2\)",
    r"\(\frac{A_1}{t_1} = \frac{A_2}{t_2}\), \(t_1 = t_2\cdot\frac{A_1}{A_2}\), \(A_1 = 2A_2\)",
    r"\(\therefore\ t_1 = 2t_2\)"))

at(9)

q(20, "Thermal Properties of Matter",
  p(r"A black body at \(227^\circ\)C radiates heat at the rate of 7 Cals/cm<sup>2</sup>s. At a temperature of \(727^\circ\)C, the rate of heat radiated in the same units will be:"),
  opts("50", "112", "80", "60"),
  ["B"],
  p(r"\(E = \sigma T^4\)", r"\(\frac{E_2}{E_1} = \left(\frac{T_2}{T_1}\right)^4 = \left(\frac{1000}{500}\right)^4 = 16\)",
    r"\(T_1 = 500\) K", r"\(T_2 = 1000\) K", r"\(\therefore\ E_2 = 16\times7 = 112\) cal/cm<sup>2</sup> s."))

q(21, "Waves",
  p("The driver of a car travelling with speed 30 m/sec towards a hill sounds a horn of frequency 600 Hz. If the velocity of sound in air is 330 m/s, the frequency of reflected sound as heard by driver is:"),
  opts("555.5 Hz", "720 Hz", "500 Hz", "550 Hz"),
  ["B"],
  p(r"\(f' = \frac{v}{v - 30}f\), \(f'' = \frac{v + 30}{v}f'\)",
    r"\(f'' = \frac{v + 30}{v - 30}f = \frac{360}{300}\times600 = 720\) Hz"))

q(22, "Current Electricity",
  p(r"A wire of resistance 12 ohms per meter is bent to form a complete circle of radius 10 cm. The resistance between its two diametrically opposite points, A and B as shown in the Figure, is:",
    img(22, 9, (500, 1150, 740, 1330), "a circle with two diametrically opposite points A on the left and B on the right")),
  opts(r"3 \(\Omega\)", r"6\(\pi\) \(\Omega\)", r"6 \(\Omega\)", r"0.6\(\pi\) \(\Omega\)"),
  ["A"],
  p(img(22, 10, (250, 216, 800, 440), "the equivalent circuit of two 6 ohm resistors in parallel between A and B, beside the circle with its two semicircular halves of length pi R"),
    r"\(2\pi R \longrightarrow 12\ \Omega\)", r"\(\therefore\ R = \frac{6\times6}{12} = 3\ \Omega\)"))

at(10)

q(23, "Electromagnetic Induction",
  p(r"A rectangular, a square, a circular and an elliptical loop, all in the (x - y) plane, are moving out of a uniform magnetic field with a constant velocity, \(\vec{V} = v\hat{i}\). The magnetic field is directed along the negative z axis direction. The induced <b>emf</b>, during the passage of these loops, out of the field region, will not remain constant for:"),
  opts("the circular and the elliptical loops.", "only the elliptical loop.", "any of the four loops.", "the rectangular, circular and elliptical loops."),
  ["A"],
  None,
  note="Answer: the source prints (3) (its working says the area in the field decreases for all loops), but (1) is correct and is the official AIPMT 2009 answer: for the rectangular and square loops the length of the side cutting the field lines is constant, so the emf Blv stays constant while leaving the field; for the circular and elliptical loops the cutting length keeps changing, so the emf is not constant. Source solution dropped.")

q(24, "Moving Charges and Magnetism",
  p(r"A galvanometer having a coil resistance of 60 \(\Omega\) shows full scale deflection when a current of 1.0 amp passes through it. It can be converted into an ammeter to read currents upto 5.0 amp by:"),
  opts(r"putting in series a resistance of 15 \(\Omega\)", r"putting in series a resistance of 240 \(\Omega\)",
       r"putting in parallel a resistance of 15 \(\Omega\)", r"putting in parallel a resistance of 240 \(\Omega\)"),
  ["C"],
  p(r"G = 60 \(\Omega\), \(I_g\) = 1.0 A, I = 5 A.", r"\(I_g G = (I - I_g)S\)",
    r"\(S = \frac{I_g G}{I - I_g} = \frac{1}{5 - 1}\times60 = 15\ \Omega\)", r"putting 15 \(\Omega\) in parallel."))

at(11)

q(25, "Alternating Current",
  p(r"Power dissipated in an LCR series circuit connected to an a.c source of <b>emf</b> \(\varepsilon\) is:"),
  opts(r"\(\frac{\varepsilon^2\sqrt{R^2 + \left(L\omega - \frac{1}{C\omega}\right)^2}}{R}\)",
       r"\(\frac{\varepsilon^2\left[R^2 + \left(L\omega - \frac{1}{C\omega}\right)^2\right]}{R}\)",
       r"\(\frac{\varepsilon^2 R}{\sqrt{R^2 + \left(L\omega - \frac{1}{C\omega}\right)^2}}\)",
       r"\(\frac{\varepsilon^2 R}{\left[R^2 + \left(L\omega - \frac{1}{C\omega}\right)^2\right]}\)"),
  ["D"],
  p(r"Power dissipated in series LCR: \(P = I^2R = \frac{\varepsilon^2}{|Z|^2}R = \frac{\varepsilon^2 R}{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}\)"))

q(26, "Electrostatic Potential and Capacitance",
  p(r"Three concentric spherical shells have radii a, b and c (a &lt; b &lt; c) and have surface charge densities \(\sigma\), \(-\sigma\) and \(\sigma\) respectively. If \(V_A\), \(V_B\) and \(V_C\) denote the potentials of the three shells, then for c = a + b, we have:"),
  opts(r"\(V_C = V_B \neq V_A\)", r"\(V_C \neq V_B \neq V_A\)", r"\(V_C = V_B = V_A\)", r"\(V_C = V_A \neq V_B\)"),
  ["D"],
  p("c = a + b.",
    img(26, 11, (820, 860, 1000, 1050), "three concentric circles of radii a, b and c labelled A, B and C"),
    r"\(V_A = \frac{\sigma a}{\varepsilon_0} - \frac{\sigma b}{\varepsilon_0} + \frac{\sigma c}{\varepsilon_0} = \frac{\sigma}{\varepsilon_0}[c - (b - a)]\)",
    r"\(V_B = \frac{-\sigma b}{\varepsilon_0} + \frac{1}{4\pi\varepsilon_0}\cdot\frac{\sigma\times4\pi a^2}{b} + \frac{\sigma c}{\varepsilon_0} = \frac{\sigma}{\varepsilon_0}\left[c - \frac{b^2 - a^2}{b}\right]\)",
    r"\(V_C = \frac{\sigma c}{\varepsilon_0} - \frac{1}{4\pi\varepsilon_0}\cdot\frac{\sigma\times4\pi b^2}{c} + \frac{1}{4\pi\varepsilon_0}\cdot\frac{\sigma\times4\pi a^2}{c} = \frac{\sigma}{\varepsilon_0}\left[c - \frac{b^2 - a^2}{c}\right] = \frac{\sigma}{\varepsilon_0}[c - (b - a)]\)",
    r"\(V_A = V_C \neq V_B\)"))

at(12)

q(27, "Work, Energy and Power",
  p(r"An engine pumps water continuously through a hose. Water leaves the hose with a velocity v and m is the mass per unit length of the water jet. What is the rate at which kinetic energy is imparted to water?"),
  opts(r"\(mv^2\)", r"\(\frac{1}{2}mv^2\)", r"\(\frac{1}{2}m^2v^2\)", r"\(\frac{1}{2}mv^3\)"),
  ["D"],
  p("m : mass per unit length",
    r"\(\therefore\) rate of mass per sec \(= \frac{mx}{t} = mv\).",
    r"Rate of K.E. \(= \frac{1}{2}(mv)v^2 = \frac{1}{2}mv^3\)"))

q(28, "Magnetism and Matter",
  p(r"A bar magnet having a magnetic moment of \(2\times10^4\) JT<sup>-1</sup> is free to rotate in a horizontal plane. A horizontal magnetic field B = \(6\times10^{-4}\) T exists in the space. The work done in taking the magnet slowly from a direction parallel to the field to a direction \(60^\circ\) from the field is:"),
  opts("12 J", "6 J", "2 J", "0.6 J"),
  ["B"],
  p(r"Work done = MB(\(\cos\theta_1 - \cos\theta_2\))",
    r"\(= MB\left(1 - \frac{1}{2}\right) = \frac{2\times10^4\times6\times10^{-4}}{2} = 6\) J"))

q(29, "Atoms",
  p(r"In a Rutherford scattering experiment when a projectile of charge \(z_1\) and mass \(M_1\) approaches a target nucleus of charge \(z_2\) and mass \(M_2\), the distance of closest approach is \(r_0\). The energy of the projectile is:"),
  opts(r"directly proportional to \(z_1 z_2\)", r"inversely proportional to \(z_1\)",
       r"directly proportional to mass \(M_1\)", r"directly proportional to \(M_1\times M_2\)"),
  ["A"],
  None)

q(30, "Dual Nature of Radiation and Matter",
  p("Monochromatic light of wavelength 667 nm is produced by a helium neon laser. The power emitted is 9 mW. The number of photons arriving per sec. On the average at a target irradiated by this beam is:"),
  opts(r"\(3\times10^{16}\)", r"\(9\times10^{15}\)", r"\(3\times10^{19}\)", r"\(9\times10^{17}\)"),
  ["A"],
  p(r"\(\lambda = 667\times10^{-9}\) m, \(P = 9\times10^{-3}\) W",
    r"\(P = \frac{Nhc}{\lambda}\), N : No. of photons emitted/sec.",
    r"\(N = \frac{9\times10^{-3}\times667\times10^{-9}}{6.6\times10^{-34}\times3\times10^8} = \frac{9\times6.67\times10^{-10}}{3\times6.6\times10^{-26}} \simeq 3\times10^{16}\)/sec"))

at(13)

q(31, "Waves",
  p("A wave in a string has an amplitude of 2 cm. The wave travels in the + ve direction of x axis with a speed of 128 m/sec. and it is noted that 5 complete waves fit in 4 m length of the string. The equation describing the wave is:"),
  opts(r"y = (0.02) m sin (15.7x \(-\) 2010t)", r"y = (0.02) m sin (15.7x + 2010t)",
       r"y = (0.02) m sin (7.85x \(-\) 1005t)", r"y = (0.02) m sin (7.85x + 1005t)"),
  ["C"],
  p(r"A = 2 cm, \(\frac{\omega}{k} = 128\) ms<sup>-1</sup>, \(5\lambda = 4\), \(\lambda = \frac{4}{5}\) m",
    r"\(y = A\sin(kx - \omega t)\)",
    r"\(k = \frac{2\pi}{\lambda} = \frac{2\pi\times5}{4} = \frac{31.4}{4} = 7.85\)",
    r"\(\omega = 128\times7.85 = 1005\)",
    r"\(y = 0.02\) m sin (7.85x \(-\) 1005 t)"))

q(32, "Oscillations",
  p("Which one of the following equations of motion represents simple harmonic motion?",
    r"Where k, \(k_0\), \(k_1\) and a are all positive."),
  opts("acceleration = −k(x + a)", "acceleration = k(x + a)", "acceleration = kx", r"acceleration = \(-k_0 x + k_1 x^2\)"),
  ["A"],
  p(r"\(a = -kX\), \(X = x + a\)."))

at(14)

q(33, "Current Electricity",
  p(r"A student measures the terminal potential difference (V) of a cell (of <b>emf</b> \(\in\) and internal resistance r) as a function of the current (I) flowing through it. The slope, and intercept, of the graph between V and I, then, respectively, equal:"),
  opts(r"\(-r\) and \(\in\)", r"r and \(-\in\)", r"\(-\in\) and r", r"\(\in\) and \(-r\)"),
  ["A"],
  p(r"V + ir = E", r"\(V = V_A - V_B\)", r"E - ir",
    r"\(\frac{\partial V}{\partial i} = -r\), i = 0, v = E",
    r"\(\therefore\) slope = \(-r\), intercept = E"))

q(34, "Magnetism and Matter",
  p("If a diamagnetic substance is brought near the north or the south pole of a bar magnet, it is:"),
  opts("repelled by the north pole and attracted by the south pole", "attracted by the north pole and repelled by the south pole",
       "attracted by both the poles", "repelled by both the poles"),
  ["D"],
  None)

q(35, "Motion in a Straight Line",
  p(r"A bus is moving with a speed of 10 ms<sup>-1</sup> on a straight road. A scooterist wishes to overtake the bus in 100 s. If the bus is at a distance of 1 km from the scooterist, with what speed should the scooterist chase the bus?"),
  opts(r"40 ms<sup>-1</sup>", r"25 ms<sup>-1</sup>", r"10 ms<sup>-1</sup>", r"20 ms<sup>-1</sup>"),
  ["D"],
  p(r"Let v be the relative velocity of scooter w.r.t bus",
    r"\(v = v_S - v_B\)",
    r"\(\therefore\ v_S = v + v_B\), \(v = \frac{1000}{100} = 10\) ms<sup>-1</sup>",
    r"\(\therefore\) velocity of scooter = 20 ms<sup>-1</sup>"))

q(36, "Mechanical Properties of Solids",
  p(r"Sodium has body centred packing. Distance between two nearest atoms is 3.7 \(\mathrm{\AA}\). The lattice parameter is:"),
  opts(r"4.3 \(\mathrm{\AA}\)", r"3.0 \(\mathrm{\AA}\)", r"8.6 \(\mathrm{\AA}\)", r"6.8 \(\mathrm{\AA}\)"),
  ["A"],
  p(r"\(3.7 = \frac{\sqrt{3}}{2}a\)", r"\(a = \frac{2\times3.7}{\sqrt{3}} = 4.3\ \mathrm{\AA}\)"),
  note="Syllabus: Solid State (crystal packing; not in the NEET 2026 syllabus)")

at(15)

q(37, "Thermodynamics",
  p("The internal energy change in a system that has absorbed 2 Kcals of heat and done 500 J of work is:"),
  opts("6400 J", "5400 J", "7900 J", "8900 J"),
  ["C"],
  p(r"Q = \(\Delta U\) + W", r"\(\Delta U = Q - W = 2\times4.2\times1000 - 500 = 8400 - 500\)", "= 7900 J"))

q(38, "Electrostatic Potential and Capacitance",
  p("Three capacitors each of capacitance C and of breakdown voltage V are joined in series. The capacitance and breakdown voltage of the combination will be:"),
  opts(r"3C, \(\frac{V}{3}\)", r"\(\frac{C}{3}\), 3V", "3C, 3V", r"\(\frac{C}{3}\), \(\frac{V}{3}\)"),
  ["B"],
  p("Q = CV", r"\(V_{eff} = V + V + V = 3V\)",
    r"\(\frac{1}{C_{eff}} = \frac{1}{C} + \frac{1}{C} + \frac{1}{C} \Rightarrow C_{eff} = \frac{C}{3}\)",
    r"\(\left(\frac{C}{3}, 3V\right)\)"))

q(39, "Laws of Motion",
  p(r"An explosion blows a rock into three parts. Two parts go off at right angles to each other. These two are, 1 kg first part moving with a velocity of 12 ms<sup>-1</sup> and 2 kg second part moving with a velocity of 8 ms<sup>-1</sup>. If the third part flies off with a velocity of 4 ms<sup>-1</sup>, its mass would be:"),
  opts("7 kg", "17 kg", "3 kg", "5 kg"),
  ["D"],
  p(img(39, 16, (670, 225, 980, 415), "momentum vectors: 1 kg at 12 m/s along +x, 2 kg at 8 m/s along +y, and the third part M moving at angle theta below the negative x axis"),
    r"\(Mv\cos\theta = 12\)", r"\(Mv\sin\theta = 16\)", r"\(\tan\theta = \frac{16}{12} = \frac{4}{3}\)",
    r"\(M = \frac{12\times5}{4\times3} = \frac{60}{12} = 5\) kg"))

at(16)

q(40, "Motion in a Straight Line",
  p(r"A particle starts its motion from rest under the action of a constant force. If the distance covered in first 10 seconds is \(S_1\) and that covered in the first 20 seconds is \(S_2\), then:"),
  opts(r"\(S_2 = 3S_1\)", r"\(S_2 = 4S_1\)", r"\(S_2 = S_1\)", r"\(S_2 = 2S_1\)"),
  ["B"],
  p(r"\(s_1 = \frac{1}{2}a\times t_1^2\), \(s_2 = \frac{1}{2}a\times t_2^2\)",
    r"\(\therefore\ \frac{s_1}{s_2} = \left(\frac{t_1}{t_2}\right)^2 = \left(\frac{10}{20}\right)^2 = \frac{1}{4}\)",
    r"\(s_2 = 4s_1\)"))

q(41, "Work, Energy and Power",
  p(r"A body of mass 1 kg is thrown upwards with a velocity 20 m/s. It momentarily comes to rest after attaining a height of 18 m. How much energy is lost due to air friction? (g = 10 m/s<sup>2</sup>)"),
  opts("30 J", "40 J", "10 J", "20 J"),
  ["D"],
  p(r"\(\frac{1}{2}mv^2 - mgh = \frac{1}{2}\times1\times400 - 1\times18\times10\)", "= 200 - 180 = 20 J"))

q(42, "Electromagnetic Induction",
  p(r"A conducting circular loop is placed in a uniform magnetic field 0.04 T with its plane perpendicular to the magnetic field. The radius of the loop starts shrinking at 2 mm/s. The induced emf in the loop when the radius is 2 cm is:"),
  opts(r"4.8\(\pi\) \(\mu\)V", r"0.8\(\pi\) \(\mu\)V", r"1.6\(\pi\) \(\mu\)V", r"3.2\(\pi\) \(\mu\)V"),
  ["D"],
  p(r"\(e = -B\frac{d}{dt}(\pi r^2) = -B\pi\,2r\frac{dr}{dt}\)",
    r"r = 2 cm, \(e = -0.04\times3.14\times2\times2\times10^{-2}\times2\times10^{-3} = -0.04\times25.12\times10^{-7}\)",
    r"\(= 100.48\times10^{-7} = 32\pi\times10^{-7} = 3.2\pi\times10^{-6}\) V \(= 3.2\pi\ \mu\)V"))

at(17)

q(43, "Moving Charges and Magnetism",
  p(r"The magnetic force acting on a charged particle of charge \(-2\ \mu\)C in a magnetic field of 2T acting in y direction, when the particle velocity is \((2\hat{i} + 3\hat{j})\times10^6\) ms<sup>-1</sup>, is:"),
  opts("4 N is z direction", "8 N is y direction", "8 N in z direction", "8 N in −z direction"),
  ["D"],
  p(r"\(\vec{F} = q(\vec{V}\times\vec{B}) = -2\times10^{-6}\) C \([2\times2\times10^6] = -8\) N z-axis"))

q(44, "System of Particles and Rotational Motion",
  p(r"Two bodies of mass 1 kg and 3 kg have position vectors \(\hat{i} + 2\hat{j} + \hat{k}\) and \(-3\hat{i} - 2\hat{j} + \hat{k}\), respectively. The centre of mass of this system has a position vector:"),
  opts(r"\(-2\hat{i} - \hat{j} + \hat{k}\)", r"\(2\hat{i} - \hat{j} - 2\hat{k}\)", r"\(-\hat{i} + \hat{j} + \hat{k}\)", r"\(-2\hat{i} + 2\hat{k}\)"),
  ["A"],
  p(r"\(\vec{R} = \frac{m_1\vec{R}_1 + m_2\vec{R}_2}{m_1 + m_2} = \frac{1}{4}[-8\hat{i} - 4\hat{j} + 4\hat{k}] = -2\hat{i} - \hat{j} + \hat{k}\)"))

q(45, "Electrostatic Potential and Capacitance",
  p(r"The electric potential at a point (x, y, z) is given by \(V = -x^2y - xz^3 + 4\). The electric field \(\vec{E}\) at that point is:"),
  opts(r"\(\vec{E} = \hat{i}\,2xy + \hat{j}\,(x^2 + y^2) + \hat{k}\,(3xz - y^2)\)",
       r"\(\vec{E} = \hat{i}\,z^3 + \hat{j}\,xyz + \hat{k}\,z^2\)",
       r"\(\vec{E} = \hat{i}\,(2xy - z^3) + \hat{j}\,xu^2 + \hat{k}\,3z^2x\)",
       r"\(\vec{E} = \hat{i}\,(2xy + z^3) + \hat{j}\,x^2 + \hat{k}\,3xz^2\)"),
  ["D"],
  p(r"\(\vec{E} = -\frac{\partial V}{\partial r} = \left[-\frac{\partial V}{\partial x}\hat{i} - \frac{\partial V}{\partial y}\hat{j} - \frac{\partial V}{\partial z}\hat{k}\right]\)",
    r"\(= (2xy + z^3)\hat{i} + \hat{j}x^2 + \hat{k}\,3xz^2\)"))

at(18)

q(46, "Current Electricity",
  p(r"The mean free path of electrons in a metal is \(4\times10^{-8}\) m. The electric field which can given on an average 2 eV energy to an electron in the metal will be in units of V/m:"),
  opts(r"\(5\times10^{-11}\)", r"\(8\times10^{-11}\)", r"\(5\times10^7\)", r"\(8\times10^7\)"),
  ["C"],
  p(r"\(E = \frac{V}{d} = \frac{2}{4\times10^{-8}} = 0.5\times10^8 = 5\times10^7\) Vm<sup>-1</sup>"))

q(47, "Atoms",
  p("The ionization energy of the electron in the hydrogen atom in its ground state is 13.6 eV. The atoms are excited to higher energy levels to emit radiations of 6 wavelengths. Maximum wavelength of emitted radiation corresponds to the transition between:"),
  opts("n = 3 to n = 1 states", "n = 2 to n = 1 states", "n = 4 to n = 3 states", "n = 3 to n = 2 states"),
  ["C"],
  p(r"\(\frac{n(n - 1)}{2} = 6\)", r"\(n^2 - n - 12 = 0\)", "(n - 4)(n + 3) = 0 or n = 4",
    "The longest wavelength corresponds to the smallest energy gap, n = 4 to n = 3."))

at(19)

q(48, "Moving Charges and Magnetism",
  p("Under the influence of a uniform magnetic field, a charged particle moves with constant speed V in a circle of radius R. The time period of rotation of the particle:"),
  opts("depends on R and not on V", "is independent of both V and R", "depends on both V and R", "depends on V and not on R"),
  ["B"],
  p(r"\(T = \frac{2\pi m}{qB}\)"))

q(49, "Electromagnetic Waves",
  p(r"The electric field part of an electromagnetic wave in a medium is represented by \(E_x = 0\);",
    r"\(E_y = 2.5\ \frac{N}{C}\cos\left[\left(2\pi\times10^6\ \frac{rad}{m}\right)t - \left(\pi\times10^{-2}\ \frac{rad}{s}\right)x\right]\);",
    r"\(E_z = 0\). The wave is:"),
  opts(r"moving along x direction with frequency \(10^6\) Hz and wave length 100 m.",
       r"moving along x direction with frequency \(10^6\) Hz and wave length 200 m.",
       r"moving along \(-\)x direction with frequency \(10^6\) Hz and wave length 200 m.",
       r"moving along y direction with frequency \(2\pi\times10^6\) Hz and wave length 200 m."),
  ["B"],
  p(r"\(E_y = E_0\cos(\omega t - kx)\)",
    r"\(\omega = 2\pi f = 2\pi\times10^6\), \(\therefore\ f = 10^6\) Hz",
    r"\(\frac{2\pi}{\lambda} = k = \pi\times10^{-2}\) m<sup>-1</sup>, \(\lambda = 200\) m"))

q(50, "Oscillations",
  p("A block of mass M is attached to the lower end of a vertical spring. The spring is hung from a ceiling and has force constant value k. The mass is released from rest with the spring initially unstretched. The maximum extension produced in the length of the spring will be:"),
  opts("2 Mg/k", "4 Mg/k", "Mg/2k", "Mg/k"),
  ["A"],
  None,
  note="Answer: the source gives (4) Mg/k, which is the equilibrium extension (ka = mg), not the maximum. Released from rest with the spring unstretched, energy conservation gives Mg x = (1/2) k x^2, so the maximum extension is x = 2Mg/k, option (1). Source solution dropped.")

paper.save()
