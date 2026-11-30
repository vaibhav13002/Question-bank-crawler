"""2013 (offline) Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-offline-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Electrostatic Potential and Capacitance",
  p(r"A charge Q is uniformly distributed over a long rod AB of length L as shown in the figure. The electric potential at the point O lying at a distance L from the end A is -",
    img(1, 1, (440, 225, 780, 285), "a point O on the left and a rod AB on the right, with the distance from O to the end A equal to L and the length of the rod AB equal to L")),
  opts(r"\(\frac{Q}{4\pi\epsilon_0 L \ln 2}\)", r"\(\frac{Q \ln 2}{4\pi\epsilon_0 L}\)",
       r"\(\frac{Q}{8\pi\epsilon_0 L}\)", r"\(\frac{3Q}{4\pi\epsilon_0 L}\)"),
  ["B"],
  p(img(1, 1, (440, 485, 780, 590), "the rod with a small element of charge dq and length dx at a distance x from the point O"),
    r"\(\int_0^V dV = \int_L^{2L} \frac{k\,dq}{x}\)  \(\left[\lambda = \frac{Q}{L}\right]\)",
    r"\(V = \int \frac{k\lambda\,dx}{x}\)",
    r"\(V = \frac{kQ}{L}\ln\left(\frac{2L}{L}\right)\)",
    r"\(V = \frac{kQ}{L}\ln(2)\)"))

q(2, "Waves",
  p(r"A sonometer wire of length 1.5 m is made of steel. The tension in it produces an elastic strain of 1%. What is the fundamental frequency of steel if density and elasticity of steel are \(7.7 \times 10^3\ \text{kg/m}^3\) and \(2.2 \times 10^{11}\ \text{N/m}^2\) respectively ?"),
  opts("200.5 Hz", "770 Hz", "188.5 Hz", "178.2 Hz"),
  ["D"],
  p(r"\(n_1 = \frac{1}{2L}\sqrt{\frac{T}{A \times \rho}}\)  \(\left[\because Y = \frac{T/A}{\Delta L/L} \Rightarrow \frac{T}{A} = Y \times \frac{\Delta L}{L}\right]\)",
    r"\(= \frac{1}{2L}\sqrt{\frac{2.2 \times 10^{11} \times 0.01}{7.7 \times 10^3}} = \frac{1}{2L}\sqrt{\frac{10^8}{10^2} \times \frac{2}{7}}\)",
    r"\(= \frac{10^4}{10 \times 2 \times 1.5} \times \sqrt{\frac{2}{7}}\)",
    r"\(= \frac{10^4}{3 \times 10} \times \sqrt{\frac{2}{7}} = 178.2\ \text{Hz}\)"))

at(2)

q(3, "Motion in a Plane",
  p(r"A projectile is given an initial velocity of \((\hat{i} + 2\hat{j})\) m/s, where \(\hat{i}\) is along the ground and \(\hat{j}\) is along the vertical. If \(g = 10\ \text{m/s}^2\), the equation of its trajectory is -"),
  opts(r"\(4y = 2x - 5x^2\)", r"\(4y = 2x - 25x^2\)", r"\(y = x - 5x^2\)", r"\(y = 2x - 5x^2\)"),
  ["D"],
  p("Velocity at time t",
    r"\(v = \hat{i} + (2 - 10t)\hat{j}\)",
    r"So, \(v_x = \frac{dx}{dt} = 1\)",
    r"\(x = t\)  ....(1)",
    r"and \(v_y = \frac{dy}{dt} = 2 - 10t\)",
    r"\(y = 2t - 5t^2\)  ...(2)",
    "so by equation (1) and (2)",
    r"\(y = 2x - 5x^2\)"))

q(4, "Mechanical Properties of Fluids",
  p(r"A uniform cylinder of length L and mass M having cross-sectional area A is suspended, with its length vertical, from a fixed point by a massless spring, such that it is half submerged in a liquid of density \(\sigma\) at equilibrium position. The extension \(x_0\) of the spring when it is in equilibrium is -",
    "(Here k is spring constant)"),
  opts(r"\(\frac{Mg}{k}\left(1 - \frac{LA\sigma}{2M}\right)\)", r"\(\frac{Mg}{k}\left(1 + \frac{LA\sigma}{M}\right)\)",
       r"\(\frac{Mg}{k}\)", r"\(\frac{Mg}{k}\left(1 - \frac{LA\sigma}{M}\right)\)"),
  ["A"],
  p(img(4, 2, (490, 1005, 740, 1285), "a cylinder hanging from a fixed support by a spring and half submerged in a liquid; the spring force kx0 and the buoyant force B act upwards and the weight mg acts downwards"),
    "At equilibrium",
    r"\(kx_0 + B = Mg\)",
    r"\(kx_0 = Mg - \left(\frac{L}{2}A\right)\sigma g\)",
    r"\(x_0 = \frac{Mg}{k}\left[1 - \frac{LA\sigma}{2M}\right]\)"))

at(3)

q(5, "Ray Optics and Optical Instruments",
  p(r"The graph between angle of deviation (\(\delta\)) and angle of incidence (i) for a triangular prism is represented by -"),
  opts(img(5, 3, (180, 310, 400, 470), "graph of delta against i: a smooth U-shaped curve with a minimum"),
       img(5, 3, (610, 310, 830, 470), "graph of delta against i: a V-shaped graph made of two straight lines with a sharp minimum"),
       img(5, 3, (180, 475, 400, 635), "graph of delta against i: a horizontal straight line"),
       img(5, 3, (610, 475, 830, 635), "graph of delta against i: an inverted U-shaped curve with a maximum")),
  ["A"],
  p("By theory and experiment.",
    img(5, 3, (180, 730, 360, 890), "graph of delta against i: a smooth U-shaped curve with a minimum")))

q(6, "Ray Optics and Optical Instruments",
  p(r"Diameter of a plano-convex lens is 6 cm and thickness at the centre is 3 mm. If speed of light in material of lens is \(2 \times 10^8\) m/s, the focal length of the lens is -"),
  opts("30 cm", "10 cm", "15 cm", "20 cm"),
  ["A"],
  p(img(6, 3, (500, 1110, 730, 1330), "a circle of radius R with a cap cut off by a chord; the cap has thickness 3 mm, half the chord is 30 mm, and the distance from the centre of the circle to the chord is R - 3"),
    r"\(\therefore \mu = 3/2\)",
    r"\((R - 3)^2 + (30)^2 = R^2\)",
    r"\(R^2 + 9 - 6R + 900 = R^2\)",
    r"\(6R = 909\)",
    r"\(R = 151.5\ \text{mm}\)",
    r"\(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{151.5} - \frac{1}{\infty}\right)\)",
    r"\(\frac{1}{f} = \frac{1}{303}\)",
    r"\(f = 303\ \text{mm}\)",
    r"\(f = 30.3\ \text{cm}\)"))

at(4)

q(7, "Current Electricity",
  p(r"The supply voltage to a room is 120 V. The resistance of the lead wires is \(6\,\Omega\). A 60 W bulb is already switched on. What is the decrease of voltage across the bulb, when a 240 W heater is switched on in parallel to the bulb ?"),
  opts("13.3 V", "10.04 V", "zero V", "2.9 V"),
  ["B"],
  p(img(7, 4, (180, 685, 400, 925), "a circuit with a 120 V battery, a 6 ohm resistor and a bulb marked 60 W, 120 V in series"),
    r"\(R_{bulb} = \frac{120 \times 120}{60} = 240\ \Omega\)",
    r"\(V_{bulb} = \left(\frac{120}{6 + 240}\right) \times 240 = 117.0\ \text{V}\)",
    img(7, 4, (180, 1065, 400, 1360), "the circuit with a heater marked 120 V, 240 W connected in parallel with the bulb, and the 6 ohm resistor and the 120 V battery in series"),
    r"\(R_{heater} = \frac{(120)^2}{240} = 60\ \Omega\)",
    r"\(V_{heater} = \left(\frac{120}{6 + 48}\right) 48 = 106.7\)",
    r"\(\Delta V = 117 - 106.7 \approx 10\ \text{V}\)"))

at(5)

q(8, "Wave Optics",
  p(r"A beam of unpolarised light of intensity \(I_0\) is passed through a polaroid A and then through another polaroid B which is oriented so that its principal plane makes an angle of \(45^\circ\) relative to that of A. The intensity of the emergent light is -"),
  opts(r"\(\frac{I_0}{4}\)", r"\(\frac{I_0}{8}\)", r"\(I_0\)", r"\(\frac{I_0}{2}\)"),
  ["A"],
  p(r"Intensity of light emerge out from A \(= \frac{I_0}{2}\)",
    "Again from Malus' law",
    "Intensity of light emerge out from B",
    r"\(= \frac{I_0}{2}\cos^2 45^\circ\)",
    r"\(= \frac{I_0}{4}\)"))

q(9, "Oscillations",
  p(r"The amplitude of a damped oscillator decreases to 0.9 times its original magnitude in 5s. In another 10s it will decrease to \(\alpha\) times its original magnitude, where \(\alpha\) equals -"),
  opts("0.729", "0.6", "0.7", "0.81"),
  ["A"],
  p(r"\(A = A_0 e^{-\lambda t}\)",
    "For first 5s",
    r"\(0.9A_0 = A_0 e^{-5\lambda}\)  ...(1)",
    "In another 10s",
    r"\(\alpha A_0 = A_0 e^{-15\lambda}\)  ...(2)",
    r"\(= A_0 (e^{-5\lambda})^3\)",
    r"\(= (0.9)^3 A_0\)",
    r"So, \(\alpha = 0.729\)"))

at(6)

q(10, "Wave Optics",
  p(r"Two coherent point sources \(S_1\) and \(S_2\) are separated by a small distance 'd' as shown. The fringes obtained on the screen will be -",
    img(10, 6, (480, 170, 760, 370), "two coherent point sources S1 and S2 on a horizontal line separated by a distance d, and a vertical screen at a distance D from them")),
  opts("semi-circles", "concentric circles", "points", "straight lines"),
  ["B"],
  None)

q(11, "Electromagnetic Induction",
  p(r"A metallic rod of length '\(\ell\)' is tied to a string of length \(2\ell\) and made to rotate with angular speed \(\omega\) on a horizontal table with one end of the string fixed. If there is a vertical magnetic field 'B' in the region, the e.m.f. induced across the ends of the rod is -",
    img(11, 6, (520, 635, 700, 815), "a horizontal table with a rod attached to a fixed point by a string and rotating in the plane of the table")),
  opts(r"\(\frac{4B\omega\ell^2}{2}\)", r"\(\frac{5B\omega\ell^2}{2}\)", r"\(\frac{2B\omega\ell^2}{2}\)", r"\(\frac{3B\omega\ell^2}{2}\)"),
  ["B"],
  p(img(11, 6, (450, 1015, 780, 1125), "the string of length 2l from the fixed point and the rod beyond it, with an element dx at a distance x from the fixed point, rotating with angular velocity omega in a magnetic field B directed into the page"),
    "emf across length dx",
    r"\(dE = vB\,dx\)",
    r"\(= (x\omega)B\,dx\)",
    r"\(E = B\omega \int_{x=2\ell}^{x=3\ell} x\,dx\)",
    r"\(E = B\omega\left[\frac{x^2}{2}\right]_{2\ell}^{3\ell}\)",
    r"\(= \frac{B\omega}{2}\left[(3\ell)^2 - (2\ell)^2\right]\)",
    r"\(= \frac{5}{2}B\omega\ell^2\)"))

at(7)

q(12, "Thermal Properties of Matter",
  p(r"If a piece of metal is heated to temperature \(\theta\) and then allowed to cool in a room which is at temperature \(\theta_0\), the graph between the temperature T of the metal and time t will be closest to -"),
  opts(img(12, 7, (180, 420, 400, 575), "graph of T against t: a decreasing curve that falls from a high value and levels off asymptotically at the dashed line T = theta0"),
       img(12, 7, (610, 420, 830, 575), "graph of T against t: a curve starting horizontal at a high value and bending sharply down to meet the dashed line T = theta0, then continuing horizontally"),
       img(12, 7, (180, 580, 400, 735), "graph of T against t: a straight line falling from a high value down to T = 0 on the t axis"),
       img(12, 7, (610, 580, 830, 735), "graph of T against t: a straight line falling to the dashed line T = theta0, then horizontal")),
  ["A"],
  p("By Newton's law of cooling",
    r"\(\frac{dT}{dt} = -K(T - T_0)\)",
    r"\(\int_{T_{initial}}^{T} \frac{dT}{T - T_0} = -\int_0^t k\,dt\)",
    r"\(T = T_0 + (T_i - T_0)e^{-kt}\)"))

q(13, "Moving Charges and Magnetism",
  p("This question has Statement-I and Statement-II. Of the four choices given after the statements, choose the one that best describes the two statements.",
    "<b>Statement-I :</b> Higher the range, greater is the resistance of ammeter.",
    "<b>Statement-II :</b> To increase the range of ammeter, additional shunt needs to be used across it."),
  opts("If statement-I is true but statement-II is false.", "If statement-I is false but statement-II is true.",
       "If both statement-I and statement-II are true, and statement-II is the <b>correct</b> explanation of statement-I.",
       "If both statement-I and statement-II are true but statement-II is <b>not</b> the correct explanation of statement-I"),
  ["B"],
  p("<b>Statement-I</b> \\(\\rightarrow\\) false",
    "<b>Statement-II</b> \\(\\rightarrow\\) True"))

at(8)

q(14, "Electric Charges and Fields",
  p(r"Two charges, each equal to q, are kept at \(x = -a\) and \(x = a\) on the x-axis. A particle of mass m and charge \(q_0 = \frac{q}{2}\) is placed at the origin. If charge \(q_0\) is given a small displacement (\(y \ll a\)) along the y-axis, the net force acting on the particle is proportional to -"),
  opts(r"\(\frac{1}{y}\)", r"\(-\frac{1}{y}\)", r"\(y\)", r"\(-y\)"),
  ["C"],
  p(img(14, 8, (450, 455, 780, 635), "charges q at x = -a and x = a on the x axis and the charge q/2 displaced a distance y along the y axis; each charge exerts a force F at an angle theta to the y axis, along a line of length sqrt(a^2 + y^2)"),
    r"\(F_{net} = 2F\cos\theta\)",
    r"\(= \frac{2kq\frac{q}{2}}{(a^2 + y^2)}\frac{y}{\sqrt{a^2 + y^2}}\)",
    r"\(= \frac{kq^2 y}{(a^2 + y^2)^{3/2}}\)",
    r"if \(y \ll a\), \((a^2 + y^2)^{3/2} \approx a^3\)",
    r"\(F_{net} = \frac{kq^2 y}{a^3}\)",
    r"\(\therefore F_{net} \propto y\)"))

q(15, "Work, Energy and Power",
  p("This question has Statement-I and Statement-II. Of the four choices given after the statements, choose the one that best describes the two statements.",
    r"<b>Statement-I :</b> A point particle of mass m moving with speed v collides with stationary point particle of mass M. If the maximum energy loss possible is given as \(f\left(\frac{1}{2}mv^2\right)\) then \(f = \left(\frac{m}{M + m}\right)\).",
    "<b>Statement-II :</b> Maximum energy loss occurs when the particles get stuck together as a result of the collision."),
  opts("If statement-I is true but statement-II is false.", "If statement-I is false but statement-II is true.",
       "If both statement-I and statement-II are true, and statement-II is the <b>correct</b> explanation of statement-I.",
       "If both statement-I and statement-II are true but statement-II is <b>not</b> the correct explanation of statement-I"),
  ["B"],
  p("Inelastic collision",
    "Loss in KE",
    r"\(\Delta E = \frac{1}{2}\left\{\frac{mM}{m + M}\right\}(v - 0)^2(1 - e^2)\)",
    r"\(= \frac{1}{2}mv^2\left\{\frac{M}{m + M}\right\}(1 - e^2)\)",
    r"So, it will be maximum when \(e = 0\)",
    "for perfectly inelastic",
    "so 1st is wrong and 2 is correct."))

at(9)

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The I-V characteristic of an LED is -"),
  opts(img(16, 9, (180, 470, 400, 625), "graph of I against V: a curve that rises, dips slightly and then rises again"),
       img(16, 9, (610, 470, 830, 625), "graph with V vertical and I horizontal showing four curves labelled R, Y, G and B, each rising to the right"),
       img(16, 9, (180, 620, 430, 850), "graph of I against V: four curves labelled Red (R), Yellow (Y), Green (G) and Blue (B), all starting at the origin and rising increasingly steeply, with the red curve rising earliest and the blue curve latest"),
       img(16, 9, (610, 670, 830, 850), "graph of I against V: four curves labelled R, Y, G and B starting at different heights on the I axis and all falling to meet at one point on the V axis")),
  ["C"],
  p("By theory"))

q(17, "Mechanical Properties of Fluids",
  p(r"Assume that a drop of liquid evaporates by decrease in its surface energy, so that its temperature remains unchanged. What should be the minimum radius of the drop for this to be possible ? The surface tension is T, density of liquid is \(\rho\) and L is its latent heat of vaporization -"),
  opts(r"\(\frac{T}{\rho L}\)", r"\(\frac{2T}{\rho L}\)", r"\(\frac{\rho L}{T}\)", r"\(\sqrt{\frac{T}{\rho L}}\)"),
  ["B"],
  p(r"Surface energy \(= T \times \Delta A\)",
    r"\(\Delta A = 4\pi r^2 - 4\pi(r - dr)^2 = 8\pi r\,dr\)",
    r"\(m = (4\pi r^2 dr)\rho\)",
    "according to question",
    r"\(T \times \Delta A = mL\)",
    r"\(T \times 8\pi r\,dr = (4\pi r^2 dr\,L)\rho\)",
    r"\(r = \frac{2T}{\rho L}\)"))

at(10)

q(18, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors \(C_1\) and \(C_2\) are charged to 120 V and 200 V respectively. It is found that by connecting them together the potential on each one can be made zero -"),
  opts(r"\(3C_1 + 5C_2 = 0\)", r"\(9C_1 = 4C_2\)", r"\(5C_1 = 3C_2\)", r"\(3C_1 = 5C_2\)"),
  ["D"],
  p(r"\(C_1\) charged to 120 V, \(C_2\) charged to 200 V",
    "Common potential",
    r"\(V = \frac{C_1V_1 - C_2V_2}{C_1 + C_2} = 0\)",
    r"\(120C_1 - 200C_2 = 0\)",
    r"\(3C_1 = 5C_2\)"))

q(19, "Gravitation",
  p(r"What is the minimum energy required to launch a satellite of mass m from the surface of a planet of mass M and radius R in a circular orbit at an altitude of 2R ?"),
  opts(r"\(\frac{GmM}{2R}\)", r"\(\frac{GmM}{3R}\)", r"\(\frac{5GmM}{6R}\)", r"\(\frac{2GmM}{3R}\)"),
  ["C"],
  p(r"\(E_K - \frac{GMm}{R} = -\frac{GMm}{3R} + \frac{1}{2}m\frac{GM}{3R}\)",
    r"\(E_K = \frac{GMm}{R} - \frac{GMm}{3R} + \frac{GMm}{6R}\)",
    r"\(= \frac{2}{3}\frac{GMm}{R} + \frac{GMm}{6R}\)",
    r"\(E_K = \frac{5GMm}{6R}\)"))

at(11)

q(20, "Thermodynamics",
  p("Given p-v diagram represents the thermodynamic cycle of an engine, operating with an ideal monoatomic gas. The amount of heat, extracted from the source in a single cycle is -",
    img(20, 11, (490, 235, 740, 405), "a p-v diagram of a rectangular cycle between pressures p0 and 2p0 and volumes v0 and 2v0; the gas goes up at volume v0 from p0 to 2p0, right at 2p0 to 2v0, down at 2v0 to p0, and left at p0 back to v0")),
  opts(r"\(\left(\frac{11}{2}\right)p_0v_0\)", r"\(4p_0v_0\)", r"\(p_0v_0\)", r"\(\left(\frac{13}{2}\right)p_0v_0\)"),
  ["D"],
  p(r"\(Q = nC_v\Delta T + nC_p\Delta T\)",
    r"\(= \frac{3}{2}nRT_0 + \frac{5}{2}nR(2T_0)\)",
    r"\(= \frac{3}{2}nRT_0 + 5nRT_0\)",
    r"\(= \frac{13}{2}nRT_0\)",
    r"\(= \frac{13}{2}P_0V_0\)"))

q(21, "Electromagnetic Induction",
  p(r"A circular loop of radius 0.3 cm lies parallel to a much bigger circular loop of radius 20 cm. The centre of the small loop is on the axis of the bigger loop. The distance between their centres is 15 cm. If a current of 2.0 A flow through the smaller loop, then the flux linked with bigger loop is -"),
  opts(r"\(3.3 \times 10^{-11}\) weber", r"\(6.6 \times 10^{-9}\) weber", r"\(9.1 \times 10^{-11}\) weber", r"\(6 \times 10^{-11}\) weber"),
  ["C"],
  p(img(21, 11, (180, 1145, 410, 1300), "a big circular loop of radius R carrying current i and a small loop of radius r on its axis at a distance x, with the magnetic field B and the area vector A of the small loop along the axis"),
    "We know that mutual inductance remain same whether we pass current in any coil",
    r"\(\therefore\) we pass same current in bigger coil then",
    r"\(\phi_{smaller} = BA\cos 0^\circ\)",
    r"\(= \frac{\mu_0 iR^2}{2(R^2 + x^2)^{3/2}}\cdot\pi r^2\)",
    r"\(= \frac{\mu_0\pi iR^2r^2}{2(R^2 + x^2)^{3/2}}\)",
    r"\(= \frac{4\pi \times 10^{-7} \times \pi \times 2 \times (0.2)^2(3 \times 10^{-3})^2}{2(0.2^2 + 0.15^2)^{3/2}}\)",
    r"\(\approx 9.1 \times 10^{-11}\ \text{wb}\)"))

at(12)

q(22, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A diode detector is used to detect an amplitude modulated wave of 60% modulation by using a condenser of capacity 250 pico farad in parallel with a load resistance 100 kilo ohm. Find the maximum modulated frequency which could be detected by it -"),
  opts("5.31 MHz", "5.31 kHz", "10.62 MHz", "10.62 kHz"),
  ["D"],
  p(img(22, 12, (180, 645, 580, 775), "a diode in series with a parallel combination of a 100 x 10^3 ohm resistor and a 250 x 10^-12 F capacitor"),
    r"Given : \(\frac{f_C}{f_m} = 0.6\)",
    "the modulated frequency is given by",
    r"\(f_C = \frac{1}{2\pi RC} = \frac{1}{2 \times \pi \times 100 \times 10^3 \times 250 \times 10^{-12}}\)",
    r"\(= \frac{1}{\pi \times 5 \times 10^{-5}}\)",
    r"\(= \frac{100}{5\pi} \times 10^3\)",
    r"\(= \frac{20}{\pi} \times 10^3\)",
    r"\(= 6.36\ \text{kHz}\)",
    "This is 60% of maximum frequency.",
    r"\(\therefore f_{max} = 6.36 \times \frac{100}{60}\)",
    r"\(= 10.6\ \text{kHz}\)"))

at(13)

q(23, "Oscillations",
  p(r"An ideal gas enclosed in a vertical cylindrical container supports a freely moving piston of mass M. The piston and the cylinder have equal cross sectional area A. When the piston is in equilibrium, the volume of the gas is \(V_0\) and its pressure is \(P_0\). The piston is slightly displaced from the equilibrium position and released. Assuming that the system is completely isolated from its surrounding, the piston executes a simple harmonic motion with frequency -"),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{A^2\gamma P_0}{MV_0}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{MV_0}{A\gamma P_0}}\)",
       r"\(\frac{1}{2\pi}\frac{A\gamma P_0}{V_0M}\)", r"\(\frac{1}{2\pi}\frac{V_0MP_0}{A^2\gamma}\)"),
  ["A"],
  p(img(23, 13, (180, 475, 410, 660), "a vertical cylinder closed by a piston at the top, with an upward arrow inside for the gas pressure and a downward displacement x marked beside the piston"),
    "In Adiabatic process",
    r"\(P_0V_0^\gamma = (P_0 + \Delta P)(V_0 - \Delta V)^\gamma\)",
    r"By solving \(\Delta P = \frac{\gamma P_0\Delta V}{V_0}\)  {neglect \(\Delta P\Delta V\)}",
    r"so Restoring force \(F = -\Delta PA\)",
    r"or acceleration \(= \frac{F}{M} = -\left(\frac{\gamma P_0}{MV_0}A^2\right)x\)",
    r"So \(\omega = \sqrt{\frac{\gamma P_0A^2}{MV_0}}\) or \(f = \frac{1}{2\pi}\sqrt{\frac{\gamma P_0A^2}{MV_0}}\)"))

q(24, "System of Particles and Rotational Motion",
  p(r"A hoop of radius r and mass m rotating with an angular velocity \(\omega_0\) is placed on a rough horizontal surface. The initial velocity of the centre of the hoop is zero. What will be the velocity of the centre of the hoop when it ceases to slip ?"),
  opts(r"\(\frac{r\omega_0}{2}\)", r"\(r\omega_0\)", r"\(\frac{r\omega_0}{4}\)", r"\(\frac{r\omega_0}{3}\)"),
  ["A"],
  p(img(24, 13, (180, 1230, 580, 1375), "a hoop of mass m rotating with angular velocity omega0 at t = 0 on a horizontal surface, with the friction force f acting at the contact point along the surface"),
    r"Linear acceleration \(= f/m\)",
    r"\(\alpha = \frac{f\cdot r}{I} = \frac{f}{mr}\)",
    "after time t",
    r"\(v = 0 + \frac{f}{m}t\)",
    r"\(\omega = \omega_0 - \frac{f}{mr}t\)",
    "when body start pure rolling",
    r"\(v = r\omega\)",
    r"\(\frac{f}{m}t = r\left(\omega_0 - \frac{f}{mr}t\right)\) so \(t = \frac{mr\omega_0}{2f}\)",
    r"So \(v = \frac{f}{m} \times \frac{mr\omega_0}{2f} = \frac{r\omega_0}{2}\)"))

at(14)

q(25, "Magnetism and Matter",
  p(r"Two short bar magnets of length 1 cm each have magnetic moments 1.20 \(\text{Am}^2\) and 1.00 \(\text{Am}^2\) respectively. They are placed on a horizontal table parallel to each other with their N poles pointing towards the South. They have a common magnetic equator and are separated by a distance of 20.0 cm. The value of the resultant horizontal magnetic induction at the mid-point O of the line joining their centres is close to",
    r"(Horizontal component of earth's magnetic induction is \(3.6 \times 10^{-5}\ \text{Wb/m}^2\))"),
  opts(r"\(3.50 \times 10^{-4}\ \text{Wb/m}^2\)", r"\(5.80 \times 10^{-4}\ \text{Wb/m}^2\)",
       r"\(3.6 \times 10^{-5}\ \text{Wb/m}^2\)", r"\(2.56 \times 10^{-4}\ \text{Wb/m}^2\)"),
  ["D"],
  p(img(25, 14, (180, 780, 530, 1145), "two bar magnets M1 and M2 standing parallel with S poles at the top and N poles at the bottom, the point O midway between them at 0.1 m from each, and the fields B1, B2 and BH at O pointing upwards (north); a compass with N at the top is drawn below"),
    r"\(B_0 = B_1 + B_2 + B_H\)",
    r"\(= \frac{\mu_0}{4\pi}\frac{M_1}{r_1^3} + \frac{\mu_0}{4\pi}\frac{M_2}{r_2^3} + B_H\)",
    r"\(= 10^{-7} \times \frac{1.2}{(0.1)^3} + \frac{10^{-7} \times 1}{(0.1)^3} + 3.6 \times 10^{-5}\)",
    r"\(= 1.2 \times 10^{-4} + 1 \times 10^{-4} + 3.6 \times 10^{-5}\)",
    r"\(= 2.2 \times 10^{-4} + 0.36 \times 10^{-4} = 2.56 \times 10^{-4}\ \text{wb/m}^2\)"))

at(15)

q(26, "Dual Nature of Radiation and Matter",
  p(r"The anode voltage of a photocell is kept fixed. The wavelength \(\lambda\) of the light falling on the cathode is gradually changed. The plate current I of the photocell varies as follows"),
  opts(img(26, 15, (180, 165, 400, 325), "graph of I against lambda: I rises from the origin with increasing slope and then becomes constant"),
       img(26, 15, (610, 165, 830, 325), "graph of I against lambda: I falls from a high value with decreasing slope and reaches zero"),
       img(26, 15, (180, 325, 400, 485), "graph of I against lambda: I rises to a peak and then falls back to zero"),
       img(26, 15, (610, 325, 830, 485), "graph of I against lambda: I is zero up to some lambda, then rises and becomes constant")),
  ["B"],
  None)

q(27, "Units and Measurement",
  p(r"Let \([\epsilon_0]\) denote the dimensional formula of the permittivity of vacuum. If M = mass, L = length, T = time and A = electric current, then -"),
  opts(r"\([\epsilon_0] = [M^{-1}L^2T^{-1}A^{-2}]\)", r"\([\epsilon_0] = [M^{-1}L^2T^{-1}A]\)",
       r"\([\epsilon_0] = [M^{-1}L^{-3}T^2A]\)", r"\([\epsilon_0] = [M^{-1}L^{-3}T^4A^2]\)"),
  ["D"],
  p(r"\(F = \frac{1}{4\pi\epsilon_0}\frac{q_1q_2}{r^2}\)",
    r"\(\epsilon_0 = \frac{q_1q_2}{Fr^2}\)",
    r"\(\epsilon_0 = \frac{C^2}{MLT^{-2}L^2} \times \frac{T^2}{T^2}\)",
    r"\(\Rightarrow A^2T^4L^{-3}M^{-1}\)"))

q(28, "Atoms",
  p(r"In a hydrogen like atom electron makes transition from an energy level with quantum number n to another with quantum number \((n - 1)\). If \(n \gg 1\), the frequency of radiation emitted is proportional to -"),
  opts(r"\(\frac{1}{n^{3/2}}\)", r"\(\frac{1}{n^3}\)", r"\(\frac{1}{n}\)", r"\(\frac{1}{n^2}\)"),
  ["B"],
  p(r"n to \((n - 1)\)",
    r"\(\frac{c}{\lambda} = cRZ^2\left[\frac{1}{(n - 1)^2} - \frac{1}{n^2}\right]\)",
    r"\(\nu = RcZ^2\left[\frac{n^2 - (n - 1)^2}{n^2(n - 1)^2}\right]\)",
    r"\(\nu = RcZ^2\left[\frac{2n - 1}{n^2(n - 1)^2}\right]\)",
    r"\(\nu = RcZ^2\left[\frac{2n}{n^4}\right]\)",
    r"\(\nu \propto \frac{1}{n^3}\)"))

at(16)

q(29, "Current Electricity",
  p(r"In an LCR circuit as shown below both switches are open initially. Now switch \(S_1\) is closed \(S_2\) kept open. (q is charge on the capacitor and \(\tau = RC\) is Capacitive time constant). Which of the following statement is correct ?",
    img(29, 16, (500, 450, 740, 710), "a circuit with a battery V and a resistor R in series with switch S1, a capacitor C in parallel with the rest, and an inductor L in series with switch S2 across the capacitor")),
  opts(r"At \(t = 2\tau\), \(q = CV\,(1 - e^{-2})\)", r"At \(t = \frac{\tau}{2}\), \(q = CV\,(1 - e^{-1})\)",
       "Work done by the battery is half of the energy dissipated in the resistor", r"At \(t = \tau\), \(q = CV/2\)"),
  ["A"],
  p("During charging of capacitor",
    r"\(q = q_0\left[1 - e^{-t/RC}\right]\)",
    r"\(q = CV\left[1 - e^{-2\tau/\tau}\right]\)",
    r"\(q = CV\left[1 - e^{-2}\right]\)"))

q(30, "Electromagnetic Waves",
  p("The magnetic field in a traveling electromagnetic wave has a peak value of 20 nT. The peak value of electric field strength is -"),
  opts("9 V/m", "12 V/m", "3 V/m", "6 V/m"),
  ["D"],
  p(r"\(\frac{E_0}{B_0} = C\)",
    r"\(E_0 = 3 \times 10^8 \times 20 \times 10^{-9}\)",
    r"\(E_0 = 6\ \text{V/m}\)"))

paper.save()
