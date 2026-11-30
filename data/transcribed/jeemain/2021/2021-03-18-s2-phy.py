"""18 Mar 2021 Shift 2, Physics, from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number {n})."

at(2)

q(1, "Motion in a Straight Line",
  p("The velocity &ndash; displacement graph of a particle is shown in the figure.",
    img(1, 2, (515, 268, 672, 408), "a velocity-displacement graph: v falls linearly from v0 on the v-axis to zero at x = x0 on the x-axis"),
    "The acceleration &ndash; displacement graph of the same particle is represented by :"),
  [{"label": "A", "body": img(1, 2, (200, 437, 372, 553), "a-x graph: a straight line sloping downwards from a positive value on the a-axis to zero at some x")},
   {"label": "B", "body": img(1, 2, (636, 437, 800, 553), "a-x graph: a horizontal straight line at a negative constant value of a")},
   {"label": "C", "body": img(1, 2, (205, 565, 355, 667), "a-x graph: a straight line rising from a negative value of a on the a-axis up to zero at some x")},
   {"label": "D", "body": img(1, 2, (636, 553, 798, 667), "a-x graph: a horizontal straight line at a positive constant value of a")}],
  ["C"],
  p(r"\(a = v\left(\frac{dv}{dx}\right)\) (where dv/dx is negative)",
    "v is decreasing",
    "So, a will increase, hence correct option is (3)."))

q(2, "Kinetic Theory",
  p("Consider a sample of oxygen behaving like an ideal gas. At 300 K, the ratio of root mean square (rms) velocity to the average velocity of gas molecule would be :",
    r"(Molecular weight of oxygen is 32 g/mol; R = 8.3 J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>)"),
  opts(r"\(\sqrt{\frac{3}{3}}\)", r"\(\sqrt{\frac{3\pi}{8}}\)", r"\(\sqrt{\frac{8\pi}{3}}\)", r"\(\sqrt{\frac{8}{3}}\)"),
  ["B"],
  p(r"\(v_{rms} = \sqrt{\frac{3RT}{M_0}}\ ;\ v_{avg} = \sqrt{\frac{8RT}{\pi M_0}}\ ;\ \frac{v_{rms}}{v_{avg}} = \sqrt{\frac{3\pi}{8}}\)"))

q(3, "Magnetism and Matter",
  p("Which of the following statements are correct ?",
    "(A) Electric monopoles do not exist whereas magnetic monopoles exist.",
    "(B) Magnetic field lines due to a solenoid at its ends and outside cannot be completely straight and confined.",
    "(C) Magnetic field lines are completely confined within a toroid.",
    "(D) Magnetic field lines inside a bar magnet are not parallel.",
    r"(E) \(\chi = -1\) is the condition for a perfect diamagnetic material, where \(\chi\) is magnetic susceptibility.",
    "Choose the correct answer from the options given below :"),
  opts("(A) and (B) only", "(C) and (E) only", "(B) and (C) only", "(B) and (D) only"),
  ["B"],
  None)

at(3)

q(4, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave propagating along y-direction can have the following pair of electric field (\(\vec{E}\)) and magnetic field (\(\vec{B}\)) components."),
  opts(r"\(E_y,\ B_x\) or \(E_x,\ B_y\)", r"\(E_x,\ B_z\) or \(E_z,\ B_x\)", r"\(E_x,\ B_y\) or \(E_y,\ B_x\)", r"\(E_y,\ B_z\) or \(E_z,\ B_z\)"),
  ["B"],
  p("Electric and magnetic field vibrates perpendicular to the direction of propagation of wave & also perpendicular to each other so option (2) is the correct answer."))

q(5, "Nuclei",
  p("The decay of a proton to neutron is :"),
  opts("possible only inside the nucleus", "not possible but neutron to proton conversion is possible",
       r"always possible as it is associated only with \(\beta^+\) decay", "not possible as proton mass is less than the neutron mass"),
  ["A"],
  None)

q(6, "Oscillations",
  p(r"The function of time representing a simple harmonic motion with a period of \(\frac{\pi}{\omega}\) is :"),
  opts(r"\(3\cos\left(\frac{\pi}{4} - 2\omega t\right)\)", r"\(\sin^2(\omega t)\)", r"\(\sin(\omega t) + \cos(\omega t)\)", r"\(\cos(\omega t) + \cos(2\omega t) + \cos(3\omega t)\)"),
  ["A", "B"],
  p(r"(1) \(3\cos\left(\frac{\pi}{4} - 2\omega t\right)\)",
    r"\(T = \frac{2\pi}{2\omega} = \frac{\pi}{\omega}\)",
    r"(2) \(\sin^2(\omega t) = \frac{1}{2}(1 - \cos 2\omega t)\)",
    r"\(T = \frac{2\pi}{2\omega} = \frac{\pi}{\omega}\)",
    "Option 1 & 2 are correct answers but option (1) is the direct answer."),
  note="The PDF gives the answer as \"1 & 2\" and says option (1) is the direct answer; both options are accepted.")

q(7, "Electromagnetic Induction",
  p("The time taken for the magnetic energy to reach 25% of its maximum value, when a solenoid of resistance R, inductance L is connected to a battery, is :"),
  opts(r"\(\frac{L}{R}\ln 2\)", "Infinite", r"\(\frac{L}{R}\ln 10\)", r"\(\frac{L}{R}\ln 5\)"),
  ["A"],
  p(r"\(i = i_0(1 - e^{-Rt/L})\)",
    r"\(\frac{1}{2}Li^2 = 25\%\) of \(\frac{1}{2}Li_0^2\)",
    r"\(i_0^2\left(1 - e^{-Rt/L}\right)^2 = \frac{i_0^2}{4}\)",
    r"\(1 - e^{-Rt/L} = \frac{1}{2}\)",
    r"\(Rt/L = \ln 2\)",
    r"\(t = \frac{L}{R}\ln 2\)"))

at(4)

q(8, "Moving Charges and Magnetism",
  p(r"A proton and an \(\alpha\)-particle, having kinetic energies \(K_p\) and \(K_\alpha\) respectively, enter into a magnetic field at right angles. The ratio of the radii of trajectory of proton to that of \(\alpha\)-particle is 2 : 1. The ratio of \(K_p : K_\alpha\)"),
  opts("4 : 1", "1 : 4", "8 : 1", "1 : 8"),
  ["A"],
  p(r"\(R = \frac{mv}{qB}\)",
    r"\(R = \frac{\sqrt{2mK}}{qB}\)",
    r"\(K = \frac{R^2q^2B^2}{2m}\)",
    r"\(\frac{K_p}{K_\alpha} = \left(\frac{R_p}{R_\alpha}\right)^2 \times \frac{m_\alpha}{m_p} \times \left(\frac{q_p}{q_\alpha}\right)^2\ ;\ \frac{K_p}{K_\alpha} = 4 \times 4 \times \frac{1}{4} = 4\)"))

q(9, "Ray Optics and Optical Instruments",
  p("Three rays of light, namely red (R), green (G) and blue (B) are incident on the face PQ of a right angled prism PQR as shown in the figure. The refractive indices of the material of the prism for red, green and blue wavelength are 1.27, 1.42 and 1.49 respectively. The colour of the ray (s) emerging out of the face PR is :",
    img(9, 4, (440, 625, 752, 845), "a right-angled prism PQR with the right angle at Q, P at the top and R at the bottom right; three horizontal rays B, G and R (blue at the top, red at the bottom) hit the vertical face PQ")),
  opts("red", "blue", "blue and green", "green"),
  ["A"],
  p(img(9, 4, (170, 930, 450, 1130), "the green or blue ray entering face PQ undeviated and striking the hypotenuse PR at 45 degrees, with the normal and angle r marked at the point of incidence"),
    r"Applying Snell's law \(1 \times \sin r = \mu \times \sin 45^\circ\)",
    r"\(\sin r = \frac{\mu}{\sqrt{2}}\)",
    r"Ray for which \(\mu > \sqrt{2}\), \(\sin r\) will be greater than 1 that is not possible",
    r"\(\therefore\) that ray will not come out",
    r"For green and Blue \(\mu = 1.42\) and \(\mu = 1.49\) which is more than \(\sqrt{2}\) so green and blue undergo total internal reflection. Only red colour will pass out of face PR."))

at(5)

q(10, "Thermodynamics",
  p(r"For an adiabatic expansion of an ideal gas, the fractional change in its pressure is equal to (where \(\gamma\) is the ratio of specific heats) :"),
  opts(r"\(-\gamma\frac{dV}{V}\)", r"\(-\gamma\frac{V}{dV}\)", r"\(\frac{dV}{V}\)", r"\(-\frac{1}{\gamma}\frac{dV}{V}\)"),
  ["A"],
  p("We know for adiabatic process",
    r"\(PV^\gamma = c\)",
    r"\(P(\gamma V^{\gamma-1})dV + V^\gamma dP = 0\)",
    r"\(P\gamma dV + VdP = 0\ ;\ \frac{dP}{P} = -\frac{\gamma dV}{V}\)"))

q(11, "Thermodynamics",
  p("An ideal gas in a cylinder is separated by a piston in such a way that the entropy of one part is \\(S_1\\) and that of the other part is \\(S_2\\). Given that \\(S_1 \\gt S_2\\). If the piston is removed then the total entropy of the system will be :"),
  opts(r"\(S_1 \times S_2\)", r"\(S_1 + S_2\)", r"\(\frac{S_1}{S_2}\)", r"\(S_1 - S_2\)"),
  ["B"],
  p("Entropy is an extensive property, so it can be additive.",
    r"Hence entropy of system \(S = S_1 + S_2\)",
    img(11, 5, (175, 675, 645, 800), "a cylinder divided by a piston into two parts with entropies S1, S2 and volumes V1, V2, and an arrow to the same cylinder without the piston with entropy S and volume V = V1 + V2")))

q(12, "Gravitation",
  p(r"A particle of mass m moves in a circular orbit under the central potential field, \(U(r) = C/r\), where C is a positive constant. The correct &ndash; velocity graph of the particle's motion is :"),
  [{"label": "A", "body": img(12, 5, (200, 875, 390, 1045), "r against v graph: a curve falling steeply from large r near the r-axis and flattening towards the v-axis, like an inverse curve")},
   {"label": "B", "body": img(12, 5, (634, 860, 832, 1045), "r against v graph: a curve rising from the origin, almost flat along the v-axis at first and then curving steeply upwards")},
   {"label": "C", "body": img(12, 5, (200, 1048, 410, 1225), "r against v graph: a quarter-circle-like arc starting high on the r-axis and curving down to the v-axis")},
   {"label": "D", "body": img(12, 5, (634, 1048, 832, 1225), "r against v graph: a straight line rising from the origin")}],
  ["A"],
  p(r"\(F(x) = -\frac{\partial u}{\partial x} = \frac{C}{x^2}\)",
    r"\(v = \sqrt{\frac{C}{xm}}\ ;\ v \propto \frac{1}{x^{1/2}}\)"))

at(6)

q(13, "Alternating Current",
  p(r"In a series LCR circuit, the inductive reactance (\(X_L\)) is 10 \(\Omega\) and the capacitive reactance (\(X_C\)) is 4\(\Omega\). The resistance (R) in the circuit is 6\(\Omega\). The power factor of the circuit is :"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{\sqrt{3}}{2}\)"),
  ["A"],
  p(img(13, 6, (140, 320, 370, 500), "a phasor diagram with R along the x-axis, X_L upwards and X_C downwards along the y-axis, and the resultant of R and X_L minus X_C at angle theta to R"),
    r"\(\tan\theta = \frac{X_L - X_C}{R} = \frac{10 - 4}{6} = 1\)",
    r"\(\theta = 45^\circ\)",
    r"Power factor \(= \cos\theta = \cos 45^\circ = \frac{1}{\sqrt{2}}\)"))

q(14, "Work, Energy and Power",
  p(r"An object of mass \(m_1\) collides with another object of mass \(m_2\), which is at rest. After the collision the objects move with equal speeds in opposite direction. The ratio of the masses \(m_2 : m_1\) is :"),
  opts("1 : 1", "1 : 2", "2 : 1", "3 : 1"),
  ["D"],
  p(img(14, 6, (170, 940, 700, 1030), "before the collision m1 moves right with speed u towards m2 at rest; after the collision m1 moves left and m2 moves right, each with speed v"),
    "Conservation of momentum",
    r"\(m_1u = -m_1v + m_2v\)",
    "consider collision is elastic",
    r"\(e = 2v/u\)",
    r"\(u = 2v\)",
    r"\(m_1(2v) = -m_1v + m_2v\)",
    r"\(3m_1 = m_2\)",
    r"\(m_2/m_1 = 3\)"))

at(7)

q(15, "System of Particles and Rotational Motion",
  p("A solid cylinder of mass m is wrapped with an inextensible light string and, is placed on a rough inclined plane as shown in the figure. The frictional force acting between the cylinder and the inclined plane is :",
    img(15, 7, (505, 175, 675, 458), "a solid cylinder on an incline of 60 degrees; a string wound round the cylinder runs up the incline parallel to the surface to a fixed support at the top"),
    r"[The coefficient of static friction, \(\mu_s\), is 0.4]"),
  opts(r"\(\frac{mg}{5}\)", "0", r"\(\frac{7}{2}mg\)", "5 mg"),
  ["A"],
  p(img(15, 7, (170, 605, 470, 790), "free-body diagram of the cylinder on the 60 degree incline: tension T and friction f both up the slope, and mg sin 60 degrees down the slope"),
    "In equilibrium",
    r"\(\tau_0 = 0\)",
    r"\(T \times R - f \times R = 0\)",
    r"\(T = f\)",
    r"\(T + f = Mg\sin 60^\circ\)",
    r"\(f = \frac{mg}{2}\sin 60^\circ\)",
    r"\(f = \frac{\sqrt{3}}{4}mg\)",
    r"but \(f_{max} = \mu mg\cos 60^\circ = 0.2\) mg",
    r"Here \(f > f_{max}\) so friction force on the cylinder is \(f_{max} = 0.2\) mg"))

q(16, "Gravitation",
  p(r"The angular momentum of a planet of mass M moving around the sun the in an elliptical orbit is \(\vec{L}\). The magnitude of the areal velocity of the planet is"),
  opts(r"\(\frac{L}{M}\)", r"\(\frac{4L}{M}\)", r"\(\frac{L}{2M}\)", r"\(\frac{2L}{M}\)"),
  ["C"],
  p(r"Areal velocity \(= \frac{L}{2m}\)",
    img(16, 8, (678, 198, 1088, 425), "a planet of mass m moving along an elliptical orbit around the Sun at O, from A to B in time dt, with position vector r, velocity v, displacement v dt, angle theta and the perpendicular v dt sin theta marked; triangle OAB shaded"),
    r"Suppose a planet is revolving around the sun and at any instant its velocity is v, and angle between radius vector (\(\vec{r}\)) and velocity (\(\vec{v}\)). In dt time, it moves by a distance vdt, during this dt time, area swept by the radius vector will be OAB which can be assumed to be a triangle",
    r"\(dA = \frac{1}{2}\)(Base)(Perpendicular height)",
    r"\(dA = \frac{1}{2}(r)(vdt\sin\theta)\)",
    r"so rate of area swept \(\frac{dA}{dt} = \frac{1}{2}vr\sin\theta\)",
    r"we can write \(\frac{dA}{dt} = \frac{1}{2}\frac{mvr\sin\theta}{m}\)",
    r"where \(mvr\sin\theta\) = angular momentum of the planet about the sun, which remains conserved (constant)",
    r"\(\Rightarrow \frac{dA}{dt} = \) Areal velocity \(= \frac{L_{planet/sun}}{2m} = \frac{L}{2m}\)"))

at(8)

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The correct relation between \(\alpha\) (ratio of collector current to emitter current) and \(\beta\) (ratio of collector current to base current) of a transistor is :"),
  opts(r"\(\beta = \frac{\alpha}{1+\alpha}\)", r"\(\beta = \frac{1}{1-\alpha}\)", r"\(\alpha = \frac{\beta}{1+\beta}\)", r"\(\alpha = \frac{\beta}{1-\alpha}\)"),
  ["C"],
  p(r"\(I_E = I_C + I_B\)",
    r"\(\frac{I_E}{I_C} = 1 + \frac{I_E}{I_C}\)",
    r"\(\frac{1}{\alpha} = 1 + \frac{1}{\beta}\ ;\ \alpha = \frac{\beta}{1+\beta}\)"),
  note="The working has a slip in its second line (it writes \\(\\frac{I_E}{I_C} = 1 + \\frac{I_E}{I_C}\\) where \\(1 + \\frac{I_B}{I_C}\\) is meant); the answer is unaffected.")

q(18, "Dual Nature of Radiation and Matter",
  p(r"The speed of electrons in a scanning electron microscope is \(1 \times 10^7\) ms<sup>&minus;1</sup>. If the protons having the same speed are used instead of electrons, then the resolving power of scanning proton microscope will be changed by a factor of :"),
  opts(r"\(\sqrt{1837}\)", r"\(\frac{1}{1837}\)", r"\(\frac{1}{\sqrt{1837}}\)", "1837"),
  ["D"],
  p(r"R.P. \(\propto 1/\lambda\)",
    r"\(\frac{R.P._P}{R.P._e} = \frac{\lambda_e}{\lambda_P} = \frac{m_P}{m_e} = 1837\)"))

at(9)

q(19, "System of Particles and Rotational Motion",
  p("Consider a uniform wire of mass M and L. It is bent into a semicircle. Its moment of inertia about a line perpendicular to the plane of the wire passing through the centre is :"),
  opts(r"\(\frac{1}{4}\frac{ML^2}{\pi^2}\)", r"\(\frac{ML^2}{\pi^2}\)", r"\(\frac{2}{5}\frac{ML^2}{\pi^2}\)", r"\(\frac{1}{2}\frac{ML^2}{\pi^2}\)"),
  ["B"],
  p(r"Moment of inertia of ring \(= MR^2 = M\left(\frac{L}{\pi}\right)^2 = \frac{ML^2}{\pi^2}\)"))

q(20, "Gravitation",
  p(r"If the angular velocity of earth's spin is increased such that the bodies at the equator start floating the duration of the day would be approximately : [Take g = 10 ms<sup>&minus;2</sup>, the radius of earth, R = 6400 &times; 10<sup>3</sup> m, Take \(\pi\) = 3.14]"),
  opts("1200 minutes", "does not change", "60 minutes", "84 minutes"),
  ["D"],
  p(r"For weightlessness, N = 0",
    img(20, 9, (550, 520, 820, 770), "the Earth as a circle with its spin axis, the equator drawn dashed, and at the equator the weight mg directed inwards and the centrifugal term m R omega squared directed outwards"),
    r"\(mg = mR\omega^2\)",
    r"\(\omega = \sqrt{\frac{g}{R}}\)",
    r"Time period, \(T = 2\pi\sqrt{\frac{R}{g}}\)",
    r"R = 6400 km, g = 9.8 m/s<sup>2</sup>",
    "T = 84 minutes"))

q(21, "Wave Optics",
  p(r"A galaxy is moving away from the earth at a speed of 286 kms<sup>&minus;1</sup>. The shift in the wavelength of a redline at 630 nm is x &times; 10<sup>&minus;10</sup> m.",
    "The value of x, to the nearest integer, is________.",
    r"[Take the value of speed of light c, as \(3 \times 10^8\) ms<sup>&minus;1</sup>]"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\upsilon' = \upsilon\sqrt{\frac{1 + v/c}{1 - v/c}}\)",
    r"\(v \lll c\) thus",
    r"\(\lambda' = \lambda\left(1 + \frac{v}{c}\right)\)",
    r"\(\lambda' - \lambda = \frac{\lambda v}{c}\)",
    r"\(= \frac{630 \times 10^{-9} \times 286 \times 10^3}{3 \times 10^8} = 210 \times 286 \times 10^{-14} = 6 \times 10^{-10}\)",
    r"\(x = 6\)"),
  note=NUM_NOTE.format(n=1))

at(10)

q(22, "Motion in a Plane",
  p("The projectile motion of a particle of mass 5 g is shown in the figure.",
    img(22, 10, (462, 172, 725, 258), "a projectile path from point A on the ground to point B on the ground, launched at 45 degrees at A and landing at 45 degrees at B", level=225),
    r"The initial velocity of the particle is \(5\sqrt{2}\) ms<sup>&minus;1</sup> and the resistance is assumed to be negligible.",
    r"The magnitude of the change in momentum between the points A and B is x &times; 10<sup>&minus;2</sup> kgms<sup>&minus;1</sup>.",
    "The value of x, to the nearest integer, is................"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(J = \Delta P = Ft = mgT_f = 5 \times 10^{-3} \times 10 \times \frac{2 \times 5\sqrt{2} \times \frac{1}{\sqrt{2}}}{g}\)",
    r"\(= 5 \times 10^{-3} \times 10 = 0.05\) kg-m/s",
    r"\(= 5 \times 10^{-2}\) kg m/s",
    r"\(x = 5\)"),
  note=NUM_NOTE.format(n=2))

q(23, "Current Electricity",
  p("Consider a 72 cm long wire AB as shown in the figure. The galvanometer jockey is placed at P on AB at a distance x cm from A. The galvanometer shows zero deflection.",
    img(23, 10, (495, 722, 695, 868), "a Wheatstone-type bridge: a 12 ohm resistor and a 6 ohm resistor in series on top with a galvanometer G joining their junction C to the jockey P on wire AB, a battery below the wire, and the distance x from A to P marked", level=225),
    "The value of x, to the nearest integer, is ____________."),
  [],
  {"value": 48, "tolerance": 0},
  p("Balanced Wheatstone bridge condition",
    r"\(\frac{12}{6} = \frac{x}{72 - x}\)",
    r"\(2 = \frac{x}{72 - x}\)",
    r"\(144 - x = 2x\)",
    r"\(x = 48\)"),
  note=NUM_NOTE.format(n=3))

at(11)

q(24, "Mechanical Properties of Fluids",
  p("Consider a water tank as shown in the figure. It's cross-sectional area is 0.4 m<sup>2</sup>. The tank has an opening B near the bottom whose cross-section area is 1 cm<sup>2</sup>. A load of 24 kg is applied on the water at the top when the height of the water level is 40 cm above the bottom, the velocity of water coming out the opening B is v ms<sup>&minus;1</sup>. The value of v, to the nearest integer, is____________.[Take value of g to be 10 ms<sup>&minus;2</sup>]",
    img(24, 11, (505, 280, 685, 470), "a water tank with a piston carrying a 24 kg load at the top (A) and a small opening B near the bottom of the right wall from which water sprays out")),
  [],
  {"value": 3, "tolerance": 0},
  p("Applying continuity equation",
    r"\(AV_1 = aV_2\)",
    r"\(0.4 \times 10^4 V_1 = 1 \times V_2\)",
    r"\(\frac{V_1}{V_2} = \frac{1}{4 \times 10^3}\). Here \(V_1 \lll V_2\)",
    "Applying Bernoulli",
    r"\((P_a + P_w) + \frac{\rho V_1^2}{2} + \rho \times 10 \times 0.4 = P_a + \frac{\rho V_2^2}{2} + 0\)",
    r"\(\frac{240}{0.4} + 10^3 \times 10 \times 0.4 = \frac{1}{2} \times 10^3 \times V_2^2\)",
    r"\(\frac{600}{10^3} + 4 = \frac{1}{2}V_2^2\)",
    r"\(4.6 \times 2 = V_2^2\ ;\ V_2 \approx 3\) m/s"),
  note=NUM_NOTE.format(n=4))

q(25, "Current Electricity",
  p(r"Two wires of same length and thickness having specific resistances 6 \(\Omega\) cm and 3 \(\Omega\) cm respectively are connected in parallel. The effective resistivity is \(\rho\ \Omega\) cm. The value of \(\rho\), to the nearest integer, is _______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(R_0 = \frac{\rho\ell}{A}\)",
    r"\(R_{eq} = \frac{R_1R_2}{R_1 + R_2} \Rightarrow \frac{\frac{3\ell}{A} \times \frac{6\ell}{A}}{\frac{3\ell}{A} + \frac{6\ell}{A}} \Rightarrow \frac{2\ell}{A}\)",
    r"By comparing \(R_{eq}\) with \(\frac{\rho_{eq}\ell}{2A}\)",
    r"\(\rho_{eq} = 4\)"),
  note=NUM_NOTE.format(n=5))

at(12)

q(26, "Electric Charges and Fields",
  p(r"An infinite number of point charges, each carrying 1 \(\mu\)C charge, are placed along the y-axis at y = 1m, 2 m, 4m, 8m ..................",
    r"The total force on a 1 C point charge, placed at the origin, is x &times; 10<sup>3</sup> N.",
    r"[Take \(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \mathrm{Nm^2/C^2}\)]"),
  [],
  {"value": 12, "tolerance": 0},
  p(img(26, 12, (140, 350, 365, 570), "point charges on the y-axis at y = 1, 2, 4 and 8, and the 1 C charge at the origin where the x-axis crosses"),
    r"\(F = \frac{Kq_1q_2}{1^2} + \frac{Kq_1q_2}{2^2} + \frac{Kq_1q_2}{4^2} + \frac{Kq_1q_2}{8^2}\)",
    r"\(F = Kq_1q_2\left(1 + \frac{1}{4} + \frac{1}{16} + \frac{1}{64} \ldots\right)\)",
    r"\(F = 9 \times 10^9 \times 1 \times 10^{-6}\left(\frac{1}{1 - \frac{1}{4}}\right) = 9 \times 10^3 \times \frac{4}{3} = 12 \times 10^3\) N"),
  note=NUM_NOTE.format(n=6))

q(27, "Units and Measurement",
  p(r"The radius of a sphere is measured to be (7.50 &plusmn; 0.85) cm. Suppose the percentage error in its volume is x. The value of x, to the nearest x, is_________."),
  [],
  {"value": 34, "tolerance": 0},
  p(r"\(V\) = volume \(= \frac{4}{3}\pi r^3\)",
    r"\(\ln V = \ln\left(\frac{4\pi}{3}\right) + \ln r^3\)",
    r"\(\frac{dV}{V} = \frac{3dr}{r}\)",
    r"Percentage error in volume \(= \frac{3\Delta r}{r} \times 100 = \frac{3 \times 0.85}{7.5} \times 100 = 34\%\)"),
  note=NUM_NOTE.format(n=7) + " The working's second line and its \"3dr/4\" look mistyped; the answer 34 is correct.")

q(28, "Electromagnetic Waves",
  p("A TV transmission tower antenna is at a height of 20 m. Suppose that the receiving antenna is at.",
    "(i) ground level",
    "(ii) a height of 5 m.",
    "The increase in antenna range in case (ii) relative to case (i) is n%",
    "The value of n, to the nearest integer, is____"),
  [],
  {"value": 50, "tolerance": 0},
  p(r"Range at ground \(= \sqrt{2Rh} = \sqrt{2R(20)}\)",
    r"Range at a height of 5m \(= \sqrt{2Rh} + \sqrt{2Rh'}\)",
    "Where h = 20m and h' = 5m",
    r"Increase in range \(= \frac{\sqrt{2Rh'}}{\sqrt{2Rh}} \times 100 = \frac{\sqrt{5}}{\sqrt{20}} \times 100 = 50\%\)"),
  note=NUM_NOTE.format(n=8))

at(13)

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The typical output characteristics curve for a transistor working in the common-emitter configuration is shown in the figure.",
    img(29, 13, (400, 373, 790, 640), "output characteristics of a common-emitter transistor: I_C in mA (0 to 8) against V_CE in volts, with flat curves at I_C about 2, 4, 6 and 8 mA for I_B = 10, 20, 30 and 40 microamperes"),
    "The estimated current gain from the figure is ____________."),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(\beta = \frac{\Delta i_C}{\Delta i_B} = \frac{2 \times 10^{-3}}{10 \times 10^{-6}} = 200\)"),
  note=NUM_NOTE.format(n=9))

q(30, "Work, Energy and Power",
  p(r"A ball of mass 4 kg, moving with a velocity of 10 ms<sup>&minus;1</sup>, collides with a spring of length 8 m and force constant 10 Nm<sup>&minus;1</sup>. The length of the compressed spring is x m. The value of x, to the nearest integer, is ___________."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(30, 13, (605, 910, 905, 1045), "a 4 kg block moving left at 10 m/s towards a spring attached to a wall, the spring's natural length marked as 8 m"),
    r"\(\frac{1}{2}kx^2 = \frac{1}{2}mv^2\)",
    r"\(10 \times x^2 = 4 \times 10^2\)",
    r"\(x = \sqrt{40} \approx 6.32\) m compression in spring",
    r"Length of spring will be \(8 - 6.32 = 1.68 \approx 2\) m"),
  key="Verified on review (Resonance: 6)",
  note=NUM_NOTE.format(n=10) + " Resonance's working used 100 x^2 instead of 10 x^2 (k = 10 N/m), getting a 2 m compression and a 6 m length. Correctly, 10 x^2 = 400 gives a compression of 6.32 m, so the compressed spring is 8 - 6.32 = 1.68 m long, i.e. 2; the working was corrected.")

paper.save()
