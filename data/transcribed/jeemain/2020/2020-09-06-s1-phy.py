"""6 Sep 2020 Shift 1, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Waves",
  p(r"A sound source S is moving along a straight track with speed v, and is emitting sound of frequency \(\nu_0\). An observer is standing at a finite distance, at the point O, from the track. The time variation of frequency heard by observer is best represented by :",
    r"(\(t_0\) represents the instant when the distance between the source and observer is minimum)"),
  opts(img(1, 3, (200, 598, 400, 732), "graph of frequency against time: a smooth hump rising above the dashed level nu_0 and peaking at t_0, then falling back to nu_0", level=228),
       img(1, 3, (565, 588, 798, 732), "graph of frequency against time: a smooth dip below the dashed level nu_0 with its minimum at t_0, returning to nu_0", level=228),
       img(1, 3, (205, 755, 415, 882), "graph of frequency against time: a constant level above nu_0 up to t_0, then a sudden drop to a constant level below nu_0", level=228),
       img(1, 3, (560, 740, 798, 882), "graph of frequency against time: a smooth continuously decreasing curve from above nu_0, crossing the dashed level nu_0 at t_0 and levelling off below it", level=228)),
  ["D"],
  p(img(1, 3, (195, 975, 480, 1110), "a source S moving with velocity v along a straight line, with the line from S to the observer O making angle theta with the track"),
    r"Observed frequency will be \(\nu = \frac{V_{sound} + V\cos\theta}{V_{sound}}\nu_0\)",
    r"Using this formula we can say that observed frequency will decrease continuously and it becomes equal to original frequency when \(\theta = 90^\circ\). So correct graph is",
    img(1, 3, (170, 1262, 410, 1400), "graph of frequency against time: a smooth continuously decreasing curve crossing the dashed level nu_0 at t_0", level=228)))

at(4)

q(2, "System of Particles and Rotational Motion",
  p("Shown in the figure is a hollow ice-cream cone (it is open at top). If its mass is M, radius of its top is R and height, H, then its moment of inertia about its axis is",
    img(2, 4, (455, 225, 590, 438), "a hollow cone with its apex pointing down and its axis dashed; the top radius is marked R and the height H", level=228)),
  opts(r"\(\frac{M(R^2 + H^2)}{4}\)", r"\(\frac{MR^2}{3}\)", r"\(\frac{MH^2}{3}\)", r"\(\frac{MR^2}{2}\)"),
  ["D"],
  p("It can be assumed as several parts of discs having different radius, so",
    r"\(I = \int dI = \int dm(r^2)\) &hellip;(i)",
    img(2, 4, (165, 640, 345, 860), "the cone of height H and top radius R with a thin disc of radius r at height y above the apex, the half-angle at the apex being theta", level=228),
    "From diagram",
    r"\(\frac{r}{y} = \tan\theta = \frac{R}{H}\)",
    r"\(r = \frac{R}{H}\cdot y\) &hellip;(ii)",
    r"\(dm = \rho(\pi r^2)dy\) &hellip;(iii)",
    "From equation (i), (ii) and (iii)",
    r"\(I = \frac{MR^2}{2}\)"))

q(3, "Moving Charges and Magnetism",
  p(r"A particle of charge q and mass m is moving with a velocity \(-v\hat{i}\ (v \neq 0)\) towards a large screen placed in the Y-Z plane at distance d. If there is magnetic field \(\vec{B} = B_0\hat{k}\), the minimum value of v for which the particle will not hit the screen is :"),
  opts(r"\(\frac{2qdB_0}{m}\)", r"\(\frac{qdB_0}{3m}\)", r"\(\frac{qdB_0}{m}\)", r"\(\frac{qdB_0}{2m}\)"),
  ["C"],
  p(img(3, 5, (225, 150, 350, 355), "a particle arriving with velocity v along a semicircular path that just touches the screen, the distance from the starting line to the screen being d"),
    "The radius of circular path in given magnetic field is",
    r"\(r = d = \frac{mv}{qB_0}\)",
    r"So \(v = \frac{qB_0 d}{m}\)"))

at(5)

q(4, "Electric Charges and Fields",
  p(r"Charges \(Q_1\) and \(Q_2\) are at points A and B of a right angle triangle OAB. The resultant electric field at point O is perpendicular to the hypotenuse, then \(Q_1/Q_2\) is proportional to :",
    img(4, 5, (455, 638, 695, 825), "a right-angled triangle OAB with the right angle at O, charge Q1 at A at distance x1 above O and charge Q2 at B at distance x2 to the right of O", level=228)),
  opts(r"\(\frac{x_2^2}{x_1^2}\)", r"\(\frac{x_1^3}{x_2^3}\)", r"\(\frac{x_2}{x_1}\)", r"\(\frac{x_1}{x_2}\)"),
  ["D"],
  p(img(4, 5, (165, 978, 475, 1245), "the triangle with the two field components F1 (along OA, downward) and F2 (along OB, to the left) at O and their resultant dashed, perpendicular to the hypotenuse, the angle theta marked at B and at O"),
    r"\(\tan\theta = \frac{x_1}{x_2} = \frac{F_2}{F_1} = \frac{KQ_2/x_2^2}{KQ_1/x_1^2}\)",
    r"\(\frac{Q_1}{Q_2} = \frac{x_1}{x_2}\)"))

at(6)

q(5, "Gravitation",
  p("A satellite is in an elliptical orbit around a planet P. It is observed that the velocity of the satellite when it is farthest from the planet is 6 times less than that when it is closest to the planet. The ratio of distances between the satellite and the planet at closest and farthest points is :"),
  opts("1 : 2", "1 : 6", "3 : 4", "1 : 3"),
  ["B"],
  p(img(5, 6, (175, 330, 535, 510), "an elliptical orbit with the planet at a focus: the closest point at distance r1 with speed 6v and the farthest point at distance r2 with speed v"),
    "From angular momentum conservation",
    r"\(mv_1r_1 = mv_2r_2\)",
    r"\(\frac{r_1}{r_2} = \frac{v_2}{v_1} = \frac{1}{6}\)"))

q(6, "Alternating Current",
  p(r"An AC circuit has \(R = 100\,\Omega\), \(C = 2\,\mu\)F and \(L = 80\) mH, connected in series. The quality factor of the circuit is :"),
  opts("400", "0.5", "2", "20"),
  ["C"],
  p(r"The quality factor of LCR circuit is given by \(Q = \frac{\omega L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{1}{100}\sqrt{\frac{80\times10^{-3}}{2\times10^{-6}}} = 2\)"))

q(7, "Ray Optics and Optical Instruments",
  p("A point like object is placed at distance of 1 m in front of a convex lens of focal length 0.5 m. A plane mirror is placed at a distance of 2 m behind the lens. The position and nature of the image formed by the system is :"),
  opts("2.6 m from the mirror, real", "1 m from the mirror, virtual", "1 m from the mirror, real", "2.6 m from the mirror, virtual"),
  ["A"],
  p(img(7, 6, (185, 1150, 600, 1395), "an object O 1 m in front of a convex lens, a plane mirror 2 m behind the lens, with the first image I1 formed between them and the virtual image I2 behind the mirror; distances of 1 m are marked"),
    r"For \(I_1\) applying lens formula",
    r"\(\frac{1}{v_1} - \frac{1}{-1} = \frac{1}{0.5}\)",
    r"\(v_1 = 1\)",
    r"For \(I_2\) applying condition of plane mirror",
    r"for final image (\(I_3\)) again applying lens formula",
    r"\(\frac{1}{v_3} - \frac{1}{-3} = \frac{1}{0.5}\)",
    r"\(v_3 = \frac{3}{5}\)",
    "The distance of final image from mirror",
    r"\(D = \frac{3}{5} + 3\)",
    r"\(D = 2.6\)",
    "The image will be real (but it is given virtual in answer)"),
  key="Verified on review (printed key: option 4)",
  note="The lens images the object 1 m behind it, the mirror puts I2 1 m behind the mirror (3 m from the lens), and the returning rays converge through the lens to v = 0.6 m on the object side: 2.6 m from the mirror, formed by converging rays, so real, option (1). The printed key (4) says virtual; the printed solution itself says real.")

at(7)

q(8, "Oscillations",
  p("An object of mass m is suspended at the end of a massless wire of length L and area of cross-section, A. Young modulus of the material of the wire is Y. If the mass is pulled down slightly its frequency of oscillation along the vertical direction is :"),
  opts(r"\(f = \frac{1}{2\pi}\sqrt{\frac{mL}{YA}}\)", r"\(f = \frac{1}{2\pi}\sqrt{\frac{YL}{mA}}\)",
       r"\(f = \frac{1}{2\pi}\sqrt{\frac{mA}{YL}}\)", r"\(f = \frac{1}{2\pi}\sqrt{\frac{YA}{mL}}\)"),
  ["D"],
  p(r"\(f = \frac{1}{2\pi}\sqrt{\frac{k}{m}} = \frac{1}{2\pi}\left(\sqrt{\frac{YA}{mL}}\right)\)"))

at(8)

q(9, "Work, Energy and Power",
  p(r"If the potential energy between two molecules is given by \(U = \frac{A}{r^6} + \frac{B}{r^{12}}\), then at equilibrium, separation between molecules, and the potential energy are :"),
  opts(r"\(\left(\frac{B}{A}\right)^{\frac{1}{6}}, 0\)", r"\(\left(\frac{2B}{A}\right)^{\frac{1}{6}}, \frac{A^2}{4B}\)",
       r"\(\left(\frac{2B}{A}\right)^{\frac{1}{6}}, -\frac{A^2}{2B}\)", r"\(\left(\frac{B}{2A}\right)^{\frac{1}{6}}, -\frac{A^2}{2B}\)"),
  ["B"],
  p(r"\(U = \frac{A}{r^6} + \frac{B}{r^{12}}\)",
    r"\(f = -\frac{dU}{dr}\)",
    "For equilibrium",
    r"\(f = 0\)",
    r"So \(r = \left(\frac{2B}{A}\right)^{\frac{1}{6}}, \frac{A^2}{4B}\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"For the given input voltage waveform \(V_{in}(t)\), the output voltage waveform \(V_0(t)\), across the capacitor is correctly depicted by :",
    img(10, 8, (315, 735, 762, 892), "a series circuit of a 1 kilo-ohm resistor and a 10 nF capacitor with the output taken across the capacitor, and the input waveform: square pulses of 5 V lasting 5 microseconds separated by gaps of 5 microseconds", level=228)),
  opts(img(10, 8, (205, 900, 430, 1040), "graph of Vo(t): a curve rising quickly to 2 V by about 5 microseconds and then staying flat at 2 V", level=228),
       img(10, 8, (560, 903, 782, 1040), "graph of Vo(t): a rising curve to 2 V at 5 microseconds, then a falling curve to zero at 10 microseconds, and rising again, in repeating arcs", level=228),
       img(10, 8, (205, 1060, 430, 1200), "graph of Vo(t): repeated arches rising from zero to 2 V at 5 microseconds and returning to zero at 10 microseconds, with the peaks dashed at 2 V", level=228),
       img(10, 8, (560, 1062, 788, 1200), "graph of Vo(t): a curve rising to just over 2 V at 5 microseconds, a slight sag to 2 V until 10 microseconds, then rising towards 3 V and levelling off", level=228)),
  ["D"],
  p(r"When first pulse is applied the potential across capacitor is given by \(V = V_0\left(1 - e^{-\frac{t}{RC}}\right)\),",
    r"When no pulse is applied, capacitor will discharge like \(V = V_0' e^{-t/RC}\) when again, second pulse is applied \(V = V_0\left(1 - e^{-\frac{t}{RC}}\right)\)",
    "Using all three equations the correct graph is :",
    img(10, 9, (170, 362, 400, 500), "graph of Vo(t): a curve rising to 2 V by 5 microseconds, nearly flat to 10 microseconds, then rising towards 3 V and levelling off", level=228)),
  note="The solution's exponent in the discharge equation is printed as e^{t/RC} (positive); it should be e^{-t/RC}. The answer is not affected.")

at(9)

q(11, "Motion in a Plane",
  p(r"A clock has a continuously moving second's hand of 0.1 m length. The average acceleration of the tip of the hand (in units of \(\mathrm{ms^{-2}}\)) is of the order of :"),
  opts(r"\(10^{-3}\)", r"\(10^{-1}\)", r"\(10^{-4}\)", r"\(10^{-2}\)"),
  ["A"],
  p("The instantaneous acceleration of tip is given by",
    r"\(a_c = \omega^2R = \left(\frac{2\pi}{60}\right)^2\times0.1 = \frac{1}{900} \approx 10^{-3}\)"))

q(12, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the correct output signal Y in the given combination of gates (as shown n) for the given inputs A and B.",
    img(12, 9, (455, 895, 735, 1112), "two NOT gates, one on input B and one on input A, feeding a NAND gate with output Y; below, the pulse waveforms of inputs A and B against time from 0 to 20", level=228)),
  opts(img(12, 9, (200, 1135, 560, 1230), "output waveform: a short pulse just after 5 and a long pulse from about 8 to 15", level=228),
       img(12, 9, (595, 1130, 950, 1225), "output waveform: a high level with a dip to zero at the start, a long high stretch, and a pulse near the end", level=228),
       img(12, 9, (200, 1255, 560, 1350), "output waveform: two pulses, one from about 8 to 10 and one from about 13 to 15", level=228),
       img(12, 9, (595, 1245, 950, 1340), "output waveform: two narrow pulses, one just after 5 and one just before 15, with nothing else", level=228)),
  ["D"],
  p("Truth table",
    r"A = 0, B = 1 : Y = 1",
    r"A = 1, B = 0 : Y = 1",
    r"A = 0, B = 0 : Y = 0",
    r"A = 1, B = 1 : Y = 1",
    img(12, 10, (200, 325, 570, 485), "output waveform against time: a pulse from 0 to 10 and another pulse from 15 to 20")),
  status="NEEDS_REVIEW",
  note="Checked on review: the gate is a NAND fed by NOT A and NOT B, so Y = A + B (OR), as the solution's truth table says. From the inputs (B high 0 to about 7.5, 10 to 15 and from about 19; A high about 5 to 7.5, 12.5 to 15, 17.5 to 19.5) Y should be high from 0 to 7.5, low 7.5 to 10, high 10 to 15, low 15 to 17.5 and high after. Only option (2) starts high with two dips, but its time marks do not line up; option (4), the printed key, is the complement (A NOR B) and fits only if the output bubble is ignored. The solution's own graph matches neither. Human: check the final NTA key for 6 Sep 2020 Shift 1 Q12; likely answer (2) or bonus.")

at(10)

q(13, "Dual Nature of Radiation and Matter",
  p(r"An electron, a doubly ionized helium ion (\(\mathrm{He^{++}}\)) and proton are having the same kinetic energy. The relation between their respective de-Broglie wavelength \(\lambda_e, \lambda_{He^{++}}\) and \(\lambda_p\) is :"),
  opts(r"\(\lambda_e \lt \lambda_p \lt \lambda_{He^{++}}\)", r"\(\lambda_e \gt \lambda_{He^{++}} \gt \lambda_p\)",
       r"\(\lambda_e \lt \lambda_{He^{++}} = \lambda_p\)", r"\(\lambda_e \gt \lambda_p \gt \lambda_{He^{++}}\)"),
  ["D"],
  p(r"\(\lambda = \frac{h}{mv} = \frac{h}{\sqrt{2mk}}\)",
    r"\(\lambda_e : \lambda_p : \lambda_{He^{++}} = \frac{1}{\sqrt{m_e}} : \frac{1}{\sqrt{m_p}} : \frac{1}{\sqrt{He^{++}}}\)",
    r"\(\frac{1}{\sqrt{9.1\times10^{-31}}} : \frac{1}{\sqrt{1.6\times10^{-27}}} : \frac{1}{\sqrt{4\times1.6\times10^{-27}}} = 84 : 2 : 1\)"))

q(14, "Laws of Motion",
  p(r"An insect is at the bottom of a hemispherical ditch of radius 1 m. It crawls up the ditch but starts slipping after it is at height h from the bottom. If the coefficient of friction between the ground and the insect is 0.75, then h is : (g = 10 \(\mathrm{ms^{-2}}\))"),
  opts("0.20 m", "0.60 m", "0.80 m", "0.45 m"),
  ["A"],
  p(img(14, 11, (165, 150, 480, 400), "a circle of radius R with the insect at a point on it at height h above the bottom; the radius makes angle theta with the vertical, and the forces mg, mg sin theta and mu mg cos theta are shown"),
    r"\(mg\sin\theta = \mu mg\cos\theta\)",
    r"\(\tan\theta = \mu = 0.75\)",
    r"\(\Rightarrow \theta = 37^\circ\)",
    r"\(\cos\theta = \frac{R-h}{R}\)",
    r"\(\cos 37^\circ = \frac{1-h}{1} \Rightarrow h = 0.2\)"))

at(11)

q(15, "Nuclei",
  p(r"You are given that Mass of \(^{7}_{3}\mathrm{Li} = 7.0160\) u, Mass of \(^{4}_{2}\mathrm{He} = 4.0026\) u and Mass of \(^{1}_{1}\mathrm{He} = 1.0079\) u When 20 g of \(^{7}_{3}\mathrm{Li}\) is converted into \(^{4}_{2}\mathrm{He}\) by proton capture, the energy liberated, (in kWh), is :",
    r"[Mass of nucleon = 1 \(\mathrm{GeV/c^2}\)]"),
  opts(r"\(1.33\times10^6\)", r"\(6.82\times10^5\)", r"\(8\times10^6\)", r"\(4.5\times10^5\)"),
  ["A"],
  p(r"\(E = \Delta mC^2\)",
    r"\(E = (1.0079 + 7.0160 - 2(4.0026))\times931\)",
    r"\(= 1.33\times10^6\)"))

q(16, "System of Particles and Rotational Motion",
  p(r"Four point masses, each of mass m, are fixed at the corners of a square of side l. The square is rotating with angular frequency \(\omega\), about an axis passing through one of the corners of the square and parallel to tis diagonal, as shown in the figure. The angular momentum of the square about the axis is",
    img(16, 11, (385, 1128, 600, 1342), "a square with a point mass at each corner and a dashed diagonal; an axis line passes through the top-left corner parallel to the diagonal running from bottom-left to top-right")),
  opts(r"\(m\ell^2\omega\)", r"\(3m\ell^2\omega\)", r"\(4m\ell^2\omega\)", r"\(2m\ell^2\omega\)"),
  ["B"],
  p(img(16, 12, (165, 145, 400, 360), "the square with the axis through its top-left corner; the perpendicular distance from the axis to the top-right and bottom-left corners is marked l over root 2"),
    r"\(I = M\left(\frac{\ell}{\sqrt{2}}\right)^2 + m(\sqrt{2}\,\ell)^2\)",
    r"\(= 3m\ell^2\)"))

at(12)

q(17, "Kinetic Theory",
  p(r"Molecules of an ideal gas are known to have three translational degrees of freedom. The gas is maintained at a temperature of T. The total internal energy, U of a mole of this gas, and the value of \(\gamma = \left(\frac{C_p}{C_v}\right)\) are given, respectively, by :"),
  opts(r"\(U = \frac{5}{2}RT\) and \(\gamma = \frac{6}{5}\)", r"\(U = 5RT\) and \(\gamma = \frac{7}{5}\)",
       r"\(U = 5RT\) and \(\gamma = \frac{6}{5}\)", r"\(U = \frac{5}{2}RT\) and \(\gamma = \frac{7}{5}\)"),
  ["D"],
  p(r"\(f = 5\)",
    r"\(\gamma = 1 + \frac{2}{f} = 1 + \frac{2}{5} = \frac{7}{5}\)",
    r"\(\frac{C_p}{C_v} = \frac{7}{5}\)"))

q(18, "Wave Optics",
  p("In the figure below, P and Q are two equally intense coherent sources emitting radiation of wavelength 20 m. The separation between P and Q is 5m and the phase of P is ahead of that of Q by 90&deg;. A, B and C are three distinct point of observation, each equidistant from the midpoint of PQ. The intensities of radiation at A, B, C will be in the ratio :",
    img(18, 12, (400, 1190, 715, 1345), "points C, P, Q and A on a horizontal dotted line in that order with P and Q close together near the middle, and point B directly above the midpoint of PQ", level=228)),
  opts("0 : 1 : 2", "4 : 1 : 0", "0 : 1 : 4", "2 : 1 : 0"),
  ["D"],
  p(r"\(\Delta P_A = \frac{\pi}{2}\times\frac{20}{2\pi} - 5 = 0\) so \(\Delta\phi_A = 0\)",
    r"\(\Delta P_B = \frac{\pi}{2}\times\frac{20}{2\pi} = 5\) so \(\Delta\phi_B = \frac{\pi}{2}\)",
    r"\(\Delta P_C = 5 + 5 = 10\) so \(\Delta\phi_C = \pi\)",
    r"\(I = I_0\cos^2\frac{\Delta\phi}{2}\)",
    r"so \(I_A = I_0\)",
    r"&amp; \(I_B = \frac{I_0}{2}\)",
    r"\(I_C = 0\)",
    r"so \(I_A : I_B : I_C = 2 : 1 : 0\)"))

at(13)

q(19, "Experimental Skills",
  p(r"A screw gauge has 50 divisions on its circular scale. The circular scale is 4 units ahead of the pitch scale marking, prior to use. Upon one complete rotation of the circular scale, a displacement of 0.5 mm is noticed on the pitch scale. The nature of zero error involved and the lest count of the screw gauge, are respectively :"),
  opts(r"Positive, 0.1 \(\mu\)m", r"Negative, 2 \(\mu\)m", r"Positive 10 \(\mu\)m", "Positive, 0.1 mm"),
  ["C"],
  p("Circular scale is 4 unit ahead means screw gage has positive zero error",
    r"\(= 4\times10\ \mu\)m \(= 40\ \mu\)m",
    r"Least count \(= \frac{0.5}{50} = \frac{1}{100}\) mm \(= 10\ \mu\)m."))

q(20, "Moving Charges and Magnetism",
  p(r"An electron is moving along +x direction with a velocity of \(6\times10^6\ \mathrm{ms^{-1}}\). It enters a region of uniform electric field of 300 V/cm pointing along +y direction. The magnitude and direction of the magnetic field set up in this region such that the electron keeps moving along the x direction will be :"),
  opts(r"\(5\times10^{-3}\)T, along + z direction", r"\(3\times10^{-4}\)T, along +z direction",
       r"\(3\times10^{-4}\) T, along \(-z\) direction", r"\(5\times10^{-3}\) T, along \(-z\) direction"),
  ["A"],
  p(r"\(qVB = qE\)",
    r"\(B = \frac{E}{V} = \frac{30000}{6\times10^6} = 5\times10^3\) T",
    r"Magnetic force \(F = q(\vec{V}\times\vec{B})\)",
    r"So Ans. \(5\times10^3\) T, along +Z direction"),
  note="The solution prints the magnitude as 5 x 10^3 T; the correct value, and the one in option (1), is 5 x 10^-3 T. The answer is not affected.")

at(14)

q(21, "Electromagnetic Induction",
  p(r"A part of a complete circuit is shown in the figure. At some instant, the value of current I is 1A and it is decreasing at a rate of \(10^2\mathrm{A\,s^{-1}}\). The value of the potential difference \(V_P - V_Q\), (in volts) at that instant is&ndash;",
    img(21, 14, (388, 930, 728, 1022), "part of a circuit from point P to point Q: an inductor L = 50 mH, then a 30 V battery, then a resistor R = 2 ohm, with the current I marked", level=228)),
  [],
  {"value": 33, "tolerance": 0},
  p(r"\(V_P - L\frac{dI}{dt} - 30 + RI = V_Q\)",
    r"\(V_P - V_Q = +50\times10^{-3}\times10^2 + 30 - 1\times2\)",
    r"\(= +5 + 30 - 2 = 33\)"))

q(22, "System of Particles and Rotational Motion",
  p(r"Two bodies of the same mass are moving with the same speed, but in different directions in a plane. They have a completely inelastic collision and move together thereafter with a final speed which is half of their initial velocities of the two bodies (in degree) is &ndash;"),
  [],
  {"value": 120, "tolerance": 0},
  p(img(22, 15, (190, 185, 440, 345), "two bodies of mass m approaching a point with equal speed v, each at angle theta to the dashed horizontal line, and the combined body moving off horizontally with speed v/2"),
    "Momentum conservation along x direction",
    r"\(2mv\cos\theta = (2m)\frac{v}{2}\)",
    r"\(\cos\theta = \frac{1}{2}\)",
    r"\(\theta = 60^\circ\)",
    r"then angle between their initial velocities \(= 120^\circ\)"),
  note="The question is printed with words missing ('a final speed which is half of their initial velocities of the two bodies (in degree) is'); it asks for the angle between the initial velocities. Kept as printed.")

at(15)

q(23, "Units and Measurement",
  p(r"The density of a solid metal sphere is diameter. The maximum error in the density of the sphere is \(\left(\frac{x}{100}\right)\%\). If the relative errors in measuring the mass and the diameter are 6.0% and 1.5% respectively, the value of x is &ndash;"),
  [],
  {"value": 1050, "tolerance": 0},
  p(r"\(\rho = \frac{m}{\frac{4}{3}\pi\left(\frac{d}{2}\right)^3}\)",
    r"\(\rho = \frac{6m}{\pi d^3}\)",
    "taking log",
    r"\(\ell n\rho = \ell nm - 3\ell nd\)",
    "Maximum error by differentiation",
    r"\(\frac{d\rho}{\rho} = \frac{dm}{m} + 3\frac{dd}{d}\)",
    r"\(\frac{d\rho}{\rho} = 6 + 3\times1.5\)",
    r"\(= 10.5\% = \frac{1050}{100}\%\)",
    r"Ans. \(x = 1050\)"),
  note="The question is printed with words missing ('The density of a solid metal sphere is diameter'); it is the density found from the measured mass and diameter. Kept as printed.")

at(16)

q(24, "Electromagnetic Waves",
  p(r"Suppose that intensity of a laser is \(\left(\frac{315}{\pi}\right)\mathrm{W/m^2}\). The rms electric field, in units of V/m associated with this source is close to the nearest integer is &ndash; (\(\varepsilon_0 = 8.86\times10^{-12}\mathrm{C^2Nm^{-2}}\); \(c = 3\times10^8\mathrm{ms^{-1}}\))"),
  [],
  {"value": 275, "tolerance": 0},
  p(r"\(\frac{1}{2}c\,\epsilon_0E_{rms}^2 = \frac{315}{\pi}\)",
    r"\(E_{rms} = \sqrt{\frac{315\times2}{\pi\times3\times10^8\times8.86\times10^{-12}}}\)",
    r"\(= \sqrt{\frac{630}{83.4612\times10^{-4}}}\)",
    r"\(= \sqrt{7.5484\times10^4}\)",
    r"\(= 2.75\times10^2 = 275\)"))

q(25, "Kinetic Theory",
  p(r"Initially a gas of diatomic molecules is contained in a cylinder of volume \(V_1\) at a pressure \(P_1\) and temperature 250 K. Assuming that 25% of the molecules get dissociated causing a change in number of moles. The pressure of the resulting gas at temperature 2000 K, when contained in a volume \(2V_1\) is given by \(P_2\). The ratio \(P_2/P_1\) is &ndash;"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(P_1 = P_1\)",
    r"\(V_1 = V_1\)",
    r"\(T_1 = 250\)",
    r"\(n_1 = n_0\)",
    r"\(n_2 = 0.75n_0 + 2\times0.25n_0 = 1.25n_0\)",
    r"\(V_2 = 2V_1\)",
    r"\(T_2 = 2000\)",
    r"\(P_1V_1 = n_1RT_1\)",
    r"\(P_2V_2 = n_2RT_2\)",
    r"\(P_1V_1 = n_0R\times250\) &hellip;(1)",
    r"\(P_2(2V_1) = 1.25n_0R(2000)\) &hellip;(2)",
    "equation (1) / (2)",
    r"\(\frac{P_1}{2P_2} = \frac{250}{1.25\times2000}\)",
    r"\(\frac{P_1}{P_2} = \frac{1}{5}\)",
    r"\(\frac{P_2}{P_1} = 5\)"))

paper.save()
