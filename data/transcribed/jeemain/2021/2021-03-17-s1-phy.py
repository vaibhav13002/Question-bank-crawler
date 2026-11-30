"""17 Mar 2021 Shift 1, Physics (Q1-Q20 single choice as printed; the numerical section's own 1-10 is numbered 21-30 here), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Oscillations",
  p("For what value of displacement the kinetic energy and potential of a simple harmonic oscillation become equal ?"),
  opts(r"\(x = 0\)", r"\(x = \pm A\)", r"\(x = \pm\frac{A}{\sqrt{2}}\)", r"\(x = \frac{A}{2}\)"),
  ["C"],
  p(r"Potential energy \(= \frac{1}{2}kx^2 = \frac{1}{2}m\omega^2(x^2)\)",
    r"Kinetic energy \(= \frac{1}{2}m\left(\omega\sqrt{A^2 - x^2}\right)^2\)",
    "Potential energy = Kinetic energy",
    r"\(\frac{1}{2}m\omega^2x^2 = \frac{1}{2}m\omega^2A^2 - \frac{1}{2}m\omega^2x^2\)",
    r"\(m\omega^2x^2 = \frac{1}{2}m\omega^2A^2\)",
    r"\(x = \frac{\pm A}{\sqrt{2}}\)"))

q(2, "Laws of Motion",
  p(r"A modern grand &ndash; prix racing car of mass m is travelling on a flat track in a circular arc of radius R with a speed v. If the coefficient of static friction between the tyres and the track is \(\mu_s\), then the magnitude of negative lift \(F_L\), acting downwards on the car is (Assume forces on the four tyres are identical and g = acceleration due to gravity",
    img(2, 2, (410, 990, 620, 1240), "a car's circular track seen from above: two concentric arcs of radius R about a centre, with the velocity v drawn tangentially along the arc")),
  opts(r"\(m\left(g - \frac{v^2}{\mu_s R}\right)\)", r"\(-m\left(g + \frac{v^2}{\mu_s R}\right)\)",
       r"\(m\left(\frac{v^2}{\mu_s R} + g\right)\)", r"\(m\left(\frac{v^2}{\mu_s R} - g\right)\)"),
  ["D"],
  p(r"\(\frac{mv^2}{r} = \mu_s N \Rightarrow N = \frac{mv^2}{\mu_s R}\)",
    r"\(mg + F = N\) ; \(F = N - mg\) ; \(F = \frac{mv^2}{\mu_s R} - mg\)"))

at(3)

q(3, "Current Electricity",
  p(r"A current of 10 A exist in a wire of crossectional area of 5 mm<sup>2</sup> with a drift velocity of \(2 \times 10^{-3}\) ms<sup>&minus;1</sup>. The number of free electrons in each cubic meter of the wire is"),
  opts(r"\(625 \times 10^{25}\)", r"\(2 \times 10^{25}\)", r"\(2 \times 10^{6}\)", r"\(\times 10^{23}\)"),
  ["A"],
  p(r"\(I = n e A V_d\)",
    r"\(n = \frac{I}{eAV_d} = \frac{10}{1.6\times10^{-19} \times 5\times10^{-6} \times 2\times10^{-3}} = 625 \times 10^{25}\)"),
  key="Verified on review (Resonance: option 2)",
  note="Resonance's key is option 2, but n = I/(eAv_d) = 10/(1.6 x 10^-19 x 5 x 10^-6 x 2 x 10^-3) = 6.25 x 10^27 = 625 x 10^25, option 1, as its own working shows. Option 4 is printed without a coefficient in the source.")

q(4, "System of Particles and Rotational Motion",
  p(r"A mass M hangs on a massless rod of length l which rotates at a constant angular frequency. The mass M moves with steady speed in a circular path of constant radius. Assume that the system is in steady circular motion with constant angular velocity \(\omega\). The angular momentum of M about point A is \(L_A\) which lies in the positive z direction and the angular momentum of M about point B is \(L_B\). The correct statement for this system is",
    img(4, 3, (510, 725, 710, 995), "a mass M on a rod of length l hanging from point B on the vertical z axis, which rotates with angular velocity omega; the rod makes angle alpha with the vertical line from B down to point A, and M moves on a dashed horizontal circle of radius r centred at A")),
  opts(r"\(L_A\) is constant, both in magnitude and direction", r"\(L_B\) is constant in direction with varying magnitude",
       r"\(L_A\) and \(L_B\) are both constant magnitude and direction", r"\(L_B\) is constant, both in magnitude and direction"),
  ["A"],
  p("Direction and magnitude of angular momentum about A remains same but about B only magnitude of angular momentum remain same but not direction."))

at(4)

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output of the given combination gates represents :",
    img(5, 4, (320, 185, 810, 285), "a logic circuit: inputs A and B each feed a separate NAND-type gate, the two outputs feed a third gate, whose output goes to a fourth gate giving Y")),
  opts("XOR Gate", "NAND Gate", "NOR Gate", "AND Gate"),
  ["B"],
  p(img(5, 4, (320, 395, 840, 610), "the same gate network redrawn with the gate symbols as OR gates with inverted outputs (NOR gates): the two inputs go to two NOR gates, their outputs to a third NOR gate, then to a fourth NOR gate")))

q(6, "Motion in a Straight Line",
  p(r"A car accelerates from rest at a constant rate \(\alpha\) for some time after which it decelerates at a constant rate \(\beta\) to come to rest. If the total time elapsed is t seconds, the total distance travelled is"),
  opts(r"\(\frac{2\alpha\beta}{(\alpha+\beta)}t^2\)", r"\(\frac{\alpha\beta}{2(\alpha+\beta)}t^2\)",
       r"\(\frac{\alpha\beta}{4(\alpha+\beta)}t^2\)", r"\(\frac{4\alpha\beta}{(\alpha+\beta)}t^2\)"),
  ["B"],
  p(img(6, 4, (570, 840, 870, 1040), "a velocity-time graph: a triangle rising with slope alpha over time t1 to the peak speed V0, then falling with slope beta over time t2 back to zero"),
    r"\(V_0 = \alpha t_1 = \beta t_2\).",
    r"\(t = t_1 + t_2\)",
    r"\(t = \frac{V_0}{\alpha} + \frac{V_0}{\beta}\)",
    r"\(V_0 = \left(\frac{\alpha\beta}{\alpha+\beta}\right)t\)",
    r"\(S_1 + S_2 = S\) = Area of V&ndash;t curve",
    r"\(= \frac{1}{2}(t)V_0\)",
    r"\(= \frac{1}{2}(t)\left(\frac{\alpha\beta}{\alpha+\beta}\right)t\)",
    r"\(= \frac{1}{2}\left(\frac{\alpha\beta}{\alpha+\beta}\right)t^2\)"))

at(5)

q(7, "Atoms",
  p("Which level of the single ionized carbon has the same energy as the ground state energy of hydrogen atom ?"),
  opts("6", "1", "4", "8"),
  ["A"],
  p(r"Energy is given by \(E_n = -13.6\,\frac{z^2}{n^2}\) eV"))

q(8, "Kinetic Theory",
  p(r"A polyatomic ideal gas has 24 vibrational modes. What is the value of \(\gamma\) ?"),
  opts("10.3", "1.03", "1.30", "1.37"),
  ["B"],
  p(r"\(\gamma = 1 + \frac{2}{f}\)",
    "Each vibrational mode contributes 2 degrees of freedom (kinetic and potential energy).",
    r"f = 3(rotational) + 3(translational) + \(2 \times 24\)(vibrational)",
    "f = 54",
    r"\(\gamma = 1 + \frac{2}{54} = \frac{28}{27} \approx 1.037 \approx 1.03\)"),
  key="Verified on review (printed key: option 2)",
  note="The printed working counted each vibrational mode once (f = 30, gamma = 1.067, no option). Each vibrational mode contributes 2 to f, so f = 3 + 3 + 48 = 54 and gamma = 1 + 2/54 = 1.037, option 2; the working was corrected.")

q(9, "Atoms",
  p(r"If an electron is moving in the n<sup>th</sup> orbit of the hydrogen atom, then its velocity (\(v_n\)) for the n<sup>th</sup> orbit is given as"),
  opts(r"\(v_n \propto \frac{1}{n}\)", r"\(v_n \propto n\)", r"\(v_n \propto \frac{1}{n^2}\)", r"\(v_n \propto n^2\)"),
  ["A"],
  p(r"\(v \propto z/n\)"))

q(10, "Ray Optics and Optical Instruments",
  p(r"The thickness at the centre of a plano convex lens is 3 mm and the diameter is 6 cm. If the speed of light in the material of the lens is \(2 \times 10^8\) ms<sup>&minus;1</sup>. The focal length of the lens is _________ ."),
  opts("1.5 cm", "30 cm", "0.30 cm", "15 cm"),
  ["B"],
  p(img(10, 5, (595, 950, 880, 1230), "a plano-convex lens of centre thickness t and radius r, with dotted lines to the centre of curvature at distance R"),
    r"\(n = \frac{c}{v}\)",
    r"\(n = \frac{3\times10^8}{2\times10^8}\)",
    r"\(n = 1.5\)",
    r"\(R^2 = (R - t)^2 + r^2\)",
    r"\(R^2 = R^2 - 2tR - t^{2+}r^2\)",
    r"\(R = \frac{r^2 - t^2}{2t} = \frac{3^2 - (0.31)^2}{2 \times 0.3}\)",
    r"\(R = 15\) cm",
    r"\(\frac{1}{f} = (n-1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{f} = (1.5 - 1)\left(\frac{1}{15}\right)\)",
    r"\(f = 30\) cm"),
  note="The working has typos (t^{2+} r^2 for -t^2 + r^2, and 0.31 for 0.3), which do not change the answer.")

at(6)

q(11, "Experimental Skills",
  p("The vernier scale used for measurement has a positive zero error of 0.2 mm. If while taking a measurement it was noted that '0' on the vernier scale lies between 8.5 cm and 8.6 cm, vernier coincidence is 6, then the correct value of measurement is ___________ cm."),
  opts("8.58 cm", "8.54 cm", "8.56 cm", "8.36 cm"),
  ["B"],
  p(r"Actual reading = Main scale reading + vernier scale reading \(\times\) least count &minus; zero error",
    r"\(= 8.5 + 0.01 \times 6 - 0.02 \Rightarrow 8.54\)"))

q(12, "Work, Energy and Power",
  p(r"A boy is rolling a 0.5 kg ball on the frictionless floor with the speed of 20 ms<sup>&minus;1</sup>. The ball gets deflected by an obstacle on the way. After deflection it moves with 5% of its initial kinetic energy. What is the speed of the ball now ?"),
  opts(r"4.47 ms<sup>&minus;1</sup>", r"19.0 ms<sup>&minus;1</sup>", r"1.00 ms<sup>&minus;1</sup>", r"14.41 ms<sup>&minus;1</sup>"),
  ["A"],
  p(r"\(KE_{final} \Rightarrow \eta\frac{1}{2}mv^2 = \frac{5}{100} \times \frac{1}{2}m \times (20)^2\)",
    r"\(v = \sqrt{20} = 2\sqrt{5} = 4.47\) m/s"))

q(13, "System of Particles and Rotational Motion",
  p(r"A triangular plate is shown. A force \(\vec{F} = 4\hat{i} - 3\hat{j}\) is applied at point P. The torque at point P with respect to point O and Q are",
    img(13, 6, (470, 790, 720, 1000), "an equilateral triangle O P Q with O at the origin and Q on the x axis, sides 10 cm, base angles 60 degrees, with the force F drawn at the apex P")),
  opts(r"\(15 - 20\sqrt{3}\), \(15 + 20\sqrt{3}\)", r"\(15 + 20\sqrt{3}\), \(15 - 20\sqrt{3}\)",
       r"\(-15 - 20\sqrt{3}\), \(15 - 20\sqrt{3}\)", r"\(-15 + 20\sqrt{3}\), \(15 + 20\sqrt{3}\)"),
  ["C"],
  p(img(13, 7, (480, 165, 790, 415), "the triangle redrawn with one base vertex at (0, 0), the other at (10, 0) and the apex P at (5, 5 root 3), with the force F = 4i - 3j at P"),
    r"\(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"\(\vec{\tau}_Q = (5\hat{i} + 5\sqrt{3}\hat{j}) \times (4\hat{i} - 3\hat{j})\) ; \(\vec{\tau}_Q = (-15 - 20\sqrt{3})\hat{k}\) ; \(\vec{\tau}_R = (-5\hat{i} + 5\sqrt{3}\hat{j}) \times (4\hat{i} - 3\hat{j})\) ; \(\vec{\tau}_R = (15 - 20\sqrt{3})\hat{k}\)"),
  note="The working labels the base vertices Q (origin) and R, while the question calls them O and Q.")

at(7)

q(14, "Mechanical Properties of Fluids",
  p(r"When two soap bubbles of radii a and b (b &gt; a) coalesce, the radius of curvature of common surface is"),
  opts(r"\(\frac{ab}{a+b}\)", r"\(\frac{a+b}{ab}\)", r"\(\frac{a-b}{ab}\)", r"\(\frac{ab}{b-a}\)"),
  ["D"],
  p(r"\(\frac{4T}{a} = \frac{4T}{R} + \frac{4T}{b}\) ; \(\frac{1}{R} = \frac{1}{a} - \frac{1}{b}\) ; \(R = \frac{ba}{b-a}\)"))

q(15, "Alternating Current",
  p(r"An AC current is given by \(I = I_1\sin\omega t + I_2\cos\omega t\). A hot wire ammeter will give a reading"),
  opts(r"\(\frac{I_1 + I_2}{2\sqrt{2}}\)", r"\(\frac{I_1 + I_2}{\sqrt{2}}\)",
       r"\(\frac{\sqrt{I_1^2 - I_2^2}}{\sqrt{2}}\)", r"\(\frac{\sqrt{I_1^2 + I_2^2}}{\sqrt{2}}\)"),
  ["D"],
  p("Ammeter will read rms value",
    r"\(i = \sqrt{I_1^2 + I_2^2}\left(\frac{I_1}{\sqrt{I_1^2 + I_2^2}}\sin\omega t + \frac{I_2}{\sqrt{I_1^2 + I_2^2}}\cos\omega t\right)\)",
    r"\(i = \sqrt{I_1^2 + I_2^2}\,(\cos\phi\sin\omega t + \sin\phi\cos\omega t)\)",
    r"\(i = \sqrt{I_1^2 + I_2^2}\,\sin(\omega t + \phi)\) &nbsp; \(\tan\phi = \frac{I_2}{I_1}\)",
    r"\(I_{rms} = \frac{I_0}{\sqrt{2}} = \sqrt{\frac{I_1^2 + I_2^2}{2}}\)"))

at(8)

q(16, "Thermodynamics",
  p("A Carnot's engine working between 400 K and 800 K has a work output of 1200 J per cycle. The amount of heat energy supplied to the engine from the source in each cycle is"),
  opts("1800 J", "2400 J", "3200 J", "1600 J"),
  ["B"],
  p(r"\(\frac{W}{Q_{in}} = 1 - \frac{T_2}{T_1} = 1 - \frac{1}{2} = \frac{1}{2}\)",
    r"\(\frac{1200}{Q_{in}} = \frac{1}{2}\)",
    r"\(Q_{in} = 2400\) J"))

q(17, "Kinetic Theory",
  p(r"Two ideal polyatomic gases at temperatures \(T_1\) and \(T_2\) are mixed so that there is no loss of energy. If \(F_1\) and \(F_2\), \(m_1\) and \(m_2\), \(n_1\) and \(n_2\) be the degrees of freedom, masses number of molecules of the first and second gas respectively, the temperature of mixture of these two gases is"),
  opts(r"\(\frac{n_1F_1T_1 + n_2F_2T_2}{n_1 + n_2}\)", r"\(\frac{n_1F_1T_1 + n_2F_2T_2}{F_1 + F_2}\)",
       r"\(\frac{n_1F_1T_1 + n_2F_2T_2}{n_1F_1 + n_2F_2}\)", r"\(\frac{n_1T_1 + n_2T_2}{n_1 + n_2}\)"),
  ["C"],
  p(r"\(\Delta U = 0\)",
    r"\(\frac{f_1}{2}n_1R(T_1 - T) + \frac{f_2}{2}n_2R(T_2 - T) = 0 \Rightarrow T = \frac{\frac{f_1}{2}n_1RT_1 + \frac{f_2}{2}n_2RT_2}{\frac{f_1}{2}n_1R + \frac{f_2}{2}n_2R}\)",
    r"\(T = \frac{f_1n_1T_1 + f_2n_2T_2}{n_1f_1 + n_2f_2}\)"))

q(18, "Thermal Properties of Matter",
  p(r"Two identical metal wires of thermal conductivities \(K_1\) and \(K_2\) respectively are connected in series. The effective thermal conductivity of the combination is"),
  opts(r"\(\frac{K_1 + K_2}{K_1K_2}\)", r"\(\frac{K_1 + K_2}{2K_1K_2}\)", r"\(\frac{K_1K_2}{K_1 + K_2}\)", r"\(\frac{2K_1K_2}{K_1 + K_2}\)"),
  ["D"],
  p(img(18, 9, (170, 120, 700, 370), "two identical slabs of length l with conductivities K1 and K2 in series between temperatures T1 and T2 with the junction at temperature T, shown as equivalent to one slab of length 2l and conductivity K; heat flows through area A at rate dQ/dt"),
    r"\(\frac{dQ}{dt} = \frac{K_1A(T_1 - T)}{\ell} \Rightarrow T_1 - T = \left(\frac{dQ}{dt}\right)\frac{\ell}{K_1A}\) &nbsp;....(1)",
    r"\(\frac{dQ}{dt} = \frac{K_2A(T - T_2)}{\ell} \Rightarrow T - T_2 = \left(\frac{dQ}{dt}\right)\frac{\ell}{K_2A}\) &nbsp;....(2)",
    r"\(\frac{dQ}{dt} = \frac{KA(T_1 - T_2)}{2\ell} \Rightarrow T_1 - T_2 = \left(\frac{dQ}{dt}\right)\frac{2\ell}{KA}\) &nbsp;....(3)",
    "From Equation (1) + (2) = (3)",
    r"\(\left(\frac{dQ}{dt}\right)\frac{\ell}{K_1A} + \left(\frac{dQ}{dt}\right)\frac{\ell}{K_2A} = \left(\frac{dQ}{dt}\right)\frac{2\ell}{KA}\)",
    r"\(\frac{2}{K} = \frac{1}{K_1} + \frac{1}{K_2}\)",
    r"\(K = \frac{2K_1K_2}{K_1 + K_2}\)"))

at(9)

q(19, "Magnetism and Matter",
  p(r"A solenoid of 1000 turns per metre has a core with relative permeability 500. Isolated windings of the solenoid carry an electric current of 5 A. The magnitude flux density produced by the solenoids is : (permeability of free space = \(4\pi \times 10^{-7}\) H/m)"),
  opts(r"\(10^{-4}\,\pi\) T", r"\(\pi\) T", r"\(\frac{\pi}{5}\) T", r"\(2 \times 10^{-3}\,\pi\) T"),
  ["B"],
  p(r"\(B = \mu_r\mu_0 N I\)",
    r"\(= 500 \times 4\pi \times 10^{-7} \times 10^3 \times 5 = \pi\)"))

q(20, "Dual Nature of Radiation and Matter",
  p(r"An electrons of mass m and a photon have same energy E. The ratio of wavelength of electron to that of photon is (c being the velocity of light)"),
  opts(r"\(\frac{1}{c}\left(\frac{2m}{E}\right)^{1/2}\)", r"\(\frac{1}{c}\left(\frac{E}{2m}\right)^{1/2}\)",
       r"\(\left(\frac{E}{2m}\right)^{1/2}\)", r"\(c(2mE)^{1/2}\)"),
  ["B"],
  p(r"\(E_e = E_P = E\)",
    r"\(\frac{\lambda_e}{\lambda_P} = \frac{\frac{h}{\sqrt{2mE}}}{\frac{hc}{E}} = \frac{1}{c}\sqrt{\frac{E}{2m}}\)"))

at(10)


q(21, "Gravitation",
  p("The radius in kilometre to which the present radius of earth (R = 6400 km) to be compressed so that the escape velocity is increased 10 times is ____________ ."),
  [], {"value": 64, "tolerance": 0},
  p(r"Escape velocity \(= \sqrt{\frac{2GM}{R}}\)",
    "As mass remains same",
    r"\(\frac{V_e'}{V_e} = \sqrt{\frac{R_e}{R_e'}} \Rightarrow \frac{10V/e}{V/e} = \sqrt{\frac{6400}{R_e'}} \Rightarrow R_e = 64\) km"),
  note="Printed as question 1 of the numerical-value section (which restarts at 1); numbered 21 here so it does not clash with single-choice Q1.")

q(22, "System of Particles and Rotational Motion",
  p("The following bodies", "(1) a ring", "(2) a disc", "(3) a solid cylinder", "(4) a solid sphere",
    "Of same mass 'm' and radius 'R' are allowed to roll without slipping simultaneously from the top of the inclined plane. The body which will reach first at the bottom of the inclined plane is __________ .",
    "[Mark the body as per their respectively numbering given in the questions]",
    img(22, 10, (510, 1070, 690, 1225), "an inclined plane at angle theta with the body at the top, length S along the slope and vertical height h")),
  [], {"value": 4, "tolerance": 0},
  p("Acceleration in pure rolling on an inclined plane is given by",
    r"\(a = \frac{g\sin\theta}{1 + \frac{K^2}{R^2}}\)",
    r"Solid sphere has minimum value of \(\frac{K^2}{R^2}\) so maximum value of acceleration will be for solid sphere.",
    "Hence it will take minimum time to reach the bottom"),
  note="Printed as question 2 of the numerical-value section; numbered 22 here (see Q21).")

at(11)

q(23, "Oscillations",
  p(r"Consider two identical each of spring constant k and negligible mass compressed to the mass M as shown. Figure-1 show one of them and Figure-2 shows their series combination. The ratio of time period of oscillation of the two SHM is \(\frac{T_b}{T_a} = \sqrt{x}\), where value of x is ___ (Round off to the Nearest integer)",
    img(23, 11, (485, 510, 705, 800), "Fig 1: one spring hanging from the ceiling with a mass M on it (period Ta). Fig 2: two identical springs in series hanging from the ceiling with a mass M at the bottom (period Tb)")),
  [], {"value": 2, "tolerance": 0},
  p(r"\(T_A = 2\pi\sqrt{\frac{m}{k}}\)",
    r"\(T_B = 2\pi\sqrt{\frac{m}{k_{eq}}} = 2\pi\sqrt{\frac{m}{k/2}} = 2\pi\sqrt{\frac{2m}{k}}\)",
    r"\(\frac{T_B}{T_A} = \sqrt{2}\)"),
  note="Printed as question 3 of the numerical-value section; numbered 23 here (see Q21).")

q(24, "Electrostatic Potential and Capacitance",
  p(r"Four identical rectangular plates with length, l = 2 cm and breadth, \(b = \frac{3}{2}\) cm are arranged as shown in figure. The equivalent capacitance between A and C is \(\frac{x\varepsilon_0}{d}\). The value of x is ____ . (Round off to the Nearest Integer)",
    img(24, 11, (528, 1198, 675, 1365), "four parallel vertical plates A, B, C, D in a row, with plates B and C joined by a horizontal line at the top to the same terminal, and equal gaps d between neighbouring plates")),
  [], {"value": 2, "tolerance": 0},
  p(img(24, 12, (170, 145, 610, 315), "the equivalent circuit: a capacitor C between A and B, then two capacitors C in parallel between B and the terminal C"),
    r"\(C_{eq} = \frac{2c \times c}{2c + c} = \frac{2c}{3}\)",
    r"\(C_{AC} = \frac{2}{3} \times \frac{A\varepsilon_0}{d} = \frac{2}{3} \times \frac{3}{2} \times 2\frac{\varepsilon_0}{d} = 2\frac{\varepsilon_0}{d}\)",
    "Ans. x = 2"),
  note="Printed as question 4 of the numerical-value section; numbered 24 here (see Q21).")

at(12)

q(25, "Electrostatic Potential and Capacitance",
  p("A parallel plate capacitor whose capacitance C is 14 pF is charged by a battery to a potential difference V = 12 V between its plates. The charging battery is now disconnected and a porcelain plate with k = 7 is inserted between the plates, then the plate would oscillate back and forth between the plates with a constant mechanical energy of _______ pJ. (Assume no friction)"),
  [], {"value": 864, "tolerance": 0},
  p(r"\(U_i = \frac{1}{2}CV^2 \Rightarrow \frac{1}{2} \times 14 \times 12 \times 12\) pJ = 1008 pJ",
    r"\(U_f = \frac{Q^2}{2 \times 7C} \Rightarrow \frac{1008}{7}\) pJ \(\Rightarrow\) 144 pJ",
    r"Mechanical energy = \(\Delta U\) = 1008 &minus; 144 = 864 pJ"),
  note="Printed as question 5 of the numerical-value section; numbered 25 here (see Q21).")

q(26, "System of Particles and Rotational Motion",
  p("The angular speed of truck wheel is increased from 900 rpm to 2460 rpm in 26 seconds. The number of revolutions by the truck engine during this time is _______ ."),
  [], {"value": 728, "tolerance": 0},
  p(r"\(\left(\frac{\omega_0 + \omega_f}{2}\right)t\)",
    r"\(= \frac{900 + 2460}{2} \times \frac{26}{60} = 728\)"),
  note="Printed as question 6 of the numerical-value section; numbered 26 here (see Q21).")

q(27, "Electromagnetic Waves",
  p(r"If \(2.5 \times 10^{-6}\) N average force is exerted by a light wave on a non-reflecting surface of 30 cm<sup>2</sup> area during 40 minutes of time span, the energy flux of light just before it falls on the surface is _______ W/cm<sup>2</sup>. (Round off to the Nearest Integer) (Assume complete absorption and normal incidence condition's are there)"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(F = \frac{IA}{C}\)",
    r"\(F = \frac{P}{C}\)",
    r"\(2.5 \times 10^{-6} = \frac{P}{3\times10^8}\)",
    r"\(7.5 \times 10^2 = P\)",
    r"Energy flux \(= \frac{P}{A} \Rightarrow \frac{7.5\times10^2}{30} \Rightarrow 25\)"),
  note="Printed as question 7 of the numerical-value section; numbered 27 here (see Q21).")

at(13)

q(28, "Electromagnetic Waves",
  p(r"For VHF signal broadcasting, ____________ km<sup>2</sup> of maximum services area will be covered by an antenna tower of height 30 m, if the receiving antenna is placed at ground. Let radius of the earth be 6400 km. (Round off to the Nearest Integer) (Take \(\pi\) as 3.14)"),
  [], {"value": 1206, "tolerance": 0},
  p(r"Area \(= 2\pi Rh\)",
    r"\(= 2\pi\,(6400) \times \frac{30}{1000}\)",
    r"\(= 2\pi \times 192 = 384\,\pi\) km<sup>2</sup> = 1206 km<sup>2</sup>"),
  note="Printed as question 8 of the numerical-value section; numbered 28 here (see Q21).")

q(29, "Current Electricity",
  p("The equivalent resistance of series combination of two resistor is 's'. When they are connected in parallel, the equivalent resistance is 'P'. If s = np, then the minimum value for n is ____________. (Round off to the Nearest Integer)"),
  [], {"value": 4, "tolerance": 0},
  p("S = nP",
    r"\(R_1 + R_2 = \frac{nR_1R_2}{R_1 + R_2}\)",
    r"\(R_1^2 + R_2^2 + 2R_1R_2 - nR_1R_2 = 0\)",
    r"\(R_1^2 + R_1(2R_2 - nR_2) + R_2^2 = 0\)",
    r"\(D \ge 0\)",
    r"\((2R_2 - nR_2)^2 - 4R_2^2 \ge 0\)",
    r"\((2 - n)^2 - 4 \ge 0\)",
    r"\((2 - n)^2 \le 4\)",
    r"\(2 - n \le \pm 2\)",
    r"\(n \ge 4\)"),
  note="Printed as question 9 of the numerical-value section; numbered 29 here (see Q21). The working's step \"(2 - n)^2 <= 4\" is printed with the inequality the wrong way round (it should be >= 4); the answer 4 is unaffected.")

at(14)

q(30, "Laws of Motion",
  p(r"Two block (m = 0.5 kg and M 4.5 kg) are arranged on a horizontal frictionless table as shown in figure. The coefficient of static friction between the two blocks is \(\frac{3}{7}\). Then the maximum horizontal force that can be applied on the larger block so that the block move together is ________ N. (Round off to the Nearest integer) [Take g as 9.8 ms<sup>&minus;1</sup>]",
    img(30, 14, (500, 285, 695, 362), "a small block m resting on a larger block M on a horizontal frictionless table, with a horizontal force F applied to the larger block M")),
  [], {"value": 21, "tolerance": 0},
  p(r"Maximum acceleration of 0.5 kg block is \(= \frac{f}{m} = \frac{3}{7} \times \frac{0.5 \times g}{0.5} = \frac{3}{7} \times 9.8\)",
    r"\(F_{max} = (m + M)\,a_{max} = 5 \times 3/7 \times 9.8 = 21\) N"),
  note="Printed as question 10 of the numerical-value section; numbered 30 here (see Q21).")

paper.save()
