"""9 Apr 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-09-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Dual Nature of Radiation and Matter",
  p("A proton, an electron and an alpha particle have the same energies. Their de-Broglie wavelengths will be compared as: a"),
  opts(r"\(\lambda_e \gt \lambda_\alpha \gt \lambda_p\)", r"\(\lambda_\alpha \lt \lambda_p \lt \lambda_e\)",
       r"\(\lambda_p \lt \lambda_e \lt \lambda_\alpha\)", r"\(\lambda_p \gt \lambda_e \gt \lambda_\alpha\)"),
  ["B"],
  p(r"\(\lambda_{DB} = \frac{h}{p} = \frac{h}{\sqrt{2mk}}\)",
    r"\(\Rightarrow \lambda_{DB} \propto \frac{1}{\sqrt{m}}\)",
    r"\(\Rightarrow \lambda_\alpha \lt \lambda_p \lt \lambda_e\)"))

q(2, "Motion in a Straight Line",
  p("A particle moving in a straight line covers half the distance with speed 6 m/s. The other half is covered in two equal time intervals with speeds 9 m/s and 15 m/s respectively. The average speed of the particle during the motion is :"),
  opts("8.8 m/s", "10 m/s", "9.2 m/s", "8 m/s"),
  ["D"],
  p(img(2, 1, (185, 826, 410, 882), "a straight line A to D with B and C marked on it; the segment AB is covered in time t1 and each of the segments BC and CD, of length S, in time t"),
    r"BD \(\Rightarrow S = 9t + 15t = 24t\)",
    r"AB \(\Rightarrow S = 6t_1 = 24t \Rightarrow t_1 = 4t\)",
    r"\(\langle \text{speed} \rangle = \frac{\text{dist.}}{\text{time}} = \frac{48t}{2t + t_1}\)",
    r"\(= \frac{48t}{2t + 4t} \Rightarrow \frac{48t}{6t} \Rightarrow 8\ \text{m/s}\)"))

q(3, "Electromagnetic Waves",
  p(r"A plane EM wave is propagating along x direction. It has a wavelength of 4 mm. If electric field is in y direction with the maximum magnitude of \(60\ \text{Vm}^{-1}\), the equation for magnetic field is:"),
  opts(r"\(B_z = 60\sin\left[\frac{\pi}{2}(x - 3 \times 10^8 t)\right]\hat{k}\ \text{T}\)",
       r"\(B_z = 2 \times 10^{-7}\sin\left[\frac{\pi}{2} \times 10^3 (x - 3 \times 10^8 t)\right]\hat{k}\ \text{T}\)",
       r"\(B_x = 60\sin\left[\frac{\pi}{2}(x - 3 \times 10^8 t)\right]\hat{i}\ \text{T}\)",
       r"\(B_z = 2 \times 10^{-7}\sin\left[\frac{\pi}{2}(x - 3 \times 10^8 t)\right]\hat{k}\ \text{T}\)"),
  ["B"],
  p(r"\(E = BC \Rightarrow 60 = B \times 3 \times 10^8\)",
    r"\(\Rightarrow B = 2 \times 10^{-7}\)",
    r"Also \(C = f\lambda\)",
    r"\(\Rightarrow 3 \times 10^8 = f \times 4 \times 10^{-3}\)",
    r"\(\Rightarrow f = \frac{3}{4} \times 10^{11}\)",
    r"\(\Rightarrow \omega = 2\pi f = \frac{3}{4} \times 2\pi \times 10^{11}\)",
    r"\(\Rightarrow \omega = \frac{\pi}{2} \times 10^3 c\)",
    r"\(\Rightarrow\) Electric field \(\Rightarrow\) y direction",
    r"Propagation \(\Rightarrow\) x direction",
    r"Magnetic field \(\Rightarrow\) z-direction"))

at(2)

q(4, "Ray Optics and Optical Instruments",
  p("Given below are two statements:",
    r"<b>Statement (I):</b> When an object is placed at the centre of curvature of a concave lens, image is formed at the centre of curvature of the lens on the other side.",
    r"<b>Statement (II):</b> Concave lens always forms a virtual and erect image.",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below:"),
  opts("<b>Statement I</b> is false but <b>Statement II</b> is true.", "Both <b>Statement I</b> and <b>Statement II</b> are false.",
       "<b>Statement I</b> is true but <b>Statement II</b> is false.", "Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["A"],
  p("Option 1 will be correct if we also consider virtual objects",
    img(4, 2, (195, 622, 540, 792), "ray diagram of a concave lens with an object on the left at the centre of curvature C beyond the focus F; the refracted rays diverge and, traced backwards, give a virtual erect image between the lens and F on the same side as the object"),
    r"Image \(\rightarrow\) erect, virtual, same side of lens",
    "Statement (I) is incorrect",
    "Statement (II) is correct if we consider only real objects, if we also consider virtual objects then statement-(II) will be incorrect.",
    "For u = f/2 (virtual object)",
    r"\(v = \frac{u \cdot f}{u + f}\)",
    r"\(v = \frac{(f/2)(-f)}{(f/2) + (-f)} = -\frac{f^2}{-f}\)",
    r"\(v = f \Rightarrow\) real image"))

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A light emitting diode (LED) is fabricated using GaAs semiconducting material whose band gap is 1.42 eV. The wavelength of light emitted from the LED is:"),
  opts("650 nm", "1243 nm", "875 nm", "1400 nm"),
  ["C"],
  p(r"\(\lambda = \frac{1240}{1.42} = 875\) nm (Approx)"))

q(6, "Mechanical Properties of Fluids",
  p(r"A sphere of relative density \(\sigma\) and diameter D has concentric cavity of diameter d. The ratio of D/d, if it just floats on water in a tank is:"),
  opts(r"\(\left(\frac{\sigma}{\sigma - 1}\right)^{1/3}\)", r"\(\left(\frac{\sigma + 1}{\sigma - 1}\right)^{1/3}\)",
       r"\(\left(\frac{\sigma - 1}{\sigma}\right)^{1/3}\)", r"\(\left(\frac{\sigma - 2}{\sigma + 1}\right)^{1/3}\)"),
  ["A"],
  p(r"weight (w) \(= \frac{4}{3}\pi\left(\frac{D^3 - d^3}{8}\right)\sigma g\)",
    r"Buoyant force \((F_b) = 1 \times \frac{4}{3}\pi\left(\frac{D^3}{8}\right) \cdot g\)",
    r"For Just Float \(\Rightarrow w = F_b\)",
    r"\(\Rightarrow (D^3 - d^3)\sigma = D^3\)",
    r"\(\Rightarrow 1 - \frac{d^3}{D^3} = \frac{1}{\sigma}\)",
    r"\(\Rightarrow 1 - \frac{1}{\sigma} = \left(\frac{d}{D}\right)^3\)",
    r"\(\Rightarrow \left(\frac{\sigma}{\sigma - 1}\right)^{1/3} = \left(\frac{D}{d}\right)\)"))

at(3)

q(7, "Electrostatic Potential and Capacitance",
  p("A capacitor is made of a flat plate of area A and a second plate having a stair-like structure as shown in figure. If the area of each stair is A/3 and the height is d, the capacitance of the arrangement is:",
    img(7, 3, (510, 618, 725, 772), "a flat lower plate of area A and an upper stair-like plate of three steps, each step of area A/3 and height d, so the gaps to the lower plate are d, 2d and 3d")),
  opts(r"\(\frac{11\varepsilon_0 A}{18d}\)", r"\(\frac{13\varepsilon_0 A}{17d}\)", r"\(\frac{11\varepsilon_0 A}{20d}\)", r"\(\frac{18\varepsilon_0 A}{11d}\)"),
  ["A"],
  p("All capacitor are in parallel combination.",
    "Also effective area is common area only",
    r"\(\Rightarrow C_{eq} = C_1 + C_2 + C_3\)",
    r"\(\Rightarrow C_{eq} = \frac{A\varepsilon_0}{3d} + \frac{A\varepsilon_0}{3(2d)} + \frac{A\varepsilon_0}{3(3d)}\)",
    r"\(\Rightarrow C_{eq} = \frac{A\varepsilon_0}{3}\left(\frac{11}{6d}\right)\)",
    r"\(\Rightarrow C_{eq} = \frac{11A\varepsilon_0}{18d}\)"))

q(8, "Laws of Motion",
  p(r"A light unstretchable string passing over a smooth light pulley connects two blocks of masses \(m_1\) and \(m_2\). If the acceleration of the system is g/8, then the ratio of the masses \(m_2/m_1\) is:"),
  opts("9 : 7", "4 : 3", "5 : 3", "8 : 1"),
  ["A"],
  p(r"\(a_{sys} = \left(\frac{m_2 - m_1}{m_1 + m_2}\right)g = \frac{g}{8}\)",
    r"\(\Rightarrow \frac{m_2}{m_1} = \frac{9}{7}\)"))

at(4)

q(9, "Units and Measurement",
  p("The dimensional formula of latent heat is:"),
  opts(r"\([M^0LT^{-2}]\)", r"\([MLT^{-2}]\)", r"\([M^0L^2T^{-2}]\)", r"\([ML^2T^{-2}]\)"),
  ["C"],
  p("Latent heat is specific heat",
    r"\(\Rightarrow \frac{ML^2T^{-2}}{M} = M^0L^2T^{-2}\)"))

q(10, "Thermodynamics",
  p(r"The volume of an ideal gas (\(\gamma = 1.5\)) is changed adiabatically from 5 litres to 4 litres. The ratio of initial pressure to final pressure is:"),
  opts(r"\(\frac{4}{5}\)", r"\(\frac{16}{25}\)", r"\(\frac{8}{5\sqrt{5}}\)", r"\(\frac{2}{\sqrt{5}}\)"),
  ["C"],
  p("For Adiabatic process",
    r"\(P_iV_i^\gamma = P_fV_f^\gamma\)",
    r"\(P_i(5)^{1.5} = P_f(4)^{1.5}\)",
    r"\(\frac{P_i}{P_f} = \left(\frac{4}{5}\right)^{3/2} = \frac{4}{5}\left(\frac{4}{5}\right)^{1/2} \Rightarrow \frac{8}{5\sqrt{5}}\)"))

q(11, "Nuclei",
  p("The energy equivalent of 1 g of substance is:"),
  opts(r"\(11.2 \times 10^{24}\) MeV", r"\(5.6 \times 10^{12}\) MeV", "5.6 eV", r"\(5.6 \times 10^{26}\) MeV"),
  ["D"],
  p(r"\(E = mC^2\)",
    r"\(\Rightarrow E = (1 \times 10^{-3}) \times (3 \times 10^8)^2\) J",
    r"\(E = \frac{9 \times 10^{13}}{1.6 \times 10^{-19}}\) e.V.",
    r"\(E = 5.6 \times 10^{26}\) MeV"))

q(12, "Gravitation",
  p(r"An astronaut takes a ball of mass m from earth to space. He throws the ball into a circular orbit about earth at an altitude of 318.5 km. From earth's surface to the orbit, the change in total mechanical energy of the ball is \(x\frac{GM_em}{21R_e}\). The value of x is (take \(R_e = 6370\) km):"),
  opts("11", "9", "12", "10"),
  ["A"],
  p(r"\(h = 318.5 \approx \left(\frac{R_e}{20}\right)\)",
    r"\(T.E_i = \frac{-GM_em}{R_e}\)",
    r"\(T.E_f = \frac{-GM_em}{2(R_e + h)} = \frac{-GM_em}{2\left(R_e + \frac{R_e}{20}\right)}\)",
    r"\(\Rightarrow T.E_f = \frac{-10GM_em}{21R_e}\)",
    "Change in total mechanical energy",
    r"\(= TE_f - TE_i\)",
    r"\(= \frac{GM_em}{R_e}\left[1 - \frac{10}{21}\right] = \frac{11GM_em}{21R_e}\)"))

at(5)

q(13, "Electromagnetic Waves",
  p("Given below are two statements:",
    r"<b>Statement (I) :</b> When currents vary with time, Newton's third law is valid only if momentum carried by the electromagnetic field is taken into account.",
    r"<b>Statement (II) :</b> Ampere's circuital law does not depend on Biot-Savart's law.",
    "In the light of the above statements, choose the <b>correct</b> answer from the options given below:"),
  opts("Both <b>Statement I</b> and <b>Statement II</b> are false.", "<b>Statement I</b> is true but <b>Statement II</b> is false.",
       "<b>Statement I</b> is false but <b>Statement II</b> is true.", "Both <b>Statement I</b> and <b>Statement II</b> are true."),
  ["B"],
  p("Conceptual"))

q(14, "Work, Energy and Power",
  p(r"A particle of mass m moves on a straight line with its velocity increasing with distance according to the equation \(v = \alpha\sqrt{x}\), where \(\alpha\) is a constant. The total work done by all the forces applied on the particle during its displacement from x = 0 to x = d, will be:"),
  opts(r"\(\frac{m}{2\alpha^2 d}\)", r"\(\frac{md}{2\alpha^2}\)", r"\(\frac{m\alpha^2 d}{2}\)", r"\(2m\alpha^2 d\)"),
  ["C"],
  p(r"\(v = \alpha\sqrt{x}\)",
    r"at \(x = 0;\ v = 0\)",
    r"&amp; at \(x = d;\ v = \alpha\sqrt{d}\)",
    r"\(W.D = K_f - K_i\)",
    r"\(W.D = \frac{1}{2}m(\alpha\sqrt{d})^2 - \frac{1}{2}m(0)^2\)",
    r"\(\Rightarrow W.D = \frac{m\alpha^2 d}{2}\)"))

q(15, "Current Electricity",
  p(r"A galvanometer has a coil of resistance 200 \(\Omega\) with a full scale deflection at 20 \(\mu\)A. The value of resistance to be added to use it as an ammeter of range (0 – 20) mA is:"),
  opts(r"\(0.40\ \Omega\)", r"\(0.20\ \Omega\)", r"\(0.50\ \Omega\)", r"\(0.10\ \Omega\)"),
  ["B"],
  p(r"\(i_g = 20\ \mu\text{A}\)",
    r"\(i = i_g\left(\frac{G}{S} + 1\right)\)",
    r"\(\Rightarrow 20 \times 10^{-3} = 20 \times 10^{-6}\left(\frac{200}{S} + 1\right)\)",
    r"\(\Rightarrow \frac{200}{S} = 999\)",
    r"\(\Rightarrow S \approx 0.2\ \Omega\)"))

q(16, "System of Particles and Rotational Motion",
  p(r"A heavy iron bar, of weight W is having its one end on the ground and the other on the shoulder of a person. The bar makes an angle \(\theta\) with the horizontal. The weight experienced by the person is:"),
  opts("W/2", "W", r"\(W\cos\theta\)", r"\(W\sin\theta\)"),
  ["A"],
  p(img(16, 6, (195, 130, 410, 268), "a uniform bar inclined at angle θ to the ground, its lower end on the ground with normal reaction N_g upward and its upper end on a person's shoulder with reaction R upward; the weight W acts downward at the middle of the bar"),
    "R = net reaction force by shoulder",
    "Balancing torque about pt of contact on ground :",
    r"\(W\left(\frac{L}{2}\cos\theta\right) = R(L\cos\theta)\)",
    r"\(\Rightarrow R = \frac{W}{2}\)"))

at(6)

q(17, "Experimental Skills",
  p(r"One main scale division of a vernier caliper is equal to m units. If nth division of main scale coincides with \((n + 1)^{th}\) division of vernier scale, the least count of the vernier caliper is:"),
  opts(r"\(\frac{n}{(n + 1)}\)", r"\(\frac{m}{(n + 1)}\)", r"\(\frac{1}{(n + 1)}\)", r"\(\frac{m}{n(n + 1)}\)"),
  ["B"],
  p(r"\(n\text{MSD} = (n + 1)\text{VSD}\)",
    r"\(\Rightarrow 1\ \text{VSD} = \frac{n}{n + 1}\text{MSD}\)",
    r"\(L.C = 1\ \text{MSD} - 1\ \text{VSD}\)",
    r"\(L.C = m - m\left(\frac{n}{n + 1}\right)\)",
    r"\(L.C = m\left(\frac{n + 1 - n}{n + 1}\right)\)",
    r"\(\Rightarrow L.C = \left(\frac{m}{n + 1}\right)\)"))

q(18, "Alternating Current",
  p("A bulb and a capacitor are connected in series across an ac supply. A dielectric is then placed between the plates of the capacitor. The glow of the bulb:"),
  opts("increases", "remains same", "becomes zero", "decreases"),
  ["A"],
  p(img(18, 6, (190, 1065, 400, 1205), "series circuit of a capacitor C with a dielectric slab, the bulb drawn as a coil symbol labelled R, and an ac source"),
    r"\(Z = \sqrt{R^2 + X_C^2}\) &amp; \(X_C = \frac{1}{\omega C}\)",
    "due to dielectric",
    r"\(C\uparrow \Rightarrow X_C\downarrow \Rightarrow Z\downarrow\)",
    "So, current increases &amp; thus bulb will glow more brighter."))

at(7)

q(19, "Current Electricity",
  p("The equivalent resistance between A and B is:",
    img(19, 7, (440, 130, 740, 380), "a resistor network between terminals A and B: 6 ohm and 10 ohm in the top branch, 8 ohm and 4 ohm on the left, 5 ohm and 7 ohm on the right, and 11 ohm and 8 ohm in the bottom branch; a vertical wire and a horizontal wire cross at the centre with a small arc where the horizontal wire passes over the vertical one (no connection)")),
  opts(r"\(18\ \Omega\)", r"\(25\ \Omega\)", r"\(27\ \Omega\)", r"\(19\ \Omega\)"),
  ["D"],
  p(img(19, 7, (190, 460, 470, 915), "the same network redrawn with the two junction points marked C and D and then reduced: 6 ohm from A to C, three 15 ohm resistors in parallel between C and D, and 8 ohm from D to B; this reduces to 6 ohm, 5 ohm and 8 ohm in series"),
    r"\(R_{eq} = 6\ \Omega + 5\ \Omega + 8\ \Omega = 19\ \Omega\)"))

q(20, "Thermodynamics",
  p(r"A sample of 1 mole gas at temperature T is adiabatically expanded to double its volume. If adiabatic constant for the gas is \(\gamma = 3/2\), then the work done by the gas in the process is :"),
  opts(r"\(RT[2 - \sqrt{2}\ ]\)", r"\(\frac{R}{T}[2 - \sqrt{2}]\)", r"\(RT[2 + \sqrt{2}\ ]\)", r"\(\frac{T}{R}[2 + \sqrt{2}]\)"),
  ["A"],
  p(r"\(TV^{\gamma - 1} = \text{constant}\)",
    r"\(\Rightarrow T(V)^{\frac{3}{2} - 1} = T_f(2V)^{\frac{3}{2} - 1}\)",
    r"\(\Rightarrow TV^{1/2} = T_f(2)^{1/2}(V)^{1/2}\)",
    r"\(\Rightarrow T_f = \left(\frac{T}{\sqrt{2}}\right)\)",
    r"Now, W.D. \(= \frac{nR\Delta T}{1 - \gamma} = \frac{1.R\left[\frac{T}{\sqrt{2}} - T\right]}{1 - \frac{3}{2}}\)",
    r"\(\Rightarrow W.D. = 2RT\left[1 - \frac{1}{\sqrt{2}}\right]\)",
    r"\(\Rightarrow W.D = RT[2 - \sqrt{2}\ ]\)"))

at(8)

q(21, "Motion in a Plane",
  p(r"If \(\vec{a}\) and \(\vec{b}\) makes an angle \(\cos^{-1}\left(\frac{5}{9}\right)\) with each other, then \(|\vec{a} + \vec{b}| = \sqrt{2}\,|\vec{a} - \vec{b}|\) for \(|\vec{a}| = n|\vec{b}|\). The integer value of n is ......"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\cos\theta = \frac{5}{9}\)",
    r"\(\frac{\vec{a}\cdot\vec{b}}{ab} = \frac{5}{9}\) \(\ldots\)(1)",
    r"\(|\vec{a} + \vec{b}| = \sqrt{2}\,|\vec{a} - \vec{b}|\)",
    r"\(a^2 + b^2 + 2\vec{a}\cdot\vec{b} = 2a^2 + 2b^2 - 4\vec{a}\cdot\vec{b}\)",
    r"\(6\vec{a}\cdot\vec{b} = a^2 + b^2\)",
    r"\(6 \times \frac{5}{9}ab = a^2 + b^2\)",
    r"\(\frac{10}{3}ab = a^2 + b^2\) &amp; \(a = nb\)",
    r"\(\frac{10}{3}nb^2 = n^2b^2 + b^2\)",
    r"\(3n^2 - 10n + 3 = 0\)",
    r"\(n = \frac{1}{3}\) and \(n = 3\)",
    r"integer value \(n = 3\)"))

q(22, "Electrostatic Potential and Capacitance",
  p(r"At the centre of a half ring of radius R = 10 cm and linear charge density \(4\ \text{nC m}^{-1}\), the potential is \(x\pi\) V. The value of x is ________."),
  [],
  {"value": 36, "tolerance": 0},
  p("Potential at centre of half ring",
    r"\(V = \frac{KQ}{R}\)",
    r"\(V = \frac{K\lambda\pi R}{R}\)",
    r"\(V = K\lambda\pi \Rightarrow V = 9 \times 10^9 \times 4 \times 10^{-9}\pi\)",
    r"\(V = 36\pi\)"),
  )

q(23, "Nuclei",
  p(r"A star has 100% helium composition. It starts to convert three \(^4\)He into one \(^{12}\)C via triple alpha process as \(^4\)He + \(^4\)He + \(^4\)He \(\rightarrow\) \(^{12}\)C + Q. The mass of the star is \(2.0 \times 10^{32}\) kg and it generates energy at the rate of \(5.808 \times 10^{30}\) W. The rate of converting these \(^4\)He to \(^{12}\)C is \(n \times 10^{42}\ \text{s}^{-1}\), where n is _______.",
    r"[Take, mass of \(^4\)He = 4.0026 u, mass of \(^{12}\)C = 12 u]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(^4\)He + \(^4\)He + \(^4\)He \(\rightarrow\) \(^{12}\)C + Q",
    r"power generated \(= \frac{N}{t}Q\)",
    r"where, \(N \rightarrow\) No. of reaction/sec.",
    r"\(Q = (3m_{He} - m_C)C^2\)",
    r"\(Q = (3 \times 4.0026 - 12)(3 \times 10^8)^2\)",
    r"\(Q = 7.266\) MeV",
    r"\(\frac{N}{t} = \frac{\text{power}}{Q} = \frac{5.808 \times 10^{30}}{7.266 \times 10^6 \times 1.6 \times 10^{-19}}\)",
    r"\(\frac{N}{t} = 5 \times 10^{42}\)",
    r"Each conversion (three \(^4\)He into one \(^{12}\)C) is one reaction, so the rate of conversion is \(5 \times 10^{42}\ \text{s}^{-1}\)",
    "Hence, n = 5"),
  key="Verified on review (NTA's answer as quoted by Career Point: 5; Career Point: 15)",
  note="Q = 0.0078 u × 931.5 = 7.266 MeV per reaction, so the reaction rate is 5.808×10^30 / (7.266×10^6 × 1.6×10^-19) ≈ 5×10^42 s^-1. The question defines one conversion as three 4He to one 12C, so n = 5; Career Point's 15 counts 4He nuclei instead. The last lines of the working are corrected.")

at(9)

q(24, "Wave Optics",
  p(r"In a Young's double slit experiment, the intensity at a point is \(\left(\frac{1}{4}\right)^{th}\) of the maximum intensity, the minimum distance of the point from the central maximum is .......... \(\mu\)m. (Given : \(\lambda = 600\) nm, d = 1.0 mm, D = 1.0 m)"),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(I = I_0\cos^2\left(\frac{\Delta\phi}{2}\right)\)",
    r"\(\frac{I_0}{4} = I_0\cos^2\left(\frac{\Delta\phi}{2}\right)\)",
    r"\(\Delta\phi = \frac{2\pi}{3}\)",
    r"\(\frac{2\pi}{\lambda}\left(\frac{yd}{D}\right) = \frac{2\pi}{3}\)",
    r"\(y = \frac{\lambda D}{3d} = \frac{600 \times 10^{-9} \times 1}{3 \times 10^{-3}} = 2 \times 10^{-4}\) m"))

q(25, "System of Particles and Rotational Motion",
  p(r"A string is wrapped around the rim of a wheel of moment of inertia \(0.40\ \text{kgm}^2\) and radius 10 cm. The wheel is free to rotate about its axis. Initially the wheel is at rest. The string is now pulled by a force of 40 N. The angular velocity of the wheel after 10s is x rad/s, where x is _______."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\tau = FR = I\alpha \Rightarrow 40 \times 0.1 = 0.4\alpha\)",
    r"\(\alpha = 10\ \text{rad/s}^2\)",
    r"\(\omega_f = 10 \times 10 = 100\ \text{rad/s}\)"))

q(26, "Moving Charges and Magnetism",
  p(r"A square loop of edge length 2 m carrying current of 2 A is placed with its edges parallel to the x-y axis. A magnetic field is passing through the x-y plane and expressed as \(\vec{B} = B_0(1 + 4x)\hat{k}\), where \(B_0 = 5\) T. The net magnetic force experienced by the loop is _______ N."),
  [],
  {"value": 160, "tolerance": 0},
  p(img(26, 9, (190, 1250, 490, 1395), "a square loop of side l = 2 m carrying current i = 2 A, with its left edge at x = 0 and right edge at x = 2; the magnetic field points out of the page; force F1 acts to the right on the left edge and force F2 acts to the left on the right edge; x and y axes are shown"),
    r"\(B(x = 0) = B_0,\ B(x = 2) = 9B_0\)",
    r"Also, \(F = i\ell B\)",
    r"\(\Rightarrow F_1 = i\ell B_0\) &amp; \(F_2 = 9i\ell B_0\)",
    r"\(F = F_2 - F_1 = 8i\ell B_0 = 8 \times 2 \times 2 \times 5\)",
    r"\(F = 160\) N"))

at(10)

q(27, "Mechanical Properties of Solids",
  p(r"Two persons pull a wire towards themselves. Each person exerts a force of 200 N on the wire. Young's modulus of the material of wire is \(1 \times 10^{11}\ \text{N m}^{-2}\). Original length of the wire is 2 m and the area of cross section is \(2\ \text{cm}^2\). The wire will extend in length by ______ \(\mu\)m."),
  [],
  {"value": 20, "tolerance": 0},
  p(img(27, 10, (190, 375, 580, 415), "a wire pulled by a force of 200 N at each end, in opposite directions"),
    r"\(\frac{F}{A} = Y\frac{\Delta\ell}{\ell} \Rightarrow \Delta\ell = \frac{F\ell}{AY}\)",
    r"\(\Delta\ell = \frac{200 \times 2}{2 \times 10^{-4} \times 10^{11}} = 2 \times 10^{-5} = 20\ \mu\text{m}\)"))

q(28, "Alternating Current",
  p(r"When a coil is connected across a 20 V dc supply, it draws a current of 5 A. When it is connected across 20 V, 50 Hz ac supply, it draws a current of 4 A. The self inductance of the coil is ______ mH.",
    r"(Take \(\pi = 3\))"),
  [],
  {"value": 10, "tolerance": 0},
  p("<b>Case-I :</b>",
    img(28, 10, (185, 695, 370, 838), "a coil of inductance L and resistance R connected across a 20 V dc battery, with current 5 A"),
    r"\(i = \frac{20}{R} \Rightarrow R = 4\ \Omega\)",
    "<b>Case-II :</b>",
    img(28, 10, (185, 915, 365, 1060), "the same coil connected across a 20 V, 50 Hz ac source, with current 5 A marked"),
    r"\(i = \frac{20}{Z}\)",
    r"\(4 = \frac{20}{\sqrt{R^2 + X_L^2}} \Rightarrow \sqrt{R^2 + X_L^2} = 5\)",
    r"\(R^2 + X_L^2 = 25\)",
    r"\(\Rightarrow X_L = 3\ \Omega\)",
    r"\(L = \frac{3}{2\pi f} = \frac{1}{2 \times 50} = \frac{1000}{100}\) mH",
    "L = 10 mH"))

at(11)

q(29, "Oscillations",
  p(r"The position, velocity and acceleration of a particle executing simple harmonic motion are found to have magnitudes of 4 m, \(2\ \text{ms}^{-1}\) and \(16\ \text{ms}^{-2}\) at a certain instant. The amplitude of the motion is \(\sqrt{x}\) m where x is ________."),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(x = 4\text{m},\ V = 2\ \text{m/s},\ a = 16\ \text{m/s}^2\)",
    r"\(|a| = \omega^2 x\)",
    r"\(\Rightarrow 16 = \omega^2(4)\)",
    r"\(\omega = 2\ \text{rad/s}\)",
    r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(A = \sqrt{\frac{v^2}{\omega^2} + x^2}\)",
    r"\(\Rightarrow A = \sqrt{\frac{4}{4} + 16}\)",
    r"\(A = \sqrt{17}\) m"))

q(30, "Current Electricity",
  p(r"The current flowing through the 1 \(\Omega\) resistor is n/10 A. The value of n is ...........",
    img(30, 11, (480, 600, 745, 805), "a circuit with nodes A, B, C, D and E: a 10 V battery and 4 ohm resistors from A towards B and D, 2 ohm resistors from B to C and from C to D, a 1 ohm resistor from A to C carrying current I1, and a 5 V battery between B and D on the right at E")),
  [],
  {"value": 25, "tolerance": 0},
  p(img(30, 11, (190, 838, 480, 1050), "the same circuit with node potentials marked: 5 V at the top, 0 V at the bottom, x V at the left node A, y V at the centre node C, and the 10 V cell and 1 ohm resistor carrying I1 between them, with the 4 ohm, 2 ohm resistors and the 5 V cell"),
    r"\(\frac{y - 5}{2} + \frac{y - 0}{2} + \frac{y - x + 10}{1} = 0\)",
    r"\(y - 5 + y + 2y - 2x + 20 = 0\)",
    r"\(4y - 2x + 15 = 0\) \(\ldots\)(i)",
    r"\(\frac{x - 5}{4} + \frac{x - 0}{4} + \frac{x - 10 - y}{1} = 0\)",
    r"\(x - 5 + x + 4x - 40 - 4y = 0\)",
    r"\(6x - 4y - 45 = 0\) \(\ldots\)(i)",
    r"\(-2x + 4y + 15 = 0\) \(\ldots\)(ii)",
    r"\(4x - 30 = 0\)",
    r"\(x = \frac{15}{2}\) &amp; \(4y - 15 + 15 = 0\)",
    r"\(y = 0\)",
    r"\(i = \frac{y - x + 10}{1}\)",
    r"\(i = \frac{0 - 7.5 + 10}{1}\)",
    r"\(i = 2.5\text{A} = \frac{n}{10}\) A",
    r"\(n = 25\)"))

paper.save()
