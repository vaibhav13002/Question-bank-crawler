"""17 Mar 2021 Shift 2, Physics, from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number {n})."

at(2)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which one of the following will be the output of the given circuit?",
    img(1, 2, (372, 372, 820, 486), "a logic circuit with inputs A and B: A and B feed an AND gate whose output goes through a NOT gate, A and B also feed an OR gate, and the NOT output and the OR output feed a final AND gate with output Y")),
  opts("NAND Gate", "XOR Gate", "NOR Gate", "AND Gate"),
  ["B"],
  p(img(1, 2, (170, 590, 880, 830), "the same circuit with the outputs labelled: the AND gate gives A.B, the NOT gate gives the complement of A.B, the OR gate gives A+B, and the last AND gate gives (A+B).(complement of A.B)"),
    r"\((A+B)\cdot\overline{(A\cdot B)} = (A+B)\cdot(\overline{A}+\overline{B})\)",
    r"\(= A\cdot\overline{A} + B\cdot\overline{A} + A\cdot\overline{B} + B\cdot\overline{B}\)",
    r"\(= \overline{A}\cdot B + A\cdot\overline{B} = \) XOR"))

q(2, "Electromagnetic Waves",
  p(r"A carrier signal \(C(t) = 25\sin(2.512\times10^{10}t)\) is amplitude modulated by a message signal \(m(t) = 5\sin(1.57\times10^{8}t)\) and transmitted through an antenna. What will be bandwidth of the modulated signal ?"),
  opts("01 GHz", "8 GHz", "1987.5 MHz", "50 MHz"),
  ["D"],
  p(r"\(C = 25\sin(2.5\times10^{10}\,t)\)",
    r"\(m = 5\sin(1.56\times10^{8}\,t)\)",
    r"\(= 2f_m\)",
    r"\(= \frac{2\times1.56\times100}{2\pi}\) MHz \(\approx 50\) MHz"))

at(3)

q(3, "Motion in a Straight Line",
  p(r"The velocity of a particle is \(v = v_0 + gt + Ft^2\). Its position is \(x = 0\) ; then its displacement after time \((t = t)\) is :"),
  opts(r"\(v_0 + \frac{g}{2} + F\)", r"\(v_0 + 2g + 3F\)", r"\(v_0 + g + F\)", r"\(v_0 + \frac{g}{2} + \frac{F}{3}\)"),
  ["D"],
  p(r"\(v = v_0 + gt + Ft^2\)",
    r"\(\frac{ds}{dt} = v_0 + gt + Ft^2\)",
    r"\(\int_0^s ds = \int_0^t (v_0 + gt + Ft^2)\,dt\)",
    r"\(S = v_0 + \frac{g}{2} + \frac{F}{3}\)"))

q(4, "Thermodynamics",
  p("Which one is the correct option for the two different thermodynamics processes ?",
    img(4, 3, (165, 595, 790, 965), "four graphs (a) to (d) of an adiabatic and an isothermal process: (a) P against V, a falling curve labelled isothermal and a vertical line labelled adiabatic; (b) P against T, a rising curve labelled adiabatic crossing a horizontal line labelled isothermal; (c) V against T, a falling curve labelled adiabatic and a vertical line labelled isothermal; (d) P against T, a rising curve labelled adiabatic and a vertical line labelled isothermal")),
  opts("(c) and (d)", "(b) and (c)", "(c) and (a)", "(a) only"),
  ["A"],
  None)

q(5, "Kinetic Theory",
  p(r"If one mole of the polyatomic gas is having two vibrational mode and \(\beta\) is the ratio of molar specific heats for polyatomic gas \(\left(\beta = \frac{C_p}{C_v}\right)\) then the value of \(\beta\) is :"),
  opts("1.35", "1.25", "1.2", "1.02"),
  ["C"],
  p(r"\(f = 3\)(translational) \(+ 3\)(rotational) \(+ 2\times2\)(vibrational)",
    r"\(f = 10\)",
    r"\(\beta = 1 + \frac{2}{f} = 1 + \frac{2}{10}\)",
    r"\(\beta = \frac{12}{10} = 1.20\)"))

at(4)

q(6, "Current Electricity",
  p(r"Two cells of emf \(2E\) and \(E\) with internal resistance \(r_1\) and \(r_2\) respectively are connected in series to an external resistor \(R\) (see figure). The value of \(R\), at which the potential difference across the terminals of the first cell becomes zero is",
    img(6, 4, (475, 255, 716, 420), "a series loop containing a cell of emf 2E, a cell of emf E and a resistor R")),
  opts(r"\(\frac{r_1}{2} - r_2\)", r"\(\frac{r_1}{2} + r_2\)", r"\(r_1 + r_2\)", r"\(r_1 - r_2\)"),
  ["A"],
  p(r"\(\frac{2\varepsilon}{r_1} = \frac{\varepsilon}{R + r_2}\)",
    r"\(2R + 2r_2 = r_1\)",
    r"\(R = \frac{r_1 - 2r_2}{2} = \frac{r_1}{2} - r_2\)"))

q(7, "Waves",
  p(r"A sound wave of frequency 245 Hz travels with the speed of 300 ms<sup>&minus;1</sup> along the positive x axis. Each point of the wave moves to and fro through a total distance of 6 cm. What will be the mathematical expression of this travelling wave?"),
  opts(r"\(Y(x,t) = 0.06\,[\sin 0.8x - (0.5\times10^3)t]\)", r"\(Y(x,t) = 0.06\,[\sin 5.1x - (0.5\times10^3)t]\)",
       r"\(Y(x,t) = 0.03\,[\sin 5.1x - (0.2\times10^3)t]\)", r"\(Y(x,t) = 0.03\,[\sin 5.1x - (1.5\times10^3)t]\)"),
  ["D"],
  p(r"\(2A = 6\) cm",
    r"\(A = 3\) cm",
    r"\(\omega = 2\pi f = 2\pi\times245\) rad/s \(= 490\pi = 1.53\times10^3\)",
    r"\(K = \frac{\omega}{V} = \frac{1.53\times10^3}{300} \Rightarrow 5.1\)"))

q(8, "Atoms",
  p("The atomic hydrogen emits a line spectrum consisting of various series. Which series of hydrogen atomic spectra is lying in the visible region ?"),
  opts("Lyman series", "Brackett series", "Paschen series", "Balmer series"),
  ["D"],
  None)

at(5)

q(9, "Moving Charges and Magnetism",
  p("A hairpin like shapes as shown in figure is made by bending a long current carrying wire. What is the magnitude of a magnetic field at point P which lies on the centre of the semicircle ?",
    img(9, 5, (510, 215, 690, 300), "a hairpin: two parallel horizontal straight wires carrying current I in opposite directions, joined at the right by a semicircle of radius r whose centre is the point P")),
  opts(r"\(\frac{\mu_0 I}{4\pi r}(2+\pi)\)", r"\(\frac{\mu_0 I}{4\pi r}(2-\pi)\)", r"\(\frac{\mu_0 I}{2\pi r}(2+\pi)\)", r"\(\frac{\mu_0 I}{2\pi r}(2-\pi)\)"),
  ["A"],
  p(r"\(B = B_{wire} + B_{half\ ring} = \frac{\mu_0 I}{2\pi r} + \frac{\mu_0 I}{4r}\)"))

q(10, "Work, Energy and Power",
  p(r"Two identical blocks A and B each of mass \(m\) resting on the smooth horizontal floor are connected by a light spring of natural length \(L\) and spring constant \(K\). A third block C of mass \(m\) moving with a speed \(v\) along the line joining A and B collides with A. The maximum compression in the spring is",
    img(10, 5, (170, 670, 710, 745), "three blocks of mass m on a floor: C moving right toward A, and A joined to B by a spring")),
  opts(r"\(v\sqrt{\frac{m}{2K}}\)", r"\(\sqrt{\frac{mv}{K}}\)", r"\(\sqrt{\frac{mv}{2K}}\)", r"\(\sqrt{\frac{m}{2K}}\)"),
  ["A"],
  p("In elastic collision of same mass particles interchange their velocity. So block 1 will come in rest and block 2 move with same velocity v, just after the collision. At maximum compression block 2 and 3 will have common velocity \\(\\frac{v}{2}\\) (from linear momentum conservation)",
    "From energy conservation",
    r"\(\frac{1}{2}mv^2 = \frac{1}{2}(2m)\left(\frac{v}{2}\right)^2 + \frac{1}{2}kx^2\)",
    r"\(\frac{1}{2}mv^2 = kx^2\)",
    r"\(x = \sqrt{\frac{mv^2}{2k}}\)"))

at(6)

q(11, "System of Particles and Rotational Motion",
  p(r"A sphere of mass 2 kg and radius 0.5 m is rolling with an initial speed of 1 ms<sup>&minus;1</sup> goes up an inclined plane which makes an angle of 30&deg; with the horizontal plane, without slipping. How long will the sphere take to return to the starting point A?",
    img(11, 6, (388, 270, 618, 388), "an inclined plane rising to the right at 30 degrees to the horizontal, with the starting point A at its foot")),
  opts("0.60 s", "0.57 s", "0.52 s", "0.80 s"),
  ["B"],
  p(r"For solid sphere \(k = \sqrt{\frac{2}{5}}\,r\)",
    r"\(a = \frac{g\sin\theta}{1 + \frac{k^2}{r^2}} = \frac{g\times\frac{1}{2}}{1 + \frac{2}{5}} = \frac{25}{7}\)",
    r"\(S = ut + \frac{1}{2}at^2\)",
    r"\(0 = 1t - \frac{1}{2}\left(\frac{25}{7}\right)t^2\)",
    r"\(t = \frac{14}{25}\)"),
  note="The working uses g = 10 m/s² and gives 0.56 s; with g = 9.8 m/s² the time is 0.57 s, the option marked.")

q(12, "Alternating Current",
  p("Match List &ndash; I with List &ndash; II",
    r"<b>List &ndash; I</b>",
    r"(a) Phase difference between current and voltage in a purely resistive AC circuit",
    r"(b) Phase difference between current and voltage in a purely inductive AC circuit",
    r"(c) Phase difference between current and voltage in a pure capacitive AC circuit",
    r"(d) Phase difference between current and voltage in an LCR series circuit",
    r"<b>List &ndash; II</b>",
    r"(i) \(\frac{\pi}{2}\); current leads voltage",
    r"(ii) zero",
    r"(iii) \(\pi/2\); current lags voltage",
    r"(iv) \(\tan^{-1}\left(\frac{X_C - X_L}{R}\right)\)",
    "Choose the most appropriate answer from the options given below:"),
  opts("(a) &ndash; (ii), (b) &ndash; (iv), (c) &ndash; (iii), (d) &ndash; (i)", "(a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (i), (d) &ndash; (iv)",
       "(a) &ndash; (i), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (ii)", "(a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (i)"),
  ["B"],
  p("Purely resistive: current and voltage in phase, phase difference zero. Purely inductive: current lags voltage by \\(\\pi/2\\). Purely capacitive: current leads voltage by \\(\\pi/2\\). Series LCR: phase difference \\(\\tan^{-1}\\left(\\frac{X_C - X_L}{R}\\right)\\).",
    "So (a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (i), (d) &ndash; (iv)."),
  key="Verified on review (printed key: option 2)",
  note="The lists are jumbled in the PDF (circuit names run into List II, (b)'s circuit is missing and (c)'s entry is labelled (i) again with \"legs\"); they were reconstructed in the standard form. Resistive: zero, inductive: current lags by pi/2, capacitive: current leads by pi/2, LCR: tan^-1((XC - XL)/R), which is option 2, the printed key. A short solution was added.")

at(7)

q(13, "Current Electricity",
  p(r"The four arms of a Wheatstone bridge have resistances as shown in the figure. A galvanometer of 15 \(\Omega\) resistance is connected across BD. Calculate the current through the galvanometer when a potential differences of 10 V is maintained across AC.",
    img(13, 7, (515, 250, 678, 440), "a Wheatstone bridge ABCD with 100 ohm in arm AB, 10 ohm in arm BC, 60 ohm in arm AD, 5 ohm in arm DC, a galvanometer G between B and D, and a 10 V battery across A and C")),
  opts(r"2.44 \(\mu\)A", r"4.87 \(\mu\)A", "4.87 mA", "2.44 mA"),
  ["C"],
  p(img(13, 7, (170, 560, 460, 800), "the same bridge with node potentials: the top node B at V1, the bottom node D at V2, the 15 ohm galvanometer between them, the left node A at 10 V and the right node C at 0 V"),
    "From KCL",
    r"\(\frac{10 - V_1}{100} = \frac{V_1 - 0}{10} + \frac{V_1 - V_2}{15}\)",
    r"\(4V_1 - 15 = V_2\) &hellip;(1)",
    r"\(\frac{10 - V_2}{60} + \frac{V_1 - V_2}{15} = \frac{V_2 - 0}{5}\)",
    r"\(1020\,V_2 - 10 = 4V_1\) &hellip;(2)",
    "From (1) and (2)",
    r"\(V_2 = 0.865\) V",
    r"\(V_1 = 0.792\) V",
    r"Current \(= \frac{V_2 - V_1}{15} = 4.87\) mA"))

at(8)

q(14, "Alternating Current",
  p("What happens to the inductive reactance and the current in a purely inductive circuit if the frequency is halved ?"),
  opts("Both inductive reactance and current will be doubled", "Both, inductive reactance and current will be halved",
       "inductive reactance will be doubled and current will be halved", "inductive reactance will be halved and current will be doubled."),
  ["D"],
  p(r"\(X_L = \omega L\)",
    r"as \(\omega\) is made half",
    r"\(X_L\) becomes half",
    r"\(i = \frac{V}{X_L}\)",
    r"\(i\) becomes double"))

q(15, "Dual Nature of Radiation and Matter",
  p(r"Two identical photocathodes receive the light of frequencies \(f_1\) and \(f_2\) respectively. If the velocities of the photo &ndash; electrons coming out are \(v_1\) and \(v_2\) respectively then"),
  opts(r"\(v_1^2 + v_2^2 = \frac{2h}{m}[f_1 + f_2]\)", r"\(v_1 + v_2 = \left[\frac{2h}{m}(f_1 + f_2)\right]^{\frac{1}{2}}\)",
       r"\(v_1^2 - v_2^2 = \frac{2h}{m}[f_1 - f_2]\)", r"\(v_1 - v_2 = \left[\frac{2h}{m}(f_1 - f_2)\right]^{\frac{1}{2}}\)"),
  ["C"],
  p(r"\(\frac{1}{2}mV_2^2 = hf_2 - \phi\)",
    r"\(\frac{1}{2}m\left(V_2^2 - V_1^2\right) = h(f_2 - f_1)\)",
    r"\(V_2^2 - V_1^2 = \frac{2h(f_2 - f_1)}{m}\)"),
  key="Verified on review (printed key: option 3)",
  note="Option 3 is printed as v1^2 + v2^2 = (2h/m)[f1 - f2], which is impossible; it was restored to v1^2 - v2^2 = (2h/m)[f1 - f2], the relation the working derives (subtracting the two photoelectric equations), and is the printed key.")

at(9)

q(16, "Gravitation",
  p(r"A geostationary satellite is orbiting around an arbitrary planet 'P' at a height of 11R above the surface of 'P', R being the radius of 'P'. The time period of another satellite in hours at a height of 2R from the surface of 'P' is ................... 'P' has the time period of 24 hours."),
  opts("3", "5", r"\(\frac{6}{\sqrt{2}}\)", r"\(6\sqrt{2}\)"),
  ["A"],
  p("We know",
    r"\(T^2 \propto r^3\)",
    r"\(\left(\frac{T_{S_1}}{T_{S_2}}\right)^2 = \left(\frac{r_{S_1}}{r_{S_2}}\right)^3\)",
    r"\(\left(\frac{T_{S_1}}{24}\right)^2 = \left(\frac{3R}{12R}\right)^3\)",
    r"\(T_{S_1}^2 = \frac{1}{4^3}\times(24)^2\)",
    r"\(= \frac{24\times24}{4\times4\times4}\)",
    r"\(T_{S_1}^2 = 9\)",
    r"\(T_{S_1} = 3\) hrs"))

q(17, "Oscillations",
  p(r"A block of mass 1 kg attached to a spring, is made to oscillate with an initial amplitude of 12 cm. After 2 minutes the amplitude decreases to 6 cm. Determine the value of the damping constant for this motion. (take \(\ln 2 = 0.693\))"),
  opts(r"\(3.3\times10^2\) kg s<sup>&minus;1</sup>", r"\(0.69\times10^2\) kg s<sup>&minus;1</sup>", r"\(1.16\times10^2\) kg s<sup>&minus;1</sup>", r"\(5.7\times10^{-3}\) kg s<sup>&minus;1</sup>"),
  ["A", "B", "C", "D"],
  p(r"\(A = A_0 e^{-\frac{bt}{2m}}\)",
    r"\(6 = 12e^{-\frac{b\times120}{2\times1}}\)",
    r"\(\frac{1}{2} = e^{-60b}\)",
    r"\(\ln 2 = 60b\)",
    r"\(b = \frac{\ln 2}{60} = 1.16\times10^{-2}\) kg s<sup>&minus;1</sup>"),
  status="BONUS",
  note="The PDF gives the answer as \"Bonus\": the working gives b = 1.16 × 10⁻² kg s⁻¹, which is not among the options.")

at(10)

q(18, "Mechanical Properties of Solids",
  p(r"An object is located at 2 km beneath the surface of the water. If the fractional compression \(\frac{\Delta V}{V}\) is 1.36% the ratio of hydraulic stress to the corresponding hydraulic strain will be.......... [Given : density of water is 1000 kgm<sup>&minus;3</sup> and g = 9.8 ms<sup>&minus;2</sup> ]"),
  opts(r"\(2.26\times10^9\) Nm<sup>&minus;2</sup>", r"\(1.44\times10^7\) Nm<sup>&minus;2</sup>", r"\(1.96\times10^7\) Nm<sup>&minus;2</sup>", r"\(1.44\times10^9\) Nm<sup>&minus;2</sup>"),
  ["D"],
  p(r"Hy. Stress = pressure \(= \rho gh\)",
    r"\(= 10^3\times9.8\times2\times10^3\)",
    r"\(= 19.6\times10^6\) N/m<sup>2</sup>",
    r"Hy. strain \(= \Delta V/V = 1.36\)",
    r"So the ratio \(\frac{\text{hydraulic stress}}{\text{hydraulic strain}} = \frac{19.6\times10^8}{1.36}\)",
    r"\(= 1.44\times10^9\) N/m<sup>2</sup>"),
  note="The working is sloppy: it takes the strain as 1.36 (not 0.0136) and the stress as 19.6×10⁶ then 19.6×10⁸; the printed answer 1.44×10⁹ N/m² is correct.")

q(19, "Motion in a Straight Line",
  p(r"A rubber ball is released from a height of 5 m above the floor. It bounces back repeatedly, always rising to \(\frac{81}{100}\) of the height through which it falls. Find the average speed of the ball. (take g = 10 ms<sup>&minus;2</sup>)"),
  opts(r"3.50 ms<sup>&minus;1</sup>", r"2.0 ms<sup>&minus;1</sup>", r"2.50 ms<sup>&minus;1</sup>", r"3.0 ms<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(S = h + (e^2h + e^4h + \ldots)\times2\)",
    r"\(= h + 2e^2h\,\frac{1}{1 - e^2} = h\left[1 + \frac{2e^2}{1 - e^2}\right] = h\left(\frac{1 + e^2}{1 - e^2}\right)\)",
    r"\(t = \sqrt{\frac{2h}{g}} + 2\times\sqrt{\frac{2h}{g}}\,[1 + e + \ldots]\)",
    r"\(= \sqrt{\frac{2h}{g}}\left[1 + 2\times\frac{1}{1 - e}\right]\)",
    r"\(= \sqrt{\frac{2h}{g}}\left(\frac{1 + e}{1 - e}\right)\)",
    r"\(\langle V\rangle = \frac{h}{\sqrt{\frac{2h}{g}}}\left(\frac{1 + e^2}{1 - e^2}\right)\times\left(\frac{1 - e}{1 + e}\right)\)",
    r"\(= \sqrt{\frac{gh}{2}}\,\frac{1 + e^2}{(1 + e)^2} = \sqrt{\frac{10\times5}{2}}\;\frac{1 + \frac{81}{100}}{\left(1 + \sqrt{\frac{81}{100}}\right)^2} \approx 2.5\)"))

at(11)

q(20, "Oscillations",
  p(r"Two particles A and B of equal masses are suspended from two massless springs of spring constants \(K_1\) and \(K_2\) respectively. If the maximum velocities during oscillations are equal, the ratio of the amplitude of A and B is"),
  opts(r"\(\frac{K_2}{K_1}\)", r"\(\sqrt{\frac{K_1}{K_2}}\)", r"\(\frac{K_1}{K_2}\)", r"\(\sqrt{\frac{K_2}{K_1}}\)"),
  ["D"],
  p(r"\(A_1\omega_1 = A_2\omega_2\)",
    r"\(A_1/A_2 = \omega_2/\omega_1 = \sqrt{\frac{K_2}{K_1}}\)"))

q(21, "Electrostatic Potential and Capacitance",
  p(r"A 2\(\mu\)F capacitor \(C_1\) is first charged to a potential difference of 10 V using a battery. Then the battery is removed and the capacitor is connected to an uncharged capacitor \(C_2\) of 8 \(\mu\)F. The charge in \(C_2\) on equilibrium condition is .......\(\mu\)C. (Round off to the Nearest Integer)",
    img(21, 11, (316, 822, 614, 952), "a 10 V battery with switch S1 connected across a 2 microfarad capacitor C1, and a second switch S2 connecting C1 to an 8 microfarad capacitor C2")),
  [],
  {"value": 16, "tolerance": 0},
  p("Common potential",
    r"\(V = \frac{2\times10}{2 + 8} = 2\) Volt",
    "Final charge",
    r"\(q_{2\mu F} = CV = 2\times2 = 4\,\mu\)C",
    r"\(q_{8\mu F} = CV = 8\times2 = 16\,\mu\)C",
    r"Ans. \(= 16\,\mu\)C"),
  note=NUM_NOTE.format(n=1))

at(12)

q(22, "Laws of Motion",
  p(r"A body mass of 1 kg rests on a horizontal floor with which it has a coefficient of static friction \(\frac{1}{\sqrt{3}}\). It is desired to make the body move by applying the minimum possible force F N. The value of F will be ..........(Round off the Nearest Integer) [Take g = 10 ms<sup>&minus;2</sup>]"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\tan\phi = \frac{\mu_s N}{N} = \mu_s\)",
    r"\(\sin\phi = \frac{\mu_s}{\sqrt{\mu_s^2 + 1}}\)",
    "Block is in limiting equilibrium",
    img(22, 12, (655, 330, 945, 630), "free-body diagram of a block on a horizontal floor: weight mg downward, normal reaction N upward, friction muN to the left, the applied force F at angle theta above the horizontal to the right, and the resultant of N and muN making angle phi with N"),
    "Lami's theorem",
    r"\(\frac{F}{\sin(\pi - \phi)} = \frac{mg}{\sin(90 - \theta + \phi)}\)",
    r"\(F = \frac{mg\sin\phi}{\cos(\phi - \theta)}\)",
    r"when \(\theta = \phi\), \(F\) is minimum",
    r"\(F_{min} = mg\sin\phi = \frac{mg\mu_s}{\sqrt{\mu_s^2 + 1}} = \frac{mg\frac{1}{\sqrt{3}}}{\sqrt{\frac{1}{3} + 1}} = 5\) N"),
  note=NUM_NOTE.format(n=2))

q(23, "Ray Optics and Optical Instruments",
  p(r"The image of an object placed in air formed by a convex refracting surface is at a distance of 10 m behind the surface. The image is real and is at \(\frac{2^{rd}}{3}\) of the distance of the object from the surface. The wavelength of light inside the surface is \(\frac{2}{3}\) times the wavelength in air. The radius of the curved surface is \(\frac{x}{13}\) m. The value of 'x' is....."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(\lambda_\ell = \lambda_v\times\frac{2}{3}\)",
    r"\(\frac{\lambda_v}{\mu} = \lambda_v\times\frac{2}{3}\)",
    r"\(\therefore\ \mu = \frac{3}{2}\)",
    r"\(u = -10\times\frac{3}{2} = -15\) cm",
    r"\(v = +10\) cm",
    r"\(\frac{\mu}{v} - \frac{1}{u} = \frac{\mu - 1}{R}\)",
    r"\(\frac{3}{2\times10} + \frac{1}{15} = \frac{\frac{3}{2} - 1}{R}\)",
    r"\(R = \frac{30}{13} = \frac{x}{13}\) m",
    r"\(x = 30\)"),
  note=NUM_NOTE.format(n=3))

at(13)

q(24, "Laws of Motion",
  p(r"A boy of mass 4 kg is standing on a piece of wood having mass 5 kg. If the coefficient of friction between the wood and the floor is 0.5, the maximum force that the boy can exert on the rope so that the piece of wood does not move from its place is ........N. (Round off to the Nearest Integer)",
    img(24, 13, (432, 815, 760, 1022), "a boy standing on a block of wood on the floor, pulling a rope that runs over a fixed pulley at the top left, across to a second fixed pulley at the top right, down round a movable pulley and back to the block; the tension T is marked on each rope segment, with F the boy's pull and R the normal reaction")),
  [],
  {"value": 30, "tolerance": 0},
  p(img(24, 13, (460, 1080, 900, 1335), "two free-body diagrams: the man, with weight mg = 40 N down, normal reaction N and rope tension T up; and the 5 kg wood, with N pressing down, weight mg = 50 N, rope tension T to the right and friction f to the left"),
    r"\(N + T = 40\)",
    r"\(T = f\)",
    r"\(T = \mu(N + mg)\)",
    r"\(T = 0.5\,(N + 50)\)",
    r"\(N = 2T - 50\)",
    r"\(2T - 50 + T = 40\)",
    r"\(T = 30\)"),
  note=NUM_NOTE.format(n=4))

at(14)

q(25, "Atoms",
  p(r"A particle of mass \(m\) moves in a circular orbit in a potential field \(U(r) = U_0 r^4\). If Bohr's quantization conditions are applied, radii of possible orbitals \(r_n\) vary with \(n^{\frac{1}{\alpha}}\), where \(\alpha\) is....."),
  [],
  {"value": 3, "tolerance": 0},
  p("Centripetal force is given by",
    r"\(F = -\frac{dU}{dr} = U_0(4r^3)\)",
    r"\(\frac{mV^2}{r} = 4U_0r^3\)",
    r"\(V^2 \propto r^4\)",
    r"\(V \propto r^2\) &hellip;(1)",
    r"\(mvr = \frac{nh}{2\pi}\)",
    r"\(r \propto n^{1/3}\) &hellip;(2)",
    r"\(\alpha = 3\)"),
  note=NUM_NOTE.format(n=5))

q(26, "Electromagnetic Waves",
  p(r"Seawater at a frequency \(f = 9\times10^2\) Hz, has permittivity \(\varepsilon = 80\,\varepsilon_0\) and resistivity \(\rho = 0.25\ \Omega\) m. Imagine a parallel plate capacitor is immersed in seawater and is driven by an alternating voltage source \(V(t) = V_0\sin(2\pi ft)\). Then the conduction current density becomes \(10^x\) times the displacement current density after time \(t = \frac{1}{800}\) s. The value of x is (Given : \(\frac{1}{4\pi\varepsilon_0} = 9\times10^9\) Nm<sup>2</sup>C<sup>&minus;2</sup>)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(J_c = \frac{E}{\rho} = \frac{V}{\rho d}\)",
    r"\(J_d = \frac{1}{A}\frac{dq}{dt} = \frac{C}{A}\frac{dV_c}{dt} = \frac{\epsilon}{d}\frac{dV_c}{dt}\)",
    r"\(\Rightarrow \frac{V_0\sin 2\pi ft}{\rho d} = 10^x\times\frac{80\varepsilon_0}{d}V_0(2\pi f)\cos 2\pi ft\)",
    r"\(\tan\left(2\pi\times\frac{900}{800}\right) = 10^x\times\frac{40}{9\times10^9}\times900 = 6\)"),
  note=NUM_NOTE.format(n=6))

at(15)

q(27, "Electromagnetic Waves",
  p(r"The electric field intensity produced by the radiation coming from a 100 W bulb at a distance of 3 m is \(E\). The electric field intensity produced by the radiation from 60 W at the same distance is \(\sqrt{\frac{x}{5}}\,E\). Where the value of \(x = \) ......"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(I = \frac{P}{4\pi r^2}\)",
    r"I case \(I_0 = \frac{100}{4\pi r^2}\) &hellip;(1)",
    r"II case \(\sqrt{\frac{3x}{5}}\,I_0 = \frac{60}{4\pi r^2}\) &hellip;(2)",
    r"\(c\varepsilon_0E^2 = \frac{P}{A}\)",
    r"I case \(c\varepsilon_0E^2 = \frac{100}{4\pi r^2}\)",
    r"II case \(c\varepsilon_0\,\frac{x}{5}\,\varepsilon^2 = \frac{60}{4\pi r^2}\)",
    "By solving",
    r"\(x = 3\)"),
  note=NUM_NOTE.format(n=7))

q(28, "Experimental Skills",
  p(r"Suppose you have taken a dilute solution of oleic acid in such a way that its concentration becomes 0.01 cm<sup>3</sup> of oleic per cm<sup>3</sup> of the solution. Then you make a thin film of this solution (monomolecular thickness) of area 4 cm<sup>2</sup> by considering 100 spherical drops of radius \(\left(\frac{3}{40\pi}\right)^{\frac{1}{3}}\times10^{-3}\) cm. Then the thickness of oleic acid layer will be \(x\times10^{-14}\) m. Where x is......."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(4t_T = 100\times\frac{4}{3}\pi r^3\)",
    r"\(= 100\times\frac{4\pi}{3}\times\frac{3}{40\pi}\times10^{-9} = 10^{-8}\) cm<sup>3</sup>",
    r"\(t_T = 25\times10^{-10}\) cm",
    r"\(= 25\times10^{-12}\) m",
    r"\(t_0 = 0.01\,t_T = 25\times10^{-14}\) m",
    r"\(x = 25\)"),
  note=NUM_NOTE.format(n=8))

at(16)

q(29, "System of Particles and Rotational Motion",
  p(r"The disc of mass M with uniform surface mass density \(\sigma\) is shown in the figure. The centre of mass of the quarter disc (the shaded area) is at the position \(\frac{x}{3}\frac{a}{\pi}, \frac{x}{3}\frac{a}{\pi}\) where x is .........(Round off to the Nearest Integer) [a is an area as shown in the figure]",
    img(29, 16, (490, 290, 702, 478), "a circle with centre at the origin and axes X and Y; the quarter of the disc in the first quadrant is shaded, and the shaded region is labelled a, with the angle theta marked at the centre")),
  [],
  {"value": 4, "tolerance": 0},
  p(img(29, 16, (165, 565, 360, 760), "a quarter disc of radius R with its centre of mass marked, at a distance 4R/(3 pi) from each straight edge"),
    "So value of x is 4"),
  note=NUM_NOTE.format(n=9))

q(30, "Electric Charges and Fields",
  p(r"The electric field in a region by \(\vec{E} = \frac{2}{5}E_0\,\hat{i} + \frac{3}{5}E_0\,\hat{j}\) with \(E_0 = 4.0\times10^3\ \frac{\mathrm{N}}{\mathrm{C}}\). The flux of this field through a rectangular surface area 0.4 m<sup>2</sup> parallel to the Y&ndash;Z plane is .........Nm<sup>2</sup> C<sup>&minus;1</sup>."),
  [],
  {"value": 640, "tolerance": 0},
  p(r"\(\phi = \vec{E}\cdot\vec{S}\)",
    r"\(\vec{S} = 0.4\,\hat{i}\)",
    r"\(\phi = \left(\frac{2}{5}E_0\,\hat{i} + \frac{3}{5}E_0\,\hat{j}\right)\cdot0.4\,\hat{i}\)",
    r"\(\Rightarrow \frac{0.8}{5}E_0 = \frac{0.8}{5}\times4\times10^3 = 640\ \frac{\mathrm{Nm^2}}{\mathrm{C}}\)"),
  note=NUM_NOTE.format(n=10))

paper.save()
