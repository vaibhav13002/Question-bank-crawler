"""JEE Advanced 2013 Paper 2, Physics (Q1 - Q20 as printed), from the archived official paper with answers; worked solutions from Resonance's whole-paper solutions (another question-paper code, matched by content)."""
from transcribe.kit import Paper, opts, p
paper = Paper("2013-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p(r"Using the expression \(2d \sin\theta = \lambda\), one calculates the values of \(d\) by measuring the corresponding angles \(\theta\) in the range 0 to \(90^\circ\). The wavelength \(\lambda\) is exactly known and the error in \(\theta\) is constant for all values of \(\theta\). As \(\theta\) increases from \(0^\circ\),"),
  opts(r"the absolute error in \(d\) remains constant.",
       r"the absolute error in \(d\) increases.",
       r"the fractional error in \(d\) remains constant.",
       r"the fractional error in \(d\) decreases."),
  ["D"],
  p(r"\(2d\sin\theta = \lambda\)",
    r"\(d = \frac{\lambda}{2\sin\theta}\)",
    "Differentiating,",
    r"\(\partial(d) = \frac{\lambda}{2}\,\partial(\operatorname{cosec}\theta)\)",
    r"\(\partial(d) = \frac{\lambda}{2}(-\operatorname{cosec}\theta\cot\theta)\,\partial\theta\)",
    r"\(\partial(d) = \frac{-\lambda\cos\theta}{2\sin^2\theta}\,\partial\theta\)",
    r"As \(\theta\) increases, \(\frac{\lambda\cos\theta}{2\sin^2\theta}\) decreases.",
    "Alternate solution",
    r"\(d = \frac{\lambda}{2\sin\theta}\)",
    r"\(\ln d = \ln\lambda - \ln 2 - \ln\sin\theta\)",
    r"\(\frac{\Delta d}{d} = 0 - 0 - \frac{1}{\sin\theta}\times\cos\theta\,(\Delta\theta)\)",
    r"Fractional error \(\left|\frac{\Delta d}{d}\right| = |\cot\theta\,\Delta\theta|\)",
    r"Absolute error \(\Delta d = (d\cot\theta)\,\Delta\theta\)",
    r"\(\Delta d = \frac{d}{2\sin\theta}\times\frac{\cos\theta}{\sin\theta}\)",
    r"\(\Delta d = \frac{\cos\theta}{\sin^2\theta}\)"),
  multi=True)

at(2)

q(2, "Electric Charges and Fields",
  p(r"Two non-conducting spheres of radii \(R_1\) and \(R_2\) and carrying uniform volume charge densities \(+\rho\) and \(-\rho\), respectively, are placed such that they partially overlap, as shown in the figure. At all points in the overlapping region,",
    img(2, 2, (435, 435, 790, 670), "two partially overlapping circles, the left of radius R1 with charge density +rho and the right of radius R2 with charge density -rho, the overlap region hatched")),
  opts("the electrostatic field is zero.",
       "the electrostatic potential is constant.",
       "the electrostatic field is constant in magnitude.",
       "the electrostatic field has same direction."),
  ["C", "D"],
  p(img(2, 8, (140, 980, 450, 1190), "the two spheres with their centres C1 and C2 joined by dotted lines to a point P in the overlap", src="sol"),
    "For electrostatic field,",
    r"\(\vec{E}_P = \vec{E}_1 + \vec{E}_2\)",
    r"\(= \frac{\rho}{3\varepsilon_0}\overrightarrow{C_1P} + \frac{(-\rho)}{3\varepsilon_0}\overrightarrow{C_2P}\)",
    r"\(= \frac{\rho}{3\varepsilon_0}\left(\overrightarrow{C_1P} + \overrightarrow{PC_2}\right)\)",
    r"\(\vec{E}_P = \frac{\rho}{3\varepsilon_0}\overrightarrow{C_1C_2}\)",
    "For electrostatic potential, since the electric field is non zero it is not equipotential."),
  multi=True)

at(3)

q(3, "Thermal Properties of Matter",
  p(r"The figure below shows the variation of specific heat capacity (\(C\)) of a solid as a function of temperature (\(T\)). The temperature is increased continuously from 0 to 500 K at a constant rate. Ignoring any volume change, the following statement(s) is (are) correct to a reasonable approximation.",
    img(3, 3, (300, 420, 870, 710), "graph of specific heat capacity C against temperature T in K: C rises steeply from zero and levels off towards a dashed horizontal line, with T marked at 100, 200, 300, 400 and 500")),
  opts(r"the rate at which heat is absorbed in the range 0-100 K varies linearly with temperature \(T\).",
       "heat absorbed in increasing the temperature from 0-100 K is less than the heat required for increasing the temperature from 400-500 K.",
       "there is no change in the rate of heat absorption in the range 400-500 K.",
       "the rate of heat absorption increases in the range 200-300 K."),
  ["A", "B", "C", "D"],
  p(r"\(q = mCT\)",
    r"\(\frac{dq}{dt} = mc\frac{dT}{dt}\)",
    r"\(R = \text{rate of absorption of heat} = \frac{dq}{dt} \propto C\)",
    r"(i) In 0 - 100 K, \(C\) increases, so \(R\) increases but not linearly.",
    r"(ii) \(\Delta q = mC\Delta T\); as \(C\) is more in (400 K - 500 K) than in (0 - 100 K), the heat is increasing.",
    r"(iii) \(C\) remains constant, so there is no change in \(R\) from (400 K - 500 K).",
    r"(iv) \(C\) increases, so \(R\) increases in the range (200 K - 300 K)."),
  multi=True, status="NEEDS_REVIEW",
  note="The official answer is printed as \"ABCD or BCD\" (the fuller set ABCD is stored). Statement (A) says the rate of heat absorption varies linearly with T in 0-100 K, which the graph (C is not proportional to T) does not support; the official key accepts both sets, so check which should stand. Resonance's answer: ABCD.",
  key="JEE (Advanced) 2013 official answers, printed in the archived paper (ABCD or BCD)")

q(4, "Atoms",
  p(r"The radius of the orbit of an electron in a Hydrogen-like atom is \(4.5\,a_0\), where \(a_0\) is the Bohr radius. Its orbital angular momentum is \(\frac{3h}{2\pi}\). It is given that \(h\) is Planck constant and \(R\) is Rydberg constant. The possible wavelength(s), when the atom de-excites, is (are)"),
  opts(r"\(\frac{9}{32R}\)", r"\(\frac{9}{16R}\)", r"\(\frac{9}{5R}\)", r"\(\frac{4}{3R}\)"),
  ["A", "C"],
  p(r"\(R_n = 4.5\,a_0\)",
    r"\(L = mvr = \frac{3h}{2\pi}\) [as \(n = 3\), \(z = 2\)]",
    img(4, 11, (140, 130, 500, 330), "energy level diagram with n = 3, n = 2 and n = 1 and the three possible downward transitions 3 to 1, 3 to 2 and 2 to 1", src="sol"),
    r"\(\frac{1}{\lambda} = Rz^2\left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right)\)",
    r"\(\frac{1}{\lambda_{3\to1}} = R\,4\left[\frac{1}{1} - \frac{1}{9}\right] = 4R\,\frac{8}{9} \Rightarrow \lambda_{3\to1} = \frac{9}{32R}\)",
    r"\(\frac{1}{\lambda_{2\to1}} = R\,4\left[\frac{1}{1} - \frac{1}{4}\right] = \frac{3}{4}\,4R \Rightarrow \lambda_{2\to1} = \frac{1}{3R}\)",
    r"\(\frac{1}{\lambda_{3\to2}} = R\,4\left[\frac{1}{4} - \frac{1}{9}\right] = \frac{5}{36}\,4R \Rightarrow \lambda_{3\to2} = \frac{9}{5R}\)"),
  multi=True)

at(4)

q(5, "Gravitation",
  p(r"Two bodies, each of mass \(M\), are kept fixed with a separation \(2L\). A particle of mass \(m\) is projected from the midpoint of the line joining their centres, perpendicular to the line. The gravitational constant is \(G\). The correct statement(s) is (are)"),
  opts(r"The minimum initial velocity of the mass \(m\) to escape the gravitational field of the two bodies is \(4\sqrt{\frac{GM}{L}}\).",
       r"The minimum initial velocity of the mass \(m\) to escape the gravitational field of the two bodies is \(2\sqrt{\frac{GM}{L}}\).",
       r"The minimum initial velocity of the mass \(m\) to escape the gravitational field of the two bodies is \(\sqrt{\frac{2GM}{L}}\).",
       r"The energy of the mass \(m\) remains constant."),
  ["B", "D"], None, multi=True)

at(5)

q(6, "Oscillations",
  p(r"A particle of mass \(m\) is attached to one end of a mass-less spring of force constant \(k\), lying on a frictionless horizontal plane. The other end of the spring is fixed. The particle starts moving horizontally from its equilibrium position at time \(t = 0\) with an initial velocity \(u_0\). When the speed of the particle is \(0.5\,u_0\), it collides elastically with a rigid wall. After this collision,"),
  opts(r"the speed of the particle when it returns to its equilibrium position is \(u_0\).",
       r"the time at which the particle passes through the equilibrium position for the first time is \(t = \pi\sqrt{\frac{m}{k}}\).",
       r"the time at which the maximum compression of the spring occurs is \(t = \frac{4\pi}{3}\sqrt{\frac{m}{k}}\).",
       r"the time at which the particle passes through the equilibrium position for the second time is \(t = \frac{5\pi}{3}\sqrt{\frac{m}{k}}\)."),
  ["A", "D"],
  p(r"Displacement \(x = A\sin\omega t\)",
    r"Velocity \(v = A\omega\cos\omega t = \frac{\omega A}{2}\)",
    "At the time of collision",
    r"\(\cos\omega t = \frac{1}{2}\)",
    r"\(\omega t = \frac{\pi}{3} \Rightarrow t = \frac{\pi}{3\omega} = \frac{\pi}{3}\sqrt{\frac{m}{k}}\)",
    r"for (C): time \(= \frac{2\pi}{3}\sqrt{\frac{m}{k}} + \frac{\pi}{2}\sqrt{\frac{m}{k}} = \frac{7\pi}{6}\sqrt{\frac{m}{k}}\) (so it is incorrect)",
    r"for (D): time \(= \frac{2\pi}{3}\sqrt{\frac{m}{k}} + \pi\sqrt{\frac{m}{k}} = \frac{5\pi}{3}\sqrt{\frac{m}{k}}\) (so it is correct)"),
  multi=True)

at(6)

q(7, "Moving Charges and Magnetism",
  p(r"A steady current \(I\) flows along an infinitely long hollow cylindrical conductor of radius \(R\). This cylinder is placed coaxially inside an infinite solenoid of radius \(2R\). The solenoid has \(n\) turns per unit length and carries a steady current \(I\). Consider a point \(P\) at a distance \(r\) from the common axis. The correct statement(s) is (are)"),
  opts(r"In the region \(0 \lt r \lt R\), the magnetic field is non-zero.",
       r"In the region \(R \lt r \lt 2R\), the magnetic field is along the common axis.",
       r"In the region \(R \lt r \lt 2R\), the magnetic field is tangential to the circle of radius \(r\), centered on the axis.",
       r"In the region \(r \gt 2R\), the magnetic field is non-zero."),
  ["A", "D"],
  p(img(7, 4, (140, 360, 560, 735), "a hollow cylindrical conductor of radius R carrying current I inside a solenoid of radius 2R, with the current H in the solenoid winding", src="sol"),
    r"(A) For \(0 \lt r \lt R \Rightarrow B \neq 0\)",
    r"(D) For \(r \gt 2R \Rightarrow B \neq 0\)"),
  multi=True)

at(7)

q(8, "Waves",
  p(r"Two vehicles, each moving with speed \(u\) on the same horizontal straight road, are approaching each other. Wind blows along the road with velocity \(w\). One of these vehicles blows a whistle of frequency \(f_1\). An observer in the other vehicle hears the frequency of the whistle to be \(f_2\). The speed of sound in still air is \(V\). The correct statement(s) is (are)"),
  opts(r"If the wind blows from the observer to the source, \(f_2 \gt f_1\).",
       r"If the wind blows from the source to the observer, \(f_2 \gt f_1\).",
       r"If the wind blows from observer to the source, \(f_2 \lt f_1\).",
       r"If the wind blows from the source to the observer, \(f_2 \lt f_1\)."),
  ["A", "B"],
  p(img(8, 5, (140, 780, 600, 1290), "a source vehicle moving right with speed v and the observer's vehicle moving left with speed u, with wind w blowing from the source to the observer, and again with the wind blowing from the observer to the source", src="sol"),
    "If wind blows from source to observer",
    r"\(f_2 = \left(\frac{(v+w)+u}{(v+w)-u}\right)f_1 \Rightarrow f_2 \gt f_1\)",
    "If wind blows from observer to source",
    r"\(f_2 = \left(\frac{(v-w)+u}{(v-w)-u}\right)f_1 \Rightarrow f_2 \gt f_1\)"),
  multi=True)

at(8)

q(9, "Electromagnetic Induction",
  p(r"A point charge \(Q\) is moving in a circular orbit of radius \(R\) in the \(x\)-\(y\) plane with an angular velocity \(\omega\). This can be considered as equivalent to a loop carrying a steady current \(\frac{Q\omega}{2\pi}\). A uniform magnetic field along the positive \(z\)-axis is now switched on, which increases at a constant rate from 0 to \(B\) in one second. Assume that the radius of the orbit remains constant. The application of the magnetic field induces an emf in the orbit. The induced emf is defined as the work done by an induced electric field in moving a unit positive charge around a closed loop. It is known that, for an orbiting charge, the magnetic dipole moment is proportional to the angular momentum with a proportionality constant \(\gamma\).",
    r"The magnitude of the induced electric field in the orbit at any instant of time during the time interval of the magnetic field change is"),
  opts(r"\(\frac{BR}{4}\)", r"\(\frac{BR}{2}\)", r"\(BR\)", r"\(2BR\)"),
  ["B"],
  p(r"\(\oint \vec{E}\cdot d\vec{l} = -A\frac{dB}{dt}\)",
    r"\(E\cdot 2\pi R = -\pi R^2 B\)",
    r"\(E = \frac{-BR}{2}\)",
    "Alternate",
    r"\(E\,2\pi R = \frac{-d\phi}{dt} = -\pi R^2\frac{dB}{dt}\)",
    r"\(E = \frac{-R}{2}\frac{dB}{dt} = \frac{-BR}{2}\)"))

q(10, "Electromagnetic Induction",
  p(r"A point charge \(Q\) is moving in a circular orbit of radius \(R\) in the \(x\)-\(y\) plane with an angular velocity \(\omega\). This can be considered as equivalent to a loop carrying a steady current \(\frac{Q\omega}{2\pi}\). A uniform magnetic field along the positive \(z\)-axis is now switched on, which increases at a constant rate from 0 to \(B\) in one second. Assume that the radius of the orbit remains constant. The application of the magnetic field induces an emf in the orbit. The induced emf is defined as the work done by an induced electric field in moving a unit positive charge around a closed loop. It is known that, for an orbiting charge, the magnetic dipole moment is proportional to the angular momentum with a proportionality constant \(\gamma\).",
    r"The change in the magnetic dipole moment associated with the orbit, at the end of the time interval of the magnetic field change, is"),
  opts(r"\(-\gamma BQR^2\)", r"\(-\gamma\frac{BQR^2}{2}\)", r"\(\gamma\frac{BQR^2}{2}\)", r"\(\gamma BQR^2\)"),
  ["B"],
  p(r"Magnetic dipole moment \(M = \gamma J\)",
    r"\(\Delta M = \gamma\Delta J\)",
    r"\(\frac{\Delta J}{\Delta t} = -Q\frac{dB}{dt}\cdot\frac{R}{2}R\)",
    r"\(\Delta J = -\frac{QB}{2}R^2\)",
    r"so \(\Delta M = -\frac{\gamma QBR^2}{2}\)"))

at(9)

q(11, "Nuclei",
  p(r"The mass of a nucleus \({}^{A}_{Z}X\) is less than the sum of the masses of \((A-Z)\) number of neutrons and \(Z\) number of protons in the nucleus. The energy equivalent to the corresponding mass difference is known as the binding energy of the nucleus. A heavy nucleus of mass \(M\) can break into two light nuclei of masses \(m_1\) and \(m_2\) only if \((m_1 + m_2) \lt M\). Also two light nuclei of masses \(m_3\) and \(m_4\) can undergo complete fusion and form a heavy nucleus of mass \(M'\) only if \((m_3 + m_4) \gt M'\). The masses of some neutral atoms are given in the table below:",
    img(11, 9, (130, 610, 1120, 745), "table of atomic masses: H-1 1.007825 u, H-2 2.014102 u, H-3 3.016050 u, He-4 4.002603 u, Li-6 6.015123 u, Li-7 7.016004 u, Zn-70 69.925325 u, Se-82 81.916709 u, Gd-152 151.919803 u, Pb-206 205.974455 u, Bi-209 208.980388 u, Po-210 209.982876 u"),
    r"(1 u = 932 MeV/\(c^2\))",
    "The correct statement is"),
  opts(r"The nucleus \({}^{6}_{3}\mathrm{Li}\) can emit an alpha particle.",
       r"The nucleus \({}^{210}_{84}\mathrm{Po}\) can emit a proton.",
       "Deuteron and alpha particle can undergo complete fusion.",
       r"The nuclei \({}^{70}_{30}\mathrm{Zn}\) and \({}^{82}_{34}\mathrm{Se}\) can undergo complete fusion."),
  ["C"],
  p(r"(A) \({}^{7}_{3}\mathrm{Li} \to {}^{4}_{2}\mathrm{He} + {}^{3}_{1}\mathrm{H}\)",
    r"\(\Delta m = [M_{\mathrm{Li}} - M_{\mathrm{He}} - M_{\mathrm{H}^3}] = [6.01513 - 4.002603 - 3.016050] = -1.003523\ \mathrm{u}\)",
    r"\(\Delta m\) is negative so the reaction is not possible.",
    r"(B) \({}^{210}_{84}\mathrm{Po} \to {}^{209}_{83}\mathrm{Bi} + {}^{1}_{1}\mathrm{P}\)",
    r"\(\Delta m\) is negative so the reaction is not possible.",
    r"(C) \({}^{2}_{1}\mathrm{H} + {}^{4}_{2}\mathrm{He} \to {}^{6}_{3}\mathrm{Li}\)",
    r"\(\Delta m\) is positive so the reaction is possible.",
    r"(D) \({}^{70}_{30}\mathrm{Zn} + {}^{82}_{34}\mathrm{Se} \to {}^{152}_{64}\mathrm{Gd}\)",
    r"\(\Delta m\) is negative so the reaction is not possible."),
  note="Resonance's working for (A) is printed as Li-7 -> He-4 + H-3 with the Li-6 mass; the transcript keeps its numbers.")

q(12, "Nuclei",
  p(r"The mass of a nucleus \({}^{A}_{Z}X\) is less than the sum of the masses of \((A-Z)\) number of neutrons and \(Z\) number of protons in the nucleus. The energy equivalent to the corresponding mass difference is known as the binding energy of the nucleus. A heavy nucleus of mass \(M\) can break into two light nuclei of masses \(m_1\) and \(m_2\) only if \((m_1 + m_2) \lt M\). Also two light nuclei of masses \(m_3\) and \(m_4\) can undergo complete fusion and form a heavy nucleus of mass \(M'\) only if \((m_3 + m_4) \gt M'\). The masses of some neutral atoms are given in the table below:",
    img(12, 9, (130, 610, 1120, 745), "table of atomic masses: H-1 1.007825 u, H-2 2.014102 u, H-3 3.016050 u, He-4 4.002603 u, Li-6 6.015123 u, Li-7 7.016004 u, Zn-70 69.925325 u, Se-82 81.916709 u, Gd-152 151.919803 u, Pb-206 205.974455 u, Bi-209 208.980388 u, Po-210 209.982876 u"),
    r"(1 u = 932 MeV/\(c^2\))",
    r"The kinetic energy (in keV) of the alpha particle, when the nucleus \({}^{210}_{84}\mathrm{Po}\) at rest undergoes alpha decay, is"),
  opts("5319", "5422", "5707", "5818"),
  ["A"],
  p(r"\({}^{210}_{84}\mathrm{Po} \to {}^{4}_{2}\mathrm{He} + {}^{206}_{82}\mathrm{Pb}\)",
    r"\(\Delta m = [M_{\mathrm{Po}} - M_{\mathrm{He}} - M_{\mathrm{Pb}}] = 0.008421\ \mathrm{u}\)",
    r"\(Q = 0.008421 \times 932\ \mathrm{MeV} = 5422\ \mathrm{keV}\)",
    r"\(K_\alpha = \frac{210}{214}\times 5422\ \mathrm{keV} = 5320\ \mathrm{keV}\)"))

at(10)

q(13, "Work, Energy and Power",
  p(r"A small block of mass 1 kg is released from rest at the top of a rough track. The track is a circular arc of radius 40 m. The block slides along the track without toppling and a frictional force acts on it in the direction opposite to the instantaneous velocity. The work done in overcoming the friction up to the point \(Q\), as shown in the figure below, is 150 J. (Take the acceleration due to gravity, \(g = 10\ \text{m s}^{-2}\)).",
    img(13, 10, (290, 540, 900, 880), "a quarter-circle rough track of radius R from the block at the top of the y axis down to the x axis, with centre P at height R and distance R from the axis, the point Q on the arc at 30 degrees below the horizontal through P"),
    "The speed of the block when it reaches the point \\(Q\\) is"),
  opts(r"5 m s<sup>&minus;1</sup>", r"10 m s<sup>&minus;1</sup>", r"\(10\sqrt{3}\) m s<sup>&minus;1</sup>", r"20 m s<sup>&minus;1</sup>"),
  ["B"],
  p(r"\(Mg\frac{R}{2} - 150 = \frac{1}{2}MV^2\)",
    r"\(1\times10\times20 - 150 = \frac{1}{2}V^2\)",
    r"\(\Rightarrow V = 10\ \text{m/s}\)"))

q(14, "Laws of Motion",
  p(r"A small block of mass 1 kg is released from rest at the top of a rough track. The track is a circular arc of radius 40 m. The block slides along the track without toppling and a frictional force acts on it in the direction opposite to the instantaneous velocity. The work done in overcoming the friction up to the point \(Q\), as shown in the figure below, is 150 J. (Take the acceleration due to gravity, \(g = 10\ \text{m s}^{-2}\)).",
    img(14, 10, (290, 540, 900, 880), "a quarter-circle rough track of radius R from the block at the top of the y axis down to the x axis, with centre P at height R and distance R from the axis, the point Q on the arc at 30 degrees below the horizontal through P"),
    r"The magnitude of the normal reaction that acts on the block at the point \(Q\) is"),
  opts("7.5 N", "8.6 N", "11.5 N", "22.5 N"),
  ["A"],
  p(r"\(N - \frac{Mg}{2} = \frac{M(10)^2}{40} \Rightarrow N = 7.5\ \text{N}.\)"))

at(11)

q(15, "Alternating Current",
  p(r"A thermal power plant produces electric power of 600 kW at 4000 V, which is to be transported to a place 20 km away from the power plant for consumers' usage. It can be transported either directly with a cable of large current carrying capacity or by using a combination of step-up and step-down transformers at the two ends. The drawback of the direct transmission is the large energy dissipation. In the method using transformers, the dissipation is much smaller. In this method, a step-up transformer is used at the plant side so that the current is reduced to a smaller value. At the consumers' end, a step-down transformer is used to supply power to the consumers at the specified lower voltage. It is reasonable to assume that the power cable is purely resistive and the transformers are ideal with a power factor unity. All the currents and voltages mentioned are rms values.",
    r"If the direct transmission method with a cable of resistance \(0.4\ \Omega\ \text{km}^{-1}\) is used, the power dissipation (in %) during transmission is"),
  opts("20", "30", "40", "50"),
  ["B"],
  p(r"\(P = 600\times1000 = 4000\times I \Rightarrow I = 150\ \text{A}\)",
    r"\(\frac{dH}{dt} = (150)^2\times0.4\times20\)",
    r"which is 30% of 600 kW."))

q(16, "Alternating Current",
  p(r"A thermal power plant produces electric power of 600 kW at 4000 V, which is to be transported to a place 20 km away from the power plant for consumers' usage. It can be transported either directly with a cable of large current carrying capacity or by using a combination of step-up and step-down transformers at the two ends. The drawback of the direct transmission is the large energy dissipation. In the method using transformers, the dissipation is much smaller. In this method, a step-up transformer is used at the plant side so that the current is reduced to a smaller value. At the consumers' end, a step-down transformer is used to supply power to the consumers at the specified lower voltage. It is reasonable to assume that the power cable is purely resistive and the transformers are ideal with a power factor unity. All the currents and voltages mentioned are rms values.",
    r"In the method using the transformers, assume that the ratio of the number of turns in the primary to that in the secondary in the step-up transformer is 1 : 10. If the power to the consumers has to be supplied at 200 V, the ratio of the number of turns in the primary to that in the secondary in the step-down transformer is"),
  opts("200 : 1", "150 : 1", "100 : 1", "50 : 1"),
  ["A"],
  p(r"\(\frac{N_p}{N_s} = \frac{40{,}000}{200} = \frac{200}{1}\)"))

at(12)

q(17, "Units and Measurement",
  p(r"Match List I with List II and select the correct answer using the codes given below the lists:",
    "List I: P. Boltzmann constant; Q. Coefficient of viscosity; R. Planck constant; S. Thermal conductivity",
    r"List II: 1. \([ML^2T^{-1}]\); 2. \([ML^{-1}T^{-1}]\); 3. \([MLT^{-3}K^{-1}]\); 4. \([ML^2T^{-2}K^{-1}]\)"),
  opts("P-3, Q-1, R-2, S-4", "P-3, Q-2, R-1, S-4", "P-4, Q-2, R-1, S-3", "P-4, Q-1, R-2, S-3"),
  ["C"],
  p(r"(P) \(U = \frac{1}{2}kT \Rightarrow ML^2T^{-2} = [k]K \Rightarrow [k] = ML^2T^{-2}K^{-1}\)",
    r"(Q) \(F = \eta A\frac{dv}{dx} \Rightarrow [\eta] = \frac{MLT^{-2}}{L^2LT^{-1}L^{-1}} = ML^{-1}T^{-1}\)",
    r"(R) \(E = h\nu \Rightarrow ML^2T^{-2} = [h]T^{-1} \Rightarrow [h] = ML^2T^{-1}\)",
    r"(S) \(\frac{dQ}{dt} = \frac{kA\Delta\theta}{\ell} \Rightarrow [k] = \frac{ML^2T^{-3}L}{L^2K} = MLT^{-3}K^{-1}\)"))

at(13)

q(18, "Ray Optics and Optical Instruments",
  p(r"A right angled prism of refractive index \(\mu_1\) is placed in a rectangular block of refractive index \(\mu_2\), which is surrounded by a medium of refractive index \(\mu_3\), as shown in the figure. A ray of light 'e' enters the rectangular block at normal incidence. Depending upon the relationships between \(\mu_1\), \(\mu_2\) and \(\mu_3\), it takes one of the four possible paths 'ef', 'eg', 'eh' or 'ei'.",
    img(18, 13, (360, 490, 880, 800), "a right-angled prism of index mu1 with a 45 degree angle inside a rectangular block of index mu2 surrounded by a medium of index mu3; the ray e enters from the left and the possible exits are f (upward), g (straight), h (downward) and i (returning to the left below e)"),
    "Match the paths in List I with conditions of refractive indices in List II and select the correct answer using the codes given below the lists:",
    r"List I: P. \(e\to f\); Q. \(e\to g\); R. \(e\to h\); S. \(e\to i\)",
    r"List II: 1. \(\mu_1 \gt \sqrt{2}\,\mu_2\); 2. \(\mu_2 \gt \mu_1\) and \(\mu_2 \gt \mu_3\); 3. \(\mu_1 = \mu_2\); 4. \(\mu_2 \lt \mu_1 \lt \sqrt{2}\,\mu_2\) and \(\mu_2 \gt \mu_3\)"),
  opts("P-2, Q-3, R-1, S-4", "P-1, Q-2, R-4, S-3", "P-4, Q-1, R-2, S-3", "P-2, Q-3, R-4, S-1"),
  ["D"],
  p(r"For \(e\to i\): \(45^\circ \gt \theta_c\)",
    r"\(\sin45^\circ \gt \sin\theta_c\)",
    r"\(\frac{1}{\sqrt{2}} \gt \frac{\mu_2}{\mu_1}\)",
    r"\(\mu_1 \gt \sqrt{2}\,\mu_2\)",
    r"For \(e\to f\): the angle of refraction is less than the angle of incidence, so \(\mu_2 \gt \mu_1\) and then \(\mu_2 \gt \mu_3\).",
    r"For \(e\to g\): \(\mu_1 = \mu_2\).",
    r"For \(e\to h\): \(\mu_2 \lt \mu_1 \lt \sqrt{2}\,\mu_2\) and \(\mu_2 \gt \mu_3\)."))

at(14)

q(19, "Nuclei",
  p("Match List I of the nuclear processes with List II containing parent nucleus and one of the end products of each process and then select the correct answer using the codes given below the lists:",
    "List I: P. Alpha decay; Q. \\(\\beta^+\\) decay; R. Fission; S. Proton emission",
    r"List II: 1. \({}^{15}_{8}\mathrm{O} \to {}^{15}_{7}\mathrm{N} + \ldots\); 2. \({}^{238}_{92}\mathrm{U} \to {}^{234}_{90}\mathrm{Th} + \ldots\); 3. \({}^{185}_{83}\mathrm{Bi} \to {}^{184}_{82}\mathrm{Pb} + \ldots\); 4. \({}^{239}_{94}\mathrm{Pu} \to {}^{140}_{57}\mathrm{La} + \ldots\)"),
  opts("P-4, Q-2, R-1, S-3", "P-1, Q-3, R-2, S-4", "P-2, Q-1, R-4, S-3", "P-4, Q-3, R-2, S-1"),
  ["C"],
  p(r"(P) In \(\alpha\) decay the mass number decreases by 4 and the atomic number decreases by 2.",
    r"(Q) In \(\beta^+\) decay the mass number remains unchanged while the atomic number decreases by 1.",
    "(R) In fission, the parent nucleus breaks into almost two equal fragments.",
    "(S) In proton emission both the mass number and the atomic number decrease by 1."))

at(15)

q(20, "Thermodynamics",
  p(r"One mole of a monatomic ideal gas is taken along two cyclic processes E\(\to\)F\(\to\)G\(\to\)E and E\(\to\)F\(\to\)H\(\to\)E as shown in the PV diagram. The processes involved are purely isochoric, isobaric, isothermal or adiabatic.",
    img(20, 15, (300, 340, 890, 745), "PV diagram: E at pressure P0 and volume V0, F directly above E at pressure 32 P0; an isothermal curve from F down to G on the line of pressure P0 far to the right, a steeper adiabatic curve from F to H on the same line, and the isobaric line from G through H back to E"),
    "Match the paths in List I with the magnitudes of the work done in List II and select the correct answer using the codes given below the lists:",
    r"List I: P. G\(\to\)E; Q. G\(\to\)H; R. F\(\to\)H; S. F\(\to\)G",
    r"List II: 1. \(160\,P_0V_0\ln 2\); 2. \(36\,P_0V_0\); 3. \(24\,P_0V_0\); 4. \(31\,P_0V_0\)"),
  opts("P-4, Q-3, R-2, S-1", "P-4, Q-3, R-1, S-2", "P-3, Q-1, R-2, S-4", "P-1, Q-3, R-2, S-4"),
  ["A"],
  p(img(20, 21, (130, 350, 670, 690), "the labelled PV diagram: F at 32 P0 and temperature 32 T0, E at P0 and V0 with T0, G at 32 V0; the isochoric E to F, the isothermal F to G, the adiabatic F to H and the isobaric G to E", src="sol"),
    r"In F\(\to\)G the work done in the isothermal process is \(nRT\ln\left(\frac{V_f}{V_i}\right) = 32P_0V_0\ln\left(\frac{32V_0}{V_0}\right)\)",
    r"\(= 32P_0V_0\ln 2^5 = 160P_0V_0\ln 2\)",
    r"In G\(\to\)E, \(\Delta W = P_0\Delta V = P_0(31V_0) = 31P_0V_0\)",
    r"In G\(\to\)H the work done is less than \(31P_0V_0\), i.e. \(24P_0V_0\)",
    r"In F\(\to\)H the work done is \(36P_0V_0\)"))

paper.save()
