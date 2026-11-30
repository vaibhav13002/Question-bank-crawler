"""16 Apr 2018 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-16-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"A charge q is spread uniformly over an insulated loop of radius r. If it is rotated with an angular velocity \(\omega\) with respect to normal axis then the magnetic moment of the loop is -"),
  opts(r"\(\frac{1}{2}q\omega r^2\)", r"\(\frac{4}{3}q\omega r^2\)", r"\(\frac{3}{2}q\omega r^2\)", r"\(q\omega r^2\)"),
  ["A"],
  p("Magnetic moment,",
    r"\(\mu = IA = \frac{qv}{2\pi r}(\pi r^2)\)",
    r"or, \(\mu = \frac{qv\omega}{2\pi r}(\pi r^2) = \frac{1}{2}qr^2\omega\)"))

q(2, "Current Electricity",
  p(r"A heating element has a resistance of \(100\,\Omega\) at room temperature. When it is connected to a supply of 220 V, a steady current of 2 A passes in it and temperature is \(500^\circ\text{C}\) more than room temperature. What is the temperature coefficient of resistance of the heating element ?"),
  opts(r"\(1 \times 10^{-4}\,{}^\circ\text{C}^{-1}\)", r"\(5 \times 10^{-4}\,{}^\circ\text{C}^{-1}\)",
       r"\(2 \times 10^{-4}\,{}^\circ\text{C}^{-1}\)", r"\(0.5 \times 10^{-4}\,{}^\circ\text{C}^{-1}\)"),
  ["C"],
  p(r"Resistance after temperature increases by \(500^\circ\text{C}\) i.e., \(R_t = \frac{V}{I} = \frac{220}{2} = 110\,\Omega\)",
    r"\(R_0 = 100\) (given), temperature coefficient of resistance \(\alpha = ?\)",
    r"Using \(R_t = R_0(1 + \alpha t)\)",
    r"\(110 = 100(1 + \alpha \times 500)\)",
    r"\(\alpha = \frac{10}{100 \times 500}\)",
    r"or, \(\alpha = 2 \times 10^{-4}\,{}^\circ\text{C}^{-1}\)"))

q(3, "Motion in a Plane",
  p(r"Let \(\vec{A} = (\hat{i} + \hat{j})\) and \(\vec{B} = (\hat{i} - \hat{j})\). The magnitude of a coplanar vector \(\vec{C}\) such that \(\vec{A}\cdot\vec{C} = \vec{B}\cdot\vec{C} = \vec{A}\cdot\vec{B}\) is given by"),
  opts(r"\(\sqrt{\frac{5}{9}}\)", r"\(\sqrt{\frac{10}{9}}\)", r"\(\sqrt{\frac{20}{9}}\)", r"\(\sqrt{\frac{9}{12}}\)"),
  ["A"],
  p(r"If \(\vec{C} = a\hat{i} + b\hat{j}\) then",
    r"\(\vec{A}\cdot\vec{C} = \vec{A}\cdot\vec{B}\)",
    r"\(a + b = 1\) ...(i)",
    r"\(\vec{B}\cdot\vec{C} = \vec{A}\cdot\vec{B}\)",
    r"\(2a - b = 1\) ...(ii)",
    r"Solving equation (i) and (ii) we get \(a = \frac{1}{3},\ b = \frac{2}{3}\)",
    r"\(\therefore\) Magnitude of coplanar vector, \(|\vec{C}| = \sqrt{\frac{1}{9} + \frac{4}{9}} = \sqrt{\frac{5}{9}}\)"))

q(4, "Laws of Motion",
  p(r"Two particles of the same mass are moving in circular orbits because of force, given by \(f(r) = \frac{-16}{r} - r^3\)",
    "The first particle is at a distance r = 1, and the second, at r = 4. The best estimate for the ratio of kinetic energies of the first and the second particle is closest to -"),
  opts(r"\(10^{-1}\)", r"\(6 \times 10^{-2}\)", r"\(6 \times 10^{2}\)", r"\(3 \times 10^{-3}\)"),
  ["B"],
  p("As the particles moving in circular orbits, So",
    r"\(\frac{mv^2}{r} = \frac{16}{r} + r^3\)",
    "Kinetic energy,",
    r"\(KE_0 = \frac{1}{2}mv^2 = \frac{1}{2}[16 + r^4]\)",
    r"For first particle, r = 1, \(K_1 = \frac{1}{2}(16 + 1)\)",
    r"Similarly, for second particle, r = 4, \(K_2 = \frac{1}{2}(16 + 256)\)",
    r"\(\therefore \frac{K_1}{K_2} = \frac{\frac{16+1}{2}}{\frac{16+256}{2}} = \frac{17}{272} = 6 \times 10^{-2}\)"))

at(2)

q(5, "Nuclei",
  p(r"At some instant, a radioactive sample \(S_1\) having an activity \(5\,\mu\text{Ci}\) has twice the number of nuclei as another sample \(S_2\) which has an activity of \(10\,\mu\text{Ci}\). The half lives of \(S_1\) and \(S_2\) are -"),
  opts("10 years and 20 years, respectively", "5 years and 20 years, respectively",
       "20 years and 10 years, respectively", "20 years and 5 years, respectively"),
  ["B"],
  p(r"Given : \(N_1 = 2N_2\)",
    r"Activity of radioactive substance \(= \lambda N\)",
    r"Half life period \(t = \frac{\ln 2}{\lambda}\) or, \(\lambda = \frac{\ln 2}{t}\)",
    r"\(\lambda_1 N_1 = \frac{\ln 2}{t_1} \times N_1 = 5\,\mu\text{Ci}\) ...(i)",
    r"\(\lambda_2 N_2 = \frac{\ln 2}{t_2} \times N_2 = 10\,\mu\text{Ci}\) ...(ii)",
    "Dividing equation (ii) by (i)",
    r"\(\frac{t_1}{t_2} \times \frac{N_2}{N_1} = 2\)",
    r"\(\frac{t_2}{t_1} \times \frac{N_1}{N_2} = \frac{1}{2}\)",
    r"\(\frac{t_2}{t_1} = \frac{1}{4} \Rightarrow t_1 = 4t_2\)",
    r"i.e., Half life of \(S_1\) is four times of sample \(S_2\). Hence 5 years and 20 years."))

q(6, "Current Electricity",
  p(r"In a circuit for finding the resistance of a galvanometer by half deflection method, a 6 V battery and high resistance of \(11\,\text{k}\Omega\) are used. The figure of merit of the galvanometer is \(60\,\mu\text{A}\)/division. In the absence of shunt resistance, the galvanometer produces a deflection of \(\theta = 9\) divisions when current flows in the circuit. The value of the shunt resistance that can cause the deflection of \(\theta/2\), is closest to -"),
  opts(r"\(55\,\Omega\)", r"\(110\,\Omega\)", r"\(220\,\Omega\)", r"\(550\,\Omega\)"),
  ["B"],
  p(r"Figure of merit of a galvanometer is the current required to produce a deflection of one division in the galvanometer i.e., figure of merit \(= \frac{1}{\theta}\)",
    r"\(I = \frac{\varepsilon}{R + G}\), \(G = \frac{1}{9}\,\text{k}\Omega\)",
    r"\(\frac{1}{2} = \frac{\varepsilon}{R + \frac{GS}{G+S}} \times \frac{S}{S+G} \Rightarrow \frac{1}{2} = \frac{\varepsilon S}{R(S+G) + GS}\)",
    r"\(S = \frac{RG \times \frac{1}{2}}{\varepsilon - \frac{(R+G)I}{2}}\)",
    img(6, 13, (185, 745, 540, 985), "two circuits: on the left a battery E, resistor R and galvanometer G carry current I; on the right the same circuit with a shunt resistor S connected across the galvanometer, which now carries current I/2"),
    r"\(S = \frac{11 \times 10^3 \times \frac{1}{2} \times 10^2 \times 270 \times 10^{-6}}{6 - \left(\frac{6}{2}\right)} = 110\,\Omega\)"))

q(7, "Work, Energy and Power",
  p(r"A body of mass m starts moving from rest along x-axis so that its velocity varies as \(v = a\sqrt{s}\) where a is a constant and s is the distance covered by the body. The total work done by all the forces acting on the body in the first second after the start of the motion is -"),
  opts(r"\(\frac{1}{8}ma^4t^2\)", r"\(4ma^4t^2\)", r"\(8ma^4t^2\)", r"\(\frac{1}{4}ma^4t^2\)"),
  ["A"],
  p(r"From question, \(v = a\sqrt{s} = \frac{ds}{dt}\)",
    r"or, \(2\sqrt{s} = at \Rightarrow s = \frac{a^2t^2}{4}\)",
    r"\(F = m \times \frac{a^2}{2}\)",
    r"Work done \(= \frac{ma^2}{2} \times \frac{a^2t^2}{4} = \frac{1}{8}ma^4t^2\)"))

q(8, "System of Particles and Rotational Motion",
  p(r"A thin circular disc is in the xy plane as shown in the figure. The ratio of its moment of inertia about z and z' axes will be",
    img(8, 2, (740, 165, 1000, 375), "a thin circular disc in the xy plane centred at the origin O, with the z axis vertical through O and the z' axis a vertical line parallel to z touching the edge of the disc")),
  opts("1 : 2", "1 : 4", "1 : 3", "1 : 5"),
  ["C"],
  p("As we know, moment of inertia of a disc about an axis passing through C.G. and perpendicular to its plane,",
    r"\(I_z = \frac{mR^2}{2}\)",
    "Moment of inertia of a disc about a tangential axis perpendicular to its own plane,",
    r"\(I_{z'} = \frac{3}{2}mR^2\)",
    r"\(\therefore I_z / I_{z'} = \frac{mR^2}{2} \Big/ \frac{3mR^2}{2} = 1/3\)"))

q(9, "Mechanical Properties of Fluids",
  p(r"A small soap bubble of radius 4 cm is trapped inside another bubble of radius 6 cm without any contact. Let \(P_2\) be the pressure inside the inner bubble and \(P_0\), the pressure outside the outer bubble. Radius of another bubble with pressure difference \(P_2 - P_0\) between its inside the outside would be -"),
  opts("6 cm", "12 cm", "4.8 cm", "2.4 cm"),
  ["D"],
  p("Clearly from figure,",
    r"\(P_2 = P_0 + \frac{4T}{6} + \frac{4T}{4}\)",
    r"or, \(P_2 - P_0 = \frac{4T}{6} + \frac{4T}{4}\) ...(i)",
    r"Let r be the radius of bubble with pressure difference \(P_2 - P_0\) so,",
    r"\(P_2 - P_0 = \frac{4T}{r}\) ...(ii)",
    img(9, 13, (770, 790, 1000, 985), "two concentric soap bubbles, the outer of radius 6 at pressure P0 outside it and the inner of radius 4 containing pressure P2"),
    r"From eq<sup>n</sup> (i) and (ii),",
    r"\(\frac{4T}{r} = \frac{4T}{6} + \frac{4T}{4}\)",
    r"\(\Rightarrow \frac{1}{r} = \frac{1}{6} + \frac{1}{4}\)",
    r"\(\Rightarrow r = 2.4\ \text{cm}\)"))

q(10, "Atoms",
  p(r"The de-Broglie wavelength (\(\lambda_B\)) associated with the electron orbiting in the second excited state of hydrogen atom is related to that in the ground state (\(\lambda_G\)) by -"),
  opts(r"\(\lambda_B = \lambda_G/3\)", r"\(\lambda_B = \lambda_G/2\)", r"\(\lambda_B = 2\lambda_G\)", r"\(\lambda_B = 3\lambda_G\)"),
  ["D"],
  p(r"de-Broglie wavelength, \(\lambda = \frac{h}{P}\)",
    r"\(\frac{\lambda_B}{\lambda_G} = \frac{P_G}{P_B} = \frac{mv_G}{mv_B}\)",
    r"Speed of electron \(v \propto \frac{z}{n}\)",
    r"So, \(\frac{\lambda_B}{\lambda_G} = \frac{n_B}{n_G} = \frac{3}{1}\)",
    r"\(\Rightarrow \lambda_B = 3\lambda_G\)"))

q(11, "Electromagnetic Induction",
  p(r"A coil of cross-sectional area A having n turns is placed in a uniform magnetic field B. When it is rotated with an angular velocity \(\omega\), the maximum e.m.f. induced in the coil will be -"),
  opts(r"\(nBA\omega\)", r"\(\frac{3}{2}nBA\omega\)", r"\(3nBA\omega\)", r"\(\frac{1}{2}nBA\omega\)"),
  ["A"],
  p("Induced emf in a coil,",
    r"\(e = -\frac{d\phi}{dt} = NBA\omega \sin\omega t\)",
    r"Also, \(e = e_0 \sin\omega t\)",
    r"\(\therefore\) Maximum emf induced, \(e_0 = nBA\omega\)"))

q(12, "Wave Optics",
  p(r"Unpolarized light of intensity I is incident on a system of two polarizers, A followed by B. The intensity of emergent light is \(\frac{I}{2}\). If a third polarizer C is placed between A and B, the intensity of emergent light is reduced to \(\frac{I}{3}\). The angle between the polarizers A and C is \(\theta\). Then -"),
  opts(r"\(\cos\theta = \left(\frac{2}{3}\right)^{1/4}\)", r"\(\cos\theta = \left(\frac{1}{3}\right)^{1/4}\)",
       r"\(\cos\theta = \left(\frac{1}{3}\right)^{1/2}\)", r"\(\cos\theta = \left(\frac{2}{3}\right)^{1/2}\)"),
  ["A"],
  p("Polariser A and B have same alignment of transmission axis.",
    r"Lets assume polarizer C is introduced at \(\theta\) angle.",
    r"\(\frac{1}{2}\cos^2\theta \times \cos^2\theta = \frac{1}{3}\)",
    r"or, \(\cos^4\theta = \frac{2}{3} \Rightarrow \cos\theta = \left(\frac{2}{3}\right)^{1/4}\)"))

at(3)

q(13, "Alternating Current",
  p(r"A power transmission line feeds input power at 2300 V to a step down transformer with its primary windings having 4000 turns, giving the output power at 230 V. If the current in the primary of the transformer is 5A, and its efficiency is 90 %, the output current would be -"),
  opts("20 A", "40 A", "45 A", "25 A"),
  ["C"],
  p(r"Given : \(V_P = 2300\ \text{V},\ V_s = 230\ \text{V},\ I_P = 5\text{A},\ \eta = 90\% = 0.9\)",
    r"Efficiency \(\eta = 0.9 = \frac{P_s}{P_P} \Rightarrow P_s = 0.9\,P_P\)",
    r"\(V_sI_s = 0.9 \times V_PI_P\) (\(\because P = VI\))",
    r"\(I_s = \frac{0.9 \times 2300 \times 5}{230} = 45\text{A}\)"))

q(14, "Units and Measurement",
  p(r"The percentage errors in quantities P, Q, R and S are 0.5 %, 1%, 3% and 1.5 % respectively in the measurement of a physical quantity \(A = \frac{P^3Q^2}{\sqrt{R}\,S}\). The maximum percentage error in the value of A will be -"),
  opts("8.5 %", "6.0 %", "7.5 %", "6.5 %"),
  ["D"],
  p("Maximum percentage error in A",
    r"\(= 3(\%\text{ error in P}) + 2(\%\text{ error in Q})\)",
    r"\(+ \frac{1}{2}(\%\text{ error in R}) + 1(\%\text{ error in S})\)",
    r"\(= 3 \times 0.5 + 2 \times 1 + \frac{1}{2} \times 3 + 1 \times 1.5\)",
    r"\(= 1.5 + 2 + 1.5 + 1.5\)",
    r"\(= 6.5\ \%\)"),
  key="Verified on review (Career Point key: option 4)",
  note="The source prints A = P^3Q^2/sqrt(RS), which gives 1.5 + 2 + 1.5 + 0.75 = 5.75 % (no option); the solution counts S with power 1, i.e. A = P^3Q^2/(sqrt(R) S). Restored the formula to that reading, which gives 6.5 %, option 4.")

q(15, "Oscillations",
  p(r"An oscillator of mass M is at rest in its equilibrium position in a potential \(V = \frac{1}{2}k(x - X)^2\). A particle of mass m comes from right with speed u and collides completely inelastically with M and sticks to it. This process repeats every time the oscillator crosses its equilibrium position. The amplitude of oscillations after 13 collisions is : (M = 10, m = 5, u = 1, k = 1)"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{2}{3}\)", r"\(\sqrt{\frac{3}{5}}\)"),
  ["B"],
  p("In first collision mu momentum will be imparted to system, in second collision when momentum of (M + m) is in opposite direction mu momentum of particle will make its momentum zero.",
    r"On 13<sup>th</sup> collision,",
    r"\(mu = (M + 13m)v\)",
    r"\(\Rightarrow v = \frac{mu}{M + 13m} = \frac{u}{15}\)",
    r"\(v = \omega A\)",
    r"\(\Rightarrow \frac{u}{15} = \sqrt{\frac{K}{M + 13m}} \times A\)",
    "Putting value of M, m, u and K we get amplitude",
    r"\(A = \frac{1}{15}\sqrt{\frac{75}{1}} = \frac{1}{\sqrt{3}}\)"))

q(16, "Atoms",
  p(r"Both the nucleus and the atom of some element are in their respective first excited states. They get de-excited by emitting photons of wavelengths \(\lambda_N\), \(\lambda_A\) respectively. The ratio \(\frac{\lambda_N}{\lambda_A}\) is closest to -"),
  opts(r"\(10^{-6}\)", r"\(10\)", r"\(10^{-1}\)", r"\(10^{-10}\)"),
  ["A"],
  p(r"Energy \(E = \frac{hc}{\lambda}\);",
    r"\(\Rightarrow \frac{\lambda_N}{\lambda_A} = \frac{E_A}{E_N}\)",
    r"Where \(E_A\) and \(E_N\) are energies of photons from atom and nucleus respectively. \(E_N\) is of the order of MeV = \(10^6\) eV and \(E_A\) in few eV.",
    r"So \(\frac{\lambda_N}{\lambda_A} = 10^{-6}\)"))

q(17, "Waves",
  p("The end correction of a resonance column is 1 cm. If the shortest length resonating with the tuning is 10cm, the next resonating length should be -"),
  opts("32 cm", "40 cm", "28 cm", "36 cm"),
  ["A"],
  p(r"For first resonance, \(\frac{\lambda}{4} = \ell_1 + e = 11\) cm",
    r"(\(\because\) end correction e = 1 cm given)",
    r"For second resonance, \(\frac{3\lambda}{4} = \ell_2 + e\)",
    r"\(\Rightarrow \ell_2 = 3 \times 11 - 1 = 32\) cm"))

q(18, "Electrostatic Potential and Capacitance",
  p(r"In the following circuit, the switch S is closed at t = 0. The charge on the capacitor \(C_1\) as a function of time will be given by \(\left(C_{eq} = \frac{C_1C_2}{C_1 + C_2}\right)\)",
    img(18, 3, (760, 524, 980, 672), "a circuit with capacitors C1 and C2 in series along the top wire, and a switch S, a battery E (shown as a capacitor-like cell symbol) and a resistor R in series along the bottom wire")),
  opts(r"\(C_{eq}E[1 - \exp(-t/RC_{eq})]\)", r"\(C_1E[1 - \exp(-tR/C_1)]\)",
       r"\(C_2E[1 - \exp(-t/RC_2)]\)", r"\(C_{eq}E\exp(-t/RC_{eq})\)"),
  ["A"],
  p(r"During charging charge on the capacitor increase with time. Charge on the capacitor \(C_1\) as a function of time, \(Q = Q_0(1 - e^{-t/RC})\)",
    r"\(Q = C_{eq}E\,[1 - e^{-t/RC_{eq}}]\)",
    img(18, 14, (700, 905, 870, 1050), "the same circuit with the two capacitors replaced by a single equivalent capacitor Ceq in the top wire, and battery E and resistor R in the bottom wire"),
    r"(\(\because Q_0 = C_{eq}E\))",
    "Both capacitor will have charge as they are connected in series."))

q(19, "Gravitation",
  p(r"The relative uncertainty in the period of a satellite orbiting around the earth is \(10^{-2}\). If the relative uncertainty in the radius of the orbit is negligible, the relative uncertainty in the mass of the earth is -"),
  opts(r"\(3 \times 10^{-2}\)", r"\(10^{-2}\)", r"\(2 \times 10^{-2}\)", r"\(6 \times 10^{-2}\)"),
  ["C"],
  p("From Kepler's law, time period of a satellite,",
    r"\(T = 2\pi\sqrt{\frac{r^3}{GM}}\)",
    r"\(T^2 = \frac{4\pi^2}{GM}r^3\)",
    r"Relative uncertainty in the mass of the earth \(\left|\frac{\Delta M}{M}\right| = 2\frac{\Delta T}{T} = 2 \times 10^{-2}\)",
    r"(\(\because 4\pi\) & G constant and relative uncertainty in radius \(\frac{\Delta r}{r}\) negligible)"))

q(20, "Kinetic Theory",
  p(r"Two moles of helium are mixed with n with moles of hydrogen. If \(\frac{C_P}{C_V} = \frac{3}{2}\) for the mixture, then the value of n is -"),
  opts(r"\(3/2\)", "2", "1", "3"),
  ["B"],
  p("Using formula,",
    r"\(\gamma_{mixture} = \left(\frac{C_p}{C_v}\right)_{mix} = \frac{\frac{n_1\gamma_1}{\gamma_1 - 1} + \frac{n_2\gamma_2}{\gamma_2 - 1}}{\frac{n_1}{\gamma_1 - 1} + \frac{n_2}{\gamma_2 - 1}}\)",
    r"Putting the value of \(n_1 = 2,\ n_2 = n\), \(\left(\frac{C_p}{C_v}\right)_{mix} = \frac{3}{2}\)",
    r"\(\gamma_1 = \frac{5}{3},\ \gamma_2 = \frac{7}{5}\) and solving we get, n = 2"))

q(21, "Oscillations",
  p(r"A particle executes simple harmonic motion and is located at x = a, b and c at times \(t_0\), \(2t_0\) and \(3t_0\) respectively. The frequency of the oscillation is -"),
  opts(r"\(\frac{1}{2\pi t_0}\cos^{-1}\left(\frac{a+b}{2c}\right)\)", r"\(\frac{1}{2\pi t_0}\cos^{-1}\left(\frac{a+b}{3c}\right)\)",
       r"\(\frac{1}{2\pi t_0}\cos^{-1}\left(\frac{2a+3c}{b}\right)\)", r"\(\frac{1}{2\pi t_0}\cos^{-1}\left(\frac{a+c}{2b}\right)\)"),
  ["D"],
  p(r"Using \(y = A\sin\omega t\)",
    r"\(a = A\sin\omega t_0\)",
    r"\(b = A\sin 2\omega t_0\)",
    r"\(c = A\sin 3\omega t_0\)",
    r"\(a + c = A[\sin\omega t_0 + \sin 3\omega t_0]\)",
    r"\(= 2A\sin 2\omega t_0\cos\omega t_0\)",
    r"\(\frac{a+c}{b} = 2\cos\omega t_0\)",
    r"\(\Rightarrow \omega = \frac{1}{t_0}\cos^{-1}\left(\frac{a+c}{2b}\right)\)",
    r"\(\Rightarrow f = \frac{1}{2\pi t_0}\cos^{-1}\left(\frac{a+c}{2b}\right)\)"))

at(4)

q(22, "Current Electricity",
  p(r"A galvanometer with its coil resistance \(25\,\Omega\) requires a current of 1mA for its full deflection. In order to construct an ammeter to read up to a current of 2A, the approximate value of the shunt resistance should be -"),
  opts(r"\(2.5 \times 10^{-2}\,\Omega\)", r"\(1.25 \times 10^{-3}\,\Omega\)", r"\(2.5 \times 10^{-3}\,\Omega\)", r"\(1.25 \times 10^{-2}\,\Omega\)"),
  ["D"],
  p(r"According to question, current through galvanometer, \(I_g = 1\text{mA}\)",
    r"Current through shunt \((I - I_g) = 2\text{A}\)",
    r"Galvanometer resistance \(R_g = 25\,\Omega\)",
    r"Resistance of shunt, S = ?",
    r"\(I_gR_g = (I - I_g)S\)",
    r"\(\Rightarrow S = \frac{10^{-3} \times 25}{2}\)",
    r"\(S \cong 1.25 \times 10^{-2}\,\Omega\)"))

q(23, "Waves",
  p(r"Two sitar strings, A and B, playing the note 'Dha' are slightly out of tune and produce beats and frequency 5 Hz. The tension of the string B is slightly increased and the beat frequency is found to decrease by 3 Hz. If the frequency of A is 425 Hz, the original frequency of B is -"),
  opts("430 Hz", "428 Hz", "422 Hz", "420 Hz"),
  ["D"],
  p(r"\(n_A = 425\) Hz, \(n_B = ?\)",
    "Beat frequency x = 5Hz which is decreasing (5 → 3) after increasing the tension of the string B.",
    r"Also tension of string B increasing so \(n_B\uparrow\) (\(\because n \propto \sqrt{T}\))",
    r"Hence, \(n_A - n_B\!\uparrow = x\!\uparrow\) → correct",
    r"\(n_B\!\uparrow - n_A = x\!\downarrow\) → incorrect",
    r"\(\therefore n_B = n_A - x = 425 - 5 = 420\) Hz"))

q(24, "Gravitation",
  p("Suppose that the angular velocity of rotation of earth is increased. Then, as a consequence."),
  opts("There will be no change in weight anywhere on the earth", "Weight of the object, everywhere on the earth, will decrease",
       "Weight of the object, everywhere on the earth, will increase", "Except at poles, weight of the object on the earth will decrease"),
  ["D"],
  p("With rotation of earth or latitude, acceleration due to gravity vary as",
    r"\(g' = g - \omega^2R\cos^2\phi\)",
    r"Where \(\phi\) is latitude, there will be no change in gravity at poles as \(\phi = 90^\circ\)",
    r"At all other points as \(\omega\) increases \(g'\) will decrease hence, weight, W = mg decreases."))

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the given circuit, the current through Zener diode is -",
    img(25, 4, (180, 1237, 520, 1405), "a 15 V battery in series with R1 = 500 ohm; below R1, the resistor R2 = 1500 ohm is connected in parallel with a Zener diode of Vz = 10 V")),
  opts("2.5 mA", "3.3 mA", "5.5 mA", "6.7 mA"),
  ["B"],
  p(img(25, 15, (705, 440, 1090, 650), "the same circuit with the total current I through R1, the current IR2 through R2 and the current Iz through the Zener diode marked"),
    r"The voltage drop across \(R_2\) is \(V_{R_2} = V_Z = 10\) V",
    r"The current through \(R_2\) is \(I_{R_2} = \frac{V_{R_2}}{R_2} = \frac{10\text{V}}{1500\,\Omega} = 0.667 \times 10^{-2}\text{A} = 6.67 \times 10^{-3}\text{A} = 6.67\text{ mA}\)",
    r"The voltage drop across \(R_1\) is \(V_{R_1} = 15\text{V} - V_{R_2} = 15\text{V} - 10\text{V} = 5\text{V}\)",
    r"The current through \(R_1\) is \(I_{R_1} = \frac{V_{R_1}}{R_1} = \frac{5\text{V}}{500\,\Omega} = 10^{-2}\text{A} = 10 \times 10^{-3}\text{A} = 10\text{ mA}\)",
    "The current through the zener diode is",
    r"\(I_Z = I_{R_1} - I_{R_2} = (10 - 6.67)\text{ mA} = 3.3\text{ mA}\)"))

q(26, "Electric Charges and Fields",
  p("Two identical conducting spheres, A and B, carry equal charge. They are separated by a distance much larger than their diameter, and the force between them is F. A third identical conducting sphere, C, is uncharged. Sphere C is first touched to A, then to B, and then removed. As a result, the force between A and B would be equal to -"),
  opts(r"\(\frac{3F}{4}\)", r"\(\frac{F}{2}\)", r"\(F\)", r"\(\frac{3F}{8}\)"),
  ["D"],
  p(r"Spheres A and B carry equal charge say 'q'",
    r"\(\therefore\) Force between them, \(F = \frac{kqq}{r^2}\)",
    r"When A and C are touched, charge on both \(q_A = q_C = \frac{q}{2}\)",
    r"Then when B and C are touched, charge on B \(q_B = \frac{\frac{q}{2} + q}{2} = \frac{3q}{4}\)",
    r"Now, the force between charge \(q_A\) and \(q_B\)",
    r"\(f' = \frac{kq_Aq_B}{r^2} = \frac{k \times \frac{q}{2} \times \frac{3q}{4}}{r^2} = \frac{3}{8}\frac{kq^2}{r^2} = \frac{3}{8}F\)"))

q(27, "Ray Optics and Optical Instruments",
  p(r"A ray of light is incident at an angle of \(60^\circ\) on one face of a prism \(30^\circ\). The emergent ray of light makes an angle of \(30^\circ\) with incident ray. The angle made by the emergent ray with second face of prism will be -"),
  opts(r"\(30^\circ\)", r"\(90^\circ\)", r"\(0^\circ\)", r"\(45^\circ\)"),
  ["B"],
  p(r"Angle of prism, \(A = 30^\circ\), \(i = 60^\circ\), angle of deviation, \(\delta = 30^\circ\) Using formula,",
    r"\(\delta = i + e - A\)",
    r"\(\Rightarrow e = \delta + A - i = 30^\circ + 30^\circ - 60^\circ = 0^\circ\)",
    img(27, 16, (265, 385, 430, 610), "a prism of apex angle 30 degrees; a ray strikes the left face at 60 degrees to the face and the emergent ray leaves the right face along the normal, with the deviation of 30 degrees marked"),
    r"\(\therefore\) Emergent ray will be perpendicular to the face.",
    r"So it will make angle \(90^\circ\) with the face through which it emerges."),
  key="Verified on review (Career Point key: option 3)",
  note="The key gives 0 degrees, which is the angle of emergence (measured from the normal), but the question asks for the angle with the second face. With e = delta + A - i = 0 the ray leaves along the normal, i.e. at 90 degrees to the face, option 2, as the printed solution itself concludes.")

q(28, "Thermodynamics",
  p("One mole of an ideal monoatomic gas is taken along the path ABCA as shown in the PV diagram. The maximum temperature attained by the gas along the path BC is given by",
    img(28, 4, (745, 910, 1000, 1090), "P-V diagram: A is at (V0, P0); B is directly above A at (V0, 3P0); C is at (2V0, P0) level with A; the path A to B is vertical, B to C is a straight sloping line and C back to A is horizontal")),
  opts(r"\(\frac{25}{8}\frac{P_0V_0}{R}\)", r"\(\frac{25}{4}\frac{P_0V_0}{R}\)", r"\(\frac{25}{16}\frac{P_0V_0}{R}\)", r"\(\frac{5}{8}\frac{P_0V_0}{R}\)"),
  ["A"],
  p(r"Equation of the BC \(P = P_0 - \frac{2P_0}{V_0}(V - 2V_0)\)",
    "Using PV = nRT",
    r"Temperature, \(T = \frac{P_0V - \frac{2P_0V^2}{V_0} + 4P_0V}{1 \times R}\) (\(\because\) n = 1 mole given)",
    r"\(T = \frac{P_0}{R}\left[5V - \frac{2V^2}{V_0}\right]\)",
    r"\(\frac{dT}{dV} = 0\)",
    r"\(\Rightarrow 5 - \frac{4V}{V_0} = 0\)",
    r"\(\Rightarrow V = \frac{5}{4}V_0\)",
    r"\(T = \frac{P_0}{R}\left[5 \times \frac{5V_0}{4} - \frac{2}{V_0} \times \frac{25}{16}V_0^2\right] = \frac{25}{8}\frac{P_0V_0}{R}\)"))

q(29, "Electromagnetic Waves",
  p("A carrier wave of peak voltage 14 V is used for transmitting a message signal. The peak voltage of modulating signal given to achieve a modulation index of 80 % will be-"),
  opts("11.2 V", "7 V", "22.4 V", "28 V"),
  ["A"],
  p(r"Given : Modulation index m = 80 % = 0.8, \(E_c = 14\text{V}\), \(E_m = ?\)",
    r"Using, \(m = \frac{E_m}{E_c}\)",
    r"\(\Rightarrow E_m = m \times E_c = 0.8 \times 14 = 11.2\text{ V}\)"))

at(5)

q(30, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of wavelength \(\lambda\) has an intensity I. It is propagating along the positive Y-direction. The allowed expressions for the electric and magnetic fields are given by -"),
  opts(r"\(\vec{E} = \sqrt{\frac{I}{\varepsilon_0C}}\cos\left[\frac{2\pi}{\lambda}(y - ct)\right]\hat{i}\ ;\ \vec{B} = \frac{1}{c}E\hat{k}\)",
       r"\(\vec{E} = \sqrt{\frac{I}{\varepsilon_0C}}\cos\left[\frac{2\pi}{\lambda}(y - ct)\right]\hat{k}\ ;\ \vec{B} = -\frac{1}{c}E\hat{i}\)",
       r"\(\vec{E} = \sqrt{\frac{2I}{\varepsilon_0C}}\cos\left[\frac{2\pi}{\lambda}(y - ct)\right]\hat{k}\ ;\ \vec{B} = +\frac{1}{c}E\hat{i}\)",
       r"\(\vec{E} = \sqrt{\frac{2I}{\varepsilon_0C}}\cos\left[\frac{2\pi}{\lambda}(y + ct)\right]\hat{k}\ ;\ \vec{B} = \frac{1}{c}E\hat{i}\)"),
  ["C"],
  p(r"If \(E_0\) is magnitude of electric field then",
    r"\(\frac{1}{2}\varepsilon_0E_0^2 \times C = I \Rightarrow E_0 = \sqrt{\frac{2I}{C\varepsilon_0}}\)",
    r"\(B_0 = \frac{E_0}{C}\)",
    r"Direction of \(\vec{E} \times \vec{B}\) will be along \(+\hat{j}\)."))

paper.save()
