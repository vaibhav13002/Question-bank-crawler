"""5 Sep 2020 Shift 2, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-05-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Laws of Motion",
  p(r"A spaceship in space sweeps stationary interplanetary dust. As a result, its mass increases at a rate \(\frac{dM(t)}{dt} = bv^2(t)\), where v(t) is its instantaneous velocity. The instantaneous acceleration of the satellite is:"),
  opts(r"\(-\frac{bv^3}{2M(t)}\)", r"\(-bv^3(t)\)", r"\(\frac{-2bv^3}{M(t)}\)", r"\(-\frac{bv^3}{M(t)}\)"),
  ["D"],
  p(r"\(F = v\left(\frac{dm}{dt}\right)\)",
    r"\(a = \frac{F}{M} = -\frac{bv^3}{M(t)}\)"))

q(2, "Moving Charges and Magnetism",
  p(r"A galvanometer is used in laboratory for detecting the null point in electrical experiments. If, on passing a current of 6 mA it produces a deflection of 2&deg;, its figure of merit is close to :"),
  opts(r"\(6 \times 10^{-3}\) A/div.", r"\(3 \times 10^{-3}\) A/div.", r"666&deg; A/div.", r"333&deg; A/div."),
  ["B"],
  p(r"Current sensitivity \(= \frac{I}{\theta} = \frac{6 \times 10^{-3}}{2} = 3 \times 10^{-3}\)"))

q(3, "Gravitation",
  p(r"The acceleration due to gravity on the earth's surface at the poles is g and angular velocity of the earth about the axis passing through the pole is \(\omega\). An object is weighed at the equator and at a height h above the poles by using a spring balance. If the weights are found to be same, then h is : (h &lt;&lt; R, where R is the radius of the earth)"),
  opts(r"\(\frac{R^2\omega^2}{4g}\)", r"\(\frac{R^2\omega^2}{2g}\)", r"\(\frac{R^2\omega^2}{8g}\)", r"\(\frac{R^2\omega^2}{g}\)"),
  ["B"],
  p("Both weight equally, it means effective 'g' is same for both",
    r"For A \(g_A = g - R\omega^2\)",
    r"For B \(g_B = g\left(1 - \frac{2h}{R}\right)\)",
    r"\(g_A = g_B\)",
    r"\(R\omega^2 = \frac{2g}{R}\)",
    r"\(\therefore h = \frac{R^2\omega^2}{2g}\)"),
  note="The printed working has a slip (h is missing from the step before the result), but the result and answer (2) are correct.")

at(4)

q(4, "Waves",
  p(r"Two coherent sources of sound, \(S_1\) and \(S_2\), produce sound waves of the same wavelength \(\lambda = 1\) m, in phase. \(S_1\) and \(S_2\) are placed 1.5 m apart (see fig). A listener, located at L, directly in front of \(S_2\) finds that the intensity is at a minimum when he is 2 m away from \(S_2\). The listener moves away from \(S_1\), keeping the distance from \(S_2\) fixed. The adjacent maximum of intensity is observed when the listener is at a distance d from \(S_1\). Then d is :",
    img(4, 4, (498, 262, 692, 450), "sound sources S2 above S1, 1.5 m apart on a vertical line; the listener L is 2 m to the right of S2; the listener moves along a circular arc of radius 2 m about S2, shown reaching a point at distance d from S1", level=215)),
  opts("3 m", "5 m", "12 m", "2 m"),
  ["B"],
  p(r"\(\sqrt{2^2 + (1.5)^2} = (2n+1)\frac{\lambda}{2}\) &hellip;(1)",
    r"\(\sqrt{4 + 2.25} = \sqrt{6.25} = (2n+1)\frac{\lambda}{2}\)",
    r"\(d - 2 = 2.5 + \frac{\lambda}{2}\) &hellip;(2)",
    r"\(d - 2 = 2.5 + \frac{1}{2}\)",
    r"\(d = 2 + 2.5 + 0.5\)",
    r"\(d = 5\)"))

q(5, "Electrostatic Potential and Capacitance",
  p(r"Ten charges are placed on the circumference of a circle of radius R with constant angular separation between successive charges. Alternate charges 1, 3, 5, 7, 9 have charge (+q) each, while 2, 4, 6, 8, 10 have charge (&minus;q) each. The potential V and the electric field E at the centre of the circle are respectively : (Take V = 0 at infinity)"),
  opts(r"V = 0 ; E = 0", r"\(V = \frac{10q}{4\pi\epsilon_0 R}\) ; E = 0",
       r"\(V = \frac{10q}{4\pi\epsilon_0 R}\) ; \(E = \frac{10q}{4\pi\epsilon_0 R^2}\)",
       r"V = 0, \(E = \frac{10q}{4\pi\epsilon_0 R^2}\)"),
  ["A"],
  p(r"\(V = \frac{KQ_{net}}{R}\)",
    r"\(Q_{net} = 0\)",
    r"So \(V = 0\)"))

at(5)

q(6, "Units and Measurement",
  p(r"The quantities \(x = \frac{1}{\sqrt{\mu_0 \epsilon_0}}\), \(y = \frac{E}{B}\) and \(z = \frac{\ell}{CR}\) are defined where C&ndash;capacitance, R&ndash;Resistance, \(\ell\)&ndash;length, E&ndash;Electric field, B&ndash;magnetic field and \(\epsilon_0\), \(\mu_0\)&ndash;free space permittivity and permeability respectively. Then :"),
  opts("Only y and z have the same dimension.", "Only x and y have the same dimension.",
       "Only x and z have the same dimension", "x, y and z have the same dimension."),
  ["D"],
  p("All are dimensions of velocity."))

q(7, "Electromagnetic Waves",
  p("The correct match between the entries in column I and column II are :",
    "Column I (Radiation) : (a) Microwave, (b) Gamma rays, (c) A.M. radio, (d) X&ndash;rays",
    r"Column II (Wavelength) : (i) 100 m, (ii) \(10^{-15}\) m, (iii) \(10^{-10}\) m, (iv) \(10^{-3}\) m"),
  opts("(a)&ndash;(iv), (b) &ndash; (ii), (c) &ndash; (i), (d) &ndash; (iii)",
       "(a)&ndash;(iii), (b) &ndash; (ii), (c) &ndash; (i), (d) &ndash; (iv)",
       "(a)&ndash;(i), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (ii)",
       "(a)&ndash;(ii), (b) &ndash; (i), (c) &ndash; (iv), (d) &ndash; (iii)"),
  ["A"],
  p("Theory based (EM Wave Spectrum)"))

q(8, "Magnetism and Matter",
  p(r"An iron rod of volume \(10^{-3}\) m<sup>3</sup> and relative permeability 1000 is placed as core in a solenoid with 10 turns/cm. If a current of 0.5 A is passed through the solenoid, then the magnetic moment of the rod will be :"),
  opts(r"\(0.5 \times 10^2\) Am<sup>2</sup>", r"\(5 \times 10^2\) Am<sup>2</sup>", r"\(500 \times 10^2\) Am<sup>2</sup>", r"\(50 \times 10^2\) Am<sup>2</sup>"),
  ["B"],
  p("Magnetic moment of an iron core solenoid",
    r"\(M = (\mu_r - 1)NiA\)",
    r"\(= (\mu_r - 1)Ni\frac{V}{\ell}\)",
    r"\(= (\mu_r - 1)\frac{N}{\ell}iV\)",
    r"\(= 999 \times \frac{10}{10^{-2}} \times 0.5 \times 10^{-3}\)",
    r"\(= 499.5 \approx 500\)"))

at(6)

q(9, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has plate of length '\(\ell\)' width 'w' and separation of plates is 'd'. It is connected to a battery of emf V. A dielectric slab of the same thickness 'd' and of dielectric constant k = 4 is being inserted between the plates of the capacitor. at what length of the slab inside plates, will the energy stored in the capacitor be two times the initial energy stored ?"),
  opts(r"\(\ell/4\)", r"\(\ell/2\)", r"\(\ell/3\)", r"\(2\ell/3\)"),
  ["C"],
  p(img(9, 6, (170, 285, 368, 495), "two vertical parallel plates of length l with a dielectric slab (hatched) inserted from the top to a length y", level=215),
    r"\(\left(\frac{1}{2}CV^2\right)2 = \frac{1}{2}(C_1 + C_2)V^2\)",
    r"\(2C = C_1 + C_2\)",
    r"\(2\left(\frac{\epsilon_0 W\ell}{d}\right) = \frac{\epsilon_0 KWy}{d} + \frac{\epsilon_0 W(\ell - y)}{d}\)",
    r"\(2\ell = ky + (\ell - y)\)",
    r"\(y = \frac{\ell}{3}\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown, charge on the \(5\,\mu\)F capacitor is :",
    img(10, 6, (448, 750, 742, 955), "a rectangular circuit: 2 microfarad and 4 microfarad capacitors in the top wire, 6 V cells in the bottom wire on each side of the point O, and a 5 microfarad capacitor in the middle branch between the top wire and O", level=215)),
  opts(r"\(\frac{120}{11}\,\mu\)C", r"\(\frac{150}{11}\,\mu\)C", r"\(\frac{180}{11}\,\mu\)C", r"\(\frac{90}{11}\,\mu\)C"),
  ["C"],
  p(img(10, 6, (180, 1050, 520, 1280), "the circuit with nodes B, C, D along the top and A at the bottom: potentials V_B = 6, V_C = x, V_D = 6, V_A = 0; charges +q1, -q1 on the 2 microfarad capacitor, +q2, -q2 on the 4 microfarad capacitor, +q3, -q3 on the 5 microfarad capacitor", level=215),
    r"\(-q_1 + q_2 + q_3 = 0\)",
    r"\(-2(6 - x) + 4(x - 6) + 5(x - 0) = 0\)",
    r"\(-12 + 2x + 4x - 24 + 5x = 0\)",
    r"\(11x = 36 \Rightarrow x = \frac{36}{11}\) ; \(q_3 = 5 \times \frac{36}{11} = \frac{180}{11}\,\mu\)C"),
  key="Verified on review (printed key: option 4)",
  note="Both cells put the outer corners at 6 V above O, so at the middle node 2(x - 6) + 4(x - 6) + 5x = 0 gives x = 36/11 V and q = 5 x 36/11 = 180/11 microcoulomb, option (3), as the printed working itself finds. The printed answer (4) does not follow (opposite cell polarities would give 60/11, not an option either).")

at(7)

q(11, "Waves",
  p(r"A driver in a car, approaching a vertical wall notices that the frequency of his car horn, has changed from 440 Hz to 480 Hz, when it gets reflected from the wall. If the speed of sound in air is 345 m/s, then the speed of the car is :"),
  opts("36 km/hr", "18 km/hr", "24 km/hr", "54 km/hr"),
  ["D"],
  p(r"\(f_r'' = \left(\frac{v + v_c}{v - v_c}\right)f\)",
    r"\(480 = \left[\frac{345 + v_c}{345 - v_c}\right]440\)",
    r"\(\frac{12}{11} = \frac{345 + v_c}{345 - v_c}\)",
    r"\(V_c = 54\) Km/hr"))

q(12, "Mechanical Properties of Fluids",
  p(r"In an experiment to verify Stokes law, a small spherical ball of radius r and density \(\rho\) falls under gravity through a distance h in air before entering a tank of water. If the terminal velocity of the ball inside water is same as its velocity just before entering the water surface, then the value of h is proportional to : (ignore viscosity of air)"),
  opts(r"\(r^2\)", r"\(r\)", r"\(r^3\)", r"\(r^4\)"),
  ["D"],
  p("After falling through h the velocity should be equal to terminal velocity",
    r"\(\sqrt{2gh} = \frac{2}{9}\frac{r^2(\rho - \sigma)g}{\eta} = \frac{2}{81}\frac{r^4 g(\rho - \sigma)^2}{\eta^2}\)"),
  note="The printed working equates the square root of 2gh to an expression that is the square of the first one (a slip in the printed working); the answer (4) is correct.")

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Two Zener diodes (A and B) having breakdown voltages of 6V and 4V respectively, are connected as shown in the circuit below. The output voltage \(V_o\) variation with input voltage linearly increasing with time, is given by (\(V_{input}\) = 0V at t = 0)",
    img(13, 7, (440, 910, 750, 1035), "a circuit with input voltage V_in across the left; Zener diode A (6 V) and Zener diode B (4 V) in series in the top branch, a 100 ohm resistor below, and a load resistor R_L = 400 ohm in parallel with the output voltage V_o on the right", level=215)),
  [{"label": "A", "body": img(13, 7, (200, 1040, 570, 1190), "graph of V_o against time: rises linearly and then stays constant at 4 V", level=215)},
   {"label": "B", "body": img(13, 7, (633, 1040, 970, 1190), "graph of V_o against time: rises linearly and then stays constant at 6 V", level=215)},
   {"label": "C", "body": img(13, 7, (200, 1195, 570, 1345), "graph of V_o against time: rises linearly up to 4 V, stays flat at 4 V, then jumps vertically to 6 V and continues flat at 6 V (dashed line at 4 V)", level=215)},
   {"label": "D", "body": img(13, 7, (633, 1195, 985, 1345), "graph of V_o against time: rises linearly up to 4 V, then continues rising more slowly up to 6 V and stays constant at 6 V (dashed line at 4 V)", level=215)}],
  ["D"],
  p("Zener diode maintain the voltage after zener breakdown"))

at(8)

q(14, "Nuclei",
  p(r"A radioactive nucleus decays by two different processes. The half-life for the first process is 10s and that for the second is 100s. The effective half life of the nucleus is close to :"),
  opts("12 sec.", "55 sec.", "6 sec.", "9 sec."),
  ["D"],
  p(r"A decays to B with decay constant \(\lambda_1\) and to C with decay constant \(\lambda_2\)",
    r"\(-\frac{dN}{dt} = \lambda_1 N + \lambda_2 N\)",
    r"\(-\frac{dN}{dt} = (\lambda_1 + \lambda_2)N\)",
    r"\(\lambda_{eq.} = (\lambda_1 + \lambda_2)\)",
    r"\(\frac{\ell n2}{T} = \frac{\ell n2}{T_1} + \frac{\ell n2}{T_2}\)",
    r"\(\frac{1}{T} = \frac{1}{T_1} + \frac{1}{T_2}\)",
    r"\(\frac{1}{T} = \frac{1}{10} + \frac{1}{100} = \frac{11}{100}\)",
    r"\(T = \frac{100}{11} \approx 9\) sec"))

q(15, "Thermodynamics",
  p(r"In an adiabatic process, the density of a diatomic gas becomes 32 times its initial value. The final pressure of the gas is found to be n times the initial pressure. The value of n is :"),
  opts("128", "326", r"\(\frac{1}{32}\)", "32"),
  ["A"],
  p("In adiabatic process",
    r"\(PV^\gamma = \) constant",
    r"\(\therefore P\left(\frac{m}{\rho}\right)^\gamma = \) constant",
    "As mass in constant",
    r"\(\therefore p \propto \rho^\gamma\)",
    r"\(\frac{P_f}{P_i} = \left(\frac{\rho_f}{\rho_i}\right)^\gamma = (32)^{7/5}\)",
    r"\(\therefore n = 2^7 = 128\)"))

at(9)

q(16, "Motion in a Straight Line",
  p(r"The velocity (v) and time (t) graph of a body in a straight line motion is shown in the figure. The point S is at 4.333 seconds. The total distance covered by the body in 6s is :",
    img(16, 9, (385, 175, 800, 305), "velocity-time graph: velocity rises from 0 at t = 0 to 4 m/s at A (t = 2), stays at 4 m/s to B (t = 3), then falls through zero at S (t = 4.333) to a minimum of -2 m/s at C (t = 5) and returns to zero at D (t = 6)", level=215)),
  opts("12 m", r"\(\frac{49}{4}\) m", "11 m", r"\(\frac{37}{3}\) m"),
  ["D"],
  p(r"s = area of graph",
    r"\(= \frac{1}{2} \times 4\left(1 + \frac{13}{3}\right) - \frac{1}{2} \times 2 \times \frac{5}{3} = \frac{37}{3}\) m"))

q(17, "Current Electricity",
  p(r"In the circuit, given in the figure currents in different branches and value of one resistor are shown. Then potential at point B with respect to the point A is :",
    img(17, 9, (455, 570, 735, 705), "a circuit with nodes E, D, B along the top and A, C, F along the bottom: a resistor between E and D, a 2 V cell between D and B, a 2 ohm resistor from D down to C, a resistor between A and E carrying 1 A, a 1 V cell between A and C and a resistor between C and F carrying 2 A", level=215)),
  opts("+1V", "+2V", "&minus;2V", "&minus;1V"),
  ["A"],
  p("From KVL",
    r"\(V_A + 1 + 2(1) - 2 = V_B\)",
    r"\(V_B - V_A = 1\)"))

q(18, "Oscillations",
  p(r"A ring is hung on a nail. It can oscillate, without slipping or sliding (i) in its plane with a time period \(T_1\) and (ii) back and forth in a direction perpendicular to its plane, with a period \(T_2\). The ratio \(\frac{T_1}{T_2}\) till be :"),
  opts(r"\(\frac{\sqrt{2}}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{\sqrt{2}}\)", r"\(\frac{2}{\sqrt{3}}\)"),
  ["D"],
  p(img(18, 9, (170, 1100, 565, 1280), "a ring hung from a nail oscillating in its own plane with period T1, and a ring oscillating back and forth perpendicular to its plane about the nail with period T2"),
    r"\(\frac{T_1}{T_2} = \sqrt{\frac{I_1}{I_2}} = \sqrt{\frac{\frac{3}{2}MR^2}{2MR^2}} = \sqrt{\frac{3}{4}}\)"),
  note="The printed working has the moments of inertia the wrong way round (it gives the square root of 3/4); the correct ratio is 2/√3, which is the printed answer (4).")

at(10)

q(19, "Electromagnetic Induction",
  p(r"An infinitely long straight wire carrying current I, one side opened rectangular loop and a conductor C with a sliding connector are located in the same plane, as shown in the figure. The connector has length \(\ell\) and resistance R. It slides to the right with a velocity v. The resistance of the conductor and the self inductance of the loop are negligible. The induced current in the loop, as a function of separation r, between the connector and the straight wire is :",
    img(19, 10, (388, 270, 790, 540), "a long straight wire carrying current I upwards on the left; to its right a one-side-opened long conducting wire loop C with a sliding connector of resistance R and length l moving right with velocity v, at distance r from the wire")),
  opts(r"\(\frac{\mu_0}{\pi}\frac{Iv\ell}{Rr}\)", r"\(\frac{2\mu_0}{\pi}\frac{Iv\ell}{Rr}\)", r"\(\frac{\mu_0}{4\pi}\frac{Iv\ell}{Rr}\)", r"\(\frac{\mu_0}{2\pi}\frac{Iv\ell}{Rr}\)"),
  ["D"],
  p(img(19, 10, (170, 660, 760, 805), "the sliding connector moving right with velocity v in the loop, redrawn as an equivalent circuit: a source of emf Bvl in series with the resistance R and current i"),
    r"\(i = \frac{Bv\ell}{R} = \left(\frac{\mu_0 I}{2\pi r}\right)\left(\frac{v\ell}{R}\right)\)"))

q(20, "Thermal Properties of Matter",
  p(r"Two different wires having lengths \(L_1\) and \(L_2\) and respective temperature coefficient of linear expansion \(\alpha_1\) and \(\alpha_2\), are joined end&ndash;to&ndash;end. then the effective temperature coefficient of linear expansion is :"),
  opts(r"\(\frac{\alpha_1 L_1 + \alpha_2 L_2}{L_1 + L_2}\)", r"\(4\frac{\alpha_1\alpha_2}{\alpha_1 + \alpha_2}\frac{L_2 L_1}{(L_2 + L_1)^2}\)",
       r"\(2\sqrt{\alpha_1\alpha_2}\)", r"\(\frac{\alpha_1 + \alpha_2}{2}\)"),
  ["A"],
  p(r"At t&deg;C ; \(\ell_{eq} = \ell_1 + \ell_2\)",
    r"At t + \(\Delta\)t&deg;C ; \(\ell_{eq}' = \ell_1' + \ell_2'\)",
    r"\(\ell_{eq}(1 + \alpha_{eq}\Delta t) = \ell_1(1 + \alpha_1\Delta t) + \ell_2(1 + \alpha_2\Delta t)\)",
    r"\((\ell_1 + \ell_2)(1 + \alpha_{eq}\Delta t) = \ell_1 + \ell_2 + \ell_1\alpha_1\Delta t + \ell_2\alpha_2\Delta t\)",
    r"\(\therefore \alpha_{eq} = \frac{\alpha_1\ell_1 + \alpha_2\ell_2}{\ell_1 + \ell_2}\)"))

at(11)

q(21, "Kinetic Theory",
  p(r"Nitrogen gas is at 300&deg;C temperature. The temperature (in K) at which the rms speed of a \(\mathrm{H_2}\) molecule would be equal to the rms speed of a nitrogen molecule, is &hellip;&hellip;&hellip;.(Molar mass of \(\mathrm{N_2}\) gas 28g)."),
  [],
  {"value": 41, "tolerance": 0},
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(\frac{T_2}{T_1} = \frac{M_2}{M_1}\)",
    r"Putting the value \(T_2 = 41\) K"))

q(22, "Ray Optics and Optical Instruments",
  p(r"A prism of angle A = 1&deg; has a refractive index \(\mu\) = 1.5. A good estimate for the minimum angle of deviation (in degrees) is close to N/10. Value of N is &hellip;&hellip;.."),
  [],
  {"value": 5, "tolerance": 0},
  p("For this prism gives minimum angle of deviation",
    r"\(\delta = (\mu - 1)A\)",
    r"\(\delta = (1.5 - 1) \times 1^\circ = \frac{1}{2} = \frac{5}{10}\)",
    r"N = 5"))

q(23, "Dual Nature of Radiation and Matter",
  p(r"The surface of a metal is illuminated alternately with photons of energies \(E_1\) = 4eV and \(E_2\) = 2.5 eV respectively. the ratio of maximum speeds of the photoelectrons emitted in the two cases is 2. The work function of the metal in (eV) is&hellip;&hellip;&hellip;."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{1}{2}mv_1^2 = 4 - w\) &hellip;(1)",
    r"\(\frac{1}{2}mv_2^2 = 2.5 - w\) &hellip;(2)",
    r"dividing and putting the value \(v_1/v_2 = 2\)",
    r"w = 2 eV"))

at(12)

q(24, "Work, Energy and Power",
  p(r"A body of mass 2kg is driven by an engine delivering a constant power of 1J/s. the body starts from rest and moves in a straight line. After 9 seconds, the body has moved a distance (in m)&hellip;."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"P = 1 J/sec",
    r"\(Pt = W = \Delta K\)",
    r"\(t = \frac{1}{2}m v^2 = v^2\)",
    r"\(\therefore v = \sqrt{t} = \frac{ds}{dt}\)",
    r"\(\int_0^s ds = \int_0^9 \sqrt{t}\,dt\)",
    r"\(s = 18\)"))

q(25, "System of Particles and Rotational Motion",
  p(r"A thin rod of mass 0.9 kg and length 1m is suspended, at rest, from one end so that it can freely oscillate in the vertical plane. A particle of mass 0.1 kg moving in a straight line with velocity 80 m/s hits the rod at its bottom most point and sticks to it (see figure). The angular speed (in rad/s) of the rod immediately after the collision will be &hellip;&hellip;&hellip;&hellip;.",
    img(25, 12, (522, 570, 670, 730), "a vertical rod of length 1 m suspended from a pivot at its top end, with a particle moving horizontally with velocity v towards its bottom end")),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(L_i = L_f\)",
    r"\(0.1 \times 80 \times 1 = \frac{0.9 \times (1)^2}{3} \times \omega\)",
    r"\(\omega = 20\)"),
  note="The printed working leaves out the particle's own moment of inertia (0.1 x 1^2) in the final angular momentum, so the printed working does not give 20; the printed answer is 20 and is used.")

paper.save()
