"""NEET-UG 2013 (5 May 2013), code W, Physics (Q1 - Q45 as printed), from the solved paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-c1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"In an experiment four quantities a, b, c and d are measured with percentage error 1%, 2%, 3% and 4% respectively. Quantity P is calculated as follows: \(P = \frac{a^3 b^2}{cd}\). % error in P is -"),
  opts("14%", "10%", "7%", "4%"),
  ["A"],
  p(r"\(P = \frac{a^3 b^2}{cd}\)",
    r"Error in \(\left(\frac{\Delta P}{P}\right) = 3\left(\frac{\Delta a}{a}\right) + 2\left(\frac{\Delta b}{b}\right) + \left(\frac{\Delta c}{c}\right) + \left(\frac{\Delta d}{d}\right)\)",
    "= 3(1%) + 2(2%) + 3% + 4% = 14%"))

q(2, "Motion in a Plane",
  p(r"The velocity of a projectile at the initial point A is \((2\hat{i} + 3\hat{j})\) m/s. It's velocity (in m/s) at point B is -",
    img(2, 2, (480, 640, 705, 800), "a projectile path from point A on the x-axis rising and landing at point B on the x-axis, with the initial velocity arrow at A and the final velocity arrow at B")),
  opts(r"\(-2\hat{i} - 3\hat{j}\)", r"\(-2\hat{i} + 3\hat{j}\)", r"\(2\hat{i} - 3\hat{j}\)", r"\(2\hat{i} + 3\hat{j}\)"),
  ["C"],
  p(img(2, 2, (240, 950, 490, 1115), "the projectile path with the initial velocity components 2i and 3j and the final velocity components 2i and minus 3j"),
    r"So, \(v_f = 2\hat{i} - 3\hat{j}\)"))

q(3, "Motion in a Straight Line",
  p(r"A stone falls freely under gravity. It covers distances \(h_1\), \(h_2\) and \(h_3\) in the first 5 seconds, the next 5 seconds and the next 5 seconds respectively. The relation between \(h_1\), \(h_2\) and \(h_3\) is -"),
  opts(r"\(h_1 = 2h_2 = 3h_3\)", r"\(h_1 = \frac{h_2}{3} = \frac{h_3}{5}\)", r"\(h_2 = 3h_1\) and \(h_3 = 3h_2\)", r"\(h_1 = h_2 = h_3\)"),
  ["B"],
  p("Distance covered in first 5 sec.",
    r"\(h_1 = 0 + \frac{1}{2}a(5)^2 = \frac{25a}{2}\) ...(1)",
    "distance covered in first 10 sec",
    r"\(S_2 = 0 + \frac{1}{2}a(10)^2 = \frac{100a}{2}\)",
    "So distance covered in second 5 sec.",
    r"\(h_2 = S_2 - h_1 = \frac{100a}{2} - \frac{25a}{2} = \frac{75a}{2}\) ...(2)",
    "distance covered in first 15 sec.",
    r"\(S_3 = 0 + \frac{1}{2}a(15)^2 = \frac{225a}{2}\)",
    "so distance covered in last 5 sec.",
    r"\(h_3 = S_3 - S_2 = \frac{225a}{2} - \frac{100a}{2} = \frac{125a}{2}\) ...(3)",
    "using (1), (2) and (3) equation.",
    r"\(\frac{h_1}{25a/2} = \frac{h_2}{75a/2} = \frac{h_3}{125a/2}\)",
    r"\(h_1 = \frac{h_2}{3} = \frac{h_3}{5}\)"))

q(4, "Laws of Motion",
  p(r"Three blocks with masses m, 2m and 3m are connected by strings, as shown in the figure. After an upward force F is applied on block m, the masses move upward at constant speed v. What is the net force on the block of mass 2m ? (g is the acceleration due to gravity)",
    img(4, 3, (500, 1010, 680, 1215), "three blocks of masses m, 2m and 3m hanging one below the other on strings, with an upward force F and velocity v on the top block m")),
  opts("zero", "2 mg", "3 mg", "6 mg"),
  ["A"],
  p("Blocks are moving with constant speed so net force on each block will be zero.",
    "Here F = ma, a = 0",
    "So F = 0"))

at(4)

q(5, "Laws of Motion",
  p(r"The upper half of an inclined plane of inclination \(\theta\) is perfectly smooth while lower half is rough. A block starting from rest at the top of the plane will again come to rest at the bottom, if the coefficient of friction between the block and lower half of the plane is given by -"),
  opts(r"\(\mu = \frac{1}{\tan\theta}\)", r"\(\mu = \frac{2}{\tan\theta}\)", r"\(\mu = 2\tan\theta\)", r"\(\mu = \tan\theta\)"),
  ["C"],
  p("Gain of kinetic energy = loss of KE due to friction in lower half.",
    img(5, 4, (500, 450, 715, 625), "an inclined plane of inclination theta whose upper half S/2 is smooth and lower half S/2 is rough"),
    r"\(mg\sin\theta\, S = \mu\, mg\cos\theta\, \frac{S}{2}\)",
    r"\(\mu = 2\tan\theta\)"))

q(6, "Work, Energy and Power",
  p(r"A uniform force of \((3\hat{i} + \hat{j})\) newton acts on a particle of mass 2 kg. Hence the particle is displaced from position \((2\hat{i} + \hat{k})\) meter to position \((4\hat{i} + 3\hat{j} - \hat{k})\) meter. The work done by the force on the particle is -"),
  opts("9 J", "6 J", "13 J", "15 J"),
  ["A"],
  p(r"Displacement \(= \vec{r}_2 - \vec{r}_1 = (4\hat{i} + 3\hat{j} - \hat{k}) - (2\hat{i} + \hat{k}) = 2\hat{i} + 3\hat{j} - 2\hat{k}\)",
    r"Force \(\vec{F} = 3\hat{i} + \hat{j}\)",
    r"Work \(W = \vec{F}\cdot\vec{d} = (3\hat{i} + \hat{j})\cdot(2\hat{i} + 3\hat{j} - 2\hat{k})\)",
    "= 6 + 3 = 9 J"))

q(7, "System of Particles and Rotational Motion",
  p(r"An explosion breaks a rock into three parts in a horizontal plane. Two of them go off at right angles to each other. The first part of mass 1 kg moves with a speed of 12 ms<sup>-1</sup> and the second part of mass 2 kg moves with 8 ms<sup>-1</sup> speed. If the third part flies off with 4 ms<sup>-1</sup> speed, then its mass is -"),
  opts("3 kg", "5 kg", "7 kg", "17 kg"),
  ["B"],
  p("Using law of conservation of linear momentum",
    r"\(\vec{P}_1 + \vec{P}_2 + \vec{P}_3 = 0\)",
    r"\(m_1\vec{v}_1 + m_2\vec{v}_2 + m_3\vec{v}_3 = 0\)",
    r"\(|m_3\vec{v}_3| = |-(m_1\vec{v}_1 + m_2\vec{v}_2)|\), \(\vec{v}_1 \perp \vec{v}_2\)",
    r"\(m_3 v_3 = \sqrt{m_1^2 v_1^2 + m_2^2 v_2^2}\)",
    r"\(m_3 \cdot 4 = \sqrt{1^2 \times 12^2 + 2^2 \times 8^2}\)",
    r"\(m_3 \cdot 4 = 20\)",
    r"\(m_3 = \frac{20}{4} = 5\) kg"))

at(5)

q(8, "System of Particles and Rotational Motion",
  p(r"A rod PQ of mass M and length L is hinged at end P. The rod is kept horizontal by a massless string tied to point Q as shown in figure. When string is cut, the initial angular acceleration of the rod is -",
    img(8, 5, (440, 595, 740, 765), "a horizontal rod PQ of mass M and length L hinged at end P and held by a vertical string tied to end Q and fixed to the ceiling")),
  opts(r"\(\frac{3g}{2L}\)", r"\(\frac{g}{L}\)", r"\(\frac{2g}{L}\)", r"\(\frac{2g}{3L}\)"),
  ["A"],
  p(r"\(\tau = I\alpha\)",
    img(8, 5, (480, 920, 710, 1030), "the rod with its weight Mg acting at its centre, a distance L/2 from the hinge"),
    r"\(\frac{L}{2}Mg = \frac{ML^2}{3}\alpha\)",
    r"\(\alpha = \frac{3g}{2L}\)"))

q(9, "System of Particles and Rotational Motion",
  p(r"A small object of uniform density rolls up a curved surface with an initially velocity 'v'. It reaches upto a maximum height of \(\frac{3v^2}{4g}\) with respect to the initial position. The object is -"),
  opts("Ring", "Solid sphere", "Hollow sphere", "Disc"),
  ["D"],
  p("Using mechanical energy conservation",
    r"\(\frac{1}{2}mv^2\left(1 + \frac{k^2}{R^2}\right) = mg\left(\frac{3v^2}{4g}\right)\)",
    r"\(1 + \frac{k^2}{R^2} = \frac{3}{2}\)",
    r"\(\frac{k^2}{R^2} = \frac{1}{2}\)",
    "So, body is disc or solid cylinder."))

at(6)

q(10, "Gravitation",
  p(r"A body of mass 'm' is taken from the earth's surface to the height equal to twice the radius (R) of the earth. The change in potential energy of body will be -"),
  opts("mg 2R", r"\(\frac{2}{3}\) mgR", "3 mgR", r"\(\frac{1}{3}\) mgR"),
  ["B"],
  p(r"\(\Delta U = \frac{mgh}{1 + \frac{h}{R}} = \frac{mg\,2R}{1 + 2} = \frac{2}{3}mgR\)",
    "h = 2R"))

q(11, "Gravitation",
  p(r"Infinite number of bodies, each of mass 2 kg are situated on x-axis at distances 1m, 2m, 4m, 8m, ... , respectively, from the origin. The resulting gravitational potential due to this system at the origin will be -"),
  opts("\\(-G\\)", r"\(-\frac{8}{3}G\)", r"\(-\frac{4}{3}G\)", r"\(-4G\)"),
  ["D"],
  p(r"\(V_g = -\frac{G(2)}{1} - \frac{G(2)}{2} - \frac{G(2)}{4} - \frac{G(2)}{8} \ldots\infty\)",
    r"\(V_g = -2G\left[1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \ldots\infty\right]\)",
    r"\(= -2G\left[\frac{1}{1 - \frac{1}{2}}\right] = -2G(2) = -4G\)"))

at(7)

q(12, "Mechanical Properties of Solids",
  p("The following four wires are made of the same material. Which of these will have the largest extension when the same tension is applied ?"),
  opts("length = 50 cm, diameter = 0.5 mm", "length = 100 cm, diameter = 1 mm", "length = 200 cm, diameter = 2 mm", "length = 300 cm, diameter = 3 mm"),
  ["A"],
  p(r"\(Y = \frac{MgL}{\Delta L \cdot A}\)",
    r"\(\Delta L = \frac{mgL}{Y A}\)",
    r"\(\Delta L \propto \frac{L}{A}\)"))

q(13, "Mechanical Properties of Fluids",
  p("The wettability of a surface by a liquid depends primarily on -"),
  opts("viscosity", "surface tension", "density", "angle of contact between the surface and the liquid"),
  ["D"],
  p("The wettability of a surface by a liquid depends on angle of contact between the surface and the liquid."))

q(14, "Thermodynamics",
  p(r"The molar specific heats of an ideal gas at constant pressure and volume are denoted by \(C_p\) and \(C_v\), respectively. If \(\gamma = \frac{C_p}{C_v}\) and R is the universal gas constant, then \(C_v\) is equal to -"),
  opts(r"\(\frac{1 + \gamma}{1 - \gamma}\)", r"\(\frac{R}{\gamma - 1}\)", r"\(\frac{\gamma - 1}{R}\)", r"\(\gamma R\)"),
  ["B"],
  p(r"\(C_p - C_v = R\)",
    r"\(\Rightarrow \frac{C_p}{C_v} - \frac{C_v}{C_v} = \frac{R}{C_v}\)",
    r"\(\gamma - 1 = \frac{R}{C_v}\)",
    r"\(\therefore C_v = \frac{R}{\gamma - 1}\)"))

at(8)

q(15, "Thermal Properties of Matter",
  p("A piece of iron is heated in a flame. It first becomes dull red then becomes reddish yellow and finally turns to white hot. The correct explanation for the above observation is possible by using -"),
  opts("Stefan's law", "Wien's displacement law", "Kirchoff's law", "Newton's law of cooling"),
  ["B"],
  p(r"We know Wien's displacement law \(\lambda_m \propto \frac{1}{T}\)"))

q(16, "Thermodynamics",
  p(r"A gas is taken through the cycle A \(\to\) B \(\to\) C \(\to\) A, as shown. What is the net work done by the gas ?",
    img(16, 8, (380, 450, 800, 680), "a P-V diagram with pressure in units of 10^5 Pa and volume in units of 10^-3 m^3: A at (2, 2), B at (7, 6) and C at (7, 2), the cycle going A to B to C to A")),
  opts("2000 J", "1000 J", "zero", "- 2000 J"),
  ["B"],
  p("We know work done = Area under P-V curve",
    r"\(= \frac{1}{2} \times 4 \times 10^5 \times 5 \times 10^{-3}\)",
    r"\(= 10 \times 10^5 \times 10^{-3} = 1000\) J"))

q(17, "Thermodynamics",
  p(r"During an adiabatic process, the pressure of a gas is found to be proportional to the cube of its temperature. The ratio of \(\frac{C_p}{C_v}\) for the gas is -"),
  opts(r"\(\frac{4}{3}\)", "2", r"\(\frac{5}{3}\)", r"\(\frac{3}{2}\)"),
  ["D"],
  p("In adiabatic process",
    r"\(P \propto T^{\gamma/(\gamma - 1)}\)",
    r"and \(P \propto T^3\)",
    r"\(\frac{\gamma}{\gamma - 1} = 3\)",
    r"\(\therefore \gamma = 3\gamma - 3\)",
    r"\(-2\gamma = -3\), so \(\gamma = \frac{3}{2}\)"))

at(9)

q(18, "Kinetic Theory",
  p(r"In the given (V - T) diagram, what is the relation between pressures \(P_1\) and \(P_2\) ?",
    img(18, 9, (480, 205, 710, 345), "a V against T graph with two straight lines through the origin, P1 at angle theta1 and the steeper P2 at angle theta2 above it")),
  opts(r"\(P_2 = P_1\)", r"\(P_2 > P_1\)", r"\(P_2 < P_1\)", "cannot be predicted"),
  ["C"],
  p("Ideal gas equation PV = nRT",
    r"and \(\frac{V}{T} \propto \frac{1}{P}\) by equation",
    r"and by graph \(\frac{V}{T} = \tan\theta\)",
    r"\(\therefore \frac{1}{P} \propto \tan\theta\)",
    r"\(\theta\uparrow\), \(\tan\theta\uparrow\), \(P\downarrow\)",
    r"\(\therefore P_1 > P_2\)"))

q(19, "Kinetic Theory",
  p(r"The amount of heat energy required to raise the temperature of 1 g of Helium at NTP, from \(T_1\) K to \(T_2\) K is -"),
  opts(r"\(\frac{3}{8}N_a k_B (T_2 - T_1)\)", r"\(\frac{3}{2}N_a k_B (T_2 - T_1)\)", r"\(\frac{3}{4}N_a k_B (T_2 - T_1)\)", r"\(\frac{3}{4}N_a k_B \left(\frac{T_2}{T_1}\right)\)"),
  ["A"],
  p(r"\(E = \frac{f}{2}nRT\) OR \(= \frac{f}{2}NkT\)",
    r"\(\because N = n N_A\)",
    r"\(= \frac{3}{2} n N_A k_B T = \frac{3}{8} N_A k_B T\)",
    r"\(n = \frac{m}{M} = \frac{1}{4}\)",
    r"where \(N_A\) = Avagadro's number, \(k_B\) = Boltzmann const."))

at(10)

q(20, "Waves",
  p(r"A wave travelling in the +ve x-direction having displacement along y-direction as 1m, wavelength \(2\pi\)m and frequency of \(\frac{1}{\pi}\) Hz is represented by -"),
  opts(r"\(y = \sin(x - 2t)\)", r"\(y = \sin(2\pi x - 2\pi t)\)", r"\(y = \sin(10\pi x - 20\pi t)\)", r"\(y = \sin(2\pi x + 2\pi t)\)"),
  ["A"],
  p(r"\(y = a\sin(\omega t - kx)\)",
    "OR",
    r"\(y = a\sin(kx - \omega t)\)",
    r"\(\therefore y = \sin[x - 2t]\) ...(1)",
    r"\(k = \frac{2\pi}{\lambda} = \frac{2\pi}{2\pi}\)",
    r"\(\omega = 2\pi\nu = 2\pi\cdot\frac{1}{\pi} = 2\)",
    "a = 1m"))

q(21, "Waves",
  p("It we study the vibration of a pipe open at both ends, then the following statement is not true -"),
  opts("Open end will be antinode", "Odd harmonics of the fundamental frequency will be generated", "All harmonics of the fundamental frequency will be generated", "Pressure change will be maximum at both ends"),
  ["D"],
  p("When pipe is open at both ends then ratio of frequency",
    r"(i) \(\nu : 2\nu : 3\nu : 4\nu : 5\nu\)",
    r"where \(\nu = \frac{v}{2L}\)",
    "odd and even both harmonics will present",
    "So, option (1), (2) and (3) are correct.",
    r"\(\therefore\) pressure variation is minimum at antinode",
    r"\(\therefore\) (4) is wrong option."))

q(22, "Waves",
  p("A source of unknown frequency gives 4 beats/s, when sounded with a source of known frequency 250 Hz. The second harmonic of the source of unknown frequency gives five beats per second, when sounded with a source of frequency 513 Hz. The unknown frequency is -"),
  opts("254 Hz", "246 Hz", "240 Hz", "260 Hz"),
  ["A"],
  p(r"\(\nu' = 250 \pm 4 = 254\) OR 246",
    r"\(\nu'' = 2\nu'\) and \(\nu'' = 513 \pm 5 = 518\) OR 508",
    "So, 508 = 2.(254)",
    r"OR \(\nu'' = 2.(\nu')\)",
    "Answer is (254 Hz)."))

at(11)

q(23, "Electric Charges and Fields",
  p("Two pith balls carrying equal charges are suspended from a common point by strings of equal length, the equilibrium separation between them is r. Now the strings are rigidly clamped at half the height. The equilibrium separation between the balls now become -",
    img(23, 11, (380, 465, 810, 655), "two charged pith balls on strings of height y with separation r, and the same balls with the strings clamped at half the height y/2 and separation r")),
  opts(r"\(\left(\frac{1}{\sqrt{2}}\right)^2\)", r"\(\left(\frac{r}{\sqrt[3]{2}}\right)\)", r"\(\left(\frac{2r}{\sqrt{3}}\right)\)", r"\(\left(\frac{2r}{3}\right)\)"),
  ["B"],
  p(img(23, 11, (480, 780, 710, 1010), "a pith ball in equilibrium under the tension T with components T cos theta and T sin theta, the electric force Fe and the weight mg"),
    "At balance",
    r"\(T\cos\theta = mg\)",
    r"\(T\sin\theta = F_e = \frac{Kq^2}{r^2}\)",
    r"\(\tan\theta = \frac{Kq^2}{r^2 mg} = \frac{r/2}{y}\)",
    r"\(y = \frac{mgr^3}{2kq^2}\) ....(1)",
    r"\(y \propto r^3\)",
    r"\(r \propto y^{1/3}\)",
    r"\(r' \propto (y/2)^{1/3} \propto \frac{r}{2^{1/3}}\)"))

at(12)

q(24, "Electrostatic Potential and Capacitance",
  p(r"A, B and C are three points in a uniform electric field. The electric potential is -",
    img(24, 12, (460, 205, 735, 360), "three points in a uniform electric field E directed to the right: A above, B on the middle field line to the left and C below")),
  opts("maximum at A", "maximum at B", "maximum at C", "same at all the three points A, B and C"),
  ["B"],
  p("Electric field is from high potential to low potential.",
    "So, potential is maximum at B."))

q(25, "Current Electricity",
  p(r"A wire of resistance 4\(\Omega\) is stretched to twice its original length. The resistance of stretched wire would be -"),
  opts(r"2\(\Omega\)", r"4\(\Omega\)", r"8\(\Omega\)", r"16\(\Omega\)"),
  ["D"],
  p("At constant volume",
    r"\(R \propto \ell^2\)",
    r"\(\Rightarrow R' = 4R = 16\Omega\)"))

q(26, "Current Electricity",
  p(r"The internal resistance of a 2.1 V cell which gives a current of 0.2A through a resistance of 10\(\Omega\) is -"),
  opts(r"0.2\(\Omega\)", r"0.5\(\Omega\)", r"0.8\(\Omega\)", r"1.0\(\Omega\)"),
  ["B"],
  p(r"\(I = \frac{E}{R + r}\)",
    r"\(0.2 = \frac{2.1}{10 + r}\)",
    "2 + 0.2 r = 2.1",
    "0.2 r = 0.1",
    r"\(r = 0.5\Omega\)"))

q(27, "Current Electricity",
  p("The resistances of the four arms P, Q, R and S in a Wheatstone's bridge are 10 ohm, 30 ohm, 30 ohm and 90 ohm, respectively. The e.m.f. and internal resistance of the cell are 7 volt and 5 ohm respectively. If the galvanometer resistance is 50 ohm, the current drawn from the cell will be -"),
  opts("1.0 A", "0.2 A", "0.1 A", "2.0 A"),
  ["B"],
  p(r"\(\because \frac{P}{Q} = \frac{R}{S}\) \(\Rightarrow\) Balanced bridge",
    "Equivalent resistance of bridge",
    r"\(= \frac{40 \times 120}{40 + 120} = 30\Omega\)",
    r"\(\therefore I_{battery} = \frac{7}{30 + 5} = 0.2\) A"),
  note="The source page ends before the options; options and their order taken from the published NEET 2013 paper (IIT Kanpur SATHEE).")

at(13)

q(28, "Moving Charges and Magnetism",
  p(r"When a proton is released from rest in a room, it starts with an initial acceleration \(a_0\) towards west. When it is projected towards north with a speed \(v_0\) it moves with an initial acceleration \(3a_0\) toward west. The electric and magnetic fields in the room are -"),
  opts(r"\(\frac{ma_0}{e}\) west, \(\frac{2ma_0}{ev_0}\) up", r"\(\frac{ma_0}{e}\) west, \(\frac{2ma_0}{ev_0}\) down", r"\(\frac{ma_0}{e}\) east, \(\frac{3ma_0}{ev_0}\) up", r"\(\frac{ma_0}{e}\) east, \(\frac{3ma_0}{ev_0}\) down"),
  ["B"],
  p(r"\(\vec{F}_L = \vec{F}_e + \vec{F}_m = q\vec{E} + q(\vec{v} \times \vec{B})\)",
    r"\(ma_0 = qE + 0\) ....(1)",
    r"\(E = \frac{ma_0}{q}\) so \(\vec{E} = \frac{ma_0}{e}\) in west",
    r"\(\vec{F}_L = \vec{F}_e + \vec{F}_m\)",
    r"\(3ma_0 = qE + q(\vec{v} \times \vec{B}) \Rightarrow q(\vec{v} \times \vec{B}) = 2ma_0\) (west)",
    r"\(\vec{F}_m = q\vec{v} \times \vec{B}\)",
    r"\(B = \frac{2ma_0}{qv}\) in vertically downward"))

q(29, "Moving Charges and Magnetism",
  p("A current loop in a magnetic field -"),
  opts("experiences a torque whether the field is uniform or non-uniform in all orientations",
       "can be in equilibrium in one orientation",
       "can be in equilibrium in two orientations, both the equilibrium states are unstable",
       "can be in equilibrium in two orientations, one stable while the other is unstable"),
  ["D"],
  p(img(29, 14, (520, 210, 670, 390), "a current loop with its magnetic moment M parallel to the field B, and the field B pointing the opposite way"),
    r"\(\theta = 0^\circ\) stable equilibrium",
    r"\(\theta = 180^\circ\) unstable equilibrium"))

at(14)

q(30, "Magnetism and Matter",
  p(r"A bar magnet of length '\(l\)' and magnetic dipole moment 'M' is bent in the form of an arc as shown in figure. The new magnetic dipole moment will be -",
    img(30, 14, (470, 540, 720, 730), "a bar magnet bent into an arc of radius r subtending 60 degrees at its centre, with the two poles marked by dots")),
  opts(r"M", r"\(\frac{3}{\pi}M\)", r"\(\frac{2}{\pi}M\)", r"\(\frac{M}{2}\)"),
  ["B"],
  p(img(30, 14, (170, 865, 390, 1050), "the arc of radius r subtending 60 degrees with the straight line of length r joining its ends"),
    r"\(l = \frac{\pi}{3}r\)",
    r"\(r = \frac{3l}{\pi}\)",
    r"\(M' = m(r) = m\left(\frac{3l}{\pi}\right) = \frac{3M}{\pi}\)"))

q(31, "Electromagnetic Induction",
  p("A wire loop is rotated in a magnetic field. The frequency of change of direction of the induced e.m.f. is -"),
  opts("once per revolution", "twice per revolution", "four times per revolution", "six times per revolution"),
  ["B"],
  p(img(31, 15, (180, 205, 450, 390), "graph of induced emf e against time t, a sine wave with a positive half cycle followed by a negative half cycle"),
    r"\(e = N\omega AB\sin\omega t\)",
    "direction of e.m.f. changed two times"))

at(15)

q(32, "Alternating Current",
  p("A coil of self-inductance L is connected in series with a bulb B and an AC source. Brightness of the bulb decreases when -"),
  opts("frequency of the AC source is decreased", "number of turns in the coil is reduced", r"a capacitance of reactance \(X_C = X_L\) is included in the same circuit", "an iron rod is inserted in the coil"),
  ["D"],
  p(img(32, 15, (180, 695, 400, 900), "a series circuit of an inductor of self-inductance L, a bulb and an AC source E carrying current I"),
    r"\(L = \frac{\mu_0\mu_r N^2 A}{l}\)",
    r"\(\downarrow I = \frac{E}{\sqrt{\omega^2 L^2 + R^2}} = \frac{E}{\sqrt{\omega^2 L^2\uparrow + R^2}}\)",
    r"\(L \propto \mu_r\)",
    "L is increased when iron rod inserted",
    "So current decreased"))

q(33, "Electromagnetic Waves",
  p("The condition under which a microwave oven heats up a food item containing water molecules most efficiently is -"),
  opts("The frequency of the microwaves must match the resonant frequency of water molecules",
       "The frequency of the microwaves has no relation with natural frequency of water molecules",
       "Microwaves are heat waves, so always produce heating",
       "Infra-red waves produce heating in a microwave oven"),
  ["A"],
  p("In the presence of microwave water molecules oscillates the frequency of microwave and large heat is developed."))

at(16)

q(34, "Atoms",
  p("Ratio of longest wave lengths corresponding to Lyman and Balmer series in hydrogen spectrum is -"),
  opts(r"\(\frac{5}{27}\)", r"\(\frac{3}{23}\)", r"\(\frac{7}{29}\)", r"\(\frac{9}{31}\)"),
  ["A"],
  p(img(34, 16, (170, 320, 620, 490), "hydrogen energy levels n = 1 to 4 and infinity, with the transition from n = 2 to n = 1 marked longest wavelength of Lyman and the transition from n = 3 to n = 2 marked longest wavelength of Balmer"),
    r"\(\frac{1}{\lambda_\ell} = R(1)^2\left[\frac{1}{1^2} - \frac{1}{2^2}\right] = \frac{3R}{4}\)",
    r"\(\lambda_\ell = \frac{4}{3R}\) ....(1)",
    r"\(\frac{1}{\lambda_b} = R(1)^2\left[\frac{1}{2^2} - \frac{1}{3^2}\right] = \frac{5R}{36}\)",
    r"\(\lambda_b = \frac{36}{5R}\) ....(2)",
    r"\(\frac{\lambda_\ell}{\lambda_b} = \frac{4}{3R} \times \frac{5R}{36} = \frac{5}{3 \times 9} = \frac{5}{27}\)"))

q(35, "Nuclei",
  p("The half-life of a radioactive isotope 'X' is 20 years. It decays to another element 'Y' which is stable. The two elements 'X' and 'Y' were found to be in the ratio 1 : 7 in a sample of a given rock. The age of the rock is estimated to be -"),
  opts("40 years", "60 years", "80 years", "100 years"),
  ["B"],
  p(r"Half-life of X \(\Rightarrow T_X = 20\) years",
    "X (Active) : Y (Stable) = 1 : 7",
    r"\(\frac{N}{N_0} = \frac{1}{1 + 7} = \frac{1}{8} = \frac{1}{2^n} = \frac{1}{2^3}\)",
    r"\(n = 3 = \frac{t}{T} = \frac{t}{20}\)",
    "t = 60 years"))

q(36, "Nuclei",
  p("A certain mass of Hydrogen is changed to Helium by the process of fusion. The mass defect in fusion reaction is 0.02866 u. The energy liberated per u is - (Given 1 u = 931 MeV)"),
  opts("2.67 MeV", "26.7 MeV", "6.675 MeV", "13.35 MeV"),
  ["C"],
  p(r"\({}_1H^2 + {}_1H^2 \longrightarrow {}_2He^4\)",
    r"Mass defect \(= \Delta m = 0.02866\) u",
    r"Total energy \(= E = \Delta mc^2 = 0.02866 \times 931\) MeV = 26.68 MeV",
    r"Energy liberated per u \(= \frac{E}{A} = \frac{26.68}{4} = 6.678\) MeV"))

at(17)

q(37, "Dual Nature of Radiation and Matter",
  p(r"For photoelectric emission from certain metal the cutoff frequency is \(\nu\). If radiation of frequency \(2\nu\) impinges on the metal plate, the maximum possible velocity of the emitted electron will be (m is the electron mass) -"),
  opts(r"\(\sqrt{h\nu/(2m)}\)", r"\(\sqrt{h\nu/m}\)", r"\(\sqrt{2h\nu/m}\)", r"\(2\sqrt{h\nu/m}\)"),
  ["C"],
  p(r"Cutoff frequency = \(\nu\)",
    r"Work function = \(\phi = h\nu\)",
    r"Use, \(E = K.E. + \phi\)",
    r"\(2h\nu = \frac{1}{2}mv^2 + h\nu\)",
    r"\(\frac{1}{2}mv^2 = 2h\nu - h\nu = h\nu\)",
    r"\(v = \sqrt{\frac{2h\nu}{m}}\)"))

q(38, "Dual Nature of Radiation and Matter",
  p(r"The wavelength \(\lambda_e\) of an electron and \(\lambda_p\) of a photon of same energy E are related by -"),
  opts(r"\(\lambda_p \propto \lambda_e^2\)", r"\(\lambda_p \propto \lambda_e\)", r"\(\lambda_p \propto \sqrt{\lambda_e}\)", r"\(\lambda_p \propto \frac{1}{\sqrt{\lambda_e}}\)"),
  ["A"],
  p("de-Broglie wavelength for an electron",
    r"\(\lambda_e = \frac{h}{\sqrt{2mE}}\) or \(\lambda_e \propto \frac{1}{\sqrt{E}}\)",
    r"or \(\lambda_e^2 \propto \frac{1}{E}\) ....(1)",
    r"Wavelength of photon \(\Rightarrow \lambda_p = \frac{hc}{E}\)",
    r"or \(\lambda_p \propto \frac{1}{E}\) ....(2)",
    "From equation (1) and (2)",
    r"\(\lambda_e^2 \propto \lambda_p\)"))

at(18)

q(39, "Ray Optics and Optical Instruments",
  p(r"A plano convex lens fits exactly into a plano concave lens. Their plane surfaces are parallel to each other. If lenses are made of different materials of refractive indices \(\mu_1\) and \(\mu_2\) and R is the radius of curvature of the curved surface of the lenses, then the focal length of the combination is -"),
  opts(r"\(\frac{R}{2(\mu_1 + \mu_2)}\)", r"\(\frac{R}{2(\mu_1 - \mu_2)}\)", r"\(\frac{R}{(\mu_1 - \mu_2)}\)", r"\(\frac{2R}{(\mu_2 - \mu_1)}\)"),
  ["C"],
  p(img(39, 18, (230, 405, 340, 620), "a plano convex lens of index mu1 fitted into a plano concave lens of index mu2, forming a rectangular block with a curved interface"),
    r"Focal length of first lens \(\frac{1}{f_1} = (\mu_1 - 1)\left(\frac{1}{\infty} - \frac{1}{-R}\right) = \frac{\mu_1 - 1}{R}\)",
    r"Focal length of second lens \(\frac{1}{f_2} = (\mu_2 - 1)\left(\frac{1}{-R} - \frac{1}{\infty}\right) = -\frac{(\mu_2 - 1)}{R}\)",
    "So focal length of the combination",
    r"\(\frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} = \frac{\mu_1 - 1}{R} - \frac{(\mu_2 - 1)}{R}\)",
    r"\(\frac{1}{f} = \frac{\mu_1 - \mu_2}{R}\)",
    r"\(f = \frac{R}{\mu_1 - \mu_2}\)"))

q(40, "Ray Optics and Optical Instruments",
  p("For a normal eye, the cornea of eye provides a converging power of 40D and the least converging power of the eye lens behind the cornea is 20D. Using this information, the distance between the retina and the cornea-eye lens can be estimated to be -"),
  opts("5 cm", "2.5 cm", "1.67 cm", "1.5 cm"),
  ["C"],
  p("(lens + cornea) should form image of distance object at retina",
    "Converging power (40 + 20) D = 60 D",
    "Using lens equation",
    r"\(\frac{1}{v} - \frac{1}{\infty} = \frac{60}{100}\)",
    r"\(v = \frac{5}{3}\) cm = 1.67 cm",
    "So distance between retina and cornea should be 1.67 cm."))

at(19)

q(41, "Wave Optics",
  p(r"In Young's double slit experiment, the slits are 2mm apart and are illuminated by photons of two wavelengths \(\lambda_1 = 12000\) Å and \(\lambda_2 = 10000\) Å. At what minimum distance from the common central bright fringe on the screen 2m from the slit will a bright fringe from one interference pattern coincide with a bright fringe from the other ?"),
  opts("8 mm", "6 mm", "4 mm", "3 mm"),
  ["B"],
  p(r"d = 2 mm ; D = 2 m",
    r"Fringe width for first wave length 12000 Å",
    r"\(\beta_1 = \frac{\lambda_1 D}{d} = \frac{12000 \times 10^{-10} \times 2}{2 \times 10^{-3}} = 1.2 \times 10^{-3}\) m = 1.2 mm",
    "For second wave length",
    r"\(\beta_2 = \frac{\lambda_2 D}{d} = \frac{10000 \times 10^{-10} \times 2}{2 \times 10^{-3}} = 1\) mm",
    "At 6 mm distance from center bright fringe 5<sup>th</sup> fringe of first coincides with 6<sup>th</sup> of second."))

q(42, "Wave Optics",
  p("A parallel beam of fast moving electrons is incident normally on a narrow slit. A fluorescent screen is placed at a large distance from the slit. If the speed of the electrons is increased, which of the following statements is correct ?"),
  opts("Diffraction pattern is not observed on the screen in the case of electrons",
       "The angular width of the central maximum of the diffraction pattern will increase",
       "The angular width of the central maximum will decrease",
       "The angular width of the central maximum will be unaffected"),
  ["C"],
  p("As speed of an electron increases.",
    "Its de-Broglie wavelength decreases",
    r"\(\left\{\lambda = \frac{h}{mv}\right\}\)",
    r"and angular width for central maxima is \(\omega = \frac{2\lambda}{d}\)",
    r"\(\omega \propto \lambda \propto \frac{1}{v}\)"))

q(43, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In a n-type semiconductor, which of the following statements is true -"),
  opts("Electrons are majority carriers and trivalent atoms are dopants",
       "Electrons are minority carriers and pentavalent atoms are dopants",
       "Holes are minority carriers and pentavalent atoms are dopants",
       "Holes are majority carriers and trivalent atoms are dopants"),
  ["C"],
  p("In n-type - Minority are hole and dopant are pentavalent."))

at(20)

q(44, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In a common emitter (CE) amplifier having a voltage gain G, the transistor used has transconductance 0.03 mho and current gain 25. If the above transistor is replaced with another one with transconductance 0.02 mho and current gain 20, the voltage gain will be -"),
  opts(r"\(\frac{2}{3}\) G", "1.5G", r"\(\frac{1}{3}\) G", r"\(\frac{5}{4}\) G"),
  ["A"],
  p(r"Voltage gain \(= \frac{V_o}{V_i} = \frac{I_o R_o}{V_i} = g_m R_0\)",
    r"\(A \propto g_m\)",
    r"\(\frac{G}{G'} = \frac{g_{m_1}}{g_{m_2}} \Rightarrow G' = \frac{2}{3}G\)"))

q(45, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output (X) of the logic circuit shown in figure will be -",
    img(45, 20, (430, 725, 760, 780), "a logic circuit in which inputs A and B feed a NAND gate whose output feeds a second NAND gate with its inputs joined, giving output X")),
  opts(r"\(X = \overline{\overline{A}}\,.\,\overline{\overline{B}}\)", r"\(X = \overline{A.B}\)", r"\(X = A.B\)", r"\(X = \overline{A + B}\)"),
  ["C"],
  p(img(45, 20, (170, 880, 600, 945), "the same circuit with the first gate output labelled A.B complemented and the final output y equal to A.B"),
    "NAND + NOT = AND"))

paper.save()
