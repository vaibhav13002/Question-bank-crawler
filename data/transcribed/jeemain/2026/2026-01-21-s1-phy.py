"""21 Jan 2026 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 14-27)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(26, "Work, Energy and Power",
  p(r"Potential energy (V) versus distance (\(x\)) is given by the graph, Rank various regions as per the magnitudes of the force (F) acting on a particle from high to low.",
    img(26, 14, (470, 500, 760, 770), "graph of V against x through points A, B, C, D, E")),
  opts(r"\(F_{BC} > F_{CD} > F_{DE} > F_{AB}\)", r"\(F_{CD} > F_{AB} > F_{BC} > F_{DE}\)",
       r"\(F_{CD} > F_{DE} > F_{AB} > F_{BC}\)", r"\(F_{BC} > F_{AB} > F_{DE} > F_{CD}\)"),
  ["D"],
  p("Slope of potential energy v/s position curve gives negative of force.",
    r"\(\therefore F_{BC} > F_{AB} > F_{DE} > F_{CD}\)"))

q(27, "Thermal Properties of Matter",
  p(r"A gas based geyser heats water flowing at the rate of 5.0 litres per minute from \(27^\circ\)C to \(87^\circ\)C. The rate of consumption of the gas is ______ g/s.",
    r"(Take heat of combustion of gas \(= 5.0 \times 10^{4}\ \text{J/g}\)) specific heat capacity of water \(= 4200\ \text{J/kg}\,^\circ\text{C}\)"),
  opts("2.1", "4.2", "0.42", "0.21"),
  ["C"],
  p(r"Water flow rate \(= 5\ \ell/\text{min} = \frac{5}{60}\ \text{kg/s}\)",
    r"\(\therefore\) Power of heater \(= \frac{dm}{dt} S \Delta T = \frac{1}{12} \times 4200 \times 60\ \text{W}\)",
    r"\(\therefore\) Let rate of consumption of gas be \(x\) g/s.",
    r"\(\therefore x \times 5.0 \times 10^{4} = \frac{1}{12} \times 4200 \times 60\)",
    r"\(\Rightarrow x = 4200 \times 10^{-4} = 0.42\ \text{g/s}\)"))

at(15)

q(28, "Electromagnetic Induction",
  p(r"A conducting circular loop of area \(1.0\ \text{m}^2\) is placed perpendicular to a magnetic field which varies as \(B = \sin(100t)\) Tesla. If the resistance of the loop is \(100\ \Omega\), then the average thermal energy dissipated in the loop in one period is ______ J."),
  opts(r"\(\frac{\pi}{2}\)", r"\(2\pi\)", r"\(\pi\)", r"\(\pi^2\)"),
  ["C"],
  p(r"Area of the loop \(= 1\ \text{m}^2\), \(B = \sin(100t)\)",
    r"\(\therefore \phi = BA = \sin(100t)\)",
    r"\(\therefore \frac{d\phi}{dt} = 100\cos(100t)\)",
    r"\(\therefore P = \frac{V^2}{R} = \frac{10^{4}\cos^{2}(100t)}{100}\)",
    r"\(\therefore\) Thermal energy dissipated in 1 time period \(= \int_0^T P\,dt = \int_0^T 100\cos^2(100t)\,dt\)",
    r"\(T = \frac{2\pi}{100} = \frac{\pi}{50}\) sec",
    r"\(\therefore Q = 100\int_0^{\pi/50}\cos^2(100t)\,dt = 100\int_0^{\pi/50}\frac{1 + \cos 200t}{2}\,dt = 100\left[\frac{\pi}{100}\right] = \pi\)"))

q(29, "Mechanical Properties of Fluids",
  p(r"Water flows through a horizontal tube as shown in the figure. The difference in height between the water columns in vertical tubes is 5 cm and the area of cross-sections at \(A\) and \(B\) are \(6\ \text{cm}^2\) and \(3\ \text{cm}^2\) respectively. The rate of flow will be ______ \(\text{cm}^3/\text{s}\). (take \(g = 10\ \text{m/s}^2\))",
    img(29, 15, (430, 1160, 795, 1330), "horizontal tube narrowing from A to B with two vertical tubes 5 cm apart in height")),
  opts(r"\(\frac{200}{\sqrt{3}}\)", r"\(200\sqrt{6}\)", r"\(200\sqrt{3}\)", r"\(100\sqrt{3}\)"),
  ["C"],
  p("From continuity equation",
    r"\(A_A V_A = A_B V_B \Rightarrow 6V_A = 3V_B \Rightarrow V_B = 2V_A\)",
    r"Applying Bernoullis equation between A &amp; B,",
    r"\(P_A + \frac{1}{2}\rho V_A^2 = P_B + \frac{1}{2}\rho V_B^2\)",
    r"\(\Rightarrow \rho g \times 0.05 = \frac{1}{2}\rho\left[V_B^2 - V_A^2\right] = \frac{1}{2}\rho\left(3V_A^2\right)\)",
    r"\(\Rightarrow V_A = \sqrt{\frac{2g \times 0.05}{3}}\ \text{m/s} = \frac{1}{\sqrt{3}}\ \text{m/s} = \frac{100}{\sqrt{3}}\ \text{cm/s}\)",
    r"\(\Rightarrow\) Volume flow rate \(= A_A V_A = \frac{6 \times 100}{\sqrt{3}}\ \text{cm}^3/\text{sec} = 200\sqrt{3}\ \text{cm}^3/\text{sec}\)"))

at(16)

q(30, "Units and Measurement",
  p(r"In an experiment the values of two spring constants were measured as \(k_1 = (10 \pm 0.2)\) N/m and \(k_2 = (20 \pm 0.3)\) N/m. If these springs are connected in parallel, then the percentage error in equivalent spring constant is :"),
  opts("2.67%", "2.33%", "1.33%", "1.67%"),
  ["D"],
  p("For parallel combination of spring,",
    r"\(K_{eq} = K_1 + K_2 = 30\ \text{N/m}\)",
    r"\(\Delta K_{eq} = \Delta K_1 + \Delta K_2 = 0.2 + 0.3 = 0.5\ \text{N/m}\)",
    r"\(\therefore\) %Error in \(K = \frac{0.5}{30} \times 100 = 1.67\%\)"))

q(31, "Laws of Motion",
  p(r"A 4 kg mass moves under the influence of a force \(\vec{F} = \left(4t^3\hat{i} - 3t\hat{j}\right)\) N where \(t\) is the time in second. If mass starts from origin at \(t = 0\), the velocity and position after \(t = 2\) s will be :"),
  opts(r"\(\vec{v} = 3\hat{i} + \frac{3}{2}\hat{j}\); \(\vec{r} = \frac{6}{5}\hat{i} + \hat{j}\)",
       r"\(\vec{v} = 4\hat{i} - \frac{3}{2}\hat{j}\); \(\vec{r} = \frac{8}{5}\hat{i} - \hat{j}\)",
       r"\(\vec{v} = 4\hat{i} + \frac{5}{2}\hat{j}\); \(\vec{r} = \frac{8}{5}\hat{i} + 2\hat{j}\)",
       r"\(\vec{v} = 4\hat{i} - \frac{3}{2}\hat{j}\); \(\vec{r} = \frac{6}{5}\hat{i} - \hat{j}\)"),
  ["B"],
  p(r"\(\vec{F} = 4t^3\hat{i} - 3t\hat{j}\)",
    r"\(\vec{a} = \frac{\vec{F}}{m} = t^3\hat{i} - \frac{3}{4}t\hat{j}\)",
    r"\(a_x = t^3 \Rightarrow \int_0^{v_{x2}} dv_x = \int_0^2 t^3\,dt \Rightarrow v_{x2} = \left[\frac{t^4}{4}\right]_0^2 = 4\)",
    r"\(a_y = -\frac{3}{4}t \Rightarrow \int_0^{v_{y2}} dv_y = \int_0^2 -\frac{3}{4}t\,dt \Rightarrow v_{y2} = -\frac{3}{4}\left[\frac{t^2}{2}\right]_0^2 = -\frac{3}{2}\)",
    r"\(\vec{v}_2 = 4\hat{i} - \frac{3}{2}\hat{j}\)",
    r"\(v_x = \frac{t^4}{4} \Rightarrow \int_0^{x_2} dx = \int_0^2 \frac{t^4}{4}\,dt \Rightarrow x_2 = \left[\frac{t^5}{20}\right]_0^2 = \frac{8}{5}\)",
    r"\(v_y = -\frac{3}{8}t^2 \Rightarrow \int_0^{y_2} dy = \int_0^2 -\frac{3}{8}t^2\,dt \Rightarrow y_2 = -\frac{3}{8}\left[\frac{t^3}{3}\right]_0^2 = -1\)",
    r"\(\vec{r} = \frac{8}{5}\hat{i} - \hat{j}\)"))

at(17)

q(32, "Units and Measurement",
  p("Consider a modified Bernoulli equation.",
    r"\[\left(P + \frac{A}{Bt^2}\right) + \rho g(h + Bt) + \frac{1}{2}\rho V^2 = \text{constant}\]",
    "If t has the dimension of time then the dimensions of A and B are ______ , ______ respectively."),
  opts(r"\(\left[\mathrm{ML^0T^{-1}}\right]\) and \(\left[\mathrm{M^0LT}\right]\)",
       r"\(\left[\mathrm{ML^0T^{-1}}\right]\) and \(\left[\mathrm{M^0LT^{-1}}\right]\)",
       r"\(\left[\mathrm{ML^0T^{-2}}\right]\) and \(\left[\mathrm{M^0LT^{-2}}\right]\)",
       r"\(\left[\mathrm{ML^0T^{-2}}\right]\) and \(\left[\mathrm{M^0LT^{-1}}\right]\)"),
  ["B"],
  p(r"\(\Rightarrow [P] = \left[\frac{A}{Bt^2}\right]\) ......(1)",
    r"\(\Rightarrow [h] = [Bt]\) ......(2)",
    r"\(\Rightarrow [B] = \left[\frac{h}{t}\right] = \left[\frac{L}{T}\right] = \left[\mathrm{LT^{-1}}\right]\)",
    "Putting B is equation (1)",
    r"\(\left[\mathrm{ML^{-1}T^{-2}}\right] = \left[\frac{A}{\mathrm{LT^{-1}} \times \mathrm{T^2}}\right]\)",
    r"\([A] = \left[\mathrm{ML^0T^{-1}}\right]\)"))

at(18)

q(33, "Moving Charges and Magnetism",
  p("A current carrying is placed vertically and a particle of mass m with charge Q is released from rest. The particle moves along the axis of solenoid. If g is acceleration due to gravity then the acceleration (a) of the charged particle will satisfy :"),
  opts(r"\(a = g\)", r"\(a > g\)", r"\(a = 0\)", r"\(0 \lt a \lt g\)"),
  ["A"],
  p(r"Since the solenoid is placed vertically, the magnetic field inside the solenoid will be either along \(-y\) or \(+y\) axis.",
    img(33, 18, (615, 445, 725, 730), "vertical solenoid with mg and B along its axis"),
    r"\(\Rightarrow\) Particle will gain velocity along \(-y\) axis.",
    r"\(\Rightarrow \vec{F}_B = q\left(\vec{v} \times \vec{B}\right)\)",
    r"\(\Rightarrow \vec{F}_B = 0\)",
    r"\(\Rightarrow \vec{F}_{net} = mg\)",
    r"\(\Rightarrow a_{net} = g\)"),
  note="Printed as 'A current carrying is placed vertically': the word 'solenoid' is missing.")

q(34, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has capacitance C, when there is vacuum within the parallel plates. A sheet having thickness \(\left(\frac{1}{3}\right)^{\text{rd}}\) of the separation between the plates and relative permittivity K is introduced between the plates. The new capacitance of the system is :"),
  opts(r"\(\frac{3KC}{2K + 1}\)", r"\(\frac{CK}{2 + K}\)", r"\(\frac{3CK^2}{(2K + 1)^2}\)", r"\(\frac{4KC}{3K - 1}\)"),
  ["A"],
  p(r"\(C = \frac{A\varepsilon_0}{d}\)",
    img(34, 19, (185, 110, 630, 310), "slab of thickness d/3 in the capacitor, equivalent to C1 and C2 in series"),
    r"\(C_1 = \frac{3A\varepsilon_0}{2d} = \frac{3}{2}C\), \(C_2 = \frac{3A\varepsilon_0 \times K}{d} = 3KC\)",
    r"\(C_{eq} = \frac{C_1 C_2}{C_1 + C_2} = \frac{\frac{3}{2}C \times 3KC}{\frac{3}{2}C + 3KC} = \frac{\frac{9}{2}KC^2}{\frac{3}{2}C(2K + 1)} = \frac{3KC}{2K + 1}\)"))

at(19)

q(35, "Electromagnetic Waves",
  p("The electric field a plane electromagnetic wave is given by :",
    r"\[E_y = 69\sin\left[0.6 \times 10^{3}x - 1.8 \times 10^{11}t\right]\ \text{V/m}.\]",
    "The expression for magnetic field associated with this electromagnetic wave is ______ T."),
  opts(r"\(B_z = 2.3 \times 10^{-7}\sin\left[0.6 \times 10^{3}x - 1.8 \times 10^{11}t\right]\)",
       r"\(B_z = 2.3 \times 10^{-7}\sin\left[0.6 \times 10^{3}x + 1.8 \times 10^{11}t\right]\)",
       r"\(B_y = 69\sin\left[0.6 \times 10^{3}x + 1.8 \times 10^{11}t\right]\)",
       r"\(B_y = 2.3 \times 10^{-7}\sin\left[0.6 \times 10^{3}x - 1.8 \times 10^{11}t\right]\)"),
  ["A"],
  p(r"\(\hat{B} = \hat{c} \times \hat{E}\)",
    r"\(\Rightarrow \hat{c} = \hat{i}\) because phase of electric field is function of \(x\).",
    r"\(\Rightarrow \hat{E} = \hat{j}\) (given)",
    r"\(\Rightarrow \hat{B} = \hat{i} \times \hat{j} = \hat{k}\)",
    r"\(|B| = \frac{|E|}{c} = \frac{69 \times 0.6 \times 10^{3}}{1.8 \times 10^{11}} = \frac{69}{3 \times 10^{8}}\)",
    r"\(|B| = 2.9 \times 10^{-7}\)",
    r"\(\vec{B}_2 = 2.9 \times 10^{-7}\sin\left(0.6 \times 10^{3}x - 1.8 \times 10^{11}t\right)\)",
    "(phase is same as that of electric field)"),
  note="Source typo kept: the solution writes 2.9 × 10^-7 where 69/(3 × 10^8) = 2.3 × 10^-7 (as in the answer).")

at(20)

q(36, "Wave Optics",
  p(r"In a double slit experiment the distance between the slits is 0.1 cm and the screen is placed at 50 cm from the slits plane. When one slit is covered with a transparent sheet having thickness \(t\) and refractive index \(n (= 1.5)\), the central fringe shifts by 0.2 cm. The value of t is ______ cm."),
  opts(r"\(8 \times 10^{-4}\)", r"\(6.0 \times 10^{-3}\)", r"\(5.6 \times 10^{-4}\)", r"\(5.0 \times 10^{-3}\)"),
  ["A"],
  p(r"\(d\sin\theta = (\mu - 1)t\)",
    r"\(d\left[\frac{x}{D}\right] = (\mu - 1)t\)",
    r"\(t = \frac{xd}{D(\mu - 1)} = \frac{(0.2)(0.1)}{50(1.5 - 1)}\)",
    r"\(t = 8 \times 10^{-4}\ \text{cm}\)"))

q(37, "Dual Nature of Radiation and Matter",
  p(r"A light wave described by \(E = 60\sin\left(3 \times 10^{15}\right)t + \sin\left(12 \times 10^{15}\right)t\) (in SI units) falls on a metal surface of work function 2.8 eV. The maximum kinetic energy of ejected photoelectron is (approximately) ______ eV. (\(h = 6.6 \times 10^{-34}\) J-s. and \(e = 1.6 \times 10^{-19}\) C)"),
  opts("5.1", "3.8", "6.0", "7.8"),
  ["A"],
  p(r"\(\omega_1 = 3 \times 10^{15}\ \text{rad/sec}\)",
    r"\(\omega_2 = 12 \times 10^{15}\ \text{rad/sec}\)",
    r"\(\because \nu = \frac{\omega}{2\pi}\)",
    r"\(E_{photon} = h\nu = 6.6 \times 10^{-34} \times 1.91 \times 10^{15} = 1.26 \times 10^{-18}\ \text{J}\)",
    r"\(E_{max} = \frac{1.26 \times 10^{-18}}{1.6 \times 10^{-19}} \simeq 7.9\ \text{eV}\)",
    r"\(K_{max} = E_{max} - \phi_0 = 7.9 - 2.8\)",
    r"\(K_{max} = 5.1\ \text{eV}\)"),
  note="The wave expression is printed with unbalanced brackets ('... + sin(12×10^15) t]'); typed as printed without the stray bracket.")

q(38, "Atoms",
  p(r"If an alpha particle with energy 7.7 MeV is bombarded on a thin gold foil, the closest distance from nucleus it can reach is ______ m. (Atomic number of gold \(= 79\) and \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^{9}\) in SI units)"),
  opts(r"\(2.95 \times 10^{-14}\)", r"\(2.95 \times 10^{-16}\)", r"\(3.85 \times 10^{-16}\)", r"\(3.85 \times 10^{-14}\)"),
  ["A"],
  p("From mechanical Energy conservation",
    r"\(K_i + U_i = K_f + U_f\)",
    r"\(7.7 \times 10^{6} \times 1.6 \times 10^{-19} + 0 = 0 + \frac{9 \times 10^{9}\left(1.6 \times 10^{-19}\right)\left(79 \times 1.6 \times 10^{-19}\right)}{r}\)",
    r"\(r = 2.95 \times 10^{-14}\)"),
  note="Source slip in the working: the alpha particle's charge is written as 1.6 × 10^-19 C instead of 2 × 1.6 × 10^-19 C; the result 2.95 × 10^-14 m uses 2e and is correct.")

at(21)

q(39, "System of Particles and Rotational Motion",
  p(r"A uniform rod of mass m and length \(l\) suspended by means of two identical inextensible light strings as shown in figure. Tension in one string immediately after the other string is cut, is ______. (g acceleration due to gravity)",
    img(39, 21, (540, 450, 690, 562), "rod AB of length l hanging from two vertical strings at its ends")),
  opts("mg/2", "mg/4", "mg/3", "mg"),
  ["B"],
  p(img(39, 21, (185, 640, 405, 745), "rod hinged by the remaining string at one end, weight mg at l/2"),
    r"\(mg\frac{l}{2} = \frac{ml^2}{3}\alpha\)",
    r"\(\alpha = \frac{3g}{2l}\) ...(1)",
    r"\(mg - T = ma_c\)",
    r"\(T = mg - ma_c = mg - m\left(\frac{l}{2}\alpha\right) = mg - m\left(\frac{l}{2} \cdot \frac{3g}{2l}\right)\)",
    r"\(T = \frac{mg}{4}\)"))

q(40, "Thermal Properties of Matter",
  p(r"An aluminium and steel rods having same lengths and cross-sections are joined to make total length of 120 cm at \(30^\circ\)C. The coefficient of linear expansion of aluminium and steel are \(24 \times 10^{-6}/^\circ\text{C}\) and \(1.2 \times 10^{-5}/^\circ\text{C}\), respectively. The length of this composite rod when its temperature is raised to \(100^\circ\)C, is ______ cm."),
  opts("120.20", "120.15", "120.03", "120.06"),
  ["B"],
  p(r"\(\ell_{final} = \ell_0(1 + \alpha_A\Delta T) + \ell_0(1 + \alpha_B\Delta T)\)",
    r"\(= \ell_0\left[2 + (\alpha_A + \alpha_B)\Delta T\right]\)",
    r"\(= 60\left[2 + \left(36 \times 10^{-6}\right) \times 70\right]\)",
    r"\(= 60[2 + 0.0025]\)",
    r"\(= 120.15\ \text{cm}\)"))

at(22)

q(41, "Electromagnetic Induction",
  p(r"A 1 m long metal rod AB completes the circuit as shown in figure. The area of circuit is perpendicular to the magnetic field of 0.10 T. If the resistance of the total circuit is \(2\ \Omega\) then the force needed to move the rod towards right with constant speed (v) of 1.5 m/s is ______ N.",
    img(41, 22, (530, 450, 690, 585), "rod AB sliding right on rails closed by a 2 ohm resistor, field into the page")),
  opts(r"\(7.5 \times 10^{-2}\)", r"\(5.7 \times 10^{-3}\)", r"\(5.7 \times 10^{-2}\)", r"\(7.5 \times 10^{-3}\)"),
  ["D"],
  p(img(41, 22, (185, 670, 355, 820), "forces F_B and F_ext on the rod"),
    "To maintain constant speed",
    r"\(F_{ext} = F_B\)",
    r"\(\Rightarrow F_{ext} = ilB = \left(\frac{vBl}{R}\right)lB = \frac{B^2l^2v}{R}\)",
    r"\(= \frac{(0.1)^2 \times (1)^2 \times 1.5}{2} = 7.5 \times 10^{-3}\ \text{N}\)"))

q(42, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The given circuit works as :",
    img(42, 22, (185, 1255, 690, 1370), "two NOR gates with tied inputs feeding a NOR gate, followed by a NOR gate with tied inputs")),
  opts("AND gate", "NOR gate", "NAND gate", "OR gate"),
  ["C"],
  p(img(42, 23, (185, 130, 675, 240), "the circuit with intermediate outputs P, Q, R, S"),
    r"\(P = \overline{A}\)",
    r"\(Q = \overline{B}\)",
    r"\(R = \overline{\overline{A} + \overline{B}} = \overline{\overline{AB}} = AB\)",
    r"\(S = \overline{AB} \Rightarrow\) NAND Gate"))

at(23)

q(43, "Waves",
  p(r"Two strings (A, B) having linear densities \(\mu_A = 2 \times 10^{-4}\) kg/m and \(\mu_B = 4 \times 10^{-4}\) kg/m and lengths \(L_A = 2.5\) m and \(L_B = 1.5\) m respectively are joined. Free ends of A and B are tied to two rigid supports C and D, respectively creating a tension of 500 N in the wire. Two identical pulses, sent from C and D ends, take time \(t_1\) and \(t_2\), respectively, to reach the joint. The ratio \(t_1/t_2\) is :"),
  opts("1.08", "1.90", "1.67", "1.18"),
  ["D"],
  p(r"Given \(L_A = 2.5\) m, \(L_B = 1.5\) m, \(T = 500\) N",
    r"\(V_A = \sqrt{\frac{T}{\mu_A}} = \sqrt{\frac{500}{2 \times 10^{-4}}} = 5\sqrt{10} \times 10^{2}\ \text{m/s}\)",
    r"\(V_B = \sqrt{\frac{T}{\mu_B}} = \sqrt{\frac{500}{4 \times 10^{-4}}} = 5\sqrt{5} \times 10^{2}\ \text{m/s}\)",
    r"\(t_1 = \frac{L_A}{v_A} = \frac{2.5}{5\sqrt{10}} \times 10^{-2}\ \text{s}\)",
    r"\(t_2 = \frac{L_B}{v_B} = \frac{1.5}{5\sqrt{5}} \times 10^{-2}\ \text{s}\)",
    r"\(\therefore \frac{t_1}{t_2} = \frac{2.5}{5\sqrt{10}} \times \frac{5\sqrt{5}}{1.5} = \frac{5}{3} \times \frac{1}{\sqrt{2}} = \frac{1.66}{1.41} = 1.18\)"))

q(44, "Gravitation",
  p(r"Initially a satellite of 100 kg is in a circular orbit of radius \(1.5R_E\). This satellite can be moved to a circular orbit of radius \(3R_E\) by supplying \(\alpha \times 10^{6}\) J of energy. The value of \(\alpha\) is ______. (Take Radius of Earth \(R_E = 6 \times 10^{6}\) m and \(g = 10\ \text{m/s}^2\))"),
  opts("150", "500", "100", "1000"),
  ["D"],
  p(r"Energy of a satellite in a circular orbit is given as \(E = \frac{-GM_Em}{2r}\); \(r =\) radius of circular orbit",
    r"Required energy to be supplied \(= \Delta E = E_f - E_i\)",
    r"\(\Delta E = \left(\frac{-GM_Em}{2(3R_E)}\right) - \left(\frac{-GM_Em}{2(1.5R_E)}\right) = \frac{GM_Em}{6R_E}\)",
    r"Now, \(g = \frac{GM_E}{R_E^2} \Rightarrow \frac{GM_E}{R_E} = gR_E\)",
    r"\(\therefore \Delta E = \frac{1}{6}gmR_E = \frac{1}{6} \times 10 \times 100 \times 6 \times 10^{6} = 1000 \times 10^{6}\)",
    r"\(\alpha = 1000\)"))

at(24)

q(45, "Electrostatic Potential and Capacitance",
  p(r"A point charge of \(10^{-8}\) C is placed at origin. The work done in moving a point charge \(2\ \mu\text{C}\) from point \(A(4, 4, 2)\) m to \(B(2, 2, 1)\) m is ______ J. (\(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^{9}\) in SI units)"),
  opts(r"\(45 \times 10^{-6}\)", "0", r"\(30 \times 10^{-6}\)", r"\(15 \times 10^{-6}\)"),
  ["C"],
  p("Work done by external agent :",
    r"\(W_{ext} = \Delta U\); \(\Delta U \to\) Change in potential energy in taking the charge from initial to final configuration",
    r"\(\Rightarrow W_{ext} = \frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r_f} - \frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r_i}\)",
    r"Now, \(r_f = \sqrt{(2 - 0)^2 + (2 - 0)^2 + (1 - 0)^2} = 3\) m",
    r"\(r_i = \sqrt{(4 - 0)^2 + (4 - 0)^2 + (2 - 0)^2} = 6\) m",
    r"\(\therefore W_{ext} = \left(9 \times 10^{9}\right) \times \left(10^{-8} \times 2 \times 10^{-6}\right)\left[\frac{1}{3} - \frac{1}{6}\right] = 3 \times 10^{-5} = 30 \times 10^{-6}\ \text{J}\)"))

q(46, "Ray Optics and Optical Instruments",
  p("A collimated beam of light of diameter 2 mm is propagating along x -axis. The beam is required to be expanded in a collimated beam of diameter 14 mm using a system of two convex lenses. If first lens has focal length 40 mm, then the focal length of second lens is ______ mm."),
  [], {"value": 280, "tolerance": 0},
  p(img(46, 25, (185, 140, 625, 335), "beam expander: 2 mm beam through a 40 mm lens, then a lens of focal length f giving 14 mm"),
    r"\(\frac{40}{2} = \frac{f}{14}\)",
    r"\(\Rightarrow f = 280\ \text{mm}\)"))

at(25)

q(47, "Current Electricity",
  p(r"The heat generated in 1 minute between points A and B in the given circuit, when a battery of 9 V with internal resistance of \(1\ \Omega\) is connected across these points is ______ J.",
    img(47, 25, (495, 580, 725, 800), "bridge of 1, 2, 2, 4 ohm resistors with 1 ohm across the middle, 9 V battery across A and B")),
  [], {"value": 1080, "tolerance": 0},
  p(img(47, 25, (190, 860, 530, 1225), "balanced Wheatstone bridge reduced to 2 ohm across A and B with the 9 V, 1 ohm battery"),
    r"\(i = \frac{9}{3}\); \(i = 3\) A",
    r"\(\therefore H_{AB} = i^2R_{AB}t = (3)^2 \times 2 \times 60 = 1080\ \text{J}\)"))

at(26)

q(48, "System of Particles and Rotational Motion",
  p(r"Two identical thin rods of mass M kg and length L m are connected as shown in figure. Moment of inertia of the combined rod system about an axis passing through point P and perpendicular to the plane of the rods is \(\frac{X}{2}ML^2\ \text{kg m}^2\). The value of \(x\) is ______.",
    img(48, 26, (550, 250, 675, 420), "T-shaped pair of rods, each M, L, with P at the top end of the vertical rod")),
  [], {"value": 17, "tolerance": 0},
  p(r"\(I = \frac{ML^2}{3} + \left(\frac{ML^2}{12} + ML^2\right) = \frac{4ML^2 + ML^2 + 12ML^2}{12}\)",
    r"\(I = \frac{17}{12}ML^2\)",
    r"\(\therefore x = 17\)"),
  status="NEEDS_REVIEW",
  note="The question prints the moment of inertia as (X/2)ML², but the solution finds (17/12)ML² and answers 17, which fits X/12. With X/2 the value would be 17/6. Check the original NTA question.")

q(49, "Kinetic Theory",
  p(r"10 mole of oxygen is heated at constant volume from \(30^\circ\)C to \(40^\circ\)C. The change in the internal energy of the gas is ______ cal. (The molecular specific heat of oxygen at constant pressure, \(C_p = 7\ \text{cal/mol}\,^\circ\text{C}\) and \(R = 2\ \text{cal/mol}\,^\circ\text{C}\).)"),
  [], {"value": 500, "tolerance": 0},
  p(r"\(\Delta U = nC_v\Delta T = n(C_p - R)\Delta T = 10(7 - 2)(40 - 30)\)",
    r"\(\Delta U = 500\)"))

at(27)

q(50, "Ray Optics and Optical Instruments",
  p(r"In a microscope the objective is having focal length \(f_0 = 2\) cm and eye-piece is having focal length \(f_e = 4\) cm. The tube length is 32 cm. The magnification produced by this microscope for normal adjustment is ______."),
  [], {"value": 100, "tolerance": 0},
  p(r"\(m \simeq \frac{\ell D}{f_0 f_e} = \frac{32}{2} \times \frac{25}{4}\)",
    r"\(m = 100\)"))


paper.save()
